import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3);W='~/w/';ED={n:(a/24,k/24) for n,a,k in json.load(open(W+'edit.json'))};LN=json.load(open(W+'tts/lines.json'))
CARD=3.2;TOT=max(a+k for a,k in ED.values())+CARD;N=int(TOT*SR);B={k:np.zeros((N+SR*4,2)) for k in('vox','fx','mus','amb')}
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


USE=[('m1','put',1.75),('k1a','kid',.25),('m2','small',4.2),('k2a','dad',.6),('m3','mom',.45),('k1b','who',.3),('m4','who2',.35),('f1','read',.6),('f2','law',.35),('f3','law',3.25),('f4','burn',2.55),('f5','sixp',.6),('f5b','six',.45),('f6','art',1.25),('m5','ask',1.0),('f8','oh',1.05),('f7','ring',3.55),('k2b','dadq',.85),('m6','dadq',2.75),
('f9','bribe',.35),('f10','bribe',3.1)]
PAN=dict(k1b=-.1,k2a=-.1,m5=-.1,k2b=-.15,f4=.15,f5=.15,f5b=.15,f6=.15)
for k,sh,o in USE:put('vox',T(sh,o),room(voice(wav(W+f'tts/{k}.wav')),.05,.13),1.,PAN.get(k,0))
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

def chunk(t0,g=.5,pan=0):
    e=ex(.16);put('fx',t0-.03,bp(noise(.05),1500,6000)*np.exp(-ex(.05)/.004),g*.35,pan);put('fx',t0,bp(noise(.16),700,5200)*np.exp(-e/.010)+.9*np.sin(2*np.pi*310*e)*np.exp(-e/.022)+.5*np.sin(2*np.pi*1870*e)*np.exp(-e/.018),g,pan)
    e=ex(.10);put('fx',t0+.13,(bp(noise(.10),1800,5200)*np.exp(-e/.006)+.4*np.sin(2*np.pi*900*e)*np.exp(-e/.012)),g*.35,pan)
def whoomph(t0,d,g=.4,pan=0):
    e=ex(d);n=noise(d);x=bp(n,140,900)*np.minimum(1,e/.09)*np.exp(-e/(d*.45))+.6*bp(n,900,3200)*np.minimum(1,e/.05)*np.exp(-e/(d*.3));put('fx',t0,x,g,pan);crackle(t0+.08,d,g*.55,40,pan)
def tw(t0,m,g,d=1.6,pan=0):      # twangy low guitar with tremolo
    x=pluck(m,d,1.);e=np.arange(len(x))/SR;x=np.tanh(x*2.2)*.6*(1-.35*(.5+.5*np.sin(2*np.pi*6.5*e)));put('mus',t0,room(bp(x,90,3600),.25,.35),g,pan)
def whis(t0,d,m,g,m0=None):
    e=ex(d);f=440*2**((m-69)/12);f=f*(1+.007*np.sin(2*np.pi*5.4*e)*np.minimum(1,e/.35))
    if m0:f=f*2**((m0-m)/12*np.exp(-e/.05))
    p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.05*np.sin(2*p)+.05*bp(noise(d)[:len(e)],900,3000))*np.minimum(1,e/.06)*np.minimum(1,(d-e)/.12);put('mus',t0,room(x,.35,.6),g,.1)
for sh,g in(('walk',.05),('read',.08),('law',.075),('burn',.06),('sixp',.05),('six',.07),('art',.07),('ask',.04),('held',.03),('oh',.07),('dadq',.015),('bring',.05),('bribe',.07)):fire(T(sh),ED[sh][1],g)
for sh,q in(('put',(.45,1.15)),('a1',(.45,1.05)),('a2',(.45,1.05)),('a3',(.45,1.05))):
    for o in q:chunk(T(sh,o),.85)
swish(T('put',.0),.3,1800,5200,.10);swish(T('put',1.4),.25,1500,4200,.05);swish(T('small',.45),1.2,300,1500,.06)
st=.55
for sh,n in(('back',4),):
    for k in range(n):
        for j,(p_,g) in enumerate(((-.0,.15),(.15,.10),(.3,.08))):foot(T(sh,.12+k*st+j*.17),g,p_)
for k in range(6):foot(T('walk',.18+k*.553),.13+.018*k,.0)
for k in range(3):foot(T('ask',.05+k*.55),.18,.4)
for k in range(9):foot(T('dadq',.1+k*.55),.12-.010*k,-.35)
for sh,g in(('back',.018),('char',.05),('b1',.06),('b2',.06),('b3',.06),('b4',.10),('dad',.016),('mom',.016)):crackle(T(sh),ED[sh][1],g,16)
for sh,g in(('b1',.42),('b2',.42),('b3',.42),('b4',.75)):whoomph(T(sh,-.02),.6,g)
whoomph(T('burn',.95),2.0,.62,-.3);whoomph(T('six',2.85),1.7,.62,-.3);whoomph(T('art',3.85),.86,.62,-.3);whoomph(T('ring',.55),2.1,.72);fire(T('ring',.55),5.3,.06);crackle(T('burn',2.8),1.5,.06,16,-.3);swish(T('ask',1.0),.7,900,3600,.10);swish(T('art',.6),.5,500,1800,.04)
for o in(1.5,2.2):swish(T('law',o),.22,500,2000,.05)
for o in(1.75,2.3):swish(T('bribe',o),.22,500,2000,.05)
squeak(T('law',2.55),.05);squeak(T('bribe',2.6),.05);thud(T('a4',.0),.5,60,.25)
# ---- air: a quiet street
nn=N+SR*4;q=lp(rng.standard_normal(nn),260)*.020+bp(rng.standard_normal(nn),300,900)*.0022;B['amb'][:,0]+=q;B['amb'][:,1]+=np.roll(q,1201);t0=.4
while t0<TOT-1:
    f=rng.uniform(2700,4200);p_=rng.uniform(-.8,.8)
    for w_ in range(rng.integers(2,5)):e=ex(.09);put('amb',t0+w_*.13,np.sin(2*np.pi*(f*e+rng.uniform(-1,1)*5000*e*e))*np.hanning(len(e)),.014,p_)
    t0+=rng.uniform(1.,2.6)
for a,d in((T('who',.4),3.6),(T('law',.2),4.),(T('dadq',.5),4.)):
    e=ex(d);put('amb',a,bp(noise(d),160,900)*np.exp(-((e-d/2)/(d*.2))**2),.05,-.2)
# ---- music: a hopeful little tune for the family, a lonesome western for the wanted man
def pz(t0,m,g,d=.5,pan=0):put('mus',t0,pluck(m,d,.55),g,pan)
def hope(a,b,g=1.,bt=.40):
    mel=[72,None,76,79,None,76,74,None,71,None,74,77,None,74,72,None];ba=[48,55,48,55,47,55,48,55];k=0
    while a+k*bt/2<b-.05:
        if mel[k%16]:pz(a+k*bt/2,mel[k%16],.17*g,.6,.15)
        if k%2==0:pz(a+k*bt/2,ba[(k//2)%8],.26*g,.5,-.15)
        k+=1
hope(T('put',.05),T('small',6.4),1.);hope(T('back',.0),T('back',1.75),1.)
pz(T('back',1.9),51,.34,1.4);pz(T('char',.1),47,.34,1.8);pz(T('char',2.3),46,.26,1.8);pz(T('dad',2.1),52,.26,.9);pz(T('mom',1.72),55,.30,.4)
for sh,p,b_,m in(('a1','p1','b1',0),('a2','p2','b2',2),('a3','p3','b3',4),('a4','p4','b4',5)):      # each new place a little higher and more hopeful, then the burnt chord
    q=T(sh);k=0
    while q+k*.2<T(b_)-.1:
        n_=[60,64,67,72,67,64,62,65,69,74,69,65][k%12]+m;pz(q+k*.2,n_,(.24 if q+k*.2<T(p) else .13),.5,.12)
        if k%2==0:pz(q+k*.2,[48,55,50,57][(k//2)%4]+m,.24,.5,-.12)
        k+=1
    [pz(T(b_),42+m//2+x,.34,1.5) for x in(0,6,12)];pz(T(b_,1.2),54+m//2,.16,.9)
pad(T('who',0),3.9,(45,48,52,57),.20);tw(T('who2',1.35),45,.42,1.4)
for o,m in((.05,45),(.62,52),(1.0,57),(1.6,55),(2.2,52),(2.75,43),(3.3,45)):tw(T('walk',o),m,.36)
for o,d,m,m0 in((.45,.28,76,None),(.75,.28,81,76),(1.05,.95,76,81),(2.2,.25,74,None),(2.5,.25,76,74),(2.8,1.2,69,76)):whis(T('walk',o),d,m,.085,m0)
tw(T('walk',4.0),41,.40);tw(T('read',.05),45,.34);tw(T('read',1.75),46,.36);tw(T('law',1.45),52,.28,.8);tw(T('law',2.15),51,.28,.8);tw(T('law',5.2),45,.34)
pad(T('burn'),3.0,(45,52,57,60),.18);whis(T('burn',1.3),1.0,76,.06,74)
tw(T('sixp',.05),45,.28);tw(T('six',.1),50,.30,.9);tw(T('six',2.7),44,.36);tw(T('art',.05),45,.28);tw(T('art',.75),51,.30);tw(T('art',3.7),44,.36)
hope(T('ask',.0),T('ask',1.0),.7);pz(T('ask',3.6),59,.26,.9);hope(T('held',.1),T('held',2.8),.7)
tw(T('oh',.05),45,.28,1.2);tw(T('oh',1.8),44,.30,.9)
for o,m in((.5,45),(1.5,52),(2.5,56)):tw(T('ring',o),m,.26,1.8)
tw(T('ring',5.4),45,.30);pz(T('dadq',.1),60,.22,.9);pz(T('dadq',2.35),55,.20,.9);pz(T('dadq',4.55),64,.24,.6);pz(T('dadq',4.72),67,.24,.6)
tw(T('bring',.05),45,.32);tw(T('bring',1.2),52,.26);tw(T('bribe',.05),50,.26,.6);tw(T('bribe',1.75),52,.28,.8);tw(T('bribe',2.4),51,.28,.8);
pad(T('bribe',2.9),2.9,(45,52,57,60),.12)
for o,m,g in((4.72,45,.5),(4.95,52,.36),(5.18,57,.36)):tw(T('bribe',o),m,g,1.3)
whis(T('bribe',4.95),.85,81,.09,76)
tw(TOT-CARD+.75,45,.42,1.9);tw(TOT-CARD+.82,52,.28,1.8)
# ---- mix: bed ducks well under every line
v=np.abs(B['vox']).max(1);hop=480;ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]);k=np.exp(-.5*(np.arange(-40,41)/13)**2);ev=np.interp(np.arange(len(v)),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*8),k/k.sum(),'same'))[:,None];ev=np.clip(ev*1.25,0,1)
bed=(B['fx']*.62*(1-.86*ev)+B['mus']*.95*(1-.87*ev)+B['amb']*1.2*(1-.5*ev))[:N];vx=B['vox'][:N]
fade=np.minimum(1,(N-np.arange(N))/(.35*SR))[:,None];m=(vx+bed)*fade
# gentle bus compression, then a true limiter with look-ahead
e=np.sqrt(np.maximum(lp((m**2).mean(1),6,1),1e-9));g=np.minimum(1,(e/.12)**(1/2.0-1));m=m*g[:,None]
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
def limit(x,c):p=maximum_filter1d(np.abs(x).max(1),5);q=np.minimum(1,c/np.maximum(p,1e-9));q=uniform_filter1d(minimum_filter1d(q,481),241);return x*q[:,None]
import subprocess,re
def lufs(p):s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;s=s[s.rindex('Summary'):];return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(6):
    y=limit(m*G,.70);sf.write(W+'mix.wav',y,SR,subtype='PCM_24');L=lufs(W+'mix.wav')
    if abs(L[0]+14)<.15:break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
# how far each line sits above everything else, in the band a phone speaker plays
for k,sh,o in USE:
    i=int(T(sh,o)*SR);j=i+int(LN[k]['dur']*SR);r=lambda x:np.sqrt((bp(x[i:j].mean(1),400,5000)**2).mean());print(k,'voice over bed %.1f dB'%(20*np.log10(r(vx)/r(bed))),'OVER SHOT' if o+LN[k]['dur']>ED[sh][1] else '')
