"""Customers' hands that pick nuggets up, and the chosen nugget: dipped head first, bitten, still talking."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
from people import link, mat
import nug as N_
V=Vector; pi=math.pi
REACH,IN=.118,.046        # from the wrist to what the fingertips hold: along the fingers, into the palm
def pinch(p,d,n,grip=30,**k):
    """hand target whose fingertips meet at p. d: along the fingers, n: the way the palm faces"""
    d=V(d).normalized(); n=V(n); n=(n-d*n.dot(d)).normalized(); return dict(at=V(p)-d*REACH-n*IN,dir=d,palm=n,grip=grip,**k)
def frame(p,up,front):
    """matrix of the chosen one: p the bottom of the body, up along it, front the way the face looks"""
    z=V(up).normalized(); y=-V(front); y=(y-z*y.dot(z)).normalized(); x=y.cross(z); m=Matrix((x,y,z)).transposed().to_4x4(); m.translation=V(p); return m
def cap(n,lo=.0392):
    """a coat of honey mustard over the top of the head, with drips; r grows a little outside the crust"""
    me=n.o.data; k=len(me.vertices); C=np.empty(k*3); me.vertices.foreach_get('co',C); C=C.reshape(-1,3); th=np.arctan2(C[:,0],-C[:,1]); edge=lo+.0022*np.sin(th*3+1)+.0014*np.sin(th*7)-.012*np.maximum(0,np.sin(th*2.5+2.2))**6*(np.abs(th)>.9); ok=C[:,2]>edge
    P=[];ix={};F=[]
    for f in me.polygons:
        if f.material_index==0 and all(ok[v] for v in f.vertices):
            for v in f.vertices:
                if v not in ix: ix[v]=len(P); q=V(C[v]); c=V((0,0,.032)); e=min(1,(C[v][2]-edge[v])/.004); P.append(tuple(q+(q-c).normalized()*(.0011+.0019*e**.5+.0006*noise.noise(q*140))))
            F.append(tuple(ix[v] for v in f.vertices))
    m=mat('MustardCoat',(.98,.70,.02),.35,Coat_Weight=.35,emit=.12); w=bpy.data.meshes.new('coat'); w.from_pydata(P,[],F); w.materials.append(m); w.shade_smooth(); o=link(bpy.data.objects.new('coat',w)); o.parent=n.root; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.0022; s.offset=-1; return o
def bite(n,objs,at=(.013,-.004,.0665),r=.0275):
    """a cutter that takes the top off, with tooth marks; returns it so that it can be moved in"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); c=bpy.context.object; c.name='bite'; m=mat('Chicken',(.86,.70,.50),.65,Coat_Weight=.15); m.use_nodes=True; t=m.node_tree; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.0009; x=t.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=420; g=t.nodes.new('ShaderNodeTexCoord'); t.links.new(g.outputs['Object'],x.inputs[0]); t.links.new(x.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    c.data.materials.append(m); P=np.empty(len(c.data.vertices)*3); c.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); a=np.arctan2(P[:,1],P[:,0]); k=r*(1+.045*np.abs(np.sin(a*5))+.03*np.array([noise.noise(V(p)*4) for p in P])); c.data.vertices.foreach_set('co',(P*k[:,None]).astype(np.float32).ravel()); c.parent=n.root; c.location=at; c.hide_render=True; c.display_type='WIRE'
    for o in objs: q=o.modifiers.new('bite','BOOLEAN'); q.operation='DIFFERENCE'; q.object=c; q.solver='EXACT'; q.material_mode='TRANSFER'
    return c
def crumbs(p,t0,frames,T,key,n=16):
    r=random.Random(5); m=N_.nugskin()
    for i in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o=bpy.context.object; o.name='crumb'; o.data.materials.append(m); s=[r.uniform(.0008,.0028) for _ in range(3)]; v=V((r.gauss(0,.22),r.gauss(0,.22),r.uniform(.1,.7)))
        for f in frames: u=T(f)-t0; q=V(p)+v*max(0,u)+V((0,0,-4.9*max(0,u)**2)) if u>=0 else V((0,0,-9)); key(o,Matrix.Translation(q)@Matrix.Rotation(u*8,4,'X')@Matrix.Diagonal((*s,1)),f)
