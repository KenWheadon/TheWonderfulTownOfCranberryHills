"""TUNNEL VISION, chapter 15: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. Shrimp Detective is on the left and whoever he talks to, or whoever he misses, is on the right. Seen from the tunnel he looks out of one window at us, and the crime is in the next window, behind his back."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z,subway as W
from scenes import *
from mathutils import Vector as V
PRINT=DRAFT2=True
P={}
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0,M=None):
    """round the face of s, w or o. az, el in degrees, from the way that person faces; up: above the mouth; side: moves the aim across the picture"""
    def fn(bpy,R):
        a=R.A[who]; c=V(a.mouth(0)); T_=a.world(0).to_3x3(); Zv=V((0,0,1)); c=c+Zv*up; yaw=math.radians(a.d['yaw']+az); e=math.radians(el); d=V((math.sin(yaw)*math.cos(e),-math.cos(yaw)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Quaternion
    o=R.sc.camera; q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def half(bpy,R): [f(R) for f in getattr(R.S,'half',())]; R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R): R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def fire(bpy,R):
    import subway as T; bpy.context.view_layer.update(); [T.flames(R,at,size,wind,seed,n=n) for at,size,wind,n,seed in getattr(R.S,'fires',())]
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    P[id]=dict(s='X',t=0.,set={**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fire,fn) if f]),**k); return id
PAGES=[]
FULL=(-.095,-.07,1.095,1.09); W_,H_=PW-2*MG,PH-2*MG-FOOT
def page(name,*rows,bg='white',edge=''):
    """rows of (y of the lower edge at the left, the same at the right, [panel ids], [(x at the top, x at the bottom) of each upright gutter]). Shares of the safe area. edge: sides (l t r b) that run off the paper"""
    x0,x1=FULL[0] if 'l' in edge else 0,FULL[2] if 'r' in edge else 1; o=[]; tl=tr=FULL[1] if 't' in edge else 0
    for n,(bl,br,ids,cuts) in enumerate(rows):
        if n==len(rows)-1 and 'b' in edge: bl=br=FULL[3]
        U=lambda x:(x,tl+(tr-tl)*x); B=lambda x:(x,bl+(br-bl)*x); C=[(x0,x0),*cuts,(x1,x1)]
        for i,id in enumerate(ids): (a,b),(c,d)=C[i],C[i+1]; o.append((id,inset([(MG+x*W_,MG+y*H_) for x,y in(U(a),U(c),B(d),B(b))])))
        tl,tr=bl,br
    PAGES.append(dict(name=name,rows=o,bg=bg,bleed='b' in edge))
def inset(q,g=GT/2):
    n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
def full(name,id,**k): page(name,(1,1,[id],[]),edge='tlrb',**k)
def two(name,a,b,y=.5,d=.03,**k): page(name,(y+d,y-d,[a],[]),(1,1,[b],[]),**k)
def three(name,a,b,c,y=(.33,.66),d=.03,**k): page(name,(y[0]+d,y[0]-d,[a],[]),(y[1]-d,y[1]+d,[b],[]),(1,1,[c],[]),**k)

# ------------------------------------------------------------------ cover, and the street in front of the office
C=0.62
full('00',p('0a',inside(dict(poles=(-.05,),ads=0,seats=1),dict(at=(-.42,-.25),yaw=35,look=(1.2,-3.,1.2),f='fear',aim=(1.1,-3.0,1.45),L=wh((-.10,-.12,1.62),(.6,.4,.2),(.5,-.6,0),78))),(.22,-1.62,1.72),(-.20,.1,1.36),34,roll=5))
NOL=('leafframe','leafglass')
UP=H((.13,.32,.30),(0,.1,1),(-1,0,0),62)
two('01',p('1a',outside(dict(at=(-.35,1.75),yaw=42,look=(2.4,5.4,1.4),f='stern',R=HIP,L=REST,tail=False),shut=1),(1.25,-3.6,1.45),(1.30,3.6,2.30),29,roll=-3,hide=NOL),p('1b',outside(dict(at=(-.35,1.75),yaw=42,look=(2.4,-1.0,1.4),f='squint',R=UP,L=REST,gun=1,tail=False),shut=1),cam=cu('s',2,0,.86,40,up=.03,side=.06,roll=4),hide=NOL),y=.52)
ARC=[(2.4,5.3),(2.75,4.6),(3.25,3.9),(3.35,3.2),(3.05,2.5),(2.55,1.9)]
two('02',p('2a',outside(dict(at=(.55,.75),yaw=120,aim=(3.1,2.7,1.05),look=(3.1,2.9,1.2),f='shout',tail=False),(lambda S:W.tracks(ARC[:4]),fin('shout',(3.25,2.85),-14,.14,wind=(.2,.6,.3),tilt=(0,7),size=.36))),(1.75,-2.1,1.15),(2.15,3.2,1.42),27,roll=5),p('2b',outside(dict(at=(-.75,1.35),yaw=90,aim=(2.4,1.35,1.22),look=(2.4,1.35,.6),f='stern',tail=False),(lambda S:W.tracks(ARC),fin('fall',(2.4,1.50),0,-.50,tilt=(58,0),k=KS,wind=(0,.5,.5),size=.36),)),(.80,-3.0,1.75),(.92,1.45,.90),32,roll=-4),y=.50)
RIM=lambda x:wh((HOLE[0]+x,HOLE[1]+.56,.07),(0,-1,-.35),(0,0,-1),12)
full('03',p('3a',outside(dict(at=(2.4,2.42),z=-.86,yaw=0,look=(2.4,1.0,-1.4),f='stern',R=RIM(-.40),L=RIM(.40),lean=(62,0),tail=False),roof=1),(2.4,.98,-1.0),(2.4,1.55,.40),22,roll=3))
# ------------------------------------------------------------------ down the ladder, through the gate, along the platform
LAD=dict(at=(W.LX,2.12),z=1.35,yaw=180,look=(W.LX+3.4,-1.,1.3),f='squint',R=wh((W.LX-.12,2.42,2.93),(.3,.3,.9),(0,1,0),70),L=wh((W.LX+.12,2.42,2.62),(-.3,.3,.9),(0,1,0),70),tail=False)
PASS=lambda *q:tuple(walk(k,w,at,yaw,look,'calm',clip='09_01',t0=t) for k,w,at,yaw,look,t in q)
two('04',p('4a',hall(dict(LAD,look=(W.LX+2.,-1.5,-.4))),(-3.55,-.75,2.75),(W.LX+.02,2.2,2.72),30,roll=-6),p('4b',hall(dict(at=(-4.15,.10),yaw=80,look=(1.,.2,1.3),f='squint',tail=False,R=REST,L=REST),PASS(('g','pig',(-2.35,-.45),88,(3,.4,1.4),.62),('w','bread',(-.95,-.75),90,(4,0,1.4),.95),('l','librarian',(.55,-.40),90,(6,0,1.4),.62))),(-1.4,-6.6,1.55),(-1.4,2.0,1.72),30,roll=2),y=.50)
SCAN=dict(at=(-1.75,-.05),yaw=88,look=(0,0,.95),f='squint',tail=False,R=REST,L=REST)
three('05',p('5a',hall(dict(SCAN)),(-3.35,-2.35,1.62),(-.35,.30,.92),29,roll=-3),p('5b',hall(dict(SCAN,at=(-1.75,-.1),look=(.3,0,1.3),f='talk'),PASS(('w','bread',(.12,.02),90,(4,0,1.4),.95)),signs=(['COSTS ONE COIN','TO ENTER'],None)),(-.35,-4.4,1.35),(-.35,1.0,1.85),30,roll=3),p('5c',hall(dict(at=(.55,.02),yaw=90,look=(4,-.6,1.4),f='calm',tail=False,clip='09_01',t0=.95),(),signs=(None,['NOT PAYING','IS A CRIME'])),(2.35,-4.6,1.35),(2.35,1.0,1.75),28,roll=-3),y=(.31,.655))
SHO=dict(R=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14),L=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14))
KEYL=lambda S:S.lamp((7.3,-4.8,2.3),(6.4,-2.,1.35),70,1.2)
def crowd(*P): return tuple(walk(k,w,at,yaw,look,'calm') for k,w,at,yaw,look in P)
QUIET=crowd(('g','pig',(.9,-6.1),-80,(-6,-4.6,1.5)),('w','bread',(1.7,-4.6),-65,(-6,-4.6,1.5)),('l','librarian',(2.9,-2.7),-55,(-6,-4.6,1.4)),('c','cyclops',(4.6,-3.9),-70,(-6,-4.6,1.6)),('n','granny',(-.9,-5.6),-60,(-6,-4.6,1.3)))
full('06',p('6a',station(dict(sign_=None,x0=-12),dict(at=(-4.35,-4.55),yaw=78,look=(4,-3.,1.4),f='stern',tail=False,R=HIP,L=REST),QUIET),(-5.75,-5.35,2.02),(3.6,-1.95,1.38),25,roll=-3))
two('07',p('7a',station(dict(sign_=None),dict(at=(4.9,-3.0),yaw=66,look=(9,0,1.2),f='stern',tail=False,R=HIP,L=REST)),(3.35,-4.9,1.72),(7.75,-.75,1.50),29,roll=3),p('7b',station(dict(sign_=None),dict(at=(6.35,-1.95),yaw=70,look=(11,.2,.9),f='shout',tail=False,lean=(16,0),**SHO)),(5.0,-4.0,1.45),(7.55,-.9,1.42),31,roll=-4),y=.50)
two('08',p('8a',station(dict(sign_=None)),(7.0,-.15,1.05),(9.6,0,1.0),30,roll=-3),p('8b',station(dict(sign_=None),dict(at=(6.35,-1.95),yaw=40,look=(8,-6,1.5),f='calm'),(KEYL,)),cam=cu('s',10,0,.72,42,up=.05,roll=-4)),y=.42)
BLOW=dict(R=H((.34,.10,.44),(-.7,.2,.6),(0,-1,0),10),L=H((.40,.05,-.1),(.8,.1,.1),(0,0,-1),10))
three('09',p('9a',station(dict(mouth=0,sign_=None),dict(at=(-1.55,-2.5),yaw=60,look=(2,-1.4,1.3),f='shock',tail=False,lean=(-12,0),**BLOW),train=dict(x0=-22,x1=9)),(-.4,-6.6,1.05),(-.05,-1.5,1.55),28,roll=-6),p('9b',station(dict(mouth=0,sign_=None),dict(at=(1.45,-2.55),yaw=150,look=(2.2,0,.9),f='calm',tail=False),(cyc(3.6),),train=dict(x0=-9,x1=9,open_=(2.2,))),(.95,-6.0,1.55),(2.05,-1.4,1.22),31,roll=3),p('9c',station(dict(mouth=0,sign_=None),dict(at=(1.35,-2.45),yaw=140,tail=False,look=(2.1,-1.5,0),aim=(2.15,-1.55,0),f='stern',lean=(14,0)),train=dict(x0=-9,x1=9,open_=(2.2,),poles=())),(3.9,-4.7,1.85),(1.75,-2.0,.78),31,roll=-4),y=(.33,.66))
# ------------------------------------------------------------------ in the train. He looks out, and it happens behind him
full('10',p('10a',inside(dict(poles=(2.25,-.9,-4.),x0=-9,near=1),dict(at=(2.42,-.50),yaw=150,look=(-1,.9,1.3),f='fear',tail=False,R=wh((2.32,-.22,1.18),(-.6,.6,0),(-.3,.9,0),78),L=wh((2.22,-.24,1.42),(.5,.7,0),(.6,.6,0),78)),(pig(-4.2),breadman(-3.3),lib(-.55),cyc(.75),gran(1.95))),(4.75,-.25,1.52),(.6,.10,1.08),27,roll=3))
FACEW=dict(at=(-.74,HW-.66),yaw=180,look=(-.74,9,1.0),lean=(20,0),tail=False,R=wh((-.50,HW-.10,1.38),(0,.35,1),(0,1,0),4),L=wh((-.98,HW-.10,1.38),(0,.35,1),(0,1,0),4))
two('11',p('11a',inside(dict(poles=()),dict(FACEW),(cyc(),breadman(1.95))),(-.75,-2.1,1.55),(-.05,1.3,1.30),30,roll=-3),p('11b',tun(dict(poles=()),atglass(-.74,f='squint',look=(-.5,-9,1.1)),()),(-.60,-2.55,1.44),(-.66,-1.4,1.38),32,roll=4),y=.52)
OUT=lambda f='squint',look=(-.9,-12,1.5),**k:atglass(-.74,f,look,**k)
PAGE=dict(at=(-.05,-3.35,1.38),look=(.02,0,1.17),lens=33)      # a full page is the window itself: he has his hands on it, and behind him is the whole train
def wide(S): W.quad([(-9,-6,0),(9,-6,0),(9,-1.4,0),(-9,-1.4,0)],'SbFl','cfloor'); W.quad([(-9,-6,2.35),(9,-6,2.35),(9,-1.4,2.35),(-9,-1.4,2.35)],'SbCeil','cceil')
AT=lambda x,f='squint',look=None,**k:dict(at=(x,-1.42),yaw=0,look=look or (x-.2,-9,1.3),f=f,lean=(7,0),tail=False,R=wh((x-.30,-1.86,1.42),(0,-.30,1),(0,-1,0),4),L=wh((x+.30,-1.86,1.42),(0,-.30,1),(0,-1,0),4),**k)
full('12',p('12a',inside(dict(poles=()),AT(-.58),(wide,burglars(.90,.10,yaw=80,wave=1,z=0,sz=1.85,up=.10),lib(-1.5))),**PAGE,roll=-3))
def spit(who,P,k=.9): return lambda S:meat([V(S.A[who].mouth(0))+V(q) for q in P],k)(S)
TURN=dict(at=(-.95,.35),yaw=70,look=(.6,.75,1.38),tail=False)
LITTER=[(.2,.05,.012),(.75,-.25,.012),(-.25,-.35,.012),(1.05,.0,.012),(.45,-.55,.012)]
def floor_(P=LITTER,k=1.7): return lambda S:[W.pastrami(Tr(q)@Rz(57*i),k,i+1) for i,q in enumerate(P)]
NEAR=dict(at=(-.22,.42),yaw=62,tail=False)
SPLAT=lambda n=9:(spit('c',((-.10,-.10,-.04),(-.22,-.14,.03),(-.33,-.20,-.08),(-.46,-.16,.02),(-.40,-.26,-.20),(-.58,-.22,-.14),(-.24,-.28,-.20),(-.16,-.24,-.32),(-.52,-.30,-.30))[:n],1.35),specks('c'))
two('13',p('13a',inside(dict(poles=()),dict(NEAR,at=(-.36,.40),look=(.6,.75,1.40),f='squint',lean=(-8,0)),(cyc(f=dict(gape=.7),look=(-.5,.2,1.5)),lambda S:meat([(-.19,.27,1.22),(-.13,.33,1.02),(-.21,.22,.86)],1.4)(S))+SPLAT()),(.12,-1.75,1.42),(.16,.55,1.32),33,roll=3),p('13b',inside(dict(poles=()),dict(at=(-.60,.10),yaw=48,look=(.6,.75,1.38),tail=False,f='stern',who='nocoat',R=dict(H((.0,.30,.23),(-.05,.05,1),(-.3,1,0),62),point=1),L=H((.40,.26,.16),(.4,.9,.3),(0,0,-1),62)),(cyc(1.05,look=(-.6,.1,1.4)),lambda S:emptycoat(Tr(S.A['s'].grip('Left',0).translation+V((.02,-.05,-.02)))@Rz(8),5)(S))),(.10,-2.55,1.36),(.12,.4,1.20),30,roll=-4),y=.50)
LEFT=(emptycoat(Tr((-.14,.62,1.80))@Rz(6),5,.40),)      # he leaves it on the rail. He has a bunch of them
three('14',p('14a',inside(dict(poles=()),dict(TURN,f='stern',R=REST,L=REST),(cyc(f=dict(gape=.5),look=(-.9,.3,1.4)),spit('c',((-.08,-.12,-.04),(-.20,-.20,.0),(-.30,-.16,-.12)),1.2),*LEFT)),(-.10,-2.9,1.50),(-.10,.5,1.36),31,roll=3),p('14b',inside(dict(poles=()),dict(TURN,f='talk',R=H((.16,.42,.10),(-.1,.7,.6),(-1,.2,0),30)),(cyc(look=(-.9,.3,1.4)),lambda S:meat([S.A['s'].grip('Right',0).translation+V((.02,-.03,.09))],1.9)(S),*LEFT)),(-.02,-1.65,1.52),(-.20,.5,1.42),32,roll=-4),p('14c',inside(dict(poles=()),dict(TURN,f='squint',look=(.9,1.2,1.4))),cam=cu('s',-4,0,.86,42,up=.06,roll=4)),y=(.33,.70))
full('15',p('15a',inside(dict(poles=()),AT(-.68,'fear',(-.6,-9,1.2)),(wide,game(.30,.02,lick=0))),**{**PAGE,'at':(.10,-3.5,1.50),'look':(.20,0,1.14)},roll=3))
two('16',p('16a',inside(dict(poles=(),seats=0),None,(game(.0,-.05),)),(-.15,-2.35,1.62),(.30,.2,1.16),29,roll=-4),p('16b',inside(dict(poles=()),dict(FACEW),(walk('g','pig',(.55,-.10),-12,(.2,-4,1.5),dict(gape=.6,shock=1.),R=H((.10,.24,.06),(-.6,.2,.5),(0,-1,0),14),L=H((.10,.24,.0),(-.6,.2,.5),(0,-1,0),14)),walk('d','deal',(1.75,.05),82,(4,0,1.4),dict(smile=1.),clip='09_01',t0=.62,R=H((.10,.42,.18),(0,.6,.8),(-1,0,0),30)),walk('k','small',(2.55,-.15),62,(5,-2,1.4),dict(smile=1.),clip='09_01',t0=.95),lambda S:W.wallet(Tr(S.A['d'].grip('Right',0).translation+V((0,-.02,.10)))@Rz(0),1.1))),(1.0,-3.35,1.45),(1.02,.3,1.20),27,roll=3),y=.55)
two('17',p('17a',inside(dict(poles=()),dict(TURN,f='stern',look=(.8,.0,1.5),R=dict(H((.0,.30,.23),(-.05,.05,1),(-.3,1,0),62),point=1)),(walk('g','pig',(.42,.10),-60,(-.9,.3,1.5),dict(aa=.5,shock=.6),R=H((.14,.40,-.06),(-.1,.9,.3),(0,0,1),12),L=H((.14,.40,-.06),(-.1,.9,.3),(0,0,1),12)),)),(-.25,-2.35,1.50),(-.25,.3,1.30),31,roll=-3),p('17b',inside(dict(poles=()),dict(TURN,f='stern')),cam=cu('s',14,0,.66,42,up=.05,roll=4)),y=.52)
def loot(k,name,off,kk=1.): return lambda S:loose(S,tuple((S.A[k].grip('Right',0).translation+S.A[k].grip('Left',0).translation)/2+V(off)),name,kk)
HUG=dict(R=H((.16,.34,-.18),(-.2,1,.1),(0,0,1),14),L=H((.16,.34,-.18),(-.2,1,.1),(0,0,1),14))
full('18',p('18a',inside(dict(poles=()),AT(-.20,'tired',(-1.4,-9,2.1)),(wide,snail(1.05,.10,yaw=8,z=0),walk('b0','burglar0',(-1.02,.15),-18,(-1.4,-4,1.4),'smile',**HUG),loot('b0','toilet',(-.03,-.14,-.42),.95),walk('b1','burglar2',(-1.72,.35),20,(-1.,-4,1.4),'smile',**HUG),loot('b1','lamp',(-.05,-.12,-.36),1.0),lambda S:S.stand('q','big',(.42,.75),50,look=(4,-2,1.4),R=REST,L=REST,face=dict(croak=1.)))),**{**PAGE,'at':(.0,-4.0,1.62),'look':(-.02,0,1.08)},roll=-4))
# ------------------------------------------------------------------ the man in the window
RX=-.74; NOS=dict(poles=(),ads=0,hole=4)
RS=dict(at=(RX,HW-.62),yaw=180,look=(RX,HW+.6,1.42),tail=False)
two('19',p('19a',tun(dict(poles=()),dict(OUT(dict(shock=1.6,aa=.35),(-.74,-3,1.42)))),cam=cu('s',4,0,.60,40,up=.07,roll=4)),p('19b',inside(NOS,dict(RS,f='squint'),(cyc(1.0),),refl=1),(.15,-.75,1.58),(-.62,1.10,1.36),33,roll=-3,rim=('r',)),y=.50)
two('20',p('20a',inside(NOS,dict(RS,f='squint',at=(RX,HW-.55)),refl=1,x=()),cam=cu('r',4,0,.62,42,up=.07,roll=3),set=dict(amb=1.2),rim=('r',)),p('20b',inside(NOS,dict(RS,at=(RX,HW-.62),f='stern'),refl=1),(-.08,-.15,1.50),(-.70,1.40,1.72),42,roll=-4,rim=('r',)),y=.54)
DU=dict(at=(RX,HW-.80),yaw=180,look=(RX,HW+.6,1.42),tail=False,aim=(RX,HW+.6,1.44),f='stern',ext=.40)
three('21',p('21a',inside(NOS,DU,(cyc(1.0),),refl=1),(.35,-.80,1.54),(-.72,1.05,1.32),32,roll=-4,rim=('r',)),p('21b',inside(NOS,DU,refl=1),(RX+.44,.52,1.62),(RX+.02,2.2,1.34),24,roll=-5,rim=('r',)),p('21c',inside(NOS,dict(DU,f='squint'),refl=1),cam=cu('s',-52,2,.72,42,up=.05,roll=4)),y=(.38,.70))
DUCK=lambda k,w,x,**q:walk(k,w,(x,.55),0,(x,-4,.7),dict(shock=1.,gape=.4),lean=(24,0),R=H((.16,.14,.44),(-.5,.0,1),(0,-1,0),10),L=H((.16,.14,.44),(-.5,.0,1),(0,-1,0),10),**q)
full('22',p('22a',inside(dict(poles=()),dict(at=(-.20,-1.15),yaw=6,look=(.1,-4,1.4),f='tight',aim=(.05,-4.,1.18),ext=.60,L=H((.22,.26,.22),(-.4,.2,1),(0,-1,0),8),tail=False),(DUCK('l','librarian',-1.15),DUCK('g','pig',.62),DUCK('w','bread',1.45),DUCK('n','granny',-1.95),wide)),(-.05,-2.95,1.08),(-.08,.0,1.33),29,roll=-5))
WL,WR=-1.38,-.10
SPW=dict(poles=(),ads=0,hole=4)
def night(S): W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'); W.curtain(WL,WR,wind=-.55,n=100)
def seen(S): W.quad([(-40,2.9,-1),(40,2.9,-1),(40,2.9,6),(-40,2.9,6)],'SbDark','nightk'); W.curtain(WL,-1.02,wind=-.45,n=34); W.curtain(-.40,WR,wind=-.3,n=30,seed=4)
def shot_(S): W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'); W.hit(-.74,1.44)
two('23',p('23a',inside(dict(SPW),dict(at=(-1.72,.55),yaw=112,look=(-.74,1.4,1.44),f='stern',tail=False,aim=(-.9,1.3,1.42),ext=.36),(shot_,)),(-.45,-.45,1.50),(-1.02,1.4,1.42),27,roll=5),p('23b',inside(SPW,dict(at=(-1.72,.35),yaw=100,look=(.8,.4,1.4),f='talk',R=HIP,gun=1,tail=False),(night,cyc(.72,look=(-1.6,.2,1.4)))),(-.62,-2.4,1.45),(-.66,1.2,1.28),29,roll=-3),y=.44)
ROW=(gran(-1.30),rider('w','bread',-.68,look=(-3,-2,1.4)),rider('l','librarian',-.08,look=(-3,-2,1.4)),cyc(.60,look=(-3,-2.4,1.4),cane=0),pig(1.32,look=(-3,-2,1.4)))
two('24',p('24a',inside(dict(poles=(),ads=0),None,ROW),(.02,-2.35,1.22),(.02,.9,1.10),30,roll=3),p('24b',inside(dict(poles=(),ads=0),dict(at=(-1.6,.10),yaw=66,look=(.6,.2,1.3),f='calm')),cam=cu('s',14,0,.68,42,up=.05,roll=-4)),y=.52)
# ------------------------------------------------------------------ the go-kart lane
def nearhole(S): W.curtain(.10,.30,y=-HW-.06,wind=-.25,n=14,L=.56); W.curtain(1.30,1.38,y=-HW-.06,wind=-.1,n=6,L=.40,seed=3)
LEAN=dict(at=(.74,-HW+.22),z=-.24,yaw=0,look=(.6,-9,1.1),lean=(24,0),tail=False,R=wh((.36,-HW-.04,.99),(0,-.6,-.3),(0,0,-1),30),L=wh((1.12,-HW-.04,.99),(0,-.6,-.3),(0,0,-1),30))
FK=lambda pose='drive',x=0,**k:fin(pose,(x,.3),90,0,wind=(-1.5,0,.0),**k)
BLK={n:1. for n in('finmale','kred','kfr','ssteel','s_plate','sdst','SbWall','PkPaper')}
three('25',p('25a',inside(SPW,dict(at=(-.80,HW-.42),yaw=176,look=(-.7,6,1.2),lean=(26,0),tail=False,R=wh((-.42,HW-.02,.98),(0,.6,-.3),(0,0,-1),30),L=wh((-1.16,HW-.02,.98),(0,.6,-.3),(0,0,-1),30)),(seen,)),(-1.65,-.75,.72),(-.55,1.3,1.36),26,roll=6),p('25b',beside(None,(FK(),)),(-.5,-5.4,1.1),(.1,.3,1.0),38,roll=-3,flat=BLK,rim=('f',)),p('25c',tun(dict(poles=()),dict(LEAN,f='shout',look=(3.,-5,1.0),L=dict(wh((1.30,-HW-.40,1.30),(.8,-.8,.1),(0,0,-1),62),point=1)),(nearhole,)),(.40,-3.0,1.42),(.78,-1.45,1.38),33,roll=4),y=(.34,.67))
full('26',p('26a',beside([('GO-KART',1.),('LANE',1.),('ONLY',1.)],(FK('drive',-.2),),at=(.15,5.2,4.55),w=6.6,h=5.2,size=1.5),(-.35,-5.6,1.05),(.0,2.0,2.62),42,roll=-3,rim=('f',)))
two('27',p('27a',tun(dict(poles=()),dict(LEAN,f='squint',look=(3.4,-7,.8))),cam=cu('s',14,0,.80,40,up=.05,roll=-17)),p('27b',beside([('NO CRIMES POSSIBLE',1.12),('IN THE',.62),('GO-KART LANE',1.12)],(FK('glancer',-1.),),at=(.1,5.2,3.55),w=8.8,h=3.5,size=.84),(-.2,-5.6,1.25),(.1,2.0,2.02),36,roll=2,rim=('f',)),y=.36)
IN2=dict(poles=(),ads=0,hole=4); spw=lambda S:(W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'),W.curtain(WL,-1.05,wind=-.4,n=30),W.curtain(-.36,WR,wind=-.25,n=26,seed=4))
SI=dict(at=(-.85,.25),yaw=75,look=(.55,.2,1.62),tail=False); II=lambda f='talk',**k:walk('i','inspector',(.45,.15),-78,(-.85,.25,1.42),f,**{**dict(R=REST,L=REST),**k})
ASK=H((.10,.44,-.02),(.0,1,.1),(0,0,1),8)
two('28',p('28a',tun(dict(poles=()),dict(LEAN,f='tired',look=(1.4,-5,.9)),(nearhole,walk('i','inspector',(.22,-.45),12,(.7,-1.5,1.4),'calm',R=REST,L=REST))),(.35,-3.2,1.46),(.50,-1.0,1.36),37,roll=-3,rim=('i',)),p('28b',inside(IN2,dict(SI,f='calm'),(spw,II(R=ASK),cyc(1.45))),(-.10,-2.75,1.42),(-.12,.4,1.28),30,roll=-3),y=.42)
three('29',p('29a',inside(IN2,dict(SI,at=(-1.0,.25),yaw=80,look=(.4,.1,1.6),f='talk',L=dict(H((.16,.44,.14),(-.6,.6,.35),(0,0,-1),62),point=1)),(spw,walk('i','inspector',(.42,.15),-78,(-.9,.25,1.45),'calm',R=REST,L=REST))),(-.30,-2.45,1.50),(-.28,.5,1.44),30,roll=-2),p('29b',inside(IN2,None,(II(),spw)),cam=cu('i',-14,0,.72,42,up=.05,roll=3)),p('29c',inside(IN2,dict(SI,f='fear'),(spw,)),cam=cu('s',12,0,.60,42,up=.06,roll=-4)),y=(.42,.71))
full('30',p('30a',inside(IN2,dict(SI,at=(-1.0,.10),aim=(.75,.15,1.18),f='shout',look=(.75,.1,1.6)),(spw,walk('i','inspector',(.78,.15),-78,(-.85,.25,1.42),dict(shock=1.4,gape=.7),R=H((.34,.10,.30),(.5,.2,1),(0,-1,0),8),L=H((.34,.10,.30),(.5,.2,1),(0,-1,0),8)),halfman('i',1.24,hit=(.60,.05,1.22),away=(1,-.1,.2)),wide)),(-.12,-3.1,1.20),(-.02,.4,1.16),35,fn=half,roll=-5))
PI=(.62,.05,0)
two('31',p('31a',inside(IN2,None,(spw,walk('i','inspector',(.62,.15),-60,(-.85,-.6,1.42),dict(shock=1.0,aa=.4),R=REST,L=REST),halfman('i',1.42,away=(.2,-1,-.6),hit=(.55,-.02,1.20),n=460,fly=0))),(.30,-2.0,1.52),(.58,.2,1.26),33,fn=half,roll=4),p('31b',inside(IN2,dict(at=(-.75,.10),yaw=62,look=(.6,.0,.5),f='stern',R=HIP,gun=1,tail=False),(spw,heap(PI),cyc(1.62,look=(.6,0,.5)))),(.15,-3.1,1.55),(.12,.4,.92),30,roll=-3),y=.46)
# ------------------------------------------------------------------ something to eat
SIT=lambda f='tired',look=(-.3,-2.2,.3),**q:(lambda S:S.sit('s','shrimp',Tr((-.32,SY,0)),0,z=.52,look=look,face=E(f),head=(0,0,0),spine=16,**{**dict(R=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14),L=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14)),**q}))
C2=.52; H3=heap((1.42,-.25,0),R=.42,H=.36)
CUP=dict(R=H((.07,.40,-.12),(-.45,.9,.15),(-.3,.0,1),20),L=H((.07,.40,-.12),(-.45,.9,.15),(-.3,.0,1),20))
def hands(S,k=1.0,up=0.):
    """both his hands full of pastrami, and more of it falling out of his mouth"""
    M=(S.A['c'].grip('Right',0).translation+S.A['c'].grip('Left',0).translation)/2; r=random.Random(7); meat([M+V((r.uniform(-.11,.11),r.uniform(-.07,.05),.035+.014*i)) for i in range(15)],1.25*k)(S)
def falls(S): m=V(S.A['c'].mouth(0)); meat([m+V(q) for q in((-.02,-.10,-.05),(.06,-.17,-.12),(-.08,-.20,-.17),(.03,-.25,-.25),(-.05,-.28,-.33))],1.0)(S)
def gift(f='calm',look=(.12,.25,1.05),cf=dict(gape=.6),cl=(-.2,-2.6,1.2),x=(),**q):
    def g(S): SIT(f,look,**q)(S); cyc(C2,look=cl,f=cf,cane=0,**CUP)(S); hands(S); [h(S) for h in x]
    return g
two('32',p('32a',inside(dict(poles=(),ads=0),None,(SIT(),cyc(C2),H3)),(.85,-1.95,2.12),(.15,.45,.80),28,roll=-5),p('32b',inside(dict(poles=()),None,(SIT('tired'),cyc(C2,look=(-.6,.0,1.25),f=dict(gape=.6),cane=0,**CUP),spit('c',((-.05,-.11,-.05),(-.14,-.17,-.10),(-.10,-.22,-.20),(-.20,-.26,-.28),(-.06,-.28,-.32)),1.1),specks('c',40,(-.5,-1,-.4)))),cam=cu('c',-10,2,1.25,33,up=-.20,side=-.10,roll=4)),y=.52)
full('33',p('33a',inside(dict(poles=(),ads=0),None,(gift(x=(falls,)),)),(.12,-2.0,1.24),(.12,.7,1.06),37,roll=0))
def cuh(bpy,R): c=(R.S.A['c'].grip('Right',0).translation+R.S.A['c'].grip('Left',0).translation)/2; put(R,c+V((-.12,-.66,.46)),c+V((0,.0,.13)),33,-5)
three('34',p('34a',inside(dict(poles=(),ads=0),None,(SIT(dict(smile=1.2),(.35,-3,1.3)),)),cam=cu('s',20,2,.62,42,up=.05,roll=5)),p('34b',inside(dict(poles=(),ads=0),None,(gift('joy',(.4,.0,1.0),dict(smile=.3)),)),cam=cuh),p('34c',inside(dict(poles=(),ads=0),None,(gift('joy',(.55,-.35,1.32),dict(shock=1.6,gape=.8),cl=(.1,-1.6,1.25)),)),cam=cu('c',-4,0,1.0,38,up=.07,roll=-3)),y=(.40,.72))
def lit(S): W.curtain(-.64-.74,-.10,y=-HW-.06,wind=-.9,n=60,L=.7)
full('35',p('35a',tun(dict(x0=-22,x1=9.5,poles=(),ends=1,ads=1),None,(lit,)),(3.3,-4.3,.45),(-1.6,-1.4,1.95),26,roll=7))
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',1.)
for q in('1a','1b','2a','2b','3a'): P[q]['sky']=0.
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS={k:v for k,v in P.items() if v['s']}
if __name__=='__main__': print(' '.join(PANELS))
