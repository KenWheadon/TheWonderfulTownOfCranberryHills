"""mix.py OUT.wav : DUTY FREE soundtrack. Voices and recorded effects; all music is made here."""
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
SH={s['id']:s for s in SHOTS}; END=lambda i:START[i]+SH[i]['s']
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'b1':1.1,'g2':1.1}.get(n,1.),0)
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)


# ---- the places: hideout, open road, street, mall
def bed(n,a,b,g,lo=0,hi=20000):
    x=sfx(n)[int(.3*SR):-int(.3*SR)]; L=int((b-a)*SR); k=int(.4*SR); o=x.copy()
    while len(o)<L: y=x.copy(); y[:k]*=np.linspace(0,1,k); o[-k:]*=np.linspace(1,0,k); o=np.concatenate([o[:-k],o[-k:]+y[:k],y[k:]])
    put(fx,fade(filt(o[:L],lo,hi),.12,.12),a,g)
def murmur(a,b,g):      # a mall: many far voices, none of them a word
    bed('crowd',a,b,g,180,1500)
bed('room',0,END('S04'),.05); bed('room',START['S46'],END('S52'),.05)
bed('wind',START['S05'],END('S14'),.16,0,2500); bed('birds',START['S05'],END('S14'),.05)
for a,b in(('S15','S23'),('S36','S45'),('S53','S53')): bed('street',START[a],END(b),.30)
murmur(START['S24'],END('S35'),.10); bed('room',START['S24'],END('S35'),.05)
# ---- the card trick, far behind everything that is said
def far(n,t,g,pan,w=None,d=None,lim=9e9):
    a=load('vo/'+n) if w is None else sfx(n)[int(w*SR):int((w+d)*SR)]
    if w is None: a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17
    if t<lim[0]: a=a[int((lim[0]-t)*SR):]; t=lim[0]
    a=a[:max(0,int((lim[1]-t)*SR))]
    if len(a)>3600: put(fx,fade(filt(a,250,3200),.03,.05),t,g,pan)
for s in SHOTS:
    if 'scam' not in s: continue
    z=START[s['id']]-s['scam']['tau']; L=(START[s['id']],END(s['id'])); P=.45
    for n,q in(('d1',.1),('d2',2.7),('m2',5.9),('m3',8.5)): 
        if s['scam']['who'] in 'mwx' or n[0]=='d': far(n,z+q,.30,P,lim=L)
    far('cards',z+.3,.22,P,.05,.75,L); far('shing',z+4.95,.45,P,.05,1.2,L); far('sword',z+5.,.3,P,2.9,.7,L); far('thud',z+5.02,.5,P,.18,.3,L); far('tongue',z+7.2,.45,P,.05,.3,L); far('tongue',z+7.38,.5,P,.5,.25,L); far('gulp',z+7.75,.40,P,.1,.8,L)
# ---- what happens in front
def steps(a,b,every,g,pan=0.):
    for i,q in enumerate(np.arange(a,b,every)): cut('boots',2.05 if i%2 else .95 if 0 else 2.05,.3,q,g*(1 if i%2 else .8),pan+(.1 if i%2 else -.1),1.05+.06*(i%2))
cut('rattle',.3,.35,T('S02',.40),.45); cut('chain',.4,.2,T('S02',.34),.35,0,1.4); cut('door',.2,.8,T('S02',.45),.22,0,1.7,.2)
steps(T('S05',.15),END('S05'),.52,.45); steps(T('S05',.32),END('S05'),.55,.28,-.3)
cut('croak',1.5,1.,T('S07',1.55),.40,-.4,1.35,.3); cut('chain',.4,.2,T('S09',.05),.35,0,1.4); cut('rustle',.8,.4,T('S10',.35),.35); cut('rustle',.8,.35,T('S14',.25),.35)
cut('rustle',.8,.3,T('S15',1.),.3); cut('rustle',.8,.45,T('S19',.4),.4,-.2); cut('rustle',.8,.35,T('S21',.2),.5,-.2,1.3); cut('rustle',.8,.3,T('S22',.4),.3)
cut('tap',.4,.10,T('S25',1.85),.9,-.05,1.2,.05); cut('hum',.4,.75,T('S25',1.9),.12,0,1.2,.4)
x=np.arange(int(1.3*SR))/SR; put(fx,fade(filt(np.tanh(2*np.sin(2*np.pi*np.cumsum(95+150*np.sin(np.pi*x/1.35)**.8)/SR)),0,900),.05,.15),T('S27',0),.13,-.5); cut('squeal',.3,.35,T('S27',1.05),.12,-.3,1.3,.2)
cut('rustle',.8,.3,T('S30',.2),.2); [cut('croak',1.7,.5,T(a,b),.18,-.3,1.4,.2) for a,b in(('S34',.2),('S40',.02),('S50',1.4))]
cut('door',.2,.6,T('S39',.1),.20,0,2.,.2); cut('pop',.05,.3,T('S39',.25),.4); cut('rustle',.8,.5,T('S42',.35),.45)
cut('tongue',.05,.3,T('S42',2.55),1.,.6); cut('whoosh',.6,.4,T('S42',2.55),.7,.2,1.4,.15); cut('impact',.05,.5,T('S42',2.90),.45,-.6,1.3,.3); cut('tongue',.5,.25,T('S42',2.90),1.1,-.6)
def strain(t,d,g): x=np.arange(int(d*SR))/SR; put(fx,fade(np.tanh(2*np.sin(2*np.pi*np.cumsum(150+30*x+10*np.sin(2*np.pi*17*x))/SR)),.05,.05),t,g)
strain(T('S42',3.0),1.25,.045); strain(START['S43'],2.15,.045); strain(START['S44'],2.45,.05); strain(START['S45'],.28,.07)
cut('tongue',.05,.25,T('S45',.30),1.1,.0,1.25); cut('thud',.18,.3,T('S45',.46),1.,.1,1.3); cut('gulp',.1,.8,T('S45',.55),.5,.1)
cut('rustle',.8,.3,T('S48',.2),.3,.2); cut('gulp',.1,.6,T('S49',.15),.6,.1,.8)
for i in range(46): q=.85+2.1*i/46; cut('flop',2.45,.2,T('S49',q),rng.uniform(.18,.4),rng.uniform(-.2,.2),rng.uniform(1.1,1.8),.06); cut('cards',.75,.10,T('S49',q+.02),rng.uniform(.15,.35),rng.uniform(-.2,.2),rng.uniform(.6,.9),.05)
cut('flop',2.45,.25,T('S49',3.25),.5,0,1.1); bed('cricket',START['S50'],T('S51',.35),.07)
for q in np.arange(.15,4.2,.31): cut('rustle',.8+.1*(int(q*10)%4),.14,T('S53',q),.26,rng.uniform(-.7,.7),1.2)
for s in SHOTS:       # the till rings twice: the shop's price, then theirs
    if 'price' in s: t=s['price'][3]; cut('tap',.4,.10,T(s['id'],t),.6,0,1.1,.05); cut('register',.05,1.3,T(s['id'],t+.55),.55,0,1.,.5)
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
def sneak(L,var=0):
    """tiptoeing: plucked strings, finger snaps, and a tune that thinks nobody can hear it"""
    B=60/116; o=np.zeros((int(L*SR)+4*SR,2)); ad=ad_(o,L); W=[33,40,36,40,34,41,37,41,33,40,36,40,32,40,35,38]; K=[(0,57),(.66,60),(1,63),(1.66,64),(3,69),(4,58),(4.66,61),(5,64),(5.66,65),(7,70),(8,69),(8.66,68),(9,67),(9.66,66),(10,65),(11,64),(12,68),(12.66,71),(13,74),(14,76),(15,64)]
    for b in range(int(L/B)+1):
        ad(filt(pluck(W[b%16],.32,.4,.990),45,900),b*B,1.05); ad(filt(pluck(W[b%16]+12,.2,.6,.985),100,2500),b*B,.35,-.2)
        if b%2: x=np.arange(int(.06*SR))/SR; ad(fade(filt(rng.normal(size=len(x)),1400,5200)*np.exp(-x*75),.001,.02),b*B,.42,.35)
    for r in range(int(L/(16*B))+1):
        for q,m in K: a=pluck(m+12,.28,.7,.988); ad(filt(a,200,5000),(r*16+q)*B,.42,.15); ad(filt(pluck(m,.28,.6,.988),120,3000),(r*16+q)*B,.30,-.3)
    return o[:int(L*SR)]
def caught(t,g=.34): put(mu,filt(pluck(33,1.4,.5),40,900),t,g*2); put(mu,koto(46,1.6),t,g*.6)          # the tune stops: somebody has spoken to them
def play(a,b): lay(sneak(b-a),a,.52,.01,.02); caught(b)
lay(noir(START['S05']+.02),0,.55,.6,.02); put(mu,koto(57,2.),T('S02',1.62),.4); put(mu,koto(45,2.),T('S02',1.62),.4)
play(START['S05'],T('S06',.25)); play(T('S14',.4),T('S16',.18)); play(T('S23',1.05),T('S24',.95)); play(T('S26',1.4),T('S27',1.05)); play(T('S35',.62),T('S36',1.12))
put(mu,koto(57,2.),T('S42',.15),.25); put(mu,koto(52,2.),T('S42',.45),.2); put(mu,bellnote(45),T('S42',2.93),.16)
lay(sneak(START['S46']-T('S45',.5)),T('S45',.5),.5,.01,.03)
lay(noir(T('S49',.05)-START['S46'],False),START['S46'],.42,.02,.15)
put(mu,koto(45,2.),T('S51',3.0),.35); put(mu,koto(52,2.),T('S51',3.12),.3)
lay(sneak(END('S53')-START['S53']),START['S53'],.45,.01,.02)
# the end card
e=TOTAL; [put(mu,twang(m,3.),e+.35+.06*i,.24,-.2) for i,m in enumerate((33,40,45,49,52,57))]; put(mu,bellnote(57),e+.35,.18); put(mu,koto(69,2.),e+1.0,.2)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.85*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
