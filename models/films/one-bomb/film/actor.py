"""Puts a Person into a motion-capture performance, with reaching hands, a turning head and planted feet.
a=Actor(person, clip='88_06', t0=.2, at=(0,0), yaw=180); a.solve(t) -> joint rotations G and positions P (rig space); a.bake(frames, fps)
speed: number, or keys [[film second, clip second], ...] for slow motion and holds."""
import math, numpy as np
from mathutils import Matrix, Vector, Quaternion
from mocap import clip
from motion import curve, frame, rot, smooth
SRC=dict(Hips='Hips',Spine='LowerBack',Spine1='Spine',Spine2='Spine1',Neck='Neck1',Head='Head')
for S in('Left','Right'):
    for b in('Shoulder','Arm','ForeArm','Hand','UpLeg','Leg','Foot','ToeBase'): SRC[S+b]=S+b
NEXT={}
for S in('Left','Right'): NEXT.update({S+'Arm':(S+'ForeArm',S+'ForeArm'),S+'ForeArm':(S+'Hand',S+'Hand'),S+'Hand':(S+'HandMiddle1',S+'HandIndex1'),S+'UpLeg':(S+'Leg',S+'Leg'),S+'Leg':(S+'Foot',S+'Foot')})
def lerp_keys(k,t):
    if t<=k[0][0]: return k[0][1]
    for(a,x),(b,y) in zip(k,k[1:]):
        if t<=b: return x+(y-x)*(t-a)/(b-a)
    return k[-1][1]
TILT=35   # a blade lies across the fist at an angle
def blade_hand(O,B,E,grip=66,**k):
    """right-hand target that holds a knife with its handle at O, blade along B, cutting edge towards E (world)"""
    B=Vector(B).normalized(); E=Vector(E); E=(E-B*E.dot(B)).normalized(); a=math.radians(TILT); d=E*math.cos(a)+B*math.sin(a); up=B*math.cos(a)-E*math.sin(a); n=up.cross(d); return dict(at=Vector(O)-(d*.083+n*.030),dir=d,palm=n,grip=grip,**k)
class Actor:
    def __init__(s,person,clip_name,time=1.,at=(0,0),yaw=0,t0=0.,anchor=None,**k):
        s.p=person; s.rig=person.rig; s.k=k; s.c=clip(clip_name); s.time=time; s.t0=t0; s.fps=24
        B=s.rig.data.bones; s.head={b.name:b.head_local.copy() for b in B}; s.tail={b.name:b.tail_local.copy() for b in B}; s.rest={b.name:b.matrix_local.to_3x3() for b in B}; s.parent={b.name:b.parent.name if b.parent else None for b in B}; s.order=[]
        def go(b):
            s.order.append(b.name); [go(c) for c in b.children]
        [go(b) for b in B if not b.parent]
        for pb in s.rig.pose.bones: pb.rotation_mode='QUATERNION'
        c=s.c; T=c.T; s.al={}
        for b,(x,y) in NEXT.items():
            if y not in c.i: continue
            d=Vector(T[c.i[y]]-T[c.i[b]]); r=s.head[x]-s.head[b]
            if d.length<1e-4: continue
            s.al[b]=r.rotation_difference(d).to_matrix()
        for S in('Left','Right'): s.al[S+'Hand']=s.al[S+'ForeArm']
        leg=lambda f:(f('LeftUpLeg')-f('LeftLeg')).length+(f('LeftLeg')-f('LeftFoot')).length
        s.scale=leg(lambda n:s.head[n])/leg(lambda n:Vector(T[c.i[n]])); s.tz=T[0][2]-min(T[c.i['LeftToeBase']][2],T[c.i['RightToeBase']][2])
        s.ground=person.ground; s.at=Vector((*at,0)); s.yaw=math.radians(yaw)
        P,_=c.sample(s.ct(anchor if anchor is not None else 0)); s.o=Vector((P[0][0],P[0][1],0)); hf=k.get('face')   # face: turn the clip so that at this film second he faces along the yaw
        if hf is not None:
            _,D=c.sample(s.ct(hf)); f=D[0]@np.array([0,-1,0]); s.turn=-(math.atan2(f[1],f[0])+math.pi/2)
        else: s.turn=0.
        s.z=k.get('z',0); s._memo={}
    def ct(s,t): return s.time(t) if callable(s.time) else lerp_keys(s.time,t) if isinstance(s.time,list) else s.t0+t*s.time
    def world(s,t=None):
        W=Matrix.Translation(s.at+Vector((0,0,s.z-s.ground)))@Matrix.Rotation(s.yaw,4,'Z'); f=s.k.get('fling')
        if 'path' in s.k: x,y,w=s.k['path'](s.tw if t is None else t); return Matrix.Translation((x,y,s.z-s.ground))@Matrix.Rotation(math.radians(w),4,'Z')
        if not f: return W
        o,q=f(s.tw if t is None else t); c=s.at+Vector((0,0,.95)); return Matrix.Translation(Vector(o)+c)@q.to_matrix().to_4x4()@Matrix.Translation(-c)@W   # moved by o, turned by q about the body's middle
    def solve(s,t):
        q=round(t*2400); s.tw=t
        if q in s._memo: return s._memo[q]
        c=s.c; Ps,D=c.sample(s.ct(t)); T=Matrix.Rotation(s.turn,3,'Z'); G={};P={}; k=s.k
        d=T@((Vector(Ps[0])-s.o)*s.scale); hips=Vector((d.x,d.y,s.head['Hips'].z+s.scale*((Ps[0][2]-c.floor)-s.tz)))
        if k.get('pin'): hips.x=hips.y=0
        if 'root' in k: hips+=Vector(k['root'](t))
        curl=k.get('curl',(12,12)); curl=curl(t) if callable(curl) else curl
        for b in s.order:
            p=s.parent[b]
            if b in SRC: G[b]=T@Matrix(D[c.i[SRC[b]]].tolist())@s.al.get(b,Matrix.Identity(3))
            else:
                R=Matrix.Identity(3)
                if 'Hand' in b and b[-1] in '123' and 'Thumb' not in b:
                    S='Left' if b.startswith('Left') else 'Right'; g=curl[0 if S=='Left' else 1]; R=rot(s.fax(b,S),g)
                elif 'HandThumb' in b:
                    S='Left' if b.startswith('Left') else 'Right'; g=curl[0 if S=='Left' else 1]; R=s.thumb(b,S,g)
                G[b]=G[p]@R
            P[b]=hips.copy() if p is None else P[p]+G[p]@(s.head[b]-s.head[p])
        if 'lean' in k:                       # extra bend of the back, degrees (x: forward, z: turn)
            a=k['lean'](t); s._turn(G,P,'Spine',rot(Vector((0,0,1)),a[1])@(G['Hips']@rot(Vector((1,0,0)),a[0])@G['Hips'].inverted()))
        if 'dance' in k: s._dance(G,P,k['dance'](t))
        if 'look' in k:                       # look at a point in the world
            w=k['look'](t); 
            if w and w[1]>0:
                M=s.world().inverted(); tg=M@Vector(w[0]); eye=P['Head']+G['Head']@Vector((0,-.08,.08)); f=(tg-eye).normalized(); cur=(G['Head']@Vector((0,-1,0))).normalized(); q=cur.rotation_difference(f)
                ang=min(q.angle,math.radians(75)); qh=Quaternion(q.axis,ang*w[1]) if q.angle>1e-4 else Quaternion(); s._turn(G,P,'Neck',Quaternion(qh.axis,qh.angle*.4).to_matrix()); s._turn(G,P,'Head',Quaternion(qh.axis,qh.angle*.6).to_matrix(),)
        lo=1e9
        for S in('Left','Right'):
            f=S+'Foot'; an,ba=s.head[f],s.head[S+'ToeBase']
            for q in((an.x,an.y+.05,s.ground),(ba.x,ba.y,s.ground)): lo=min(lo,(P[f]+G[f]@(Vector(q)-an)).z)
        dz=max(0,s.ground-lo) if k.get('floor',True) is True else 0
        if k.get('plant'): dz=s.ground-lo
        if dz:
            for b in P: P[b]=P[b]+Vector((0,0,dz))
        if 'dance' in k and s.up:
            for b in P: P[b]=P[b]+Vector((0,0,s.up))
        if 'post' in k: k['post'](t,s,G,P)
        s._memo[q if False else round(t*2400)]=(G,P)
        if 'hands' in k:
            for S,h in k['hands'](t,s).items(): s._reach(G,P,S,h)
        return G,P
    def _dance(s,G,P,d):
        """moves the hips and lets the legs keep up. d: hip=(left, forward, up) metres, pelvis and chest=(forward, side, turn) degrees in the room,
        feet={'Left':(out, forward, up, toes out in degrees)}, knee=how far the knees point outwards, up=both feet off the ground"""
        E=lambda a:rot(Vector((0,0,1)),a[2])@rot(Vector((0,1,0)),a[1])@rot(Vector((1,0,0)),a[0]); s.up=d.get('up',0); F0={S:(P[S+'Foot'].copy(),G[S+'Foot'].copy()) for S in('Left','Right')}
        Rh=E(d.get('pelvis',(0,0,0))); Rc=E(d.get('chest',(0,0,0))); s._turn(G,P,'Hips',Rh); h=d.get('hip',(0,0,0)); o=Vector((h[0],-h[1],h[2]))
        for b in P: P[b]=P[b]+o
        q=(Rc@Rh.inverted()).to_quaternion(); I=Quaternion(); prev=I
        for b,u in(('Spine',.45),('Spine1',.8),('Spine2',1.)): w=I.slerp(q,u); s._turn(G,P,b,(w@prev.inverted()).to_matrix()); prev=w
        for S,sx in(('Left',1),('Right',-1)):
            f=d.get('feet',{}).get(S,(0,0,0,0)); p0,g0=F0[S]; A,K,H=S+'UpLeg',S+'Leg',S+'Foot'; hp=P[A]; tg=p0+Vector((sx*f[0],-f[1],f[2])); l1=(s.head[K]-s.head[A]).length; l2=(s.head[H]-s.head[K]).length; v=tg-hp; D=min(v.length,(l1+l2)*.998); n=v.normalized(); W=hp+n*D
            pole=Vector((sx*d.get('knee',.35),-1,0)); pole=(pole-n*pole.dot(n)).normalized(); c=max(-1,min(1,(l1*l1+D*D-l2*l2)/(2*l1*D))); kn=hp+(n*c+pole*math.sqrt(1-c*c))*l1; a=(G[A]@(s.head[K]-s.head[A])).normalized(); G[A]=a.rotation_difference((kn-hp).normalized()).to_matrix()@G[A]
            G[K]=G[A]@Matrix.Identity(3); a=(G[K]@(s.head[H]-s.head[K])).normalized(); G[K]=a.rotation_difference((W-kn).normalized()).to_matrix()@G[K]; P[K]=kn; P[H]=W; G[H]=rot(Vector((0,0,1)),sx*f[3])@rot(Vector((1,0,0)),f[4] if len(f)>4 else 0)@g0; T=S+'ToeBase'
            for b in s._kids(H)[1:]: p=s.parent[b]; G[b]=G[p]@Matrix.Identity(3); P[b]=P[p]+G[p]@(s.head[b]-s.head[p])
    def _kids(s,b):
        o=[b]
        for x in s.order:
            if s.parent[x] in o: o.append(x)
        return o
    def _turn(s,G,P,b,R):
        c=P[b].copy()
        for x in s._kids(b): P[x]=c+R@(P[x]-c); G[x]=R@G[x]
    def fax(s,b,S):
        n=s.palm(S); return (s.tail[b]-s.head[b]).cross(n).normalized()
    def thumb(s,b,S,g):
        """the thumb folds across the palm as the fist closes"""
        n=s.palm(S); H=S+'Hand'; d=(s.tail[b]-s.head[b]).normalized(); u=max(0,min(1,(g-20)/40)); up=(s.head[H+'Index1']-s.head[H+'Pinky1']).normalized(); 
        if g<0: w=(up*.94+d*.25+n*-.1).normalized(); return d.rotation_difference(w).to_matrix()
        k={'1':.75,'2':.45,'3':.5}[b[-1]]*u
        w=d.lerp((n*.9-up*.55).normalized(),k).normalized(); return d.rotation_difference(w).to_matrix()
    def palm(s,S):
        H=S+'Hand'; n=(s.head[H+'Index1']-s.head[H]).cross(s.head[H+'Pinky1']-s.head[H]).normalized(); return -n if n.z>0 else n
    def _reach(s,G,P,S,h):
        """h: at=world wrist point, w=weight, dir=finger direction (world), palm=palm normal (world), pole=elbow direction (world), grip=degrees"""
        w=h.get('w',1)
        if w<=0: return
        M=s.world().inverted(); R3=M.to_3x3(); A,F,H=S+'Arm',S+'ForeArm',S+'Hand'; sh=P[A]; tgt=(M@Vector(h['at'])).lerp(P[H],1-w); l1=(s.head[F]-s.head[A]).length; l2=(s.head[H]-s.head[F]).length
        d=tgt-sh; D=max(.12,min(d.length,(l1+l2)*.995)); dn=d.normalized(); pole=R3@Vector(h.get('pole',(0,0,-1))); 
        if w<1 or 'pole' not in h: pole=pole.lerp(P[F]-sh,1-w if 'pole' in h else .7)
        pole=(pole-dn*pole.dot(dn)).normalized(); c=max(-1,min(1,(l1*l1+D*D-l2*l2)/(2*l1*D))); K=sh+(dn*c+pole*math.sqrt(1-c*c))*l1; W=sh+dn*D
        ra=(s.head[F]-s.head[A]).normalized(); rf=(s.head[H]-s.head[F]).normalized(); old={b:(G[b].copy(),P[b].copy()) for b in s._kids(A)}
        G[A]=(G[A]@ra).rotation_difference((K-sh).normalized()).to_matrix()@G[A]; G[F]=(G[F]@rf).rotation_difference((W-K).normalized()).to_matrix()@G[F]; P[F]=K; P[H]=W
        if 'dir' in h:
            hd=(s.head[H+'Middle1']-s.head[H]).normalized(); Gh=frame(R3@Vector(h['dir']),R3@Vector(h['palm']))@frame(hd,s.palm(S)).inverted(); G[H]=G[H].to_quaternion().slerp(Gh.to_quaternion(),w).to_matrix()
            # share the wrist's twist with the forearm
            q=(G[H]@old[H][0].inverted())
        g=h.get('grip')
        for b in s._kids(H)[1:]:
            p=s.parent[b]; loc=old[p][0].inverted()@old[b][0]
            if g is not None and 'Thumb' not in b and b[-1] in '123': loc=rot(s.fax(b,S),g*w+0*(1-w))
            if g is not None and 'Thumb' in b and b[-1] in '123': loc=s.thumb(b,S,h.get('thumb',g)*w)
            G[b]=G[p]@loc; P[b]=P[p]+G[p]@(s.head[b]-s.head[p])
    # ---- places on the body, in the world
    def point(s,b,rest,t): G,P=s.solve(t); return s.world()@(P[b]+G[b]@(Vector(rest)-s.head[b]))
    def mouth(s,t): return s.point('Head',s.p.sk_mouth,t)
    def chest(s,t): G,P=s.solve(t); W=s.world(); return W@P['Spine2'],(W.to_3x3()@G['Spine2'])
    def grip(s,S,t):
        """matrix of something held in the fist: Z runs across the palm out of the thumb side, -Y along the fingers"""
        G,P=s.solve(t); H=S+'Hand'; W=s.world(); g=G[H]; hd=(s.head[H+'Middle1']-s.head[H]).normalized(); n=s.palm(S); up=(s.head[H+'Index1']-s.head[H+'Pinky1']); up=(up-hd*up.dot(hd)); up=(up-n*up.dot(n)).normalized()
        o=W@(P[H]+g@(hd*.083+n*.030)); Z=(W.to_3x3()@(g@up)).normalized(); Y=-(W.to_3x3()@(g@hd)).normalized(); X=Y.cross(Z).normalized(); Y=Z.cross(X); m=Matrix((X,Y,Z)).transposed().to_4x4()@Matrix.Rotation(math.radians(TILT) if S=='Right' else 0,4,'X'); m.translation=o; return m
    def bake(s,frames,fps=24):
        s.rig.rotation_mode='QUATERNION'; lq=None; pb=s.rig.pose.bones; last={}
        for f in frames:
            G,P=s.solve((f-1)/fps); W=s.world((f-1)/fps); w=W.to_quaternion()
            if lq and lq.dot(w)<0: w.negate()
            lq=w; s.rig.location=W.translation; s.rig.rotation_quaternion=w; s.rig.keyframe_insert('location',frame=f); s.rig.keyframe_insert('rotation_quaternion',frame=f)
            for b in s.order:
                p=s.parent[b]; R=G[b] if p is None else G[p].inverted()@G[b]; q=s.rest[b]; r=(q.inverted()@R@q).to_quaternion()
                if b in last and last[b].dot(r)<0: r.negate()
                last[b]=r; pb[b].rotation_quaternion=r; pb[b].keyframe_insert('rotation_quaternion',frame=f)
            for b in s.k.get('locb',()):
                p=s.parent[b]; pb[b].location=s.rest[b].inverted()@(G[p].inverted()@(P[b]-P[p])-(s.head[b]-s.head[p])); pb[b].keyframe_insert('location',frame=f)
            if 'scb' in s.k:
                for b,x in s.k['scb']((f-1)/fps).items(): pb[b].scale=(x,)*3; pb[b].keyframe_insert('scale',frame=f)
            pb['Hips'].location=s.rest['Hips'].inverted()@(P['Hips']-s.head['Hips']); pb['Hips'].keyframe_insert('location',frame=f)
    def face(s,keys,frames,fps=24):
        for ob in s.p.parts.values():
            if not ob.data.shape_keys: continue
            for kb in ob.data.shape_keys.key_blocks[1:]:
                if kb.name not in keys: continue
                for f in frames: kb.value=curve(keys[kb.name],(f-1)/fps); kb.keyframe_insert('value',frame=f)
    def show(s,until,frames,fps=24):
        for ob in s.p.parts.values():
            for f in frames: ob.hide_render=(f-1)/fps>=until; ob.keyframe_insert('hide_render',frame=f)
