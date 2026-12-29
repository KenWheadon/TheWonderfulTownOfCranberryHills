"""mix.py OUT.wav : the sound of the Tony's Pizza commercial. Shouted lines, a fast little pizzeria tune, and every slap, spit and splat, all made here except the voices.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,SLAM,PT0,SP4,TH,ld,HIT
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
    for n,t in s.get('vo') or []: v=line(n); put(vo,fade(v,.005,.04),T(s['id'],t),{'s1':.95}.get(n,1.),{'S01':0,'S06':-.1,'S07':.08}.get(s['id'],0)); LN+=[(q,T(s['id'],t+a),T(s['id'],t+b)) for a,b,q in W[n]]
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
def snort(b,t,d=.5,g=.4): x=ar(d); y=bp(nz(len(x)),250,2600); r=.5+.5*np.sign(np.sin(2*pi*np.cumsum(26+30*x/d)/SR)); put(b,fade(y*(.35+.65*lp(r,300))*(x/d)**.8,.02,.02),t,g*1.6)
def ding(b,t,g=.3,p=.3,f=2100.): x=ar(1.4); put(b,fade(sum(np.sin(2*pi*f*r*x)*np.exp(-x*(3.5+3*i))/(1+i) for i,r in enumerate((1,2.76,5.4))),.0008,.1),t,g,p)
def rattle(b,t,n=9,g=.12):
    for k in range(n): x=ar(.09); f=rng.uniform(1500,4200); put(b,fade(np.sin(2*pi*f*x)*np.exp(-x*60)+.3*nz(len(x))*np.exp(-x*140),.0005,.01),t+k*rng.uniform(.02,.055),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def bang(t,g=1.):
    x=ar(1.1); a=nz(len(x)); put(pt,fade(1.1*np.tanh(3*a*np.exp(-x*75))+.8*bp(a,120,1500)*np.exp(-x*12)+.9*sweep(48+190*np.exp(-x*32))*np.exp(-x*9)+.35*bp(a,1500,7000)*np.exp(-x*22),.0003,.2),t,g,.2)
    for k,(d_,q) in enumerate(((.09,.22),(.17,.14),(.29,.08))): put(fx,fade(bp(nz(len(x)),200,1600)*np.exp(-x*7),.004,.2),t+d_,g*q,(-.5,.5,-.3)[k])
# S01: up from below, slam, shakers jump
whoosh(pt,T('S01',.06),.36,.42,0,True); rattle(fx,T('S01',.22),6,.10); whoosh(fx,T('S01',SLAM-.16),.18,.30); thud(pt,T('S01',SLAM),1.0,52); slap(pt,T('S01',SLAM),.8); rattle(pt,T('S01',SLAM+.03),12,.16); slap(pt,T('S01',SLAM+.26),.35); ding(pt,T('S01',SLAM+.01),.10)
# S02: round he goes, the shove
whoosh(pt,T('S02',0),.55,.32,-.4); whoosh(pt,T('S02',.90),.24,.50,0,True); thud(pt,T('S02',1.08),.45,70); slap(pt,T('S02',1.08),.25)
# S03: snort, fire hose
snort(pt,T('S03',.04),PT0-.10,.50); whoosh(fx,T('S03',PT0-.12),.14,.3); ptoo(pt,T('S03',PT0),1.)
x=ar(.42); put(pt,fade(bp(nz(len(x)),900,6500)*np.exp(-x*5)*(.6+.4*np.sin(2*pi*31*x)),.004,.08),T('S03',PT0+.02),.5); wet(pt,T('S03',PT0+.20),.75,16,0,1.3,.024); slap(pt,T('S03',PT0+.21),.4)
# S04: grabbed, shaken, spat on
thud(pt,T('S04',.15),.6,80); slap(pt,T('S04',.15),.4); rattle(pt,T('S04',.18),14,.07)
for t in np.arange(.25,1.0,.137): whoosh(fx,T('S04',t),.13,.22,.5*np.sign(np.sin(t*23)))
snort(fx,T('S04',1.03),.15,.25); ptoo(pt,T('S04',SP4),1.1); wet(pt,T('S04',SP4+.10),1.0,7,0,1.,.03); slap(pt,T('S04',SP4+.10),.7); x=ar(1.0); put(fx,fade(sweep(520-170*x+25*np.sin(x*21))*.10*(1+np.sin(2*pi*17*x))+.10*bp(nz(len(x)),900,2600)*(.5+.5*np.sin(2*pi*9*x)),.05,.3),T('S04',SP4+.28),.35)   # the squeak of it sliding down
# S05: the pizza, then the man
whoosh(pt,T('S05',TH-.14),.24,.50,0,True); thud(pt,T('S05',TH+.13),1.0,56); slap(pt,T('S05',TH+.13),.9); wet(pt,T('S05',TH+.14),1.,12,0,.9,.03); whoosh(pt,T('S05',1.0),.30,.40); thud(pt,T('S05',ld),1.1,46); slap(pt,T('S05',ld),.45); rattle(fx,T('S05',ld+.03),8,.08)
# S06: two stabs, the door, nothing at all, BANG
whoosh(fx,T('S06',.02),.15,.25); whoosh(pt,T('S06',.70),.34,.42,0,True)
x=ar(.30); put(pt,fade(sweep(330+90*np.sin(x*9)+120*x)*(.5+.5*np.sign(np.sin(2*pi*38*x)))*.4,.03,.08),T('S06',1.80),.14,.5)   # the door creaks
x=ar(.05)
for o in(0,.055): put(pt,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),T('S06',2.34+o),.40,.4)   # the hammer
bang(T('S06',HIT),1.35); wet(pt,T('S06',HIT+.42),.75,26,-.3,.8,.045); thud(pt,T('S06',HIT+.62),.5,50,-.3); x=ar(.7); put(pt,fade(bp(nz(len(x)),250,2200)*(.6+.4*np.sin(2*pi*13*x))*np.sin(pi*x/.7)**2,.02,.1),T('S06',HIT+.40),.30,-.3)
for k,t in enumerate((.80,.88,.97,1.03,1.12)): thud(pt,T('S06',HIT+t),.22,110+15*k,-.3)     # five meatballs
slap(pt,T('S06',HIT+1.18),.22,-.3); x=ar(.12); put(pt,fade(sweep(240-600*x)*np.exp(-x*20),.002,.03),T('S06',HIT+1.18),.25,-.3)   # the hat
# ---- the tune: an accordion, a plucked bass and a tambourine, much too fast. My own notes, in G
hz=lambda m:440*2**((m-69)/12)
def reed(t,d,m,g=.07,p=0.):
    x=ar(d); a=0
    for det in(-.006,0,.0065): q=(hz(m)*(1+det)*x+rng.uniform(0,1))%1; a=a+(2*q-1)-.55*(2*((q+.31)%1)-1)
    put(mu,fade(bp(a,260,4200)*(.82+.18*np.sin(2*pi*6.2*x)),.010,.03),t,g,p)
def pluck(t,m,d=.35,g=.25,p=0.): x=ar(d); f=hz(m); put(mu,fade(sum(np.sin(2*pi*f*k*x)*np.exp(-x*(5+3.2*k))/k**1.1 for k in range(1,9)),.002,.05),t,g,p)
def tamb(t,g=.10,l=False): x=ar(.16 if l else .07); put(mu,fade(hp(nz(len(x)),5200)*np.exp(-x*(22 if l else 50)),.001,.02),t,g,.25)
B8=60/176/1.5   # an eighth of 6/8
CH=[(43,(67,71,74)),(43,(67,71,74)),(50,(66,69,72)),(50,(66,69,72)),(50,(66,72,74)),(50,(66,69,72)),(43,(67,71,74)),(43,(67,71,74))]
ME=[79,78,79,83,79,74, 81,79,81,86,83,79, 84,83,81,78,81,84, 81,78,74,72,74,78, 86,85,86,84,81,78, 76,78,81,84,81,78, 79,83,86,83,79,74, 79,None,None,91,None,None]
def tune(a,b,g=1.):
    k=0; t=a
    while t<b-.03:
        bar=(k//6)%8; root,ch=CH[bar]; q=k%6
        if q in(0,3): pluck(t,root if q==0 else root+7,.4,.36*g,-.1); tamb(t,.13*g,True)
        else:
            tamb(t,.06*g)
            if q in(2,5): [reed(t,min(.09,b-t),m-12,.050*g,-.3) for m in ch]
        m=ME[k%48]
        if m: reed(t,min(B8*(2.6 if ME[(k+1)%48] is None else .92),b-t),m,.085*g,.2)
        k+=1; t+=B8
STOP=T('S06',1.84); tune(T('S01',.30),STOP,1.)
for i,m in enumerate((55,62,67,71)): pluck(T('S01',.30),m,.8,.16)
x=ar(.34); put(mu,fade(sweep(900*np.exp(-x*7)+60)*.5+.4*bp(nz(len(x)),600,3000)*np.exp(-x*8),.002,.08),STOP,.22)   # the band sees the gun
# the book: ta-daa, and one low note for the detective
for o,d,c in((0,.16,(67,71,74,79)),(.24,.14,(66,69,74,78)),(.48,1.35,(67,71,74,79,83))): [reed(T('S08',.05+o),d,m,.075,(m-73)*.04) for m in c]; pluck(T('S08',.05+o),43 if o!=.24 else 50,.9 if o>.4 else .2,.45); tamb(T('S08',.05+o),.2,True)
pluck(T('S08',1.30),31+12,1.0,.42); pluck(T('S08',1.30),49,1.0,.16)
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*13)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.35,.14)*.62*(1-.86*ev)+room(pt,.35,.12)*.62*(1-.58*ev)+room(mu,.3,.08)*.95*(1-.78*ev)+am*1.2*(1-.5*ev); vx=room(vo,.3,.05)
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
for nm,a,b in(('gap before the bang',T('S06',2.1),T('S06',2.33)),('bang',T('S06',HIT),T('S06',HIT+.2)),('tune alone',T('S03',.05),T('S03',.5)),('spit',T('S03',PT0),T('S03',PT0+.3)),('voice',LN[0][1],LN[0][2])): i,j=int(a*SR),int(b*SR); print(nm,'%.1f dB'%(20*np.log10(np.sqrt((y[i:j]**2).mean()))))
