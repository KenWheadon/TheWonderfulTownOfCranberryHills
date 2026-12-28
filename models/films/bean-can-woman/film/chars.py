"""MakeHuman (CC0) people from vrm-avatar-maker's asset files, as posable Blender characters."""
import bpy, json, gzip, os, numpy as np
from mathutils import Matrix, Vector, Quaternion
A=os.path.expanduser('~/w/assets/vrm/web/assets/')
KD={'f':'<f4','I':'<u4','h':'<i2','H':'<u2'}
def loadbin(name,layout):
    raw=np.frombuffer(gzip.open(A+name+'.bin.gz').read(),np.uint8); out={}
    for k,e in layout.items():
        o,c,kind=e[:3]; fl=e[3] if len(e)>3 else None; sz=np.dtype(KD[kind]).itemsize
        b=raw[o:o+c*sz]
        if fl in('planes','xyz'):
            b=np.stack([b[:c],b[c:2*c]],1).reshape(-1)
            a=np.frombuffer(b.tobytes(),KD[kind])
            if fl=='xyz': a=a.reshape(3,-1).T.reshape(-1)
        else: a=np.frombuffer(b.tobytes(),KD[kind])
        out[k]=a
    return out
J=lambda n:json.load(open(A+n+'.json'))
_b=J('base'); _bb=loadbin('base',_b['layout']); N=_b['vertexCount']; REST=_bb['positions'].reshape(-1,3).astype(float)
_r=J('rig'); _rb=loadbin('skin',_r['layout']); JO=_rb['joints'].reshape(N,4); WE=_rb['weights'].reshape(N,4)
def sparse(b,n): return np.cumsum(b[n+':g'].astype(int))-1, b[n+':d'].reshape(-1,3).astype(float)
_m=J('macros'); T={}
_mb=loadbin('macros',_m['layout'])
_more=loadbin(_m['more']['file'].replace('.bin',''),_m['more']['layout'])
for n in _m['targets']:
    for b in(_mb,_more):
        if n+':g' in b: T[n]=sparse(b,n)
_mo=J('modifiers'); _mob=loadbin('modifiers',_mo['layout'])
for n in _mo['targets']: T[n]=sparse(_mob,n)
_f=J('faces'); _fb=loadbin('faces',_f['layout']); FACE={}
for n in _f['targets']:
    i,d=sparse(_fb,n); D=np.zeros((N,3)); D[i]=d*_f['quant']; FACE[n]=D
def comps(name,v):
    o=[]
    for p in _m['macro']['macrotargets'][name]['parts']:
        if p['lowest']<v<p['highest']:
            t=(v-p['lowest'])/(p['highest']-p['lowest'])
            if p.get('low'): o.append((p['low'],1-t))
            if p.get('high'): o.append((p['high'],t))
    return o
def morph(body,face):
    P=REST.copy(); c={k:comps(k,body[k]) for k in('gender','age','muscle','weight')}; st=[]
    for r,rw in body['race'].items():
        for a,aw in c['age']:
            for g,gw in c['gender']: st.append((f'{r}-{g}-{a}',rw*aw*gw))
    for g,gw in c['gender']:
        for a,aw in c['age']:
            for m,mw in c['muscle']:
                for w,ww in c['weight']: st.append((f'universal-{g}-{a}-{m}-{w}',gw*aw*mw*ww))
    for m in _mo['modifiers']:
        v=face.get(m['id'],0)
        for t in (m['decr'] if v<0 else m['incr']) or []:
            if v: st.append((t,abs(v)))
    for n,w in st:
        if w>.01 and n in T: i,d=T[n]; P[i]+=d*w*_m['quant']
    return P
def conv(p): p=np.asarray(p); return np.stack([p[...,0],-p[...,2],p[...,1]],-1)/10   # -> metres, z up, faces -y
def img(path,data=False):
    im=bpy.data.images.load(path,check_existing=True)
    if data: im.colorspace_settings.name='Non-Color'
    return im
def bsdf(mat):
    return next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def mat_tex(name,tex,rough=.7,alpha=False,tint=None,sss=0,bump=0,bscale=400,sat=1,val=1,sheen=0,spec=.5,flat=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=bsdf(m); L=nt.links.new
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(tex); col=t.outputs[0]
    if sat!=1 or val!=1:
        h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val
        L(col,h.inputs['Color']); col=h.outputs[0]
    if tint:
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1
        L(col,x.inputs[6]); x.inputs[7].default_value=(*tint,1); col=x.outputs[2]
    L(col,b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    if alpha: L(t.outputs[1],b.inputs['Alpha'])
    if sss:
        b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.35,.2); b.inputs['Subsurface Scale'].default_value=.006
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=2
        c=nt.nodes.new('ShaderNodeTexCoord'); L(c.outputs['UV'],n.inputs['Vector'])
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.001; L(n.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal'])
    return m
BONES=_r['bones']; BN=[b['name'] for b in BONES]; PAR=[b['parent'] for b in BONES]
DELZ={'mindfront_kimono':.552,'toigo_basic_tucked_t-shirt':.552}
class Person:
    def __init__(s,name,body,face,skin,items,eye='brown',coll=None,hide_shoes=False):
        s.name=name; s.P=morph(body,face); s.objs={}; s.coll=coll or bpy.context.scene.collection
        def jp(e):
            if 'cube' in e: return s.P[_r['cubes'][e['cube']]].mean(0) if isinstance(_r['cubes'],dict) else None
            return s.P[e['mean']].mean(0) if 'mean' in e else s.P[e['vertex']]
        s.head=np.array([conv(jp(b['head'])) for b in BONES]); s.tail=np.array([conv(jp(b['tail'])) for b in BONES])
        ad=bpy.data.armatures.new(name+'_rig'); s.arm=bpy.data.objects.new(name+'_rig',ad); s.coll.objects.link(s.arm)
        bpy.context.view_layer.objects.active=s.arm; bpy.ops.object.mode_set(mode='EDIT')
        eb=[]
        for i,b in enumerate(BONES):
            e=ad.edit_bones.new(b['name']); e.head=s.head[i]; t=s.tail[i]
            if np.linalg.norm(t-s.head[i])<.005: t=s.head[i]+[0,-.03,0]
            e.tail=t; eb.append(e)
            if PAR[i]>=0: e.parent=eb[PAR[i]]
        bpy.ops.object.mode_set(mode='OBJECT'); s.arm.hide_render=True
        s.restR=[ad.bones[n].matrix_local.to_quaternion() for n in BN]
        for pb in s.arm.pose.bones: pb.rotation_mode='QUATERNION'
        hid=np.zeros(N,bool); its={}
        for id_,m in items.items():
            info=J('items/'+id_); b=loadbin('items/'+id_,info['layout']); its[id_]=(info,b,m)
            dl=b['delete']; hid[dl[conv(REST)[dl,2]<DELZ.get(id_,9)]]=True
        s.hid=hid; src=_bb['source']; tri=_bb['indices'].reshape(-1,3); uv=_bb['uv'].reshape(-1,2)
        s.body=s.mesh('body',s.P,src,tri[~hid[src[tri]].any(1)],uv,JO,WE,FACE,skin)
        for id_,(info,b,m) in its.items():
            sc=info['scale']; S=np.array([abs(s.P[sc[a][0],k]-s.P[sc[a][1],k])/sc[a][2] if a in sc and sc[a] else 1 for k,a in enumerate('xyz')])
            R=b['refs'].reshape(-1,3); W=b['weights'].reshape(-1,3); O=b['offsets'].reshape(-1,3)
            fit=lambda Q:(Q[R]*W[...,None]).sum(1)
            P=fit(s.P)+O*S; dense=np.zeros((len(R),len(BN)))
            for k in range(3):
                for q in range(4): np.add.at(dense,(np.arange(len(R)),JO[R[:,k],q]),W[:,k]*WE[R[:,k],q])
            dense=np.clip(dense,0,None); jo=np.argsort(-dense,1)[:,:4]; we=np.take_along_axis(dense,jo,1); we/=we.sum(1,keepdims=True)+1e-9
            fs={n:fit(D) for n,D in FACE.items()} if info['kind'] in('eyebrows','eyes','teeth','tongue','eyelashes','moustache','beard') or id_ in('eyelashes01','tongue01','teeth_front') else {}
            if info['kind']=='eyes' or id_=='low-poly': fs={}
            tri=b['indices'].reshape(-1,3)
            if id_=='teeth_front': jy=fs['jawOpen'][b['source'][tri]][...,1]; tri=tri[(jy.max(1)-jy.min(1))<.04]
            s.objs[id_]=s.mesh(id_,P,b['source'],tri,b['uv'].reshape(-1,2),jo,we,fs,m)
        s.keyed=[o for o in [s.body,*s.objs.values()] if o.data.shape_keys]
        s.reset()
    def mesh(s,n,P,src,tri,uv,jo,we,faces,mat):
        me=bpy.data.meshes.new(f'{s.name}_{n}'); vp=conv(P)
        used=np.unique(src[tri]); rm=-np.ones(len(vp),int); rm[used]=np.arange(len(used))
        F=rm[src[tri]]; good=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]); F=F[good]; tr=tri[good]
        me.from_pydata(vp[used].tolist(),[],F.tolist()); me.shade_smooth()
        l=me.uv_layers.new(); u=uv[tr.reshape(-1)].copy()
        l.data.foreach_set('uv',u.astype('f').reshape(-1))
        o=bpy.data.objects.new(me.name,me); s.coll.objects.link(o); me.materials.append(mat)
        for b in range(len(BN)):
            w=(we*(jo==b)).sum(1)[used]; ix=np.nonzero(w>1e-4)[0]
            if len(ix):
                g=o.vertex_groups.new(name=BN[b])
                for i in ix: g.add([int(i)],float(w[i]),'REPLACE')
        if faces:
            o.shape_key_add(name='Basis')
            for fn,D in faces.items():
                d=conv(D)[used]
                if abs(d).max()<1e-5: continue
                k=o.shape_key_add(name=fn); k.data.foreach_set('co',(vp[used]+d).astype('f').reshape(-1))
        o.modifiers.new('arm','ARMATURE').object=s.arm; o.parent=s.arm; return o
    # --- posing: rotations are in the character's own rest axes (x = their left, -y = forward, z = up)
    def reset(s): s.q={}; s.G={}; s.root=(Vector((0,0,0)),Quaternion()); s.f={}; s.scale={}
    def solve(s):
        """forward kinematics in armature space"""
        s.G=getattr(s,'G',{}); G=[None]*len(BN); p=[None]*len(BN)
        for i,n in enumerate(BN):
            par=PAR[i]
            if par<0: G[i]=s.root[1].copy(); p[i]=Vector(s.head[i])+s.root[0]
            else:
                p[i]=p[par]+G[par]@Vector(s.head[i]-s.head[par])
                G[i]=s.G[n].copy() if n in s.G else G[par]@s.q.get(n,Quaternion())
        s.gp=p; s.gG=G; return p,G
    def pos(s,n): return s.gp[BN.index(n)]
    def ik(s,up,lo,end,target,pole,pole_rest):
        """two-bone IK. target and pole direction in armature space"""
        s.G.pop(up,None); s.G.pop(lo,None); s.solve(); a,b,c=[BN.index(n) for n in(up,lo,end)]
        h=s.gp[a]; v1=Vector(s.head[b]-s.head[a]); v2=Vector(s.head[c]-s.head[b]); l1,l2=v1.length,v2.length
        d=Vector(target)-h; D=min(d.length,(l1+l2)*.999); d.normalize(); D=max(D,abs(l1-l2)+.02)
        pl=Vector(pole); pl=(pl-d*pl.dot(d)).normalized(); ca=(l1*l1+D*D-l2*l2)/(2*l1*D); ca=max(-1,min(1,ca))
        e=h+d*(l1*ca)+pl*(l1*(1-ca*ca)**.5); t=h+d*D
        def fr(x,y):
            x=x.normalized(); y=(y-x*y.dot(x)).normalized(); z=x.cross(y); return Matrix((x,y,z)).transposed()
        pr=Vector(pole_rest)
        s.G[up]=(fr(e-h,pl)@fr(v1,pr).transposed()).to_quaternion(); s.G[lo]=(fr(t-e,pl)@fr(v2,pr).transposed()).to_quaternion()
        s.solve(); return e
    def arm_ik(s,side,target,pole=(0,.6,-1)): return s.ik('upperarm_'+side,'lowerarm_'+side,'hand_'+side,target,pole,(0,1,0))
    def leg_ik(s,side,target,pole=(0,-1,0)): return s.ik('thigh_'+side,'calf_'+side,'foot_'+side,target,pole,(0,-1,0))
    def key(s,fr):
        s.solve(); pb=s.arm.pose.bones
        for i,n in enumerate(BN):
            par=PAR[i]; gp=s.gG[par] if par>=0 else Quaternion(); R=s.restR[i]
            q=R.inverted()@(gp.inverted()@s.gG[i])@R; b=pb[n]
            o=getattr(s,'_lq',{}).get(n)
            if o and o.dot(q)<0: q=-q
            s.__dict__.setdefault('_lq',{})[n]=q.copy(); b.rotation_quaternion=q; b.keyframe_insert('rotation_quaternion',frame=fr)
            if n in s.scale: b.scale=[s.scale[n]]*3; b.keyframe_insert('scale',frame=fr)
        r=pb['Root']; r.location=s.restR[0].inverted()@s.root[0]; r.keyframe_insert('location',frame=fr)
        for o in s.keyed:
            for k in o.data.shape_keys.key_blocks[1:]:
                k.value=max(0,min(1.3,s.f.get(k.name,0))) if True else 0; k.slider_max=1.5; k.keyframe_insert('value',frame=fr)
def rot(x=0,y=0,z=0):
    from math import radians as r
    return Quaternion((0,0,1),r(z))@Quaternion((0,1,0),r(y))@Quaternion((1,0,0),r(x))
TX=A+'textures/'
def always(eye):
    e=mat_tex('eye_'+eye,TX+f'eye_{eye}.jpg',.08,alpha=False); bsdf(e).inputs['Coat Weight'].default_value=.6
    t=mat_tex('teeth',TX+'teeth_front.jpg',.2); la=mat_tex('lash',TX+'eyelashes01.webp',.6,alpha=True)
    import glob; g=glob.glob(TX+'tongue01*')
    to=mat_tex('tongue',g[0],.35) if g else t
    return {'low-poly':e,'eyelashes01':la,'teeth_front':t,'tongue01':to}
def make_man(coll=None,shoes=True):
    skin=mat_tex('skinM',TX+'skin_middleage_caucasian_male.jpg',.48,sss=.12,bump=.25,bscale=900)
    it=always('brown'); it['short02']=mat_tex('hairM',TX+'short02.webp',.5,alpha=True,val=.8)
    it['eyebrow009']=mat_tex('browM',TX+'eyebrow009.webp',.7,alpha=True)
    it['namuhekam_male_polo_shirt']=mat_tex('polo',TX+'namuhekam_male_polo_shirt.jpg',.85,tint=(.62,.68,.74),bump=.3,bscale=700,sheen=.15)
    it['toigo_wool_pants']=mat_tex('pants',TX+'toigo_wool_pants.jpg',.9,tint=(1.0,.86,.66),val=2.0,bump=.3,bscale=600)
    if shoes: it['shoes01']=mat_tex('shoes',TX+'shoes01.jpg',.5)
    return Person('Man',dict(gender=1,age=.62,muscle=.5,weight=.6,race={'caucasian':1}),dict(noseSize=.3,noseLength=.3,chinWidth=.2,headWidth=.15),skin,it,coll=coll)
def make_cop(coll=None):
    skin=mat_tex('skinC',TX+'skin_middleage_african_male.jpg',.45,sss=.08,bump=.25,bscale=900)
    it=always('brownlight'); it['short04']=mat_tex('hairC',TX+'short04.webp',.6,alpha=True)
    it['eyebrow008']=mat_tex('browC',TX+'eyebrow008.webp',.7,alpha=True)
    it['rehmanpolanski_moustache_viking']=mat_tex('mous',TX+'rehmanpolanski_moustache_viking.webp',.7,alpha=True,val=.25)
    it['namuhekam_male_polo_shirt']=mat_tex('uni',TX+'namuhekam_male_polo_shirt.jpg',.8,tint=(.05,.075,.15),bump=.3,bscale=700,sheen=.1)
    it['toigo_wool_pants']=mat_tex('unip',TX+'toigo_wool_pants.jpg',.85,tint=(.25,.3,.5),bump=.3,bscale=600)
    it['shoes03']=mat_tex('shoeC',TX+'shoes03.jpg',.35)
    return Person('Cop',dict(gender=1,age=.66,muscle=.7,weight=.72,race={'african':1}),dict(chinWidth=.5,headWidth=.2),skin,it,coll=coll)
