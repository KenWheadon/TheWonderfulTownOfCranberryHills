"""mix.py OUT.wav : the sound of this commercial. Everything here is made in code except the voices. Tools from the Dennis, Attorney at Law mix.
buses: vo voices, fx what goes under a line, pt short hits that stay loud under a line, mu music, am the room"""
import sys,os,re,json,subprocess,numpy as np, bpy
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d,maximum_filter1d
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import shots as Z
from shots import SHOTS,START,TOTAL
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
        put(vo,fade(line(n),.005,.04),T(s['id'],t),{'s1':1.,'q4':1.35,'b4':1.15}.get(n,1.),0); LN+=[(q,T(s['id'],t+a),T(s['id'],t+b)) for a,b,q in W[n]]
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
def quack(b,t,g=.5,p=0.,r=1.,d=.20):
    """a buzzy reed through two hollow places in a beak"""
    x=ar(d); f=r*(330-110*x/d+40*np.exp(-x*60)); ph=np.cumsum(f)/SR; y=2*(ph%1)-1+.5*(2*((ph*.503)%1)-1); y=1.2*bp(y,850*r**.5,1450*r**.5)+.9*bp(y,2000*r**.4,3000*r**.4)+.25*lp(y,700); y*=np.minimum(1,x/.012)*np.exp(-np.maximum(0,x-.6*d)*22/d*.2); put(b,fade(np.tanh(2.2*y),.003,.04),t,g*.6,p)
def ding(b,t,f=1760,g=.2,p=0.,d=1.): x=ar(d); put(b,fade((np.sin(2*pi*f*x)+.4*np.sin(2*pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*5),.001,.1),t,g,p)
def click(b,t,g=.3,p=0.): x=ar(.05); put(b,fade(bp(nz(len(x)),1500,6000)*np.exp(-x*120)+.4*np.sin(2*pi*2900*x)*np.exp(-x*110),.0005,.01),t,g,p)
def cock(t,g=.42): [click(pt,t+o,g,.2) for o in(0,.055)]
def slump(t,p=0.): wet(pt,t+.45,.75,24,p,.8,.045); thud(pt,t+.75,.5,50,p); x=ar(.7); put(pt,fade(bp(nz(len(x)),250,2200)*(.6+.4*np.sin(2*pi*13*x))*np.sin(pi*x/.7)**2,.02,.1),t+.45,.30,p); [thud(pt,t+q,.20,110+15*k,p) for k,q in enumerate((1.02,1.09,1.17,1.24))]
def cutoff(t): x=ar(.35); put(mu,fade(sweep(560*np.exp(-x*6.5)+45)*.5,.002,.08),t,.22)
# ---- Gary
BPM=138
# ---- the jingle: a walking bass, a drum machine and a wheezy courtroom organ. My own notes, in G minor going major when the car is gone
hz=lambda m:440*2**((m-69)/12); BT=60/BPM; ST=BT/4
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
def mallet(t,d,m,g=.1,p=0.): x=ar(max(.12,min(.5,d*1.6))); f=hz(m); put(mu,fade((np.sin(2*pi*f*x)*np.exp(-x*9)+.35*np.sin(2*pi*f*3.93*x)*np.exp(-x*26)+.12*np.sin(2*pi*f*9.2*x)*np.exp(-x*60)),.0008,.04),t,g*1.6,p)
def chip(t,d,m,g=.05,p=0.): x=ar(d); f=hz(m)*(1+.006*np.sin(2*pi*7*x)); put(mu,fade(lp(np.sign(sweep(f)+.35),5200)*np.exp(-x*3.5),.002,.03),t,g*.9,p)
def vibes(t,d,m,g=.1,p=0.): x=ar(max(.5,d*1.5)); f=hz(m); put(mu,fade((np.sin(2*pi*f*x)+.18*np.sin(2*pi*f*4*x)*np.exp(-x*9))*np.exp(-x*2.6)*(1+.35*np.sin(2*pi*5.5*x)),.003,.15),t,g,p)
def tune(ins,a,b,N_,g,p=.2):
    for o,l,m in N_:
        if a+o*ST<b-.05: ins(a+o*ST,min(l*ST*.9,b-a-o*ST),m,g,p)
Gm=((43,46,50,53),(58,62,67)); Cm=((48,51,55,51),(60,63,67)); D7=((50,54,57,60),(60,62,66)); G_=((43,47,50,52),(59,62,67)); C_=((48,52,55,57),(60,64,67)); F_=((41,45,48,50),(57,60,65)); Am=((45,48,52,48),(57,60,64)); Em=((40,43,47,50),(55,59,64))
def end(ins,sh,ks=((0,.17,(60,64,67,76),48),(.23,.15,(59,62,67,79),43),(.46,1.2,(60,64,67,72,84),36))):
    for o,d,c,r in ks: [ins(T(sh,.04+o),d,m,.06,(m-67)*.03) for m in c]; bass(T(sh,.04+o),.9 if o>.4 else .2,r,.40); kick_(T(sh,.04+o)); clap(T(sh,.04+o),.2)
A1=T('S01',.44); whoosh(pt,T('S01',.05),.40,.42,0,True); thud(pt,A1,.65,48); rattle(pt,A1,10,.16); [quack(fx,A1+.05+.11*k,.16,(-.3,.3,0)[k%3],1.1+.1*k) for k in range(3)]
ding(pt,T('S02',.12),1568,.10); x=ar(.5); put(fx,fade(bp(nz(len(x)),2500,8000)*np.exp(-x*5),.03,.1),T('S02',.15),.16,-.3); whoosh(pt,T('S02',.93),.20,.40,.1,True); ding(pt,T('S02',1.10),2349,.10,.3); quack(fx,T('S02',1.98),.25,.1)
F3=Z.F3; rattle(pt,T('S03',.08),7,.16); metal(pt,T('S03',F3-.05),.55,0,310,.4); thud(pt,T('S03',F3-.04),.5,90); whoosh(pt,T('S03',F3),.30,.5,0,True); thud(pt,T('S03',F3+.29),.7,75); quack(pt,T('S03',F3+.30),.95,0,.95,.27); quack(pt,T('S03',F3+.60),.75,0,1.05,.24); [flap(fx,T('S03',F3+.05),.9,.35,10)]
whoosh(fx,T('S04',.55),.5,.25,.3); ding(pt,T('S04',1.10),2637,.07,.3); quack(pt,T('S04',1.25),.30,.3,2.1,.12)
F5=Z.F5; x=ar(F5); put(pt,fade(sweep(900-520*x/F5)*.35,.02,.02),T('S05',0),.22,-.4); thud(pt,T('S05',F5),1.2,38,-.2); thud(pt,T('S05',F5+.03),.7,70); rattle(pt,T('S05',F5+.03),16,.20); quack(pt,T('S05',1.12),1.15,-.2,.42,.62)
S6,HT=T('S06',0),T('S06',Z.HIT); C=T('S06',Z.L6-.45); click(pt,C,.45); click(pt,C+.03,.3); ding(pt,C+.05,988,.10); [rattle(fx,S6+q,2,.05) for q in(.3,.8)]
x=ar(.35); put(fx,fade((((np.sin(2*pi*17*x))>.8)*bp(nz(len(x)),900,3000)),.01,.02),T('S06',Z.L6),.10); cock(HT-.33); bang(HT,2.2); slump(HT,0); thud(pt,HT+.74,.22,130); [quack(pt if k<2 else fx,T('S06',q),.34,p,r) for k,(q,p,r) in enumerate(((3.5,-.4,1.),(3.65,.3,1.2),(3.9,-.3,.95),(4.05,.2,.9),(4.2,-.4,1.05),(4.35,.5,1.1)))]
[step_(fx,T('S07',q),.05,-.4) for q in(.2,.5)]; quack(pt,T('S07',2.0),.75,0,1.05,.2)
O_=[C_,Am,F_,G_]; TN=[(0,2,76),(2,2,79),(4,1,76),(5,3,72),(8,2,74),(10,2,76),(12,4,79),(16,2,81),(18,2,79),(20,1,76),(21,3,72),(24,2,74),(26,2,71),(28,4,72)]
vamp(A1,E('S02')-.02,O_); tune(chip,A1,E('S02')-.02,TN,.06)
vamp(T('S03',.0),T('S03',F3-.12),[D7]); vamp(T('S03',F3+1.0) if F3+1.<1.40 else E('S03'),E('S03'),[G_]); vamp(T('S04'),E('S04')-.02,[F_,C_]); tune(chip,T('S04'),E('S04')-.02,[(0,2,81),(2,2,79),(4,2,77),(6,2,76),(8,2,79),(10,2,76),(12,3,72)],.06); vamp(T('S05',F5+.08),E('S05'),[G_],True); STOP=S6+1.38; vamp(S6,STOP,O_,True); tune(chip,S6,STOP,TN,.075); cutoff(STOP)
bass(T('S07',.02),1.2,31,.26); end(chip,'S08'); quack(pt,T('S08',1.45),.6,.35,1.15)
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
