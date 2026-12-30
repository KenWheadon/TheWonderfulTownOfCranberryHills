"""mix.py OUT.wav : ARM'S LENGTH soundtrack. Voices from vo/, every effect and all the music is made here, from nothing."""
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
LV=dict(m3=1.1,m4=1.15,m7=1.1); SP=[]
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.16; far=s['id']=='S37'; SP.append((T(s['id'],t),T(s['id'],t)+len(a)/SR)); put(vo,fade(room(a,.6 if far else .4,.10 if far else .05,300,4000),.004,.05),T(s['id'],t),LV.get(n,1.)*(.85 if far else 1),{'t':-.08 if not far else -.35}.get(n[0],.05))
def sobs(t,s0,d,g,lo=0,hi=20000,o=.15): a=load('vo/sobs'); a=a/np.sqrt(np.mean(a[abs(a)>.03*abs(a).max()]**2))*.16; put(vo,fade(filt(room(a[int(s0*SR):int((s0+d)*SR)],.6,.10),lo,hi),.02,o),t,g)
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

def under(a): return filt(a,40,420)
def cash(t,g=.42,pan=.2,wet=False):
    """the register: a bell and a drawer"""
    d=1.6; x=X(d); b=ring((2090,2090*2.74,2090*5.3),d,3.4,[1,.5,.2]); w=noise(.16)*np.exp(-X(.16)*26); w=filt(w,250,3200); b[int(.05*SR):int(.05*SR)+len(w)]+=.55*w; b=room(b,1.0,.2)
    if wet: b=filt(b,60,700)*2.2*(1+.5*np.sin(2*pi*9*np.arange(len(b))/SR))
    put(fx,fade(b,.0008,.3),t,g*.5,pan)
def squeak(t,g=.3,up=1): d=.17; x=X(d); f=(620+520*np.sin(pi*x/d*.8)**2*up)*(1+.02*np.sin(2*pi*60*x)); s_=2*((np.cumsum(f)/SR)%1)-1; put(fx,fade(room(band(s_,1500,900)+.3*band(s_,3000,900),.25,.12),.01,.03),t,g*.5,-.1)
def fwop(t,g=.5,pan=0.): d=.32; x=X(d); lay(fade(room(filt(noise(d),90,1500)*np.exp(-x*20)*1.6+np.sin(2*pi*np.cumsum(120*np.exp(-x*14)+60)/SR)*np.exp(-x*16)+.35*filt(noise(d),2500,8000)*np.exp(-x*70),.5,.18),.004,.06),t,g*.40,pan)
def patter(t,d,g=.12,n=24): [put(fx,fade(filt(noise(.07),300,1800)*np.exp(-X(.07)*70)+np.sin(2*pi*(170+90*rng.random())*X(.07))*np.exp(-X(.07)*60),.001,.02),t+d*rng.random(),g*rng.uniform(.5,1.),rng.uniform(-.4,.4)) for i in range(n)]
def drip(t,g=.2,pan=0.): d=.12; x=X(d); f=700+900*(x/d)**1.5+rng.uniform(-120,160); put(fx,fade(room(np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-x*26),.6,.3),.002,.03),t,g*.5,pan)
def creak(t,d,g=.12): x=X(d); f=60+130*(x/d)**2; s_=np.sin(2*pi*np.cumsum(f*.5)/SR)>.92; put(fx,fade(room(filt(s_*rng.normal(size=len(x)),400,3000)*np.linspace(.3,1,len(x)),.4,.15),.05,.03),t,g)
def shrug(t,g=.1,pan=0.): rub(t,.35,g,1.,);
# ---- instruments and tunes, as in Business Meh's first film
hz=lambda m:440*2**((m-69)/12)
def pno(m,d,g=1.): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.4+.9*k))/k**1.25 for k in range(1,8)),.003,.08)*g
def uke(m,d=.35): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3.*k))/k**.9 for k in range(1,9)),.002,.05)
def glk(m,d=1.1): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*20))*np.exp(-t*4.5),.001,.1)
def whi(m,d): t=X(d); f=hz(m)*(1-.03*np.exp(-t*40)); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*5)))/SR)+.05*filt(noise(d),1500,5000),.03,.06)
def bs(m,d): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*3.),.005,.06)
def pizz(m,d=.45): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(8+4*k))/k**.8 for k in range(1,10))+.25*filt(noise(d),200,1800)*np.exp(-t*90),.002,.05)
def clar(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(p)+.45*np.sin(3*p)+.22*np.sin(5*p)+.08*np.sin(7*p),.02,.05)*.6
def strg(m,d,g=1.,a=.12):
    t=X(d); o=0
    for dt in(-.06,.0,.07): f=hz(m+dt); p=2*np.pi*np.cumsum(f*(1+.005*np.sin(2*np.pi*(5.3+dt*4)*t+dt*20)))/SR; o=o+sum(np.sin(k*p+k*dt*30)/k**1.35 for k in range(1,9))
    return fade(o/3,min(a,d/3),min(.18,d/3))*g
def choir(m,d,a=.25,o=.5):
    """a small choir singing aah"""
    t=X(d); y=0
    for i in range(6): f=hz(m+rng.normal(0,.09))*(1+.007*np.sin(2*np.pi*rng.uniform(4.6,6.2)*t+rng.uniform(0,6))); p=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6); y=y+sum(np.sin(k*p)/k for k in range(1,int(min(24,5200/hz(m)))+1))
    Y=np.fft.rfft(y); q=np.fft.rfftfreq(len(y),1/SR); H_=np.exp(-((q-760)/210)**2)+.55*np.exp(-((q-1180)/230)**2)+.25*np.exp(-((q-2700)/420)**2)+.35*np.exp(-(q/420)**2); y=np.fft.irfft(Y*H_,len(y)); y=y/(np.sqrt((y**2).mean())+1e-9)*.35; return fade(y,min(a,d/3),min(o,d/3))
def ad(o,a,t,g,p=0.):
    i=int(t*SR); a=a[:max(0,len(o)-i)]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
def bake(a,b,o,fin=.01,fo=.04):
    m,n=int(fo*SR),int(fin*SR); o=o[:int((b-a)*SR)].copy(); o[-m:]*=np.linspace(1,0,m)[:,None]; o[:n]*=np.linspace(0,1,n)[:,None]; i=int(a*SR); o=o[:N-i]; mu[i:i+len(o)]+=o
def stop(t): x=X(.3); put(mu,fade(filt(noise(.3),700,5000)*np.abs(np.sin(2*np.pi*(6*x+9*x*x)))*np.exp(-x*5)+.6*np.sin(2*np.pi*np.cumsum(620*np.exp(-x*7)+60)/SR),.002,.08),t,.20)
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
def tom(f,d=.28,k=16): t=X(d); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*38)))/SR)*np.exp(-t*k)+.25*filt(noise(d),200,2500)*np.exp(-t*70),.001,.03)
def low(m,d,g=1.,a=.4): return strg(m,d,g,a)
def strut(a,b,g=1.,mel=1.,bpm=112.,fo=.05,start=0):
    q=60/bpm; L=b-a; o=np.zeros((int(L*SR)+2*SR,2)); BASS=(38,41,44,45,43,41,40,37, 38,41,44,46,45,43,40,37); CH_=((53,60,64),(53,59,63),(53,60,64),(49,55,59)); M_=[(0,62,.35),(.67,65,.3),(1,68,.6),(2,67,.3),(2.67,65,.3),(3,62,.9),(5.67,60,.3),(6,61,.3),(6.67,62,1.1),(8,69,.35),(8.67,68,.3),(9,67,.5),(10,65,.3),(10.67,62,.3),(11,60,.6),(12.67,57,.3),(13,61,.4),(13.67,62,1.4)]
    for k in range(int(L/q)+1):
        ad(o,bs(BASS[(k+start)%16],.5),k*q,.42)
        if k%2: ad(o,fade(filt(noise(.05),1500,6000)*np.exp(-X(.05)*90),.001,.01),k*q,.30,.2)
        ad(o,fade(filt(noise(.12),6000,14000)*np.exp(-X(.12)*30),.001,.02),k*q,.05,-.3)
        if k%2: ad(o,fade(filt(noise(.08),6000,14000)*np.exp(-X(.08)*40),.001,.02),(k+.67)*q,.04,-.3)
        if k%4 in(1,): [ad(o,pno(m+12,.35),(k+.67)*q+.004*j,.055,.3) for j,m in enumerate(CH_[((k+start)//4)%4])]
    for r in range(int(L/(16*q))+2):
        for p,m,d in M_:
            u=(16*r+p-start)*q
            if 0<=u<L: ad(o,clar(m+12,d*q),u,.13*mel,-.15)
    bake(a,b,o*g,.005,fo)
# ---- the saddest violin in the world
def weepv(a,b,g=1.,up=0,fo=.02):
    L=b-a; o=np.zeros((int(L*SR)+2*SR,2)); q=.62; V_=[(0,81,1.5),(1.5,80,.5),(2,81,1),(3,77,1),(4,76,1.5),(5.5,74,.5),(6,76,2),(8,82,1.5),(9.5,81,.5),(10,79,1),(11,77,1),(12,76,1),(13,73,1),(14,74,2)]; AR=((50,57,62,65),(45,52,57,61),(46,53,58,62),(45,52,57,61))
    for r in range(3):
        for p,m,d in V_:
            u=(16*r+p)*q
            if u<L: n=int(d*q*1.08*SR); t=np.arange(n)/SR; f=hz(m+up)*(1-.05*np.exp(-t*16))*(1+.013*np.sin(2*np.pi*6*t)*np.minimum(1,t*4)); ph=2*np.pi*np.cumsum(f)/SR; ad(o,fade(sum(np.sin(k*ph)/k**1.2 for k in range(1,10)),.05,.08),u,.085,.1)
    for k in range(int(L/(q/2))+1): c=AR[(k//8)%4]; ad(o,pno(c[(0,1,2,3,2,1,2,1)[k%8]]+up,.9),k*q/2,.10,-.2)
    bake(a,b,o*g,.05,fo)
def sting(t,ms=(38,50,56,59,62,68),g=1.):
    for m in ms: put(mu,brass(m,.9)*np.exp(-X(.9)*2.),t,.13*g); put(mu,strg(m+12,1.0,1.,.01)*np.exp(-X(1.)*1.5),t,.05*g)
    put(mu,tom(60,.9,5),t,.7*g)
# ---- the store: a hum, a ceiling speaker that never stops, and later a great deal of liquid
t=np.arange(N)/SR; iO=int(T('S36')*SR); hum=filt(noise(N/SR+.01)[:N],60,300)*.010+.0035*(np.sin(2*pi*120*t)+.4*np.sin(2*pi*240*t)); put(fx,fade(hum[:iO],.05,.02),0); put(fx,fade(filt(noise(N/SR-T('S36')),50,220),.05,.1)*.012,T('S36')); fx[int(TOTAL*SR):]=0
def muzak(a,b,g,lo=350,hi=2600,wob=0.):
    """the tune on the ceiling speaker, one long tape, heard from a to b"""
    global TAPE
    if TAPE is None:
        q=60/104.; L=T('S36')+2; TAPE=np.zeros(int(L*SR)+3*SR); CH_=((60,64,67,71),(57,60,64,67),(62,65,69,72),(55,59,62,65)); ME=((0,76,1.),(1.5,74,.5),(2,71,1.5),(4,72,1.),(5.5,71,.5),(6,69,1.5),(8,74,.5),(8.5,76,.5),(9,77,1.5),(11,74,1.),(12,71,1.),(13,67,.5),(14,69,1.5))
        def add(a_,t_,g_): i=int(t_*SR); a_=a_[:max(0,len(TAPE)-i)]; TAPE[i:i+len(a_)]+=a_*g_
        for k in range(int(L/q)+1):
            r_=CH_[(k//4)%4]
            if k%2==0: add(bs(r_[0]-24+(7 if k%4==2 else 0),.6),k*q,.30)
            for h_ in((0,.5) if k%4 in(0,3) else (.5,)): [add(pno(m,.4),(k+h_)*q+.004*j,.07) for j,m in enumerate(r_)]
        for r in range(int(L/(16*q))+1): [add(glk(m,d*q+.6),(16*r+p)*q,.16) for p,m,d in ME]
    i,j=int(a*SR),int(b*SR); s=TAPE[i:j]
    if wob: u=np.arange(len(s)); s=np.interp(u+wob*SR*.004*np.sin(2*pi*1.1*u/SR)+wob*SR*.0012*np.sin(2*pi*4.3*u/SR),u,s)
    put(fx,fade(room(filt(s,lo,hi),1.0,.35)[:len(s)],.03,.03),a,g)
TAPE=None
def gush(t,d,g=.4,lo=140,hi=2400,pan=0.,i=.08,o=.3,seed=5):
    """a lot of something thick, moving"""
    r=np.random.default_rng(seed); n=int(d*SR); x=np.arange(n)/SR; m=np.interp(x,np.arange(0,d+.12,.06),.45+.55*r.random(len(np.arange(0,d+.12,.06)))); w=filt(r.normal(size=n),lo,hi)*m+1.6*band(r.normal(size=n),170,80)*m[::-1]; w/=np.percentile(np.abs(w),99); put(fx,fade(room(w,.5,.12)[:n],i,o),t,g*.5,pan)
def glug(t,g=.2,f=150,pan=0.): d=.20; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(f*(1+1.3*(x/d)**1.6))/SR)*np.sin(pi*x/d)**1.2,.4,.12),.004,.03),t,g*.6,pan)
def glugs(a,b,r=2.2,g=.14): [glug(q,g*rng.uniform(.5,1.1),rng.uniform(110,260),rng.uniform(-.5,.5)) for q in np.sort(rng.uniform(a,b,int((b-a)*r)))]
def click(t,g=.5,pan=-.1): put(fx,fade(room(ring((1450,2900,4700),.09,30,[1,.7,.5])+.9*filt(noise(.09),1200,8000)*np.exp(-X(.09)*150),.3,.12),.0004,.02),t,g*.6,pan)
def clatter(t,g=.5,pan=0.): [put(fx,fade(room(ring((620*k,1330*k,2470*k,3900*k),.28,11,[1,.8,.6,.35])+.8*filt(noise(.28),400,5000)*np.exp(-X(.28)*60),.4,.14),.0005,.06),t+q,g*w*.45,pan) for q,w,k in((0,1.,1.),(.09,.6,1.12),(.16,.4,.94),(.22,.25,1.2))]
def beep(t,g=.3,f=2350,d=.13): x=X(d); put(fx,fade(room(np.sign(np.sin(2*pi*f*x))*.4+np.sin(2*pi*f*x),.4,.1),.002,.01),t,g*.5,.0)
def paper(t,d=.5,g=.25,pan=0.): x=X(d); put(fx,fade(filt(noise(d),1800,9000)*(.3+.7*np.abs(np.sin(2*pi*9*x+3*np.sin(2*pi*3*x)))),.02,.08),t,g*.4,pan)
def heart(t,g=.4): [put(fx,fade(np.sin(2*pi*np.cumsum(70*np.exp(-X(.22)*9)+38)/SR)*np.exp(-X(.22)*14),.002,.05),t+q,g*w) for q,w in((0,1.),(.20,.7))]
def pad(t,g=.3,pan=0.): d=.16; x=X(d); put(fx,fade(room(np.sin(2*pi*np.cumsum(120*np.exp(-x*16)+50)/SR)*np.exp(-x*26)+.5*filt(noise(d),200,1400)*np.exp(-x*50),.4,.12),.001,.03),t,g*.6,pan)
def growl(t,g=.3): d=1.0; x=X(d); f=62+26*np.sin(2*pi*1.7*x)+9*np.sin(2*pi*7*x); s_=np.sin(2*pi*np.cumsum(f)/SR+2.2*np.sin(2*pi*np.cumsum(f*.5)/SR)); put(fx,fade(room(filt(s_*(.6+.4*np.sin(2*pi*13*x)),50,700),.3,.1),.12,.25),t,g*.6,.2)
def creaky(t,d,g=.1,pan=0.): x=X(d); s_=np.sin(2*pi*np.cumsum(34+18*np.sin(2*pi*.6*x))/SR)>.9; put(fx,fade(room(filt(s_*rng.normal(size=len(x)),200,1800),.5,.2),.08,.1),t,g*.6,pan)
def out_(a,b):
    """the music fades between a and b and is gone after"""
    i,j=int(a*SR),int(b*SR); mu[i:j]*=np.linspace(1,0,j-i)[:,None]; mu[j:]=0
def riser(t,d,m0=50,m1=74,g=.05): x=X(d); f=hz(m0)*2**((m1-m0)/12*(x/d)**1.6); p=2*pi*np.cumsum(f)/SR; put(mu,fade((np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*(x/d)**1.3,.1,.01),t,g)
def trem(ms,d,t,g,a=.4): x=X(d); [put(mu,strg(m,d,1.,a)*(.55+.45*np.sin(2*pi*11*x+i)),t,g,(-.3,.3,0,.1)[i%4]) for i,m in enumerate(ms)]
# ---- shot by shot
muzak(T('S02'),T('S03'),.10); muzak(T('S03',1.28),T('S05'),.06); muzak(T('S06'),T('S09'),.09); muzak(T('S10'),T('S10',2.6),.05); muzak(T('S11'),T('S13'),.09)
strut(0.,T('S02',.0),.80,1.,112.,.012); strut(T('S03'),T('S03',1.26),.80,1.,112.,.01,8)
[pad(T('S01',.30+.52*k),.34,.1) for k in range(7)]; [creaky(T('S01',.2+1.*k),.4,.03,.1) for k in range(3)]
[pad(T('S03',q),.8,.1) for q in(.20,.72,1.22)]; put(mu,pizz(50),T('S03',1.42),.25)
put(mu,pizz(45),T('S04',.05),.20); creaky(T('S04',1.2),1.6,.10,.2)
[put(mu,glk(m,1.6),T('S05',.10+.085*i),.075,.4*(-1)**i) for i,m in enumerate((74,78,81,86,90,93,98))]; [put(mu,choir(m,2.0,.3,.25),T('S05',.05),.045) for m in(62,66,69,74)]; creaky(T('S05',.1),1.9,.06); shing(T('S05',.9),.14)
put(mu,brass(38,.3),T('S07',.16),.10)
tok(T('S08',.72),.10,420,-.1)
# what he sees: the counter leaves
riser(T('S09',.25),2.0,38,62,.07); trem((50,56,62),2.6,T('S09',.2),.045,1.4); swish(T('S09',.25),.5,1.7); cutm=T('S09',2.35); out_(T('S09',2.30),T('S09',2.36)); put(fx,ring((1300,3560),.5,9),T('S09',.9),.05); impact(T('S09',2.33),.10)
# an inch
x=X(1.45); put(mu,fade(sum(tom(150,.05,60)[:1]*0 for _ in(0,))+filt(noise(1.45),900,6000)*(.35+.65*np.abs(np.sin(2*pi*13*x)))*(x/1.45),.05,.02),T('S10',.88),.075); riser(T('S10',.9),1.42,50,69,.05); creaky(T('S10',1.0),1.3,.12); put(mu,pizz(38),T('S10',2.45),.28); tok(T('S10',2.44),.12,300,.2)
put(mu,pizz(50),T('S12',.55),.20); put(mu,pizz(53),T('S12',.80),.18); pad(T('S12',.62),.25,-.2)
trem((49,50),1.95,T('S13',.05),.035,1.5); [put(fx,fade(filt(noise(.10),500,2600)*np.sin(pi*X(.10)/.10),.01,.03),T('S13',q),.10) for q in(.8,1.0,1.18)]; breath(T('S13',1.35),1.3); drip(T('S13',.95),.25)
# he cries
sobs(T('S14',.10),0.,4.12,1.0,0,20000,.03); sobs(T('S15'),4.1,2.4,.42,150,3200,.02); sobs(T('S16'),6.5,2.3,.36,150,2600,.02); sobs(T('S17'),.0,2.75,.52,120,5200,.2)
weepv(T('S14',.05),T('S17',3.0),1.05,0,.5)
gush(T('S14',.25),3.95,.34,200,3000,0,.2,.02,3); [slapw(T('S14',q),.35,p,200) for q,p in((.6,.3),(1.3,-.3),(1.9,.2),(2.75,-.2),(3.3,.3),(3.8,0))]
x=X(2.15); put(fx,fade(np.sin(2*pi*np.cumsum(150+330*(x/2.15)**1.7+12*np.sin(2*pi*9*x))/SR)*(.3+.7*x/2.15),.1,.01),T('S14',.42),.075,.1); fwop(T('S14',2.58),.8,.1); slapw(T('S14',2.62),.7,.1,300)
gush(T('S15'),2.4,.55,120,2200,0,.02,.02,4); glugs(T('S15'),T('S16'),4,.18); [slapw(T('S15',q),.35,p,150) for q,p in((.9,.2),(1.5,.4))]; tok(T('S15',1.45),.14,500,.3)
gush(T('S16'),2.3,.42,90,1500,0,.02,.02,6); glugs(T('S16'),T('S17'),3,.2)
gush(T('S17'),4.9,.30,80,1200,0,.02,.5,7); glugs(T('S17'),T('S18'),2.4,.16); creaky(T('S17',.5),3.4,.16,-.1)
impact(T('S17',4.08),.16); ding(T('S17',4.14),.55); clatter(T('S17',4.10),.12)
# after: the same tune, from under it
def after(a,b,g=.075): muzak(a,b,g,120,900,1.)
for a,b in(('S18','S19'),('S20','S22'),('S24','S25'),('S28','S29'),('S31','S32'),('S33','S34')): after(T(a),T(b)); 
for a,b in(('S18','S25'),('S28','S36')): gush(T(a),T(b)-T(a),.055,70,600,0,.1,.1,11); glugs(T(a),T(b),.8,.09)
strut(T('S19',.02),T('S19',1.42),.55,1.,112.,.012,8); clatter(T('S19',1.62),.75,.0); tok(T('S19',1.62),.4,240)
put(mu,pizz(43),T('S21',.08),.16)
trem((62,63),2.1,T('S22',.15),.030,1.); put(fx,ring((1300,3560),.5,9),T('S22',.4),.05)
weepv(T('S23',.05),T('S24'),.85,1,.012); [drip(T('S23',q),.25,p) for q,p in((1.5,.2),(1.9,-.2),(2.2,.1))]; breath(T('S23',.02),1.)
clatter(T('S24',1.28),.18); [click(T('S24',q),.75) for q in(2.00,2.17,2.30,2.46)]
# the bomb
for k in range(7): tok(T('S25',.10+.44*k),.16+.02*k,2600 if k%2 else 2100,.2)
for k in range(4): tok(T('S26',.05+.36*k),.32,2600 if k%2 else 2100,.2)
for q in(.3,1.1,1.8,2.4,2.9): heart(T('S25',q),.40)
for q in(.25,.72,1.15): heart(T('S26',q),.55)
trem((74,75),3.3,T('S25',.1),.030,2.4); trem((74,75,81),1.6,T('S26',0),.036,.1); put(mu,low(38,4.6,1.,1.)if 0 else strg(38,4.7,1.,1.),T('S25',.1),.07); creaky(T('S25',.2),2.6,.05,.3); breath(T('S26',.03),1.2)
click(T('S25',2.98),.40,.0); trem((74,75,81),.62,T('S27',.0),.036,.02); paper(T('S27',.45),.85,.55); out_(T('S27',1.27),T('S27',1.33))
[put(mu,choir(m,1.1,.08,.35),T('S27',1.36),.075) for m in(62,66,69,74)]; [put(mu,glk(m,1.4),T('S27',1.36+.07*i),.06) for i,m in enumerate((86,90,93,98))]; x=X(.5); put(fx,fade(filt(noise(.5),500,3000)*np.sin(pi*x/.5)**.6,.02,.15),T('S27',1.50),.09)
paper(T('S28',.10),.3,.28,.1); click(T('S28',1.35),.45,-.2)
impact(T('S29',.44),.30); tok(T('S29',.44),.6,180); [put(fx,fade(filt(noise(.12),400,3000)*np.sin(pi*X(.12)/.12),.01,.03),T('S29',.70),.12)]; clatter(T('S29',.44),.10); muzak(T('S29'),T('S30'),.05,120,900,1.)
strut(T('S30',.05),T('S31'),.62,1.,112.,.012,8); strut(T('S32',.0),T('S33'),.42,0.,112.,.012,0)
put(mu,pno(50,1.8),T('S33',.95),.10); put(mu,pno(57,1.8),T('S33',1.0),.08); put(mu,pno(65,1.8),T('S33',1.05),.08); rub(T('S33',1.0),.3,.12,1.); clatter(T('S33',.85),.10)
beep(T('S34',.25),.55); put(mu,pizz(38),T('S34',3.05),.22)
strut(T('S35',.0),T('S36'),.80,1.,112.,.02,0)
# lunch
[put(mu,choir(m,2.35,.5,.08),T('S36',.15),.055) for m in(62,66,69,74)]; [put(mu,strg(m,2.35,1.,.6),T('S36',.15),.03) for m in(50,57,78)]; creaky(T('S36',.3),1.9,.12,.4); growl(T('S36',1.25),.45); out_(T('S36',2.22),T('S36',2.27)); tok(T('S36',2.26),.22,700,.2); put(mu,pizz(50),T('S36',2.70),.22); put(fx,ring((1300,3560),.5,9),T('S36',2.24),.05); creaky(T('S36',3.3),.5,.05,.3)
creaky(T('S37',.3),1.2,.10,-.1); put(fx,ring((1300,3560),.4,9),T('S37',0),0.)
flop(T('S37',2.85),.05); weepv(T('S37',2.72),T('S37',4.6),.75,0,.35)
# the end card
e=TOTAL+.05; strut(e,TOTAL+END-.5,.85,1.,112.,.02,0); ding(TOTAL+END-.55,.45); q_=int((TOTAL+END-.5)*SR); mu[q_:]=0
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
pk=np.abs(out).max(); out=limit(out*float(os.environ.get('GAIN','1.32')),.84)
q=int(.25*SR); out[-q:]*=np.linspace(1,0,q)[:,None]
import wave
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes()); w.close()
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('length',N/SR,'peak',pk)
for s in SHOTS:
    i,j=int(T(s['id'])*SR),int(E(s['id'])*SR); print(s['id'],'mix %.1f  voice %.1f  fx %.1f  music %.1f'%(r(out[i:j]),r(vo[i:j]),r(fx[i:j]),r(mu[i:j])))
