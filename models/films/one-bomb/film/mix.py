"""mix.py OUT.wav : ONE BOMB soundtrack. The song (out/song.npz), the spoken lines, and everything else is made here: band, fire, fuse, boom."""
import sys,os,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS,START,TOTAL
SRC=os.path.expanduser('~/w/') if os.path.exists(os.path.expanduser('~/w/vo')) else H+'/'
SR=44100; END=2.8; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t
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
    if n not in S: a=load(('' if 0 else 'sfx/')+n); S[n]=a/(abs(a).max()+1e-9)
    return S[n]
def cut(n,s,d,t,g,pan=0.,r=1.,o=.06,b=None): a=sfx(n)[int(s*SR):int((s+d)*SR)]; put(fx if b is None else b,fade(speed(a,r) if r!=1 else a,.004,min(o,d/3)),t,g,pan)
_E=END; from beats import *; END=_E
S0=START['S05']; at_=lambda b:S0+b*BT; STOP=at_(END_:=127)
VG=dict(c1=.95,b1=.9,e1=.95,e2=.95,f1=1.15,f2=1.1,f3=.95,o1=1.,t1=1.4,t2=1.1,k3=1.,n1=1.05)
for s in SHOTS:
    for n,t in s.get('vo',[]):
        if n.endswith('_song'): continue
        a=load('vo/'+n); 
        if n=='f3': a=a[:int(1.16*SR)]
        a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*(.17 if n!='m5' else .075); put(vo,fade(a,.005,.05),T(s['id'],t),VG.get(n,1.),0)
Z=np.load(H+'/../out/song.npz' if os.path.exists(H+'/../out/song.npz') else H+'/song.npz'); sg=np.zeros((N,2))
def up(v): return np.interp(np.arange(0,len(v)-1,24000/SR),np.arange(len(v)),v.astype(float))
v=up(Z['m']); v=v[:int(END_*BT*SR)]; v=fade(v,.002,.012); i2=int((C2*BT-.1)*SR); v[i2:]*=1.22; put(sg,v,S0,1.30)
for w,p in(('k',-.5),('n',.35),('b',.6),('r',-.25)): put(sg,up(Z[w]),S0,.42,p)


noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
# ---- fire everywhere, until the boom
def crackle(d,seed,dens=26,lo=90,hi=700):
    r=np.random.default_rng(seed); n=int(d*SR); w=r.normal(size=n); X_=np.fft.rfft(w); q=np.fft.rfftfreq(n,1/SR); y=np.fft.irfft(X_*np.exp(-(np.log((q+1)/210)/.95)**2),n); y/=y.std(); m=np.interp(np.arange(n),np.arange(0,n+2205,2205),1+.35*r.normal(size=len(np.arange(0,n+2205,2205)))); y=y*np.clip(m,.3,2)*.10
    for k in range(int(d*dens)): i=r.integers(0,n-900); l=r.integers(60,700); y[i:i+l]+=r.normal(size=l)*np.exp(-np.arange(l)/(l/5))*r.uniform(.05,.42)**1.5
    return y
tb=T('S26',.5); fire=np.stack([crackle(tb,1),crackle(tb,2)],1); e=np.ones(len(fire)); e[int(S0*SR):int(at_(64)*SR)]=.42; e[int(at_(64)*SR):int(at_(96)*SR)]=.75; e[int(at_(96)*SR):int(STOP*SR)]=.42; e[int(STOP*SR):]=.55; e=np.convolve(np.pad(e,2000,'edge'),np.ones(4001)/4001,'valid'); fx[:len(fire)]+=fire*e[:,None]*.95
def fuse(a,b,g,sd=3):
    n=int((b-a)*SR); r=np.random.default_rng(sd); y=filt(r.normal(size=n),3200,12000)*.5*(1+.5*np.interp(np.arange(n),np.arange(0,n+900,900),r.normal(size=len(np.arange(0,n+900,900)))))
    for k in range(int((b-a)*38)): i=r.integers(0,max(1,n-300)); y[i:i+200]+=r.normal(size=200)[:n-i]*np.exp(-np.arange(200)/40)*r.uniform(.3,1.2)
    put(fx,fade(y,.02,.01),a,g)
tl=T('S15',1.05); fuse(tl,at_(96),.20); fuse(at_(96),STOP,.05); fuse(STOP,T('S25',0),.17,5); fuse(T('S25',0),tb,.26,6)
put(fx,fade(filt(noise(.5),2500,11000)*np.exp(-X(.5)*6),.002,.1),tl,.55)
def sweep(t,f0,f1,d,g): x=X(d); put(mu,fade(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(x/d))/SR)*(1-x/d)**.5,.01,.05),t,g)
def groan(t,d,g=.5,f=62): x=X(d); w=np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(x*5)))/SR); put(fx,fade(np.tanh(3*w+.8*filt(noise(d),60,500))*np.exp(-x*1.5),.03,.2),t,g*.35)
def thud(t,g=.6,f=70): x=X(.3); put(fx,fade(np.sin(2*np.pi*np.cumsum(f*.6+f*np.exp(-x*30))/SR)*np.exp(-x*14)+.3*filt(noise(.3),80,900)*np.exp(-x*30),.001,.05),t,g)
def shutter(t,d=.35,g=.25):
    for q in np.arange(0,d,.022): put(fx,fade(filt(noise(.03),700,6000)*np.exp(-X(.03)*110),.001,.005),t+q,g)
groan(T('S08',2.0),.8,.7); shutter(T('S08',2.36),.25); shutter(T('S08',3.12),.18); shutter(T('S09',2.95),.3); shutter(T('S19',.02),.4,.3); thud(T('S19',.45),.5,55)
for q in(0,.24): thud(T('S06',2.06)+q,.35,150)
def runs_(sh,p=.36):
    n=int(next(s['s'] for s in SHOTS if s['id']==sh)/p)
    for k in range(n): thud(T(sh,.1+k*p),.13,95)
for q in('S05','S09','S10','S18','S19'): runs_(q,5/24*1.5)
for k in range(9): thud(T('S20',.05+k*.28),.12,95)
for q in('S06','S07','S12'): [thud(T(q,k*BT),.12,80) for k in range(8)]
thud(T('S24',2.75),1.1,60); [put(fx,fade(filt(noise(.05),1500,8000)*np.exp(-X(.05)*60),.002,.01),T('S24',3.25+.13*k),.16) for k in range(7)]
for q in range(6): put(fx,fade(filt(noise(.09),2500,10000)*np.exp(-X(.09)*25),.004,.03),T('S25',.55+.05*q),.22)
# BOOM
d=3.2; x=X(d); r_=np.random.default_rng(8); y=1.6*np.sin(2*np.pi*np.cumsum(30+75*np.exp(-x*5))/SR)*np.exp(-x*1.5)+1.3*filt(r_.normal(size=len(x)),30,1400)*np.exp(-x*2.2)+.9*filt(r_.normal(size=len(x)),300,9000)*np.exp(-x*7); put(fx,np.tanh(fade(y,.001,.8)*1.5),tb,1.)
for k in range(9): q=.12+.17*k; dd=1.2; xx=X(dd); put(fx,np.tanh(fade(1.2*np.sin(2*np.pi*np.cumsum(34+60*np.exp(-xx*9))/SR)*np.exp(-xx*4)+filt(noise(dd),60,2200)*np.exp(-xx*5),.001,.2)),tb+q,.55*(1-k*.07),(-1)**k*.4)
for k in range(26): put(fx,fade(filt(noise(.12),400,4000)*np.exp(-X(.12)*45),.001,.02),tb+1.2+r_.uniform(0,2.8),r_.uniform(.05,.25),r_.uniform(-.7,.7))
# afterwards: wind and one hinge
w0,w1=T('S26',2.2),TOTAL; n=int((w1-w0)*SR); y=filt(noise(w1-w0),150,650); y=y*(1+.6*np.sin(np.arange(n)/SR*1.1)); put(fx,fade(y,1.,.2),w0,.13)
for q,f in((3.45,900),(3.50,1300)): put(fx,fade(np.sin(2*np.pi*f*X(.05))*np.exp(-X(.05)*90)+.6*filt(noise(.05),900,6000)*np.exp(-X(.05)*120),.0005,.01),T('S27',q),.8)
x=X(.45); put(fx,fade(np.sign(np.sin(2*np.pi*np.cumsum(420+160*np.sin(x*9))/SR))*np.exp(-x*3)*filt(noise(.45),50,40),.02,.1),T('S29',.4),.0)
for q in(1.12,1.42): put(fx,fade(filt(noise(.05),600,5000)*np.exp(-X(.05)*80),.001,.01),T('S29',q),.5)
# ---- the music
hz=lambda m:440*2**((m-69)/12)
def pno(m,d,g=1.): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.4+.9*k))/k**1.25 for k in range(1,8)),.003,.08)*g
def uke(m,d=.35): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3.*k))/k**.9 for k in range(1,9)),.002,.05)
def glk(m,d=1.1): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*20))*np.exp(-t*4.5),.001,.1)
def whi(m,d): t=X(d); f=hz(m)*(1-.03*np.exp(-t*40)); return fade(np.sin(2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*5)))/SR)+.05*filt(noise(d),1500,5000),.03,.06)
def bs(m,d): t=X(d); f=hz(m); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*3.),.005,.06)
def pizz(m,d=.45): t=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(8+4*k))/k**.8 for k in range(1,10))+.25*filt(noise(d),200,1800)*np.exp(-t*90),.002,.05)
def clar(m,d): t=X(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(p)+.45*np.sin(3*p)+.22*np.sin(5*p)+.08*np.sin(7*p),.02,.05)*.6
def strg(m,d,g=1.,a=.12):
    t=X(d); o=0
    for dt in(-.06,.0,.07): f=hz(m+dt); p=2*np.pi*np.cumsum(f*(1+.005*np.sin(2*np.pi*(5.3+dt*4)*t+dt*20)))/SR; o=o+sum(np.sin(k*p+k*dt*30)/k**1.35 for k in range(1,9))
    return fade(o/3,min(a,d/3),min(.18,d/3))*g
def choir(m,d,a=.25,o=.5):
    """a small choir singing aah"""
    t=X(d); y=0
    for i in range(6): f=hz(m+rng.normal(0,.09))*(1+.007*np.sin(2*np.pi*rng.uniform(4.6,6.2)*t+rng.uniform(0,6))); p=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6); y=y+sum(np.sin(k*p)/k for k in range(1,int(min(24,5200/hz(m)))+1))
    Y=np.fft.rfft(y); q=np.fft.rfftfreq(len(y),1/SR); H_=np.exp(-((q-760)/210)**2)+.55*np.exp(-((q-1180)/230)**2)+.25*np.exp(-((q-2700)/420)**2)+.35*np.exp(-(q/420)**2); y=np.fft.irfft(Y*H_,len(y)); y=y/(np.sqrt((y**2).mean())+1e-9)*.35; return fade(y,min(a,d/3),min(o,d/3))
def ad(o,a,t,g,p=0.):
    i=int(t*SR); a=a[:max(0,len(o)-i)]; o[i:i+len(a),0]+=a*g*(1-max(0,p)); o[i:i+len(a),1]+=a*g*(1+min(0,p))
def bake(a,b,o,fin=.01,fo=.04):
    m,n=int(fo*SR),int(fin*SR); o=o[:int((b-a)*SR)].copy(); o[-m:]*=np.linspace(1,0,m)[:,None]; o[:n]*=np.linspace(0,1,n)[:,None]; i=int(a*SR); o=o[:N-i]; mu[i:i+len(o)]+=o
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
def snare(d=.12): return fade(filt(noise(d),900,8000)*np.exp(-X(d)*32),.001,.03)
def hit(t,ns,g=.07,d=1.2): [put(mu,strg(m,d,1.,.01),t,g) for m in ns]; [put(mu,brass(m,min(d,.8)),t,g*1.2) for m in ns[:3]]
def bell(t,m=50,g=.12): x=X(2.2); put(mu,fade(sum(np.sin(2*np.pi*hz(m)*r*x)*np.exp(-x*(1.2+r))/(1+i) for i,r in enumerate((1,2.02,2.74,4.1,5.4))),.002,.3),t,g)
# ---- the band: tuba and plucks at 144, a clarinet that answers in the gaps
def tuba(m,d): t=X(d); f=hz(m); p=2*np.pi*np.cumsum(f*(1+.03*np.exp(-t*30)))/SR; return fade(sum(np.sin(k*p)/k**1.4 for k in range(1,7))*np.exp(-t*3.2),.008,.05)*.6
def kick(): x=X(.14); return fade(np.sin(2*np.pi*np.cumsum(50+90*np.exp(-x*40))/SR)*np.exp(-x*20),.001,.03)
SCALE=(57,59,60,62,64,65,68,69,71,72,74,76,77,80,81)
def part(b0,ch,up=0,g=1.,full=0,end=None):
    """bars of four beats, chords one a bar"""
    end=end or b0+4*len(ch)
    for k,(r,c) in enumerate(ch):
        for q in range(4):
            b=b0+4*k+q
            if b>=end: continue
            put(mu,tuba((r if q%2==0 else (r-5 if r>40 else r+7))-12+12*(r<38)+up,.30),at_(b),.40*g); put(mu,kick(),at_(b),.42*g if q%2==0 else .2*g)
            [put(mu,pizz(m+up,.22),at_(b+.5)+.004*j,.12*g,.3) for j,m in enumerate(c)]; put(mu,snare(),at_(b+.5),.13*g,-.25)
            if full: [put(mu,brass(m+up,.13),at_(b+.5),.06*g,.35) for m in c]; put(mu,glk(c[q%3]+24+up,.4),at_(b),.03*g,.3); put(mu,snare(),at_(b+.75),.06*g,-.25)
        if full:
            for m in c: put(mu,strg(m+up,4*BT*.98 if b0+4*k+4<=end else (end-b0-4*k)*BT,1.,.05),at_(b0+4*k),.028*g)
def lick(b,ns,g=.14,step=.5,up=0): [put(mu,clar(m+up,step*BT*.8),at_(b+i*step),g,-.2) or put(mu,glk(m+12+up,.3),at_(b+i*step),.03,.3) for i,m in enumerate(ns) if m]
# four beats of count-in under the yelling
for i in range(4): put(mu,snare(.1),at_(-4+i),.16+.05*i,-.2)
for i in range(4): put(mu,snare(.1),at_(-1+i*.25),.14,-.2)
[put(mu,brass(m,.18),at_(-.5),.16) for m in(40,52,56,59)]
part(V1,CH_V,0,.80); part(C1,CH_C,0,.95,1); part(C2,CH_C,UP,1.0,1,127)
lick(4.75,(64,65,64,62,60),.10); lick(12.5,(69,68,69,71,72,71),.09); lick(21.5,(77,76,74,72,71),.15); lick(29,(71,72,74,76,80,81),.12)
lick(54.5,(76,74,72),.13); lick(118.5,(76,74,72),.13,.5,2)
for i in range(8): put(mu,snare(.1),at_(62+i*.25),.05+.02*i,-.2)
# the band waits: bare plucks on tiptoe, one note at a time
for k in range(8):
    b=BRK+4*k; r=(45,45,41,40,45,38,40,40)[k]
    for q,m in((0,r),(1,r+7),(2,r+3 if k not in(3,6,7) else r+4),(3,r+7)): put(mu,pizz(m,.4),at_(b+q),.24)
    if k in(0,1,3): lick(b+3,(76,75),.05)
for i in range(16): [put(mu,strg(m,.11,1.,.02),at_(BRK+20+i*.75),.004+.0016*i) for m in(52,53,59)]     # the ember: strings hold their breath
[put(mu,strg(m,.9,1.,.01),T('S16',.52),.05) for m in(76,77,82,83)]
for i in range(12): put(mu,snare(.1),at_(BRK+29+i*.25),.05+.022*i,-.2)
# the very last thing: two notes, after the sign
pass
i=int(STOP*SR); mu[i-int(.012*SR):i]*=np.linspace(1,0,int(.012*SR))[:,None]; mu[i:]=0
# end card: the band again, for one bar
for k_,(q,ns) in enumerate(((0,(45,57,60,64)),(.5,(45,57,60,64)),(1,(52,56,59,64)),(2,(45,57,64,69)))):
    t_=TOTAL+.06+q*BT; [put(mu,brass(x_,.16 if k_<3 else .9),t_,.15) for x_ in ns]; put(mu,tuba(ns[0]-12 if k_<3 else 33,.3 if k_<3 else .9),t_,.5); put(mu,snare(.1),t_,.18); put(mu,glk(ns[-1]+12,.5),t_,.06)
def room(x,d=.4,w=.12): n=int(d*SR); r=np.random.default_rng(4).normal(size=(n,2))*np.exp(-np.arange(n)/SR*12)[:,None]; r/=np.sqrt((r**2).sum(0)); L=len(x)+n; return x+w*np.stack([np.fft.irfft(np.fft.rfft(x[:,k],L)*np.fft.rfft(r[:,k],L),L)[:len(x)] for k in(0,1)],1)
sm=lambda a,th: np.convolve(np.abs(a).sum(1)>th,np.ones(5000)/5000,'same')[:,None]
dv=sm(vo,.02); ds=sm(sg,.01)
mus=room(mu,.3,.10); cutm=int(STOP*SR); mus[cutm:cutm+int(.28*SR)]*=np.exp(-np.arange(int(.28*SR))/SR*22)[:,None]
out=room(fx,.4,.12)*.55*(1-.45*dv)+mus*.52*(1-.68*dv)*(1-.22*ds)+room(sg,.3,.10)*1.15*(1-.62*dv)+room(vo,.35,.09)*1.05
q=out[:int(tb*SR)]; out=np.tanh(out*1.15); out[-int(.2*SR):]*=np.linspace(1,0,int(.2*SR))[:,None]
import re
def ff(af,o): return subprocess.run(['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',af]+o,input=out.astype(np.float32).tobytes(),capture_output=True,check=True).stderr.decode()
C_='acompressor=threshold=-20dB:ratio=2.5:attack=6:release=120:makeup=2'; g=0.
for _ in range(3): lim=f'{C_},volume={g:.2f}dB,alimiter=limit=.82:attack=2:release=60:level=false'; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',ff(lim+',ebur128',['-f','null','-']))[-1]); g+=-14-I
ff(f'{C_},volume={g:.2f}dB,alimiter=limit=.82:attack=2:release=60:level=false',['-ar','48000',sys.argv[1]]); print('gain',round(g,1),I)
print('ok',len(out)/SR)
for s in SHOTS: a,b=(int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR)); print(s['id'],*(f'{n} {20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-6):.0f}' for n,x in(('voice',vo),('song',sg*1.15),('fx',fx*.55),('music',mu*.52))))
