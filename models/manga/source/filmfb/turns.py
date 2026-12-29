"""turns.py : what the panels of Farty Boys do to a film shot just before it is drawn. All of these run inside Blender, from comic.py. From chapter 7."""
import math
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def root(o): return o if o.parent is None else root(o.parent)
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0):
    """the camera round a face, looked at `up` above the mouth, or round a hand: (person,'Right'/'Left'). az, el in degrees, from the way that person faces; side shifts the aim across the picture"""
    def fn(bpy,R):
        from mathutils import Vector as V
        t=R.pt; a=R.A[who[0]]; yaw=a.d['yaw']; c=V(a.mouth(t)) if isinstance(who,str) else V(a.grip(who[1],t).translation)
        c.z+=up; y=math.radians(yaw+az); e=math.radians(el); d=V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Vector as V,Quaternion
    o=R.sc.camera; o.animation_data_clear(); o.data.animation_data_clear(); q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def only(*who):
    """these people, on nothing"""
    def fn(bpy,R):
        k={o.name for w in who for o in R.A[w].p.parts.values()}
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in k: o.animation_data_clear(); o.hide_render=True
    return fn
def mark(**k):
    """places for the lettering"""
    def fn(bpy,R): R.PT.update({a:tuple(b) for a,b in k.items()})
    return fn
