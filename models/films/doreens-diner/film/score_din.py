# DOREEN'S DINER: a radio on a shelf, playing something slow that nobody asked for. The camera is in a hurry; the music is not. It stops when the menu goes down.
from shots import HIT
BT=60/92
def buzz(t,d,g=.02,p=0.): x=ar(d); f=(205+14*np.sin(2*pi*1.3*x)+9*np.sin(2*pi*7*x)); put(fx,fade(np.tanh(2*sweep(f)+sweep(f*2.02))*np.sin(pi*x/d)**.6,.05,.1),t,g*1.4,p)
whoosh(pt,T(1,0),.46,.5,0,True); thud(pt,T(1,.45),.45,60); [buzz(T(1,.5+.3*k),.7,.05,(-.5,.4,-.1)[k]) for k in range(3)]
whoosh(pt,T(2,0),.2,.4,0,True); thud(pt,T(2,.18),.35,90); x=ar(.2); ding(T(2,.19),1300,.07,.1,.3)
# the honey: glug, very slowly
for k,o in enumerate((.36,.56,.80,1.08,1.40)): x=ar(.22); put(pt,fade(sweep(170+60*k*.4+190*(x/.22)**1.6)*np.sin(pi*x/.22)**1.5+.12*bp(nz(len(x)),300,1400)*np.sin(pi*x/.22),.01,.05),T(3,o),.42*(1-.07*k),-.05)
[buzz(T(3,.1+.5*k),.8,.05,(-.4,.3,0)[k]) for k in range(3)]; whoosh(fx,T(3,0),.35,.18)
[buzz(T(4,.0+.22*k),.6,.09,(.4,.1,.5,.2,.3)[k]) for k in range(5)]; whoosh(pt,T(4,-.02),.16,.25)
whoosh(pt,T(5,.30),.75,.42,.2,True); buzz(T(5,0),.6,.08,-.3); x=ar(.55); put(fx,fade(bp(nz(len(x)),200,900)*np.sin(pi*x/.55)**2*(.6+.4*np.sin(2*pi*24*x)),.05,.1),T(5,.75),.16,-.4)
flop(T(6,.12),.55,0); slap(pt,T(6,.30),.35); whoosh(pt,T(6,2.60),.25,.22,-.2,True); cock(T(6,3.0),.40,-.2)
step_(fx,T(7,.12),.08); hum(T(8,.10),.98,.20)
zap(T(9,.25),.55,.72,0); wet(pt,T(9,.42),.6,8,-.4,1.1,.04); slump(T(9,.78),.8,-.35,.7); whoosh(fx,T(9,.7),.4,.14,-.3); flop(T(9,HIT+1.0),.42,-.35)
thud(pt,T(10,.0),.22,140); ding(T(10,1.02),2349,.34,.1,1.1)
CH=[((41,48),(57,60,64,67)),((38,45),(57,60,65)),((43,50),(58,62,65)),((36,43),(58,60,64))]     # F, Dm, Gm, C7
def lounge(a,b,first=0):
    k=0
    while a+k*BT/2<b-.05:
        t=a+k*BT/2; (r1,r2),c=CH[(first+k//4)%4]; sw=.06*(k%2)
        if k%4==0: bass(t,min(BT*.9,b-t),r1,.26); kick_(t,.25)
        if k%4==2: bass(t,min(BT*.9,b-t),r2,.22); brush(t,.09)
        if k%4 in(1,2): [epiano(t+sw,min(.9,b-t),m,.030,(m-62)*.05) for m in c]
        hat(t+sw,.028)
        k+=1
STOP=T(6,.10); lounge(T(1,.45),STOP)
for o,d,m in((0,.5,72),(1,.4,69),(1.5,.9,67),(3.2,.5,65),(4,1.0,67),(6.1,.4,70),(6.6,.4,69),(7.1,1.2,65),(9.1,.5,72),(9.6,.6,74),(10.5,.9,72)):
    t=T(1,.45)+o*BT
    if t+d*BT<STOP: pluck(t,d*BT+.35,m,.085,.35,.35); pluck(t+.03,d*BT+.3,m+.05,.05,-.35,.3)
x=ar(.30); put(mu,fade(sweep(300*np.exp(-x*8)+50)*.5+.4*bp(nz(len(x)),500,2600)*np.exp(-x*9),.002,.08),STOP,.22)
bass(T(6,2.62),.9,29,.20); bass(T(7,1.0),.4,29,.10)
lounge(T(10,1.02),T(11,0)-.02,0)
for o,d,c,b_ in((0,.18,(57,60,64),41),(.28,.16,(58,62,65),43),(.56,1.2,(57,60,64,67,72),41)): [epiano(T(11,.02+o),d+.3,m,.07,(m-64)*.04) for m in c]; bass(T(11,.02+o),1.0 if o>.5 else .25,b_,.36); kick_(T(11,.02+o),.4); brush(T(11,.02+o),.12)
slap(pt,T(11,.95),.14,.3)
STINGS=[('honey',T(3,.36),T(3,.6)),('quiet',T(6,1.65),T(6,1.8)),('zap',T(9,.25),T(9,.55)),('slump',T(9,.8),T(9,1.2)),('ding',T(10,1.02),T(10,1.15)),('book',T(11,.56),T(11,1.0))]
