"""mix.py OUT.wav : the soundtrack of RED-HANDED. Everything that is not a voice is played here, in code; the lines come from vo/.
The pulse of the film is the crossing: tok, tok, tok while the hand is red. The clown has a tiptoe tune (pizzicato and a clarinet), the law has a tuba, and whenever a rug leaves, so does the music.
At the end the music itself obeys his hand: it only plays while the hand is down."""
import sys,json,re; from sound import *; from shots import ID,FILM,BLACK,HOLES
S1=lambda n,t=0:START[n]+t if n in START else START[ID[n]]+t
bus=lambda:np.zeros((N,2)); tune,law=bus(),bus()
# ---- instruments
def pizz(m,d=.34): x=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*x*(1+.0004*k*k))*np.exp(-x*(9+5*k))/k**1.05 for k in range(1,8)),.001,.05)
def clar(m,d,v=1.): x=X(d); p=2*np.pi*np.cumsum(hz(m)*(1+.007*np.sin(2*np.pi*5.3*x)*np.clip(x*3-.5,0,1)))/SR; return fade((np.sin(p)+.42*np.sin(3*p)+.20*np.sin(5*p)+.07*np.sin(7*p)+.05*np.sin(2*p)),.018,min(.07,d*.4))*v
def bsn(m,d): x=X(d); p=np.cumsum(hz(m)*(1+.005*np.sin(2*np.pi*5*x)))/SR; a=filt(2*(p%1)-1,60,1500); return fade(nz(a+.8*band(a,480,120)),.012,.06)
def tuba(m,d=.26): x=X(d); p=2*np.pi*np.cumsum(hz(m)*(1-.05*np.exp(-x*45)))/SR; return fade(np.tanh((np.sin(p)+.7*np.sin(2*p)+.55*np.sin(3*p)+.38*np.sin(4*p)+.2*np.sin(5*p))*1.4)*np.exp(-x*3),.010,.06)
def pluck(m,d=.5): x=X(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*k*c*x)*np.exp(-x*(5+2.4*k))/k**.8 for k in range(1,10) for c in(.9985,1.0015)),.0008,.05)
def snare(d=.12,k=1.): x=X(d); return nz(nz(noise(d,1200,9000))*np.exp(-x*34)+.35*np.sin(2*np.pi*205*x)*np.exp(-x*40))*k
def brassy(m,d): x=X(d); p=np.cumsum(hz(m-.6*np.exp(-x*38)))/SR; return fade(nz(filt((2*(p%1)-1)+(2*((p*1.004)%1)-1),180,3800))*np.clip(x/.025,0,1),.004,.05)
WOOD=lambda f:fade((np.sin(2*np.pi*f*X(.09))+.4*np.sin(2*np.pi*f*2.7*X(.09)))*np.exp(-X(.09)*55),.0005,.02)
# every tune is written into its own strip and cut to length, so it can stop in the middle of a note
def strip(t0,t1,dest,f,g=1.,out=.012,inn=.004):
    n=int((t1-t0)*SR); b=np.zeros((n+SR*3,2))
    def p(a,t,gg=1.,pan=0.):
        i=int(round(t*SR))
        if 0<=i<n: a=a[:len(b)-i]*gg; b[i:i+len(a),0]+=a*(1-max(0,pan)); b[i:i+len(a),1]+=a*(1+min(0,pan))
    f(p,t1-t0); b=b[:n]; k=max(1,int(out*SR)); b[-k:]*=np.linspace(1,0,k)[:,None]; j=max(1,int(inn*SR)); b[:j]*=np.linspace(0,1,j)[:,None]; i=int(t0*SR); m=min(n,N-i); dest[i:i+m]+=b[:m]*g
# ---- the clown on tiptoe: A minor, two bars up, two bars down
MEL=[(0,69,.16),(.5,72,.16),(1,76,.16),(1.5,81,.5),(2.5,80,.16),(3,76,.30),(4,74,.16),(4.5,77,.16),(5,81,.16),(5.5,83,.5),(6.5,81,.16),(7,77,.30),(8,76,.16),(8.5,80,.16),(9,83,.16),(9.5,86,.5),(10.5,83,.16),(11,80,.30),(12,81,.16),(12.5,76,.16),(13,72,.16),(13.5,71,.16),(14,69,.55)]
BASS=[45,40,45,40,50,45,50,45,40,47,40,47,45,40,45,33+12]
def tiptoe(bpm=116,k0=0.,mel=1.,maj=False,lowm=False,tr=0,wood=1.):
    B=60/bpm; mj=lambda m:m+(1 if maj and m%12 in(0,7,5) and not (m%12==5 and False) else 0)
    def f(p,L):
        nb=int(L/B)+2
        for b in range(nb):
            c=b+k0; m=BASS[int(c)%16]+tr; p(pizz(m,.40),b*B,.55,-.1); p(pizz(m+12,.2),b*B,.18,-.1); p(pizz(m+(19 if not maj else 19),.18),(b+.5)*B,.16,.25); p(pizz(m+(15 if not maj else 16),.18),(b+.5)*B,.16,.25)
            wood and p(WOOD((880,660)[b%2]),(b+.5)*B,.10*wood,.4)
        for q in range(-1,int(nb/16)+2):
            for o,m,d in MEL:
                t=(q*16+o-k0)*B
                if t>=-.01 and mel: p((bsn(mj(m)+tr-24,d*1.2) if lowm else clar(mj(m)+tr-12,d*1.2)),max(0,t),(.34 if lowm else .26)*mel,-.18)
    return f
# ---- the law: a very small march
def march(bpm=108,k0=0,g2=1.,full=False):
    B=60/bpm; CH=[(41,(60,65,69)),(36,(60,64,67)),(43,(59,62,67)),(36,(60,64,67))]; ML=[(0,72,.3),(1,72,.14),(1.5,72,.14),(2,76,.3),(3,72,.3),(4,67,.3),(5,67,.14),(5.5,67,.14),(6,72,.6),(8,74,.3),(9,74,.14),(9.5,74,.14),(10,77,.3),(11,74,.3),(12,72,.3),(13,71,.3),(14,72,.7)]
    def f(p,L):
        nb=int(L/B)+2
        for b in range(nb):
            c=b+k0; r,ch=CH[(c//4)%4]; m=r if c%4==0 else r+7 if c%4==2 else None
            if m: p(tuba(m,.30),b*B,.50,-.05)
            else: [p(tuba(n-12,.13),b*B,.10,.2) for n in ch]
            for o,k in((0,.5),(.5,.22),(.75,.30)): p(snare(.11),(b+o)*B,.17*k*(1.5 if c%2 else 1.),.25)
        if full:
            for q in range(-1,int(nb/16)+2):
                for o,m,d in ML:
                    t=(q*16+o-k0)*B
                    if t>=-.01: p(clar(m,d),max(0,t),.20*g2,-.2); p(brassy(m-12,d),max(0,t),.10*g2,.2)
    return f
def tarantella(bpm=168):
    B=60/bpm; ML=[(0,76),(1/3,77),(2/3,76),(1,74),(4/3,76),(5/3,72),(2,74),(7/3,76),(8/3,74),(3,72),(10/3,74),(11/3,71),(4,69),(13/3,71),(14/3,72),(5,74),(16/3,76),(17/3,77),(6,76),(7,81)]
    def f(p,L):
        for b in range(int(L/B)+2): r=(45,45,50,40)[(b//2)%4]; p(pizz(r+(0 if b%2==0 else 7),.4),b*B,.6); [p(pluck(n,.16),(b+o)*B,.10,.3) for o in(1/3,2/3) for n in((57,60,64) if (b//2)%4<2 else (57,62,65) if (b//2)%4==2 else (56,59,64))]; p(nz(noise(.08,5000,13000))*np.exp(-X(.08)*50),b*B,.10,.4)
        for q in range(3):
            for o,m in ML: p(pluck(m,.5),(q*8+o)*B,.20,-.15)
    return f
# ---- noises that are only in this film
def crunch(t,g=.5,pan=0.,big=1.,seed=None):
    n=int(16*big); a=np.zeros(int((.26*big+.1)*SR)); x=np.arange(len(a))/SR
    for k in range(n): q=rng.uniform(.004,.016); u=(rng.random()**1.6)*.24*big; i=int(u*SR); y=X(q+.012); c=nz(noise(q+.012,rng.uniform(900,2600),rng.uniform(5500,11000)))*np.exp(-y*rng.uniform(120,260)); c=c[:len(a)-i]; a[i:i+len(c)]+=c*rng.uniform(.4,1.)
    a+=.35*filt(rng.normal(size=len(a)),250,1100)*np.exp(-x*22); put(fx,fade(np.tanh(nz(a)*1.6),.0008,.03),t,g,pan)
def rustle(t,d=.3,g=.12,pan=0.): [put(fx,fade(nz(noise(.03,2800,11000))*np.exp(-X(.03)*120),.0005,.01),t+rng.uniform(0,d),g*rng.uniform(.3,1),pan) for _ in range(int(60*d))]
def whistle(t,d,f0,f1,g=.12,pan=0.): x=X(d); f=f0*(f1/f0)**(x/d); p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*11*x)))/SR; put(fx,fade(np.sin(p)+.12*np.sin(2*p),.02,.05),t,g,pan)
def whoosh(t,g=.55,pan=0.): x=X(.30); put(fx,fade(nz(noise(.30,250,4200))*np.sin(np.pi*(x/.30)**.6)**2,.004,.05),t,g,pan); cloth(t,.35,.35,pan)
def splat(t,g=.6,pan=0.): wet(t,.30,g*1.2,60,pan); put(fx,fade(nz(noise(.20,150,2600))*np.exp(-X(.2)*26),.001,.04),t,g*.6,pan)
def smack(t,g=.9): x=X(.18); put(fx,fade(np.tanh(nz(noise(.18,700,7000)*np.exp(-x*60))*2.5),.0004,.05),t,g); put(fx,fade(np.sin(2*np.pi*150*x)*np.exp(-x*32),.001,.04),t,g*.7)
def cuffs(t,g=.4,pan=0.): [tick(t+.030*k,g*.45,3300+60*k,pan) for k in range(7)]; click(t+.24,g*1.7,pan); tick(t+.25,g*.5,4600,pan)
def clank(t,g=.4,pan=0.): x=X(.8); put(fx,fade(sum(np.sin(2*np.pi*f*x)*w*np.exp(-x*k) for f,w,k in((523,1,7),(1270,.8,10),(2210,.6,14),(3480,.4,20)))+.6*nz(noise(.8,900,7000))*np.exp(-x*60),.0008,.1),t,g,pan)
def heart(t,g=.5): [put(fx,fade(np.sin(2*np.pi*np.cumsum(62*np.exp(-X(.2)*6)+36)/SR)*np.exp(-X(.2)*15),.004,.05),t+o,g*k) for o,k in((0,1.),(.19,.7))]
def sizzle(t,d,g=.10): x=X(d); put(fx,fade(nz(noise(d,3500,12000))*(.5+.5*rng.random(len(x)))*np.exp(-x*1.2),.02,.2),t,g)
def tok(t,g=.16): put(fx,WOOD(1040),t,g,.35)
def toks(a,b,per,g=.16): 
    t=a
    while t<b-.01: tok(t,g); t+=per
MU=lambda t0,per,n,stop=99:[t0+per*(k+.39) for k in range(n) if t0+per*(k+.39)<stop]
def eats(shot,L,g=.34,pan=0.): [crunch(S1(shot)+t,g*rng.uniform(.8,1.1),pan) for t in L]
def pull(t,land,wow=1.): whoosh(t-.02,.60*wow); whistle(t+.02,.24,520,1500,.13*wow); whistle(t+.30,max(.12,land-t-.34),1400,430,.10*wow); thump(land,.95*wow); dust_=X(.3); put(fx,fade(nz(noise(.3,300,2500))*np.exp(-dust_*14),.002,.05),land,.16*wow)
END=TOTAL
# ================================================================ the film
# where the town is: birds, and the slow tok of a red light
birds(.1,8.5,.045); air(0,FILM,60,480,.022)
for a,b in(('S01','S06'),('S30','S35')): toks(S1(a)+.12,S1(b)+(1.50 if b=='S06' else 0),1.0,.15)
ding(S1('S06',1.55),.26); toks(S1('S06',1.62),S1('S07'),.125,.13)
# 1. a rug
y=S1('S03',.55); strip(.25,y,tune,tiptoe(116,0,.9)); eats('S01',MU(.2,.8,4,3.1),.20,-.5); eats('S02',[.06],.30,-.2); rustle(S1('S02',1.95),.25,.10); cloth(S1('S02',2.4),.3,.2); pull(y,S1('S03',.55+.62)); birds(S1('S03',1.8),9,.045,9)
eats('S04',MU(.1,.8,3),.17,.35); [step(S1('S04',.2+.5*k),.12,.3) for k in range(5)]; cloth(S1('S04',.3),.6,.08)
# 2. the law
strip(S1('S07'),S1('S10',.62),law,march(108,0),.80,.06); eats('S07',MU(.1,.95,3),.20,-.3); eats('S08',MU(.1,.95,2),.24,-.3); rustle(S1('S09',2.0),.2,.14); pop(S1('S09',2.22),.10,-.2,500); pop(S1('S09',2.30),.10,.2,640); swoosh(S1('S10',.02),.22,.12,-.3); tick(S1('S10',.30),.12,900)
strip(S1('S11',2.95),S1('S13',.24),tune,tiptoe(116,0,.9,True),.9); eats('S11',MU(.1,.95,3),.24,-.2)
for o in(4.22,4.55): smack(S1('S11',o),.22)
wet(S1('S11',4.95),.18,.18,50)
cloth(S1('S12',.05),.5,.25); thump(S1('S12',.12),.25); swoosh(S1('S13',.10),.2,.10); sting(S1('S13',.30),.75,(40,52,55,58,64),1.3)
strip(S1('S14'),S1('S15',.45),tune,tiptoe(92,12,.8,False,True,0,0),.75,.2); cloth(S1('S14',.75),.35,.25); thump(S1('S14',1.08),.22)
rustle(S1('S15',.28),.45,.10); rustle(S1('S15',.75),.3,.20); trem(S1('S15',.85),1.0,(45,51,57),.055); rustle(S1('S15',2.75),.4,.14); strip(S1('S15',2.55),S1('S16'),tune,tiptoe(116,6,.7),.7,.05)
# 4. the zebra, who has his own bass player
y=S1('S17',.30); noir_=mu.copy(); 
def lounge(p,L):
    B=.40
    for b in range(int(L/B)+2): p(tuba(0+(33,40,43,45,46,45,43,40)[b%8]+0,.34),b*B,.34); (b%2) and p(nz(noise(.05,1800,9000))*np.exp(-X(.05)*90)+0*X(.05),b*B,.22,.4); 
    for t,ms in((.0,(57,60,64,67)),(1.2,(62,65,69,72)),(2.4,(57,60,64,69))): [p(vibe(m,1.6),t+.02*j,.08,-.3+.2*j) for j,m in enumerate(ms)]
strip(S1('S16'),y,tune,lounge,2.0); eats('S16',MU(.1,.9,1),.16,-.6); pull(y,S1('S17',.30+.78),1.1); clank(y+1.05,.14,.4)
for o in(.02,): swoosh(S1('S18',o),.25,.15,.4)
strip(S1('S18',.10),S1('S18',2.40),law,march(108,0),.72,.05); strip(S1('S19'),S1('S20',3.3),law,march(108,4),.72,.05); cuffs(S1('S19',.10),.42,-.3); cuffs(S1('S19',.55-.2),.0)
trem(S1('S18',2.45),.45,(44,50),.05)
# 5. an honest rug
def alone(p,L): [p(clar(m,d),t,.30,-.1) for t,m,d in((.0,69,.42),(.45,67,.42),(.9,64,.9))]
strip(S1('S21'),S1('S21',2.1),tune,alone,.62); eats('S21',[.02],.16); [note(S1('S21',2.25+.07*j),m,.10,-.2+.1*j,1.2) for j,m in enumerate((72,76,79,84))]
y=S1('S23',.22); strip(S1('S22'),y,tune,tarantella(),.80); pull(y,S1('S23',.22+.74),1.1); clank(y+1.0,.40,.3); wet(y+.45,.8,.5,40); clank(y+1.22,.18,.35)
splat(S1('S24',.20),.35); trem(S1('S25',.0),.55,(44,50),.05); swoosh(S1('S25',.0),.2,.10,.3)
strip(S1('S26'),S1('S27',.0),law,march(108,0),.70,.05); cuffs(S1('S26',1.22),.60)
strip(S1('S27',.05),S1('S28',2.62),tune,tiptoe(116,0,.9,True),.85,.05); cloth(S1('S28',.02),.3,.18); thump(S1('S28',1.62),.16); thump(S1('S28',2.08),.16); sting(S1('S28',2.80),.85,(40,52,55,58,64),1.3)
trem(S1('S29',.3),2.0,(40,52,58),.05)
# 6. the crossing again
clank(S1('S30',.05),.12,.6); [cloth(S1('S30',.40+.22*k),.18,.2,.0) for k in range(5)]
rustle(S1('S31',.30),.3,.14); pop(S1('S31',.85),.07,0,300); rustle(S1('S31',2.1),.35,.10); rustle(S1('S31',2.55),.3,.22); [put(mu,brassy(m,.5),S1('S31',2.75),.075,p_) for m,p_ in((52,-.3),(58,.3),(64,0))]; clank(S1('S31',3.0),.10,.6)
crunch(S1('S32',.38),.55); whistle(S1('S32',.62),.62,300,2100,.09); sizzle(S1('S32',.75),1.6,.09); [alarm(S1('S32',1.25+.45*k),.18,.018) for k in range(4)]
strip(S1('S32',2.7),S1('S33',1.0),tune,tiptoe(116,8,.6),.6,.1); cloth(S1('S33',.1),.25,.2)
smack(S1('S33',1.02),.95); cloth(S1('S33',1.5),.15,.15); cloth(S1('S34',.15),.3,.12); tick(S1('S34',.62),.20,900)
[heart(S1('S35',.25+.88*k),.55+.05*k) for k in range(5)]; trem(S1('S35',.8),3.6,(33,45,46),.045); [drip(S1('S35',t),.10,p_) for t,p_ in((2.2,-.2),(2.75,.25))]
strip(S1('S36',.02),S1('S37',.0),tune,tiptoe(208,0,1.1),1.1); [step(S1('S36',.08+.16*k),.30,.1*k) for k in range(7)]; swoosh(S1('S36',.6),.5,.25,.5)
toks(S1('S37',.02),S1('S37',.60),.5,.15); ding(S1('S37',.62),.30); toks(S1('S37',.70),S1('S39',.30),.125,.12)
strip(S1('S38'),S1('S39',.34),law,march(116,0,1.4,True),.70); [step(S1('S38',.20+.26*k),.24,(-1)**k*.3) for k in range(10)]; [clank(S1('S38',.35+.52*k),.07,.5) for k in range(4)]
# 7. red hand. Whatever was playing stops
swoosh(S1('S39',.10),.2,.25); boomth(S1('S39',.50),.35); [step(S1('S39',.46+.02*j),.25,-.4+.2*j) for j in range(4)]; clank(S1('S39',.9),.10,.6); dun(S1('S40',.04),1.2,(33,45,51),.55)
birds(S1('S41'),3.8,.05,12); creak(S1('S41',1.6),.5,.10,-.5); clank(S1('S41',2.0),.05,-.6)
k_=0
for a,b in HOLES:            # the band is as well trained as they are
    strip(S1('S42',a-.05),S1('S42',b),law,march(150,k_,1.4,True),.85); [step(S1('S42',a+.10+.2*j),.24,.3) for j in range(3)]; crunch(S1('S42',a+.40),.55,-.2); rustle(S1('S42',a-.08),.16,.18,-.2); boomth(S1('S42',b+.01),.25); k_+=2
pop(S1('S42',.62),.06,-.2,500); rustle(S1('S42',5.0),.2,.08)
a=S1('S43'); [heart(a+t,g) for t,g in((.3,.35),(1.25,.4),(2.15,.45),(2.95,.5),(3.6,.55),(4.15,.6),(4.6,.65),(4.98,.7))]
x=X(3.3); p=2*np.pi*np.cumsum(hz(57)*2**(np.clip(x-.5,0,9)*4.5/12))/SR; put(mu,fade(filt(sum(np.sin(p*k*c)/k for k in(1,2,3,4,5) for c in(1.,1.006))*(.65+.35*np.sin(2*np.pi*11*x)),150,4000)*(x/3.3)**1.5,.2,.008),a+1.9,.13); rustle(a+3.6,1.5,.10); clank(a+3.0,.03,.5)
CUT=FILM; mu[int(CUT*SR):]=0; fx[int(CUT*SR)-200:int(CUT*SR)]*=np.linspace(1,0,200)[:,None]; fx[int(CUT*SR):]=0
crunch(CUT+.42,1.0,0,1.7); [step(CUT+.92+.13*k,.20*(1-.05*k),(-1)**k*.3) for k in range(4)]
C_=CUT+BLACK
def tag(p,L):
    B=60/116
    for o,m,d in((0,69,.16),(.5,72,.16),(1,76,.16),(1.5,81,.40),(2.5,80,.16),(3,81,.5)): p(clar(m-12,d*1.3),o*B,.26); p(pizz(m-24,.4),o*B,.4)
    p(pizz(33+12,.6),3*B,.7); [p(pizz(m,.6),3*B,.22) for m in(57,60,64)]
strip(C_+.10,TOTAL,mu,tag,1.); smack(C_+.05,.30); ding(C_+2.35,.20)
# ---- spoken lines
voices(gain=dict(c_me=1.05,k_wait1=1.05,k_wait2=1.05,g_rug=1.05,g_him=1.05),pan=dict(k_pull=.2,z_mine=.15))
# ---- one mix, loud enough for a phone: the words on top, everything else makes room
talk=np.convolve(np.clip(np.convolve(np.abs(vo).sum(1),np.ones(3000)/3000,'same')/.03,0,1),np.ones(3500)/3500,'same')[:,None]
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,80,140,300,1800,2600,5200,9000,16000),(-30,-10,0,0,1,4,5,3,0))/20),len(v))
vo_=np.stack([presence(vo[:,k]) for k in(0,1)],1)
al=room(tune,.4,.14)*.80+room(law,.3,.10)*1.9+room(mu,.4,.14)*.90; rest=al*(1-.66*talk)+room(np.stack([loud,loud],1),.5,.2)*(1-.6*talk)+room(fx,.4,.14)*.85*(1-.50*talk); vx=room(vo_,.3,.06)*1.45; out=rest+vx
e=np.sqrt(np.convolve((out**2).sum(1),np.ones(2200)/2200,'same'))+1e-6; out*=np.minimum(1,(.32/e))[:,None]**.5; out=np.tanh(out*1.05)
out[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; raw=out.astype(np.float32).tobytes()
def loudness(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
g=0.
for _ in range(6):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=false','-ar','48000',sys.argv[1]],input=raw,check=True); L,P=loudness(sys.argv[1]); print('loudness',L,'peak',P,'gain',round(g,2))
    if abs(L+14)<.15: break
    g+=-14-L
pres=lambda a:np.stack([filt(a[:,k],400,5000) for k in(0,1)],1); dB=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); vv,rr=pres(vx),pres(rest)
for s in SHOTS:
    i,j=int(START[s['id']]*SR),int((START[s['id']]+s['s'])*SR); on=np.abs(vv[i:j]).sum(1)>.03
    print(s['id'],s['name'],'words over the rest %.0f dB'%(dB(vv[i:j][on])-dB(rr[i:j][on])) if on.sum()>3000 else '','rest %.0f dB'%dB(rr[i:j]),flush=True)
