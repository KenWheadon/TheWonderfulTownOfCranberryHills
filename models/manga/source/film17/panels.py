"""SHELF LIFE, chapter 17: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
In the shop Shrimp Detective is on the left, the goods and the staff are on the right. In the parking lot he is on the left and Daniel is on the right."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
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
def page(name,*rows,bg='white',edge=''):
    """rows of (y of the lower edge at the left, the same at the right, [panel ids], [(x at the top, x at the bottom) of each upright gutter]). Shares of the safe area. edge: sides (l t r b) that run off the paper"""
    x0,x1=FULL[0] if 'l' in edge else 0,FULL[2] if 'r' in edge else 1; o=[]; tl=tr=FULL[1] if 't' in edge else 0
    for n,(bl,br,ids,cuts) in enumerate(rows):
        if n==len(rows)-1 and 'b' in edge: bl=br=FULL[3]
        U=lambda x:(x,tl+(tr-tl)*x); B=lambda x:(x,bl+(br-bl)*x); C=[(x0,x0),*cuts,(x1,x1)]
        for i,id in enumerate(ids): (a,b),(c,d)=C[i],C[i+1]; o.append((id,inset([(MG+x*W_,MG+y*H_) for x,y in(U(a),U(c),B(d),B(b))])))
        tl,tr=bl,br
    PAGES.append(dict(name=name,rows=o,bg=bg,bleed='b' in edge))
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

from scenes import A_,B_,Z2,CX,YL,OUT,DP,HP
LK=dict(look=(.1,1.25,1.3))
KA=(.10,1.18,1.33); EA=(.72,1.18,1.22); SA=(.72,1.18,1.36)      # where the bullets go in
AT=dict(at=(-1.0,.30),yaw=72)
# ------------------------------------------------------------------ cover, and home
full('00',p('0a',cover,(.10,-4.1,1.5),(-.28,-.4,1.20),70,ground='black',halo=10,roll=-3))
two('01',p('1a',home(h=dict(face='calm',L=STOP and H((.20,.40,.05),(-.2,.9,.4),(-.7,.1,.6),36)),w=dict(face='talk',R=H((.10,.42,.02),(-.2,.7,.7),(-.5,.2,.5),30)),extra=listin('w')),(-.75,-1.75,.62),(.62,1.0,1.30),26,roll=-4),p('1b',home(h=dict(look=(.5,.15,1.25),face='half',R=H((.17,.44,-.10),(-.1,.5,1),(-.8,.2,0),30)),extra=listin('h',turn=180,off=(0,-.10,.10))),cam=cu('h',18,3,1.0,42,up=-.02,roll=4)),y=.58)
three('02',p('2a',paperlist,(0,-2.4,1.18),(0,0,1.18),38,ground='black',halo=0,roll=-4,fgx=('list',)),p('2b',home(w=dict(face='talk',R=H((.14,.38,.16),(-.1,.5,1),(-1,0,0),50,point=1))),cam=cu('w',20,-2,.95,40,up=.02,roll=4)),p('2c',home(h=dict(face='talk'),w=dict(face='bored')),(2.02,.02,1.78),(.42,.84,1.62),30,roll=4),y=(.42,.70))
# ------------------------------------------------------------------ the market
full('03',p('3a',out(h=dict(at=(-1.9,7.0),yaw=172,look=(0,14,4.5),tail=False),n=14,front=1),(-2.75,3.6,.95),(-.3,14,3.35),30,roll=-3))
TD=dict(at=(CX+.0,-3.35),yaw=-75,look=(CX-1.5,-3.6,1.6)); HD=dict(at=(CX-1.45,-3.6),yaw=80,look=(CX,-3.3,1.6))
three('04',p('4a',out(h=HD,t=dict(TD,face='bored',R=H((.22,.34,.0),(.1,1,.2),(0,0,-1),20)),front=0),(CX-1.2,-7.8,1.45),(CX-.62,-2.4,1.62),36,roll=-3),p('4b',out(t=dict(TD,face='boredtalk',look=(CX-2.2,-4.6,1.6))),cam=cu('t',24,-3,.95,40,up=.03,roll=4)),p('4c',out(h=HD,t=dict(TD,face='bored'),front=0),(CX-.9,-5.7,1.55),(CX-.75,-2.9,1.55),40,roll=-3),y=(.44,.70))
def cartin(s): pass
@env(**SHOP)
def rolling(s):
    SH.floor(); SH.shelves(-7,7,4,y=1.5); SH.shelves(-7,7,9,y=-3.6,face=1); SH.hang(('3','KETCHUP'),(1.6,.3,2.85)); push(s,'h','shrimp',(-.9,-.25),82,look=(5,-.5,1.5),face='stern',clip='37_01',t0=.62)
@env(**SHOP)
def longaisle(s):
    SH.floor(); [SH.shelves(-7,7,4+i,y=y,face=f) for i,(y,f) in enumerate(((1.7,-1),(-1.7,1)))]; [SH.hang(q,(x,0,2.9)) for q,x in ((('3','KETCHUP'),-2.),)] if 0 else None
    push(s,'h','shrimp',(-3.2,0),90,look=(6,0,1.5),face='stern')
two('05',p('5a',rolling,(-.1,-3.1,1.25),(-.05,.4,1.22),30,roll=-4),p('5b',longaisle,(1.4,.0,.55),(-3.2,0,1.18),30,roll=5),y=.56)
# ------------------------------------------------------------------ ketchup
two('06',p('6a',aisle(h=None,both=0,sign=0),(.02,-.05,1.36),(.06,1.2,1.22),34,roll=-3),p('6b',aisle(h=dict(AT,**LK)),cam=cu('h',30,-4,1.0,42,up=.0,roll=4)),y=.56)
three('07',p('7a',aisle(h=None,both=0,sign=0),(.90,-.22,1.36),(.76,1.2,1.16),34,roll=3),p('7b',aisle(h=dict(at=(-.35,.42),yaw=120,look=(.72,1.2,1.2),face='slit',lean=(12,0))),(1.35,.55,1.45),(-.25,.55,1.50),38,roll=-4),p('7c',aisle(h=None,both=0,sign=0),(.42,-.02,1.10),(.42,1.2,1.07),34,roll=-2),y=(.38,.66))
two('08',p('8a',aisle(h=dict(at=(-.42,.60),yaw=118,look=KA,face='slit',lean=(24,0))),(1.18,.55,1.40),(-.12,.94,1.42),42,roll=-4),p('8b',aisle(h=None,both=0,sign=0),(-.10,.62,1.24),(.12,1.2,1.33),38,roll=5),y=.60)
three('09',p('9a',aisle(h=dict(AT,look=KA,aim=KA,face='stern',tail=False),both=1),(.46,1.50,1.36),(-.62,.52,1.42),23,roll=5),p('9b',aisle(h=None,shot='a',both=0,sign=0,extra=halfthing(lambda:SH.ketchup(A_,.66),Z2+.085,(.10,1.18,1.25),n=130,rad=.0045,fly=26,fl=(.05,.20),fringe=14,step=.012)),(.0,.42,1.37),(.17,1.2,1.29),36,roll=-4),p('9c',aisle(h=None,shot='a',both=0,extra=lambda s:SH.pop(KA,(.5,-.9,.3),70)),(-.10,-.55,1.05),(.25,1.2,1.02),27,roll=4),y=(.36,.62))
W1=dict(at=(-1.05,-.05),yaw=-78,look=(-6,-.3,1.6),clip='37_01',t0=.62)
three('10',p('10a',aisle(shot='a',h=dict(AT,look=(1.7,.2,1.6),gun=1),t=dict(face='boredtalk',R=STOP)),(.35,-3.0,1.50),(.35,.6,1.42),31,roll=-3),p('10b',aisle(shot='a',h=dict(AT,yaw=85,look=(1.7,.2,1.6),face='calm',gun=1)),cam=cu('h',-24,-2,.9,42,up=.03,roll=4)),p('10c',aisle(shot='a',h=W1,t=dict(face='bored',at=(1.45,.15)),n=dict(at=(2.65,-.45))),(.85,-3.7,1.35),(.85,.4,1.22),25,roll=-2),y=(.40,.64))
# ------------------------------------------------------------------ eggs
two('11',p('11a',aisle('eggs',h=None,both=0,sign=0),(.0,.10,1.38),(.08,1.2,1.13),36,roll=-3),p('11b',aisle('eggs',h=None,both=0,sign=0),(1.42,.36,1.46),(.66,1.2,1.13),30,roll=6),y=.5)
three('12',p('12a',aisle('eggs',h=dict(at=(-.62,.34),yaw=95,look=(.7,1.2,1.15),face='talk')),(.25,-1.9,1.5),(.05,1.,1.32),32,roll=-3),p('12b',aisle('eggs',h=dict(AT,look=(.7,1.2,1.2),face='slit')),cam=cu('h',22,-2,.62,46,up=.08,roll=4)),p('12c',aisle('eggs',h=dict(AT,look=EA,aim=EA,face='stern',tail=False)),(.42,.98,1.22),(-.75,.42,1.44),24,roll=-6),y=(.36,.62))
two('13',p('13a',aisle('eggs',h=None,shot='b',both=0,sign=0,extra=halfthing(lambda:SH.eggs((B_[0]-.02,B_[1]-.10,B_[2]+.15),18,1.0),Z2+.200,(.62,1.06,1.27),n=150,rad=.0048,fly=34,fl=(.06,.26),fringe=20,step=.012)),(.42,.02,1.48),(.60,1.2,1.13),31,roll=5),p('13b',aisle('eggs',shot='b',h=W1,t=dict(face='boredtalk',at=(1.65,.15)),n=dict(at=(2.75,-.55),load=.4)),(.85,-3.7,1.35),(.85,.4,1.22),25,roll=-2),y=.52)
# ------------------------------------------------------------------ buy one, get one free
full('14',p('14a',beans(h=dict(yaw=95,look=(.55,.4,2.7)),t=dict(face='bored')),(.38,-4.9,.50),(.42,.4,1.92),34,roll=-3))
three('15',p('15a',beans(h=dict(look=(2.1,-.2,1.6),face='talk')),cam=cu('h',-26,-2,.9,40,up=.04,roll=-3)),p('15b',beans(t=dict(face='boredtalk')),cam=cu('t',22,-2,.95,40,up=.04,roll=4)),p('15c',beans(h=dict(yaw=85,look=(.5,.3,1.1),face='slit',lean=(10,0))),(-.35,-2.4,1.35),(-.35,.3,1.25),36,roll=-3),y=(.32,.62))
PA=(.05,.05,1.05)
two('16',p('16a',beans(h=dict(yaw=80,look=PA,aim=PA,face='stern')),(-.35,-2.5,1.30),(-.30,0,1.36),34,roll=-5),p('16b',beans(h=dict(yaw=80,look=PA,aim=PA,face='stern'),extra=many(fly(PA,.6,.3),pt(hit=PA))),(-2.35,-1.5,1.75),(.15,.2,1.10),30,roll=6),y=.5)
full('17',p('17a',beans(whole=0,h=dict(at=(-1.55,-.55),yaw=60,look=(.6,.3,1.9),face='wide',gun=1),t=dict(at=(2.25,-.45),face='shock',look=(.5,.3,1.9),**UP),extra=wave),(.35,-4.9,.55),(.40,.3,1.86),34,roll=-4))
# ------------------------------------------------------------------ aisle nine
two('18',p('18a',aisle('spag',h=None,both=0,sign=0),(.52,-.20,1.36),(.42,1.2,1.20),30,roll=-3),p('18b',aisle('spag',h=dict(AT,look=(.7,1.2,1.2),face='slit')),cam=cu('h',26,-3,.80,42,up=.05,roll=4)),y=.54)
three('19',p('19a',aisle('spag',h=dict(AT,look=SA,aim=SA,face='stern'),extra=fly(SA,.7)),(-1.62,-1.10,1.92),(-.02,1.0,1.36),30,roll=5),p('19b',aisle('spag',shot='b',h=dict(AT,yaw=80,look=(1.7,.2,1.6),gun=1),t=dict(face='boredtalk',look=(.8,1.,.9))),(.45,-2.4,1.45),(.45,.6,1.36),30,roll=3),p('19c',aisle('spag',shot='b',h=dict(AT,yaw=85,look=(1.7,.2,1.6),face='talk',gun=1)),cam=cu('h',-22,-2,.85,42,up=.04,roll=-4)),y=(.38,.70))
GD=dict(at=(1.05,.05),yaw=-78,look=(-1.,.3,1.6))
three('20',p('20a',aisle('spag',shot='ab',h=None,t=dict(at=(1.5,.2),face='boredtalk',R=H((.05,.22,.27),(-.6,.2,.9),(-.3,-.9,0),50))),cam=cu('t',26,-2,.98,40,up=.02,roll=-3)),p('20b',aisle('spag',shot='ab',h=dict(AT,yaw=85,look=(1.,.1,1.6),gun=1),g=dict(GD,face='talk',R=STOP)),(.05,-2.7,1.45),(.05,.5,1.40),32,roll=3),p('20c',aisle('spag',shot='ab',h=dict(AT,yaw=85,look=(1.,.1,1.6),face='half',gun=1),g=dict(GD,face='wide')),(-1.45,-.45,1.62),(.7,.1,1.58),34,roll=-4),y=(.34,.68))
full('21',p('21a',escort(),(-3.55,-.45,1.25),(.2,-.20,1.08),40,hide=('aisle','wire'),roll=-4))
two('22',p('22a',till(t=dict(face='bored')),(.35,-3.8,1.45),(.40,.2,1.12),31,roll=-3),p('22b',till(n=dict(face='smile',look=(.5,-1.6,1.45))),(-.75,-1.55,1.42),(-.80,.1,1.14),38,roll=4),y=.58)
# ------------------------------------------------------------------ outside
LST=H((.16,.36,-.07),(-.2,.6,.9),(-.8,.2,0),30)
two('23',p('23a',out(h=dict(at=(0,11.6),yaw=0,look=(.0,10.6,1.0),face='sad',R=LST),extra=listin('h')),(-.5,7.0,.95),(-.05,14,1.75),40,roll=-3),p('23b',out(h=dict(at=(0,11.6),yaw=8,look=(.1,10.,1.1),face='sad',R=LST),extra=listin('h')),cam=cu('h',-14,2,.95,42,up=.0,roll=4)),y=.58)
D0=dict(at=(2.6,-7.6),yaw=150,look=(CX,-3,1.4)); DC=dict(far=.46)
three('24',p('24a',out(h=dict(look=(2.6,-7.,1.4),face='calm',yaw=15),d=D0,dcart=DC,n=13,row2=0),(-1.9,13.0,1.9),(3.75,-5.5,1.05),66,roll=-3),p('24b',out(d=dict(D0,look=(CX,-3,1.6),face='think'),dcart=DC,n=13),cam=cu('d',-24,-2,.95,40,up=.03,roll=4)),p('24c',out(d=dict(D0,look=(1.0,-9.6,1.2),face='think'),dcart=DC,n=13,extra=lambda s:LO.car((.6,-9.6),90,0)),(3.0,-12.2,1.6),(3.0,-4,1.12),34,roll=-3),y=(.40,.66))
full('25',p('25a',out(d=dict(at=(CX-.4,-7.0),yaw=176,look=(CX,3,1.5),face='smile',clip='37_01',t0=.62),dcart=DC,n=13,row2=0,extra=lambda s:LO.car((CX-.9,-11.2),180,0)),(CX-3.6,-16.5,7.6),(CX-.5,-5.2,0),44,roll=-3))
HC=dict(at=(CX,YL-.50),yaw=180,look=(CX,2,1.3))
three('26',p('26a',out(d=dict(HC,face='smile',lean=(8,0)),dcart=DC,n=13),(CX-3.4,-3.9,1.35),(CX-.1,-2.0,1.02),32,roll=-4),p('26b',out(d=dict(at=(CX,-3.7),face='proud',**DREAMY)),cam=cu('d',22,-3,.95,42,up=.0,roll=4)),p('26c',out(h=dict(face='smile',yaw=15)),cam=cu('h',-20,-2,.95,42,up=.02,roll=-3)),y=(.40,.70))
# ------------------------------------------------------------------ the wind
LV=lambda s:leaves((CX-.2,-2.2,1.2),n=34,k=2.4)(s)
three('27',p('27a',out(d=dict(at=(CX,-3.9),face='proud',**DREAMY),extra=LV),(CX-5.2,-3.6,1.5),(CX,-2.2,1.35),32,roll=-4),p('27b',out(o=OUT,extra=leaves((CX-.3,-2.4,.5),n=16,sp=(.5,1.2,.4),k=1.6)),(CX-2.3,-3.15,.50),(CX,-2.25,.62),36,roll=5),p('27c',out(h=dict(face='slit',yaw=15)),cam=cu('h',0,0,.40,50,up=.10,roll=-4)),y=(.40,.74))
full('28',p('28a',out(h=dict(face='stern',yaw=20,look=(1.2,2,1.5),lean=(8,0))),cam=cu('h',-6,-10,.62,46,up=.09,roll=-6),ground='red',halo=0))
three('29',p('29a',out(o=OUT,extra=pt(m0=(CX,YL,1.10),m1=(CX,YL-OUT,1.10)),d=dict(at=(CX,-3.9),face='proud',**DREAMY)),(CX-1.60,-2.80,.62),(CX,-2.80,1.14),23,roll=-3),p('29b',out(h=dict(at=(-.55,11.7),yaw=50,look=(3,0,1.4),face='slit'),g=dict(at=(.62,12.0),yaw=-50,look=(-.5,11.7,1.6),face='talk',R=PALMUP)),(.15,9.0,1.50),(.05,12.2,1.50),36,roll=3),p('29c',out(h=dict(yaw=25,look=(CX,-4,1.4),face='stern',R=GUNUP,gun=1)),cam=cu('h',-20,-4,1.0,40,up=.02,roll=-4)),y=(.36,.68))
DT=(CX-.55,-4.3,1.28)
full('30',p('30a',out(o=OUT,row2=0,cars=0,h=dict(at=(CX-1.9,5.2),yaw=12,look=DT,aim=DT,face='stern',tail=False),d=dict(at=DT[:2],face='proud',**DREAMY),extra=pt(tgt=DT)),(CX-3.3,7.1,1.62),(CX+1.7,-3.9,1.30),44,hide=('bollard',),roll=-6))
full('31',p('31a',out(o=OUT,d=dict(at=(CX,-3.9),face='proud',**UP),extra=turn('d',1.16,(CX-.1,-3.75,1.20),(-.2,-1,.2),n=560,fly=150)),(CX-2.1,-1.35,1.40),(CX,-3.9,1.10),40,roll=-5))
two('32',p('32a',out(o=OUT,extra=dheap),(CX-3.3,-4.6,1.35),(CX,-3.1,.72),32,roll=-3),p('32b',out(h=dict(at=(-1.3,9.6),yaw=-62,look=(-6,7,1.6),clip='37_01',t0=.62),doors=0),(-1.2,5.0,1.05),(-.9,14,1.75),34,roll=4),y=.54)
# ------------------------------------------------------------------ there is a unicorn
two('33',p('33a',out(doors=1),(.0,8.2,.75),(0,14,1.55),36,roll=-4),p('33b',out(doors=1,extra=uni(at=(0,9.6),yaw=0,pose='gallop',ph=.30,bill=1)),(-1.7,4.4,.55),(.05,9.6,1.35),31,roll=5),y=.34)
US=dict(at=(CX-2.15,-4.15),yaw=78)
two('34',p('34a',out(o=OUT,extra=many(dheap,uni(**US,neck=10,head=8,bill=1))),(CX+.2,-7.9,.35),(CX-1.0,-3.6,1.30),30,roll=-4),p('34b',out(o=OUT,extra=lambda s:(SH.heap(DP,.62,.50,680,5,5,.0105),LO.money(Tr((DP[0]-.22,DP[1]-.30,.86))@Rz(-14)@Rx(62)@Rz(16),.44))),(CX-1.9,-6.3,1.15),(CX-.05,-4.0,.62),36,roll=4),y=.60)
full('35',p('35a',out(o=OUT,extra=many(lambda s:dheap(s,bill=1),uni(at=(CX-1.62,-4.15),yaw=74,neck=-12,head=-22,bill=0),tears(.055,(.12,.40))),front=0),(CX+.10,-7.5,.34),(CX-.62,-4.0,1.12),39,roll=-4))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q['face']={'Skin_todd':0.,'Skin_nana':0.,'Skin_daniel':.34,'Skin_guard':0.}; q['fgx']=(*q.get('fgx',()),'cartpart','ketchup','eggs','spagbox','tag','list','ubill','fedora','can'); q['fgr']=('ketchup','eggs','spagbox','tag','listr')
PANELS=P
if __name__=='__main__': print(' '.join(P))
