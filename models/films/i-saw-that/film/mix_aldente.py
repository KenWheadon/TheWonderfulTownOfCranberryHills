"""mix.py OUT.wav : AL DENTE soundtrack. Voices and recorded effects; the noir jazz quartet (bass, brushes, vibes, muted horn) is played here."""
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
GAIN=dict(v1=1.05,v7=1.05,v16=1.05,s10=1.1,s11=1.1,s12=1.1,s13=1.1,x1=.8); PAN=dict(c1=.2,l1=.05,e2=.1)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17
        if n=='x1': v=np.tanh(filt(filt(v,420,2700),420,2700)*9)*.16                # down the noodle
        if n=='s18': e=np.zeros(len(v)+int(.4*SR)); e[:len(v)]+=filt(v,250,5200)*.9; [e.__setitem__(slice(int(q*SR),int(q*SR)+len(v)),e[int(q*SR):int(q*SR)+len(v)]+v*k) for q,k in((.055,.30),(.12,.18),(.19,.10))]; v=e   # from inside the mirror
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
nt=sfx('night'); nt=np.concatenate([nt[int(.5*SR):int(29*SR)]]*4)[:N]; rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*10)[:N]
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)
    if s['set']=='street': put(fx,fade(nt[i:j],.01,.01),i/SR,.10)
    elif s['set'] in('office','chief'): put(fx,fade(rm[i:j],.01,.01),i/SR,.045); put(fx,fade(filt(nt[i:j],0,500),.01,.01),i/SR,.06)
[step(T('S01',.1+.62*i),.13+.022*i,-.35+.05*i,.9) for i in range(9)]
cut('rustle',.7,.4,T('S04',.08),.3,-.2); cock(T('S04',.42),.4,-.3); bang('S04',.85,-.25,small=False)
cut('sigh',.05,.7,T('S05',.42),.45); cut('whoosh',.72,.35,T('S05',.5),.18,.1,1.5)
cut('rustle',.6,.6,T('S06',.3),.3,.2); cut('cricket',1.0,.5,T('S07',2.45),.35,.3)
cut('rustle',.7,.35,T('S08',.06),.3,-.2); cock(T('S08',.38),.4,-.3); bang('S08',.80,-.25); cut('rustle',.6,.5,T('S08',1.62),.7,.25,1.1); cut('crunch',1.34,.3,T('S08',1.64),.3,.25)
cut('door',.0,1.6,T('S10',.35),.45,.15); [step(T('S10',1.5+.56*i),.16,.15,1.9) for i in range(5)]
cut('rustle',.7,.35,T('S14',1.1),.25,-.3); cock(T('S14',2.15),.55,-.3); bang('S15',.55,.35)
for i in range(9): put(fx,blip(3100+rng.uniform(-500,900),.03),T('S15',.55+.34+.40+.05*i*i**.35),.05*.93**i,-.3)
def ring(t,d,g=.5,low=20000,pan=-.2): a=sfx('phone')[int(.42*SR):int((.42+d)*SR)]; put(fx,fade(filt(a,0,low),.004,.05),t,g,pan)
ring(T('S16',.05),.57); ring(T('S16',.9),.72); cock(T('S16',1.3),.4); bang('S16',1.62,.1,small=True)
bang('S17',.98,.1,small=True); cut('powerdown',.0,.7,T('S17',1.0),.18,0,1.6); bang('S18',1.12,.1,small=True)
ring(T('S19',.02),.62,.65,700); cut('spag',.68,.3,T('S19',.78),.45,-.1,1.3); cut('spag',.2,.2,T('S19',4.5),.35,-.1,1.2)
click(T('S19',2.42),.4)
for s,a,b in(('S20',.1,5.6),('S22',0,.5),('S26',0,3.6),('S27',.0,2.8)):       # the clock on the wall
    for q in np.arange(a,b,.5): put(fx,blip(2400 if int(q*2)%2 else 1900,.02),T(s,q),.035,.2)
cut('cricket',1.0,.5,T('S21',1.25),.35,.3)
cut('rustle',.7,.35,T('S25',.02),.3,-.3); cock(T('S25',.30),.4,-.3); bang('S25',.70,-.3); cut('coins',.2,.5,T('S25',1.65),.45,.25,1.)
cut('rustle',.7,.35,T('S26',3.6),.3,.2); cock(T('S26',4.1),.55,.2); cut('cricket',1.0,.5,T('S27',2.25),.0)
bang('S28',.45,-.1); cut('crash',0,.7,T('S28',.45),.35,.3,1.4)
cut('slurp',.2,.95,T('S30',.72),.95,-.05,1.15); [cut('spag',.2,.16,T('S30',1.7+.17*i),.22,0,1.3) for i in range(3)]
cut('rustle',.7,.4,T('S31',2.9),.3); cock(T('S31',3.75),.75); cut('revolver',0,2.6,T('S31',4.62),1.9,0,.94,1.4); cut('spag',1.58,1.15,E('S31')+.12,.8,0,1.,.3)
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
noir(T('S01',0),T('S04',.80)-T('S01',0),1.0); sting(T('S04',2.02),.9)
noir(T('S05',.30),T('S08',.76)-T('S05',.30),.85,0,.8); sting(T('S08',1.95),.9,(36,48,51,55,59,62)); put(mu,horn(67,.5,70),T('S09',1.3),.26,.1)
noir(T('S10',.0),E('S13')-T('S10',0)-.05,.80,4,1.); trem(T('S14',.0),2.6+.5,(60,63,66),.09)
sting(T('S15',1.95),.8,(36,48,51,54,58,61))
for s in('S16','S17','S18'): [put(mu,ride(),T(s,q),.07,.3) for q in np.arange(.0,{'S16':1.6,'S17':.95,'S18':1.1}[s],.34)]; [put(mu,brush(.12,1500,8000),T(s,q),.13,.2) for q in np.arange(.34,{'S16':1.6,'S17':.95,'S18':1.1}[s],.68)]
noir(T('S19',.9),E('S19')-T('S19',.9),.55,0,0,'bd'); noir(T('S20',0),T('S23',2.2)-T('S20',0),.62,0,.0,'bdv'); trem(T('S24',.95),1.65+.65,(60,63,66,69),.09); sting(T('S25',2.0),.95,(36,48,51,55,59,62))
[put(mu,strs(m,5.9),T('S26',.0),.07) for m in(36,51,55,62)]; [put(mu,horn(m,d,s0),T('S26',q),.24,.1) for q,m,d,s0 in((.1,75,.5,74),(5.2,66,.8,67))]; trem(T('S27',0),2.8+.42,(59,62,65,68),.10)
sting(T('S28',1.75),.9); noir(T('S29',.0),E('S30')-T('S29',0)-.1,.85,8,.9); trem(T('S31',1.1),3.5,(48,60,63,66,71),.10)
noir(T('S32',.55),4.05,1.25,0,1.2); sting(T('S32',4.62),1.5,(36,43,51,55,58,62,65),1.3); put(mu,horn(74,1.1,72),T('S32',4.62),.30,.1)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.52*(1-.40*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.52))))
