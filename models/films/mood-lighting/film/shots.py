"""MOOD LIGHTING. 24 pictures a second, metres and seconds.
r Fat Rat, t Disco Toad; o the man with the lighter, n Nana, c b k the fire crew (k is Kevin), h the clerk, p the police, s the snail (never says a word).
yaw 0 faces -Y (the camera), 90 faces +X, -90 faces -X, 180 faces away."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
from shots_job import ev, H, hands, P, at, looks, C, up, ramp, on, one, clasp, wide
import json, os
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; SEAT=-.42; crew=dict
def sit(t,s,G,P_):
    for S_ in('Left','Right'): r=Matrix.Rotation(math.radians(-84),3,'X'); s._turn(G,P_,S_+'UpLeg',r); s._turn(G,P_,S_+'Leg',r.inverted())
def TR(p,yaw=0,x=0,y=0): return Matrix.Translation(V(p))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(x),4,'X')@Matrix.Rotation(math.radians(y),4,'Y')
fix=lambda *a,**k:(lambda t,R,M=TR(*a,**k):M)
held=lambda w,S_='Right',M=Matrix():(lambda t,R:R.A[w].grip(S_,t)@M)
def two(w,off=(0,0,0),yaw=0,x=0):
    """something held between both hands, upright"""
    def f(t,R): a=R.A[w]; g=(a.grip('Left',t).translation+a.grip('Right',t).translation)/2; W=a.world(t).to_quaternion().to_matrix().to_4x4(); M=W@TR((0,0,0),yaw,x); M.translation=g+W.to_3x3()@V(off); return M
    return f
def walk(x0,y0,yaw,v,t0=-9,t1=99,**k):
    a=math.radians(yaw); d=V((sin(a),-cos(a),0))
    def f(t): u=v*(min(t,t1)-max(0,t0)) if t>t0 else 0; return (x0+d.x*u,y0+d.y*u,yaw)
    q=dict(clip='07_01',at=(x0,y0),yaw=yaw,path=f,time=lambda t:.35+(((min(t,t1)-max(0,t0)) if t>t0 else 0)*v/1.36)%2.18,t0=0,pin=True,lean=lambda t:(2,0),face={}); q.update(k); return q
rest=hands(L=H((.13,.30,-.27),(-.8,.35,-.3),(0,-.4,-1),22,pole=(1,-.2,-.5)),R=H((.13,.30,-.27),(-.8,.35,-.3),(0,-.4,-1),22,pole=(1,-.2,-.5)))      # on the belly
belly=hands(L=H((.10,.33,-.14),(-.9,.25,-.1),(0,-1,-.3),14,pole=(1,-.2,-.6)),R=H((.10,.33,-.14),(-.9,.25,-.1),(0,-1,-.3),14,pole=(1,-.2,-.6)))
arms=hands(L=H((.23,.26,-.26),(.05,1,-.05),(0,0,-1),14,pole=(1,-.3,-.4)),R=H((.23,.26,-.26),(.05,1,-.05),(0,0,-1),14,pole=(1,-.3,-.4)))        # on the arms of the chair
RX,TX=(-1.02,.50),(1.02,.50); 
def rat(**k): d=P(*RX,18,0,z=SEAT,post=sit,lean=-3.,hands=rest); d.update(k); return d
def toad(**k): d=P(*TX,-18,1.3,z=SEAT,post=sit,lean=-3.,hands=arms); d.update(k); return d
CAN=V((0,.55,.60)); WK=CAN+V((0,0,.214)); AT_R,AT_T=(-.93,.2,1.12),(.93,.2,1.10)
candle=('candle',fix(CAN,150)); shut=('book',two('r',(0,-.06,.07),0,-62)); 
def BK(up_=(0,-.045,.11)): return ('openbook',two('r',up_,180,-14))
def flame(p,h=.070,w=.030,t0=-9,t1=99): return dict(p=p,h=h,w=w,on=(t0,t1))
spots=lambda k=1.,**q:dict(k=k,**q)
WARM=flame(WK)
reading=hands(L=H((.13,.40,-.22),(-.25,.55,.75),(-.55,-.80,.2),34,pole=(1,-.2,-.6)),R=H((.13,.40,-.22),(-.25,.55,.75),(-.55,-.80,.2),34,pole=(1,-.2,-.6)))
HYD=V((4.55,.42,.42))
ST=dict(r=(-.55,1.15),t=(-1.25,1.50))
SHOTS=[
 dict(id='S01',s=4.8,set='home',board=[2.4],name='A lovely book',size='Wide',vo=[('r1',1.3)],
  what='Evening. Fat Rat and Disco Toad in their armchairs, a book, a candle. "Tonight, I read a lovely book." Behind them the snail is leaving with a box: MATCHBOOKS, ALL OF THEM.',
  who=dict(r=rat(look=looks((0,(-.6,-1.2,.7)),(1.1,(.1,-2.5,1.3))),face=dict(smile=[[0,.4],[1.5,.7]])),t=toad(look=looks((0,(.1,-2,1.1)),(1.6,AT_R)),face=dict(smile=[[0,.6]]))),
  snail=dict(at=(-.62,1.62),yaw=90,v=.075),spots=spots(1.),props=[candle,shut],cam=C([[0,[0,-3.25,1.32]],[4.8,[0,-2.95,1.28]]],(0,.6,1.0),29,(0,.4,1.1))),
 dict(id='S02',s=2.7,set='home',board=[1.2],name='By candlelight',size='Close-up',vo=[('t1',.65)],
  what='Disco Toad, dreaming. "By candlelight."',
  who=dict(t=toad(look=looks((0,AT_R),(.45,(.0,.3,.92))),face=dict(smile=[[0,.8]],blink=[[0,0],[1.9,0],[2.1,.7],[2.7,.7]]))),spots=spots(1.),props=[candle],cam=C((.42,-1.02,1.20),(.93,.42,1.10),44,'t',4.)),
 dict(id='S03',s=4.0,set='home',board=[2.2],name='We are out',size='Close-up',vo=[('r2',1.15)],
  what='Fat Rat pats every pocket. There are not many. "We are out of matchbooks."',
  who=dict(r=rat(look=looks((0,(-1.,-.6,.6)),(1.0,(.6,-1.0,1.18))),face=dict(shock=[[0,0],[.6,.5],[1.4,.2]],sad=[[1.0,0],[1.5,.9]]),hands=hands(L=H(lambda t:(.17+.02*sin(t*3),.27,-.02-.16*S((t-.35)/.2)-.03*abs(sin(t*13))*(t<1.)),(-.8,.3,-.2),(0,-1,-.2),12,pole=(1,-.2,-.5)),R=H(lambda t:(.17,.27,-.20+.18*S((t-.4)/.2)-.03*abs(cos(t*13))*(t<1.)),(-.8,.3,-.2),(0,-1,-.2),12,pole=(1,-.2,-.5))))),
  spots=spots(1.),props=[candle],cam=C((-.40,-1.08,1.18),(-.93,.42,1.07),40,'r',4.)),
 dict(id='S04',s=3.8,set='home',board=[2.2],name='So dark in here',size='Medium',vo=[('t2',.95)],
  what='Disco Toad looks round the room. He is lighting up all of it. "And it\'s so dark in here."',
  who=dict(r=rat(look=looks((0,AT_T),(2.9,(.0,-1.2,.9))),lean=lambda t:(-3+3*sin(max(0,t-2.8)*9)*(2.8<t<3.6),0),face=dict(sad=[[0,.8]],squint=[[0,.4]])),t=toad(look=looks((0,(1.6,-1.,2.2)),(.9,(-.6,-1.2,1.7)),(2.3,AT_R)),face=dict(shock=[[0,.2]],frown=[[0,.6]]))),
  spots=spots(2.4,rate=46),props=[candle],cam=C((0,-2.55,1.22),(0,.5,1.04),36,(0,.3,1.1))),
 dict(id='S05',s=6.0,set='day',board=[1.2,3.6],name='Do you have a matchbook?',size='Medium wide',vo=[('r3',2.15)],title=(.1,2.0),
  what='Main Street, the next day. Title. "Excuse me. Do you have a matchbook?" The snail goes by behind them with the box.',
  who=dict(o=P(.62,1.15,-78,.4,look=looks((0,(.2,-.6,1.2)),(2.6,(-.5,1.1,1.55))),face=dict(smile=[[2.8,.0],[3.4,.7]]),hands=clasp),
   r=walk(-3.35,1.05,90,1.36,t1=2.05,look=at((.6,1.1,1.6)),face=dict(smile=[[0,.4]]),hands=belly),t=walk(-4.15,1.42,90,1.36,t1=2.12,look=at((.6,1.1,1.6)),face=dict(smile=[[0,.5]]))),
  snail=dict(at=(-1.1,1.86),yaw=90,v=.12),spots=spots(.8),cam=C((-.35,-3.3,1.45),(-.30,1.2,1.28),36,(-.3,1.1,1.4))),
 dict(id='S06',s=3.5,set='day',board=[2.4],name='I have a lighter',size='Close-up',vo=[('o1',.35)],
  what='"I have a lighter." Click. He is very happy to help.',
  who=dict(o=P(.62,1.15,-78,.4,look=at((-.6,1.0,1.62)),face=dict(smile=[[0,.8]]),hands=hands(R=H(lambda t:(.16,.36,-.10+.16*S((t-.9)/.4)),(-.25,.75,.6),(-.9,-.2,.1),52,pole=(.8,-.2,-.8))))),
  props=[('lighter',held('o','Right',TR((0,0,.055))))],flames=[flame(lambda t,R:R.A['o'].grip('Right',t)@V((-.012,0,.135)),.060,.026,1.75)],cam=C((-.42,-.02,1.56),(.52,1.12,1.50),44,'o',4.)),
 dict(id='S07',s=3.6,set='day',board=[2.0],name='No ambiance',size='Close-up',vo=[('t3',1.35)],
  what='They look at the flame for a long time. "No ambiance."',
  who=dict(o=P(.62,1.15,-78,.4,look=at((-.6,1.0,1.62)),face=dict(smile=[[0,.8]]),hands=hands(R=H((.16,.36,.06),(-.25,.75,.6),(-.9,-.2,.1),52,pole=(.8,-.2,-.8)))),r=P(-.55,1.05,72,0,look=looks((0,(.28,1.1,1.55)),(2.7,(.5,.9,1.7))),face=dict(sad=[[0,.2],[1.8,.8]]),hands=belly),t=P(-1.10,.62,74,1.3,look=looks((0,(.28,1.1,1.55)),(1.2,(.5,.9,1.65))),face=dict(frown=[[1.,0],[1.4,.8]]),lean=lambda t:(2,6*sin((t-1.2)*7)*(1.2<t<2.5)))),
  props=[('lighter',held('o','Right',TR((0,0,.055))))],flames=[flame(lambda t,R:R.A['o'].grip('Right',t)@V((-.012,0,.135)),.060,.026)],spots=spots(.5),cam=C((.55,-.85,1.55),(-.52,1.05,1.46),40,'r',5.)),
 dict(id='S08',s=5.8,set='day',board=[1.6,4.2],name='A blowtorch, dear',size='Medium',vo=[('r4',2.0),('n1',3.95)],
  what='Nana has something in her purse. FWOOOSH. "Is that a matchbook?" "It\'s a blowtorch, dear."',
  who=dict(r=P(-5.75,1.10,72,0,look=at((-4.4,.9,1.12)),face=dict(smile=[[0,.4],[1.0,.1]],shock=[[.9,0],[1.05,.6],[2.,.1]]),hands=belly),t=P(-6.32,1.50,68,1.3,look=at((-4.4,.9,1.15)),face=dict(shock=[[.9,0],[1.05,.8],[2.,.2]])),
   n=P(-4.30,.95,-76,.5,look=at((-5.75,1.0,1.55)),face=dict(smile=[[0,.6]]),hands=hands(R=H(lambda t:(.15,.33,-.20+.24*S((t-.15)/.45)),(-.15,.8,.35),(-1,-.1,0),44,pole=(.8,-.2,-.8)),L=H((.24,.12,-.24),(.1,.5,-.8),(-1,0,0),60)))),
  props=[('torch',lambda t,R:TR(R.A['n'].grip('Right',t).translation,-76,-6)),('purse',lambda t,R:TR(R.A['n'].grip('Left',t).translation,10))],blow=dict(t0=.95),spots=spots(.5),cam=C((-5.18,-2.55,1.30),(-5.22,1.1,1.20),40,(-5.4,1.0,1.3))),
 dict(id='S09',s=2.6,set='day',board=[1.2],name='So close',size='Close-up',vo=[('t4',.85)],
  what='Disco Toad, in the light of a very large blue flame. "So close."',
  who=dict(t=P(-6.32,1.40,40,1.3,look=looks((0,(-5.2,.4,1.4)),(.7,(-5.5,-.9,1.6))),face=dict(sad=[[0,0]],frown=[[0,.8]]))),spots=spots(.5),blue=V((-5.5,.7,1.35)),cam=C((-5.72,.10,1.62),(-6.28,1.36,1.52),46,'t',4.)),
 dict(id='S10',s=5.2,set='day',board=[2.6],name='We\'ll light anything',size='Medium wide',vo=[('c1',.45)],
  what='The fire department heard. "You want something lit? We\'ll light ANYTHING on fire!"',
  who=dict(c=P(2.10,1.25,-30,0,face=dict(smile=[[0,.6]],shock=[[2.1,0],[2.4,.4]]),look=at((1.1,-.2,1.6)),fire=dict(aim=(2.7,-.9,1.5),up=up([0,0],[1.9,0],[2.3,.6],[5,.6])),water=dict()),b=P(3.05,1.60,-22,1.2,look=at((1.2,-.2,1.6)),fire=dict(),water=dict()),k=P(1.22,1.85,-14,2.,face=dict(smile=[[0,.9]]),look=at((.9,-.2,1.6)),fire=dict(),water=dict()),
   r=P(.36,.12,140,0,look=at((2.1,1.2,1.7)),hands=belly),t=P(-.30,.42,126,1.3,look=at((2.1,1.2,1.7)))),
  jets=[('c','fire',[(2.95,3.9)],1.7)],spots=spots(.5),cam=C((.75,-3.1,1.55),(1.28,1.1,1.42),30,'c',7.)),
 dict(id='S11',s=3.6,set='day',board=[.6,2.4],name='Hydrant',size='Wide',vo=[('c2',.04)],
  what='"Hydrant!" The hydrant is on fire.',
  who=dict(c=P(3.05,1.0,82,0,face=dict(smile=[[0,.8]]),look=at(HYD),fire=dict(aim=HYD,up=up([0,.3],[.5,1])),water=dict()),b=P(2.35,1.75,60,1.2,look=at(HYD),fire=dict(),water=dict()),k=P(5.75,1.5,-60,2.,face=dict(smile=[[0,.9]]),look=at(HYD),fire=dict(),water=dict()),r=P(1.55,.95,86,0,look=at(HYD),face=dict(shock=[[1.2,0],[1.5,.6]]),hands=belly),t=P(.95,1.40,80,1.3,look=at(HYD),face=dict(shock=[[1.2,0],[1.5,.6]]))),
  jets=[('c','fire',[(.95,2.0)],1.35)],whoomp=[((4.5,.35,.5),1.15,1.1)],fires=[((4.55,.42,.05),.75,1.5,1.2),((4.42,.36,.30),.5,1.0,1.3),((4.68,.40,.30),.5,.9,1.3)],spots=spots(.5),cam=C((3.35,-3.9,1.35),(3.35,1.0,1.12),31,(3.4,.8,1.2))),
 dict(id='S12',s=4.4,set='day',board=[.8,3.2],name='Kevin',size='Medium',vo=[('c3',.06),('k1',2.55)],
  what='"Kevin!" Kevin is on fire. "Thanks, Chief!"',
  who=dict(c=P(3.95,1.15,88,0,face=dict(smile=[[0,.8]]),look=at((5.2,1.2,1.6)),fire=dict(aim=(5.15,1.2,1.35),up=up([0,.4],[.5,1],[2.2,1],[2.7,0])),water=dict()),b=P(4.62,2.15,20,1.2,look=at((4.4,-2,1.5)),fire=dict(),water=dict()),
   k=P(5.28,1.15,-58,2.,face=dict(smile=[[0,.8],[2.2,1.]]),look=looks((0,(3.95,1.1,1.6)),(3.9,(4.4,-2,1.5))),fire=dict(),water=dict(),burn=ramp(1.15,1.9))),
  jets=[('c','fire',[(.95,1.9)],.95)],whoomp=[((5.1,1.05,1.2),1.2,1.0)],fires=[((4.55,.42,.05),.0,.0,-1)],cam=C((4.55,-2.35,1.45),(4.62,1.2,1.36),40,(4.6,1.1,1.5))),
 dict(id='S13',s=4.6,set='day',board=[2.4],name='For the ambiance',size='Medium close',vo=[('r5',.6)],soot=True,
  what='Fat Rat and Disco Toad, slightly burnt. "We need a matchbook. For the ambiance."',
  who=dict(r=P(1.45,.95,34,0,look=at((2.9,-.6,1.68)),face=dict(sad=[[0,.6]]),hands=clasp,soot=lambda t:.75),t=P(.86,1.30,30,1.3,look=at((2.9,-.6,1.68)),face=dict(frown=[[0,.4]]))),
  glow=(2.5,-.2,1.3,60),smoke=[((1.40,1.05,1.95),.8),((.84,1.4,1.95),.8)],spots=spots(.5),cam=C((1.95,-1.15,1.58),(1.14,1.05,1.42),40,'r',5.)),
 dict(id='S14',s=6.2,set='day',board=[1.6,4.6],name='Those are dangerous',size='Close-up',vo=[('c4',1.15)],
  what='Everything stops. The Chief lowers his flamethrower. "Matches? Sir. Those are dangerous." Kevin is still on fire.',
  who=dict(c=P(3.35,.95,-24,0,face=dict(smile=[[0,.6],[.6,0]],shock=[[.8,0],[1.2,.7],[2.2,.2]],mad=[[2.4,0],[3.4,.35]]),look=at((2.55,-1.0,1.55)),fire=dict(up=up([0,.6],[.7,0])),water=dict()),b=P(2.62,2.05,-6,1.2,look=looks((0,(2.6,-2,1.5)),(1.6,(2.1,-2,1.5))),face=dict(shock=[[1.2,0],[1.6,.5]]),fire=dict(),water=dict()),k=P(4.35,2.0,-24,2.,look=at((2.55,-1.0,1.55)),face=dict(shock=[[1.2,0],[1.6,.7]]),fire=dict(),water=dict(),burn=one)),
  cam=C([[0,[2.62,-1.35,1.62]],[6.2,[2.72,-1.05,1.62]]],(3.42,1.2,1.58),42,'c',5.)),
 dict(id='S15',s=4.6,set='night',board=[2.4],name='Maybe there are none',size='Medium',vo=[('r6',.75)],
  what='Night. They walk home. "Maybe there are no matchbooks."',
  who=dict(r=walk(-6.8,.95,90,.95,look=lambda t:(V((-6.8+.95*t+1.6,.7,.7)),.9),face=dict(sad=[[0,1.]]),lean=lambda t:(8,0),hands=belly),t=walk(-7.65,1.35,90,.95,look=lambda t:(V((-7.6+.95*t+1.6,1.1,.6)),.9),face=dict(frown=[[0,.9]]),lean=lambda t:(8,0))),
  spots=spots(.6),cam=C(lambda t:V((-5.3+.95*t,-1.75,1.42)),lambda t:V((-6.55+.95*t,1.1,1.30)),36,'r',4.)),
 dict(id='S16',s=4.0,set='night',board=[2.2],name='Hotel',size='Wide',vo=[('t5',1.35)],
  what='They stop. Pink light. "Hotel." The snail has almost caught up.',
  who=dict(r=P(-.62,-.95,176,0,look=looks((0,(-.4,3,2.)),(.6,(0,3,5.2))),hands=belly),t=P(.45,-1.05,184,1.3,look=looks((0,(.4,3,2.)),(.5,(0,3,5.4))))),
  snail=dict(at=(3.0,1.7),yaw=-90,v=.10),spots=spots(.9),cam=C([[0,[0,-6.0,1.15]],[4.,[0,-5.6,1.15]]],(0,1.5,2.62),28,(0,0,1.6))),
 dict(id='S17',s=3.2,set='lobby',board=[2.2],name='The bowl',size='Close-up',vo=[],
  what='A bowl on the reception desk. A light from above. A choir.',who=dict(),
  cam=C([[0,[-.40,-1.55,1.50]],[3.2,[-.44,-.62,1.36]]],(-.46,.18,1.17),42,(-.46,.12,1.2),5.)),
 dict(id='S18',s=3.4,set='lobby',board=[1.6],name='Matchbooks',size='Close-up',vo=[('r7',.95)],
  what='They cannot believe it. "Matchbooks."',
  who=dict(r=P(-.42,-.62,180,0,look=at((-.42,.6,1.32)),face=dict(shock=[[0,.6]],smile=[[1.,.0],[2.6,.6]]),hands=clasp),t=P(.14,-.86,192,1.3,look=at((-.3,.6,1.34)),face=dict(shock=[[0,.7]],smile=[[0,.6]],croak=[[2.2,0],[2.7,.8],[3.3,.1]]))),
  gold=True,spots=spots(.5),cam=C((-.30,.86,1.50),(-.16,-.7,1.50),42,'r',5.)),
 dict(id='S19',s=4.6,set='lobby',board=[1.0,3.2],name='Then we are guests',size='Medium',vo=[('h1',.4),('r8',2.45)],
  what='"Matchbooks are for guests." They look at each other. "Then we are guests."',
  who=dict(h=P(.0,.80,-8,.6,look=looks((0,(-.35,-.6,1.55)),(2.2,(-.4,-.6,1.5))),face=dict(smile=[[0,.1],[4,.4]]),hands=hands(L=H((.13,.34,-.27),(-.8,.5,0),(0,0,-1),12),R=H((.13,.34,-.27),(-.8,.5,0),(0,0,-1),12))),r=P(-.40,-.66,156,0,look=looks((0,(0,.8,1.55)),(1.75,(.5,-.5,1.5)),(2.35,(0,.8,1.55))),face=dict(smile=[[2.2,0],[2.6,.7]]),hands=belly),t=P(.30,-1.12,192,1.3,look=looks((0,(0,.8,1.55)),(1.6,(-.4,-.5,1.5)),(2.5,(0,.8,1.55))),face=dict(smile=[[0,.5]]))),
  spots=spots(.6),cam=C((-2.35,-.50,1.52),(.0,.0,1.40),35,'r',7.)),
 dict(id='S20',s=6.0,set='lobby',board=[1.7,3.3,5.2],name='Four hundred dollars',size='Wide',vo=[('h2',.5)],
  what='She turns round for the key. "Wonderful. That\'s four hundred dollars." Behind her back, Fat Rat takes one matchbook, and they leave on tiptoe. She turns round. Nobody.',
  who=dict(h=P(.42,.98,0,.6,path=lambda t:(.42,.98,-180*S(t/.6)-180*S((t-4.45)/.6)),look=lambda t:(V((.45,2.2,1.65)) if t<4.4 else V((0,-3,1.5)),.7),face=dict(smile=[[0,.4],[4.9,.4],[5.5,0]]),hands=hands(R=H(lambda t:(.16,.42,.02+.12*S((t-1.)/.5)-.16*S((t-4.1)/.5)),(0,.9,.4),(-1,0,0),46,pole=(.8,-.2,-.8)))),
   r=P(-.93,-.42,140,0,path=lambda t:(-.93-(.0 if t<2.5 else .95*(t-2.5)),-.42-.15*S((t-2.4)/.5),140-230*S((t-2.35)/.45)),look=looks((0,(.4,1.,1.6)),(.9,(-.46,.2,1.2)),(2.1,(.4,1.,1.6)),(2.7,(-6,-.7,1.4))),face=dict(smile=[[1.8,0],[2.3,.9]]),hands=hands(L=H((.12,.33,-.14),(-.9,.25,-.1),(0,-1,-.3),14),R=H([[0,(.12,.33,-.14)],[.9,(.12,.33,-.14)],[1.45,(.02,.74,-.06)],[1.75,(.02,.74,-.08)],[2.2,(.10,.36,.06)],[6,(.10,.36,.06)]],(-.1,1,-.3),(0,-.2,-1),[[0,14],[1.4,6],[1.75,48],[6,48]]))),
   t=P(-1.62,-.72,160,1.3,path=lambda t:(-1.62-(.0 if t<2.35 else 1.0*(t-2.35)),-.72,160-250*S((t-2.2)/.45)),look=looks((0,(.4,1.,1.6)),(1.0,(-.46,.2,1.2)),(2.6,(-6,-.7,1.5))),face=dict(smile=[[0,.6]]))),
  tiptoe=dict(r=2.5,t=2.35),props=[('key',lambda t,R:TR(R.A['h'].grip('Right',t).translation,R.A['h'].world(t).to_euler().z*57.3)if t>1.5 else TR((.47,1.96,1.76))),('mb',lambda t,R:TR(R.A['r'].grip('Right',t).translation+V((0,-.02,-.01)),0) if t>1.7 else TR((-.47,.05,1.25)))],spots=spots(.8,off=(3.6,4.4)),cam=C((-.45,-3.6,1.52),(-.45,.4,1.30),33,(0,0,1.4),8.)),
 dict(id='S21',s=5.0,set='lobby',board=[2.8],name='They took the ambiance',size='Close-up',vo=[('h3',.95)],
  what='She picks up the telephone. "Hello, police? They took the ambiance."',
  who=dict(h=P(.10,.80,6,.6,look=looks((0,(.0,-2,1.1)),(1.,(.05,-2.4,1.55)),(2.6,(-1.0,-.6,1.42)),(3.9,(.05,-2.4,1.55))),face=dict(frown=[[0,0],[3.,.25]]),hands=hands(L=H((.135,.12,.185),(-.30,.35,.9),(-1,.15,0),50,pole=(1,.1,-.8)),R=H((.14,.32,-.20),(-.5,.8,0),(-.3,0,-1),46)))),
  props=[('phone',lambda t,R:TR(R.A['h'].point('Head',R.A['h'].p.sk_mouth,t)+V((.108,.045,.040)),90,12)),('key',lambda t,R:TR(R.A['h'].grip('Right',t).translation+V((0,-.02,0)),0))],cam=C((-.18,-.95,1.52),(.08,.80,1.50),46,'h',4.5)),
 dict(id='S22',s=4.0,set='home',lit=1.75,board=[.95,2.8],name='One match',size='Insert',vo=[],
  what='A match. It scratches, it flares, it touches the wick.',
  who=dict(),hand=True,props=[candle],cam=C((.04,-.42,.93),(.0,.55,.815),46,WK,5.)),
 dict(id='S23',s=4.0,set='home',lit=-9,board=[2.0],name='Ambiance',size='Wide',vo=[('t6',1.35)],
  what='The same room, warm and gold. They both breathe out. "Ambiance."',
  who=dict(r=rat(look=looks((0,WK),(2.9,(-.5,-.7,.95))),face=dict(smile=[[0,.8]]),lean=lambda t:(-3-3*S(t/1.1)+3*S((t-1.1)/1.2),0)),t=toad(look=looks((0,WK),(2.7,AT_R)),face=dict(smile=[[0,.9]],blink=[[1.,0],[1.3,.8],[2.5,.8],[2.7,0]]),lean=lambda t:(-3-3*S(t/1.1)+3*S((t-1.1)/1.2),0))),
  spots=spots(.28,rate=6),props=[candle,shut],flames=[WARM],cam=C([[0,[0,-3.25,1.28]],[4.,[0,-3.0,1.25]]],(0,.6,.98),30,(0,.4,1.1))),
 dict(id='S24',s=5.6,set='home',lit=-9,board=[3.0],name='Chapter one',size='Close-up',vo=[('r9',.75)],
  what='He opens the book. "Chapter one. Nobody paid for the hotel."',
  who=dict(r=rat(look=lambda t:(V((-.91,-.03,.93)),.82),face=dict(smile=[[0,.5]]),hands=reading)),
  spots=spots(.2,rate=6),props=[candle,BK()],flames=[WARM],cam=C((-.36,-1.42,1.22),(-.88,.40,1.05),40,'r',4.)),
 dict(id='S25',s=3.3,set='home',lit=-9,board=[1.6],name='A mystery',size='Close-up',vo=[('t7',.5)],
  what='"Ooh. A mystery."',
  who=dict(t=toad(look=at((-.7,.2,1.1)),lean=lambda t:(4,0),face=dict(smile=[[0,.9]],shock=[[.3,0],[.6,.4],[3,.3]]),hands=clasp)),
  spots=spots(.2,rate=6),props=[candle],flames=[WARM],cam=C((.36,-1.05,1.18),(.93,.40,1.08),44,'t',4.)),
 dict(id='S26',s=2.2,set='home',lit=-9,board=[1.4],name='A visitor',size='Medium wide',vo=[],
  what='Red and blue. The police are in the doorway. Nobody looks up.',
  who=dict(r=rat(look=lambda t:(V((-.91,-.03,.93)),.82),face=dict(smile=[[0,.4]]),hands=reading),t=toad(look=at((-.8,.0,1.0)),lean=lambda t:(5,0),face=dict(smile=[[0,.8]]),hands=clasp),
   p=P(2.17,2.02,-34,.5,look=at((-.2,.4,1.2)),face=dict(frown=[[0,.4]]),hands=hands(L=H((.24,.12,-.36),(-.6,.6,-.3),(0,0,-1),30),R=H((.24,.12,-.36),(-.6,.6,-.3),(0,0,-1),30)))),
  cops=True,spots=spots(.2,rate=6),props=[candle,BK()],flames=[WARM],cam=C((.92,-2.95,1.42),(.50,.9,1.13),25,(1.2,1.0,1.4),7.)),
 dict(id='S26B',s=5.0,set='home',lit=-9,board=[2.6],name='That\'s a crime',size='Close-up',vo=[('p1',.45)],
  what='"You didn\'t pay for the hotel. That\'s a crime." The snail goes past outside with every matchbook in town.',
  who=dict(p=P(2.28,2.02,-24,.5,look=at((.6,.2,1.25)),face=dict(frown=[[0,.5]]),hands=hands(L=H((.24,.12,-.36),(-.6,.6,-.3),(0,0,-1),30),R=H((.24,.12,-.36),(-.6,.6,-.3),(0,0,-1),30)))),
  snail=dict(at=(3.3,3.5),yaw=-90,v=.36),cops=True,flames=[WARM],cam=C((1.62,.20,1.52),(2.12,2.05,1.36),34,'p',7.)),
 dict(id='S27',s=3.8,set='home',lit=-9,board=[2.3],name='No spoilers',size='Close-up',vo=[('r10',1.35)],
  what='Fat Rat does not look up from the page. He raises one finger. "No spoilers."',
  who=dict(r=rat(look=lambda t:(V((-.91,-.03,.93)),.82),face=dict(frown=[[.4,0],[.8,.35]]),hands=hands(L=H((.13,.40,-.22),(-.25,.55,.75),(-.55,-.80,.2),34,pole=(1,-.2,-.6)),R=H([[0,(.13,.40,-.22)],[.45,(.13,.40,-.22)],[.85,(.27,.36,.08)],[9,(.27,.36,.08)]],[[0,(-.25,.55,.75)],[.5,(-.25,.55,.75)],[.85,(.05,.12,1)],[9,(.05,.12,1)]],[[0,(-.55,-.80,.2)],[.5,(-.55,-.80,.2)],[.85,(0,1,0)],[9,(0,1,0)]],[[0,34],[.5,34],[.8,74],[9,74]],pole=(1,-.2,-.6))),point=(.5,.8))),
  cops=True,spots=spots(.2,rate=6),props=[candle,('openbook',lambda t,R:TR(R.A['r'].grip('Left',t).translation+V((-.125,-.03,.10)),198,-14))],flames=[WARM],cam=C((-.40,-1.42,1.22),(-.90,.40,1.09),42,'r',4.)),
]
# ---------------- the recut: new shots, everything else is cut down from the shots above
def Q_(a): return Matrix.Rotation(a,3,'Y').to_quaternion()
def knock(t0,dx,dz,tip,T_=.45):
    def f(t):
        u=min(1,max(0,(t-t0)/T_)); return (V((dx*u,0,dz*sin(pi*u))),Q_(tip*S(u)))
    return f
def run(x0,y,v,**k):
    q=walk(x0,y,90,v,t0=0,**{'lean':lambda t:(15,0),**k}); return q
def track(x0,v,y=-2.3,z=1.35,look=1.15,lens=34,who='r'): return C(lambda t:V((x0+v*t+.35,y,z)),lambda t:V((x0+v*t,1.0,look)),lens,who,4.)
NEW=[
 dict(id='N1',s=2.7,set='day',board=[.55],name='Click',size='Medium',vo=[],what='The lighter. WHOOMPH.',
  who=dict(o=P(.62,1.15,-78,.4,look=at((-.6,1.0,1.62)),face=dict(smile=[[0,.9]]),hands=hands(R=H((.16,.36,.06),(-.25,.75,.6),(-.9,-.2,.1),52,pole=(.8,-.2,-.8)))),
   r=P(-.50,1.05,72,0,look=at((.4,1.1,1.45)),face=dict(shock=[[0,0],[.22,0],[.34,1.]],frown=[[0,.3]]),hands=belly,soot=lambda t:min(.85,max(0,(t-.35)*4)),fling=knock(.3,-.34,.10,-.30)),
   t=P(-1.25,.62,74,1.3,look=at((-.5,1.0,1.55)),face=dict(shock=[[0,0],[.3,0],[.45,1.]]))),
  props=[('lighter',held('o','Right',TR((0,0,.055))))],flames=[flame(lambda t,R:R.A['o'].grip('Right',t)@V((-.012,0,.135)),.060,.026)],
  whoomp=[((-.18,.98,1.35),.28,.85),((-.55,.98,1.50),.36,.8)],cam=C((.45,-1.25,1.55),(-.40,1.05,1.44),36,'r',5.)),
 dict(id='N2',s=2.5,set='day',board=[1.0],name='No ambiance',size='Close-up',vo=[('t3',.45)],what='Fat Rat is smoking. "No ambiance."',soot=True,
  who=dict(r=P(-.55,1.05,30,0,look=at((0,-2,1.5)),face=dict(frown=[[0,.5]],blink=[[0,0],[.15,1],[.3,0],[1.5,0],[1.62,1],[1.75,0]]),hands=belly,soot=lambda t:.9),
   t=P(-1.10,.92,40,1.3,look=at((-.6,.0,1.55)),face=dict(frown=[[0,.5]]))),
  smoke=[((-.55,1.0,1.92),.9)],glow=(.6,-.6,1.6,30),cam=C([[0,[-.05,-.75,1.56]],[1.9,[-.22,-.50,1.55]]],(-.74,.99,1.45),42,'r',5.)),
 dict(id='N3',s=2.9,set='day',board=[.6],name='FWOOSH',size='Medium',vo=[],what='The blowtorch finds Disco Toad. He leaves.',
  who=dict(n=P(-4.55,.95,-84,.5,look=at((-5.6,1.0,1.4)),face=dict(smile=[[0,1.]]),hands=hands(R=H((.15,.36,.04),(-.15,.9,.2),(-1,-.1,0),44,pole=(.8,-.2,-.8)),L=H((.24,.12,-.24),(.1,.5,-.8),(-1,0,0),60))),
   t=P(-5.55,1.0,76,1.3,look=at((-4.6,.95,1.4)),face=dict(shock=[[0,.2],[.25,1.]],gape=[[.2,0],[.35,1.]]),soot=lambda t:min(.5,max(0,(t-.3)*2)),fling=knock(.34,-1.9,.75,-1.25,.7))),
  props=[('torch',lambda t,R:TR(R.A['n'].grip('Right',t).translation,-84,-4)),('purse',lambda t,R:TR(R.A['n'].grip('Left',t).translation,10))],blow=dict(t0=.12),
  whoomp=[((-5.40,.92,1.35),.26,1.2)],cam=C((-5.30,-2.35,1.42),(-5.45,1.0,1.28),36,(-5.4,1.0,1.3))),
 dict(id='N4',s=3.4,set='day',board=[1.1],name='Anything',size='Wide',vo=[],what='The whole crew, all at once. The street is lit.',
  who=dict(c=P(2.10,1.25,-55,0,face=dict(smile=[[0,.9]],gape=[[0,.5]]),look=at((-1.,.2,1.4)),fire=dict(aim=(-.4,.2,1.3),up=up([0,1],[3,1])),water=dict()),
   b=P(3.05,1.60,40,1.2,look=at((5,.3,1.3)),fire=dict(aim=(5.2,.3,.8),up=up([0,1],[3,1])),water=dict()),
   k=P(1.22,1.85,12,2.,face=dict(smile=[[0,1.]]),look=at((1.4,-2,1.6)),fire=dict(aim=(1.6,-.8,2.8),up=up([0,1],[3,1])),water=dict(),burn=one)),
  jets=[('c','fire',[(.05,3.4)],1.6),('b','fire',[(.2,3.4)],1.6),('k','fire',[(.35,3.4)],1.6)],whoomp=[((.0,.5,.4),.3,1.2),((4.6,.4,.4),.5,1.2),((-.7,2.4,1.0),.8,1.3)],
  fires=[((.0,.5,.05),.9,1.4,.3),((4.55,.42,.05),.75,1.5,0),((-.7,2.4,.05),1.0,1.7,.8),((3.9,2.5,.05),.8,1.6,.5)],cam=C([[0,[1.6,-3.3,1.5]],[2.0,[1.7,-4.4,1.65]]],(1.8,1.2,1.45),26,'c',8.)),
 dict(id='N5',s=2.4,set='night',board=[1.0],name='Run',size='Medium',vo=[],what='They have one matchbook. They run.',
  who=dict(r=run(-3.0,.75,2.7,look=lambda t:(V((-3.0+2.7*t+2,.2,1.5)),.8),face=dict(shock=[[0,.7]],gape=[[0,.5]]),hands=hands(R=H(lambda t:(.20,.28,.30+.05*sin(t*14)),(0,.3,1),(-1,0,0),50),L=H(lambda t:(.22,.20+.18*sin(t*11),-.12),(0,1,-.2),(-1,0,0),30))),
   t=run(-4.1,1.3,2.7,look=lambda t:(V((-4.1+2.7*t-2,-1,1.4)),.8),face=dict(shock=[[0,1.]],gape=[[0,.8]]))),
  spots=spots(1.3,rate=50),cam=track(-3.45,2.7)),
 dict(id='N6',s=2.2,set='night',board=[1.0],name='Behind them',size='Medium',vo=[],what='The police, and the clerk, who is calm and very fast.',
  who=dict(p=run(-3.0,.8,2.7,look=lambda t:(V((-3+2.7*t+3,.8,1.5)),.9),face=dict(mad=[[0,.9]],gape=[[0,.4]]),lean=lambda t:(20,0),hands=hands(R=H(lambda t:(.22,.20+.20*sin(t*11.6),-.08+.06*sin(t*11.6)),(0,1,.4),(-1,0,0),55),L=H(lambda t:(.22,.20-.20*sin(t*11.6),-.08-.06*sin(t*11.6)),(0,1,.4),(-1,0,0),55))),
   h=run(-3.9,1.35,2.7,look=lambda t:(V((-3.9+2.7*t+1,-2,1.5)),.9),lean=lambda t:(6,0),face=dict(smile=[[0,.3]]),hands=hands(R=H(lambda t:(.22,.20+.20*sin(t*11.6),-.08+.06*sin(t*11.6)),(0,1,.4),(-1,0,0),55),L=H(lambda t:(.22,.20-.20*sin(t*11.6),-.08-.06*sin(t*11.6)),(0,1,.4),(-1,0,0),55)))),
  cops=True,cam=track(-3.4,2.7,who='p')),
 dict(id='N7',s=2.8,set='night',board=[1.0],name='Also the fire department',size='Medium wide',vo=[],what='Also the fire department, which wants to help.',
  who=dict(c=run(-2.9,.85,2.5,look=lambda t:(V((1,0,1.5)),.6),face=dict(smile=[[0,1.]],gape=[[0,.5]]),fire=dict(aim=(9,-.5,2.6),up=up([0,1],[3,1])),water=dict()),
   k=run(-4.3,1.45,2.5,look=lambda t:(V((2,-2,1.5)),.6),face=dict(smile=[[0,1.]]),fire=dict(aim=(9,1.5,2.4),up=up([0,1],[3,1])),water=dict(),burn=one)),
  jets=[('c','fire',[(.2,.8),(1.1,1.8),(2.1,2.8)],1.7),('k','fire',[(.55,1.25)],1.6)],cam=track(-3.3,2.5,y=-3.2,z=1.5,look=1.3,lens=30,who='c')),
 dict(id='N8',s=2.4,set='night',board=[.9],name='They pass the snail',size='Wide',vo=[],what='Past the snail, who has all the others.',
  who=dict(r=run(-4.2,.35,3.6,look=at((4,.3,1.5)),face=dict(shock=[[0,.8]],gape=[[0,.6]])),t=run(-5.2,.85,3.6,look=at((4,.8,1.5)),face=dict(gape=[[0,.8]]))),
  snail=dict(at=(-.1,1.7),yaw=-90,v=.12),spots=spots(1.3,rate=50),cam=C((0,-4.2,1.35),(0,1.2,1.1),30,(0,1,1.0),8.)),
]
SHOTS=SHOTS+NEW
START={}; _n=0
for s_ in SHOTS: START[s_['id']]=_n/24; _n+=round(s_['s']*24)
TOTAL=_n/24
