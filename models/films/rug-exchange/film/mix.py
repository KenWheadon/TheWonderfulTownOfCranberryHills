"""mix.py OUT.wav : the sound of the Rug Exchange commercial. A man shouting about rugs, a cheap local TV jingle, whip cracks, thuds and one gunshot, all made here except the voices.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,Y4,L4,Y5,L5,HIT
TOU=HIT+.92; W=json.load(open(H+'/words.json')); SR=48000; N=int(round(TOTAL*SR)); rng=np.random.default_rng(5); T=lambda s,t=0.:START[s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:START[s]+D[s]['s']; pi=np.pi
vo,fx,pt,mu,am=(np.zeros((N,2)) for _ in range(5))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def sos(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
bp=lambda x,a,b:sos(x,[a,b],'band'); hp=lambda x,f:sos(x,f,'high'); lp=lambda x,f:sos(x,f,'low')
ar=lambda d:np.arange(int(d*SR))/SR; nz=lambda n:rng.normal(size=n)
sweep=lambda f:np.sin(2*pi*np.cumsum(f)/SR)
# ---- voices: rumble out, consonants up, one level
def line(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../vo/{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=hp(x,90); x=x+.55*bp(x,2000,5200); e=np.sqrt(lp(x*x,7).clip(1e-7)); r=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean()); x=x*(np.maximum(e,.12*r)/r)**-.45; return x/np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())*.16
LN=[]; SCR=dict(p1=(.62,-.25),p2=(.62,.25),b2=(.66,-.1),g2=(.62,-.5)); yl=np.zeros((N,2))      # how loud and where the screams are
for s in SHOTS:
    for n,t in s.get('vo') or []:
        v=line(n)
        if n in SCR: put(yl,fade(v,.005,.03),T(s['id'],t),*SCR[n]); continue
        put(vo,fade(v,.005,.04),T(s['id'],t),{'s1':.95}.get(n,1.),{'S04':.12,'S05':.12,'S06':-.1,'S07':.08}.get(s['id'],0)); LN+=[(q,T(s['id'],t+a),T(s['id'],t+b)) for a,b,q in W[n]]
# ---- the shop
z=np.stack([bp(nz(N),70,420),bp(nz(N),70,420)],1)*.010+np.sin(2*pi*60*np.arange(N)/SR)[:,None]*.004; am+=z*np.where(np.arange(N)/SR<T('S08'),1,.3)[:,None]
# ---- things
def thud(b,t,g=.5,f=60,p=0.): x=ar(.35); put(b,fade(sweep(f+130*np.exp(-x*28))*np.exp(-x*11)+.6*bp(nz(len(x)),150,1800)*np.exp(-x*30),.001,.06),t,g,p)
def slap(b,t,g=.5,p=0.): x=ar(.12); put(b,fade(bp(nz(len(x)),700,5500)*np.exp(-x*55),.0005,.02),t,g,p)
def wet(b,t,g=.4,n=6,p=0.,r=1.,sp=.05):
    for k in range(n): d=rng.uniform(.05,.12)/r; x=ar(d); f=rng.uniform(320,900)*r; put(b,fade(sweep(f*np.exp(-x*14)+90)*np.exp(-x*22)+.5*bp(nz(len(x)),500,3800)*np.exp(-x*30),.002,.02),t+k*sp*rng.uniform(.5,1.4),g*(1-.6*k/n),p)
def whoosh(b,t,d=.35,g=.3,p=0.,up=False):
    x=ar(d); u=x/d; e=np.sin(pi*u**(1.6 if up else .8))**2; y=nz(len(x)); a=bp(y,300,1100)*(1-u if not up else 1-.7*u)+bp(y,900,4200)*(u if up else 1-.4*u); put(b,fade(a*e,.01,.02),t,g*1.6,p)
def ptoo(b,t,g=.6,p=0.):
    x=ar(.06); put(b,fade(sweep(700*np.exp(-x*45)+170)*np.exp(-x*55),.0008,.01),t,g,p); x=ar(.24); put(b,fade(bp(nz(len(x)),1400,8000)*np.exp(-x*13),.002,.05),t+.008,g*.8,p)
def _snort(b,t,d=.5,g=.4): x=ar(d); y=bp(nz(len(x)),250,2600); r=.5+.5*np.sign(np.sin(2*pi*np.cumsum(26+30*x/d)/SR)); put(b,fade(y*(.35+.65*lp(r,300))*(x/d)**.8,.02,.02),t,g*1.6)
def ding(b,t,g=.3,p=.3,f=2100.): x=ar(1.4); put(b,fade(sum(np.sin(2*pi*f*r*x)*np.exp(-x*(3.5+3*i))/(1+i) for i,r in enumerate((1,2.76,5.4))),.0008,.1),t,g,p)
def rattle(b,t,n=9,g=.12):
    for k in range(n): x=ar(.09); f=rng.uniform(1500,4200); put(b,fade(np.sin(2*pi*f*x)*np.exp(-x*60)+.3*nz(len(x))*np.exp(-x*140),.0005,.01),t+k*rng.uniform(.02,.055),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def bang(t,g=1.):
    x=ar(1.1); a=nz(len(x)); put(pt,fade(1.1*np.tanh(3*a*np.exp(-x*75))+.8*bp(a,120,1500)*np.exp(-x*12)+.9*sweep(48+190*np.exp(-x*32))*np.exp(-x*9)+.35*bp(a,1500,7000)*np.exp(-x*22),.0003,.2),t,g,.2)
    for k,(d_,q) in enumerate(((.09,.22),(.17,.14),(.29,.08))): put(fx,fade(bp(nz(len(x)),200,1600)*np.exp(-x*7),.004,.2),t+d_,g*q,(-.5,.5,-.3)[k])
def crack(b,t,g=1.,p=0.):
    """a rug pulled out from under somebody: the snap, then the cloth"""
    x=ar(.16); put(b,fade(np.tanh(4*nz(len(x))*np.exp(-x*160))+.7*bp(nz(len(x)),1800,9000)*np.exp(-x*45),.0003,.03),t,g,p); x=ar(.5); put(b,fade(bp(nz(len(x)),180,1500)*np.exp(-x*6)*(.55+.45*np.sin(2*pi*(24-18*x)*x)),.004,.12),t+.02,g*.75,p)
def bell(t,n=4,g=.3):
    """the opening bell of an exchange"""
    for k in range(n): x=ar(.8); put(pt,fade(sum(np.sin(2*pi*1180*r*x)*np.exp(-x*(5+3*i))/(1+.7*i) for i,r in enumerate((1,1.52,2.41,3.87))),.0006,.1),t+k*.085,g*(1-.08*k),.25)
def fall(b,t,d,g=.2,p=0.): x=ar(d); f=1500*np.exp(-x/d*1.25); put(b,fade(sweep(f*(1+.012*np.sin(2*pi*7*x)))*np.minimum(1,x/.06)*.6,.02,.03),t,g,p)
def body(t,g=1.,f=50,p=0.): thud(pt,t,g,f,p); slap(pt,t,g*.5,p); thud(fx,t+.13,g*.25,f+20,p); rattle(fx,t+.02,4,.05)
def creak(t,d,g=.12): x=ar(d); put(fx,fade(bp(np.sign(np.sin(2*pi*np.cumsum(70+55*np.sin(x*9)+60*x)/SR))*nz(len(x)),500,2600),.05,.08),t,g,.35)
# S01: the bell, the camera flying in
bell(T('S01',0),5,.26); whoosh(pt,T('S01',.05),.42,.45,0,True); thud(pt,T('S01',.42),.5,55); slap(pt,T('S01',.42),.25)
# S02: both hands at the glass, then two tugs at nothing
whoosh(pt,T('S02',0),.20,.5,0,True); thud(pt,T('S02',.18),.55,70); slap(pt,T('S02',.18),.4); whoosh(pt,T('S02',1.12),.18,.45); crack(pt,T('S02',1.24),.42); whoosh(fx,T('S02',1.55),.2,.35); whoosh(fx,T('S02',1.95),.2,.35)
# S03: falling out of the sky, the rug pulled tight
whoosh(pt,T('S03',0),.5,.45,0); thud(pt,T('S03',.5),.3,60); creak(T('S03',.55),.45); creak(T('S03',1.1),.6,.2)
# S04: YANK, up, nothing, down
creak(T('S04',.02),.36,.2); whoosh(pt,T('S04',Y4-.10),.16,.4,.3,True); crack(pt,T('S04',Y4),1.25,.15); fall(pt,T('S04',L4-.62),.60,.10,-.2); body(T('S04',L4),1.15,46,-.25)
# S05: the same, times three
creak(T('S05',.5),.46,.22); whoosh(pt,T('S05',Y5-.10),.16,.45,.3,True); crack(pt,T('S05',Y5),1.4,.15)
for l,f,p in zip(L5[::-1],(62,46,74),(.25,-.05,-.5)): body(T('S05',l),1.05,f,p)
# S06: a finger, a man in a coat, nothing at all, BANG
whoosh(fx,T('S06',.02),.16,.3); whoosh(pt,T('S06',1.50),.36,.42,.5,True); thud(pt,T('S06',1.88),.28,85,.4)
x=ar(.05)
for o in(0,.055): put(pt,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),T('S06',2.20+o),.40,.4)   # the hammer
bang(T('S06',HIT),1.35); wet(pt,T('S06',HIT+.40),.75,24,-.3,.8,.045); thud(pt,T('S06',HIT+.62),.5,50,-.3); x=ar(.7); put(pt,fade(bp(nz(len(x)),250,2200)*(.6+.4*np.sin(2*pi*13*x))*np.sin(pi*x/.7)**2,.02,.1),T('S06',HIT+.40),.30,-.3)
for k,t in enumerate((.78,.85,.93,1.0)): thud(pt,T('S06',HIT+t),.22,110+15*k,-.3)     # meatballs
slap(pt,T('S06',TOU),.30,-.3); wet(pt,T('S06',TOU),.25,2,-.3,.6); x=ar(.14); put(pt,fade(sweep(230-560*x)*np.exp(-x*18),.002,.03),T('S06',TOU),.30,-.3)   # his own rug
# ---- the jingle: bass, drum machine, cheap brass. My own notes, in F
hz=lambda m:440*2**((m-69)/12); BT=60/148; ST=BT/4
def brass(t,d,m,g=.06,p=0.):
    x=ar(d); a=0
    for det in(-.005,.0,.006): q=(hz(m)*(1+det)*(1-.03*np.exp(-x*40))*x+rng.uniform(0,1))%1; a=a+2*q-1
    c=np.minimum(1,x/.03); put(mu,fade(lp(a,900)*.7+lp(a,3800)*c*np.exp(-x*3),.006,.03),t,g,p)
def bass(t,d,m,g=.3,pop=False): x=ar(d); f=hz(m); y=sum(np.sin(2*pi*f*k*x)*np.exp(-x*(4+2.6*k))/k for k in range(1,9)); y=np.tanh(y*1.6); y=y+(.5*bp(nz(len(x)),1800,6000)*np.exp(-x*90) if pop else 0); put(mu,fade(y,.002,.02),t,g)
def kick_(t,g=.55): x=ar(.18); put(mu,fade(sweep(48+150*np.exp(-x*45))*np.exp(-x*17),.0008,.03),t,g)
def clap(t,g=.2):
    for o in(0,.011,.022): x=ar(.14); put(mu,fade(bp(nz(len(x)),900,5200)*np.exp(-x*(120 if o<.02 else 26)),.0005,.03),t+o,g)
def hat(t,g=.06,o=False): x=ar(.14 if o else .04); put(mu,fade(hp(nz(len(x)),7000)*np.exp(-x*(22 if o else 95)),.0005,.01),t,g,.3)
CH=[(41,(57,60,65)),(41,(57,60,65)),(46,(58,62,65)),(48,(58,60,64))]      # F F Bb C7
BS=[0,None,None,12,None,0,10,None,0,None,12,None,7,None,10,12]; MEL={0:[(0,72,2),(3,69,2),(6,72,2),(10,77,4)],1:[(0,75,2),(3,72,2),(6,69,2),(10,72,4)],2:[(0,74,2),(3,70,2),(6,74,2),(10,77,4)],3:[(0,76,2),(3,74,2),(6,72,2),(8,70,2),(12,67,3)]}
def jingle(a,b):
    k=0
    while a+k*ST<b-.03:
        t=a+k*ST; q=k%16; bar=(k//16)%4; root,ch=CH[bar]; D_=lambda d:min(d,b-t)
        if q in(0,6,8): kick_(t)
        if q in(4,12): clap(t,.24)
        hat(t,.075 if q%4==2 else .035,q%4==2)
        if BS[q] is not None: bass(t,D_(.17),root+BS[q]-12*(root+BS[q]>58),.26,BS[q]==12)
        if q in(2,5,14): [brass(t,D_(.10),m,.035,-.3) for m in ch]
        for o,m,l in MEL[bar]:
            if o==q: brass(t,D_(l*ST*.92),m,.085,.15); brass(t,D_(l*ST*.92),m-12,.03,.15)
        k+=1
STOP=T('S06',1.52); jingle(T('S01',.45),STOP)
i0,i1=int(STOP*SR),int((STOP+.02)*SR); x=ar(.42); put(mu,fade(sweep(620*np.exp(-x*6.5)+45)*.5+.4*bp(nz(len(x)),500,2600)*np.exp(-x*8),.002,.08),STOP,.24)   # somebody pulls the plug
# the book: the last three notes of the jingle, and one low note for the detective
for o,d,c,r in((0,.15,(60,65,69,77),41),(.21,.13,(58,64,67,76),48),(.42,1.35,(57,60,65,69,77),41)): [brass(T('S08',.05+o),d,m,.075,(m-67)*.03) for m in c]; bass(T('S08',.05+o),.9 if o>.4 else .2,r,.42,True); kick_(T('S08',.05+o)); clap(T('S08',.05+o),.2)
for m,g in((29+12,.42),(47,.14)): bass(T('S08',1.35),1.0,m,g)
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*13)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.35,.14)*.62*(1-.86*ev)+room(pt,.35,.12)*.62*(1-.58*ev)+room(mu,.3,.08)*.80*(1-.70*ev)+room(yl,.35,.10)*(1-.60*ev)+am*1.2*(1-.5*ev); vx=room(vo,.3,.05)
fd=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None]; m=(vx+bed)*fd
e=np.sqrt(np.maximum(sosfilt(butter(1,6,'low',fs=SR,output='sos'),(m**2).mean(1)),1e-9)); g=np.minimum(1,(e/.12)**-.5); m=m*g[:,None]
def limit(x,c): p=maximum_filter1d(np.abs(x).max(1),5); q=np.minimum(1,c/np.maximum(p,1e-9)); q=uniform_filter1d(minimum_filter1d(q,481),241); return x*q[:,None]
def lufs(p): s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=s[s.rindex('Summary'):]; return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(8):
    y=lp(lp(limit(lp(lp(m,14000),14000)*G,.66),15000),15000); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True); L=lufs(sys.argv[1])
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print('LUFS, range, true peak',L,'length',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
r=lambda x,i,j:np.sqrt((bp(x.mean(1),400,5000)[i:j]**2).mean())
for n,a,b in LN: i,j=int(a*SR),int(b*SR); print(n,'%.2f-%.2f'%(a,b),'voice over the rest %.1f dB'%(20*np.log10(r(vx,i,j)/r(bed,i,j))))
for nm,a,b in(('before the bang',T('S06',2.0),T('S06',2.18)),('bang',T('S06',HIT),T('S06',HIT+.2)),('jingle alone',T('S01',1.5),T('S01',1.88)),('yank',T('S05',Y5),T('S05',Y5+.3)),('screams',T('S05',Y5+.4),T('S05',Y5+.9)),('voice',LN[0][1],LN[0][2])): i,j=int(a*SR),int(b*SR); print(nm,'%.1f dB'%(20*np.log10(np.sqrt((y[i:j]**2).mean()))))
