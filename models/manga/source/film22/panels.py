"""FLIPPED, chapter 22: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
"""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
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
    import town as T; bpy.context.view_layer.update(); [T.flames(R,at,size,wind,seed,0,n) for at,size,wind,n,seed in getattr(R.S,'fires',())]
    if hasattr(R.S,'half'): R.S.R=R; R.S.half(R)
    R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    k={**getattr(scene,'pk',{}),**k}; P[id]=dict(s='X',t=0.,set={**getattr(scene,'env',{}),**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fn) if f]),**k); return id
PAGES=[]
FULL=(-.095,-.07,1.095,1.09); W_,H_=PW-2*MG,PH-2*MG-FOOT
def page(name,*rows,bg='white',edge='',inside=0):
    """rows of (y of the lower edge at the left, the same at the right, [panel ids], [(x at the top, x at the bottom) of each upright gutter]). Shares of the safe area. edge: sides (l t r b) that run off the paper. inside=1: no word leaves its own panel"""
    x0,x1=FULL[0] if 'l' in edge else 0,FULL[2] if 'r' in edge else 1; o=[]; tl=tr=FULL[1] if 't' in edge else 0
    for n,(bl,br,ids,cuts) in enumerate(rows):
        if n==len(rows)-1 and 'b' in edge: bl=br=FULL[3]
        U=lambda x:(x,tl+(tr-tl)*x); B=lambda x:(x,bl+(br-bl)*x); C=[(x0,x0),*cuts,(x1,x1)]
        for i,id in enumerate(ids): (a,b),(c,d)=C[i],C[i+1]; o.append((id,inset([(MG+x*W_,MG+y*H_) for x,y in(U(a),U(c),B(d),B(b))])))
        tl,tr=bl,br
    PAGES.append(dict(name=name,rows=o,bg=bg,bleed='b' in edge,inside=inside))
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
def pt(key,at,lens=50,up=0,side=0.,roll=0):
    """round a place the scene wrote down, seen from `at` metres away from it"""
    def fn(bpy,R): c=V(R.S.PT[key]) if key in R.S.PT else V(R.A[key].mouth(0)); put(R,c+V(at),c+V((0,0,up)),lens,roll,side)
    return fn
FACE={}
NI=dict(flat=dict(HsPapA=.34,HsPapB=.62,HsFloor=.34,HsCeil=.46,HsPath=1.,HsTrim=.13))
ST=dict(flat=dict(ShTile=.0,ShBoard=.24))      # the store: a white floor with thin lines, so that the arrows are red and alone
WH=dict(flat=dict(ShTile=.24,ShG=.62))
LT=dict(floor=.05)
HM_=dict(flat=dict(HsPapA=0.,HsPapB=.10,HsFloor=.07,HsCeil=.10))
NT=dict(flat=dict(HsPapA=.24,HsPapB=.46,HsFloor=.24,HsCeil=.34,HsTrim=.13))
MU=dict(flat=dict(HsPapB=.46,PkG=.34,HsPapA=.13)); DAYM=dict(flat=dict(HsPapB=.13,PkG=.34))
BRD=dict(flat=dict(TnWall=.13,PkG=.24,PkWood=.62))
STT=dict(flat=dict(TnWall=.07,TnRoad=.13,Strap=0.,StrapInk=1.))
KI=dict(flat=dict(HsPapA=0.,PkG=.34,PkS=.13))      # the kitchen: white tiles, so that the patties are red and alone
KD=dict(flat=dict(HsPapA=.34,PkG=.46,PkS=.24))      # late
EX=dict(flat=dict(TnWall=.07,TnRoad=.13,TnGlass=.34,TnWalk=0.))
NX=dict(flat=dict(TnWall=.34,TnRoad=.46,TnGlass=.0,TnWalk=.24),sky=1.)
# ------------------------------------------------------------------ the job
full('01',p('1a',outside22,(-.9,-10.4,1.2),(.4,2,4.1),33,roll=-2,**EX))
three('02',p('2a',boss('calm','talk'),(.0,-3.6,1.6),(0,0,1.60),36,roll=-3,**KI),p('2b',boss('talk','calm'),cam=cu('s',-26,-2,.95,42,up=.07,side=-.13,roll=3),**KI),p('2c',boss('calm','talk2'),cam=cu('b',24,-2,.95,42,up=.06,side=-.13,roll=-3),**KI),y=(.36,.68),inside=1)
full('03',p('3a',rulewall,(-.5,-4.6,1.3),(0,3,2.55),34,roll=-2,**KI))
two('04',p('4a',hatgift,(.0,-3.0,1.6),(0,0,1.60),38,roll=3,**KI),p('4b',twohats,(-.1,-2.9,1.65),(.05,0,1.72),40,roll=-3,**KI),y=.48,inside=1)
full('05',p('5a',longline,(-1.25,-12.0,2.35),(.20,-3.0,1.35),32,roll=-2,**KI))
# ------------------------------------------------------------------ the questions
three('06',p('6a',q_('talk'),(-.15,-1.9,1.55),(.0,.5,1.33),33,roll=-3,**KI),p('6b',alone,cam=pt('p0',(.25,-1.1,.55),40,.12,roll=3),**KI),p('6c',q_('squint',20),cam=cu('s',-14,-4,1.0,42,up=.13,side=.16,roll=-3),**KI),y=(.40,.64),inside=1)
two('07',p('7a',q_('stern',16,(0,-4,1.3),sm=(steam((0,-.05,GZ),4,2,.5,.05),)),(-.2,-2.1,1.5),(.0,.5,1.38),33,roll=3,**KI),p('7b',burns,cam=pt('p0',(-.25,-1.3,.60),40,.22,roll=-3),**KI),y=.5,inside=1)
three('08',p('8a',cops(1),(.15,-2.1,1.5),(-.10,.4,1.36),34,roll=-3,**KI),p('8b',cops(0),(-.15,-2.1,1.5),(.10,.4,1.36),34,roll=3,**KI),p('8c',alone,cam=pt('p0',(-.30,-1.1,.60),40,.12,roll=-3),**KI),y=(.38,.76),inside=1)
two('09',p('9a',apart,(-.05,-3.1,1.65),(-.05,.3,1.30),34,roll=-3,**KI),p('9b',apart,cam=pt('p1',(.25,-1.3,.55),40,.20,roll=3),**KI),y=.56,inside=1)
full('10',p('10a',allburnt,(-1.25,-12.0,2.35),(.20,-3.0,1.55),32,roll=-2,**KD))
# ------------------------------------------------------------------ the customers
three('11',p('11a',order22('calm',dict(dad=dict(mouth=.6))),(-.15,-4.5,1.55),(.02,0,1.18),34,roll=-3,**KI),p('11b',order22('talk'),cam=cu('s',-16,-2,.95,42,up=.06,side=-.14,roll=3),**KI),p('11c',order22('calm',dict(dad=dict(mouth=.7,brow=-.5))),cam=cu('dad',-34,5,2.0,42,up=.30,side=-.20,roll=-3),**KI),y=(.40,.69),inside=1)
two('12',p('12a',order22('talk',burger=1,bill=1,**GIVE),(.25,-3.3,1.65),(.42,0,1.34),37,roll=3,**KI),p('12b',order22('half',dict(kid=dict(mouth=.9,lid=0),dad=dict(mouth=.3,lid=0),mum=dict(lid=0),teen=dict(lid=0)),burger=1,bill=1,**GIVE),cam=cu('kid',-34,8,1.3,38,up=.20,side=-.12,roll=-3),**KI),y=.5,inside=1)
full('13',p('13a',feast,(-.1,-5.0,1.55),(0,.3,1.85),33,roll=-2,**KI))
two('14',p('14a',tired,(-.1,-3.2,1.55),(.1,.8,1.55),34,roll=-2,**KI),p('14b',board(450),cam=pt('c',(.3,-5.0,-.2),40,0,roll=3),**KI),y=.60,inside=1)
# ------------------------------------------------------------------ closing time
two('15',p('15a',indoor,(-.3,-4.2,1.6),(.0,1,1.45),32,roll=-3,**KD),p('15b',indoor,cam=cu('s',-20,-3,1.0,42,up=.06,side=-.12,roll=3),**KD),y=.54,inside=1)
two('16',p('16a',arrive('sad','talk'),(.0,-2.3,1.60),(0,.6,1.45),36,roll=-3,**KD),p('16b',arrive('talk','sad'),cam=cu('s',18,-3,.90,42,up=.06,side=.14,roll=4),**KD),y=.52,inside=1)
three('17',p('17a',gift('calm','talk'),(.0,-2.0,1.60),(-.02,.6,1.52),38,roll=3,**KD),p('17b',holdsit('squint'),cam=cu('s',14,-3,1.0,40,up=.06,side=.10,roll=-3),**KD),p('17c',arrive('calm','talk2'),cam=cu('w',-14,-2,.95,42,up=.08,side=.16,roll=3),**KD),y=(.38,.69),inside=1)
two('18',p('18a',slide,cam=pt('c',(-.20,-.95,.45),38,.08,side=.14,roll=-4),**KD),p('18b',gentle,(-.55,-1.3,1.45),(.12,.4,1.30),36,roll=3,**KD),y=.42,inside=1)
full('19',p('19a',flip1,(-.15,-2.75,1.20),(-.05,.5,1.92),30,roll=-4,**KI))
# ------------------------------------------------------------------ they all do
three('20',p('20a',flop,cam=pt('c',(.20,-1.0,.50),38,.05,side=.06,roll=3),**KI),p('20b',board(449),cam=pt('c',(-.3,-5.0,.2),44,0,roll=-3),**KI),p('20c',hetalks,(.1,-2.3,1.55),(.02,.6,1.45),36,roll=3,**KI),y=(.30,.54),inside=1)
three('21',*[p('21'+'abc'[i],again(i),(.0,-2.9,1.55),(.1,.5,1.48),36,roll=(-3,0,3)[i],**KI) for i in range(3)],y=(.34,.67),inside=1)
full('22',p('22a',forty,(-.1,-4.1,1.15),(.0,.5,2.45),32,roll=-4,**KI))
full('23',p('23a',sky200,(.0,-2.2,6.7),(.0,.35,1.1),30,roll=6,**KI))
three('24',p('24a',board(212),cam=pt('c',(.3,-5.0,.2),44,0,roll=3),**KI),p('24b',board(96),cam=pt('c',(-.3,-4.0,-.1),44,0,roll=-3),**KI),p('24c',board(1),cam=pt('c',(.2,-3.0,.1),44,0,roll=3),**KI),y=(.33,.66),inside=1)
two('25',p('25a',lastone,(.0,-2.3,1.60),(0,.5,1.40),35,roll=-3,**KI),p('25b',itsyou('sad'),(-.45,-1.3,1.50),(.10,.5,1.34),34,roll=3,**KI),y=.5,inside=1)
full('26',p('26a',lastflip2,(-.15,-2.7,1.20),(-.05,.5,1.88),30,roll=-3,**KI))
two('27',p('27a',board(0),cam=pt('c',(.25,-3.6,-.1),40,0,roll=-2),**KI),p('27b',nothingowed,(-.1,-3.7,1.6),(-.12,0,1.52),35,roll=3,**KI),y=.40,inside=1)
# ------------------------------------------------------------------ the window
two('28',p('28a',ding,(.1,-2.9,1.6),(-.05,.6,1.48),36,roll=-3,**KI),p('28b',ding,cam=cu('s',-10,-2,.95,42,up=.06,side=-.10,roll=3),**KI),y=.52,inside=1)
full('29',p('29a',window_('drive','wide'),(-.55,-5.0,1.15),(-.05,1,1.95),33,roll=-3,**NX))
three('30',p('30a',window_('talk','calm'),(-.1,-4.1,1.4),(.05,.4,1.50),33,roll=-3,**NX),p('30b',window_('talk','talk'),cam=cu('s',-12,-2,1.05,42,up=.08,side=.13,roll=3),**NX),p('30c',window_('shout','calm'),cam=cu('f',26,3,1.35,40,up=.05,side=.18,roll=-4),**NX),y=(.38,.69),inside=1)
two('31',p('31a',cardgone('wide','talk'),(.35,-1.7,1.55),(.52,1.2,1.62),38,roll=-3,**NX),p('31b',cardgone('squint','sad',0),cam=cu('s',-4,-2,1.15,42,up=.02,side=-.06,roll=3),**NX),y=.54,inside=1)
# ------------------------------------------------------------------ nothing
two('32',p('32a',walkout,(-.1,-5.2,1.5),(-.1,0,1.62),38,roll=-2,**EX),p('32b',walkout,cam=cu('s',16,-2,1.1,42,up=.05,side=.16,roll=3),**EX),y=.55,inside=1)
full('33',p('33a',nothing,(-.3,-5.0,1.0),(-.12,2,2.25),32,roll=0,**EX))
full('00',p('0a',cover,(.15,-3.9,1.25),(-.12,0,1.72),40,roll=-4))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
