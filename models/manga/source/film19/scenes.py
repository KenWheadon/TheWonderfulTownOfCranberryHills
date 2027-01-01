"""scenes.py : what stands where in SOME ASSEMBLY REQUIRED. s Shrimp Detective, w Salandra, c Chief Eel, k the cashier, z the man in the bed, b q b2.. robbers.
Salandra is on the left and he is on the right, at home and in the store. At the till both are on the left and the cashier is on the right."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes18 import *
import store as F,house as HO,home18 as HM,arrest as A,corner as CO,shop as SH,lot as LO,town as T,park as PK
from park import Tr,Rx,Ry,Rz,cube,ball,rods,words
SEATP=H((.14,.30,-.34),(-.1,1,-.3),(0,0,-1),10); PUSH=lambda x,y,z=1.05:W((x,y,z),(1,0,-.1),(0,0,-1),44); HOLDUP=H((.12,.46,.16),(0,.4,1),(-1,0,0),50)
def S_(s,at,yaw,look=None,face='calm',**k): return who(s,'s','shrimp',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
def W_(s,at,yaw,look=None,face='calm',**k): return who(s,'w','salandra',at,yaw,look=look or front_(at,yaw),face=face,**{**CLASP,**k})
def rob(s,key,i,at,yaw,staff=0,**k): return who(s,key,('staff%d' if staff else 'burglar%d')%i,at,yaw,look=front_(at,yaw),**{**CARRY,**k})
def mid(s,k,d=(0,0,0)): a,b=[s.A[k].grip(q,0).translation for q in('Right','Left')]; return (a+b)/2+V(d)
def chief(s,at=(-.45,-.1),yaw=12,face='calm',look=None):
    """on the floor, and still tied up"""
    M=Tr((*at,0))@Rz(yaw); s.sit('c','chief',M,0.,y=.05,z=.13,pelvis=(-14,0,0),spine=14,feet=((.10,-.74,.03),(.10,-.74,.03)),knee=.25,look=look or front_(at,yaw,.9),face=E(face),R=H((.10,-.16,-.40),(0,-.4,-1),(0,-1,0),30),L=H((.10,-.16,-.40),(0,-.4,-1),(0,-1,0),30)); A.rope((at[0],at[1],0),.235,.20,.34,.66,5,.015,yaw)
# ------------------------------------------------------------------ home, and nothing in it
def homeward(s):
    F.front(); W_(s,(-.42,-3.4),176,(.1,5,1.5),clip='37_01',t0=.62,L=REST,R=W((-.02,-3.34,.90),(.2,.2,-1),(1,0,0),30)); S_(s,(.42,-3.4),184,(-.1,5,1.5),clip='37_01',t0=.62,R=REST,L=W((.02,-3.34,.90),(-.2,.2,-1),(-1,0,0),30)); rob(s,'b',0,(5.7,.2),88); rob(s,'q',1,(3.3,.2),88); F.oldcouch(Tr((4.5,.2,.80)))
def doorway(sf='calm',wf='calm'):
    def f(s): F.emptyroom(s,rug=0,door_=-105); W_(s,(.30,2.05),-6,(-.3,-3,1.0),wf); S_(s,(.86,1.98),4,(-.3,-3,1.0),sf)
    return f
def nothing(s): F.emptyroom(s); chief(s,(-.45,-.2),10)
def tell(cf='talk',sf='calm',wf='calm',wife=1):
    def f(s): F.emptyroom(s); chief(s,(-.75,-.35),38,cf,look=(.7,-.1,1.3)); S_(s,(.62,-.05),-62,(-.7,-.5,.75),sf,lean=(14,0)); wife and W_(s,(.05,.75),-20,(-.6,-.4,.8),wf)
    return f
def lastseen(s):
    """the living room as it was, with the couch in the middle of it"""
    HM.room(s,1,jar=0,table=0); F.oldcouch(Tr((-.35,-.10,0)))
def floorcase(s):
    F.emptyroom(s,rug=0,marks=1); S_(s,(1.72,.15),175,(1.7,1.2,0),'squint',lean=(30,0),R=W((1.45,.72,.55),(0,.5,-1),(1,0,0),50,point=1)); W_(s,(.62,.55),60,(1.7,.7,1.1),'calm')
def talkroom(sf='calm',wf='calm',gap=.52,sl=None,wl=None,y=-.2,**k):
    def f(s): F.emptyroom(s); W_(s,(-gap,y),62,wl or (gap,y,1.55),wf,**{n[2:]:v for n,v in k.items() if n[:2]=='w_'}); S_(s,(gap,y),-62,sl or (-gap,y,1.55),sf,**{n[2:]:v for n,v in k.items() if n[:2]=='s_'})
    return f
def onrug(s): F.emptyroom(s); W_(s,(-1.05,.35),40,(-.2,-.8,.1),'half'); S_(s,(.25,-.10),-25,(-.3,-1.0,0),'calm')
def watchman(s): F.emptyroom(s,door_=-100); chief(s,(-.95,-.75),20,'smile',look=(.4,-2.5,.9)); W_(s,(.28,2.9),176,(.3,6,1.5)); S_(s,(.86,2.75),184,(.9,6,1.5))
# ------------------------------------------------------------------ the store
def outside(s): F.building(); W_(s,(-.55,-14.0),178,(0,30,16)); S_(s,(.45,-14.0),182,(0,30,16))
def entrance(s):
    F.hall(); F.trail(9,0.,-.2,2.0); W_(s,(-.75,-1.5),170,(0,3,.4)); S_(s,(.55,-1.6),186,(0,2,.1),'squint',lean=(10,0)); gate(s)
def gate(s,x=3.1,y=5.5):
    F.showroom('a',-7.5,-2.4,9.5); F.couch(Tr((-5,8.4,0))); F.lamp(Tr((-3.2,8.6,0))); F.showroom('b',2.4,7.5,9.5); F.table(Tr((5,8,0))); F.plant(Tr((6.6,8.6,0)))
def trailclose(s): F.hall(); F.trail(7,0.,-.9,1.15,k=.9); S_(s,(.70,-.35),-52,(.1,-.7,.3),'squint',lean=(16,0),R=W((.22,-.62,.66),(-.4,-.2,-1),(1,0,0),50,point=1)); W_(s,(-.72,-.35),55,(.5,-.6,1.5),'half')
def measurers(s):
    """everybody has a tape measure"""
    F.hall(); F.showroom('a',-3.4,3.4,2.6); F.couch(Tr((.9,1.5,0))); up=W((.25,.62,1.02),(1,0,0),(0,-1,0),50)
    who(s,'m1','elbows',(-.15,.55),70,look=(1,.9,.7),R=W((.12,.62,.92),(1,.2,0),(0,0,-1),50),L=REST); who(s,'m2','librarian',(2.35,.70),-70,look=(1,.9,.7),R=REST,L=W((2.05,.66,.92),(-1,.2,0),(0,0,-1),50)); tape((.20,.60,.92),(1.98,.62,.92)); who(s,'m3','chips',(-1.75,.9),20,look=(-1.5,-2,2.2),R=H((.06,.34,.62),(0,.2,1),(0,-1,0),50),L=H((.06,.34,-.40),(0,.2,-1),(0,-1,0),50)); a=s.A['m3']; tape(tuple(a.grip('Right',0).translation),tuple(a.grip('Left',0).translation))
def tape(a,b):
    a,b=V(a),V(b); d=b-a; n=max(4,int(d.length/.10)); u=d.normalized(); v=u.cross(V((0,-1,0))).normalized(); w=.028; PK.base.mesh('tapem',[tuple(p+v*w*q+V((0,-.02,0))) for p in(a,b) for q in(-1,1)],[(0,1,3,2)],PK.m('PkPaper'),False); rods([(tuple(a+d*i/n+v*w+V((0,-.024,0))),tuple(a+d*i/n+v*w*(0 if i%2 else -.4)+V((0,-.024,0))),.004) for i in range(n+1)],'PkInk','tapet',4); cube(tuple(a),(.10,.06,.10),'PkR','tapeb',bevel=.02)
PENS=(.95,.35)
def pencils(s):
    F.hall(); x,y=PENS; cube((x,y,.55),(.55,.40,1.10),'PkG','pst',bevel=.02); cube((x,y,1.16),(.46,.30,.10),'PkPaper','pbx',bevel=.01); r=random.Random(2); [pencil(Tr((x+r.uniform(-.19,.19),y+r.uniform(-.10,.10),1.17))@Ry(r.uniform(-22,22))@Rx(r.uniform(-22,22)),.9) for _ in range(20)]
    S_(s,(.25,-.30),115,(x,y,1.3),'squint',R=W((.66,.0,1.50),(.5,.5,.3),(.4,-.4,0),62)); G=s.A['s'].grip('Right',0).translation; pencil(Tr(G+V((.05,-.03,-.02)))@Ry(18),1.5); W_(s,(-.72,.10),60,(.7,.0,1.4),'half'); rob(s,'b',0,(-.10,3.6),-88); rob(s,'q',1,(2.5,3.6),-88); A.fridge(Tr((2.0,3.6,1.0))@Ry(-90))
def pencil(M,k=1.): g=PK.root('pcl',M@Matrix.Scale(k,4)); rods([((0,0,0),(0,0,.10),.0065)],'PkR','pcb',6,g); rods([((0,0,.10),(0,0,.112),.0042)],'PkPaper','pcw',6,g); ball((0,0,.117),(.006,.006,.014),'PkK','pct',g,8)
def lists(s):
    """both hold up what they wrote"""
    F.hall(); W_(s,(-.48,0),12,(.3,-3,1.5),'half',R=REST,L=H((-.02,.44,-.20),(0,.5,1),(0,-1,0),40)); S_(s,(.48,0),-12,(-.3,-3,1.5),'calm',L=REST,R=H((-.02,.44,-.20),(0,.5,1),(0,-1,0),40))
    for k,S,t,sx in(('w','Left',('COUCH',),-1),('s','Right',('JUSTICE',),1)):
        G=s.A[k].grip(S,0).translation; g=PK.root('lst',Tr(G+V((0,-.05,.10)))@Rx(-6)@Rz(-sx*5)); cube((0,0,0),(.46,.006,.34),'PkPaper','lsp',g,bevel=.002); words(t[0],(0,-.006,.02),.105 if sx>0 else .125,'PkInk',parent=g,depth=.0004)
def living(s):
    F.hall(); F.showroom('living'); F.bookcase(Tr((-1.75,2.0,0))); F.couch(Tr((.55,1.55,0))@Rz(0)); HO.rug(at=(.3,.25)); F.lamp(Tr((2.1,1.7,0))); F.plant(Tr((-.85,1.9,0))); cube((.55,2.16,1.75),(1.1,.05,.7),'PkK','pic',bevel=0); cube((.55,2.13,1.75),(1.0,.03,.6),'PkPaper','pic',bevel=0); ball((.55,2.11,1.72),(.44,.01,.44),'PkG','pic')
    for p,t,y in(((1.60,1.08,.62),'$899',0),((2.1,1.44,1.35),'$39',0),((-1.75,1.82,1.50),'$120',0)): F.ptag(p,t,1.3,y)
    W_(s,(-1.35,-1.75),165,(.3,2,1.0)); S_(s,(.15,-1.55),178,(.3,2,1.1),'squint',lean=(8,0),R=HIP)
def fortybooks(s): F.hall(); F.showroom('living'); F.bookcase(Tr((-.45,1.9,0)),5,8); S_(s,(.75,.95),118,(-.3,1.8,1.35),'squint',R=W((.22,1.52,1.50),(-.5,.8,0),(.5,.5,0),50,point=1)); W_(s,(-1.35,.75),110,(-.2,1.8,1.4),'half')
def blankbook(s): F.hall(); F.showroom('living'); F.bookcase(Tr((.9,1.95,0)),5,8); S_(s,(.35,0),-12,(.10,-.55,1.25),'wide',R=H((.15,.42,-.10),(0,1,.1),(0,0,1),16),L=H((.15,.42,-.10),(0,1,.1),(0,0,1),16)); F.openbook(Tr(mid(s,'s',(0,-.05,.06)))@Rz(-12)@Rx(38),1.15)
# ------------------------------------------------------------------ the man in the bed
BEDAT=(.15,1.15)
def bedroom(s,clock=1,man=1,tilt=0,mouth='shut',spag_=0,night=0):
    F.hall(); F.showroom('bed',-2.7,2.7,2.4); M=Tr((*BEDAT,0)); F.bed(M); F.ptag((BEDAT[0]+1.02,BEDAT[1]-.75,.70),'$349',1.5); N=(BEDAT[0]-1.50,BEDAT[1]+.05); F.nightstand(Tr((*N,0))); s.PT['clock']=(N[0],N[1]-.02,.54+.20)
    if clock: F.alarm(Tr((N[0],N[1]-.02,.54)),1.35,tilt)
    if spag_: PK.pile((N[0],N[1]-.02),.20,.20,200,.0085,3,seed=3,floor=.54)
    if man:
        Q=Matrix(((0,0,-1),(1,0,0),(0,-1,0))).to_quaternion(); c=V((*BEDAT,.95)); at=(BEDAT[0],BEDAT[1]-.10)
        a=who(s,'z','sleeper',at,0,look=None,face=mouth,R=REST,L=REST,fling=(V((.10,0,.70-.95)),Q)); F.blanket(M)
def sleeper(s): bedroom(s); W_(s,(-2.0,.55),125,(-.7,1.1,.8),'calm'); S_(s,(1.35,-.25),140,(-.7,1.1,.7),'squint',lean=(10,0))
def whisper(s): bedroom(s); W_(s,(-.75,-.35),60,(.4,-.5,1.5),'calm'); S_(s,(.15,-.45),-45,(-.7,-.4,1.5),'talk',R=H((.02,.28,.16),(-.5,.3,1),(-.3,-1,0),8))
def ringing(s): bedroom(s)
def shootclock(s): bedroom(s); c=s.PT['clock']; S_(s,(.55,-.62),-128,c,'yell',R=s.aim(c,.50)); s.shoot('s'); s.PT['hit']=c
def clockhalf(s):
    """half a clock, and half of it is noodles already"""
    bedroom(s,clock=0); import melt; x,y,z=s.PT['clock']; g=F.alarm(Tr((x,y,.54)),1.35); s.half=lambda R:melt.melt(R,[o for o in g.children_recursive],lambda p:(p[...,0]-x-.03)*.9-(p[...,2]-z)*.4+.015*melt.wave(p,1.),(x+.06,y-.06,z),(.8,-.5,.3),n=90,fly=20,fl=(.10,.28),rad=.0075,floor=.54,fringe=12,step=.014)
def fivemore(s): bedroom(s,clock=0,spag_=1,mouth=dict(aa=.35,blink=1.))
def taketen(s): bedroom(s,clock=0,spag_=1); S_(s,(-.55,-.35),12,(-.5,-3,1.45),'calm',R=H((.10,.20,.48),(-.3,.2,1),(0,-1,0),30)); W_(s,(-1.45,-.1),30,(-.5,-.5,1.6),'half')
# ------------------------------------------------------------------ the warehouse
def bodies(s): F.warehouse(); W_(s,(-.62,1.1),178,(0,20,4.5)); S_(s,(.45,1.2),182,(0,20,4.0))
PACK=(.35,1.35)
def opened(s): F.warehouse(gap=(-.5,3.)); F.flatpack(Tr((*PACK,0))@Rz(-6)); S_(s,(1.05,2.40),-28,(.35,1.0,.5),'stern',lean=(12,0)); W_(s,(-.85,2.15),35,(.35,1.3,.1),'calm')
def held_sheet(s,k,face='squint',big=.62):
    c=mid(s,k); w,h=big,big*1.30; a=s.A[k]; M=Tr(c+V((0,0,-.14)))@Rz(a.d['yaw'])@Rx(0); cube((0,0,0),(.01,.01,.01),'PkPaper','zz'); g=PK.root('sheet',M); cube((0,-.03,0),(w,.006,h),'PkPaper','sheetp',g,bevel=0)
    for i,(x,z) in enumerate(((-w/2,h/2),(w/2,h/2),(w/2,-h/2),(-w/2,-h/2))): s.PT['q%d'%i]=tuple(M@V((x,-.035,z)))
SHEETH=dict(R=H((.27,.44,-.08),(0,.5,1),(-1,0,0),40),L=H((.27,.44,-.08),(0,.5,1),(-1,0,0),40))
def showsheet(s): F.warehouse(); S_(s,(.25,0),-6,(-.5,-3,1.5),'stern',**SHEETH); held_sheet(s,'s')
def thesheet(s):
    """only the sheet"""
    for i,(x,z) in enumerate(((-.5,.65),(.5,.65),(.5,-.65),(-.5,-.65))): s.PT['q%d'%i]=(x,0,z)
    cube((0,.01,0),(1.,.01,1.3),'PkPaper','sheetp',bevel=0); cube((0,2,0),(20,.1,20),'PkG','dark',bevel=0)
def pairsheet(s): F.warehouse(); S_(s,(.42,0),-30,(-.1,-.9,1.25),'squint',R=H((.10,.42,-.16),(0,.6,1),(-1,0,0),44),L=REST); W_(s,(-.42,.05),35,(.1,-.9,1.25),'smile'); G=s.A['s'].grip('Right',0).translation; g=PK.root('sheet',Tr(G+V((-.10,-.10,-.02)))@Rz(-20)@Rx(-20)); cube((0,0,0),(.40,.006,.52),'PkPaper','sheetp',g,bevel=0)
def weapon(s): F.warehouse(); S_(s,(.25,0),-10,(.05,-1.2,1.62),'squint',R=H((.10,.52,.20),(0,.3,1),(0,-1,0),56)); G=s.A['s'].grip('Right',0).translation; F.allen(Tr(G+V((0,-.03,.02)))@Rz(60),1.5); s.PT['key']=tuple(G+V((0,-.03,.20)))
def itcomes(s): F.warehouse(); W_(s,(-.45,0),58,(.45,-.1,1.55),'talk'); S_(s,(.45,-.05),-58,(-.1,-.5,1.45),'stern',R=H((.04,.42,.10),(0,.3,1),(0,-1,0),56)); G=s.A['s'].grip('Right',0).translation; F.allen(Tr(G+V((0,-.03,.02)))@Rz(60),1.5)
# ------------------------------------------------------------------ they choose
def choose(n,sf='calm',wf='smile',extra=None,sat=(.95,.55),wat=(-2.0,-.05),syaw=-80,**k):
    def f(s):
        F.hall(); F.trail(6,-4.5,-1.6,2.,yaw=90); M=Tr((-.45,.0,0)); F.trolley(M,n); W_(s,wat,88,k.get('wl',(0,-.3,1.3)),wf,R=PUSH(-1.44,-.18),L=PUSH(-1.44,.16)); S_(s,sat,syaw,k.get('sl',(-.3,.0,1.25)),sf,**k.get('s_',{}))
        if extra: extra(s)
    return f
def thieves(i,j,thing,at=(1.2,3.2),yaw=88,gap=1.1,staff=0):
    def f(s): rob(s,'b',i,(at[0]+gap,at[1]),yaw,staff); rob(s,'q',j,(at[0]-gap,at[1]),yaw,staff); thing(Tr((at[0],at[1],.82)))
    return f
def highload(s): F.hall(back=0); F.trail(12,-9.,-1.5,2.,yaw=90); F.trolley(Tr((.1,0,0)),6); W_(s,(-1.45,-.28),88,(2,-.4,1.6),'happy',R=PUSH(-.89,-.40),L=PUSH(-.89,-.16),lean=(8,0)); S_(s,(1.72,.0),88,(6,-1,1.5),'calm',L=W((1.16,.12,.86),(-1,0,-.2),(0,0,-1),50),R=REST,lean=(8,0))
CAT=(0,1.3)
def thecouch(s): F.hall(); F.couch(Tr((*CAT,0))); W_(s,(-1.15,-1.5),170,(0,1.4,.6)); S_(s,(1.15,-1.5),190,(0,1.4,.6)); s.lamp((0,-.3,4.2),(0,1.3,.4),160,.8)
def priors(sf='squint',wf='smile'):
    def f(s): F.hall(); F.couch(Tr((0,.95,0))); W_(s,(-.55,-.25),55,(.4,-.3,1.5),wf); S_(s,(.50,-.25),-50,(-.5,-.3,1.5),sf)
    return f
def seated(s,M,sf='calm',wf='half',sl=None,wl=None,x=.36,**k):
    """the two of them on a couch whose seat is .53 high"""
    kw=dict(y=.02,z=.64,feet=((.12,-.52,0),(.12,-.52,0))); s.sit('w','salandra',M,-x,look=wl or (-.5,-4,1.1),face=E(wf),R=SEATP,L=SEATP,head=(0,0,k.get('wroll',0)),**kw); g=PK.root('lap',M@Tr((-x,0,0))); cube((0,-.30,.66),(.36,.52,.13),'PkR','lap1',g,bevel=.06); cube((0,-.53,.50),(.36,.10,.42),'PkR','lap2',g,bevel=.045); s.sit('s','shrimp',M,x,look=sl or (.4,-4,1.1),face=E(sf),R=SEATP,L=SEATP,**kw)
def sitting(s): F.hall(back=0); F.couch(Tr((0,0,0))); seated(s,Tr((0,0,0)),dict(blink=.35),dict(blink=.45,smile=.6)); s.lamp((0,-1.5,3.6),(0,0,.4),110,1.)
def bargain(s):
    F.hall(); F.oldcouch(Tr((0,1.3,0))); F.board((1.5,2.4,1.75),[('AS IS',.30)]); rob(s,'b',4,(-.35,2.05),5,1,R=W((-.55,1.60,.96),(0,-1,0),(0,0,-1),30),L=REST); F.ptag((-.45,.92,.66),'$15',2.0); W_(s,(-1.25,-.6),165,(0,1.3,.6)); S_(s,(1.25,-.6),195,(0,1.3,.6))
def uglier(sf='squint',wf='calm'):
    def f(s): F.hall(); F.oldcouch(Tr((.15,1.45,0))); W_(s,(-.55,-.1),35,(.5,-.9,1.4),wf); S_(s,(.52,-.1),-20,(.1,-.9,1.3),sf); rob(s,'b',4,(1.75,1.9),-20,1,R=H((.06,.20,.52),(-.4,.1,1),(0,-1,0),14),L=REST)
    return f
# ------------------------------------------------------------------ the till
KP=(2.14,.02)
def tillscene(kf='calm',sf='calm',wf='calm',sR=None,kR=None,extra=None,aim=None,sl=None,kl=None,wl=None,sat=(.10,-.10),load=1,cardin=None,**k):
    def f(s):
        F.till()
        if load: F.trolley(Tr((-2.35,.95,0)),6)
        kw=dict(aim=aim) if aim else dict(R=sR or REST); S_(s,sat,84,sl or (2.2,.0,1.5),sf,**kw,**k.get('s_',{})); W_(s,(-.52,.42),78,wl or (2.1,.1,1.45),wf); who(s,'k','staff3',KP,-88,look=kl or (.2,-.1,1.55),face=kf,R=kR or W((1.76,.28,1.05),(-1,0,-.1),(0,0,-1),8),L=W((1.76,-.28,1.05),(-1,0,-.1),(0,0,-1),8))
        if cardin: G=s.A[cardin].grip('Right',0).translation; d=V((.14,-.02,.03)) if cardin=='s' else V((-.14,-.03,.03)); F.card(Tr(G+d)@Ry(-6),1.15); s.PT['card']=tuple(G+d)
        if extra: extra(s)
    return f
GIVE=H((.02,.52,-.04),(0,1,.12),(0,0,1),44)
def accused(s):
    """the card, held up under the lamp"""
    F.till(); S_(s,(.0,-.1),12,(.05,-1.2,1.55),'stern',R=H((.02,.46,-.16),(0,.3,1),(0,-1,0),50)); G=s.A['s'].grip('Right',0).translation; F.card(Tr(G+V((0,-.05,.06)))@Rz(8),1.5); s.PT['card']=tuple(G+V((0,-.05,.06)))
CARDP=(1.18,-.22,1.34)
def cardbang(half=0):
    def f(s):
        F.till(); S_(s,(.05,-.15),88,(1.3,-.2,1.35),'yell',aim=CARDP,ext=.48); who(s,'k','staff3',(2.14,.05),-88,look=CARDP,face='calm',R=W((CARDP[0]+.20,-.18,1.33),(-1,0,0),(0,1,0),50),L=REST); g=F.card(Tr(CARDP)@Rz(24),1.5); s.PT.update(hit=CARDP,card=CARDP)
    return f
def fine(g,n=24):
    """cuts big flat faces up, so that only a part of them can turn"""
    import bmesh
    for o in g.children_recursive:
        if o.type=='MESH': o.modifiers.clear(); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=n,use_grid_fill=True); b.to_mesh(o.data); b.free()
def cardhalf(s):
    import melt; cube((0,2.,1),(20,.1,10),'PkPaper','farwall',bevel=0); g=F.card(Tr((0,0,1.4))@Ry(-8),3.); fine(g); s.half=lambda R:melt.melt(R,list(g.children_recursive),lambda p:-(p[...,0]-.02)+.03*melt.wave(p,1.),(-.05,-.02,1.4),(-1,-.2,.15),n=90,fly=34,fl=(.2,.5),rad=.011,floor=.2,fringe=16,step=.03); s.PT['hit']=(-.40,-.02,1.40); T.bullet((-1.05,-.02,1.40),V((1,0,0)),.5,1)
def noodlecard(s):
    """what is left of it hangs from the cashier's hand"""
    F.till(); S_(s,(.10,-.10),84,(1.2,.0,1.3),'calm'); who(s,'k','staff3',(2.0,.02),-88,look=(.2,-.1,1.55),face='tired',R=W((1.45,-.30,1.16),(-1,0,0),(0,0,-1),50),L=REST); G=s.A['k'].grip('Right',0).translation; PK.drape(tuple(G+V((-.20,0,-.06))),tuple(G+V((-.05,0,.04))),tuple(G+V((.10,-.02,-.40))),22,.007,.035,arc=.05); PK.pile((1.22,-.10),.17,.12,150,.0085,2,floor=CO.CT)
def onlycard(s): F.till(back=1); W_(s,(-.46,-.05),60,(.5,-.1,1.5),'calm'); S_(s,(.44,-.1),-46,(-.5,-.05,1.5),'wide'); s.PT['x']=(0,0,1)
def backsign(s):
    F.hall(); F.board((.15,.9,1.10),[('NOT BUYING?',.30),('PUT IT ALL BACK.',.21),('GO OUT THE WAY',.21),('YOU CAME IN.',.21)]); F.trail(6,-3.,-.3,1.3,yaw=-90,k=.8); S_(s,(1.75,.1),-40,(.3,.7,1.8),'stern'); W_(s,(-1.35,.05),40,(.2,.7,1.8),'calm')
# ------------------------------------------------------------------ and all of it back again
def longwalk(s): F.hall(y=40); F.trail(14,0.,-3.,2.0,yaw=180); M=Tr((.1,7.,0))@Rz(-90); F.trolley(M,6); W_(s,(-.95,5.5),0,(-.6,0,1.2),'tired'); S_(s,(.95,8.4),0,(.9,0,1.2),'calm')
def freelamp(s): F.hall(); F.showroom('living'); F.lamp(Tr((-.55,.75,0))); F.plant(Tr((-1.8,1.7,0))); S_(s,(.42,.25),-74,(-.5,.7,1.5),'calm',R=H((.06,.44,-.04),(0,1,.1),(-1,0,0),16)); 
def lowerbox(s): F.warehouse(gap=(.2,2.6)); F.cartonflat(Tr((1.72,1.35,.60))@Rz(88),1.45,.9,.16,'PkWood'); S_(s,(.75,1.15),96,(1.9,1.3,.7),'sad',lean=(26,0),R=W((1.20,.85,.72),(1,0,0),(0,0,1),16),L=W((1.20,1.75,.72),(1,0,0),(0,0,1),16)); W_(s,(-.55,1.0),85,(1.6,1.3,.9),'sad')
def thatsten(s): bedroom(s,clock=1,mouth=dict(frown=.8,blink=.15,aa=.5)); S_(s,(-2.02,.55),112,(-1.0,1.0,.85),'calm',lean=(12,0),R=W((BEDAT[0]-1.62,BEDAT[1]-.20,.98),(1,.3,-.2),(0,0,-1),20))
def goodbye(s): F.hall(y=40); F.couch(Tr((0,3.2,0))); W_(s,(-1.0,-2.2),0,(-.5,-7,1.2),'sad'); S_(s,(1.0,-2.0),150,(0,3.2,.6),'calm'); s.lamp((0,1.6,4.2),(0,3.2,.4),190,.8); rob(s,'b',5,(-.9,4.1),5,1,R=REST,L=REST)
# ------------------------------------------------------------------ that night
NIGHT=dict(night=1)
def chiefasks(s): F.emptyroom(s,1); chief(s,(-.9,-.45),40,'talk',look=(.6,.2,1.35)); W_(s,(.05,.9),-20,(-.7,-.3,.9),'tired'); S_(s,(.75,.35),-48,(-.8,-.4,.9),'calm')
def hopout(s): F.emptyroom(s,1,door_=-100); who(s,'c','chief',(.50,1.15),186,look=(.6,6,1.5),face='calm',R=H((.10,-.16,-.40),(0,-.4,-1),(0,-1,0),30),L=H((.10,-.16,-.40),(0,-.4,-1),(0,-1,0),30),z=.20); A.rope((.50,1.15,.20),.235,.20,.95,1.30,5,.015,186); W_(s,(-.75,-.1),150,(.5,1.2,1.4),'calm'); S_(s,(1.75,-.1),205,(.5,1.2,1.4),'calm')
def floorpair(s,sf='calm',wf='calm',sl=None,wl=None,sR=None,y=-.35,x=.40,wR=None,cx=-.35):
    kw=dict(y=.02,z=.13,pelvis=(-10,0,0),spine=14,feet=((.15,-.62,.03),(.15,-.62,.03)),knee=.30); KN=H((.16,.38,-.10),(-.1,1,-.3),(0,0,-1),12)
    M=Tr((cx,y,.02)); s.sit('w','salandra',M,-x,look=wl or (-.3,-3,.8),face=E(wf),R=wR or KN,L=KN,**{**kw,'feet':((.06,-.84,.05),(.06,-.84,.05)),'knee':.0}); ball((-x,-.38,.10),(.42,.84,.26),'PkR','lap',PK.root('lapr',M)); s.sit('s','shrimp',M,x,look=sl or (.1,-3,.8),face=E(sf),R=sR or KN,L=KN,**kw)
def evidence(s): F.emptyroom(s,1); floorpair(s,'calm','half',wl=(.3,-.9,.95),sl=(.1,-1.1,.95),sR=H((.24,.42,-.06),(0,.3,1),(0,-1,0),56)); G=s.A['s'].grip('Right',0).translation; F.allen(Tr(G+V((0,-.03,.02)))@Rz(60),1.5)
def goodrug(s): F.emptyroom(s,1); floorpair(s,'calm','calm',wl=(-.4,-1.2,0),sl=(-.3,-1.2,0))
def lastpage(s): F.emptyroom(s,1,sides='lr'); floorpair(s,dict(blink=.30),dict(blink=.20),wl=(-.3,-4,.9),sl=(-.4,-4,.9))
# ------------------------------------------------------------------ the cover
def cover(s):
    S_(s,(.28,0),8,(-.3,-6,1.3),'stern',R=H((.05,.50,.12),(0,1,0),(-1,0,0),62)); G=s.A['s'].grip('Right',0).translation; q=Rz(8); F.allen(Tr(G+q.to_3x3()@V((0,-.02,-.02)))@q@Rx(90),2.6); W_(s,(-.58,.55),12,(.3,-2,1.6),'sly',R=H((.36,.24,-.10),(0,1,.1),(-1,0,0),62),L=REST); G=s.A['w'].grip('Right',0).translation; F.lamp(Tr(G+V((0,-.02,0)))@Ry(-5)@Tr((0,0,-1.0)),1.12)
