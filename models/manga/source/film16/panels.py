"""CLEANING HOUSE, chapter 16: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. In the house he is on the left and what he shoots is on the right. From the kitchen and in the yard the window side is on the right and the boy on the left."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
def mk(fn,*a,**k): return lambda s:fn(*a,**k)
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
def half(*what,cut,hit,away=(1,0,.15),**k):
    """what: a person's letter, or 'T' for the thing the scene keeps in S.thing"""
    def fn(bpy,R):
        import melt; bpy.context.view_layer.update(); O=[]
        for w in what: O+=R.S.thing if w=='T' else list(R.A[w].p.parts.values())
        R.PT['hit']=tuple(hit); melt.melt(R,[o for o in O if not o.hide_render],melt.below(cut),hit,away,**k)
    return fn
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R): R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    k={'sky':0.,'exp':3.,'sexp':1.5,**k}; k['flat']={'HsPapB':.065,**k.get('flat',{})}      # the stripes of the paper at half their tone: Ken, round 3
    P[id]=dict(s='X',t=0.,set={**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fn) if f]),**k); return id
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

# ------------------------------------------------------------------ cover, and what he kept
def gunhand(s): s.shoot('h')
def dust(k='h',side='Left',**q): return lambda s:H.duster(held(s,k,side,(0,0,0),q.get('turn',0),q.get('tilt',18)),1.15)
RAISE=A_((.36,.20,.16),(-.1,.5,.9),(-1,0,0),62)
full('00',p('0a',lambda s:(h_(s,(0,0),14,look=(.3,-4,1.55),f='stern',R=A_((.36,.22,.10),(.15,.25,1),(-1,0,0),62),L=A_((.42,.22,-.16),(.1,.2,1),(-1,0,0),62),gun=1),dust()(s),light(s)),(.15,-3.5,1.22),(.0,0,1.25),66,ground='red',halo=9,roll=-3,fgx=('duster','feather')))
# ------------------------------------------------------------------ why he hangs up his hat (Ken's words, December 31, 2026)
ME=dict(kind='bare'); PEG=(1.62,1.66); HAT0=dict(at=(1.44,1.52,1.72),dir=(.8,.5,.1),palm=(0,0,-1),grip=40,pole=(.2,.6,-.8),world=1)
bare=lambda s:H.stand(coat=0,hat=0)
OP=dict(st=0,vase=1); HE=dict(at=(.86,1.22),yaw=62,look=(2.5,1.0,1.62)); SHE=dict(at=(2.55,1.02),yaw=-62,look=(.9,1.2,1.66))
HATLOW=A_((.10,.40,-.02),(-.5,.8,.1),(0,0,-1),40)
full('01',p('1a',room(bare,on(h_,**HE,**ME,f='talk',L=HAT0),on(w_,**SHE,f='talk',R=A_((.24,.34,-.04),(.2,.8,.5),(-.2,.2,1),8)),hatin(off=(0,0,-.03)),pic=0,**OP),(1.50,-3.1,1.25),(1.66,1.2,1.38),45,roll=-3))
three('02',p('2a',room(bare,on(h_,**HE,**ME,f='talk',L=HAT0),**OP),cam=cu('h',-14,2,.95,42,up=.05,roll=3)),p('2b',room(bare,on(w_,**SHE,f='half'),**OP),cam=cu('w',14,2,.85,42,up=.05,roll=-3)),p('2c',room(bare,on(h_,(.86,1.22),10,look=(.95,.2,1.05),**ME,f='half',R=A_((.02,.42,.02),(-.7,.6,.2),(-.2,.5,.7),62),L=A_((.30,.10,-.42),(.1,.4,-1),(-1,0,0),40),gun=1),**OP),(.75,-.70,1.45),(.98,1.1,1.42),38,roll=-3),y=(.36,.66))
def three_heaps(s):
    for i,x in enumerate((-1.25,0,1.25)): PK.pile((x,0),.46,.34,430,.0105,4,seed=8+i)
    H.drops(Tr((-1.25,-.06,.42))@Ry(10),1.35); H.cap(Tr((.0,-.04,.42))@Rx(12)@Ry(-8),1.65)
    import deli as D; o=D.cane(); o.matrix_world=Tr((1.40,-.06,.86))@Ry(14)@Matrix.Scale(.60,4); light(s)
page('03',(.37,.32,[p('3a',room(lambda s:mirror(s,-.55,1.30),on(h_,(-.62,.72),158,look=(-.52,2.0,1.62),kind='bare',tail=False,L=HIP,R=HIP),cab=0,vase=0,st=0,pic=0,clock=None),(.62,-1.30,1.58),(-.45,1.15,1.40),36,fn=reflect,roll=3)],[]),(.64,.68,[p('3b',three_heaps,(0,-3.4,1.05),(0,0,.60),31,ground='black',halo=9,fgx=('icap','dbot','dcap','deye','cane'))],[]),(1,1,[p('3c',room(bare,on(w_,**SHE,f='talk'),**OP),cam=cu('w',26,-16,.78,40,up=.06,side=-.20,roll=4))],[]))
three('04',p('4a',room(bare,on(h_,(.86,1.22),34,look=(1.1,.3,1.25),**ME,f='half',R=A_((.08,.44,-.02),(-.5,.8,.1),(0,0,1),40),L=A_((.08,.44,-.02),(-.5,.8,.1),(0,0,1),40)),hatin(off=(-.06,-.06,.03)),**OP),(1.0,-.80,1.45),(.66,1.1,1.40),34,roll=3),p('4b',room(bare,on(w_,**SHE,f='wide'),**OP),cam=cu('w',-20,8,1.15,42,up=.0,side=.16,roll=-3)),p('4c',room(bare,on(h_,**HE,**ME,f='half'),**OP),cam=cu('h',16,-6,.62,42,up=.06,side=-.10,roll=4)),y=(.36,.66))
HATUP=dict(at=(1.50,1.52,1.84),dir=(.7,.6,.3),palm=(0,0,-1),grip=40,pole=(.2,.6,-.8),world=1)
three('05',p('5a',room(bare,on(h_,(1.02,1.12),52,look=(1.62,1.66,1.86),**ME,f='half',L=HATUP),hatin(off=(.03,-.03,-.02)),rug=None,st=0),(1.05,-1.05,1.42),(1.30,1.4,1.60),42,roll=-4),p('5b',room(on(h_,(.72,1.02),-14,look=(1.5,-1.5,1.5),R=HIP,L=HIP,f='half'),rug=None),(1.30,-1.85,1.30),(1.10,1.4,1.52),40,roll=3),p('5c',room(on(h_,(2.0,-.2),10,look=(1.55,-1.2,1.30),f='half',R=A_((.02,.42,.10),(-.7,.6,.2),(-.2,.5,.7),62),gun=1),st=0,pic=0),(1.78,-1.66,1.52),(1.98,-.3,1.50),37,roll=-3),y=(.31,.60))
full('06',p('6a',room(on(h_,(-1.2,.1),12,look=(-.9,-4,1.5),f='stern',L=RAISE,R=HIP),dust()),(-.84,-1.72,1.34),(-1.10,.1,1.70),38,roll=4))
# ------------------------------------------------------------------ she goes to work
DOOR=(.62,1.62); OUT=dict(door=78); SW=dict(look=(-.7,.75,1.55)); HD=((-.75,.55),55); JAR=(-2.08,1.88)
page('07',(.28,.24,[p('7a',room(on(w_,DOOR,-40,**SW,f='talk'),**OUT),cam=cu('w',14,2,1.05,42,up=.02,roll=-3))],[]),(.54,.58,[p('7b',room(on(h_,*HD,look=(.6,1.6,1.55),f='smile')),cam=cu('h',-16,2,.95,40,up=.05,side=.17,roll=3))],[]),(1,1,[p('7c',room(on(w_,DOOR,-40,**SW,f='stern'),**OUT),cam=cu('w',4,2,.72,42,up=.05,roll=-3)),p('7d',room(jar=2),(-2.02,1.20,1.36),(-2.035,1.88,1.185),38,roll=-4)],[(.44,.40)]))
# ------------------------------------------------------------------ the vase
VP=Tr(H.VASE); FL=(-1.52,1.02); HB=dict(at=(-.92,1.36),yaw=150)      # he is to the right of the vase, so it goes over to the left, and that is where it lies
def tiltvase(a): return lambda s:setattr(s,'thing',H.vase(Tr(H.VASE)@Ry(a)))
def shard(**k): return lambda s:setattr(s,'thing',H.shards(FL,1.45,**k))
REACH=dict(at=(-.50,1.76,1.74),dir=(.0,.5,1.),palm=(-1,0,0),grip=62,pole=(.6,.2,-.8),world=1)
def falling(s): H.vase(Tr((-1.38,1.40,.86))@Ry(-112)@Rx(16)); s.PT.update(b0=(-1.46,1.40,.86),b1=(-1.18,1.62,1.42))
three('08',p('8a',room(on(h_,(-1.75,1.00),14,look=(-1.25,.2,1.62),f='half',L=A_((.50,.20,.02),(.25,.2,1),(-1,0,0),62)),dust(),st=0),(-1.25,-.85,1.46),(-1.42,1.1,1.66),34,roll=-3),p('8b',room(on(h_,(-.92,1.36),150,z=.05,look=(-.36,2.1,2.05),R=REACH,lean=(6,0),tail=False),tiltvase(-20),dust('h','Right'),vase=0,st=0),(-.95,-1.25,1.20),(-1.02,1.6,1.50),36,roll=4),p('8c',room(on(h_,(-.92,1.36),150,z=.05,look=(-.36,2.1,2.05),R=REACH,lean=(6,0),tail=False),falling,vase=0,st=0),(-1.42,-.30,.95),(-1.43,1.4,.86),34,roll=-5),y=(.28,.60))
page('09',(.37,.33,[p('9a',room(shard(),vase=0,st=0,rug=None),(FL[0],-.35,.62),(FL[0],1.05,.10),36,roll=5)],[]),(1,1,[p('9c',room(shard(),on(h_,(-.52,1.02),-88,aim=(FL[0],FL[1],.05),look=(FL[0],FL[1],.05),f='shout',tail=False),lambda s:s.PT.update(fly=(FL[0],FL[1],.10)),vase=0,st=0,rug=None),(-1.62,-1.00,.62),(-.99,1.0,.92),31,roll=5)],[]))      # crash, and the gun goes off: no face in between
def vheap(s): PK.pile(FL,.36,.26,380,.0085,5); H.flowers_on((FL[0],FL[1]-.05,.26))
BIG=lambda s:(PK.pile(FL,.36,.26,420,.0085,5),H.flowers_on((FL[0],FL[1]-.05,.26)))
GUNDOWN=A_((.10,.42,-.26),(.0,.55,-.8),(-1,.1,0),62)
JB=(-2.08,1.85)      # the gun goes straight down into the middle of the jar, half of it in already
def jarhand(a):
    import actor as X; return X.blade_hand(V((JB[0]-.074,JB[1],1.43)),V((1,0,0)),V((0,0,-1)),grip=62,pole=V((-.5,-.6,-.5)))
def nofeel(s): s.A['h'].p.parts['feelers'].hide_render=True      # nothing in front of the hand
page('10',(.58,.54,[p('10a',room(vheap,on(h_,(-.72,1.10),-74,look=(FL[0],FL[1],.2),f='oh',lean=(26,0),R=GUNDOWN,L=SIDE,gun=1,tail=False),vase=0,st=0,rug=None),(-1.95,-.25,.42),(-1.12,1.05,.88),26,roll=-5)],[]),(1,1,[p('10b',room(vheap,on(h_,(-2.44,1.63),74,look=(FL[0],FL[1],.2),f='half',R=jarhand,gun=1),nofeel,mk(H.jar,Tr((-2.08,1.88,H.CZ))@Rz(38)),vase=0,st=0,pic=0,jar=0),(-1.50,1.22,1.70),(-2.065,1.85,1.345),56,roll=-3),p('10c',room(vheap,on(h_,(-2.25,.85),20,look=(-1.3,-.6,.0),f=dict(shock=.6)),vase=0,st=0,jar=3),cam=cu('h',-34,-14,.70,42,up=.05,roll=4))],[(.52,.56)]))
# ------------------------------------------------------------------ under the rug
FH=lambda at,r=.30,h=.20,n=300,rad=.0085,seed=3,meat=4:mk(PK.pile,at,r,h,n,rad,meat,seed)
def sweep(s): a,b=s.A['h'].grip('Right',0).translation,s.A['h'].grip('Left',0).translation; H.broom(tuple(a),tuple(V((-2.42,-.30,.26))))
def bristles(s): g=s.A['h'].grip('Right',0).translation; H.broom(tuple(g+V((.05,0,.52))),tuple(g+V((-.10,0,-.86))))
three('11',p('11a',room(on(h_,(-2.62,.55),14,look=(-1.9,-1.2,.2),f='stern',R=A_((.34,.34,.06),(-.2,.9,.2),(-1,0,0),62)),bristles,vase=0,st=0,jar=3),(-2.55,-.95,1.42),(-2.40,.6,1.44),33,roll=-4),p('11b',room(on(h_,(-3.12,-.18),88,look=(-2.0,-.5,.2),lean=(34,0),R=A_((.02,.36,-.02),(-.6,.6,-.3),(-.4,-.2,.5),62),L=A_((.06,.42,-.30),(-.5,.7,-.3),(-.3,.3,.8),62)),FH((-2.02,-.32),.26,.18),sweep,rug=dict(flip=.95),vase=0,st=0,jar=3),(-1.62,-2.50,.95),(-2.30,-.1,.74),29,roll=4),p('11c',room(on(h_,(-1.25,.15),16,z=.10,look=(-.9,-.9,.1),f='smile',R=HIP,L=HIP),bump=.13,rug=dict(ends=3),vase=0,st=0,jar=3),(-.80,-3.75,1.45),(-1.02,0,.90),31,roll=-3),y=(.32,.67))
# ------------------------------------------------------------------ somebody follows him
VC=(-.55,-.25); VH=dict(at=(-2.35,-.10),yaw=-70)
def vac(hose=1,at=VC,yaw=-86):
    def g(s):
        a=s.A.get('h'); b=a.grip('Right',0).translation if a else V((-2.5,-.3,1)); s.thing=H.vacuum(Tr((*at,.0))@Rz(yaw),1.25,[(-1.25,-.55,.25),(-1.75,-.40,.55),tuple(b)] if hose else None)
        if hose: H.wand(tuple(b),(-3.05,-.75,.05))
    return g
RV0=dict(rug=dict(bump=.13,ends=3),vase=0,st=0); RV=dict(jar=3,**RV0)      # his gun is in the cookie jar until he says back off
inhand=lambda s:H.wand(tuple(s.A['h'].grip('Right',0).translation+V((.03,0,.10))),(-2.75,-.85,.05))
WANDH=A_((.12,.38,-.20),(-.2,.9,-.3),(-1,0,0),62)
three('12',p('12a',room(on(h_,**VH,look=(-3.6,-1,.6),R=WANDH),vac(),**RV),(-1.4,-3.35,1.40),(-1.62,-.1,.92),30,roll=-3),p('12b',room(on(h_,**VH,look=(-3.6,-1,.6),R=WANDH),vac(),**RV),(-1.85,-.95,.55),(-.62,-.24,.27),36,roll=4),p('12c',room(on(h_,(-2.35,-.10),55,R=WANDH,hand='Left',aim=(-.6,-.25,.35),look=(-.6,-.25,.3),f='stern'),inhand,**RV0),(-.95,-.95,.70),(-2.2,-.1,1.44),32,roll=-6),y=(.36,.66))
GUNLOW=A_((.30,.16,-.36),(.1,.5,-.8),(-1,0,0),62)
def strands(s,n=15):
    """noodles from his fist, over the floor, into the heap: what the hose has become"""
    import melt,numpy as np; from scipy.interpolate import CubicSpline; g=s.A['h'].grip('Right',0).translation; rg=np.random.default_rng(3); A=[]
    for i in range(n): e=rg.normal(0,1,(5,3)); P=np.array([g+V((0,0,-.05)),g+V((.12,-.06,-.16)),(-1.45,-.52,.10),(-1.05,-.42,.05),(VC[0]-.12,VC[1],.16)])+e*np.array([.006,.022,.05,.06,.07])[:,None]; P[:,2]=np.maximum(P[:,2],.02); A.append(CubicSpline([0,.12,.55,.75,1],P)(np.linspace(0,1,44)))
    for i in range(5): e=rg.normal(0,.03,3); A.append(np.linspace(np.array(g)+[0,0,.02],np.array(g)+[e[0],e[1],-.24-.05*i],44)+np.sin(np.linspace(0,7,44))[:,None]*.012)
    melt.tubes(A,.0105)
VHEAP=FH(VC,.44,.32,460,.0095)
HOLDS=A_((.10,.42,-.06),(-.3,.9,.3),(-1,0,0),62)
page('13',(.40,.36,[p('13a',room(vac(),on(h_,(-2.35,-.10),86,R=WANDH,hand='Left',aim=(VC[0],VC[1],.30),look=(VC[0],VC[1],.2),f='shout',tail=False),lambda s:s.PT.update(fly=(VC[0]-.30,VC[1],.32)),**RV0),(-1.15,-2.05,.70),(-1.50,-.15,.92),25,roll=-6)],[]),(.66,.70,[p('13b',room(on(h_,(-2.35,-.10),68,look=(-1.6,-.5,.9),f='half',R=HOLDS,L=GUNLOW,hand='Left',gun=1),VHEAP,strands,**RV0),(-1.45,-2.15,1.34),(-1.74,-.1,1.30),33,roll=4)],[]),(1,1,[p('13c',room(on(h_,(-2.35,-.10),70,look=(-1.0,-.5,.2),f='half'),**RV0),cam=cu('h',-24,-2,.82,40,up=.05,side=.10,roll=5)),p('13d',room(on(h_,(-1.55,-.18),82,look=(-.55,-.45,.45),f='stern',R=A_((.40,.30,-.20),(-.3,.9,.3),(-1,0,0),62),L=A_((.46,.26,-.20),(.2,.5,.9),(-1,0,0),62),hand='Left',gun=1),VHEAP,strands,pic=0,**RV0),(.34,-.92,.50),(-1.34,-.16,.90),29,roll=-5)],[(.42,.38)]))
# ------------------------------------------------------------------ a man in a hat, and a fly
SH=dict(at=(-.62,.95),yaw=78); ST=(1.55,1.62,1.36); R2=dict(rug=dict(bump=.13,ends=3),vase=0,jar=1); FX_=(1.47,1.40)
def flyon(k=1.5,x=FX_[0],z=FX_[1]):
    def g(s):
        bpy.context.view_layer.update(); hit,q,n,_,o,_=bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(),V((x,.6,z)),V((0,1,0))); q=q if hit else V((x,1.5,z)); H.fly(Tr(q+V((0,-.018*k,0)))@Rz(12)@Ry(-24),k); s.PT['fl']=tuple(q)
    return g
GUNUP=A_((.24,.24,.20),(-.1,.25,1),(-1,0,0),62)
three('14',p('14a',room(VHEAP,**R2),(1.28,.42,1.20),(1.62,1.66,1.56),34,roll=-6),p('14b',room(VHEAP,on(h_,**SH,look=(1.5,1.4,1.6),f='stern',R=GUNUP,gun=1,tail=False),**R2),cam=cu('h',-24,-8,1.00,40,up=.06,side=.0,roll=6)),p('14c',room(VHEAP,flyon(1.02),**R2),(1.36,.86,1.44),(1.52,1.5,1.41),40,roll=-4),y=(.33,.68))
full('15',p('15a',room(VHEAP,on(h_,(-.45,.32),66,aim=ST,look=ST,f='shout',tail=False),flyon(.83,1.60,1.44),lambda s:s.PT.update(fly=ST),**R2),(2.62,.86,1.26),(.55,1.12,1.42),24,roll=-7))
def standin(s): s.thing=[o for o in H.stand(s=s,hat=0) if not o.hide_render]; H.fedora((1.45,1.42,2.02),(-24,20,-30),1.05); H.fly(Tr((1.18,1.40,1.80))@Ry(-40),1.15)
def sheap(s): PK.pile((1.62,1.45),.46,.40,520,.0105,5); s.PT['hat']=(1.62,1.40,.55); H.fedora((1.62,1.42,.46),(-14,8,-25),1.05)
three('16',p('16a',room(standin,st=0,**R2),(.95,-.75,1.20),(1.55,1.6,1.42),28,fn=half('T',cut=1.10,hit=(1.55,1.55,1.30),away=(1,.1,.2),n=520,fly=80,rad=.0105,fl=(.2,.6),lid=.12),roll=6),p('16b',room(on(h_,(.25,1.25),70,look=(1.6,1.5,.4),tail=False),sheap,st=0,**R2),(1.9,-.75,.55),(.88,1.35,1.08),25,roll=-4),p('16c',room(on(h_,(.25,1.25),50,look=(1.3,.2,.6),f='half',lean=(8,0)),st=0,**R2),cam=cu('h',4,-4,.85,42,up=.05,roll=4)),y=(.36,.68))
# ------------------------------------------------------------------ she comes home
HILL=.66; R3=dict(rug=dict(bump=HILL,ends=12),vase=0,st=0,jar=3,clock=(5,0)); TOP=(-1.25,.10); ZT=HILL*.93
def hatpeg(s): H.fedora((-1.55,1.88,H.CZ+.02),(0,0,-20),1.0)
two('17',p('17a',room(on(h_,TOP,20,z=ZT+.0,look=(-1,-.6,.4),f='stern',lean=(10,0),R=UPH,L=UPH),hatpeg,**R3),(-.74,-3.1,1.30),(-1.12,.1,1.30),31,roll=-4),p('17b',room(on(h_,TOP,66,z=ZT,look=(.55,2.1,1.5),f='wide',R=SIDE,L=SIDE),hatpeg,**R3),(-.75,-2.0,1.75),(-.42,1.0,1.55),26,roll=4),y=.50)
CV=dict(door=78,**R3); HX=dict(at=TOP,yaw=50,z=ZT,look=(.4,1.2,1.5)); WX_=dict(at=(.42,1.12),yaw=-48)
three('18',p('18a',room(on(h_,**HX,f='talk'),on(w_,**WX_,look=(-1.4,1.8,1.1),f='talk'),hatpeg,**CV),(-.1,-2.5,1.55),(-.42,.8,1.50),29,roll=-3),p('18b',room(on(h_,**HX,tail=False),on(w_,**WX_,look=(-1.1,.0,.3),f='talk'),**CV),(.15,-2.75,.42),(-.52,.6,1.50),27,roll=4),p('18c',room(on(h_,**HX,f='half'),**CV),cam=cu('h',6,-6,.75,42,up=.05,roll=-3)),y=(.36,.70))
P19=p('19a',room(on(w_,**WX_,look=(-1.2,.1,2.1),f='talk'),**CV),cam=cu('w',12,2,.85,42,up=.05,roll=3))
# ------------------------------------------------------------------ dinner for the boss
CK=dict(at=(0,.72),yaw=0); STIR=A_((-.02,.46,-.22),(-.2,.9,-.4),(-.6,0,-.6),62); GOO=(0,-.10,1.0)
def spat(side='Left'):
    def g(s): a=s.A['h'].grip(side,0).translation; b=V((.02,.02,H.SZ+.10)); H.rods([(a+(a-b).normalized()*.10,b,.011)],'HsWood','spoon',10); H.ball(b,(.09,.06,.03),'HsWood','spoon')
    return g
def saucing(s):
    """a big spoon over the roast, and the red sauce that runs off it"""
    a=s.A['h'].grip('Left',0).translation; b=V((.02,-.02,H.SZ+.30)); H.rods([(a+(a-b).normalized()*.10,b,.013)],'HsWood','spoon',10); H.ball(b,(.13,.09,.05),'HsWood','spoon'); H.base.tube([tuple(b+V((-.03,-.03,.0))),tuple(b+V((-.04,-.05,-.07))),(-.02,-.07,H.SZ+.155)],[.020,.014,.018],H.m('PkR'),12,'sauce'); H.ball((-.01,-.06,H.SZ+.142),(.19,.12,.045),'PkR','sauce')
    for x,y,l in((-.07,-.10,.06),(.04,-.112,.08),(.08,-.09,.05)): H.rods([((x,y,H.SZ+.135),(x,y-.012,H.SZ+.135-l),.011)],'PkR','sauce',8)
CARD=lambda s:H.card(Tr((-.02,.02,H.SZ+.02))@Rx(-12),[('ROAST',.090,0),('COOK ONE HOUR.',.052,0),('NOT ONE MINUTE MORE.',.046,1)])
KD=H.KID; KS=lambda pose='stand',yaw=10,at=KD:lambda s:s.A.update(k=H.kid(pose,at,yaw))
three('19',P19,p('19b',kit(on(h_,**CK,look=(0,-1.5,1.2),L=STIR),on(w_,(1.10,.95),-52,look=(0,.7,1.6)),spat(),mk(H.pan)),(.45,-2.7,1.55),(.12,.7,1.22),29,roll=-3),p('19c',kit(CARD),(-.02,-1.0,1.36),(-.02,.0,1.17),36,roll=3),y=(.32,.68))
BALL0=mk(H.toyball,(KD[0]-.62,KD[1]-.45,.13))
FN=-4.2      # where he comes over the fence
OVER=lambda pose,y,yaw,z:lambda s:s.A.update(k=H.kid(pose,(FN,y),yaw,z))
page('20',(.27,.23,[p('20a',kit(mk(H.pan)),(.38,-.95,1.42),(.05,-.04,.98),38,roll=-4)],[]),(.60,.64,[p('20b',yard(OVER('climb',12.20,8,.40),cans=None),(FN+.35,9.75,1.16),(FN-.02,12,1.10),64,roll=-4),p('20c',yard(OVER('lower',11.74,186,.20),cans=None),(FN+.55,9.45,.95),(FN+.02,12,.80),64,roll=4)],[(.52,.48)]),(1,1,[p('20d',kit(KS('walk',-72,(-2.05,6.25)),mk(H.toyball,(-2.95,6.0,.13)),mk(H.pan)),(-.86,.55,1.62),(-2.10,3.9,1.12),52,roll=-3)],[]))
page('21',(.42,.46,[p('21a',kit(on(h_,(-.42,1.18),196,look=(-2.6,6,1),tail=False),KS('stand',-40),BALL0,mk(H.pan)),(-.30,-.10,1.70),(-1.10,2.05,1.50),36,roll=3)],[]),(.72,.68,[p('21b',kit(on(w_,(1.0,1.05),-40,look=(-.6,.9,1.6),f='talk')),cam=cu('w',10,0,.95,42,up=.03,side=-.12,roll=-4))],[]),(1,1,[p('21c',yard(KS('walk',-82,(KD[0]+.55,KD[1])),mk(H.toyball,(KD[0]-.75,KD[1]-.10,.13)),cans=None),(KD[0]-.10,KD[1]-3.0,.75),(KD[0]-.05,KD[1],.58),33,roll=-3)],[]))
HITP=(-3.52,6.60,.50)
def crash(s):
    H.dent(H.CAN,HITP,tilt=16); H.can((H.CAN[0]-.95,H.CAN[1]+.45)); H.clid(Tr((H.CAN[0]-.10,H.CAN[1]-.12,1.32))@Rx(38)@Ry(-28)); n=set(bpy.data.objects); H.toyball((0,0,0),.17); bpy.context.view_layer.update(); d=(V((*H.CAN,HITP[2]))-V(HITP)).normalized(); Q=d.to_track_quat('Z','Y').to_matrix().to_4x4()
    for o in set(bpy.data.objects)-n: o.matrix_world=Tr(HITP)@Q@Matrix.Diagonal((1.12,1.12,.70,1))@Q.inverted()@o.matrix_world
    s.PT.update(b0=HITP,b1=tuple(V((KD[0]+.05,KD[1],.30))),br=(HITP[0],HITP[1],HITP[2]+.17))
page('22',(.36,.32,[p('22a',kit(on(h_,**CK,look=GOO,f='smile',L=A_((.02,.44,-.02),(-.2,.9,-.2),(-.6,0,-.6),62)),saucing,mk(H.pan)),(.42,-1.55,1.42),(-.12,.45,1.24),33,roll=-3)],[]),(.76,.80,[p('22b',yard(crash,KS('kick',-125,(KD[0]+.10,KD[1]-.05)),cans=None),(-4.05,4.75,.42),(-3.12,6.5,.66),26,roll=8)],[]),(1,1,[p('22c',kit(on(h_,**CK,look=(0,-2,1.5),f='shock')),cam=cu('h',0,0,.46,44,up=.10,roll=3))],[]))
AT=(-1.72,3.6,1.12)
WALLIN=lambda s:H.quad([(-4,1.2,0),(2,1.2,0),(2,1.2,2.9),(-4,1.2,2.9)],'HsWood','inside')
full('23',p('23a',yard(WALLIN,on(h_,(-1.02,1.84),194,aim=AT,look=AT,f='shout',lean=(20,0),L=A_((.42,.34,-.22),(.2,.6,-.5),(0,0,-1),20),ext=.56,tail=False),lambda s:s.lamp((-1.6,4.2,2.2),(-1.05,1.9,1.5),70,1.),cans=None),(-1.52,2.98,1.13),(-1.12,2.0,1.50),18,roll=-10))
BU=(-2.12,4.72,1.02)
def bul(at,d,k=.10):
    def g(s): b=H.base.lathe([(0,-.55),(.24,-.55),(.24,.12),(.21,.32),(.13,.50),(0,.58)],H.m('PkR'),32,'bullet',None); b.matrix_world=Tr(at)@V(d).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4); s.PT.update(b0=tuple(at),b1=tuple(V(at)-V(d).normalized()*1.7),br=(at[0],at[1],at[2]+.22*k))
    return g
KH=(KD[0]+.05,KD[1]-.12,.72)
GUN23=(-1.16,2.47,1.43)      # where the muzzle is on page 23
def shotline(s):
    """the bullet on the line from his gun to the boy"""
    a,b=V(GUN23),V(KH); d=(b-a).normalized(); at=b-d*.95; bul(tuple(at),d,.15)(s); s.PT.update(gun=GUN23,fly=tuple(a+(b-a)*1.05),k=(KD[0],KD[1],1.12))
two('24',p('24a',yard(WALLIN,KS('up',-42),on(h_,(-1.02,1.84),194,aim=AT,look=AT,f='shout',lean=(20,0),ext=.56,tail=False),shotline,cans=None),(-4.35,6.35,.86),(-2.35,5.15,.96),27,roll=-5),p('24b',yard(KS('aw',-55),lambda s:s.PT.update(k=(KD[0],KD[1],1.10)),cans=None),(-4.45,5.25,.95),(KD[0]-.34,KD[1]+.25,.70),34,fn=half('k',cut=.74,hit=KH,away=(-.5,.85,.1),n=330,fly=80,rad=.0105,fl=(.3,.8),lid=.10),roll=4),y=.52)
def heap(k=1.,tie=1,at=KD):
    def g(s):
        PK.pile(at,.46*k,.34*k,520,.0105*k,5,seed=8); s.PT['heap']=(at[0],at[1],.42*k)
        if tie: H.tie(Tr((at[0]-.10*k,at[1]-.02 if tie==1 else at[1]+.16*k,.47*k))@Rz(0 if tie==1 else 180)@Rx(-52),1.9*k)
    return g
LITIN=lambda s:(H.quad([(-4,.55,0),(2,.55,0),(2,.55,2.9),(-4,.55,2.9)],'HsTrim','inside'),s.lamp((-1.4,4.2,2.2),(-1.15,1.9,1.5),60,1.))
page('25',(.50,.46,[p('25a',yard(LITIN,on(h_,(-1.42,1.70),196,look=(-2.65,6.1,.2),f='oh',tail=False),on(w_,(-.86,1.52),58,look=(.4,.75,1.35),f='oh',tail=False),cans=None),(-1.75,5.2,1.50),(-1.15,1.9,1.60),92,roll=3)],[]),(.76,.80,[p('25b',kit(on(h_,(-.62,1.05),20,look=(1.0,.6,1.55),f='talk')),cam=cu('h',-14,0,.95,42,up=.05,side=.10,roll=-3))],[]),(1,1,[p('25c',kit(mk(H.pan,burnt=1)),(.38,-.95,1.42),(.05,-.04,1.02),38,roll=4)],[]))
def bell(s): H.cube((.74,1.42,1.5),(.16,.16,3.2),'HsTrim','post',bevel=0); H.cube((.655,1.40,1.36),(.03,.10,.15),'HsSteel','bellp',bevel=.01); H.ball((.635,1.40,1.36),(.03,.055,.055),'PkR','bellb')
page('26',(.44,.40,[p('26a',kit(on(w_,(1.0,1.05),-40,look=(-.6,.9,1.6),f='wide')),cam=cu('w',-16,2,.92,40,up=.13,roll=3)),p('26b',kit(on(h_,(-.62,1.05),34,look=(1.0,.6,1.55),f='squint')),cam=cu('h',14,-4,.86,40,up=.13,side=.04,roll=-4))],[(.50,.54)]),(1,1,[p('26d',front(on(c_,(-.02,2.35),8,clip='16_15',t0=1.0,look=(.2,-1,1.45),f='smile',R=A_((.16,.34,-.02),(-.2,.9,.3),(-1,0,0),52)),lambda s:KET(s)),(.42,-.15,1.02),(.05,2.3,1.16),33,roll=-3)],[]))
# ------------------------------------------------------------------ dinner
def dine(h={},w={},c={},food=1,x=(),only='hwc',ck=(6,15)):
    def g(s):
        T=H.TAB; K=dict(h=('husband',CHAIRS[0]),w=('salandra',CHAIRS[1]),c=('moray',CHAIRS[2])); Q=dict(h=h,w=w,c=c)
        for k in only:
            kind,(a,y)=K[k]; d={**dict(look=(T[0],T[1],1.3),R=FORK,L=TABLE,face='calm'),**Q[k]}; d['face']=E(d['face']); fk=d.pop('fork',5); a_=s.sit(k,kind,Tr((*a,0))@Rz(y),0,.02,.56,feet=((.10,-.32,0),(.10,-.32,0)),**d)
            if fk: H.fork(held(s,k,'Right',(0,-.02,.0),0,52),1.35,fk,seed=ord(k))
        if food:
            for i,(a,y) in enumerate(CHAIRS): d=V((T[0]-a[0],T[1]-a[1],0)).normalized(); q=V((*T,0))-d*.47; H.plate((q.x,q.y,H.TZ+.002),seed=3+i,h=.055,k=.80)
        if food: H.plate((T[0],T[1]-.02,H.TZ+.002),k=1.85,h=.075,seed=8,n=420)      # one big plate in the middle, and everybody's own little portion of it
        if 'c' in only: H.ketchup(Tr((T[0]+.33,T[1]+.27,H.TZ)),1.)
        [H.glass((T[0]+a,T[1]+b,H.TZ)) for a,b in((-.36,.30),(.44,-.28),(-.40,-.28))]; [f(s) for f in x]
    return room(g,hatpeg,table=1,**{**R3,'clock':ck})
ASIDE=A_((.27,.32,.02),(-.2,.6,.8),(-.3,.2,.9),50)
UPF=A_((.06,.34,.18),(-.6,.5,.7),(-.3,.2,.9),50)
OUTL=(1.7,-4.5,1.25)
KET=lambda s:H.ketchup(held(s,'c','Right',(0,0,-.10)),1.35)
two('27',p('27a',room(on(c_,(.62,1.72),-28,look=(-.4,.7,1.6),f='talk',R=A_((.12,.36,.02),(-.2,.9,.3),(-1,0,0),52)),on(w_,(-.42,.95),140,look=(.6,1.7,1.6)),KET,hatpeg,door=78,**{**R3,'clock':(6,0)}),(-.65,-1.9,1.50),(.15,1.4,1.38),33,roll=3),p('27b',room(on(c_,TOP,34,z=ZT-.03,look=(-.6,-1.2,.1),f='wide',lean=(6,9),clip='37_01',t0=.62,R=A_((.50,.14,.10),(1,.3,.2),(0,-.4,.9),52),L=A_((.52,.10,.16),(1,.1,.3),(0,0,-1),6)),on(h_,(.55,1.15),-30,look=(-1.0,.0,1.0),f='wide',R=SIDE,L=SIDE),on(w_,(1.15,1.35),-34,look=(-1.0,.1,1.6),f='smile'),KET,hatpeg,**{**R3,'clock':(6,0)}),(-.60,-2.85,1.45),(-.66,.5,1.42),30,roll=-6),y=.42)
full('28',p('28a',dine(),(2.95,-3.15,1.68),(1.66,-.30,.98),36,roll=-3))
def tiefork(s,k=1.55):
    M=held(s,'w','Right',(0,-.02,0),0,20); q=M@V((0,0,.11*1.35)); H.tie(Tr(q+V((0,0,.0)))@Rz(s.A['w'].d['yaw']+TF[0]),k); s.PT['tie']=tuple(q-V((0,0,.13)))
TF=[-20]
SHOWF=A_((.04,.42,.12),(-.5,.6,.6),(-.3,.2,.9),50)
def wtie(s): H.fork(held(s,'w','Right',(0,-.02,0),0,20),1.35,0); tiefork(s)
page('29',(.36,.32,[p('29a',dine(h=dict(face='talk',look=(1.95,.3,1.4))),cam=cu('h',14,0,.85,42,up=.04,roll=4))],[]),(1,1,[p('29b',dine(w=dict(face='talk',R=SHOWF,fork=0,look=(2.0,.2,1.4)),x=(wtie,)),cam=cu('w',-20,0,1.12,42,up=-.06,side=.10,roll=-3))],[]))
# the two of them, each other's mirror image: he looks out to the left, the Chief to the right
page('30',(1,1,[p('30a',dine(h=dict(face='wide',look=(1.95,-.2,1.22),R=TABLE,fork=0)),cam=cu('h',52,0,.44,48,up=.05,side=.03,roll=4)),p('30b',dine(c=dict(face='wide',R=TABLE,fork=0,look=(1.95,-1.6,1.22))),cam=cu('c',-52,0,.44,48,up=.04,side=-.03,roll=-4))],[(.53,.47)]))
full('31',p('31a',dine(c=dict(face='talk',look=(1.95,-3.4,1.45),R=ASIDE,fork=7),h=dict(face='chew',look=(2.05,.45,1.05)),w=dict(face='calm',look=(1.95,.2,1.4),R=FORK)),(1.95,-2.10,1.12),(1.95,.5,1.36),25,roll=3))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
