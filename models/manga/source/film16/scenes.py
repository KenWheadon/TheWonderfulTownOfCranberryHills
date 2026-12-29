"""scenes.py : what stands where in HOUSE SPECIAL. h Shrimp Detective in his apron, w Salandra, c Chief Eel, k Mr. Finley's son.
In the house he is on the left and what he shoots is on the right. In the yard he is at the window on the right and the boy is on the left, in the kitchen too, so the bullet always flies to the left there."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import house as H,park as PK
from house import Tr,Rx,Ry,Rz
pi=math.pi
EXPR=dict(calm={},frown=dict(frown=.7),talk=dict(aa=.5),shut=dict(blink=1.),shock=dict(shock=1.,gape=.5),wide=dict(shock=1.),stern=dict(frown=1.),squint=dict(frown=.9,blink=.30),tired=dict(blink=.45),shout=dict(gape=.7,aa=.8,frown=.8),smile=dict(smile=.8),oh=dict(oo=1.,shock=.8),half=dict(blink=.5),chew=dict(mm=1.,blink=.4))
E=lambda n:EXPR[n] if isinstance(n,str) else n
A_=lambda at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
SIDE=A_((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26); HIP=A_((.24,.02,-.38),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0)); HOLD=A_((.14,.38,-.06),(-.2,.9,.4),(-1,0,0),62); LOW=A_((.10,.40,-.30),(-.4,.8,-.2),(-.4,-.3,.9),40); UPH=A_((.34,.16,.34),(.1,.2,1),(0,1,.1),4,(1,-.2,-.6)); SHOW=A_((.10,.40,.02),(-.2,.6,.8),(-.6,.2,.6),36)
TABLE=A_((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8); FORK=A_((.10,.36,.04),(-.7,.6,.3),(-.3,.2,.9),50)
def who(s,k,kind,at,yaw,look=None,f='calm',R=SIDE,L=SIDE,aim=None,ext=.50,gun=0,**kw):
    a=s.stand(k,kind,at,yaw,look=look or (at[0]+3*math.sin(math.radians(yaw)),at[1]-3*math.cos(math.radians(yaw)),1.55),R=s.aim(aim,ext) if aim else R,L=L,face=E(f),**kw)
    if aim or gun: s.shoot(k)
    return a
def h_(s,at,yaw,kind='husband',**k): return who(s,'h',kind,at,yaw,**k)
def w_(s,at,yaw,**k): return who(s,'w','salandra',at,yaw,**k)
def c_(s,at,yaw,**k): return who(s,'c','moray',at,yaw,**k)
def held(s,k,side='Right',off=(0,0,0),turn=0,tilt=0):
    """a place in somebody's fist, upright, its front the way they face. off: out to their left, back, up"""
    a=s.A[k]; q=Rz(a.d['yaw']); return Tr(a.grip(side,0).translation+q.to_3x3()@V(off))@q@Rz(turn)@Rx(tilt)
BLANK=None
def light(s,k=1.):
    s.lamp((-1.5,-3.2,2.6),(-.5,1,.8),70*k,2.); s.lamp((2.5,-2.5,2.6),(1,1,.8),45*k,2.)
def room(*G,bump=0,rug={},cab=1,vase=1,st=1,clock=(10,0),pic=1,table=0,sides='blr',ceil=1,door=0.,ends=0):
    def fn(s):
        H.shellroom(sides,ceil,door); light(s)
        if rug is not None: H.rug(**{**dict(bump=bump,ends=ends),**rug})
        if cab: H.cabinet()
        if vase: H.vase()
        if clock: H.clock(h=clock[0],mi=clock[1])
        if pic: H.picture(-3.05,1.85,.52,.66); H.picture(2.75,1.85,.70,.54)
        if st: H.stand(s=s)
        if table: H.table(); [H.chair(a,y) for a,y in CHAIRS]
        for g in G: g(s)
    return fn
def kit(*G,**k):
    def fn(s):
        H.kitchen(**k); s.lamp((-.5,-3.,2.7),(0,.5,.9),70,2.)
        for g in G: g(s)
    return fn
def yard(*G,**k):
    def fn(s):
        H.yard(**k); [g(s) for g in G]
    return fn
def front(*G):
    def fn(s): H.drive(); [g(s) for g in G]
    return fn
CHAIRS=[((H.TAB[0]-.86,H.TAB[1]),90),((H.TAB[0]+.86,H.TAB[1]),-90),((H.TAB[0],H.TAB[1]+.86),0)]
def on(fn,*a,**k): return lambda s:fn(s,*a,**k)
