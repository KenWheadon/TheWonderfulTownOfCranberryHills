"""mix.py OUT.wav : HOLD THE PASTRAMI soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SR=44100; END=3.6; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t=0.:START[s]+t; D={s['id']:s['s'] for s in SHOTS}; E=lambda s:START[s]+D[s]; pi=np.pi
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
def gulp(t,g):
    """down it goes: two round drops, the second lower"""
    for q,f0,f1,k in((0,210,520,.8),(.13,420,150,1.)): d=.13; x=X(d); f=f0*(f1/f0)**(x/d); lay(fade(np.sin(2*pi*np.cumsum(f)/SR)*np.sin(pi*x/d)**.7+.15*band(noise(d),900,300),.01,.03),t+q,g*k)
def flop(t,g): d=.3; x=X(d); lay(fade(room(filt(noise(d),120,1900)*np.exp(-x*22)+1.3*np.sin(2*pi*np.cumsum(150*np.exp(-x*12)+55)/SR)*np.exp(-x*15),.4,.15),.001,.06),t,g)
def impact(t,g): d=.45; x=X(d); lay(fade(room(np.tanh(2.5*(np.sin(2*pi*np.cumsum(120*np.exp(-x*20)+48)/SR)*np.exp(-x*11)+.6*filt(noise(d),300,5200)*np.exp(-x*45))),.6,.2),.0006,.1),t,g)
def blorf(t,g,pan=0.):
    """a jar giving up"""
    d=.42; x=X(d); f=150-70*x/d+22*np.sin(2*pi*17*x); s_=2*((np.cumsum(f)/SR)%1)-1; lay(fade(room(band(s_,330+260*x.mean(),170)+.5*band(s_,800,200)*(x<.2)+.35*filt(noise(d),200,1500)*(.5+.5*np.sin(2*pi*21*x)),.3,.1)*1.,.006,.15),t,g,pan)
# ---- voices
LV={'s1':1.,'s2':1.,'s3':1.,'s4':1.,'s5':1.,'s6':1.,'s7':1.,'s8':1.,'s10':1.,'g1':.95,'g2':1.}; SP=[]
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.16; SP.append((T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.4,.05,300,4000),.004,.05),T(s['id'],t),LV[n],{'g':-.12}.get(n[0],0.))
# ---- effects
def tok(t,g=.4,f=520,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*f*x)*np.exp(-x*55)+.5*np.sin(2*pi*f*2.7*x)*np.exp(-x*90)+.4*filt(noise(d),500,4000)*np.exp(-x*120),.4,.15),.0006,.03),t,g*.5,pan)
def ding(t,g=.4,f=2090,pan=.1): put(fx,fade(room(ring((f,f*2.74,f*5.3),1.8,3.2,[1,.5,.2]),1.2,.25),.0008,.3),t,g*.5,pan)
def shing(t,g=.3,d=.7,pan=.1): x=X(d); put(fx,fade(room(sum(np.sin(2*pi*f*x*(1+.012*x/d))*np.exp(-x*(5+i))/(1+.4*i) for i,f in enumerate((2950,4180,5630,7400)))+.5*filt(noise(d),3500,9000)*np.exp(-x*14),.8,.2),.02,.15),t,g*.3,pan)
def swish(t,g=.3,d=.16,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1200,7000)*np.sin(pi*x/d)**2,.01,.02),t,g*.4,pan)
def slapw(t,g=.5,pan=0.,f=240):
    """something wet and flat arrives"""
    d=.22; x=X(d); put(fx,fade(room(filt(noise(d),250,3400)*np.exp(-x*42)+1.1*np.sin(2*pi*np.cumsum(f*np.exp(-x*17)+60)/SR)*np.exp(-x*24),.35,.12),.0008,.04),t,g*.5,pan)
def step(t,g=.3,pan=0.): d=.18; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(90*np.exp(-x*9)+45)/SR)*np.exp(-x*28)+.35*filt(noise(d),250,1800)*np.exp(-x*60),.6,.2),.001,.04),t,g*.6,pan)
def hoof(t,g=.3,pan=.4): tok(t,g,760,pan); tok(t+.012,g*.6,1180,pan)
def keys(t,g=.2,pan=.4): [put(fx,fade(ring((3300+310*i,5200+420*i),.35,10),.001,.08),t+.055*i,g*(.85**i)*.35,pan) for i in range(5)]
def nut(t,g=.3,pan=0.): [tok(t+q,g*k,900+60*i,pan) for i,(q,k) in enumerate(((0,1.),(.21,.55),(.36,.35),(.45,.2)))]
def breath(t,g=.5,r=1.): d=.60/r; x=X(d); u=x/d; n_=noise(d); lay(fade((band(n_,900,350)*(1-u)+band(n_,1700,600)*u+.4*filt(n_,2500,7000))*u**1.3,.03,.04),t,g*.085)
def spew(t0,d,land=None,n=6,g=1.,pan=0.):
    """sandwich meat under pressure: air, flaps, and it arrives"""
    x=X(d+.15); w=filt(noise(d+.15),350,4200)*np.interp(x,[0,.05,d,d+.15],[0,1,.7,0])*(.65+.35*np.sin(2*pi*23*x)); put(fx,w/abs(w).max(),t0,.26*g,-pan); lo=band(noise(d+.15),170,70)*np.interp(x,[0,.04,d,d+.15],[0,1,.6,0]); put(fx,lo/abs(lo).max(),t0,.38*g,-pan); blorf(t0+.02,.12*g,-pan)
    for i in range(int(d*16)): slapw(t0+.05+i/16+rng.uniform(-.02,.02),.16*g*rng.uniform(.6,1.2),pan*(.5-i/(d*16)),rng.uniform(200,420))
    if land is not None: [slapw(land+d*i/n,g*rng.uniform(.38,.55),pan,rng.uniform(190,320)) for i in range(n)]
def poof(t,g=1.):
    d=1.3; x=X(d); n_=noise(d); lay(fade(room(filt(n_,60,420)*np.exp(-x*8)*2.2+filt(n_,400,5000)*(np.exp(-x*30)*1.2+.35*np.exp(-x*4))+1.2*np.sin(2*pi*np.cumsum(170*np.exp(-x*16)+45)/SR)*np.exp(-x*9),.9,.25),.002,.3),t,.21*g); [put(fx,fade(ring((1800*1.12**i,3300*1.12**i),.9,5),.001,.2),t+.05+.055*i,.055*g,.4*(-1)**i) for i in range(8)]
def quack(t,g=.3,pan=.4):
    d=.17; x=X(d); f=310*(1-.35*x/d); p=np.cumsum(f)/SR; s=2*(p%1)-1; put(fx,fade(room((band(s,1150,260)*1.3+band(s,2500,420)*.8+.2*band(s,500,150))*np.sin(pi*np.minimum(1,x/d*1.15))**.5,.4,.12),.008,.03),t,g,pan)
def rub(t,d,g=.2,r=5.): x=X(d); put(fx,fade(filt(noise(d),700,4500)*np.abs(np.sin(pi*r*x))**1.5,.02,.05),t,g*.35)
# the room: a fridge, a little rain of city outside
t=np.arange(N)/SR; put(fx,filt(noise(N/SR+.01)[:N],50,300)*(.8+.2*np.sin(2*pi*.13*t)),0,.012); put(fx,np.sin(2*pi*100*t)*.6+np.sin(2*pi*200*t)*.3,0,.003); i=int(TOTAL*SR); fx[i:]=0
# S01, S02
tok(T('S01',.35),.25,480,-.3); rub(T('S01',2.2),.5,.10); swish(T('S02',.25),.2); gulp(T('S02',1.35),.05); poof(T('S02',1.72)); [hoof(T('S02',q),.35,.05) for q in(2.45,2.62)]; hoof(T('S02',4.55),.2,.05)
# S03 the cane
for q in(.38,1.12,1.87,2.62,3.0): tok(T('S03',q),.34,1250,.15*np.sin(q*4.2))
for i in range(6): step(T('S03',.25+.56*i),.42,.05)
swish(T('S03',.05),.25,.5); hoof(T('S03',1.9),.10,-.6)
breath(T('S04',4.12),.9); keys(T('S04',2.2),.10,.5)
# S05
spew(T('S05',.4),1.7,T('S05',.78),12,1.,.2); [shing(T('S05',q),.45*k,.6,.3) for q,k in((.78,1.),(1.32,.8),(1.88,1.))]; [nut(T('S05',q),.22,.2) for q in(1.0,1.45,1.9,2.25)]; slapw(T('S05',2.45),.35,.3)
nut(T('S06',2.3),.55)
for i in range(15): tok(T('S07',.04+i/9.),.42,430+20*(i%3)); swish(T('S07',.0+i/9.),.13,.09)
[slapw(T('S07',.2+.16*i),.12,.3*(-1)**i,380) for i in range(8)]
rub(T('S08',.0),.5,.22,1.); tok(T('S08',.52),.35,360); ding(T('S08',.62),.42)
[breath(T('S09',.25+.26*i),.34,1.7) for i in range(3)]; breath(T('S09',3.72),.9); hoof(T('S09',2.1),.12,.5); keys(T('S09',2.3),.12,.5)
spew(T('S10',.35),.6,T('S10',.55),14,1.15,-.1); [swish(T('S10',.42+.11*i),.3,.12,(-1)**i*.3) for i in range(7)]; shing(T('S10',1.12),.5); nut(T('S10',1.25),.16,.2)
breath(T('S11',1.12),.6,1.2); spew(T('S11',1.5),.5,T('S11',1.68),7,1.,-.2); [swish(T('S11',1.55+.11*i),.3,.12) for i in range(7)]; shing(T('S11',2.25),.35)
keys(T('S12',.35),.40,-.5); keys(T('S12',.80),.30,-.5); hoof(T('S12',.2),.2,-.5); spew(T('S12',1.05),.5,T('S12',1.23),7,1.,.2); [swish(T('S12',1.1+.11*i),.3,.12) for i in range(7)]; hoof(T('S12',2.1),.3,-.5)
tok(T('S13',.12),.45,300,.3); slapw(T('S13B',.60),.24,-.3,300); tok(T('S13B',.60),.2,420,-.3)
rub(T('S14',1.3),.35,.14,2.); slapw(T('S14',2.42),.18,0,420); [slapw(T('S14',q),.13,0,g) for q,g in((2.72,330),(3.12,300),(3.52,320))]; gulp(T('S14',3.78),.075); poof(T('S14',4.10),1.1)
for q in(1.25,1.55,1.9,2.2): rub(T('S15',q-.1),.24,.30,4.)
tok(T('S15',2.65),.25,640); tok(T('S15',3.0),.22,660)
quack(T('S16',.95),.55,.35)
breath(T('S17',2.72),.9)
# S18 a salmon, slowly
d=2.6; x=X(d); put(fx,fade(filt(noise(d),60,500)*np.sin(pi*x/d),.1,.3),T('S18'),.13); [step(T('S18',q),.8) for q in(.15,.95,1.75)]; [put(fx,fade(filt(noise(.35),200,900)*np.sin(pi*X(.35)/.35)**2,.05,.05),T('S18',.5+.55*i),.10,.3*(-1)**i) for i in range(4)]
slapw(T('S19',.25),1.,0,200); flop(T('S19',.25),.16); [slapw(T('S19',q),g,0,260) for q,g in((.55,.32),(.80,.22),(1.05,.14))]
shing(T('S20',.0),.30,.5); rub(T('S20',.0),.4,.18,1.); tok(T('S20',.42),.35,360); ding(T('S20',.52),.42)
# S21 the car goes home
d=3.4; x=X(d); u=(x-1.45)/.55; dop=1-.10*np.tanh(u); rpm=np.cumsum((78+26*x/d)*dop)/SR; eng=(sum(np.sin(2*pi*k*rpm+k*k)/k**.8 for k in range(1,10))*(1+.4*np.sin(2*pi*rpm/2))+.5*filt(noise(d),200,2200))/(1+u*u*.5); eng=filt(eng,60,2600); pn=np.clip(np.tanh(u)*.6-.2,-.7,.3); i=int(T('S21')*SR); q=fade(eng/abs(eng).max(),.25,.5)*.20; fx[i:i+len(q),0]+=q*(1-np.maximum(0,pn)); fx[i:i+len(q),1]+=q*(1+np.minimum(0,pn))
for q in(1.28,1.50): d=.13; x=X(d); put(fx,fade(room(filt(np.sign(np.sin(2*pi*415*x))+np.sign(np.sin(2*pi*522*x)),300,2200),.5,.25),.006,.03),T('S21',q),.055,-.35)
[breath(T('S21',.2+.28*i),.30,1.7) for i in range(3)]; breath(T('S21',4.78),.9)
# S22
swish(T('S22',.55),1.,.22); slapw(T('S22',.75),2.1,0,185); impact(T('S22',.75),.26); flop(T('S22',.76),.24); [slapw(T('S22',q),g,0,280) for q,g in((.98,.35),(1.18,.24),(1.38,.15))]; [slapw(T('S22',q),.10,0,400) for q in(1.85,2.15)]
nut(TOTAL+1.55,.5,.2)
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
M=lambda a,t,g=1.,p=0.: put(mu,a,t,g,p)
# ---- the music: a cookery programme that takes itself very seriously, and a polite bassoon
pluck_=pluck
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
# D in-sen: D Eb G A C
a=T('S01'); M(low(38,6.2,1.,1.2),a,.07); M(strings((50,57),6.0,1.,1.5),a,.028)
for q,m,b in((.15,74,0),(.55,69,0),(.95,67,0),(2.25,63,1.),(3.75,62,0),(4.45,67,0),(4.85,69,0),(5.25,74,0)): M(koto(m,2.2,1.,b),a+q,.26,.15)
M(koto(50,2.4),a+.15,.26,-.2); M(koto(43,2.4),a+3.75,.24,-.2)
i=int(T('S02',1.70)*SR); mu[i:]=0; mu[i-441:i]*=np.linspace(1,0,441)[:,None]           # poof: the band stops
M(koto(62,2.),T('S02',4.35),.24,.1)
# S03 a name
b=T('S03',1.0); M(taiko(),b,.62); M(gong(),b,.20); roll((38,45,50,55,57,62,69),.30)(b); M(shaku(74,.9),b+.30,.105,-.15); M(shaku(75,.35,1.,-.6),b+1.2,.09,-.15); M(shaku(74,1.6,1.,.4),b+1.5,.09,-.15); M(low(38,3.9),b,.08)
# the Cyclops has a bassoon
def tune(t,L,g=.19):
    for q,d,m in L: M(reed(m,d),t+q,g,.0)
M(strings((55,62,67),4.6,1.,.6),T('S04',.1),.045); tune(T('S04',.45),((0,.34,55),(.36,.34,59),(.72,.62,62),(1.42,.22,64),(1.66,.52,62),(2.24,.24,60),(2.5,.24,59),(2.76,.75,57)))
M(taiko(1.,52,1.),T('S05',.40),.5); M(strings((50,51,57),2.2,1.,.1,1.),T('S05',.4),.06)
M(koto(50,2.4),T('S06',.30),.30); M(koto(62,2.4),T('S06',.34),.28,.2); M(shaku(69,1.0),T('S06',1.85),.07,-.2); M(koto(63,1.6,1.,-1.),T('S06',3.95),.22,.1); M(low(38,4.2),T('S06',.2),.06)
for i in range(6): M(taiko(1.,70,.4),T('S07',.02+.25*i),.24); M(koto((62,63,67,69,72,74)[i],1.0),T('S07',.02+.25*i),.24,.3*(-1)**i)
M(koto(74,2.),T('S08',.62),.20)
M(strings((52,55,60),3.9,1.,.6),T('S09',1.3),.040); tune(T('S09',1.55),((0,.30,60),(.32,.55,59),(.98,.28,57),(1.28,.28,55),(1.58,.55,54)))
M(taiko(1.,52,1.),T('S10',.35),.5); M(koto(50,2.),T('S10',1.35),.28); M(koto(63,2.,1.,-1.),T('S10',1.40),.24,.2)
# more, and more, and more: tiny strings, faster and faster
def scurry(a,z,p0,p1,up=0,g=.24):
    t=a; k=0
    while t<z-.05: u=(t-a)/(z-a); M(pizz((50,57,62,63,67,63,62,57)[k%8]+up),t,g*(.7+.5*u),.3*(-1)**k); t+=p0+(p1-p0)*u; k+=1
scurry(T('S10',2.75),T('S11',1.45),.25,.19); tune(T('S11',.10),((0,.24,62),(.26,.24,60),(.52,.24,59),(.80,.5,57)),.17)
scurry(T('S11',1.5),T('S12',1.0),.17,.15,2); tune(T('S12',.10),((0,.75,64),),.17); scurry(T('S12',1.05),T('S13',.0),.14,.10,4)
M(taiko(1.1,48,1.6),T('S13',.05),.62); M(gong(3.,1.),T('S13',.05),.20); roll((38,45,50,57,62,63,69,74),.26,.05)(T('S13',.05)); M(strings((50,57,62,69),2.1,1.,.1),T('S13',.05),.06)
M(koto(74,2.),T('S13B',.62),.24); M(shaku(62,1.0),T('S13B',3.0),.07,-.15)
# S14 to be polite
M(low(38,4.3,1.,2.),T('S14'),.09); M(strings((62,63),2.0,1.,1.2,1.),T('S14',2.1),.055); M(strings((69,70),1.2,1.,.9,1.),T('S14',2.9),.05); [M(taiko(1.,50,.5),T('S14',q),g) for q,g in((.3,.20),(1.3,.24),(2.42,.40),(2.9,.24),(3.4,.28),(3.8,.34))]
i=int(T('S14',4.09)*SR); mu[i:]=0; mu[i-441:i]*=np.linspace(1,0,441)[:,None]
tune(T('S15',3.35),((0,.28,59),(.30,.75,57)),.15)
M(strings((55,59,62),3.0,1.,.5),T('S17',.1),.045); tune(T('S17',.35),((0,.42,55),(.45,.5,54),(1.05,.26,55),(1.33,.26,59),(1.61,.7,62)))
# S18 heaven opens
a=T('S18',.05); M(strings((50,57,62,66,69),2.75,1.,.35),a,.13); M(strings((74,78,81),2.6,1.,.6),a+.05,.07); [M(koto(m,2.4),a+.12+.17*i,.17,.4*(-1)**i) for i,m in enumerate((62,66,69,74,78,81,86,90,93,86,81,78))]; M(shaku(81,1.7),a+.6,.075); M(taiko(1.,48,1.8),a,.5); M(gong(3.,1.),a,.14)
i=int(T('S19',.24)*SR); mu[i:]*=0; mu[i-882:i]*=np.linspace(1,0,882)[:,None]
M(koto(50,2.4),T('S19',1.15),.30); M(koto(66,2.4),T('S19',1.19),.24,.2); M(low(38,2.6),T('S19',1.),.06); M(koto(74,2.),T('S20',.52),.20)
# S21 all is well
M(strings((55,59,62,67),4.7,1.,.6),T('S21',.3),.055); tune(T('S21',.25),((0,.24,62),(.26,.24,64),(.52,.24,66),(.78,.75,67)),.17); tune(T('S21',2.0),((0,.6,67),(.70,.24,64),(.94,.24,62),(1.18,.24,60),(1.42,.24,59),(1.66,.24,60),(1.90,.70,62)))
i=int(T('S22',.0)*SR); j=int(T('S21',4.75)*SR); mu[j:i]*=np.linspace(1,0,i-j)[:,None]; mu[i:]=0
M(koto(50,2.2),T('S22',4.20),.26,-.1); M(koto(63,2.2,1.,-1.),T('S22',4.24),.24,.1)
# the end card
e=TOTAL+.05; M(taiko(),e,.55); roll((38,45,50,55,57,62,69),.28)(e); M(gong(),e,.16); tune(e+.75,((0,.24,62),(.26,.24,59),(.52,.24,55)),.15); M(koto(74,1.8),e+2.1,.20)
# ---- together
def follow(a,att,rel):
    """how loud the voices are, seen a moment ahead, so the rest is already down when they speak"""
    k=441; n=len(a)//k+1; q=np.pad(np.abs(a).sum(1),(0,n*k-len(a))).reshape(n,k).max(1); q=np.array([q[i:i+att].max() for i in range(n)]); o=np.empty(n); y=0.
    for i,x in enumerate(q): y=max(x,y*np.exp(-1/rel)); o[i]=y
    return np.interp(np.arange(len(a))/k,np.arange(n),np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'))
talk=np.clip(follow(vo,9,22)/.17,0,1)
def carve(b,d):
    """room for the words: everything else gets softer, most of all between 700 and 5000 Hz"""
    mid=np.stack([filt(b[:,c],700,5000) for c in(0,1)],1); return b-mid*(1-d*.55)*talk[:,None]-(b-mid)*(1-d)*talk[:,None]
mu=carve(mu*float(os.environ.get('MU','1.0')),.30); fx=carve(fx*float(os.environ.get('FX','1.0')),.26); out=vo+mu+fx
def limit(a,top):
    """turns peaks down without bending them"""
    k=44; n=len(a)//k+1; q=np.pad(np.abs(a).max(1),(0,n*k-len(a))).reshape(n,k).max(1); g=np.minimum(1,top/np.maximum(q,1e-9)); g=np.array([g[max(0,i-5):i+6].min() for i in range(n)]); o=np.empty(n); y=1.
    for i,x in enumerate(g): y=x if x<y else y+(x-y)*.012; o[i]=y
    o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); return a*np.interp(np.arange(len(a))/k,np.arange(n)+.5,o)[:,None]
pk=np.abs(out).max(); out=limit(out*float(os.environ.get('GAIN','1.15')),.84)
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
import wave
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('length',N/SR,'peak',pk)
for s in SHOTS:
    i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'mix %.1f  voice %.1f  fx %.1f  music %.1f'%(r(out[i:j]),r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
