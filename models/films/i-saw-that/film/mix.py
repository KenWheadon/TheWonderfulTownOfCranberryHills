"""mix.py OUT.wav : FRESH PASTA soundtrack. The voices, and everything else played here: birds, room tone, eye beams, wet pasta, a squeaky birdie, the flash, and a small plucked tune."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('/home/claude/w/i-saw-that/') if os.path.exists(os.path.expanduser('/home/claude/w/i-saw-that/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:START[s]+D[s]['s']
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
def ar(d): return np.arange(int(d*SR))/SR
GAIN=dict(v1=1.5,m1=1.1,m2=1.1)
for s in SHOTS:
    for n,t in s.get('vo',[]): v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17; put(vo,fade(v,.005,.05),T(s['id'],t),GAIN.get(n,1.),{'o':-.15,'p':.1}.get(n[0],0))
# ---- places
def chirp(t,g,pan):
    for k in range(rng.integers(2,5)):
        x=ar(.07); f0=rng.uniform(2800,4200); p=2*np.pi*np.cumsum(f0*(1+.35*np.sin(np.pi*x/.07)))/SR; put(fx,fade(np.sin(p)*np.sin(np.pi*x/.07),.002,.01),t+k*.11,g,pan)
for s in SHOTS:
    a,b=START[s['id']],E(s['id']); i,j=int(a*SR),int(b*SR)
    if s['set']=='kitchen':
        put(fx,fade(noise(b-a,120,900)*.25,.01,.01),a,.06)
        for t in np.arange(a+.3,b-.3,rng.uniform(.9,1.6)): chirp(t,.012 if s['id']=='S01' else .022,rng.uniform(-.6,.6))
    elif s['set']=='gym': put(fx,fade(noise(b-a,80,1400)*.3,.01,.01),a,.07)
    elif s['set']=='evening': z=noise(b-a,60,500); x=np.arange(len(z))/SR; put(fx,fade(.2*np.sin(2*np.pi*60*x)+.1*np.sin(2*np.pi*120*x)+.1*z,.01,.01),a,.05)
# ---- the eyes
def charge(t,d,g=.25): x=ar(d); p=2*np.pi*np.cumsum(70*2**(2.3*(x/d)**1.5))/SR; put(fx,fade(filt(sum(np.sin(p*k)/k for k in range(1,9)),60,3000)*(x/d)**1.4,.05,.05),t,g)
def ray(t,d,g=.3,pan=0.,f=92.):
    x=ar(d); w=f*(1+.02*np.sin(2*np.pi*6.3*x)+.35*np.exp(-x*14)); p=2*np.pi*np.cumsum(w)/SR; a=filt(sum(np.sin(p*k)/k**.7 for k in range(1,14))*(.8+.2*np.sin(2*np.pi*23*x)),70,3200); a=a/abs(a).max()+.35*filt(rng.normal(size=len(x)),900,4200)*(.6+.4*np.sin(2*np.pi*11*x)); put(fx,fade(a,.015,.08),t,g*.55,pan)
def squelch(t,g=.4,pan=0.,r=1.):
    """wet pasta: a few slippery bursts falling in pitch"""
    for k in range(5):
        d=rng.uniform(.06,.12)/r; x=ar(d); f=rng.uniform(300,700)*r; a=np.sin(2*np.pi*np.cumsum(f*np.exp(-x*12)+80)/SR)*np.exp(-x*18)+.5*filt(rng.normal(size=len(x)),400,2500)*np.exp(-x*25); put(fx,fade(a,.002,.02),t+k*rng.uniform(.04,.09),g*(1-.12*k),pan)
def flop(t,g=.5): x=ar(.25); put(fx,fade(np.sin(2*np.pi*np.cumsum(140*np.exp(-x*15)+45)/SR)*np.exp(-x*14)+.3*filt(rng.normal(size=len(x)),200,1500)*np.exp(-x*20),.001,.05),t,g)
for s in SHOTS:
    i=s['id']
    if 'charge' in s: charge(T(i,s['charge'][0]),s['charge'][1])
    for b in s.get('beams',[]): t0=max(0,b['t0']); ray(T(i,t0),min(b['t1'],s['s'])-t0)
    for k in s.get('hit',[]): t=T(i,k['t']); squelch(t,.5); squelch(t+.25,.35,0,.8); [flop(t+.55+.1*n,.45/(n+1)) for n in range(3)]
# ---- the birdie, the flash, the fork
def squeak(t,g=.35,d=.22): x=ar(d); f=1500+900*np.sin(np.pi*x/d)+60*np.sin(2*np.pi*30*x); put(fx,fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)**.5,.005,.03),t,g,-.2)
squeak(T('S11',.85)); squeak(T('S11',1.05),.3,.18); squeak(T('S11',2.75)); squeak(T('S12',.15)); squeak(T('S12',.55),.3,.18)
def whine(t,d=1.2,g=.06): x=ar(d); put(fx,fade(np.sin(2*np.pi*np.cumsum(2000+4000*(x/d))/SR),.05,.02),t,g)
whine(T('S19',1.2),2.15); x=ar(.12); put(fx,fade(filt(rng.normal(size=len(x)),1500,9000)*np.exp(-x*40),.001,.03),T('S19',3.35),.6); flop(T('S19',3.37),.3)
for t in(.8,1.05,1.3): squelch(T('S21',t),.18,.1,1.6)      # slurp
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
        put(mu,pluck(MEL[k%16],.45),t,.10*g,.2*np.sin(k)); 
        if k%4==0: put(mu,pluck(BAS[(k//4)%4]-12 if False else BAS[(k//4)%4],1.2),t,.16*g,-.2)
        k+=1; t+=BT
def sting(t,ns=(60,64,67,72),g=1.): [put(mu,pluck(m,1.6),t+.03*i,.12*g,-.3+.2*i) for i,m in enumerate(ns)]
tune(T('S01',3.0),E('S03'),.7); sting(T('S06',2.55),(60,64,67,72),.8)
tune(T('S07',.0),E('S08'),.7); tune(T('S11',.9),E('S12'),.6); tune(T('S17',0),E('S17'),.6); [put(mu,pluck(m,2.2),T('S19',.2)+.4*i,.07,0) for i,m in enumerate((62,65,69))]
tune(T('S21',.0),E('S21'),.6); sting(T('S23',2.2),(60,64,67,71),.8); tune(T('S26',.0),E('S26')-.3,2.4); sting(E('S26')-1.6,(48,60,64,67,72),2.2)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.minimum(1,1.6*np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same'))[:,None]
out=room(fx,.4,.16)*.7*(1-.3*duck)+room(mu,.3,.10)*.55*(1-.6*duck)+room(vo,.35,.08); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
