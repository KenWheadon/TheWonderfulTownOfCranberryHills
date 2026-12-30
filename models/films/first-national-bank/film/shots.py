"""FIRST NATIONAL BANK, a commercial for Shrimp Detective, Volume 2. b Brenda, hero Shrimp Detective. 24 pictures a second, metres and seconds."""
SET='bank'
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
BP=(.10,.62); D1=(.40,.02); D2=(-.43,-.02)      # Brenda, the dish she shows, and the dish nobody mentions
B=lambda at=BP,yaw=0,**k:P(at,yaw,**dict(dict(t0=1.0,time=.25,blinks=[],lean=lambda t:(6,0)),**k)); FACE=lambda **k:dict(dict(aa=K_(.0)),**k); near=lambda *p:lambda t:(V(p),.95)
FL=[((-.5,-1.6,2.1),(.1,.8,1.5),.8,26,(1,.92,.80))]
_SH=SH
def SH(*a,**k): _SH(*a,**dict(dict(fill=FL),**k))
hold=lambda x,z=-.20,f=.42:H([x,f,z],(-.1,1,.0),(0,0,-1),12,pole=(.8,-.1,-.7))
KN=lambda o,a,h:V(o)+V((sin(a)*h,0,cos(a)*h))      # where the knob of a lid is
grab=lambda f,**k:H(lambda t:list(f(t)+V((0,.105,.035))),(0,1,-.45),(0,0,-1),48,world=1,pole=(.9,-.1,-.2),**k)
# 1
SLAM=.42
SH('First National Bank',1.75,'Low angle, crash zoom','Brenda does not blink. She puts two cheeseburgers on the counter, hard. There is a covered dish beside her with something sticking out of it.',blur=.3,say='BRENDA: First National Bank.',vo=[('b1',.35)],sup=[(.10,1.9,'FIRST|NATIONAL BANK','sell')],
   world=dict(slam=dict(t=SLAM,at=[(.0,-.04),(.32,-.0)])),
   b=B(look=near(-.1,-1.6,1.5),lean=lambda t:(4+9*ramp(t,SLAM-.15,.12),0),hands=hands(**{n:H(lambda t,s=(1 if n=='L' else -1):[(.22 if n=='L' else .10),.48,-.06+.28*(1-ramp(t,SLAM-.13,.13))],(0,1,-.15),(0,0,-1),22,pole=(.9,-.1,-.4)) for n in 'LR'}),face=FACE()),
   cam=dict(at=[[0,(-1.3,-3.5,.7)],[.45,(.22,-.66,1.36)],[2.,(.21,-.58,1.36)]],look=[[0,(0,.6,1.8)],[.45,(.08,.6,1.35)],[2.,(.08,.6,1.35)]],lens=[[0,26],[.45,20],[2.,20]],roll=seq([0,9],[.45,-7],[2.,-4]),shake_at=[SLAM],shake=.03,fstop=11,focus='b'),board=[1.0])
# 2
L2=lambda t:(V((.10*ramp(t,.75,.3),.10*ramp(t,.75,.3),.30*ramp(t,.75,.3))),.50*ramp(t,.75,.3))
SH('Kept warm',2.2,'Medium','She lifts a silver lid. Your savings are burgers, and they are steaming.',say='BRENDA: Your savings. Kept warm.',vo=[('b2',.15)],sup=[(.15,.95,'YOUR SAVINGS','sell'),(.95,2.3,'KEPT WARM','sell')],
   world=dict(dish1=dict(at=D1,lift=L2)),
   b=B((.08,.62),look=near(.05,-1.4,1.5),lean=lambda t:(13,0),hands=hands(L=grab(lambda t:KN(V((*D1,1.078))+L2(t)[0],L2(t)[1],.46)),R=hold(.22,-.25,.36)),face=FACE(smile=lambda t:0 if 0 else 0) if 0 else FACE()),
   cam=dict(at=[[0,(.20,-1.00,1.52)],[2.2,(.20,-.88,1.50)]],look=(.22,.6,1.42),lens=22,roll=seq([0,5],[2.2,3]),fstop=11,focus=(.2,.4,1.4)),board=[1.6])
# 3
ST=.55; X3=(-.02,.10)
ZS=lambda t:.17+.25*ramp(t,.05,.25)-(.42-.022)*smooth((t-ST+.09)/.09) if t<ST+.35 else .022+.16*ramp(t,ST+.35,.2)
SH('Approved',1.45,'Close, low over the counter','Nobody speaks. She stamps a loan application. It was a cheeseburger.',blur=.25,vo=[],say='SOUND: SPLAT.',
   world=dict(stamp=dict(t=ST,at=X3,z=ZS),dish2=1),
   b=B((.14,.60),look=near(0,-1.2,1.35),lean=lambda t:(16,0),hands=hands(R=H(lambda t:[X3[0]-.01,X3[1]+.095,1.06+ZS(t)+.165],(0,1,-.05),(-1,0,0),58,world=1,pole=(.9,-.1,-.2)),L=hold(.30,-.25,.40)),face=FACE()),
   cam=dict(at=(.22,-.74,1.36),look=(.04,.20,1.33),lens=21,roll=seq([0,-5],[9,-5]),shake_at=[ST],shake=.035,fstop=14,focus=(.02,.0,1.2)),board=[.42,.80])
# 4
SH('Interest',2.7,'Close-up, tilted','She comes closer and whispers. The interest lands on the camera, one slice at a time.',blur=.2,say='BRENDA: We pay interest. In pickles.',vo=[('b3',.15)],sup=[(.15,1.25,'WE PAY INTEREST','sell'),(1.30,2.8,'IN PICKLES','sell')],
   world=dict(jar=1,pickles=dict(hits=[(1.35,-.125,.065,.3),(1.62,.130,.075,1.2),(1.88,-.140,-.045,2.),(2.10,.145,-.030,.7)])),
   b=B((.05,.60),look=near(.06,-1.0,1.45),lean=lambda t:(9+6*ramp(t,.0,1.2),0),hands=hands(L=H([.23,.34,-.03],(-.3,1,.2),(-1,0,0),42,pole=(.9,-.1,-.7)),R=H(lambda t:[.16,.36+.16*max(0,sin((t-1.25)*11))*(t>1.2),.02],(-.2,1,.3),(-.3,0,-1),18,pole=(.9,-.1,-.7))),face=FACE()),
   cam=dict(at=[[0,(-.06,-.64,1.42)],[2.7,(-.02,-.46,1.42)]],look=(.06,.7,1.46),lens=21,roll=seq([0,8],[2.7,5]),fstop=16,focus=[[0,(0,.4,1.45)],[1.3,(0,.4,1.45)],[1.5,(0,-.0,1.45)],[3,(0,-.0,1.45)]]),board=[.7,2.4])
# 5
F5=.70
SH('We cook our own books',2.2,'Low, across the grill','The bank ledger is on a grill, on fire. She flips it. It is not done yet.',blur=.25,say='BRENDA: We cook our own books.',vo=[('b4',.20)],sup=[(.20,2.3,'WE COOK|OUR OWN BOOKS','sell')],
   world=dict(cook=dict(at=(.44,-.0),big=.75,flip=lambda t:(  .40*max(0,4*((t-F5)/.62)*(1-(t-F5)/.62)) if F5<t<F5+.62 else 0,(-2*pi*smooth((t-F5)/.62) if t>F5 else 0)))),
   b=B((-.02,.62),look=lambda t:(V((.1,-1.4,1.45)).lerp(V((.44,.0,1.6)),.6*ramp(t,F5,.12)*(1-ramp(t,F5+.45,.15))),.9),hands=hands(R=H(lambda t:[-.06,.40,.0+.16*ramp(t,F5-.05,.1)*(1-ramp(t,F5+.3,.3))],(.1,1,-.2),(-1,0,0),55,pole=(.9,-.1,-.6)),L=hold(.34,-.16,.30)),face=FACE()),
   cam=dict(at=[[0,(.12,-1.02,1.42)],[2.2,(.14,-.90,1.42)]],look=(.17,.6,1.44),lens=21,roll=seq([0,-7],[2.2,-3]),shake_at=[F5+.62],shake=.02,fstop=11,focus=(.1,.4,1.4)),board=[1.02])
# 6
LF=1.80; HIT=3.0; L6=lambda t:(V((-.05*ramp(t,LF,.35),.10*ramp(t,LF,.35),.50*ramp(t,LF,.35))),.35*ramp(t,LF,.35)); C6=(.02,-1.34,1.50); HZ=-.385; HY=100; B6=(.14,.60)
SH('Well done',4.7,'Locked','She lifts the other lid. The music stops. Shrimp Detective has been under there the whole time. BANG. Her glasses land on the pile.',say='BRENDA: Well done.',vo=[('b5',.45)],sup=[(.45,1.5,'WELL DONE','sell')],
   world=dict(peekt=(-9,LF),lift2=lambda t:L6(t) if t<HIT+.05 else (V((-.05-1.0*(t-HIT-.05),.10+.9*(t-HIT-.05),.50-4.9*(t-HIT-.05)**2)),.35-5*(t-HIT-.05))),
   b=B(B6,-3,lean=lambda t:(6+8*ramp(t,.6,.35),0),look=lambda t:(V((.1,-1.5,1.5)).lerp(V((D2[0]+.1,D2[1]-.35,1.25)),smooth((t-LF-.45)/.2)),.7),hands=hands(R=grab(lambda t:(lambda o,a:V((*D2,1.09))+o+V((cos(a)*.235+sin(a)*.04,-.02,cos(a)*.04-sin(a)*.235)))(*L6(min(t,HIT))),w=lambda t:ramp(t,.6,.35)),L=hold(.24)),face=FACE(shock=seq([0,0],[LF+.5,0],[LF+.65,.9],[9,.9]))),
   hero=P(D2,HY,z=HZ,notail=1,seen=LF+.06,plant=False,root=lambda t:(0,0,-.46*(1-ramp(t,LF+.10,.26))),look=lambda t:(V((.75,-1.0,1.50)).lerp(V((B6[0],B6[1],1.5)),smooth((t-LF-.45)/.2)),.95),gun=dict(watts=45,to=(B6[0],B6[1]-.10,1.46),up=LF+.55,dur=.28,shots=[HIT]),draws=LF+.62,blinks=[LF+.3]),
   hit=[dict(t=HIT,what='b',at=(.36,.05),z=1.06,keep='redspecs',h0=2.0,ks=1.3,dz=.03,rot=(-.30,0,.12),k=dict(R=.30,H=.26,n=620,meat=9,spread=(.36,.60)),mid=.35,puff=.55)],
   cam=dict(at=[[0,C6],[HIT+.05,C6],[HIT+.65,(.03,-1.18,1.40)],[4.7,(.03,-1.12,1.40)]],look=[[0,(-.08,.5,1.44)],[HIT+.05,(-.08,.5,1.44)],[HIT+.65,(-.02,.5,1.27)],[4.7,(-.02,.5,1.27)]],lens=24,fstop=11,focus=(-.1,.2,1.4)),board=[.8,2.35,3.05,4.4])
# 7
DN=2.05
SH('The line',2.7,'Close-up','Shrimp Detective says it from the plate. Then the lid drops back over him.',say='SHRIMP DETECTIVE: Cooking the books is a crime.',vo=[('s1',.12)],
   world=dict(peekt=(DN+.16,99),gx=1,rock=lambda t:.07*sin((t-DN-.16)*30)*exp(-(t-DN-.16)*8) if t>DN+.16 else 0,lift2=lambda t:(V((0,0,max(0,.95*(1-((t-DN)/.16)**2)) if t>DN else 2.)),0.)),
   hero=P((D2[0]-.04,D2[1]),18,z=HZ,gone=DN+.15,notail=1,look=near(-.35,-1.3,1.42),hands=hands(L=rest(-1),R=rest(1)),blinks=[1.7]),
   cam=dict(at=(-.36,-.98,1.42),look=(-.42,.2,1.39),lens=27,shake_at=[DN+.16],shake=.02,fstop=9,focus=(-.43,-.15,1.4)),board=[.9,2.5])
# 8
SH('The book',2.1,'Card','Volume 2, on the bank counter, with what is left of Brenda. The other books are still cooking.',set='bankbook',vo=[],say='SOUND: a small sizzle.',sup=[CREDIT],
   piles=[dict(at=(.36,-.02),z=1.06,keep='redspecs',ks=1.3,dz=.03,rot=(-.30,0,.12),k=dict(R=.27,H=.22,n=480,meat=8,spread=(.38,.62)))],
   cam=dict(at=[[0,(.10,-1.90,1.62)],[2.1,(.10,-1.78,1.62)]],look=(.17,.1,1.42),lens=31,fstop=9,focus=(-.1,-.1,1.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
