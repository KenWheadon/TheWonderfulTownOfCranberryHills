"""mix.py OUT.wav : IN-FLIGHT MEAL soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import sys,os,subprocess,re,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SR=44100; END=3.0; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); D={s['id']:s['s'] for s in SHOTS}; A0={s['id']:s.get('a',0)/24 for s in SHOTS}; E=lambda s:START[s]+D[s]; pi=np.pi
def T(s,t=0.):
    """when the moment t of a scene comes in the film. A cue in a part that was cut away goes far past the end, where put() drops it"""
    q=t if t<=.1 else t-A0[s]; return START[s]+q if -.02<=q<=D[s]+.02 else 1e5
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    if t>9e4: return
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
def gulp(t,g):
    """down it goes: two round drops, the second lower"""
    for q,f0,f1,k in((0,210,520,.8),(.13,420,150,1.)): d=.13; x=X(d); f=f0*(f1/f0)**(x/d); lay(fade(np.sin(2*pi*np.cumsum(f)/SR)*np.sin(pi*x/d)**.7+.15*band(noise(d),900,300),.01,.03),t+q,g*k)
def flop(t,g): d=.3; x=X(d); lay(fade(room(filt(noise(d),120,1900)*np.exp(-x*22)+1.3*np.sin(2*pi*np.cumsum(150*np.exp(-x*12)+55)/SR)*np.exp(-x*15),.4,.15),.001,.06),t,g)
def impact(t,g): d=.45; x=X(d); lay(fade(room(np.tanh(2.5*(np.sin(2*pi*np.cumsum(120*np.exp(-x*20)+48)/SR)*np.exp(-x*11)+.6*filt(noise(d),300,5200)*np.exp(-x*45))),.6,.2),.0006,.1),t,g)
def blorf(t,g,pan=0.):
    """a jar giving up"""
    d=.42; x=X(d); f=150-70*x/d+22*np.sin(2*pi*17*x); s_=2*((np.cumsum(f)/SR)%1)-1; lay(fade(room(band(s_,330+260*x.mean(),170)+.5*band(s_,800,200)*(x<.2)+.35*filt(noise(d),200,1500)*(.5+.5*np.sin(2*pi*21*x)),.3,.1)*1.,.006,.15),t,g,pan)
# ---- voices: rumble out, consonants up, every line at one level
LV={'b7':1.15,'t1':1.3}; SP=[]
def clear(a):
    X_=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); g=(1-1/(1+(q/90)**6))*(1+.55*np.exp(-((np.log2(np.maximum(q,1)/3400))/.8)**2)); a=np.fft.irfft(X_*g,len(a)); k=int(.03*SR); e=np.sqrt(np.convolve(a**2,np.ones(k)/k,'same'))+1e-6; r=np.percentile(e,92); return a*np.clip((r/np.maximum(e,.12*r))**.35,.6,1.9)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=clear(load('vo/'+n)); a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.17
        big=n in('b6','b7','b8','t1')          # out of a whale
        if big: a=room(a,.9,.30,90,1800)+0; a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.17
        if n in('c2','c3','c4'): m=filt(a,420,3600); a=.35*a+m*1.15; a=np.tanh(a*4)/4; a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.17       # the captain has his microphone
        SP.append((n,T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.35,.04,300,4000),.004,.05),T(s['id'],t),LV.get(n,1.),{'n':-.15,'b':.08,'a':-.08,'t':-.05}.get(n[0],0.))
# ---- effects
def tok(t,g=.4,f=520,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*f*x)*np.exp(-x*55)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*90)+.4*filt(noise(d),500,4000)*np.exp(-x*120),.4,.15),.0006,.03),t,g*.5,pan)
def ding(t,g=.4,f=2090,pan=.1): put(fx,fade(room(ring((f,f*2.74,f*5.3),1.8,3.2,[1,.5,.2]),1.2,.25),.0008,.3),t,g*.5,pan)
def shing(t,g=.3,d=.7,pan=.1): x=X(d); put(fx,fade(room(sum(np.sin(2*pi*f*x*(1+.012*x/d))*np.exp(-x*(5+i))/(1+.4*i) for i,f in enumerate((2950,4180,5630,7400)))+.5*filt(noise(d),3500,9000)*np.exp(-x*14),.8,.2),.02,.15),t,g*.3,pan)
def swish(t,g=.3,d=.16,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1200,7000)*np.sin(pi*x/d)**2,.01,.02),t,g*.4,pan)
def slapw(t,g=.5,pan=0.,f=240):
    """something wet and flat arrives"""
    d=.22; x=X(d); put(fx,fade(room(filt(noise(d),250,3400)*np.exp(-x*42)+1.1*np.sin(2*pi*np.cumsum(f*np.exp(-x*17)+60)/SR)*np.exp(-x*24),.35,.12),.0008,.04),t,g*.5,pan)
def step(t,g=.3,pan=0.): d=.18; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(90*np.exp(-x*9)+45)/SR)*np.exp(-x*28)+.35*filt(noise(d),250,1800)*np.exp(-x*60),.6,.2),.001,.04),t,g*.6,pan)
def poof(t,g=1.):
    d=1.3; x=X(d); n_=noise(d); lay(fade(room(filt(n_,60,420)*np.exp(-x*8)*2.2+filt(n_,400,5000)*(np.exp(-x*30)*1.2+.35*np.exp(-x*4))+1.2*np.sin(2*pi*np.cumsum(170*np.exp(-x*16)+45)/SR)*np.exp(-x*9),.9,.25),.002,.3),t,.21*g); [put(fx,fade(ring((1800*1.12**i,3300*1.12**i),.9,5),.001,.2),t+.05+.055*i,.055*g,.4*(-1)**i) for i in range(8)]
def quack(t,g=.3,pan=.4):
    d=.17; x=X(d); f=310*(1-.35*x/d); p=np.cumsum(f)/SR; s=2*(p%1)-1; put(fx,fade(room((band(s,1150,260)*1.3+band(s,2500,420)*.8+.2*band(s,500,150))*np.sin(pi*np.minimum(1,x/d*1.15))**.5,.4,.12),.008,.03),t,g,pan)
def loop(a,z,f,g,i=.15,o=.15):
    """a bed of sound between two moments. f(n,x) makes it"""
    d=z-a; q=f(d); q=q/ (np.sqrt(np.mean(q**2))+1e-9); put(fx,fade(q[:int(d*SR)],i,o),a,g)
def wind(d): x=X(d); n_=noise(d); return (band(n_,520,260)*(1+.5*np.sin(2*pi*.45*x+1))+.55*band(n_,1300,500)*(1+.6*np.sin(2*pi*.31*x)))[:len(x)]+.6*filt(n_,60,300)[:len(x)]
def breeze(d): x=X(d); return (filt(noise(d),120,700)*(1+.4*np.sin(2*pi*.3*x)))[:len(x)]
def hum(d): x=X(d); return filt(noise(d),50,420)[:len(x)]+.3*np.sin(2*pi*118*x)
def jet(d): x=X(d); return filt(noise(d),60,1500)[:len(x)]+.5*np.sin(2*pi*np.cumsum(900+300*x/d)/SR)*.5
def waves(d): x=X(d); return filt(noise(d),150,2600)[:len(x)]*(.45+.55*np.sin(2*pi*.22*x)**2)+.6*filt(noise(d),40,220)[:len(x)]
def flap(a,z,rate,g=.10,pan=0.,ph=0.):
    """regular human arms in regular sleeves: a soft whoosh on every beat"""
    t=a+(.25-ph)/rate
    while t<min(z,9e4)-.05: d=.20; x=X(d); w=filt(noise(d),170,1500)*np.sin(pi*x/d)**2; put(fx,fade(w/loud(w),.02,.05),t-.05,g*rng.uniform(.85,1.1),pan); w=filt(noise(.12),500,2600)*np.sin(pi*X(.12)/.12)**2; put(fx,w/loud(w),t+.5/rate-.04,g*.45,pan); t+=1/rate
def wings(a,z,rate,g=.05,pan=0.):
    t=a
    while t<z: d=.09; w=filt(noise(d),700,4200)*np.sin(pi*X(d)/d)**2; put(fx,w/loud(w),t,g*rng.uniform(.7,1.2),pan); t+=1/rate
def boom(t,g=1.):
    d=3.4; x=X(d); n_=noise(d); a=np.tanh(3*(1.6*np.sin(2*pi*np.cumsum(95*np.exp(-x*5)+30)/SR)*np.exp(-x*2.1)+filt(n_,30,900)*np.exp(-x*2.4)*1.6+filt(n_,900,7000)*np.exp(-x*9)*.9)); put(fx,fade(room(a,2.6,.35,60,1800),.001,.6),t,.62*g)
    for i in range(16): q=rng.uniform(.15,1.9); put(fx,fade(room(ring((rng.uniform(500,2600),rng.uniform(2600,5200)),.4,13),.5,.2),.001,.1),t+q,.05*g*np.exp(-q),rng.uniform(-.6,.6))
def slide(t,d,f0,f1,g=.10): x=X(d); f=f0*(f1/f0)**(x/d); put(fx,fade(np.sin(2*pi*np.cumsum(f*(1+.012*np.sin(2*pi*7*x)))/SR)+.15*np.sin(4*pi*np.cumsum(f)/SR),.03,.08),t,g)
def snore(t,g=.10,pan=.35):
    d=.75; x=X(d); u=x/d; a=(2*((np.cumsum(62+14*u)/SR)%1)-1); a=band(a,420,260)+.7*band(a,900,300); put(fx,fade((a/loud(a))*(.55+.45*np.sign(np.sin(2*pi*24*x)))*np.sin(pi*u)**.7,.04,.1),t,g,pan); d=.55; x=X(d); put(fx,fade(band(noise(d),1500,420)*np.sin(pi*x/d)**1.5,.03,.1)*.9/3,t+.85,g*.9,pan)
def cluck(t,g=.12,pan=.1):
    for q,f,d in((0,620,.06),(.13,680,.06),(.27,900,.19)): x=X(d); p=np.cumsum(f*(1+.35*np.sin(pi*x/d)))/SR; s=2*(p%1)-1; put(fx,fade(band(s,1500,500)+.6*band(s,2700,600),.006,.03)*1.2,t+q,g,pan)
def moan(t,d,f0,f1,g=.16):
    x=X(d); u=x/d; f=f0+(f1-f0)*np.sin(pi*u)**1.3+3*np.sin(2*pi*5*x); p=2*pi*np.cumsum(f)/SR; a=np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p)+.12*np.sin(5*p); put(fx,fade(room(a,2.4,.45,80,2500),.15,.35),t,g*.5)
def splash(t,g=1.):
    d=3.; x=X(d); n_=noise(d); a=filt(n_,90,900)*np.exp(-x*3)*1.8+filt(n_,700,7000)*(np.exp(-x*2.2)*.9*np.minimum(1,x/.05))+1.5*np.sin(2*pi*np.cumsum(70*np.exp(-x*6)+34)/SR)*np.exp(-x*4); put(fx,fade(room(np.tanh(1.6*a),1.8,.25),.002,.7),t,.40*g); [tok(t+rng.uniform(.8,2.6),.10,rng.uniform(700,1500),rng.uniform(-.5,.5)) for _ in range(16)]
def spout(t,g=.3): d=1.2; x=X(d); put(fx,fade(filt(noise(d),700,6000)*np.minimum(1,x/.05)*np.exp(-x*2.6)/2.5,.01,.3),t,g)
def crunch(t,g=.3): d=.14; x=X(d); w=filt(noise(d),500,5200)*np.exp(-x*30)*(.6+.4*np.sign(np.sin(2*pi*55*x))); put(fx,fade(w,.001,.03)/loud(w)*.3,t,g)
def dong(t,g=.3): put(fx,fade(room(ring((659,1318,1977),1.2,3.2,[1,.35,.12]),.8,.2),.004,.3),t,g*.4); put(fx,fade(room(ring((523,1046,1569),1.4,2.8,[1,.35,.12]),.8,.2),.004,.3),t+.34,g*.4)
fl=lambda s,rate,g=.10,a=0.,z=None,pan=0.: flap(T(s,a),T(s,z) if z else E(s),rate,g,pan)
# the morning
loop(0,E('S02'),breeze,.022,.4,.3); fl('S01',2.3,.13); fl('S02',2.2,.11); [put(fx,fade(ring((2600+300*i,3900+200*i),.12,22),.004,.03),T('S01',.15+q),.035,-.5) for i,q in enumerate((0,.16,.29,3.2,3.35))]; loop(0,E('S01'),lambda d:filt(noise(d),2500,8000)*(.5+.5*np.sin(2*pi*11*X(d))),.006)
# on board
loop(T('S03'),E('S03'),hum,.030,.03,.03); dong(T('S03',.02),.35); snore(T('S03',1.25),.055); snore(T('S03',3.05),.05); tok(T('S03',2.0),.08,900)
loop(T('S04'),E('S04'),lambda d:jet(d)*np.interp(X(d),[0,1.2,d],[.25,1.,.8]),.060,.05,.03); fl('S04',2.4,.11); [swish(T('S04',q),.30,.45,p) for q,p in((1.0,-.3),(1.9,.3),(2.9,0))]
loop(T('S05'),E('S05'),hum,.028,.03,.03); [tok(T('S05',q),.10,1700) for q in(.1,1.8)]; rub=lambda t,d,g=.2,r=5.:put(fx,fade(filt(noise(d),700,4500)*np.abs(np.sin(pi*r*X(d)))**1.5,.02,.05),t,g*.35); rub(T('S05',.28),.3,.14,2)
loop(T('S06'),E('S06'),jet,.022,.03,.03); fl('S06',2.8,.12); rub(T('S06',.25),.3,.14,2)
loop(T('S07'),T('S07',1.40),jet,.045,.03,.01); fl('S07',2.6,.06,z=1.0); swish(T('S07',1.02),.5,.4); boom(T('S07',1.40))
loop(T('S08'),E('S08'),breeze,.020,.5,.05); fl('S08',2.3,.13,a=.3); put(fx,fade(ring((1900,2900,4300),.9,4),.002,.2),T('S08',.95),.06,.5); slide(T('S08',2.75),.7,1500,500,.018)
# falling
for a,z in(('S09','S11'),('S13','S14'),('S16','S22B'),('S24','S25')): loop(T(a),E(z) if z!='S22B' else T('S22B',1.85),wind,.050,.06,.06)
loop(T('S12'),E('S12'),wind,.030,.05,.05); loop(T('S15'),E('S15'),breeze,.024,.05,.05)
tok(T('S09',.40),.16,1900); [slide(T('S09',q),1.2,900+i*160,420,.012) for i,q in enumerate((.2,1.6,3.0))]; dong(T('S10',.05),.30); snore(T('S10',1.45),.055); snore(T('S10',3.2),.05)
slide(T('S11',.0),.55,2100,620,.05); swish(T('S11',.25),.8,.4); shing(T('S11',.72),.55); shing(T('S11',.80),.4); [swish(T('S12',.34+.05*i),.55,.18,.3*(-1)**i) for i in range(6)]
swish(T('S13',.35),.5,.3,-.3); slapw(T('S13',.62),.35,0,330); [crunch(T('S13',q),.10) for q in(.80,.95,1.1)]; gulp(T('S13',1.12),.07); poof(T('S13',1.30),1.1); quack(T('S13',1.95),.30,.1); quack(T('S13',2.2),.24,.1); wings(T('S13',1.45),E('S13'),4.2,.05)
for i,b in enumerate((.62,.98,1.34)): swish(T('S14',b-.45),.4,.25,(-.5,0,.5)[i]); gulp(T('S14',b-.14),.05); poof(T('S14',b),.85); quack(T('S14',b+.55+.1*i),.26,(-.5,0,.5)[i])
wings(T('S14',.8),E('S14'),7,.04); wings(T('S15'),E('S15'),9,.045); [quack(T('S15',q),.09,p) for q,p in((.2,-.5),(3.55,.5),(3.7,-.3))]; dong(T('S15',.0),.30)
for i,b in enumerate((.95,1.15,1.35)): swish(T('S16',b-.45),.4,.25,(-.5,0,.5)[i]); poof(T('S16',b),.85)
cluck(T('S16',2.2),.16); snore(T('S16',2.35),.05,.5); swish(T('S18',.0),.7,.4); fl('S18',2.3,.11,a=.3); snore(T('S19',.75),.055,.5); [tok(T('S19',1.35+.095*i),.09,520+60*(i%2),-.4) for i in range(13)]
wings(T('S20'),E('S20'),11,.07); cluck(T('S20',.08),.14); fl('S21',3.0,.15); [swish(T('S22',.10+.22*i),.5,.25,(-.4,0,.4)[i]) for i in range(3)]; fl('S22',2.3,.11,z=.8); cluck(T('S22',1.0),.12); snore(T('S22B',.35),.05,.5)
[tok(T('S22B',q),.13,f,p) for q,f,p in((.24,1100,-.4),(.76,1300,.4))]; slide(T('S22B',1.85),.70,1700,260,.11); loop(T('S23'),E('S23'),lambda d:wind(d)*np.interp(X(d),[0,d],[.7,1.5]),.075,.03,.03); cluck(T('S23',.3),.12); cluck(T('S23',1.2),.12)
shing(T('S24',.45),.35); rub(T('S24',.35),.4,.3,2); impact(T('S24',.78),.10); [crunch(T('S25',q),.28) for q in(.40,.46,.55,.66,.76)]; poof(T('S25',.95),2.0); boom(T('S25',.95),.35)
loop(T('S26'),E('S26'),wind,.052,.2,.05); moan(T('S26',.25),1.3,95,190,.24); [swish(T('S26',.4+.38*i),.35,.4,.4*(-1)**i) for i in range(7)]
loop(T('S27'),E('S27B'),wind,.036,.05,.05); swish(T('S27',.02),.35,.3); [tok(T('S27',.02+.07*i),.05,1500+70*i) for i in range(5)]; snore(T('S27B',2.6),.05,-.3)
for s in('S28','S29','S29B','S30'): loop(T(s),E(s),breeze,.030,.05,.05); [put(fx,fade(filt(noise(.9),70,420)*np.sin(pi*X(.9)/.9)**2,.1,.2),T(s,.1+1.33*i),.13) for i in range(3)]
moan(T('S28',.6),1.6,120,210,.13); [quack(T('S28',q),.10,p) for q,p in((.4,-.5),(1.3,.3),(2.5,-.2))];  swish(T('S30',.5),.8,.4); swish(T('S30',.98),.9,.3,.4); moan(T('S30',1.35),1.1,120,260,.16)
slide(T('S31',.0),.60,900,300,.05); splash(T('S31',.62),1.15); splash(T('S31',1.04),.5); loop(T('S31',1.0),T('S35',.2),waves,.022,.8,.8); loop(T('S35',.0),E('S35'),waves,.010,.5,.3)
spout(T('S32',2.92),.42); [quack(T('S32',q),.09,p) for q,p in((.1,.3),(3.75,-.4))]; fl('S33',2.3,.09,pan=-.4); fl('S34',2.3,.13,z=3.0); flap(T('S34',3.05),E('S34'),4.5,.18); swish(T('S34',3.12),.8,.55); snore(T('S35',.0),.10,-.1); shing(T('S35',.98),.0); rub(T('S35',.95),.30,.35,3); tok(T('S35',1.22),.16,420); moan(T('S35',.98),.42,105,150,.035)
# ---- music
def pluck(m,d=1.6,br=.55,g=1.):
    """a steel string"""
    f=hz(m); P=int(SR/f); b=rng.uniform(-1,1,P); b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br; n=int(d*SR); o=np.empty(n); prev=0.; damp=.996 if m<55 else .993
    buf=b.copy()
    k=0
    while k<n:
        e=min(P,n-k); o[k:k+e]=buf[:e]; buf=damp*(.5*buf+.5*np.roll(buf,1)); k+=P
    return fade(o,.001,.12)*g
def twang(m,d=1.6,g=1.):
    a=pluck(m,d,.8); t=X(d)[:len(a)]; return (a*(1+.28*np.sin(2*pi*5.8*t)))*g
def whistle(m,d,g=1.,bend=.0): t=X(d); f=hz(m)*2**((bend*np.exp(-t*7))/12)*(1+.008*np.sin(2*pi*5.4*t)*np.minimum(1,t*3)); return fade(np.sin(2*pi*np.cumsum(f)/SR)+.05*filt(noise(d),1500,5000)[:len(t)],.05,.12)*g
def harp(m,d,g=1.): t=X(d); f=hz(m)*(1+.007*np.sin(2*pi*5*t)*np.minimum(1,t*2))*(1-.02*np.exp(-t*9)); p=2*pi*np.cumsum(f)/SR; return fade(filt(sum(np.sin(k*p)/k**.7 for k in range(1,14)),250,3800)*(1+.35*np.sin(2*pi*6.1*t)),.06,.14)*g*.35
def low(m,d,g=1.,a=.4): t=X(d); f=hz(m); p=2*pi*f*t; return fade(sum(np.sin(k*p+k)/k**1.4 for k in range(1,7)),min(a,d/3),min(.4,d/3))*g
def drum(g=1.,f=62,d=.7): t=X(d); return fade(np.sin(2*pi*np.cumsum(f*(1+1.1*np.exp(-t*30)))/SR)*np.exp(-t*6)+.15*filt(noise(d),100,900)*np.exp(-t*40),.001,.1)*g
def bellt(m,d=3.,g=1.): f=hz(m); return fade(room(ring((f,f*2.0,f*2.76,f*4.1,f*5.4),d,1.3,[1,.6,.45,.25,.12]),1.5,.3),.002,.6)*g
def strum(ms,g=1.,d=2.4): n=int((d+.2)*SR); o=np.zeros(n); [o.__setitem__(slice(int(.018*i*SR),int(.018*i*SR)+int(d*SR)),o[int(.018*i*SR):int(.018*i*SR)+int(d*SR)]+pluck(m,d,.6)) for i,m in enumerate(ms)]; return o*g
def koto(m,d=2.2,g=1.,bend=0.):
    a=pluck(m,d,.72); x=X(d)[:len(a)]; a=a+.25*np.sin(2*pi*hz(m)*2*x)*np.exp(-x*6)*abs(a).max()
    if bend: a=np.interp(np.cumsum(2**(bend*np.clip((x-.18)/.22,0,1)/12)),np.arange(len(a)),a,right=0)
    return room(a,1.6,.30)*g
def shaku(m,d,g=1.,b=-1.2): x=X(d); f=hz(m)*2**(b*np.exp(-x*8)/12)*(1+.011*np.sin(2*pi*4.8*x)*np.clip((x-.35)*2,0,1)); p=2*pi*np.cumsum(f)/SR; a=np.sin(p)+.16*np.sin(2*p)+.10*np.sin(3*p)+.35*band(noise(d),hz(m),160)[:len(x)]+.10*filt(noise(d),1500,5000)[:len(x)]; return room(fade(a,.09,min(.3,d/3)),2.0,.4)*g
def reed(m,d,g=1.): x=X(d); f=hz(m)*(1+.006*np.sin(2*pi*5.2*x)*np.clip(x*4-1,0,1)); p=2*pi*np.cumsum(f)/SR; a=sum(np.sin(k*p)*w for k,w in((1,.55),(2,1.),(3,.8),(4,.45),(5,.3),(6,.15))); return room(fade(filt(a,90,2200),.03,min(.09,d/3)),.8,.18)*g*.42
def pizz(m,g=1.): return room(pluck(m,.42,.25),.7,.22)*g
def strings(ms,d,g=1.,a=.5,trem=0.): x=X(d); y=sum(sum(np.sin(2*pi*hz(m)*(1+s)*k*x+7*s*1e3+k)/k**1.5 for k in range(1,8)) for m in ms for s in(-.0022,.0017)); y=y*(1-.45*trem*(.5+.5*np.sin(2*pi*11*x))); return room(fade(filt(y,100,3800),min(a,d/2),min(.5,d/3)),1.6,.35)*g/len(ms)**.7
def taiko(g=1.,f=58,d=1.2): x=X(d); return room(fade(np.tanh(1.5*(np.sin(2*pi*np.cumsum(f*(1+1.0*np.exp(-x*34)))/SR)*np.exp(-x*4.6)+.5*filt(noise(d),150,2400)*np.exp(-x*55))),.001,.2),1.4,.3)*g
def gong(d=3.2,g=1.): x=X(d); return fade(sum(np.sin(2*pi*f*x+i)*np.exp(-x*(1.0+.33*i)) for i,f in enumerate((131,196,262,349,440,587)))/3*np.minimum(1,x/.006),.002,.8)*g
def roll(ms,g=1.,gap=.035): return lambda t:[M(koto(m,2.4),t+gap*i,g*(.8+.2*i/len(ms)),.25-.08*i) for i,m in enumerate(ms)]
M=lambda a,t,g=1.,p=0.: put(mu,a,t,g,p)
def cut(t): i=int(t*SR); mu[i-441:i]*=np.linspace(1,0,441)[:,None]; mu[i:]=0
def vibe(m,d=1.3,g=1.): f=hz(m); x=X(d); return fade((np.sin(2*pi*f*x)+.25*np.sin(8*pi*f*x)*np.exp(-x*9))*np.exp(-x*2.2)*(1+.18*np.sin(2*pi*5.5*x)),.003,.1)*g
def brush(d=.09,g=1.): return fade(filt(noise(d),3500,9000)*np.exp(-X(d)*30),.001,.02)*g
def muzak(a,z,g=1.,k0=0):
    """what an airline plays while you wait"""
    B_=.46; ch=((60,64,67,71),(57,60,64,67),(62,65,69,72),(55,59,62,65)); tu=(76,None,74,72,None,71,72,None, 72,None,71,69,None,67,64,None, 69,None,72,74,None,77,76,None, 74,None,71,67,None,69,71,None)
    i=k0; t=a
    while t<z-.1:
        c=ch[(i//8)%4]; d=min(1.2,z-t+.05)
        if i%8 in(0,3,6): [M(fade(np.sin(2*pi*hz(m)*X(.28))*np.exp(-X(.28)*6),.004,.05),t,.030*g,.2) for m in c]
        if i%4 in(0,3): M(fade(low(c[0]-24,.36),.01,.08),t,.11*g)
        M(brush(),t,(.05 if i%2 else .03)*g,-.2)
        if tu[i%32]: M(vibe(tu[i%32],d),t,.070*g,.1)
        t+=B_/2; i+=1
def horn(m,d,g=1.): x=X(d); f=hz(m); p=2*pi*np.cumsum(f*(1+.004*np.sin(2*pi*5*x)*np.clip(x*2-.5,0,1)))/SR; e=np.minimum(1,x/.07); a=sum(np.sin(k*p)*np.exp(-(k-1)*(.55+.35*(1-e)))for k in range(1,9)); return room(fade(a*e,.02,min(.2,d/3)),1.6,.3)*g*.4
def theme(a,z,g=1.,up=0,b=.36):
    """the flying theme: brass, strings and a drum. He would say there is no such theme"""
    tu=((0,1.5,62),(1.5,.5,66),(2,2,69),(4,1.5,74),(5.5,.5,73),(6,2,69),(8,1.5,71),(9.5,.5,69),(10,1,66),(11,1,64),(12,4,69)); ch=((0,(50,57,62,66)),(4,(55,62,67,71)),(8,(52,59,64,67)),(12,(45,57,61,64)))
    for q,d,m in tu:
        if a+q*b<z: M(horn(m+up,min(d*b+.12,z-a-q*b+.05)),a+q*b,.105*g,-.1)
    for q,c in ch:
        if a+q*b<z: M(strings([m+up for m in c],min(4*b+.3,z-a-q*b+.1),1.,.12),a+q*b,.075*g)
    for i in range(16):
        if a+i*b<z: M(taiko(1.,62 if i%4 else 52,.5),a+i*b,(.24 if i%4==0 else .10)*g); M(pizz(ch[(i//4)%4][1][i%3]+up+12),a+i*b+b/2,.10*g,.3)
a=T('S01'); M(strings((50,57),3.7,1.,1.2),a,.030)
for q,m,b in((.10,74,0),(.45,69,0),(.85,67,0),(1.85,63,1.),(2.75,62,0),(3.0,67,0),(3.2,69,0),(3.4,74,0)): M(koto(m,2.2,1.,b),a+q,.24,.15)
theme(T('S02',.0),E('S02')-.02,1.05); cut(E('S02'))
muzak(T('S03'),E('S03'),1.25); cut(E('S03'))
M(strings((50,51),3.7,1.,.8,1.),T('S04'),.055); [M(pizz(m),T('S04',q),.26) for q,m in((1.0,62),(1.12,63),(1.9,67),(2.02,66),(2.88,62),(3.0,61))]; M(low(38,3.5,1.,1.),T('S04'),.09); M(reed(55,.3),T('S05',.05),.13); M(reed(59,.3),T('S05',1.65),.13); M(reed(62,.3),T('S06',.05),.13); M(reed(55,.4),T('S06',1.6),.13)
M(pizz(62),T('S07',.35),.22); M(pizz(62),T('S07',.70),.22); cut(T('S07',1.40)); M(koto(62,2.4),T('S08',2.80),.26); M(koto(63,2.,1.,-1.),T('S08',2.86),.18,.1)
muzak(T('S09'),E('S10')-.02,1.15,8); cut(E('S10'))
M(taiko(1.2,50,1.5),T('S11',.60),.62); M(gong(3.,1.),T('S11',.60),.17); M(shaku(74,.8),T('S11',.72),.08,-.2); roll((38,45,50,57,62),.28)(T('S11',2.05)); [M(taiko(1.,70,.4),T('S12',.10*i),.12+.02*i) for i in range(12)]; M(koto(74,1.6),T('S12',.42),.26)
M(strings((62,66),1.3,1.,.2,1.),T('S13'),.06); cut(T('S13',1.29)); M(koto(69,1.5),T('S13',2.1),.2); [M(koto(m,1.4),T('S14',b+.25),.22) for m,b in((62,.62),(66,.98),(69,1.34))]; M(strings((57,62,66),1.2,1.,.7),E('S14')-1.05,.055)
theme(T('S15'),E('S15')-.02,.95,0); cut(E('S15')); M(koto(62,1.),T('S16',1.0),.2); M(koto(61,1.),T('S16',1.2),.2); M(koto(57,1.4,1.,-2.),T('S16',1.42),.24); M(strings((49,50),1.6,1.,.5,1.),T('S16',1.5),.05)
muzak(T('S17'),E('S17')-.05,.85,16); cut(E('S17'))
def tick(a,z,p,g=.20,up=0): 
    t=a;k=0
    while t<z-.05: M(pizz((50,57,58,57)[k%4]+up),t,g*(1.2 if k%4==0 else .8),.3*(-1)**k); t+=p; k+=1
tick(T('S18'),E('S18'),.30,.18); tick(T('S19'),E('S19'),.27,.18,1); tick(T('S20'),E('S20'),.2,.18,2); M(strings((62,63),3.,1.,1.,1.),T('S18',.5),.028); cut(E('S20')); M(pizz(74),T('S21',1.90),.22)
M(strings((50,54,57),1.3,1.,.3),T('S22',.05),.055); cut(E('S22')); M(pizz(62),T('S22B',.30),.24,-.3); M(pizz(61),T('S22B',.82),.24,.3); M(strings((74,75,69),2.2,1.,.1,1.),T('S23'),.085); [M(taiko(1.,66,.3),T('S23',.18*i),.20) for i in range(12)]; [M(koto(86-3*i,.6),T('S23',.16*i),.18,.4*(-1)**i) for i in range(12)]; cut(E('S23'))
M(shaku(69,.9),T('S24',.05),.08); M(gong(3.,1.),T('S24',.80),.20); M(taiko(1.2,50,1.4),T('S24',.80),.55); [M(taiko(1.,74,.25),T('S25',.06*i),.05+.013*i) for i in range(15)]; cut(T('S25',.95))
[M(horn(m,1.8),T('S26',.12),.14) for m in(38,45,50)]; M(horn(37,1.2),T('S26',2.75),.14); M(taiko(1.3,44,1.8),T('S26',.1),.6); cut(E('S26'))
muzak(T('S27',.0),E('S27B')-.25,1.1,0); [M(koto(m,1.2),E('S27B')-.32+.06*i,.2) for i,m in enumerate((57,62,66,69,74))]; cut(E('S27B')+.0)
theme(T('S28'),T('S31',.60),1.25,0,.38); 
for q,d,m in((0,1.5,74),(1.5,.5,73),(2,1.6,69)): M(horn(m+5,d*.38+.12),T('S28')+16*.38+q*.38,.12); 
M(strings((55,62,67,71),1.7,1.,.1),T('S28')+16*.38,.085); [M(taiko(1.,54,.6),T('S28')+(16+i)*.38,.2) for i in range(6)]; cut(T('S31',.62))
M(strings((50,57,62,66),4.2,1.,1.4),T('S31',1.6),.042); [M(koto(m,2.4),T('S32',q),.16,.2) for q,m in((.05,62),(3.5,69),(3.75,74))]; cut(E('S32')+.02)
M(pizz(62),T('S33',2.62),.0); M(koto(74,2.4),T('S34',2.95),.18,.1); M(koto(69,2.4),T('S34',3.12),.18,-.1)
# the end card
e=TOTAL+.02; dong(e,.45); muzak(e+.55,TOTAL+END-.9,1.2,0); [M(vibe(m,2.),TOTAL+END-.95,.06) for m in(60,64,67,72)]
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
mu=carve(mu*float(os.environ.get('MU','1.15')),.34); fx=carve(fx*float(os.environ.get('FX','1.0')),.26); out=vo*1.12+mu+fx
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
