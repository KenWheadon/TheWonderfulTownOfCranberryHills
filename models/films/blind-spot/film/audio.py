import json,math,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000;TITLE=2.9;rng=np.random.default_rng(3);EJ=json.load(open('~/w/edit.json'));ED={n:(a/24,k/24) for n,a,k in EJ['ed']};LN=json.load(open('~/w/tts/lines.json'))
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


W='~/w/'
# in which shot, and at which second of it, each line starts: the same numbers as in shots.py
OFF=dict(e1=('walk',.45),e2=('walk',2.95),k1=('flip',3.35),k2=('desk',.35),e3=('desk',1.75),k3=('reason',.30),e4=('two',.50),k4=('food',.65),e5=('noticed',.55),e6=('beans',2.05),k5=('beans',4.0),
d1=('chart1',.55),e7=('e1',.55),d2=('chart2',.35),e8=('e2',.50),d3=('chart3',.25),e9=('chart3',2.95),d4=('diag',.65),d5=('hold',.35),e10=('hold',1.85),d6=('work',1.95),e11=('shoes',.6),e12=('eat',.45),e13=('salty',1.45),d7=('salty',2.85),
e14=('close',1.15),d8=('close',3.2),e15=('guy',.5),d9=('guy',2.65),e16=('guy',4.0),e17=('pov2',.45),e18=('pov2',4.05),d10=('look',1.0),e19=('pov3',.35))
FAR=('d8',)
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

json.dump({k:T(sh,o) for k,(sh,o) in OFF.items()},open(W+'onsets.json','w'))
IN=lambda sh:sh not in('walk','rev','door')
for k,(sh,o) in OFF.items():
    x=wav(W+f'tts/{k}.wav')
    if k[0]=='e':en=lp(np.abs(x),18);x=x+.12*en*bp(rng.standard_normal(len(x)),1800,6000)       # a trace of dust, the words stay clean
    x=voicefix(x,k[0]=='e')
    if IN(sh):x=room(x,.11,.12)
    put('vox',T(sh,o),x,1.,dict(e=0,k=.12,d=-.10)[k[0]] if sh!='guy' else dict(e=.12,d=-.15)[k[0]]);VT.append((T(sh,o),T(sh,o)+LN[k]['dur']))
# ---------------------------------------------------------------- effects
ex=lambda s:np.arange(int(s*SR))/SR
def bonk(t0,g=1.,glass=True):
    e=ex(.9);x=np.sin(2*np.pi*(150*e+4*(1-np.exp(-e/.02))))*np.exp(-e/.07)+.7*np.sin(2*np.pi*430*e)*np.exp(-e/.10)+.45*np.sin(2*np.pi*760*e)*np.exp(-e/.14)+.5*bp(noise(.9),400,3000)*np.exp(-e/.012)
    if glass:x=x+.16*np.sin(2*np.pi*1730*e)*np.exp(-e/.30)+.10*np.sin(2*np.pi*2610*e)*np.exp(-e/.22)
    put('fx',t0,x,.75*g)
def clack(t0,g=.8):
    """the door falls back into its frame"""
    e=ex(.35);put('fx',t0,(thud(120,.05,.35)[:len(e)]+.6*np.sin(2*np.pi*310*e)*np.exp(-e/.05)+.3*np.sin(2*np.pi*890*e)*np.exp(-e/.06)+.5*bp(noise(.35)[:len(e)],500,4000)*np.exp(-e/.008)),g*.6)
def squeak(t0,d,g,f0=1150,f1=760):
    """a dry nose sliding down a window"""
    e=ex(d);f=f0*(f1/f0)**(e/d)*(1+.03*np.sin(2*np.pi*13*e));p=2*np.pi*np.cumsum(f)/SR;w=(.55+.45*np.sin(2*np.pi*17*e))*np.minimum(1,np.minimum(e/.05,(d-e)/.1));put('fx',t0,(np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*w,g)
def patter(sh,a,b,g=.10,hz=7.2,pan=0):
    """a gnome's small boots"""
    for t in np.arange(a,b,1/hz):e=ex(.06);put('fx',T(sh,t),bp(noise(.06),900,5000)*np.exp(-e/.006)+.5*np.sin(2*np.pi*rng.uniform(380,520)*e)*np.exp(-e/.012),g*rng.uniform(.7,1.1),pan)
def hops(sh,a,b,p=.42,g=.10,pan=0):
    for t in np.arange(a,b,p):step(T(sh,t),g,pan);e=ex(.14);f=520+900*e;put('fx',T(sh,t)+.02,np.sin(2*np.pi*np.cumsum(f)/SR)*np.hanning(len(e)),g*.35,pan)
def plop(t0,g=.4,f=330):e=ex(.16);put('fx',t0,np.sin(2*np.pi*(f*e+f*5*e*e))*np.exp(-e/.045)*np.minimum(1,e/.003)+.35*bp(noise(.16),500,3000)*np.exp(-e/.012),g)
def bean(t0,g=.10):e=ex(.07);f=rng.uniform(260,520);put('fx',t0,np.sin(2*np.pi*(f*e+f*2*e*e))*np.exp(-e/.014)+.5*bp(noise(.07),400,2800)*np.exp(-e/.010),g*rng.uniform(.6,1.2),rng.uniform(-.2,.3))
def bounce(t0,times,g=.35,f=420):
    for k,o in enumerate(times):e=ex(.12);q=f*(1+.12*k);put('fx',t0+o,(np.sin(2*np.pi*(q*e-q*1.2*e*e))*np.exp(-e/.028)+.4*bp(noise(.12),700,3500)*np.exp(-e/.007)),g*.72**k)
def marble(t0,d,g,decel=1.6):
    """a hard ball rolling on tiles, slower and slower"""
    e=ex(d);v=np.exp(-e*decel);n=bp(noise(d)[:len(e)],350,2200)*(.6+.4*np.sin(2*np.pi*np.cumsum(9*v)/SR))*v**.5;put('fx',t0,n*np.minimum(1,np.minimum(e/.04,(d-e)/.08)),g)
    x=0.;s=0.
    while s<d:
        s=-np.log(max(1e-3,1-x*decel/6))/decel if x*decel<6 else d
        if s<d:tick(t0+s,g*.5*np.exp(-s*decel*.6),2100)
        x+=.9
def rugroll(t0,d,g):e=ex(d);n=lp(noise(d)[:len(e)],900)+.5*bp(noise(d)[:len(e)],600,2600)*(.5+.5*np.sin(2*np.pi*np.cumsum(5+14*e/d)/SR));put('fx',t0,n*np.minimum(1,np.minimum(e/.08,(d-e)/.05))*(.5+.5*e/d),g)
def flop(t0,g=.5):put('fx',t0,thud(95,.07,.3)+.6*bp(noise(.3),200,1400)*env(int(.3*SR),.002,.035),g)
steps('walk',.70,.62,6);creak(T('walk',2.2),.4,.08);creak(T('walk',3.5),.45,.08)
steps('rev',.62,.62,3)
steps('door',.80,.62,3);bonk(T('door',1.75),1.);crackle(T('door',1.76),.5,26,.30)
squeak(T('flip',.02),.50,.12);creak(T('flip',.15),.55,.30,130);swoosh(T('flip',.55),.80,.34,-.2,250,2200);creak(T('flip',.62),.7,.22,95)
squeak(T('flip',1.02),.72,.16,700,1500);tick(T('flip',1.40),.25,800);flop(T('flip',1.88),.95);bonk(T('flip',1.88),.30,False);swoosh(T('flip',1.9),.95,.22,.1,900,5200);squeak(T('flip',2.15),.55,.07,1500,1050)
swoosh(T('flip',2.22),.48,.24,-.2,250,1800);clack(T('flip',2.68),.9);ding(T('flip',2.72),.20,4200)
for k_,o in enumerate((2.86,3.02)):creak(T('flip',o),.13,.13*.6**k_,150)
creak(T('two',.05),.3,.06);creak(T('food',.15),.4,.05,300)
for i in range(26):
    t=-.55+i*.085+.40
    if t>0:bean(T('beans',t),.16)
creak(T('beans',1.15),.55,.12);swoosh(T('beans',1.2),.5,.10);sniffs('beans',1.6,2.0,4.6,.34);creak(T('beans',3.85),.45,.10);rugroll(T('beans',4.10),1.1,.34);flop(T('beans',5.2),.38)
swoosh(T('chart1',.1),.45,.09);squish_=lambda t0,g:bubble(t0,g,rng.uniform(200,380));squish_(T('chart1',.5),.10);squish_(T('chart2',.3),.12);swoosh(T('chart2',.0),.4,.08)
creak(T('chart3',1.45),.85,.20,170);crackle(T('chart3',1.5),.8,30,.18);squish_(T('chart3',.35),.10)
for o in(.15,.55,.9,1.6,2.2):squish_(T('diag',o),.10)
for k in range(8):swoosh(T('hold',.15+k*.5),.32,.07+.015*(k>2),.2*(-1)**k,500,2600);squish_(T('hold',.3+k*.5),.07)
creak(T('hold',.0),.35,.12)
plop(T('drop',.85),.42,520);crackle(T('drop',.88),.35,30,.42);creak(T('drop',1.0),.25,.14,320)
e_=ex(.55);put('fx',T('drop',1.42),np.sin(2*np.pi*np.cumsum(150+70*e_+18*np.sin(2*np.pi*31*e_))/SR)*np.minimum(1,e_/.1)*np.minimum(1,(.55-e_)/.03),.10)      # it trembles
plop(T('drop',1.97),.85,210);bounce(T('drop',2.52),(0,.26,.44,.56,.64),.42)
plop(T('work',.56),.80,235);bounce(T('work',1.13),(0,.42,.64,.76,.84),.45,440)
marble(T('shoes',.0),.45,.18,3.);tick(T('shoes',2.18),.14,900);tick(T('shoes',2.53),.14,900);creak(T('shoes',1.85),.7,.05)
swoosh(T('eat',.0),.7,.09);creak(T('eat',.1),.6,.13);sniffs('eat',.0,.42,4.6,.34);creak(T('eat',1.6),.3,.14);snapjaw(T('eat',2.18),.75);gulp(T('eat',2.30),.45)
chews('salty',-.3,.75,.24,2.1,300,2000);gulp(T('salty',.85),.55);creak(T('salty',2.55),.4,.08)
step(T('roll',.62),.22);tick(T('roll',.60),.30,1250);marble(T('roll',.62),1.25,.34,1.5);swoosh(T('roll',.15),.4,.10)
marble(T('pov1',.0),.25,.10,5.)
creak(T('close',.4),.6,.10);swoosh(T('guy',.22),.35,.12);creak(T('guy',2.2),.35,.05,300)
swoosh(T('pov2',1.75),.35,.10)
for k in range(5):swoosh(T('pov2',2.15+k*.29),.22,.06,.3*(-1)**k)
for k in range(4):squish_(T('pov2',3.05+k*.35),.08)
# the walk becomes a run: a step wherever the distance passes another stride
spd=lambda t:.55*max(0,t-.35)+(0 if t<1.9 else 1.15*(t-1.9)**2);n_=0
for t in np.arange(0,2.68,1/240):
    if spd(t)>(n_+.5)*.50*(1+.08*n_):step(T('pov3',t),.17+.01*n_);swoosh(T('pov3',t)-.05,.18,.06);n_+=1
swoosh(T('look',.1),.6,.09);creak(T('look',.12),.35,.05,300)
for o in(.35,.7,1.1,1.6,2.3):squish_(T('look',o),.12)
for k in range(4):step(T('out',.0+k*.262),.26-.03*k);swoosh(T('out',-.04+k*.262),.18,.06)
bonk(T('out',.98),1.05);crackle(T('out',.99),.3,18,.25);creak(T('out',1.02),.5,.26,110);swoosh(T('out',1.08),.75,.30,-.1,250,2200);squeak(T('out',1.38),.45,.13,800,1500)
tick(T('out',.99),.10,1250);tick(T('out',1.23),.22,1250);flop(T('out',1.98),.35);swoosh(T('out',1.8),.42,.20,-.1,250,1800);clack(T('out',2.22),.8);ding(T('out',2.25),.16,4200)
for k_,o in enumerate((2.38,2.60,2.82)):creak(T('out',o),.13,.10*.6**k_,150)
marble(T('out',2.48),.6,.22,1.2);plop(T('out',3.06),.16,430)
# ---------------------------------------------------------------- air: the street, the clinic with its fridge-like hum
nn=N+SR*4;am=lp(rng.standard_normal(nn),300)*.016+bp(rng.standard_normal(nn),300,1500)*.004*(1+.5*np.sin(2*np.pi*.11*np.arange(nn)/SR));ti=np.arange(nn)/SR;hum=(np.sin(2*np.pi*120*ti)*.5+np.sin(2*np.pi*240*ti)*.35+np.sin(2*np.pi*480*ti)*.10)*.004+bp(rng.standard_normal(nn),400,2200)*.0012
out=np.zeros(nn);out[:int(end('door')*SR)]=1;ins=np.zeros(nn);ins[int(T('flip')*SR):int(end('out')*SR)]=1
sf_=lambda x:np.convolve(x[::480],np.ones(5)/5,'same').repeat(480)[:nn];x_=am*out+hum*ins*1.6;B['amb'][:,0]=x_;B['amb'][:,1]=np.roll(am,1733)*out+np.roll(hum,997)*ins*1.6
for t in list(np.arange(.8,end('door')-1,1.0)):
    if rng.random()<.5:
        for k in range(rng.integers(2,5)):n=int(.06*SR);e=np.arange(n)/SR;f=rng.uniform(3400,4600);put('amb',t+rng.uniform(0,.3)+k*.11,np.sin(2*np.pi*(f*e+f*2*e*e))*np.hanning(n),.014,.6 if k%2 else -.5)
# ---------------------------------------------------------------- music: his own walking bass, the tune of his first film
walk(T('walk',.05),T('rev',.0),.46,.34);hit(T('rev',.02),(45,57,60,64,69),.40);walk(T('rev',.7),T('door',1.60),.40,.34,1,4);hit(T('flip',4.55),(45,51),.22)
hit(T('desk',.05),(45,),.26);hit(T('desk',3.35),(44,51),.22);hit(T('two',2.2),(45,52,57),.28);hit(T('noticed',2.0),(44,50),.26)
walk(T('beans',.05),T('beans',1.3),.42,.24,0,0,0);hit(T('beans',5.45),(45,57,60),.32)
hit(T('chart1',.05),(45,52),.24);hit(T('e1',1.85),(45,51),.24);hit(T('e2',2.3),(45,52,57),.26);walk(T('chart3',1.45),T('chart3',2.6),.23,.24,0,8,0);hit(T('chart3',4.65),(45,57,60,64),.32)
hit(T('diag',.1),(44,51),.22);walk(T('hold',.0),T('hold',3.8),.30,.24,1,4)
hit(T('salty',4.3),(44,50),.22);walk(T('roll',.75),T('roll',2.2),.24,.24,1,8)
def glow(t0,t1,g=.085,box=True):
    """the dream music: a warm swelling chord and a music box, as when he thought about one"""
    n=int((t1-t0)*SR);e=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*440*2**((m-69)/12)*(1+.0015*np.sin(2*np.pi*4.6*e+m))*e)*w for m,w in((45,.5),(52,.5),(57,.5),(61,.42),(64,.42),(69,.3),(73,.2),(76,.16)));put('mus',t0,pad*np.minimum(1,np.minimum(e/.6,(e[-1]-e)/.35)),g)
    if box:
        for k,m in enumerate((81,85,88,93,92,88,85,88,81,85,88,93,97,93,88,85,81,88)):
            if .1+k*.26<t1-t0-.5:put('mus',t0+.1+k*.26,ring([440*2**((m-69)/12),880*2**((m-69)/12)*1.003],[.55,.18],[.5,.12],1.2),g,.4*math.sin(k))
glow(T('pov1',1.05),T('close',3.05),.10)
hit(T('close',4.75),(45,51),.20);hit(T('guy',3.75),(44,50),.20);hit(T('guy',5.8),(45,52),.22)
walk(T('pov2',.0),T('pov2',5.7),.52,.18,0,0,0);hit(T('look',2.6),(44,50),.20);walk(T('pov3',.0),T('pov3',1.85),.30,.28,1,0);walk(T('pov3',1.9),T('out',.95),.19,.36,1,8)
e0=end('out');hit(T('out',3.10),(45,51,57),.26);hit(e0+.10,(45,57,60,64,69),.40);walk(e0+.55,e0+2.2,.40,.30,1,12);hit(e0+2.25,(45,57,64),.3)
mu=B['mus'];B['mus']=np.stack([lp(mu[:,c]-lp(mu[:,c],85),6200,1) for c in(0,1)],1)*.62;B['fx']*=1.25;B['vox']*=1.15
# ---- mix: bed ducks well under every line
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/13)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*8),k/k.sum(),'same'))[:,None];ev=np.clip(ev*1.25,0,1)
bed=(B['fx']*.62*(1-.86*ev)+B['mus']*.95*(1-.87*ev)+B['amb']*1.2*(1-.5*ev))[:N];vx=B['vox'][:N]
fade=np.minimum(1,(N-np.arange(N))/(.12*SR))[:,None];m=(vx+bed)*fade
# gentle bus compression, then a true limiter with look-ahead
e=np.sqrt(np.maximum(lp((m**2).mean(1),6,1),1e-9));g=np.minimum(1,(e/.12)**(1/2.0-1));m=m*g[:,None]
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
def limit(x,c):p=maximum_filter1d(np.abs(x).max(1),5);q=np.minimum(1,c/np.maximum(p,1e-9));q=uniform_filter1d(minimum_filter1d(q,481),241);return x*q[:,None]
import subprocess,re
def lufs(p):s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;s=s[s.rindex('Summary'):];return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(6):
    y=limit(m*G,.74);sf.write(W+'mix.wav',y,SR,subtype='PCM_24');L=lufs(W+'mix.wav')
    if abs(L[0]+14)<.15:break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
# how far each line sits above everything else, in the band a phone speaker plays
for k,(sh,o) in OFF.items():
    i=int(T(sh,o)*SR);j=i+int(LN[k]['dur']*SR);r=lambda x:np.sqrt((bp(x[i:j].mean(1),400,5000)**2).mean());print(k,'voice over bed %.1f dB'%(20*np.log10(r(vx)/r(bed))),'OVER SHOT' if o+LN[k]['dur']>ED[sh][1] else '')
