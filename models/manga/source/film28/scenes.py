"""scenes.py : what stands where in FAMILY BUSINESS. s Shrimp Detective, f Mr. Finley, c the librarian, who keeps the register, g q m e the people behind the doors.
Shrimp Detective is on the left and Mr. Finley on the right, in his kart, also indoors. He wears his father's shoes."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes27b import *
import biz28 as BZ,base
from biz28 import CZ,HX
BY8=BZ.BY
def S_(s,at,yaw,look=None,face='calm',shoes=1,**k): o=who(s,'s','shrimp',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k}); shoes and bigshoes(s); return o
def X28(s,k,name,at,yaw,look=None,face='calm',**q): return who(s,k,name,at,yaw,look=look or front_(at,yaw),face=face,**{**dict(R=REST,L=REST),**q})
def F_(s,pose='talk',at=(.75,0),yaw=0,k=1.2,size=.34,wind=(0,0,1.),**q): return fin(s,pose,at,yaw,wind=wind,size=size,k=k,**q)
GUN8=dict(R=H((.14,.42,.10),(0,.25,1),(-1,0,0),60))
# ------------------------------------------------------------------ his office
def firm28(s): firm(s); s.stand; 
def padhand(s,k=.17): g=s.A['s'].grip('Right',0).translation; M7.pad(Tr(g+V((.03,-.07,.03)))@Rz(18)@Rx(-10)@Matrix.Scale(k,4),('NONE','OF YOURS'),.145)
def desk(pose='talk',sf='calm',sl=None,pad=0,ash=1,t=(9,5),sR=None,extra=None,fy=0,lean=0):
    def f(s):
        FM.office(t); FIN3(s,pose,at=(.45,.62),yaw=fy); ash and FM.ashes((1.15,-.05,DZ),.20,6); S_(s,(-.85,-.20),62,sl or (.45,.5,1.5),sf,R=sR or (H((.10,.38,.06),(0,.5,1),(0,-1,0),50) if pad else REST),lean=(lean,0)); pad and padhand(s); extra and extra(s)
    return f
def padsmoke(s): cube((0,.6,0),(9,.1,9),'PkWood','dk',bevel=0); M7.pad(Ry(-5),('NONE','OF YOURS'),.145); s.PT['c']=(0,0,0); pass
def five(k=.34): 
    def e(s): g=s.A['s'].grip('Right',0).translation; GR.ten(Tr(g+V((.06,.02,.03)))@Rz(62)@Rx(74),k); s.PT['bill']=tuple(g+V((.06,.02,.05)))
    return e
def fivefire(s): five()(s); s.fires+=[(V(s.PT['bill'])+V((.04,-.02,.03)),.26,(0,0,1.),6,4)]
# ------------------------------------------------------------------ the corridor
def halls(s): BZ.hall(); S_(s,(-.72,-.6),6,(-.1,-5,1.5),'calm',clip='37_01',t0=.62); F_(s,'talk',(.62,-.35),0)
def halltalk(pose='talk',sf='talk',sl=None,**k):
    def f(s): BZ.hall(); S_(s,(-.62,-.5),44,sl or (.6,-.4,1.2),sf); F_(s,pose,(.66,-.35),0,**k)
    return f
# ------------------------------------------------------------------ the register of companies
def CL(s,face='calm',look=None,at=(.30,1.52),yaw=0,**k): return X28(s,'c','librarian',at,yaw,look or (-.3,-1.5,1.4),face,**k)
def atcounter(cf='calm',sf='calm',n=3,sl=None,cl=None,fi=1,sat=(-.62,.28),yaw=140,sR=None,extra=None,sky=0,mess=0):
    def f(s):
        BZ.counter(n); BZ.bell(-.55); CL(s,cf,cl or (-.5,.3,1.5),**dict(R=W((.06,.98,CZ+.05),(0,-1,0),(0,0,-1),14),L=W((.56,.98,CZ+.05),(0,-1,0),(0,0,-1),14))); S_(s,sat,yaw,sl or (.3,1.4,1.55),sf,R=sR or REST)
        fi and F_(s,'drive',(1.45,-.25),158,k=1.1); mess and noodled(s); extra and extra(s)
    return f
def signreg(s): BZ.counter(3); BZ.bell(-.55); words('REGISTER OF COMPANIES',(-.55,.70,2.36),.17,'PkInk') if 0 else None; cube((-.75,.95,2.42),(2.35,.06,.36),'PkK','rsn',bevel=0); cube((-.75,.92,2.42),(2.27,.06,.28),'PkPaper','rsn',bevel=0); words('REGISTER OF COMPANIES',(-.75,.885,2.36),.155,'PkInk'); rods([((x,.95,2.6),(x,.95,4.4),.015) for x in(-1.7,.2)],'PkK','rsw',6); CL(s,'calm',(0,-3,1.5),R=W((.06,.98,CZ+.05),(0,-1,0),(0,0,-1),14),L=W((.56,.98,CZ+.05),(0,-1,0),(0,0,-1),14)); S_(s,(-.72,-.35),172,(.2,1.5,1.5)); F_(s,'drive',(1.20,-.55),186,k=1.1)
def noodled(s):
    """what is left of the morning, on his hat and his shoulder"""
    c=s.A['s'].world(0).translation if hasattr(s.A['s'],'world') else V(s.A['s'].mouth(0)); a=V(s.A['s'].mouth(0)); PK.pile((a.x-.02,a.y+.05,a.z+.335),.13,.09,110,.009,1,5,0.)
def outin(n):
    """out of the door, and in again"""
    def f(s):
        if n==0: BZ.doorwall((),0,1); S_(s,(-.05,.6),176,(0,5,1.5),clip='37_01',t0=.62); F_(s,'glance',(1.35,.2),0,k=1.1)
        else: BZ.doorwall((),0,1); S_(s,(-.05,.9),4,(.3,-3,1.5),'calm',clip='37_01',t0=.62); F_(s,'glance',(1.35,.2),0,k=1.1)
    return f
def tickethand(s): 
    g=s.A['s'].grip('Right',0).translation; BZ.ticket(Tr(g+V((.03,-.05,.06)))@Rz(20)@Rx(-8),'41907',.52)
def waits(sf='calm',pose='drive',n=3,sl=None,t=1,fy=-14,extra=None):
    def f(s):
        BZ.room28('HsPapB'); BZ.now(n,(.05,BY8-.06,2.32)); BZ.bench(-.55,1.5,1.25); s.sit('s','shrimp',Tr((-.55,1.25,0)),0.,y=.0,z=.52,feet=((.13,-.44,0),(.13,-.44,0)),look=sl or (-.3,-5,1.3),face=E(sf),R=H((.12,.34,.02),(-.1,.6,.9),(0,-1,0),50) if t else H((.12,.34,-.10),(-.1,1,-.1),(0,0,-1),14),L=H((.16,.34,-.10),(-.1,1,-.1),(0,0,-1),14),spine=8); bigshoes(s); t and tickethand(s); F_(s,pose,(.88,.85),fy,k=1.1); extra and extra(s)
    return f
def shoesdown(s): waits('calm','drive',4,(-.55,.4,.1),0)(s); s.PT['c']=(-.55,.78,.10)
# ------------------------------------------------------------------ white-collar crime
def collardoor(s): BZ.doorwall(('WHITE','COLLARS'),-.05); S_(s,(-.72,1.35),72,(.1,1.9,1.3),'squint',lean=(10,0),L=W((-.34,1.98,1.36),(.2,1,.3),(0,0,-1),10)); F_(s,'talk',(1.02,.75),-30,k=1.1); GR.smoke([(.30,2.02,.10,.07),(.10,2.0,.07,.05),(-.18,1.98,.09,.06),(.5,1.95,.16,.08)])
CLOUD=[(-2.4,1.3,2.75,.34),(-1.5,1.6,2.95,.28),(-.2,1.8,3.05,.30),(1.2,1.6,2.95,.30),(2.3,1.3,2.8,.34),(-.52,.55,1.25,.07),(-.46,.6,1.44,.10),(1.52,.55,1.25,.07),(1.58,.6,1.46,.10)]
def steamers(s,look=None,face='calm',up=0):
    BZ.press(-1.02,.45); BZ.press(1.10,.45); BZ.press(.05,1.3); q=look
    for k,n,(x,y),yw in(('g','elbows',(-1.05,.98),10),('q','vendor',(1.10,.98),-10),('m','sleeper',(.05,1.80),0)):
        hx=x+.16; X28(s,k,n,(x,y),yw,q or (x,y-.6,.95),face,R=CHEER if up else W((hx,y-.50,1.03),(-.3,-1,0),(0,0,-1),50),L=CHEER if up else W((x-.28,y-.44,.95),(0,-1,0),(0,0,-1),12)); BZ.iron((x+.16,y-.54,.895),10)
def collars28(s): BZ.room28('HsPapA'); BZ.rail(1.9,2.35); BZ.rail(1.35,2.70,seed=2); BZ.bag((-.80,-.35,0),.85); BZ.bag((.86,-.40,0),.9); steamers(s); GR.smoke(CLOUD[5:])
def morning(n):
    def f(s):
        BZ.room28('HsPapA'); BZ.rail(1.9,2.25)
        if n==0: BZ.press(.55,.10); X28(s,'g','elbows',(.58,.66),-22,(-.6,.1,1.5),'calm',R=W((.72,.16,1.03),(-.3,-1,0),(0,0,-1),50),L=REST); BZ.iron((.70,.12,.895),10); S_(s,(-.72,.05),62,(.5,.5,1.5),'talk')
        if n==1: X28(s,'g','elbows',(-.58,.35),48,(.6,.2,1.3),'talk2',L=REST,R=UPH if 'UPH' in globals() else HIGHF); F_(s,'talk',(.68,.0),-52,k=1.15)
        if n==2: S_(s,(-.55,.0),40,(.6,-.1,1.25),'talk'); F_(s,'drive',(.72,.0),-35,k=1.15)
    return f
def collarbang(s): BZ.room28('HsPapA'); BZ.rail(1.9,2.35); BZ.press(1.10,.45); BZ.press(.30,1.2); t=(1.02,.98,1.25); X28(s,'q','vendor',(1.10,.98),-20,(-1,.2,1.4),'shock',R=CHEER,L=CHEER); X28(s,'m','sleeper',(.35,1.72),-10,(-1,.2,1.4),'shock',R=CHEER,L=CHEER); S_(s,(-.85,.15),65,t,'stern',R=s.aim(t,.52)); gunhand(s); s.PT['hit']=t
def heapcollar(at,R=.44,H_=.42,k=2.2,seed=4): PK.pile((at[0],at[1],0),R,H_,520,.013,3,seed,0.); BZ.collar(Tr((at[0],at[1]-.04,H_*.86))@Rz(12)@Ry(8),k)
def caseclosed(s): BZ.room28('HsPapA'); BZ.rail(1.9,2.25); heapcollar((-.72,.45)); heapcollar((.15,.9),.40,.40,2.,5); heapcollar((.95,.40),.44,.42,2.2,6)
# ------------------------------------------------------------------ the skeleton staff
def staffdoor(s): BZ.doorwall(('STAFF',),.10); S_(s,(-.60,.95),150,(.1,2.1,1.7),'calm'); F_(s,'talk',(1.05,.45),-28,k=1.15)
def row(y,X,seed=1,**k):
    for i,x in enumerate(X): BZ.desk28(x,y); BZ.screen(x+.30,y-.02); BZ.keys(x-.10,y+.12); BZ.mug(x-.44,y-.10); M=Tr((x-.06,y+.72,0)); BZ.chair28(M); BZ.skel(M,hands=((-.16,-.56,.80),(.12,-.56,.80)),tie=(i+seed)%3!=1,yaw=((i*37+seed*23)%40)-20,tilt=((i*17+seed*5)%14)-7,dust=(i+seed)%2,**k)
def staff28(s): BZ.room28('HsPapB'); BZ.blinds(-2.2); BZ.blinds(.4); BZ.blinds(3.0); row(.95,(-2.0,-.68,.66,2.0),1); row(-.55,(-1.25,.25),2); S_(s,(1.42,-.25),150,(.2,.6,1.2),'calm'); 
def deborah(n,sf='calm',pose='talk'):
    def f(s):
        BZ.room28('HsPapB'); BZ.blinds(1.9 if n!=2 else -.2); x=.55; BZ.desk28(x,.30); BZ.keys(x,.40); BZ.mug(x-.42,.22); M=Tr((x,1.0,0)); BZ.chair28(M); up=(.30,-.15,1.52)
        BZ.skel(M,hands=((-.16,-.54,.80),up if n==1 else (.16,-.54,.80)),tie=0,yaw=-38 if n!=1 else 24,jaw=.02 if n==2 else 0,dust=1); s.PT['d']=(x,.85,1.25)
        if n==1: F_(s,pose,(1.55,.0),-62,k=1.15)
        else: S_(s,(-.58,.20),58,(.5,.9,1.3),sf)
    return f
CLK=(.95,BY8-.02,2.38)
def clockshot(s): BZ.room28('HsPapB'); BZ.clock(CLK,.36); row(.85,(.0,1.30),1); t=(CLK[0],CLK[1]-.08,CLK[2]); S_(s,(-.98,.10),38,t,'stern',R=s.aim(t,.52)); gunhand(s); s.PT['hit']=t
def lunch(s):
    BZ.room28('HsPapB'); BZ.blinds(-2.2); BZ.blinds(2.9); x0=.35; rods([((x0,BY8-.06,2.55),(x0,BY8,2.55),.05)],'PkK','ck',12)
    for i,(x,y) in enumerate(((-1.55,.75),(-.05,.95),(1.45,.75),(-.80,-.55),(.72,-.55))):
        BZ.desk28(x,y); PK.pile((x-.02,y-.02,.745),.25,.20,260,.011,2,4+i,.745); M=Tr((x-.04,y+.72,0)); BZ.chair28(M); z=1.30; hx=(x-.04)
        BZ.skel(M,hands=((-.20,-.42,.98),(.10,-.34,1.16)),tie=i%3!=1,yaw=(-12,8,14,10,-10)[i],tilt=(6,-5,4,-8,7)[i],jaw=.035,food=1); g=(x+.06,y+.38,1.16); rods([(g,(x+.00,y+.44,1.24),.007)],'PkK','frk',5); BZ.ball((x-.01,y+.46,1.225),(.07,.06,.06),'PkPaper','bit')
        PK.pile((x-.04,y+.62,0),.24,.12,150,.011,1,9+i,0.)
# ------------------------------------------------------------------ liquid, inside, hostile
def asset(n,sf='calm'):
    def f(s):
        BZ.room28('HsPapA'); BZ.blinds(-.1,1.6); BZ.liquid((.02,.25),.62)
        if n!=1: S_(s,(-.86,.25),46,(.1,.2,.1),sf,lean=(8,0))
        F_(s,'down' if n!=2 else 'talk',(1.45,.95),-40,k=1.1)
    return f
def assetclose(s): LO.flat(-9,-9,9,4,0,'HsFloor','dfl'); cube((0,4,2),(18,.1,4),'HsPapA','w',bevel=0); BZ.liquid((-.12,0),.74); s.PT['c']=(.10,.05,.12)
def insiders(s):
    BZ.closet(0,2.1); up=(0,-.1,1.25)
    for k,n,at,yw,c in(('g','chips',(-.68,.55),42,0),('q','taco',(-.28,.95),16,1),('m','bongoman',(.30,1.0),-14,0),('e','loudlook',(.72,.58),-40,1)): X28(s,k,n,at,yw,up if c else (-at[0]*.6,.6,1.2),'calm',R=H((.08,.34,-.22),(-.2,.5,1),(0,-1,0),50),L=REST); g=s.A[k].grip('Right',0).translation; [BZ.card(Tr(g+V((.035*j,-.05-.004*j,.10)))@Rz(yw)@Ry(14*j),.9,'PkS' if (j+c)%2 else 'PkG') for j in(-1,0,1)]
def insidetalk(sf='talk',pose='talk'):
    def f(s): BZ.closet(-.55,1.0); X28(s,'g','chips',(-.72,.75),20,(-.3,.4,1.2)); X28(s,'e','loudlook',(-.25,.95),-20,(-.6,.5,1.2)); S_(s,(-.55,-.55),55,(.7,-.5,1.3),sf); F_(s,pose,(.80,-.55),-42,k=1.15)
    return f
def hostile(n):
    def f(s):
        BZ.room28('HsPapA'); BZ.blinds(0,2.2); BZ.desk28(0,.75,1.3); BZ.mug(-.5,.70)
        if n==0: BZ.chair28(Tr((.28,1.55,0))); s.sit('q','vendor',Tr((.28,1.55,0)),0.,y=.06,z=.55,feet=((.13,-.34,0),(.13,-.34,0)),look=(-.7,1.2,1.5),face=E('smile'),R=W((.10,.85,.78),(0,-1,0),(0,0,-1),14),L=W((.46,.85,.78),(0,-1,0),(0,0,-1),14)); X28(s,'g','elbows',(-.72,1.30),62,(.3,1.4,1.3),'talk2',lean=(12,0),R=H((.10,.36,-.02),(0,1,.3),(0,0,1),12),L=REST)
        if n==1: X28(s,'g','elbows',(-.62,1.40),50,(.5,1.2,1.5),'smile',R=H((.34,.28,.02),(.6,.8,.2),(0,0,1),6)); X28(s,'q','vendor',(.62,1.40),-50,(-.5,1.2,1.5),'smile',L=REST,R=H((.34,.28,.02),(.6,.8,.2),(0,0,1),6)); BZ.chair28(Tr((0,1.75,0)))
    return f
def takefreeze(s): BZ.room28('HsPapA'); BZ.blinds(1.0,2.2); BZ.desk28(1.0,.75,1.3); BZ.chair28(Tr((1.0,1.75,0))); X28(s,'g','elbows',(.50,1.45),-20,(-.9,0,1.5),'wide',R=CHEER,L=CHEER); X28(s,'q','vendor',(1.42,1.45),-30,(-.9,0,1.5),'wide',R=CHEER,L=CHEER); t=(.55,1.3,1.35); S_(s,(-.78,.0),50,t,'yell',R=s.aim(t,.50)); gunhand(s)
def whywecame(s): BZ.room28('HsPapA'); S_(s,(-.55,.0),52,(.7,.0,1.25),'calm',R=H((.20,.38,-.16),(-.1,.5,1),(-1,0,0),60)); gunhand(s); F_(s,'talk',(.76,.0),-45,k=1.15)
def takebang(s): BZ.room28('HsPapA'); BZ.blinds(.55,1.8); BZ.desk28(.55,.75,1.3); heap2=[PK.pile((x,.0,0),.38,.36,460,.013,2,3+i,0.) for i,x in enumerate((.30,1.12))]; t=(.6,.15,.5); S_(s,(-.95,.05),70,t,'stern',R=s.aim(t,.50)); gunhand(s)
def hallout(s): BZ.hall(out=1); S_(s,(-.52,-.55),4,(-.1,-5,1.5),'calm',**GUN8); gunhand(s); noodled(s); F_(s,'drive',(.60,-.30),0)
# ------------------------------------------------------------------ the register
def vault28(s): BZ.vault(); BZ.lectern(0,1.1); BZ.book(Tr((0,1.00,1.27))@Rx(-30),.52); X28(s,'c','librarian',(.95,1.30),-52,(0,1.,1.3),'calm'); S_(s,(-.62,-.2),165,(0,1.1,1.3)); F_(s,'drive',(.85,-.55),186,k=1.05)
def reading(n):
    def f(s):
        cube((0,3,2),(18,.1,8),'PkG','vbk',bevel=0); BZ.lectern(0,-.05); BZ.book(Tr((0,-.02,1.20))@Rx(-52),.46,1 if n else 0,('L','M') if not n else ('M','O')); S_(s,(-.42,.62),16,(0,0,1.15),'squint' if n==0 else 'wide',R=W((-.06,.10,1.36),(.5,-1,-.3),(0,0,-1),30),L=REST); X28(s,'c','librarian',(.55,.72),-18,(0,0,1.2),'calm')
    return f
def bookclose(gap): 
    def f(s): cube((0,.6,0),(9,.1,9),'PkG','dk',bevel=0); BZ.book(Ry(0),1.,gap,('M','N') if gap else ('L','M')); s.PT['c']=(0,0,0); s.PT['gp']=(.28,-.05,.1)
    return f
def everybody(s): cube((0,3,2),(18,.1,8),'PkG','vbk',bevel=0); LO.flat(-9,-9,9,3,0,'HsFloor','vfl'); BZ.lectern(-.62,.20); BZ.book(Tr((-.62,.12,1.20))@Rx(-40),.46,1); t=(1.05,.0,1.35); S_(s,(-1.02,.85),30,t,'squint'); X28(s,'c','librarian',(-.22,.90),40,t,'calm'); F_(s,'drive',(.95,.0),0,k=1.2)
def anyone(s): cube((0,3,2),(18,.1,8),'PkG','vbk',bevel=0); F_(s,'talk',(0,0),0,k=1.25,size=.46)
def tomato(s): cube((0,.6,0),(9,.1,9),'PkG','dk',bevel=0); BZ.book(Ry(0),1.,1,('M','N')); r=random.Random(2); [ball((.34+x,-.030,z),(a,.012,a*1.05),'PkR','tom',None,24) for x,z,a in((.10,-.18,.19),(.30,-.34,.10),(.22,-.02,.07),(.42,-.24,.05),(.02,-.40,.06))]; s.PT['c']=(.30,0,-.16)
def taste28(s): cube((0,3,2),(18,.1,8),'PkG','vbk',bevel=0); S_(s,(-.05,.0),6,(.05,-.5,1.45),'squint',R=H((.05,.34,.22),(-.3,.2,1),(0,-1,0),62,point=1)); g=s.A['s'].grip('Right',0).translation; ball(tuple(g+V((.01,-.045,.085))),.030,'PkR','tom')
def cooking(sf='calm',pose='talk'):
    def f(s): cube((0,3,2),(18,.1,8),'PkG','vbk',bevel=0); LO.flat(-9,-9,9,3,0,'HsFloor','vfl'); S_(s,(-.58,.0),50,(.7,.0,1.3),sf); F_(s,pose,(.72,.0),-42,k=1.18)
    return f
def down28(s):
    """under the building: pipes, one door with a light behind it, and something red that comes out under it"""
    BZ.doorwall((),.02); cube((.02,BY8-.02,1.50),(.66,.06,.66),'PkPaper','bdw',bevel=0); rods([((.02,BY8-.06,1.17),(.02,BY8-.06,1.83),.018),((-.31,BY8-.06,1.50),(.35,BY8-.06,1.50),.018)],'PkK','bdx',6)
    rods([((-6,BY8-.25,z),(6,BY8-.25,z),r) for z,r in((2.75,.11),(3.05,.07),(3.35,.14))]+[((-1.7,BY8-.25,0),(-1.7,BY8-.25,2.75),.09),((1.9,BY8-.25,0),(1.9,BY8-.25,3.05),.07)],'PkS','pip',16); [rods([((x-.05,BY8-.25,z),(x+.05,BY8-.25,z),r+.03)],'PkK','pij',16) for x in(-2.4,-.9,.7,2.3) for z,r in((2.75,.11),(3.35,.14))]
    P=[(x,BY8-.03-(y+.10*math.sin(x*9)+.05*math.sin(x*23)),.008) for x,y in zip(np.linspace(-.5,.55,24),[.04+.62*math.sin(pi*i/23)**.8 for i in range(24)])]; base.mesh('tom',[(-.5,BY8,.008)]+P+[(.55,BY8,.008)],[tuple(range(26))],PK.m('PkR'),False)
    GR.smoke([(-.45,2.0,2.32,.09),(-.20,1.95,2.46,.12),(.15,1.9,2.5,.13),(.48,2.0,2.36,.10),(-.62,1.95,.12,.07),(.68,1.95,.14,.08)]); S_(s,(-.62,.35),172,(.0,2.2,1.4)); F_(s,'drive',(.72,-.35),188,k=1.1)
# ------------------------------------------------------------------ the cover
def cover(s):
    BZ.room28('HsPapB'); BZ.skel(Tr((-1.02,1.15,.42)),hands=((-.20,-.20,.62),(.20,-.20,.62)),yaw=14,tilt=5); BZ.skel(Tr((1.20,1.15,.42)),hands=((-.20,-.20,.62),(.20,-.20,.62)),yaw=-14,tilt=-6)
    S_(s,(-.42,.15),8,(0,-5,1.5),'stern',R=H((.12,.36,.02),(0,.5,1),(0,-1,0),50),L=HIP); padhand(s,.20); F_(s,'drive',(.52,.0),-4,k=1.24,size=.42)
