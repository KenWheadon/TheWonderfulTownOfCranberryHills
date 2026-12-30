"""fight.py : what MESS HIM UP needs on top of the town: the punch-drunk extras (wallet, shaker, steam, aura, comet, shock ring, a frog-shaped hole, a dry cleaner's rail) and the poses.
Poses are written in the person's own directions: (left, forward, up) in metres from the chest."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base
from base import mat, box, boxes, mesh, lathe, tube, empty, link
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; WK=.128; Tr=Matrix.Translation
# ---------------------------------------------------------------- poses
def bl(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def lerp_pose(a,b,u): return {k:bl(a[k],b[k],u) if isinstance(a[k],tuple) else a[k]+(b[k]-a[k])*u for k in a}
def P_(at,dir=(0,1,0),palm=(0,0,-1),grip=70,pole=(.6,-.3,-.8)): return dict(at=at,dir=dir,palm=palm,grip=float(grip),pole=pole)
def between(keys,t,ease=smooth):
    if t<=keys[0][0]: return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<=b: return lerp_pose(x,y,ease((t-a)/max(1e-4,b-a)))
    return keys[-1][1]
def arms(L=None,R=None,shake=0.,sp=31.):
    """keys for the Left hand and the Right hand: [(second, P_(...)), ...] or f(t) -> P_"""
    def go(t,a):
        c,_=a.chest(t); M=a.world(t).to_3x3(); q=lambda v:M@V((v[0],-v[1],v[2])); o={}
        for S,k in(('Left',L),('Right',R)):
            if k is None: continue
            p=k(t) if callable(k) else between(k,t); j=V((sin(t*sp+(S=='Left')),cos(t*sp*1.3),sin(t*sp*.8+2)))*shake; o[S]=dict(at=c+q(p['at'])+j,dir=q(p['dir']),palm=q(p['palm']),grip=p['grip'],pole=q(p['pole']))
        return o
    return go
Z4=(0.,0.,0.,0.,0.)
def B_(hip=(0,0,0),pelvis=(0,0,0),chest=(0,0,0),knee=.3,L=Z4,R=Z4,up=0.): e=lambda f:tuple(float(x) for x in f)+(0.,)*(5-len(f)); return dict(hip=tuple(map(float,hip)),pelvis=tuple(map(float,pelvis)),chest=tuple(map(float,chest)),knee=float(knee),up=float(up),fl=e(L),fr=e(R))
def body(keys):
    def go(t): p=dict(keys(t) if callable(keys) else between(keys,t)); return {**p,'feet':dict(Left=p.pop('fl'),Right=p.pop('fr'))}
    return go
# ---------------------------------------------------------------- skins that change
def tinted(m,name,col):
    """puts a colour over a material; returns the slider"""
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; s=p.inputs['Base Color']; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(*col,1); x.inputs[0].default_value=0
    if s.links: L.new(s.links[0].from_socket,x.inputs[6])
    else: x.inputs[6].default_value=s.default_value
    L.new(x.outputs[2],s); return x.inputs[0]
def redden(h,fr,T,f):
    m=h.parts['body'].data.materials[0]; s=tinted(m,'red',(.62,.035,.02))
    for k in fr: s.default_value=.62*f(T(k)); s.keyframe_insert('default_value',frame=k)
def spots(ob,L,fr,T,co='co'):
    """sauce on clothes and skin. L=[(centre, radius, second it lands)], in the object's rest coordinates; co: an attribute to use instead of the vertices"""
    me=ob.data; n=len(me.vertices); v=np.empty(n*3,np.float32)
    if co=='co': (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); a=me.attributes.new('srest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v); co='srest'
    for slot in ob.material_slots:
        m=slot.material=slot.material.copy(); t=m.node_tree; N,Lk=t.nodes,t.links; p=N['Principled BSDF']; at=N.new('ShaderNodeAttribute'); at.attribute_name=co; nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=26; nz.inputs['Detail'].default_value=3; Lk.new(at.outputs['Vector'],nz.inputs[0]); tot=None
        for c,r,t0 in L:
            d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=c; Lk.new(at.outputs['Vector'],d.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='MULTIPLY_ADD'; w.inputs[1].default_value=r*1.9; w.inputs[2].default_value=-r*.95; Lk.new(nz.outputs[0],w.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='ADD'; Lk.new(d.outputs['Value'],s.inputs[0]); Lk.new(w.outputs[0],s.inputs[1]); g=N.new('ShaderNodeMath'); g.operation='LESS_THAN'; Lk.new(s.outputs[0],g.inputs[0]); q=g.inputs[1]
            for f in fr: q.default_value=r if T(f)>=t0 else -9; q.keyframe_insert('default_value',frame=f)
            if tot is None: tot=g.outputs[0]
            else: u=N.new('ShaderNodeMath'); u.operation='MAXIMUM'; Lk.new(tot,u.inputs[0]); Lk.new(g.outputs[0],u.inputs[1]); tot=u.outputs[0]
        b=p.inputs['Base Color']; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(.80,.17,.012,1); Lk.new(tot,x.inputs[0])
        if b.links: Lk.new(b.links[0].from_socket,x.inputs[6])
        else: x.inputs[6].default_value=b.default_value
        Lk.new(x.outputs[2],b)
def skin_points(a,f,names=None):
    """the outside of a person as he stands at frame f, for noodles to lie on: (tree, points, normals)"""
    from scipy.spatial import cKDTree
    bpy.context.scene.frame_set(f); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=[];Nn=[]
    for n,o in a.p.parts.items():
        if n in('eyes','teeth','tongue','eyelashes','eyebrows','hair') or (names and not any(x in n for x in names)): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); k=len(me.vertices)
        if k>30: M=np.array(e.matrix_world); v=np.empty(k*3); me.vertices.foreach_get('co',v); w=np.empty(k*3,np.float32); me.vertex_normals.foreach_get('vector',w); P.append(v.reshape(-1,3)@M[:3,:3].T+M[:3,3]); q=w.reshape(-1,3)@M[:3,:3].T; Nn.append(q/(np.linalg.norm(q,axis=1,keepdims=True)+1e-9))
        e.to_mesh_clear()
    P=np.concatenate(P); Nn=np.concatenate(Nn); s=slice(None,None,2 if len(P)>30000 else 1); return cKDTree(P[s]),P[s],Nn[s]
def copy_mesh(L,keep=None,name='copy'):
    """these objects as they are now, as one still mesh in world coordinates"""
    dg=bpy.context.evaluated_depsgraph_get(); VV=[];FF=[];mi=[];ms=[]
    for o in L:
        e=o.evaluated_get(dg); me=e.to_mesh(); n=len(VV); M=e.matrix_world; q=[tuple(M@v.co) for v in me.vertices]; VV+=q; b=len(ms); ms+=list(o.data.materials) or [None]
        for p in me.polygons:
            if keep is None or keep(M@p.center): FF.append([n+i for i in p.vertices]); mi.append(b+min(p.material_index,len(ms)-b-1))
        e.to_mesh_clear()
    me=bpy.data.meshes.new(name); me.from_pydata(VV,[],FF); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.shade_smooth(); return link(bpy.data.objects.new(name,me))
# ---------------------------------------------------------------- light and heat
def glow(name,col,power,edge=.5,rim=False):
    """light without a surface: strongest in the middle, or at the rim"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=edge; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value,r.inputs[2].default_value=(.15,.95) if rim else (.95,.15); r.inputs[3].default_value=0; r.inputs[4].default_value=1; L.new(w.outputs['Facing'],r.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=power; q.name='Power'; L.new(r.outputs[0],q.inputs[0]); L.new(q.outputs[0],e.inputs[1]); L.new(e.outputs[0],ad.inputs[0]); L.new(tr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],N['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'; return m
class Aura:
    """tongues of light that stand on a person. set(points on his skin now, how much)"""
    def __init__(s,n=170,seed=2,col=(1.,.36,.03),power=.55):
        r=np.random.default_rng(seed); s.n=n; s.r=r.random((n,6)); s.k=9; s.m=6; F=[(i*s.k*s.m+j*s.m+q,i*s.k*s.m+j*s.m+(q+1)%s.m,i*s.k*s.m+(j+1)*s.m+(q+1)%s.m,i*s.k*s.m+(j+1)*s.m+q) for i in range(n) for j in range(s.k-1) for q in range(s.m)]; me=bpy.data.meshes.new('aura'); me.from_pydata(np.zeros((n*s.k*s.m,3)).tolist(),[],F); me.shade_smooth(); me.materials.append(glow('Aura',col,power,.4)); s.o=link(bpy.data.objects.new('aura',me)); s.o.visible_shadow=False; s.pick=None
    def set(s,P,t,amt,wind=(0,0,1),size=1.):
        s.o.hide_render=amt<=.01
        if amt<=.01: return
        if s.pick is None: s.pick=np.random.default_rng(5).random(s.n)
        c=P.mean(0); p=P[(s.pick*len(P)).astype(int)]; r=s.r; u=(t*(1.6+1.6*r[:,0])+r[:,1])%1; L=(.16+.34*r[:,2])*size*amt*np.sin(pi*u)**.6; w=np.array(wind,float); out=p-c; out[:,2]*=.3; out/=np.linalg.norm(out,axis=1,keepdims=True)+1e-6; q=np.linspace(0,1,s.k); R=(.018+.030*r[:,3])*size*np.sin(pi*u)**.5; X=np.empty((s.n,s.k,s.m,3)); th=2*pi*np.arange(s.m)/s.m; h=np.abs(w)/np.linalg.norm(w); e1=np.cross(w/np.linalg.norm(w),[1.,0,0] if h[0]<.8 else [0,1.,0]); e1/=np.linalg.norm(e1); e2=np.cross(w/np.linalg.norm(w),e1)
        for j,g in enumerate(q):
            ctr=p+out*(.02+.05*np.sin(g*2.5))[...,None]+w[None]*(L*g+u*.12*size)[:,None]+(e1[None]*np.sin(g*5+t*13+r[:,4]*6)[:,None]+e2[None]*np.cos(g*4+t*11+r[:,5]*6)[:,None])*.03*g; rr=R*(math.sin(pi*min(1,g*.9+.12))**.8)*(1-g)**.5
            X[:,j]=ctr[:,None]+(e1[None]*np.cos(th)[:,None]+e2[None]*np.sin(th)[:,None])[None]*rr[:,None,None]
        s.o.data.vertices.foreach_set('co',X.astype(np.float32).ravel()); s.o.data.update()
class Trail:
    """a tail of fire along a path: P(seconds) -> place; runs back `len` seconds"""
    def __init__(s,P,length=.35,r=.42,name='Trail',col=(1.,.36,.05),power=2.6,core=True):
        s.P=P; s.L=length; s.r=r; s.o=[]
        for k,(c,p,w) in enumerate(((col,power,1.),((1.,.86,.55),power*2.2,.48)) if core else ((col,power,1.),)):
            n,m=30,16; me=bpy.data.meshes.new('trail'); me.from_pydata(np.zeros((n*m,3)).tolist(),[],[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]); me.shade_smooth(); me.materials.append(glow(f'{name}{k}',c,p,.5)); o=link(bpy.data.objects.new('trail',me)); o.visible_shadow=False; s.o.append((o,w,n,m))
    def tick(s,t):
        for o,w,n,m in s.o:
            Q=np.array([tuple(s.P(t-s.L*(i/(n-1))**1.2*(1 if w==1 else .7))) for i in range(n)]); D=np.gradient(Q,axis=0); l=np.linalg.norm(D,axis=1,keepdims=True); o.hide_render=bool(l.max()<1e-4); D/=l+1e-9; a=np.cross(D,[0,0,1.] if abs(D[:,2]).max()<.9 else [0,1.,0]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(D,a); u=np.linspace(0,1,n); R=s.r*w*(np.minimum(1,u/.07)**.5)*(1-u)**.75*(1+.13*np.sin(u*23-t*70)); th=2*pi*np.arange(m)/m; X=Q[:,None]+(a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None])*R[:,None,None]; o.data.vertices.foreach_set('co',X.astype(np.float32).ravel()); o.data.update()
def ring(fr,T,t0,at,r1=7.,life=.8,normal=(0,0,1),thick=.35,col=(1,.85,.6),power=1.3):
    """a shock wave: a flat ring of light that runs outwards"""
    n=72;m=10; P=[((1+.09*cos(2*pi*j/m))*cos(2*pi*i/n),(1+.09*cos(2*pi*j/m))*sin(2*pi*i/n),.09*thick*sin(2*pi*j/m)) for i in range(n) for j in range(m)]; g=glow('Ring%d'%len(bpy.data.materials),col,power,.5); o=mesh('ring',P,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)],g); o.visible_shadow=False; o.rotation_euler=V(normal).to_track_quat('Z','Y').to_euler(); o.location=at; q=g.node_tree.nodes['Power'].inputs[1]
    for f in fr:
        u=(T(f)-t0)/life; o.hide_render=not 0<=u<1; o.keyframe_insert('hide_render',frame=f); u=min(1,max(0,u)); s=.15+r1*(1-(1-u)**2.2); o.scale=(s,s,s); o.keyframe_insert('scale',frame=f); q.default_value=power*(1-u)**1.5; q.keyframe_insert('default_value',frame=f)
def bolt(fr,T,t0,a,b,seed=1,life=.16):
    """lightning"""
    r=random.Random(seed); a,b=V(a),V(b); L=[a]; n=14
    for i in range(1,n): L.append(a.lerp(b,i/n)+V((r.gauss(0,1.),r.gauss(0,.4),r.gauss(0,.3)))*(a-b).length*.035)
    L.append(b); m=mat('Bolt',(.80,.86,1.),.5,emit=30); O=[tube(L,.07,m,6,'bolt')]
    for k in(4,8): c=L[k]; O.append(tube([c]+[c+V((r.uniform(.5,1.3)*(1 if k==4 else -1)*j,0,-r.uniform(.6,1.)*j)) for j in(1,2,3)],.035,m,5,'bolt2'))
    for o in O:
        for f in fr: t=T(f)-t0; o.hide_render=not(0<=t<life and (t*24)%3<2.1); o.keyframe_insert('hide_render',frame=f)
    l=bpy.data.lights.new('BoltL','SUN'); l.color=(.75,.84,1.); q=link(bpy.data.objects.new('BoltL',l)); q.rotation_euler=(b-a+V((0,3,0))).to_track_quat('-Z','Y').to_euler()
    for f in fr: t=T(f)-t0; l.energy=7*math.exp(-max(0,t)*11) if t>=0 else 0; l.keyframe_insert('energy',frame=f)
# ---------------------------------------------------------------- things
def wallet():
    m=mat('Leather',(.16,.065,.028),.42,Coat_Weight=.3); e=empty('wallet'); e.rotation_mode='QUATERNION'; box((-.13,-.095,0),(.13,.095,.024),m,'w1',.010,e); box((-.128,-.093,.030),(.128,.088,.052),m,'w2',.010,e); box((-.115,-.100,.022),(.10,.080,.034),mat('Bills',(.34,.50,.30),.8),'cash',.002,e); lathe([(0,.052),(.016,.053),(.014,.060),(0,.062)],mat('Snap',(.85,.62,.2),.25,1.),14,'snap',e).location=(0,-.05,0); return e
def shaker():
    """a protein shaker. Origin in the middle of the fist, stands along Z"""
    e=empty('shaker'); e.rotation_mode='QUATERNION'; b=mat('ShakeB',(.88,.88,.86),.3); d=mat('ShakeD',(.03,.03,.035),.4); lathe([(0,-.10),(.036,-.10),(.040,-.09),(.047,.075),(.047,.08)],b,28,'cup',e); lathe([(.050,.07),(.050,.10),(.042,.112),(.018,.115),(.018,.135),(0,.136)],d,28,'lid',e); box((-.022,-.052,-.05),(.022,-.040,.05),mat('ShakeL',(.02,.36,.30),.5),'label',.002,e); return e
def frog_outline(k=1.):
    """a frog with his arms and legs out, as seen from the front"""
    from shapely.geometry import Point,LineString; from shapely.ops import unary_union
    P=[Point(0,1.02).buffer(.36)]; E=__import__('shapely.affinity',fromlist=['x']); P=[E.scale(Point(0,1.02).buffer(1.),.34,.50),E.scale(Point(0,1.62).buffer(1.),.36,.20)]
    for s in(-1,1):
        P+=[Point(s*.21,1.80).buffer(.115),LineString([(s*.2,1.34),(s*.60,1.22),(s*.74,1.55)]).buffer(.075),LineString([(s*.16,.62),(s*.50,.52),(s*.38,.12),(s*.60,.06)]).buffer(.095)]
        for dx,dz in((-.13,.13),(.0,.19),(.13,.13)): P+=[LineString([(s*.74,1.55),(s*(.74+dx),1.55+dz)]).buffer(.028),Point(s*(.74+dx),1.55+dz).buffer(.048)]
        for dx,dz in((.20,.10),(.24,.0)): P+=[LineString([(s*.58,.06),(s*(.58+dx),.06+dz)]).buffer(.035),Point(s*(.58+dx),.06+dz).buffer(.052)]
    u=unary_union(P).simplify(.006); return [(x*k,z*k) for x,z in list(u.exterior.coords)[:-1]][::-1]
def hole(at,k=1.,when=None):
    """a hole in the shop front, in the shape of a frog, with broken wall round it. A dark place behind it"""
    from shapely.geometry import Polygon; from mathutils.geometry import tessellate_polygon
    e=empty('hole',at); O=frog_outline(k); r=random.Random(4); bk=mat('HoleDark',(.006,.005,.005),1.); po=Polygon(O); Q=[(x+r.gauss(0,.022),z+r.gauss(0,.022)) for x,z in list(po.buffer(.085,join_style=2).simplify(.02).segmentize(.10).exterior.coords)[:-1]]
    mesh('dark',[(x,0,z) for x,z in O],[tuple(f) for f in tessellate_polygon([[V((x,z,0)) for x,z in O]])],bk,False,e); brick=mat('Broken',(.42,.30,.24),.95); g=mat('Broken2',(.66,.60,.52),.95)
    al=O+Q; n=len(O); mesh('rim',[(x,-.02,z) for x,z in al],[tuple(f) for f in tessellate_polygon([[V((x,z,0)) for x,z in Q],[V((x,z,0)) for x,z in O]])] and [tuple(((i+n) if i<len(Q) and False else (i-len(Q) if i>=len(Q) else i+n)) for i in f) for f in tessellate_polygon([[V((x,z,0)) for x,z in Q],[V((x,z,0)) for x,z in O]])],g,False,e)
    it=[]; 
    for i in range(46): x=r.gauss(0,.75); y=-abs(r.gauss(.45,.35)); s=r.uniform(.03,.10); it.append(((x-s,y-s*.6,0),(x+s,y+s*.6,s*r.uniform(.7,1.4)),i%2))
    ru=boxes(it,[brick,g],'rubble',.004,e); return e,ru
def cracks(at,R=2.0,seed=3):
    """the ground, broken from one point"""
    r=random.Random(seed); P=[];F=[]
    for i in range(15):
        a=2*pi*i/15+r.uniform(-.2,.2); p=V((0,0,0)); w=.024
        for j in range(6): d=V((cos(a),sin(a),0)); q=p+d*R/6*r.uniform(.7,1.2); s=V((-d.y,d.x,0)); b=len(P); w2=w*.72; P+=[tuple(p-s*w),tuple(p+s*w),tuple(q+s*w2),tuple(q-s*w2)]; F.append((b,b+3,b+2,b+1)); p=q; w=w2; a+=r.uniform(-.55,.55)
    o=mesh('cracks',P,F,mat('Crack',(.004,.004,.004),1.),False); o.location=(at[0],at[1],at[2]+.004); return o
def film_mat():
    m=bpy.data.materials.get('Plastic')
    if m: return m
    m=bpy.data.materials.new('Plastic'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.12; g.inputs['Color'].default_value=(.95,.97,1,1); tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.95,.97,.98,1); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; k=N.new('ShaderNodeMapRange'); k.inputs[3].default_value=.015; k.inputs[4].default_value=.34; L.new(w.outputs['Facing'],k.inputs[0]); x=N.new('ShaderNodeMixShader'); L.new(k.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.02; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Distortion'].default_value=1.5; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],g.inputs['Normal']); L.new(x.outputs[0],N['Material Output'].inputs[0]); return m
def bag(z0,z1,rx=.40,ry=.33,parent=None):
    """a dry cleaner's plastic cover: closed over the shoulders, open below"""
    n=48; prof=[(.05,z1+.10),(.35,z1+.07),(.85,z1-.03),(1.,z1-.14)]+[(1.0+.05*sin(i*1.3),z1-.14-(z1-.14-z0)*i/9) for i in range(1,10)]; P=[(rx*q*cos(2*pi*j/n)*(1+.02*sin(j*5+i)),ry*q*sin(2*pi*j/n)*(1+.03*sin(j*3+i*.7)),z) for i,(q,z) in enumerate(prof) for j in range(n)]; o=mesh('bag',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(prof)-1) for j in range(n)],film_mat(),True,parent); o.visible_shadow=False; return o
def hanger(z,parent=None,w=.27,up=.30):
    st=mat('Wire',(.75,.76,.78),.22,1.); o=tube([(-w,0,z-.07),(0,0,z+.05),(w,0,z-.07)],.007,st,8,'hang',parent); tube([(0,0,z+.05),(0,0,z+up-.05),(.030,0,z+up-.01),(.030,0,z+up+.03),(0,0,z+up+.05),(-.03,0,z+up+.03)],.007,st,8,'hook',parent); return o
def rail(x0,x1,y,z):
    st=mat('RailM',(.62,.63,.65),.25,1.); tube([(x0,y,z),(x1,y,z)],.022,st,12,'rail'); it=[]
    x=x0+.4
    while x<x1: it.append(((x-.012,y,z-.01),(x+.012,y+.75,z+.012),0)); x+=1.9
    boxes(it,[st],'brackets')
def coat(col,parent,z,seed=1):
    """somebody else's clothes, in a bag"""
    r=random.Random(seed); m=mat('Coat%d'%seed,col,.85); n=36; prof=[(.18,.5,0),(.62,.8,-.05),(.95,1.,-.12),(.90,1.,-.35),(.86,1.,-.6),(.95,1.1,-.95)]; mesh('coat',[(.25*a*cos(2*pi*j/n),.085*b*sin(2*pi*j/n)*(1+.12*sin(j*2+i)),z+c) for i,(a,b,c) in enumerate(prof) for j in range(n)],[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(prof)-1) for j in range(n)],m,True,parent); hanger(z+.02,parent,.22); bag(z-1.05,z+.02,.29,.13,parent)
def ticket(s,parent,at,turn=0):
    from setpieces import text
    e=empty('ticket',at,turn); e.parent=parent; box((-.075,-.003,-.055),(.075,.0,.055),mat('TicketY',(.95,.74,.10),.8),'tk',.002,e); t=text(s,(0,-.006,0),.062,mat('TicketI',(.03,.03,.03),.7)); t.parent=e; return e
def hanky(at):
    """a clean handkerchief for the prize to lie on"""
    n=20; P=[((i/n-.5)*.62,(j/n-.5)*.62,.004+.006*abs(sin(i*1.1+j*.5))) for j in range(n+1) for i in range(n+1)]; o=mesh('hanky',P,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],mat('Hanky',(.88,.88,.90),.9)); o.location=(at[0],at[1],WK); o.rotation_euler=(0,0,.3); return o
def stain(h,ST,hits,fr,T):
    """ST: [(which hit, 'suit'|'head', x, z, radius)]. hits: {hit: second it lands (-9 = before)}. x to his left; on the suit z from the ground, on the head in the head's own measure"""
    su=h.parts['outfit_toigo_male_double-breasted_suit']; me=su.data; v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3); L={'suit':[],'head':[]}
    for n,w,x,z,r in ST:
        if n not in hits: continue
        if w=='suit': k=np.nonzero((abs(v[:,0]-x)<.03)&(abs(v[:,2]-h.ground-z)<.03))[0]; q=v[k[np.argmin(v[k,1])]] if len(k) else np.array([x,-.2,h.ground+z]); L[w].append((tuple(map(float,q)),r,hits[n]))
        else: L[w].append(((x,z[0],z[1]),r,hits[n]))
    leftover(h,hits,fr,T)
    if L['suit']: spots(su,L['suit'],fr,T)
    if L['head']: 
        hd=h.parts['froghead']; spots(hd,L['head'],fr,T,'rest')
class Steam:
    """steam out of both ears"""
    def __init__(s,a,f,seed=4,ear=(.082,.02,.085)):
        s.a=a; s.f=f; s.e=ear; r=random.Random(seed); s.n=26; m=bpy.data.materials.new('Steam'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(.95,.95,.96,1); p.inputs['Roughness'].default_value=1; p.inputs['Emission Color'].default_value=(1,1,1,1); p.inputs['Emission Strength'].default_value=.25; w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.4; g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=.1; g.inputs[2].default_value=.8; g.inputs[3].default_value=.55; g.inputs[4].default_value=0; L.new(w.outputs['Facing'],g.inputs[0]); L.new(g.outputs[0],p.inputs['Alpha']); s.o=[]
        import food as FD
        for i in range(2*s.n):
            o=link(bpy.data.objects.new('steam',s.o[i%4].data if i>=4 else FD.blob(i,1.,m,squash=1.,sub=3,amp=.25))); o.visible_shadow=False; s.o.append(o)
        s.r=[r.random() for _ in range(6*s.n)]
    def tick(s,t):
        G,P=s.a.solve(t); W=s.a.world(t).to_3x3(); hd=s.a.p.rig.data.bones['Head'].head_local; amt=s.f(t); sz=s.a.p.sk if hasattr(s.a.p,'sk') else {}
        for i,o in enumerate(s.o):
            sg=1 if i%2 else -1; j=i//2; u=(t*2.2+j/s.n*1.0)%1; r=s.r[i*2:i*2+2]; o.hide_render=amt<=.02 or r[0]>amt+.3
            c=V((sg*(sz.get('w',.082)+.004),sz.get('y',0)+s.e[1],hd.z+s.e[2])); q=s.a.point('Head',c,t); out=W@(G['Head']@V((sg,0,.12))); d=.44*u**.75*(.6+.4*amt); o.location=q+out*d+V((0,0,.20*u*u))+V((r[0]-.5,r[1]-.5,r[0]*r[1]-.25))*.10*u; k=(.010+.060*u**.8)*(1-u**4)+1e-4; o.scale=(k,k,k); o.rotation_euler=(t*3+i,i*1.3,i*2.1)
class AuraOn:
    def __init__(s,a,f,wind=lambda t:(0,0,1),size=1.,**k): s.a=a; s.f=f; s.w=wind; s.z=size; s.A=Aura(**k)
    def tick(s,t):
        n=s.f(t)
        if n<=.01: s.A.o.hide_render=True; return
        dg=bpy.context.evaluated_depsgraph_get(); o=s.a.p.parts['body'].evaluated_get(dg); L=[]
        for q in(s.a.p.parts['body'],next(o for k,o in s.a.p.parts.items() if 'suit' in k)): e=q.evaluated_get(dg); me=e.to_mesh(); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); M=np.array(e.matrix_world); w=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; L.append(w[w[:,1]>w[:,1].mean()+.03][::5]); e.to_mesh_clear()
        s.A.set(np.concatenate(L),t,n,s.w(t),s.z)

# ---------------------------------------------------------------- things that only one shot needs: each returns do(R)
def with_shaker(until=None,floor=WK):
    """he carries it in his right hand, until he lets go"""
    def do(R):
        a=R.A['g']; o=shaker(); fr,T=R.fr,R.T
        for f in fr:
            t=T(f)
            if until is None or t<until: R.key(o,a.grip('Right',t),f)
            else: M=a.grip('Right',until); p=M.translation; u=t-until; tl=math.sqrt(2*(p.z-floor-.05)/9.8); z=max(floor+.05,p.z-4.9*u*u); v=max(0,u-tl); z+=.10*abs(sin(v*9))*math.exp(-v*5); R.key(o,Tr((p.x+.10*min(u,.8),p.y-.25*min(u,.7),z))@Matrix.Rotation(min(u,tl)/tl*pi/2,4,'Y')@Matrix.Rotation(u*2 if v==0 else tl*2+v*1.5,4,'Z'),f)
    return do
def rip(t0,z=.92):
    """he tears his top off: two halves fly away. The same top is underneath"""
    def do(R):
        a=R.A['g']; o=next(o for k,o in a.p.parts.items() if 'suit' in k); f0=min(R.fr,key=lambda f:abs(R.T(f)-t0)); bpy.context.scene.frame_set(f0); bpy.context.view_layer.update(); c=a.chest(t0)[0]; yw=Matrix.Rotation(a.yaw,3,'Z'); lx=yw@V((1,0,0)); fw=yw@V((0,-1,0))
        for sg in(-1,1):
            q=copy_mesh([o],lambda p:(p-c).dot(lx)*sg>0 and p.z>a.at.z+WK+z and abs((p-c).dot(lx))<.30); q.modifiers.new('s','SOLIDIFY').thickness=.006
            for v in q.data.vertices: v.co=(v.co-c)*1.05
            for f in R.fr:
                u=max(0,R.T(f)-t0); p=c+lx*sg*(2.6*u)+fw*(.9*min(u,.25)+.4*u)+V((0,0,1.6*u-3.2*u*u)); R.key(q,Tr(p)@Matrix.Rotation(sg*u*3.4,4,'Z')@Matrix.Rotation(-sg*u*5,4,fw),f); R.hide(q,R.T(f)>=t0,f)
    return do
def steam(f): return lambda R:R.TICK.append(Steam(R.A['g'],f))
def aura(f,**k): return lambda R:R.TICK.append(AuraOn(R.A['g'],f,**k))
def tear(t0,side=-1):
    def do(R):
        a=R.A['g']; h=a.p; m=tear_mat(); o=mesh('tear',*_ball(.0047),m); B=h.parts['body'].data; n=len(B.vertices); v=np.empty(n*3,np.float32); (B.shape_keys.key_blocks[0].data if B.shape_keys else B.vertices).foreach_get('co',v); v=v.reshape(-1,3); x0,z0=side*h.eye.x*1.02,h.eye.z-.014; v=v[(abs(v[:,0]-x0)<.022)&(v[:,1]<h.eye.y+.02)]
        def y(x,z): d=np.hypot(v[:,0]-x,v[:,2]-z); k=np.argsort(d)[:5]; w=1/(d[k]+.002); return float((v[k,1]*w).sum()/w.sum())
        L=[]
        for f in R.fr: u=max(0,R.T(f)-t0); d=min(.046,.012*u+.006*u*u); x,z=x0+side*.10*d,z0-d; q=a.point('Head',V((x,y(x,z)-.0030,z)),R.T(f)); R.key(o,Tr(q)@Matrix.Diagonal((.85,.7,1.6,1)),f,min(1,u/.35)+1e-3)
    return do
def _ball(r,n=16,k=10):
    P=[(r*sin(pi*i/k)*cos(2*pi*j/n),r*sin(pi*i/k)*sin(2*pi*j/n),r*cos(pi*i/k)) for i in range(k+1) for j in range(n)]; return P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]
def floaters(f):
    """bins and pebbles that no longer weigh anything. f(t): height 0..1"""
    def do(R):
        r=random.Random(8); st=mat('Peb',(.35,.33,.30),.9); import food as FD; L=[]
        for i in range(38): x=r.uniform(-3.2,3.2); y=r.uniform(2.2,4.7); L.append((link(bpy.data.objects.new('peb',FD.blob(i%5,1.,st,squash=.7,sub=2))),V((x,y,WK+.01)),r.uniform(.018,.05),r.uniform(.3,1.7),r.uniform(0,6)))
        for o,b,s,h,p in L:
            for fr in R.fr: t=R.T(fr); u=f(t); o.location=b+V((0,0,h*u+.03*u*sin(t*3+p))); o.scale=(s,s,s); o.rotation_euler=(t*u+p,p+t*.7*u,0); o.keyframe_insert('location',frame=fr); o.keyframe_insert('rotation_euler',frame=fr); o.keyframe_insert('scale',frame=fr)
        for o,h,p in((R.bin,.9,0),(R.hyd,.5,2)):
            b=o.location.copy()
            for fr in R.fr: t=R.T(fr); u=f(t); o.location=b+V((0,0,h*u+.04*u*sin(t*2+p))); o.rotation_euler=(.18*u*sin(t*1.3+p),.25*u,.3*u*t); o.keyframe_insert('location',frame=fr); o.keyframe_insert('rotation_euler',frame=fr)
    return do
def bolts(L): 
    def do(R):
        for i,(t,x) in enumerate(L): bolt(R.fr,R.T,t,(x+3,60,46),(x,58,2),i+2)
    return do
def ringat(t0,at,**k): return lambda R:ring(R.fr,R.T,t0,at,**k)
def cracked(at,R_=2.): return lambda R:cracks(at,R_)
def trail(P,t0=-9,t1=99,**k):
    def do(R):
        T_=Trail(P,**k)
        class Q:
            def tick(s,t):
                if t0<=t<t1: [setattr(o[0],'hide_render',False) for o in T_.o]; T_.tick(t)
                else: [setattr(o[0],'hide_render',True) for o in T_.o]
        R.TICK.append(Q())
    return do
def puffat(t0,at,size,n=9,seed=0,**k):
    import food as FD; return lambda R:FD.puff(R.fr,R.T,t0,at,size,n,seed,**k)
def flashat(t0,at,w,**k):
    import food as FD; return lambda R:FD.flash(R.fr,R.T,t0,at,w,**k)
def bitsat(t0,at,kinds,**k):
    import food as FD; return lambda R:FD.debris(R.fr,R.T,t0,at,kinds,floor=WK,**k)
def rubble(t0,at,n=60,seed=2,cone=None,v=(2.,8.)):
    """lumps of wall that fly out and lie down"""
    def do(R):
        import food as FD; r=random.Random(seed); ms=[mat('Broken',(.42,.30,.24),.95),mat('Broken2',(.66,.60,.52),.95)]
        for i in range(n):
            o=link(bpy.data.objects.new('lump',FD.blob(i%6+10*(i%2),1.,ms[i%2],squash=.75,sub=1,amp=.5))); d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(.5,.7))).normalized(); d=(d+V(cone or(0,-1,0))).normalized()*r.uniform(*v); s=r.uniform(.02,.10); p0=V(at)+V((r.gauss(0,.25),0,r.gauss(0,.4))); w=r.uniform(3,14)
            for f in R.fr:
                u=max(0,R.T(f)-t0); tl=(d.z+math.sqrt(d.z*d.z+19.6*max(.01,p0.z-WK)))/9.8; k=min(u,tl); q=p0+d*k+V((0,0,-4.9*k*k)); g=1-math.exp(-max(0,u-tl)*5); q+=V((d.x,d.y,0))*.09*g; q.z=max(WK+s*.5,q.z); o.location=q; o.scale=(s,s,s); o.rotation_euler=(w*(k+.1*g),w*.7*k,i); o.hide_render=u<=0
                for p in('location','rotation_euler','scale','hide_render'): o.keyframe_insert(p,frame=f)
    return do
def frog_hole(at,k=1.,t0=-9):
    def do(R):
        e,ru=hole(at,k)
        for o in list(e.children): [R.hide(o,R.T(f)>=t0,f) for f in R.fr]
    return do
def wisps(L,seed=5,size=.10,col=(.30,.30,.31)):
    """thin smoke going up from places. L: [(x,y,z)] or f(t)->[...]"""
    def do(R):
        import food as FD
        for i,p in enumerate(L):
            for j in range(16 if len(L)<3 else 20): FD.puff(R.fr,R.T,-1.2+j*.30,V(p)+V((.02*sin(j*2),0,0)),size*.55,2,seed+i*20+j,col,life=1.0)
    return do
def soot(R):
    a=R.A['g']; 
    for n,o in a.p.parts.items():
        if n in('eyes','teeth','tongue'): continue
        for sl in o.material_slots:
            m=sl.material; t=m.node_tree; N,L=t.nodes,t.links
            if 'Principled BSDF' not in N or 'soot' in m: continue
            m['soot']=1; p=N['Principled BSDF']; s=p.inputs['Base Color']; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(.012,.010,.009,1); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=11; c=N.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'],nz.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.36; r.inputs[2].default_value=.60; r.inputs[3].default_value=.15; r.inputs[4].default_value=.97; L.new(nz.outputs[0],r.inputs[0]); L.new(r.outputs[0],x.inputs[0])
            if s.links: L.new(s.links[0].from_socket,x.inputs[6])
            else: x.inputs[6].default_value=s.default_value
            L.new(x.outputs[2],s)
def cleaned(at,z,sway):
    """the dry cleaner's rail: the frog in his bag, and other people's coats"""
    def do(R):
        rail(at[0]-1.6,at[0]+1.7,at[1],z+.36); fr,T=R.fr,R.T; E=[]
        for i,(x,c) in enumerate(((-1.25,(.12,.20,.42)),(-.86,(.55,.10,.08)),(.92,(.10,.26,.16)),(1.32,(.60,.50,.34)))): e=empty('c',(at[0]+x,at[1],z)); coat(c,e,0,i+1); e.rotation_euler=(0,0,.55 if x>0 else -.5); E.append((e,.7+i*.2,i))
        e=empty('fr',(at[0],at[1],z)); hanger(.02,e,.31); bag(-1.18,.02,.50,.42,e); ticket('No. 7',e,(-.40,-.40,-.22)); E.append((e,0,9))
        for e,p,i in E:
            r0=e.rotation_euler.copy()
            for f in fr: t=T(f); e.rotation_euler=(r0.x,sway(t+p)*(1 if i==9 else .6),r0.z); e.keyframe_insert('rotation_euler',frame=f)
    return do
def clouds(t0):
    """a floor of cloud, and the hole he makes in it"""
    def do(R):
        import food as FD; r=random.Random(3); m=mat('CloudM',(.95,.96,.98),1.,emit=.18); D=[FD.blob(40+i,1.,m,squash=.62,sub=4,amp=.42) for i in range(7)]
        for i in range(330):
            y=r.uniform(-16,110); x=r.uniform(-1,1)*(18+.75*(y+16)); s=r.uniform(2.6,5.2)*(1+.012*max(0,y)); o=link(bpy.data.objects.new('cl',D[i%7])); b=V((x,y,-2.+r.uniform(-1.,.5)-.2*s)); o.rotation_euler=(0,0,r.uniform(0,6)); d=V((b.x,b.y,0)); l=max(.1,d.length)
            if l>14: o.location=b; o.scale=(s,)*3; continue
            for f in R.fr: u=max(0,R.T(f)-t0-l*.012); g=1-math.exp(-u*5); o.location=b+d/l*(11*g*math.exp(-l*.11))+V((0,0,3.0*math.exp(-l*.35)*g*(1-.3*u))); o.scale=(s*(1-.25*g*math.exp(-l*.2)),)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
    return do

def frogfeet(R):
    """his own feet: long toes with round tips"""
    from people import prim
    h=R.A['b'].p; b=h.rig.data.bones; m=h.parts['body'].data.materials[0]
    for S,sg in(('Left',1),('Right',-1)):
        a,t=b[S+'Foot'].head_local,b[S+'ToeBase'].head_local; L=[prim('sph',a.lerp(t,.35)+V((0,0,-.01)),(.085,.20,.075),m,bevel=0),prim('sph',a+V((0,0,.05)),(.085,.09,.20),m,bevel=0)]
        for k,(x,y) in enumerate(((-.055,-.11),(0,-.15),(.055,-.11))): q=t+V((x*sg,y,.0)); L+=[tube([tuple(a.lerp(t,.6)),tuple(t.lerp(q,.5)+V((0,0,.012))),tuple(q)],[.022,.016,.013],m,10),prim('sph',q,(.046,.046,.036),m,bevel=0)]
        for o in L: 
            if 'rest' not in o.data.attributes: v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); o.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',v)
        n0=set(h.parts); h.rigid(S+'Foot',L,'frogfoot'+S)
def leftover(h,hits,fr,T):
    """noodles that stay on him: one over his head after the second hit, one on his shoulder after the first"""
    import spag; from base import tube as tb; pa=spag.pasta(); b=h.rig.data.bones
    head=[[(-.150,-.02,.150),(-.112,-.045,.205),(-.070,-.055,.262),(-.030,-.06,.232),(.02,-.05,.222),(.05,-.062,.245),(.085,-.055,.270),(.118,-.05,.235),(.140,-.06,.170),(.146,-.07,.105)],[(-.02,-.03,.222),(.0,-.09,.200),(.012,-.135,.182),(-.004,-.170,.176),(-.02,-.194,.150),(-.018,-.200,.110)]]
    from motion import curve
    def fine(P):
        P=np.array(P); u=np.linspace(0,len(P)-1,44); from scipy.interpolate import CubicSpline; return CubicSpline(np.arange(len(P)),P)(u)
    if 2 in hits:
        o=[tb([tuple(h.P_(p)) for p in fine(q)],.0062,pa,8,'left') for q in head]; h.rigid('Head',o,'left2')
        for f in fr: q=h.parts['left2']; q.hide_render=T(f)<hits[2]+.25; q.keyframe_insert('hide_render',frame=f)

# ---- one noodle that does as it is told: f(R) -> pose(t)
def reach(goal,amt,sag=.06,ends=.20):
    """the middle finger reaches out for goal(R,t); the others hang"""
    def mk(R):
        from paws import K_
        def pose(t):
            p=R.paws['Right'] if 'Right' in R.paws else None; O,d,n,x=p.base(t); u=amt(t); r=O+d*.07; q=np.linspace(0,1,K_)[:,None]; g=np.array(goal(R,t),float); hang=r+d*.05+np.array((0,0,-.34)); tip=hang*(1-u)+g*u; m=(r+tip)/2+np.array((0,0,sag*u))+d*.05*(1-u); c=r*(1-q)**2+2*m*q*(1-q)+tip*q*q; c[:,2]+=.010*np.sin(q[:,0]*9-t*3)*q[:,0]*(1-q[:,0])*4; X=np.empty((5,K_,3))
            for i in range(5):
                if i==2: X[i]=c; continue
                rr=O+d*.05+x*(2-i)*.022; e=rr+d*.05+np.array((.01*sin(t*2+i),.012*cos(t*1.7+i*2),-ends)); mm=rr+d*.07; X[i]=rr*(1-q)**2+2*mm*q*(1-q)+e*q*q
            return X
        return pose
    mk.R=1; return mk
def nose(R,t): return tuple(R.A['b'].point('Head',R.A['b'].p.P_((0,-.207,.150)),t))
def lapel(R,t):
    if not hasattr(R,'lp'): 
        tr,P,Nn=skin_points(R.A['b'],R.fr[0],('suit',)); c=R.A['b'].chest(0)[0]; k=np.nonzero((abs(P[:,2]-c.z-.03)<.03)&(abs(P[:,1]-c.y+.075)<.02))[0]; R.lp=P[k[np.argmin(P[k,0])]]-np.array((.004,0,0))
    return R.lp

def tear_mat():
    """clear water: you see the skin through it, brighter, and a hard highlight"""
    m=bpy.data.materials.new('TearW'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.10; tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.93,.97,1,1); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.45; k=N.new('ShaderNodeMapRange'); k.inputs[3].default_value=.22; k.inputs[4].default_value=.85; L.new(w.outputs['Facing'],k.inputs[0]); x=N.new('ShaderNodeMixShader'); L.new(k.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.70,.86,1,1); e.inputs[1].default_value=.42; a=N.new('ShaderNodeAddShader'); L.new(x.outputs[0],a.inputs[0]); L.new(e.outputs[0],a.inputs[1]); L.new(a.outputs[0],N['Material Output'].inputs[0]); return m
