"""mix.py OUT.wav : SERVED COLD soundtrack. Voices and recorded effects; the noir jazz quartet (bass, brushes, vibes, muted horn) is played here."""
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
GAIN=dict(v1=1.05,v2=1.05,v9=1.05,s19=1.15,m3=1.1,m7=1.1,m12=1.05); PAN={n:(-.12 if n[0]=='m' else 0.) for n in [f'm{i}' for i in range(1,15)]}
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
    elif s['set']=='lair': put(fx,fade(rm[i:j],.01,.01),i/SR,.045); put(fx,fade(filt(nt[i:j],0,500),.01,.01),i/SR,.06)
def ray(t,d,g=.3,pan=0.,f=92.,wet=True):
    """eye beam made of pasta: a hot hum with something wet running through it"""
    n=int(d*SR); x=np.arange(n)/SR; w=f*(1+.02*np.sin(2*np.pi*6.3*x)+.35*np.exp(-x*14)); p=2*np.pi*np.cumsum(w)/SR; a=filt(sum(np.sin(p*k)/k**.7 for k in range(1,14))*(.8+.2*np.sin(2*np.pi*23*x)),70,3200); a=a/abs(a).max()+.35*filt(rng.normal(size=n),900,4200)*(.6+.4*np.sin(2*np.pi*11*x)); put(fx,fade(a,.015,.08),t,g*.55,pan)
    if wet:
        for i in range(max(1,int(d/.55))): cut('spag',1.58+.1*(i%4),.6,t+.1+.55*i,g*1.1,pan,1.3+.1*(i%3),.2)
def charge(t,d,g=.3): n=int(d*SR); x=np.arange(n)/SR; p=2*np.pi*np.cumsum(70*2**(2.3*(x/d)**1.5))/SR; put(fx,fade(filt(sum(np.sin(p*k)/k for k in range(1,9)),60,3000)*(x/d)**1.4,.05,.05),t,g)
def shot(t,g=1.1,pan=.2): cut('revolver',0,1.0,t,g,pan,1.,.6); cut('spag',.68,.36,t+.10,.6,-.05)
def pile(t,g=1.): cut('spag',.68,.36,t,.7*g); cut('spag',1.58,1.15,t+.12,.9*g,0,.9,.3); [cut('flop',1.76,.3,t+.35+.09*i,(.4,.33,.28,.2,.16)[i]*g,.1,1.2+.12*i) for i in range(5)]
# ---- the street
for i in range(9): step(T('S01',.1+.69*i),.13+.012*i,-.2+.04*i,.9); step(T('S01',.40+.69*i),.07+.012*i,-.4+.04*i,1.15)          # his steps, and the other one's
cut('rustle',.7,.4,T('S04',.10),.3,-.2); cock(T('S04',.44),.4,-.2); bang('S04',.80,-.15); cut('flop',1.76,.3,T('S04',1.75),.3,.3,.8)
cut('rustle',.6,.5,T('S06',.45),.22); cut('cricket',1.0,.5,T('S07',2.15),.30,.3); cut('rustle',.6,.6,T('S08',.1),.25); cut('rustle',.7,.5,T('S08',2.9),.22,.1,1.2)
charge(T('S10',.35),.5,.22); ray(T('S10',.85),.9,.55,-.1); cut("clang",.35,.6,T('S10',1.10),.45,-.1,1.2); pile(T('S10',1.20)); cut('coins',.2,.4,T('S10',1.7),.12,-.1,.8)
cut('slurp',.2,.95,T('S11',.72),.95,0,1.2); [cut('spag',.2,.16,T('S11',1.65+.17*i),.22,0,1.3) for i in range(3)]
cut('rustle',.7,.4,T('S12',.70),.35,.1); cut('whoosh',.72,.3,T('S12',.95),.12,.1,1.7); cut('rustle',.7,.25,T('S13',.05),.2,0,1.4)
# ---- his office
[step(T('S14',.4+.8*i),.12,.2,1.3) for i in range(2)]; cut('door',.0,1.6,T('S14',4.55),.45,.1); [step(T('S15',.1+.55*i),.17,.15,1.2) for i in range(4)]
cut('rustle',.6,.6,T('S17',.3),.22); cut('cricket',1.0,.5,T('S20',1.85),.28,.3); cut('thud',.18,.25,T('S22',5.5),.3,-.1,1.3); cut('rustle',.6,.6,T('S22',.6),.18); cut('rustle',.6,.6,T('S22',3.2),.18)
[put(fx,blip(2600,.03),T('S24',1.2+.22*i),.05*.7**i,-.1) for i in range(4)]
for s,a,b in(('S16',.1,2.6),('S18',0,1.7),('S21',0,4.4),('S23',0,2.3),('S25',0,2.),('S27',.0,2.)):       # the clock on the wall
    for q in np.arange(a,b,.5): put(fx,blip(2400 if int(q*2)%2 else 1900,.02),T(s,q),.035,.2)
charge(T('S29',2.9),2.5,.34); cut('rustle',.7,.4,T('S30',1.15),.32,.1); cock(T('S30',1.85),.6,.1)
# ---- the duel
charge(T('S31',0),.45,.35); ray(T('S31',.45),E('S31')-T('S31',.45),.42,-.2); [shot(T('S31',q)) for q in(.55,1.45,2.35)]
ray(T('S32',0),2.3,.34,-.1,104); ray(T('S33',0),2.7,.46,-.2,86); [shot(T('S33',q)) for q in(.35,1.10,1.85)]; [cut('spag',1.58,1.0,T('S33',.2+.8*i),.4,0,.75,.3) for i in range(3)]
ray(T('S34',0),4.0,.16,-.3,86,False); cut('rustle',.7,.3,T('S34',.78),.4,.1); click(T('S34',1.33),.7); put(fx,blip(2900,.5)*np.exp(-np.arange(int(.5*SR))/SR*7),T('S34',1.42),.16,.1)
ray(T('S35',0),2.7,.22,-.1,98,False); ray(T('S36',0),.36,.40,-.1,86); pile(T('S36',.40),1.1); cut('thud',.05,.5,T('S36',.50),.7,0,.8)
ray(T('S36',.42),2.48,.36,.1,110); put(fx,blip(2300,.7)*np.exp(-np.arange(int(.7*SR))/SR*6),T('S36',.65),.30,.2); cut('shing',.0,.6,T('S36',.64),.30,.2,1.2)
ray(T('S37',0),4.9,.13,.2,124,False); ray(T('S38',0),.45,.42,0,124,False); cut('poof',0,.6,T('S38',.42),.35); pile(T('S38',.60),1.2); cut('flop',1.76,.3,T('S38',1.75),.35,-.1,.8)
cut('cricket',1.0,.5,T('S39',.35),.30,.3)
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
noir(T('S01',0),T('S04',.80)-T('S01',0),1.0); sting(T('S04',2.02),.9)
sting(T('S06',1.95),1.3,(36,43,48,51,54,60),1.8); trem(T('S06',1.95),1.3,(60,63,66),.08); hush(T('S07',.28))
trem(T('S08',.2),2.9,(48,55,60,63),.06); trem(T('S08',3.1),2.9,(50,56,62,65,68),.08); hush(T('S09',.0))
noir(T('S11',2.1),T('S13',1.3)-T('S11',2.1),.6,0,0,'bdv'); sting(T('S13',2.2),.9,(36,48,51,55,59,62))
noir(T('S14',.0),T('S15',1.15)-T('S14',0),.85,4,1.); sting(T('S15',1.2),1.0,(36,48,51,54,58,61)); trem(T('S15',1.2),2.3,(60,63,66),.06)
trem(T('S17',.1),4.65,(48,54,60,63),.08); hush(T('S18',.0)); pad(T('S19',.1),1.9,(60,64,67,72),.08); hush(T('S20',.40))
pad(T('S21',.0),4.5,(36,51,55,62)); trem(T('S22',.0),3.4,(48,55,60,63),.05); trem(T('S22',3.4),3.8,(50,56,62,65,68),.075); hush(T('S23',.0))
[put(mu,horn(m,d,s0),T('S26',q),.24,.1) for q,m,d,s0 in((.1,75.4,.9,73),(1.3,71.6,.8,74.5),(2.7,73.3,1.6,69))]; hush(T('S27',.0))             # he brought his own trumpet player
pad(T('S29',.0),2.9,(36,48,55,59),.07); trem(T('S29',2.7),2.75,(48,54,60,63,66),.09); hush(T('S30',.0))
L=T('S34',.72)-T('S31',.45); noir(T('S31',.45),L,1.0,0,0,'bd',BT/2); [trem(T('S31',.45)+q,min(1.4,L-q),(48+k%4,60+k%4,63+k%4,66+k%4),.045) for k,q in enumerate(np.arange(0,L-.2,1.36))]; hush(T('S34',.72))
noir(T('S34',1.42),T('S36',2.85)-T('S34',1.42),1.05,0,1.1); hush(T('S36',2.88))
pad(T('S37',.0),4.95,(48,55,60,64,71),.06); [put(mu,vibe(m,1.8),T('S37',.3+.55*i),.09,-.3+.08*i) for i,m in enumerate((72,76,79,83,84,88,91,95))]; hush(T('S38',.40))
sting(T('S38',2.0),1.,(36,48,51,55,59,62))
noir(T('S40',.0),4.05,1.25,0,1.2); sting(T('S40',4.10),1.5,(36,43,51,55,58,62,65),1.3); put(mu,horn(74,1.1,72),T('S40',4.10),.30,.1)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.52*(1-.40*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.52))))
