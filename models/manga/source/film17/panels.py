"""SHELF LIFE, chapter 17: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
In the shop Shrimp Detective is on the left, the goods and the staff are on the right. In the parking lot he is on the left and Daniel is on the right."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
PRINT=DRAFT2=True
P={}
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0,M=None):
    """round the face of somebody. az, el in degrees, from the way that person faces; up: above the mouth; side: moves the aim across the picture"""
    def fn(bpy,R):
        a=R.A[who]; c=V(a.mouth(0)); T_=a.world(0).to_3x3(); Zv=V((0,0,1)); c=c+Zv*up; yaw=math.radians(a.d['yaw']+az); e=math.radians(el); d=V((math.sin(yaw)*math.cos(e),-math.cos(yaw)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Quaternion
    o=R.sc.camera; q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def near(key,at,lens=50,up=0,side=0.,roll=0):
    """round a place the scene wrote down, seen from `at` metres away from it"""
    def fn(bpy,R): c=V(R.S.PT[key]); put(R,c+V(at),c+V((0,0,up)),lens,roll,side)
    return fn
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R):
    if hasattr(R.S,'half'): R.S.R=R; R.S.half(R)
    R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    k={**getattr(scene,'pk',{}),**k}; P[id]=dict(s='X',t=0.,set={**getattr(scene,'env',{}),**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fn) if f]),**k); return id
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

from scenes import EGG13,A_,B_,Z2,CX,YL,OUT,DP,HP,LINE,DCAR
LK=dict(look=(.1,1.25,1.3))
KA=(.10,1.18,1.33); EA=(.93,1.16,1.26); SA=(.72,1.18,1.36)      # where the bullets go in
AT=dict(at=(-1.0,.30),yaw=72)
CB=lambda load=.3:cartby((-.62,-.62),-92,load)      # his own cart, in front of him; there is more spaghetti in it every time
def overgun(d=(-.28,1,.42),dist=.36,look=(-.022,-.05,.055),lens=62,roll=0):
    """with his eyes, over the grip onto the open cylinder (chapter 13)"""
    from mathutils import Quaternion
    def fn(bpy,R):
        M=R.S.gunM; q=M.to_3x3().normalized(); o=R.sc.camera; L=V(look); D=V(d).normalized(); o.rotation_mode='QUATERNION'; o.location=M@(L+D*dist); o.rotation_quaternion=(q@(-D).to_track_quat('-Z','Y').to_matrix()).to_quaternion()@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
    return fn
# ------------------------------------------------------------------ cover, and home
full('00',p('0a',cover,(.10,-4.1,1.5),(-.28,-.4,1.20),70,ground='black',halo=10,roll=-3))
HAND=H((.10,.52,.00),(-.05,1,.35),(-.5,.2,.5),30)
HOLD=H((.04,.36,-.34),(-.3,.5,.9),(-.6,-.6,.1),30)
two('01',p('1a',home(h=dict(face='calm',look=(1.12,.80,1.52)),w=dict(at=(1.12,.80),yaw=-50,face='talk',look=(.08,.80,1.6),R=HOLD),extra=listin('w',turn=24,off=(0,-.05,.12),w=.22)),(.62,-1.30,1.42),(.66,.80,1.34),31,roll=-4),p('1b',home(h=None,w=dict(at=(1.12,.80),yaw=-50,face='calm',look=(.4,-.3,1.5),R=H((.36,.36,.0),(.1,.5,1),(-.6,-.6,.1),30)),extra=listin('w',turn=8,off=(0,-.05,.13),w=.30)),cam=cu('w',2,-1,1.12,38,up=-.06,side=-.17,roll=4)),y=.54)
three('02',p('2a',home(w=dict(face='talk',R=H((.14,.38,.16),(-.1,.5,1),(-1,0,0),50,point=1))),cam=cu('w',20,-2,.95,40,up=.02,roll=-4)),p('2b',home(h=dict(face='talk')),cam=cu('h',48,-2,.95,42,up=.03,roll=4)),p('2c',home(h=dict(face='calm'),w=dict(face='talk')),(2.02,.02,1.78),(.42,.84,1.62),30,roll=-3),y=(.34,.67))
# ------------------------------------------------------------------ the market, seen across its parking lot, with the cart return on the way
TD=dict(at=(CX-1.0,-3.35),yaw=-60,look=(CX-1.9,-4.4,1.6)); HD=dict(at=(CX-2.45,-3.6),yaw=80,look=(CX-1.,-3.3,1.6))
full('03',p('3a',out(h=dict(at=(2.2,-9.6),yaw=172,look=(1,14,4.5),tail=False),t=dict(TD,face='bored'),n=6,front=1,row2=0),(3.0,-24,1.5),(.55,14,3.6),86,roll=-3))
three('04',p('4a',out(h=HD,t=dict(TD,face='bored',R=H((.22,.34,.0),(.1,1,.2),(0,0,-1),20))),(CX-1.9,-7.8,1.45),(CX-1.2,-2.4,1.62),36,roll=-3),p('4b',out(t=dict(TD,face='boredtalk',look=(CX-1.8,-5.6,1.6))),cam=cu('t',52,-3,.95,38,up=.03,roll=4)),p('4c',out(h=HD,t=dict(TD,face='bored')),(CX-2.7,-5.8,1.20),(CX-1.66,-3.2,1.66),31,roll=3),y=(.44,.70))
@env(**SHOP)
def rolling(s):
    SH.floor(); SH.shelves(-7,7,4,y=1.5); SH.shelves(-7,7,9,y=-3.6,face=1); SH.hang(('3','KETCHUP'),(1.6,.3,2.85)); push(s,'h','shrimp',(-.9,-.25),82,look=(5,-.5,1.5),face='stern',clip='37_01',t0=.62)
@env(**SHOP)
def longaisle(s):
    SH.floor(); [SH.shelves(-7,7,4+i,y=y,face=f) for i,(y,f) in enumerate(((1.7,-1),(-1.7,1)))]
    push(s,'h','shrimp',(-3.2,0),90,look=(6,0,1.5),face='stern')
two('05',p('5a',rolling,(-.1,-3.1,1.25),(-.05,.4,1.22),30,roll=-4),p('5b',longaisle,(1.4,.0,.55),(-3.2,0,1.18),30,roll=5),y=.56)
# ------------------------------------------------------------------ ketchup
three('06',p('6a',aisle(h=dict(at=(-.42,.60),yaw=118,look=KA,face='slit',lean=(14,0)),both=0),(1.10,.10,1.40),(-.05,.98,1.42),30,roll=-4),p('6b',aisle(h=None,both=0,sign=0),(.04,-.12,1.34),(.08,1.2,1.15),36,roll=3),p('6c',aisle(h=dict(AT,**LK)),cam=cu('h',30,-4,1.0,42,up=.0,roll=-4)),y=(.36,.70))
three('07',p('7a',aisle(h=None,both=0,sign=0),(.90,-.22,1.36),(.76,1.2,1.16),34,roll=3),p('7b',aisle(h=dict(at=(-.35,.42),yaw=120,look=(.72,1.2,1.2),face='slit',lean=(12,0))),(1.35,.55,1.45),(-.25,.55,1.50),38,roll=-4),p('7c',aisle(h=None,both=0,sign=0,hot='ab'),(.42,-.02,1.10),(.42,1.2,1.07),34,roll=-2),y=(.38,.66))
two('08',p('8a',aisle(h=dict(at=(-.42,.60),yaw=118,look=KA,face='slit',lean=(24,0)),hot='a'),(1.18,.55,1.40),(-.12,.94,1.42),42,roll=-4),p('8b',aisle(h=None,both=0,sign=0,hot='a',wet=1),(.03,.70,1.31),(.10,1.2,1.285),58,roll=5),y=.44)
KH=(.045,1.215,1.255)
full('09',p('9a',aisle(shot='A',hot='a',h=dict(at=(-.98,.66),yaw=102,look=KH,aim=KH,face='stern',tail=False),both=0,extra=halfthing(lambda:SH.ketchup(A_,.66),Z2+.075,KH,(1.,-.5,.25),n=80,fly=60,fl=(.08,.34),fringe=16)),(.52,-.42,1.26),(-.27,.95,1.31),31,roll=-7))
three('10',p('10a',aisle(shot='a',h=dict(AT,look=(1.7,.2,1.6),gun=1),t=dict(face='boredtalk',at=(1.25,.15),R=STOP)),(.18,-2.35,1.50),(.18,.6,1.42),33,roll=-3),p('10b',signscene2,(.06,-2.45,1.66),(.04,.3,1.70),38,roll=2),p('10c',aisle(shot='a',h=dict(AT,yaw=85,look=(1.7,.2,1.6),face='talk',gun=1)),cam=cu('h',-24,-2,.9,42,up=.03,roll=-4)),y=(.32,.72))
two('11',p('11a',signscene3,(-.16,-1.95,1.50),(-.20,.3,1.60),33,roll=-2),p('11b',aisle(shot='a',h=dict(AT,yaw=85,look=(1.7,.2,1.6),face='slit')),cam=cu('h',-10,0,.60,42,up=.07,roll=3)),y=.60)
SC_=H((.04,1.04,1.20),(.75,.75,.05),(0,0,1),14,(.2,-.4,-1),world=1)
AT2=(-.60,.60); CARTA=cartby((-.15,.80),-90,0); CARTB=cartby((.47,.80),-90,.22)      # page 151 and 155: he stands where he stood, and the cart is under the thing he shot
two('12',p('12a',aisle(shot='a',both=0,h=dict(at=AT2,yaw=122,look=(.6,-.2,1.5),face='bored',R=SC_,lean=(8,0),tail=False),extra=many(CARTA,scoop)),(.85,-.55,1.80),(-.14,.86,1.20),32,roll=-4),p('12b',aisle(shot='A',h=dict(at=AT2,yaw=110,look=(.10,.85,.95),face='bored',lean=(8,0),L=H((-.12,1.10,1.20),(.9,.3,.05),(0,0,1),14,(.2,-.4,-1),world=1)),extra=many(cartby((-.15,.80),-90,.16),offshelf(.12))),(.55,-1.25,1.72),(-.08,.80,1.10),33,roll=4),y=.52)
# ------------------------------------------------------------------ eggs
two('13',p('13a',aisle('eggs',h=None,both=0,sign=0),(.0,.10,1.38),(.08,1.2,1.13),36,roll=-3),p('13b',aisle('eggs',h=None,both=0,sign=0),(.98,.36,1.72),(.66,1.2,1.15),37,roll=4),y=.46)
three('14',p('14a',aisle('eggs',h=None,both=0,sign=0,hot='b'),(.60,.34,1.12),(.63,1.12,1.00),40,roll=-3),p('14b',aisle('eggs',hot='b',h=dict(AT,look=(.7,1.2,1.2),face='slit')),cam=cu('h',22,-2,.62,46,up=.08,roll=4)),p('14c',aisle('eggs',hot='b',h=dict(AT,at=(-.55,.42),look=(.9,1.2,1.2),face='stern',gun=1)),cam=cu('h',-18,-6,.95,42,up=.03,roll=-4)),y=(.32,.64))
three('15',p('15a',aisle('eggs',shot='x',hot='b',both=0,h=dict(at=(-.62,.70),yaw=100,look=EGG13,aim=(EGG13[0]-.05,EGG13[1]-.05,EGG13[2]+.05),face='stern',tail=False),extra=many(halfegg,hit((EGG13[0]-.045,EGG13[1]-.03,EGG13[2]+.045)))),(1.45,.50,1.44),(.38,1.21,1.34),27,roll=-5),p('15b',aisle('eggs',shot='B',h=None,t=dict(face='boredtalk',at=(1.25,.15),R=STOP)),cam=cu('t',20,-2,.98,40,up=.03,roll=3)),p('15c',aisle('eggs',shot='B',h=dict(at=(.02,.56),yaw=112,look=(.72,.85,.95),face='bored',lean=(8,0),L=H((.44,.98,1.16),(.9,.3,.05),(0,0,1),14,(.2,-.4,-1),world=1)),extra=many(CARTB,offshelf(.74,.15))),(1.25,-1.62,1.90),(.42,.80,1.22),32,roll=-3),y=(.44,.68))
# ------------------------------------------------------------------ buy one, get one free
HIM=dict(at=(-1.72,-.75)); HISCART=cartby((-1.28,-.75),-90,1.)      # his cart is in front of him, full of the spaghetti he had to pay for
page('16',(.58,.54,[p('16a',beans(h=dict(HIM,yaw=86,look=(.55,-.2,2.0),face='think'),t=dict(at=(1.95,-.55),yaw=-60,face='bored',look=(-1.35,-.35,1.6)),sign=2,extra=many(HISCART,lambda s:s.PT.update(head=(-1.80,-.75,2.30)))),(-.05,-4.6,1.25),(.0,.2,1.42),31,roll=-3)],[]),(1,1,[p('16b',beans(h=dict(at=(-.78,-.95),yaw=72,look=(.4,-.95,1.62),face='talk'),t=dict(at=(.42,-.95),yaw=-72,look=(-.78,-.95,1.6),face='boredtalk'),sign=2),(-.18,-2.62,1.55),(-.16,-.95,1.66),34,roll=3)],[]))
PA=(.05,.05,1.05)
page('17',(.38,.34,[p('17a',beans(h=dict(look=(2.1,-.2,1.6),face='talk')),cam=cu('h',-26,-2,.86,42,up=.04,roll=-3)),p('17b',beans(t=dict(face='boredtalk')),cam=cu('t',24,-2,.86,42,up=.04,roll=4))],[(.53,.49)]),(1,1,[p('17c',beans(sign=0,h=dict(yaw=80,look=PA,aim=PA,face='stern')),(-.35,-2.7,1.25),(-.32,0,1.42),30,roll=-5)],[]))
two('18',p('18a',beans(h=None),(-.05,-2.5,1.05),(.05,.4,.92),36,roll=4),p('18b',beans(h=dict(yaw=80,look=PA,aim=PA,face='slit')),cam=cu('h',-16,-3,.80,42,up=.05,roll=-3)),y=.54)
page('19',(.52,.46,[p('19a',beanwoman,(-.16,-1.42,1.40),(.03,0,1.44),31,ground='white',halo=9,fgx=('can_',),roll=4)],[]),(.70,.74,[p('19b',beans(h=dict(yaw=80,look=(-.2,-3,1.5),aim=PA,face='stern')),cam=cu('h',-40,-4,.72,44,up=.06,roll=-5))],[]),(1,1,[p('19c',hisgun(5,nxt=1),cam=overgun(dist=.27,look=(-.045,-.05,.040),roll=-6))],[]))
full('20',p('20a',beans(sign=0,hit=(3,9,11,17,21,23,30),h=dict(at=(-1.5,-.35),yaw=78,look=PA,aim=PA,face='stern',tail=False)),(.10,-3.1,.75),(-.40,.0,1.50),33,roll=-8))
page('21',(.27,.33,[p('21a',beans(h=dict(at=(-1.5,-.45),yaw=78,look=PA,face='stern'),whole=2,bigc=0,extra=empties((-1.28,-.72))),(-1.35,-1.75,.42),(-1.30,-.55,.24),34,roll=-5)],[]),(1,1,[p('21c',beans(h=dict(at=(-1.5,-.45),yaw=78,look=PA,aim=PA,face='stern'),whole=2,bigc=0),(-.15,-3.1,1.05),(-.30,.0,1.36),33,roll=-6)],[]))
full('22',p('22a',beans(whole=0,bigc=0,h=dict(at=(-1.55,-.55),yaw=60,look=(.6,.3,1.9),face='stern',gun=1),t=dict(at=(2.25,-.45),face='boredtalk',look=(-1.4,-.5,1.5)),extra=wave),(.35,-4.9,.55),(.40,.3,1.86),34,roll=-4))
# ------------------------------------------------------------------ aisle nine
two('23',p('23a',towerin,(-.10,-4.5,.95),(-.20,.3,1.62),31,roll=-3),p('23b',aisle('spag',h=None,both=0,sign=0,hot='ab'),(.02,-.45,1.34),(.06,1.2,1.20),31,roll=3),y=.62)
three('24',p('24a',aisle('spag',h=dict(AT,look=(.7,1.2,1.2),face='slit')),cam=cu('h',26,-3,.62,44,up=.07,roll=4)),p('24b',aisle('spag',h=dict(AT,look=SA,aim=SA,face='stern'),shot='B',extra=halfthing(lambda:SH.spagbox(B_,1.,big=1),Z2+.24,SA,(1.,-.5,.2),n=240,fly=70)),(-.62,-1.45,1.16),(-.20,1.0,1.46),32,roll=4),p('24c',aisle('spag',shot='b',h=dict(AT,yaw=80,look=(1.7,.2,1.6),gun=1),t=dict(face='boredtalk',look=(.8,1.,.9))),(.45,-2.4,1.45),(.45,.6,1.36),30,roll=3),y=(.30,.66))
GD=dict(at=(1.05,.05),yaw=-78,look=(-1.,.3,1.6))
FULLCART=towercart((-.86,.02),-90); HT=dict(at=(-1.30,.05),yaw=88,look=(1.,.1,1.6),L=H((-.02,.40,-.24),(0,1,0),(0,0,-1),40),R=H((-.02,.40,-.24),(0,1,0),(0,0,-1),40))
three('25',p('25a',aisle('spag',shot='b',h=dict(AT,yaw=85,look=(1.7,.2,1.6),face='talk',gun=1)),cam=cu('h',-22,-2,.85,42,up=.04,roll=-4)),p('25b',aisle('spag',shot='b',h=None,g=dict(at=(.75,.15),yaw=-30,look=(-1.,-1.4,1.6),face='talk',R=H((.17,.17,.12),(-.3,.1,1),(-.6,-.5,.1),48,(1,-.2,-.8))),extra=radio),cam=cu('g',48,-3,.92,42,up=.02,roll=-3)),p('25c',aisle('spag',shot='b',h=HT,g=dict(GD,face='talk',R=STOP),extra=FULLCART,calm=1),(-.10,-3.1,1.50),(-.10,.4,1.36),29,roll=3),y=(.29,.59))
three('26',p('26a',aisle('spag',shot='b',h=dict(HT,face='sad',look=(-.2,-.3,1.9)),extra=FULLCART),(-1.45,-1.75,1.60),(-.80,.1,1.42),34,roll=-4),p('26b',aisle('spag',shot='b',h=None,t=dict(at=(1.5,.2),face='boredtalk',R=H((.26,.30,-.10),(.4,.7,.3),(0,0,1),8))),cam=cu('t',26,-2,.98,40,up=.02,roll=-3)),p('26c',escort(),(-3.55,-.45,1.25),(.2,-.20,1.16),40,hide=('aisle','wire'),roll=-4),y=(.27,.50))
two('27',p('27a',till(t=dict(face='bored')),(.35,-4.4,1.45),(.30,.2,1.36),31,roll=-3),p('27b',till(n=dict(face='smile',look=(.5,-1.6,1.45))),(-.75,-1.55,1.42),(-.80,.1,1.14),38,roll=4),y=.62)
# ------------------------------------------------------------------ outside
LST=H((.16,.32,-.30),(-.2,.6,.9),(-.8,.2,0),30)
two('28',p('28a',out(h=dict(at=(0,11.6),yaw=0,look=(.0,10.6,1.0),face='sad',R=LST),extra=listin('h',w=.20)),(-.5,7.0,.95),(-.05,14,1.75),50,roll=-3),p('28b',out(h=dict(at=(0,11.6),yaw=8,look=(.1,10.,1.1),face='sad',R=LST),extra=listin('h',w=.20)),cam=cu('h',-14,2,1.08,42,up=-.06,roll=4)),y=.58)
D0=dict(at=(2.6,-7.6),yaw=150,look=(CX,-3,1.4)); DC=dict(far=.46)
three('29',p('29a',out(h=dict(look=(2.6,-7.,1.4),face='calm',yaw=15),d=D0,dcart=DC,n=13,row2=0),(-1.9,13.0,1.9),(3.75,-5.5,1.05),66,roll=-3),p('29b',out(d=dict(D0,look=(CX,-3,1.6),face='think'),dcart=DC,n=13),cam=cu('d',-24,-2,.95,40,up=.03,roll=4)),p('29c',out(d=dict(D0,look=(1.0,-9.6,1.2),face='think'),dcart=DC,n=13,extra=lambda s:LO.car((.6,-9.6),90,0)),(3.0,-12.2,1.6),(3.0,-4,1.12),34,roll=-3),y=(.40,.66))
full('30',p('30a',out(d=dict(at=(CX-.4,-7.0),yaw=176,look=(CX,3,1.5),face='smile',clip='37_01',t0=.62),dcart=DC,n=13,row2=0,extra=lambda s:LO.car((CX-.9,-11.2),180,0)),(CX-3.6,-16.5,7.6),(CX-.5,-7.6,0),44,roll=-3))
HC=dict(at=(CX,YL-.50),yaw=180,look=(CX,2,1.3))
three('31',p('31a',out(d=dict(HC,face='smile',lean=(8,0)),dcart=DC,n=13),(CX-3.4,-3.9,1.35),(CX-.1,-2.0,1.02),32,roll=-4),p('31b',out(d=dict(at=(CX,-3.7),face='proud',**DREAMY)),cam=cu('d',22,-3,.95,42,up=.0,roll=4)),p('31c',out(h=dict(face='calm',yaw=15)),cam=cu('h',-20,-2,.95,42,up=.02,roll=-3)),y=(.40,.70))
# ------------------------------------------------------------------ the wind, and half a foot
WALK=dict(at=(CX-.25,-5.0),yaw=-6,look=(CX-1.0,-10,1.4),face='smile',clip='37_01',t0=.62,R=H((.26,.12,-.40),(.1,.4,-1),(-1,.1,0),26),L=H((.26,.02,-.42),(.1,-.1,-1),(-1,.1,0),26))
LV=lambda s:leaves((CX-.2,-2.2,1.2),n=34,k=2.4)(s)
WHEEL=dict(hide=('corralbar','csign'))
page('32',(.40,.34,[p('32a',out(d=WALK,n=14,mycar=1,row2=0,doors=0),(CX+1.9,-9.0,1.35),(CX-.45,-4.4,1.22),36,roll=-3)],[]),(.66,.70,[p('32b',out(d=dict(WALK,at=(CX-.3,-5.6)),extra=LV,mycar=1,row2=0),(CX-4.6,-3.9,1.40),(CX,-3.45,1.05),27,roll=4)],[]),(1,1,[p('32c',out(o=0,cars=0,front=0),(CX-1.02,LINE+.02,.30),(CX-.2,LINE+.02,.085),40,**WHEEL),p('32d',out(o=OUT,cars=0,front=0),(CX-1.02,LINE+.02,.30),(CX-.2,LINE+.02,.085),40,**WHEEL)],[(.5,.5)]))
full('33',p('33a',out(h=dict(face='stern',yaw=20,look=(1.2,2,1.5),lean=(8,0))),cam=cu('h',-4,-3,.36,48,up=.125,roll=-6),ground='red',halo=0))
BROKE=dict(at=(-.50,11.7),yaw=34,look=(.1,10.4,.75),face='sad',lean=(20,0))      # he has broken down: bent over, he looks at the ground
three('34',p('34a',out(h=BROKE,g=dict(at=(.66,12.0),yaw=-50,look=(-.5,11.7,1.5),face='talk',R=PALMUP)),(.15,9.0,1.50),(.05,12.2,1.42),36,roll=3),p('34b',hisgun(6,day=1,nxt=1),cam=overgun(dist=.30,look=(-.045,-.05,.040),roll=6)),p('34c',out(h=dict(yaw=14,look=(.3,8.,1.75),face='broken',R=GUNUP,gun=1),extra=weep),cam=cu('h',-5,4,.74,42,up=.045,roll=-6)),y=(.34,.60))
DT=(DP[0],DP[1]+.12,1.25); GONE={**WALK,'at':DP}; SEVEN=tuple((DP[0]-.07+x,DP[1]+.12,z) for x,z in((0,1.66),(-.20,1.40),(.19,1.36),(.0,1.18),(-.13,.92),(.14,.66),(-.12,.36)))      # all seven go into him
full('35',p('35a',out(o=OUT,row2=0,cars=0,mycar=1,h=dict(at=(CX-1.9,-.6),yaw=8,look=DT,aim=DT,face='stern',tail=False),d=GONE,extra=hit(*SEVEN)),(CX-3.65,1.25,1.72),(CX+.55,-5.5,1.25),44,hide=('bollard',),roll=-6))
two('36',p('36a',out(o=OUT,row2=0,h=dict(at=(CX-2.4,3.4),yaw=12,look=DT,aim=DT,face='stern',tail=False),d=dict(at=DP,yaw=-6,look=(CX-1,-10,1.5),face='wide',**UP),extra=turn('d',3.,(DP[0]+.1,DP[1]+.15,1.25),(.2,-1,.2),n=760,fly=120)),(CX+.55,-9.0,.42),(DP[0]+.10,DP[1],1.18),38,roll=-5),p('36b',out(o=OUT,row2=0,extra=slump),(CX+.55,-8.4,.60),(DP[0]+.05,DP[1],.55),36,roll=4),y=.62)
OX,OY=DP[0]-CX,DP[1]+4.1      # everything round the heap moves with it
two('37',p('37a',out(o=OUT,extra=dheap,mycar=1,row2=0),(CX-3.3+OX,-4.6+OY-.7,1.35),(CX+OX,-3.1+OY,.72),32,roll=-3),p('37b',out(h=dict(at=(-1.3,9.6),yaw=-62,look=(-6,7,1.6),clip='37_01',t0=.62),doors=0),(-1.2,5.0,1.05),(-.9,14,1.95),32,roll=4),y=.54)
# ------------------------------------------------------------------ there is a unicorn
two('38',p('38a',out(doors=1),(.0,8.2,.75),(0,14,1.55),36,roll=-4),p('38b',out(doors=1,extra=uni(at=(0,9.6),yaw=0,pose='gallop',ph=.30,bill=0)),(-1.7,4.4,.55),(.05,9.6,1.65),29,roll=5),y=.34)
US=dict(at=(CX-2.15+OX,-4.15+OY),yaw=78)
two('39',p('39a',out(o=OUT,row2=0,extra=many(dheap,uni(at=(CX-2.9+OX,-3.2+OY),yaw=66,pose='gallop',ph=.30,bill=0),tears(.05,(.16,),('eyeR',)))),(CX+.4+OX,-8.3+OY,.35),(CX-1.25+OX,-3.6+OY,1.30),29,roll=-4),p('39b',out(o=OUT,row2=0,front=0,extra=many(dheap,uni(**US,neck=2,head=-6,bill=0),tears(.026,(.075,.19,.33),('eyeR',)),lambda s:s.PT.update(uf=tuple((s.A['u'].eyeL+s.A['u'].eyeR)/2)))),cam=near('uf',(.75,-1.15,-.05),44,-.10,roll=4)),y=.52)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q['face']={'Skin_todd':0.,'Skin_nana':0.,'Skin_daniel':.34,'Skin_guard':0.,'Skin_beans':0.}; q['fgx']=(*q.get('fgx',()),'cartpart','ketchup','eggs','spagbox','tag','list','ubill','fedora','can','Cart','listpay','radio','eggs13','can_','shell'); q['fgr']=('ketchup','eggs','spagbox','tag','listr')
PANELS=P
if __name__=='__main__': print(' '.join(P))
