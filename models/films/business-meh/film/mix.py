"""mix.py OUT.wav : BUSINESS MEH soundtrack. Voices and recorded effects; all the music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; END=2.8; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
GAIN={'m1':1.1,'m13':1.0,'m5':1.05,'a2':1.1,'e2':1.05,'t1':1.05}
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17
        if n=='m5': a=a[:int(9.45*SR)]
        put(vo,fade(a,.005,.05),T(s['id'],t),GAIN.get(n,1.),{'e':.25,'b':.15,'t':-.3}.get(n[0],0.))
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
def ding(sh,t,f=1760,g=.2,pan=0.,d=1.2): x=X(d); put(fx,fade((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*5),.001,.1),T(sh,t),g,pan)
def clink(sh,t,g=.3,pan=0.,r=1.6): cut('clang',.2,.35,T(sh,t),g,pan,r,.25)
def whoo(sh,t,g=.3,r=1.1): cut('whoosh',.72,.45,T(sh,t),g,0,r,.2)
def squish(sh,t,i=0,g=.6,pan=0.): cut('splurt',(.91,1.17,1.86,2.19,2.83,3.43)[i]-.04,.42,T(sh,t),g,pan,1.,.1)
def boing(sh,t,f=300,g=.2): x=X(.35); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-x*9)*np.sin(2*np.pi*14*x)))/SR)*np.exp(-x*9),.002,.05),T(sh,t),g)
def tick(sh,t,g=.10,pan=0.): put(fx,fade(filt(noise(.03),900,5000)*np.exp(-X(.03)*160),.001,.01),T(sh,t),g,pan)      # eyes moving
def slide(sh,t,d=.3,g=.12): put(fx,fade(filt(noise(d),700,3500),.04,.08),T(sh,t),g)
def loop(n,a,b,g,xf=1.2,lo=0,hi=20000,i=.05,o=.05):
    """a background sound from a to b seconds"""
    d=sfx(n); d=d/np.sqrt((d**2).mean())*.1; k=int(xf*SR); d=d.copy(); d[:k]*=np.linspace(0,1,k); d[-k:]*=np.linspace(1,0,k); L=int((b-a)*SR)+k; o_=np.zeros(L+len(d))
    for j in range(0,L,len(d)-k): o_[j:j+len(d)]+=d
    q=filt(o_[k:L],lo,hi); put(fx,fade(q,i,o),a,g)
def bellring(sh,t,g=.6,pan=.2,r=1.): cut('bell',.03,1.5,T(sh,t),g,pan,r,.5)
def feet(sh,a,b,p,g=.2,r=2.6):
    t=a; k=0
    while t<b: cut('thud',.19,.10,T(sh,t),g,.15*(-1)**k,r+.25*(k%2),.03); put(fx,fade(filt(noise(.02),1500,7000)*np.exp(-X(.02)*220),.001,.01),T(sh,t),g*.35); t+=p; k+=1
# ---- the music
hz=lambda m:440*2**((m-69)/12)
def pno(m,d,g=1.): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.4+.9*k))/k**1.25 for k in range(1,8)),.003,.08)*g
def uke(m,d=.35): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3.*k))/k**.9 for k in range(1,9)),.002,.05)
def glk(m,d=1.1): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*20))*np.exp(-t*4.5),.001,.1)
def whi(m,d): t=X(d); f=hz(m)*(1-.03*np.exp(-t*40)); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*5)))/SR)+.05*filt(noise(d),1500,5000),.03,.06)
def bs(m,d): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*3.),.005,.06)
def pizz(m,d=.45): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(8+4*k))/k**.8 for k in range(1,10))+.25*filt(noise(d),200,1800)*np.exp(-t*90),.002,.05)
def clar(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(p)+.45*np.sin(3*p)+.22*np.sin(5*p)+.08*np.sin(7*p),.02,.05)*.6
def strg(m,d,g=1.,a=.12):
    t=X(d); o=0
    for dt in(-.06,.0,.07): f=hz(m+dt); p=2*np.pi*np.cumsum(f*(1+.005*np.sin(2*np.pi*(5.3+dt*4)*t+dt*20)))/SR; o=o+sum(np.sin(k*p+k*dt*30)/k**1.35 for k in range(1,9))
    return fade(o/3,min(a,d/3),min(.18,d/3))*g
def choir(m,d,a=.25,o=.5):
    """a small choir singing aah"""
    t=X(d); y=0
    for i in range(6): f=hz(m+rng.normal(0,.09))*(1+.007*np.sin(2*np.pi*rng.uniform(4.6,6.2)*t+rng.uniform(0,6))); p=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6); y=y+sum(np.sin(k*p)/k for k in range(1,int(min(24,5200/hz(m)))+1))
    Y=np.fft.rfft(y); q=np.fft.rfftfreq(len(y),1/SR); H_=np.exp(-((q-760)/210)**2)+.55*np.exp(-((q-1180)/230)**2)+.25*np.exp(-((q-2700)/420)**2)+.35*np.exp(-(q/420)**2); y=np.fft.irfft(Y*H_,len(y)); y=y/(np.sqrt((y**2).mean())+1e-9)*.35; return fade(y,min(a,d/3),min(o,d/3))
def ad(o,a,t,g,p=0.):
    i=int(t*SR); a=a[:max(0,len(o)-i)]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
def bake(a,b,o,fin=.01,fo=.04):
    m,n=int(fo*SR),int(fin*SR); o=o[:int((b-a)*SR)].copy(); o[-m:]*=np.linspace(1,0,m)[:,None]; o[:n]*=np.linspace(0,1,n)[:,None]; i=int(a*SR); o=o[:N-i]; mu[i:i+len(o)]+=o
# breakfast commercial: ukulele, bass, glockenspiel and somebody whistling
B=60/132.; CH=[(48,(60,64,67)),(45,(57,60,64)),(41,(57,60,65)),(43,(59,62,65))]
ME=[(0,79,1),(1,76,.5),(1.5,79,.5),(2,84,1.5),(4,81,1),(5,79,.5),(5.5,76,.5),(6,72,1.5),(8,74,.5),(8.5,76,.5),(9,77,1),(10,81,1),(11,79,.5),(12,77,.5),(12.5,74,.5),(13,71,1),(14,74,1.5)]
def jingle(a,b,g=1.,start=0,lead=1.,fin=.01,fo=.04):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*B))+1):
        r,c=CH[(k+start)%4]; t=4*B*k
        for q,m in((0,r),(2,r-5 if r>43 else r+7)): ad(o,bs(m,.5),t+q*B,.34)
        for q in(.5,1.5,2.5,3,3.5): [ad(o,uke(m+12*(m<59)),t+q*B+.008*j,.085,.3) for j,m in enumerate(c)]
        for q in(1,3): ad(o,fade(filt(noise(.05),2500,9000)*np.exp(-X(.05)*70),.001,.02),t+q*B,.10,-.3)
    for k in range(int(L/(16*B))+2):
        for q,m,d in ME:
            u=(16*k+q-4*start)*B
            if 0<=u<L and lead: ad(o,whi(m,d*B*.95),u,.10*lead,-.1); ad(o,glk(m+12),u,.045*lead,.25)
    bake(a,b,o*g,fin,fo)
def stop(t): x=X(.3); put(mu,fade(filt(noise(.3),700,5000)*np.abs(np.sin(2*np.pi*(6*x+9*x*x)))*np.exp(-x*5)+.6*np.sin(2*np.pi*np.cumsum(620*np.exp(-x*7)+60)/SR),.002,.08),t,.20)
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
# chase drums: toms in sixteenths, a snare on the offbeat, low brass jabs
def tom(f,d=.28,k=16): t=X(d); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*38)))/SR)*np.exp(-t*k)+.25*filt(noise(d),200,2500)*np.exp(-t*70),.001,.03)
def snare(d=.16): t=X(d); return fade(filt(noise(d),900,8000)*np.exp(-t*28)*.5+.6*np.sin(2*np.pi*190*t)*np.exp(-t*35),.001,.02)
Q=60/168.; TP=[(82,1.),(0,0),(120,.45),(120,.55),(98,.8),(0,0),(150,.5),(120,.6),(82,.95),(82,.5),(0,0),(120,.55),(98,.8),(150,.6),(180,.7),(150,.6)]
BR=[(0,38),(1.5,38),(2,41),(3,38),(4,38),(5.5,44),(6,43),(7,41)]
def drums(a,b,g=1.,up=0,start=0,fo=.02):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(Q/4))+1):
        f,v=TP[(k+start*16)%16]
        if v: ad(o,tom(f),k*Q/4,.42*v,.3*(1 if f>110 else -1 if f>90 else 0))
        if k%8==4: ad(o,snare(),k*Q/4,.34)
        ad(o,fade(filt(noise(.03),5000,14000)*np.exp(-X(.03)*130),.001,.01),k*Q/4,.10 if k%2 else .05,.4)
    for k in range(int(L/(8*Q))+1):
        for q,m in BR:
            u=(8*k+q)*Q
            if u<L: ad(o,brass(m+up,.17),u,.24); ad(o,brass(m+12+up,.15),u,.12); ad(o,strg(m+36+up,Q*.4,1.,.01),u+Q/2,.05,.2)
    bake(a,b,o*g,.004,fo)
def swell(a,b,ns,g0,g1,fo=.4,g=1.):
    d=b-a; e=np.linspace(g0,g1,int(d*SR))
    for i,m in enumerate(ns): put(mu,strg(m,d,1.,.5)[:len(e)]*e[:int(d*SR)]*g,a,1.,(-.4,.3,-.1,.2,0,.4)[i%6])
def low(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*4.5*t)); p=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,t/.35); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.55-.33*e)) for k in range(1,14))*e,.05,.25)

# ---- backgrounds
loop('room',0,T('S07',0),.16); loop('street',0,T('S07',0),.05,hi=700)
loop('diner',T('S07',0),T('S12',0),.30); loop('room',T('S12',0),TOTAL,.18)
# ---- effects, shot by shot
[cut('flop',.0,.16,T('S01',t),.20,-.1,1.3) for t in(.35,.95,1.55,2.15,2.75,3.25)]
boing('S02',.88,520,.14); ding('S02',.92,1568,.10); cut('sniff',.2,.8,T('S02',.35),.25)
[tick('S03',t,.16) for t in(.4,1.4,2.4,3.4,4.4)]; cut('flop',.0,.25,T('S03',3.95),.45,0,.9)
cut('slime',.2,2.6,T('S04',.6),.38,0,.9,.3); [squish('S04',t,i%6,.22) for i,t in enumerate((1.55,2.1,2.6,3.0))]
cut('slither',1.,6.,T('S05',1.2),.30,0,.9,.4); [squish('S05',t,i%6,.20,.2*(-1)**i) for i,t in enumerate((.7,1.5,2.2,2.9,5.9,6.5,7.0))]
n=int(2.1*SR); u=np.arange(n)/n; put(fx,fade((np.sin(2*np.pi*np.cumsum(170+520*u**1.6+14*np.sin(2*np.pi*11*u*2.1))/SR)*.55+.25*filt(rng.normal(size=n),500,2600)*(.6+.4*np.sin(2*np.pi*23*u*2.1)))*(.3+.7*u),.1,.02),T('S05',3.1),.16)
cut('pop',4.4,.14,T('S05',5.2),1.5,0,.55,.06); squish('S05',5.22,2,1.1); squish('S05',5.36,4,.8,.3); cut('splurt',2.8,1.0,T('S05',5.3),.6)
cut('slide',.0,1.7,T('S06',.55),.45,.1,1.,.2); cut('slither',3.,1.8,T('S06',.5),.38); cut('chew',.3,1.35,T('S06',2.38),.95,0,1.,.1); cut('crunch',.2,.3,T('S06',2.33),.9,0,1.,.1); cut('gulp',.52,.6,T('S06',3.62),.8,0,1.,.2)
cut('sniff',.3,1.0,T('S07',4.95),.35,-.2); [squish('S08',t,i%6,.22) for i,t in enumerate((1.4,2.3,3.1,3.5))]; cut('sniff',1.4,1.6,T('S08',3.35),.7,-.1)
x=X(.45); put(fx,fade(np.sin(2*np.pi*np.cumsum(1500-1000*x/.45)/SR),.02,.03),T('S08',3.84),.07); cut('pop',4.4,.12,T('S08',4.28),1.0,.1,.45,.05); squish('S08',4.29,1,.55); cut('slime',1.,.6,T('S08',4.32),.3)
cut('burp',.12,.6,T('S09',1.35),.30,.1,.75,.1); cut('slide',.1,.75,T('S09',4.45),.7,-.1,1.2,.15); clink('S09',5.2,.3,-.5)
[(cut('slide',.1,.7,T('S10',t),.40,p,1.25,.15),clink('S10',t+.7,.28,p*.4,1.5+.1*i)) for i,(t,p) in enumerate(((-.05,.5),(.7,-.6),(1.2,.6),(2.2,.6),(2.6,-.6),(3.0,.5)))]; cut('flop',.0,.2,T('S10',2.42),.5,-.1); cut('coins',.3,.5,T('S10',2.42),.2); cut('sniff',.0,3.6,T('S10',.2),.45)
cut('yowl',1.,.62,T('S11',-.05),.5,0,1.,.03); ding('S11',.62,1568,.10); clink('S11',3.6,.12,.2,2.)
whoo('S13',.52,.8,.8); cut('impact',.0,.8,T('S13',.80),.6,0,.8,.4)
cut('slime',.5,1.6,T('S14',.5),.4); cut('inhale',.8,.7,T('S14',1.75),.5,0,1.,.1)
cut('yowl',.0,3.3,T('S14',2.15),.75,-.1,1.,.3); cut('flood',.3,13.3,T('S14',2.2),1.0,0,1.,.5); cut('splurt',.87,3.1,T('S14',2.2),.8); cut('boom',.0,1.5,T('S14',2.2),.6)
cut('crash',.0,2.,T('S15',.5),.40,.4); cut('squeal',.0,1.6,T('S15',.6),.30,.4); cut('slide',.0,2.5,T('S15',.5),.55,.3); cut('crowd',2.,2.2,T('S15',.35),.8,.3,1.08,.6); cut('chatter',.5,1.2,T('S15',.4),.2,.3)
cut('slide',.5,2.5,T('S16',.0),.55,0,1.1); squish('S16',.35,3,.5)
cut('slide',.0,1.0,T('S17',.1),.6,.4,.8); cut('impact',.0,.6,T('S17',1.02),.8,.1,.9,.2); whoo('S17',1.05,.9,.45); whoo('S17',2.1,.5,.4); whoo('S17',2.8,.5,.5)
squish('S17',3.36,4,1.4); cut('gulp',.5,.6,T('S17',3.4),1.0,0,.7,.2); cut('thud',.18,.6,T('S17',3.38),1.1,0,.7,.2); [cut('flop',.0,.2,T('S17',t),.3,p) for t,p in((4.2,.5),(4.7,-.4))]
cut('chew',.6,2.95,T('S18',.15),.9,0,.95,.15); cut('gulp',.5,.7,T('S18',3.18),1.15,0,.75,.2)
[squish('S18',t,i%6,.13,.4*(-1)**i) for i,t in enumerate((.6,1.7,2.7,3.9,4.35))]; cut('creak' if os.path.exists(SRC+'sfx/creak.mp3') else 'scrape',.0,.3,T('S18',2.2),.06,.5,.8)
# ---- smug business jazz: walking bass, snaps, a muted clarinet that is very pleased with itself
def strut(a,b,g=1.,mel=1.,bpm=112.,fo=.05,start=0):
    q=60/bpm; L=b-a; o=np.zeros((int(L*SR)+2*SR,2)); BASS=(38,41,44,45,43,41,40,37, 38,41,44,46,45,43,40,37); CH_=((53,60,64),(53,59,63),(53,60,64),(49,55,59)); M_=[(0,62,.35),(.67,65,.3),(1,68,.6),(2,67,.3),(2.67,65,.3),(3,62,.9),(5.67,60,.3),(6,61,.3),(6.67,62,1.1),(8,69,.35),(8.67,68,.3),(9,67,.5),(10,65,.3),(10.67,62,.3),(11,60,.6),(12.67,57,.3),(13,61,.4),(13.67,62,1.4)]
    for k in range(int(L/q)+1):
        ad(o,bs(BASS[(k+start)%16],.5),k*q,.42)
        if k%2: ad(o,fade(filt(noise(.05),1500,6000)*np.exp(-X(.05)*90),.001,.01),k*q,.30,.2)
        ad(o,fade(filt(noise(.12),6000,14000)*np.exp(-X(.12)*30),.001,.02),k*q,.05,-.3)
        if k%2: ad(o,fade(filt(noise(.08),6000,14000)*np.exp(-X(.08)*40),.001,.02),(k+.67)*q,.04,-.3)
        if k%4 in(1,): [ad(o,pno(m+12,.35),(k+.67)*q+.004*j,.055,.3) for j,m in enumerate(CH_[((k+start)//4)%4])]
    for r in range(int(L/(16*q))+2):
        for p,m,d in M_:
            u=(16*r+p-start)*q
            if 0<=u<L: ad(o,clar(m+12,d*q),u,.13*mel,-.15)
    bake(a,b,o*g,.005,fo)
# ---- the saddest violin in the world
def weepv(a,b,g=1.,up=0,fo=.02):
    L=b-a; o=np.zeros((int(L*SR)+2*SR,2)); q=.62; V_=[(0,81,1.5),(1.5,80,.5),(2,81,1),(3,77,1),(4,76,1.5),(5.5,74,.5),(6,76,2),(8,82,1.5),(9.5,81,.5),(10,79,1),(11,77,1),(12,76,1),(13,73,1),(14,74,2)]; AR=((50,57,62,65),(45,52,57,61),(46,53,58,62),(45,52,57,61))
    for r in range(3):
        for p,m,d in V_:
            u=(16*r+p)*q
            if u<L: n=int(d*q*1.08*SR); t=np.arange(n)/SR; f=hz(m+up)*(1-.05*np.exp(-t*16))*(1+.013*np.sin(2*np.pi*6*t)*np.minimum(1,t*4)); ph=2*np.pi*np.cumsum(f)/SR; ad(o,fade(sum(np.sin(k*ph)/k**1.2 for k in range(1,10)),.05,.08),u,.085,.1)
    for k in range(int(L/(q/2))+1): c=AR[(k//8)%4]; ad(o,pno(c[(0,1,2,3,2,1,2,1)[k%8]]+up,.9),k*q/2,.10,-.2)
    bake(a,b,o*g,.05,fo)
def sting(t,ms=(38,50,56,59,62,68),g=1.):
    for m in ms: put(mu,brass(m,.9)*np.exp(-X(.9)*2.),t,.13*g); put(mu,strg(m+12,1.0,1.,.01)*np.exp(-X(1.)*1.5),t,.05*g)
    put(mu,tom(60,.9,5),t,.7*g)
strut(0,T('S03',.02),.72,1.,112.,.01); stop(T('S03',.0))
put(mu,strg(81,2.6,1.,.8),T('S03',2.4),.030)
weepv(T('S04',.2),T('S06',2.33),.95); strut(T('S06',2.75),T('S07',.0),.7,1.,112.,.02,8)
strut(T('S07',.0),T('S07',3.05),.33,0,112.,.01,0); sting(T('S07',3.08),(38,50,56,62),.55)
weepv(T('S07',4.5),T('S11',.52),1.0,1); strut(T('S11',.72),T('S12',.0),.72,.8,112.,.02,0)
[put(mu,pno(m,2.2),T('S12',.05+.03*i),.09) for i,m in enumerate((50,57,62,66,69))]; [put(mu,pno(m,1.8),T('S12',2.6+.03*i),.08) for i,m in enumerate((45,57,61,64,67))]
sting(T('S13',.80)); put(mu,strg(38,3.2,1.,.6),T('S13',1.8),.05); put(mu,strg(44,2.2,1.,.9),T('S14',.0),.045)
put(mu,strg(74,1.4,1.,1.)*np.linspace(.1,1,int(1.4*SR)),T('S14',.8),.04)
drums(T('S14',2.2),T('S15',0),.85); drums(T('S15',0),T('S16',0),.85,1); drums(T('S16',0),T('S17',1.04),.95,3,0,.01)
# the ham flies
for m in(50,57,62,66,69,74): put(mu,choir(m+0,2.32,.35,.03),T('S17',1.06),.085)
for m,t in((38,1.06),(50,1.06)): put(mu,strg(m,2.3,1.,.3),T('S17',t),.05)
[put(mu,glk(m),T('S17',1.3+.24*i),.05,.3) for i,m in enumerate((74,78,81,86,90,93,98))]
CARD_AT=TOTAL+.35
i=int(TOTAL*SR)
for b_ in(vo,fx,mu): b_[i:]=0
strut(TOTAL+.35,TOTAL+END,.75,1.,112.,.5)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.62*(1-.74*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))

B_=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.62*(1-.74*duck); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=int(T(s['id'],t)*SR); b=a+len(load('vo/'+n)); print(n,'voice over background %.0f dB'%(rms(filt(vo[a:b,0],300,4000))-rms(filt(B_[a:b,0],300,4000))),end='; ')
