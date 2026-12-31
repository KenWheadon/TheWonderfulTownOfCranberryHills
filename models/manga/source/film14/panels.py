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
# ------------------------------------------------------------------ Dart's dream, one page
OF=(.55,.52,1.22); TF=(0,.52,1.22)
page('08',(.37,.33,[p('8a',border(face='smile'),(3.5,-2.2,1.62),(.15,-.35,1.26),37,roll=-3)],[]),(.68,.71,[p('8b',border(face='smile',o='shock',small=dict(aim=OF),oh=UP,extra=flies(OF,.62)),(3.3,-.30,1.35),(.50,-.10,1.30),39,roll=-5),p('8c',border(face='smile',o='yell',who='k',small=dict(aim=OF),oh=UP,extra=turn('o',1.30,OF,(0,.8,.1))),(3.0,.25,1.45),(.45,.42,1.10),34,roll=4)],[(.53,.47)]),(1,1,[p('8d',border(small=dict(face='dream',look=(2.,-2.,1.9),**OVER),boss=dict(face='smile',nocase=1,**FOLD),officer=0,pile=1,extra=loaf),(2.75,-2.05,1.45),(.30,-.45,1.62),33,roll=-3)],[]),**BK)
# ------------------------------------------------------------------ Lime's, one page
page('09',(.37,.33,[p('9a',game(d=dict(face='talk',R=SHOW),extra=deckinhand),(2.7,-.25,1.55),(0,-.38,1.50),29,roll=-3)],[]),(.68,.71,[p('9b',game(o='smile',d=dict(face='smile',gun=1,R=H((.20,.36,.08),(-.1,.3,1),(-1,0,0),62))),cam=cu('d',-24,-2,1.15,34,up=-.04,roll=-4)),p('9c',game(o='yell',d=dict(face='smile',aim=TF),oh=UP,extra=turn('o',1.30,TF,(0,.8,.1))),(2.5,.20,1.45),(0,.10,1.12),27,roll=5)],[(.45,.39)]),(1,1,[p('9d',game(victim=0,pile=1,d=dict(face='smile',look=(0,.6,.5),lean=(8,0),gun=1)),(2.7,.55,1.55),(0,-.02,.72),27,roll=-3)],[]),**BK)
# ------------------------------------------------------------------ Rock Salt's: one, three, all of them, and their car
BT_=dict(ground='black')
page('10',(.35,.32,[p('10a',beat(0),(-.12,-4.8,1.25),(-.12,0,1.12),50,roll=-3,**BT_),p('10b',beat(1),(0,-4.6,1.0),(0,0,.36),125,roll=3,**BT_)],[(.64,.60)]),(.64,.67,[p('10c',beat(2),(.08,-4.8,1.25),(.08,0,1.12),47,roll=3,**BT_),p('10d',beat(3),(0,-4.8,1.35),(0,-.05,.34),84,roll=-3,**BT_)],[(.62,.58)]),(1,1,[p('10e',beat(4),(.30,-4.8,1.15),(.30,0,1.12),46,roll=-3,**BT_),p('10f',beat(5),(1.45,-6.6,1.35),(1.45,0,.95),36,roll=3,fgr=('veh','car'),**BT_)],[(.51,.47)]),**BK)
full('11',p('11a',feast,(.75,-6.9,1.45),(.50,0,1.42),60,solid=1),**BK)
# ------------------------------------------------------------------ what the others say about it, and then the Boss
two('12',p('12a',den(who='dgk',look=(-.78,-1.5,1.6),face='wide',d=dict(at=(-.12,-1.30),look=(-.78,-1.5,1.6),face='wide'),g=dict(look=(-.5,2,1.2),face=dict(smile=.5,blink=.35,frown=.5)),k=dict(at=(-1.42,-1.14),look=(-.78,-1.5,1.6),face='shock')),(-.80,.62,1.60),(-.83,-1.35,1.46),35,roll=-3),p('12b',den(b=dict(look=(.2,2,2.4),face=dict(blink=.55,smile=1.2))),cam=cu('b',-10,-4,.86,42,up=.06,roll=4)),y=.64)
_=(p('13a',nana(),(-.35,-3.9,1.25),(-.35,.5,1.02),52,roll=-2),p('13b',nana(b='smile'),cam=cu('b',-34,-6,.95,40,up=.02,roll=4)))
def gift(s): LT.naan(held(s,'o','Right',(-.06,-.09,.05))@Rz(0)@Ry(-14),.88)
HUG=dict(L=H((.10,.28,-.06),(-.5,.5,.6),(-.4,-1,0),20),R=H((.08,.30,.0),(-.4,.4,.8),(-.3,-1,0),20))
three('13','13a','13b',p('13c',nana(b='smile',n='smile',boss=dict(R=FOLD['R'],L=FOLD['L']),nh=HUG,extra=gift),cam=cu('o',10,2,1.02,38,up=-.05,roll=-3)),y=(.40,.68),**BK)
two('14',p('14a',den(who='dgk',look=(.74,-1.3,1.6),face='wide',d=dict(at=(-.10,-1.30)),g=dict(at=(-.74,-1.50)),k=dict(at=(-1.36,-1.14))),(-.70,.55,1.60),(-.72,-1.35,1.48),36,roll=-3),p('14b',den(b=dict(look=(.5,1.6,1.7),face=dict(aa=.5,frown=.5,blink=.15))),cam=cu('b',-8,-3,.80,42,up=.04,roll=4)),y=.48)
# ------------------------------------------------------------------ a gun, and a permit
three('15',p('15a',den(look=(-1.45,-1.1,1.6),k=dict(look=(.74,-1.4,1.6),face='talk'),d=dict(at=(-.55,-1.35))),cam=cu('k',-18,2,.86,42,up=.05,roll=-3)),p('15b',den(b=dict(face='smile',gun=1,R=H((.10,.42,.04),(-.7,.5,.5),(-.4,.6,.2),62),look=(-1.4,-1.1,1.5))),cam=cu('b',12,-3,1.05,38,up=-.04,roll=4)),p('15c',paper,(0,-2.4,1.2),(0,0,1.2),44,ground='black',halo=0,roll=-4,fgx=('badge',)),y=(.28,.55))
# ------------------------------------------------------------------ the theft. The office is turned round (flip), so that he is on the left and the frogs on the right, as in every stand-off
SNK=dict(b=dict(at=(.98,-2.05),yaw=172,**FOLD),d=dict(at=(.62,-1.55),yaw=172,lean=(16,0),**FOLD),k=dict(at=(1.45,-1.45),yaw=186,lean=(16,0),**FOLD),g=dict(at=(1.35,-2.45),yaw=182,**FOLD))
two('16',p('16a',office(who='bdgk',per=SNK),(2.9,.02,1.72),(.25,.22,1.22),29,roll=3,flip=1),p('16b',office(),(.16,-1.35,1.66),(.18,.62,1.00),45,roll=-3),y=.55)
three('17',p('17a',office(who='dk',loose=5,per={**SNK,'d':dict(at=(.80,-1.05),yaw=172,lean=(8,0),face='aa',**FOLD)},tongue=dict(who='d',to=(.62,.30,.93),b=1)),(3.0,-.30,1.50),(.30,-.12,1.10),29,roll=-3,flip=1),p('17b',office(loose=0,who='d',per=dict(d=dict(at=(.80,-1.05),yaw=172,face='aa',**FOLD)),tongue=dict(who='d',to=(.74,-.42,1.36),sag=.03,b=3)),(-.55,-.62,1.46),(.78,-.72,1.43),50,roll=4,ground='black',halo=9,fgx=('runner',)),p('17c',office(loose=0,who='bdgk',look=(1.,-4,1.4),per=dict(b=dict(at=(.90,-2.1),yaw=10),d=dict(at=(.75,-1.45),yaw=10),k=dict(at=(1.30,-1.5),yaw=0),g=dict(at=(1.15,-2.5),yaw=0))),(3.9,-.35,1.65),(.15,-.60,1.05),25,roll=-3,flip=1),y=(.36,.66))
# ------------------------------------------------------------------ six bullets
two('18',p('18a',den(top='bullets',look=(0,-.35,.95),face='dream',d=dict(look=(.05,1.3,1.35))),(-.30,1.15,1.62),(-.18,-1.0,1.22),31,roll=-3),p('18b',den(look=(.74,-1.4,1.6),d=dict(look=(-1.4,-1.1,1.6)),k=dict(face='talk')),cam=cu('k',-14,0,.84,42,up=.05,roll=4)),y=.60)
full('19',p('19a',den(who='',h=dict(at=(0,3.0),look=(0,-1.3,1.5),face='stern',R=REST['R'],gun=0,tail=False)),(.14,.25,.65),(0,3.0,1.30),50,roll=-3))
three('20',p('20a',den(who='',h=dict(face='talk',gun=0)),cam=cu('h',-16,-2,.95,42,up=.03,roll=-3)),p('20b',den(look=(-1.,3,2.6),face='calm',k=dict(look=(.0,1.8,1.6),face='talk'),b=dict(look=(1.5,1,2.8))),(-.35,1.15,1.60),(-.36,-1.35,1.50),31,roll=3),p('20c',den(who='',h=dict(face='stern',gun=0)),cam=cu('h',-10,0,.62,46,up=.09,roll=-4)),y=(.32,.68))
BA=(0,1.6,1.30); BOSS2=dict(at=(.42,-1.30),yaw=176,aim=BA)
page('21',(.44,.40,[p('21a',den(look=(0,1.75,1.5),face='stern',b={**SIDE['b'],'aim':(0,1.6,1.32),'face':'slit'},d=SIDE['d'],g=SIDE['g'],k=SIDE['k'],h=dict(aim=(.42,-1.2,1.35),face='stern')),(-3.2,.15,1.40),(.2,.27,1.36),21,roll=-3)],[]),(.70,.70,[p('21b',den(who='',h=dict(face='stern')),cam=cu('h',-24,0,.40,50,up=.10,roll=4)),p('21c',den(b={**BOSS2,'face':'slit'}),cam=cu('b',26,0,.44,50,up=.15,roll=-4))],[(.52,.46)]),(1,1,[p('21d',den(b={**BOSS2,'face':'talk'},look=(0,2.2,1.5)),(-.55,.62,1.30),(.36,-1.25,1.46),34,roll=5)],[]))
# ------------------------------------------------------------------ their six shots
STAND=dict(at=(0,1.75),face='stern',R=REST['R'],gun=0)
def smack(s): LT.bullet(3.4,M=Tr((.0,1.37,1.27))@Rx(-90)@Matrix.Diagonal((1.12,1.12,.80,1))); s.PT.update(hit=(0,1.585,1.27))
three('22',p('22a',den(look=(0,2.2,1.5),face='dream',b={**BOSS2,'face':'yell'},extra=lambda s:LT.bullet(4.6,M=Tr((-.10,.42,1.10))@Rx(-90))),(-.42,1.30,1.22),(.18,-1.2,1.40),30,roll=-7),p('22b',den(who='',h={**STAND,'lean':(-7,0),'face':'wide'},extra=smack),(-1.45,1.22,1.42),(.0,1.62,1.47),36,ground='black',halo=9,roll=-5),p('22c',den(who='',h={**STAND,'look':(.0,.9,1.2)},extra=lambda s:(LT.bullet(2.8,M=Tr((.32,1.25,1.22))@Rx(140)@Ry(25)),s.PT.update(hit=(0,1.57,1.27)))),(-.75,.10,1.40),(.08,1.75,1.44),34,roll=5),y=(.42,.70))
GUNFACE=H((.16,.42,.14),(-.7,.6,.3),(-.3,.5,.4),62)
three('23',p('23a',den(look=(0,1.75,1.5),face='shock',b={**SIDE['b'],'aim':(0,1.6,1.32),'face':'yell'},d=SIDE['d'],g=SIDE['g'],k=SIDE['k'],h=STAND,extra=lambda s:[LT.bullet(2.4,M=Tr(q)@Rx(a)@Ry(b)) for q,a,b in(((0,-.1,1.33),-90,0),((.02,.6,1.31),-90,0),((-.16,1.32,1.62),60,30),((-.10,1.22,1.05),130,-40),((-.25,.95,.70),160,20))]),(-3.2,.15,1.36),(.2,.27,1.32),21,roll=-5),p('23b',den(look=(0,2.2,1.5),face='shock',b={**BOSS2,'at':(.30,-1.25),'face':'yell'}),(-.62,.40,1.34),(.12,-1.15,1.44),40,roll=5),p('23c',den(b={**BOSS2,'face':'shock','look':(.42,-.8,1.4),'gun':1,'aim':None,'R':GUNFACE}),cam=cu('b',14,-2,.95,40,up=.0,roll=-4)),y=(.36,.66))
two('24',p('24a',den(look=(0,2.2,1.5),face='wide',b=dict(at=(.42,-1.30),gun=1,face='talk',R=HIPGUN,look=(.0,-1.2,1.62)),d=dict(at=(-.14,-1.34),look=(.4,-1.3,1.6)),h=STAND),(.95,-2.10,1.86),(-.02,1.2,1.38),30,roll=-3),p('24b',den(who='',h={**STAND,'face':dict(blink=.4,aa=.3)}),cam=cu('h',-20,0,.72,44,up=.07,roll=4)),y=.50)
# ------------------------------------------------------------------ a box from the shop
BOXH=H((.12,.40,.02),(-.7,.6,.2),(0,.1,1),22); bx=lambda k=1.25,off=(0,-.08,.10):(lambda s:LT.ammobox(held(s,'h','Left',off),k))
GUNUP=H((.12,.36,-.02),(-.75,.45,.15),(-.2,.5,.7),62)
page('25',(.36,.33,[p('25a',den(who='',h={**STAND,'look':(-.2,1.2,.9),'R':H((.10,.13,-.30),(-.35,.25,-1),(-1,.2,0),30)}),(-.42,.42,1.16),(-.05,1.7,1.26),36,roll=-3),p('25b',shopbox,(.55,-3.6,1.75),(0,.1,1.22),58,ground='red',halo=9,roll=4,fgx=('badge','bag'))],[(.46,.41)]),(.62,.64,[p('25c',gunshow('load'),(2.4,-2.3,2.0),(.12,0,1.42),50,ground='red',halo=9,roll=-4,fgx=('badge','bag'))],[]),(1,1,[p('25d',den(look=(0,2.2,1.4),face='shock',b=dict(at=(.56,-1.36),gun=1,R=HIPGUN),d=dict(at=(.05,-1.20),R=H((.12,.52,.12),(-.1,1,.05),(0,0,-1),62,point=1)),g=dict(at=(-.52,-1.42)),k=dict(at=(-1.02,-1.12),yaw=192,**UP)),(-.30,.85,1.18),(-.22,-1.30,1.42),30,roll=4)],[]))
three('26',p('26a',den(who='',h={**STAND,'face':'talk','gun':1,'R':GUNUP,'L':BOXH},extra=bx()),cam=cu('h',-6,-2,1.10,38,up=-.05,roll=-3)),p('26b',den(look=(0,2.2,1.5),face='wide',d=dict(face='talk')),cam=cu('d',14,0,.80,42,up=.05,roll=4)),p('26c',den(who='',h=dict(aim=(-1.2,-1.0,1.35),face='stern',ext=.50)),(-.72,.45,1.22),(-.10,1.65,1.55),37,roll=-6),y=(.40,.68))
KH=(-.75,-.86,1.25)
def shopsling(to,t,z=4.): 
    def f(s): m=V(s.PT['gun']); g=V(to); q=m.lerp(g,t); LT.bullet(z,M=Tr(q)@(g-m).normalized().to_track_quat('Z','Y').to_matrix().to_4x4(),shop=1); s.PT['fly']=tuple(q); s.PT['from']=tuple(m)
    return f
two('27',p('27a',den(look=(0,1.75,1.5),face='shock',b={**SIDE['b'],'gun':1,'R':HIPGUN},d=SIDE['d'],g=SIDE['g'],k=dict(at=(-.75,-1.02),yaw=182,face='shock',**UP),h=dict(aim=KH,face='stern'),extra=shopsling(KH,.45)),(-3.0,.25,1.45),(-.2,.27,1.32),24,roll=-5),p('27b',den(look=(-.75,-1.,1.3),face='shock',b=dict(at=(.35,-1.35),gun=1,R=HIPGUN),d=dict(at=(-.12,-1.42)),g=dict(at=(-1.35,-1.55),yaw=196),k=dict(at=(-.75,-.98),yaw=182,look=(0,1.75,1.5),face='yell',**UP),extra=turn('k',1.32,KH,(0,-.8,.1),fly=110)),(-.70,1.15,1.42),(-.52,-1.1,1.22),34,roll=4),y=.42)
DH=(0,-1.12,1.30); GH=(-.76,-1.36,1.32)
three('28',p('28a',den(who='bdg',pile='k',tops=0,look=(-1.5,-1.,.5),face='wide',d=dict(look=(0,2.2,1.5),face='yell')),(-.95,1.45,1.70),(-.62,-1.1,.90),30,roll=-3),p('28b',den(who='',h=dict(face='stern',aim=(0,-1.2,1.35),ext=.5)),cam=cu('h',-18,0,.70,42,up=.07,roll=4)),p('28c',den(who='bdg',look=(0,-1.3,1.4),face='shock',pile='k',tops=0,d=dict(face='yell',look=(0,2,1.6),**UP),extra=turn('d',1.32,DH,(0,-.8,.1))),(-.55,1.05,1.55),(-.30,-1.3,1.36),32,roll=-5),y=(.36,.60))
three('29',p('29a',den(who='bg',pile='dk',tops=0,look=(0,2.2,1.5),face='wide',b=dict(face='talk')),cam=cu('b',18,0,.80,42,up=.05,roll=-3)),p('29b',den(who='',h=dict(face='half',aim=(-.76,-1.36,1.35),ext=.5)),(-.95,.70,1.40),(-.02,1.66,1.60),43,roll=4),p('29c',den(who='bg',look=(-.7,-1.4,1.5),face='shock',pile='dk',tops=0,g=dict(look=(0,2,1.6),face=dict(croak=1.5,gape=.6),**UP),h=dict(aim=GH,face='stern'),extra=turn('g',1.34,GH,(0,-.8,.1))),(-.62,2.75,1.80),(-.36,-1.2,1.28),31,roll=-5),y=(.32,.58))
# ------------------------------------------------------------------ the gun
three('30',p('30a',den(who='b',pile='dgk',tops=0,look=(0,2.2,1.5),b=dict(face='talk',**UP)),cam=cu('b',16,-2,.95,40,up=.02,roll=-3)),p('30b',den(who='',h=dict(R=HIPGUN,look=(.42,-1.3,1.6),face=dict(blink=.4,aa=.3))),cam=cu('h',14,0,.80,42,up=.06,roll=4)),p('30c',gunshow('sale'),(.10,-3.6,1.40),(-.32,0,1.20),44,ground='red',halo=9,roll=-5,fgx=('badge',)),y=(.32,.62))
BH=(.72,-1.28,1.28)
def nobottles(bpy,R):
    """the shelves behind his head are empty, so that the last face is clear"""
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('Sake1','Sake2','Label'): o.animation_data_clear(); o.hide_render=True
full('31',p('31a',den(who='b',look=(0,2.2,1.7),b=dict(face='yell',**UP),extra=turn('b',1.32,BH,(0,-.8,.1),n=520,fly=140)),(.18,1.05,1.40),(.70,-1.35,1.45),46,ground='red',halo=9,roll=-6))
# ------------------------------------------------------------------ on his way out
two('32',p('32a',den(who='',pile='row',h=dict(at=(-.10,1.55),yaw=172,look=(1.3,3.2,1.6),face='calm',R=REST['R'],gun=0,tail=False)),(-.55,3.25,1.55),(.02,.35,1.12),34,roll=-3),p('32b',wall,(0,-3.6,1.22),(0,0,1.22),60,ground='black',halo=0,fgx=('badge',),roll=2),y=.44)
full('33',p('33a',den(who='',pile='row',h=dict(at=(.0,1.05),yaw=180,look=(-.1,3.2,1.58),face='stern',R=REST['R'],gun=0,tail=False)),(-.04,3.05,1.30),(-.02,.4,1.20),42,roll=-3,fn=nobottles))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
