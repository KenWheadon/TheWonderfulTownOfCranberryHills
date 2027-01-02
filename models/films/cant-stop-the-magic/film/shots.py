"""CAN'T STOP THE MAGIC. 24 pictures a second, metres and seconds. t Taco Shoes Guy; m, b, d the three careful skaters (MAN, BRO, DUDE); f Fat Rat, who reads on the bench.
say: the words, for the storyboard. The left wall is -X, the skaters stand on the right deck (+X)."""
import math
from skate import *
import props_ as PR
RR,LIP,GZ=PL.RR,PL.LIP,PL.GZ
DECK=dict(m=(5.10,-.95),b=(5.02,-.05),d=(5.14,.95))
at_x=lambda f:(lambda t:(V((num(f,t),0,1.2 if abs(num(f,t))<3 else 2.4)),.85))
def crew(look,say=None,**k):
    """the three of them, boards beside them. say=(who, face keys)"""
    o={}
    for i,(w,(x,y)) in enumerate(DECK.items()):
        d=P(x,y,-90,RR,look=look,hands=KH((0,dict(L=HANG,R=H(.30,.10,-.50,(.1,.4,-1),(0,0,-1),30,(.6,-.8,0))))),dance=(lambda i:lambda t:dict(hip=(.008*sin(t*1.2+i),0,-.008),chest=(3+sin(t*1.7+i),0,0),knee=.25))(i),face={'frown':[[0,.25]]})
        if say and say[0]==w: d['face']=say[1]
        d.update(k.get(w,{})); o[w]=d
    return o
TALK=lambda a=.0:{'aa':[[0,.62]],'frown':[[0,.15]]}
def reader(**k):
    """Fat Rat on the bench with a lovely book"""
    d=P(-.75,4.70,0,GZ,dance=seat(z=PL.SEAT+.045,hip=.95,fwd=.36,up=.02,chest=lambda t:(5,0,0)),plant=False,floor=False,hands=KH((0,H(.10,.36,.02,(-.25,.55,.75),(-.55,-.80,.2),34,(1,-.2,-.6)))),look=at_(-.75,3.9,.75)); d.update(k); return d
BG=lambda:dict(f=reader())
book=lambda R:PR.hold_book(R,'f')
boards=lambda R:PR.boards(R)
S=lambda id,s,name,size,what,board,**k:dict(id=id,s=s,name=name,size=size,what=what,board=board if isinstance(board,list) else [board],**k)
SIGN=V((-.6,-4.9,1.30)); TOP=SIGN.z+.515
SWING=lambda t:4.4*sin(t*1.75+.4)       # where he is while they watch him
tilt=lambda s:QY(math.degrees(math.atan2(PL.prof(s)[1].x,PL.prof(s)[1].z)))
k01=lambda a,b,t:smooth((t-a)/(b-a))
mv=lambda p,v:(lambda t:tuple(a+b*t for a,b in zip(p,v)))
def prone(x,y=0.,up=.33,**k):
    """Fat Rat, used as a board: on his belly, head first, along the curve towards +X"""
    def fn(t): p,n=PL.prof(num(x,t)); q=QY(math.degrees(math.atan2(n.x,n.z)))@Matrix(((0,0,1),(1,0,0),(0,1,0))).to_quaternion(); return V((p.x,y,p.z))+n*up,q
    d=dict(at=(0,y),yaw=0,z=0.,fling=fly(y,fn),floor=False,plant=False,dance=lambda t:dict(hip=(0,0,0),chest=(-16,0,0),knee=.2,feet=dict(Left=(.06,-.10,.10,20,50),Right=(.06,-.10,.10,20,50))),hands=KH((0,H(.13,.22,.56,(-.25,.55,.75),(-.55,-.80,.2),34,(1,-.2,-.6)))),face={'frown':[[0,.1]]}); d.update(k); return d
rideon=lambda x,y=0.,h=.41,extra=None:fly(y,lambda t:stand_on(num(x,t),y,extra(t) if extra else Quaternion(),HB+h))
# 1: he hits the sign at J0, leaves it at J1
J0,J1=.85,1.62; VX=1.5/(J1-J0)
def signride(t):
    x=-1.35+VX*(t-J0); z=TOP+.93+(2.2*(J0-t)*1.0 if t<J0 else 0)+(-4.9*(t-J1)**2+1.2*(t-J1) if t>J1 else 0); a=-9+(-34*(J0-t) if t<J0 else 0)+(60*(t-J1) if t>J1 else 0); return V((x,SIGN.y,z)),QY(a)
DROP=lambda t:-5.65*cos(1.22*t); WAVE=lambda t:-5.5*sin(1.3*(t-.45)); HUP=lambda t:3.0+1.95*sin(pi*min(1,(t+.15)/3.9))
FL=lambda t:V((-3.9+2.2*t,0,2.5+3.25*t-1.12*t*t)); FA=lambda t:-30-337.5*t
def flipv(t): a=math.radians(FA(t)); w=math.radians(337.5)*.80; return (2.2+w*cos(a),0,3.25-2.24*t-w*sin(a)*-1)
BACK=lambda t:-3.05+1.75*t; RUN=lambda t:-2.45+.70*t; OUT=lambda t:5.45*sin(.95*t+.42)
SHOTS=[
 S('S01',2.6,'Rule three','Medium','The rules of the skate park: wear a helmet, take turns, no food. Two loaded tacos slide along the top of the sign, with a man in them. CRUNCH.',1.25,
  who=dict(t=T_(fly(SIGN.y,signride),y=SIGN.y,dance=crouch(lambda t:.14+.14*k01(J0-.05,J0+.12,t)-.10*k01(J1-.1,J1+.1,t),.16,40))),
  do=[lambda R:PR.sign(R,tuple(SIGN),J0,J1),lambda R:shed(R,soles(R),J0,J1+.1,150,v=(.5,-.5,.5),seed=4,floor=False),lambda R:shed(R,soles(R),J0-.02,J0+.05,500,v=(.3,-.7,.8),seed=14,floor=False)],thud=[J0],
  cam=dict(at=[[0,(-.50,-8.0,1.62)],[2.6,(-.45,-7.7,1.66)]],look=(-.55,-4.9,1.56),lens=34,fstop=8,focus=tuple(SIGN),shake=.02)),
 S('S02',3.0,'Drop in','Wide','He lands in the half-pipe and takes off across it. Three skaters in helmets wait for their turn. On the bench, Fat Rat reads a lovely book.',1.05,
  who=dict(t=T_(on(DROP),dance=crouch(lambda t:.12+.20*sin(1.22*t)**2)),**crew(at_x(DROP)),**BG()),do=[boards,book,lambda R:shed(R,soles(R),0,3,45,v=lambda t:(5.*sin(1.22*t),0,.8),seed=2)],
  cam=dict(at=[[0,(.5,-9.6,2.9)],[3,(.5,-9.2,2.8)]],look=(.55,0,1.95),lens=25,fstop=11)),
 S('S03',3.5,'Whoa, man','Medium','Their heads follow him, left and then right. Man: "Whoa, man. You can\'t use a skate park like that."',1.6,vo=[('m_park',.25)],
  who=crew(lambda t:(V((1.3,2.9*sin(t*1.75+.4)-.7,3.62)),.9),('m',{'brow_up':[[0,.3]]})),do=[boards],cam=dict(at=[[0,(2.55,-.75,3.95)],[3.5,(2.75,-.72,3.95)]],look=(5.1,-.05,3.70),lens=33,fstop=5.6,focus='m')),
 S('S04',3.5,'These jumps are sick','Low, close','Over the edge, and way over it. "Yeah! Whoa! These jumps are SICK! Woo!"',1.5,vo=[('t_sick',.05)],
  who=dict(t=T_(fly(0,lambda t:(V((-4.35+.12*sin(t),0,HUP(t)-.55)),QY(78-34*sin(pi*min(1,(t+.15)/3.9))+6*sin(t*1.9))@QX(-18))),dance=crouch(lambda t:.36+.08*sin(t*2.2),.13,34,1.0),hands=KH((0,WILD),(1.5,ROCK),(2.9,WILD),d=.35,wob=.05),face={'smile':[[0,.9]],'brow_up':[[0,.8]]},lips=1.35,look=at_(-2.9,-4.2,2.5))),do=[lambda R:shed(R,soles(R),-.6,3.5,38,v=(.6,-1.0,1.2),seed=6,slow=.6)],
  cam=dict(at=(-3.2,-3.5,2.45),look=lambda t:(-4.05,0,3.05+.48*HUP(t)-1.36),lens=33,fstop=8,focus='t')),
 S('S05',1.8,'The cheese grater','Insert','Both tacos grind along the steel edge of the ramp. It grates the cheese.',.9,
  who=dict(t=T_(fly(0,lambda t:(V((LIP+.02,-1.55+1.75*t,RR+.045+.93+.006*sin(t*60))),QX(4+2*sin(t*9)))),yaw=-90,dance=crouch(.28,.17,8))),do=[lambda R:shed(R,soles(R),-.5,1.8,170,v=(-2.0,-.5,.9),seed=5,kinds=('shred',)*9+('leaf',),spread=.8),lambda R:mess(R,90,(2.6,4.45),(-2.6,-1.),8,('shred',)*5+('leaf',))],
  cam=dict(at=(3.05,-1.75,2.78),look=[[0,(4.45,-.35,2.42)],[1.8,(4.45,.45,2.42)]],lens=35,fstop=5.6,focus=(4.45,0,2.45),hand=.010)),
 S('S06',3.1,'Everywhere','Close-up','It snows cheese on all three of them. Nobody moves. Bro: "Bro. You\'re getting food everywhere."',1.7,vo=[('b_food',.35)],
  who=crew(at_x(SWING),('b',{'frown':[[0,.35]]}),b=dict(look=looks((0,(1.5,-.2,2.5)),(.16,(2.4,.25,3.6)),(2.45,(1.2,.1,2.3)),w=.85,d=.22))),do=[boards,lambda R:[PR.sprinkle(R,w,60,i+3) for i,w in enumerate('mbd')],lambda R:PR.snow(R,(4.9,-.1,4.6),240,1.3)],
  cam=dict(at=[[0,(3.55,.42,3.98)],[3.1,(3.62,.38,3.97)]],look=(5.05,-.06,3.86),lens=40,fstop=4,focus='b')),
 S('S07',3.2,'Triple half pipe flip','Wide','"Woohoo! TRIPLE HALF PIPE FLIP!" Three flips, and a spiral of salsa behind him.',1.35,vo=[('t_triple',.02)],
  who=dict(t=T_(fly(0,lambda t:(FL(t),QY(FA(t)))),dance=crouch(lambda t:.16+.26*k01(0,.3,t)-.20*k01(2.8,3.2,t),.16,30),hands=KH((0,dict(L=UP,R=UP))),face={'smile':[[0,.9]]},lips=1.3),**crew(lambda t:(FL(t),.85)),**BG()),do=[boards,book,lambda R:shed(R,soles(R),-.1,3.15,120,v=flipv,seed=9,spread=.30,slow=.55,k=1.9),lambda R:mess(R,140)],
  cam=dict(at=(1.0,-8.2,1.7),look=(1.35,0,2.75),lens=24,fstop=11)),
 S('S08',1.1,'Cow','Medium','He makes up the next one as he goes. In the air, on all fours: "COW!"',.6,vo=[('t_cow',.08)],
  who=dict(t=T_(fly(0,lambda t:(V((-.2+.5*t,0,4.25+.35*t-.22*t*t)),QZ(62)@QX(82+5*sin(t*3)))),yaw=0,plant=False,dance=lambda t:dict(hip=(0,0,0),chest=(-6,0,0),knee=.2,feet=dict(Left=(.04,.52,.46,0,-80),Right=(.04,.50,.46,0,-80))),hands=KH((0,H(.20,.60,.05,(0,.9,.45),(0,.9,-.3),2,(.9,-.2,.3)))),look=at_(.9,-4.6,4.0),lips=1.5,face={'brow_up':[[0,.8]]})),do=[lambda R:shed(R,soles(R),-.5,1.1,34,v=(0,0,.5),seed=3,slow=.5,floor=False)],
  cam=dict(at=(.75,-3.0,2.75),look=(.12,0,4.25),lens=35,fstop=8,focus='t')),
 S('S09',1.1,'Sow','Medium','Still in the air, lying on his side with his head on his hand: "SOW!"',.6,vo=[('t_sow',.08)],
  who=dict(t=T_(fly(0,lambda t:(V((.1+.4*t,0,4.32+.10*t-.28*t*t)),QY(-84+4*sin(t*2))@QX(-4))),plant=False,dance=lambda t:dict(hip=(0,0,0),chest=(0,-14,0),knee=.25,feet=dict(Left=(-.03,.16,.20,12),Right=(.0,.05,.06,12))),hands=KH((0,dict(R=H(.17,.12,.34,(-.7,-.1,.75),(-.5,-.3,-.7),14,(1,.2,-.1)),L=H(.06,.24,-.34,(-.2,.2,-1),(0,-1,0),10,(1,.2,0))))),look=at_(.2,-4.6,3.9),lips=1.5,face={'smile':[[0,.3]]})),do=[lambda R:shed(R,soles(R),-.5,1.1,34,v=(0,0,.5),seed=8,slow=.5,floor=False)],
  cam=dict(at=(.15,-3.0,2.85),look=(.34,0,4.26),lens=33,fstop=8,focus='t')),
 S('S10',2.4,'Simple do','Full figure','"Simple do." He slides along the bottom of the ramp, standing perfectly still.',1.1,vo=[('t_simple',.55)],
  who=dict(t=T_(on(lambda t:-.15+.45*t),dance=lambda t:dict(hip=(0,0,0),chest=(0,0,0),knee=.1,feet=dict(Left=(0,0,0,4),Right=(0,0,0,4))),hands=KH((0,HANG),wob=.0),look=at_(0,-6,1.5),face={'smile':[[0,.15],[1.5,.15],[1.9,.5]],'brow_up':[[0,0],[.5,.3]]}),**BG()),do=[book,lambda R:mess(R,170,seed=3)],
  cam=dict(at=(-.1,-5.0,1.25),look=(-.05,0,1.02),lens=29,fstop=8,focus='t')),
 S('S11',2.2,'Just standing','Over the shoulder','Three helmets watch him go by. Man: "That one\'s just standing."',1.1,vo=[('m_stand',.45)],
  who=dict(crew(lambda t:(V((-1.3+.45*t,1.15,1.5)),.85),('m',{}),m=dict(look=looks((0,(-.6,1.15,1.6)),(.30,(4.9,1.6,3.85)),w=.85),at=(5.10,-.95))),t=T_(on(lambda t:-1.3+.45*t,1.15),y=1.15,dance=lambda t:dict(hip=(0,0,0),chest=(0,0,0),knee=.1,feet=dict(Left=(0,0,0,4),Right=(0,0,0,4))),hands=KH((0,HANG),wob=0.),yaw=35)),do=[boards,lambda R:[PR.sprinkle(R,w,60,i+3) for i,w in enumerate('mbd')],lambda R:mess(R,170,seed=3)],
  cam=dict(at=(7.05,.28,4.45),look=(3.2,-.30,2.75),lens=27,fstop=8,focus='m')),
 S('S12',3.5,'The rats','Close-up','Dude follows the trail of food with his eyes, all the way to the drain. "Dude, you can\'t do that. It\'s gonna attract the rats."',1.9,vo=[('d_rats',.40)],
  who=crew(at_x(SWING),('d',{'sad':[[0,.5]],'brow_up':[[0,.7]]}),d=dict(look=looks((0,(1.9,5.6,3.1)),(.38,(1.4,.2,3.6)),(1.75,(1.9,5.6,3.3)),(2.9,(1.4,.2,3.6)),w=.8,d=.3))),do=[boards,lambda R:[PR.sprinkle(R,w,60,i+3) for i,w in enumerate('mbd')]],
  cam=dict(at=[[0,(3.75,1.75,3.98)],[3.5,(3.9,1.68,3.96)]],look=(5.15,.80,3.86),lens=40,fstop=4,focus='d')),
 S('S13',3.0,'Already here','Medium','Fat Rat lowers his book. There is lettuce on his head. "I was already here."',1.5,vo=[('f_here',.85)],
  who=dict(f=reader(hands=KH((0,H(.10,.36,.02,(-.25,.55,.75),(-.55,-.80,.2),34,(1,-.2,-.6))),(.35,H(.12,.34,-.20,(-.25,.75,.45),(-.55,-.50,.6),34,(1,-.2,-.6))),d=.40),look=looks((0,(-.75,3.9,.75)),(.45,(1.6,.6,2.3)),(2.72,(-.70,3.7,.6)),d=.3),face={'frown':[[0,.1],[.5,.3]]},blinks=[.3,2.3])),do=[book,PR.lunch,lambda R:mess(R,60,(-2.2,1.8),(3.2,5.6),5)],
  cam=dict(at=[[0,(.10,2.55,1.18)],[3.0,(.02,2.7,1.17)]],look=(-.66,4.7,.98),lens=36,fstop=4,focus='f')),
 S('S14',2.8,'The magic','Close-up','He has not heard any of this. "Yeah! CAN\'T STOP THE MAGIC!"',1.1,vo=[('t_magic',.08)],
  who=dict(t=T_(fly(0,lambda t:(V((4.0,0,3.30+.72*sin(pi*(t+.25)/3.4))),QY(-44+20*sin(pi*(t+.25)/3.4))@QX(-10))),dance=crouch(lambda t:.28+.06*sin(t*2.4),.16,30),hands=KH((0,ROCK),(.85,H(.62,.14,.40,(.8,.2,.8),(0,.8,.4),2,(.6,-.6,-.4))),d=.3,wob=.05),face={'smile':[[0,1.]],'brow_up':[[0,.8]]},lips=1.35,look=at_(3.0,-4,3.6))),do=[lambda R:shed(R,soles(R),-.4,2.8,45,v=(-.8,-.6,1.6),seed=16,slow=.6)],
  cam=dict(at=(3.05,-2.5,3.75),look=(3.72,0,4.10),lens=33,fstop=5.6,focus='t')),
 S('S15',2.4,'They were not','Low, close','The storm drain behind the bench. First two eyes. Then all of them.',1.55,
  do=[PR.eyes,lambda R:mess(R,70,(.3,2.8),(4.6,6.5),7),PR.pour],
  cam=dict(at=[[0,(1.30,4.30,.16)],[2.4,(1.34,4.50,.18)]],look=(1.56,6.6,.36),lens=33,fstop=5.6,focus=(1.45,5.9,.1))),
 S('S16',3.2,'The wave','Wide','He goes up one side, and they go up after him. He comes down, they come down. He has not noticed.',1.3,
  who=dict(t=T_(on(WAVE,extra=lambda t:QY(-8*cos(1.3*(t-.45)))),dance=crouch(lambda t:.14+.18*cos(1.3*(t-.45))**2),hands=KH((0,ROCK),(1.9,WILD),d=.4,wob=.05),face={'aa':[[0,.5]],'smile':[[0,.9]]}),**crew(at_x(WAVE)),**BG()),do=[boards,book,lambda R:PR.wave(R,130,WAVE),lambda R:mess(R,110,seed=3),lambda R:shed(R,soles(R),-.3,3.2,40,v=lambda t:(-4*cos(1.3*(t-.45)),0,.8),seed=2)],
  cam=dict(at=(-.2,-8.4,3.0),look=(-.15,0,1.75),lens=22,fstop=11)),
 S('S17',2.6,'Reverse Tuesday','Wide, low, slow motion','"REVERSE TUESDAY!" He takes off, and so do they. Against the sky, it is beautiful.',1.3,vo=[('t_tuesday',.25)],
  who=dict(t=T_(fly(0,lambda t:(V((2.3-.55*t,0,4.9+.1*t)),QY(-24+7*t)@QX(-6))),dance=crouch(lambda t:.36+.04*sin(t*1.5),.20,46,1.0),hands=KH((0,H(.66,.10,.26,(1,.1,.4),(0,0,-1),2,(.2,-.6,-.8))),wob=.06),lips=1.3,face={'smile':[[0,1.]]})),do=[lambda R:PR.comet(R,46),lambda R:shed(R,soles(R),-1.,2.6,40,v=(1.0,0,.6),seed=12,slow=.35,floor=False)],
  cam=dict(at=(1.3,-6.6,1.35),look=[[0,(2.72,0,3.92)],[2.6,(2.42,0,4.02)]],lens=30,fstop=11,focus='t')),
 S('S18',2.2,'Crunch','Insert, slow motion','They catch up with the tacos. Crunch, crunch, crunch, and there is a bare foot.',1.3,
  who=dict(t=T_(fly(0,lambda t:(V((2.0,0,4.9)),QY(-10+3*t))),dance=crouch(.20,.20,40,lift=(.03,.0)))),do=[PR.eaten],
  cam=dict(at=(2.05,-1.75,4.02),look=(2.02,0,4.10),lens=35,fstop=5.6,focus=(2.0,-.15,4.05))),
 S('S19',2.2,'...The magic','Extreme close-up','He looks down. The music stops. Very quietly: "...The magic."',1.3,vo=[('t_oh',1.0)],
  who=dict(t=T_(fly(0,lambda t:(V((2.0,0,4.9)),QY(-4))),dance=crouch(.10,.16,20),hands=KH((0,H(.52,.14,.30,(.8,.2,.8),(0,.8,.4),2,(.6,-.6,-.4))),wob=.02),face={'smile':[[0,1.],[.35,.9],[.75,0]],'aa':[[0,.5],[.4,.3],[.7,0]],'sad':[[.45,0],[.85,.9]],'shock':[[.4,0],[.7,.5]]},blinks=[.62,1.95],look=looks((0,(1.95,-1.6,5.45)),(.35,(1.95,-1.2,4.75)),w=.55,d=.35))),
  cam=dict(at=[[0,(1.95,-1.02,5.29)],[2.2,(1.95,-.88,5.29)]],look=(1.99,0,5.47),lens=45,fstop=4,focus='t',hand=.002)),
 S('S20',2.0,'Lovely','From above','Straight below him: Fat Rat, with a napkin and a plate, who has been waiting for his. "How lovely."',1.0,vo=[('f_love',.25)],
  who=dict(t=T_(fly(0,lambda t:(V((-2.35+.30*t,-.50+.12*t,0))+V((-.567,-1.2,1))*(5.4-1.35*t),QY(0))),dance=crouch(.25,.24,46),hands=KH((0,H(.66,.10,.26,(1,.1,.4),(0,0,-1),2,(.2,-.6,-.8))),wob=.10)),f=P(-1.6,-.1,8,0,hands=KH((0,H(.12,.34,.10,(-.1,.8,.5),(-.3,0,1),12,(1,-.2,-.6))),(.05,H(.12,.38,.16,(-.1,.8,.5),(-.3,0,1),12,(1,-.2,-.6))),d=.5),look=at_(-1.6,-.9,5.5,w=1.),face={'smile':[[0,1.1],[1.5,1.1],[1.8,.1]],'brow_up':[[0,1.]]})),do=[PR.plate,PR.bib,lambda R:mess(R,150,seed=3)],
  cam=dict(at=(-1.75,-1.45,3.2),look=(-1.78,-.28,1.20),lens=32,fstop=5.6,focus='f')),
 S('S21',1.8,'Thud','Wide','A cloud of lettuce. Silence. The three helmets look at it.',1.0,thud=[.0],
  who=crew(at_x(-2.0)),do=[boards,lambda R:PR.cloud(R,(-2.0,0,.45),1.5,-.03),lambda R:mess(R,150,seed=3),PR.audience],
  cam=dict(at=(.5,-9.0,2.6),look=(.55,0,1.9),lens=25,fstop=11,shake=.05)),
 S('S22',2.8,'Can\'t stop it','Full figure','Out of the cloud, on Fat Rat: "CAN\'T! STOP! THE MAGIC!" The rats on the edge are still chewing.',1.3,vo=[('t_again',.22)],
  who=dict(f=prone(BACK,look=at_(4,-.6,.9,w=.8)),t=T_(rideon(lambda t:BACK(t)-.10),dance=crouch(lambda t:.28+.07*sin(t*5),.17,40),hands=KH((0,WILD),(.95,ROCK),(1.5,H(.62,.14,.40,(.8,.2,.8),(0,.8,.4),2,(.6,-.6,-.4))),d=.22,wob=.05),lips=1.35,face={'smile':[[0,1.]],'brow_up':[[0,.7]]})),do=[PR.prone_book,PR.bib,PR.barefoot,lambda R:PR.cloud(R,(-3.0,0,.72),1.1,-.45,fade=1.5),lambda R:mess(R,160,seed=3),PR.audience],
  cam=dict(at=[[0,(-1.5,-4.7,1.2)],[2.8,(.5,-4.7,1.2)]],look=[[0,(-2.5,0,1.15)],[2.8,(.9,0,1.15)]],lens=25,fstop=8,focus='t')),
 S('S23',4.4,'Like that','Close-up, rolling','Under the feet, Fat Rat is perfectly calm. "Excuse me. You cannot use a rat like that."',1.7,vo=[('f_use',.30)],
  who=dict(f=prone(RUN,up=.45,look=looks((0,(1.2,-.2,.05)),(.15,(99,0,0)),w=1.,d=.3),dance=lambda t:dict(hip=(0,0,0),chest=(-36+1.2*sin(t*6),0,0),knee=.2,feet=dict(Left=(.06,-.10,.10+.03*sin(t*5),20,50),Right=(.06,-.10,.10-.03*sin(t*5),20,50))),hands=KH((0,H(.13,.30,.30,(-.25,.75,.45),(-.55,-.50,.6),34,(1,-.2,-.6)))),face={'frown':[[0,.35]]},blinks=[1.75,3.9]),t=T_(rideon(lambda t:RUN(t)-.12,h=.53),dance=crouch(lambda t:.26+.05*sin(t*5),.17,40),hands=KH((0,WILD)),face={'smile':[[0,1.]]})),do=[PR.prone_book,PR.bib,PR.barefoot,lambda R:mess(R,160,seed=3)],
  cam=dict(at=lambda t:(RUN(t)+2.26,-.85,.62),look=lambda t:(RUN(t)+.73,-.05,.58),lens=31,fstop=5.6,focus='f',hand=.008)),
 S('S24',3.0,'The title','Card','Off they go, up the other side. The title: CAN\'T STOP THE MAGIC.',1.0,vo=[('t_far',.35)],
  who=dict(f=prone(OUT),t=T_(rideon(lambda t:OUT(t)-.1),dance=crouch(lambda t:.26+.06*sin(t*4),.17,40),hands=KH((0,WILD),wob=.06),face={'smile':[[0,1.]]})),do=[PR.prone_book,PR.bib,PR.barefoot,lambda R:mess(R,160,seed=3),PR.audience],set=dict(sign=False),
  cam=dict(at=(0,-9.2,2.6),look=(0,0,2.5),lens=22,fstop=11))]
q=SHOTS[22]['who']['f']; q['look']=lambda t:((lambda c,u:(V((RUN(t)+1.3,-.15,.02)).lerp(c,u),1.))(V((RUN(t)+2.3,-1.0,.85)),k01(.12,.42,t)-k01(4.15,4.4,t)*.0))
FILM=SHOTS
for s_ in SHOTS: s_.setdefault('set',{}); s_['frames']=(1,round(s_['s']*24))
START={}; t_=0.
for s_ in SHOTS: START[s_['id']]=t_; t_+=s_['frames'][1]/24
TOTAL=t_
