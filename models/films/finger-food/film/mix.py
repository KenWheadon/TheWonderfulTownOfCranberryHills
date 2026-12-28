"""mix.py OUT.wav : FINGER FOOD soundtrack. Voices and recorded effects; the noir jazz quartet (bass, brushes, vibes, muted horn) is played here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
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
GAIN=dict(v1=1.05,v7=1.1,h8=.85,h12=1.15,h13=1.15,h6=1.1,h9=1.1); PAN={k:.12 for k in('h1','h3','h5','h9')}
for s in SHOTS:
    for n,t in s.get('vo',[]):
        v=load('vo/'+n); v=v/abs(v).max()*.8; v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17
        if n in('h12','h13'): v=filt(v,120,1900)*1.25+.16*v          # from inside the spaghetti
        if n=='h8': v=filt(v,180,6000)
        put(vo,fade(v,.005,.05),T(s['id'],t),GAIN.get(n,1.),PAN.get(n,0))
def noise(d,lo,hi): return filt(rng.normal(size=int(d*SR)),lo,hi)
def blip(f,d=.05): t=np.arange(int(d*SR))/SR; return fade(np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t),.002,.02)
def chomp(t,g=1.,pan=0.,r=1.):
    i=int(rng.integers(5)); a,d=((.78,.34),(5.74,.22),(6.02,.16),(6.30,.14),(6.72,.50))[i]; cut('rip',a,d,t-.03,1.0*g,pan,r); cut('crunch',1.34,.36,t,.34*g,pan,.8*r); n=int(.09*SR); x=np.arange(n)/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(260*np.exp(-x*40)+70)/SR)*np.exp(-x*36),.001,.02),t,.50*g,pan)
def munch(t,d,g=.22,pan=0.):
    n=int(d/.405*2)
    for i in range(n): cut('crunch',(1.36,1.50,4.20,2.66)[i%4],.10,t+i*.2026,g*rng.uniform(.7,1.1),pan,rng.uniform(.62,.78),.05)

E=lambda s:START[s]+next(x['s'] for x in SHOTS if x['id']==s); SET={s['id']:s['set'] for s in SHOTS}
def step(t,g=.2,pan=0.,r=1.): cut('thud',.18,.2,t,g,pan,r*1.5)
def click(t,g=.35,pan=0.): put(fx,fade(noise(.02,1800,9000)*np.exp(-np.arange(int(.02*SR))/SR*260),.0005,.004),t,g*.22,pan); put(fx,blip(1900,.03)*.3,t+.012,g*.5,pan)
def cock(t,g=.5,pan=0.): click(t,g,pan); click(t+.09,g*1.2,pan)
def bang(s,t,pan=0.,hs=.34,land=.62,small=False):
    """the shot, then what was shot turning to pasta"""
    a=T(s,t); cut('revolver',0,2.2,a-.0,1.5,pan,1.,1.2); x=np.arange(int(.35*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(110*np.exp(-x*9)+38)/SR)*np.exp(-x*9),.001,.1),a,.9,pan)
    q=-pan or .15; cut('spag',.18,.26,a+.06,.45,q,1.15); cut('spag',.68,.36,a+hs,.6,q); cut('spag',1.58,1.15,a+hs+(.08 if small else .22),.9 if not small else .65,q,1.25 if small else .95,.3)
    [cut('flop',1.76,.3,a+hs+land*(.7 if small else 1)+.09*i,(.35,.28,.25,.2,.18)[i]*(.7 if small else 1),q,1.3+.12*i) for i in range(3 if small else 5)]
# ---- places
nt=sfx('night'); nt=np.concatenate([nt[int(.5*SR):int(29*SR)]]*5)[:N]; bd=sfx('birds'); bd=np.concatenate([bd]*4)[:N]; rm=sfx('room'); rm=np.concatenate([rm[:int(20*SR)]]*8)[:N]
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)
    if s['set']=='street': put(fx,fade(nt[i:j],.01,.01),i/SR,.10)
    if s['set']=='past': put(fx,fade(bd[i-int(START['S22']*SR):j-int(START['S22']*SR)],.01,.01),i/SR,.20)
    if s['set']=='concert': put(fx,fade(rm[i:j],.01,.01),i/SR,.07)
def wet(t,g=.5,pan=0.,r=1.,k=0): a,d=((.18,.26),(.68,.36),(1.58,.5))[k%3]; cut('spag',a,d,t,g*1.7,pan,r)
def flop_(t,g=.4,pan=0.,r=1.): cut('flop',1.76,.36,t,g*1.5,pan,r)
def slurp(t,d,g=.8,pan=0.,r=1.): cut('slurp',.35,d*r,t,g,pan,r,.15)
[step(T('S01',.1+.62*i),.13+.022*i,.35-.05*i,.9) for i in range(9)]
wet(T('S03',.42),.25,0,1.4); cut('gulp',.0,.5,T('S03',.62),.25)
[flop_(T('S04',q),.22,.2,1.5) for q in(.35,.62,2.95)]
wet(T('S05',.2),.25,-.1,1.2,1); u=T('S05',.75); flop_(u,.25,.1,1.6); cut('thud',.18,.2,u+.40,.45,.1,1.7); [cut('thud',.18,.15,u+.40+q,.45*g,.15+.1*k,2.) for k,(q,g) in enumerate(((.37,.5),(.74,.28),(1.05,.15)))]
cut('rustle',.7,.35,T('S07',.05),.3); cock(T('S07',.42),.6)
cut('rustle',.6,.5,T('S08',.12),.35); [flop_(T('S08',.55+.13*i),.6-.08*i,(-.3,.3)[i%2],1.+.1*i) for i in range(5)]; wet(T('S08',.62),.5,0,.9,1); cut('cricket',1.0,.5,T('S08',1.2),.3,.3)
cut('rustle',.6,.4,T('S10',.05),.35); [wet(T('S10',.15+.45*i),.16,(-.3,.3)[i%2],1.4,i) for i in range(5)]
wet(T('S12',.47),.7,.1,1.3); bang('S12',.45,-.2)
slurp(T('S13',.35),1.25,.95,.25,.85); slurp(T('S13',1.0),.6,.6,.1,1.2); flop_(T('S13',1.62),.55,.1,.8); wet(T('S13',1.66),.5,.1,.8,1)
def snap(s,t,pan): cut('revolver',0,1.1,T(s,t),1.35,-pan,1.04,.5); wet(T(s,t+.08),.6,pan,1.1,1); wet(T(s,t+.22),.6,pan,1.2,2)
snap('S14',.15,.1); cut('clang',.0,.6,T('S14',.16),.4,.1); slurp(T('S14',.42),.62,.8,-.1,1.5)
snap('S15',.12,.1); slurp(T('S15',.40),.55,.8,-.1,1.7)
bang('S16',.40,-.35); cut('crash',0,.9,T('S16',.46),.55,.35,.9); wet(T('S16',.9),1.,.35,.6,2); slurp(T('S16',.98),2.0,1.2,.1,.62); slurp(T('S16',1.05),1.6,.6,.3,.9)
cut('rise',.3,6.2,T('S17',.0),1.35,.1,1.,.3); cut('boom',0,1.6,T('S17',1.75),.35,.1,.8)
cut('whoosh',.72,.5,T('S18',.1),.6,.1,.8); wet(T('S18',.60),1.1,-.1,.65,1); flop_(T('S18',.62),1.,-.1,.6); wet(T('S18',.85),.8,-.1,.7,2); cut('thud',.18,.25,T('S18',.62),.6,-.1,.8)
for s,a,b in(('S19',.3,4.8),('S20',.2,1.6),('S21',.2,2.),('S25',.2,1.8),('S26',.2,3.5),('S28',.1,2.6),('S29',.2,1.6),('S30',.2,2.5)):   # he creaks like a wet rope
    for k,q in enumerate(np.arange(a,b,.62)): wet(T(s,q),.09,.2*(-1)**k,.7,k)
cut('cricket',1.0,.5,T('S21',.12),.35,.3)
cut('revolver',0,2.0,T('S23',.55),1.5,-.25,1.,.6); wet(T('S23',.62),.8,.25,1.1,1); [flop_(T('S23',.95+.12*i),.5-.07*i,.25,1.1+.1*i) for i in range(4)]
BE=[.35,.95,1.45,1.95,2.25,2.55,2.85]
for k,q in enumerate(BE): cut('noodlepiano',(.36,1.76,2.76)[k%3],(.9,.8,1.2)[k%3] if q<2 else .5,T('S24',q-.03),1.4,(-.2,.2)[k%2],(1.,1.08,.94,1.15)[k%4],.12)
cut('thud',.18,.2,T('S24',4.92),.35,.2,1.6); 
cut('whoosh',.72,.35,T('S26',.12),.35,0,1.2); wet(T('S26',.55),.4,0,1.2,1); cock(T('S26',.95),.5)
FL=[.35,.95,1.5,1.95]
for s,g in(('S27',1.),('S28',.45)):
    for k,q in enumerate(FL): put(fx,fade(sfx('squeal')[int(.3*SR):int(.42*SR)],.01,.04),T(s,q-.02),.05*g); wet(T(s,q),.55*g,0,1.5,k); flop_(T(s,q+.10),.9*g,0,1.25+.08*k)
wet(T('S30',1.1),.45,-.1,1.,1); wet(T('S30',1.5),.35,-.1,1.2,0); cut('sigh',.05,.7,T('S30',.12),.5,.1); click(T('S30',1.62),.3)
cut('rustle',.7,.3,T('S31',.1),.35,-.3); wet(T('S31',.3),.35,-.2,1.1,1); cock(T('S31',.75),.45,-.3); bang('S31',1.15,-.25); wet(T('S31',1.4),1.,0,.6,2); wet(T('S31',2.05),.9,-.1,.7,1); step(T('S31',1.90),.55,-.3,.8); step(T('S31',1.98),.35,-.3,1.)
[wet(T('S32',.4+.21*i),.22+.05*i,(-.2,.2)[i%2],1.2,i) for i in range(4)]; cut('pop',0,.4,T('S32',1.0),.5,-.15); cut('pop',0,.4,T('S32',1.16),.5,.15,1.15)
cut('cricket',1.0,.5,T('S34',.15),.25,.3); cut('rustle',.7,.35,T('S34',1.62),.3); cock(T('S34',2.02),.7); cut('revolver',0,2.6,T('S34',2.75),1.9,0,.94,1.4); wet(E('S34')+.10,.9,0,1.,2)
# ---- the quartet, C minor, 88 to the minute with a lazy swing
hz=lambda m:440*2**((m-69)/12); BT=60/88
def bass(m,d=.62):
    x=np.arange(int(d*SR))/SR; f=hz(m)*(1+.012*np.exp(-x*22)); p=2*np.pi*np.cumsum(f)/SR; return fade((np.sin(p)+.55*np.sin(2*p)*np.exp(-x*4)+.25*np.sin(3*p)*np.exp(-x*8))*np.exp(-x*3.2)+.10*filt(rng.normal(size=len(x)),300,2500)*np.exp(-x*70),.003,.06)
def vibe(m,d=1.8): x=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*x)+.22*np.sin(8*np.pi*f*x)*np.exp(-x*7))*np.exp(-x*2.0)*(1+.25*np.sin(2*np.pi*5.2*x)),.002,.1)
def horn(m,d,m0=None):
    """a muted trumpet that has had a long night"""
    x=np.arange(int(d*SR))/SR; b=(m0 if m0 else m-.7)+(m-(m0 if m0 else m-.7))*np.clip(x/.09,0,1); vb=.22*np.clip((x-.22)/.3,0,1)*np.sin(2*np.pi*5.1*x); f=440*2**((b+vb-69)/12); p=2*np.pi*np.cumsum(f)/SR; a=sum(np.sin(p*k)*w for k,w in((1,.55),(2,.8),(3,1.),(4,.8),(5,.55),(6,.3),(7,.18),(8,.1))); a=filt(a+.05*rng.normal(size=len(x)),240,3400); return fade(a*(.75+.25*np.clip(x/.2,0,1)),.035,.10)*.16
def brush(d=.30,lo=2500,hi=9500): x=np.arange(int(d*SR))/SR; return fade(filt(rng.normal(size=len(x)),lo,hi)*np.sin(np.pi*x/d)**1.3,.01,.05)
def ride(): x=np.arange(int(.5*SR))/SR; return fade((sum(np.sin(2*np.pi*f*x) for f in(3140,4270,5390,6830,8120))*.14+filt(rng.normal(size=len(x)),5000,12000)*.5)*np.exp(-x*9),.001,.05)
def strs(m,d,trem=0):
    x=np.arange(int(d*SR))/SR; o=0
    for c in(-.05,.0,.06): p=2*np.pi*hz(m+c)*x; o=o+sum(np.sin(p*k)/k**1.2 for k in range(1,8))
    return fade(o*(1 if not trem else .55+.45*np.sin(2*np.pi*trem*x)),.12,.12)*.12
CH=[(36,(63,67,70,74)),(41,(63,68,72,75)),(38,(60,65,68,72)),(43,(59,65,68,75))]           # Cm9 Fm7 Dm7b5 G7b13
WALK=[(36,39,43,42),(41,44,48,47),(38,41,44,42),(43,41,38,37)]
ME=[(0,67,1.,None),(1.62,70,.38,67),(2,72,.62,None),(2.62,74,.38,None),(3,75,1.6,74),(5,74,.62,None),(5.62,72,.38,None),(6,68,1.7,None),(8,65,.62,None),(8.62,68,.38,None),(9,72,1.,None),(10.62,71,.38,None),(11,72,.62,None),(12,71,1.62,72),(13.62,68,.38,None),(14,67,1.8,65)]
def noir(t,L,g=1.,start=0,mel=1.,parts='bvdh',b0=BT):
    """plays from beat `start` of the tune for L seconds and stops dead"""
    m0=mu.copy(); mu[:]=0; B=b0; n=int(L/B)+1; sw=.64
    for i in range(n):
        q=i+start; bar=(q//4)%4; t0=t+i*B
        if i*B>=L: break
        if 'b' in parts: put(mu,bass(WALK[bar][q%4],min(.75,B*1.1)),t0,.36*g,-.1); q%4==3 and put(mu,bass(WALK[bar][3]+(-1 if bar!=1 else 1),.25),t0+sw*B,.18*g,-.1)
        if 'd' in parts:
            put(mu,brush(.34 if q%2==0 else .2),t0-.03,.11*g,.3); put(mu,ride(),t0,.075*g,.35); q%2 and put(mu,ride(),t0+sw*B,.05*g,.35); q%2 and put(mu,brush(.10,1500,8000),t0-.02,.18*g,.25)
        if 'v' in parts and q%4 in(0,): [put(mu,vibe(m),t0+sw*B*(q%8==4)+.012*k,.055*g,-.35) for k,m in enumerate(CH[bar][1])]
        if 'v' in parts and q%4==2: [put(mu,vibe(m,1.),t0+sw*B,.032*g,-.35) for m in CH[bar][1][1:]]
        if 'h' in parts and mel:
            for a,m,d,s0 in ME:
                r=a-(q%16)
                if 0<=r<1: put(mu,horn(m,d*B*.97,s0),t0+r*B,.30*g*mel,.12)
    i,j=int(t*SR),int((t+L)*SR); k=int(.03*SR); mu[j:]=0; j=min(j,N); mu[j-k:j]*=np.linspace(1,0,k)[:,None]; mu[:]+=m0
def sting(t,g=1.,ns=(36,48,51,55,58,62),d=1.6): [put(mu,vibe(m,d+.4),t+.012*i,g*.10,-.2+.08*i) for i,m in enumerate(ns)]; put(mu,bass(ns[0],1.2),t,g*.45); put(mu,ride(),t,g*.12,.3)
def trem(t,d,ns,g=.10): [put(mu,strs(m,d,9.5),t,g,.15) for m in ns]
if os.environ.get('THEME'):          # the tune by itself, 44 seconds
    mu[:]=0; noir(0,43.6,1.1); sting(43.65,1.4,(36,43,51,55,58,62,65),1.6); o=np.tanh(mu[:int(46.5*SR)]*1.1); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','192k',sys.argv[1]],input=o.astype(np.float32).tobytes(),check=True); sys.exit()
def piano(m,d=1.2,v=1.):
    x=np.arange(int(d*SR))/SR; f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*x)*w*np.exp(-x*(1.8+.9*k)*(f/260)**.4) for k,w in((1,1.),(2,.55),(3,.32),(4,.2),(5,.12),(6,.07)))+.05*filt(rng.normal(size=len(x)),200,3000)*np.exp(-x*90),.002,.12)*v
noir(T('S01',0),E('S03')-T('S01',0)-.15,1.0); sting(T('S04',.12),.9,(36,48,51,54,58,61),2.4)
[put(mu,strs(m,2.2),T('S06',.0),.08) for m in(36,51,54,60)]; put(mu,horn(66,1.,68),T('S06',1.35),.2,.1)
noir(T('S08',1.7),T('S12',.40)-T('S08',1.7),.6,4,0,'bd'); trem(T('S13',.35),1.35,(60,63,66),.08); sting(T('S13',2.75),.6,(36,48,52,55,59,62))
[put(mu,ride(),T('S14',q),.08,.3) for q in np.arange(0,2.4,.17)]; [put(mu,brush(.12,1500,8000),T('S14',q),.16,.2) for q in np.arange(.17,2.4,.34)]; put(mu,bass(31,.6),T('S14',.15),.45); put(mu,bass(32,.6),T('S15',.12),.45); put(mu,bass(33,.9),T('S16',.40),.5)
trem(T('S16',1.3),1.7,(57,60,63,66),.09); [put(mu,strs(m,4.6+.6),T('S17',.0),.16) for m in(24,36,43,51,54)]; [put(mu,horn(m,2.2,m-5),T('S17',1.5),.22,p) for m,p in((60,-.3),(63,.2),(66,.3))]; trem(T('S18',.0),.62,(63,66,69,72),.12); sting(T('S18',.62),1.1,(24,36,48,51,54,57,60))
[put(mu,strs(m,d),T('S19',a),.12) for a,d,ch in((0,1.7,(36,55,60,63)),(1.5,1.7,(41,56,60,65)),(3.0,1.9,(43,59,62,67))) for m in ch]; [put(mu,horn(m,d,s0),T('S19',q),.13,.15) for q,m,d,s0 in((0.,75,1.3,72),(1.5,77,1.3,75),(3.,74,1.5,75))]
# ten years ago: a sunny rag, until it isn't
rb=.19; RL=[(43,),(55,59,62),(38,),(55,59,62)]*4; RM=[79,83,86,83,None,81,79,76,74,79,None,83,86]
for k in range(int((START['S23']+.53-T('S22',0))/rb)):
    t0=T('S22',k*rb)
    if k%2==0: [put(mu,piano(m,.35),t0,.15 if len(RL[(k//2)%16])>1 else .30,-.15) for m in RL[(k//2)%16]]
    if RM[k%13]: put(mu,piano(RM[k%13],.4),t0,.26,.15)
c=int(T('S23',.55)*SR); q=int(.02*SR); mu[c-q:c]*=np.linspace(1,0,q)[:,None]; mu[c:c+int(1.*SR)]=0
[put(mu,piano(m,1.),T('S23',1.45+.30*k),.22) for k,m in enumerate((67,66,65,64))]
PENT=[60,62,64,67,69,72,74,76,79,81,84,88]
[put(mu,piano(m,1.1),T("S24",3.25+1.5*np.pi*k/40),.27,-.3+.05*k) for k,m in enumerate(PENT)]
trem(T('S26',0),3.45,(60,63,66,69),.10); put(mu,strs(36,3.5),T('S26',0),.12)
[put(mu,horn(m,d,s0),T('S30',q),.17,.1) for q,m,d,s0 in((.1,67,.55,69),(1.75,63,.7,65))]
sting(T('S31',2.35),.9)
[put(mu,strs(m,4.9+(.0 if m<60 else -.2)),T('S32',1.3),.085) for m in(48,55,64,67)]; [put(mu,vibe(m,2.),T('S32',1.0+.11*k),.07,-.3+.06*k) for k,m in enumerate((60,64,67,72,76,79,84))]; [put(mu,vibe(m,1.6),T('S32',2.9+.10*k),.05,.3-.06*k) for k,m in enumerate((65,69,72,77,81))]; [put(mu,vibe(m,1.4),T('S33',.25+.10*k),.07,-.2+.06*k) for k,m in enumerate((60,64,67,72,76))]
c=int(START['S34']*SR); mu[c-q:c]*=np.linspace(1,0,q)[:,None]; mu[c:]=0
trem(T('S34',1.35),1.38,(48,60,63,66,71),.12)
noir(T('S35',.55),3.41,1.25,0,1.2); sting(T('S35',3.98),1.5,(36,43,51,55,58,62,65),1.3); put(mu,horn(74,1.1,72),T('S35',3.98),.30,.1)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.52*(1-.40*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.52))))
