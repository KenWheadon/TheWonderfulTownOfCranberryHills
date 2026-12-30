# SOLE MATES SHOES: a waltz for a music box and one violin that is crying as hard as he is. It stops when they look at each other.
from shots import HIT
BT=60/168
def sniff(t,g=.10,p=0.): x=ar(.13); put(fx,fade(bp(nz(len(x)),1500,6500)*(x/.13)**1.5,.01,.012),t,g,p)
for k in range(16): t=.05+rng.uniform(0,.45); thud(pt,T(1,t),.20*rng.uniform(.5,1),rng.uniform(110,190),rng.uniform(-.7,.7)); slap(pt,T(1,t),.20*rng.uniform(.4,1),rng.uniform(-.7,.7))
whoosh(pt,T(1,0),.5,.5,0,True); thud(pt,T(1,.06),.55,55); [thud(fx,T(1,o),.14,130,p) for o,p in((.9,-.5),(1.2,.6))]
whoosh(pt,T(2,-.02),.2,.42,-.2,True); ding(T(2,.17),1760,.10,-.2,.8); sniff(T(2,1.72))
for k in range(4): boing(T(3,.45*k+.02),190,.16,-.5+.12*k); step_(pt,T(3,.45*k+.44),.30,-.5+.12*k); boing(T(3,.45*k+.24),260,.13,.5-.12*k); step_(pt,T(3,.45*k+.22),.26,.5-.12*k)
whoosh(pt,T(4,0),.3,.45,0,True); thud(pt,T(4,.30),.4,75); wet(fx,T(4,.35),.18,3,.1,1.2)
x=ar(.16); put(pt,fade(bp(nz(len(x)),1200,5200)*np.sin(pi*x/.16)**2,.02,.03),T(5,.05),.30); [whoosh(pt,T(5,t),.32,.30,p) for t,p in((1.08,-.3),(1.2,.3))]; thud(pt,T(5,1.50),.75,58,-.5); slap(pt,T(5,1.50),.3,-.5); thud(pt,T(5,1.64),.62,70,.5); slap(pt,T(5,1.64),.26,.5)
# the curtains
[whoosh(pt,T(6,1.40),.42,.42,p,True) for p in(-.6,.6)]; [ding(T(6,1.42+.012*k),3100+rng.uniform(-500,700),.035,(-.6,.6)[k%2],.2) for k in range(14)]
for k in range(10): x=ar(.05); put(pt,fade(sweep(np.full(len(x),110.))*0+bp(nz(len(x)),200,900)*np.exp(-x*60),.001,.01),T(6,.10+.128*k),.16*(1+.05*k))       # a drum roll on a shoebox
STOP=T(6,2.62); sniff(T(6,3.45),.13)
whoosh(pt,T(7,.02),.2,.22,-.4,True); cock(T(7,.30),.42,-.4); hum(T(7,.18),.42,.14,.4); bang(T(7,HIT),2.0,-.3); zap(T(7,HIT-.05),.48,.75,.35); slump(T(7,HIT+.45),1.1,0,1.2); whoosh(fx,T(7,HIT+.24),.5,.16); flop(T(7,HIT+1.02),.28); ding(T(7,HIT+1.02),1568,.05,0,.5)
step_(pt,T(8,2.0),.12,.35); x=ar(.12); put(pt,fade(sweep(900+500*(x/.12))*np.sin(pi*x/.12)**2,.01,.02),T(8,2.02),.05,.35)       # new shoes squeak
CH=[(36,(64,67,72)),(33,(64,69,72)),(41,(65,69,72)),(43,(62,65,71))]
def waltz(a,b,first=0):
    k=0
    while a+k*BT<b-.05:
        t=a+k*BT; r,c=CH[(first+k//3)%4]
        if k%3==0: bass(t,min(BT*1.4,b-t),r,.24); kick_(t,.25)
        else: [box(t,m,.030,(m-68)*.05) for m in c]; brush(t,.04)
        k+=1
waltz(T(1,.42),STOP)
MEL=[(0,2.6,76,79),(3,1.8,81,None),(5,1,79,None),(6,2.7,77,76),(9,2.7,74,79),(12,2.6,76,84),(15,1.8,83,None),(17,1,81,None),(18,2.7,81,77),(21,2.7,79,71),(24,2.6,72,76),(27,1.8,81,None),(29,.9,79,None),(30,2.7,84,81)]
for o,d,m,to in MEL:
    t=T(1,.42)+o*BT
    if t<STOP-.1: violin(t,min(d*BT+.05,STOP-t),m,.050,.2,to)
x=ar(.30); f=hz(84)*2**(-2.2*(x/.30)**1.3); put(mu,fade(np.tanh(1.5*sum(sweep(f*h)/h for h in range(1,7)))*(1-x/.36),.004,.05),STOP,.07)      # the violin gives up
bass(T(7,.02),.5,31,.20); bass(T(8,.02),1.5,31,.20)
for o,d,c,b_ in((0,.2,(64,67,72),36),(.30,.2,(65,69,74),41),(.60,1.1,(64,67,72,76,79),36)): [box(T(9,.02+o),m,.07,(m-70)*.05) for m in c]; bass(T(9,.02+o),1.0 if o>.5 else .25,b_,.34); kick_(T(9,.02+o),.35)
violin(T(9,.60),1.1,79,.055,.2,84)
STINGS=[('boxes',T(1,.05),T(1,.35)),('two thuds',T(5,1.5),T(5,1.8)),('quiet',T(6,3.05),T(6,3.4)),('bang and zap',T(7,HIT),T(7,HIT+.2)),('slump',T(7,HIT+.5),T(7,HIT+.9)),('book',T(9,.6),T(9,1.))]
