# TRACKSUIT SUITS: cheap 1990s sportswear dance music, and a vacuum cleaner that is a fish. It all dies when the jar is empty. The rest happens in silence.
from shots import HIT
BT=60/140
def vac(b,t,d,g=.3,p=.3,end=False):
    """a vacuum cleaner, with gummy bears rattling through the hose"""
    x=ar(d); w=1+.05*np.sin(2*pi*1.9*x)+(0 if not end else -.75*np.clip((x-d+.5)/.5,0,1)); y=.5*np.tanh(1.8*sweep(118*w)+1.2*sweep(237*w)+.6*sweep(474*w))+.9*bp(nz(len(x)),500,3200)*(1+.3*np.sin(2*pi*1.9*x)); put(b,fade(y,.03,.12 if not end else .3),t,g,p)
    for k in range(int(d*17)): slap(b,t+rng.uniform(0,d-.1),g*rng.uniform(.5,1.3),p+rng.uniform(-.2,.2))
# 1 the rail bursts
whoosh(pt,T(1,0),.45,.5,0,True); slap(pt,T(1,.06),.5); thud(pt,T(1,.06),.6,60)
for k in range(9): x=ar(.10); put(pt,fade(bp(nz(len(x)),2200,8000)*np.exp(-x*45),.001,.02),T(1,.06+.03*k),.16,-.7+.17*k); ding(T(1,.08+.03*k),2400+170*k,.035,-.7+.17*k,.3)
for t in(.9,1.3,1.62): thud(fx,T(1,t),.12,120,rng.uniform(-.5,.5))
# 2
whoosh(pt,T(2,1.40),.32,.35,.2,True)
# 3 the zip
whoosh(pt,T(3,.34),.2,.25,-.2,True); x=ar(.56); u=x/.56; f=260+900*u**1.3; z=np.sign(np.sin(2*pi*np.cumsum(f/6)/SR)); put(pt,fade((bp(nz(len(x)),1200,7000)*(.55+.45*z)+.25*sweep(f*2)*(.5+.5*z))*(.5+.5*u),.01,.02),T(3,1.58),.55); thud(pt,T(3,2.14),.35,120); slap(pt,T(3,2.14),.35)
# 4, 5 the eel
vac(fx,T(4,0),D['S04']['s'],.13,.45); vac(pt,T(5,0),D['S05']['s'],.34,.1); whoosh(pt,T(4,2.5),.4,.25,.3,True)
# 6 the jar is empty
STOP=T(6,0); vac(pt,STOP,.55,.26,.1,True); ding(T(6,.62),1480,.07,.1,.9); x=ar(.5); put(pt,fade(bp(nz(len(x)),300,1400)*np.sin(pi*x/.5)**2,.05,.1),T(6,1.05),.05)
# 7 the bear
for k,m in enumerate((76,79,83,88)): box(T(7,.05+.07*k),m,.050,-.3+.2*k)
x=ar(1.6); put(mu,fade(sum(np.sin(2*pi*hz(m)*x*(1+.0015*np.sin(2*pi*4*x))) for m in(64,67,71))*np.sin(pi*x/1.6)**.7,.2,.3),T(7,.05),.022)
# 8 quiet, then not
x=ar(.12); put(pt,fade(sweep(520+160*np.sin(pi*x/.12))*np.sin(pi*x/.12)**2,.01,.02),T(8,.86),.022,-.45); cock(T(8,1.16),.40,-.45); bang(T(8,HIT),2.0,-.3); slump(T(8,HIT+.40),1.1,0,1.2); whoosh(fx,T(8,HIT+.30),.45,.16); flop(T(8,HIT+.84),.50,.1); flop(T(8,HIT+.93),.28,.2)
# 9
cock(T(9,1.82),.10,-.2)
# 10 slurp, chew
wet(pt,T(10,.05),.25,5,.1,1.1); x=ar(.72); u=x/.72; put(pt,fade((bp(nz(len(x)),700,3800)*(.55+.45*np.sin(2*pi*(24+30*u)*x))+.45*sweep(260+1100*u**2)*(.5+.5*np.sin(2*pi*33*x)))*np.sin(pi*u**1.4),.03,.03),T(10,.72),.42,.1); slap(pt,T(10,1.40),.25,.1)
for k in range(4): wet(pt,T(10,1.48+.12*k),.14,2,.1,1.4)
x=ar(.16); put(pt,fade(sweep(210-110*(x/.16))*np.sin(pi*x/.16)**2,.01,.02),T(10,2.92),.22,.1)
# the music: four bars round and round
CH=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))]; LEAD=[81,None,81,84,None,83,81,79, 77,None,77,81,None,79,77,76, 76,None,79,84,None,83,84,86, 83,None,79,83,None,86,83,79]
def lead(t,d,m,g=.035): x=ar(d); f=hz(m); y=sum(np.sign(np.sin(2*pi*f*q*x))*.5 for q in(1,1.006,.994)); put(mu,fade(lp(y,5200)*np.exp(-x*5),.003,.03),t,g,.15)
A0=T(1,.10); k=0
while A0+k*BT/2<STOP-.03:
    t=A0+k*BT/2; r,c=CH[(k//8)%4]
    if k%2==0: kick_(t,.50)
    else: bass(t,BT*.48,r-12,.32); hat(t,.07,.07); [lead(t,BT*.4,m,.012) for m in c]
    if k%4==2: clap(t,.20)
    hat(t+BT/4,.03)
    m=LEAD[k%32]
    if m: lead(t,BT*.55,m-12,.034)
    k+=1
x=ar(.55); f=hz(69)*2**(-2.6*(x/.55)**1.2); put(mu,fade(np.tanh(1.4*sum(sweep(f*h)/h for h in range(1,8)))*(1-x/.6),.004,.08),STOP,.08)     # somebody pulls the plug
for o,d,i in((0,.18,0),(.26,.18,3),(.52,1.2,0)): r,c=CH[i]; [lead(T(11,.04+o),d,m+12,.034) for m in c]; bass(T(11,.04+o),max(.25,d),r-12,.38); kick_(T(11,.04+o),.5); clap(T(11,.04+o),.16)
STINGS=[('burst',T(1,.05),T(1,.3)),('zip',T(3,1.7),T(3,2.1)),('vacuum',T(5,.2),T(5,1.7)),('quiet',T(8,1.35),T(8,1.7)),('bang',T(8,HIT),T(8,HIT+.2)),('slump',T(8,HIT+.45),T(8,HIT+.85)),('slurp',T(10,.8),T(10,1.3)),('book',T(11,.5),T(11,.9))]

mu*=.80
mu[int(T(1,.20)*SR):int(T(1,1.72)*SR)]*=.35; pt[int(T(1,.30)*SR):int(T(1,1.72)*SR)]*=.25; fx[int(T(1,.30)*SR):int(T(1,1.72)*SR)]*=.4     # the name of the shop has to be heard on a phone
