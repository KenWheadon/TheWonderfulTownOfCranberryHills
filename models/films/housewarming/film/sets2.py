"""MOOD LIGHTING: the front room, the hotel by night, its lobby, and everything that lights or does not light.  home(), night(), lobby()"""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, goods as GD, gear as G, setpieces as SP
from base import texmat, box, boxes, lathe, mesh, tube
from people import mat, prim, link, fabric
from setpieces import text, curves
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); LIB=HERE+'/lib/'; ART=HERE+'/gen/'
def glb(n,at,turn=0,scale=1): return SP.imported(LIB+n+'.glb',at,turn,scale)[0]
def world(col,k):
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=k
def imgmat(name,path,scale,rough=.8,**k):
    m=mat(name,(1,1,1),rough,**k); t=m.node_tree; g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(path,check_existing=True); n.projection='BOX'; t.links.new(g.outputs['Position'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs[0]); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def paper(p,a,b,c,d_):
    from PIL import Image,ImageDraw
    if os.path.exists(p): return p
    im=Image.new('RGB',(512,512),a); d=ImageDraw.Draw(im)
    for q in range(3):
        for x,y in((128,128),(384,384),(128,640),(640,128),(-128,384),(384,-128)):
            r=(112,84,30)[q]; d.polygon([(x,y-r*1.25),(x+r,y),(x,y+r*1.25),(x-r,y)],fill=(b,a,c)[q],outline=d_,width=5)
    im.save(p); return p
def bolt(P): return P
# ------------------------------------------------------------------ light
def disco(at,power,col=1.,rate=14.,size=6.,name='disco'):
    """hundreds of coloured spots going round the room: a point light with a pattern. at(t) or a place"""
    l=bpy.data.lights.new(name,'POINT'); l.energy=power; l.shadow_soft_size=0.; l.use_nodes=True; l.use_shadow=False; o=link(bpy.data.objects.new(name,l)); o.location=at; t=l.node_tree; N,L=t.nodes,t.links; e=N['Emission']
    c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.vector_type='VECTOR'; L.new(c.outputs['Normal'],mp.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=size; v.inputs['Randomness'].default_value=.75; L.new(mp.outputs[0],v.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.17; r.inputs[2].default_value=.21; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L.new(v.outputs['Distance'],r.inputs[0])
    h=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],h.inputs[0]); k=N.new('ShaderNodeCombineColor'); k.mode='HSV'; L.new(h.outputs[0],k.inputs[0]); k.inputs[1].default_value=.72*col; k.inputs[2].default_value=1; L.new(k.outputs[0],e.inputs[0]); L.new(r.outputs[0],e.inputs[1])
    def bake(fr,T,pos=None,en=None):
        for f in fr:
            mp.inputs['Rotation'].default_value=(.35,0,math.radians(T(f)*rate)); mp.inputs['Rotation'].keyframe_insert('default_value',frame=f)
            if pos: o.location=pos(T(f)); o.keyframe_insert('location',frame=f)
            if en: l.energy=power*en(T(f)); l.keyframe_insert('energy',frame=f)
    return bake
# ------------------------------------------------------------------ the front room
TAB=V((0,.55,.60)); DOOR=(1.72,2.62)      # the table top; the open door in the back wall
def home(candle=0,door=False):
    w=imgmat('HPaper',paper(ART+'paper_g.png',(44,84,74),(52,98,84),(170,140,72),(120,104,58)),1.5); fl=mat('HWood',(.17,.075,.030),.32,Coat_Weight=.25); tr=mat('HTrim',(.30,.15,.065),.40,Coat_Weight=.2); X0,X1,Y0,Y1,H=-3.1,3.1,-4.4,2.2,2.8; D0,D1=DOOR
    box((X0,Y0,-.1),(X1,Y1+3,0),fl); boxes([((X0,y,-.001),(X1,y+.006,.0015)) for y in np.arange(Y0,Y1,.14)],mat('HGap',(.04,.016,.008),.9)); boxes([((X0,Y1,0),(D0,Y1+.14,H)),((D1,Y1,0),(X1,Y1+.14,H)),((D0,Y1,2.12),(D1,Y1+.14,H)),((X0-.14,Y0,0),(X0,Y1,H)),((X1,Y0,0),(X1+.14,Y1,H)),((X0,Y0-.14,0),(X1,Y0,H))],w); box((X0,Y0,H),(X1,Y1,H+.1),mat('HCeil',(.42,.38,.30),.9))
    boxes([((X0,Y1-.03,0),(D0-.10,Y1,.18)),((X0,Y1-.03,.92),(D0-.10,Y1,.98)),((D0-.10,Y1-.04,0),(D0,Y1+.16,2.22)),((D1,Y1-.04,0),(D1+.10,Y1+.16,2.22)),((D0-.10,Y1-.04,2.12),(D1+.10,Y1+.16,2.23)),((X0,Y1-.06,2.62),(X1,Y1,2.72))],tr,'htrim',.006)
    # the door, open into the night
    k=(D1-D0); o=boxes([((0,0,.01),(k-.02,.045,2.10)),((.10,-.008,1.15),(k-.12,.053,1.95)),((.10,-.008,.18),(k-.12,.053,1.0))],mat('HDoor',(.32,.050,.035),.35,Coat_Weight=.4),'hdoor',.008); o.location=(D1,Y1+.12,0) ; o.rotation_euler=(0,0,math.radians(82 if door else 180)); 
    if not door: o.location=(D1-.01,Y1+.09,0)
    prim('sph',V((D0+.07,Y1+.02,1.02)) if not door else V((D1+.02,Y1+.95,1.02)),(.055,.055,.055),mat('Brass',(.80,.50,.16),.22,1.),bevel=0)
    box((X0-6,Y1+3.0,-1),(X1+6,Y1+3.1,5),mat('HOut',(.010,.018,.050),.9,emit=.6)); 
    # window with the moon
    box((-.62,Y1-.02,1.12),(.62,Y1-.01,2.32),mat('HSky',(.030,.060,.18),.5,emit=1.1)); prim('cyl',V((.30,Y1-.03,2.0)),(.20,.20,.01),mat('HMoon',(1,.96,.82),.5,emit=5),(pi/2,0,0),0,40); boxes([((-.70,Y1-.07,1.04),(.70,Y1,1.12)),((-.70,Y1-.07,2.32),(.70,Y1,2.40)),((-.70,Y1-.07,1.1),(-.62,Y1,2.35)),((.62,Y1-.07,1.1),(.70,Y1,2.35)),((-.02,Y1-.05,1.1),(.02,Y1,2.35)),((-.65,Y1-.05,1.70),(.65,Y1,1.74))],tr)
    cu=mat('HCurtain',(.36,.18,.045),.9,Sheen_Weight=.4)
    for a,b in((-1.12,-.60),(.60,1.12)): P=[(a+(b-a)*i/40,Y1-.10+.035*math.sin(i*1.1),z) for z in(.82,2.48) for i in range(41)]; mesh('curtain',P,[(i,i+1,42+i,41+i) for i in range(40)],cu)
    # books he has already read
    r=random.Random(3); I=[((-2.95,1.86,0),(-2.90,2.19,2.2),0),((-1.45,1.86,0),(-1.40,2.19,2.2),0),((-2.95,2.16,0),(-1.40,2.19,2.2),0)]+[((-2.95,1.86,z),(-1.40,2.19,z+.035),0) for z in(.02,.45,.88,1.31,1.74,2.17)]; cols=[mat('Bk%d'%i,c,.6) for i,c in enumerate(((.35,.04,.03),(.03,.10,.24),(.05,.18,.08),(.45,.30,.07),(.20,.05,.17),(.50,.42,.28),(.02,.02,.025)))]
    for z in(.055,.485,.915,1.345,1.775):
        x=-2.88
        while x<-1.52: b=r.uniform(.022,.055); h=r.uniform(.22,.34); I.append(((x,1.90+r.uniform(0,.03),z),(x+b-.003,2.14,z+h),1+r.randrange(7))); x+=b if r.random()>.06 else b+.07
    boxes(I,[tr]+cols,'shelf',.002)
    glb('chair.arm-classic',(-1.02,.62,0),CH[0]); glb('chair.arm-classic',(1.02,.62,0),CH[1]); 
    o=lathe([(.001,.565),(.27,.565),(.285,.578),(.285,.590),(.27,.60),(.001,.60)],tr,48,'top'); o.location=(TAB.x,TAB.y,0); o=lathe([(.19,0),(.19,.02),(.06,.05),(.028,.10),(.024,.30),(.045,.36),(.024,.42),(.05,.565)],tr,28,'leg'); o.location=(TAB.x,TAB.y,0)
    for R,z,c in((1.75,.006,(.24,.035,.035)),(1.60,.009,(.52,.38,.16)),(1.52,.012,(.24,.035,.035))): q=lathe([(R,0),(R,z),(.001,z)],mat('HRug%.2f'%R,c,.95,Sheen_Weight=.3),64,cap=False); q.scale=(1.15,.72,1); q.location=(0,-.1,0)
    glb('plant.floor-02',(2.72,1.35,0),0)
    f=mat('HGilt',(.55,.34,.09),.35,.9); boxes([((1.02-.0,Y1-.05,1.42),(1.52,Y1-.005,2.02))],f,'frame',.012); boxes([((1.07,Y1-.055,1.47),(1.47,Y1-.05,1.97))],mat('HPic',(.75,.70,.58),.6)); flame=text('A CANDLE',(1.27,Y1-.06,1.56),.055,mat('HPicT',(.10,.06,.04),.6),(90,0,0)); boxes([((1.25,Y1-.058,1.64),(1.29,Y1-.055,1.80))],mat('HPicC',(.85,.80,.62),.6)); prim('sph',V((1.27,Y1-.058,1.835)),(.028,.006,.055),mat('HPicF',(.95,.50,.05),.6),bevel=0)
    world((.20,.30,.62),.12 if candle else .42)
    if candle: G.area((-.6,-3.2,2.5),(0,.6,.8),2.2,16,(1,.70,.42))
    else: G.area((-1.6,-3.6,2.6),(0,.6,.9),2.2,150,(.50,.64,1.)); G.area((.2,1.9,2.2),(0,.2,.6),.8,60,(.50,.68,1.))
CH=(198,162)
# ------------------------------------------------------------------ props. The origin is where a hand holds them, or the bottom
def candle(lit=False):
    """in a brass holder with a ring; the wick ends at z=WICK"""
    b=mat('Brass',(.80,.50,.16),.22,1.); w=mat('Wax',(.90,.84,.66),.35,Subsurface_Weight=.4,Subsurface_Scale=.02)
    L=[lathe([(.001,0),(.075,0),(.085,.012),(.088,.022),(.082,.020),(.070,.010),(.024,.010),(.021,.045),(.026,.050),(.018,.050),(.001,.048)],b,40,'holder',cap=False),lathe([(.017,.045),(.0172,.17),(.0165,.200),(.012,.203),(.001,.196)],w,28,'wax',cap=False),prim('cyl',V((0,0,.206)),(.0024,.0024,.020),mat('Wick',(.02,.02,.02),.8),bevel=0,seg=6)]
    t=base.tube([(.085+.022*(1-math.cos(a)),0,.018+.022*math.sin(a)) for a in np.linspace(0,2*pi,20)],.0035,b,8,'ring'); L.append(t)
    for x,z in((.0168,.13),(-.012,.15)): L.append(prim('sph',V((x,-.010,z)),(.008,.008,.05),w,bevel=0,seg=12))
    e=GD.grp(L,'candle'); e.rotation_mode='QUATERNION'; return e
WICK=.214
def book(open_=False):
    """A LOVELY BOOK, 17 x 24 cm. Closed: flat in X (width) and Z (height), front to -Y, middle at the origin. Open: lies back to -Y... the pages face +Y"""
    c=mat('BookC',(.10,.045,.23),.42,Coat_Weight=.25); g=mat('BookG',(.90,.62,.20),.25,.9); p=mat('BookP',(.86,.80,.66),.8); ink=mat('BookI',(.05,.04,.04),.8); w,h=.185,.255; L=[]
    def front(x,rz=0):
        O=[text(s,(0,0,z),sz,g,(90,0,0),.0006) for s,sz,z in(('A',.030,.080),('LOVELY',.036,.045),('BOOK',.036,.008))]+[prim('box',V((0,0,z)),(.12,.002,.003),g,bevel=0) for z in(.103,-.020)]+[prim('sph',V((sx*.011,0,-.058)),(.026,.003,.026),g,bevel=0,seg=20) for sx in(-1,1)]+[mesh('heart',[(-.0225,-.0014,-.064),(.0225,-.0014,-.064),(0,-.0014,-.092)],[(0,1,2)],g,False)]
        return O
    if not open_:
        L=boxes([((-w/2,-.019,-h/2),(w/2,-.015,h/2),0),((-w/2,.015,-h/2),(w/2,.019,h/2),0),((-w/2-.003,-.019,-h/2),(-w/2+.003,.019,h/2),0),((-w/2+.003,-.015,-h/2+.005),(w/2-.005,.015,h/2-.005),1)],[c,p],'bk',.0015); T=front(0); bpy.context.view_layer.update()
        for o in T: o.location.y-=.0205
        e=GD.grp([L]+T,'book')
    else:
        a=.30; e=link(bpy.data.objects.new('book',None)); 
        for s in(-1,1):
            q=link(bpy.data.objects.new('half',None)); q.parent=e; q.rotation_euler=(0,0,s*a); lo,hi=sorted((0,s*w)); o=boxes([((lo,-.019,-h/2),(hi,-.015,h/2),0),((lo+.004*(s<0),-.015,-h/2+.005),(hi-.004*(s>0),-.001,h/2-.005),1)],[c,p],'half',.0012); o.parent=q; LN=[]; rr=random.Random(s+5); 
            for i in range(17): z=h/2-.035-.0115*i; ln=(.135 if rr.random()>.2 else rr.uniform(.05,.12)); LN.append(((s*.022 if s>0 else -.022-.135,-.0008,z),((s*.022 if s>0 else -.157)+ln,-.0003,z+.0036)))
            o=boxes(LN,ink,'lines'); o.parent=q
            if s>0:       # seen from behind, the front cover is on his right
                pass
            else:
                pass
        T=front(0); q=[x for x in e.children][1]      # -X half carries the front: read from -Y
        for o in T: o.parent=q; o.location.x+=w/2; o.location.y=-.0205
    e.rotation_mode='QUATERNION'; return e
def matchbook(open_=0.,name='THE GRAND',big=1.):
    """5 x 5.6 cm, red, with a gold crown. Front to -Y, the origin in the middle of the bottom edge. open_: degrees the cover is folded back"""
    r=mat('MbRed',(.62,.018,.022),.35,Coat_Weight=.3); g=mat('MbGold',(.95,.66,.20),.22,.9); s=mat('MbStrike',(.055,.030,.026),.95); st=mat('MbStick',(.88,.80,.62),.8); hd=mat('MbHead',(.85,.05,.04),.6); w,h=.052,.056; e=link(bpy.data.objects.new('matchbook',None)); c=link(bpy.data.objects.new('cover',None)); c.parent=e; c.location=(0,.004,h); c.rotation_euler=(-math.radians(open_),0,0)
    o=boxes([((-w/2,.003,0),(w/2,.005,h)),((-w/2,-.005,0),(w/2,-.003,.012))],r,'mb',.0004); o.parent=e; o=boxes([((-w/2+.002,-.0056,.003),(w/2-.002,-.005,.0095))],s,'strike'); o.parent=e
    L=[boxes([((-w/2,-.0085,-h+.0105),(w/2,-.0068,.0)),((-w/2,-.0085,-.0015),(w/2,.001,.0))],r,'mbc',.0004)]+[text(a,(0,-.0087,z),q,g,(90,0,0),.0002) for a,q,z in((name,.0086 if len(name)<8 else .0072,-.024),('HOTEL',.0118,-.036))]+[mesh('crown',[(-.010,-.0088,-.016),(.010,-.0088,-.016),(.012,-.0088,-.006),(.005,-.0088,-.011),(0,-.0088,-.004),(-.005,-.0088,-.011),(-.012,-.0088,-.006)],[(0,1,3),(1,2,3),(0,3,5),(3,4,5),(0,5,6)],g,False)]
    for o in L: o.parent=c
    if open_:
        for i in range(10):
            for y in(-.0012,.0012): x=(i-4.5)*.0046; q=boxes([((x-.0016,y-.0009,.004),(x+.0016,y+.0009,.044))],st,'st'); q.parent=e; q=prim('sph',V((x,y,.0455)),(.0042,.0032,.0070),hd,bevel=0,seg=10); q.parent=e
    e.rotation_mode='QUATERNION'; e.scale=(big,)*3; return e
def match():
    """one paper match, 5 cm along +Z, held at the origin"""
    e=link(bpy.data.objects.new('match',None)); o=boxes([((-.0017,-.0009,-.012),(.0017,.0009,.042))],mat('MbStick',(.88,.80,.62),.8),'st'); o.parent=e; o=prim('sph',V((0,0,.043)),(.0048,.0042,.0085),mat('MbBurnt',(.03,.02,.02),.8),bevel=0,seg=10); o.parent=e; e.rotation_mode='QUATERNION'; e.scale=(1.5,)*3; return e
def lighter():
    """a plain gold petrol lighter, lid open; the flame starts at z=.062"""
    b=mat('LtBody',(.72,.52,.20),.20,1.); k=mat('LtIn',(.55,.55,.57),.3,1.); L=[prim('box',V((0,0,.0)),(.040,.016,.060),b,bevel=.003),prim('box',V((0,0,.040)),(.024,.012,.022),k,bevel=.002),prim('box',V((.036,0,.036)),(.022,.016,.040),b,(0,.5,0),.003),prim('cyl',V((-.012,0,.048)),(.012,.012,.008),mat('LtW',(.12,.12,.12),.5,1.),(pi/2,0,0),.001,16)]; e=GD.grp(L,'lighter'); e.rotation_mode='QUATERNION'; e.scale=(1.35,)*3; return e
def torch():
    """a plumber's blowtorch. Held round the bottle, the pipe points along -Y at z=.22"""
    b=mat('ToB',(.02,.16,.52),.25,Coat_Weight=1.); br=mat('Brass',(.80,.50,.16),.22,1.); st=mat('ToS',(.60,.60,.62),.25,1.); k=mat('ToK',(.02,.02,.02),.5); L=[lathe([(.001,-.17),(.040,-.17),(.046,-.155),(.046,.08),(.036,.11),(.016,.125),(.001,.125)],b,36,'bottle'),lathe([(.017,.12),(.017,.15),(.024,.152),(.024,.19),(.001,.195)],br,24,'valve'),prim('cyl',V((.032,0,.165)),(.034,.034,.018),k,(0,pi/2,0),.003,12)]
    L.append(base.tube([(0,0,.18),(0,-.015,.215),(0,-.05,.235),(0,-.12,.24)],.0075,st,12,'pipe')); o=lathe([(.010,0),(.017,.01),(.019,.09),(.015,.09),(.001,.02)],st,24,'nozzle',cap=False); o.location=(0,-.12,.24); o.rotation_euler=(pi/2,0,0); L.append(o)
    t=text('BIG FLAME',(0,-.0472,-.03),.020,mat('ToT',(.95,.80,.15),.5),(90,0,0),.0004); L.append(t); e=GD.grp(L,'torch'); e.rotation_mode='QUATERNION'; return e
def crate():
    """what the snail took: a cardboard box, MATCHBOOKS on every side, not quite closed"""
    c=mat('Card',(.45,.28,.13),.85); k=mat('CardT',(.12,.05,.03),.8); w,d,h=.40,.44,.34; I=[((-w/2,-d/2,0),(w/2,d/2,h))]; L=[boxes(I,c,'crate',.006)]
    for s,rz,x,y in(('MATCHBOOKS',90,w/2+.003,0),('MATCHBOOKS',-90,-w/2-.003,0),('MATCHBOOKS',0,0,-d/2-.003),('MATCHBOOKS',180,0,d/2+.003)): L.append(text(s,(x,y,h*.60),.062 if abs(rz)==90 else .056,k,(90,0,rz),.0006)); L.append(text('ALL OF THEM',(x,y,h*.32),.036,k,(90,0,rz),.0006))
    for s in(-1,1): o=boxes([((0,-d/2,0),(s*w*.52,d/2,.005))],c,'flap'); o.location=(-s*0+(-s)*-w/2,0,h); o.rotation_euler=(0,-s*-2.3 if 0 else s*.55,0); L.append(o)
    e=GD.grp(L,'crate'); r=random.Random(2); tops=[]
    for i in range(16): m=matchbook(0,big=1.2); m.rotation_mode='XYZ'; m.location=(r.uniform(-.12,.12),r.uniform(-.14,.14),h+r.uniform(-.01,.03)); m.rotation_euler=(r.uniform(-1.4,1.4),r.uniform(-.6,.6),r.uniform(0,6)); m.parent=e
    return e
# ------------------------------------------------------------------ THE GRAND HOTEL by night. Fronts at y=3, pavement 0..3
def neon(s,at,size,col,k=7.,rot=(90,0,0)):
    t=text(s,at,size,mat('Neon%.2f%.2f%.2f'%col,col,.4,emit=k),rot,.012); t.data.materials[0].cycles.emission_sampling='NONE'; return t
def night():
    asph=texmat('NAsph','worn_asphalt',3.2,(.42,.44,.50),rough=.16); walk=texmat('NWalk','concrete_pavement_02',2.4,(.62,.62,.66),rough=.30); br=texmat('NBrick','red_brick',2.2,(.75,.66,.62)); st=texmat('NStone','brushed_concrete',3.,(1.9,1.75,1.5),bump=.4); tr=mat('NTrim2',(.045,.05,.055),.35,.5); dk=mat('NGl',(.012,.018,.030),.05,Coat_Weight=1.); lit=mat('NLit',(1,.58,.22),.5,emit=.75); lit.cycles.emission_sampling='NONE'; br_=mat('Brass',(.80,.50,.16),.22,1.); red=mat('NRed',(.36,.012,.018),.85,Sheen_Weight=.3)
    box((-40,-40,-.3),(40,0,-.14),asph); box((-40,-.16,-.3),(40,0,0),st,bevel=.012); box((-40,0,-.3),(40,40,-.002),walk)
    a,b=-3.6,3.6; box((a,3.0,3.5),(b,8,12),st); boxes([((a,3.0,0),(-1.25,3.5,3.5)),((1.25,3.0,0),(b,3.5,3.5)),((-1.25,3.0,2.7),(1.25,3.5,3.5))],st); boxes([((a-.05,2.92,3.5),(b+.05,3.1,3.72)),((a-.05,2.92,6.6),(b+.05,3.1,6.72))],st)
    r=random.Random(8); I=[];J=[];K=[]
    for z in(4.2,7.2,9.7):
        for x in(-2.7,-.9,.9,2.7): (J if r.random()<.45 else I).append(((x-.42,2.97,z),(x+.42,3.02,z+1.6))); K+=[((x-.50,2.93,z-.09),(x+.50,3.05,z)),((x-.02,2.95,z),(x+.02,2.99,z+1.6))]
    boxes(I,dk); boxes(J,lit); boxes(K,st)
    for s in(-1,1): boxes([((s*2.42-.72,2.96,.75),(s*2.42+.72,3.02,2.6))],lit); boxes([((s*2.42+q*.72-.03,2.93,.7),(s*2.42+q*.72+.03,3.03,2.66)) for q in(-1,0,1)]+[((s*2.42-.75,2.93,.68),(s*2.42+.75,3.03,.76)),((s*2.42-.75,2.93,2.6),(s*2.42+.75,3.03,2.68))],tr)
    # the glowing entrance: brass doors, a red carpet, an awning
    box((-1.25,3.6,0),(1.25,3.7,2.7),lit); boxes([((x-.035,3.10,0),(x+.035,3.18,2.7)) for x in(-1.22,-.62,-.02,.02,.62,1.22)]+[((-1.25,3.10,2.62),(1.25,3.18,2.7)),((-1.25,3.10,0),(1.25,3.18,.10))],br_); boxes([((-.95,-.05,0),(.95,3.6,.012))],red); 
    P=[(-1.5,2.98,3.25),(1.5,2.98,3.25),(1.5,1.35,2.85),(-1.5,1.35,2.85),(1.5,1.35,2.55),(-1.5,1.35,2.55),(1.5,2.98,2.55),(-1.5,2.98,2.55)]; mesh('awn',P,[(0,1,2,3),(3,2,4,5),(1,6,4,2),(0,3,5,7)],red,False); text('THE GRAND',(0,1.33,2.70),.20,mat('NGold',(.95,.66,.22),.3,emit=.8),(90,0,0),.004); boxes([((s*1.42-.025,1.40,0),(s*1.42+.025,1.45,2.6)) for s in(-1,1)],br_)
    # the sign
    pink=(1.,.10,.22); box((-1.95,2.66,4.95),(1.95,2.86,6.20),tr,bevel=.03); neon('HOTEL',(0,2.63,5.58),1.02,pink,6.); neon('VACANCY',(2.75,2.80,4.05),.20,(.15,1.,.45),4.); G.area((0,1.2,5.2),(0,0,0),2.2,170,(1,.16,.26))
    for i,(x0,x1,H,nm) in enumerate(((-11,-3.65,8.5,'LIGHTERS'),(3.65,11,9.5,'LAMPS'),(-20,-11.05,10,'HAY'),(11.05,20,8,'HATS'))):
        box((x0,3.05,0),(x1,8,H),br); boxes([((x,3.0,z),(x+.9,3.06,z+1.5)) for x in np.arange(x0+.8,x1-1.2,1.7) for z in(4.2,6.6) if z+1.6<H],dk); box((x0+.5,3.0,.5),(x1-.5,3.06,2.7),dk); GD.sign([(nm,.40,0,(.75,.70,.55))],((x0+x1)/2,2.98,3.25),min(5,x1-x0-1),.62,(.05,.06,.09))
    for x in(-5.2,5.2):
        o=lathe([(.10,0),(.10,.25),(.045,.35),(.04,3.3),(.06,3.35)],tr,20,'lp'); o.location=(x,.5,0); prim('sph',V((x,.5,3.52)),(.34,.34,.34),mat('NLamp',(1,.72,.40),.4,emit=9.),bevel=0); l=bpy.data.lights.new('lp','POINT'); l.energy=170; l.color=(1,.62,.32); l.shadow_soft_size=.18; q=link(bpy.data.objects.new('lp',l)); q.location=(x,.25,3.3); q.visible_glossy=False
    G.area((0,3.05,2.2),(0,-1,.6),1.8,120,(1,.62,.30)); world((.10,.17,.42),.22); G.area((-3,-6,5),(0,0,1.2),3.,150,(.45,.58,1.))
# ------------------------------------------------------------------ the lobby. The desk runs along X, its front at y=0; the clerk stands at y=.75
DZ=1.08; BOWL=V((-.46,.20,DZ))
def lobby(bowl=True,n=60,back=False):
    fl=mat('LFloor',(.62,.56,.46),.10,Coat_Weight=.4); f2=mat('LFloor2',(.045,.035,.032),.10,Coat_Weight=.4); wd=mat('LWood',(.21,.080,.030),.30,Coat_Weight=.4); w2=mat('LWood2',(.12,.045,.018),.30,Coat_Weight=.4); br=mat('Brass',(.80,.50,.16),.22,1.); wl=imgmat('LPaper',paper(ART+'paper_r.png',(84,40,38),(94,48,44),(150,116,70),(120,82,52)),2.1)
    boxes([((x*.6,y*.6,-.05),(x*.6+.6,y*.6+.6,0),(x+y)%2) for x in range(-9,9) for y in range(-10,5)],[fl,f2]); box((-5.4,2.2,0),(5.4,2.3,3.6),wl); box((-5.5,-6,0),(-5.4,2.3,3.6),wl); box((5.4,-6,0),(5.5,2.3,3.6),wl); box((-5.4,-6.1,3.5),(5.4,2.3,3.6),mat('LCeil',(.55,.48,.36),.9)); box((-5.4,-4.6,0),(5.4,-4.5,3.6),wl) if back else None; boxes([((x*.86-.40,-4.5,0),(x*.86+.40,-4.44,2.35)) for x in(-.5,.5)],br,'dfr',.01) if back else None; boxes([((x*.86-.32,-4.44,.25),(x*.86+.32,-4.42,2.25)) for x in(-.5,.5)],mat('LNight',(.01,.02,.07),.1,emit=.5),'dgl') if back else None; box((-5.4,2.12,0),(5.4,2.2,1.05),w2)
    # the desk
    box((-1.75,0,0),(1.75,.10,DZ-.05),wd,bevel=.01); boxes([((x-.34,-.018,.16),(x+.34,.0,DZ-.17)) for x in(-1.30,-.43,.43,1.30)],w2,'pan',.012); box((-1.85,-.09,DZ-.05),(1.85,.52,DZ),mat('LTop',(.055,.045,.042),.08,Coat_Weight=1.),bevel=.008); boxes([((-1.78,-.03,0),(1.78,.0,.10)),((-1.78,-.035,DZ-.10),(1.78,.0,DZ-.05))],br)
    # keys, each on its hook. Nobody is staying here
    box((-1.6,2.02,1.20),(1.6,2.12,2.55),w2,bevel=.01); I=[]; T=[]
    for i in range(10):
        for j in range(4): x=-1.42+i*.315; z=2.32-.32*j; I.append(((x-.13,1.985,z-.14),(x+.13,2.02,z+.14))); 
    boxes(I,wd,'cub',.006); K=[]
    for i in range(10):
        for j in range(4):
            x=-1.42+i*.315; z=2.32-.32*j; K+=[prim('cyl',V((x,1.965,z+.07)),(.012,.012,.05),br,(pi/2,0,0),0,8)]
            if (i,j)!=(6,2): K+=[prim('box',V((x,1.950,z-.015)),(.012,.006,.075),br,bevel=.001),prim('box',V((x,1.945,z-.075)),(.045,.012,.065),mat('LTag',(.62,.05,.05),.4),bevel=.004)]
    GD.grp(K,'keys'); text('RECEPTION',(0,2.0,2.80),.20,mat('LGold',(.95,.66,.22),.25,.9),(90,0,0),.01)
    # a lamp with a green shade, a bell, the guest book
    o=lathe([(.085,0),(.085,.015),(.02,.03),(.012,.05),(.012,.36)],br,28,'lb'); o.location=(1.12,.22,DZ); gs=mat('LShade',(.02,.30,.12),.2,emit=.35,Coat_Weight=1.); o=lathe([(.045,.40),(.075,.385),(.15,.30),(.155,.29),(.145,.295),(.07,.375)],gs,36,'ls',cap=False); o.location=(1.12,.22,DZ); l=bpy.data.lights.new('dl','POINT'); l.energy=14; l.color=(1,.72,.42); l.shadow_soft_size=.05; q=link(bpy.data.objects.new('dl',l)); q.location=(1.12,.20,DZ+.27)
    o=lathe([(.055,0),(.058,.008),(.052,.012),(.050,.020),(.040,.040),(.018,.050),(.006,.052),(.006,.062),(.001,.064)],br,36,'bell'); o.location=(.52,.08,DZ); box((-.12,.10,DZ),(.24,.36,DZ+.025),mat('LBook',(.80,.74,.60),.7),bevel=.004)
    if bowl:
        gl=mat('LBowl',(.80,.90,.95),.04,Coat_Weight=1.,Alpha=.22); o=lathe([(.07,0),(.075,.008),(.11,.03),(.165,.10),(.175,.145),(.170,.146),(.158,.10),(.10,.036),(.001,.02)],gl,48,'bowl',cap=False); o.location=BOWL; r=random.Random(6)
        for i in range(n): a=r.uniform(0,6.28); u=i/n; R=math.sqrt(r.random())*(.055+.085*min(1,u*1.6)); m=matchbook(0,big=1.); m.rotation_mode='XYZ'; m.location=BOWL+V((R*math.cos(a),R*math.sin(a),.028+.115*u)); m.rotation_euler=(r.uniform(-1.5,.2),r.uniform(-.8,.8),r.uniform(-1.2,1.2))
        for x,z,ry,rz in((-.05,.150,.25,.2),(.055,.158,-.2,-.25),(.0,.182,.06,.05)): m=matchbook(0,big=1.35); m.rotation_mode='XYZ'; m.location=BOWL+V((x,-.05,z-.012)); m.rotation_euler=(-.35,ry,rz)
        GD.sign([('MATCHBOOKS',.030,.008,(.10,.05,.03)),('for guests',.020,-.022,(.25,.12,.06))],(BOWL.x+.02,-.02,DZ+.045),.25,.085,(.88,.80,.60),0,th=.006); l=bpy.data.lights.new('halo','SPOT'); l.energy=60; l.color=(1,.82,.50); l.spot_size=.42; l.spot_blend=.8; l.shadow_soft_size=.08; q=link(bpy.data.objects.new('halo',l)); q.location=BOWL+V((0,-.6,2.0)); q.rotation_euler=(BOWL+V((0,0,.1))-q.location).to_track_quat('-Z','Y').to_euler()
    for x in(-4.3,4.3): glb('plant.floor-tall',(x,1.55,0),0)
    # the way out is behind the camera; it throws a warm patch on the floor
    G.area((0,-3.4,3.3),(0,.4,1.),2.6,170,(1,.80,.56)); G.area((-3,.6,3.3),(-2.,1.6,1.),1.6,60,(1,.72,.42)); G.area((3,.6,3.3),(2.,1.6,1.),1.6,60,(1,.72,.42)); G.area((0,1.0,3.3),(0,1.9,1.8),1.6,55,(1,.76,.46)); world((.5,.35,.2),.12)
def phone():
    """the receiver of an old black telephone: held in the middle, the mouthpiece towards -Z"""
    k=mat('PhoneC',(.72,.62,.44),.18,Coat_Weight=1.); L=[base.tube([(0,.018*math.cos(z*22)-.018,z) for z in np.linspace(-.075,.075,14)],.011,k,14,'grip')]
    for s in(-1,1): o=lathe([(.014,.0),(.027,.010),(.029,.024),(.024,.028),(.001,.026)],k,28,'cup'); o.location=(0,-.022,s*.082); o.rotation_euler=(pi/2,0,0); L.append(o)
    e=GD.grp(L,'phone'); e.rotation_mode='QUATERNION'; return e
def key_():
    b=mat('Brass',(.80,.50,.16),.22,1.); L=[prim('box',V((0,0,-.045)),(.010,.005,.085),b,bevel=.001),prim('box',V((.010,0,-.075)),(.018,.004,.018),b,bevel=.001),prim('cyl',V((0,0,.008)),(.034,.034,.006),b,(pi/2,0,0),.001,20),prim('box',V((0,-.004,-.135)),(.045,.008,.075),mat('KTag',(.62,.05,.05),.4),bevel=.004),text('12',(0,-.0085,-.135),.030,mat('KTx',(.95,.85,.6),.5),(90,0,0),.0003)]; e=GD.grp(L,'key'); e.rotation_mode='QUATERNION'; e.scale=(1.2,)*3; return e
def clerk():
    """the calmest person in the room: navy uniform, gold buttons, a pillbox cap"""
    import uniform as U, people as Q
    CS='outfit_male_casualsuit01'; h=U.man('caucasian',.45,'average','skin_middleage_caucasian_female.jpg','hair_rehmanpolanski_hair_bun_brown',CS,(.020,.035,.10),'eyes_grey.png','eyebrows_eyebrow003',{'head/head-oval':.5,'nose/nose-scale-vert-incr':.4,'neck/neck-scale-vert-incr':.5},{'eye-left-slit':.35,'eye-right-slit':.35,'mouth-corner-puller':.05},fem=True)
    sk=h.sk; z=sk['top']-.030; c=V((0,sk['y']-.004,z)); red=fabric('PillR',(.45,.020,.030),.85,500,.2); g=mat('BadgeGold',(.95,.66,.20),.22,1.); T=Matrix.Rotation(math.radians(-8),4,'X'); L=[]
    for prof,m in(([(.080,-.004),(.081,.050),(.076,.056),(.001,.058)],red),([(.0825,.0),(.0825,.012)],g),([(.0825,.040),(.0825,.045)],g)): o=lathe(prof,m,48,'pill',cap=False); o.matrix_world=Matrix.Translation(c)@T; L.append(o)
    bpy.context.view_layer.update(); h.rigid('Head',L,'pillbox')
    B=h.rig.data.bones; G_=h.garments[CS][0]; L=[]; s2=B['Spine2'].head_local.z
    for i in range(5):
        for sx in(-1,1): zz=s2+.12-.065*i; x=sx*(.060-.006*i); q=G_[(np.abs(G_[:,2]-zz)<.025)&(np.abs(G_[:,0]-x)<.025)]; L.append(prim('sph',V((x,float(q[:,1].min())-.004,zz)),(.017,.009,.017),g,bevel=0,seg=14))
    h.rigid('Spine2',L,'buttons'); return h
