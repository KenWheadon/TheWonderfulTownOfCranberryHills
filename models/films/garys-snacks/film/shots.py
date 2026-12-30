"""GARY'S SNACKS, a commercial for Shrimp Detective, Volume 2. g Gary, hero Shrimp Detective. 24 pictures a second, metres and seconds."""
SET='snack'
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
G=lambda **k:dict(dict(look=(0,.05),lid=.10,low=.06,by=lambda t:.4*max(0,sin(t*5)),shake=lambda t:.35),**k)
hop=lambda t,a,h=.16,d=.34:h*max(0,4*((t-a)/d)*(1-(t-a)/d)) if a<t<a+d else 0
# 1
SH("Gary's Snacks",1.75,'Low angle, crash zoom','The camera flies at Gary, a vending machine with nothing but ducks in it. Behind the ducks there is a trench coat. Nobody mentions it.',blur=.3,say="GARY: Gary's Snacks!",vo=[('v1',.32)],sup=[(.10,1.8,"GARY'S|SNACKS",'sell')],
   g=G(m=lambda t:Tr((0,0,hop(t,.05,.22,.38))),tilt=lambda t:(-3*ramp(t,.4,.1)+1.5*sin(t*9),2.5*sin(t*11)),squash=lambda t:1-.14*exp(-max(0,t-.43)*9)*(t>.43),wild=lambda t:.6),
   cam=dict(at=[[0,(-1.7,-3.9,.45)],[.45,(-.34,-1.62,.82)],[2.,(-.30,-1.52,.82)]],look=[[0,(0,0,1.5)],[.45,(.02,0,1.18)],[2.,(.02,0,1.19)]],lens=[[0,26],[.45,20],[2.,20]],roll=seq([0,10],[.45,-8],[2.,-5]),shake_at=[.45],shake=.02,fstop=11,focus=(0,-.4,1.3)),board=[1.0])
# 2
SH('Hot ducks! Cold ducks!',2.15,'Close-up, whipping sideways','Along the window: a hot duck under orange light, a cold duck under blue light. Same duck.',blur=.25,say='GARY: Hot ducks! Cold ducks!',vo=[('v2',.15)],sup=[(.15,1.10,'HOT DUCKS!','sell'),(1.10,2.2,'COLD DUCKS!','sell')],
   g=G(wild=.55,win=lambda t:.12,light2=[(-.33,(1.,.28,.04),(-1,1.02)),(-.13,(.12,.40,1.),(1.02,9))],vend=None),
   cam=dict(at=[[0,(-.42,-.98,1.02)],[.95,(-.40,-.92,1.02)],[1.10,(-.08,-.92,1.02)],[2.2,(-.10,-.86,1.02)]],look=[[0,(-.33,-.2,.93)],[.95,(-.32,-.2,.93)],[1.10,(-.13,-.2,.93)],[2.2,(-.13,-.2,.93)]],lens=26,roll=seq([0,7],[.95,7],[1.10,-7],[2.2,-6]),fstop=11,focus=(-.2,-.25,.95)),board=[.6,1.5])
S_[-1]['g'].pop('vend')
# 3
F3=.45
SH('One fresh duck',1.45,'Straight on','Nobody speaks. The flap opens and a duck comes out at full speed, beak first, into the lens.',blur=.3,vo=[],say='SOUND: a clunk, then QUACK.',
   g=G(flap=lambda t:min(1,ramp(t,F3-.06,.06))*(1-ramp(t,1.0,.12)),look=lambda t:(0,-.2),lid=lambda t:.0,by=1.,low=0.,shake=lambda t:1.2*(t<F3),squash=lambda t:1+.05*(t<F3)*ramp(t,.1,.3)),
   ducks=[dict(kind='white',scale=1.15,t0=F3,fly=lambda t:t*30,qq=(F3+.02,F3+.30,F3+.6),qd=.27,m=lambda t:Tr(V((0,-.42,1.16)).lerp(V((.03,-1.30,1.02)),min(1,((t-F3)/.30))**.7 if t>F3 else 0)+V((0,.05*sin(t*30)*(t>F3+.3),.01*sin(t*40))))@R_(.25*sin(t*13)*(t>F3+.3),'Z')@R_(.10,'X'),sc=1.)],
   cam=dict(at=(.03,-1.86,1.46),look=(0,-.4,1.44),lens=22,roll=lambda t:5*(t>F3+.28)*sin(t*20),shake_at=[F3+.29],shake=.035,fstop=13,focus=[[0,(0,-.4,1.4)],[F3,(0,-.4,1.4)],[F3+.25,(0,-1.3,1.4)],[2,(0,-1.3,1.4)]]),board=[.25,.80])
# 4
SH('Diet ducks!',1.7,'Medium','A diet duck turns round on a little table. From the front it is hardly there.',say='GARY: Diet ducks!',vo=[('v3',.20)],sup=[(.20,1.8,'DIET DUCKS!','sell')],
   g=G(m=Tr((-.42,.05,0))@R_(.30,'Z'),look=lambda t:(.9,-.35),tilt=lambda t:(5,4)),world=dict(table=(.42,-.85)),
   ducks=[dict(kind='white',scale=1.35,sc=(.10,1.,1.12),m=lambda t:Tr((.42,-.88,.92))@R_(pi/2*(1-ramp(t,.55,.55))*1.05+.02,'Z'),qq=(1.25,),turn=0)],
   cam=dict(at=[[0,(.36,-2.15,1.28)],[1.7,(.36,-2.02,1.28)]],look=(.10,-.3,1.27),lens=25,roll=seq([0,-4],[1.7,-2]),fstop=11,focus=(.4,-.9,1.2)),board=[.35,1.4])
# 5
F5=.42
SH('Family size!',1.8,'Low, wide','The family duck lands next to him. The whole room jumps, and it quacks in his face.',blur=.25,say='GARY: Family size!',vo=[('v4',.10)],sup=[(.10,1.9,'FAMILY SIZE!','sell')],
   g=G(m=lambda t:Tr((.62,0,hop(t,F5,.13,.30))),look=lambda t:(-1.,.35) if t>F5-.1 else (0,.05),lid=lambda t:0. if t>F5 else .1,by=lambda t:1.,tilt=lambda t:(0,10*ramp(t,1.15,.12)+1.5*sin(t*40)*(t>1.15)),brow=.6),
   ducks=[dict(kind='yellow',scale=4.6,m=lambda t:Tr((-.92,.02+0*t,max(0,2.8*(F5-t)/F5)))@R_(.95,'Z'),sc=lambda t:(1+.18*exp(-max(0,t-F5)*9)*(t>F5),1+.18*exp(-max(0,t-F5)*9)*(t>F5),1-.28*exp(-max(0,t-F5)*9)*cos((t-F5)*20)*(t>F5)),qq=(1.12,),qd=.62,turn=.1)],
   cam=dict(at=[[0,(-.25,-3.05,.62)],[1.8,(-.12,-2.75,.62)]],look=(-.05,0,1.18),lens=23,roll=seq([0,6],[1.8,3]),shake_at=[F5,1.12],shake=.05,fstop=11,focus=(0,-.4,1.2)),board=[1.35])
# 6
L6=1.95; HIT=2.95; HP=(0,.12); C6=(-.10,-2.62,1.12)
SH('No complaints',4.7,'Locked','The music stops. The sign on his forehead changes from NO COMPLAINTS to 1 COMPLAINT. Gary looks up at it. BANG.',say='GARY: No complaints!',vo=[('v5',.20)],sup=[(.20,1.35,'NO COMPLAINTS!','sell')],
   g=G(gone=HIT,disp=[(0,'NO COMPLAINTS'),(L6-.45,'1 COMPLAINT')],by=lambda t:.5 if t<1.4 else 0,shake=lambda t:.35 if t<1.35 else 0,wild=lambda t:.3 if t<1.35 else 0,look=lambda t:(0,.05) if t<L6 else (0,1.),lid=lambda t:.10 if t<L6 else .0,low=lambda t:.06,brow=lambda t:.9*ramp(t,L6,.2),win=lambda t:.4*(t<HIT),tilt=lambda t:(2*sin(t*7)*(t<1.35),2*sin(t*9)*(t<1.35))),
   hero=P(HP,0,seen=HIT,look=at_(-.05,-2.7,1.35,w=.6),gun=dict(to=(-.55,-3.2,1.05),hold=1,shots=[HIT]),blinks=[4.2]),
   ducks=[dict(kind=k,scale=.62,t0=HIT,qq=q,m=(lambda x,y,a,n:lambda t:Tr((x,y,max(0,.75-6*max(0,t-HIT)**2)+.05*abs(sin((t-HIT)*11+n))*(t-HIT>.36)*exp(-(t-HIT)*1.)))@R_(a+.3*sin(t*3+n),'Z'))(x,y,a,n)) for n,(k,x,y,a,q) in enumerate((('white',-.78,-.42,.5,(3.5,4.2)),('mallard',-.56,-.92,.2,(3.9,)),('yellow',.70,-.85,-.4,(3.65,)),('hen',.92,-.35,-.7,(4.35,)),('black',.40,-1.12,-.1,(4.05,))))],
   hit=[dict(t=HIT,what='gary',at=(0,-.26),keep='bowtie',h0=1.3,ks=1.25,dz=.02,rot=(-.35,0,.15),k=dict(R=.50,H=.34,n=1150,meat=14,spread=(.40,.66)),mid=1.0,puff=.75)],
   cam=dict(at=[[0,C6],[HIT,C6],[HIT+.6,(-.06,-2.85,1.02)],[4.7,(-.05,-2.78,1.02)]],look=[[0,(0,0,1.22)],[HIT,(0,0,1.22)],[HIT+.6,(0,0,.90)],[4.7,(0,0,.90)]],lens=25,fstop=9,focus=(0,-.4,1.3)),board=[.8,2.6,3.05,4.3])
# 7
SH('The line',2.3,'Close-up','Shrimp Detective, with a duck on his hat. The duck has the last word.',say="SHRIMP DETECTIVE: There's been a complaint.",vo=[('s1',.30)],
   hero=P(HP,8,look=at_(-.1,-1.6,1.55,w=.9),hands=hands(L=rest(-1),R=rest(1)),blinks=[1.75]),
   ducks=[dict(kind='mallard',scale=.62,hat=(0,.06,.25),m=lambda t:R_(.35,'Z'),qq=(2.0,),turn=lambda t:-.7+1.1*ramp(t,.9,.2),nod=lambda t:.35*ramp(t,.9,.2)*(1-ramp(t,1.85,.1))),dict(kind='white',scale=.62,m=Tr((-.75,.2,0))@R_(.4,'Z'))],
   cam=dict(at=(-.14,-1.22,1.62),look=(.02,.1,1.83),lens=25,fstop=8,focus='s'),board=[.8,2.1])
# 8
SH('The book',2.2,'Card','Volume 2, on the break room floor, with what is left of Gary. The ducks are free.',set='snackbook',vo=[],say='SOUND: quack.',sup=[CREDIT],
   piles=[dict(at=(.46,-.52),keep='bowtie',dz=.02,ks=1.1,rot=(-.35,0,.2),k=dict(R=.36,H=.26,n=560,meat=9,spread=(.38,.62)))],
   cam=dict(at=[[0,(.02,-2.92,.62)],[2.2,(.02,-2.80,.62)]],look=(.03,-.55,.42),lens=42,fstop=9,focus=(-.2,-.62,.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
