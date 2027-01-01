"""scenes.py : what stands where in HOUSE ARREST. Each function returns a scene, which film.py fills in. s Shrimp Detective, w Salandra, c Chief Eel, b and q the burglars, d Daniel, v the hot dog vendor, and the townspeople.
At home (home18.py) Salandra is on the left and he is on the right. In the parking lot (lot.py of chapter 17) the two of them are on the left, the cart and the wind on the right."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import park as PK,arrest as A,lot as LO,town as T
from park import Tr,Rx,Ry,Rz,cube,ball,rods,words
pi=math.pi
H=lambda at,dir,palm,grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
W=lambda at,dir,palm,grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,world=1,**k)
EXPR=dict(calm={},frown=dict(frown=.7),happy=dict(smile=1.,aa=.25),smile=dict(smile=1.),talk=dict(aa=.45),talk2=dict(aa=.6,smile=.4),tired=dict(blink=.45),half=dict(blink=.35,smile=.3),shut=dict(blink=1.),shock=dict(shock=1.,gape=.5),wide=dict(shock=1.),stern=dict(frown=1.),yell=dict(frown=1.,gape=.8),squint=dict(frown=.9,blink=.30),sly=dict(smile=.7,frown=.35),sad=dict(blink=.28,frown=.0,oo=.2),love=dict(smile=1.,shock=.55,aa=.3))
def E(n): return EXPR[n] if isinstance(n,str) else n
POINT=H((.10,.52,.30),(0,1,.05),(-1,0,0),62,point=1); LICK=H((.04,.46,.21),(-.15,.0,1),(0,-1,0),62,point=1); HIGHF=H((.34,.16,.55),(.05,.1,1),(0,-1,0),62,(1,-.2,.2),point=1); UPF=H((.12,.30,.42),(0,.1,1),(0,-1,0),62,point=1); HIP=H((.24,.02,-.38),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0)); OPEN=H((.34,.28,.02),(.6,.8,.2),(0,0,1),6); CLASP=dict(R=H((.05,.24,-.02),(-.5,.3,.9),(-1,0,0),30,(.9,-.2,-.8)),L=H((.05,.24,0),(-.5,.3,.9),(-1,0,0),30,(.9,-.2,-.8))); CHEER=H((.40,.10,.50),(.4,.1,1),(0,1,0),0,(1,0,.5)); REST=H((.17,.05,-.42),(0,.2,-1),(-1,0,0),18)
def who(s,k,name,at,yaw,look=None,face='calm',R=None,L=None,aim=None,ext=.5,**k2):
    a=s.stand(k,name,at,yaw,look=look,face=E(face),R=s.aim(aim,ext) if aim else R,L=L,**k2)
    if aim: s.shoot(k)
    return a
# ------------------------------------------------------------------ the parking lot
FIRST=1.23; LINE=LO.Y0-.028      # the line on the ground where the cart return ends, as in chapter 17
HEAP=(5.05,-6.0); UNI=(6.75,-5.55)      # where chapter 17 leaves them: he was on the way back to his car
def crying(s,U,big=1.):
    s.PT.update(eyeL=tuple(U.eyeL),eyeR=tuple(U.eyeR),umouth=tuple(U._m)); s.A['u']=U
    A.puddle((HEAP[0]+.65,HEAP[1]-.65,0),.95*big,3,.42)
def lotbase(s,out=.15,heap=1,uni=1,cry=1,front=1,cars=1,cartn=5,loot=0,bill=0,umoney=0,neck=26,head=20,uyaw=-50,tape=0,door=0.):
    LO.lot()
    if front: LO.front(door)
    LO.corral(out=out,n=cartn); LO.flat(LO.CX-.95,LINE-.013,LO.CX+.95,LINE+.013,.007,'LtRed','inline')
    if cars: LO.parked(which=(-3,-1,2,3),row2=0)
    if heap: PK.pile(HEAP,.66,.44); 
    if heap and umoney: LO.money(Tr((HEAP[0]-.05,HEAP[1]-.35,.50))@Rx(28)@Rz(8))
    if uni:
        U=LO.unicorn(UNI,uyaw,neck=neck,head=head,bill=bill); s.A['u']=U; s.PT['umouth']=tuple(U._m)
        if cry: crying(s,U)
    if tape: A.tape((3.6,-5.5),(8.2,-5.6),z=.85)
    if loot: carry(s,loot)
def carry(s,at,yaw=90):
    """the burglars and what they have of the house: the sack, and the fridge between them"""
    import hunt; x,y=at[:2]
    s.stand('b','burglar0',(x+.95,y),yaw,look=(x+6,y,1.5),R=H((.16,.34,-.05),(0,1,0),(0,0,1),10),L=H((.16,.34,-.05),(0,1,0),(0,0,1),10),clip='77_02'); s.stand('q','burglar1',(x-1.05,y),yaw,look=(x+6,y,1.5),R=H((.16,.34,-.05),(0,1,0),(0,0,1),10),L=H((.16,.34,-.05),(0,1,0),(0,0,1),10))
    A.fridge(Tr((x-.75,y,1.12))@Ry(90)@Tr((0,0,-.0))); k=hunt.sack(fat=1.9); k.matrix_world=Tr((x+.55,y-.1,1.95))@Matrix.Scale(1.5,4)
def couple(s,x=2.9,y=-3.6,gap=.95,who_='shrimp',yaw=(62,58),sf='calm',wf='calm',sl=(5.4,-1.5,1.2),wl=(5.4,-1.5,1.2),**k):
    q={n[2:]:v for n,v in k.items() if n.startswith('w_')}; z={n:v for n,v in k.items() if not n.startswith('w_')}
    who(s,'w','salandra',(x,y),yaw[0],look=wl,face=wf,**q); who(s,'s',who_,(x+gap,y+.05),yaw[1],look=sl,face=sf,**z)
def lotscene(pair=1,leaves=0,extra=None,base={},**k):
    def f(s):
        lotbase(s,**base)
        if pair: couple(s,**k)
        if leaves: blow(leaves)
        if extra: extra(s)
    return f
def blow(n,x=(-3,10),y=(-6,0),z=(.4,3.6),seed=3):
    rg=random.Random(seed); A.leaves([(rg.uniform(*x),rg.uniform(*y),rg.uniform(*z)) for _ in range(n)],seed)
def side(out=.15,he=None,leaves=0,extra=None,cars=0,heap=0,n=14):
    """the row of carts from the side, seen towards -X: he is on the left, the carts are on the right"""
    def f(s):
        LO.lot(); y=LO.corral(out=out,n=n,first=FIRST); s.cy=y; LO.flat(LO.CX-.95,LINE-.013,LO.CX+.95,LINE+.013,.007,'LtRed','inline')
        if cars: LO.parked(which=(-1,-2,-3),row2=0)
        if he: he(s,y)
        if leaves: blow(leaves,(3,6.6),(-4,2.5),(.2,2.4))
        if extra: extra(s,y)
    return f
def talkcart(face='talk',yaw=180,lean=(16,0),dy=-1.05):
    def f(s,y): who(s,'s','shrimp',(5.4,y+dy),yaw,look=(5.4,y+.2,.98),face=face,lean=lean,R=H((.13,.40,-.14),(0,1,-.4),(0,0,-1),25))
    return f
def fingertip(s,k='s'):
    G=s.A[k].grip('Right',0); s.PT['tip']=tuple(G@V((0,-.03,.09)))
SKYP=(6.8,2,6.2)
def windpasta(s):
    lotbase(s,cry=0,neck=-14,head=-22,uyaw=-20); who(s,'w','salandra',(3.0,-4.3),165,look=(3.6,8,13),face='wide',R=CLASP['R'],L=CLASP['L']); who(s,'s','shrimp',(3.95,-4.2),170,look=(3.6,8,13),face='calm',tail=False,R=H((.22,.06,-.30),(0,.4,-1),(-1,0,0),60)); s.shoot('s')
    M=[A.swirl(Tr((-9.5,9,12.6)),11.5,2.5,1.75),A.swirl(Tr((-8,8.5,9.6)),13.5,1.9,1.6),A.swirl(Tr((-9,8,16.6)),9,2.1,1.6,flip=1),A.swirl(Tr((-6.5,7.6,8.1)),8.5,1.25,1.4,flip=-1)]; A.gust(M,44,.062,.74); rg=random.Random(2); A.leaves([(rg.uniform(-5,11),rg.uniform(0,6),rg.uniform(4,18)) for _ in range(20)],3,.12)
# ------------------------------------------------------------------ the street without a detective
def couch(M):
    g=PK.root('couch',M); cube((0,.0,.28),(1.7,.75,.30),'PkG','couch_a',g,bevel=.06); cube((0,.34,.58),(1.7,.20,.62),'PkG','couch_b',g,bevel=.07); [cube((x,0,.42),(.20,.78,.44),'PkG','couch_c',g,bevel=.07) for x in(-.86,.86)]; [cube((x,-.05,.47),(.72,.62,.14),'PkS','couch_d',g,bevel=.05) for x in(-.38,.38)]; return g
CARRY=dict(R=H((.17,.36,-.12),(0,1,.1),(0,0,1),12),L=H((.17,.36,-.12),(0,1,.1),(0,0,1),12)); SHOULDER=dict(R=H((.16,.18,.10),(.1,.3,1),(0,1,0),60,(1,-.2,-.6)))
# ------------------------------------------------------------------ his hat, on its own
HAT_UP=H((.12,.24,.62),(0,.3,1),(0,1,0),45,(1,-.1,-.2)); HAT_LOW=H((.10,.34,-.06),(0,1,0),(0,0,1),20); HAT_OUT=H((.02,.50,.10),(0,1,.05),(0,0,1),15)
def hatin(k,side_='Right',up=.04):
    """his hat in somebody's hand"""
    def f(s): G=s.A[k].grip(side_,0); c=G.translation; A.hat(Tr(c+V((0,-.03,up)))@Rx(8)@Rz(20))
    return f
def flyhat(s): h=Tr((3.34,-5.75,2.06)); A.hat(h@Ry(28)@Rx(20),1.45); s.PT.update(hat=(3.34,-5.75,2.06),head=tuple(s.A['s'].mouth(0)))
# ------------------------------------------------------------------ at home
import home18 as HM,house as HO
CT=HM.CTOP; TB=HM.TAB; TZ=HM.TZ; CX=HM.CX
HOLD=H((.14,.38,-.06),(-.2,.9,.4),(-1,0,0),62); LOW=H((.10,.40,-.30),(-.4,.8,-.2),(-.4,-.3,.9),40); TRAY=H((.13,.40,-.10),(0,1,.1),(0,0,1),14); PRAY=H((.03,.30,.02),(0,.4,1),(-1,0,0),4); SHOW=H((.10,.42,.06),(-.2,.6,.8),(-.6,.2,.6),36)
def held(s,k,S='Right',off=(0,0,0),turn=0,tilt=0):
    a=s.A[k]; q=Rz(a.d['yaw']); return Tr(a.grip(S,0).translation+q.to_3x3()@V(off))@q@Rz(turn)@Rx(tilt)
def home(*G,**k):
    def f(s): HM.room(s,**k); [g(s) for g in G]
    return f
def on(fn,*a,**k): return lambda s:fn(s,*a,**k)
def w_(s,at,yaw,look=None,face='calm',**k): return who(s,'w','salandra',at,yaw,look=look or front_(at,yaw),face=face,**k)
def h_(s,at,yaw,look=None,face='calm',kind='husband',**k): return who(s,'s',kind,at,yaw,look=look or front_(at,yaw),face=face,**k)
def c_(s,at,yaw,look=None,face='calm',**k): return who(s,'c','chief',at,yaw,look=look or front_(at,yaw),face=face,**k)
def front_(at,yaw,z=1.5): a=math.radians(yaw); return (at[0]+3*math.sin(a),at[1]-3*math.cos(a),z)
def dust(s,k='s',S='Right',tilt=60): HO.duster(held(s,k,S,tilt=tilt))
def burg(s,i,at,yaw,R=CARRY['R'],L=CARRY['L'],k=None): return who(s,k or 'bq'[i],'burglar%d'%i,at,yaw,look=front_(at,yaw),R=R,L=L)
def tied(s,at=(0,-.2),yaw=30,face='calm',look=None,rope=1,k='c'):
    HM.chairsit(s,k,'chief',at,yaw,look=look or front_(at,yaw),face=E(face),R=H((.10,-.16,-.42),(0,-.4,-1),(0,-1,0),30),L=H((.10,-.16,-.42),(0,-.4,-1),(0,-1,0),30))
    if rope: A.rope((*at,0),.225,.18,.80,1.12,5,.014,yaw)
def looking(z=1.5): return None
# 00 the cover: an apron and a feather duster, aimed. She has his hat
def cover(s): h_(s,(.12,0),8,(-.2,-6,1.3),'stern',R=H((.05,.50,.12),(0,1,0),(-1,0,0),62)); HO.duster(held(s,'s',tilt=88)); w_(s,(-.66,.62),14,(.3,-2,1.6),'sly',R=TRAY,L=TRAY); a,b=[s.A['w'].grip(q,0).translation for q in('Right','Left')]; A.hat(Tr((a+b)/2+V((0,0,.05))))
def dishes(s): HO.kitchen(cook=0); s.lamp((-.5,-3.,2.7),(0,.5,.9),70,2.); h_(s,(-.3,.75),25,(-.75,-.3,1.5),'squint',R=H((.02,.46,.22),(0,.6,.8),(-1,0,0),50),L=H((.12,.40,.10),(-.6,.6,.4),(0,0,1),30)); G=s.A['s'].grip('Right',0).translation; HO.plate((0,0,0),food=0,k=1.); o=bpy.data.objects['plate']; o.location=G+V((0,-.02,.13)); o.rotation_euler=(math.radians(80),0,math.radians(20)); [HO.plate((.45,1.72,.925+.024*i),food=0) for i in range(7)]
def ironing(s): HM.room(s,table=0); I=Tr((-.35,-.55,0)); A.ironboard(I); A.shirt(I@Tr((0,0,.90))); h_(s,(-.25,.10),2,(-.35,-.65,.9),'stern',lean=(16,0),R=W((-.18,-.52,1.06),(0,-1,-.1),(0,0,-1),62),L=W((-.62,-.45,.95),(0,-1,-.1),(0,0,-1),6)); A.iron(I@Tr((.16,.0,.91))@Rz(180))
def dusting(s,gone=0,face='squint',vase=1):
    HM.room(s,gone)
    if vase: HO.vase(Tr((CX+.28,1.84,CT)))
    h_(s,(CX+1.22,1.50),-82,(CX+.2,1.75,1.3),face,R=W((CX+.72,1.52,1.34),(-1,.1,.1),(0,0,-1),62)); dust(s,tilt=80)
# 05 dinner
def dinner(s,face='smile',wf='talk2',ch=1,win=0,gone=0,serve=1):
    HM.room(s,gone,table=0,sides='blr'); T_=(-1.55,-.35) if win else TB; HO.table(T_)
    HM.chairsit(s,'w','salandra',(T_[0]-.92,T_[1]),90,look=(T_[0]+1,T_[1],1.5) if not win else (HM.WX[0]+.6,6,1.5),face=E(wf),R=H((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8),L=H((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8)); A.courses((T_[0],T_[1],TZ))
    h_(s,(T_[0]+.98,T_[1]+.12),-88,(T_[0]-.9,T_[1],1.25),face,R=H((.10,.42,-.16),(-.4,1,.1),(0,0,1),40),L=HIP)
def heist(s): couch(Tr((-2.65,4.6,.80))); burg(s,0,(-3.85,4.6),-90); burg(s,1,(-1.45,4.6),-90)
def heist2(s): couch(Tr((-2.65,4.6,.80))@Matrix.Scale(.8,4)); burg(s,0,(-3.52,4.6),-90); burg(s,1,(-1.80,4.6),-90)
NC=((-.72,-.55),(.42,-.55))
def evening(wf='calm',sf='sad',wl=None,sl=None,wyaw=22,syaw=-22,hat=1,wR=None,wL=None,sR=None,sL=None,wx=0.,lean=0,night=1,extra=None):
    def f(s):
        HM.room(s,3,night=night,hat=hat,jar=GUNJ); LP=H((.10,.30,-.38),(-.2,1,-.2),(0,0,-1),10)
        HM.chairsit(s,'w','salandra',(NC[0][0]+wx,NC[0][1]),wyaw,look=wl or (.42,-.6,1.2),face=E(wf),R=wR or LP,L=wL or LP,spine=6+lean); HM.chairsit(s,'s','husband',NC[1],syaw,look=sl or (.2,-4,.7),face=E(sf),R=sR or LP,L=sL or LP,spine=12)
        if extra: extra(s)
    return f
# ================================================================== the second version, to Ken's beat sheet of December 31, 2026
import corner as CO,shop as SH
GUNJ=2      # home18.room(jar=2): the jar is open and the gun looks out of it
def mv(names,d):
    bpy.context.view_layer.update(); d=d if isinstance(d,Matrix) else Tr(d)
    for o in bpy.data.objects:
        if o.name.split('.')[0] in names and o.parent is None: o.matrix_world=d@o.matrix_world
# 01 02 the memory of the last chapter
def handlist(s): HM.room(s,jar=0,table=0); w_(s,(-.80,-.1),68,(.6,-.1,1.5),'calm',R=H((.02,.52,.06),(0,1,.1),(-1,0,0),50),L=REST); h_(s,(.62,-.05),-66,(-.1,-.2,1.3),'calm',R=REST,L=REST); G=s.A['w'].grip('Right',0).translation; A.grocerylist(Tr(G+V((.10,-.05,.02)))@Rz(4)@Ry(-6),.34); s.PT['list']=tuple(G+V((.10,-.05,.02)))
def spagcart(s): SH.floor(); SH.shelves(-7,7,4,y=2.2); LO.cart((.55,.05),-90,load=1.); h_(s,(-.10,.05),78,(1.1,-.6,.95),'sad',L=W((.52,.24,1.03),(1,0,0),(0,0,-1),44),R=W((.52,-.14,1.03),(1,0,0),(0,0,-1),44))
def beanfire(s):
    SH.floor(); SH.shelves(-7,7,4,y=2.6); T_=(.55,.35,1.5); h_(s,(-1.55,-.45),68,T_,'yell',tail=False,R=s.aim(T_,.52)); s.shoot('s')
    SH.heap((.75,.50),1.35,1.35,1500,14,7,.0125); PK.splash((.55,.2,1.5),130,(.5,1.7),(.1,1.),4,.0135); SH.bogo((.75,1.2,3.0)); r=random.Random(5)
    for i in range(16):
        o=SH.can((r.uniform(-.5,2.1),r.uniform(-1.1,.1),r.uniform(.5,2.9)),'ShR' if i%2 else 'ShW',1.5); o.rotation_euler=(r.uniform(-2,2),r.uniform(-2,2),r.uniform(0,3))
    g=V(s.PT['gun']); q=V(T_)
    for i in range(6): p_=g.lerp(q,.15+.8*i/5); T.bullet((p_.x,p_.y+r.uniform(-.05,.05),p_.z+r.uniform(-.07,.07)),tuple((q-g).normalized()),.18,0)
    s.PT['tgt']=T_
# 03 04 the drive, and the shop
def driving(face='sad'):
    def f(s): CO.seats(); s.sit('s','husband',Tr((.40,.10,-.28)),0.,y=.02,z=.62,feet=((.12,-.55,.05),(.12,-.55,.05)),look=(.2,-5,1.0),face=E(face),R=W((.235,-.56,.86),(0,-1,.2),(0,0,-1),55),L=W((.565,-.56,.86),(0,-1,.2),(0,0,-1),55),spine=4)
    return f
def waiting(s): HM.room(s,0,jar=0); HM.chairsit(s,'w','salandra',(TB[0]-.90,TB[1]),62,look=(TB[0]+.3,TB[1]-2.5,1.35),face=E('tired'),R=H((.12,.34,-.16),(-.3,1,-.05),(0,0,-1),8),L=H((.02,.24,.10),(-.2,.1,1),(0,-1,0),40)); A.plate((TB[0]-.32,TB[1]-.05,TZ),None); A.plate((TB[0]+.34,TB[1]+.05,TZ),None)
def storefront(s): CO.outside(); h_(s,(1.25,3.75),160,(.75,6,1.6),'calm',R=REST,L=REST)
# 05 the three things from the list
def grab(what):
    def f(s):
        z=SH.ROW[2]; CO.inside(gaps=((-.55,1.1,2),),counter=0,back=0,thin=1); q=(.22,SH.SY,z); g=dict(milk=lambda:CO.milk(q,1.25),eggs=lambda:SH.eggs(q,12,1.05),ketchup=lambda:SH.ketchup(q,.85))[what](); dz=dict(milk=.17,eggs=.07,ketchup=.16)[what]
        h_(s,(-.27,.66),118,(.3,1.2,1.3),'stern',tail=False,R=W((q[0]-(.17 if what=='eggs' else .04),q[1]-.15,z+dz),(.75,.75,0),(.6,-.6,0),24)); s.PT['it']=(q[0],q[1],z+dz)
    return f
def attill(sf='calm',df='calm',open_=0,R=None,dR=None,extra=None,goods=1,sl=None,dl=None,s_=1,lean=(0,0)):
    """at the till: he is on the left, Deb is behind the counter on the right"""
    def f(s):
        CO.inside(open_=open_)
        if s_: h_(s,(.18,-.12),84,sl or (2.2,.0,1.52),sf,tail=False,R=R(s) if callable(R) else R or REST,L=REST,lean=lean)
        who(s,'d','deb',(2.18,.02),-88,look=dl or (.2,-.1,1.55),face=df,R=dR or W((1.80,.30,1.06),(-1,0,-.1),(0,0,-1),8),L=W((1.80,-.28,1.03),(-1,0,-.1),(0,0,-1),8))
        if goods: CO.milk((1.12,-.52,CO.CT),1.); e=SH.eggs((1.34,-.72,CO.CT),12,.8); e.rotation_euler=(0,0,math.radians(80)); SH.ketchup((1.52,-.42,CO.CT),.8)
        if extra: extra(s)
    return f
def bills(s): G=s.A['s'].grip('Right',0).translation; [CO.note(Tr(G+V((.13+.03*i,-.02-.02*i,.05+.035*i)))@Rz(6)@Ry(-14+20*i),.34) for i in(0,1)]; s.PT['bills']=tuple(G+V((.14,-.03,.07)))
NOGUN=lambda s:s.aim((2.6,-.05,1.45),.54)
def fist(s): s.PT['fist']=tuple(s.A['s'].grip('Right',0).translation)
def carout(s): CO.gunseat()
def saidit(s): HM.room(s,jar=0,table=0); w_(s,(0,0),-6,(-.3,-4,1.45),'stern',R=H((.12,.40,.20),(0,.2,1),(0,-1,0),62,point=1),L=HIP)
def drivehome(s): T.street((0,0),lid=0,hole_=0,signs=(),dash=1); CO.ride(Tr((.2,-1.3,0))@Rz(90)); s.PT['car']=(.2,-1.3,.8)
# 12 13 home from the shop
def homefrom(sf='calm',wf='calm',near=0,sl=None,wl=None,gap=.48):
    def f(s): HM.room(s,0,jar=0,hat=1,door_=0 if near else -100); w_(s,(-gap,-.3) if near else (-.62,.35),62,wl or (.7,.4,1.55),wf,**CLASP); h_(s,(gap,-.3) if near else (.70,.95),-60,sl or (-.6,.4,1.55),sf,R=REST,L=H((.10,.30,-.30),(-.6,.8,.1),(0,0,1),20)); CO.bag(held(s,'s','Left',(.10,-.08,-.12)),.8)
    return f
# 16 17 the Chief
def visit2(cf='talk',sf='calm',wf='calm'):
    def f(s): HM.room(s,door_=-100,jar=GUNJ); c_(s,(.52,1.55),12,(1.6,.2,1.5),cf,R=REST,L=REST); w_(s,(-.62,.9),110,(.5,1.5,1.6),wf,**CLASP); h_(s,(1.65,.55),-140,(.55,1.5,1.55),sf,tail=False,R=H((.12,.46,-.10),(-.2,1,-.3),(-1,0,0),62)); dust(s,tilt=95)
    return f
def cword(s): HM.room(s,jar=0); A.jar(Tr((CX+.52,1.80,CT))@Rz(-14)@Matrix.Scale(1.45,4),lid=0,gun=A.STICK); w_(s,(CX-.42,.75),38,(1.6,-1.8,1.6),'talk',R=H((.14,.36,.10),(0,.4,1),(-1,0,0),30),L=REST)
# 18 to 21 the robbers
TD=(-1.15,-.55); FKN=H((.16,.34,-.20),(-.3,1,-.05),(0,0,-1),30)
def supper(wf='calm',sf='smile',robbers='',sR=None,sat=0,wl=None,sl=None,gone=0,wL=None):
    """the table by the window. robbers: 'in' climb through it, 'sit' both have a chair"""
    def f(s):
        import hunt
        HM.room(s,gone,table=0,jar=GUNJ); HO.table(TD)
        HM.chairsit(s,'w','salandra',(TD[0]-.95,TD[1]-.05),84,look=wl or (TD[0]+1,TD[1],1.5),face=E(wf),R=FKN,L=wL or FKN)
        if sat: HM.chairsit(s,'s','husband',(TD[0]+.95,TD[1]-.05),-84,look=sl or (TD[0]-.8,TD[1],1.45),face=E(sf),R=sR or FKN,L=FKN)
        else: h_(s,(TD[0]+1.02,TD[1]+.05),-80,sl or (TD[0]-.9,TD[1],1.4),sf,R=sR or TRAY,L=HIP)
        for x,y in((-.36,-.04),(.36,-.04))+(((-.20,.30),(.22,.30)) if robbers=='sit' else ()): A.plate((TD[0]+x,TD[1]+y,TZ))
        if not sat and not sR: A.plate(tuple(s.A['s'].grip('Right',0).translation+V((0,-.02,.045))))
        if robbers=='in': crawl(s)
        if robbers=='sit':
            for i,x in((0,-.42),(1,.46)): HM.chairsit(s,'bq'[i],'burglar%d'%i,(TD[0]+x,TD[1]+.98),8 if i==0 else -10,look=(TD[0]+(.9 if i==0 else -.9),TD[1]-.3,1.45),face=E('happy' if i==0 else 'talk2'),R=H((.12,.40,-.06),(-.2,1,.3),(-1,0,0),40),L=FKN)
    return f
def tvset(M):
    g=PK.root('tv',M); cube((0,0,0),(.86,.16,.56),'PkK','tv_b',g,bevel=.03); cube((0,-.085,.02),(.74,.01,.44),'PkG','tv_s',g,bevel=.01); return g
def lamp_(M):
    g=PK.root('lamp',M); rods([((0,0,-.7),(0,0,.35),.02)],'PkS','lamp_p',10,g); PK.shell([(.13,.13,.55,0),(.22,.22,.25,0)],'PkPaper','lamp_s',g,28,2.); return g
def crowd(s):
    """seven of them, all different, and each has something of the house. She and he stand in front, close to us"""
    import hunt
    HM.room(s,1,table=0,door_=-105,jar=GUNJ); SH_=dict(R=H((.20,.10,.32),(.2,.0,1),(0,1,0),60),L=REST)
    def bg(k,i,at,yaw,**q): who(s,k,'burglar%d'%i,at,yaw,look=front_(at,yaw),**{**CARRY,**q})
    bg('b',0,(-1.90,1.05),82); bg('q',1,(-.34,1.05),82); couch(Tr((-1.12,1.05,.80))@Matrix.Scale(.56,4)@Matrix.Diagonal((1,1.3,1.3,1)))
    bg('b2',2,(.20,1.45),172); A.fridge(Tr((.20,2.28,.35))@Rx(-14)@Matrix.Scale(.9,4))
    bg('b3',3,(.56,.55),-70); tvset(Tr((.22,.43,1.02))@Rz(-70)@Matrix.Scale(.8,4)); bg('b4',4,(2.02,.95),-75); lamp_(Tr((1.66,.84,1.15))@Ry(14))
    bg('b5',5,(-1.66,-.40),62); HO.clock(x=0,z=0,h=2,mi=10); mv(('clockb','clockf','hand'),Tr((-1.34,-.60,1.20))@Rz(16)@Tr((0,-HO.Y1,0)))
    bg('b6',6,(1.68,-.35),-60,**SH_); k=hunt.sack(fat=1.5); k.matrix_world=Tr((1.86,-.18,1.84))@Matrix.Scale(1.05,4); up=H((.24,.30,.06),(.2,.7,.8),(0,0,1),2,(1,0,-.2))
    w_(s,(-.50,-1.60),48,(.5,-1.65,1.55),'yell',R=OPEN,L=OPEN); h_(s,(.52,-1.56),-52,(-.5,-1.55,1.55),'calm',tail=False,R=H((.12,.34,-.16),(-.2,1,.4),(-1,0,0),62),L=HIP); dust(s,tilt=60)
def enough(wf='squint',sf='calm',wl=None,wyaw=20):
    def f(s): HM.room(s,2,jar=GUNJ); burg(s,0,(.15,1.35),88); lamp_(Tr((.55,1.32,1.15))@Ry(14)); burg(s,1,(-2.7,1.2),88); tvset(Tr((-2.32,1.15,1.12))@Rz(88)); w_(s,(-.55,-.45),wyaw,wl or (-.2,-4,1.4),wf,R=H((.02,.27,.10),(-.3,.1,1),(0,-1,0),30),L=REST); h_(s,(.95,-.30),-70,(-.5,-.45,1.5),sf,R=REST,L=HIP)
    return f
def todishes(s):
    HO.kitchen(cook=0,back=1); s.lamp((-.5,-3.,2.7),(0,.5,.9),70,2.); L_=H((.10,.38,-.16),(-.2,1,.1),(0,0,1),10); h_(s,(-.55,.75),62,(.5,1.6,1.1),'smile',tail=False,R=L_,L=L_); a,b=[s.A['s'].grip(q,0).translation for q in('Right','Left')]; c=(a+b)/2; rg=random.Random(3)
    for x,y,z,n in((c.x,c.y,c.z+.03,11),(.55,1.70,.925,13),(.95,1.72,.925,17),(1.35,1.70,.925,9)):
        for i in range(n): HO.plate((x+rg.uniform(-.014,.014),y+rg.uniform(-.014,.014),z+.026*i),food=0)
    burg(s,0,(1.34,.42),88); tvset(Tr((1.84,.40,1.12))@Matrix.Scale(.86,4))
# 22 to 24 the Chief stays
def kidnap2(s): HM.room(s,2,table=0,jar=GUNJ,night=1); tied(s,(.10,-.55),24,'calm'); up=H((.42,.22,.02),(1,.4,-.1),(0,0,1),4,(1,0,-.2)); w_(s,(-.80,-.40),22,(.7,-4,1.6),'yell',R=up,L=up); burg(s,0,(1.9,1.1),80); tvset(Tr((2.28,1.04,1.12))@Rz(80))
def onemore(cf='talk',sf='smile'):
    def f(s): HM.room(s,2,table=0,jar=GUNJ,night=1); tied(s,(-.30,-.5),24,cf,look=(1.0,-1.0,1.5)); w_(s,(-1.15,-.25),40,(.9,-.6,1.6),'half',R=HIP,L=HIP); h_(s,(.72,-.55),-68,(-.25,-.5,1.35),sf,R=TRAY,L=HIP); A.plate(tuple(s.A['s'].grip('Right',0).translation+V((0,-.02,.045))))
    return f
def friend(cf='happy',sf='happy',wf='half',cl=None,sR=None):
    def f(s):
        HM.room(s,2,table=0,jar=GUNJ,night=1); HO.table((0,-.55)); HM.chairsit(s,'w','salandra',(-1.0,-.50),82,look=(.2,-.2,1.45),face=E(wf),R=FKN,L=FKN); tied(s,(-.05,.45),4,cf,look=cl or (.9,-.5,1.5)); HM.chairsit(s,'s','husband',(1.0,-.50),-80,look=(0,.4,1.55),face=E(sf),R=sR or H((.22,.36,.16),(.2,.6,1),(0,1,0),4),L=FKN)
        for x,y in((-.42,-.58),(.40,-.58),(0,-.22)): A.plate((x,y,TZ))
    return f
def justavisit(s):
    """the three of them at the table: he talks, and the Chief, tied up, sits beside him"""
    HM.room(s,2,table=0,jar=GUNJ,night=1); HO.table((0,-.45)); tied(s,(.05,.42),26,'smile',look=(.9,-.6,1.5)); HM.chairsit(s,'w','salandra',(-.98,-.30),74,look=(0,.4,1.45),face=E('half'),R=FKN,L=FKN); HM.chairsit(s,'s','husband',(1.02,-.30),-74,look=(-.6,-.5,1.45),face=E('talk'),R=FKN,L=FKN)
    for x,y in((-.42,-.48),(.40,-.48),(.02,-.14)): A.plate((x,y,TZ))
# 25 to 32 the evening: they sit face to face
def facing(wf='calm',sf='sad',wl=None,sl=None,lean=4,gap=.62,hat=1,**k):
    def f(s):
        HM.room(s,3,night=1,hat=hat,jar=GUNJ); later(s); LP=H((.10,.30,-.38),(-.2,1,-.2),(0,0,-1),10)
        HM.chairsit(s,'w','salandra',(-gap,-.55),82,look=wl or (gap,-.55,1.25),face=E(wf),R=k.get('wR',LP),L=k.get('wL',LP),spine=6+lean); HM.chairsit(s,'s','husband',(gap,-.55),-82,look=sl or (-gap,-.55,1.25),face=E(sf),R=LP,L=LP,spine=8+lean)
    return f
def offer(s): HM.room(s,3,night=1,hat=0,jar=GUNJ); w_(s,(0,0),0,(0,-6,1.45),'love',R=H((.10,.42,-.04),(0,1,.1),(0,0,1),12),L=H((.10,.42,-.04),(0,1,.1),(0,0,1),12)); a,b=[s.A['w'].grip(q,0).translation for q in('Right','Left')]; A.hat(Tr((a+b)/2+V((0,-.03,.05)))@Rx(6),1.1)
def cops(kind='dance'):
    """the police of Cranberry Hills. dance: against crime. guard: up and down before their own door"""
    def f(s):
        import noise as NO,hunt
        T.street((0,0),lid=0,hole_=0,signs=(),dash=1,houses=0); [T.house(x,x+w,h,i%2,'ps%d'%i,i,None) for i,(x,w,h) in enumerate(((-17,8,9.),(-9,5.8,10.4),(-3.2,6.4,8.6),(3.2,5.6,10.),(8.8,8,9.2)))]; cube((0,5.38,3.18),(5.6,.30,.80),'PkK','pboard',bevel=.02); words('POLICE',(0,5.21,3.18),.62,'LtW')
        if kind=='dance':
            c=NO.cruiser(); c.root.matrix_world=Tr((.2,2.0,0))@Rz(90)
            for k,n,x,y,yaw,w in(('k1','cop',-1.30,-.65,100,.8),('k2','hecop',.15,-.85,100,-.6),('k3','cop3',1.60,-.65,100,.8)): twerk(s,k,n,(x,y),yaw,w,look=(x+2,-7,1.2))
        else:
            who(s,'k1','cop',(-1.4,4.35),84,look=(4,4.3,1.6),R=REST,L=REST,clip='37_01',t0=.62); who(s,'k2','hecop',(1.3,4.25),-84,look=(-4,4.3,1.6),R=REST,L=REST,clip='37_01',t0=2.15)
            T.sign((3.0,3.45),('NOT','OUR','BLOCK'),name='sb1'); burg(s,0,(4.3,4.3),84); tvset(Tr((4.72,4.25,1.12))@Rz(84)); burg(s,1,(5.9,4.6),84); lamp_(Tr((6.3,4.55,1.15))@Ry(14))
    return f
def flumphat(s): HM.room(s,3,night=1,hat=0,jar=GUNJ); up=H((.13,.20,.50),(-.2,.1,1),(0,-1,0),24); h_(s,(.35,-.4),-14,(-.2,-4,1.55),'stern',kind='shrimp',R=up,L=up)
def cookieon(s): g=V(s.PT['gun']); d=(V(s.PT['aim'])-g).normalized(); s.PT['cg']=tuple(g); A.cookie(Tr(g-d*.055)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),.075,seed=2)
def outofjar(s):
    """the gun comes out of the jar, and there is a cookie on it"""
    HM.room(s,3,night=1,hat=0,jar=0); HO.cabinet(); J=(CX+.10,1.72,CT); A.jar(Tr(J)@Rz(8)@Matrix.Scale(1.25,4),lid=0); h_(s,(CX+.98,1.25),-104,(J[0]+.1,J[1]-.1,1.62),'stern',kind='shrimp',tail=False,R=W((J[0]+.20,J[1]-.14,1.60),(-.35,.1,1),(0,1,0),62)); s.shoot('s'); cookieon(s)
def acase(s): HM.room(s,3,night=1,hat=0,jar=1); w_(s,(-.62,-.05),70,(.3,-.3,1.6),'love',**CLASP); h_(s,(.35,-.4),-16,(-.2,-4,1.55),'stern',kind='shrimp',R=H((.14,.36,.26),(0,.25,1),(-1,0,0),62),L=HIP); s.shoot('s'); cookieon(s)
def alone2_old(face='smile'): return lambda s:(HM.room(s,3,hat=0,jar=1,night=1),tied(s,(.35,-.3),38,face))
# 35 to 47 the parking lot
def ask(sf='talk'): return lambda s:(lotbase(s,neck=2,head=8,uyaw=-62),who(s,'s','shrimp',(HEAP[0]-.15,HEAP[1]-1.35),62,look=(UNI[0]-.6,UNI[1]-.75,1.7),face=sf,tail=False,R=H((.16,.34,.06),(0,.6,.6),(-1,0,0),25),L=HIP))
def crouch(face='talk'):
    """he is down on one level with the cart: his feet are below the asphalt behind the row, only what is over the handle shows"""
    def f(s,y): who(s,'s','shrimp',(5.40,y-.92),180,look=(5.4,y+.25,.72),face=face,lean=(34,0),z=-.34,tail=False,R=W((5.20,y-.06,1.05),(0,1,-.3),(0,0,-1),30),L=H((.02,.30,.16),(-.7,.3,.7),(0,-1,0),8))
    return f
def flycarts(s):
    """carts in the air and carts in cars"""
    LO.lot(); LO.front(); LO.corral(out=0,n=2); CR=[(-6.6,-1.4,0,0),(-2.6,.6,14,2),(1.6,-1.0,-10,0),(9.6,-.6,8,2)]
    for x,y,t,k in CR: LO.car((x,y),t,k)
    P=[((-6.4,-3.0,1.05),(-62,0,20)),((-2.2,-1.3,1.25),(-80,20,-14)),((1.3,-2.8,1.0),(-58,10,6)),((9.0,-2.5,1.15),(-70,-24,-20)),((3.6,-5.2,2.4),(30,40,60)),((-.6,-5.0,3.1),(-40,60,110)),((5.8,-3.0,3.6),(60,20,-30)),((-4.4,-4.4,2.6),(20,-50,200)),((2.4,-1.8,4.6),(120,30,40)),((7.6,-5.6,1.5),(-20,30,-70)),((-3.4,-.4,4.4),(80,-20,140)),((8.4,-1.2,4.6),(10,80,20)),((-7.6,-2.0,4.0),(45,10,-60)),((.7,-7.0,1.5),(15,-20,80))]
    for q,(a,b,c) in P: e=LO.cart((0,0),0); e.matrix_world=Tr(q)@Rz(c)@Rx(a)@Ry(b)@Tr((0,-.45,-.6))
    for i,(x,y,t,k) in enumerate(CR): s.PT['hit%d'%i]=(x+.2,y-2.0,1.0)
    blow(36)
def handgun(s):
    import revolver as RV; lotbase(s); who(s,'w','salandra',(2.6,-3.6),70,look=(3.6,-3.6,1.55),face='stern',R=H((.02,.50,.06),(0,1,.1),(0,0,1),14),L=REST); who(s,'s','shrimp',(3.75,-3.55),-68,look=(3.0,-3.7,1.25),face='calm',tail=False,R=REST,L=HIP); G=s.A['w'].grip('Right',0).translation; g=RV.revolver(0); g.matrix_world=Tr(G+V((.05,-.02,.07)))@Rz(88)@Rx(34)@Matrix.Scale(1.25,4); s.PT['given']=tuple(G)
def windhit(half=0):
    """the wind, and the red bullet in it. half: where it was hit it is noodles already"""
    def f(s):
        T.bullet((-.35,0,6.0),V((1,0,.10)),.30,1); s.PT['hit']=(.05,0,6.05)
        if half: A.gust([A.swirl(Tr((-.10,.2,6.0)),1.5,.42,1.4,wave=.10),A.swirl(Tr((.0,.3,5.6)),1.2,.30,1.3,flip=-1,wave=.08),A.swirl(Tr((-.05,.4,6.5)),1.0,.30,1.3,wave=.08)],26,.013,.10)
        rg=random.Random(9); A.leaves([(rg.uniform(-2.2,2.2),rg.uniform(.6,2.4),6+rg.uniform(-1.4,1.4)) for _ in range(14)],7,.07)
    return f
def buried(s):
    """all of the wind, on all of the market"""
    import melt; LO.lot(); LO.front(); LO.parked(which=(-3,-1,2),row2=0); LO.corral(out=.15); rg=np.random.default_rng(5); u=np.linspace(0,1,46); Y=LO.FY; B=[]
    top=lambda x,y:6.6+3.6*np.maximum(0,1-(x/19.)**2)*np.maximum(0,1-((y-Y-3.)/5.5)**2)
    for i in range(1500):      # over the roof and down the front
        x0=rg.uniform(-18.4,18.4); l=rg.uniform(1.2,6.6)*(1-.30*np.exp(-(x0/2.2)**2)); y=np.where(u<.45,Y+5-6.0*u/.45,Y-.95-.50*np.sin((u-.45)/.55*3.1)-rg.uniform(0,.5)); f=np.clip((u-.45)/.55,0,1); x=x0+.35*np.sin(u*7+i)*(1-.6*f)+rg.uniform(-.5,.5)*f; z=np.where(u<.45,top(x0,y)+.18*np.sin(u*24+i),top(x0,Y-.9)-(l+.4)*f**1.15); B.append(np.stack([x,y,np.maximum(z,.08)],1))
    for i in range(420):      # loose loops on top
        a=rg.uniform(0,6.28); x0=rg.uniform(-16,16); y0=Y+rg.uniform(-.2,4); r=rg.uniform(.4,1.5); th=a+u*rg.uniform(3,7); x=x0+r*np.cos(th); y=y0+.6*r*np.sin(th); B.append(np.stack([x,y,top(x,y)+.15+.30*np.sin(u*9+i)],1))
    melt.tubes(B,.085)
    for x,y,R_,H_,n in((-11,11.2,3.2,1.9,520),(-4,10.6,2.6,1.4,420),(5,11.0,3.4,2.0,560),(12.5,11.2,3.4,2.2,560)): PK.pile((x,y),R_,H_,n,.075,9,seed=int(x+20))
    who(s,'w','salandra',(1.4,-6.6),172,look=(1.4,14,6),face='wide',**CLASP); who(s,'s','shrimp',(2.35,-6.5),180,look=(1.4,14,6),face='calm',tail=False,R=H((.22,.06,-.30),(0,.4,-1),(-1,0,0),60)); s.shoot('s')
def hands(s):
    """home, hand in hand"""
    LO.lot(); who(s,'w','salandra',(-.42,-5.0),10,look=(.5,-5.2,1.62),face='love',clip='37_01',t0=.62,L=W((-.02,-5.06,.90),(.2,-.2,-1),(1,0,0),30),R=REST); who(s,'s','shrimp',(.42,-5.0),-10,look=(-.5,-5.2,1.58),face='smile',tail=False,clip='37_01',t0=.62,R=W((.02,-5.06,.90),(-.2,-.2,-1),(-1,0,0),30),L=REST); s.PT['hands']=(0,-5.05,.92)
# ================================================================== round 2 of Ken's notes (December 31, 2026)
def ghost(s,k='s'):
    """the outline of the gun that is not in his hand: 110 places round its shape, for the dotted line that letters.py draws"""
    import shrimp as S,revolver as RV,cv2
    g=RV.revolver(0); g.matrix_world=S.gun_matrix(s.A[k],0); bpy.context.view_layer.update(); Mi=g.matrix_world.inverted(); im=np.zeros((900,900),np.uint8); q=lambda p:(int(450+p.y*1400),int(450-p.z*1400)); xs=[]
    for o in [g,*g.children_recursive]:
        if o.type!='MESH': continue
        X=Mi@o.matrix_world; P=[X@v.co for v in o.data.vertices]; xs+=[p.x for p in P]; [cv2.fillConvexPoly(im,cv2.convexHull(np.array([q(P[i]) for i in f.vertices],np.int32)),255) for f in o.data.polygons]; o.hide_render=True; o.hide_viewport=True
    im=cv2.morphologyEx(im,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); c=max(cv2.findContours(im,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0]; n=110; x=float(np.mean(xs))
    for i in range(n): a,b=c[int(i*len(c)/n)]; s.PT['g%03d'%i]=tuple(g.matrix_world@V((x,(a-450)/1400,(450-b)/1400)))
def fistgun(s): fist(s); ghost(s)
def tower(c,h=3.05,R=.36,seed=3,n=420):
    """chapter 17's own: ten feet of spaghetti on the cart at c: a column that leans a little and hangs over the sides"""
    import melt; rg=np.random.default_rng(seed); u=np.linspace(0,1,44); A=[]; z0=.80
    lean=lambda z:(.05*np.sin((z-z0)*2.1),.03*np.sin((z-z0)*1.6)); rad=lambda z:R*(1-.52*np.clip((z-z0)/(h-z0),0,1)**1.4)*(1+.10*np.sin(z*5.3))
    for i in range(n):
        z=z0+(h-z0)*(i+.5)/n; a=rg.uniform(0,6.28); w=rg.uniform(1.2,3.6)*rg.choice([-1,1]); dz=rg.uniform(.05,.42)*u**1.3; zz=z+.10*np.sin(u*3.1)-dz; r=rad(zz)*rg.uniform(.86,1.10); th=a+w*u; lx,ly=lean(zz); A.append(np.stack([c[0]+lx+r*np.cos(th),c[1]+ly+r*np.sin(th),np.maximum(zz,.5)],1))
    for i in range(34): a=rg.uniform(0,6.28); r=u*R*.62; A.append(np.stack([c[0]+lean(h)[0]+r*np.cos(a+u*3),c[1]+r*np.sin(a+u*3),h+.13*np.cos(u*1.5)+.02*np.sin(u*9+i)-.1*u],1))
    for i in range(46): a=rg.uniform(0,6.28); l=rg.uniform(.2,.62); r=R*(.7+.42*np.minimum(1,u/.4)); A.append(np.stack([c[0]+r*np.cos(a+.3*u),c[1]+r*np.sin(a+.3*u),1.12+.08*np.sin(u*4)-l*np.clip((u-.35)/.65,0,1)],1))
    melt.tubes(A,.0135); g=PK.cube((c[0],c[1],(z0+h)/2-.1),(R*.9,R*.9,h-z0-.35),'ShG','runner_core',bevel=.1)
def towercart(s): SH.floor(); LO.cart((.55,.05),-90,load=1.); tower((1.05,.05),4.2); h_(s,(-.10,.05),78,(1.1,-.9,1.2),'sad',L=W((.52,.24,1.03),(1,0,0),(0,0,-1),44),R=W((.52,-.14,1.03),(1,0,0),(0,0,-1),44))
def alone(face='sad',look=(-.3,-4,1.4),yaw=-8,**k): return lambda s:(HM.room(s,jar=0,table=0),h_(s,(0,0),yaw,look,face,**{**dict(R=REST,L=REST),**k}))
def basketon(s):
    """everything he came for, on the counter"""
    CO.inside(open_=1,thin=1); CO.basket(Tr((CO.CX-.10,CO.CY-.50,CO.CT))@Rz(-8),1.); h_(s,(.30,-.42),70,(CO.CX,-.3,1.2),'stern',tail=False,R=REST,L=REST); who(s,'d','deb',(2.18,.10),-88,look=(CO.CX,-.2,1.1),face='calm',R=W((1.62,.55,1.16),(-1,0,-.1),(0,0,-1),8),L=REST); s.PT['till']=(CO.CX+.1,CO.CY+.42,CO.CT+.4)
def till2(sf='calm',df='calm',bill=None,goods=1,open_=0,shelf=1,**k):
    """at the till with the basket. bill: 'his' he holds out a forty, 'both' she takes it"""
    def f(s):
        CO.inside(open_=open_,thin=1,back=shelf); R=k.get('R',REST); dR=k.get('dR') or W((1.80,.30,1.06),(-1,0,-.1),(0,0,-1),8)
        if bill: R=H((.02,.52,-.04),(0,1,.12),(0,0,1),44)
        if bill=='both': dR=W((1.12,-.02,1.33),(-1,0,-.05),(0,0,-1),44)
        h_(s,(.18,-.12),84,k.get('sl') or (2.2,.0,1.52),sf,tail=False,R=R(s) if callable(R) else R,L=REST,lean=k.get('lean',(0,0)))
        who(s,'d','deb',(2.18,.02) if bill!='both' else (2.02,.02),-88,look=k.get('dl') or (.2,-.1,1.55),face=df,R=dR,L=W((1.80,-.28,1.03),(-1,0,-.1),(0,0,-1),8))
        if goods: CO.basket(Tr((CO.CX-.02,CO.CY-.72,CO.CT))@Rz(-8),.9)
        if bill: G=s.A['s'].grip('Right',0).translation; CO.note(Tr(G+V((.17,-.03,.05)))@Rz(4)@Ry(-6),.40,'40'); s.PT['bills']=tuple(G+V((.17,-.03,.05)))
        if k.get('extra'): k['extra'](s)
    return f
def carview(s): CO.dashgun(); s.PT['cargun']=CO.DASHGUN
def comehome(s): HM.room(s,0,jar=0,hat=1,door_=-105); h_(s,(.55,1.72),-24,(-.7,-.6,1.5),'smile',tail=False,R=REST,L=H((.10,.30,-.30),(-.6,.8,.1),(0,0,1),20)); CO.bag(held(s,'s','Left',(.10,-.08,-.12)),.8); w_(s,(-1.05,-.10),128,(.5,1.6,1.5),'smile',**CLASP)
def morning(s): HM.room(s,table=0); h_(s,(.0,-.2),4,(.0,-5,1.7),'stern',R=H((.16,.34,.24),(0,.1,1),(-1,0,0),62),L=HIP); dust(s,tilt=0)
def climbing(s):
    """half through the window, seen from the room"""
    HM.room(s,0,table=0,jar=GUNJ); crawl(s,mate=0)
def climbing2(s): HM.room(s,0,table=0,jar=GUNJ); crawl(s)
def crawl(s,mate=1,face='sly'):
    """he is on his way in: the hips on the window sill, one leg still in the street, both hands on the cabinet side of it. Nobody stands in the kitchen yet. mate: the next one waits outside"""
    x=(HM.WX[0]+HM.WX[1])/2; M=Tr((x,2.20,0)); s.sit('q','burglar1',M,0.,y=.10,z=1.02,pelvis=(52,0,0),spine=14,knee=.30,feet=((.22,-.34,.50),(.10,.62,.42)),look=(-1.2,-1.6,1.35),w=.9,face=E(face),R=W((x-.34,1.72,.98),(0,-1,-.2),(0,0,-1),16),L=W((x+.34,1.74,.98),(0,-1,-.2),(0,0,-1),16))
    if mate: who(s,'b','burglar0',(x+.62,3.25),-8,look=(-1.2,-1.6,1.4),R=REST,L=REST)
def table3(s,at,**k): A.courses((*at,TZ),**k)
def later(s,look=(0,-2,1.3),face='smile'):
    """the Chief, still tied up, at the table behind them"""
    HO.table((0,.62)); tied(s,(0,1.52),0,face,look=look); A.plate((0,1.02,TZ)); A.plate((-.36,.62,TZ),None); A.plate((.36,.62,TZ),None)
def attable(s): HM.room(s,3,hat=0,jar=1,night=1); HO.table((.30,-.72)); tied(s,(.30,.12),14,'smile'); A.plate((.12,-.42,TZ)); A.plate((.62,-.70,TZ),None)
def jargrab(s):
    """his hand round the grip of the gun, whose barrel is still down in the jar. The gun is put into the fist by shoot(), so the two always fit"""
    HM.room(s,3,night=1,hat=0,jar=0); HO.cabinet(); J=(CX+.10,1.72,CT); A.jar(Tr(J)@Rz(8)@Matrix.Scale(1.45,4),lid=0); s.PT['jar']=(J[0],J[1],J[2]+.42)
    h_(s,(CX+.62,1.50),-100,(J[0]+.1,J[1]-.1,1.42),'stern',kind='shrimp',tail=False,R=W((J[0]+.05,J[1]-.03,J[2]+.64),(0,.10,-1),(-1,0,0),62),L=REST); s.shoot('s')
def twerk(s,k,n,at,yaw,w=0.,look=(0,-8,1.2),face='happy'):
    """the step of the Farty Boys (films/farty-boys/film/moves.py): hands on the knees, back flat. w -1..1: where the bounce is"""
    M=Tr((*at,0))@Rz(yaw); q=lambda sx:M@V((sx*.27,-.30,.56)); D=M.to_3x3()
    s.sit(k,n,M,0,y=.20+.03*w,z=.60+.05*w,pelvis=(40+22*w,0,0),spine=4-24*w,knee=.75,feet=((.25,-.04,0),(.25,-.04,0)),look=look,face=E(face),w=.8,R=W(tuple(q(-1)),(0,-.6,-1),(0,0,-1),20),L=W(tuple(q(1)),(0,-.6,-1),(0,0,-1),20)); s.PT['hip'+k]=tuple(M@V((0,.42,.72+.05*w)))
def onecart(he=None,front=0,cars=1):
    """the one cart that was out, and the red line. Nothing else"""
    def f(s):
        LO.lot(); y=LINE-.10; s.cy=y; LO.cart((LO.CX,y),0); LO.flat(LO.CX-1.3,LINE-.02,LO.CX+1.3,LINE+.02,.007,'LtRed','inline'); [s.PT.__setitem__('wh%d'%i,(LO.CX+a,y+b,.07)) for i,(a,b) in enumerate(((.235,.03),(-.235,.03),(.165,.86)))]
        if cars: LO.parked(which=(-1,-2,-3),row2=0)
        if he: he(s,y)
    return f
def shaking(s):
    """the cart trembles: its own wires a second and a third time, a little to each side"""
    onecart()(s); y=LINE-.10
    for i,(dx,dz,r) in enumerate(((-.045,.016,-1.6),(.045,.020,1.6))):
        e=LO.cart((LO.CX+dx,y),0); e.matrix_world=Tr((LO.CX+dx,y,dz))@Ry(r)
        for c in e.children: c.name='ghostcart'; c.data=c.data.copy(); c.data.materials.clear(); c.data.materials.append(PK.m('LtGhost'))
    for k,q in dict(c0=(-.28,-.02,1.0),c1=(.28,-.02,1.0),c2=(-.24,.90,.90),c3=(.24,.90,.90),c4=(-.22,.05,.16),c5=(.22,.05,.16)).items(): s.PT[k]=(LO.CX+q[0],y+q[1],q[2])
def squat(face='talk',look=(5.45,-2.4,.10),dx=0.,d=.78,hand=1):
    """down on his heels behind the cart"""
    def f(s,y): M=Tr((5.4+dx,y-d,0))@Rz(180); s.sit('s','shrimp',M,0,y=.12,z=.36,pelvis=(14,0,0),spine=26,knee=.35,feet=((.15,-.16,0),(.15,-.16,0)),look=look,face=E(face),R=W((5.4+.16,y-.03,1.0),(0,1,-.1),(0,0,-1),40) if hand else H((.12,.30,-.30),(-.2,1,0),(0,0,-1),20),L=H((.16,.30,-.30),(-.2,1,0),(0,0,-1),20))
    return f
def martspag(s):
    """all of the wind, on top of the market: one giant heap of spaghetti on its roof, and the store under it still to be seen, sign and all"""
    import melt; LO.lot(); LO.parked(which=(-3,-1,2),row2=0); LO.corral(out=.15); LO.front(); rg=np.random.default_rng(5); Y=LO.FY; u=np.linspace(0,1,60); B=[]; RX,RY,Z0,HH=19.5,9.,6.2,23.; C_=(0.,Y+9.6)
    def skin(a,r):      # the heap: r 0 on its top .. 1 at its foot
        k=1+.07*np.sin(a*3+1)+.05*np.sin(a*5+.4); return np.stack([C_[0]+RX*k*r*np.cos(a),C_[1]+RY*k*r*np.sin(a),Z0+HH*(1-r**1.9)*(1+.05*np.sin(a*4+r*7))],-1)
    for i in range(1700):      # noodles that lie round and over it, in loops
        a0=rg.uniform(0,2*pi); r0=rg.uniform(0,1)**.55; c=rg.uniform(1.0,3.0); th=rg.uniform(0,6.3)+u*rg.uniform(3.5,8.)*rg.choice([-1,1]); d=(u-.5)*rg.uniform(0,5.); q=rg.uniform(0,6.3)
        a=a0+(c*np.cos(th)+d*np.cos(q))/(RX*max(.22,r0)); r=np.clip(np.abs(r0+(c*.8*np.sin(th)+d*np.sin(q))/RX),.01,1.02); P=skin(a,r); P[:,2]+=.22*np.sin(u*9+i)+rg.uniform(-.3,.4); B.append(P)
    for i in range(330):      # and over the edge of the roof, on both sides of the sign and behind it
        x0=rg.uniform(-17.5,17.5); on_=abs(x0)<7.6; l=rg.uniform(.8,4.6) if not on_ else rg.uniform(.0,.15); zt=10.95 if on_ else 6.4; f=np.clip((u-.45)/.55,0,1); y=np.where(u<.45,Y+4-(4.9 if on_ else 4.5)*u/.45,Y-.9+.0*u); z=np.where(u<.45,zt+1.6*(1-u/.45)+.25*np.sin(u*9+i),zt+.25-(l+.3)*f**1.1); B.append(np.stack([x0+.55*np.sin(u*rg.uniform(7,13)+i)+rg.uniform(-.9,.9)*u,y,z],1))
    melt.tubes(B,.21); cube((0,C_[1]+1.2,9.5),(26,9,8),'PkK','runner_core',bevel=1.5)
    for q in[tuple(skin(a,r_)+np.array([0,0,-.9])) for a,r_ in((-1.95,.72),(-1.1,.66),(-1.75,.42),(-1.2,.30),(-2.35,.50),(-.75,.82),(-1.6,.08),(-2.5,.84))]: ball(q,2.5,'Beef','bigmeat')
    who(s,'w','salandra',(1.75,-11.6),172,look=(1.4,14,9),face='wide',**CLASP); who(s,'s','shrimp',(2.95,-11.5),180,look=(1.4,14,9),face='calm',tail=False,R=H((.22,.06,-.30),(0,.4,-1),(-1,0,0),60)); s.shoot('s')
