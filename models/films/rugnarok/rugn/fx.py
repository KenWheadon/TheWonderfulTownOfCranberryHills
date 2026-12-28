"""Dust, flying concrete, glints, the golden thread, falling rugs, diamond skin."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, levi as LV, street as ST
from base import link, mat
from motion import smooth
V=Vector; FPS=24
def _k(o,f,*ps): [o.keyframe_insert(p,frame=f) for p in ps]
def dust_mat():
    m=bpy.data.materials.get('Dust')
    if m: return m
    m=bpy.data.materials.new('Dust'); m.use_nodes=True; m['nofog']=1; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.60,.40,.26,1); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.80,.46,.25,1); e.inputs[1].default_value=.22; a=N.new('ShaderNodeAddShader'); L.new(d.outputs[0],a.inputs[0]); L.new(e.outputs[0],a.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(tr.outputs[0],x.inputs[1]); L.new(a.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; oi=N.new('ShaderNodeObjectInfo'); c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=4; L.new(c.outputs['Object'],n.inputs[0])
    def M(op,*q):
        y=N.new('ShaderNodeMath'); y.operation=op; y.use_clamp=op=='MULTIPLY_ADD'
        for k,v in enumerate(q): L.new(v,y.inputs[k]) if hasattr(v,'links') else setattr(y.inputs[k],'default_value',v)
        return y.outputs[0]
    f=M('POWER',M('SUBTRACT',1.,w.outputs['Facing']),1.6); g=M('MULTIPLY_ADD',n.outputs[0],2.4,-.75); L.new(M('MULTIPLY',M('MULTIPLY',f,g),oi.outputs['Alpha']),x.inputs[0]); return m
def dust(at,t0,fr,size=2.,n=9,life=2.6,up=1.2,seed=0,spread=1.,alpha=.8):
    """a rolling cloud: soft see-through balls that grow, drift and fade"""
    me=bpy.data.meshes.get('dustball')
    if not me:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; me=o.data; me.name='dustball'
        for v in me.vertices: v.co*=1+.30*noise.noise(v.co*1.6)+.12*noise.noise(v.co*4)
        me.materials.append(dust_mat()); me.shade_smooth(); bpy.data.objects.remove(o)
    r=random.Random(seed+int(t0*100)); at=V(at)
    for i in range(n):
        a=6.283*i/n+r.uniform(-.3,.3); sp=r.uniform(.5,1.2)*spread*size; o=link(bpy.data.objects.new('dust',me)); o.visible_shadow=False; o.visible_diffuse=o.visible_glossy=False; ph=[r.uniform(0,6.3) for _ in range(3)]; s0=r.uniform(.45,.8)*size; u0=r.uniform(.2,1.)*up
        for f in fr:
            t=(f-1)/FPS-t0; on=0<=t<life; k=1-math.exp(-max(t,0)*3.2); o.hide_render=not on; o.location=at+V((math.cos(a)*sp*k,math.sin(a)*sp*k,s0*.45+u0*k*size*.6)); o.scale=(s0*(.25+.95*k+.12*max(t,0)),)*3; o.rotation_euler=(ph[0]+t*.3,ph[1],ph[2]+t*.2); o.color=(1,1,1,alpha*max(0,1-max(0,t)/life)**1.3); _k(o,f,'hide_render','location','scale','rotation_euler','color')
def chunks(L,fr,seed=0):
    """flying pieces: L=[(start,velocity,size,t0)], bouncing once on the road"""
    r=random.Random(seed); m=bpy.data.materials.get('Rubble') or base.texmat('Rubble','brushed_concrete',2.2,(1.1,1.0,.9))
    for p,v,s,t0 in L:
        d=[s*r.uniform(.5,1.3),s*r.uniform(.5,1.),s*r.uniform(.3,.7)]; o=base.mesh('chunk',[(d[0]*(1 if c&1 else -1)*r.uniform(.7,1.1),d[1]*(1 if c&2 else -1)*r.uniform(.7,1.1),d[2]*(1 if c&4 else -1)) for c in range(8)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,False); ax=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); w=r.uniform(2,7); p,v=V(p),V(v); o.rotation_mode='AXIS_ANGLE'
        tl=(v.z+math.sqrt(max(0,v.z**2+19.6*max(0,p.z-s*.5))))/9.8; q=p+v*tl; q.z=s*.4
        for f in fr:
            t=(f-1)/FPS-t0; o.hide_render=t<0; t=max(t,0)
            if t<tl: x=p+v*t+V((0,0,-4.9*t*t)); an=w*t
            else: u=min(t-tl,.45); x=q+V((v.x*.25*u,v.y*.25*u,max(0,2.2*u-4.9*u*u))); an=w*tl+w*.4*u
            o.location=x; o.rotation_axis_angle=(an,*ax); _k(o,f,'hide_render','location','rotation_axis_angle')
def shower(at,t0,n,seed=0,r=5.,size=(.1,.5),v=6.,up=5.):
    R=random.Random(seed); at=V(at); return [(at+V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.5,.5)))*r*.35,V((R.gauss(0,v*.5),R.gauss(0,v*.5),R.uniform(-.2,1)*up)),R.uniform(*size)*(R.random()**.5),t0+R.uniform(0,.15)) for _ in range(n)]
def glow(name,col,power):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,.4,emit=power); m['nofog']=1; m.cycles.emission_sampling='NONE'; return m
def path_tube(name,fn,fr,r,m,n=60,j=6):
    """a tube along fn(t)->points, rebuilt every frame"""
    def co(f):
        t=(f-1)/FPS; Q=np.asarray([tuple(p) for p in fn(t)],float); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; C,T,N,B=LV.frames(Q,np.linspace(0,seg[-1],n),(.3,.2,1)); a=np.arange(j)/j*2*math.pi; R=r(t) if callable(r) else r; return (C[:,None]+(N[:,None]*np.cos(a)[None,:,None]+B[:,None]*np.sin(a)[None,:,None])*R).reshape(-1,3)
    o=base.mesh(name,co(fr[0]),[(i*j+k,i*j+(k+1)%j,(i+1)*j+(k+1)%j,(i+1)*j+k) for i in range(n-1) for k in range(j)],m); ST.baked(o,fr,co); return o
class Flock:
    """many loose rugs in one mesh. fn(i,t,P)->(n,3) places the flat rug P (x along, y across, z 0) of rug i"""
    U,W=12,7
    def __init__(s,n,size=(3.2,2.0),seed=1):
        r=random.Random(seed); s.n=n; s.F=[];s.UV=[];s.MI=[]; x=np.linspace(-.5,.5,s.U+1); y=np.linspace(-.5,.5,s.W+1); s.P=[]; s.rnd=np.random.default_rng(seed).random((n,12))
        for i in range(n):
            k=r.uniform(.8,1.2); X,Y=np.meshgrid(x*size[0]*k,y*size[1]*k,indexing='ij'); P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); T=[]
            for e in(-1,1):
                for z in range(18): yy=((z+.5)/18-.5)*size[1]*k; xx=e*size[0]*k/2; T+=[(xx,yy-.028*k,0),(xx,yy+.028*k,0),(xx+e*.16*size[0]/3.2,yy,0)]
            b=i*(len(P)+len(T)); q=lambda a,c:b+a*(s.W+1)+c; s.F+=[(q(a,c),q(a+1,c),q(a+1,c+1),q(a,c+1)) for a in range(s.U) for c in range(s.W)]; s.MI+=[r.randrange(4)]*(s.U*s.W); s.UV+=[(a/s.U,c/s.W) for a in range(s.U+1) for c in range(s.W+1)]+[(0,0)]*len(T); g=b+len(P); s.F+=[(g+3*z,g+3*z+1,g+3*z+2) for z in range(len(T)//3)]; s.MI+=[4]*(len(T)//3); s.P.append(np.vstack([P,np.array(T)]))
    def co(s,fn,t): return np.vstack([fn(i,t,s.P[i],s.rnd[i]) for i in range(s.n)])
    def make(s,fn,fr,static=False):
        o=LV.mesh_uv('flock',s.co(fn,(fr[0]-1)/FPS),s.F,s.UV,s.MI,LV.rug_mats())
        if not static: ST.baked(o,fr,lambda f:s.co(fn,(f-1)/FPS))
        return o
def flutter(P,c,yaw,t,ph,amp=.28,tilt=.35):
    """a rug in the air around c"""
    Q=P.copy(); Q[:,2]=amp*np.sin(P[:,0]*1.9+t*7+ph)+amp*.5*np.sin(P[:,1]*2.3+t*5.3+ph*2); a,b=tilt*math.sin(t*1.7+ph),tilt*math.cos(t*1.4+ph*1.3); R=np.array(Matrix.Rotation(yaw+t*.6,3,'Z')@Matrix.Rotation(a,3,'X')@Matrix.Rotation(b,3,'Y')); return Q@R.T+np.asarray(c)
def drape(P,c,yaw,H,lift,ph=0.):
    """a rug lying over the height field H(x,y)"""
    k,s=math.cos(yaw),math.sin(yaw); X=P[:,0]*k-P[:,1]*s+c[0]; Y=P[:,0]*s+P[:,1]*k+c[1]; Z=H(X,Y)+lift+.030*np.sin(P[:,0]*3.1+ph)*np.sin(P[:,1]*2.7+ph*2)+.03; return np.stack([X,Y,Z],1)
def diamond(h,fr,k,arms=.35):
    """skin of the hands turns to cut diamond; k(t) 0..1 spreads from the fingertips"""
    o=h.parts['body']; me=o.data; g={x.index:x.name for x in o.vertex_groups}; A=np.array([sum(q.weight for q in v.groups if 'Hand' in g[q.group])+arms*sum(q.weight for q in v.groups if 'ForeArm' in g[q.group]) for v in me.vertices],np.float32); a=me.attributes.new('dia','FLOAT','POINT'); a.data.foreach_set('value',A)
    if 'rest' not in me.attributes: v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); r=me.attributes.new('rest','FLOAT_VECTOR','POINT'); r.data.foreach_set('vector',v)
    m=me.materials[0]; t=m.node_tree; N,L=t.nodes,t.links; out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket
    def at(n): x=N.new('ShaderNodeAttribute'); x.attribute_name=n; return x
    def M(op,*q):
        y=N.new('ShaderNodeMath'); y.operation=op
        for i,v in enumerate(q): L.new(v,y.inputs[i]) if hasattr(v,'links') else setattr(y.inputs[i],'default_value',v)
        return y.outputs[0]
    R=at('rest'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=62; L.new(R.outputs['Vector'],vo.inputs['Vector']); gm=N.new('ShaderNodeNewGeometry')
    sb=N.new('ShaderNodeVectorMath'); sb.operation='SUBTRACT'; L.new(vo.outputs['Color'],sb.inputs[0]); sb.inputs[1].default_value=(.5,.5,.5); sc=N.new('ShaderNodeVectorMath'); sc.operation='SCALE'; L.new(sb.outputs[0],sc.inputs[0]); sc.inputs['Scale'].default_value=1.5; ad=N.new('ShaderNodeVectorMath'); ad.operation='ADD'; L.new(gm.outputs['Normal'],ad.inputs[0]); L.new(sc.outputs[0],ad.inputs[1]); nr=N.new('ShaderNodeVectorMath'); nr.operation='NORMALIZE'; L.new(ad.outputs[0],nr.inputs[0])
    p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(.62,.86,1.,1); p.inputs['Metallic'].default_value=.75; p.inputs['Roughness'].default_value=.04; p.inputs['Coat Weight'].default_value=1; L.new(nr.outputs[0],p.inputs['Normal'])
    sp=N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],sp.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=.72; L.new(vo.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=(.45,.80,1.,1); L.new(mx.outputs[2],p.inputs['Emission Color']); L.new(M('MULTIPLY',M('POWER',sp.outputs[0],2.6),1.9),p.inputs['Emission Strength'])
    kv=N.new('ShaderNodeValue'); kv.name='diak'
    for f in fr: kv.outputs[0].default_value=k((f-1)/FPS); kv.outputs[0].keyframe_insert('default_value',frame=f)
    e=M('ADD',at('dia').outputs['Fac'],M('MULTIPLY',M('SUBTRACT',sp.outputs[1],.5),.22)); fac=M('GREATER_THAN',e,M('SUBTRACT',1.18,M('MULTIPLY',kv.outputs[0],.95))); x=N.new('ShaderNodeMixShader'); L.new(fac,x.inputs[0]); L.new(src,x.inputs[1]); L.new(p.outputs[0],x.inputs[2]); L.new(x.outputs[0],out.inputs[0]); m.cycles.emission_sampling='NONE'
def glints(pts,cam,fr,k,size=.05,seed=0,n=5):
    """four-pointed stars that wink on the diamond. pts=[fn(t)->world point]"""
    me=bpy.data.meshes.get('star')
    if not me: 
        q=[]; 
        for i in range(8): a=math.pi/4*i; r=1. if i%4==0 else .8 if i%2==0 else .07; q.append((r*math.cos(a),r*math.sin(a),0))
        me=bpy.data.meshes.new('star'); me.from_pydata([(0,0,0)]+q,[],[(0,i+1,(i+1)%8+1) for i in range(8)]); me.materials.append(glow('Star',(.75,.92,1.),14.))
    r=random.Random(seed)
    for fn in pts:
        for i in range(n):
            o=link(bpy.data.objects.new('star',me)); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; o.rotation_mode='QUATERNION'; w=r.uniform(.8,1.7); ph=r.random(); sc=r.uniform(.4,1.); of=[V((r.gauss(0,.045),r.gauss(0,.045),r.gauss(0,.045))) for _ in range(12)]
            for f in fr:
                t=(f-1)/FPS; c=t*w+ph; a=max(0,math.sin(math.pi*(c%1)))**6*k(t); p=fn(t)+of[int(c)%12]*(size/.05); d=(cam.location-p).normalized(); o.location=p+d*.10*(size/.05); o.rotation_quaternion=cam.rotation_quaternion if cam.rotation_mode=='QUATERNION' else d.to_track_quat('Z','Y'); o.scale=(max(1e-4,size*sc*a*1.7),)*3; _k(o,f,'location','rotation_quaternion','scale')
