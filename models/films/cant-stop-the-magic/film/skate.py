"""skate.py : what Taco Shoes Guy does in the half-pipe, and everything that falls out of his shoes.
on(s, y): fling for somebody whose soles are at s on the curve. air(C, turn): flying, C the middle of the body, turn a quaternion. Both take functions of the time."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from motion import smooth, curve
from acting import *
import place as PL, food as FD, rats as RT
V=Vector; pi=math.pi; HB=.95; QY=lambda a:Quaternion((0,1,0),math.radians(a)); QX=lambda a:Quaternion((1,0,0),math.radians(a)); QZ=lambda a:Quaternion((0,0,1),math.radians(a))
num=lambda f,t:f(t) if callable(f) else f
def stand_on(s,y=0.,extra=Quaternion(),h=HB):
    p,n=PL.prof(s); q=QY(math.degrees(math.atan2(n.x,n.z)))@extra; return V((p.x,y,p.z))+n*h,q
def fly(y0,fn):
    """fn(t) -> (middle of the body, quaternion)"""
    def f(t): C,q=fn(t); return C-V((0,y0,.95)),q
    return f
def on(s,y=0.,extra=None): return fly(y,lambda t:stand_on(num(s,t),y,extra(t) if extra else Quaternion()))
def crouch(d=.20,w=.20,toe=52,knee=.9,twist=0.,lean=0.,ph=0.,fw=0.,lift=(0,0)):
    """a skater's stance. d: how low, w: how far apart the feet are, toe: how far they point outwards"""
    def go(t):
        D=num(d,t); return dict(hip=(0,fw,-D),pelvis=(0,0,num(twist,t)*.4),chest=(4+lean,3*sin(t*2+ph),num(twist,t)),knee=knee,feet=dict(Left=(w,0,lift[0],toe),Right=(w,0,lift[1],toe)))
    return go
def T_(fl,y=0.,**k):
    """Taco Shoes Guy"""
    d=dict(at=(0,y),yaw=0,z=0.,fling=fl,dance=crouch(),floor=False,plant=True,hands=KH((0,dict(L=H(.62,.10,.20,(1,.1,.25),(0,0,-1),8,(.2,-.6,-.8)),R=H(.58,.12,.02,(1,.2,.0),(0,0,-1),8,(.2,-.6,-.8)))),wob=.035),face={'smile':[[0,.8]]}); d.update(k); return d
WILD=dict(L=H(.50,.06,.52,(.5,.1,1),(0,1,0),4,(1,-.3,-.2)),R=H(.66,.10,.10,(1,.2,.1),(0,0,-1),4,(.2,-.6,-.8))); ROCK=dict(L=H(.34,.20,.44,(.15,.1,1),(0,1,0),74,(1,-.05,-.3),thumb=-10),R=H(.60,.10,.05,(1,.2,.1),(0,0,-1),6,(.2,-.6,-.8)))
# ------------------------------------------------------------------ food
KIND=('leaf','leaf','shred','shred','shred','shred','tomato','tomato','beef','beef','shard'); G=9.8
def big(k): return dict(leaf=1.5,shred=1.6,tomato=1.5,beef=1.5,shard=1.5,cheese=1.)[k]
def lie(o,x,y,r,k,sc): n=PL.normal(x,y); o.matrix_world=Matrix.Translation(V((x,y,PL.H(x,y)+.006*sc))+n*.004)@V((0,0,1)).rotation_difference(n).to_matrix().to_4x4()@Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Rotation(r.uniform(-.3,.3),4,'X')@Matrix.Scale(sc,4)
def mess(R,n=120,x=(-3.6,3.6),y=(-2.3,2.3),seed=1,kinds=KIND,k=1.):
    """what has already landed"""
    r=random.Random(seed)
    for i in range(n): q=r.choice(kinds); o=FD.obj(FD.piece(q,r.randrange(6))); lie(o,r.uniform(*x),r.uniform(*y),r,q,k*big(q)*r.uniform(.8,1.3))
class Rain:
    """pieces in the air: L = [(second, place, speed, kind, seed)]. They fall, land on the ramp and stay"""
    def __init__(s,R,L,k=1.,slow=1.,floor=True,g=G):
        s.L=[]; s.slow=slow; s.g=g; s.fl=floor
        for i,(t0,p,v,q,sd) in enumerate(L):
            r=random.Random(sd*7+i); o=FD.obj(FD.piece(q,sd)); s.L.append((o,t0,V(p),V(v),q,V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.uniform(4,13),k*big(q)*r.uniform(.8,1.35),sd+i))
        R.TICK.append(s.tick)
    def tick(s,t):
        for o,t0,p,v,q,ax,w,sc,sd in s.L:
            u=(t-t0)*s.slow
            if u<0: o.hide_render=True; continue
            o.hide_render=False; P=p+v*u-V((0,0,s.g/2*u*u))
            if s.fl and P.z<PL.H(P.x,P.y)+.01:
                a,b=0,u       # the moment it landed
                for _ in range(14): m=(a+b)/2; X=p+v*m-V((0,0,s.g/2*m*m)); a,b=(a,m) if X.z<PL.H(X.x,X.y) else (m,b)
                X=p+v*b-V((0,0,s.g/2*b*b)); lie(o,X.x,X.y,random.Random(sd),q,sc)
            else: o.matrix_world=Matrix.Translation(P)@Quaternion(ax,w*u).to_matrix().to_4x4()@Matrix.Scale(sc,4)
def shed(R,where,t0,t1,rate=40,v=(0,0,0),spread=1.,seed=3,kinds=KIND,k=1.,jit=.10,**kw):
    """food coming off something: where(t) a place, or a list of them; v: a speed or f(t)"""
    r=random.Random(seed); L=[]; n=int((t1-t0)*rate)
    for i in range(n):
        t=t0+(t1-t0)*i/n; W=where(t); W=W if isinstance(W,list) else [W]; p=V(r.choice(W)); q=V(num(v,t)); L.append((t,p+V((r.uniform(-jit,jit),r.uniform(-jit,jit),r.uniform(-jit,jit)*.5)),q+V((r.gauss(0,.6),r.gauss(0,.6),r.gauss(.3,.5)))*spread,r.choice(kinds),r.randrange(6)))
    return Rain(R,L,k,**kw)
def soles(R,w='t'):
    def f(t): a=R.A[w]; return [a.point(S+'Foot',a.head[S+'Foot'].lerp(a.head[S+'ToeBase'],.5)+V((0,0,.06)),t) for S in('Left','Right')]
    return f
