"""MakeHuman-derived (CC0) people as Blender rigs. Local space: metres, z up, facing -Y."""
import bpy,json,gzip,numpy as np,os
from mathutils import Matrix,Vector,Quaternion
A='@AV@/assets/vrm/web/assets/'
TY=dict(f='<f4',I='<u4',h='<i2',H='<u2')
J=lambda p:json.load(open(A+p))
def Bin(p,layout):
    raw=bytearray(gzip.open(A+p+'.gz').read());o={}
    for n,(off,c,k,*fl) in layout.items():
        sz=np.dtype(TY[k]).itemsize;b=np.frombuffer(bytes(raw[off:off+c*sz]),np.uint8)
        if fl:
            v=(b[:c].astype(np.uint16)|(b[c:].astype(np.uint16)<<8)).view(TY[k])
            if fl[0]=='xyz': v=v.reshape(3,-1).T
            o[n]=v
        else: o[n]=b.view(TY[k])
    return o
def sparse(info,b):
    q=info['quant'];return {n[:-2]:(np.cumsum(b[n].astype(int))-1,b[n[:-2]+':d'].astype(np.float32)*q) for n in b if n.endswith(':g')}
bi=J('base.json');B=Bin('base.bin',bi['layout']);N=bi['vertexCount']
mi=J('macros.json');T=sparse(mi,Bin('macros.bin',mi['layout']));T.update(sparse(mi,Bin('macros-more.bin',mi['more']['layout'])))
mo=J('modifiers.json');T.update(sparse(mo,Bin('modifiers.bin',mo['layout'])))
fi=J('faces.json');FS={}
for n,(i,d) in sparse(fi,Bin('faces.bin',fi['layout'])).items():
    z=np.zeros((N,3),np.float32);z[i]=d;FS[n]=z
rig=J('rig.json');S=Bin('skin.bin',rig['layout']);NB=len(rig['bones'])
W=np.zeros((N,NB),np.float32);np.add.at(W,(np.repeat(np.arange(N),4),S['joints'].astype(int)),S['weights'])
def comps(name,v):
    o=[]
    for p in mi['macro']['macrotargets'][name]['parts']:
        if p['lowest']<v<p['highest']:
            t=(v-p['lowest'])/(p['highest']-p['lowest'])
            o+=[(p['low'],1-t)]if p['low'] else[];o+=[(p['high'],t)]if p['high'] else[]
    return o
def morph(body,face):
    P=B['positions'].reshape(-1,3).copy();c={k:comps(k,body[k]) for k in('gender','age','muscle','weight')};st=[]
    tot=sum(body['race'].values())
    for r,w in body['race'].items():
        st+=[(f'{r}-{g}-{a}',w/tot*gw*aw) for a,aw in c['age'] for g,gw in c['gender']]
    st+=[(f'universal-{g}-{a}-{m}-{e}',gw*aw*mw*ew) for g,gw in c['gender'] for a,aw in c['age'] for m,mw in c['muscle'] for e,ew in c['weight']]
    for m in mo['modifiers']:
        v=face.get(m['id'],0)
        if v: st+=[(t,abs(v)) for t in m['decr' if v<0 else 'incr']]
    for n,w in st:
        if n in T and w>.003: i,d=T[n];P[i]+=d*w
    return P
def cv(P): return np.stack([P[:,0],-P[:,2],P[:,1]],1)/10
_img={}
def img(path,noncolor=False):
    if path not in _img: _img[path]=bpy.data.images.load(path)
    if noncolor:_img[path].colorspace_settings.name='Non-Color'
    return _img[path]
def mat(name,tex=None,color=None,rough=.6,alpha=False,sss=0,tint=None,spec=.5,bump=0,metal=0,coat=0,gain=1,sheen=0,bumpscale=400):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if color:b.inputs['Base Color'].default_value=(*color,1)
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=img(tex);out=t.outputs['Color']
        if tint or gain!=1:
            x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1
            nt.links.new(out,x.inputs[6]);x.inputs[7].default_value=(*[c*gain for c in (tint or(1,1,1))],1);out=x.outputs[2]
        nt.links.new(out,b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if sss:
        b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.006
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bumpscale;n.inputs['Detail'].default_value=2
        c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['UV' if bumpscale>900 else 'Object'],n.inputs['Vector'])
        u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.002
        nt.links.new(n.outputs['Fac'],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
class Human:
    def __init__(s,name,body,face={},items={},skin='skin_middleage_caucasian_male.jpg',skintint=None,eyes='brown',mats={},extra=None,headscale=1,keepface=None,shapes=True,bodycut=None):
        """items: {item_id: dict(mat kwargs)}; extra(P_morphed)->list of (name,refs,weights,offsets,faces,uv|None,material)"""
        s.name=name;P=s.P=morph(body,face);s.V=cv(P)
        ad=bpy.data.armatures.new(name);s.arm=bpy.data.objects.new(name,ad);bpy.context.scene.collection.objects.link(s.arm)
        bpy.context.view_layer.objects.active=s.arm;bpy.ops.object.mode_set(mode='EDIT')
        pt=lambda e:Vector(s.V[rig['cubes'][e['cube']] if 'cube' in e else e['mean']].mean(0))
        eb=[]
        for b in rig['bones']:
            x=ad.edit_bones.new(b['name']);x.head=pt(b['head']);x.tail=pt(b['tail'])
            if (x.tail-x.head).length<.002:x.tail=x.head+Vector((0,0,.05))
            if b['parent']>=0:x.parent=eb[b['parent']]
            eb.append(x)
        bpy.ops.object.mode_set(mode='OBJECT')
        s.par={b['name']:(rig['bones'][b['parent']]['name'] if b['parent']>=0 else None) for b in rig['bones']}
        s.order=[b['name'] for b in rig['bones']];s.rest={b.name:b.matrix_local.copy() for b in ad.bones}
        s.head={n:s.rest[n].translation.copy() for n in s.order};s.tail={b.name:b.tail_local.copy() for b in ad.bones}
        s.objs={};hide=np.zeros(N,bool);I={}
        for it in items:
            inf=J(f'items/{it}.json');I[it]=(inf,Bin(f'items/{it}.bin',inf['layout']));hide[I[it][1]['delete']]=1
        src=B['source'].astype(int);tri=B['indices'].reshape(-1,3).astype(int);uv=B['uv'].reshape(-1,2)
        keep=~hide[src[tri]].any(1);keep&=bodycut(s.V)[src[tri]].all(1) if bodycut else True;tri=tri[keep]
        ident=lambda r:(np.stack([r,r,r],1),np.tile([1.,0,0],(len(r),1)),np.zeros((len(r),3)))
        used=np.unique(src[tri]);rm=np.full(N,-1);rm[used]=np.arange(len(used))
        sm=mat(name+'_skin',A+'textures/'+skin,rough=.48,sss=.12,tint=skintint,spec=.4,bump=.12,bumpscale=900)
        s.add('body',*ident(used),rm[src[tri]],uv[tri],sm,shapes)
        for it,kw in items.items():
            inf,b=I[it];sc=[]
            for k,ax in enumerate('xyz'):
                q=inf['scale'].get(ax);sc.append(abs(P[q[0],k]-P[q[1],k])/q[2] if q else 1)
            r=b['refs'].reshape(-1,3).astype(int);w=b['weights'].reshape(-1,3);o=b['offsets'].reshape(-1,3)*sc
            t=b['indices'].reshape(-1,3).astype(int);kw=dict(kw);cut=kw.pop('cut',None)
            f=b['source'].astype(int)[t];u=b['uv'].reshape(-1,2)[t]
            if cut:
                k=cut(cv((P[r]*w[...,None]).sum(1)+o)[f],u);f=f[k];u=u[k]
            tex=kw.pop('tex',None) or A+'textures/'+(f'eye_{eyes}.jpg' if it=='low-poly' else inf['texture'])
            kw.setdefault('alpha',inf['cutout']);s.add(it,r,w,o,f,u,mat(name+it,tex,**kw),shapes)
        if extra:
            for e in extra(s): s.add(*e,shapes)
        s.reset()
    def add(s,nm,r,w,o,f,uv,m,shapes=True):
        w=np.asarray(w,np.float32);co=cv((s.P[r]*w[...,None]).sum(1)+o)
        me=bpy.data.meshes.new(s.name+nm);me.from_pydata(co.tolist(),[],np.asarray(f).tolist());me.shade_smooth()
        if uv is not None: me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
        me.materials.append(m);ob=bpy.data.objects.new(s.name+nm,me);bpy.context.scene.collection.objects.link(ob);ob.parent=s.arm
        bw=(W[r]*w[...,None]).sum(1)
        if nm=='male_elegantsuit01':
            lo=(co[:,2]<.16)&(abs(co[:,0])<.30);tr=[s.order.index(k) for k in('pelvis','spine_01','spine_02','spine_03')]
            z=np.zeros_like(bw);z[:,tr]=bw[:,tr];z[z.sum(1)<.05,s.order.index('pelvis')]=1;z/=z.sum(1)[:,None];sl=(abs(co[:,0])>.21+np.maximum(0,.32-co[:,2])*.6)
            from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
            F_=np.asarray(f);e_=np.vstack([F_[:,:2],F_[:,1:]]);_,lb=connected_components(coo_matrix((np.ones(len(e_)),(e_[:,0],e_[:,1])),(len(co),len(co))),False)
            top=np.array([co[lb==i,2].max() for i in range(lb.max()+1)]);k=lo&~sl&(top[lb]>.5)      # jacket only, the trousers keep their leg weights
            print('hem',k.sum(),[(s.order[j],round(float(bw[k][:,j].max()),2)) for j in np.where(bw[k].max(0)>.05)[0]]);bw[k]=z[k]
        for j in np.where(bw.max(0)>.004)[0]:
            g=ob.vertex_groups.new(name=s.order[j]);v=bw[:,j]
            for i in np.where(v>.004)[0]: g.add([int(i)],float(v[i]),'REPLACE')
        ob.modifiers.new('a','ARMATURE').object=s.arm
        if shapes:
            for k,d in FS.items():
                dd=(d[r]*w[...,None]).sum(1)
                if abs(dd).max()>1e-3:
                    if not me.shape_keys: ob.shape_key_add(name='Basis')
                    sk=ob.shape_key_add(name=k);sk.data.foreach_set('co',(co+cv(dd)).astype(np.float32).ravel())
        s.objs[nm]=ob;return ob
    # --- posing. rotations are given in armature axes, relative to the parent.
    def reset(s): s.R={};s.G={}
    def rot(s,b,x=0,y=0,z=0):
        """degrees. x>0 pitches forward/down (facing -Y), z>0 turns to its own left (+x), y>0 tilts"""
        import math
        d=math.radians;m=Matrix.Rotation(d(z),3,'Z')@Matrix.Rotation(d(y),3,'Y')@Matrix.Rotation(d(x),3,'X');s.R[b]=m
    def glob(s,b):
        if b is None:return Matrix.Identity(3)
        return s.glob(s.par[b])@s.R.get(b,Matrix.Identity(3))
    def pos(s,b,tail=False):
        """posed position in armature space"""
        p=s.par[b];h=s.head[b]
        w=s.pos(p)+s.glob(p)@(h-s.head[p]) if p else h.copy()
        return w+s.glob(b)@(s.tail[b]-h) if tail else w
    def aim(s,b,d,twist=0):
        """point bone b along armature-space direction d"""
        import math
        r=(s.tail[b]-s.head[b]).normalized();d=Vector(d).normalized();q=r.rotation_difference(d).to_matrix()
        if twist:q=Matrix.Rotation(math.radians(twist),3,d)@q
        s.R[b]=s.glob(s.par[b]).inverted()@q
    def reach(s,side,target,pole=(0,.3,-1),hand=None,twist=0):
        """two-bone IK in armature space"""
        u,l,h='upperarm_'+side,'lowerarm_'+side,'hand_'+side
        a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length
        v=Vector(target)-a;D=min(v.length,(La+Lb)*.998);v.normalize()
        ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=Vector(pole);p=(p-v*p.dot(v)).normalized()
        e=a+v*La*ca+p*La*(1-ca*ca)**.5
        s.aim(u,e-a);s.aim(l,(a+v*D)-e)
        if hand: s.aim(h,hand,twist)
    def curl(s,side,amt,thumb=.3):
        """curl fingers by amt degrees per joint about the hand's own side axis"""
        import math
        i=s.head['index_01_'+side];p=s.head['pinky_01_'+side];ax=(p-i).normalized()
        d=(s.tail['middle_01_'+side]-s.head['middle_01_'+side]).normalized();n=ax.cross(d)
        sg=1 if side=='l' else -1
        for f in('index','middle','ring','pinky'):
            for k in'123': s.R[f'{f}_0{k}_{side}']=Matrix.Rotation(math.radians(amt)*s.curlsign.get(side,1),3,ax)
    curlsign={'l':1,'r':-1}
    def apply(s,face={},scale={}):
        for n in s.order:
            r=s.R.get(n,Matrix.Identity(3));m=s.rest[n].to_3x3();b=(m.inverted()@r@m).to_4x4()
            if n in scale:b=b@Matrix.Scale(scale[n],4)
            s.arm.pose.bones[n].matrix_basis=b
        for o in s.objs.values():
            if o.data.shape_keys:
                for k in o.data.shape_keys.key_blocks[1:]:k.value=max(0,min(1.3,face.get(k.name,0)))
