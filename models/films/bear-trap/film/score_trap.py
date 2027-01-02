# BEAR TRAP: a tiptoe tune on plucked strings that stops dead when the cage lands. Every gummy bear he thinks of has a chord of its own.
from shots_trap import HITT,FALL,GT,KIN
BT=60/112
def clink(t,g=.16,p=.3): [ding(t+o,f,g*q,p,.28) for o,f,q in((0,2650,1.),(.012,3710,.6),(.045,2980,.5))]
def flap_(t,g=.3,p=.3): x=ar(.13); put(pt,fade(bp(nz(len(x)),350,3200)*(.5+.5*np.sin(2*pi*38*x))*np.exp(-x*16),.002,.03),t,g,p); slap(pt,t+.10,g*.6,p)
def munch(t,g=.14,p=0.): x=ar(.09); put(pt,fade(bp(nz(len(x)),250,1500)*np.sin(pi*x/.09)**2*(.5+.5*np.sin(2*pi*60*x)),.004,.02),t,g,p)
def rustle(t,g=.16,p=0.,d=.16): x=ar(d); put(pt,fade(bp(nz(len(x)),1800,7000)*np.sin(pi*x/d)**2,.01,.03),t,g,p)
def sniff(t,g=.25,p=0.): x=ar(.13); put(pt,fade(bp(nz(len(x)),1400,5200)*(x/.13)**1.2,.01,.015),t,g,p)
def gulp(t,g=.4,p=0.): x=ar(.17); put(pt,fade(sweep(150+260*np.sin(pi*x/.17)**2)*np.sin(pi*x/.17)**.7,.006,.04),t,g,p)
def slither(t,d,g=.3,p0=0.,p1=0.,f0=900,f1=900):
    """dry scales along something, faster in the middle"""
    x=ar(d); u=x/d; e=np.sin(pi*u)**.8; y=nz(len(x)); tick=.45+.55*np.abs(np.sin(pi*np.cumsum(14+26*e)/SR))**3; f=(f0*(1-u)+f1*u); y=bp(y,500,2600)*(1-u*(f1>f0)*.7)+bp(y,1600,6500)*(.35+.9*u*(f1>f0)); a=fade(y*e*tick,.02,.05)
    i=int(t*SR); pp=p0*(1-u)+p1*u; L=min(len(a),N-i); a=a[:L]*g; pp=pp[:L]; pt[i:i+L,0]+=a*(1-np.maximum(0,pp)); pt[i:i+L,1]+=a*(1+np.minimum(0,pp))
def squeak(t,d,g=.10,p=0.,f=620): x=ar(d); u=x/d; put(pt,fade(np.tanh(2*sweep(f*(1+.5*u+.09*np.sin(2*pi*7*x))))*np.sin(pi*u)**.6*(.6+.4*np.sign(np.sin(2*pi*33*x))),.02,.06),t,g,p)
def clang(t,g=1.,p=-.3):
    x=ar(2.4); y=sum(a*np.sin(2*pi*f*x+k)*np.exp(-x*q) for k,(f,a,q) in enumerate(((187,1.,2.6),(311,.9,3.0),(523,.8,3.4),(841,.6,4.2),(1327,.5,5.5),(2210,.35,8.),(3470,.25,12.)))); put(pt,fade(np.tanh(y*.9)+1.2*bp(nz(len(x)),600,7000)*np.exp(-x*50),.0005,.4),t,.55*g,p); thud(pt,t,1.0*g,48,p)
    for o,q in((.16,.30),(.27,.20),(.36,.12),(.43,.08)): ding(t+o,rng.uniform(700,1500),q*.5*g,p,.4)
def click_(t,g=.4,p=0.): x=ar(.05); put(pt,fade(bp(nz(len(x)),1500,6500)*np.exp(-x*130)+.5*np.sin(2*pi*2300*x)*np.exp(-x*90),.0004,.01),t,g,p); thud(pt,t+.005,g*.35,140,p)
# ---- what happens
[rustle(T(1,o),.06,0,.2) for o in(.3,.95,2.5)]
flop(T(2,.38),.16,-.1); squeak(T(2,1.7),.55,.030,0,410)
rustle(T(3,.85),.14,.2,.3); squeak(T(3,1.45),.25,.025,-.2,430)
flap_(T(4,.05),.26); whoosh(pt,T(4,.1),.35,.15,.1,True); [sniff(T(4,o),.26,.1) for o in(.80,1.0,1.17)]
slither(T(5,.0),3.15,.42,.35,-.35); boing(T(5,3.10),150,.10,-.3); [sniff(T(5,o),.22,-.35) for o in(3.35,3.60,3.82)]
whoosh(pt,T(6,.15),.5,.30,.2,True); thud(pt,T(6,1.02),.55,58,.2); slap(pt,T(6,1.03),.2,.2); [step_(pt,T(6,1.32+.27*k),.26,.2-.09*k) for k in range(6)]
flop(T(7,.45),.18,-.1); slither(T(7,.75),.72,.20,-.2,-.1); gulp(T(7,.68),.42); [munch(T(7,.95+.20*k),.22) for k in range(3)]
[munch(T(8,o),.20,-.2) for o in(.05,.22)]; whoosh(pt,T(8,FALL),HITT-FALL,.5,-.2,True); clang(T(8,HITT)); [munch(T(8,HITT+.40+.2*k),.15,-.2) for k in range(2)]
whoosh(pt,T(9,.0),.22,.28,.35,True)
click_(T(10,.34),.5); click_(T(10,.84),.35); clink(T(10,1.05),.10,.1); whoosh(pt,T(10,1.0),.3,.12,.1)
[rustle(T(11,.42+.09*k),.20,.2,.13) for k in range(7)]; clink(T(11,.50),.07,.2)
slither(T(13,1.15),1.40,.30,-.4,.2); slither(T(13,3.0),.62,.40,.2,-.4)
[munch(T(16,.08+.18*k),.13,-.15) for k in range(4)]; gulp(T(16,.78),.55,-.15); x=ar(.7); put(pt,fade(sweep(330*2**(-1.5*x/.7))*np.sin(pi*x/.7)**.6,.03,.1),T(16,.82),.10,-.15)
ding(T(18,.24),3100,.05,0,.15); ding(T(18,1.74),2500,.04,0,.15)
slither(T(20,.0),1.65,.26,-.5,.3); slither(T(20,2.85),1.1,.22,.3,.5)
for k,a in enumerate(GT): rustle(T(21,a-.16),.26,.35,.2); munch(T(21,a-.05),.24,.35); gulp(T(21,a+.03),.38,.3-.1*k)
slither(T(22,.95),.8,.16,.2,.2); clink(T(22,.66),.22,.1); rustle(T(22,.1),.08,.1)
slither(T(23,.2),1.2,.20,-.2,.3); clink(T(23,1.3),.06,.3)
slither(T(25,.0),1.0,.20,.3,-.1); clink(T(25,KIN),.10,-.1); click_(T(25,KIN+.32),.55,-.1); click_(T(25,1.55),.40,-.1); thud(pt,T(25,1.86),.35,120,-.1); clink(T(25,1.87),.14,-.1); squeak(T(25,2.0),.92,.075,0,520)
slither(T(26,1.70),2.25,.55,.2,.15,800,2600); [step_(fx,T(26,.2+.3*k),.05,.3) for k in range(4)]
whoosh(pt,T(27,.16),.25,.14,.1); flap_(T(27,.38),.42,.05)
squeak(T(28,.25),.7,.030,-.3,470)
ding(T(29,.12),1480,.08,.2,.7)
# ---- the tiptoe tune: a bass on the beat, a high string just after it
RT=[45,52,50,52,45,52,48,47]; HI=[(69,72,76),(69,72,76),(69,74,77),(68,71,76)]
def tiptoe(a,b,lead=True,g=1.,half=False):
    k=0
    while a+k*BT<b-.05:
        t=a+k*BT; L=min(BT*.8,b-t); bass(t,min(.34,L),RT[k%8]-(0 if k%2 else 12),.17*g); 
        if t+BT/2<b-.04: [pluck(t+BT/2,min(.20,b-t-BT/2),m,.045*g,.25) for m in HI[(k//2)%4]]; brush(t+BT/2,.030*g)
        k+=1
    if lead:
        for o,m in[(0,76),(1.5,77),(2,76),(3,72),(4.5,74),(5,72),(6,71),(7,68),(8,69),(9.5,72),(10,76),(11,81),(12,80),(13.5,76),(14,77),(15,76)]:
            for r in range(4):
                t=a+(o+16*r)*BT
                if t<b-.05: pluck(t,min(.34,b-t),m,.085*g,-.15)
tiptoe(T(1,.10),T(8,HITT)-.02)
# ---- thinking of a gummy bear
def dream(t,ms,d,g=1.,lo=41): [epiano(t+.05*i,d,m,.055*g,(i-1.5)*.25) for i,m in enumerate(ms)]; [box(t+.30+.16*i,m+12,.026*g,(-.5,.5)[i%2]) for i,m in enumerate(ms)]; x=ar(d); put(mu,fade(np.sin(2*pi*hz(lo)*x)*np.sin(pi*x/d)**.5,.15,.3),t,.11*g)
dream(T(15),(65,69,72,76,79),2.6,1.,41); dream(T(19),(67,71,74,78,81),3.3,1.,43); dream(T(24),(67,71,74,78,81),.9,.8,43); ding(T(24,.62),hz(88),.10,.3,.8,mu); dream(T(24,.62),(69,73,76,80,83),1.7,1.,45); flop(T(24,.60),.14,.3)
# ---- and out
tiptoe(T(20,.0),T(24)-.03,True,.85); tiptoe(T(25,.0),T(27,.45),True,.95)
dream(T(30),(65,69,72,76,79),4.,1.05,41)
for o,c,b_ in((0,(69,72,76),45),(BT,(68,71,76),40),(2*BT,(69,73,76,81),33)): [pluck(T(31,.05+o),.9 if o>BT else .25,m,.075,(m-72)*.05) for m in c]; bass(T(31,.05+o),1.1 if o>BT else .3,b_,.28)
gulp(T(31,2.35),.28)
STINGS=[('clang',T(8,HITT),T(8,HITT)+.3),('slither',T(5,1.2),T(5,1.8)),('dream',T(15,.3),T(15,.9)),('jar',T(21,1.0),T(21,1.5)),('home',T(26,2.4),T(26,3.2)),('flap',T(27,.35),T(27,.6))]
HUSH=[(T(4,1.34),T(4,2.75),.35),(T(21,.40),T(21,1.34),.28)]   # 'Gummy bear.' and 'Lime.'
