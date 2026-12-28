"""mix.py OUT.wav : WELL, WELL, WELL soundtrack. Voices and recorded effects; all the music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; END=3.0; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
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

noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
def echo(a,g=.34,d=.085,n=5):
    """the voice at the bottom of a well"""
    k=int(d*SR); o=np.zeros(len(a)+k*(n+1)); o[:len(a)]+=a
    for i in range(1,n+1): o[k*i:k*i+len(a)]+=filt(a,150,3600-450*i)*g**(.55*i+.45)*(1 if i%2 else .8)
    return o
MUF=('p7','p9','p12','p17'); IN=('p8','p10','p11','p13','p14')
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; g={'c1':.9,'c2':.9,'p14':.75,'p16':.75}.get(n,1.)
        if n in MUF: a=filt(echo(a,.5),180,950); a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.15
        elif n in IN: a=echo(a)
        put(vo,fade(a,.005,.05),T(s['id'],t),g,{'c':.15}.get(n[0],-.1) if s['id'] in('S18','S04','S02','S08') else 0)
D={s['id']:s['s'] for s in SHOTS}
OUTS=[k for k in D if k not in('S05','S07','S09','S11','S13','S15')]
bi=sfx('birds')
for i,k in enumerate(OUTS): g=.10 if k not in('S16','S17','S18','S19','S20') else .03; put(fx,fade(bi[int((i*1.3%12)*SR):int((i*1.3%12+D[k])*SR)],.05,.05),T(k,0),g)
for k in('S07','S09','S11','S13','S15'): put(fx,fade(filt(noise(D[k]),40,260),.05,.05),T(k,0),.035); [put(fx,fade(np.sin(2*np.pi*np.cumsum(1500-600*X(.09)/.09)/SR)*np.exp(-X(.09)*45),.001,.02),T(k,t),.10,p) for t,p in((.6,.4),(1.9,-.5),(3.1,.2)) if t<D[k]-.3]
def whoo(sh,t,g=.3,r=1.1): cut('whoosh',.72,.45,T(sh,t),g,0,r,.2)
def crunch(sh,t,g=.35,pan=.2): cut('crunch',1.14,.32,T(sh,t),g,pan,1.05,.08)
def boing(sh,t,f=300,g=.2,d=.45): x=X(d); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-x*7)*np.sin(2*np.pi*13*x)))/SR)*np.exp(-x*7),.002,.05),T(sh,t),g)
def steps(sh,a,b,p,g=.3):
    t=a; k=0
    while t<b: cut('thud',.18,.16,T(sh,t),g,.1*(-1)**k,1.5+.1*(k%3),.05); t+=p; k+=1
def thunk(sh,t): cut('corkin',.70,.9,T(sh,t),1.1,0,1.,.3); cut('thud',.18,.5,T(sh,t),.9,0,.6,.2); boing(sh,t+.05,140,.25,.7)
def ding(t,f=1900,g=.3,pan=0.): x=X(1.); put(fx,fade((np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*6),.001,.1),t,g,pan)
def flap(sh,t,g=.35,pan=0.): cut('rustle',.3,.35,T(sh,t),g,pan,1.3,.1)
def drip(t,g=.3): put(fx,fade(np.sin(2*np.pi*np.cumsum(900+900*X(.07)/.07)/SR)*np.exp(-X(.07)*40),.001,.02),t,g)
# 1, 2
cut('rattle',.2,2.9,T('S01',.45),.35,-.1); cut('pipeburp',.6,.9,T('S01',3.05),.7,0,1.5); cut('poof',.0,1.,T('S01',3.42),.7,0,1.2,.4); 
cut('tap',.0,.0+.3,T('S01',2.0),.2); cut('scrape',.2,.5,T('S02',.35),.28,.1,1.5); crunch('S02',1.98,.6); cut('chew',1.1,1.0,T('S02',2.05),.0); crunch('S02',4.25,.35); whoo('S02',4.95,.4)
# 3
cut('chain',.0,3.,T('S03',0),.45); cut('chain',.0,1.6,T('S03',3.0),.45); whoo('S03',.0,.4,.8); crunch('S03',1.15); crunch('S03',2.55); crunch('S03',4.2,.25); ding(T('S03',.12),1900,.12); ding(T('S03',.28),1900,.12)
# 4
for i in range(12): cut('rattle',.3+.1*(i%4),.2,T('S04',.15+.278*i),.32,-.2,.8,.06); cut('clang',.2,.25,T('S04',.2+.278*i),.07,-.2,1.5,.15)
cut('pipeburp',.2,3.2,T('S04',3.55),1.,-.2,1.1,.5); cut('poof',.0,1.,T('S04',4.5),.7,-.2,1.,.4); crunch('S04',1.75,.3); crunch('S04',4.1,.0); cut('rattle',.2,1.2,T('S04',3.9),.3,-.2,1.4)
# 5, 6
crunch('S05',.1,.4); whoo('S05',1.55,.2,1.5); [drip(T('S05',2.62),.18)]; steps('S06',.05,.72,.105,.55); whoo('S06',.75,.6,.9); thunk('S06',1.22); steps('S06',1.5,3.6,.33,.12); crunch('S06',2.55,.4,.4)
# 7
whoo('S07',.25,.35,.55); cut('slither',.0,1.1,T('S07',.3),.25)
# 8
for t in(.05,5.05): crunch('S08',t,.45,.3)
crunch('S08',9.98,.6,.3); [boing('S08',9.05+.22*i,420+40*(i%2),.07,.25) for i in range(4)]; steps('S08',4.6,6.3,.3,.15)
# 10
whoo('S10',.25,.35,.8); whoo('S10',.85,.7,1.); cut('shovelbutt',.24,1.6,T('S10',1.15),1.5,0,1.,.5); cut('impact',.0,.6,T('S10',1.15),.6,0,1.3,.2); cut('flop',2.0,.4,T('S10',1.16),.8); boing('S10',1.2,110,.5,1.3); crunch('S10',2.2,.3,.3)
for i,(f,d) in enumerate(((196,1.),(523,.7),(784,.5))): x=X(1.6); put(fx,fade(np.sin(2*np.pi*f*x*(1+.002*np.sin(2*np.pi*7*x)))*np.exp(-x*2.6)*d,.001,.1),T('S10',1.15),.16)
cut('impact',.0,.9,T('S11',.0),.5,0,.8,.4); cut('avalanche',.5,.9,T('S11',.02),.35)
# 12
cut('flop',2.0,.35,T('S12',.22),.7,0,1.2); st=filt(sfx('stretch')[:int(4.15*SR)],80,9000); st=st/(abs(st).max()+1e-9); put(fx,fade(speed(st,4.15/1.95),.05,.05),T('S12',.35),.65); x=X(1.95); put(fx,fade(np.sin(2*np.pi*np.cumsum(110+420*(x/1.95)**2+14*np.sin(2*np.pi*9*x))/SR)*(.3+.7*x/1.95),.05,.02),T('S12',.32),.10); cut('stretch',4.22,.5,T('S12',2.25),1.3); cut('pop',4.4,.3,T('S12',2.25),1.2,0,.8); boing('S12',2.32,130,.5,1.2); cut('flop',2.0,.35,T('S12',2.45),.5)
# 14, 15
cut('chain',.0,2.9,T('S14',0),.5); steps('S14',.2,.21,1); ding(T('S15',.30),1900,.16); ding(T('S15',.48),1900,.16)
crash=filt(sfx('crash')[int(.72*SR):int(1.9*SR)],60,2600); put(fx,fade(crash,.002,.3),T('S15',3.22),1.3); cut('impact',.0,.8,T('S15',3.24),.8)
# 16
wh=X(1.4); put(fx,fade(np.abs(np.sin(2*np.pi*(9*wh-2.6*wh**2)))*filt(noise(1.4),1500,6000)*.5,.01,.3),T('S16',.0),.18,.5); cut('rumble',.7,2.35,T('S16',.45),1.2,0,1.,.05); cut('pipeburp',.2,1.7,T('S16',1.05),.55,0,.7); cut('impact',.0,1.2,T('S16',2.75),1.,0,.8,.4); cut('stretch',4.22,.5,T('S16',2.75),1.2,0,.7); cut('geyser',.4,1.55,T('S16',2.75),1.2,0,1.,.02); cut('geyser',2.0,3.7,T('S17',0),.45,0,1.,.05); cut('geyser',2.2,7.3,T('S18',0),.28,0,1.,.05); cut('geyser',4.0,2.7,T('S19',0),.22,0,1.,.05); cut('geyser',2.0,1.66,T('S20',0),.6,0,1.,.05)
[flap('S16',2.9+.12*i,.3,(-1)**i*.5) for i in range(11)]; [flap('S17',.05+.31*i,.22,(-1)**i*.6) for i in range(11)]; cut('flop',2.0,.3,T('S17',.75),.6); cut('rustle',.3,.5,T('S17',.75),.6); crunch('S17',3.45,.0)
x=X(.42); put(fx,fade(np.sin(2*np.pi*np.cumsum(1500-1000*x/.42)/SR),.05,.02),T('S18',0),.10,-.2); cut('impact',.0,.7,T('S18',.42),.9,-.2); cut('flop',2.0,.4,T('S18',.43),.8,-.2); boing('S18',.5,150,.25,.6)
[cut('rustle',.3,.2,T('S18',.98+.32*i),.25,0,1.2,.08) for i in range(7)]; crunch('S18',3.42,.4,.2)
# 20
steps('S20',.0,1.1,.105,.6); whoo('S20',1.12,.6,.9); thunk('S20',1.62); cut('powerdown',.0,.6,T('S20',1.62),.15); [drip(T('S20',2.02),.35)]; crunch('S20',3.45,.0)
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

S0=T('S01',0)
for i,(m,q) in enumerate(((52,.0),(59,.5),(64,1.),(63,1.5),(59,2.),(52,2.5))): put(mu,pizz(m,.8),S0+.1+q*.9,.22)
[put(mu,strg(m,.9,1.,.01),T('S01',4.1),.05) for m in(52,58,64,70)]
[put(mu,pizz(m,.4),T('S02',2.0+.28*i),.14) for i,m in enumerate((64,67,64,61,64,59))]
[put(mu,brass(m,.30),T('S02',t),.16) for t in(5.12,5.80,6.42) for m in(45,57,60,64)]
galop(T('S02',6.75),T('S03',3.0),.95,0,0); stop(T('S03',2.97))
sneak(T('S04',.0),T('S04',3.5),1.,0,0,.1); [put(mu,strg(38+i%2,.16,1.,.02),T('S04',3.7+.16*i),.04) for i in range(5)]; sneak(T('S04',6.95),T('S05',1.55),1.,2,0,.05)
galop(T('S05',1.68),T('S06',1.20),1.,2,0); stop(T('S06',1.20))
[put(mu,strg(m,5.,1.,1.),T('S07',.1),.045) for m in(38,45,51)]; [put(mu,strg(38+(i%2),.22,1.,.02),T('S07',2.9+.22*i),.03+.002*i) for i in range(10)]
sneak(T('S08',.0),T('S08',9.6),.85,0,-2,.1)
[put(mu,strg(m,1.2,1.,.01),T('S09',.05),.05) for m in(48,54,60,66)]
for i in range(24): put(mu,strg(40+i*.75,.09,1.,.01),T('S09',2.1)+.092*i,.035+.0022*i)
galop(T('S11',2.35),T('S11',4.86),.75,3,4)
for i in range(22): put(mu,strg(45+i*.8,.10,1.,.01),T('S12',.35+.086*i),.03+.002*i)
[put(mu,choir(m,1.5,.03,.5),T('S13',1.15),.10,p) for m,p in((41,-.3),(48,.3),(53,0),(56,.2),(60,-.2))]; [put(mu,brass(m,1.),T('S13',1.15),.15) for m in(29,41,53,56)]
galop(T('S14',.0),T('S14',2.88),1.05,5,0)
[put(mu,strg(33+(i%2),.17,1.,.02),T('S16',.9+.155*i),.03+.006*i) for i in range(12)]
for t,d,ns in((2.75,1.5,(48,55,60,64,67,72,76)),): [put(mu,choir(m,d,.02,.3),T('S16',t),.10,(-.4,-.2,0,.2,.4,.1,-.1)[i]) for i,m in enumerate(ns)]; [put(mu,brass(m,d),T('S16',t),.12) for m in ns[:5]]
jingle(T('S17',.0),T('S18',.42),.8,1,1.,.05); stop(T('S18',.42))
[put(mu,pizz(m,.5),T('S18',3.4+q),.12) for m,q in((48,0),(55,.55),(48,3.2))]
[put(mu,strg(m,2.4,1.,.5),T('S19',.2),.04) for m in(45,52,57,60)]; put(mu,glk(76,1.5),T('S19',1.75),.08); put(mu,glk(72,1.5),T('S19',2.1),.08)
galop(T('S20',.0),T('S20',1.60),1.1,7,0)
for t,m in((.35,48),(.35,60),(.35,64),(.80,43),(.80,59),(.80,67),(1.25,36),(1.25,60),(1.25,72)): put(mu,pizz(m,.5)+.4*pno(m,.5)[:int(.5*SR)],TOTAL+t,.20)
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))
