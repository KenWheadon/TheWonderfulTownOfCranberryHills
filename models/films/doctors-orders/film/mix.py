"""mix.py OUT.wav : the soundtrack of DOCTOR'S ORDERS. Everything that is not a voice is played here, in code; the lines come from vo/.
There is waiting-room music (a small bossa on vibraphone, the same eight bars for ever) whenever the doctor is in charge, and a tiptoe tune whenever the clown has an idea. Every time an order is obeyed, the music stops first."""
import sys,json,re; from sound import *; from shots import ID
S1=lambda n,t=0:START[n]+t if n in START else START[ID[n]]+t
bus=lambda:np.zeros((N,2)); tune,wait=bus(),bus()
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
# ---- noises of this film
def crunch(t,g=.5,pan=0.,big=1.,seed=None):
    n=int(16*big); a=np.zeros(int((.26*big+.1)*SR)); x=np.arange(len(a))/SR
    for k in range(n): q=rng.uniform(.004,.016); u=(rng.random()**1.6)*.24*big; i=int(u*SR); y=X(q+.012); c=nz(noise(q+.012,rng.uniform(900,2600),rng.uniform(5500,11000)))*np.exp(-y*rng.uniform(120,260)); c=c[:len(a)-i]; a[i:i+len(c)]+=c*rng.uniform(.4,1.)
    a+=.35*filt(rng.normal(size=len(a)),250,1100)*np.exp(-x*22); put(fx,fade(np.tanh(nz(a)*1.6),.0008,.03),t,g,pan)
def rustle(t,d=.3,g=.12,pan=0.): [put(fx,fade(nz(noise(.03,2800,11000))*np.exp(-X(.03)*120),.0005,.01),t+rng.uniform(0,d),g*rng.uniform(.3,1),pan) for _ in range(int(60*d))]
def whistle(t,d,f0,f1,g=.12,pan=0.): x=X(d); f=f0*(f1/f0)**(x/d); p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*11*x)))/SR; put(fx,fade(np.sin(p)+.12*np.sin(2*p),.02,.05),t,g,pan)
def whoosh(t,g=.55,pan=0.): x=X(.30); put(fx,fade(nz(noise(.30,250,4200))*np.sin(np.pi*(x/.30)**.6)**2,.004,.05),t,g,pan); cloth(t,.35,.35,pan)
def splat(t,g=.6,pan=0.): wet(t,.30,g*1.2,60,pan); put(fx,fade(nz(noise(.20,150,2600))*np.exp(-X(.2)*26),.001,.04),t,g*.6,pan)
def smack(t,g=.9): x=X(.18); put(fx,fade(np.tanh(nz(noise(.18,700,7000)*np.exp(-x*60))*2.5),.0004,.05),t,g); put(fx,fade(np.sin(2*np.pi*150*x)*np.exp(-x*32),.001,.04),t,g*.7)
def clank(t,g=.4,pan=0.): x=X(.8); put(fx,fade(sum(np.sin(2*np.pi*f*x)*w*np.exp(-x*k) for f,w,k in((523,1,7),(1270,.8,10),(2210,.6,14),(3480,.4,20)))+.6*nz(noise(.8,900,7000))*np.exp(-x*60),.0008,.1),t,g,pan)
def heart(t,g=.5): [put(fx,fade(np.sin(2*np.pi*np.cumsum(62*np.exp(-X(.2)*6)+36)/SR)*np.exp(-X(.2)*15),.004,.05),t+o,g*k) for o,k in((0,1.),(.19,.7))]
# ---- the waiting room: it has been playing since 1974
def bossa(k0=0.,mel=1.,bpm=132):
    B=60/bpm; CHB=[(43,(59,62,66,69)),(40,(59,62,67,71)),(45,(60,64,67,71)),(38,(60,62,66,69))]; ML=[(0,74,1.4),(1.5,71,.5),(2,69,1.),(3.5,71,.5),(4,74,1.4),(5.5,71,.5),(6,67,1.6),(8,76,1.4),(9.5,72,.5),(10,71,1.),(11.5,72,.5),(12,69,1.4),(13.5,66,.5),(14,69,1.6)]
    def f(p,L):
        nb=int(L/B)+2
        for b in range(nb):
            c=b+k0; r,ch=CHB[int(c//4)%4]; q=int(c)%4
            if q in(0,2): p(bass(r+(0 if q==0 else 7),.55),b*B,.40)
            if q==1: p(bass(r+7,.3),(b+.5)*B,.20)
            for o in((0,.5) if q in(0,3) else (.5,)): [p(pluck(m-12,.30),(b+o)*B+.006*j,.075,-.25) for j,m in enumerate(ch)]
            p(nz(noise(.05,4500,12000))*np.exp(-X(.05)*70),b*B,.05,.4); p(nz(noise(.05,4500,12000))*np.exp(-X(.05)*90),(b+.5)*B,.035,.4); q in(1,) and p(WOOD(900),(b+.5)*B,.07,.4); q==3 and p(WOOD(900),b*B,.07,.4)
        for k in range(-1,int(nb/16)+2):
            for o,m,d in ML:
                t=(k*16+o-k0)*B
                if t>=-.01 and mel: p(vibe(m,d*B+.5),max(0,t),.17*mel,.15)
    return f
B_=60/132
def saw_(t,d,g=.35,pan=-.2): x=X(d); a=nz(noise(d,700,5200))*(.55+.45*np.sign(np.sin(2*np.pi*95*x)))*np.sin(np.pi*x/d)**.6; put(fx,fade(a+.5*band(a,1300,300),.01,.03),t,g,pan)
def boing(t,g=.35,f=180,pan=-.4): x=X(.75); p=2*np.pi*np.cumsum(f*(1+.45*np.sin(2*np.pi*(9-5*x)*x)*np.exp(-x*3.5)))/SR; put(fx,fade((np.sin(p)+.6*np.sin(2.01*p)+.35*np.sin(3.03*p))*np.exp(-x*4.5),.002,.1),t,g,pan)
def squeak(t,g=.22,f=900,up=1.5,d=.16,pan=-.4): x=X(d); p=2*np.pi*np.cumsum(f*(1+(up-1)*x/d))/SR; put(fx,fade(np.tanh(np.sin(p)*1.6+.5*np.sin(2*p))*(.8+.2*np.sin(2*np.pi*45*x)),.008,.03),t,g,pan)
def honk(t,g=.35,pan=-.4): [put(fx,fade(filt(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(np.pi*X(d)/d)))/SR)),200,2600),.008,.03),t+o,g,pan) for o,f,d in((0,330,.10),(.13,290,.16))]
def clang(t,g=1.): x=X(2.); put(fx,fade(sum(np.sin(2*np.pi*f*x)*w*np.exp(-x*k) for f,w,k in((196,1.,4),(518,.9,3.2),(1105,.7,4),(1893,.5,6),(3120,.35,9)))+1.2*nz(noise(2.,600,8000))*np.exp(-x*55),.0006,.2),t,g*.42); thump(t,g*.95)
def marker_(t,g=.40): [put(fx,fade(nz(noise(d,1800,6500))*(.7+.3*np.sin(2*np.pi*60*X(d))),.006,.02),t+o,g,.25) for o,d in((0,.09),(.10,.14))]; squeak(t+.10,g*.35,1500,1.3,.12,.25)
def flip(t,g=.6): x=X(.38); put(fx,fade(nz(noise(.38,500,7500))*np.sin(np.pi*(x/.38)**.7)**1.5*(.7+.3*np.sin(2*np.pi*34*x)),.01,.05),t,g,.3); cloth(t+.05,.3,.25,.3)
def nom(t,n=3,g=.20,pan=0.,per=.24): [crunch(t+per*i,g*(1-.06*i),pan,.45) for i in range(n)]
def snapt(t,g=1.):          # a trunk goes
    creak(t-.55,.55,.35,0,30,90); snap(t,.55*g)
def tada(t,g=1.):
    for o,ms,d in((0,(55,59,62,67),.14),(.17,(55,59,62,67),.12),(.32,(60,64,67,72),1.0)): [put(mu,brassy(m,d),t+o,.085*g,-.3+.2*j) for j,m in enumerate(ms)]
    put(mu,brassy(48,1.0),t+.32,.10*g); put(fx,fade(nz(noise(1.4,3500,14000))*np.exp(-X(1.4)*2.6),.001,.2),t+.32,.10*g)
END=TOTAL
# ================================================================ the film
air(0,S1('S35'),80,420,.020)
# 1. one bag at a time. The tune in the waiting room
y=S1('S03',.52); strip(.10,y,wait,bossa(0,.9),.95)
[crunch(S1('S01',t),.34,-.05) for t in(.40,1.35,2.30)]; nom(S1('S01',.55),2,.16,-.05); nom(S1('S01',2.5),2,.14,-.05); [cloth(S1('S01',.3+.66*k),.12,.10,-.6) for k in range(4)]; nom(S1('S02',.02),2,.30)
rustle(S1('S03',.14),.35,.10); pop(y,.35,-.1,300)
for t0,k,*_ in __import__('shots').AV: rustle(S1('S03',t0),.26,.42,{'left':.4,'right':-.4}.get(k,0)); whoosh(S1('S03',t0),.24); step(S1('S03',t0+.62),.42,rng.uniform(-.4,.4)); rustle(S1('S03',t0+.60),.14,.30)
rustle(S1('S04',.88),.30,.24); swoosh(S1('S04',.95),.25,.16,.2)
trem(S1('S04',1.15),1.28,(45,51,57),.06); sting(S1('S05',.02),1.1,(33,45,51,54,57,63),1.2); [heart(S1('S05',.12+.62*k),.40) for k in range(2)]
cloth(S1('S06',.1),.3,.15,.2); click(S1('S06',.48),1.0,.1); tick(S1('S06',.52),.18,3900,.1); [tick(S1('S06',.66+.05*k),.10,4200+150*k,.1) for k in range(3)]
# 2. cut down
strip(S1('S06',.95),S1('S07',2.30),wait,bossa(8,.8),.80,.05); flip(S1('S07',2.36)); strip(S1('S07',2.75),S1('S08',.70),wait,bossa(0,.8),.80,.02)
[note(S1('S08',.78+.07*j),m,.10,-.2+.1*j,1.) for j,m in enumerate((72,76,79,84))]; strip(S1('S08',1.02),S1('S10',.02),tune,tiptoe(132,0,1.),.95,.02); rustle(S1('S08',1.25),.25,.10); swoosh(S1('S08',1.70),.32,.25,-.4); x=X(.7); put(fx,fade(sum(np.sin(2*np.pi*f*x) for f in(2650,3980,5310))*np.exp(-x*6),.001,.1),S1('S08',1.95),.06,-.4)
for k in range(8): saw_(S1('S09',.02+.2417*k*.93),.20,.34*(1. if k%2 else .75))
snapt(S1('S10',.60)); x=X(1.0); put(fx,fade(nz(noise(1.,250,3000))*(x/1.)**2.2,.05,.02),S1('S10',.62),.34); thump(S1('S10',1.60),1.1); put(fx,fade(nz(noise(.7,900,8000))*np.exp(-X(.7)*7),.002,.2),S1('S10',1.60),.32); [rustle(S1('S10',1.62+.12*k),.3,.10) for k in range(4)]
nom(S1('S11',.05),12,.10,-.35,.27); [rustle(S1('S11',.8*k+.2),.2,.06,-.2) for k in range(4)]; [tick(S1('S11',3.0+0*k),.0) for k in range(1)]
# 3. ten pounds
marker_(S1('S12',.44)); flip(S1('S12',1.02)); strip(S1('S12',1.40),S1('S13',.0),wait,bossa(0,.8),.80,.02)
strip(S1('S13',.02),S1('S14',.98),tune,tiptoe(132,0,1.),.95,.008); tick(S1('S13',.52),.25,900); clank(S1('S13',.62),.12)
x=X(.28); put(fx,fade(nz(noise(.28,300,2400))*(x/.28)**1.5,.02,.01),S1('S14',1.0),.20); clang(S1('S15',.113),1.25); clank(S1('S15',.31),.16)
x=X(2.2); put(fx,fade(np.sin(2*np.pi*3150*x)*np.exp(-x*1.1),.02,.4),S1('S15',.25),.022); [squeak(S1('S16',t),.045,1900,1.1,.05,0) for t in(.72,.80,.88,.96,1.27,1.35)]; nom(S1('S16',.10),3,.07,-.4,.4); nom(S1('S16',2.25),2,.10,-.4,.3)
# 4. watch what you eat
[marker_(S1('S17',.44+.0*k),.40) for k in range(1)]; squeak(S1('S17',.62),.05,1700,.8,.1,.25); flip(S1('S17',1.07)); strip(S1('S17',1.45),S1('S18',.0),wait,bossa(4,.7),.75,.02)
trem(S1('S18',.05),2.45,(38,44,50),.05); trem(S1('S18',1.3),1.25,(56,62),.045); [heart(S1('S18',.2+.7*k),.45+.08*k) for k in range(4)]; crunch(S1('S18',2.60),1.5,0,1.5); nom(S1('S18',2.95),2,.26); nom(S1('S19',.05),3,.22,-.1); nom(S1('S19',1.0),5,.05,.4,.3); [note(S1('S19',.70+.02*j),m,.05,0,1.6) for j,m in enumerate((45,52,57))]
# 5. get in shape
marker_(S1('S20',.40)); flip(S1('S20',.92)); strip(S1('S20',1.22),S1('S21',2.02),wait,bossa(0,.8),.80,.03)
note(S1('S22',.28),76,.13,.2,1.2); note(S1('S22',.98),74,.13,-.2,1.2); [note(S1('S23',.25+.10*j),m,.14,-.2+.15*j,1.4) for j,m in enumerate((72,76,79,84))]; swoosh(S1('S23',.0),.8,.08)
strip(S1('S25',.26),S1('S25',3.02),wait,bossa(0,.55),.55,.02); x=X(.30); put(fx,fade(nz(noise(.30,1500,8000))*np.sin(np.pi*x/.3),.02,.05),S1('S25',.0),.35,-.4); [tick(S1('S25',.02+.018*k),.06,3000+rng.uniform(-300,300),-.4) for k in range(14)]
for k,(t0,*_) in enumerate(__import__('shots').BP): t=S1('S25',t0); cloth(t,.18,.40,-.4); (squeak(t,.24,700+90*k,1.6) if k in(0,3,6) else boing(t,.36,150+18*k) if k in(1,4,7) else honk(t,.26) if k in(2,) else thump(t,.35) if k==5 else (boing(t,.62,95),thump(t,.7)))
pop(S1('S25',1.30),.30,-.4,500); boing(S1('S25',2.08),.10,320,-.3)
put(fx,fade(nz(noise(.30,1500,8000))*np.sin(np.pi*X(.30)/.3),.02,.05),S1('S26',.08),.35,-.4); [tick(S1('S26',.08+.016*k),.06,3000,-.4) for k in range(12)]; tada(S1('S26',.26),2.0); boing(S1('S26',.50),.20,120,-.3)
nom(S1('S27',.1),2,.06,.4,.35); marker_(S1('S29',.38)); ding(S1('S29',.62),.16)
rustle(S1('S30',1.35),.30,.16); rustle(S1('S30',1.75),.30,.22); strip(S1('S30',1.60),S1('S31',2.04),wait,bossa(0,1.,112),1.0,.006)
y=S1('S31',2.05); [step(S1('S31',1.62+.13*k),.12,.3) for k in range(2)]; crunch(y,2.1,.1,2.2); smack(y,.22); [crunch(y+.10+.05*k,.4,.1,.6) for k in range(2)]
[crunch(S1('S32',t),.55,.25,.8) for t in(.18,.62,1.06,1.50)]; crunch(S1('S31',2.62),.26,.25,.8)
nom(S1('S34',.3),6,.08,.4,.42); [note(S1('S34',.66+.05*j),m,.10,-.2+.1*j,1.) for j,m in enumerate((79,84))]
C_=S1('S35')
def tag(p,L):
    B=60/132
    for o,m,d in((0,74,1.4),(1.5,71,.5),(2,69,.5),(2.5,71,.5),(3,74,.5),(3.5,79,2.)): p(vibe(m,d*B+.8),o*B,.26,.15)
    for o,r in((0,43),(1.5,50),(2,45),(3,38),(3.5,43)): p(bass(r,.6),o*B,.55)
    [p(pluck(m-12,.35),o*B,.10,-.25) for o in(0,1.5,2.5,3.5) for m in(59,62,66,69)]
strip(C_+.05,TOTAL,wait,tag,.80); [crunch(C_+2.45+.42*k,.40-.06*k,0,.9) for k in range(3)]
# ---- spoken lines
voices(gain=dict(c_one=1.1,c_time=1.1,d_ow=1.15,c_saw=1.1),pan=dict())
# ---- one mix, loud enough for a phone: the words on top, everything else makes room
talk=np.convolve(np.clip(np.convolve(np.abs(vo).sum(1),np.ones(3000)/3000,'same')/.03,0,1),np.ones(3500)/3500,'same')[:,None]
def presence(v): f=np.fft.rfftfreq(len(v),1/SR); return np.fft.irfft(np.fft.rfft(v)*10**(np.interp(f,(0,80,140,300,1800,2600,5200,9000,16000),(-30,-10,0,0,1,4,5,3,0))/20),len(v))
vo_=np.stack([presence(vo[:,k]) for k in(0,1)],1)
al=room(tune,.4,.14)*.80+room(wait,.45,.12)*1.05+room(mu,.4,.14)*.90; rest=al*(1-.60*talk)+room(fx,.4,.14)*.85*(1-.50*talk); vx=room(vo_,.3,.07)*1.45; out=rest+vx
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
