"""SUDS & DUDS, a commercial for Shrimp Detective, Volume 2. q Dot, hero Shrimp Detective. 24 pictures a second, metres and seconds."""
SET='suds'
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; NQ=Quaternion(); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); exp=math.exp
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]; CREDIT=(0,3,'Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.','credit')
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**dict(dict(set=SET),**k))); S_[-1].setdefault('board',[sec*.5])
sh=lambda t,a=1.:a*sin(t*61)+.6*a*sin(t*97+1); ramp=lambda t,a,d:smooth((t-a)/d); cut=lambda t0,a,b:(lambda t:a if t<t0 else b)
step=lambda t0,a,b:seq([0,a],[t0-.021,a],[t0-.02,b],[9,b]); K_=lambda v:seq([0,v],[9,v])
hip=lambda:H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)); rest=lambda sx:H([.24,.02,-.38],(0,0,-1),(sx,0,0),25)
AT=(-.62,.85); HPOS=(-1.78,1.72)      # Dot, and the coat on the rail that is not a coat
D=lambda at=AT,yaw=0,**k:P(at,yaw,**dict(dict(t0=1.0,time=.35,blinks=[],lean=lambda t:(3+sh(t,.35),0)),**k)); BACK=P(HPOS,176,notail=1,blinks=[],look=at_(-1.8,4,1.5),hands=hands(L=rest(-1),R=rest(1)))
FACE=lambda **k:dict(dict(aa=K_(.45),smile=K_(.55),shock=K_(.35)),**k); arr=lambda t:smooth((t-.05)/.28)
FL=[((-1.9,-1.2,2.4),(-.6,.9,1.4),1.1,34,(1,.93,.84))]
_SH=SH
def SH(*a,**k): _SH(*a,**dict(dict(fill=FL),**k))
# 1
SH('Suds and Duds',1.75,'Low angle, crash zoom','Dot throws her arms open in her laundromat. A sock is stuck to her head and nobody mentions it. One of the coats on the rail is wearing a hat.',blur=.3,say='DOT: Suds and Duds!',vo=[('q1',.30)],sup=[(.10,1.9,'SUDS|AND DUDS','sell')],
   q=D(look=at_(-.5,-1.6,1.1),hands=hands(**{n:H(lambda t:mix([.20,.18,-.20],[.50,.18,.28],arr(t)),lambda t:mix([0,.4,-1],[.75,.35,.8],arr(t)),(0,1,.2),6,pole=(.5,-.3,-.9)) for n in 'LR'}),face=FACE()),hero=BACK,
   cam=dict(at=[[0,(-1.5,-3.4,.5)],[.45,(-1.02,-.55,1.10)],[2.,(-1.00,-.46,1.10)]],look=[[0,(-.6,1.5,1.9)],[.45,(-.86,1.1,1.36)],[2.,(-.85,1.1,1.36)]],lens=[[0,26],[.45,20],[2.,20]],roll=seq([0,-9],[.45,7],[2.,4]),shake_at=[.45],shake=.02,fstop=11,focus='q'),board=[1.0])
# 2
snap=lambda t:.9*exp(-max(0,t-.12)*7)*cos(max(0,t-.12)*22)
SH('Pastrami',1.9,'Medium','She snaps a white shirt open at you. It is mostly pastrami.',blur=.25,say='DOT: We get pastrami out!',vo=[('q2',.25)],sup=[(.25,2.2,'PASTRAMI?','sell')],
   world=dict(shirt=snap),q=D(look=at_(-.6,-1.6,1.5),hands=hands(**{n:H(lambda t:[.23,.40,-.02+.05*exp(-t*6)],(-.25,1,.35),(0,0,-1),50,pole=(.8,-.1,-.6)) for n in 'LR'}),face=FACE()),hero=BACK,
   cam=dict(at=[[0,(-.88,-1.05,1.22)],[2.1,(-.84,-.92,1.22)]],look=(-.74,.9,1.10),lens=22,roll=seq([0,6],[2.1,3]),shake_at=[.14],shake=.02,fstop=11,focus=(-.6,.45,1.2)),board=[1.0])
# 3
TW=.92
SH('It gets on you',1.5,'Straight on','Nobody speaks. Three slices hit the camera. She leans in and wipes the lens with a rag.',blur=.25,vo=[],say='SOUND: slap, slap, slap. Squeak.',
   world=dict(lens=dict(hits=[(.12,-.120,.055,.3),(.30,.125,.030,1.4),(.46,-.030,-.075,2.2)],tw=TW,wipe=lambda t:-.34+.76*smooth((t-TW)/.42))),
   q=D(look=at_(-.6,-1.2,1.52),lean=lambda t:(3+17*ramp(t,.6,.3),0),hands=hands(R=H(lambda t:mix([.20,.35,.0],[-.5+1.0*(1-smooth((t-TW)/.42)),.62,.14],ramp(t,.6,.25)),(0,1,.4),(0,1,-.2),10,pole=(.8,-.1,-.8))),face=FACE(aa=K_(.1),smile=K_(.8))),hero=BACK,
   cam=dict(at=(-.62,-.62,1.52),look=(-.62,.9,1.48),lens=24,fstop=16,focus=(-.62,-.05,1.5)),board=[.62,1.12])
# 4
SH('Dirty money?',2.5,'Close-up, tilted','She pushes in, checks nobody is listening and holds up a filthy hundred. Behind her, somebody is listening.',blur=.2,say='DOT: Dirty money? We wash it!',vo=[('q3',.20)],sup=[(.20,1.27,'DIRTY MONEY?','sell'),(1.27,2.7,'WE WASH IT!','sell')],
   world=dict(note='Left'),q=D((-.62,.70),look=looks((0,(-.1,-1,1.5)),(.02,(-1.6,-.6,1.5)),(.25,(-.62,-1.2,1.5))),lean=lambda t:(11+sh(t,.3),0),hands=hands(L=H([.26,.36,.12],(-.1,.6,1),(0,1,-.2),40,pole=(.9,-.1,-.7)),R=H([.19,.24,.12],(-.35,.25,1),(-1,.35,.1),6,pole=(.9,-.1,-.6))),face=FACE(aa=K_(.0),smile=lambda t:0 if 0 else 0) if 0 else FACE(aa=K_(.05),smile=K_(.45))),hero=BACK,
   cam=dict(at=[[0,(-.44,-.62,1.42)],[2.6,(-.48,-.44,1.42)]],look=(-.70,.75,1.47),lens=21,roll=seq([0,-9],[2.6,-6]),fstop=11,focus='q'),board=[.6,1.8])
# 5
SH('Extra fluffy!',2.1,'Wide, low','A dryer is full of clean money, and all of it comes out at once.',blur=.3,say='DOT: Extra fluffy!',vo=[('q4',.55)],sup=[(.55,2.5,'EXTRA FLUFFY!','sell')],fill=[((1.0,-.9,2.4),(1.9,1.8,1.4),1.1,55,(1,.93,.84))],
   world=dict(blow=[(.05,22),(.35,26),(.7,26),(1.05,24)]),q=D((1.42,1.62),18,look=at_(1.9,-1.6,1.4),lean=lambda t:(-5+sh(t,.5),0),hands=hands(**{n:H(lambda t:[.46,.20,.40+.05*sin(t*17)],(.4,.2,1),(0,1,.2),5,pole=(.7,-.3,-.7)) for n in 'LR'}),face=FACE(aa=K_(.8),smile=K_(.7))),
   cam=dict(at=[[0,(1.55,-.55,1.05)],[2.4,(1.62,-.35,1.05)]],look=(1.88,1.9,1.42),lens=22,roll=seq([0,-7],[2.4,-3]),shake_at=[.05,.7],shake=.02,fstop=11,focus='q'),board=[1.3])
# 6
TURN=1.75; HIT=2.95; C6=(-.98,-1.42,1.32); YH=math.degrees(math.atan2(AT[0]-HPOS[0],-(AT[1]-HPOS[1])))
SH('No questions asked',4.4,'Locked','The music stops. One of the coats turns round. It has a face, a hat and a revolver. BANG. The sock lands on the pile.',say='DOT: No questions asked!',vo=[('q5',.20)],sup=[(.20,1.5,'NO QUESTIONS|ASKED!','sell')],
   q=D(look=lambda t:(V((-.9,-1.6,1.4)).lerp(V((-1.55,.30,1.5)),smooth((t-2.35)/.2)),.62),lean=lambda t:(3+sh(t,.35)*(t<1.4),0),hands=hands(**{n:H([.36,.24,-.02],(.8,.6,.35),(0,.4,1),8,pole=(.5,-.3,-.9)) for n in 'LR'}),face=dict(aa=seq([0,.4],[1.35,.4],[1.6,0]),smile=seq([0,.6],[2.35,.6],[2.5,0]),shock=seq([0,.35],[2.35,.35],[2.5,1.3],[9,1.3]))),
   hero=P(HPOS,YH,notail=1,draws=TURN+.3,armw=lambda t:ramp(t,TURN+.25,.3),fling=lambda t:(V((0,0,0)),Quaternion((0,0,1),math.radians((176-YH)*(1-smooth((t-TURN)/.45))))),look=lambda t:(V((AT[0],AT[1],1.5)),.8*ramp(t,TURN+.1,.4)),gun=dict(to=(AT[0],AT[1],1.34),up=TURN+.45,dur=.32,shots=[HIT],down=HIT+.75),blinks=[2.4]),
   world=dict(sockoff=HIT),hit=[dict(t=HIT,what='q',at=(AT[0],AT[1]-.02),keep='sock',h0=1.7,dz=.045,rot=(-1.35,0,.9),k=dict(R=.46,H=.36,n=760,meat=11,spread=(.40,.66)),mid=1.0)],
   cam=dict(at=[[0,C6],[HIT+.05,C6],[HIT+.65,(-1.02,-1.42,.95)],[4.7,(-1.02,-1.34,.95)]],look=[[0,(-1.02,1.1,1.27)],[HIT+.05,(-1.02,1.1,1.27)],[HIT+.65,(-1.08,1.1,.86)],[4.7,(-1.08,1.1,.86)]],lens=24,fstop=9,focus=(-.9,1.1,1.4)),board=[.8,2.65,3.05,4.25])
# 7
SH('The line',3.9,'Medium close','Shrimp Detective looks at the sock. Then at us.',say='SHRIMP DETECTIVE: Money laundering is a crime. Even on cold.',vo=[('s1',.15)],
   hero=P(HPOS,35,notail=1,look=looks((0,(-.8,.6,.5)),(.12,(-1.1,-1.6,1.5)),w=1.),hands=hands(L=rest(-1),R=rest(1)),blinks=[2.3]),
   cam=dict(at=(-1.22,-.02,1.52),look=(-1.68,1.72,1.52),lens=30,fstop=6,focus='s'),board=[.9,3.2])
# 8
SH('The book',2.0,'Card','Volume 2, on the laundromat floor, with what is left of Dot. The sock is still striped.',set='sudsbook',vo=[],say='MUSIC: one last sting.',sup=[CREDIT],fill=[((-1.6,-2.3,2.0),(-.9,.2,.4),.9,30,(1,.93,.84))],
   piles=[dict(at=(-.50,.26),keep='sock',dz=.045,rot=(-1.35,0,.9),k=dict(R=.36,H=.26,n=560,meat=9,spread=(.38,.62)))],
   cam=dict(at=[[0,(-.93,-2.18,.62)],[2.1,(-.93,-2.06,.62)]],look=(-.92,.25,.42),lens=42,fstop=9,focus=(-1.2,.18,.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
