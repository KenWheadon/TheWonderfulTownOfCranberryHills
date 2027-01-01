"""TRACKSUIT SUITS, a commercial: the shop, its stolen gummy bears, and three who are not from the same studio. Tracksuit Crab (crab.py) and Dry Eye Eel (dryeel.py) come from the avatar films; Shrimp Detective is his usual head on a body in a tracksuit.
A shot gives crab=f(t)->Crab.pose arguments, eel=f(t,E)->(put, hands, done arguments), shr=f(t)->dict. They move their own meshes, so everything happens in Live.tick."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, people as Q, noir as N, shrimp as S, food as FD, noon as NN, spag, lips, dryeel, v3
from base import box, lathe, mesh, tube, empty
from people import mat, prim, link, fabric
from motion import smooth
from v3 import words, under, M_, FAT, INTER, book, view
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); D2=math.radians
SETS=('track',); MAKE={}; EXPO=dict(track=.25)
POD=(-2.35,-1.62,-.89); PY=1.62; PZ=.16; YB=2.5; XW=3.1; HOLE=(XW,.95,.98)
NAVY=(.010,.030,.14)
COLS=dict(red=(.30,.004,.007),blue=(.012,.055,.42),green=(.012,.17,.045),purple=(.11,.012,.24),orange=(.62,.12,.008),pink=(.62,.055,.22),teal=(.006,.19,.20),yellow=(.66,.38,.01),beige=(.40,.27,.145),black=(.012,.012,.014),grey=(.20,.20,.21))
E_=None; _suit={}
def eelmod(): return dryeel.M['eel']
def suit(c):
    """the eel's own tracksuit cloth in another colour"""
    if c in _suit:
        try: _suit[c].name; return _suit[c]
        except ReferenceError: pass
    col=COLS[c]; m=eelmod().suitmat('suit_'+c)
    for n in m.node_tree.nodes:
        if n.type=='MIX':
            for i in(6,7):
                v=tuple(round(x,3) for x in n.inputs[i].default_value[:3])
                if v==(.30,.004,.007): n.inputs[i].default_value=(*col,1)
                if v==(.17,.003,.005): n.inputs[i].default_value=(*[x*.55 for x in col],1)
    _suit[c]=m; return m
class Stub:
    def __init__(s,h): s.all=[]
def body(c,skin=None):
    """somebody in a tracksuit, without a head"""
    e=eelmod(); k=e.EelHead; e.EelHead=Stub
    try: b=e.Eel()
    finally: e.EelHead=k
    m=suit(c)
    for n,o in b.objs.items():
        if n.startswith('toigo'): o.data.materials.clear(); o.data.materials.append(m)
        elif 'body' in o.name and skin: o.data.materials.clear(); o.data.materials.append(skin)
    b.col.data.materials.clear(); b.col.data.materials.append(m); b.ap=lambda:b.apply(); return b
def frozen(obs,name):
    """objects as they are now -> one mesh"""
    view(); dg=bpy.context.evaluated_depsgraph_get(); P=[];F=[];mi=[];ms=[];T=[]; n=0
    for o in obs:
        for m in o.modifiers:
            if m.type=='SUBSURF': m.levels=min(1,m.render_levels)
        dg.update(); q=o.evaluated_get(dg); me=q.to_mesh(); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); M=np.array(q.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; P.append(v); at=me.attributes.get('trim'); t=np.zeros(len(v)*3)
        if at: at.data.foreach_get('vector',t)
        T.append(t.reshape(-1,3)); mt=o.data.materials[0] if len(o.data.materials) else None
        if mt not in ms: ms.append(mt)
        for p in me.polygons: F.append([i+n for i in p.vertices]); mi.append(ms.index(mt))
        n+=len(v); q.to_mesh_clear()
    me=bpy.data.meshes.new(name); me.from_pydata(np.concatenate(P).tolist(),[],F); [me.materials.append(m) for m in ms if m]; me.polygons.foreach_set('material_index',mi); me.shade_smooth(); a=me.attributes.new('trim','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.concatenate(T).astype(np.float32).ravel()); return me
def kill(b):
    for o in list(b.objs.values())+b.xt+[b.arm]: bpy.data.objects.remove(o)
def new(n,me,M=None,m=None):
    o=link(bpy.data.objects.new(n,me))
    if M is not None: o.matrix_world=M
    if m: o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m
    return o
# ------------------------------------------------------------------ things
GU=None
def gum():
    global GU
    GU=dryeel.gummies(.045); return GU
def glass():
    m=bpy.data.materials.get('JarGlass')
    if m: return m
    m=bpy.data.materials.new('JarGlass'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); x=t.nodes.new('ShaderNodeMixShader'); a=t.nodes.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value=(.93,.97,.96,1); g=t.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.04; w=t.nodes.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.25; L=t.links.new; L(w.outputs['Facing'],x.inputs[0]); L(a.outputs[0],x.inputs[1]); L(g.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
JR,JH=.135,.33; _fill={}
def fill(level,size=.058):
    """bears in a jar, up to a height, as one mesh"""
    k=round(level,2)
    if k in _fill: return _fill[k]
    r=random.Random(7); O=[]; z=.01; C=('red','orange','yellow','green','clear')
    while z<JH*.92*level:
        for ring,n in((0,1),(.055,6),(.100,11)):
            for i in range(n):
                a=2*pi*i/n+z*40; o=GU.bear(r.choice(C),size*r.uniform(.9,1.1)); o.matrix_world=Tr((ring*cos(a)+r.uniform(-.008,.008),ring*sin(a)+r.uniform(-.008,.008),z+.022))@R_(r.uniform(0,6.3),'Z')@R_(r.uniform(-1.5,1.5),'X')@Matrix.Scale(o.scale[0],4)@Tr((0,0,-.45)); O.append(o)
        z+=.040
    me=join(O); _fill[k]=me; return me
def join(O):
    view(); P=[];F=[];mi=[];ms=[]; n=0
    for o in O:
        me=o.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); M=np.array(o.matrix_basis); P.append(v.reshape(-1,3)@M[:3,:3].T+M[:3,3]); m=o.material_slots[0].material
        if m not in ms: ms.append(m)
        q=np.empty(len(me.polygons)*4,int)
        for p in me.polygons: F.append([i+n for i in p.vertices]); mi.append(ms.index(m))
        n+=len(me.vertices); bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('fill'); me.from_pydata(np.concatenate(P).tolist(),[],F); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.shade_smooth(); return me
def jar(level=1.,lid=True,label=True):
    """a fat glass jar from next door. The label faces -Y"""
    e=empty('jar'); e.rotation_mode='QUATERNION'; g=under(lathe([(.0,.004),(JR*.9,.0),(JR,.02),(JR,JH*.80),(JR*.80,JH*.95),(JR*.80,JH)],glass(),40,'glass'),e)
    if level>0: o=new('bears',fill(level)); under(o,e)
    pk=M_('LidPink',(.85,.13,.33),.35,Coat_Weight=.5)
    if lid: under(lathe([(0,JH+.045),(JR*.84,JH+.045),(JR*.88,JH+.035),(JR*.88,JH-.012),(0,JH-.012)],pk,40,'lid'),e)
    else: under(tube([(JR*.80*cos(a),JR*.80*sin(a),JH) for a in np.linspace(0,2*pi,41)],.007,pk,8,'rim'),e)
    if label:
        P=[];n=14; a0=.80
        for z in(.075,.205): P+=[((JR+.002)*sin(-a0+2*a0*i/n),-(JR+.002)*cos(-a0+2*a0*i/n),z) for i in range(n+1)]
        under(mesh('label',P,[(i,i+1,n+2+i,n+1+i) for i in range(n)],M_('LabelP',(.93,.90,.84),.7)),e); ink=M_('LabelI',(.70,.03,.16),.6)
        for s,z,h in(('GUMMY BEAR',.150,.030),('EMPORIUM',.108,.034)): 
            o=words(s,(0,0,0),h,ink); view(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); M=o.matrix_world.copy(); bpy.data.objects.remove(o); w=new('ltext',me); me.transform(M)
            for v in me.vertices: a=v.co.x/(JR+.004); v.co=V(((JR+.0035)*sin(a),-(JR+.0035)*cos(a),v.co.z+z))
            under(w,e)
    return e
HANG={}
def rackmesh():
    """one tracksuit on a hanger: top and trousers, arms down, flat"""
    b=body('grey'); b.put(0,0,0); 
    for k,g in(('l',1),('r',-1)): b.reach(k,(.235*g,-.0,b.pz-.02),pole=(g,.9,0),hand=(0,-.1,-1))
    b.ap(); view(); L=[o for n,o in b.objs.items() if n.startswith('toigo')]+[b.col]; me=frozen(L,'hung'); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); v[:,2]-=v[:,2].max(); v[:,1]=(v[:,1]-v[:,1].mean())*.50; me.vertices.foreach_set('co',v.ravel()); me.update(); kill(b); HANG['m']=me; return me
def hanger(M):
    st=M_('Chrome',(.75,.75,.78),.18,1.); o=tube([(.17,0,-.075),(0,0,.0),(-.17,0,-.075)],.006,st,8,'hanger'); h=tube([(0,0,0),(0,0,.045),(.018,0,.062),(.0,0,.080),(-.016,0,.066)],.0035,st,6,'hook'); o.matrix_world=M; h.matrix_world=M
def rail(x0,x1,y,z,cols,gap=.17,turn=78,seed=1,legs=True):
    st=M_('Chrome',(.75,.75,.78),.18,1.); tube([(x0,y,z),(x1,y,z)],.016,st,12,'rail'); r=random.Random(seed)
    if legs: [tube([(x,y,z),(x,y,0)],.016,st,12,'leg') for x in(x0,x1)]
    x=x0+.12; i=0
    while x<x1-.08:
        M=Tr((x,y,z-.075))@R_(D2(turn+r.uniform(-7,7)),'Z'); new('hungo',HANG['m'],M,suit(cols[i%len(cols)])); hanger(M); x+=gap; i+=1
def mannequin(x,c,yaw):
    wh=M_('Mann',(.72,.70,.66),.32,Coat_Weight=.3); b=body(c,wh); b.put(x,PY,yaw,z=-b.floor+PZ)
    for k,g in(('l',1),('r',-1)): b.reach(k,(.33*g,-.10,b.pz+.02),pole=(g,.9,0),hand=(.15*g,-.5,-1)); b.curl(k,12)
    b.ap(); view(); n=b.arm.matrix_world@b.head['neck_01']; o=prim('sph',n+V((0,-.02,.20)),(.155,.195,.245),wh,seg=32); prim('cyl',n+V((0,0,.03)),(.095,.095,.16),wh); return b
def hole():
    """the way into the shop next door"""
    x,y,z=HOLE; r=random.Random(4); P=[]; n=34
    for i in range(n): a=2*pi*i/n; q=.45+r.uniform(-.055,.05); P.append((x-.012,y+q*cos(a),max(.02,z+q*sin(a)*1.05)))
    m=bpy.data.materials.new('NextDoor'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.02,.02,.02,1); p.inputs['Emission Color'].default_value=(.95,.42,.60,1); p.inputs['Emission Strength'].default_value=.35; mesh('hole',P,[tuple(range(n))[::-1]],m,False)
    dk=M_('ShelfH',(.30,.10,.16),.7)
    for z_ in(.72,1.14): box((x-.035,y-.44,z_-.03),(x-.015,y+.44,z_),dk,'shelf')
    for z_,ys in((.72,(-.24,.06,.33)),(1.14,(-.16,.15))):
        for q in ys: o=jar(.9,True,False); o.matrix_world=Tr((x-.030,y+q,z_))@Matrix.Diagonal((.10,.85,.85,1))
    br=M_('BrickH',(.42,.13,.07),.9); mo=M_('MortarH',(.55,.52,.48),.95)
    for i in range(30): a=2*pi*i/30+r.uniform(-.06,.06); q=.47+r.uniform(-.02,.05); o=prim('box',V((x-.03,y+q*cos(a),max(.05,z+q*sin(a)*1.05))),(.09,r.uniform(.07,.15),.065),br if i%3 else mo,(r.uniform(-.5,.5),0,r.uniform(-.3,.3)),.006)
    for i in range(16): prim('box',V((x-r.uniform(.12,.75),y+r.uniform(-.55,.6),.03)),(r.uniform(.04,.13),r.uniform(.04,.10),.055),br if i%3 else mo,(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,3)),.006)
JARS=[(2.60,1.62,0),(2.28,1.72,0),(2.44,1.66,JH+.045),(2.72,.40,0),(2.66,.10,0),(2.68,.26,JH+.045),(1.95,1.80,0),(2.12,1.76,JH+.045),(2.28,1.70,2*JH+.09)]
def shop(W):
    base.stage((768,432),6); N.night((.55,.62,.75),.16); dryeel.load(); _suit.clear(); _fill.clear(); gum(); rackmesh()
    wl=mat('WallT',(.72,.73,.74),.8); nv=mat('NavyT',NAVY,.6); fl=mat('FloorT',(.33,.20,.10),.28,Coat_Weight=.4); wh=mat('WhiteT',(.85,.85,.84),.5); ye=M_('SignY',(1.,.62,.02),.35)
    box((-XW,-6,-.05),(XW,YB,0),fl,'floor'); box((-XW,YB,0),(XW,YB+.1,3.3),wl,'wall'); box((-XW,-6,3.2),(XW,YB,3.3),wh,'ceil'); [box((sx*XW-.05*(1-sx)-.0,-6,0),(sx*XW+.05*(1+sx),YB,3.3),wl,'side') for sx in(-1,1)]
    for i in range(1,26): box((-XW,-6+i*.34,.0),(XW,-6+i*.34+.004,.0015),mat('Seam',(.12,.07,.03),.6),'seam')
    for z in(.95,1.03,1.11): box((-XW,YB-.006,z),(XW,YB,z+.045),nv,'stripe'); [box((sx*(XW-.005)-.003,-6,z),(sx*(XW-.005)+.003,YB,z+.045),nv,'stripe') for sx in(-1,1)]
    box((-1.75,YB-.09,2.20),(1.75,YB-.02,2.98),nv,'sign',.01); words('TRACKSUIT',(0,YB-.10,2.78-.08),.36,wh,depth=.02); words('SUITS',(0,YB-.10,2.34),.36,ye,depth=.02)
    for z in(2.235,2.945): box((-1.70,YB-.10,z-.012),(1.70,YB-.088,z+.012),ye,'trim')
    A=['red','blue','green','orange','purple','teal','yellow','black','pink','grey']; rail(-.45,1.75,2.20,1.72,A,.155,80,2); rail(-3.0,-.55,2.25,1.72,A[::-1],.165,80,3)
    if W.get('siderack',1):
        st=M_('Chrome',(.75,.75,.78),.18,1.); tube([(-2.75,-2.2,1.72),(-2.75,.75,1.72)],.016,st,12,'rail'); r=random.Random(8)
        for i in range(17): M=Tr((-2.75,-2.1+i*.165,1.645))@R_(D2(8+r.uniform(-7,7)),'Z'); new('hungo',HANG['m'],M,suit(A[(i*3)%10])); hanger(M)
        tube([(-2.75,-2.2,1.72),(-2.75,-2.2,0)],.016,st,12,'leg')
    box((-2.80,PY-.38,0),(-.44,PY+.38,PZ),wh,'podium',.01); mannequin(POD[0],'green',12); mannequin(POD[2],'purple',-8)
    hole()
    for i,(x,y,z) in enumerate(JARS[:W.get('jars',9)]): jar(1. if i%4 else .65).matrix_world=Tr((x,y,z))@R_(-.35+.25*(i%3),'Z')
    G.area((-1.2,-3.0,3.0),(-.3,.6,1.0),1.6,135,(1,.95,.88)); G.area((2.2,-2.2,2.6),(.6,.6,1.0),1.2,60,(1,.86,.74)); G.area((0,1.2,3.1),(0,2.4,1.6),1.8,60,(.90,.95,1.)); G.area((-1.6,.2,3.1),(-1.6,1.6,1.0),.8,36,(1,1,1))
def dream(W):
    base.stage((768,432),8); N.night((0,0,0),0); dryeel.load(); g=dryeel.gummies(.022); o=g.bear('green',1.); m=o.material_slots[0].material; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value=.45; p.inputs['Subsurface Scale'].default_value=.2; p.inputs['Base Color'].default_value=(.06,.52,.012,1); p.inputs['Emission Strength'].default_value=.03; p.inputs['Subsurface Weight'].default_value=.35
    w=mat('Back',(.012,.035,.008),1.); box((-9,5,-6),(9,5.1,6),w,'back'); G.area((-2.4,-3.4,2.6),(0,0,0),1.4,150,(1,.95,.80)); G.area((1.6,3.2,1.8),(0,0,0),1.2,600,(.75,1,.35)); G.area((2.5,-4,-.6),(0,0,0),2,25,(.8,1,.7)); return o
# ------------------------------------------------------------------ Shrimp Detective in a tracksuit
class Shr:
    def __init__(s):
        h=s.h=S.shrimp(); skin=h.parts['body'].data.materials[0]; s.b=body('beige'); sk=M_('HandS',(.62,.33,.22),.55,Subsurface_Weight=.1,Subsurface_Scale=.006)
        for n,o in s.b.objs.items():
            if 'body' in o.name: o.data.materials.clear(); o.data.materials.append(sk)
        s.keep=[]
        for k,o in h.parts.items():
            if k in('head','legs','feelers','fedora') or k[:3] in('eye','lid'): s.keep.append(o)
            else: o.hide_render=True; o.hide_viewport=True
        s.g=S.revolver(); s.star=N.star(); s.g.rotation_mode=s.star.rotation_mode='QUATERNION'
    def tick(s,t,at,yaw=0,z=0,gun=0.,to=(0,0,1),kick=0.,turn=0.,nod=0.,star=False,face={},left=None,tail=None,**k):
        b=s.b; b.put(*at,yaw,z=-b.floor+z); R=Matrix.Rotation(D2(yaw),3,'Z'); W=Tr((*at,z)); sh=V((*at,z))+R@V((-.17,-.02,1.40)); b.reach('l',(.33,-.10,b.pz+.02),pole=(1,.9,0),hand=(.15,-.5,-1)); b.curl('l',14)
        rest=V((*at,z))+R@V((-.33,-.10,b.pz-b.floor-.06)); d=(V(to)-sh).normalized(); O=rest.lerp(sh+d*(.60-.05*kick)+V((0,0,.05*kick)),gun)
        if gun>.001:
            dr=(V((0,-.25,-1)).lerp(d+V((0,0,.35*kick)),gun)).normalized(); b.hand('r',O-dr*.07,d=tuple(dr),curl=52,thumb=18,pole=(-1,.1,-.9)); b.ap(); view(); gp=b.arm.matrix_world@((b.pos('hand_r')+b.pos('middle_01_r'))/2)+dr*.035; x=dr.cross(V((0,0,1))).normalized(); up=x.cross(dr); M=Matrix((-x,-dr,up)).transposed(); G_=Tr(gp-up*.012)@M.to_4x4(); s.g.matrix_world=G_; s.g.hide_render=False; s.mz=G_@S.MUZZLE
            s.star.matrix_world=Tr(s.mz)@M.to_4x4()@R_(t*30,'Y'); s.star.hide_render=not star; [setattr(c,'hide_render',not star) for c in s.star.children_recursive]
        else:
            b.reach('r',(-.33,-.10,b.pz+.02),pole=(-1,.9,0),hand=(-.15,-.5,-1)); b.curl('r',14); b.ap(); s.g.hide_render=True; s.star.hide_render=True; [setattr(c,'hide_render',True) for c in s.star.children_recursive]; view()
        nk=b.arm.matrix_world@b.pos('neck_01'); s.h.rig.matrix_world=Tr(nk+V((0,0,-.012)))@R_(D2(yaw+turn),'Z')@R_(D2(nod),'X')@Tr(-s.h.eo)
        for o in s.h.parts.values():
            if o.data.shape_keys:
                for kb in o.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=face.get(kb.name,0)
# ------------------------------------------------------------------ the zip that closes over the lens
class Zip:
    def __init__(s,cam_at,look,t0,t1,c='orange'):
        s.t0,s.t1=t0,t1; f=(V(look)-V(cam_at)).normalized(); s.M=Tr(V(cam_at)+f*.42)@f.to_track_quat('Y','Z').to_matrix().to_4x4(); s.n=60; s.m=14; s.H=.80; m=fabric('ZipCloth',COLS[c],.7,260,.5); wh=M_('ZipW',(.86,.85,.82),.7); ch=M_('Chrome',(.75,.75,.78),.18,1.); s.o=[]; s.st=[]
        for sx in(-1,1):
            F=[(i*s.m+j,i*s.m+j+1,(i+1)*s.m+j+1,(i+1)*s.m+j) for i in range(s.n-1) for j in range(s.m-1)]; o=mesh('zipc',[(0,0,0)]*(s.n*s.m),F,m); o.data.materials.append(wh); o.data.polygons.foreach_set('material_index',[1 if (k%(s.m-1)) in(5,7) else 0 for k in range(len(F))]); o.matrix_world=s.M; t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.006; s.o.append((sx,o))
        k=mesh('tooth',[(x,y,z) for x in(-.0085,.0085) for y in(-.005,.005) for z in(-.0032,.0032)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ch,False); s.T=[]
        for sx in(-1,1):
            for i in range(76): o=new('tooth',k.data); s.T.append((sx,i,o))
        k.hide_render=True; s.sl=[prim('box',V((0,0,0)),(.030,.020,.038),ch,bevel=.006),prim('box',V((0,0,0)),(.016,.006,.085),ch,bevel=.003)]
    def w(s,z,zc): u=max(0,z-zc); return .34*(1-math.exp(-u*2.6))
    def tick(s,t):
        u=smooth((t-s.t0)/(s.t1-s.t0))**1.15; zc=-.42+.70*u; on=t>=s.t0-.02; s.zc=zc
        for sx,o in s.o:
            P=[]
            for i in range(s.n):
                z=-s.H/2+s.H*i/(s.n-1); a=s.w(z,zc)
                for j in range(s.m): q=j/(s.m-1); x=a+.012+q*.62; P.append((sx*x,-.02*sin(min(1,q*9)*pi)-.03*sin(q*11+z*6)*q,z))
            o.data.vertices.foreach_set('co',np.array(P,np.float32).ravel()); o.data.update(); o.hide_render=not on
        for sx,i,o in s.T: z=-s.H/2+s.H*(i+.5*(sx>0))/75; a=s.w(z,zc); o.matrix_world=s.M@Tr((sx*(a+(.004 if a<.01 else .007)),-.008,z)); o.hide_render=not on
        s.sl[0].matrix_world=s.M@Tr((0,-.014,zc)); s.sl[1].matrix_world=s.M@Tr((0,-.028,zc-.045)); [setattr(o,'hide_render',not on) for o in s.sl]
# ------------------------------------------------------------------ one tick for everybody
def place(shot,fr,T,key,hide,THING,TICK):
    W=shot.get('world',{})
    if W.get('dream'): THING['dream']=[dream(W)]
    else: shop(W)
    if W.get('book'): book(*W['book'])
def extras(shot,A,fr,T,key,hide,THING,TICK):
    global E_
    W=shot.get('world',{}); vo=[k for k in shot.get('vo',[]) if k[0] in lips.TEXT]; C=E=H=None; shot['anim']=1; hit=shot.get('boom')
    def aa(t,who,f=0.): v,l=lips.mouth(vo,t,who); return max(f,min(1,(v['aa']+.55*v['ee']+.5*v['oo'])*(.55+.6*l))*(1-.8*max(v['mm'],v['ff'])))
    if 'crab' in shot: from crab import Crab; C=Crab('dad')
    if 'eel' in shot: E=dryeel.make(); fa=None
    if 'shr' in shot: H=Shr()
    J=None
    if 'eeljar' in shot: J={k:jar(k,False) for k in sorted({a for a in shot['eeljar'](None)})}
    BR=[]
    if 'stream' in shot:
        r=random.Random(3); BR=[(GU.bear(r.choice(('red','orange','yellow','green','clear')),.058),i/46.,r.uniform(0,6.3),r.uniform(-1,1),r.uniform(-1,1)) for i in range(46)]
    hb=GU.bear('red',shot['gbear'][1]) if 'gbear' in shot else None
    fly=[]
    if 'burst' in shot:
        cs=['red','green','orange','teal','pink','yellow','purple','blue','grey']
        for i in range(shot['burst']): fly.append(new('fly',HANG['m'],None,suit(cs[i%9])))
    zp=Zip(*shot['zip']) if 'zip' in shot else None
    def pc(t): d=dict(shot['crab'](t)); m=d.pop('mouth',0); C.pose(t=t,mouth=min(1,max(m,(.05+.95*aa(t,'c')) if vo else m)),**d)
    def pe(t):
        d=shot['eel'](t,E); k=dict(d); E.put(*k.pop('put'),**k.pop('body',{})); hf=k.pop('hands',None)
        if hf: hf(E)
        else: E.sides()
        m=k.pop('open',0); k.setdefault('head',(0,.27+.004*sin(t*1.9),0)); E.done(t,open=max(m,.80*aa(t,'e')),**k)
    sp=None
    if hit:
        pc(hit['t']); view(); sp=spag.Spag(C.objs,hit['at'],hit['t'],seed=5,**hit.get('k',{})); FD.puff(fr,T,hit['t'],V((*hit['at'],.85)),.75,7,21,(.95,.80,.55),life=.55); cap=Drape(hit['at'],hit.get('k',{}),sp.top())
        mz=V(hit['mz']); FD.flash(fr,T,hit['t'],mz,200)
    for k in shot.get('piles',[]): TICK.append(spag.Spag(None,k['at'],-9,still=True,seed=5,**k.get('k',{}))); Drape(k['at'],k.get('k',{}),TICK[-1].top(),flip=k.get('flip',False)).put(0,1)
    nd=shot.get('noodles'); NO=None
    if nd: NO=Noodles(nd)
    class Live:
        def tick(s,t):
            if 'shr' in shot: d=dict(shot['shr'](t)); d['face']={**{q:x for q,x in lips.mouth(vo,t,'s')[0].items()},**d.get('face',{})}; H.tick(t,**d)
            if C:
                on=not hit or t<hit['t']; [setattr(o,'hide_render',not on) for o in C.objs]
                if on: pc(t)
            if E: pe(t)
            if J:
                lv,M=shot['eeljar'](t,E) if 'eeljar' in shot else (0,None)
                for k,e in J.items(): e.matrix_world=M; [setattr(o,'hide_render',k!=lv) for o in e.children_recursive]
                s.JM=M
            for o,u0,p,a,b in BR:
                q=shot['stream']; u=(t*q['rate']+u0)%1; on=q['t0']<=t-u/q['rate'] and t<q['t1']; o.hide_render=not on
                if on:
                    p0=s.JM@V((.06*a,.06*b,JH*.55)); p1=E.fh.H@V((.02*a,-.20,-.030+.012*b)); p2=E.fh.H@V((0,-.03,-.01)); w=min(1,u/.8); x=p0.lerp(p1,w**1.6)+V((.05*sin(p+t*9)*sin(w*pi),.05*cos(p+t*8)*sin(w*pi),.0)); x=x if u<.8 else p1.lerp(p2,(u-.8)/.2); o.matrix_world=Tr(x)@R_(t*11+p,'X')@R_(p,'Z')@Matrix.Scale(.058,4)@Tr((0,0,-.45))
            if hb: hb.matrix_world=shot['gbear'][0](t,C,E)@Matrix.Scale(shot['gbear'][1],4)@Tr((0,0,-.5))
            for i,o in enumerate(fly):
                x0=-1.35+2.7*(i+.5)/len(fly); u=max(0,t-.06); sx=1 if x0>0 else -1; a=i*2.4; vx,vy,vz=sx*(2.2+.6*sin(a)),-1.3-.5*sin(a*2),2.0+1.1*cos(a*1.7); o.matrix_world=Tr((x0+vx*u,-.72+vy*u,1.66+vz*u-4.9*u*u*.75))@R_(u*5*sin(a*1.3),'Y')@R_(u*6*cos(a),'X')@R_(D2(10*sin(a)),'Z')
            if zp: zp.tick(t)
            if sp:
                tl=max(0,t-hit['t']); h=max(0,.35+3.6*tl-4.9*tl*tl); cap.o.hide_render=t<hit['t']; cap.put(h,smooth((tl-.78)/.22))
            if NO: NO.tick(t,E)
            if 'dream' in THING: o=THING['dream'][0]; o.matrix_world=Tr((0,0,-.5+.02*sin(t*2)))@R_(D2(-22+17*t),'Z')
    if sp: TICK.append(sp)
    TICK.append(Live())
class Drape:
    """the crab's empty tracksuit: falls flat and then lies over the heap"""
    def __init__(s,at,k,top,dz=0.,flip=False):
        s.o=new('landed',HANG['m'].copy(),None,suit('blue')); me=s.o.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); z0=v[:,2].min(); L=-z0
        x,y,z=v[:,0],v[:,1],v[:,2]; a=.62; u=x*1.0; w=(z+L*.40); w=np.where(w<0,w*.86,w); X=u*cos(a)+w*sin(a)*-1; Y=u*sin(a)+w*cos(a); s.X=X+.10; s.Y=Y-.10; s.X=-s.X if flip else s.X; s.th=-y*.55; s.at=at; s.top=top+dz; s.R=k.get('R',.7)
    def put(s,z,w):
        r=np.hypot(s.X,s.Y); f=np.clip(r/(s.R*1.22),0,1); g=1-f**2.0; S=.05+s.top*g+.018*np.sin(s.X*23+s.Y*9)*np.sin(s.Y*17); Z=s.top*(1-w)+S*w+s.th; n=1/np.sqrt(1+w*(s.top*pi/(2*s.R)*np.sin(f*pi))**2); q=1-(1-n.mean())*.5*w
        P=np.stack([s.at[0]+s.X*q,s.at[1]+s.Y*q,Z+z],1); s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update()
class Noodles:
    """a few noodles hanging out of the eel's mouth, going in"""
    def __init__(s,k): s.k=k; s.sg=object.__new__(spag.Spag); s.sg.sides=8; s.sg.rad=.0062; s.o=None; r=random.Random(2); s.H=[(r.uniform(-.030,.030),r.uniform(.0,.07),r.uniform(.22,.42),r.uniform(0,6)) for _ in range(11)]
    def tick(s,t,E):
        k=s.k; u=smooth((t-k['t0'])/(k['t1']-k['t0'])); on=t>=k.get('on',-1) and u<.99; P=[]
        for x,y,L,p in s.H:
            m=E.fh.H@V((x,-.245+y,-.022)); Lh=L*(1-u)+.002; P.append([tuple(m+V((.016*sin(j*.55+p+t*(3+18*u*(1-u)*2))*j/20,.012*cos(j*.5+p+t*4)*j/20,-Lh*j/20+.012*(j<2)))) for j in range(21)])
        v,F=s.sg.skin(np.array(P,float))
        if not s.o: me=bpy.data.meshes.new('strand'); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(spag.pasta()); a=me.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(v),.18,np.float32)); s.o=link(bpy.data.objects.new('runner_strand',me))
        s.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=not on
KEEP={}
