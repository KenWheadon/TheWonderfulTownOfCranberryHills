"""OLD NEWS, chapter 30: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
KT=dict(flat=dict(HsTrim=0.,PkS=.13,PkG=.34,PkWood=.34,HsLeaf=.34,HsGrass=.13,HsPath=0.,HsCab=.34,HsDoor=.62,HsPapB=.13,HsWood=1.))      # her kitchen: white
BL=dict(flat=dict(HsGrass=.62,PkG=.62,PkS=.34),sky=.34); PHT=dict(flat={**DAY['flat'],'HsGrass':.24})
OF=dict(flat=dict(HsPapA=.10,HsPapB=.18,HsFloor=.07,HsTrim=0.,HsDoor=.34,PkWood=.34,PkS=.18,PkG=.46,HsWood=.62))      # the office building
VL=dict(flat=dict(HsFloor=.24,PkS=.34,PkG=.62,PkWood=.46,HsTrim=0.)); BF=dict(flat=dict(HsPapB=.62,HsFloor=.46,PkS=.24,PkG=.62,PkWood=.46))
OF=dict(flat=dict(HsPapA=.0,HsPapB=.18,HsFloor=.07,HsTrim=0.,HsDoor=.34,PkWood=.34,PkS=.18,PkG=.46,HsWood=.62))      # the frogs' office is white
CO=dict(flat=dict(HsPapB=.34,HsFloor=.18,PkS=.18,PkG=.46,PkWood=.34,HsTrim=0.)); HW=dict(flat=dict(HsPapB=.18,HsFloor=.07,HsTrim=0.,PkS=.18,PkG=.46)); MM=dict(flat=dict(PkG=.62,HsFloor=.62,PkWood=.34,PkS=.46,HsPapB=.62))
BR=dict(flat=dict(TnRoad=.34,TnWalk=.18,TnWall=.46,TnTrim=.34,TnWin=1.,PkS=.34,PkG=.46))
# ------------------------------------------------------------------ the door
RM=dict(flat=dict(HsPapA=.10,HsPapB=.0,HsFloor=.13,HsWood=.46,HsTrim=0.,PkS=.18,PkG=.34,PkWood=.34))      # her room is white with stripes
NP=dict(flat=dict(PkS=.24,PkG=.46,PkPaper=.0,PkWood=.46))      # a photograph in a newspaper
NN=dict(flat=dict(PkS=.34,PkG=.62,HsFloor=.46),sky=.62); CO=dict(flat=dict(HsPapA=.34,HsPapB=.18,HsFloor=.18,HsTrim=0.,PkS=.18,PkG=.46,HsWood=.46))
MC,ML_=(.05,-2.9,1.5),(.05,.3,1.47)
full('01',p('1a',door30,(.0,-3.9,1.5),(.0,1,1.55),34,roll=-2,**HW))
two('02',p('2a',opened30('calm','talk'),(.10,-3.3,1.5),(.15,.5,1.50),38,roll=-3,**HW),p('2b',opened30('talk','calm',0),(1.05,-1.35,1.5),(-.12,.5,1.60),36,roll=3,**HW),y=.54,inside=1)
two('03',p('3a',opened30('talk','half'),(.10,-3.3,1.5),(.15,.5,1.50),38,roll=3,**HW),p('3b',callsmom,cam=cu('x',-45,0,1.25,42,up=.10,side=.20,roll=-3),**HW),y=.52,inside=1)
# ------------------------------------------------------------------ upstairs
full('04',p('4a',intro,(.15,-3.9,1.75),(.15,.6,1.42),34,roll=-2,**RM))
three('05',p('5a',attable('calm','talk'),MC,ML_,38,roll=-3,**RM),p('5b',attable('talk'),cam=cu('m',-10,0,1.3,42,up=.08,side=-.18,roll=3),**RM),p('5c',attable('talk','calm',ml=(.35,-.3,.9)),(.62,-2.0,1.6),(.52,.3,1.14),38,roll=-3,**RM),y=(.34,.66),inside=1)
two('06',p('6a',attable('talk','talk'),MC,ML_,38,roll=3,**RM),p('6b',attable('calm','calm',w=1),(-2.25,-.75,1.5),(-1.42,.62,1.50),36,roll=-3,**RM),y=.52,inside=1)
two('07',p('7a',attable('talk','calm',gl=0,mR=H((.10,.40,-.10),(0,.5,.5),(0,-1,0),40),extra=lambda s:NW.glasses(Tr(s.A['m'].grip('Right',0).translation+V((0,-.06,0)))@Rz(-10),1.)),(.12,-2.7,1.5),(.12,.3,1.42),38,roll=-3,**RM),p('7b',toastzap,(.12,-2.9,1.55),(.12,.3,1.34),38,roll=3,**RM),y=.46,inside=1)
two('08',p('8a',toastclose,cam=pt('c',(.05,-1.05,.35),42,roll=-4),**RM),p('8b',attable('calm','calm',toast=2,x_=1,gl=1,sl=(1,-.1,.9),xl=(1,-.1,.9)),(.25,-2.9,1.5),(.25,.3,1.44),38,roll=3,**RM),y=.46,inside=1)
two('09',p('9a',attable('talk','talk',toast=2),MC,ML_,38,roll=3,**RM),p('9b',attable('calm','calm',toast=2),cam=cu('s',-50,0,1.15,42,up=.06,side=0,roll=-3),**RM),y=.52,inside=1)
# ------------------------------------------------------------------ the gun
two('10',p('10a',attable('talk',toast=2),cam=cu('m',0,0,1.15,42,up=.08,side=0,roll=-3),**RM),p('10b',attable('talk','talk',toast=2),MC,ML_,38,roll=3,**RM),y=.5,inside=1)
three('11',p('11a',brings,MC,ML_,38,roll=-3,**RM),p('11b',evidence,(-.20,-2.2,1.5),(-.20,.2,1.47),42,roll=3,**RM),p('11c',evidence,(.05,-3.0,1.5),(.05,.3,1.55),38,roll=-3,**RM),y=(.34,.66),inside=1)
two('12',p('12a',standback(),(.10,-3.4,1.5),(.10,.3,1.44),37,roll=3,**RM),p('12b',standback(),cam=cu('s',36,0,1.25,42,up=.06,side=-.0,roll=-3),**RM),y=.52,inside=1)
full('13',p('13a',flagbig,cam=pt('c',(.05,-1.75,.05),36,up=.10,roll=-3),**RM))
two('14',p('14a',holdtoy('talk','talk'),(-.08,-2.6,1.5),(-.08,.2,1.50),38,roll=-3,**RM),p('14b',holdtoy('talk','calm'),cam=cu('s',-10,0,1.25,42,up=.0,side=.05,roll=3),**RM),y=.52,inside=1)
# ------------------------------------------------------------------ then how
three('15',p('15a',attable('calm','talk',bill=0,toast=2),MC,ML_,38,roll=3,**RM),p('15b',attable('calm',low=1,bill=0,toast=2,ml=(-.2,-1.6,1.35)),cam=cu('m',0,0,1.0,42,up=.10,side=0,roll=-3),**RM),p('15c',attable('calm','talk',bill=0,toast=2),cam=cu('s',-50,0,1.45,42,up=.08,side=.14,roll=3),**RM),y=(.35,.66),inside=1)
two('16',p('16a',attable('talk','calm',low=1,bill=0,toast=2,cup=1,ml=(.10,-.22,.85)),(.15,-2.2,1.5),(.15,.3,1.36),38,roll=-3,**RM),p('16b',lookscup(0),cam=cu('m',-15,0,.95,42,up=.10,side=0,roll=3),**RM),y=.54,inside=1)
full('17',p('17a',allwatch,(-.03,-2.75,1.6),(-.03,.3,1.30),35,roll=-2,**RM))
two('18',p('18a',cupdone,(.05,-1.15,.48),(.02,0,.16),42,roll=-3,**RM),p('18b',proud('shock','calm'),(.05,-2.7,1.5),(.15,.4,1.46),38,roll=3,**RM),y=.44,inside=1)
two('19',p('19a',proud('talk','calm'),cam=cu('x',0,0,1.3,42,up=.08,side=-.16,roll=-3),**RM),p('19b',proud('calm','talk'),(.05,-2.7,1.5),(.15,.4,1.46),38,roll=3,**RM),y=.5,inside=1)
three('20',p('20a',attable('calm','talk',bill=0,toast=2),cam=cu('s',-50,0,1.25,42,up=.05,side=-.18,roll=3),**RM),p('20b',attable('talk','calm',bill=0,toast=2),cam=cu('m',0,0,1.2,42,up=.10,side=.0,roll=-3),**RM),p('20c',attable('calm','calm',bill=0,toast=2,w=1),(-.75,-2.4,1.5),(-.75,.4,1.50),38,roll=3,**RM),y=(.33,.67),inside=1)
two('21',p('21a',attable('calm','talk',bill=0,toast=2),MC,ML_,38,roll=-3,**RM),p('21b',attable('talk','calm',bill=0,toast=2),cam=cu('m',14,0,1.1,42,up=.08,side=-.14,roll=3),**RM),y=.5,inside=1)
# ------------------------------------------------------------------ old news
full('22',p('22a',boxon('calm','calm',1,w=1,x_=1,xl=(0,-.1,1.)),(.0,-3.2,1.85),(.0,.3,1.34),35,roll=-2,**RM))
two('23',p('23a',holdspaper,(.05,-2.6,1.5),(.05,.3,1.40),38,roll=3,**RM),p('23b',boxon('talk','calm'),cam=cu('m',-14,0,1.2,42,up=.08,side=-.18,roll=-3),**RM),y=.52,inside=1)
SHT=((0,-7.9,1.02),(0,0,1.02),60)
full('24',p('24a',news(0),*SHT,roll=-3,**NP)); full('25',p('25a',news(1),*SHT,roll=3,**NP)); full('26',p('26a',news(2),*SHT,roll=-3,**NP))
two('27',p('27a',takes,(.1,-2.9,.95),(.05,.4,1.25),34,roll=-3,**NN),p('27b',gives,(.30,-2.7,1.5),(.30,.7,1.38),35,roll=3,**NN),y=.5,inside=1)
two('28',p('28a',gundown('talk','talk',ml=(.05,-.2,.95),tk=0),(.05,-2.5,1.6),(.05,.3,1.34),38,roll=3,**RM),p('28b',gundown('talk','calm',tk=0),cam=cu('m',-8,0,1.15,42,up=.08,side=-.14,roll=-3),**RM),y=.52,inside=1)
two('29',p('29a',boxon('calm','talk'),cam=cu('s',-50,0,1.25,42,up=.05,side=-.18,roll=-3),**RM),p('29b',boxon('talk','calm'),MC,ML_,38,roll=3,**RM),y=.48,inside=1)
# ------------------------------------------------------------------ neither of us said it
two('30',p('30a',bothlook(0),(.0,-2.3,1.5),(.0,.1,1.40),38,roll=-2,**RM),p('30b',bothlook(1),(.0,-2.3,1.5),(.0,.1,1.40),38,roll=2,**RM),y=.5,inside=1)
three('31',p('31a',bothlook(0),cam=cu('s',-6,0,1.0,42,up=.06,side=0,roll=-3),**RM),p('31b',bothlook(1),cam=cu('x',20,0,1.6,42,up=.12,side=-.22,roll=3),**RM),p('31c',mothers,(.0,-2.3,1.5),(.0,.5,1.44),38,roll=-3,**RM),y=(.32,.66),inside=1)
two('32',p('32a',lends(),(.05,-2.6,1.5),(.05,.3,1.42),38,roll=3,**RM),p('32b',home30(),(-.03,-3.9,1.5),(-.03,0,1.50),40,roll=-3,**BR),y=.5,inside=1)
full('33',p('33a',frontpage,(0,-3.1,1.47),(0,0,1.47),60,roll=-2,**NP))
full('00',p('0a',cover,(0,-2.4,1.5),(0,.5,1.58),46,roll=-2,**CO))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
