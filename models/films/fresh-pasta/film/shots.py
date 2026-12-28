"""FRESH PASTA (Melikoi, aged seven, on picture day). 24 pictures a second, metres and seconds.
m Melikoi as a boy (or, with who='mom', his mom when it is her eyes that glow), o his mom, p the school photographer, j the janitor, v grown-up Melikoi's narration."""
import math
from mathutils import Vector
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
import pasta as PA
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
KE=1.32                      # the boy's eyes, above what he stands on
# ------------------------------------------------ 1. the kitchen, morning
KP=(.10,1.13); BW=V((*PA.BOWL,PA.TH+.06)); kh=V((KP[0],KP[1],KE)); OP=(-.42,1.10)
def KID(at=KP,yaw=0,**k): d=P(at,yaw,look=at_(*BW,w=.7),lean=lambda t:(3+.8*sin(t*2.1),0)); d.update(k); return d
def MOM(at=OP,yaw=72,**k): d=P(at,yaw,look=at_(*kh,w=.8)); d.update(k); return d
K=dict(set='kitchen'); LB=(-.30,.62,PA.TH,.25)
SH('Seven',4.6,'Wide','A bright kitchen, morning. A small blue shrimp in a bow tie at the table, a bowl of cereal. Mom at the counter. "When I was seven, I had one rule."',**K,world=dict(lunch=((1.30,1.98),.90,.2)),vo=[('v1',.6)],m=KID(blinks=[1.2,3.9]),o=MOM(at=(1.30,1.48),yaw=180,look=at_(1.30,2.0,.9,w=.6)),cam=dict(at=[[0,(1.55,-2.55,1.42)],[4.6,(1.40,-2.36,1.39)]],look=(.15,1.05,.95),lens=26,fstop=8,focus=(.1,1.1,1.0)),board=[3.])
SH('Picture day',3.8,'Medium','Mom pats his feelers flat. "Picture day. Don\'t stare at anything."',**K,world=dict(lunch=((1.30,1.98),.90,.2)),vo=[('o1',.3)],m=KID(look=at_(-.4,1.1,1.45,w=.6),blinks=[.6,3.0]),o=MOM(hands=hands(R=H(lambda t:[.18,.42+.03*sin(t*6)*(t<1.8),.18],(.2,1,0),(0,0,-1),30,pole=(1,-.2,-.6))),blinks=[2.4]),cam=dict(at=(-.05,-1.15,1.40),look=(-.12,1.1,1.18),lens=32,fstop=5.6,focus=(-.15,1.1,1.1)),board=[1.4])
SH('Looking',3.4,'Close-up','He looks at his cereal. "I\'m not staring." Beat. "I\'m looking."',**K,vo=[('m1',.3),('m2',2.1)],m=KID(face={'smile':seq([1.6,0],[2.0,.5])},blinks=[1.7]),o=MOM(look=at_(*kh,w=.8)),cam=dict(at=(.40,.12,1.24),look=(.10,1.13,1.17),lens=40,fstop=4,focus='m'),board=[2.6])
SH('Glow',1.8,'Extreme close-up','His eyes begin to glow.',**K,m=KID(face={'smile':[[0,.5]]},blinks=[]),charge=(.3,1.2),cam=dict(at=[[0,(.18,.46,1.24)],[1.8,(.17,.54,1.24)]],look=(.10,1.13,1.22),lens=45,fstop=4,focus='m'),board=[1.5])
SH('Cereal',2.6,'Insert','Two beams of spaghetti. The cereal is spaghetti. The milk is spaghetti. The spoon is spaghetti.',**K,m=KID(face={'smile':[[0,.5]]},blinks=[2.2]),beams=[dict(t0=.25,t1=.95,to=BW,light=60)],hit=[dict(t=.45,what='cereal',at=PA.BOWL,z=PA.TH+.012,k=dict(R=.07,H=.10,n=120),mid=.06,puff=.12)],cam=dict(at=(.52,.22,1.02),look=(.10,.82,.68),lens=34,fstop=5,focus=BW,shake=.006),board=[.6,1.8])
SH('Lunch',3.0,'Medium','Mom looks at the bowl of spaghetti. Then at him. "That\'s lunch, then."',**K,world=dict(cereal=0,lunch=((-.32,.58),PA.TH,.1)),vo=[('o2',.9)],piles=[dict(at=PA.BOWL,z=PA.TH+.012,k=dict(R=.07,H=.10,n=120),seed=3)],m=KID(look=at_(-.42,1.1,1.5,w=.7),face={'smile':[[0,.4]]},blinks=[1.8]),o=MOM(at=(-.50,1.0),yaw=40,look=looks((0,BW),(.8,kh))),cam=dict(at=(-.05,-1.55,1.45),look=(-.15,1.0,1.05),lens=30,fstop=5.6,focus=(-.2,1.,1.)),board=[2.2])
# ------------------------------------------------ 2. picture day in the gym
G_=dict(set='gym'); KG=PA.STEP; gz=PA.SZ; ge=V((KG[0],KG[1],gz+KE)); PH=PA.PH; JN=PA.JN; ph=V((PH[0],PH[1],1.68)); LN=V((PA.TRI[0],PA.TRI[1]+.15,PA.TH_+.04))
def KD(**k): d=P(KG,0,z=gz,look=at_(*LN,w=.8),lean=lambda t:(2+.8*sin(t*2.1),0),face={'smile':[[0,.3]]}); d.update(k); return d
def PHO(**k): d=P(PH,180,look=at_(*ge,w=.8)); d.update(k); return d
mopping=hands(R=H(lambda t:[.05+.14*sin(t*2.6),.30,-.14],(0,1,-.5),(-1,0,0),70,pole=(.8,-.3,-.8)),L=H(lambda t:[-.02-.14*sin(t*2.6),.18,.12],(0,1,-.5),(1,0,0),70,pole=(.8,-.3,-.8)))
def JAN(at=JN,yaw=200,**k): d=P(at,yaw,look=at_(.3,.3,0,w=.5),lean=lambda t:(12,0),hands=mopping); d.update(k); return d
CPILE=dict(at=(.32,.28),k=dict(R=.24,H=.20,n=260),seed=3)
gw=dict(at=(-2.55,-2.35,1.55),look=(.35,.85,1.15),lens=23,fstop=8,focus=(0,.6,1.))
SH('Picture day',4.2,'Wide','The school gym. PICTURE DAY. A photographer behind a big camera. A janitor mops. The boy steps up. "Next."',**G_,vo=[('p1',2.8)],m=KD(blinks=[1.5]),p=PHO(look=at_(*LN,w=.6)),j=JAN(),mop='j',cam=gw,board=[3.2])
pcu=dict(at=(.42,.62,1.62),look=(0,-.22,1.62),lens=36,fstop=4,focus='p'); kcu=dict(at=(.20,.66,1.52),look=(0,1.30,1.49),lens=42,fstop=4,focus='m'); kmd=dict(at=(.30,.30,1.50),look=(0,1.30,1.38),lens=34,fstop=4.5,focus='m')
AWAY=V((.9,.8,.6)); UP=V((-.5,.7,2.5)); SIDE=V((-1.3,1.2,1.25))
SH('Look at the camera',2.6,'Close-up','"Look at the camera."',**G_,vo=[('p2',.4)],p=PHO(look=at_(*ge,w=.8),blinks=[2.1]),cam=pcu,board=[1.2])
SH('Not looking',2.2,'Close-up','He looks at the floor. Then the ceiling. Anywhere else.',**G_,m=KD(look=looks((0,LN),(.35,AWAY),(1.3,UP),w=.6),face={'smile':[[0,.2]]},blinks=[1.0]),cam=kmd,board=[.9,1.9])
SH('Up here',3.6,'Close-up','"Up here, buddy. At the camera."',**G_,vo=[('p7',.25)],p=PHO(look=at_(*ge,w=.8),face={'smile':[[0,.3]]},blinks=[1.9]),cam=pcu,board=[1.4])
birdie_up=hands(L=H(lambda t:mix([.30,.30,-.30],[.26,.40,.32],smooth((t-.4)/.5)),(0,.3,1),(1,0,0),80,pole=(.8,-.3,-.8)))
BIRD=V((-.30,.14,1.62))
SH('The birdie',3.2,'Medium','He holds up a rubber birdie and squeaks it. "Look at the birdie!"',**G_,vo=[('p4',1.2)],p=PHO(look=looks((0,ge),(1.0,BIRD)),hands=birdie_up,blinks=[.8]),held=[dict(who='p',hand='Left',thing='birdie',off=(0,0,.12),name='birdie')],cam=dict(at=(.75,1.05,1.50),look=(-.10,-.10,1.50),lens=30,fstop=5,focus='p'),board=[2.4])
SH('Anywhere else',1.8,'Close-up','Squeak. Squeak. He stares hard at the wall.',**G_,m=KD(look=looks((0,BIRD),(.25,SIDE),w=.6),face={'frown':[[0,.4]]},blinks=[]),cam=kmd,board=[1.2])
SH('Look at it',3.8,'Close-up','The photographer leans in. "Look at it. Look at it. Look at it!"',**G_,vo=[('p8',.25)],p=PHO(look=at_(*ge,w=.8),lean=lambda t:(4+6*smooth((t-.2)/.4)+4*smooth((t-2.4)/.4),0),face={'frown':[[0,.5]]},blinks=[]),cam=pcu,board=[2.6])
SH('He looks',1.8,'Close-up','So he looks. Very hard.',**G_,m=KD(look=looks((0,SIDE),(.25,LN),w=.8),face={'smile':[[0,.5]]},blinks=[]),charge=(.5,1.0),cam=kcu,board=[1.5])
SH('The camera',2.6,'Wide','The camera is spaghetti. The tripod is spaghetti.',**G_,m=KD(face={'smile':[[0,.5]]}),p=PHO(look=at_(*LN,w=.6),face={'shock':seq([.7,0],[.9,.6])}),j=JAN(),mop='j',beams=[dict(t0=.25,t1=.95,to=LN,light=70)],hit=[dict(t=.45,what='camera',at=CPILE['at'],z=0,k=CPILE['k'],mid=.6,puff=.35)],cam=dict(at=(-2.1,.45,1.25),look=(0,.65,.95),lens=27,fstop=7,focus=(0,.5,1.)),board=[.6,1.9])
SH('A rental',2.6,'Close-up','The photographer looks down at the pile. "That was a rental."',**G_,world=dict(tripod=0),vo=[('p3',.55)],p=PHO(look=at_(.32,.28,0,w=.7),face={'frown':[[0,.4]]},blinks=[.3,2.3]),piles=[CPILE],cam=dict(at=(.55,.75,1.55),look=(.05,-.2,1.45),lens=34,fstop=4.5,focus='p'),board=[1.2])
SH('Mop',3.0,'Medium','The janitor mops it all into his bucket. A new camera is already up. He does not look up.',**G_,world=dict(tripod=1),j=JAN(at=(.95,.42),yaw=-80,look=at_(.3,.3,0,w=.4)),mop='j',piles=[CPILE],cam=dict(at=(2.0,-1.75,1.35),look=(.6,.45,.70),lens=26,fstop=6,focus=(.7,.4,.7)),board=[1.5])
SH('Close your eyes',4.2,'Close-up','The photographer, tired. "Okay. Maybe just close your eyes."',**G_,vo=[('p9',.3)],p=PHO(look=looks((0,V((.3,.4,1.2))),(1.2,ge)),face={'frown':[[0,.3]]},blinks=[.9,3.4]),cam=pcu,board=[2.4])
lens=dict(at=(0,.37,1.44),look=(0,1.30,1.47),lens=34,fstop=5,focus='m')
SH('Hold it',5.2,'Medium','Through the lens: he shuts his eyes and smiles. It works. "Perfect. Hold it." Then FLASH. His eyes pop open. They glow. All one shot.',**G_,vo=[('p10',.7)],m=KD(look=at_(*LN,w=.8),shut=.35,open=3.42,face={'smile':seq([0,.3],[.7,1.0],[3.4,1.],[3.5,0]),'shock':seq([3.4,0],[3.5,1.])},blinks=[]),flash=3.35,beams=[dict(t0=4.05,t1=5.2,to=ph,light=80)],cam=lens,board=[2.0,3.75,4.7])
SH('The photographer',3.0,'Wide','The photographer is spaghetti. His beret lands on top. The camera is fine.',**G_,m=KD(look=at_(*ph,w=.8),face={'shock':[[0,.6]]}),p=PHO(look=at_(*ge,w=.8),face={'shock':[[0,.5]]}),beams=[dict(t0=-.3,t1=.95,to=ph,light=80)],hit=[dict(t=.42,what='p',at=PH,z=0,k=dict(R=.40,H=.38,n=420),keep='beret',h0=1.8,dz=-.02,rot=(.15,0,.4))],cam=dict(at=(-2.0,-1.1,1.30),look=(0,.35,1.0),lens=27,fstop=7,focus=(0,.2,1.)),board=[.5,1.8])
PPILE=dict(at=PH,k=dict(R=.40,H=.38,n=420),seed=3,keep='beret',dz=-.02,rot=(.15,0,.4))
def up(t): return smooth((t-.25)/.45)-smooth((t-1.65)/.45)
eat=hands(R=H(lambda t:mix([.12,.32,.06],[.045,.315,.205],up(t)),lambda t:mix((-.8,.6,.1),(-.75,.65,.05),up(t)),lambda t:mix((-.2,-.5,-1),(-.55,-.65,-.55),up(t)),58,pole=(.9,.1,-.8)))
SH('Lunch break',7.6,'Medium close','The janitor, by his bucket, has a fork. He tries it. "Mmm. Oh, that\'s good." He nods. Then he thinks about it. "Tastes like fettuccine. On rice."',**G_,vo=[('j1',1.85),('j2',4.45)],j=JAN(at=(1.75,.48),yaw=-25,look=looks((0,V((.2,-1.5,1.6))),(4.2,V((2.0,.1,1.0))),(5.9,V((.2,-1.5,1.6))),w=.6),lean=lambda t:(2+5*smooth((t-3.3)/.25)-5*smooth((t-3.7)/.25),0),hands=eat,face={'oo':seq([.55,0],[.7,1.],[1.4,1.],[1.6,0]),'smile':seq([3.0,0],[3.4,.6],[4.3,.6],[4.6,0],[6.9,0],[7.2,.4])},blinks=[1.7,4.1,6.4]),noodle=dict(kind='fork',who='j',slurp=(.75,1.5),sauce=.0),piles=[dict(at=PA.BKT,z=.05,k=dict(R=.12,H=.24,n=200),seed=4)],cam=dict(at=(1.20,-.40,1.62),look=(1.80,.50,1.45),lens=34,fstop=4.5,focus='j'),board=[1.0,3.4,6.2])
# ------------------------------------------------ 3. the kitchen, evening
E=dict(set='evening',world=dict(bowl=0)); MP=(PA.FR[0]-.12,PA.FR[1]-.70); mh=V((MP[0],MP[1],1.56)); pho=V(PA.PHOTO)
def MM(**k): d=P(MP,180,who='mom',voice='o',look=at_(*pho,w=.8)); d.update(k); return d
SH('The fridge',2.6,'Insert','That night, the picture is on the fridge. Eyes wide open. Glowing.',**E,cam=dict(at=(PA.PHOTO[0]+.05,PA.FR[1]-.62,1.36),look=PA.PHOTO,lens=42,fstop=5,focus=PA.PHOTO),board=[1.3])
SH('Lovely',3.4,'Close-up','Mom looks at it for a long time. "Oh. It\'s lovely." Her eyes begin to glow.',**E,vo=[('o3',.4)],m=MM(face={'smile':seq([1.0,0],[1.6,.5])},blinks=[2.0]),charge=(2.5,.8),cam=dict(at=(-1.45,1.62,1.58),look=(MP[0],MP[1],1.50),lens=34,fstop=4,focus='m'),board=[2.0,3.2])
SH('Fridge pasta',2.0,'Wide','The photo is spaghetti. It slides down the fridge.',**E,m=MM(face={'smile':[[0,.5]]}),beams=[dict(t0=.15,t1=.80,to=pho,light=60)],hit=[dict(t=.35,what='photo',at=(PA.PHOTO[0]+.06,PA.FR[1]-.16),z=0,k=dict(R=.13,H=.10,n=110),mid=1.2,puff=.15)],cam=dict(at=(-1.05,-.25,1.50),look=(-2.12,1.55,1.02),lens=25,fstop=6,focus=(-2.1,1.5,1.0)),board=[.5,1.5])
SH('Just looking',2.8,'Close-up','She does not look away. "I was just looking."',**E,vo=[('o4',.5)],m=MM(look=looks((0,pho),(2.0,V((-1.6,1.3,1.55)))),face={'smile':[[0,.4]]},blinks=[1.9]),piles=[dict(at=(PA.PHOTO[0]+.06,PA.FR[1]-.16),k=dict(R=.13,H=.10,n=110),seed=3)],cam=dict(at=(-1.45,1.62,1.58),look=(MP[0],MP[1],1.50),lens=34,fstop=4,focus='m'),board=[2.4])
SH('Fresh Pasta',5.0,'Card','The title, written in spaghetti on a checked tablecloth.',set='title',card=1,cam=dict(at=(0,-.62,1.95),look=(0,-.075,0),lens=50,fstop=11,focus=(0,0,0)),board=[3.])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
