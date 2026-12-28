"""mix.py OUT.wav : SECOND OPINION soundtrack. Voices and recorded effects; the noir jazz quartet (bass, brushes, vibes, muted horn) is played here."""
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
GAIN=dict(b1=1.05,b2=1.05,b3=1.05,s11=1.1,h1=1.12); PAN=dict()
for s in SHOTS:
    for n,t in s.get('vo',[]): v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17; put(vo,fade(v,.005,.05),T(s['id'],t),GAIN.get(n,1.),PAN.get(n,0))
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
nt=sfx('night'); nt=np.concatenate([nt[int(.5*SR):int(29*SR)]]*8)[:N]; rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*20)[:N]
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)
    if s['set']=='street': put(fx,fade(nt[i:j],.01,.01),i/SR,.10)
    elif s['set'] in('clinic','theatre','hall','ward','couch','lab'): put(fx,fade(rm[i:j],.01,.01),i/SR,.05)
    elif s['set']=='pad': put(fx,fade(np.resize(sfx('wind')[int(2.2*SR):int(9*SR)],j-i),.02,.02),i/SR,.10 if s.get('day') else .06)
def ray(t,d,g=.3,pan=0.,f=92.,wet=True):
    """eye beam made of pasta: a hot hum with something wet running through it"""
    n=int(d*SR); x=np.arange(n)/SR; w=f*(1+.02*np.sin(2*np.pi*6.3*x)+.35*np.exp(-x*14)); p=2*np.pi*np.cumsum(w)/SR; a=filt(sum(np.sin(p*k)/k**.7 for k in range(1,14))*(.8+.2*np.sin(2*np.pi*23*x)),70,3200); a=a/abs(a).max()+.35*filt(rng.normal(size=n),900,4200)*(.6+.4*np.sin(2*np.pi*11*x)); put(fx,fade(a,.015,.08),t,g*.55,pan)
    if wet:
        for i in range(max(1,int(d/.55))): cut('spag',1.58+.1*(i%4),.6,t+.1+.55*i,g*1.1,pan,1.3+.1*(i%3),.2)
def charge(t,d,g=.3): n=int(d*SR); x=np.arange(n)/SR; p=2*np.pi*np.cumsum(70*2**(2.3*(x/d)**1.5))/SR; put(fx,fade(filt(sum(np.sin(p*k)/k for k in range(1,9)),60,3000)*(x/d)**1.4,.05,.05),t,g)
def shot(t,g=1.1,pan=.2): cut('revolver',0,1.0,t,g,pan,1.,.6); cut('spag',.68,.36,t+.10,.6,-.05)
def pile(t,g=1.): cut('spag',.68,.36,t,.7*g); cut('spag',1.58,1.15,t+.12,.9*g,0,.9,.3); [cut('flop',1.76,.3,t+.35+.09*i,(.4,.33,.28,.2,.16)[i]*g,.1,1.2+.12*i) for i in range(5)]
def beep(t,g=.10,pan=-.3,f=1180): put(fx,blip(f,.09),t,g,pan)
def rumble(t,d,g=.6,up=.1,dn=.4): n=int(d*SR); x=np.arange(n)/SR; a=filt(rng.normal(size=n),24,260)+.35*filt(rng.normal(size=n),500,2600)*(.6+.4*np.sin(2*np.pi*13*x)); a/=abs(a).max(); put(fx,fade(a,up,dn),t,g)
def slidew(t,d,f0,f1,g=.1): n=int(d*SR); x=np.linspace(0,1,n); p=2*np.pi*np.cumsum(f0*(f1/f0)**x)/SR; put(fx,fade(np.sin(p+.5*np.sin(2*np.pi*5.5*x*d)),.05,.08),t,g)
# ---- the street
for i in range(7): step(T('S01',.1+.60*i),.13+.012*i,-.2+.05*i,.9)
cut('rustle',.6,.6,T('S02',1.2),.18); cut('rustle',.7,.5,T('S03',.2),.2)
# ---- the doctor
cut('spag',.2,.16,T('S04',1.1),.12); cut('rustle',.6,.5,T('S05',.1),.14); [put(fx,filt(blip(62,.16),30,400),T('S05',1.45+.55*k+w),.5 if w==0 else .35) for k in range(2) for w in(0,.17)]
cut('cricket',1.0,.5,T('S05',2.1),.22,.3); cut('rustle',.7,.5,T('S07',.05),.22); cut('cricket',1.0,.5,T('S09',.98),.0,.3)
# ---- the surgeons
for k in np.arange(0,E('S13')-T('S10',0),.86): beep(T('S10',.2)+k,.07)
[cut('spag',.2+.1*(k%2),.16,T('S10',.5+.7*k),.15,0,1.2) for k in range(4)]
for s in('S11','S12','S13'): cut('thud',.18,.16,T(s,.88),.30,0,1.7); cut('shing',0,.4,T(s,.90),.16 if s!='S13' else .06,0,1.4)
cut('clang',.38,.3,T('S13',.90),.10,0,1.9); cut('door',.0,.7,T('S14',.0),.16,.2); cut('rustle',.7,.35,T('S14',.55),.25,.15)
[beep(T('S17',.25+.72*k),.16,.0) for k in range(3)]
# ---- the psychiatrist
for q in np.arange(0,E('S24')-T('S18',0),.5): put(fx,blip(2400 if int(q*2)%2 else 1900,.02),T('S18',0)+q,.035,.2)
[cut('scrape',.75,.18,T('S18',.6+.55*k),.05,.3,2.2) for k in range(4)]; [cut('scrape',.75,.18,T('S21',1.4+.4*k),.06,.2,2.2) for k in range(3)]
cut('spag',.2,.2,T('S20',.98),.30); cut('thud',.18,.2,T('S20',1.35),.18,0,1.6); [cut('thud',.18,.14,T('S20',1.75+.16*k),.16*.7**k,.05,1.9) for k in range(3)]
# ---- the rocket scientist
[cut('tap',.25+.31*k,.12,T('S25',.2+.33*k),.10,.15,1.5) for k in range(9)]; cut('thud',.18,.2,T('S26',2.2),.35,.2,1.3); cut('whoosh',.72,.3,T('S26',2.0),.14,.2,1.4); cut('whoosh',.72,.3,T('S28',1.2),.12,-.1,1.5)
[put(fx,blip(880,.12),T('S29',.35+.66*k),.10) for k in range(3)]; rumble(T('S29',2.35),.65,.35,.3,.02); rumble(T('S30',0),1.9,.42,.02,.02); [cut('rattle',.4,.5,T('S30',.05+.45*k),.16) for k in range(4)]
cut('kaboom',0,3.,T('S31',.05),.9); rumble(T('S31',0),3.2,.75,.02,.02)
cut('wind',5.,2.2,T('S33',0),.14); slidew(T('S33',.05),1.95,1250,420,.05); cut('flop',1.76,.4,T('S33',2.05),.6); cut('spag',.68,.36,T('S33',2.07),.6); cut('fryer',8.,1.5,T('S33',2.2),.10); cut('rustle',.6,.6,T('S33',2.25),.25,.1)
cut('slurp',.4,.80,T('S34',.55),.7,0,1.1); [cut('chew',.3+.3*k,.2,T('S34',1.50+.30*k),.22) for k in range(3)]; cut('cricket',1.0,.4,T('S34',2.10),.12,.3)
# ---- the hot dog cart
for s in('S35','S36','S37','S38','S39','S40','S41','S42'): sl=next(x['s'] for x in SHOTS if x['id']==s); cut('fryer',3.+START[s]%8,sl,T(s,0),.07,.25,1.,.02)
for i in range(9): step(T('S35',.1+.6*i),.12,-.4+.09*i,.9)
cut('thud',.18,.2,T('S36',.02),.2,-.1,1.3); cut('rustle',.7,.35,T('S36',1.75),.25,.1); cut('rustle',.6,.3,T('S38',1.5),.14); [cut('shing',0,.25,T('S38',q),.08,-.1,1.8) for q in(1.72,1.88)]
[cut('spag',(.2,.68,1.6)[k%3],.28,T('S39',.3+.68*k),.26,-.2,1.1) for k in range(6)]
cut('splurt',1.9,.5,T('S40',.35),.5,0,1.2); cut('splurt',.75,.5,T('S40',.95),.3,0,1.); cut('splurt',2.8,.4,T('S40',1.45),.25,0,1.2)
chomp(T('S41',2.28),.5,.1); cut('poof',0,.9,T('S41',2.0),.55,-.3); cut('chew',.3,.25,T('S41',2.55),.2,.1); cut('chew',.3,.5,T('S42',.0),.12,.1)
cut('rustle',.6,.5,T('S42',1.0),.14,-.4); cut('rustle',.6,.4,T('S43',.0),.2); cut('rustle',.6,.5,T('S43',3.0),.15)
cut('rustle',.7,.2,T('S44',.70),.2); cut('flop',1.76,.4,T('S44',1.16),.75,-.05); cut('spag',.68,.2,T('S44',1.17),.2)
cut('rustle',.6,.5,T('S45',1.05),.22); [cut('rustle',.7,.25,T('S46',.02+.52*k),.12) for k in range(6)]; cut('cricket',1.,.45,T('S46',1.72),.10,.3)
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
    o=o*2.2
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
def hush(t): i=int(t*SR); k=int(.02*SR); mu[i-k:i]*=np.linspace(1,0,k)[:,None]; mu[i:]=0        # everything played so far stops dead
def pad(t,d,ns,g=.07): [put(mu,strs(m,d),t,g) for m in ns]
noir(T('S01',0),E('S03')-T('S01',0),1.0); hush(T('S04',0))
noir(T('S04',0),T('S07',2.85)-T('S04',0),.55,0,0,'bdv'); hush(T('S07',2.85)); sting(T('S07',4.86),1.1,(36,43,48,51,54,60),1.4); trem(T('S08',.1),2.2,(48,54,60,63),.06); hush(T('S09',0)); sting(T('S09',3.02),.8,(36,48,51,55,58,62),1.)
hush(T('S10',0)); noir(T('S10',0),E('S13')-T('S10',0)-.1,.6,4,.8,'bdvh'); hush(T('S14',0))
pad(T('S14',.1),2.8,(36,51,55,60),.07); trem(T('S15',0),1.7,(48,54,60,63),.08); trem(T('S16',0),1.55,(50,56,62,65),.08); pad(T('S16',1.6),1.5,(48,55,64,67,72),.09); hush(T('S17',.0)); pad(T('S17',0),2.3,(48,55,60,64,71),.05); hush(T('S18',0))
noir(T('S18',0),3.6,.7,8,.9); hush(T('S19',.0)); pad(T('S19',0),3.6,(36,51,55,62),.045); pad(T('S21',0),3.1,(41,56,60,63,67),.06); hush(T('S22',0)); sting(T('S23',1.75),.8,(36,48,51,54,58),1.); hush(T('S24',.0))
noir(T('S25',0),3.6,.8,0,1.); hush(T('S26',0)); trem(T('S26',.1),2.4,(48,55,60,63),.06); trem(T('S26',2.4),2.7,(50,57,62,65,69),.08); pad(T('S27',.2),1.8,(48,55,60,64),.07); hush(T('S28',0)); trem(T('S28',.8),2.6,(48,54,60,66),.07)
trem(T('S29',0),3.0,(43,50,55,59),.08); trem(T('S30',0),1.9,(43,51,56,60,63),.09); trem(T('S31',0),3.2,(48,55,60,64,67,72),.10); hush(T('S32',0))
[put(mu,vibe(m,2.4),T('S32',.25+.46*k),.10,-.3+.09*k) for k,m in enumerate((84,79,76,83,88,79,91))]; pad(T('S32',0),3.6,(60,67,74),.03); hush(T('S33',0))
[put(mu,vibe(m,.8),T('S33',.15+.21*k),.08,.3-.06*k) for k,m in enumerate((91,88,86,83,79,76,74,71,67))]; hush(T('S33',2.05)); sting(T('S34',3.62),.9,(36,43,51,55,58,62),.9); hush(T('S35',0))
noir(T('S35',0),5.4,.95,0,1.1); noir(T('S36',0)+0,E('S41')-T('S36',0)-.9,.42,0,0,'bdv',BT*1.12); hush(T('S41',2.0)); [put(mu,vibe(m,1.6),T('S41',2.0+.06*k),.07,-.4+.05*k) for k,m in enumerate((72,76,79,83,84,88,91))]
pad(T('S42',.0),5.5,(48,55,60,64,71),.045); hush(T('S42',5.45))
[pad(t,d,ns,.085) for t,d,ns in((T('S43',.15),2.7,(41,57,60,64,69)),(T('S43',2.8),2.7,(43,59,62,65,71)),(T('S44',1.3),2.4,(41,56,60,63,68)),(T('S44',3.5),2.2,(43,59,62,65,69)),(T('S45',.0),1.1,(36,55,60,64,67,72)))]
[put(mu,horn(m,d,s0),t,.22,.1) for t,m,d,s0 in((T('S43',3.3),76,.9,74),(T('S43',4.2),74,1.1,None),(T('S44',3.7),72,.9,None),(T('S44',4.6),74,1.0,None),(T('S45',.0),76,1.2,74))]; hush(T('S45',1.10))
noir(T('S47',.0),4.05,1.25,0,1.2); sting(T('S47',4.10),1.4,(36,43,51,55,58,62,65),.9)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.52*(1-.40*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.52))))
