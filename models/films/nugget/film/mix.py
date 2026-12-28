"""mix.py OUT.wav : THE NUGGET WHO KNEW TOO MUCH soundtrack. Voices and recorded effects; all the music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from snap import START,TOTAL,SEG,DUR,FPS,END,warp
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+warp(s,t); span=lambda s,a,b:T(s,b)-T(s,a)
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
def tight(a,sh,t0):
    """cuts the pauses out of a line the same way as the pictures, then shortens it to FPS/24 without changing the pitch; returns it with its start"""
    e=int(.006*SR); o=np.zeros(int((sum((b-c)/r for c,b,_,_,r in SEG[sh])+1)*SR)); x=0.; first=None; end=0; pad=np.concatenate([np.zeros(int(t0*SR)),a,np.zeros(int(9*SR))])
    for c,b,_,_,r in SEG[sh]:
        L=(b-c)/r
        for u,v,w in([(c,b,x)] if r==1 else [(c,c+L/2,x),(b-L/2,b,x+L/2)]):
            q=pad[max(0,int(u*SR)-e//2):int(v*SR)+e//2].copy(); q[:e]*=np.linspace(0,1,e); q[-e:]*=np.linspace(1,0,e); i=max(0,int(w*SR)-e//2); o[i:i+len(q)]+=q
        x+=L
    nz=np.nonzero(abs(o)>1e-5)[0]; i,j=nz[0],nz[-1]; raw=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={FPS/24}','-f','f32le','-'],input=o[i:j].astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).astype(float),i/SR*24/FPS
VO={}
GAIN={'n5':1.08,'b3':1.08,'f4':1.6,'d3':.9,'n11':1.15,'d2':1.6,'b2':1.35,'n6':1.25,'n7':1.25,'n12':1.1,'h1':1.2,'h2':1.25}
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17
        if n=='d1': a=filt(a,250,5200)*1.05                      # Dylan is off screen
        if n=='n11': a=filt(a,130,620)*1.7+.10*a                 # from inside the gull
        a,w=tight(a,s['id'],t); VO[n]=(START[s['id']]+w,len(a)); put(vo,fade(a,.005,.05),START[s['id']]+w,GAIN.get(n,1.))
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
    t=T(sh,a); b=T(sh,b); k=0
    while t<b: cut('thud',.19,.10,t,g,.15*(-1)**k,r+.25*(k%2),.03); put(fx,fade(filt(noise(.02),1500,7000)*np.exp(-X(.02)*220),.001,.01),t,g*.35); t+=p; k+=1
# ---- backgrounds
loop('fryer',0,T('S15',0),.22); loop('fryer',T('S15',0),T('S16',0),.08,hi=3000); loop('fryer',T('S16',0),T('S06',6),.22); loop('fryer',T('S07',0),T('S07',7),.05,hi=2500); loop('hum',T('S07',0),T('S07',7),.50,.8); loop('hum',T('S08',0),T('S09',4.2),.12)
loop('street',T('S10',0),TOTAL,.30,hi=1500,i=.3); loop('street',T('S09',3.),T('S09',6),.12,hi=1200,i=1.)
# ---- effects, shot by shot
bellring('S01',.95); bellring('S01',1.16,.5)
for t in(2.75,3.10,3.45): boing('S02',t,520,.10); cut('thud',.19,.1,T('S02',t+.3),.18,-.2,2.2,.04)
tick('S02',1.6); tick('S02',6.0); tick('S03',5.45,.13)
whoo('S04',1.9,.45,.6); cut('thud',.18,.4,T('S04',1.5),.5,0,.7,.2)
# ---- hands, the dip, the bites
for sh,t in(('S02',2.75),('S03',5.65)): whoo(sh,t-.75,.40,.75); cut('thud',.18,.25,T(sh,t-.04),.45,.1,.8,.1); cut('scrape',.0,.25,T(sh,t+.02),.14,.1,1.5,.1); whoo(sh,t+.15,.30,.9)
whoo('S14',3.35,.4,.8); squish('S14',6.98,4,1.0,-.35); cut('splurt',1.86,.42,T('S14',7.10),.5,-.35,.7); cut('pop',4.4,.12,T('S14',7.50),.6,-.35,.7,.05); [cut('splurt',.91,.2,T('S14',t),.18,-.35,1.4) for t in(7.9,8.15)]
whoo('S15',.55,.35,.9); cut('bigcrunch',.0,.9,T('S15',1.12),1.25,0,1.,.2); cut('chew',.3,span('S15',1.45,3.9),T('S15',1.45),.38,-.2,1.,.2); whoo('S15',4.62,.4,.9); cut('bigcrunch',.0,.5,T('S15',5.05),.7,0,.85,.2); cut('chew',2.6,.8,T('S15',5.3),.45,-.2,1.,.15); cut('gulp',.52,.6,T('S15',5.75),.8,0,.95,.2)
tick('S16',1.12,.15); whoo('S05',.78,.7,1.3); [tick('S05',t,.08) for t in(.5,.8)]
whoo('S06',.55,.4,1.6); boing('S06',.55,420,.16); feet('S06',1.0,1.28,.075); boing('S06',1.30,480,.12); bellring('S06',1.62,.75,.1); feet('S06',2.02,2.85,.075); cut('scrape',.0,.3,T('S06',2.90),.16,0,1.8,.1); feet('S06',3.65,6.,.075,.17)
feet('S08',0,4.0,.075,.2); whoo('S08',3.95,.6,.7); cut('mop',.70,1.1,T('S08',4.0),.8,.1,1.,.2); squish; feet('S08',4.5,7.,.075,.2); boing('S08',4.02,420,.12)
for i,t in enumerate((.35,.85,1.35,1.85,2.4)): cut('thud',.18,.3,T('S08',t),.55-.06*i,.3*(-1)**i,.85,.1)
feet('S09',0,3.1,.075,.15); whoo('S09',.25,.6,.7); cut('impact',.0,.5,T('S09',1.18),.55,.2,1.1,.2)
d9=span('S09',1.22,4.15); q=noise(d9); n=len(q); u=np.arange(n)/n; put(fx,fade((filt(q,250,1400)*.8+band(q,900,70)*2.2*(1-u)**.5)*(1-u*.65),.03,.05),T('S09',1.22),.10,-.1); cut('slide',.0,d9,T('S09',1.25),.4,-.1,1.,.1)
whoo('S09',2.28,.5,1.2); cut('impact',.0,1.2,T('S09',4.15),1.15,-.2,.75,.4); cut('thud',.18,.8,T('S09',4.15),1.0,-.2,.6,.3); cut('rattle',.0,.5,T('S09',4.2),.18,0,1.,.3)
ding('S09',4.72,1318,.13,.2,1.2); ding('S09',5.10,1046,.13,.2,.9)
cut('inhale',.8,1.0,T('S10',.25),.0)
cut('wings',1.6,.85,T('S11',.45),.75,-.3,1.,.2); cut('flop',.0,.3,T('S11',1.12),.3,-.2,1.3); [boing('S11',t,560,.09) for t in(1.5,2.6,5.55)]; feet('S11',5.5,6.1,.09,.13); cut('gull',.35,.7,T('S11',.55),.20,-.3,1.,.2)
[cut('flop',.0,.2,T('S12',t),.10,.1,1.8) for t in(1.05,4.0)]; whoo('S12',7.62,.65,1.0)
cut('gulp',.52,.6,T('S13',.12),1.1,0,.85,.2); cut('pop',4.4,.12,T('S13',.58),.7,0,.6,.05); cut('burp',.12,.6,T('S13',1.04),.75,0,.85,.1)
for t in(1.80,2.7,3.2): cut('thud',.18,.12,T('S13',t),.22,0,1.1,.05)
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
jingle(T('S02',.02),T('S03',3.42),.85,0,0.,.01,.01); stop(T('S03',3.42))
# the hand: low brass, two notes that close in
def low(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*4.5*t)); p=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,t/.35); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.55-.33*e)) for k in range(1,14))*e,.05,.25)
for t,d,ms in((1.35,span('S04',1.35,2.7),(26,38)),(2.6,span('S04',2.6,4.6),(27,39,45))): [put(mu,low(m,d),T('S04',t),.105) for m in ms]
d=span('S04',1.5,4.6); put(mu,strg(74,d,1.,1.)*np.linspace(.1,1,int(d*SR)),T('S04',1.5),.025)
# chosen: a little fanfare that a bite cuts off
[put(mu,pizz(m,.4),T('S14',.55+.42*i),.10,.2) for i,m in enumerate((60,64,67,64,60,64,67,64))]
for t,ms in((4.05,(60,64,67)),(4.35,(60,64,67)),(4.55,(65,69,72)),(5.95,(67,71,74)),(6.15,(67,71,74)),(6.35,(72,76,79))): [put(mu,brass(m,.22 if t<6.3 else .7),T('S14',t),.085) for m in ms]
[put(mu,glk(m,1.),T('S14',7.75+.07*i),.07) for i,m in enumerate((84,88,91,96))]
swell(T('S15',.0),T('S15',1.12),(60,64,67,72,76),.02,.055,.01); stop(T('S15',1.13))
put(mu,strg(38,1.3,1.,.4),T('S16',.2),.05); put(mu,strg(39,1.25,1.,.5),T('S16',.25),.04)
# the sting on the crash zoom
for m in(38,50,56,59,62,68): put(mu,brass(m,.9)*np.exp(-X(.9)*2.),T('S05',1.02),.13); put(mu,strg(m+12,1.0,1.,.01)*np.exp(-X(1.)*1.5),T('S05',1.02),.05)
put(mu,tom(60,.9,5),T('S05',1.02),.7); put(mu,strg(38,.7,1.,.2),T('S05',2.4),.05)
drums(T('S06',.55),T('S07',0),.80); drums(T('S08',0),T('S08',7),.85,1); drums(T('S09',0),T('S09',4.13),.92,3,0,.01)
# freedom
swell(T('S10',.0),T('S10',3.0),(38,50,57,62,66,69),.012,.050,.4); swell(T('S10',2.7),T('S10',7.2),(43,50,55,59,66,71),.045,.020)
[put(mu,strg(m,d,1.,.12),T('S10',t),.045) for t,d,m in((.9,.5,74),(1.4,.5,78),(1.9,1.1,81),(4.9,.8,79),(5.7,.9,78))]
swell(T('S11',.9),T('S11',4.6),(43,50,59,62,67),.016,.034); swell(T('S11',4.5),T('S12',.35),(38,50,57,62,66,69),.040,.024)
[put(mu,strg(m,d,1.,.1),T('S11',t),.038) for t,d,m in((1.3,.5,74),(1.8,.5,76),(2.3,1.3,79),(4.9,.45,81),(5.35,.45,83),(5.8,.78,86))]
# the question: the warm chord slides together into one held note
d=T('S12',7.72)-T('S12',0); t=X(d); u=np.clip((t-.6)/2.4,0,1); u=u*u*(3-2*u)
for i,m in enumerate((50,57,62,66,69)):
    f=hz(m)*(hz(62.+.10*(i-2))/hz(m))**u; f=f*(1+.003*np.sin(2*np.pi*(5+.3*i)*t)); p=2*np.pi*np.cumsum(f)/SR; put(mu,fade(sum(np.sin(k*p+i*k)/k**1.3 for k in range(1,9)),.3,.02)*(.55+.45*np.linspace(0,1,len(t))),T('S12',.0),.026,(-.4,.3,-.1,.2,0)[i])
# the button
for q,ms in((0,(60,64,67)),(.16,(62,65,67,71)),(.32,(60,64,67,72,76))): [put(mu,uke(m,.42)[:int((TOTAL-T('S13',4.22+q)-.01)*SR)],T('S13',4.22+q+.008*j),.17) for j,m in enumerate(ms)]
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+DUR[s['id']])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))

B_=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=int(VO[n][0]*SR); b=a+VO[n][1]; print(n,'voice over background %.0f dB'%(rms(filt(vo[a:b,0],300,4000))-rms(filt(B_[a:b,0],300,4000))),end='; ')
