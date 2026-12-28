import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;rng=np.random.default_rng(3);ED={n:(a/24,k/24) for n,a,k in json.load(open('edit.json'))};LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values());N=int(TOT*SR)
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
OFF=dict(b1=('wide',.9),f1=('f1',.3),f2=('f2',1.0),f3=('f3',.45),f4=('plant',.3),d1=('d1',.45),f5=('f5',.25),f6=('f5',2.35),b2=('b2',.35),f10=('f10',.35),b3=('b3',.4),f11=('f11',.3),f12=('f12',.5),b4=('b4',1.0),f14=('f14',1.05))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');fish=k[0]=='f'
    if fish:x=x+.22*lp(x,300);bubble(T(sh,o)-.07,.07,420);bubble(T(sh,o)+len(x)/SR-.02,.05,560)
    put('vox',T(sh,o),x,.92 if fish else .85,0 if fish else .12)
# under water, inside the ceiling, far above
x=wav('tts/f7.wav');n=len(x);t=np.arange(n)/SR;x=lp(x,720)*1.9*(1+.35*np.sin(2*np.pi*7.3*t+2*np.sin(2*np.pi*3*t)));put('vox',T('cool',1.0),room(x,.3,.1),1.05)
for k in range(26):bubble(T('cool',1.0)+rng.uniform(-.1,1.25),rng.uniform(.08,.24),None,rng.uniform(-.3,.3))
for k in range(14):bubble(T('cool',2.8)+rng.exponential(.35),rng.uniform(.06,.2),None,rng.uniform(-.3,.3))
for k,o in(('f8',.4),('f9',3.25)):put('vox',T('ceil',o),room(lp(wav(f'tts/{k}.wav'),950)*1.3,.5,.18),.72)
put('vox',T('up',.35),room(lp(wav('tts/f13.wav'),3000)*1.1,.45,.25),.95)
# --- effects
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
for sh,o in(('snap1',1.15),('snap2',.5),('snap3',.33)):snap(T(sh,o));splat(T(sh,o)+.07);clatter(T(sh,o)+.50,.16,.3)
snap(T('plant',2.95),.9,pan=-.2);clatter(T('plant',2.95)+.5,.05,-.2);snap(T('f5',1.75));clatter(T('f5',1.75)+.62,.13,.2);snap(T('cool',2.75),1.0,900);snap(T('ceil',2.45),1.0,1600);clatter(T('ceil',2.45)+.637,.22);clatter(T('ceil',2.45)+.72,.18,.1);snap(T('up',1.75),1.1)
def scratch(t0,d,g=.10):
    n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],2200,7500)*(.25+.75*abs(np.sin(2*np.pi*4.6*e)))*np.minimum(1,np.minimum(e/.03,(d-e)/.05)),g)
scratch(T('snap1',.72),.42,.07);scratch(T('sign',.45),1.75,.12)
for k in range(5):swish(T('plant',.55)+k*.16,.2,900,5000,.05,-.2)
swish(T('plant',1.2),.55,300,3200,.10,-.2);n=int(.10*SR);e=np.arange(n)/SR;put('fx',T('plant',1.5),np.sin(2*np.pi*(180*e+900*e*e))*np.hanning(n),.5,-.2)
for k in range(9):put('fx',T('plant',1.65)+k*.05+rng.uniform(0,.03),bp(noise(.03),800,5000)*np.hanning(int(.03*SR)),.06,-.2)
swish(T('sand',1.45),.7,500,2400,.09,.1);bubble(T('sand',2.1),.22,240,.1)
swish(T('ceil',0),.25,150,900,.08)
for k,o in enumerate((.12,.72,1.22)):put('fx',T('clock',o),thud(1100 if k!=1 else 700,.012,.08)+bp(noise(.08),1500,6000)*env(int(.08*SR),.0005,.006),.30 if k!=1 else .5)
put('fx',T('clock',.74),ring([880,1760,2640],[.6,.3,.15],[.4,.2,.1],1.2),.10)
t=T('desc',.1)
while t<T('desc',2.1):tick(t,.06,3400);t+=.045
put('fx',T('desc',1.05),ring([2093,3136,4186,6272],[1.0,.8,.5,.3],[.3,.25,.2,.12],2.2),.10)
put('fx',T('f11',2.7),ring([3136,4186],[.4,.3],[.3,.2],.9),.05,-.2)
t0=T('f12',1.75);n=int(.7*SR);e=np.arange(n)/SR;put('fx',t0,(np.sin(2*np.pi*(196*e+18*np.sin(2*np.pi*11*e)*np.exp(-e/.2)/11))+.5*np.sin(2*np.pi*392*e)+.3*np.sin(2*np.pi*590*e))*np.exp(-e/.22),.34)
t0=T('yank',.28);n=int(.75*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(.75)[:n],300,3500)*np.hanning(n)**.7*(.4+e),.5);put('fx',t0,np.sin(2*np.pi*(160*e+520*e*e))*np.hanning(n),.13);put('fx',t0+.62,thud(70,.14,.5),.55);clatter(t0+.05,.2,-.2)
for k in range(16):swish(t0+.15+rng.uniform(0,1.3),rng.uniform(.06,.16),1500,7000,rng.uniform(.03,.08),rng.uniform(-.6,.6))
n=int(.9*SR);e=np.arange(n)/SR;put('fx',t0+.3,np.sin(2*np.pi*(640*e+16*np.sin(2*np.pi*3.1*e)))*np.exp(-e/.35)*(.5+.5*np.sin(2*np.pi*6*e)),.035)
put('fx',T('b4',.1),bp(noise(.3),1200,6000)*np.hanning(int(.3*SR)),.06)
swish(T('fall',.15),.5,200,1800,.28);put('fx',T('fall',.62),thud(62,.16,.7),1.1);put('fx',T('fall',.62),bp(noise(.3),150,1500)*env(int(.3*SR),.002,.05),.5);clatter(T('fall',.70),.25);clatter(T('fall',.86),.15,.2)
for k in range(8):swish(T('fall',.75)+rng.uniform(0,.8),.1,1500,7000,.05,rng.uniform(-.5,.5))
for k in range(3):bubble(T('f14',2.95)+k*.13,.16-.03*k,380+90*k)
# someone else's typing, very quiet
t=.2
while t<T('sand'):
    if rng.random()<.86:tick(t,rng.uniform(.010,.022),rng.uniform(1200,1900),.5)
    t+=rng.uniform(.07,.2) if rng.random()<.93 else rng.uniform(.5,1.1)
nn=N+SR*4;am=lp(rng.standard_normal(nn),420)*.011+.003*np.sin(2*np.pi*120*np.arange(nn)/SR);B['amb'][:,0]=am;B['amb'][:,1]=np.roll(am,911)
# --- music: a small original walking tune for plucked bass and strings
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2200+b*3500);o=np.zeros(L);o[:p]=x-x.mean()
    k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))

BAS=[45,48,52,51,50,53,57,56,45,48,52,54,52,50,47,44];TOP=[(None,69),(72,None),(None,76),(75,None),(None,74),(77,None),(76,74),(None,71),(None,69),(72,74),(None,76),(None,78),(76,None),(None,74),(71,None),(None,68)]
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
walk(.15,T('snap1',1.15),.46,.30);hit(T('f2',.35),(45,),.4)
walk(T('snap2'),T('f3',.3),.23,.34,1,0,1);walk(T('plant'),T('plant',2.95),.40,.42);walk(T('sand'),T('sand',2.4),.40,.38,1,8)
hit(T('f5',.0),(45,52),.22);walk(T('cool'),T('cool',2.75),.40,.34,1,4);walk(T('ceil'),T('ceil',2.45),.40,.42,1,12)
hit(T('b2',.05),(45,51,57),.32)
for k,m in enumerate((69,72,76,81,84,88)):put('mus',T('desc',.9)+k*.11,pluck(m,1.4,.9),.24,.3-.1*k)
walk(T('b3'),T('f11',2.6),.60,.20,0,0,0);walk(T('sign',.4),T('f12',.4),.30,.34)
walk(T('yank',.35),T('yank',1.75),.17,.36,1,0,1);hit(T('b4',.15),(45,52),.25)
e0=T('f14',3.0);hit(e0,(45,57,60,64,69),.34)
# --- mix
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox'];ve=lp(np.abs(v).sum(1),4);duck=1-.55*np.clip(ve/(ve.max()*.35),0,1)
mix=rev(v,.13)+rev(B['fx'],.16)+rev(B['mus'],.12)*duck[:,None]+B['amb'];mix=mix[:N];f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.25/np.quantile(abs(mix),.9995))*.88;sf.write('mix.wav',mix,SR);print(TOT,np.sqrt((mix**2).mean()))
for k,(a,d) in ED.items():print(k,round(a,1),round(20*np.log10(np.sqrt((mix[int(a*SR):int((a+d)*SR)]**2).mean())),1),end=' | ')
