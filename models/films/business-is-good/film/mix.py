"""mix.py OUT.wav : BUSINESS IS GOOD soundtrack. Voices and recorded effects; all the music is made here."""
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
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
GV=dict(p4=.95,pb=.9,pc=.95,d2=.75,s1=.9)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17
        if n=='pc':      # the voice goes round with the head
            x=np.arange(len(a))/SR; w=.5+.5*np.cos(2*np.pi*1.316*(x+t)+.6); m=filt(a,0,900)*.9; a=a*w+m*(1-w)*.75; pn=.55*np.sin(2*np.pi*1.316*(x+t)); i=int(T(s['id'],t)*SR); k=min(len(a),N-i); vo[i:i+k,0]+=a[:k]*(1-np.maximum(0,pn[:k])); vo[i:i+k,1]+=a[:k]*(1+np.minimum(0,pn[:k])); continue
        put(vo,fade(a,.005,.05),T(s['id'],t),GV.get(n,1.),-.25 if n=='s1' else .1 if n=='pd' else 0)
# ---- the street
st=sfx('street'); k=int(1.5*SR); lp=st.copy(); lp[:k]*=np.linspace(0,1,k); lp[-k:]*=np.linspace(1,0,k); amb=np.zeros(N+2*len(st))
for i in range(0,N,len(st)-k): amb[i:i+len(st)]+=lp
put(fx,fade(amb[:int(TOTAL*SR)]*.55,.3,.03),0)
def ping(sh,t,f,g=.1,pan=0.): x=X(.5); put(fx,fade((np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.52*x))*np.exp(-x*13),.001,.05),T(sh,t),g,pan)
def ching(sh,t,g=.5): cut('register',1.85,.9,T(sh,t),g,0,1.,.3); [ping(sh,t+.10+.07*i+rng.uniform(0,.03),rng.uniform(2600,4600),.045,rng.uniform(-.6,.6)) for i in range(11)]
def whoo(sh,t,g=.3,r=1.1): cut('whoosh',.72,.45,T(sh,t),g,0,r,.2)
def boing(sh,t,f=300,g=.2): x=X(.35); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-x*9)*np.sin(2*np.pi*14*x)))/SR)*np.exp(-x*9),.002,.05),T(sh,t),g)
def steps(sh,a,b,p,g=.4,r=1.5):
    t=a; q=0
    while t<b: cut('thud',.18,.16,T(sh,t),g,.12*(-1)**q,r+.1*(q%2),.05); t+=p; q+=1
def popp(sh,t,g=.8,r=1.): cut('pop',4.4,.12,T(sh,t),g,0,r,.05)
def glide(sh,t,d,f0,f1,g): x=X(d); f=f0*(f1/f0)**(x/d); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*7*x)))/SR)+.04*filt(noise(d),1500,6000),.03,.03),T(sh,t),g)
steps('S01',.0,4.4,.375,.35); steps('S02',0,4.0,.375,.4)
cut('clang',.2,2.0,T('S02',2.5),1.,.1,.8,1.); cut('impact',0,.6,T('S02',2.5),.45,0,1.3,.3); popp('S02',2.52); ching('S02',2.58,.6)
[whoo('S02',2.6+.17*i,.22-.03*i,1.6-.1*i) for i in range(5)]
steps('S03',0,2.9,.375,.22); ping('S03',2.17,3100,.16,.2); ping('S03',2.24,4650,.10,.3); boing('S03',.62,220,.10)
steps('S04',0,3.2,.375,.35); whoo('S04',1.22,.5,1.2); cut('shing',.0,.9,T('S04',.75),.22,.1,1.,.4); cut('sword',2.95,.8,T('S04',1.47),1.3,0,1.,.4); popp('S04',1.52,1.); ching('S04',1.58,.5); cut('thud',.18,.3,T('S04',1.92),.7,0,1.); cut('thud',.18,.3,T('S04',2.14),.35,0,1.2)
cut('cricket',.95,.8,T('S05',.0),.30); popp('S05',.93,.7,1.3); boing('S05',.46,260,.12)
steps('S06',0,1.55,.375,.4); glide('S06',1.62,.35,900,260,.10); cut('impact',0,.8,T('S06',1.72),.55,0,.8,.4); cut('clang',.2,1.,T('S06',1.75),.35,0,.6,.6); popp('S06',2.03,1.,.8); boing('S06',2.05,190,.32); ching('S06',2.12,.6); steps('S06',2.55,4.2,.55,.55,1.2)
cut('scrape',.4,.7,T('S07',.08),.22,0,.9,.2); cut('cricket',.95,.9,T('S07',1.35),.32)
steps('S08',.12,3.9,.55,.55,1.2); glide('S08',1.6,2.28,2300,900,.055)
glide('S09',0,.55,900,330,.13); cut('safe',.76,3.0,T('S09',.51),1.5,0,1.,1.2); cut('impact',0,1.8,T('S09',.54),1.,0,.7,.8); cut('rattle',.0,.4,T('S09',1.35),.4,0,1.2,.1); cut('door',4.55,.35,T('S09',1.72),.45,-.2,1.,.1); popp('S09',1.88,1.,.7); boing('S09',1.90,170,.3); ching('S09',1.9,.75)
for i in range(5): cut('thud',.18,.2,T('S09',2.38+.42*i),.55,0,1.1); boing('S09',2.38+.42*i,210,.13)
for i in range(8): cut('thud',.18,.2,T('S10',.44*i),.5,0,1.15); boing('S10',.44*i,215+12*(i%2),.13)
cut('slime',1.4,3.2,T('S10',0),.45,-.2,1.,.5)
cut('thud',.18,.2,T('S11',.34),.5,0,1.15); cut('carhit',.9,3.6,T('S11',-1.28),1.4,0,1.,.5); cut('impact',0,1.2,T('S11',.62),1.,.2,.9,.6); popp('S11',.66,1.); ching('S11',.72,.7); glide('S11',3.05,.42,1500,420,.09)
cut('roll',2.,5.4,T('S12',0),.30,0,1.4,.1); [cut('thud',.18,.12,T('S12',.616*i+.05),.22,.2*(-1)**i,1.8,.05) for i in range(9)]
cut('roll',2.,.85,T('S13',0),.35,-.2,1.4,.08); glide('S13',.88,.75,1500,170,.10); cut('clang',.2,.6,T('S13',1.72),.13,0,.8,.4); cut('clang',.2,.8,T('S13',2.02),.07,0,.6,.5); cut('chatter',.62,.65,T('S13',2.18),.5,0,.8,.1); popp('S13',2.64,1.,.9); whoo('S13',2.55,.3,1.3); cut('chatter',.62,1.0,T('S13',2.62),1.9,.1,1.,.04)
cut('chatter',1.4,1.72,T('S14',.0),1.9,.2,1.,.03); boing('S14',1.06,280,.16); cut('clang',.2,.4,T('S14',1.47),.18,.1,1.6,.25); cut('cricket',.95,.7,T('S14',2.78),.32)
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
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
# ---- disco: four on the floor, octave bass, chopped guitar, strings, brass. Every accident lifts it a semitone
Q=60/126.; PR=[(45,(60,64,67,69)),(45,(60,64,67,69)),(50,(60,65,69,72)),(43,(59,62,67,71))]
HK=[(0,69,.5),(.5,69,.5),(1,72,.5),(1.5,76,1.),(4,69,.5),(4.5,69,.5),(5,72,.5),(5.5,74,1.),(8,76,.5),(8.5,74,.5),(9,72,.5),(9.5,69,1.5),(12,67,.5),(12.5,69,.5),(13,71,.5),(13.5,74,1.5)]
kick=fade(np.sin(2*np.pi*np.cumsum(48+130*np.exp(-X(.22)*38))/SR)*np.exp(-X(.22)*13),.001,.03); hato=fade(filt(noise(.16),7000,16000)*np.exp(-X(.16)*18),.001,.03); hatc=fade(filt(noise(.04),8000,16000)*np.exp(-X(.04)*90),.001,.01)
clap=fade(filt(noise(.2),900,5000)*(np.exp(-X(.2)*22)+.8*np.exp(-((X(.2)-.012)/.004)**2)),.001,.05)
def fbass(m,d): t=X(d); p=2*np.pi*hz(m)*t; return fade(sum(np.sin(k*p)/k*np.exp(-t*(3+2.6*k)) for k in range(1,9)),.003,.02)
def chick(c,d=.09): t=X(d); return fade(band(sum(np.sign(np.sin(2*np.pi*hz(m)*t+m)) for m in c)*np.exp(-t*30),1700,900)*2.2,.001,.02)
def disco(a,b,up=0,g=1.,lead=1.,fin=.004,fo=.03,lpf=None):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for i in range(int(np.ceil(a/Q*4-1e-6)),int(b/Q*4)+1):
        t=i*Q/4-a; s16=i%16; r,c=PR[(i//16)%4]
        if i%4==0: ad(o,kick,t,.62)
        if i%8==4: ad(o,clap,t,.20,.1)
        ad(o,hato if i%4==2 else hatc,t,.13 if i%4==2 else .06,-.25)
        if i%2==0: ad(o,fbass(r+up-12+(12 if i%4==2 else 0)+(0 if s16<14 else -2),.20),t,.40)
        if s16 in(1,3,6,7,9,11,14): ad(o,chick([m+up for m in c[:3]]),t,.09,.45)
        if s16==0: [ad(o,strg(m+up+12,4*Q*.96,1.,.10),t,.030,(-.5,-.1,.2,.5)[j]) for j,m in enumerate(c)]
    for i in range(int(a/Q/16)-1,int(b/Q/16)+2):
        for q,m,d in HK:
            t=(16*i+q)*Q-a
            if -.02<=t<L and lead: t=max(0,t); ad(o,brass(m+up,d*Q*.9),t,.15*lead,-.15); ad(o,brass(m+up-5,d*Q*.9),t,.06*lead,.3); ad(o,strg(m+up+12,d*Q*.9,1.,.02),t,.05*lead,.3)
    if lpf: o=np.stack([filt(o[:,0],0,lpf),filt(o[:,1],0,lpf)],1)
    bake(a,b,o*g,fin,fo)
def scratch(t): x=X(.3); put(mu,fade(filt(noise(.3),700,5000)*np.abs(np.sin(2*np.pi*(6*x+9*x*x)))*np.exp(-x*5)+.6*np.sin(2*np.pi*np.cumsum(620*np.exp(-x*7)+60)/SR),.002,.08),t,.20)
disco(T('S01',0),T('S02',2.5),0,.95); disco(T('S02',2.95),T('S03',0),1,.9)
disco(T('S03',0),T('S03',2.12),1,1.1,0,lpf=420); disco(T('S03',2.17),T('S04',1.48),1,.9)
disco(T('S04',2.0),T('S05',0),2,.7); scratch(T('S05',-.05))
disco(T('S06',0),T('S06',1.62),2,.95); disco(T('S06',2.06),T('S07',0),3,.95); scratch(T('S07',-.05))
disco(T('S08',0),T('S09',.52),4,.9); disco(T('S09',1.90),T('S11',.60),5,.95)
[put(mu,strg(m,2.7,1.,.5),T('S11',.85),.030,p) for m,p in((57,-.4),(64,.3),(69,0),(72,-.2),(76,.4))]; [put(mu,choir(m,2.5,.5,.6),T('S11',.95),.05) for m in(69,76)]; [put(mu,glk(m,1.4),T('S11',1.0+.2*i),.06,.5-.1*i) for i,m in enumerate((81,84,88,93,96,93,88,84,81))]
disco(T('S12',0),T('S13',.88),6,.9,1.,.004,.02)
# the end card: one disco hit
[put(mu,fbass(m,.6),TOTAL+.35,.5) for m in(33,45)]; put(mu,kick,TOTAL+.35,.7); put(mu,clap,TOTAL+.35,.3)
for j,m in enumerate((57,60,64,69,72,76)): put(mu,brass(m,.5),TOTAL+.35,.12,(-.4,.4)[j%2]); put(mu,strg(m+12,.9,1.,.01),TOTAL+.35,.04)
i=int(TOTAL*SR)
for b_ in(vo,fx): b_[i:]=0
mu[i-int(.02*SR):i]*=np.linspace(1,0,int(.02*SR))[:,None]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))

