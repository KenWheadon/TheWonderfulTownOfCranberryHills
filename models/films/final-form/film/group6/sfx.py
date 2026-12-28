import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
noise=lambda s:rng.standard_normal(int(s*SR))
T=lambda s:np.arange(int(s*SR))/SR
def ring(fs,ds,gs,s=1.5):t=T(s);return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):t=T(s);return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
def swish(s,lo,hi,p=1):x=noise(s);return bp(x,lo,hi)*np.hanning(len(x))**p
def tap(lo=900,hi=5000,d=.012,s=.12):x=noise(s);return bp(x,lo,hi)*env(len(x),.0005,d)
def add(*a):
    o=np.zeros(max(len(x) for x in a))
    for x in a:o[:len(x)]+=x
    return o
class Mix:
    def __init__(s,dur,room=.45,wet=.18,tone=.012,hum=.003):s.n=int(round(dur*SR));s.b=np.zeros((s.n+SR*6,2));s.dry=np.zeros_like(s.b);s.room,s.wet,s.tone,s.hum=room,wet,tone,hum
    def put(s,t,x,g=1.,pan=0.,dry=False):
        if t<0:x=x[int(-t*SR):];t=0
        i=int(t*SR);B=s.dry if dry else s.b;x=x[:max(0,len(B)-i)];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
    def chew(s,a,b,g,den,wide=.5,paper=0):
        t=a
        while t<b:q=rng.uniform(.04,.10);lo,hi=(rng.uniform(300,700),rng.uniform(1500,4200)) if rng.random()>paper else (rng.uniform(1500,3000),rng.uniform(6000,11000));s.put(t,swish(q,lo,hi),g*rng.uniform(.4,1),rng.uniform(-wide,wide));t+=rng.exponential(den)+.02
    def boots(s,a,b,g0,g1,den=(.012,.05),wide=.7,p=1.3):
        t=a
        while t<b:u=(t-a)/(b-a);s.put(t,add(thud(rng.uniform(90,150),.03,.12),.25*tap(700,3500,.01)),g0+(g1-g0)*u**p,rng.uniform(-wide,wide));t+=rng.uniform(*den)
    def write(s,fn,fade=.0,peak=.45):
        n=int(s.room*SR);ir=np.stack([noise(s.room)[:n]*np.exp(-np.arange(n)/SR/(s.room/4.5)) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],200,5000) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
        w=np.stack([fftconvolve(s.b[:,c],ir[:,c])[:len(s.b)] for c in(0,1)],1);am=lp(rng.standard_normal(len(s.b)),450)*s.tone;t=np.arange(len(s.b))/SR;am=am+s.hum*(np.sin(2*np.pi*60*t)+.6*np.sin(2*np.pi*120*t));x=s.b+s.wet*w+s.dry+np.stack([am,np.roll(am,911)],1);x=x[:s.n]
        if fade:f=int(fade*SR);x[-f:]*=np.linspace(1,0,f)[:,None]
        m=abs(x).max()
        if m>peak:x=np.where(abs(x)>peak*.6,np.sign(x)*(peak*.6+peak*.4*np.tanh((abs(x)-peak*.6)/(peak*.4))),x)
        sf.write(fn,x.astype(np.float32),SR,subtype='PCM_24');print(fn,len(x)/SR,'peak dB',round(20*np.log10(abs(x).max()),1),'was',round(20*np.log10(m),1))
