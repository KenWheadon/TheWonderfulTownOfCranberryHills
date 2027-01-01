"""mix.py OUT.wav : the sound of the hot dog stand commercial. Shouted lines, a fast little pizzeria tune, and every slap, spit and splat, all made here except the voices.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,HIT
W=json.load(open(H+'/words.json')); SR=48000; N=int(round(TOTAL*SR)); rng=np.random.default_rng(5); T=lambda s,t=0.:START[s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:START[s]+D[s]['s']; pi=np.pi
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
LN=[]
for s in SHOTS:
    for n,t in s.get('vo') or []: v=line(n); put(vo,fade(v,.005,.04),T(s['id'],t),1.,0); LN+=[(q,T(s['id'],t+a),T(s['id'],t+b)) for a,b,q in W[n]]
# ---- things
def thud(b,t,g=.5,f=60,p=0.): x=ar(.35); put(b,fade(sweep(f+130*np.exp(-x*28))*np.exp(-x*11)+.6*bp(nz(len(x)),150,1800)*np.exp(-x*30),.001,.06),t,g,p)
def slap(b,t,g=.5,p=0.): x=ar(.12); put(b,fade(bp(nz(len(x)),700,5500)*np.exp(-x*55),.0005,.02),t,g,p)
def wet(b,t,g=.4,n=6,p=0.,r=1.,sp=.05):
    for k in range(n): d=rng.uniform(.05,.12)/r; x=ar(d); f=rng.uniform(320,900)*r; put(b,fade(sweep(f*np.exp(-x*14)+90)*np.exp(-x*22)+.5*bp(nz(len(x)),500,3800)*np.exp(-x*30),.002,.02),t+k*sp*rng.uniform(.5,1.4),g*(1-.6*k/n),p)
def whoosh(b,t,d=.35,g=.3,p=0.,up=False):
    x=ar(d); u=x/d; e=np.sin(pi*u**(1.6 if up else .8))**2; y=nz(len(x)); a=bp(y,300,1100)*(1-u if not up else 1-.7*u)+bp(y,900,4200)*(u if up else 1-.4*u); put(b,fade(a*e,.01,.02),t,g*1.6,p)
def ptoo(b,t,g=.6,p=0.):
    x=ar(.06); put(b,fade(sweep(700*np.exp(-x*45)+170)*np.exp(-x*55),.0008,.01),t,g,p); x=ar(.24); put(b,fade(bp(nz(len(x)),1400,8000)*np.exp(-x*13),.002,.05),t+.008,g*.8,p)
def snort(b,t,d=.5,g=.4): x=ar(d); y=bp(nz(len(x)),250,2600); r=.5+.5*np.sign(np.sin(2*pi*np.cumsum(26+30*x/d)/SR)); put(b,fade(y*(.35+.65*lp(r,300))*(x/d)**.8,.02,.02),t,g*1.6)
def ding(b,t,g=.3,p=.3,f=2100.): x=ar(1.4); put(b,fade(sum(np.sin(2*pi*f*r*x)*np.exp(-x*(3.5+3*i))/(1+i) for i,r in enumerate((1,2.76,5.4))),.0008,.1),t,g,p)
def rattle(b,t,n=9,g=.12):
    for k in range(n): x=ar(.09); f=rng.uniform(1500,4200); put(b,fade(np.sin(2*pi*f*x)*np.exp(-x*60)+.3*nz(len(x))*np.exp(-x*140),.0005,.01),t+k*rng.uniform(.02,.055),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def bang(t,g=1.):
    x=ar(1.1); a=nz(len(x)); put(pt,fade(1.1*np.tanh(3*a*np.exp(-x*75))+.8*bp(a,120,1500)*np.exp(-x*12)+.9*sweep(48+190*np.exp(-x*32))*np.exp(-x*9)+.35*bp(a,1500,7000)*np.exp(-x*22),.0003,.2),t,g,.2)
    for k,(d_,q) in enumerate(((.09,.22),(.17,.14),(.29,.08))): put(fx,fade(bp(nz(len(x)),200,1600)*np.exp(-x*7),.004,.2),t+d_,g*q,(-.5,.5,-.3)[k])
# ---- the street
z=np.stack([bp(nz(N),90,600),bp(nz(N),90,600)],1)*.008; am+=z*np.where(np.arange(N)/SR<T('S09'),1,.3)[:,None]
def boing(b,t,g=.5): x=ar(.7); put(b,fade(sweep(140+260*(1-np.exp(-x*9))+70*np.sin(x*55)*np.exp(-x*4))*np.exp(-x*5),.002,.08),t,g)
def splort(b,t,g=.6,d=.45,p=0.):
    x=ar(d); put(b,fade(bp(nz(len(x)),350,2800)*(.5+.5*np.sign(np.sin(2*pi*np.cumsum(38+30*np.sin(x*17))/SR)))*np.exp(-x*3),.01,.1),t,g,p); wet(b,t+.03,g*.7,9,p,1.,d/10)
# 1: up, both arms
whoosh(pt,T('S01',.04),.34,.45,0,True); thud(pt,T('S01',.36),.8,58); rattle(fx,T('S01',.38),10,.12)
# 2: the shove
whoosh(pt,T('S02',0),.6,.28,-.4); whoosh(pt,T('S02',1.12),.24,.45,0,True); thud(pt,T('S02',1.32),.45,75)
# 3: the sad tyre
x=ar(1.0); put(pt,fade(hp(nz(len(x)),2500)*np.exp(-x*3),.01,.2),T('S03',.02),.16,-.3); whoosh(fx,T('S03',.5),.25,.3)
# 4: one squirt, and it pops back
splort(pt,T('S04',.08),.9,.42); boing(pt,T('S04',.52),.55); thud(pt,T('S04',.80),.5,60)
# 5: the cry, then double mustard
x=ar(1.0); put(fx,fade(sweep(430+90*np.sin(x*15)-70*x)*(.5+.5*np.sin(2*pi*5*x))**2*.5,.03,.1),T('S05',.05),.22,.3)
splort(pt,T('S05',1.22),.55,.7,.2); splort(pt,T('S05',1.34),.45,.6,.35); x=ar(.25); put(pt,fade(sweep(210-300*x)*np.exp(-x*9),.005,.05),T('S05',2.15),.3,.3)
# 6: down the six foot dog
splort(fx,T('S06',.4),.7,1.5)
# 7: the bun sits up, the hammer, nothing, BANG
x=ar(.35); put(pt,fade(sweep(200+500*x)*.4+.3*bp(nz(len(x)),400,2000),.02,.1),T('S07',.35),.25,.4); slap(pt,T('S07',.62),.3,.4)
x=ar(.05)
for o in(0,.055): put(pt,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),T('S07',1.35+o),.40,.4)
bang(T('S07',HIT),1.35); wet(pt,T('S07',HIT+.42),.75,26,-.3,.8,.045); thud(pt,T('S07',HIT+.62),.5,50,-.3)
for k,t in enumerate((.80,.88,.97,1.03,1.12)): thud(pt,T('S07',HIT+t),.22,110+15*k,-.3)
slap(pt,T('S07',HIT+1.18),.22,-.3); x=ar(.12); put(pt,fade(sweep(240-600*x)*np.exp(-x*20),.002,.03),T('S07',HIT+1.18),.25,-.3)
# 9: the noodle
x=ar(.7); put(pt,fade(sweep(300+420*x+20*np.sin(x*40))*.3,.05,.1),T('S09',.45),.16,.3)
# ---- the tune: a banjo, a tuba and a woodblock, in a fast two-four. My own notes, in C
hz=lambda m:440*2**((m-69)/12)
def banjo(t,m,d=.22,g=.12,p=.2): x=ar(d); f=hz(m); put(mu,fade(sum(np.sin(2*pi*f*k*x*(1+.0004*k))*np.exp(-x*(11+2.4*k))/k**.55 for k in range(1,14))+.25*nz(len(x))*np.exp(-x*400),.001,.03),t,g,p)
def tuba(t,m,d=.24,g=.22): x=ar(d); f=hz(m); put(mu,fade(sum(np.sin(2*pi*f*k*x)/k**1.6 for k in range(1,7))*(1-np.exp(-x*60))*np.exp(-x*3),.01,.05),t,g,-.15)
def block(t,g=.08): x=ar(.06); put(mu,fade(np.sin(2*pi*1250*x)*np.exp(-x*90),.0005,.01),t,g,.35)
S16=60/148/4
CH=[(36,43,(64,67,72)),(36,43,(64,67,72)),(31,38,(62,65,71)),(36,43,(64,67,72))]
ME=[76,79,84,79, 76,79,84,86, 88,86,84,79, 81,79,76,72, 74,77,83,77, 74,77,83,84, 84,None,88,None, 84,None,None,None]
def tune(a,b):
    k=0; t=a
    while t<b-.03:
        lo,fi,ch=CH[(k//8)%4]; q=k%8
        if q in(0,4): tuba(t,lo if q==0 else fi)
        if q in(2,6): [banjo(t,m,.18,.055,-.3) for m in ch]; block(t)
        m=ME[k%32]
        if m: banjo(t,m,.24,.13)
        k+=1; t+=S16
STOP=T('S07',.35); tune(T('S01',.25),STOP)
x=ar(.34); put(mu,fade(sweep(900*np.exp(-x*7)+60)*.5+.4*bp(nz(len(x)),600,3000)*np.exp(-x*8),.002,.08),STOP,.22)
for o,c in((0,(72,76,79)),(.22,(74,77,83)),(.44,(72,76,79,84))): [banjo(T('S09',.05+o),m,.9 if o>.4 else .2,.10,(m-78)*.05) for m in c]; tuba(T('S09',.05+o),36 if o!=.22 else 43,.8 if o>.4 else .2,.4)
tuba(T('S09',1.15),36,.5,.4); block(T('S09',1.15),.2)
# a true hush between the music stopping and the shot
tt=np.arange(N)/SR; gate=(np.clip((tt-T('S07',1.45))/.1,0,1)*(tt<T('S07',HIT-.01)))[:,None]
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*13)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.35,.14)*.62*(1-.86*ev)+room(pt,.35,.12)*.62*(1-.58*ev)+room(mu,.3,.08)*.95*(1-.78*ev)+am*1.2*(1-.5*ev)*(1-gate); vx=room(vo,.3,.05)
fd=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None]; m=(vx+bed)*fd
e=np.sqrt(np.maximum(sosfilt(butter(1,6,'low',fs=SR,output='sos'),(m**2).mean(1)),1e-9)); g=np.minimum(1,(e/.12)**-.5); m=m*g[:,None]
def limit(x,c): p=maximum_filter1d(np.abs(x).max(1),5); q=np.minimum(1,c/np.maximum(p,1e-9)); q=uniform_filter1d(minimum_filter1d(q,481),241); return x*q[:,None]
def lufs(p): s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=s[s.rindex('Summary'):]; return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(8):
    y=limit(m*G,.69); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True); L=lufs(sys.argv[1])
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print('LUFS, range, true peak',L,'length',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
r=lambda x,i,j:np.sqrt((bp(x.mean(1),400,5000)[i:j]**2).mean())
for n,a,b in LN: i,j=int(a*SR),int(b*SR); print(n,'%.2f-%.2f'%(a,b),'voice over the rest %.1f dB'%(20*np.log10(r(vx,i,j)/r(bed,i,j))))
