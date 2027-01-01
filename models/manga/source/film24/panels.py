"""FAMILY STYLE, chapter 24: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ also a detective
LR=dict(flat=dict(HsPapB=.24,HsPapA=.10,HsFloor=.13,PkWood=.62,PkG=.34,PkS=.18,HsWood=1.)); PHT=dict(flat=dict(PkS=.10,PkG=.24)); CP=dict(flat=dict(HsPapB=.24,HsFloor=.13,PkS=.18,PkWood=.46,HsWood=1.)); MEM=dict(flat=dict(HsGrass=.62,PkG=.62,PkS=.34),sky=.34)
full('01',p('1a',atdoor,(-.62,-3.5,1.35),(.06,1,1.62),35,roll=-2,**LR))
two('02',p('2a',opened(),(-.75,-2.9,1.5),(.18,.5,1.42),36,roll=-3,**LR),p('2b',opened('talk','calm'),nofg=('s',),cam=cu('x',4,0,1.35,44,up=.04,side=-.20,roll=3),**LR),y=.56,inside=1)
full('03',p('3a',inside,(-.30,-4.9,1.55),(-.05,1,1.62),35,roll=-2,**LR))
two('04',p('4a',sitdown,(-.2,-3.7,1.45),(-.25,0,1.22),34,roll=-3,**LR),p('4b',two_('happy','talk',(.5,-.2,1.3),(-.5,-1.5,1.2)),(.15,-2.9,1.25),(0,.9,.98),38,roll=3,**LR),y=.5,inside=1)
full('05',p('5a',two_(),(0,-3.9,1.3),(0,.9,1.36),38,roll=0,**LR))
two('06',p('6a',two_('calm','talk',None,AT_X),cam=cu('s',18,0,1.15,42,up=.05,side=.16,roll=3),**LR),p('6b',two_('talk','calm',AT_S),cam=cu('x',-14,0,1.15,42,up=.05,side=-.16,roll=-3),**LR),y=.5,inside=1)
two('07',p('7a',two_('calm','shut'),cam=cu('s',-30,-2,1.15,42,up=.06,side=-.10,roll=-3),**LR),p('7b',two_('half','calm',AT_S),cam=cu('x',-6,0,1.25,42,up=.05,side=-.18,roll=3),**LR),y=.5,inside=1)
# ------------------------------------------------------------------ the album
three('08',p('8a',two_('calm','talk',(.4,-.2,1.1),(-.45,-.2,1.2),sR=UPR,extra=showstrip),(.3,-2.7,1.3),(.05,.8,1.06),38,roll=-3,**LR),p('8b',stripclose,(0,-4.6,.45),(0,0,.42),46,roll=3,**DK),p('8c',two_('talk','calm',AT_S,AT_X),cam=cu('x',-14,0,1.15,42,up=.05,side=-.16,roll=-3),**LR),y=(.40,.66),inside=1)
full('09',p('9a',ph_mom,(-.08,-3.3,1.25),(-.08,0,1.12),46,roll=3,**PHT))
two('10',p('10a',two_('calm','talk',(-.35,0,.8),(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),(.25,-2.6,1.45),(.0,.8,1.06),38,roll=-3,**LR),p('10b',two_('talk','calm',(-.35,0,.8),(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),cam=cu('x',-20,4,1.25,42,up=.03,side=-.14,roll=3),**LR),y=.52,inside=1)
three('11',p('11a',ph_dadm,(0,-2.9,1.15),(0,0,1.02),40,roll=-2,**PHT),p('11b',two_('calm','squint',(-.35,0,.8),(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),cam=cu('s',14,0,1.05,42,up=.06,side=.16,roll=3),**LR),p('11c',two_('talk','calm',AT_S,(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),cam=cu('x',-14,0,1.05,42,up=.06,side=-.16,roll=-3),**LR),y=(.42,.70),inside=1)
three('12',p('12a',ph_uncle,(.0,-1.9,1.55),(0,0,1.55),42,roll=-3,**PHT),p('12b',ph_aunts,(.0,-2.3,1.50),(0,0,1.46),42,roll=3,**PHT),p('12c',ph_lake,(.0,-3.7,1.60),(-.16,0,1.56),42,roll=-2,**PHT),y=(.33,.66),inside=1)
two('13',p('13a',two_('calm','squint',(-.35,0,.8),(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),cam=cu('s',-34,-2,1.15,42,up=.06,side=-.12,roll=-3),**LR),p('13b',two_('talk','squint',(-.35,0,.8),(-.35,0,.8),xR=BKH['R'],xL=BKH['L'],extra=withalbum),(-.15,-2.5,1.5),(-.08,.8,1.06),38,roll=3,**LR),y=.5,inside=1)
# ------------------------------------------------------------------ the wallet
two('14',p('14a',two_('calm','talk',AT_S,AT_X,sR=UPR),cam=cu('s',14,0,1.15,42,up=.05,side=.16,roll=3),**LR),p('14b',two_('wide','calm',(.3,-.4,.5),(.3,-.4,.5),sR=UPO,extra=holdwallet),(.25,-2.3,1.1),(.05,.5,.84),34,roll=-3,**LR),y=.42,inside=1)
full('15',p('15a',ph_gran,(.02,-2.1,1.21),(.02,0,1.20),70,roll=-2,**PHT))
two('16',p('16a',two_('talk','calm',(.4,0,.8),(.4,0,.8)),cam=cu('x',-14,0,1.15,42,up=.05,side=-.16,roll=-3),**LR),p('16b',two_('calm','half',(.4,0,.8),(.4,-3,.9)),cam=cu('s',18,0,1.15,42,up=.05,side=.16,roll=3),**LR),y=.5,inside=1)
two('17',p('17a',ph_wife,(0,-3.1,1.45),(0,0,1.36),44,roll=3,**PHT),p('17b',two_('calm','talk',AT_S,AT_X),(-.2,-2.5,1.3),(0,.8,1.08),38,roll=-3,**LR),y=.55,inside=1)
three('18',p('18a',ph_dads,(0,-4.6,1.25),(0,0,.92),42,roll=2,**PHT),p('18b',two_('talk','calm',(.4,0,.8),(.4,0,.8)),cam=cu('x',-14,0,1.05,42,up=.06,side=-.16,roll=-3),**LR),p('18c',two_('calm','talk',AT_S,(.4,-3,1.0)),cam=cu('s',14,0,1.05,42,up=.06,side=.16,roll=3),**LR),y=(.42,.70),inside=1)
three('19',p('19a',two_('calm','squint',(.4,-.5,.3),(.4,-.5,.3)),cam=cu('s',-30,-2,1.05,42,up=.07,side=-.12,roll=-3),**LR),p('19b',two_('talk','calm',AT_S),cam=cu('x',-14,0,1.05,42,up=.06,side=-.16,roll=3),**LR),p('19c',two_('calm','sad',AT_S,(.4,-4,1.1)),cam=cu('s',8,0,.95,42,up=.06,side=.14,roll=-3),**LR),y=(.33,.66),inside=1)
# ------------------------------------------------------------------ one case
full('20',p('20a',onecase,(-.2,-3.1,1.35),(0,2.6,2.05),32,roll=-3,**LR))
two('21',p('21a',atboard('talk'),cam=cu('x',-26,-2,1.15,42,up=.06,side=-.14,roll=3),**LR),p('21b',atboard('calm','talk'),cam=cu('s',26,-2,1.15,42,up=.06,side=.14,roll=-3),**LR),y=.5,inside=1)
three('22',p('22a',atboard('calm','talk'),(0,-1.9,1.5),(0,1.1,1.48),36,roll=-3,**LR),p('22b',atboard('happy','calm'),cam=cu('x',-26,-2,1.05,42,up=.07,side=-.14,roll=3),**LR),p('22c',atboard('calm','stern'),cam=cu('s',26,-2,1.05,42,up=.07,side=.14,roll=-3),**LR),y=(.36,.68),inside=1)
# ------------------------------------------------------------------ the same recipe
two('23',p('23a',looks(),cam=cu('x',-44,-2,1.15,42,up=.06,side=-.14,roll=-3),**CP),p('23b',looks(),(-.15,-2.1,1.35),(-.12,0,1.14),36,roll=3,**CP),y=.46,inside=1)
full('24',p('24a',looks(1),(.55,-2.5,1.10),(-.22,0,1.30),34,roll=-5,**CP))
full('25',p('25a',cupshot,(-.55,-2.6,1.10),(.36,0,1.30),34,roll=5,**CP))
two('26',p('26a',halfcup(1),(.15,-1.45,.50),(-.06,0,.17),44,roll=-4,**CP),p('26b',halfcup(-1),(-.15,-1.45,.50),(.06,0,.17),44,roll=4,**CP),y=.5,inside=1)
three('27',p('27a',taste('x','half'),cam=cu('x',-16,0,1.05,42,up=.05,side=-.12,roll=-3),**LR),p('27b',taste('s','half'),cam=cu('s',16,0,1.05,42,up=.05,side=.12,roll=3),**LR),p('27c',taste('xs','calm'),(0,-2.5,1.3),(0,.8,1.10),40,roll=-2,**LR),y=(.32,.64),inside=1)
full('28',p('28a',boardsmall,(0,-4.4,1.5),(0,2.6,2.10),32,roll=0,**LR))
three('29',p('29a',two_('talk','calm',AT_S,AT_X),cam=cu('x',-14,0,1.05,42,up=.06,side=-.16,roll=3),**LR),p('29b',two_('talk','calm',AT_S,AT_X),(-.1,-2.3,1.3),(0,.8,1.12),40,roll=-3,**LR),p('29c',two_('calm','talk',AT_S,AT_X),cam=cu('s',14,0,1.05,42,up=.06,side=.16,roll=3),**LR),y=(.33,.66),inside=1)
two('30',p('30a',two_('calm','talk',None,None),cam=cu('s',-24,0,1.15,42,up=.06,side=-.14,roll=-3),**LR),p('30b',onecase,(0,-4.4,1.6),(0,2.6,1.95),38,roll=2,**LR),y=.46,inside=1)
# ------------------------------------------------------------------ as is
two('31',p('31a',tagclose,cam=pt('c',(-.25,-1.15,.28),42,.03,roll=-4),**LR),p('31b',leaving,(.35,-2.9,1.45),(.55,.5,1.06),35,roll=3,**LR),y=.44,inside=1)
three('32',p('32a',thats('lamp'),(-1.25,-1.6,1.45),(-1.45,1.0,1.28),38,roll=-3,**LR),p('32b',thats('rug'),(.0,-3.5,1.9),(.1,-.1,.74),36,roll=3,**LR),p('32c',thats('jar'),(3.2,-.25,1.5),(1.48,1.2,1.26),38,roll=-3,**LR),y=(.33,.66),inside=1)
three('33',p('33a',offer24('happy','squint'),cam=cu('x',-30,-2,1.1,42,up=.06,side=-.14,roll=-3),**LR),p('33b',offer24('talk','calm',R=H((.30,.34,-.10),(.5,.8,.1),(0,0,1),8)),(0,-3.4,1.5),(0,0,1.57),38,roll=3,**LR),p('33c',offer24('talk2','calm'),nofg=('s',),cam=cu('x',-20,0,1.25,42,up=.05,side=.16,roll=-3),**LR),y=(.32,.68),inside=1)
full('34',p('34a',moving,(-.9,-8.2,1.3),(.12,0,1.75),40,roll=-2,**STT))
# ------------------------------------------------------------------ home
full('35',p('35a',allback,(.25,-4.3,1.35),(-.05,.6,1.30),33,roll=-2,**HM_))
three('36',p('36a',neverliked,(.1,-3.3,1.45),(.0,0,1.34),36,roll=-3,**HM_),p('36b',onhome('calm','talk'),(-.25,-2.5,1.25),(-.25,.8,1.06),38,roll=3,**HM_),p('36c',onhome('talk','talk',(.3,0,1.3),(-.7,0,1.3)),(-.05,-2.3,1.35),(-.25,.8,1.12),38,roll=-3,**HM_),y=(.33,.64),inside=1)
three('37',p('37a',putback,(2.5,-1.0,1.5),(.90,.75,1.30),38,roll=-3,**NT),p('37b',tagbig(0),(0,-2.9,.0),(.0,0,.03),46,roll=4,**NT),p('37c',tagbig(1),(0,-2.9,.0),(.0,0,.03),46,roll=-3,**NT),y=(.40,.70),inside=1)
two('38',p('38a',asks(),(-.05,-2.9,1.5),(0,0,1.28),38,roll=-3,**NT),p('38b',asks('calm','sad'),cam=cu('s',4,0,1.0,42,up=.07,side=.0,roll=3),**NT),y=.5,inside=1)
full('39',p('39a',memory,(.15,-3.3,1.45),(.22,2,1.62),32,roll=-2,**MEM))
full('00',p('0a',cover,(0,-3.4,1.35),(0,0,1.22),40,roll=-2))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
