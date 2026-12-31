"""scenes.py : what stands where in SHELF LIFE. Each function returns a scene, which film.py fills in.
h Shrimp Detective in his apron, t Todd, n Nana Suplex, g the guard, w Salandra, d Daniel, u the unicorn.
In the shop we look towards +Y at the shelf: he is on the left, the goods he shoots and Todd are on the right. In the parking lot we look from the -X side: he stands at the doors on the left, Daniel is at the corral on the right."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import lot as LO,shop as SH,town as T,park as PK
from park import Tr,Rx,Ry,Rz,cube,rods,words,root,m
pi=math.pi
H=lambda at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
FOLD=dict(R=H((-.02,.26,-.27),(-.95,.25,-.05),(0,-1,.1),16),L=H((-.05,.30,-.22),(-.95,.2,-.08),(0,-1,.1),16))
REST=dict(R=H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26),L=H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26))
UP=dict(R=H((.34,.16,.34),(.1,.2,1),(0,1,.1),2,(1,-.2,-.6)),L=H((.34,.16,.34),(.1,.2,1),(0,1,.1),2,(1,-.2,-.6)))
DREAMY=dict(R=H((.02,.27,.08),(-.35,.1,1),(-1,0,0),14,(1,-.2,-.8)),L=H((.02,.27,.08),(-.35,.1,1),(-1,0,0),14,(1,-.2,-.8)))
STOP=H((.12,.42,.12),(0,.2,1),(0,1,.1),4)
SHOW=H((.10,.40,.02),(-.2,.6,.8),(-.6,.2,.6),36)
PALMUP=H((.30,.30,-.08),(.5,.7,.2),(0,0,1),8)
HIPGUN=H((.24,.10,-.44),(.05,.30,-1),(-1,.15,0),62)
GUNUP=H((.20,.26,.22),(0,.25,1),(-1,0,0),62)
E=dict(calm=dict(shock=.3),talk=dict(aa=.7,shock=.3),shock=dict(shock=1.,gape=.45),wide=dict(shock=1.),frown=dict(frown=1.),stern=dict(frown=1.,slit=.35),smile=dict(smile=1.),grin=dict(proud=1.,smile=.6),proud=dict(smile=1.,soft=.5,blink=1.),shut=dict(blink=1.,smile=.6),half=dict(blink=.45),sad=dict(frown=1.2,blink=.2),slit=dict(slit=.8,frown=.6),yell=dict(gape=1.,shock=.8),bored=dict(bored=1.),boredtalk=dict(bored=.8,aa=.7),think=dict(think=1.))
def ex(q): return E[q] if isinstance(q,str) else q
def env(pk={},**k):
    def d(f): f.env=k; f.pk=pk; return f
    return d
SHOP=dict(pk={},sunon=1,amb=.8,sun=(-.35,-.8,.75),sune=2.2); DAY=dict(pk={},sunon=1,amb=.8,sun=(-.75,-.45,.7),sune=2.6)
def held(s,k,side='Right',off=(0,0,0),turn=0):
    """a place in somebody's fist, upright, its front the way he faces. off: out to his left, back, up"""
    a=s.A[k]; q=Rz(a.d['yaw']); return Tr(a.grip(side,0).translation+q.to_3x3()@V(off))@q@Rz(turn)
def him(s,at=(-1.0,.30),yaw=75,look=(.2,1.2,1.3),face='calm',aim=None,gun=0,L=None,R=None,lean=(0,0),ext=.52,who='shrimp',**kw):
    r=s.aim(aim,ext) if aim else R or (HIPGUN if gun else REST['R']); s.stand('h',who,at,yaw,look=look,face=ex(face),R=r,L=L or REST['L'],lean=lean,**kw)
    if gun or aim: s.shoot('h')
def one(s,k,who,at,yaw,look=None,face='calm',aim=None,**kw): d={**REST,**kw}; s.stand(k,who,at,yaw,look=look,face=ex(face),**d)
def push(s,k,who,at,yaw,look=None,face='calm',load=0,far=.46,free='',hz=1.03,**kw):
    """somebody behind a cart, both hands on its handle. free='R': the right hand does what kw says"""
    a=math.radians(yaw); d=V((math.sin(a),-math.cos(a),0)); q=V((*at,0))+d*far; LO.cart((q.x,q.y),yaw-180,load=load); lf=V((math.cos(a),math.sin(a),0)); W=lambda sx:H(tuple(q-d*.05+lf*sx*.19+V((0,0,hz))),(-.1,1,.0),(0,0,-1),44,world=1)
    h=dict(R=W(-1),L=W(1)); aim=kw.pop('aim',None)
    if free: h[free]=s.aim(aim,.52) if aim else kw.pop(free)
    s.stand(k,who,at,yaw,look=look,face=ex(face),**h,**kw)
    if aim: s.shoot(k)
def turn(k,cut=1.05,hit=None,away=(0,-.8,.1),**kw):
    """goes into extra=: marks who turns; panels.py calls it once the picture is posed"""
    def f(s): s.half=lambda R:s.noodle(k,cut,hit,away,**kw)
    return f
def many(*F):
    def f(s): [g(s) for g in F]
    return f
def fly(to,t=.5,k=.22):
    """a bullet on its way from the gun"""
    def f(s): m_=V(s.PT['gun']); g=V(to); p=m_.lerp(g,t); T.bullet(tuple(p),tuple((g-m_).normalized()),k,0); s.PT['fly']=tuple(p); s.PT['from']=tuple(m_); s.PT['hit']=tuple(g)
    return f
def halfthing(make,cut,hit,away=(.4,-.9,.2),**kw):
    """goes into extra=: a thing that is spaghetti up to the height `cut`"""
    def f(s):
        import melt; g=make(); O=[o for o in g.children_recursive if o.type in('MESH','CURVE','FONT')]
        def go(R): bpy.context.view_layer.update(); melt.melt(R,O,melt.below(cut),tuple(hit),away,**{'n':170,'fly':46,'rad':.0072,'fl':(.12,.42),'floor':Z2,'step':.018,'lid':.10,'fringe':40,**kw})
        s.half=go
    return f
def pt(**k): return lambda s:s.PT.update(k)
# ------------------------------------------------------------------ home
def fedora(M):
    """his own hat, on its own"""
    import shrimp as S; o=S.fedora((0,0,0)); o.matrix_world=M; return o
def home(h={},w=None,extra=None):
    """at home, by the front door: chapter 16's room (house.py), with the lump still under the rug. His hat hangs on a peg"""
    @env(pk=dict(flat=HOUSE),**{k:v for k,v in {**SHOP,'sune':1.6}.items() if k!='pk'})
    def f(s):
        import house as HS
        HS.shellroom('blr',1); HS.rug(bump=.30,ends=6); HS.cabinet(); HS.clock(h=10); HS.picture(-3.05,1.85,.52,.66); s.lamp((-1.5,-3.2,2.6),(-.5,1,.8),70,2.); s.lamp((2.5,-2.5,2.6),(1,1,.8),45,2.)
        rods([((-1.05,HS.Y1,1.88),(-1.05,HS.Y1-.16,1.92),.014)],'PkK','hook',10); fedora(Tr((-1.05,HS.Y1-.17,1.80))@Rx(38)@Ry(-8)@Matrix.Scale(1.25,4)); s.PT['hat']=(-1.05,HS.Y1-.2,1.9)
        him(s,**{**dict(at=HM,yaw=70,look=(1.4,.8,1.5),tail=False),**h})
        if w is not None: one(s,'w','salandra',**{**dict(at=(1.32,.80),yaw=-70,look=(HM[0],HM[1],1.55)),**w})
        if extra: extra(s)
    return f
HM=(.08,.80); HOUSE=dict(HsPapA=0.,HsPapB=.13,HsWood=1.,HsFloor=.13,HsTrim=0.,HsCeil=.13,HsDoor=.62,HsRugA=.62,HsRugB=0.,HsRugC=.34,HsCab=.46)
def listin(k='h',side='Right',off=(0,-.05,.10),w=.24,turn=0,tilt=0): return lambda s:SH.grocerylist(held(s,k,side,off,turn)@Rx(tilt),w)
@env(**SHOP)
def paperlist(s): SH.grocerylist(Tr((0,0,1.2)),1.)
# ------------------------------------------------------------------ the shop
Z2=SH.ROW[2]; GY=1.27; TY=1.115
A_,B_=(.10,GY,Z2),(.72,GY,Z2)      # the two suspects of a pair, on the shelf at eye level: the first one he saw, and the other
PAIR=dict(
 ketchup=(('KETCHUP 500 ML','$4.00','0.8¢ PER ML'),('KETCHUP 1 L','$5.00','0.5¢ PER ML')),
 eggs=(('EGGS, 12','$3.00','25¢ EACH'),('VALUE PACK, 13','$5.00','38.5¢ EACH')),
 spag=(('SPAGHETTI 500 G','$1.00','0.2¢ PER G'),('SPAGHETTI 1 KG','$2.01','0.201¢ PER G')))
SIGN=dict(ketchup=('3','KETCHUP'),eggs=('6','EGGS'),spag=('9','SPAGHETTI'),cans=('7','BEANS'))
def goods(what,shot='',openegg=0):
    """shot: '' both are there, 'a' or 'b' is spaghetti"""
    a,b=PAIR[what]
    if what=='ketchup': F=(lambda q:SH.ketchup(q,.66),lambda q:SH.ketchup(q,.98))
    if what=='eggs': F=(lambda q:SH.eggs(q,12,.95),lambda q:SH.value13((q[0]-.10,q[1]-.06,q[2]),extra='x' not in shot))
    if what=='spag': F=(lambda q:SH.spagbox(q,.95),lambda q:SH.spagbox(q,1.,big=1))
    for i,(q,t) in enumerate(((A_,a),(B_,b))):
        if 'AB'[i] in shot: pass      # already in his cart
        elif 'ab'[i] in shot: SH.onshelf(q[0],Z2,w=.20 if i else .16,h=.17 if i else .13,n=90,seed=3+i,floorpile=.34)
        else: F[i](q)
        SH.tag((q[0],TY,Z2-.155),*t,w=.42)
def aisle(what='ketchup',shot='',h={},t=None,n=None,g=None,extra=None,seed=2,both=1,openegg=0,sign=1):
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,seed,gaps=((-.22,1.12,2),)); goods(what,shot,openegg)
        if sign: SH.hang(SIGN[what],(2.3,.2,2.85))
        if both: SH.shelves(-7,7,seed+5,y=-4.7,face=1)
        if h is not None: him(s,**h)
        if t is not None: one(s,'t','todd',**{**dict(at=(1.75,.25),yaw=-72,look=(-1.,.3,1.6)),**t})
        if n is not None: push(s,'n','nana',**{**dict(at=(2.4,-.35),yaw=-90,look=(.4,.9,.5),hz=1.02,far=.34),**n})
        if g is not None: one(s,'g','guard',**g)
        if extra: extra(s)
    return f
def beans(h={},t=None,whole=1,extra=None,g=None,sign=1):
    """the pyramid of cans. It stands at the right"""
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,4,y=2.6)
        if whole==2: SH.heap((.55,.45),1.1,1.0,900,9,7,.0125); SH.pyramid(4,(SH.PX,SH.PY+.35)); r=random.Random(6); [SH.can((r.uniform(-.7,1.8),r.uniform(-.9,.2),r.uniform(.5,2.5)),'ShR' if i%2 else 'ShW',1.6).__setattr__('rotation_euler',(r.uniform(-1.4,1.4),r.uniform(-1.4,1.4),0)) for i in range(11)]; PK.splash((.4,.0,1.1),80,(.4,1.3),(.1,1.),4,.0135)
        elif whole: SH.pyramid(8); SH.bogo((SH.PX,SH.PY,3.50)) if sign else None
        if h is not None: him(s,**{**dict(at=(-1.35,-.25),yaw=70,look=(.4,.3,1.6)),**h})
        if t is not None: one(s,'t','todd',**{**dict(at=(2.15,-.25),yaw=-70,look=(-1.35,-.2,1.6)),**t})
        if extra: extra(s)
    return f
def cartby(at=(-.2,-.55),turn=-90,load=.3): return lambda s:LO.cart(at,turn,load=load)
def noodlesin(k='h',load=.3,n=60):
    """he drops an armful of spaghetti into the cart in front of him"""
    def f(s):
        import melt; a=s.A[k]; q=[a.grip(S,0).translation for S in('Right','Left')]; c=(q[0]+q[1])/2; rg=np.random.default_rng(4); A=[]; u=np.linspace(0,1,36)
        for i in range(n):
            p=np.array(q[0].lerp(q[1],rg.uniform(-.1,1.1)))+rg.normal(0,.03,3)+[.10,0,0]; l=rg.uniform(.15,.45); w=rg.uniform(-.14,.14); A.append(np.stack([p[0]+w*np.sin(u*3.1)+.03*np.sin(u*9+i),p[1]+.09*np.cos(u*3.1+i),p[2]+.07*np.sin(u*3.1)-l*u**1.4],1))
        melt.tubes(A,.0115)
    return f
LIFT=H((.12,.42,-.02),(-.2,.9,.1),(0,0,1),24)
@env(**SHOP)
def signscene2(s):
    """Todd, and the sign that settles it"""
    SH.floor(); SH.shelves(-7,7,4,y=1.6); SH.paysign((.22,.30),k=1.10); one(s,'t','todd',(-.84,.12),12,look=(-.1,-2.6,1.5),face='bored',L=H((.40,.20,.06),(1,.15,.20),(0,1,0),62,(.2,-.4,-1),point=1))
@env(**SHOP)
def beanwoman(s):
    import beanlady as BL
    SH.floor(); SH.shelves(-7,7,4,y=2.6); BL.bigcan((0,0),-8); one(s,'b','beans',(0,0),-14,look=(-1.1,-3,1.45),face='talk',R=H((.34,.24,.16),(.5,.4,1),(0,1,.1),4),L=H((.34,.24,.16),(.5,.4,1),(0,1,.1),4)); PY_=SH.PY; SH.pyramid(8,(1.95,1.2))
def eggsin(s):
    """the dozen that is left goes into the cart as well"""
    g=SH.eggs((0,0,0),12,.95); g.matrix_world=Tr((.10,.02,1.14))@Rx(24)@Matrix.Scale(.95,4)
def radio(s):
    G=s.A['g'].grip('Right',0).translation; g=PK.root('radio',Tr(G+V((0,-.02,.05)))@Rz(-30)); cube((0,0,0),(.065,.04,.15),'PkK','radiob',g,bevel=.008); rods([((.02,0,.07),(.02,0,.19),.007)],'PkK','radioa',8,g)
def volley(to,n=9,k=.17):
    """one bullet behind the other, all the way from the gun to the beans"""
    def f(s):
        g=V(s.PT['gun']); q=V(to); r=random.Random(5)
        for i in range(n): p=g.lerp(q,.12+.85*i/(n-1)); SH.bul((p.x,p.y+r.uniform(-.05,.05),p.z+r.uniform(-.07,.07)),tuple((q-g).normalized()),k,0)
        s.PT['hit']=tuple(q)
    return f
def reload(side=1,n=46,look=None,big=1):
    """the drum is open and there are far too many bullets"""
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,4,y=2.6); him(s,at=(0,0),yaw=20*side,look=look or (.1,-.8,1.1),face='slit',R=H((.10,.40,.02),(-.2,.8,.6),(-1,0,0),62),L=H((.06,.40,.30),(-.4,.5,-.6),(0,0,-1),30)); s.shoot('h'); g=V(s.PT['gun']); L_=s.A['h'].grip('Left',0).translation; r=random.Random(3*side+7)
        for i in range(n): t=r.random(); p=L_.lerp(V((L_.x,L_.y,.1)),t); SH.bul((p.x+r.gauss(0,.05+.30*t),p.y+r.gauss(0,.04+.16*t),p.z+r.uniform(-.04,.04)),tuple(V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized()),.105*big,0)
        SH.bullets((L_.x,L_.y-.1,0),150,.75,.105*big)
    return f
def wave(s):
    """the pyramid as spaghetti: a hill, and noodles that come at us"""
    SH.heap((.55,.55),1.55,2.45,1900,16,7,.0125); PK.splash((.3,.2,2.1),90,(.5,1.6),(.1,1.),4,.0135); PK.splash((.7,-.3,.7),60,(.5,1.3),(.1,.8),6,.0135); SH.bogo((.55,.75,3.55))
    r=random.Random(2); [SH.can((r.uniform(-.8,1.8),r.uniform(-.9,-.2),.9+r.uniform(0,1.9)),'ShR',1.5).__setattr__('rotation_euler',(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,3))) for _ in range(4)]
def aislewreck(s):
    """what the shop looks like when he leaves it"""
    for x,y,R,H_ in((1.9,-.25,.62,.50),(3.6,.35,.55,.42),(5.6,-.30,.75,.62),(7.6,.3,.7,.6),(1.0,-2.0,.6,.5),(2.9,-2.5,.7,.6),(4.9,-1.8,.7,.6)): SH.heap((x,y),R,H_,480,4,int(x*10))
    for x,z in((.9,Z2),(2.7,SH.ROW[3]),(4.4,Z2),(6.2,Z2)): SH.onshelf(x,z,.22,.17,80,int(x*7),L=(.4,1.3),floorpile=0)
def escort(hf='calm',gf='stern',extra=None,h={},g={}):
    """out, to the left, past everything"""
    @env(**SHOP)
    def f(s):
        SH.floor(-14,16); SH.shelves(-7,13,4,y=1.35); SH.hang(('9','SPAGHETTI'),(3.6,.4,2.95)); aislewreck(s)
        him(s,**{**dict(at=(-.62,.12),yaw=-84,look=(-6,-.3,1.6),face=hf,clip='37_01',t0=.62),**h})
        one(s,'g','guard',**{**dict(at=(-.05,-.52),yaw=-78,look=(-.62,.1,1.6),face=gf,clip='37_01',t0=2.15,R=H((.10,.52,.10),(-.1,1,.0),(0,0,-1),30)),**g})
        if extra: extra(s)
    return f
def till(t={},n={},load=1.,half=1):
    """the checkout: Todd behind it, Nana and her cart in front"""
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,8,y=3.6); cube((1.15,.30,.45),(1.0,1.9,.90),'ShL','counter',bevel=.02); cube((1.15,.30,.92),(1.06,1.96,.05),'ShK','belt_',bevel=.01); cube((1.30,-.35,1.10),(.40,.36,.30),'ShG','till',bevel=.03); cube((1.16,-.35,1.38),(.05,.34,.22),'PkPaper','tscreen',bevel=.01); SH.tag((-.28,-.56,.70),'SPAGHETTI, ALL OF IT',"-50%","JUST GO",w=.52,yaw=-6) if half else None
        one(s,'t','todd',**{**dict(at=(2.05,.0),yaw=-80,look=(-.3,.2,1.0)),**t}); push(s,'n','nana',**{**dict(at=(-1.05,-.05),yaw=80,look=(2.,.0,1.55),hz=1.02,far=.34,load=load),**n})
    return f
# ------------------------------------------------------------------ the parking lot
CX=LO.CX; FIRST=1.23; HOLD_=dict(n=14,first=FIRST); YL=FIRST-13*.27      # YL: the handle of the last cart, just inside the mouth
OUT=.15; DP=(CX-.35,-6.0); DCAR=(CX-1.3,-10.2); LINE=LO.Y0-.028      # Daniel is on his way back to his car when it happens; the line on the ground is where the cart return ends
HP=(-.2,11.7)      # half a foot; where Daniel stands; where Shrimp Detective stands
def out(h=None,d=None,g=None,t=None,o=None,n=14,doors=0,dcart=None,cars=1,front=1,extra=None,row2=1,mycar=0):
    """o: how far the last cart sticks out; n: carts in the corral"""
    @env(**DAY)
    def f(s):
        LO.lot(); LO.front(doors) if front else None; LO.corral(o or 0,n=n,first=FIRST); LO.flat(CX-.95,LINE-.013,CX+.95,LINE+.013,.007,'LtRed','inline')
        if cars: LO.parked(row2=row2)
        if mycar: LO.car(DCAR,180,0)
        if h is not None: him(s,**{**dict(at=HP,yaw=25,look=(CX,-4,1.4)),**h})
        if d is not None:
            q={**dict(at=DP,yaw=180,look=(CX,6,1.5)),**d}
            if dcart is not None: push(s,'d','daniel',**{**q,**dcart})
            else: one(s,'d','daniel',**q)
        if t is not None: one(s,'t','todd',**t)
        if g is not None: one(s,'g','guard',**{**dict(at=(1.0,12.4),yaw=0,look=(-.2,11.7,1.6)),**g})
        if extra: extra(s)
    return f
def leaves(at,d=(0,-1,0),n=26,sp=(1.2,2.2,.8),seed=3,k=1.):
    """leaves and a receipt on the wind"""
    def f(s):
        r=random.Random(seed)
        for i in range(n):
            M=Tr((at[0]+r.uniform(-1,1)*sp[0],at[1]+r.uniform(-1,1)*sp[1],at[2]+r.uniform(-1,1)*sp[2]))@Rx(r.uniform(0,360))@Rz(r.uniform(0,360)); w=r.uniform(.04,.08)*k; g=root('leaf',M)
            PK.base.mesh('leafm',[(-w,0,0),(0,-w*.5,w*.12),(w,0,0),(0,w*.5,w*.12)],[(0,1,2,3)],m('PkInkR' if i%3==0 else 'ShK'),False,g)
    return f
def dheap(s,at=DP,bill=0):
    q=SH.heap(at,.62,.50,680,5,5,.0105)
    if bill: LO.money(Tr((at[0]-.10,at[1]-.36,.40))@Rz(-8)@Rx(52),.42)
def uni(**k):
    def f(s): s.A['u']=LO.unicorn(**k); a=s.A['u']; s.PT.update(eyeL=tuple(a.eyeL),eyeR=tuple(a.eyeR))
    return f
def tears(k=.030,drops=(.10,.30,.62),sides=('eyeL','eyeR')):
    def f(s):
        a=s.A['u']
        for n in sides:
            e=getattr(a,n)
            for i,z in enumerate(drops): T.drop(e+a.fwd*(.05+.02*i)+V((0,0,-z)),k*(1+.18*i))
    return f
@env(**SHOP)
def cover(s):
    push(s,'h','shrimp',(0,0),0,look=(1.4,-1.6,1.9),face='stern',load=1.,far=.52,free='R',aim=(-1.4,-1.5,1.72)); SH.tag((-.70,-1.0,1.66),'KETCHUP 500 ML','$4.00','0.8¢ PER ML',w=.52,yaw=16)
