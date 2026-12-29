"""SHELL GAME, chapter 14: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
In a stand-off Shrimp Detective is on the left and the frogs are on the right; in the frogs' dreams the frog is on the left. Dreams and the memory of chapter 2 are on black paper."""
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
BK=dict(bg='black')
L_=lambda y=-1.3:(0,y,1.55)
# ------------------------------------------------------------------ cover, and a meeting
full('00',p('0a',cover,(0,-7.2,1.15),(0,0,1.42),76,ground='black',halo=10,roll=-3))
two('01',p('1a',den(top='bread',face='calm',b=dict(face='talk',**TABLE)),(-1.0,2.7,2.15),(-.20,-1.0,1.28),30,roll=-3),p('1b',den(top='bread',face='calm',b=dict(face='talk',**TABLE)),cam=cu('b',10,-5,.98,40,up=.02,roll=4)),y=.60)
two('02',p('2a',den(look=(0,1.8,1.6),face='shock',h=dict(aim=(0,-1.2,1.35),face='stern'),b={**SIDE['b'],**UP},d={**SIDE['d'],**UP},g={**SIDE['g'],**UP},k={**SIDE['k'],**UP}),(-3.2,.15,1.35),(.2,.27,1.36),21,roll=-5),p('2b',den(who='',pile='bdgk',tops=0),(-1.0,1.9,1.75),(-.32,-.70,1.02),34,roll=3),y=.52,**BK)
three('03',p('3a',den(k=dict(face='sad')),cam=cu('k',-14,2,.86,42,up=.05,roll=-3)),p('3b',den(d=dict(face='shutf',R=H((.10,.34,.20),(-.75,.1,.65),(-.3,-1,.1),22),L=REST['L'])),cam=cu('d',14,-3,.90,42,up=.02,roll=4)),p('3c',den(b=dict(look=(-.78,-1.3,1.6),face='talk',L=H((.40,.12,.10),(.9,.2,0),(0,0,-1),10)),g=dict(look=(.74,-1.3,1.6),face='croak')),(-.05,.55,1.62),(-.05,-1.45,1.50),36,roll=-3))
three('04',p('4a',den(b=dict(face='talk',lean=(12,0),**TABLE)),(.55,.75,1.05),(.66,-1.35,1.42),34,roll=5),p('4b',den(look=(-1.45,-1.12,1.6),k=dict(look=(.74,-1.4,1.6),face='smile',R=H((.20,.22,.22),(.1,.2,1),(0,1,0),20))),cam=cu('k',-20,0,.92,42,up=.04,roll=-4)),p('4c',den(b=dict(look=(-1.45,-1.12,1.6),face='slit')),cam=cu('b',26,-2,.70,46,up=.09,roll=3)),y=(.42,.72))
three('05',p('5a',den(look=(0,-1.2,1.6),d=dict(look=(.74,-1.4,1.6),face='talk',R=H((.30,.24,-.06),(.7,.6,.3),(0,.2,1),8)),b=dict(look=(0,-1.28,1.6))),(-.20,.62,1.60),(.28,-1.40,1.48),36,roll=-4),p('5b',den(b=dict(look=(-1.,2,1.5),face='wide')),cam=cu('b',18,0,.52,50,up=.16,roll=4)),p('5c',den(k=dict(look=(0,-1.28,1.6),face='talk'),d=dict(at=(-.62,-1.34),yaw=200,look=(-1.45,-1.1,1.6),face='half')),(-1.05,.45,1.62),(-1.05,-1.25,1.50),36,roll=-3),y=(.40,.62))
full('06',p('6a',onebullet,(.35,-3.6,.30),(0,0,.62),66,ground='black',halo=0,fgx=('bag',),roll=-7),**BK)
full('07',p('7a',den(face='dream',look=(-.05,1.3,1.95),b=dict(at=(.44,-1.30),**DREAMY),d=dict(at=(.05,-1.02),**DREAMY),g=dict(at=(-.36,-1.42),**DREAMY),k=dict(at=(-.64,-1.00),yaw=190,**DREAMY)),(-.08,.95,1.50),(-.10,-1.3,1.50),47))
# ------------------------------------------------------------------ the small one's dream
OF=(.55,.52,1.22); TF=(0,.52,1.22)
three('08',p('8a',border(),(3.6,-2.3,1.62),(.15,-.35,1.22),38,roll=-3),p('8b',border(face='smile',o='half'),(1.75,-1.55,1.50),(.44,-.30,1.44),30,roll=4),p('9a',border(face='smile',o='shock',small=dict(aim=OF),oh=UP,extra=flies(OF,.55)),(3.3,-.45,1.35),(.45,-.22,1.32),30,roll=-6),y=(.40,.66),**BK)
two('09',p('9b',border(face='smile',o='yell',small=dict(aim=OF),oh=UP,extra=turn('o',1.30,OF,(0,.8,.1))),(3.0,.05,1.45),(.45,.05,1.05),30,roll=5),p('10a',border(small=dict(face='dream',look=(2.,-2.,1.9),**OVER),boss=dict(face='smile',nocase=1,**FOLD),officer=0,pile=1,extra=loaf),(2.60,-1.95,1.45),(.30,-.45,1.42),36,roll=-3),y=.44,**BK)
# ------------------------------------------------------------------ the dealer's
three('10',p('11a',game(d=dict(face='talk',R=SHOW),extra=deckinhand),(2.7,-.25,1.55),(0,-.38,1.38),30,roll=-3),p('11b',game(),cam=cu('o',18,0,.80,42,up=.05,roll=4)),p('11c',game(o='smile',d=dict(face='smile',gun=1,R=H((.20,.36,.08),(-.1,.3,1),(-1,0,0),62))),cam=cu('d',-24,-2,1.05,38,up=-.02,roll=-4)),y=(.40,.66),**BK)
two('11',p('12a',game(o='shock',d=dict(face='smile',aim=TF),oh=UP,extra=flies(TF,.6)),(2.75,-.35,1.35),(0,-.35,1.38),28,roll=-6),p('12b',game(o='yell',d=dict(face='smile',aim=TF),oh=UP,extra=turn('o',1.30,TF,(0,.8,.1))),(2.4,.20,1.45),(0,.25,1.08),28,roll=5),y=.42,**BK)
two('12',p('13a',game(victim=0,pile=1,d=dict(face='smile',look=(0,.6,.5),lean=(8,0),gun=1)),(2.6,.55,1.55),(0,-.10,.85),28,roll=-3),p('13b',game(victim=0,pile=1,d=dict(face='shut',**DREAMY)),cam=cu('d',-10,0,.85,42,up=.05,roll=4)),y=.60,**BK)
# ------------------------------------------------------------------ the big one's: one, a few, a whole department
BT_=dict(ground='black')
three('13',p('13c',beat(0),(0,-4.6,1.25),(0,0,1.16),58,roll=-3,**BT_),p('13d',beat(1),(.05,-4.6,1.0),(.05,0,1.0),37,roll=3,**BT_),p('13e',beat(2),(.42,-4.9,1.0),(.42,0,.98),44,roll=-4,exp=3.2,**BT_),y=(.34,.62),**BK)
full('14',p('14a',feast,(.35,-6.6,1.55),(.12,0,1.36),66,solid=1),**BK)
two('15',p('15a',den(look=(-.78,-1.5,1.6),face='wide',g=dict(look=(0,2,2.2),face='shut'),k=dict(look=(-.78,-1.5,1.6))),(-.40,1.25,1.60),(-.38,-1.35,1.48),32,roll=-3),p('15b',den(g=dict(face=dict(croak=1.4,smile=1.))),cam=cu('g',8,-3,.92,42,up=.02,roll=4)),y=.55)
# ------------------------------------------------------------------ the boss's
two('16',p('16a',nana(),(-.35,-3.9,1.25),(-.35,.5,1.02),52,roll=-2),p('16b',nana(b='smile'),cam=cu('b',-34,-6,.95,40,up=.02,roll=4)),y=.60,**BK)
NF=(.34,.62,.98); CATCH=dict(L=REST['L'],R=H((.05,.30,.12),(-.6,.6,.5),(-1,0,0),44))
def caught(s): LT.bullet(1.25,M=held(s,'o','Right',(0,-.05,.035))@Rx(-90)); s.PT['tip']=tuple(held(s,'o','Right',(0,-.02,.03)).translation)
three('17',p('17a',nana(b='smile',boss=dict(aim=NF),extra=flies(NF,.45)),(-.4,-3.0,1.15),(-.38,.55,1.12),32,roll=-5),p('17b',nana(n='fierce_' if 0 else 'calm',boss=dict(aim=NF),nh=CATCH,extra=caught),(.05,-.35,1.10),(.24,.62,1.03),44,roll=5),p('17c',nana(b='shock',boss=dict(aim=NF),nh=CATCH,extra=caught),cam=cu('b',-22,0,.75,44,up=.07,roll=-4)),y=(.42,.72),**BK)
three('18',p('18a',nana(b='wide',n='frown',boss=dict(R=REST['R'],L=REST['L']),nh=dict(L=H((.27,.05,-.20),(-.5,.2,-.6),(-.4,0,1),30,(1,-.3,0)),R=H((.10,.38,.10),(-.1,1,.3),(1,0,0),30,point=1))),cam=cu('o',16,-4,.75,40,up=.05,roll=-3)),p('18b',nana(b='sad',boss=dict(R=FOLD['R'],L=FOLD['L'],lean=(16,0))),(.75,.10,.70),(-1.0,.55,1.25),34,roll=5),p('18c',den(b=dict(face='sad',look=(0,2,1.3)),look=(.74,-1.4,1.6)),(.15,.75,1.62),(.12,-1.4,1.50),34,roll=-3),y=(.36,.66),**BK)
full('19',p('19a',eathim,(-.35,1.75,1.75),(-.22,-.95,1.28),40,roll=-3),**BK)
# ------------------------------------------------------------------ a gun, and a permit
three('20',p('20a',den(look=(-1.45,-1.1,1.6),k=dict(look=(.74,-1.4,1.6),face='talk'),d=dict(at=(-.55,-1.35))),cam=cu('k',-18,2,.86,42,up=.05,roll=-3)),p('20b',den(b=dict(face='smile',gun=1,R=H((.10,.42,.04),(-.7,.5,.5),(-.4,.6,.2),62),look=(-1.4,-1.1,1.5))),cam=cu('b',12,-3,1.05,38,up=-.04,roll=4)),p('20c',paper,(0,-2.4,1.2),(0,0,1.2),44,ground='black',halo=0,roll=-4,fgx=('badge',)),y=(.28,.55))
# ------------------------------------------------------------------ the theft
SNK=dict(b=dict(at=(.98,-2.05),yaw=172,**FOLD),d=dict(at=(.62,-1.55),yaw=172,lean=(16,0),**FOLD),k=dict(at=(1.45,-1.45),yaw=186,lean=(16,0),**FOLD),g=dict(at=(1.35,-2.45),yaw=182,**FOLD))
two('21',p('21a',office(who='bdgk',per=SNK),(4.1,-.35,1.95),(.3,-.62,.98),25,roll=-3),p('21b',office(),(1.05,-.55,1.30),(.02,.90,1.02),42,roll=4),y=.62)
three('22',p('22a',office(gun='open'),(.86,.98,1.26),(.40,.45,.86),40,roll=-4),p('22b',office(who='dk',per={**SNK,'d':dict(at=(.62,-.95),yaw=178,lean=(8,0),face='aa',**FOLD)},gun='open',tongue=dict(who='d')),(2.75,-.35,1.55),(.35,-.10,1.12),28,roll=3),p('22c',office(gun=4,who='d',per=dict(d=dict(at=(.62,-.95),yaw=178,face='aa',**FOLD)),tongue=dict(who='d',to=(.44,.22,1.06),b=1)),(1.35,.55,1.20),(.42,.22,1.0),42,roll=-5),y=(.32,.66))
three('23',p('23a',office(gun=0),(.55,.05,1.10),(.02,.95,1.02),40,roll=4),p('23b',office(sleep=0,gun='open',who='bdgk',look=(0,1.1,1.1),per=dict(b=dict(at=(.72,-1.35),yaw=176),d=dict(at=(.30,-.95),yaw=176,face=dict(shock=1.,oo=1.)),k=dict(at=(1.10,-.95),yaw=182),g=dict(at=(1.45,-1.45),yaw=184))),(.62,1.05,1.62),(.78,-1.1,1.48),30,roll=-4),p('23c',office(gun='shut',who='bdgk',look=(1.,-4,1.4),per=dict(b=dict(at=(.90,-2.1),yaw=10),d=dict(at=(.75,-1.45),yaw=10),k=dict(at=(1.30,-1.5),yaw=0),g=dict(at=(1.15,-2.5),yaw=0))),(4.1,-.3,1.65),(.15,-.55,1.05),25,roll=3),y=(.34,.66))
# ------------------------------------------------------------------ six bullets
three('24',p('24a',den(top='bullets',look=(0,-.35,.95),face='dream'),(-.30,1.15,1.62),(-.18,-1.0,1.22),31,roll=-3),p('24b',den(look=(.74,-1.4,1.6),k=dict(face='talk')),cam=cu('k',-14,0,.84,42,up=.05,roll=4)),p('24c',den(k=dict(look=(.74,-1.4,1.6)),b=dict(gun=1,R=H((.10,.36,.12),(-.7,.6,.4),(-.4,.5,.3),62),look=(-1.45,-1.1,1.6),face='slit')),cam=cu('b',20,-2,1.0,40,up=-.02,roll=-4)),y=(.46,.73))
full('25',p('25a',den(who='',h=dict(at=(0,3.0),look=(0,-1.3,1.5),face='stern',R=REST['R'],gun=0,tail=False)),(.14,.25,.65),(0,3.0,1.30),50,roll=-3))
three('26',p('26a',den(who='',h=dict(face='talk',gun=0)),cam=cu('h',-16,-2,.95,42,up=.03,roll=-3)),p('26b',den(look=(-1.,3,2.6),face='calm',k=dict(look=(.74,-1.4,1.6)),b=dict(look=(1.5,1,2.8))),(-.15,1.15,1.60),(-.34,-1.35,1.48),31,roll=3),p('26c',den(who='',h=dict(face='stern',gun=0)),cam=cu('h',-10,0,.62,46,up=.09,roll=-4)),y=(.36,.68))
BA=(0,1.6,1.30); BOSS2=dict(at=(.42,-1.30),yaw=176,aim=BA)
page('27',(.44,.40,[p('27a',den(look=(0,1.75,1.5),face='stern',b={**SIDE['b'],'aim':(0,1.6,1.32),'face':'slit'},d=SIDE['d'],g=SIDE['g'],k=SIDE['k'],h=dict(aim=(.42,-1.2,1.35),face='stern')),(-3.2,.15,1.40),(.2,.27,1.36),21,roll=-3)],[]),(.70,.70,[p('27b',den(who='',h=dict(face='stern')),cam=cu('h',-24,0,.40,50,up=.10,roll=4)),p('27c',den(b={**BOSS2,'face':'slit'}),cam=cu('b',26,0,.44,50,up=.15,roll=-4))],[(.52,.46)]),(1,1,[p('27d',den(b={**BOSS2,'face':'talk'},look=(0,2.2,1.5)),(-.55,.62,1.30),(.36,-1.25,1.46),34,roll=5)],[]))
# ------------------------------------------------------------------ six shots
CH=(.0,2.02,1.28); STAND=dict(at=(0,1.75),face='stern',R=REST['R'],gun=0)
two('28',p('28a',den(look=(0,2.2,1.5),face='dream',b={**BOSS2,'face':'yell'},extra=lambda s:LT.bullet(4.6,M=Tr((-.10,.42,1.10))@Rx(-90))),(-.42,1.30,1.22),(.18,-1.2,1.40),30,roll=-7),p('28b',den(who='',h=STAND,extra=lambda s:(LT.bullet(2.6,M=Tr((.30,1.25,1.08))@Rx(140)@Ry(20)),LT.button(Tr((.38,1.25,1.50))@Rx(60)@Rz(-25),4.6),s.PT.update(hit=(0,1.57,1.27)))),(-.80,.12,1.36),(.02,1.75,1.44),35,roll=5),y=.54)
three('29',p('29a',den(who='',h={**STAND,'look':(.0,1.3,.6),'lean':(6,0),'R':H((.03,.24,.02),(-.9,-.35,.1),(0,-1,0),62,point=1)}),(-.30,.70,.98),(.0,1.66,1.52),31,roll=-3),p('29b',den(who='',extra=lambda s:LT.button(Tr((.10,.98,.10))@Rz(30)@Rx(68),8.)),(.02,.35,.14),(.10,1.0,.10),40,roll=4),p('29c',den(look=(0,1.75,1.5),face='shock',b={**SIDE['b'],'aim':(0,1.6,1.32),'face':'yell'},d=SIDE['d'],g=SIDE['g'],k=SIDE['k'],h=STAND,extra=lambda s:[LT.bullet(2.4,M=Tr(q)@Rx(a)@Ry(b)) for q,a,b in(((0,-.1,1.33),-90,0),((.02,.6,1.31),-90,0),((-.16,1.32,1.62),60,30),((-.10,1.22,1.05),130,-40),((-.25,.95,.70),160,20))]),(-3.2,.15,1.36),(.2,.27,1.32),21,roll=-5),y=(.30,.58))
three('30',p('30a',den(b={**BOSS2,'face':'shock','look':(.42,-.8,1.4),'gun':1,'aim':None,'R':H((.16,.42,.14),(-.7,.6,.3),(-.3,.5,.4),62)}),cam=cu('b',14,-2,.95,40,up=.0,roll=4)),p('30b',den(look=(0,2.2,1.5),face='wide',b=dict(at=(.42,-1.30),gun=1,face='talk',R=HIPGUN,look=(.0,-1.2,1.62)),d=dict(at=(-.14,-1.34),look=(.4,-1.3,1.6)),h=STAND),(.95,-2.10,1.86),(-.02,1.2,1.38),30,roll=-3),p('30c',den(who='',h=STAND),cam=cu('h',-20,0,.72,44,up=.07,roll=4)),y=(.33,.66))
# ------------------------------------------------------------------ the button
PINCH=H((.10,.36,.10),(-.5,.5,.8),(-.7,.1,.2),40)
def bt(k=2.3,off=(.02,-.03,.07)): return lambda s:LT.button(held(s,'h','Right',off)@Rx(80),k)
def chamber(k,kind='button'):
    def f(s):
        C=s.cyl@Matrix.Scale(k,4) if 0 else s.cyl; q=C@Tr((.0205*math.cos(pi/2),.075,.0205))
        {'button':lambda:LT.button(q@Rx(-90),1.0),'chip':lambda:LT.chip(q@Rx(-90),.55),'crust':lambda:LT.slice_(q,.35,crust=1)}[kind](); s.PT['tip']=tuple(q.translation); s.PT['hole']=tuple(C.translation)
    return f
GUNUP=H((.06,.36,-.02),(-.85,.45,.15),(-.2,.5,.7),62); FEEDL=H((.10,.42,.14),(-.75,.5,-.1),(-.3,-.3,-.9),36)
three('31',p('31a',den(who='',h={**STAND,'lean':(38,0),'R':H((.18,.40,-.55),(-.1,.4,-1),(-.6,-.4,0),36),'look':(0,1.05,.1)},extra=lambda s:LT.button(Tr((.10,.98,.03))@Rx(35),7.)),(-2.3,.05,.55),(.05,1.30,.66),33,roll=-4),p('31b',onebutton,(0,-3.0,1.3),(0,0,1.2),50,ground='black',halo=9,roll=4),p('31c',gunshow('button'),(2.7,-2.1,2.1),(.02,0,1.42),50,ground='red',halo=9,roll=-4),y=(.40,.70))
LAUGH=dict(smile=1.4,gape=.85,blink=.85)
two('32',p('32a',den(look=(0,2.2,1.5),b=dict(at=(.56,-1.36),gun=1,R=HIPGUN,L=H((.02,.26,-.20),(-.9,.2,-.1),(0,-1,.1),16),face=LAUGH,lean=(-10,0)),d=dict(at=(.05,-1.20),face=LAUGH,R=H((.12,.52,.12),(-.1,1,.05),(0,0,-1),62,point=1),L=FOLD['L'],lean=(8,0)),g=dict(at=(-.52,-1.42),face=dict(LAUGH,croak=1.2),lean=(-12,0)),k=dict(at=(-1.02,-1.12),yaw=192,face=LAUGH,lean=(20,0))),(-.30,.85,1.18),(-.22,-1.30,1.40),30,roll=4),p('32b',den(who='',h=dict(aim=(-1.2,-1.0,1.35),face='stern',ext=.50)),(-.72,.45,1.22),(-.10,1.65,1.46),32,roll=-6),y=.44)
KH=(-.75,-.86,1.25)
two('33',p('33a',den(look=(0,1.75,1.5),face='shock',b={**SIDE['b'],'gun':1,'R':HIPGUN},d=SIDE['d'],g=SIDE['g'],k=dict(at=(-.75,-1.02),yaw=182,face='shock',**UP),h=dict(aim=KH,face='stern'),extra=lambda s:sling(s,0,None,KH,.45,'button',5.5)),(-3.0,.25,1.45),(-.2,.27,1.32),24,roll=-5),p('33b',den(look=(-.75,-1.,1.3),face='shock',b=dict(at=(.35,-1.35),gun=1,R=HIPGUN),d=dict(at=(-.12,-1.42)),g=dict(at=(-1.35,-1.55),yaw=196),k=dict(at=(-.75,-.98),yaw=182,look=(0,1.75,1.5),face='yell',**UP),extra=many(turn('k',1.32,KH,(0,-.8,.1),fly=110),lambda s:LT.button(Tr((-.72,-.62,1.33))@Rx(75)@Ry(20),4.))),(-.70,1.15,1.42),(-.52,-1.1,1.22),34,roll=4),y=.42)
three('34',p('34a',den(who='bdg',pile='k',look=(-1.5,-1.,.5),face='wide'),(-.95,1.45,1.70),(-.70,-1.1,.86),28,roll=-3),p('34b',den(who='bdg',look=(0,2.2,1.5),face='wide',d=dict(face='talk')),cam=cu('d',14,0,.80,42,up=.05,roll=4)),p('34c',hisgun,(0,-3.0,1.42),(-.36,0,1.36),50,ground='red',halo=9,roll=-6),y=(.42,.68))
# ------------------------------------------------------------------ a chip, and a crust
def pinch(kind,k=1.5): return lambda s:(LT.chip if kind=='chip' else LT.slice_)(held(s,'h','Right',(.02,-.03,.08))@Rx(80 if kind=='chip' else 0),k)
DH=(0,-1.12,1.30); GH=(-.76,-1.36,1.32)
three('35',p('35a',den(who='',h={**STAND,'R':PINCH,'look':(-.1,1.25,1.45)},extra=pinch('chip')),cam=cu('h',-16,-2,.95,42,up=-.02,roll=-3)),p('35b',den(who='bdg',look=(0,2.2,1.5),face='wide',d=dict(face='sad',L=H((.32,.24,-.10),(.6,.7,.2),(0,0,1),6),R=H((.32,.24,-.10),(.6,.7,.2),(0,0,1),6))),cam=cu('d',12,-2,.95,40,up=.0,roll=4)),p('35c',den(who='bdg',look=(0,-1.3,1.4),face='shock',pile='k',d=dict(face='yell',look=(0,2,1.6),**UP),extra=many(turn('d',1.32,DH,(0,-.8,.1)),lambda s:LT.chip(Tr((-.02,-.72,1.32))@Rx(70)@Ry(20),1.8))),(-.55,1.05,1.55),(-.30,-1.3,1.36),32,roll=-5),y=(.30,.56))
three('36',p('36a',gunshow('crust'),(.30,-3.6,1.50),(-.50,0,1.44),44,ground='red',halo=9,roll=-5),p('36b',den(who='bg',look=(0,2.2,1.5),g=dict(face=dict(croak=1.3)),pile='dk'),cam=cu('g',12,-2,.92,42,up=.02,roll=-4)),p('36c',den(who='bg',look=(-.7,-1.4,1.5),face='shock',pile='dk',g=dict(look=(0,2,1.6),face=dict(croak=1.5,gape=.6),**UP),h=dict(aim=GH,face='stern'),extra=many(turn('g',1.34,GH,(0,-.8,.1)),lambda s:LT.slice_(Tr((-.72,-.95,1.36))@Ry(25)@Rx(10),1.35,crust=1))),(-.62,2.75,1.80),(-.36,-1.2,1.28),31,roll=5),y=(.30,.56))
# ------------------------------------------------------------------ the permit
PER=H((.10,.42,.06),(-.4,.6,.8),(-.6,.5,.2),30)
def showpermit(w=.30): return lambda s:LT.permit(held(s,'b','Right',(.02,-.05,.10))@Rz(0),w)
three('37',p('37a',den(who='b',pile='dgk',look=(0,2.2,1.5),b=dict(at=(.52,-1.40),face='yell',L=UP['L'],R=PER),extra=showpermit()),(-.05,.85,1.55),(.38,-1.35,1.45),34,roll=-3),p('37b',den(who='',h=dict(look=(.1,1.0,1.45),face='half',gun=0,R=H((.27,.36,.205),(-.1,.3,1),(-.6,-.5,0),30)),extra=lambda s:LT.permit(held(s,'h','Right',(.02,-.06,.08))@Rz(-14),.24)),cam=cu('h',-22,3,.95,42,up=.0,roll=4)),p('37c',den(who='b',b=dict(face='wide',look=(0,2.2,1.5))),cam=cu('b',18,-1,.66,46,up=.10,roll=-4)),y=(.40,.70))
three('38',p('38a',den(who='b',pile='dgk',look=(0,2.2,1.5),b=dict(face='talk',**UP)),cam=cu('b',16,-2,.95,40,up=.02,roll=-3)),p('38b',den(who='',h=dict(R=H((.06,.38,-.02),(-.8,.5,.1),(-.2,.3,.9),62),look=(.02,1.30,1.22),face='calm')),(-.62,.65,1.70),(-.02,1.53,1.36),40,roll=4),p('38c',den(who='',h=dict(R=HIPGUN,look=(-.8,-1.,1.9),face='calm')),(-.85,.15,1.45),(-.04,1.75,1.58),40,roll=-3),y=(.32,.68))
def rolled(s):
    m=V(s.PT['gun']); a=V(s.PT['aim']); q=(m-a).normalized().to_track_quat('Y','Z').to_matrix().to_4x4(); LT.roll(Tr(m+(a-m).normalized()*.085)@q,.10,.012); s.PT['tip']=tuple(m+(a-m).normalized()*.05)
three('39',p('39a',gunshow('permit'),(.30,-3.6,1.50),(-.62,0,1.44),44,ground='red',halo=9,roll=5,fgx=('badge',)),p('39b',den(who='b',pile='dgk',look=(0,2.2,1.5),b=dict(face='sad',**UP)),(-.30,.85,1.45),(.35,-1.35,1.42),34,roll=4),p('39c',den(who='',h=dict(aim=(.7,-1.2,1.35),face='stern',ext=.50),extra=rolled),(.62,.35,1.24),(.06,1.65,1.48),32,roll=-6),y=(.32,.62))
BH=(.72,-1.28,1.28)
def nobottles(bpy,R):
    """the shelves behind his head are empty, so that the last face is clear"""
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('Sake1','Sake2','Label'): o.animation_data_clear(); o.hide_render=True
full('40',p('40a',den(who='b',look=(0,2.2,1.7),b=dict(face='yell',**UP),extra=turn('b',1.32,BH,(0,-.8,.1),n=520,fly=140)),(.18,1.05,1.40),(.70,-1.35,1.45),46,ground='red',halo=9,roll=-6))
full('41',p('41a',den(who='',pile='row',h=dict(at=(.02,-1.12),yaw=180,look=(0,2.5,1.62),face='stern',R=H((.24,.30,.20),(-.1,.25,1),(-1,0,0),62))),(-.02,1.75,1.30),(-.02,-.9,1.34),46,roll=-3,fn=nobottles))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
