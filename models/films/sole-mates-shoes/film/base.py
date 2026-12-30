"""Shared helpers: materials, boxes, imports, skinned creatures."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
DL=os.environ.get('FILM_DL',os.path.expanduser('~/w/dl/')); HERE=os.path.dirname(os.path.abspath(__file__))
def link(o): bpy.context.scene.collection.objects.link(o); return o
def empty(n='e',at=(0,0,0),turn=0): e=link(bpy.data.objects.new(n,None)); e.location=at; e.rotation_euler=(0,0,math.radians(turn)); return e
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def mat(name,col=(.8,.8,.8),rough=.5,metal=0.,emit=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    for a,v in k.items(): p.inputs[a.replace('_',' ')].default_value=v
    return m
def texmat(name,folder,size,tint=(1,1,1),bump=1.,rough=None,stain=(.78,1.1),rot=(0,0,0),coord='Position',scale3=None,sat=1.):
    """photographic material projected from three sides, in metres"""
    m=mat(name); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']
    if coord=='Position': src=N.new('ShaderNodeNewGeometry').outputs['Position']
    else: src=N.new('ShaderNodeTexCoord').outputs['Object']
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale3 or (1/size,)*3; mp.inputs['Rotation'].default_value=[math.radians(a) for a in rot]; L.new(src,mp.inputs[0])
    def im(f,data):
        n=N.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(DL+folder+'/'+f,check_existing=True); n.projection='BOX'; n.projection_blend=.15
        if data: n.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],n.inputs[0]); return n
    d=im('Diffuse.jpg',0); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; L.new(d.outputs[0],hs.inputs['Color'])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); L.new(hs.outputs[0],mx.inputs[6]); out=mx.outputs[2]
    if stain:
        g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.45; n.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n.inputs[0])
        r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value,r.inputs[4].default_value=stain; L.new(n.outputs[0],r.inputs[0])
        m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(out,m2.inputs[6]); L.new(r.outputs[0],m2.inputs[7]); out=m2.outputs[2]
    L.new(out,p.inputs['Base Color'])
    if rough is None: L.new(im('Rough.jpg',1).outputs[0],p.inputs['Roughness'])
    else: p.inputs['Roughness'].default_value=rough
    if bump:
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=min(1,.6*bump); b.inputs['Distance'].default_value=.015*size/2
        if os.path.exists(DL+folder+'/Disp.jpg'): L.new(im('Disp.jpg',1).outputs[0],b.inputs['Height'])
        else: bw=N.new('ShaderNodeRGBToBW'); L.new(d.outputs[0],bw.inputs[0]); L.new(bw.outputs[0],b.inputs['Height'])
        L.new(b.outputs[0],p.inputs['Normal'])
    return m
def boxes(items,mats,name='boxes',bevel=0,parent=None):
    """many boxes in one mesh; items=(lo,hi,material index)"""
    v=[];f=[];mi=[]
    for it in items:
        lo,hi=it[0],it[1]; k=it[2] if len(it)>2 else 0; i=len(v); v+=[(x,y,z) for x in sorted((lo[0],hi[0])) for y in sorted((lo[1],hi[1])) for z in sorted((lo[2],hi[2]))]
        f+=[tuple(i+q for q in s) for s in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]; mi+=[k]*6
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.polygons.foreach_set('material_index',mi)
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    o=link(bpy.data.objects.new(name,me)); o.parent=parent
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2
    return o
def box(lo,hi,m,name='box',bevel=0,parent=None): return boxes([(lo,hi,0)],m,name,bevel,parent)
def mesh(name,v,f,m=None,smooth=True,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); 
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    o=link(bpy.data.objects.new(name,me)); o.parent=parent; return o
def lathe(prof,m,n=32,name='lathe',parent=None,cap=True):
    """prof = [(radius,z),...] spun round Z"""
    v=[(r*math.cos(2*math.pi*j/n),r*math.sin(2*math.pi*j/n),z) for r,z in prof for j in range(n)]
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]
    if cap: f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+j for j in range(n))]
    return mesh(name,v,f,m,True,parent)
def tube(pts,r,m,n=10,name='tube',parent=None):
    """r a number or list; round tube through points"""
    P=np.array(pts,float); R=np.full(len(P),r) if np.isscalar(r) else np.array(r); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    ref=np.array([.0,.0,1.]) if abs(t[0,2])<.9 else np.array([1.,0,0]); v=[]
    for p,d,q in zip(P,t,R):
        a=np.cross(d,ref); a/=np.linalg.norm(a)+1e-9; b=np.cross(d,a); ref=np.cross(a,d); v+=[p+q*(a*math.cos(k*2*math.pi/n)+b*math.sin(k*2*math.pi/n)) for k in range(n)]
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((len(P)-1)*n+j for j in range(n))]
    return mesh(name,v,f,m,True,parent)
_imp={}
def asset(n,part=None):
    """mesh objects of a Poly Haven model, loaded once per scene and hidden"""
    if not os.path.exists(f'{DL}{n}/{n}.gltf'): return []
    if n not in _imp or _imp[n][0]!=id(bpy.context.scene.collection) :
        b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{DL}{n}/{n}.gltf'); new=[o for o in bpy.data.objects if o not in b and o.type=='MESH']; bpy.context.view_layer.update(); L=[]
        for o in new: M=o.matrix_world.copy(); o.parent=None; o.matrix_world=M; L.append(o); o.hide_render=True
        _imp[n]=(id(bpy.context.scene.collection),L)
    L=_imp[n][1]; return L if part is None else [o for o in L if any(p in o.name for p in ([part] if isinstance(part,str) else part))]
def reset(): _imp.clear()
def put(n,at,turn=0,scale=1,part=None,parent=None,tilt=(0,0),centre=False,sx=None):
    """linked copy of an asset (or one part of it, centred on its own origin)"""
    e=empty(n,at,turn); e.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(turn)); e.scale=(scale,)*3 if sx is None else sx; e.parent=parent
    for o in asset(n,part):
        c=o.copy(); c.hide_render=False; link(c); c.parent=e
        if part or centre: c.location=(0,0,0 if part else c.location.z)
    return e
def scatter(name,objs,pts,parent=None):
    """pts=[(at,turn deg,scale,index)]; instanced through one shared mesh each"""
    for at,turn,s,i in pts:
        o=objs[i%len(objs)]; c=bpy.data.objects.new(name,o.data); link(c); c.location=at; c.rotation_euler=(o.rotation_euler.x,o.rotation_euler.y,math.radians(turn)); c.scale=[s*k for k in o.scale]; c.parent=parent
def joined(objs,name='j'):
    """one mesh out of several (world space)"""
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); return objs[0]
class Skinned:
    """A mesh moved by free rigid bones. key(frame, {bone:4x4}) sets where each bone has gone from rest."""
    def __init__(s,name,V,F,B,W,nb,col=None,mats=None,mi=None):
        arm=bpy.data.armatures.new(name+'Rig'); s.rig=link(bpy.data.objects.new(name,arm)); s.rig.hide_render=True; bpy.context.view_layer.objects.active=s.rig; bpy.ops.object.mode_set(mode='EDIT')
        for i in range(nb): e=arm.edit_bones.new(f'b{i}'); e.head=(0,0,0); e.tail=(0,.1,0)
        bpy.ops.object.mode_set(mode='OBJECT'); s.rest=[b.matrix_local.copy() for b in arm.bones]; s.inv=[m.inverted() for m in s.rest]
        s.ob=mesh(name+'Mesh',V,F,None,True,s.rig); me=s.ob.data
        for m in mats or []: me.materials.append(m)
        if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
        if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype(np.float32).ravel())
        B=np.asarray(B).reshape(len(V),-1); W=np.asarray(W,float).reshape(len(V),-1)
        for b in range(nb):
            g=s.ob.vertex_groups.new(name=f'b{b}'); w=np.where(B==b,W,0).sum(1); idx=np.nonzero(w>1e-3)[0]; q=np.round(w[idx],2)
            for u in np.unique(q): g.add(idx[q==u].tolist(),float(u),'REPLACE')
        m=s.ob.modifiers.new('Rig','ARMATURE'); m.object=s.rig
        for pb in s.rig.pose.bones: pb.rotation_mode='QUATERNION'
        s.nb=nb; s.last={}
    def key(s,f,M):
        for i,m in (M.items() if isinstance(M,dict) else enumerate(M)):
            b=s.inv[i]@Matrix(m)@s.rest[i]; pb=s.rig.pose.bones[i]; l,q,k=b.decompose()
            if i in s.last and s.last[i].dot(q)<0: q.negate()
            s.last[i]=q; pb.location=l; pb.rotation_quaternion=q; pb.scale=k; pb.keyframe_insert('location',frame=f); pb.keyframe_insert('rotation_quaternion',frame=f)
            if abs(k.x-1)+abs(k.y-1)+abs(k.z-1)>1e-3 or getattr(s,'sc',0): s.sc=1; pb.keyframe_insert('scale',frame=f)
def stage(res=(960,540),spp=24,hdri=None,strength=1.,sun=None,rot=0,clamp=6,grade=None):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links
    if hdri:
        i=bpy.data.images.load(DL+hdri+'.hdr'); a=np.empty(i.size[0]*i.size[1]*4,np.float32); i.pixels.foreach_get(a); np.clip(a,0,clamp,out=a); j=bpy.data.images.new('sky',*i.size,float_buffer=True); j.pixels.foreach_set(a); j.pack()
        e=N.new('ShaderNodeTexEnvironment'); e.image=j; mp=N.new('ShaderNodeMapping'); c=N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2]=math.radians(rot); L.new(c.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); 
        out=e.outputs[0]
        if grade:   # warm near the horizon, cool overhead
            s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=-.05; r.inputs[2].default_value=.5; L.new(s.outputs[2],r.inputs[0]); g=N.new('ShaderNodeMix'); g.data_type='RGBA'; L.new(r.outputs[0],g.inputs[0]); g.inputs[6].default_value=(*grade[0],1); g.inputs[7].default_value=(*grade[1],1); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; q.clamp_result=False; L.new(out,q.inputs[6]); L.new(g.outputs[2],q.inputs[7]); out=q.outputs[2]
        L.new(out,N['Background'].inputs[0])
    else: N['Background'].inputs[0].default_value=(.6,.66,.72,1)
    N['Background'].inputs[1].default_value=strength
    if sun:
        d,en,col=sun; s=bpy.data.lights.new('Sun','SUN'); s.energy=en; s.color=col; s.angle=math.radians(1.2); o=link(bpy.data.objects.new('Sun',s)); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=res; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.04; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'
    cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=max(12,cy.transparent_max_bounces if cy.transparent_max_bounces>=80 else 0); cy.sample_clamp_indirect=4; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=False
    v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; r.image_settings.file_format='PNG'; r.use_persistent_data=True; return sc
def camera(at,look,lens=40,fstop=None,focus=None):
    sc=bpy.context.scene; c=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',c)); sc.camera=o; o.location=at; o.rotation_euler=(Vector(look)-Vector(at)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.sensor_width=36
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(look)-Vector(at)).length
    return o
def shoot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
def fresh():
    import addon_utils; bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); reset(); return bpy.context.scene
