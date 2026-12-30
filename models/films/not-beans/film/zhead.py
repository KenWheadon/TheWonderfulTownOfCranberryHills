"""zhead.py: turns the Poly Haven horse bust (CC0) into the zebra's head once: even on both sides, a mouth that opens, stripes, and stores it in zhead.npz"""
import bpy, numpy as np, math, os
from mathutils import Matrix, Vector as V
H=os.path.dirname(os.path.abspath(__file__))
# the mouth: a slightly climbing line seen from the side.  y = depth (nose at -.22), z = height
MZ=lambda y:.2685+(y+.222)*.30
def ev(o): e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); return bpy.data.meshes.new_from_object(e)
def build():
    import bmesh; from scipy.sparse import csr_matrix
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=os.path.expanduser('~/w/dl/horse_head/horse_head.gltf')); g=[o for o in bpy.data.objects if o.type=='MESH'][0]; me=g.data; me.transform(g.matrix_world); g.parent=None; g.matrix_world=Matrix()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); geo=lambda:bm.verts[:]+bm.edges[:]+bm.faces[:]
    bmesh.ops.bisect_plane(bm,geom=geo(),plane_co=(0,0,0),plane_no=(1,0,0),clear_inner=True); bmesh.ops.bisect_plane(bm,geom=geo(),plane_co=(0,0,.165),plane_no=(0,0,1),clear_inner=True); bmesh.ops.mirror(bm,geom=geo(),axis='X',merge_dist=2e-4); bmesh.ops.holes_fill(bm,edges=bm.edges,sides=0); bm.to_mesh(me)
    m=g.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.0017; a=ev(g); a.name='A'; o=bpy.data.objects.new('A',a); sc.collection.objects.link(o)
    # the slit and the hollow behind it
    P=[];n=24; Y=np.linspace(-.24,-.168,n)
    for y in Y: P+=[(-.06,y,MZ(y)-.0024),(.06,y,MZ(y)-.0024),(.06,y,MZ(y)+.0024),(-.06,y,MZ(y)+.0024)]
    F=[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n-1) for j in range(4)]+[(3,2,1,0),(n*4-4,n*4-3,n*4-2,n*4-1)]; sm=bpy.data.meshes.new('slit'); sm.from_pydata(P,[],F); B=bmesh.new(); B.from_mesh(sm); bmesh.ops.recalc_face_normals(B,faces=B.faces); B.to_mesh(sm); s=bpy.data.objects.new('slit',sm); sc.collection.objects.link(s)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20); c=bpy.context.object; yc=-.186; c.matrix_world=Matrix.Translation((0,yc,MZ(yc)))@Matrix.Rotation(math.atan(.30),4,'X')@Matrix.Diagonal((.0150,.0275,.0080,1))
    for k in(s,c):
        for p in k.data.polygons: p.flip() if False else None
        b=o.modifiers.new('b','BOOLEAN'); b.object=k; b.operation='DIFFERENCE'; b.solver='EXACT'; b.use_self=False
    M=ev(o); M.calc_loop_triangles(); v=np.array([q.co for q in M.vertices]); f=np.array([t.vertices for t in M.loop_triangles]); print('raw',v.shape,f.shape)
    # keep the mouth fine, thin out the rest
    q=bpy.data.objects.new('q',M); sc.collection.objects.link(q); g_=q.vertex_groups.new(name='w'); w=np.clip((np.array([-.150])-v[:,1])/.02,0,1)
    for x in range(0,11): i=np.nonzero(np.round(w*10)==x)[0].tolist(); g_.add(i,1-x/10*.72,'REPLACE')
    d=q.modifiers.new('d','DECIMATE'); d.ratio=.42; d.vertex_group='w'; M=ev(q); M.calc_loop_triangles(); v=np.array([k.co for k in M.vertices]); f=np.array([t.vertices for t in M.loop_triangles]); print('thin',v.shape,f.shape)
    np.savez(H+'/zhead.npz',v=v,f=f)
if __name__=='__main__': build()
