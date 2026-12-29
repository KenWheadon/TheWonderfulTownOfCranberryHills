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
POINT=H((.10,.52,.30),(0,1,.05),(-1,0,0),62,point=1); UPF=H((.12,.30,.42),(0,.1,1),(0,-1,0),62,point=1); HIP=H((.24,.02,-.38),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0)); OPEN=H((.34,.28,.02),(.6,.8,.2),(0,0,1),6); CLASP=dict(R=H((.05,.24,-.02),(-.5,.3,.9),(-1,0,0),30,(.9,-.2,-.8)),L=H((.05,.24,0),(-.5,.3,.9),(-1,0,0),30,(.9,-.2,-.8))); CHEER=H((.40,.10,.50),(.4,.1,1),(0,1,0),0,(1,0,.5)); REST=H((.17,.05,-.42),(0,.2,-1),(-1,0,0),18)
def who(s,k,name,at,yaw,look=None,face='calm',R=None,L=None,aim=None,ext=.5,**k2):
    a=s.stand(k,name,at,yaw,look=look,face=E(face),R=s.aim(aim,ext) if aim else R,L=L,**k2)
    if aim: s.shoot(k)
    return a
# ------------------------------------------------------------------ the parking lot
HEAP=(5.4,-4.3); UNI=(7.0,-3.95)
def crying(s,U,big=1.):
    s.PT.update(eyeL=tuple(U.eyeL),eyeR=tuple(U.eyeR),umouth=tuple(U._m)); s.A['u']=U
    A.puddle((6.05,-4.95,0),.95*big,3,.42)
def lotbase(s,out=.15,heap=1,uni=1,cry=1,front=1,cars=1,cartn=5,loot=0,bill=0,umoney=0,neck=26,head=20,uyaw=-50,tape=0,door=0.):
    LO.lot()
    if front: LO.front(door)
    LO.corral(out=out,n=cartn)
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
def memory(s): lotbase(s,umoney=1)
def side(out=.15,he=None,leaves=0,extra=None,cars=0,heap=0,n=5):
    """the row of carts from the side, seen towards -X: he is on the left, the carts are on the right"""
    def f(s):
        LO.lot(); y=LO.corral(out=out,n=n); s.cy=y
        if cars: LO.parked(which=(-1,-2,-3),row2=0)
        if he: he(s,y)
        if leaves: blow(leaves,(3,6.6),(-4,2.5),(.2,2.4))
        if extra: extra(s,y)
    return f
def talkcart(face='talk',yaw=180,lean=(16,0),dy=-1.05):
    def f(s,y): who(s,'s','shrimp',(5.4,y+dy),yaw,look=(5.4,y+.2,.98),face=face,lean=lean,R=H((.13,.40,-.14),(0,1,-.4),(0,0,-1),25))
    return f
def measure(s,y): A.ruler((5.74,y-.02,.012),(5.74,y+.60,.012),.10); rods([((5.0,y+.62,.006),(6.1,y+.62,.006),.02)],'PkR','mark',6); s.PT['gap']=(5.62,y+.25,.25)
def fingertip(s,k='s'):
    G=s.A[k].grip('Right',0); s.PT['tip']=tuple(G@V((0,-.03,.09)))
def push(s,y): who(s,'d','daniel',(5.4,y-.62),180,look=(5.4,y+3,1.3),face='smile',R=W((5.18,y-.05,1.06),(0,1,-.2),(0,0,-1),50),L=W((5.62,y-.05,1.06),(0,1,-.2),(0,0,-1),50))
SKYP=(6.8,2,6.2)
def bulletat(x=0,z=6.,stop=0,noodle=0,n=16):
    """the bullet and nothing but wind"""
    def f(s):
        d=V((1,0,.16)); T.bullet((x,0,z),d,.22,1)
        rg=random.Random(9); A.leaves([(rg.uniform(-2.2,2.2),rg.uniform(.2,2.4),z+rg.uniform(-1.5,1.5)) for _ in range(n)],7,.07); s.PT.update(m0=(x-.15,0,z),u0=(x-3.2,0,z-.5),r0=(x-.15,0,z+.06),hit=(x+.18,0,z+.03))
    return f
def onenoodle(s):
    import melt
    c=A.swirl(Tr((-1.25,0,5.72)),1.35,.36,1.35,wave=.12); import base; base.tube([tuple(q) for q in c[::3]],.026,PK.m('ArWhite'),12); rg=random.Random(4); A.leaves([(rg.uniform(-2.2,2.2),rg.uniform(.2,2.4),6+rg.uniform(-1.5,1.5)) for _ in range(14)],7,.07)
def windpasta(s):
    lotbase(s,cry=0,neck=-14,head=-22,uyaw=-20); who(s,'w','salandra',(3.0,-4.3),165,look=(3.6,8,13),face='wide',R=CLASP['R'],L=CLASP['L']); who(s,'s','shrimp',(3.95,-4.2),170,look=(3.6,8,13),face='calm',tail=False,R=H((.22,.06,-.30),(0,.4,-1),(-1,0,0),60)); s.shoot('s')
    M=[A.swirl(Tr((-9.5,9,12.6)),11.5,2.5,1.75),A.swirl(Tr((-8,8.5,9.6)),13.5,1.9,1.6),A.swirl(Tr((-9,8,16.6)),9,2.1,1.6,flip=1),A.swirl(Tr((-6.5,7.6,8.1)),8.5,1.25,1.4,flip=-1)]; A.gust(M,44,.062,.74); rg=random.Random(2); A.leaves([(rg.uniform(-5,11),rg.uniform(0,6),rg.uniform(4,18)) for _ in range(20)],3,.12)
def flump(face='shock',near=0):
    """what comes down on the burglars"""
    def f(s):
        import hunt; LO.lot(); LO.front(); LO.parked(which=(-3,-1),row2=0) if not near else None; X,Y=0.6,-3.6
        PK.pile((X,Y),2.7,1.75,1050,.016,9,seed=5); PK.splash((X,Y,1.4),150,(.9,2.4),(.2,.9),4,.018) if not near else None
        s.stand('b','burglar0',(X-.75,Y-1.75),-8,z=.0,look=(X-1.5,Y-6,1.7),face=E(face),R=CHEER if not near else OPEN,L=CHEER if not near else H((.32,.22,.10),(.6,.6,.6),(0,0,1),6)); s.stand('q','burglar1',(X+.95,Y-1.70),20,z=-.05,look=(X-1,Y-6,1.7),face=E('shock'),R=CHEER,L=CHEER)
        A.fridge(Tr((X+.35,Y-.1,.75))@Ry(17)@Rx(-8)); k=hunt.sack(fat=1.7); k.matrix_world=Tr((X-1.85,Y-1.55,1.52))@Ry(-14)@Matrix.Scale(1.75,4); s.PT.update(m0=(X,Y,3.),u0=(X-1,Y,8.),r0=(X,Y,4.2))
    return f
def fixing(s):
    import opinion as O
    lotbase(s,cry=1,uni=0); a=who(s,'v','vendor',(6.35,-4.15),-88,look=(5.45,-4.35,.7),face='calm',lean=(20,0),R=H((.06,.50,-.30),(0,.7,-.8),(-1,0,0),58),L=H((.24,.30,.02),(0,1,.3),(-1,0,0),55)); t=O.tongs(); G=s.hand('v'); t.matrix_world=G@Matrix.Scale(1.7,4)@Rx(180); u=O.mustard(); u.matrix_world=s.hand('v','Left')@Matrix.Scale(1.4,4)@Tr((0,0,-.08)); who(s,'w','salandra',(3.7,-3.7),70,look=(5.4,-4.3,.7),face='smile',**CLASP); who(s,'s','shrimp',(4.45,-2.75),35,look=(5.4,-4.3,.7),face='calm',tail=False,R=REST,L=REST); s.PT['heap']=(5.4,-4.3,.5)
def backagain(s):
    lotbase(s,cry=0,heap=0,neck=8,head=4,uyaw=-70); PK.pile(HEAP,.62,.18,260); who(s,'d','daniel',HEAP,-12,look=(3.6,-7,1.5),face=dict(shock=.6,aa=.35),R=OPEN,L=OPEN)
def halfback(s):
    """Daniel comes back: a man down to the waist, still spaghetti below it"""
    lotbase(s,cry=0,heap=0,neck=8,head=4,uyaw=-70); PK.pile(HEAP,.60,.22,300); who(s,'d','daniel',HEAP,-12,look=(4.6,-7,1.2),face=dict(blink=.8,aa=.2),R=UPS,L=UPS); s.half=lambda R:s.noodle('d',1.12,(HEAP[0],HEAP[1]-.15,1.0),(0,-.4,.1),n=520,fly=26,fl=(.15,.45))
UPS=H((.36,.18,.10),(.6,.2,.8),(0,1,0),6)
def gladuni(s): lotbase(s,out=0,heap=0,cry=0,neck=6,head=2,uyaw=-22,bill=1)
# ------------------------------------------------------------------ the street without a detective
def couch(M):
    g=PK.root('couch',M); cube((0,.0,.28),(1.7,.75,.30),'PkG','couch_a',g,bevel=.06); cube((0,.34,.58),(1.7,.20,.62),'PkG','couch_b',g,bevel=.07); [cube((x,0,.42),(.20,.78,.44),'PkG','couch_c',g,bevel=.07) for x in(-.86,.86)]; [cube((x,-.05,.47),(.72,.62,.14),'PkS','couch_d',g,bevel=.05) for x in(-.38,.38)]; return g
CARRY=dict(R=H((.17,.36,-.12),(0,1,.1),(0,0,1),12),L=H((.17,.36,-.12),(0,1,.1),(0,0,1),12)); SHOULDER=dict(R=H((.16,.18,.10),(.1,.3,1),(0,1,0),60,(1,-.2,-.6)))
def spree(s):
    T.street((0,0),lid=0,hole_=0,signs=(),dash=1)
    y=-1.0; who(s,'b','burglar0',(-1.75,y),-90,look=(-6,y,1.5),**CARRY); who(s,'q','burglar1',(.75,y),-90,look=(-6,y,1.5),**CARRY); couch(Tr((-.55,y,.78)))
    who(s,'g','granny',(3.25,-.45),75,look=(6,-3,1.4),face='smile',**CARRY); g=PK.root('gmeter',Tr((3.62,-.62,.85))@Rz(20)@Ry(24)); T.meter((0,0)); m_=bpy.data.objects['meter']; m_.parent=g
    who(s,'l','librarian',(-2.6,1.8),82,look=(3,1.2,1.4),**CARRY); T.mailbox((-1.95,1.75)); mb=bpy.data.objects['mailbox']; mb.location.z=.55
    who(s,'o','bongoman',(.75,2.2),-80,look=(-3,1,1.5),R=SHOULDER['R']); T.sign((.40,2.05),('NO','STEALING'),yaw=0,z=1.75,name='sgx')
    who(s,'e','elbows',(3.3,1.5),82,look=(8,1,1.5),face='happy',R=H((.10,.42,.1),(0,1,.3),(0,0,1),20),L=H((.10,.42,.1),(0,1,.3),(0,0,1),20));   # he only runs
# ------------------------------------------------------------------ his hat, on its own
HAT_UP=H((.12,.24,.62),(0,.3,1),(0,1,0),45,(1,-.1,-.2)); HAT_LOW=H((.10,.34,-.06),(0,1,0),(0,0,1),20); HAT_OUT=H((.02,.50,.10),(0,1,.05),(0,0,1),15)
def hatin(k,side_='Right',up=.04):
    """his hat in somebody's hand"""
    def f(s): G=s.A[k].grip(side_,0); c=G.translation; A.hat(Tr(c+V((0,-.03,up)))@Rx(8)@Rz(20))
    return f
def flyhat(s): A.hat(Tr((1.75,-5.6,2.95))@Rx(-30)@Ry(-38),1.25)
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
# 02 the hat, the gun, the lid
def putaway(lid=0):
    def f(s):
        HM.room(s,jar=0,hat=1); A.jar(Tr((*TB,TZ))@Rz(4),lid=lid,gun=0 if lid else 1)
        t=(TB[0],TB[1],TZ+.33 if lid else TZ+.52); h_(s,(TB[0]+.16,TB[1]+.92),2,(TB[0],TB[1],TZ+.3),'sad' if not lid else 'shut',kind='bare',lean=(14,0),R=W(t,(0,-.6,-.8),(0,-.3,-1),30),L=None)
    return f
def title(s): HM.room(s); h_(s,(-.35,-.6),4,(-.4,-6,1.6),'smile',R=H((.30,.22,.16),(.2,.4,1),(-1,0,0),62),L=HIP); dust(s,tilt=14)
def dishes(s): HO.kitchen(cook=0); s.lamp((-.5,-3.,2.7),(0,.5,.9),70,2.); h_(s,(-.3,.75),25,(-.75,-.3,1.5),'squint',R=H((.02,.46,.22),(0,.6,.8),(-1,0,0),50),L=H((.12,.40,.10),(-.6,.6,.4),(0,0,1),30)); G=s.A['s'].grip('Right',0).translation; HO.plate((0,0,0),food=0,k=1.); o=bpy.data.objects['plate']; o.location=G+V((0,-.02,.13)); o.rotation_euler=(math.radians(80),0,math.radians(20)); [HO.plate((.45,1.72,.925+.024*i),food=0) for i in range(7)]
def ironing(s): HM.room(s,table=0); I=Tr((-.35,-.55,0)); A.ironboard(I); A.shirt(I@Tr((0,0,.90))); h_(s,(-.25,.10),2,(-.35,-.65,.9),'stern',lean=(16,0),R=W((-.18,-.52,1.06),(0,-1,-.1),(0,0,-1),62),L=W((-.62,-.45,.95),(0,-1,-.1),(0,0,-1),6)); A.iron(I@Tr((.16,.0,.91))@Rz(180))
def dusting(s,gone=0,face='squint',vase=1):
    HM.room(s,gone)
    if vase: HO.vase(Tr((CX+.28,1.84,CT)))
    h_(s,(CX+1.22,1.50),-82,(CX+.2,1.75,1.3),face,R=W((CX+.72,1.52,1.34),(-1,.1,.1),(0,0,-1),62)); dust(s,tilt=80)
# 05 dinner
def dinner(s,face='smile',wf='talk2',ch=1,win=0,gone=0,serve=1):
    HM.room(s,gone,table=0,sides='blr'); T_=(-1.55,-.35) if win else TB; HO.table(T_)
    HM.chairsit(s,'w','salandra',(T_[0]-.92,T_[1]),90,look=(T_[0]+1,T_[1],1.5) if not win else (HM.WX[0]+.6,6,1.5),face=E(wf),R=H((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8),L=H((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8)); A.plate((T_[0]-.38,T_[1],TZ)); A.plate((T_[0]+.34,T_[1]+.05,TZ))
    h_(s,(T_[0]+.98,T_[1]+.12),-88,(T_[0]-.9,T_[1],1.25),face,R=H((.10,.42,-.16),(-.4,1,.1),(0,0,1),40),L=HIP)
def heist(s): couch(Tr((-2.65,4.6,.80))); burg(s,0,(-3.85,4.6),-90); burg(s,1,(-1.45,4.6),-90)
def heist2(s): couch(Tr((-2.65,4.6,.80))@Matrix.Scale(.8,4)); burg(s,0,(-3.52,4.6),-90); burg(s,1,(-1.80,4.6),-90)
# 07 08 the Chief
def visit(cf='stern',hat=1,he=1): 
    def f(s): 
        HM.room(s,door_=-100); c_(s,(.58,1.85),25,(3.2,-.6,1.5),cf,R=REST,L=REST)
        if he: w_(s,(-.55,1.0),130,(.58,1.85,1.6),'calm',**CLASP); h_(s,(1.75,.75),-150,(.58,1.85,1.5),'calm',R=H((.12,.46,-.10),(-.2,1,-.3),(-1,0,0),62)); dust(s,tilt=95)
    return f
def whisper(s,cf='calm',wf='calm',gone=0): HM.room(s,gone); w_(s,(-1.25,-.9),58,(-.4,-.8,1.6),wf,R=HIP); c_(s,(-.45,-.8),-55,(-1.25,-.9,1.6),cf,R=REST,L=REST); h_(s,(1.5,1.5),165,(2.3,2,1.7),'calm',tail=False,R=H((.16,.30,.48),(0,.5,1),(0,0,-1),62)); dust(s,tilt=30)
# 09 10 the cookie jar
def steal(s): HM.room(s,jar=0); A.jar(Tr((CX-.05,1.80,CT)),lid=0); A.jarlid(Tr((CX+.30,1.80,CT))@Tr((0,0,.0))); w_(s,(CX+.55,1.30),-128,(CX,1.8,1.25),'sly',R=W((CX-.02,1.76,CT+.33),(.1,.5,-1),(0,-1,0),40))
def confess(s): HM.room(s); w_(s,(-.75,-.4),55,(.4,-.4,1.6),'talk',R=H((.06,.40,.14),(0,.4,1),(-1,0,0),45)); A.cookie(Tr(s.A['w'].grip('Right',0).translation+V((.0,-.03,.08)))@Rz(20)@Rx(80),.075,bite=1); h_(s,(.35,-.35),-55,(-.75,-.4,1.5),'calm',R=REST,L=HIP)
def tray(s,face='smile'):
    HM.room(s); h_(s,(.2,-.4),-18,(-.7,-2,1.5),face,R=TRAY,L=TRAY); a,b=[s.A['s'].grip(q,0).translation for q in('Right','Left')]; c=(a+b)/2+V((-.03,-.10,.03)); M=Tr(c)@Rz(-18); g=PK.root('tray',M); cube((0,0,0),(.62,.40,.018),'HsSteel','traym',g,bevel=.008)
    [A.cookie(M@Tr((-.22+.148*i,-.125+.125*j,.012)),.056,seed=i*3+j) for i in range(4) for j in range(3)]
    [A.cookie(M@Tr((-.15+.15*i,-.06+.12*j,.032))@Rz(40),.056,seed=20+i*3+j) for i in range(3) for j in range(2)]
def peek(s,face='shock'): HM.room(s,jar=0,sides='b',out=0); A.jar(Tr((*TB,TZ)),lid=0,gun=0); w_(s,(TB[0],TB[1]+.72),0,(TB[0],TB[1],TZ+.2),face,lean=(22,0),R=W((TB[0]-.30,TB[1]+.10,TZ+.02),(0,-1,0),(0,0,-1),6),L=W((TB[0]+.30,TB[1]+.10,TZ+.02),(0,-1,0),(0,0,-1),6)); s.PT['jar']=(TB[0],TB[1],TZ+.24)
def ingun(s): HM.room(s,jar=0); A.jar(Tr((*TB,TZ)),lid=0,gun=1); s.PT['jar']=(TB[0],TB[1],TZ+.25)
def crayon(s): 
    HM.room(s,jar=0); w_(s,(TB[0]-.05,TB[1]+.86),0,(TB[0],TB[1],TZ),'squint',lean=(30,0),R=W((TB[0]+.02,TB[1]+.10,TZ+.09),(.2,-1,-.3),(0,0,-1),55),L=W((TB[0]+.30,TB[1]+.10,TZ+.02),(0,-1,0),(0,0,-1),6)); A.bill(Tr((TB[0],TB[1]-.02,TZ+.006))@Rx(-90),1.5); G=s.A['w'].grip('Right',0).translation; rods([((TB[0]+.03,TB[1],TZ+.012),(TB[0]-.01,TB[1]+.11,TZ+.17),.011)],'ArRed','crayon',10)
def give(s,face='smile',sf='calm'): HM.room(s); w_(s,(-.75,-.4),70,(.4,-.4,1.6),face,R=H((.02,.52,.08),(0,1,.1),(-1,0,0),50)); G=s.A['w'].grip('Right',0).translation; A.bill(Tr(G+V((.09,-.03,.07)))@Rz(12)@Ry(-6),1.0); s.PT['bill']=tuple(G+V((.09,-.03,.07))); h_(s,(.55,-.35),-62,tuple(G),sf,R=REST,L=HIP)
def inspect(s,face='squint'): HM.room(s); h_(s,(.45,-.35),-35,(-.05,-1.2,1.55),face,R=H((.24,.40,.12),(0,.3,1),(-1,0,0),50)); G=s.A['s'].grip('Right',0).translation; A.bill(Tr(G+V((-.02,-.02,.09)))@Rz(-8)@Ry(5),1.0)
def framed(s): HM.room(s,bill=1,table=0); h_(s,(1.62,1.05),140,(2.45,1.5,1.5),'smile',tail=False,R=CLASP['R'],L=CLASP['L']); w_(s,(.75,.55),110,(2.45,1.5,1.5),'half',R=REST,L=REST)
# 13 the burglars
def climb(s): 
    HM.room(s,table=0,cab=0); import hunt; who(s,'b','burglar0',(-1.65,1.0),35,look=(-.6,.2,1.6),R=H((.20,.10,.32),(.2,.0,1),(0,1,0),60),L=REST); k=hunt.sack(fat=1.7); k.matrix_world=Tr((-1.62,1.30,1.86))@Matrix.Scale(1.2,4); who(s,'q','burglar1',(-2.75,2.62),10,look=(-1,0,1.4),lean=(24,0),R=W((-2.95,2.10,1.12),(0,-1,0),(0,0,-1),20),L=W((-2.45,2.10,1.12),(0,-1,0),(0,0,-1),20)); h_(s,(-.55,.15),-125,(-2.1,1,1.3),'calm',tail=False,R=H((.12,.46,-.16),(-.2,1,-.6),(-1,0,0),62),L=HIP); dust(s,tilt=115)
def robbed(s): HM.room(s,1,table=0); g=HO.clock; g(x=.1,z=1.35); mv(('clockb','clockf','hand'),(0,-2.05,0)); who(s,'b','burglar0',(.1,.45),75,look=(4,0,1.5),R=H((.10,.30,.02),(-.4,1,0),(-1,0,0),30),L=H((.10,.30,.02),(-.4,1,0),(-1,0,0),30)); w_(s,(-.75,-.6),30,(.8,-2,1.6),'yell',R=H((.40,.10,.35),(.5,.2,1),(0,1,0),2,(1,0,.3)),L=H((.40,.10,.35),(.5,.2,1),(0,1,0),2,(1,0,.3)))
def mv(names,d):
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.name.split('.')[0] in names and o.parent is None: o.matrix_world=Tr(d)@o.matrix_world
def lessdust(s): HM.room(s,2,table=0); h_(s,(-.35,.3),-30,(-1.2,1.2,.4),'smile',R=H((.12,.44,-.20),(-.3,1,-.5),(-1,0,0),62),L=HIP); dust(s,tilt=110)
# 14 to 16 the kidnapping
def kidnap(s,g=1): HM.room(s,1,table=0); tied(s,(.05,-.55),32,'tired'); w_(s,(-.85,-.35),18,(.6,-4,1.6),'yell',R=H((.42,.22,.02),(1,.4,-.1),(0,0,1),4,(1,0,-.2)),L=H((.42,.22,.02),(1,.4,-.1),(0,0,1),4,(1,0,-.2))); burg(s,0,(1.9,1.0),80) if g else None; HO.rug if 0 else None
def kid2(cf='calm',sf='stern',wf='sly',pt_=0,pl=0,cz='c'):
    def f(s):
        HM.room(s,2,table=0); tied(s,(-.25,-.5),18,cf,look=(1.0,-1.0,1.5)); w_(s,(-1.05,-.30),40,(.9,-.6,1.6),wf,R=HIP,L=HIP)
        h_(s,(.95,-.55),-68,(-.25,-.5,1.35),sf,**(dict(R=POINT,L=HIP) if pt_ else dict(R=TRAY,L=HIP) if pl else dict(R=REST,L=REST)))
        if pl: A.plate(tuple(s.A['s'].grip('Right',0).translation+V((0,-.02,.045))))
    return f
def kid3(s): kid2('calm','shut','calm',pl=1)(s)
# 17 to 24 the evening
def onfire(s):
    """what she remembers: Mr. Finley from chapter 13 in his go-kart, on fire, and somebody who asks if he is parking"""
    T.street((0,0),lid=0,hole_=0,signs=((2.6,'NO','PARKING'),)); M=Tr((.45,1.75,.02))@Rz(-52); a=T.guest('fin','left',M); s.A['f']=a; T.load('fin','kart_left',M); hd=T.w_(a,'head'); s.PT['head']=tuple(hd)
    who(s,'e','elbows',(-.85,1.25),82,look=tuple(hd+V((0,0,-.05))),face='talk',lean=(12,0),R=REST,L=HIP); s.half=lambda R:T.flames(R,hd+V((0,0,.03)),.27,(0,0,0),3,n=9)
NC=((-.72,-.55),(.42,-.55))
def evening(wf='calm',sf='sad',wl=None,sl=None,wyaw=22,syaw=-22,hat=1,wR=None,wL=None,sR=None,sL=None,wx=0.,lean=0,night=1,extra=None):
    def f(s):
        HM.room(s,3,night=night,hat=hat,jar=1); LP=H((.10,.30,-.38),(-.2,1,-.2),(0,0,-1),10)
        HM.chairsit(s,'w','salandra',(NC[0][0]+wx,NC[0][1]),wyaw,look=wl or (.42,-.6,1.2),face=E(wf),R=wR or LP,L=wL or LP,spine=6+lean); HM.chairsit(s,'s','husband',NC[1],syaw,look=sl or (.2,-4,.7),face=E(sf),R=sR or LP,L=sL or LP,spine=12)
        if extra: extra(s)
    return f
def tear(s): A.drop(tuple(V(s.A['s'].mouth(0))+V((-.075,-.03,.06))),.03) if 0 else None
def offer(s): HM.room(s,3,night=1,hat=0); w_(s,(0,0),0,(0,-6,1.45),'love',R=H((.10,.42,-.04),(0,1,.1),(0,0,1),12),L=H((.10,.42,-.04),(0,1,.1),(0,0,1),12)); a,b=[s.A['w'].grip(q,0).translation for q in('Right','Left')]; A.hat(Tr((a+b)/2+V((0,-.03,.05)))@Rx(6),1.1)
def dropped(s): HM.room(s,3,night=1,hat=0); h_(s,(.35,-.4),-20,None,'stern',kind='shrimp'); HM.cloth((-.02,-.85,0)); s.PT['cloth']=(-.02,-.85,.08)
def hatted(s): HM.room(s,3,night=1,hat=0); h_(s,(.35,-.4),-20,(-.3,-4,1.55),'stern',kind='shrimp',R=H((.05,.26,.52),(-.3,.2,1),(-1,-.2,0),30))
def cookiegun(s,yaw=-62): HM.room(s,3,night=1,hat=0,jar=0); h_(s,(.35,-.4),yaw,None,'stern',kind='shrimp',R=H((.12,.40,.22),(0,.35,1),(-1,0,0),62)); s.shoot('s'); g=s.PT['gun']; a=s.PT.get('aim',g); d=(V(a)-V(g)).normalized(); s.PT['cg']=tuple(g); A.cookie(Tr(V(g)-d*.03)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),.062,seed=2)
def leaving(s): HM.room(s,3,door_=-105,hat=0); w_(s,(.18,1.5),165,(1,8,1.5),'smile',**CLASP); h_(s,(.85,1.45),-150,(-.4,-2,1.5),'stern',kind='shrimp',tail=False,R=REST,L=REST)
def alone(face='calm',gone=3,rope=1,ex=None,yaw=-42):
    def f(s): 
        HM.room(s,gone,hat=0,jar=1,bill=0); tied(s,(.9,-.3),yaw,face,rope=rope); 
        if gone>3 and ex: ex(s)
    return f
# 40 to 43 home again
def back(s): HM.room(s,4,door_=-105,hat=0,jar=1); w_(s,(.12,1.35),-5,(-.6,-3,1.3),'happy',R=CHEER,L=REST); h_(s,(.92,1.45),-8,(-.6,-3,1.3),'calm',kind='shrimp',R=REST,L=REST)
def evid(s): HM.room(s,4,hat=0,jar=0); A.bill(Tr((1.8,.6,.008))@Rz(14)@Rx(-90),1.6); s.PT['ev']=(1.8,.6,.02); h_(s,(1.62,1.12),6,(1.8,.6,0),'squint',kind='shrimp',lean=(24,0),R=REST)
def crumbs(s):
    HM.room(s,4,hat=0,jar=0); x,y=-1.4,1.3; A.jar(Tr((x,y,0))@Rz(8),lid=0,n=3); A.jarlid(Tr((x+.34,y-.18,0))); rg=random.Random(3); [ball((x+.05+rg.gauss(0,.22),y-.42+rg.gauss(0,.09),.008),(rg.uniform(.012,.034),)*2+(.016,),'ArCookie','crumb',seg=8) for _ in range(46)]; A.cookie(Tr((x-.30,y-.40,.005))@Rz(50),.06,bite=1); s.PT['ev']=(x,y-.2,.12)
def suspects(sf='squint',wf='wide',syaw=-60,wl=None,sl=None,cuff=0,**k):
    def f(s):
        HM.room(s,4,hat=0,jar=1); tied(s,(1.55,.9),-45,'calm',look=(0,-.4,1.5)); w_(s,(-.65,-.5),58,wl or (.4,-.5,1.6),wf,R=k.get('wR',CLASP['R']),L=k.get('wL',CLASP['L'])); h_(s,(.42,-.5),syaw,sl or (-.65,-.5,1.55),sf,kind='shrimp',R=k.get('R',REST),L=k.get('L',REST))
    return f
def arrested(s):
    HM.room(s,4,hat=0,jar=1); tied(s,(.10,1.05),-6,'smile',look=(.0,-2.6,1.45)); wr=H((.12,.40,-.06),(0,1,.35),(-1,0,0),35)
    w_(s,(-.42,-.5),48,(.35,-.45,1.62),'love',R=wr,L=wr); h_(s,(.52,-.42),-52,(-.42,-.5,1.55),'half',kind='shrimp',tail=False,R=H((.10,.42,-.10),(-.3,1,.1),(0,0,1),40),L=HIP)
    q=[s.A['w'].grip(S,0) for S in('Right','Left')]; ps=[]
    f=V((math.sin(math.radians(48)),-math.cos(math.radians(48)),.35)).normalized(); A.cuffs(q[0].translation-f*.075,q[1].translation-f*.075,f,f,.052); s.PT['cuffs']=tuple((q[0].translation+q[1].translation)/2)
