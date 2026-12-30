"""Rug Court: walnut panels, a high bench, a witness stand, twelve rolled-up rugs in the jury box, exhibits that can be eaten, and a lamp."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
import setpieces as S, street as ST, kitset as KS, props as PR, moth
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); LIB=HERE+'/lib'
X0,X1,Y0,Y1,H=-5.2,5.2,-5.2,5.4,4.5
BZ=1.42; JZ=.42; LAMP=V((-.25,1.35,2.95)); RACK=V((1.45,2.15,0)); STAND=V((-2.55,3.35,0))
MATS=dict(a=('persian',ST.PERSIAN,7),b=('teal',ST.TEAL,3),c=('cream',ST.CREAM,5),d=('plum',ST.PLUM,9))
rug=lambda k:ST.rug_mat(*MATS[k])
def wood(name,col,rough=.34):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,rough,Coat_Weight=.35,Coat_Roughness=.18); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,9,1.1); L.new(g.outputs['Position'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=6; n.inputs['Distortion'].default_value=1.4; L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(*[c*.42 for c in col],1); e[1].position=.72; e[1].color=(*[min(1,c*1.45) for c in col],1); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
W=lambda:wood('Walnut',(.150,.062,.026)); O=lambda:wood('Mahog',(.235,.080,.030),.26); BR=lambda:mat('Brass',(.78,.53,.20),.24,1.)
def bx(lo,hi,m,b=.008): return S.box(lo,hi,m,bevel=b)
def merge(L,name):
    o=PR.join(L,name); return o
def panels(plane,a0,a1,z0,z1,n,m,at,face):
    """raised frames along a wall. plane 'x' (wall runs along x at y=at, facing face) or 'y'"""
    w=(a1-a0)/n; I=[]
    for i in range(n):
        p,q=a0+i*w+.09,a0+(i+1)*w-.09
        for lo,hi in(((p,z0),(q,z0+.05)),((p,z1-.05),(q,z1)),((p,z0+.05),(p+.05,z1-.05)),((q-.05,z0+.05),(q,z1-.05)),((p+.10,z0+.10),(q-.10,z1-.10))):
            d=.030 if hi[0]-lo[0]<.06 or hi[1]-lo[1]<.06 else .016; y=sorted((at,at+face*d))
            I.append(((lo[0],y[0],lo[1]),(hi[0],y[1],hi[1]),0) if plane=='x' else ((y[0],lo[0],lo[1]),(y[1],hi[0],hi[1]),0))
    o=S.boxes(I,'panels'); o.data.materials.append(m); return o
WIN=(-2.9,-.2,2.5)
def room():
    fl=KS.mat_from(LIB,'floor.oak-herringbone'); KS.quad('Floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],fl,.6); w,o=W(),O(); pl=mat('Plaster',(.60,.52,.38),.9); ce=mat('Ceil',(.62,.57,.48),.9)
    for a,b in(((X0,Y1,0),(X1,Y1+.1,H)),((X1,Y0,0),(X1+.1,Y1,H)),((X0,Y0-.1,0),(X1,Y0,H))): S.box(a,b,pl)
    S.box((X0,Y0,H),(X1,Y1,H+.05),ce)
    S.box((X0,Y1-.03,0),(X1,Y1,3.0),w); S.box((X1-.03,Y0,0),(X1,Y1,2.4),w); S.box((X0,Y0,0),(X1,Y0+.03,2.4),w); panels('x',X0,X1,.25,2.85,8,o,Y1-.03,-1); panels('y',Y0,Y1,.25,2.25,8,o,X1-.03,-1); panels('x',X0,X1,.25,2.25,8,o,Y0+.03,1)
    bx((X0,Y1-.12,3.0),(X1,Y1,3.10),o); bx((X1-.10,Y0,2.4),(X1,Y1,2.48),o); bx((X0,Y0,2.4),(X1,Y0+.10,2.48),o)
    # window wall
    S.box((X0-.25,Y0,0),(X0,Y1,.95),pl); S.box((X0-.25,Y0,3.75),(X0,Y1,H),pl); e=[Y0]+[v for c in WIN for v in(c-.62,c+.62)]+[Y1]
    for a,b in zip(e[::2],e[1::2]): S.box((X0-.25,a,.95),(X0,b,3.75),pl); 
    S.box((X0,Y0,0),(X0+.03,Y1,.95),w); panels('y',Y0,Y1,.18,.82,8,o,X0+.03,1); bx((X0-.02,Y0,.95),(X0+.10,Y1,1.01),o)
    for c in WIN:
        for y in(c-.62,c-.02,c+.58): S.box((X0-.14,y,.95),(X0-.08,y+.04,3.75),o)
        for z in(1.9,2.85): S.box((X0-.14,c-.62,z),(X0-.08,c+.62,z+.04),o)
    # sign
    g=mat('Gilt',(.86,.60,.20),.28,1.); S.text('PARKING COURT',(0,Y1-.06,3.66),.46,g,(90,0,0),.022); S.text('WE DO NOT VALIDATE',(0,Y1-.135,3.05),.075,g,(90,0,0),.003)
    for sx in(-1,1):   # two ceremonial rugs either side
        hangrug(V((sx*2.55,Y1-.10,2.95)),1.15,1.75,'ab'[sx>0],rod=True)
def bench():
    w,o,g=W(),O(),BR(); bx((-1.75,3.25,0),(1.75,3.95,BZ-.05),w); panels('x',-1.75,1.75,.18,BZ-.18,4,o,3.25,-1); bx((-1.88,3.12,BZ-.05),(1.88,4.05,BZ),o,.012); bx((-1.80,3.18,0),(1.80,3.26,.12),o); bx((-1.8,3.16,BZ-.10),(1.8,3.25,BZ-.05),o); S.box((-1.75,3.95,0),(1.75,5.3,JZ),w)
    lea=mat('Oxblood',(.115,.012,.012),.35,Coat_Weight=.3); bx((-.42,4.95,JZ+.35),(.42,5.10,2.42),o,.03); bx((-.35,4.90,JZ+.45),(.35,4.97,2.33),lea,.03)   # the judge's chair
    S.text('JUDGE  BERBER',(0,3.115,BZ-.19),.095,g,(90,0,0),.004)
    # books
    for i,(c,h) in enumerate((((.20,.02,.02),.05),((.02,.09,.06),.06),((.03,.04,.14),.045))): prim('box',V((-1.25,3.62,BZ+.025+.052*i)),(.32,.23,.05),mat(f'Bk{i}',c,.5),(0,0,.1*i),.006)
    # sound block
    prim('cyl',V((-.38,3.70,BZ+.014)),(.15,.15,.028),o)
def gavel():
    o,g=O(),BR(); L=[prim('cyl',V((0,0,0)),(.062,.062,.105),o,(0,0,0),.006),prim('cyl',V((0,0,.035)),(.066,.066,.012),g,bevel=0),prim('cyl',V((0,0,-.035)),(.066,.066,.012),g,bevel=0),prim('cyl',V((0,-.15,0)),(.020,.020,.27),o,(pi/2,0,0),.003)]; return merge(L,'gavel')
def chair(at,turn,seat=None,z=0):
    o=O(); s=seat or mat('SeatG',(.03,.10,.06),.45,Coat_Weight=.2); L=[prim('box',V((0,0,.44)),(.46,.44,.05),s,bevel=.02),prim('box',V((0,.215,.94)),(.44,.027,.07),o,bevel=.01),prim('box',V((0,.215,.72)),(.44,.022,.05),o)]+[prim('box',V((sx*.20,.215,.50)),(.035,.035,.98),o) for sx in(-1,1)]+[prim('box',V((sx*.20,-.19,.21)),(.035,.035,.42),o) for sx in(-1,1)]+[prim('box',V((x,.215,.60)),(.02,.018,.62),o,bevel=0) for x in(-.1,0,.1)]
    e=merge(L,'chair'); e.matrix_world=Matrix.Translation((at[0],at[1],z))@Matrix.Rotation(turn,4,'Z')@e.matrix_world
def tables():
    w,o=W(),O()
    for sx in(-1,1):
        x,y=sx*1.55,-.35; bx((x-.88,y-.38,.74),(x+.88,y+.38,.79),o,.01); bx((x-.80,y+.26,.12),(x+.80,y+.30,.74),w); [bx((x+a*.80-.04,y-.33,0),(x+a*.80+.04,y+.33,.74),w) for a in(-1,1)]; chair((x+sx*.45,-1.75),pi)
    pa=mat('Paper',(.86,.84,.76),.8); r=random.Random(1)
    for i in range(6): prim('box',V((1.55+r.uniform(-.5,.5),-.35+r.uniform(-.2,.2),.793+.002*i)),(.21,.297,.002),pa,(0,0,r.uniform(-1,1)),0)
    prim('box',V((-.98,-.42,.86)),(.40,.12,.29),mat('Case',(.16,.07,.03),.45,Coat_Weight=.3),(0,0,.25),.02); prim('box',V((-.98,-.42,1.015)),(.12,.03,.02),BR(),(0,0,.25))
def gallery():
    w,o=W(),O(); 
    for sx in(-1,1):
        x=sorted((sx*.85,sx*5.1)); bx((x[0],-2.75,.86),(x[1],-2.63,.94),o,.012); bx((x[0],-2.73,.0),(x[1],-2.65,.10),o)
        I=[((x[0]+.08+.17*i,-2.71,.1),(x[0]+.12+.17*i,-2.67,.86),0) for i in range(25)]; q=S.boxes(I,'bal'); q.data.materials.append(w)
        for y in(-3.45,-4.4): bx((x[0]+.1,y-.22,.40),(x[1]-.1,y+.22,.45),o,.01); bx((x[0]+.1,y-.27,.42),(x[1]-.1,y-.22,1.0),o,.01); [bx((a,y-.25,0),(a+.05,y+.2,.42),w) for a in(x[0]+.1,x[1]-.15)]
def carpet_mat():
    m=mat('Carpet',(.36,.016,.022),.95,Sheen_Weight=.4); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); x=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'],x.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='ABSOLUTE'; L.new(x.outputs[0],a.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; L.new(a.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.33,.014,.020,1); e[1].position=.50; e[1].color=(.62,.38,.09,1); k=e.new(.545); k.color=(.33,.014,.020,1); k=e.new(.57); k.color=(.62,.38,.09,1); k=e.new(.585); k.color=(.20,.008,.012,1); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=300; L.new(c.outputs['Object'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.004; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
def sheet(P,m,name='sheet',thick=.012):
    """grid of points (nu,nv,3)"""
    nu,nv=P.shape[:2]; me=bpy.data.meshes.new(name); me.from_pydata(P.reshape(-1,3).tolist(),[],[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]); me.materials.append(m); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=thick; s.offset=1; return o
def carpet(y0=-5.1,y1=3.1):
    ys=np.linspace(y0,y1,120); xs=np.linspace(-.62,.62,9); X,Y=np.meshgrid(xs,ys); return sheet(np.stack([X,Y,.004+0*X],-1).transpose(0,1,2),carpet_mat(),'carpet')
# ---- exhibits
def moth_shape(x,z,s=1.):
    """inside his outline? x,z from the middle of the chest, metres"""
    a=np.arctan2(z,np.abs(x)); r=np.hypot(x,z); k=r<moth.outline(a)*.62*s
    k|=(x/(.125*s))**2+((z-.24*s)/(.135*s))**2<1; k|=(x/(.15*s))**2+((z+.12*s)/(.42*s))**2<1
    for sx in(-1,1):
        u=np.clip((z-.33*s)/(.23*s),0,1); k|=(np.abs(sx*x-(.05+.13*u**1.2)*s)<.024*s*(1-.3*u))&(z>.30*s)&(z<.56*s)
    return k
def eaten_mat(k):
    b=rug(k); m=b.copy(); m.name='Eat_'+k; t=m.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeAttribute'); a.attribute_name='bite'; v=N.new('ShaderNodeValue'); v.name='now'; v.outputs[0].default_value=0; g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; L.new(a.outputs['Fac'],g.inputs[0]); L.new(v.outputs[0],g.inputs[1]); L.new(g.outputs[0],N['Principled BSDF'].inputs['Alpha']); return m
def hangrug(top,w,h,k,rod=False,bites=None,shape=None):
    """top: middle of the upper edge. bites: [(x,z,r,t)] from the top middle, z down negative; shape: a hole that has always been there"""
    nx,nz=int(w*110),int(h*110); 
    if bites is None and shape is None: nx,nz=40,60
    xs=np.linspace(-w/2,w/2,nx); zs=np.linspace(0,-h,nz); X,Z=np.meshgrid(xs,zs,indexing='ij'); Y=.018*np.sin(X*7+.6)*(-Z/h)+.006*np.sin(X*19)*(-Z/h); me=bpy.data.meshes.new('hang'); me.from_pydata(np.stack([X,Y,Z],-1).reshape(-1,3).tolist(),[],[(i*nz+j,i*nz+j+1,(i+1)*nz+j+1,(i+1)*nz+j) for i in range(nx-1) for j in range(nz-1)]); u=me.uv_layers.new(); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); UV=np.stack([(-Z/h).ravel(),(X/w+.5).ravel()],1); u.data.foreach_set('uv',UV[vi].ravel()); me.shade_smooth(); o=link(bpy.data.objects.new('hang',me)); o.location=top; L=[o]
    if bites is not None or shape is not None:
        b=np.full(X.shape,99.); rg=np.random.default_rng(4); wob=1+.10*np.sin(np.arctan2(Z,X)*9)
        for x,z,r,t in bites or []: d=np.hypot(X-x,Z-z)+.006*np.sin(np.arctan2(Z-z,X-x)*7); b=np.where((d<r)&(b>t),t,b)
        if shape is not None: b=np.where(shape(X,Z),-1,b)
        a=me.attributes.new('bite','FLOAT','POINT'); a.data.foreach_set('value',b.astype(np.float32).ravel()); m=eaten_mat(k); o['m']=m.name
    else: m=rug(k)
    me.materials.append(m); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.010
    r=random.Random(2); P=[];F=[]
    for i in range(int(w*90)):
        x=-w/2+(i+.5)*w/int(w*90); 
        if shape is None and bites and any(abs(x-c[0])<c[2] and c[1]-c[2]<-h+.02 for c in bites): continue
        n=len(P); l=r.uniform(.05,.07); d=r.gauss(0,.006); y=.018*math.sin(x*7+.6)+.006*math.sin(x*19)-.005; P+=[(x-.0035,y,-h),(x+.0035,y,-h),(x+d+.002,y,-h-l),(x+d-.002,y,-h-l)]; F.append((n,n+1,n+2,n+3))
    fm=bpy.data.meshes.new('fr'); fm.from_pydata(P,[],F); fm.materials.append(mat('Fringe',(.72,.62,.44),.9)); f=link(bpy.data.objects.new('fr',fm)); f.location=top; L.append(f)
    if rod: prim('cyl',V(top)+V((0,0,.012)),(.03,.03,w+.16),BR(),(0,pi/2,0),0)
    return L
def rack(k=None,letter='A',bites=None,shape=None,stub=False):
    """brass stand with an exhibit on it"""
    g=BR(); x,y,_=RACK; T=1.98
    for sx in(-1,1): prim('cyl',V((x+sx*.76,y,T/2)),(.035,.035,T),g,bevel=0); prim('box',V((x+sx*.76,y,.02)),(.07,.55,.04),g,bevel=.01); prim('sph',V((x+sx*.76,y,T+.03)),(.07,.07,.07),g,bevel=0)
    prim('cyl',V((x,y,T-.03)),(.032,.032,1.52),g,(0,pi/2,0),0)
    c=mat('Card',(.88,.85,.76),.6); prim('box',V((x,y-.03,T+.12)),(.60,.014,.19),c,bevel=.004); S.text('EXHIBIT '+letter,(x,y-.039,T+.12),.098,mat('InkB',(.02,.02,.025),.6),(90,0,0),.0008)
    if k: return hangrug(V((x,y,T-.04)),1.34,1.62,k,bites=bites,shape=shape)
    return []
def bite_time(L,fr,T):
    m=bpy.data.materials[L[0]['m']]; n=m.node_tree.nodes['now'].outputs[0]
    for f in fr: n.default_value=T(f); n.keyframe_insert('default_value',frame=f)
    ST.linear(m.node_tree)
# ---- witness and jury
def stand(mt=True):
    w,o,g=W(),O(),BR(); x,y,_=STAND; bx((x-.62,y-.55,0),(x+.62,y+.65,.22),w); bx((x-.62,y-.55,.22),(x+.62,y-.49,1.02),w); panels('x',x-.62,x+.62,.32,.94,2,o,y-.55,-1); [bx((a,y-.485,.22),(a+.06,y+.45,1.02),w) for a in(x-.62,x+.56)]; bx((x-.68,y-.62,1.02),(x+.68,y-.44,1.074),o,.012); [bx((a-.05,y-.45,1.02),(a+.11,y+.5,1.07),o,.012) for a in(x-.62,x+.56)]
    chair((x,y+.12),0,z=.22); S.text('WITNESS',(x,y-.592,.86),.075,g,(90,0,0),.003)
    k=mat('BlackM',(.015,.015,.017),.4); pts=[(x+.16,y-.50,1.07),(x+.16,y-.50,1.20),(x+.12,y-.40,1.30),(x+.07,y-.30,1.33)]; me=S.curves([(S.rnd(pts,.06),False)],.006,k,'mic',2); link(bpy.data.objects.new('mic',me)); prim('sph',V((x+.055,y-.285,1.335)),(.045,.06,.045),mat('MicH',(.10,.10,.11),.55,.8),(0,0,.5),0)
    return doormat(V((x,y+.10,.22+.47))) if mt else []
def coir():
    m=bpy.data.materials.get('Coir')
    if m: return m
    m=mat('Coir',(.40,.235,.095),.97); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=130; n.inputs['Detail'].default_value=4; L.new(c.outputs['Object'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(.14,.07,.025,1); e[1].position=.68; e[1].color=(.56,.36,.16,1); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.006; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
def doormat(at,w=.80,h=.70):
    """sitting up straight in the witness chair, slightly nervous"""
    rg=np.random.default_rng(1); e=link(bpy.data.objects.new('doormat',None)); k=mat('InkB',(.02,.02,.025),.6); b=prim('box',V((0,0,h/2)),(w,.030,h),coir(),bevel=.010); L=[b]
    n=2600; side=rg.integers(0,4,n); u=rg.uniform(-.5,.5,n); P=[];F=[]
    for s,q in zip(side,u):   # bristly edge
        p=np.array([(q*w,0,h),(q*w,0,0),(w/2,0,h*(q+.5)),(-w/2,0,h*(q+.5))][s]); d=np.array([(0,0,1),(0,0,-1),(1,0,0),(-1,0,0)][s])*rg.uniform(.010,.024)+rg.normal(size=3)*.004; p=p+np.array([0,rg.uniform(-.013,.013),0]); t=np.array([d[2],0,-d[0]]); t=t/np.linalg.norm(t)*.0012; i=len(P); P+=[p-t,p+t,p+d]; F.append((i,i+1,i+2))
    me=bpy.data.meshes.new('br'); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.materials.append(coir()); L.append(link(bpy.data.objects.new('br',me)))
    L.append(S.text('WELCOME',(0,-.0165,h*.52),.150,k,(90,0,0),.0012)); fr=S.boxes([((-w/2+.05,-.0175,h-.075),(w/2-.05,-.012,h-.06),0),((-w/2+.05,-.0175,.06),(w/2-.05,-.012,.075),0),((-w/2+.05,-.0175,.06),(-w/2+.065,-.012,h-.06),0),((w/2-.065,-.0175,.06),(w/2-.05,-.012,h-.06),0)],'bd'); fr.data.materials.append(k); L.append(fr)
    for q in L: q.parent=e
    e.location=at; e.rotation_euler=(math.radians(-9),0,0); return [e]
def roll(k,h=.92,seed=0):
    """a rolled rug, spiral and all"""
    n=110; a=np.linspace(0,2*pi*3.4,n); r=.030+.086*(a/a[-1]); x,y=r*np.cos(a+seed),r*np.sin(a+seed); P=np.stack([np.stack([x,y,0*x],1),np.stack([x,y,0*x+h],1)],1); me=bpy.data.meshes.new('roll'); me.from_pydata(P.reshape(-1,3).tolist(),[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]); u=me.uv_layers.new(); s=np.cumsum(np.r_[0,np.hypot(np.diff(x),np.diff(y))]); s/=s[-1]; vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); UV=np.stack([np.repeat(s,2),np.tile([0,1],n)],1); u.data.foreach_set('uv',UV[vi].ravel()); me.shade_smooth(); me.materials.append(rug(k)); o=link(bpy.data.objects.new('roll',me)); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.013; q.offset=-1; return o
JX=(3.75,4.55); JY=[-.55+.62*i for i in range(6)]
def jury(full=True,gone=(),tags=False):
    w,o,g=W(),O(),BR(); bx((3.12,-1.05,0),(3.20,3.05,.86),w); panels('y',-1.05,3.05,.14,.76,5,o,3.12,-1); bx((3.06,-1.12,.86),(3.26,3.12,.92),o,.012); [bx((3.205,a,0),(5.1,a+.07,.86),w) for a in(-1.05,2.98)]; bx((4.18,-1.0,0),(5.1,3.0,.30),w); S.text('JURY',(3.055,1.0,.89),.05,g,(90,0,-90),.002); r=random.Random(6); n=0; J=[]
    sm=mat('SeatR',(.12,.015,.02),.4); pc=mat('Tag',(.90,.88,.80),.6); ink=mat('InkB',(.02,.02,.025),.6)
    for row in(0,1):
        for i,y in enumerate(JY):
            n+=1; x=JX[row]; z=.30*row; chair((x,y),-pi/2,sm,z)
            if tags and n!=2:
                t=prim('box',V((x-.09+.02*(n%3),y+.05*(n%2),z+.468)),(.10,.10,.005),pc,(0,0,.5*n),.002); S.text(str(n),(x-.09+.02*(n%3),y+.05*(n%2),z+.4715),.07,ink,(0,0,-90+28*n),.0004); scraps([(x,y,z+.467),(x-.05,y+.05,z+.467)],16,n,spread=.07)
            if not full or n in gone: continue
            k='abcd'[(n*3+row)%4]; o_=roll(k,r.uniform(.80,1.0),n); hs=o_.data.vertices[1].co.z; tilt=Matrix.Translation((x-.02,y,z+.465))@Matrix.Rotation(r.uniform(-.05,.05),4,'X')@Matrix.Rotation(.13+r.uniform(-.03,.05),4,'Y'); o_.matrix_world=tilt@Matrix.Rotation(r.uniform(0,6),4,'Z')
            t=prim('box',V((0,0,0)),(.10,.006,.10),pc,bevel=.002); c=S.text(str(n),(0,0,0),.070,ink,(90,0,0),.0006); M=tilt@Matrix.Translation((-.126,0,hs*.68))@Matrix.Rotation(-pi/2,4,'Z'); t.matrix_world=M; c.matrix_world=M@Matrix.Translation((0,-.004,0))@Matrix.Rotation(pi/2,4,'X'); J.append(o_)
            s=prim('cyl',V((0,0,0)),(.242,.242,.012),mat('Twine',(.62,.48,.26),.9),bevel=0); s.matrix_world=tilt@Matrix.Translation((0,0,hs*.45))
    return J
def cone(at,turn=0.,s=1.):
    import base; m=mat('ConeO',(.90,.16,.012),.45); w=mat('ConeW',(.85,.85,.82),.4)
    L=[base.lathe([(.135,.03),(.095,.17)],m,28,'c'),base.lathe([(.0955,.168),(.066,.28)],w,28,'c'),base.lathe([(.0655,.279),(.030,.43),(.022,.445),(.0,.447)],m,28,'c')]; [bpy.context.view_layer.update()]; L.append(prim('box',V((0,0,.018)),(.34,.34,.036),m,bevel=.012)); o=PR.join(L,'cone'); o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(turn,4,'Z')@Matrix.Scale(s,4); return o
def cones():
    pc=mat('Tag',(.90,.88,.80),.6); ink=mat('InkB',(.02,.02,.025),.6); r=random.Random(3); n=0
    for row in(0,1):
        for i,y in enumerate(JY):
            n+=1; x=JX[row]; z=.30*row+.466; cone((x-.02,y,z),r.uniform(-.25,.25),r.uniform(1.12,1.25)); prim('box',V((x-.155,y,z+.24)),(.006,.12,.12),pc,(0,.24,0),.002); S.text(str(n),(x-.161,y,z+.24),.085,ink,(90,0,-90),.0006)
def scraps(pts,n=26,seed=3,cols=((.40,.05,.06),(.05,.22,.24),(.62,.52,.35),(.20,.06,.18)),spread=.12):
    """tufts of wool left behind"""
    rg=np.random.default_rng(seed); by={}
    for p in pts:
        for i in range(n):
            c=int(rg.integers(len(cols))); P,F=by.setdefault(c,([],[])); q=np.array(p)+rg.normal(size=3)*[spread,spread,.0]+[0,0,.003]
            for _ in range(9): d=rg.normal(size=3)*.012; d[2]=abs(d[2])*.6; t=rg.normal(size=3)*.0012; i0=len(P); P+=[tuple(q-t),tuple(q+t),tuple(q+d)]; F.append((i0,i0+1,i0+2))
    for c,(P,F) in by.items(): me=bpy.data.meshes.new('sc'); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.materials.append(mat(f'Tuft{c}{seed}',cols[c],.95)); link(bpy.data.objects.new('sc',me))
# ---- the lamp
def lamp():
    g=BR(); L=[prim('cyl',V((0,0,.62)),(.018,.018,.95),g,bevel=0),prim('cyl',V((0,0,.19)),(.16,.16,.06),g,bevel=.01),prim('cyl',V((0,0,-.21)),(.07,.07,.03),g,bevel=.01)]; e=mat('Globe',(1.,.80,.46),.3,emit=5.5); gl=prim('sph',V((0,0,0)),(.40,.40,.40),e,bevel=0,seg=40); L.append(gl); o=link(bpy.data.objects.new('lamp',None)); [setattr(q,'parent',o) for q in L]; l=bpy.data.lights.new('Lamp','POINT'); l.energy=48; l.shadow_soft_size=.21; l.color=(1.,.76,.44); q=link(bpy.data.objects.new('LampL',l)); q.parent=o; gl.visible_shadow=False; o.location=LAMP; return o,l
def light():
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.75,.86,1.,1); b.inputs[1].default_value=1.6
    s=bpy.data.lights.new('Sun','SUN'); s.energy=7; s.angle=.02; s.color=(1.,.86,.66); o=link(bpy.data.objects.new('Sun',s)); o.rotation_euler=V((1.,.16,-.72)).to_track_quat('-Z','Y').to_euler()
    import gear as G
    for c in WIN: G.area((X0+.12,c,2.4),(X0+3,c,1.4),1.5,60,(.95,.95,1.))
    for y,e in((-2.6,95),(1.2,120),(3.6,50)):
        l=bpy.data.lights.new('Ceil','AREA'); l.shape='RECTANGLE'; l.size=4.5; l.size_y=1.8; l.energy=e; l.color=(1.,.87,.70); q=link(bpy.data.objects.new('Ceil',l)); q.location=(.3,y,H-.1); q.visible_camera=False; q.visible_glossy=False
def build(shot):
    room(); bench(); tables(); gallery(); o={}; 
    o['carpet']=None if shot.get('nocarpet') else carpet(*shot.get('carpet',(-5.1,3.1))); o['mat']=stand(shot.get('witness',True)); o['jury']=jury(False); cones(); o['rack']=rack(**shot['rack']) if 'rack' in shot else None; o['lamp']=lamp(); light(); return o
