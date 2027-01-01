"""OPEN HOUSE, chapter 26: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
SH_=dict(flat=dict(PkG=.34,PkS=.10,PkWood=.34)); IN=dict(flat=dict(HsPapB=.24,HsFloor=.13,HsGrass=.13,HsLeaf=.34,HsWood=1.,PkWood=.34,PkG=.34,PkS=.18,HsPapA=.10,HsTrim=0.))
MEM=dict(flat=dict(HsGrass=.62,PkG=.62,PkS=.34),sky=.34)
# ------------------------------------------------------------------ the sign said so
WALK=dict(flat={**DAY['flat'],'PkWood':.34})
full('01',p('1a',sign26,(.15,-4.6,1.5),(-.20,3,1.85),34,roll=-2,**DAY))
two('02',p('2a',atdoor26,(-.05,-2.7,1.5),(-.05,.4,1.36),37,roll=-3,**DAY),p('2b',notyet,cam=cu('s',-20,0,1.1,42,up=.05,side=-.16,roll=3),**DAY),y=.55,inside=1)
three('03',p('3a',whobefore(w=0),(.05,-3.1,1.5),(.05,0,1.30),36,roll=-3,**IN),p('3b',whobefore('calm',.25,w=0),cam=cu('dad',16,0,2.1,42,up=.20,side=.22,roll=3),**IN),p('3c',whobefore('stern',0,w=0),cam=cu('s',-22,0,1.25,42,up=.07,side=-.32,roll=-3),**IN),y=(.37,.68),inside=1)
full('04',p('4a',allin,(.25,-3.9,1.5),(.25,0,1.24),35,roll=2,**IN))
# ------------------------------------------------------------------ he opens it
three('05',p('5a',search(0),(.35,-2.8,1.35),(.40,.3,1.26),36,roll=-3,**IN),p('5b',search(1),(.35,-2.9,1.35),(.40,.1,1.14),36,roll=3,**IN),p('5c',search(2),(.30,-2.8,1.4),(.30,0,1.24),38,roll=-3,**IN),y=(.34,.67),inside=1)
two('06',p('6a',board26(0),(.15,-3.0,1.35),(.20,0,.98),36,roll=-4,**IN),p('6b',board26(1),(.10,-2.9,1.45),(.10,0,1.22),37,roll=3,**IN),y=.5,inside=1)
three('07',p('7a',paper26(0),(.15,-1.1,1.5),(.10,2,1.42),36,roll=-3,**IN),p('7b',paper26(1),(.15,-1.1,1.5),(.10,2,1.42),36,roll=3,**IN),p('7c',paper26(2),(.15,-1.3,1.5),(.15,2,1.42),35,roll=-3,**IN),y=(.31,.63),inside=1)
full('08',p('8a',marks26,(.12,-.35,1.15),(.10,2.1,1.13),42,roll=-2,**IN))
two('09',p('9a',small26,(-.30,-.65,.95),(-.30,2,.82),38,roll=3,**IN),p('9b',same26,(-.05,-.55,1.5),(-.10,2,1.44),40,roll=-2,**IN),y=.45,inside=1)
two('10',p('10a',remind(),(.0,-2.0,1.45),(.0,.6,1.38),38,roll=-3,**IN),p('10b',remind('calm','talk'),cam=cu('s',14,0,1.1,42,up=.05,side=.16,roll=3),**IN),y=.5,inside=1)
full('11',p('11a',crayon,(.0,-1.15,1.5),(.0,2.2,1.50),40,roll=-2,**IN))
two('12',p('12a',twoofthem(0),(.0,-1.55,1.5),(.0,2,1.42),38,roll=-3,**IN),p('12b',twoofthem(1),(.0,-1.9,1.5),(.0,.7,1.42),38,roll=3,**IN),y=.5,inside=1)
# ------------------------------------------------------------------ good instincts
page('13',(.44,.44,[p('13a',darkness,(0,-3.6,1.2),(0,0,1.2),42)],[]),(1,1,[p('13b',click,(.05,-1.5,1.45),(.05,1.3,1.30),37,roll=-3,**IN)],[]),inside=1)
two('14',p('14a',skips,(.0,-3.5,1.3),(.0,0,1.12),37,roll=3,**IN),p('14b',creak,(.10,-3.1,1.35),(.10,0,1.25),37,roll=-3,**IN),y=.48,inside=1)
# ------------------------------------------------------------------ the wall
page('15',(1,1,[p('15a',hiding,(.05,-2.1,1.5),(.05,.6,1.40),38,roll=-3,**IN)],[]),inside=1)
full('16',p('16a',shootwall,(.15,-3.6,1.45),(.22,1,1.45),35,roll=-4,**IN))
two('17',p('17a',bigger(0),(-.05,-1.7,1.15),(-.08,1.2,1.10),38,roll=-3,**IN),p('17b',bigger(1),(.02,-2.3,1.5),(.02,.5,1.62),35,roll=3,**IN),y=.5,inside=1)
full('18',p('18a',question,(.0,-2.6,1.5),(-.05,1,1.30),35,roll=-2,**IN))
three('19',p('19a',listens(0),(.05,-.9,1.5),(.05,1.7,1.50),40,roll=-3,**IN),p('19b',listens(1),(.05,-1.7,1.5),(.05,.9,1.34),38,roll=3,**IN),p('19c',listens(2),cam=cu('s',-52,0,1.3,42,up=.05,side=-.2,roll=-3),**IN),y=(.31,.66),inside=1)
# ------------------------------------------------------------------ the front
two('20',p('20a',aimsatus,(-.15,-2.7,1.5),(-.20,0,1.47),38,roll=-3,**DAY),p('20b',notfront,(.0,-2.9,1.4),(.0,.3,1.35),37,roll=3,**DAY),y=.5,inside=1)
full('21',p('21a',sevens,(-.10,-5.3,2.7),(-.10,2,2.05),33,roll=-3,**DAY))
full('22',p('22a',doll,(.0,-3.5,2.65),(.0,4,2.0),33,roll=-1,**DAY))
two('23',p('23a',good26(0),(.05,-2.6,1.5),(.05,0,1.45),37,roll=-3,**DAY),p('23b',good26(1),(-.30,-2.4,1.5),(-.35,0,1.50),38,roll=3,**DAY),y=.5,inside=1)
# ------------------------------------------------------------------ you could have asked me
two('24',p('24a',lady(0),(-.10,-2.7,1.5),(-.10,0,1.36),37,roll=-3,**DAY),p('24b',lady(1),cam=cu('mum',14,2,2.1,42,up=.12,side=.20,roll=3),**DAY),y=.5,inside=1)
two('25',p('25a',lady(2),cam=cu('s',-22,0,1.1,42,up=.05,side=-.16,roll=-3),**DAY),p('25b',lady(3),(.05,-2.4,1.45),(.05,0,1.28),37,roll=3,**DAY),y=.44,inside=1)
three('26',p('26a',reads(0),(.05,-2.5,1.5),(.05,0,1.38),38,roll=-3,**DAY),p('26b',reads(1),cam=cu('w',4,0,1.05,42,up=.02,roll=3),**DAY),p('26c',reads(2),(.05,-2.2,1.5),(.05,0,1.42),38,roll=-3,**DAY),y=(.35,.66),inside=1)
two('27',p('27a',saying(),(.0,-2.4,1.5),(.0,0,1.40),38,roll=3,**DAY),p('27b',saying('talk','calm'),cam=cu('w',-14,0,1.1,42,up=.05,side=-.18,roll=-3),**DAY),y=.52,inside=1)
# ------------------------------------------------------------------ dinner
page('28',(1,1,[p('28a',isthat,(.05,-2.6,1.2),(.05,0,1.12),42,roll=-3,**DAY)],[]),inside=1)
full('29',p('29a',eats,(.0,-3.3,1.6),(.0,1,1.22),35,roll=2,**DAY))
two('30',p('30a',pays(0),(.05,-2.5,1.5),(.05,0,1.38),38,roll=-3,**DAY),p('30b',pays(1),cam=cu('dad',16,0,1.6,42,up=.12,side=.22,roll=3),**DAY),y=.52,inside=1)
# ------------------------------------------------------------------ an address
page('31',(1,1,[p('31a',away,(.10,-2.9,1.4),(.05,0,1.20),42,roll=-3,**DAY)],[]),inside=1)
two('32',p('32a',thumb(),(.0,-2.4,1.5),(.0,0,1.40),38,roll=3,**DAY),p('32b',thumb('calm','talk'),cam=cu('w',-12,0,1.1,42,up=.05,side=-.18,roll=-3),**DAY),y=.52,inside=1)
full('33',p('33a',address,(0,-3.1,.05),(0,0,.05),44,roll=-3,**IN))
full('00',p('0a',cover,(0,-3.0,1.35),(0,0,1.42),40,roll=-2))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
