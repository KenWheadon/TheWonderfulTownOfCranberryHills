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
        if n=='pg': a=level(room(filt(a,120,1500)+.10*a,.7,.35,90,1200)); g=.95           # from the floor, face down
        if n=='a12': g=.92                                                                # nobody wants to wake him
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
loop(0,E('S28'),hum,.011,.3,.5)
# good morning
pencil(T('S06',2.05),E('S06')); tink(T('S03',1.62),.10,3900,.2)
scrape(T('S07',.38),T('S07',1.33),.10,1200,6500,70,.05); tink(T('S07',1.33),.10,3300,-.2)
for a,z,g in((1.55,2.35,.07),(2.75,3.45,.085),(3.75,4.52,.095)): scrape(T('S08',a),T('S08',z),g,900,5500,46)
swish(T('S08',1.0),.10,.4,-.2); tok(T('S08',1.5),.06,300,-.2); tink(T('S08',4.90),.55); tink(T('S08',5.06),.28,2780); tink(T('S08',5.17),.14,2900)
tink(T('S10',.42),.16,4100,.2)
thud(T('S11',.27),.30,120,.15); knock(T('S11',.27),.22,150,.15); jingle(T('S11',.27),12,.30,.4,.15); [tok(T('S11',q),.12,1500,.15) for q in(.02,.10)]
creak(T('S12',.75),T('S12',1.45),46,.05,-.2); slide(T('S12',2.08),.42,640,230,.045); slapw(T('S12',2.50),.22,-.2,170)
scrape(T('S13',.35),T('S13',1.10),.15,120,1900,30); knock(T('S13',1.10),.10,170,-.15); jingle(T('S13',1.10),6,.14,.25)
swish(T('S14',.05),.25,.35,-.2); slapw(T('S14',.52),.20,-.1); scrape(T('S14',.55),T('S14',1.10),.17,120,2400,34); crash(T('S14',1.44),.42); paper(T('S14',1.45),.85,.05)
paper(T('S15'),2.6,.045)
[drip(T('S18',q),.03,.2) for q in(.62,)]; squeak(T('S18',1.45),T('S18',1.72),520,900,.06,.2); pop(T('S18',1.72),.30)
thud(T('S19',.30),.13,150,-.1); slapw(T('S19',.30),.35,-.1)
t_=T('S19',.62)
while t_<T('S19',2.62): [tok(t_+.046*i,.13*(1 if t_<T('S19',1.6) else .8),430+40*i,-.1) for i in range(4)]; t_+=1/2.6
swish(T('S19',1.2),.18,.35,-.2); squeak(T('S19',1.75),T('S19',2.68),300,360,.045)
[slapw(T('S20',.02+.03*i),.10,-.1,300) for i in range(2)]
for i,q in enumerate((1.05,1.75,2.45,3.25)): pop(T('S20',q),.07+.015*i); squeak(T('S20',q-.10),T('S20',q),640+90*i,800+110*i,.03)
slide(T('S20',3.67),.36,900,330,.03); thud(T('S20',4.06),.15,130,-.1)
for q0,q1,p in((.02,.62,-.1),(.82,1.40,0.),(1.60,2.18,-.1)): swish(T('S22',q0),.35,.22,.2); knock(T('S22',q0+.24),.19,150+30*p,-.1); swish(T('S22',q1-.10),.5,.14,-.2); slapw(T('S22',q1),.85,-.1,300); thud(T('S22',q1+.44),.14,110,.0)
swish(T('S23',.0),.4,.36); knock(T('S23',.42),.30,112); thud(T('S23',.42),.26,95); [knock(T('S23',.42+q),k,130) for q,k in((.21,.09),(.42,.04))]
d=.20; w=filt(noise(d),700,8000)*np.sin(pi*(X(d)/d)**.6)**2; put(fx,w/loud(w),T('S24',.86),.22,-.1); lay(fade(room(filt(noise(.12),900,8000)*np.exp(-X(.12)*60),.5,.3),.0005,.03),T('S24',1.02),.20); thud(T('S24',1.42),.12,95)
slide(T('S24',1.56),.36,980,420,.022)
for q,g in((1.93,.24),(2.17,.12),(2.41,.05)): knock(T('S24',q),g,330); tok(T('S24',q),g*1.2,720,-.1)
[drip(T('S25',q),.028,.1) for q in(.30,2.72,3.05)]; wheels(T('S25',.85),E('S25'),.050)
[heart(T('S26',q),.20) for q in(.15,.85,1.45)]; heart(T('S27',.2),.16)
squeak(T('S27',1.05),T('S27',2.6),250,290,.05); squeak(T('S27',2.8),T('S27',3.7),270,340,.06); scrape(T('S27',1.05),T('S27',2.6),.05,200,1500,22); scrape(T('S27',2.8),T('S27',3.7),.06,200,1700,24); [tok(T('S27',3.70+q),g,260,-.1) for q,g in((0,.16),(.29,.09),(.57,.05))]
tok(T('S27',6.21),.34,620,-.1); slapw(T('S27',6.21),.16,-.1); slide(T('S27',6.38),.40,760,300,.022); thud(T('S27',6.80),.24,125); knock(T('S27',6.80),.08,300)
swish(T('S28',.6),.12,.4,-.2); tok(T('S28',1.27),.10,420,-.2); scrape(T('S28',1.35),T('S28',2.65),.085,250,2600,30,-.15); knock(T('S28',2.98),.17,420,-.1); knock(T('S28',3.06),.07,520,-.1)
# he lies down on it, all of it
creak(T('S29',.05),T('S29',.55),38,.07,-.2); thud(T('S29',.62),.20,80,-.1); jingle(T('S29',.64),26,.30,.7); paper(T('S29',.6),1.2,.05); [thud(T('S29',q),g,90,-.1) for q,g in((.95,.13),(1.28,.10))]; jingle(T('S29',1.28),12,.18,.5); squeak(T('S29',1.45),T('S29',1.62),420,520,.03)
PZ=TOTAL+END-.25; put(fx,fade(purr(T('S29',1.7),PZ,1.),.5,.6)*np.interp(X(PZ-T('S29',1.7)+1)[:len(X(PZ-T('S29',1.7)))]+T('S29',1.7),[T('S30'),T('S30',3.2),T('S30',4.2)],[.085,.085,.14]),T('S29',1.7),1.,-.05); paper(T('S30',.1),.6,.02)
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
sting(.12,.8); club(.70,T('S05',.60),1.,tune=.55,k0=0); cut(T('S05',.62)); sting(T('S05',1.95),.75,-2)
club(T('S06'),T('S08',.55),1.,k0=8,tune=.25); cut(T('S08',.62),T('S08',.7))
for i,q in enumerate((1.55,2.10,2.75,3.30,3.75,4.10,4.35)): M(bass((36,37,38,39,40,41,42)[i],.45),T('S08',q),.26); M(snap(),T('S08',q+.2),.10,.25)           # tiptoeing
club(T('S09'),T('S11',.25),1.,k0=16,tune=.35); cut(T('S11',.27)); club(T('S11',.75),T('S12',.60),1.,k0=1,tune=.45); cut(T('S12',.62))
M(mute(67,.5,-1.),T('S12',1.2),.11); M(mute(66,.45,0),T('S12',1.75),.10); [M(mute(m,.62 if m==58 else .26,0),T('S12',2.12+.22*i),.10) for i,m in enumerate((63,61,58))]
club(T('S13'),T('S14',.40),1.1,k0=0,tune=.5,horn_=.2); cut(T('S14',.45)); club(T('S15'),T('S16',.45),1.,k0=8,tune=.2,snaps=.8); cut(T('S16',.47)); sting(T('S16',1.40),.65,-2)
club(T('S17'),T('S18',.18),1.,k0=16,tune=.2); cut(T('S18',.2)); M(strings((60,61),1.3,1.,.4,1.),T('S18',.25),.045); cut(T('S18',1.70)); sting(T('S18',2.05),.5,3)
M(bass(36,.5),T('S19',1.0),.3); [M(bass(m,.45),T('S19',1.75+.22*i),.22) for i,m in enumerate((38,39,40,41))]
for i,q in enumerate((1.05,1.75,2.45,3.25)): M(pluck(60+(0,3,6,9)[i],.9,.25),T('S20',q+.02),.30,.2); M(bass(36+(0,3,6,9)[i],.5),T('S20',q+.02),.26)
M(strings((69,70),.45,1.,.1,1.),T('S20',3.28),.04)
club(T('S21'),T('S23',.40),1.15,k0=0,tune=.0,horn_=.65); cut(T('S23',.41)); M(strings((60,64,67,72),1.7,1.,.1),T('S23',.95),.05); [M(vibe(m,1.),T('S23',.95+.09*i),.06,.2) for i,m in enumerate((72,76,79,84))]; cut(E('S23')); [M(brush(.05),T('S24',.07*i),.03+.006*i) for i in range(13)]; cut(T('S24',.95))
M(pluck(84,.5,.3),T('S24',1.38),.10,.2); M(mute(60,.42,-2.),T('S24',2.33),.12); M(strings((48,49),3.6,1.,1.2,1.),T('S25'),.05); M(bass(31,1.4),T('S26',.5),.42); M(strings((36,43,48),1.7,1.,1.2,1.),T('S26',.25),.075); [M(strings((67+i,68+i),.5,1.,.3),T('S26',.55+.27*i),.03) for i in range(5)]; cut(E('S26'))
for i in range(9): M(bass(36+(i%2),.4),T('S27',1.05+.30*i),.20+.01*i)                                      # and then nothing, on purpose
M(strings((36,43),1.3,1.,.6,.6),T('S27',2.4),.05); cut(T('S27',3.72)); M(mute(63,.3,-1.),T('S28',.10),.10); M(mute(60,.4,-1.),T('S28',.40),.10)
[M(bass(m,.5),T('S28',1.35+.33*i),.26) for i,m in enumerate((43,41,39,38))]; cut(T('S28',2.64))
sl=((0,60),(1,67),(2,70),(3,63),(4,58),(5,65),(6,68),(7,62),(8,60),(9,67),(10,72)); [M(vibe(m+12,2.2),T('S30',.10+q*.62),.045,.15) for q,m in sl]; M(strings((48,55,63,70),4.2,1.,1.2),T('S30'),.035); M(strings((41,56,60,68),3.2,1.,1.),T('S30',3.0),.030)          # a lullaby made of the same tune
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
