"""news30.py : Melikoi's mother's room and the old newspapers of OLD NEWS, for ink. Metres, Z up, people face -Y, we look towards +Y.
robin() the masked shrimp, room30() her room, glasses() on her nose or anywhere, toaster(), toygun() with its flag, sheet30() a whole front page with a scene behind the hole for its photograph, smallpaper() one that somebody holds, box30() the box they were in, roofs() the town at night."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,biz28 as BZ,family24 as FY,house as HO,mother27 as M7
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
from biz28 import squig
pi=math.pi; S=lambda k:Matrix.Scale(k,4); BY=FY.BY; TH=.74
def robin():
    """a shrimp, a mask, a hat with a feather. Everything on him is grey: he is only ever a photograph"""
    import pasta as PA,shrimp_fp as SF
    h=SF.shrimp(hat=False); c=h.crown; e=h.eye; n=set(bpy.data.objects)
    for s in(-1,1): ball(tuple(e+V((s*.052,-.012,.0))),(.105,.075,.060),'PkK','msk')
    rods([(tuple(e+V((-.095,.0,0))),tuple(e+V((-.085,.115,.005))),.014),(tuple(e+V((.095,.0,0))),tuple(e+V((.085,.115,.005))),.014),(tuple(e+V((-.085,.115,.005))),tuple(e+V((.085,.115,.005))),.014)],'PkK','msk',8)
    [ball(tuple(e+V((s*.060,-.050,.0))),(.040,.018,.030),'PkPaper','mse') for s in(-1,1)]
    k=1.45; a=c+V((0,0,-.030)); P=[(-.105,.07,0),(.105,.07,0),(.10,-.06,0),(0,-.17,.01),(-.10,-.06,0),(0,.045,.135),(0,-.07,.085)]; o=base.mesh('rhat',[tuple(a+V(p)*k) for p in P],[(0,1,5),(1,2,6,5),(2,3,6),(3,4,6),(4,0,5,6),(4,3,2,1,0)],m('PkPaper'),False); rods([(tuple(a+V(p)*k),tuple(a+V(q)*k),.011) for p,q in((P[0],P[1]),(P[1],P[2]),(P[2],P[3]),(P[3],P[4]),(P[4],P[0]))],'PkK','rhb',6)
    f0=a+V((.085,.03,.03))*k; f1=a+V((.15,.16,.25))*k; d=(f1-f0); s_=V((.02,-.03,0)).normalized()*.035; fe=base.mesh('rfe',[tuple(f0),tuple(f0+d*.45+s_),tuple(f1),tuple(f0+d*.45-s_)],[(0,1,2,3)],m('PkPaper'),False); t=fe.modifiers.new('t','SOLIDIFY'); t.thickness=.008; rods([(tuple(f0),tuple(f1),.005)],'PkK','rfq',5)
    O=[o for o in bpy.data.objects if o not in n]; bpy.context.view_layer.update(); h.rigid('Head',O,'rhat')
    for n_,o in h.parts.items():
        for i,q in enumerate(o.data.materials):
            if q and q.name.startswith('ShrimpShell'): o.data.materials[i]=m('PkG')
    return h
def eyes_(a): import mel; return mel.eyes(a,0)
def glasses(M,k=1.): 
    """round and dark. In the plane XZ, its front to -Y"""
    g=root('gls',M@S(k)); [rods([((s*.062,-.006,0),(s*.062,.006,0),.052)],'PkK','gll',28,g) for s in(-1,1)]; rods([((-.018,0,.01),(.018,0,.01),.008),((-.112,0,.01),(-.125,.14,.02),.007),((.112,0,.01),(.125,.14,.02),.007)],'PkK','glr',8,g); return g
def wears(a,low=0):
    """her glasses, on her. low: on the tip of her nose, and she looks over them"""
    L=[V(q) for q in eyes_(a)]; c=(L[0]+L[1])/2; x=(L[1]-L[0]); w=x.length; x.normalize(); y=V((0,0,1)).cross(x).normalized(); z=x.cross(y); c=c-y*(.055+.02*low)-z*(.07*low); M=Matrix.Translation(c)@Matrix((x,y,z)).transposed().to_4x4(); return glasses(M,w/.124*1.05)
# ------------------------------------------------------------------ her room
def room30(win=1,pics=1):
    """upstairs: wallpaper with stripes, a lace curtain, pictures of him at every age"""
    LO.flat(-9,-9,9,BY,0,'HsFloor','lfl'); [LO.flat(-9,-9+.45*i-.005,9,-9+.45*i+.005,.002,'PkG','lbd') for i in range(26)]; cube((0,BY+.1,2),(18,.2,4.4),'HsPapB','lwal',bevel=0); [cube((x,BY-.004,2.5),(.10,.01,3.2),'HsPapA','lst',bevel=0) for x in np.arange(-6,6,.34)]; cube((0,BY-.02,.45),(18,.04,.90),'HsWood','lwn',bevel=0); cube((0,BY-.04,.93),(18,.07,.07),'HsTrim','lrl',bevel=0)
    if win:
        x=-1.75; cube((x,BY-.03,1.95),(1.1,.08,1.4),'HsTrim','lwf',bevel=0); cube((x,BY-.07,1.95),(.94,.05,1.24),'PkK','lwp',bevel=0); rods([((x,BY-.10,1.33),(x,BY-.10,2.57),.02),((x-.47,BY-.10,1.95),(x+.47,BY-.10,1.95),.02)],'PkPaper','lwx',6); [base.mesh('crt',[(x+s*.62,BY-.14,2.75),(x+s*.20,BY-.14,2.75),(x+s*.34,BY-.14,1.9),(x+s*.46,BY-.14,1.25),(x+s*.64,BY-.14,1.25)],[(0,1,2,3,4)],m('PkPaper'),False) for s in(-1,1)]; rods([((x-.75,BY-.15,2.75),(x+.75,BY-.15,2.75),.022)],'PkK','cro',8)
    if pics: [FY.snap((x,BY-.02,z),.38,.46,'m',t) for x,z,t in((.55,2.12,-3),(1.15,2.26,2),(1.75,2.08,-2),(.85,1.50,3),(1.48,1.52,-3),(2.35,2.2,3),(2.15,1.52,2))]
def table30(x=0,y=-.15,w=1.9,d=.75): FY.table((x,y),TH,w,d); r=.5*w; base.mesh('doi',[(x+.30*math.cos(a)*(1+.10*(i%2)),y+.20*math.sin(a)*(1+.10*(i%2)),TH+.004) for i,a in enumerate(np.linspace(0,2*pi,41)[:-1])],[tuple(range(40))],m('PkPaper'),False)
def toaster(x,y,z=TH,k=1.): cube((x,y,z+.11*k),(.34*k,.20*k,.20*k),'PkPaper','tst',bevel=.03); cube((x,y,z+.012*k),(.35*k,.21*k,.025*k),'PkK','tst',bevel=.004); [cube((x,y+s*.04*k,z+.212*k),(.24*k,.022*k,.008),'PkK','tss',bevel=0) for s in(-1,1)]; [cube((x+.0,y+s*.04*k,z+.25*k),(.20*k,.016*k,.10*k),'PkS','tsb',bevel=.006) for s in(-1,1)]; cube((x+.175*k,y,z+.14*k),(.03,.03,.02),'PkK','tsl',bevel=0)
def toygun(M,k=1.,flag=0):
    """a fat toy with a cork colour barrel, and what comes out of it. The barrel points to -X"""
    g=root('toy',M@S(k)); rods([((-.16,0,.0),(.07,0,.0),.026),((-.175,0,0),(-.150,0,0),.036)],'PkK','toy',16,g); ball((.01,0,0),(.11,.07,.085),'PkPaper','toy',g); rods([((.05,0,-.01),(.10,0,-.14),.026)],'PkPaper','toy',12,g); rods([((.005,0,-.045),(.01,0,-.075),.008),((.01,0,-.075),(.05,0,-.075),.008)],'PkK','toy',6,g); ball((.02,-.036,0),(.035,.012,.035),'PkR','toy',g)
    if not flag: rods([((-.215,0,0),(-.172,0,0),.024)],'PkWood','toc',14,g)
    if flag: rods([((-.175,0,0),(-.36,0,0),.006)],'PkK','tof',6,g); P=[(-.35,-.004,.01),(-.35,-.004,-.20),(-.08,-.004,-.20),(-.08,-.004,.01)] if 0 else [(-.62,-.004,.085),(-.34,-.004,.085),(-.34,-.004,-.125),(-.62,-.004,-.125)]; base.mesh('tofl',P,[(0,1,2,3)],m('PkPaper'),False,g); rods([(P[i],P[(i+1)%4],.005) for i in range(4)],'PkK','tofe',5,g); words('BANG',(-.48,-.012,-.022),.095,'PkInkR',parent=g)
    return g
# ------------------------------------------------------------------ the papers
NAME='THE CRANBERRY HILLS CLASSIFIEDS'
def sheet30(head,sub=None,hole=(-1.18,1.18,.42,2.42),size=.40,small=None):
    """a front page, 3.2 wide and 4.6 high, from z -1.5 to 3.1. Whatever stands at y 0 or behind is its photograph"""
    B4=set(bpy.data.objects); x0,x1,z0,z1=hole; y=-.62; W,Z0,Z1=1.6,-1.55,3.55
    def ring(y,a,b,c,d,mt,n): base.mesh(n,[(a,y,c),(b,y,c),(b,y,d),(a,y,d),(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m(mt),False)
    ring(y,-W,W,Z0,Z1,'PkPaper','nws'); ring(y+.03,-6,6,-7,9,'PkWood','nwt')
    rods([((a,y-.01,c),(b,y-.01,d),.012) for a,c,b,d in((x0,z0,x1,z0),(x1,z0,x1,z1),(x1,z1,x0,z1),(x0,z1,x0,z0))]+[((a,y-.01,c),(b,y-.01,d),.010) for a,c,b,d in((-W,Z0,W,Z0),(W,Z0,W,Z1),(W,Z1,-W,Z1),(-W,Z1,-W,Z0))],'PkK','nwe',5)
    words(NAME,(0,y-.02,Z1-.24),.142,'PkInk'); rods([((-W+.12,y-.012,Z1-.38),(W-.12,y-.012,Z1-.38),.006),((-W+.12,y-.012,Z1-.42),(W-.12,y-.012,Z1-.42),.006)],'PkInk','nwl',5); words(head,(0,y-.02,z1+(Z1-.42-z1)/2+.0),size,'PkInk')
    sub and words(sub,(0,y-.02,z0-.17),.13,'PkInk'); q=random.Random(len(head))
    for c in(-1.05,0,1.05):
        z=z0-(.46 if sub else .22)
        while z>Z0+.15: squig(c,.86,z,y-.015,1,'PkInk',q.randrange(999),None,.006); z-=.135
    if small:
        k,z=small; bpy.context.view_layer.update(); M=Matrix.Translation((0,y,z))@S(k)@Matrix.Translation((0,-y,-(z0+z1)/2))
        for o in set(bpy.data.objects)-B4:
            if o.parent is None: o.matrix_world=M@o.matrix_world
def smallpaper(M,k=1.,head='NEWS',back=0):
    """one that somebody holds: .62 wide. back: the side we do not read"""
    g=root('spp',M@S(k)); cube((0,0,0),(.66,.008,.90),'PkPaper','spp',g,bevel=0); rods([((a*.33,-.006,b*.45),(c*.33,-.006,d*.45),.005) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]+([((0,-.006,-.45),(0,-.006,.45),.003)] if back else []),'PkK','spe',5,g); q=random.Random(5)
    if not back: words(head,(0,-.010,.31),.105,'PkInk',parent=g); cube((0,-.006,.06),(.50,.008,.34),'PkS','spf',g,bevel=0); ball((0,-.014,.04),(.13,.012,.24),'PkK','spm',g); cube((0,-.014,-.08),(.20,.010,.08),'PkK','spm',g,bevel=0); ball((-.01,-.014,.16),(.16,.012,.06),'PkK','spm',g)
    for c in((-.16,.16) if not back else (-.165,.165)):
        for z in(np.arange(-.18,-.42,-.05) if not back else np.arange(.38,-.42,-.055)): squig(c,.24,z,-.008,1,'PkInk',q.randrange(99),g,.0035)
    return g
def box30(x,y,z=TH,k=1.,papers=1):
    g=root('bx3',Tr((x,y,z))@S(k)); cube((0,0,.12),(.56,.42,.24),'PkWood','bx3',g,bevel=0); cube((0,-.0,.235),(.50,.36,.02),'PkK','bx3',g,bevel=0); [base.mesh('bxf',P,[(0,1,2,3)],m('PkWood'),False,g) for P in([(-.28,-.21,.24),(.28,-.21,.24),(.30,-.36,.14),(-.30,-.36,.14)],[(-.28,-.21,.24),(-.28,.21,.24),(-.42,.24,.16),(-.42,-.24,.16)],[(.28,-.21,.24),(.28,.21,.24),(.42,.24,.16),(.42,-.24,.16)])]
    if papers: [cube((-.0+.01*(i%3),.02*(i%2),.245+.016*i),(.44,.32,.014),'PkPaper','bxp',g,bevel=0) for i in range(7)]; rods([((-.22,-.17,.245+.016*i),(.20,-.17,.245+.016*i),.003) for i in range(7)],'PkK','bxl',4,g)
# ------------------------------------------------------------------ the town, years ago, at night
def roofs(seed=2,moon=1):
    LO.flat(-60,-30,60,60,-6,'PkK','rfg'); q=random.Random(seed); cube((0,1.2,-3.02),(7.,3.,6.),'PkG','rf0',bevel=0); cube((0,-.28,.02),(7.1,.12,.14),'PkS','rf1',bevel=0); cube((2.2,1.9,.55),(.6,.6,1.3),'PkG','rfc',bevel=0); cube((2.2,1.9,1.22),(.72,.72,.12),'PkS','rfc',bevel=0)
    for i in range(18): x=-14+1.7*i; h=q.uniform(-1.6,1.2); y=q.uniform(8,13); cube((x,y,h-5),(1.8,2,10),q.choice(('PkK','PkG')),'rfb',bevel=0); [cube((x+a*.45,y-1.02,h-b),(.28,.02,.40),'PkPaper','rfw',bevel=0) for a in(-1,0,1) for b in(.6,1.4,2.2) if q.random()<.35]
    if moon: rods([((1.2,30,8.),(1.2,30.1,8.),4.6)],'PkPaper','moo',60)
def alley():
    LO.flat(-60,-30,60,60,0,'PkG','alg'); cube((0,3.6,2.5),(20,.2,6),'PkS','alw',bevel=0); [cube((x,3.47,z),(.9,.06,1.1),'PkK','alx',bevel=0) for x in(-2.4,-.8,.8,2.4) for z in(2.9,4.6)]; rods([((-2.0,3.2,0),(-2.0,3.2,3.1),.05)],'PkK','all',10); ball((-2.0,3.1,3.15),.34,'PkPaper','alb')
