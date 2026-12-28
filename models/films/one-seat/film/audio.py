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

OFF=dict(t1=('door',.7),b1=('door',3.45),c1=('next',.45),t2=('ask',.45),c2=('up',2.95),t3=('no',.35),c3=('three',.55),t4=('one',.4),c4=('per',.45),m1=('each',.45),t5=('side',.35),m2=('side',2.1),b2=('legs',.55),t6=('watch',.35),t7=('sit',.75),c5=('crash',2.55),g1=('gir',.45),c6=('gir',2.2),t8=('end',1.1))
def comp(x,th=.10,ratio=3.5):
    e=np.sqrt(np.maximum(lp(x*x,18,1),1e-9));g=np.minimum(1,(e/th)**(1/ratio-1));return x*g
def voice(x):
    """phone-friendly: rumble out, presence up, evened out, every line at the same level"""
    x=sosfilt(butter(2,110,'high',fs=SR,output='sos'),x);x=x+.55*bp(x,1800,4800,1)-.25*bp(x,220,420,1);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.16;x=comp(x);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17
PAN=dict(t=0,b=-.05,m=.08,c=-.08,g=.10)
for k,(sh,o) in OFF.items():
    x=voice(wav(W+f'tts/{k}.wav'));x=room(x,.10 if sh in('door','sit','gir','end') else .05,.16);put('vox',T(sh,o),x,1.,PAN[k[0]])
def jingle(t0,g=.05,n=6,sp=.10,pan=0):
    """sequins: a shiver of tiny bright ticks"""
    for _ in range(n):
        e=ex(.09);f=rng.uniform(5200,9800);put('fx',t0+abs(rng.normal(0,sp)),np.sin(2*np.pi*f*e)*np.exp(-e/rng.uniform(.008,.03)),g*rng.uniform(.4,1),pan+rng.uniform(-.2,.2))
def ding(t0,g,f=2093,d_=.6):
    for r_,a,d in((1,1,d_),(2.76,.5,d_*.6),(5.4,.25,d_*.3)):e=ex(1.6);put('fx',t0,np.sin(2*np.pi*f*r_*e)*np.exp(-e/d)*a,g,.05)
def hoof(t0,g=.2,pan=0):e=ex(.10);put('fx',t0,lp(noise(.10),900)*np.exp(-e/.014)*1.6+.5*np.sin(2*np.pi*rng.uniform(150,210)*e)*np.exp(-e/.022),g,pan)
def hum_llama(t0,d,f0,g,pan=0):
    e=ex(d);u=e/d;f=f0*(1+.16*np.sin(np.pi*u)+.012*np.sin(2*np.pi*6*e));p=2*np.pi*np.cumsum(f)/SR;s_=(p/np.pi%2-1);y=bp(s_,250,900)+.5*bp(s_,1000,1900);y*=np.minimum(1,np.minimum(e/.06,(d-e)/.12));put('fx',t0,room(y/np.abs(y).max(),.12,.16),g,pan)
def bleat(t0,d,f0,g,pan=0):
    e=ex(d);u=e/d;f=f0*(1.25-.35*u)*(1+.05*np.sin(2*np.pi*13*e));p=2*np.pi*np.cumsum(f)/SR;s_=(p/np.pi%2-1)+.12*noise(d)[:len(e)];y=bp(s_,500,1100)+.8*bp(s_,1500,2600);y*=np.minimum(1,np.minimum(e/.02,(d-e)/.1))*(.75+.25*np.sin(2*np.pi*13*e));put('fx',t0,room(y/np.abs(y).max(),.14,.2),g,pan)
# walking in: footfalls from the same gait as the picture (stride .92 m at .62 m/s, diagonal pairs)
k=0
for d in np.arange(.46,2.86,.46):
    t0=d/.62
    if t0<5.3:hoof(T('door',t0),.20+.02*k,-.2+.05*k);hoof(T('door',t0+.045),.13,-.1);jingle(T('door',t0),.05,9,.09);k+=1
swish(T('door',.0),.7,300,1500,.05,.3)
tick(T('next',.2),.10,900);tick(T('next',1.5),.06,1500)
for sh,o in(('ask',.1),('ask',2.8),('no',.2),('one',1.6),('side',.1),('side',.3),('watch',1.5),('legs',.3),('three',.3),('each',.2)):jingle(T(sh,o),.045,8,.09)
for o,d in((.32,.28),(1.05,.36),(1.9,.42)):creak(T('up',o),d,.035)
for o,f in((.45,1100),(1.22,1300),(2.1,1560)):tick(T('up',o),.0,f)
ding(T('sign',.95),.16,1568)
hum_llama(T('three',1.9),.5,150,.07);hum_llama(T('legs',.05),.42,105,.12);hum_llama(T('legs',3.25),.4,98,.09)
swish(T('side',.0),.35,300,1800,.07)
# the seat
for o,d,g in((.1,.35,.05),(1.75,.4,.05),(2.5,.9,.13),(3.45,.5,.12)):creak(T('sit',o),d,g)
jingle(T('sit',.1),.05,14,.2);jingle(T('sit',2.65),.05,16,.2)
snap(T('sit',3.95),.95,-.1);thud(T('sit',3.95),.5,150,.05)
bleat(T('sit',4.1),.62,330,.13,.1);bleat(T('sit',4.18),.55,240,.13);bleat(T('sit',4.14),.60,165,.15,-.1)
for o in(4.05,4.2,4.4,4.6):jingle(T('sit',o),.07,12,.07)
# the crash, off screen
for o,f,g in((.0,62,1.),(.13,75,.75),(.27,90,.6)):thud(T('crash',o),g,f,.14);put('fx',T('crash',o),room(bp(noise(.3),200,3500)*np.exp(-ex(.3)/.05),.5,.3),.42*g)
for k in range(26):o=.05+.9*rng.random()**1.5;snap(T('crash',o),.18*(1-o*.8),rng.uniform(-.5,.3))
for k in range(16):jingle(T('crash',.05+k*.12),.075*(1-k/22),9,.08)
e=ex(1.3);w_=np.cumsum(6+22*e)/SR*2*np.pi;put('fx',T('crash',.75),room(bp(noise(1.3),500,4200)*np.clip(np.sin(w_),0,1)**6*np.exp(-e/.7),.3,.2),.16,-.4)      # something round settles
ding(T('crash',2.05),.05,2600,.3)
jingle(T('heap',.5),.05,5,.2);jingle(T('heap',1.35),.05,10,.2);hum_llama(T('heap',.45),.8,120,.13,-.3);tick(T('heap',2.1),.09,3100)
for o in(.05,.42):hoof(T('gir',o),.16,.2)
tick(T('gir',1.95),.10,1200);swish(T('gir',2.0),.12,1500,6000,.10,-.1);ding(T('gir',4.05),.13,1760)
for k in range(5):hoof(T('end',.45+k*.80),.15,.1+.12*k)
jingle(T('end',2.85),.05,9,.09)
# room: big soft lobby, popcorn far away, a muffled film behind the doors
nn=N+SR*4;h_=np.arange(nn)/SR;am=lp(rng.standard_normal(nn),420)*.008+bp(rng.standard_normal(nn),500,2200)*.0016;am+=lp(rng.standard_normal(nn),95)*.018*np.clip(np.sin(2*np.pi*.11*h_),0,1)**3;am[int(TOT*SR):]=0;B['amb'][:,0]+=am;B['amb'][:,1]+=np.roll(am,911)
for k in range(150):
    t0=rng.uniform(0,TOT-1);e=ex(.03);put('amb',t0,bp(noise(.03),900,5000)*np.exp(-e/.003),.018,.5)
# ---- music: a cocky little lounge shuffle for the walk in, plucked bass, brushes, muted brass
def horn(t0,d,m,g,pan=0):
    e=ex(d);f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*5.5*e)*np.minimum(1,e/.3));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)*a for k,a in((1,1),(2,.8),(3,.6),(4,.35),(5,.22),(6,.12)));put('mus',t0,room(bp(x,350,2600)*np.minimum(1,e/.03)*np.minimum(1,(d-e)/.07)*(.6+.4*np.exp(-e/.12)),.22,.2),g,pan)
def brush(t0,d,g):e=ex(d);put('mus',t0,bp(noise(d),2500,9000)*np.minimum(1,e/.01)*np.exp(-e/(d*.35)),g,.2)
def shuffle(a,b,bt,bass,g=1.,brush_=True,ch=None):
    t=a;k=0
    while t<b-.05:
        r=bass[k%len(bass)];put('mus',t,pluck(r,.55,.25),.30*g);put('mus',t,tuba(r,.22),.10*g)
        if brush_:brush(t+bt/2 if False else t,.10,.030*g);brush(t+bt*.66,.07,.045*g)
        if ch and k%2:
            for q in ch[(k//4)%len(ch)]:put('mus',t,pluck(q,.28,.75),.05*g,.3)
        t+=bt;k+=1
BT=.371
W1=[41,44,46,47,48,51,48,44];CH_=[(63,68,72),(62,66,70)]
shuffle(T('door',.05),T('door',5.3),BT,W1,1.,True,CH_)
for o,d,m in((0,.16,65),(.25,.16,68),(.62,.5,72),(1.48,.16,70),(1.73,.16,68),(2.1,.7,65)):horn(T('door',.05)+BT*0+o,d,m,.05,-.2)
for o,d,m in((3.0,.14,72),(3.25,.14,70),(3.6,.14,68),(3.95,.9,65)):horn(T('door',.05)+o,d,m,.032,-.2)
# the music stops dead when she says "Next."
shuffle(T('ask',.1),T('ask',3.9),BT,[41,48,44,48],.8,True,None)
for k,(o,m) in enumerate(((.5,53),(1.2,60),(2.05,68))):put('mus',T('up',o),pluck(m,1.4,.5),.20);put('mus',T('up',o),pluck(m+7,1.4,.5),.10,.2)
shuffle(T('no',.05),T('three',.3),BT,[41,48,44,48],.8)
shuffle(T('one',.05),T('per',.2),BT,W1,.8,True,CH_)
horn(T('sign',.95),.9,53,.05,-.2);horn(T('sign',.95),.9,59,.04,.2)
shuffle(T('each',.05),T('legs',3.4),BT,[41,48,43,47],.75)
for o,m in((.4,53),(.75,52),(1.1,51),(1.45,50),(1.8,49)):put('mus',T('legs',o+1.2),tuba(m-12,.3),.13)
# showmanship: snare-ish roll and rising plucks up to the seat, fanfare, then nothing
for k in range(30):brush(T('watch',.6)+k*.055,.05,.010+.0016*k)
for q in(65,69,72,77):horn(T('sit',.08),1.5,q,.036,(q-70)*.03)
put('mus',T('sit',.08),tuba(41,1.0),.3);horn(T('sit',.08),1.5,53,.05)
for k in range(12):put('mus',T('sit',2.55)+k*.115,pluck(56+k,.3,.7),.08+.005*k,(-1)**k*.2)
for k,(o,m) in enumerate(((3.72,41),(3.98,36))):put('mus',T('crash',o),tuba(m,.24),.34)
shuffle(T('gir',.1),T('end',.9),BT,[41,48,44,48],.62)
shuffle(T('end',.9),T('end',2.7),BT,[41,48,44,48],.42)
for k,(o,m) in enumerate(((3.05,41),(3.24,44),(3.43,46))):put('mus',T('end',o),tuba(m,.2),.30);put('mus',T('end',o),pluck(m+12,.3,.6),.18)
for q in(53,60,65):horn(T('end',3.62),.32,q,.05,(q-60)*.03)
put('mus',T('end',3.62),tuba(41,.34),.4)
# ---- mix: bed ducks well under every line
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/13)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*8),k/k.sum(),'same'))[:,None];ev=np.clip(ev*1.25,0,1)
bed=(B['fx']*.62*(1-.60*ev)+B['mus']*.95*(1-.68*ev)+B['amb']*1.2)[:N];vx=B['vox'][:N]
fade=np.minimum(1,(N-np.arange(N))/(.12*SR))[:,None];m=(vx+bed)*fade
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
