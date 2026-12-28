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

OFF=dict(f1=('f1',.55),f2=('f2',.75),f4=('f4',.6),l1=('lady',.75),f5=('f5',.85),f6=('mid',2.05),f7=('after',.25),f8=('door',.35),f9=('no2',1.25),f10=('end',2.1))
for k,(sh,o) in OFF.items():
    x=wav(f'tts/{k}.wav');fish=k[0]=='f'
    if fish:x=x+.22*lp(x,300);bubble(T(sh,o)-.07,.07,420);bubble(T(sh,o)+len(x)/SR-.02,.05,560)
    put('vox',T(sh,o),x,.92 if fish else .85,0 if fish else -.2)
x=wav('tts/f3.wav');x=x+.22*lp(x,300);put('vox',T('button')-.55,x,.9);bubble(T('button')-.62,.07,420)      # starts under the speed sign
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

def passby(t0,v,dist,pan0,g,deep=0,horn=0):
    """one car going by: tyre and wind noise, engine tone with a real Doppler drop"""
    d=2.4;n=int(d*SR);t=np.arange(n)/SR-d/2;x=v*t;r=np.sqrt(x*x+dist*dist);a=(dist/r)**1.25;vr=v*x/r;dop=343/(343+vr)
    f0=(95 if deep else 145)*rng.uniform(.9,1.12);ph=2*np.pi*np.cumsum(f0*dop)/SR;e=sum(np.sin(k*ph+k)/k**.8 for k in(1,2,3,4,6));w=noise(d)[:n]
    br=np.clip((dop-.86)/.32,0,1);lo=bp(w,90,700);hi=bp(noise(d)[:n],600,5200);y=(lo*.9+hi*(.25+.75*br)*.75+e*.16)*a;p=np.clip(pan0*x/8,-.85,.85) if pan0 else np.zeros(n)
    if horn:
        h=sum(np.sign(np.sin(2*np.pi*np.cumsum(f*dop)/SR)) for f in(392,494));y+=lp(h,2600)*.22*a*((t>-.55)&(t<.35))
    i=int((t0-d/2)*SR);s=max(0,-i);y=y[s:];p=p[s:];i=max(0,i);m=min(len(y),len(B['fx'])-i);y=y[:m]*g;p=p[:m];B['fx'][i:i+m,0]+=y*np.sqrt((1-p)/2)*1.2;B['fx'][i:i+m,1]+=y*np.sqrt((1+p)/2)*1.2
# which way a near-lane car moves across the picture, and how close the camera is
SIDE=dict(wide=(1,3),f1=(-1,3),shoe=(1,1.5),f2=(-1,1.8),speed=(-1,3),button=(1,3),signal=(1,3.5),case=(-1,2),f4=(-1,2.5),lady=(-1,2.2),lwalk=(-1,3.5),f5=(-1,2.5),run=(-1,2.2),mid=(-1,2.2),hen=(1,4),no2=(-1,4),end=(-1,4))
q=0
for n,ps in EJ['ps'].items():
    sd,ds=SIDE[n]
    for T0,ln,i,v in ps:
        q+=1;passby(T(n,T0),v,ds*(1 if ln=='n' else 1.7),sd*(1 if ln=='n' else -1),.50 if ln=='n' else .36,deep=i==7,horn=(n,T0) in(('shoe',1.10),('run',1.22),('mid',.62),('end',1.95)))
def step(t0,g=.16,pan=0):put('fx',t0,thud(150,.02,.12)+bp(noise(.12),900,4200)*env(int(.12*SR),.001,.010)*.7,g,pan)
# speed sign, button, signal
for a in(.45,1.1,1.75):tick(T('speed',a),.22,1500)
for b_ in EJ['bp']:put('fx',T('button',b_),thud(420,.012,.07)+bp(noise(.07),1200,5000)*env(int(.07*SR),.0005,.006),.45)
def beep(t0,f,d=.09,g=.10):n=int(d*SR);e=np.arange(n)/SR;put('fx',t0,np.sin(2*np.pi*f*e)*np.minimum(1,np.minimum(e,d-e)/.006),g)
beep(T('signal',.95),1320);beep(T('signal',1.07),1320);beep(T('signal',1.20),440,.28,.13)
# the briefcase
t0=T('case',1.33);put('fx',t0,thud(75,.10,.5),1.1);put('fx',t0,bp(noise(.25),200,3000)*env(int(.25*SR),.001,.05),.8);clatter(t0+.03,.3,-.3)
for k in range(7):tick(T('case',1.5)+k*.13*(1+k*.08),.12*np.exp(-k*.35),1700+60*(k%2))     # empty handle squeaks to rest
# lady: cane and shuffles
for k in range(5):tick(T('lady',2.95)+k*.46,.12,900,-.2)
for k in range(7):tick(T('lwalk',.1)+k*.46,.10,900,.1);step(T('lwalk',.3)+k*.46,.05,.1)
# run and freeze
for k in range(5):step(T('run',.22)+k*.22,.30,-.3+.12*k)
swish(T('run',1.02),.25,1500,6000,.10)
# hen
def cluck(t0,g=.3,f=620,d=.11,pan=0,up=0):
    n=int(d*SR);e=np.arange(n)/SR;u=e/d;ff=f*(1+.35*np.sin(np.pi*u)*(1 if not up else 0)+up*u);ph=2*np.pi*np.cumsum(ff)/SR;x=sum(np.sin(k*ph)*a for k,a in((1,.5),(2,1),(3,.7),(4,.35),(5,.2)))*(1+.5*np.sin(2*np.pi*70*e))*np.sin(np.pi*u)**.5;put('fx',t0,bp(x,350,4200),g*.42,pan)
def bawk(t0,g=.3,pan=0):cluck(t0,g*.8,560,.08,pan);cluck(t0+.13,g*.8,570,.08,pan);cluck(t0+.27,g*1.2,640,.34,pan,.55)
for a in(.25,.62,1.0,1.75,1.95):cluck(T('hen',a),.28,rng.uniform(540,660))
for a in(.12,.5):cluck(T('screech',a),.22,600)
bawk(T('screech',1.55),.36)
for a in(.1,1.7,2.1,2.9,3.2):cluck(T('after',a),.16,rng.uniform(540,640),.1,-.2)
for a in(.3,.75):cluck(T('end',a),.13,600,.1,-.2)
bawk(T('end',4.15),.30,-.3)
# tyre screech and stop
d=1.05;n=int(d*SR);e=np.arange(n)/SR;ff=1150-330*e/d+25*np.sin(2*np.pi*23*e);ph=2*np.pi*np.cumsum(ff)/SR;x=(np.sin(ph)+.6*np.sin(1.503*ph)+.4*np.sin(2.01*ph)+.5*bp(noise(d)[:n],900,3800))*np.minimum(1,e/.12)*np.minimum(1,(d-e)/.05);put('fx',T('screech',0),x,.20,.1);put('fx',T('screech',1.0),thud(60,.10,.4),.5)
for k in range(3):put('fx',T('screech',1.05)+k*.16,ring([310,470],[.05,.03],[.3,.2],.3),.10*np.exp(-k*.8))
# more brakes behind it, then idling engines
def brake(t0,g,f,pan):d=.6;n=int(d*SR);e=np.arange(n)/SR;ph=2*np.pi*np.cumsum(f*(1-.2*e/d)+18*np.sin(2*np.pi*27*e))/SR;put('fx',t0,(np.sin(ph)+.5*np.sin(1.5*ph)+.4*bp(noise(d)[:n],900,3500))*np.hanning(n)**.5,g,pan)
brake(T('screech',1.35),.07,980,-.4);brake(T('screech',1.75),.06,1240,.5)
a0,a1=T('screech',1.0),end('truck');n=int((a1-a0)*SR);e=np.arange(n)/SR;put('fx',a0,lp(np.sign(np.sin(2*np.pi*27*e+.6*np.sin(2*np.pi*1.3*e)))+.7*np.sign(np.sin(2*np.pi*33.5*e)),220)*np.minimum(1,np.minimum(e/.5,(e[-1]-e)/.3)),.055)
for k in range(7):step(T('after',1.35)+k*.60,.13,-.2+.05*k)
for k in range(3):step(T('truck',2.05)+k*.3,.2,.2)
for k in range(3):bubble(T('truck',1.25)+k*.13,.15-.03*k,360+80*k)
for k in range(3):step(T('door',.2)+k*.5,.18)
tick(T('door',1.95),.10,1300)
put('fx',T('moved',.08),ring([220,277,330],[.9,.7,.5],[.4,.3,.25],1.6),.08)
for k in range(3):bubble(T('no2',2.15)+k*.12,.10,420+60*k)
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

walk(.15,T('f1',2.9),.46,.34);hit(T('shoe',.05),(45,52),.3)
walk(T('f2',.05),T('speed',1.7),.46,.32,1,4);walk(T('button'),T('signal',.95),.23,.34,1,0,1);hit(T('signal',1.2),(44,50),.4)
walk(T('case',.1),T('case',1.25),.40,.40,1,8);hit(T('f4',.25),(45,51,57),.32)
walk(T('lady',.1),T('lwalk',2.95),.60,.30,1,0,0)
hit(T('f5',.1),(45,),.3);hit(T('f5',1.85),(52,),.3);walk(T('run',.12),T('run',1.0),.17,.42,1,0,1)
hit(T('mid',1.95),(45,48,54),.26);walk(T('hen',.05),T('screech',.1),.30,.36,1,4)
hit(T('screech',1.6),(57,64),.25);walk(T('after',.1),T('truck',.65),.40,.42,1,0);hit(T('truck',1.2),(44,50,56),.32);walk(T('truck',2.0),end('truck'),.20,.40,1,8)
for k,m in enumerate((57,61,64,69,73,76)):put('mus',T('door',.1)+k*.12,pluck(m,1.3,.8),.26,.3-.1*k)
hit(T('moved',.15),(45,51,57),.32);hit(T('no2',.7),(44,50),.3)
walk(T('end',.1),T('end',3.0),.46,.30,1,0,1);walk(T('end',4.3),T('end',5.3),.40,.34,1,8);e0=end('end');hit(e0+.05,(45,57,60,64,69),.36)
ir=np.stack([noise(.45)*np.exp(-np.arange(int(.45*SR))/SR/.10) for _ in range(2)],1);ir=np.stack([bp(ir[:,c],250,5000) for c in range(2)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w):return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in range(2)],1)
v=B['vox'];ve=lp(np.abs(v).sum(1),4);duck=1-.55*np.clip(ve/(ve.max()*.35),0,1)
mix=rev(v,.13)+rev(B['fx'],.16)+rev(B['mus'],.12)*duck[:,None]+B['amb'];mix=mix[:N];f=int(.7*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.25/np.quantile(abs(mix),.9995))*.88;sf.write('mix.wav',mix,SR);print(TOT,np.sqrt((mix**2).mean()))
for k,(a,d) in ED.items():print(k,round(a,1),round(20*np.log10(np.sqrt((mix[int(a*SR):int((a+d)*SR)]**2).mean())),1),end=' | ')
if __import__('os').environ.get('CHK'):
    print()
    for k,(sh,o) in list(OFF.items())+[('f3',('button',-.55))]:
        a=int(T(sh,o)*SR);b=a+int(LN[k]['dur']*SR);r=lambda n:20*np.log10(np.sqrt((bp(B[n][a:b].mean(1),300,4000)**2).mean())+1e-9);print(k,'vox %.0f fx %.0f mus %.0f'%(r('vox'),r('fx'),r('mus')))
