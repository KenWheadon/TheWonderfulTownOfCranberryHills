"""film.py : the scenes of chapter 18, HOUSE ARREST. There is no film behind this chapter: a panel names a scene, a function that gets a Set and puts people, rides and the light in it. comic.py calls build() and then draws the picture.
Everybody is still: one moment for each panel, no animation. Metres, Z up, people face -Y, yaw 90 turns them to +X (to the right of the picture)."""
import bpy,addon_utils,math,random,os,sys
import numpy as np
from mathutils import Vector as V,Matrix,Quaternion
FPS=24
class Cam: pass
class Lazy:      # hands that are worked out once the body is posed
    def __init__(s,fn): s.fn=fn
    def items(s): return s.fn().items()
    def __bool__(s): return True
def grip_at(at,dir,palm,grip,pole,world=True): return dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole)
def named(h,who):
    """everybody's skin, eyes and hair get his own name, so that ink.py can draw one face at a time; clothes that need a tone of their own too"""
    if who=='chief':
        for o in h.parts.values():
            for q in o.data.materials:
                if q and q.name.startswith('outfit'): q.name='ChiefSuit'
        return h
    if who in('shrimp','husband','bare','bare2','chief') or who=='salandra': return h
    for o in h.parts.values():
        for q in o.data.materials:
            if not q or q.name.endswith('_'+who): continue
            b=q.name.split('.')[0]
            if b in('Skin','Eye','hair','eyebrows','eyelashes'): q.name=b+'_'+who
            elif b.startswith('outfit') and who in('daniel',): q.name=dict(daniel='DanSuit',guard='GuardSuit',todd='ToddSuit')[who]
    return h
class Set:
    def __init__(s,sc,shot): s.sc=sc; s.shot=shot; s.A={}; s.F=Matrix.Identity(4); s.PT={}; s.gun=None; s.stars=[]
    # ------------------------------------------------ people
    def shoulder(s,a,S='Right'): G,P=a.solve(0); return a.world(0)@P[S+'Arm']
    def arms(s,a,R=None,L=None):
        """R, L: dict(at=(out, forward, up) from the chest or a world point with world=1, dir, palm, grip, pole), or a function (a) -> a world target"""
        G,P=a.solve(0); W=a.world(0); M=W.to_3x3(); c=P['Spine2']; Y=G['Hips']; o={}
        for n,h in(('Right',R),('Left',L)):
            if h is None: continue
            if callable(h): o[n]=h(a); continue
            sx=1 if n=='Left' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); B=G['Spine2'] if h.get('body') else Matrix.Identity(3)
            o[n]=dict(at=V(h['at']) if h.get('world') else W@(c+B@f(h['at'])),dir=M@(B@f(h.get('dir',(0,1,.2)))),palm=M@(B@f(h.get('palm',(-1,0,0)))),pole=M@(B@f(h.get('pole',(.7,-.3,-.8)))),grip=h.get('grip',20),point=h.get('point'))
        return o
    def put(s,k,h,a,face):
        s.A[k]=a; a.bake([1])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=face.get(kb.name,0)
        return a
    def make(s,who):
        """who: shrimp (as always), husband (no hat, an apron), bare (no hat, no apron), salandra, chief, burglar0 to 6, vendor, daniel, or anybody from park.PEOPLE"""
        import shrimp as S,opinion as O
        if who=='shrimp': return S.shrimp()
        if who in('bare','bare2'): return S.shrimp(hat=False)
        if who=='husband': import look18 as LK; return LK.husband()
        if who=='salandra': return O.salandra()
        if who=='chief': import eel; return eel.eel()
        if who[:7]=='burglar': import look18 as LK; return LK.burglar(int(who[7:]))
        if who=='cop3': import look18 as LK; return LK.cop3()
        if who=='vendor': return O.vendor()
        if who=='deb': import corner; return corner.deb()
        if who=='cop': import uniform; return uniform.cop()
        if who=='hecop': import noise; return noise.hecop()
        if who=='daniel': import look18 as LK; return LK.daniel()
        import park as PK; return PK.PEOPLE[who]()
    def stand(s,k,who,at,yaw,look=None,R=None,L=None,lean=(0,0),face={},t0=None,z=0,clip='77_02',w=1.,tail=True,fling=None):
        import actor as X
        h=named(s.make(who),who); hk={}; kw={}
        if R or L: kw['hands']=lambda t,a:s.arms(a,R,L)
        if look is not None: kw['look']=lambda t:(V(look),w)
        if fling: kw['fling']=lambda t:fling
        a=X.Actor(h,clip,at=at,yaw=yaw,t0=2.+abs(at[0]*1.7)%2 if t0 is None else t0,time=0.,lean=lambda t:lean,z=z,plant=True,**kw); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.d=dict(yaw=yaw,at=at)
        if not tail and 'tail' in h.parts: h.parts['tail'].hide_render=True
        return s.put(k,h,a,face)
    def noodle(s,k,cut,hit=None,away=(-.5,0,.1),**kw):
        """half a person: spaghetti below the height `cut`, still himself above it. hit: where the bullet went in"""
        import melt; a=s.A[k]; bpy.context.view_layer.update(); hit=hit or (*a.d['at'],cut); melt.melt(s.R,list(a.p.parts.values()),melt.below(cut),tuple(hit),away,**{'n':420,'fly':80,'fl':(.35,.95),**kw}); s.PT['hit']=tuple(hit); s.R.PT['hit']=tuple(hit)
    def sit(s,k,who,M,x,y=.30,z=.55,look=None,R=None,L=None,face={},pelvis=(-4,0,0),spine=6,twist=0,feet=((.10,-.20,0),(.10,-.20,0)),w=1.,head=(0,0,0),tail=False,knee=.12):
        """seated in a frame M whose floor is z=0 and whose front is -Y. x: which seat"""
        import rider as RD
        h=named(s.make(who),who); f={S:((x+sx*q[0],q[1],q[2]),4,6) for S,sx,q in(('Right',-1,feet[0]),('Left',1,feet[1]))}; d=dict(M=M,hips=(x,y,z),pelvis=pelvis,spine=spine,twist=twist,feet=f,knee=knee,head=head,curl=(24,24))
        if look is not None: d['look']=(V(look),w)
        a=RD.Rider(h,lambda t:d); d['hands']=Lazy(lambda:s.arms(a,R,L)); a.turn=0
        fw=M.to_3x3()@V((0,-1,0)); a.d=dict(yaw=math.degrees(math.atan2(fw.x,-fw.y)),at=tuple(M.translation)[:2])
        if not tail and 'tail' in h.parts: h.parts['tail'].hide_render=True
        return s.put(k,h,a,face)
    def aim(s,to,ext=.50,pole=(0,0,-1),S='Right'):
        """a hand that points the revolver at a place"""
        import shrimp as S_
        def fn(a): return S_.aim_hand(s.shoulder(a),V(to),ext,pole=pole)
        return fn
    def hand(s,k,S='Right'):
        """where that fist is, and how it is turned: -Y is out of the front of the fist, Z along the thumb"""
        G=s.A[k].grip(S,0).to_4x4(); return G
    def shoot(s,k,black=False,open_=False):
        """the revolver in this person's right hand. black: the frogs' own, which must never be taken for his"""
        import shrimp as S_
        import revolver as RV      # the book's seven-shot revolver, ../film/revolver.py
        g=RV.revolver(1. if open_ else 0.); M=S_.gun_matrix(s.A[k],0); g.matrix_world=M; s.gunM=M; s.gunO=g; z=V(RV.MUZZLE); s.PT['gun']=tuple(M@z); s.PT['aim']=tuple(M@(z+V((0,-1.,0)))); return g
    # ------------------------------------------------ light
    def lamp(s,at,to,watts,size=1.,col=(1,1,1)):
        l=bpy.data.lights.new('Key','AREA'); l.energy=watts; l.size=size; l.color=col; o=bpy.data.objects.new('Key',l); s.sc.collection.objects.link(o); o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); return o
    def sun(s,d=(-.3,-.9,.6),e=2.4):
        l=bpy.data.lights.new('Sun','SUN'); l.energy=e; l.angle=.03; o=bpy.data.objects.new('Sun',l); s.sc.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler(); return o
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import food as FD,base,props as K
    K._c.clear(); FD.reset(); base.reset(); sc=base.stage((960,540),10); w=sc.world.node_tree.nodes['Background']; w.inputs[0].default_value=(.5,.55,.62,1); w.inputs[1].default_value=shot.get('amb',.6)
    s=Set(sc,shot); R=Cam(); R.sc=sc; R.A=s.A; R.T=lambda f:(f-1)/FPS; R.hits=[]; R.S=s
    if shot.get('sunon',1): s.sun(shot.get('sun',(-.3,-.9,.6)),shot.get('sune',2.4))
    shot['scene'](s); bpy.context.view_layer.update()
    cd=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',cd); sc.collection.objects.link(o); sc.camera=o; cd.sensor_width=36; cd.clip_start=.02; cd.clip_end=500; c=shot['cam']; F=s.F if c.get('loc',1) else Matrix.Identity(4); at,look=F@V(c['at']),F@V(c['look']); up=(F.to_3x3()@V((0,0,1))).normalized() if c.get('tilt') else V((0,0,1)); f=(look-at).normalized(); x=f.cross(up).normalized(); y=x.cross(f); o.rotation_mode='QUATERNION'; o.location=at; o.rotation_quaternion=Matrix((x,y,-f)).transposed().to_quaternion(); cd.lens=c['lens']
    class G: muzzle=staticmethod(lambda t:s.PT['gun'])
    if 'gun' in s.PT: R.gun=G
    R.hits=[]; R.go=lambda f:sc.frame_set(f); s.R=R; return R
