"""shop.py : inside Extreme Big Market, for ink: shelves full of goods, big price tags, and the four things Shrimp Detective shoots. Metres.
The shelves run along X and face us (-Y). Their front edge is at y=SY. Row 2 (z=ROW[2]) is at eye level and is where the talking goods stand."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; SY=1.15; SD=.46; ROW=(.14,.60,1.16,1.72); TOP=2.22
PK.COL.update(ShTile=(.7,.7,.7),ShBoard=(.6,.6,.6),ShBack=(.4,.4,.4),ShW=(.85,.85,.85),ShL=(.6,.6,.6),ShG=(.3,.3,.3),ShK=(.01,.01,.01),ShR=(.62,.02,.02),Egg=(.85,.80,.72))
FILL=('ShW','ShL','ShG','ShK','ShW','ShL','ShW')
def floor(x0=-14,x1=14,y0=-9,y1=9):
    T.sheet(x0,y0,x1,y1,0,'ShTile','ground')
    for i in range(int(x0),int(x1)+1,2): T.sheet(i-.012,y0,i+.012,y1,.003,'ShBoard','grout')
    for j in range(int(y0),int(y1)+1,2): T.sheet(x0,j-.012,x1,j+.012,.003,'ShBoard','grout')
def boxes(it,name):
    ms=sorted({k for *_,k in it}); import setpieces as SP; o=SP.boxes([(a,b,ms.index(k)) for a,b,k in it],name); [o.data.materials.append(m(k)) for k in ms]; return o
def bottle(at,k=1.,mt='ShG',cap='ShW',label=1,name='goods'):
    g=root(name+'_b',Tr(at)@Matrix.Scale(k,4)); o=base.lathe([(0,0),(.050,0),(.054,.01),(.054,.17),(.045,.20),(.020,.235),(.018,.25),(0,.25)],m(mt),24,name,g,False); o=base.lathe([(0,.245),(.023,.245),(.018,.30),(0,.30)],m(cap),18,name+'cap',g,False)
    if label: o=base.lathe([(.0555,.045),(.0565,.05),(.0565,.145),(.0555,.15)],m('ShW'),24,name+'lab',g,False)
    return g
def can(at,mt='ShR',k=1.,word=None,name='can'):
    g=root(name+'_r',Tr(at)@Matrix.Scale(k,4)); rods([((0,0,.004),(0,0,.206),.075)],'PkS',name,28,g); rods([((0,0,.022),(0,0,.188),.0765)],mt,name+'lab',28,g); rods([((0,0,0),(0,0,.008),.078),((0,0,.200),(0,0,.210),.078)],'PkS',name+'rim',28,g)
    if word: words(word,(0,-.080,.105),.046,'LtW',parent=g)
    return g
def shelves(x0=-6.,x1=6.,seed=1,gaps=(),y=SY,face=-1,sign=None,z0=0):
    """gaps: (from x, to x, row) stay empty. face -1: towards us, 1: the shelf across the aisle"""
    r=random.Random(seed); f=face; Y=lambda d:y-f*d; it=[]; B=lambda xa,xb,da,db,za,zb,k:it.append(((xa,min(Y(da),Y(db)),za),(xb,max(Y(da),Y(db)),zb),k))
    for z in ROW: B(x0,x1,0,SD,z-.05,z,'ShBoard')
    B(x0,x1,SD,SD+.04,0,TOP+.05,'ShBack'); B(x0,x1,.02,SD,0,ROW[0]-.05,'ShBoard')
    x=x0
    while x<=x1+.01: B(x-.02,x+.02,.0,SD,0,TOP+.05,'ShBoard'); x+=2.
    boxes(it,'shelf'); it=[]
    for i,z in enumerate(ROW):
        h=(ROW[i+1] if i<3 else TOP+.15)-z-.12; x=x0+.05
        while x<x1-.3:
            g=next((q for q in gaps if q[2]==i and x+.42>q[0] and x<q[1]),None)
            if g: x=g[1]+.02; continue
            w=r.uniform(.13,.27); hh=h*r.uniform(.60,.98); k=r.choice(FILL); n=r.randint(1,3); kind=r.random()
            for _ in range(n):
                if x+w>x1-.05 or any(q[2]==i and x+w>q[0] and x<q[1] for q in gaps): break
                if kind<.72:
                    d=r.uniform(.02,.05); B(x,x+w-.014,d,SD-.05,z,z+hh,k); l=r.choice([c for c in('ShW','ShK','ShG','ShL') if c!=k]); B(x+w*.14,x+w*.78,d-.004,d,z+hh*.38,z+hh*.70,l)
                    if r.random()<.5: B(x+w*.14,x+w*.60,d-.004,d,z+hh*.14,z+hh*.20,l)
                elif kind<.9: w=.13; bottle((x+.065,Y(.09),z),min(1.35,h/.31),r.choice(('ShG','ShL','ShK','ShW')),r.choice(('ShW','ShK')),1,'goods')
                else:
                    w=.17
                    for q in range(int(h//.21)): can((x+.085,Y(.10),z+q*.212),r.choice(('ShG','ShK','ShL')),name='goods')
                x+=w
            x+=.02
    boxes(it,'stock')
    for i,z in enumerate(ROW):      # little price tickets nobody reads
        x=x0+.3
        while x<x1:
            if not any(q[2]==i and q[0]-.25<x<q[1]+.25 for q in gaps): cube((x,Y(-.006),z-.025),(.10,.008,.055),'PkPaper','ticket',bevel=0)
            x+=r.uniform(.5,.9)
    if sign: hang(sign,((x0+x1)/2 if len(sign)<3 else sign[2],y+.1,2.95))
def hang(t,at,w=1.7):
    """the sign over an aisle: a number and what is in it"""
    cube(at,(w,.06,.62),'PkK','aisle',bevel=.02); words(t[0],(at[0],at[1]-.035,at[2]+.13),.24,'LtW'); words(t[1],(at[0],at[1]-.035,at[2]-.15),.20,'LtW'); rods([((at[0]+s*w*.4,at[1],at[2]+.3),(at[0]+s*w*.4,at[1],at[2]+3),.012) for s in(-1,1)],'PkS','wire')
def tag(at,name,price,unit,w=.46,k=1.,yaw=0,red=1):
    """a price tag: what it is, the price, and the small print that he reads"""
    g=root('tag',Tr(at)@Rz(yaw)@Matrix.Scale(w/.46*k,4)); cube((0,0,0),(.46,.014,.30),'PkK','tagb',g,bevel=.004); cube((0,-.004,0),(.444,.014,.284),'PkPaper','tagf',g,bevel=.002)
    words(name,(0,-.0125,.108),min(.052,.60/max(1,len(name))),'PkInk',parent=g,depth=.0004); words(price,(0,-.0125,.018),.135,'PkInkR' if red else 'PkInk',parent=g,depth=.0004); cube((0,-.0115,-.066),(.40,.001,.005),'PkInk','tagl',g,bevel=0); words(unit,(0,-.0125,-.104),min(.050,.62/max(1,len(unit))),'PkInk',parent=g,depth=.0004); return g
# ------------------------------------------------------------------ the suspects
def ketchup(at,k=1.,name='ketchup'):
    g=root(name+'_r',Tr(at)@Matrix.Scale(k,4)); base.lathe([(0,0),(.072,0),(.080,.012),(.080,.16),(.072,.22),(.044,.28),(.028,.31),(.028,.33),(0,.33)],m('LtRed'),36,name,g,False); base.lathe([(0,.325),(.036,.325),(.036,.355),(.014,.41),(0,.41)],m('ShW'),24,name+'cap',g,False)
    cube((0,-.080,.115),(.125,.012,.115),'PkPaper',name+'lab',g,bevel=.004); words('KETCHUP',(0,-.0885,.115),.026,'PkInk',parent=g,depth=.0004); return g
def eggs(at,n=12,k=1.,open_=0,name='eggs'):
    """a carton of 12 or 18, long side to us"""
    c=n//2; w=.052*c+.02; g=root(name+'_r',Tr(at)@Matrix.Scale(k,4)); PK.shell([(w*.47,.060,0,0),(w*.5,.068,.055,0)],'Egg',name+'tray',g,48,7.,.004)
    if open_: [ball((-(c-1)*.026+.052*i,-.028+.056*j,.052),(.044,.044,.060),'ShW',name+'egg',g) for i in range(c) for j in range(2)]
    o=root(name+'lidr'); o.parent=g; o.matrix_local=Tr((0,.066,.058))@Rx(-105 if open_ else 0)@Tr((0,-.066,0)); PK.shell([(w*.5,.068,0,0),(w*.48,.060,.040,0),(w*.44,.050,.050,0),(.001,.001,.051,0)],'Egg',name+'lid',o,48,7.,0,False)
    words(f'{n} EGGS',(0,-.0665,.026),.036,'PkInk',(90-6,0,0),o,depth=.0004); return g
def spagbox(at,k=1.,name='spagbox',big=0):
    h=.36 if not big else .44; w=.15 if not big else .23; g=root(name+'_r',Tr(at)@Matrix.Scale(k,4)); cube((0,0,h/2),(w,.075,h),'LtRed',name,g,bevel=.003); cube((0,-.0385,h*.33),(w*.62,.003,h*.42),'PkPaper',name+'win',g,bevel=0); rods([((x*w*.052,-.0415,h*.14),(x*w*.052,-.0415,h*.52),.0022) for x in range(-5,6)],'ShK',name+'dry',6,g)
    words('SPAGHETTI',(0,-.040,h*.80),w*.155,'LtW',parent=g,depth=.0004); return g
PX,PY=.55,.35      # where the pyramid of cans stands
def pyramid(n=6,at=(PX,PY),skip=0):
    P=[]
    for l in range(n):
        c=n-l
        for i in range(c):
            for j in range(max(1,min(3,c))): P.append((at[0]+(i-(c-1)/2)*.27,at[1]+(j-(min(3,c)-1)/2)*.27,l*.365+.06))
    cube((at[0],at[1],.03),(1.8,1.05,.06),'ShBoard','pallet',bevel=.01); [can(p,'ShR' if (i%2) else 'ShW',1.72) for i,p in enumerate(P)]
    for p in P:
        if p[1]<=at[1]-.2 or p[2]>1.4: words('BEANS',(p[0],p[1]-.1345,p[2]+.18),.066,'PkInk' if 0 else 'PkInk')
def bogo(at=(PX,PY,2.72)):
    cube(at,(1.75,.05,.62),'PkK','bogob',bevel=.02); cube((at[0],at[1]-.005,at[2]),(1.67,.05,.54),'PkPaper','bogof',bevel=.01); words('BUY ONE',(at[0],at[1]-.035,at[2]+.12),.22,'PkInk'); words('GET ONE FREE',(at[0],at[1]-.035,at[2]-.13),.20,'PkInkR')
# ------------------------------------------------------------------ what becomes of them
def onshelf(x,z,w=.16,h=.13,n=60,seed=2,L=(.25,.95),floorpile=.26,rad=.0105):
    """a heap on the shelf that hangs over its edge, and what has dropped to the floor below it"""
    import melt; rg=np.random.default_rng(seed); u=np.linspace(0,1,40); A=[]
    for i in range(n):      # over the edge
        x0=x+rg.uniform(-w,w); l=rg.uniform(*L); d=u; f=np.clip((d-.35)/.65,0,1); yy=SY+.18-.20*np.minimum(1,d/.35)-.012*(i%4)-.03*np.sin(f*3.1); zz=z+.03+h*np.maximum(0,1-(d/.35-.2)**2)*rg.uniform(.4,1)*(d<.42)-l*f**1.05; A.append(np.stack([x0+(.05*np.sin(d*7+i))*(1-f*.5)+rg.uniform(-.05,.05)*f,yy,np.maximum(zz,.02)],1))
    for i in range(n//2): a=rg.uniform(0,6.28); r=rg.uniform(.2,1)*w; th=a+u*rg.uniform(2,5); q=r*(1-.3*u); A.append(np.stack([x+q*np.cos(th),SY+.16+.11*np.sin(th)*q/w,z+.015+h*(1-(q/w)**2)*1.1+.01*np.sin(u*9+i)],1))
    melt.tubes(A,rad)
    if floorpile: PK.pile((x,SY-.34),floorpile,floorpile*.62,int(420*floorpile/.26),.0085,3,seed)
def heap(at,R=.5,H=.4,n=520,meat=5,seed=3,rad=.0100): return PK.pile(at,R,H,n,rad,meat,seed)
def pop(at,away=(.8,-.6,.2),n=46,L=(.15,.55),seed=3,rad=.0100):
    """noodles that burst out of a small thing"""
    import melt; rg=np.random.default_rng(seed); a=np.array(away,float); a/=np.linalg.norm(a); d=a+rg.normal(0,.75,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); return melt.tubes(list(melt.burst(np.array(at)+rg.normal(0,.025,(n,3)),d,34,rg.uniform(*L,n),rg,.05,1.1,.02)),rad)
# ------------------------------------------------------------------ paper
def grocerylist(M,w=.20):
    g=root('listr',M@Matrix.Scale(w/.20,4)); cube((0,0,0),(.20,.003,.28),'PkPaper','list',g,bevel=0)
    for i,t in enumerate(('MILK','EGGS','KETCHUP')): words(t,(-.078,-.0025,.095-.045*i),.030,'PkInk',parent=g,align='LEFT',depth=.0003)
    words('NO',(-.078,-.0025,-.052),.034,'PkInkR',parent=g,align='LEFT',depth=.0003); words('SPAGHETTI',(-.078,-.0025,-.092),.028,'PkInkR',parent=g,align='LEFT',depth=.0003); return g

# ------------------------------------------------------------------ Ken's notes of December 31, 2026
def value13(at,k=1.2,extra=1,rest=1):
    """the value pack: an open carton of a dozen, and one more egg in a cup of its own at the end"""
    g=eggs(at,12,k,open_=1) if rest else None; x=at[0]+.215*k; q=root('eggs13_r',Tr((x,at[1],at[2]))@Matrix.Scale(k,4)); PK.shell([(.034,.034,0,0),(.040,.040,.040,0)],'Egg','eggs13cup',q,32,2.,.004)
    if extra: ball((0,0,.055),(.056,.056,.076),'ShW','eggs13egg',q)
    return (x,at[1],at[2]+.055*k)
def paysign(at=(0,0),z=0,k=1.):
    """what Todd points at"""
    g=root('listpay',Tr((*at,z))@Matrix.Scale(k,4)); rods([((0,.03,0),(0,.03,1.25),.022)],'PkS','listpole',12,g); cube((0,0,.01),(.46,.34,.02),'PkK','listfoot',g,bevel=.004); cube((0,.0,1.58),(1.36,.04,.86),'PkK','listb',g,bevel=.01); cube((0,-.006,1.58),(1.30,.04,.80),'PkPaper','listf',g,bevel=.004)
    for t,z_,s,c in(('ALL SHOT MERCHANDISE',1.84,.098,'PkInk'),('MUST BE PAID FOR',1.665,.128,'PkInkR'),('(EVEN IF IT WAS',1.46,.088,'PkInk'),('A CRIME)',1.33,.088,'PkInk')): words(t,(0,-.029,z_),s,c,parent=g,depth=.0004)
    return g
def bul(*a):
    """one of his, in red: there are so many of them here that white ones look like pebbles"""
    o=T.bullet(*a); o.data.materials.clear(); o.data.materials.append(m('LtRed')); return o
def bullets(at,n=60,R=.5,k=.12,seed=2,up=0.):
    """his red bullets, a lot of them. up: how high they are strewn"""
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,6.283); q=R*math.sqrt(r.random()); z=r.uniform(.03,up) if up else .02+.35*max(0,1-q/R)*r.random()
        bul((at[0]+q*math.cos(a),at[1]+q*math.sin(a),at[2]+z),tuple(V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.8,.8) if up else r.uniform(-.2,.2))).normalized()),k,0)
