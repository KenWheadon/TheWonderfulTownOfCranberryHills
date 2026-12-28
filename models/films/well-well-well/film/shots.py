"""Shot list of "Well, Well, Well" as data. Times in seconds. X runs along the pipe (tub -26, standpipe -11, well 0), camera mostly on the -Y side."""
import math, random, numpy as np
from mathutils import Vector, Matrix
import film as F, wset as S, wfx as X, wpig as W
from film import at, lie, hold, jig, eatc, put, smooth, curve, osc, V, FPS
pi=math.pi; T_,G_=S.TUB,S.GAU; RX=lambda a:Matrix.Rotation(math.radians(a),4,'X')
k01=lambda t,a,b:smooth((t-a)/(b-a))
SHOTS=[]
def shot(id,s,**k): SHOTS.append(dict(id=id,s=s,**k))
FURY={'fury':[[0,.7]]}
# ------------------------------------------------------------ 1 the tub
def tubhand(C,t):
    a=k01(t,.3,.6)*(1-k01(t,3.35,3.6)); s=.035*osc(t,4.2)*a; p=V((T_+s*.5,0.05,1.61)); u=k01(t,3.9,4.3); sh=lambda sx:V((T_+sx*(.42+.05*osc(t,3,sx)),.10,1.62+.05*osc(t,3.4,sx+1)))
    rose=dict(at=p+V((-.13,-.02,-.15)),dir=V((.25,-.1,1)),palm=V((1,.1,-.1)),grip=24,pole=V((-.8,-.3,-.3))); ro2=dict(at=V((T_+.40,-.42,.68)),dir=V((.1,-1,.1)),palm=V((0,0,-1)),grip=40,pole=V((1,.3,0)))
    up={S_:dict(at=sh(sx),dir=V((sx*.35,-.1,1)),palm=V((-sx*.2,-1,.1)),grip=18,pole=V((sx,.2,-.4))) for S_,sx in(('Left',1),('Right',-1))}
    q=lambda A,B:dict(at=A['at'].lerp(B['at'],u),dir=A['dir'].lerp(B['dir'],u),palm=A['palm'].lerp(B['palm'],u),grip=A['grip']*(1-u)+B['grip']*u,pole=A['pole'].lerp(B['pole'],u)); return {'Right':q(rose,up['Right']),'Left':q(ro2,up['Left'])}
def b1(C,fr):
    for f in fr: t=(f-1)/FPS; a=k01(t,.3,.6)*(1-k01(t,3.35,3.6)); put(C.rose,f,Matrix.Translation((T_+.035*osc(t,4.2)*a*.5,0.05,1.61))@Matrix.Rotation(.18*osc(t,4.2)*a+(.25*osc(t,22) if 3.2<t<3.75 else 0),4,'Y'))
    X.crumbs(fr,900,lambda b,rg:((T_+rg.normal(0,.045),.05+rg.normal(0,.045),1.55),(0,.62,-2.4)),3.42,3.85,5,.011); X.clouds(fr,[((T_+random.Random(i).uniform(-.06,.06),.02,1.42-.08*(i%4)),((-1)**i*.45,.15-.35*(i%3),-.5),3.46+.05*i,.30,1.1) for i in range(5)])
shot('S01',8.4,at=T_,vo=[('p1',.55),('p2',4.15)],board=[1.3,5.0],
  pig=dict(pose=lambda C,t:C.tubp(t,dict(lean=lambda t:2+8*k01(t,4,4.4))),hands=tubhand,look=(lambda t:V((T_,.0,1.62)).lerp(V((T_+.6,-3.4,1.5)),k01(t,3.95,4.25)),lambda t:.9),face={'fury':lambda t:.35+.65*k01(t,4,4.3),'shock':[[0,.2],[3.3,.2],[3.45,1],[3.9,.4]],'blink':[[3.4,0],[3.5,1],[3.95,1],[4.1,0]]},blinks=[2.2,6.6]),build=b1,
  cam=dict(at=(T_+.80,-2.95,1.62),look=(T_+.02,-.10,1.20),lens=48,fstop=5.6))
# ------------------------------------------------------------ 2 hickory
def wipe(C,t,o):
    r=C.r['p']; sh=r.point('LeftArm',r.head['LeftArm'],t); R=V((-1,0,0)); a=k01(t,.05,.35)*(1-k01(t,1.15,1.45)); e=dict(at=sh+V((.13,-.03+.09*math.cos((t-.35)*7),.19)),dir=V((-.55,.05,-.75)),palm=V((-.5,.2,.6)),grip=36,pole=V((.6,-.2,-.6))); b=o['Right']
    if t<1.6: return {'Right':dict(at=b['at'].lerp(e['at'],a),dir=b['dir'].lerp(e['dir'],a),palm=b['palm'].lerp(e['palm'],a),grip=36,pole=b['pole'].lerp(e['pole'],a))}
def point(C,t):
    a=k01(t,4.95,5.15); g=lambda sx:dict(at=V((T_+sx*.44,-.35,.70)),dir=V((0,-1,.1)),palm=V((0,0,-1)),grip=40,pole=V((sx,.3,0)))
    if a==0: return {'Left':g(1),'Right':g(-1)}
    j=.03*sum(math.exp(-(t-q)*9)*(t>q) for q in(5.15,5.8,6.4)); p=V((T_+.74,-.50,1.26+j)); q=g(1); return {'Left':dict(at=q['at'].lerp(p,a),dir=q['dir'].lerp(V((.9,-.30,.25)),a),palm=q['palm'].lerp(V((.1,-.3,-1)),a),grip=20,pole=V((.4,.2,-1))),'Right':g(-1)}
shot('S02',7.2,at=T_,vo=[('c1',2.05),('p3',5.05)],board=[.7,3.0,5.8],
  pig=dict(pose=lambda C,t:C.tubp(t,dict(lean=lambda t:8)),hands=point,look=(lambda t:V((T_+.75,.15,1.6)).lerp(V((T_+4,-1.8,1.1)),k01(t,4.8,5.1)),lambda t:k01(t,.9,1.3)*.9+.0),face={'fury':[[0,.3],[4.6,.3],[5,1]],'shock':[[1.0,0],[1.2,.6],[4.6,.5],[4.9,0]]},blinks=[1.5,2.4,4.2]),
  clown=dict(M=at(T_+.88,.10,-90),lean=lambda t:6+10*k01(t,0,.3)*(1-k01(t,1.3,1.7)),hands=wipe,eat=eatc([1.35,3.75],.4,.2),chipon=lambda t:t<1.95 or 3.8<t<4.3,chew=[[1.95,0],[2.05,1],[2.3,0],[4.2,0],[4.3,1]],look=(lambda t:V((T_+.1,0,1.1)) if t<1.4 else V((T_+.3,-1.6,1.4)),.75),face={'smile':[[1.9,0],[2.3,.5],[4,.4]]}),
  cam=dict(at=(T_+.72,-3.4,1.45),look=(T_+.42,.0,1.18),lens=36,fstop=5.6))
# ------------------------------------------------------------ 3 the chase
Xb=lambda t:-22.+3.1*t
def rider2(C,t,M):
    d=F.RD.seat_pose(M,1,0,None,lean=2,bounce=.015*osc(t,3.1,1)); d['feet']={S_:((sx*(.46+.03*osc(t,2.2,sx)),.10,.42+.05*osc(t,1.7,sx)),-10,30) for S_,sx in(('Left',1),('Right',-1))}; d['knee']=.8; d['pole']=(0,-1,.5); d.pop('hands'); return d
def crouch(t): return at(Xb(t),0,90)
shot('S03',4.6,at=-15.,vo=[('p4',.35),('c2',3.05)],board=[1.2,3.5],full=1,
  pig=dict(pose=lambda C,t:C.biked(crouch,lambda t:-17*t,t,lean=30),look=(lambda t:V((Xb(t)+4,1.15,.4)),.55),face={'fury':[[0,1]]}),
  bike=dict(M=crouch,dist=lambda t:-Xb(t),ang=lambda t:-17*t),clown=dict(M=crouch,seat=rider2,eat=eatc([.5,1.9],.4,.25),chew=[[1.1,0],[1.2,1],[3.0,1],[3.1,0],[4.2,0],[4.3,1]],look=(lambda t:V((Xb(t)+3,2,.5)) if t<2.8 else V((Xb(t)+.8,-3,1.4)),lambda t:.5+.3*k01(t,2.7,3.0))),
  cam=dict(at=lambda t:(Xb(t)+.95,-3.5,1.25),look=lambda t:(Xb(t)-.10,0,1.0),lens=37,fstop=4,shake=[[0,.010]]))
# ------------------------------------------------------------ 4 the interrogation
SY=S.PY-.235
def shk(t): a=curve([[0,.4],[.2,1],[3.3,1],[3.6,0]],t); r=k01(t,3.8,4.0)*(1-k01(t,5.2,5.4)); return a*osc(t,3.6),r*osc(t,17)*.25
def Msp(t): a,b=shk(t); return Matrix.Translation((G_,S.PY,.36))@RX(9*a+3*b)@Matrix.Rotation(.04*b,4,'Y')
def choke(C,t):
    M=Msp(t); R=M.to_3x3(); o={}; u=k01(t,4.55,4.8)
    for S_,sx,z in(('Left',1,.70),('Right',-1,.62)):
        q=hold(M@V((0,0,z)),R@V((0,0,1)),S_,V((-sx*.55,1,0)),50,(sx*-.6*-1,-.3,-.6)); q['pole']=V((-sx*.9,-.2,-.5)); sx2=-sx
        w=dict(at=V((G_+sx2*.50,.10,1.35)),dir=V((sx2*.4,.2,1)),palm=V((0,1,0)),grip=8,pole=V((sx2,-.2,-.5))); o[S_]=dict(at=q['at'].lerp(w['at'],u),dir=q['dir'].lerp(w['dir'],u),palm=q['palm'].lerp(w['palm'],u),grip=50*(1-u)+8*u,pole=q['pole'])
    return o
def b4(C,fr):
    for f in fr: t=(f-1)/FPS; put(C.sp,f,Msp(t)); C.needle.rotation_mode='XYZ'; b=C.needle.matrix_local.copy() if f==fr[0] else None
    C.needle.rotation_euler=(pi/2,0,0)
    for f in fr: t=(f-1)/FPS; C.needle.rotation_euler=(pi/2,0*1.0,0); C.needle.rotation_euler.rotate_axis('Z',2.2-4.2*k01(t,3.8,4.5)*(1-k01(t,4.8,5.1))+.25*shk(t)[0]); C.needle.keyframe_insert('rotation_euler',frame=f)
    X.crumbs(fr,900,lambda b,rg:((G_+rg.normal(0,.03),SY-.02,1.36),(rg.normal(0,.25),-1.9,.25)),4.5,4.95,5,.011,g=-3.5); X.clouds(fr,[((G_+random.Random(i).uniform(-.05,.05),SY-.16,1.36),((-1)**i*.45,-1.2-.15*(i%3),.25),4.5+.06*i,.32,1.3) for i in range(5)])
shot('S04',7.6,at=G_,vo=[('p5',.25),('c3',5.55)],board=[1.2,4.8,6.4],
  pig=dict(pose=lambda C,t:C.stand4(at(G_,S.PY-.86,180),t,lean=10+3*osc(t,3.6,.5)*(t<3.5)-14*k01(t,4.5,4.75)),hands=choke,look=(lambda t:V((G_,SY,1.35)),.85),face={'fury':lambda t:1-k01(t,3.6,3.9),'shock':[[3.6,0],[3.9,.8],[7,1]],'blink':[[4.5,0],[4.6,1],[5.2,1],[5.4,0]]},blinks=[6.1]),
  clown=dict(M=at(G_+.72,-.62,-165),eat=eatc([1.1,3.4],.4,.2),chew=[[1.7,0],[1.8,1],[3.0,1],[3.1,0],[4,0],[4.1,1],[5.4,1],[5.5,0]],look=(lambda t:V((G_-.05,.3,1.45)),.8),face={'smirk':[[5.3,0],[5.7,.8]]}),build=b4,
  cam=dict(at=(G_-2.75,-.75,1.45),look=(G_+.10,.22,1.20),lens=36,fstop=5.6))
# ------------------------------------------------------------ 5 up from inside the well
def bendover(y,yaw,**k): return dict(M=at(0,y,yaw),**k)
def b5(C,fr):
    o=F.base.link(F.bpy.data.objects.new('dropchip',W.chip(2,.10)))
    for f in fr: t=(f-1)/FPS; a=max(0,t-1.55); p=V((.05,-.12,1.25-4.9*a*a*.55)); put(o,f,Matrix.Translation(p)@Matrix.Rotation(a*9,4,'X')@Matrix.Rotation(a*5,4,'Y')@Matrix.Rotation(1.2,4,'X'),1.)
shot('S05',3.1,at=0.,up=1,vo=[('p6',.25)],board=[1.0,1.9],dense=.5,
  pig=dict(pose=lambda C,t:C.stand4(at(.05,.71,0),t,lean=74+3*osc(t,.8),hands={S_:dict(at=V((.06+sx*.36,.22,.84)),dir=V((-sx*.2,-1,-.1)),palm=V((0,0,-1)),grip=20,pole=V((sx,.4,.3))) for S_,sx in(('Left',1),('Right',-1))}),look=(lambda t:V((0,.0,-2)),1.),face={'manic':[[0,.2],[1.6,.3],[1.8,1]],'fury':[[0,.4],[1.6,.4],[1.8,0]]}),
  clown=dict(M=at(-.10,-.84,180),lean=70,bagat=(.30,-.25,-.02),look=(lambda t:V((0,0,-2)),.9),eat=eatc([-.6,2.3],.4,.2),chew=[[0,1]]),build=b5,
  cam=dict(at=(0,.02,-.55),look=(0,.0,1.0),lens=27,up=(0,-1,0),fstop=8,focus=1.8),exposure=.5)
# ------------------------------------------------------------ 6 in he goes
def crowd(y=0,**k): return dict(M=at(1.45,.10,-80),look=(lambda t:V((0,.0,1.1)),.8),**k)
def thunk(tin,k=1.): return {'jig1':lambda t:jig(t,[(tin,1.7*k)]),'jig2':lambda t:jig(t,[(tin,1.7*k)],fast=1),'swell':lambda t:jig(t,[(tin,.8*k)],f=4)}
shot('S06',3.9,at=0.,vo=[('p7',1.62)],board=[.45,.95,2.2],
  pig=dict(pose=lambda C,t:C.dive(t,.75,1.22,4.9),face={'manic':[[0,1]],'aa':[[0,.9],[1.2,.9],[1.3,0]],**thunk(1.22),'wag':lambda t:.8*osc(t,3)*(t>1.6)}),
  clown=crowd(eat=eatc([1.9],.4,.2),chew=[[2.5,0],[2.6,1]],face={'shock':[[1.1,0],[1.25,.7],[1.8,.2]]}),
  cam=dict(at=(-2.55,-3.15,1.45),look=(.22,.05,.98),lens=35,fstop=5.6))
# ------------------------------------------------------------ inside
def armsin(t,j=0.):
    return {'Right':dict(at=V((-.27,.20,.22)),dir=V((.25,.30,-.6)),palm=V((.8,-.1,.3)),grip=52,pole=V((-1,.0,.2))),'Left':dict(at=V((.40,.14,.28+.03*osc(t,.9))),dir=V((.15,-.1,-1)),palm=V((-.1,1,0)),grip=12,pole=V((1,0,-.2)))}
def torch(t,g): return lie(V((.42,.30,.9)),V((0,1,0)),g.translation)@Matrix.Translation((0,0,-.06))
def inside(kick=.3,dz=0.,**k):
    return lambda C,t:C.stuck(t,kick,dz=(lambda t:(-.02+F.val(dz,t))),th=172,spine=8,arms=armsin,at_=(0,-.06,.97))
IC=dict(at=(.10,1.40,-.22),look=(.02,.10,.20),lens=40,up=(0,0,-1),fstop=5.6)
def crumbs_in(T): return lambda C,fr:X.crumbs(fr,220,lambda b,rg:((rg.uniform(-.5,.5),rg.uniform(-.3,.4),.55),(0,0,-.4)),T,T+.35,9,.012,g=-7.,drag=.6)
import wset; stone=0
shot('S07',5.4,inside=1,vo=[('p8',.45)],board=[1.0,3.6],full=1,pig=dict(pose=inside(.2),torch=torch,look=(lambda t:V((.1+.5*osc(t,.4),1.5,-.25+.2*osc(t,.31))) if t<3.2 else V((.0,.9,-.9)).lerp(V((.05,1.4,-.2)),k01(t,4.3,4.6)),.8),face={'shock':[[0,1]],'fury':[[3,0],[3.4,.4]]},blinks=[1.9,4.4]),
  cam=dict(IC,up=(0,0,1),roll=[[0,0],[.35,0],[1.35,180]]))
# ------------------------------------------------------------ 8 the diagnosis
OC=dict(at=(-2.85,-.72,1.36),look=(.0,-.26,1.12),lens=46,fstop=5.6)
def lean8(t): return 40+10*k01(t,.2,.9)-26*k01(t,6.3,6.8)
def pt8(C,t,o):
    a=k01(t,8.15,8.45)*(1-k01(t,9.5,9.8))
    if a<=0: return None
    b,n=C.butt(t); p=b+V((0,-.30,.02)); q=o['Right']; return {'Right':dict(at=q['at'].lerp(p,a),dir=q['dir'].lerp(V((.05,1,.1)),a),palm=q['palm'].lerp(V((.7,0,-.7)),a),grip=q['grip']*(1-a)+46*a,pole=q['pole'])}
shot('S08',10.4,at=0.,vo=[('c4',.75),('p9',4.75),('c5',6.45)],board=[2.6,5.4,8.8],
  pig=dict(pose=lambda C,t:C.stuck(t,lambda t:.35+.9*k01(t,4.6,4.8)*(1-k01(t,6.2,6.6))),face={'wag':lambda t:.9*osc(t,4.5)*k01(t,9.0,9.3)+.15*osc(t,.6),'jig1':lambda t:.35*osc(t,4.5)*k01(t,9.2,9.4)}),
  clown=dict(M=at(-.06,-1.04,178),bagat=(.24,-.30,-.16),lean=lean8,spread=.17,eat=eatc([-.3,4.5],.4,.25),chew=[[0,1],[.6,1],[.7,0],[4.9,0],[5.1,1],[6.3,1],[6.4,0],[9.95,0],[10.05,1]],hands=pt8,look=(lambda t:V((0,-.15,1.15)) if t<6.2 else V((-.35,-.1,.75)) if t<7.6 else V((0,-.15,1.2)),.9),face={'shock':[[0,.2],[.9,.9],[4,.6],[6,.3]],'smirk':[[6,0],[6.5,.4]]},blinks=[.3,4.6,7.4]),cam=OC)
shot('S09',3.2,inside=1,vo=[('p10',.15)],board=[1.0,2.2],pig=dict(pose=inside(.2,lambda t:.0),torch=torch,look=(lambda t:V((.05,1.4,-.2)),.8),face={'manic':[[0,.3],[1.4,.3],[1.7,1]],'fury':[[0,.7],[1.4,.6],[1.7,0]],'shock':[[1.5,0],[1.8,.5]]},blinks=[.9]),cam=IC)
# ------------------------------------------------------------ 10 the shovel
HIT=1.15
def shov(t):
    """grip point and the direction of the blade"""
    a=curve([[0,62],[.55,118],[.85,122]],t) if t<.85 else 122-122*((t-.85)/(HIT-.85))**1.7 if t<HIT else 13*(1-math.exp(-(t-HIT)*7))+5*jig(t,[(HIT,1)],f=9,d=6)
    r=math.radians(a); d=V((0,math.cos(r),math.sin(r))); p=V((-.02,-.94,1.13)).lerp(V((-.02,-1.02,1.60)),smooth(a/110)); return p,d,a
def shovM(t): p,d,a=shov(t); return lie(-d,V((0,math.sin(math.radians(a)),-math.cos(math.radians(a))))*-1,p)
def shovh(C,t,o):
    p,d,a=shov(t); M=shovM(t); r=math.radians(a); o_=V((0,-math.sin(r),math.cos(r))); return {'Right':hold(M@V((0,0,-.12)),d,'Right',V((1,0,.0))+o_*.2,62,(-.9,-.2,-.4),flip=-1),'Left':hold(M@V((0,0,.40)),d,'Left',V((-1,0,0))+o_*.2,62,(.9,-.2,-.4),flip=-1)}
def b10(C,fr):
    o=W.shovel()
    for f in fr: put(o,f,shovM((f-1)/FPS)@Matrix.Rotation(pi,4,'Z'))
shot('S10',2.7,at=0.,board=[.7,1.2,1.5],
  pig=dict(pose=lambda C,t:C.stuck(t,lambda t:.35+2.2*math.exp(-max(0,t-HIT)*1.6)*(t>HIT),dz=lambda t:jig(t,[(HIT,-.05)],f=6,d=5),f=1.7 ),face={'dent':lambda t:1.25*math.exp(-max(0,t-HIT)*9)*(t>=HIT-.02),'jig1':lambda t:jig(t,[(HIT,2.6)],d=2.),'jig2':lambda t:jig(t,[(HIT,2.6)],d=2.,fast=1),'straight':lambda t:(1-k01(t,1.95,2.3))*(t>=HIT)+.35*jig(t,[(HIT,1)],f=11,d=3)}),
  clown=dict(M=at(-.02,-1.32,180),bag=False,lean=lambda t:curve([[0,6],[.8,-8],[1.15,24],[1.6,16]],t),hands=shovh,look=(lambda t:V((0,-.1,1.15)),.8),face={'fury':[[0,.3]],'smile':[[1.2,0],[1.6,.7]],'shock':[[1.1,0],[1.2,.8],[1.7,0]]},chew=[[1.7,0],[1.8,1]]),build=b10,
  cam=dict(OC,at=(-3.1,-2.0,1.55),look=(0,-.62,1.32),lens=37))
shot('S11',4.9,inside=1,vo=[('p11',.12)],board=[.4,2.0,4.0],full=1,pig=dict(pose=inside(.3,lambda t:jig(t,[(.0,-.10)],f=5,d=3)),torch=torch,look=(lambda t:V((.05+.4*osc(t,.9)*(t<2.4),1.4,-.2)),.8),face={'shock':[[0,1.2],[1.4,.8],[3,.2]],'fury':[[1.4,0],[3,.5],[3.3,1.2]],'aa':[[0,.5],[.5,.3],[.7,0]]},blinks=[1.45]),build=crumbs_in(.0),cam=dict(IC,shake=[[0,.03],[.6,.004],[3.1,.002],[4.9,.002]]))
# ------------------------------------------------------------ 12 the plunger
POP=2.25
def plp(t): return curve([[0,0],[.25,-.12],[.45,.05],[1.2,.55],[1.35,.42],[2.2,1.15]],t) if t<POP else 0
def plM(C,t):
    u_=min(t,POP-1/24); n=V((0,-.93,.36)); q=lie(n,V((0,1,1)),C.apex(u_)+n*.028); 
    if t<POP: return q
    a=t-POP; e=lie(V((.72,-.25,.62)),V((0,1,1)),V((-.32,-.80,1.02))); u=k01(a,0,.18); return Matrix.Translation(q.translation.lerp(e.translation,u)+V((0,0,.10*math.sin(pi*u))))@q.to_quaternion().slerp(e.to_quaternion(),u).to_matrix().to_4x4()
def plh(C,t,o): M=plM(C,t); d=M.to_3x3().col[2]; return {'Right':hold(M@V((0,0,.34)),d,'Right',V((1,.1,.1)),62,(-.9,-.3,-.3)),'Left':hold(M@V((0,0,.53)),d,'Left',V((-1,.1,.1)),62,(.9,-.3,-.3))}
def b12(C,fr):
    o=W.plunger()
    for f in fr: put(o,f,plM(C,(f-1)/FPS))
shot('S12',6.8,at=0.,vo=[('c6',3.0),('p12',4.55),('c7',5.45)],board=[1.2,2.1,2.4,3.6],
  pig=dict(pose=lambda C,t:C.stuck(t,lambda t:.7+1.3*math.exp(-max(0,t-POP)*2)*(t>POP)+.6*k01(t,4.4,4.6)*(1-k01(t,5.4,5.6))),face={'pull':lambda t:plp(t)+.7*jig(t,[(POP,-1)],f=5,d=4),'jig1':lambda t:jig(t,[(POP,2.4)],d=2.),'jig2':lambda t:jig(t,[(POP,2.4)],d=2.,fast=1),'straight':lambda t:.7*k01(t,.3,1.)*(t<POP)+.7*math.exp(-max(0,t-POP)*4)*(t>=POP)}),
  clown=dict(M=lambda t:at(-.02,-.88-.06*k01(t,.4,2.2)-.14*k01(t,POP,POP+.15)-.20*k01(t,POP,POP+.15)+.18*k01(t,2.6,3.0),180),bag=False,lean=lambda t:curve([[0,14],[.45,8],[2.2,-10],[2.35,-26],[2.8,6],[3.2,14]],t),hands=plh,look=(lambda t:V((0,-.1,1.15)) if t<2.6 else V((-.25,.55,1.3)),.85),face={'fury':[[0,.5],[2.2,1],[2.3,0]],'shock':[[2.2,0],[2.35,1],[6,.9]]},blinks=[2.75,5.2]),build=b12,
  cam=dict(OC,at=(-3.1,-2.0,1.55),look=(0,-.62,1.28),lens=37))
shot('S13',2.8,inside=1,vo=[('p13',.12)],board=[1.8],pig=dict(pose=inside(.0),torch=torch,look=(lambda t:V((.05,1.4,-.2)),.8),face={'shock':[[0,.9],[1.1,1.3]]},blinks=[.75]),cam=dict(IC,at=(.06,1.20,-.20),look=(.02,.10,.19)))
# ------------------------------------------------------------ 14 the charge
Yc=lambda t:26.-6.2*t-.55*t*t
def lance(C,t): M=at(0,Yc(t),0); return lie(V((.02,.98,.14)),V((0,0,1)),M@V((-.33,-1.15,1.28+.02*osc(t,3))))
def lanceh(C,t,o): M=at(0,Yc(t),0); L=lance(C,t); q=F.RD.grip_bar(M,0,'Left'); return {'Left':q,'Right':hold(L@V((0,0,.62)),L.to_3x3().col[2],'Right',V((.4,0,-1)),64,(-.8,.6,-.2))}
def b14(C,fr):
    o=W.plunger()
    for f in fr: put(o,f,lance(C,(f-1)/FPS))
def jock(C,t,M): d=F.RD.seat_pose(M,0,-14*t,None,lean=20,bounce=.01*osc(t,4)); return d
shot('S14',2.9,at=0.,fence=34.,full=1,board=[.8,2.6],
  pig=dict(pose=lambda C,t:C.stuck(t,.35),face={'wag':lambda t:.5*osc(t,1.5)}),bike=dict(M=lambda t:at(0,Yc(t),0),dist=lambda t:26-Yc(t),ang=lambda t:-14*t),
  clown=dict(M=lambda t:at(0,Yc(t),0),seat=jock,bag=False,hands=lanceh,look=(lambda t:V((0,0,1.)),.6),face={'fury':[[0,1]],'aa':[[1.2,0],[1.6,.8]]}),build=b14,
  cam=dict(at=(.42,-1.55,1.30),look=(.06,3.,1.18),lens=40,fstop=8,focus=lambda t:2.2+5*k01(t,.2,.8)))
shot('S15',3.5,inside=1,vo=[('p14',.95)],board=[1.0,2.8],pig=dict(pose=inside(.0),torch=torch,look=(lambda t:V((.05,1.4,-.2)).lerp(V((1.1,1.0,.05)),k01(t,.35,.7)),.7),face={'shock':[[0,.2],[.5,.5]],'sad':[[.6,0],[1.,.6]]},blinks=[.8,2.6]),cam=dict(IC))
# ------------------------------------------------------------ 16 uh oh
BLOW=2.75; CL=(-.05,-1.75,180)
def pumped(t): return 1.6*k01(t,.9,BLOW)
def b16(C,fr):
    o=W.plunger()
    def M(t): b,n=C.butt(t); w=.06*osc(t,7)*(math.exp(-t*2.)+.3*k01(t,.6,1.5)); return lie(n+V((w,0,0)),V((0,1,1)),b+n*.05)
    for f in fr: put(o,f,M((f-1)/FPS))
    H=lambda t:min(9,.15+UPZ(t-BLOW)) if t>BLOW else 0; X.column(fr,H,.38); X.spray(fr,2400,lambda t:min(6,H(t)),BLOW,BLOW+2.2,3,.032,3.)
    R=random.Random(4); X.bags(fr,[X.toss((R.uniform(-.2,.2),R.uniform(-.2,.2),.9),(R.uniform(-2.6,2.6),R.uniform(-2.4,2.6),R.uniform(7,13)),BLOW+.02+R.random()*1.5,(R.uniform(0,6),R.uniform(0,6),0),(R.uniform(-9,9),R.uniform(-9,9),R.uniform(-4,4))) for _ in range(38)])
UPZ=lambda a:1.4*a+13*a*a
def blown(C,t):
    if t<BLOW: j=k01(t,.4,BLOW); return C.stuck(t,lambda t:.2+.9*j,dz=.018*j*osc(t,19)+.07*k01(t,BLOW-.6,BLOW),f=1.5+1.5*j)
    a=t-BLOW; return C.stuck(t,1.6,dz=UPZ(a),th=140+230*a,at_=(0,.12,1.02),f=3.)
shot('S16',4.3,at=0.,full=1,vo=[('c8',1.35)],board=[.5,2.0,2.95,3.6],
  pig=dict(pose=blown,face={'swell':pumped,'jig1':lambda t:.5*osc(t,13)*k01(t,.5,1.5),'straight':lambda t:k01(t,1.6,2.4)}),
  bike=dict(M=Matrix.Translation((1.35,.95,.18))@Matrix.Rotation(math.radians(38),4,'Z')@Matrix.Rotation(math.radians(82),4,'Y'),dist=0,ang=2.),
  clown=dict(M=lambda t:at(-1.30,-.45,80),bag=True,lean=lambda t:8-14*k01(t,BLOW,BLOW+.2),eat=eatc([.2],.4,.2),look=(lambda t:V((0,-.1,1.15)) if t<BLOW else V((0,0,1.1+12*(t-BLOW))),.9),face={'shock':[[.9,0],[1.2,.8],[2.7,.8],[2.8,1.3]]},chew=[[.8,1],[1.2,0]],blinks=[1.0]),build=b16,
  cam=dict(at=(.35,-5.2,1.35),look=[[0,(-.10,0,1.25)],[BLOW+.05,(-.10,0,1.25)],[BLOW+.6,(-.10,0,2.1)]],lens=33,fstop=7,shake=[[0,0],[.6,.002],[2.6,.010],[2.8,.03],[4.3,.012]]))
# ------------------------------------------------------------ 17 oh, that's where
CAT=.75; CP=(0.,3.05)      # they now stand behind the well, seen from the far side
def rain(n,seed,t0,t1,x=4.5,y=(-1.,5.5)):
    R=random.Random(seed); return [X.toss((R.uniform(-x,x),R.uniform(*y),R.uniform(4.5,6.5)),(R.uniform(-.6,.6),R.uniform(-.6,.6),-2),R.uniform(t0,t1),(R.uniform(0,6),R.uniform(0,6),R.uniform(0,6)),(R.uniform(-5,5),R.uniform(-5,5),R.uniform(-3,3)),drag=1.6) for _ in range(n)]
def lying(n,seed,x=4.,y=(-1.5,6.)):
    R=random.Random(seed); o=[]
    while len(o)<n:
        p=(R.uniform(-x,x),R.uniform(*y))
        if math.hypot(*p)>.95 and math.hypot(p[0]-.2,p[1]-3.2)>.7: M=Matrix.Translation((*p,.07))@Matrix.Rotation(R.uniform(0,6.28),4,'Z')@RX(83); o.append(lambda t,M=M:M)
    return o
def jet(fr,h=2.4,t1=9,n=2600,seed=3,H=None): H=H or (lambda t:h+.18*osc(t,1.3)+.1*osc(t,2.9)); X.column(fr,H,.30); X.spray(fr,n,H,-1.4,t1,seed,.026,1.9)
def catchm(C,t):
    M=C.shot['clown']['M']; ch=M@V((.10,-.42,1.25)); 
    if t<CAT: a=CAT-t; return Matrix.Translation(ch+V((.25*a,.1*a,5.2*a)))@Matrix.Rotation(-a*7,4,'X')@M.to_3x3().to_4x4()
    return Matrix.Translation(ch+V((0,0,-.05*math.exp(-(t-CAT)*8)*math.cos((t-CAT)*22))))@M.to_3x3().to_4x4()@RX(-14)
def catchh(C,t,o):
    M=C.shot['clown']['M']; R=M.to_3x3(); b=catchm(C,max(t,CAT)).translation; w=1-k01(t,.45,CAT); return {S_:dict(at=b+R@V((sx*(.105+.09*w),.045,-.05+.18*w)),dir=R@V((-sx*.35,-.75,.45*w+.25)),palm=R@V((-sx,-.1,.1+w*.3)),grip=24-14*w,pole=R@V((sx,.3,-.7))) for S_,sx in(('Left',1),('Right',-1))}
def b17(C,fr):
    jet(fr,3.4,5,3000); X.bags(fr,rain(30,8,-1.2,3.4)+lying(16,5)); o=F.base.link(F.bpy.data.objects.new('caught',W.bag_mesh(False)))
    for f in fr: put(o,f,catchm(C,(f-1)/FPS))
C17=at(.15,3.0,188)
shot('S17',3.7,at=0.,fill=[(-.6,8.5,3.6,0,3.2,1.3,3.,420,(1.,.93,.82))],front='far',full=1,vo=[('c9',.95)],board=[.4,2.0],clown=dict(M=C17,wet=1,bag=False,hands=catchh,look=(lambda t:C17@V((.1,-.5,1.3+5*max(0,CAT-t))).lerp(V((-.35,6.1,1.45)),k01(t,1.35,1.6)),.8),face={'shock':[[0,.7],[.9,.6],[1.9,.1]],'smile':[[1.6,0],[2.1,.9]]},blinks=[1.35]),build=b17,
  cam=dict(at=(-.35,6.1,1.45),look=(.05,2.6,1.38),lens=38,fstop=4))
# ------------------------------------------------------------ 18 what was it
LAND=.42; PM=at(-.42,3.55,172-45)
def landp(C,t):
    M=at(-.27,3.50,115)
    if t<LAND: a=LAND-t; d,l=C.run4(Matrix.Translation((0,0,9.*a))@M,t*16,lean=0); return d,l
    q=t-LAND; sq=.34*math.exp(-q*5)*max(0,math.cos(q*9)) if q<.6 else 0; return C.stand4(M,t,lean=12+26*sq*2+3*osc(t,3.1)*k01(t,.9,1.1)*(1-k01(t,3.2,3.4)),squat=max(0,sq))
def grab(C,t):
    M=at(-.27,3.50,115); a=k01(t,.75,.95)
    if a<=0: return None
    c=C18@V((0,-.17,1.38)); s=.035*osc(t,3.1)*(1-k01(t,3.1,3.4)); dn=k01(t,3.5,4.1); o={}
    for S_,sx in(('Left',1),('Right',-1)):
        e=c+C18.to_3x3()@V((-sx*.13,-.10+s,0)); r=M@V((sx*.34,-.12,.92)); o[S_]=dict(at=e.lerp(r,dn),dir=(C18.to_3x3()@V((sx*.1,1,.1))).lerp(V((0,0,-1)),dn),palm=(C18.to_3x3()@V((sx*.9,0,-.3))).lerp(M.to_3x3()@V((-sx,0,0)),dn),grip=58*(1-dn)+15*dn,pole=M.to_3x3()@V((sx*.6,.2,-1)),w=a)
    return o
C18=at(.42,3.20,-108)
def b18(C,fr): jet(fr,2.6,8,2600); X.bags(fr,lying(34,5)); X.crumbs(fr,1,lambda b,rg:((0,0,-9),(0,0,0)),0,1,77)
shot('S18',7.3,at=0.,fill=[(-.6,8.5,3.6,0,3.2,1.3,3.,420,(1.,.93,.82))],front='far',full=1,vo=[('p15',.95),('c10',3.75)],board=[.25,1.6,5.0],
  pig=dict(pose=landp,hands=grab,wet=1,look=(lambda t:C18@V((0,-.1,1.68)),.85),face={'manic':[[0,1],[3.2,.9],[3.6,.2]],'shock':[[3.3,0],[3.6,.4],[6.2,.6],[6.6,1.1]],'aa':[[0,.8],[.45,.6],[.7,0]]},blinks=[3.4,5.3]),
  clown=dict(M=lambda t:C18@RX(-3*osc(t,3.1)*k01(t,.95,1.1)*(1-k01(t,3.1,3.3))),wet=1,bagat=(.16,-.27,-.16),bag=True,eat=eatc([5.05 if 0 else 3.05],.35,.12),chew=[[.1,1],[.4,0],[3.5,1],[3.7,0],[7.0,0],[7.1,1]],look=(lambda t:V((-.27,3.5,1.7)),.8),face={'shock':[[.3,0],[.45,.8],[3,.2]],'smirk':[[3.6,0],[4.,.5]]},blinks=[.5,3.3,4.7]),build=b18,
  cam=dict(at=(.45,6.15,1.62),look=(-.02,2.9,1.44),lens=40,fstop=4,focus=2.75))
def b19(C,fr): jet(fr,2.6,4,2600); X.bags(fr,lying(34,5))
shot('S19',2.7,at=0.,fill=[(-.6,8.5,3.6,0,3.2,1.3,3.,420,(1.,.93,.82))],front='far',full=1,vo=[('p16',1.25)],board=[1.5],
  pig=dict(pose=lambda C,t:C.stand4(at(-.55,3.55,150),t,lean=6),wet=1,look=(lambda t:V((-.35,6.4,1.62)).lerp(V((-3.5,4.5,1.6)),k01(t,1.9,2.2)),.75),face={'shock':[[0,.4],[.9,1.2]],'sad':[[.6,0],[1.1,1.]]},blinks=[.5,.95]),build=b19,
  cam=dict(at=[[0,(-.62,5.25,1.66)],[2.7,(-.62,4.98,1.66)]],look=(-.60,3.2,1.60),lens=50,fstop=2.8,focus=1.75))
# ------------------------------------------------------------ 20 home
TI=1.62
def b20(C,fr):
    H=lambda t:(2.6+.18*osc(t,1.3))*(1-k01(t,TI-.10,TI+.02))**1.5; X.column(fr,H,.30); X.spray(fr,2600,lambda t:max(.05,H(t)),-1.4,TI,3,.026,1.9); X.bags(fr,lying(34,5))
    rec=X.fly(fr,14,lambda b,rg:((-.42,-.36,.74),(0,-.1,0)),TI+.5,9,12,spread=.02,jit=.004); X.swarm('drip',X.coll('drops',[]),fr,rec,np.zeros((14,3)),np.full(14,.35),np.zeros((14,3)))
shot('S20',3.55,at=0.,full=1,front=True,vo=[('p17',2.2)],board=[.6,1.25,2.6],
  pig=dict(pose=lambda C,t:C.dive(t,1.12,TI,5.6,x0=-.8),wet=1,face={'manic':[[0,1]],'aa':[[0,.9],[1.6,.9],[1.7,0]],**thunk(TI,1.2),'wag':lambda t:.8*osc(t,3)*(t>2.1)}),
  clown=dict(M=at(1.55,1.75,-35),wet=1,eat=eatc([1.95],.4,.2),chew=[[0,1],[1.0,1],[1.2,0],[2.6,0],[2.7,1]],look=(lambda t:V((-.8,4.4,1.5)).lerp(V((0,.0,1.1)),k01(t,.5,1.2)),.8)),build=b20,
  cam=dict(at=(-1.75,-4.3,1.5),look=(.10,.2,1.28),lens=38,fstop=7))
START={};TOTAL=0.
for s in SHOTS: START[s['id']]=TOTAL; TOTAL+=s['s']
