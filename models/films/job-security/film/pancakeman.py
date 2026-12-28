"""The pancake man: a stack of pancakes for a body, a big sweaty human face, human arms and legs, briefs, socks, a tie.
He can be bitten (pieces out of any pancake) and pancakes can be pulled out of him, which makes him shorter."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import people as Q, folk as FO, crowd as CR, troupe as TR, character as C, stack as ST, toppings as TP
from people import mat, prim, link, fabric, cloth, attr
from character import to_blender
from folk import sst, b2mh
from base import mesh, lathe
V=Vector; pi=math.pi; HEAD=2.05; R0=.275; ND=10
EX=dict(CR.EX); EX['panic']={'eye-left-opened-up':1.3,'eye-right-opened-up':1.3,'eyebrows-left-inner-up':1.2,'eyebrows-right-inner-up':1.2,'mouth-depression':.2,'mouth-retraction':.8,'mouth-open':.25}; EX['mad']={'eye-left-opened-up':1.3,'eye-right-opened-up':1.1,'eyebrows-left-extern-up':1.2,'eyebrows-right-down':.9,'mouth-corner-puller':1.}
class Cake(FO.Folk):
    def _rig(s):
        A=to_blender(s.P).astype(float); top=A[:13380,2].max(); j=top-.225; hd=(A[:,2]>j+.02)&(np.abs(A[:,0])<.2); f=A[:13380][hd[:13380]][:,1].min(); g=sst(j-.045,j+.02,A[:,2]); g[np.abs(A[:,0])>.16]=0; cc=np.array([0,f+.10,j]); k=1+(HEAD-1)*g; A=cc+(A-cc)*k[:,None]; f2=A[:13380][hd[:13380]][:,1].min(); A[:,1]+=(-.40-f2)*g; s.chinz=j; s.topz=j+.225*HEAD
        s.expr={k:v*HEAD for k,v in s.expr.items()}; s.P=b2mh(A); s.sculpt=None; super()._rig()
    def _weights(s):
        super()._weights(); B=to_blender(s.P); i=[s.bones.index(b) for b in('Spine','Spine1','Spine2')]; m=(B[:,2]<s.at('Spine').z+.10)&(np.abs(B[:,0])<.25)&(s.W[:,i].sum(1)>0); h=s.bones.index('Hips'); s.W[m,h]+=s.W[m][:,i].sum(1)
        for j in i: s.W[m,j]=0
def goldskin(h):
    m=h.parts['body'].data.materials[0]; g=m.copy(); g.name='GriddleSkin'; t=g.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.08; r.inputs[2].default_value=.50; r.inputs[3].default_value=.45; r.inputs[4].default_value=1.12; L.new(bw.outputs[0],r.inputs[0])
    a=attr(t); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=13; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); q=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],q.inputs[0]); e=q.color_ramp.elements; e[0].position=.33; e[0].color=(.72,.40,.15,1); e[1].position=.68; e[1].color=(.40,.150,.036,1)
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(q.outputs[0],x.inputs[6]); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.34; p.inputs['Coat Weight'].default_value=.35; p.inputs['Coat Roughness'].default_value=.18; return g
def make():
    lids={}
    cfg=dict(CR.base,expressions=EX,shape={**Q.shape('caucasian',.45,'average','average',.2),'nose/nose-scale-depth-incr':.5,'nose/nose-scale-horiz-incr':.4,'head/head-square':.8,'head/head-scale-horiz-incr':.7,'chin/chin-jaw-drop-incr':.4,'cheek/l-cheek-volume-incr':.5,'cheek/r-cheek-volume-incr':.5,'mouth/mouth-scale-horiz-incr':.8,'eyes/l-eye-scale-incr':1.,'eyes/r-eye-scale-incr':1.},skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_blue.png',eyebrows='eyebrows_eyebrow008',base={'eye-left-opened-up':.8,'eye-right-opened-up':.8,'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4},dress=[('shoes_shoes01',cloth((.05,.018,.008),rough=.25),None)])
    def hide(s):
        w=lambda *b:s.W[:,[s.bones.index(x) for x in b]].sum(1); B=to_blender(s.P); hz=s.at('Spine').z; x=np.abs(B[:,0]); return ((w('Spine','Spine1','Spine2','Neck','LeftShoulder','RightShoulder')>.45)&(B[:,2]>hz)&(B[:,1]>-.24))|((w('Head','Neck')>.3)&(B[:,1]>-.17))|((B[:,2]>s.topz-.055)&(x<.3))|((B[:,2]>s.at('Hips').z+.085)&(B[:,2]<s.at('Spine2').z)&(x<.19)&(w('LeftForeArm','RightForeArm','LeftHand','RightHand','LeftArm','RightArm')<.1))
    cfg['hide']=hide; h=Cake(cfg); CR.finish(h); TR.slim(h); h.TALL=1.; B=h.rig.data.bones; ob=h.parts['body']; me=ob.data; v=FO.attrs(ob) if 'rest' not in me.attributes else None
    if v is None: v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3)
    me.materials.append(goldskin(h)); me.materials.append(fabric('Briefs',(.80,.79,.74),.85,500,.3)); me.materials.append(fabric('Sock',(.012,.012,.014),.9,600,.4)); hz=B['Hips'].head_local.z; mid=v[(np.abs(v[:,0])<.012)&(v[:,2]<hz+.02)&(v[:,2]>hz-.3)]; cz=float(mid[:,2].min()) if len(mid) else hz-.10; an=B['LeftFoot'].head_local.z; hw=0
    ix=[]
    for p in me.polygons:
        c=v[list(p.vertices)].mean(0); ix.append(1 if c[1]<-.12 and c[2]>B['Spine2'].head_local.z and abs(c[0])<.24 else 2 if abs(c[0])<.22 and c[2]>cz-.012+.42*abs(c[0]) and c[2]<hz+.25 else 3 if c[2]<an+.21 else 0)
    me.polygons.foreach_set('material_index',ix); h.zb=hz+.015; h.zt=h.topz-.035; h.T=(h.zt-h.zb)/ND; leghair(h,v,cz)
    import nana as NA
    z=hz+.070; o,Rf,c=NA.loop(h,z,mat('Elastic',(.62,.61,.58),.7),.034,.004,'band','Hips',rx=.2); o2=lathe([(0,.004),(.6,.003),(1.,-.004)],mat('Stump',(.80,.58,.28),.8),40,'stump',cap=False)
    for q in o2.data.vertices: a=math.atan2(q.co.y,q.co.x); r=math.hypot(q.co.x,q.co.y); k=Rf(a)*r*1.0; q.co=(c.x+k*math.cos(a),c.y+k*math.sin(a),z+.006+q.co.z)
    h.rigid('Hips',[o,o2],'band'); return h
def leghair(h,v,cz,n=2600):
    P=h.parts['body'].data; f=np.array([tuple(p.vertices) for p in P.polygons if len(p.vertices)==4 and p.material_index==0 and v[p.vertices[0]][2]<cz-.02]); rg=np.random.default_rng(2); a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,3]]-v[f[:,0]]); ar=np.linalg.norm(a,axis=1); a/=ar[:,None]+1e-9; k=rg.choice(len(f),n,p=ar/ar.sum()); w=rg.random((n,4)); w/=w.sum(1,keepdims=True); p=(v[f[k]]*w[:,:,None]).sum(1); d=a[k]*.55+np.array([0,0,-.8])+rg.normal(0,.35,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; L=rg.uniform(.012,.026,n)[:,None]; s=np.cross(d,a[k]); s/=np.linalg.norm(s,axis=1)[:,None]+1e-9; W4=.0006
    VV=np.stack([p-s*W4,p+s*W4,p+d*L],1).reshape(-1,3); G=np.zeros((len(P.vertices),len(h.bones)),np.float32); vg={g.index:h.bones.index(g.name) for g in h.parts['body'].vertex_groups}
    for x in P.vertices:
        for g in x.groups: G[x.index,vg[g.group]]=g.weight
    W=np.repeat((G[f[k]]*w[:,:,None]).sum(1),3,0); h.skinned('leghair',VV,[(3*i,3*i+1,3*i+2) for i in range(n)],W,mat('LegHair',(.035,.018,.010),.6),0,0)
# ------------------------------------------------------------ pancakes
def mats():
    m=ST.cake_mat('BigCake'); c=mat('Crumb',(.86,.66,.36),.9); N,L,p=ST.nodes(c); a=attr(c.node_tree); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=190; L.new(a.outputs['Vector'],v.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); L.new(v.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.93,.76,.46,1); e[1].position=.75; e[1].color=(.62,.38,.13,1); L.new(r.outputs[0],p.inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1.; b.inputs['Distance'].default_value=.0022; b.invert=True; L.new(v.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    for x in m.node_tree.nodes:      # the pattern was made for pancakes a third of this size
        if x.type in('TEX_NOISE','TEX_VORONOI'): x.inputs['Scale'].default_value*=.40
        if x.type=='BUMP': x.inputs['Distance'].default_value*=2.2
    return m,c
def disc(k,T,z0,bites=(),M=None,R=R0,seed=None):
    """bites: (angle in degrees, 0 = front, 90 = his left; depth; radius of the bite)"""
    r=random.Random(77+k if seed is None else seed); ph=[r.uniform(0,6.28) for _ in range(4)]; R=R*r.uniform(.95,1.05); n=168; prof=[(0,.0,1.),(.55,.0,1.),(.86,.0,.95),(.955,.10,.55),(1.,.34,.0),(1.,.62,.0),(.965,.88,.5),(.89,1.,.9),(.6,1.,1.),(0,1.,1.)]; P=[];F=[];mi=[];bk=[]; K=len(prof)
    for i in range(n):
        th=2*pi*i/n; q=R*(1+.022*math.sin(2*th+ph[0])+.014*math.sin(3*th+ph[1])+.008*math.sin(7*th+ph[2])); cut=0
        for a,dp,br in bites:
            d=(th-math.radians(a)+pi)%(2*pi)-pi; c=R-dp+br; s=c*math.sin(d); 
            if abs(d)<pi/2 and abs(s)<br:
                x=c*math.cos(d)-math.sqrt(br*br-s*s); x+=.010*abs(math.sin(d*c/br*7+a))    # teeth marks
                if x<q: q=max(.02,x); cut=1
        for u,w,b in prof:
            e=u if not cut else (1. if .9<u<=1. else u*1.02 if u>.8 else u); j=.0 if not cut or not 0<w<1 else .006*math.sin(th*61+w*9); P.append(((q*e+j)*math.sin(th),-(q*e+j)*math.cos(th),w*T+(.004*math.sin(3*th+ph[3])))); bk.append(b if not cut else (.8 if w in(0.,1.) else 0)); 
        mi.append(cut)
    for i in range(n):
        a=i*K; b=((i+1)%n)*K
        for j in range(K-1): F.append((a+j,b+j,b+j+1,a+j+1))
    o=mesh(f'cake{k}',P,F,None,True); me=o.data; [me.materials.append(x) for x in M]; me.polygons.foreach_set('material_index',[1 if (mi[i]+mi[(i+1)%n]) and 2<=j<=6 else 0 for i in range(n) for j in range(K-1)]); at=me.attributes.new('rest','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.array([(x+k*1.7*0,y,z+z0) for x,y,z in P],np.float32).ravel()); at=me.attributes.new('bake','FLOAT','POINT'); at.data.foreach_set('value',np.array(bk,np.float32)); o.rotation_mode='QUATERNION'; return o
def chunk(M,T,seed=1):
    """what comes away on the fork"""
    o=disc(40+seed,T*.85,seed*.3,((0,.045,.05),(180,.03,.06)),M,.062,seed); return o
def tie():
    m=mat('Tie',(.42,.012,.03),.5,Sheen_Weight=.4); w=mat('TieS',(.80,.62,.12),.5); P=[(-.032,0,0),(.032,0,0),(.020,0,-.05),(-.020,0,-.05)]; L=[prim('box',V((0,-.004,-.028)),(.060,.030,.052),m,bevel=.012)]; n=22; V_=[];F=[];ix=[]
    for i in range(n+1):
        u=i/n; hw=.022+.030*min(1,u*1.12) if u<.90 else .052*(1-u)/.10; z=-.045-.50*u
        V_+=[(-hw,.004,z),(0,-.004,z),(hw,.004,z)]
    for i in range(n): a=3*i; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]; ix+=[1 if i%5==2 else 0]*2
    o=mesh('tie',V_,F,None,True); o.data.materials.append(m); o.data.materials.append(w); o.data.polygons.foreach_set('material_index',ix); o.modifiers.new('s','SOLIDIFY').thickness=.006; L.append(o); e=link(bpy.data.objects.new('tie',None)); e.rotation_mode='QUATERNION'
    for x in L: x.parent=e
    return e
def butter():
    """a pat of butter worn as hair, syrup running down over the forehead"""
    b=mat('Butter',(.93,.66,.13),.30,Coat_Weight=.5); s=mat('Syrup',(.165,.040,.004),.05,Coat_Weight=1.,Specular_IOR_Level=.8); e=link(bpy.data.objects.new('butter',None)); e.rotation_mode='QUATERNION'
    q=prim('box',V((.01,-.10,.045)),(.21,.20,.075),b,(.06,-.05,.35),.02,name='butter'); q.modifiers[0].segments=5; q.parent=e
    k=TP.sauce(s,4,R0,.12,.90,((.20,.030),(-.55,.10),(.78,.12),(1.3,.05),(-1.25,.09),(2.0,.11),(-2.2,.07),(2.9,.10)),.010,wd=.13,name='syrup'); k.parent=e; return e
def goo(ms,col,rough,keys,frames,T,scale=9.,seed=0.,metal=0):
    """covers him in something, from the top down. keys: amount 0..1 over time"""
    from motion import curve
    for m in ms:
        t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=attr(t); mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(seed,seed*2,0); mp.inputs['Scale'].default_value=(1,1,.38); L.new(a.outputs['Vector'],mp.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=scale; q.inputs['Detail'].default_value=2.5; q.inputs['Distortion'].default_value=.4; L.new(mp.outputs[0],q.inputs[0])
        z=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],z.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=.42; L.new(z.outputs[2],s.inputs[0]); s.inputs[2].default_value=-.42*.63; d=N.new('ShaderNodeMath'); L.new(s.outputs[0],d.inputs[0]); L.new(q.outputs[0],d.inputs[1]); c=N.new('ShaderNodeMath'); L.new(d.outputs[0],c.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.50; r.inputs[2].default_value=.53; L.new(c.outputs[0],r.inputs[0])
        for f in frames: u=curve(keys,T(f)) if isinstance(keys,list) else keys; c.inputs[1].default_value=-.42+.80*u; c.inputs[1].keyframe_insert('default_value',frame=f)
        for nm,vl in(('Base Color',(*col,1)),('Roughness',rough),('Coat Weight',.6 if rough<.4 else 0)):
            i=p.inputs[nm]; x=N.new('ShaderNodeMix'); col_=nm=='Base Color'; x.data_type='RGBA' if col_ else 'FLOAT'; A,Bk,O=(6,7,2) if col_ else (2,3,0); L.new(r.outputs[0],x.inputs[0])
            if i.links: L.new(i.links[0].from_socket,x.inputs[A])
            else: x.inputs[A].default_value=i.default_value
            x.inputs[Bk].default_value=vl; L.new(x.outputs[O],i)
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.012; L.new(r.outputs[0],b.inputs['Height']); i=p.inputs['Normal']
        if i.links: L.new(i.links[0].from_socket,b.inputs['Normal'])
        L.new(b.outputs[0],i)
# ------------------------------------------------------------ things to wear
def emp(n): e=link(bpy.data.objects.new(n,None)); e.rotation_mode='QUATERNION'; return e
def into(e,L): 
    for o in L: o.parent=e
    return e
def mackerel(seed=0):
    r=random.Random(seed); e=emp('mackerel'); b=r.uniform(-.03,.03); i=link(bpy.data.objects.new('in',None)); i.parent=e; i.scale=(3.1,)*3; TP.fish([V((-.055+.11*u,0,b*math.sin(u*pi))) for u in np.linspace(0,1,14)],(0,-1,0),i,seed); return e
def plunger():
    r=mat('PlungeR',(.50,.035,.02),.35,Coat_Weight=.3); w=mat('PlungeW',(.62,.40,.18),.5); return into(emp('plunger'),[lathe([(.105,-.035),(.112,-.02),(.106,.0),(.098,.045),(.062,.085),(.034,.10),(.034,.135),(.0,.14)],r,40,'cup'),prim('cyl',V((0,0,.36)),(.030,.030,.52),w,bevel=.006)])
def cone():
    o=mat('ConeO',(1.,.18,.01),.5); w=mat('ConeW',(.9,.9,.88),.4); return into(emp('cone'),[prim('box',V((0,0,.012)),(.30,.30,.024),o,bevel=.006),lathe([(.115,.02),(.075,.21)],o,36,'c1',cap=False),lathe([(.0755,.205),(.052,.32)],w,36,'c2',cap=False),lathe([(.0515,.32),(.022,.46),(.0,.462)],o,36,'c3')])
def tyre():
    k=mat('Tyre',(.012,.012,.013),.75); P=[]; e=emp('tyre'); o=lathe([(.285,-.07),(.36,-.085),(.40,-.07),(.41,0),(.40,.07),(.36,.085),(.285,.07)],k,64,'ty',cap=False); L=[o]
    for i in range(36): a=2*pi*i/36; q=prim('box',V((.41*math.cos(a),.41*math.sin(a),0)),(.020,.035,.12),k,(0,0,a+.25),.004); L.append(q)
    return into(e,L)
def hive():
    m=mat('Straw',(.66,.40,.10),.8); L=[prim('sph',V((0,0,.05+.062*i)),(2*r,2*r,.105),m,bevel=0,seg=40) for i,r in enumerate((.17,.185,.18,.155,.115,.065))]; L.append(prim('sph',V((0,-.168,.13)),(.07,.05,.07),mat('BlackC',(.015,.015,.017),.35),bevel=0)); return into(emp('hive'),L)
def bee():
    y=mat('BeeY',(1.,.60,.02),.5); k=mat('BeeK',(.01,.01,.01),.5); w=mat('BeeW',(.75,.80,.85),.2); L=[prim('sph',V((0,.010*i-.012,0)),(.021-.003*abs(i-1),.014,.020-.003*abs(i-1)),(k,y,k,y)[i],bevel=0,seg=10) for i in range(4)]+[prim('sph',V((s*.013,0,.013)),(.024,.012,.003),w,(0,-s*.5,0),0,8) for s in(-1,1)]; from props import join; o=join(L,'bee'); return o.data
def bucket():
    g=mat('Zinc',(.45,.47,.50),.35,1.); c=mat('Cement',(.20,.20,.195),.6); return into(emp('bucket'),[lathe([(0,0),(.105,0),(.14,.26),(.147,.262),(.136,.26),(.102,.008),(0,.008)],g,40,'bk',cap=False),lathe([(0,.215),(.128,.215)],c,40,'cem',cap=False)])
def squeeze(col,name):
    m=mat('SQ_'+name,col,.28,Coat_Weight=.4); return into(emp('sq_'+name),[lathe([(0,-.11),(.036,-.11),(.039,-.10),(.036,-.02),(.036,.03),(.039,.05),(.034,.075),(.014,.095),(.009,.115),(.004,.165),(0,.166)],m,36,name)])
def shovel():
    b=mat('ShovelB',(.02,.13,.55),.35,Coat_Weight=.3); w=mat('ShovelW',(.55,.36,.17),.5); L=[prim('cyl',V((0,0,.0)),(.032,.032,1.05),w,bevel=.003)]; P=[];n=14
    for i in range(9):
        for j in range(n+1): x=(j/n-.5)*.56; z=-.50-.42*i/8; P.append((x,-.05*math.sin(i/8*pi*.8)-.05*(2*x/.56)**4,z))
    o=mesh('blade',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(8) for j in range(n)],b,True); o.modifiers.new('s','SOLIDIFY').thickness=.006; L.append(o); L.append(prim('box',V((0,0,.54)),(.13,.035,.035),b,bevel=.01)); return into(emp('shovel'),L)
def lump(col,rough,seed=0,n=10,name='lump'):
    """a falling dollop: blobs in one mesh"""
    r=random.Random(seed); m=mat('L_'+name,col,rough,Coat_Weight=.6 if rough<.4 else 0); L=[prim('sph',V((r.gauss(0,.03),r.gauss(0,.03),-.028*i)),(r.uniform(.05,.10),)*3,m,bevel=0,seg=14) for i in range(n)]; from props import join; o=join(L,name); o.rotation_mode='QUATERNION'; return o
WEAR=dict(mackerel=mackerel,plunger=plunger,cone=cone,tyre=tyre,hive=hive)
# ------------------------------------------------------------ the stack on the skeleton
class Stack:
    def __init__(s,h,d):
        """d: bites=[dict(k,a,dp,r,t)], gone={k:t}, implode=t"""
        s.h=h; s.d=d; s.gone=d.get('gone',{}); s.imp=d.get('implode'); s.T=h.T; B=h.rig.data.bones; s.bn=['Hips','Spine','Spine1','Spine2','Head']; s.bz=[h.zb,B['Spine'].head_local.z+.02,B['Spine1'].head_local.z+.02,B['Spine2'].head_local.z+.03,h.chinz+.02]; s.hd={b:B[b].head_local.copy() for b in s.bn}; s.raw={}
    def fall(s,t0,t):
        u=(t-t0-.05)/.13
        return 0. if u<=0 else (u*u if u<1 else 1-.16*math.exp(-(u-1)*1.1)*abs(math.sin((u-1)*2.6)))
    def drop(s,k,t): return s.T*sum(s.fall(g,t) for j,g in s.gone.items() if j<k)
    def post(s,t,a,G,P):
        up=(G['Spine1']@V((0,0,1))).normalized(); s.raw[round(t*2400)]=({b:(G[b].copy(),P[b].copy()) for b in s.bn},up); D=s.drop(ND-3,t); la=min(D,.36); sh=.085-.045*min(1,D/.4)
        w=s.wob(t)
        for b in a._kids('Spine'): P[b]=P[b]-up*D+w
        for S in('Left','Right'):
            for b in a._kids(S+'Shoulder'): P[b]=P[b]+up*(D-la)+(G['Spine1']@V((sh if S=='Left' else -sh,0,0)))
        i=s.sq(t)
        if i<1:
            m=P['Head']+G['Head']@(V(s.h.sk_mouth)-a.head['Head']); e=P['Head']+(m-P['Head'])*(1-i)
            for b in a._kids('Head'): P[b]=P[b]+(e-P['Head']) if b!='Head' else P[b]
            P['Head']=e
            for S in('Left','Right'):
                q=P[S+'Shoulder']; dl=(m-q)*(1-i)
                for b in a._kids(S+'Shoulder'): P[b]=P[b]+dl
    def wob(s,t): return V((0,0,0))
    def sq(s,t):
        if s.imp is None or t<s.imp: return 1.
        u=(t-s.imp)/.42; return max(.0004,(1-u)**1.4*(1+.10*math.sin(u*30)) if u<1 else .0004)
    def scb(s,t): x=s.sq(t); return {'Head':x,'LeftShoulder':x,'RightShoulder':x} if s.imp is not None else {}
    def frame(s,a,k,t,extra=True):
        """world matrix of pancake k (origin at the middle of its underside); k may be a fraction; ND is the top"""
        a.solve(t); raw,up=s.raw[round(t*2400)]; z=s.h.zb+k*s.T; i=0
        while i<3 and z>s.bz[i+1]: i+=1
        u=min(1,max(0,(z-s.bz[i])/(s.bz[i+1]-s.bz[i]))); p=V((0,.012,z)); q=[raw[s.bn[j]] for j in(i,i+1)]; A,Bq=[g@(p-s.hd[s.bn[j]])+o for (g,o),j in zip(q,(i,i+1))]; o=A.lerp(Bq,u); r=q[0][0].to_quaternion().slerp(q[1][0].to_quaternion(),u); dn=s.drop(k if k<ND else ND,t); o=o-up*dn
        for j,g in s.gone.items():                         # the shock of losing one
            if t>g: x=t-g; o+=r@V((.030*math.sin(x*24+k*.5),.018*math.sin(x*19),0))*math.exp(-x*5)*(k/ND)
        o+=r@V((.007*math.sin(k*2.6),.006*math.cos(k*3.7),0)); W=a.world(t)@(Matrix.Translation(o)@r.to_matrix().to_4x4()@Matrix.Rotation(k*2.1 if k<ND-3 else 0,4,'Z')); x=s.sq(t)
        if x<1: m=a.mouth(t) if False else s.mouthw(a,t); W=Matrix.Translation(m)@Matrix.Rotation((1-x)*4,4,'Y')@Matrix.Scale(x,4)@Matrix.Translation(-m)@W
        return W
    def mouthw(s,a,t):
        raw,up=s.raw[round(t*2400)]; g,o=raw['Head']; return a.world(t)@(o+g@(V(s.h.sk_mouth)-s.hd['Head'])-up*s.drop(ND-3,t))
    def rim(s,a,k,deg,t,r=R0):
        """a point on the edge of pancake k; angles are turned with the pancake's own turn"""
        W=s.frame(a,k,t); q=math.radians(deg)-(k*2.1 if k<ND-3 else 0); return W@V((r*math.sin(q),-r*math.cos(q),s.T*.5))
    def local(s,k,deg): return deg-math.degrees(k*2.1 if k<ND-3 else 0)
def mug():
    w=mat('WhiteC',(.80,.79,.76),.2,Coat_Weight=.6); c=mat('Coffee',(.05,.018,.008),.03,Coat_Weight=1.); return into(emp('mug'),[lathe([(0,-.05),(.036,-.05),(.043,-.044),(.044,.055),(.040,.055),(.039,-.03),(0,-.032)],w,30,'mg',cap=False),lathe([(0,.040),(.039,.040)],c,30,'cf',cap=False)])
def drip():
    s=mat('Syrup',(.165,.040,.004),.05,Coat_Weight=1.,Specular_IOR_Level=.8); o=lathe([(0,-.018),(.008,-.016),(.0115,-.008),(.010,.002),(.005,.014),(.0022,.03),(.0015,.06),(0,.061)],s,20,'drip'); o.rotation_mode='QUATERNION'; return o
