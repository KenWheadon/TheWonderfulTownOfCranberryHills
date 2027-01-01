"""scenes.py : what stands where in FLIPPED. s Shrimp Detective, w Salandra, b Brenda, x the other cook (Melikoi, blue), dad mum teen kid the crab family, f Mr. Finley.
He stands behind the grill and faces us, so that the patties lie between him and us. Salandra and the customers are on the left, he is on the right. Mr. Finley stops on the left of the window."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes21b import *
import grill22 as GR,food as FD
from grill22 import GZ
GY=.86
def C2(s,at,yaw,look=None,face='calm',**k): return who(s,'s','cook',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
def X2(s,at=(-2.55,2.05),yaw=150,**k): return who(s,'x','blue',at,yaw,look=front_(at,yaw,1.1),face='calm',**{**dict(tail=False,R=H((.14,.40,-.24),(0,1,-.1),(0,0,-1),30),L=REST),**k})
def BR(s,at,yaw,look=None,face='calm',**k): return who(s,'b','brenda',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(R=REST,L=REST),**k})
def spat(s,tip,a='s',S='Right',**q): return GR.spatula(tuple(s.A[a].grip(S,0).translation),tip,**q)
def steam(C,n=4,seed=2,h=1.0,r=.10):
    q=random.Random(seed); return [(C[0]+q.uniform(-.12,.12)*(1+i),C[1]+.02*i,C[2]+.10+h*i/n,r*(1+.45*i)) for i in range(n)]
# ------------------------------------------------------------------ the job
def outside22(s): GR.place(); S_(s,(.55,-3.4),182,(-1.,3,3.4),'calm')
def boss(sf='calm',bf='talk',sl=None,bl=None,extra=None,**k):
    """he on the left, Brenda on the right, in front of the kitchen"""
    def f(s):
        GR.kitchen(450,rul=0); GR.grill(5.,at=(.9,1.35)); X2(s,(-2.3,2.4),165); S_(s,(-.52,-.2),58,sl or (.5,-.3,1.5),sf,**k.get('sk',{})); BR(s,(.52,-.15),-58,bl or (-.5,-.3,1.6),bf,**k.get('bk',{}))
        if extra: extra(s)
    return f
def rulewall(s):
    """the notice, and the two of them in front of it"""
    GR.kitchen(450,rul=0,tal=0); GR.rule((0,GR.BY-.05,2.95),1.45); S_(s,(-.62,.9),176,(0,3,2.9)); BR(s,(.62,.85),168,(0,3,2.9),R=H((.30,.34,.32),(.1,.6,.8),(0,1,0),40,point=1))
def hatgift(s):
    boss('squint','talk',sl=(.3,-.4,1.35),bk=dict(R=H((.02,.50,.06),(0,1,.1),(0,0,1),20)))(s); g=s.A['b'].grip('Right',0).translation; GR.papercap(Tr(g+V((-.02,-.02,.05)))@Rz(40)@Matrix.Scale(1.25,4))
def twohats(s): GR.kitchen(450,rul=0); GR.grill(5.,at=(.9,1.35)); X2(s,(-2.3,2.4),165); C2(s,(-.35,-.2),30,(.5,-.9,1.55),'squint'); BR(s,(.62,-.05),-48,(-.4,-.3,1.6),'half')
LG=13.2
def longline(s):
    """four hundred and fifty of them, in rows of six"""
    GR.kitchen(450); GR.grill(LG,1.06,at=(0,-3.4),yaw=90); GR.row(LG-.3,.92,75,6,at=(0,-3.4),yaw=90); [GR.lampover(0,y,2.25,top=5) for y in(-7.6,-5.2,-2.8,-.4,2.)]; C2(s,(.98,-6.6),-90,(.1,-7.6,.95),'stern',R=HIP,L=HIP); X2(s,(-2.3,1.6),150)
# ------------------------------------------------------------------ the questions
def plate(s,kinds=('raw',),L=3.6,dx=.34,k=1.5,**kw):
    """a few patties in front of him. They are half as big again as the others, so that they can be seen"""
    GR.kitchen(**{**dict(n=450),**kw}); GR.grill(L); n=len(kinds); P=[-dx*(n-1)/2+dx*i for i in range(n)]
    for i,(x,q) in enumerate(zip(P,kinds)):
        if q: GR.patty(Tr((x,-.06,GZ))@Rz(40*i),q,k)
        s.PT['p%d'%i]=(x,-.06,GZ+.03)
    return P
def q_(face='stern',lean=24,look=None,kinds=('raw',),at=(.05,GY),yaw=-2,lampx=0,**k):
    def f(s): plate(s,kinds,**k.get('pl',{})); lampx is not None and GR.lampover(lampx,-.02,1.78); C2(s,at,yaw,look or (0,-.06,GZ),face,lean=(lean,0),R=k.get('R') or W((at[0]-.42,.30,GZ+.03),(0,-1,-.1),(0,0,-1),12),L=k.get('L') or W((at[0]+.42,.30,GZ+.03),(0,-1,-.1),(0,0,-1),12)); [GR.smoke(c) for c in k.get('sm',())]
    return f
def alone(s): plate(s,('raw',)); GR.lampover(0,-.02,1.62)
def burns(s): plate(s,('burnt',)); GR.smoke(steam((0,0,GZ),5,2,.75,.07))
def cops(good):
    """the same man twice: once from the left and once from the right"""
    def f(s):
        plate(s,('raw',)); GR.lampover(0,-.02,1.78)
        if good: C2(s,(-.52,.72),28,(0,-.06,GZ),'half',lean=(20,0),R=W((-.16,.14,GZ+.12),(.3,-1,-.2),(0,0,1),8),L=REST); g=s.A['s'].grip('Right',0).translation; cube(tuple(g+V((.05,-.09,.03))),(.13,.13,.006),'PkPaper','cheese',rot=(0,0,20),bevel=0)
        else: C2(s,(.50,.74),-26,(0,-.06,GZ),'yell',lean=(28,0),R=W((.20,.16,GZ+.16),(-.3,-1,-.2),(0,0,-1),80),L=W((.86,.34,GZ+.03),(0,-1,-.1),(0,0,-1),12))
    return f
def apart(s):
    """two of them, kept apart, so that they cannot agree on a story"""
    plate(s,(),L=4.4); GR.patty(Tr((-.95,-.06,GZ)),'raw',1.6); GR.patty(Tr((.95,-.06,GZ)),'burnt',1.6); s.PT['p0']=(-.95,-.06,GZ); s.PT['p1']=(.95,-.06,GZ); BK.burgers([((.012*(j%2),-.06+.0*i,GZ+.115*j),Rz(90+17*j)) for j in range(7) for i in range(1)],1.35); GR.smoke(steam((.95,0,GZ),4,2,.7,.06)); C2(s,(-.50,GY),-22,(-.95,-.06,GZ),'stern',lean=(18,0),R=W((-.86,.24,GZ+.10),(-.2,-1,-.1),(0,0,-1),50,point=1),L=REST)
def allburnt(s):
    GR.kitchen(450); GR.grill(LG,1.06,at=(0,-3.4),yaw=90); GR.row(LG-.3,.92,75,6,at=(0,-3.4),yaw=90,kind='burnt'); C2(s,(.98,-6.4),-60,(.1,-8.6,1.2),'sad',R=HIP,L=HIP,lean=(6,0)); r=random.Random(5); GR.smoke([(r.uniform(-.35,.15)-.05*i,-4.6+.6*i,1.45+.55*(i%3)+r.uniform(0,.4),.17+.06*(i%3)) for i in range(11)],3); X2(s,(-2.3,1.6),150)
# ------------------------------------------------------------------ the customers
CC=.95
def counter(s,yaw=90): 
    GR.kitchen(450,rul=0,tal=0); GR.menu((0.2,GR.BY-.06,2.95),1.25); cube((CC,-.2,.50),(.62,6.,1.0),'PkPaper','cou',bevel=.01); cube((CC,-.2,1.03),(.80,6.1,.07),'PkK','cot',bevel=.01); cube((CC-.32,-.2,.10),(.03,6.,.20),'PkK','cof',bevel=0)
def crab22(q,at,yaw,f=.66,**k):
    """one of the family, small enough to go to the counter"""
    o=T.FAM[q]['s']; T.FAM[q]['s']=o*f
    try: return T.crab(q,at,yaw,**k)
    finally: T.FAM[q]['s']=o
def crabs(s,face={},only=None,look=(1.7,-.1,1.5),x=.0,**k):
    for q,(a,b,y) in dict(dad=((-.35,.35),44,0),mum=((-1.75,1.0),36,0),teen=((-1.95,-.25),40,0),kid=((-1.05,-.75),46,0)).items():
        if only is None or q in only: s.A[q]=crab22(q,(a[0]+x,a[1]),b,z=0,look=look,**{**dict(mouth=0,lid=.35),**face.get(q,{}),**k})
def order22(sf='calm',face={},R=None,L=None,bill=0,burger=0,sl=None,look=(1.7,-.1,1.5)):
    def f(s):
        counter(s); crabs(s,face,look=look); C2(s,(1.68,-.10),-88,sl or (-.3,-.3,1.25),sf,R=R or REST,L=L or REST)
        if burger: g=s.A['s'].grip('Right',0).translation; BK.burgers([(tuple(g+V((-.10,.0,.02))),Rz(90))],2.0)
        if bill: g=s.A['s'].grip('Left',0).translation; GR.ten(Tr(g+V((.02,-.06,-.10)))@Rz(-8)@Rx(74),.34)
    return f
GIVE=dict(R=W((CC+.08,.18,1.34),(-1,0,0),(0,0,1),14),L=W((CC+.08,-.42,1.34),(-1,0,0),(0,0,1),14))
def feast(s):
    """the best day they have ever had"""
    GR.kitchen(450,rul=0,tal=0); GR.menu((0,GR.BY-.06,3.25),1.25); GR.booth((0,0)); r=random.Random(2); P=[]
    for i,(x,y,n) in enumerate(((-.62,.05,5),(-.38,-.14,7),(-.12,.10,9),(.14,-.12,6),(.40,.08,8),(.64,-.10,4))): P+=[((x+r.uniform(-.01,.01),y+r.uniform(-.01,.01),.75+.098*j),Rz(r.uniform(0,360))) for j in range(n)]
    BK.burgers(P,1.2); [setattr(GR.ten(Tr((r.uniform(-1.6,1.6),r.uniform(-1.2,-.55),.01+.004*i))@Rz(r.uniform(0,360)),.34),'name','ubill%d'%i) for i in range(26)]
    up=lambda q,o:dict(l=dict(q=(.62,-.25,1.15+q),d=(.3,-.2,1),open=o),r=dict(q=(-.62,-.25,1.15+q),d=(-.3,-.2,1),open=o))
    for k,at,yaw in(('dad',(.62,1.15),-8),('mum',(-.75,1.15),8),('teen',(1.50,.05),-34),('kid',(-1.42,-.15),30)): s.A[k]=crab22(k,at,yaw,z=0,mouth=.9,lid=.15,f=.80,look=(at[0]*.2,-4,1.6),**up(0,.8))
    [setattr(GR.ten(Tr((x,y,z))@Rz(a)@Rx(b),.34),'name','ubillf%d'%i) for i,(x,y,z,a,b) in enumerate(((-1.9,-.2,1.9,20,60),(-.9,.2,2.5,-30,40),(.1,.3,2.7,10,70),(1.2,.0,2.45,50,50),(2.0,-.3,1.9,-20,65),(-1.5,.2,2.9,70,30),(1.8,.3,3.0,15,75),(.6,-.3,2.25,-50,55)))]
def tired(s): q_('sad',6,(0,-4,1.3),('raw','raw','raw'),lampx=None)(s)
# ------------------------------------------------------------------ closing time
def arrive(sf='sad',wf='talk',sl=None,wl=None,wR=None,wL=None,sR=None,sL=None,kinds=('raw','raw'),lean=8,sat=(.52,GY),wat=(-.52,GY),extra=None,syaw=-38,wyaw=38,n=450,lampx=None):
    """both behind the grill, she on the left"""
    def f(s):
        plate(s,kinds,n=n); lampx is not None and GR.lampover(lampx,-.02,1.78); k=dict(R=wR,L=wL) if wR or wL else {}; W_(s,wat,wyaw,wl or (.5,.3,1.5),wf,**k); C2(s,sat,syaw,sl or (-.5,.3,1.5),sf,lean=(lean,0),R=sR or W((sat[0]-.32,.30,GZ+.03),(0,-1,-.1),(0,0,-1),12),L=sL or W((sat[0]+.36,.30,GZ+.03),(0,-1,-.1),(0,0,-1),12))
        if extra: extra(s)
    return f
def indoor(s):
    """she comes in"""
    GR.kitchen(450,rul=0); GR.grill(4.2,at=(1.7,1.3)); GR.row(3.9,.8,22,5,at=(1.7,1.3),kind='burnt'); W_(s,(-1.05,-.5),62,(1,.9,1.5),'talk'); C2(s,(1.30,2.20),-26,(-1,-.5,1.5),'sad',lean=(8,0)); X2(s,(-2.6,2.3),170)
GV=H((.10,.46,.02),(.1,1,.2),(0,0,1),50)
def gift(sf='calm',wf='talk',**k):
    def e(s): g=s.A['w'].grip('Right',0).translation; GR.spatula(tuple(g),tuple(g+V((.16,-.05,.44))),up=(.3,-1,0))
    return arrive(sf,wf,wR=GV,wL=REST,sl=(-.18,.3,1.55),extra=e,**k)
def holdsit(sf='squint'):
    def e(s): g=s.A['s'].grip('Right',0).translation; GR.spatula(tuple(g),tuple(g+V((-.10,-.05,.44))),up=(-.3,-1,0))
    return arrive(sf,'half',sR=H((.10,.40,.02),(.1,.5,1),(0,-1,0),60),sl=(.3,.0,1.75),extra=e)
def under22(k): [setattr(o,'matrix_world',Tr((0,-.06,GZ+.022))@Ry(-7)@Matrix.Scale(k,4)) for o in bpy.data.objects if o.name.startswith('patty')]
def slide(s): plate(s,('raw',),k=1.9); under22(1.9); s.PT['c']=(0,-.06,GZ+.03); GR.spatula((.66,.10,GZ+.12),(.03,-.07,GZ+.004),1.3); q=C2(s,(.72,GY),-28,(0,-.06,GZ),'half',lean=(22,0),R=W((.66,.10,GZ+.12),(-.9,-.3,-.15),(0,0,-1),66),L=REST)
def gentle(s):
    plate(s,('raw',),k=1.7); under22(1.7); C2(s,(.30,GY-.04),-14,(0,-.06,GZ),'half',lean=(34,0),R=W((.36,.10,GZ+.11),(-.8,-.5,-.3),(0,0,-1),66),L=W((.72,.28,GZ+.03),(0,-1,-.1),(0,0,-1),12)); spat(s,(.03,-.07,GZ+.004),k=1.2)
# ------------------------------------------------------------------ it flips
def air(s,P,k=1.5,seed=4):
    """(x, y, z, kind, tilt) patties in the air"""
    r=random.Random(seed)
    for x,y,z,q,t in P: GR.patty(Tr((x,y,z))@Rz(r.uniform(0,360))@Rx(t)@Ry(r.uniform(-25,25)),q,k)
SW=dict(R=W((.18,.02,GZ+.52),(-.7,-.5,.5),(0,0,-1),66))
def flip1(s):
    """the first one that ever did"""
    up=(-.15,-.1,2.55); plate(s,(None,'raw',None,'raw'),dx=.50,n=450); W_(s,(-.72,GY),20,up,'wide'); C2(s,(.52,GY),-16,up,'wide',R=SW['R'],L=REST); spat(s,(-.16,-.14,GZ+.72),k=1.2); GR.patty(Tr((-.10,-.10,2.42))@Rz(20)@Rx(62)@Ry(12),'done',4.0); s.PT.update(p=(-.10,-.10,2.42),p0=(-.12,-.1,GZ+.75))
def flop(s): plate(s,('done',),n=450,k=1.9); s.PT['c']=(0,-.06,GZ+.03); GR.spatula((.66,.16,GZ+.24),(.12,-.05,GZ+.05),1.3)
def board(n):
    def f(s): cube((0,1,1),(40,.2,30),'HsPapA','bwall',bevel=0); [rods([((-9,.89,z),(9,.89,z),.006)],'PkG','ktl',4) for z in np.arange(-4,6,.3)]; GR.tally(n,(0,.8,1),2.); s.PT['c']=(0,.8,1)
    return f
def hetalks(s): arrive('wide','happy',sl=(0,-.06,GZ+.1),wl=(.4,.2,1.5),kinds=('done','raw','raw'),sR=H((.24,.34,.0),(.1,.5,1),(0,-1,0),60),n=449,extra=lambda s:spat(s,tuple(s.A['s'].grip('Right',0).translation+V((-.05,-.1,.42))),up=(0,-1,0)))(s)
def again(i):
    """one at a time, and politely"""
    def f(s):
        x=(-.55,.0,.55)[i]; plate(s,tuple('done' if j<i else None if j==i else 'raw' for j in range(3)),dx=.55,n=448-i,k=1.6); C2(s,(x+.36,GY),-14,(x,-.06,1.35),('half','calm','half')[i],lean=(10,0),R=W((x+.26,.10,GZ+.32),(-.8,-.5,.3),(0,0,-1),66),L=REST); spat(s,(x-.04,-.10,GZ+.34),k=1.2); GR.patty(Tr((x-.05,-.10,GZ+.62+.05*i))@Rz(30)@Rx((60,118,-60)[i]),('raw','done','done')[i],1.9); s.PT.update(p=(x-.05,-.10,GZ+.62),p0=(x-.04,-.10,GZ+.36))
    return f
def forty(s):
    r=random.Random(8); plate(s,(),n=400,L=4.6); GR.row(4.3,.8,24,4,kind=lambda i,j:'done' if i<9 else 'raw' if i>15 else None,k=1.1); W_(s,(-.95,GY),12,(0,-.3,2.6),'happy',R=CHEER,L=CHEER); C2(s,(.35,GY),-8,(-.1,-.3,2.5),'half',R=W((.05,.0,GZ+.62),(-.6,-.5,.6),(0,0,-1),66),L=H((.34,.16,.30),(.1,.2,1),(0,1,.1),10)); spat(s,(-.28,-.20,GZ+.85),k=1.2); air(s,[((i%8-3.5)*.42+r.uniform(-.1,.1),-.25+r.uniform(-.25,.35),2.2+.36*(i//8)+r.uniform(-.1,.1),r.choice(('raw','done')),r.uniform(0,180)) for i in range(40)],1.6)
def sky200(s):
    """we look down through all of them at the two of them"""
    r=random.Random(11); GR.kitchen(200,hood=0); GR.grill(5.); W_(s,(-.55,GY),10,(0,-.6,5),'happy',R=CHEER,L=CHEER); C2(s,(.55,GY),-10,(0,-.6,5),'half',R=H((.24,.36,.40),(.1,.5,1),(0,-1,0),60),L=CHEER); spat(s,tuple(s.A['s'].grip('Right',0).translation+V((-.1,-.12,.42))),up=(0,-1,0),k=1.2); P=[]
    while len(P)<200:
        z=1.9+2.9*r.random(); a=r.uniform(-1,1); b=r.uniform(-1,1); w=.62*(5.9-z)+.1; x,y=a*w*.85,-.9*(5.6-z)*0-.10+b*w*1.05-.12*(z-1)
        if abs(x)<.95*(1-(z-1.9)/3.2) and .25<y+.2*(z-2)<1.5 and z<3.6: continue
        if all((x-p[0])**2+(y-p[1])**2+(z-p[2])**2>.055 for p in P): P.append((x,y,z,r.choice(('raw','done')),r.uniform(0,180)))
    air(s,P,1.45)
def lastone(s): arrive('calm','calm',sl=(0,-.06,GZ),wl=(0,-.06,GZ),kinds=('burnt',),sR=W((.30,.16,GZ+.20),(-.8,-.5,-.1),(0,0,-1),66),n=1,sat=(.48,GY),syaw=-22,wyaw=22,lean=14,extra=lambda s:spat(s,(.10,-.06,GZ+.05),k=1.2))(s)
def itsyou(sf='sad'): return q_(sf,30,(0,-.06,GZ),('burnt',),pl=dict(n=1),at=(.16,GY),yaw=-8,lampx=None)
def lastflip(s): cube((0,3,2),(40,.2,20),'PkK','dark',bevel=0); GR.patty(Tr((0,0,2.0))@Rz(10)@Rx(66)@Ry(10),'done',3.); s.PT['p']=(0,0,2.)
def lastflip2(s): lastone_=plate(s,(),n=1); up=(-.1,-.1,2.3); W_(s,(-.70,GY),18,up,'calm'); C2(s,(.56,GY),-16,up,'half',R=W((.20,.04,GZ+.50),(-.7,-.5,.5),(0,0,-1),66),L=REST); spat(s,(-.14,-.12,GZ+.70),k=1.2); GR.patty(Tr((-.08,-.10,2.30))@Rz(20)@Rx(68)@Ry(12),'burnt',4.0); s.PT.update(p=(-.08,-.10,2.30),p0=(-.12,-.1,GZ+.75))
def nothingowed(s):
    GR.kitchen(0,rul=0); GR.grill(4.6,at=(.9,1.35)); GR.row(4.3,.8,24,5,at=(.9,1.35),kind='done'); X2(s,(-2.3,2.4),165); W_(s,(-1.12,.05),48,(.7,-.2,1.6),'calm'); C2(s,(-.18,.15),34,(.8,-.2,1.6),'calm'); BR(s,(.86,-.10),-62,(-.2,.0,1.5),'talk',R=H((.06,.42,.0),(-.1,1,.1),(0,0,1),14)); g=s.A['b'].grip('Right',0).translation; cube(tuple(g+V((-.06,-.03,.06))),(.20,.006,.26),'PkPaper','rece',rot=(-20,0,-40),bevel=0)
# ------------------------------------------------------------------ the drive-through
WX,WY=.55,1.2
def ding(s):
    """a light at the window: orange would be, if this book had it"""
    plate(s,('done',),n=0,rul=0); W_(s,(-.55,GY),40,(3,-.2,1.5),'wide'); C2(s,(.40,GY),60,(3,-.2,1.5),'squint')
def FIN2(s,pose='talk',at=(-.62,-.15),yaw=90,wind=(-.2,0,1.),size=.40,**k): return fin(s,pose,at,yaw,wind=wind,size=size,k=1.28,**k)
def window_(pose='drive',sf='calm',wf=None,sl=None,**k):
    def f(s):
        GR.window22(); FIN2(s,pose); C2(s,(WX+.10,WY+.42),-20,sl or (-.5,-.2,1.25),sf,lean=(16,0),R=W((WX-.24,WY-.14,1.13),(0,-1,0),(0,0,-1),10),L=W((WX+.46,WY-.14,1.13),(0,-1,0),(0,0,-1),10))
        if wf: W_(s,(WX-.52,WY+.70),16,(-.5,-.3,1.3),wf)
    return f
def cardgone(sf='calm',wf='talk',c=1):
    """the card is on fire, like the man who gave it"""
    def f(s):
        GR.window22(); W_(s,(WX-.46,WY+.46),30,(WX+.2,WY-.2,1.45),wf); C2(s,(WX+.34,WY+.44),-26,(WX-.1,WY-.3,1.4) if c else (WX-.4,WY+.3,1.5),sf,lean=(6,0),R=W((WX-.02,WY-.16,1.30),(-.3,-.6,.6),(0,-1,0),44),L=W((WX+.66,WY-.06,1.13),(0,-1,0),(0,0,-1),10)); g=s.A['s'].grip('Right',0).translation
        cube(tuple(g+V((-.03,-.05,.09))),(.17,.005,.10 if c else .05),'PkPaper','card',rot=(0,8,0),bevel=0); s.fires=[(g+V((-.04,-.09,.15)),.13,(0,0,.6),5,3)] if c else []; s.PT['card']=tuple(g+V((-.03,-.05,.09)))
    return f
# ------------------------------------------------------------------ nothing
def walkout(s): GR.place(night=0); W_(s,(-.62,-1.5),8,(.4,-6,1.5),'calm'); S_(s,(.42,-1.4),-8,(-.4,-6,1.5),'calm')
def nothing(s):
    """the two of them on the kerb, with nothing"""
    GR.place(); M=Tr((-.1,-.55,0)); cube((-.1,-.35,.20),(2.1,.50,.40),'PkPaper','bench',bevel=.01); [cube((x,-.35,.20),(.03,.52,.41),'PkK','bench2',bevel=0) for x in(-.8,-.1,.6)]
    s.sit('w','salandra',M,-.48,y=.14,z=.52,feet=((.07,-.34,.03),(.07,-.34,.03)),look=(.6,-2.2,1.2),face=E('happy'),R=H((.08,.26,-.34),(-.5,.7,0),(0,0,-1),20),L=H((.08,.26,-.34),(-.5,.7,0),(0,0,-1),20)); s.sit('s','shrimp',M,.48,y=.14,z=.52,feet=((.12,-.36,.03),(.12,-.36,.03)),look=(-.6,-2.2,1.2),face=E('half'),R=H((.14,.26,-.32),(-.3,.9,0),(0,0,-1),20),L=H((.14,.26,-.32),(-.3,.9,0),(0,0,-1),20))
# ------------------------------------------------------------------ the cover
def cover(s): up=(-.28,-.5,2.3); C2(s,(0,0),-6,up,'stern',R=H((.34,.34,.20),(-.1,.5,1),(0,-1,0),60),L=HIP); spat(s,tuple(s.A['s'].grip('Right',0).translation+V((-.06,-.12,.44))),up=(0,-1,0),k=1.3); GR.patty(Tr((-.50,-.25,2.28))@Rz(20)@Rx(62)@Ry(14),'done',3.6)
