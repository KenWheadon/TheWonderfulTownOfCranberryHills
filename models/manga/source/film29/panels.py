"""COOKING THE BOOKS, chapter 29: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ the kitchen
full('01',p('1a',kitchenall,(.0,-3.5,1.7),(.0,.9,1.42),34,roll=-2,**CO))
two('02',p('2a',cooks(),(.0,-2.3,1.55),(-.02,.9,1.44),37,roll=-3,**CO),p('2b',panclose,(.06,-2.0,.05),(.02,.4,-.02),42,roll=3,**CO),y=.55,inside=1)
three('03',p('3a',cooks('talk','calm'),cam=cu('a',-14,0,1.25,42,up=.08,side=-.20,roll=3),**CO),p('3b',cooks('calm','calm',al=(.0,.0,1.1),taste=1),cam=cu('a',16,0,1.15,42,up=.08,side=.18,roll=-3),**CO),p('3c',fincook,cam=cu('f',-8,0,1.4,42,up=.08,side=-.22,roll=3),**CO),y=(.33,.66),inside=1)
two('04',p('4a',cooks('calm','talk'),cam=cu('s',-50,0,1.25,42,up=.05,side=-.20,roll=-3),**CO),p('4b',cooks('talk','calm'),(.05,-1.9,1.55),(.02,.9,1.48),38,roll=3,**CO),y=.48,inside=1)
full('05',p('5a',soupbig,(0,-3.3,0),(0,0,0),40,roll=-3,flat=dict(PkS=.24)))
two('06',p('6a',atpot(0,'squint'),(-.05,-1.9,1.55),(-.05,.5,1.36),38,roll=-3,**CO),p('6b',atpot(1,'wide'),(-.05,-1.9,1.55),(-.05,.5,1.52),38,roll=3,**CO),y=.5,inside=1)
two('07',p('7a',pagebig,(0,-3.0,0),(0,0,.02),42,roll=-3,flat=dict(PkS=.24)),p('7b',readsit('squint'),(.10,-2.5,1.5),(.10,.0,1.46),38,roll=3,**CO),y=.56,inside=1)
two('08',p('8a',readsit('talk'),(.10,-2.5,1.5),(.10,.0,1.48),38,roll=-3,**CO),p('8b',pasta29,(.05,-2.3,1.55),(.02,.9,1.44),37,roll=3,**CO),y=.5,inside=1)
# ------------------------------------------------------------------ the one honest door
full('09',p('9a',frogdoor29,(.03,-3.9,1.5),(.03,1,1.50),33,roll=-2,**OF))
two('10',p('10a',bursts,(.05,-1.6,1.45),(-.02,1.4,1.42),38,roll=3,**OF),p('10b',four(),(.0,-1.75,1.6),(.0,1.2,1.22),35,roll=-3,**OF),y=.46,inside=1)
three('11',p('11a',boss('calm','talk'),(-.10,-3.1,1.5),(-.10,.6,1.58),38,roll=3,**OF),p('11b',boss('talk'),cam=cu('b',-10,0,1.35,42,up=.10,side=-.18,roll=-3),**OF),p('11c',boss('talk','squint'),(-.10,-3.1,1.5),(-.10,.6,1.58),38,roll=3,**OF),y=(.34,.66),inside=1)
full('12',p('12a',office_all,(.02,-3.6,2.05),(.02,.7,1.10),34,roll=-2,**OF))
three('13',p('13a',dartshows('r','talk'),(.0,-3.0,1.5),(.0,.1,1.56),38,roll=-3,**OF),p('13b',dartshows('r'),cam=cu('k',42,0,1.15,42,up=.10,side=-.20,roll=3),**OF),p('13c',flat29(CK.receipt),(0,-3.3,.25),(0,0,.25),42,roll=-3,**OF),y=(.33,.64),inside=1)
two('14',p('14a',cards29(0,df='talk'),(.0,-2.1,1.55),(.0,.5,1.32),38,roll=3,**OF),p('14b',cards29(1,'talk'),(.0,-2.5,1.55),(.0,.5,1.46),38,roll=-3,**OF),y=.5,inside=1)
three('15',p('15a',taxes,(-.05,-3.0,1.5),(-.05,.5,1.48),37,roll=-3,**OF),p('15b',rivet,cam=cu('g',-12,0,1.25,42,up=.10,side=-.10,roll=3),**OF),p('15c',boss('talk'),cam=cu('b',14,0,1.3,42,up=.10,side=.18,roll=-3),**OF),y=(.36,.68),inside=1)
three('16',p('16a',looksin(0),(-.10,-2.6,1.5),(-.10,.5,1.16),37,roll=3,**OF),p('16b',looksin(1),(.45,-1.4,1.5),(.50,1.5,1.62),38,roll=-3,**OF),p('16c',looksin(2),(.20,-1.9,1.5),(.20,.7,1.40),37,roll=3,**OF),y=(.34,.66),inside=1)
two('17',p('17a',sweats,cam=cu('s',0,0,1.15,42,up=.06,side=0,roll=-3),**OF),p('17b',boss('talk','calm'),(-.10,-2.7,1.5),(-.10,.6,1.52),38,roll=3,**OF),y=.52,inside=1)
# ------------------------------------------------------------------ how did we do
two('18',p('18a',dartshows('s'),(.0,-2.5,1.5),(.0,.1,1.42),38,roll=-3,**OF),p('18b',flat29(CK.survey),(0,-3.0,.02),(0,0,.0),42,roll=3,**OF),y=.5,inside=1)
three('19',p('19a',boss('talk','calm'),cam=cu('b',-12,0,1.35,42,up=.10,side=-.20,roll=3),**OF),p('19b',signs29,(-.10,-2.7,1.5),(-.10,.5,1.46),38,roll=-3,**OF),p('19c',flat29(CK.survey,tick=1),(.32,-1.9,.02),(.32,0,.06),42,roll=3,**OF),y=(.33,.68),inside=1)
two('20',p('20a',boss('calm','talk',bl=(.16,.4,.9),gun=1,clean=1),(-.08,-2.6,1.6),(-.08,.6,1.42),38,roll=-3,**OF),p('20b',boss('wide','calm',bl=(.16,.5,.85),gun=1,clean=1),(.16,-.75,1.25),(.30,1.0,1.06),38,roll=3,**OF),y=.5,inside=1)
full('21',p('21a',bossface,cam=cu('b',0,-2,1.05,44,up=.14,side=0,roll=-2),flat=dict(HsPapA=1.,PkS=1.,PkPaper=.0,HsFloor=1.)))
three('22',p('22a',boss('talk','calm',gun=1,clean=1),cam=cu('b',-12,0,1.3,42,up=.10,side=-.20,roll=3),**OF),p('22b',boss('calm','talk',gun=1,clean=1),cam=cu('s',-22,0,1.25,42,up=.06,side=-.22,roll=-3),**OF),p('22c',boss('talk','calm',gun=1,clean=1),(-.10,-3.1,1.5),(-.10,.6,1.58),38,roll=3,**OF),y=(.33,.66),inside=1)
# ------------------------------------------------------------------ what the Boss remembers
page('23',(1,1,[p('23a',years,(.0,-2.3,1.55),(.0,1.0,1.40),34,roll=-2,**MM)],[]),bg='black')
page('24',(1,1,[p('24a',knockopen,(.0,-3.0,1.35),(.0,1.5,1.42),34,roll=2,**MM)],[]),bg='black')
page('25',(1,1,[p('25a',doorfull,(.0,-3.2,1.25),(.0,1.5,1.30),33,roll=-2,**MM)],[]),bg='black')
page('26',(1,1,[p('26a',left29,(.0,-2.6,1.15),(.0,.5,.86),36,roll=2,**MM)],[]),bg='black')
two('27',p('27a',boss('talk','talk',gun=1,clean=1),(-.10,-2.7,1.5),(-.10,.6,1.52),38,roll=-3,**OF),p('27b',boss('talk','calm',gun=1,clean=1),cam=cu('s',-22,0,1.2,42,up=.06,side=-.22,roll=3),**OF),y=.52,inside=1)
# ------------------------------------------------------------------ we sent a bill
three('28',p('28a',boss('talk','calm',gun=1,clean=1),cam=cu('b',14,0,1.3,42,up=.10,side=.18,roll=3),**OF),p('28b',limefile,(-.25,-2.3,1.5),(-.25,.6,1.46),38,roll=-3,**OF),p('28c',flat29(CK.invoice),(0,-3.5,.22),(0,0,.22),42,roll=3,**OF),y=(.32,.66),inside=1)
two('29',p('29a',flat29(CK.address),(0,-2.75,.0),(0,0,.0),42,roll=-3,**OF),p('29b',boss('calm','talk',gun=0,clean=1),cam=cu('s',-18,0,1.15,42,up=.06,side=-.20,roll=3),**OF),y=.46,inside=1)
two('30',p('30a',validated,(.02,-2.4,1.5),(.02,.0,1.44),38,roll=-3,**OF),p('30b',outside29('talk'),(.08,-2.6,1.5),(.08,0,1.50),38,roll=3,**HW),y=.5,inside=1)
two('31',p('31a',outside29('calm','talk'),cam=cu('f',-10,0,1.35,42,up=.08,side=-.20,roll=3),**HW),p('31b',after,(.05,-2.3,1.5),(.05,.6,1.38),36,roll=-3,**OF),y=.46,inside=1)
two('32',p('32a',atma,(.22,-2.3,1.5),(.22,.2,1.44),38,roll=-3,**KT),p('32b',inhall,(.25,-2.5,1.5),(.25,.2,1.50),38,roll=3,**HW),y=.5,inside=1)
full('33',p('33a',brine29,(-.1,-7.0,1.5),(-.1,1,3.1),31,roll=-2,**BR))
full('00',p('0a',cover,(0,-2.4,1.5),(0,.5,1.58),46,roll=-2,**CO))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
