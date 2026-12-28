"""The dry meadow: a bathtub, a pipe, a standpipe with a gauge, and the well. Everything lies along X. And the inside of the well."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import sets, base
from base import *
from people import prim
V=Vector; pi=math.pi; RI,RO,HW=.345,.60,.80; TUB=-26.; GAU=-11.; PY=1.15
def gh(x,y): d=max(0,abs(y-0)-7); return min(1,d/25)*(1.1*sets.nz(x,y,1)+.35)+.03*noise.noise(V((x*.5,y*.5,0)))*min(1,max(0,math.hypot(x,y)-1.2))
def meadow(cx=0,back=True,front=True,dense=1.,seed=3,clear=(),fence=9.5):
    """cx: where the camera works; only what it can see is planted"""
    R=random.Random(seed); g=texmat('Meadow','sparse_grass',2.6,(1.55,1.75,.55),stain=(.75,1.2)); xs=np.concatenate([np.linspace(-300,cx-26,20,endpoint=False),np.linspace(cx-26,cx+26,70,endpoint=False),np.linspace(cx+26,320,22)]); ys=np.concatenate([np.linspace(-260,-20,16,endpoint=False),np.linspace(-20,22,60,endpoint=False),np.linspace(22,280,26)])
    P=[(x,y,gh(x,y)) for x in xs for y in ys]; k=len(ys); mesh('meadow',P,[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(len(xs)-1) for j in range(k-1)],g)
    gr=[o for o in asset('grass_medium_01') if 'tiny' not in o.name]
    for m in bpy.data.materials:
        if m.name.startswith('grass_medium_01') and m.use_nodes: sets.tint(m,(1.,.98,.40),1.9)
    def free(x,y): return math.hypot(x,y)>RO+.22 and not any(a<x<b and c<y<d for a,b,c,d in clear) and not(abs(x-GAU)<.5 and abs(y-PY)<.4) and not (abs(x-TUB)<.75 and -1.5<y<1.1)
    Q=[]
    def add(n,x0,x1,y0,y1,s0,s1):
        for _ in range(int(n*dense)):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if free(x,y): Q.append(((x,y,gh(x,y)-.02),R.uniform(0,360),R.uniform(s0,s1),R.randrange(11)))
    if back: add(520,cx-9,cx+9,1.6,7,.55,1.1); add(520,cx-18,cx+18,7,20,.9,1.6); add(130,cx-6,cx+6,-1.,1.6,.35,.6)
    if front: add(150,cx-6,cx+6,-4,-1,.35,.6)
    if front=='far': add(620,cx-16,cx+16,-18,-3,.8,1.5)
    sets.inst(gr,Q,'grass'); fl=asset('dandelion_01'); D=[]
    for _ in range(60): x,y=cx+R.uniform(-9,9),R.uniform(1.6,8) if back else -R.uniform(2,8); D.append(((x,y,gh(x,y)-.01),R.uniform(0,360),R.uniform(.9,1.6),R.randrange(9)))
    sets.inst(fl,D,'dandelion'); wd=mat('Rail',(.30,.24,.17),.9)
    for s in((1,) if front!='far' else (1,-1)):
        it=[];Y=fence*s
        for i in range(int((cx-26)/2.4),int((cx+26)/2.4)):
            x=i*2.4; z,z2=gh(x,Y),gh(x+2.4,Y); it.append(((x-.06,Y-.05,z-.3),(x+.06,Y+.07,z+1.15)))
            for h in(.42,.85): tube([(x-.12,Y-.07,z+h+R.uniform(-.02,.02)),(x+1.2,Y-.075,(z+z2)/2+h+R.uniform(-.03,.02)),(x+2.52,Y-.07,z2+h+R.uniform(-.02,.02))],.040,wd,7,'rail')
        boxes(it,wd,'posts',.01)
    t1=[o for o in asset('tree_small_02')][:1]; t2=asset('island_tree_02','island')[:1]; sh=asset('shrub_04')
    for m in bpy.data.materials:
        if m.use_nodes and (m.name.startswith('island_tree_02_l') or m.name.startswith('tree_small_02_l') or 'leaves' in m.name): sets.tint(m,(.85,1.,.42),1.6)
        if m.name.startswith('shrub_04') and m.use_nodes: sets.tint(m,(.9,1,.5),1.6)
    A,B=[],[]
    for s in((1,) if front!='far' else (1,-1)):
        for i in range(26): x=cx+R.uniform(-45,45); y=s*R.choice((R.uniform(16,26),R.uniform(26,60))); (A if R.random()<.55 else B).append(((x,y,gh(x,y)-.15),R.uniform(0,360),R.uniform(1.,1.7),0))
        sets.inst(sh,[((x,y,gh(x,y)-.05),R.uniform(0,360),R.uniform(1.5,3.),i) for i in range(16) for x,y in [(cx+R.uniform(-20,20),s*R.uniform(11,15))]],'bush')
    sets.inst(t1,A,'tree'); sets.inst(t2,B,'tree'); sets.ridge(330,34,sets.haze('H1',(.16,.20,.06),.34),1,0,360); sets.ridge(480,62,sets.haze('H2',(.14,.20,.12),.58),2,0,360)
def pipe():
    m=texmat('PipeRust','brushed_concrete',1.2,(1.35,.60,.32),stain=(.55,1.3),rough=.5); m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.55; br=mat('Brass',(.72,.44,.13),.3,1.)
    P=[(TUB+.05,PY,.05),(TUB+.05,PY,.30),(TUB+.20,PY,.36)]+[(x,PY,.36) for x in np.arange(TUB+1,-1.6,1.)]+[(-1.5,PY,.36),(-1.15,PY-.10,.36),(-.95,PY-.4,.36),(-.68,PY-.75,.38),(-.42,.25,.40)]; tube(P,.062,m,16,'pipe')
    for x in np.arange(TUB+2,-1.6,2.6): o=lathe([(.063,-.05),(.088,-.045),(.088,.045),(.063,.05)],m,16,'flange'); o.rotation_euler=(0,pi/2,0); o.location=(x,PY,.36); box((x-.36,PY-.09,-.1),(x-.24,PY+.09,.305),mat('Block',(.30,.22,.14),.9),'sleeper',.01)
    return m,br
def standpipe(m,br):
    """origin at its foot; returns the empty that shakes"""
    e=empty('standpipe',(GAU,PY,.36)); e.rotation_mode='QUATERNION'; red=mat('ValveR',(.62,.02,.02),.35,Coat_Weight=.4); wh=mat('Dial',(.90,.88,.80),.4); bk=mat('DialK',(.02,.02,.02),.5)
    tube([(0,0,0),(0,0,.95),(0,-.01,1.06),(0,-.06,1.13),(0,-.15,1.15),(0,-.22,1.10),(0,-.235,1.04)],.047,m,18,'stand',e); lathe([(.05,.0),(.075,.0),(.075,.05),(.05,.05)],br,20,'collar',e).location=(0,0,.06); lathe([(.048,0),(.066,.0),(.066,.045),(.048,.045)],br,20,'collar',e).location=(0,0,.78)
    o=lathe([(.045,0),(.058,0),(.060,.05),(.040,.055)],br,20,'spout',e); o.location=(0,-.235,1.0)
    L=[lathe([(0,0),(.088,0),(.092,.012),(.092,.035),(.082,.040),(.080,.034),(0,.034)],br,36,'gb',e),lathe([(0,.0345),(.079,.0345)],wh,36,'gf',e,cap=False)]
    M=Matrix.Translation((.0,-.055,.52))@Matrix.Rotation(pi/2,4,'X')
    for q in L: q.matrix_local=M
    for i in range(11): a=math.radians(225-27*i); q=box((-.002,-.006 if i%5 else -.012,0),(.002,.008,.002),bk,'tick',0,e); q.matrix_local=M@Matrix.Translation((.066*math.cos(a),.066*math.sin(a),.036))@Matrix.Rotation(a-pi/2,4,'Z')
    nd=empty('needle'); nd.parent=e; nd.matrix_local=M@Matrix.Translation((0,0,.040)); q=box((-.003,-.012,0),(.003,.058,.003),red,'n',0,nd)
    tube([(0,0,.30),(.16,0,.30)],.016,br,12,'stem',e)
    w=empty('wheel'); w.parent=e; w.matrix_local=Matrix.Translation((.17,0,.30))@Matrix.Rotation(pi/2,4,'Y'); tube([(.085*math.cos(a),.085*math.sin(a),0) for a in np.linspace(0,2*pi,30)],.011,red,8,'rim',w)
    for k in range(3): a=k*pi/3; tube([(-.08*math.cos(a),-.08*math.sin(a),0),(.08*math.cos(a),.08*math.sin(a),0)],.008,red,6,'spoke',w)
    return e,nd
def tub():
    e=empty('tub',(TUB,0,0)); wh=mat('Enamel',(.88,.87,.83),.16,Coat_Weight=.8); wh2=mat('EnamelOut',(.16,.42,.47),.3,Coat_Weight=.5); ch=mat('ChromeT',(.72,.70,.66),.2,1.); n=56
    def ring(rx,y0,y1,z,s=1.): c,l=(y0+y1)/2,(y1-y0)/2; return [(rx*math.copysign(abs(math.cos(a))**.75,math.cos(a)),c+l*math.copysign(abs(math.sin(a))**.75,math.sin(a)),z) for a in np.linspace(0,2*pi,n,endpoint=False)]
    def loft(R,m,nm,sm=True,cap=True): P=[p for r in R for p in r]; return mesh(nm,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(n)]+([tuple((len(R)-1)*n+j for j in range(n))] if cap else []),m,sm,e)
    loft([ring(.41,-.92,.72,.66),ring(.39,-.88,.68,.50),ring(.34,-.82,.58,.30),ring(.26,-.70,.44,.17),ring(.14,-.5,.24,.14)],wh2,'out'); loft([ring(.375,-.885,.685,.66),ring(.35,-.84,.62,.45),ring(.29,-.75,.50,.24),ring(.20,-.62,.36,.19)][::1],wh,'in')
    loft([ring(.365,-.875,.675,.655),ring(.38,-.89,.69,.678),ring(.41,-.92,.72,.682),ring(.435,-.945,.745,.668),ring(.425,-.935,.735,.650),ring(.405,-.915,.715,.655)],wh,'rim',cap=False)
    for sx in(-1,1):
        for y in(-.62,.42): tube([(sx*.26,y,.24),(sx*.34,y,.17),(sx*.33,y,.08),(sx*.36,y,.02),(sx*.40,y-.0,.015)],[.045,.04,.026,.034,.03],ch,12,'claw',e)
    # riser, arm and rose
    tube([(0,PY,.36),(0,.86,.40),(0,.84,.46),(0,.84,1.60),(0,.80,1.73),(0,.66,1.78),(0,.30,1.76),(0,.10,1.70),(0,.06,1.62)],.017,ch,12,'riser',e); r=empty('rose'); r.parent=e; r.location=(0,.05,1.61); r.rotation_mode='QUATERNION'; lathe([(.0,.03),(.02,.03),(.03,.0),(.11,-.035),(.115,-.05),(.108,-.056),(0,-.056)],ch,36,'rose',r,cap=False); k=mat('Hole',(.02,.02,.02),.8)
    for q in range(3):
        for j in range(6*(q+1)): a=6.2832*j/(6*(q+1)); o=lathe([(0,-.0565),(.005,-.0565)],k,8,'h',r,cap=False); o.location=(.028*(q+1)*math.cos(a),.028*(q+1)*math.sin(a),0)
    for sx in(-1,1): tube([(sx*.06,.80,.80),(sx*.06,.80,.88)],.02,ch,10,'tap',e); tube([(sx*.06-.04,.78,.89),(sx*.06+.04,.78,.89)],.012,ch,8,'tap',e)
    # an empty shampoo row on the ground and a rubber duck face down
    return r
def stones(r0,r1,z0,z1,m,seed=1,rows=None,a0=0,a1=360,inner=False,parent=None):
    """a round wall of rough blocks"""
    R=random.Random(seed); rows=rows or max(1,round((z1-z0)/.155)); h=(z1-z0)/rows; P=[];F=[]; U=[]
    for k in range(rows):
        n=max(8,round(2*pi*r1/R.uniform(.27,.33))); off=R.random()
        for i in range(n):
            a=(i+off)/n*360
            if a1-a0<360 and not a0<=(a%360)<=a1: continue
            w=360/n; g=.95; j=R.uniform(-.018,.018); aa=[math.radians(a+w*(g*u-.5*g)) for u in(0,.12,.5,.88,1)]; zz=[z0+h*(k+.04),z0+h*(k+.14),z0+h*(k+.5),z0+h*(k+.86),z0+h*(k+.96)]; b=len(P)
            for side in(0,1):
                for v,z in enumerate(zz):
                    for u,q in enumerate(aa): ed=(u in(0,4))+(v in(0,4)); r=(r1+j-.022*ed) if side else (r0+j*.5+.022*ed); d=.010*noise.noise(V((q*9,z*9,side*3+seed))); P.append(((r+d)*math.cos(q),(r+d)*math.sin(q),z+d*.5))
            for side in(0,1):
                s=b+25*side
                for v in range(4):
                    for u in range(4): f=(s+v*5+u,s+v*5+u+1,s+v*5+u+6,s+v*5+u+5); F.append(f if side else f[::-1])
            B=[0,1,2,3,4,9,14,19,24,23,22,21,20,15,10,5]
            for x in range(16): p,q=B[x],B[(x+1)%16]; F.append((b+q,b+p,b+25+p,b+25+q))
    o=mesh('stones',P,F,m,True,parent); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=math.radians(50)); return o
def well(cap=True,deep=True):
    st=texmat('WellStone','large_sandstone_blocks_01',1.6,(.95,.90,.84),stain=(.70,1.2),bump=.8); mo=mat('Mortar',(.24,.20,.16),.95); stones(RI,RO,-.05,HW-.09,st,4); lathe([(RI+.03,-.1),(RI+.03,HW-.08)],mo,48,'mortar',cap=False); lathe([(RO-.035,-.1),(RO-.035,HW-.08)],mo,48,'mortar',cap=False); lathe([(RI+.0,HW-.012),(RO+.01,HW-.012)],mo,48,'mortar',cap=False)
    stones(RI-.03,RO+.04,HW-.09,HW,st,9,1); deep and lathe([(0,-1.2),(RI+.02,-1.2),(RI+.02,.0)],mat('Deep',(.02,.018,.015),1.),32,'deep',cap=False)
    z=mat('Zinc',(.45,.47,.50),.35,1.); b=lathe([(0,0),(.105,0),(.14,.26),(.147,.262),(.136,.26),(.102,.008),(0,.008)],z,40,'bucket',cap=False); b.location=(1.05,-.95,.14); b.rotation_euler=(math.radians(84),0,.6)
def shaft(z0,z1,back=True,dark=.55):
    """inside: only the half behind him, so that the camera has room"""
    m=texmat('ShaftStone','large_sandstone_blocks_01',1.1,(.62*dark*1.6,.66*dark*1.6,.60*dark*1.6),stain=(.4,1.1),rough=.38,bump=1.); mo=mat('ShaftMortar',(.035,.03,.026),.9); r=.62
    stones(r,r+.2,z0,z1,m,7,a0=150 if back else 0,a1=390 if back else 360) if not back else [stones(r,r+.2,z0,z1,m,7,a0=165,a1=360),stones(r,r+.2,z0,z1,m,7,a0=0,a1=15)]; n=40; A=np.linspace(math.radians(160),math.radians(380),n) if back else np.linspace(0,2*pi,n); mesh('smortar',[((r+.05)*math.cos(a),(r+.05)*math.sin(a),z) for z in(z0,z1) for a in A],[(i,i+1,n+i+1,n+i) for i in range(n-1)],mo)
