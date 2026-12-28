"""mix.py OUT.wav : JOB SECURITY soundtrack. Voices and recorded effects; all the music is made here."""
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
    if n not in S: a=load(('' if 0 else 'sfx/')+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'o4':.5,'d1':.0,'b1':.85,'r3':.8,'c9':.85}.get(n,1.),0)

noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
# ---- the street, all the time
di=sfx('street'); k=int(1.5*SR); lp=di.copy(); lp[:k]*=np.linspace(0,1,k); lp[-k:]*=np.linspace(1,0,k); amb=np.zeros(N+len(di))
for i in range(0,N,len(di)-k): amb[i:i+len(di)]+=lp[:len(amb)-i]
amb=amb[:N]*.07; amb[int(T('S12',0)*SR):]*=.25; amb[int(TOTAL*SR):]=0; put(fx,fade(amb,.3,.05),0)
# the dispatcher comes out of a radio
a=load('vo/d1'); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; a=np.tanh(filt(a,450,2600)*5)*.17; put(vo,fade(a,.005,.05),T('S05',3.05),.95); h=lambda d:filt(noise(d),700,3500)*.5
for t in(.25,2.80,2.98,5.32): put(fx,fade(h(.09),.002,.03),T('S05',t),.22)
put(fx,fade(h(2.3),.02,.05),T('S05',3.0),.018)
def burn(sh,t0,t1,g=.4,pan=0.,o=0.,i=.3,e=.3): put(fx,fade(sfx('fire')[int((o%18)*SR):int((o%18+t1-t0)*SR)],i,e),T(sh,t0),g*2.2,pan)
def flame(sh,t0,t1,g=.8,pan=0.): cut('flamer',.12,min(3.6,t1-t0+.25),T(sh,t0-.03),g,pan,1.,.25); cut('whoosh',.72,.5,T(sh,t0),g*.5,pan,.7,.2)
def hose(sh,t0,t1,g=.6,pan=0.,o=2.): cut('hose',o,t1-t0+.1,T(sh,t0),g,pan,1.,.12)
def fwoomp(sh,t,g=.8): x=X(.9); put(fx,fade(np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x*9))/SR)*np.exp(-x*4.5)+.5*filt(noise(.9),60,900)*np.exp(-x*5),.004,.2),T(sh,t),g)
def hiss(sh,t,d=1.4,g=.45): cut('steam',.2,d,T(sh,t),g,0,1.,.8)
def drops(sh,a,b,n=9,g=.10):
    for t in np.sort(rng.uniform(a,b,n)): x=X(.07); f=rng.uniform(900,1700); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+x*7))/SR)*np.exp(-x*60),.001,.01),T(sh,t),g,rng.uniform(-.3,.3))
def clack(sh,t,g=.25,r=1.8): cut('clang',.2,.18,T(sh,t),g,0,r,.1)
def steps(sh,a,b,p,g=.4):
    t=a; k=0
    while t<b: cut('thud',.18,.16,T(sh,t),g*(1-abs((t-a)/(b-a)-.5)),.2*(-1)**k,1.5+.1*(k%2),.05); t+=p; k+=1
clack('S01',3.2); flame('S01',3.55,4.75,.9); fwoomp('S01',3.8,1.); fwoomp('S01',4.05,.8); burn('S01',3.9,5.6,.6); [cut('pop',4.4,.12,T('S01',3.95+.12*i+.05),.5,(-.5,.5)[i>3],1.+.1*(i%3),.05) for i in range(8)]
burn('S02',0,5.,.5,0,4); burn('S03',0,3.9,.5,.3,9); cut('siren',.5,3.6,T('S02',.0),.10,-.3,1.,1.)
clack('S03',1.2); hose('S03',1.55,3.9,.8,-.2); hose('S03',1.62,3.9,.4,.3,6.); cut('flop',.0,.4,T('S03',1.75),.8,.3,.9,.1); hiss('S03',2.1,1.8,.35)
drops('S04',0,7.6,16); hiss('S04',.0,2.2,.10); burn('S04',0,1.8,.10,0,2,.02,1.)
clack('S05',5.35); flame('S05',5.65,6.95,.9,-.3); fwoomp('S05',5.95,1.); fwoomp('S05',6.2,.8); burn('S05',5.95,8.5,.55,-.1,3)
clack('S06',2.15); flame('S06',2.45,3.2,1.); fwoomp('S06',2.65,.8); burn('S06',2.7,8.6,.5,.2,1); clack('S06',8.05); hose('S06',8.4,9.9,.8); hiss('S06',8.5,1.4,.6)
for i,(a,b) in enumerate(((.3,.85),(2.12,2.65),(3.87,4.5),(7.9,8.5))): flame('S07',a,b,.75+.08*i); fwoomp('S07',a+.12,.5); burn('S07',a+.1,min(8.5,a+1.),.5,.2,i*3,.05,.2)
for i,(a,b) in enumerate(((1.17,1.8),(2.87,3.5),(4.72,5.4))): hose('S07',a,b,.7,0,2+i*2); hiss('S07',a+.1,.9,.45)
drops('S07',5.6,7.8,8)
burn('S08',0,7.,.62,0,5); steps('S08',4.6,7.,.17,.8); burn('S08',5.0,7.0,.5,.3,12,.6,.4)
cut('cricket',.0,1.,T('S09',4.95),.16); clack('S09',2.6,.12)
clack('S10',.7,.4); hose('S10',.8,3.1,1.,-.1); hose('S10',.85,3.1,.7,.2,7.); cut('flop',.0,.4,T('S10',.93),1.,.3,.9,.1); cut('impact',.0,.6,T('S10',.93),.35,.2,1.2,.3)
drops('S11',0,3.1,14,.13); clack('S11',2.75); flame('S11',3.05,3.75,.8); fwoomp('S11',3.2,.7); burn('S11',3.2,7.4,.35,.2,8)
cut('wind',.0,min(6.4,len(sfx('wind'))/SR-.1),T('S12',0),.35,0,1.,1.); burn('S12',0,6.5,.12,0,2); burn('S16',0,1.8,.10,0,2); [cut('wind',1.+q,1.45,T(s,0),.25,0,1.,.05) for q,s in enumerate(('S13','S14','S15'))]
for i,t in enumerate((.75,.95,1.15)): clack('S16',t,.35,1.5+.2*i)
for i,t in enumerate((1.72,1.75,1.78)): flame('S16',t,2.5,.65,(-.4,0,.4)[i])
fwoomp('S16',1.95,1.); fwoomp('S16',2.1,.9); burn('S16',1.95,3.,.6,0,6); burn('S17',0,8.6,.36,0,9,.02,.02)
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
# a breakfast commercial that turns into a chase. Each time he loses a pancake the chase goes up a step
G_=60/172.; GC=[(45,(57,60,64)),(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(40,(56,59,62)),(45,(57,60,64))]
GM=[76,75,76,75,76,71,74,72,69,0,60,64,69,71,0,0, 76,77,76,75,76,72,69,72,71,0,64,68,71,74,72,71, 74,73,74,77,81,77,74,69,72,71,72,76,81,76,72,69, 71,72,74,76,77,76,74,71,69,72,76,81,69,0,69,0]
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
def galop(a,b,g=1.,up=0,start=0,fo=.03):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(2*G_))+1):
        r,c=GC[(k+start)%8]; t=2*G_*k
        for q,m in((0,r),(1,r+7 if k%2 else r-5)): ad(o,brass(m-0+up,.16),t+q*G_,.34)
        for q in(.5,1.5): [ad(o,pizz(m+up,.2),t+q*G_,.13,.3) for m in c]; ad(o,fade(filt(noise(.05),1800,9000)*np.exp(-X(.05)*60),.001,.02),t+q*G_,.16,-.3)
        ad(o,fade(np.sin(2*np.pi*np.cumsum(55+80*np.exp(-X(.12)*40))/SR)*np.exp(-X(.12)*25),.001,.02),t,.5)
    for k in range(int(L/(G_/2))+1):
        m=GM[(k+start*4)%64]
        if m: ad(o,clar(m+up,G_*.42),k*G_/2,.17,-.15); ad(o,glk(m+12+up,.25),k*G_/2,.035,.3)
    bake(a,b,o*g,.005,fo)
def hit(t,ns,g=.07,d=1.2): [put(mu,strg(m,d,1.,.01),t,g) for m in ns]; [put(mu,brass(m,min(d,.8)),t,g*1.2) for m in ns[:3]]
# the march of the brave: brass and a snare drum, in B flat
Q_=60/132.; MC=[(46,(58,62,65)),(46,(58,62,65)),(51,(58,63,67)),(53,(57,60,65)),(46,(58,62,65)),(43,(58,62,67)),(48,(58,60,63)),(53,(57,63,65))]
MM=[(0,65,.75),(.75,65,.25),(1,70,1.5),(2.5,72,.5),(3,74,1),(4,70,1),(5,65,.75),(5.75,65,.25),(6,70,1),(7,74,1),(8,75,1.5),(9.5,74,.5),(10,72,1),(11,70,1),(12,72,2.),(14,65,1),(15,65,.5),(15.5,65,.5),(16,74,1.5),(17.5,75,.5),(18,77,1.5),(19.5,74,.5),(20,70,1.),(21,74,1),(22,79,1.5),(23.5,77,.5),(24,75,1),(25,72,1),(26,70,1),(27,72,1),(28,70,.75),(28.75,72,.25),(29,72,1),(30,69,1),(31,65,1)]
def snare(d=.12): return fade(filt(noise(d),900,8000)*np.exp(-X(d)*32),.001,.03)
def march(a,b,g=1.,start=0,up=0,fo=.04):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*Q_))+1):
        r,c=MC[(k+start)%8]; t=k*4*Q_
        for q in(0,1,2,3): ad(o,brass((r if q%2==0 else r-5)+up-12*(r>50),.3),t+q*Q_,.30); ad(o,fade(np.sin(2*np.pi*np.cumsum(50+60*np.exp(-X(.2)*30))/SR)*np.exp(-X(.2)*16),.001,.02),t+q*Q_,.5 if q%2==0 else .2)
        for q in(1,2.5,3): [ad(o,brass(m+up,.16),t+q*Q_,.09,.3) for m in c]
        for q in(0,1,1.5,1.75,2,3,3.25,3.5,3.75): ad(o,snare(),t+q*Q_,.16 if q in(1,3) else .09,-.3)
    for q,m,d in MM:
        u=(q-4*start)*Q_
        if 0<=u<L: ad(o,brass(m+up,d*Q_*.92),u,.26,-.1); ad(o,brass(m+up-12,d*Q_*.92),u,.10,.1); ad(o,strg(m+12+up,d*Q_*.95,1.,.03),u,.05,.2)
    bake(a,b,o*g,.005,fo)
def whist(t,m,d,g=.10): put(mu,whi(m,d),t,g,-.1); put(mu,whi(m,d)*.35,t+.22,g,.4)
def bell(t,m=50,g=.12): x=X(2.2); put(mu,fade(sum(np.sin(2*np.pi*hz(m)*r*x)*np.exp(-x*(1.2+r))/(1+i) for i,r in enumerate((1,2.02,2.74,4.1,5.4))),.002,.3),t,g)
jingle(T('S01',.0),T('S01',3.52),.95,0,1.,.05); stop(T('S01',3.50))
[put(mu,strg(m,2.3,1.,.8),T('S02',.2),.045) for m in(45,51,57)]; hit(T('S02',2.62),(46,53,58,62,65,70),.05,1.)
march(T('S03',.0),T('S04',.02),1.05,0); hit(T('S04',0),(46,58,62,65,70),.05,.5)
for i,(t,m,d) in enumerate(((0,65,.16),(.17,65,.16),(.34,70,.9))): [put(mu,brass(m+j,d),T('S04',7.14+t),.26) for j in((0,-12) if i<2 else (0,-12,-5,4,-24))]
for q in range(8): put(mu,snare(),T('S04',7.14+.34+.0+.06*q),.12*(1-q/9))
hit(T('S05',8.10),(46,53,58,62,65),.05,.4)
sneak(T('S06',0),T('S06',2.42),.7); galop(T('S06',2.65),T('S06',8.42),.62,0,0); stop(T('S06',8.40))
galop(T('S07',.0),T('S07',5.42),.75,2,2); stop(T('S07',5.40)); hit(T('S07',8.0),(48,55,60,64,67),.06,.45)
galop(T('S08',.0),T('S08',3.80),.66,3,4); [put(mu,choir(m,2.0,.2,.5),T('S08',3.95),.055) for m in(53,58,62,65)]; [put(mu,brass(m,1.8),T('S08',4.0),.05) for m in(46,58,62,65)]; galop(T('S08',5.95),T('S09',.0),.8,3,2)
jingle(T('S09',.0),T('S09',2.12),.8,0,1.,.05); stop(T('S09',2.10)); [put(mu,strg(m,5.9,1.,1.),T('S09',2.4),.022) for m in(38,45,50,51)]
for i in range(6): [put(mu,fade(np.sin(2*np.pi*46*X(.2))*np.exp(-X(.2)*14),.004,.05),T('S09',2.75+.95*i+o_),.45*g_) for o_,g_ in((0,1.),(.24,.6))]
march(T('S10',.42),T('S11',.0),1.1,4,0,.03)
for i,(q,m) in enumerate(((0,60),(.75,60),(1,62),(2,60),(3,65),(4,64))): put(mu,glk(m+24,1.3),T('S11',3.95+q*.44),.09); put(mu,uke(m+12,.5),T('S11',3.95+q*.44),.08)
for t,m,d in((.5,69,.5),(1.0,72,.35),(3.4,69,.5),(3.9,67,.35)): whist(T('S12',t-.2),m,d,.06)
# three guns: tremolo strings, a bell, a whistle
z=T('S13',0); e=T('S16',1.68)
for i in range(int((e-z)/.09)): [put(mu,strg(m,.10,1.,.02),z+.09*i,.018+.022*(i*.09/(e-z))) for m in(50,57,62)]
bell(z+.02); bell(T('S14',0),50); bell(T('S15',0),50); bell(T('S16',0),45,.16)
for i,(t,m,d) in enumerate(((.25,74,.16),(.42,79,.16),(.59,74,.16),(.76,79,.16),(.93,74,.7),(1.75,70,.45),(2.25,72,.45),(2.75,67,1.1))): whist(z+t,m,d,.13)
for i,(t,m,d) in enumerate(((.1,74,.13),(.24,79,.13),(.38,74,.13),(.52,79,.13),(.66,74,.8))): whist(T('S16',t),m+0,d,.13)
# the end card: the end of the march
for i,(t,ns,d) in enumerate(((.02,(65,53,46),.2),(.24,(65,53,46),.2),(.46,(70,62,58,46),.5),(1.1,(69,63,60,41),.25),(1.45,(70,65,62,58,46,34),1.0))): [put(mu,brass(m,d),TOTAL+t,.20) for m in ns]; put(mu,snare(.2),TOTAL+t,.2)
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))
