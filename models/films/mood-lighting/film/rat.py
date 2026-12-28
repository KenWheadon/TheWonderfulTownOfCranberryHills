"""Fat Rat: a man with a rat's face, more or less. Built like the pig man (folk.py): a soft muzzle pushed out of the human face, round ears, whiskers, two long teeth, a bare tail.
A huge belly on thin legs, a head that is too big and one eye that is bigger than the other. He wears a velvet smoking jacket.  rat() -> person"""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import people as PE, folk as FO, oldcast as K, character as C, crowd as CR
from people import mat, link, attr, cloth, prim, skull
from character import to_blender
from folk import sst, neighbours, relax, b2mh, attrs
from setpieces import curves
V=Vector; pi=math.pi; HS=1.30        # how much too big the head is
def sculpt(s):
    B=to_blender(s.P).astype(float); F=s.base['faceVerts'].reshape(-1,4).astype(int); F=F[(F<13380).all(1)]; E=neighbours(F,len(B)); d=lambda n:np.linalg.norm(C.read_target(f'{s.mp}/targets/expression/units/caucasian/{n}.target.gz',s.n)[:13380],axis=1)
    c=d('mouth-corner-puller'); mc=B[int(np.argmax(np.where(B[:13380,0]>.01,c,0)))].copy(); body=np.arange(len(B))<13380; z=B[:,2]
    mid=body&(np.abs(B[:,0])<.004)&(z>mc[2]+.012)&(z<mc[2]+.06); idx=np.nonzero(mid)[0]; tip=B[idx[np.argmin(B[idx,1])]].copy()
    ear=body&(np.abs(B[:,0])>.066)&(z>tip[2]-.05)&(z<tip[2]+.085)&(B[:,1]>tip[1]+.075)&(B[:,1]<tip[1]+.17); B=relax(B,E,ear*1.,150)      # human ears melt away
    r=np.sqrt((B[:,0]/1.05)**2+((B[:,2]-(tip[2]-.002))/.95)**2); front=body&(B[:,1]<tip[1]+.05); lip=mc[2]+.012; m=np.where(front,sst(.036,.024,r),0)*sst(lip,lip+.007,B[:,2]); B=relax(B,E,m,120)      # so does the nose
    # the muzzle: everything around nose and mouth is drawn forward to a blunt point, a little below the old nose
    def pull(Q,on):
        zc=mc[2]+.018; r2=np.sqrt((Q[:,0]/1.0)**2+((Q[:,2]-zc)/(1.10))**2); u=np.where(on,sst(.066,.0,r2),0)**.85; o=Q.copy(); o[:,1]-=.070*u; o[:,0]*=1-.34*u*sst(.012,.03,np.abs(Q[:,0])); o[:,2]+=(zc+.004-Q[:,2])*.20*u*(Q[:,2]>zc)-.004*u; return o
    B=pull(B,front); B=relax(B,E,np.where(front&(B[:,2]>lip+.004),.45,0),10)
    q=np.exp(-(((np.abs(B[:,0])-.052)/.028)**2+((B[:,2]-(mc[2]-.006))/.032)**2+((B[:,1]-(tip[1]+.045))/.04)**2)); B[:,0]+=np.sign(B[:,0])*.014*q*body      # cheek pouches
    H=to_blender(s.P).astype(float); H2=pull(H,(~body)&(H[:,1]<tip[1]+.09)&(H[:,2]>mc[2]-.05)&(H[:,2]<mc[2]+.03)); H=np.where(body[:,None],B,H2)
    nz=mc[2]-.085; k=1+(HS-1)*sst(nz-.05,nz+.05,H[:,2]); k[np.abs(H[:,0])>.20]=1; c=np.array([0,tip[1]+.115,nz]); H=c+(H-c)*k[:,None]
    b=body&(np.abs(H[:,0])<.006)&(H[:,2]>nz+(lip-nz)*HS+.004)&(H[:,2]<nz+(tip[2]-nz)*HS+.03); i=np.nonzero(b)[0]; t=H[i[np.argmin(H[i,1])]]; s.snout=dict(c=V(t.tolist()),mc=c+(mc-c)*HS,lip=nz+(lip-nz)*HS); 
    # the head is squashed: less forehead, more cheek. The belly goes out in all directions
    a=sst(nz,nz+.06,H[:,2])*(np.abs(H[:,0])<.2); ez=nz+(tip[2]-nz)*HS+.02; H[:,2]-=np.where(H[:,2]>ez,(H[:,2]-ez)*.30,0)*a; H[:,0]*=1+.13*a*sst(ez+.09,ez-.03,H[:,2])
    g0=B[:13380,2].min(); w=np.exp(-((H[:,2]-g0-1.02)/.15)**2)*(np.abs(H[:,0])<.34); H[:,0]*=1+.42*w; H[:,1]=np.where(w>0,H[:,1]*(1+.30*w),H[:,1]); return b2mh(H)
S_=lambda n,w:{f'{n.format(s=q)}':w for q in 'lr'}
SHAPE={'macrodetails/caucasian-male-young':.35,'macrodetails/caucasian-male-old':.65,'macrodetails/universal-male-young-averagemuscle-maxweight':1.15,'stomach/stomach-pregnant-incr':1.5,'hip/hip-scale-horiz-incr':.8,'hip/hip-scale-depth-incr':.6,'torso/torso-scale-depth-incr':.5,'torso/measure-shoulder-dist-decr':.7,
 **S_('arms/{s}-upperarm-fat-decr',1.),**S_('arms/{s}-lowerarm-fat-decr',1.),**S_('arms/{s}-upperarm-muscle-decr',1.),**S_('arms/{s}-lowerarm-muscle-decr',1.),**S_('legs/{s}-upperleg-fat-decr',1.),**S_('legs/{s}-lowerleg-fat-decr',1.),**S_('legs/{s}-lowerleg-muscle-decr',1.),
 'head/head-fat-incr':1.1,'head/head-triangular':.4,'eyes/l-eye-scale-incr':2.6,'eyes/r-eye-scale-incr':1.0,'nose/nose-scale-depth-decr':.6,'ears/l-ear-scale-decr':1,'ears/r-ear-scale-decr':1,'mouth/mouth-scale-horiz-decr':.2,'neck/neck-scale-horiz-incr':.4,'chin/chin-prominent-decr':.5}
def skin(h):
    """thin grey-brown hide; pink where the hair stops: muzzle, ears, hands, tail"""
    m=h.parts['body'].data.materials[0]; m.name='RatSkin'; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.10; r.inputs[2].default_value=.55; r.inputs[3].default_value=.70; r.inputs[4].default_value=1.10; L.new(bw.outputs[0],r.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=13; n.inputs['Detail'].default_value=5; L.new(attr(t).outputs['Vector'],n.inputs[0]); q=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],q.inputs[0]); e=q.color_ramp.elements; e[0].position=.32; e[0].color=(.155,.120,.098,1); e[1].position=.68; e[1].color=(.300,.235,.190,1)
    a=N.new('ShaderNodeAttribute'); a.attribute_name='pink'; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(a.outputs['Fac'],x.inputs[0]); L.new(q.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.66,.33,.28,1); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; L.new(x.outputs[2],y.inputs[6]); L.new(r.outputs[0],y.inputs[7]); L.new(y.outputs[2],p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value=.18; p.inputs['Subsurface Scale'].default_value=.007; return m
def ear(sx,m,sk):
    """round, thin and far too large, like a satellite dish"""
    P=[];n=26;k=9; o=V((sx*(sk['w']-.004),sk['y']-.004,sk['top']-.052)); up=V((sx*.62,.06,.78)).normalized(); side=V((sx*.55,-.80,-.38)); side=(side-up*side.dot(up)).normalized(); nr=side.cross(up).normalized(); nr=nr if nr.y<0 else -nr
    for i in range(k+1):
        u=i/k
        for j in range(n): a=2*pi*j/n; x,y=math.cos(a)*u*.064,.050+math.sin(a)*u*.066; x*=1-.42*max(0,-math.sin(a))*u; P.append(o+side*x+up*y+nr*(.020*u*u+.004*math.sin(a*3+1)*u*u-.006))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; me=bpy.data.meshes.new('ear'); me.from_pydata([tuple(v) for v in P],[],F); me.shade_smooth(); me.materials.append(m); ob=link(bpy.data.objects.new('ear',me)); q=ob.modifiers.new('t','SOLIDIFY'); q.thickness=.005; q.offset=0; return ob
def bright(o,k=.55):
    """small eyes under a heavy brow go black in shade: they glow a little, so they always read"""
    v=[0]*(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v[1::3]=[y-.0035 for y in v[1::3]]; o.data.vertices.foreach_set('co',v)
    if o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks:
            kb.data.foreach_get('co',v); v[1::3]=[y-.0035 for y in v[1::3]]; kb.data.foreach_set('co',v)
    for m in o.data.materials:
        for n in list(m.node_tree.nodes):
            if n.type=='BSDF_PRINCIPLED':
                b=n.inputs['Base Color']; n.inputs['Emission Strength'].default_value=k
                if b.is_linked: m.node_tree.links.new(b.links[0].from_socket,n.inputs['Emission Color'])
        m.cycles.emission_sampling='NONE'
def rat(light=False):
    g='outfit_male_elegantsuit01'; velvet=cloth((.170,.010,.032),normal=1.2,rough=.7,sheen=.25)
    h=FO.Folk(dict(shape=SHAPE,expressions={**CR.EX,'sad':K.EXPR['sad']},base={'mouth-corner-puller':.12,'eye-left-opened-up':2.6,'eye-right-opened-up':2.0,'eyebrows-left-inner-up':.35,'eyebrows-right-inner-up':.35},expression_set='caucasian',skin='skin_old_caucasian_male_bare.jpg',eye_colour='eyes_green.png',eyes='eyes_high-poly',eyelashes='eyelashes_eyelashes04',teeth='teeth_teeth_base',tongue='tongue_tongue01',sculpt=sculpt,dress=[(g,velvet,None),('shoes_shoes02',cloth((.10,.028,.018),rough=.7),None)]))
    import cast; cast.eyes(h); bright(h.parts['eyes']); h.sk=skull(h); S=h.snout; c=S['c']; b=h.parts['body']; hand=h.rig.data.bones['LeftHand'].head_local
    pk=lambda v:np.clip(sst(.052,.014,np.linalg.norm(v-np.array(c),axis=1))*.95+sst(.018,.004,np.hypot(v[:,0]*.45,v[:,2]-S['mc'][2]))*(v[:,1]<c.y+.055)*.7+.85*(np.abs(v[:,0])>abs(hand.x)-.03),0,1)
    attrs(b,pink=pk); m=skin(h)
    for sx in(-1,1): e=ear(sx,m,h.sk); attrs(e,pink=lambda v:np.full(len(v),.80)); h.weld(f'ear{sx}',e,'Head')
    nose=mat('RatNose',(.72,.20,.20),.22,Coat_Weight=.7,Subsurface_Weight=.2,Subsurface_Scale=.004); ns=mat('RatNostril',(.10,.015,.015),.5)
    n=K.sphere((0,c.y-.004,c.z+.002),.0135,nose,'nose',scale=(1.12,.80,.86)); h.weld('nose',n,'Head')
    for sx in(-1,1): n=K.sphere((sx*.0082,c.y-.0125,c.z-.001),.0036,ns,'nostril',scale=(.8,.6,1.1)); h.weld(f'nostril{sx}',n,'Head')
    # two long front teeth that never go away
    ivory=mat('RatTooth',(.88,.74,.40),.25,Coat_Weight=.6); mz=S['lip']; my=float(S['mc'][1]); y=c.y+.017; L=[]
    for sx in(-1,1): L.append(prim('box',V((sx*.0066,y,mz-.0150)),(.0122,.0050,.0270),ivory,(.10,0,sx*.03),.0024))
    h.rigid('Head',L,'incisors'); h.sk_mouth=V((0,c.y+.020,float(S['mc'][2])))
    r=random.Random(4); W=[]
    for sx in(-1,1):
        for i in range(9):
            a=V((sx*(.011+.0035*(i%3)),c.y+.010+.005*(i//3),c.z-.008+.0045*(i%3))); d=V((sx,-.12+.16*(i//3),.30-.24*(i%3)+r.uniform(-.06,.06))).normalized(); ln=r.uniform(.075,.125); W.append(([tuple(a+d*ln*u+V((0,.012*u*u,-.034*u*u))) for u in np.linspace(0,1,8)],False))
    h.weld('whiskers',curves(W,.00042,mat('Whisker',(.80,.76,.70),.4),'whiskers',1),'Head')
    S2=dict(S); h.snout['c']=c; FO.fuzz(h,2600 if light else 7000,3); f=h.parts['fuzz'].data; f.materials[0]=mat('RatFur',(.20,.155,.125),.6)
    # the tail comes out under the jacket, goes down, and lies on the floor behind him
    B=h.rig.data.bones; hp=B['Hips'].head_local; gv=h.garments[g][0]; yb=float(gv[(np.abs(gv[:,2]-hp.z)<.06)&(np.abs(gv[:,0])<.05)][:,1].max()); P=[]; n=46
    for i in range(n):
        u=i/(n-1); P.append((.10*math.sin(u*5.2)*u*1.6,yb-.05+.70*u**.8,hp.z-.04-(hp.z-.04-h.ground-.022)*sst(0,.55,u)+.05*max(0,u-.8)*2))
    import base
    o=base.tube(P,[.026*(1-.80*i/(n-1)) for i in range(n)],mat('RatTail',(.58,.29,.25),.5),12,'tail'); t=o.data.materials[0].node_tree; w=t.nodes.new('ShaderNodeTexWave'); w.bands_direction='Z'; w.inputs['Scale'].default_value=26; bm=t.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.5; bm.inputs['Distance'].default_value=.004; t.links.new(w.outputs[0],bm.inputs['Height']); t.links.new(bm.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); h.rigid('Hips',[o],'tail')
    h.TALL=1.; return h
