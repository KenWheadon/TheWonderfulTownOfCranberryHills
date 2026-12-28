"""Seats, stands and pedals a person. pose(t) returns, in the space of a moving frame M (front = -Y, floor = z 0):
M, hips, pelvis=(forward, yaw, roll) degrees, spine (total bend), feet {side: (ball of foot, heel-up degrees, toe-out)}, knee (outward spread), head (yaw, nod, roll), hands (world targets as in actor.py), look (world point, weight), grow"""
import math
from mathutils import Matrix, Vector, Quaternion
from actor import Actor
from motion import rot, frame, X, Y, Z
import bike as BK
S2=('Left','Right')
class Rider(Actor):
    def __init__(s,person,pose,fps=24):
        s.p=person; s.rig=person.rig; s.pose=pose; s.fps=fps; B=s.rig.data.bones; s.head={b.name:b.head_local.copy() for b in B}; s.tail={b.name:b.tail_local.copy() for b in B}; s.rest={b.name:b.matrix_local.to_3x3() for b in B}; s.parent={b.name:b.parent.name if b.parent else None for b in B}; s.order=[]
        def go(b): s.order.append(b.name); [go(c) for c in b.children]
        [go(b) for b in B if not b.parent]
        for pb in s.rig.pose.bones: pb.rotation_mode='QUATERNION'
        s.ground=person.ground; s._memo={}; s.tw=0; s.k={}
    def world(s,t=None): return Matrix(s.pose(s.tw if t is None else t)['M'])@Matrix.Translation((0,0,-s.ground))
    def ankle(s,side,ball,pitch,out):
        f=side+'Foot'; a=s.head[f]; b=s.head[side+'ToeBase']; sx=1 if side=='Left' else -1; G=rot(Z,sx*out)@rot(X,pitch); return Vector(ball)+G@(a-Vector((b.x,b.y,s.ground)))+Vector((0,0,s.ground)),G
    def solve(s,t):
        q=round(t*2400); s.tw=t
        if q in s._memo: return s._memo[q]
        d=s.pose(t); G={}; P={}; I=Matrix.Identity(3); pf,py,pr=d.get('pelvis',(0,0,0)); hipR=rot(Z,py)@rot(Y,pr)@rot(X,pf); sp=d.get('spine',0); tw=d.get('twist',0); hy,hn,hr=d.get('head',(0,0,0)); upright=rot(Z,hy)@rot(X,hn)@rot(Y,hr); gr=d.get('grow',1.); hips=Vector(d['hips'])+Vector((0,0,s.ground))
        g=d.get('curl',(14,14))
        for b in s.order:
            p=s.parent[b]
            if p is None: G[b]=hipR
            elif b in('Spine','Spine1','Spine2'): k=('Spine','Spine1','Spine2').index(b)+1; G[b]=hipR@rot(Z,tw*k/3)@rot(X,sp*k/3)
            elif b=='Neck': G[b]=G['Spine2'].to_quaternion().slerp(upright.to_quaternion(),.5).to_matrix()
            elif b=='Head': G[b]=upright
            elif b[-3:]=='Arm' and 'Fore' not in b:
                sx=1 if 'Left' in b else -1; a=(s.head[b.replace('Arm','ForeArm')]-s.head[b]).normalized(); G[b]=G['Spine2']@a.rotation_difference(Vector((sx*d.get('elbow',.24),.02,-1)).normalized()).to_matrix()
            elif 'ForeArm' in b:
                sx=1 if 'Left' in b else -1; a=(s.head[b.replace('ForeArm','Hand')]-s.head[b]).normalized(); G[b]=G['Spine2']@a.rotation_difference(Vector((sx*.12,-.30,-1)).normalized()).to_matrix()
            elif 'Hand' in b and b[-1] in '123':
                S='Left' if 'Left' in b else 'Right'; c=g[0 if S=='Left' else 1]; G[b]=G[p]@(s.thumb(b,S,c) if 'Thumb' in b else rot(s.fax(b,S),c))
            else: G[b]=G[p].copy()
            P[b]=hips.copy() if p is None else P[p]+G[p]@(s.head[b]-s.head[p])
        off=d.get('hiproot')      # the extra legs are rooted lower and further apart
        for S in S2:
            if S not in d.get('feet',{}): continue
            sx=1 if S=='Left' else -1; ball,pitch,out=d['feet'][S]; A,Gf=s.ankle(S,ball,pitch,out); U,L,F,T=(S+x for x in('UpLeg','Leg','Foot','ToeBase')); H=P[U]
            if gr<1: A=H+(A-H)/max(gr,.05)
            l1=(s.head[L]-s.head[U]).length; l2=(s.head[F]-s.head[L]).length; v=A-H; D=max(abs(l1-l2)+.02,min(v.length,(l1+l2)*.998)); n=v.normalized(); kn=d.get('knee',.22); pole=Vector(d.get('pole',(0,-1,.35)))+Vector((sx*kn,0,0)); pole=(pole-n*pole.dot(n)).normalized()
            c=(l1*l1+D*D-l2*l2)/(2*l1*D); K=H+(n*c+pole*math.sqrt(max(0,1-c*c)))*l1; W=H+n*D; side=pole.cross(n).normalized(); G[U]=frame(K-H,side)@frame(s.head[L]-s.head[U],X).inverted(); G[L]=frame(W-K,side)@frame(s.head[F]-s.head[L],X).inverted(); G[F]=Gf; G[T]=Gf@rot(X,-d.get('toe',0)); P[L]=K; P[F]=W; P[T]=W+Gf@(s.head[T]-s.head[F])
            for b in s.order:
                if b not in(U,L,F,T) and s.parent[b] and s.parent[b].startswith(S) and 'Toe' in b: P[b]=P[s.parent[b]]+G[s.parent[b]]@(s.head[b]-s.head[s.parent[b]]); G[b]=G[s.parent[b]]
        if d.get('look') and d['look'][1]>0:
            w=d['look']; M=s.world().inverted(); tg=M@Vector(w[0]); eye=P['Head']+G['Head']@Vector((0,-.08,.08)); f=(tg-eye).normalized(); cur=(G['Head']@Vector((0,-1,0))).normalized(); q2=cur.rotation_difference(f); ang=min(q2.angle,math.radians(78))*w[1]
            if ang>1e-4: s._turn(G,P,'Neck',Quaternion(q2.axis,ang*.4).to_matrix()); s._turn(G,P,'Head',Quaternion(q2.axis,ang*.6).to_matrix())
        s._memo[q]=(G,P)
        for S,h in (d.get('hands') or {}).items(): s._reach(G,P,S,h)
        return G,P
    def bake(s,frames,fps=24):
        super().bake(frames,fps)
        if any('grow' in s.pose((f-1)/fps) for f in frames):
            for f in frames:
                t=(f-1)/fps; d=s.pose(t); g=d.get('grow',1.); M=Matrix(d['M']); h=Vector(d['hips']); s.rig.location=M@(h+Vector((0,0,0))*g)-M.to_3x3()@((h+Vector((0,0,s.ground)))*g); s.rig.scale=(max(g,.001),)*3; s.rig.keyframe_insert('location',frame=f); s.rig.keyframe_insert('scale',frame=f)
                for o in s.p.parts.values(): o.hide_render=g<.02; o.keyframe_insert('hide_render',frame=f)
def grip_bar(M,i,side,**k):
    """hand on the tandem's handlebar i (0 front, 1 rear); M = bike matrix"""
    R=M.to_3x3(); sx=1 if side=='Left' else -1; y,z=BK.GRIP[i]; d=(R@Vector((-sx*.75,-.55,-.35))).normalized(); n=(R@Vector((-sx*.25,-.15,-1))); n=(n-d*n.dot(d)).normalized(); o=M@Vector((sx*BK.GX,y,z)); return dict(at=o-d*.080-n*.032,dir=d,palm=n,grip=62,pole=R@Vector((sx*.55,.35,-.75)),**k)
def seat_pose(M,i,ang,person,lean=14,hands=(1,1),bounce=0.,feet=True,**k):
    """riding position on saddle i"""
    y,z=BK.SAD[i]; f={}
    for S in S2:
        sd=1 if S=='Left' else -1; a=ang+(math.pi if sd>0 else 0); p=BK.pedal(i,sd,ang); f[S]=(p+Vector((-sd*.015,0,.012)),12+10*math.sin(a+.6),4)
    d=dict(M=M,hips=(0,y+.045,z+k.pop('hipz',.055)+bounce),pelvis=(lean*.5,0,2.2*math.sin(ang)),spine=lean,feet=f,hands={S:grip_bar(M,i,S) for S,w in zip(S2,hands) if w}); d.update(k); return d
