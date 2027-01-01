"""mix.py OUT.wav : the sound of the Bass, Pike & Roe commercial. Everything is made here except the voices. The tools (thuds, wet sounds, the gun, the room, the final levels) come from the Volume 3 commercials' mix3.py; the tune is Mr. Finley's from Final Form, twice as fast.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); AD='bps'
ED={n:(a/24,k/24) for n,a,k in json.load(open(H+'/edit.json'))}; TOTAL=max(a+k for a,k in ED.values()); T=lambda s,t=0.:ED[s][0]+t
VO=[('f1','name',.20),('f2','offer',.05),('f3','div',.05),('f4','div',1.32),('f5','print',.05),('f6','evid',.05),('s1','line',.10),('b1','book',.25)]
SAY=dict(f1='Bass, Pike and Roe!',f2='Your paperwork? Gone by five!',f3='Divorce papers?',f4='Gone! Still married!',f5='Small print? Gone!',f6='Evidence? Gone!',s1='Destroying evidence is a crime.',b1='Gone by five.')
SR=48000; N=int(round(TOTAL*SR)); rng=np.random.default_rng(5); pi=np.pi
vo,fx,pt,mu,am=(np.zeros((N,2)) for _ in range(5))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def sos(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
bp=lambda x,a,b:sos(x,[a,b],'band'); hp=lambda x,f:sos(x,f,'high'); lp=lambda x,f:sos(x,f,'low')
ar=lambda d:np.arange(int(d*SR))/SR; nz=lambda n:rng.normal(size=n); sweep=lambda f:np.sin(2*pi*np.cumsum(f)/SR); hz=lambda m:440*2**((m-69)/12)
def line(p):
    f=f'{H}/tts/{p}.mp3' if p=='s1' else f'{H}/tts/{p}.wav'; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); x=hp(x,90)
    if p[0]=='f': x=x+.22*lp(x,300)+.30*bp(x,2000,5200)      # a fish: a little water below, and clear on top
    e=np.sqrt(lp(x*x,7).clip(1e-7)); r=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean()); x=x*(np.maximum(e,.12*r)/r)**-.35; return x/np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())*.16
LN=[]
for n,s,t in VO: x=line(n); put(vo,fade(x,.005,.04),T(s,t),1.,.12 if n=='b1' else 0.); LN+=[(n,SAY[n],T(s,t)+.05,T(s,t)+len(x)/SR-.08)]
am+=np.stack([bp(nz(N),70,420),bp(nz(N),70,420)],1)*.009+np.sin(2*pi*60*np.arange(N)/SR)[:,None]*.002
# ---- things
def thud(b,t,g=.5,f=60,p=0.): x=ar(.35); put(b,fade(sweep(f+130*np.exp(-x*28))*np.exp(-x*11)+.6*bp(nz(len(x)),150,1800)*np.exp(-x*30),.001,.06),t,g,p)
def slap(b,t,g=.5,p=0.): x=ar(.12); put(b,fade(bp(nz(len(x)),700,5500)*np.exp(-x*55),.0005,.02),t,g,p)
def wet(b,t,g=.4,n=6,p=0.,r=1.,sp=.05):
    for k in range(n): d=rng.uniform(.05,.12)/r; x=ar(d); f=rng.uniform(320,900)*r; put(b,fade(sweep(f*np.exp(-x*14)+90)*np.exp(-x*22)+.5*bp(nz(len(x)),500,3800)*np.exp(-x*30),.002,.02),t+k*sp*rng.uniform(.5,1.4),g*(1-.6*k/n),p)
def whoosh(b,t,d=.35,g=.3,p=0.,up=False):
    x=ar(d); u=x/d; e=np.sin(pi*u**(1.6 if up else .8))**2; y=nz(len(x)); a=bp(y,300,1100)*(1-u if not up else 1-.7*u)+bp(y,900,4200)*(u if up else 1-.4*u); put(b,fade(a*e,.01,.02),t,g*1.6,p)
def bang(t,g=1.,p=.2):
    x=ar(1.1); a=nz(len(x)); put(pt,fade(1.1*np.tanh(3*a*np.exp(-x*75))+.8*bp(a,120,1500)*np.exp(-x*12)+.9*sweep(48+190*np.exp(-x*32))*np.exp(-x*9)+.35*bp(a,1500,7000)*np.exp(-x*22),.0003,.2),t,g,p)
    for k,(d_,q) in enumerate(((.09,.22),(.17,.14),(.29,.08))): put(fx,fade(bp(nz(len(x)),200,1600)*np.exp(-x*7),.004,.2),t+d_,g*q,(-.5,.5,-.3)[k])
def cock(t,g=.42,p=.3):
    x=ar(.05)
    for o in(0,.055): put(pt,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),t+o,g,p)
def zap(t,d=.42,g=.5,p=0.):
    """two eye beams: a falling buzz that sizzles"""
    x=ar(d); f=140+900*np.exp(-x*9)+18*np.sin(2*pi*31*x); y=np.tanh(2.2*sweep(f)+1.1*sweep(f*2.01)+.7*sweep(f*3.02)); y=y*(.7+.3*np.sign(np.sin(2*pi*47*x))); put(pt,fade(y*np.exp(-x*2.2)*.55+.45*bp(nz(len(x)),2500,9000)*np.exp(-x*5)+.5*sweep(60+260*np.exp(-x*20))*np.exp(-x*9),.002,.06),t,g,p)
def hum(t,d,g=.18,p=0.): x=ar(d); u=x/d; put(pt,fade(np.tanh(1.6*sweep(90*2**(2.4*u**1.6))+.8*sweep(181*2**(2.4*u**1.6)))*u**1.4,.02,.02),t,g,p)
def slump(t,g=1.,p=0.,big=1.):
    wet(pt,t,.75*g,int(24*big),p,.8,.045); thud(pt,t+.30,.5*g,50,p); x=ar(.7); put(pt,fade(bp(nz(len(x)),250,2200)*(.6+.4*np.sin(2*pi*13*x))*np.sin(pi*x/.7)**2,.02,.1),t,.30*g,p); [thud(pt,t+.57+o,.18*g,110+15*k,p) for k,o in enumerate((0,.07,.15,.22))]
def flop(t,g=.3,p=0.): x=ar(.16); put(pt,fade(bp(nz(len(x)),200,1500)*np.exp(-x*36)+.5*sweep(120+90*np.exp(-x*40))*np.exp(-x*24),.001,.04),t,g,p)
def ding(t,f=2093.,g=.3,p=0.,d=1.3,b=None): x=ar(d); put(pt if b is None else b,fade(sum(np.sin(2*pi*f*r*x)*np.exp(-x*(3.2+3*i))/(1+i*.9) for i,r in enumerate((1,2.76,5.4))),.0005,.1),t,g,p)
def step_(b,t,g=.2,p=0.): thud(b,t,g*.6,85,p); x=ar(.05); put(b,fade(bp(nz(len(x)),900,4200)*np.exp(-x*110),.0006,.01),t,g,p)
def boing(t,f=180,g=.25,p=0.): x=ar(.28); put(pt,fade(np.tanh(1.5*sweep(f*(1+.8*x/.28)*(1+.10*np.sin(2*pi*22*x))))*np.exp(-x*7),.004,.05),t,g,p)
# ---- instruments
def pluck(t,d,m,g=.2,p=0.,br=.5,b=None):
    """a string: a burst of noise in a loop"""
    n=int(SR/hz(m)); e=lp(nz(n),1200+7000*br); L=int(d*SR); y=np.zeros(L+n+2); y[:n]=e/abs(e).max(); y0=y.copy()
    for i in range(n,L,n): j=min(i+n,L); a=y0[i-n:j-n]; q=np.concatenate([y0[i-n-1:i-n] if i>n else [0],a[:-1]]); y0[i:j]=.996*(.5*a+.5*q)
    put(mu if b is None else b,fade(y0[:L],.001,.05),t,g,p)
def twang(t,d,m,g=.2,p=0.): pluck(t,d,m,g,p,1.); pluck(t+.004,d,m+.07,g*.6,-p,.8)
def bass(t,d,m,g=.3): x=ar(d); f=hz(m); y=sum(np.sin(2*pi*f*k*x)*np.exp(-x*(4+2.6*k))/k for k in range(1,9)); put(mu,fade(np.tanh(y*1.6),.002,.02),t,g)
def kick_(t,g=.5): x=ar(.18); put(mu,fade(sweep(48+150*np.exp(-x*45))*np.exp(-x*17),.0008,.03),t,g)
def clap(t,g=.2):
    for o in(0,.011,.022): x=ar(.14); put(mu,fade(bp(nz(len(x)),900,5200)*np.exp(-x*(120 if o<.02 else 26)),.0005,.03),t+o,g)
def hat(t,g=.06,d=.04): x=ar(d); put(mu,fade(hp(nz(len(x)),7000)*np.exp(-x*3.8/d),.0005,.01),t,g,.3)
def brush(t,g=.06): x=ar(.20); put(mu,fade(bp(nz(len(x)),2500,9000)*np.sin(pi*x/.20)**2,.01,.05),t,g,-.2)
def brass(t,d,m,g=.06,p=0.): x=ar(d); f=hz(m)*(1-.03*np.exp(-x*40))*(1+.004*np.sin(2*pi*5.6*x)); y=sum(sweep(f*h)/h**1.1*np.minimum(1,x*(60/h)) for h in range(1,10)); put(mu,fade(np.tanh(y*1.3),.006,.04),t,g,p)
def epiano(t,d,m,g=.06,p=0.): x=ar(d); f=hz(m); put(mu,fade(np.sin(2*pi*f*x+1.5*np.exp(-x*7)*np.sin(2*pi*f*x))*np.exp(-x*2.6)+.12*np.sin(2*pi*f*7*x)*np.exp(-x*18),.002,.05)*(1+.12*np.sin(2*pi*5*x)),t,g,p)
def violin(t,d,m,g=.05,p=0.,to=None):
    x=ar(d); g0=m+((to-m)*np.clip((x-d*.55)/(d*.35),0,1) if to is not None else 0); f=hz(g0)*(1+.011*np.sin(2*pi*6.1*x)*np.clip(x*4,0,1))*(1-.02*np.exp(-x*25)); y=sum(sweep(f*h)/h for h in range(1,14) if hz(m)*h<12000); y=bp(y,250,1100)*.6+bp(y,1800,4200)*.9+.3*y; put(mu,fade(y*(1-.25*np.exp(-x*9)),.05,.07),t,g,p)
def box(t,m,g=.07,p=0.): ding(t,hz(m),g,p,.9,mu)
def chord3(t,ms,g,d,ins): [ins(t,d,m,g,(m-66)*.03) for m in ms]
STINGS=[]
# ---- what we hear
def crackle(t,d,g,rate=26,p=0.):
    for _ in range(int(d*rate)): x=ar(.012); put(fx,bp(nz(len(x)),1800,9000)*np.minimum(1,x/.0004)*np.exp(-x/.002),t+rng.uniform(0,d),g*rng.exponential(1),p+rng.uniform(-.3,.3))
def fire(t,d,g,p=0.):
    x=ar(d); n=len(x); sl=lp(nz(n),5); sl=1+.45*sl/np.abs(sl).max(); put(fx,(lp(nz(n),220)*5.5+bp(nz(n),250,1100)*.55)*sl*np.minimum(1,np.minimum(x/.03,(d-x)/.03)),t,g,p); crackle(t,d-.02,g*.9,26,p)
def flare(t,d=.7,g=.5,p=0.): x=ar(d); put(pt,fade((bp(nz(len(x)),60,800)*1.6+bp(nz(len(x)),400,4200)*.6)*np.minimum(1,x/.04)*np.exp(-x/(d*.33)),.005,.1),t,g,p)
def rip(t,d,g,p=0.): x=ar(d); put(pt,fade(bp(nz(len(x)),1400,9000)*(.35+.65*np.abs(np.sin(2*pi*38*x+3*np.sin(40*x))))*np.exp(-x/(d*.45)),.001,.05),t,g,p)
for s,g in dict(name=.06,offer=.05,ash=.07,div=.055,print=.065,evid=.055,line=.045,book=.05).items(): t0=.16 if s=='name' else 0; fire(T(s,t0),ED[s][1]-t0,g,-.25 if s in('line','book') else 0.)
i0,i1=int(T('evid',2.25)*SR),int(T('evid',3.55)*SR); fx[i0:i1]*=.28      # nobody breathes
# the go-kart: revving behind the banner, then through it, then it idles
x=ar(.42); f=70+150*(x/.16).clip(0,1)**1.5-90*((x-.16)/.26).clip(0,1); put(pt,fade(np.tanh(2.5*sweep(f)+1.3*sweep(f*2.02)+.5*nz(len(x))*.3)*(.5+.5*np.minimum(1,x/.12)),.01,.12),0,.30)
x=ar(1.5); put(fx,fade(np.tanh(2*np.sin(2*pi*38*x)+np.sin(2*pi*76*x+1))*(.6+.4*np.sign(np.sin(2*pi*19*x))),.05,.1),.42,.07)
thud(pt,.16,.55,70); rip(.16,.32,.55); slap(pt,.17,.45); x=ar(.30); put(pt,fade(sweep(1150-500*x/.3)*(.6+.4*np.sin(2*pi*90*x))*.5+.5*bp(nz(len(x)),900,2600),.02,.1),.27,.13)
for k in range(9): slap(fx,.45+k*.13+rng.uniform(-.03,.03),.12,rng.uniform(-.7,.7))
# hands on the paperwork, then it goes
thud(pt,T('offer',.14),.45,85); slap(pt,T('offer',.14),.30); thud(pt,T('offer',1.26),.30,90)
flare(T('ash',.10),1.0,.62); crackle(T('ash',.15),.75,.20,110); x=ar(.5); put(pt,fade(bp(nz(len(x)),2500,8000)*np.exp(-x*7),.05,.1),T('ash',.78),.07); ding(T('ash',.98),2637.,.16,.1)
# the divorce papers, the small print, the folder
flare(T('div',1.0),.55,.45,-.2); crackle(T('div',1.0),.6,.16,90,-.2); flare(T('print',.92),.65,.50,-.2); crackle(T('print',.92),.6,.18,100,-.2)
slap(pt,T('evid',.03),.22,.3); crackle(T('evid',.75),.9,.15,90,.3)
# nothing at all, then a click, a bang, and dinner
whoosh(pt,T('evid',2.34),.30,.10,.3); cock(T('evid',2.98),.45,.3); bang(T('evid',3.55),1.5,.2); slump(T('evid',3.90),.62,-.15); flop(T('evid',4.56),.55,-.2); slap(pt,T('evid',4.56),.16,-.2)
# ---- his tune, twice as fast
BAS=[45,48,52,51,50,53,57,56,45,48,52,54,52,50,47,44];TOP=[(None,69),(72,None),(None,76),(75,None),(None,74),(77,None),(76,74),(None,71),(None,69),(72,74),(None,76),(None,78),(76,None),(None,74),(71,None),(None,68)]
STOP=T('evid',.92); B0=.17; BT=(STOP-B0)/48
for i in range(48):
    t=B0+i*BT; b=i%16; quiet=T('ash',-.05)<t<T('ash',1.25); bass(t,BT*1.1,BAS[b]-5+5,.20)
    if quiet: i%2 or hat(t,.05); continue
    (kick_(t,.34) if i%2==0 else clap(t,.11)); hat(t+BT*.5,.05)
    for q,m in enumerate(TOP[b]):
        if m: twang(t+q*BT*.58,.34,m,.13,.25 if q else -.25); pluck(t+q*BT*.58,.3,m+12,.05,-.3,.9)
    if i%2: brass(t+BT*.5,.09,BAS[b]+12,.030,.35)
x=ar(.16); put(mu,fade(np.tanh(2*sweep(330*np.exp(-x*9)))*np.exp(-x*9),.002,.05),STOP,.12)      # and it is pulled away
for m in(45,52): pluck(T('book',.02),1.2,m,.16,0,.3)
for m,p in((33,0),(45,-.2),(57,.2),(60,-.3),(64,.3),(69,0)): pluck(T('book',1.68),.42,m,.17,p,.8)
STINGS=[('room before the bang',T('evid',3.15),T('evid',3.5)),('bang',T('evid',3.55),T('evid',3.75)),('spaghetti',T('evid',3.9),T('evid',4.5)),('end',T('book',1.68),T('book',2.05))]
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.4,.16)*.62*(1-.85*ev)+room(pt,.4,.14)*.62*(1-.66*ev)+room(mu,.3,.08)*1.35*(1-.76*ev)+am*1.2*(1-.5*ev); vx=room(vo,.35,.06)
fd=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None]; m=(vx+bed)*fd
e=np.sqrt(np.maximum(sosfilt(butter(1,6,'low',fs=SR,output='sos'),(m**2).mean(1)),1e-9)); g=np.minimum(1,(e/.12)**-.5); m=m*g[:,None]
def limit(x,c): p=maximum_filter1d(np.abs(x).max(1),5); q=np.minimum(1,c/np.maximum(p,1e-9)); q=uniform_filter1d(minimum_filter1d(q,481),241); return x*q[:,None]
def lufs(p): s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=s[s.rindex('Summary'):]; return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(8):
    y=lp(lp(limit(lp(lp(m,14000),14000)*G,.80),15000),15000); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True); L=lufs(sys.argv[1])
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print(AD,'LUFS, range, true peak',L,'length',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
r=lambda x,i,j:np.sqrt((bp(x.mean(1),400,5000)[i:j]**2).mean())
for n,q,a,b in LN: i,j=int(a*SR),int(b*SR); print(' ',n,q,'%.2f-%.2f'%(a,b),'voice over the rest %.1f dB, level %.1f dB'%(20*np.log10(r(vx,i,j)/r(bed,i,j)),20*np.log10(np.sqrt((y[i:j]**2).mean()))))
for nm,a,b in STINGS: i,j=int(a*SR),int(b*SR); print('  ',nm,'%.1f dB'%(20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-6)))
json.dump([[n,T(s)+t] for n,s,t in VO],open(H+'/lines_at.json','w'))
