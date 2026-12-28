"""mix.py OUT.wav : ANGEL HAIR soundtrack. Voices and recorded effects; the noir jazz quartet (bass, brushes, vibes, muted horn) is played here."""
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
GAIN=dict(v1=1.05,v3=1.05,v4=1.05,v8=1.,v9=1.05,v13=1.05,v17=1.05,v21=1.05,v22=1.05,v23=1.05,c1=1.35,l1=.62,s20=1.1,s29=1.1); PAN=dict(c1=.12,l1=.1,d1=.1,w2=.2,w3=.2,s24=-.2,s25=-.2)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        v=load('vo/'+n); v=v/np.sqrt(np.mean(v[abs(v)>.03]**2))*.17
        if n[0]=='c': v=np.tanh(v*1.6)*.72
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
nt=sfx('night'); nt=np.concatenate([nt[int(.5*SR):int(29*SR)]]*6)[:N]; rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*10)[:N]
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)
    if s['set']=='street': put(fx,fade(nt[i:j],.01,.01),i/SR,.10)
    elif s['set'] in('office','chief','home'): put(fx,fade(rm[i:j],.01,.01),i/SR,.045); put(fx,fade(filt(nt[i:j],0,500),.01,.01),i/SR,.06)
def tick(s,a,b,g=.05):
    for q in np.arange(a,b,.5): put(fx,blip(2400 if int(q*2)%2 else 1900,.02),T(s,q),g,.2)
def spagfall(t,pan=0.,g=1.): cut('spag',.68,.36,t,.6*g,pan); cut('spag',1.58,1.15,t+.10,.75*g,pan,1.1,.3); [cut('flop',1.76,.3,t+.42+.09*i,(.32,.25,.2,.16)[i]*g,pan,1.4+.12*i) for i in range(4)]
[step(T('S01',.1+.62*i),.13+.022*i,-.35+.05*i,.9) for i in range(9)]
cut('door',.0,1.6,T('S02',.12),.45,.1); [step(T('S02',2.7+.55*i),.12,.1,1.7) for i in range(2)]
tick('S04',.1,2.5,.07); tick('S05',.1,2.8,.06); tick('S06',.1,1.7,.07); tick('S07',.05,1.95,.06)
cut('spag',.2,.16,T('S06',.28),.35,-.1,1.4); cut('flop',1.76,.3,T('S06',.80),.5,-.05,1.5); put(fx,blip(1650,.14),T('S06',.80),.12,-.05)
spagfall(T('S08',.55),-.3); cut('thud',.18,.2,T('S08',1.12),.2,-.3,1.8)
for x in(0,3.2): cut('sewer',2.,3.3,T('S09',x),.05,-.4,1.8,.4)
tick('S11',.1,5.7,.035); tick('S12',.1,2.4,.055); tick('S13',.1,3.1,.035); tick('S14',.1,2.3,.035)
tick('S15',.1,3.3,.045); tick('S16',.1,3.4,.045); tick('S17',.0,2.0,.09); tick('S18',.1,1.6,.045)
click(T('S15',.12),.6,-.2); cut('spag',.2,.2,T('S17',.55),.18,0,1.6)
cut('roll',.3,.62,T('S19',1.58),.35,0,1.2); cut('flop',1.76,.35,T('S19',2.72),.6,0,1.05); cut('thud',.18,.25,T('S19',2.72),.4,0,1.2); cut('flop',1.76,.3,T('S19',2.98),.25,.05,1.4)
cut('rustle',.6,.5,T('S21',.05),.35,.2,1.1)
for s,t in(('S23',.55),('S26',.5),('S29',.5)): cut('rustle',.7,.3,T(s,.0),.3,-.2); cock(T(s,.20),.45,-.3); bang(s,t,-.25)
cut('rustle',.6,.5,T('S23',1.40),.6,.2,1.1); cut('crunch',1.34,.3,T('S23',1.42),.25,.2)
for i in range(9): put(fx,blip(3100+rng.uniform(-500,900),.03),T('S26',.5+.34+.40+.05*i*i**.35),.05*.93**i,.2)
[cut('wings',.4+.22*i,.2,T('S29',.42+.16*i),.4*.7**i,.35,1.1) for i in range(4)]
cut('inhale',.05,.35,T('S31',2.05),.22,0,1.6); cut('inhale',.05,.35,T('S31',2.4),.22,0,1.7)
cut('cricket',1.0,.5,T('S32',.15),.25,.3)
cut('slurp',.2,.5,T('S33',.28),.35,.1,1.3); [cut('flop',1.76,.10,T(s,t),.14,.15,2.4) for s,t in(('S34',1.2),('S34',4.1),('S37',1.12),('S40',2.2))]
cut('rustle',.7,.35,T('S35',.10),.3); cock(T('S35',.55),.5); [click(T('S35',t),1.1) for t in(2.0,2.75,3.05)]
cut('cricket',1.0,.5,T('S35',3.4),.25,.3); click(T('S36',.35),.35)
cut('cricket',1.0,.5,T('S39',3.3),.3,.3); cut('cricket',1.0,.5,T('S40',1.35),.35,-.3); cut('cricket',1.0,.5,T('S41',.9),.35,.3); cut('cricket',1.0,.5,T('S41',2.0),.3,-.3); cut('wind',1.,3.,T('S41',.2),.05,0,1.,.6)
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
def trem(t,d,ns,g=.10): [put(mu,strs(m,d,9.5),t,g*2.2,.15) for m in ns]
if os.environ.get('THEME'):          # the tune by itself, 44 seconds
    mu[:]=0; noir(0,43.6,1.1); sting(43.65,1.4,(36,43,51,55,58,62,65),1.6); o=np.tanh(mu[:int(46.5*SR)]*1.1); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','192k',sys.argv[1]],input=o.astype(np.float32).tobytes(),check=True); sys.exit()
noir(T('S01',0),T('S03',5.3)-T('S01',0),1.0)
sting(T('S07',2.15+.80),.9,(36,48,51,54,58,61)); trem(T('S08',.5),2.1,(60,63,66),.07)
[put(mu,strs(m,6.4),T('S09',0),.075) for m in(36,51,55,62)]; put(mu,horn(66,.7,67),T('S09',5.75),.24,.1)
[put(mu,horn(m,d,m0),T('S10',q),.22,.1) for q,m,d,m0 in((.05,67,.4,66),(3.75,63,.5,64))]
noir(T('S11',.0),T('S12',.35)-T('S11',0),.62,0,.0,'bdv'); sting(T('S13',2.05),.7,(36,48,51,55,59,62))
noir(T('S14',.35),T('S16',3.2)-T('S14',.35),.55,4,0,'bd'); trem(T('S17',.0),1.95,(63,66,69,72),.07); sting(T('S18',.95),.5,(36,48,51,55)); noir(T('S20',.0),T('S21',.15)-T('S20',0),.8,0,.8)
for s,L in(('S22',1.5),('S25',1.35),('S28',2.6)): trem(T(s,.05),L+.4,(60,63,66) if s!='S28' else (62,65,68,71),.08)
for s,t,n in(('S23',1.3,(36,48,51,55,58,62)),('S26',1.2,(38,50,53,56,60,63)),('S29',1.2,(39,51,54,57,61,64))): sting(T(s,t),.8,n,1.2)
noir(T('S30',.0),T('S31',4.3)-T('S30',0),.85,0,1.)
[put(mu,strs(m,2.9+1.0),T('S32',.0),.08) for m in(36,48,55,63)]; sting(T('S33',.55),.8,(36,48,54,58,61,65),2.)
noir(T('S34',.0),5.0,.45,0,0,'b'); trem(T('S35',.05),1.93,(60,63,66,69),.10)
put(mu,horn(66,.6,67),T('S35',3.15),.24,.1)
trem(T('S37',.0),3.3+.05,(60,63,66),.07); trem(T('S38',.0),2.3,(63,66,69,72),.11); sting(T('S38',1.75),1.1,(36,43,48,54,58,61,65),2.2)
sting(T('S41',4.05),.9,(36,48,51,55,59,62),1.4)
noir(T('S42',.0),4.05,1.25,0,1.2); sting(T('S42',4.1),1.5,(36,43,51,55,58,62,65),1.4); put(mu,horn(74,1.2,72),T('S42',4.1),.30,.1)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.52*(1-.40*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: i,j=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[i:j]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.52))))
