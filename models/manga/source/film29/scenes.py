"""scenes.py : what stands where in COOKING THE BOOKS. s Shrimp Detective, f Mr. Finley, a the man who cooks the books, b the Boss, d Lime, g Rock Salt, k Dart, z whoever stood in the door.
In the kitchen he is on the left and the cook behind the stove, on the right. In the frogs' office he is on the left and the frogs sit on the right. Mr. Finley waits in his kart outside."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes28b import *
import cook29 as CK,frogs as FG_
from cook29 import SZ
def FR(s,k,at,yaw,look=None,face='calm',**q): return who(s,k,dict(b='boss',d='deal',g='big',k='small')[k],at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**q})
def frogsit(s,k,x,y,look=None,face='calm',R=None,L=None): BZ.chair28(Tr((x,y,0))); s.sit(k,dict(b='boss',d='deal',g='big',k='small')[k],Tr((x,y,0)),0.,y=.06,z=.55,feet=((.14,-.34,0),(.14,-.34,0)),look=look or (x,-5,1.3),face=E(face),R=R or W((x-.17,y-.62,.78),(.2,-1,0),(0,0,-1),14),L=L or W((x+.17,y-.62,.78),(-.2,-1,0),(0,0,-1),14))
def AC(s,at,yaw,look=None,face='calm',**q): o=X28(s,'a','bookcook',at,yaw,look,face,**q); return o
def toque(s,k='a'):
    """a paper hat, as in the burger place"""
    a=s.A[k]; c=V(a.mouth(0)); y=math.radians(a.d['yaw']); f=V((math.sin(y),-math.cos(y),0)); q=c-f*.085+V((0,0,.155)); rods([(tuple(q),tuple(q+V((0,0,.14))),.098)],'PkPaper','tqe',24); ball(tuple(q+V((0,0,.17))),(.27,.27,.15),'PkPaper','tqe')
# ------------------------------------------------------------------ the kitchen in the basement
def kitchenall(s): CK.kitchen29(); AC(s,(.16,1.85),-10,(-.6,1.2,1.0),R=W((.08,1.30,1.18),(-.6,-1,0),(0,0,-1),50),L=REST); toque(s); g=s.A['a'].grip('Right',0).translation; CK.ladle(g,(-.25,1.16,1.14)); S_(s,(-.72,-.75),170,(-.3,1.3,1.2)); F_(s,'drive',(.92,-.35),188,k=1.)
def cooks(af='calm',sf='talk',al=None,taste=0,fi=0,extra=None):
    def f(s):
        CK.kitchen29(line=1,soup_=0); AC(s,(.62,1.82),-26,al or (-.6,.2,1.5),af,R=W((.42,1.36,1.20),(-.6,-1,0),(0,0,-1),50) if not taste else H((.08,.34,.10),(-.3,.5,1),(0,-1,0),50),L=REST); toque(s); g=s.A['a'].grip('Right',0).translation; CK.ladle(g,tuple(g+V((-.20,-.08,-.14))) if not taste else tuple(V(s.A['a'].mouth(0))+V((-.05,-.13,-.02)))); S_(s,(-.72,.22),142,(.5,1.6,1.5),sf)
        fi and F_(s,'talk',(1.5,.0),160,k=1.1); extra and extra(s)
    return f
def panclose(s): cube((0,3,0),(9,.1,9),'PkPaper','dk',bevel=0); g=Tr((0,.4,-.1))@Rx(62); CK.pan(g@Rz(0),1.); CK.openbook(g@Tr((0,0,.03)),1.); s.PT['c']=(0,0,0)
def fincook(s): CK.kitchen29(soup_=0); F_(s,'talk',(.15,-.1),-14,k=1.15)
def soupbig(s): cube((0,.5,0),(9,.1,9),'PkK','dk',bevel=0); CK.soupface(1.05)
def atpot(n,sf='calm'):
    def f(s):
        BZ.room28('HsPapB'); cube((.25,.45,SZ/2),(2.4,.8,SZ),'PkS','stv',bevel=.01); cube((.25,.45,SZ-.01),(2.5,.86,.05),'PkK','stv',bevel=.01); CK.pot(.12,.42,SZ+.02,.34,.44); top=SZ+.44
        if n==0: S_(s,(-.58,.72),40,(.12,.4,1.3),sf,lean=(12,0),R=W((.06,.40,top-.02),(.3,-.1,-1),(0,-1,0),20),L=REST)
        if n==1: S_(s,(-.58,.72),40,(.10,.3,1.75),sf,R=W((.10,.30,1.86),(.1,-.2,1),(0,-1,0),50),L=REST); CK.wetpage(Tr((.14,.24,1.62))@Ry(4)@Matrix.Scale(.21,4)); [ball((.14+.05*i,.24,1.36-.07*i%.1),(.02,.02,.035),'PkR','drp') for i in(-1,0,1)]
    return f
def pagebig(s): cube((0,.6,0),(9,.1,9),'PkK','dk',bevel=0); CK.wetpage(Ry(-4)); q=random.Random(4); [ball((q.uniform(-.6,.7),-.012,q.uniform(-.95,.2)),(a,.01,a),'PkR','tom',None,20) for a in(.07,.05,.09,.04,.06)]; s.PT['c']=(0,0,0)
def readsit(sf='calm',pose='talk'):
    def f(s): CK.kitchen29(line=1,soup_=0); S_(s,(-.55,-.1),44,(-.25,-.5,1.2) if sf=='squint' else (.7,-.1,1.3),sf,R=H((.10,.36,-.02),(0,.5,1),(0,-1,0),50)); g=s.A['s'].grip('Right',0).translation; CK.wetpage(Tr(g+V((.05,-.06,.03)))@Rz(12)@Matrix.Scale(.14,4)); F_(s,pose,(.80,-.15),-38,k=1.15)
    return f
def pasta29(s): CK.kitchen29(soup_=0); t=(.95,1.5,1.3); S_(s,(-.75,.15),128,t,'stern',R=s.aim(t,.52)); gunhand(s); PK.pile((.62,1.05,SZ+.02),.34,.34,460,.012,3,5,SZ+.02); rods([((.62,1.05,1.24),(.62,1.05,1.40),.10)],'PkPaper','tqe',24); ball((.62,1.05,1.42),(.27,.27,.15),'PkPaper','tqe')
# ------------------------------------------------------------------ the one honest door
def frogdoor29(s): CK.frogdoor(); S_(s,(-.50,-.55),170,(0,2,1.9),'stern',R=GUNUP); gunhand(s); F_(s,'glancer',(.85,-.75),186,k=1.1)
def bursts(s): BZ.doorwall((),-.05,1,mt='HsPapA',inside='PkPaper'); S_(s,(-.05,1.45),0,(.1,-5,1.4),'stern',R=H((.20,.50,.05),(0,1,.05),(-1,0,0),60)); gunhand(s)
def four(face='calm',look=(-.9,-3,1.5)):
    def f(s):
        CK.office29(1,((-1.15,.75),(.0,.95),(1.10,.75))); frogsit(s,'d',-1.15,1.40,look,face); frogsit(s,'b',0,1.62,look,face); frogsit(s,'k',1.10,1.40,look,face); FR(s,'g',(.62,1.72),-4,look,face,**FOLD)
    return f
def office_all(s): CK.office29(1,((-1.15,.95),(.0,1.15),(1.10,.95),(.55,-.35))); frogsit(s,'d',-1.15,1.62,(-1.1,.9,.8)); frogsit(s,'b',0,1.84,(0,1.1,.8)); frogsit(s,'k',1.10,1.62,(1.1,.9,.8)); frogsit(s,'g',.55,.32,(.5,-.4,.8)); CK.adding(.55,-.38); S_(s,(-.78,-.55),150,(0,1.,1.2),'squint')
def boss(bf='talk',sf='calm',sl=None,bl=None,gun=0,extra=None,sR=None,bR=None,clean=0):
    """he stands in front of the Boss's desk"""
    def f(s):
        CK.office29(1,()); BZ.desk28(.42,.55,1.15); clean or CK.papers(.80,.62,n=12); frogsit(s,'b',.42,1.24,bl or (-.7,.2,1.5),bf,R=bR); S_(s,(-.72,.12),54,sl or (.42,.9,1.35),sf,R=sR or REST)
        if gun: import revolver as RV; g=RV.revolver(0); g.matrix_world=Tr((.16,.50,.83))@Rz(90)@Matrix.Scale(1.2,4); s.PT['gg']=(.16,.50,.85)
        extra and extra(s)
    return f
def dartshows(what,sf='calm',kf='talk',sl=None,kl=None):
    def f(s):
        CK.office29(1,()); S_(s,(-.58,.10),48,sl or (.4,.0,1.35),sf); FR(s,'k',(.58,.10),-46,kl or (-.5,.1,1.5),kf,R=H((.08,.40,.02),(0,.5,1),(0,-1,0),50)); g=s.A['k'].grip('Right',0).translation; {'r':CK.receipt,'s':CK.survey}[what](Tr(g+V((-.04,-.06,.05)))@Rz(-10)@Matrix.Scale(.15 if what=='r' else .16,4))
    return f
def flat29(fn,**k):
    def f(s): cube((0,.6,0),(9,.1,9),'PkWood','dk',bevel=0); fn(Ry(-4),**k); s.PT['c']=(0,0,0)
    return f
def cards29(n,sf='calm',df='calm'):
    def f(s):
        CK.office29(1,()); BZ.desk28(.0,.35,1.3); S_(s,(-.74,.62),62,(.2,.4,1.1),sf,R=W((-.22,.40,.80),(.9,-.3,-.1),(0,0,-1),40) if n==0 else H((.10,.36,-.02),(0,.5,1),(0,-1,0),50)); FR(s,'d',(.70,.72),-58,(-.5,.5,1.2) if n else (-.1,.3,.8),df,R=W((.26,.42,.82),(-.9,-.3,0),(0,0,-1),16),L=REST)
        for j in range(5): (n and j==1) or BZ.card(Tr((-.30+.14*j,.25,.755))@Rx(-84)@Rz(0),.85,'PkG')
        if n: g=s.A['s'].grip('Right',0).translation; BZ.card(Tr(g+V((.04,-.05,.05)))@Rz(30),1.,'PkR')
    return f
def taxes(s): CK.office29(1,()); BZ.desk28(.50,.40,1.2); CK.adding(.30,.38); CK.papers(.85,.46,n=20); frogsit(s,'g',.50,1.08,(.3,.4,.8)); S_(s,(-.75,.0),58,(.45,1.,1.4),'calm')
def rivet(s): CK.office29(1,()); frogsit(s,'g',0,1.08,(-.7,.0,1.5),'talk')
def looksin(n):
    """he looks for a crime"""
    def f(s):
        CK.office29(1,())
        if n==0: BZ.desk28(.1,.45,1.2); CK.papers(.4,.5,n=10); S_(s,(-.95,.30),84,(.2,.45,.35),'squint',lean=(46,0),z=-.10); frogsit(s,'k',.1,1.12,(-.5,.3,.8),'calm')
        if n==1: S_(s,(.98,1.28),150,(1.25,2.1,1.95),'squint',R=W((1.02,2.04,1.96),(.3,1,.1),(0,0,-1),12),lean=(6,0)); FR(s,'d',(-.10,.95),62,(1.1,1.9,1.8),'calm',**FOLD)
        if n==2: cube((-.55,1.05,.72),(.9,.6,1.44),'PkS','cab',bevel=.01); g=root_('cdr',Tr((-.55,.58,1.20))); cube((0,0,0),(.80,.5,.30),'PkPaper','cdr',g,bevel=.005); [cube((x,0,.10),(.02,.38,.26),'PkS','fld',g,bevel=0) for x in np.arange(-.34,.36,.06)]; S_(s,(.42,.52),-62,(-.5,.5,1.3),'squint',lean=(16,0),R=W((-.10,.52,1.42),(-.9,0,-.2),(0,0,-1),20)); FR(s,'g',(1.15,1.0),-50,(0,.5,1.4),'calm',**FOLD)
    return f
root_=PK.root
def sweats(s): CK.office29(1,()); S_(s,(0,0),-6,(0,-4,1.5),'wide'); c=V(s.A['s'].mouth(0)); [ball(tuple(c+V(q)),(.018,.018,.036),'PkPaper','swt') for q in((-.10,-.10,.20),(.11,-.10,.17),(.14,-.05,.06),(-.14,-.05,.04))]
def signs29(s): boss('calm','stern',sl=(.1,.3,.8),sR=W((-.10,.30,.86),(.6,-.4,-.4),(0,0,-1),40),extra=lambda s:(CK.survey(Tr((-.06,.36,.760))@Rx(-86)@Matrix.Scale(.15,4),1),rods([((-.06,.30,.79),(-.14,.24,.98),.007)],'PkR','pen',6)))(s)
def bossface(s): boss('wide','calm',bl=(.0,-.6,1.0),clean=1)(s)
# ------------------------------------------------------------------ what the Boss remembers
def young(s,k,at,yaw,f=.80,**q): return FR(s,k,at,yaw,**q)
def table29(): cube((0,.9,.74),(1.5,.8,.05),'PkWood','ytb',bevel=.01); rods([((a*.66,.9+b*.32,0),(a*.66,.9+b*.32,.72),.03) for a in(-1,1) for b in(-1,1)],'PkWood','ytl',8)
def years(s):
    BZ.room28('PkG'); table29(); [GR.ten(Tr((x,y,.775+.006*i))@Rz(i*37%50-25),.26) for i,(x,y) in enumerate(((-.45,.7),(-.2,.95),(.05,.72),(.35,.9),(.5,.66),(-.05,.6)))]; lamp=1; rods([((0,.9,4.),(0,.9,2.25),.012)],'PkK','lmc',6); base.lathe([(.05,.22),(.34,0),(.32,0),(.04,.19)],PK.m('PkK'),32,'lms').location=(0,.9,2.05); ball((0,.9,2.06),.16,'PkPaper','lmb')
    for k,x,y,yw in(('k',-.95,1.10,52),('b',-.32,1.62,10),('g',.42,1.66,-12),('d',1.0,1.10,-52)): FR(s,k,(x,y),yw,(0,.8,.8),'smile',R=W((x*.55,.95+.15*(y>1.3),.80),(0,-1,0),(0,0,-1),16))
def knockopen(s): CK.den29(); CUP_=[FR(s,k,(x,y),180,(0,3.2,1.5),'wide',R=CHEER,L=CHEER) for k,x,y in(('b',-.72,.3),('d',.74,.35))]
def shape(s):
    """whoever it was: no hat, two feelers and a barrel"""
    CK.den29(); at=(0,2.95); g=PK.root('shp',Tr((*at,0))); k='PkK'; cube((0,0,.70),(.44,.20,.95),k,'shp',g,bevel=.08); base.lathe([(.34,.10),(.25,.75),(.20,1.20),(.14,1.36)],PK.m(k),28,'shp').parent=g; ball((0,0,1.56),(.25,.25,.36),k,'shp',g); ball((.0,-.05,1.45),(.16,.3,.16),k,'shp',g); rods([((-.09,0,0),(-.09,0,.3),.06),((.09,0,0),(.09,0,.3),.06)],k,'shp',10,g)
    a=V((.19,0,1.24)); b=V((.44,-.05,1.06)); c=V((.52,-.10,1.30)); rods([(tuple(a),tuple(b),.055),(tuple(b),tuple(c),.05)],k,'shp',12,g); ball(tuple(b),.10,k,'shp',g); ball(tuple(c),.11,k,'shp',g); rods([(tuple(c+V((-.02,0,.05))),tuple(c+V((-.02,0,.30))),.022),(tuple(c+V((-.02,0,.05))),tuple(c+V((-.02,0,.15))),.036)],k,'shp',12,g); rods([((-.19,0,1.24),(-.30,0,.98),.055),((-.30,0,.98),(-.27,-.02,.74),.05)],k,'shp',12,g)
    for s_ in(-1,1): M7.feeler([(s_*(.06+.62*t),2.90,1.70+.62*math.sin(2.3*t)-.62*t*t) for t in np.linspace(0,1,24)],.013)
def doorfull(s): shape(s); q=[PK.pile((x,y,0),r,h,n,.014,2,i+3,0.) for i,(x,y,r,h,n) in enumerate(((-.78,1.25,.55,.5,420),(.80,1.15,.55,.48,420),(-.62,.0,.62,.55,460),(.72,-.15,.60,.52,460),(.05,.75,.42,.34,300)))]
def left29(s): CK.den29(); [PK.pile((x,y,0),r,h,n,.014,2,i+3,0.) for i,(x,y,r,h,n) in enumerate(((-.95,1.0,.5,.45,420),(1.0,1.1,.5,.45,420),(1.2,-.1,.5,.45,400)))]; PK.pile((-.22,.30,0),.62,.70,700,.013,2,8,0.); FR(s,'b',(-.22,.42),-4,(0,-4,1.0),'wide',z=-.78)
# ------------------------------------------------------------------ the bill
def limefile(s): CK.office29(1,()); CK.cabinet(-.55,1.15,4,.8); FR(s,'d',(.20,.72),-64,(-.9,.3,1.5),'talk',R=H((.10,.40,.04),(0,.5,1),(0,-1,0),50)); g=s.A['d'].grip('Right',0).translation; CK.invoice(Tr(g+V((-.05,-.05,.06)))@Rz(-14)@Matrix.Scale(.15,4)); S_(s,(-.95,-.15),58,(.1,.5,1.5),'calm')
def outside29(sf='calm',pose='talk'):
    def f(s): BZ.room28('HsPapB'); S_(s,(-.55,.0),48,(.7,.0,1.3),sf); F_(s,pose,(.74,.0),-42,k=1.15)
    return f
def validated(s): CK.office29(1,()); S_(s,(-.58,.05),48,(.5,.0,1.4),'calm'); FR(s,'b',(.62,.10),-46,(-.5,.1,1.5),'talk',R=H((.10,.42,-.04),(-.1,1,.2),(0,0,1),20)); g=s.A['b'].grip('Right',0).translation; BZ.ticket(Tr(g+V((-.03,-.04,.05)))@Rz(-20)@Rx(-20),'PARKING',.42) if 0 else CK.paper(Tr(g+V((-.03,-.04,.07)))@Rz(-20)@Matrix.Scale(.20,4),1.3,.8,'PARKING',[('PAID',)],.20)
def after(s): CK.office29(1,()); BZ.desk28(0,.35,1.5); FR(s,'k',(-.72,.95),36,(.2,.6,1.3),'talk',R=H((.08,.40,-.02),(0,.5,1),(0,-1,0),50)); g=s.A['k'].grip('Right',0).translation; CK.survey(Tr(g+V((.04,-.06,.05)))@Rz(10)@Matrix.Scale(.15,4),1); frogsit(s,'b',.20,1.05,(-.6,.9,1.3),'calm'); FR(s,'d',(1.05,.95),-44,(-.5,.9,1.3),'calm',**FOLD)
def brine29(s): FM.brine(3.0); FM.litwindow(3.0); g=V((-1.3,2.82,4.3)); k='PkK'; ball(tuple(g+V((0,-.02,-.02))),(.70,.06,.75),k,'wsh'); ball(tuple(g+V((0,-.02,.55))),(.32,.06,.46),k,'wsh'); [M7.feeler([(g.x+s_*(.06+.55*t),g.y-.03,g.z+.72+.42*math.sin(2.3*t)-.42*t*t) for t in np.linspace(0,1,18)],.016) for s_ in(-1,1)]; S_(s,(.10,-2.7),176,(-1.3,3,4.7),'calm'); F_(s,'glancer',(1.35,-2.7),182,k=1.05)
# ------------------------------------------------------------------ the cover
def cover(s):
    BZ.room28('HsPapB'); cube((0,.30,SZ/2),(2.6,.7,SZ),'PkS','stv',bevel=.01); cube((0,.30,SZ-.01),(2.7,.78,.05),'PkK','stv',bevel=.01); CK.panbook(.42,.12,SZ+.03,1.0,0,0); CK.pot(-.62,.25,SZ+.02,.24,.34)
    S_(s,(.0,1.0),0,(0,-5,1.5),'squint',R=H((.16,.38,.02),(0,.5,1),(0,-1,0),50),L=REST); g=s.A['s'].grip('Right',0).translation; CK.wetpage(Tr(g+V((-.03,-.06,.05)))@Rz(-6)@Matrix.Scale(.17,4)); FR(s,'b',(.86,1.45),-10,(0,-5,1.5),'stern',**FOLD); FR(s,'d',(-.82,1.45),10,(0,-5,1.5),'calm',**FOLD)
def atma(s): M7.kitchen(win=0); W_(s,(-.10,.0),14,(.6,-3,1.4),'talk',R=HIP,L=EAR); g=hold_phone(s,'w','Left'); FM.cord(tuple(g+V((0,0,-.10))),(1.6,1.9,1.35),.35); O_(s,(.85,.75),-34,(0,.1,1.4),'calm',**FOLD)
def inhall(s): BZ.room28('HsPapB'); S_(s,(.0,.0),-14,(.3,-3,1.4),'talk',R=REST,L=EAR); g=hold_phone(s,'s','Left'); cube((.95,BY8-.08,1.5),(.34,.14,.46),'PkK','wph',bevel=.02); cube((.95,BY8-.16,1.52),(.20,.02,.20),'PkPaper','wph',bevel=0); FM.cord(tuple(g+V((0,0,-.10))),(.95,BY8-.16,1.30),.30)
