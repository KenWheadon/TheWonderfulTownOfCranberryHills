"""mix.py OUT.wav : RUG COURT soundtrack. Voices and recorded effects; the harpsichord, bassoon, plucked strings and lamp waltz are made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('/home/claude/w/i-saw-that/') if os.path.exists(os.path.expanduser('/home/claude/w/i-saw-that/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=np.array(a,float); n,m=(max(1,min(int(x*SR),len(a)//2)) for x in(i,o)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'b1':.95,'j2':1.1,'d4':1.15,'d8':1.15}.get(n,1.),{'b1':-.3,'d6':0}.get(n,0))
# ---- the courtroom
rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*5)[:N]; put(fx,fade(filt(rm,60,900),.3,.3),0,.05)
def chomp(t,g=1.,pan=0.,r=1.):
    i=int(rng.integers(5)); a,d=((.78,.34),(5.74,.22),(6.02,.16),(6.30,.14),(6.72,.50))[i]; cut('rip',a,d,t-.03,1.0*g,pan,r); cut('crunch',1.34,.36,t,.34*g,pan,.8*r); n=int(.09*SR); x=np.arange(n)/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(260*np.exp(-x*40)+70)/SR)*np.exp(-x*36),.001,.02),t,.50*g,pan)
def munch(t,d,g=.22,pan=0.):
    n=int(d/.405*2)
    for i in range(n): cut('crunch',(1.36,1.50,4.20,2.66)[i%4],.10,t+i*.2026,g*rng.uniform(.7,1.1),pan,rng.uniform(.62,.78),.05)
def flutter(t,d,g=.3,pan=0.,rate=24):
    n=int(d*SR); x=np.arange(n)/SR; w=filt(rng.normal(size=n),180,2600)*np.clip(np.sin(2*np.pi*rate*x+.6*np.sin(2*np.pi*1.3*x)),0,1)**1.5; put(fx,fade(w/abs(w).max(),.06,.15),t,g,pan)
def boing(t,f=180,g=.25,pan=0.): n=int(.55*SR); x=np.arange(n)/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*11*x)*np.exp(-x*5)))/SR)*np.exp(-x*6),.002,.08),t,g,pan)
def bong(t,g=.4,pan=0.):          # a head against a glass lamp
    n=int(1.6*SR); x=np.arange(n)/SR; put(fx,fade(sum(np.sin(2*np.pi*f*x)*np.exp(-x*k)*h for f,k,h in((612,3.2,1),(1490,5.,.55),(2630,8.,.35),(3920,12,.2))),.001,.1),t,g*.6,pan); cut('thud',.18,.30,t,.7*g,pan,.9)
def gavel(t,g=1.): cut('gavel',.24,.60,t,g,-.15,.95,.3); cut('thud',.18,.3,t,.5*g,-.15,.7)
def slide(t,d,f0,f1,g=.10,pan=0.): n=int(d*SR); x=np.arange(n)/n; put(fx,fade(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**x*(1+.012*np.sin(2*np.pi*6*x*d)))/SR),.03,.05),t,g,pan)
gavel(T('S01',.02),.9); gavel(T('S01',.30),.7)
for q in(1.4,3.0): cut('crunch',1.36,.34,T('S01',q),.14,-.5)
cut('crunch',1.36,.34,T('S03',.73),.85); munch(T('S03',.86),.3,.4); cut('rustle',.7,.5,T('S03',.05),.4); cut('rustle',.7,.5,T('S03',2.2),.3)
cut('whoosh',.72,.5,T('S04',-.10),.45,-.25,1.1); boing(T('S04',.16),210,.22,-.25); flutter(T('S04',.05),.5,.22,-.25)
cut('crunch',1.36,.34,T('S04',3.9),.45,.3); cut('cricket',1.0,.50,T('S05',.05),.55,.4); cut('cricket',1.0,.50,T('S05',1.68),.55,.4)
cut('rustle',.6,.8,T('S06',.1),.25,.2); slide(T('S07',.55),.5,520,980,.05); slide(T('S07',2.25),.4,700,1500,.05)
for q in(1.35,2.05,2.75,3.5,4.3,5.1,5.7): chomp(T('S08',q),.42,-.4)
munch(T('S08',1.6),4.4,.10,-.4); munch(T('S09',0),1.75,.36,.15); cut('gulp',.62,.4,T('S09',1.72),.9,.15); munch(T('S09',3.15),.8,.3,.15)
for sh in('S10','S11','S12'):
    cut('whoosh',.72,.5,T(sh,.42),.5,.3,1.2); flutter(T(sh,.5),.8,.25,.2)
    for k,q in enumerate((.80,1.02,1.24)): chomp(T(sh,q),1.,.2-.15*k,1.12-.06*int(sh[2]))
    munch(T(sh,1.4),.45,.30)
cut('gulp',.62,.5,T('S12',1.62),.9)
cut('cricket',1.0,.50,T('S14',.25),.9,.2); cut('cricket',1.0,.50,T('S14',1.0),.8,.2); cut('chain',3.4,.0+.4,T('S14',.0),.0); cut('rustle',.7,.6,T('S14',1.35),.35,.4); cut('whoosh',.72,.4,T('S14',3.02),.6,.2,1.2); chomp(T('S14',3.28),1.5,0,.75); munch(T('S14',3.5),.65,.45,.2)
cut('impact',.0,.8,T('S15',.0),.18); slide(T('S16',5.05),.9,440,880,.035); flutter(T('S16',5.5),1.45,.20)
flutter(T('S17',0),4.35,.42); flutter(T('S18',0),3.1,.12,-.3)
for q in(.42,1.66,2.86): bong(T('S17',q),.75); cut('chain',3.44,.5,T('S17',q+.03),.22,0,1.3)
bong(T('S18',.7),.22,-.3); bong(T('S18',2.6),.20,-.3); cut('crunch',1.36,.34,T('S18',.56),.6); munch(T('S18',.70),.35,.3); bong(T('S19',.35),.13)
cut('cricket',1.0,.50,T('S20',.25),.6,-.3); munch(T('S20',.55),.75,.34,.2)
gavel(T('S21',4.45),1.25); slide(T('S21',5.0),.75,300,620,.05,.3); cut('rustle',.7,.5,T('S21',5.8),.4)
cut('rip',.78,.34,T('S22',4.60),.7,0,.6); cut('whoosh',.55,.7,T('S22',4.55),.9,0,.75,.2); slide(T('S22',4.72),.55,1300,240,.07); cut('thud',.18,.5,T('S22',5.30),1.4,0,.7); cut('impact',0,.9,T('S22',5.30),.35); cut('flop',1.95,.4,T('S22',5.45),.6)
cut('rustle',.6,.9,T('S23',.0),.5); munch(T('S23',.0),.55,.35); munch(T('S24',.25),2.0,.20,-.3); slide(T('S24',3.72),.35,600,1300,.05,-.3)
chomp(T('S24',6.14),1.3,0,.85); munch(T('S25',.1),2.2,.34,-.3); cut('gulp',.62,.5,T('S25',2.05),.5,-.3); munch(T('S25',3.2),2.0,.26,-.3); cut('crunch',1.36,.34,T('S25',4.31),.75,.3)
# ---- music: a very pompous little court orchestra
hz=lambda m:440*2**((m-69)/12)
def harp(m,d=.9):      # harpsichord
    x=np.arange(int(d*SR))/SR; f=hz(m); k=np.arange(1,15); k=k[k*f<9000]; return fade((np.sin(2*np.pi*np.outer(x,k*f))*(np.sin(np.pi*k*.13)/k**.55)[None]*np.exp(-np.outer(x,2.6+.55*k))).sum(1),.001,.05)*.35
def bsn(m,d):          # bassoon
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.004*np.sin(2*np.pi*5*x)); p=2*np.pi*np.cumsum(f)/SR; return fade(sum(np.sin(p*k)*a for k,a in((1,.45),(2,.9),(3,1.),(4,.55),(5,.35),(6,.22),(7,.12))),.025,.06)*.22
def pz(m,d=.45): x=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.2*np.sin(6*np.pi*f*x)*np.exp(-x*16))*np.exp(-x*8),.002,.05)
def st(m,d,g=1.): x=np.arange(int(d*SR))/SR; o=0; 
def strs(m,d):
    x=np.arange(int(d*SR))/SR; o=0
    for c in(-.05,.0,.06): f=hz(m+c)*(1+.003*np.sin(2*np.pi*5.3*x+c*30)); p=2*np.pi*np.cumsum(f)/SR; o=o+sum(np.sin(p*k)/k**1.2 for k in range(1,8))
    return fade(o,.10,.18)*.12
def timp(m=38,d=.9): x=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*np.cumsum(f*(1+.25*np.exp(-x*30)))/SR)+.4*np.sin(2*np.pi*f*1.5*x)*np.exp(-x*7))*np.exp(-x*4.5),.001,.1)
def play(f,t,L,B,notes,g,pan=0.,**k):
    for q,m,d in notes:
        if q*B<L-.02: put(mu,f(m,min(d*B*1.02,L-q*B+.12)) if k.get('d',1) else f(m),t+q*B,g,pan)
# main tune, D minor with too much ceremony
MEL=[(0,74,.75),(.75,76,.25),(1,77,.5),(1.5,76,.5),(2,74,.5),(2.5,73,.5),(3,74,1),(4,69,.75),(4.75,70,.25),(5,72,.5),(5.5,70,.5),(6,69,.5),(6.5,67,.5),(7,69,1),(8,81,.5),(8.5,79,.5),(9,77,.5),(9.5,76,.5),(10,77,.5),(10.5,74,.5),(11,76,1),(12,77,.5),(12.5,76,.5),(13,74,.5),(13.5,73,.5),(14,74,2)]
BAS=[(0,50),(1,53),(2,57),(3,50),(4,53),(5,48),(6,53),(7,53),(8,50),(9,57),(10,58),(11,57),(12,55),(13,57),(14,50),(15,38)]
def court(t,L,g=1.,B=.44,full=True,start=0):
    M=[(q-start,m,d) for q,m,d in MEL if q>=start]; play(harp,t,L,B,[(q,m,1.6) for q,m,d in M],.30*g,-.2); play(harp,t,L,B,[(q,m-12,1.4) for q,m,d in M if q%1==0],.16*g,.2)
    play(pz,t,L,B,[(q-start,m-12 if m>50 else m,1.) for q,m in BAS if q>=start],.34*g); play(pz,t,L,B,[(q-start+.5,m+5,.8) for q,m in BAS if q>=start],.12*g,.3)
    if full: play(strs,t,L,B,[(q,m-12,d) for q,m,d in M],.30*g,.25); [put(mu,timp(38 if q%4 else 33),t+q*B,.28*g) for q in range(0,17,2) if q*B<L-.1]
def sneak(t,L,g=1.,B=.40,root=38):    # bassoon on tiptoe
    P=[(0,0),(1,3),(1.5,4),(2,7),(3,6),(3.5,3),(4,0),(5,-1),(5.5,2),(6,7),(7,8),(7.5,7)]
    for r in range(int(L/(8*B))+1): play(bsn,t+r*8*B,L-r*8*B,B,[(q,root+n,.32) for q,n in P],.20*g,-.15); play(pz,t+r*8*B,L-r*8*B,B,[(q+.5,root+24+(q%2)*3,.5) for q in range(8)],.13*g,.3)
def stab(t,notes=(38,50,57,62,65,69),g=.32,d=.7): [put(mu,harp(m,d+.5),t+.006*i,g*.6,-.2+.1*i) for i,m in enumerate(notes)]; [put(mu,strs(m,d),t,g*.45) for m in notes]; put(mu,timp(),t,g)
def pad(t0,L,notes,g=.10): [put(mu,strs(m,L),t0,g) for m in notes]
court(T('S01',.45),4.15,.68); stab(T('S02',0),g=.26); pad(T('S02',.3),4.2,(38,50,53),.10); pad(T('S02',4.4),1.4,(45,49,55),.10)
[put(mu,pz(m),T('S03',.1+.0*i)+.09*i,.18) for i,m in enumerate((62,65,69))]; sneak(T('S04',.35),4.1,.75)
stab(T('S06',.0),g=.30); court(T('S06',.55),4.2,.42,.40,False,8); sneak(T('S07',.1),3.7,.9); pad(T('S07',2.3),1.5,(57,61,64,67),.09)
pad(T('S08',0),2.9,(50,57,62,65),.14); pad(T('S08',2.95),3.1,(46,53,58,62),.14); play(strs,T('S08',.1),6.,.75,[(0,69,1.5),(1.5,70,.5),(2,69,1),(3,65,1),(4,74,1.5),(5.5,72,.5),(6,70,1),(7,69,1)],.20,.2)
stab(T('S09',.60),(37,49,55,58,64,67),.34,.5)
for i,sh in enumerate(('S10','S11','S12')): stab(T(sh,0),tuple(m+2*i for m in(38,50,57,62,65)),.24,.25); [put(mu,harp(74+2*i+n,.5),T(sh,.40)+.12*k,.22) for k,n in enumerate((0,-1,-3,-5,-7,-8,-10,-12))]
stab(T('S13',0),(43,50,55,59,62,67),.24,.4); pad(T('S13',.4),4.9,(43,50,55,59),.09); stab(T('S14',3.30),(36,48,54,57,60),.26,.2)
pad(T('S16',0),3.5,(50,57,62,66,69),.12); play(strs,T('S16',.1),3.4,.62,[(0,74,1),(1,76,1),(2,78,1),(3,81,2.4)],.17,.2); put(mu,timp(),T('S16',3.45),.18)
def waltz(t,L,g=1.):      # the lamp
    B=.40; C=[(50,(62,66,69)),(45,(61,64,67)),(47,(62,66,71)),(43,(59,62,67))]
    for b in range(int(L/(3*B))+1):
        r,c=C[b%4]; [put(mu,pz(m,.6),t+(b*3+q)*B,h*g) for q,m,h in((0,r,.36),) if (b*3+q)*B<L]; [put(mu,harp(m,.5),t+(b*3+q)*B,.09*g,.25) for q in(1,2) for m in c if (b*3+q)*B<L-.05]
    play(strs,t,L,B,[(0,78,2),(2,81,1),(3,79,2),(5,76,1),(6,78,2),(8,74,1),(9,71,2),(11,74,1),(12,78,3),(15,81,3)],.34*g,-.1)
    for i,(q,m) in enumerate((q,m) for q in range(0,int(L/B)) for m in((90,93,97)[q%3],)): x=np.arange(int(.8*SR))/SR; put(mu,fade(np.sin(2*np.pi*hz(m)*x)*np.exp(-x*6),.001,.05),t+q*B,.05*g,(-.4,.4)[i%2])
pad(T('S16',4.4),2.6,(62,66,69,73),.10); waltz(T('S17',0),7.55,1.); put(mu,timp(33),T('S19',0),.12)
sneak(T('S20',.0),1.25,.6); stab(T('S20',4.75),(38,45,50,54,57,62),.0); pad(T('S21',.1),4.1,(38,45,50,53),.11); stab(T('S21',4.47),(38,50,57,62,66,69,74),.34,.9); sneak(T('S21',5.35),2.1,.6)
pad(T('S22',.1),4.4,(43,50,55,58),.10); [put(mu,pz(43+(i%2)*3,.3),T('S22',.2)+.22*i,.18) for i in range(20)]
[put(mu,bsn(m,.3),T('S23',1.75)+.22*i,.24) for i,m in enumerate((50,49,48))]; [put(mu,harp(m,1.),T('S24',.05)+.05*i,.2) for i,m in enumerate((62,66,69,74,78))]; court(T('S24',.4),3.2,.30,.44,False); pad(T('S24',3.75),2.4,(57,60,63,66),.10)
court(T('S25',3.35),2.05,.85,.30,True,10.0); stab(T('S25',4.88),(38,50,57,62,66,69,74),.34,.42)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
