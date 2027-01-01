"""sale25.py : the garage sales, the pole and the house for EVERYTHING MUST GO, in ink. Metres, Z up, people face -Y, we look towards +Y.
home() a house from the street, lawnday() the lawn of the memory by day, saletable() a table with things on it, garage() a garage for sale, pole() the telephone pole, poster() one sheet, heap() the sheets on the ground, holed() a wall with a hole in it, blades() grass seen close, pool() a paddling pool, gift() what Salandra carries."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,house as HO,store as F,arrest as A,scenes18 as Q18,family24 as FY
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
# ------------------------------------------------------------------ houses
def home(x=0.,Y=6.,w=7.,h=3.2,mt='HsTrim',roof='HsCab',rise=2.2,boards=1,door=0.,ajar=0,win=(-.30,.30),dmt='HsDoor',path=1,shut=0,dark=0):
    """a house with its long side to us. win: the middle of each window, as a share of the width; door: where the door is, the same way"""
    y=Y; cube((x,y+2,h/2),(w,4,h),mt,'hbox',bevel=0); e=.5; base.mesh('hroof',[(x-w/2-e,y-.4,h-.1),(x+w/2+e,y-.4,h-.1),(x+w/2+e,y+4.4,h-.1),(x-w/2-e,y+4.4,h-.1),(x-w/2-e,y+2,h+rise),(x+w/2+e,y+2,h+rise)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],m(roof),False); cube((x,y-.42,h-.1),(w+2*e+.04,.08,.15),'HsTrim','hgut',bevel=0)
    if boards: [cube((x,y-.01,z),(w,.02,.022),'PkG','hbd',bevel=0) for z in np.arange(.3,h-.1,.30)]
    for u in win:
        X=x+u*w; cube((X,y-.03,1.75),(1.4,.10,1.35),'HsTrim','hwf',bevel=0); cube((X,y-.07,1.75),(1.2,.08,1.15),'PkK','hwi',bevel=0); cube((X,y-.12,1.75),(.06,.04,1.15),'HsTrim','hwb',bevel=0); cube((X,y-.12,1.75),(1.2,.04,.06),'HsTrim','hwb',bevel=0); cube((X,y-.14,1.04),(1.6,.22,.09),'HsTrim','hws',bevel=0)
        if shut: [cube((X+q*.92,y-.05,1.75),(.38,.07,1.35),dmt,'hsh',bevel=0) for q in(-1,1)]
    X=x+door*w; cube((X,y-.03,1.10),(1.20,.10,2.30),'HsTrim','hdf',bevel=0)
    if ajar: cube((X,y-.07,1.05),(.98,.08,2.1),'PkK','hgap',bevel=0)
    g=root('hdoor',Tr((X+.49,y-.11,0))@Rz(72 if ajar else 0)); cube((-.48,0,1.05),(.96,.05,2.08),dmt,'hleaf',g,bevel=0); ball((-.86,-.05,1.0),.07,'HsSteel','hkn',g); cube((X,y-.5,.07),(1.7,.95,.14),'HsPath','hstep',bevel=.01)
    if path: LO.flat(X-.7,-30,X+.7,y-.9,.004,'HsPath','hpath'); [LO.flat(X-.7,-9+1.1*i,X+.7,-8.965+1.1*i,.008,'PkG','hslab') for i in range(13)]
def grass(): LO.flat(-60,-30,60,60,0,'HsGrass','lawn')
def street_(s,n=3,gap=8.6,Y=8.,x0=-8.6):
    """the lawns, one beside the other"""
    grass(); K=(dict(mt='HsTrim',roof='HsCab'),dict(mt='HsPapB',roof='PkK',dmt='PkPaper',rise=2.8,boards=0,shut=0),dict(mt='HsTrim',roof='HsCab',h=3.0,rise=1.7,shut=1))
    for i in range(n): home(x0+gap*i,Y,w=6.2,**K[i%3])
    [HO.tree((x0+gap*(i+.5),Y+4.5),1.25) for i in range(n)]; [HO.picket(x0+gap*(i+.5)-.02,x0+gap*(i+.5)+.02,0,'x') if 0 else None for i in range(n)]
# ------------------------------------------------------------------ the lawn of the memory, and of the last page
TY=1.2; TZ=.78; LAMPAT=(-.95,1.3); VASEAT=(.92,1.25); HY=7.
def dayhouse(dark=0): home(0,HY,w=7.2,h=3.2,rise=2.4,door=.0,win=(-.30,.30),shut=1,path=0)
def lawnday(table=1,lamp=1,vase=1,gun=1,sign=0,house=1,tag=1):
    """everything stands where it stood in family24.lawn()"""
    grass(); house and dayhouse(); house and (HO.tree((-7.2,10.),1.5),HO.tree((7.4,11.),1.3))
    if table: FY.table((0,TY),TZ,2.6,.85,'PkWood')
    if lamp: Q18.lamp_(Tr((*LAMPAT,1.10))@S(.45)); cube((*LAMPAT,TZ+.02),(.15,.15,.03),'PkK','lft',bevel=0)
    if vase: vase_(Tr((*VASEAT,TZ)))
    if gun: gunon()
def gunon():
    import revolver as RV; g=RV.revolver(0); g.matrix_world=Tr((0,.98,.90))@Rz(90)@S(1.9); FY.guntag(Tr((.46,.80,.98))@Ry(-8)@S(.30)); rods([((.20,.95,.98),(.34,.80,.985),.004)],'PkK','gst',5)
def vase_(M,k=1.,mt='PkS'):
    g=root('mv',M@S(k)); o=base.lathe([(0,.0),(.07,0),(.11,.12),(.05,.26),(.07,.31)],m(mt),30,'mvase'); o.parent=g; o2=base.lathe([(.101,.085),(.1125,.12),(.101,.155)],m('PkK'),30,'mvase'); o2.parent=g; return g
def smalllamp(M,k=1.):
    """the lamp of the memory: a foot, a stick and a white shade"""
    g=root('slamp',M@S(k)); base.lathe([(0,0),(.085,0),(.085,.02),(.015,.04)],m('PkK'),26,'slf').parent=g; rods([((0,0,.03),(0,0,.30),.011)],'PkK','slp',8,g); PK.shell([(.135,.135,.24,0),(.075,.075,.42,0)],'PkPaper','sls',g,28,2.); return g
# ------------------------------------------------------------------ a sale
def thing(kind,M):
    g=root('th',M); r=random.Random(7)
    if kind=='lamp': return smalllamp(M)
    if kind=='vase': return vase_(M)
    if kind=='books': [cube((r.uniform(-.01,.01),0,.02+.045*i),(.24-.01*i,.17,.042),('PkK','PkPaper','PkG','PkR')[i%4],'thb',g,bevel=.003) for i in range(4)]
    if kind=='box': cube((0,0,.08),(.30,.22,.16),'PkS','thx',g,bevel=.01)
    if kind=='toaster': cube((0,0,.10),(.30,.17,.18),'PkS','tho',g,bevel=.04); [cube((0,y,.191),(.22,.025,.008),'PkK','tho',g,bevel=0) for y in(-.035,.035)]; cube((.155,0,.12),(.02,.03,.03),'PkK','tho',g)
    if kind=='bear': [ball(p,q,'PkWood','thr',g,18) for p,q in(((0,0,.11),(.20,.16,.22)),((0,0,.28),.16),((-.06,0,.35),.06),((.06,0,.35),.06),((-.10,-.03,.15),(.07,.07,.13)),((.10,-.03,.15),(.07,.07,.13)),((-.06,-.10,.03),(.08,.13,.08)),((.06,-.10,.03),(.08,.13,.08)))]; [ball((x,-.075,.295),.018,'PkK','thr',g,8) for x in(-.03,.03)]
    if kind=='clock': F.alarm(M@S(1.1))
    if kind=='frame': cube((0,.03,.17),(.30,.02,.34),'PkK','thf',g,rot=(-.18,0,0),bevel=0); cube((0,.018,.17),(.24,.02,.28),'PkPaper','thf',g,rot=(-.18,0,0),bevel=0)
    return g
def saletable(at,things,w=2.4,d=.80,h=.80,mt='PkWood',seed=1,tags=1):
    r=random.Random(seed); FY.table(at,h,w,d,mt); n=len(things)
    for i,k in enumerate(things):
        if not k: continue
        x=at[0]+(i-(n-1)/2)*(w-.35)/max(1,n-1); y=at[1]+r.uniform(-.10,.12); thing(k,Tr((x,y,h))@Rz(r.uniform(-12,12)))
        if tags: tag_((x+.10,y-.17,h+.055),.8)
def tag_(at,k=1.): cube((at[0],at[1],at[2]),(.10*k,.006,.065*k),'PkPaper','tg',bevel=0); cube((at[0],at[1]-.005,at[2]),(.055*k,.003,.012*k),'PkR','tg',bevel=0)
def couchoff(at,yaw=0): F.oldcouch(Tr((*at,0))@Rz(yaw))
# ------------------------------------------------------------------ garages, for sale
def garage(M,cars=1,k=1.,price=None,door='PkPaper'):
    """cars: how many it is for. k: how big"""
    g=root('gar',M@S(k)); w=2.9*cars+.5; h=2.5; cube((0,2.2,h/2),(w,4.4,h),'HsTrim','gb',g,bevel=0)
    base.mesh('gr',[(-w/2-.25,-.3,h),(w/2+.25,-.3,h),(w/2+.25,4.7,h),(-w/2-.25,4.7,h),(0,-.3,h+.32*w),(0,4.7,h+.32*w)],[(0,1,4),(0,4,5,3),(1,2,5,4),(2,3,5)],m('HsCab'),False,g); base.mesh('gp',[(-w/2+.15,-.32,h+.07),(w/2-.15,-.32,h+.07),(0,-.32,h+.32*w-.13)],[(0,1,2)],m('HsTrim'),False,g)
    for i in range(cars):
        x=(i-(cars-1)/2)*2.9; cube((x,-.02,1.05),(2.5,.06,2.1),door,'gd',g,bevel=0); [cube((x,-.06,.42*j),(2.5,.03,.03),'PkK','gl',g,bevel=0) for j in range(1,5)]; cube((x,-.07,.24),(.28,.05,.06),'PkK','gh',g,bevel=0)
    if price: z=h+.13*w; q=.46+.10*cars; cube((0,-.40,z),(1.9*q,.03,.86*q),'PkPaper','gt',g,bevel=0); rods([((a*.95*q,-.42,z+b*.43*q),(c*.95*q,-.42,z+d_*.43*q),.018) for a,b,c,d_ in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','gte',6,g); words(price,(0,-.43,z-.19*q),.58*q,'PkInkR',parent=g)
    return g
# ------------------------------------------------------------------ paper
def cat(g,y,z,k=1.):
    """a cat, as somebody would draw it on a sheet"""
    o=lambda at,size,mt='PkK':ball((at[0]*k,y,z+at[2]*k),(size[0]*k,.006,size[1]*k),mt,'cat',g,26); o((0,0,-.13),(.26,.30)); o((0,0,.10),(.25,.21))
    for s in(-1,1): base.mesh('cat',[(s*.115*k,y-.001,z+.13*k),(s*.025*k,y-.001,z+.19*k),(s*.105*k,y-.001,z+.27*k)],[(0,1,2)],m('PkK'),False,g); ball((s*.05*k,y-.006,z+.11*k),(.045*k,.006,.030*k),'PkPaper','cat',g,14); ball((s*.05*k,y-.010,z+.11*k),(.012*k,.006,.030*k),'PkK','cat',g,10)
    rods([((.12*k,y,z-.24*k),(.24*k,y,z-.20*k),.018*k),((.24*k,y,z-.20*k),(.27*k,y,z-.05*k),.018*k)],'PkK','cat',8,g); rods([((q*.02*k,y-.008,z+.065*k),(q*.15*k,y-.008,z+(.065+.02*j)*k),.0035*k) for q in(-1,1) for j in(-1,0,1)],'PkPaper','cat',5,g)
def poster(M,lines,w=1.,h=1.3,pic=None,arrow=0,mt='PkPaper',edge=.007,staples=1):
    """one sheet, front to -Y, its middle at the origin. lines: (words, size, height, red or not). arrow: to the right at the bottom"""
    g=root('pst',M); cube((0,0,0),(w,.008,h),mt,'pstp',g,bevel=0); rods([((a*w/2,-.005,b*h/2),(c*w/2,-.005,d*h/2),edge) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','pste',5,g)
    for t,q,z,red in lines: words(t,(0,-.008,z),q,'PkInkR' if red else 'PkInk',parent=g)
    if pic is not None: cat(g,-.010,pic,1.15*w)
    if arrow: z=-h/2+.17; q=[(-.32,z-.045),(.10,z-.045),(.10,z-.12),(.34,z),(.10,z+.12),(.10,z+.045),(-.32,z+.045)]; base.mesh('parrow',[(x*w,-.010,z_) for x,z_ in q],[tuple(range(7))],m('PkInkR'),False,g)
    if staples: rods([((x-.03,-.012,h/2-.05),(x+.03,-.012,h/2-.05),.006) for x in(-w*.40,w*.40)],'PkK','pss',5,g)
    return g
def sheets(L):
    """many sheets at once, as three meshes: L is (matrix, width, seed). One object each took minutes. Nobody is meant to read them"""
    B={k:([],[]) for k in('PkPaper','PkK','PkR')}
    def box(M,mt,x0,x1,z0,z1,y):
        P,F_=B[mt]; i=len(P); P+=[M@V(p) for p in((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1))]; F_.append((i,i+1,i+2,i+3))
    for M,w,seed in L:
        r=random.Random(seed); h=w*1.3; e=.005; hw,hh=w/2,h/2
        for s in(1,-1):
            box(M,'PkPaper',-hw,hw,-hh,hh,-.002*s); [box(M,'PkK',*q,-.0035*s) for q in((-hw,hw,hh-e,hh),(-hw,hw,-hh,-hh+e),(-hw,-hw+e,-hh,hh),(hw-e,hw,-hh,hh))]
            a=w*.36; box(M,'PkR' if r.random()<.30 else 'PkK',-a,a,h*.19,h*.35,-.0045*s)
            for i in range(3): c=r.uniform(-.06,.06)*w; a=w*r.uniform(.2,.36); z=h*(.06-.15*i); box(M,'PkK',c-a,c+a,z-h*.018,z+h*.018,-.0045*s)
    for k,(P,F_) in B.items(): P and base.mesh('lsh',P,F_,m(k),False)
def lay(at,rot): return Tr(at)@Rz(rot[2])@Ry(rot[1])@Rx(rot[0])
PR=.17
def pole(full=1.,at=(0,0),rows=13,seed=3,z0=.55,z1=3.9,top=7.):
    """a telephone pole. full: how thick the paper on it is, 1 every sale the town has had, 0 bare wood."""
    x,y=at; rods([((x,y,-.1),(x,y,top),PR)],'PkWood','pole',28); cube((x,y-.02,top-.9),(2.2,.14,.16),'PkWood','parm',bevel=.01); [rods([((x+u,y-.02,top-.82),(x+u,y-.02,top-.62),.05)],'PkK','pins',10) for u in(-.95,-.5,.5,.95)]; rods([((x-.95,y,top-.64),(x-26,y+10,top-1.0),.014),((x+.95,y,top-.64),(x+26,y+10,top-1.0),.014)],'PkK','pwire',5)
    r=random.Random(seed); R=PR+.25*full
    if full>.02:
        rods([((x,y,z0),(x,y,z1+.1),R)],'PkS','pcore',28)
        L=[]
        for i in range(rows):
            for j in range(int(5+5*full)):
                a=2*pi*(j+r.random()*.7)/int(5+5*full); z=z0+(z1-z0)*(i+r.random()*.8)/rows; q=R+r.uniform(.015,.075)*(.4+full); L.append((Tr((x+q*math.cos(a),y+q*math.sin(a),z))@Rz(math.degrees(a)+90)@Ry(r.uniform(-13,13))@Rx(r.uniform(-7,3)),r.uniform(.26,.40),seed*1000+i*50+j))
        sheets(L)
    else: rods([((x+(PR+.004)*math.cos(a),y+(PR+.004)*math.sin(a),z),(x+(PR+.02)*math.cos(a),y+(PR+.02)*math.sin(a),z),.008) for a,z in((r.uniform(pi,2*pi),r.uniform(z0,z1)) for _ in range(60))],'PkK','pstap',5)
def loose(at,w=.34,rot=(0,0,0),seed=1): sheets([(lay(at,rot),w,seed)])
def heap(at,R=.9,H=.5,n=120,seed=5):
    """what he has taken off. A core, and sheets lying every way on it"""
    r=random.Random(seed); ball((at[0],at[1],0),(2*R*.5,2*R*.5,2*H*.84),'PkS','hcore')
    L=[]
    for i in range(n): a=r.uniform(0,2*pi); q=math.sqrt(r.random()); z=H*math.sqrt(max(0,1-q*q*.95)); L.append((lay((at[0]+R*q*math.cos(a),at[1]+R*q*math.sin(a),z+r.uniform(0,.03)),(-90+r.uniform(-28,28)+40*q*math.sin(a),r.uniform(-25,25),r.uniform(0,360))),r.uniform(.24,.36),i))
    sheets(L)
# ------------------------------------------------------------------ straight on
def holed(y,x0,x1,h,c,rx,rz,mt='HsTrim',name='holw',n=56,seed=2,lines=0,inside=0):
    """a wall with a ragged hole in it, and spaghetti round the edge"""
    r=random.Random(seed); P=[]; A_=sorted([2*pi*i/n for i in range(n)]+[math.atan2(z-c[1],x-c[0])%(2*pi) for x in(x0,x1) for z in(0,h)]); n=len(A_); rim=[]
    for a in A_:
        q=1+.07*math.sin(5*a+1)+.05*math.sin(9*a); x,z=c[0]+rx*q*math.cos(a),max(.03,c[1]+rz*q*math.sin(a)); rim.append((x,z))
        dx,dz=math.cos(a),math.sin(a); t=min([(x1-c[0])/dx if dx>1e-6 else 1e9,(x0-c[0])/dx if dx<-1e-6 else 1e9,(h-c[1])/dz if dz>1e-6 else 1e9,(0-c[1])/dz if dz<-1e-6 else 1e9]); P.append((x,y,z)); P.append((c[0]+dx*t,y,c[1]+dz*t))
    base.mesh(name,P,[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)],m(mt),False)
    if lines:
        for z in np.arange(.3,h,.30):
            X=sorted(x for (x,z_),(x2,z2) in zip(rim,rim[1:]+rim[:1]) if (z_-z)*(z2-z)<=0); seg=[(x0,X[0]),(X[-1],x1)] if X else [(x0,x1)]; [cube(((a+b)/2,y-.01,z),(b-a,.02,.022),'PkG','holb',bevel=0) for a,b in seg]
    import melt; rg=np.random.default_rng(seed); L=[]
    for i in range(150):
        x,z=rim[rg.integers(0,n)]; l=rg.uniform(.10,.55)*(1 if z>.5 else .3); sw=rg.uniform(-.10,.10); o=rg.uniform(-.05,.05); L.append(np.array([(x+o+sw*t+.02*math.sin(7*t+i),y-.03-.05*math.sin(pi*t)*rg.uniform(.5,1),max(.012,z+.03-l*t)) for t in np.linspace(0,1,24)]))
    melt.tubes(L,.013); PK.pile((c[0]-.1,y-.30),.50,.14,240,.013,2,floor=.0)
def bites(y,c,rx,rz,n=90,seed=3,rad=.014): PK.splash((c[0],y-.1,c[1]),n,(.5,1.5),(-.3,1.),seed,rad)
def blades(n=420,plastic=0,w=1.6,seed=2,h=(.10,.30),d=1.0):
    """grass, seen from the height of an ant. plastic: all of it the same"""
    r=random.Random(seed); B={'PkPaper':([],[]),'PkS':([],[])}
    for i in range(n):
        if plastic: x=(i%42-20.5)*w/21+.0; y=(i//42)*.11; l=h[1]*.8; b=.02*(-1 if i%2 else 1); q=.0
        else: x=r.uniform(-w,w); y=r.uniform(0,d); l=r.uniform(*h); b=r.uniform(-.09,.09); q=r.uniform(-.03,.03)
        k=.010 if not plastic else .012; P=[(x-k,y,0),(x+k,y,0),(x+b*.4+k*.8,y+q,l*.55),(x+b*.4-k*.8,y+q,l*.55),(x+b,y+q,l)]; Q,F_=B['PkPaper' if i%3 else 'PkS']; c=len(Q); Q+=P; F_+=[(c,c+1,c+2,c+3),(c+3,c+2,c+4)]
    for k,(Q,F_) in B.items(): base.mesh('blade',Q,F_,m(k),False)
def pool(at,R=1.25):
    """a paddling pool"""
    x,y=at; g=root('pool',Tr((x,y,0))); [rods([((R*math.cos(a),R*math.sin(a),z),(R*math.cos(a+2*pi/40),R*math.sin(a+2*pi/40),z),.085) for a in(2*pi*i/40 for i in range(40))],mt,'poolr',10,g) for z,mt in((.08,'PkR'),(.23,'PkPaper'),(.38,'PkR'))]; rods([((0,0,.02),(0,0,.33),R)],'PkS','poolw',48,g)
def splash_(at,n=26,seed=3,k=1.):
    r=random.Random(seed)
    for i in range(n): a=r.uniform(0,2*pi); q=r.uniform(.2,.75)*k; z=r.uniform(.15,.85)*k; o=ball((at[0]+q*math.cos(a),at[1]+q*math.sin(a),at[2]+z),(.05*k,.05*k,.09*k),'PkTear','spl',None,12,rot=(0,math.cos(a)*.7,0))
