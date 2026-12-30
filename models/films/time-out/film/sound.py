"""sound.py : the instruments and noises these films are made of. All of it is played here, in code: from sound import *, put things in place, finish(OUT.wav)."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import FILM as SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
GAIN={}; PAN={}
def voices(gain={},pan={},through={}):
  """every line at its place; through: line -> a function that changes how it sounds"""
  for s in SHOTS:
    for n,t in s.get('vo',[]):
        v=load('vo/'+n); v=through[n](v) if n in through else v; v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17; put(vo,fade(v,.005,.05),T(s['id'],t),gain.get(n,1.),pan.get(n,0))
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
def blip(f,d=.05): t=np.arange(int(d*SR))/SR; return fade(np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t),.002,.02)
E=lambda s:START[s]+next(x['s'] for x in SHOTS if x['id']==s)
def rumble(t,d,g=.6,up=.1,dn=.4): n=int(d*SR); x=np.arange(n)/SR; a=filt(rng.normal(size=n),24,260)+.35*filt(rng.normal(size=n),500,2600)*(.6+.4*np.sin(2*np.pi*13*x)); a/=abs(a).max(); put(fx,fade(a,up,dn),t,g)
def hush(t): i=int(t*SR); k=int(.02*SR); mu[i-k:i]*=np.linspace(1,0,k)[:,None]; mu[i:]=0        # everything played so far stops dead
def pad(t,d,ns,g=.07): [put(mu,strs(m,d),t,g) for m in ns]
X=lambda d:np.arange(int(d*SR))/SR
def nz(a): return a/(abs(a).max()+1e-9)
# ---- effects, all made from noise and sine waves
def click(t,g=.5,pan=0.):
    x=X(.09); a=noise(.09,1500,9000)*np.exp(-x*240)+.5*np.sin(2*np.pi*2350*x)*np.exp(-x*90)+.35*np.sin(2*np.pi*3910*x)*np.exp(-x*120); b=noise(.09,300,2200)*np.exp(-x*160); put(fx,fade(nz(a),.0004,.02),t,g*.55,pan); put(fx,fade(nz(b),.0004,.02),t+.028,g*.5,pan)
def bang(t,g=1.5):
    x=X(2.4); a=noise(2.4,60,9000)*np.exp(-x*17)+.55*noise(2.4,60,1500)*np.exp(-x*4.2); lo=np.sin(2*np.pi*np.cumsum(120*np.exp(-x*10)+36)/SR)*np.exp(-x*8); put(fx,fade(np.tanh(nz(a)*3)*.7,.0006,.4),t,g); put(fx,fade(lo,.001,.1),t,g*.9)
    for k in range(3): put(fx,fade(nz(noise(1.2,80,900)*np.exp(-X(1.2)*5)),.02,.3),t+.34+.31*k,g*.16*.6**k,(-1)**k*.5)
def tick(t,g=.4,f=2100,pan=0.): x=X(.10); put(fx,fade(np.sin(2*np.pi*f*x)*np.exp(-x*75)+.5*np.sin(2*np.pi*f*1.52*x)*np.exp(-x*110)+.4*noise(.10,900,5000)*np.exp(-x*260),.0005,.02),t,g,pan)
def ding(t,g=.2,f=2093,pan=0.): x=X(1.3); put(fx,fade(sum(np.sin(2*np.pi*f*r*x)*w*np.exp(-x*k) for r,w,k in((1,1.,4.5),(2.76,.5,8),(5.4,.25,14))),.001,.2),t,g,pan)
def pop(t,g=.4,pan=0.,f=420): x=X(.09); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+2.2*x/.09))/SR)*np.exp(-x*38),.001,.02),t,g,pan)
def step(t,g=.2,pan=0.): x=X(.22); put(fx,fade(nz(noise(.22,250,3800))*np.exp(-((x-.05)/.045)**2)+.4*nz(noise(.22,40,160))*np.exp(-x*28),.004,.05),t,g,pan)
def cloth(t,d=.4,g=.1,pan=0.): x=X(d); put(fx,fade(nz(noise(d,900,5200))*np.sin(np.pi*x/d)**2*(.6+.4*np.sin(2*np.pi*9*x)),.02,.05),t,g,pan)
def creak(t,d,g=.35,pan=0.,f0=26,f1=60):
    """wood under strain: slow clicks in a hollow tube"""
    n=int(d*SR); a=np.zeros(n); p=0.
    while p<d-.02: a[int(p*SR)]=rng.uniform(.5,1); p+=1/(f0+(f1-f0)*np.sin(np.pi*p/d))*rng.uniform(.75,1.3)
    a=sum(band(a,f,w)*k for f,w,k in((310,70,1.),(720,110,.8),(1350,200,.5))); put(fx,fade(nz(a),.02,.08),t,g,pan)
def dig(t,g=.5,pan=0.):
    x=X(.42); put(fx,fade(nz(noise(.42,350,5200))*np.exp(-((x-.10)/.075)**2),.01,.08),t,g*.7,pan); put(fx,fade(nz(noise(.3,40,240))*np.exp(-X(.3)*22),.002,.05),t+.05,g,pan)
    for k in range(9): y=X(.07); put(fx,fade(nz(noise(.07,90,900))*np.exp(-y*60),.001,.01),t+.95+.05*k+rng.uniform(0,.05),g*rng.uniform(.10,.30),pan+rng.uniform(-.2,.3))
def snap(t,g=1.):
    x=X(.16); put(fx,fade(np.tanh(nz(noise(.16,1100,9500)*np.exp(-x*95))*3)+.5*np.sin(2*np.pi*1750*x)*np.exp(-x*70),.0003,.03),t,g)
    for k in range(11): tick(t+.16+rng.uniform(0,.5),g*rng.uniform(.03,.10),rng.uniform(2800,5200),rng.uniform(-.3,.3))
def wet(t,d,g=.6,rate=26,pan=0.):
    """a great deal of pasta arriving"""
    for k in range(int(d*rate)): q=rng.uniform(.05,.15); y=X(q); f=rng.uniform(110,420); put(fx,fade((np.sin(2*np.pi*np.cumsum(f*(1+1.4*y/q))/SR)*.7+nz(noise(q,200,1900))*.5)*np.exp(-y*26),.003,.03),t+d*rng.random()**1.2,g*rng.uniform(.15,.5),pan+rng.uniform(-.4,.4))
def thump(t,g=.8): x=X(.6); put(fx,fade(np.sin(2*np.pi*np.cumsum(75*np.exp(-x*7)+30)/SR)*np.exp(-x*7)+.4*nz(noise(.6,40,500))*np.exp(-x*12),.002,.1),t,g)
def air(t,d,lo,hi,g,sp=.3,ed=.25,pan=0.): x=X(d); put(fx,fade(nz(noise(d,lo,hi))*(.65+.35*np.sin(2*np.pi*sp*x+1)*np.sin(2*np.pi*sp*.37*x+t)),ed,ed),t,g,pan)
def crickets(t,d,g=.05,seed=1):
    r=np.random.default_rng(seed)
    for f,p in((4150,-.6),(4620,.5),(3880,.1)):
        u=r.uniform(0,.5)
        while u<d-.3: 
            for k in range(3): x=X(.032); put(fx,fade(np.sin(2*np.pi*f*x),.006,.012),t+u+.052*k,g,p)
            u+=r.uniform(.42,.62)
def bubbles(t,d,g=.25,rate=30,up=.3):
    for k in range(int(d*rate)): u=rng.random(); q=rng.uniform(.03,.09); y=X(q); f=rng.uniform(180,800); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+1.1*y/q))/SR)*np.sin(np.pi*y/q),.003,.01),t+u*d,g*rng.uniform(.3,1)*min(1,u*d/up),rng.uniform(-.7,.7))
def birds(t,d,g=.05,seed=4):
    r=np.random.default_rng(seed); u=.1
    while u<d-.4:
        f,p=r.uniform(2600,4200),r.uniform(-.8,.8)
        for k in range(int(r.integers(2,6))): x=X(.075); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/.075)))/SR),.01,.02),t+u+.11*k,g*r.uniform(.5,1),p)
        u+=r.uniform(.5,1.2)
S=lambda a,b=None:(START[a],E(b or a)-START[a])
loud=np.zeros(N)              # the noisy man, kept apart so that voices can push him down
def makechaos(d=7.87):
    """a man playing everything: kick, snare, toms, cymbals, gong, a saw, bells, a guitar chord he is very proud of, rockets"""
    n=int(d*SR); a=np.zeros(n+SR*2); r=np.random.default_rng(6); B=1/6.1
    def ad(x,t,g): i=int(t*SR); a[i:i+len(x)]+=x*g
    k=X(.28); kick=np.sin(2*np.pi*np.cumsum(150*np.exp(-k*28)+48)/SR)*np.exp(-k*11); y=X(.20); snare=(nz(noise(.20,900,9000))+.5*np.sin(2*np.pi*190*y))*np.exp(-y*19); c=X(1.4); crash=nz(noise(1.4,3500,14000)*np.exp(-c*2.4)+.3*noise(1.4,1500,6000)*np.exp(-c*5))
    for i in range(int(d/B)):
        t=i*B; i%2==0 and ad(kick,t,.95); i%4==2 and ad(snare,t,.75); i%8 in(5,6,7) and ad(snare,t+B/2,.35); f=(170,140,115,95)[i%4]; m=X(.22); i%8>3 and ad(np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-m*30)))/SR)*np.exp(-m*12),t,.55); i%8==0 and ad(crash,t,.38); i%8==4 and ad(crash,t+B*.5,.24); ad(nz(noise(.05,6000,14000))*np.exp(-X(.05)*70),t+B/2,.16)
    t=X(d); p=2*np.pi*np.cumsum(94+22*np.sin(2*np.pi*.7*t)+14*np.sign(np.sin(2*np.pi*1.9*t)))/SR; saw=np.tanh(sum(np.sin(p*k)/k for k in range(1,9))*2.2+.6*noise(d,400,4000)/.6); a[:n]+=filt(saw,120,5200)*.13
    for i,f in enumerate((1870,2210,2640)): a[:n]+=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*(13+i)*t)>0)*(np.sin(2*np.pi*(.42+.1*i)*t+i)>-.1)*.045
    ch=0
    for j in range(8):
        m=(40,40,43,45,40,40,47,46)[j]; k=X(d/8); f=440*2**((m-69)/12); w=sum(np.sin(2*np.pi*f*q*h*k)/h for q in(1,1.4983,2.003) for h in range(1,7)); ad(fade(filt(np.tanh(w*2.6),90,4200),.004,.03),j*d/8,.24)
    for i in range(5): s=r.uniform(0,d-1.2); k=X(.6); ad(np.sin(2*np.pi*np.cumsum(900+2600*k)/SR)*np.exp(-k*1.2),s,.07); ad(nz(noise(.5,200,9000))*np.exp(-X(.5)*12),s+.62,.45)
    a[:SR*2]+=a[n:n+SR*2]; a=np.tanh(a[:n]*1.25); return a/np.sqrt((a**2).mean())
_c=os.path.join(SRC,'out/chaos.npy')
if not os.path.exists(_c): os.makedirs(os.path.dirname(_c),exist_ok=True); np.save(_c,makechaos())
CH_=np.load(_c); bed=np.resize(CH_,N); far=filt(bed,30,260)*1.9; mid=filt(bed,40,900)*1.3
def crowd(t0,t1,g,src=None,o=.02): i,j=int(t0*SR),min(N,int(t1*SR)); loud[i:j]+=fade((bed if src is None else src)[i:j],.01,o)*g
def boomth(t,g=.7):
    """one thump of him, through a hundred metres of earth"""
    x=X(.5); put(fx,fade(np.sin(2*np.pi*np.cumsum(62*np.exp(-x*14)+37)/SR)*np.exp(-x*9)+.30*nz(noise(.5,60,420))*np.exp(-x*20),.002,.1),t,g)
def mega(v): y=filt(np.tanh(filt(v,420,3600)*5),380,3900); y=np.concatenate([y,np.zeros(int(.5*SR))]); o=y.copy(); [o.__iadd__(np.roll(y,int(d*SR))*g) for d,g in((.11,.35),(.23,.2),(.36,.1))]; return o
def cavern(v,w=.55,lo=60,hi=9000): d=1.5; r=rng.normal(size=int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*4.2); r/=np.sqrt((r**2).sum()); y=filt(v,lo,hi); L=len(y)+len(r); q=np.fft.irfft(np.fft.rfft(y,L)*np.fft.rfft(filt(r,200,4200),L),L); q[:len(y)]=y+w*q[:len(y)]; q[len(y):]*=w; return q
def swoosh(t,d=.35,g=.3,pan=0.): x=X(d); put(fx,fade(nz(noise(d,500,5200))*np.sin(np.pi*x/d)**2,.02,.05),t,g,pan)
def siren(t,d,g=.05,pan=0.,sp=.55): x=X(d); f=760+330*np.sin(2*np.pi*sp*x); p=2*np.pi*np.cumsum(f)/SR; put(fx,fade(filt(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p),400,3000),.2,.3),t,g,pan)
def alarm(t,d,g=.05,pan=0.,f=2350): x=X(d); put(fx,fade((np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.51*x))*(.5+.5*np.sign(np.sin(2*np.pi*14*x))),.02,.1),t,g,pan)
def fire(t,d,g=.12):
    put(fx,fade(nz(noise(d,60,700))*(.7+.3*np.sin(2*np.pi*.9*X(d))),.2,.3),t,g)
    for k in range(int(d*16)): y=X(.02); put(fx,fade(nz(noise(.02,1500,9000))*np.exp(-y*220),.0005,.004),t+rng.uniform(0,d),g*rng.uniform(.2,1.1),rng.uniform(-.7,.7))
def explode(t,g=1.):
    x=X(2.6); a=np.tanh(nz(noise(2.6,28,900)*np.exp(-x*2.1)+.8*noise(2.6,300,7000)*np.exp(-x*8))*2.6); put(fx,fade(a,.001,.6),t,g); put(fx,fade(np.sin(2*np.pi*np.cumsum(80*np.exp(-x*5)+28)/SR)*np.exp(-x*3),.001,.3),t,g*.9)
def drip(t,g=.4,pan=0.): x=X(.5); put(fx,fade(np.sin(2*np.pi*np.cumsum(900*(1+1.6*np.clip(x/.05,0,1)))/SR)*np.exp(-x*20)+.35*np.sin(2*np.pi*3100*x)*np.exp(-x*32),.001,.1),t,g,pan)
def chord(t,ns,d,g=.05): [note(t+.02*i,m,g,-.3+.12*i,d) for i,m in enumerate(ns)]
# ---- the quartet, C minor, 88 to the minute with a lazy swing
hz=lambda m:440*2**((m-69)/12); BT=60/88
def bass(m,d=.62):
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.012*np.exp(-x*22)); p=2*np.pi*np.cumsum(f)/SR; return fade((np.sin(p)+.55*np.sin(2*p)*np.exp(-x*4)+.25*np.sin(3*p)*np.exp(-x*8))*np.exp(-x*3.2)+.10*filt(rng.normal(size=len(x)),300,2500)*np.exp(-x*70),.003,.06)
def vibe(m,d=1.8): x=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*x)+.22*np.sin(8*np.pi*f*x)*np.exp(-x*7))*np.exp(-x*2.0)*(1+.25*np.sin(2*np.pi*5.2*x)),.002,.1)
def horn(m,d,m0=None):
    """a muted trumpet that has had a long night"""
    x=np.arange(int(d*SR))/SR; b=(m0 if m0 else m-.7)+(m-(m0 if m0 else m-.7))*np.clip(x/.09,0,1); vb=.22*np.clip((x-.22)/.3,0,1)*np.sin(2*np.pi*5.1*x); f=440*2**((b+vb-69)/12); p=2*np.pi*np.cumsum(f)/SR; a=sum(np.sin(p*k)*w for k,w in((1,.55),(2,.8),(3,1.),(4,.8),(5,.55),(6,.3),(7,.18),(8,.1))); a=filt(a+.05*rng.normal(size=len(x)),240,3400); return fade(a*(.75+.25*np.clip(x/.2,0,1)),.035,.10)*.16
def brush(d=.30,lo=2500,hi=9500): x=np.arange(int(d*SR))/SR; return fade(filt(rng.normal(size=len(x)),lo,hi)*np.sin(np.pi*x/d)**1.3,.01,.05)
def ride(): x=np.arange(int(.5*SR))/SR; return fade((sum(np.sin(2*np.pi*f*x) for f in(3140,4270,5390,6830,8120))*.14+filt(rng.normal(size=len(x)),5000,12000)*.5)*np.exp(-x*9),.001,.05)
def strs(m,d,trem=0):
    x=np.arange(int(d*SR))/SR; o=0
    for c in(-.05,.0,.06): p=2*np.pi*hz(m+c)*x; o=o+sum(np.sin(p*k)/k**1.2 for k in range(1,8))
    o=o*2.2
    return fade(o*(1 if not trem else .55+.45*np.sin(2*np.pi*trem*x)),.12,.12)*.12
CH=[(36,(63,67,70,74)),(41,(63,68,72,75)),(38,(60,65,68,72)),(43,(59,65,68,75))]           # Cm9 Fm7 Dm7b5 G7b13
WALK=[(36,39,43,42),(41,44,48,47),(38,41,44,42),(43,41,38,37)]
ME=[(0,67,1.,None),(1.62,70,.38,67),(2,72,.62,None),(2.62,74,.38,None),(3,75,1.6,74),(5,74,.62,None),(5.62,72,.38,None),(6,68,1.7,None),(8,65,.62,None),(8.62,68,.38,None),(9,72,1.,None),(10.62,71,.38,None),(11,72,.62,None),(12,71,1.62,72),(13.62,68,.38,None),(14,67,1.8,65)]
def noir(t,L,g=1.,start=0,mel=1.,parts='bvdh',b0=BT):
    """plays from beat `start` of the tune for L seconds and stops dead"""
    m0=mu.copy(); mu[:]=0; B=b0; n=int(L/B)+1; sw=.64
    for i in range(n):
        q=i+start; bar=(q//4)%4; t0=t+i*B
        if i*B>=L: break
        if 'b' in parts: put(mu,bass(WALK[bar][q%4],min(.75,B*1.1)),t0,.36*g,-.1); q%4==3 and put(mu,bass(WALK[bar][3]+(-1 if bar!=1 else 1),.25),t0+sw*B,.18*g,-.1)
        if 'd' in parts:
            put(mu,brush(.34 if q%2==0 else .2),t0-.03,.11*g,.3); put(mu,ride(),t0,.075*g,.35); q%2 and put(mu,ride(),t0+sw*B,.05*g,.35); q%2 and put(mu,brush(.10,1500,8000),t0-.02,.18*g,.25)
        if 'v' in parts and q%4 in(0,): [put(mu,vibe(m),t0+sw*B*(q%8==4)+.012*k,.055*g,-.35) for k,m in enumerate(CH[bar][1])]
        if 'v' in parts and q%4==2: [put(mu,vibe(m,1.),t0+sw*B,.032*g,-.35) for m in CH[bar][1][1:]]
        if 'h' in parts and mel:
            for a,m,d,s0 in ME:
                r=a-(q%16)
                if 0<=r<1: put(mu,horn(m,d*B*.97,s0),t0+r*B,.30*g*mel,.12)
    i,j=int(t*SR),int((t+L)*SR); k=int(.03*SR); mu[j:]=0; j=min(j,N); mu[j-k:j]*=np.linspace(1,0,k)[:,None]; mu[:]+=m0
def sting(t,g=1.,ns=(36,48,51,55,58,62),d=1.6): [put(mu,vibe(m,d+.4),t+.012*i,g*.10,-.2+.08*i) for i,m in enumerate(ns)]; put(mu,bass(ns[0],1.2),t,g*.45); put(mu,ride(),t,g*.12,.3)
def trem(t,d,ns,g=.10): [put(mu,strs(m,d,9.5),t,g,.15) for m in ns]

def note(t,m,g=.10,pan=0.,d=1.8): put(mu,vibe(m,d),t,g,pan)
def low(t,m,g=.36,d=1.1): put(mu,bass(m,d),t,g,-.1)
def note(t,m,g=.10,pan=0.,d=1.8): put(mu,vibe(m,d),t,g,pan)
def low(t,m,g=.36,d=1.1): put(mu,bass(m,d),t,g,-.1)
def dun(t,d,ns,g=1.):
    """the whole pit orchestra"""
    x=X(.9); put(mu,fade(np.sin(2*np.pi*np.cumsum(62*np.exp(-x*7)+44)/SR)*np.exp(-x*4.5),.001,.1),t,1.1*g)
    for m in ns: put(mu,strs(m,d,0 if d<1 else 11)*np.linspace(1.15,.75,int(d*SR)),t-.10,.26*g); put(mu,horn(m,d*.95) if 50<m<70 else strs(m-12,d),t,.34*g if 50<m<70 else .16*g)
    sting(t,1.0*g,(ns[0],*ns),d)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
def finish(out_):
    duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]; dk=np.convolve(np.minimum(1,duck[:,0]*2),np.ones(3000)/3000,'same')[:,None]
    cr=room(np.stack([loud,np.roll(loud,int(.011*SR))],1),.5,.2)*(1-.70*dk); out=cr+room(fx,.4,.16)*.80*(1-.40*duck)+room(mu,.3,.10)*.50*(1-.42*duck)+room(vo,.35,.10)*1.08; out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',out_],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
    for s in SHOTS:
        i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vo[i:j,0])>.02; sn=''
        if on.sum()>2000: sn='voice over the rest while he speaks %.0f dB'%(db(vo[i:j][on])-db((cr+fx*.8*(1-.4*duck)+mu*.5*(1-.42*duck))[i:j][on]))
        print(s['id'],*(f'{n} {db(x[i:j]):.0f}' for n,x in(('voice',vo),('fx',fx*.8),('music',mu*.50),('chaos',cr))),sn)
