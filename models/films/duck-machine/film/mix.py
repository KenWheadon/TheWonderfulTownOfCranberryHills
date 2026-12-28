"""mix.py OUT.wav : DUCK MACHINE soundtrack. Voices and recorded effects; the lounge band, the strings and the Blue Danube (Strauss, public domain) are made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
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
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'b1':1.15,'g2':.8,'g1':.9}.get(n,1.),{'g':-.18,'d':.18}.get(n[0],0))

noise=lambda d:rng.normal(size=int(d*SR))
# ---- the room
rs=sfx('resto'); put(fx,fade(np.concatenate([rs]*4)[:N],.6,.4),0,.16)
# the band and the guests stop for nobody until the ducks: then it is very quiet
i0,i1=int(T('S14',.18)*SR),int(T('S21',0)*SR); fx[i0:i1]*=.35
Q=[('quack',.66,.24),('quack',3.50,.28),('duck',.78,.40),('duck',1.62,.44),('duck',2.42,.40),('duck',3.14,.36),('duck',3.90,.36)]
def quack(sh,t,g=.8,pan=0.,r=1.,k=None): n,s,d=Q[int(rng.integers(len(Q))) if k is None else k]; cut(n,s,d,T(sh,t),g,pan,r,.05)
def flap(sh,t,g=.5,pan=-.2,r=1.): cut('clang',.2,.5,T(sh,t),g*.35,pan,1.6*r,.3); cut('thud',.18,.3,T(sh,t),g*.8,pan,1.3*r,.1)
def pop(sh,t,g=.7,pan=-.1): flap(sh,t-.12,.45); cut('pop',4.40,.2,T(sh,t),g,pan,.8,.08); cut('whoosh',.72,.4,T(sh,t),.3*g,pan,1.1,.15)
def wings(sh,t,d,rate=11,g=.25,pan=0.):
    for i in range(int(d*rate)): put(fx,fade(filt(noise(.06),200,1800),.015,.03),T(sh,t+i/rate),g*(1-.5*i/(d*rate)),pan)
def ding(sh,t,f=1760,g=.2,pan=0.,d=1.2): x=np.arange(int(d*SR))/SR; put(fx,fade((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*5),.001,.1),T(sh,t),g,pan)
def beep(sh,t,f,d=.12,g=.12): x=np.arange(int(d*SR))/SR; put(fx,fade(np.sign(np.sin(2*np.pi*f*x))*.5,.003,.02),T(sh,t),g,-.2)
def rattle(sh,t,d,a,b,s=2.6): x=sfx('rattle')[int(s*SR):int((s+d)*SR)]; put(fx,fade(x*np.linspace(a,b,len(x)),.05,.04),T(sh,t),1.,-.1)
quack('S01',5.05,.13,-.3,1.,0)                                   # something in there
flap('S02',.30,.6); cut('pop',4.40,.2,T('S02',.34),.45); quack('S02',.62,.95,0,1.,2); quack('S02',.95,.95,0,1.08,3); cut('whoosh',.72,.4,T('S02',1.12),.35,0,1.3,.15); flap('S02',1.32,1.)
cut('bell',.45,1.6,T('S03',.0),.40,.5,o=.7)
for i in range(8): put(fx,fade(filt(noise(.07),150,1500)*np.exp(-np.arange(int(.07*SR))/SR*50),.001,.02),T('S03',.10+.2856*i),.40,.6-.05*i)   # flippers on a wooden floor
cut('rustle',.8,.5,T('S03',2.85),.18,.2); quack('S04',4.35,.12,-.3,1.1,0)
for i in range(11): put(fx,fade(filt(noise(.05),300,2200),.002,.03),T('S07',.12+.2992*i*.8),.16,.2)
cut('coins',2.42,.40,T('S08',.10),.7,-.1); beep('S08',.38,880); beep('S08',.52,1175); beep('S08',1.0,1568,.2)
x=np.arange(int(1.5*SR))/SR; m=np.sin(2*np.pi*98*x)+.5*np.sign(np.sin(2*np.pi*49*x))+.25*filt(noise(1.5),400,2500)*(.5+.5*np.sin(2*np.pi*13*x)); put(fx,fade(m,.04,.06),T('S08',.93),.11); cut('vend',4.64,1.3,T('S08',1.0),.35,o=.2)
quack('S08',1.12,.35,0,1.1,0); quack('S08',2.62,.5,0,.95,1)
pop('S09',.38,.9); wings('S09',.45,.4); cut('thud',.18,.4,T('S09',.92),.5,0,1.2); quack('S09',1.45,1.,0,1.,2); quack('S09',1.80,.95,0,.95,4)
quack('S10',.30,.70,.1,.85,3); quack('S10',.68,.85,.1,.80,5); cut('rustle',.8,.5,T('S10',.28),.20,.1)
quack('S11',4.72,.35,-.2,1.,0)
pop('S12',1.68,.9); cut('thud',.18,.4,T('S12',2.22),.5,0,1.2); quack('S12',2.65,1.,.1,.9,2); quack('S12',3.0,.9,.1,.92,3)
rattle('S13',.1,4.55,.08,.75,2.0)
for i in range(15): t=.35+4.2*(i/15)**.8; quack('S13',t,.10+.25*i/15,rng.uniform(-.5,.3),rng.uniform(.95,1.2))
for i,t in enumerate(np.cumsum([.9,.55,.45,.38,.32,.28,.25,.22,.2,.18])): beep('S13',t,740 if i%2 else 988,.10,.07+.006*i)
n=int(2.2*SR); x=np.arange(n)/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(50+90*(x/2.2)**2)/SR)+.4*filt(noise(2.2),60,500),.8,.01)*(x/2.2)**2,T('S13',2.5),.40)
# the burst, slowed right down
cut('boom',.34,2.4,T('S14',.12),1.0,0,.8,1.); cut('poof',.14,.9,T('S14',.14),.7,-.1,.5,.5); flap('S14',.12,1.2)
fl=fade(speed(sfx('flock')[int(3.8*SR):int(7.1*SR)],.70),.25,1.0); put(fx,fl,T('S14',.35),.30)
for i in range(20): t=.35+3.9*(i/20)**1.05; quack('S14',t,rng.uniform(.18,.40),rng.uniform(-.8,.8),rng.uniform(.42,.60))
for i in range(12): cut('whoosh',.72,.45,T('S14',.4+.33*i),.22,rng.uniform(-.7,.7),rng.uniform(.35,.55),.3)
cut('thud',.18,.4,T('S15',.10),.6,.4,.9); quack('S15',.30,.30,.5,1.,0); quack('S15',4.28,.35,-.4,.9,1)
quack('S16',1.05,.12,-.5,1.1,0)
cut('whoosh',.68,.5,T('S17',.42),.7,.1,.8,.2); cut('rustle',.8,.6,T('S17',.50),.40,.1)
for i in range(4): quack('S17',1.55+.17*i,.85,.1,(.78,.92,1.06,1.22)[i],2)
for i,r in enumerate((.78,.92,1.06,1.22,1.4)): quack('S17',2.75+.012*i,.42,-.4+.2*i,r,2)
for t in(.28,1.08): cut('whoosh',.75,.3,T('S19',t),.22,.1,1.2,.1)
put(fx,fade(filt(noise(.09),500,3500),.02,.04),T('S20',1.42),.18); 
for i,m in enumerate((2093,2637,3136,3951)): ding('S20',1.50+.09*i,m,.055,.1)
rattle('S20',2.45,1.18,.25,.75,3.4); beep('S20',2.7,988,.08,.07); beep('S20',3.0,988,.08,.07); beep('S20',3.3,988,.08,.07)
cut('clang',.2,1.,T('S20',3.60),.50,-.2,.8,.4); flap('S20',3.64,.9); cut('pop',4.4,.2,T('S20',3.68),.6); cut('crunch',1.14,.5,T('S20',4.07),.50,0,1.2,.1); cut('rustle',1.66,.4,T('S20',4.05),.7); ding('S20',4.30,2093,.22)
cut('crunch',2.62,.16,T('S22',.35),.35,0,1.2,.05); cut('rustle',1.66,.4,T('S22',.25),.5)
quack('S22',3.35,1.,0,1.,2); quack('S22',3.70,1.,0,.86,3)
# ---- the band: a slow lounge swing on piano, upright bass and brushes
hz=lambda m:440*2**((m-69)/12); BPM=96; B=60/BPM
def pno(m,d,g=1.): t=np.arange(int(d*SR))/SR; f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.4+.9*k))/k**1.25 for k in range(1,8)),.003,.08)*g
def bs(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*2.),.005,.06)
def strg(m,d,g=1.,a=.12):
    t=np.arange(int(d*SR))/SR; o=0
    for dt in(-.06,.0,.07): f=hz(m+dt); p=2*np.pi*np.cumsum(f*(1+.005*np.sin(2*np.pi*(5.3+dt*4)*t+dt*20)))/SR; o=o+sum(np.sin(k*p+k*dt*30)/k**1.35 for k in range(1,9))
    return fade(o/3,min(a,d/3),min(.18,d/3))*g
CH=[(41,(57,60,64,67)),(38,(56,60,66,71)),(43,(58,62,65,69)),(36,(58,64,69,74))]      # F maj9, D7 alt, G min9, C13
ME=[(0,72),(.67,74),(1,76),(2.67,72),(4,75),(4.67,74),(5,72),(6.67,69),(8,70),(8.67,72),(9,74),(10.67,77),(12,76),(12.67,74),(13,70),(14.67,67)]
def swing(L,lead=1.,start=0):
    o=np.zeros((int(L*SR)+4*SR,2))
    def ad(a,t,g,p=0.):
        if t<L: i=int(t*SR); o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/(4*B))+1):
        r,c=CH[(b+start)%4]; nx=CH[(b+start+1)%4][0]; t0=b*4*B
        for q,m in enumerate((r,r+7,r+4 if (b+start)%4 in(0,1,3) else r+3,nx+1)): ad(bs(m,.9),t0+q*B,.36)
        for q in((.67,2.67) if b%2==0 else (1.,2.67)): [ad(pno(m,1.1),t0+q*B,.050,.25) for m in c]
        for q in(0,1,1.67,2,3,3.67): ad(fade(filt(noise(.16),3000,9000),.03,.10),t0+q*B,.045*(1.4 if q in(1,3) else 1),-.35)
    if lead:
        for k in range(int(L/(16*B))+1):
            for q,m in ME: ad(pno(m,1.6),(k*16+((q-start*4)%16))*B,.13*lead,-.15)
    return o[:int(L*SR)]
def tune(a,b,g=1.,lead=1.,start=0,o=.03):
    x=swing(b-a,lead,start)*g; m=int(o*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:400]*=np.linspace(0,1,400)[:,None]; i=int(a*SR); x=x[:N-i]; mu[i:i+len(x)]+=x
def stop(t): x=np.arange(int(.3*SR))/SR; put(mu,fade(filt(noise(.3),700,5000)*np.abs(np.sin(2*np.pi*(6*x+9*x*x)))*np.exp(-x*5)+.6*np.sin(2*np.pi*np.cumsum(620*np.exp(-x*7)+60)/SR),.002,.08),t,.20)
def chord(sh,t,ns,d=1.6,g=.07): [put(mu,pno(m,d),T(sh,t+.012*i),g) for i,m in enumerate(ns)]
tune(T('S01',0),T('S02',.28)); stop(T('S02',.28)); chord('S02',2.75,(53,57,60,64),.55)
tune(T('S03',0),T('S08',0),1.,1.,0,.05); tune(T('S08',0),T('S09',.30),.8,0,1); stop(T('S09',.30))
tune(T('S09',4.55),T('S10',.26),.7,0,0); stop(T('S10',.26)); tune(T('S10',1.35),T('S11',2.30),.85,.8,2,.25)
tune(T('S12',.0),T('S12',1.60),.8,0,1); stop(T('S12',1.60))
for i in range(23): put(mu,strg(45+(i//5)+(i%2),.22,1.,.02),T('S13',.15+.195*i),.05+.004*i)               # nerves
# everything he has, to the Blue Danube (Strauss, 1866), played by us
W=.300; t0=.42
for q,m,d in((0,62,1),(1,66,1),(2,69,1),(3,69,2),(5,81,1),(6,81,2),(8,78,1),(9,78,2)): 
    d*=1.0; [put(mu,strg(m+o,W*d*1.1,1.,.05),T('S14',t0+W*q),g,p) for o,g,p in((0,.17,-.2),(12,.08,.2))]
for q,m,d in((11,62,1),(12,62,1),(13,66,1),(14,69,3)): [put(mu,strg(m+o,W*d*1.1,1.,.05),T('S14',t0+W*q),g*(1. if q<14 else 1.1),p) for o,g,p in((0,.17,-.2),(12,.08,.2))]
for b in range(5):
    q=3*b; put(mu,bs(38 if b%2==0 else 45,.9),T('S14',t0+W*q),.42)
    for k in(1,2): [put(mu,strg(m,W*.7,1.,.03),T('S14',t0+W*(q+k)),.05,.3) for m in(57,62,66)]
# the truth, tenderly; then the kiss
def line(sh,t,L,g=.11,f=strg):
    for m,d in L: put(mu,f(m,d*1.08),T(sh,t),g); t+=d
chord('S15',2.0,(53,60,64,69),2.6,.05); chord('S16',1.3,(50,57,60,65),2.4,.05)
[put(mu,strg(m,2.4,1.,.7),T('S16',1.4),.028) for m in(53,57,60,65)]; [put(mu,strg(m,1.45,1.,.02),T('S17',.44),.05) for m in(48,55,60,64,67,72)]
for i,m in enumerate((60,64,67,72,76,79,84)): put(mu,pno(m,1.5),T('S17',.42+.045*i),.10)
chord('S18',.1,(50,56,59,65),2.6,.05); chord('S19',.2,(48,54,57,63),1.5,.05)
line('S20',.05,[(72,.45),(74,.45),(76,.50),(81,1.05)],.14); line('S20',.05,[(60,.45),(58,.45),(60,.50),(65,1.05)],.10); [put(mu,strg(m,1.0,1.,.08),T('S20',1.45),.07) for m in(41,53,57,60,64,69)]
for i,m in enumerate((65,69,72,76,81,84)): put(mu,pno(m,1.4),T('S20',1.45+.05*i),.09)
[put(mu,strg(m,1.25,1.,.35),T('S20',4.32),.045) for m in(53,60,65,69,72,77)]; chord('S20',4.32,(65,69,72,77,81),1.6,.08)
tune(T('S21',.55),T('S22',.80),.8,1.,0,.10); stop(T('S22',.80))
for t,ns in((4.05,(58,64,69,74)),(4.32,(53,57,60,64,69,77))): chord('S22',t,ns,.8,.12); put(mu,bs(36 if t<4.2 else 29+12,.6),T('S22',t),.45)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.5*duck)+room(mu,.3,.10)*.66*(1-.55*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.66))))
