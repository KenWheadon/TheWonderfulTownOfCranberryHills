"""mix.py OUT.wav : NO STANDING soundtrack. Voices and recorded effects; the court orchestra (A plot), the lobby organ (B plot) and the alarm are made here."""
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
GAIN=dict(d8=.9,j15=.8,d9=.9,q6=1.05); PAN=dict(b1=-.3,t2=.25,t3=.25,c10=-.1)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17
        put(vo,fade(v,.005,.05),T(s['id'],t),GAIN.get(n,1.),PAN.get(n,0))
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
def blip(f,d=.05): t=np.arange(int(d*SR))/SR; return fade(np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t),.002,.02)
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
def alarm(a,b,g):
    n=int((b-a)*SR); t=np.arange(n)/SR; w=np.sign(np.sin(2*np.pi*3*(a+t)))*.5+.5; x=np.sin(2*np.pi*np.where(w>.5,740,590)*t); put(fx,fade(filt(np.tanh(x*2),300,2600),.01,.1),a,g,-.2)
E=lambda s:START[s]+next(x['s'] for x in SHOTS if x['id']==s)      # when a shot ends
SET={s['id']:s['set'] for s in SHOTS}
# ---- rooms: the court is a deep quiet one, the bank hums, the street has birds
rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*10)[:N]
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); 
    if s['set'] in('court','bank'): put(fx,fade(rm[i:j],.01,.01),i/SR,{'court':.035,'bank':.055}[s['set']])
cut('birds',.2,2.7,T('S10',0),.30,-.2,1.,.05)
def ding(t,g=.5,pan=0.):           # a bicycle bell
    for k in(0,.13): n=int(1.1*SR); x=np.arange(n)/SR; put(fx,fade(sum(np.sin(2*np.pi*f*x)*np.exp(-x*d)*h for f,d,h in((2310,5,1),(2342,5,.8),(4870,9,.5),(7340,14,.25))),.001,.1),t+k,g*.35,pan)
def crick(t,g=.5,pan=.35): cut('cricket',1.0,.50,t,g,pan)
def creak(t,d,g=.16,f0=90,f1=150):  # a courthouse moving
    x=np.arange(int(d*SR))/SR; u=x/d; f=f0+(f1-f0)*np.sin(np.pi*u); p=np.cumsum(f*(1+.10*np.sin(2*np.pi*7*x)))/SR; put(fx,fade(filt((((p%1)*2-1)*(rng.uniform(.6,1,len(x))))*np.sin(np.pi*u)**.6,70,1500),.04,.12),t,g); put(fx,fade(noise(d,40,260)*np.sin(np.pi*u),.05,.1),t,g*3.2)
def drag(t,d,g=.3,pan=0.): x=noise(d,300,3200)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**.5; put(fx,fade(x/abs(x).max(),.03,.06),t,g,pan)
def tugs(t,d,g=1.): cut('rustle',.7,.35,t-.12,.4*g,.1); cut('whoosh',.72,.45,t,.6*g,.1,.9); drag(t,d+.1,.34*g,-.2); cut('flop',1.76,.3,t+d,.3*g,0,.8)
def step(t,g=.2,pan=0.,r=1.): cut('thud',.18,.2,t,g,pan,r*1.5)
# ---- A1: the charge
for q in(.25,.55): gavel(T('S01',q),1.)
cut('rustle',.6,.8,T('S06',1.1),.2); cut('whoosh',.72,.4,T('S07',.12),.4,-.2,1.2); boing(T('S07',.42),230,.12,-.2); flutter(T('S07',.35),.6,.16)
crick(T('S05',.12),.45); crick(T('S08',1.05),.25); crick(T('S09',2.95),.45)
# ---- B1: the loan
munch(T('S14',.62),.75,.40); chomp(T('S14',.60),.7,0,1.15); cut('rustle',.7,.5,T('S14',.12),.4); cut('rustle',.7,.5,T('S12',2.2),.35); chomp(T('S12',2.85),.4,0,1.1)
crick(T('S18',.25),.35)
# ---- A2: exhibit A
ding(T('S19',4.35),.6); cut('rustle',.6,.7,T('S19',.1),.2); crick(T('S24',2.62),.35); crick(T('S25',2.35),.55); crick(T('S26',.35),.7); crick(T('S26',1.3),.6)
cut('rustle',.7,.6,T('S28',.05),.5,.2); drag(T('S28',.05),.4,.12,.2); cut('rustle',.7,.4,T('S30',.2),.3,.2); crick(T('S32',.35),.4)
# ---- A3: the back seat
cut('chain',3.44,.4,T('S34',.45),.22,-.1,1.3); step(T('S34',.4),.5,-.1); 
x=np.arange(int(1.0*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(620+90*np.sin(2*np.pi*3*x))/SR)*np.exp(-x*5),.004,.1),T('S36',2.55),.045)     # one small squeak
crick(T('S36',1.25),.6); cut('sigh',0,1.2,T('S38',.0),.0); cut('rustle',.6,.6,T('S37',.3),.15)
# ---- the pulls
tugs(T('S44',.7),.35,.8); creak(T('S45',.32),.85); tugs(T('S49',.45),.40,1.); creak(T('S50',.22),1.05,.22,75,130); [cut('chain',3.4,.12,T('S50',.3+.12*i),.10,0,1.5) for i in range(7)]
cut('inhale',0,1.2,T('S52',1.35),.35); tugs(T('S52',2.75),.6,1.5); cut('rip',.78,.34,T('S52',2.78),.6,0,.7)
cut('whoosh',.55,.9,T('S53',.35),1.1,0,.6,.2); drag(T('S53',.42),2.3,.55); creak(T('S53',.40),1.0,.2,60,160); slide(T('S53',.45),.6,1300,260,.07); flutter(T('S53',.45),2.4,.45,-.3)
for q,g,r,p in((1.10,1.4,.7,.3),(1.20,1.3,.8,0),(1.02,.8,.6,-.1)): cut('thud',.18,.5,T('S53',q),g,p,r)
cut('crash',0,1.6,T('S53',1.16),.75,-.1,1.,.5); ding(T('S53',1.75),.5)
cut('whoosh',.55,1.2,T('S54',0),.8,-.4,.6,.3); drag(T('S54',.0),2.35,.6,.1); [cut('pop',5.05,.12,T('S54',q),.35,p,.6) for q,p in((.42,-.4),(.95,-.1),(1.45,.1),(1.75,.3))]
flutter(T('S55',0),5.55,.10,-.1); [cut('chain',3.4,.10,T('S55',.0+.22*i),max(0,.14-.012*i),.2,1.4) for i in range(11)]; crick(T('S56',.1),.4)
gavel(T('S56',2.65),1.3)
# ---- both plots in one bank
for i in range(9): tugs(T('S57',.25+.62*i),.36,.42)
drag(T('S57',.1),5.2,.12,-.2); flutter(T('S57',1.4),4.6,.10,-.3); ding(T('S57',4.1),.5,-.2)
gavel(T('S58',.45),.0); cut('thud',.18,.3,T('S58',.5),.35,-.2,1.3); crick(T('S58',3.05),.35)
drag(T('S60',.75),.8,.16); cut('flop',1.76,.3,T('S60',1.52),.30); cut('register',1.95,1.5,T('S60',1.60),.55,.2,1.,.5)
cut('rustle',.7,.5,T('S61',.05),.2); chomp(T('S63',.12),1.1,0,.8); munch(T('S63',.3),1.15,.5); cut('gulp',.62,.4,T('S63',1.40),.9)
for i in range(6): put(fx,blip(900*2**(i/20)),T('S64',2.0+.2*i),.03,-.3)
D=1.7; t=np.arange(int(D*SR))/SR; f=1250*np.exp(-t*1.7)+60; put(fx,fade((2*((np.cumsum(f)/SR)%1)-1)*.35+np.sin(2*np.pi*np.cumsum(f)/SR),.01,.12),T('S65',.15),.28)
alarm(T('S65',.4),T('S67',.55),.075)
a_,b_=T('S66',1.75),T('S67',.55); t=np.arange(int((b_-a_)*SR))/SR; u=t/t[-1]; q=np.sin(2*np.pi*np.cumsum((130+420*u**2)*(1+.05*np.sin(2*np.pi*23*t)))/SR); put(fx,fade(np.tanh(q*2.5)*(.3+.7*u)*(.7+.3*np.sin(2*np.pi*17*t)),.02,.01),a_,.22)
cut('kaboom',0,4.2,T('S67',.55),1.5,-.05,1.,1.5); cut('pop',5.05,.12,T('S67',.55),1.1,0,.5)
for i in range(16): cut('flop',1.76,.35,T('S67',1.10+.10*i+rng.uniform(0,.06)),rng.uniform(.25,.6),rng.uniform(-.7,.5),rng.uniform(.85,1.4))
for q,g in((.35,.5),(.75,.35)): cut('flop',1.76,.35,T('S68',q),g,.1,1.6)
cut('bell',.45,1.1,T('S68',.95),.30,.35,1.35,.5); crick(T('S68',2.6),.4)
[step(T('S69',.05+.4*i),.25,-.3) for i in range(1)]; cut('rustle',.6,.6,T('S69',2.6),.25,-.3); crick(T('S71',2.0),.55)
# ---- in the dark
cut('whoosh',.72,.4,T('S72',.55),.25,-.3,1.2); flutter(T('S72',2.3),3.0,.16,-.1); bong(T('S72',5.32),.9)

# ---- music. A plot: a very pompous little court orchestra. B plot: one organ, which never stops being pleasant
hz=lambda m:440*2**((m-69)/12)
def harp(m,d=.9):      # harpsichord
    x=np.arange(int(d*SR))/SR; f=hz(m); k=np.arange(1,15); k=k[k*f<9000]; return fade((np.sin(2*np.pi*np.outer(x,k*f))*(np.sin(np.pi*k*.13)/k**.55)[None]*np.exp(-np.outer(x,2.6+.55*k))).sum(1),.001,.05)*.35
def bsn(m,d):          # bassoon
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.004*np.sin(2*np.pi*5*x)); p=2*np.pi*np.cumsum(f)/SR; return fade(sum(np.sin(p*k)*a for k,a in((1,.45),(2,.9),(3,1.),(4,.55),(5,.35),(6,.22),(7,.12))),.025,.06)*.22
def pz(m,d=.45): x=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.2*np.sin(6*np.pi*f*x)*np.exp(-x*16))*np.exp(-x*8),.002,.05)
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
def org(m,d,g=1.): t=np.arange(int(d*SR))/SR; f=hz(m); v=1+.004*np.sin(2*np.pi*5.8*t); p=2*np.pi*np.cumsum(f*v)/SR; return fade(np.sin(p)+.45*np.sin(2*p)+.18*np.sin(4*p),.015,.06)*g
def lobby(L,start=0):
    """bank lobby music: a small organ playing a polite cha-cha"""
    B=60/116; o=np.zeros((int(L*SR)+3*SR,2)); CH=[(48,(64,67,71)),(45,(60,64,67)),(50,(65,69,72)),(43,(59,65,69))]; ME=[(0,79),(1,76),(1.5,79),(2.5,84),(4,83),(5,79),(5.5,76),(6.5,72),(8,77),(9,81),(9.5,84),(10.5,81),(12,79),(13,77),(13.5,74),(14.5,71)]
    def ad(a,t,g,p=0.):
        i=int(t*SR)
        if i<int(L*SR): o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    for b in range(int(L/(4*B))+1):
        r,c=CH[(b+start)%4]; t0=b*4*B
        for q,m in((0,r-12),(1.5,r-5),(2,r-12),(3,r-5)): ad(org(m,.32),t0+q*B,.22)
        for q in(1,1.5,3): [ad(org(m,.14),t0+q*B,.055,.25) for m in c]
        for q in range(8): ad(fade(filt(rng.normal(size=int(.05*SR)),5000,11000),.006,.03),t0+q*B/2,.05,-.35)
        for q,m in ME:
            if int(q//4)==(b+start)%4: ad(org(m,.42),t0+(q%4)*B,.09,-.15)
    return o[:int(L*SR)]
def lay(x,a,g,i=.01,o=.05): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
def tiny(x): return np.stack([filt(x[:,k],280,3300) for k in(0,1)],1)

def lay(x,a,g,i=.02,o=.08): x=x.copy()*g; m,k=int(o*SR),int(i*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:k]*=np.linspace(0,1,k)[:,None]; j=int(a*SR); x=x[:N-j]; mu[j:j+len(x)]+=x
LB=tiny(lobby(70.)); lp=[0.]
def bank(a,b,g=.62):         # the organ carries on from where it was
    i=int(lp[0]*SR); n=int((b-a)*SR); lay(LB[i:i+n],a,g); lp[0]=(lp[0]+b-a)%55
def wool(t0,L,notes,g=.10): pad(t0,L,notes,g)
court(T('S01',.75),5.1,.62); stab(T('S02',0),g=.24); pad(T('S02',.3),5.4,(38,50,53),.09)
[put(mu,pz(m),T('S03',.08)+.09*i,.18) for i,m in enumerate((62,65,69))]; sneak(T('S03',2.75),3.0,.55)
stab(T('S06',.0),g=.26); court(T('S06',.6),5.6,.34,.44,False,8); stab(T('S07',.30),(37,49,55,58,64,67),.30,.4); [put(mu,bsn(m,.3),T('S08',1.0)+.2*i,.18) for i,m in enumerate((50,49,48))]; sneak(T('S09',.4),2.4,.5)
bank(T('S10',0),E('S18')-0.0,.62)
stab(T('S19',.05),g=.28); court(T('S19',.55),3.6,.34,.42,False); sneak(T('S20',.2),E('S21')-T('S20',.2),.55); pad(T('S24',.2),2.5,(45,52,57,60),.08)
bank(T('S27',0),E('S32')); [put(mu,strs(m,2.2),T('S32',.1),.05) for m in(50,56,59)]
stab(T('S33',.05),(38,50,57,62,65),.22); pad(T('S33',.3),1.7,(38,50,53),.10); stab(T('S33',2.05),(37,49,55,58,64),.34,.6)
# the back seat's testimony: the most sincere music in the film
def solemn(t,L,g=1.):
    B=.95
    for b in range(int(L/(2*B))+1):
        if b*2*B<L-.1: pad(t+b*2*B,min(2*B+.15,L-b*2*B),((50,57,62,65),(46,53,58,65),(53,57,60,65),(48,55,60,64))[b%4],.10*g)
    play(strs,t,L,B,[(0,77,1.5),(1.5,76,.5),(2,74,1.5),(3.5,72,.5),(4,72,1),(5,69,1),(6,67,1.5),(7.5,69,.5),(8,74,2),(10,70,1),(11,74,1),(12,72,2),(14,69,2)],.24*g,.15)
solemn(T('S34',.3),E('S39')-T('S34',.3)-.05,1.)
bank(T('S40',0),T('S44',.72)); put(mu,bsn(38,.9),T('S44',.95),.26); sneak(T('S45',.3),E('S47')-T('S45',.3),.75)
bank(T('S48',0),T('S49',.45)); put(mu,bsn(37,.9),T('S49',.75),.28); [put(mu,pz(43+(i%2)*3,.3),T('S50',.1)+.22*i,.17) for i in range(8)]; sneak(T('S50',2.0),2.4,.7)
bank(T('S51',0),T('S51',2.6)); [put(mu,strs(m,3.0),T('S52',.0),.10) for m in(43,50,55,59)]; [put(mu,timp(38,.4),T('S52',.6)+.16*i,.08+.018*i) for i in range(13)]
stab(T('S52',2.78),(38,50,57,62,66,69,74),.36,.4); court(T('S53',.38),E('S54')-T('S53',.38)-.05,1.0,.21,True)
pad(T('S55',.2),2.9,(45,52,57,60),.09); stab(T('S55',4.45),(38,50,57,62,66,69,74),.26,.8); [put(mu,timp(38,.5),T('S56',.9)+.18*i,.05+.02*i) for i in range(0)]; court(T('S56',2.75),E('S57')-T('S56',2.75)-1.2,.62,.30,True)
bank(T('S58',0),E('S63'),.55); 
[put(mu,strs(m,3.1),T('S64',.1),.11) for m in(48,55,60,64,67)]; [put(mu,harp(m,1.4),T('S64',1.3)+.07*i,.18) for i,m in enumerate((60,64,67,72,76,79))]
[put(mu,strs(m,2.5),T('S65',.3),.12) for m in(41,47,53,56)]; [put(mu,timp(33,.5),T('S66',.1)+.33*i,.20+.02*i) for i in range(10)]
bank(T('S69',.0),E('S71')-.9,.34); 
stab(T('S71',2.55),(43,50,55,59,62,67),.0); pad(T('S72',.2),4.9,(38,45,50),.05); [put(mu,harp(m,1.4),T('S72',5.75)+.05*i,.16) for i,m in enumerate((50,57,62,66))]
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
