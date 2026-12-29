"""SMOKING GUN, chapter 13: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. Shrimp Detective is on the left. Mr. Finley, and whoever the bullet finds, is on the right."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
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
def half(bpy,R): R.S.half(R); R.PT.update(R.S.PT)
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R): R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def fire(bpy,R):
    import town as T; bpy.context.view_layer.update(); [T.flames(R,at,size,wind,seed,0,n) for at,size,wind,n,seed in getattr(R.S,'fires',())]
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
# ------------------------------------------------------------------ cover, and the last quiet morning
def sideman(look=(-1.3,.5,1.6),face={},lean=(0,0)):
    """Manhole Man beside the hole, up on his coils, with the grate back on his head"""
    return standing(look,face,lean)
G0=dict(at=(1.45,1.75),yaw=-90); S0=dict(at=(-1.55,1.95)); LF=(1.4,1.7,1.05)
def smooth(P,n=8):
    P=[V(p) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]; o+=[tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in(j/n for j in range(n))]
    return o+[tuple(P[-2])]
def m2(sk={},fk={},st={},x=(spot,)): return sc({**MEET,**st},{**G0,**fk} if fk is not None else None,{**S0,'look':LF,**sk} if sk is not None else None,x)
FULLK={}
full('00',p('0a',sc(None,dict(at=(.42,0),yaw=-35,size=.31,n=11),dict(at=(-.62,.15),yaw=62,aim=(2.6,-1.9,1.35),look=(2.0,-2.6,1.1),f='stern')),(-.10,-3.6,.80),(-.02,0,.98),46,solid=1,roll=4))
full('01',p('1a',sc(dict(at=(9,0),shift=2,signs=((-3.4,'NO','PARKING'),(-.6,'ALSO NO','PARKING'),(2.4,'NO','PARKING'),(5.6,'STILL NO','PARKING'),(9.,'NO','PARKING'),(13,'NO','PARKING'))),None,dict(at=(-2.6,1.6),yaw=70,look=(12,2,2.5))),(-6.0,-2.6,1.25),(1.6,2.9,2.7),25,roll=-3))
full('02',p('2a',sc(dict(hole_=0,shift=1),dict(at=(0,0),yaw=-46,size=.34,n=13)),(-.75,-2.55,.60),(.03,0,.74),37,roll=5))
three('03',p('3a',m2(),(-.10,-3.0,1.35),(-.10,1.9,1.12),34,roll=-2),p('3b',m2(fk=dict(pose='talk')),cam=cu('f',14,0,1.25,40,up=.10,roll=3)),p('3c',m2(dict(tail=True,look=(-1.5,1.,.1))),(-1.2,-1.6,5.6),(-1.05,1.9,0),31),y=(.36,.66))
page('04',(.36,.30,[p('4a',m2(dict(f='talk'),dict(pose='talk')),(-2.6,-.55,1.75),(.35,2.0,1.05),32,roll=-3)],[]),(.66,.70,[p('4b',m2(dict(f='talk',L=dict(at=(.10,.42,.05),dir=(0,.8,.5),palm=(-1,0,.4),grip=20))),cam=cu('s',18,2,.80,40,up=.05,roll=-3)),p('4c',m2(fk=dict(pose='shout')),cam=cu('f',-10,0,1.15,42,up=.10,roll=4))],[(.52,.47)]),(1,1,[p('4d',m2(dict(R=dict(at=(.10,.52,.22),dir=(0,1,.1),palm=(-1,0,0),grip=62,point=1),f='stern')),(.40,-1.3,1.25),(-.78,1.9,1.36),42,roll=3)],[]))
page('05',(.34,.40,[p('5a',m2(dict(f='squint'),dict(pose='talk',yaw=-80)),(.1,-2.5,1.0),(-.05,1.8,1.14),33,roll=3)],[]),(.72,.66,[p('5b',m2(dict(aim=(1.45,1.6,1.15),look=(1.2,1.5,1.5),f='stern'),None),(.55,1.50,1.42),(-1.6,1.97,1.34),30,roll=-4)],[]),(1,1,[p('5c',m2(fk=dict(pose='shout')),cam=cu('f',10,2,1.2,42,up=.10,roll=-3)),p('5d',m2(dict(aim=(1.45,1.6,1.15),f='stern')),cam=cu('s',10,0,.62,42,up=.06,roll=4))],[(.55,.50)]))
two('06',p('6a',m2(dict(aim=(1.45,1.6,1.30),f='stern')),(-.35,-2.2,.70),(-.18,1.9,1.18),30,roll=-6),p('6b',m2(dict(aim=(1.45,1.6,1.30)),dict(pose='shout'),x=(spot,bul((.40,1.60,1.33),(1,0,.02),.10))),(1.0,-.05,1.18),(.95,1.75,1.16),36,roll=4),y=.60)
three('07',p('7a',m2(None,dict(wind=(-.1,0,0),size=.30),x=(bul((1.16,1.55,1.27),(1,0,0),.075),extra(T.drop,(1.10,1.55,1.17),.012),extra(T.drop,(1.15,1.55,1.13),.010),extra(T.drop,(1.20,1.55,1.18),.011),)),cam=cu('f',20,2,1.35,44,up=.22,roll=-4)),p('7b',m2(dict(aim=(1.45,1.6,1.30),f='shock')),(-.60,-.9,1.55),(-1.05,1.9,1.45),38,roll=3),p('7c',m2(fk=dict(pose='talk')),cam=cu('f',-8,0,1.15,42,up=.10,roll=-3)),y=(.38,.68))
CG=(1.05,1.72,.93)
two('08',p('8a',m2(dict(aim=(-.1,1.45,1.18),look=(0,1.4,1.2),f='stern',lean=(6,0)),None),(-.36,1.42,1.20),(-1.5,1.95,1.38),20,roll=-7),p('8b',m2(None,dict(pose='drive'),x=(lambda S:T.bullet(V(S.PT['cig'])+V((-.075,0,.0)),(1,0,0),.032),)),cam=cu('f',34,-4,.62,46,up=.02,side=-.06,roll=4)),y=.58)
three('09',p('9a',m2(None,dict(pose='drive',cig=0),x=(lambda S:noodlecig(S,.40,.24,.9,9),)),cam=cu('f',38,-4,.62,46,up=.01,side=-.06,roll=-3)),p('9b',m2(None,dict(pose='down',cig=0),x=(lambda S:noodlecig(S,.30,.26,1.0,9),)),cam=cu('f',10,6,1.0,44,up=.06,roll=3)),p('9c',m2(None,dict(pose='drive',cig=0),x=(slurp,)),cam=cu('f',52,0,.72,46,up=.05,side=-.02,roll=-3)),y=(.38,.68))
three('10',p('10a',m2(fk=dict(pose='talk',cig=0)),cam=cu('f',6,0,1.05,42,up=.10,roll=3)),p('10b',m2(dict(aim=(1.45,1.6,1.0),f='talk')),(.1,-2.3,1.2),(-.08,1.9,1.14),34,roll=-4),p('10c',m2(None,dict(pose='hold',cig=0),x=(lambda S:T.cig(T.w_(S.A['f'],'grip'),T.w_(S.A['f'],'head')+V((0,0,.16))-T.w_(S.A['f'],'grip'),k=2.4),)),cam=cu('f',14,2,1.35,42,up=.16,roll=4)),y=(.32,.68))
# ------------------------------------------------------------------ the chase
W=(-.75,0,.10)
two('11',p('11a',m2(fk=dict(pose='shout')),cam=cu('f',4,0,.85,40,up=.08,roll=-6)),p('11b',sc(MEET,dict(at=(1.9,.3),yaw=78,wind=(-.9,-.1,0),pose='drive'),dict(at=(-1.5,2.0),yaw=60,look=(1.9,.3,1),f='shock',lean=(-8,0),gun=0,R=dict(at=(.40,.25,.10),dir=(.5,.6,.6),palm=(0,0,-1),grip=10),L=dict(at=(.40,.2,.18),dir=(.6,.5,.6),palm=(0,0,-1),grip=10)),(spot,extra(tracks,smooth([(1.5,1.8),(.6,1.8),(-.1,1.6),(-.45,1.15),(-.35,.6),(.1,.25),(.8,.15),(1.7,.28)])))),(-.4,-3.6,1.7),(.15,1.2,.92),30,roll=5),y=.46)
RUNK=dict(clip='09_01',t0=.62,f='shout')
full('12',p('12a',sc(dict(at=(-9,0),shift=2,signs=((-4.6,'NO','PARKING'),(-1.6,'NO PARKING','EITHER'),(1.8,'NO','PARKING'),(5,'NO','PARKING'))),dict(at=(1.05,-.2),yaw=78,wind=W,pose='shout',size=.29,n=11),dict(at=(-1.7,-.25),yaw=80,look=(1.,0,1.1),aim=None,R=dict(at=(.22,.30,.42),dir=(0,.6,1),palm=(-1,0,0),grip=62),**RUNK)),(3.0,-2.5,.55),(-.05,-.05,1.02),32,roll=-6))
three('13',p('13a',sc(dict(at=(1.2,0),shift=0,signs=((-1.6,'NO','PARKING'),(4.6,'NO','PARKING'))),dict(at=(1.35,0),yaw=82,z=.10,tilt=(-7,0),wind=W),dict(at=(-2.4,.9),yaw=80,look=(1,0,1),**RUNK)),(.0,-4.1,1.0),(-.05,.4,.98),30,roll=4),p('13b',sc(dict(hole_=0,shift=1.3,signs=((-1.55,'NO','PARKING'),(.35,'REALLY'),(2.0,'NO','PARKING'))),dict(at=(.35,.9),yaw=80,wind=W,pose='glance')),(.2,-3.3,1.5),(.2,1.8,1.42),33,roll=-3),p('13c',sc(MEET,None,dict(at=(-.4,1.),yaw=60,look=(2,-1,.9),f='pant',lean=(24,0),R=dict(at=(.16,.26,-.42),dir=(0,.3,-1),palm=(0,-1,0),grip=20),L=dict(at=(.16,.26,-.42),dir=(0,.3,-1),palm=(0,-1,0),grip=20))),(.6,-1.7,1.15),(.10,1.,1.30),31,roll=3),y=(.36,.70))
SG=dict(at=(-2.0,1.1),yaw=85,f='stern')
two('14',p('14a',sc(MEET,dict(at=(1.55,.75),yaw=-80,wind=(.75,0,.1)),dict(SG,aim=(1.5,.7,1.05))),(-3.15,.40,1.80),(.4,.92,1.12),28,roll=-6),p('14b',sc(MEET,dict(at=(.35,-.05),yaw=-115,wind=(.6,-.4,.1),pose='shout',tilt=(0,9)),None,(bul((1.45,1.1,1.66),(1,0,0),.11),extra(tracks,[(3.4,.9),(2.4,.85),(1.6,.6),(.9,.2),(.35,-.05)]))),(-.55,-2.7,.95),(.38,.6,.86),32,roll=6),y=.52)
BL=(2.05,3.98,1.10)
three('15',p('15a',sc(dict(CRABST),None,None,(bul((-.5,.9,1.22),(1,.30,0),.17),)),(-1.7,-.5,1.0),(1.2,2.6,1.45),30,roll=-4),p('15b',sc(CRABST,None,None,(family,)),(5.2,-2.2,1.35),(5.2,4.15,1.10),34,roll=2),p('15c',sc(CRABST,None,None,(lambda S:family(S,(.8,0,0,0)),)),cam=cu('dad',-30,4,3.2,40,up=.18,roll=-3)),y=(.28,.66))
three('16',p('16a',sc(CRABST,None,None,(lambda S:family(S,(0,0,0,.9),looks=dict(kid=(3.2,4.2,1.6),mum=(7.4,3.4,.7),teen=(7.4,3.4,.7),dad=(7.4,3.2,.7))),bul((1.75,3.6,1.15),(1,0,0),.13))),(5.3,-1.9,1.1),(5.35,4.15,1.02),31,roll=-3),p('16b',sc(CRABST,None,None,(lambda S:family(S,shock=('mum','teen','kid','dad'),skip=('kid',)),crabhalf())),(3.5,-.35,1.0),(3.85,4.15,1.17),31,fn=half,roll=5),p('16c',sc(CRABST,None,None,(lambda S:crabpile(S,0),lambda S:family(S,shock=('mum','teen'),skip=('dad',),looks=dict(kid=(5.2,3.6,.9),teen=(5.0,3.4,.8))),crabhalf('mum',.80))),(5.5,.2,.62),(5.35,4.15,.86),33,fn=half,roll=-4),y=(.32,.66))
full('17',p('17a',sc(CRABST,None,None,(lambda S:[crabpile(S,i) for i in range(4)],)),(1.55,2.35,1.0),(4.6,4.6,.66),29,roll=0))
FAR_=lambda S:[crabpile(S,i) for i in range(4)]
three('18',p('18a',sc(dict(CRABST,signs=((9.2,'NO','PARKING'),)),None,dict(at=(1.75,2.2),yaw=80,look=(3.6,4.1,.5),f='squint',gun=1,R=HIP),(FAR_,)),(1.5,-1.3,1.45),(2.75,3.2,1.12),33,roll=-3),p('18b',sc(dict(CRABST,signs=((9.2,'NO','PARKING'),)),dict(at=(4.1,1.2),yaw=82,wind=W,pose='shout'),dict(at=(1.6,2.3),yaw=60,look=(4,1.2,1.1)),(FAR_,)),(2.7,-3.0,1.15),(3.1,2.,1.0),31,roll=4),p('18c',sc(dict(CRABST,signs=((9.2,'NO','PARKING'),)),None,dict(at=(1.6,2.3),yaw=40,look=(5,1.0,1.1),f='stern')),cam=cu('s',14,2,.62,42,up=.06,roll=-5)),y=(.38,.72))
# ------------------------------------------------------------------ Dry Eye Eel
box=lambda S:T.mailbox((-1.45,3.60))
three('19',p('19a',sc(EELST,None,dict(at=(-1.80,4.30),yaw=62,z=.14,look=(3,1,1.),f='squint',lean=(14,0),R=dict(at=(.12,.30,.30),dir=(0,.3,1),palm=(-1,0,0),grip=62),gun=1),(box,)),(-.7,-.3,1.35),(-1.25,3.8,1.24),34,roll=2),p('19b',sc(dict(EELST,at=(1.4,0),shift=2),dict(at=(1.3,0),yaw=-82,z=.10,tilt=(-7,0),wind=(.75,0,.1))),(-.4,-3.0,.7),(1.05,.2,.80),30,roll=-5),p('19c',sc(EELST,dict(at=(1.7,1.2),yaw=-84,wind=(.75,0,.1),pose='glancer'),dict(at=(-1.1,2.0),yaw=85,aim=(1.8,1.1,1.1),f='stern',lean=(8,0)),(box,)),(3.1,-.5,.50),(.45,1.55,1.02),29,roll=-6),y=(.30,.56))
def left_fire(S): S.fires+=[(V((1.7,1.2,.62)),.30,(.9,0,0),9,3)]; T.bullet((1.35,.8,1.05),(1,.2,0),.13); S.PT.update(b0=(1.35,.8,1.05),b1=(-.3,.5,1.05),br=(1.35,.8,1.08)); licks(S,[(2.5,1.1),(3.1,1.05),(3.7,1.),(4.4,.9)],.10)
three('20',p('20a',sc(EELST,None,None,(left_fire,extra(tracks,[(5.5,.7),(4.4,.9),(3.,1.05),(1.9,1.2)]))),(.9,-1.9,1.05),(1.9,1.3,.85),33,roll=-3),p('20b',sc(EELST,None,None,(eel('drops',-10),)),(3.05,.6,1.65),(3.30,4.15,1.72),42,roll=3),p('20c',sc(EELST,None,None,(eel('drops',-10,dropk=1.5),)),(3.05,2.7,1.95),(3.36,4.1,2.03),44,roll=-3),y=(.30,.66))
page('21',(.34,.30,[p('21a',sc(EELST,None,None,(eel('drops',-10,fall=.045,dropk=1.4),bul((2.62,3.9,1.40),(1,0,0),.12))),(2.65,1.0,1.45),(3.05,4.15,1.66),38,roll=-3)],[]),(1,1,[p('21b',sc(EELST,None,None,(eel('shock',-25,drops=0),eelhalf())),(3.0,.35,1.05),(3.55,4.15,1.24),40,fn=half,roll=5)],[]))
full('22',p('22a',sc(EELST,None,None,(lambda S:eelpile(S,.10),)),(3.34,1.9,.90),(3.42,4.15,.78),38,roll=0))
three('23',p('23a',sc(EELST,None,dict(at=(1.5,2.6),yaw=80,look=(3.4,4.1,.6),f='squint',R=HIP,gun=1),(eelpile,)),(1.6,-.7,1.35),(2.45,3.3,1.05),34,roll=-3),p('23b',sc(MEET,None,dict(at=(0,1),yaw=60,look=(.35,.35,1.30),f='squint',R=dict(at=(.10,.34,.02),dir=(-.55,.6,.6),palm=(-.8,-.5,0),grip=62),gun=1)),(.15,-.95,1.32),(.10,1.,1.43),36,roll=3),p('23c',sc(MEET,dict(at=(.5,.8),yaw=-82,wind=(.75,0,.1),pose='shout')),(-.5,-2.0,.9),(.45,.8,.88),34,roll=-5),y=(.34,.64))
# ------------------------------------------------------------------ Manhole Man
FH=(-.5,-1,0)
page('24',(.26,.30,[p('24a',sc(dict(HOLEL),dict(at=(.10,0),yaw=-86,z=.10,tilt=(-7,0),wind=(.75,0,.1))),(-.7,-3.0,.75),(-.05,.2,.78),32,roll=4)],[]),(.50,.46,[p('24b',sc(HOLE,None,None,(man(.02,(-.3,-1,0),(-2,-3,.9),dict(frown=.3)),)),(-.6,-2.9,.95),(0,0,.62),38,roll=-3)],[]),(1,1,[p('24c',sc(HOLE,dict(at=(3.4,1.4),yaw=88,wind=W),dict(at=(-1.75,.5),yaw=70,look=(0,0,2.1),R=HIP,gun=1),(man(.62,FH,(-1.75,.4,1.6),dict(aa=.5,frown=.6),hands=OPEN),)),(-.5,-4.7,1.0),(-.15,.2,1.28),31,roll=3)],[]))
SM=dict(at=(-2.1,.35),yaw=82,f='stern')
two('25',p('25a',sc(HOLE,dict(at=(2.9,1.5),yaw=-86,wind=(.75,0,.1)),dict(SM,aim=(2.4,1.0,1.55)),(man(.42,(-.9,-.6,0),(-3,.5,1.6),dict(aa=.3)),)),(-.4,-4.2,.85),(.15,.5,1.18),29,roll=-6),p('25b',sc(HOLE,None,None,(man(.42,(-.7,-.8,0),(-3,-1,1.6),dict(blink=1.,shock=.6)),lambda S:T.bullet(V(S.PT['top'])+V((-.88,-.05,.05)),(1,0,0),.07))),(-.6,-2.5,1.65),(-.16,0,1.80),40,roll=4),y=.55)
def offg(S): man(.55,(-.5,-1,0),(1.6,-1.0,3.6),dict(shock=1.,gape=.6),lid=0,hands=(((.42,-.25,1.75),(.4,0,1),(0,-1,.2),8),((-.42,-.25,1.75),(-.4,0,1),(0,-1,.2),8)))(S); grate(Tr((.80,-.7,2.80))@Ry(20)@Rx(128),1.15)(S)
full('26',p('26a',sc(HOLE,None,None,(offg,)),(-.45,-3.7,.75),(.22,0,1.72),33,roll=-7,ground='white',halo=0,fgr=('grate','snakeroot','holerim','holewall')))
three('27',p('27a',sc(HOLE,None,None,(man(.55,(.6,-1,0),(4,-.6,.6),dict(aa=.4),lid=0),grate(Tr((3.1,-.35,.52))@Rz(8)@Rx(90)@Ry(30)),mark(g1=(1.5,-.2,.5)))),(1.0,-4.0,1.05),(1.35,0,1.0),29,roll=-3),p('27b',sc(HOLE,None,None,(going,)),(3.2,-6.6,1.7),(3.75,0,.80),28,roll=3),p('27c',sc(dict(HOLE,signs=()),None,dict(at=(-1.5,.7),yaw=60,look=(2.0,.2,.2),f='squint',tail=False),(going,)),(-3.2,2.9,2.0),(.6,.0,.62),28,roll=-3),y=(.34,.66))
two('28',p('28a',sc(HOLE,None,dict(at=(-1.35,.6),yaw=50,look=(.3,0,.3),f='squint',L=CHIN),(going,)),(-.2,-2.7,1.55),(-.05,.2,.88),32,roll=-3),p('28b',sc(HOLE,None,dict(at=(-1.35,.6),yaw=50,look=(.3,0,.6),f='shock'),(tailout,)),(.1,-3.2,.95),(.25,.2,.92),32,roll=4),y=.52)
three('29',p('29a',sc(HOLE,None,None),(-.2,-1.35,1.55),(0,.05,0),33,roll=-3),p('29b',sc(HOLE,dict(at=(2.4,.4),yaw=-84,wind=(.75,0,.1),pose='talk')),cam=cu('f',10,2,.95,40,up=.10,roll=4)),p('29c',sc(HOLE,dict(at=(2.4,.2),yaw=-88,wind=(.95,0,.1),pose='shout'),dict(at=(-1.5,1.0),yaw=70,look=(2,.2,1),f='calm')),(.4,-3.6,1.0),(.45,.5,.95),30,roll=-5),y=(.34,.62))
full('30',p('30a',sc(dict(HOLE,shift=-1.2),None,dict(at=(-1.75,1.0),yaw=70,look=(0,0,.9),f='shock',L=dict(at=(.30,.30,.15),dir=(0,.6,.8),palm=(0,0,-1),grip=8)),(plunge,)),(.10,-4.1,.8),(-.36,.2,1.22),38,roll=-5))
# ------------------------------------------------------------------ how deep is it?
two('31',p('31a',sc(HOLE,None,dict(at=(-1.3,.55),yaw=55,look=(0,0,0),f='squint')),(-.2,-3.0,1.45),(-.22,.2,.86),32,roll=-3),p('31b',sc(dict(HOLE,signs=((-4.6,'NO','PARKING'),(4.6,'NO','PARKING'))),None,dict(at=(-1.3,.55),yaw=60,look=(1.3,.3,1.6)),(sideman(),)),(.0,-3.5,1.35),(.08,.3,1.05),31,roll=3),y=.46)
three('32',p('32a',sc(HOLE,None,dict(at=(-1.15,.30),yaw=70,aim=(.0,0,.0),look=(0,0,0),f='stern',lean=(6,0)),(sideman(look=(-1.0,-1.6,.75)),)),(-.1,-3.2,1.05),(.02,.2,.98),31,roll=-5),p('32b',sc(HOLE,None,dict(at=(-1.15,.30),yaw=60,look=(0,-.2,0),f='calm',lean=(12,0)),(sideman(look=(-1.0,-1.8,.70),lean=(-.16,-.06)),)),(.02,-.75,4.1),(.05,.12,0),33,roll=0),p('32c',sc(HOLE,None,dict(at=(-1.15,.30),yaw=60,look=(0,-.2,0),f='calm',lean=(12,0)),(sideman(look=(-1.0,-1.8,.70),lean=(-.16,-.06)),)),(-.05,-1.75,.22),(.05,.25,1.22),25,roll=-2),y=(.40,.70),d=0)
two('33',p('33a',sc(HOLE,None,dict(at=(-1.15,.30),yaw=70,look=(1.0,.2,1.55),f='squint'),(sideman(look=(-1.1,.2,1.5),face=dict(aa=.4)),)),(.0,-3.0,1.45),(.06,.2,1.28),32,roll=3),p('33b',sc(HOLE,None,dict(at=(-1.15,.30),yaw=70,look=(1.0,.2,1.55),f='talk')),cam=cu('s',-16,2,.72,42,up=.05,roll=-4)),y=.5)
def heaps(S):
    for i,(x,y) in enumerate(((3.6,4.1),(4.9,4.2),(6.0,4.1),(6.9,4.0))): s_=(1.62,1.42,1.22,.78)[i]; PK.pile((x,y),.36*s_,.30*s_,360,.014,2,seed=3+i,floor=.14); T.eyes_on([(x+u*.12*s_,y-.1*s_,.14+.43*s_) for u in(-1,1)],.058*s_,stalk=.16*s_,lid=.12)
    PK.pile((9.6,4.1),.62,.42,420,.015,5,seed=8,floor=.14); T.eyes_on([(9.6+u*.13,3.94,.72) for u in(-1,1)],.105,lid=.1)
two('34',p('34a',sc(HOLE,None,dict(at=(-1.15,.30),yaw=60,look=(1.0,.2,1.55),f='calm'),(sideman(look=(-1.2,.2,1.5),face=dict(aa=.45)),)),cam=cu('m',14,0,1.35,38,up=.10,roll=3)),p('34b',sc(dict(HOLE,shift=0,signs=((8.4,'NO','PARKING'),(12,'NO','PARKING'))),None,dict(at=(1.9,-.55),yaw=115,look=(5,4,.8),f='squint',tail=False),(heaps,)),(-1.6,-1.6,1.75),(4.0,3.2,1.10),27,roll=-3),y=.46)
full('35',p('35a',sc(None,None,None,(frombelow,)),(0,-.02,-5.2),(0,0,0),146,flat=dict(TnRoad=1.,TnWalk=1.,TnTrim=1.,PkS=1.),roll=0))
for q in('9a','9b','9c'): P[q].update(pl=.55)
P['0a'].update(look='cover')
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
