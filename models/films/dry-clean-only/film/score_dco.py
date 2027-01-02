# DRY CLEAN ONLY: shop music from a small speaker in the ceiling, and under it a border inspection: a plucked low string and a clock.
BT=60/126; CH=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))]; LEAD=[81,None,81,84,None,83,81,79, 77,None,77,81,None,79,77,76, 76,None,79,84,None,83,84,86, 83,None,79,83,None,86,83,79]
def muzak(a,b,g=1.,k0=0,full=False):
    """the tune from the shop's commercial. Played politely, or not"""
    k=k0; bt=BT if not full else 60/140; t=a
    while t<b-.03:
        r,c=CH[(k//8)%4]; m=LEAD[k%32]
        if full:
            if k%2==0: kick_(t,.5*g)
            else: bass(t,bt*.48,r-12,.32*g); hat(t,.07*g,.07)
            if k%4==2: clap(t,.2*g)
            if m: x=ar(bt*.55); f=hz(m-12); put(mu,fade(lp(sum(np.sign(np.sin(2*pi*f*q*x))*.5 for q in(1,1.006,.994)),5200)*np.exp(-x*5),.003,.03),t,.036*g,.15)
            if k%2: [epiano(t,bt*.5,n,.03*g,(n-60)*.05) for n in c]
        else:
            if k%4 in(0,3): bass(t,bt*.7,r-12 if k%8<4 else r-5,.10*g)
            if k%4==1 or k%8==6: [epiano(t,bt*.9,n,.024*g,(n-60)*.05) for n in c]
            if m: epiano(t,bt*.8,m,.034*g,.15)
            if k%2==0: brush(t,.018*g)
        t+=bt/2; k+=1
def pulse(a,b,g=1.,m=28,bt=.5,tick=True):
    k=0; t=a
    while t<b-.05:
        pluck(t,min(1.1,b-t+.3),m+(0,0,3,0,0,0,1,0)[k%8],.34*g,0,.18)
        if tick: x=ar(.03); put(mu,fade(bp(nz(len(x)),2600,6000)*np.exp(-x*160),.0005,.01),t+bt/2,.05*g,.4)
        k+=1; t+=bt
def crunch(t,g=.3,p=0.,n=7):
    for k in range(n): x=ar(.03); put(pt,fade(bp(nz(len(x)),1400,7500)*np.exp(-x*110),.0005,.008),t+k*.017+rng.uniform(0,.012),g*rng.uniform(.5,1.)*(1-.07*k),p)
def rustle(b,t,d=.3,g=.08,p=0.,lo=2500): x=ar(d); q=np.interp(x,np.sort(rng.uniform(0,d,14)),rng.uniform(.1,1.,14)); put(b,fade(bp(nz(len(x)),lo,9500)*q*np.sin(pi*x/d),.01,.03),t,g,p)
def hiss(t,d=.7,g=.3,p=-.5): x=ar(d); put(pt,fade(bp(nz(len(x)),1800,9000)*np.exp(-x*3.2/d)*(1-np.exp(-x*60)),.004,.08),t,g,p)
def squeak(t,g=.14,p=0.,f=1150): x=ar(.13); put(pt,fade((sweep(f+420*np.sin(pi*x/.13))+.4*sweep(2.02*(f+420*np.sin(pi*x/.13))))*np.sin(pi*x/.13)**1.5,.006,.02),t,g,p)
def bell(t,g=.16,p=.2): ding(t,2093,g,p,1.2); ding(t+.12,1661,g*.9,p,1.4)
def plink(t,g=.25,p=.1): x=ar(.16); put(pt,fade(sweep(900+1500*(x/.16)**.6)*np.exp(-x*26),.001,.03),t,g,p); ding(t+.01,2600,g*.18,p,.4)
def scan(t,d,g=.05): x=ar(d); put(pt,fade(bp(nz(len(x)),300,900)*np.sin(pi*x/d)**2,.05,.1),t,g,.1)      # a neck, sliding
# 1 to 3: the shop
bell(T(1,.10),.15,.35)
for k,t in enumerate((.18,.70,1.22,1.72)): step_(pt,T(1,t),.20,.5-.06*k); wet(pt,T(1,t+.02),.12,3,.5-.06*k,.7,.03)
muzak(T(1,0),T(4,1.02)); [slap(pt,T(3,t),.16,-.2) for t in(.28,)]; whoosh(pt,T(3,.05),.25,.25,-.2,True); ding(T(3,.34),1900,.05,0,.5); rustle(fx,T(3,.3),.3,.10)
# 4: the head
rustle(fx,T(4,.12),.25,.08,.4); whoosh(pt,T(4,.52),.50,.30,-.1,True); scan(T(4,.55),.55,.12); thud(pt,T(4,1.04),.20,90); pulse(T(4,1.95),T(5,0),1.)
# 5, 6, 7
pluck(T(6,.0),1.,28,.30,0,.2); scan(T(6,.95),.5,.06); pluck(T(6,1.1),1.2,29,.34,0,.2); ding(T(7,.06),1318,.13,0,1.5); pluck(T(7,.06),1.4,28,.30,0,.2)
# 8, 9: the inspection
pulse(T(8,0),T(10,0)-.05,.66); scan(T(8,.85),.9,.08); scan(T(9,0),.50,.07); violin(T(9,.1),1.9,64,.006,-.2,65)
# 10: crunch, and the car wash over the road
crunch(T(10,.46),.62,-.1,9); [crunch(T(10,t),.12,-.1,4) for t in(.80,1.18,1.58)]; rustle(pt,T(10,1.15),.28,.16,-.1,1500); rustle(pt,T(10,2.05),.28,.16,-.1,1500); [step_(fx,T(10,t),.16,.4+.2*t) for t in(.10,.62,1.1)]; bell(T(10,1.30),.06,.8)
x=ar(2.2); w=bp(nz(len(x)),200,1100)*(.7+.3*np.sin(2*pi*3.1*x))+.35*np.tanh(2*sweep(70+18*np.sin(2*pi*3.1*x))); put(fx,fade(w*np.clip(x/.35,0,1),.02,.35),T(10,1.5),.34,.7); muzak(T(10,.1),T(11,-.05),.55,16)
# 11: he is back
bell(T(11,.02),.07,.7); pulse(T(11,.9),T(11,1.30),.9); plink(T(11,1.98),.36); [plink(T(11,t),.05,.2) for t in(.35,.72)]; pluck(T(11,2.05),1.4,28,.30,0,.2); violin(T(11,1.32),.62,76,.010,.1)
# 12 to 15
muzak(T(12,0),T(12,.22),.5,0); pulse(T(12,1.0),T(13,0),.8); [crunch(T(12,t),.10,-.2,4) for t in(1.75,2.05,2.35)]; rustle(fx,T(12,.2),.3,.05,-.2)
[plink(T(s_,t),.06,.25) for s_,t in((13,.30),(13,1.25),(15,.50),(15,1.35),(15,2.25))]; pulse(T(14,0),T(14,.72),.8); crunch(T(14,1.65),.80,-.1,10); scan(T(14,.45),.4,.06)
pluck(T(15,0),1.6,26,.24,0,.2); pluck(T(15,1.2),1.6,24,.24,0,.2)
# 16: he is thrilled
muzak(T(16,0),T(17,.12),.8,0,True); whoosh(pt,T(16,1.05),.22,.25,-.5,True)
# 17: dry cleaning
for t in(.25,1.15): hiss(T(17,t),.85,.34); thud(pt,T(17,t),.75,48,-.5); slap(pt,T(17,t+.03),.22,-.5); rustle(fx,T(17,t+.05),.3,.12,-.5,600)
ding(T(17,2.02),1568,.10,-.5,.9); [step_(fx,T(17,t),.14,.1+.2*t) for t in(.35,1.0,1.65,2.25)]; [crunch(T(17,t),.09,.2,4) for t in(.9,1.5,2.1)]; muzak(T(17,.3),T(18,-.1),.30,8)
# 18: squeak, squeak, squeak
for k,t in enumerate((.15,.45,.75,1.05,1.40,1.80)): squeak(T(18,t),.17-.012*k,-.85+.15*k,1250-60*k)
x=ar(2.0); put(pt,fade(bp(nz(len(x)),400,2600)*(.5+.5*np.sign(np.sin(2*pi*np.cumsum(26*(1-x/2.3))/SR)))*(1-x/2.05),.05,.1),T(18,.10),.07,-.3)
thud(pt,T(18,2.14),.5,130); ding(T(18,2.14),700,.12,0,.7); [squeak(T(18,t),.05/(k+1),0,800) for k,t in enumerate((2.55,2.95,3.3))]; rustle(fx,T(18,1.9),.7,.10)
# 19, 20
[rustle(fx,T(19,t),.3,.07,0) for t in(.1,.9,1.6)]; pulse(T(20,1.0),T(21,0),.66); scan(T(20,.85),.5,.08); rustle(fx,T(20,1.2),.6,.09,.1); squeak(T(20,2.3),.04,0,820)
# 21: the commercial again
muzak(T(21,0),T(21,2.22),.9,0,True); whoosh(pt,T(21,.32),.18,.25,-.1,True); x=ar(.56); u=x/.56; f=260+900*u**1.3; z=np.sign(np.sin(2*pi*np.cumsum(f/6)/SR)); put(pt,fade((bp(nz(len(x)),1200,7000)*(.55+.45*z)+.25*sweep(f*2)*(.5+.5*z))*(.5+.5*u),.01,.02),T(21,1.72),.60); thud(pt,T(21,2.27),.4,120); slap(pt,T(21,2.27),.4)
# 22 to 25: stock
squeak(T(22,.12),.06,0,860); squeak(T(22,1.55),.04,0,800); muzak(T(22,.0),T(23,0),.35,0)
whoosh(pt,T(23,.05),.3,.14,.4,True); cock(T(23,.40),.62,.1); [squeak(T(23,t),.04,0,900) for t in(.75,1.15)]
for t,g in((.15,.10),(.42,.10),(.70,.10)): rustle(pt,T(24,t),.22,g,.5-.5*t,1500)
ding(T(24,.72),420,.05,.4,.2); muzak(T(24,0),T(25,0),.5,16); pluck(T(25,0),1.3,28,.22,0,.2); x=ar(.04)
for o,f in((0,2600),(.05,1500)): put(pt,fade(np.sin(2*pi*f*x)*np.exp(-x*90)+.8*bp(nz(len(x)),1500,6000)*np.exp(-x*130),.0005,.01),T(25,2.62)+o,.46,.35)
pulse(T(25,1.0)*0+T(25,2.75),T(26,.55),1.,28,.26); pulse(T(26,.55),T(26,1.30),1.1,28,.19); rustle(pt,T(26,.80),.22,.13,-.2)
# 27, 28: sold
ding(T(27,.02),1568,.16,0,.8); ding(T(27,.10),2093,.16,0,1.2); muzak(T(27,0),T(28,0),1.05,0,True); muzak(T(28,0),T(28,3.85),.72,6,True)
for k in range(7): step_(pt,T(28,.25+.62*k),.13,.05*k)
squeak(T(28,1.1),.05,0,1000); squeak(T(28,2.35),.05,0,980); bell(T(28,3.70),.15,.1)
# 29: the book ends
for o,d,i in((0,.18,0),(.24,.18,3),(.48,1.4,0)): r,c=CH[i]; [epiano(T(29,.05+o),d,m+12,.055,(m-60)*.05) for m in c]; bass(T(29,.05+o),max(.25,d),r-12,.32); kick_(T(29,.05+o),.4); clap(T(29,.05+o),.14)
bell(T(29,1.55),.10,.1)
STINGS=[('bell',T(1,.1),T(1,.4)),('head',T(4,.55),T(4,1.1)),('crunch',T(10,.46),T(10,.62)),('plink',T(11,1.98),T(11,2.1)),('crunch 2',T(14,1.65),T(14,1.8)),('press',T(17,1.15),T(17,1.6)),('clunk',T(18,2.14),T(18,2.3)),('zip',T(21,1.75),T(21,2.2)),('tag gun',T(23,.4),T(23,.55)),('purse',T(25,2.62),T(25,2.75)),('sold',T(27,.1),T(27,.9))]
