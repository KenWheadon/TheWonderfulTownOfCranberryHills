"""EVERYTHING MUST GO, chapter 25: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ tones
NT=dict(flat=dict(HsPapA=.24,HsPapB=.46,HsFloor=.24,HsCeil=.34,HsTrim=.13))      # home, at night
DAY=dict(flat=dict(HsGrass=.13,HsPapB=.10,HsCab=.34,HsLeaf=.34,PkWood=.46,HsDoor=.62,HsPath=0.,PkS=.18,PkG=.46))      # the lawns by day
SH_=dict(flat=dict(PkG=.34,PkS=.10,PkWood=.34)); IN=dict(flat=dict(HsPapB=.24,HsFloor=.13,HsGrass=.13,HsLeaf=.34,HsWood=1.,PkWood=.46,PkG=.34,PkS=.18))
MEM=dict(flat=dict(HsGrass=.62,PkG=.62,PkS=.34),sky=.34)
# ------------------------------------------------------------------ whose yard
full('01',p('1a',awake,(.35,-3.6,1.35),(-.05,.8,1.35),34,roll=-2,**NT))
two('02',p('2a',whatdo(),(-.25,-2.5,1.3),(-.25,.8,1.10),38,roll=-3,**NT),p('2b',whatdo('calm','talk',None,(.3,-3,1.5)),cam=cu('s',16,0,1.15,42,up=.05,side=.16,roll=3),**NT),y=.52,inside=1)
page('03',(1,1,[p('3a',table_,(.35,-2.3,2.0),(.0,1.1,.66),36,roll=-4,**MEM)],[]),bg='black')
two('04',p('4a',whatdo('half','calm',(.5,-.1,1.25)),cam=cu('w',-16,0,1.15,42,up=.05,side=-.16,roll=-3),**NT),p('4b',whatdo('calm','stern',None,(.5,-4,1.3)),cam=cu('s',-24,-3,1.1,42,up=.06,side=-.14,roll=3),**NT),y=.5,inside=1)
# ------------------------------------------------------------------ eight o'clock
full('05',p('5a',saturday,(.15,-7.2,1.5),(-.05,4,2.15),34,roll=-2,**DAY))
three('06',p('6a',bend,(-.35,-3.3,1.2),(-.30,0,1.12),35,roll=-3,**DAY),p('6b',ants,(0,-1.35,.20),(0,.2,.15),40,roll=3,flat=dict(HsGrass=.62,PkS=.24)),p('6c',plastic,(-.05,-2.7,1.5),(0,0,1.36),40,roll=-3,**DAY),y=(.37,.60),inside=1)
# ------------------------------------------------------------------ the first one
full('07',p('7a',first,(.15,-5.0,1.5),(.15,1,1.58),35,roll=2,**DAY))
two('08',p('8a',deal('stern','calm'),(.0,-3.0,1.5),(.0,0,1.36),36,roll=-3,**DAY),p('8b',deal('calm','happy',w=0),cam=cu('g',16,0,1.1,42,up=.05,side=.16,roll=3),nofg=('s',),**DAY),y=.54,inside=1)
three('09',p('9a',deal('stern','calm',gl=(-.6,-.25,1.5)),cam=cu('s',-22,0,1.1,42,up=.05,side=-.18,roll=-3),**DAY),p('9b',deal('calm','half',w=0),cam=cu('g',16,0,1.0,42,up=.06,side=.16,roll=3),**DAY),p('9c',tagnear,(0,-2.9,-.10),(0,0,-.12),40,roll=-3,**SH_),y=(.33,.66),inside=1)
two('10',p('10a',deal('calm','talk',gl=(-.6,-.25,1.5)),(.05,-2.6,1.5),(.05,0,1.42),38,roll=-3,**DAY),p('10b',deal('wide','calm',w=0,sl=(.3,-4,1.5)),cam=cu('s',-34,0,.95,42,up=.07,side=-.06,roll=3),**DAY),y=.5,inside=1)
two('11',p('11a',walkoff(1),(.0,-3.0,1.5),(.0,0,1.38),37,roll=-3,**DAY),p('11b',walkoff(1,'calm','talk',(.5,-.1,1.5),(-.4,-.1,1.4)),(.02,-1.95,1.5),(.02,0,1.52),38,roll=3,**DAY),y=.5,inside=1)
# ------------------------------------------------------------------ the second one
full('12',p('12a',second,(.1,-5.4,1.5),(.15,4,2.1),34,roll=-2,**DAY))
two('13',p('13a',twocar,(-.15,-3.1,1.45),(.05,1,1.58),35,roll=3,**DAY),p('13b',smaller,(-.05,-2.6,1.5),(-.05,0,1.42),38,roll=-3,**DAY),y=.52,inside=1)
two('14',p('14a',onebike,(.10,-3.2,1.35),(.08,0,1.02),36,roll=-3,**DAY),p('14b',deal('stern','talk',base_=lots,kind='barker'),(.0,-2.6,1.5),(.0,0,1.42),38,roll=3,**DAY),y=.54,inside=1)
two('15',p('15a',deal('calm','calm',base_=lots,kind='barker',w=0),cam=cu('g',16,0,1.1,42,up=.05,side=.16,roll=-3),nofg=('s',),**DAY),p('15b',threecar,(.02,-2.7,1.5),(.02,0,1.38),38,roll=3,**DAY),y=.46,inside=1)
# ------------------------------------------------------------------ the third one
full('16',p('16a',third,(.25,-5.0,1.5),(.20,1,1.62),34,roll=2,**DAY))
three('17',p('17a',whose('talk','calm'),(.0,-2.6,1.5),(-.05,0,1.42),38,roll=-3,**DAY),p('17b',whose('calm','talk',w=0),cam=cu('q',20,0,1.05,42,up=.05,side=.16,roll=3),**DAY),p('17c',whose('sad','calm',w=0,sl=(.9,-2.,1.2)),cam=cu('s',-26,0,1.15,42,up=.03,side=-.14,roll=-3),**DAY),y=(.37,.68),inside=1)
three('18',p('18a',whose('stern','talk',gun=1),(.0,-2.4,1.5),(.0,0,1.44),38,roll=3,**DAY),p('18b',mytable,(-.35,-3.6,1.5),(.30,1.5,1.36),36,roll=-3,**DAY),p('18c',receipt,cam=cu('w',4,0,1.55,42,up=-.06,side=.10,roll=3),**DAY),y=(.33,.68),inside=1)
# ------------------------------------------------------------------ the pole
full('19',p('19a',thepole,(-.1,-5.3,1.35),(-.02,1,2.35),33,roll=-2,**DAY))
three('20',p('20a',peel(.9,0,seed=3),(.1,-2.9,1.45),(.15,0,1.40),36,roll=-3,**DAY),p('20b',peel(.55,1,seed=5),(.15,-2.9,1.45),(.2,0,1.32),36,roll=3,**DAY),p('20c',peel(.25,2,seed=8),(.2,-3.0,1.45),(.22,0,1.22),35,roll=-3,**DAY),y=(.32,.64),inside=1)
three('21',p('21a',sheet_('sale'),(0,-4.05,0),(0,0,0),47,**SH_),p('21b',sheet_('found'),(0,-4.05,0),(0,0,0),47,**SH_),p('21c',sheet_('lost'),(0,-4.05,0),(0,0,0),47,**SH_),y=(.33,.66),inside=1)
two('22',p('22a',confess('s'),cam=cu('s',6,0,1.5,42,up=-.04,side=.06,roll=-3),**DAY),p('22b',confess('w','calm','talk'),(-.02,-2.6,1.5),(0,0,1.40),38,roll=3,**DAY),y=.5,inside=1)
full('23',p('23a',thinner,(-.1,-5.0,1.5),(.0,1,1.95),33,roll=2,**DAY))
full('24',p('24a',lastsheet,(0,-3.2,.0),(0,0,.06),58,roll=-2,flat=dict(PkWood=.24)))
two('25',p('25a',atlast(),(.02,-2.5,1.5),(.02,0,1.44),38,roll=-3,**DAY),p('25b',atlast(1,'calm','talk'),cam=cu('w',-12,0,1.25,42,up=.05,side=-.24,roll=3),**DAY),y=.5,inside=1)
# ------------------------------------------------------------------ straight on
full('26',p('26a',setoff,(.1,-5.4,1.4),(-.20,1,1.62),34,roll=-2,**DAY))
three('27',p('27a',fence,(.2,-3.3,1.45),(.15,0,1.38),35,roll=-3,**DAY),p('27b',paddling,(.3,-3.2,1.45),(.3,0,1.22),35,roll=3,**DAY),p('27c',nostop,(-.4,-3.2,1.5),(.15,0,1.42),36,roll=-3,**DAY),y=(.33,.66),inside=1)
full('28',p('28a',wallbang,(-.9,-3.6,1.2),(.25,0,1.42),33,roll=-4,**DAY))
full('29',p('29a',evening,(.25,-3.9,1.5),(-.38,1,1.38),38,roll=2,**IN))
three('30',p('30a',shoes_,(-.1,-2.5,1.45),(-.15,.5,1.26),38,roll=-3,**IN),p('30b',inhand,(-.25,-3.3,1.3),(-.35,0,1.10),36,roll=3,**IN),p('30c',overthere,cam=cu('c',-8,0,1.35,42,up=.02,side=-.16,roll=-3),**IN),y=(.31,.68),inside=1)
two('31',p('31a',arrowisnt,cam=cu('s',-12,0,1.15,42,up=.05,side=-.16,roll=-3),**IN),p('31b',outagain,(.35,-3.6,1.3),(-.05,2,1.42),34,roll=4,**DAY),y=.42,inside=1)
# ------------------------------------------------------------------ the last lawn
three('32',p('32a',onlawn,(-.05,-3.0,1.45),(-.12,0,1.30),37,roll=-3,**DAY),p('32b',feet,cam=pt('c',(.25,-1.15,.42),42,.02,roll=3),flat=dict(HsGrass=.34,PkS=.24)),p('32c',lambda s:onlawn(s,'talk',(-.5,.2,1.5)),cam=cu('s',10,0,1.1,42,up=.05,side=.16,roll=-3),**DAY),y=(.36,.64),inside=1)
three('33',p('33a',putting(0),(.0,-2.6,1.55),(0,1.2,1.10),36,roll=-3,**DAY),p('33b',putting(1),cam=pt('c',(.30,-2.6,.42),40,.16,roll=3),**DAY),p('33c',putting(2),cam=pt('c',(-.30,-2.6,.42),40,.22,roll=-3),**DAY),y=(.36,.68),inside=1)
three('34',p('34a',onemore,(.05,-2.1,1.75),(.02,1.1,.94),38,roll=-3,**DAY),p('34b',steps,(-.3,-4.6,1.5),(-.1,1,1.42),36,roll=3,**DAY),p('34c',looksup,cam=cu('s',4,0,.95,42,up=.07,side=.0,roll=-3),**DAY),y=(.32,.68),inside=1)
full('35',p('35a',thishouse,(.15,-3.3,1.45),(.22,2,1.62),32,roll=-2,**DAY))
full('00',p('0a',cover,(0,-3.35,1.45),(0,0,1.52),40,roll=-2))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
