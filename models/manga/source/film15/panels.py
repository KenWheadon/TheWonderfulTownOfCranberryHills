"""TUNNEL VISION, chapter 15: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. In the train Shrimp Detective is on the left and whoever he talks to is on the right. In the tunnel the crime is in front of the glass and he is behind it."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
PRINT=DRAFT2=True
P={}
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0,M=None):
    """round the face of s, w or o. az, el in degrees, from the way that person faces; up: above the mouth; side: moves the aim across the picture"""
    def fn(bpy,R):
        a=R.A[who]; c=V(a.mouth(0)); T_=a.world(0).to_3x3(); Zv=V((0,0,1)); c=c+Zv*up; yaw=math.radians(a.d['yaw']+az); e=math.radians(el); d=V((math.sin(yaw)*math.cos(e),-math.cos(yaw)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Quaternion
    o=R.sc.camera; q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def half(bpy,R): R.S.half(R); R.PT.update(R.S.PT)
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R): R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def fire(bpy,R):
    import subway as T; bpy.context.view_layer.update(); [T.flames(R,at,size,wind,seed,n=n) for at,size,wind,n,seed in getattr(R.S,'fires',())]
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    P[id]=dict(s='X',t=0.,set={**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fire,fn) if f]),**k); return id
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

A2=lambda a:a
pp=lambda *a,**k:p(*a,**k)
# ------------------------------------------------------------------ cover, and the one place he does not go
HUG=lambda x,z=1.25,**k:dict(at=(x-.34,-.17),yaw=70,**pole(x,z=z),**k)
ONE=lambda x,z=1.35:pole(x,z=z)['L']
full('00',p('0a',inside(dict(poles=(-.05,),ads=0,seats=1),dict(at=(-.42,-.25),yaw=35,look=(1.2,-3.,1.2),f='fear',aim=(1.1,-3.0,1.45),L=wh((-.10,-.12,1.62),(.6,.4,.2),(.5,-.6,0),78))),(.22,-1.62,1.72),(-.20,.1,1.36),34,roll=5))
full('01',p('1a',street(dict(at=(-.15,-1.75),yaw=172,look=(0,3,-1.5),R=REST,L=REST,tail=False)),(-.75,-5.3,.80),(.05,.0,1.62),31,roll=-3))
full('02',p('2a',street(dict(at=(0,-.35),yaw=180,look=(0,4,-2.2),f='fear',R=REST,L=REST,lean=(0,0),tail=False)),(.28,2.9,-1.75),(0,-.1,.30),34,roll=4))
three('03',p('3a',street(dict(at=(-2.9,-2.6),yaw=70,look=(-1.5,-2.6,1.45),tail=False),(walk('o','cop',(-1.55,-2.6),-75,(-2.9,-2.6,1.45),'talk',R=REST,L=dict(H((.20,.44,.0),(.2,1,-.35),(0,0,-1),62),point=1)),)),(-2.2,-5.3,1.5),(-2.15,-2.6,1.38),32,roll=-2,rim=('o',)),p('3b',street(dict(at=(-2.9,-2.6),yaw=70,look=(-1.5,-2.6,1.45),f='talk')),cam=cu('s',18,2,.72,42,up=.06,roll=3)),p('3c',street(None,(walk('o','cop',(-1.55,-2.6),-75,(-2.9,-2.6,1.45),'calm'),)),cam=cu('o',-14,0,.62,42,up=.05,roll=-3)),y=(.42,.71),bg='black')
page('04',(.57,.53,[p('4a',street(dict(at=(-.35,-.42),yaw=168,look=(0,3,-2.),f='fear',tail=False,lean=(-5,0),R=H((.34,.10,-.20),(.6,.3,-.4),(0,-1,0),8),L=H((.34,.10,-.20),(.6,.3,-.4),(0,-1,0),8))),(-3.0,-2.3,2.35),(.0,.9,.35),28,roll=-4)],[]),(1,1,[p('4b',street(dict(at=(0,-.35),yaw=0,look=(0,-3,1.3),f='fear')),cam=cu('s',8,-3,.56,42,up=.07,roll=4))],[]))
# ------------------------------------------------------------------ the gate, the platform, the hole
LOW=dict(yaw=90,lean=(58,0),z=-.42,f='stern',clip='77_02')
two('05',p('5a',hall(dict(at=(-1.45,0),yaw=82,tail=False,look=(3,.0,1.2),aim=(3,-.1,1.25),f='stern',lean=(12,0))),(-.9,-4.6,1.35),(-.15,1.0,1.42),30,roll=-3),p('5b',hall(dict(at=(-.55,0),aim=(4,0,.72),look=(4,-.05,.75),**LOW)),(2.2,-.30,.95),(-.2,.03,.80),33,roll=4),y=.52)
WAIT=(walk('c','cyclops',(1.55,-3.1),20,(2.6,-9,1.5)),walk('l','librarian',(.60,-2.9),-8,(1,-9,1.3)),walk('g','pig',(2.55,-2.8),-15,(3.5,-9,1.3)),walk('w','bread',(-.42,-2.7),12,(0,-9,1.3)))
def white(S): M=S.A['c'].grip('Right',0); W.cane(Tr(M.translation))
CW=walk('c','cyclops',(1.55,-3.1),20,(2.6,-9,1.5),R=H((.14,.42,-.16),(-.1,.7,-.5),(-1,0,-.2),70)); WAIT=(CW,white)+WAIT[1:3]+(walk('w','bread',(-.42,-2.7),12,(0,-9,1.3),R=H((.10,.34,.05),(-.2,.9,.3),(-1,0,0),58)),holdloaf('w'))
PIL=lambda S:(W.box(-2.75,-2.25,-3.6,-3.1,0,3.7,'SbTile','pillar',.02),W.box(-2.77,-2.23,-3.62,-3.08,1.,1.25,'SbBand','pillarb',.01))
two('06',p('6a',station(dict(mouth=0,sign_=None),dict(at=(-2.0,-3.95),yaw=-28,look=(1,-4.5,1.4),f='fear',gun=1,R=H((.12,.30,.34),(0,.1,1),(-1,0,0),62),lean=(-3,0),tail=False),(PIL,)+WAIT),(-.10,-7.9,1.40),(-.10,-3.1,1.36),28,roll=-2),p('6b',station(dict(mouth=0,sign_=None),dict(at=(-2.45,-3.95),yaw=0,look=(1.5,-4.6,1.4),f='fear',gun=1,R=H((.12,.30,.34),(0,.1,1),(-1,0,0),62),tail=False),(PIL,)),cam=cu('s',6,0,.74,42,up=.05,roll=4)),y=.56)
SHO=dict(R=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14),L=H((.02,.30,.30),(-.35,.2,1),(-.7,-.5,0),14))
full('07',p('7a',station(dict(sign_=None),dict(at=(6.35,-1.95),yaw=70,look=(11,.2,.9),f='shout',tail=False,lean=(16,0),**SHO)),(4.55,-3.9,1.15),(7.75,-.9,1.42),31,roll=-4))
page('08',(.40,.36,[p('8a',station(dict(sign_=None)),(3.5,-.3,1.15),(9.,0,1.05),30,roll=2)],[]),(.66,.70,[p('8b',station(dict(sign_=None)),(7.0,-.15,1.05),(9.6,0,1.0),30,roll=-3)],[]),(1,1,[p('8c',station(dict(sign_=None),dict(at=(6.35,-1.95),yaw=40,look=(8,-6,1.5),f='squint'),(lambda S:S.lamp((7.3,-4.8,2.3),(6.4,-2.,1.35),70,1.2),)),cam=cu('s',10,0,.66,42,up=.05,roll=-4))],[]))
BLOW=dict(R=H((.34,.10,.44),(-.7,.2,.6),(0,-1,0),10),L=H((.40,.05,-.1),(.8,.1,.1),(0,0,-1),10))
two('09',p('9a',station(dict(mouth=0,sign_='PLATFORM 2'),dict(at=(-1.55,-2.5),yaw=60,look=(2,-1.4,1.3),f='shock',tail=False,lean=(-12,0),**BLOW),train=dict(x0=-22,x1=9)),(-.4,-6.6,1.05),(-.05,-1.5,1.55),28,roll=-6),p('9b',station(dict(mouth=0,sign_=None),dict(at=(1.45,-2.55),yaw=150,look=(2.2,0,.9),f='calm',tail=False),(cyc(3.6),),train=dict(x0=-9,x1=9,open_=(2.2,))),(.95,-6.0,1.55),(2.05,-1.4,1.22),31,roll=3),y=.52)
def gap(S): W.box(1.3,3.1,PF,-HW-.09,-1.0,-.04,'SbDark','gapk')
GAP=dict(x0=-9,x1=9,open_=(2.2,),poles=())
two('10',p('10a',station(dict(mouth=0,sign_=None),dict(at=(1.35,-2.45),yaw=140,tail=False,look=(2.1,-1.5,0),aim=(2.15,-1.55,0),f='stern',lean=(14,0)),train=GAP),(3.9,-4.7,1.85),(1.75,-2.0,.78),31,roll=-4),p('10b',station(dict(mouth=0,sign_=None),dict(at=(1.62,-1.93),yaw=135,tail=False,look=(2.0,-1.5,0),aim=(2.05,-1.55,0),f='stern',lean=(4,0)),train=GAP),(2.25,-1.30,1.25),(1.88,-1.64,.10),24,roll=6),y=.60)
# ------------------------------------------------------------------ in the train
HP=-1.35
full('11',p('11a',inside(dict(poles=(2.25,-.9,-4.),x0=-9,near=1),dict(at=(2.42,-.50),yaw=150,look=(-1,.9,1.3),f='fear',tail=False,R=wh((2.32,-.22,1.18),(-.6,.6,0),(-.3,.9,0),78),L=wh((2.22,-.24,1.42),(.5,.7,0),(.6,.6,0),78)),(pig(-4.2),breadman(-3.3),lib(-.55),cyc(.75),gran(1.95))),(4.75,-.25,1.52),(.6,.10,1.08),27,roll=3))
FACEW=dict(at=(-.74,HW-.66),yaw=180,look=(-.74,9,1.0),lean=(20,0),tail=False,**glass(-.74,y=HW-.02,z=1.35))
FACEW['R']=wh((-.50,HW-.10,1.38),(0,.35,1),(0,1,0),4); FACEW['L']=wh((-.98,HW-.10,1.38),(0,.35,1),(0,1,0),4)
two('12',p('12a',inside(dict(poles=()),dict(FACEW),(cyc(),)),(-.75,-2.1,1.55),(-.15,1.3,1.30),32,roll=-3),p('12b',tun(dict(poles=()),atglass(.74,f='fear',look=(.4,-9,1.2)),(breadman(3.9),)),(.60,-2.6,1.46),(.72,-1.4,1.36),34,roll=4),y=.52)
full('13',p('13a',tun(dict(),atglass(-.74,look=(-.9,-12,1.9)),(burglars(.05,-3.0),lib(1.1))),(.1,-6.9,1.75),(.02,-3.0,1.02),39,roll=-3,rim=('b0','b1','s')))
three('14',p('14a',inside(dict(poles=(-1.75,)),dict(at=(-.95,.15),yaw=68,look=(.6,.8,1.35),f='talk',R=dict(H((.26,.40,.10),(.6,.7,.3),(0,0,-1),62),point=1)),(cyc(look=(.5,-4,1.4)),breadman())),(.15,-3.0,1.35),(-.02,.6,1.18),32,roll=-3),p('14b',inside(dict(poles=()),None,(cyc(f=dict(gape=.55),look=(.3,-4,1.4)),lambda S:meat([V(S.A['c'].mouth(0))+V(q) for q in((-.03,-.10,-.05),(-.14,-.20,-.13),(-.28,-.26,-.10))],.9)(S))),cam=cu('c',-8,0,.95,42,up=.03,roll=3)),p('14c',inside(dict(poles=()),dict(at=(-.95,.15),yaw=68,look=(.6,.5,1.35),f='stern')),cam=cu('s',14,0,.66,42,up=.05,roll=-4)),y=(.40,.71))
full('15',p('15a',tun(dict(),atglass(-.74,look=(-5,-9,1.3)),(walk('w','bread',(.86,-.86),-12,(1.6,-9,1.5),R=H((.02,.30,.10),(-.2,.9,.5),(-1,0,0),58),L=REST),holdloaf('w'),loafers(.15,-3.05,grab=(.80,-1.22,1.62),who='d',bow=.62),lambda S:S.stand('q','big',(1.55,-3.0),-10,look=(1.2,-7,1.1),R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),face=dict(croak=1.),z=TZ),lambda S:armful(S,'q'))),(.50,-5.0,.22),(.12,-1.9,1.20),25,roll=5,rim=('d','b','q','s','w')))
two('16',p('16a',inside(dict(poles=()),dict(at=(.25,.10),yaw=72,look=(1.7,.8,1.25),f='talk',L=dict(H((.10,.44,-.02),(.1,1,.1),(0,0,1),8))),(breadman(loaf=0,look=(.4,.1,1.4),f='talk',R=H((.16,.40,.06),(-.1,1,.15),(0,0,1),10)),cyc(-.75))),(1.45,-1.35,1.12),(.98,.75,1.22),23,roll=4),p('16b',inside(dict(poles=()),dict(at=(.25,.10),yaw=72,look=(1.7,.6,1.30),f='stern')),cam=cu('s',12,2,.70,42,up=.05,roll=-4)),y=.55)
full('17',p('17a',tun(dict(),atglass(-.74,f='shock',look=(.4,-4,1.0)),(snail(-.62,-3.35,yaw=58),lib(2.6))),(1.55,-5.05,-.30),(-.12,-2.2,1.12),25,roll=-7,rim=('z','s')))
three('18',p('18a',inside(dict(poles=()),dict(at=(-1.05,-.45),yaw=62,look=(.6,.7,1.4),f='shock',lean=(-10,0),**SHRUG),(cyc(look=(.5,-4,1.4)),)),(.95,-2.5,.42),(-.42,.2,1.28),27,roll=6),p('18b',inside(dict(poles=()),None,(cyc(f=dict(gape=.45),look=(.8,-4,1.4)),lambda S:meat([V(S.A['c'].mouth(0))+V(q) for q in((.03,-.10,-.05),(.15,-.20,-.12),(.30,-.24,-.20))]+[(CX-.05,.62,.80),(CX+.16,.50,.78)],.9)(S))),cam=cu('c',10,4,1.05,42,up=-.02,roll=-3)),p('18c',inside(dict(poles=()),dict(at=(-1.05,-.45),yaw=62,look=(.6,.7,1.4),f='squint')),cam=cu('s',-34,-8,.80,42,up=.05,roll=4)),y=(.40,.71))
# ------------------------------------------------------------------ the man in the window
RX=-.74; NOS=dict(poles=(),ads=0,hole=4)
RS=dict(at=(RX,HW-.62),yaw=180,look=(RX,HW+.6,1.42),tail=False)
three('19',p('19a',inside(NOS,dict(RS,f='squint'),(cyc(1.0),),refl=1),(.15,-.75,1.58),(-.62,1.10,1.36),33,roll=-3,rim=('r',)),p('19b',inside(NOS,dict(RS,f='squint',at=(RX,HW-.55)),refl=1,x=()),cam=cu('r',4,0,.62,42,up=.07,roll=3),set=dict(amb=1.2),rim=('r',)),p('19c',inside(NOS,dict(RS,at=(RX,HW-.62),f='stern'),refl=1),(-.08,-.15,1.50),(-.70,1.40,1.72),42,roll=-4,rim=('r',)),y=(.38,.69))
DU=dict(at=(RX,HW-.80),yaw=180,look=(RX,HW+.6,1.42),tail=False,aim=(RX,HW+.6,1.44),f='stern',ext=.40)
three('20',p('20a',inside(NOS,DU,(cyc(1.0),),refl=1),(.35,-.80,1.54),(-.72,1.05,1.32),32,roll=-4,rim=('r',)),p('20b',inside(NOS,DU,refl=1),(RX+.44,.52,1.62),(RX+.02,2.2,1.34),24,roll=-5,rim=('r',)),p('20c',inside(NOS,dict(DU,f='squint'),refl=1),cam=cu('s',-52,2,.72,42,up=.05,roll=4)),y=(.38,.70))
PAGES.append(dict(name='21',rows=[('21a',[(-30,-30),(PW+30,-30),(PW+30,PH+30),(-30,PH+30)])],bg='black',bleed=True)); P['21a']=dict(s=None,t=0.)
# ------------------------------------------------------------------ one bang, and everybody at work
def thieves(S):
    W.quad([(-9,-6,0),(9,-6,0),(9,-1.4,0),(-9,-1.4,0)],'SbFl','cfloor'); W.quad([(-9,-6,2.35),(9,-6,2.35),(9,-1.4,2.35),(-9,-1.4,2.35)],'SbCeil','cceil')
    bench(S)
    S.stand('g','pig',(1.62,-.75),25,look=(3,-3,1.2),R=H((.20,.34,.40),(0,.2,1),(0,1,0),20),L=H((.20,.34,.40),(0,.2,1),(0,1,0),20),face={},clip='09_01',t0=.62); M=(S.A['g'].grip('Right',0).translation+S.A['g'].grip('Left',0).translation)/2; W.box(M.x-.75,M.x+.75,M.y-.22,M.y+.25,M.z+.06,M.z+.16,'SbSeat','bagseat',.03); W.box(M.x-.75,M.x+.75,M.y+.17,M.y+.25,M.z+.16,M.z+.55,'SbSeat','bagseat',.02)
    S.stand('n','granny',(-1.72,-.9),-20,look=(-2.4,-3,1.0),R=H((.10,.34,-.06),(-.2,.8,.4),(-1,0,0),66),L=H((.10,.34,.22),(-.2,.8,.4),(-1,0,0),66),face=dict(smile=.6)); M=S.A['n'].grip('Right',0).translation; W.rods([(M+V((.0,0,-.95)),M+V((.10,0,1.25)),.024)],'SbRail','bagpole',14)
    S.stand('b0','burglar0',(.92,-.1),-35,look=(.5,-3,1.),R=H((.18,.10,.26),(-.1,-.4,1),(-1,0,0),62),L=REST,face=dict(shock=.8)); M=S.A['b0'].grip('Right',0).translation; W.sack(Tr((1.27,-.22,M.z+.02)),1.3)
    S.sit('c','cyclops',Tr((-.98,SY,0)),0,z=.64,look=(-1.2,-4,1.3),R=LAP,L=LAP,face={},knee=.16,feet=((.13,-.30,0),(.13,-.30,0)))
    S.stand('w','bread',(.42,.75),15,look=(1.2,-.2,1.6),R=REST,L=H((.30,.42,.22),(.5,.8,.2),(0,0,-1),30),face={})
    S.stand('l','librarian',(-1.28,-.35),50,look=(-.2,-1.2,1.),R=H((.10,.52,-.25),(.0,1,-.1),(0,0,-1),30),L=REST,face=dict(shock=.6))
SX=-.35
full('22',p('22a',inside(dict(poles=(),off=('seat2','pole0'),lamp=0,ads=1,glass='black',near=0),dict(at=(SX,-1.05),yaw=8,look=(SX+.3,-4,1.3),f='tight',aim=(SX+.10,-3.6,1.06),ext=.60,L=H((.22,.26,.22),(-.4,.2,1),(0,-1,0),8),tail=False),(thieves,)),(SX+.12,-2.42,1.04),(SX+.24,.0,1.52),18,roll=-5))
LESS=dict(poles=(),off=('seat2',),rail=0,ads=0)
def bench(S): W.box(-1.45,1.45,HW-.42,HW-.04,0,.40,'SbIn','bareb'); [W.rods([((x,HW-.1,.40),(x,HW-.1,.62),.02)],'SbRail','stub',8) for x in(-1.2,-.1,1.2)]
def quiet(S):
    [g(S) for g in(rider('n','granny',-1.18,f='calm',z=.50),rider('b0','burglar0',.16,f='calm',z=.53),rider('l','librarian',.72,z=.53),rider('g','pig',1.28,z=.55))]; cyc(-.55,cane=0)(S); bench(S); W.sack(Tr((.18,.22,.78)),1.0)
def quiet2(S):
    quiet(S); W.rods([((-.90,.42,.02),(-.86,.47,2.2),.024)],'SbRail','bagpole',14)
three('23',p('23a',inside(LESS,dict(at=(-2.05,.10),yaw=66,look=(1,.8,1.2),f='talk',R=HIP,gun=1),(quiet2,)),(1.75,-1.25,1.52),(-.75,.36,1.16),27,roll=-3),p('23b',inside(LESS,None,(quiet2,)),(.08,-2.2,1.16),(.06,.9,1.08),33,roll=3),p('23c',inside(LESS,dict(at=(-2.05,.10),yaw=66,look=(.6,.2,1.3),f='calm')),cam=cu('s',14,0,.68,42,up=.05,roll=-4)),y=(.38,.68))
WL,WR=-1.38,-.10
SPW=dict(poles=(),off=('seat2',),rail=0,ads=0,hole=4)
def night(S): W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'); W.curtain(WL,WR,wind=-.55,n=100)
def seen(S): W.quad([(-40,2.9,-1),(40,2.9,-1),(40,2.9,6),(-40,2.9,6)],'SbDark','nightk'); W.curtain(WL,WR,wind=-.55,n=100)
def shot_(S): W.quad([(-40,1.62,-1),(40,1.62,-1),(40,1.62,6),(-40,1.62,6)],'SbDark','nightk'); W.hit(-.74,1.44)
three('24',p('24a',inside(dict(SPW),dict(at=(-1.52,.62),yaw=112,look=(-.74,1.4,1.44),f='calm',tail=False),(shot_,bench)),(-.45,-.25,1.50),(-1.02,1.4,1.44),27,roll=5),p('24b',inside(SPW,dict(at=(-1.75,.30),yaw=118,look=(-.7,1.4,1.4),f='calm',R=HIP,gun=1,tail=False),(night,bench)),(-.75,-1.7,1.42),(-.95,1.2,1.36),31,roll=-3),p('24c',inside(SPW,dict(at=(-.80,HW-.42),yaw=176,look=(-.7,6,1.2),lean=(26,0),tail=False,R=wh((-.42,HW-.02,.98),(0,.6,-.3),(0,0,-1),30),L=wh((-1.16,HW-.02,.98),(0,.6,-.3),(0,0,-1),30)),(seen,bench)),(-1.75,-.75,.62),(-.50,1.3,1.36),26,roll=6),y=(.34,.66))
def nearhole(S): W.curtain(.10,.42,y=-HW-.06,wind=-.5,n=22,L=.62); W.curtain(1.06,1.38,y=-HW-.06,wind=-.3,n=22,L=.62,seed=3)
import bpy
LEAN=dict(at=(.74,-HW+.22),z=-.24,yaw=0,look=(.6,-9,1.1),lean=(24,0),tail=False,R=wh((.36,-HW-.04,.99),(0,-.6,-.3),(0,0,-1),30),L=wh((1.12,-HW-.04,.99),(0,-.6,-.3),(0,0,-1),30))
two('25',p('25a',tun(dict(poles=()),dict(LEAN,f=dict(aa=.5)),(nearhole,hatdown)),(.45,-3.25,1.22),(.68,-1.45,1.42),36,roll=-4),p('25b',tun(dict(poles=()),dict(LEAN,f=dict(aa=.3)),(nearhole,hatdown,finley((2.0,-4.0,2.95),tilt=(38,0),yaw=-62))),(.4,-7.2,.9),(1.2,-1.8,2.35),26,roll=5,rim=('f',)),y=.50)
def crowd(S):
    burglars(-1.45,-2.9,yaw=80,wave=0)(S); loafers(1.0,-2.75,who='bq')(S); snail(.05,-3.9,yaw=70)(S)
    S.stand('o','elbows',(-2.95,-2.5),70,look=(0,-2,2.6),R=H((.10,.4,-.1),(0,1,.2),(-1,0,0),40),L=REST,face=dict(shock=.7),z=TZ); M=S.A['o'].grip('Right',0).translation; loose(S,(M.x+.05,M.y,M.z-.25),'lamp',.9)
    S.stand('k','small',(2.75,-3.6),-60,look=(0,-4,2.8),R=H((.12,.36,-.10),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.10),(-.3,1,.1),(0,0,1),12),face=dict(shock=1.,aa=.6),z=TZ); a=S.A['k']; q=(a.grip('Right',0).translation+a.grip('Left',0).translation)/2; loose(S,(q.x,q.y,q.z+.03),'vase',.75,20)
    loose(S,(-1.55,-4.5,TZ),'toilet',.9,25)
full('26',p('26a',tun(dict(poles=()),dict(LEAN,f='calm'),(nearhole,hatdown,crowd,finley((.30,-6.3,2.25),tilt=(38,0),yaw=-62))),(.15,-8.7,1.5),(.10,-2.9,2.2),29,roll=-3,rim=('b0','b1','q','b','o','k','s','f')))
two('27',p('27a',tun(dict(poles=()),dict(LEAN,f='talk',R=wh((.53,-HW-.30,1.52),(.4,.2,1),(-.3,1,0),30)),(nearhole,)),(.98,-2.8,1.35),(.72,-1.45,1.40),36,roll=3),p('27b',inside(dict(LESS),None,(cyc(f=dict(gape=.4),look=(.3,-4,1.4)),lambda S:meat([V(S.A['c'].mouth(0))+V(q) for q in((-.03,-.10,-.05),(-.15,-.20,-.14))],.9)(S))),cam=cu('c',-6,0,1.0,42,up=.02,roll=-3)),y=.54)
# ------------------------------------------------------------------ gone blind
DOWN=dict(k='s'); SIT=lambda f='tired',look=(-.3,-2.2,.3),**q:(lambda S:S.sit('s','shrimp',Tr((-.32,SY,0)),0,z=.52,look=look,face=E(f),head=(0,0,0),spine=16,**{**dict(R=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14),L=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14)),**q}))
C2=.52
three('28',p('28a',inside(dict(poles=(),ads=0),None,(SIT(),cyc(C2))),(.75,-1.65,2.12),(.02,.55,.86),29,roll=-5),p('28b',inside(dict(poles=()),None,(SIT('talk',(-.5,-2.6,.9)),)),cam=cu('s',-18,2,.80,42,up=.05,roll=3)),p('28c',tun(dict(),None,(SIT('tired',(-.2,-2.4,.6)),cyc(C2),burglars(.25,-2.75))),(.02,-4.55,.95),(.08,-1.4,1.13),38,roll=-4,rim=('b0','b1','s')),y=(.38,.68))
def gift(S):
    SIT('calm',(.12,.25,1.05),R=H((.0,.42,-.08),(.1,.9,.2),(0,0,1),14))(S); cyc(C2,look=(-.2,-2.6,1.5),f=dict(smile=.7),cane=0,R=H((.34,.42,.02),(.35,.9,.05),(0,0,1),16))(S); q=S.A['c'].grip('Right',0).translation; meat([q+V((-.06,-.06,.05))],2.0)(S)
full('29',p('29a',inside(dict(poles=(),ads=0),None,(gift,)),(.12,-2.0,1.20),(.10,.7,1.06),37,roll=0))
# ------------------------------------------------------------------ the end of the line
MAP=lambda S:W.linemap((.42,HW-.45,1.40),2.6,1.05)
def leaving(S):
    S.stand('g','pig',(3.15,-2.6),30,look=(4,-6,1.2),R=H((.20,.34,.40),(0,.2,1),(0,1,0),20),L=H((.20,.34,.40),(0,.2,1),(0,1,0),20),face=dict(smile=.5),clip='09_01',t0=.62); M=(S.A['g'].grip('Right',0).translation+S.A['g'].grip('Left',0).translation)/2; W.box(M.x-.75,M.x+.75,M.y-.22,M.y+.25,M.z+.06,M.z+.16,'SbSeat','bagseat',.03); W.box(M.x-.75,M.x+.75,M.y+.17,M.y+.25,M.z+.16,M.z+.55,'SbSeat','bagseat',.02)
    S.stand('n','granny',(4.25,-3.2),50,look=(6,-5,1.2),R=H((.10,.34,-.06),(-.2,.8,.4),(-1,0,0),66),L=REST,face=dict(smile=.6)); M=S.A['n'].grip('Right',0).translation; W.rods([(M+V((-.05,0,-.85)),M+V((.10,0,1.25)),.024)],'SbRail','bagpole',14)
    S.stand('b0','burglar0',(2.15,-3.1),20,look=(1.5,-6,1.2),R=H((.18,.10,.26),(-.1,-.4,1),(-1,0,0),62),L=H((.30,.34,.34),(.1,.1,1),(0,1,0),4),face=dict(smile=.7),clip='09_01',t0=.95); M=S.A['b0'].grip('Right',0).translation; W.sack(Tr((1.62,-3.05,M.z+.0)),1.3)
LS=lambda S:W.board(['LAST STREET'],(1.6,-1.75,2.42),2.3,.46,.32,name='last')
OFF=dict(x0=-9,x1=9,open_=(2.2,),poles=(),off=('seat1','seat2','seat3'),rail=0,ads=0)
two('30',p('30a',inside(dict(poles=(),ads=0,off=('seat2',),x0=-9),dict(at=(-1.55,.15),tail=False,yaw=105,look=(1.0,.95,.95),f='squint',R=dict(H((.20,.46,.12),(.25,1,.0),(0,0,-1),62),point=1)),(MAP,)),(-.32,-2.35,1.42),(-.28,.95,1.32),29,roll=-2),p('30b',station(dict(mouth=0,sign_=None),dict(at=(.45,-2.35),yaw=40,look=(2.6,-3.2,1.3),f='calm',tail=False,L=H((.30,.34,.34),(.1,.1,1),(0,1,0),4)),(leaving,LS),train=OFF),(2.2,-7.6,1.5),(2.3,-2.4,1.34),31,roll=3),y=.46)
MT=dict(x0=-9,x1=9,open_=(2.2,),poles=(),off=('seat1','seat2','seat3'),rail=0,ads=0)
KEY=lambda S:S.lamp((4.6,-5.6,2.3),(5.4,-2.9,1.35),80,1.2); SE=dict(at=(.75,-2.75),yaw=72); IE=dict(at=(1.95,-2.75),yaw=-72)
insp=lambda f='talk',look=(.75,-2.75,1.5),R=REST,L=REST,**k:walk('i','inspector',IE['at'],IE['yaw'],look,f,R=R,L=L)
STN=dict(mouth=1,sign_=None,ads=0); EMP=dict(x0=-9,x1=9-.05,open_=(2.2,),poles=(),off=('seat1','seat2','seat3'),rail=0,ads=0)
page('31',(.36,.33,[p('31a',station(STN,dict(SE,look=(1.95,-2.7,1.6)),(insp(),),train=EMP),(1.3,-6.0,1.45),(1.32,-2.6,1.22),32,roll=-3)],[]),(.68,.71,[p('31b',station(STN,dict(at=(5.7,-2.9),yaw=60,look=(9.5,0,1.0),f='talk',tail=False),(walk('i','inspector',(6.95,-3.25),-60,(5.7,-2.9,1.5),'talk',R=REST,L=dict(H((.1,.45,.02),(.9,.5,-.1),(0,0,-1),62),point=1)),)),(3.9,-6.1,1.55),(7.0,-1.6,1.25),29,roll=3,rim=('i',))],[]),(1,1,[p('31c',station(STN,dict(at=(5.7,-2.9),yaw=60,look=(7.0,-3.2,1.6),f='talk'),(KEY,)),cam=cu('s',12,2,.68,42,up=.05,roll=-3))],[]))
two('32',p('32a',station(STN,None,(walk('i','inspector',(6.95,-3.25),-60,(5.7,-2.9,1.5),'talk'),)),cam=cu('i',-10,2,.80,42,up=.06,roll=3)),p('32b',station(STN,dict(at=(5.55,-2.35),yaw=70,look=(9.5,-.2,1.3),f='stern',R=REST,L=REST,tail=False)),(4.35,-4.55,.55),(6.4,-1.8,1.42),31,roll=-5),y=.42)
TICK_=H((.10,.44,-.02),(.0,1,.1),(0,0,1),8)
S3=dict(at=(5.3,-2.9),yaw=75,look=(6.6,-3.0,1.6),tail=False); I3=lambda f='talk',R=REST:walk('i','inspector',(6.55,-3.0),-75,(5.3,-2.9,1.45),f,R=R,L=REST)
three('33',p('33a',station(STN,dict(S3),(I3(R=TICK_),)),(5.7,-6.0,1.40),(5.95,-2.9,1.22),33,roll=-3),p('33b',station(STN,dict(S3,f='talk',**SHRUG),(I3(R=TICK_),KEY)),(7.02,-3.62,1.74),(5.55,-2.85,1.56),31,roll=4),p('33c',station(STN,None,(I3(),)),cam=cu('i',-14,-2,.70,42,up=.05,roll=-4)),y=(.38,.68))
full('34',p('34a',station(STN,dict(S3,yaw=12,look=(5.45,-6,1.42),f=dict(shock=1.2,aa=.35)),(KEY,)),cam=cu('s',5,-2,.50,40,up=.05,roll=4)))
two('35',p('35a',hall(dict(at=(-.45,0),aim=(4,0,.72),look=(4,-.05,.75),**LOW)),(2.35,-.50,1.45),(.24,1.2,1.12),22,roll=-3),p('35b',inside(NOS,dict(RS,at=(RX,HW-.66),f='talk'),refl=1),cam=cu('r',-16,-3,.60,42,up=.06,roll=5),set=dict(amb=1.2),rim=('r',)),y=.50)
def wrists(g=.12): return dict(R=H((g,.42,-.10),(0,1,.35),(-1,0,0),60),L=H((g,.42,-.10),(0,1,.35),(-1,0,0),60))
two('36',p('36a',inside(NOS,dict(DU,f='shout'),refl=1),(.25,-.70,1.52),(-.70,1.05,1.36),36,roll=5,rim=('r',)),p('36b',inside(dict(poles=()),dict(at=(0,-.2),yaw=0,look=(0,-1.2,.6),f='stern',**wrists(.10)),(cuffed,)),(.10,-1.55,1.55),(0,-.50,1.16),50,roll=-4),y=.54)
def away(S): W.board(['LAST STREET'],(3.4,-1.75,2.75),2.0,.42,.27,name='last',bg='PkK',ink='PkPaper',frame=0)
def tail_(S): W.quad([(7.38,-.95,.95),(7.38,.95,.95),(7.38,.95,1.85),(7.38,-.95,1.85)],'SbDark','rearw'); [W.ball((7.37,y,.55),.11,'SbLamp','rearl') for y in(-1.05,1.05)]
full('37',p('37a',station(dict(STN),dict(at=(3.60,-4.95),yaw=-50,look=(3.0,-9,1.35),f='stern',tail=False,clip='09_01',t0=.62,**dict(R=H((.12,.40,-.26),(0,1,.2),(-1,0,0),60),L=H((.12,.40,-.26),(0,1,.2),(-1,0,0),60))),(walk('i','inspector',(5.70,-5.15),-107,(3.60,-4.95,1.5),'talk',R=TICK_,L=REST),cuffed,tail_),train=dict(x0=7.4,x1=22,poles=(),rail=0,ads=0,off=('seat0','seat1','seat2','seat3'),ends=1)),(2.0,-5.75,.42),(5.25,-4.05,1.36),30,roll=5))
for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',1.)
for q in('1a','2a','3a','3b','3c','4a','4b'): P[q]['sky']=0.
for q in('22a',): P[q].update(lw=.9)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS={k:v for k,v in P.items() if v['s']}
if __name__=='__main__': print(' '.join(PANELS))
