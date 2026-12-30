"""mix.py OUT.wav : OFF THE TABLE soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import bpy,sys,os,subprocess,re,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SR=44100; END=3.2; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t=0.:START[s]+t; D={s['id']:s['s'] for s in SHOTS}; E=lambda s:START[s]+D[s]; pi=np.pi
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=max(1,int(i*SR)),max(1,int(o*SR)); n=min(n,len(a)); m=min(m,len(a)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X_/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X_*np.exp(-((q-f)/w)**2),len(a))
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def ring(freqs,d,k=6.,amps=None): t=X(d); return sum((amps[i] if amps else 1/(i+1))*np.sin(2*pi*f*t)*np.exp(-t*k*(1+.35*i)) for i,f in enumerate(freqs))
def room(a,d=1.1,g=.25,lo=200,hi=5000):
    """a short tail"""
    n=int(d*SR); ir=filt(rng.normal(size=n)*np.exp(-np.arange(n)/SR*5.5/d),lo,hi); ir/=np.sqrt((ir**2).sum()); L=len(a)+n; w=np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(ir,L),L); o=np.zeros(L); o[:len(a)]=a; return o+g*w
def loud(a): k=int(.08*SR); c=np.cumsum(np.pad(a**2,(k,k))); return np.sqrt((c[k:]-c[:-k]).max()/k)+1e-9
def lay(a,t,g,pan=0.): put(fx,a/loud(a),t,g,pan)       # g is the loudness of its loudest moment
# ---- voices: rumble out, consonants up, every line at one level
SP=[]
def clear(a):
    X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); g=(1-1/(1+(q/90)**6))*(1+.55*np.exp(-((np.log2(np.maximum(q,1)/3400))/.8)**2)); a=np.fft.irfft(X_*g,len(a)); k=int(.03*SR); e=np.sqrt(np.convolve(a**2,np.ones(k)/k,'same'))+1e-6; r=np.percentile(e,92); return a*np.clip((r/np.maximum(e,.12*r))**.35,.6,1.9)
level=lambda a:a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.17
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=level(clear(load('vo/'+n))); g=1.
        if n[:2]=='m5': a=np.tanh(a*1.6)*.75; g=1.15*(1 if s['id']!='S25' else .8)            # crying is not a line, but it should be heard
        if n in('p2','m2o'): g=1.3
        SP.append((n,T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.35,.05,300,4000),.004,.05),T(s['id'],t),g,{'m':-.12,'p':.12}.get(n[0],0.))
# ---- effects
def tok(t,g=.4,f=520,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*f*x)*np.exp(-x*55)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*90)+.4*filt(noise(d),500,4000)*np.exp(-x*120),.4,.15),.0006,.03),t,g*.5,pan)
def swish(t,g=.3,d=.16,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1200,7000)*np.sin(pi*x/d)**2,.01,.02),t,g*.4,pan)
def slapw(t,g=.5,pan=0.,f=240): d=.22; x=X(d); put(fx,fade(room(filt(noise(d),250,3400)*np.exp(-x*42)+1.1*np.sin(2*pi*np.cumsum(f*np.exp(-x*17)+60)/SR)*np.exp(-x*24),.35,.12),.0008,.04),t,g*.5,pan)
def loop(a,z,f,g,i=.15,o=.15): d=z-a; q=f(d); q=q/(np.sqrt(np.mean(q**2))+1e-9); put(fx,fade(q[:int(d*SR)],i,o),a,g)
def slide(t,d,f0,f1,g=.10): x=X(d); f=f0*(f1/f0)**(x/d); put(fx,fade(np.sin(2*pi*np.cumsum(f*(1+.012*np.sin(2*pi*7*x)))/SR)+.15*np.sin(4*pi*np.cumsum(f)/SR),.03,.08),t,g)
def hum(d): x=X(d); return filt(noise(d),50,380)[:len(x)]+.25*np.sin(2*pi*118*x)
def scrape(a,z,g,lo=300,hi=2600,rough=38,pan=-.1):
    """something pushed along a table, faster in the middle"""
    d=z-a; x=X(d); u=x/d; e=np.sin(pi*u)**.6; k=int(d*rough*1.6)+3; g_=np.repeat(rng.random(k)**2.2,int(len(x)/k)+1)[:len(x)]; n=int(.004*SR); g_=np.convolve(g_,np.ones(n)/n,'same')      # it sticks and slips
    q=noise(d)[:len(x)]*(.12+g_); w=(.55*filt(q,lo,hi)+band(q,430,130)*2.2+band(q,1150,240)*1.3)*e; put(fx,fade(w/loud(w),.02,.03),a,g,pan)
def squeak(a,z,f0,f1,g,pan=-.1):
    """skin on polish"""
    d=z-a; x=X(d); u=x/d; f=f0+(f1-f0)*u+40*np.sin(2*pi*9*x); s=2*((np.cumsum(f)/SR)%1)-1; k=np.clip(np.sin(2*pi*13*x+3*np.sin(2*pi*2.3*x))*2.2,0,1); w=(band(s,f0*1.0,260)+.7*band(s,f0*2.6,500))*k*np.sin(pi*u)**.5; put(fx,fade(w/loud(w),.03,.04),a,g,pan)
def thud(t,g,f=105,pan=0.,soft=1.):
    """a weight on carpet"""
    d=.5; x=X(d); lay(fade(room(np.tanh(2.*(1.4*np.sin(2*pi*np.cumsum(f*np.exp(-x*16)+50)/SR)*np.exp(-x*11)+.7*filt(noise(d),150,1500*soft)*np.exp(-x*32))),.6,.18),.001,.1),t,g,pan)
def knock(t,g,f=190,pan=0.):
    """a weight on a table"""
    d=.4; x=X(d); lay(fade(room(1.2*np.sin(2*pi*f*x)*np.exp(-x*24)+.8*np.sin(2*pi*f*2.31*x)*np.exp(-x*34)+.35*np.sin(2*pi*f*4.1*x)*np.exp(-x*60)+.7*filt(noise(d),200,3500)*np.exp(-x*70)+.8*np.sin(2*pi*70*x)*np.exp(-x*16),.5,.2),.0008,.08),t,g,pan)
def tink(t,g,f=2650,pan=-.05): put(fx,fade(room(ring((f,f*1.51,f*2.34,f*3.6),1.4,4.2,[1,.6,.4,.2]),1.3,.3),.0006,.3),t,g*.5,pan)
def jingle(t,n,g,span=.8,pan=-.1):
    for i in range(n): q=span*rng.random()**1.6; f=rng.uniform(2300,6100); put(fx,fade(ring((f,f*1.47),.28,16),.0006,.06),t+q,g*.35*rng.uniform(.4,1)*(1-.5*q/span),pan+rng.uniform(-.3,.3))
def paper(t,d,g,pan=0.):
    x=X(d); w=np.zeros(len(x))
    for _ in range(int(d*26)): q=rng.uniform(0,d-.1); e=.03+.05*rng.random(); i=int(q*SR); v=filt(noise(e),1400,7500)*np.sin(pi*X(e)/e)**2; w[i:i+len(v)]+=v[:len(w)-i]*rng.uniform(.3,1)
    put(fx,fade(w/loud(w),.1,.3),t,g,pan)
def crash(t,g):
    d=1.3; x=X(d); n_=noise(d); a=np.tanh(2.2*(1.5*np.sin(2*pi*np.cumsum(130*np.exp(-x*14)+42)/SR)*np.exp(-x*7)+filt(n_,200,6500)*np.exp(-x*13)*1.1))+.5*ring((410,633,918,1377,2110),d,5.5,[1,.9,.7,.5,.4]); lay(fade(room(a,1.0,.25),.0006,.3),t,g); jingle(t+.02,34,.55,1.1)
def pop(t,g):
    """a cork, or an arm"""
    d=.16; x=X(d); f=300+900*np.minimum(1,x/.035); lay(fade(room(np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-x*34)+.5*filt(noise(d),900,6000)*np.exp(-x*160),.5,.2),.0006,.04),t,g,.2)
def pencil(a,z,g=.055):
    t=a
    while t<z: d=rng.uniform(.05,.13); w=filt(noise(d),2200,7000)*np.sin(pi*X(d)/d)**.8; put(fx,w/loud(w),t,g*rng.uniform(.6,1)); t+=d+rng.uniform(.01,.05)
def drip(t,g,pan=0.): d=.09; x=X(d); lay(fade(np.sin(2*pi*np.cumsum(700+1500*x/d)/SR)*np.exp(-x*38),.002,.02),t,g,pan)
def creak(a,z,f,g,pan=0.):
    d=z-a; x=X(d); p=np.cumsum(f*(1+.25*np.sin(pi*x/d)))/SR; s=(p%1<.12)*1.-.12; w=band(s,620,240)+.8*band(s,1350,350)+.4*band(s,2500,500); put(fx,fade(w/loud(w)*np.sin(pi*x/d)**.5,.03,.08),a,g,pan)
def wheels(a,z,g):
    """a chair leaving on its own four squeaky wheels"""
    d=z-a; x=X(d); w=filt(noise(d),90,900)*(.6+.4*np.sin(2*pi*12*x)); pn=np.linspace(.15,.6,len(x)); w=fade(w/loud(w)*np.linspace(.25,1,len(x)),.2,.02)*g; i=int(a*SR); fx[i:i+len(w),0]+=w*(1-pn); fx[i:i+len(w),1]+=w
    t=a+.12; k=0
    while t<z-.12: q=.11; y=X(q); f=1500+(k%2)*380; v=np.sin(2*pi*np.cumsum(f*(1+.10*np.sin(pi*y/q)))/SR)+.4*np.sin(4*pi*np.cumsum(f*(1+.10*np.sin(pi*y/q)))/SR); put(fx,fade(v*np.sin(pi*y/q),.01,.02),t,g*.40,.2+.4*(t-a)/d); t+=.34-.03*min(4,k); k+=1
def purr(a,z,g):
    """2.6 seconds in and out, the way he breathes in the picture"""
    d=z-a; x=X(d); t=x; br=np.sin(2*pi*t/2.6); rate=25+2*br; p=np.cumsum(rate)/SR; s=np.exp(-((p%1)*9)); n_=noise(d)[:len(x)]; w=band(s-s.mean(),150,110)*1.4+band(s-s.mean(),420,230)*1.5+band(s-s.mean(),950,350)*.6+filt(n_,250,1700)*s*.32; e=.42+.58*np.abs(np.sin(pi*t/2.6)); return w/loud(w)*e*g
def heart(t,g): [put(fx,fade(np.sin(2*pi*np.cumsum(78*np.exp(-X(.2)*8)+48)/SR)*np.exp(-X(.2)*15),.004,.05),t+q,g*k) for q,k in((0,1),(.17,.7))]
def gurgle(a,z,g,f=260,pan=-.15,n=26):
    """slime on the move: a lot of thick bubbles, one after another"""
    d=z-a; w=np.zeros(int(d*SR)+SR); t=0.
    while t<d-.05: e=rng.uniform(.05,.16); f0=f*rng.uniform(.6,2.2); x=X(e); v=np.sin(2*pi*np.cumsum(f0*(1+1.1*x/e))/SR)*np.sin(pi*x/e)**1.4*rng.uniform(.25,1); i=int(t*SR); w[i:i+len(v)]+=v; t+=rng.exponential(1/n)
    w=w[:int(d*SR)]; q=filt(noise(d),120,900)[:len(w)]*(.6+.4*np.sin(2*pi*2.3*X(d)[:len(w)])); w=w/loud(w)+.5*q/loud(q); put(fx,fade(w/loud(w),.15,.2),a,g,pan)
def pour(a,z,g,lo=250,hi=3200,pan=-.1,i=.3,o=.4):
    d=z-a; q=filt(noise(d),lo,hi); q*=1+.35*np.interp(np.arange(len(q)),np.arange(0,len(q)+2000,1500)[:len(q)//1500+2],rng.normal(size=len(q)//1500+2)); put(fx,fade(q/loud(q),i,o),a,g,pan)
def splat(t,g,f=300,pan=-.1): d=.35; x=X(d); lay(fade(room(filt(noise(d),200,2600)*np.exp(-x*20)*(.6+.4*np.sin(2*pi*31*x))+.9*np.sin(2*pi*np.cumsum(f*np.exp(-x*9)+70)/SR)*np.exp(-x*15),.35,.12),.001,.08),t,g,pan)
def blow(a,z,f0,f1,g,pan=-.1): d=z-a; x=X(d); u=x/d; f=f0*(f1/f0)**u; p=np.cumsum(f)/SR; w=(np.sin(2*pi*p)+.4*np.sin(4*pi*p))*(.55+.45*np.sin(2*pi*(17+9*u)*x)); put(fx,fade(w/loud(w)*(.4+.6*u),.05,.01),a,g,pan)
def sniff(t,g,d=.35,pan=-.15): x=X(d); n_=filt(noise(d),700,4200)*np.sin(pi*(x/d)**1.6)**1.5*(.55+.45*np.sign(np.sin(2*pi*34*x))); put(fx,fade(n_/loud(n_),.02,.02),t,g,pan)
def boing(t,g,f=180,pan=0.): d=.5; x=X(d); put(fx,fade(np.sin(2*pi*np.cumsum(f*(1+.35*np.sin(2*pi*13*x)*np.exp(-x*6)))/SR)*np.exp(-x*7),.002,.08),t,g,pan)
def horn(t,d,g,pan=.1): x=X(d); w=sum(np.sin(2*pi*f*k*x+k)/k for f in(116.5,147.) for k in range(1,9)); w=filt(w,90,1500); put(fx,fade(room(w/loud(w),1.8,.5),.12,.35),t,g,pan)
def bell(t,g,f=1180,pan=.1): lay(fade(ring((f,f*2.0,f*2.76,f*5.4),1.6,3.4,[1,.6,.5,.25]),.0006,.4),t,g,pan)
def wave(a,z,g): d=z-a; x=X(d); q=filt(noise(d),60,2400)*np.sin(pi*np.minimum(1,x/d)**.7)**1.2; lay(fade(q,.2,.4),a,g)
def birds(a,z,g):
    t=a
    while t<z-.4: f=rng.uniform(2600,4300); p=rng.uniform(-.7,.7); [put(fx,fade(np.sin(2*pi*np.cumsum(f*(1+.18*np.sin(pi*X(.09)/.09+k)))/SR)*np.sin(pi*X(.09)/.09),.005,.01),t+.13*k,g*rng.uniform(.5,1),p) for k in range(rng.integers(2,5))]; t+=rng.uniform(.5,1.3)
loop(0,E('S31'),hum,.010,.3,.1)
# good morning, and the lamp
[swish(T('S01',q),.10,.22,-.35) for q in(.15,.55,1.0,1.45,2.6,3.0,3.45)]; tink(T('S02',.22),.30,2650); tink(T('S02',.34),.14,3500)
[tok(T('S03',q),.22,190,.25) for q in(.08,.40,.72)]; jingle(T('S03',.05),9,.18,.8,.25); swish(T('S03',.95),.12,.25,.1)
swish(T('S05',.10),.22,.25,.15); jingle(T('S05',.30),4,.12,.25,.2)
wheels(T('S07',.0),T('S07',.85),.05); knock(T('S07',.86),.20,120,.15); swish(T('S07',.95),.2,.25,.15)
swish(T('S08',.02),.2,.18); knock(T('S08',.22),.40,170); tink(T('S08',.26),.18,2000)
[swish(T('S09',q),.10,.22,p) for q,p in((.2,-.3),(.6,-.3),(1.0,-.3),(1.7,.3),(2.2,.3),(2.7,.3))]
# the offer
paper(T('S10'),.9,.05,.1); scrape(T('S10',.04),T('S10',1.0),.10,1400,6800,60,0.); tok(T('S10',1.03),.16,620)
swish(T('S11',.35),.22,.2,-.1); [tink(T('S11',1.1+.07*i),.07,2600+500*i) for i in range(4)]
creak(T('S12',.85),T('S12',1.5),46,.05,-.15); slide(T('S12',3.02),.36,560,200,.05); slapw(T('S12',3.42),.24,-.1,170)
gurgle(T('S13',.5),T('S13',2.6),.035,420,-.1,14); [drip(T('S13',q),.05,p) for q,p in((1.2,-.3),(1.65,.3),(2.05,-.2),(2.3,.2))]; sniff(T('S13',1.0),.09); sniff(T('S13',1.8),.11,.45); creak(T('S13',1.3),T('S13',2.5),30,.03)
gurgle(T('S14'),E('S14'),.06,300,-.1,24); blow(T('S14',1.9),T('S14',3.9),170,420,.055); splat(T('S14',3.9),.42,420); pop(T('S14',3.9),.30); [splat(T('S14',q),.10) for q in(.6,1.4,4.4,5.0)]; sniff(T('S14',4.5),.10,.5)
gurgle(T('S15'),E('S15'),.075,230,-.1,30); pour(T('S15',1.35),E('S15'),.075,220,2600); splat(T('S15',2.95),.20,200); [drip(T('S15',q),.04) for q in(3.4,3.9,4.5)]
swish(T('S16',.42),.12,.2,.2); tok(T('S16',2.72),.12,300,.2); jingle(T('S16',.75),4,.10,.3,.2)
# the money
scrape(T('S17',.0),T('S17',.72),.20,140,2400,34,.1); knock(T('S17',.70),.34,125); jingle(T('S17',.70),8,.2,.35); pour(T('S17'),E('S17'),.022,220,2000); [drip(T('S17',q),.03) for q in(1.1,1.9,2.6)]
[swish(T('S18',q),.10,.2,(-1)**i*.25) for i,q in enumerate((.35,.65,.95,1.25,1.55,1.85))]; gurgle(T('S18',2.6),E('S18'),.045,360,-.1,18); sniff(T('S18',3.35),.12,.5)
gurgle(T('S19'),E('S19'),.085,220,-.1,34); pour(T('S19',.4),E('S19'),.12,200,3400); pour(T('S19',1.0),E('S19'),.07,700,5200,-.2); [splat(T('S19',q),.12,p*100+200) for p,q in enumerate((1.75,2.0,2.3,2.75))]; scrape(T('S19',2.0),T('S19',3.0),.10,120,1500,24); splat(T('S19',3.52),.30,150); knock(T('S19',3.52),.28,100); swish(T('S19',1.0),.2,.3,.2)
[drip(T('S20',q),.05,.1) for q in(.2,.45,2.2,2.5)]; splat(T('S20',2.38),.10,380); pour(T('S20'),E('S20'),.025,220,2000)
swish(T('S21',.32),.12,.2,.2); swish(T('S21',.68),.10,.2,.3); creak(T('S21',1.5),T('S21',2.3),36,.03,.3); pour(T('S21'),E('S21'),.02,220,2000)
# the house
slide(T('S22',.0),.38,1500,500,.06); thud(T('S22',.39),.5,80); crash(T('S22',.39),.30); knock(T('S22',.39),.42,95); splat(T('S22',.41),.2,180); bell(T('S22',.55),.07,1560); knock(T('S22',.55),.12,140); creak(T('S22',.7),T('S22',1.0),60,.03)
sniff(T('S23',1.6),.08,.4,.2)
swish(T('S24',.36),.5,.3); [swish(T('S24',q),.14,.2) for q in(.9,1.3,1.7)]; gurgle(T('S24',1.5),E('S24'),.05,380,-.1,18)
lay(fade(filt(noise(.5),300,4000)*np.linspace(.1,1,int(.5*SR))**2,.05,.02),T('S25',-.12),.16); splat(T('S25',.4),.35,240)
pour(T('S25',.35),T('S27',.12),.19,150,3600,-.05,.12,.12); pour(T('S25',.6),T('S27',.12),.10,900,6000,-.2,.3,.12); gurgle(T('S25',.35),T('S27',.1),.11,190,-.1,40); [splat(T('S25',q),.18,180+90*i) for i,q in enumerate((.9,1.3,1.9,2.5))]
wave(T('S26',.2),T('S26',2.6),.17); wheels(T('S26',.8),E('S26'),.045); scrape(T('S26',.1),T('S26',1.5),.12,90,1200,20); splat(T('S26',2.05),.34,120); thud(T('S26',2.05),.24,70); swish(T('S26',2.2),.2,.3,.3)
# and then it is very quiet
lap=lambda a,z,g:[wave(q,q+1.1,g*rng.uniform(.6,1)) for q in np.arange(a,z-1.1,.83)]
lap(T('S27',.2),E('S31'),.022); [drip(T('S27',q),.06,p) for q,p in((.30,.2),(.72,-.3),(1.05,.1),(3.5,.2))]
horn(T('S28',.35),1.5,.09); bell(T('S28',2.45),.06,1560); gurgle(T('S28'),E('S28'),.022,260,.1,8)
knock(T('S29',.5),.16,150,-.05); tok(T('S29',.5),.12,420); splat(T('S29',.52),.06); sniff(T('S29',.72),.10,.45)
swish(T('S30',.6),.10,.3); tink(T('S30',1.0),.14,2650); jingle(T('S30',.95),6,.14,.4,.2)
[swish(T('S31',q),.12,.24,(-1)**i*.2) for i,q in enumerate((.4,.9,1.5,2.1,2.7))]; tok(T('S31',3.3),.05,300)
# outside
loop(T('S32'),TOTAL+.6,lambda d:filt(noise(d),200,1800),.010,.05,.5); birds(T('S32',.2),TOTAL-.3,.022)
[(tok(T('S32',.1+.52*i),.22,170,0.),jingle(T('S32',.12+.52*i),3,.09,.2,0.)) for i in range(6)]
swish(T('S32',3.55),.12,.16); swish(T('S32',3.95),.12,.16); birds(T('S33',.2),T('S33',.9),.02); jingle(T('S34',.15),5,.10,.4)
# ---- music
M=lambda a,t,g=1.,p=0.: put(mu,a,t,g,p)
def cut(t,z=None): i=int(t*SR); j=int(z*SR) if z else N; mu[i-660:i]*=np.linspace(1,0,660)[:,None]; mu[i:j]=0
def pluck(m,d=1.6,br=.55,g=1.):
    f=hz(m); P=int(SR/f); b=rng.uniform(-1,1,P); b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br; n=int(d*SR); o=np.empty(n); damp=.996 if m<55 else .993; k=0
    while k<n: e=min(P,n-k); o[k:k+e]=b[:e]; b=damp*(.5*b+.5*np.roll(b,1)); k+=P
    return fade(o,.001,.12)*g
def bass(m,d=.55):
    """a double bass, with enough growl in it to come out of a phone"""
    x=X(d); f=hz(m); p=2*pi*f*x*(1+.004*np.exp(-x*20)); a=sum(np.sin(k*p+.3*k)*w*np.exp(-x*(1.6+.9*k)) for k,w in((1,1.),(2,.9),(3,.75),(4,.6),(5,.42),(6,.3),(8,.18))); return fade(np.tanh(1.5*a)*.62+.16*band(noise(d),900,500)*np.exp(-x*80),.003,.09)
def snap(g=1.): d=.07; x=X(d); return room(band(noise(d),1900,700)*np.exp(-x*85),.5,.35)*g
def brush(d=.10): return fade(filt(noise(d),3500,9000)*np.exp(-X(d)*26),.001,.02)
def vibe(m,d=1.3): f=hz(m); x=X(d); return fade((np.sin(2*pi*f*x)+.25*np.sin(8*pi*f*x)*np.exp(-x*9))*np.exp(-x*2.2)*(1+.22*np.sin(2*pi*5.5*x)),.003,.1)
def mute(m,d,b=0.): x=X(d); f=hz(m)*2**(b*np.exp(-x*9)/12)*(1+.008*np.sin(2*pi*5.4*x)*np.clip(x*4-1,0,1)); p=2*pi*np.cumsum(f)/SR; wah=.5+.5*np.sin(pi*np.minimum(1,x/min(d,.35))); a=sum(np.sin(k*p)*k**-.55 for k in range(1,12)); return room(fade(band(a,1250,520)*(.5+.5*wah)+.25*band(a,420,200),.025,min(.1,d/3)),.9,.2)*.5          # a trumpet with a plunger in it
def strings(ms,d,g=1.,a=.5,trem=0.): x=X(d); y=sum(sum(np.sin(2*pi*hz(m)*(1+s)*k*x+7*s*1e3+k)/k**1.5 for k in range(1,8)) for m in ms for s in(-.0022,.0017)); y=y*(1-.45*trem*(.5+.5*np.sin(2*pi*11*x))); return room(fade(filt(y,100,3800),min(a,d/2),min(.5,d/3)),1.6,.35)*g/len(ms)**.7
BT=.54; SW=.64            # one beat, and where its second half falls
BASS=(36,39,41,42,43,41,39,38, 36,39,41,42,43,46,45,44, 41,44,46,47,48,46,44,42, 43,41,39,38,43,42,41,38)
CH=((58,63,67),(58,63,67),(56,60,65),(59,65,68))
TUNE={0:72,2.5:75,3:74,3.5:72,5:70,5.5:72, 8:72,10.5:75,11:77,11.5:78,13:79, 16:80,17.5:79,18:77,20:75,20.5:77, 24:79,25.5:77,26:74,28:71,29.5:74}
def club(a,z,g=1.,snaps=1.,bs=1.,br=1.,ch=1.,tune=0.,horn_=0.,k0=0):
    """what plays in the head of anyone who owns a boardroom. It keeps one beat all through the film"""
    k=int(np.ceil((a+.01)/BT))+0
    if k0 is not None: k=0
    while a+k*BT<z-.05:
        t=a+k*BT; q=(k+(k0 or 0))%32; b=q%4; r=t+BT*SW
        M(bass(BASS[q]),t,.30*g*bs)
        if q%8==7 and r<z: M(bass(BASS[q]+1,.2),r,.16*g*bs)
        if b in(1,3): M(snap(),t,.42*g*snaps,.25)
        M(brush(),t,.045*g*br,-.2)
        if b in(1,3) and r<z: M(brush(.06),r,.040*g*br,-.2)
        if b==1 and r<z: [M(vibe(m,.5),r,.062*g*ch,.15) for m in CH[q//8]]
        if b==3: [M(vibe(m,.35),t,.045*g*ch,.15) for m in CH[q//8]]
        for h in(0,.5):
            m=TUNE.get(q+h); t_=t+BT*SW*2*h if h==0 else r
            if m and t_<z:
                if tune: M(vibe(m,1.),t_,.12*g*tune,.1)
                if horn_: M(mute(m,.34,-1.),t_,.16*g*horn_,-.15)
        k+=1
def sting(t,g=1.,up=0): [M(mute(m+up,.55,-1.5),t,.12*g,-.1) for m in(60,63,66,70)]; M(bass(36+up,1.2),t,.40*g); M(snap(),t,.5*g)
TK=T('S14')
sting(.10,.7); club(.62,T('S03',.0),1.,tune=.5,k0=0); cut(T('S03'))
club(T('S03',.02),T('S04',.02),.8,k0=8,tune=0.,ch=0.); cut(T('S04',.04)); sting(T('S04',2.75),.4,-2)
[M(bass(m,.5),T('S05',.1+.5*i),.22) for i,m in enumerate((38,37))]; [M(bass(m,.5),T('S06',.15+.5*i),.22) for i,m in enumerate((36,39,41,42))]
cut(T('S07')); club(T('S07',.02),T('S08',.18),1.1,k0=0,tune=0.,horn_=.7); cut(T('S08',.2)); M(strings((60,64,67,72),1.0,1.,.05),T('S08',.24),.045); [M(vibe(m,.9),T('S08',.24+.07*i),.05,.2) for i,m in enumerate((72,76,79,84))]
club(T('S09'),T('S10',1.0),.9,k0=16,tune=.2); cut(T('S10',1.02)); [M(bass(m,.5),T('S10',1.15+.54*i),.20) for i,m in enumerate((36,36,39,41))]
[M(vibe(m,.7),T('S11',1.12+.08*i),.09,.1) for i,m in enumerate((67,72,76,79,84))]; M(strings((60,64,67),1.1,1.,.2),T('S11',.9),.035)
M(mute(67,.5,-1.),T('S12',.95),.09); M(mute(66,.5,0),T('S12',1.45),.08); M(mute(63,.7,0),T('S12',3.45),.09); M(mute(60,.8,-1.),T('S12',3.95),.09)
def weepy(a,z,g,up=0,trem=.4):
    """the saddest string section in the building"""
    q=((0,67),(1,68),(2,67),(3,63),(4,65),(5,63),(6,62),(7,59),(8,60),(9,63),(10,67),(11,72),(12,71),(13,68)); b=.62; k=0
    for i,m in q:
        t=a+i*b
        if t>z-.2: break
        d=min(b*1.35,z-t+.25); x=X(d); f=hz(m+12+up)*(1+.011*np.sin(2*pi*5.8*x)*np.clip(x*5,0,1))*2**(-.8*np.exp(-x*13)/12); p=np.cumsum(f)/SR; v=sum(np.sin(2*pi*h*p)/h**1.15 for h in range(1,10)); M(room(fade(filt(v,300,5200),.07,.14),1.3,.3),t,g*.10,-.1)
        if i%4==0: M(strings(((48,55,63),(44,56,60),(43,53,59),(48,55,63))[i//4%4],min(b*4.2,z-t+.3),1.,.4,trem),t,g*.055)
weepy(T('S13',.15),T('S15',2.35),1.); cut(T('S15',2.42)); M(bass(31,1.2),T('S15',2.98),.36); M(mute(48,.5,-1.5),T('S15',2.98),.12)
[M(bass(m,.5),T('S16',.25+.54*i),.24) for i,m in enumerate((36,39,41,42,41))]; [M(snap(),T('S16',.52+1.08*i),.18,.25) for i in range(3)]
club(T('S17'),T('S18',.05),1.1,k0=0,tune=0.,horn_=.55); cut(T('S18',.07)); club(T('S18',.3),T('S18',2.0),.55,k0=9,tune=.0,ch=.3); cut(T('S18',2.05)); M(mute(60,.7,-2.),T('S18',2.35),.10)
weepy(T('S18',2.9),T('S19',3.3),1.15,3,.7); cut(T('S19',3.48)); M(bass(31,1.2),T('S19',3.54),.36); M(mute(48,.5,-1.5),T('S19',3.54),.12)
[M(bass(m,.6),T('S20',.4+.6*i),.20) for i,m in enumerate((36,41,42))]; M(strings((55,58,63),2.4,1.,.8,.3),T('S21',.1),.045); M(mute(63,.6,-1.),T('S21',1.35),.08)
[M(brush(.05),T('S21',1.7+.065*i),.03+.006*i) for i in range(12)]; cut(T('S22')); M(strings((60,64,67,72,76),2.6,1.,.05),T('S22',.42),.07); [M(mute(m,.5,-1.),T('S22',.42),.10) for m in(60,67,72)]; [M(vibe(m,1.),T('S22',.5+.09*i),.06,.2) for i,m in enumerate((72,76,79,84,88))]
M(mute(67,.4,0),T('S23',.1),.07); M(mute(63,.8,-1.),T('S23',1.5),.08); cut(T('S24')); M(strings((50,51),.36,1.,.05,1.),T('S24',.0),.05); cut(T('S24',.38)); sting(T('S24',.62-.02),.45,3)
M(strings((41,42,48),2.0,1.,1.5,1.),T('S24',1.5),.06); cut(T('S25',.33))
for i,(c,m) in enumerate((((48,55,60,63),36),((49,56,61,65),37),((48,55,60,63),36),((47,55,59,65),35),((48,55,60,63),36),((51,58,63,67),39),((53,56,60,68),41))):
    t=T('S25',.38+1.0*i)
    if t<T('S27')-.2: M(strings(c,1.35,1.,.04,.5),t,.085); [M(mute(q+12,.7,-1.),t,.085,p) for q,p in zip(c[1:],(-.3,0,.3))]; M(bass(m,.9),t,.4); M(bass(m,.4),t+.62,.25)
cut(T('S27',.02),T('S27',.03))                                                           # and then nothing, on purpose
sl=((0,72),(1,79),(2,82),(3,75),(4,70),(5,77),(6,80),(7,74),(8,72),(9,79),(10,84)); [M(vibe(m,2.0),T('S27',1.0+q*.62),.050,.15) for q,m in sl]; M(strings((48,55,63,70),3.6,1.,1.2),T('S27',1.0),.03); M(strings((51,58,63,67,74),4.0,1.,1.),T('S28',.2),.045); cut(T('S29',.5),T('S29',.52))
club(T('S29',1.9),T('S30'),.9,k0=0,tune=.5); club(T('S30'),T('S31',.25),.8,k0=8,tune=.3); club(T('S31',.25),T('S32',.02),.9,k0=0,tune=.45); cut(T('S32',.03))
[M(vibe(m,.8),T('S32',.12+.26*i),.055,.1) for i,m in enumerate((67,72,76,72,79,76,72,76,81,79,76,72))]; [M(pluck(m,.7,.3),T('S32',.12+.52*i),.11,-.1) for i,m in enumerate((48,55,48,55,53,55,48))]; cut(T('S32',3.62)); M(mute(59,.45,-1.5),T('S33',1.15),.10); M(mute(58,.7,-1.),T('S33',1.65),.09)
e=TOTAL; club(e+.35,e+2.7,.9,k0=0,tune=.6); sting(e+.35+4*BT+.10,.7)
# ---- together
def follow(a,att,rel):
    """how loud the voices are, seen a moment ahead, so the rest is already down when they speak"""
    k=441; n=len(a)//k+1; q=np.pad(np.abs(a).sum(1),(0,n*k-len(a))).reshape(n,k).max(1); q=np.array([q[i:i+att].max() for i in range(n)]); o=np.empty(n); y=0.
    for i,x in enumerate(q): y=max(x,y*np.exp(-1/rel)); o[i]=y
    return np.interp(np.arange(len(a))/k,np.arange(n),np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'))
talk=np.clip(follow(vo,9,22)/.17,0,1)
def carve(b,d):
    """room for the words: everything else gets softer, most of all between 700 and 5000 Hz"""
    mid=np.stack([filt(b[:,c],600,5000) for c in(0,1)],1); return b-mid*(1-d*.5)*talk[:,None]-(b-mid)*(1-d)*talk[:,None]
mu=carve(mu*float(os.environ.get('MU','1.15')),.42); fx=carve(fx*float(os.environ.get("FX","1.15")),.34); out=vo*1.12+mu+fx
def limit(a,top):
    """turns peaks down without bending them"""
    k=44; n=len(a)//k+1; q=np.pad(np.abs(a).max(1),(0,n*k-len(a))).reshape(n,k).max(1); g=np.minimum(1,top/np.maximum(q,1e-9)); g=np.array([g[max(0,i-5):i+6].min() for i in range(n)]); o=np.empty(n); y=1.
    for i,x in enumerate(g): y=x if x<y else y+(x-y)*.012; o[i]=y
    o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)[:,None]
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
def comp(a):
    """a gentle 2:1 over the whole film"""
    k=441; n=len(a)//k+1; e=np.pad((a**2).mean(1),(0,n*k-len(a))).reshape(n,k).mean(1); e=np.sqrt(np.convolve(np.pad(e,20,'edge'),np.ones(41)/41,'valid')); th=.075; g=np.where(e>th,(th/np.maximum(e,1e-9))**.5,1.); g=np.convolve(np.pad(g,12,'edge'),np.ones(25)/25,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,g)[:,None]
import wave
def write(a): w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
def lufs(): r=subprocess.run(['ffmpeg','-i',sys.argv[1],'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
c=comp(out); g=1.5
for _ in range(6):
    write(limit(c*g,.86)); l=lufs()
    if abs(l+14)<.15: break
    g*=10**((-14-l)/20)
print('LUFS',l,'length',N/SR)
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); B_=lambda a:np.stack([filt(a[:,c_],400,5000) for c_ in(0,1)],1)
v_,o_=B_(vo*1.12),B_(mu+fx)
for n,a,z in SP: i,j=int(a*SR),int(z*SR); d=r(v_[i:j])-r(o_[i:j]); print(n,'voice over the rest %.1f dB'%d,'LOW' if d<9 else '')
for s in SHOTS: i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'voice %.0f fx %.0f music %.0f'%(r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
