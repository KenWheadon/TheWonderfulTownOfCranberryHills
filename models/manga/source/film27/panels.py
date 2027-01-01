"""MOTHER SAUCE, chapter 27: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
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
# ------------------------------------------------------------------ 22 Tide Street
full('01',p('1a',street27,(.05,-4.9,1.5),(-.15,3,1.95),34,roll=-2,**DAY))
two('02',p('2a',knock,(.05,-2.6,1.45),(-.05,.6,1.40),37,roll=-3,**DAY),p('2b',ajar27,(.0,-1.9,1.45),(.0,.8,1.38),40,roll=3,**DAY),y=.5,inside=1)
three('03',p('3a',feet27,cam=pt('c',(.25,-1.35,.62),42,.02,roll=3),**KT),p('3b',shoesq('talk'),(.10,-2.9,1.5),(.08,.2,1.46),38,roll=-3,**DAY),p('3c',shoesq('calm','talk'),cam=cu('s',-20,0,1.15,42,up=.05,side=-.22,roll=3),**DAY),y=(.30,.66),inside=1)
full('04',p('4a',mom27,(.0,-2.55,1.45),(-.05,0,1.26),36,roll=2,**KT))
two('05',p('5a',ask(),(-.10,-2.6,1.5),(-.10,0,1.42),38,roll=-3,**KT),p('5b',ask('calm','talk',w=0),cam=cu('o',16,0,1.1,42,up=.05,side=.16,roll=3),**KT),y=.52,inside=1)
three('06',p('6a',ask(w=0),cam=cu('s',-20,0,1.15,42,up=.06,side=-.24,roll=-3),**KT),p('6b',ask('calm','talk',w=0),(.05,-2.8,1.5),(.05,0,1.50),38,roll=3,**KT),p('6c',ask('wide',w=0,sl=(.0,-4,1.5)),cam=cu('s',-46,0,1.0,42,up=.06,roll=-3),**KT),y=(.32,.68),inside=1)
page('07',(1,1,[p('7a',marking,(.14,-.75,1.25),(.14,2,1.08),36,roll=-2,**BL)],[]),bg='black')
two('08',p('8a',women('talk'),(.0,-2.3,1.5),(.0,0,1.44),38,roll=-3,**KT),p('8b',couldve,(.0,-2.3,1.5),(.0,0,1.44),38,roll=3,**KT),y=.5,inside=1)
# ------------------------------------------------------------------ under the lamp
three('09',p('9a',questions,(.20,-2.4,1.5),(.22,.3,1.36),38,roll=-3,**KT),p('9b',sitdown27,cam=cu('o',-10,0,1.15,42,up=.03,side=-.10,roll=3),**KT),p('9c',seated27(sl=(.9,.4,1.5)),(.0,-2.4,1.5),(.0,.3,1.24),38,roll=-3,**KT),y=(.36,.66),inside=1)
two('10',p('10a',seated27(sf='talk',of='talk',sl=(.9,.4,1.5)),(.18,-2.2,1.5),(.18,.3,1.34),38,roll=3,**KT),p('10b',lands,(.14,-2.0,1.5),(.18,.3,1.24),38,roll=-3,**KT),y=.5,inside=1)
full('11',p('11a',under,(.0,-2.7,1.5),(.0,.4,1.22),36,roll=2,**KT))
three('12',p('12a',seated27(1,of='talk',w=0,big=1.7),cam=cu('o',14,0,1.15,42,up=.05,side=.20,roll=-3),**KT),p('12b',seated27(1,sf='talk',sl=(.9,.4,1.5),big=1.7,w=0,o=0),(.05,-1.5,1.4),(.05,.4,1.24),38,roll=3,**KT),p('12c',seated27(1,wf='talk',o=0,big=1.7,sl=(0,-.2,.8)),cam=cu('w',-16,0,1.25,42,up=.05,side=-.24,roll=-3),**KT),y=(.33,.67),inside=1)
three('13',p('13a',gunshow,(.10,-2.5,1.6),(.10,.3,1.14),36,roll=-3,**KT),p('13b',taghand,cam=cu('o',-6,0,1.45,42,up=-.08,side=-.20,roll=3),**KT),p('13c',tagbig27,(0,-2.5,0),(0,0,0),42,roll=-3,**KT),y=(.37,.68),inside=1)
two('14',p('14a',paid(win=0),cam=cu('s',20,4,1.25,42,up=.05,side=.20,roll=3),**KT),p('14b',paid('calm','talk'),(.35,-2.2,1.5),(.35,.3,1.36),38,roll=-3,**KT),y=.46,inside=1)
# ------------------------------------------------------------------ the sale
page('15',(1,1,[p('15a',asremembered,(.15,-3.3,1.45),(.22,2,1.62),32,roll=-2,**BL)],[]),bg='black')
page('16',(1,1,[p('16a',asitwas,(.15,-3.0,1.40),(.15,2,1.35),34,roll=-2,**BL)],[]),bg='black')
three('17',p('17a',sells(0),cam=cu('y',24,6,1.1,40,up=.10,side=.10,roll=-3),**BL),p('17b',sells(1),(-.1,-.9,1.35),(.15,2,1.38),40,roll=3,**BL),p('17c',sells(2),(-.20,-1.7,1.3),(-.10,1,1.12),38,roll=-3,**BL),y=(.33,.66),bg='black',inside=1)
two('18',p('18a',writes,(-.15,-.9,1.45),(-.15,1.8,1.12),38,roll=3,**BL),p('18b',hasit,(.05,-2.1,1.25),(.0,0,1.02),40,roll=-3,**BL),y=.5,bg='black',inside=1)
two('19',p('19a',paid(),(.35,-2.3,1.5),(.35,.3,1.36),38,roll=-3,**KT),p('19b',paid('half','talk'),cam=cu('o',14,0,1.15,42,up=.05,side=.18,roll=3),**KT),y=.52,inside=1)
two('20',p('20a',paid('stern'),cam=cu('s',22,2,1.2,42,up=.06,side=.20,roll=3),**KT),p('20b',paid('calm','talk'),cam=cu('o',-8,0,1.25,42,up=.04,side=-.18,roll=-3),**KT),y=.5,inside=1)
full('21',p('21a',window27,(.25,-3.0,1.5),(.30,1,1.36),35,roll=-1,**KT))
two('22',p('22a',paid('sad',o=0,win=0) if 0 else seated27(lamp=0,gun=1,sf='sad',sl=(.1,-.2,.8),w=0,o=0,win=0),(.0,-1.7,1.4),(.0,.4,1.20),40,roll=-3,**KT),p('22b',gunalone,cam=pt('c',(-.15,-1.0,.75),42,0,roll=3),**KT),y=.52,inside=1)
page('23',(1,1,[p('23a',crayon27,(.0,-1.15,1.5),(.0,2.2,1.50),40,roll=-2,flat=dict(HsPapA=.62,HsPapB=1.,HsFloor=1.,HsTrim=.62,HsWood=1.,PkS=.34,PkG=1.))],[]),bg='black')
# ------------------------------------------------------------------ the album
p25=dict(roll=0)
two('24',p('24a',albumin,(.05,-2.4,1.6),(.05,.3,1.22),38,roll=-3,**KT),p('24b',photo(0),(.28,-2.9,1.4),(.28,0,1.10),40,roll=3,**PHT),y=.52,inside=1)
two('25',p('25a',photo(1),(.0,-2.9,1.3),(.0,0,.92),40,roll=-3,**PHT),p('25b',photo(2),(.0,-2.4,1.25),(.0,1,1.12),38,roll=3,**PHT),y=.5,inside=1)
three('26',p('26a',whereis(),(.02,-2.3,1.5),(.02,.3,1.32),38,roll=-3,**KT),p('26b',whereis('calm','talk'),cam=cu('o',14,0,1.15,42,up=.05,side=.20,roll=3),**KT),p('26c',photo(3),(.12,-2.1,1.3),(.12,0,1.18),40,roll=-3,**PHT),y=(.35,.66),inside=1)
full('27',p('27a',thephoto,(.0,-3.5,2.5),(.0,1.2,.75),35,roll=-1,**PHT))
# ------------------------------------------------------------------ none of yours
two('28',p('28a',seated27(lamp=0,sf='talk',sl=(.9,.4,1.5),w=0,o=0,win=0),(.05,-1.6,1.4),(.05,.4,1.26),40,roll=3,**KT),p('28b',whereis('calm','talk'),(.25,-2.2,1.5),(.25,.3,1.36),38,roll=-3,**KT),y=.46,inside=1)
three('29',p('29a',whereis(),cam=cu('s',-16,2,1.2,42,up=.06,side=-.24,roll=-3),**KT),p('29b',whereis('calm','talk'),cam=cu('o',14,0,1.2,42,up=.05,side=.22,roll=3),**KT),p('29c',whereis('calm','talk'),cam=cu('o',-14,0,.95,42,up=.05,side=-.18,roll=-3),**KT),y=(.33,.66),inside=1)
two('30',p('30a',writesdown,(.0,-1.9,1.5),(.0,.3,1.18),40,roll=3,**KT),p('30b',padbig,(0,-2.6,0),(0,0,.0),42,roll=-3,**KT),y=.5,inside=1)
# ------------------------------------------------------------------ his shoes
three('31',p('31a',box27,(.0,-2.8,1.5),(.0,0,1.44),38,roll=-3,**KT),p('31b',shoesclose,cam=pt('c',(.25,-1.15,.42),42,.03,roll=3),**KT),p('31c',inshoes('talk'),(.05,-3.5,1.45),(.05,0,1.12),37,roll=-3,**KT),y=(.34,.60),inside=1)
two('32',p('32a',goodbye(),(.05,-2.7,1.5),(.05,.3,1.38),37,roll=-3,**DAY),p('32b',goodbye('talk','calm'),cam=cu('s',-20,0,1.25,42,up=.05,side=-.20,roll=3),**DAY),y=.55,inside=1)
full('33',p('33a',lastwalk,(.25,-3.9,1.35),(.25,2,1.62),35,roll=-2,**DAY))
full('00',p('0a',cover,(0,-2.55,1.5),(0,.4,1.55),38,roll=-2))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
