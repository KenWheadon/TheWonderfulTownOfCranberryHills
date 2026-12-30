"""HOUSEWARMING. 24 pictures a second, metres and seconds.
c the Fire Chief, d the delivery man, v the hot dog vendor, g Pig Man on his tandem (built apart, see film.py).
The room: back wall at y=2.2 with the window in the middle and the front door at x=1.72..2.62; the camera is mostly at -Y.
yaw 0 faces -Y (the camera), 90 faces +X, -90 faces -X, 180 faces away."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
from shots_job import ev, H, hands, P, at, looks, C, up, ramp, on, one, clasp
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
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
def yaw_to(a,b):
    """the yaw that faces from a to b"""
    d=V(b)-V(a); return math.degrees(math.atan2(d.x,-d.y))
# ------------------------------------------------------------------ places
CC=(-.35,.15); DM=(1.35,.95); DM2=(-1.55,.80); ST=V((.85,1.30,0)); VV=(.85,1.92); DX=2.17
BIKE=V((1.0,-.55)); RS=V((1.60,-.55))      # where the tandem stops, facing -X; its rear saddle
HEAD=lambda p,z=1.68:(p[0],p[1],z)
def GEAR(fire=None,water=None): return dict(fire=dict(fire or {}),water=dict(water or {}))
def chief(x,y,yaw,fire=None,water=None,**k): d=P(x,y,yaw,0,**GEAR(fire,water)); d.update(k); return d
def sit(t,s,G,P_,deg=-70):
    for S_ in('Left','Right'): r=Matrix.Rotation(math.radians(deg),3,'X'); s._turn(G,P_,S_+'UpLeg',r); s._turn(G,P_,S_+'Leg',r.inverted())
SADZ=.10
def perched(fire=None,water=None,**k):
    """the Chief on the back of the tandem, on the rear saddle, facing -X"""
    d=P(RS.x+.10,RS.y,-90,0,z=SADZ,post=sit,lean=lambda t:(-2,0),**GEAR(fire,water)); d.update(k); return d
# hands
PHONE=dict(at=(.125,.075,.235),dir=(-.25,.10,1),palm=(-1,.1,0),grip=40,pole=(.8,-.6,-.4))
phone_up=hands(L=H(**PHONE))
def holdout(t0=0,k=1.): return hands(R=H(lambda t:(.15,.22+.20*k*S((t-t0)/.35),-.26+.04*S((t-t0)/.35)),(0,.6,.8),(-1,0,0),22))
board=lambda w:('clip',held(w,'Right',TR((0,-.012,-.035),0,-50)))
cord=('phone',held('c','Left',TR((0,.02,0),0,118,0)))
def throw(t0):
    """a two-handed push from the chest"""
    u=lambda t:S((t-t0)/.22)
    return hands(L=H(lambda t:(.16-.04*u(t),.26+.30*u(t),.02+.10*u(t)),(.1,.6,.6),(-1,0,0),18),R=H(lambda t:(.16-.04*u(t),.26+.30*u(t),.02+.10*u(t)),(.1,.6,.6),(-1,0,0),18))
def pillow_flight(t0,a,b,land):
    """in his hands until t0, meets the Chief's face at t0+.38, drops to the floor"""
    def f(t,R):
        if t<t0:
            A=R.A['d']; g=(A.grip('Left',t).translation+A.grip('Right',t).translation)/2+V((0,0,.02)); M=A.world(t).to_quaternion().to_matrix().to_4x4(); M.translation=g; return M
        u=min(1,(t-t0)/.38)
        if u<1: p=V(a).lerp(V(b),u)+V((0,0,.12*sin(pi*u))); return Matrix.Translation(p)@Matrix.Rotation(u*2.4,4,'Z')
        w=min(1,(t-t0-.38)/.42); p=V(b).lerp(V(land),w*w)+V((0,0,.05*sin(pi*w))); return Matrix.Translation(p)@Matrix.Rotation(2.4+w*1.1,4,'Z')@Matrix.Rotation(w*pi/2,4,'X')
    return f
def door(o0,o1,c0=None,c1=None): return lambda t:S((t-o0)/(o1-o0))*(1-(S((t-c0)/(c1-c0)) if c0 is not None else 0))
OPEN=lambda t:1.
def ride(t0=.4,v=1.55):
    """the tandem comes in at the door heading -Y, turns left, and stops facing -X"""
    L1=3.10; R_=1.0; L2=.17; tot=L1+pi/2*R_+L2; T_=tot/v; dec=.9
    def s(t):
        u=t-t0
        if u<=0: return 0.
        if u<T_-dec/2: return v*u
        x=min(u-(T_-dec/2),dec); return v*(T_-dec/2)+v*x-v*x*x/(2*dec)
    def M(t):
        q=min(s(t),tot)
        if q<L1: p=V((DX,3.55-q)); h=0.
        elif q<L1+pi/2*R_: a=(q-L1)/R_; c=V((DX-R_,3.55-L1)); p=c+V((R_*cos(a),-R_*sin(a))); h=-math.degrees(a)
        else: p=V((DX-R_-(q-L1-pi/2*R_),3.55-L1-R_)); h=-90.
        return Matrix.Translation((p.x,p.y,0))@Matrix.Rotation(math.radians(h),4,'Z')
    return dict(M=M,dist=s)
PARKED=dict(M=lambda t:Matrix.Translation((BIKE.x,BIKE.y,0))@Matrix.Rotation(math.radians(-90),4,'Z'),dist=lambda t:0.)
def pig(bike=PARKED,**k): d=dict(bike=bike,head=None); d.update(k); return d
GRILL=V((ST.x+.35,ST.y-.02,1.02))
FIRES=[((ST.x+.30,ST.y,1.0),.55,.9),((ST.x-.45,ST.y-.1,.95),.5,.8),((2.4,-.2,0),.7,.9),((.15,-1.0,0),.6,.7),((-.6,1.0,0),.8,1.0),((2.9,1.0,0),.5,1.4),((1.6,-.55,.9),.45,.6)]
SMOKE=[((ST.x,ST.y,1.2),1.),((1.3,-.5,1.3),.8),((-.8,.9,.3),.7)]
WIDE=C((-.10,-4.15,1.62),(.45,.75,1.12),21,(.3,.4,1.3),11.)
CU=C((-.15,-1.20,1.64),(-.36,.15,1.62),46,'c',3.2)
FLOOR=V((.15,-1.05,0))       # where the fireplace goes
SHOTS=[
 dict(id='S01',s=4.8,board=[1.2,3.6],name='Thirty years',size='Wide',vo=[('c1',3.05)],door=door(.15,.75,3.3,3.95),title=(4.0,4.8),
  what='Night. The Fire Chief comes home with both hoses. An empty room: bare boards, one bare bulb, two black marks on the floor the shape of a couch and an armchair. "Thirty years of fires."',
  who=dict(c=walk(DX-.10,2.75,yaw_to((DX-.10,2.75),CC),1.36,.55,.55+2.965/1.36,look=looks((0,(.5,-2,1.6)),(3.0,(-.2,-3,1.55))),face=dict(sad=[[3.0,0],[3.4,.4]]),**GEAR())),
  cam=WIDE),
 dict(id='S02',s=4.2,board=[.9,3.4],name='Sit down',size='Medium',vo=[('c2',.30)],
  what='"Tonight, I just want to sit down." He turns to sit. There is nothing to sit on.',
  who=dict(c=chief(*CC,0,look=looks((0,(-.3,-2,1.6)),(2.6,(-1.2,.5,.2)),(3.3,(.6,.4,.2))),lean=lambda t:(3+7*S((t-2.4)/.35),0),face=dict(smile=[[0,.3],[2.4,.3],[2.7,0]],frown=[[2.6,0],[3.0,.5]]))),
  cam=C((-.30,-1.95,1.52),(-.35,.15,1.42),40,'c',4.)),
 dict(id='S03',s=2.8,board=[1.6],name='Nothing',size='Medium close-up',vo=[('c3',.75)],
  what='He looks round the empty room. "I need furniture."',
  who=dict(c=chief(*CC,0,look=looks((0,(.6,.4,.3)),(.45,(-.4,-2,1.62))),face=dict(frown=[[0,.4]]))),cam=C((-.20,-1.45,1.62),(-.36,.15,1.58),44,'c',3.5)),
 dict(id='S04',s=4.6,board=[1.0,3.4],name='Start small',size='Close-up',vo=[('c4',.40)],
  what='The phone. "Furniture? I need everything. Start small."',
  who=dict(c=chief(*CC,0,free=('Left',),hands=phone_up,look=at((-.6,-2,1.62)),face=dict(smile=[[0,.15]]))),props=[cord],cam=CU),
 dict(id='S05',s=4.0,board=[.6,2.6],name='Same as last night',size='Wide',vo=[('d1',.95)],door=door(.10,.55),bell=0.0,
  what='The doorbell, before he has hung up. A delivery man with a clipboard and a pillow. "Evening, Chief. Same as last night?"',
  who=dict(c=chief(*CC,0,free=('Left',),hands=phone_up,look=looks((0,(-.6,-2,1.62)),(.25,(DX,2.6,1.6)))),d=P(DX,2.78,0,.5,look=at(HEAD(CC,1.62)),hands=hands(L=H((.20,.30,.02),(0,1,.1),(-1,0,0),16),R=H((.20,.30,.02),(0,1,.1),(-1,0,0),16)))),props=[cord,('pillow',two('d',(0,-.04,.03)))],
  cam=C((.05,-3.15,1.55),(.95,1.4,1.35),26,(DX,2.7,1.5),8.)),
 dict(id='S06',s=3.0,board=[1.4],name='Never',size='Medium close-up',vo=[('c5',.35)],
  what='"I\'ve never ordered furniture in my life."',
  who=dict(c=chief(*CC,30,look=at((1.1,-.35,1.62)),face=dict(frown=[[0,.35]]))),cam=C((.25,-1.20,1.60),(-.30,.18,1.58),42,'c',3.5)),
 dict(id='S07',s=3.6,board=[.6,1.75,2.8],name='One throw pillow',size='Medium wide',vo=[('d2',.25)],
  what='He reads his clipboard. "One throw pillow." He throws it. Into the Chief\'s face.',
  who=dict(d=P(*DM,yaw_to(DM,CC),.5,look=at(HEAD(CC,1.62)),hands=throw(1.40)),c=chief(*CC,70,look=at(HEAD(DM,1.6)),lean=lambda t:(2-12*S((t-1.78)/.12)*(1-S((t-2.2)/.5)),0),face=dict(shock=[[1.72,0],[1.82,.8],[2.6,.3]],blink=[[1.72,0],[1.77,1],[2.05,1],[2.15,0]]))),
  props=[('pillow',pillow_flight(1.40,(.85,.71,1.32),(-.22,.21,1.62),(-.12,-.05,.12)))],
  cam=C((1.55,-1.85,1.50),(.50,.55,1.42),30,(.5,.5,1.4),7.)),
 dict(id='S08',s=2.8,board=[1.2],name='A nightstand',size='Close-up',vo=[('c6',.85)],
  what='The pillow drops. A long look. "A nightstand."',
  who=dict(c=chief(*CC,30,look=at((1.1,-.35,1.62)),face=dict(frown=[[0,.6]]))),props=[('pillow',fix((-.12,-.05,.07),40,90))],cam=C((.25,-1.20,1.60),(-.30,.18,1.58),42,'c',3.5)),
 dict(id='S09',s=3.4,board=[.6,2.4],name='One nightstand',size='Wide',vo=[('d3',.15)],door=OPEN,cartbell=.95,
  what='"One nightstand." A cart bell. A hot dog stand rolls up to the front door.',
  who=dict(v=walk(DX,4.62,0,.55,.75,3.0,look=at((DX,0,1.5))),d=P(*DM2,yaw_to(DM2,(DX,2.6)),.5,look=at((DX,2.8,1.4)),hands=holdout(-1)),c=chief(*CC,yaw_to(CC,(DX,2.6)),look=at((DX,2.8,1.4)))),
  cart=lambda t:(DX,4.0-.55*min(max(t-.75,0),2.25),0),props=[board('d'),('pillow',fix((-.12,-.05,.07),40,90))],
  cam=C((2.85,-1.25,1.45),(2.05,2.60,1.25),30,(DX,2.8,1.2),8.)),
 dict(id='S10',s=3.0,board=[1.2],name='Hot dog stand',size='Medium',vo=[('c7',.40)],
  what='The stand is in the living room. "That\'s a hot dog stand."',
  who=dict(v=P(*VV,0,.3,look=at(HEAD(CC,1.6)),hands=hands(L=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20),R=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20))),
   c=chief(*CC,80,look=at(HEAD(VV,1.65)),face=dict(frown=[[0,.4]])),d=P(*DM2,yaw_to(DM2,CC),.5,look=at(HEAD(CC,1.6)),hands=holdout(-1))),
  cart=lambda t:tuple(ST),props=[board('d'),('pillow',fix((-.12,-.05,.07),40,90))],
  cam=C((2.10,-.45,1.50),(.20,1.05,1.40),30,(.25,1.0,1.4),6.)),
 dict(id='S11',s=2.8,board=[1.6],name="It's night",size='Medium',vo=[('v1',1.05)],
  what='The vendor looks out at the dark window. Back at the Chief. "It\'s night."',
  who=dict(v=P(*VV,0,.3,look=looks((0,HEAD(CC,1.6)),(.15,(.1,2.2,1.75)),(.85,(.2,-1.6,1.6))),hands=hands(L=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20),R=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20)))),
  cart=lambda t:tuple(ST),cam=C((.45,-.45,1.55),(.85,1.92,1.60),40,'v',4.)),
 dict(id='S12',s=2.6,board=[1.4],name="I'm standing",size='Close-up',vo=[('v2',.75)],
  what='A beat. "I\'m standing."',
  who=dict(v=P(*VV,0,.3,look=at((.4,-1.2,1.62)),hands=hands(L=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20),R=H((.20,.30,-.12),(0,1,-.3),(-1,0,0),20)))),
  cart=lambda t:tuple(ST),cam=C((.70,.75,1.68),(.85,1.92,1.68),46,'v',3.2)),
 dict(id='S13',s=2.4,board=[1.2],name='A love seat',size='Close-up',vo=[('c8',.65)],
  what='The Chief, very calm. "A love seat."',
  who=dict(c=chief(*CC,30,look=at((1.1,-.35,1.62)),face=dict(frown=[[0,.5]]))),cam=C((.25,-1.20,1.60),(-.30,.18,1.58),42,'c',3.5)),
 dict(id='S14',s=4.6,board=[.6,2.4,4.2],name='One love seat',size='Wide',vo=[('d4',.15)],door=OPEN,bikebell=.95,
  what='"One love seat." A bicycle bell. Pig Man rides his tandem in through the front door, all four legs pedaling, and parks in the living room.',
  who=dict(c=chief(*CC,yaw_to(CC,(DX,2.2)),look=looks((0,(DX,2.6,1.4)),(2.9,(1.4,-.5,1.3)),(4.1,(.9,-.55,1.6)))),v=P(*VV,0,.3,look=looks((0,(DX,2.2,1.3)),(2.9,(1.0,-.5,1.3)))),d=P(*DM2,yaw_to(DM2,(DX,2.2)),.5,look=looks((0,HEAD(CC,1.6)),(1.2,(DX,2.6,1.3)),(3.1,(1.0,-.5,1.3))),hands=holdout(-1)),g=pig(ride(.85))),
  cart=lambda t:tuple(ST),props=[board('d'),('pillow',fix((-.12,-.05,.07),40,90))],cam=WIDE),
 dict(id='S15',s=3.8,board=[.8,2.6],name='I love this seat',size='Medium',vo=[('c9',.30),('g1',2.05)],
  what='"I ordered a love seat." Pig Man looks down at his saddle, with feeling. "I love this seat."',
  who=dict(c=chief(*CC,yaw_to(CC,(.86,-.55)),look=at((.86,-.55,1.70)),face=dict(frown=[[0,.3]])),g=pig(head=looks((0,HEAD(CC,1.65)),(1.6,(.7,-.55,.4)),(2.6,HEAD(CC,1.65))),nod=lambda t:28*S((t-1.6)/.3)*(1-S((t-2.6)/.3)))),
  cart=lambda t:tuple(ST),cam=C((.35,-2.45,1.52),(.30,-.25,1.52),30,(.2,-.2,1.6),5.)),
 dict(id='S16',s=3.2,board=[1.6],name='Close enough',size='Medium wide',vo=[('c10',.85)],
  what='The Chief on the back seat of the tandem, in his own living room. He settles. "Close enough."',
  who=dict(c=perched(look=looks((0,(.86,-.55,1.70)),(1.6,(-.5,-.8,1.75))),face=dict(smile=[[0,.1],[.7,.6]])),g=pig(),v=P(*VV,0,.3,look=at(HEAD(RS,1.75))),d=P(*DM2,yaw_to(DM2,RS),.5,look=at(HEAD(RS,1.7)),hands=holdout(-1))),
  cart=lambda t:tuple(ST),props=[board('d'),('pillow',fix((-.12,-.05,.07),40,90))],
  cam=C((.35,-3.25,1.42),(.75,.25,1.25),25,(1.2,-.3,1.4),7.)),
 dict(id='S17',s=4.2,board=[.6,2.8],name='All it needs now',size='Medium',vo=[('c11',.35)],
  what='He looks round his living room. "All it needs now... is a fireplace."',
  who=dict(c=perched(look=looks((0,(-1.5,1.6,1.4)),(.9,(-2.0,-.5,1.2)),(1.9,(-.6,-2.5,1.7))),face=dict(smile=[[0,.5]])),g=pig()),
  cam=C((.80,-1.80,1.58),(1.62,-.52,1.62),38,'c',3.5)),
 dict(id='S18',s=3.4,board=[1.1,2.2],name='Fire. Place.',size='Close-up',vo=[('c12',.25),('c13',1.95)],
  what='He raises the fire hose at the floor. "Fire." FWOOSH. He nods at the spot. "Place."',
  who=dict(c=perched(look=at(FLOOR),face=dict(smile=[[0,.6]]),fire=dict(aim=FLOOR,up=up([0,0],[.2,0],[.6,1],[1.7,1],[2.1,.2]),kick=[(.8,1.5)])),g=pig()),
  jets=[('c','fire',[(.8,1.5)],2.0)],whoomp=[(tuple(FLOOR+V((0,0,.2))),1.0,1.6)],fires=[(tuple(FLOOR),.8,1.1,1.05)],
  cam=C((2.35,-2.55,1.55),(.95,-.80,1.05),30,(1.3,-.8,1.2),6.)),
 dict(id='S19',s=3.6,board=[.4,2.2],name='FIRE',size='Medium',vo=[('c14',.30)],
  what='The whole living room is on fire. The Chief turns round and is shocked. "Oh my God... FIRE!" Pig Man does not move.',
  who=dict(c=perched(look=looks((0,(.7,1.2,1.4)),(1.2,(-1,1.5,1.6)),(1.75,(.5,-3,1.7))),face=dict(shock=[[0,.6],[.3,1.]]),lean=lambda t:(4-6*S((t-1.7)/.2),0)),g=pig(head=looks((0,(.3,-2.5,1.6))))),
  fires=[(p,w,h_,-1) for p,w,h_ in FIRES]+[(tuple(FLOOR),.8,1.1,-1)],smoke=SMOKE,cart=lambda t:tuple(ST),
  cam=C((1.45,-2.65,1.58),(1.45,-.25,1.55),34,'c',4.)),
 dict(id='S20',s=3.0,board=[.5,2.2],name='And who put it out',size='Wide',vo=[],
  what='He puts it out. All of it. With the other hose.',
  who=dict(c=perched(look=at((.4,.6,1.)),face=dict(mad=[[0,.5]]),water=dict(aim=lambda t:V((1.5-2.2*S(t/2.6),1.4-.8*S(t/2.6),.6)),up=up([0,1],[3,1]))),g=pig(),v=P(*VV,0,.3,look=at(HEAD(RS,1.75)),soot=ramp(.2,1.5)),d=P(*DM2,yaw_to(DM2,RS),.5,look=at(HEAD(RS,1.7)),hands=holdout(-1),soot=ramp(.2,1.5))),
  jets=[('c','water',[(0,3.)],3.2)],fires=[(p,w,h_,-1,.4+.3*i) for i,(p,w,h_) in enumerate(FIRES+[(tuple(FLOOR),.8,1.1)])],smoke=SMOKE,cart=lambda t:tuple(ST),props=[board('d')],cam=WIDE),
 dict(id='S21',s=2.8,board=[1.6],name='Out',size='Wide',vo=[],burnt=1.,
  what='Black and smoking. Everyone is exactly where they were, and calm. The two old marks are still there in front.',
  who=dict(c=perched(soot=one,look=at((-.5,-2,1.7))),g=pig(soot=True),v=P(*VV,0,.3,look=at((.4,-3,1.6)),soot=one),d=P(*DM2,yaw_to(DM2,RS),.5,look=at(HEAD(RS,1.7)),hands=holdout(-1),soot=one)),
  smoke=[((ST.x,ST.y,1.2),.6),((1.3,-.5,1.3),.5)],cart=lambda t:tuple(ST),props=[board('d')],cam=WIDE),
 dict(id='S22',s=5.6,board=[1.2,3.8],name='Same time tomorrow',size='Medium',vo=[('d5',.45),('c5',2.75)],burnt=1.,end=True,
  what='The delivery man holds out the clipboard. "Same time tomorrow, Chief?" The Chief signs it. "I\'ve never ordered furniture in my life."',
  who=dict(d=P(2.45,-1.0,yaw_to((2.45,-1.0),RS),.5,soot=one,look=at(HEAD(RS,1.72)),hands=holdout(-1,.7)),c=perched(soot=one,look=looks((0,(2.45,-1.0,1.6)),(2.3,(2.25,-.85,1.15)),(2.9,(2.45,-1.0,1.6))),free=('Left',),hands=hands(L=H(lambda t:(.22,.40,-.02+.02*sin(t*14)*(2.2<t<3.1)),(.6,.6,.2),(-.6,0,-1),36,pole=(1,-.3,-.6)))),g=pig(soot=True)),
  smoke=[((ST.x,ST.y,1.2),.5)],cart=lambda t:tuple(ST),props=[board('d')],
  cam=C((.65,-2.60,1.48),(2.0,-.75,1.45),32,(2.0,-.8,1.5),4.)),
]
