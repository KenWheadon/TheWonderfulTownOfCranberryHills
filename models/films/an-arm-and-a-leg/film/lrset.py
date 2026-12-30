"""Sets for LUNCH RUN: home-made grass, trees, sky, lamps and shop fronts (no downloads), the country road from Tandem, and a street that can run downhill."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, noise
import base, sets
from base import mat, link, mesh, box, boxes, lathe, tube, empty, texmat
from setpieces import text, curves
V=Vector; pi=math.pi; DL=base.DL
def tex_png(name,fn):
    """small tiling pictures made once with numpy"""
    d=DL+name; os.makedirs(d,exist_ok=True)
    if os.path.exists(d+'/Diffuse.jpg'): return
    from PIL import Image,ImageFilter
    n=512; r=np.random.default_rng(abs(hash(name))%1000)
    def fb(o=(4,8,16,32,64,128)):
        a=np.zeros((n,n))
        for k in o: g=r.random((k,k)); g=np.pad(g,((0,1),(0,1)),'wrap'); im=Image.fromarray((g*255).astype(np.uint8)).resize((n,n),Image.BICUBIC); a+=np.asarray(im,float)/255/o.index(k).__add__(1)
        return (a-a.min())/np.ptp(a)
    c=fn(fb,r,n); Image.fromarray(np.clip(c*255,0,255).astype(np.uint8)).save(d+'/Diffuse.jpg',quality=93); Image.fromarray(np.full((n,n),225,np.uint8)).save(d+'/Rough.jpg')
def _lerp(a,b,k): return np.array(a)*(1-k[...,None])+np.array(b)*k[...,None]
tex_png('sparse_grass',lambda f,r,n:_lerp((.16,.15,.07),(.30,.30,.14),f())*(.75+.5*f((64,128,256)))[...,None])
tex_png('gravel_road',lambda f,r,n:_lerp((.34,.30,.24),(.55,.50,.42),f((32,64,128,256)))*(.8+.4*r.random((n,n)))[...,None])
# ---------------------------------------------------------------- plants
def leafmat(name,c0,c1,trans=.35):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,c0,.6); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; o=N.new('ShaderNodeNewGeometry'); r=N.new('ShaderNodeValToRGB'); L.new(o.outputs['Random Per Island'],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*c0,1); e[1].color=(*c1,1); L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Specular IOR Level'].default_value=.25
    if trans: tr=N.new('ShaderNodeBsdfTranslucent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=trans; g=N.new('ShaderNodeMix'); g.data_type='RGBA'; g.blend_type='MULTIPLY'; g.inputs[0].default_value=1; g.inputs[7].default_value=(1.5,1.7,.5,1); L.new(r.outputs[0],g.inputs[6]); L.new(g.outputs[2],tr.inputs[0]); L.new(p.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0])
    return m
def tuft(i):
    r=random.Random(i); VV=[];F=[]; n=r.randint(26,40)
    for _ in range(n):
        a=r.uniform(0,2*pi); d=r.uniform(0,.10); x,y=d*math.cos(a),d*math.sin(a); h=r.uniform(.10,.30); lean=r.uniform(.02,.16); b=r.uniform(0,2*pi); w=r.uniform(.003,.006); s=V((-math.sin(b),math.cos(b),0))*w; k=len(VV); e=V((math.cos(b),math.sin(b),0))
        for u,q in((0,1),(.5,.8),(1,.05)): p=V((x,y,h*u))+e*lean*u*u; VV+=[p-s*q,p+s*q]
        F+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4)]
    return mesh('grass_medium_01',VV,F,leafmat('GrassB',(.075,.125,.022),(.20,.25,.055)),False)
def dandelion(i):
    r=random.Random(i+50); VV=[];F=[]; h=r.uniform(.12,.24); y=mat('Yellow',(.90,.62,.02),.6); o=lathe([(.001,h+.004),(.016,h+.002),(.020,h+.008),(.010,h+.014),(.001,h+.012)],y,9,'dandelion'); return o
def leaves(pts,size,m,seed,name):
    """a cloud of small two-sided leaf sprays"""
    r=np.random.default_rng(seed); P=np.asarray(pts,float); n=len(P); a=r.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,r.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s=size*r.uniform(.6,1.3,(n,1)); q=np.stack([P-a*s,P-b*s*.45+a*s*.1,P+a*s,P+b*s*.45+a*s*.1],1).reshape(-1,3); return mesh(name,q,np.arange(4*n).reshape(-1,4),m,False)
def tree(seed,kind=0):
    """trunk, forked limbs and leaf clumps on them; about five metres tall"""
    r=random.Random(seed); bark=bpy.data.materials.get('Bark') or mat('Bark',(.13,.095,.065),.95); O=[]; tips=[]
    def limb(p,d,L,rad,lev):
        P=[p]; q=p.copy(); dd=d.copy()
        for i in range(5): dd=(dd+V((r.gauss(0,.16),r.gauss(0,.16),r.gauss(.03,.09)))).normalized(); q=q+dd*L/5; P.append(q.copy())
        O.append(tube(P,[rad*(1-.55*i/5) for i in range(6)],bark,7 if lev<2 else 5,'limb'))
        if lev>=2: tips.extend(P[2:])
        if lev<3:
            for _ in range(3 if lev else 5): u=r.uniform(.5,1.); at=P[min(5,int(u*5))]; a=r.uniform(0,2*pi); nd=(dd*.55+V((math.cos(a),math.sin(a),r.uniform(.1,.6)))*(.9 if kind==0 else .7)).normalized(); limb(at,nd,L*r.uniform(.55,.75),rad*.5,lev+1)
    limb(V((0,0,-.2)),V((r.gauss(0,.08),r.gauss(0,.08),1)).normalized(),r.uniform(1.7,2.1),.13,0); rg=np.random.default_rng(seed); T=np.array([tuple(p) for p in tips]); idx=rg.integers(0,len(T),5200); pts=T[idx]+rg.normal(size=(5200,3))*np.array([.30,.30,.22]); O.append(leaves(pts,.085,leafmat('LeafA',(.030,.070,.012),(.115,.165,.030)) if kind==0 else leafmat('LeafB',(.045,.075,.015),(.17,.19,.04)),seed,'foliage')); return base.joined(O,'tree')
def shrub(seed):
    r=np.random.default_rng(seed); n=900; d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=d*r.uniform(.5,1,(n,1))**.5*np.array([.34,.34,.26])+[0,0,.22]; p[:,2]=np.abs(p[:,2]); return leaves(p,.05,leafmat('LeafA',(.030,.070,.012),(.115,.165,.030)),seed,'shrub')
_a={}
def asset(n,part=None):
    key=(n,id(bpy.context.scene.collection))
    if key not in _a or any(o.name not in bpy.data.objects for o in _a[key]):
        L=[tuft(i) for i in range(11)] if n.startswith('grass') else [dandelion(i) for i in range(5)] if n=='dandelion_01' else [tree(3,0)] if n=='tree_small_02' else [tree(8,1)] if n=='island_tree_02' else [shrub(i) for i in range(4)] if n.startswith('shrub') else THINGS[n]()
        for o in L: o.hide_render=True
        _a[key]=L
    return _a[key]
def clear(): _a.clear()
def lamp():
    m=mat('LampIron',(.018,.035,.030),.45,.6); g=mat('LampGlass',(.85,.82,.70),.3); O=[lathe([(.16,0),(.16,.10),(.09,.16),(.07,.55),(.055,.62),(.045,.75),(.035,2.9),(.05,2.95),(.05,3.02),(.03,3.05)],m,18,'lamp'),lathe([(.08,3.05),(.13,3.40),(.12,3.42)],g,8,'glass'),lathe([(.16,3.42),(.10,3.55),(.03,3.62),(.02,3.72),(.0,3.74)],m,8,'cap')]; return [base.joined(O,'street_lamp')]
def hydrant():
    m=mat('HydRed',(.55,.03,.02),.35,Coat_Weight=.4); O=[lathe([(.17,0),(.17,.05),(.11,.06),(.11,.50),(.14,.51),(.14,.56),(.11,.58),(.09,.68),(.04,.74),(.03,.80),(0,.80)],m,20,'hyd')]
    for s in(-1,1): o=lathe([(.055,0),(.055,.09),(.07,.09),(.07,.12),(0,.12)],m,12,'n'); o.data.transform(Matrix.Translation((s*.09,0,.40))@Matrix.Rotation(s*pi/2,4,'Y')); O.append(o)
    o=lathe([(.07,0),(.07,.09),(.085,.09),(.085,.13),(0,.13)],m,12,'n'); o.data.transform(Matrix.Translation((0,-.09,.36))@Matrix.Rotation(pi/2,4,'X')); O.append(o); return [base.joined(O,'hydrant')]
def bin_():
    m=mat('Bin',(.22,.23,.24),.4,.7); O=[lathe([(.20,0),(.24,.72),(.255,.73),(.255,.76)],m,24,'bin'),lathe([(.265,.76),(.25,.80),(.10,.86),(0,.87)],m,24,'lid')]; return [base.joined(O,'bin')]
def planter():
    w=mat('PlWood',(.24,.14,.07),.8); O=[box((-.5,-.2,0),(.5,.2,.38),w,'pl',.01),box((-.46,-.16,.37),(.46,.16,.39),mat('Soil',(.03,.02,.015),1.))]; r=np.random.default_rng(4); p=r.uniform((-.45,-.15,.36),(.45,.15,.62),(420,3)); O.append(leaves(p,.05,leafmat('LeafA',(.030,.070,.012),(.115,.165,.030)),4,'l')); f=r.uniform((-.45,-.17,.52),(.45,.15,.68),(70,3)); O.append(leaves(f,.03,mat('Petals',(.72,.05,.10),.6),5,'f')); return [base.joined(O,'planter')]
def cover():
    """a cast-iron manhole cover and its frame"""
    m=mat('CastIron',(.085,.078,.072),.55,.75); R=.33; O=[lathe([(R-.01,0),(R,.006),(R,.034),(R-.012,.040),(R-.03,.040),(R-.032,.034),(0,.034)],m,48,'lid')]; I=[]
    for i in range(-5,6):
        for j in range(-5,6):
            x,y=i*.052+(j%2)*.026,j*.050
            if math.hypot(x,y)<R-.055: I.append(((x-.018,y-.007,.033),(x+.018,y+.007,.041)))
    O.append(boxes(I,m,'studs')); l=base.joined(O,'cover_lid'); f=lathe([(R+.012,-.05),(R+.012,.008),(R+.03,.014),(R+.07,.014),(R+.085,.004),(R+.085,-.05)],m,48,'cover_frame',cap=False); return [l,f]
THINGS=dict(street_lamp_01=lambda:lamp(),fire_hydrant=lambda:hydrant(),metal_trash_can=lambda:bin_(),planter_box_01=lambda:planter(),water_manhole_cover=lambda:cover())
base.asset=asset; sets.asset=asset
def imported(path,at,turn=0,scale=1,keep=None):
    """stands in for setpieces.imported: a fresh copy of one of the things above"""
    n=os.path.basename(path).split('.')[0]; e=empty(n,at,turn); e.scale=(scale,)*3; L=[]
    for o in THINGS[n](): o.parent=e; L.append(o)
    return e,L
import setpieces; setpieces.imported=imported
# ---------------------------------------------------------------- sky and sun
SUN=V((.42,-.70,.58)).normalized()
def sky(res,spp,sun=SUN,energy=4.4,clouds=.52,strength=.95):
    sc=base.stage(res,spp,None,strength,(tuple(sun),energy,(1,.90,.76))); w=sc.world; t=w.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0])
    r=N.new('ShaderNodeValToRGB'); L.new(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.62,.73,.86,1); e[1].position=.75; e[1].color=(.075,.19,.50,1); k=e.new(.18); k.color=(.30,.48,.78,1)
    # clouds: noise on a flat layer overhead
    mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; L.new(s.outputs[2],mx.inputs[0]); mx.inputs[1].default_value=.02; ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L.new(mx.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.10; dv=[]
    for i in(0,1): d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; L.new(s.outputs[i],d.inputs[0]); L.new(ad.outputs[0],d.inputs[1]); dv.append(d)
    cb=N.new('ShaderNodeCombineXYZ'); L.new(dv[0].outputs[0],cb.inputs[0]); L.new(dv[1].outputs[0],cb.inputs[1]); cb.inputs[2].default_value=3.7
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.62; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.56; n.inputs['Distortion'].default_value=.25; L.new(cb.outputs[0],n.inputs[0]); q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=clouds; q.inputs[2].default_value=clouds+.17; L.new(n.outputs[0],q.inputs[0])
    n2=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],n2.inputs[0]); e=n2.color_ramp.elements; e[0].position=clouds; e[0].color=(1.0,1.0,1.0,1); e[1].position=min(1,clouds+.30); e[1].color=(.55,.60,.68,1)
    h=N.new('ShaderNodeMapRange'); h.inputs[1].default_value=.01; h.inputs[2].default_value=.10; L.new(s.outputs[2],h.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; L.new(q.outputs[0],a.inputs[0]); L.new(h.outputs[0],a.inputs[1]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(a.outputs[0],m.inputs[0]); L.new(r.outputs[0],m.inputs[6]); L.new(n2.outputs[0],m.inputs[7]); L.new(m.outputs[2],N['Background'].inputs[0]); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256; return sc
def panel(lines,at,w,h,col,turn=0,frame=(.86,.86,.82),depth=.03,parent=None):
    """a painted board facing -Y; lines=[(text,size,z,colour)]"""
    e=empty('panel',at,turn); e.parent=parent; box((-w/2-.03,0,-h/2-.03),(w/2+.03,depth,h/2+.03),mat('PanF',frame,.5),'pf',.004,e); box((-w/2,-.008,-h/2),(w/2,.004,h/2),mat('PanB',col,.5),'pb',0,e)
    for s,z_,z,c in lines: t=text(s,(0,-.012,z),z_,mat('PanT',c,.5)); t.parent=e
    return e
def billboard(at,turn=0):
    e=panel([('SANDWICH',.62,.42,(.95,.92,.84)),('TODAY ONLY!',.40,-.18,(1,.80,.12)),('5 MILES',.24,-.62,(.95,.92,.84))],at,3.5,1.75,(.60,.025,.02),turn); wd=mat('Post',(.16,.11,.07),.85)
    for x in(-1.3,1.3): box((x-.06,.03,-3.2),(x+.06,.15,.9),wd,'post',.005,e)
    return e
