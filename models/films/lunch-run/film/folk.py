"""The cast of "Tandem": the pig man, his extra legs, the granny, the gym man. Built on people.Person (CC0 MakeHuman data)."""
import bpy, bmesh, math, os, random, numpy as np
from mathutils import Vector, Matrix
import people as PE, character as C, cast as K
from people import Person, cloth, fabric, mat, link, attr, tan_skin, skull
from character import to_blender, SCALE
HERE=os.path.dirname(os.path.abspath(__file__))
EXPR={**K.EXPR,'wide':{'eye-left-opened-up':1.5,'eye-right-opened-up':1.5,'eyebrows-left-up':1.,'eyebrows-right-up':1.,'eyebrows-left-inner-up':2.2,'eyebrows-right-inner-up':2.2,'eyebrows-left-extern-up':.3,'eyebrows-right-extern-up':.3},'smile':{'mouth-corner-puller':.95,'mouth-part-later':.15},'strain':{'eye-left-slit':.9,'eye-right-slit':.9,'eyebrows-left-down':1.,'eyebrows-right-down':1.,'mouth-retraction':.7,'mouth-open':.15,'mouth-part-later':.4},
 'tired':{'eye-left-slit':.7,'eye-right-slit':.7,'eyebrows-left-inner-up':.8,'eyebrows-right-inner-up':.8}}
sst=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
def b2mh(B): return np.stack([B[:,0],B[:,2],-B[:,1]],1).astype(np.float32)/SCALE
class Folk(Person):
    """Person with a jaw that carries the lower teeth and tongue, and an optional sculpt of the bare body"""
    def __init__(s,cfg):
        s.sculpt=cfg.pop('sculpt',None); cfg.setdefault('expressions',EXPR); tg=cfg.get('tongue'); super().__init__(cfg)
        if tg: s._proxy('tongue',tg)
        s.mouth=PE.mouth_point_from(s,'aa') if hasattr(PE,'mouth_point_from') else None
    def _rig(s):
        if s.sculpt: s.P=s.sculpt(s).astype(np.float32)
        super()._rig()
    chin=K.Actor.chin; weld=K.Actor.weld
    def _proxy(s,kind,name):
        if kind in('teeth','tongue'): return K.Actor._proxy(s,kind,name)
        return super()._proxy(kind,name)
# ------------------------------------------------------------------ the pig
def neighbours(F,n):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); e=e[e[:,0]!=e[:,1]]; return np.concatenate([e,e[:,::-1]])
def relax(B,E,m,it):
    """smooths the vertices in mask m (0..1), the others hold still"""
    B=B.copy(); cnt=np.bincount(E[:,0],minlength=len(B)).astype(float); cnt[cnt==0]=1
    for _ in range(it):
        q=np.stack([np.bincount(E[:,0],B[E[:,1],k],minlength=len(B)) for k in range(3)],1)/cnt[:,None]; B+=(q-B)*m[:,None]
    return B
SN=dict(r=.036,len=.050)
def pig_sculpt(s):
    B=to_blender(s.P).astype(float); F=s.base['faceVerts'].reshape(-1,4).astype(int); F=F[(F<13380).all(1)]; E=neighbours(F,len(B)); d=lambda n:np.linalg.norm(C.read_target(f'{s.mp}/targets/expression/units/caucasian/{n}.target.gz',s.n)[:13380],axis=1)
    c=d('mouth-corner-puller'); mc=B[int(np.argmax(np.where(B[:13380,0]>.01,c,0)))]; body=np.arange(len(B))<13380; z=B[:,2]
    # nose tip
    mid=body&(np.abs(B[:,0])<.004)&(z>mc[2]+.012)&(z<mc[2]+.06); idx=np.nonzero(mid)[0]; tip=B[idx[np.argmin(B[idx,1])]].copy(); s.tip0=tip.copy(); top=B[:13380,2].max()
    # human ears melt into the head
    ex=B[body&(z>tip[2]-.05)&(z<tip[2]+.09)]; ear=body&(np.abs(B[:,0])>.066)&(z>tip[2]-.05)&(z<tip[2]+.085)&(B[:,1]>tip[1]+.075)&(B[:,1]<tip[1]+.17); B=relax(B,E,ear*1.,150)
    # the human nose melts into a plain bump, then a round snout is pushed out of it
    r=np.sqrt((B[:,0]/1.05)**2+((z-(tip[2]-.002))/.95)**2); front=body&(B[:,1]<tip[1]+.05); lip=mc[2]+.012; m=np.where(front,sst(.034,.024,r),0)*sst(lip,lip+.007,z); B=relax(B,E,m,160)
    z=B[:,2]; cz=tip[2]+.004; r=np.sqrt(B[:,0]**2+(z-cz)**2); ang=np.arctan2(z-cz,B[:,0]); keep=sst(lip-.002,lip+.010,z)
    # muzzle: a broad soft push that also carries the mouth
    r2=np.sqrt((B[:,0]/1.1)**2+((z-(cz-.022))/1.15)**2); B[:,1]-=np.where(front,.024*sst(.070,.012,r2),0)
    core=np.where(front,sst(.0265,.0205,r),0)*keep; face_y=tip[1]-SN['len']+ (z-cz)*.10; flat=core
    grow=np.where(front,sst(.030,.0,r),0)*keep; k=1+.75*grow*sst(.0,.018,r)*1.0
    B[:,1]=B[:,1]*(1-flat)+face_y*flat; w=flat; B[:,0]*=1+(1.05*w); B[:,2]=cz+(z-cz)*(1+.80*w)+.006*w
    rim=np.exp(-((r-.0205)/.0035)**2)*np.where(front,1,0)*keep; B[:,1]-=.004*rim*(r<.0225)
    s.snout=dict(c=Vector((0,float(tip[1]-SN['len']),float(cz+.004))),lip=lip,mc=mc)
    m=np.where(front&(r<.035)&(z>lip+.004),1.,0)*sst(.0,.012,r)*.55; B=relax(B,E,m,7)
    # jowls and a thick neck
    q=np.exp(-(((np.abs(B[:,0])-.055)/.03)**2+((B[:,2]-(mc[2]-.012))/.035)**2+((B[:,1]-(tip[1]+.055))/.045)**2)); B[:,0]+=np.sign(B[:,0])*.012*q*body; B[:,2]-=.006*q*body
    P=s.P.copy(); P[:13380]=b2mh(B)[:13380]
    # eyes, lashes and teeth are fitted to helper points as well: move those near the mouth with the muzzle
    H=to_blender(s.P).astype(float); o=~body; r2=np.sqrt((H[:,0]/1.1)**2+((H[:,2]-(cz-.022))/1.15)**2); sh=np.where(o&(H[:,1]<tip[1]+.09)&(H[:,2]>mc[2]-.05)&(H[:,2]<mc[2]+.03),.024*sst(.070,.012,r2),0); H[:,1]-=sh; P[13380:]=b2mh(H)[13380:]
    # a pig's head is big: everything above the collar grows
    A=to_blender(P).astype(float); nz=mc[2]-.085; k=1+.17*sst(nz-.05,nz+.05,A[:,2]); k[np.abs(A[:,0])>.20]=1; c=np.array([0,tip[1]+.115,nz]); A=c+(A-c)*k[:,None]; g=lambda v:Vector(tuple(c+(np.array(v)-c)*1.17)); s.snout.update(c=g(s.snout['c']),lip=nz+(lip-nz)*1.17,mc=np.array(g(mc-np.array([0,.024,0])))); P=b2mh(A)
    return P
def pig_skin(h,m=None):
    """pink hide: darker snout and ears, muddy speckles, a rosy flush"""
    m=m or h.parts['body'].data.materials[0]; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.10; r.inputs[2].default_value=.55; r.inputs[3].default_value=.72; r.inputs[4].default_value=1.08; L.new(bw.outputs[0],r.inputs[0])
    a=attr(t); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=11; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); q=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],q.inputs[0]); e=q.color_ramp.elements; e[0].position=.30; e[0].color=(.62,.235,.20,1); e[1].position=.68; e[1].color=(.80,.42,.35,1)
    v=N.new('ShaderNodeAttribute'); v.attribute_name='rosy'; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(v.outputs['Fac'],mx.inputs[0]); L.new(q.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.62,.17,.16,1)
    d=N.new('ShaderNodeAttribute'); d.attribute_name='dark'; m3=N.new('ShaderNodeMix'); m3.data_type='RGBA'; L.new(d.outputs['Fac'],m3.inputs[0]); L.new(mx.outputs[2],m3.inputs[6]); m3.inputs[7].default_value=(.035,.012,.012,1)
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(m3.outputs[2],m2.inputs[6]); L.new(r.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value=.22; p.inputs['Subsurface Scale'].default_value=.008
    return m
def attrs(ob,**k):
    v=np.empty(len(ob.data.vertices)*3,np.float32); (ob.data.shape_keys.key_blocks[0].data if ob.data.shape_keys else ob.data.vertices).foreach_get('co',v); v=v.reshape(-1,3); a=ob.data.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v.ravel())
    for n,f in k.items(): b=ob.data.attributes.new(n,'FLOAT','POINT'); b.data.foreach_set('value',np.asarray(f(v),np.float32))
    return v
def pig_ear(sx,m,sk):
    """a big soft ear, broad at the root, folding forward at the tip"""
    n,k=14,18; V=[];F=[]
    for i in range(k):
        u=i/(k-1); w=.050*math.sin(math.pi*(.20+.80*u)**.85)**.8*(1-.15*u)+.002; bend=1.55*max(0,u-.38)**1.35*1.9; L=.150*u
        up=Vector((sx*.42,-.02,.90)).normalized(); base=Vector((sx*.050,sk['y']-.008,sk['top']-.030))
        # walk the spine
        if i==0: P=base.copy(); dirn=up
        else:
            ang=1.0*(max(0,u-.35)/.65)**1.2*1.9; dirn=(Matrix.Rotation(ang,3,Vector((1,0,0)))@up).normalized(); P=P+dirn*(.150/(k-1))
        side=Vector((sx*.80,-.55,-.1)); side=(side-dirn*side.dot(dirn)).normalized(); nrm=side.cross(dirn).normalized()
        for j in range(n):
            a=2*j/(n-1)-1; cup=.020*(a*a)*(1-.5*u); V.append(P+side*(a*w)+nrm*cup*(-1 if nrm.y>0 else 1))
    F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)]
    me=bpy.data.meshes.new('ear'); me.from_pydata([tuple(v) for v in V],[],F); me.shade_smooth(); me.materials.append(m); o=bpy.data.objects.new('ear',me); link(o); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.007; q.offset=0; u=o.modifiers.new('s','SUBSURF'); u.levels=1; u.render_levels=2; return o
def fuzz(h,n=5200,seed=4):
    """pale bristles all over the head, a ragged tuft on top"""
    b=h.parts['body'].data; v=np.empty(len(b.vertices)*3); (b.shape_keys.key_blocks[0].data if b.shape_keys else b.vertices).foreach_get('co',v); v=v.reshape(-1,3); S=h.snout; f=[tuple(p.vertices) for p in b.polygons if len(p.vertices)==4]; f=np.array(f); c=v[f].mean(1); nr=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); ar=np.linalg.norm(nr,axis=1); nr/=ar[:,None]+1e-12
    eyes=np.empty(len(h.parts['eyes'].data.vertices)*3); h.parts['eyes'].data.vertices.foreach_get('co',eyes); eyes=eyes.reshape(-1,3); ey=eyes[eyes[:,0]>0].mean(0); de=np.linalg.norm(np.abs(c)*[1,0,0]+c*[0,1,1]-ey,axis=1); dm=np.hypot(c[:,0]/1.6,c[:,2]-S['mc'][2]); ok=(c[:,2]>S['mc'][2]-.09)&(de>.021)&~((dm<.016)&(c[:,1]<S['c'].y+.10))&(c[:,1]>S['c'].y+.018); w=ar*ok*(1+3*(c[:,2]>h.sk['top']-.035)); rg=np.random.default_rng(seed); pick=rg.choice(len(f),n,p=w/w.sum()); V=[];F=[]
    for i in pick:
        q=rg.random(4); q/=q.sum(); p=q@v[f[i]]; N=nr[i]; top=p[2]>h.sk['top']-.020 and abs(p[0])<.028; d=N*.55+np.array([0,.55,-.35])*(1 if not top else 0)+np.array([0,.35,1.])*top+rg.normal(size=3)*.22; d/=np.linalg.norm(d); L=rg.uniform(.004,.009) if not top else rg.uniform(.018,.040); s_=np.cross(d,rg.normal(size=3)); s_/=np.linalg.norm(s_); k=len(V); g=np.array([0,0,-1.]); wd=.00028 if not top else .0005
        V+=[p-s_*wd,p+s_*wd,p+d*L*.6+s_*wd*.7,p+d*L*.6-s_*wd*.7,p+d*L+g*L*.12]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    me=bpy.data.meshes.new('fuzz'); me.from_pydata([tuple(map(float,x)) for x in V],[],F); me.materials.append(mat('Bristle',(.80,.62,.46),.45,Transmission_Weight=0)); h.weld('fuzz',me,'Head')
def overalls(s,name,meta):
    """worn denim over a red gingham shirt; the garment's own picture says which is which (the shirt is white)"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; mt=meta['material']; c=N.new('ShaderNodeTexImage'); c.image=C.img(s.tex+'/'+mt['diffuse']); hs=N.new('ShaderNodeSeparateColor'); hs.mode='HSV'; L.new(c.outputs[0],hs.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.12; L.new(hs.outputs[1],g.inputs[0])
    d=N.new('ShaderNodeMix'); d.data_type='RGBA'; d.blend_type='MULTIPLY'; d.inputs[0].default_value=1; d.inputs[7].default_value=(.42,.44,.50,1); L.new(c.outputs[0],d.inputs[6])
    a=attr(t); q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); prev=None
    for i in(0,2):
        w=N.new('ShaderNodeMath'); w.operation='PINGPONG'; w.inputs[1].default_value=.013; L.new(q.outputs[i],w.inputs[0]); h=N.new('ShaderNodeMath'); h.operation='GREATER_THAN'; h.inputs[1].default_value=.0065; L.new(w.outputs[0],h.inputs[0])
        if prev: ad=N.new('ShaderNodeMath'); L.new(prev.outputs[0],ad.inputs[0]); L.new(h.outputs[0],ad.inputs[1]); prev=ad
        else: prev=h
    hf=N.new('ShaderNodeMath'); hf.operation='MULTIPLY'; hf.inputs[1].default_value=.5; L.new(prev.outputs[0],hf.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(hf.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.78,.72,.64,1); e[1].color=(.42,.012,.015,1); k=r.color_ramp.elements.new(.5); k.color=(.58,.17,.15,1)
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(g.outputs[0],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[6]); L.new(d.outputs[2],mx.inputs[7]); L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.88; p.inputs['Specular IOR Level'].default_value=.2; p.inputs['Sheen Weight'].default_value=.12
    if mt.get('normal'): n=N.new('ShaderNodeTexImage'); n.image=C.img(s.tex+'/'+mt['normal'],True); nm=N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=1.3; L.new(n.outputs[0],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal'])
    return m
def sneaker(col):
    def make(s,name,meta):
        m=s.surface(name,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0]); a=attr(t); q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0])
        r=N.new('ShaderNodeValToRGB'); L.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(col[0]*.35,col[1]*.35,col[2]*.35,1); e[1].position=.26; e[1].color=(*col,1); k=r.color_ramp.elements.new(.42); k.color=(.75,.72,.66,1)
        g=N.new('ShaderNodeMath'); g.operation='LESS_THAN'; L.new(q.outputs[2],g.inputs[0]); g.inputs[1].default_value=s.ground+.022; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(g.outputs[0],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.78,.76,.70,1); L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; return m
    return make
PIG=dict(shape={'macrodetails/caucasian-male-young':.6,'macrodetails/caucasian-male-old':.4,'macrodetails/universal-male-young-averagemuscle-averageweight':.05,'macrodetails/universal-male-young-averagemuscle-maxweight':.95,'head/head-round':.7,'head/head-fat-incr':.8,**K.SIDES('volume-incr',.9),'stomach/stomach-pregnant-incr':1.0,'neck/neck-scale-horiz-incr':.5,'mouth/mouth-scale-horiz-incr':.7,'ears/l-ear-scale-decr':1,'eyes/l-eye-scale-incr':1.3,'eyes/r-eye-scale-incr':1.3,'ears/r-ear-scale-decr':1,'nose/nose-scale-depth-decr':.6},
  base={'eye-left-opened-up':1.1,'eye-right-opened-up':1.1,'mouth-corner-puller':.25},expression_set='caucasian',skin='skin_middleage_caucasian_male_bare.jpg',eye_colour='eyes_blue.png',eyes='eyes_high-poly',eyelashes='eyelashes_eyelashes04',teeth='teeth_teeth_base',tongue='tongue_tongue01')
def rosy(h):
    S=h.snout; c=S['c']; tip=h.tip0
    def f(v): disc=sst(c.y+.022,c.y+.004,v[:,1])*sst(.062,.052,np.hypot(v[:,0],v[:,2]-c.z)); ck=np.exp(-(((np.abs(v[:,0])-.052)/.022)**2+((v[:,2]-c.z)/.022)**2))*(v[:,1]<c.y+.13); return np.clip(disc*.75+ck*.4,0,1)
    return f
def pig(dress=None,light=False):
    dress=dress or [('outfit_male_worksuit01',overalls,None),('shoes_shoes02',sneaker((.62,.03,.025)),None)]
    h=Folk(dict(PIG,dress=dress,sculpt=pig_sculpt)); h.sk=skull(h); b=h.parts['body']; S=h.snout; c=S['c']
    attrs(b,rosy=rosy(h),dark=lambda v:np.zeros(len(v))); m=pig_skin(h)
    for sx in(-1,1):
        e=pig_ear(sx,m,h.sk); v=attrs(e,rosy=lambda v:np.full(len(v),.35),dark=lambda v:np.zeros(len(v))); h.weld(f'ear{sx}',e,'Head'); e.modifiers.move(len(e.modifiers)-1,0)
        n=K.sphere((sx*.0195,c.y+.0035,c.z+.001),.0135,mat('Nostril',(.045,.010,.010),.5),'nostril',scale=(.72,.35,1.15)); h.weld(f'nostril{sx}',n,'Head')
    bright_eyes(h); fuzz(h,2600 if light else 5200); h.mouth=Vector((0,float(S['mc'][1])-.035,float(S['mc'][2]))); return h

def trotter(h,side,skin):
    """a cloven hoof on the end of a bare leg"""
    b=h.rig.data.bones; a=b[side+'Foot'].head_local; ball=b[side+'ToeBase'].head_local; g=h.ground; x0=a.x; y0=ball.y+.035
    def loft(rings,m,name,n=22):
        V=[];F=[]
        for c,rx,ry in rings: V+=[(c[0]+rx*math.cos(6.2832*j/n),c[1]+ry*math.sin(6.2832*j/n),c[2]) for j in range(n)]
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rings)-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((len(rings)-1)*n+j for j in range(n))]; me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new(name,me)); return o
    R=[]
    for u in np.linspace(0,1,9): z=g+.052+(a.z+.075-g-.052)*u; y=y0+.0+(a.y+.004-y0)*sst(0,.75,u); w=.041-.010*math.sin(math.pi*u)*1.0+.006*u; R.append(((x0,y,z),w,w*1.12))
    o=loft(R,skin,'pastern'); attrs(o,rosy=lambda v:np.clip((g+.10-v[:,2])/.05,0,1)*.6,dark=lambda v:np.zeros(len(v))); h.weld('pastern'+side,o,side+'Foot')
    hf=mat('Hoof',(.050,.030,.022),.32,Coat_Weight=.4)
    for sx in(-1,1):
        o=loft([((x0+sx*.0225,y0-.030,g+.001),.0200,.052),((x0+sx*.0225,y0-.030,g+.006),.0212,.054),((x0+sx*.0215,y0-.016,g+.035),.0205,.043),((x0+sx*.020,y0-.004,g+.060),.0195,.035),((x0+sx*.018,y0+.002,g+.068),.014,.026)],hf,'hoof'); h.weld(f'hoof{side}{sx}',o,side+'Foot')
        o=loft([((x0+sx*.020,y0+.050,g+.048),.004,.004),((x0+sx*.020,y0+.044,g+.060),.009,.009),((x0+sx*.018,y0+.036,g+.078),.010,.010),((x0+sx*.016,y0+.030,g+.088),.004,.004)],hf,'dewclaw',10); h.weld(f'dew{side}{sx}',o,side+'Foot')
def pig_legs(sides=('Left','Right')):
    """only the legs of a second pig, bare, with trotters"""
    def hide(s):
        w=s.W[:,[s.bones.index(x) for x in('LeftUpLeg','RightUpLeg','LeftLeg','RightLeg')]].sum(1); B=to_blender(s.P); an=s.rig.data.bones['LeftFoot'].head_local.z; return (w<.35)|((B[:,0]<0) if 'Right' not in sides else (B[:,0]>0) if 'Left' not in sides else False)|(B[:,2]<an+.035)|(np.abs(B[:,0])<.012)
    c={k:v for k,v in PIG.items() if k not in('eyes','eyelashes','teeth','tongue')}; h=Folk(dict(c,dress=[],hide=hide,sculpt=pig_sculpt)); b=h.parts['body']; attrs(b,rosy=lambda v:np.zeros(len(v)),dark=lambda v:np.zeros(len(v))); m=pig_skin(h)
    # taper the calf into the slim pastern so that there is no cuff where they meet
    bn=h.rig.data.bones; blocks=[b.data.vertices]+([k.data for k in b.data.shape_keys.key_blocks] if b.data.shape_keys else [])
    for vs in blocks:
        v=np.empty(len(vs)*3); vs.foreach_get('co',v); v=v.reshape(-1,3)
        for S,sx in(('Left',1),('Right',-1)):
            f,kn=np.array(bn[S+'Foot'].head_local),np.array(bn[S+'Leg'].head_local); z0=f[2]+.03; u=np.clip((v[:,2]-z0)/.17,0,1); q=(v[:,2]-f[2])/(kn[2]-f[2]); ax=f[None,:2]+(kn-f)[None,:2]*q[:,None]; d=v[:,:2]-ax; r=np.linalg.norm(d,axis=1)+1e-6; w=(1-sst(0,1,u))*(v[:,0]*sx>0); t=np.minimum(r,.040+.0*r); v[:,:2]=ax+d*((r+(t-r)*w)/r)[:,None]
        vs.foreach_set('co',v.astype(np.float32).ravel())
    for s in sides: trotter(h,s,m)
    # the overalls grew along with them: a ragged bit of denim at the top of each leg
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; k=p.inputs['Base Color'].links[0].from_socket; a=attr(t); q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=38; n.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],n.inputs[0]); r=N.new('ShaderNodeMath'); r.operation='MULTIPLY_ADD'; L.new(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=.07; L.new(q.outputs[2],r.inputs[2])
    g=N.new('ShaderNodeMapRange'); cr=h.rig.data.bones['LeftUpLeg'].head_local.z-.155; g.inputs[1].default_value=cr+.035; g.inputs[2].default_value=cr+.038; L.new(r.outputs[0],g.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); L.new(k,x.inputs[6]); x.inputs[7].default_value=(.045,.12,.33,1); L.new(x.outputs[2],p.inputs['Base Color'])
    o=N.new('ShaderNodeMapRange'); L.new(g.outputs[0],o.inputs[0]); o.inputs[3].default_value=.45; o.inputs[4].default_value=.05; L.new(o.outputs[0],p.inputs['Specular IOR Level'])
    return h
# ------------------------------------------------------------------ the bad riders
def fem(eth,old,w='averageweight'): y=1-old; return {f'macrodetails/{eth}-female-young':y,f'macrodetails/{eth}-female-old':old,f'macrodetails/universal-female-young-averagemuscle-{w}':y,f'macrodetails/universal-female-old-averagemuscle-{w}':old}
def grey_hair(h,a=(.10,.10,.10),b=(.80,.79,.76),pos=.5):
    t=h.parts['hair'].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; tx=[n for n in t.nodes if n.type=='TEX_IMAGE'][0]; bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(tx.outputs[0],bw.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*a,1); e[1].position=pos; e[1].color=(*b,1); t.links.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.6
def granny():
    h=Folk(dict(shape={**fem('caucasian',1.),'stomach/stomach-pregnant-incr':.25,'head/head-round':.4,'nose/nose-scale-depth-incr':.4,'neck/neck-scale-vert-decr':.4},skin='skin_old_caucasian_female.jpg',eye_colour='eyes_ice.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow002',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01',hair='hair_rehmanpolanski_hair_bun_brown',base={'mouth-corner-puller':.35},
      puff={'outfit_female_casualsuit02':lambda B:np.full(len(B),.006)},dress=[('outfit_female_casualsuit02',cloth((.42,.22,.50)),None),('shoes_shoes04',None,None)]))
    grey_hair(h); h.sk=sk=skull(h); ey=np.empty(len(h.parts['eyes'].data.vertices)*3); h.parts['eyes'].data.vertices.foreach_get('co',ey); ey=ey.reshape(-1,3); e=ey[ey[:,0]>0]; c=(e.max(0)+e.min(0))/2; y=e[:,1].min()-.013; gold=mat('Specs',(.75,.52,.18),.25,1.); P=[]
    from setpieces import curves
    for sx in(-1,1):
        P.append(([(sx*c[0]+.024*math.cos(6.2832*k/28),y,c[2]-.006+.021*math.sin(6.2832*k/28)) for k in range(28)],True)); P.append(([(sx*(c[0]+.024),y,c[2]),(sx*(sk['w']+.004),y+.03,c[2]+.004),(sx*(sk['w']+.004),c[1]+.085,c[2]+.002)],False))
    P.append(([(-c[0]+.024,y,c[2]),(0,y-.004,c[2]+.005),(c[0]-.024,y,c[2])],False)); h.weld('specs',curves(P,.0013,gold,'specs',3),'Head') if False else None
    o=link(bpy.data.objects.new('specs',curves(P,.0014,gold,'specs',3))); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); h.weld('specs',me,'Head'); return h
def gymbro():
    h=Folk(dict(shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-maxmuscle-averageweight':1.,'chin/chin-prominent-incr':.6,'chin/chin-width-incr':.6,'head/head-rectangular':.6,'neck/neck-scale-horiz-incr':.6},skin='skin_young_caucasian_male.jpg',eye_colour='eyes_green.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow011',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01',hair='hair_short04',base={'mouth-corner-puller':.2},
      dress=[('outfit_male_casualsuit05',cloth((.02,.36,.30)),None),('shoes_shoes05',None,None)])); h.sk=sk=skull(h); tan_skin(h,(.95,.78,.62)); z=sk['top']-.070; band=PE.ring(Vector((0,sk['y'],z)),PE.band_radius(sk,z,.02,.007),.034,fabric('Sweat',(.85,.82,.10)),tilt=math.radians(-9)); h.rigid('Head',[band],'band'); return h
# ------------------------------------------------------------------ the second head
def pig_head(light=False):
    """only the head and neck of a second pig"""
    def hide(s):
        w=s.W[:,[s.bones.index(x) for x in('Neck','Head')]].sum(1); return w<.70
    h=Folk(dict(PIG,dress=[],hide=hide,sculpt=pig_sculpt)); h.sk=skull(h); b=h.parts['body']; S=h.snout; c=S['c']; attrs(b,rosy=rosy(h),dark=lambda v:np.zeros(len(v))); m=pig_skin(h)
    for sx in(-1,1):
        e=pig_ear(sx,m,h.sk); attrs(e,rosy=lambda v:np.full(len(v),.35),dark=lambda v:np.zeros(len(v))); h.weld(f'ear{sx}',e,'Head'); e.modifiers.move(len(e.modifiers)-1,0)
        h.weld(f'nostril{sx}',K.sphere((sx*.0195,c.y+.0035,c.z+.001),.0135,mat('Nostril',(.045,.010,.010),.5),'nostril',scale=(.72,.35,1.15)),'Head')
    # the cut edge of the neck is tucked in, so that the stretchy neck swallows it
    gi={g.name:g.index for g in b.vertex_groups}; me=b.data; hw=np.zeros(len(me.vertices)); nw=np.zeros(len(me.vertices))
    for v in me.vertices:
        for g in v.groups:
            if g.group==gi['Head']: hw[v.index]=g.weight
            elif g.group==gi['Neck']: nw[v.index]=g.weight
    q=hw/(hw+nw+1e-6); bn=h.rig.data.bones; ax=np.array(bn['Neck'].head_local)*.5+np.array(bn['Head'].head_local)*.5; k=1-.55*(1-sst(.12,.62,q))
    for vs in [me.vertices]+([x.data for x in me.shape_keys.key_blocks] if me.shape_keys else []):
        v=np.empty(len(vs)*3); vs.foreach_get('co',v); v=v.reshape(-1,3); v[:,:2]=ax[:2]+(v[:,:2]-ax[:2])*k[:,None]; vs.foreach_set('co',v.astype(np.float32).ravel())
    bright_eyes(h); fuzz(h,2600 if light else 5200); return h
def neck_tube(h):
    """unit-long pink neck with soft folds, scaled to reach"""
    V=[];F=[]; n,k=28,22
    for i in range(k):
        u=i/(k-1); r=(.080-.008*math.sin(math.pi*u)+.0025*math.sin(u*22)+.010*max(0,(u-.55)/.45))*math.sqrt(max(.0004,1-max(0,(u-.74)/.26)**2.2))
        V+=[(r*1.02*math.cos(6.2832*j/n),r*math.sin(6.2832*j/n),u) for j in range(n)]
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; me=bpy.data.meshes.new('necktube'); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(h.parts['body'].data.materials[0]); o=link(bpy.data.objects.new('necktube',me)); attrs(o,rosy=lambda v:np.zeros(len(v)),dark=lambda v:np.zeros(len(v))); return o

def bright_eyes(h,k=.35):
    """a little light of their own, so that his eyes read under the brow"""
    for m in h.parts['eyes'].data.materials:
        if not m or not m.use_nodes: continue
        p=m.node_tree.nodes.get('Principled BSDF')
        if p and p.inputs['Base Color'].is_linked: m.node_tree.links.new(p.inputs['Base Color'].links[0].from_socket,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=k; m.cycles.emission_sampling='NONE'
