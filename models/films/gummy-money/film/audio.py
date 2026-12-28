import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TITLE=2.4;rng=np.random.default_rng(3);EJ=json.load(open('edit.json'));ED={n:(a/24,k/24) for n,a,k in EJ['ed']};LN=json.load(open('tts/lines.json'))
TOT=max(a+k for a,k in ED.values())+TITLE;N=int(TOT*SR)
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

def tick(t0,g=.2,f=2600,pan=0):
    n=int(.05*SR);e=np.arange(n)/SR;put('fx',t0,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan)

OFF=dict(e1=('pit',.10),e2=('cu',.75),e3=('count',.65),e4=('count',2.55),e5=('shop',.95),k1=('deb1',1.0),e6=('all',.45),k2=('slam',1.05),e7=('bench',.55),e8=('dang',1.05),c1=('aye',1.15),e9=('boog',1.0),c2=('after',1.35))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav')
    if k[0]=='c':x=x+.35*lp(x,220)
    put('vox',T(sh,o),x,1.0 if k[0]=='c' else .92 if k[0]=='e' else .85,0 if k[0]!='k' else -.15)
def swish(t0,d,lo,hi,g,pan=0):n=int(d*SR);put('fx',t0,bp(noise(d)[:n],lo,hi)*np.hanning(n),g,pan)
def clink(t0,g=.2,pan=0):
    f=rng.uniform(3200,6200);put('fx',t0,ring([f,f*1.51,f*2.3],[.09,.06,.03],[.5,.35,.2],.35)+bp(noise(.35),3000,11000)*env(int(.35*SR),.0005,.004)*.4,g,pan)
def pailc(t0,g=.3):put('fx',t0,ring([410,655,1030,1720,2540],[.16,.12,.08,.05,.03],[.5,.4,.35,.25,.2],.6),g);clink(t0,g*.6)
def crackle(t0,d,g=.1,n=26):
    for q in rng.uniform(0,d,n):m=int(.012*SR);put('fx',t0+q,bp(noise(.012)[:m],1800,8500)*env(m,.0003,.002),g*rng.uniform(.3,1),rng.uniform(-.2,.2))
def sniff(t0,g=.16,d=.13):n=int(d*SR);put('fx',t0,bp(noise(d)[:n],900,5200)*np.hanning(n)**.7*(1+.5*np.sin(2*np.pi*46*np.arange(n)/SR)),g)
def scrape(t0,d,g,lo=250,hi=2600):n=int(d*SR);put('fx',t0,bp(noise(d)[:n],lo,hi)*(.55+.45*np.sin(2*np.pi*rng.uniform(5,8)*np.arange(n)/SR))*np.hanning(n)**.5,g)
def squish(t0,g=.25,d=.16):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,bp(noise(d)[:n],250,2200)*np.hanning(n)*(1+.8*np.sin(2*np.pi*(38*e+90*e*e))),g);bubble(t0+.03,g*.35,rng.uniform(220,380))
def step(t0,g=.16,pan=0):put('fx',t0,thud(150,.02,.12)+bp(noise(.12),900,4200)*env(int(.12*SR),.001,.010)*.7,g,pan)

# walk in, sniffing
for k in range(4):step(T('wide',.15)+k*.46/.85*1.0,.16,-.4+.15*k)
for k in range(4):put('fx',T('wide',.3)+k*.5,ring([1450,2100],[.05,.03],[.3,.2],.3),.05)
for k in range(8):sniff(T('wide',2.02)+k*.12,.20)
for k in range(5):clink(T('pit',.2)+k*.33,.035,rng.uniform(-.4,.4))
crackle(T('cu',1.1),.75,.16,34)
# head through the grate
scrape(T('below',.4),.75,.20);put('fx',T('below',1.0),ring([196,310,523],[.5,.35,.2],[.4,.3,.2],1.2),.16);crackle(T('below',.5),.9,.10)
swish(T('below',1.55),.16,400,2500,.25);put('fx',T('below',1.71),thud(190,.03,.15)+bp(noise(.15),1500,7000)*env(int(.15*SR),.0005,.012),.5);scrape(T('below',2.65),.45,.20)
for k in range(5):scrape(T('neck',.1)+k*.4,.3,.13,200,1500)
for k in range(9):clink(T('neck',.3)+k*.2,.045,.1)
swish(T('spit',.55),.25,500,3000,.10)
for i in range(20):(pailc if i%6==0 else clink)(T('spit',.96)+.022*i,.17 if i%6==0 else .20,rng.uniform(-.2,.2)) if i%6 else pailc(T('spit',.96)+.022*i,.22)
for o in(0,.8):
    for k in range(3):scrape(T('mont',o+.03)+k*.25,.22,.18,200,2000)
    for k in range(7):clink(T('mont',o+.1)+k*.1,.09)
put('fx',T('mont',1.62),ring([196,310,523],[.5,.35,.2],[.4,.3,.2],1.0),.14);swish(T('mont',1.65),.35,300,2500,.2)
clink(T('count',2.35),.30);clink(T('count',2.43),.12);crackle(T('count',.4),.5,.10)
for k in range(5):step(T('door',.15)+k*.54,.18,-.3+.1*k);clink(T('door',.3)+k*.54,.05)
def bell(t0,g=.2):put('fx',t0,ring([2093,2637,4180,5600],[.5,.4,.2,.1],[.5,.35,.2,.1],1.8),g)
bell(T('door',2.2),.16);pailc(T('shop',.21),.55);put('fx',T('shop',.21),thud(110,.06,.3),.5)
for k in range(6):clink(T('shop',.24)+k*.05,.12)
# the sack
swish(T('slam',.12),.32,200,1500,.3);put('fx',T('slam',.42),thud(58,.16,.7),1.25);put('fx',T('slam',.42),bp(noise(.3),120,1800)*env(int(.3*SR),.001,.06),.8);squish(T('slam',.45),.30,.25)
for k in range(9):put('fx',T('slam',.47)+k*.06,ring([rng.uniform(1500,2600)],[.05],[.4],.2),.05*np.exp(-k*.3),rng.uniform(-.5,.5))     # jars rattle
for k in range(3):squish(T('bench',1.95)+k*.11,.16)
squish(T('chew',.45),.30)
for k in range(7):squish(T('chew',.85)+k*.68*(1+.05*k)*.62,.34*np.exp(-k*.12),.15)
n=int(.8*SR);e=np.arange(n)/SR;put('fx',T('goo',.5),bp(noise(.8)[:n],300,1800)*np.hanning(n)*(1+.9*np.sin(2*np.pi*(14*e+22*e*e))),.26);squish(T('goo',.45),.2)
swish(T('label',.72),.35,1800,8000,.13);tick(T('label',1.42),.10,700)
crackle(T('dang',.3),.45,.16,24)
# another handful, and eight legs in tracksuit trousers coming closer
for k in range(2):squish(T('loom',.75)+k*.12,.13)
squish(T('loom',1.6),.18)
for k in range(5):squish(T('loom',1.85)+k*.42,.14,.13)
for k in range(17):q=T('loom',1.05)+k*.10;put('fx',q,thud(105+15*(k%3),.04,.2)+bp(noise(.2),700,3200)*env(int(.2*SR),.0005,.010)*.8,.16+.022*k,-.8+.05*k)
for k in range(8):swish(T('loom',1.05)+k*.2,.18,2500,8000,.03+.006*k,-.6+.07*k)
put('fx',T('loom',2.78),thud(48,.2,.8),.7)
for a in(.30,.62):tick(T('aye',a),.10,820)
# grab, lift, swallow
swish(T('grab',.12),.45,150,1400,.38);put('fx',T('grab',.68),thud(130,.05,.25)+bp(noise(.25),900,5200)*env(int(.25*SR),.0005,.018),1.0);tick(T('grab',.69),.5,640);swish(T('grab',1.05),.8,300,2400,.16)
for k in range(7):swish(T('grab',1.2)+k*.24,.16,900,5000,.08);swish(T('eat',.05)+k*.24,.16,900,5000,.10)
put('fx',T('eat',.25),lp(noise(.6),500)*np.hanning(int(.6*SR)),.8);swish(T('eat',.75),.5,200,1600,.4);put('fx',T('eat',1.31),thud(70,.10,.5),1.1);put('fx',T('eat',1.31),bp(noise(.2),500,4500)*env(int(.2*SR),.0005,.02),.8);crackle(T('eat',1.32),.35,.30,36)
n=int(.55*SR);e=np.arange(n)/SR;put('fx',T('eat',1.92),np.sin(2*np.pi*(170*e+420*e*e))*np.hanning(n)*.5+bp(noise(.55)[:n],700,4200)*np.hanning(n)*.8,.45)
put('fx',T('eat',2.48),thud(85,.07,.35),.9);bubble(T('eat',2.5),.5,150)
def crunch(t0,g):crackle(t0,.16,g*.8,22);put('fx',t0,bp(noise(.16),250,1600)*env(int(.16*SR),.004,.045),g)
for k in range(2):crunch(T('eat',2.75)+k*.55,.40)
crunch(T('after',.25),.36);crunch(T('after',.80),.32);put('fx',T('after',.45),thud(260,.02,.12)+bp(noise(.12),600,3000)*env(int(.12*SR),.001,.012),.30)
put('fx',T('after',3.02),thud(140,.04,.2),.4);scrape(T('after',2.95),.25,.2,900,5000);swish(T('after',3.15),.7,200,1500,.18)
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


def low(t0,ms,g,d=1.6):
    for m in ms:put('mus',t0,pluck(m,d,.05),g)
walk(.15,T('wide',1.9),.42,.34);hit(T('wide',2.65),(45,51,57),.28)
for k,m in enumerate((69,73,76,81)):put('mus',T('pit',1.35)+k*.09,pluck(m,1.2,.8),.22,.3-.2*k)
hit(T('cu',.2),(45,52),.28);walk(T('below',.05),T('below',1.55),.30,.34,0,8);hit(T('below',1.72),(44,50,56),.34)
walk(T('neck',.05),end('mont')-.1,.27,.38,1,0);hit(T('count',.12),(45,57,60,64),.32);hit(T('count',2.3),(44,50),.26)
walk(T('door',.05),T('door',2.2),.36,.34,1,8)
hit(T('shop',.25),(45,52),.22);walk(T('shop',3.4),T('deb1',.9),.42,.20,0,4,0);hit(T('all',.1),(52,56),.22);hit(T('slam',1.95),(45,52,57),.30)
walk(T('bench',.05),T('chew',1.9),.46,.19,1,0);hit(T('chew',2.75),(44,50,56),.32);hit(T('goo',.1),(44,51),.20)
hit(T('label',.82),(41,47,53,56),.38);hit(T('dang',.15),(45,),.26);hit(T('dang',2.45),(40,52),.24)
walk(T('loom',.05),T('loom',1.0),.50,.24,1,0,0)
for k in range(8):put('mus',T('loom',1.05)+k*.21,pluck(33+(k%2),.7,.05),.30+.05*k)
low(T('loom',2.8),(33,40,45),.7);low(T('aye',.1),(33,),.45);low(T('boog',.1),(32,44),.4)
for k in range(14):put('mus',T('grab',.7)+k*.13,pluck(45+k,.4,.5),.24+.01*k,.3*(-1)**k)
hit(T('eat',.05),(44,50,56,62),.4);walk(T('eat',.3),T('eat',1.25),.16,.36,1,8);low(T('eat',1.31),(28,40),.8)
for k,m in enumerate((57,56,55,54,53,52)):put('mus',T('eat',1.95)+k*.085,pluck(m,.5,.6),.28)
hit(T('after',.05),(45,),.22);walk(T('after',2.45),end('after'),.40,.34,1,8);e0=end('after');hit(e0+.05,(45,57,60,64,69),.36)
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox'];ve=lp(np.abs(v).sum(1),4);duck=1-.55*np.clip(ve/(ve.max()*.35),0,1)
mix=rev(v,.13)+rev(B['fx'],.16)+rev(B['mus'],.12)*duck[:,None]+B['amb'];mix=mix[:N];f=int(.7*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.25/np.quantile(abs(mix),.9995))*.88;sf.write('mix.wav',mix,SR);print(TOT,np.sqrt((mix**2).mean()))
for k,(a,d) in ED.items():print(k,round(a,1),round(20*np.log10(np.sqrt((mix[int(a*SR):int((a+d)*SR)]**2).mean())),1),end=' | ')
if __import__('os').environ.get('CHK'):
    print()
    for k,(sh,o) in list(OFF.items()):
        a=int(T(sh,o)*SR);b=a+int(LN[k]['dur']*SR);r=lambda n:20*np.log10(np.sqrt((bp(B[n][a:b].mean(1),300,4000)**2).mean())+1e-9);print(k,'vox %.0f fx %.0f mus %.0f'%(r('vox'),r('fx'),r('mus')))
