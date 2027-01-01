# GUMMY BEAR EMPORIUM: a cheap, far too happy shop jingle (toy box, bass, handclaps) that trips each time something is stolen. Dead stop when the next customer arrives.
from shots_gum import HIT
BT=60/176
def clink(t,g=.16,p=.3): [ding(t+o,f,g*q,p,.28) for o,f,q in((0,2650,1.),(.012,3710,.6),(.045,2980,.5))]
def snatch(t,p=.35,g=1.): whoosh(pt,t-.14,.16,.24*g,p,True); clink(t,.13*g,p); whoosh(fx,t+.05,.16,.18*g,p)
def flap_(t,g=.3,p=.3): x=ar(.13); put(pt,fade(bp(nz(len(x)),350,3200)*(.5+.5*np.sin(2*pi*38*x))*np.exp(-x*16),.002,.03),t,g,p); slap(pt,t+.10,g*.6,p)
def munch(t,g=.14,p=.4): x=ar(.09); put(pt,fade(bp(nz(len(x)),250,1500)*np.sin(pi*x/.09)**2*(.5+.5*np.sin(2*pi*60*x)),.004,.02),t,g,p)
def rustle(t,g=.16,p=0.): x=ar(.16); put(pt,fade(bp(nz(len(x)),1800,7000)*np.sin(pi*x/.16)**2,.01,.03),t,g,p)
# 1: out of the counter
thud(pt,T(1,.05),.6,62); slap(pt,T(1,.05),.35); whoosh(pt,T(1,0),.3,.45,0,True); [flop(T(1,.55+rng.uniform(0,.75)),.07*rng.uniform(.5,1),rng.uniform(-.7,.7)) for k in range(16)]
# 2, 3, 4: the arms. Times come from the shot list, so they cannot drift
for n in(2,3,4,5,6,9):
    for a in D['S%02d'%n]['world'].get('arms',[]):
        for j in a['jobs']:
            p=-.25 if a['kind']=='claw' and n in(3,) else .4; t=T(n,j['t'])
            if isinstance(j['what'],int): snatch(t,p,1. if n<4 else .8)
            elif j['what']=='buck': whoosh(pt,t-.16,.18,.25,.1,True); rustle(t,.34,.1)
            elif j['what']=='last': whoosh(pt,t-.16,.18,.28,.2,True); boing(t,330,.16,.15)
            else: whoosh(pt,t-.22,.25,.3,.3,True); slap(pt,t,.4,.3); rustle(t+.03,.25,.3); whoosh(pt,t+.24,.3,.3,.3)
flap_(T(2,.37)); flap_(T(2,1.42),.26); flap_(T(3,.02)); flap_(T(3,1.50),.42,.0)
[rustle(T(4,.02+.37*k),.06,(-.4,.4)[k%2]) for k in range(6)]
# 7: silence, and one dollar
flap_(T(7,.07),.28,.25); rustle(T(7,.22),.10,.2); cock(T(7,3.66),.42,.3); bang(T(7,HIT),2.0,.2); slump(T(7,HIT+.16),1.1,-.3,1.1); ding(T(7,HIT+1.0),1900,.06,-.3,.5)
# 8: two thieves, chewing
flap_(T(8,.57),.24,.4); [munch(T(8,.92+.235*k),.34 if k%2 else .42,.45 if k%2 else .3) for k in range(8)]
# ---- the jingle
CH=[(36,(64,67,72)),(33,(64,69,72)),(41,(65,69,72)),(43,(65,67,71))]
A0=T(1,.30); STOP=T(6,1.95)
k=0
while A0+k*BT<STOP-.04:
    t=A0+k*BT; r,c=CH[(k//4)%4]; L=min(BT*.9,STOP-t)
    bass(t,L,r if k%2==0 else r+7,.24); kick_(t,.30)
    if k%2: clap(t,.10)
    if t+BT/2<STOP: [box(t+BT/2,m,.020,(m-68)*.05) for m in c]; hat(t+BT/2,.05)
    k+=1
MEL=[(0,79),(1,76),(1.5,76),(2,79),(3,84),(4,81),(5,79),(6,76),(8,77),(9,81),(9.5,81),(10,84),(11,81),(12,79),(12.5,79),(13,77),(14,74),(15,71)]
for bar in range(3):
    for o,m in MEL:
        t=A0+(bar*16+o)*BT
        if t<STOP-.03: box(t,m+(12 if bar==1 else 0),.060,.15); pluck(t,min(.25,STOP-t),m-12,.05,-.2)
x=ar(.42); put(mu,fade(np.tanh(1.5*sum(sweep(hz(79)*2**(-2.4*(x/.42)**1.3)*h)/h for h in(1,2,3)))*(1-x/.5),.004,.05),STOP,.055)      # the jingle is stolen too
# 9: the sting
for o,d,c,b_ in((0,.2,(64,67,72),36),(.30,.2,(65,69,74),41),(.60,.85,(64,67,72,76,79),36)): [box(T(9,.02+o),m,.07,(m-70)*.05) for m in c]; bass(T(9,.02+o),.85 if o>.5 else .25,b_,.34); kick_(T(9,.02+o),.35)
bass(T(8,.02),1.2,31,.18)
STINGS=[('burst',T(1,.05),T(1,.25)),('claw takes a jar',T(2,.8),T(2,1.)),('clinks',T(3,.24),T(3,1.3)),('bear taken',T(6,1.9),T(6,2.1)),('quiet',T(7,2.02),T(7,2.25)),('bang',T(7,HIT),T(7,HIT+.2)),('chewing',T(8,2.4),T(8,2.65)),('book',T(9,.6),T(9,1.))]
