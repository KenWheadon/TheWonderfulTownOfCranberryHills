"""turns.py : what the panels of chapter 8 do to a film shot just before it is drawn. All of these run inside Blender, from comic.py.
cu(who,az,el,dist,lens) puts the camera round a face or a hand; tidy() runs on every panel. From chapter 6."""
import math
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def root(o): return o if o.parent is None else root(o.parent)
def tidy(bpy,R):
    """what a photograph of the night needs and a drawing does not: the glow round the moon. And the tree's mouth, for the bubbles ('t')"""
    from mathutils import Vector as V
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('Halo'): o.hide_render=True
        if o.name.startswith(('held','runner_tear')) and not o.hide_render: bpy.context.view_layer.update(); q=o.matrix_world.translation; R.PT.update(m0=tuple(q),u0=(q.x,q.y,q.z+.55),r0=(q.x,q.y,q.z+.045))
        if o.name=='visage': bpy.context.view_layer.update(); R.PT['t']=tuple(o.matrix_world@V((0,-.33*.93,-.165)))
    m=bpy.data.materials.get('ClearWater')      # water you can see, so that ink can outline it
    if m:
        i=m.node_tree.nodes['Principled BSDF'].inputs['Alpha']; [m.node_tree.links.remove(l) for l in list(i.links)]; i.default_value=1
def mow(bpy,R):
    """runs last: no grass right in front of the camera, and only half of it elsewhere, or it is all one sees"""
    import bmesh
    bpy.context.view_layer.update(); c=R.sc.camera.matrix_world.translation
    for o in bpy.data.objects:
        if o.name.startswith('grass') and len(o.data.vertices)>4000: b=bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[v for v in b.verts if (v.index//4)%2 or (v.co-c).length<4.2],context='VERTS'); b.to_mesh(o.data); b.free()
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0):
    """who: a person, looked at `up` above the mouth, or (person,'Right'/'Left') for a hand, or '@name' for a thing (it faces -Y, or the way its root is turned), or 'gun' for the muzzle, seen from in front. az, el in degrees, from the way that person faces; side shifts the aim across the picture"""
    def fn(bpy,R):
        from mathutils import Vector as V,Quaternion
        t=R.pt; yaw=0
        if who[0]=='@': bpy.context.view_layer.update(); o=[o for o in bpy.data.objects if o.parent is None and o.name.startswith(who[1:]) and not o.hide_render][-1]; c=o.matrix_world.translation.copy(); yaw=math.degrees(o.matrix_world.to_euler().z) if who=='@visage' else 0
        elif who=='gun': import shrimp as S; M=S.gun_matrix(R.A['s'],t); c=M@S.MUZZLE; d=M.to_3x3()@V((0,-1,0)); yaw=math.degrees(math.atan2(d.x,-d.y))
        else: a=R.A[who[0]]; yaw=a.d['yaw']; c=V(a.mouth(t)) if isinstance(who,str) else V(a.grip(who[1],t).translation)
        c.z+=up; y=math.radians(yaw+az); e=math.radians(el); d=V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Vector as V,Quaternion
    o=R.sc.camera; o.animation_data_clear(); o.data.animation_data_clear(); q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def gone(*names):
    """hides everything that hangs under these names"""
    def fn(bpy,R):
        for o in bpy.data.objects:
            if root(o).name.startswith(names): o.animation_data_clear(); o.hide_render=True
    return fn
def mark(**k):       # places for the lettering
    def fn(bpy,R): R.PT.update({a:tuple(b) for a,b in k.items()})
    return fn
def only(*names):
    """nobody and nothing but the people, the gun and what hangs under these names"""
    def fn(bpy,R):
        k={o.name for a in R.A.values() for o in a.p.parts.values()}
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in k and not root(o).name.startswith(('revolver',)+names): o.animation_data_clear(); o.hide_render=True
    return fn
def hidden(who):
    """leaves a person of the shot out of the picture"""
    def fn(bpy,R):
        for o in R.A[who].p.parts.values(): o.animation_data_clear(); o.hide_render=True
    return fn
