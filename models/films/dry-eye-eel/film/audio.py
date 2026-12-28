import json,math,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TITLE=2.4;rng=np.random.default_rng(3);EJ=json.load(open('edit.json'));ED={n:(a/24,k/24) for n,a,k in EJ['ed']};LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values())+TITLE;N=int(TOT*SR)
B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:max(0,len(B[b])-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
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


OFF=dict(e1=('intro',.5),e2=('intro',2.65),e3=('eye',.15),e4=('suit',.25),e5=('sniff',1.55),e6=('bin',2.15),e7=('cone',1.1),e8=('bite',1.85),e9=('shop',.4),c1=('shop',2.45),c2=('cash',.30),e10=('chewy',.45),e11=('crust',1.65),e12=('crust',4.25),e13=('think',.25),e14=('air',2.55),e15=('end',1.55),e16=('end',3.35))
def crackle(t0,d,n,g,lo=1200,hi=7000,pan=0):
    """dry skin: many tiny snaps"""
    for a in np.sort(rng.uniform(0,d,n)):
        m=int(.02*SR);put('fx',t0+a,bp(noise(.02)[:m],lo,hi)*env(m,.0004,rng.uniform(.0015,.005)),g*rng.uniform(.3,1),pan)
def creak(t0,d,g,f=210,pan=0):
    n=int(d*SR);e=np.arange(n)/SR;r=22+26*np.sin(np.pi*e/d);p=np.cumsum(r)/SR;x=np.exp(-(p%1)*9)*np.sin(2*np.pi*f*(1+.25*np.sin(np.pi*e/d))*e);put('fx',t0,bp(x+.4*bp(noise(d)[:n],600,2500)*np.exp(-(p%1)*9),150,3200)*np.hanning(n)**.5,g,pan)
VT=[]
def comp(x,thr,ratio,rel=9):
    """smooth compressor on a mono or stereo signal; thr is linear"""
    m=np.abs(x) if x.ndim==1 else np.abs(x).max(1);e=np.maximum(lp(np.maximum(m,lp(m,60,1)),rel,1),1e-6)*1.8;g=np.minimum(1,(e/thr)**(1/ratio-1));return x*(g if x.ndim==1 else g[:,None])
def level(x,db):
    h=int(.05*SR);r=np.array([np.sqrt((x[a:a+h]**2).mean()) for a in range(0,max(1,len(x)-h),h)]);r=r[r>r.max()*.2];return x*10**(db/20)/np.sqrt((r**2).mean())
def voicefix(x,eel):
    """even, clear speech: rumble and boxiness out, consonants forward, steady level"""
    x=x-lp(x,95);x=x-.30*bp(x,220,420,1);x=x+.75*bp(x,2000,5200,1)+.25*bp(x,5200,10000,1);x=comp(level(x,-20),.09,3);return level(x,-17)
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');eel=k[0]=='e'
    if eel:       # a dusty, scratchy layer that follows the voice
        en=lp(np.abs(x),18);x=x+.12*en*bp(rng.standard_normal(len(x)),1800,6000)       # only a trace of dust, the words stay clean
    x=voicefix(x,eel)
    if sh in('shop','cash','chewy'):x=room(x,.10,.10)
    put('vox',T(sh,o),x,1.,0 if eel else .15);VT.append((T(sh,o),T(sh,o)+LN[k]['dur']))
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

def step(t0,g=.16,pan=0):put('fx',t0,thud(150,.02,.12)+bp(noise(.12),900,4200)*env(int(.12*SR),.001,.010)*.7,g,pan)

def swoosh(t0,d,g,pan=0,lo=2200,hi=8500):n=int(d*SR);put('fx',t0,bp(noise(d)[:n],lo,hi)*np.hanning(n),g,pan)      # nylon rubbing
def sniff(t0,g=.3,d=.12):n=int(d*SR);u=np.arange(n)/n;put('fx',t0,(bp(noise(d)[:n],900,5200)+.5*bp(noise(d)[:n],2500,9000))*u**.6*(1-u)**.35,g)
def sniffs(sh,a,b,f=5.2,g=.3):
    k=0
    while a+(2*k+.25)/f<b:sniff(T(sh,a+(2*k+.1)/f),g,.8/f);k+=1
def crunch(t0,g,n=9,d=.13,lo=300,hi=3500):
    for q in np.sort(rng.uniform(0,d,n)):m=int(.045*SR);put('fx',t0+q,bp(noise(.045)[:m],lo,hi)*env(m,.0008,.011),g*rng.uniform(.4,1))
def snapjaw(t0,g=.6):put('fx',t0,thud(140,.03,.15),g*.9);snap(t0,g*.6);
def ding(t0,g=.3,muf=None):
    x=ring([2093,4210,5590,7300],[.9,.45,.25,.12],[.5,.28,.16,.08],2.4);x=lp(x,muf)*1.5 if muf else x;put('fx',t0,x,g)
def gulp(t0,g=.4):n=int(.22*SR);e=np.arange(n)/SR;f=210-420*e+900*np.clip(e-.12,0,1);put('fx',t0,np.sin(2*np.pi*np.cumsum(f)/SR)*np.hanning(n),g)
def chews(sh,a,b,g=.2,f=2.1,lo=300,hi=2600):
    k=0
    while a+(k+1)/f<b+.2:crunch(T(sh,a+(k+.95)/f),g,6,.09,lo,hi);k+=1
def steps(sh,v,L,n,off=0,g=.16):
    for k in range(n):step(T(sh,off+(k*L+.1)/v),g);swoosh(T(sh,off+(k*L-.1)/v),.22,g*.55,.25*(-1)**k)
steps('wide',.80,.62,5);creak(T('wide',1.4),.4,.05)
creak(T('intro',.15),.35,.10);crackle(T('intro',3.9),.9,30,.30);crackle(T('intro',.9),1.8,10,.12)
crackle(T('eye',1.55),.35,34,.40);creak(T('eye',1.55),.32,.18,320);crackle(T('eye',2.05),.4,26,.30)
z0=T('suit',1.45);n=int(.72*SR);e=np.arange(n)/SR;tr=np.exp(-((np.cumsum(70+190*e/.72)/SR)%1)*5);put('fx',z0,bp(noise(.72)[:n]*tr,1200,9000)*np.hanning(n)**.3,.34);tick(z0+.72,.2,2100)
creak(T('sniff',.22),.25,.14);sniffs('sniff',.55,1.32,5.2,.42);sniffs('sniff',2.75,3.15,5.2,.38);crackle(T('sniff',.25),.3,12,.2)
steps('track',.62,.42,4,0,.12);sniffs('track',.05,2.75,4.6,.36);crackle(T('track',.2),2.5,24,.15)
def tin(t0,g):put('fx',t0,ring([310,523,790,1240],[.10,.07,.05,.03],[.4,.3,.25,.2],.5),g)
sniffs('bin',.05,1.25,4.6,.30)
for a in(.12,.40,.66,.95,1.28):tin(T('bin',a),.20);crackle(T('bin',a),.18,9,.25,2500,10000)
swoosh(T('bin',1.35),.4,.12);crackle(T('bin',1.5),.3,12,.18,2500,10000)
creak(T('cone',.35),.45,.12);creak(T('cone',2.35),.4,.12,180)
swoosh(T('bite',.10),.42,.12);snapjaw(T('bite',.60),.9);crunch(T('bite',.62),.5,14,.16,250,3000);chews('bite',1.2,1.85,.34);chews('bite',3.0,3.5,.30)
tick(T('peg',.45),.10,1700);put('fx',T('peg',.45),ring([1700,2600],[.12,.07],[.3,.2],.4),.05)
creak(T('bell',.35),.35,.10);swoosh(T('bell',1.08),.3,.14);snapjaw(T('bell',1.40),.7);ding(T('bell',1.41),.34)
for a in(2.30,):ding(T('bell',a),.10,2600)
ding(T('cash',.12),.08,2600);ding(T('cash',1.25),.08,2600);ding(T('chewy',.25),.10,2600);gulp(T('chewy',1.78));ding(T('chewy',2.12),.20,3400)
crackle(T('crust',.68),.2,22,.42);tick(T('crust',1.03),.10,700);put('fx',T('crust',1.03),thud(260,.02,.1),.2);creak(T('crust',1.0),.4,.10);swoosh(T('crust',3.0),.3,.10);snapjaw(T('crust',3.42),.45);chews('crust',3.7,4.25,.42,2.1,900,6000)
creak(T('think',3.45),.45,.14,250);crackle(T('think',3.5),.3,16,.22)
creak(T('air',.25),.5,.12);snapjaw(T('air',.93),.75);chews('air',1.1,1.95,.16,2.1,200,1200);gulp(T('air',1.98))
sniffs('end',.35,1.25,4.4,.38);creak(T('end',1.35),.3,.10);creak(T('end',2.55),.5,.10);steps('end',.8,.62,3,4.1,.17)
# street air
nn=N+SR*4;am=lp(rng.standard_normal(nn),300)*.016+bp(rng.standard_normal(nn),300,1500)*.004*(1+.5*np.sin(2*np.pi*.11*np.arange(nn)/SR));B['amb'][:,0]=am;B['amb'][:,1]=np.roll(am,1733)
for t in np.arange(.8,TOT-1,1.0):      # a few small birds, a long way off
    if rng.random()<.4:
        for k in range(rng.integers(2,5)):
            n=int(.06*SR);e=np.arange(n)/SR;f=rng.uniform(3400,4600);put('amb',t+rng.uniform(0,.3)+k*.11,np.sin(2*np.pi*(f*e+f*2*e*e))*np.hanning(n),.012,.6 if k%2 else -.5)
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


def bass(t0,t1,beat,g):walk(t0,t1,beat,g,0,0,0)
walk(T('wide',.1),T('intro',.35),.46,.34);hit(T('intro',2.45),(45,51),.24);hit(T('eye',1.9),(44,50,56),.26);hit(T('suit',2.2),(45,57,60,64),.32)
walk(T('track',.05),T('bin',1.3),.30,.38,1,4);hit(T('bin',2.95),(45,),.3);hit(T('cone',.4),(45,52),.26);hit(T('cone',2.5),(44,51),.26)
walk(T('bite',2.95),T('shop',.25),.30,.34,1,8);hit(T('shop',3.15),(44,50),.28);hit(T('peg',.45),(45,51,57),.34)
hit(T('crust',1.15),(45,52),.22);hit(T('crust',4.95),(44,50,57),.24);bass(T('think',.2),T('think',3.4),.60,.24)
# the dream: warm swelling chord and a music box
a0,a1=T('dream',-.15),end('dream')+.25;n=int((a1-a0)*SR);e=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*440*2**((m-69)/12)*(1+.0015*np.sin(2*np.pi*4.6*e+m))*e)*w for m,w in((45,.5),(52,.5),(57,.5),(61,.42),(64,.42),(69,.3),(73,.2),(76,.16)));put('mus',a0,pad*np.minimum(1,np.minimum(e/.6,(e[-1]-e)/.25)),.085)
for k,m in enumerate((81,85,88,93,92,88,85,88,81)):put('mus',T('dream',.05)+k*.26,ring([440*2**((m-69)/12),880*2**((m-69)/12)*1.003],[.55,.18],[.5,.12],1.2),.085,.4*math.sin(k))
hit(T('air',2.1),(45,57),.22);walk(T('air',2.95),T('end',.2),.30,.30,1,12);hit(T('end',2.6),(44,50),.2);walk(T('end',4.05),T('end',6.0),.40,.38,1,0);e0=end('end');hit(e0+.05,(45,57,60,64,69),.38)
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
from scipy.ndimage import minimum_filter1d,uniform_filter1d
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
L=N+SR*4;t_=np.zeros(L)
for a,b in VT:t_[max(0,int((a-.18)*SR)):int((b+.12)*SR)]=1
sp=np.clip(uniform_filter1d(uniform_filter1d(t_,int(.16*SR)),int(.16*SR)),0,1)[:,None]          # 1 while somebody talks, with soft ramps
st=lambda f,x:np.stack([f(x[:,c]) for c in(0,1)],1)
mu=st(lambda q:lp(q-lp(q,85),6200,1),B['mus']);mu=mu+.35*st(lambda q:bp(q,250,900,1),mu)          # warmer, no rumble, no fizz
mu=comp(rev(mu,.20),np.quantile(abs(mu),.95)*.8,2.5,5);act=np.abs(mu).max(1)>np.abs(mu).max()*.02;mu*=10**(-25.5/20)/np.sqrt((mu[act]**2).mean())
fx=B['fx']-st(lambda q:lp(q,70),B['fx']);fx=rev(fx,.10);fx=np.tanh(comp(fx,.16,3,20)/.42)*.42*.62
vo=rev(B['vox'],.035)
mu*=10**(-9*sp/20);fx*=10**(-7*sp/20);bed=mu+fx+B['amb']*.55
mix=(vo+bed)[:N];f=int(.7*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
def limit(x,ceil):
    w=int(.004*SR);p=np.abs(x).max(1);g=np.minimum(1,ceil/np.maximum(p,1e-9));g=minimum_filter1d(g,2*w+1);g=np.minimum(g,minimum_filter1d(g,int(.03*SR)));return x*uniform_filter1d(g,w)[:,None]
pre=mix*1.;mix=limit(mix*10**(float(__import__('os').environ.get('GAIN','6'))/20),10**(-2/20));sf.write('mix.wav',mix,SR,subtype='PCM_24')
for k,(a,b) in zip(OFF,VT):
    q=slice(int(a*SR),int(b*SR));r=lambda x:db(bp(x[q].mean(1),300,4000));print(k,'voice over the rest %.0f dB'%(r(vo)-r(bed)),end=' | ')
print()
for k,(a,d) in ED.items():print(k,round(db(mix[int(a*SR):int((a+d)*SR)]),1),end=' | ')

G=float(__import__('os').environ.get('GAIN','6'));rd=20*np.log10(np.maximum(np.abs(pre).max(1)*10**(G/20)/10**(-2/20),1));print('\nlimiter: over ceiling %.2f%% of samples, worst %.1f dB'%((rd>0).mean()*100,rd.max()))
sf.write('/tmp/vo.wav',np.concatenate([vo[:N]]),SR)
