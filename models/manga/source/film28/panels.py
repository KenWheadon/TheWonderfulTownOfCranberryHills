"""FAMILY BUSINESS, chapter 28: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ Mr. Finley
full('01',p('1a',firm28,(.3,-7.2,1.35),(.1,4,4.0),30,roll=-2,**DAY))
two('02',p('2a',desk('talk'),(-.10,-2.9,1.5),(-.10,.3,1.42),37,roll=-3,**OF),p('2b',desk('drive','talk'),cam=cu('s',-24,0,1.2,42,up=.05,side=-.22,roll=3),**OF),y=.55,inside=1)
three('03',p('3a',desk('drive','talk',pad=1),(-.15,-2.75,1.5),(-.15,.3,1.55),38,roll=3,**OF),p('3b',desk('talk'),cam=cu('f',10,0,1.25,42,up=.08,side=.20,roll=-3),**OF),p('3c',padsmoke,(0,-2.3,0),(.06,0,.08),42,roll=3,**OF),y=(.36,.68),inside=1)
two('04',p('4a',desk('talk'),(-.10,-2.6,1.5),(-.10,.3,1.50),38,roll=-3,**OF),p('4b',desk('glance','talk'),cam=cu('s',-20,0,1.25,42,up=.05,side=-.24,roll=3),**OF),y=.5,inside=1)
three('05',p('5a',desk('talk'),(-.15,-2.75,1.5),(-.15,.3,1.55),38,roll=3,**OF),p('5b',desk('drive','calm',(.3,.2,1.2),sR=H((.10,.44,.02),(0,1,.2),(1,0,0),40),extra=five()),(-.15,-2.75,1.5),(-.15,.3,1.50),40,roll=-3,**OF),p('5c',desk('talk','wide',(.0,.2,1.3),sR=H((.10,.44,.02),(0,1,.2),(1,0,0),40),extra=fivefire),(-.15,-2.75,1.5),(-.15,.3,1.50),40,roll=3,**OF),y=(.33,.66),inside=1)
full('06',p('6a',halls,(.02,-3.9,1.55),(.0,0,1.28),33,roll=-2,**OF))
# ------------------------------------------------------------------ the register of companies
two('07',p('7a',signreg,(.05,-4.4,1.65),(.0,.9,1.55),36,roll=3,**OF),p('7b',atcounter('talk',fi=0),(-.15,-2.0,1.5),(-.15,.9,1.52),38,roll=-3,**OF),y=.54,inside=1)
three('08',p('8a',atcounter('calm','talk',fi=0),(-.15,-2.7,1.55),(-.15,.9,1.62),40,roll=-3,**OF),p('8b',atcounter('talk',fi=0),cam=cu('c',-10,0,1.3,42,up=.05,side=-.24,roll=3),**OF),p('8c',atcounter('talk','talk',fi=0),(-.10,-2.7,1.55),(-.10,.9,1.62),40,roll=-3,**OF),y=(.33,.66),inside=1)
three('09',p('9a',outin(0),(.35,-3.1,1.5),(.35,.8,1.22),36,roll=3,**OF),p('9b',outin(1),(.20,-3.1,1.5),(.20,.8,1.26),36,roll=-3,**OF),p('9c',atcounter('talk',fi=0),cam=cu('c',-14,0,1.3,42,up=.05,side=-.24,roll=3),**OF),y=(.34,.68),inside=1)
two('10',p('10a',waits(),(.20,-2.5,1.45),(.20,.8,1.50),36,roll=-3,**OF),p('10b',waits('calm','glancer'),cam=cu('f',-10,0,1.5,40,up=.05,side=-.12,roll=3),**OF),y=.56,inside=1)
# ------------------------------------------------------------------ white collars
two('11',p('11a',collardoor,(.15,-2.5,1.5),(.15,1.2,1.56),37,roll=3,**OF),p('11b',collardoor,cam=cu('f',16,0,1.35,42,up=.05,side=.22,roll=-3),**OF),y=.58,inside=1)
full('12',p('12a',collars28,(.03,-2.6,1.65),(.03,1,1.22),35,roll=-2,**OF))
three('13',p('13a',morning(0),(-.05,-3.0,1.5),(-.05,.3,1.56),38,roll=-3,**OF),p('13b',morning(1),(.05,-2.5,1.5),(.05,.3,1.46),38,roll=3,**OF),p('13c',morning(2),(.10,-2.9,1.5),(.10,.0,1.53),38,roll=-3,**OF),y=(.33,.66),inside=1)
two('14',p('14a',collarbang,(.15,-2.5,1.5),(.15,.6,1.40),37,roll=3,**OF),p('14b',caseclosed,(.1,-2.5,1.35),(.1,.6,.62),38,roll=-3,**OF),y=.54,inside=1)
# ------------------------------------------------------------------ the skeleton staff
two('15',p('15a',staffdoor,(.20,-2.6,1.5),(.20,1.2,1.56),37,roll=-3,**OF),p('15b',staffdoor,cam=cu('f',14,0,1.35,42,up=.05,side=.22,roll=3),**OF),y=.56,inside=1)
full('16',p('16a',staff28,(.15,-3.1,1.95),(.15,.6,1.10),33,roll=-2,**OF))
three('17',p('17a',deborah(0,'talk'),(-.02,-2.6,1.5),(-.02,.6,1.55),38,roll=3,**OF),p('17b',deborah(1),(1.0,-2.6,1.5),(1.0,.5,1.44),38,roll=-3,**OF),p('17c',deborah(2),(.60,-.85,1.35),(.52,1.0,1.28),42,roll=3,**OF),y=(.33,.66),inside=1)
two('18',p('18a',clockshot,(.15,-2.6,1.5),(.10,.9,1.72),36,roll=3,**OF),p('18b',whywecame,cam=cu('s',-18,0,1.3,42,up=.05,side=-.22,roll=-3),**OF),y=.56,inside=1)
full('19',p('19a',lunch,(.0,-3.0,2.0),(.0,.6,1.0),33,roll=-2,**OF))
# ------------------------------------------------------------------ number four
two('20',p('20a',waits(n=4,pose='talk',sl=(.8,.6,1.4)),(.20,-2.5,1.45),(.20,.8,1.50),36,roll=3,**OF),p('20b',waits('talk',n=4,sl=(.3,-1,1.2)),cam=cu('s',-4,0,1.3,42,up=.05,side=-.22,roll=-3),**OF),y=.54,inside=1)
three('21',p('21a',waits('calm','talk',n=4),cam=cu('f',-12,0,1.35,42,up=.05,side=-.24,roll=3),**OF),p('21b',shoesdown,cam=pt('c',(.20,-1.5,.62),42,.04,roll=-3),**OF),p('21c',waits('sad','drive',n=4,sl=(-.45,.2,.6),t=0),cam=cu('s',4,0,1.2,42,up=.05,side=-.18,roll=3),**OF),y=(.33,.60),inside=1)
# ------------------------------------------------------------------ business, all of it
three('22',p('22a',asset(0),(.22,-2.8,1.6),(.22,.5,1.10),37,roll=-3,**OF),p('22b',assetclose,cam=pt('c',(.0,-1.9,1.05),42,.06,roll=3),**OF),p('22c',asset(2,'talk'),(.20,-2.8,1.5),(.25,.5,1.44),38,roll=-3,**OF),y=(.38,.64),inside=1)
two('23',p('23a',insiders,(.0,-2.4,1.5),(.0,.5,1.40),38,roll=3,**OF),p('23b',insidetalk(),(.10,-3.1,1.5),(.10,-.3,1.52),38,roll=-3,**OF),y=.54,inside=1)
two('24',p('24a',hostile(0),(.0,-1.9,1.5),(-.05,1.1,1.38),38,roll=-3,**OF),p('24b',hostile(1),(.0,-1.8,1.5),(.0,1.1,1.40),38,roll=3,**OF),y=.5,inside=1)
three('25',p('25a',takefreeze,(.25,-2.4,1.5),(.25,.6,1.44),37,roll=3,**OF),p('25b',whywecame,(.08,-2.5,1.5),(.08,0,1.44),38,roll=-3,**OF),p('25c',takebang,(.12,-3.3,1.5),(.10,.5,.86),36,roll=3,**OF),y=(.35,.67),inside=1)
full('26',p('26a',hallout,(.02,-3.9,1.55),(.0,0,1.28),33,roll=-2,**OF))
# ------------------------------------------------------------------ under N
two('27',p('27a',atcounter('talk','calm',n=41907,sl=(.3,1.4,1.55),mess=1,fi=0),(.15,-2.6,1.6),(.15,.9,1.62),36,roll=3,**OF),p('27b',atcounter('calm','talk',n=41907,fi=0,mess=1),cam=cu('s',-70,0,1.4,42,up=.08,side=-.20,roll=-3),**OF),y=.56,inside=1)
full('28',p('28a',vault28,(.0,-4.1,1.3),(.05,2,2.15),30,roll=-2,**VL))
three('29',p('29a',reading(0),(.0,-2.0,1.65),(.0,.3,1.42),38,roll=3,**VL),p('29b',bookclose(0),(0,-3.1,0),(0,0,.0),42,roll=-3,**VL),p('29c',bookclose(1),(0,-3.1,0),(.0,0,.0),42,roll=3,**VL),y=(.33,.66),inside=1)
two('30',p('30a',everybody,(-.05,-2.5,1.55),(-.05,.4,1.40),36,roll=-3,**VL),p('30b',anyone,cam=cu('f',0,2,1.45,40,up=.16,side=.0,roll=3),**VL),y=.52,inside=1)
three('31',p('31a',tomato,(.30,-1.9,-.10),(.26,0,-.14),42,roll=-3,**VL),p('31b',taste28,cam=cu('s',6,0,1.15,42,up=.05,side=.18,roll=3),**VL),p('31c',cooking('calm','talk'),(.05,-2.4,1.5),(.05,0,1.44),38,roll=-3,**VL),y=(.34,.66),inside=1)
two('32',p('32a',cooking('talk','drive'),(.05,-2.7,1.5),(.05,0,1.53),38,roll=3,**VL),p('32b',cooking('stern','talk'),(.0,-2.5,1.5),(.0,0,1.55),38,roll=-3,**VL),y=.5,inside=1)
full('33',p('33a',down28,(.06,-3.7,1.6),(.04,1,1.42),33,roll=-2,**BF))
full('00',p('0a',cover,(0,-3.0,1.5),(0,.4,1.34),36,roll=-2,**OF))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
