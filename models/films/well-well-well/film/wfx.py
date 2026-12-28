"""Water, dust, flying bags and chips."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, street as ST, wpig as W
from base import mat, link, mesh
V=Vector; pi=math.pi
def coll(name,meshes):
    c=bpy.data.collections.get(name)
    if c: return c
    c=bpy.data.collections.new(name)
    for i,m in enumerate(meshes): c.objects.link(bpy.data.objects.new(f'{name}{i}',m))
    return c
def swarm(name,c,fr,rec,rot,sc,spin):
    """rec[f] = n points; every point carries one thing out of the collection"""
    n=len(rot); me=bpy.data.meshes.new(name); me.from_pydata(rec[fr[0]].tolist(),[],[]); o=link(bpy.data.objects.new(name,me))
    for nm,v,ty in(('rot',rot,'FLOAT_VECTOR'),('spin',spin,'FLOAT_VECTOR'),('sc',sc,'FLOAT')): a=me.attributes.new(nm,ty,'POINT'); a.data.foreach_set('vector' if ty!='FLOAT' else 'value',np.asarray(v,np.float32).ravel())
    g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N,L=g.nodes,g.links; i=N.new('NodeGroupInput'); q=N.new('NodeGroupOutput'); io=N.new('GeometryNodeInstanceOnPoints'); ci=N.new('GeometryNodeCollectionInfo'); ci.inputs[0].default_value=c; ci.inputs[1].default_value=True; ci.inputs[2].default_value=True
    def att(nm,ty): a=N.new('GeometryNodeInputNamedAttribute'); a.data_type=ty; a.inputs[0].default_value=nm; return [s for s in a.outputs if s.enabled and s.name=='Attribute'][0]
    tm=N.new('GeometryNodeInputSceneTime'); m=N.new('ShaderNodeVectorMath'); m.operation='SCALE'; L.new(att('spin','FLOAT_VECTOR'),m.inputs[0]); L.new(tm.outputs['Seconds'],m.inputs['Scale']); ad=N.new('ShaderNodeVectorMath'); ad.operation='ADD'; L.new(att('rot','FLOAT_VECTOR'),ad.inputs[0]); L.new(m.outputs[0],ad.inputs[1]); er=N.new('FunctionNodeEulerToRotation'); L.new(ad.outputs[0],er.inputs[0])
    L.new(i.outputs[0],io.inputs['Points']); L.new(ci.outputs[0],io.inputs['Instance']); io.inputs['Pick Instance'].default_value=True; L.new(er.outputs[0],io.inputs['Rotation']); L.new(att('sc','FLOAT'),io.inputs['Scale']); L.new(io.outputs[0],q.inputs[0]); o.modifiers.new('gn','NODES').node_group=g
    if len(fr)>1: ST.baked(o,fr,lambda f:rec[f])
    return o
def fly(fr,n,emit,t0,t1,seed=1,g=-9.8,drag=.4,spread=.6,floor=None,fps=24,jit=.05,hold=.5,loop=False):
    """emit(born)->(origin, velocity). Returns the points per picture"""
    rg=np.random.default_rng(seed); born=np.sort(rg.uniform(t0,t1,n)); O=np.zeros((n,3)); U=np.zeros((n,3)); J=rg.normal(0,1,(n,3))
    for i,b in enumerate(born): o,v=emit(b,rg); O[i]=np.array(o)+rg.normal(0,jit,3); U[i]=np.array(v)+J[i]*spread
    rec={}
    for f in fr:
        t=(f-1)/fps; a=t-born; live=a>=0; a=np.maximum(a,0)[:,None]; k=(1-np.exp(-drag*a))/drag; G=np.array([0,0,g]); P=O+U*k+G*(a-k)/drag; P[~live,2]=-60
        if floor is not None:
            hit=live&(P[:,2]<floor); P[hit,2]=floor-.0
            if floor<=.0+1e-9: pass
        rec[f]=P
    return rec
def ball(r,m,sub=2):
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=r); me=bpy.data.meshes.new('ball'); b.to_mesh(me); b.free(); me.materials.append(m); me.shade_smooth(); return me
def water_mat():
    m=bpy.data.materials.get('Water')
    if m: return m
    m=mat('Water',(.80,.90,.95),.12,Specular_IOR_Level=.6,Coat_Weight=.5); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.22); L.new(c.outputs['Position'],mp.inputs[0]); d=mp.inputs['Location'].driver_add('default_value',2).driver; d.expression='-frame*0.075'
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=6; n.inputs['Roughness'].default_value=.65; L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.20,.42,.52,1); e[1].position=.60; e[1].color=(.90,.95,.97,1); L.new(r.outputs[0],p.inputs['Base Color']); a=N.new('ShaderNodeMapRange'); a.inputs[1].default_value=.33; a.inputs[2].default_value=.50; a.inputs[3].default_value=.45; a.inputs[4].default_value=.97; L.new(n.outputs[0],a.inputs[0]); L.new(a.outputs[0],p.inputs['Alpha']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.06; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def drop_mat():
    m=bpy.data.materials.get('Drop'); return m or mat('Drop',(.82,.91,.95),.08,Specular_IOR_Level=.8,Coat_Weight=.6,Alpha=.55)
def column(fr,H,rad=.34,fps=24,at=(0,0,.72)):
    """a solid roaring jet; H(t) = height in metres"""
    nz_,na=64,40; A=np.arange(na)/na*2*pi
    def co(f):
        t=(f-1)/fps; h=max(.001,H(t)); u=np.linspace(0,1,nz_); P=np.zeros((nz_,na,3))
        for i,x in enumerate(u):
            z=x*h; r=rad*(.92+.20*x+.55*max(0,x-.80)/.2*min(1,h/2)*(1-max(0,(x-.93)/.07)**2*.95)); r*=min(1,h*4); s=z*1.6-t*13
            w=np.array([noise.noise(V((math.cos(a)*1.3,math.sin(a)*1.3,s))) + .6*noise.noise(V((math.cos(a)*3,math.sin(a)*3,s*2+7))) for a in A]); q=r*(1+.26*w*(.4+x)); P[i,:,0]=q*np.cos(A)+.05*x*math.sin(t*9+z); P[i,:,1]=q*np.sin(A)+.05*x*math.cos(t*7+z*1.2); P[i,:,2]=z+.12*w*x
        return P.reshape(-1,3)+np.array(at)
    o=mesh('column',co(fr[0]),[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nz_-1) for j in range(na)]+[tuple((nz_-1)*na+j for j in range(na))],water_mat())
    if len(fr)>1: ST.baked(o,fr,co)
    return o
def spray(fr,n,H,t0,t1,seed=3,size=.03,out=1.7,fps=24):
    """drops thrown off the top of the jet, raining back down"""
    def emit(b,rg): h=max(.05,H(b)); a=rg.uniform(0,2*pi); s=out*rg.uniform(.2,1.)**.6*min(1,.4+h/3); z=.75+h*rg.uniform(.55,1.); return (.25*math.cos(a),.25*math.sin(a),z),(s*math.cos(a),s*math.sin(a),rg.uniform(.5,3.2))
    rec=fly(fr,n,emit,t0,t1,seed,spread=.35); rg=np.random.default_rng(seed); 
    for f in fr: P=rec[f]; P[P[:,2]<-.1,2]=-60
    return swarm('spray%d'%seed,coll('drops',[ball(size,drop_mat()),ball(size*.6,drop_mat()),ball(size*.35,drop_mat())]),fr,rec,rg.uniform(0,6,(n,3)),rg.uniform(.4,1.,n),np.zeros((n,3)))
def crumbs(fr,n,emit,t0,t1,seed=5,size=.012,g=-5.,drag=1.8,spread=.35):
    """orange dust"""
    m=bpy.data.materials.get('Dust') or mat('Dust',(.88,.27,.02),.9); rec=fly(fr,n,emit,t0,t1,seed,g=g,drag=drag,spread=spread,jit=.015); rg=np.random.default_rng(seed); return swarm('dust%d'%seed,coll('dusts%g'%size,[ball(size,m,1),ball(size*.5,m,1),ball(size*.3,m,1)]),fr,rec,rg.uniform(0,6,(n,3)),rg.uniform(.3,1.,n),np.zeros((n,3)))
def puff_mat():
    m=bpy.data.materials.get('PuffCloud')
    if m: return m
    m=mat('PuffCloud',(.92,.36,.06),1.,Specular_IOR_Level=0); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.05; r.inputs[2].default_value=.85; r.inputs[3].default_value=.10; r.inputs[4].default_value=0; L.new(lw.outputs['Facing'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Alpha']); return m
def clouds(fr,puffs,fps=24):
    """puffs: (origin, velocity, born, size, life)"""
    from film import put
    me=ball(1,puff_mat(),3)
    for o_,v,b,s,life in puffs:
        o=link(bpy.data.objects.new('cloud',me)); o.visible_shadow=False
        for f in fr: a=(f-1)/fps-b; k=a/life; on=0<=k<1; p=V(o_)+V(v)*(1-math.exp(-2.5*max(a,0)))/2.5; put(o,f,Matrix.Translation(p),s*(.25+1.*max(0,k)**.5)*(1 if k<.5 else 1-(k-.5)*2*.999) if on else 0.)
def bags(fr,L,fps=24):
    """L: list of path functions t -> (Matrix or None)"""
    from film import put
    me=[W.bag_mesh(True),W.bag_mesh(False)]
    for i,fn in enumerate(L):
        o=link(bpy.data.objects.new('fbag',me[i%2]))
        for f in fr: M=fn((f-1)/fps); put(o,f,M or Matrix(),1. if M else 0.)
def toss(o,v,b,rot,spin,g=-9.8,drag=.5,floor=.06,lie=None):
    """flight of one bag from o with velocity v at time b; it stays where it lands"""
    o,v=V(o),V(v); G=V((0,0,g))
    def at(a): k=(1-math.exp(-drag*a))/drag; return o+v*k+G*((a-k)/drag)
    a=0.; 
    while at(a).z>floor and a<12: a+=.02
    A=a
    def fn(t):
        a=t-b
        if a<0: return None
        q=min(a,A); p=at(q); p.z=max(p.z,floor); r=[x+y*q for x,y in zip(rot,spin)]
        if a>=A: r=[pi/2*.92,0,r[2]]
        return Matrix.Translation(p)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Y')
    return fn
