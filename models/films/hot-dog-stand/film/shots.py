"""MUSTARD FIXES IT, a commercial for the hot dog stand. c the vendor, p Pig Man, hero Shrimp Detective."""
import math
from mathutils import Vector, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
import hotdog as HD
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.3,time=.4,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5,0),face={}); d.update(k); return d
S_=[]
def SH(name,sec,what,say,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size='',what=what,say=say,set='dogs',**k)); S_[-1].setdefault('board',[sec*.6])
VN=(-.22,.60)
def VEN(at=VN,yaw=0,**k): d=P(at,yaw,t0=1.0,time=.35,lean=lambda t:(5,0),loud=1.,face=dict(manic=seq([0,1.],[9,1.])),blinks=[]); d.update(k); return d
def arm(p,d=(0,1,0),u=(0,0,1),c=55): return H(p,d,u,c,pole=(.9,.1,-.6))
rest=arm([.24,.02,-.38],(0,0,-1),(1,0,0))
NEAR=(-9,99)
# 1
SH("Hot dogs!",1.8,"He explodes up from behind his cart, arms out, and the camera flies at him.","VENDOR: HOT DOGS!",vo=[('c1',0.2)],sup=[(.2,1.8,'HOT DOGS!','title')],
  c=VEN(look=at_(0,-2,1.5),fling=lambda t:((0,0,-1.1*(1-smooth((t-.08)/.24))+.14*sin(pi*min(1,max(0,(t-.32)/.24)))),Quaternion()),lean=lambda t:(4+3*sin(t*13),0),hands=hands(L=arm(lambda t:[.60,.20,.30+.05*sin(t*29)],(.6,.2,1),(0,1,0),8),R=arm(lambda t:[.60,.20,.30+.05*sin(t*33+1)],(.6,.2,1),(0,1,0),8))),
  cam=dict(at=[[0,(-.65,-3.0,1.50)],[.15,(-.65,-3.0,1.50)],[.6,(-.28,-1.90,1.55)],[1.8,(-.22,-1.70,1.55)]],look=(-.12,.4,1.42),lens=24,roll=[[0,0],[.5,-9],[1.8,-6]],fstop=9,focus='c',shake_at=[.36],shake=.03),board=[1.0])
# 2
SH("Mustard fixes everything",2.3,"He shoves the mustard at the lens.","VENDOR: Mustard fixes EVERYTHING!",vo=[('c2',0.08)],sup=[(.08,2.3,'MUSTARD FIXES EVERYTHING!','top')],
  c=VEN(look=at_(.1,-1,1.5),lean=lambda t:(14+7*smooth((t-1.15)/.2)+1.2*sin(t*40),0),hands=hands(R=arm(lambda t:[-.02+.012*sin(t*47),.38+.20*smooth((t-1.15)/.22),-.04]),L=rest)),
  bottle=[dict(who='c',hand='Right',to=(.55,-.35,1.95),sc=2.0)],
  cam=dict(at=[[0,(-.75,-.90,1.62)],[.7,(.05,-1.02,1.55)],[1.15,(.05,-1.02,1.55)],[1.4,(.05,-.80,1.55)],[2.3,(.05,-.76,1.55)]],look=(-.20,.55,1.55),lens=21,roll=[[0,13],[.7,-4],[1.15,-4],[1.4,9],[2.3,7]],fstop=11,focus='c',shake_at=[1.3],shake=.02),board=[1.5])
# 3
SH("Flat tyre?",1.4,"His cart sags on one flat tyre. He leans out, very close, and takes aim.","VENDOR: Flat tire?",vo=[('c3',0.15)],sup=[(.15,1.4,'FLAT TIRE?','topr')],
  c=VEN(at=(-1.15,.05),yaw=-12,look=at_(-.2,-1.6,1.3),lean=lambda t:(12+18*smooth((t-.2)/.3)+sin(t*43),0),hands=hands(R=arm([.02,.44,-.34],(0,.7,-.7)),L=rest)),
  flat=1,bottle=[dict(who='c',hand='Right',to=(-.56,-.42,.20),sc=2.0)],
  cam=dict(at=[[0,(-1.65,-2.4,.62)],[.5,(-1.45,-1.95,.55)],[1.4,(-1.40,-1.85,.54)]],look=(-.72,0,.92),lens=20,roll=[[0,-6],[9,-6]],fstop=8,focus=(-.6,-.4,.4)),board=[0.8])
# 4
SH("Fixed",1.1,"One squirt. The tyre pops back round and the cart jumps.","SOUND: SPLORT... BOING.",sup=[],
  c=VEN(at=(-1.15,.05),yaw=-12,look=at_(-.5,-.4,.25),lean=lambda t:(32,0),face=dict(smile=seq([0,1.],[9,1.])),hands=hands(R=arm([.02,.44,-.34],(0,.7,-.7)),L=rest)),
  flat=1,pop=.52,bottle=[dict(who='c',hand='Right',to=(-.56,-.42,.22),sc=2.0,squirt=(-.56,-.43,.24),when=(.08,.52))],
  cam=dict(at=(-.95,-1.55,.36),look=(-.68,-.2,.62),lens=24,roll=[[0,4],[9,4]],fstop=9,focus=(-.6,-.4,.3),shake_at=[.55],shake=.025),board=[0.35])
# 5
PG=(.45,-.55)
SH("Broken heart?",2.4,"Pig Man is sobbing. He gets a double dose straight in the mouth.","VENDOR: Broken heart? DOUBLE mustard!",vo=[('c5',0.1)],sup=[(.1,1.08,'BROKEN HEART?','top'),(1.08,2.4,'DOUBLE MUSTARD!','top')],
  c=VEN(at=(-.45,-.50),yaw=78,look=at_(.45,-.55,1.55),lean=lambda t:(10,0),hands=hands(R=arm([-.02,.46,.02]),L=arm([.06,.44,-.10]))),
  p=P(PG,-72,look=at_(-.45,-.5,1.9),lean=lambda t:(-8+4*sin(t*15)*(t<1.2),0),face=dict(frown=seq([0,1.],[1.3,1.],[1.9,0]),smile=seq([1.5,0],[2.0,1.]),aa=seq([0,.5],[.2,1.],[.4,.3],[.6,1.],[.8,.4],[1.0,.9],[9,.9]),oo=seq([0,.3],[9,.3])),blinks=[],hands=hands(R=arm([-.12,.20,-.14],(-.8,.3,.4),(0,0,1),20),L=arm([-.12,.20,-.20],(-.8,.3,.4),(0,0,1),20))),
  bottle=[dict(who='c',hand='Right',to=(.36,-.56,1.62),sc=1.5,squirt='p',when=(1.22,9),ref=1.8),dict(who='c',hand='Left',to=(.36,-.56,1.50),sc=1.5,squirt='p',when=(1.22,9),ref=1.8)],
  cam=dict(at=[[0,(.30,-1.75,1.55)],[1.05,(.25,-1.75,1.55)],[1.35,(-.02,-2.15,1.52)],[2.4,(-.02,-2.05,1.52)]],look=[[0,(.25,-.5,1.50)],[1.05,(.25,-.5,1.50)],[1.35,(0,-.5,1.48)]],lens=34,roll=[[0,6],[1.1,6],[1.35,-6],[2.4,-4]],fstop=7,focus='p',shake_at=[1.25],shake=.02),board=[1.8])
# 6
LIE=Quaternion((1,0,0),-.75)@Quaternion((0,1,0),pi/2)
HX,HY=HD.BUN.x,HD.BUN.y+.02
def lying(t): return ((0,0,HD.BT+.17-.95),LIE)
SH("Six foot dog",2.2,"He runs the mustard down his six foot special. There is a trench coat in it. Nobody mentions this.","VENDOR: Try our SIX FOOT DOG!",vo=[('c6',0.06)],sup=[(.06,2.2,'SIX FOOT DOG!','top')],
  c=VEN(at=(1.55,.78),look=at_(2.0,-1.6,1.4),lean=lambda t:(24,0),hands=hands(R=arm(lambda t:[-.20+.30*smooth((t-.3)/1.6),.46,-.16],(0,.8,-.6)),L=arm([.55,.15,.15],(.6,.2,.8),(0,1,0),8))),
  hero=P((HX,HY),0,look=at_(HX,HY-3,1.6),fling=lying,plant=False,blinks=[],shut=-1),
  bottle=[dict(who='c',hand='Right',to=(2.1,.05,1.0),sc=2.0,squirt=(2.2,-.02,1.02),when=(.35,2.0))],stripe=(.4,1.9),
  cam=dict(at=[[0,(1.35,-2.5,2.15)],[2.2,(2.45,-2.25,1.98)]],look=(2.15,.12,1.14),lens=27,roll=[[0,5],[9,5]],fstop=8,focus=(2.2,.05,1.0)),board=[1.4])
# 7
SP=(2.55,.42); CK=(.30,.66); AIM=(CK[0],CK[1],1.45); SY=-math.degrees(math.atan2(SP[0]-CK[0],SP[1]-CK[1])); HIT=1.9
def rise(t):
    u=smooth((t-.35)/.3); return ((0,0,(HD.BT+.17-.95)*(1-u)),LIE.slerp(Quaternion(),u))
C7=dict(at=(1.35,-3.0,1.62),look=(1.50,.30,1.30),lens=33,fstop=9,focus=(1.5,.4,1.3))
SH("The crime",3.9,"The bun sits up. It is Shrimp Detective, with a stripe of mustard and his gun. The music stops. BANG. The vendor is spaghetti and meatballs, and his paper hat lands last.","SOUND: click... BANG.",sup=[],nobun=0,
  c=VEN(at=CK,look=looks((0,(1.5,-1.5,1.3)),(.7,(SP[0],SP[1],1.7))),lean=lambda t:(3,0),face=dict(shock=seq([0,0],[.7,0],[.9,1.4])),hands=hands(R=arm([.20,.30,-.10]),L=rest)),
  hero=P(SP,SY,look=at_(*AIM),fling=rise,plant=False,gun=dict(to=AIM,hold=1,shots=[HIT]),blinks=[]),
  hit=[dict(t=HIT,what='c',at=(.42,.30),z=1.0,k=dict(R=.36,H=.30,n=560,meat=9,spread=(.36,.6)),mid=.45,puff=.40,keep='cookhat',h0=2.1,dz=-.03,rot=(-.14,0,.4))],
  cam=C7,board=[1.4,2.0,3.6])
# 8
SH("Assault",3.0,"Shrimp Detective, to the camera, dripping.","SHRIMP: Assault with mustard. Fix that.",vo=[('s1',0.15)],sup=[],
  hero=P((HX-.2,.45),8,look=at_(1.9,-2,1.6),gun=dict(to=(1.0,.3,1.3),hold=1),blinks=[]),
  smear=((HX-.2,.45),1.40),
  cam=dict(at=(2.12,-.92,1.66),look=(2.12,.45,1.60),lens=36,fstop=5,focus='s'),board=[1.1])
# 9
SH("The book",1.7,"The book, beside the spaghetti in its paper hat. A noodle reaches for the mustard.","MUSIC: one last sting.",sup=[],
  noodle_=1,piles=[dict(at=(.40,.02),z=0,k=dict(R=.34,H=.25,n=520,meat=9,spread=(.38,.62)))],cam=dict(at=(.04,-2.15,.62),look=(.07,.05,.375),lens=44,fstop=8,focus=(-.2,-.02,.4)),board=[1.0])
SHOTS=S_; SHOTS[-1]['set']='book'
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL)
