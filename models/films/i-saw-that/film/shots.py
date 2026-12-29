"""I SAW THAT (Eye Witness orders a large pepperoni at Tony's Pizza, where the kitchen is open). 24 pictures a second, metres and seconds.
e Eye Witness, c the pizza cook, p Pig Man (next in line). The dough, the trash-can lid, the raccoon, spit and mud are in pizza.extras."""
import math
from mathutils import Vector
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
import pizza as PZ
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
Z=PZ.CT; DO=V((*PZ.DO,Z)); CK=PZ.CK; EWP=PZ.EW; PG=PZ.PG; TC=PZ.TC
ce=V((CK[0],CK[1],1.72)); ee=V((EWP[0],EWP[1],1.62)); pe=V((PG[0],PG[1],1.62)); CAN=V((*TC,PZ.TH))
K=dict(set='pizza')
# ---- people
def EYE(at=EWP,yaw=180,**k): d=P(at,yaw,look=at_(*ce,w=.6),gaze=lambda t:(0,-6),pupil=lambda t:1.); d.update(k); return d
def COOK(at=CK,yaw=0,**k): d=P(at,yaw,clip='77_02',t0=1.0,time=.35,look=at_(*DO,w=.6),lean=lambda t:(14+1.*sin(t*1.7),0)); d.update(k); return d
def PIG(at=PG,yaw=165,**k): d=P(at,yaw,look=at_(*ce,w=.7)); d.update(k); return d
def point(t0,hi=.25,out=.10): return hands(R=H(lambda t:mix([.16,.10,-.42],[out,.50,hi],smooth((t-t0)/.18)),(0,1,.35),(0,0,-1),75,point=True,pole=(.8,-.2,-.8)))
def both(t0): return hands(R=H(lambda t:mix([.16,.10,-.42],[.16,.42,.22],smooth((t-t0)/.15)),(0,1,.6),(0,-1,0),5,pole=(.8,-.2,-.8)),L=H(lambda t:mix([.16,.10,-.42],[.18,.40,.24],smooth((t-t0-.03)/.15)),(0,1,.6),(0,-1,0),5,pole=(.8,-.2,-.8)))
def knead(t0=-9,t1=99):
    """both palms on the dough, rocking it back and forth"""
    w=lambda t:smooth((t-t0)/.25)*(1-smooth((t-t1)/.25))
    return hands(R=H(lambda t:mix([.20,.12,-.40],[.07,.50+.05*sin(t*9),-.33],w(t)),(0,1,-.6),(0,0,-1),15,pole=(.8,-.2,-.8)),L=H(lambda t:mix([.20,.12,-.40],[.07,.50-.05*sin(t*9),-.33],w(t)),(0,1,-.6),(0,0,-1),15,pole=(.8,-.2,-.8)))
hip=hands(R=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)),L=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)))
def toss(t0,dur=.35,hi=.35):
    """left hand flips something back over his left shoulder"""
    return hands(L=H(lambda t:mix([.10,.48,-.30],[.35,-.05,hi],smooth((t-t0)/dur)),(0,1,0),(0,0,-1),40,pole=(.9,.2,-.6)))
# ---- the camera, often
over=dict(at=(.66,-1.10,1.80),look=(-.14,.55,1.28),lens=32,fstop=5,focus=(0,.75,1.4))          # over his shoulder, at the cook
def ecu(d=.95,lens=42): return dict(at=(.12,EWP[1]+d,1.64),look=(0,EWP[1],1.62),lens=lens,fstop=3.5,focus='e')   # the cook's side, at the eye
two=dict(at=(-1.55,-1.65,1.70),look=(.40,-.25,1.40),lens=24,fstop=6,focus=(.5,-.3,1.4))
cook_cu=dict(at=(-.20,-.40,1.70),look=(0,CK[1],1.60),lens=40,fstop=4,focus='c')
CK2=(-.65,.86); ck2=V((*CK2,1.72)); cook2_cu=dict(at=(-.30,-.25,1.70),look=(*CK2,1.62),lens=42,fstop=4,focus='c')
kneading=dict(at=(*PZ.DO,Z),yaw=180,rock=lambda t:.18*sin(t*6),nod=lambda t:.15*abs(sin(t*6)),size=.55)
# ------------------------------------------------ 1. the order
SH("Tony's Pizza",4.4,'Wide','Tony\'s Pizza at night. An open kitchen. Eye Witness at the counter, Pig Man behind him in line. "One large pepperoni, please."',**K,vo=[('e1',1.7)],e=EYE(blinks=[.9,3.9]),c=COOK(look=at_(*ee,w=.6),lean=lambda t:(3+1*sin(t*1.5),0),hands=hip),p=PIG(look=at_(*ce,w=.5)),cam=dict(at=(-2.05,-2.05,1.78),look=(.25,.55,1.15),lens=22,fstop=8,focus=(0,0,1.3)),board=[3.0])
SH('One large pepperoni',3.0,'Medium','The cook slaps a ball of dough on the board. "One large pepperoni."',**K,vo=[('c1',.9)],e=EYE(),c=COOK(hands=knead(t0=.15)),dough=[dict(kind='plain',at=[[0,tuple(DO+V((0,0,.35)))],[.32,tuple(DO)]])],cam=over,board=[1.6])
SH('The secret ingredient',2.8,'Insert','He leans over the dough and spits on it. Then he kneads it in.',**K,c=COOK(lean=lambda t:(14+16*smooth((t-.5)/.4)-16*smooth((t-1.6)/.4),0),hands=knead(t0=1.8),face={'oo':seq([1.0,0],[1.15,.8],[1.4,0])}),dough=[dict(kind='plain',show=(-9,1.5)),dict(kind='spit',show=(1.5,99))],spit=dict(who='c',t=1.15,to=tuple(DO+V((.03,-.02,.03)))),cam=dict(at=(.95,.28,1.40),look=(0,.50,1.18),lens=30,fstop=4.5,focus=tuple(DO)),board=[1.3])
SH('I saw that!',2.2,'Close-up','His pupil shrinks to a dot. He points. "I saw that!"',**K,vo=[('e2',.2)],e=EYE(hands=point(.45),face={'shock':seq([.25,0],[.45,.8])},pupil=lambda t:1-.45*smooth((t-.2)/.25),blinks=[]),cam=ecu(),board=[1.5])
SH('Again',3.9,'Medium','The cook flips the dough over his shoulder into the trash can. "Okay, okay. I\'ll do it again."',**K,vo=[('c2',.95)],e=EYE(hands=point(-1)),c=COOK(look=looks((0,DO),(.9,ee),w=.6),hands=toss(.15)),dough=[dict(kind='spit',hold=('c','Left',.15,.55),fly=(.55,.45,tuple(CAN+V((0,0,-.10))),.40,1,'Y'),show=(-9,1.05))],lid=[[0,1.75],[.6,1.75],[.75,2.3],[1.0,1.75]],cam=dict(at=(-.75,-.95,1.72),look=(.45,.75,1.20),lens=27,fstop=6,focus=(.2,.9,1.3)),board=[.5,2.4])
SH('No spitting',6.2,'Two-shot','He leans past Eye Witness to Pig Man. "Jeez. No spitting, apparently." Pig Man nods. "This guy doesn\'t like my spit."',**K,vo=[('c3',.3),('c4',3.45)],e=EYE(look=at_(*ce,w=.6)),c=COOK(look=at_(*pe,w=.8),lean=lambda t:(8,-8),hands=hip,face={'frown':[[0,.3]]}),p=PIG(look=looks((0,ce),(5.6,ce+V((0,0,-.35))),(5.85,ce),w=.8),face={'frown':seq([3.0,0],[3.4,.4])},blinks=[2.2,5.0]),cam=two,board=[1.6,4.4])
SH('Fresh dough',3.4,'Medium','A fresh dough. He spins it on one finger, the way the pros do. Then he throws it high.',**K,e=EYE(),c=COOK(look=looks((0,DO+V((0,0,.6))),(1.55,V((0,.2,4.))),w=.8),lean=lambda t:(4-10*smooth((t-1.5)/.3),0),hands=hands(R=H(lambda t:mix([.10,.38,.10],[.05,.25,.62],smooth((t-1.35)/.2)),(0,.1,1),(0,-1,0),5,point=True,pole=(.8,-.2,-.8)))),dough=[dict(kind='plain',spin=9,hold=('c','Right',-9,1.5,(0,0,.08)),fly=(1.5,.6,(.9,.9,3.6),.3))],cam=over,board=[.9,1.7])
SH('The puddle',2.0,'Insert','It comes down by the open back door, in a puddle of mud. Splat.',**K,dough=[dict(kind='mud',at=[[0,(PZ.PD[0],PZ.PD[1],2.4)],[.45,(PZ.PD[0],PZ.PD[1],.004)]],spin=3,yaw=.4)],splash=(.45,(PZ.PD[0],PZ.PD[1],.02)),cam=dict(at=(1.50,1.45,.80),look=(2.10,2.15,.10),lens=30,fstop=5,focus=(2.05,2.05,.05)),board=[1.2])
SH('Back on the board',2.6,'Medium','The muddy dough is back on the board. He kneads it like nothing happened.',**K,e=EYE(),c=COOK(hands=knead(),face={'smile':[[0,.3]]}),dough=[dict(kind='mud')],cam=over,board=[1.4])
SH('I saw that!',2.0,'Close-up','Closer. Both hands up. "I saw that!"',**K,vo=[('e3',.15)],e=EYE(hands=both(.15),face={'shock':seq([.1,.4],[.3,1.])},pupil=lambda t:.55-.2*smooth((t-.15)/.2),blinks=[]),cam=dict(ecu(.82,48),shake=.012,shake_at=[.45]),board=[1.0])
SH('Dirt and mud',5.8,'Two-shot','He sighs to Pig Man. "Oh, jeez. This guy really doesn\'t like dirt and mud in his pizza." Into the can it goes.',**K,vo=[('c5',.3)],e=EYE(hands=both(-1)),c=COOK(look=looks((0,pe),(4.9,CAN)),lean=lambda t:(8,-8),hands=toss(4.9,.3,.30),face={'frown':[[0,.4]]}),p=PIG(look=at_(*ce,w=.8),face={'frown':[[0,.3]]}),dough=[dict(kind='mud',hold=('c','Left',4.85,5.15),fly=(5.15,.4,tuple(CAN+V((0,0,-.10))),.30,1,'Y'),show=(-9,5.55))],cam=two,board=[2.5,5.3])
SH('From the trash',3.4,'Medium','He fishes the first dough back out of the trash. Spit, peel and all. Something in the can looks out.',**K,e=EYE(),c=COOK(look=at_(*CAN,w=.8),lean=lambda t:(10+18*smooth((t-.3)/.4)-18*smooth((t-1.5)/.4),12*smooth((t-.2)/.4)),hands=hands(L=H(lambda t:mix([.15,.30,-.30],[.40,.25,-.55],smooth((t-.4)/.4)) if t<1.5 else mix([.40,.25,-.55],[.20,.45,-.05],smooth((t-1.5)/.4)),(0,1,-.5),(0,0,-1),45,pole=(.9,.2,-.6)))),dough=[dict(kind='trash',hold=('c','Left',1.2,99,(0,0,-.04)),show=(1.2,99))],lid=[[0,1.75],[.5,2.4]],coon=dict(at=(TC[0],TC[1],.15),yaw=180,up=-55,z=[[0,0],[1.9,0],[2.3,.42]],show=(1.9,99)),cam=dict(at=(.40,-.20,1.50),look=(.98,1.05,1.0),lens=30,fstop=5,focus=(.9,1.0,1.1)),board=[1.0,2.8])
SH('I SAW THAT!',2.0,'Extreme close-up','The eye, all of it. "I SAW THAT!"',**K,vo=[('e4',.1)],e=EYE(hands=both(-1),face={'shock':[[0,1.1]]},pupil=lambda t:.30-.08*smooth((t-.1)/.2)+.03*sin(t*60),gaze=lambda t:(1.5*sin(t*47),-6+1.5*sin(t*53)),blinks=[]),cam=dict(ecu(.55,55),shake=.02,shake_at=[.25,.6]),board=[.9])
SH('No trash pizza',3.4,'Medium','The cook drops it back in the can. "Fine. No trash pizza for him."',**K,vo=[('c6',.3)],e=EYE(hands=both(-1)),c=COOK(look=at_(*ee,w=.6),lean=lambda t:(6,8),hands=hands(L=H(lambda t:mix([.20,.45,-.05],[.42,.20,-.25],smooth((t-.9)/.35)),(0,1,-.5),(0,0,-1),45,pole=(.9,.2,-.6))),face={'frown':[[0,.5]]}),dough=[dict(kind='trash',hold=('c','Left',-9,1.25,(0,0,-.04)),fly=(1.25,.3,tuple(CAN+V((0,0,-.15))),.10),show=(-9,1.55))],lid=2.4,coon=dict(at=(TC[0],TC[1],.45),yaw=180,up=-55),cam=over,board=[.6,2.4])
SH('Turn around',2.0,'Close-up','He twirls a finger. "Turn around."',**K,vo=[('c7',.3)],c=COOK(look=at_(*ee,w=.7),lean=lambda t:(4,0),hands=hands(R=H(lambda t:[.12+.05*cos(t*12),.40,.30+.05*sin(t*12)],(0,.3,1),(0,0,-1),70,point=True,pole=(.8,-.2,-.8)))),cam=cook_cu,board=[.8])
# ------------------------------------------------ 2. facing the window
SH('Facing the window',4.2,'Wide','Eye Witness faces the front window now. Behind his back the raccoon is up on the counter, kneading his dough. "I saw that."',**K,vo=[('e6',2.4)],e=EYE(yaw=0,look=at_(0,-2.3,1.62,w=.5),gaze=lambda t:(0,0),pupil=lambda t:.8,blinks=[1.2]),c=COOK(at=CK2,look=at_(*DO,w=.6),hands=hip,lean=lambda t:(5,0)),dough=[dict(kind='plain')],coon=kneading,cam=dict(at=(2.35,-.75,1.55),look=(-.40,-.60,1.25),lens=24,fstop=7,focus=(0,-.45,1.4)),board=[2.0,3.6])
SH("You're facing the window",2.4,'Close-up','The cook looks at the back of his head. "You\'re facing the window."',**K,vo=[('c8',.3)],c=COOK(at=CK2,look=at_(*ee,w=.7),lean=lambda t:(6,0),hands=hip,face={'frown':[[0,.4]]}),coon=kneading,dough=[dict(kind='plain')],cam=cook2_cu,board=[1.2])
SH('Everything',3.4,'Close-up','From the street, through the glass: the eye, and in the window, everything behind him. "I saw... everything."',**K,vo=[('e7',.4)],e=EYE(yaw=0,look=at_(0,-2.3,1.62,w=.5),gaze=lambda t:(0,0),pupil=lambda t:.8-.25*smooth((t-1.3)/.6),face={'worry':[[0,.5]]},blinks=[]),c=COOK(at=CK2,look=at_(*ee,w=.7),hands=hip),coon=kneading,dough=[dict(kind='plain')],cam=dict(at=(.42,-2.95,1.58),look=(.08,EWP[1],1.56),lens=60,fstop=3.5,focus='e'),board=[2.2])
SH('Next',1.8,'Close-up','"Next."',**K,vo=[('c9',.3)],c=COOK(at=CK2,look=at_(*pe,w=.7),lean=lambda t:(4,-10),hands=hip),cam=cook2_cu,board=[.9])
PG2=(.25,-.48)
SH('Everything on it',3.6,'Two-shot','Pig Man steps up, happy. "One large. Everything on it." The cook looks at the trash can.',**K,vo=[('p1',.3)],e=EYE(at=(-.95,-.70),yaw=0,look=at_(-.9,-2.3,1.62,w=.5),pupil=lambda t:.8),p=PIG(at=PG2,yaw=180,look=at_(*ck2,w=.7),face={'smile':[[0,.6]]}),c=COOK(at=CK2,look=looks((0,V((PG2[0],PG2[1],1.6))),(2.9,CAN)),hands=hip),cam=dict(at=(-1.80,-1.80,1.62),look=(.10,.35,1.30),lens=25,fstop=6,focus=(.2,-.2,1.4)),board=[1.6,3.3])
SH('Everything',3.8,'Wide','He tips the whole can out on the counter, raccoon and all. Pig Man is delighted. Eye Witness does not turn around.',**K,e=EYE(at=(-.95,-.70),yaw=0,look=at_(-.9,-2.3,1.62,w=.5),pupil=lambda t:.8-.55*smooth((t-1.0)/.4),face={'shock':seq([.9,0],[1.2,1.])}),p=PIG(at=PG2,yaw=180,look=at_(*DO,w=.7),face={'smile':seq([0,.5],[1.0,1.])}),c=COOK(at=(.35,.95),hands=both(-1),look=at_(*DO,w=.6)),tip=(.3,.7),lid=2.4,heap=.6,coon=dict(at=(PZ.DO[0]+.10,PZ.DO[1]+.05,Z),yaw=200,z=[[0,.60],[.6,.60],[1.0,.05]],show=(.7,99),size=.55,rock=lambda t:.1*sin(t*3)),cam=dict(at=(2.30,-1.85,1.70),look=(-.20,.10,1.15),lens=23,fstop=7,focus=(0,-.2,1.3)),board=[1.0,3.2])
PILE=dict(heap=-5.,nocan=True,coon=dict(at=(PZ.DO[0]+.10,PZ.DO[1]+.05,Z+.05),yaw=200,size=.55,rock=lambda t:.1*sin(t*3)))
SH('Extra spit',3.4,'Two-shot','Pig Man looks at the pile and beams. "Could I get extra spit?"',**K,**PILE,vo=[('p2',.4)],e=EYE(at=(-.95,-.70),yaw=0,look=at_(-.9,-2.3,1.62,w=.5),pupil=lambda t:.25,face={'shock':[[0,1.]]}),p=PIG(at=PG2,yaw=180,look=looks((0,DO),(.3,ce),w=.8),face={'smile':[[0,1.]]}),c=COOK(look=at_(PG2[0],PG2[1],1.6,w=.7),hands=hip,lean=lambda t:(4,0)),cam=dict(at=(-.55,.45,1.62),look=(.25,-.48,1.50),lens=28,fstop=5,focus='p'),board=[1.6])
SH('Extra spit',3.0,'Insert','The cook leans over the pile and spits on it.',**K,**PILE,c=COOK(look=at_(*DO,w=.8),lean=lambda t:(14+16*smooth((t-.4)/.4),0),hands=hip,face={'oo':seq([1.0,0],[1.15,.8],[1.4,0])}),spit=dict(who='c',t=1.15,to=tuple(DO+V((.02,-.02,.10))),size=1.6,drops=3),cam=dict(at=(1.10,.10,1.48),look=(0,.55,1.30),lens=26,fstop=5,focus=tuple(DO)),board=[1.3])
SH('I Saw That',5.0,'Card','The title, on the lid of a pizza box: I SAW THAT.',set='box',cam=dict(at=[[0,(0,-.52,.86)],[5,(0,-.46,.78)]],look=(0,-.02,.05),lens=40,fstop=11,focus=(0,0,.05)),board=[3.])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
