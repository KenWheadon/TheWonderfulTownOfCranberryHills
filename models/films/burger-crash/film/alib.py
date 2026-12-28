import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000
rng=np.random.default_rng(3)
ED={n:(a/24,k/24) for n,a,k in json.load(open('edit.json'))}
LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values())+.5
N=int(TOT*SR)
B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,len(B[b])-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def wav(p,rate=1.):
    a,sr=sf.read(p);n=int(len(a)*SR/sr/rate);return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
noise=lambda s:rng.standard_normal(int(s*SR))
def ring(fs,ds,gs,s=1.5):
    t=np.arange(int(s*SR))/SR;return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):
    t=np.arange(int(s*SR))/SR;return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
def T(n,o=0):return ED[n][0]+o
def end(n):return sum(ED[n])
def bubble(t0,g=.2,f=None,pan=0):
    f=f or rng.uniform(280,760);n=int(.09*SR);t=np.arange(n)/SR;put('fx',t0,np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.hanning(n)**.6*np.exp(-t/.04),g,pan)
def room(x,w=.35,d=.25):
    r=noise(d*3)*np.exp(-np.arange(int(d*3*SR))/SR/d);r=bp(r,250,3500);r/=np.sqrt((r**2).sum());return np.r_[x,np.zeros(len(r))]+w*np.r_[fftconvolve(x,r),0][:len(x)+len(r)]
def snap(t0,g=1,muf=None,pan=0):
    n=int(.16*SR);e=np.arange(n)/SR;c=bp(noise(.16),1500,9000)*np.exp(-e/.004)*1.0+np.sin(2*np.pi*2350*e)*np.exp(-e/.010)*.35+np.sin(2*np.pi*920*e)*np.exp(-e/.018)*.4
    c[int(.011*SR):]+=.55*(bp(noise(.16),2500,10000)*np.exp(-e/.003))[:n-int(.011*SR)]
    if muf:c=lp(c,muf)*2.2
    put('fx',t0,c,.62*g,pan)
def tick(t0,g=.2,f=2600,pan=0):
    n=int(.05*SR);e=np.arange(n)/SR;put('fx',t0,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan)
def clatter(t0,g=.2,pan=0):
    for d,a in((0,1),(.055,.6),(.095,.4),(.12,.25)):tick(t0+d,g*a,rng.uniform(1900,3300),pan)
def swish(t0,d,lo,hi,g,pan=0):n=int(d*SR);put('fx',t0,bp(noise(d)[:n],lo,hi)*np.hanning(n),g,pan)
def splat(t0,g=.25):n=int(.12*SR);put('fx',t0,bp(noise(.12),300,2600)*env(n,.002,.022),g);bubble(t0+.02,g*.5,300)
def scratch(t0,d,g=.10):
    n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],2200,7500)*(.25+.75*abs(np.sin(2*np.pi*4.6*e)))*np.minimum(1,np.minimum(e/.03,(d-e)/.05)),g)
def puff(t0,d=.8,g=.10,pan=0):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],500,3800)*np.minimum(1,e/.06)*np.exp(-e/(d*.35)),g,pan)
def suck(t0,d,g=.1):n=int(d*SR);e=np.arange(n)/n;put('fx',t0,bp(noise(d)[:n],900,5200)*e**1.5*np.minimum(1,(1-e)*20),g)
def crisp(t0,d,g,rate=60):
    for _ in range(int(d*rate)):
        q=t0+rng.uniform(0,d);n=int(.012*SR);put('fx',q,bp(noise(.012)[:n],1800,9000)*env(n,.0004,.002),g*rng.exponential(1),rng.uniform(-.3,.3))
def cough(t0,g=.8):
    n=int(.24*SR);e=np.arange(n)/SR;x=bp(noise(.24)[:n],300,2600)*env(n,.004,.045);x+=.9*np.sign(np.sin(2*np.pi*(150*e-120*e*e)))*env(n,.006,.05)*.35;x=lp(x,3200);put('fx',t0,room(x,.3,.1),g)
def whoosh(t0,d,g,lo=60,hi=900):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],lo,hi)*np.minimum(1,e/.03)*np.exp(-e/(d*.3)),g)
def fire(a,b,g):
    d=b-a;n=int(d*SR);e=np.arange(n)/SR;slow=lp(rng.standard_normal(n),5);slow=1+.45*slow/np.abs(slow).max();x=(lp(noise(d)[:n],220)*5.5+bp(noise(d)[:n],250,1100)*.55)*slow*np.minimum(1,np.minimum(e/.05,(d-e)/.05));put('fx',a,x,g);crisp(a,d-.02,g*.55,26)
def wind(a,b,g):n=int((b-a)*SR);e=np.arange(n)/SR;put('amb',a,bp(noise(b-a)[:n],120,620)*(1+.5*np.sin(2*np.pi*.23*e+1))*np.minimum(1,np.minimum(e/.15,(b-a-e)/.05)),g)
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2200+b*3500);o=np.zeros(L);o[:p]=x-x.mean()
    k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))
BAS=[45,48,52,51,50,53,57,56,45,48,52,54,52,50,47,44]
def walk(t0,t1,beat,g,mel=1,start=0,shake=1):
    t=t0;i=start
    while t<t1-.04:
        b=i%16;put('mus',t,pluck(BAS[b]-12*0,1.0,.15),g*.95)
        if mel:
            for q,m in enumerate(TOP[b]):
                if m:put('mus',t+q*beat*.62,pluck(m,.5,.7),g*.40,.3);put('mus',t+q*beat*.62,pluck(m-12,.4,.4),g*.18,-.3)
        if shake:
            n=int(.05*SR);x=bp(noise(.05),5000,12000)*env(n,.002,.012);put('mus',t+beat*.62,x,g*.12,-.2)
            if i%2:put('mus',t,x,g*.2,-.2)
        t+=beat;i+=1
def hit(t,ms,g):
    for m in ms:put('mus',t,pluck(m,1.6,.5),g,rng.uniform(-.3,.3))
def pad(t0,d,ms,g):
    n=int(d*SR);e=np.arange(n)/SR;x=np.zeros(n)
    for m in ms:
        f=440*2**((m-69)/12)
        for dt in(-.12,.0,.11):
            ph=2*np.pi*(f*2**(dt/12)*e)+.12*np.sin(2*np.pi*5.1*e+m);x+=sum(np.sin(k*ph)/k**1.5 for k in range(1,7))
    x=lp(x,2200)/len(ms)/3*np.minimum(1,np.minimum(e/.5,(d-e)/.6));put('mus',t0,x,g*.8,-.25);put('mus',t0+.011,x,g*.8,.25)
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
TOP=[(None,69),(72,None),(None,76),(75,None),(None,74),(77,None),(76,74),(None,71),(None,69),(72,74),(None,76),(None,78),(76,None),(None,74),(71,None),(None,68)]
