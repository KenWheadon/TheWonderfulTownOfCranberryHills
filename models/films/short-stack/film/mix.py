"""mix.py OUT.wav : SHORT STACK soundtrack. Voices and recorded effects; all the music is made here."""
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
    if n not in S: a=load(('vo2/' if n in('bees','chew','burp','cement') else 'sfx/')+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo2/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'p10':.75,'p11':.75,'p1':.85,'b4':.9,'p14':.9}.get(n,1.),0)

noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
# ---- the diner
di=sfx('diner'); k=int(1.5*SR); lp=di.copy(); lp[:k]*=np.linspace(0,1,k); lp[-k:]*=np.linspace(1,0,k); amb=np.zeros(N+len(di))
for i in range(0,N,len(di)-k): amb[i:i+len(di)]+=lp[:len(amb)-i]
amb=amb[:N]*.13
def duckamb(a,b,g):
    i,j=int(a*SR),int(b*SR); r=int(.12*SR); amb[i:i+r]*=np.linspace(1,g,r); amb[i+r:j]*=g; m=min(r,len(amb)-j); amb[j:j+m]*=np.linspace(g,1,r)[:m]
duckamb(T('S15',0),T('S16',0),.4); amb[int(TOTAL*SR):]=0; put(fx,fade(amb,.5,.05),0)
def ding(sh,t,f=1760,g=.2,pan=0.,d=1.2): x=X(d); put(fx,fade((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*5),.001,.1),T(sh,t),g,pan)
def clink(sh,t,g=.3,pan=0.,r=1.6): cut('clang',.2,.35,T(sh,t),g,pan,r,.25)
def whoo(sh,t,g=.3,r=1.1): cut('whoosh',.72,.45,T(sh,t),g,0,r,.2)
def squish(sh,t,i=0,g=.6,pan=0.): cut('splurt',(.91,1.17,1.86,2.19,2.83,3.43)[i]-.04,.42,T(sh,t),g,pan,1.,.1)
def boing(sh,t,f=300,g=.2): x=X(.35); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-x*9)*np.sin(2*np.pi*14*x)))/SR)*np.exp(-x*9),.002,.05),T(sh,t),g)
def tick(sh,t,g=.10,pan=0.): put(fx,fade(filt(noise(.03),900,5000)*np.exp(-X(.03)*160),.001,.01),T(sh,t),g,pan)      # eyes moving
def slide(sh,t,d=.3,g=.12): put(fx,fade(filt(noise(d),700,3500),.04,.08),T(sh,t),g)
# ---- effects, shot by shot
def chew(sh,a,b,g=.3,pan=0.,o=0.): cut('chew',o%4,b-a,T(sh,a),g,pan,1.,.15)
def stab(sh,t,pan=0.,i=0): whoo(sh,t-.30,.40,1.4); squish(sh,t,i,.8,pan); clink(sh,t+.01,.22,pan,1.9); cut('yank',.0,.25,T(sh,t+.12),.25,pan,1.2)
def steps(sh,a,b,p,g=.4):
    t=a; k=0
    while t<b: cut('thud',.18,.16,T(sh,t),g,.2*(-1)**k,1.5+.1*(k%2),.05); t+=p; k+=1
def yankd(sh,t,pan=0.): cut('pop',4.4,.12,T(sh,t+.08),.6,pan,.8,.05); squish(sh,t+.05,2,.8,pan); cut('thud',.18,.4,T(sh,t+.19),.7,0,.9); boing(sh,t+.19,170,.25)
def slap(sh,t,pan=0.): cut('flop',.0,.4,T(sh,t),.8,pan,1.,.1); squish(sh,t,3,.6,pan)
clink('S01',.3,.15,.2,2.2); cut('gulp',.0,.5,T('S01',.55),.15); chew('S01',.95,4.95,.45,-.4)
chew('S02',.0,.5,.4,-.4,1); stab('S02',2.45,-.4,0); chew('S02',3.2,5.0,.22,-.4,2); stab('S02',5.05,.4,1)
steps('S03',0,5.2,.1875,.45); 
for i in range(26): steps('S03',.1+.2*i,.12+.2*i,1,.10)
for a,b in((.45,2.7),(1.05,3.1)): cut('splurt',.91,.42,T('S04',a),.5,0,.9); [cut('splurt',(.91,1.17,1.86)[i%3],.36,T('S04',a+.36*i),.38,0,.75+.1*(i%3),.1) for i in range(int((b-a)/.36))]
tick('S05',.25,.15); chew('S05',1.95,2.3,.2,-.3)
stab('S06',.50,-.4,2); stab('S06',.62,.2,3); stab('S06',1.40,.4,4); yankd('S06',1.42,.4); stab('S06',2.7,-.4,1); chew('S06',2.9,4.2,.3,0,3)
slap('S07',.35,-.2); slap('S07',1.0,.3); stab('S07',2.75,.4,5); chew('S07',3.0,3.4,.3,.4)
whoo('S08',.3,.5,1.); cut('pop',4.4,.12,T('S08',.55),.8,0,.55,.05); cut('impact',.0,.5,T('S08',.55),.5,0,1.3,.2); squish('S08',.56,4,.7); stab('S08',2.90,.4,0); yankd('S08',2.92,.4); chew('S08',4.95,5.6,.25,.4)
cut('cement',.0,2.6,T('S09',.92),1.); [cut('thud',.18,.25,T('S09',1.12+.13*i),.35,0,.8) for i in range(6)]; whoo('S09',.6,.4,.8); stab('S09',3.15,.4,1); cut('bigcrunch',.0,.8,T('S09',3.72),.9,.4,1.,.2); cut('crunch',1.14,.32,T('S09',4.82),.6,.4,1.,.08); cut('crunch',1.14,.32,T('S09',5.08),.5,.4,.9,.08)
cut('bees',2.,5.4,T('S10',0),.75,0,1.,.2); steps('S10',0,5.4,.352,.45); stab('S10',4.25,.4,2); stab('S10',4.30,-.4,3); stab('S10',4.40,-.1,4); yankd('S10',4.42,-.2)
cut('bees',9.,2.2,T('S11',0),.25,0,1.,1.); cut('scrape',.0,.5,T('S11',1.55),.5,-.4,1.2,.1); cut('clang',.2,.9,T('S11',2.0),.6,-.2,.8,.4); yankd('S11',2.02,-.2); cut('impact',.0,1.,T('S11',2.05),.6,0,1.,.4); whoo('S11',2.2,.6,.8); cut('thud',.18,.4,T('S11',2.95),.5,-.2,.8)
for i in range(12): cut('clang',.2,.6,T('S12',.1+3.6*(i/12)**.8),.09,rng.uniform(-.7,.7),rng.uniform(1.3,2.3),.4)
cut('slither',.0,1.1,T('S13',.12),.12) ; cut('tongue',.0,.35,T('S13',1.27),.35,0,1.,.1)
for i in range(16): squish('S14',.05+.35*i,i%6,.38,.3*(-1)**i)
chew('S14',.0,5.6,.55,0)
cut('cricket',.0,1.,T('S15',.02),.22)
x=X(.55); put(fx,fade(np.sin(2*np.pi*np.cumsum(180+1500*(x/.55)**2.2)/SR)*(x/.55),.02,.02),T('S16',.50),.28); cut('yank',.0,.4,T('S16',.60),.5); cut('pop',4.4,.12,T('S16',1.04),1.,0,1.3,.05); squish('S16',.62,2,.8)
cut('flop',.0,.3,T('S16',1.12),.5,0,1.1); clink('S16',2.0,.25,.4,1.5); clink('S16',2.12,.12,.4,1.8)
cut('burp',.0,1.,T('S16',3.45),.42)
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
jingle(T('S01',.0),T('S01',1.28),1.,0,1.,.15); stop(T('S01',1.29))
put(mu,strg(45,1.8,1.,.8),T('S02',.6),.05); put(mu,strg(51,1.8,1.,.8),T('S02',.6),.045)
[put(mu,strg(m,1.,1.,.01),T('S02',5.05),.07) for m in(50,56,62,65,74,80)]
galop(T('S03',.0),T('S04',3.6),.95,0,0); stop(T('S04',3.55))
galop(T('S06',.50),T('S06',1.40),.9,0,2); galop(T('S06',1.95),T('S07',2.72),.85,1,0); galop(T('S08',.0),T('S08',2.90),.9,2,2); stop(T('S08',2.92))
galop(T('S09',.0),T('S09',3.10),.9,3,0); galop(T('S10',.0),T('S10',4.40),.95,4,4); stop(T('S10',4.43))
[put(mu,glk(m,1.2),T('S11',.1+.18*i),.09) for i,m in enumerate((84,88,91,96))]; galop(T('S11',2.05),T('S11',4.2),1.,5,0)
for i in range(24): put(mu,strg(40+(i//6)+(i%2),.17,1.,.02),T('S12',.05+.155*i),.045+.004*i)
[put(mu,strg(m,3.2,1.,1.2),T('S13',.0),.02) for m in(45,57,60,64)]
for t,d,ns in((3.95,1.0,(50,57,62,66,69)),(4.95,1.7,(55,59,62,67,71,74,79))): [put(mu,choir(m,d*1.1,.15,.35),T('S13',t),.10,(-.4,-.2,0,.2,.4,.1,-.1)[i]) for i,m in enumerate(ns)]; [put(mu,strg(m,d*1.1,1.,.08),T('S13',t),.028) for m in ns]
galop(T('S14',.0),T('S14',5.70),1.,7,0); stop(T('S14',5.66))
# the end card: two notes
for t,m in((.35,48),(.35,60),(.35,64),(.80,43),(.80,59),(.80,67),(1.25,36),(1.25,60),(1.25,72)): put(mu,pizz(m,.5)+.4*pno(m,.5)[:int(.5*SR)],TOTAL+t,.20)
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))
