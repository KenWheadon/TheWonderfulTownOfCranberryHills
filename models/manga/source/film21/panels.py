"""ODD JOBS, chapter 21: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ help wanted
full('01',p('1a',board21,(-.3,-7.6,1.35),(0,0,3.05),33,roll=-2,**BRD))
three('02',p('2a',atboard('talk','talk'),(0,-3.9,1.6),(0,-.9,1.62),36,roll=-3,**BRD),p('2b',atboard('calm','talk2'),cam=cu('w',-14,-2,.95,42,up=.06,side=-.16,roll=3),**BRD),p('2c',atboard('talk'),cam=cu('s',16,-2,.95,42,up=.06,side=.14,roll=-3),**BRD),y=(.36,.68),inside=1)
# ------------------------------------------------------------------ one: the carts
full('03',p('3a',firstjob,(2.1,-10.6,1.0),(3.9,8,7.0),35,roll=-2,**LT))
two('04',p('4a',withtodd('calm','talk'),(TX,-5.9,1.6),(TX,-2.7,1.52),38,roll=-3,**LT),p('4b',withtodd('talk','sad'),cam=cu('s',-22,-2,.95,42,up=.07,side=-.10,roll=3),**LT),y=.5,inside=1)
two('05',p('5a',inch,cam=pt('wh',(-.75,-1.0,.20),34,.10,side=.10,roll=-5),**LT),p('5b',warn,(CX_-1.9,-5.2,1.6),(CX_-.45,-2.6,1.48),34,roll=3,**LT),y=.42,inside=1)
two('06',p('6a',rolloff,cam=pt('c',(1.3,-2.9,.65),34,.45,side=-.45,roll=-5),**LT),p('6b',freeze,cam=cu('s',20,-3,1.25,38,up=.02,side=.12,roll=4),**LT),y=.48,inside=1)
full('07',p('7a',shootcart,(CX_-4.9,-9.6,1.3),(CX_-.25,-3.1,2.2),33,roll=-7,**LT))
two('08',p('8a',halfcart,(.0,-2.3,1.1),(-.25,.1,.62),36,roll=-4,**LT),p('8b',nobodymove,(CX_+.95,-.9,1.35),(CX_-.25,-3.9,1.30),33,roll=3,**LT),y=.52,inside=1)
full('09',p('9a',custody,(CX_-1.6,-7.6,1.35),(CX_+1.1,2,3.7),35,roll=-3,**LT))
two('10',p('10a',withtodd('calm','talk2',chain=1,crowd=1),(TX+.2,-6.6,1.65),(TX-.1,-2.0,1.45),36,roll=-3,**LT),p('10b',withtodd('stern','sad',chain=1),cam=cu('s',-16,-3,.85,42,up=.07,side=-.12,roll=4),**LT),y=.54,inside=1)
two('11',p('11a',withtodd('half','talk',n=10,chain=1),(TX+.05,-5.4,1.65),(TX,-2.7,1.66),38,roll=3,**LT),p('11b',payday1,(1.25,-8.6,1.5),(1.3,0,1.75),33,roll=0,**LT),y=.5,inside=1)
# ------------------------------------------------------------------ two: the crossing
full('12',p('12a',secondjob,(-.4,-10.2,1.1),(.0,2,4.3),38,roll=-2,**STT))
three('13',p('13a',cancross('talk','talk'),(.0,-6.2,1.5),(0,-3.1,1.30),40,roll=-3,**STT),p('13b',cancross('calm','talk2'),cam=cu('n',-16,2,.95,42,up=.06,side=-.16,roll=3),**STT),p('13c',cancross('squint'),cam=cu('s',14,-3,.90,42,up=.07,side=.14,roll=-4),**STT),y=(.37,.68),inside=1)
full('14',p('14a',hecomes,cam=pt('k',(-.55,-4.6,.10),30,1.2,roll=-7),**STT))
three('15',p('15a',standoff,(.1,-4.1,1.3),(.15,.3,1.45),31,roll=-3,**STT),p('15b',face2('talk','calm'),(-.05,-2.9,1.35),(.0,.3,1.50),33,roll=3,**STT),p('15c',face2('shout','wide'),cam=cu('f',-30,3,1.25,40,up=.05,side=-.18,roll=-4),**STT),y=(.34,.67),inside=1)
full('16',p('16a',byebye,(.2,-6.2,1.1),(-.15,.4,1.85),38,roll=-6,**STT))
two('17',p('17a',across,(.5,-6.2,1.7),(.1,2,1.50),40,roll=-3,**STT),p('17b',payday2,(.1,-7.0,1.5),(0,0,1.62),36,roll=0,**STT),y=.5,inside=1)
# ------------------------------------------------------------------ three: lying down
full('18',p('18a',thirdjob,(.3,-5.6,2.2),(-.1,1.2,1.45),40,roll=-2,**ST))
two('19',p('19a',clerk3('talk','calm'),(-.2,-2.7,1.75),(.0,1.0,1.12),30,roll=-3,**ST),p('19b',clerk3('calm','squint'),cam=pt('s',(.75,-.85,1.0),42,.05,side=-.10,roll=4),**ST),y=.55,inside=1)
two('20',p('20a',snooze,cam=pt('s',(.9,-1.3,.75),38,.10,side=.16,roll=-5),**ST),p('20b',pillow,(.35,-3.0,1.6),(-.25,.6,1.35),34,roll=3,**ST),y=.45,inside=1)
full('21',p('21a',asleep,(-.15,-1.5,4.0),(-.15,.95,.75),44,roll=0,**ST))
two('22',p('22a',closing,(.2,-3.1,1.75),(.15,.8,1.18),30,roll=-3,**ST),p('22b',payday3,(.0,-4.0,1.5),(0,0,1.58),34,roll=0,**ST),y=.52,inside=1)
# ------------------------------------------------------------------ four: nothing
full('23',p('23a',fourthjob,(-.5,-7.2,1.35),(-.1,3,2.35),31,roll=-2,**MU))
two('24',p('24a',missing,(-4.0,-2.0,1.6),(-2.2,1.4,1.42),33,roll=-3,**MU),p('24b',trailfloor,(-.9,-2.8,2.3),(-.75,1.3,.70),31,roll=4,**MU),y=.5,inside=1)
two('25',p('25a',grill('talk'),(-.35,-2.4,1.6),(.05,2.2,1.95),34,roll=-3,**MU),p('25b',grill('squint'),cam=cu('s',40,-4,1.05,42,up=.06,side=-.05,roll=4),**MU),y=.55,inside=1)
HV=dict(at=(.2,-5.6,1.55),look=(.25,2,1.85),lens=33)
three('26',p('26a',hours(10,-2.0,ALL[1:]),**HV,**MU),p('26b',hours(1,.2,ALL[1:3],('vase','lamp')),**HV,**MU),p('26c',hours(4,2.3,ALL[1:2],('vase','lamp','jar')),**HV,**MU),y=(.33,.66),d=0,inside=1)
three('27',p('27a',caught('talk'),(.1,-3.1,1.5),(.15,0,1.42),32,roll=-3,**MU),p('27b',caught('calm'),cam=pt('z',(-1.35,-.75,.30),38,.14,side=-.22,roll=3),**MU),p('27c',enjoy,(.5,-4.2,1.5),(.8,0,1.42),32,roll=-2,**MU),y=(.35,.67),inside=1)
full('28',p('28a',gone21,(-.1,-6.6,1.35),(0,3,2.2),31,roll=0,**DAYM))
# ------------------------------------------------------------------ five: an address
two('29',p('29a',order,cam=pt('cl',(.15,-.95,.42),42,.03,roll=-4),**HM_),p('29b',address,(.9,-6.3,1.6),(.2,3,1.75),36,roll=2,**HM_),y=.46,inside=1)
two('30',p('30a',knock,(-1.9,2.6,1.6),(-.15,4.5,1.58),40,roll=-4,**HM_),p('30b',atdoor('talk','calm'),(.35,1.0,1.65),(.25,4.2,1.58),42,roll=2,**HM_),y=.46,inside=1)
two('31',p('31a',atdoor('calm','talk'),cam=cu('w',-10,0,1.0,42,up=.06,side=-.12,roll=-3),**HM_),p('31b',rugseen,(-.75,-3.0,.75),(-.1,1.0,.95),30,roll=2,**HM_),y=.45,inside=1)
two('32',p('32a',itsays,(-.1,-2.6,1.55),(0,0,1.55),42,roll=-3,**HM_),p('32b',itsays,cam=cu('w',-16,0,.85,42,up=.06,side=-.12,roll=2),**HM_),y=.52,inside=1)
two('33',p('33a',rolling,(.35,-3.7,1.5),(.15,0,.85),33,roll=-2,**HM_),p('33b',under,(.0,-2.9,1.7),(-.05,.35,1.12),30,roll=2,**HM_),y=.5,inside=1)
two('34',p('34a',leaving,(.35,-1.3,1.6),(.05,4,1.55),36,roll=-2,**HM_),p('34b',leaveclose,cam=cu('s',20,-2,1.05,40,up=.02,side=.06,roll=0),**HM_),y=.54,inside=1)
full('35',p('35a',bare21,(-1.3,-3.3,1.15),(.02,.6,1.30),36,roll=0,**NT))
full('00',p('0a',cover,(.25,-4.3,1.25),(.05,0,1.72),40,roll=-4))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
