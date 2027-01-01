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
def half(bpy,R): [f(R) for f in R.S.half]; R.PT.update(R.S.PT)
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
def under(name,top,a,b,y=.27,x=.47,d=.02,bg='white'):
    """a strip along the top, and two upright panels side by side under it"""
    f=lambda u,v:(MG+u*W_,MG+v*H_); m=y+d*(1-2*x); q=[(top,[f(0,0),f(1,0),f(1,y-d),f(0,y+d)]),(a,[f(0,y+d),f(x+.015,m),f(x-.015,1),f(0,1)]),(b,[f(x+.015,m),f(1,y-d),f(1,1),f(x-.015,1)])]
    PAGES.append(dict(name=name,rows=[(i,inset(p_)) for i,p_ in q],bg=bg,bleed=False))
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
G0=dict(at=(1.45,1.75),yaw=-90); S0=dict(at=(-1.55,1.95)); LF=(1.4,1.7,1.05); AF=(1.02,1.70,.99)
FR=(2.35,1.45); AR=(FR[0]-.43,FR[1]-.05,.99)      # when he is shot at: further to the right in his lane
def smooth(P,n=8):
    P=[V(p) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]; o+=[tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in(j/n for j in range(n))]
    return o+[tuple(P[-2])]
def m2(sk={},fk={},st={},x=()): return sc({**MEET,**st},{**G0,**fk} if fk is not None else None,{**S0,'look':LF,**sk} if sk is not None else None,(spots,*x))
def overgun(d=(-.28,1,.42),dist=.36,look=(-.026,-.050,.036),lens=62,roll=0):
    """over the grip of the open gun, the way the reference sheet shows it: d and look in the gun's own frame, so that the whole of it is always in the picture"""
    from mathutils import Quaternion
    def fn(bpy,R):
        M=R.S.gunM; q=M.to_3x3().normalized(); o=R.sc.camera; L=V(look); D=V(d).normalized(); c=M@(L+D*dist); o.rotation_mode='QUATERNION'; r=q@(-D).to_track_quat('-Z','Y').to_matrix(); o.rotation_quaternion=r.to_quaternion()@Quaternion((0,0,1),math.radians(roll)); o.location=c; o.data.lens=lens
    return fn
def ateye(d=(0,-1,0),dist=.6,lens=50,roll=0,up=0,side=0.):
    def fn(bpy,R): e=(V(R.S.PT['eye'])+V(R.S.PT['eye2']))/2+V((0,0,up)); put(R,e+V(d).normalized()*dist,e,lens,roll,side)
    return fn
def athand(dist=.6,lens=50,roll=0,d=(-1,-.4,.12)):
    def fn(bpy,R): e=V(R.S.PT['hand']); put(R,e+V(d).normalized()*dist,e+V((0,0,.02)),lens,roll)
    return fn
def atpocket(dist=.8,lens=42,roll=0,d=(-.10,-1,.10),up=.06):
    """his hand and his pocket, from in front"""
    def fn(bpy,R): a=R.S.A['e']; c=V(R.S.PT['pocket'])+V((0,0,up)); put(R,c+(a.M.to_3x3()@V(d)).normalized()*dist,c,lens,roll)
    return fn
W=(.9,0,.10); WR=(-.9,0,.10)      # the way his fire is blown while he drives to the left, and to the right
def atgun(d=(.5,-.9,.15),dist=.5,lens=50,roll=0,side=0.,up=0):
    """round the revolver in his hand"""
    def fn(bpy,R): M=R.S.gunM; c=M@V((0,-.06,.02)); put(R,c+V(d).normalized()*dist,c+V((0,0,up)),lens,roll,side)
    return fn
full('00',p('0a',sc(None,dict(at=(.42,0),yaw=-35,size=.36,n=11),dict(at=(-.62,.15),yaw=62,aim=(2.6,-1.9,1.35),look=(2.0,-2.6,1.1),f='stern')),(-.10,-3.6,.80),(-.02,0,1.00),44,solid=1,roll=4))
full('01',p('1a',sc(MEET,None,dict(at=(-1.6,2.1),yaw=70,look=(12,2,2.5)),(spots,)),(-14.6,-2.4,1.9),(-4.2,2.9,2.3),25,roll=-3))
full('02',p('2a',sc(dict(MEET,gaps=(),work=None,blank=('TOOTHPASTE & GEESE',)),dict(at=(0,0),yaw=-46,size=.36,n=13)),(-.50,-.86,1.00),(-.02,0,.93),36,roll=5))
# ------------------------------------------------------------------ 1-3. on fire, and in his spot
three('03',p('3a',m2(fk=dict(size=.46)),(-.10,-2.75,1.25),(.22,1.9,1.30),32,roll=2),p('3b',m2(dict(f='talk')),cam=cu('s',16,2,.86,40,up=.05,roll=-3)),p('3c',m2(fk=dict(pose='talk')),cam=cu('f',34,0,1.20,38,up=.04,roll=3)),y=(.40,.69))
two('04',p('4a',m2(dict(yaw=-60,look=(-12,2,.3),f='talk'),fk=dict(size=.36)),(4.4,-3.6,4.4),(-4.2,2.0,.1),31,roll=-3),p('4b',m2(None,dict(pose='talk',size=.24)),(-1.6,-.55,1.25),(5.45,3.35,1.95),43,roll=2),y=.50)
# ------------------------------------------------------------------ 4-6. once round the block. The specks far down the pavement are the crab family
three('05',p('5a',m2(fk=dict(pose='shout')),cam=cu('f',30,2,1.20,40,up=.03,roll=-5)),p('5b',m2(dict(f='talk',yaw=20,look=(.2,.1,1.1)),dict(at=(.35,-.05),yaw=-88,wind=W)),(-.4,-3.2,1.2),(-.42,1.0,1.12),31,roll=3),p('5c',m2(dict(yaw=-70,look=(-3.4,-.1,1.1)),dict(at=(-3.5,-.10),yaw=-86,wind=W,pose='backt')),cam=cu('f',4,3,1.35,40,up=.08,side=.12,roll=-4)),y=(.30,.68))
three('06',p('6a',m2(dict(yaw=-85,look=(-22,4,1),t0=2.2),dict(at=(-24.2,4.4),yaw=196,wind=(0,-.9,0),size=.62,k=1.6,n=11),x=(extra(tracks,smooth([(-3.,0),(-12,-.2),(-19,.1),(-22.6,1.2),(-23.9,2.6),(-24.2,4.0)])),)),(1.0,.7,1.75),(-20.,2.5,1.60),34,roll=-4),p('6b',m2(dict(at=(-1.55,1.95),yaw=-40,look=(-8,-3,1.4)),None,x=(walkers(36.),)),(-4.1,.35,1.45),(1.9,2.35,1.40),34),p('6c',m2(dict(at=(-1.0,2.2),yaw=95,look=(19,3,1.)),dict(at=(18.0,.9),yaw=-34,wind=(.2,.8,0),size=.62,k=1.6,n=11,tilt=(0,-9)),x=(extra(tracks,smooth([(20,14),(19.8,8),(19.4,4.4),(18.4,1.6)])),walkers(27.))),(-3.4,.9,1.78),(16.5,3.0,1.55),34,roll=4),y=(.34,.62),d=.02)
STOPT=smooth([(9.,.1),(5.4,.2),(3.4,.7),(2.3,1.5),(1.45,1.75)])
three('07',p('7a',m2(dict(f='shock',lean=(-7,0)),dict(tilt=(-5,0),wind=(-.7,0,.2),size=.36),x=(extra(tracks,STOPT),)),(-.2,-3.5,.62),(.12,1.7,1.12),32,roll=-6),p('7b',m2(dict(f='talk',L=dict(at=(.10,.42,.05),dir=(0,.8,.5),palm=(-1,0,.4),grip=20))),cam=cu('s',-14,2,.92,40,up=.07,roll=3)),p('7c',m2(fk=dict(pose='talk')),cam=cu('f',38,-4,1.12,40,up=.05,roll=-4)),y=(.42,.70))
two('08',p('8a',m2(dict(R=dict(at=(.10,.52,.22),dir=(0,1,.1),palm=(-1,0,0),grip=62,point=1),f='stern')),(.40,-1.3,1.25),(-.55,1.9,1.38),36,roll=3),p('8b',m2(fk=dict(pose='shout')),cam=cu('f',-34,0,1.10,40,up=.10,side=-.13,roll=4)),y=.52)
two('09',p('9a',m2(dict(aim=(1.45,1.6,1.15),look=(1.2,1.5,1.5),f='stern'),None),cam=atgun((.50,-.86,.10),.62,38,-5,.10,.02)),p('9b',m2(dict(yaw=-30,look=(-4.,.2,1),f='shock',lean=(-8,0)),dict(at=(-3.95,.10),yaw=-84,wind=(1.,0,.1),size=.36,pose='talk',tilt=(4,0)),x=(extra(tracks,smooth([(1.5,1.8),(1.3,.9),(.4,.35),(-1.,.15),(-3.6,.10)])),)),(-2.6,-3.9,1.1),(-2.65,1.0,1.0),31,roll=5),y=.48)
three('10',p('10a',m2(dict(yaw=-85,look=(-22,4,1)),dict(at=(-22.6,1.9),yaw=-150,wind=(.6,-.5,0),size=.75,k=1.5,n=11,tilt=(0,8)),x=(extra(tracks,smooth([(1.,.6),(-4,0),(-12,-.2),(-19,.0),(-22,1.2)])),)),(5.4,-3.6,5.6),(-13.,2.1,.3),36,roll=3),p('10b',m2(dict(R=dict(at=(.0,.50,.06),dir=(-.2,.85,.35),palm=(-1,0,0),grip=62),look=(-1.2,1.9,1.0)),None,x=(opengun(7),)),cam=overgun(dist=.36,look=(-.022,-.05,.055),lens=62)),p('10c',m2(None,dict(at=(17.2,1.2),yaw=-62,wind=(.8,.5,0),size=.36,tilt=(0,-10)),x=(extra(tracks,smooth([(20,14),(19.8,7),(19.2,3.2),(17.2,1.2)])),walkers(12.6,phase=.3))),(15.25,-3.05,.80),(15.2,2.0,1.30),27,roll=-6),y=(.32,.61))
# ------------------------------------------------------------------ 7-10. two cigarettes. The crabs come closer behind him
three('11',p('11a',m2(dict(aim=AR,f='stern'),dict(at=FR,size=.40),x=(walkers(10.6,phase=.2),)),(-1.75,-1.55,1.18),(.55,2.05,1.24),29,roll=-6),p('11b',m2(None,dict(pose='drive'),x=(lambda S:bul(tuple(V(S.PT['cig'])+V((-.062,0,.012))),(1,0,-.12),.034,tl=.16)(S),)),cam=cu('f',38,-2,.50,44,up=.01,side=-.13,roll=4)),p('11c',m2(None,dict(pose='drive',cig=0),x=(fling,)),cam=cu('f',42,-4,1.10,36,up=.17,side=-.12,roll=-4)),y=(.42,.66))
full('12',p('12a',m2(None,dict(pose='slurp',cig=0,size=.34),x=(lambda S:slurping(S,15,.50,1.5,seed=8,up=.06,alt=0),)),cam=cu('f',34,-4,1.02,34,up=.06,side=-.06,roll=-6),ground='white',halo=0,fgr=('fire','runner','kart')))
two('13',p('13a',m2(dict(f='shout',look=(1.4,1.5,1.3)),None),cam=cu('s',18,0,.72,38,up=.06,roll=-4)),p('13b',m2(fk=dict(pose='talk',cig=0)),cam=cu('f',28,0,.98,40,up=.13,roll=3)),y=.50)
three('14',p('14a',m2(dict(aim=(1.95,.80,.99),look=(2.2,.8,1.1),f='stern'),dict(at=(2.40,.85),pose='munch',size=.40),x=(walkers(7.6,phase=.7),)),(-2.7,1.25,1.78),(.6,1.98,1.12),29,roll=-5),p('14b',m2(None,dict(pose='munch'),x=(lambda S:bul(tuple(V(S.PT['cig'])+V((-.030,0,.004))),(1,0,-.05),.030,tl=.13)(S),)),cam=cu('f',52,0,.36,44,up=.0,side=-.10,roll=-3)),p('14c',m2(None,dict(pose='munch',cig=0),x=(lambda S:slurping(S,26,.90,1.2,seed=12,up=.20,side=(.1,1.6)),)),cam=cu('f',30,-4,1.05,36,up=.07,side=-.20,roll=5),ground='white',halo=0,fgr=('fire','runner','kart')),y=(.37,.56))
DO=[(1.45+1.15*math.cos(a)-1.15,.55+1.15*math.sin(a)) for a in(.9-.42*i for i in range(16))]
three('15',p('15a',m2(None,dict(pose='talk',cig=0),x=(walkers(4.6,phase=.3),)),(-.75,2.75,1.36),(3.6,2.18,.95),32,roll=3),p('15b',m2(dict(yaw=60,look=(.4,.3,.8),f='shock',lean=(-6,0)),dict(at=(.98,-.40),yaw=-128,wind=(.9,.5,0),cig=0,size=.40,tilt=(0,14)),x=(extra(tracks,smooth(DO)),drift,walkers(5.4,phase=.6))),(-.6,-4.0,2.5),(.75,.55,.50),30,roll=-9),p('15c',m2(None,dict(at=(1.6,-.30),yaw=86,wind=WR,pose='backr',cig=0,size=.36),x=(walkers(3.6,phase=.9),extra(tracks,smooth([(-1.4,.4),(-.4,-.1),(1.6,-.30)])))),(.2,-3.5,1.15),(3.0,1.5,1.22),29,roll=4),y=(.27,.66))
# ------------------------------------------------------------------ 11-13. the crab family
ROADS=dict(at=(3.3,.35),yaw=150,look=(5.4,4.1,1.15),aim=(5.5,4.1,1.15),tail=False)      # on the road, on the right of the picture, so that the four of them and Mr. Finley stand in one line in front of him
SQ=dict(at=(.35,3.05),aim=(10.4,4.0,1.15),look=(9.,3.9,1.15))
three('16',p('16a',m2({**SQ,'f':'squint'},None),cam=cu('s',30,2,1.10,40,up=.02,side=.10,roll=-4)),p('16b',sc(CRABST,None,None,(lambda S:family(S,(0,.9,0,0),looks=dict(kid=(3.6,2.9,2.4)),yaws=(35,-20,-25,-25)),)),(4.75,.95,.80),(4.55,4.15,.88),34,roll=2),p('16c',sc(CRABST,None,None,(lambda S:family(S,(.9,0,0,0),looks=dict(dad=(4.6,1.2,.5))),)),cam=cu('dad',-30,4,3.5,40,up=.28,roll=-3)),y=(.33,.66))
two('17',p('17a',sc(CRABST,None,None,(lambda S:family(S,(0,0,0,.9),looks=dict(kid=(3.4,2.6,2.0),teen=(4.2,2.4,1.9)),yaws=(35,-20,-25,-20)),)),cam=cu('teen',-14,2,2.9,36,up=.22,side=-.45,roll=3)),p('17b',sc(CRABST,dict(at=(9.0,2.75),yaw=-62,cig=0,size=.75,n=11,k=2.1),dict(ROADS,f='stern',at=(3.1,.15)),(lambda S:family(S,(0,0,0,0),yaws=(5,-15,-20,-25)),)),(-.9,.8,2.25),(5.4,2.60,1.1),29,roll=-4),y=.46)
full('18',p('18a',sc(dict(MEET,blank=('LARGE SHOES','BURGERS $0.00')),None,dict(at=(-.6,1.6),yaw=86,aim=(3.6,3.6,1.0),look=(3.6,3.6,1.),f='shout',lean=(6,0)),(spots,)),(.75,-1.45,.85),(.02,1.75,1.18),34,roll=-9))
def fam(S,shock,skip=(),pile=()): family(S,shock=shock,skip=skip); [crabpile(S,i) for i in pile]
three('19',p('19a',sc(CRABST,None,None,(lambda S:family(S,shock=WHO,skip=('teen',)),crabhalf())),(3.35,-.35,1.0),(3.75,4.15,1.20),31,fn=half,roll=5),p('19b',sc(CRABST,None,None,(lambda S:fam(S,('kid','mum','teen'),('dad',),(0,)),crabhalf('kid',.52),crabhalf('mum',.85))),(5.65,.2,.75),(5.45,4.15,.96),31,fn=half,roll=-4),p('19c',sc(CRABST,None,None,(lambda S:fam(S,('teen',),('dad','kid','mum'),(1,2)),crabhalf('teen',.64))),(7.65,1.2,.70),(7.45,4.15,.74),36,fn=half,roll=4),y=(.36,.70))
two('20',p('20a',sc(dict(CRABST),None,None,(piles,)),(1.55,1.70,1.10),(4.35,4.35,.62),31,roll=0),p('20b',sc(CRABST,None,None,(lambda S:[crabpile(S,0,look=(5.4,2.9,.45),lid=.25,yaw=14),crabpile(S,1,look=(4.0,2.2,.95),lid=.3)],)),(3.80,1.45,.95),(3.74,4.15,.62),34,roll=2),y=.60)
two('21',p('21a',sc(CRABST,None,None,(eating,)),(3.6,.75,.95),(3.75,4.15,.68),37,roll=-3),p('21b',sc(MEET,dict(at=(DOOR-.15,3.75),yaw=186,wind=(-.1,-.6,.2),pose='backt',cig=1,size=.36,z=.14),None,(extra(tracks,smooth([(6,.4),(9.5,.6),(11.9,2.2),(12.5,4.1)])),)),(DOOR-1.7,.75,1.35),(DOOR-.25,4.2,1.42),35,roll=4),y=.50)
# ------------------------------------------------------------------ 14. eating your child
full('22',p('22a',sc(CRABST,None,dict(at=(1.6,2.3),yaw=40,look=(5,1.0,1.1),f='stern')),cam=cu('s',12,0,.66,36,up=.06,roll=-5)))
three('23',p('23a',sc(CRABST,None,dict(at=(1.45,2.45),yaw=66,look=(3.6,4.1,.5),f='squint',gun=1,R=HIP),(eating,)),(1.3,-1.6,1.45),(2.75,3.3,1.10),33,roll=-3),p('23b',sc(CRABST,None,None,(eating,)),(3.60,1.55,1.0),(3.65,4.0,.72),36,roll=4),p('23c',sc(CRABST,None,dict(at=(1.6,2.3),yaw=40,look=(4.2,1.4,1.0),f='talk'),(piles,)),cam=cu('s',-26,-6,.96,40,up=.05,side=.17,roll=4)),y=(.37,.66))
# ------------------------------------------------------------------ 15-19. the office
SR=dict(at=(-1.35,1.05),yaw=80,look=(1.5,1.3,1.6)); IN=lambda sk={},*x,**k:sc(None,None,{**SR,**sk} if sk is not None else None,((lambda S:room(S,**k)),*x))
OPEN=dict(at=(.0,.50,.06),dir=(-.2,.85,.35),palm=(-1,0,0),grip=62)
three('24',p('24a',sc(MEET,None,dict(at=(9.6,2.6),yaw=70,R=OPEN,look=(9.9,2.8,1.)),(opengun(1),)),cam=overgun((-.34,1,.36),.36,(-.022,-.05,.040),62,roll=-5)),p('24b',sc(MEET,None,dict(at=(DOOR-.25,3.95),yaw=172,look=(DOOR,9,1.4),z=.14,gun=1,R=HIP,tail=False)),(DOOR-1.4,-1.7,1.35),(DOOR-.1,5.2,1.95),29,roll=-3),p('24c',IN(dict(at=(-1.75,.75),yaw=84),eel('stand',-60)),(-.05,-2.9,1.50),(-.12,1.2,1.12),35,roll=2),y=(.24,.66))
three('25',p('25a',IN(dict(f='talk'),eel('stand',-72)),(-.05,-2.35,1.35),(.02,1.2,1.32),31,roll=-3),p('25b',IN(None,eel('ask',-50)),cam=cu('e',-22,3,.58,46,up=.03,side=-.09,roll=-4)),p('25c',IN(dict(f='talk',L=dict(at=(.24,.36,.16),dir=(.5,.8,.3),palm=(0,.2,1),grip=8),R=dict(at=(.24,.36,.12),dir=(.5,.8,.3),palm=(0,.2,1),grip=8)),eel('stand',-72)),cam=cu('s',-22,2,1.0,40,up=.0,side=.16,roll=3)),y=(.38,.67))
three('26',p('26a',IN(None,eel('stare',-40)),cam=cu('e',-38,2,.80,42,up=.03,roll=-2)),p('26b',IN(dict(f='squint'),eel('stare',-72)),(.1,-3.3,1.0),(.1,1.2,1.12),32,roll=2),p('26c',IN(None,eel('pocket',-52),pocket),cam=atpocket(.74,42,4,up=.05)),y=(.33,.63))
p('27a',IN(dict(f='shock',lean=(-7,0),gun=1,R=HIP),eel('pocket',-72),pocket),cam=cu('s',14,2,1.16,40,up=.05,roll=5)); p('27b',IN(dict(at=(-1.0,.35),yaw=100,aim=(1.45,1.3,1.30),f='shout',tail=False),eel('pocket',-72),pocket,lambda S:S.PT.update(chest=tuple(S.A['e'].M@V((.02,-.17,1.33))))),(-2.05,-1.55,1.75),(-.08,.85,.98),43,roll=-4); p('27c',IN(None,eel('shock',-52,z=.42),eelhalf(1.62)),(.75,-1.75,.75),(1.60,1.35,1.28),50,fn=half,roll=3)
under('27','27a','27b','27c',.30,.43)      # he goes to spaghetti from the chest down: an upright panel, and nothing of the shot lies over his head
two('28',p('28a',IN(None,eelpile),(.90,-1.35,.80),(1.10,1.1,.36),35,roll=-3),p('28b',IN(dict(at=(-.1,.95),yaw=40,look=(.35,.35,1.72),f='squint',R=dict(at=(.30,.36,.16),dir=(-.1,.3,1),palm=(-.3,-1,0),grip=40)),holdrop,eelpile),cam=cu('s',2,0,1.05,38,up=.0,side=-.14,roll=4)),y=.50)
UP=dict(at=(-.1,.95),yaw=20,look=(.15,.35,4.6),f='calm',lean=(-9,0),R=dict(at=(-.02,-.06,.84),dir=(-.8,.1,-.5),palm=(0,0,-1),grip=40,pole=(1,-.1,.2)))
two('29',p('29a',IN(dict(UP,f='shock'),lambda S:dropin(S,face=(1.,-.3,.1),gap=.17,fall=.58,r=.024),desk=0),cam=ateye((1.,-.3,.06),.80,33,-3,.155)),p('29b',IN(dict(at=(-.1,.95),yaw=20,look=(.6,-3,2.0),f='shock'),eyes,desk=0),cam=ateye((.25,-1,.10),.56,36,4,.0)),y=.52)
# ------------------------------------------------------------------ 20. enough justice: the heap in front of him, then the heaps on the street
three('30',p('30a',IN(dict(at=(-.1,.95),yaw=70,R=OPEN,look=(.3,1.2,1.)),opengun(0),desk=0),cam=overgun(dist=.36,look=(-.022,-.05,.055),lens=62)),p('30b',IN(dict(at=(.05,1.15),yaw=84,look=(1.5,1.2,.4),f='calm',gun=1,R=HIP),eelpile),(.7,-2.3,1.25),(.72,1.2,.92),31,roll=2),p('30c',sc(MEET,None,dict(at=(11.3,3.35),yaw=-82,look=(5,4.1,.4),f='calm',gun=1,R=HIP,tail=False),(piles,)),(12.75,2.75,1.75),(6.6,3.95,.98),30,roll=-3),y=(.28,.62))
full('31',p('31a',sc(dict(MEET,blank=('TOOTHPASTE & GEESE',)),None,dict(at=(4.05,1.15),yaw=-62,look=(.5,1.5,1.1),f='calm',gun=1,R=HIP,tail=False),(heap4,)),(.95,1.35,1.25),(4.02,2.97,1.05),22.5,roll=-12))
for q in('11c','12a','14c'): P[q].update(pl=.55)
P['0a'].update(look='cover')
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
