import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;rng=np.random.default_rng(3);ED={n:(a/24,k/24) for n,a,k in json.load(open('edit.json'))};LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values())+3.2;N=int(TOT*SR)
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
OFF=dict(b1=('wide',.85),f1=('f1',.95),d1=('d1',.35),f2=('f2',.3),b2=('b2',.45),f3=('f3',.2),f4=('huh',1.15),d2=('d2',.35),f5=('f5',.45),f5b=('f5',1.5),f6=('f6',.25),b3=('b3',.4),b4=('paper',2.55),f7=('mm',1.75),i1=('i1',.55),f8=('f8',.55),f9=('hero',.5),f10=('hero',2.35))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');fish=k[0]=='f'
    if fish:
        x=x+.22*lp(x,300)
        if T(sh)<T('ignite'):bubble(T(sh,o)-.07,.07,420);bubble(T(sh,o)+len(x)/SR-.02,.05,560)
    put('vox',T(sh,o),x,.92 if fish else .85,0 if fish else .12)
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

# --- smoking
def puff(t0,d=.8,g=.10,pan=0):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],500,3800)*np.minimum(1,e/.06)*np.exp(-e/(d*.35)),g,pan)
def suck(t0,d,g=.1):n=int(d*SR);e=np.arange(n)/n;put('fx',t0,bp(noise(d)[:n],900,5200)*e**1.5*np.minimum(1,(1-e)*20),g)
def crisp(t0,d,g,rate=60):
    for _ in range(int(d*rate)):
        q=t0+rng.uniform(0,d);n=int(.012*SR);put('fx',q,bp(noise(.012)[:n],1800,9000)*env(n,.0004,.002),g*rng.exponential(1),rng.uniform(-.3,.3))
puff(T('wide',.1),.7,.08);puff(T('f1',.80),1.7,.17);suck(T('f1',.1),.6,.05)
scratch(T('sign',.25),1.1,.06);n=int(1.3*SR);e=np.arange(n)/SR;put('fx',T('sign',.2),bp(noise(1.3)[:n],3500,11000)*np.minimum(1,e/.1)*np.minimum(1,(1.3-e)/.2),.10);crisp(T('sign',.2),1.2,.10)
for o in(.05,.75,1.25):puff(T('three',o),.45,.12)
for k in range(24):bubble(T('cool',.05)+rng.uniform(0,2.1),rng.uniform(.06,.18),None,rng.uniform(-.3,.3))
for k in range(5):swish(T('d1',.15)+k*.39,.3,300,1700,.06,.2)
def cough(t0,g=.8):
    n=int(.24*SR);e=np.arange(n)/SR;x=bp(noise(.24)[:n],300,2600)*env(n,.004,.045);x+=.9*np.sign(np.sin(2*np.pi*(150*e-120*e*e)))*env(n,.006,.05)*.35;x=lp(x,3200);put('fx',t0,room(x,.3,.1),g)
cough(T('f2',2.13));cough(T('f2',2.40),.9);tick(T('f2',2.45),.12)
def whoosh(t0,d,g,lo=60,hi=900):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],lo,hi)*np.minimum(1,e/.03)*np.exp(-e/(d*.3)),g)
whoosh(T('f2',2.74),.55,1.0,90,1500)
put('fx',T('b2',.05),bp(noise(.25),1200,6000)*np.hanning(int(.25*SR)),.07)
for o in(.82,1.08,1.33):tick(T('stuff',o),.42,3100);scratch(T('stuff',o)+.012,.06,.35)
whoosh(T('stuff',1.36),.25,.25,300,2500);crisp(T('stuff',1.6),.8,.10,80)
suck(T('inhale',.2),1.35,.38);crisp(T('inhale',.25),1.3,.22,190)
# the pause, then
t0=T('huh',1.9);suck(t0,.4+.28,.05);t0=T('ignite',.30)
put('fx',t0,thud(48,.22,.9),1.3);whoosh(t0,1.5,1.7,40,700);whoosh(t0,.8,.7,400,4000);crisp(t0,1.2,.25,90)
for k in range(9):swish(t0+.15+rng.uniform(0,1.1),.12,1500,7000,.05,rng.uniform(-.6,.6))
put('fx',t0+.02,ring([3120,4870,6900],[.05,.04,.03],[.4,.3,.2],.4),.3)
def fire(a,b,g):
    d=b-a;n=int(d*SR);e=np.arange(n)/SR;slow=lp(rng.standard_normal(n),5);slow=1+.45*slow/np.abs(slow).max();x=(lp(noise(d)[:n],220)*5.5+bp(noise(d)[:n],250,1100)*.55)*slow*np.minimum(1,np.minimum(e/.05,(d-e)/.05));put('fx',a,x,g);crisp(a,d-.02,g*.55,26)
FG=dict(f0=.13,ext=.10,d2=.05,f5=.12,f6=.12,b3=.055,paper=.10,mm=.10,roof=.10,i1=.10,f8=.13,i2=.05,hero=.12)
fire(t0+.3,end('ignite'),.13)
for k,g in FG.items():fire(T(k),end(k),g)
# extinguisher
n=int(1.75*SR);e=np.arange(n)/SR;put('fx',T('ext',.45),bp(noise(1.75)[:n],700,9000)*np.minimum(1,e/.03)*np.minimum(1,(1.75-e)/.12)*(1+.12*np.sin(2*np.pi*23*e)),.36,.15);tick(T('ext',.42),.35,900,.2);tick(T('ext',2.17),.3,800,.2);whoosh(T('ext',2.25),.6,.55,60,900)
tick(T('f6',2.86),.10,1500);puff(T('f6',2.9),.4,.05);whoosh(T('f6',2.92),.7,.7,60,900)
crisp(T('paper',.95),1.3,.24,150);whoosh(T('paper',.95),1.2,.35,200,2500)
for k in range(26):tick(T('mm',.05)+k*.125+rng.uniform(0,.05),.05,rng.uniform(1300,1900))
n=int(1.6*SR);e=np.arange(n)/SR;put('fx',T('mm',.1),bp(noise(1.6)[:n],3000,9000)*np.hanning(n),.05,.2)
tick(T('i2',2.0),.10,2100,.1);puff(T('i2',1.2),.6,.05,.1)
def wind(a,b,g):n=int((b-a)*SR);e=np.arange(n)/SR;put('amb',a,bp(noise(b-a)[:n],120,620)*(1+.5*np.sin(2*np.pi*.23*e+1))*np.minimum(1,np.minimum(e/.15,(b-a-e)/.05)),g)
wind(T('roof'),end('hero'),.11)
t=.2
while t<T('stuff'):
    if rng.random()<.86:tick(t,rng.uniform(.010,.022),rng.uniform(1200,1900),.5)
    t+=rng.uniform(.07,.2) if rng.random()<.93 else rng.uniform(.5,1.1)
nn=N+SR*4;am=lp(rng.standard_normal(nn),420)*.011+.003*np.sin(2*np.pi*120*np.arange(nn)/SR);am[int(T('roof')*SR):]*=.3;B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
# --- music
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

walk(.15,T('f1',.8),.46,.30);hit(T('f1',2.45),(45,52),.3)
walk(T('sign'),T('d1'),.36,.38);hit(T('d1',.05),(45,51),.2)
walk(T('f2',.1),T('f2',2.0),.46,.26,1,8);hit(T('b2',.05),(45,51,57),.32)
walk(T('f3',1.45),T('inhale',.3),.30,.30,0,0,1)
for k in range(9):put('mus',T('inhale',.3)+1.25*(k/9)**.8,pluck(57+k,.4,.6),.2+.02*k)
walk(T('f0',.2),T('ext',.4),.60,.18,0,0,0);hit(T('ext',2.45),(45,51,57),.28)
hit(T('f5',.1),(45,52),.2);walk(T('f6',.1),T('f6',2.7),.46,.24,1,4);hit(T('b3',1.75),(44,51),.3)
walk(T('paper',.1),T('paper',2.0),.40,.28,1,8);hit(T('paper',2.2),(45,51,56),.25);walk(T('mm'),T('mm',3.1),.40,.32,1,0)
# rooftop: slow heroic strings under the tune
def pad(t0,d,ms,g):
    n=int(d*SR);e=np.arange(n)/SR;x=np.zeros(n)
    for m in ms:
        f=440*2**((m-69)/12)
        for dt in(-.12,.0,.11):
            ph=2*np.pi*(f*2**(dt/12)*e)+.12*np.sin(2*np.pi*5.1*e+m);x+=sum(np.sin(k*ph)/k**1.5 for k in range(1,7))
    x=lp(x,2200)/len(ms)/3*np.minimum(1,np.minimum(e/.5,(d-e)/.6));put('mus',t0,x,g*.8,-.25);put('mus',t0+.011,x,g*.8,.25)
r0=T('roof')
for o,d,ms in((0,3.1,(45,57,64,69)),(2.9,2.6,(41,57,60,65)),(5.2,2.6,(43,55,62,67)),(7.5,2.6,(45,57,60,64)),(9.7,3.0,(41,53,60,69)),(12.4,3.4,(45,57,64,72))):pad(r0+o,d,ms,.17)
for k,m in enumerate((69,72,76,81)):put('mus',r0+.3+k*.55,pluck(m,1.8,.6),.26,.2)
e0=T('hero',4.75);hit(e0,(33,45,57,60,64,69),.36)
# --- mix
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox'];ve=lp(np.abs(v).sum(1),4);duck=1-.55*np.clip(ve/(ve.max()*.35),0,1)
mix=rev(v,.13)+rev(B['fx'],.16)+rev(B['mus'],.12)*duck[:,None]+B['amb'];mix=mix[:N];f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.25/np.quantile(abs(mix),.9995))*.88;sf.write('mix.wav',mix,SR);print(TOT,np.sqrt((mix**2).mean()))
for k,(a,d) in ED.items():print(k,round(a,1),round(20*np.log10(np.sqrt((mix[int(a*SR):int((a+d)*SR)]**2).mean())),1),end=' | ')
