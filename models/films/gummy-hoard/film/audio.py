import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3);W='~/w/';ED={n:(a/24,k/24) for n,a,k in json.load(open(W+'edit.json'))};LN=json.load(open(W+'tts/lines.json'))
TOT=max(a+k for a,k in ED.values())+.8;N=int(TOT*SR);B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(B[b])-i)];B[b][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[b][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def wav(p):a,sr=sf.read(p);n=int(len(a)*SR/sr);return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
noise=lambda s:rng.standard_normal(int(s*SR));ex=lambda s:np.arange(int(s*SR))/SR
def T(n,o=0):return ED[n][0]+o
def end(n):return sum(ED[n])
def room(x,w,d):
    r=noise(d*3)*np.exp(-ex(d*3)[:int(d*3*SR)]/d);r=bp(r,250,3800);r/=np.sqrt((r**2).sum());return np.r_[x,np.zeros(len(r))]+w*fftconvolve(np.r_[x,np.zeros(len(r))],r)[:len(x)+len(r)]
OFF=dict(d1=('wide',1.5),d2=('fridge',1.55),m1=('m1',.4),d3=('d3',.35),t1=('t1',.35),d4=('lint',1.05),k1=('k1',.35),d5=('d5',.4),k2=('k2',.55),d6=('d6',.35),d7=('exit',.75),d8=('dark',2.75),d9=('hoard',1.0),d10=('aye',1.72),d11=('stick',.95),d12=('coat',1.35),d13=('ohno',.75),k3=('door',2.0),t2=('soup',.45),d14=('pud',1.55))
def bubble(t0,g=.2,f=None,pan=0,d=.09):f=f or rng.uniform(220,620);t=ex(d);put('fx',t0,np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.hanning(len(t))**.6*np.exp(-t/.045),g,pan)
for k,(sh,o) in OFF.items():
    x=wav(W+f'tts/{k}.wav');d=k[0]=='d'
    if d:x=x+.30*lp(x,260)
    if k=='d2':x=room(x,.45,.09)            # head in an empty fridge
    elif k=='d14':
        t=np.arange(len(x))/SR;m=.62+.38*np.sin(2*np.pi*(11*t+.8*np.sin(2*np.pi*1.7*t)));y=lp(x,1500)*m*1.25+.45*x;x=room(y,.18,.12)
        for _ in range(16):bubble(T(sh,o)+rng.uniform(-.15,len(t)/SR+.2),rng.uniform(.05,.12),None,rng.uniform(-.3,.3))
    else:x=room(x,.22 if sh in('dark','hoard','aye','stick','coat','ohno','door','soup') else .16,.14)
    put('vox',T(sh,o),x,.95 if d else .85,{'m':-.1,'t':-.25,'k':.12}.get(k[0],0) if sh not in('door','soup') else 0)
def tick(t0,g=.2,f=2600,pan=0):e=ex(.05);put('fx',t0,(np.sin(2*np.pi*f*e)*.6+np.sin(2*np.pi*f*1.52*e)*.4)*np.exp(-e/.007)+bp(noise(.05),2000,8000)*np.exp(-e/.002)*.3,g,pan)
def foot(t0,g=.2,pan=0):e=ex(.08);put('fx',t0,bp(noise(.08),700,3800)*np.exp(-e/.006)+.5*np.sin(2*np.pi*rng.uniform(300,420)*e)*np.exp(-e/.014),g,pan)
def thud(t0,g,f=70,d=.12):e=ex(.6);put('fx',t0,np.sin(2*np.pi*(f*e+f*.05*(1-np.exp(-e/.02))))*np.exp(-e/d)+.25*lp(noise(.6),500)*np.exp(-e/.05),g)
def swish(t0,d,lo,hi,g,pan=0):n=noise(d);put('fx',t0,bp(n,lo,hi)*np.hanning(len(n)),g,pan)
def snap(t0,g=.4,pan=0):e=ex(.10);put('fx',t0,bp(noise(.10),1400,7000)*np.exp(-e/.004)+.6*np.sin(2*np.pi*760*e)*np.exp(-e/.012),g,pan)
def squish(t0,g=.2,pan=0):e=ex(.10);f=rng.uniform(180,420);put('fx',t0,bp(noise(.10),350,2600)*np.exp(-e/.022)*np.minimum(1,e/.004)*.7+np.sin(2*np.pi*(f*e+f*2*e*e))*np.exp(-e/.03)*.5,g,pan)
def creak(t0,d,g):
    e=ex(d);f=230+70*np.sin(np.pi*e/d)+16*np.sin(2*np.pi*5*e);p=2*np.pi*np.cumsum(f)/SR;x=np.sign(np.sin(p))*(.5+.5*np.sin(p*.083))**4;put('fx',t0,room(bp(x,350,2600)*np.minimum(1,np.minimum(e/.08,(d-e)/.1)),.4,.2),g)
def chew(t0,d,g=.16):
    for k in range(int(d/.24)):squish(t0+k*.24+rng.uniform(0,.03),g)
# kitchen
tick(T('wide',.5),.09,1900,-.4);tick(T('wide',.62),.05,2200,-.4)
thud(T('fridge',.22),.25,95,.05);swish(T('fridge',.22),.7,200,1600,.16);tick(T('fridge',.95),.12,1400,.2)
snap(T('d3',1.0),.16,-.3);squish(T('lint',2.05),.28);swish(T('lint',1.75),.3,400,2200,.05);chew(T('lint',2.62),1.0)
for k in range(3):tick(T('k1',.15)+k*.9,.07,3000,-.2)
snap(T('d5',1.7),.12,.2);snap(T('d5',1.74),.12,-.2)
t=T('exit',.5)
while t<end('exit')-.05:u=(t-T('exit',.5))/4.4;foot(t,.24*(1-.35*u),.6-1.3*u);t+=rng.uniform(.045,.075)
# back room
tick(T('dark',.1),.25,1500);creak(T('dark',.18),.6,.16);creak(T('dark',1.75),.45,.13);thud(T('dark',2.2),.8,78);tick(T('dark',2.28),.3,1700)
for k in range(17):foot(T('dark',.5)+k*.074,.18)
tick(T('hoard',.40),.55,1500);tick(T('hoard',.43),.4,900);swish(T('hoard',.75),.4,300,1800,.10)
for g in(1.15,1.25,3.05,3.25,3.45):snap(T('hoard',g),.22,rng.uniform(-.5,.5))
for k in range(7):squish(T('aye',.0)+k*.045,.14)
squish(T('aye',.92),.3);chew(T('aye',1.0),.72,.2);chew(T('aye',2.95),.75,.2)
for k in range(9):swish(T('stick',1.1)+k*.17,.13,500,3200,.13,-.3)
for k in range(22):squish(T('stick',1.3)+rng.uniform(0,1.85),.13,rng.uniform(-.6,.4))
n=170;q=T('coat')+3.35*rng.uniform(0,1,n)**.7
for t in q:squish(t,rng.uniform(.05,.12),rng.uniform(-.7,.7))
for k in range(60):squish(T('ohno')+rng.uniform(0,1.6),rng.uniform(.04,.09),rng.uniform(-.7,.7))
e=ex(3.9);x=bp(noise(3.9),900,6500)*np.minimum(1,e/.5)*np.minimum(1,(3.9-e)/1.2)*(.75+.25*np.sin(2*np.pi*7*e+np.sin(e*9)));put('fx',T('melt',.4),x,.10)
e=ex(3.0);f=190*np.exp(-e*.75)+38;put('fx',T('melt',.6),np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*6*e)))/SR)*np.hanning(len(e))**.5,.22)
for k in range(75):bubble(T('melt',.5)+rng.beta(2,1.6)*3.7,rng.uniform(.05,.15),None,rng.uniform(-.5,.5))
bubble(T('melt',4.15),.28,180,0,.2)
tick(T('door',.62),.22,1500);creak(T('door',.7),.85,.18)
for k in range(12):foot(T('door',1.0)+k*.07+rng.uniform(0,.03),.09)
for k in range(9):bubble(T('door')+rng.uniform(0,5.4),.05)
for o in(1.42,3.55,3.9):bubble(T('pud',o),.13)
bubble(T('pud',4.72),.42,150,0,.24)
# rooms
nn=N+SR*4;h=np.arange(nn)/SR;k_=((h<T('dark')).astype(float));k_=lp(k_,4,1);hum=lp(rng.standard_normal(nn),380)*.010+.0045*np.sin(2*np.pi*100*h)+.002*np.sin(2*np.pi*200*h);bz=lp(rng.standard_normal(nn),260)*.010+.0016*np.sign(np.sin(2*np.pi*120*h))*(h>T('hoard',.42));am=hum*k_+bz*(1-k_)
am[int(TOT*SR):]=0;B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
t=.0
while t<T('dark'):tick(t+.02,.022,3400 if int(t)%2 else 2900,-.5);t+=1.
# music
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2000+b*3000);o=np.zeros(L);o[:p]=x-x.mean();k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))
def tuba(m,d):
    f=440*2**((m-69)/12);e=ex(d);s=sum(np.sin(2*np.pi*f*k*e)*a for k,a in((1,1),(2,.55),(3,.32),(4,.16),(5,.08)));return s*np.minimum(1,e/.025)*np.exp(-e/(d*.55))*np.minimum(1,(d-e)/.04)*.4
def pad(t0,d,ms,g):
    e=ex(d);x=sum(np.sin(2*np.pi*440*2**((m-69+dt)/12)*e*k+k)*a for m in ms for dt in(-.08,.07) for k,a in((1,1),(2,.4),(3,.18)));put('mus',t0,lp(x,1500)*np.minimum(1,np.minimum(e/min(.9,d/3),(d-e)/min(.9,d/3))),g/len(ms))
# mournful accordion-ish pad and sparse plucks in the kitchen
ch=[(45,57,60,64),(41,53,57,60),(43,55,58,62),(40,52,56,59)];t=.2;i=0
while t<T('exit')-1:
    pad(t,4.2,ch[i%4],.055);put('mus',t+.1,pluck(ch[i%4][0],2,.2),.16)
    for j,o in enumerate((1.0,2.0,3.0)):put('mus',t+o,pluck(ch[i%4][1+j]+12,1.4,.4),.055,.25)
    t+=4.;i+=1
# tuba walk for the sideways exit
for k,m in enumerate((33,40,36,40,32,39,35,40,33,45,33)):
    put('mus',T('exit',.4)+k*.40,tuba(m,.36),.34)
    if k<10:
        for q in(57,60,64):put('mus',T('exit',.6)+k*.40,pluck(q,.3,.6),.09,.25)
pad(T('dark',2.3),1.7,(33,34,45),.10)
# glory for the hoard
for m in(48,60,64,67,72,76):
    e=ex(3.9);f=440*2**((m-69)/12);v=1+.004*np.sin(2*np.pi*5.2*e)*np.minimum(1,e);x=sum(np.sin(2*np.pi*np.cumsum(f*v*dt)/SR*k)*a for dt in(.997,1,1.003) for k,a in((1,1),(2,.5),(3,.3),(4,.12)));put('mus',T('hoard',.44),lp(x,2600)*np.minimum(1,e/.12)*np.minimum(1,(3.9-e)/1.2),.026,rng.uniform(-.5,.5))
for k,m in enumerate((72,76,79,84,88,91,96)):e=ex(1.2);f=440*2**((m-69)/12);put('mus',T('hoard',.44)+k*.07,(np.sin(2*np.pi*f*e)+.3*np.sin(2*np.pi*f*2.76*e)*np.exp(-e/.1))*np.exp(-e/.4),.05,k*.1-.3)
for k,m in enumerate((36,43,36,43,36,43,36)):
    put('mus',T('aye',.1)+k*.5,tuba(m,.3),.26)
    for q in(60,64,67):put('mus',T('aye',.35)+k*.5,pluck(q,.3,.7),.08,.25)
t=T('stick',.9);k=0;b=.34
while t<T('ohno',.4):put('mus',t,pluck(45+(k//4)%9+(k%2)*7,.35,.5),.17+.004*k);put('mus',t+b/2,pluck(57+(k//4)%9,.25,.7),.08,.3);t+=b;b=max(.13,b*.965);k+=1
pad(T('ohno',.5),1.5,(44,47,50,53),.12)
pad(T('melt',.3),4.0,(33,40,45,48),.10)
for k,m in enumerate((69,68,67,66,65,64,62,60,57)):put('mus',T('melt',.6)+k*.38,pluck(m,.8,.3),.12,-.2)
pad(T('door',1.4),4.0,(45,52,57,60),.045)
for k,(o,m) in enumerate(((3.55,33),(3.9,40),(4.25,33))):put('mus',T('pud',o),tuba(m,.34 if k<2 else .7),.34)
# mix: music ducks under the voices
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/14)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*5),k/k.sum(),'same'))[:,None]
for q in B:print(q,'peak',round(float(np.abs(B[q]).max()),2),'rms',round(float(np.sqrt((B[q]**2).mean())),4))
m=(B['vox']*1.0+B['fx']*.8*(1-.35*ev)+B['mus']*1.0*(1-.55*ev)+B['amb'])[:N];m*=np.minimum(1,(N-np.arange(N))/(.5*SR))[:,None];m=np.tanh(m*1.15);m*=.93/np.abs(m).max();sf.write(W+'mix.wav',m,SR,subtype='PCM_16');print('len',TOT)
for k,(sh,o) in OFF.items():
    if o+LN[k]['dur']>ED[sh][1]:print('OVER',k,round(o+LN[k]['dur']-ED[sh][1],2))
