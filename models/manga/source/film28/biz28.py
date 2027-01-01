"""biz28.py : the business district of FAMILY BUSINESS, for ink. Metres, Z up, people face -Y, we look towards +Y.
hall() the corridor with all the doors, doorwall() one door with its sign, counter() the register of companies, now() the number that is being served, bench(), collars() and press() the steam room, desk28(), skel() the skeleton staff, tie_(), liquid() the asset, closet(), book() the register itself, stairs() down to the kitchen."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,form23 as FM,grill22 as GR
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4); BY=2.2
def squig(c,w,z,y,n=2,mt='PkInk',seed=1,g=None,r=.010):
    """writing that nobody has to read"""
    q=random.Random(seed)
    for j in range(n):
        ww=w*q.uniform(.6,1.); k=26; P=[(c-ww/2+ww*i/k,y,z-j*.10+.022*math.sin(i*1.9+j)+q.uniform(-.008,.008)) for i in range(k+1)]; rods([(a,b,r) for a,b in zip(P,P[1:])],mt,'sqg',5,g)
# ------------------------------------------------------------------ the corridor
HX=1.75; STEP=2.5
def hall(n=9,out=0,y0=-4,end=1):
    """doors on both sides, as far as anybody can see. out: what comes out of them"""
    L=y0+.9+STEP*n+1.; LO.flat(-HX,-12,HX,L,0,'HsFloor','hfl'); [LO.flat(-HX,y,HX,y+.012,.003,'PkG','htl') for y in np.arange(-12,L,.8)]; cube((0,L/2-6,3.05),(HX*2,L+12,.1),'PkPaper','hcl',bevel=0)
    for sx in(-1,1):
        cube((sx*(HX+.05),L/2-6,1.5),(.1,L+12,3.),'HsPapB','hw',bevel=0); cube((sx*(HX-.01),L/2-6,.10),(.03,L+12,.20),'PkK','hsk',bevel=0)
        for i in range(n):
            y=y0+.9+STEP*i+(.0 if sx<0 else .9); x=sx*(HX-.02); cube((x,y,1.10),(.06,1.16,2.24),'HsTrim','hdf',bevel=0); cube((x-sx*.025,y,1.06),(.06,.98,2.12),'PkK' if out else 'HsDoor','hdo',bevel=0)
            if not out: cube((x-sx*.05,y,1.55),(.04,.62,.34),'PkPaper','hds',bevel=0); ball((x-sx*.08,y-.38,1.02),.08,'PkPaper','hkn')
            cube((sx*(HX-.20),y+.85,2.45),(.34,.04,.26),'PkPaper','hsg',bevel=0); cube((sx*(HX-.20),y+.825,2.45),(.24,.01,.05),'PkInk','hsg2',bevel=0)
            if out and i<6: PK.pile((sx*(HX-.34),y,0),.48+.06*(i%2),.42,360 if i<3 else 200,.014,2,3+i,0.)
    for y in np.arange(y0,L,STEP*1.3): cube((0,y,2.98),(.9,.28,.06),'PkPaper','hlm',bevel=0)
    if end: cube((0,L,1.5),(HX*2,.1,3.),'PkPaper','hen',bevel=0)
    for o in bpy.data.objects:      # or it is night in there
        if o.name.split('.')[0] in('hcl','hw','hdf','hdo','hlm','hsg'): o.visible_shadow=False
# ------------------------------------------------------------------ one door
def doorwall(lines=(),x=0,open_=0,w=1.05,size=.155,sw=1.15,sz=2.48,mt='HsPapB',inside='PkK'):
    """a door in a wall, and over it the sign the reader has to read"""
    LO.flat(-9,-9,9,BY,0,'HsFloor','dfl'); [LO.flat(-9,y,9,y+.012,.003,'PkG','dtl') for y in np.arange(-9,BY,.8)]; a,b=x-w/2,x+w/2
    for x0,x1,z0,z1 in((-9,a,0,4.4),(b,9,0,4.4),(a,b,2.14,4.4)): cube(((x0+x1)/2,BY+.1,(z0+z1)/2),(x1-x0,.2,z1-z0),mt,'dwl',bevel=0)
    for x0,x1 in((-9,a-.09),(b+.09,9)): cube(((x0+x1)/2,BY-.01,.10),(x1-x0,.04,.20),'PkK','dsk',bevel=0)
    for q in(a-.045,b+.045): cube((q,BY-.02,1.09),(.09,.10,2.18),'HsTrim','dfr',bevel=0)
    cube((x,BY-.02,2.19),(w+.18,.10,.09),'HsTrim','dfr',bevel=0)
    if open_: cube((x,BY+1.2,1.1),(w+1.6,.1,2.6),inside,'din',bevel=0); g=root('dlf',Tr((b,BY,0))@Rz(-100)); cube((-w/2,0,1.06),(w,.05,2.12),'HsDoor','dlf',g,bevel=0)
    else: cube((x,BY+.02,1.06),(w,.05,2.12),'HsDoor','dlf',bevel=0); ball((x+w/2-.10,BY-.05,1.02),.09,'PkPaper','dkn')
    if lines: h=size*1.25*len(lines)+.12; cube((x,BY-.05,sz+h/2-.12),(sw+.06,.06,h+.06),'PkK','dsg',bevel=0); cube((x,BY-.07,sz+h/2-.12),(sw,.06,h),'PkPaper','dsg',bevel=0); [words(l,(x,BY-.105,sz-.12+h-.06-size*1.25*(i+.84)),size,'PkInk') for i,l in enumerate(lines)]
def room28(mt='HsPapB'): LO.flat(-9,-9,9,BY,0,'HsFloor','dfl'); [LO.flat(-9,y,9,y+.012,.003,'PkG','dtl') for y in np.arange(-9,BY,.8)]; cube((0,BY+.1,2.2),(18,.2,4.4),mt,'dwl',bevel=0); cube((0,BY-.01,.10),(18,.04,.20),'PkK','dsk',bevel=0)
def blinds(x=0,w=1.9,z=1.95,h=1.3): cube((x,BY-.02,z),(w+.16,.08,h+.16),'PkK','blf',bevel=0); cube((x,BY-.05,z),(w,.06,h),'PkPaper','blw',bevel=0); [cube((x,BY-.10,z-h/2+.08+.13*i),(w,.04,.04),'PkS','bls',bevel=0) for i in range(int(h/.13))]
# ------------------------------------------------------------------ the register of companies
CZ=1.06
def now(n,at=(1.35,BY-.05,2.25),k=1.):
    """now serving"""
    x,y,z=at; cube((x,y,z),(.95*k,.10,.52*k),'PkK','nws',bevel=.02); cube((x,y-.05,z),(.82*k,.03,.38*k),'PkPaper','nws',bevel=0); words(str(n),(x,y-.075,z),(.32 if len(str(n))<4 else .22)*k,'PkInk')
def shelves(x0=-4,x1=4,seed=3):
    """files, and files"""
    q=random.Random(seed)
    for z in(.55,1.15,1.75,2.35,2.95): cube(((x0+x1)/2,BY-.16,z),(x1-x0,.34,.04),'PkK','shf',bevel=0)
    for z in(.57,1.17,1.77,2.37):
        x=x0
        while x<x1: w=q.uniform(.07,.15); h=q.uniform(.38,.52); cube((x+w/2,BY-.18,z+h/2),(w-.008,.28,h),q.choice(('PkPaper','PkPaper','PkS','PkG')),'fil',bevel=0); q.random()<.6 and cube((x+w/2,BY-.325,z+h*.68),(w*.6,.01,.09),'PkK','fil2',bevel=0); x+=w
def counter(n=3,x=0,sign=1):
    room28('HsPapB'); shelves(); cube((x,1.02,CZ/2),(3.4,.55,CZ),'PkWood','cnt',bevel=0); cube((x,1.0,CZ-.02),(3.5,.66,.06),'PkPaper','cnt2',bevel=.01); [cube((x-1.13+1.13*i,.735,.5),(.98,.03,.72),'PkPaper','cnp',bevel=0) for i in range(3)]; [cube((x-1.13+1.13*i,.725,.5),(.88,.03,.62),'PkWood','cnp',bevel=0) for i in range(3)]
    if n is not None: now(n,(x+1.30,.95,2.42)); rods([((x+1.30,.95,2.66),(x+1.30,.95,4.4),.02)],'PkK','nwr',6)
def bell(x,y=.84,z=CZ+.01): ball((x,y,z+.03),(.10,.10,.08),'PkPaper','bel'); cube((x,y,z+.005),(.12,.12,.012),'PkK','bel',bevel=0); ball((x,y,z+.075),.02,'PkK','bel')
def ticket(M,n,k=1.): g=root('tkt',M@S(k)); cube((0,0,0),(.60,.012,.34),'PkPaper','tkt',g,bevel=0); rods([((a*.30,-.007,b*.17),(c*.30,-.007,d*.17),.006) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','tkt',5,g); words(str(n),(0,-.012,-.075),.21,'PkInk',parent=g); return g
def bench(x=0,w=2.6,y=1.2): cube((x,y,.46),(w,.44,.06),'PkWood','bnc',bevel=.01); cube((x,y+.24,.78),(w,.05,.34),'PkWood','bnb',bevel=.01); rods([((x+a*(w/2-.12),y+b,0),(x+a*(w/2-.12),y+b,.44),.028) for a in(-1,1) for b in(-.16,.16)]+[((x+a*(w/2-.12),y+.18,.44),(x+a*(w/2-.12),y+.25,.94),.022) for a in(-1,1)],'PkK','bnl',8)
# ------------------------------------------------------------------ white collars
def collar(M,k=1.):
    """a shirt collar, and no shirt: a band, and two points in front"""
    g=root('clr',M@S(k)); n=30; P=[];F=[]
    for i in range(n+1): a=-pi/2+.16+(2*pi-.32)*i/n; x,y=.085*math.cos(a),.075*math.sin(a); P+=[(x,y,.0),(x*.94,y*.94,.052)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; o=base.mesh('clr',P,F,m('PkPaper'),True,g); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.006
    for s in(-1,1): q=base.mesh('clp',[(s*.010,-.082,.052),(s*.075,-.055,.052),(s*.070,-.088,-.022),(s*.028,-.100,-.045)],[(0,1,2,3)],m('PkPaper'),False,g); t=q.modifiers.new('t','SOLIDIFY'); t.thickness=.005
    ball((0,-.082,.022),.012,'PkK','clb',g,10); return g
def rail(y,z,x0=-4,x1=4,d=.30,k=1.5,seed=1):
    """collars on a line, by the dozen"""
    rods([((x0,y,z+.16),(x1,y,z+.16),.014)],'PkK','rai',6); q=random.Random(seed)
    for x in np.arange(x0+.1,x1,d): collar(Tr((x,y,z-.04))@Rz(q.uniform(-16,16)),k); rods([((x,y,z+.16),(x,y,z+.04),.006)],'PkK','rah',5)
def press(x,y,n=1):
    """a table, a collar, and an iron that hisses"""
    cube((x,y,.86),(.95,.42,.06),'PkPaper','prt',bevel=.01); rods([((x-.36,y,.03),(x+.30,y,.84),.022),((x+.36,y,.03),(x-.30,y,.84),.022)],'PkK','prl',8); collar(Tr((x-.24,y-.04,.90)),1.25)
def iron(at,yaw=0): g=root('irn',Tr(at)@Rz(yaw)); cube((0,0,.035),(.24,.13,.06),'PkK','irn',g,bevel=.02); rods([((-.08,0,.06),(-.08,0,.13),.012),((.07,0,.06),(.07,0,.13),.012),((-.09,0,.13),(.08,0,.13),.018)],'PkK','irn',8,g)
def bag(at,k=1.):
    """a sack of them"""
    ball((at[0],at[1],at[2]+.26*k),(.62*k,.5*k,.56*k),'PkS','sck'); q=random.Random(4); [collar(Tr((at[0]+q.uniform(-.16,.16)*k,at[1]-.06+q.uniform(-.1,.1)*k,at[2]+(.52+.05*i)*k))@Rz(q.uniform(-60,60))@Ry(q.uniform(-35,35)),1.25*k) for i in range(4)]
# ------------------------------------------------------------------ the skeleton staff
def desk28(x,y,k=1.): cube((x,y,.72),(1.10*k,.60,.05),'PkPaper','dk8',bevel=.01); [cube((x+a*.44*k,y+.02,.35),(.20*k,.52,.70),'PkS','dk8',bevel=0) for a in(-1,1)]; cube((x,y+.05,.62),(.9*k,.04,.2),'PkS','dk8',bevel=0)
def screen(x,y): cube((x,y,.93),(.44,.05,.32),'PkK','scr',bevel=.01); cube((x,y+.0,.78),(.08,.06,.10),'PkK','scr',bevel=0); cube((x,y,.752),(.22,.16,.015),'PkK','scr',bevel=0)
def keys(x,y): cube((x,y,.757),(.40,.15,.02),'PkPaper','kyb',bevel=.004); rods([((x-.17,y-.05+.033*i,.770),(x+.17,y-.05+.033*i,.770),.006) for i in range(4)],'PkK','kyb',4)
def mug(x,y,z=.745): rods([((x,y,z),(x,y,z+.10),.042)],'PkPaper','mug',16); rods([((x,y,z+.098),(x,y,z+.104),.036)],'PkK','mug',16)
def tie_(g,at,k=1.,mt='PkK'):
    x,y,z=at; P=[(x-.024*k,y,z),(x+.024*k,y,z),(x+.014*k,y,z-.045*k),(x+.042*k,y-.01,z-.30*k),(x,y-.012,z-.36*k),(x-.042*k,y-.01,z-.30*k),(x-.014*k,y,z-.045*k)]; o=base.mesh('ske_tie',P,[(0,1,2,6),(6,2,3,4,5)],m(mt),False,g); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.012
def skel(M,hands=((-.17,-.42,.80),(.17,-.42,.80)),tie=1,yaw=0,tilt=0,bow=0,jaw=.0,dust=0,food=0):
    """a member of staff, seated. hands: where they are. yaw, tilt: his head. food: how much of lunch is in him"""
    g=root('ske',M); b='PkPaper'; R=lambda L,n=8:rods(L,b,'ske',n,g); B=lambda at,s:ball(at,s,b,'ske',g,18)
    sp=[(0,.10-.05*math.sin(i/9*pi),.52+.60*i/9) for i in range(10)]; R([(p,q,.018) for p,q in zip(sp,sp[1:])]); [B(p,(.062,.055,.042)) for p in sp]
    R([((-.13,.08,.54),(0,.10,.50),.030),((.13,.08,.54),(0,.10,.50),.030),((-.13,.08,.54),(-.09,.04,.44),.026),((.13,.08,.54),(.09,.04,.44),.026),((-.09,.04,.44),(.09,.04,.44),.022)])
    for i in range(6):
        z=.74+.055*i; w=(.115,.140,.155,.155,.140,.110)[i]; L=[]
        for s in(-1,1): P=[(s*w*math.sin(a),.065-.085*(1-math.cos(a)),z-.045*math.sin(a/2)) for a in np.linspace(0,pi*.90,12)]; L+=[(p,q,.0115) for p,q in zip(P,P[1:])]
        R(L,6)
    R([((0,-.103,.72),(0,-.100,1.03),.018),((-.18,.03,1.06),(0,-.09,1.04),.014),((.18,.03,1.06),(0,-.09,1.04),.014)])
    for s,h in zip((-1,1),hands):
        a=V((s*.19,.04,1.05)); h=V(h); d=h-a; l=d.length; mid=(a+h)/2+V((s*.35,.25,-.9)).normalized()*math.sqrt(max(0,.29**2-min(l/2,.285)**2)); R([(tuple(a),tuple(mid),.016),(tuple(mid+V((.010,0,0))),tuple(h),.010),(tuple(mid-V((.010,0,0))),tuple(h+V((.012,0,0))),.010)]); [B(tuple(q),.05) for q in(a,mid)]; f=(h-mid).normalized(); R([(tuple(h),tuple(h+f*.04+V((.016*j,-.05,-.012))),.0065) for j in(-1.5,-.5,.5,1.5)],6)
        k=(s*.11,-.38,.50); R([((s*.10,.05,.48),k,.021),((k[0]+.012,-.38,.50),(s*.11,-.33,.06),.013),((k[0]-.012,-.38,.50),(s*.11-.01,-.33,.06),.012)]); B(k,.062); cube((s*.11,-.39,.03),(.08,.20,.035),b,'ske',g,bevel=.01)
    hd=root('skh',Tr((0,.02+bow*-.001,1.18))@Rz(yaw)@Rx(bow)@Ry(tilt)); hd.parent=g; Bh=lambda at,s,mt=b:ball(at,s,mt,'ske',hd,24)
    Bh((0,.0,.13),(.190,.225,.200)); Bh((0,-.055,.055),(.135,.130,.110)); cube((0,-.050,-.020-jaw),(.105,.115,.040),b,'ske',hd,bevel=.015); [Bh((s*.046,-.098,.105),(.062,.050,.066),'PkK') for s in(-1,1)]; Bh((0,-.118,.060),(.024,.03,.034),'PkK'); cube((0,-.108,.006-jaw/2),(.088,.02,.010+jaw),'PkK','ske',hd,bevel=0); rods([((x,-.121,-.006),(x,-.121,.020),.0022) for x in np.linspace(-.036,.036,6)],'PkK','ske',4,hd)
    if tie: tie_(g,(0,-.118,1.03),1.05)
    if dust: # a web between his shoulder and his head
        c=V((.19,.0,1.06)); e=V((.10,.0,1.33)); E_=[c.lerp(e,t) for t in(0,.33,.66,1)]; o_=V((.05,.0,1.10)); rods([(tuple(o_),tuple(q),.0025) for q in E_]+[(tuple(o_.lerp(p,t)),tuple(o_.lerp(q,t)),.0025) for t in(.4,.7,1) for p,q in zip(E_,E_[1:])],'PkK','web',4,g)
    if food: PK.pile(tuple(M@V((0,.02,.50))),.17,.16,160,.011,1,7,float((M@V((0,0,.50))).z))
    return g
def chair28(M): g=root('ch8',M); cube((0,.06,.42),(.46,.44,.06),'PkK','ch8',g,bevel=.02); cube((0,.30,.78),(.42,.05,.44),'PkK','ch8',g,bevel=.02); rods([((0,.06,0),(0,.06,.42),.03),((0,.26,.44),(0,.30,.60),.02)],'PkK','ch8',8,g)
def clock(at,r=.30,half=0):
    FM.clock23(at,12,0,r)
# ------------------------------------------------------------------ the rest of business
def liquid(at=(0,-.2),R=.72):
    """he used to be solid. A puddle, his hat, his tie and his case"""
    import arrest as A; A.puddle((*at,.004),R,5,.5); [setattr(q,'name','pudd') for q in ()]; x,y=at; g=root('lqt',Tr((x-.05,y-.02,.022))@Rz(30)@Rx(-90)); tie_(g,(0,0,.20),1.5)
    h=root('lqh',Tr((x+.20,y+.17,.02))@Rx(-8)); rods([((0,0,0),(0,0,.018),.20)],'PkK','lqh',32,h); ball((0,0,.06),(.25,.24,.20),'PkK','lqh',h); rods([((0,0,.03),(0,0,.055),.128)],'PkPaper','lqh',32,h)
    c=root('lqc',Tr((x+.92,y+.10,.0))@Rz(-12)); cube((0,0,.17),(.46,.13,.32),'PkWood','lqc',c,bevel=.02); rods([((-.07,0,.33),(-.07,0,.38),.012),((.07,0,.33),(.07,0,.38),.012),((-.07,0,.38),(.07,0,.38),.014)],'PkK','lqc',8,c)
def closet(x=0,w=2.0):
    """one small cupboard, and the door is open"""
    LO.flat(-9,-9,9,BY,0,'HsFloor','dfl'); a,b=x-w/2,x+w/2; Y=.35
    for x0,x1,z0,z1 in((-9,a,0,4.4),(b,9,0,4.4),(a,b,2.16,4.4)): cube(((x0+x1)/2,Y,(z0+z1)/2),(x1-x0,.16,z1-z0),'HsPapB','clw',bevel=0)
    for q in(a-.045,b+.045): cube((q,Y-.10,1.09),(.09,.10,2.18),'HsTrim','dfr',bevel=0)
    cube((x,Y-.10,2.19),(w+.18,.10,.09),'HsTrim','dfr',bevel=0); cube((x,1.5,1.5),(w+1.,.1,3.),'PkG','clb',bevel=0)
def card(M,k=1.,mt='PkPaper'): g=root('crd',M@S(k)); cube((0,0,0),(.15,.010,.21),'PkPaper','crd',g,bevel=.003); cube((0,-.007,.02),(.11,.006,.11),mt,'crd',g,bevel=0); rods([((a*.075,-.006,b*.105),(c*.075,-.006,d*.105),.004) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','crd',5,g)
# ------------------------------------------------------------------ the book
def book(M,k=1.,gap=0,letter=('M','N'),n=9):
    """the register, open. gap: the right page is burnt out, and the next one is O. Plane XZ, its front to -Y"""
    g=root('reg',M@S(k)); cube((0,.055,0),(2.16,.05,1.50),'PkK','rgc',g,bevel=.02); [cube((s*.53,.018,0),(1.02,.05,1.40),'PkPaper','rgp',g,bevel=.01) for s in(-1,1)]; rods([((0,-.006,-.70),(0,-.006,.70),.014)],'PkK','rgs',8,g); [rods([((s*(1.045+.010*i),.0+.012*i,-.68),(s*(1.045+.010*i),.0+.012*i,.68),.003)],'PkK','rge',4,g) for s in(-1,1) for i in range(3)]
    def page(s,l,seed):
        words(l,(s*.53,-.012,.43),.26,'PkInk',parent=g); q=random.Random(seed)
        for i in range(n): z=.33-.105*i; rods([((s*.53-.42,-.010,z-.035),(s*.53+.42,-.010,z-.035),.0025)],'PkG','rgl',4,g); squig(s*.53-.10,.56,z,-.012,1,'PkInk',seed*20+i,g,.006); squig(s*.53+.35,.10,z,-.012,1,'PkInk',seed*30+i,g,.006)
    page(-1,letter[0],1)
    if not gap: page(1,letter[1],2)
    else:
        page(1,'O',3); r=random.Random(5); N=44; U=[-.70+1.40*i/N for i in range(N+1)]; E=[.20+.07*math.sin(z*9)+.05*math.sin(z*23+1)+r.uniform(-.03,.03) for z in U]      # what is left of the page under N
        for d,y,mt in((.035,-.018,'PkK'),(0,-.026,'PkPaper')): base.mesh('rgb',[(.012,y,z) for z in U]+[(e+d,y,z) for e,z in zip(E,U)],[(i,i+1,N+2+i,N+1+i) for i in range(N)],m(mt),False,g)
    return g
def lectern(x=0,y=0,z=1.02): cube((x,y+.06,z/2),(.56,.40,z),'PkWood','lec',bevel=.01); cube((x,y+.04,.05),(.76,.58,.10),'PkK','lec',bevel=0); cube((x,y+.02,z),(.72,.50,.05),'PkK','lec',bevel=.01)
def vault():
    """where it is kept: shelves to the ceiling, and one light"""
    LO.flat(-9,-9,9,6,0,'HsFloor','vfl'); cube((0,3.4,4),(18,.1,9),'PkG','vbk',bevel=0); q=random.Random(6)
    for z in np.arange(.5,7,.62):
        cube((0,3.15,z),(14,.5,.05),'PkK','vsh',bevel=0); x=-6.
        while x<6.: w=q.uniform(.09,.22); h=q.uniform(.36,.52); cube((x+w/2,3.05,z+.025+h/2),(w-.01,.30,h),q.choice(('PkPaper','PkS','PkS','PkG')),'vbo',bevel=0); x+=w
    for x in(-3.1,3.1): rods([((x-.22,2.3,0),(x-.22,2.75,6.6),.025),((x+.22,2.3,0),(x+.22,2.75,6.6),.025)]+[((x-.22,2.3+.45*t,6.6*t),(x+.22,2.3+.45*t,6.6*t),.018) for t in np.linspace(.04,.96,16)],'PkK','vld',6)
# ------------------------------------------------------------------ downstairs
def stairs(n=9):
    """down, to a door with light under it"""
    w=1.5; D,Hh=.34,.21
    for i in range(n): cube((0,-.2+D*i,-Hh*i-1.5),(w*2,D,3.),'PkS' if i%2 else 'PkPaper','sta',bevel=0); cube((0,-.2+D*i-D/2+.02,-Hh*i+.005),(w*2,.03,.02),'PkK','stn',bevel=0)
    z=-Hh*n+.02; Y=-.2+D*n; LO.flat(-4,Y-.3,4,Y+3.2,z,'HsFloor','bfl'); [cube((s*(w+.1),2,0),(.2,14,9),'HsPapB','stw',bevel=0) for s in(-1,1)]; rods([((s*(w-.06),-.6,.86+.2),(s*(w-.06),Y,z+.86),.03) for s in(-1,1)],'PkK','srl',8)
    yb=Y+3.; cube((0,yb+.1,z+2.5),(6,.2,6),'PkG','bwl',bevel=0); cube((0,yb-.02,z+1.10),(1.34,.08,2.24),'PkPaper','bdf',bevel=0); cube((0,yb-.05,z+1.05),(1.10,.08,2.06),'PkK','bdo',bevel=0); rods([((0,yb-.10,z+1.55),(0,yb-.06,z+1.55),.20)],'PkPaper','bdw',24); ball((.42,yb-.12,z+1.0),.09,'PkPaper','bdk'); cube((0,yb-.10,z+.03),(1.10,.05,.05),'PkPaper','bdl',bevel=0); return z,yb
