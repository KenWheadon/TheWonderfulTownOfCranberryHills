"""mix.py OUT.wav : THE CUT soundtrack. Voices and recorded effects; all music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; CARD=3.4; N=int((TOTAL+CARD)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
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
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'b1':1.1,'h1':1.05}.get(n,1.),0)
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)

# ---- the room
rm=sfx('room'); L=int(START['S39']*SR+4.75*SR); rm=np.concatenate([rm]*6)[:L]; put(fx,fade(rm,.8,.02),0,.05)
def bang(t,g=1.,pan=0.): cut('revolver',0,2.6,t,1.35*g,pan,1.,1.6); x=np.arange(int(.35*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(95*np.exp(-x*16)+38)/SR)*np.exp(-x*9),.001,.1),t,.9*g)
def pasta(t,g=1.,pan=0.):      # the body turns, stands a moment, slumps; then sauce, then meatballs
    cut('spag',.95,.75,t+.34,1.0*g,pan,1.,.2); cut('spag',.1,.45,t+.05,.45*g,pan,1.3,.1); cut('spag',2.05,.5,t+1.0,1.1*g,pan,.85,.2)
    for i in range(4): cut('flop',2.45,.25,t+1.32+.09*i,.35*g,pan,1.3+.1*i,.1)
def tongue(s,out,hit,gone,g=1.):
    cut('tongue',.05,.3,T(s,out),.9*g,.3); cut('tongue',.5,.25,T(s,hit),1.*g,-.1); cut('tongue',.05,.25,T(s,gone),.7*g,.3,1.25)
def shing(s,t,g=1.): cut('shing',.05,1.2,T(s,t),1.*g,0,1.,.9); cut('sword',2.9,.7,T(s,t),.6*g); cut('thud',.18,.3,T(s,t+.03),.8*g,0,1.2)
cut('cards',.05,.75,T('S01',6.5),.35,.1); cut('cards',.05,.6,T('S02',2.3),.40,-.1)
cut('sword',.65,1.2,T('S04',.95),1.0,-.3,1.,.4); shing('S05',.33,1.15); [cut('cards',.75,.12,T('S05',.52+.05*i),.25) for i in range(3)]
tongue('S06',1.18,1.34,1.46); cut('tongue',2.15,.35,T('S07',.03),1.2); cut('rustle',.8,.3,T('S06',1.40),.25)
cut('door',.2,2.3,T('S09',-.6),.45,0,1.,.4); [cut('boots',2.05,.4,T('S09',q),.55,0,.95) for q in(.35,.95)]
for i,q in enumerate((.05,.12,.16)): cut('rustle',.8,.25,T('S10',q),.2,-.4+.4*i,1.3)
cut('rustle',.8,.45,T('S12',1.45),.35); bang(T('S12',2.75),1.05); pasta(T('S12',2.75),.9,-.3)
cut('spag',2.05,.4,T('S13',.2),.25,-.6,.8)
cut('scrape',.4,.75,T('S14',2.35),.16,0,1.5,.3); cut('cards',.75,.12,T('S14',3.15),.4)
shing('S16',.24,1.1); tongue('S17',1.16,1.32,1.44)
for i in range(4): cut('rustle',.8+.1*i,.16,T('S18',.05+.2*i),.45,0,1.2)
cut('rustle',.8,.5,T('S19',.45),.35,-.5); put(fx,fade(noise(.02,1500,7000),.001,.01),T('S19',.86),.9,-.5); put(fx,fade(noise(.03,900,5000),.001,.01),T('S19',.94),1.,-.5)
for q,p in((1.35,.2),(1.55,.45),(1.75,.7)): cut('cards',.05,.32,T('S19',q-.02),.75,p,1.5)
cut('sword',.65,1.,T('S19',1.2),.6,.5,1.2,.4)
cut('croak',1.5,1.1,T('S22',.15),.55,.1,.9,.4); [cut('spag',2.1,.10,T('S23',q),.4,0,2.2,.04) for q in(.45,.86)]
cut('croak',1.7,.7,T('S26',.0),.25,0,.8,.3)
# ---- cards through the air
for i in range(16): cut('cards',.05+.04*(i%8),.12,T('S27',.12+.055*i),rng.uniform(.3,.7),rng.uniform(-.8,.8),rng.uniform(1.2,1.9),.05)
for i in range(12): cut('whoosh',.72,.28,T('S27',.55+.17*i),rng.uniform(.2,.5),rng.uniform(-.9,.9),rng.uniform(1.4,2.2),.1)
cut('thud',.18,.12,T('S28',1.05),.5,.1,2.4,.05)
for q in(.40,1.10,1.70): bang(T('S28',q),1.0,-.15)
bang(T('S29',.35),.30,.1); bang(T('S29',1.05),.30,.1); pasta(T('S29',.35),1.,.1); pasta(T('S29',1.05),.95,.5); cut('tap',.4,.10,T('S29',1.95),.5,.1,1.4,.05)
tongue('S30',.22,.45,9.,1.1); x=np.arange(int(.85*SR))/SR; put(fx,fade(np.tanh(2*np.sin(2*np.pi*np.cumsum(170+90*x+12*np.sin(2*np.pi*19*x))/SR))*(.4+.6*x),.05,.02),T('S30',.52),.09)      # a rubbery strain
bang(T('S30',1.40),1.05,-.4); cut('spag',.1,.5,T('S30',1.5),.8,0,1.2,.2); cut('spag',.95,.5,T('S31',.02),.35,0,1.4,.2); pasta(T('S31',2.15),1.1)
cut('whoosh',.6,.6,T('S32',.1),.5,-.2,.8,.2); bang(T('S32',.85),1.,-.1); cut('spag',.95,.6,T('S32',1.0),.9,-.2,1.3,.2); cut('spag',2.05,.4,T('S32',1.5),.5,-.2,1.2,.2)
cut('spag',2.05,.25,T('S33',.8),.3,0,1.4)
bang(T('S35',.55),1.1); pasta(T('S35',.55),1.15); put(fx,fade(noise(.05,600,3000)*np.exp(-np.arange(int(.05*SR))/SR*60),.001,.02),T('S35',2.05),.7)
cut('rustle',.8,.45,T('S36',.05),.4,.2); cut('rustle',.8,.3,T('S36',1.8),.3,.2,1.5)
cut('rustle',.8,.4,T('S37',1.32),.3); put(fx,fade(noise(.03,900,5000),.001,.01),T('S37',1.62),.9); bang(T('S37',2.02),1.1); pasta(T('S38',-.45),.55,-.4)
cut('spag',2.1,.35,T('S38',1.7),.2,.2,.8); cut('rustle',.8,.35,T('S39',.95),.35); cut('spag',.95,.7,T('S39',1.2),.7,0,1.2,.25)
put(fx,fade(noise(.03,900,5000),.001,.01),T('S39',3.72),.9); bang(T('S39',4.75),1.15); pasta(T('S39',4.75),.7)
# ---- music, all made here: a slow bar-room blues for the frogs, and a spaghetti western for the standoff
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d,br=.5,dec=.9965):
    n=int(SR/hz(m)); L=int(d*SR); o=np.empty(L); buf=filt(rng.normal(size=max(n,16)*4),0,2500+6000*br)[:n]; buf/=abs(buf).max()+1e-9; k=0
    while k<L: m_=min(n,L-k); o[k:k+m_]=buf[:m_]; buf=dec*(.5*buf+.5*np.roll(buf,1)) if br<.8 else dec*(.78*buf+.22*np.roll(buf,1)); k+=n
    return fade(o,.001,.04)
def strings(notes,d): t=np.arange(int(d*SR))/SR; return fade(filt(sum(2*((hz(m)*(1+c)*t+.3*m+c*900)%1)-1 for m in notes for c in(-.0025,.0,.0031)),60,1500),.35,.5)
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x

def ad_(o,L):
    def ad(a,t,g,p=0.):
        i=int(t*SR)
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    return ad
def koto(m,d=1.6): return filt(pluck(m,d,.9,.995),150,6000)
def noir(L,tune=True):
    """walking bass, brushes, a few plucked notes"""
    B=60/84; o=np.zeros((int(L*SR)+4*SR,2)); ad=ad_(o,L); W=[33,36,40,39,38,41,45,44,33,40,43,45,40,38,35,32]; K=[(1.5,69),(1.75,72),(2,76),(3.5,74),(5,72),(5.5,69),(7,65),(7.5,64),(9.5,69),(10,72),(10.25,74),(10.5,76),(12,75),(13,71),(14.5,68)]
    for b in range(int(L/B)+1):
        ad(filt(pluck(W[b%16],.75,.35),40,700),b*B,1.0); x=np.arange(int(.32*SR))/SR; ad(fade(filt(rng.normal(size=len(x)),2500,9000)*np.sin(np.pi*x/.32)**2,.02,.05),b*B,.045,.3)
        if b%2: ad(fade(filt(rng.normal(size=int(.09*SR)),5000,14000)*np.linspace(1,0,int(.09*SR)),.001,.03),b*B,.10,.35); ad(fade(filt(rng.normal(size=int(.05*SR)),5000,14000),.001,.03),(b+.66)*B,.05,.35)
    if tune:
        for r in range(int(L/(16*B))+1):
            for q,m in K: ad(koto(m),(r*16+q)*B,.34,-.25)
    return o[:int(L*SR)]
def whistle(m,d,m0=None):
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.006*np.sin(2*np.pi*5.6*x)*np.clip(x/.25,0,1)); f=f+(hz(m0 if m0 else m-1)-hz(m))*np.exp(-x*32); q=np.sin(2*np.pi*np.cumsum(f)/SR); return fade(q+.05*band(rng.normal(size=len(x)),hz(m)*1.0,400)*3,.03,.08)
def bellnote(m,d=3.5): x=np.arange(int(d*SR))/SR; f=hz(m); return fade(sum(g*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for r,g,k in((.5,.5,.7),(1,1,.9),(1.19,.6,1.3),(1.5,.4,1.7),(2,.6,2.),(2.74,.3,3.),(3.76,.2,4.5))),.002,.4)
def twang(m,d=1.4): a=filt(pluck(m,d,.95,.997),110,3200); x=np.arange(len(a))/SR; return np.tanh(a*(1+.35*np.sin(2*np.pi*5.5*x))*2)
lay(noir(START['S05']+.33),0,.62,.6,.02)
put(mu,koto(57,2.),T('S08',4.15),.35); put(mu,koto(52,2.),T('S08',4.45),.28)
put(mu,bellnote(45),T('S09',.25),.30); [put(mu,twang(m,2.2),T('S09',q),.24) for q,m in((.95,40),(1.10,47),(1.25,52))]
lay(noir(T('S12',2.72)-T('S10',0),False),START['S10'],.42,.2,.02)
lay(noir(T('S16',.24)-T('S14',.1),False),T('S14',.1),.42,.3,.02)
# the standoff: a low drone, a bell, a whistled tune, a clock that will not hurry
a,b=T('S19',.35),T('S26',.05); D=b-a; x=strings((33,40,45),D); x=x/abs(x).max(); put(mu,x*(.4+.6*np.linspace(0,1,len(x))),a,.17); x=strings((69,70),T('S26',.05)-T('S23',0)); x=x/abs(x).max(); put(mu,x*np.linspace(.1,1,len(x))**1.5,T('S23',0),.09)
for q in np.arange(0,D-1.5,3.0): put(mu,bellnote(45),a+q,.26)
WH=[(1.5,1.0,69),(2.5,.35,76),(2.85,.35,74),(3.2,1.3,76),(4.7,.4,72),(5.1,.4,74),(5.5,1.4,69),(7.2,.4,67),(7.6,.4,69),(8.0,.5,72),(8.5,1.5,71)]
for i,(q,d,m) in enumerate(WH):
    if q+d<D: put(mu,whistle(m+12,d+.12,WH[i-1][2]+12 if i else None),a+q,.17,.1)
for q,m in((.2,45),(3.2,45),(3.38,52),(3.56,57),(5.6,41),(5.78,48),(8.6,40),(8.78,47),(8.96,52)): put(mu,twang(m,1.8),a+q,.20,-.35)
for q in np.arange(0,D,.75): put(mu,fade(noise(.018,2500,8000),.001,.008),a+q,.16,.4)
# the shooting: guitar at a gallop, drums, a trumpet
def gallop(L):
    B=60/168; o=np.zeros((int(L*SR)+4*SR,2)); ad=ad_(o,L); R=[45,45,41,43,45,45,40,40]; kick=lambda:(lambda x:fade(np.sin(2*np.pi*np.cumsum(120*np.exp(-x*26)+45)/SR)*np.exp(-x*12),.001,.03))(np.arange(int(.25*SR))/SR); TR=[(0,1,76),(1,.5,74),(1.5,.5,72),(2,1.8,74),(4,1,72),(5,.5,71),(5.5,.5,69),(6,1.8,71),(8,.7,69),(8.7,.6,72),(9.3,.6,76),(10,3,81)]
    for b in range(int(L/(2*B))+1):
        r=R[b%8]; t0=b*2*B
        for q in(0,.5,.75,1,1.5,1.75): ad(twang(r+(7 if q in(.75,1.75) else 0),.3),t0+q*B,.22,-.35)
        ad(filt(pluck(r-12,.5,.3),40,420),t0,.8); ad(kick(),t0,.6); ad(kick(),t0+1.5*B,.35); x=np.arange(int(.14*SR))/SR; ad(fade(filt(rng.normal(size=len(x)),900,8000)*np.exp(-x*26),.001,.03),t0+B,.30,.1)
    for q,d,m in TR:
        x=np.arange(int(d*B*SR))/SR; f=hz(m)*(1+.007*np.sin(2*np.pi*6*x)*np.clip(x/.15,0,1)); p=2*np.pi*np.cumsum(f)/SR; ad(fade(filt(np.tanh(1.6*sum(np.sin(k*p)/k for k in range(1,7))),300,3800),.02,.05),q*B,.17,.2)
    return o[:int(L*SR)]
lay(gallop(T('S30',1.40)-T('S27',.05)),T('S27',.05),.62,.005,.015)
put(mu,twang(40,2.2),T('S31',.05),.12)
x=strings((33,40),T('S34',2.9)-T('S33',.1)); put(mu,x/abs(x).max(),T('S33',.1),.10); put(mu,bellnote(45),T('S33',.15),.16); put(mu,bellnote(45),T('S34',.1),.20)
[put(mu,twang(m,2.6),T('S35',2.05+.05*i),.22,-.2) for i,m in enumerate((33,40,45,52,57))]
lay(noir(T('S37',.55)-T('S36',.3),True),T('S36',.3),.34,.2,.03)
c=T('S38',.15); WE=[(0,.9,69),(.9,.35,76),(1.25,.35,74),(1.6,1.2,76),(3.1,.4,72),(3.5,.4,74),(3.9,1.1,69)]
for i,(q,d,m) in enumerate(WE): put(mu,whistle(m+12,d+.1,WE[i-1][2]+12 if i else None),c+q,.13,.1)
for q,m in((0,45),(.18,52),(1.6,41),(1.78,48),(3.1,40),(3.28,47)): put(mu,twang(m,1.8),c+q,.15,-.35)
# the end card
e=TOTAL; [put(mu,twang(m,3.),e+.35+.06*i,.24,-.2) for i,m in enumerate((33,40,45,49,52,57))]; put(mu,bellnote(57),e+.35,.18); put(mu,whistle(93,1.5,88),e+.9,.10,.1)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.85*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
