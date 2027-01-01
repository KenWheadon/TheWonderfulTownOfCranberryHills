"""HOUSE ARREST, chapter 18: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
At home Salandra is on the left and Shrimp Detective on the right. In the parking lot they are on the left, the cart and the wind on the right."""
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
def home2(fn,**k): return lambda s:(fn(s,**k),heist(s))
FACE={}
NI=dict(flat=dict(HsPapA=.34,HsPapB=.62,HsFloor=.34,HsCeil=.46,HsPath=1.))
def row(y,d,*ids,cuts=()): return (y+d,y-d,list(ids),list(cuts))
def rows4(name,a,b,c,d,y=(.25,.5,.75),t=.02,**k): page(name,row(y[0],t,a),row(y[1],-t,b),row(y[2],t,c),(1,1,[d],[]),**k)
NB=('corralbar','csign')
# ------------------------------------------------------------------ what came before, on black
two('01',p('1a',handlist,cam=pt('list',(.10,-1.05,.10),44,.02,roll=-4)),p('1b',towercart,(1.05,-3.6,1.35),(.52,.05,1.42),36,roll=3),y=.40,**BK)
full('02',p('2a',beanfire,(.10,-4.3,.85),(-.05,.0,2.15),34,roll=-7),**BK)
two('03',p('3a',alone('sad'),cam=cu('s',-12,-2,.80,42,up=.05,roll=-3)),p('3b',waiting,cam=cu('w',-16,-2,.85,42,up=.03,side=-.06,roll=3)),y=.5)
full('04',p('4a',storefront,(-1.0,-7.2,1.0),(.25,5.6,3.75),39,roll=-3))
page('05',(.47,.41,['5a','5b','5c'],[(.35,.33),(.68,.66)]),(1,1,['5d'],[]))
p('5a',grab('milk'),cam=pt('it',(.42,-1.25,.12),44,.03,side=-.06,roll=-5)); p('5b',grab('eggs'),cam=pt('it',(-.05,-1.15,.42),40,.02,side=-.06,roll=4)); p('5c',grab('ketchup'),cam=pt('it',(.50,-1.15,-.12),44,.02,side=-.06,roll=-6)); p('5d',basketon,(1.02,-3.0,1.66),(1.16,-.1,1.40),36,roll=-4)
two('06',p('6a',till2(df='talk',open_=1),(1.05,-3.05,1.50),(1.15,.0,1.32),36,roll=-2),p('6b',till2(bill='his',goods=0),cam=pt('bills',(-.05,-.85,.16),40,.0,side=.02,roll=-4)),y=.5)
three('07',p('7a',till2(bill='both',df='talk2'),(1.10,-2.05,1.55),(1.12,.0,1.36),40,roll=3),p('7b',till2(sf='tired',df='tired'),(1.10,-2.75,1.45),(1.10,.0,1.34),34,roll=0),p('7c',till2(sf='talk',R=H((.14,.42,-.10),(-.2,1,.1),(0,0,1),4)),cam=cu('s',-26,-2,.85,42,up=.03,side=-.06,roll=4)),y=(.36,.66))
two('08',p('8a',till2(df='talk'),cam=cu('d',26,-2,1.0,40,up=.03,side=.08,roll=-4)),p('8b',till2(sf='stern'),cam=cu('s',-14,-3,.56,44,up=.08,roll=4)),y=.50)
full('09',p('9a',till2(sf='yell',R=NOGUN,extra=fistgun,df='tired',lean=(6,0)),(1.25,-2.0,1.60),(.82,-.05,1.40),36,roll=6))
two('10',p('10a',till2(sf='wide',R=NOGUN,extra=fistgun),cam=pt('fist',(.22,-.72,.10),40,.05,side=.06,roll=-3)),p('10b',carview,(.0,-6.2,1.10),(.0,-1.0,.62),46,roll=0),y=.42)
two('11',p('11a',saidit,cam=cu('w',8,-2,1.05,42,up=-.02,roll=-3)),p('11b',till2(sf='wide',sl=(.9,-4,1.45),R=H((.08,.34,-.02),(-.2,1,.3),(0,0,1),8)),cam=cu('s',-66,-2,.72,42,up=.06,roll=3)),y=.5)
three('12',p('12a',comehome,(.45,-2.5,1.5),(-.05,1.2,1.30),32,roll=-3),p('12b',homefrom('sad','talk'),cam=cu('w',-26,0,.95,42,up=.03,roll=3)),p('12c',homefrom('sad','sad',near=1),cam=cu('s',22,-3,.90,42,up=.03,roll=-4)),y=(.42,.70))
two('13',p('13a',homefrom('sad',dict(blink=.12,aa=.25),near=1,gap=.40),(1.22,-.92,1.66),(-.14,-.22,1.46),46,roll=-3),p('13b',homefrom(dict(blink=.18,aa=.22),'calm',near=1,gap=.40),(-1.08,-1.38,1.62),(.27,-.25,1.46),42,roll=3),y=.5,inside=1)
page('14',(.36,.30,['14d'],[]),(.68,.72,['14a','14b'],[(.52,.47)]),(1,1,['14c'],[]),inside=1)
p('14d',morning,(-.30,-2.5,1.05),(.0,-.2,1.50),36,roll=-5); p('14a',dishes,cam=cu('s',-32,-3,1.25,42,up=-.02,roll=-4)); p('14b',ironing,(-.75,-2.45,1.65),(-.25,-.2,1.18),46,roll=3); p('14c',dusting,(-.70,-.85,1.55),(-.62,1.6,1.28),36,roll=-3)
three('15',p('15a',dinner,(1.30,-3.3,1.85),(1.38,-.55,1.13),32,roll=-2),p('15b',home(heist2,table=0),(-2.65,-.35,1.55),(-2.65,4.6,1.30),66,roll=2),p('15c',home2(dinner,win=1,wf='yell'),(-1.35,-3.15,1.45),(-1.5,0,1.25),30,roll=-2),y=(.36,.69),inside=1)
three('16',p('16a',visit2(),(.25,-2.6,1.45),(.30,1.2,1.30),30,roll=-3),p('16b',visit2('sad'),cam=cu('c',-22,0,1.0,40,up=.0,roll=3)),p('16c',visit2('calm'),cam=cu('s',20,0,1.0,36,up=.07,side=-.05,roll=-3)),y=(.40,.70),inside=1)
three('17',p('17a',visit2('calm',wf='talk'),cam=cu('w',-26,0,.95,42,up=.03,roll=-3)),p('17b',visit2('talk'),cam=cu('c',-10,3,.85,42,up=.02,roll=4)),p('17c',cword,(-.75,-1.05,1.42),(-1.00,1.6,1.33),33,roll=-3),y=(.30,.56))
page('18',(.30,.25,['18d'],[]),(.61,.65,['18a'],[]),(1,1,['18b','18c'],[(.51,.47)]),inside=1)
p('18d',climbing,cam=cu('q',-6,-4,.74,40,up=.05,roll=-5)); p('18a',climbing2,(-1.35,-1.25,1.60),(-2.50,2.1,1.24),42,roll=-3,flat=dict(HsWood=.46)); p('18b',supper('yell','calm','in',sat=0,wL=H((.30,.20,.30),(.4,.2,1),(0,1,0),4)),cam=cu('w',-30,-2,.84,40,up=.13,roll=4)); p('18c',supper('wide',dict(blink=.2,aa=.3,smile=.3),'in'),cam=cu('s',22,-3,.90,42,up=.13,roll=-3))
full('19',p('19a',supper('half','happy','sit',sat=1,sR=TRAY,sl=(-.4,.4,1.4)),(-.80,-3.6,1.95),(-1.12,.0,1.16),50,roll=-3))
full('20',p('20a',crowd,(.02,-3.72,1.50),(.02,0,1.42),33,roll=-2))
two('21',p('21b',enough('yell',wl=(.9,-.3,1.5),wyaw=60),(.22,-3.1,1.50),(.18,-.2,1.46),34,roll=3),p('21c',todishes,(.52,-2.45,1.55),(.55,.8,1.26),32,roll=-3),y=.55,inside=1)
full('22',p('22a',kidnap2,(-.30,-3.55,1.15),(-.22,0,1.16),54,roll=-5))
two('23',p('23a',onemore('talk','calm'),cam=cu('c',-20,2,1.0,40,up=.0,roll=3)),p('23b',justavisit,(-.55,-1.75,1.50),(.58,.05,1.30),36,roll=-3),y=.42,inside=1)
two('24',p('24a',friend('happy',dict(blink=.75,aa=.55,smile=.3),dict(blink=.8,aa=.6,smile=.8),sR=H((.20,.50,.22),(0,.8,.7),(0,-1,0),10)),(-.05,-2.75,1.62),(0,0,1.16),33,roll=-3),p('24b',friend('smile','half','talk',cl=(-.9,-.5,1.5)),cam=cu('w',-22,-1,1.10,40,up=.05,side=.10,roll=4)),y=.55)
two('25',p('25b',friend('smile','smile','smile',cl=(.9,-.5,1.5)),cam=cu('s',26,-1,1.05,40,up=.05,side=-.08,roll=3)),p('25c',friend('half','half','talk',cl=(-.9,-.5,1.5)),cam=cu('w',-26,-2,.72,42,up=.06,roll=-3)),y=.5)
three('26',p('26a',home(gone=3,night=1),(1.05,.55,1.50),(1.42,2.15,1.66),30,roll=4,**NI),p('26b',facing('calm','talk',sl=(-.3,-1.6,.95)),cam=cu('s',30,0,.85,42,up=.04,roll=-3),**NI),p('26c',facing('sad','sad',lean=12,gap=.50),(.0,-2.05,1.26),(.0,-.5,1.20),38,roll=3,**NI),y=(.30,.60))
three('27',p('27a',facing('talk','calm',lean=8),(.95,-1.75,1.36),(-.30,-.5,1.22),36,roll=-4,**NI),p('27b',facing('stern'),cam=cu('w',-24,-2,.80,42,up=.05,roll=3),**NI),p('27c',cops(),(.15,-4.9,.95),(.15,0,1.22),36,roll=-4),y=(.32,.58))
two('28',p('28a',cops('guard'),(1.3,-2.2,1.45),(1.35,4.6,1.95),39,roll=-3),p('28b',facing('talk','calm',lean=12,gap=.50),(.42,-1.55,1.30),(-.12,-.5,1.24),38,roll=4,**NI),y=.46)
full('29',p('29a',evening(sf=dict(blink=.22,aa=.25),sl=(-.4,-6,1.35)),cam=cu('s',-14,-2,.88,44,up=.05,roll=4),**NI))
two('30',p('30a',facing('calm','sad',lean=10),(.90,-1.75,1.32),(-.26,-.5,1.22),36,roll=-4,**NI),p('30b',facing('sly',lean=10),cam=cu('w',-14,-3,.62,44,up=.07,roll=4),**NI),y=.52)
full('31',p('31a',evening(sf='shock',sl=(-.2,-4,1.4)),cam=cu('s',-4,-4,.50,40,up=.10,roll=-6),ground='red',halo=0))
full('32',p('32a',offer,cam=cu('w',-4,3,1.30,52,up=-.12,roll=-3),**NI))
two('33',p('33a',flumphat,cam=cu('s',-8,-6,1.0,42,up=.10,roll=-3),**NI),p('33b',jargrab,cam=pt('jar',(-.05,-1.0,.13),42,.0,side=.05,roll=4),**{**NI,'flat':{**NI['flat'],'GripWood':.92,'HsPapA':.72,'HsPapB':.95}}),y=.46)
two('34',p('34a',outofjar,cam=pt('cg',(.15,-1.05,.10),36,-.10,side=.16,roll=4),**NI),p('34b',attable,(-.25,-3.0,1.62),(.32,-.2,1.25),50,roll=3,**NI),y=.52)
full('35',p('35a',lotscene(x=2.35,y=-6.2,gap=.95,yaw=(118,116),sl=(6.5,-5.7,1.6),wl=(6.5,-5.7,1.6),tail=False),(9.2,-20.3,2.2),(.95,5.6,4.6),71,roll=2))
three('36',p('36a',ask(),(5.75,-9.6,1.30),(5.65,-5.8,1.36),36,roll=-3),p('36b',ask('calm'),cam=pt('u',(.25,-2.1,.0),44,.10,side=-.10,roll=3)),p('36c',ask('half'),cam=cu('s',-24,-2,.90,42,up=.03,roll=-3)),y=(.40,.70))
three('37',p('37a',onecart(squat('squint',look=(5.6,-2.45,.05))),(7.3,-4.1,.75),(5.45,-2.75,.62),34,roll=-3),p('37b',onecart(squat('talk',look=(5.5,-2.2,.95))),cam=cu('s',38,2,.95,40,up=.02,side=.10,roll=4)),p('37c',shaking,(7.0,-3.1,.42),(5.4,-2.15,.45),33,roll=-6),y=(.37,.64),inside=1)
three('38',p('38a',lotscene(x=3.0,y=-4.2,gap=1.0,yaw=(40,20),sl=(4.6,-5.2,0),wl=(4.6,-5.2,0),R=HIP),(2.7,-8.2,3.3),(3.95,-4.5,.75),34,roll=-7),p('38b',lotscene(x=2.9,R=LICK,sl=(4.7,-6,1.5),yaw=(40,12),sf=dict(oo=.8,blink=.3),extra=fingertip),cam=cu('s',-42,-4,.95,38,up=.03,side=-.05,roll=3)),p('38c',lotscene(x=2.9,R=HIGHF,sl=(9,-6.5,1.9),yaw=(40,12),sf='squint',extra=fingertip,leaves=14),cam=cu('s',-20,-6,1.40,36,up=.14,side=-.10,roll=-5)),y=(.36,.66))
three('39',p('39a',lotscene(pair=0,leaves=30,extra=lambda s:A.paper(Tr((4.0,-7.6,1.55))@Rz(-14)@Ry(22),1.0,1.3)),(3.6,-11.2,1.3),(4.2,-5,1.65),36,roll=-6),p('39b',lotscene(x=2.9,sl=(9,-6.5,2.6),yaw=(40,12),sf='wide',leaves=10),cam=cu('s',-22,0,.70,44,up=.07,side=-.05,roll=3)),p('39c',lotscene(x=1.80,y=-5.4,gap=.85,who_='bare2',yaw=(48,55),sf='shock',wf='shock',sl=(4.2,-6.3,2.35),wl=(4.2,-6.3,2.3),leaves=60,lean=(6,0),R=H((.10,.46,.34),(0,.9,.6),(0,0,-1),6),w_R=H((.10,.12,.60),(-.4,.1,.5),(0,0,-1),20),w_L=REST,extra=flyhat),(3.25,-7.75,1.62),(2.66,-5.3,1.86),38,roll=-5,hide=('opensign','board','word','poster')),y=(.24,.49),inside=1)
two('40',p('40a',lotscene(x=2.4,who_='bare2',wl=(-3,-6,3.4),wf='yell',yaw=(30,50),leaves=20,w_R=REST),cam=cu('w',-12,-4,.80,40,up=.04,side=.06,roll=5)),p('40b',flycarts,(1.2,-12.8,1.5),(1.1,-2,3.1),33,roll=-5),y=.34)
three('41',p('41a',lotscene(x=2.9,gap=.8,who_='bare2',sf='wide',wf='wide',sl=(7,-5.4,1.6),wl=(7,-5.4,1.6),yaw=(30,24),leaves=14,w_R=REST),(4.35,-6.30,1.95),(3.28,-3.55,1.62),36,roll=6),p('41b',lotscene(x=2.9,who_='bare2',sl=(3.2,-4.6,1.6),sf='talk',yaw=(40,20)),cam=cu('s',-14,-2,1.0,40,up=.10,side=-.16,roll=-3)),p('41c',lotscene(x=2.9,who_='bare2',w_R=HAT_OUT,wl=(3.9,-3.7,1.6),wf='stern',yaw=(75,-40),sl=(2.9,-3.7,1.5),extra=hatin('w')),(3.2,-6.1,1.50),(3.32,-3.6,1.36),40,roll=3),y=(.35,.64),inside=1)
three('42',p('42a',handgun,(3.12,-5.75,1.42),(3.16,-3.6,1.40),40,roll=-4),p('42b',lotscene(x=2.4,gap=1.1,aim=(5.6,-6.2,5.2),sl=(5.6,-6.2,5),sf='yell',wl=(5.6,-6.2,5),yaw=(50,42),leaves=16),(3.55,-7.0,.55),(3.35,-3.5,1.80),32,roll=6),p('42c',lotscene(pair=0,leaves=60),(1.4,-13.5,1.2),(1.9,-2,4.6),29,roll=-4),y=(.34,.70),inside=1)
full('43',p('43a',lotscene(x=1.9,y=-5.0,gap=1.15,aim=(8.5,-6.2,7.0),ext=.52,sl=(8.5,-6.2,6),sf='stern',wl=(8.5,-6,6),wf='shock',yaw=(40,42),leaves=40,w_R=CHEER,base=dict(cars=1)),(3.80,-8.9,1.7),(2.75,-5.0,2.10),50,roll=-8))
SHOOT=dict(gap=1.1,aim=(8.0,-6.6,5.6),sl=(8.0,-6.6,5),wl=(8,-6.6,5),leaves=16)
page('44',(.27,.23,[p('44a',lotscene(x=2.4,wf='stern',yaw=(40,50),**SHOOT),cam=cu('w',-14,-5,.62,42,up=.06,roll=-5)),p('44b',lotscene(x=2.4,sf='stern',yaw=(50,50),**SHOOT),(4.65,-6.0,1.25),(3.6,-3.7,1.75),36,roll=6)],[(.36,.32)]),(.46,.50,[p('44c',lotscene(x=2.4,wf='yell',yaw=(40,50),**SHOOT),cam=cu('w',12,-3,.44,40,up=.07,roll=4))],[]),(1,1,[p('44d',lotscene(x=2.4,sf='yell',wf='happy',yaw=(50,50),w_R=UPF,**SHOOT),(4.75,-6.9,.75),(3.25,-3.7,1.95),30,roll=-9)],[]))
two('45',p('45a',windhit(),(-.1,-2.3,5.9),(.05,0,6.05),40,roll=-3),p('45b',windhit(1),(.55,-3.1,5.85),(.75,0,6.05),36,roll=3),y=.42)
full('46',p('46a',martspag,(2.4,-20.5,1.5),(.9,10,11.2),30,roll=-2))
full('47',p('47a',hands,(.0,-9.2,1.05),(.0,-5.0,1.42),50,roll=0))
full('00',p('0a',cover,(-.45,-2.75,1.28),(-.20,.2,1.36),54,roll=-4))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
