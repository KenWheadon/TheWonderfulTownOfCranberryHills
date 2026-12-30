"""The cast: the sushi master and the SEALs. Built on character.Human (CC0 MakeHuman data)."""
import bpy, os, math, random, numpy as np
from mathutils import Vector, Matrix
from character import Human, read_pack, to_blender, img, SCALE
HERE=os.path.dirname(os.path.abspath(__file__))
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mat(name,col=(.8,.8,.8),rough=.5,metal=0.,emit=0,**k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    for a,v in k.items(): p.inputs[a.replace('_',' ')].default_value=v
    return m
EX={'blink':{'eye-left-closure':1,'eye-right-closure':1},
 'smile':{'mouth-corner-puller':.9,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-part-later':.15},
 'smirk':{'mouth-corner-puller':.45,'eye-left-slit':.45,'eye-right-slit':.45,'eyebrows-left-extern-up':.5},
 'fierce':{'eyebrows-left-down':.9,'eyebrows-right-down':.9,'eye-left-slit':.5,'eye-right-slit':.5,'mouth-compression':.5},
 'yell':{'mouth-open':1.0,'mouth-upward-retraction':.5,'eyebrows-left-down':.7,'eyebrows-right-down':.7,'mouth-retraction':.3},
 'gape':{'mouth-open':1.2,'eye-left-opened-up':1,'eye-right-opened-up':1,'eyebrows-left-up':.9,'eyebrows-right-up':.9,'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6},
 'shock':{'eye-left-opened-up':1,'eye-right-opened-up':1,'eyebrows-left-up':1,'eyebrows-right-up':1,'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7},
 'full':{'mouth-pursing':.4,'mouth-compression':.6},
 'talk':{'mouth-open':.45,'mouth-part-later':.2}}
def shape(eth,old=0.,muscle='average',weight='average',ideal=.5):
    y=1-old; s={f'macrodetails/{eth}-male-young':y,f'macrodetails/universal-male-young-{muscle}muscle-{weight}weight':y}
    if old: s[f'macrodetails/{eth}-male-old']=old; s[f'macrodetails/universal-male-old-{muscle}muscle-{weight}weight']=old
    if ideal: s[f'macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions']=ideal
    return s
class Person(Human):
    """like Human, but wears several garments: outfits=[(name, material function or None, keep(rest positions)->mask or None)]"""
    def __init__(s,cfg):
        s.dress=cfg.pop('dress'); s.cut=cfg.pop('cut',{}); cfg.setdefault('expressions',EX); s.skip_eyes=False
        s.garments={}; s.puff=cfg.pop('puff',{})
        super().__init__(dict(cfg,outfit=None,shoes=None),HERE+'/human',HERE+'/mpfb') if False else s._build(cfg)
    def _build(s,cfg):
        from character import read_target
        s.cfg,s.data,s.mp=cfg,HERE+'/human',HERE+'/mpfb'; s.tex=s.data+'/textures'; _,b=read_pack(s.data+'/base.pack'); s.base=b
        P=b['positions'].reshape(-1,3).astype(np.float32); s.n=len(P); T=s.mp+'/targets/'
        for k,w in cfg['shape'].items(): P=P+w*read_target(T+k+'.target.gz',s.n)
        
        for k,w in cfg.get('base',{}).items(): P=P+w*read_target(f"{T}expression/units/{cfg.get('expression_set','caucasian')}/{k}.target.gz",s.n)
        s.P=P; s.expr={ex:sum(w*read_target(f"{T}expression/units/{cfg.get('expression_set','caucasian')}/{k}.target.gz",s.n) for k,w in parts.items()) for ex,parts in cfg['expressions'].items() if ex in cfg.get('faces',list(cfg['expressions']))}
        s.ground=P[:13380,1].min()*SCALE; s._rig(); s._weights(); s.parts={}; hidden=set()
        for name,mk,keep in s.dress:
            meta,a=read_pack(f'{s.data}/proxies/{name}.pack')
            if keep is None: hidden|=set(a['deleteVerts'].tolist())
            else:
                dv=np.array(a['deleteVerts'],int); dv=dv[dv<s.n]; hidden|=set(dv[keep(to_blender(s.P[dv])-[0,0,s.ground],0)].tolist())
            s.garment(name,mk,keep,meta,a)
        if cfg.get('hide'): hidden|=set(np.nonzero(cfg['hide'](s))[0].tolist())
        s._body(hidden)
        for k in('eyes','eyebrows','eyelashes','hair','teeth'):
            if cfg.get(k): s._proxy(k,cfg[k])
    def garment(s,name,mk,keep,meta,a):
        V=s._fit(meta,a,s.P); r=a['refs'].reshape(-1,3); w=np.clip(a['weights'].reshape(-1,3),0,None); W=(s.W[r]*w[:,:,None]).sum(1); W/=np.maximum(W.sum(1,keepdims=True),1e-6)
        B=to_blender(V)
        if s.puff.get(name):   # ease the cloth away from the body
            q=[a['faceVerts'][i] for i in range(0)]; c0=np.concatenate([[0],np.cumsum(a['faceSizes'].astype(int))]).astype(int); f4=np.array([a['faceVerts'][c0[i]:c0[i]+3] for i in range(len(a['faceSizes']))]); nn=np.cross(B[f4[:,1]]-B[f4[:,0]],B[f4[:,2]]-B[f4[:,0]]); N=np.zeros_like(B); [np.add.at(N,f4[:,k],nn) for k in range(3)]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); off=s.puff[name](B-[0,0,s.ground]); B=B+N*np.broadcast_to(np.asarray(off,float).reshape(-1,1),(len(B),1)); V=np.stack([B[:,0],B[:,2],-B[:,1]],1)/SCALE; V=V.astype(np.float32)
        ok=np.ones(len(V),bool) if keep is None else keep(B-[0,0,s.ground],1); sizes=a['faceSizes'].tolist(); F=[];U=[];c=0
        for k in sizes:
            f=a['faceVerts'][c:c+k]
            if ok[f].all(): F.append(f.tolist()); U.append(a['faceUVs'][c:c+k].tolist())
            c+=k
        used=np.unique(np.concatenate([np.asarray(f) for f in F])); mp=np.full(len(V),-1); mp[used]=np.arange(len(used)); F=[mp[f].tolist() for f in F]
        ob=s._mesh(name,V[used],F,U,a['uvs'].reshape(-1,2),W[used],{},1); ob['rest']=1; s.garments[name]=(to_blender(V[used]),F,W[used])
        at=ob.data.attributes.new('rest','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',to_blender(V[used]).ravel())
        s.kind=name; m=mk(s,name,meta) if mk else s.surface(name,name,meta); ob.data.materials.append(m); return ob
    def layer(s,name,src,faces,off,m,thick=.002,W=None,extra=None):
        """a second skin over some faces of a garment (apron, belt): same weights, pushed out"""
        V,F,WW=s.garments[src]; F=[F[i] for i in faces]; used=sorted({v for f in F for v in f}); mp={v:i for i,v in enumerate(used)}
        me=bpy.data.meshes.new(name); N=np.zeros_like(V); A=np.array([V[f[1]]-V[f[0]] for f in F]); B=np.array([V[f[-1]]-V[f[0]] for f in F]); n=np.cross(A,B)
        for f,k in zip(F,n): N[f]+=k
        N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); P=V[used]+N[used]*off; return s.skinned(name,P,[[mp[v] for v in f] for f in F],WW[used],m,thick)
    def skinned(s,name,P,F,W,m,thick=0,sub=1):
        me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(P).tolist(),[],F); me.shade_smooth(); ob=link(bpy.data.objects.new(name,me)); ob.parent=s.rig
        for j,b in enumerate(s.bones):
            i=np.nonzero(W[:,j]>1e-3)[0]
            if len(i):
                g=ob.vertex_groups.new(name=b)
                for k in i: g.add([int(k)],float(W[k,j]),'REPLACE')
        at=me.attributes.new('rest','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.asarray(P,np.float32).ravel())
        q=ob.modifiers.new('Rig','ARMATURE'); q.object=s.rig
        if thick: t=ob.modifiers.new('Thick','SOLIDIFY'); t.thickness=thick; t.offset=1
        if sub: u=ob.modifiers.new('Smooth','SUBSURF'); u.levels=0; u.render_levels=sub
        for x in(m if isinstance(m,list) else [m]): me.materials.append(x)
        s.parts[name]=ob; return ob
    def rigid(s,bone,objs,name):
        """merges objects (placed in rest space) into one mesh that follows one bone"""
        dg=bpy.context.evaluated_depsgraph_get(); dg.update(); V=[];F=[];M=[];mats=[]
        for o in objs:
            e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); mw=o.matrix_world.copy(); k=len(V); V+=[tuple(mw@v.co) for v in me.vertices]
            idx=[]
            for x in me.materials:
                if x not in mats: mats.append(x)
                idx.append(mats.index(x))
            for p in me.polygons: F.append([k+v for v in p.vertices]); M.append(idx[p.material_index] if idx else 0)
            bpy.data.objects.remove(o)
        W=np.zeros((len(V),len(s.bones)),np.float32); W[:,s.bones.index(bone)]=1; ob=s.skinned(name,V,F,W,mats,0,0); ob.data.polygons.foreach_set('material_index',M)
        ob.data.set_sharp_from_angle(angle=math.radians(35)); return ob
    def at(s,bone,end='head'): b=s.rig.data.bones[bone]; return (b.head_local if end=='head' else b.tail_local).copy()
def mouth_point(s):
    d=np.abs(s.expr['gape' if 'gape' in s.expr else 'talk'][:13380]).sum(1); B=to_blender(s.P[:13380]); k=B[d>d.max()*.6]; return Vector((0,float(k[:,1].min())+.012,float(np.median(k[:,2]))))
def attr(t,name='rest'): n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name=name; return n
def cloth(colour,grey='_dye',rough=.85,camo=None,normal=1.,sheen=.2,weave=None):
    """garment material: the garment's own folds and seams, in a new colour (or camouflage)"""
    def make(s,name,meta):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; mt=meta.get('material') or {}; f=mt['diffuse']; d=mt.get('dye')
        c=N.new('ShaderNodeTexImage'); c.image=img(s.tex+'/'+(d or f)); bw=N.new('ShaderNodeRGBToBW'); L.new(c.outputs[0],bw.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.15; r.inputs[2].default_value=.85; r.inputs[3].default_value=.55; r.inputs[4].default_value=1.15; L.new(bw.outputs[0],r.inputs[0])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=(*colour,1); L.new(r.outputs[0],mx.inputs[7]); a=attr(t)
        if camo:
            prev=None
            for i,(col,sc,th) in enumerate(camo):
                n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; n.inputs['Roughness'].default_value=.62; o=N.new('ShaderNodeMapping'); o.inputs[1].default_value=(i*7.3,i*3.1,0); o.inputs['Scale'].default_value=(1,1,1.7); L.new(a.outputs['Vector'],o.inputs[0]); L.new(o.outputs[0],n.inputs[0])
                g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=th; g.inputs[2].default_value=th+.012; L.new(n.outputs[0],g.inputs[0]); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(g.outputs[0],q.inputs[0]); q.inputs[7].default_value=(*col,1)
                if prev: L.new(prev.outputs[2],q.inputs[6])
                else: q.inputs[6].default_value=(*colour,1)
                prev=q
            L.new(prev.outputs[2],mx.inputs[6])
        L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Sheen Weight'].default_value=sheen; p.inputs['Specular IOR Level'].default_value=.25
        w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=420; L.new(a.outputs['Vector'],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.0008; L.new(w.outputs[0],b.inputs['Height'])
        if mt.get('normal'):
            n=N.new('ShaderNodeTexImage'); n.image=img(s.tex+'/'+mt['normal'],True); k=N.new('ShaderNodeNormalMap'); k.inputs['Strength'].default_value=normal; L.new(n.outputs[0],k.inputs['Color']); L.new(k.outputs[0],b.inputs['Normal'])
        L.new(b.outputs[0],p.inputs['Normal']); return m
    return make
def fabric(name,col,rough=.85,scale=500,bump=.3):
    m=mat(name,col,rough); t=m.node_tree; N,L=t.nodes,t.links; a=attr(t); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=scale; L.new(a.outputs['Vector'],w.inputs[0]); w2=N.new('ShaderNodeTexNoise'); w2.inputs['Scale'].default_value=9; w2.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],w2.inputs[0])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.001; L.new(w.outputs[0],b.inputs['Height']); c=N.new('ShaderNodeBump'); c.inputs['Strength'].default_value=.35; c.inputs['Distance'].default_value=.02; L.new(w2.outputs[0],c.inputs['Height']); L.new(c.outputs[0],b.inputs['Normal']); L.new(b.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Normal']); return m
def ring(at,R,h,m,tilt=0,n=40,name='ring',sx=1.,sy=1.):
    """a cloth band: closed loop, radius function R(angle)"""
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n; r=R(a)
        for z in(-h/2,-h/6,h/6,h/2): v.append((math.cos(a)*r*sx,math.sin(a)*r*sy,z))
    for i in range(n):
        for k in range(3): a=i*4+k; b=((i+1)%n)*4+k; f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(tilt,4,'X'); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; return o
def prim(kind,at,size,m,rot=(0,0,0),bevel=.004,seg=24,name='p'):
    if kind=='box': bpy.ops.mesh.primitive_cube_add(size=1)
    elif kind=='cyl': bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=seg)
    elif kind=='sph': bpy.ops.mesh.primitive_uv_sphere_add(radius=.5,segments=seg,ring_count=seg//2)
    o=bpy.context.object; o.name=name; o.data.transform(Matrix.Diagonal((*size,1))); o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X'); o.data.materials.append(m)
    if bevel and kind!='sph': b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2; b.limit_method='ANGLE'
    if kind!='box': o.data.shade_smooth()
    return o
def skull(s):
    """measured head: centre, half-width, front, back, top, brow height (rest space)"""
    B=to_blender(s.P[:13380]); j=s.bones.index('Head'); H=B[s.W[:13380,j]>.6]; top=H[:,2].max(); U=H[H[:,2]>top-.12]; lx=np.percentile(np.abs(U[:,0]),97); return dict(top=top,w=lx,f=U[:,1].min(),b=U[:,1].max(),y=(U[:,1].min()+U[:,1].max())/2,H=H)
def band_radius(sk,z,h,pad):
    H=sk['H']; Q=H[np.abs(H[:,2]-z)<h]; a=np.arctan2(Q[:,1]-sk['y'],Q[:,0]); r=np.hypot(Q[:,0],Q[:,1]-sk['y'])
    def R(t):
        d=np.abs((a-t+math.pi)%(2*math.pi)-math.pi); k=d<.22
        if t> -2.6 and t< -.5 or t>.5 and t<2.6 or True: v=r[k]
        return float(np.percentile(v,60) if len(v) else r.max())+pad
    T=np.linspace(-math.pi,math.pi,73); V=np.array([R(t) for t in T]); V=np.convolve(np.concatenate([V[-7:-1],V,V[1:7]]),np.ones(7)/7,'same')[6:-6]
    return lambda t: float(np.interp((t+math.pi)%(2*math.pi)-math.pi,T,V))
# ------------------------------------------------------------------ the sushi master
def chef(faces=None):
    cut=lambda B,g: B[:,2]>.70 if g else B[:,2]>.78
    legs=lambda B,g: B[:,2]<(1.02 if g else .98)
    cfg=dict(shape=shape('asian',.45,'average','average',.5),expression_set='asian',skin='skin_middleage_asian_male.jpg',base={'eye-left-opened-up':.45,'eye-right-opened-up':.45,'eyebrows-left-down':.25,'eyebrows-right-down':.25},eye_colour='eyes_brown.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow008',teeth='teeth_teeth_base',hair='hair_rehmanpolanski_hair_bun_brown',
      dress=[('outfit_male_casualsuit01',cloth((.028,.030,.036)),legs),('outfit_mindfront_kimono',cloth((.022,.045,.125),normal=1.2),cut),('shoes_shoes01',cloth((.02,.02,.022),rough=.5),None)])
    def hide(s):
        w=lambda *b: s.W[:,[s.bones.index(x) for x in b]].sum(1); B=to_blender(s.P); up=w('LeftArm','RightArm')>.35; sh=(w('LeftShoulder','RightShoulder')>.35)&(np.abs(B[:,0])>.066); back=(w('Spine','Spine1','Spine2')>.6)&((B[:,1]>.0)|(np.abs(B[:,0])>.10)); return up|sh|back
    cfg['hide']=hide; cfg['puff']={'outfit_mindfront_kimono':lambda B:np.where(B[:,2]<1.05,.016,.005),'outfit_male_casualsuit01':lambda B:np.where(B[:,2]>.72,-.010,0.)}; s=Person(cfg); sk=skull(s); tan_skin(s,(.86,.78,.70)); white=fabric('Linen',(.78,.76,.71))
    # hair: grey-black
    hm=s.parts['hair'].data.materials[0]; t=hm.node_tree; p=t.nodes['Principled BSDF']; tx=[n for n in t.nodes if n.type=='TEX_IMAGE'][0]; bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(tx.outputs[0],bw.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.008,.008,.009,1); e[1].position=.42; e[1].color=(.30,.30,.31,1); t.links.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.6
    # white headband with a tied knot
    z=sk['top']-.080; b=ring(Vector((0,sk['y'],z)),band_radius(sk,z,.02,.005),.027,white,tilt=math.radians(-9)); y=sk['b']+.018
    tails=[prim('box',Vector((sx*.012,y+.012,z-.055)),(.026,.003,.10),white,(math.radians(14),sx*math.radians(12),0),0) for sx in(-1,1)]; s.rigid('Head',[b,prim('sph',Vector((0,y,z-.012)),(.035,.022,.03),white,bevel=0)]+tails,'headband')
    beard(s,sk); apron(s,white); s.sk=sk; s.sk_mouth=mouth_point(s); return s
def tan_skin(s,c):
    t=s.parts['body'].data.materials[0].node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; k=p.inputs['Base Color'].links[0].from_socket; m=N.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; m.inputs[7].default_value=(*c,1); L.new(k,m.inputs[6]); L.new(m.outputs[2],p.inputs['Base Color'])
def beard(s,sk):
    """a short beard: a few thousand real hairs on the chin, jaw and lip, moving with the face"""
    F=s.base['faceVerts'].reshape(-1,4); B=to_blender(s.P); F=F[(F<13380).all(1)]; C=B[F].mean(1); j=s.bones.index('Head'); mouth=s.beard_at=None
    chin=sk['H'][sk['H'][:,1]<sk['f']+.05][:,2].min(); top=sk['top']; m=(s.W[F[:,0],j]>.5)&(C[:,1]<sk['y']+.02)
    # the lips: strongest movers when the mouth opens tell where the mouth is
    d=np.abs(s.expr.get('talk',s.expr[list(s.expr)[0]])[:13380]).sum(1); k=B[:13380][d>d.max()*.6]; zc=float(np.median(k[:,2])); s.mouth=Vector((0,float(k[:,1].min()),zc))
    x=np.abs(C[:,0]); zz=C[:,2]-zc
    goatee=(zz<-.014)&(zz>-.075)&(x<.034); jaw=(zz<-.020)&(zz>-.060)&(x>=.034)&(x<.052)&(C[:,1]<sk['f']+.075); lip=(zz>.011)&(zz<.021)&(x<.026)&(x>.002)&(C[:,1]<sk['f']+.03)
    pick=np.nonzero(m&(goatee|jaw|lip))[0]; rng=np.random.default_rng(3); n=5200; A=np.linalg.norm(np.cross(B[F[pick,1]]-B[F[pick,0]],B[F[pick,3]]-B[F[pick,0]]),axis=1); f=pick[rng.choice(len(pick),n,p=A/A.sum())]; u,v=rng.random(n),rng.random(n)
    w=np.stack([(1-u)*(1-v),u*(1-v),u*v,(1-u)*v],1)
    def roots(P): return (P[F[f]]*w[:,:,None]).sum(1)
    R=roots(B); e1=B[F[f,1]]-B[F[f,0]]; e2=B[F[f,3]]-B[F[f,0]]; N=np.cross(e1,e2); N/=np.linalg.norm(N,axis=1,keepdims=True); L=(.005+.005*rng.random(n))*np.where(R[:,2]>zc,.75,np.where(np.abs(R[:,0])<.024,1.6,.8)); down=np.array([0,-.15,-1.]); D=N*.28+down*.9+rng.normal(0,.18,(n,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); S=np.cross(D,N); S/=np.linalg.norm(S,axis=1,keepdims=True); wd=.00022
    def hairs(R): return np.stack([R-S*wd-N*.0004,R+S*wd-N*.0004,R+D*(L*.6)[:,None]+S*wd*.6,R+D*L[:,None]+down*.0015],1).reshape(-1,3)
    P=hairs(R); W=np.zeros((len(P),len(s.bones)),np.float32); W[:,j]=1; m0=mat('BeardDark',(.018,.017,.017),.5); m1=mat('BeardGrey',(.30,.29,.28),.5)
    ob=s.skinned('beard',P,[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)],W,[m0,m1],0,0); ob.data.polygons.foreach_set('material_index',(rng.random(n)<np.where(np.abs(R[:,0])<.02,.5,.28)).astype(int)); ob.shape_key_add(name='Basis')
    for k,dv in s.expr.items():
        q=hairs(roots(to_blender(s.P+dv))); sk_=ob.shape_key_add(name=k); sk_.value=0; sk_.data.foreach_set('co',q.astype(np.float32).ravel())
def apron(s,m):
    V,F,W=s.garments['outfit_mindfront_kimono']; C=np.array([V[f].mean(0) for f in F]); A=np.array([np.cross(V[f[1]]-V[f[0]],V[f[-1]]-V[f[0]]) for f in F]); A/=np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-9)
    waist=1.0+s.ground; s.layer('apron','outfit_mindfront_kimono',[i for i in range(len(F)) if C[i,2]<waist+.02 and A[i,1]<-.25 and abs(C[i,0])<.19 and C[i,1]<0],.012,m,.003)
    arm=[s.bones.index(b) for b in s.bones if 'Arm' in b or 'Hand' in b]; armw=W[:,arm].sum(1)
    s.layer('sash','outfit_mindfront_kimono',[i for i in range(len(F)) if waist-.045<C[i,2]<waist+.045 and armw[F[i]].max()<.3],.016,m,.003)
# ------------------------------------------------------------------ a Navy SEAL
CAMO=dict(colour=(.115,.095,.062),camo=[((.052,.056,.034),7,.50),((.20,.165,.11),11,.56),((.022,.021,.017),15,.60)])
FACES=[('caucasian','skin_young_caucasian_male.jpg','eyes_blue.png','eyebrows_eyebrow002'),('african','skin_young_african_male.jpg','eyes_darkbrown.png','eyebrows_eyebrow001'),('asian','skin_young_asian_male.jpg','eyes_brown.png','eyebrows_eyebrow003'),('caucasian','skin_middleage_caucasian_male.jpg','eyes_green.png','eyebrows_eyebrow004'),
 ('african','skin_middleage_african_male.jpg','eyes_brown.png','eyebrows_eyebrow006'),('caucasian','skin_young_caucasian_male2.jpg','eyes_grey.png','eyebrows_eyebrow008'),('asian','skin_middleage_asian_male.jpg','eyes_darkbrown.png','eyebrows_eyebrow009'),('caucasian','skin_old_caucasian_male.jpg','eyes_lightblue.png','eyebrows_eyebrow011')]
# number = k+1.  who becomes what: 1 pig, 2 llama, 3 rooster, 4 goat, 5 duck, 6 tortoise, 7 frog, 8 seal
TAPE=[(.95,.10,.38),(1.,.72,.02),(.80,.02,.02),(.02,.16,.90),(1.,.27,.01),(.01,.62,.62),(.36,.05,.80),(.85,.85,.85)]
OLD=[0,0,0,.4,.35,0,.4,.8]
def digit(n,at,size,rot,m):
    c=bpy.data.curves.new('n','FONT'); c.body=str(n); c.size=size; c.extrude=.0015; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); c.materials.append(m); o=link(bpy.data.objects.new('n',c)); o.matrix_world=Matrix.Translation(at)@rot; bpy.context.view_layer.update(); return o
def seal(k=0,detail=True):
    e,skin,eye,brow=FACES[k]; sh=shape(e,OLD[k],'max','average',.5)
    cfg=dict(shape=sh,expression_set=e,skin=skin,eye_colour=eye,eyes='eyes_high-poly',eyebrows=brow,teeth='teeth_teeth_base',faces=['blink','yell','gape','shock','full'],
      dress=[('outfit_male_casualsuit03',cloth(CAMO['colour'],camo=CAMO['camo']),None),('shoes_shoes02',cloth((.035,.030,.024),rough=.7),None)])
    if detail: cfg['eyelashes']='eyelashes_eyelashes01'
    s=Person(cfg); s.sk=sk=skull(s); tan=fabric('Nylon',(.10,.083,.055),.8,700,.5); dark=mat('Polymer',(.018,.018,.018),.45); shell=mat('HelmetShell',(.105,.088,.060),.62); glass=mat('Lens',(.01,.03,.02),.08); web=fabric('Web',(.075,.062,.042),.85,700,.5)
    # gloves
    me=s.parts['body'].data; me.materials.append(fabric('Glove',(.030,.028,.024),.7)); hands={s.parts['body'].vertex_groups[b].index for b in s.bones if 'Hand' in b and b in s.parts['body'].vertex_groups}
    hw=np.zeros(len(me.vertices))
    for v in me.vertices: hw[v.index]=sum(g.weight for g in v.groups if g.group in hands)
    for p in me.polygons:
        if min(hw[v] for v in p.vertices)>.35: p.material_index=1
    at=me.attributes.new('rest','FLOAT_VECTOR','POINT'); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); at.data.foreach_set('vector',co)
    s.k=k; helmet(s,sk,shell,dark,glass,web,k); vest(s,tan,web,dark); s.sk_mouth=mouth_point(s)
    return s
def helmet(s,sk,shell,dark,glass,web,k=0):
    c=Vector((0,sk['y']+.004,sk['top']-.085)); a,b,h=sk['w']+.026,(sk['b']-sk['f'])/2+.026,.085+.028; v=[];f=[]; nu,nv=48,14
    for j in range(nv+1):
        for i in range(nu):
            t=2*math.pi*i/nu; side=abs(math.cos(t))**3; back=max(0,math.sin(t)); front=max(0,-math.sin(t))
            low=-.012*front+.030*side-.045*back*(1-side*.8); ph=(j/nv)*math.pi/2; r=math.cos(ph)**.85; z=math.sin(ph)*h if j else 0; zz=low+(h-low)*math.sin(ph)
            v.append((c.x+math.cos(t)*a*r,c.y+math.sin(t)*b*r,c.z+zz))
    for j in range(nv):
        for i in range(nu): q=(i+1)%nu; f.append((j*nu+i,j*nu+q,(j+1)*nu+q,(j+1)*nu+i))
    me=bpy.data.meshes.new('shell'); me.from_pydata(v,[],f); me.materials.append(shell); me.shade_smooth(); o=link(bpy.data.objects.new('shell',me)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.010; q.offset=1; L=[o]
    tape=mat(f'Tape{k}',TAPE[k],.55); white=mat('Stencil',(.9,.9,.88),.6); bv=[];bf=[]
    for j in range(5):
        ph=(.10+.24*j/4)*math.pi/2
        for i in range(nu):
            t=2*math.pi*i/nu; side=abs(math.cos(t))**3; back=max(0,math.sin(t)); front=max(0,-math.sin(t)); low=-.012*front+.030*side-.045*back*(1-side*.8); r=math.cos(ph)**.85; bv.append((c.x+math.cos(t)*(a+.0125)*r,c.y+math.sin(t)*(b+.0125)*r,c.z+low+(h-low)*math.sin(ph)+.002))
    for j in range(4):
        for i in range(nu): q=(i+1)%nu; bf.append((j*nu+i,j*nu+q,(j+1)*nu+q,(j+1)*nu+i))
    me=bpy.data.meshes.new('tape'); me.from_pydata(bv,[],bf); me.materials.append(tape); me.shade_smooth(); L.append(link(bpy.data.objects.new('tape',me)))
    for sx in(-1,1): L.append(digit(k+1,Vector((sx*(a*.80+.013),c.y+.01,c.z+.082)),.062,Matrix.Rotation(sx*math.pi/2,4,'Z')@Matrix.Rotation(math.radians(48),4,'X'),white))
    L.append(digit(k+1,Vector((0,c.y+b*.76+.014,c.z+.080)),.066,Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(math.radians(46),4,'X'),white))
    fy=c.y-b
    L+=[prim('box',Vector((0,fy-.012,c.z+.050)),(.052,.016,.050),dark,(.35,0,0)),prim('box',Vector((0,fy-.030,c.z+.078)),(.030,.040,.018),dark,(.2,0,0))]
    for sx in(-1,1):
        L+=[prim('cyl',Vector((sx*.032,fy-.050,c.z+.112)),(.038,.038,.085),dark,(math.radians(62),0,0),.003),prim('cyl',Vector((sx*.032,fy-.050-.040,c.z+.112+.0225)),(.031,.031,.004),glass,(math.radians(62),0,0),.0)]
        L+=[prim('box',Vector((sx*(a+.010),c.y+.004,c.z+.046)),(.010,.11,.020),dark),prim('sph',Vector((sx*(a+.004),c.y+.004,c.z-.012)),(.045,.070,.085),dark,bevel=0)]
        if s is None: continue
        p0=Vector((sx*(a-.012),c.y-.030,c.z+.02)); p1=Vector((sx*.030,sk['f']+.028,sk['top']-.228)); d=p1-p0; L.append(prim('box',(p0+p1)/2,(.012,.003,d.length),web,bevel=0)); L[-1].matrix_world=Matrix.Translation((p0+p1)/2)@d.to_track_quat('Z','X').to_matrix().to_4x4()
    if s: L.append(prim('box',Vector((sk['w']*.0,sk['f']+.026,sk['top']-.232)),(.066,.026,.008),web))
    L.append(prim('box',Vector((0,c.y+b-.01,c.z+.05)),(.06,.03,.045),web,(-.3,0,0),.008)); 
    if s is None: return L
    s.rigid('Head',L,'helmet')
def helmet_prop(k=0):
    import props; sk=dict(w=.078,f=-.10,b=.10,y=0,top=0.); return props.join(helmet(None,sk,mat('HelmetShell',(.105,.088,.060),.62),mat('Polymer',(.018,.018,.018),.45),mat('Lens',(.01,.03,.02),.08),fabric('Web',(.075,.062,.042),.85,700,.5),k),'helmet')
def vest(s,tan,web,dark):
    V,F,W=s.garments['outfit_male_casualsuit03']; j=[s.bones.index(b) for b in('Spine','Spine1','Spine2')]; T=V[W[:,j].sum(1)>.8]; sh=s.at('LeftArm').z; z1=sh-.015; z0=z1-.31; Q=T[(T[:,2]>z0)&(T[:,2]<z1)&(np.abs(T[:,0])<.12)]; f,b=Q[:,1].min(),Q[:,1].max(); zc=(z0+z1)/2; hw=float(np.percentile(np.abs(T[(np.abs(T[:,2]-(z0+.06))<.04)][:,0]),98)); L=[]
    L+=[prim('box',Vector((0,f-.014,zc)),(.265,.032,.315),tan,bevel=.014),prim('box',Vector((0,b+.014,zc)),(.265,.032,.33),tan,bevel=.014)]
    for sx in(-1,1):
        L.append(prim('box',Vector((sx*(hw+.006),(f+b)/2,z0+.075)),(.022,b-f+.03,.135),web,bevel=.006)); L.append(prim('box',Vector((sx*.095,f-.012,z1+.0)),(.05,.012,.10),web,(-.35,0,0)))
        pts=[Vector((sx*.095,f-.008,z1-.01)),Vector((sx*.10,f+.035,z1+.060)),Vector((sx*.105,(f+b)/2,z1+.092)),Vector((sx*.10,b-.03,z1+.062)),Vector((sx*.095,b+.008,z1-.01))]
        for p,q in zip(pts,pts[1:]): d=q-p; o=prim('box',(p+q)/2,(.052,.014,d.length+.012),web,bevel=.004); o.matrix_world=Matrix.Translation((p+q)/2)@Matrix(((1,0,0),(0,1,0),(0,0,1))).to_4x4()@d.to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Rotation(math.pi/2,4,'Z'); L.append(o)
    for i in(-1,0,1): L.append(prim('box',Vector((i*.082,f-.045,z0+.075)),(.074,.034,.135),web,bevel=.008)); L.append(prim('box',Vector((i*.082,f-.048,z0+.150)),(.056,.022,.045),dark,bevel=.004))
    L.append(prim('box',Vector((.075,f-.042,z1-.065)),(.06,.03,.10),web,bevel=.008)); L.append(prim('cyl',Vector((.098,f-.040,z1+.03)),(.008,.008,.16),dark,bevel=0)); L.append(prim('box',Vector((-.06,f-.034,z1-.045)),(.085,.004,.05),mat('Patch',(.02,.045,.02),.8),bevel=0))
    white=mat('Stencil',(.9,.9,.88),.6); tp=mat(f'Tape{s.k}',TAPE[s.k],.55)
    L.append(digit(s.k+1,Vector((0,b+.078,z0+.10)),.15,Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),white)); L.append(digit(s.k+1,Vector((-.06,f-.038,z1-.045)),.075,Matrix.Rotation(math.pi/2,4,'X'),white))
    for sx in(-1,1): L.append(prim('box',Vector((sx*.10,(f+b)/2,z1+.103)),(.056,.06,.010),tp,bevel=.003))
    for k in range(4): L.append(prim('box',Vector((0,b+.032,z1-.05-k*.055)),(.25,.005,.022),web,bevel=.001))
    L.append(prim('box',Vector((0,b+.05,z0+.10)),(.20,.05,.17),web,bevel=.018)); s.rigid('Spine2',L,'vest'); hz=s.at('LeftUpLeg').z
    s.layer('belt','outfit_male_casualsuit03',[i for i,q in enumerate(F) if abs(V[q][:,2].mean()-(hz+.085))<.028],.014,web,.004)
    B=[prim('box',Vector((-(hw+.03),.0,hz-.05)),(.035,.075,.17),dark,bevel=.008)]; s.rigid('RightUpLeg',B,'holster')
