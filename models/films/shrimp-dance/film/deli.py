"""Pastrami and nutmeg. Slices fly, slap onto faces and stay there, bent to the face; nutmeg comes whole and as dust."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from mathutils.bvhtree import BVHTree
from people import link, mat, prim
from character import to_blender
import props as K
V=Vector; G=9.8
def meat_mat():
    m=bpy.data.materials.get('Pastrami')
    if m: return m
    m=mat('Pastrami',(.5,.1,.08),.34,Subsurface_Weight=.25,Subsurface_Scale=.004,Coat_Weight=.35,Coat_Roughness=.25); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='uvr'; x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0])   # x,y on the slice in metres, z: 0 middle .. 1 rim
    c=N.new('ShaderNodeCombineXYZ'); L.new(x.outputs[0],c.inputs[0]); L.new(x.outputs[1],c.inputs[1]); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(14,48,1); L.new(c.outputs[0],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=1.4; L.new(mp.outputs[0],n.inputs[0])
    r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.19,.026,.020,1); e[1].position=.74; e[1].color=(.80,.52,.38,1)
    for q,k in((.48,(.36,.062,.044)),(.60,(.44,.105,.070)),(.67,(.60,.29,.20))): w=e.new(q); w.color=(*k,1)
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=420; n2.inputs['Detail'].default_value=3; L.new(c.outputs[0],n2.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(n2.outputs[0],s.inputs[0]); s.inputs[1].default_value=.26; L.new(x.outputs[2],s.inputs[2]); g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=.93; g.inputs[2].default_value=1.05; L.new(s.outputs[0],g.inputs[0])
    b=N.new('ShaderNodeValToRGB'); L.new(n2.outputs[0],b.inputs[0]); e=b.color_ramp.elements; e[0].position=.42; e[0].color=(.022,.012,.008,1); e[1].position=.66; e[1].color=(.20,.085,.035,1)
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(g.outputs[0],m2.inputs[0]); L.new(r.outputs[0],m2.inputs[6]); L.new(b.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],p.inputs['Base Color']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.002; L.new(n.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal']); return m
def outline(seed):
    r=random.Random(seed); a=.062*r.uniform(.85,1.15); b=.040*r.uniform(.85,1.15); ph=[r.uniform(0,6.3) for _ in range(4)]; return lambda t:(1+.09*math.sin(2*t+ph[0])+.05*math.sin(3*t+ph[1])+.025*math.sin(7*t+ph[2]),a,b)
def grid(seed,nr=9,na=36):
    f=outline(seed); Q=[(0,0,0)]
    for i in range(1,nr+1):
        for j in range(na): t=2*math.pi*j/na; k,a,b=f(t); u=i/nr; Q.append((a*k*u*math.cos(t),b*k*u*math.sin(t),u))
    F=[(0,1+j,1+(j+1)%na) for j in range(na)]+[(1+(i-1)*na+j,1+i*na+j,1+i*na+(j+1)%na,1+(i-1)*na+(j+1)%na) for i in range(1,nr) for j in range(na)]; return np.array(Q),F
def mesh(name,P,F,Q,thick=.0030):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.shade_smooth(); me.materials.append(meat_mat()); a=me.attributes.new('uvr','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(Q+[[.01,.0,0]]).astype(np.float32).ravel()); return me
def thicken(o,t=.0032): s=o.modifiers.new('t','SOLIDIFY'); s.thickness=t; s.offset=0; return o
def slice_mesh(seed):
    n=f'slice{seed}'; me=bpy.data.meshes.get(n)
    if me: return me
    Q,F=grid(seed); r=random.Random(seed+50); k=r.uniform(2,6); w=r.uniform(40,70); ph=r.uniform(0,6); P=Q.copy(); P[:,2]=k*Q[:,1]**2*2.2-r.uniform(-2,3)*Q[:,0]**2+.0065*Q[:,2]**2*np.sin(Q[:,0]*w+ph)+.004*Q[:,2]*np.sin(Q[:,1]*90+ph); me=mesh(n,P,F,Q); return me
def slice_obj(seed): return thicken(link(bpy.data.objects.new('slice',slice_mesh(seed%9))))
def face_bvh(h):
    P=to_blender(h.P); F=[list(map(int,f)) for f in h.base['faceVerts'].reshape(-1,4) if (f<13380).all()]; return BVHTree.FromPolygons(P.tolist(),F)
def draped(h,x,z,ang,seed,slide=.0,off=.0045):
    """a slice hanging on a face at (x,z), turned by ang; shape 'slip' hangs lower. Returns object (fixed to the head), middle point, normal"""
    bv=getattr(h,'_bv',None) or face_bvh(h); h._bv=bv; Q,F=grid(seed); c,s=math.cos(ang),math.sin(ang)
    def lay(dz,sag):
        P=[];last=None
        for q in Q:
            u=x+q[0]*c-q[1]*s; v=z+dz+q[0]*s+q[1]*c; p,n,_,_=bv.ray_cast(V((u,-.6,v)),V((0,1,0))); y=p.y if p else 9; P.append([u,y,v])
        P=np.array(P); y0=np.median(P[P[:,1]<8,1]) if (P[:,1]<8).any() else h.sk['f']; lim=np.min(P[:,1])+.055; P[:,1]=np.minimum(P[:,1],lim)
        na=36
        for _ in range(3):    # no sharper than meat can bend
            R=P[1:,1].reshape(-1,na); A=(np.roll(R,1,1)+np.roll(R,-1,1)+2*R)/4; A[1:]=np.minimum(A[1:],A[:-1]+.012); P[1:,1]=np.minimum(P[1:,1],A.ravel())
        P[:,1]-=off+.003*Q[:,2]*np.sin(Q[:,0]*70+seed); return P
    P0=lay(0,0); o=thicken(h.weld(f'stuck{seed}_{len(h.parts)}',mesh('stuck',P0,F,Q),'Head')); o.modifiers.move(1,0)
    if slide: o.shape_key_add(name='Basis'); P1=lay(-slide,1); P1[:,2]-=.25*slide*np.clip(-(P0[:,2]-z)/.04,0,1); k=o.shape_key_add(name='slip'); k.data.foreach_set('co',P1.astype(np.float32).ravel()); k.value=0
    return o,V((x,float(np.median(P0[:,1])),z))
def nut():
    me=bpy.data.meshes.get('nut')
    if not me:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; me=o.data; me.name='nut'
        for v in me.vertices: q=v.co.copy(); k=1+.10*noise.noise(V((q.x*3,q.y*3,q.z*1.2)))+.05*noise.noise(q*9); v.co=V((q.x*.0115,q.y*.0115,q.z*.0155))*k
        m=mat('Nut',(.19,.095,.045),.6); t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=170; n.inputs['Detail'].default_value=4; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],n.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.09,.040,.018,1); r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(.36,.21,.11,1); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); me.shade_smooth(); bpy.data.objects.remove(o)
    return link(bpy.data.objects.new('nut',me))
def haze_mat(i):
    m=bpy.data.materials.new(f'Haze{i}'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; N.remove(p); d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.46,.27,.13,1); tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(tr.outputs[0],x.inputs[1]); L.new(d.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[0].default_value=1; L.new(w.outputs['Facing'],a.inputs[1]); b=N.new('ShaderNodeMath'); b.operation='POWER'; L.new(a.outputs[0],b.inputs[0]); b.inputs[1].default_value=2.2
    c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=.6; mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(i*2.3,i,0); L.new(c.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.36; r.inputs[2].default_value=.72; L.new(n.outputs[0],r.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(b.outputs[0],q.inputs[0]); L.new(r.outputs[0],q.inputs[1]); v=N.new('ShaderNodeValue'); v.name='fade'; z=N.new('ShaderNodeMath'); z.operation='MULTIPLY'; L.new(q.outputs[0],z.inputs[0]); L.new(v.outputs[0],z.inputs[1]); L.new(z.outputs[0],x.inputs[0]); return m,v
_h=[0]
def key(o,f,*ps): [o.keyframe_insert(p,frame=f) for p in ps]
def burst(fr,T,t0,src,aim,n=24,dur=.45,speed=5.5,spread=.10,slow=1.,seed=1,stick=None,floor=.004,nuts=5,dust=220,haze=5,dust_on=None,through=1.,big=1.,stop=None,vanish=False):
    """src(t),aim(t): world points. stick: [(person actor, [(x,z,angle,slide),...])]. slow: how fast the food's own clock runs. stop: distance past which loose slices drop."""
    r=random.Random(seed); S=[]
    if stick:
        a,L=stick; h=a.p; W=lambda p,t:a.point('Head',p,t)
        for i,(x,z,ang,sl) in enumerate(L):
            o,mid=draped(h,x,h.sk_mouth.z+z,ang,seed*10+i,sl); t1=t0+dur*(i+.6)/len(L)*.75/slow; th=t1+(W(mid,t1)-src(t1)).length/speed/slow; S.append((t1,th,o,mid,seed*10+i,sl))
    for i in range(n):
        k=S[i] if i<len(S) else None; t1=k[0] if k else t0+dur*r.random()**1.15/slow; o=slice_obj(k[4] if k else seed*7+i); o.rotation_mode='QUATERNION'; p0=src(t1); ax=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); w=r.uniform(4,13); q0=Quaternion((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); d=(aim(t1)-p0); D=d.length; d.normalize(); sd=d.cross(V((0,0,1))).normalized(); up=sd.cross(d)
        d=(d+sd*r.gauss(0,spread)+up*(r.gauss(0,spread)+.05)).normalized(); v=speed*r.uniform(.75,1.15); wait=None; land=None
        for f in fr:
            t=T(f); u=(t-t1)*slow; on=u>=0
            if k:
                on=on and t<k[1]; W1=W(k[3],k[1]); s=max(0,min(1,(t-t1)/(k[1]-t1))); p=p0.lerp(W1,s)+V((0,0,.10*math.sin(math.pi*s)*min(1,D)))
            elif on:
                p=p0+d*v*u+V((0,0,-.5*G*u*u)); 
                if stop and (p-p0).dot(d)>D*stop: us=D*stop/max(.1,v); p=p0+d*(v*us+ .25*v*(u-us)*math.exp(-3*(u-us)))+V((0,0,-.5*G*u*u))
                if p.z<floor: land=land or (p.x,p.y); p=V((land[0],land[1],floor+.004+.0015*(i%5)))
            else: p=p0
            o.location=p; qq=Quaternion(ax,w*max(0,u))@q0
            if vanish and on and not k and (p-p0).dot(d)>D*.97: on=False       # it is in his hand now
            if land: qq=Quaternion((0,0,1),i*1.7)
            o.rotation_quaternion=qq; g=min(1,.35+max(0,u)*9)*big*1.28; o.scale=(g,g,g*(.45 if land else 1)); o.hide_render=not on; key(o,f,'location','rotation_quaternion','scale','hide_render')
        if k:
            for f in fr:
                t=T(f); k[2].hide_render=t<k[1]; key(k[2],f,'hide_render')
                if k[5]: kb=k[2].data.shape_keys.key_blocks['slip']; kb.value=1-math.exp(-1.1*max(0,t-k[1]-.25)); kb.keyframe_insert('value',frame=f)
    for i in range(nuts):
        o=nut(); t1=t0+dur*(i+.5)/nuts/slow; p0=src(t1); d=(aim(t1)-p0).normalized(); d=(d+V((r.gauss(0,.10),r.gauss(0,.10),r.gauss(.08,.08)))).normalized(); v=speed*r.uniform(.8,1.2); D=(aim(t1)-p0).length; o.rotation_mode='XYZ'; hit=D/v*.93 if i%2 else 9; b=None
        for f in fr:
            u=(T(f)-t1)*slow; uu=max(0,u); p=p0+d*v*min(uu,hit)+V((0,0,-.5*G*uu*uu))
            if uu>hit: p-=d*1.3*(uu-hit); p+=V((r.uniform(0,0),0,1.6*(uu-hit)))
            if p.z<floor+.012: p.z=floor+.012+abs(math.sin(uu*11+i))*.09*math.exp(-2.5*uu)
            o.location=p; o.rotation_euler=(uu*17+i,uu*9,i); o.hide_render=u<0; o.scale=(big*1.1,)*3; key(o,f,'location','rotation_euler','hide_render','scale')
    if dust:
        dm=mat('NutDust',(.34,.19,.085),.9)
        for g in range(6):
            V_=[];F=[];rr=np.random.default_rng(seed*9+g); m=dust//6*3; dr=rr.normal(size=(m,3))*[.20,.20,.20]; sp=rr.uniform(.25,1.15,m)
            tet=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
            me=bpy.data.meshes.new('dust'); sz=rr.uniform(.0006,.0017,m)*big; t1=t0+dur*(g+.3)/6/slow; p0=src(t1); d=(aim(t1)-p0); D=d.length; d.normalize(); sd=d.cross(V((0,0,1))).normalized(); up=sd.cross(d); B=np.array([sd,d,up]); vel=(np.array([[0,1,0]])+dr)*sp[:,None]
            base=np.zeros((m*4,3)); me.from_pydata(base.tolist(),[],[(i*4+a,i*4+b,i*4+c) for i in range(m) for a,b,c in((0,1,2),(0,2,3),(0,3,1),(1,3,2))]); me.materials.append(dm); o=link(bpy.data.objects.new('dust',me)); o.visible_shadow=False
            # two shapes carry the cloud: 'far' = fully spread out, eased by drag
            far=(vel*D*1.12)@B; drift=rr.normal(size=(m,3))*.10; jit=(tet[None]*sz[:,None,None])
            o.shape_key_add(name='Basis').data.foreach_set('co',jit.reshape(-1).astype(np.float32)); a_=o.shape_key_add(name='far'); a_.slider_max=5; a_.data.foreach_set('co',(far[:,None]+jit).reshape(-1).astype(np.float32)); b_=o.shape_key_add(name='drift'); b_.slider_max=9; b_.data.foreach_set('co',((drift+[0,0,-.12])[:,None]+jit).reshape(-1).astype(np.float32)); o.location=p0
            for f in fr: u=(T(f)-t1)*slow; uu=max(0,u); a_.value=1-math.exp(-speed*.55*uu/max(.3,D)); b_.value=uu*1.1; o.hide_render=u<0; key(a_,f,'value'); key(b_,f,'value'); key(o,f,'hide_render')
    for i in range(haze):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; o.data.shade_smooth(); _h[0]+=1; m,v=haze_mat(_h[0]); o.data.materials.append(m); o.visible_shadow=False; t1=t0+dur*(i+.4)/haze/slow; p0=src(t1); d=aim(t1)-p0; e=(i+1)/haze; off=V((r.gauss(0,.05),r.gauss(0,.05),r.gauss(.03,.04)))
        for f in fr:
            u=(T(f)-t1)*slow; uu=max(0,u); s=1-math.exp(-4.2*uu); o.location=p0+d*s*e+off*s*2+V((0,0,.05*uu)); q=(.03+.20*s*(.6+.5*e)+.05*uu)*big; o.scale=(q,q,q*.85); o.hide_render=u<0 or uu>3.2; v.outputs[0].default_value=.62*math.exp(-1.15*uu)*min(1,uu*12+.2); v.outputs[0].keyframe_insert('default_value',frame=f); key(o,f,'location','scale','hide_render')
def dusty(h,fr,T,t0,amount=.8,parts=('body','hair','eyebrows')):
    """nutmeg settles on the face; amount grows quickly from t0"""
    for k in parts:
        o=h.parts.get(k)
        if not o: continue
        m=o.data.materials[0]; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; v=N.new('ShaderNodeValue'); gm=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=230; n.inputs['Detail'].default_value=4; L.new(gm.outputs['UV'],n.inputs[0]); big=N.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value=9; L.new(gm.outputs['UV'],big.inputs[0])
        a=o.data.attributes.new('nm','FLOAT','POINT'); c=np.empty(len(o.data.vertices)*3); (o.data.shape_keys.key_blocks[0].data if o.data.shape_keys else o.data.vertices).foreach_get('co',c); c=c.reshape(-1,3); sk=h.sk; w=np.clip((sk['f']+.105-c[:,1])/.06,0,1)*np.clip((c[:,2]-(sk['top']-.33))/.10,0,1); a.data.foreach_set('value',w.astype(np.float32)); at=N.new('ShaderNodeAttribute'); at.attribute_name='nm'
        def M(op,x,y): q=N.new('ShaderNodeMath'); q.operation=op; [L.new(z,q.inputs[i]) if hasattr(z,'links') else setattr(q.inputs[i],'default_value',z) for i,z in enumerate((x,y))]; return q.outputs[0]
        vr=N.new('ShaderNodeTexVoronoi'); vr.inputs['Scale'].default_value=210; vr.inputs['Randomness'].default_value=1; L.new(gm.outputs['UV'],vr.inputs['Vector']); sc_=N.new('ShaderNodeSeparateColor'); L.new(vr.outputs['Color'],sc_.inputs[0]); cov=M('MULTIPLY',M('MULTIPLY',v.outputs[0],at.outputs['Fac']),M('ADD',.45,big.outputs[0])); e=M('SUBTRACT',M('MULTIPLY',M('MULTIPLY',cov,.62),M('POWER',sc_.outputs[0],1.3)),vr.outputs['Distance']); f_=N.new('ShaderNodeMapRange'); f_.inputs[1].default_value=0; f_.inputs[2].default_value=.05; f_.inputs[4].default_value=.88; L.new(e,f_.inputs[0]); fc=M('MULTIPLY',f_.outputs[0],M('GREATER_THAN',cov,.02)); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(fc,x.inputs[0]); L.new(s,x.inputs[6]); x.inputs[7].default_value=(.33,.17,.075,1); L.new(x.outputs[2],p.inputs['Base Color'])
        for f in fr: v.outputs[0].default_value=amount*max(0,min(1,(T(f)-t0)/.35)); v.outputs[0].keyframe_insert('default_value',frame=f)
# ---------------------------------------------------------------- bread, sandwich, money, cane
def bread_mats():
    c=mat('Crumb',(.60,.42,.24),.9); t=c.node_tree
    if not t.nodes.get('cr'): n=t.nodes.new('ShaderNodeTexNoise'); n.name='cr'; n.inputs['Scale'].default_value=190; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs[0]); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.002; t.links.new(n.outputs[0],b.inputs['Height']); p=t.nodes['Principled BSDF']; t.links.new(b.outputs[0],p.inputs['Normal']); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[0].color=(.33,.19,.09,1); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=(.64,.46,.28,1); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],p.inputs['Base Color'])
    return c,mat('Crust',(.13,.052,.018),.55)
def bread(bite=False):
    """a slice of rye, flat in X (width) and Z (height), thin in Y"""
    a,b=bread_mats(); n=56; O=[]
    for i in range(n):
        t=2*math.pi*i/n; x=.062*math.copysign(abs(math.cos(t))**.75,math.cos(t)); z=.045*math.copysign(abs(math.sin(t))**.80,math.sin(t)); 
        if bite:
            d=math.hypot(x+.004,z-.052); k=.030
            if d<k: x,z=-.004+(x+.004)/max(d,1e-4)*k,.052+(z-.052)/max(d,1e-4)*k*(1+.08*math.sin(9*t)); z=min(z,.046)
        O.append((x,z))
    P=[];F=[]; rows=[(.93,-.0065),(1.,-.0045),(1.,.0045),(.93,.0065)]
    for s,y in rows: P+=[(x*s,y,z*s) for x,z in O]
    F=[(r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i) for r in range(3) for i in range(n)]; F+=[tuple(range(n-1,-1,-1)),tuple(range(3*n,4*n))]; me=bpy.data.meshes.new('bread'); me.from_pydata(P,[],F); me.materials.append(b); me.materials.append(a); me.polygons.foreach_set('material_index',[0]*(3*n)+[1,1]); return link(bpy.data.objects.new('bread',me))
def sandwich(bite=False,n=6):
    """two slices and a proper stack, lying in the XZ plane"""
    e=link(bpy.data.objects.new('sandwich',None)); th=.0052*n
    for sy in(-1,1): o=bread(bite); o.parent=e; o.location=(0,sy*(th/2+.006),0)
    for i in range(n): o=slice_obj(i+2); o.parent=e; o.rotation_euler=(math.pi/2,.0,0); o.location=((-1)**i*.006,-th/2+.0052*(i+.5),-.012 if bite else (-1)**(i//2)*.003); o.scale=(1.02,1.0 if not bite else .72,.30)
    return e
def bill():
    """a five dollar bill, a little curled, drawn from shapes, not a copy"""
    from setpieces import text,FONT
    g=mat('BillG',(.50,.58,.42),.7); d=mat('BillD',(.05,.16,.08),.7); V_=[];F=[]; n=14
    for i in range(n+1):
        x=-.078+.156*i/n; y=.010*math.sin(i/n*3.1)
        for z in(-.033,.033): V_.append((x,y,z))
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; me=bpy.data.meshes.new('bill'); me.from_pydata(V_,[],F); me.materials.append(g); me.shade_smooth(); L=[link(bpy.data.objects.new('bill',me))]; e=link(bpy.data.objects.new('Bill',None))
    yy=lambda x:.010*math.sin((x+.078)/.156*3.1)
    for s in(-1,1):
        for x,z,k in((-.060,.018,.022),(.060,-.018,.022),(0,0,.050),(-.060,-.018,.022),(.060,.018,.022)): q=text('5',(x,yy(x)+s*.0012,z),k,d,(90,0,0 if s<0 else 180)); L.append(q)
        for z in(-.030,.030): L.append(prim('box',V((0,yy(0)+s*.0005,z)),(.10,.0006,.0016),d,bevel=0))
    for q in L: q.parent=e
    return e
def coin():
    me=bpy.data.meshes.get('coin')
    if not me: o=prim('cyl',V((0,0,0)),(.0262,.0262,.0022),mat('Quarter',(.66,.66,.67),.24,1.),bevel=.0005,seg=40); q=K.join([o],'coin'); q.data.name='coin'; me=q.data; bpy.data.objects.remove(q)
    return link(bpy.data.objects.new('coin',me))
def cane():
    """white cane: handle at the origin, tip down -Z"""
    w=mat('CaneW',(.86,.86,.85),.35); r=mat('CaneR',(.65,.03,.03),.4); k=mat('CaneK',(.015,.015,.016),.6); return K.join([prim('cyl',V((0,0,-.02)),(.026,.026,.24),k,bevel=.004),prim('cyl',V((0,0,-.66)),(.014,.014,1.06),w,bevel=0),prim('cyl',V((0,0,-1.12)),(.0145,.0145,.22),r,bevel=0),prim('sph',V((0,0,-1.25)),(.028,.028,.036),w)],'cane')
def sack():
    """a laundry sack hanging from a fist at the origin"""
    m=fabric_m(); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=32); o=bpy.context.object
    for v in o.data.vertices: q=v.co.copy(); z=q.z; w=(.17+.05*(-z))*(1-max(0,(z-.35)/.65)**1.4*.90); f=1+.07*math.sin(9*math.atan2(q.y,q.x))*max(0,z+.2)+.10*noise.noise(q*2.3); k=math.sqrt(max(0,1-min(1,abs(z))**4))+.05; v.co=V((math.cos(math.atan2(q.y,q.x))*w*k*f,math.sin(math.atan2(q.y,q.x))*w*k*f,-.33+.33*z))
    o.data.materials.append(m); o.data.shade_smooth(); return o
def fabric_m():
    from people import fabric; return fabric('Sack',(.16,.26,.42),.95,300,.5)
