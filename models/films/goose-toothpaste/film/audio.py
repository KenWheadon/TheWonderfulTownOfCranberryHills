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

OFF=dict(d1=('empty',1.75),t1=('buy',.35),d2=('need',.45),d3=('wide',1.0),t2=('thing',.3),d4=('polite',.35),d5=('tickle',.3),d6=('squirt',2.3),t3=('stripes',.35),d7=('try',.35),k1=('kid',.3),d8=('covered',1.75),k2=('did',.4),t4=('why',.35),d9=('end',.6))
def comp(x,th=.10,ratio=3.5):
    e=np.sqrt(np.maximum(lp(x*x,18,1),1e-9));g=np.minimum(1,(e/th)**(1/ratio-1));return x*g
def voice(x):
    """phone-friendly: rumble out, presence up, evened out, every line at the same level"""
    x=sosfilt(butter(2,110,'high',fs=SR,output='sos'),x);x=x+.55*bp(x,1800,4800,1)-.25*bp(x,220,420,1);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.16;x=comp(x);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17
for k,(sh,o) in OFF.items():
    x=voice(wav(W+f'tts/{k}.wav'));x=room(x,.16 if sh in('empty','buy','need') else .05,.12);put('vox',T(sh,o),x,1.,{'t':.15,'k':.12,'d':-.06}[k[0]])
def honk(t0,d=.42,g=.4,f0=330,pan=0):
    e=ex(d);u=e/d;f=f0*(1+.45*np.clip(u/.18,0,1)-.30*np.clip((u-.55)/.45,0,1))*(1+.012*np.sin(2*np.pi*31*e));p=2*np.pi*np.cumsum(f)/SR;s=(p/np.pi%2-1)+.5*np.sign(np.sin(p*.5+.4))*.5+.12*noise(d)[:len(e)];y=bp(s,700,1300)*1.1+bp(s,1700,2500)*.9+bp(s,2900,3700)*.35+.25*lp(s,600);y*=np.minimum(1,np.minimum(e/.018,(d-e)/.07));y/=np.abs(y).max();put('fx',t0,room(y,.10,.15),g,pan)
def pfft(t0,d,g):e=ex(d);n=noise(d);put('fx',t0,(bp(n,500,2600)*(.6+.4*np.sign(np.sin(2*np.pi*(46-20*e/d)*e)))+.4*bp(n,2500,7000))*np.minimum(1,e/.01)*np.exp(-e/(d*.5)),g)
# kitchen
for o,g in((.27,.30),(.87,.22)):pfft(T('empty',o),.32,g);tick(T('empty',o),.06,1300)
tick(T('need',2.0),.0,2000)
# pond
for k,(sh,o) in enumerate((('wide',.25),('polite',2.6),('did',1.3))):honk(T(sh,o),.3,.045,300+30*k,.6)
honk(T('honk',1.18),.52,.42)
honk(T('polite',3.95),.45,.40,350)
for k in range(8):foot(T('polite',1.75)+k*.055,.10,-.3)
swish(T('tickle',1.5),.5,300,2200,.10,-.2)
for k in range(15):snap(T('tickle',2.15)+k*.14,.10,-.1);swish(T('tickle',2.15)+k*.14,.12,900,4500,.13)
for k in range(7):honk(T('tickle',2.3)+k*.27,.11,.10,470+rng.uniform(-40,60))
e=ex(1.7);f=70+260*(e/1.7)**1.6;y=np.sin(2*np.pi*np.cumsum(f*(1+.10*np.sin(2*np.pi*9*e)))/SR);y=np.tanh(2.2*y)*np.minimum(1,e/.1)*np.minimum(1,(1.7-e)/.06);put('fx',T('neck',.2),bp(y,120,2600),.24)
for k in range(9):bubble(T('neck',.3)+k*.17,.13,170+k*45)
bubble(T('neck',2.02),.38,260,0,.16)
squish(T('squirt',.38),.4)
e=ex(2.0);n=noise(2.0);y=(bp(n,280,1500)*(.7+.3*np.sin(2*np.pi*21*e))+.35*np.sin(2*np.pi*(210+70*np.sin(2*np.pi*2.2*e))*e)*.5)*np.minimum(1,e/.05)*np.minimum(1,(2-e)/.12);put('fx',T('squirt',.42),y,.20)
for k in range(12):squish(T('squirt',.95)+k*.12,.12)
bubble(T('squirt',2.48),.30,420,0,.10)
for k in range(24):swish(T('kid',.4)+k*.105,.10,900,5000,.13,.15);squish(T('kid',.42)+k*.105,.06,.1)
for k in range(9):honk(T('kid',.5)+k*.25,.12,.09+.007*k,430+k*22)
e=ex(2.2);f=90+520*(e/2.2)**2;y=np.tanh(2*np.sin(2*np.pi*np.cumsum(f*(1+.07*np.sin(2*np.pi*12*e)))/SR))*(e/2.2)*np.minimum(1,(2.2-e)/.03);put('fx',T('kid',.8),bp(y,150,3000),.18)
thud(T('blast',.44),.9,85,.10);honk(T('blast',.44),.35,.25,520)
e=ex(2.1);n=noise(2.1);y=(bp(n,350,3000)+.4*bp(n,3000,8000)+.5*lp(n,350))*(.8+.2*np.sin(2*np.pi*17*e))*np.minimum(1,e/.02)*np.minimum(1,(2.1-e)/.35);put('fx',T('blast',.45),y,.26,-.1)
for k in range(38):squish(T('blast',.65)+rng.uniform(0,1.8),rng.uniform(.10,.24),rng.uniform(-.6,.1))
for k in range(5):bubble(T('blast',2.3)+k*.13,.12)
tick(T('covered',.62),.10,900);squish(T('covered',1.36),.55);thud(T('covered',1.36),.25,130,.05)
for o in(.42,.80,1.19,1.58):swish(T('did',o),.16,500,3000,.09)
creak(T('teeth',.55),.7,.05)
def ting(t0,g):
    for r_,a,d in((1,1,.5),(2.76,.5,.3),(5.4,.25,.15)):e=ex(1.4);put('fx',t0,np.sin(2*np.pi*2093*r_*e)*np.exp(-e/d)*a,g,.05)
ting(T('teeth',1.55),.20);ting(T('end',2.35),.17)
# rooms: kitchen hum, then evening air, water and crickets
nn=N+SR*4;h_=np.arange(nn)/SR;kk=lp((h_<T('wide')).astype(float),6,1);hum=lp(rng.standard_normal(nn),380)*.010;air=bp(rng.standard_normal(nn),250,1400)*.0045*(1+.4*np.sin(2*np.pi*.13*h_));cr=np.sin(2*np.pi*4300*h_)*np.clip(np.sin(2*np.pi*27*h_),0,1)*(np.sin(2*np.pi*1.4*h_)>.1)*.0035;cr=lp(cr,9000,1);am=hum*kk+(air+cr)*(1-kk);am[int(TOT*SR):]=0;B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
def bird(t0,g,pan):
    for k in range(int(rng.integers(2,5))):e=ex(.09);f=rng.uniform(2700,3600);put('amb',t0+k*.13,np.sin(2*np.pi*(f*e+rng.uniform(-6000,6000)*e*e))*np.hanning(len(e)),g,pan)
for t in np.arange(T('wide',.3),TOT-1,2.9):bird(t+rng.uniform(0,1.5),.016,rng.uniform(-.8,.8))
# ---- music
ch=[(45,57,60,64),(41,53,57,60),(40,52,56,59)];t=.1
for i in range(3):
    pad(t,3.5,ch[i],.06);put('mus',t+.1,pluck(ch[i][0]+12,2,.2),.14)
    for j,o in enumerate((.85,1.7,2.55)):put('mus',t+o,pluck(ch[i][1+j]+12,1.3,.4),.06,.25)
    t+=3.3
# noble nature-programme theme over the pond
def horn(t0,d,m,g,pan=0):
    e=ex(d);f=440*2**((m-69)/12)*(1+.003*np.sin(2*np.pi*5*e)*np.minimum(1,e/.4));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)*a for k,a in((1,1),(2,.7),(3,.42),(4,.2),(5,.1)));put('mus',t0,room(lp(x,1900)*np.minimum(1,e/.07)*np.minimum(1,(d-e)/.12),.3,.35),g,pan)
t0=T('wide');pad(t0,5.0,(41,48,57,60),.075)
for o,d,m in((.0,.5,60),(.5,.5,65),(1.0,1.3,69),(2.4,.45,67),(2.9,.45,65),(3.4,1.4,72)):horn(t0+o,d,m,.050,-.2)
# plodding lesson: tuba and pizzicato
def walk(a,b,bt,roots,g=1.):
    t=a;k=0
    while t<b-.05:
        r=roots[(k//4)%len(roots)];put('mus',t,tuba(r if k%2==0 else r-5,.30),.26*g)
        for q in(12,16,19):put('mus',t+bt/2,pluck(r+q+12,.3,.6),.075*g,.25)
        t+=bt;k+=1
walk(T('thing',.1),T('polite',3.9),.46,(41,36,41,43));walk(T('tickle',.1),T('tickle',2.1),.46,(41,36))
t=T('tickle',2.1);k=0
while t<T('neck',.1):put('mus',t,pluck(65+(k%4)*3,.25,.8),.12);put('mus',t+.09,pluck(68+(k%4)*3,.2,.8),.08,.3);t+=.18;k+=1
for k in range(14):put('mus',T('neck',.2)+k*.13,pluck(48+k,.3,.6),.10+.006*k)
pad(T('squirt',.4),4.0,(53,57,60,65,69),.09)
for k,m in enumerate((77,81,84,89,93)):e=ex(1.2);f=440*2**((m-69)/12);put('mus',T('squirt',.45)+k*.08,np.sin(2*np.pi*f*e)*np.exp(-e/.4),.04,k*.1-.2)
walk(T('stripes',.1),T('kid',.2),.46,(41,36,38))
t=T('kid',.2);k=0;b=.24
while t<T('blast',.42):put('mus',t,pluck(53+k//2+(k%2)*7,.3,.7),.13+.003*k);put('mus',t+b/2,pluck(65+k//2,.2,.8),.08,.3);t+=b;b=max(.10,b*.965);k+=1
for m in(29,41,53,56,59):put('mus',T('blast',.44),tuba(m+12,1.6),.13)
# silence while he stands there, then a small sad tuba
for k,(o,m) in enumerate(((3.25,41),(3.5,36))):put('mus',T('covered',o),tuba(m,.3),.30)
walk(T('did',.05),T('teeth',.4),.40,(41,41))
pad(T('teeth',.5),4.3,(44,47,50),.05)
for k,(o,m) in enumerate(((2.35,41),(2.6,36),(2.85,41))):put('mus',T('end',o),tuba(m,.24 if k<2 else .5),.34)
# ---- mix: bed ducks well under every line
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/13)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*8),k/k.sum(),'same'))[:,None];ev=np.clip(ev*1.25,0,1)
bed=(B['fx']*.62*(1-.60*ev)+B['mus']*.95*(1-.68*ev)+B['amb']*1.2)[:N];vx=B['vox'][:N]
fade=np.minimum(1,(N-np.arange(N))/(.35*SR))[:,None];m=(vx+bed)*fade
# gentle bus compression, then a true limiter with look-ahead
e=np.sqrt(np.maximum(lp((m**2).mean(1),6,1),1e-9));g=np.minimum(1,(e/.12)**(1/2.0-1));m=m*g[:,None]
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
def limit(x,c):p=maximum_filter1d(np.abs(x).max(1),5);q=np.minimum(1,c/np.maximum(p,1e-9));q=uniform_filter1d(minimum_filter1d(q,481),241);return x*q[:,None]
import subprocess,re
def lufs(p):s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;s=s[s.rindex('Summary'):];return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(6):
    y=limit(m*G,.82);sf.write(W+'mix.wav',y,SR,subtype='PCM_24');L=lufs(W+'mix.wav')
    if abs(L[0]+14)<.15:break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
# how far each line sits above everything else, in the band a phone speaker plays
for k,(sh,o) in OFF.items():
    i=int(T(sh,o)*SR);j=i+int(LN[k]['dur']*SR);r=lambda x:np.sqrt((bp(x[i:j].mean(1),400,5000)**2).mean());print(k,'voice over bed %.1f dB'%(20*np.log10(r(vx)/r(bed))),'OVER SHOT' if o+LN[k]['dur']>ED[sh][1] else '')
