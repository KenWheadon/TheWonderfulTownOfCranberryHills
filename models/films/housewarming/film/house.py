"""HOUSEWARMING: the Chief's front room with nothing in it but the marks of what was, and everything that is delivered to it.
room(door, burnt): the room. The back wall is at y=Y1 with the window in the middle and the front door at x=D0..D1, opening outwards
into the night. door(t) 0 shut .. 1 open. burnt 0..1: soot on everything, for after.
delivery(): the delivery man. stand(): the hot dog stand, without its umbrella (it is indoors), origin under its middle, long side along X,
sign towards -Y. pillow(), clipboard(): what he brings. Scorch marks on the floor are where the couch and the armchair stood."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, goods as GD, gear as G, sets2 as S2
from base import box, boxes, lathe, mesh, tube
from people import mat, prim, link, fabric
from setpieces import text
V=Vector; pi=math.pi
X0,X1,Y0,Y1,H=-3.1,3.1,-4.4,2.2,2.8; D0,D1=S2.DOOR; DX=(D0+D1)/2
COUCH=((-2.48,.15),(.98,2.15)); CHAIR=((-1.05,-1.55),(.92,.88))     # the marks: middle, size
BULB=V((0,.15,2.28))
def rounded(c,w,d,r,n=6,z=.0):
    """a rounded rectangle outline in XY, counter-clockwise"""
    r=min(r,w/2-.001,d/2-.001); P=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); P.append((c[0]+cx+r*math.cos(a),c[1]+cy+r*math.sin(a),z))
    return P
def scorch(c,s,seed=0,k=1.,z=.0016,name='scorch'):
    """a black mark on the floor the shape of what burned there: soft at the edge, darkest inside"""
    r=random.Random(seed); w,d=s
    for i,(g,a) in enumerate(((.20,.18),(.12,.34),(.05,.55),(-.02,.78),(-.12,.92))):
        P=[(x+r.uniform(-.015,.015),y+r.uniform(-.015,.015),z+.0004*i) for x,y,_ in rounded(c,w+2*g,d+2*g,.16+g)]; P.append((c[0],c[1],z+.0004*i)); n=len(P)-1
        m=mat('Scorch%d'%i,(.010,.008,.006),.95,Alpha=a*k); mesh(name,P,[(n,j,(j+1)%n) for j in range(n)],m,False)
def soot_wall(x,y0,y1,z1,k=1.,name='wsoot'):
    """the shadow a fire leaves going up a wall at x, between y0 and y1"""
    for i,(g,a) in enumerate(((.25,.15),(.14,.30),(.05,.48))):
        P=[];F=[]; n=16
        for j in range(n+1):
            u=j/n; y=y0-g+(y1-y0+2*g)*u; top=z1+g*1.5-.35*(2*u-1)**2*(z1-.4)
            P+=[(x+.002+.0004*i,y,0),(x+.002+.0004*i,y,top)]
        F=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(n)]; mesh(name,P,F,mat('WSoot%d'%i,(.012,.009,.007),.95,Alpha=a*k),False)
def room(door=0.,burnt=0.,bulb=True):
    w=S2.imgmat('HPaper',S2.paper(S2.ART+'paper_g.png',(44,84,74),(52,98,84),(170,140,72),(120,104,58)),1.5); fl=mat('HWood',(.17,.075,.030),.32,Coat_Weight=.25); tr=mat('HTrim',(.30,.15,.065),.40,Coat_Weight=.2)
    box((X0,Y0,-.1),(X1,Y1+3,0),fl); boxes([((X0,y,-.001),(X1,y+.006,.0015)) for y in np.arange(Y0,Y1,.14)],mat('HGap',(.04,.016,.008),.9)); boxes([((X0,Y1,0),(D0,Y1+.14,H)),((D1,Y1,0),(X1,Y1+.14,H)),((D0,Y1,2.12),(D1,Y1+.14,H)),((X0-.14,Y0,0),(X0,Y1,H)),((X1,Y0,0),(X1+.14,Y1,H)),((X0,Y0-.14,0),(X1,Y0,H))],w); box((X0,Y0,H),(X1,Y1,H+.1),mat('HCeil',(.42,.38,.30),.9))
    boxes([((X0,Y1-.03,0),(D0-.10,Y1,.18)),((X0,Y1-.03,.92),(D0-.10,Y1,.98)),((D0-.10,Y1-.04,0),(D0,Y1+.16,2.22)),((D1,Y1-.04,0),(D1+.10,Y1+.16,2.22)),((D0-.10,Y1-.04,2.12),(D1+.10,Y1+.16,2.23)),((X0,Y1-.06,2.62),(X1,Y1,2.72))],tr,'htrim',.006)
    boxes([((X0,Y0,0),(X0+.03,Y1,.18)),((X1-.03,Y0,0),(X1,Y1,.18))],tr,'hbase',.004)
    # the front door, hinged at D1, opening outwards. key(t) with door(t)
    hg=link(bpy.data.objects.new('hinge',None)); hg.location=(D1,Y1+.10,0); k=D1-D0-.02
    o=boxes([((0,-.0225,.01),(k,.0225,2.10)),((.10,-.031,1.15),(k-.12,.031,1.95)),((.10,-.031,.18),(k-.12,.031,1.0))],mat('HDoor',(.32,.050,.035),.35,Coat_Weight=.4),'hdoor',.008); o.parent=hg; o.location=(-k,0,0)
    for sy in(-1,1): q=prim('sph',V((-k+.08,sy*.05,1.02)),(.050,.030,.050),mat('Brass',(.80,.50,.16),.22,1.),bevel=0); q.parent=hg
    def swing(f,t): u=door(t) if callable(door) else door; hg.rotation_euler=(0,0,math.radians(-100*u)); hg.keyframe_insert('rotation_euler',frame=f)
    box((X0-6,Y1+3.0,-1),(X1+6,Y1+3.1,5),mat('HOut',(.010,.018,.050),.9,emit=.6)); box((D0-1.5,Y1+.14,-.1),(D1+1.5,Y1+3,0),mat('Porch',(.12,.10,.09),.8))
    l=bpy.data.lights.new('porch','POINT'); l.energy=55; l.color=(1,.78,.50); l.shadow_soft_size=.15; o=link(bpy.data.objects.new('porch',l)); o.location=(DX+.75,Y1+.55,2.35)
    # the window and the moon, no curtains
    box((-.62,Y1-.02,1.12),(.62,Y1-.01,2.32),mat('HSky',(.030,.060,.18),.5,emit=1.1)); prim('cyl',V((.30,Y1-.03,2.0)),(.20,.20,.01),mat('HMoon',(1,.96,.82),.5,emit=5),(pi/2,0,0),0,40); boxes([((-.70,Y1-.07,1.04),(.70,Y1,1.12)),((-.70,Y1-.07,2.32),(.70,Y1,2.40)),((-.70,Y1-.07,1.1),(-.62,Y1,2.35)),((.62,Y1-.07,1.1),(.70,Y1,2.35)),((-.02,Y1-.05,1.1),(.02,Y1,2.35)),((-.65,Y1-.05,1.70),(.65,Y1,1.74))],tr)
    # where the couch and the armchair used to be. Nobody looks at them
    scorch(*COUCH,1); scorch(*CHAIR,2); soot_wall(X0,COUCH[0][1]-1.0,COUCH[0][1]+1.0,1.55)
    # one bare bulb
    if bulb:
        tube([(BULB.x,BULB.y,H),(BULB.x,BULB.y,BULB.z+.09)],.004,mat('Flex',(.02,.02,.02),.6),6); prim('cyl',BULB+V((0,0,.075)),(.018,.018,.03),mat('Brass',(.80,.50,.16),.22,1.),bevel=0,seg=16)
        prim('sph',BULB,(.034,.034,.046),mat('BulbG',(1,.86,.6),.2,emit=7.*(1-.5*burnt)),bevel=0,seg=20)
        l=bpy.data.lights.new('bulb','POINT'); l.energy=110*(1-.45*burnt); l.color=(1,.80,.55); l.shadow_soft_size=.05; o=link(bpy.data.objects.new('bulb',l)); o.location=BULB-V((0,0,.06))
    if burnt:
        for x_ in(X0,): soot_wall(x_+.001,Y0,Y1,2.7,burnt*.9,'burnt')
        P=[(x,y,0) for x,y in((X0,Y1-.01),(X1,Y1-.01))];
        for i,(g,a) in enumerate(((.0,.35),(.4,.55),(.9,.75))): mesh('bsoot',[(X0,Y1-.012-.0004*i,0),(X1,Y1-.012-.0004*i,0),(X1,Y1-.012-.0004*i,H-g),(X0,Y1-.012-.0004*i,H-g)],[(0,1,2,3)],mat('BSoot%d'%i,(.012,.009,.007),.95,Alpha=a*burnt),False)
        scorch((-.1,.5),(4.6,3.4),9,.85*burnt,.0010,'bfloor')
    S2.world((.20,.30,.62),.16); G.area((-1.6,-3.6,2.6),(0,.6,.9),2.2,70,(.50,.64,1.)); G.area((.2,1.9,2.2),(0,.2,.6),.8,30,(.50,.68,1.))
    return swing
# ------------------------------------------------------------------ the delivery man and what he brings
def delivery():
    import uniform as U
    h=U.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg','hair_short04',U.CS3,(.25,.15,.055),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-rectangular':.4,'nose/nose-scale-horiz-incr':.3,'neck/neck-scale-horiz-incr':.2},{'mouth-corner-puller':-.15,'eye-left-closure':.15,'eye-right-closure':.15})
    U.cap(h,(.25,.15,.055),(.85,.62,.10)); U.dress(h,U.CS3,'PRONTO',(.95,.75,.20),belt=False,radio=False,badge=False,size=.030); return h
def pillow():
    """a throw pillow, 44 cm square, 14 thick, middle at the origin, faces towards -Y"""
    m=fabric('Pillow',(.62,.36,.05),.85,300,.35); n=24; P=[];F=[]
    for i in range(n+1):
        v=-pi/2+pi*i/n
        for j in range(n): u=2*pi*j/n; cu,su,cv,sv=math.cos(u),math.sin(u),math.cos(v),math.sin(v); s=lambda c,p=.35:math.copysign(abs(c)**p,c); P.append((.22*s(cu)*s(cv,.5),-.07*s(sv,.7)*(1-.35*(abs(s(cu))*abs(s(cv,.5)))),.22*s(su)*s(cv,.5)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(n) for j in range(n)]; o=mesh('pillow',P,F,m); o.modifiers.new('s','SUBSURF').levels=1
    b=prim('cyl',V((0,-.068,0)),(.018,.018,.008),mat('PilBtn',(.35,.18,.03),.6),(pi/2,0,0),0,16); e=GD.grp([o,b],'pillowg'); e.rotation_mode='QUATERNION'; return e
def clipboard():
    """held at its bottom edge, the board standing up, the paper towards -Y"""
    L=boxes([((-.115,-.004,0),(.115,.004,.32),0),((-.10,-.0055,.02),(.10,-.004,.27),1),((-.04,-.010,.275),(.04,-.002,.31),2)],[mat('Masonite',(.30,.17,.07),.6),mat('Paper',(.88,.87,.82),.8),mat('ClipM',(.70,.70,.72),.25,1.)],'clipb',.002)
    ink=mat('Ink',(.05,.05,.06),.6); I=[box((-.08,-.0058,z),(.08 if i%3 else .03,-.0056,z+.004),ink,'line') for i,z in enumerate(np.arange(.06,.25,.022))]
    e=GD.grp([L]+I,'clipboard'); e.rotation_mode='QUATERNION'; return e
def stand():
    """the hot dog stand of Second Opinion, without its umbrella: indoors. Returns the root to move"""
    import opinion as OP
    OP.CT=V((0,0,0)); _,objs=OP.catch(OP.cart); bpy.context.view_layer.update(); keep=[]
    for o in objs:
        if o.type=='LIGHT': bpy.data.objects.remove(o); continue
        if o.type=='MESH':
            zz=[(o.matrix_world@V(c)).z for c in o.bound_box]
            if max(zz)>1.30: bpy.data.objects.remove(o); continue
        keep.append(o)
    e=link(bpy.data.objects.new('stand',None)); e.rotation_mode='QUATERNION'
    for o in keep:
        if o.parent is None: M=o.matrix_world.copy(); o.parent=e; o.matrix_world=M
    return e
