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
E=dict(calm=dict(shock=.3),talk=dict(aa=.7,shock=.3),shock=dict(shock=1.,gape=.45),wide=dict(shock=1.),frown=dict(frown=1.),stern=dict(frown=1.,slit=.35),smile=dict(smile=1.),grin=dict(proud=1.,smile=.6),proud=dict(smile=1.,soft=.5,blink=1.),shut=dict(blink=1.,smile=.6),half=dict(blink=.45),sad=dict(frown=1.2,blink=.2),slit=dict(slit=.8,frown=.6),yell=dict(gape=1.,shock=.8),bored=dict(bored=1.),boredtalk=dict(bored=.8,aa=.7),think=dict(think=1.),broken=dict(frown=.35,shock=1.15))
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
def hit(*to):
    """where the red lines of his shots end: at the first place alone (hit), or one line for each (h0, h1 ..)"""
    def f(s): s.PT.update({'hit':tuple(to[0])}|{f'h{i}':tuple(q) for i,q in enumerate(to)})
    return f
def halfthing(make,cut,hit,away=(.4,-.9,.2),**kw):
    """goes into extra=: a thing that is spaghetti up to the height `cut`"""
    def f(s):
        import melt; s.PT['hit']=tuple(hit); g=make(); O=[o for o in g.children_recursive if o.type in('MESH','CURVE','FONT')]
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
        if h is not None: him(s,**{**dict(at=HM,yaw=70,look=(1.4,.8,1.5),tail=False),**h})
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
 ketchup=(('KETCHUP 500 ML','$4.00','80¢ PER 100 ML'),('KETCHUP 1 L','$5.00','50¢ PER 100 ML')),
 eggs=(('EGGS, 12','$3.00','25¢ EACH'),('VALUE PACK, 13','$5.20','40¢ EACH')),
 spag=(('SPAGHETTI 500 G','$1.00','20¢ PER 100 G'),('SPAGHETTI 1 KG','$2.01','20.1¢ PER 100 G')))
SIGN=dict(ketchup=('3','KETCHUP'),eggs=('6','EGGS'),spag=('9','SPAGHETTI'),cans=('7','BEANS'))
def goods(what,shot='',hot='',wet=0):
    """shot: '' both are there, 'a' or 'b' is spaghetti, 'x' only the thirteenth egg. hot: whose unit price is red, because he reads it. wet: the first bottle sweats"""
    a,b=PAIR[what]
    if what=='ketchup': F=(lambda q:SH.ketchup(q,.66),lambda q:SH.ketchup(q,.98))
    if what=='eggs': F=(lambda q:SH.eggs(q,12,.95),lambda q:SH.value13((q[0]-.15,q[1]-.02,q[2]),egg='x' not in shot))
    if what=='spag': F=(lambda q:SH.spagbox(q,.95),lambda q:SH.spagbox(q,1.,big=1))
    for i,(q,t) in enumerate(((A_,a),(B_,b))):
        if 'AB'[i] in shot: pass      # already in his cart
        elif 'ab'[i] in shot: SH.onshelf(q[0],Z2,w=.20 if i else .16,h=.17 if i else .13,n=90,seed=3+i,floorpile=.34)
        else: F[i](q)
        SH.tag((q[0],TY,Z2-.155),*t,w=.42,hot='ab'[i] in hot)
    if wet:
        r=.0555
        for a,z,s in((-52,.150,.0075),(-20,.158,.0055),(34,.152,.0080),(58,.120,.0065),(-60,.060,.0070),(62,.040,.0080),(-34,.182,.0065),(16,.188,.0070),(-46,.022,.0055),(30,.030,.0060)): e=math.radians(a); q=r*(.72 if z>.17 else 1.); T.drop((A_[0]+q*math.sin(e),A_[1]-q*math.cos(e)-.002,A_[2]+z),s)
def aisle(what='ketchup',shot='',h={},t=None,n=None,g=None,extra=None,seed=2,both=1,hot='',wet=0,sign=1,calm=0):
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,seed,gaps=((-.62,1.12,2),)); goods(what,shot,hot,wet)
        if sign: SH.hang(SIGN[what],(2.3,.2,2.85))
        if both: SH.shelves(-7,7,seed+5,y=-4.7,face=1,calm=calm)
        if h is not None: him(s,**h)
        if t is not None: one(s,'t','todd',**{**dict(at=(1.75,.25),yaw=-72,look=(-1.,.3,1.6)),**t})
        if n is not None: push(s,'n','nana',**{**dict(at=(2.4,-.35),yaw=-90,look=(.4,.9,.5),hz=1.02,far=.34),**n})
        if g is not None: one(s,'g','guard',**g)
        if extra: extra(s)
    return f
def beans(h={},t=None,whole=1,extra=None,g=None,sign=1,hit=(),bigc=1):
    """the pyramid of cans. It stands at the right"""
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,4,y=2.6)
        if bigc: import beanlady as BL; BL.bigcan(BIGC,-6,lid=0,k=1.25)
        if whole==2:
            SH.heap((.55,.45),1.1,1.0,900,9,7,.0125); SH.pyramid(4,(SH.PX,SH.PY+.35)); r=random.Random(6)
            for i in range(11):
                q=(r.uniform(-.7,1.3),r.uniform(-.9,.2),r.uniform(.5,2.4)); SH.can(q,'ShR' if i%2 else 'ShW',1.6).rotation_euler=(r.uniform(-1.4,1.4),r.uniform(-1.4,1.4),0); s.PT[f'h{i}']=(q[0],q[1]-.05,q[2]+.1)
            PK.splash((.4,.0,1.1),80,(.4,1.3),(.1,1.),4,.0135)
        elif whole: Q=SH.pyramid(8,hit=hit); s.PT.update({f'h{i}':q for i,q in enumerate(Q)}); SH.bogo((SH.PX,SH.PY-.62,1.42) if sign==2 else (SH.PX,SH.PY,3.50)) if sign else None
        if h is not None: him(s,**{**dict(at=(-1.35,-.25),yaw=70,look=(.4,.3,1.6)),**h})
        if t is not None: one(s,'t','todd',**{**dict(at=(2.15,-.25),yaw=-70,look=(-1.35,-.2,1.6)),**t})
        if extra: extra(s)
    return f
BIGC=(-.72,.75)      # the giant can beside the beans: somebody is in it
def cartby(at=(-.2,-.55),turn=-90,load=.3): return lambda s:LO.cart(at,turn,load=load)
def noodlesin(k='h',load=.3,n=60):
    """he drops an armful of spaghetti into the cart in front of him"""
    def f(s):
        import melt; a=s.A[k]; q=[a.grip(S,0).translation for S in('Right','Left')]; c=(q[0]+q[1])/2; rg=np.random.default_rng(4); A=[]; u=np.linspace(0,1,36)
        for i in range(n):
            p=np.array(q[0].lerp(q[1],rg.uniform(-.1,1.1)))+rg.normal(0,.03,3)+[.10,0,0]; l=rg.uniform(.15,.45); w=rg.uniform(-.14,.14); A.append(np.stack([p[0]+w*np.sin(u*3.1)+.03*np.sin(u*9+i),p[1]+.09*np.cos(u*3.1+i),p[2]+.07*np.sin(u*3.1)-l*u**1.4],1))
        melt.tubes(A,.0115)
    return f
def offshelf(x,w=.16,y1=.84,z1=.86,n=90,seed=5):
    """the spaghetti slides off the shelf and drops straight into the cart that stands under it"""
    def f(s):
        import melt; rg=np.random.default_rng(seed); u=np.linspace(0,1,44); A=[]
        for i in range(n):
            a=rg.uniform(0,.35); b=rg.uniform(.45,1.); q=a+(b-a)*u; x0=x+rg.uniform(-w,w); y=np.where(q<.3,1.30-.62*q,1.114-(1.114-y1)*np.minimum(1,(q-.3)/.25))+rg.uniform(-.04,.04); z=np.where(q<.3,Z2+.05+.10*np.sin(q/.3*2.4),Z2+.117-(Z2+.117-z1)*((q-.3)/.7)**1.5); A.append(np.stack([x0+.035*np.sin(u*8+i)+rg.uniform(-.05,.05)*u,y+.02*np.cos(u*7+i),z+.012*np.sin(u*9+i)],1))
        melt.tubes(A,.0115)
    return f
LIFT=H((.12,.42,-.02),(-.2,.9,.1),(0,0,1),24)
@env(**SHOP)
def signscene2(s):
    """Todd, and the sign that settles it"""
    SH.floor(); SH.shelves(-7,7,4,y=1.6); SH.paysign((.12,.30),last=0); one(s,'t','todd',(-.20,.06),4,look=(-1.6,-2.4,1.5),face='boredtalk',L=H((.66,.08,.17),(1,.05,.0),(0,1,0),30,(.2,-.4,-1),point=1))
@env(**SHOP)
def signscene3(s):
    """he has stepped aside, and there is one more line: he points at it"""
    SH.floor(); SH.shelves(-7,7,4,y=1.6,calm=1); SH.paysign((.12,.30)); one(s,'t','todd',(-1.02,.10),38,look=(-1.9,-2.4,1.5),face='boredtalk',L=H((-.60,.20,1.40),(1,.05,-.02),(0,1,0),30,(.2,-.4,-1),point=1,world=1))
@env(**SHOP)
def beanwoman(s):
    import beanlady as BL
    SH.floor(); BL.bigcan((0,0),-8,lid=1.02); [setattr(PK.ball((x,y,z),(.085,.058,.058),'ShR','can_bean',None,10),'rotation_euler',(x*9,z*7,0)) for x,y,z in((-.42,-.1,1.35),(-.55,.0,1.75),(.48,-.15,1.25),(.62,-.1,1.62),(-.33,-.2,1.98),(-.70,-.1,1.12))]; one(s,'b','beans',(0,0),-14,look=(-1.1,-3,1.45),face='talk',R=H((.34,.24,.16),(.5,.4,1),(0,1,.1),4),L=H((.34,.24,.16),(.5,.4,1),(0,1,.1),4))
def eggsin(s):
    """the dozen that is left goes into the cart as well"""
    g=SH.eggs((0,0,0),12,.95); g.matrix_world=Tr((.10,.02,1.14))@Rx(24)@Matrix.Scale(.95,4)
def radio(s):
    G=s.A['g'].grip('Right',0).translation; g=PK.root('radio',Tr(G+V((0,-.02,.05)))@Rz(-30)); cube((0,0,0),(.065,.04,.15),'PkK','radiob',g,bevel=.008); rods([((.02,0,.07),(.02,0,.19),.007)],'PkK','radioa',8,g)
OPEN=H((.0,.50,.06),(-.2,.85,.35),(-1,0,0),62)
def opengun(n,k='h',nxt=0):
    """the shared revolver (film/revolver.py) open in his right hand. n: how many of the seven chambers are full. nxt: the next bullet is half in. The camera (overgun in panels.py) looks over the grip, with his eyes"""
    def f(s):
        import shrimp as S_,revolver as RV; a=s.A[k]; M=S_.gun_matrix(a,0); RV.revolver(1,n,out={n:.02} if nxt else {}).matrix_world=M; s.gunM=M; s.PT['cyl']=tuple(RV.axis(M,1).translation)
        for q_,ob in a.p.parts.items():
            if not q_.startswith('hand'): ob.hide_render=True
    return f
def empties(at=(0,0),n=26,fall=7,seed=3,k=2.1):
    """his empty shells on the floor, and more on their way down. Too many to count: a reload happens between the pictures"""
    def f(s):
        import revolver as RV; r=random.Random(seed)
        for i in range(n+fall):
            a=r.uniform(0,6.283); q=.24*math.sqrt(r.random()); up=i>=n; z=.012 if not up else .10+.075*(i-n)+r.uniform(-.02,.02)
            p=V((at[0]+q*math.cos(a)*(.45 if up else 1.25),at[1]+q*math.sin(a)*(.45 if up else .8),z)); d=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1) if up else 0)).normalized()*.014*k; b=p+d*2; rods([(p,b,.0056*k)],'PkS','shell',20); rods([(p-d*.08,p,.0066*k)],'PkS','shellrim',20); rods([(b,b+d*.02,.0046*k)],'PkK','shellhole',20)
    return f
def hisgun(n,day=0,**k):
    """only his hands and the open gun"""
    def g(s): him(s,at=HP if day else (0,0),yaw=20,look=(HP[0]+.1,HP[1]-1,1.) if day else (.1,-.8,1.1),face='slit',R=OPEN,tail=False); opengun(n,**k)(s)
    if day:
        @env(**DAY)
        def f(s): LO.lot(); g(s)
    else:
        @env(**SHOP)
        def f(s): SH.floor(); SH.shelves(-7,7,4,y=2.6,calm=1); g(s)
    return f
def tower(c,h=3.05,R=.36,seed=3,n=420):
    """ten feet of spaghetti on the cart at c: a column that leans a little and hangs over the sides"""
    import melt; rg=np.random.default_rng(seed); u=np.linspace(0,1,44); A=[]; z0=.80
    lean=lambda z:(.05*np.sin((z-z0)*2.1),.03*np.sin((z-z0)*1.6)); rad=lambda z:R*(1-.52*np.clip((z-z0)/(h-z0),0,1)**1.4)*(1+.10*np.sin(z*5.3))
    for i in range(n):
        z=z0+(h-z0)*(i+.5)/n; a=rg.uniform(0,6.28); w=rg.uniform(1.2,3.6)*rg.choice([-1,1]); dz=rg.uniform(.05,.42)*u**1.3; zz=z+.10*np.sin(u*3.1)-dz; r=rad(zz)*rg.uniform(.86,1.10); th=a+w*u; lx,ly=lean(zz); A.append(np.stack([c[0]+lx+r*np.cos(th),c[1]+ly+r*np.sin(th),np.maximum(zz,.5)],1))
    for i in range(34): a=rg.uniform(0,6.28); r=u*R*.62; A.append(np.stack([c[0]+lean(h)[0]+r*np.cos(a+u*3),c[1]+r*np.sin(a+u*3),h+.13*np.cos(u*1.5)+.02*np.sin(u*9+i)-.1*u],1))
    for i in range(46): a=rg.uniform(0,6.28); l=rg.uniform(.2,.62); r=R*(.7+.42*np.minimum(1,u/.4)); A.append(np.stack([c[0]+r*np.cos(a+.3*u),c[1]+r*np.sin(a+.3*u),1.12+.08*np.sin(u*4)-l*np.clip((u-.35)/.65,0,1)],1))
    melt.tubes(A,.0135); g=PK.cube((c[0],c[1],(z0+h)/2-.1),(R*.9,R*.9,h-z0-.35),'ShG','runner_core',bevel=.1)
def cartc(at,turn): a=math.radians(turn); return (at[0]-math.sin(a)*.50,at[1]+math.cos(a)*.50)      # the middle of the basket of a cart whose handle is at `at`
def towercart(at,turn=-90,h=3.05): return lambda s:(LO.cart(at,turn,load=1.),tower(cartc(at,turn),h))
@env(**SHOP)
def towerin(s):
    """he comes round the corner with ten feet of it"""
    SH.floor(); SH.shelves(-7,7,4,y=1.7,calm=1); SH.hang(('9','SPAGHETTI'),(2.0,.9,2.95)); push(s,'h','shrimp',(-.95,.15),84,look=(3,.6,1.6),face='calm',load=1.,clip='37_01',t0=.62); a=math.radians(84); d=V((math.sin(a),-math.cos(a)))*(.46+.50); tower((-.95+d.x,.15+d.y),3.05)
def scoop(s):
    """his arm under the noodles on the shelf"""
    import melt; rg=np.random.default_rng(6); u=np.linspace(0,1,36); q=s.A['h'].grip('Right',0).translation; e=V(s.shoulder(s.A['h'])); A=[]
    for i in range(70):
        t=rg.uniform(-.12,.42); p=np.array(q.lerp(e,t)); a=rg.uniform(-.09,.09,2); l=rg.uniform(.10,.40); x=(u-.5)*2; A.append(np.stack([p[0]+a[0]+.04*np.sin(u*6+i),p[1]+x*.085,p[2]+.075+a[1]*.4-l*np.abs(x)**2.6],1))
    melt.tubes(A,.0115)
def halfegg(s):
    """the thirteenth egg, halfway: the top is still an egg, the rest runs out of it and flies on"""
    import melt; x,y,z=EGG13; o=PK.ball((x,y,z+.030),(.088,.088,.130),'ShW','eggs13egg'); s.half=lambda R:(bpy.context.view_layer.update(),melt.freeze(o,melt.below(z+.018,.012))); rg=np.random.default_rng(7); u=np.linspace(0,1,34); A=[]
    for i in range(80):      # out of the shell and down over the carton
        a=6.283*i/80+rg.uniform(-.05,.05); l=rg.uniform(.05,.17); r=.040+.026*np.sin(np.minimum(1,u*1.6)*1.57)*rg.uniform(.6,1.3); A.append(np.stack([x+r*np.cos(a+.5*u),y+r*np.sin(a+.5*u),z+.016+.004*np.sin(u*9+i)-l*u**1.3],1))
    for i in range(46):      # and away from him, the way the bullet went
        d=np.array([rg.uniform(.2,.9),rg.uniform(-1.1,-.2),rg.uniform(-.25,.8)]); d/=np.linalg.norm(d); l=rg.uniform(.08,.26); p=np.array([x+.02,y,z])+rg.normal(0,.010,3); q=np.cross(d,[0,0,1]); w=.016*np.sin(u*rg.uniform(6,11)+i)*u; A.append(p+d*l*u[:,None]+q*w[:,None]-np.stack([0*u,0*u,.10*u**2],1))
    melt.tubes(A,.0036)
EGG13=(.72-.15+(.166+.092-.036+.010)*1.2,GY-.02,Z2+.056*1.2)
def wave(s):
    """the pyramid as spaghetti: a hill, and noodles that come at us"""
    SH.heap((.55,.55),1.55,2.45,1900,16,7,.0125); PK.splash((.3,.2,2.1),90,(.5,1.6),(.1,1.),4,.0135); PK.splash((.7,-.3,.7),60,(.5,1.3),(.1,.8),6,.0135); SH.bogo((.55,.75,3.55))
    r=random.Random(2); [SH.can((r.uniform(-.8,1.8),r.uniform(-.9,-.2),.9+r.uniform(0,1.9)),'ShR',1.5).__setattr__('rotation_euler',(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,3))) for _ in range(4)]
def aislewreck(s):
    """what he leaves behind him: the beans, all of them"""
    SH.heap((3.3,-.15),1.25,1.55,1500,14,7,.0125); r=random.Random(4)
    for i in range(7): SH.can((r.uniform(1.5,3.2),r.uniform(-1.9,-.9),.14),'ShR' if i%2 else 'ShW',1.72).rotation_euler=(pi/2,0,r.uniform(0,3))
def escort(hf='calm',gf='stern',extra=None,h={},g={}):
    """out, to the left, past everything"""
    @env(**SHOP)
    def f(s):
        SH.floor(-14,16); SH.shelves(-7,13,4,y=1.35,calm=1); SH.hang(('9','SPAGHETTI'),(3.6,.4,2.95)); aislewreck(s)
        him(s,**{**dict(at=(-.62,.12),yaw=-84,look=(-6,-.3,1.6),face=hf,clip='37_01',t0=.62),**h})
        one(s,'g','guard',**{**dict(at=(-.05,-.52),yaw=-78,look=(-.62,.1,1.6),face=gf,clip='37_01',t0=2.15,R=H((.10,.52,.10),(-.1,1,.0),(0,0,-1),30)),**g})
        if extra: extra(s)
    return f
def till(t={},n={},load=1.,half=1,h=4.2):
    """the checkout: Todd behind it, Nana and her cart in front"""
    @env(**SHOP)
    def f(s):
        SH.floor(); SH.shelves(-7,7,8,y=3.6,calm=1); cube((1.15,.30,.45),(1.0,1.9,.90),'ShL','counter',bevel=.02); cube((1.15,.30,.92),(1.06,1.96,.05),'ShK','belt_',bevel=.01); cube((1.30,-.35,1.10),(.40,.36,.30),'ShG','till',bevel=.03); cube((1.16,-.35,1.38),(.05,.34,.22),'PkPaper','tscreen',bevel=.01); SH.tag((-.28,-.70,.70),'SPAGHETTI, ALL OF IT',"-50%","JUST GO",w=.52,yaw=-6) if half else None
        one(s,'t','todd',**{**dict(at=(2.05,.0),yaw=-80,look=(-.3,.2,1.0)),**t}); push(s,'n','nana',**{**dict(at=(-1.05,-.05),yaw=80,look=(2.,.0,1.55),hz=1.02,far=.34,load=load),**n}); a=math.radians(80); tower((-1.05+math.sin(a)*.84,-.05-math.cos(a)*.84),h)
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
def slump(s,at=DP):
    """the man, falling: no longer a man and not yet a heap"""
    SH.heap(at,.60,.34,560,3,5,.0110); PK.splash((at[0],at[1],.55),130,(.35,1.05),(.2,1.),4,.0125); PK.splash((at[0]+.05,at[1]-.1,1.0),60,(.25,.8),(-.3,1.),6,.0125)
def weep(s):
    """he has broken down: one tear under each eye"""
    a=s.A['h']
    for x in(-1,1): T.drop(a.point('Head',a.p.eye+V((x*.078,-.022,-.050)),0),.0115)
def streams(n=5):
    """what has already run down its face"""
    def f(s):
        a=s.A['u']
        for k in('eyeL','eyeR'):
            e=getattr(a,k)
            for i in range(n): T.drop(e+a.fwd*(.075+.035*i)+V((0,0,-.05-.055*i)),.013+.003*(i%2))
    return f
@env(**SHOP)
def cover(s):
    push(s,'h','shrimp',(0,0),0,look=(1.4,-1.6,1.9),face='stern',load=1.,far=.52,free='R',aim=(-1.4,-1.5,1.72)); SH.tag((-.70,-1.0,1.66),'KETCHUP 500 ML','$4.00','80¢ PER 100 ML',w=.52,yaw=16,hot=1)
