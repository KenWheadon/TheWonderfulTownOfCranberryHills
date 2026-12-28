"""mix.py OUT.wav : ON MY BREAK soundtrack. Voices and recorded effects; all music is made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,END_AT
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; CARD=3.6; N=int((TOTAL+CARD)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
SH={s['id']:s for s in SHOTS}; END=lambda i:START[i]+SH[i]['s']
for s in SHOTS:
    for n,t in s.get('vo',[]):
        a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; far=s['id']=='S46'; put(vo,fade(filt(a,150,3800) if far else a,.005,.05),T(s['id'],t),{'S02':.8,'S54':.75,'S46':.55}.get(s['id'],1.) if n=='s1' else 1.12 if n in('u1','l1') else 1.,-.15 if far else 0)
# ---- the places
def bed(n,a,b,g,lo=0,hi=20000,fi=.12):
    x=sfx(n)[int(.3*SR):-int(.3*SR)]; L=int((b-a)*SR); k=int(.4*SR); o=x.copy()
    while len(o)<L: y=x.copy(); y[:k]*=np.linspace(0,1,k); o[-k:]*=np.linspace(1,0,k); o=np.concatenate([o[:-k],o[-k:]+y[:k],y[k:]])
    put(fx,fade(filt(o[:L],lo,hi),fi,.12),a,g)
bed('room',0,END('S14'),.06); bed('room',START['S43'],END('S55'),.06); bed('room',START['S15'],END('S23'),.05); bed('cricket',START['S15'],END('S23'),.05); bed('cricket',START['S54'],END('S54'),.03)
bed('alarm',0,T('S04',.62),.30,0,6000,.3); put(fx,fade(filt(sfx('alarm')[SR:SR+30000],0,900)*np.exp(-np.arange(30000)/SR*6),.002,.2),T('S04',.62),.18)
bed('crowd',START['S24'],END('S33'),.10,180,1500); bed('room',START['S24'],END('S33'),.05); bed('street',START['S34'],END('S42'),.28)
def tick_clock(a,b):
    for i,q in enumerate(np.arange(a+.3,b,1.)): cut('tap',.4,.05,q,.10,.4,1.9 if i%2 else 1.6,.03)
tick_clock(START['S15'],END('S23'))
# ---- him: the wet noise of flat-out flight
def crawl(a,b,g=.35): bed('slime',a,b,g,60,7000,.1)
crawl(START['S01'],T('S04',.55),.40); crawl(START['S14'],END('S14')); crawl(START['S15'],T('S15',2.4)); crawl(START['S24'],END('S24'),.3); crawl(START['S34'],T('S34',2.2),.3); crawl(T('S46',.2),END('S46'),.28); crawl(T('S54',2.6),END('S54'),.45); crawl(T('S55',4.4),END('S55'),.45)
def boing(t,up=1,g=.12):     # stalks shooting up
    x=np.arange(int(.34*SR))/SR; f=(260+520*np.minimum(1,x/.16)**.7) if up else (760-420*np.minimum(1,x/.2)); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*17*x)*np.exp(-x*6)))/SR)*np.exp(-x*9),.003,.08),t,g)
def blink(t,g=.05): x=np.arange(int(.05*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(900-7000*x)/SR)*np.exp(-x*70),.001,.02),t,g)
boing(T('S04',.45)); boing(T('S15',2.7)); boing(T('S21',1.65)); boing(T('S42',.1),1,.09); boing(T('S46',3.6)); [blink(T(i,b)) for i,L in(('S13',(.8,)),('S30',(.5,.8)),('S49',(.8,1.1,1.3,1.5)),('S48',(1.2,2.3)),('S39',(.35,2.3))) for b in L]
# ---- everything else
[cut('boots',2.05,.3,T('S03',q),.45*g,-.2,1.05) for q,g in((-.55,.5),(-.3,.7),(-.05,.9),(.2,1.))]
cut('tap',.4,.10,T('S03',.30),.5,0,1.5,.05); cut('sigh',.1,1.2,T('S10',.05),.16,.0,1.,.4)
cut('whoosh',.6,.35,T('S05',.3),.18,.2,1.3,.12); cut('whoosh',.6,.35,T('S05',1.6),.14,-.2,1.3,.12)
cut('chain',.4,.2,T('S21',1.3),.40,.2,1.7); cut('tap',.4,.12,T('S21',1.66),1.1,.2,.9,.05); cut('hum',.4,2.,T('S21',1.7),.10,.2,1.2,.6)
[cut('boots',2.05,.3,T('S21',q),.18,.4,1.5) for q in(.05,.4,.75)]; [cut('boots',2.05,.3,T('S22',q),.16,-.3,1.5) for q in(-.45,-.15)]
def motor(a,b,g): x=np.arange(int((b-a)*SR))/SR; f=128+10*np.sin(2*np.pi*.7*x); put(fx,fade(filt(np.tanh(2.5*np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(2*np.pi*np.cumsum(3.02*f)/SR)),60,1400),.2,.25),a,g,-.2)
def toy_siren(a,b,g):
    x=np.arange(int((b-a)*SR))/SR; f=np.where((x/.62)%1<.5,740,560); put(fx,fade(filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),300,3000),.02,.25),a,g,-.15)
motor(START['S24'],T('S24',5.2),.05); toy_siren(START['S24'],T('S24',5.0),.05); cut('squeal',.3,.3,T('S24',5.0),.10,-.2,1.4,.2)
cut('rustle',.8,.35,T('S32',.4),.3); cut('tap',.4,.1,T('S33',.42),.7,.2,.8,.05); put(fx,fade(sfx('flush'),.01,.8),T('S33',.50),.55,.15)
cut('rustle',.8,.3,T('S34',1.7),.3,-.4); cut('gulp',.1,.6,T('S39',.45),.4,0,.95); put(fx,fade(sfx('atm')[:int(3.4*SR)],.01,.5),T('S39',2.2),.55,.1); cut('cards',.75,.12,T('S41',.1),.35,.1,.8,.05); cut('cards',.75,.12,T('S41',.42),.35,.1,.9,.05)
[cut('rustle',.8+.1*i,.25,T('S46',q),.28,p,1.2) for i,(q,p) in enumerate(((2.45,-.2),(2.75,.5),(3.05,-.5),(3.35,.2)))]; [cut('boots',2.05,.25,T('S46',q+d),.22,p,1.2) for q,p in((2.45,-.2),(2.75,.5),(3.05,-.5),(3.35,.2)) for d in(.1,.35)]
cut('rustle',.8,.3,T('S52',.9),.3); cut('thud',.18,.3,T('S53',.02),.5,0,.8,.1); cut('tap',.4,.14,T('S54',.02),1.1,-.3,.6,.05); cut('hum',.4,.5,T('S53',3.2),.06,0,.9,.3)
[cut('boots',2.05,.3,T('S55',q),.30*g,.6,1.05) for q,g in((-.3,.6),(.1,.8),(.45,1.),(4.3,.8),(4.75,.7),(5.2,.55),(5.65,.4),(6.1,.3))]; cut('gulp',.1,.5,T('S55',2.15),.12,.5,1.3)
def ding(t,g): x=np.arange(int(.8*SR))/SR; put(fx,sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((1568,.6,6),(3136,.3,9),(4700,.12,14))),t,g)
for s in SHOTS:
    if 'card' in s: t=T(s['id'],s['card'][2]); cut('tap',.4,.10,t,.5,0,1.1,.05); ding(t+.55,.10)
# ---- music: a very quiet heist
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d,br=.5,dec=.9965):
    n=int(SR/hz(m)); L=int(d*SR); o=np.empty(L); buf=filt(rng.normal(size=max(n,16)*4),0,2500+6000*br)[:n]; buf/=abs(buf).max()+1e-9; k=0
    while k<L: m_=min(n,L-k); o[k:k+m_]=buf[:m_]; buf=dec*(.5*buf+.5*np.roll(buf,1)) if br<.8 else dec*(.78*buf+.22*np.roll(buf,1)); k+=n
    return fade(o,.001,.04)
def reed(m,d,v=1.):       # a low clarinet, up to no good
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.004*np.sin(2*np.pi*5.2*x)*np.clip((x-.12)/.2,0,1)); p=2*np.pi*np.cumsum(f)/SR; a=np.sin(p)+.42*np.sin(3*p)+.22*np.sin(5*p)+.10*np.sin(7*p)+.03*np.sin(2*p); return fade(filt(a+.02*rng.normal(size=len(x)),80,2600)*(.75+.25*np.exp(-x*5))*v,.025,.06)
def vibes(m,d=1.4): x=np.arange(int(d*SR))/SR; return fade((np.sin(2*np.pi*hz(m)*x)+.25*np.sin(2*np.pi*4*hz(m)*x)*np.exp(-x*9))*np.exp(-x*2.6)*(1+.25*np.sin(2*np.pi*5*x)),.002,.2)
def snap(): x=np.arange(int(.06*SR))/SR; return fade(filt(rng.normal(size=len(x)),1400,5200)*np.exp(-x*75),.001,.02)
def hat(l=.05): return fade(filt(rng.normal(size=int(l*SR)),6000,15000)*np.exp(-np.arange(int(l*SR))/SR*60),.001,.02)
W=[36,43,39,43,34,41,38,41,32,39,36,39,31,38,35,38]          # C minor, walking down
K=[(0,60,.4),(.66,63,.3),(1,67,.8),(2.66,66,.3),(3,67,.8),(4,65,.4),(4.66,62,.3),(5,58,1.),(7,57,.3),(7.66,58,.3),(8,60,.4),(8.66,63,.3),(9,68,.8),(10.66,67,.3),(11,63,.8),(12,62,.4),(12.66,59,.3),(13,55,1.4),(15,54,.3),(15.66,55,.3)]
def heist(L,bpm=104,tune=1,full=1,start=0):
    B=60/bpm; o=np.zeros((int(L*SR)+4*SR,2))
    def ad(a,t,g,p=0.):
        i=int(t*SR)
        if 0<=i<int(L*SR): a=a[:len(o)-i]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/B)+1):
        q=b+start; ad(filt(pluck(W[q%16],.55,.38,.993),40,900),b*B,1.05)
        if q%2: ad(snap(),b*B,.45,.35)
        if full: ad(hat(),b*B,.05,-.4); ad(hat(.03),(b+.66)*B,.04,-.4)
        if q%4==2: [ad(vibes(m+12),(b+.0)*B,.055,-.35) for m in((60,63,67),(58,62,65),(56,60,63),(55,59,62))[(q%16)//4]]
    if tune:
        for r in range(int(L/(16*B))+2):
            for q,m,d in K: ad(reed(m-(12 if tune==2 else 0),d*B),((r*16+q)-start)*B,.13,.12)
    return o[:int(L*SR)]
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
def caught(t,g=.34): put(mu,filt(pluck(36,1.4,.5),40,900),t,g*2); put(mu,filt(pluck(48,1.2,.8,.995),150,5000),t,g*.6)          # the tune stops: somebody has spoken to him
def play(a,b,g=.52,**k): lay(heist(b-a,**k),a,g,.01,.02); caught(b)
def sly(t,ns=((60,.0),(63,.12),(66,.24)),g=.10): [put(mu,vibes(m+12,1.6),t+d,g,.2) for m,d in ns]     # a lie lands
play(.02,T('S03',.45),.55); play(T('S14',1.7),T('S15',2.6),.5); play(T('S23',1.5),T('S24',2.85),.5); play(T('S33',2.6),T('S34',1.95),.5)
sly(T('S06',1.75)); sly(T('S10',1.75),((60,0),(63,.12),(67,.24))); sly(T('S16',1.55)); sly(T('S27',1.4)); sly(T('S29',1.45),((60,0),(63,.12),(67,.24))); sly(T('S12',2.35),((67,0),(66,.12),(60,.24))); sly(T('S20',2.45),((67,0),(66,.12),(60,.24))); sly(T('S31',2.25),((67,0),(66,.12),(60,.24))); sly(T('S36',2.45),((67,0),(66,.12),(60,.24)))
def low(t,L,g=.5): lay(heist(L,96,0,0),t,g,.02,.2)
low(T('S13',.0),1.5,.4); low(START['S39'],T('S40',.9)-START['S39'],.5); low(T('S45',.0),1.45,.45)
lay(heist(T('S46',3.55)-START['S46'],120,0,1),START['S46'],.42,.01,.02); caught(T('S46',3.62),.45)
put(mu,reed(43,1.6),T('S48',4.35)-.0,.10); put(mu,reed(42,.5),T('S49',.9),.09); put(mu,reed(41,.9),T('S49',1.45),.09)
put(mu,filt(pluck(36,1.6,.5),40,900),T('S53',.05),.6)
lay(heist(END('S54')-T('S54',2.55),104,2,1),T('S54',2.55),.5,.01,.02); put(mu,vibes(79,2.),T('S55',.2),.08); put(mu,vibes(84,2.),T('S55',.45),.07)
lay(heist(TOTAL+CARD-.9-T('S55',4.35),104,1,1),T('S55',4.35),.55,.01,.05); caught(TOTAL+CARD-.9,.42); [put(mu,vibes(m,2.),TOTAL+CARD-.9,.06) for m in(72,75,79,81)]
if END_AT!=SHOTS[-1]['id']:      # shorter film: silence what comes later, and let the tune strut out from his last smile
    E=END(END_AT); e=int(E*SR); fx[e:]=0; vo[e:]=0; a=E-.85; mu[int(a*SR):]=0
    lay(heist(E+CARD-.9-a,104,1,1),a,.55,.01,.05); caught(E+CARD-.9,.42); [put(mu,vibes(m,2.),E+CARD-.9,.06) for m in(72,75,79,81)]
    N=int((E+CARD)*SR); fx,mu,vo=fx[:N],mu[:N],vo[:N]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
hall=np.zeros(N); 
for a,b in((0,END('S14')),(START['S43'],TOTAL)): hall[int(a*SR):int(b*SR)]=1
hall=hall[:,None]; vv=room(vo,.30,.08)*(1-hall)+room(vo,.9,.22)*hall
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.85*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+vv; out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))),end=' | ')
