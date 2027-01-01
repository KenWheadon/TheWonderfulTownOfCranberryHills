"""A FORM OF SHRIMP, chapter 23: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
OF=dict(flat=dict(HsPapA=.07,HsPapB=.13,PkWood=.46,PkG=.34,PkS=.18)); OL=dict(flat=dict(HsPapA=.34,HsPapB=.62,PkWood=.62,PkG=.46,PkS=.34))      # the office, and the office with the lamp turned round
DK=dict(flat=dict(PkWood=.46,PkG=.24)); NB=dict(flat=dict(TnWall=.62,TnTrim=.46,TnRoad=.62,TnWalk=.34),sky=1.)
def BX(k,z0,w=1.5,f=34,**q):
    """we look down at one box of the form"""
    return dict(cam=pt('x_'+k,(0,-3.7,0),f,.08,roll=-3),**DK,**q)
# ------------------------------------------------------------------ the firm
full('01',p('1a',firm,(-.9,-12.0,1.2),(.1,5,5.3),34,roll=-2,**STT))
two('02',p('2a',firstlook,(-.3,-3.9,1.6),(-.35,0,1.42),33,roll=-3,**OF),p('2b',heap,(-.1,-1.9,1.55),(-.95,0,1.20),34,roll=3,**OF),y=.54,inside=1)
three('03',p('3a',talk23('talk',form=0),cam=cu('f',-14,2,1.45,40,up=.05,side=-.16,roll=-3),**OF),p('3b',talk23('drive','talk',form=0),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=3),**OF),p('3c',talk23('down',form=0,sl=(-.45,-.1,.9)),(-.25,-3.1,1.55),(-.55,0,1.22),35,roll=-3,**OF),y=(.34,.64),inside=1)
full('04',p('4a',formup(4.15,fl=.36),(.0,-7.9,2.45),(.0,0,2.45),50,roll=-4,**DK))
# ------------------------------------------------------------------ the first boxes
three('05',p('5a',formup(4.15,'name',.95),**BX('name',0)),p('5b',formup(4.0,'job',.9),**BX('job',0)),p('5c',talk23('glancer','talk',top=3.9),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=3),**OF),y=(.33,.64),inside=1)
page('06',(.20,.18,['6a'],[]),(.58,.60,['6b','6c'],[(.52,.48)]),(1,1,['6d','6e','6f'],[(.35,.32),(.67,.66)]),inside=1)
p('6a',formup(3.45,'last'),cam=pt('x_last',(0,-3.3,0),34,.06,roll=0),**DK)
p('6b',custody,(CX_-1.2,-7.0,1.35),(CX_+.5,2,1.9),38,roll=-3,**LT); p('6c',byebye,(.2,-5.2,1.2),(-.35,.4,1.35),38,roll=-5,**STT); p('6d',asleep,(-.15,-1.5,4.0),(-.35,.95,.75),52,roll=0,**ST); p('6e',gone21,(-.1,-5.2,1.45),(0,3,1.95),40,roll=0,**DAYM); p('6f',leaveclose,cam=cu('s',20,-2,1.5,40,up=.02,side=.0,roll=0),**HM_)
two('07',p('7a',formup(2.95,'call'),**BX('call',0)),p('7b',talk23('drive','talk',top=2.9),(-.35,-3.3,1.6),(-.55,0,1.38),35,roll=3,**OF),y=.42,inside=1)
three('08',p('8a',talk23('glancer','calm',top=2.7),cam=cu('f',-38,2,1.45,40,up=.05,side=.16,roll=3),**OF),p('8b',talk23('drive','wide',top=2.55,sl=(-.45,-.1,.9)),cam=pt('fm',(-.1,-1.25,.75),40,.05,roll=-3),**OF),p('8c',talk23('drive','stern',top=2.5,sl=(-.45,-.1,.9)),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=3),**OF),y=(.34,.64),inside=1)
two('09',p('9a',formup(2.35,'born'),**BX('born',0)),p('9b',talk23('down','calm',top=2.3,sl=(-.4,-3,1.5)),cam=cu('s',-62,-2,1.0,42,up=.07,side=-.10,roll=3),**OF),y=.42,inside=1)
# ------------------------------------------------------------------ the only suspect
full('10',p('10a',lit,(-.55,-4.5,1.35),(-.25,1,1.85),34,roll=-3,**OL))
LA=dict(at=(0,-4.5,1.55),look=(0,0,1.42),lens=36)
three('11',p('11a',talk23('glancer','talk',-1,2.3,lamp=1,sl=(1.5,-.1,1.4)),**LA,roll=-2,**OL),p('11b',talk23('glance','calm',1,2.3,lamp=1,sl=(-1.5,-.1,1.4)),**LA,roll=2,**OL),p('11c',talk23('glancer','squint',-1,2.3,lamp=1,sl=(1.5,-.1,1.4)),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=-3),**OL),y=(.35,.68),inside=1)
three('12',p('12a',talk23('glance','talk2',1,2.2,lamp=1,sl=(-1.5,-.1,1.4)),cam=cu('s',34,-2,1.0,42,up=.07,side=.12,roll=3),**OL),p('12b',talk23('glancer','talk',-1,2.2,lamp=1,sl=(1.5,-.1,1.4)),**LA,roll=-2,**OL),p('12c',talk23('talk','calm',1,2.1,lamp=1,sl=(-1.5,-.1,1.4)),cam=cu('f',-10,2,1.5,40,up=.05,side=-.16,roll=3),**OL),y=(.33,.66),inside=1)
# ------------------------------------------------------------------ the only witness
two('13',p('13a',formup(1.95),(.0,-7.4,1.6),(.0,0,1.35),42,roll=-4,**DK),p('13b',calling('talk'),(-.9,-2.9,1.55),(-1.05,0,1.38),38,roll=3,**OF),y=.50,inside=1)
two('14',p('14a',herphone('talk'),(-.75,-2.7,.95),(-.15,0,.82),36,roll=-3,**HM_),p('14b',calling('talk2'),cam=cu('s',-46,-2,1.05,42,up=.06,side=-.12,roll=3),**OF),y=.55,inside=1)
three('15',p('15a',herphone('talk'),cam=cu('w',-16,2,.95,42,up=.07,side=-.14,roll=-3),**HM_),p('15b',herphone('half'),cam=cu('w',-38,-2,1.25,42,up=.05,side=-.18,roll=3),**HM_),p('15c',calling('talk'),cam=cu('s',-34,-2,1.05,42,up=.07,side=-.14,roll=-3),**OF),y=(.34,.67),inside=1)
two('16',p('16a',herphone('sad'),cam=cu('w',-10,2,.95,42,up=.07,side=-.14,roll=3),**HM_),p('16b',calling('sad'),cam=cu('s',-46,-2,1.05,42,up=.07,side=-.14,roll=-3),**OF),y=.5,inside=1)
full('17',p('17a',herphone('sad',(.3,-3,.7)),(-.7,-3.6,1.0),(-.1,.6,1.40),33,roll=0,**HM_))
# ------------------------------------------------------------------ what are you
three('18',p('18a',formup(1.55,'what'),**BX('what',0)),p('18b',talk23('left','calm',top=1.5,t=(4,50)),cam=cu('f',-6,2,1.45,40,up=.05,side=-.16,roll=3),**OF),p('18c',talk23('glancer','talk',top=1.5,t=(4,50)),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=-3),**OF),y=(.32,.66),inside=1)
two('19',p('19a',talk23('talk','calm',top=1.45,t=(4,52)),(-.2,-3.3,1.6),(-.30,0,1.42),35,roll=-3,**OF),p('19b',talk23('shout','squint',top=1.4,t=(4,53)),cam=cu('f',20,2,1.5,40,up=.05,side=.16,roll=3),**OF),y=.54,inside=1)
three('20',p('20a',formup(1.45,'what',.2),**BX('what',0)),p('20b',formup(1.05,'what',fl=.70),**BX('what',0)),p('20c',talk23('down','sad',top=1.0,t=(4,56),sl=(-.45,-.1,.9)),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=-3),**OF),y=(.33,.64),inside=1)
full('21',p('21a',ablaze,(-.55,-4.3,1.35),(-.40,.6,1.72),32,roll=-5,**OF))
two('22',p('22a',smash,(-.45,-2.6,1.6),(-.75,0,1.22),34,roll=-4,**OF),p('22b',lifted,cam=pt('c',(.30,-1.9,.95),36,.22,side=-.12,roll=3),**OF),y=.52,inside=1)
full('23',p('23a',onestrip,(0,-5.6,.55),(0,0,.45),50,roll=-4,**DK))
# ------------------------------------------------------------------ one blank
two('24',p('24a',after('down','sad',sl=(-.45,-.1,.95)),cam=cu('s',-34,-2,1.05,42,up=.07,side=-.0,roll=-2),**OF),p('24b',after('down','sad',sl=(-.45,-.1,.95)),(-.3,-5.4,1.7),(-.2,0,1.50),34,roll=2,**OF),y=.5,inside=1)
three('25',p('25a',after('talk'),cam=cu('f',-14,2,1.45,40,up=.05,side=-.16,roll=-3),**OF),p('25b',after('drive','talk'),cam=cu('s',-34,-2,1.0,42,up=.07,side=-.12,roll=3),**OF),p('25c',after('glancer','calm'),(-.2,-3.3,1.6),(-.30,0,1.42),35,roll=-3,**OF),y=(.33,.64),inside=1)
two('26',p('26a',after('shout','calm'),cam=cu('f',14,2,1.5,40,up=.05,side=.16,roll=3),**OF),p('26b',keeps,cam=cu('s',-40,-2,1.15,42,up=.03,side=-.14,roll=-3),**OF),y=.5,inside=1)
# ------------------------------------------------------------------ one more
two('27',p('27a',asked('nana'),(.0,-6.2,1.5),(0,-3.1,1.36),40,roll=-3,**STT),p('27b',asked('taco'),(.1,-6.0,1.6),(0,-3.1,1.52),40,roll=3,**STT),y=.5,inside=1)
two('28',p('28a',home23('talk','talk'),(.0,-3.5,1.1),(0,0,.88),34,roll=-3,**NT),p('28b',home23('sad','half',wl=(.5,-.5,.8)),cam=cu('w',-16,2,1.05,42,up=.06,side=-.16,roll=3),**NT),y=.55,inside=1)
three('29',p('29a',home23('talk','calm','pockets',sl=(0,-.7,.1),wl=(0,-.7,.1)),(.1,-3.2,1.35),(.05,-.1,.66),33,roll=-3,**NT),p('29b',cardclose,(.0,-.50,.62),(0,.0,.05),42,roll=4,**NT),p('29c',home23('calm','wide','card'),cam=cu('w',-16,2,1.05,42,up=.06,side=-.16,roll=-3),**NT),y=(.42,.70),inside=1)
two('30',p('30a',home23('talk','calm','card'),cam=cu('s',16,0,1.15,42,up=.04,side=.16,roll=3),**NT),p('30b',home23('half','talk','card'),(.0,-3.3,1.0),(0,0,.90),35,roll=-3,**NT),y=.5,inside=1)
full('31',p('31a',brinest,(.9,-5.6,1.2),(-.25,2.5,3.35),30,roll=-2,**NB))
full('00',p('0a',cover,(.1,-3.9,1.25),(.0,0,1.60),40,roll=-3))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
