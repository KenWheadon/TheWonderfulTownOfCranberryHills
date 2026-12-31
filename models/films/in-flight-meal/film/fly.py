"""A person in the air. Fly(person, pose=fn, path=fn): pose(t) says where the limbs point, path(t) gives the matrix of the body's middle.
Directions are in the person's own space: they face -Y, up is Z, their left is +X."""
import math, numpy as np
from mathutils import Matrix, Vector, Quaternion
from actor import Actor
from motion import rot
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
class Fly(Actor):
    def __init__(s,person,pose,path,look=None,hands=None,clip_name='77_02'):
        super().__init__(person,clip_name); s.pose_=pose; s.path=path; s.look_=look; s.hands_=hands; s.k={}; s.mid=V((0,0,s.head['Hips'].z+.05))
        if s.p.__dict__.get('sk_mouth') is None: s.p.sk_mouth=V((0,-.1,s.head['Head'].z))
    def world(s,t=None): return s.path(s.tw if t is None else t)@Matrix.Translation(-s.mid)
    def solve(s,t):
        q=round(t*2400); s.tw=t
        if q in s._memo: return s._memo[q]
        d=s.pose_(t); I=Matrix.Identity(3); G={};P={}; bx,bz=d.get('spine',(0,0)); hd=d.get('head',(0,0,0)); curl=d.get('curl',(14,14)); X,Z=V((1,0,0)),V((0,0,1))
        for b in s.order:
            p=s.parent[b]; g=G[p] if p else I; P[b]=s.head['Hips'].copy() if p is None else P[p]+g@(s.head[b]-s.head[p]); R=I; S='Left' if b.startswith('Left') else 'Right'; L=b[len(S):] if b.startswith(S) else ''
            if b in('Spine','Spine1','Spine2'): R=rot(X,bx/3)@rot(Z,bz/3); G[b]=g@R; continue
            if b in('Neck','Head'): R=rot(Z,hd[0]*.5)@rot(X,hd[1]*.5)@rot(V((0,1,0)),hd[2]*.5); G[b]=g@R; continue
            w=None
            if L=='Arm': w=(d['arm'][S][0],S+'ForeArm',G['Spine2'])
            elif L=='ForeArm': w=(d['arm'][S][1],S+'Hand',G['Spine2'])
            elif L=='Hand' and len(d['arm'][S])>2: w=(d['arm'][S][2],S+'HandMiddle1',G['Spine2'])
            elif L=='UpLeg': w=(d['leg'][S][0],S+'Leg',G['Hips'])
            elif L=='Leg': w=(d['leg'][S][1],S+'Foot',G['Hips'])
            if w: r=(g@(s.head[w[1]]-s.head[b])).normalized(); G[b]=r.rotation_difference((w[2]@V(w[0])).normalized()).to_matrix()@g; continue
            if L=='Foot': G[b]=g@rot(X,d.get('foot',35)); continue
            if 'Hand' in b and b[-1] in '123' and 'Thumb' not in b: R=rot(s.fax(b,S),curl[S=='Right'])
            elif 'HandThumb' in b: R=s.thumb(b,S,curl[S=='Right'])
            G[b]=g@R
        if s.look_:
            w=s.look_(t)
            if w and w[1]>0:
                M=s.world().inverted(); tg=M@V(w[0]); eye=P['Head']+G['Head']@V((0,-.08,.08)); f=(tg-eye).normalized(); cur=(G['Head']@V((0,-1,0))).normalized(); a=cur.rotation_difference(f); ang=min(a.angle,math.radians(80)); h=Quaternion(a.axis,ang*w[1]) if a.angle>1e-4 else Quaternion()
                s._turn(G,P,'Neck',Quaternion(h.axis,h.angle*.4).to_matrix()); s._turn(G,P,'Head',Quaternion(h.axis,h.angle*.6).to_matrix())
        s._memo[q]=(G,P)
        if s.hands_:
            for S,h in s.hands_(t,s).items(): s._reach(G,P,S,h)
        return G,P
# ---------------------------------------------------------------- poses
SD=(('Left',1),('Right',-1))
def flap(rate=2.3,amp=52,mid=12,legs=0.,ph=0.,one=None,stop=None):
    """regular human arms, used as wings. one: 'Left' keeps that arm out of it"""
    def pose(t):
        k=1. if stop is None else stop(t); u=2*pi*rate*t+ph; a=math.radians(mid+amp*sin(u)*k-(1-k)*50); b=math.radians(mid+amp*sin(u-.75)*k-(1-k)*62); c=math.radians(mid+amp*sin(u-1.35)*k-(1-k)*60); arm={S:((sx*cos(a),-.06-.10*cos(u)*k,sin(a)),(sx*cos(b),-.02-.14*cos(u-.5)*k,sin(b)),(sx*cos(c),-.05,sin(c))) for S,sx in SD}; w=.09*sin(u*.5)
        leg={S:((sx*.09,-.05-.10*legs+w*sx,-1),(sx*.05,.22+.25*legs-w*sx*1.5,-1)) for S,sx in SD}; return dict(arm=arm,leg=leg,spine=(-6*cos(u)*k,0),curl=(4,4),foot=48)
    return pose
def bob(t,rate=2.3,amp=.10,ph=0.): return amp*sin(2*pi*rate*t+ph-2.2)
def flail(seed=0,k=1.,rate=1.,sit=False):
    r=np.random.default_rng(seed).uniform(0,6.28,16); w=2*pi*1.15*rate
    def pose(t):
        arm={}
        for i,(S,sx) in enumerate(SD): a=.55+.55*k*sin(w*t+r[i]); q=.35*k*sin(w*.8*t+r[2+i]); arm[S]=((sx*cos(a),-.20+q,sin(a)),(sx*cos(a+.7),-.35-q,sin(a+.7)+.35))
        leg={}
        for i,(S,sx) in enumerate(SD): h=.35*k*sin(w*.9*t+r[4]+pi*i); leg[S]=((sx*.22,-.35-h,-.9),(sx*.16,.45+h*.8,-.75)) if not sit else ((sx*.12,-1,-.12),(sx*.10,-.10+.1*h,-1))
        return dict(arm=arm,leg=leg,spine=(6*sin(w*.5*t+r[6]),5*sin(w*.4*t+r[7])),head=(10*sin(w*.35*t+r[8]),-6+6*sin(w*.5*t+r[9]),0),foot=25 if not sit else 5)
    return pose
def still(arms=None,sit=False,spine=(4,0)):
    """standing or sitting quietly; arms={S:(upper,fore)}"""
    A={S:((sx*.22,-.10,-1),(sx*.10,-.45,-.85)) for S,sx in SD}; A.update(arms or {})
    return lambda t:dict(arm=A,leg={S:(((sx*.14,-1,-.10),(sx*.12,-.05,-1)) if sit else ((sx*.07,-.03,-1),(sx*.06,.05,-1))) for S,sx in SD},spine=(spine[0]+1.2*sin(t*1.7),spine[1]),head=(2*sin(t*.9),2*sin(t*1.1),0),foot=5)
def P(at,yaw=0.,pitch=0.,roll=0.):
    """a place in the air. pitch 90 = flat on the front, head first"""
    return Matrix.Translation(at)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')
