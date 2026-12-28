"""mix.py OUT.wav : LOOSE CHANGE soundtrack. Voices and recorded effects; the laundromat's easy-listening tune and the splats are made here."""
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
for s in SHOTS:
    for n,t in s.get('vo',[]): a=load('vo/'+n); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),T(s['id'],t),{'k2':1.1,'d4':1.25,'d2':1.2}.get(n,1.),.35 if n=='k2' else 0)
# ---- the room: hum of machines, tumbling drums
rm=sfx('room'); rm=np.concatenate([rm[:int(29*SR)]]*3)[:N]; put(fx,fade(rm,.3,.3),0,.13)
t=np.arange(N)/SR; put(fx,filt(rng.normal(size=N),60,260)*(.6+.4*np.sin(2*np.pi*.85*t)**2),0,.030)
# ---- what comes out of him
def blah(d,f0=92,slow=1.):
    """his voice, somewhere behind all that meat"""
    n=int(d*SR); t=np.arange(n)/SR; f=f0*(1+.10*np.sin(2*np.pi*3.1*slow*t)-.18*t/d); s=2*((np.cumsum(f)/SR)%1)-1; s+=.7*rng.normal(size=n)*(.5+.5*np.sin(2*np.pi*19*slow*t)); u=.5+.5*np.sin(2*np.pi*2.3*slow*t+.5); return fade((band(s,520,170)*(1-u*.6)+band(s,860,220)*u+band(s,2300,500)*.30)*(.72+.28*np.sin(2*np.pi*13*slow*t)),.03,.12)
def splat(t,g=1.,pan=0.,r=1.):
    s=[.28,1.68,2.58,3.38][int(rng.integers(4))]; cut('blorf',s,.30,t,.8*g,pan,r*rng.uniform(.8,1.1),.12); n=int(.16*SR/r); x=np.arange(n)/SR; put(fx,fade(filt(rng.normal(size=n),250,2600*r)*np.exp(-x*32*r)+.9*np.sin(2*np.pi*np.cumsum(170*np.exp(-x*22)+50)/SR)*np.exp(-x*24*r),.001,.03),t,.55*g,pan)
def spew(sh,t0,d,hit=None,n=5,slow=1.,g=1.,pan=0.):
    g*=1.8
    b=blah(d+.1,92*slow**.35,slow**.5); put(fx,b/abs(b).max(),T(sh,t0),.42*g,-pan)
    x=int((d+.15)*SR); w=filt(rng.normal(size=x),500,5200)*np.interp(np.arange(x)/SR,[0,.05,d,d+.15],[0,1,.7,0]); put(fx,w/abs(w).max(),T(sh,t0),.30*g,-pan); cut('whoosh',.72,.45,T(sh,t0-.02),.5*g,0,.55+.35*slow,.2)
    if hit is not None:
        for i in range(n): splat(T(sh,hit+d*.75*i/n),g*(1. if i<2 else .7),pan,.55+.45*slow)
def breath(sh,t,g=.5,r=1.): cut('inhale',.75,.62,T(sh,t),g,0,r,.05)
cut('bell',.45,2.6,T('S01',.12),.75,-.5,o=.8)
for i in range(6): cut('pop',5.05,.10,T('S01',.55+.37*2*i/1.0*.98),.22,-.3+.1*i,1.5,.03)     # the cane
cut('rustle',.2,2.0,T('S01',.9),.16,-.2)
for i in range(5): cut('thud',.18,.4,T('S01',.45+.80*i),.30,-.3+.1*i,.8)
cut('rustle',.7,.6,T('S03',.10),.30,-.3,1.5); breath('S03',2.50,.8,.9)
spew('S04',.45,1.8,1.05,6,.35,1.15,.35)
cut('flop',1.76,.45,T('S05',.38),.8,.1); splat(T('S05',.08),.7); cut('flop',1.76,.45,T('S05',3.72),.5,.1,.8)
for i in range(4): cut('pop',1.9 if i%2 else 2.3,.12,T('S06',.62+.24*i),.0); put(fx,fade(filt(rng.normal(size=int(.05*SR)),120,900),.001,.03),T('S06',.62+.24*i),.35,-.1)
breath('S06',1.42,.6); spew('S06',2.05,.5,2.22,6,1.,1.,-.2); cut('flop',1.76,.45,T('S06',3.1),.6,-.3)
cut('flop',1.76,.45,T('S07',3.45),.6,-.4,.9); breath('S08',1.35,.55); spew('S08',1.95,.5,2.15,6,1.,1.,-.35)
cut('rustle',.8,.5,T('S09',.1),.25); 
for i in range(5): cut('whoosh',.75,.35,T('S09',2.75+.45*i),.22,(-.3,.3)[i%2],.9,.12)
cut('sigh',.5,2.2,T('S11',.25),.42,0,.72,.6); splat(T('S11',2.02),.35,0,1.2); cut('flop',1.76,.5,T('S11',2.42),1.1,.05)
cut('rustle',.8,.6,T('S12',.35),.25,.3); breath('S13',.02,.5,1.1); spew('S13',.4,1.5,.95,7,.35,.9,.3); splat(T('S13',2.52),.6,.2,1.1); cut('flop',1.76,.45,T('S13',2.50),1.,.2)
cut('crunch',1.38,.5,T('S14',.42),.42,.1,.9); cut('gulp',.6,.5,T('S14',2.70),.30,.1)
for i in range(4): cut('coins',2.42+.18*i,.30,T('S14',4.50+.07*i),.9,-.35,1.05,.1)
breath('S15',1.42,.45); spew('S15',2.0,.5,2.18,5,1.,.8,.15); cut('crunch',1.38,.4,T('S15',.95),.18,-.6,.9); cut('gulp',.6,.4,T('S15',3.0),.12,-.6)
put(fx,fade(filt(rng.normal(size=int(.5*SR)),600,3000),.1,.2),T('S16',.45),.05); cut('coins',.38,.35,T('S16',1.52),1.1,.1,1.1); cut('pop',5.05,.12,T('S16',1.66),.6,.1,.6)
n=int(1.75*SR); t=np.arange(n)/SR; w=filt(rng.normal(size=n),70,700)*(1-np.exp(-t*2))*(.65+.35*np.sin(2*np.pi*np.cumsum(.5+.8*np.minimum(1,t))/SR)); put(fx,fade(w,.05,.2),T('S16',1.72),.30,.1); put(fx,fade(np.sin(2*np.pi*np.cumsum(60+60*(1-np.exp(-t*2)))/SR),.1,.3),T('S16',1.72),.10,.1)
breath('S18',2.30,.75,.9); spew('S18',2.75,1.15,2.95,9,.8,1.1); cut('flop',1.76,.6,T('S18',3.62),1.3,0,.7,.2)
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
tune(T('S01',0),T('S04',.42),1.,1.,0,True); stop(T('S04',.42)); pad(T('S04',.55),2.0,(36,48,55,60,64,67),.045)
tune(T('S06',0),T('S06',2.03),1.,0,2,True); stop(T('S06',2.03)); tune(T('S08',0),T('S08',1.93),1.,0,0,True); stop(T('S08',1.93))
tune(T('S09',0),T('S10',5.1),1.05,1.,0,True,.2)
for i,(m,d) in enumerate(((60,.8),(59,.8),(57,.8),(53,2.4))): put(mu,ep(m,d+.4)+.7*ep(m-9,d+.4),T('S11',.3+.62*i),.17)
pad(T('S12',.4),2.9,(55,62,67,71),.022); pad(T('S13',.05),2.4,(43,55,59,62,65,67),.040); 
for i,m in enumerate((72,76,79,84,88)): put(mu,vib(m,1.4),T('S13',2.50+.05*i),.11,.2)
tune(T('S14',.35),T('S18',0),.55,1.,0,False,.15)
for i,m in enumerate((64,67,71,74)): put(mu,ep(m,2.2),T('S18',.45+.03*i),.13)
for m in(36,48,55,64,67,71,74): put(mu,ep(m,1.0),T('S18',3.62),.0)
def room(x,d=.4,w=.12): n=int(d*SR); r=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
duck=np.convolve(np.abs(vo[:,0]+vo[:,1])>.02,np.ones(6000)/6000,'same')[:,None]
out=room(fx,.4,.16)*.60*(1-.35*duck)+room(mu,.3,.10)*.75*(1-.45*duck)+room(vo,.35,.10); out=np.tanh(out*1.1); out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]],input=out.astype(np.float32).tobytes(),check=True); print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('fx',fx*.6),('music',mu*.75))))
