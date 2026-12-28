"""sfx3.py scene : effects and room tone, no speech or music"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=sys.argv[1];SR=48000;rng=np.random.default_rng(11);ED={n:(a,k) for n,a,k in json.load(open('~/w/edit.json'))};SH=json.load(open('~/w/scenes.json'))[S];base=ED[SH[0]][0];N=int(sum(ED[n][1] for n in SH)/24*SR);T=lambda n,t=0:(ED[n][0]-base)/24+t;D=lambda n:ED[n][1]/24
B=np.zeros((N+4*SR,2))
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x);noise=lambda s:rng.standard_normal(int(s*SR));tt=lambda s:np.arange(int(s*SR))/SR
def put(t,x,g=1,pan=0):i=max(0,int(t*SR));x=x[:len(B)-i];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
def ring(fs,ds,gs,s=1.5):t=tt(s);return sum(g*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,d,g in zip(fs,ds,gs))
def thud(f=80,d=.09,s=.4):t=tt(s);return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t/.02))))*np.exp(-t/d)
def click(lo,hi,d,s=.15):n=noise(s);return bp(n,lo,hi)*np.exp(-tt(s)[:len(n)]/d)
def swish(d,lo,hi,p=1):x=noise(d);return bp(x,lo,hi)*np.hanning(len(x))**p
def fire(t0,d,g=.05,pan=0):
    n=int(d*SR);x=lp(noise(d)[:n],420)*(.7+.3*np.interp(np.arange(n),np.linspace(0,n,int(d*9)+2),rng.random(int(d*9)+2)));f=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(.06*SR));put(t0,x*f,g*2.6,pan)
    for _ in range(rng.poisson(d*13)):put(t0+rng.uniform(0,d-.02),click(1200,7000,.003,.03),g*rng.uniform(.5,3.2),pan+rng.uniform(-.2,.2))
def step(t,g=.12,pan=0):put(t,thud(115,.03,.15)+click(900,4200,.008)*.9,g,pan);put(t+.07,click(600,2600,.012),g*.35,pan)
def creak(t,d,f0,f1,g,pan=0):
    n=int(d*SR);u=np.linspace(0,1,n);f=f0+(f1-f0)*u+12*np.sin(u*31);ph=np.cumsum(f)/SR;pul=(np.maximum(0,np.sin(2*np.pi*ph))**12);put(t,(bp(pul*rng.standard_normal(n)*.5+pul,380,2600))*np.sin(np.pi*u)**.5,g,pan)
# room
n=len(B);am=lp(rng.standard_normal(n),240)*.020+bp(rng.standard_normal(n),200,900)*.0022+.0016*np.sin(2*np.pi*100*np.arange(n)/SR);B[:,0]+=am;B[:,1]+=np.roll(am,1511)
if S=='s3':
    fr=[('kart',.055,.0),('nosm',.075,-.2),('tk1',.10,.1),('tk2',.10,.1),('tk40',.09,.1),('tail',.05,-.1),('stair',.045,0),('fern',.06,0),('ladies',.055,0),('aware',.10,0),('turn',.07,.3),('l2',.04,.4),('l3',.11,0),('l4',.04,.4)]
    for a,g,p in fr:fire(T(a),D(a),g,p)
    fire(T('crane'),D('crane')*.6,.03)
    # go-kart comes in and stops
    d=6.2;t=tt(d);rev=np.interp(t,[0,1.2,3.2,4.4,4.75,d],[88,96,74,44,34,31]);lev=np.interp(t,[0,.8,2.2,4.0,4.8,5.9,6.05,d],[.25,.6,1,.8,.42,.36,0,0]);ph=np.cumsum(rev)/SR;x=sum(np.sin(2*np.pi*ph*h+h)*w for h,w in((1,.8),(2,1),(3,.55),(4,.45),(6,.25),(8,.15)));x=np.tanh(x*1.1)*(.8+.2*lp(rng.standard_normal(len(t)),40)*6);put(T('kart'),x*lev,.17);put(T('kart',4.05),bp(noise(.5),1400,3600)*np.hanning(int(.5*SR))*.7,.10);put(T('kart',6.05),ring([240,510],[.05,.03],[.6,.4],.3),.12)
    creak(T('kart',4.95),1.5,34,58,.12,.0);put(T('kart',6.32),thud(52,.16,.8)+click(150,1200,.05,.8)*.7,.55)
    ck=lambda t,g=.2:(put(t,click(1500,6000,.004,.05),g,-.1),put(t+.05,ring([1900,3300],[.02,.012],[.4,.3],.12),g*.5,-.1))
    ck(T('door',.5));creak(T('door',.65),1.05,40,66,.13);creak(T('door',2.5),.95,64,42,.12);put(T('door',3.48),thud(95,.05,.3)+click(300,2200,.02,.3),.33);ck(T('door',3.52),.16)
    creak(T('hand',.45),1.2,44,70,.17)
    def tick(t,g=.2):put(t,click(900,5000,.005,.1)+.5*ring([880,1510],[.02,.012],[.5,.4],.1),g,-.15)
    def burnup(t,g,d=.7,pan=0):x=noise(d);put(t,bp(x,300,2600)*np.exp(-tt(d)[:len(x)]/.22)*np.minimum(1,tt(d)[:len(x)]/.05),g,pan)
    for a,t0 in(('tk1',.45),('tk2',.10)):
        for i in range(4):tick(T(a,t0+.42+i*.055),.15)
        put(T(a,t0+.68),swish(.13,1800,7500),.20);burnup(T(a,t0+1.32),.20)
    t=.12
    while t<2.3:tick(T('tk40',t),.13+.04*rng.random());t+=.060
    put(T('tk40',2.42),swish(.2,1500,7500),.26);put(T('tk40',2.7),swish(.4,900,5000),.07);burnup(T('tk40',3.32),.75,1.1);put(T('tk40',3.32),thud(60,.14,.6),.35)
    put(T('serv',.25),ring([1318,2637,3951],[.55,.3,.15],[.5,.22,.1],1.8),.16,.2)
    L=.72
    def walk(a,t0,t1,w,g,pan=0):    # w phase per second in radians, a step every pi
        k=0
        while t0+(k+.5)*np.pi/w<t1:step(T(a,t0+(k+.5)*np.pi/w),g*rng.uniform(.85,1.1),pan);k+=1
    walk('tail',0,2.1,2.0/2.1/L*np.pi,.17);walk('stair',0,D('stair'),2*np.pi*.95,.15);walk('fern',0,D('fern'),2*np.pi*1.05,.16);walk('ladies',0,2.15,2.0/2.1/L*np.pi,.16);walk('turn',0,1.05,1.3/L*np.pi,.16,.3)
    creak(T('ladies',.05),.7,52,40,.05,.2);put(T('turn',1.5),swish(1.2,250,1500),.10);put(T('turn',1.7),ring([196,523,811,1307],[.5,.4,.3,.2],[.3,.25,.2,.15],1.2),.035);put(T('l4',.2),swish(.35,900,5200),.10);put(T('l4',.62),click(1200,5000,.01),.10)
    put(T('crane',.5),swish(5.8,120,520,.7),.05)
if S=='s4':
    for a,g,p in(('ask',.06,-.4),('line',.06,-.4),('ck3',.022,.4),('ck4',.018,.4),('what',.10,0),('drip',.012,.4),('none',.014,.4),('wipe',.11,0)):fire(T(a),D(a),g,p)
    put(T('shoe',.5),bp(noise(.85),260,2300)*np.sin(np.linspace(0,np.pi,int(.85*SR)))**.6,.20);put(T('shoe',1.36),thud(150,.03,.15),.25)
    d=2.2;x=noise(d);t=tt(d);put(T('lad',.2),(bp(x,700,3800)*(.5+.5*np.abs(np.sin(2*np.pi*4*t)))+.5*ring([420,933,1470,2210],[3,3,3,3],[.3,.25,.2,.12],d)*(.3+lp(rng.standard_normal(len(t)),12)*14))*np.minimum(1,np.minimum(t,d-t)/.1),.085)
    for i in range(8):put(T('lad',.3+i*.265),ring([510,1240,1933,2874],[.10,.08,.05,.04],[.5,.4,.3,.2],.5)+click(900,5000,.01,.5),.085*rng.uniform(.8,1.2),rng.uniform(-.4,.2))
    put(T('lad',2.42),ring([390,880,1370,2350],[.35,.25,.2,.12],[.5,.4,.3,.2],1.2)+np.pad(thud(120,.05,.3),(0,int(.9*SR)))[:int(1.2*SR)],.17)
    for k,(t0,g) in enumerate(((1.25,.30),(2.75,.12))):
        t=tt(.35);f=620+900*np.minimum(t/.05,1)**2;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.045)*np.minimum(1,t/.002);put(T('drip',t0),x+np.pad(click(900,4000,.006,.05),(0,len(x)-int(.05*SR)))*.6,g);put(T('drip',t0+.012),thud(210,.03,.2),g*.5)
    put(T('ask',.3),swish(.8,250,1500),.05,-.3);put(T('wipe',.9),swish(2.8,140,1500,.6),.26)
if S=='s7b':
    n=noise(.26);put(T('shut',.53),bp(n,300,3500)*np.linspace(.3,1,len(n)),.20)
    for i in range(7):put(T('shut',.55+i*.032),ring([700,1450,2600],[.02,.015,.01],[.5,.4,.3],.15),.10)
    put(T('shut',.77),thud(62,.14,.9)+.8*np.pad(click(200,3200,.05,.4),(0,int(.5*SR)))[:int(.9*SR)],.62);put(T('shut',.78),ring([310,742,1190,1930],[.5,.4,.25,.15],[.4,.35,.25,.15],1.6),.18)
    t=tt(.7);put(T('enough',.2),bp(noise(.7),200,1400)*np.hanning(len(t)),.20);put(T('enough',.2),np.sin(2*np.pi*(60*t+80*t*t))*np.hanning(len(t)),.13)
    for i in range(5):put(T('enough',1.7+i*.09),ring([1200+i*310,2900+i*140],[.12,.08],[.5,.3],.4),.022,.5-.2*i)
    for q in(0,1.3,1.72,2.1,2.4,2.65):put(T('cup',q),lp(thud(44,.10,.6),160),.30);put(T('cup',q+.01),swish(.12,1800,6000),.018)
    a,b=T('cup',1.2),T('hush',D('hush')-.35);t=a      # tiny boots under the floor, coming closer
    while t<b:u=(t-a)/(b-a);put(t,lp(thud(rng.uniform(95,170),.022,.10),520),.035+.17*u**1.6,rng.uniform(-.6,.6));t+=rng.uniform(.03,.085)*(1.7-u)
# hall reverb, black at the end is silent apart from the tail
L_=int(1.9*SR);ir=np.stack([bp(rng.standard_normal(L_)*np.exp(-np.arange(L_)/SR/.42),180,4200) for _ in range(2)],1);ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(B[:,c],ir[:,c])[:len(B)] for c in range(2)],1);x=(B+.24*wet)[:N];x*=np.minimum(1,np.minimum(np.arange(N),np.arange(N)[::-1])/(.012*SR))[:,None]
if S in('s3','s7b'):k=int(8/24*SR);x[-k:]*=np.exp(-np.arange(k)/SR/.05)[:,None]
pk=abs(x).max();x=np.tanh(x/pk*1.5)/np.tanh(1.5)*.46;sf.write(f'~/w/out/{S}_sfx.wav',x,SR,subtype='PCM_16');print(S,N/SR,'peak dB',round(20*np.log10(abs(x).max()),1),'pre',round(pk,2))
for q in SH:i,j=int(T(q)*SR),int((T(q)+D(q))*SR);print(q,round(20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-9),1),end=' | ')
print()
