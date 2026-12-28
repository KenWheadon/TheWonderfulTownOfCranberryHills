"""mix.py OUT.wav : MOOD LIGHTING soundtrack. The voices are recorded; every effect and all the music are made here."""
import sys,os,re,subprocess,numpy as np, bpy
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from shots import SHOTS
from edit import TOTAL,START
from lips import TEXT
SRC='~/w/'; SR=44100; END=3.0; N=int((TOTAL+END)*SR); rng=np.random.default_rng(3); T=lambda s,t:START[s]+t; D={s['id']:s['s'] for s in SHOTS}
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{SRC}{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
fx,mu,vo,amb=(np.zeros((N,2)) for _ in range(4))
def put(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR)); a=a[-i:] if i<0 else a; i=max(i,0); a=a[:max(0,N-i)]*g; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
def fade(a,i=.004,o=.05): a=a.copy(); n,m=max(1,int(i*SR)),max(1,int(o*SR)); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def filt(a,lo=0,hi=20000): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X/(1+(q/hi)**4)*(1-1/(1+(q/max(lo,1))**4)),len(a))
def band(a,f,w): X=np.fft.rfft(a); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*np.exp(-((q-f)/w)**2),len(a))
def speed(a,r): return np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
noise=lambda d:rng.normal(size=int(d*SR)); X=lambda d:np.arange(int(d*SR))/SR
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
# sneaking about: plucked strings and a clarinet
E=60/112.; SB=[(38,45),(38,44),(36,43),(33,40)]; SM=[(0,62),(.5,65),(1,69),(1.5,68),(2,69),(3,65),(4,62),(4.5,64),(5,65),(5.5,64),(6,61),(8,60),(8.5,64),(9,67),(9.5,66),(10,67),(11,64),(12,57),(12.5,61),(13,64),(13.5,67),(14,70),(15,69)]
def sneak(a,b,g=1.,start=0,up=0,fo=.06):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*E))+1):
        t=k*4*E; r,f=SB[(k+start)%4]
        for q,m in((0,r),(1,f),(2,r),(3,f)): ad(o,pizz(m+up+12*0,.6),t+q*E,.42)
        for q in(1.5,3.5): ad(o,pizz(r+24+up,.3),t+q*E,.12,.3); ad(o,pizz(r+27+up,.3),t+q*E,.12,.3)
    for k in range(int(L/(16*E))+2):
        for q,m in SM:
            u=(16*k+q-4*start)*E
            if 0<=u<L: ad(o,clar(m+up,E*.38),u,.10,-.2); ad(o,pizz(m+12+up,.3),u,.05,.2)
    bake(a,b,o*g,.01,fo)
def stop(t): x=X(.3); put(mu,fade(filt(noise(.3),700,5000)*np.abs(np.sin(2*np.pi*(6*x+9*x*x)))*np.exp(-x*5)+.6*np.sin(2*np.pi*np.cumsum(620*np.exp(-x*7)+60)/SR),.002,.08),t,.20)
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
# the march of the brave: brass and a snare drum, in B flat
Q_=60/132.; MC=[(46,(58,62,65)),(46,(58,62,65)),(51,(58,63,67)),(53,(57,60,65)),(46,(58,62,65)),(43,(58,62,67)),(48,(58,60,63)),(53,(57,63,65))]
MM=[(0,65,.75),(.75,65,.25),(1,70,1.5),(2.5,72,.5),(3,74,1),(4,70,1),(5,65,.75),(5.75,65,.25),(6,70,1),(7,74,1),(8,75,1.5),(9.5,74,.5),(10,72,1),(11,70,1),(12,72,2.),(14,65,1),(15,65,.5),(15.5,65,.5),(16,74,1.5),(17.5,75,.5),(18,77,1.5),(19.5,74,.5),(20,70,1.),(21,74,1),(22,79,1.5),(23.5,77,.5),(24,75,1),(25,72,1),(26,70,1),(27,72,1),(28,70,.75),(28.75,72,.25),(29,72,1),(30,69,1),(31,65,1)]
def snare(d=.12): return fade(filt(noise(d),900,8000)*np.exp(-X(d)*32),.001,.03)
def march(a,b,g=1.,start=0,up=0,fo=.04):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(4*Q_))+1):
        r,c=MC[(k+start)%8]; t=k*4*Q_
        for q in(0,1,2,3): ad(o,brass((r if q%2==0 else r-5)+up-12*(r>50),.3),t+q*Q_,.30); ad(o,fade(np.sin(2*np.pi*np.cumsum(50+60*np.exp(-X(.2)*30))/SR)*np.exp(-X(.2)*16),.001,.02),t+q*Q_,.5 if q%2==0 else .2)
        for q in(1,2.5,3): [ad(o,brass(m+up,.16),t+q*Q_,.09,.3) for m in c]
        for q in(0,1,1.5,1.75,2,3,3.25,3.5,3.75): ad(o,snare(),t+q*Q_,.16 if q in(1,3) else .09,-.3)
    for q,m,d in MM:
        u=(q-4*start)*Q_
        if 0<=u<L: ad(o,brass(m+up,d*Q_*.92),u,.26,-.1); ad(o,brass(m+up-12,d*Q_*.92),u,.10,.1); ad(o,strg(m+12+up,d*Q_*.95,1.,.03),u,.05,.2)
    bake(a,b,o*g,.005,fo)
# ---- disco: four on the floor, octave bass, chopped guitar, strings, brass. Every accident lifts it a semitone
Q=60/126.; PR=[(45,(60,64,67,69)),(45,(60,64,67,69)),(50,(60,65,69,72)),(43,(59,62,67,71))]
HK=[(0,69,.5),(.5,69,.5),(1,72,.5),(1.5,76,1.),(4,69,.5),(4.5,69,.5),(5,72,.5),(5.5,74,1.),(8,76,.5),(8.5,74,.5),(9,72,.5),(9.5,69,1.5),(12,67,.5),(12.5,69,.5),(13,71,.5),(13.5,74,1.5)]
kick=fade(np.sin(2*np.pi*np.cumsum(48+130*np.exp(-X(.22)*38))/SR)*np.exp(-X(.22)*13),.001,.03); hato=fade(filt(noise(.16),7000,16000)*np.exp(-X(.16)*18),.001,.03); hatc=fade(filt(noise(.04),8000,16000)*np.exp(-X(.04)*90),.001,.01)
clap=fade(filt(noise(.2),900,5000)*(np.exp(-X(.2)*22)+.8*np.exp(-((X(.2)-.012)/.004)**2)),.001,.05)
def fbass(m,d): t=X(d); p=2*np.pi*hz(m)*t; return fade(sum(np.sin(k*p)/k*np.exp(-t*(3+2.6*k)) for k in range(1,9)),.003,.02)
def chick(c,d=.09): t=X(d); return fade(band(sum(np.sign(np.sin(2*np.pi*hz(m)*t+m)) for m in c)*np.exp(-t*30),1700,900)*2.2,.001,.02)
def disco(a,b,up=0,g=1.,lead=1.,fin=.004,fo=.03,lpf=None):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for i in range(int(np.ceil(a/Q*4-1e-6)),int(b/Q*4)+1):
        t=i*Q/4-a; s16=i%16; r,c=PR[(i//16)%4]
        if i%4==0: ad(o,kick,t,.62)
        if i%8==4: ad(o,clap,t,.20,.1)
        ad(o,hato if i%4==2 else hatc,t,.13 if i%4==2 else .06,-.25)
        if i%2==0: ad(o,fbass(r+up-12+(12 if i%4==2 else 0)+(0 if s16<14 else -2),.20),t,.40)
        if s16 in(1,3,6,7,9,11,14): ad(o,chick([m+up for m in c[:3]]),t,.09,.45)
        if s16==0: [ad(o,strg(m+up+12,4*Q*.96,1.,.10),t,.030,(-.5,-.1,.2,.5)[j]) for j,m in enumerate(c)]
    for i in range(int(a/Q/16)-1,int(b/Q/16)+2):
        for q,m,d in HK:
            t=(16*i+q)*Q-a
            if -.02<=t<L and lead: t=max(0,t); ad(o,brass(m+up,d*Q*.9),t,.15*lead,-.15); ad(o,brass(m+up-5,d*Q*.9),t,.06*lead,.3); ad(o,strg(m+up+12,d*Q*.9,1.,.02),t,.05*lead,.3)
    if lpf: o=np.stack([filt(o[:,0],0,lpf),filt(o[:,1],0,lpf)],1)
    bake(a,b,o*g,fin,fo)
# a breakfast commercial that turns into a chase. Each time he loses a pancake the chase goes up a step
G_=60/172.; GC=[(45,(57,60,64)),(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(40,(56,59,62)),(45,(57,60,64))]
GM=[76,75,76,75,76,71,74,72,69,0,60,64,69,71,0,0, 76,77,76,75,76,72,69,72,71,0,64,68,71,74,72,71, 74,73,74,77,81,77,74,69,72,71,72,76,81,76,72,69, 71,72,74,76,77,76,74,71,69,72,76,81,69,0,69,0]
def brass(m,d): t=X(d); f=hz(m); p=2*np.pi*f*t; e=np.minimum(1,t*60); return fade(sum(np.sin(k*p)/k*np.exp(-(k-1)*(.12+.9*np.exp(-t*25))) for k in range(1,12))*e,.006,.04)*.5
def galop(a,b,g=1.,up=0,start=0,fo=.03):
    L=b-a; o=np.zeros((int(L*SR)+SR,2))
    for k in range(int(L/(2*G_))+1):
        r,c=GC[(k+start)%8]; t=2*G_*k
        for q,m in((0,r),(1,r+7 if k%2 else r-5)): ad(o,brass(m-0+up,.16),t+q*G_,.34)
        for q in(.5,1.5): [ad(o,pizz(m+up,.2),t+q*G_,.13,.3) for m in c]; ad(o,fade(filt(noise(.05),1800,9000)*np.exp(-X(.05)*60),.001,.02),t+q*G_,.16,-.3)
        ad(o,fade(np.sin(2*np.pi*np.cumsum(55+80*np.exp(-X(.12)*40))/SR)*np.exp(-X(.12)*25),.001,.02),t,.5)
    for k in range(int(L/(G_/2))+1):
        m=GM[(k+start*4)%64]
        if m: ad(o,clar(m+up,G_*.42),k*G_/2,.17,-.15); ad(o,glk(m+12+up,.25),k*G_/2,.035,.3)
    bake(a,b,o*g,.005,fo)
# ================================================================ the recut: quiet, then BANG
from edit import EDL,START as ES,TOTAL as ET
BY={x['c']:x for x in EDL}; VO={n:(s['id'],t) for s in SHOTS for n,t in s.get('vo',[])}
def C(c,t=0): return max(0.,ES[c]+t-BY[c]['a'])
exec(open(H+'/score_lib.py').read(),globals())
T=lambda c,t: C(c,t)
def F(a,c,t,g=1.,pan=0.): put(fx,a,C(c,t),g,pan)
LINES=[]
for x in EDL:
    for s in SHOTS:
        if s['id']!=x['s']: continue
        for n,t in s.get('vo',[]):
            if x['a']-.05<=t<x['a']+x['len']-.1:
                a=voice(load('vo/'+n)); a=a/np.sqrt(np.mean(a[abs(a)>.03]**2))*.17; put(vo,fade(a,.005,.05),C(x['c'],t),1.,0); LINES.append((n,x['c'],t-x['a'],len(a)/SR,x['len']))
def boom(c,t,g=1.): pass
def rise(c,t,d=.4,g=.3): pass
def dun(c,t,ns,d=.55,g=.11): [put(mu,brass(m,d),C(c,t),g) for m in ns]
# rooms and streets
def bedc(c0,c1,a,g): d=ES[c1]+BY[c1]['len']-ES[c0]; put(amb,fade(a(d),.03,.03),ES[c0],g)
bedc('book','dark',room_,.5); bedc('ask','matches',street,.4); bedc('hotel','snail',night_,.55); bedc('match','chapter',room_,.45)
# home: one small quiet piano, and nothing else
lounge(C('book',.95),C('out',1.0),.55,.0,.8,0,0,.0,.03,.03); sting('out',1.1,(57,56,55,50),.26,.22)
dun('dark',2.35,(46,53,58),.5,.05)
# the street: a bouncing walk that stops dead at the click
disco(C('ask',1.1),C('lighter',.45),0,.75,1.,.004,.02); stop(C('lighter',.4)); click('lighter',1.38,.4,3100); click('lighter',1.55,.3,1900); rise('click',.3,.55,.35)
boom('click',.3,1.0); F(fade(crackle(2.3,30,3),.02,.5),'click',.35,.6); dun('click',.34,(45,51,57),.7)
F(fade(crackle(1.8,12,5),.01,.3),'noamb',.1,.3); sting('noamb',1.75,(52,45),.3,.16)
sneak(C('torchQ',1.8),C('fwoosh',0),.8); roar_=roar; roar=lambda *a,**k:roar_(*a,**k)*.45
tor=lambda d:(loopn(d,500,7000,7)*.13+loopn(d,90,500,8)*.13)
F(fade(tor(4.0),.05,.02),'torchQ',1.82,.3,.2)
rise('fwoosh',.28,.3,.4); boom('fwoosh',.28,1.1); F(fade(roar(2.0,9),.02,1.0),'fwoosh',.3,.9); whoop('fwoosh',.35,.3); step('fwoosh',1.15,.3); boom('fwoosh',1.18,.35); dun('fwoosh',.3,(46,52,58),.8)
# the fire department: a march that speeds up and goes off
march(C('anything',.3),C('anything',2.9),.55,0,0,.02); rise('anything',2.95,.5,.3); boom('anything',2.98,.8); F(fade(roar(1.0,11),.03,.2),'anything',2.95,.9)
march(C('street',0),C('street',3.4),.85,4,2,.02)
for t,g in((.05,.8),(.3,1.1),(.55,.8),(.8,1.0)): boom('street',t,g)
F(fade(roar(3.4,12),.05,.3),'street',0,.9); F(fade(crackle(3.4,40,2),.02,.2),'street',0,.8)
F(fade(roar(1.0,13),.06,.2),'kevin',.95,1.0,.1); boom('kevin',1.18,.9); F(fade(crackle(2.45,26,4),.02,.02),'kevin',0,.3); F(fade(crackle(1.95,22,4),.02,.02),'thanks',2.45,.5); [put(mu,glk(m,1.0),C('thanks',3.55+.08*i),.09,.2) for i,m in enumerate((83,87,90,95))]
F(fade(crackle(3.9,8,5),.02,.05),'need',.45,.22); sting('need',.5,(57,56,52),.2,.3)
F(fade(crackle(5.3,16,6),.02,.02),'matches',.9,.30,.35)          # the chief: nothing but the fire
dun('matches',5.12,(45,51,57),.3,.05)
# night and the hotel
[put(mu,pno(m,1.6),C('hotel',1.2+q),.14) for q,m in((0,72),(.3,71),(.6,69),(1.2,64))]; click('hotel',1.3,.12,4200)
[put(mu,choir(m,3.3,.3,.3),C('bowl',1.2),g_) for m,g_ in zip((57,64,69,73,76),(.085,.085,.08,.07,.06))]; [put(mu,glk(m,1.2),C('bowl',1.35+.12*i),.07,.4-.1*i) for i,m in enumerate((81,85,88,93,97,100))]; croak('books',2.45,.3); ding('guests',.28,.18)
muzak(C('guests',.25),C('grab',1.2),.6); sneak(C('grab',1.2),C('grab',3.4),.85,0,0,.02); jingle_('grab',1.05,.13,7,.2); F(fade(filt(noise(.12),1500,6000)*np.exp(-X(.12)*30),.002,.03),'grab',1.76,.4,-.2); shim('grab',2.6,.06,14)
click('police',.82,.35,900)
# THE CHASE
dun('police',4.22,(50,57,62),.2,.13); boom('police',4.22,.7)
galop(C('run',0),C('run',0)+BY['run']['len'],.95,0,0); galop(C('behind',0),C('behind',0)+BY['behind']['len'],.95,2,2); galop(C('fire',0),C('fire',0)+BY['fire']['len'],.95,4,4); galop(C('snail',.1),C('snail',.1)+BY['snail']['len'],1.0,5,6,.01)
def siren_(c,t,d,g): u=X(d); F(fade(filt(np.tanh(2.0*swp(760+340*np.sin(2*pi*1.7*u),d)),200,4000),.05,.05),c,t,g,.3)
siren_('behind',0,BY['behind']['len'],.10); siren_('fire',0,BY['fire']['len'],.06); siren_('snail',.1,BY['snail']['len'],.05)
for c,a,d,p in[(c_,a_,BY[c_]['len'],p_) for c_,a_,p_ in(('run',0,.17),('behind',0,.17),('fire',0,.17),('snail',.1,.14))]:
    for i in range(int(d/p)): step(c,a+i*p+.05,.34,(-.3,.3)[i%2])
for t,g in((.25,.8),(.6,.6),(1.15,.8)): boom('fire',t,g); F(fade(roar(.5,int(t*10)),.02,.15),'fire',t,.7)
F(fade(filt(noise(.3),80,900)*np.exp(-X(.3)*14),.001,.02),'match',.45,.5)          # the door slams
# home again: silence, one match
u=X(.42); F(fade(filt(noise(.24),1800,9000)*np.linspace(.25,1,int(.24*SR))**2*(1+.6*np.sign(sin(2*np.pi*70*X(.24)))),.004,.02),'match',.50,.6,.1); F(fade(filt(noise(.42),900,8500)*np.exp(-u*7)+.6*filt(noise(.42),100,700)*np.exp(-u*9),.004,.1),'match',.72,.85); F(fade(crackle(2.0,10,8)*.6,.1,.02),'match',.8,.35)
for c in('amb','chapter'): F(fade(crackle(BY[c]['len'],5,len(c)),.01,.01),c,BY[c]['a'],.14)
[put(mu,choir(m,2.0,.5,.5),C('match',1.75),.045) for m in(64,69,72)]
lounge(C('amb',1.2),C('chapter',5.1),.6,.0,.8,0,0,1.0,.05,.03)
[put(mu,pno(m,.9,1.),C('chapter',5.12+.03*i),.18) for i,m in enumerate((43,59,65,69,71))]
# end card
disco(ET,ET+1.5,0,.95,1.,.002,.03); [put(mu,brass(m,.5),ET+1.5,.16) for m in(57,64,69,72,76)]; put(mu,kick,ET+1.5,.7); put(mu,clap,ET+1.5,.3)
i=int(ET*SR); fx[i:]=0; vo[i:]=0; amb[i:]=0; mu[i-int(.01*SR):i]*=np.linspace(1,0,int(.01*SR))[:,None]
exec(open(H+'/score_tail.py').read(),globals())
vx=room(vo,.3,.05); bd=room(fx,.4,.12)*.62*(1-.80*ev)+room(mu,.35,.10)*.62*(1-.83*ev)+amb*(1-.5*ev)
m=(vx+bd)*np.minimum(1,(N-np.arange(N))/(.15*SR))[:,None]
w=int(.03*SR); e_=np.sqrt(np.convolve((m**2).mean(1),np.ones(w)/w,'same')+1e-9); m=m*np.minimum(1,(e_/.15)**(1/1.8-1))[:,None]
G=1.3; O=sys.argv[1]
for it in range(8):
    y=limit(m*G,.80); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-ar','48000','-c:a','pcm_s24le',O],input=y.astype(np.float32).tobytes(),check=True); L=lufs(O)
    if abs(L[0]+14)<.15: break
    G*=10**((-14-L[0])/20)
print('LUFS, LRA, true peak',L,'len',len(y)/SR,'clipped',int((np.abs(y)>.99).sum()))
bp=lambda x:np.fft.irfft(np.fft.rfft(x)*((lambda q:(q>400)&(q<5000))(np.fft.rfftfreq(len(x),1/SR))),len(x)); r=lambda x:np.sqrt((x**2).mean())
for n,c,t,d,ln in LINES: a=int((ES[c]+t)*SR); b=a+int(d*SR); print(n,'over the rest %.0f dB'%(20*np.log10(r(bp(vx[a:b].mean(1)))/r(bp(bd[a:b].mean(1))))),'CUT' if t+d>ln+.08 else '',end=' | ')
print(); print(len(LINES),'lines')
