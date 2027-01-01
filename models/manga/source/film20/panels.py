"""BANK RUN, chapter 20: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face, or pt() round a place. The page tools are chapter 18's.
In the bank they are on the left and Brenda is on the right. The bank runs to the right."""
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
IN=dict(flat=dict(TnWall=.20,HsPapA=.20,Strap=0.,StrapInk=1.))      # the bank: a pale chequered floor
OUT=dict(flat=dict(TnWall=.24,HsGrass=.20,HsPath=.0,Strap=0.,StrapInk=1.))
R_=14      # how far the floor leans while it runs
def overgun(bpy,R): w,h=V(R.S.PT['win']),V(R.S.PT['hit']); put(R,w+V((-1.5,-3.1,.65)),w.lerp(h,.34)+V((0,-.3,0)),22,-8)
# ------------------------------------------------------------------ what the card had to say
full('01',p('1a',outside20,(-2.0,-13.2,1.3),(.35,6,6.2),35,roll=-2,**OUT))
two('02',p('2a',inline,(-1.7,-4.9,1.75),(-1.6,.2,1.5),27,roll=-2,**IN),p('2b',backline('squint','talk'),(-.02,-2.6,1.5),(0,0,1.55),42,roll=3,**IN),y=.52,inside=1)
three('03',p('3a',teller('talk',sat=0,wat=0),cam=cu('b',-28,0,1.1,42,up=.06,side=-.14,roll=-3),**IN),p('3b',noodles,(.8,-2.35,1.75),(1.0,.1,1.56),35,roll=3,**IN),p('3c',teller('calm','sad',wat=0),cam=cu('s',-30,-2,1.05,40,up=.06,side=-.16,roll=-3),**IN),y=(.31,.66),inside=1)
two('04',p('4a',teller('calm','calm','talk'),(1.0,-2.5,1.55),(.45,.3,1.50),42,roll=-3,**IN),p('4b',teller('talk2'),cam=cu('b',22,-2,.80,42,up=.05,side=.06,roll=3),**IN),y=.5,inside=1)
full('05',p('5a',four00,(-.2,-6.4,1.5),(.05,.2,1.86),42,roll=0,flat=dict(PkPaper=.0,Strap=0.,StrapInk=1.)))
two('06',p('6a',pair('wide','talk'),(0,-2.5,1.5),(0,0,1.55),44,roll=-3,**IN),p('6b',lunch,cam=cu('s',-34,-3,1.0,40,up=-.02,side=.12,roll=3),**IN),y=.5,inside=1)
two('07',p('7a',teller('talk','calm','calm'),(-.6,-3.7,1.45),(-.2,1.2,2.05),27,roll=-2,**IN),p('7b',pair('calm','happy'),(0,-2.3,1.5),(0,0,1.56),44,roll=3,**IN),y=.56,inside=1)
# ------------------------------------------------------------------ the crash
three('08',p('8a',boardonly('$6.00'),(-.5,-5.6,.6),(0,0,1.10),36,roll=-4,**IN),p('8b',lookup,(0,-4.2,2.5),(0,0,1.62),40,roll=3,**IN),p('8c',boardonly('$1.00'),(.4,-4.8,.5),(0,0,1.10),34,roll=4,**IN),y=(.31,.68),inside=1)
full('09',p('9a',zero,(-3.2,-5.6,1.15),(-3.2,2.2,2.65),31,roll=-3,**IN))
two('10',p('10a',pair('wide','half',wl=(.3,-2.6,1.6),sl=(-3,4,4.5),price='$0.00',down=1,wk=dict(face='talk')) if 0 else pair('wide','talk2',price='$0.00',down=1),(0,-2.4,1.5),(0,0,1.56),44,roll=-3,**IN),p('10b',breathe,(0,-3.6,1.5),(0,0,1.50),38,roll=3,**IN),y=.5,inside=1)
full('11',p('11a',below,(.25,-9.4,-.3),(0,0,1.15),50,roll=-5,**IN))
two('12',p('12a',teller('calm','talk','wide',price='-$10.00',down=1),cam=cu('s',-30,-2,.95,42,up=.08,side=-.06,roll=-3),**IN),p('12b',teller('talk',price='-$10.00',down=1),cam=cu('b',14,0,.85,42,up=.05,side=-.05,roll=3),**IN),y=.5,inside=1)
three('13',p('13a',teller('talk','calm','calm',price='-$10.00',down=1,bR=W((CX+.30,-.02,CT+.07),(-1,0,-.5),(0,0,-1),48)),(.9,-2.9,1.6),(1.05,.2,1.50),36,roll=-2,**IN),p('13b',teller('talk2',price='-$10.00',down=1),cam=cu('b',34,-2,1.0,42,up=.05,side=-.2,roll=3),**IN),p('13c',teller('talk','wide','half',price='-$10.00',down=1,bl=(.2,-.1,1.6)),cam=cu('b',-6,2,.66,42,up=.06,side=-.13,roll=-4),**IN),y=(.35,.67),inside=1)
two('14',p('14a',withburger('talk'),cam=cu('s',-26,-2,1.05,40,up=.03,side=.10,roll=-3),**IN),p('14b',teller('stern','wide','calm',price='-$10.00',down=1,bl=(.3,-.05,1.55)),(1.25,-2.4,1.5),(1.25,.1,1.55),40,roll=3,**IN),y=.5,inside=1)
three('15',p('15a',withburger('sad',put=1),cam=pt('bun',(-.35,-1.25,.42),40,.12,side=.02,roll=-4),**IN),p('15b',tacoguy,(.1,-3.3,1.1),(.0,0,.98),33,roll=3,**IN),p('15c',teller('talk',price='-$10.00',down=1,bl=(-.1,-1.6,.4)),cam=cu('b',8,3,.75,42,up=.06,side=-.05,roll=-3),**IN),y=(.29,.69),inside=1)
two('16',p('16a',nanasays,(.1,-2.9,1.0),(.05,0,1.30),38,roll=-5,**IN),p('16b',rush,(.5,-4.0,1.75),(.35,.1,1.32),34,roll=5,**IN),y=.5,inside=1)
# ------------------------------------------------------------------ the bank runs
two('17',p('17a',foottwitch,cam=pt('f',(1.3,-3.4,.55),40,.55,side=.0,roll=-5),**OUT),p('17b',slide,(.25,-2.9,1.55),(.45,.05,1.42),37,roll=R_*.6,**IN),y=.48,inside=1)
full('18',p('18a',standup,(-1.6,-12.5,.6),(.1,7,7.2),32,roll=3,**OUT))
full('19',p('19a',runs,(12.,-15.5,.6),(.4,-2.4,6.2),29,roll=-6,**OUT))
full('20',p('20a',chase,(.3,-9.6,.75),(.05,-1,2.15),43,roll=4,**OUT))
two('21',p('21a',slant,(-.45,-4.3,1.7),(-.15,.1,1.5),27,roll=R_,**IN),p('21b',nextone,cam=cu('b',20,0,1.0,42,up=.03,side=.08,roll=R_),**IN),y=.54,inside=1)
two('22',p('22a',window('talk','calm'),(.3,-3.3,1.55),(0,0,1.88),47,roll=-9,**OUT),p('22b',window('stern','talk2',sl=(-.3,-.7,1.5)),(-.2,-2.1,1.6),(0,.4,1.82),40,roll=8,**OUT),y=.5,inside=1)
two('23',p('23a',window('stern','half',sl=(-.9,-5,-1.2),sk=dict(aim=(-1.0,-4.6,-1.0))),(-.55,-2.5,1.35),(.1,.2,1.80),42,roll=-8,**OUT),p('23b',runs,(8.5,-12.5,.5),(1.0,-4.0,2.5),36,roll=6,**OUT),y=.5,inside=1)
full('24',p('24a',leanout,(0,0,0),(0,1,0),27,cam=overgun,**OUT))
three('25',p('25a',legonly,(-.4,-7.6,1.3),(-.05,0,1.85),36,roll=-3,**OUT),p('25b',limps,(5.5,-16.5,1.2),(.6,.5,4.5),32,roll=5,**OUT),p('25c',window('calm','talk',sl=(-.3,-.7,1.5)),(.1,-2.3,1.6),(0,.4,1.80),38,roll=-4,**OUT),y=(.31,.69),inside=1)
two('26',p('26a',slower,(3.5,-16.5,1.5),(1.4,2,3.9),31,roll=-3,**OUT),p('26b',satdown,(-7.5,-8.5,.7),(-.6,8,3.2),29,roll=4,**OUT),y=.5,inside=1)
full('27',p('27a',satdown,(.6,-12.5,1.0),(.1,9,5.3),33,roll=0,**OUT))
two('28',p('28a',arrive,(.3,-8.6,1.5),(0,0,1.75),33,roll=-3,**OUT),p('28b',vaultopen,(1.6,-2.4,1.6),(3.3,4,1.9),30,roll=4,**IN),y=.52,inside=1)
full('29',p('29a',avalanche,(-.4,-10.5,1.9),(-.6,7,3.5),30,roll=-3,**OUT))
two('30',p('30a',heaplook,(0,-5.2,1.55),(0,-.3,1.02),36,roll=0,**OUT),p('30b',nobody,(0,-5.2,1.55),(0,-.3,1.02),36,roll=0,**OUT),y=.5,d=0,inside=1)
# ------------------------------------------------------------------ the bill
two('31',p('31a',stamping,cam=pt('st',(-.55,-1.7,.80),38,.24,side=.14,roll=-4),**IN),p('31b',holdslip('sad'),(.1,-2.2,1.55),(0,0,1.50),42,roll=3,**IN),y=.46,inside=1)
two('32',p('32a',teller('talk','sad','calm',price='-$10.00',down=1),(.9,-2.6,1.55),(.95,.1,1.56),38,roll=-3,**IN),p('32b',teller('talk2',price='-$10.00',down=1),cam=cu('b',-22,-1,.85,42,up=.05,side=.06,roll=3),**IN),y=.5,inside=1)
two('33',p('33a',teller('calm','talk',wat=0,price='-$10.00',down=1),cam=cu('s',-18,-2,.85,42,up=.08,side=-.06,roll=-3),**IN),p('33b',teller('talk',price='-$10.00',down=1,bl=(.2,-.1,1.6)),cam=cu('b',4,1,.66,42,up=.06,side=-.05,roll=4),**IN),y=.5,inside=1)
two('34',p('34a',walking('calm','talk'),(.1,-3.5,1.35),(0,0,1.30),40,roll=-2,**OUT),p('34b',walking('squint','calm',sl=(-.9,-3,1.5)),cam=cu('s',-16,-2,.85,42,up=.06,side=-.05,roll=3),**OUT),y=.54,inside=1)
full('35',p('35a',lastpage20,(.2,-7.2,1.75),(-.2,4,2.05),36,roll=0,**OUT))
full('00',p('0a',cover,(.1,-7.4,.85),(.05,0,2.15),33,roll=-4))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
