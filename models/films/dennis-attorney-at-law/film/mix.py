"""mix.py OUT.wav : the sound of the Dennis, Attorney at Law commercial. A lawyer selling himself, a cheap courtroom jingle on organ and drums, four meals and one gunshot. All made here except the voices.
The tools (voices, thuds, slaps, wet sounds, the gun, the drum machine, the room and the final levels) come from the Rug Exchange commercial's mix.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL,C3,C4,C5,C7,HIT
W=json.load(open(H+'/words.json')); SR=48000; N=int(round(TOTAL*SR)); rng=np.random.default_rng(5); T=lambda s,t=0.:START[s]+t; D={s['id']:s for s in SHOTS}; E=lambda s:START[s]+D[s]['s']; pi=np.pi
vo,fx,pt,mu,am=(np.zeros((N,2)) for _ in range(5))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def sos(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
bp=lambda x,a,b:sos(x,[a,b],'band'); hp=lambda x,f:sos(x,f,'high'); lp=lambda x,f:sos(x,f,'low')
ar=lambda d:np.arange(int(d*SR))/SR; nz=lambda n:rng.normal(size=n)
sweep=lambda f:np.sin(2*pi*np.cumsum(f)/SR)
def line(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../vo/{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=hp(x,90); x=x+.55*bp(x,2000,5200); e=np.sqrt(lp(x*x,7).clip(1e-7)); r=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean()); x=x*(np.maximum(e,.12*r)/r)**-.45; return x/np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())*.16
LN=[]
for s in SHOTS:
    for n,t in s.get('vo') or []:
        put(vo,fade(line(n),.005,.04),T(s['id'],t),{'d2':.92,'s1':1.}.get(n,1.),{'S06':-.15,'S08':.15}.get(s['id'],0)); LN+=[(q,T(s['id'],t+a),T(s['id'],t+b)) for a,b,q in W[n]]
z=np.stack([bp(nz(N),70,420),bp(nz(N),70,420)],1)*.010+np.sin(2*pi*60*np.arange(N)/SR)[:,None]*.003; am+=z
# ---- things
def thud(b,t,g=.5,f=60,p=0.): x=ar(.35); put(b,fade(sweep(f+130*np.exp(-x*28))*np.exp(-x*11)+.6*bp(nz(len(x)),150,1800)*np.exp(-x*30),.001,.06),t,g,p)
def slap(b,t,g=.5,p=0.): x=ar(.12); put(b,fade(bp(nz(len(x)),700,5500)*np.exp(-x*55),.0005,.02),t,g,p)
def wet(b,t,g=.4,n=6,p=0.,r=1.,sp=.05):
    for k in range(n): d=rng.uniform(.05,.12)/r; x=ar(d); f=rng.uniform(320,900)*r; put(b,fade(sweep(f*np.exp(-x*14)+90)*np.exp(-x*22)+.5*bp(nz(len(x)),500,3800)*np.exp(-x*30),.002,.02),t+k*sp*rng.uniform(.5,1.4),g*(1-.6*k/n),p)
def whoosh(b,t,d=.35,g=.3,p=0.,up=False):
    x=ar(d); u=x/d; e=np.sin(pi*u**(1.6 if up else .8))**2; y=nz(len(x)); a=bp(y,300,1100)*(1-u if not up else 1-.7*u)+bp(y,900,4200)*(u if up else 1-.4*u); put(b,fade(a*e,.01,.02),t,g*1.6,p)
def rattle(b,t,n=9,g=.12):
    for k in range(n): x=ar(.09); f=rng.uniform(1500,4200); put(b,fade(np.sin(2*pi*f*x)*np.exp(-x*60)+.3*nz(len(x))*np.exp(-x*140),.0005,.01),t+k*rng.uniform(.02,.055),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def bang(t,g=1.):
    x=ar(1.1); a=nz(len(x)); put(pt,fade(1.1*np.tanh(3*a*np.exp(-x*75))+.8*bp(a,120,1500)*np.exp(-x*12)+.9*sweep(48+190*np.exp(-x*32))*np.exp(-x*9)+.35*bp(a,1500,7000)*np.exp(-x*22),.0003,.2),t,g,.2)
    for k,(d_,q) in enumerate(((.09,.22),(.17,.14),(.29,.08))): put(fx,fade(bp(nz(len(x)),200,1600)*np.exp(-x*7),.004,.2),t+d_,g*q,(-.5,.5,-.3)[k])
def rip(b,t,d=.22,g=.6,p=0.):
    """cloth: a run of threads letting go, faster and faster"""
    x=ar(d); r=np.cumsum(90+520*(x/d)**1.5)/SR; put(b,fade(bp(nz(len(x)),900,7500)*(.25+.75*((r%1)<.35))*(.4+.6*x/d),.002,.03),t,g,p)
def munch(b,t,g=.4,p=0.,lo=260,hi=2600): x=ar(.13); put(b,fade(bp(nz(len(x)),lo,hi)*np.exp(-((x-.045)/.030)**2)*(.6+.4*np.sign(np.sin(2*pi*95*x))),.004,.03),t,g,p)
def chomp(b,t,g=1.,p=0.,crisp=.5):
    """teeth: jaws shut (a clack and a low knock), then the crunch"""
    x=ar(.05); put(b,fade((np.sin(2*pi*1350*x)+.6*np.sin(2*pi*2230*x))*np.exp(-x*150),.0004,.01),t,g*.7,p); thud(b,t,g*.75,95,p)
    for k in range(6): x=ar(.05); put(b,fade(bp(nz(len(x)),600,6500)*np.exp(-x*rng.uniform(70,130)),.0004,.01),t+.012+k*rng.uniform(.010,.024),g*crisp*rng.uniform(.5,1.1),p)
def metal(b,t,g=.4,p=0.,f=620,d=.9): x=ar(d); put(b,fade(sum(np.sin(2*pi*f*r*x+i)*np.exp(-x*(5+4*i))/(1+.4*i) for i,r in enumerate((1,2.32,3.87,5.11,7.3)))+.5*bp(nz(len(x)),1500,8000)*np.exp(-x*60),.0004,.1),t,g*.5,p)
def bonk(b,t,g=.5,p=0.):
    """the judge's gavel"""
    for o,q in((0,1),): x=ar(.22); put(b,fade((np.sin(2*pi*420*x)*np.exp(-x*38)+.7*np.sin(2*pi*905*x)*np.exp(-x*60)+.35*sweep(90+120*np.exp(-x*40))*np.exp(-x*20)+.5*bp(nz(len(x)),900,5000)*np.exp(-x*160)),.0004,.04),t+o,g*q,p)
def flap(b,t,d,g=.2,r=22.):
    x=ar(d); put(b,fade(bp(nz(len(x)),180,1500)*np.maximum(0,np.sin(2*pi*r/2*x))**3,.01,.05),t,g)
def step_(b,t,g=.2,p=0.): thud(b,t,g*.6,85,p); x=ar(.05); put(b,fade(bp(nz(len(x)),900,4200)*np.exp(-x*110),.0006,.01),t,g,p)
# S01: two knocks of the gavel, the camera flying in, wings
bonk(pt,T('S01',0),.75); bonk(pt,T('S01',.17),.65); whoosh(pt,T('S01',.06),.40,.42,0,True); thud(pt,T('S01',.44),.5,55); slap(pt,T('S01',.10),.22); flap(fx,T('S01',.08),.35,.5); flap(fx,T('S01',.5),1.2,.14,20*2/6.28)
# S02: the whole face at the lens; the band goes quiet
whoosh(pt,T('S02',-.02),.20,.45,0,True); thud(pt,T('S02',.17),.42,72)
# S03: nothing. chomp. chewing.
chomp(pt,T('S03',C3-.02),1.0,-.1,.55)
for k in range(5): munch(pt,T('S03',C3+.17+.17*k),.40,.05)
# S04: teeth through a crowbar
chomp(pt,T('S04',C4-.02),1.0,0,.9); metal(pt,T('S04',C4),.55,-.1,700,.7)
for k in range(3): munch(pt,T('S04',C4+.18+.17*k),.45,0,500,5200)
metal(fx,T('S04',C4+.36),.12,.2,1900,.25)
# S05: a car
for k,o in enumerate((-.03,.07,.16)): chomp(pt,T('S05',C5+o),1.05-.12*k,(-.3,.25,0)[k],.8)
metal(pt,T('S05',C5),.75,0,190,1.4); metal(pt,T('S05',C5+.08),.35,.3,460,.9); rattle(pt,T('S05',C5+.03),16,.16); thud(pt,T('S05',C5+.02),.6,42); whoosh(pt,T('S05',C5+.05),.32,.32,0,True)
flap(fx,T('S05',C5+.4),1.6,.16,18*2/6.28); metal(fx,T('S05',2.62),.30,-.5,880,.5); rattle(fx,T('S05',2.66),4,.10)    # something falls off
# S06: somebody else's shoes, all the way through
for t,p in((.10,-.1),(.62,.1),(1.14,.3)): step_(pt,T('S06',t),.30,p)
# S07: a step cut short, teeth, two tugs, a very expensive rip
whoosh(pt,T('S07',0),.16,.35,-.2,True); chomp(pt,T('S07',.15),1.05,-.05,.35); [(rip(pt,T('S07',t),.09,.20,0),whoosh(fx,T('S07',t),.12,.25,-.1)) for t in(.20,.42)]
rip(pt,T('S07',.60),.22,.75,0); chomp(pt,T('S07',C7),.7,-.1,.3); whoosh(pt,T('S07',C7),.25,.4,-.3); [munch(pt,T('S07',C7+.22+.16*k),.36,-.2,200,1700) for k in range(2)]
# S08: chewing, politely, under the line; one swallow is never heard
for k in range(18): t=.04+.16*k; munch(fx,T('S08',t),.42 if t<.3 else .22,-.35,200,1700)
# S09: hammer, BANG
whoosh(pt,T('S09',0),.18,.25,.3,True); x=ar(.05)
for o in(0,.055): put(pt,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),T('S09',.27+o),.42,.3)
bang(T("S09",HIT),2.2); wet(pt,T('S09',HIT+.45),.75,24,-.25,.8,.045); thud(pt,T('S09',HIT+.75),.5,50,-.25); x=ar(.7); put(pt,fade(bp(nz(len(x)),250,2200)*(.6+.4*np.sin(2*pi*13*x))*np.sin(pi*x/.7)**2,.02,.1),T('S09',HIT+.45),.30,-.25)
for k,t in enumerate((1.02,1.09,1.17,1.24)): thud(pt,T('S09',HIT+t),.20,110+15*k,-.25)
TAP=HIT-.12+.36+.62; whoosh(fx,T('S09',HIT+.24),.5,.16,-.3); x=ar(.10); put(pt,fade(np.sin(2*pi*980*x)*np.exp(-x*70)+.5*bp(nz(len(x)),700,3500)*np.exp(-x*90),.0005,.02),T("S09",TAP),.24,-.25); slap(pt,T("S09",TAP),.12,-.25)
# ---- the jingle: a walking bass, a drum machine and a wheezy courtroom organ. My own notes, in G minor going major when the car is gone
hz=lambda m:440*2**((m-69)/12); BT=60/132; ST=BT/4
def organ(t,d,m,g=.05,p=0.):
    x=ar(d); f=hz(m)*(1+.004*np.sin(2*pi*6.2*x)); y=sum(a*sweep(f*h) for h,a in((.5,.35),(1,1.),(1.5,.30),(2,.55),(3,.30),(4,.22),(6,.10))); put(mu,fade(np.tanh(y*.8)+.4*bp(nz(len(x)),1500,5000)*np.exp(-x*140),.004,.03),t,g,p)
def bass(t,d,m,g=.3): x=ar(d); f=hz(m); y=sum(np.sin(2*pi*f*k*x)*np.exp(-x*(4+2.6*k))/k for k in range(1,9)); put(mu,fade(np.tanh(y*1.6),.002,.02),t,g)
def kick_(t,g=.5): x=ar(.18); put(mu,fade(sweep(48+150*np.exp(-x*45))*np.exp(-x*17),.0008,.03),t,g)
def clap(t,g=.2):
    for o in(0,.011,.022): x=ar(.14); put(mu,fade(bp(nz(len(x)),900,5200)*np.exp(-x*(120 if o<.02 else 26)),.0005,.03),t+o,g)
def hat(t,g=.06): x=ar(.04); put(mu,fade(hp(nz(len(x)),7000)*np.exp(-x*95),.0005,.01),t,g,.3)
def vamp(a,b,ch,big=False,pick=None):
    """ch: per bar (walking notes, chord)"""
    k=0
    while a+k*ST<b-.03:
        t=a+k*ST; q=k%16; wl,c=ch[(k//16)%len(ch)]; D_=lambda d:min(d,b-t)
        if q%4==0: bass(t,D_(BT*.85),wl[q//4],.30)
        if q in(0,8): kick_(t)
        if q in(4,12): clap(t,.22 if big else .14)
        if q%4 in(0,3): hat(t,.07 if q%4==0 else .045)
        if q in((2,6,10,14) if not big else (0,2,6,8,10,14)): [organ(t,D_(.10 if not big else .16),m,.028 if not big else .040,-.25) for m in c]
        k+=1
Gm=((43,46,50,53),(58,62,67)); Cm=((48,51,55,51),(60,63,67)); D7=((50,54,57,60),(60,62,66)); G_=((43,47,50,52),(59,62,67)); C_=((48,52,55,57),(60,64,67))
vamp(T('S01',.44),T('S01',1.75),[Gm]); [organ(T('S01',.44+o),d,m,.075,.2) for o,d,m in((0,.2,74),(2*ST,.1,74),(3*ST,.1,72),(4*ST,.32,70),(8*ST,.4,67))]
for k in range(3): x=ar(.10); put(mu,fade(np.sin(2*pi*hz(79)*x)*np.exp(-x*40),.001,.02),T('S02',.18+k*BT),.09); bass(T('S02',.18+k*BT),.25,43,.18)     # under the whisper: a clock
# shots 3 and 4: polite waiting music; it stops dead for each bite and comes back a little higher
vamp(T('S03',0),T('S03',C3-.03),[G_]); [organ(T('S03',o*ST),.10,m,.06,.2) for o,m in((0,74),(2,71),(4,74),(6,79))]
vamp(T('S03',C3+.22),E('S03')-.02,[C_]); vamp(T('S04',0),T('S04',C4-.03),[C_]); [organ(T('S04',o*ST),.10,m,.06,.2) for o,m in((0,76),(2,72),(4,76))]; vamp(T('S04',C4+.22),E('S04')-.02,[D7])
vamp(T('S05',0),T('S05',C5-.05),[G_]); [organ(T('S05',o*ST),.10,m,.06,.2) for o,m in((0,79),(2,74),(4,79),(6,83))]
S5=T('S05',C5+.25); STOP=T('S07',.13); vamp(S5,STOP,[G_,C_,D7],True); [organ(S5+o*ST,l*ST*.9,m,.07,.2) for o,l,m in((0,3,83),(3,3,79),(6,2,83),(8,4,86),(12,4,83),(16,3,84),(19,3,79),(22,2,76),(24,4,84)) if S5+(o+l)*ST<STOP]
x=ar(.42); put(mu,fade(sweep(560*np.exp(-x*6.5)+45)*.5+.4*bp(nz(len(x)),500,2600)*np.exp(-x*8),.002,.08),STOP,.26)       # the bite pulls the plug on the band
bass(T('S08',.02),1.2,31,.26)                                          # one low note: him
for o,m in((0,43),(.0,31)): bass(T('S09',.02),.42,m,.22)
# the book: three chords of the jingle, the gavel, and the low note
for o,d,c,r in((0,.17,(59,62,67,79),43),(.23,.15,(60,64,67,76),48),(.46,1.30,(59,62,67,71,79),43)): [organ(T('S10',.04+o),d,m,.055,(m-67)*.03) for m in c]; bass(T('S10',.04+o),.9 if o>.4 else .2,r,.40); kick_(T('S10',.04+o)); clap(T('S10',.04+o),.2)
bonk(pt,T('S10',.50),.55); bass(T('S10',1.25),.7,31,.42)
def room(x,d=.35,w=.10): n=int(d*SR); r=nz((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
# ---- the mix
v=np.abs(vo).max(1); hop=480; ev=np.array([v[i:i+hop].max() for i in range(0,len(v),hop)]); k=np.exp(-.5*(np.arange(-20,21)/6)**2); ev=np.interp(np.arange(N),np.arange(len(ev))*hop,np.convolve(np.minimum(1,ev*10),k/k.sum(),'same'))[:,None]; ev=np.clip(ev*1.25,0,1)
bed=room(fx,.4,.16)*.62*(1-.80*ev)+room(pt,.4,.14)*.62*(1-.55*ev)+room(mu,.3,.08)*.85*(1-.70*ev)+am*1.2*(1-.5*ev); vx=room(vo,.35,.07)
fd=np.minimum(1,(N-np.arange(N))/(.10*SR))[:,None]; m=(vx+bed)*fd
e=np.sqrt(np.maximum(sosfilt(butter(1,6,'low',fs=SR,output='sos'),(m**2).mean(1)),1e-9)); g=np.minimum(1,(e/.12)**-.5); m=m*g[:,None]
def limit(x,c): p=maximum_filter1d(np.abs(x).max(1),5); q=np.minimum(1,c/np.maximum(p,1e-9)); q=uniform_filter1d(minimum_filter1d(q,481),241); return x*q[:,None]
def lufs(p): s=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=s[s.rindex('Summary'):]; return [float(re.search(q+r':\s+(-?[\d.]+)',s)[1]) for q in('I','LRA','Peak')]
G=1.5
for it in range(8):
    y=lp(lp(limit(lp(lp(m,14000),14000)*G,.80),15000),15000); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=y.astype(np.float32).tobytes(),check=True); L=lufs(sys.argv[1])
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print('LUFS, range, true peak',L,'length',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
r=lambda x,i,j:np.sqrt((bp(x.mean(1),400,5000)[i:j]**2).mean())
for n,a,b in LN: i,j=int(a*SR),int(b*SR); print(n,'%.2f-%.2f'%(a,b),'voice over the rest %.1f dB'%(20*np.log10(r(vx,i,j)/r(bed,i,j))))
for nm,a,b in(('opening',T('S01',0),T('S01',.3)),('chomp 1',T('S03',C3-.02),T('S03',C3+.1)),('waiting music',T('S03',.1),T('S03',.8)),('car',T('S05',C5),T('S05',C5+.25)),('rip',T('S07',.6),T('S07',.82)),('before the bang',T('S09',.36),T('S09',.48)),('bang',T('S09',HIT),T('S09',HIT+.2)),('slump',T('S09',HIT+.5),T('S09',HIT+.9)),('tap',T('S09',TAP),T('S09',TAP+.08)),('book',T('S10',.46),T('S10',.9)),('voice',LN[0][1],LN[0][2])): i,j=int(a*SR),int(b*SR); print(nm,'%.1f dB'%(20*np.log10(np.sqrt((y[i:j]**2).mean()))))
