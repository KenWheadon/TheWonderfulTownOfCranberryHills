"""Far too many tortilla chips: a jet that flies, bounces and slides in the bowl, and a rising sea of them."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, bowl as B
def chip_mat():
    m=bpy.data.materials.get('Chip')
    if m: return m
    m=base.mat('Chip',(.70,.22,.02),.7,Specular_IOR_Level=.25,Subsurface_Weight=.12); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); oi=N.new('ShaderNodeObjectInfo'); ad=N.new('ShaderNodeVectorMath'); ad.operation='ADD'; L.new(c.outputs['Object'],ad.inputs[0]); L.new(oi.outputs['Random'],ad.inputs[1])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=34; n.inputs['Detail'].default_value=5; n.inputs['Roughness'].default_value=.7; L.new(ad.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(.80,.30,.022,1); e[1].position=.60; e[1].color=(.68,.105,.004,1); k=r.color_ramp.elements.new(.74); k.color=(.40,.045,.008,1)
    h=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.75; mr.inputs[4].default_value=1.2; L.new(oi.outputs['Random'],mr.inputs[0]); L.new(mr.outputs[0],h.inputs['Value']); L.new(r.outputs[0],h.inputs['Color']); L.new(h.outputs[0],p.inputs['Base Color']); return m
def chip_mesh(seed=0,size=.17):
    """a rounded triangle, curled like a real one"""
    rg=random.Random(seed); n=7; V=[];F=[];idx={}; A=[Vector((math.cos(a),math.sin(a),0))*size*.60 for a in(math.pi/2,math.pi/2+2.0944,math.pi/2+4.18879)]; bx,by=rg.uniform(.8,1.6),rg.uniform(-.3,1.)
    for i in range(n+1):
        for j in range(n+1-i):
            a,b=i/n,j/n; c=1-a-b; p=A[0]*a+A[1]*b+A[2]*c; mx=max(a,b,c); p=p*(1-.16*max(0,(mx-.78)/.22)**1.5); u=p/size; p.z=size*(.13*(bx*u.x*u.x+by*u.y*u.y)+.05*noise.noise(Vector((u.x*4+seed*3,u.y*4,seed)))); idx[i,j]=len(V); V.append(tuple(p))
    for i in range(n):
        for j in range(n-i):
            F.append((idx[i,j],idx[i+1,j],idx[i,j+1]))
            if j<n-i-1: F.append((idx[i+1,j],idx[i+1,j+1],idx[i,j+1]))
    me=bpy.data.meshes.new(f'chip{seed}'); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(chip_mat()); return me
def variants(size=.17):
    c=bpy.data.collections.get('chips%g'%size)
    if c: return c
    c=bpy.data.collections.new('chips%g'%size)
    for s in range(4): c.objects.link(bpy.data.objects.new(f'chipv{s}',chip_mesh(s,size)))
    return c
def scatter(name,P,rot,sc,spin=None,size=.17):
    """points P carry chips; rot = euler, spin = euler per second"""
    n=len(P); me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(P).tolist(),[],[]); o=base.link(bpy.data.objects.new(name,me))
    for nm,v,ty in(('rot',rot,'FLOAT_VECTOR'),('spin',spin if spin is not None else np.zeros((n,3)),'FLOAT_VECTOR'),('sc',sc,'FLOAT')): a=me.attributes.new(nm,ty,'POINT'); a.data.foreach_set('vector' if ty!='FLOAT' else 'value',np.asarray(v,np.float32).ravel())
    g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N,L=g.nodes,g.links; i=N.new('NodeGroupInput'); q=N.new('NodeGroupOutput'); io=N.new('GeometryNodeInstanceOnPoints'); ci=N.new('GeometryNodeCollectionInfo'); ci.inputs[0].default_value=variants(size); ci.inputs[1].default_value=True; ci.inputs[2].default_value=True
    def att(nm,ty): a=N.new('GeometryNodeInputNamedAttribute'); a.data_type=ty; a.inputs[0].default_value=nm; return [s for s in a.outputs if s.enabled and s.name=='Attribute'][0]
    tm=N.new('GeometryNodeInputSceneTime'); m=N.new('ShaderNodeVectorMath'); m.operation='SCALE'; L.new(att('spin','FLOAT_VECTOR'),m.inputs[0]); L.new(tm.outputs['Seconds'],m.inputs['Scale']); ad=N.new('ShaderNodeVectorMath'); ad.operation='ADD'; L.new(att('rot','FLOAT_VECTOR'),ad.inputs[0]); L.new(m.outputs[0],ad.inputs[1]); er=N.new('FunctionNodeEulerToRotation'); L.new(ad.outputs[0],er.inputs[0])
    L.new(i.outputs[0],io.inputs['Points']); L.new(ci.outputs[0],io.inputs['Instance']); io.inputs['Pick Instance'].default_value=True; L.new(er.outputs[0],io.inputs['Rotation']); L.new(att('sc','FLOAT'),io.inputs['Scale']); L.new(io.outputs[0],q.inputs[0]); md=o.modifiers.new('gn','NODES'); md.node_group=g; return o
def keys(o,fr,fn):
    import street as ST
    if len(fr)==1: o.data.vertices.foreach_set('co',np.asarray(fn(fr[0]),np.float32).ravel()); return
    ST.baked(o,fr,fn)
def rad(z):
    """radius of the bowl at height z"""
    z=np.asarray(z,float); a=np.arccos(np.clip(1-z/B.RA,-1,1)); return np.where(z<B.Z1,B.R0+B.RA*np.sin(np.minimum(a,B.AM)),B.R1+(z-B.Z1)/math.tan(B.AM))
def sea(fr,level,fps=24,n=26000,seed=2,rmax=None,size=.17):
    """level(t) -> height. The surface heaves a little"""
    rg=np.random.default_rng(seed); lv=[level((f-1)/fps) for f in fr]; R=rmax or float(rad(max(lv)))+.1; r=np.sqrt(rg.random(n))*R; a=rg.random(n)*2*math.pi; x,y=r*np.cos(a),r*np.sin(a); up=rg.random(n)*.10; rot=np.stack([rg.normal(0,.40,n),rg.normal(0,.40,n),rg.random(n)*6.28],1)
    def pos(f): t=(f-1)/fps; L=level(t); return np.stack([x,y,L+up+.07*np.sin(x*1.3+t*1.7)*np.cos(y*1.1-t*1.3)+.10*np.exp(-((r-R)/.8)**2)],1)
    o=scatter('sea',pos(fr[0]),rot,rg.uniform(.8,1.35,n),None,size); keys(o,fr,pos)
    # an orange floor just under them so no gap shows
    ng=60; g=[(float(rad(0) if 0 else 1)*R*k/ng*math.cos(j*2*math.pi/96),R*k/ng*math.sin(j*2*math.pi/96)) for k in range(1,ng+1) for j in range(96)]; G=np.array(g); F=[(k*96+j,(k+1)*96+j,(k+1)*96+(j+1)%96,k*96+(j+1)%96) for k in range(ng-1) for j in range(96)]+[tuple(range(96))]
    def gp(f): t=(f-1)/fps; L=level(t); return np.column_stack([G,L-.02+.07*np.sin(G[:,0]*1.3+t*1.7)*np.cos(G[:,1]*1.1-t*1.3)])
    b=base.mesh('seabed',gp(fr[0]),F,base.mat('Crumbs',(.42,.10,.012),.9)); keys(b,fr,gp); return o
def jet(fr,emit,n,fps=24,t0=0.,t1=9.,level=lambda t:-9,seed=1,spread=1.6,size=.17,sc=(.8,1.3),pre=0.,collide=True,g=-9.8,drag=.35,box=(.10,.10,.10)):
    """emit(t) -> (origin, velocity) in the world; n chips leave between t0 and t1"""
    rg=np.random.default_rng(seed); born=np.sort(rg.uniform(t0,t1,n)); P=np.zeros((n,3)); P[:,2]=-60; U=np.zeros((n,3)); live=np.zeros(n,bool); dt=1/48; t=min(t0,(fr[0]-1)/fps)-1e-6; rec={}; want={f:(f-1)/fps for f in fr}; todo=sorted(want.items(),key=lambda q:q[1]); jit=rg.normal(0,1,(n,3)); oj=rg.normal(0,1,(n,3))*np.array(box)
    while todo:
        while todo and todo[0][1]<=t+1e-4: rec[todo[0][0]]=P.copy(); todo.pop(0)
        if not todo: break
        t+=dt; new=np.nonzero(~live&(born<=t))[0]
        for i in new: o,v=emit(born[i]); P[i]=np.array(o)+oj[i]+(t-born[i])*np.array(v); U[i]=np.array(v)+jit[i]*spread
        live[new]=True; k=live; U[k,2]+=g*dt; U[k]*=1-drag*dt; P[k]+=U[k]*dt
        if collide:
            r=np.hypot(P[:,0],P[:,1])+1e-9; z=P[:,2]; e=np.stack([P[:,0]/r,P[:,1]/r],1)
            fl=k&(z<.05)&(r<B.R0); P[fl,2]=.05; U[fl,2]=np.abs(U[fl,2])*.25; U[fl,:2]*=.9
            dr,dz=r-B.R0,z-B.RA; D=np.hypot(dr,dz); c=k&(dr>0)&(z<B.Z1)&(D>B.RA-.05); q=(B.RA-.05)/np.maximum(D,1e-6)
            nr,nz=-dr/np.maximum(D,1e-6),-dz/np.maximum(D,1e-6)
            s=k&(z>=B.Z1)&(z<B.ZR+.6)&(r>B.R1+(z-B.Z1)/math.tan(B.AM)-.05)&(r<B.RIM+.5); nr=np.where(s,-math.sin(B.AM),nr); nz=np.where(s,math.cos(B.AM),nz); h=c|s
            newr=np.where(c,B.R0+dr*q,np.where(s,B.R1+(z-B.Z1)/math.tan(B.AM)-.05,r)); newz=np.where(c,B.RA+dz*q,z); P[h,0]=(e[:,0]*newr)[h]; P[h,1]=(e[:,1]*newr)[h]; P[h,2]=newz[h]
            N=np.stack([e[:,0]*nr,e[:,1]*nr,nz],1); vn=(U*N).sum(1); fix=h&(vn<0); U[fix]-=(1.25*vn[:,None]*N)[fix]; U[h]*=.985
            lv=level(t); u=k&(z<lv+.05); P[u,2]=lv+.05; U[u]=0
    o=scatter('jet',rec[fr[0]],rg.uniform(-3,3,(n,3)),rg.uniform(*sc,n),rg.normal(0,5,(n,3)),size); keys(o,fr,lambda f:rec[f]); return o
