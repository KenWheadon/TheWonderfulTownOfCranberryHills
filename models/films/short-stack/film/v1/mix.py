"""mix.py OUT.wav : SHORT STACK soundtrack. Voices and recorded effects; all the music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; END=3.4; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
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
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'j11':.8,'m8':.8,'g9':.8,'d7':.8,'g8':1.1}.get(n,1.),{'g':-.12,'m':-.04,'j':.04,'d':.12,'f':-.1,'t':.12}.get(n[0],0))

noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
# ---- the diner
di=sfx('diner'); k=int(1.5*SR); lp=di.copy(); lp[:k]*=np.linspace(0,1,k); lp[-k:]*=np.linspace(1,0,k); amb=np.zeros(N+len(di))
for i in range(0,N,len(di)-k): amb[i:i+len(di)]+=lp[:len(amb)-i]
amb=amb[:N]*.13
def duckamb(a,b,g):
    i,j=int(a*SR),int(b*SR); r=int(.12*SR); amb[i:i+r]*=np.linspace(1,g,r); amb[i+r:j]*=g; m=min(r,len(amb)-j); amb[j:j+m]*=np.linspace(g,1,r)[:m]
duckamb(T('S20',0),T('S23',.8),.35); duckamb(T('S23',.8),T('S24',0),.25); duckamb(T('S26',.9),T('S28',1.6),.0); duckamb(T('S28',1.6),T('S32',.0),.12); amb[int(TOTAL*SR):]=0
put(fx,fade(amb,.5,.05),0)
def ding(sh,t,f=1760,g=.2,pan=0.,d=1.2): x=X(d); put(fx,fade((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*5),.001,.1),T(sh,t),g,pan)
def clink(sh,t,g=.3,pan=0.,r=1.6): cut('clang',.2,.35,T(sh,t),g,pan,r,.25)
def whoo(sh,t,g=.3,r=1.1): cut('whoosh',.72,.45,T(sh,t),g,0,r,.2)
def squish(sh,t,i=0,g=.6,pan=0.): cut('splurt',(.91,1.17,1.86,2.19,2.83,3.43)[i]-.04,.42,T(sh,t),g,pan,1.,.1)
def boing(sh,t,f=300,g=.2): x=X(.35); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-x*9)*np.sin(2*np.pi*14*x)))/SR)*np.exp(-x*9),.002,.05),T(sh,t),g)
def tick(sh,t,g=.10,pan=0.): put(fx,fade(filt(noise(.03),900,5000)*np.exp(-X(.03)*160),.001,.01),T(sh,t),g,pan)      # eyes moving
def slide(sh,t,d=.3,g=.12): put(fx,fade(filt(noise(d),700,3500),.04,.08),T(sh,t),g)
# ---- effects, shot by shot
for i,t in enumerate((3.76,3.88,4.00,4.12)): boing('S01',t,260+70*i,.07)
clink('S02',.3,.25); clink('S02',2.2,.22,.3,1.9)
tick('S03',1.0); tick('S03',5.9)
whoo('S04',4.16,.55,1.5); cut('impact',.0,.4,T('S04',4.35),.35,0,1.6,.2); squish('S04',4.36,2,.5); clink('S04',4.37,.30); whoo('S04',4.75,.5,.9)
for t in(.0,.34,.66): cut('crunch',1.14,.32,T('S05',.02+t),.55,-.2,1.05,.08)
cut('gulp',.0,.8,T('S05',.95),.35,-.2)
hp=(.29,.62,.93,1.31,1.85,2.25,2.61)
for i in range(9): cut('scoot',hp[i%7]-.03,.16,T('S05',2.95+.165*(i+.9)),.75,-.1-.08*i,1.05,.05); clink('S05',2.95+.165*(i+.95),.12,-.1-.08*i,2.1)
whoo('S06',.0,.55,1.4); cut('thud',.18,.4,T('S06',.13),.8,0,1.2); cut('twang',.0,1.7,T('S06',.15),.65,0,1.,.5)
for i in range(3): cut('scoot',hp[i]-.03,.16,T('S07',.0+.16*i),.45*(1-.25*i),-.3+.15*i,1.05,.05)
tick('S07',.62); tick('S07',1.32); ding('S08',2.75,2093,.10)
squish('S09',.32,0,.95); squish('S09',.46,1,.8,.2); cut('gulp',.0,.4,T('S09',.9),.12)
clink('S10',.2,.2); clink('S10',2.1,.3,.2,1.9)
cut('thud',.18,.3,T('S11',.02),.5,0,1.3); squish('S11',.03,4,.35); squish('S11',3.35,3,.35); ding('S11',.05,1568,.06)
cut('pop',4.4,.12,T('S12',2.55),.5,0,1.6,.05); put(fx,fade(filt(noise(.09),1500,9000),.002,.05),T('S12',2.55),.18); x=X(.5); put(fx,fade(np.sin(2*np.pi*np.cumsum(2500+5000*x)/SR)*x,.05,.1),T('S12',2.58),.05)
cut('thud',.18,.3,T('S13',.02),.45,0,1.4); put(fx,fade(filt(noise(2.7),2500,9000)*np.linspace(.2,1,int(2.7*SR)),.1,.2),T('S13',.3),.055)
for i in range(24): tick('S13',.5+.105*i,.06,rng.uniform(-.5,.5))
clink('S14',.05,.28,-.2); clink('S14',.12,.28,.2,1.8); clink('S14',2.05,.3,0,2.)
squish('S15',.02,2,.7); squish('S15',.16,5,.5); ding('S15',2.0,2637,.14); ding('S15',2.1,3520,.10)
clink('S16',.02,.2,-.2,2.)
cut('thud',.18,.45,T('S17',.02),.6,0,.8,.3); cut('rustle',.8,.4,T('S17',.03),.12)
clink('S18',.1,.2,-.3); clink('S18',.3,.2,.3,1.8)
for i in range(14): t=.05+4.1*(i/14)**.8; cut('clang',.2,.8,T('S19',t),.10+.10*i/14,rng.uniform(-.8,.8),rng.uniform(1.1,2.2),.5)
for i in range(7): put(fx,fade(np.sin(2*np.pi*(2200+260*i)*X(1.6))*np.exp(-X(1.6)*3),.02,.3),T('S19',.4+.5*i),.016,rng.uniform(-.8,.8))
for i in range(4): tick('S22',.35+.25*i,.16,.12-.08*i)
slide('S23',.15,.35,.2); whoo('S23',.52,.5,1.2); cut('impact',.0,1.,T('S23',.80),.75,.2,1.,.4); clink('S23',.83,.5,.2,1.); clink('S23',.88,.35,.3,1.4)
cut('whoosh',.68,.6,T('S23',.95),.6,0,.5,.3)
rs=speed(sfx('raisins')[int(1.0*SR):int(1.78*SR)],.36); put(fx,fade(rs,.05,.3),T('S23',1.95),.50); cut('raisins',1.04,.7,T('S23',3.0),.30,.1,.6,.2)
cut('thud',.18,.3,T('S23',4.72),.4,.2,1.4)
for i,t in enumerate((.1,.24,4.0)): tick('S24',t,.12)
slide('S24',4.75,.3,.10); whoo('S25',.18,.35,1.3)
for t0,p,r in((.0,-.4,1.),(.22,.4,1.2),(.42,.4,1.1)):
    for k,(d,g) in enumerate(((.247,.75),(.45,.4),(.60,.22),(.70,.12))): cut('clang',.2,.9-.15*k,T('S26',t0+d),g,p,r*(1+.12*k),.5)
cut('bell',.45,1.6,T('S26',.95),.40,.6,o=.7); cut('bell',.45,1.0,T('S26',1.35),.22,.6,1.03,o=.6)
cut('cricket',.0,1.3,T('S26',2.05),.35,.3,o=.2); tick('S26',1.75,.14); tick('S26',2.7,.14)
cut('cricket',.0,.9,T('S27',5.55),.20,.3,o=.2)
slide('S28',.5,.8,.06); clink('S28',1.35,.35,.3,1.9); boing('S28',2.05,420,.12)
cut('gulp',.0,.8,T('S29',2.0),.40)
for t in(.02,): squish('S30',t,3,.25)
cut('gulp',.0,.6,T('S30',2.02),.22,.1)
for i in range(5): put(fx,fade(filt(noise(.09),250,2200),.01,.05),T('S30',.80+.24*i),.14,.1)
clink('S30',4.95,.3)
tick('S31',4.45,.16); tick('S31',5.1,.16); tick('S31',6.5,.2)
for t,p in((.75,-.4),(1.10,.5),(1.45,.2)): whoo('S32',t-.35,.25,1.3); clink('S32',t,.45,p,1.7)
cut('impact',.0,1.,T('S33',.0),.6,0,.8,.5); whoo('S33',.0,.6,1.)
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
# sneaking about: plucked strings and a clarinet
E=60/112.; SB=[(38,45),(38,44),(36,43),(33,40)]; SM=[(0,62),(.5,65),(1,69),(1.5,68),(2,69),(3,65),(4,62),(4.5,64),(5,65),(5.5,64),(6,61),(8,60),(8.5,64),(9,67),(9.5,66),(10,67),(11,64),(12,57),(12.5,61),(13,64),(13.5,67),(14,70),(15,69)]
def sneak(a,b,g=1.,start=0,up=0,fo=.06):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*E))+1):
        t=k*4*E; r,f=SB[(k+start)%4]
        for q,m in((0,r),(1,f),(2,r),(3,f)): ad(o,pizz(m+up+12*0,.6),t+q*E,.42)
        for q in(1.5,3.5): ad(o,pizz(r+24+up,.3),t+q*E,.12,.3); ad(o,pizz(r+27+up,.3),t+q*E,.12,.3)
    for k in range(int(L/(16*E))+2):
        for q,m in SM:
            u=(16*k+q-4*start)*E
            if 0<=u<L: ad(o,clar(m+up,E*.38),u,.10,-.2); ad(o,pizz(m+12+up,.3),u,.05,.2)
    bake(a,b,o*g,.01,fo)
jingle(T('S01',.15),T('S02',2.2),1.,0,1.,.3,.4); sneak(T('S03',.0),T('S03',2.7),.6,0); jingle(T('S03',3.0),T('S03',5.45),.55,0,.8); stop(T('S03',5.5))
jingle(T('S04',.05),T('S04',4.34),.95,0); stop(T('S04',4.36))
for i in range(6): put(mu,strg(50+i%2,.13,1.,.02),T('S05',.0+.165*i+2.95),.08)
sneak(T('S05',2.95),T('S06',.05),.9,2,2)
sneak(T('S07',.15),T('S09',.28),.60,0); 
def tada(t,g=.09): [put(mu,pno(m,1.1),t+.02*i,g) for i,m in enumerate((60,64,67,72,76))]
jingle(T('S10',.15),T('S10',2.7),.8,0); sneak(T('S11',0),T('S12',.0),.55,0,1); jingle(T('S12',.0),T('S12',2.55),.8,1); sneak(T('S13',.0),T('S14',0),.75,2,3); jingle(T('S14',.0),T('S14',2.6),.8,2)
sneak(T('S15',.0),T('S15',1.95),.65,0,4); jingle(T('S16',.0),T('S16',2.1),.85,0); sneak(T('S17',.0),T('S17',1.05),.6,0,5); [put(mu,choir(m,2.7,.5,.3),T('S18',.15),.07) for m in(60,64,67,72)]
# the ring of forks
for i in range(27): put(mu,strg(40+(i//6)+(i%2),.17,1.,.02),T('S19',.10+.155*i),.10+.006*i)
put(mu,strg(76,4.2,1.,2.5),T('S19',.1),.04); put(mu,strg(77,4.2,1.,2.5),T('S19',.1),.04)
# sorry, guys
PH=[(.2,(45,57,60,64)),(2.2,(41,57,60,65)),(4.2,(48,55,60,64)),(6.2,(43,55,59,62)),(8.2,(45,57,60,64)),(10.2,(41,53,57,60))]
for t,c in PH: [put(mu,pno(m,2.6),T('S20',t+.09*i),.085,.1) for i,m in enumerate(c)]; [put(mu,strg(m,2.1,1.,.6),T('S20',t),.016) for m in c[1:]]
for t,m in((1.2,76),(1.7,74),(2.2,72),(3.2,69),(4.2,67),(5.2,72),(6.2,71),(7.2,74),(8.2,76),(9.2,72),(10.2,69),(11.2,67)): put(mu,pno(m,1.8),T('S20',t),.085,-.1)
# what is in that box
for i in range(4): put(mu,pizz((50,53,57,61)[i],.7),T('S22',.33+.25*i),.30)
for m,g in((50,.05),(57,.045),(62,.04),(66,.03)): put(mu,strg(m,5.6-1.2,1.,2.),T('S22',1.5),g)
put(mu,glk(90,1.5),T('S22',3.0),.06); put(mu,glk(97,1.5),T('S22',3.12),.05)
# raisins: the heavens open
q=.0
for t,d,ns in((.95,1.05,(50,57,62,66,69)),(1.95,1.05,(55,59,62,67,71)),(2.95,.80,(57,61,64,69,73)),(3.70,1.75,(50,57,62,66,69,74,78))):
    [put(mu,choir(m+0,d*1.12,.12,.35),T('S23',t),.115,(-.4,-.2,0,.2,.4,.1,-.1)[i]) for i,m in enumerate(ns)]; [put(mu,strg(m,d*1.1,1.,.08),T('S23',t),.030) for m in ns]; x=X(1.2); put(mu,np.sin(2*np.pi*np.cumsum(62+50*np.exp(-x*18))/SR)*np.exp(-x*4),T('S23',t),.45)
for i in range(16): put(mu,glk((86,90,93,98)[i%4]+12*(i//12),.8),T('S23',1.05+.17*i),.030,.4-.05*i)
# a closer look
for m in(57,58): put(mu,strg(m,3.2,1.,1.5),T('S24',2.7),.045)
jingle(T('S24',.05),T('S24',2.05),.7,0); stop(T('S24',2.08))
put(mu,strg(45,.5,1.,.02),T('S25',.05),.12); put(mu,strg(51,.5,1.,.02),T('S25',.05),.12)
# it is perfect
for t,c in((6.35,(48,60,64,67,72)),(7.5,(53,60,65,69,72))): [put(mu,strg(m,1.35,1.,.4),T('S27',t),.032) for m in c]; [put(mu,pno(m,1.6),T('S27',t+.06*i),.07) for i,m in enumerate(c)]
jingle(T('S28',.0),T('S28',1.45),.55,0,1.,.1); stop(T('S28',1.46))
[put(mu,strg(m,1.6,1.,.05),T('S28',2.1),.05) for m in(40,46,52)]; [put(mu,strg(m,2.6,1.,.8),T('S29',.0),.026) for m in(40,46,52,58)]
for t,m in((3.3,72),(3.55,71),(3.8,72)): put(mu,pizz(m,.4),T('S30',t),.10)
put(mu,pizz(48,.6),T('S30',4.3),.25)
jingle(T('S31',.35),T('S31',4.1),.6,0,1.,.05); stop(T('S31',4.12))
for i in range(5): put(mu,pizz(38,.6),T('S31',5.0+.5*i),.20+.05*i)
for i in range(24): put(mu,strg(38+(i%2)+i//8,.17,1.,.02),T('S32',.05+.155*i),.075+.008*i)
[put(mu,strg(m,1.4,1.,.01),T('S33',.0),.07) for m in(50,56,62,65,74,80)]
# end card: the commercial signs off
for t,m in((.45,79),(.45+B*.5,76),(.45+B,79),(.45+B*1.5,84)): put(mu,glk(m,1.4),TOTAL+t,.14); put(mu,whi(m-0,B*.48 if t<1.1 else .7),TOTAL+t,.08)
for i,m in enumerate((48,60,64,67,72)): put(mu,uke(m,.8)+pno(m,1.5)[:int(.8*SR)]*.5,TOTAL+.45+B*1.5+.012*i,.13)
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))
