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
two('01',p('1a',den(top='bread',face='calm',b=dict(face='talk',**TABLE)),(-.85,2.55,2.0),(-.42,-1.2,1.30),50,roll=-3),p('1b',den(top='bread',face='calm',b=dict(face='talk',**TABLE)),cam=cu('b',10,-5,.98,40,up=.02,roll=4)),y=.50)
two('02',p('2a',hit=(.03,-.98,1.34),scene=den(look=(0,1.8,1.6),face='shock',h=dict(aim=(0,-1.2,1.35),face='stern'),b={**SIDE['b'],**UP},d={**SIDE['d'],**UP},g={**SIDE['g'],**UP},k={**SIDE['k'],**UP,'look':(-.9,1.4,1.5)}),at=(-3.2,.15,1.35),look=(.2,.27,1.36),lens=21,roll=-5),p('2b',den(who='',pile='bdgk',tops=0),(-1.0,1.9,1.75),(-.32,-.70,1.02),34,roll=3),y=.52,**BK)
two('03',p('3a',den(b=dict(face='sad',look=(.1,2.,1.45)),look=(.74,-1.4,1.6)),cam=cu('b',-10,0,.96,42,up=.06,side=-.13,roll=-3)),p('3b',den(who='dgk',d=dict(at=(.34,-1.26),yaw=170,look=(-.02,-1.0,1.55),face='half'),k=dict(at=(-.04,-1.02),yaw=180,look=(.55,1.6,1.45),face='sad'),g=dict(at=(-.44,-1.30),yaw=190,look=(-.02,-.9,1.5),face=dict(croak=1.))),(-.05,.75,1.52),(-.05,-1.2,1.50),40,roll=3),y=.40)
three('04',p('4a',den(b=dict(face='talk',lean=(12,0),**TABLE)),(.55,.75,1.05),(.66,-1.35,1.42),34,roll=5),p('4b',den(look=(-1.45,-1.12,1.6),k=dict(look=(-1.05,.5,1.55),face='wide')),cam=cu('k',-16,0,.84,42,up=.05,side=-.04,roll=-4)),p('4c',den(look=(-1.1,-.9,1.6),face='half',b=dict(at=(.10,-1.50),face='frown',look=(-1.1,-.9,1.6)),d=dict(at=(-.34,-1.34)),g=dict(at=(-.66,-1.62)),k=dict(at=(-.96,-1.06),yaw=184,look=(.1,1.6,1.55),face='smile',R=H((.20,.22,.22),(.1,.2,1),(0,1,0),20),L=H((.20,.22,.22),(.1,.2,1),(0,1,0),20))),(-.62,.62,1.56),(-.56,-1.3,1.50),35,roll=3),y=(.35,.62))
three('05',p('5a',den(look=(0,-1.2,1.6),d=dict(look=(.74,-1.4,1.6),face='talk',R=H((.30,.24,-.06),(.7,.6,.3),(0,.2,1),8)),b=dict(look=(0,-1.28,1.6))),(-.20,.62,1.60),(.28,-1.40,1.48),36,roll=-4),p('5b',den(d=dict(look=(.5,1.4,1.5),face=dict(aa=.5,slit=.35,smile=.8))),cam=cu('d',-12,0,.62,46,up=.07,roll=4)),p('5c',den(look=(.74,-1.4,1.6),face='smile',b=dict(look=(.1,1.2,1.75),face=dict(smile=1.3,aa=.6,shock=.4),R=H((.24,.30,.10),(.2,.5,1),(-.5,.4,.3),70))),cam=cu('b',-10,-3,.98,38,up=.04,roll=-3)),y=(.38,.62))
full('06',p('6a',onebullet,(.35,-3.6,.30),(0,0,.62),66,ground='black',halo=0,fgx=('bag',),roll=-7),**BK)
LOWDREAM={a:dict(q,at=(.02,.24,-.06)) for a,q in DREAMY.items()}      # hands clasped under the chin, so that nobody hides his mouth
full('07',p('7a',den(face='dream',look=(-.04,2.6,2.0),b=dict(at=(.37,.02),yaw=172,z=.03,**LOWDREAM),d=dict(at=(.12,.38),yaw=178,**LOWDREAM),g=dict(at=(-.14,-.05),yaw=184,z=.17,**LOWDREAM),k=dict(at=(-.42,.34),yaw=188,look=(.25,2.6,1.95),**LOWDREAM)),(-.03,3.05,1.28),(-.03,0,1.27),64))
# ------------------------------------------------------------------ Dart's dream, one page
OF=(.55,.52,1.22); TF=(0,.52,1.22)
page('08',(.37,.33,[p('8a',border(face='smile'),(3.5,-2.2,1.62),(.15,-.35,1.26),37,roll=-3)],[]),(.68,.71,[p('8b',border(face='smile',o='shock',small=dict(aim=OF),oh=UP,extra=flies(OF,.62)),(3.3,-.30,1.35),(.50,-.10,1.30),39,roll=-5),p('8c',border(face='smile',o='yell',who='k',small=dict(aim=OF),oh=UP,extra=turn('o',1.30,OF,(0,.8,.1))),(3.0,.25,1.45),(.45,.42,1.10),34,roll=4)],[(.53,.47)]),(1,1,[p('8d',border(small=dict(face='dream',look=(2.,-2.,1.9),**OVER),boss=dict(face='smile',nocase=1,**FOLD),officer=0,pile=1,extra=loaf),(2.75,-2.05,1.45),(.30,-.45,1.62),33,roll=-3)],[]),**BK)
# ------------------------------------------------------------------ Lime's, one page
three('09',p('9a',game(d=dict(face='smile',gun=1,R=H((.12,.40,.05),(-.1,.3,1),(-1,0,0),62))),(2.35,-.30,1.55),(.02,-.36,1.46),30,roll=-3),p('9b',game(o='yell',d=dict(face='smile',aim=TF),oh=UP,extra=turn('o',1.30,TF,(0,.8,.1))),(2.5,.20,1.45),(0,.10,1.22),30,roll=4),p('9c',game(victim=0,pile=1,d=dict(face='smile',look=(0,.6,.5),lean=(8,0),gun=1)),(2.7,.55,1.55),(0,-.02,.90),27,roll=-3),y=(.36,.66),**BK)
# ------------------------------------------------------------------ Rock Salt's: one, three, all of them, and their car
BT_=dict(ground='black')
page('10',(.35,.32,[p('10a',beat(0),(-.12,-4.8,1.25),(-.12,0,1.12),50,roll=-3,**BT_),p('10b',beat(1),(0,-4.6,1.0),(0,0,.36),125,roll=3,**BT_)],[(.64,.60)]),(.64,.67,[p('10c',beat(2),(.25,-6.4,1.35),(.25,0,.96),46,roll=3,**BT_)],[]),(1,1,[p('10d',beat(3),(1.55,-8.8,1.85),(1.45,0,.98),44,roll=-3,fgr=('veh','car'),**BT_)],[]),**BK)
full('11',p('11a',feast,(.75,-6.9,1.45),(.50,0,1.42),60,solid=1),**BK)
# ------------------------------------------------------------------ what the others say about it, and then the Boss
three('12',p('12a',den(who='dgk',look=(-.78,-1.5,1.6),face='wide',d=dict(at=(-.12,-1.30),look=(-.78,-1.5,1.6),face='wide'),g=dict(look=(-.5,2,1.2),face=dict(smile=.5,blink=.35,frown=.5)),k=dict(at=(-1.42,-1.14),look=(-.78,-1.5,1.6),face='shock')),(-.80,.62,1.60),(-.83,-1.35,1.50),35,roll=-3),p('12b',den(who='g',g=dict(look=(-.5,2,1.2),face=dict(croak=.35,frown=.9))),cam=cu('g',-8,0,.62,46,up=.06,roll=4)),p('12c',den(b=dict(look=(.2,2,2.4),face=dict(blink=.55,smile=1.2))),cam=cu('b',-10,-4,.86,42,up=.06,roll=-3)),y=(.40,.68))
_=(p('13a',nana(),(-.35,-3.9,1.25),(-.35,.5,1.02),52,roll=-2),p('13b',nana(b='smile'),cam=cu('b',-34,-6,.95,40,up=.02,roll=4)))
def gift(s): LT.naan(held(s,'o','Right',(-.06,-.09,.05))@Rz(0)@Ry(-14),.88)
HUG=dict(L=H((.10,.28,-.06),(-.5,.5,.6),(-.4,-1,0),20),R=H((.08,.30,.0),(-.4,.4,.8),(-.3,-1,0),20))
three('13','13a','13b',p('13c',nana(b='smile',n='smile',boss=dict(R=FOLD['R'],L=FOLD['L']),nh=HUG,extra=gift),cam=cu('o',10,2,1.02,38,up=-.05,roll=-3)),y=(.40,.68),**BK)
two('14',p('14a',den(who='dgk',look=(.74,-1.3,1.6),face='wide',d=dict(at=(-.16,-1.30)),g=dict(at=(-.74,-1.50)),k=dict(at=(-1.26,-1.14),look=(.1,.5,1.55))),(-.74,.62,1.60),(-.76,-1.35,1.48),34,roll=-3),p('14b',den(b=dict(look=(.5,1.6,1.7),face=dict(aa=.5,frown=.5,blink=.15))),cam=cu('b',-8,-3,.80,42,up=.04,roll=4)),y=.48)
# ------------------------------------------------------------------ a gun, and a permit
three('15',p('15a',den(look=(-1.45,-1.1,1.6),k=dict(look=(-1.05,.5,1.55),face='talk'),d=dict(at=(-.55,-1.35))),cam=cu('k',-18,2,.88,42,up=.05,side=-.05,roll=-3)),p('15b',den(b=dict(face='smile',gun=1,R=fist((.16,.38,.17),(-.62,.30,.72),(.5,-.6,.6)),look=(-.6,1.,1.5))),cam=cu('b',8,-3,1.10,38,up=-.05,roll=4)),p('15c',den(who='d',look=(.05,1.6,1.5),d=dict(at=(0,-1.25),face='smile',R=H((.14,.40,.10),(-.1,.5,1),(-.6,.2,.6),40)),extra=lambda s:LT.permit(held(s,'d','Right',(-.34,-.06,.06))@Ry(4),.62)),(.22,.55,1.50),(.22,-1.3,1.42),38,ground='black',halo=9,roll=-3,fgx=('badge','permit')),y=(.28,.55))
# ------------------------------------------------------------------ the theft. The office is turned round (flip), so that he is on the left and the frogs on the right, as in every stand-off
SNK=dict(b=dict(at=(.98,-2.05),yaw=172,**FOLD),d=dict(at=(.62,-1.55),yaw=172,lean=(16,0),**FOLD),k=dict(at=(1.45,-1.45),yaw=186,lean=(16,0),**FOLD),g=dict(at=(1.35,-2.45),yaw=182,**FOLD))
two('16',p('16a',office(),(2.9,.02,1.72),(.25,.22,1.22),29,roll=3,flip=1),p('16b',office(sleep=0,who='bdgk',look=(.2,1.2,1.35),per=dict(b=dict(at=(.26,-1.52),yaw=172,**FOLD),d=dict(at=(.74,-1.25),yaw=176,lean=(6,0),**FOLD),k=dict(at=(1.20,-1.36),look=(1.9,1.2,1.35),yaw=182,lean=(6,0),**FOLD),g=dict(at=(1.74,-1.62),yaw=186,**FOLD))),(1.00,.86,1.36),(1.04,-1.5,1.38),32,roll=-3),y=.55)
three('17',p('17a',office(who='dk',loose=6,per={**SNK,'d':dict(at=(.80,-1.05),yaw=172,lean=(8,0),face='aa',**FOLD)},tongue=dict(who='d',to=(.27,.178,.93),b=1)),(3.0,-.30,1.50),(.30,-.12,1.10),29,roll=-3,flip=1),p('17b',office(loose=0,who='d',per=dict(d=dict(at=(.80,-1.05),yaw=172,face='aa',**FOLD)),tongue=dict(who='d',to=(.72,-.20,1.33),sag=.02,b=7,gap=4)),(-.75,-.50,1.50),(.78,-.62,1.42),46,roll=4,ground='black',halo=9,fgx=('runner',)),p('17c',office(loose=0,who='bdgk',look=(1.,-4,1.4),per=dict(b=dict(at=(.90,-2.1),yaw=10),d=dict(at=(.75,-1.45),yaw=10),k=dict(at=(1.30,-1.5),yaw=0),g=dict(at=(1.10,-2.38),yaw=0))),(4.0,-.55,1.65),(.15,-.82,1.05),24,roll=-3,flip=1),y=(.36,.66))
# ------------------------------------------------------------------ seven bullets
two('18',p('18a',den(top='bullets',look=(0,-.35,.95),face='dream',d=dict(look=(.05,1.3,1.35))),(-.38,1.20,1.62),(-.36,-1.0,1.22),30,roll=-3),p('18b',den(look=(.74,-1.4,1.6),d=dict(look=(-1.4,-1.1,1.6)),g=dict(at=(-.86,-1.50),look=(-1.2,.4,1.50)),k=dict(face='talk',look=(-1.0,.5,1.55))),cam=cu('k',-14,0,1.12,42,up=.03,side=-.17,roll=4)),y=.60)
full('19',p('19a',den(who='',h=dict(at=(0,3.0),look=(0,-1.3,1.5),face='stern',R=REST['R'],gun=0,tail=False)),(.14,.25,.65),(0,3.0,1.30),50,roll=-3))
three('20',p('20a',den(who='',h=dict(face='talk',gun=0)),cam=cu('h',-16,-2,.95,42,up=.03,roll=-3)),p('20b',den(look=(-1.,3,2.6),face='calm',k=dict(look=(.8,1.3,1.6),face='talk'),b=dict(look=(1.5,1,2.8))),(-.35,1.15,1.60),(-.36,-1.35,1.50),31,roll=3),p('20c',den(who='',h=dict(face='stern',gun=0)),cam=cu('h',-10,0,.62,46,up=.09,roll=-4)),y=(.32,.68))
BA=(0,1.6,1.30); BOSS2=dict(at=(.42,-1.30),yaw=176,aim=BA)
three('21',p('21a',den(who='',h=dict(aim=(.42,-1.2,1.35),face='stern',ext=.50)),(.40,.42,1.42),(-.10,1.62,1.53),31,roll=-4),p('21b',den(look=(0,2.2,1.5),face='slit',k=dict(look=(-1.9,1.1,1.5),face=dict(aa=.6,smile=.7,blink=.2),R=H((.26,.36,.10),(-.2,1,.1),(-1,0,0),62,point=1))),cam=cu('k',16,0,1.12,42,up=.09,side=.10,roll=4)),p('21c',den(look=(0,2.2,1.5),b=dict(at=(.42,-1.30),yaw=176,face='slit',gun=1,R=fist((.22,.34,.10),(-.30,.55,.80),(0,-.8,.55)))),cam=cu('b',8,-3,1.14,38,up=-.03,roll=-4)),y=(.42,.70))
# ------------------------------------------------------------------ their seven shots: one, four and two
STAND=dict(at=(0,1.75),face='stern',R=REST['R'],gun=0)
def smack(s): LT.bullet(3.4,M=Tr((.0,1.37,1.27))@Rx(-90)); s.PT.update(hit=(0,1.57,1.27))      # whole, and as large as in the other two pictures
three('22',p('22a',den(look=(0,2.2,1.5),face='dream',b={**BOSS2,'face':'yell'},extra=flies(BA,.46,size=3.2)),(-.42,1.30,1.22),(.26,-1.2,1.40),30,roll=-7),p('22b',den(who='',h={**STAND,'lean':(-7,0),'face':'wide'},extra=smack),(-1.45,1.22,1.42),(.0,1.62,1.47),36,ground='black',halo=9,roll=-5),p('22c',den(who='',h={**STAND,'look':(.0,.9,1.2)},extra=lambda s:(LT.bullet(3.4,M=Tr((.24,1.16,1.43))@Rx(140)@Ry(25)),s.PT.update(hit=(0,1.57,1.27)))),(-.48,.32,1.42),(.10,1.75,1.44),36,roll=5),y=(.42,.70))
def brow(bpy,R):
    """the blow has tipped his hat back, and both of Rock Salt's bullets stand with their noses on his bare forehead: under the brim, over the eyes, one on each side of his spike"""
    a=R.A['h']; hat,hd=a.p.parts['fedora'],a.p.parts['head']; q=[v.co.copy() for v in hat.data.vertices]; c=sum(q,V())/len(q); T=Tr(c+V((0,HATBACK[0],HATBACK[1])))@Rx(HATBACK[2])@Tr(-c)
    for v,o in zip(hat.data.vertices,q): v.co=T@o
    hat.data.update(); bpy.context.view_layer.update(); e=hd.evaluated_get(bpy.context.evaluated_depsgraph_get()); W=e.matrix_world; Wi=W.inverted(); m=V(a.mouth(0))
    f=a.world(0).to_3x3()@V((0,-1,0)); f=V((f.x,f.y,0)).normalized(); s=f.cross(V((0,0,1))); up=V((0,0,1))
    for n,x,z,yw,dn in BROWS:      # x: across his face, z: above his mouth, yw and dn: how the bullet leans, in degrees
        D=(-f-up*math.tan(math.radians(dn))-s*math.tan(math.radians(yw))).normalized(); ok,p_,_,_=e.ray_cast(Wi@(m+s*x+up*z-D*.4),(Wi.to_3x3()@D).normalized())
        if not ok: print('BROW missed',n); continue
        h_=W@p_; LT.bullet(BROWK,M=Tr(h_-D*(.0595*BROWK+BROWGAP))@D.to_track_quat('Z','Y').to_matrix().to_4x4()); R.PT[n]=tuple(h_)
BROWK=1.9; BROWGAP=.014; HATBACK=(.05,.05,-24); BROWS=(('hit',.046,.140,22,6),('hit2',.030,.245,12,30))
PASS=H((.50,.24,-.04),(.9,.35,.25),(-.2,.6,.6),62)
ROCKAIM=dict(at=(-.72,-.02,1.30),look=(.22,-1.05,1.40),lens=36,ground='black',halo=9); ROCKBIG=dict(at=(-.50,-.20,1.52),look=(.15,-1.1,1.27),lens=31,ground='black',halo=9)      # Rock Salt behind the gun, which points past the reader at Shrimp Detective: for his shots, and again when it only clicks
page('23',(.36,.33,[p('23a',den(look=(0,1.75,1.5),face='yell',b=dict(at=(.58,-1.30),yaw=176,aim=(0,1.6,1.32)),d=dict(at=(-.52,-1.22)),g=dict(at=(-1.05,-1.50)),k=dict(at=(1.15,-1.50)),h=STAND,extra=lambda s:[LT.bullet(4.2,M=Tr(q)@Rx(a)@Ry(b)) for q,a,b in(((-.42,1.00,1.66),60,30),((.40,.95,1.50),130,-40),((-.38,.95,1.06),160,40),((.36,1.02,1.04),30,-60))]),(.02,-2.15,1.80),(0,1.4,1.47),44,roll=-4)],[]),(.66,.69,[p('23b',den(who='bg',look=(.55,-1.2,1.3),b=dict(at=(.10,-1.34),yaw=176,gun=1,R=PASS,face='frown'),g=dict(at=(1.02,-1.36),yaw=186,face=dict(croak=.6),L=H((.40,.30,-.04),(.8,.5,.2),(0,.4,1),24),R=REST['R'])),(.52,.62,1.42),(.56,-1.3,1.30),36,roll=3),p('23c',den(who='bg',look=(0,2.2,1.5),face='stern',g=dict(at=(.25,-1.30),yaw=176,aim=BA,face=dict(croak=.8,frown=.8)),b=dict(at=(-.72,-1.60),face='shock')),**ROCKBIG,roll=-7)],[(.42,.36)]),(1,1,[p('23d',den(who='',h={**STAND,'face':'half','lean':(-8,0)}),fn=brow,cam=cu('h',-62,3,.84,40,up=.140,side=.045,roll=-4))],[]))
FA=lambda k,az,r,sd=0.:p(k[0],den(who=k[1],look=(0,2.2,1.5),face='shock'),cam=cu(k[1],az,0,1.02,104,up=.065,side=sd,roll=r))      # side: each head in the middle of its own strip
page('24',(.33,.31,[p('24a',den(who='bg',look=(0,2.2,1.5),face='stern',g=dict(at=(.25,-1.30),yaw=176,aim=BA,face=dict(croak=.8,frown=.8)),b=dict(at=(-.72,-1.60),face='shock')),**ROCKAIM,roll=-7)],[]),(.66,.68,[FA(('24b','b'),12,-4),FA(('24c','d'),4,3),FA(('24d','g'),-6,-3),FA(('24e','k'),-22,2,.03)],[(.27,.25),(.51,.49),(.75,.74)]),(1,1,[p('24f',den(who='',h={**STAND,'face':dict(blink=.4,aa=.3)}),cam=cu('h',-20,0,.72,44,up=.07,roll=4))],[]))
# ------------------------------------------------------------------ a box from the shop
BOXH=H((.12,.40,.02),(-.7,.6,.2),(0,.1,1),22); bx=lambda k=1.25,off=(0,-.08,.10):(lambda s:LT.ammobox(held(s,'h','Left',off),k))
GUNUP=H((.12,.36,-.02),(-.75,.45,.15),(-.2,.5,.7),62)
page('25',(.36,.33,[p('25a',den(who='',h={**STAND,'look':(-.2,1.2,.9),'R':H((.10,.13,-.30),(-.35,.25,-1),(-1,.2,0),30)}),(-.42,.42,1.16),(-.05,1.7,1.26),36,roll=-3),p('25b',shopbox,(.55,-3.6,1.75),(0,.1,1.22),58,ground='red',halo=9,roll=4,fgx=('badge','bag'))],[(.46,.41)]),(.62,.64,[p('25c',gunshow('load'),(-2.35,3.2,2.45),(-.22,-.55,.42),50,ground='red',halo=9,roll=-4,fgx=('badge','bag','cyl','Cyl','bullet','join','load'))],[]),(1,1,[p('25d',den(look=(0,2.2,1.4),face='shock',b=dict(at=(.56,-1.36),gun=1,R=HIPGUN),d=dict(at=(.05,-1.20),R=H((.12,.52,.12),(-.1,1,.05),(0,0,-1),62,point=1)),g=dict(at=(-.52,-1.42)),k=dict(at=(-1.02,-1.20),yaw=186,look=(.75,.9,1.45),**UP)),(-.20,.66,1.34),(-.26,-1.30,1.47),31,roll=4)],[]))
three('26',p('26a',den(who='',h={**STAND,'face':'talk','gun':1,'R':GUNUP,'L':BOXH},extra=bx()),cam=cu('h',-6,-2,1.10,38,up=-.05,roll=-3)),p('26b',den(look=(0,2.2,1.5),face='wide',d=dict(face='talk')),cam=cu('d',14,0,.80,42,up=.05,roll=4)),p('26c',den(who='',h=dict(aim=(-1.2,-1.0,1.35),face='stern',ext=.50)),(-.72,.45,1.22),(-.10,1.65,1.55),37,roll=-6),y=(.40,.68))
KH=(-.75,-.86,1.25)
def shopsling(to,t,z=4.): 
    def f(s): m=V(s.PT['gun']); g=V(to); q=m.lerp(g,t); LT.bullet(z,M=Tr(q)@(g-m).normalized().to_track_quat('Z','Y').to_matrix().to_4x4(),shop=1); s.PT['fly']=tuple(q); s.PT['from']=tuple(m)
    return f
two('27',p('27a',den(who='',h=dict(aim=KH,face='stern'),extra=shopsling(KH,.20,3.2)),(-1.75,.30,1.40),(-.34,1.18,1.40),30,roll=-5),p('27b',den(look=(-.75,-1.,1.3),face='shock',b=dict(at=(.35,-1.35),gun=1,R=HIPGUN),d=dict(at=(-.12,-1.42)),g=dict(at=(-1.35,-1.55),yaw=196),k=dict(at=(-.75,-.98),yaw=182,look=(0,1.75,1.5),face='yell',**UP),extra=turn('k',1.32,KH,(0,-.8,.1),fly=110)),(-.72,.72,1.44),(-.70,-1.1,1.30),35,roll=4),y=.40)
DH=(0,-1.12,1.30); GH=(-.76,-1.36,1.32)
three('28',p('28a',den(who='bdg',pile='k',tops=0,look=(-1.5,-1.,.5),face='wide',d=dict(look=(0,2.2,1.5),face='yell')),(.10,.78,1.60),(-.07,-1.1,1.52),34,roll=-3),p('28b',den(who='',h=dict(face='stern',aim=(0,-1.2,1.35),ext=.5)),cam=cu('h',-18,0,.70,42,up=.07,roll=4)),p('28c',den(who='bdg',look=(0,-1.3,1.4),face='shock',pile='k',tops=0,d=dict(face='yell',look=(0,2,1.6),**UP),extra=turn('d',1.32,DH,(0,-.8,.1))),(-.06,.52,1.50),(-.02,-1.25,1.36),36,roll=-5),y=(.36,.60))
three('29',p('29a',den(who='bg',pile='dk',tops=0,look=(0,2.2,1.5),face='wide',b=dict(face='talk')),cam=cu('b',18,0,.80,42,up=.05,roll=-3)),p('29b',den(who='',h=dict(face='half',aim=(-.76,-1.36,1.35),ext=.5)),(-.95,.70,1.40),(-.02,1.66,1.60),43,roll=4),p('29c',den(who='bg',look=(-.7,-1.4,1.5),face='shock',pile='dk',tops=0,g=dict(look=(0,2,1.6),face=dict(croak=1.5,gape=.6),**UP),extra=turn('g',1.34,GH,(0,-.8,.1))),(-.70,.48,1.52),(-.70,-1.4,1.40),36,roll=-5),y=(.32,.58))
# ------------------------------------------------------------------ the gun
three('30',p('30a',den(who='b',pile='dgk',tops=0,look=(0,2.2,1.5),b=dict(face='talk',**UP)),cam=cu('b',16,-2,.95,40,up=.02,roll=-3)),p('30b',den(who='',h=dict(R=HIPGUN,look=(.42,-1.3,1.6),face=dict(blink=.4,aa=.3))),cam=cu('h',14,0,.80,42,up=.06,roll=4)),p('30c',gunshow('sale'),(.10,-3.6,1.65),(-.16,0,1.39),54,ground='red',halo=9,roll=-5,fgx=('badge',)),y=(.32,.62))
def nobottles(bpy,R):
    """the shelves behind his head are empty, so that the last face is clear"""
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('Sake1','Sake2','Label'): o.animation_data_clear(); o.hide_render=True
full('31',p('31a',grand,(.03,-1.62,1.40),(.0,0,1.25),32,ground='red',halo=10,roll=-4))
# ------------------------------------------------------------------ on his way out
def crouch(s):
    s.sit('h','shrimp',Tr((0,1.30,0)),0,y=.12,z=.40,spine=40,pelvis=(14,0,0),head=(6,0,0),feet=((.15,-.16,0),(.15,.12,0)),face=ex('calm'),look=(-.30,.55,.0),R=dict(at=(-.22,.80,.14),world=1,dir=(-.1,-.7,-.8),palm=(.2,.6,-.7),grip=34,pole=(-1,.2,.3)),L=dict(at=(.26,1.02,.52),world=1,dir=(-.3,-1,-.2),palm=(-.2,0,-1),grip=16,pole=(1,.2,.2)))
    for x,y,a in((-.34,.60,30),(-.40,.34,100),(-.10,.60,200),(-.14,.30,300),(.12,.42,250),(-.30,.06,20),(.06,.10,140)): LT.bullet(2.0,M=Tr((x,y,.026))@Rz(a)@Rx(90) if a is not None else Tr((x,y-.01,.10))@Rx(18))
two('32',p('32a',den(who='',pile='row',extra=crouch),(-1.75,1.45,.86),(-.02,.72,.62),30,roll=-3),p('32b',wall,(0,-3.6,1.22),(0,0,1.22),60,ground='black',halo=0,fgx=('badge',),roll=2),y=.54)
full('33',p('33a',den(who='',pile='row',h=dict(at=(.0,1.05),yaw=168,look=(.9,3.4,1.62),face='half',R=REST['R'],gun=0,tail=False)),(.02,2.85,1.46),(-.02,.4,1.30),50,roll=-3,fn=nobottles))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
