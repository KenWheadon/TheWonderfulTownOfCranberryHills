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
BK=dict(bg='black')
def pt(key,at,lens=50,up=0,side=0.,roll=0):
    """round a place the scene wrote down, seen from `at` metres away from it"""
    def fn(bpy,R): c=V(R.S.PT[key]) if key in R.S.PT else V(R.A[key].mouth(0)); put(R,c+V(at),c+V((0,0,up)),lens,roll,side)
    return fn
def home2(fn,**k): return lambda s:(fn(s,**k),heist(s))
FACE={'Skin_daniel':.34}
# ------------------------------------------------------------------ the memory
full('01',p('1a',memory,(4.4,-9.6,1.15),(6.0,-3.9,1.65),62,sky=1.,roll=-3),**BK)
# ------------------------------------------------------------------ the street
full('06',p('6a',spree,(4.45,-3.02,.50),(.95,.45,2.55),24,roll=-5))
# ------------------------------------------------------------------ the parking lot
full('26',p('26a',lotscene(base=dict(tape=1),x=2.5,y=-6.6,gap=1.0,yaw=(150,155),sl=(5.4,-4,1),wl=(5.4,-4,1),tail=False),(2.75,-10.8,.45),(4.52,-4.4,2.25),41,roll=4))
three('27',p('27a',side(extra=measure),cam=pt('gap',(1.35,-.55,.75),42,0,roll=-3),hide=('corralbar','csign')),p('27b',side(he=talkcart(),cars=1),(9.6,-1.0,1.5),(5.4,-.55,1.12),38,roll=3,hide=('corralbar','csign')),p('27c',side(),(6.6,-.9,.42),(5.4,.12,.22),42,roll=-6,hide=('corralbar','csign')),y=(.32,.70))
three('28',p('28a',lotscene(x=3.3,y=-3.3,gap=1.0,yaw=(40,20),sl=(4.6,-4.6,0),wl=(4.6,-4.6,0),R=HIP),(3.1,-5.9,3.9),(4.05,-3.3,.75),30,roll=-7),p('28b',side(he=talkcart('squint',dy=-.80)),(7.6,-1.1,1.55),(5.4,-.35,1.37),40,roll=3,hide=('corralbar','csign')),p('28c',lotscene(x=2.9,R=UPF,sl=(4.7,-6,2.4),yaw=(40,12),sf=dict(oo=.6)),cam=cu('s',-6,-6,1.25,38,up=.05,roll=-3)),y=(.36,.68))
three('29',p('29a',lotscene(x=2.9,R=UPF,sl=(4.7,-6,2.4),yaw=(40,12),extra=fingertip,leaves=14),cam=pt('tip',(.10,-.80,-.20),44,-.04,roll=-5)),p('29b',lotscene(x=2.9,sl=(9,-6.5,1.9),yaw=(40,12),sf='squint'),cam=cu('s',-22,0,.55,46,up=.09,roll=3)),p('29c',lotscene(pair=0,leaves=26,extra=lambda s:A.paper(Tr((4.0,-5.2,1.75))@Rz(-14)@Ry(22),1.0,1.3)),(3.6,-9.6,1.4),(4.4,-3,1.75),34,roll=-6),y=(.34,.60))
full('30',p('30a',lotscene(x=1.7,y=-5.4,gap=1.25,who_='bare2',yaw=(50,50),sf='shock',wf='shock',sl=(-1,-6,3.6),wl=(8,-6,2.6),leaves=75,w_lean=(-14,0),lean=(-18,0),R=CHEER,L=H((.34,.34,.10),(.5,1,.2),(0,0,-1),6),w_R=H((.10,.12,.60),(-.4,.1,.5),(0,0,-1),20),w_L=CHEER,base=dict(neck=18,head=10),extra=flyhat),(1.9,-10.2,.95),(2.55,-5.3,1.95),52,roll=-9))
three('31',p('31a',lotscene(x=2.4,who_='bare2',w_R=HAT_UP,wl=(3.0,-5.5,2.5),wf='yell',yaw=(30,50),leaves=20,extra=hatin('w')),(2.9,-7.4,1.25),(2.75,-3.6,1.75),36,roll=5),p('31b',side(out=.95,leaves=22,cars=1),(9.8,-1.6,1.35),(5.4,-.1,.85),36,roll=-4,hide=('csign',)),p('31c',lotscene(x=2.9,gap=.8,who_='bare2',sf='wide',wf='wide',sl=(7,-5.4,1.2),wl=(7,-5.4,1.2),yaw=(30,24),w_R=HAT_LOW,extra=hatin('w')),(4.75,-5.35,.72),(3.30,-3.55,1.52),32,roll=6),y=(.38,.68))
three('32',p('32a',lotscene(x=2.9,who_='bare2',sl=(3.2,-4.6,1.6),sf='talk',yaw=(40,20)),cam=cu('s',-10,-2,.90,40,up=.03,roll=-3)),p('32b',lotscene(x=2.9,who_='bare2',w_R=HAT_OUT,wl=(3.9,-3.7,1.6),wf='sly',yaw=(75,-40),sl=(2.9,-3.7,1.5),extra=hatin('w')),(3.2,-6.1,1.55),(3.3,-3.6,1.45),40,roll=3),p('32c',lotscene(x=2.6,gap=1.1,aim=(9,-5.0,2.3),sl=(9,-5,2.0),sf='stern',wl=(9,-5,2),wf='happy',yaw=(50,52)),(5.05,-4.50,1.42),(3.75,-3.62,1.66),27,roll=-7),y=(.30,.60))
three('33',p('33a',lotscene(x=2.4,gap=1.1,aim=(9,-5.0,2.0),sl=(9,-5,1.8),sf='yell',wl=(9,-5,1.8),yaw=(60,62),leaves=16),(4.15,-6.3,.35),(3.55,-3.5,1.72),27,roll=8),p('33b',lotscene(pair=0,leaves=40,base=dict(heap=1,uni=1,loot=(-2.4,-1.2))),(1.4,-10.5,1.5),(1.9,-2,2.1),29,roll=-4),p('33c',lotscene(x=2.4,gap=1.1,sl=(8,-6,4.5),sf='squint',yaw=(50,30)),cam=cu('s',-16,-6,.72,42,up=.05,roll=4)),y=(.36,.70))
full('34',p('34a',lotscene(x=1.9,y=-5.0,gap=1.15,aim=(8.5,-6.2,7.0),ext=.52,sl=(8.5,-6.2,6),sf='stern',wl=(8.5,-6,6),wf='shock',yaw=(40,42),leaves=40,w_R=CHEER,base=dict(cars=1)),(2.35,-9.0,.55),(2.75,-5.0,1.85),50,roll=-8))
three('35',p('35a',bulletat(-.2),(.0,-2.0,5.8),(0,0,6.0),52,roll=-4),p('35b',bulletat(.0,stop=1),(.1,-1.5,5.9),(.05,0,6.0),40,roll=3),p('35c',onenoodle,(-.2,-3.0,5.9),(-.1,0,6.0),40,roll=0),y=(.33,.62))
full('36',p('36a',windpasta,(3.3,-11.0,1.1),(2.2,4,6.3),36,roll=-3))
three('37',p('37a',flump(),(.2,-11.5,1.7),(.5,-3.4,2.1),36,roll=-4),p('37b',lotscene(x=2.6,sl=(-2,-7,1.1),wl=(-2,-7,1.1),yaw=(-18,-25),R=H((.10,.52,.22),(0,1,-.05),(-1,0,0),62,point=1),sf='talk'),(2.4,-6.4,1.6),(3.1,-3.6,1.48),38,roll=3),p('37c',flump(dict(aa=.4),1),(-.75,-7.0,1.55),(-.55,-4.6,1.46),36,roll=-3),y=(.42,.68))
page('38',(.40,.34,[p('38a',fixing,(4.9,-8.0,1.5),(5.10,-4.2,1.10),36,roll=-3)],[]),(.70,.74,[p('38b',halfback,(4.9,-6.9,.75),(5.42,-4.3,1.12),34,roll=-5),p('38c',backagain,(4.75,-7.0,1.5),(5.60,-4.3,1.40),36,roll=3)],[(.47,.52)]),(1,1,[p('38d',lotscene(x=3.0,sl=(5.4,-5,1.6),sf=dict(aa=.3,blink=.2),yaw=(50,40)),cam=cu('s',-6,-2,.80,42,up=.04,roll=-3))],[]))
three('39',p('39a',side(out=.30,he=push,cars=1),(9.8,-1.3,1.55),(5.4,-.45,1.15),38,roll=-3,hide=('corralbar','csign')),p('39b',side(out=0),(8.9,-1.2,1.3),(5.4,.9,.75),40,roll=0),p('39c',gladuni,cam=pt('u',(-.9,-2.0,.05),42,.10,roll=3)),y=(.36,.60))
# ------------------------------------------------------------------ the cover and the house
NI=dict(flat=dict(HsPapA=.34,HsPapB=.62,HsFloor=.34,HsCeil=.46,HsPath=1.))
CO=('winf',)
full('00',p('0a',cover,(-.45,-2.75,1.28),(-.20,.2,1.36),54,roll=-4))
three('02',p('2a',home(table=0),(1.15,.75,1.62),(1.42,2.15,1.70),36,roll=-4),p('2b',putaway(),(1.15,-2.25,1.35),(1.42,-.4,1.18),34,roll=3),p('2c',putaway(1),(1.6,-1.75,1.22),(1.38,-.7,1.02),36,roll=-3),y=(.32,.70))
full('03',p('3a',title,(-.75,-4.0,1.15),(-.25,0,1.22),42,roll=3))
three('04',p('4a',dishes,cam=cu('s',-32,-3,1.25,38,up=-.02,roll=-4)),p('4b',ironing,(-.75,-2.45,1.65),(-.25,-.2,1.18),36,roll=3),p('4c',dusting,(-.70,-.85,1.55),(-.62,1.6,1.28),36,roll=-3),y=(.33,.66))
three('05',p('5a',dinner,(1.25,-3.35,1.45),(1.42,-.6,1.16),32,roll=-2),p('5b',home(heist2,table=0),(-2.65,-.15,1.62),(-2.65,2.2,1.55),30,roll=2),p('5c',home2(dinner,win=1,wf='yell'),(-1.35,-3.15,1.45),(-1.5,0,1.25),30,roll=-2),y=(.36,.66))
three('07',p('7a',visit(),(.35,-1.5,1.45),(.62,1.8,1.32),32,roll=-3),p('7b',visit('tired',he=0),cam=cu('c',-45,2,1.0,40,up=.02,roll=3)),p('7c',visit('calm'),cam=cu('s',-35,0,1.3,38,up=-.12,roll=-3),flat=dict(outfit_toigo_male_double=0.)),y=(.42,.68))
three('08',p('8a',whisper,(-.35,-3.1,1.5),(-.35,0,1.35),32,roll=-3),p('8b',whisper,cam=cu('c',25,0,1.0,42,up=.03,roll=3)),p('8c',on(whisper,wf='sly'),cam=cu('w',-30,0,.85,42,up=.03,roll=-3)),y=(.40,.70))
three('09',p('9a',steal,(-1.55,-.25,1.55),(-.98,1.6,1.24),36,roll=-4),p('9b',confess,(-.2,-2.5,1.5),(-.2,-.3,1.47),35,roll=3),p('9c',tray,cam=cu('s',-6,10,1.70,34,up=-.20,roll=-3)),y=(.34,.64))
three('10',p('10a',peek,(1.20,-2.35,1.30),(1.35,-.5,1.20),36,roll=-3),p('10b',ingun,(1.30,-1.22,1.44),(1.35,-.74,.98),38,roll=4),p('10c',on(peek,'sly'),cam=cu('w',-8,-6,.85,42,up=.03,roll=-4)),y=(.34,.68))
three('11',p('11a',crayon,(1.05,-1.75,1.72),(1.36,-.60,.86),34,roll=-4),p('11b',give,(-.1,-2.5,1.5),(-.1,-.3,1.38),36,roll=3),p('11c',give,cam=pt('bill',(.10,-.52,.03),46,.0,roll=-5)),y=(.32,.64))
three('12',p('12a',inspect,cam=cu('s',0,0,1.0,42,up=-.02,side=-.06,roll=-4)),p('12b',on(inspect,'squint'),cam=cu('s',-22,0,.48,44,up=.09,roll=0)),p('12c',framed,(1.30,-1.15,1.55),(1.62,1.5,1.34),30,roll=-2),y=(.34,.62))
three('13',p('13a',climb,(-1.15,-2.5,1.5),(-1.5,1,1.30),32,roll=-3),p('13b',robbed,(-.45,-2.6,1.5),(-.30,-.2,1.36),36,roll=4),p('13c',lessdust,(-.9,-2.3,1.5),(-.75,.6,1.20),32,roll=-2),y=(.40,.70))
full('14',p('14a',kidnap,(-.40,-3.45,1.15),(-.22,0,1.10),46,roll=-5))
three('15',p('15a',kid2('calm'),cam=cu('c',-20,2,.95,40,up=.02,roll=3)),p('15b',kid2(pt_=1),(.05,-2.7,1.5),(.0,-.5,1.32),34,roll=-6),p('15c',kid2('calm','happy','sad',pl=1),(-.80,-1.55,1.12),(.42,-.55,1.34),27,roll=5),y=(.28,.62))
three('16',p('16a',kid2('talk',pl=1,sf='calm'),cam=cu('c',28,0,.9,42,up=.02,roll=-3)),p('16b',kid2('calm','sad',pl=1),cam=cu('s',-4,-3,.85,42,up=.04,roll=3)),p('16c',kid3,(-.05,-3.45,1.4),(-.05,0,1.2),30,roll=0),y=(.32,.62))
three('17',p('17a',evening('talk','sad'),(-2.05,-3.3,2.52),(-.05,-.1,.72),27,roll=-5,**NI),p('17b',evening('smile','half',sl=(-.7,-.6,1.2)),cam=cu('s',-20,0,.95,42,up=.03,roll=3),**NI),p('17c',evening('talk',wl=(.42,-.6,1.2)),cam=cu('w',10,0,.80,42,up=.04,roll=-3),**NI),y=(.42,.70))
three('18',p('18a',home(gone=3,night=1),(1.05,.55,1.50),(1.42,2.15,1.66),30,roll=4,**NI),p('18b',evening(sf='talk',sl=(1.4,2,1.7),syaw=10),cam=cu('s',-20,3,.85,42,up=.04,roll=-3),**NI),p('18c',evening(sf='sad',wf='calm'),(-1.42,-1.30,1.42),(-.02,-.52,1.24),33,roll=4,**NI),y=(.34,.66))
three('19',p('19a',evening('talk'),cam=cu('w',-6,-2,.75,44,up=.04,roll=-3),**NI),p('19b',onfire,(-.45,-2.2,.90),(-.10,1.5,1.30),36,roll=5),p('19c',evening('stern'),cam=cu('w',8,0,.55,44,up=.06,roll=-4),**NI),y=(.32,.68))
full('20',p('20a',evening(sf=dict(blink=.22,aa=.25),sl=(-.4,-6,1.35)),cam=cu('s',-14,-2,.88,44,up=.05,roll=4),**NI))
three('21',p('21a',evening('talk','sad',sl=(-.7,-.6,1.2),lean=10),(1.12,-1.30,1.40),(-.24,-.52,1.22),32,roll=-4,**NI),p('21b',evening(sf='calm',sl=(.1,-4,1.2)),cam=cu('s',6,0,.75,42,up=.04,roll=3),**NI),p('21c',evening('half',lean=8),cam=cu('w',22,-3,.75,42,up=.04,roll=-3),**NI),y=(.36,.66))
three('22',p('22a',evening('sly','calm',sl=(-.2,-4,1.3),lean=16,wx=.30),(-.05,-1.75,1.28),(.05,-.4,1.14),40,roll=-4,**NI),p('22b',evening(sf='calm',sl=(-.2,-4,1.3)),cam=cu('s',-16,0,.42,46,up=.09,roll=2),**NI),p('22c',evening(sf='wide',sl=(-.2,-4,1.4)),cam=cu('s',0,-4,.90,44,up=.10,roll=-4),**NI),y=(.38,.64))
full('23',p('23a',offer,cam=cu('w',-4,3,1.30,52,up=-.12,roll=-3),**NI))
three('24',p('24a',dropped,(-.30,-2.3,.85),(.1,-.7,.24),34,roll=4,**NI),p('24b',hatted,cam=cu('s',-8,-8,.90,42,up=.08,roll=-3),**NI),p('24c',cookiegun,cam=cu('s',28,-2,1.0,40,up=.06,side=-.10,roll=4),**NI),y=(.28,.62))
three('25',p('25a',leaving,(.15,-1.9,1.35),(.55,1.6,1.28),34,roll=-3),p('25b',alone(),(.4,-3.45,1.4),(.35,0,1.25),28,roll=0),p('25c',alone('talk'),cam=cu('c',20,0,1.0,42,up=.02,roll=3)),y=(.40,.72))
three('40',p('40a',back,(.35,-1.7,1.4),(.52,1.4,1.32),34,roll=-3),p('40b',alone(gone=4),(.0,-3.5,1.45),(.0,0,1.22),24,roll=0),p('40c',alone('talk',4),cam=cu('c',-22,0,1.0,42,up=.02,roll=3)),y=(.36,.70))
three('41',p('41a',evid,(1.55,-.55,1.05),(1.75,.62,.25),32,roll=-5),p('41b',crumbs,cam=pt('ev',(-.10,-1.05,.55),36,0,roll=3)),p('41c',alone('calm',4),(.52,-1.55,.92),(.92,-.3,1.16),30,roll=-5),y=(.34,.67))
three('42',p('42a',suspects(sl=(0,-6,1.6),syaw=-10,R=UPF),cam=cu('s',-4,-4,.95,42,up=.03,roll=-3)),p('42b',suspects(wf='shock',sl=(-.65,-.5,1.55)),(-.1,-2.3,1.5),(-.1,-.3,1.38),38,roll=3),p('42c',suspects('stern'),cam=cu('s',-14,0,.55,44,up=.08,roll=-3)),y=(.34,.70))
full('43',p('43a',arrested,(.0,-2.75,1.66),(.06,-.2,1.33),50,roll=3))
P['0a'].update(look='cover',solid=1)
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('face',FACE)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PAGES.sort(key=lambda g:g['name'])
PANELS=P
if __name__=='__main__': print(' '.join(P))
