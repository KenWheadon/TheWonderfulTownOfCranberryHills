"""family24.py : the relatives, and Melikoi's office, for FAMILY STYLE, in ink. Metres, Z up, people face -Y, we look towards +Y.
MAKE the relatives, snap() a small photograph, lair() the office at 14 Brine Street, corridor() the door from outside, board() the wall with the string, cup(), album(), wallet(), plate24(), gunTag(), lawn() the memory."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,base,house as HO,store as F,arrest as A,scenes18 as Q18,form23 as FM
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
# ------------------------------------------------------------------ nobody here is a shrimp, but for the two from Fresh Pasta
def man(*a,**k): import noise as NO; return NO.man(*a,**k)
def uncle():
    import noise as NO; return PK.tache(man('caucasian',.5,'max','skin_middleage_caucasian_male.jpg','hair_short04',NO.CS(1),(.80,.80,.78),'eyes_brown.png','eyebrows_eyebrow008',{'head/head-round':.8,'stomach/stomach-pregnant-incr':.9},{'mouth-corner-puller':.5}),.085,.045)
def aunt(i):
    import noise as NO; q=((.85,'max','skin_old_caucasian_female.jpg','hair_elvs_reverse_french_braid_bun','eyebrows_eyebrow002',{'head/head-round':.9}),(.75,'min','skin_middleage_caucasian_female.jpg','hair_bob02','eyebrows_eyebrow004',{'head/head-rectangular':.5}))[i]
    h=man('caucasian',q[0],q[1],q[2],q[3],'outfit_female_elegantsuit01',((.05,.05,.06),(.75,.75,.74))[i],'eyes_green.png',q[4],q[5],{'mouth-corner-puller':.5},fem=True); return h
def cousin(i):
    import noise as NO; q=((.05,'average','skin_young_african_male.jpg','hair_short02',NO.CS(1),(.80,.80,.78),False,'african'),(.05,'average','skin_young_caucasian_female.jpg','hair_braid01','outfit_female_casualsuit01',(.05,.05,.06),True,'caucasian'),(.0,'max','skin_young_asian_male.jpg','hair_short01',NO.CS(2),(.16,.16,.17),False,'asian'))[i]
    return man(q[7],q[0],q[1],q[2],q[3],q[4],q[5],'eyes_brown.png','eyebrows_eyebrow011',{'head/head-oval':.4},{'mouth-corner-puller':.7},fem=q[6])
def gran(): return PK.PEOPLE['granny']()
MAKE=dict(mom=lambda:__import__('pasta').mom(),kid=lambda:__import__('pasta').kid(True),uncle=uncle,aunt1=lambda:aunt(0),aunt2=lambda:aunt(1),cousin1=lambda:cousin(0),cousin2=lambda:cousin(1),cousin3=lambda:cousin(2),gran=gran)
# ------------------------------------------------------------------ photographs
def cblue():
    from people import mat; return mat('CardBlue',(.02,.12,.50),.45)
def snap(at,w=.40,h=.48,kind='s',tilt=0,parent=None,y=0):
    """a photograph on the wall, front to -Y. kind: s him, m Melikoi, or the number of somebody who is not a shrimp"""
    g=root('snap',Tr(at)@Ry(tilt)); g.parent=parent; cube((0,0,0),(w,.010,h),'PkPaper','sn',g,bevel=0); cube((0,-.007,h*.03),(w*.86,.006,h*.80),'PkS' if kind in('s','m') else 'PkG','snb',g,bevel=0); z=-h*.33; k=w
    rods([((w/2*a,-.008,h/2*b),(w/2*c,-.008,h/2*d),.0035) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','sne',5,g)
    if kind=='e': return g      # nobody in it
    if kind in('s','m'):
        ball((0,-.014,z+k*.10),(k*.52,.016,k*.34),'PkPaper','snc',g); o=ball((0,-.022,z+k*.42),(k*.24,.016,k*.36),'PkR','snh',g)
        if kind=='m': o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(cblue())
        cube((0,-.030,z+k*.58),(k*.50,.008,k*.045),'PkK','snt',g,bevel=0); cube((0,-.030,z+k*.67),(k*.28,.008,k*.16),'PkK','snt',g,bevel=0)
    else:
        r=random.Random(kind); f=r.uniform(.8,1.25); ball((0,-.014,z+k*.10),(k*.56*f,.016,k*.36),r.choice(('PkPaper','PkK','PkS')),'snc',g); ball((0,-.020,z+k*.46),(k*.34*f**.5,.016,k*.40),'PkK','snh',g); ball((0,-.028,z+k*.43),(k*.27*f**.5,.014,k*.32),'PkPaper','snf',g); [ball((x*k*.06,-.037,z+k*.46),(k*.035,.008,k*.05),'PkK','sny',g,10) for x in(-1,1)]; kind%3==0 and ball((0,-.037,z+k*.37),(k*.16,.008,k*.05),'PkK','snm',g,10)
    return g
# ------------------------------------------------------------------ the office
BY=2.7; CO=(0,.95); JAR=(1.72,1.55); LAMP=(-1.28,1.35)
def walls(pics=1,win=1):
    LO.flat(-9,-9,9,BY,0,'HsFloor','lfl'); [LO.flat(-9,-9+.45*i-.005,9,-9+.45*i+.005,.002,'PkG','lbd') for i in range(26)]; cube((0,BY+.1,2),(18,.2,4),'HsPapB','lwal',bevel=0); cube((0,BY-.02,.45),(18,.04,.90),'HsWood','lwn',bevel=0); cube((0,BY-.04,.93),(18,.07,.07),'HsTrim','lrl',bevel=0)
    if win: cube((2.9,BY-.03,1.95),(1.4,.08,1.5),'HsTrim','lwf',bevel=0); cube((2.9,BY-.07,1.95),(1.22,.05,1.32),'PkK','lwp',bevel=0); [cube((2.9,BY-.12,1.36+.15*i),(1.26,.05,.045),'PkPaper','lbl',bevel=0) for i in range(9)]
    if pics:
        r=random.Random(4)
        for x in np.arange(-3.6,2.2,.56):
            for j,z in enumerate((1.36,2.00,2.62)): k=r.uniform(.84,1.12); snap((x+r.uniform(-.04,.04),BY-.01,z+r.uniform(-.04,.04)),.40*k,.48*k,'s',r.uniform(-5,5))
def lair(tag=0,rug=1,couch=1,desk=1,pics=1,win=1):
    """his office. The couch, the lamp, the rug and the cookie jar are the ones the robbers took"""
    walls(pics,win); rug and HO.rug(at=(0,-.25)); couch and F.oldcouch(Tr((*CO,0))); Q18.lamp_(Tr((*LAMP,.70))@S(1.)); cube((*LAMP,.02),(.30,.30,.04),'PkS','lft')
    if desk: cube((JAR[0]+.35,JAR[1]+.1,.74),(1.5,.72,.06),'PkK','ldt',bevel=.01); cube((JAR[0]+.35,JAR[1]+.1,.36),(1.38,.62,.72),'PkWood','ldb',bevel=.01); A.jar(Tr((JAR[0],JAR[1],.77))@S(1.25)); FM.phone((JAR[0]+.55,JAR[1],.77),-20,off=0)
    if tag: pricetag((CO[0]+.99,CO[1]-.42,.62),'AS IS $15',1.)
def pricetag(at,t,k=1.,yaw=0):
    g=root('ptag',Tr(at)@Rz(yaw)@Ry(-6)@S(k)); cube((0,0,-.14),(.30,.008,.22),'PkPaper','ptagc',g,bevel=.003); rods([((0,0,-.05),(0,.0,.10),.004)],'PkK','ptags',5,g); words('AS IS',(0,-.007,-.105),.080,'PkInk',parent=g,depth=.0004); words('$15',(0,-.007,-.208),.090,'PkInkR',parent=g,depth=.0004); return g
DX=(-.52,.52)
def corridor(open_=0):
    """the door of his office, from outside"""
    LO.flat(-9,-9,9,.9,0,'HsFloor','cfl'); [LO.flat(-9,-9+.45*i-.005,9,-9+.45*i+.005,.002,'PkG','cbd') for i in range(22)]; a,b=DX
    for x0,x1,z0,z1 in((-9,a,0,4.4),(b,9,0,4.4),(a,b,2.2,4.4)): cube(((x0+x1)/2,1.,(z0+z1)/2),(x1-x0,.2,z1-z0),'HsPapB','cw',bevel=0)
    for x0,x1 in((-9,a-.09),(b+.09,9)): cube(((x0+x1)/2,.88,.45),(x1-x0,.04,.90),'HsWood','cwn',bevel=0); cube(((x0+x1)/2,.86,.93),(x1-x0,.07,.07),'HsTrim','crl',bevel=0)
    for x in(a-.045,b+.045): cube((x,.88,1.13),(.09,.10,2.26),'HsTrim','cfr',bevel=0)
    cube((0,.88,2.245),(1.22,.10,.09),'HsTrim','cfr',bevel=0); g=root('cdoor',Tr((b,1.,0))@Rz(-95 if open_ else 0)); w=b-a; c=-w/2; [cube((c,0,z),(w,.05,h),'HsDoor','cleaf',g,bevel=0) for z,h in((.52,1.04),(2.09,.22))]; [cube((x,0,1.5),(.13,.05,.98),'HsDoor','cleaf',g,bevel=0) for x in(-w+.065,-.065)]; cube((c,0,1.5),(w-.24,.02,.96),'PkPaper','cglass',g,bevel=0); ball((-w+.07,-.06,1.0),.075,'HsSteel','cknob',g)
    if not open_: words('MELIKOI',(c,-.014,1.62),.165,'PkInk',parent=g); words('ALSO A DETECTIVE',(c,-.014,1.38),.075,'PkInk',parent=g)
    if open_: LO.flat(-4,1.1,4,3.4,0,'HsFloor','cfl2'); cube((0,3.4,2),(8,.1,4),'HsPapA','cback',bevel=0); r=random.Random(2); [snap((x,3.33,z),.36,.44,'s',r.uniform(-5,5)) for x in(-.55,-.10,.35,.8) for z in(1.0,1.55,2.1)]
def seesaw(a=13):
    """his end is down, and nobody is on the other"""
    g=root('seesaw',Tr((0,0,.50))@Ry(a)); cube((0,0,0),(3.0,.26,.06),'PkPaper','ssp',g,bevel=.01); [(rods([((x,-.13,.03),(x,-.13,.26),.018),((x,.13,.03),(x,.13,.26),.018),((x,-.13,.26),(x,.13,.26),.018)],'PkK','ssh',8,g)) for x in(-.92,.92)]; rods([((0,-.16,.46),(0,.16,.46),.05),((-.24,0,0),(0,0,.46),.035),((.24,0,0),(0,0,.46),.035)],'PkK','ssf',12)
# ------------------------------------------------------------------ one case
NODES=[(-2.55,2.72,1),(-1.75,3.02,'e'),(-.95,2.66,3),(.95,2.72,5),(1.75,3.04,'e'),(2.55,2.70,7),(-2.75,1.95,8),(-1.90,2.14,9),(1.90,2.12,10),(2.75,1.92,12),(-2.35,1.28,13),(-1.45,1.38,14),(1.45,1.36,15),(2.35,1.26,16),(0,3.06,18)]
def board(k=1.,strings=1):
    """every photograph they have, and string. Every string leads to somebody who is not a shrimp"""
    walls(0,0); y=BY-.05; r=random.Random(7); A_=(-.42,2.48); B=(.42,2.48)
    for x,z,n in NODES: snap((x,y,z),.44,.53,n,r.uniform(-6,6))
    snap((A_[0],y,A_[1]),.56,.68,'m',-3); snap((B[0],y,B[1]),.56,.68,'s',3)
    L=[((A_ if i%2==0 else B),(x,z)) for i,(x,z,n) in enumerate(NODES)]+[((NODES[a][0],NODES[a][1]),(NODES[b][0],NODES[b][1])) for a,b in((0,1),(1,2),(3,4),(4,5),(0,6),(6,10),(5,9),(9,13),(2,14),(14,3),(10,11),(12,13),(7,11),(8,12))]+[(A_,B)]
    if strings: P=lambda q:(q[0],y-.06,q[1]+.20); rods([(P(a),P(b),.014) for a,b in L],'PkR','string',6); [ball(P(q),.035,'PkR','pin') for q in{a for a,_ in L}|{b for _,b in L}]
# ------------------------------------------------------------------ small things
def cup(M=None,k=1.,fine=0):
    """a white cup, .10 high"""
    g=root('cup',(M or Matrix())@S(k)); n=14 if fine else 4; P=[(0,0),(.030,0)]+[(.030+.012*(i/n)**.7,.10*i/n) for i in range(1,n+1)]+[(.038,.10)]+[(.038-.010*(i/n),.10-.09*i/n) for i in range(1,n+1)]+[(0,.01)]; base.lathe(P,m('PkPaper'),48,'cupb',g,False); base.tube([(.040,0,.082),(.062,0,.078),(.070,0,.055),(.062,0,.030),(.036,0,.022)],.0055,m('PkPaper'),10,'cuph',g); return g
def table(at=(0,0),h=.74,w=1.3,d=.8,mt='PkWood'): x,y=at; cube((x,y,h-.025),(w,d,.05),mt,'tbt',bevel=.01); rods([((x+a*(w/2-.07),y+b*(d/2-.07),0),(x+a*(w/2-.07),y+b*(d/2-.07),h-.04),.026) for a in(-1,1) for b in(-1,1)],mt,'tbl',10)
def album(M,k=1.,pics=(1,2,3,5)):
    """open, in the plane of M, its front to -Y"""
    g=root('album',M@S(k)); cube((0,.010,0),(.62,.014,.34),'PkK','alb',g,bevel=.003); [cube((x,-.002,0),(.29,.010,.31),'PkG','alp',g,bevel=0) for x in(-.15,.15)]; [snap((x,-.012,z),.11,.13,n,t,g) for (x,z,t),n in zip(((-.21,.07,-4),(-.09,-.06,5),(.09,.07,3),(.21,-.06,-5)),pics)]; return g
def wallet(at,z1=.02,n=9,seed=3):
    """one photograph after another falls out of it, down to the floor"""
    at=V(at); cube(tuple(at),(.16,.03,.11),'PkK','wal',bevel=.008); r=random.Random(seed); z=at.z-.06; x,y=at.x,at.y-.01; i=0
    while z-.17>z1: snap((x+.012*(-1)**i,y-.02-.016*(i%2),z-.085),.14,.168,[1,2,3,5,6,7,8,9,10,12][i%10],r.uniform(-5,5)); z-=.172; i+=1
    for j in range(5): g=snap((0,0,0),.14,.168,[13,14,15,16,18][j],0); g.matrix_world=Tr((x+.14*j+.04,y-.12-.10*(j%2),z1+.012*j))@Rz(r.uniform(-30,30))@Rx(-82)
def fork(at,d,k=1.):
    """a fork whose tines end at `at`"""
    at=V(at); d=V(d).normalized(); x=d.cross(V((0,0,1))).normalized(); rods([(tuple(at-d*.05*k),tuple(at-d*.20*k),.0045*k)]+[(tuple(at-d*.05*k+x*q*.5),tuple(at+x*q),.0025*k) for q in(-.012*k,-.004*k,.004*k,.012*k)]+[(tuple(at-d*.05*k-x*.009*k),tuple(at-d*.05*k+x*.009*k),.004*k)],'PkS','fork',6)
def guntag(M,back=0):
    """the tag that has hung on his gun since the day he bought it, 1 wide. back: nothing on it"""
    g=root('gtag',M); P=[(-.5,-.30),(.34,-.30),(.5,-.14),(.5,.14),(.34,.30),(-.5,.30)]; n=len(P); base.mesh('gt',[(x,y,z) for y in(-.008,.008) for x,z in P],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m('PkPaper'),False,g); rods([((.40,-.012,0),(.40,-.009,0),.035)],'PkK','gth',20,g)
    rods([((P[i][0],-.010,P[i][1]),(P[(i+1)%n][0],-.010,P[(i+1)%n][1]),.006) for i in range(n)],'PkK','gte',5,g)
    if not back: words('HALF OFF',(-.06,-.012,.075),.155,'PkInkR',parent=g); words('SPAGHETTI GUN',(-.06,-.012,-.135),.088,'PkInk',parent=g)
    return g
# ------------------------------------------------------------------ the memory
def lawn(s=None):
    """a table on a lawn, and a house behind it. All of the house is dark: nobody can tell whose it is"""
    LO.flat(-60,-30,60,60,0,'HsGrass','lawn'); Y=7.; cube((0,Y+2,1.6),(7.2,4,3.2),'PkK','mh',bevel=0); base.mesh('mroof',[(-4.1,Y-.4,3.1),(4.1,Y-.4,3.1),(4.1,Y+4.4,3.1),(-4.1,Y+4.4,3.1),(-4.1,Y+2,5.6),(4.1,Y+2,5.6)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],m('PkK'),False)
    table((0,1.2),.78,2.6,.85,'PkG'); cube((0,.76,.62),(1.5,.02,.34),'PkPaper','ysg',bevel=.005); words('YARD SALE',(0,.745,.56),.20,'PkInk')
    import revolver as RV; g=RV.revolver(0); g.matrix_world=Tr((0,.98,.90))@Rz(90)@Ry(0)@S(1.9); g=guntag(Tr((.46,.80,.98))@Ry(-8)@S(.30)); rods([((.20,.95,.98),(.34,.80,.985),.004)],'PkK','gst',5)
    Q18.lamp_(Tr((-.95,1.3,1.10))@S(.45)); base.lathe([(0,.0),(.07,0),(.11,.12),(.05,.26),(.07,.31)],m('PkS'),30,'mvase').location=(.92,1.25,.78); cube((-.50,1.25,.86),(.30,.22,.16),'PkS','mbox',bevel=.01)
