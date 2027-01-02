"""AD=mel|din|sho mix3.py OUT.wav : the sound of one Volume 3 commercial. Everything is made here except the voices. The tools (thuds, wet sounds, the gun, the room, the final levels) come from the Dennis commercial's mix.py.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,AD
W=json.load(open(H+'/words.json')); SR=48000; N=int(round(TOTAL*SR)); rng=np.random.default_rng(5); T=lambda s,t=0.:START['S%02d'%s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:T(s)+D['S%02d'%s]['s']; pi=np.pi
vo,fx,pt,mu,am=(np.zeros((N,2)) for _ in range(5))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def sos(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
bp=lambda x,a,b:sos(x,[a,b],'band'); hp=lambda x,f:sos(x,f,'high'); lp=lambda x,f:sos(x,f,'low')
ar=lambda d:np.arange(int(d*SR))/SR; nz=lambda n:rng.normal(size=n); sweep=lambda f:np.sin(2*pi*np.cumsum(f)/SR); hz=lambda m:440*2**((m-69)/12)
def line(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../vo/{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); x=hp(x,90)
    if p[0] in 'mv' or AD in('trk','dco') and p[0]=='c': x=x+.35*bp(x,2000,5200)
    e=np.sqrt(lp(x*x,7).clip(1e-7)); r=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean()); x=x*(np.maximum(e,.12*r)/r)**-.35; return x/np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())*.16
LN=[]; PAN=dict(mel={5:-.25},din={},sho={8:0},trk={9:-.2},dco={4:-.1,8:-.15,12:.1,14:.15,20:.2,22:0,25:0})[AD]
for s in SHOTS:
    for n,t in s.get('vo') or []:
        put(vo,fade(line(n),.005,.04),START[s['id']]+t,{'m7':.80,'s3':1.}.get(n,1.),-.25 if n=='s3' else .25 if n=='m7' else PAN.get(int(s['id'][1:]),0)); LN+=[(n,q,START[s['id']]+t+a,START[s['id']]+t+b) for a,b,q in W[n]]
am+=np.stack([bp(nz(N),70,420),bp(nz(N),70,420)],1)*.009+np.sin(2*pi*60*np.arange(N)/SR)[:,None]*(.004 if AD=='din' else .002)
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
exec(open(f'{H}/score_{AD}.py').read())
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.4,.16)*.62*(1-.80*ev)+room(pt,.4,.14)*.62*(1-(.78 if AD=="dco" else .55)*ev)+room(mu,.3,.08)*1.35*(1-(.78 if AD=="dco" else .60)*ev)+am*1.2*(1-.5*ev); vx=room(vo,.35,.06)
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
os.makedirs(os.path.dirname(f'{H}/../out/{AD}/lines.json'),exist_ok=True)
json.dump([[n,START[s['id']]+t] for s in SHOTS for n,t in s.get('vo') or []],open(f'{H}/../out/{AD}/lines.json','w'))
