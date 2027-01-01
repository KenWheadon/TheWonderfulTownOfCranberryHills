"""SOME ASSEMBLY REQUIRED, chapter 19: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
Salandra is on the left and Shrimp Detective on the right."""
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
DKS=dict(ShTile=.62,ShBoard=.62,PkPaper=.62)
BED=dict(flat=dict(ShTile=.0,ShBoard=.24,HsPapB=.24))
# ------------------------------------------------------------------ home
full('01',p('1a',homeward,(-1.9,-11.6,1.5),(.55,1.5,2.05),40,roll=-2))
two('02',p('2a',doorway(),(-.25,-1.35,1.45),(.52,2.0,1.42),38,roll=3),p('2b',doorway('squint','half'),cam=cu('s',-14,-2,1.15,40,up=.17,side=-.22,roll=-4)),y=.56)
full('03',p('3a',nothing,(0.15, -4.6, 1.55),(-0.15, 0.6, 1.08),46,roll=0))
three('04',p('4a',tell('talk',wife=0),cam=cu('c',-28,4,1.05,42,up=.02,side=.05,roll=-3)),p('4b',tell('calm','squint'),(0.05, -3.3, 1.45),(0.02, 0, 1.3),29,roll=3),p('4c',tell('talk2'),cam=cu('c',18,0,.72,42,up=.04,roll=4)),y=(.33,.68),inside=1)
two('05',p('5a',floorcase,(-.60,-2.5,1.45),(1.2, 0.75, 0.9),31,roll=-4),p('5b',lastseen,(-.1,-3.4,1.35),(-.35,0,.62),42,roll=2),y=.52,inside=1)
two('06',p('6a',talkroom('calm','talk'),cam=cu('w',-26,-1,.95,42,up=.04,side=.02,roll=-3)),p('6b',talkroom(dict(blink=.35),'calm'),cam=cu('s',24,-3,.72,44,up=.06,roll=3)),y=.48,inside=1)
two('07',p('7a',onrug,(.5,-3.0,1.75),(-0.35, 0, 1.08),32,roll=-4),p('7b',watchman,(-.55,-3.2,.95),(-.25,1.0,1.02),33,roll=3),y=.5,inside=1)
# ------------------------------------------------------------------ the store
full('08',p('8a',outside,(-1.6, -19.6, 0.9),(0.5, 8, 7.0),30,roll=-3))
two('09',p('9a',entrance,(.1,-5.4,1.75),(.05,2.5,1.05),34,roll=2,**ST),p('9b',trailclose,(-.2,-3.4,1.0),(0.02, -0.1, 1.34),32,roll=-4,**ST),y=.55,inside=1)
two('10',p('10a',measurers,(.55,-3.3,1.45),(.45,.8,1.12),33,roll=-3,**ST),p('10b',pencils,(.65,-2.9,1.75),(0.35, 0.2, 1.42),36,roll=3,**ST),y=.48,inside=1)
two('11',p('11a',lists,(-.32,-1.95,1.50),(-0.46, 0, 1.45),42,roll=-3,**ST),p('11b',lists,(.34,-1.75,1.46),(0.47, 0, 1.45),40,roll=3,**ST),y=.5,inside=1)
full('12',p('12a',living,(-.9,-7.4,2.5),(-.05,1.2,1.28),39,roll=-2,**ST))
two('13',p('13a',fortybooks,(.0,-1.5,1.45),(-0.25, 1.5, 1.36),29,roll=3,**ST),p('13b',blankbook,(.20,-2.0,1.78),(.22,-.1,1.38),44,roll=-3,**ST),y=.55,inside=1)
two('14',p('14a',sleeper,(0.0, -3.7, 2.1),(-0.25, 0.9, 0.95),30,roll=-2,**BED),p('14b',whisper,(-.25,-2.55,1.45),(-0.28, -0.3, 1.6),42,roll=3,**BED),y=.56,inside=1)
two('15',p('15a',ringing,cam=pt('clock',(.35,-1.35,.30),44,.03,side=.10,roll=-6),**BED),p('15b',shootclock,(-1.55,-2.5,1.35),(-.35,-.1,1.18),33,roll=5,**BED),y=.46)
three('16',p('16a',clockhalf,cam=pt('clock',(.25,-1.15,.25),44,.0,side=.08,roll=5),**BED),p('16b',fivemore,(-.55,-.75,1.60),(-.72,1.0,.80),36,roll=-4,**BED),p('16c',taketen,(-.55,-2.3,1.40),(-0.72, 0, 1.62),38,roll=3,**BED),y=(.34,.67),inside=1)
full('17',p('17a',bodies,(-.2,-5.2,1.5),(0,10,3.6),27,roll=-2,**WH))
two('18',p('18a',opened,(-0.35, -0.95, 1.75),(0.3, 1.95, 0.85),31,roll=-4,**WH),p('18b',showsheet,(-0.05, -2.4, 1.55),(0.02, 0, 1.45),38,roll=3,**WH),y=.55,inside=1)
full('19',p('19a',thesheet,(0,-4.4,0),(0,0,-.02),124,roll=-2))
two('20',p('20a',pairsheet,(-.05,-2.1,1.52),(0, 0, 1.58),40,roll=3,**WH),p('20b',weapon,cam=pt('key',(-.15,-1.2,.02),40,.0,side=.12,roll=-3),**WH),y=.5,inside=1)
two('21',p('21a',itcomes,(.0,-2.0,1.50),(0,0,1.44),42,roll=-3,**WH),p('21b',itcomes,cam=cu('s',28,-2,.75,42,up=.05,roll=4),**WH),y=.52,inside=1)
# ------------------------------------------------------------------ they choose
three('22',p('22a',choose(1),(-.1,-3.9,1.5),(-0.42, 0, 1.24),29,roll=-2,**ST),p('22b',choose(3,'squint','talk',thieves(2,5,lambda M:F.table(M@Tr((0,0,-.1))@Matrix.Scale(.9,4)),(.3,3.4))),(0.7, -3.8, 1.75),(-0.4, 0, 1.28),29,roll=3,**ST),p('22c',choose(5,'calm','smile'),(-1.0, -3.8, 1.35),(-0.42, 0, 1.28),29,roll=-3,**ST),y=(.33,.66),d=.02,inside=1)
full('23',p('23a',highload,(1.0, -6.4, 0.85),(0.08, 0, 1.3),49,roll=-5,**ST))
full('24',p('24a',thecouch,(.0,-5.6,1.25),(0,.9,1.25),44,roll=0,flat=DKS))
two('25',p('25a',priors('calm','smile'),cam=cu('w',-20,-2,1.0,42,up=.10,side=.05,roll=-3),flat=DKS),p('25b',priors(),cam=cu('s',22,-2,.85,42,up=.10,side=-.05,roll=3),flat=DKS),y=.5,inside=1)
full('26',p('26a',sitting,(0,-5.2,1.2),(0,0,.98),54,roll=0,flat=dict(ShTile=.80,ShBoard=.80)))
two('27',p('27a',bargain,(0.1, -4.6, 1.7),(0.05, 0.9, 1.12),36,roll=-2,**ST),p('27b',uglier('squint','talk'),(-.15,-2.6,1.45),(0.15, 0, 1.56),38,roll=3,**ST),y=.55,inside=1)
# ------------------------------------------------------------------ the till
two('28',p('28a',tillscene('talk'),(.75,-3.4,1.65),(0.72, 0.1, 1.35),33,roll=-3,**ST),p('28b',tillscene(sR=GIVE,cardin='s'),(.55,-1.55,1.50),(0.42, 0, 1.56),36,roll=3,**ST),y=.55,inside=1)
three('29',p('29a',tillscene('talk',kR=W((1.45,-.12,1.12),(-1,0,0),(0,1,0),44),cardin='k'),cam=cu('k',24,-2,1.05,40,up=-.02,side=-.12,roll=-3),**ST),p('29b',tillscene('calm','stern'),cam=cu('s',-24,-2,.80,42,up=.05,roll=3),**ST),p('29c',tillscene('talk','calm',kl=(.1,-.1,1.5)),cam=cu('k',-10,2,.80,42,up=.04,side=.04,roll=3),**ST),y=(.34,.66),inside=1)
two('30',p('30a',accused,cam=cu('s',-12,-4,1.25,40,up=-.05,side=-.08,roll=-4),**ST),p('30b',accused,cam=cu('s',-4,-3,.50,42,up=.10,roll=5),**ST),y=.56,inside=1)
full('31',p('31a',cardbang(),(.90,-3.3,1.25),(.86,0,1.36),42,roll=-6,**ST))
three('32',p('32a',cardhalf,(-.1,-2.1,1.45),(-.18,0,1.38),38,roll=-3),p('32b',noodlecard,cam=cu('k',18,-2,1.15,38,up=-.10,side=-.10,roll=3),**ST),p('32c',onlycard,(0,-2.2,1.5),(0, 0, 1.6),40,roll=-3,**ST),y=(.33,.66),inside=1)
full('33',p('33a',backsign,(.1,-3.9,1.45),(.15,.6,1.36),35,roll=2,**ST))
two('34',p('34a',longwalk,(2.9, 1.6, 1.75),(0.15, 7.6, 1.35),36,roll=3,**ST),p('34b',freelamp,(-.05,-2.7,1.35),(-0.08, 0.3, 1.45),36,roll=-3,**ST),y=.52,inside=1)
two('35',p('35a',lowerbox,(-.15,-2.2,1.75),(.95,1.2,.95),33,roll=-3,**WH),p('35b',thatsten,(-0.55, -2.5, 1.65),(-0.85, 0.8, 1.1),32,roll=3,**BED),y=.5,inside=1)
full('36',p('36a',goodbye,(.2,-5.6,1.05),(0,0,1.25),40,roll=-1,flat=dict(ShTile=.62,ShBoard=.62,PkPaper=.46)))
# ------------------------------------------------------------------ that night
two('37',p('37a',chiefasks,(.15,-3.1,1.45),(-0.05, 0.1, 1.22),31,roll=-3,**NI),p('37b',hopout,(.15,-3.4,1.45),(0.35, 1.0, 1.3),32,roll=3,**NI),y=.52,inside=1)
two('38',p('38a',evidence,(.05,-2.7,1.05),(-0.3, -0.4, 0.9),40,roll=-3,**NI),p('38b',goodrug,(-.95,-2.4,1.35),(-.35,-.5,.60),38,roll=3,**NI),y=.5,inside=1)
full('39',p('39a',lastpage,(-0.25, -5.2, 1.45),(-0.22, 0.3, 1.05),43,roll=0,**NI))
full('00',p('0a',cover,(-.42,-3.05,1.28),(-.22,.2,1.34),48,roll=-4))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
