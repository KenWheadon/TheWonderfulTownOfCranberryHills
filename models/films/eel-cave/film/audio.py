import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3);W='~/w/';ED={n:(a/24,k/24) for n,a,k in json.load(open(W+'edit.json'))};LN=json.load(open(W+'tts/lines.json'))
TOT=max(a+k for a,k in ED.values());N=int(TOT*SR);B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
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
def bubble(t0,g=.2,f=None,pan=0,d=.09):f=f or rng.uniform(220,620);t=ex(d);put('fx',t0,np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.hanning(len(t))**.6*np.exp(-t/.045),g,pan)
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
def pluck(m,d=1.2,b=.5):
    f=440*2**((m-69)/12);p=int(SR/f);L=int(d*SR);x=lp(rng.uniform(-1,1,p),2000+b*3000);o=np.zeros(L);o[:p]=x-x.mean();k=p
    while k<L:
        e=min(k+p,L);q=o[k-p:e-p];r=np.r_[o[k-p-1] if k>p else 0,q[:-1]];o[k:e]=.4985*(q+r);k=e
    return o*np.minimum(1,(L-np.arange(L))/(.05*SR))
def tuba(m,d):
    f=440*2**((m-69)/12);e=ex(d);s=sum(np.sin(2*np.pi*f*k*e)*a for k,a in((1,1),(2,.55),(3,.32),(4,.16),(5,.08)));return s*np.minimum(1,e/.025)*np.exp(-e/(d*.55))*np.minimum(1,(d-e)/.04)*.4
def pad(t0,d,ms,g):
    e=ex(d);x=sum(np.sin(2*np.pi*440*2**((m-69+dt)/12)*e*k+k)*a for m in ms for dt in(-.08,.07) for k,a in((1,1),(2,.4),(3,.18)));put('mus',t0,lp(x,1500)*np.minimum(1,np.minimum(e/min(.9,d/3),(d-e)/min(.9,d/3))),g/len(ms))

def comp(x,th=.10,ratio=3.5):
    e=np.sqrt(np.maximum(lp(x*x,18,1),1e-9));g=np.minimum(1,(e/th)**(1/ratio-1));return x*g
def voice(x):
    """phone-friendly: rumble out, presence up, evened out, every line at the same level"""
    x=sosfilt(butter(2,110,'high',fs=SR,output='sos'),x);x=x+.55*bp(x,1800,4800,1)-.25*bp(x,220,420,1);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.16;x=comp(x);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17
def ding(t0,g,f=2093,d_=.6):
    for r_,a,d in((1,1,d_),(2.76,.5,d_*.6),(5.4,.25,d_*.3)):e=ex(1.6);put('fx',t0,np.sin(2*np.pi*f*r_*e)*np.exp(-e/d)*a,g,.05)


ECH=('walk','drip','gum','crunch','note','arm','stal','suit','feet','bec','roomy','bat','swell')
OFF=dict(f1=('walk',1.55),e1=('drip',1.25),e2=('drip',3.35),e3=('gum',.5),f2=('gum',1.95),e4=('crunch',1.75),f3=('note',.5),e5=('arm',.95),e6=('stal',.35),f4=('suit',.45),f5=('bec',.55),e7=('roomy',.8),e8=('bat',1.6),e9=('big',1.75),f6=('spel',.75),f7=('fam',.65),k1=('k1',.85),k2=('k2',.75),e10=('sign',.7),f8=('sign',3.1))
PAN=dict(e6=-.25,f2=-.35,k1=-.1,k2=.1,e9=-.1,f8=-.1)
def big(x):      # the cave speaking: a lower copy under the clear voice, long hall
    n=int(len(x)*1.16);lo=np.interp(np.arange(n)/1.16,np.arange(len(x)),x);y=np.r_[x,np.zeros(n-len(x))]+.38*lp(lo,900);return y
for k,(sh,o) in OFF.items():
    x=voice(wav(W+f'tts/{k}.wav'));g=1.
    if k in('e9','e10'):x=big(x);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17;x=room(x,.24,.55)
    elif k=='f8':x=room(x,.30,.5);g=.95
    elif sh in ECH:x=room(x,.15,.38)
    elif sh in('spel','fam'):x=room(x,.10,.25)
    else:x=room(x,.05,.10)
    put('vox',T(sh,o),x,g,PAN.get(k,0))
def drip(t0,g=.12,pan=0,f=None):
    f=f or rng.uniform(900,1700);e=ex(.12);x=np.sin(2*np.pi*(f*e+f*2.6*e*e))*np.exp(-e/.022)*np.minimum(1,e/.002);put('fx',t0,room(x,.5,.6),g,pan)
def crackle(t0,d,g=.10,rate=26,pan=0,f=(700,5200)):
    for _ in range(int(d*rate)):
        o=t0+rng.uniform(0,d);e=ex(.03);put('fx',o,bp(noise(.03),*f)*np.exp(-e/rng.uniform(.0015,.006)),g*rng.uniform(.3,1.),pan+rng.uniform(-.2,.2))
def stone(t0,d,g=.2,pan=0):
    n=noise(d);e=ex(d);w=np.minimum(1,np.minimum(e/.08,(d-e)/.12));gr=np.interp(e,np.arange(0,d+.04,.03),rng.uniform(.1,1,len(np.arange(0,d+.04,.03))));put('fx',t0,room(bp(n,180,1900)*w*gr+.5*bp(noise(d)[:len(e)],1800,5200)*w*gr**3,.15,.25),g,pan);crackle(t0,d,g*.8,34,pan)
    for _ in range(int(d*7)):o=t0+rng.uniform(0,d);e=ex(.09);put('fx',o,room(bp(noise(.09),500,2600)*np.exp(-e/.012),.2,.2),g*rng.uniform(.5,1.2),pan)
def rumble(t0,d,g=.4,a=.5,b=.3):
    e=ex(d);x=lp(noise(d),130,3)*3.2+.5*bp(noise(d),130,420);put('fx',t0,x*np.minimum(1,np.minimum(e/a,(d-e)/b)),g)
def fire(t0,d,g=.05):
    e=ex(d);n=noise(d);x=bp(n,160,1100)*(.6+.4*lp(rng.standard_normal(len(n)),5)/.012*.3).clip(.2,1.5);put('fx',t0,x*np.minimum(1,np.minimum(e/.05,(d-e)/.05)),g);crackle(t0,d,g*1.5,14)
def slide(t0,d,f0,f1,g):
    e=ex(d);f=f0*(f1/f0)**(e/d);p=2*np.pi*np.cumsum(f)/SR;put('fx',t0,room((np.sin(p)+.18*np.sin(2*p))*np.minimum(1,np.minimum(e/.04,(d-e)/.04)),.2,.2),g)
def boing(t0,g=.1):e=ex(.4);put('fx',t0,np.sin(2*np.pi*(180*e+60*np.sin(2*np.pi*11*e)/(2*np.pi*11)*3))*np.exp(-e/.10),g)
def wing(t0,d,g=.16,p0=0,p1=0):
    k=0.
    while k<d:e=ex(.07);put('fx',t0+k,bp(noise(.07),300,2200)*np.hanning(len(e)),g*(1-.5*k/d),p0+(p1-p0)*k/d);k+=.068
def squeak(t0,g=.05,pan=0):e=ex(.07);f=rng.uniform(4200,6200);put('fx',t0,room(np.sin(2*np.pi*(f*e-9000*e*e))*np.hanning(len(e)),.4,.3),g,pan)
# fire is with Mr. Finley wherever he is
for sh,g in(('walk',.045),('drip',.03),('gum',.045),('crunch',.022),('note',.085),('arm',.03),('stal',.075),('suit',.085),('feet',.03),('bec',.05),('roomy',.03),('bat',.03),('swell',.04),('big',.015),('spel',.07),('fam',.085),('zoom',.0),('sign',.02)):
    if g:fire(T(sh),ED[sh][1],g)
fire(T('zoom'),1.4,.06)
for k in range(9):foot(T('walk',.12+k*.505),.16+.012*k,-.1);foot(T('walk',.12+k*.505+.2),.10+.01*k,.15)
for sh in ECH:
    k=rng.uniform(.2,.9)
    while k<ED[sh][1]-.2:drip(T(sh,k),rng.uniform(.02,.055),rng.uniform(-.7,.7));k+=rng.uniform(.7,1.7)
ti=.40+np.sqrt(1.10/(4.9*.72));drip(T('drip',ti),.34,0,1050);squish(T('drip',ti+.01),.12);tick(T('drip',3.0),.06,900)
for o in(.04,.17,.30):swish(T('gum',o),.10,1800,5200,.10)
tick(T('gum',1.45),.12,2100);tick(T('gum',1.52),.07,2700)
swish(T('crunch',.1),.4,300,1800,.06)
for o,g in((.95,.55),(1.08,.32),(1.25,.36),(1.42,.28),(1.56,.22)):snap(T('crunch',o),g);crackle(T('crunch',o),.10,g*.5,90)
for o in(1.05,1.12,1.21):ding(T('crunch',o),.03,3300+900*o,.15)
stone(T('note',.0),.5,.07);stone(T('arm',.05),.75,.20,-.2);tick(T('arm',.8),.12,700)
stone(T('stal',.5),.75,.20,.2);tick(T('stal',1.28),.14,620);crackle(T('suit',1.9),.4,.10)
stone(T('feet',.1),2.0,.36);
stone(T('bec',.05),.4,.10);stone(T('roomy',.15),.6,.10);stone(T('roomy',2.5),.45,.18)
creak(T('bat',.22),.28,.10)
for i in range(3):wing(T('bat',.45+.17*i),1.1,.24,0,(-.8,.8,.2)[i]);squeak(T('bat',.5+.17*i),.09);squeak(T('bat',.8+.2*i),.06,(-.6,.6,.2)[i])
rumble(T('swell'),2.5,.75,1.6,.06);stone(T('swell',.1),2.35,.42);
for o in(.7,1.0,1.3,1.55,1.8,2.0,2.2,2.35):thud(T('swell',o),.20+.12*o,rng.uniform(55,90),.10)
thud(T('big',0),1.1,46,.32);rumble(T('big'),1.5,.45,.02,1.3);crackle(T('big',.05),1.0,.12,20);stone(T('big',1.62),.2,.12)
for q in range(4):
    e=ex(.35);put('fx',T('big',.9+.17*q),np.sin(2*np.pi*(1500*e-900*e*e))*np.hanning(len(e))*.5+bp(noise(.35),1200,2600)*np.hanning(len(e))*.3,.025*(1 if q<3 else .5),.5)
tick(T('fam',3.0),.03);swish(T('fam',2.86),.3,900,3500,.05)
swish(T('zoom',.45),3.1,250,2600,.38);swish(T('zoom',1.6),1.9,700,5200,.22);slide(T('zoom',.6),2.75,1100,240,.05)
thud(T('zoom',3.50),.30,80);tick(T('zoom',3.56),.12,1400)
# home: a clock, cutlery, a chair that still smoulders
for k in range(40):
    t0=T('zoom',3.7)+k*.5
    if t0<end('hold')-.05:tick(t0,.055 if k%2 else .042,1900 if k%2 else 1650,.3)
for o in(.35,):ding(T('k1',o),.035,2700,.18)
ding(T('k2',.4),.03,3100,.15)
for sh in('k1','k2','hold'):crackle(T(sh),ED[sh][1],.016 if sh!='hold' else .06,10,.3)
creak(T('hold',.6),.35,.05);creak(T('hold',1.15),.3,.035)
e=ex(.16);b=np.sin(2*np.pi*3150*e)*np.minimum(1,np.minimum(e/.004,(.16-e)/.004));put('fx',T('hold',2.35),room(b,.1,.15),.10,.4)   # the smoke alarm, half-hearted
# ---- air
nn=N+SR*4;q=np.zeros(nn);c0,c1=int(T('walk')*SR),int(end('swell')*SR);q[c0:c1]=(lp(rng.standard_normal(nn),220)*.030)[c0:c1];c2=[(T('big'),T('zoom',3.4)),(T('sign'),TOT)]
wd_=bp(rng.standard_normal(nn),180,900)*.010*(1+.5*np.sin(np.arange(nn)/SR*1.3))
for a,b_ in c2:q[int(a*SR):int(b_*SR)]=wd_[int(a*SR):int(b_*SR)]
q[int(T('zoom',3.4)*SR):int(T('sign')*SR)]=(lp(rng.standard_normal(nn),300)*.010)[int(T('zoom',3.4)*SR):int(T('sign')*SR)];B['amb'][:,0]+=q;B['amb'][:,1]+=np.roll(q,1201)
for a,b_ in((T('big',1),T('zoom',1.)),(T('sign'),TOT-.5)):
    t0=a
    while t0<b_:
        f=rng.uniform(2700,4200);p_=rng.uniform(-.8,.8)
        for w_ in range(rng.integers(2,5)):e=ex(.09);put('amb',t0+w_*.13,np.sin(2*np.pi*(f*e+rng.uniform(-1,1)*5000*e*e))*np.hanning(len(e)),.014,p_)
        t0+=rng.uniform(.5,1.2)
# ---- music: a sneaking pizzicato in the cave, a proud fanfare for the cave, a sad little music box at home
def pz(t0,m,g,d=.5,pan=0):put('mus',t0,pluck(m,d,.55),g,pan)
def box_(t0,m,g,pan=0):
    f=440*2**((m-69)/12)
    for r_,a,d in((1,1,.9),(3.0,.28,.35),(6.1,.08,.12)):e=ex(2.);put('mus',t0,np.sin(2*np.pi*f*r_*e)*np.exp(-e/d)*np.minimum(1,e/.003)*a,g,pan)
def brass(t0,d,m,g,pan=0):
    e=ex(d);f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*5.2*e)*np.minimum(1,e/.4));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)*a for k,a in((1,1),(2,.8),(3,.55),(4,.35),(5,.2),(6,.1)));put('mus',t0,room(lp(x,2400)*np.minimum(1,e/.05)*np.minimum(1,(d-e)/.15),.3,.5),g,pan)
def sneak(a,b,g=1.,bt=.46):
    pat_=[45,None,52,51,50,None,45,None,43,None,50,49,48,None,43,44];k=0
    while a+k*bt/2<b-.1:
        m=pat_[k%16]
        if m:pz(a+k*bt/2,m,.34*g,.5,-.15);
        if k%4==2:pz(a+k*bt/2,m+12 if m else 64,.10*g,.35,.25);pz(a+k*bt/2,60,.08*g,.3,.25)
        k+=1
sneak(T('walk',.05),T('drip',-.05));pz(T('drip',.3),57,.2,.8);pz(T('drip',3.05),44,.26,1.2)
sneak(T('gum',.0),T('crunch',.35),.85);pz(T('crunch',2.75),45,.26,.5)
for o,m in((.05,50),(2.4,51)):pz(T('note',o),m,.3,1.2)
pz(T('arm',2.4),52,.3,1.2);pz(T('stal',2.1),53,.3,1.);pz(T('suit',2.2),54,.3,1.)
pad(T('feet'),2.2,(45,48,51,54),.22);pad(T('bec'),3.4,(45,52,57,60),.20);sneak(T('bec',2.7),T('roomy',.6),.7);pad(T('roomy'),3.0,(46,53,58,61),.20);pz(T('bat',2.75),45,.3,.5)
pad(T('swell'),2.5,(45,51,57,60,63),.40)
for m,g in((45,.10),(52,.08),(57,.08),(61,.07),(64,.06)):brass(T('big',.05),1.65,m,g*1.0,(m-55)*.02)
for m in(50,57,62,66):brass(T('big',3.75),.80,m,.045,(m-58)*.02)
pz(T('spel',.15),50,.26,.9);pz(T('spel',2.75),57,.24,.5);pz(T('fam',.1),52,.24,.9)
pad(T('zoom',.4),3.1,(57,60,64,69),.16)
MB=[(0,76),(.5,72),(1,69),(1.5,72),(2,74),(2.5,71),(3,67),(4,72),(4.5,69),(5,65),(5.5,69),(6,71),(6.5,68),(7,64)];t0=T('zoom',3.55);bt=.86
for r_ in(0,1):
    for b_,m in MB:
        x=t0+(b_+r_*8)*bt
        if x<end('hold')-.9:box_(x,m,.11,.15)
        if b_==int(b_) and int(b_)%2==0 and x<end('hold')-.9:box_(x,m-24 if m>70 else m-12,.07,-.15)
pz(T('sign',.1),45,.22,.8)
for o,m in((2.62,50),(2.80,54),(2.98,57)):pz(T('sign',o),m,.0,.4)
for q in(50,57,62,66):pz(T('sign',4.15),q,.20,.45,(q-58)*.02)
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
