"""turns.py : what the panels of chapter 9 do to a film shot just before it is drawn. All of these run inside Blender, from comic.py.
cu(who,az,el,dist,lens) puts the camera round a face, a hand or a thing; tidy() runs on every panel. From chapters 7 and 8."""
import math
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def root(o): return o if o.parent is None else root(o.parent)
def off(o): o.animation_data_clear(); o.hide_render=True
def tidy(bpy,R):
    """what a photograph of the night needs and a drawing does not: the glow round the moon, and the ring of the bang, which letters.py draws"""
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('Halo','Shock')): off(o)
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0):
    """who: a person, looked at `up` above the mouth, or (person,'Right'/'Left') for a hand, or '@name' for a thing (it faces -Y), or 'gun' for the muzzle. az, el in degrees, from the way that person faces; side shifts the aim across the picture"""
    def fn(bpy,R):
        from mathutils import Vector as V
        t=R.pt; yaw=0
        if who[0]=='@': bpy.context.view_layer.update(); o=[o for o in bpy.data.objects if o.parent is None and o.name.startswith(who[1:]) and not o.hide_render][-1]; c=o.matrix_world.translation.copy()
        elif who=='gun': import shrimp as S; M=S.gun_matrix(R.A['s'],t); c=M@S.MUZZLE; d=M.to_3x3()@V((0,-1,0)); yaw=math.degrees(math.atan2(d.x,-d.y))
        else: a=R.A[who[0]]; yaw=a.d['yaw']; c=V(a.mouth(t)) if isinstance(who,str) else V(a.grip(who[1],t).translation)
        c.z+=up; y=math.radians(yaw+az); e=math.radians(el); d=V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Vector as V,Quaternion
    o=R.sc.camera; o.animation_data_clear(); o.data.animation_data_clear(); q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def gone(*names):
    """hides everything that hangs under these names"""
    def fn(bpy,R): [off(o) for o in bpy.data.objects if root(o).name.startswith(names)]
    return fn
def mark(**k):       # places for the lettering
    def fn(bpy,R): R.PT.update({a:tuple(b) for a,b in k.items()})
    return fn
def only(*who,things=()):
    """these people and things, on nothing"""
    def fn(bpy,R):
        k={o.name for w in who for o in R.A[w].p.parts.values()}
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in k and not root(o).name.startswith(tuple(things) or ('~',)): off(o)
    return fn
def hidden(*who):
    """leaves people of the shot out of the picture"""
    def fn(bpy,R): [off(o) for w in who for o in R.A[w].p.parts.values()]
    return fn
def plain(*mats):
    """hides the things made of these materials, when they stand in front of a face"""
    def fn(bpy,R): [off(o) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(mats)]
    return fn
def half(who,cut,hit,away,**k):
    """above `cut` still a person, below it already spaghetti"""
    def fn(bpy,R): import melt as M; M.melt(R,list(R.A[who].p.parts.values()),M.below(cut),hit,away,**k)
    return fn
def give(kind,who,hand='Right',at=(0,0,0),rot=(0,0,0),sc=1.):
    """puts a thing in somebody's hand: 'gun', 'fork', or one of noise.PROP"""
    def fn(bpy,R):
        import shrimp as S,noir as N,noise as NO; from mathutils import Matrix as X,Vector as V,Euler
        g=R.A[who].grip(hand,R.pt); L=S.gun_matrix(R.A[who],R.pt) if 0 else X.Translation(V(g.translation)+V(at))@(g.to_3x3()@Euler([math.radians(a) for a in rot]).to_matrix()).to_4x4()@X.Scale(sc,4)
        o=S.revolver() if kind=='gun' else N.fork() if kind=='fork' else NO.PROP[kind](); o.name=f'fg_{kind}_{who}{hand}'; o.animation_data_clear(); o.rotation_mode='QUATERNION'; o.matrix_world=L
    return fn
