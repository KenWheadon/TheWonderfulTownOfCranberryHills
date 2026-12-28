"""mix.py OUT.wav : RETURN WINDOW soundtrack. Voices and recorded effects; the store's muzak, the wrestling theme, the drums and the desk bell are made here."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; N=int(TOTAL*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo=(np.zeros((N,2)) for _ in range(3))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
S={}
def sfx(n):
    if n not in S: a=load('sfx/'+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
def ghosted(a):
    """the blender's voice: a darker double underneath, a whirr on it, and a short echo off the glass"""
    n=len(a)+int(.25*SR); o=np.zeros(n); o[:len(a)]+=a; lo=filt(a,60,900); lo=lo*np.sin(2*np.pi*47*np.arange(len(a))/SR); o[:len(a)]+=.8*lo
    for d,g in((.011,.35),(.019,-.25),(.120,.16),(.210,.08)): i=int(d*SR); o[i:i+len(a)]+=a*g
    return o
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; a=ghosted(a) if n[0]=='b' else a; put(vo,fade(a,.005,.05),T(s['id'],t),{'b1':1.2,'b2':1.25,'b3':1.1,'w5':1.25,'t6':.95}.get(n,1.),0)
# ---- the store: air conditioning and tubes
rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*4)[:N]; put(fx,fade(rm,.3,.3),0,.07)
t=np.arange(N)/SR; put(fx,filt(rng.normal(size=N),50,220),0,.022)
def ding(t,g=.35,pan=.3):
    x=np.arange(int(1.8*SR))/SR; put(fx,fade(sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,a,d in((2093,1,2.6),(2101,.6,2.4),(4390,.45,5),(6890,.25,9)))+.4*filt(rng.normal(size=len(x)),2500,9000)*np.exp(-x*180),.0008,.3),t,g,pan)
def slam(t,g=1.,f=62): x=np.arange(int(.7*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-x*30)))/SR)*np.exp(-x*7)+.35*filt(rng.normal(size=len(x)),80,1500)*np.exp(-x*22),.001,.1),t,.8*g)
def whirr(a,b,g=.2,f0=70,f1=190,up=.5):
    """the motor: buzz whose pitch climbs as it spins up"""
    n=int((b-a)*SR); x=np.arange(n)/SR; f=f0+(f1-f0)*(1-np.exp(-x/up)); p=np.cumsum(f)/SR; s=(2*(p%1)-1)+.6*(2*((p*2.01)%1)-1)+.5*rng.normal(size=n)*(.6+.4*np.sin(2*np.pi*p)); put(fx,fade(filt(s,90,2600),.06,.12),a,g)
def flick(t,g=.10): x=int(.07*SR); put(fx,fade(filt(rng.normal(size=x),1500,7000)*(np.sin(2*np.pi*120*np.arange(x)/SR)>.3),.001,.02),t,g,-.2)
# 1 to 3: feet, cord, thump
for i in range(8): cut('thud',.0,.3,T('S01',.10+.50*i),.40,-.1+.02*i,1.25)
cut('rustle',.4,2.2,T('S01',.6),.07,-.1,.8,.4); cut('rustle',.4,2.2,T('S01',2.3),.06,.1,.75,.4)
ding(T('S02',.10),.0); cut('rustle',.7,.4,T('S02',2.72),.10,.2,1.2)
cut('whoosh',.62,.4,T('S03',.12),.35,0,.9,.15); slam(T('S03',.52),.9,85); cut('clang',.52,.5,T('S03',.52),.40,-.15,.8,.25); ding(T('S03',.55),.05,-.4)
# 4: it wakes up
whirr(T('S04',.35),T('S04',4.3),.10,45,150,1.2); cut('ghost',.8,3.6,T('S04',.15),.42,0,1.,.5); [flick(T('S04',x)) for x in(.35,.52,.70,1.9,3.1)]
cut('rustle',.6,.4,T('S05',.45),.05); whirr(T('S05',0),T('S05',2.9),.045,140,150)
# 6 and 7: poltergeist
cut('ghost',.9,3.8,T('S06',.05),.65,0,.85,.5); cut('ghost',1.1,3.2,T('S06',3.0),.55,.1,1.1,.5); whirr(T('S06',.2),T('S06',5.8),.12,90,230,1.5)
for i in range(46): x=.7+4.9*rng.random(); cut(('thud','clang','coins')[i%3],(.0,.52,2.42)[i%3],.16,T('S06',x),(.22,.10,.14)[i%3]*min(1,x),rng.uniform(-.7,.7),rng.uniform(1.1,1.7),.05)
for i in range(9): cut('rustle',.7+.1*(i%5),.4,T('S06',1.0+.52*i),.22,rng.uniform(-.6,.6),rng.uniform(1.,1.5))
[flick(T('S06',x)) for x in(.4,1.1,1.9,2.6,3.7,4.6)]
for i in range(6): cut('rustle',.7+.1*(i%5),.4,T('S07',.05+.62*i),.15,rng.uniform(-.7,.7),rng.uniform(1.,1.4))
whirr(T('S07',0),T('S07',4.2),.05,190,200); cut('ghost',1.2,3.4,T('S07',.1),.16,.2,.8,.8)
whirr(T('S08',0),T('S08',5.2),.035,190,200); cut('chain',.3,.3,T('S08',3.55),.18,-.2,1.3); cut('rustle',.7,.4,T('S08',2.3),.2,.1,1.1)
# 9 to 13: the match
whirr(T('S09',0),T('S09',3.1),.11,170,260,.4); cut('whoosh',.55,.5,T('S09',.55),1.,0,.75,.2); slam(T('S09',1.),.9,80); cut('impact',.0,.6,T('S09',1.),.55); cut('ghost',1.4,1.4,T('S09',0),.45,-.3,1.4,.4)
whirr(T('S10',0),T('S10',1.22),.10,260,90,.6); cut('whoosh',.45,.7,T('S10',.45),1.,0,.45,.2); slam(T('S10',1.22),1.5,48); cut('crash',.70,1.1,T('S10',1.22),.85); cut('impact',.0,1.,T('S10',1.22),.8,0,.7); cut('coins',2.42,.4,T('S10',1.45),.25,.4)
cut('thud',.0,.3,T('S11',.15),.3,0,1.2); cut('whoosh',.5,.6,T('S11',1.05),.95,0,.6,.2); slam(T('S11',1.74),1.5,50); cut('impact',.0,1.,T('S11',1.74),.8,0,.8); cut('clang',.55,.6,T('S11',1.74),.6,.1,.7,.3); cut('squeal',.0,.7,T('S11',.55),.0)
for i,x in enumerate((.73,2.09,3.60)): slam(T('S12',x),.75+.15*i,95); cut('thud',.0,.4,T('S12',x),.8,.05,.9)
for i in range(3): ding(T('S12',4.80+.17*i),.34,.15)
for i in range(12): cut('rustle',.75+.07*(i%6),.16,T('S13',.2+.33*i),.12,.1,1.6)
cut('pop',5.05,.12,T('S13',4.65),.9,-.1,.7); cut('rustle',.7,.6,T('S13',4.72),.35,-.1,1.3)
cut('rustle',.6,1.2,T('S14',.05),.28,0,1.); cut('rustle',1.6,.5,T('S14',4.3),.14)
# 15 to 17: puree him
whirr(T('S15',0),T('S15',4.4),.018,60,66); whirr(T('S15',4.45),T('S16',1.25),.28,60,330,.9); cut('blender',.3,1.5,T('S15',5.35),.9,0,1.05,.05); cut('ghost',1.5,1.5,T('S16',-.25),.6,0,1.2,.2)
cut('blorf',.28,.3,T('S17',-.04),1.,0,.8,.15); cut('blorf',3.30,.45,T('S17',.0),1.,0,.55,.15); slam(T('S17',-.02),.8,70)
for x,g in((.55,.5),(1.0,.3),(1.45,.4),(3.1,.25)): cut('blorf',1.55 if x!=1. else 2.55,.22,T('S17',x),.55*g,rng.uniform(-.4,.4),1.3,.1)
for i in range(3): x=np.arange(int(.09*SR))/SR; put(fx,fade(np.sin(2*np.pi*np.cumsum(700+2600*x/.09)/SR)*np.exp(-x*40),.001,.02),T('S17',.9+1.6*i-.35),.12,.1)
ding(T('S17',4.25),.42)
# 18: the crowd that was not there a moment ago
cut('crowd',.75,6.2,T('S18',-.35),1.05,0,1.,.8)
for a,b,g in(('S09',1.0,.34),('S10',1.25,.50),('S11',1.78,.50)): cut('yeah',0,.9,T(a,b),g*.8,.3); 
cut('crowd',1.0,3.2,T('S10',1.25),.24,0,1.1,1.); cut('crowd',1.0,3.2,T('S11',1.78),.28,0,1.,1.); cut('crowd',1.0,2.2,T('S12',4.75),.30,0,1.05,1.2)
# ---- easy listening for doing the wash to: a lazy bossa on electric piano, bass, brush and vibes
BPM=118; B=60/BPM; hz=lambda m:440*2**((m-69)/12)
def ep(m,d,g=1.): t=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.25*np.sin(2*np.pi*f*2*t)*np.exp(-t*3))*np.exp(-t*1.7)*(1+.12*np.sin(2*np.pi*5*t)),.004,.06)*g
def vib(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*9))*np.exp(-t*2.4)*(1+.35*np.sin(2*np.pi*5.6*t)),.002,.1)
def bs(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); return fade((np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*6))*np.exp(-t*2.2),.006,.05)
CH=[(48,(64,67,71,74)),(45,(61,64,67,72)),(50,(65,69,72,76)),(43,(59,65,69,76))]     # C maj9, A7, D min9, G13
ME=[(0,79),(1.5,76),(2.5,74),(3,71),(4,73),(5.5,76),(6,79),(8,81),(9.5,77),(10.5,76),(11,72),(12,71),(13.5,74),(14.5,77),(15,76)]
def bossa(L,lead=1.,start=0):
    o=np.zeros((int(L*SR)+3*SR,2)); 
    def ad(a,t,g,p=0.): i=int(t*SR); o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
    bars=int(L/(4*B))+1
    for b in range(bars):
        r,c=CH[(b+start)%4]; t0=b*4*B
        for q,m in((0,r-12),(1.5,r-5),(2,r-5),(3.5,r-12)):
            if t0+q*B<L: ad(bs(m,.8),t0+q*B,.34)
        for q in((0,1.5,3) if b%2==0 else (.5,2,3.5)):
            if t0+q*B<L: [ad(ep(m,1.0),t0+q*B,.10,.25) for m in c]
        for q in range(8):
            if t0+q*B/2<L: ad(fade(filt(rng.normal(size=int(.06*SR)),5000,11000),.008,.04),t0+q*B/2,.05*(1.3 if q%4==2 else .8),-.35)
        for q in(1,2.5) if b%2 else (0,1.5,3):
            if t0+q*B<L: k=np.arange(int(.04*SR))/SR; ad(fade(np.sin(2*np.pi*1650*k)*np.exp(-k*130),.001,.01),t0+q*B,.10,.4)
        if b%4==0 and lead:
            for q,m in ME:
                if t0+q*B<L: ad(vib(m,1.3),t0+q*B,.12*lead,-.2)
    return o[:int(L*SR)]
def tune(a,b,g=1.,lead=1.,start=0,radio=False,o=.03):
    x=bossa(b-a,lead,start)*g
    if radio: x=np.stack([filt(x[:,k],250,3400) for k in(0,1)],1)
    m=int(o*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:400]*=np.linspace(0,1,400)[:,None]; i=int(a*SR); x=x[:N-i]; mu[i:i+len(x)]+=x
def pad(t0,L,notes,g=.10): t=np.arange(int(L*SR))/SR; put(mu,fade(sum(np.sin(2*np.pi*hz(m)*t+.3*np.sin(2*np.pi*4.7*t+m))/(1+.1*i)+.3*np.sin(2*np.pi*hz(m)*2*t) for i,m in enumerate(notes)),.12,.25),t0,g)
def stop(t): x=np.arange(int(.28*SR))/SR; put(mu,fade(np.sin(2*np.pi*np.cumsum(520*np.exp(-x*7)+40)/SR),.002,.08),t,.22)   # needle off the record
# ---- wrestling: fuzz guitar, bass, kit
RB=60/152
def fuzz(m,d,g=1.):
    x=np.arange(int(d*SR))/SR; w=sum((2*((hz(k)*x*(1+q))%1)-1) for k in(m,m+7,m+12) for q in(-.0015,.0018)); return fade(filt(np.tanh(w*1.6)*np.exp(-x*.9),90,3600),.003,.03)*g
def kick(): x=np.arange(int(.22*SR))/SR; return fade(np.sin(2*np.pi*np.cumsum(48+130*np.exp(-x*45))/SR)*np.exp(-x*14),.001,.03)
def snare(): x=np.arange(int(.20*SR))/SR; return fade(filt(rng.normal(size=len(x)),900,9000)*np.exp(-x*20)+.6*np.sin(2*np.pi*190*x)*np.exp(-x*26),.001,.03)
def rock(a,b,g=1.,cymbal=True,riff=((0,40),(1,40),(1.5,43),(2,45),(3,40),(3.5,38),(4,40),(5,40),(5.5,43),(6,46),(6.5,45),(7,43))):
    L=b-a; o=np.zeros((int(L*SR)+3*SR,2))
    def ad(x,t,g,p=0.):
        if t<L: i=int(t*SR); o[i:i+len(x),0]+=x*g*(1-max(0,p)); o[i:i+len(x),1]+=x*g*(1+min(0,p))
    n=int(L/(8*RB))+1
    for k in range(n):
        z=k*8*RB
        for (q,m),(q2,_) in zip(riff,riff[1:]+((8,0),)): d=(q2-q)*RB; ad(fuzz(m,d),z+q*RB,.075,-.25); ad(fuzz(m,d),z+q*RB+.012,.075,.25); ad(bs(m-12,d),z+q*RB,.30)
        for q in range(8):
            ad(kick(),z+q*RB,.42 if q%2==0 else .0); ad(snare(),z+q*RB,.24 if q%2 else 0); 
            for h in(0,.5): ad(fade(filt(rng.normal(size=int(.05*SR)),6000,14000),.001,.03),z+(q+h)*RB,.07,.3)
        ad(kick(),z+2.5*RB,.35); ad(kick(),z+6.5*RB,.35)
        if cymbal and k%2==0: x=np.arange(int(1.4*SR))/SR; ad(fade(filt(rng.normal(size=len(x)),3500,13000)*np.exp(-x*3),.001,.2),z,.12,-.3)
    o=o[:int(L*SR)]; m=int(.02*SR); o[-m:]*=np.linspace(1,0,m)[:,None]; i=int(a*SR); o=o[:N-i]; mu[i:i+len(o)]+=o*g
def roll(a,b,g=.2):
    t=a
    while t<b: u=(t-a)/(b-a); put(mu,snare(),t,g*(.25+.75*u)); t+=.055
tune(T('S01',0),T('S04',.42),1.05,1.,0,True); stop(T('S04',.42)); pad(T('S04',.6),3.8,(33,45,46,52),.055); pad(T('S05',0),2.9,(33,45),.030)
pad(T('S06',0),5.75,(31,43,44,50,56),.060); pad(T('S07',0),4.2,(33,45),.028)
pad(T('S08',0),1.95,(33,45),.030); put(mu,fuzz(40,1.5),T('S08',2.62),.13); put(mu,fuzz(40,.5),T('S08',4.15),.10); put(mu,fuzz(43,.5),T('S08',4.55),.10); roll(T('S08',4.0),T('S08',5.2),.20)
rock(T('S09',0),T('S10',0),.72); rock(T('S10',0),T('S12',0),1.); put(mu,fuzz(40,1.8),T('S12',0),.12); put(mu,kick(),T('S12',0),.4)
for x in(.73,2.09,3.60): roll(T('S12',x-.62),T('S12',x),.10)
for k,m in enumerate((52,56,59,64)): put(mu,fuzz(m-12,.9),T('S12',4.80),.05)
rock(T('S13',0),T('S13',4.62),.38,False,((0,40),(2,41),(4,40),(6,39))); 
for i,m in enumerate((72,76,79,84,88)): put(mu,vib(m,1.2),T('S13',4.72+.05*i),.12,.2)
tune(T('S14',.1),T('S14',5.0),.75,1.,0,True); pad(T('S15',.35),4.1,(45,52,57,60),.020); vib_=[put(mu,vib(m,1.6),T('S15',x),.07) for m,x in((69,.9),(72,1.2),(76,2.6))]
tune(T('S17',.75),T('S17',4.75),.42,0,0,True)
rock(T('S18',0),T('S18',5.8)-.55,1.05); put(mu,fuzz(40,.9),T('S18',5.8)-.55,.16); put(mu,kick(),T('S18',5.8)-.55,.45)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.12); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
