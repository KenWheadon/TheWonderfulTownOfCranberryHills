"""grill22.py : the burger place of FLIPPED, for ink. Metres, Z up, people face -Y, we look towards +Y.
place() the building with a burger in its roof, kitchen() the inside, grill() the hot plate with its patties, patty() one of them, spatula(), tally() what he still owes, rule() the notice of the bank, lampover(), smoke(), papercap(), counter22(), booth(), window22() the drive-through."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,base,bank20 as BK,jobs21 as J
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4); GZ=.94
def papercap(M):
    """a folded paper hat: a tall band with two points, as in every burger place"""
    n=40; P=[]
    for k,(r,z) in enumerate(((.098,0),(.104,.085),(.090,.082),(.085,.02))):
        for i in range(n): a=2*pi*i/n; c,s=math.cos(a),math.sin(a); P.append(tuple(M@V((r*c*.82,r*s*1.28,z+(.045*abs(s)**3 if k in(1,2) else 0)))))
    F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(3*n+i for i in range(n))]; o=base.mesh('pcap',P,F,m('PkPaper'),False)
    Q=[(k*n+i) for k in(0,) for i in range(n)]; B=[tuple(M@V((r*math.cos(a)*.82,r*math.sin(a)*1.28,z))) for r,z in((.1035,.030),(.1045,.046)) for a in [2*pi*i/n for i in range(n)]]; b=base.mesh('pband',B,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m('PkR'),False); return [o,b]
# ------------------------------------------------------------------ the suspects
def patty(M,kind='raw',k=1.,name='patty'):
    """raw: red. done: dark, with the marks of the grill. burnt: black"""
    n=36; r0=random.Random(4); W=[1+.035*math.sin(3*a+1)+.025*math.sin(7*a) for a in [2*pi*i/n for i in range(n)]]; mt=dict(raw='PkR',done='PkG',burnt='PkK')[kind]; P=[];prof=((.0,0),(.060,0),(.070,.010),(.068,.022),(.056,.030),(0,.031))
    me=bpy.data.meshes.get('patty_'+kind)
    if me is None:
        P=[(r*w*math.cos(2*pi*i/n),r*w*math.sin(2*pi*i/n),z) for r,z in prof[1:-1] for i,w in enumerate(W)]; F=[(k_*n+i,k_*n+(i+1)%n,(k_+1)*n+(i+1)%n,(k_+1)*n+i) for k_ in range(3) for i in range(n)]+[tuple(range(n))[::-1],tuple(3*n+i for i in range(n))]; o=base.mesh('patty_'+kind,P,F,m(mt),False); me=o.data; me.name='patty_'+kind
        V_=[];F_=[]
        if kind=='raw': L=[((r0.uniform(-.040,.040),r0.uniform(-.040,.040)),r0.uniform(0,pi),.008) for _ in range(9)]
        else: L=[((0,q),0,.052*math.sqrt(1-(q/.056)**2)) for q in(-.034,-.012,.012,.034)]
        for (x,y),a,l in L: c,s=math.cos(a)*l,math.sin(a)*l; e=.0035 if kind!='raw' else .0025; u=(-math.sin(a)*e,math.cos(a)*e); i=len(V_); V_+=[(x-c-u[0],y-s-u[1],.0318),(x+c-u[0],y+s-u[1],.0318),(x+c+u[0],y+s+u[1],.0318),(x-c+u[0],y-s+u[1],.0318)]; F_.append((i,i+1,i+2,i+3))
        me.materials.append(m('PkPaper' if kind in('raw','burnt') else 'PkK')); nv=len(me.vertices); vs=[tuple(v.co) for v in me.vertices]+V_; fs=[tuple(p.vertices) for p in me.polygons]; me.clear_geometry(); me.from_pydata(vs,[],fs+[tuple(i+nv for i in f) for f in F_])
        for j,p in enumerate(me.polygons): p.material_index=int(j>=len(fs))
        me.update(); bpy.data.objects.remove(o)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=M@S(k); return o
def grill(L=4.,d=.95,at=(0,0),yaw=0,fat=1):
    """a hot plate of length L along x, its middle at `at`"""
    g=root('grill',Tr((*at,0))@Rz(yaw)); cube((0,0,.45),(L,d-.08,.86),'PkPaper','gbox',g,bevel=.01); cube((0,0,GZ-.045),(L+.06,d+.04,.07),'PkS','gtop',g,bevel=.01); cube((0,0,GZ-.006),(L-.06,d-.10,.010),'PkPaper','gplate',g,bevel=0); cube((0,0,.06),(L-.05,d-.14,.12),'PkK','gfoot',g,bevel=0)
    for i in range(int(L/.5)): x=-L/2+.25+.5*i; rods([((x,-d/2+.02,.70),(x,-d/2-.03,.70),.036)],'PkK','gknob',14,g)
    for i in range(1,int(L/2)): x=-L/2+2*i; rods([((x,-d/2+.035,.12),(x,-d/2+.035,.86),.006)],'PkK','gseam',5,g)
    return g
def row(L,d,nx,ny,at=(0,0),yaw=0,kind='raw',skip=(),k=1.,x0=0,done=0):
    """nx by ny patties. kind may be a function (i, j) -> kind or None"""
    M=Tr((*at,0))@Rz(yaw); r=random.Random(3); dx=L/nx; dy=d/ny; o=[]
    for i in range(nx):
        for j in range(ny):
            q=kind(i,j) if callable(kind) else kind
            if q: o.append(patty(M@Tr((-L/2+dx*(i+.5)+r.uniform(-.006,.006),-d/2+dy*(j+.5)+r.uniform(-.006,.006),GZ))@Rz(r.uniform(0,360)),q,k))
    return o
def spatula(grip,tip,k=1.,up=(0,0,1)):
    """from the hand to the front edge of the blade"""
    a,b=V(grip),V(tip); d=(b-a).normalized(); side=d.cross(V(up)).normalized(); n=side.cross(d); R_=Matrix((side,d,n)).transposed().to_4x4(); L=(b-a).length; g=root('spat',Tr(a)@R_); rods([((0,-.10*k,0),(0,.10*k,0),.017*k)],'PkK','sph',12,g); rods([((0,.10*k,0),(0,L-.17*k,.0),.008*k)],'PkS','spr',8,g); cube((0,L-.085*k,0),(.125*k,.17*k,.005),'PkPaper','spb',g,bevel=.001); [cube((x*k,L-.085*k,.003),(.010*k,.10*k,.003),'PkK','sps',g,bevel=0) for x in(-.035,0,.035)]; return g
def lampover(x,y,z=1.95,on=1,top=3.2,k=1.):
    base.lathe([(.03*k,.20*k),(.06*k,.19*k),(.20*k,0),(.185*k,.0),(.05*k,.17*k)],m('PkK'),32,'lsh').matrix_world=Tr((x,y,z)); ball((x,y,z+.03*k),.10*k,'PkR' if on else 'PkPaper','lbu'); rods([((x,y,z+.19*k),(x,y,top),.008)],'PkK','lco',6)
def smoke(P,seed=1,mt='PkPaper'):
    """round clouds: (x, y, z, r)"""
    r=random.Random(seed)
    for x,y,z,q in P:
        ball((x,y,z),(q*2,)*3,mt,'smk')
        for i in range(5): a=2*pi*i/5+r.random(); ball((x+q*.75*math.cos(a),y+.1*q,z+q*.55*math.sin(a)),(q*r.uniform(.9,1.3),)*3,mt,'smk')
def ten(M,w=.34):
    """a ten-dollar bill"""
    h=w*.46; o=cube((0,0,0),(w,h,.003),'PkPaper','ubill',bevel=0); bpy.context.view_layer.update(); o.matrix_world=M@o.matrix_world; g=root('ubillr',M); ball((0,0,.002),(h*.52,h*.62,.002),'PkG','ubillo',g,16)
    for sx in(-1,1): words('10',(sx*w*.36,-h*.16,.003),h*.46,'PkInk',(0,0,0),g)
    return o
# ------------------------------------------------------------------ on the walls
def tally(n,at,k=1.):
    g=root('tally',Tr(at)@S(k)); cube((0,0,0),(1.25,.10,.70),'PkK','tab',g,bevel=.02); cube((0,-.04,0),(1.10,.06,.55),'PkPaper','taf',g,bevel=0); words(str(n),(0,-.08,.0),.44,'PkInkR',parent=g); return g
def rule(at,k=1.,big=1):
    g=root('rule',Tr(at)@S(k)); cube((0,0,0),(2.7,.06,1.55),'PkK','rub',g,bevel=.01); cube((0,-.03,0),(2.56,.04,1.41),'PkPaper','ruf',g,bevel=0)
    for t,z,s,mt in(('ONE BURGER FLIPPED',.30,.215,'PkInk'),('IS ONE BURGER PAID',-.02,.215,'PkInkR'),('FIRST NATIONAL BANK',-.50,.105,'PkInk')): words(t,(0,-.055,z),s,mt,parent=g)
    rods([((-1.1,-.055,-.24),(1.1,-.055,-.24),.008)],'PkInk','rul',5,g); return g
def menu(at,k=1.):
    g=root('menu',Tr(at)@S(k)); cube((0,0,0),(3.4,.08,1.0),'PkK','meb',g,bevel=.01); words('BURGER',(-1.5,-.05,.05),.34,'LtW',parent=g,align='LEFT'); words('-$10.00',(1.5,-.05,.05),.34,'LtR' if 0 else 'LtW',parent=g,align='RIGHT'); [J.squig((-.75+1.5*i,-.05,-.28),1.1,.07,'PkPaper',g) for i in range(2)]; return g
BY=3.1
def kitchen(n=450,rul=1,tal=1,blue=None,dirty=0,hood=1,w=9.):
    LO.flat(-14,-12,14,BY,0,'PkPaper','kfloor'); [LO.flat(i*.6-.006,-12,i*.6+.006,BY,.003,'PkG','kl') for i in range(-18,19)]; [LO.flat(-12,j*.6-.006,12,j*.6+.006,.003,'PkG','kl') for j in range(-18,6)]
    cube((0,BY+.1,2.5),(28,.2,5.),'HsPapA','kwall',bevel=0); [rods([((-14,BY-.004,z),(14,BY-.004,z),.006)],'PkG','ktl',4) for z in np.arange(.3,4.8,.3)]; [rods([((x+(.15 if i%2 else 0),BY-.004,.3*i),(x+(.15 if i%2 else 0),BY-.004,.3*i+.3),.006) for i in range(1,16)],'PkG','ktl',4) for x in np.arange(-9,9.1,.6)]
    cube((0,BY-.03,.15),(28,.06,.30),'PkK','kskirt',bevel=0)
    if rul: rule((-1.9,BY-.05,2.75),.95)
    if tal: tally(n,(1.9,BY-.06,2.80),1.1)
    cube((-4.1,BY-.45,1.05),(1.5,.8,2.1),'PkS','fridge',bevel=.02); rods([((-3.5,BY-.90,.8),(-3.5,BY-.90,1.5),.02)],'PkK','frh',8); cube((3.9,BY-.40,.48),(1.9,.75,.96),'PkS','sink',bevel=.02); rods([((3.9,BY-.15,.96),(3.9,BY-.15,1.35),.02),((3.9,BY-.15,1.35),(3.9,BY-.45,1.35),.02)],'PkK','tap',8)
def booth(at=(0,0)):
    g=root('booth',Tr((*at,0))); cube((0,0,.72),(1.9,.85,.05),'PkPaper','bot',g,bevel=.01); cube((0,0,.69),(1.94,.89,.03),'PkK','bot',g,bevel=.0); rods([((0,0,0),(0,0,.69),.05)],'PkS','bol',12,g); rods([((0,0,0),(0,0,.03),.28)],'PkK','bol',24,g); return g
# ------------------------------------------------------------------ the building
def crashsign(M,k=1.):
    g=root('csign',M@S(k)); cube((0,0,0),(6.4,.16,1.9),'PkK','csb',g,bevel=.03); words('WE CRASHED OUT!',(0,-.10,.18),.66,'LtW',parent=g); words('EVERYTHING BASICALLY FREE',(0,-.10,-.38),.335,'LtW',parent=g); words('(please)',(0,-.10,-.74),.26,'LtW',parent=g); return g
def place(night=0,door=0,Y=2.2,burger=1):
    """a low white box with a red awning, and the burger that crashed in its roof"""
    import food as FD
    LO.flat(-40,-30,40,40,0,'TnRoad','lot'); LO.flat(-6,-.2,6,Y,.10,'TnWalk','pw'); cube((0,-.2,.05),(12,.12,.14),'PkPaper','kerb',bevel=.01)
    cube((0,Y+3,1.75),(11,6,3.5),'TnWall','bp',bevel=0); cube((0,Y+2.9,3.55),(11.4,6.5,.22),'PkK','bpr',bevel=.01); cube((0,Y-.01,.25),(11,.06,.5),'PkK','bps',bevel=0)
    for x,w in((-3.4,3.4),(3.0,2.6)): cube((x,Y-.02,1.55),(w+.16,.08,1.66),'PkK','wfr',bevel=0); cube((x,Y-.05,1.55),(w,.06,1.50),'TnGlass' if not night else 'PkPaper','wgl',bevel=0); [cube((x+w*q,Y-.08,1.55),(.06,.05,1.5),'PkK','wmu',bevel=0) for q in(-.17,.17)]
    cube((.05,Y-.02,1.25),(1.35,.08,2.3),'PkK','dfr',bevel=0); cube((.05,Y-.05,1.22),(1.15,.06,2.15),'TnGlass' if not night else 'PkPaper','dgl',bevel=0); rods([((.45,Y-.12,1.0),(.45,Y-.12,1.5),.02)],'PkK','dha',8)
    for i in range(22): x=-5.5+i*.5; base.mesh('awn',[(x,Y-.05,2.95),(x+.5,Y-.05,2.95),(x+.5,Y-.95,2.50),(x,Y-.95,2.50),(x,Y-.95,2.34),(x+.5,Y-.95,2.34)],[(0,1,2,3),(3,2,5,4)],m('PkR' if i%2 else 'PkPaper'),False)
    crashsign(Tr((-1.6,Y-.25,4.72))@Ry(3),1.); rods([((x,Y-.1,3.6),(x,Y-.1,4.0),.05) for x in(-4.2,1.0)],'PkK','csp',8)
    if burger:
        b=FD.burger(True); b.name='bigburger'; b.matrix_world=Tr((3.6,Y+1.3,3.75))@Ry(24)@Rx(-10)@S(21); r=random.Random(3)
        for i in range(12): a=2*pi*i/12; q=1.55+r.uniform(-.1,.3); cube((3.6+q*math.cos(a),Y+1.3+q*math.sin(a),3.72),(r.uniform(.3,.6),r.uniform(.2,.4),.10),'PkK','shard',rot=(r.uniform(-50,50),r.uniform(-50,50),r.uniform(0,180)),bevel=0)
def window22(s=None,Y=1.2,x=.55):
    """the drive-through: the side wall, a window with a shelf, a light in it, a menu board"""
    LO.flat(-40,-30,40,Y,0,'TnRoad','lane'); LO.flat(-3,-3.2,14,-3.12,.004,'PkPaper','ll'); a,b,lo,hi=x-.85,x+.85,1.06,2.35
    for q in(((a-10)/2+a/2-0,Y+.1,2.0,(a+10),4.0),): cube(((a-10)/2,Y+.1,2.),(a+10,.2,4.),'TnWall','w1',bevel=0)
    cube(((b+10)/2,Y+.1,2.),(10-b,.2,4.),'TnWall','w2',bevel=0); cube((x,Y+.1,lo/2),(b-a,.2,lo),'TnWall','w3',bevel=0); cube((x,Y+.1,(hi+4)/2),(b-a,.2,4-hi),'TnWall','w4',bevel=0)
    cube((x,Y-.12,lo),(b-a+.24,.50,.07),'PkK','shelf',bevel=.01); [cube((q,Y-.02,(lo+hi)/2),(.10,.28,hi-lo),'PkK','wf',bevel=0) for q in(a,b)]; cube((x,Y-.02,hi),(b-a+.2,.28,.10),'PkK','wf',bevel=0)
    cube((x,Y+2.2,2.),(6,.1,4.),'PkPaper','inn',bevel=0); LO.flat(a-3,Y+.2,b+3,Y+2.2,.01,'PkPaper','inf')
    for i in range(9): q=x-1.35+i*.3; base.mesh('awn',[(q,Y-.0,2.95),(q+.3,Y-.0,2.95),(q+.3,Y-.75,2.62),(q,Y-.75,2.62),(q,Y-.75,2.48),(q+.3,Y-.75,2.48)],[(0,1,2,3),(3,2,5,4)],m('PkR' if i%2 else 'PkPaper'),False)
    cube((0,Y+.02,4.05),(24,.5,.16),'PkK','cap',bevel=0)
