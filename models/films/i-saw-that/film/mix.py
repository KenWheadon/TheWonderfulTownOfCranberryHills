"""mix.py OUT.wav : I SAW THAT soundtrack. The voices, and everything else played here: the shop's hum and oven, dough slaps, spit, mud, the trash can, a raccoon, and a small plucked tune."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:START[s]+D[s]['s']
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
def ar(d): return np.arange(int(d*SR))/SR
GAIN=dict()
for s in SHOTS:
    for n,t in s.get('vo',[]): v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17; put(vo,fade(v,.005,.05),T(s['id'],t),GAIN.get(n,1.),{'c':-.12,'p':.15}.get(n[0],0))
# ---- the shop: fridge hum, the oven, the street through the glass
for s in SHOTS:
    a,b=START[s['id']],E(s['id'])
    if s['set']=='pizza':
        z=noise(b-a,60,400); x=np.arange(len(z))/SR; put(fx,fade(.15*np.sin(2*np.pi*60*x)+.08*np.sin(2*np.pi*120*x)+.15*z,.01,.01),a,.05)
        for t in np.arange(a+.1,b-.1,.23): x=ar(.03); put(fx,fade(filt(rng.normal(size=len(x)),800,5000)*np.exp(-x*90),.001,.01),t+rng.uniform(0,.2),.025*rng.uniform(.3,1),-.5)
# ---- what things do
def flop(t,g=.5): x=ar(.25); put(fx,fade(np.sin(2*np.pi*np.cumsum(140*np.exp(-x*15)+45)/SR)*np.exp(-x*14)+.3*filt(rng.normal(size=len(x)),200,1500)*np.exp(-x*20),.001,.05),t,g)
def squelch(t,g=.4,pan=0.,r=1.):
    for k in range(5):
        d=rng.uniform(.06,.12)/r; x=ar(d); f=rng.uniform(300,700)*r; a=np.sin(2*np.pi*np.cumsum(f*np.exp(-x*12)+80)/SR)*np.exp(-x*18)+.5*filt(rng.normal(size=len(x)),400,2500)*np.exp(-x*25); put(fx,fade(a,.002,.02),t+k*rng.uniform(.04,.09),g*(1-.12*k),pan)
def spit(t,g=.5):
    """a wet ptoo: a lip pop, a hiss, and a small splat where it lands"""
    x=ar(.05); put(fx,fade(np.sin(2*np.pi*np.cumsum(500*np.exp(-x*40)+150)/SR)*np.exp(-x*60),.001,.01),t,g)
    x=ar(.18); put(fx,fade(filt(rng.normal(size=len(x)),1500,7000)*np.exp(-x*14),.003,.04),t+.02,g*.5)
    squelch(t+.30,g*.4,0,1.5)
def whoosh(t,d=.4,g=.3,pan=0.): x=ar(d); put(fx,fade(filt(rng.normal(size=len(x)),300,2500)*np.sin(np.pi*x/d)**2,.01,.02),t,g,pan)
def clang(t,g=.4,pan=.4,f=310.):
    """the steel can: a few inharmonic partials ringing down"""
    x=ar(1.2); a=sum(np.sin(2*np.pi*f*r*x+r)*np.exp(-x*(3+4*r))/r for r in(1,2.3,3.9,5.4,7.1)); put(fx,fade(a*.5+.4*filt(rng.normal(size=len(x)),1000,6000)*np.exp(-x*30),.001,.1),t,g,pan)
def thunk(t,g=.4,pan=.4): flop(t,g); clang(t+.01,g*.35,pan,190)
def chitter(t,n=6,g=.18,pan=.4):
    for k in range(n): x=ar(.05); f=rng.uniform(2200,3400); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.3*np.sin(np.pi*x/.05)))/SR)*np.sin(np.pi*x/.05),.002,.01),t+k*rng.uniform(.06,.09),g,pan)
def crash(t,d=.8,g=.5):
    for k in range(26): u=rng.uniform(0,d); (clang(t+u,g*.25*rng.uniform(.3,1),rng.uniform(-.6,.6),rng.uniform(250,900)) if k%3==0 else flop(t+u,g*.5*rng.uniform(.3,1)) if k%3==1 else squelch(t+u,g*.25,rng.uniform(-.5,.5),1.3))
def hit(t,g=.35):
    """a cartoon shock: a short rising zip and a thump"""
    x=ar(.18); put(fx,fade(np.sin(2*np.pi*np.cumsum(500+3000*(x/.18)**2)/SR)*.6,.002,.02),t-.18,g*.4); flop(t,g*.8)
flop(T('S02',.32),.55)
spit(T('S03',1.15),.55)
hit(T('S04',.45),.3)
whoosh(T('S05',.5),.5,.3,.3); clang(T('S05',.75),.2,.4,420); thunk(T('S05',1.0),.45); clang(T('S05',1.0),.2,.4,420)
whoosh(T('S07',1.45),.6,.35)
whoosh(T('S08',.0),.45,.25); squelch(T('S08',.45),.6); flop(T('S08',.47),.5)
for t in np.arange(.2,2.4,.33): squelch(T('S09',t),.12,-.1,1.6)
hit(T('S10',.45),.4)
whoosh(T('S11',5.12),.4,.25,.3); thunk(T('S11',5.55),.45)
clang(T('S12',.5),.15,.3,520); squelch(T('S12',1.25),.2,.3,1.2); chitter(T('S12',2.2),5,.15)
hit(T('S13',.25),.5); hit(T('S13',.6),.4)
whoosh(T('S14',1.2),.3,.2,.3); thunk(T('S14',1.55),.4)
for sid in('S16','S17','S18'):
    for t in np.arange(.1,D[sid]['s']-.1,1/1.9): squelch(T(sid,t),.08,.25,1.8)
chitter(T('S16',3.2),4,.12)
clang(T('S21',.35),.25,.3,300); crash(T('S21',.6),.8,.6); chitter(T('S21',1.0),8,.2,0)
chitter(T('S22',2.6),4,.12,-.2)
spit(T('S23',1.15),.6)
# ---- the tune: plucked strings, C major, 112 to the minute
BT=60/112
def hz(m): return 440*2**((m-69)/12)
def pluck(m,d=.5):
    f=hz(m); n=int(d*SR); L=int(SR/f); buf=rng.uniform(-1,1,L); out=np.zeros(n)
    for k in range(n): out[k]=buf[k%L]; buf[k%L]=.5*(buf[k%L]+buf[(k+1)%L])*.996
    return fade(out,.002,.05)
MEL=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,74,71]; BAS=[48,53,55,48]
def tune(t0,t1,g=1.):
    k=0; t=t0
    while t<t1-BT*.5:
        put(mu,pluck(MEL[k%16],.45),t,.10*g,.2*np.sin(k))
        if k%4==0: put(mu,pluck(BAS[(k//4)%4],1.2),t,.16*g,-.2)
        k+=1; t+=BT
def sting(t,ns=(60,64,67,72),g=1.): [put(mu,pluck(m,1.6),t+.03*i,.12*g,-.3+.2*i) for i,m in enumerate(ns)]
tune(T('S01',.3),E('S02'),.7)
sting(T('S04',.45),(60,63,66,69),.7); sting(T('S10',.45),(62,65,68,71),.9); sting(T('S13',.25),(64,67,70,73,76),1.2)
tune(T('S07',.0),E('S09'),.6); [put(mu,pluck(m,2.2),T('S18',.3)+.45*i,.07,0) for i,m in enumerate((62,65,69))]
tune(T('S20',.0),E('S21'),.6); sting(T('S23',1.5),(60,64,67,71),.8); tune(T('S24',.0),E('S24')-.3,2.4); sting(E('S24')-1.6,(48,60,64,67,72),2.2)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.minimum(1,1.6*np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same'))[:,None]
out=room(fx,.4,.16)*.7*(1-.3*duck)+room(mu,.3,.10)*.55*(1-.6*duck)+room(vo,.35,.08); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
