"""FLOPPY BUSINESS, the bonus comic of Volume 3: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. The head of this file is chapter 15's. At the table Shrimp Detective is on the left and the staff are on the right."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
from bern import *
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
    import subway as T; bpy.context.view_layer.update(); [T.flames(R,at,size,wind,seed,n) for at,size,wind,n,seed in getattr(R.S,'fires',())]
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


# ------------------------------------------------------------------ things in hands
TH=.76      # the table top; this file's H_ is the height of the page
UP=dict(H((.16,.34,.30),(.0,.35,1),(0,1,0),50)); TRAY=dict(H((.20,.40,-.02),(0,1,.1),(0,0,1),6)); PT_=dict(H((.16,.48,.16),(.1,1,.15),(0,0,-1),62),point=1); CHIN=H((.02,.20,.18),(-.3,.3,1),(0,-1,0),40)
def held(k,side='Right',L=.62,flop=1.,rad=.010):
    """a noodle held up by one end. flop 0: he hopes. 1: it hangs"""
    def g(S):
        q=S.A[k].grip(side,0).translation; d=V((-.75,-.35,0)).normalized(); up=V((0,0,1))
        P=[q+d*(L*.42*math.sin(min(1,u*1.5)*1.57)*(1 if flop else .1))+up*((.05+.16*math.sin(u*pi*.9))-(L*u**1.7 if flop else -L*u)) for u in[i/8 for i in range(9)]]; noodle(P,rad); S.PT['tipn']=tuple(P[-1])
    return g
def dish(at,n=1,k=1.):
    def g(S):
        plate(at,k); x,y,z=at
        if n==1: noodle([(x-.085*k,y-.01,z+.022),(x-.03,y+.028,z+.018),(x+.02,y-.022,z+.018),(x+.09*k,y+.012,z+.024)],.0065)
        else: PK.pile((x,y),.10*k,.085*k,n,.0052,3,floor=z+.01,seed=int(abs(x*37))%9+1)
    return g
def boom(S): S.PT['hitp']=(TB[0]+.10,TB[1]-.20,TH)
def halftable(S):
    bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o.name.startswith('tb') and not o.name.startswith('tbb')]; c=(TB[0]+.25,TB[1]-.1,TH-.05); S.PT['hit']=c
    S.half=lambda R:melt.melt(R,O,melt.around(c,.46),c,(.5,-.4,.5),n=520,fly=90,fl=(.3,.9),floor=0.)
import bpy
def loadup(S,k):
    a=S.A[k]; q=(a.grip('Right',0).translation+a.grip('Left',0).translation)/2; PK.pile((q.x,q.y),.30,.34,560,.0125,4,floor=q.z,seed=3 if k=='p0' else 5)
def slab(at):
    """a slice of ham"""
    import man; o=base.lathe([(0,.012),(.085,.012),(.092,.006),(.085,0),(0,0)],man.ham(),40,'bagham',cap=False); n=len(o.data.vertices); r=[min(1.,V((v.co.x,v.co.y,0)).length/.092) for v in o.data.vertices]; o.data.attributes.new('rad','FLOAT','POINT').data.foreach_set('value',r); o.location=at
def head(S):
    """what is left of him, on the big plate"""
    a=S.stand('g','goldh',(.02,-.28),0,look=(0,-3,2.3),face=dict(grin=1.),z=-.72)
BB=dict(at=(1.62,.55),yaw=-58)
R4=dict(lines=SP); RF=dict(lines=FREE)
HP=heap((-.25,.25),1.0,2.15,2300); HP2=heap((-.55,.25),.90,.95,1500)
SBY=dict(at=(-1.75,-.55)); SHB=lambda f='calm',look=(1.2,-.3,1.6),**k:(lambda S:shr(S,**{**dict(at=(-1.72,-.50),yaw=62,look=look,f=f,R=REST,L=REST,tail=False),**k}))
WB=lambda f='calm',look=(1.6,.4,1.7),**k:wai(at=(.74,-.45),yaw=20,look=look,f=f,**k)
BN=lambda f='talk',look=(-.4,-3.,1.5),**k:ber(at=(1.62,-.25),yaw=-28,look=look,f=f,**k)
# ------------------------------------------------------------------ the pages
full('00',p('0a',place(None,(det(f='calm',look=(.6,-.4,1.55)),ber(at=(.42,-.25),yaw=-22,look=(-.35,-.9,1.55),f='shock',R=UP),held('b',L=.75,rad=.014),wai(at=(1.0,.45),yaw=-30,look=(-.2,-.6,1.4)),dish((TB[0]-.28,TB[1]-.05,TH))),extra=0,tables=()),(-.05,-2.95,1.15),(-.03,.2,1.42),33,roll=-3))
full('01',p('1a',place(SP,(det(look=(.55,3,2.),f='calm'),wai(at=(1.05,.9),yaw=-35,look=(-1,0,1.3)),),tables=((-3.0,1.7),(3.1,1.75),(-1.55,-1.75),(1.25,-1.5),(-2.75,-.1),(2.75,-.1))),(-.3,-5.0,3.1),(.0,.5,1.05),31,roll=-2))
three('02',p('2a',place(SP,(det(look=(.5,0,1.1)),wai(at=(.62,.10),R=TRAY,look=(-.6,0,.8)),lambda S:dish(tuple(S.A['w'].grip('Right',0).translation+V((-.10,0,.03))))(S))),(-.25,-3.6,1.45),(-.18,0,1.25),36,roll=2),p('2b',place(SP,(dish((TB[0]-.10,TB[1]-.12,TH),1,1.5),)),(TB[0]-.10,-.95,1.28),(TB[0]-.10,-.10,TH),42,roll=-3),p('2c',place(SP,(det(look=(.75,.1,1.62),f='talk'),wai(at=(.62,.10)),dish((TB[0]-.25,TB[1]-.05,TH)))),(-.25,-3.3,1.30),(-.20,0,1.34),40,roll=-2),y=(.36,.60))
three('03',p('3a',place(SP,(det(look=(.75,.1,1.62),f='squint'),)),cam=cu('s',22,0,.72,44,up=.05,roll=3)),p('3b',place(SP,(wai(at=(.62,.10)),)),cam=cu('w',-20,3,.72,46,up=.03,roll=-3)),p('3c',place(SP,(det(look=(-.10,-.1,.9),f='stern',aim=(-.18,-.10,.80)),wai(at=(.72,.10),look=(-.4,-.1,.9)),dish((TB[0]+.33,TB[1]-.12,TH)))),(-.05,-3.1,1.55),(-.22,0,1.22),37,roll=4),y=(.33,.60))
two('04',p('4a',place(SP,(det(look=(-.10,-.1,.9),f='stern',aim=(-.18,-.10,.80)),boom),extra=1),(.62,-1.35,.86),(-.75,.1,1.06),27,roll=-6),p('4b',place(SP,(det(look=(-.10,-.1,.9),f='stern',aim=(-.18,-.10,.80)),halftable)),(.35,-3.0,1.6),(-.32,0,.78),36,fn=half,roll=3),y=.50)
full('05',p('5a',place(SP,(HP,SHB('calm',look=(.8,-.4,1.6),at=(-1.45,-.6)),wai(at=(.98,-.55),yaw=-65,look=(-1.7,-.5,1.5))),main=0),(-.25,-4.0,1.0),(-.25,.4,1.24),35,roll=-2))
three('06',p('6a',place(FREE,(HP2,ber(at=(1.35,2.15),yaw=172,look=(.6,3,2.2),R=H((.10,.52,.36),(0,1,.3),(0,0,-1),50)))),(-.6,-3.6,1.9),(.42,2.4,1.72),42,roll=-3),p('6b',place(FREE,(walk('p0','pig',(.55,-.9),65,(6,-1,1.2),'smile',R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),clip='09_01',t0=.62),walk('p1','burglar0',(-1.15,-.8),62,(4,-1,1.2),'smile',R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),clip='09_01',t0=.95),lambda S:[loadup(S,k) for k in('p0','p1')])),(-.2,-4.7,1.3),(-.15,0,1.15),34,roll=3),p('6c',place(FREE,(BN('shout'),)),cam=cu('b',12,-3,.80,42,up=.06,roll=-4)),y=(.34,.68))
two('07',p('7a',place(None,(chart((.3,2.86,1.85),3.0,2.1),ber(at=(1.95,1.55),yaw=-40,look=(-.6,-3,1.6),f='talk',R=dict(H((.45,.10,.28),(1,-.3,.25),(0,-1,0),62),point=1))),extra=0,main=0,tables=()),(-.1,-3.4,1.55),(.55,2.4,1.72),38,roll=-2),p('7b',place(None,(ber(at=(.3,0),yaw=-10,look=(-.2,-4,1.5),f='shout',**SHRUG),),extra=0,main=0,tables=()),cam=cu('b',8,-6,1.25,40,up=-.02,roll=4)),y=.56)
three('08',p('8a',place(FREE,(WB('calm'),BN('frown',look=(.7,-.5,1.7)))),(1.15,-3.2,1.55),(1.15,0,1.52),40,roll=-2),p('8b',place(FREE,(wai(at=(.3,-.45),yaw=-15,look=(-.05,-1.2,1.5),R=UP),held('w',L=.70,rad=.013)),main=0),(.12,-2.35,1.45),(.10,0,1.42),44,roll=3),p('8c',place(FREE,(WB('talk',look=(1.6,-.5,1.7)),)),cam=cu('w',-12,0,.66,46,up=.03,roll=-3)),y=(.32,.70))
full('09',p('9a',place(None,(ber(at=(0,0),yaw=0,look=(0,-4,1.62),f='frown'),),extra=0,main=0,tables=()),cam=cu('b',0,-4,.56,34,up=.07,roll=-4)))
two('10',p('10a',place(FREE,(SHB(look=(-6,-1.5,1.6),yaw=-40),wai(at=(-.55,-.45),yaw=-55,look=(-6,-1.5,1.6)),ber(at=(.55,-.35),yaw=-55,look=(-6,-1.5,1.6),f='calm')),main=0),(-.80,-4.4,1.45),(-.80,0,1.42),38,roll=2),p('10b',place(None,(gold('gold',at=(0,0),yaw=0,look=(0,-4,1.6),f=dict(grin=1.) ),),extra=0,main=0,tables=()),cam=cu('g',14,-3,.44,42,up=.045,roll=-5)),y=.46)
full('11',p('11a',place(None,(gold('gold',at=(0,0),yaw=8,look=(0,-4,1.7),f=dict(grin=1.,aa=.5),R=H((.62,.10,.42),(.8,.1,.6),(0,1,0),4),L=H((.62,.10,.42),(.8,.1,.6),(0,1,0),4)),),extra=0,main=0,tables=()),(-.1,-2.15,.62),(0,0,1.22),30,roll=-5))
ONT=Tr((TB[0]-.30,TB[1]-.12,TH+.055))@Rz(-8)
three('12',p('12a',place(FREE,(gold('gold1',at=(-1.35,-.15),yaw=30,look=(-.2,-1,1.),f=dict(grin=1.)),arm(ONT),ber(at=(.72,.0),yaw=-55,look=(-.35,-.1,.8),f='calm'))),(-.3,-3.3,1.85),(-.3,0,1.10),35,roll=-3),p('12b',place(FREE,(ber(at=(.55,-.1),yaw=-35,look=(-.3,-.45,1.2),f='squint',R=H((.10,.46,-.02),(-.3,1,.1),(0,0,1),50)),lambda S:arm(Tr(S.A['b'].grip('Right',0).translation+V((.30,.02,.0)))@Rz(180)@Ry(-6))(S))),(.05,-2.5,1.45),(.12,0,1.36),42,roll=3),p('12c',place(FREE,(arm(Tr((.0,0,1.2))@Rz(62)),),main=0),(-.36,-.42,1.33),(.02,.03,1.2),40,roll=-3),y=(.38,.70))
EAT=lambda at,yaw,k,who,look:(lambda S:S.sit(k,who,Tr((*at,0))@Rz(yaw),0,y=.0,z=.60,look=look,R=LT,L=LT,face=E('smile'),feet=((.10,-.34,0),(.10,-.34,0)),tail=False))
def served(k,at=(0,0),yaw=28,z=1.15,dish=(.34,.17),mid=.27,rx=0,ry=0,tb=TB):
    """today's ham: the part he lost, on a black dish in front of Shrimp Detective. The ham end is by him and turned to us. mid: from the ham end to the middle of the dish"""
    x,y=tb[0]+at[0],tb[1]+at[1]; q=Rz(yaw)
    return lambda S:(platter((x,y,TH),*dish,yaw)(S),limb(k,Tr((x,y,0))@q@Tr((-mid*z,0,0))@Ry(ry)@Rx(rx),z,TH+.022)(S))
two('13',p('13a',place(HAM,(ber(at=(1.62,1.9),yaw=-30,look=(-.8,-1,1.3),f='smile'),gold('gold1',at=(-1.15,1.9),yaw=20,look=(0,-4,1.6),f=dict(grin=1.)),),main=0,extra=0),(.2,-1.75,1.5),(.22,2.4,1.68),36,roll=-2),p('13b',place(HAM,(det(look=(-.35,-.1,.85)),served('armL',(.02,-.10),rx=-50),wai(at=(.56,.30),look=(-1.,0,1.3)),gold('gold1',at=(-2.08,1.30),yaw=25,look=(0,-4,1.6),f=dict(grin=1.)))),(-.42,-2.75,1.72),(-.42,.2,1.40),36,roll=3),y=.50)
DAY=lambda who,k,at,**kw:place(HAM,(det(look=(-.35,-.1,.85)),served(k,(.02,-.10),**kw),gold(who,at=at,yaw=-15,look=(0,-4,1.6),f=dict(grin=1.))))
two('14',p('14a',DAY('gold2','armR',(.62,.75),yaw=38),(-.35,-2.75,1.72),(-.33,.2,1.40),36,roll=-2),p('14b',DAY('gold3','legL',(.80,.95),mid=.34,dish=(.42,.17),yaw=34),(-.30,-2.85,1.72),(-.28,.2,1.32),35,roll=2),y=.50)
full('15',p('15a',place(None,(lambda S:price(HAM,at=(.0,2.9,2.02)),lambda S:plate((.02,-.30,TH),1.5),head,served('legR',(-.06,.16),yaw=24,mid=.34,dish=(.43,.17),tb=(0,0)),det(look=(0,-.1,1.),at=(-1.02,.10)),ber(at=(.92,.50),yaw=-30,look=(0,-3,1.5),f='smile'),lambda S:table((0,0),.60,'tbz')),main=0,tables=()),(-.02,-2.2,1.50),(.0,.3,1.32),32,roll=-3))

for q in P.values(): q.setdefault('fig',14); q.setdefault('sky',0.); q.setdefault('town',1); q.setdefault('flat',{'outfit_toigo_suit':1.,'outfit_toigo_male_double':.46})      # his jacket is grey in the whole comic, although ink.py has it white since December 31
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS={k:v for k,v in P.items() if v['s']}
if __name__=='__main__': print(' '.join(PANELS))
