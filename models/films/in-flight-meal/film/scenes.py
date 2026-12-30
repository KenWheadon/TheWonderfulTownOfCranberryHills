"""IN-FLIGHT MEAL: what is where in each shot. X is film.Ctx: X.person, X.world, X.clouds, X.cam, X.sushi, X.poof.
In the falling shots everybody hangs near the origin and the town and the clouds come up."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
import air as A, birds as B, fly as Y
from people import mat, prim, link
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; P=Y.P
def T_(x,y=0,z=0): return Matrix.Translation((x,y,z))
def sm(a,b,t): return smooth((t-a)/(b-a))
def shadowed(): pass
def seat_for(X,path,on=None):
    """an airline seat that stays with somebody who is still buckled in"""
    o=A.seatobj((0,0,0))
    for f in X.fr: t=X.T(f); X.key(o,path(t)@T_(0,.02,-.60),f,1.,on(t) if on else True)
    return o
def frozen(o):
    """a still copy of a posed person, light enough to have dozens"""
    import props as K
    bpy.context.view_layer.update(); L=[]
    for x in o.p.parts.values():
        c=link(bpy.data.objects.new('c',x.data)); L.append((x,c)); bpy.data.objects.remove(c)
    dg=bpy.context.evaluated_depsgraph_get(); V_=[];F_=[];M_=[];ms=[]
    return None
def crowd(X,n,seed,where,spin=.5,fall=0.):
    """passengers further off: plain figures in their own clothes, arms and legs out"""
    r=random.Random(seed); sk=[(.75,.52,.40),(.42,.25,.16),(.62,.42,.30),(.85,.63,.50)]; cl=[(.55,.05,.06),(.06,.16,.42),(.75,.55,.10),(.10,.32,.20),(.75,.74,.70),(.35,.10,.35),(.80,.35,.12),(.05,.05,.06)]; out=[]
    for i in range(n):
        c=cl[r.randrange(8)]; p=cl[r.randrange(8)]; s=sk[r.randrange(4)]; a=[r.uniform(-.3,1.0) for _ in range(4)]; L=[]
        up=lambda x,y,z:(x,y,z); parts=[('e',(0,0,1.18),(.19,.12,.29),c),('e',(0,0,.92),(.17,.12,.13),p),('e',(0,-.01,1.62),(.095,.11,.13),s),('e',(0,.025,1.67),(.105,.115,.11),(.08,.05,.03) if r.random()<.7 else (.55,.45,.30))]
        for sx,q in((-1,0),(1,1)):
            sh=(sx*.19,0,1.38); el=(sx*(.19+.28*cos(a[q])),-.05,1.38+.28*sin(a[q])); ha=(sx*(.19+.28*cos(a[q])+.25*cos(a[q]+.6)),-.12,1.38+.28*sin(a[q])+.25*sin(a[q]+.6)); parts+=[('c',sh,el,.060,.048,c),('c',el,ha,.045,.036,s)]
            hp=(sx*.09,0,.90); kn=(sx*.17,-.28*(.4+a[2+q]*.5),.52); fo=(sx*.18,-.05+.25*a[2+q],.12); parts+=[('c',hp,kn,.085,.062,p),('c',kn,fo,.060,.045,p),('e',(fo[0],fo[1]-.05,fo[2]-.03),(.05,.12,.045),(.03,.03,.03))]
        B._m.pop(f'fig{i}',None); o=B.sculpt(f'fig{i}',parts,.032,.022); o.data.materials.clear(); o.data.materials.append(A.painted('Folk',.8)); at=V(where(r,i)); w=[r.uniform(-1,1)*spin for _ in range(3)]; e=[r.uniform(-.8,.8),r.uniform(-.8,.8),r.uniform(0,6.3)]; dz=r.uniform(-1,1)*fall
        for f in X.fr: t=X.T(f); X.key(o,T_(*(at+V((0,0,dz*t))))@Matrix.Rotation(e[2]+w[2]*t,4,'Z')@Matrix.Rotation(e[0]+w[0]*t,4,'X')@Matrix.Rotation(e[1]+w[1]*t,4,'Y')@T_(0,0,-1.),f)
        out.append(o)
    return out
def luggage(X,n,seed,where,spin=1.2):
    r=random.Random(seed); C=[(.28,.13,.06),(.05,.22,.26),(.62,.42,.06),(.45,.04,.05),(.10,.10,.12)]
    for i in range(n):
        m=mat(f'Case{i%5}',C[i%5],.5)
        if i%4==3: o=A.seatobj((0,0,0))
        else: import props as K; o=K.join([prim('box',V((0,0,0)),(.52,.24,.72),m,bevel=.05),prim('box',V((0,0,.40)),(.20,.04,.08),mat('Handle',(.02,.02,.02),.5),bevel=.01)],'case')
        at=V(where(r,i)); w=[r.uniform(-1,1)*spin for _ in range(3)]
        for f in X.fr: t=X.T(f); X.key(o,T_(*at)@Matrix.Rotation(i+w[0]*t,4,'X')@Matrix.Rotation(i*2+w[1]*t,4,'Y')@Matrix.Rotation(w[2]*t,4,'Z'),f)
def cap_for(o,kind='captain'):
    """what a passenger keeps after the poof, on a duck"""
    L=[]
    if kind=='captain':
        k=mat('DuckCap',(.020,.032,.085),.8); b=mat('DuckBand',(.012,.012,.016),.35); g=B.GOLD()
        L=[prim('cyl',V((0,-.135,.402)),(.118,.128,.034),k,(-.1,0,0),.012,32),prim('cyl',V((0,-.137,.382)),(.094,.104,.020),b,(-.1,0,0),0,32),prim('sph',V((0,-.176,.374)),(.092,.070,.010),b,(.25,0,0),0),prim('sph',V((0,-.194,.398)),(.026,.012,.026),g,bevel=0)]
    if kind=='sweat': L=[B.scarf(V((0,-.135,.366)),.050,.062,.011,mat('SweatB',(.85,.80,.06),.9))]
    if kind=='yellow': L=[B.scarf(V((0,-.112,.292)),.056,.058,.014,mat('YelScarf',(.85,.58,.03),.9))]
    if kind=='wrest': L=[B.scarf(V((0,-.112,.292)),.056,.058,.016,mat('NanaPink',(.80,.12,.30),.9))]
    for x in L: x.parent=o
    return L
class Duck_:
    def __init__(s,kind='white',keep=None,size=1.5,i=0):
        import ducks as D
        s.d=D.Duck(kind,size,own=True,wings=True); s.i=i; s.k=cap_for(s.d.o,keep) if keep else []; s.lids=[]
    def go(s,X,path,on=lambda t:True,rate=3.6,quack=None,turn=None,nod=None,wing=lambda t:True):
        for f in X.fr:
            t=X.T(f); o=on(t); fl=wing(t); ph=2*pi*rate*t+s.i*1.3; M=path(t)@T_(0,0,-.2*s.d.scale+(.05*sin(ph+pi) if fl else 0)); s.d.pose(f,M,fly=ph if fl else None,on=o); s.d.face(f,fly=1. if fl else 0.,quack=quack(t) if quack else 0.,turn=turn(t) if turn else .15*sin(t*1.7+s.i),nod=nod(t) if nod else .1*sin(t*2.1+s.i))
            for x in s.k: x.hide_render=not o; x.keyframe_insert('hide_render',frame=f)
def gull(X,path,on=lambda t:True,rate=2.6,wing=lambda t:True,ph0=0.):
    import gull as G; g=G.Gull(); k=B.scarf(V((0,-.115,.30+.03)),.060,.062,.013,mat('YelScarf',(.85,.58,.03),.9)); k.parent=g.e
    for w,sd in g.w: w.rotation_mode='XYZ'
    for f in X.fr:
        t=X.T(f); o=on(t); fl=wing(t); ph=2*pi*rate*t+ph0; M=path(t)@Matrix.Scale(1.5,4)@T_(0,0,-.2); g.pose(f,M,fly=ph if fl else None)
        for w,sd in g.w: w.rotation_euler=(.12*cos(ph),-sd*(.12+.70*sin(ph)),0); w.keyframe_insert('rotation_euler',frame=f); w.hide_render=not(o and fl); w.keyframe_insert('hide_render',frame=f)
        for x in [k]+[c for c in g.e.children_recursive if c not in [w for w,_ in g.w] and c.type=='MESH']: x.hide_render=not o; x.keyframe_insert('hide_render',frame=f)
    return g
def balcony(z=0.):
    """forty floors up: rail, flower boxes, a door, and the rest of the tower"""
    con=mat('BalCon',(.62,.56,.50),.85); br=mat('BalBrick',(.52,.22,.15),.9); ra=mat('BalRail',(.05,.055,.06),.4,.6); gl=mat('BalGlass',(.10,.16,.22),.08,Coat_Weight=1.); fr=mat('BalFrame',(.85,.83,.78),.5); dirt=mat('Dirt',(.08,.05,.03),.95); O=[]
    b=lambda a,s,m,bv=.0:prim('box',V(a),s,m,bevel=bv)
    b((-2.9,3.1,2),(6.4,5,60),br); b((-2.9,.62-.02,-.10),(6.4,.04+.0,.02),con)
    b((-2.0,-.25,-.09),(3.9,1.75,.18),con,.02)
    for k in range(-5,6):
        if k: b((-2.0,-.25,-.09+3.2*k),(3.9,1.75,.18),con)
        for x in(-4.9,-2.6,-.55): b((x,.585,1.15+3.2*k),(1.15,.08,1.7),fr,.01); b((x,.55,1.15+3.2*k),(1.0,.06,1.55),gl)
    b((-1.55,.57,1.02),(.95,.10,2.04),mat('BalDoor',(.10,.28,.24),.5),.02)
    for x in np.arange(-3.92,-.04,.16): prim('cyl',V((x,-1.08,.50)),(.022,.022,1.0),ra,bevel=0,seg=8)
    b((-2.0,-1.08,1.02),(3.94,.06,.05),ra,.01); 
    for y in np.arange(-1.0,.5,.16): prim('cyl',V((-.06,y,.50)),(.022,.022,1.0),ra,bevel=0,seg=8)
    b((-.06,-.27,1.02),(.05,1.66,.05),ra,.01)
    r=random.Random(3); st=mat('Stem',(.10,.26,.06),.8); cs=[mat(f'Petal{i}',c,.6) for i,c in enumerate(((.80,.05,.10),(.95,.60,.05),(.90,.86,.80),(.62,.14,.55)))]
    for x0 in(-3.2,-1.15):
        b((x0,-1.20,.90),(1.3,.20,.18),mat('Planter',(.46,.18,.09),.8),.01); b((x0,-1.20,.985),(1.24,.15,.02),dirt)
        for i in range(17): x=x0-.58+.072*i; h=r.uniform(.12,.26); y=-1.20+r.uniform(-.05,.05); prim('cyl',V((x,y,.99+h/2)),(.010,.010,h),st,(r.uniform(-.2,.2),r.uniform(-.2,.2),0),0,6); prim('sph',V((x,y,.99+h)),(.085,.085,.055),cs[r.randrange(4)],bevel=0,seg=12)
def can():
    import props as K; m=mat('Can',(.12,.36,.40),.35,.3); from base import tube
    o=K.join([prim('cyl',V((0,0,0)),(.15,.15,.19),m,bevel=.01),tube([(0,-.05,-.03),(0,-.16,.03),(0,-.25,.12)],.014,m,8),prim('cyl',V((0,-.262,.135)),(.055,.055,.02),m,(.9,0,0),0),tube([(0,.03,.09),(0,.10,.17),(0,.16,.10),(0,.075,-.05)],.010,m,8)],'can'); return o
def granny(X,look,**k):
    CAN=V((-1.05,-.92,1.36)); sway=lambda t:V((.05*sin(t*1.3),0,.015*sin(t*2.3)))
    a=X.person('n',Y.still(spine=(7,0)),lambda t:P((-1.45,-.52,.98),14),look=look,hands=lambda t,s:{'Right':dict(at=CAN+sway(t)+V((-.10,.12,.10)),dir=(.5,-.75,.0),palm=(-.2,0,-1),grip=58,pole=(-1,.2,-.6)),'Left':dict(at=(-1.10,-.98,1.09),dir=(.5,-.8,-.1),palm=(0,0,-1),grip=40,pole=(1,.3,-.4))},**k)
    c=can(); w=mat('Water',(.75,.88,1.),.05,Transmission_Weight=.0,Coat_Weight=1.)
    for f in X.fr: t=X.T(f); X.key(c,T_(*(CAN+sway(t)))@Matrix.Rotation(.5,4,'X')@Matrix.Rotation(.0,4,'Z'),f)
    for i in range(22):
        o=prim('sph',V((0,0,0)),(.010,.010,.028),w,bevel=0,seg=8)
        for f in X.fr: t=X.T(f); u=(t*1.6+i/22.)%1.; q=CAN+sway(t)+V((.02*sin(i*7),-.30-.10*u,-.02+.02*cos(i*5)-.30*u*u-.02)); X.key(o,T_(*q),f)
    return a
def rig3(X,hen=None,ost=None,pen=None,on=lambda t:True,run=1.,flapk=None,look={},talk=True,lids=(.0,.0)):
    """the three that cannot fly. each: path(t)"""
    o={}
    if hen:
        h=B.Hen(1.7); o['hen']=h; fk=flapk or (lambda t:.25)
        for f in X.fr:
            t=X.T(f); k=fk(t); a=sin(2*pi*5.5*t); lk=look.get('hen',lambda t:(0,0,0))(t); bl=max(0,1-abs((t+.4)%1.7-.1)/.09)
            h.pose(f,hen(t),on(t),lid=max(lids[0],bl),jaw=(-38*X.loud('b',t),0,0),head=(lk[0],lk[1],lk[2]),wingL=(0,-(40+48*a)*k-14*(1-k),0),wingR=(0,(40+48*a)*k+14*(1-k),0),legL=(-25+14*sin(t*9),0,0),legR=(-25-14*sin(t*9),0,0))
    if ost:
        h=B.Ostrich(1.); o['ost']=h
        for f in X.fr:
            t=X.T(f); lk=look.get('ost',lambda t:(0,0,0))(t); w=12+10*sin(t*8); bl=max(0,1-abs((t+1.1)%2.1-.1)/.09); r=run(t) if callable(run) else run; q=B.Ostrich.run(2*pi*2.1*t); q={n:tuple(x*r for x in v) for n,v in q.items()}
            h.pose(f,ost(t)@T_(0,0,-1.05),on(t),lid=max(lids[1],bl),jaw=(-26*X.loud('a',t),0,0),neck=(lk[0]*.3+4*sin(t*4.2),0,lk[2]*.35),head=(lk[0]*.7,lk[1],lk[2]*.65),wingL=(0,-w*1.6,0),wingR=(0,w*1.6,0),**q)
    if pen:
        h=B.Penguin(1.05); o['pen']=h
        for f in X.fr: t=X.T(f); z=sin(t*2.2); h.pose(f,pen(t)@T_(0,0,-.48),on(t),jaw=(-10-9*z,0,0),head=(16+4*z,0,12),wingL=(0,-26-6*z,0),wingR=(0,26+6*z,0),legL=(0,0,0),legR=(0,0,0))
    return o
def fall(H,v,off=(0,0)): return dict(H=H,off=off)      # the town is far enough away to stand still; the clouds do the falling
UPC=[((-34,60,-30),46,0),((40,90,-60),62,1),((-70,120,20),80,2),((20,70,-95),50,3),((75,110,-10),64,4),((-10,140,-130),90,5)]
def wind(X,n=16,seed=1,v=34.,box=(3.2,-1.4,5.,3.2)):
    """thin streaks that go up: how fast they are falling"""
    r=random.Random(seed); m=bpy.data.materials.new('Streak'); m.use_nodes=True; t=m.node_tree; N,K=t.nodes,t.links; N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,1,1,1); e.inputs[1].default_value=.9; tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.42; K.new(tr.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],N['Material Output'].inputs['Surface'])
    for i in range(n):
        y=r.uniform(box[1],box[2]); w=box[0]*(1+max(0,y+1)*.35); x0=r.choice((-1,1))*r.uniform(.25,1)*w; h=box[3]*2.2; z0=r.uniform(0,2.6*h); o=prim('cyl',V((0,0,0)),(.007,.007,r.uniform(.5,1.1)),m,bevel=0,seg=6); o.visible_shadow=False
        for f in X.fr: z=(z0+v*.55*X.T(f))%(2.6*h)-1.3*h; o.location=(x0,y,z); o.keyframe_insert('location',frame=f)
# ================================================================ the shots
def S01(X):
    A.sky(); X.world(130,(-40,-330),fine=1); X.cam([[0,(.95,-6.3,1.62)],[4.6,(.75,-5.9,1.60)]],[[0,(-.10,0,1.36)],[4.6,(-.12,0,1.38)]],35); X.clouds([((60,240,30),110,0),((150,330,55),150,1),((210,420,18),130,4)])
    balcony(); x=lambda t:curve([[0,5.8],[1.0,.0],[2.85,-.25],[3.9,-7.5]],t); v=lambda t:(x(t+.05)-x(t-.05))/.1
    s=lambda t:P((x(t)+.95,-1.95,1.62+Y.bob(t)),-90+42*(1-min(1,abs(v(t))/3)),12+44*min(1,abs(v(t))/6))
    a=X.person('s',Y.flap(2.3,50,10,.6),s,look=lambda t:((-1.4,-.7,1.60),1.*sm(.45,.8,t)*(1-sm(2.9,3.2,t))) if .45<t<3.2 else None,blinks=[1.6]); granny(X,lambda t:(a.mouth(t),sm(.3,.8,t)),face={'smile':.25},blinks=[.5,2.7])
def S01A(X):
    """he flies through the air: beside him, clouds going past, the town and the sea far below"""
    A.sky(); X.world(300,(150,120),slide=(0,30,0)); g=lambda t:V((.12*sin(t*1.2),1.7*(1-sm(0,1.1,t))-.35*sm(1.6,3.2,t),Y.bob(t,2.2,.12)))
    X.cam([[0,(3.6,-2.9,.95)],[3.2,(2.9,-2.7,.45)]],[[0,(.0,-.30,.12)],[3.2,(0,-.55,.12)]],33); X.clouds([((-190,110,10),130,2),((-330,250,40),200,0),((-300,-60,25),150,3)],slide=(0,14,0))
    X.clouds([((-22,-14,-3.5),17,1),((-30,-52,3),22,4)],slide=(0,26,0))
    X.person('s',Y.flap(2.2,52,8,1.),lambda t:P(g(t),0,66+4*sin(t*1.3),5*sin(t*.9)),look=lambda t:((-.3,-14,.9),1.),blinks=[.7,2.4])
def S02(X):
    A.sky(); X.world(300,(150,120),slide=(0,17,0)); X.cam([[0,(1.9,-3.5,.75)],[4.0,(1.1,-3.0,.62)]],[[0,(-.1,-.3,.20)],[4.0,(-.15,-.3,.20)]],31); X.clouds([((-160,300,10),170,2),((90,420,40),200,0),((260,380,-20),190,3)],slide=(0,14,0))
    X.person('s',Y.flap(2.2,48,8,1.),lambda t:P((.10*sin(t*1.1),0,Y.bob(t,2.2)),-6+3*sin(t*.9),66),look=lambda t:((1.,-9,.6),1.),blinks=[.45,3.1])
def cabin_folk(X,b=None,t_=None):
    X.person('b',Y.still({'Left':((.16,-.45,-.9),(-.25,-.9,-.05)),'Right':((-.16,-.45,-.9),(.25,-.9,-.05))},sit=True),lambda t:P((.62,-.02,.60)),look=b,blinks=[.4,1.9,3.4]); X.person('t',Y.still({'Left':((.15,-.25,-1),(-.55,-.75,-.1)),'Right':((-.15,-.25,-1),(.55,-.75,-.1))},sit=True,spine=(6,0)),lambda t:P((1.19,-.02,.60),0,0,3+1.*sin(t*2.)),face={'gape':[[0,.12],[1.,.45],[2.,.12],[3.,.45],[4.,.12]]})
def S03(X):
    A.cabin(4); X.cam([[0,(-.28,-2.30,1.52)],[4.0,(-.20,-2.12,1.48)]],[[0,(.42,.2,1.05)],[4.0,(.46,.2,1.06)]],25)
    H=V((.02,.30,0)); cabin_folk(X,lambda t:(V((.05,.10,1.6)),.9*sm(.5,.8,t)))
    X.person('a',Y.still(spine=(6,0)),lambda t:P((-.12,.62,1.00),18),look=lambda t:((.62,-.10,1.12),.95),hands=lambda t,s:{'Left':dict(at=V((.12,.10,1.10)).lerp(V((.26,.12,1.20)),sm(.5,.9,t)*(1-sm(1.9,2.3,t))),dir=(.55,-.75,.15),palm=(-.2,0,1) if .4<t<2.2 else (0,0,-1),grip=8,pole=(1,.4,-.5)),'Right':dict(at=(-.22,.16,1.10),dir=(.2,-.95,-.1),palm=(0,0,-1),grip=40,pole=(-1,.4,-.5))},face={'smile':.35},blinks=[.3,2.6])
    k=A.trolley(); k.location=(-.05,-.10,0)
    X.person('f',Y.still(sit=True),lambda t:P((-.62,-.02,.60),0),look=lambda t:((-.5,-3,.7),.8),blinks=[1.2]); X.person('g',Y.still(sit=True),lambda t:P((-1.18,.93,.60)),blinks=[2.]); X.person('m',Y.still(sit=True),lambda t:P((.62,.93,.60)),look=lambda t:((-.1,-1.5,1.5),.7))
    X.fill((-.3,-2.2,2.0),(.4,0,1.1),16,1.2)
def ways(t): return 1.55*(sm(.95,1.35,t)-sm(1.85,2.25,t)*2+sm(2.85,3.2,t))
def S04(X):
    A.sky(); X.world(420,(120,250)); X.cam([[0,(.7,5.6,1.8)],[3.6,(.5,4.9,1.6)]],[[0,(0,-12,.2)],[3.6,(0,-12,.0)]],28); X.clouds([((-90,-330,20),150,1),((130,-420,40),190,0),((20,-520,-40),230,2)])
    X.person('s',Y.flap(2.4,50,12),lambda t:P((ways(t),0,Y.bob(t,2.4)-.1),0,14,-9*(ways(t+.06)-ways(t-.06))/.4),look=lambda t:((0,-30,.8),1.))
    e=A.airliner()
    for f in X.fr: t=X.T(f); y=np.interp(t,[0,.9,3.6],[-120,-17,-10.5]); y=-10.5-109.5*math.exp(-t*3.2); X.key(e,T_(ways(t-.10)*1.0,y,.1+.12*sin(t*1.6))@Matrix.Rotation(pi,4,'Z')@Matrix.Rotation(math.radians(-6*(ways(t-.04)-ways(t-.16))/.4),4,'Y'),f)
def S05(X):
    dk=mat('CockDark',(.035,.040,.050),.6); gy=mat('CockGrey',(.16,.18,.21),.6); b=lambda a,s,m,r=(0,0,0),bv=.02:prim('box',V(a),s,m,r,bv); A.sky(energy=.9)
    b((0,1.15,1.1),(3.2,.08,2.6),gy); b((0,.2,2.02),(3,2.2,.10),dk); b((0,-1.05,.74),(3.0,.5,.34),dk,(.35,0,0),.05); b((-1.4,.2,1.0),(.10,2.6,2.2),gy); b((1.4,.2,1.0),(.10,2.6,2.2),gy); b((.0,.55,-.05),(3,2.4,.05),dk)
    r=random.Random(4); cs=[(1,.35,.08),(.15,.9,.35),(.95,.85,.6),(.2,.55,1.)]
    for px,pz,nx,nz in((-1.05,1.05,5,9),(-.45,1.50,7,4),(.55,1.05,6,9),(1.15,1.05,4,9)):
        b((px+(nx-1)*.035,1.10,pz+(nz-1)*.045),(nx*.07+.05,.03,nz*.09+.05),dk,bv=.008)
        for i in range(nx):
            for j in range(nz): c=cs[r.randrange(4)]; on=r.random()<.42; prim('box' if (i+j)%3 else 'cyl',V((px+.07*i,1.075,pz+.09*j)),(.036,.036,.02) if (i+j)%3 else (.036,.036,.03),mat(f'Lamp{c}{on}',c if on else tuple(.35*x+.03 for x in c),.4,emit=1.5 if on else 0),(0,0,0) if (i+j)%3 else (pi/2,0,0),0,10)
    A.seatobj((-.0,.0,.02)); X.cam([[0,(.46,-1.72,1.30)],[2.1,(.40,-1.60,1.29)]],[[0,(.0,0,1.20)],[2.1,(0,0,1.21)]],33)
    X.person('c',Y.still(sit=True),lambda t:P((0,-.02,.62)),look=lambda t:((.15,-9,1.3),.9),hands=lambda t,s:{'Right':dict(at=V((-.24,-.50,.86)).lerp(V((-.34,-.46,1.10)),sm(.25,.6,t)),dir=V((.1,-1,0)).lerp(V((-.85,-.45,.25)),sm(.3,.65,t)),palm=V((0,0,-1)).lerp(V((.1,-.35,.95)),sm(.3,.65,t)),grip=30-24*sm(.3,.6,t),pole=(-1,.4,-.7)),'Left':dict(at=(.22,-.52,.88),dir=(-.1,-1,.1),palm=(-.3,0,-1),grip=50,pole=(1,.3,-.6))},face={'smile':[[0,.1],[.5,.45]],'brow_up':[[0,0],[.5,.5]]},blinks=[1.75])
    X.fill((1.0,-4.2,2.6),(0,0,1.3),52,1.6); X.fill((-1.6,-3.2,1.6),(0,0,1.3),13,1.,(.65,.8,1))
    y=A.mat; b((-.78,-1.42,1.3),(.07,.07,1.6),dk,(0,.22,0)); 
def S06(X):
    A.sky(); X.world(420,(120,250)); X.cam([[0,(-.50,-3.0,.72)],[2.1,(-.42,-2.75,.70)]],[[0,(.05,0,.42)],[2.1,(.05,0,.45)]],38); X.clouds([((-70,230,-10),120,2),((100,300,25),160,4)])
    g=lambda t:sm(.25,.55,t)
    X.person('s',Y.flap(2.8,46,14),lambda t:P((0,0,Y.bob(t,2.8,.07)),0,4+9*g(t)),look=lambda t:((-.4,-20,1.0),1.),hands=lambda t,s:{'Left':dict(at=V((.62,-.10,.45+.25*sin(17.6*t))).lerp(V((.50,-.42,.30)),g(t)),dir=V((1,0,.2)).lerp(V((.90,-.42,.12)),g(t)),palm=V((0,0,-1)).lerp(V((-.1,-.45,.9)),g(t)),grip=6,pole=(.7,.4,-.7),w=g(t))},face={'smile':[[0,0],[.6,.25]]},blinks=[1.6])
def S07(X):
    A.sky(); X.world(420,(120,250)); X.cam([[0,(1.6,-15.5,1.3)],[2.5,(1.4,-14.2,1.2)]],[[0,(2.1,0,.35)],[2.5,(1.6,0,.35)]],30,shake=[[1.36,0],[1.42,1.6],[2.5,.25]]); X.clouds([((-60,260,10),150,0),((130,330,35),170,3)])
    b=1.40; go=lambda t:sm(1.02,1.48,t)
    X.person('s',Y.flap(2.6,52,12),lambda t:P((-1.6+2.2*go(t),0,Y.bob(t,2.6)),90,8+50*go(t)),until=b+.05); e=A.airliner()
    for f in X.fr: t=X.T(f); X.key(e,T_(1.5-2.4*go(t),0,.05*sin(t*2))@Matrix.Rotation(-pi/2,4,'Z'),f,1.,t<b+.09)
    A.boom((2.5,1,0),b,X.fr,X.T,9.,22,1,1.5,.50); A.debris((6,0,0),b,X.fr,X.T,54,34,3,8.,1.5)
def S08(X):
    A.sky(); X.world(420,(120,250)); X.cam([[0,(-.30,-2.55,.80)],[3.6,(-.22,-2.05,.78)]],[[0,(0,0,.52)],[3.6,(0,0,.56)]],38,hand=.7); X.clouds([((-70,230,0),120,2),((100,300,25),160,4)])
    s=X.person('s',Y.flap(2.3,46,12),lambda t:P((0,0,Y.bob(t,2.3,.07)),0,5),look=lambda t:(V((-.3,-20,.8)).lerp(V((.4,-3,-1.2)),sm(.6,.9,t)*(1-sm(1.2,1.5,t))),1.),blinks=[.45,1.45,3.0],soot=.92,face={'frown':[[1.5,0],[1.8,.35]]})
    for i in range(7):          # the first smoke goes, and a little keeps coming off his headband
        o,g=A.ball((.085,.080,.075),.25)
        for f in X.fr: t=X.T(f); u=1.5*t+.06*i; A.setball(o,g,f,V(((-.9,.8,.1,-.2,-.5,.5,0)[i]*(1+.5*u),-.55-.12*i,(.2,.5,-.3,.9,.8,.1,.45)[i]+.6*u)),.62+.5*u,max(0,(u-.15)*1.3),top=2.5)
    for i in range(7):
        o,g=A.ball((.16,.155,.15),.25)
        for f in X.fr: t=X.T(f); u=(t*.55+i/7)%1; h=s.point('Head',V((.02*sin(i*4),0,s.p.sk['top']-.01)),t); A.setball(o,g,f,h+V((.05*sin(u*8+i*.3),.02,.48*u)),.022+.085*u,.10+1.05*u)
    A.debris((0,30,14),-1.2,X.fr,X.T,34,20,8,7.,1.5)
def S09(X):
    wind(X,seed=9)
    A.sky(); X.world(**fall(1500,58,(150,60))); X.cam([[0,(.5,-3.6,4.2)],[5.0,(.2,-3.1,3.5)]],[[0,(-.10,.75,.15)],[5.0,(-.05,.55,.30)]],33,roll=[[0,-4],[5,4]]); X.clouds([((-60,40,-160),70,0),((75,90,-230),110,3),((10,150,-330),140,2)],slide=(0,0,58))
    MIC=V((.06,-.20,.62)); pc=lambda t:P((.05*sin(t*1.3),0,.05*sin(t*1.9)),6*sin(t*.8),-26+3*sin(t*1.1),5*sin(t*.9))
    c=X.person('c',Y.flail(3,.9,1.1),pc,look=lambda t:((.3,-3.6,3.4),.75),hands=lambda t,s:{'Right':dict(at=s.mouth(t)+V((-.07,-.10,-.13)),dir=(.35,.30,.85),palm=(.5,.75,-.2),grip=62,pole=(-1,-.2,-.6))},face={'smile':.2},blinks=[.5,2.2,3.9])
    k=mat('Mic',(.02,.02,.025),.4); m=prim('box',V((0,0,0)),(.055,.045,.11),k,bevel=.012); from base import tube
    for f in X.fr: t=X.T(f); X.key(m,T_(*(c.mouth(t)+V((-.015,-.075,-.045))))@Matrix.Rotation(.5,4,'X'),f)
    pg=lambda t:P((-2.3+.1*sin(t),1.9,-1.4),40+48*t,-50+16*t,20); X.person('g',Y.flail(5,1.3,1.6),pg,face={'shock':.6}); pf=lambda t:P((2.5,2.2,-1.9),-60-46*t,40,-25+24*t); X.person('f',Y.flail(8,1.3,1.7),pf); pm=lambda t:P((1.5,3.6,-3.2),20+30*t,-20,8*t); X.person('m',Y.flail(9,1.1,1.6,sit=True),pm); seat_for(X,pm)
    crowd(X,17,6,lambda r,i:(r.uniform(-9,9),r.uniform(3,13),r.uniform(-20,-5)),1.5,.5); luggage(X,16,3,lambda r,i:(r.uniform(-7,7),r.uniform(1.5,11),r.uniform(-14,-2.5)))
def S10(X):
    wind(X,seed=10)
    A.sky(); X.world(**fall(1200,58,(150,60))); X.cam([[0,(-.65,-4.3,1.75)],[4.0,(-.45,-3.85,1.60)]],[[0,(.18,.0,-.02)],[4.0,(.22,0,.05)]],33,roll=[[0,3],[4,-3]]); X.clouds([((-50,90,-60),70,0),((60,140,-120),90,1),((0,190,-200),130,4),((-90,170,-220),120,2)],slide=(0,0,40))
    pa=lambda t:P((-.62+.03*sin(t*1.2),.05,.10+.04*sin(t*1.7)),22,-4+2*sin(t),2*sin(t*1.4)); pk=lambda t:T_(-.10,-.42,-.92+.03*sin(t*1.5))@Matrix.Rotation(.06*sin(t*1.1),4,'Y')@Matrix.Rotation(.3,4,'Z')
    X.person('a',Y.still(spine=(5,0)),pa,look=lambda t:((.82,-.15,.42),.95),hands=lambda t,s:{'Right':dict(at=pk(t)@V((-.12,.30,1.10)),dir=(.2,-.95,-.1),palm=(0,0,-1),grip=40,pole=(-1,.4,-.5)),'Left':dict(at=V((.02,-.22,.20)).lerp(V((.14,-.24,.34)),sm(.35,.7,t)*(1-sm(1.8,2.2,t))),dir=(.65,-.65,.15),palm=(-.2,0,1) if .3<t<2. else (0,0,-1),grip=8,pole=(1,.4,-.5))},face={'smile':.35},blinks=[.3,2.3])
    k=A.trolley(); [X.key(k,pk(X.T(f)),f) for f in X.fr]
    pb=lambda t:P((.86,.02,-.10+.04*sin(t*1.3)),-12,-5+3*sin(t*1.2),-4+3*sin(t*.9)); X.person('b',Y.still({'Left':((.16,-.45,-.9),(-.05,-.95,-.05)),'Right':((-.16,-.45,-.9),(.05,-.95,-.05))},sit=True),pb,look=lambda t:((-.55,-.2,.65),.9),blinks=[1.0,2.0,3.3]); seat_for(X,pb)
    pt=lambda t:P((2.05,1.15,.15+.10*sin(t*1.0)),-16,-8+5*sin(t*.8),10+6*sin(t*.7)); X.person('t',Y.still({'Left':((.15,-.25,-1),(-.55,-.75,-.1)),'Right':((-.15,-.25,-1),(.55,-.75,-.1))},sit=True,spine=(6,0)),pt,face={'gape':[[0,.12],[1.,.45],[2.,.12],[3.,.45],[4.,.12]]}); seat_for(X,pt)
    crowd(X,9,16,lambda r,i:(r.choice((-1,1))*r.uniform(1.5,8),r.uniform(5,14),r.uniform(-6,5)),1.5,.5); luggage(X,9,13,lambda r,i:(r.uniform(-6,6),r.uniform(3,10),r.uniform(-5,4)))
def fan(X,a,S,n=4,on=lambda t:True):
    """pieces of salmon held between the fingers"""
    import props as K
    for i in range(n):
        o=K.sushi(('salmon','tuna','tamago','salmon')[i%4]); u=(i-(n-1)/2)
        for f in X.fr:
            t=X.T(f); G=a.grip(S,t); d=(G.to_3x3()@V((0,-1,0))).normalized(); c=(X.camera(t)-G.translation).normalized(); c=(c-d*c.dot(d)).normalized(); y=c.cross(d); d2=(d+y*.20*u).normalized(); y2=c.cross(d2); M=Matrix((d2,y2,c)).transposed().to_4x4(); M.translation=G.translation+c*.055+d*.075+y*.056*u; X.key(o,M,f,1.45,on(t))
def S11(X):
    wind(X,seed=11)
    A.sky(); X.world(**fall(1200,58,(150,60))); X.cam([[0,(.30,-2.9,-.05)],[2.7,(.26,-2.6,-.02)]],[[0,(0,0,.48)],[2.7,(0,0,.45)]],34); X.clouds([((-60,150,40),110,3),((70,200,90),130,0),((-10,260,20),170,5)],slide=(0,0,40))
    z=lambda t:3.4*(1-sm(.0,.62,t))-.22*sin(9*max(0,t-.55))*math.exp(-5*max(0,t-.55)); g=lambda t:sm(.45,.85,t)
    a=X.person('s',Y.flap(2.4,44,10),lambda t:P((0,0,z(t)),0,-4+70*(1-sm(.1,.6,t))),look=lambda t:((.1,-3,.35),1.),soot=.92,hands=lambda t,s:{S:dict(at=V((sx*.47,-.34,.50+z(t)+.015*sin(t*9+sx))),dir=(sx*.25,-.35,.90),palm=(sx*-.2,-1,-.2),grip=26,pole=(sx*.9,.2,-.8),w=g(t)) for S,sx in Y.SD},face={'brow_up':[[1.0,0],[1.4,.4]]},blinks=[.9,2.3])
    [fan(X,a,S,3) for S in('Left','Right')]; luggage(X,5,45,lambda r,i:(r.uniform(-5,5),r.uniform(6,12),r.uniform(-2,5)))
def S12(X):
    A.sky(); X.world(**fall(1200,58,(150,60))); X.cam([[0,(.35,-3.0,-1.0)],[1.5,(.25,-2.9,-1.1)]],[[0,(0,0,.30)],[1.5,(0,0,.25)]],34,hand=1.); X.clouds([((-60,150,60),110,3),((70,200,110),130,0)],slide=(0,0,12))
    k=lambda t:sm(.30,.52,t); r0=.32
    a=X.person('s',Y.flap(.6,20,10),lambda t:P((0,0,0),0,6+16*k(t)),look=lambda t:((.1,-4,-1.5),1.),soot=.92,hands=lambda t,s:{S:dict(at=V((sx*.52,.12,.72)).lerp(V((sx*.40,-.62,.18)),k(t)),dir=V((sx*.3,.2,.95)).lerp(V((sx*.1,-.95,-.15)),k(t)),palm=V((0,-1,.1)).lerp(V((0,-.2,-1)),k(t)),grip=24-20*k(t),pole=(sx*.9,.4,-.4)) for S,sx in Y.SD},face={'fierce':.6} if 0 else {'frown':.4})
    [fan(X,a,S,3,lambda t:t<.46) for S in('Left','Right')]; r=random.Random(5)
    for i in range(8):
        S='Right' if i<4 else 'Left'; p0=a.grip(S,.46).translation; d=V((r.uniform(-.55,.55)+(-.25 if i<4 else .25),-3.2,r.uniform(-1.5,.1))); X.sushi(('salmon','tuna','salmon','tamago')[i%4],lambda t,p0=p0,d=d:p0+d*max(0,t-.46)*1.35,2.0,lambda t:t>=.46,(r.uniform(-6,6),r.uniform(-6,6),r.uniform(-3,3)))
def into(a,t0,t1,frm):
    """a straight flight into somebody's mouth"""
    return lambda t:V(frm).lerp(a.mouth(t),min(1,max(0,(t-t0)/(t1-t0))))
def S13(X):
    wind(X,seed=13)
    A.sky(); X.world(**fall(1000,58,(150,60))); X.cam([[0,(.55,-3.3,.75)],[3.0,(.45,-2.9,.65)]],[[0,(0,0,.32)],[1.3,(0,0,.32)],[3.0,(.05,0,.28)]],37); X.clouds([((-50,110,-20),80,2),((60,160,-70),100,0),((0,210,-140),130,4)],slide=(0,0,40))
    b=1.30; p=lambda t:P((0,0,.03*sin(t*2)),14,-8+3*sin(t*1.5),4*sin(t)); a=X.person('c',Y.flail(3,.9,1.3),p,look=lambda t:((-1.,-3.2,1.6),.8),face={'gape':[[.15,.0],[.35,1.],[.62,1.],[.74,0]],'chew':[[.8,0],[.9,1],[1.,.2],[1.1,1.]],'smile':[[.8,0],[1.1,.4]]},blinks=[1.0],until=b+.04)
    X.sushi('salmon',into(a,.0,.62,(-1.5,-3.0,1.9)),2.1,lambda t:t<.66); X.poof((0,0,.15),b,1.05,1,1.); d=Duck_('mallard','captain',2.1); d.go(X,lambda t:T_(0,0,.10-.55*sm(b,b+.35,t)+.62*sm(b+.4,b+1.2,t))@Matrix.Rotation(.42,4,'Z'),lambda t:t>=b+.04,4.2,nod=lambda t:.5*sm(b+.5,b+.8,t)*(1-sm(b+1.,b+1.3,t))); luggage(X,4,37,lambda r,i:(r.uniform(-5,5),r.uniform(6,12),r.uniform(-2,4)))
def S14(X):
    wind(X,seed=14)
    A.sky(); X.world(**fall(1000,58,(150,60))); X.cam([[0,(.0,-4.9,.7)],[2.8,(.0,-4.5,.6)]],[[0,(0,0,.18)],[2.8,(0,0,.20)]],34); X.clouds([((-50,110,-20),80,1),((60,160,-70),100,3),((0,210,-140),130,2)],slide=(0,0,40))
    L=(('g',-1.45,.62,.0,30),('f',.05,.98,.0,-10),('m',1.45,1.34,.0,-25)); D=[]
    for i,(w,x,b,y,yaw) in enumerate(L):
        p=lambda t,x=x,yaw=yaw,i=i:P((x,.1*i,.05*sin(t*2+i)-(.12 if i==2 else 0)),yaw,-10+5*sin(t*1.5+i),6*sin(t+i)); a=X.person(w,Y.flail(11+i,1.1,1.5),p,look=lambda t:((-.5,-4,2.),.7),face={'gape':[[b-.55,0],[b-.40,1.],[b-.20,1.],[b-.12,0]]},until=b+.04); X.sushi(('tuna','salmon','tamago')[i],into(a,b-.62,b-.16,(-1.+x*.4,-4.4,2.3)),2.1,lambda t,b=b:b-.62<=t<b-.14); X.poof((x,0,.12),b,.95,i+1)
        q=lambda t,x=x,b=b,yaw=yaw,i=i:T_(x,.0,.12-.4*sm(b,b+.3,t)+.50*sm(b+.35,b+1.1,t))@Matrix.Rotation(math.radians(yaw),4,'Z')
        if w=='f': gull(X,q,lambda t,b=b:t>=b+.04,3.4)
        else: Duck_({'g':'yellow','m':'black'}[w],{'g':'sweat','m':'wrest'}[w],1.9,i).go(X,q,lambda t,b=b:t>=b+.04,4.2)
FLOCK=[(0,0,0),(-1.25,1.1,.05),(1.25,1.1,-.05),(-2.5,2.2,.1),(2.5,2.2,.12),(-3.75,3.3,-.05),(3.75,3.3,.05),(-5.,4.4,.1),(5.,4.4,-.08)]
def flock(X,base,lead=True,n=9,rate=3.4,wing=lambda t:True,scale=1.9,quack=None,places=None):
    K=['mallard','yellow','gull','black','white','hen','white','mallard','yellow']; keep={0:'captain',1:'sweat',3:'wrest'}
    for i in range(n):
        x,y,z=(places or FLOCK)[i]; q=lambda t,x=x,y=y,z=z,i=i:base(t)@T_(x+.05*sin(t*1.3+i),y,z+.06*sin(t*1.9+i*2))
        if K[i]=='gull': gull(X,q,rate=rate*.8,wing=wing,ph0=i)
        else: Duck_(K[i],keep.get(i),scale if i else scale*1.15,i).go(X,q,rate=rate,quack=quack if i==0 else None,wing=wing)
def S15(X):
    A.sky(); X.world(520,(300,-100),slide=(0,24,0)); X.cam([[0,(1.7,-3.3,.75)],[3.9,(1.15,-3.0,.85)]],[[0,(-.35,1.2,.12)],[3.9,(-.25,1.2,.10)]],27); X.clouds([((-140,300,-10),150,2),((90,380,30),180,0),((230,360,-30),170,5)],slide=(0,14,0))
    flock(X,lambda t:T_(0,0,.05*sin(t*1.4)),quack=lambda t:X.loud('c',t))
def trio_at(t,k=0): return None
def S16(X):
    wind(X,seed=16)
    A.sky(); X.world(**fall(900,58,(150,60))); X.cam([[0,(-.1,-5.3,.9)],[3.0,(0,-4.7,.6)]],[[0,(0,0,.10)],[3.0,(0,0,.0)]],35,roll=[[0,-3],[3,3]]); X.clouds([((-50,110,-20),80,0),((60,160,-70),100,1),((0,210,-140),130,3)],slide=(0,0,40))
    bt=(.95,1.15,1.35); pa=lambda t:P((-1.5,.0,.05*sin(t*1.7)),18,-6+3*sin(t),3*sin(t*1.4)); pb=lambda t:P((.0,.0,.03*sin(t*1.3)),-4,-5+3*sin(t*1.2),-3+3*sin(t)); pt=lambda t:P((1.55,.1,.05*sin(t)),-14,-10+4*sin(t*.8),8+5*sin(t*.9))
    G=lambda b:{'gape':[[b-.65,0],[b-.48,1.],[b-.22,1.],[b-.14,0]]}
    a=X.person('a',Y.flail(4,.6,1.2),pa,look=lambda t:((-.5,-4,2.),.7),face=G(bt[0]),until=bt[0]+.04); b=X.person('b',Y.flail(6,.8,1.3,sit=True),pb,look=lambda t:((-.5,-4,2.),.7),face=G(bt[1]),until=bt[1]+.04); seat_for(X,pb,lambda t:t<bt[1]+.04); c=X.person('t',Y.flail(7,.25,.4,sit=True),pt,face={'gape':.8},until=bt[2]+.04); seat_for(X,pt,lambda t:t<bt[2]+.04)
    for i,(w,q) in enumerate(((a,bt[0]),(b,bt[1]),(c,bt[2]))): X.sushi(('salmon','salmon','tuna')[i],into(w,q-.65,q-.16,(-1.+i*.5,-5,2.4)),2.1,lambda t,q=q:q-.65<=t<q-.14); X.poof(((-1.5,0,1.55)[i],0,.1),q,1.05,i+1)
    rig3(X,ost=lambda t:P((-1.5,0,.0),20,4*sin(t*2)),on=lambda t:t>=bt[0]+.04); rig3(X,hen=lambda t:T_(.0,0,-.35)@Matrix.Rotation(.1,4,'Z')@Matrix.Rotation(.12*sin(t*3),4,'Y'),on=lambda t:t>=bt[1]+.04,flapk=lambda t:.5); rig3(X,pen=lambda t:P((1.55,0,0),-16,6*sin(t*1.5),14+6*sin(t)),on=lambda t:t>=bt[2]+.04)
def S17(X):
    wind(X,seed=17)
    A.sky(); X.world(**fall(800,58,(150,60))); X.cam([[0,(.30,-3.0,.62)],[3.6,(.36,-2.65,.55)]],[[0,(-.05,0,.30)],[3.6,(.0,0,.24)]],32); X.clouds([((-50,110,0),80,2),((60,160,-60),100,4),((0,210,-120),130,0)],slide=(0,0,40))
    k=lambda t:sm(1.7,1.95,t)*(1-sm(2.75,3.0,t))
    rig3(X,ost=lambda t:P((-.72,.10,-.05+.04*sin(t*1.8)),22,3*sin(t*1.6)),hen=lambda t:T_(.52,-.10,-.28+.03*sin(t*2.3))@Matrix.Rotation(-.25,4,'Z')@Matrix.Rotation(.06*sin(t*2),4,'Y'),flapk=lambda t:.18,look=dict(ost=lambda t:(18*sm(.1,.35,t),0,38*sm(.1,.35,t)),hen=lambda t:(-6+46*k(t),0,-34*(1-k(t))*(1-sm(3.0,3.2,t)*.0)+0)))
def S18(X):
    wind(X,seed=18)
    A.sky(); X.world(**fall(700,58,(150,60))); X.cam([[0,(.55,-3.3,.62)],[3.1,(.45,-2.9,.58)]],[[0,(.0,0,.34)],[3.1,(.0,0,.36)]],41); X.clouds([((-50,110,10),80,3),((60,160,-50),100,1),((0,210,-110),130,5)],slide=(0,0,40))
    z=lambda t:2.8*(1-sm(-.1,.4,t))
    X.person('s',Y.flap(2.3,46,12),lambda t:P((0,0,z(t)+Y.bob(t)),16,5),look=lambda t:((1.9,-2.0,.05),1.),soot=.55,blinks=[.6,2.0])
TR=dict(o=(-1.15,.15,0),h=(.12,-.15,-.30),p=(1.25,.10,-.02))
def S19(X):
    wind(X,seed=19)
    A.sky(); X.world(**fall(620,58,(150,60))); X.cam([[0,(.1,-4.2,.60)],[3.7,(.05,-3.7,.52)]],[[0,(.05,0,.10)],[3.7,(0,0,.12)]],36,roll=[[0,2],[3.7,-3]]); X.clouds([((-50,110,10),80,0),((60,160,-50),100,2)],slide=(0,0,40))
    lk=dict(ost=lambda t:(5,0,-34-6*sin(t*1.2)),hen=lambda t:(-10,0,-16)); rig3(X,ost=lambda t:P(TR['o'],64,-6+3*sin(t*2)),hen=lambda t:T_(*TR['h'])@Matrix.Rotation(-.12,4,'Z')@Matrix.Rotation(.08*sin(t*2.6),4,'Y'),pen=lambda t:P(TR['p'],-14,6*sin(t*1.5),12+6*sin(t)),flapk=lambda t:.35,look=lk,run=lambda t:.45+.55*sm(1.25,1.5,t))
def S20(X):
    wind(X,seed=20)
    A.sky(); X.world(**fall(560,58,(150,60))); X.cam([[0,(-.10,-2.45,.18)],[2.3,(-.05,-2.15,.16)]],[[0,(.0,0,.06)],[2.3,(.0,0,.08)]],41); X.clouds([((-50,110,10),80,4),((60,160,-50),100,0)],slide=(0,0,40))
    rig3(X,hen=lambda t:T_(0,0,-.45+.03*sin(t*22))@Matrix.Rotation(.12,4,'Z')@Matrix.Rotation(.10*sin(t*6),4,'Y'),flapk=lambda t:1.,look=dict(hen=lambda t:(-3,0,-34)))
def S21(X):
    wind(X,seed=21)
    A.sky(); X.world(**fall(560,58,(150,60))); X.cam([[0,(.55,-3.0,.55)],[2.4,(.45,-2.7,.52)]],[[0,(0,0,.40)],[2.4,(0,0,.42)]],35); X.clouds([((-50,110,10),80,3),((60,160,-50),100,1)],slide=(0,0,40))
    X.person('s',Y.flap(3.0,54,14),lambda t:P((0,0,Y.bob(t,3.0)),16,4),look=lambda t:(V((1.6,-1.6,-.1)),1.),soot=.55,face={'brow_up':[[.5,0],[.9,.6]]},blinks=[.5,2.0])
def hold(X,t0,drop,pos=lambda t:V((0,0,0)),yaw=10,**k):
    """all three in his arms: the ostrich under the right one, the penguin under the left, the hen in front"""
    B0=lambda t:pos(t)
    a=X.person('s',Y.flap(2.3,46,12,stop=lambda t:1-sm(t0-.2,t0,t)),lambda t:T_(*B0(t))@P((0,0,0),yaw,4),hands=lambda t,s:{'Right':dict(at=B0(t)+V((-.30,-.40,.12)),dir=(.75,-.6,.05),palm=(.3,.9,.1),grip=30,pole=(-1,.2,-.4),w=sm(t0-.2,t0,t)),'Left':dict(at=B0(t)+V((.30,-.42,.05)),dir=(-.75,-.6,.05),palm=(-.3,.9,.1),grip=30,pole=(1,.2,-.4),w=sm(t0-.2,t0,t))},**k)
    return a
def S22(X):
    wind(X,seed=22)
    A.sky(); X.world(**fall(500,58,(150,60))); X.cam([[0,(.0,-4.9,.55)],[3.2,(.0,-4.7,.50)]],[[0,(.0,0,.52)],[3.2,(0,0,.50)]],32); X.clouds([((-50,110,10),80,2),((60,160,-50),100,0)],slide=(0,0,40))
    D=2.45; pos=lambda t:V((0,0,-.5*30*max(0,t-D)**2)); g=lambda t,i:sm(.10+.22*i,.42+.22*i,t); sx=lambda t:1-sm(0,.15,t)
    hold(X,.95,D,pos,0,look=lambda t:(pos(t)+V((-.9,-.6,.0)).lerp(V((.9,-.6,-.1)),sm(1.55,1.9,t)).lerp(V((0,-6,.5)),sm(2.0,2.2,t)),1.),soot=.55,face={'shock':[[2.05,0],[2.2,.5]]},blinks=[1.2,2.3])
    rig3(X,ost=lambda t:T_(*pos(t))@P(V((-2.2,.2,0)).lerp(V((-.50,-.10,.02)),g(t,0)),16+20*g(t,0),8*g(t,0)),hen=lambda t:T_(*pos(t))@T_(*V((.3,-1.0,1.7)).lerp(V((0,-.02,.62)),g(t,1)))@Matrix.Rotation(-.12,4,'Z'),pen=lambda t:T_(*pos(t))@P(V((2.1,.2,0)).lerp(V((.48,-.12,-.10)),g(t,2)),-24,8,14),flapk=lambda t:.8*(1-g(t,1))+.05,look=dict(ost=lambda t:(0,0,22),hen=lambda t:(14*sm(1.9,2.1,t),0,0)),run=lambda t:1-.7*g(t,0))
def S22B(X):
    """close: his face between an ostrich and a penguin, with a hen on his head"""
    wind(X,seed=23,box=(1.6,-.6,4.,2.))
    A.sky(); X.world(**fall(480,58,(150,60))); D=1.85; pos=lambda t:V((0,0,-.5*30*max(0,t-D)**2)); X.cam([[0,(.02,-2.05,.60)],[1.30,(.02,-1.95,.61)],[1.62,(.02,-1.38,.66)],[2.3,(.02,-1.34,.66)]],[[0,(0,0,.62)],[1.30,(0,0,.62)],[1.62,(0,0,.66)],[2.3,(0,0,.66)]],37); X.clouds([((-50,110,10),80,1),((60,160,-50),100,3)],slide=(0,0,40))
    look=lambda t:(pos(t)+V((0,-5,.7)).lerp(V((-1.0,-.75,-.10)),sm(.20,.42,t)).lerp(V((1.0,-.75,-.25)),sm(.72,1.0,t)).lerp(V((0,-6,.65)),sm(1.32,1.52,t)),1.)
    hold(X,-1,D,pos,0,look=look,soot=.55,face={'brow_up':[[1.25,0],[1.5,.9]],'shock':[[1.6,0],[1.75,.7]]},blinks=[.62,1.40])
    rig3(X,ost=lambda t:T_(*pos(t))@P((-.50,-.10,.02+.01*sin(t*5)),36,8),hen=lambda t:T_(*pos(t))@T_(0,-.02,.62)@Matrix.Rotation(-.12,4,'Z'),pen=lambda t:T_(*pos(t))@P((.48,-.12,-.10),-24,8,14),flapk=lambda t:.05,run=.3,look=dict(ost=lambda t:(0,0,22-30*sm(1.4,1.6,t)),hen=lambda t:(20*sm(1.3,1.5,t),0,0)))
def S23(X):
    A.sky(); X.world(430,(60,40),slide=lambda t:V((0,0,95*t+18*t*t)),dens=1.); X.cam([[0,(.3,-1.2,6.6)],[2.2,(.1,-.8,5.2)]],[[0,(0,.25,0)],[2.2,(0,.1,0)]],25,shake=.35,roll=[[0,-10],[2.2,14]])
    pos=lambda t:V((0,0,0)); hold(X,-1,9,pos,0,look=lambda t:((0,-1.5,-6),.6),soot=.55)
    rig3(X,ost=lambda t:P((-.50,-.10,.02),36,8),hen=lambda t:T_(0,-.02,.62)@Matrix.Rotation(-.12,4,'Z'),pen=lambda t:P((.48,-.12,-.10),-24,8,14),flapk=lambda t:.9,run=1.)
ROLL=V((.0,-.62,.10))
def bigroll(): 
    import props as K; return K.maki('salmon')
CLING=dict(ost=(-.56,.16,-.02),hen=(0,-.02,.62),pen=(.58,.10,-.06))
def cling(X,pos=lambda t:V((0,0,0)),on=lambda t:True,look={},**k):
    """they hold on to him, whatever he is doing"""
    return rig3(X,ost=lambda t:T_(*pos(t))@P(V(CLING['ost'])+V((0,0,.012*sin(t*6))),30,8),hen=lambda t:T_(*pos(t))@T_(*CLING['hen'])@Matrix.Rotation(-.12,4,'Z'),pen=lambda t:T_(*pos(t))@P(V(CLING['pen'])+V((0,0,.012*sin(t*5))),-20,6,12),flapk=lambda t:.10,run=.35,on=on,look=look,**k)
def S24(X):
    wind(X,seed=24)
    A.sky(); X.world(**fall(330,50,(120,60))); X.cam([[0,(.30,-4.1,.62)],[2.7,(.22,-3.6,.58)]],[[0,(0,0,.42)],[2.7,(0,0,.42)]],31); X.clouds([((-50,110,10),80,3),((60,160,-50),100,1)],slide=(0,0,40))
    g=lambda t:sm(.35,.80,t); at=lambda t:V((.0,.32,-.1)).lerp(ROLL,g(t))+V((0,0,.01*sin(t*7)))
    X.person('s',Y.flail(2,.15,.5),lambda t:P((0,0,.02*sin(t*3)),0,-3),look=lambda t:(V((0,-3.8,.5)) if t>.8 else at(t),1.),soot=.55,hands=lambda t,s:{S:dict(at=at(t)+V((sx*.40,.10,-.12)),dir=(sx*-.25,-.85,.35),palm=(sx*-1,.0,.1),grip=20,pole=(sx*1,.3,-.5)) for S,sx in Y.SD},face={'brow_up':[[.7,0],[1.,.5]]},blinks=[.7,2.3])
    o=bigroll()
    for f in X.fr: t=X.T(f); X.key(o,T_(*at(t))@Matrix.Rotation(pi/2-.15,4,'X'),f,17.*max(.02,g(t)))
    cling(X,look=dict(ost=lambda t:(20*sm(.6,.9,t),0,26*sm(.6,.9,t)),hen=lambda t:(38*sm(.6,.9,t),0,0)))
def S25(X):
    """he does not hand it out. He eats it himself, all of it, in one go"""
    wind(X,seed=25)
    A.sky(); X.world(**fall(280,50,(120,60))); b=2.02; X.cam([[0,(.42,-2.35,.66)],[1.75,(.34,-1.95,.66)],[2.02,(.34,-1.95,.66)],[2.8,(0,-11.,1.4)]],[[0,(0,0,.52)],[1.9,(0,0,.58)],[2.8,(0,0,.3)]],33,shake=[[b,0],[b+.05,1.2],[2.8,.2]]); X.clouds([((-50,110,10),80,2),((60,160,-50),100,0)],slide=(0,0,40)); on=lambda t:t<b+.05
    k=lambda t:sm(.30,1.02,t); hx=lambda t:.40-.30*k(t)
    M0=V((0,-.16,.64))
    at=lambda t:V((0,-.62,.12)).lerp(V((0,-.42,.64)),sm(.0,.32,t)).lerp(M0,sm(.32,1.02,t))
    s=X.person('s',Y.still(),lambda t:P((0,0,0),0,-3),look=lambda t:(V((.0,-2.4,.70)).lerp(V((.3,-2.,.68)),sm(1.0,1.2,t)),1.),soot=.55,until=b+.05,face={'gape':[[.10,0],[.32,1.35],[.92,1.35],[1.06,0]],'chew':[[1.08,0],[1.18,1.],[1.30,.1],[1.42,1.],[1.54,.1],[1.66,.9],[1.76,0]],'brow_up':[[1.70,0],[1.84,.8]],'shock':[[1.80,0],[1.98,.7]]},blinks=[1.22],
        hands=lambda t,s:{S:dict(at=at(t)+V((sx*hx(t),.02,-.10-.03*k(t))),dir=(sx*-.35,-.60,.55),palm=(sx*-1,.1,.1),grip=20,pole=(sx*1,.3,-.6),w=1-sm(1.08,1.4,t)) for S,sx in Y.SD})
    o=bigroll()
    for f in X.fr: t=X.T(f); X.key(o,Matrix.Translation(at(t).lerp(s.mouth(t),sm(.45,1.02,t)))@Matrix.Rotation(pi/2-.05,4,'X')@Matrix.Rotation(1.6*k(t),4,'Z'),f,17.*max(.03,1-.96*k(t)),t<1.03)
    look=dict(ost=lambda t:(12,0,30*sm(.1,.3,t)),hen=lambda t:(40*sm(.1,.3,t),0,0)); cling(X,on=on,look=look)
    X.poof((0,0,.3),b,3.6,2,.8,60); X.poof((.9,-.5,.6),b+.08,2.6,1,.8,30); X.poof((-1.,-.4,-.1),b+.13,2.6,3,.8,30)
def whale(X,path,jaw=None,lid=lambda t:0.,up=lambda t:.28*sin(2*pi*.55*t),side=lambda t:0.,on=lambda t:True,sc=1.,fin=None):
    w=B.Whale(sc); fin=fin or (lambda t:14*sin(2*pi*.55*t+1))
    for f in X.fr: t=X.T(f); a=fin(t); j=jaw(t) if jaw else 0.; w.pose(f,path(t),on(t),lid=lid(t),jaw=(11*j,0,0),finL=(0,a,0),finR=(0,-a,0)); w.swim(f,up(t),side(t))
    return w
wt=lambda X:(lambda t:max(X.loud(k,t) for k in 'abt'))
SMFIN=lambda t:4+30*sin(2*pi*1.15*t)      # he flaps his fins the way he flapped his arms
RIDE=dict(ost=(.02,-7.0,0),hen=(-.85,-8.0,-14),pen=(.90,-7.9,16)); BIG=1.5      # on his forehead, in front of the topknot, where we can see them
def smwhale(X,path,jaw=None,**k):
    """Sushi Man, a whale"""
    f=B.Whale
    class SM(f):
        def __init__(s,size=1.): f.__init__(s,size,who='sushi')
        def pose(s,fr,M,on=True,sc=1.,lid=0.,**r): r['finL'],r['finR']=(0,-r['finL'][1],0),(0,-r['finR'][1],0); f.pose(s,fr,M,on,sc,max(.24,lid),**r)
    B.Whale=SM
    try: w=whale(X,path,jaw or (lambda t:X.loud('s',t)),**{'fin':SMFIN,**k})
    finally: B.Whale=f
    return w
def back(w,x,y): return w.prof(y)[1]*math.sqrt(max(0,1-(x/w.prof(y)[0])**2))
def riders(X,WM,w,look={},flapk=None,run=.12,size=1.,shift=0.,on=lambda t:True,hop=lambda t,i:0.,**k):
    """the three on his back, holding on"""
    def q(n,i,up):
        x,y,yaw=RIDE[n]; y+=shift; z=back(w,x,y); return lambda t:WM(t)@T_(x,y,z+.07+hop(t,i)+.02*sin(t*4+i*2))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(BIG,4)@T_(0,0,up)
    rig3(X,ost=q('ost',0,1.04),on=on,look=look,run=run); rig3(X,hen=q('hen',1,-.02),on=on,look=look,flapk=flapk or (lambda t:.12)); p=rig3(X,pen=q('pen',2,.46),on=on)['pen']
    for f in X.fr:       # the one who sleeps can talk, too
        l=X.loud('t',X.T(f))
        if l>0: p.piv['jaw'].rotation_euler=(math.radians(-34*l),0,0); p.piv['jaw'].keyframe_insert('rotation_euler',frame=f); p.piv['head'].rotation_euler=(math.radians(-8*l),0,0); p.piv['head'].keyframe_insert('rotation_euler',frame=f)
def S26(X):
    A.sky(); X.world(**fall(420,42,(150,60))); X.cam([[0,(-9,-25,4.6)],[3.4,(-7.0,-21.5,3.4)]],[[0,(0,0,1.0)],[3.4,(.3,-1.,.7)]],27,shake=[[0,.5],[.6,.05]]); X.clouds([((-90,190,10),120,3),((90,240,-50),140,1),((0,290,-130),170,2)],slide=(0,0,34))
    for i,(p,s) in enumerate((((0,0,0),8.5),((-6,-2,1.5),6.),((6,1,-1),6.5),((1,-4,3),5.5))): X.poof(p,-.55+.06*i,s,i+1,.8,24)
    g=lambda t:1-math.exp(-6*max(0,t+.1))*cos(9*max(0,t+.1))
    WM=lambda t:T_(0,0,-.3*sin(t*1.4))@Matrix.Rotation(-.55,4,'Z')@Matrix.Rotation(math.radians(7+4*sin(t*1.5)),4,'X')@Matrix.Rotation(math.radians(5*sin(t*1.9)),4,'Y')@Matrix.Scale(max(.05,g(t)),4)
    w=smwhale(X,WM,lid=lambda t:max(0,1-abs(t-1.75)/.14),up=lambda t:.35*sin(2*pi*1.0*t)); d=lambda t,i:9.*max(0,1-max(0,t-.15-.14*i)/.75)**2
    riders(X,WM,w,hop=d,flapk=lambda t:1-.85*sm(1.0,1.3,t),run=lambda t:1-.88*sm(1.0,1.3,t),look=dict(ost=lambda t:(26*sm(1.5,1.8,t),0,-10),hen=lambda t:(34*sm(1.6,1.9,t),0,0)))
def pole(X,frm,tip,L,sc=1.,kind='salmon',size=20.,on=lambda t:True):
    """one long chopstick, a string and the bait. frm(t), tip(t): its ends; L(t): length of string; returns where the salmon hangs"""
    wd=mat('Chopstick',(.50,.10,.05),.35,Coat_Weight=.6); g=mat('ChopEnd',(.02,.02,.02),.4); st=mat('String',(.85,.82,.74),.7); a=prim('cyl',V((0,0,0)),(1,1,1),wd,bevel=0,seg=16); a.data.transform(T_(0,0,.5)); s=prim('cyl',V((0,0,0)),(1,1,1),st,bevel=0,seg=8); s.data.transform(T_(0,0,-.5)); import props as K; n=K.sushi(kind)
    def bait(t): p=V(tip(t)); return p+V((.10*sin(t*2.6),.14*sin(t*2.1+1),-1)).normalized()*L(t)
    for f in X.fr:
        t=X.T(f); p,q=V(frm(t)),V(tip(t)); d=q-p; X.key(a,T_(*p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),f,(.05*sc,.05*sc,d.length),on(t)); b=bait(t); e=q-b; X.key(s,T_(*q)@e.to_track_quat('Z','Y').to_matrix().to_4x4(),f,(.018*sc,.018*sc,e.length),on(t)); X.key(n,T_(*b)@Matrix.Rotation(pi/2+.5*sin(t*1.3),4,'Z')@T_(0,0,-.012*size),f,size,on(t))
    return bait
def rider(X,WM,w,look,aim,tipL=4.6,soot=.55,**k):
    """he stands on its nose, holding the chopstick with both hands. WM(t): the whale's matrix; aim(t): where the tip points, in the whale's space"""
    st=lambda t:WM(t)@T_(0,-8.6,w.prof(-8.6)[1])@Matrix.Rotation(math.radians(8),4,'X')
    def feet(t): return st(t)@T_(0,.0,.90)
    hd=lambda t:(st(t)@V((.0,-.46,1.12))); dr=lambda t:(WM(t).to_3x3()@V(aim(t))).normalized()
    pose=lambda t:dict(arm={S:((sx*.35,-.7,-.5),(sx*-.2,-.9,.1)) for S,sx in Y.SD},leg={S:((sx*.28,-.28,-1),(sx*.12,.32,-1)) for S,sx in Y.SD},spine=(8+2*sin(t*2),0),foot=-6)
    a=X.person('s',pose,feet,look=look,soot=soot,hands=lambda t,s:{'Right':dict(at=hd(t)-dr(t)*.16+st(t).to_3x3()@V((-.09,.05,-.02)),dir=st(t).to_3x3()@V((.75,-.55,.1)),palm=st(t).to_3x3()@V((.45,-.6,.3)),grip=66,pole=st(t).to_3x3()@V((-1,.1,-.6))),'Left':dict(at=hd(t)+dr(t)*.16+st(t).to_3x3()@V((.09,.05,-.02)),dir=st(t).to_3x3()@V((-.75,-.55,.1)),palm=st(t).to_3x3()@V((-.45,-.6,.3)),grip=66,pole=st(t).to_3x3()@V((1,.1,-.6)))},**k); return a,lambda t:hd(t)-dr(t)*.7,lambda t:hd(t)+dr(t)*tipL
def S27(X):
    """table service: he stands on its nose and turns to the big eye beside him"""
    A.sky(); X.world(**fall(330,30,(150,60))); X.cam([[0,(-7.6,-15.8,2.3)],[2.1,(-7.0,-15.2,2.2)]],[[0,(-1.0,-8.0,1.12)],[2.1,(-.95,-8.0,1.18)]],55); X.clouds([((90,190,10),130,3),((190,140,-40),140,1),((60,250,-90),170,2)],slide=(0,0,22))
    WM=lambda t:T_(0,0,.10*sin(t*1.6))@Matrix.Rotation(math.radians(5+1.5*sin(t*1.4)),4,'X')
    w=whale(X,WM,None,lid=lambda t:max(0,1-abs(t-1.0)/.12),up=lambda t:.25*sin(2*pi*.7*t),fin=lambda t:18*sin(2*pi*.9*t))
    aim=lambda t:V((-.35,-.90,.42)); a,fm,tp=rider(X,WM,w,lambda t:((-6.4,-12.2,2.5),1.),aim,4.4,blinks=[.15,1.95],face={'brow_up':[[.9,0],[1.2,.6]]}); pole(X,fm,tp,lambda t:.4+2.3*sm(0,.5,t),2.,'salmon',26.)
def S27B(X):
    A.sky(); X.world(**fall(330,30,(150,60))); X.cam([[0,(-11.5,-20.5,2.6)],[2.6,(-11,-19.8,2.5)],[5.4,(-9.8,-18.8,2.0)]],[[0,(-.6,-9,1.5)],[5.4,(-.9,-9.2,1.1)]],31); X.clouds([((90,190,10),130,3),((190,140,-40),140,1),((60,250,-90),170,2)],slide=(0,0,22))
    WM=lambda t:T_(0,0,.15*sin(t*1.6))@Matrix.Rotation(math.radians(5*(1-sm(4.4,5.2,t))+2*sin(t*1.4)),4,'X')@Matrix.Rotation(math.radians(3*sin(t*1.7)),4,'Y')
    w=whale(X,WM,wt(X),lid=lambda t:max([0]+[1-abs(t-b)/.12 for b in(.2,2.55,4.95)]),up=lambda t:.25*sin(2*pi*.7*t),fin=lambda t:18*sin(2*pi*.9*t))
    aim=lambda t:V((-.55,-.80,.30)); a,fm,tp=rider(X,WM,w,lambda t:(V((-3.5,-13,1)),.8),aim,4.4,blinks=[1.1,3.2]); pole(X,fm,tp,lambda t:.4+2.7*sm(.1,.9,t),2.,'salmon',26.)
    # its eye goes to the salmon: the whole eye turns a little
def towers(X,items):
    """tall neighbours, close to the camera, with proper windows"""
    for (x,y,z0,w,d,h,c) in items:
        m=mat('Tower%s'%(c,),c,.8); gl=mat('TowerGlass',(.05,.09,.14),.1,Coat_Weight=1.); prim('box',V((x,y,z0+h/2)),(w,d,h),m,bevel=.2); prim('box',V((x,y,z0+h+.4)),(w+1,d+1,.8),mat('TowerTop',(.35,.33,.31),.8),bevel=.1); prim('cyl',V((x+w*.2,y,z0+h+3)),(4,4,5),mat('Tank',(.30,.17,.09),.85),bevel=0); P_=[];F_=[]
        def q(o,u,v,a,b): k=len(P_); P_.extend([o+u*(-a)+v*(-b),o+u*a+v*(-b),o+u*a+v*b,o+u*(-a)+v*b]); F_.append((k,k+1,k+2,k+3))
        for lv in range(int(h/3.6)):
            zz=z0+2.+3.6*lv
            for i in range(int(w/3)): xx=x-w/2+1.7+3*i; [q(V((xx,y+s*(d/2+.03),zz)),V((s,0,0))*-1*-1,V((0,0,1)),.85,1.05) for s in(-1,1)]
            for i in range(int(d/3)): yy=y-d/2+1.7+3*i; [q(V((x+s*(w/2+.03),yy,zz)),V((0,s,0)),V((0,0,1)),.85,1.05) for s in(-1,1)]
        A.mesh('win',P_,F_,gl,False)
def S28(X):
    A.sky(); X.world(105,(0,0),fine=1); X.cam([[0,(-13,-64,19)],[3.4,(-18,-68,15)]],[[0,(0,12,0)],[1.7,(3,-10,0)],[3.4,(0,-44,1)]],48); X.clouds([((-60,420,60),190,3),((160,460,90),210,0),((330,400,50),180,4)])
    path=lambda t:V((9*sin(t*1.25-.3),24-21*t,.5*sin(t*1.5)))
    def WM(t): d=(path(t+.05)-path(t-.05)); yaw=math.atan2(d.x,-d.y); return T_(*path(t))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-.32*cos(t*1.25-.3+.9),4,'Y')
    w=smwhale(X,WM,up=lambda t:.42*sin(2*pi*.75*t),side=lambda t:-.35*sin(t*1.25+.3)); riders(X,WM,w,flapk=lambda t:.8)
    towers(X,((-31,-4,-105,20,20,112,(.55,.30,.22)),(33,-10,-105,22,20,118,(.70,.62,.50)),(-36,40,-105,20,24,128,(.42,.48,.54)),(37,42,-105,20,20,110,(.62,.40,.28)),(4,92,-105,26,22,122,(.72,.66,.56))))
    flock(X,lambda t:T_(-4+4*sin(t),path(t).y+3,8.5+.4*sin(t))@Matrix.Rotation(.1,4,'Z'),n=7,scale=3.0)
def S28B(X):
    """on his back: the three of them, the town going by"""
    A.sky(); X.world(118,(0,0),fine=1); g=lambda t:V((0,12-15*t,.25*sin(t*1.8))); WM=lambda t:T_(*g(t))@Matrix.Rotation(.09*sin(t*2.1),4,'Y')
    X.cam(lambda t:g(t)+V((-4.4+.3*t,-14.6,3.9)),lambda t:g(t)+V((.0,-7.2,2.75)),42); X.clouds([((60,420,30),170,3),((210,460,60),200,0),((-90,430,45),180,2)])
    w=smwhale(X,WM,up=lambda t:.42*sin(2*pi*.75*t)); riders(X,WM,w,flapk=lambda t:.9,look=dict(ost=lambda t:(-6,0,-20+26*sm(.9,1.2,t)),hen=lambda t:(-12,0,20*sin(t*2.4))),run=.25)
def S29(X):
    A.sky(); X.world(130,(-40,-330),fine=1); X.cam([[0,(.95,-6.3,1.62)],[2.0,(.88,-6.15,1.61)]],[[0,(-.10,0,1.36)],[2.0,(-.10,0,1.37)]],35); X.clouds([((60,240,30),110,0),((150,330,55),150,1),((210,420,18),130,4)]); balcony()
    WM=lambda t:T_(-9.3+4.5*t,17.,.2+.2*sin(t*2))@Matrix.Rotation(pi/2,4,'Z')@Matrix.Rotation(.10*sin(t*1.4),4,'Y')
    w=whale(X,WM,lambda t:.25,up=lambda t:.42*sin(2*pi*.75*t)); a,fm,tp=rider(X,WM,w,lambda t:((60,17,2),.8),lambda t:V((.1,-.95,.32)),4.6); pole(X,fm,tp,lambda t:2.4,2.4,'salmon',30.)
    granny(X,lambda t:(WM(t)@V((0,-8,1)),sm(.0,.4,t)),blinks=[.12,1.9],face={'smile':.25})
def S29B(X):
    """beside him, at the speed of the whale. The town goes by underneath"""
    A.sky(); X.world(118,(0,0),fine=1); g=lambda t:V((0,12-11*t,.25*sin(t*1.8))); WM=lambda t:T_(*g(t))@Matrix.Rotation(.05*sin(t*1.6),4,'Y')
    X.cam(lambda t:g(t)+V((-4.6+.2*t,-13.6,2.35)),lambda t:g(t)+V((-.30,-8.2,2.10)),66); X.clouds([((60,420,30),170,3),((210,460,60),200,0),((-90,430,45),180,2)])
    w=whale(X,WM,lambda t:.2,lid=lambda t:max(0,1-abs(t-.75)/.12),up=lambda t:.42*sin(2*pi*.75*t)); a,fm,tp=rider(X,WM,w,lambda t:(g(t)+V((0,-30,1)).lerp(V((-9,-15,2.2)),sm(.05,.3,t)*(1-sm(1.35,1.6,t))),1.),lambda t:V((.25,-.92,.32)),4.6,blinks=[.15,1.3]); pole(X,fm,tp,lambda t:2.4,2.4,'salmon',30.)
def S30(X):
    A.sky(); X.world(70,(560,0),fine=1); X.cam([[0,(-14,-35,8)],[2.6,(8,-37,7)]],[[0,(-14,0,3.2)],[1.2,(8,0,3)],[2.6,(33,0,-1)]],32); X.clouds([((420,520,60),230,3),((640,380,90),240,0)])
    def path(t): return V((-22+21*t,0,3+1.5*sin(t*2)-.0)) if t<1.4 else V((-22+21*t,0,3+1.5*sin(2.8)-7.5*(t-1.4)**2+3.*(t-1.4)))
    def WM(t): d=(path(t+.05)-path(t-.05)).normalized(); return T_(*path(t))@Matrix.Rotation(pi/2,4,'Z')@Matrix.Rotation(-math.asin(max(-1,min(1,d.z)))*-1*-1,4,'X')
    w=smwhale(X,WM,up=lambda t:.45*sin(2*pi*.8*t)); riders(X,WM,w,flapk=lambda t:.9)
    flock(X,lambda t:T_(-20+21*t,5,8.6+.4*sin(t))@Matrix.Rotation(pi/2,4,'Z'),n=7,scale=2.8)
def S31(X):
    A.sky(); A.sea(0,scale=.16,x0=-9000,strength=.35); X.cam([[0,(0,-56,8)],[2.9,(0,-50,7)]],[[0,(0,0,8)],[2.9,(0,0,6.5)]],27,shake=[[.62,0],[.70,1.0],[2.4,.1]]); X.clouds([((-260,900,130),330,3),((230,1000,170),360,0),((20,1200,90),420,2)]); hit=.62
    WM=lambda t:T_(-12+19*t,0,22-30*t-16*t*t)@Matrix.Rotation(pi/2,4,'Z')@Matrix.Rotation(math.radians(38+22*t),4,'X')
    on=lambda t:t<1.15; w=smwhale(X,WM,up=lambda t:.5,on=on); riders(X,WM,w,flapk=lambda t:1.,run=1.,on=on); A.splash((3,0,0),hit,X.fr,X.T,14.,820,2,.80); A.splash((-6,2,0),hit+.42,X.fr,X.T,8.,160,5,.85)
def rings(X): pass
def seawhale(X,pitch=-2.,z=-.15,**k):
    WM=lambda t:T_(0,0,z+.12*sin(t*1.3))@Matrix.Rotation(math.radians(pitch+1.2*sin(t*1.1)),4,'X'); return WM,smwhale(X,WM,up=lambda t:-.08+.08*sin(t*1.4),fin=lambda t:6*sin(t*1.5),**k)
def seated(X,WM,w,pl,quack=True):
    """the flock, on his back"""
    K=['mallard','yellow','gull','black','white','hen','white']; keep={0:'captain',1:'sweat',3:'wrest'}
    for i,(x,y) in enumerate(pl):
        q=lambda t,x=x,y=y,i=i:WM(t)@T_(x,y,back(w,x,y)+.32)@Matrix.Rotation((-.75,-.4,.3,-.9,.2,-.5,.6)[i],4,'Z')
        if K[i]=='gull': gull(X,q,wing=lambda t:False)
        else: Duck_(K[i],keep.get(i),3.0 if i==0 else 2.1,i).go(X,q,wing=lambda t:False,quack=(lambda t:X.loud('c',t)) if i==0 else None)
SIT=[(.05,-9.5),(-1.45,-3.7),(1.3,-3.6),(-.75,-2.4),(.6,-2.2),(-.15,-3.2),(1.1,-1.0)]
def S32(X):
    A.sky(); A.sea(0,scale=.30,x0=-9000,strength=.22); X.cam([[0,(-7.6,-18.6,5.6)],[4.0,(-6.8,-17.4,5.2)]],[[0,(-.1,-6.4,2.3)],[4.0,(-.1,-6.6,2.35)]],36); X.clouds([((90,420,50),150,3),((260,380,80),160,0),((330,250,40),150,2)])
    WM,w=seawhale(X,-3.,.10,lid=lambda t:max([.18]+[1-abs(t-b)/.14 for b in(1.6,3.3)])); seated(X,WM,w,SIT); riders(X,WM,w,look=dict(ost=lambda t:(16,0,12*sin(t*.9)),hen=lambda t:(0,0,-20+30*sin(t*1.1))))
    spout(X,lambda t:WM(t)@V((0,2.2,back(w,0,2.2))),2.75)
def spout(X,at,t0,n=70,h=4.2):
    r=random.Random(3); w=mat('Spray',(.90,.95,1.),.35,Subsurface_Weight=.3)
    for i in range(n):
        o=prim('sph',V((0,0,0)),(1,1,1),w,bevel=0,seg=10); d=r.uniform(0,.55); a=r.uniform(0,6.3); v=r.uniform(.7,1.05)*h*1.9; q=r.uniform(.1,.9)
        for f in X.fr: t=X.T(f)-t0-d; tt=max(0,t); p=at(X.T(f))+V((cos(a)*q*tt*1.6,sin(a)*q*tt*1.6,v*tt-5.5*tt*tt)); X.key(o,T_(*p),f,r.uniform(.05,.05)+.05*(i%4)/4,t>=0 and v*tt-5.5*tt*tt>-1.2)
def S33(X):
    """they look at him, and it dawns on them"""
    A.sky(); A.sea(0,scale=.30,x0=-9000,strength=.22); X.cam([[0,(-1.8,-15.6,4.0)],[4.2,(-1.4,-14.5,3.9)]],[[0,(.0,-7.4,3.42)],[4.2,(.0,-7.4,3.46)]],42); X.clouds([((90,420,50),150,3),((260,380,80),160,0),((180,520,40),190,5)])
    WM,w=seawhale(X,-3.,.10); seated(X,WM,w,SIT)
    dn=lambda a,b:(lambda t:sm(a,b,t)); h=dn(.10,.35); o=dn(1.15,1.4); u=dn(2.05,2.25)
    riders(X,WM,w,look=dict(hen=lambda t:(40*h(t)-34*u(t),0,-12+10*u(t)),ost=lambda t:(-4+44*o(t)-20*u(t),0,-4)),run=.0)
def S34(X):
    """his face. A long look. Blub."""
    A.sky(); A.sea(0,scale=.30,x0=-9000,strength=.22); X.cam([[0,(-8.4,-19.4,2.7)],[3.9,(-7.4,-17.6,2.5)]],[[0,(-.55,-8.0,2.45)],[1.2,(-.6,-8.0,2.42)],[2.0,(-1.1,-8.8,1.85)],[3.9,(-1.15,-8.9,1.8)]],[[0,35],[1.2,35.5],[2.0,45],[3.9,47]]); X.clouds([((90,420,50),150,3),((260,380,80),160,0),((180,520,40),190,5)])
    WM,w=seawhale(X,-9.,.05,lid=lambda t:max([.24]+[1-abs(t-b)/.17 for b in(.75,1.10)])); seated(X,WM,w,SIT); riders(X,WM,w,look=dict(hen=lambda t:(20,0,-10),ost=lambda t:(24,0,0)),run=.0)
    bub=mat('Bubble',(.85,.94,1.),.05,Coat_Weight=1.); r=random.Random(8)
    for i in range(16):
        o=prim('sph',V((0,0,0)),(1,1,1),bub,bevel=0,seg=20); t0=2.12+.055*i+r.uniform(0,.05); d=V((r.uniform(-.9,.4),r.uniform(-1.0,.0),r.uniform(.9,1.7))); s=r.uniform(.14,.42); x=r.uniform(-1.1,.6)
        for f in X.fr: t=X.T(f); u=max(0,t-t0); p=WM(t)@V((x,-10.75,-.25))+d*u*(1.3-.25*u)+V((.10*sin(u*9+i),0,0)); X.key(o,T_(*p),f,s*sm(0,.22,u),0<u<1.0+.05*i)
def S35(X):
    """one of the three has not been awake until now"""
    A.sky(); A.sea(0,scale=.30,x0=-9000,strength=.22); X.cam([[0,(-8.2,-17.6,2.6)],[3.75,(-7.6,-16.6,2.5)]],[[0,(-1.1,-8.3,1.0)],[3.75,(-1.1,-8.3,1.1)]],42); X.clouds([((90,420,50),150,3),((260,380,80),160,0),((180,520,40),190,5)])
    k=lambda t:sm(.98,1.22,t)-.06*sin(18*max(0,t-1.2))*math.exp(-7*max(0,t-1.2)); WM=lambda t:T_(0,0,.10+.12*sin(t*1.3))@Matrix.Rotation(math.radians(-12+1.2*sin(t*1.1)-2.5*sm(.95,1.2,t)*(1-sm(1.2,1.6,t))),4,'X')
    jaw=lambda t:max(X.loud('t',t),.28*sin(pi*min(1,max(0,t/.85)))); w=whale(X,WM,jaw,up=lambda t:-.08+.08*sin(t*1.4),lid=lambda t:max([.22-.12*sm(2.6,2.9,t)]+[1-abs(t-b)/.16 for b in(1.32,1.62,3.45)]),fin=lambda t:6*sin(t*1.5)); w.cups(X,WM,k)
