"""HOUSE SPECIAL, chapter 16: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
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
    k={'sky':0.,'exp':3.,'sexp':1.5,**k}; P[id]=dict(s='X',t=0.,set={**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fn) if f]),**k); return id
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
full('01',p('1a',room(bare,on(h_,**HE,**ME,L=HAT0),on(w_,**SHE,f='talk',R=A_((.24,.34,-.04),(.2,.8,.5),(-.2,.2,1),8)),hatin(off=(0,0,-.03)),pic=0,**OP),(1.50,-3.1,1.25),(1.66,1.2,1.38),45,roll=-3))
three('02',p('2a',room(bare,on(h_,**HE,**ME,f='talk',L=HAT0),**OP),cam=cu('h',-14,2,.95,42,up=.05,roll=3)),p('2b',room(bare,on(w_,**SHE,f='half'),**OP),cam=cu('w',14,2,.85,42,up=.05,roll=-3)),p('2c',room(bare,on(h_,(.86,1.22),10,look=(.95,.2,1.05),**ME,f='half',R=A_((.02,.42,.02),(-.7,.6,.2),(-.2,.5,.7),62),L=A_((.30,.10,-.42),(.1,.4,-1),(-1,0,0),40),gun=1),**OP),(.75,-.70,1.45),(.98,1.1,1.42),38,roll=-3),y=(.36,.66))
def three_heaps(s):
    for i,x in enumerate((-1.25,0,1.25)): PK.pile((x,0),.46,.34,430,.0105,4,seed=8+i)
    H.drops(Tr((-1.25,-.06,.42))@Ry(10),1.35); H.cap(Tr((.0,-.04,.42))@Rx(12)@Ry(-8),1.65)
    import deli as D; o=D.cane(); o.matrix_world=Tr((1.40,-.06,.86))@Ry(14)@Matrix.Scale(.60,4); light(s)
page('03',(.40,.34,[p('3a',room(lambda s:mirror(s,-.55,1.30),on(h_,(-.62,.72),158,look=(-.52,2.0,1.62),kind='bare',tail=False,L=HIP,R=HIP),cab=0,vase=0,st=0,pic=0,clock=None),(.62,-1.30,1.58),(-.45,1.15,1.40),36,fn=reflect,roll=3)],[]),(.66,.70,[p('3b',three_heaps,(0,-3.4,1.0),(0,0,.44),32,ground='black',halo=9,fgx=('icap','dbot','dcap','deye','cane'))],[]),(1,1,[p('3c',room(bare,on(h_,**HE,**ME,f='half'),**OP),cam=cu('h',-34,-2,.85,42,up=.05,roll=-3)),p('3d',room(bare,on(w_,**SHE,f='talk'),**OP),cam=cu('w',30,2,.85,42,up=.05,roll=3))],[(.47,.52)]))
three('04',p('4a',room(bare,on(h_,(.86,1.22),34,look=(1.1,.3,1.25),**ME,f='half',R=A_((.08,.44,-.02),(-.5,.8,.1),(0,0,1),40),L=A_((.08,.44,-.02),(-.5,.8,.1),(0,0,1),40)),hatin(off=(-.06,-.06,.03)),**OP),(1.0,-.80,1.45),(.66,1.1,1.40),34,roll=3),p('4b',room(bare,on(w_,**SHE,f='wide'),**OP),cam=cu('w',10,0,.80,42,up=.05,roll=-4)),p('4c',room(bare,on(h_,(.86,1.22),44,look=(2.3,-.6,1.40),**ME,f='half',L=A_((.12,.36,-.20),(-.5,.8,.1),(0,0,-1),40)),on(w_,**SHE),hatin(),pic=0,**OP),(1.55,-2.0,1.50),(1.66,1.1,1.52),37,roll=-3),y=(.36,.64))
three('05',p('5a',room(rug=None),(.85,-.05,1.92),(1.62,1.66,1.72),46,roll=-4),p('5b',room(rug=None),(1.0,-1.3,1.15),(1.62,1.66,1.18),40,roll=3),p('5c',room(on(h_,(2.0,-.2),10,R=A_((.02,.42,-.02),(-.7,.6,.2),(-.2,.5,.7),62),gun=1),st=0,pic=0),(1.75,-1.75,1.34),(2.08,-.3,1.25),40,roll=-3),y=(.34,.68))
full('06',p('6a',room(on(h_,(-1.2,.1),12,look=(-.9,-4,1.5),f='stern',L=RAISE,R=HIP),dust()),(-.55,-2.75,.85),(-1.05,.2,1.30),33,roll=4))
# ------------------------------------------------------------------ she goes out
DOOR=(.62,1.62); OUT=dict(door=78)
SW=dict(look=(-.7,.75,1.55))
page('07',(.44,.38,[p('7a',room(on(h_,(-.75,.55),55,look=(.6,1.6,1.55),L=A_((.24,.30,-.26),(0,.8,.5),(-1,0,0),62)),on(w_,DOOR,-40,**SW,f='talk'),dust(),**OUT),(-.35,-2.5,1.45),(.02,1.2,1.22),32,roll=-3)],[]),(.72,.76,[p('7b',room(on(h_,(-.75,.55),55,look=(.6,1.6,1.55),f='half')),cam=cu('h',-12,2,.95,42,up=.05,roll=3))],[]),(1,1,[p('7c',room(on(w_,DOOR,-40,**SW,f='talk'),**OUT),cam=cu('w',14,2,.85,42,up=.05,roll=-3)),p('7d',room(on(h_,(-.75,.55),55,look=(.6,1.6,1.55),f='talk')),cam=cu('h',12,0,.80,42,up=.05,roll=3))],[(.53,.48)]))
# ------------------------------------------------------------------ the vase
VS=(-1.20,1.88,H.CZ+.20); SHV=dict(at=(-3.05,.95),yaw=110); VP=Tr(H.VASE)
def tiltvase(a,z=0): return lambda s:setattr(s,'thing',H.vase(Tr(H.VASE)@Ry(a)))
three('08',p('8a',room(on(h_,(-1.55,1.12),-8,look=(-3,-2,2.0),L=A_((.30,.20,.42),(.2,.3,1),(-1,0,0),62)),dust(),st=0),(-1.9,-2.0,1.40),(-1.55,1.4,1.42),30,roll=-3),p('8b',room(on(h_,(-1.75,1.28),-20,look=(-3,-2,1.8),L=RAISE),tiltvase(16),dust(),vase=0,st=0),(-.05,.05,.80),(-1.35,1.6,.98),32,roll=5),p('8c',room(on(h_,**SHV,look=VS,f='squint'),),cam=cu('h',-48,2,.85,44,up=.05,roll=-4)),y=(.36,.72))
VA=dict(cam=0)
two('09',p('9a',room(on(h_,(-3.05,.95),110,aim=VS,look=VS,f='shock'),lambda s:s.PT.update(fly=VS),tiltvase(16),vase=0,st=0),(-2.0,-1.35,1.30),(-2.05,1.5,1.28),29,roll=-6),p('9b',room(on(h_,(-3.05,.95),110,aim=VS,look=VS,f='shock'),lambda s:setattr(s,'thing',H.vase(VP@Tr((0,0,.06))@Ry(10))),vase=0,st=0),(-1.15,.25,1.22),(-1.18,1.88,1.20),35,fn=half('T',cut=H.CZ+.27,hit=(-1.29,1.86,H.CZ+.22),away=(1,-.2,.2),n=260,fly=60,rad=.0085,fl=(.2,.6),floor=H.CZ,step=.022,lid=.15),roll=5),y=.55)
def vheap(s): PK.pile((-1.20,1.86),.27,.20,300,.0068,4,floor=H.CZ); H.flowers_on((-1.20,1.80,H.CZ+.24))
two('10',p('10a',room(vheap,on(h_,(-2.35,1.25),120,look=VS),vase=0,st=0),(-.75,-.35,1.38),(-1.60,1.6,1.22),32,roll=-3),p('10b',room(vheap,on(h_,(-2.35,1.25),60,look=(-1.5,-1,1.5),f='half'),vase=0,st=0),cam=cu('h',0,0,.80,42,up=.05,roll=4)),y=.60)
# ------------------------------------------------------------------ under the rug
FH=lambda at,r=.30,h=.20,n=300,rad=.0085,seed=3,meat=4:mk(PK.pile,at,r,h,n,rad,meat,seed)
def sweep(s): a,b=s.A['h'].grip('Right',0).translation,s.A['h'].grip('Left',0).translation; H.broom(tuple(a),tuple(V((-2.42,-.30,.26))))
three('11',p('11a',room(on(h_,(-3.0,.35),75,look=(-1.6,-.2,0),f='half'),FH((-2.35,-.55)),vase=0,st=0),(-1.1,-3.2,1.75),(-2.0,.0,.70),27,roll=-3),p('11b',room(on(h_,(-3.12,-.18),88,look=(-2.2,-.3,.1),lean=(16,0),R=A_((.02,.36,-.02),(-.6,.6,-.3),(-.4,-.2,.5),62),L=A_((.06,.42,-.30),(-.5,.7,-.3),(-.3,.3,.8),62)),FH((-2.02,-.32),.26,.18),sweep,rug=dict(flip=.95),vase=0,st=0),(-1.7,-2.6,1.05),(-2.25,-.1,.62),31,roll=4),p('11c',room(on(h_,(-1.25,.15),8,z=.10,look=(-1,-4,1.5),R=HIP,L=HIP),bump=.13,rug=dict(ends=3),vase=0,st=0),(-.9,-3.5,1.15),(-1.15,0,1.08),31,roll=-3),y=(.32,.65))
# ------------------------------------------------------------------ somebody follows him
VC=(-.55,-.25); VH=dict(at=(-2.35,-.10),yaw=-70); VAC=Tr((*VC,.0))@Rz(-86)
def vac(hose=1):
    def g(s):
        a=s.A.get('h'); b=a.grip('Right',0).translation if a else V((-2.5,-.3,1)); s.thing=H.vacuum(VAC,1.25,[(-1.25,-.55,.25),(-1.75,-.40,.55),tuple(b)] if hose else None)
        if hose: H.wand(tuple(b),(-3.05,-.75,.05))
    return g
RV=dict(rug=dict(bump=.13,ends=3),vase=0,st=0)
WANDH=A_((.12,.38,-.20),(-.2,.9,-.3),(-1,0,0),62)
three('12',p('12a',room(on(h_,**VH,look=(-3.6,-1,.6),R=WANDH),vac(),**RV),(-1.4,-3.45,1.45),(-1.55,-.1,.90),25,roll=-3),p('12b',room(on(h_,**VH,look=(-3.6,-1,.6),R=WANDH),vac(),**RV),(-1.85,-.95,.55),(-.62,-.24,.27),36,roll=4),p('12c',room(on(h_,(-2.35,-.10),55,aim=(-.6,-.25,.35),look=(-.6,-.25,.3),f='stern'),**RV),(-.85,-.95,.55),(-2.2,-.1,1.40),30,roll=-6),y=(.36,.68))
VT=(-.80,-.25,.36)
def standin(s): s.thing=[o for o in H.stand(s=s,hat=0) if not o.hide_render]; H.fedora((1.45,1.42,2.02),(-24,20,-30),1.05)
three('13',p('13a',room(on(h_,(-2.35,-.10),80,aim=VT,look=VT,f='stern',tail=False),vac(0),lambda s:s.PT.update(fly=VT),**RV),(.42,-1.02,.30),(-1.45,-.12,.92),26,roll=7),p('13b',room(vac(0),**RV),(-.85,-2.05,.62),(-.60,-.22,.27),36,fn=half('T',cut=.30,hit=VT,away=(1,-.2,.2),n=420,fly=70,rad=.0095,fl=(.2,.6),lid=.12),roll=-5),p('13c',room(on(h_,(-2.35,-.10),80,look=(-.6,-.25,.1),f='oh'),FH((-.55,-.25),.44,.32,460,.0095),**RV),(-.55,-2.75,1.35),(-1.25,-.1,.98),26,roll=4),y=(.36,.65))
# ------------------------------------------------------------------ a man in a hat
SH=dict(at=(-.62,.95),yaw=78); ST=(1.55,1.62,1.36); R2=dict(rug=dict(bump=.27,ends=7),vase=0)
page('14',(.34,.40,[p('14a',room(on(h_,(-.62,.95),20,look=(1.6,1.6,1.6)),**R2),(-1.55,-1.0,1.55),(.62,1.6,1.38),32,roll=-3)],[]),(.70,.66,[p('14b',room(on(h_,**SH,aim=ST,look=ST,f='talk'),**R2),cam=cu('h',-38,2,1.05,36,up=.02,roll=4)),p('14c',room(**R2),(1.05,.0,1.45),(1.62,1.66,1.52),40,roll=-3)],[(.52,.47)]),(1,1,[p('14d',room(on(h_,**SH,aim=ST,look=ST,f='squint'),**R2),cam=cu('h',-20,0,.78,42,up=.10,side=.06,roll=-3))],[]))
full('15',p('15a',room(on(h_,**SH,aim=ST,look=ST,f='shout',tail=False),lambda s:s.PT.update(fly=ST),**R2),(2.62,.98,1.30),(.55,1.18,1.42),24,roll=-7))
def sheap(s): PK.pile((1.62,1.45),.46,.40,520,.0105,5); s.PT['hat']=(1.62,1.40,.55); H.fedora((1.62,1.42,.46),(-14,8,-25),1.05)
three('16',p('16a',room(standin,st=0,**R2),(.95,-.75,1.20),(1.55,1.6,1.42),28,fn=half('T',cut=1.10,hit=(1.55,1.55,1.30),away=(1,.1,.2),n=520,fly=80,rad=.0105,fl=(.2,.6),lid=.12),roll=6),p('16b',room(on(h_,(.25,1.25),70,look=(1.6,1.5,.4),tail=False),sheap,st=0,**R2),(1.9,-.75,.55),(.88,1.35,1.08),25,roll=-4),p('16c',room(on(h_,(.25,1.25),50,look=(1.3,.2,.6),f='half',lean=(8,0)),st=0,**R2),cam=cu('h',4,-4,.85,42,up=.05,roll=4)),y=(.36,.68))
# ------------------------------------------------------------------ she comes home
HILL=.66; R3=dict(rug=dict(bump=HILL,ends=12),vase=0,st=0,clock=(5,0)); TOP=(-1.25,.10); ZT=HILL*.93
def hatpeg(s): H.fedora((-1.75,1.88,H.CZ+.02),(0,0,-20),1.0)
two('17',p('17a',room(on(h_,TOP,20,z=ZT+.0,look=(-1,-.6,.4),f='stern',lean=(10,0),R=UPH,L=UPH),hatpeg,**R3),(-.7,-3.3,1.30),(-1.15,.1,1.22),28,roll=-4),p('17b',room(on(h_,TOP,50,z=ZT,look=(.6,1.6,1.5),f='wide'),on(w_,(.60,1.62),-45,look=(-1.2,.1,2.0),f='talk'),hatpeg,door=78,**R3),(-.55,-3.1,1.60),(-.40,.9,1.32),27,roll=3),y=.46)
CV=dict(door=78,**R3); HX=dict(at=TOP,yaw=50,z=ZT,look=(.4,1.2,1.5)); WX_=dict(at=(.42,1.12),yaw=-48)
three('18',p('18a',room(on(h_,**HX,f='talk'),on(w_,**WX_,look=(-1.4,1.8,1.1),f='talk'),hatpeg,**CV),(-.1,-2.5,1.55),(-.42,.8,1.50),29,roll=-3),p('18b',room(on(h_,**HX,tail=False),on(w_,**WX_,look=(-1.1,.0,.3),f='talk'),**CV),(.15,-2.75,.42),(-.52,.6,1.42),23,roll=4),p('18c',room(on(h_,**HX,f='half'),**CV),cam=cu('h',6,-6,.75,42,up=.05,roll=-3)),y=(.36,.70))
three('19',p('19a',room(on(w_,**WX_,look=(-1.2,.1,2.1),f='talk'),**CV),cam=cu('w',12,2,.85,42,up=.05,roll=3)),p('19b',room(on(h_,**HX,f='wide'),**CV),cam=cu('h',-8,-2,.75,44,up=.07,roll=-4)),p('19c',room(on(h_,**HX),on(w_,**WX_,look=(-1.2,.1,2.1),f='talk',R=A_((.10,.44,.20),(0,1,.3),(0,0,-1),62,point=1)),hatpeg,**CV),(1.28,1.02,1.62),(-.60,.45,1.82),27,roll=-4),y=(.32,.60))
# ------------------------------------------------------------------ dinner for the boss
CK=dict(at=(0,.72),yaw=0); STIR=A_((-.02,.46,-.22),(-.2,.9,-.4),(-.6,0,-.6),62); GOO=(0,-.10,1.0)
def spat(side='Left'):
    def g(s): a=s.A['h'].grip(side,0).translation; b=V((.02,.02,H.SZ+.10)); H.rods([(a+(a-b).normalized()*.10,b,.011)],'HsWood','spoon',10); H.ball(b,(.09,.06,.03),'HsWood','spoon')
    return g
three('20',p('20a',kit(on(h_,**CK,look=(0,-1.5,1.2),L=STIR),on(w_,(1.10,.95),-52,look=(0,.7,1.6),f='talk'),spat(),mk(H.pan)),(.45,-2.7,1.55),(.12,.7,1.22),29,roll=-3),p('20b',kit(mk(H.pan)),(.38,-.95,1.42),(.05,-.04,.98),38,roll=4),p('20c',kit(on(h_,(-.12,1.10),200,look=(-2.6,6,1)),lambda s:s.A.update(k=H.kid('stand',yaw=10)),mk(H.toyball,(-2.3,5.75,.13)),mk(H.pan)),(-.50,-.35,1.72),(-.92,2.0,1.45),32,roll=-3),y=(.40,.62))
KD=H.KID
three('21',p('21a',yard(lambda s:s.A.update(k=H.kid('stand',yaw=-20)),mk(H.toyball,(KD[0]-.42,KD[1]-.55,.13))),(KD[0]-1.0,KD[1]-2.9,.85),(KD[0]-.02,KD[1],.66),38,roll=-3),p('21b',kit(on(h_,(-.62,1.05),20,look=(1.0,.6,1.55),f='stern')),cam=cu('h',0,0,.85,42,up=.05,side=.08,roll=3)),p('21c',kit(on(w_,(1.0,1.05),-40,look=(-.6,.9,1.6),f='talk')),cam=cu('w',6,0,.85,42,up=.05,roll=-4)),y=(.42,.70))
three('22',p('22a',kit(on(h_,**CK,look=GOO,f='smile',L=STIR),spat(),mk(H.pan)),(.55,-1.55,1.35),(.02,.45,1.25),33,roll=-3),p('22b',yard(lambda s:s.A.update(k=H.kid('kick',yaw=-112)),mk(H.toyball,(KD[0]-.68,KD[1]+.22,.62)),lambda s:s.PT.update(b0=(KD[0]-.68,KD[1]+.22,.62),b1=(KD[0]-.10,KD[1]+.0,.22),br=(KD[0]-.68,KD[1]+.22,.75))),(-4.2,3.55,1.0),(-3.05,6.3,.72),31,roll=4),p('22c',yard(mk(H.toyball,(H.CAN[0]+.10,H.CAN[1]-.55,1.12)),cans='hit',),(-3.9,4.3,1.05),(-3.95,6.8,.70),34,roll=-6),y=(.32,.64))
BK_=(-1.30,2.25,1.52)
page('23',(.27,.23,[p('23a',kit(on(h_,**CK,look=(0,-2,1.5),f='shock',L=STIR)),cam=cu('h',0,0,.42,44,up=.10,roll=3))],[]),(1,1,[p('23b',kit(on(h_,**CK,look=GOO,f='half',aim=BK_,L=STIR,ext=.52,tail=False),spat(),mk(H.pan),lambda s:s.PT.update(fly=(-1.9,4.6,1.35))),(-2.90,.15,1.36),(-.42,1.02,1.42),25,roll=-6)],[]))
BU=(-2.12,4.72,1.02); YC=dict(at=(-5.15,5.05,1.12),look=(-1.45,4.65,1.02),lens=27)
def bul(at,d,k=.10):
    def g(s): import shrimp; b=H.base.lathe([(0,-.55),(.24,-.55),(.24,.12),(.21,.32),(.13,.50),(0,.58)],H.m('PkR'),32,'bullet',None); b.matrix_world=Tr(at)@V(d).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4); s.PT.update(b0=tuple(at),b1=tuple(V(at)-V(d).normalized()*1.7),br=(at[0],at[1],at[2]+.22*k))
    return g
KH=(KD[0]+.05,KD[1]-.12,.72)
two('24',p('24a',yard(lambda s:s.A.update(k=H.kid('oops',yaw=-35)) or s.PT.update(k=(KD[0],KD[1],1.12)),bul(BU,(-.36,.92,-.18),.17),cans='down'),(-4.15,4.75,1.02),(-2.40,5.45,.98),24,roll=-6),p('24b',yard(lambda s:s.A.update(k=H.kid('aw',yaw=-55)) or s.PT.update(k=(KD[0],KD[1],1.10)),cans=None),(-4.75,5.15,.95),(KD[0]-.02,KD[1]-.02,.66),36,fn=half('k',cut=.74,hit=KH,away=(-.5,.85,.1),n=330,fly=80,rad=.0105,fl=(.3,.8),lid=.10),roll=4),y=.50)
def heap(k=1.,tie=1,at=KD):
    def g(s):
        PK.pile(at,.46*k,.34*k,520,.0105*k,5,seed=8); s.PT['heap']=(at[0],at[1],.42*k)
        if tie: H.tie(Tr((at[0]-.10*k,at[1]-.02 if tie==1 else at[1]+.16*k,.47*k))@Rz(0 if tie==1 else 180)@Rx(-52),1.9*k)
    return g
dark=lambda s:H.quad([(-4,1.35,0),(2,1.35,0),(2,1.35,2.9),(-4,1.35,2.9)],'HsWood','inside')
full('25',p('25a',yard(heap(1.0,2),dark,on(h_,(-1.15,1.86),188,look=(-2.6,6.0,.3),f='oh',lean=(10,0)),mk(H.toyball,(-3.45,5.75,.13)),lambda s:s.lamp((-1.4,4.2,2.2),(-1.15,1.9,1.5),60,1.),cans=None),(-3.05,8.15,1.05),(-1.98,4.2,1.10),33,roll=4))
three('26',p('26a',kit(mk(H.pan,burnt=1)),(.38,-.95,1.42),(.05,-.04,1.02),38,roll=-4),p('26b',kit(on(h_,**CK,look=GOO,f='half',R=HIP,L=HIP),mk(H.pan,burnt=1)),(-.35,-1.85,1.42),(.02,.5,1.30),35,roll=3),p('26c',front(on(c_,(0,5.4),0,look=(0,-3,1.6),R=A_((.12,.36,-.06),(-.2,.9,.3),(-1,0,0),52)),lambda s:H.ketchup(held(s,'c','Right',(0,0,-.10)),1.35)),(.75,.6,1.30),(.10,5.6,1.16),36,roll=-3),y=(.31,.60))
page('27',(.50,.47,[p('27a',kit(mk(H.pan,burnt=1)),(.04,-.16,1.75),(.05,-.02,.95),40,roll=8),p('27b',yard(heap(1.,1),cans=None),(KD[0]-.35,KD[1]-1.75,.75),(KD[0],KD[1],.27),40,roll=-4)],[(.48,.53)]),(1,1,[p('27c',kit(on(h_,**CK,look=(-1.6,-.4,1.35),f='wide')),cam=cu('h',-28,0,.62,42,up=.07,roll=-3)),p('27d',front(on(c_,(0,2.6),0,look=(0,-3,1.6),R=A_((.12,.36,-.06),(-.2,.9,.3),(-1,0,0),52)),lambda s:H.ketchup(held(s,'c','Right',(0,0,-.10)),1.35)),(.32,1.25,.72),(.02,2.6,1.52),30,roll=5)],[(.53,.47)]))
full('28',p('28a',lambda s:(PK.pile((0,0),.50,.38,560,.0112,6,seed=8),H.tie(Tr((-.12,-.03,.51))@Rx(-52),2.0),light(s)),(.05,-2.6,1.05),(0,0,.33),52,ground='red',halo=12,roll=-3))
two('29',p('29a',room(on(c_,(.62,1.72),-28,look=(-.4,.7,1.6),f='talk',R=A_((.12,.36,.02),(-.2,.9,.3),(-1,0,0),52)),on(w_,(-.42,.95),140,look=(.6,1.7,1.6)),lambda s:H.ketchup(held(s,'c','Right',(0,0,-.10)),1.35),hatpeg,door=78,**{**R3,'clock':(6,0)}),(-.65,-1.9,1.50),(.15,1.4,1.32),31,roll=-3),p('29b',yard(mk(H.toyball,(-3.35,5.75,.13)),cans='down'),(-3.1,2.9,1.15),(-3.0,6.3,.42),30,roll=3),y=.60)
# ------------------------------------------------------------------ dinner
def dine(h={},w={},c={},food=1,x=(),only='hwc'):
    def g(s):
        T=H.TAB; K=dict(h=('husband',CHAIRS[0]),w=('salandra',CHAIRS[1]),c=('moray',CHAIRS[2])); Q=dict(h=h,w=w,c=c)
        for k in only:
            kind,(a,y)=K[k]; d={**dict(look=(T[0],T[1],1.3),R=FORK,L=TABLE,face='calm'),**Q[k]}; d['face']=E(d['face']); fk=d.pop('fork',5); a_=s.sit(k,kind,Tr((*a,0))@Rz(y),0,.02,.56,feet=((.10,-.32,0),(.10,-.32,0)),**d)
            if fk: H.fork(held(s,k,'Right',(0,-.02,.0),0,52),1.35,fk,seed=ord(k))
        if food:
            for i,(a,y) in enumerate(CHAIRS): d=V((T[0]-a[0],T[1]-a[1],0)).normalized(); q=V((*T,0))-d*.42; H.plate((q.x,q.y,H.TZ+.002),seed=3+i,h=.11)
        H.ketchup(Tr((T[0]+.03,T[1]+.02,H.TZ)),1.); [H.glass((T[0]+a,T[1]+b,H.TZ)) for a,b in((-.28,.22),(.28,.22),(.22,-.26))]; [f(s) for f in x]
    return room(g,hatpeg,table=1,**{**R3,'clock':(6,15)})
ASIDE=A_((.27,.32,.02),(-.2,.6,.8),(-.3,.2,.9),50)
UPF=A_((.06,.34,.18),(-.6,.5,.7),(-.3,.2,.9),50)
full('30',p('30a',dine(),(2.95,-3.15,1.68),(1.66,-.30,.98),36,roll=-3))
def tiefork(s,k=1.5):
    M=held(s,'w','Right',(0,-.02,0),0,20); q=M@V((0,0,.11*1.35)); H.tie(Tr(q+V((0,0,.0)))@Rz(s.A['w'].d['yaw']+TF[0]),k); s.PT['tie']=tuple(q-V((0,0,.13)))
TF=[40]
SHOWF=A_((.04,.42,.12),(-.5,.6,.6),(-.3,.2,.9),50)
def wtie(s): H.fork(held(s,'w','Right',(0,-.02,0),0,20),1.35,0); tiefork(s)
three('31',p('31a',dine(c=dict(face='chew',R=UPF)),cam=cu('c',10,0,1.12,40,up=-.04,roll=-3)),p('31b',dine(h=dict(face='talk',look=(1.95,.3,1.4))),cam=cu('h',14,0,.85,42,up=.04,roll=4)),p('31c',dine(w=dict(face='wide',R=SHOWF,fork=0,look=(2.2,-.6,1.3)),x=(wtie,)),(1.55,-1.75,1.45),(2.55,-.55,1.18),38,roll=-3),y=(.34,.62))
three('32',p('32a',dine(w=dict(face='talk',R=SHOWF,fork=0,look=(2.0,.2,1.4)),x=(wtie,)),cam=cu('w',-22,0,1.0,38,up=-.04,roll=3)),p('32b',dine(h=dict(face='wide',look=(1.95,.2,1.4))),cam=cu('h',10,0,.50,44,up=.08,roll=-3)),p('32c',dine(c=dict(face='wide',R=UPF,look=(2.8,-.5,1.25))),cam=cu('c',-6,0,.70,42,up=.03,roll=3)),y=(.40,.70))
full('33',p('33a',dine(c=dict(face='talk',look=(1.95,-3.4,1.45),R=ASIDE,fork=7),h=dict(face='chew',look=(1.6,-1.5,.75)),w=dict(face='calm',look=(1.95,.2,1.4),R=FORK)),(1.95,-2.10,1.12),(1.95,.5,1.36),25,roll=3))
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
