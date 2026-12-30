# MELIKOI: a cheap spy jingle, twanging in E minor. It thinks it is cooler than it is. It stops when the statue turns its head.
from shots import HIT
BT=60/138; ST=BT/2
whoosh(pt,T(1,0),.45,.45,0,True); thud(pt,T(1,.44),.5,55); slap(pt,T(1,.44),.2)
whoosh(pt,T(2,-.02),.22,.45,0,True); thud(pt,T(2,.18),.45,72); slap(pt,T(2,.30),.35,.4); ding(T(2,1.16),2637,.10,.2,.7)
flop(T(3,.04),.30,-.2); hum(T(3,.10),.40,.14,.2); zap(T(3,.50),.42,.55,0); wet(pt,T(3,.62),.5,9,-.1,1.1,.04); slap(pt,T(3,.95),.2,-.1)
thud(pt,T(4,.02),.35,70); hum(T(5,.72),.32,.14,-.3); zap(T(5,1.04),.42,.60,0); slump(T(5,1.45),.55,.2,.6); whoosh(fx,T(5,1.5),.3,.25)
slap(pt,T(6,.02),.22,.2); [slap(pt,T(6,t),.16,-.2) for t in(1.0,1.92)]
# the statue: a stone sort of creak, and nothing else
x=ar(.42); put(pt,fade(bp(np.sign(np.sin(2*pi*np.cumsum(34+20*np.sin(pi*x/.42))/SR))*(.4+.6*rng.random(len(x))),300,2600)*np.sin(pi*x/.42)**.5,.02,.05),T(6,3.18),.16,.3)
whoosh(pt,T(7,0),.18,.25,.3,True); cock(T(7,.26)); bang(T(7,HIT),2.2); slump(T(7,HIT+.45),1.,-.2); whoosh(fx,T(7,HIT+.24),.5,.16,-.3); flop(T(7,HIT+.98),.42,-.2)
MUTE=T(6,3.04)
RIFF=[(0,40),(1,40),(2,43),(3,40),(4,46),(5,45),(6,43),(7,38)]; UP=[(0,45),(1,45),(2,48),(3,45),(4,51),(5,50),(6,48),(7,43)]
def jingle(a,b,riffs,horn=True):
    k=0
    while a+k*ST<b-.05:
        t=a+k*ST; r=riffs[(k//8)%len(riffs)]; m=r[k%8][1]; twang(t,min(.42,b-t),m+12,.20,-.25); bass(t,min(ST*.9,b-t),m,.24)
        if k%4==0: kick_(t,.45)
        if k%4==2: clap(t,.16)
        hat(t,.05); hat(t+ST/2,.03)
        if horn and k%8 in(0,3): chord3(t,(64,67,71) if r is RIFF else (64,69,72),.022,min(.16,b-t),brass)
        k+=1
jingle(T(1,.44),T(3,.48),[RIFF,RIFF,UP]); jingle(T(4,0),T(5,1.02),[RIFF,UP]); jingle(T(5,1.76),MUTE,[UP,RIFF,RIFF])
x=ar(.35); put(mu,fade(sweep(420*np.exp(-x*7)+50)*.5+.4*bp(nz(len(x)),500,2600)*np.exp(-x*9),.002,.08),MUTE,.20)
bass(T(7,.02),.5,28,.22); bass(T(8,.02),1.4,28,.24); bass(T(8,1.42),1.2,27,.16)
for o,d,c,b_ in((0,.16,(64,67,71),40),(.22,.14,(62,66,71),47),(.44,1.2,(64,67,71,75),40)): chord3(T(9,.03+o),c,.045,d,brass); bass(T(9,.03+o),.9 if o>.4 else .2,b_,.36); kick_(T(9,.03+o)); clap(T(9,.03+o),.18)
twang(T(9,.47),1.2,64,.22,.2); twang(T(9,.62),1.1,71,.16,-.2); twang(T(9,.77),.9,75,.14,.1)
STINGS=[('zap',T(3,.5),T(3,.8)),('quiet',T(6,3.65),T(6,4.0)),('bang',T(7,HIT),T(7,HIT+.2)),('slump',T(7,HIT+.5),T(7,HIT+.9)),('hat',T(7,HIT+.98),T(7,HIT+1.08)),('book',T(9,.44),T(9,.9))]
