"""TUNNEL VISION, chapter 15: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. Shrimp Detective is on the left and whoever he talks to, or whoever he misses, is on the right. Seen from the tunnel he looks out of one window at us, and the crime is in the next window, behind his back."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import random
import scenes as Z,subway as W,park as PK_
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
DOOR=lambda S:[PK_.cube((2.4+q*1.28,4.95-.25*abs(q),1.35+.12*q),(1.55,.08,2.5),'TnTrim','badgeleaf',None,(8,0,q*58),0) for q in(-1,1)]+[W.base.mesh('badgeshard%d'%i,[(0,0,0),(r_[3],0,r_[4]),(r_[5],.02,-r_[3])],[(0,1,2)],W.m('PkPaper' if i%3 else 'PkK'),False).__setattr__('location',(1.0+2.8*r_[0],3.3+1.5*r_[1],.5+2.2*r_[2])) for i,r_ in enumerate(SHARD)]
SHARD=[[random.Random(40+i).uniform(0,1) if j<3 else random.Random(70+9*i+j).uniform(.06,.22) for j in range(6)] for i in range(26)]
ARC=lambda S:[S.fires.append((V((2.42-.03*k,5.0-.46*k,.35+1.45*math.sin(math.pi*min(1,(k+.6)/6.4)*.62))),.07+.022*k,(0,.5,.1),5,20+k)) for k in range(4)]      # the way he came, in small flames
two('02',p('2a',outside(None,(DOOR,fin('shout',(2.35,3.05),-34,1.02,wind=(.1,.9,.3),tilt=(10,6),size=.36),ARC)),(-.25,-.10,2.05),(2.15,3.6,1.55),31,roll=-6,hide=NOL),
 p('2b',outside(dict(at=(.35,1.55),yaw=86,aim=(3.9,1.75,1.62),look=(2.5,1.4,.5),f='stern',lean=(6,0),tail=False),(fin('fall',(2.4,1.40),0,-.50,tilt=(46,0),k=KS,wind=(-.3,.3,.3),size=.20),)),(1.75,-2.45,1.55),(1.70,1.4,.86),32,roll=3),y=.52)
RIM=lambda x:wh((HOLE[0]+x,HOLE[1]+.53,.05),(0,1,-.9),(0,-.3,-1),20)
full('03',p('3a',outside(dict(at=(2.4,2.42),z=-.86,yaw=0,look=(2.4,1.0,-1.4),f='stern',R=RIM(-.40),L=RIM(.40),lean=(62,0),tail=False),roof=1),(2.4,.98,-1.0),(2.4,1.55,.40),22,roll=3))
# ------------------------------------------------------------------ down the ladder, through the gate, along the platform
def climb(S):
    """on the ladder: one arm high over his head, the other at his chest, a foot on each of two rungs"""
    r=lambda i:.3+.31*i; z=r(4); S.sit('s','shrimp',Tr((W.LX,2.02,z))@Rz(180),0,y=.02,z=.90,look=(W.LX+1.2,1.0,z-.6),spine=-2,pelvis=(2,0,0),face=E('squint'),feet=((.11,-.36,.31),(.11,-.36,0)),knee=.16,L=hold((W.LX-.14,2.45,r(12)),(1,0,0),(0,.3,1),180,80,'L',(.7,.2,-.6)),R=hold((W.LX+.14,2.45,r(8)),(-1,0,0),(0,1,.3),180,80,'R'))
def plain(S): W.quad([(-7.6,-6,0),(-7.6,3.3,0),(-7.6,3.3,4.5),(-7.6,-6,4.5)],'SbTile','endwall')
PASS=lambda *q:tuple(walk(k,w,at,yaw,look,'calm',clip='09_01',t0=t) for k,w,at,yaw,look,t in q)
PALE=dict(SbFloor=0.,SbGrout=.13,SbBand=.13)      # nothing behind people may have the tone that they have
two('04',p('4a',hall(None,(climb,plain)),(W.LX+2.05,1.02,2.55),(W.LX-.02,2.20,2.62),31,roll=-5,flat=PALE),p('4b',hall(dict(at=(-2.55,-.55),yaw=82,look=(1.,.1,1.3),f='squint',tail=False,R=REST,L=REST),PASS(('g','pig',(-1.25,-.10),88,(3,.4,1.4),.62),('w','bread',(-.45,-.35),90,(4,0,1.4),.95),('j','clown',(.42,-.05),90,(6,0,1.4),.62))+(bagof('j'),)),(-1.05,-3.55,1.42),(-1.02,.2,1.34),31,roll=3,flat=PALE,hide=('pay','booth','gate','cab','arm','hubb','slot')),y=.55)
SCAN=dict(at=(-3.75,-.50),yaw=86,look=(0,0,1.1),f='squint',tail=False,R=REST,L=REST)
three('05',p('5a',hall(dict(SCAN),PASS(('g','pig',(.05,.02),90,(4,0,1.4),.62),('w','bread',(-1.25,-.02),90,(4,0,1.4),.95),('j','clown',(1.35,-.05),90,(6,0,1.4),.95))),(-5.0,-2.1,1.72),(-.95,.2,1.05),29,roll=-3,flat=PALE),p('5b',hall(dict(SCAN,at=(-1.835,-.16),look=(.3,0,1.3),f='talk'),PASS(('w','bread',(.12,.02),90,(4,0,1.4),.95)),signs=(['COSTS ONE COIN','TO ENTER'],None)),(-.35,-4.4,1.35),(-.35,1.0,1.85),30,roll=3,flat=PALE),p('5c',hall(dict(at=(4.1,-.4),yaw=90,look=(9,-.6,1.4),f='calm',tail=False,clip='09_01',t0=.95),PASS(('w','bread',(6.9,-.2),90,(12,0,1.4),.62)),signs=(None,['NOT PAYING','IS A CRIME'])),(6.28,-4.6,1.35),(6.28,1.0,1.75),28,roll=-3,flat=PALE),y=(.33,.665))
SHO=dict(R=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14),L=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14))
def crowd(*P): return tuple(walk(k,w,at,yaw,look,'calm') for k,w,at,yaw,look in P)
QUIET=crowd(('n','granny',(-3.05,-3.30),-62,(-6,-5,1.3)),('g','pig',(-2.30,-5.05),-88,(-6,-5,1.5)),('j','clown',(-1.85,-4.02),-75,(-6,-5,1.5)),('w','bread',(-.95,-5.25),-95,(-6,-5,1.5)),('c','cyclops',(-.85,-3.45),-70,(-6,-5,1.6)))+(bagof('j'),)
full('06',p('6a',station(dict(sign_=None,x0=-12),dict(at=(-4.55,-4.55),yaw=78,look=(4,-3.,1.2),f='stern',tail=False,R=HIP,L=REST),QUIET),(-5.55,-5.05,2.60),(-1.6,-4.10,1.00),45,roll=-4,flat=dict(SbFloor=.0)))
three('07',p('7a',station(dict(sign_=None),dict(at=(6.1,-2.35),yaw=70,look=(9,0,1.2),f='stern',tail=False,R=HIP,L=REST)),(4.75,-3.75,1.72),(8.1,-.75,1.45),30,roll=3),p('7b',station(dict(sign_=None),dict(at=(7.15,-1.75),yaw=74,look=(11,.2,.9),f='shout',tail=False,lean=(18,0),**SHO)),(6.55,-4.05,1.45),(8.10,-.6,1.40),31,roll=-4),p('7c',station(dict(sign_=None),dict(at=(7.15,-1.75),yaw=-8,look=(6.2,-6,1.5),f='calm',tail=False,R=REST,L=REST)),(7.35,-4.6,1.42),(7.75,-.8,1.40),36,roll=3),y=(.35,.72))
BLOW=dict(R=H((.34,.10,.44),(-.7,.2,.6),(0,-1,0),10),L=H((.40,.05,-.1),(.8,.1,.1),(0,0,-1),10))
GAP=dict(x0=-9,x1=9,open_=(2.2,),poles=())
def lights(S):
    """two lamps, far inside the hole"""
    for y in(-.42,.42): W.ball((MO+.45,y,.62),.17,'PkPaper','badgelamp')
MO=W.MOUTH
three('08',p('8a',station(dict(sign_=None),None,(lights,)),(6.35,-.55,1.05),(9.6,.05,.98),30,roll=-3),p('8b',station(dict(mouth=0,sign_=None),dict(at=(-1.75,-2.5),yaw=60,look=(2,-1.4,1.3),f='shock',tail=False,lean=(-12,0),**BLOW),train=dict(x0=-22,x1=9)),(-.6,-5.9,1.05),(-.25,-1.5,1.55),28,roll=-6),p('8c',station(dict(mouth=0,sign_=None),dict(at=(.75,-2.75),yaw=125,look=(2.2,0,1.3),f='calm',tail=False,R=REST,L=REST),(),train=GAP),(1.35,-6.2,1.45),(1.75,-1.4,1.25),33,roll=3),y=(.27,.63))
two('09',p('9a',station(dict(mouth=0,sign_=None),dict(at=(1.35,-2.45),yaw=140,tail=False,look=(2.1,-1.5,0),aim=(2.15,-1.55,0),f='stern',lean=(14,0)),train=GAP),(3.35,-4.05,1.75),(1.72,-2.0,.86),33,roll=-4),p('9b',station(dict(mouth=0,sign_=None),dict(at=(1.62,-1.93),yaw=135,tail=False,look=(2.0,-1.5,0),aim=(2.05,-1.55,0),f='stern',lean=(4,0)),train=GAP),(2.25,-1.30,1.25),(1.88,-1.64,.10),24,roll=6),y=.58)
# ------------------------------------------------------------------ in the train. He looks out, and it happens behind him
NEARW=dict(poles=())
def wide(S): W.quad([(-9,-6,0),(9,-6,0),(9,-1.4,0),(-9,-1.4,0)],'SbFl','cfloor'); W.quad([(-9,-6,2.35),(9,-6,2.35),(9,-1.4,2.35),(-9,-1.4,2.35)],'SbCeil','cceil')
full('10',p('10a',inside(dict(poles=(),x0=-9),dict(at=(.45,-1.35),yaw=-163,look=(-.2,.8,1.1),f='squint',tail=False,R=REST,L=HIP,z=-.5),(wide,)+five(look=(1.5,-1.1,1.5),cane=1)),(1.07,-2.25,2.25),(.15,.72,.73),36.5,roll=32))      # down over his hat: the row runs corner to corner, so the two at the back are as big as the rest
FACEW=dict(at=(-.74,HW-.66),yaw=180,look=(-.74,9,1.0),lean=(20,0),tail=False,R=wh((-.50,HW-.10,1.38),(0,.35,1),(0,1,0),4),L=wh((-.98,HW-.10,1.38),(0,.35,1),(0,1,0),4))
two('11',p('11a',inside(dict(poles=()),dict(FACEW)),(-.75,-2.1,1.55),(-.05,1.3,1.30),30,roll=-3),p('11b',tun(dict(poles=()),atglass(-.74,f='squint',look=(-.5,-9,1.1)),()),(-.60,-2.55,1.44),(-.66,-1.4,1.38),32,roll=4),y=.52)
OUT=lambda f='squint',look=(-.9,-12,1.5),**k:atglass(-.74,f,look,**k)
PAGE=dict(at=(-.05,-3.35,1.38),look=(.02,0,1.17),lens=33)      # a full page is the window itself: he has his hands on it, and behind him is the whole train
AT=lambda x,f='squint',look=None,**k:dict(at=(x,-1.42),yaw=0,look=look or (x-.2,-9,1.3),f=f,lean=(7,0),tail=False,R=wh((x-.30,-1.86,1.42),(0,.30,1),(0,1,0),4),L=wh((x+.30,-1.86,1.42),(0,.30,1),(0,1,0),4),**k)
full('12',p('12a',inside(dict(poles=()),AT(-.58),(wide,burglars(.76,-.10,yaw=80,wave=1,z=0,sz=1.85,up=.10))+five()),**PAGE,roll=-3))
def spit(who,P,k=.9): return lambda S:meat([V(S.A[who].mouth(0))+V(q) for q in P],k)(S)
TURN=dict(at=(-.95,.35),yaw=70,look=(.6,.75,1.38),tail=False)
def splat(S,k='s',n=9,back=0):
    """pastrami on his coat"""
    a=S.A[k]; M=a.M_(0) if hasattr(a,'M_') else Tr((*a.d['at'],a.d.get('z',0)))@Rz(a.d['yaw']); r=random.Random(5); [W.pastrami(M@Tr((r.uniform(-.16,.16),(.17 if back else -.20),r.uniform(.72,1.36)))@Rx(86)@Rz(50*i),1.,i+1) for i in range(n)]
SPEW=lambda n=9,k=1.35,d=(-1,-.45):(spit('c',[(d[0]*(.06+.065*i)+.03*math.sin(i*2.1),d[1]*(.10+.055*i),.02+.05*math.sin(i*1.3)-.006*i*i) for i in range(n)],k),specks('c'))
CATCH=dict(R=H((.10,.36,.02),(-.45,.9,.15),(-.3,0,1),20),L=H((.10,.36,.02),(-.45,.9,.15),(-.3,0,1),20))
HUG=dict(R=H((.16,.34,-.18),(-.2,1,.1),(0,0,1),14),L=H((.16,.34,-.18),(-.2,1,.1),(0,0,1),14))
def loot(k,name,off,kk=1.): return lambda S:loose(S,tuple((S.A[k].grip('Right',0).translation+S.A[k].grip('Left',0).translation)/2+V(off)),name,kk)
GONE=(walk('b1','burglar2',(1.72,-.42),84,(5,-.3,1.4),'calm',clip='09_01',t0=.62),walk('b0','burglar0',(2.55,-.30),84,(.9,-.5,1.5),'smile',clip='09_01',t0=.95))
BACKP=dict(dict(H((-.08,.34,.34),(-.9,.2,.25),(0,0,-1),62),point=1))
two('13',p('13a',inside(dict(poles=()),dict(at=(-.72,-1.02),yaw=-6,look=(-1.1,-9,1.3),f='squint',tail=False,R=REST,L=REST),(cyc(SEATS['c'],f=dict(gape=.7),look=(-.5,-1.,1.4),cane=0,L=dict(H((.34,.30,.22),(.8,.45,.15),(0,0,-1),62),point=1),R=H((.10,.36,.02),(-.45,.9,.15),(-.3,0,1),20)),)+GONE+SPEW(11,1.45,(-.95,-1.1))+five('gc')),(.52,-3.15,1.42),(.52,.1,1.22),27,roll=-3),
 p('13b',inside(dict(poles=()),dict(at=(-.36,.18),yaw=58,look=(.66,.75,1.42),f='stern',lean=(-6,0),tail=False,R=dict(H((.0,.30,.23),(-.05,.05,1),(-.3,1,0),62),point=1)),(cyc(SEATS['c'],f=dict(gape=.7),look=(-.5,.2,1.5),cane=0,**CATCH),lambda S:splat(S))+SPEW()+five('cwn')),(.05,-1.75,1.46),(.14,.50,1.34),32,roll=4),y=.46)
SLICE=lambda S:meat([S.A['s'].grip('Right',0).translation+V((.02,-.03,.09))],1.9)(S)
STEAL=(walk('b0','burglar0',(-1.86,-.02),62,(-1.34,.7,1.1),'smile',R=H((.10,.50,.06),(.1,1,0),(0,0,-1),26),L=H((.10,.50,.10),(.1,1,0),(0,0,-1),26),lean=(14,0)),walk('b1','burglar2',(-.06,-.16),-66,(-.74,.7,1.2),'smile',R=H((.02,.46,.10),(-.1,1,.1),(-1,0,0),30),L=H((.10,.42,.02),(-.1,1,.1),(-1,0,0),30),lean=(10,0)))
two('14',p('14a',inside(dict(poles=()),dict(at=(.46,-.80),yaw=60,look=(1.4,.75,1.42),f='stern',tail=False,R=dict(H((.0,.30,.23),(-.05,.05,1),(-.3,1,0),62),point=1),L=REST),STEAL+(lambda S:W.wallet(Tr(S.A['b0'].grip('Right',0).translation+V((.05,-.02,.02)))@Rz(150),.95),lambda S:stickloaf(Tr(S.A['b1'].grip('Right',0).translation)@Ry(20)),lambda S:splat(S))+five('g',cane=0,w=dict(loaf=0,f=dict(shock=.8,gape=.3)),n=dict(f=dict(shock=.8,gape=.3)),c=dict(f=dict(gape=.7),look=(.1,-1.,1.4),**CATCH))+SPEW(7,1.3,(-.8,-1.1))),(-.50,-3.25,1.52),(-.46,.2,1.20),27,roll=3),
 p('14b',inside(dict(poles=()),None,(cyc(SEATS['c'],look=(-.5,-3,1.45),f=dict(gape=.75),cane=0,**CATCH),)+(spit('c',((-.03,-.10,-.06),(-.10,-.15,-.13),(-.03,-.20,-.22),(-.15,-.22,-.28),(.04,-.24,-.34)),1.1),specks('c',40,(-.5,-1,-.4)))+five('c')),cam=cu('c',-14,0,.98,40,up=.02,roll=4)),y=.52)
three('15',p('15a',inside(dict(poles=()),dict(at=(-.36,.18),yaw=20,look=(-.25,-.55,.80),f='shout',tail=False,R=dict(H((.02,.30,-.02),(-.6,-.4,-.2),(0,-1,0),62),point=1),L=REST),(lambda S:splat(S,n=11),)),cam=cu('s',-8,8,1.25,38,up=-.13,side=.10,roll=-3)),
 p('15b',inside(dict(poles=()),dict(at=(-.36,.10),yaw=6,look=(.6,-1.6,1.3),f='calm',tail=False,R=REST,L=H((.56,.22,.16),(.9,.3,.2),(0,0,-1),70)),(lambda S:emptycoat(Tr(S.A['s'].grip('Left',0).translation+V((.02,-.02,.06)))@Rz(4),6,.45)(S),)),(-.14,-2.75,1.50),(-.28,.1,1.27),33,roll=3,flat=dict(Trench=0.,outfit_toigo_male=0.)),
 p('15c',inside(dict(poles=()),dict(at=(-.30,.02),yaw=52,look=(.66,.6,1.3),f='calm',tail=False,R=REST,L=REST),(emptycoat(Tr((.02,-.62,.05))@Rz(78)@Rx(-90),7,.30),)+five('n',look=(-.3,-.2,1.2))),(.95,-2.75,2.20),(.24,-.20,.73),23,roll=-5),y=(.34,.68))
two('16',p('16a',inside(dict(poles=()),dict(at=(-.42,-.12),yaw=62,look=(.66,.75,1.40),f='talk',tail=False,R=H((.16,.42,.10),(-.1,.7,.6),(-1,.2,0),30)),(SLICE,)+five(look=(-.4,-.1,1.4),cane=0)),(.62,-2.55,2.02),(.16,.25,1.40),27,roll=-4),
 p('16b',tun(dict(poles=()),atglass(-.74,f='squint',look=(1.6,-9,1.2),L=REST),()),(.50,-2.35,1.50),(-.50,-1.36,1.42),34,roll=5),y=.55)
full('17',p('17a',inside(dict(poles=()),dict(AT(-.70,'fear',(-.9,-9,1.0)),z=-.40,R=wh((-1.02,-1.86,1.06),(0,.30,1),(0,1,0),4),L=wh((-.38,-1.86,1.06),(0,.30,1),(0,1,0),4)),(wide,game(.42,-.55,lick=0,up=1,k4=0))+five('g')),(.14,-3.75,1.62),(.20,0,1.27),43,roll=4))
two('18',p('18a',inside(dict(poles=(),seats=1),None,(game(.0,-.35),)+five('g')),(.02,-2.45,1.66),(.22,.0,1.20),29,roll=-4),p('18b',inside(dict(poles=()),dict(at=(-1.15,-1.0),yaw=14,look=(-1.3,-9,1.2),f='squint',tail=False,R=REST,L=REST),(walk('g','pig',(-.10,-.45),-4,(.2,-4,1.5),dict(gape=.6,shock=1.),R=H((.10,.24,.06),(-.6,.2,.5),(0,-1,0),14),L=H((.10,.24,.0),(-.6,.2,.5),(0,-1,0),14)),walk('d','deal',(1.25,-.55),82,(4,0,1.4),dict(smile=1.),clip='09_01',t0=.62,R=H((.10,.42,.18),(0,.6,.8),(-1,0,0),30)),walk('k','small',(2.10,-.70),62,(5,-2,1.4),dict(smile=1.),clip='09_01',t0=.95),lambda S:W.wallet(Tr(S.A['d'].grip('Right',0).translation+V((0,-.02,.10)))@Rz(0),1.1))+five('g',look=(1.5,-1,1.4))),(.36,-3.75,1.45),(.34,.3,1.46),27,roll=3),y=.55)
two('19',p('19a',inside(dict(poles=()),dict(TURN,at=(-.95,-.35),f='stern',look=(.8,-.5,1.5),R=dict(H((.0,.30,.23),(-.05,.05,1),(-.3,1,0),62),point=1)),(walk('g','pig',(.42,-.50),-60,(-.9,-.4,1.5),dict(aa=.5,shock=.6),R=H((.14,.40,-.06),(-.1,.9,.3),(0,0,1),12),L=H((.14,.40,-.06),(-.1,.9,.3),(0,0,1),12)),)+five('g',look=(0,-1.,1.4))),(-.25,-2.85,1.50),(-.25,.3,1.30),33,roll=-3),p('19b',inside(dict(poles=()),dict(TURN,f='stern')),cam=cu('s',14,0,.66,42,up=.05,roll=4)),y=.52)
# ------------------------------------------------------------------ the man in the window
RX=-.74; NOS=dict(poles=(),ads=0,hole=4)
RS=dict(at=(RX,HW-.62),yaw=180,look=(RX,HW+.6,1.42),tail=False)
two('20',p('20a',tun(dict(poles=()),dict(OUT(dict(shock=1.6,aa=.35),(-.74,-3,1.42)))),cam=cu('s',4,0,.60,40,up=.07,roll=4)),p('20b',inside(NOS,dict(RS,f='squint'),(cyc(1.0),),refl=1),(.15,-.75,1.58),(-.62,1.10,1.36),33,roll=-3,rim=('r',)),y=.50)
two('21',p('21a',inside(NOS,dict(RS,f='squint',at=(RX,HW-.55)),refl=1,x=()),cam=cu('r',4,0,.62,42,up=.07,roll=3),set=dict(amb=1.2),rim=('r',)),p('21b',inside(NOS,dict(RS,at=(RX,HW-.62),f='stern'),refl=1),(-.08,-.15,1.50),(-.70,1.40,1.72),42,roll=-4,rim=('r',)),y=.54)
DU=dict(at=(RX,HW-.80),yaw=180,look=(RX,HW+.6,1.42),tail=False,aim=(RX,HW+.6,1.44),f='stern',ext=.40)
three('22',p('22a',inside(NOS,DU,(cyc(1.0),),refl=1),(.35,-.80,1.54),(-.72,1.05,1.32),32,roll=-4,rim=('r',)),p('22b',inside(NOS,DU,refl=1),(RX+.44,.52,1.62),(RX+.02,2.2,1.34),24,roll=-5,rim=('r',)),p('22c',inside(NOS,dict(DU,f='squint'),refl=1),cam=cu('s',-52,2,.72,42,up=.05,roll=4)),y=(.38,.70))
SCARE=dict(R=H((.16,.20,.40),(-.5,.1,1),(0,-1,0),10),L=H((.16,.20,.40),(-.5,.1,1),(0,-1,0),10),f=dict(shock=1.2,gape=.5))
full('23',p('23a',inside(dict(poles=()),dict(at=(-.04,-1.15),yaw=6,look=(.1,-4,1.4),f='tight',aim=(.05,-4.,1.18),ext=.60,L=H((.22,.26,.22),(-.4,.2,1),(0,-1,0),8),tail=False),(wide,)+five(cane=0,n=SCARE,w=dict(SCARE,loaf=0),j=dict(f=dict(shock=1.2,gape=.5)),c=SCARE,g=SCARE)),(-.05,-3.25,1.10),(.02,.0,1.22),39,roll=-5))
SPW=dict(poles=(),ads=0,hole=4)
def shot_(S): W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'); W.hit()
def outhole(x=.74,short=.22): return lambda S:W.hit(x,y=-HW-.06,out=-1,crack='PkInk',short=short)
two('24',p('24a',inside(dict(SPW),dict(at=(-1.72,.55),yaw=112,look=(-.74,1.4,1.44),f='stern',tail=False,aim=(-.9,1.3,1.42),ext=.36),(shot_,)),(-.45,-.45,1.50),(-1.02,1.4,1.42),27,roll=5),p('24b',inside(SPW,dict(at=(-1.52,.30),yaw=38,look=(.3,-3.,1.4),f='talk',R=HIP,gun=1,tail=False),(shot_,)),(-.78,-1.9,1.45),(-.98,1.2,1.36),33,roll=-3),y=.46)
def munch(S):
    import street as SR; m=V(S.A['j'].mouth(0)); g=S.A['j'].grip('Right',0).translation
    for i,(c,k,r) in enumerate(((m+V((-.075,-.03,.016)),2.2,10),(g+V((.0,-.03,.055)),2.5,62),(g+V((.03,-.03,.045)),2.3,110))): o=bpy.data.objects.new('bagpuff',SR.puff_mesh(i)); o.data.materials.clear(); o.data.materials.append(W.m('PkR')); bpy.context.scene.collection.objects.link(o); o.matrix_world=Tr(c)@Ry(r)@Matrix.Scale(k,4)
NOS_=lambda k,x=(),**q:inside(dict(poles=(),ads=0),None,five(''.join(c for c in 'nwjcg' if c!=k and c not in 'n'),look=(SEATS[k],-4,1.3),cane=0,**{k:q})+tuple(x))
NOC=inside(dict(poles=(),ads=0),None,five(look=(-.9,-3,1.4),cane=0,c=CATCH,g=dict(R=LAP))+(spit('c',((-.03,-.10,-.04),(-.10,-.17,-.10),(-.19,-.24,-.13),(-.09,-.27,-.24),(-.27,-.30,-.22),(-.02,-.22,-.26)),1.35),specks('c',50,(-.6,-1,-.3))))
page('25',(.30,.27,[p('25a',NOS_('n'),cam=cu('n',0,2,.72,42,up=.05)),p('25b',NOS_('w',R=H((.27,.30,.0),(-.1,.9,.3),(-1,0,0),58)),cam=cu('w',0,2,.72,42,up=.05)),p('25c',NOS_('g'),cam=cu('g',0,2,.74,42,up=.05))],[(.35,.33),(.67,.66)]),(.64,.67,[p('25d',NOS_('j',(munch,),f=dict(aa=.9,gape=1.),R=H((.20,.34,.10),(-.25,.1,.95),(0,-1,0),44)),cam=cu('j',4,4,.72,42,up=-.03,side=-.05,roll=-3)),p('25e',NOC,cam=cu('c',-16,2,.84,38,up=.0,roll=3))],[(.49,.51)]),(1,1,[p('25f',inside(dict(poles=(),ads=0),dict(at=(-1.6,.10),yaw=66,look=(.6,.2,1.3),f='calm')),cam=cu('s',14,0,.68,42,up=.05,roll=-4))],[]))
# ------------------------------------------------------------------ the go-kart lane. He leans out of the round hole, his hands on its rim
LEAN=dict(at=(.74,-HW+.16),z=-.20,yaw=0,look=(.6,-9,1.1),lean=(24,0),tail=False,R=wh((.50,-HW-.10,1.10),(0,.6,-.5),(0,0,-1),30),L=wh((.98,-HW-.10,1.10),(0,.6,-.5),(0,0,-1),30))
FK=lambda pose='drive',x=0,**k:fin(pose,(x,.3),90,0,wind=(-1.5,0,.0),**k)
BLK={n:1. for n in('finmale','kred','kfr','ssteel','s_plate','sdst','SbWall','PkPaper')}
three('26',p('26a',inside(SPW,dict(at=(-.74,HW-.30),z=-.18,yaw=176,look=(-.7,6,1.2),lean=(26,0),tail=False,R=wh((-.50,HW-.02,1.10),(0,.6,-.4),(0,0,-1),30),L=wh((-.98,HW-.02,1.10),(0,.6,-.4),(0,0,-1),30)),(shot_,)),(-1.55,-.85,.95),(-.66,1.3,1.30),27,roll=6),p('26b',beside(None,(FK(),)),(.15,-5.4,1.1),(.22,.3,.86),40,roll=-3,flat=BLK,rim=('f',)),p('26c',tun(dict(poles=()),dict(LEAN,f='shout',look=(3.,-5,1.0),L=dict(wh((1.30,-HW-.44,1.30),(.8,.8,.1),(0,0,-1),62),point=1)),(outhole(),)),(.40,-3.0,1.42),(.84,-1.45,1.40),30,roll=4),y=(.34,.67))
full('27',p('27a',beside([('GO-KART',1.),('LANE',1.),('ONLY',1.)],(FK('drive',-.2),),at=(.15,5.2,4.55),w=6.6,h=5.2,size=1.5),(-.35,-5.6,1.05),(.0,2.0,2.62),42,roll=-3,rim=('f',)))
two('28',p('28a',tun(dict(poles=()),dict(LEAN,f='squint',look=(3.4,-7,.8)),(outhole(),)),cam=cu('s',14,0,.80,40,up=.05,roll=-17)),p('28b',beside([('NO CRIMES POSSIBLE',1.12),('IN THE',.62),('GO-KART LANE',1.12)],(FK('glancer',-1.),),at=(.1,5.2,3.55),w=8.8,h=3.5,size=.84),(-.2,-5.6,1.25),(.1,2.0,2.02),36,roll=2,rim=('f',)),y=.36)
IN2=dict(poles=(),ads=0,hole=4); spw=shot_
SI=dict(at=(-.85,.25),yaw=75,look=(.55,.2,1.62),tail=False); II=lambda f='talk',**k:walk('i','inspector',(.45,.15),-78,(-.85,.25,1.42),f,**{**dict(R=REST,L=REST),**k})
ASK=H((.10,.44,-.02),(.0,1,.1),(0,0,1),8)
two('29',p('29a',tun(dict(poles=()),dict(LEAN,f='tired',look=(1.4,-5,.9)),(outhole(),walk('i','inspector',(.10,-.45),12,(.7,-1.5,1.4),'calm',R=REST,L=REST))),(.35,-3.2,1.46),(.50,-1.0,1.36),37,roll=-3,rim=('i',)),p('29b',inside(IN2,dict(SI,at=(-.80,.55),yaw=148,look=(-.7,1.6,1.4),f='calm'),(spw,II(R=ASK))),(-.10,-2.75,1.42),(-.12,.4,1.28),30,roll=-3),y=.42)
three('30',p('30a',inside(IN2,dict(SI,f='calm',R=dict(OPENH),L=dict(OPENH)),(spw,II('calm',R=ASK))),(-.45,-2.05,1.56),(-.38,.4,1.58),29,roll=3),p('30b',inside(IN2,dict(SI,f='calm'),(spw,II('talk'))),(-1.45,-.30,1.72),(.45,.15,1.50),36,roll=-4),p('30c',inside(IN2,dict(SI,at=(-1.0,.25),yaw=80,look=(.4,.1,1.6),f='talk',L=dict(H((.16,.44,.14),(-.6,.6,.35),(0,0,-1),62),point=1)),(spw,walk('i','inspector',(.42,.15),-78,(-.9,.25,1.45),'calm',R=REST,L=REST))),(-.30,-2.45,1.50),(-.28,.5,1.72),28,roll=-2),y=(.35,.66))
two('31',p('31a',inside(IN2,None,(II(),spw)),cam=cu('i',-14,0,.72,42,up=.05,roll=3)),p('31b',inside(IN2,dict(SI,f='fear'),(spw,)),cam=cu('s',12,0,.60,42,up=.06,roll=-4)),y=.52)
full('32',p('32a',inside(IN2,dict(SI,at=(-1.0,.10),aim=(.75,.15,1.18),f='shout',look=(.75,.1,1.6)),(spw,walk('i','inspector',(.78,.15),-78,(-.85,.25,1.42),dict(shock=1.4,gape=.7),R=H((.34,.10,.30),(.5,.2,1),(0,-1,0),8),L=H((.34,.10,.30),(.5,.2,1),(0,-1,0),8)),halfman('i',1.24,hit=(.60,.05,1.22),away=(1,-.1,.2)),wide)),(-.12,-3.1,1.20),(.0,.4,1.20),38,fn=half,roll=-5))
PI=(.62,.05,0)
two('33',p('33a',inside(IN2,None,(spw,walk('i','inspector',(.62,.15),-60,(-.85,-.6,1.42),dict(shock=1.0,aa=.4),R=REST,L=REST),halfman('i',1.42,away=(.2,-1,-.6),hit=(.55,-.02,1.20),n=460,fly=0))),(.30,-2.0,1.52),(.58,.2,1.26),33,fn=half,roll=4),p('33b',inside(IN2,dict(at=(-.75,.10),yaw=62,look=(.6,.0,.5),f='stern',R=HIP,gun=1,tail=False),(spw,heap(PI))),(.15,-3.1,1.55),(.12,.4,1.16),28,roll=-3),y=.46)
# ------------------------------------------------------------------ something to eat
SIT=lambda f='tired',look=(-.3,-2.2,.3),**q:(lambda S:S.sit('s','shrimp',Tr((-.32,SY,0)),0,z=.52,look=look,face=E(f),head=(0,0,0),spine=16,**{**dict(R=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14),L=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14)),**q}))
C2=.52; H3=heap((1.42,-.25,0),R=.42,H=.36); BY=(jester(-.98),)+five('nwjc')      # the Cheeto Clown has moved up for him
CUP=dict(R=H((.07,.40,-.12),(-.45,.9,.15),(-.3,.0,1),20),L=H((.07,.40,-.12),(-.45,.9,.15),(-.3,.0,1),20))
def hands(S,k=1.0,up=0.):
    """both his hands full of pastrami, and more of it falling out of his mouth"""
    M=(S.A['c'].grip('Right',0).translation+S.A['c'].grip('Left',0).translation)/2; r=random.Random(7); meat([M+V((r.uniform(-.11,.11),r.uniform(-.07,.05),.035+.014*i)) for i in range(15)],1.25*k)(S)
def falls(S): m=V(S.A['c'].mouth(0)); meat([m+V(q) for q in((-.02,-.10,-.05),(.06,-.17,-.12),(-.08,-.20,-.17),(.03,-.25,-.25),(-.05,-.28,-.33))],1.0)(S)
def gift(f='calm',look=(.12,.25,1.05),cf=dict(gape=.6),cl=(-.2,-2.6,1.2),x=(),**q):
    def g(S): SIT(f,look,**q)(S); cyc(C2,look=cl,f=cf,cane=0,**CUP)(S); hands(S); [h(S) for h in x]
    return g
two('34',p('34a',inside(dict(poles=(),ads=0),None,(SIT(),cyc(C2),H3)+BY),(.95,-1.95,1.95),(.24,.45,.84),30,roll=-5),p('34b',inside(dict(poles=()),None,(SIT('tired'),cyc(C2,look=(-.6,.0,1.25),f=dict(gape=.6),cane=0,**CUP),spit('c',((-.05,-.11,-.05),(-.14,-.17,-.10),(-.10,-.22,-.20),(-.20,-.26,-.28),(-.06,-.28,-.32)),1.1),specks('c',40,(-.5,-1,-.4)))),cam=cu('c',-10,2,1.25,33,up=-.20,side=-.10,roll=4)),y=.52)
full('35',p('35a',inside(dict(poles=(),ads=0),None,(gift(x=(falls,)),)+BY),(.12,-2.35,1.24),(.12,.7,1.12),50,roll=0))
def cuh(bpy,R): c=(R.S.A['c'].grip('Right',0).translation+R.S.A['c'].grip('Left',0).translation)/2; put(R,c+V((-.10,-.74,.40)),c+V((-.06,.0,.12)),33,-5)
three('36',p('36a',inside(dict(poles=(),ads=0),None,(gift('calm',(.42,.1,.95),dict(gape=.3)),)),cam=cuh),p('36b',inside(dict(poles=(),ads=0),None,(gift('talk',(.5,.3,1.40),dict(smile=.3),cl=(-.3,.1,1.3)),)+BY),(.10,-1.95,1.34),(.10,.7,1.46),35,roll=3),p('36c',inside(dict(poles=(),ads=0),None,(gift('calm',(.55,-.35,1.32),dict(shock=1.6,gape=.8),cl=(.1,-1.6,1.25),x=(falls,)),)),cam=cu('c',-4,0,1.0,38,up=.07,roll=-3)),y=(.36,.68))
full('37',p('37a',tun(dict(x0=-22,x1=9.5,poles=(),ends=1,ads=1),None,(outhole(-.74,1.),)),(3.3,-4.3,.45),(-1.6,-1.4,1.95),26,roll=7))
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',1.)
for q in('1a','1b','2a','2b','3a'): P[q]['sky']=0.
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS={k:v for k,v in P.items() if v['s']}
if __name__=='__main__': print(' '.join(PANELS))
