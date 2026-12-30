"""RED-HANDED as data: who stands where, what they do, camera, lines, seconds. 24 pictures a second, metres, +Y is across the road.
c the Cheeto Clown, k the officer, j his partner with the colour chart, g Granny, z the Zebra, o Tony's cook. The first letter of a line is who says it.
Hands are given from the chest: (out, forward, up). HANDS(L=..., R=...) with keys [[second, pose], ...]."""
import bpy, math, json, os
from mathutils import Vector, Quaternion, Matrix
from motion import smooth, curve
import rh as RH
V=Vector; Q_=Quaternion; pi=math.pi; sin,cos=math.sin,math.cos; WK=.128; FPS=24
W_=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/words.json')); dur=lambda n:W_[n][-1][1] if n in W_ else 1.
S_=[]
def SH(name,sec,size,what,**k): d=dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k); d.setdefault('board',[sec*.5]); S_.append(d)
ramp=lambda t,a,d:smooth((t-a)/d); at_=lambda *p,w=.9:(lambda t:(V(p),w))
def looks(*k,w=.9,d=.22):
    def go(t):
        p=V(k[0][1])
        for t0,q in k[1:]: p=p.lerp(V(q),smooth((t-t0)/d))
        return p,w
    return go
# ---- hands
def pose(at,dir=(0,1,0),palm=(-1,0,0),grip=20,pole=(.7,.0,-.7),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
HANG=pose((.24,.03,-.50),(0,.12,-1),(-1,0,0),24,(.3,-1,0)); BAG=pose((.13,.29,-.31),(-.45,.85,.15),(-.9,0,.4),38,(.8,-.2,-.6)); INBAG=pose((-.02,.31,-.10),(-.55,.35,-.75),(-.5,.2,-.6),30,(.9,-.1,.1)); ATE=pose((.055,.215,.215),(-.75,-.25,.55),(-.3,-1,0),40,(.9,-.1,-.5))
SHOW=pose((.33,.36,.10),(.12,.05,1),(0,1,0),2,(.8,0,-.7)); STOP=pose((.10,.50,.21),(0,.05,1),(0,1,.05),1,(.7,-.1,-.7)); CHARTL=pose((.10,.40,.02),(-.2,.7,.5),(-1,0,0),50,(.8,-.1,-.6)); HIPS=pose((.235,-.02,-.30),(-.5,.3,-.9),(-.6,-.4,.1),20,(1,-.3,0)); BELT=pose((.10,.20,-.32),(-.8,.3,-.4),(0,-1,.2),50,(1,-.2,-.1))
def mixp(a,b,u):
    f=lambda k:tuple(x+(y-x)*u for x,y in zip(a[k],b[k])); return {**b,**{k:f(k) for k in('at','dir','palm','pole')},'grip':a['grip']*(1-u)+b['grip']*u}
def key(P,t,d=.22):
    if isinstance(P,dict): return P
    if callable(P): return P(t)
    p=P[0][1]
    for t0,q in P[1:]: p=mixp(p,q,smooth((t-t0)/d))
    return p
def HANDS(L=HANG,R=HANG,d=.22,extra=None):
    def go(t,a):
        c,_=a.chest(t); M=a.world(t).to_3x3(); o={}
        for S,sx,P in(('Left',1,L),('Right',-1,R)):
            if P is None: continue
            p=key(P,t,d); g=lambda v:M@V((sx*v[0],-v[1],v[2])); o[S]=dict(at=c+g(p['at']),dir=g(p['dir']),palm=g(p['palm']),grip=p['grip'],pole=g(p['pole']),**({'thumb':p['thumb']} if 'thumb' in p else {}))
        if extra: o.update(extra(t,a) or {})
        return o
    return go
def MUNCH(t0=0.,per=.95,n=99,stop=99.):
    """bag to mouth and back"""
    def f(t):
        if t<t0 or t>=min(stop,t0+n*per): return INBAG
        u=((t-t0)/per)%1; return mixp(INBAG,ATE,smooth(u/.38) if u<.5 else 1-smooth((u-.62)/.34))
    f.eat=lambda t:t0<=t<min(stop,t0+n*per) and .16<((t-t0)/per)%1<.44; return f
CHEW=lambda t0=0.,per=.95,n=99:{'aa':(lambda t:(lambda u:.75*math.exp(-((u-.40)/.10)**2)+(.22*max(0,sin(t*19)) if u>.55 or t>t0+per and u<.2 else 0))(((t-t0)/per)%1) if t>=t0 and t<t0+n*per else 0.)}
def swing(t,ph=0.,k=1.): return dict(hip=(.012*sin(t*1.3+ph)*k,0,-.006),pelvis=(0,1.2*sin(t*1.3+ph)*k,0),chest=(1.5*sin(t*1.1+ph)*k,-1.0*sin(t*1.3+ph)*k,2*sin(t*.9+ph)*k),knee=.25)
def TALK(ts,ph=0.,k=1.): return lambda t:(lambda b,q:{**b,'chest':(b['chest'][0]+4*q*k,b['chest'][1],b['chest'][2])})(swing(t,ph),sum(math.exp(-((t-x)/.16)**2) for x in ts))
def P(at,yaw=0,**k):
    d=dict(at=at,yaw=yaw,z=WK if at[1]>1.95 or at[1]<-4.6 else 0.,dance=lambda t:swing(t,at[0]*3)); d.update(k); return d
SMILE={'smile':[[0,.75]]}; STERN={'frown':[[0,.28]]}; WORRY={'shock':[[0,.6]],'sad':[[0,.4]]}
# ---- sitting on the ground, legs out
GSIT=float(os.environ.get('GSIT','.69'))     # Granny is shorter
ZSIT=float(os.environ.get('ZSIT','.79'))
TONYH=3
def SITG(t,ph=0.,lean=8,open_=.02,drop=.79): return dict(hip=(0,-.16,-drop),pelvis=(-14,0,0),chest=(lean+1.2*sin(t*1.7+ph),0,1.5*sin(t*1.1+ph)),knee=.30,feet=dict(Left=(open_,.52,.055,12,-52),Right=(open_,.56,.055,14,-52)))
def SITD(ph=0.,lean=8,drop=.79,**k): return dict(dance=lambda t:SITG(t,ph,lean,drop=drop),plant=False,floor=False,**k)
LAP=pose((.10,.36,-.40),(-.3,.9,-.3),(0,0,-1),14,(1,-.1,-.2)); KNEEH=pose((.17,.40,-.34),(-.1,.9,-.35),(0,0,-1),14,(1,-.1,-.2))
# ---- a rug leaves, the person does not (from the Rug Exchange commercial)
def flop(t0,up,turn,axis=(1,0,0),off=(0,0),d=.30,land=99.,flat=.21):
    dn=math.sqrt(2*(up+.95-flat)/9.8); t1=land-dn; e=lambda t:smooth((t-t0)/d)
    def z(t):
        if t<t1: return up*sin(pi*.5*min(1,max(0,(t-t0)/d)))
        if t<land: return up-.5*9.8*(t-t1)**2
        u=t-land; return flat-.95+max(0,.62*u-4.9*u*u)
    def turned(t): f=ramp(t,t0+d*.8,max(.1,land-t0-d*.8)); return turn*e(t)+((-90 if turn<0 else 90)-turn)*f
    return lambda t:(V((off[0]*e(t),off[1]*e(t),z(t))),Q_(axis,math.radians(turned(t)))) if t>=t0 else (V((0,0,0)),Q_())
LEGSUP=lambda t0:(lambda t:(lambda u:dict(hip=(0,-.02*u,0),pelvis=(-10*u,0,0),chest=(14*u,0,0),knee=.3,feet=dict(Left=(.06*u,(.52+.05*sin(t*17))*u,(.50+.05*cos(t*15))*u,0,-20*u),Right=(.10*u,(.44+.05*sin(t*15+2))*u,(.62+.05*cos(t*17+1))*u,0,-20*u))))(ramp(t,t0,.16)))
FLAIL=lambda t0:(lambda t:mixp(HANG,pose((.52,.10+.16*sin(t*19),.30+.14*cos(t*18)),(.8,.2,.7),(0,1,.1),4,(.8,-.2,-.5)),ramp(t,t0,.14)))
YANK=lambda t0,far=1.6,v=.24:(lambda t:far*max(0,min(1,(t-t0)/v))**1.6)
# ---- places
ST=lambda *names,near=False,mid=0.,x=(-14,14),cross=True,props=False,**k:dict(names=list(names),near=near,mid=mid,x=x,props=props,**({'cross':(-1.9,1.9)} if cross else {}),**k)
HOME=('RUG EXCHANGE','HATS AND LIDS','SOLE MATES','SOUP'); SIG=(2.55,2.42); CARPETSHOP=('GRAND HOTEL','CLOCKS','BUTTONS'); TONY=("TONY'S PIZZA",'SOUP','CLOCKS')
KP=(1.30,-5.02); JP=(-.72,-5.02)         # where the two of them wait
OPR=dict(x=-.02,z=1.30,size=.20,roll=.25)     # the print he gets on his chest
GR=(-.15,3.35)                       # Granny
BACK=dict(at=(.55,-10.6,2.05),look=(.32,1.5,1.62),lens=44,fstop=11,focus=(0,1.,1.5))
WALL=4.9
def P1(n=99):
    """what he touched outside Granny's"""
    w=(0,-1,0); L=[((-.95,WALL-.08,1.35),w,(.2,0,1),.30),((.98,WALL-.08,1.75),w,(-.3,0,1),.30),((-1.65,WALL-.03,1.05),w,(.1,0,1),.30),((1.75,WALL-.03,1.30),w,(.5,0,1),.30),((-2.35,WALL-.03,1.75),w,(-.2,0,1),.30),((.05,WALL-.08,1.15),w,(0,0,1),.30),((2.45,WALL-.03,.95),w,(.1,0,1),.30)]
    L+=[((x,y,WK),(0,0,1),(cos(a),sin(a),0),.26) for x,y,a in((-.75,2.75,1.2),(.45,2.62,2.0),(-1.55,3.05,.4),(.95,3.35,1.4),(-.35,2.40,1.7),(1.55,2.85,2.6),(-1.15,2.35,1.),(.20,3.95,1.5))]; return RH.prints(L[:n])
P0=[((SIG[0]-.02,SIG[1]-.055,1.25),(0,-1,0),(0,0,1),.17)]
EAT=lambda **k:dict(hands=HANDS(L=BAG,R=MUNCH(.1)),face=CHEW(.1),**k)
# ================================================================ 1. the law
SH('They wait','4.0' and 3.2,'Wide, from behind','Two officers wait to cross. The light shows a red hand. Across the road, Granny stands on her rug, and a clown is coming.',set=ST(*HOME),
   k=P(KP,180,hands=HANDS(HIPS,HIPS),look=at_(0,3,1.5)),j=P(JP,180,look=at_(0,3,1.5)),g=P(GR,0,hands=HANDS(BELT,BELT),look=at_(.3,-6,1.4),face=SMILE),
   c=P((-4.85,3.0),90,clip='07_01',t0=.25,walkc=(.4,1.4),time=.8,hands=HANDS(BAG,MUNCH(.2,.8)),look=lambda t:(V((GR[0],GR[1],.2)),.9)),
   do=[RH.signal(SIG),RH.carpet('persian',(GR[0],GR[1]-.15),1.9,1.25,180),RH.held()],cam=BACK,board=[1.6])
c0=(-1.42,3.12); R0=dict(at=(GR[0],GR[1]-.15),W=1.9,D=1.25,yaw=180,z=WK)
def edgehands(r,b=(.14,-.14),t0=0.,t1=99.):
    """both hands on the edge of a rug"""
    E=[RH.edge(r,x) for x in b]
    def go(t,a):
        if not t0<=t<t1: return {}
        w=ramp(t,t0,.25) if t0>0 else 1.; o={}
        for S,e in zip(('Left','Right'),E): p=e(t); s=a.chest(t)[0]; q=(p-s).normalized(); o[S]=dict(at=p-q*.09+V((0,0,.02)),dir=q,palm=V((0,0,-1)),grip=60,pole=a.world(t).to_3x3()@V(((1 if S=='Left' else -1)*.8,.3,-.3)),w=w)
        return o
    return go
BEND=lambda t0,d=.3,k=1.:(lambda t:(lambda u:dict(hip=(0,-.20*u,-.36*u),pelvis=(34*u,0,0),chest=(62*u,0,0),knee=.6,feet=dict(Left=(.08*u,.05*u,0,16*u),Right=(.08*u,-.05*u,0,16*u))))(k*ramp(t,t0,d)))
SH('A rug',2.9,'Medium','The clown never stops eating. He looks down. "Ooh! A rug!" He takes hold of the end of it.',set=ST(*HOME),vo=[('c_ooh',.45)],
   g=P(GR,0,hands=HANDS(BELT,BELT),look=at_(1.0,-6,1.5),face=SMILE),c=P(c0,62,dance=BEND(1.95,.45),hands=HANDS(BAG,[[0,ATE],[.35,pose((.10,.36,.02),(-.2,.9,.1),(-1,0,-.3),16)]],extra=edgehands(dict(R0,lift=lambda t:.16*ramp(t,2.4,.3)),t0=2.0)),look=looks((0,(GR[0],-1,1.4)),(.35,(-.55,2.3,.80)),(1.9,(-.7,3.2,.1))),face={'shock':[[0,0],[.35,0],[.55,.9],[1.4,.4]],'smile':[[0,0],[.5,0],[.8,.9]]}),
   do=[RH.carpet('persian',R0['at'],1.9,1.25,180,lift=lambda t:.16*ramp(t,2.4,.3)),RH.held(t1=2.02)],cam=dict(at=[[0,(-.55,-.35,1.55)],[2.9,(-.60,-.05,1.45)]],look=[[0,(-.75,3.2,1.22)],[2.9,(-.78,3.2,1.05)]],lens=31,focus='c'),board=[.95,2.6])
y0=.55; RY=dict(R0,pull=YANK(y0,1.5,.22),lift=lambda t:.35*ramp(t,0,.4)+.6*ramp(t,y0,.18))
SH('Pulled',2.7,'Wide, from behind','He pulls. Granny goes up, and then she goes down. "He\'s pulling her rug."',set=ST(*HOME),vo=[('k_pull',1.15)],thud=[y0+.62],
   k=P(KP,180,hands=HANDS(HIPS,HIPS),look=at_(0,3,1.2),dance=TALK([1.3,2.0])),j=P(JP,180,look=at_(0,3,1.2)),g=P(GR,0,dance=LEGSUP(y0),fling=flop(y0,.55,70,(1,0,0),(0,.05),.26,y0+.64) if 0 else flop(y0,.55,-75,(1,0,0),(0,.05),.26,y0+.64),plant=False,hands=HANDS(FLAIL(y0),FLAIL(y0)),look=None,face={'shock':[[0,0],[y0,0],[y0+.1,1.2]]}),
   c=P((-1.55,3.12),90,dance=lambda t:{**BEND(-1)(t),'chest':(62-74*ramp(t,y0,.2),0,0),'pelvis':(34-50*ramp(t,y0,.2),0,0),'hip':(0,-.20-.05*ramp(t,y0,.2),-.30)},hands=HANDS(HANG,HANG,extra=edgehands(RY)),look=at_(-.2,3.2,.6)),
   do=[RH.signal(SIG),RH.carpet('persian',**{k:v for k,v in RY.items()}),RH.dust(y0+.62,GR,16,2,.16)],cam=BACK,board=[y0+.2,y0+1.3])
del S_[-1]['g']['look']
SH('There goes my rug',2.7,'Medium','Granny, on the ground. "There goes my rug." Behind her the clown walks off with it, and touches everything.',set=ST(*HOME),vo=[('g_rug',.45)],
   g=P(GR,24,**SITD(0,10,GSIT),hands=HANDS(LAP,LAP),look=looks((0,(.2,-3,.9)),(1.9,(1.6,2.,1.2))),face={'smile':[[0,.1]],'sad':[[0,.25]]}),
   c=P((.35,4.05),90,clip='07_01',t0=.2,walkc=(.4,1.4),time=.75,hands=HANDS(BAG,MUNCH(.1,.8)),look=lambda t:(V((3,3.4,1.5)),.7),face=CHEW(.1,.8)),
   do=[RH.underarm('persian'),RH.held(),P1(8)],cam=dict(at=[[0,(-.05,.05,.95)],[2.7,(-.02,.30,.95)]],look=(.12,3.4,.86),lens=32,focus='g'),board=[1.1])
SH('So we wait',3.8,'Two-shot','The officers have seen everything. "Red hand." There is not one car. "So, we wait."',set=ST('TEA','HATS AND LIDS','SOUP','CLOCKS',near=True),vo=[('j_red1',.55),('k_wait1',2.45)],
   k=P((.42,-5.02),180,hands=HANDS(HIPS,HIPS),look=looks((0,(-.3,3,1.1)),(1.0,(-1.5,2.4,2.9)),(2.2,(-.3,3,1.2))),dance=TALK([2.6,3.0])),j=P((-.42,-5.02),180,look=looks((0,(.3,3,1.1)),(.35,(-2.4,2.4,2.9)),(3.2,(0,3,1.5))),dance=TALK([.8]),hands=HANDS([[0,HANG],[.35,pose((.22,.34,.24),(.15,.75,.75),(-.5,-.2,-.8),70,point=1)],[1.9,HANG]] if 0 else HANG,HANG)),
   cam=dict(at=[[0,(0,-1.55,1.55)],[4.2,(0,-1.85,1.55)]],look=(0,-5.0,1.52),lens=38,focus='k'),board=[1.0,3.0])
SH('The red hand',2.4,'Insert','The red hand. They look at it for a while. Ding: a little white man.',set=ST(*HOME),do=[RH.signal(SIG,((-9,'hand'),(1.55,'man')))],cam=dict(at=[[0,(2.0,-.95,2.62)],[2.4,(2.05,-.70,2.66)]],look=(2.53,2.4,2.98),lens=46,focus=(2.55,2.3,2.9)),board=[.8,2.1])
# ================================================================ 2. the first crime scene
gk=P((1.02,3.05),318,hands=HANDS(HIPS,pose((.12,.32,-.02),(-.4,.8,.4),(-.4,-.3,-.8),50)),look=at_(-.15,3.3,.95))
SH('Who pulled your rug?',2.9,'Wide','They cross when it says so. Every door, window and stone has an orange hand on it. "Ma\'am. Who pulled your rug?"',set=ST(*HOME),vo=[('k_who',.35)],
   k=dict(gk,dance=TALK([.5,1.3,2.0])),j=P((1.95,3.35),300,look=looks((0,(-1.65,4.8,1.)),(1.2,(-.2,3.3,1.0)))),g=P(GR,24,**SITD(0,6,GSIT),hands=HANDS(LAP,LAP),look=at_(1.0,3.,1.75)),c=P((-1.28,3.55),14,**EAT(look=looks((0,(-.1,3.3,1.)),(1.4,(1.0,3.,1.7)))) ),
   do=[P1(),RH.underarm('persian'),RH.held()],cam=dict(at=[[0,(.15,-2.35,1.75)],[2.9,(.15,-1.95,1.70)]],look=(.15,3.5,1.18),lens=29,focus=(0,3.3,1.2)),board=[1.4])
def pointat(p,t0,who='Right',up=.0):
    def go(t,a):
        s=a.chest(t)[0]+a.world(t).to_3x3()@V((-.17 if who=='Right' else .17,0,.10)); q=(V(p)-s).normalized(); return {who:dict(at=s+q*.47,dir=q,palm=V((0,0,-1)),grip=70,point=1,pole=V((0,.1,-1)),w=ramp(t,t0,.22))}
    return go
SH('That clown',2.5,'Two-shot','Granny does not need to look. "That clown." He is right there. He has the rug under his arm.',set=ST(*HOME),vo=[('g_him',.55)],
   g=P(GR,24,**SITD(0,6,GSIT),hands=HANDS(LAP,LAP,extra=pointat((-1.28,3.45,1.30),.35)),look=at_(1.0,2.4,1.6),face={'frown':[[0,.4]]}),c=P((-1.12,3.62),12,**EAT(look=looks((0,(.8,1.0,1.6)),(.75,(-.15,3.3,.9)),(1.5,(1.0,1.6,1.7))))),
   do=[P1(),RH.underarm('persian'),RH.held()],cam=dict(at=[[0,(-.35,-.55,1.38)],[2.5,(-.40,-.30,1.38)]],look=(-.62,3.45,1.10),lens=30,focus='c'),board=[1.3])
def reach(S,to,palm=(0,.3,-1),dir=None,grip=50,t0=None,d=.25):
    """a hand at a place in the room: to is a point or keys [[second, point], ...]"""
    def go(t,a):
        p=V(to) if not isinstance(to[0],(list,tuple)) else V(to[0][1])
        if isinstance(to[0],(list,tuple)):
            for x,q in to[1:]: p=p.lerp(V(q),smooth((t-x)/d))
        c=a.chest(t)[0]; return {S:dict(at=p,dir=V(dir) if dir else (p-c).normalized(),palm=a.world(t).to_3x3()@V((1 if S=='Right' else -1,0,.1)),grip=grip,pole=V((0,.2,-1)),w=1. if t0 is None else ramp(t,t0,d))}
    return go
cc=(-.30,3.35)
SH('Show us your hands',3.6,'Medium','"Sir. Show us your hands." He holds them up. They could not be more orange.',set=ST(*HOME),vo=[('j_hands',.20)],
   c=P(cc,18,hands=HANDS([[0,BAG],[2.05,SHOW]],[[0,INBAG],[2.05,SHOW]],d=.28),look=looks((0,(.2,1.,1.6)),(2.9,(-.55,2.9,1.45)),(3.3,(.5,1.,1.6))),face={'shock':[[0,.2],[2.0,.2],[2.2,.5]],'smile':[[0,0],[2.1,0],[2.4,.9]]}),
   j=P((.98,2.55),140,look=at_(-.3,3.3,1.55),hands=HANDS(CHARTL if 0 else HANG,pose((.05,.30,-.20),(-.2,.7,.4),(-1,0,0),50)),dance=TALK([.4,1.2])),do=[P1(),RH.underarm('persian'),RH.held(t1=2.10),RH.showchart('j','Right',(0,-3,1.2))],cam=dict(at=[[0,(-.05,.35,1.52)],[1.9,(-.05,.45,1.52)],[2.4,(-.12,.95,1.52)],[3.6,(-.14,1.0,1.52)]],look=[[0,(.12,3.3,1.38)],[1.9,(.12,3.3,1.38)],[2.4,(-.2,3.3,1.43)]],lens=30,focus='c'),board=[1.0,3.1])
SH("That's orange",2.6,'Close-up','The officer has a colour chart. RED. ORANGE. YELLOW. She holds it next to his hand. "That\'s orange."',set=ST(*HOME),vo=[('j_orange1',.75)],
   c=P(cc,8,hands=HANDS(SHOW,pose((.36,.36,.08),(.05,.05,1),(0,1,0),2,(.8,0,-.7))),look=looks((0,(-1.1,2.7,1.45)),(1.6,(-.2,0,1.6))),face=SMILE),j=P((-1.36,2.98),322,look=looks((0,(-.75,2.8,1.4)),(2.0,(.3,1.5,1.6))),hands=HANDS(HANG,HANG,extra=reach('Left',(-.90,2.72,1.17))),dance=TALK([.95,1.5])),do=[P1(6),RH.underarm('persian'),RH.showchart('j','Left',(-.75,-3,1.4),size=.80)],
   cam=dict(at=[[0,(-.62,.80,1.50)],[2.6,(-.62,.92,1.50)]],look=(-.66,3.0,1.44),lens=34,fstop=11,focus=(-.6,2.9,1.45)),board=[1.4])
patx=lambda t,a:(lambda o,u:{'Right':dict(at=o+V((-.03-.20*(1-u),-.10-.18*(1-u),-.06)),dir=V((.35,.3,.9)),palm=V((.6,.8,0)),grip=4,pole=V((-.6,.2,-1)),w=ramp(t,4.02,.24)*(1-ramp(t,5.05,.3)))})(PATP,ramp(t,4.12,.16)*(1-ramp(t,4.95,.2)))
PATP=V((.43,3.05,1.42))
SH('Free to go',5.7,'Two-shot','"The law says, red handed. You\'re free to go." The clown is moved. "I hope you catch him!" He pats the officer on the chest, and that stays there for the rest of the film.',set=ST(*HOME),vo=[('k_law',.20),('k_free',2.20),('c_catch',4.10)],
   k=P((.50,3.30),332,hands=HANDS(HIPS,HIPS),look=at_(-.42,2.95,1.62),dance=TALK([.5,1.4,2.5,2.9]),stuck=[dict(OPR,t=4.3)]),c=P((-.22,2.98),44,hands=HANDS(BAG,MUNCH(.1,.95,4),extra=patx),look=looks((0,(.6,2.6,1.66)),(1.15,(.35,.9,1.5)),(2.35,(.6,2.7,1.66)),(3.0,(.4,1.0,1.6)),(3.8,(.6,2.85,1.66))),face={'aa':CHEW(.1,.95,4)['aa'],'smile':[[0,0],[3.5,0],[4.0,.9]],'shock':[[0,0],[3.6,0],[4.,.3]]}),
   do=[P1(),RH.underarm('persian'),RH.held()],cam=dict(at=[[0,(.12,.55,1.56)],[6.1,(.14,.80,1.54)]],look=(.14,3.2,1.44),lens=33,focus='k'),board=[1.2,4.5,5.6])
# ================================================================ 3. somebody ruined it
SH('My very own rug',2.9,'Full','Round the corner he rolls it out and sits on it. "Finally! My very own rug!"',set=ST('BUTTONS','SOLE MATES','SOUP',cross=False,hue=2),vo=[('c_own',.35)],
   c=P((0,3.35),0,**SITD(0,4),hands=HANDS(BAG,[[0,INBAG],[1.0,pose((.40,.22,-.52),(.2,.9,-.2),(0,0,-1),2,(1,-.2,.2))]]),look=looks((0,(.1,-3,1.2)),(2.1,(-.55,3.1,.2))),face={'smile':[[0,1.]]}),
   do=[RH.carpet('persian',(0,3.15),2.1,1.45,0),RH.held()],cam=dict(at=[[0,(.1,-.55,1.35)],[2.9,(.05,-.10,1.30)]],look=(0,3.25,.78),lens=30,focus='c'),board=[1.2])
SH('Somebody got orange on it',3.1,'High angle','He lifts his hand. There is an orange hand under it. They are everywhere. "Hey! Somebody got orange on it!"',set=ST('BUTTONS','SOLE MATES','SOUP',cross=False,hue=2),vo=[('c_some',.65)],
   c=P((0,3.35),0,**SITD(0,6),hands=HANDS(BAG,[[0,pose((.40,.24,-.53),(.2,.9,-.2),(0,0,-1),2,(1,-.2,.2))],[.25,pose((.36,.40,-.16),(.3,.5,.8),(0,1,-.2),4,(1,-.2,-.3))]]),look=looks((0,(-.5,2.9,.15)),(.60,(.6,2.2,.3)),(1.05,(-.1,0,2.1))),face={'shock':[[0,.1],[.35,1.2]],'smile':[[0,.6],[.35,-.3]]}),
   do=[RH.carpet('persian_o',(0,3.15),2.1,1.45,0),RH.held()],cam=dict(at=[[0,(-.10,.62,2.15)],[3.1,(-.05,.85,2.02)]],look=(0,3.05,.55),lens=29,focus='c'),board=[.15,1.8])
SH('He ruined it',4.0,'Two-shot','Granny gets her rug back. "Here. He ruined it." "Thank you, dear."',set=ST(*HOME),vo=[('c_ruined',.35),('g_thanks',2.30)],
   g=P(GR,24,**SITD(0,6,GSIT),hands=HANDS([[0,LAP],[.95,pose((.24,.40,-.22),(-.2,.9,.3),(-.5,0,.8),24,(1,0,-.4))]],[[0,LAP],[.95,pose((.24,.40,-.22),(-.2,.9,.3),(-.5,0,.8),24,(1,0,-.4))]]),look=looks((0,(-1.0,3.0,1.6)),(1.2,(-.2,2.5,.6)),(2.2,(-1.0,3.0,1.6))),face={'smile':[[0,0],[2.1,0],[2.4,.7]]}),
   c=P((-1.12,3.10),58,dance=lambda t:swing(t),hands=HANDS([[0,BAG]],[[0,pose((.05,.42,-.10),(-.3,.8,-.3),(-.4,0,.9),30)],[1.1,HANG],[1.8,INBAG]]),look=looks((0,(.1,2.3,1.15)),(1.3,(.1,1.2,1.4)),(2.4,(.05,2.5,1.1))),face={'frown':[[0,.3]],'sad':[[0,.5]]}),
   do=[P1(),RH.held(),lambda R:__import__('shots').giveback(R)],cam=dict(at=[[0,(-.45,-.35,1.45)],[4.0,(-.42,-.15,1.42)]],look=(-.55,3.3,1.02),lens=31,focus='g'),board=[.6,2.8])
def giveback(R):
    o=RH.roll('persian_o',1.2,.10); a=V((-.72,2.92,1.05)); b=V((GR[0],GR[1]-.42,.46))
    for f in R.fr: t=R.T(f); u=ramp(t,.75,.32); p=a.lerp(b,u); p.z+=.10*sin(pi*u); R.key(o,Matrix.Translation(p)@Matrix.Rotation(pi/2,4,'Y')@Matrix.Rotation(.3*u,4,'X'),f)
WIG=pose((.13,.02,.44),(-.55,-.2,.8),(-.6,0,-.7),40,(1,.1,.2)); READ=pose((.08,.36,-.12),(-.3,.8,.5),(-1,0,.1),42,(.9,-.1,-.5))
SH('Not yet',3.6,'Medium close-up','The bag is empty. He reaches into his wig and takes out a red one: HOT. EMERGENCY ONLY. He thinks about it. "Not yet." It goes back in.',set=ST('BUTTONS','SOLE MATES','SOUP',cross=False,hue=2),vo=[('c_not',1.95)],
   c=P((0,3.2),0,hands=HANDS(BAG,[[0,INBAG],[.25,WIG],[.80,READ],[2.75,WIG]],d=.30),look=looks((0,(.2,2.7,1.2)),(.3,(0,0,1.7)),(1.0,(-.05,2.7,1.38)),(1.9,(0,0,1.6))),face={'shock':[[0,.3],[1.0,.3],[1.2,.8],[1.9,.1]],'frown':[[0,0],[1.8,0],[2.,.3]]}),
   do=[RH.held(full=.25),RH.held(True,S='Right',t0=.50,t1=3.05,off=(0,-.03,.06))],cam=dict(at=[[0,(.03,.95,1.62)],[3.6,(.03,1.10,1.62)]],look=(0,3.1,1.52),lens=36,focus='c'),board=[.6,1.6])
# ================================================================ 4. the red carpet
zR=dict(at=(0,3.0),W=4.4,D=1.05,yaw=180,z=WK)
SH('My carpet',3.6,'Full','The Zebra comes home. "This, is my carpet." It is red, it is his, and the clown has the other end. "I need a clean rug."',set=ST(*CARPETSHOP,cross=False,hue=4),vo=[('z_mine',.25),('c_clean',2.25)],
   z=P((.95,3.05),338,hands=HANDS(pose((.36,.12,.02),(.6,.5,.5),(0,.3,1),10),pose((.24,.26,-.36),(0,1,-.1),(-1,0,0),70)),look=looks((0,(.3,-4,1.7)),(1.9,(2.5,-3,1.8))),face={'smile':[[0,.7]],'lid':[[0,.5]]},dance=TALK([.5,1.4],1.)),
   c=P((-2.35,3.0),75,dance=BEND(1.9,.4),hands=HANDS([[0,BAG]],MUNCH(.1,.9,1),extra=edgehands(zR,t0=1.95)),look=looks((0,(-.5,3,.2)),(2.2,(-1.5,3,.2))),face={'smile':[[0,.2],[1.5,.9]]}),
   do=[RH.carpet('redc',**zR),RH.held(t1=1.97),lambda R:__import__('shots').zcane(R)],cam=dict(at=[[0,(-.35,-1.95,1.45)],[3.6,(-.50,-1.60,1.42)]],look=(-.45,3.2,1.25),lens=27,focus='z'),board=[.9,3.0])
def zcane(R,drop=None):
    import zebra as Z
    o=Z.cane(); o.rotation_mode='QUATERNION'; a=R.A['z']
    for f in R.fr:
        t=R.T(f); g=a.grip('Right',t).translation; u=0 if drop is None else max(0,t-drop)
        if u<=0: R.key(o,Matrix.Translation(g)@Matrix.Rotation(-.10,4,'X'),f)
        else: g0=a.grip('Right',drop).translation; p=g0+V((.9*u,-.6*u,3.2*u-4.9*u*u)); p.z=max(p.z,.2); R.key(o,Matrix.Translation(p)@Matrix.Rotation(min(u,.7)*9,4,'Y'),f)
yz=.30; zY=dict(zR,pull=YANK(yz,2.6,.26),lift=lambda t:.30*ramp(t,0,.2)+.6*ramp(t,yz,.18))
SH('Pulled again',1.7,'Full, low','He pulls. A zebra in a fur coat goes up feet first.',set=ST(*CARPETSHOP,cross=False,hue=4),thud=[yz+.78],
   z=P((.75,3.05),350,dance=LEGSUP(yz),fling=flop(yz,.80,-100,(1,0,0),(-.1,.05),.26,yz+.80),plant=False,hands=HANDS(FLAIL(yz),FLAIL(yz)),face={'shock':[[0,.2],[yz,1.2]],'lid':[[0,.4],[yz,0]],'perk':[[0,0],[yz,1]]}),
   c=P((-2.35,3.0),90,dance=lambda t:{**BEND(-1)(t),'chest':(62-74*ramp(t,yz,.2),0,0),'pelvis':(34-50*ramp(t,yz,.2),0,0),'hip':(0,-.25,-.30)},hands=HANDS(HANG,HANG,extra=edgehands(zY)),look=at_(0,3.,.8),face={'smile':[[0,.6]],'shock':[[0,.4]]}),
   do=[RH.carpet('redc',**zY),lambda R:zcane(R,yz+.05),RH.dust(yz+.78,(.6,3.05),18,3,.18)],cam=dict(at=(-.15,-1.6,.72),look=[[0,(-.30,3.1,1.02)],[.5,(-.15,3.1,1.22)],[1.7,(-.15,3.1,1.0)]],lens=27,focus=(.5,3.,1.)),board=[.62,1.4])
ZL=dict(fling=lambda t:(V((0,0,.21-.95)),Q_((1,0,0),math.radians(-90))),plant=False,dance=LEGSUP(-9))
PZ=[((x,WALL-.05,z),(0,-1,0),(r,0,1),.30) for x,z,r in((-1.0,1.5,.2),(.95,1.2,-.3),(1.8,1.7,.1),(-1.8,1.05,.4),(-2.5,1.7,0))]+[((x,y,WK),(0,0,1),(cos(a),sin(a),0),.26) for x,y,a in((-.9,2.6,1.2),(.3,2.5,2.),(1.3,2.7,.8),(-1.6,2.9,1.6))]
SH('Still orange',4.4,'Two-shot','The officers are there at once. The clown knows the way this goes. "Still orange." Then the chart finds the carpet. "That is red."',set=ST(*CARPETSHOP,cross=False,hue=4),vo=[('j_orange2',.55),('j_red2',2.75)],
   c=P((-.42,3.15),14,hands=HANDS(SHOW,SHOW),look=looks((0,(.2,1.,1.6)),(2.5,(.25,1.7,1.15))),face={'smile':[[0,.8],[2.4,.8],[2.8,.1]],'shock':[[0,0],[2.5,0],[2.9,.7]]}),j=P((.78,3.15),38,hands=HANDS(HANG,HANG,extra=reach('Right',[[0,(.22,2.78,1.24)],[2.35,(.28,2.62,1.02)]])),look=looks((0,(-.25,2.8,1.45)),(2.3,(-.1,2.7,1.1))),dance=TALK([.8,3.0,3.5])),
   do=[RH.prints(PZ),RH.underarm('redc',L=1.45,off=(.27,.06,-.16),pitch=12,r=.11),RH.showchart('j','Right',(.4,-3,1.3),size=.80)],cam=dict(at=[[0,(.10,.55,1.52)],[2.3,(.10,.62,1.50)],[2.9,(.05,.75,1.36)],[4.4,(.05,.82,1.35)]],look=[[0,(.10,3.1,1.40)],[2.3,(.10,3.1,1.40)],[2.9,(.08,3.0,1.27)]],lens=30,fstop=11,focus='c'),board=[1.2,3.6])
SH('Under arrest',2.9,'Medium','The carpet stands up straight, in handcuffs. "Carpet, you are under arrest."',set=ST(*CARPETSHOP,cross=False,hue=4),vo=[('k_arrest',.40)],
   k=P((.62,3.2),332,hands=HANDS(pose((.05,.36,-.12),(-.5,.7,.2),(0,0,-1),60),pose((.16,.34,.16),(.05,.7,.7),(-.6,-.2,-.6),70,point=1)),look=at_(-.42,2.95,1.55),dance=TALK([.6,1.3,1.8]),stuck=[OPR]),do=[RH.prints(PZ),RH.standing('redc',(-.42,3.0),L=1.62,r=.135,turn=.1)],cam=dict(at=[[0,(.05,.45,1.42)],[2.9,(.05,.62,1.40)]],look=(.12,3.1,1.12),lens=30,focus='k'),board=[1.3])
SH("Where it's going",3.9,'High two-shot','"That is my carpet!" "Not where it\'s going."',set=ST(*CARPETSHOP,cross=False,hue=4),vo=[('z_that',.25),('k_going',2.25)],
   z=P((-.72,2.95),20,**SITD(0,4,ZSIT),hands=HANDS([[0,pose((.30,.40,-.05),(.1,.8,.6),(0,0,1),8)],[1.55,LAP]],[[0,LAP]]),look=looks((0,(.9,2.0,1.35)),(1.7,(.8,3.4,1.5))),face={'frown':[[0,.6]],'shock':[[0,.4]],'lid':[[0,.1]]}),k=P((.72,3.95),348,hands=HANDS(HIPS,pose((.40,.12,-.06),(.8,.4,.2),(0,-.2,-1),30)),look=looks((0,(-.5,3.0,.4)),(3.3,(0,-1,1.5))),dance=TALK([2.5,3.0]),stuck=[OPR]),do=[RH.prints(PZ),RH.standing('redc',(.12,3.95),L=1.62,r=.135)],
   cam=dict(at=[[0,(-.10,-.05,1.95)],[3.9,(-.06,.20,1.90)]],look=(.0,3.45,.92),lens=28,fstop=11,focus=(0,3.2,.8)),board=[.9,2.9])
# ================================================================ 5. an honest rug
MATC=(.95,3.95)
SH('An honest rug',3.0,'Medium','No rug. Just him and a bag. "I need an honest rug." And there it is: WELCOME.',set=ST(*TONY,cross=False,hue=3),vo=[('c_honest',.45)],
   c=P((-.55,3.25),6,hands=HANDS(BAG,MUNCH(-.6,.95,1)),look=looks((0,(-.3,0,1.2)),(2.25,(.95,2.5,.75)),d=.3),face={'sad':[[0,.9],[2.2,.9],[2.5,0]],'shock':[[0,0],[2.3,0],[2.6,.9]],'smile':[[0,0],[2.4,0],[2.7,.8]]}),
   do=[RH.held(),RH.welcome(flat(MATC) if 0 else RH.flat(MATC))],cam=dict(at=[[0,(-.35,.55,1.62)],[2.2,(-.35,.65,1.60)],[3.0,(-.10,.25,1.72)]],look=[[0,(-.45,3.2,1.42)],[2.2,(-.45,3.2,1.40)],[3.0,(.05,3.4,.92)]],lens=31,focus='c'),board=[1.2,2.85])
CK=(.10,3.55); POT=lambda t:0
def potgo(R,t0=None,who='o'):
    e=RH.pot(); a=R.A[who]
    for f in R.fr:
        t=R.T(f); hold=lambda s:(a.grip('Left',s).translation+a.grip('Right',s).translation)/2+V((0,0,-.16))
        if t0 is None or t<t0: R.key(e,Matrix.Translation(hold(t)),f)
        else: u=t-t0; p=hold(t0)+V((.0,-.35*u,4.0*u-4.9*u*u)); p.z=max(p.z,WK); R.key(e,Matrix.Translation(p)@Matrix.Rotation(min(u,.8)*6.5,4,'X'),f)
POTH=pose((.235,.33,-.14),(-.1,.9,-.1),(-1,0,0),50,(.9,-.2,-.6))
SH('Fresh sauce',2.1,'Medium wide',"Tony's cook is on his own doormat with a pot. \"Fresh sauce!\" A pair of orange hands comes in at the bottom.",set=ST(*TONY,cross=False,hue=3),vo=[('o_sauce',.40)],
   o=P(CK,0,hands=HANDS(POTH,POTH),look=looks((0,(.8,-4,1.6)),(1.3,(-1.5,-4,1.6))),face={'yell':[[0,0]],'smile':[[0,.6]]},dance=TALK([.6,.9],0,1.6)),c=P((-1.05,3.42),80,dance=BEND(-1),hands=HANDS(HANG,HANG,extra=lambda t,a:{S:dict(at=V((-.50+.02*sin(t*9)-.10*(1-ramp(t,.5,.4)),3.46+dy,.20)),dir=V((1,0,-.25)),palm=V((0,0,-1)),grip=8+50*ramp(t,1.2,.2),pole=V((-.2,sy,.4))) for S,dy,sy in(('Left',.10,1),('Right',-.14,-1))}),look=at_(0,3.5,.3),face={'smile':[[0,1.]]}),
   do=[RH.welcome(RH.flat((CK[0],CK[1]-.06))),lambda R:potgo(R)],cam=dict(at=[[0,(-.25,-.15,1.25)],[2.1,(-.27,.15,1.18)]],look=(-.22,3.5,.98),lens=29,focus='o'),board=[.7,1.7])
yo=.22
SH('And again',1.5,'Low angle','Up goes the mat, up goes the pot, up goes the cook.',set=ST(*TONY,cross=False,hue=3),thud=[yo+.74],
   o=P(CK,0,dance=LEGSUP(yo),fling=flop(yo,.70,-95,(1,0,0),(.1,.0),.26,yo+.75),plant=False,hands=HANDS([[0,POTH],[yo,pose((.50,.20,.35),(.7,.2,.7),(0,1,0),4)]],[[0,POTH],[yo,pose((.50,.20,.35),(.7,.2,.7),(0,1,0),4)]],d=.14),face={'shock':[[0,0],[yo,1.3]],'aa':[[0,0],[yo,.9]]},paint=[(0,RH.RED,0.),(yo+.2,RH.RED,0.),(yo+.4,RH.RED,1.)]),
   c=P((-1.05,3.42),80,dance=lambda t:{**BEND(-1)(t),'chest':(62-70*ramp(t,yo,.18),0,0),'pelvis':(34-46*ramp(t,yo,.18),0,0),'hip':(0,-.25,-.30)},hands=HANDS(HANG,HANG,extra=lambda t,a:(lambda p:{S:dict(at=p+V((-.03,dy,0)),dir=V((1,0,.1)),palm=V((0,0,-1)),grip=60,pole=V((-.2,sy,-.2))) for S,dy,sy in(('Left',.16,1),('Right',-.16,-1))})(yankp(t))),look=at_(0,3.5,1.),face={'smile':[[0,1.]]}),
   do=[RH.welcome(lambda t,R:Matrix.Translation(yankp(t)+V((.48*cos(.9*ramp(t,yo,.2)),0,.48*sin(.9*ramp(t,yo,.2)))))@Matrix.Rotation(-.9*ramp(t,yo,.2),4,'Y')@Matrix.Rotation(-pi/2,4,'X')),lambda R:potgo(R,yo+.04),RH.splash(yo+.12,lambda R:V((CK[0],CK[1]-.35,1.35)),46,(0,-.3,2.6),1.2,4,size=.034),RH.dust(yo+.74,CK,14,5,.16)],
   cam=dict(at=(-.20,-.45,.55),look=[[0,(-.2,3.5,1.0)],[.5,(-.1,3.5,1.38)],[1.5,(-.1,3.5,.85)]],lens=27,focus=(0,3.5,1.)),board=[.55,1.35])
def yankp(t): u=ramp(t,yo,.20); return V((-.40-.42*u,3.46,WK+.03+.95*u))
SAUCE=lambda R:[RH.blob((CK[0],CK[1]-.55,WK),.72,3),RH.blob((CK[0]+.75,CK[1]-.95,WK),.22,5),RH.blob((CK[0]-.80,CK[1]-.45,WK),.18,6)]
def potfallen(R,at=(.95,3.0)): e=RH.pot(); e.matrix_world=Matrix.Translation((*at,WK+.18))@Matrix.Rotation(1.2,4,'Z')@Matrix.Rotation(pi/2,4,'X')
def potdown(R): e=RH.pot(); [R.key(e,Matrix.Translation((.98,3.05,WK+.185))@Matrix.Rotation(1.1,4,'Z')@Matrix.Rotation(pi/2,4,'X'),f) for f in(R.fr[0],R.fr[-1])]
RP=[[0,RH.RED,1.]]; COOKUP=pose((.30,.30,.24),(.2,.1,1),(-.1,1,0),4,(.9,0,-.5))
CSIT=lambda **k:P(CK,0,**SITD(0,2),paint=[(0,RH.RED,1.)],**k)
SH('He took my mat',2.2,'Medium','He sits up in it. "He took my mat!" Both hands in the air, and both of them red.',set=ST(*TONY,cross=False,hue=3),vo=[('o_mat',.40)],
   o=CSIT(hands=HANDS([[0,pose((.36,.12,-.45),(.3,.8,-.3),(0,0,-1),10)],[.28,COOKUP]],[[0,pose((.36,.12,-.45),(.3,.8,-.3),(0,0,-1),10)],[.28,COOKUP]]),look=at_(.5,-1,1.5),face={'manic':[[0,.8]],'shock':[[0,.5]]}),do=[lambda R:SAUCE(R),potdown],cam=dict(at=[[0,(.05,.35,1.15)],[2.2,(.05,.75,1.12)]],look=(.08,3.45,.86),lens=31,focus='o'),board=[1.1])
SH("That's red",2.0,'Close-up','The chart comes in next to one of them. "That\'s red."',set=ST(*TONY,cross=False,hue=3),vo=[('j_red3',.55)],
   o=CSIT(hands=HANDS(COOKUP,COOKUP),look=looks((0,(.75,2.6,1.35)),(1.2,(.2,-1,1.4))),face={'manic':[[0,.3]],'shock':[[0,.9]]}),j=P((1.10,3.50),62,dance=lambda t:dict(hip=(0,-.16,-.30),pelvis=(18,0,0),chest=(34,0,0),knee=.7),hands=HANDS(HANG,HANG,extra=reach('Right',(.60,2.86,.66))),look=at_(.2,2.9,1.0)),do=[lambda R:SAUCE(R),RH.showchart('j','Right',(.7,-3,1.1),size=.78)],
   cam=dict(at=[[0,(.38,1.00,1.22)],[2.0,(.38,1.10,1.22)]],look=(.42,3.2,1.12),lens=33,fstop=11,focus=(.4,3.1,1.1)),board=[1.0])
SH('Red handed',5.0,'Medium wide','"Red handed." Click. "It\'s only sauce!" "It\'s red."',set=ST(*TONY,cross=False,hue=3),vo=[('k_handed',.40),('o_its',2.05),('j_its',3.60)],
   o=P((0.,3.35),0,hands=HANDS([[0,COOKUP],[1.2,pose((.02,.36,-.10),(-.4,.9,.1),(-.8,0,-.3),30)]],[[0,COOKUP],[1.2,pose((.02,.34,-.14),(-.4,.9,.1),(-.8,0,-.3),30)]],d=.18),look=looks((0,(.8,3.2,1.6)),(2.0,(-.8,3.0,1.6))),face={'manic':[[0,.6]],'shock':[[0,.5]]},dance=TALK([2.3,2.7],0,1.8),paint=[(0,RH.RED,1.)]),
   k=P((.92,3.42),330,hands=HANDS(HIPS,[[0,pose((.14,.36,.0),(-.3,.8,.3),(-.8,0,-.3),50)],[1.0,pose((-.10,.42,-.12),(-.5,.8,0),(-.6,0,-.6),60)],[1.6,HIPS]]),look=at_(0,3.2,1.5),dance=TALK([.6]),stuck=[OPR]),j=P((-.95,3.42),28,hands=HANDS(pose((.12,.32,-.36),(-.3,.8,.2),(-1,0,0),50),HANG),look=looks((0,(0,3.2,1.3)),(3.3,(0,3.3,1.65))),dance=TALK([3.8])),
   do=[lambda R:cookcuffs(R,1.25),RH.showchart('j','Left',(-.7,-3,1.3),size=.75),lambda R:RH.blob((.5,2.75,WK),.42,3)],cam=dict(at=[[0,(0,.10,1.50)],[5.,(0,.40,1.48)]],look=(0,3.4,1.32),lens=29,focus='o'),board=[.8,2.6,4.2])
def cookcuffs(R,t0):
    a=R.A['o']; k=RH.M_('Cuff',(.62,.64,.68),.18,1.)
    for S in('Left','Right'):
        q=RH.mesh_torus(.052,.012,k); q.rotation_mode='QUATERNION'
        for f in R.fr: t=R.T(f); G,P_=a.solve(t); M=a.world(t); h=M@P_[S+'Hand']; d=(h-M@P_[S+'ForeArm']).normalized(); R.key(q,Matrix.Translation(h-d*.03)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),f); R.hide(q,t>=t0,f)
UNDERMAT=lambda who='c',t0=-9:(lambda t,R:(lambda a:Matrix.Translation(a.chest(t)[0])@a.world(t).to_3x3().to_4x4()@Matrix.Translation((.31,-.04,-.22))@Matrix.Rotation(math.radians(83),4,'Z')@Matrix.Rotation(-.06,4,'Y'))(R.A[who]))
SH('You got him',1.9,'Medium','The clown, with a doormat under his arm, has never been so relieved. "You got him!"',set=ST(*TONY,cross=False,hue=3),vo=[('c_got',.40)],
   c=P((-.1,3.2),8,hands=HANDS(BAG,[[0,INBAG],[.25,pose((.30,.26,.38),(.1,.1,1),(-.3,1,0),60)]]),look=at_(.5,0,1.6),face={'smile':[[0,.6],[.4,1.1]],'shock':[[0,.3]]},dance=TALK([.5,.8],0,-2.)),do=[RH.held(),RH.welcome(UNDERMAT())],cam=dict(at=[[0,(.05,.75,1.52)],[1.9,(.05,.90,1.52)]],look=(-.05,3.1,1.40),lens=33,focus='c'),board=[.9])
MS=(0,3.05); PR=[(-.30,-.14,RH.ORANGE,-9,.3),(.30,.12,RH.ORANGE,-9,-.4)]
SH('My rug is safe',3.6,'Medium, low','He sits down with it. "My rug is safe." He gives it a pat. He looks. There is an orange hand.',set=ST('BUTTONS','SOLE MATES','SOUP',cross=False,hue=2),vo=[('c_safe',.35)],
   c=P((.0,3.45),0,**SITD(0,6),hands=HANDS(BAG,[[0,INBAG],[1.45,pose((.42,.42,-.52),(0,1,-.15),(0,0,-1),2,(1,-.1,.1))],[1.85,pose((.42,.42,-.38),(0,1,.0),(0,0,-1),2,(1,-.1,.1))],[2.02,pose((.42,.42,-.52),(0,1,-.15),(0,0,-1),2,(1,-.1,.1))],[2.55,pose((.40,.36,-.10),(.3,.5,.8),(0,1,0),6,(1,-.1,-.3))]],d=.16),look=looks((0,(.1,-3,1.2)),(1.4,(-.3,2.9,.2)),(2.0,(.1,-2,1.2)),(2.75,(-.35,2.9,.2))),face={'smile':[[0,.9],[2.75,.9],[3.0,-.2]],'shock':[[0,0],[2.75,0],[3.,1.2]]}),
   do=[RH.held(),RH.welcome(RH.flat((-.10,2.92)),[(-.33,.02,RH.ORANGE,1.62,.0)])],cam=dict(at=[[0,(.0,.35,1.25)],[1.4,(-.02,.45,1.22)],[3.6,(-.12,.85,1.18)]],look=(-.05,3.2,.62),lens=30,focus='c'),board=[.9,3.3])
SH('Still out there',2.4,'Close-up','He looks up at the whole street. "He\'s still out there!"',set=ST('BUTTONS','SOLE MATES','SOUP',cross=False,hue=2),vo=[('c_still',.45)],
   c=P((.0,3.45),0,**SITD(0,2),hands=HANDS(BAG,pose((.30,.30,.10),(.2,.2,1),(-.2,1,0),10)),look=looks((0,(-.35,2.9,.2)),(.25,(-1.5,-2,1.3)),(1.3,(1.8,-2,1.3))),face={'shock':[[0,1.2]],'sad':[[0,.5]]}),do=[RH.held()],cam=dict(at=[[0,(.02,1.95,.98)],[.4,(.02,2.05,.98)],[2.4,(.02,2.30,.99)]],look=(.0,3.4,.90),lens=32,focus='c'),board=[.9])
# ================================================================ 6. the crossing again
CR=lambda y=-5.02:dict(k=(1.02,y),j=(-1.02,y),c=(.0,y),o=(1.92,y-.10),carpet=(2.55,y-.10)); C_=CR()
OCUFF=pose((.10,.34,-.20),(-.4,.9,.1),(-.8,0,-.3),30); COOK=lambda at=C_['o'],yaw=180,**k:P(at,yaw,**{**dict(hands=HANDS(OCUFF,OCUFF),look=lambda t:(V((0,6,1.5)),.6),paint=[(0,RH.RED,1.)],face={'frown':[[0,.5]]}),**k})
PRIS=lambda **k:RH.standing('redc',C_['carpet'],L=1.62,r=.135,**k); LINK=RH.cuffsbetween('o',lambda t:(C_['carpet'][0]-.10,C_['carpet'][1]+.10,WK+.93),'Right')
MATF=lambda who='c':(lambda t,R:(lambda a:Matrix.Translation(a.chest(t)[0]+a.world(t).to_3x3()@V((.06,-.46,-.20)))@a.world(t).to_3x3().to_4x4()@Matrix.Rotation(-.12,4,'X'))(R.A[who]))
PR3=[(-.32,.08,RH.ORANGE,-9,.2),(.02,-.17,RH.ORANGE,-9,-.5),(.33,-.12,RH.ORANGE,-9,.6)]
SH('He did it again',4.3,'Wide, from behind','The same crossing, the same red hand, and more people behind it: the cook is chained to the carpet. "He did it again!" "We\'ll get him, sir."',set=ST(*HOME),vo=[('c_again',.40),('k_get',2.15)],
   k=P(C_['k'],180,hands=HANDS(HIPS,HIPS),look=looks((0,(0,3,1.6)),(.7,(.1,-5.1,1.6)),(3.6,(0,3,2.2))),dance=TALK([2.4,2.8])),j=P(C_['j'],180,look=looks((0,(0,3,2.2)),(.9,(0,-5,1.5)),(2.6,(0,3,2.2)))),c=P(C_['c'],180,hands=HANDS(pose((.36,.30,.05),(.2,.8,.5),(-1,0,0),50),pose((.36,.30,.05),(.2,.8,.5),(-1,0,0),50)),look=looks((0,(.9,-4.9,1.65)),(2.9,(-1.,-4.6,1.6))),dance=TALK([.6,.9,1.2],0,2)),o=COOK(),
   g=P(GR,24,**SITD(0,6,GSIT),hands=HANDS(LAP,LAP),look=at_(0,-5,1.5),face=SMILE),do=[RH.signal(SIG),PRIS(),LINK,RH.welcome(lambda t,R:(lambda a:Matrix.Translation(a.chest(t)[0]+a.world(t).to_3x3()@V((0,-.46,-.08)))@a.world(t).to_3x3().to_4x4()@Matrix.Rotation(-.12+.05*sin(t*14)*(t<1.6),4,'X'))(R.A['c'])),RH.carpet('persian_o',(GR[0],GR[1]-.15),1.9,1.25,0)],cam=dict(BACK,at=(.45,-11.0,2.1),look=(.55,1.5,1.62)),board=[1.0])
FRONT=dict(set=ST('TEA','HATS AND LIDS','SOUP','CLOCKS',near=True))
SH('Emergency',5.1,'Medium','"Oh no. Empty." Into the wig, and out comes the red one: HOT. "Emergency bag."',vo=[('c_empty',.30),('c_emerg',3.75)],**FRONT,
   c=P((0,-5.02),180,hands=HANDS([[0,pose((.10,.34,.10),(-.45,.85,.15),(-.9,0,.4),38)],[2.35,HANG],[3.2,BAG]],[[0,INBAG],[.9,HANG],[2.3,WIG],[2.85,READ],[4.6,INBAG]],d=.28),look=looks((0,(.0,-4.5,1.4)),(1.6,(0,0,1.5)),(2.9,(0,-4.5,1.45)),(3.7,(0,0,1.6))),face={'sad':[[0,.4],[1.2,.9],[2.3,.2]],'shock':[[0,.8],[2.2,.2],[3.0,.5]],'smile':[[0,0],[3.4,0],[3.8,.6]]}),k=P((1.02,-5.12),180,look=at_(-.4,3,2.6),stuck=[OPR]),j=P((-1.02,-5.12),180,look=at_(-2.4,3,2.6)),
   do=[RH.held(full=.12,t1=2.30,tip=lambda t:2.9*ramp(t,.35,.3),off=(0,-.02,.02) if 0 else (0,-.02,.10)),RH.held(True,S='Right',t0=2.62,t1=4.62,off=(0,-.03,.06)),RH.held(True,S='Left',t0=4.62),RH.welcome(UNDERMAT(),PR3)],cam=dict(at=[[0,(0,-2.45,1.60)],[5.4,(0,-2.75,1.58)]],look=(0,-5.,1.48),lens=33,focus='c'),board=[.9,3.4])
RK=lambda t0,d:[(0,RH.ORANGE,1.),(t0,RH.ORANGE,1.),(t0+d,RH.RED,1.)]; REDH=[(0,RH.RED,1.)]
SH('Hot',4.2,'Close-up','Crunch. His fingers go from orange to red. "Oh! Hot! Hot! Hot!" He notices his tongue. He does not notice his hands.',vo=[('c_hot',1.25)],**FRONT,
   c=P((0,-5.02),180,hands=HANDS(BAG,[[0,INBAG],[.22,ATE],[1.10,pose((.13,.34,.22),(-.1,.1,1),(-.5,-.2,0) if 0 else (0,1,.1),4,(.9,0,-.6))]],d=.2,extra=None),look=looks((0,(0,-4.6,1.4)),(.5,(0,0,1.6))),face={'aa':[[0,0],[.3,.8],[.5,.1],[.7,.3],[.9,0]],'shock':[[0,0],[.95,0],[1.15,1.2]]},paint=RK(.55,1.3)),do=[RH.held(True),RH.snackbit(lambda t:.05<t<.45,hot=True),RH.welcome(UNDERMAT(),PR3)],cam=dict(at=[[0,(.0,-3.30,1.62)],[4.2,(.0,-3.42,1.60)]],look=(0,-5.,1.54),lens=34,focus='c'),board=[.4,2.4])
SL=1.02
SH('Just look at it',3.1,'Medium','He holds up the mat for the officers. "Just look at it!" He slaps it. His hand comes off. Next to the orange ones is a new one, and it is red.',vo=[('c_look',.25)],**FRONT,
   c=P((0,-5.02),180,hands=HANDS(R=pose((.42,.40,-.17),(-.2,.7,.5),(-.6,-.5,0),40),L=lambda t:mixp(mixp(pose((.30,.34,.30),(-.1,.5,.9),(0,1,.1),4,(1,0,-.4)),pose((.27,.475,-.09),(-.1,.15,1),(0,-1,0),3,(1,.4,-.2)),smooth((t-SL+.16)/.16)),pose((.42,.36,.26),(.2,.3,1),(0,1,0),4,(1,0,-.4)),smooth((t-SL-.45)/.25))),look=looks((0,(.7,-3.9,1.58)),(.9,(-.2,-3.9,1.3)),(1.9,(-.6,-3.8,1.6))),face={'shock':[[0,.6]],'frown':[[0,.4]]},paint=REDH),
   k=P((1.0,-5.10),180,look=looks((0,(.0,-4.6,1.3)),),stuck=[OPR]),j=P((-1.0,-5.10),180,look=at_(.0,-4.6,1.3)),do=[RH.welcome(MATF(),PR3+[(.24,.14,RH.RED,SL+.1,.05)])],cam=dict(at=[[0,(0,-2.30,1.52)],[1.5,(0,-2.40,1.50)],[3.1,(-.05,-3.05,1.42)]],look=[[0,(0,-5.,1.42)],[1.5,(0,-5.,1.40)],[3.1,(-.08,-5.,1.32)]],lens=32,focus=(0,-4.6,1.3)),board=[.7,2.7])
SH("That's red",2.9,'Insert','The chart comes in beside the print. RED. Nobody says anything. She says it anyway: "That\'s red."',vo=[('j_red3',1.15)],**FRONT,
   c=P((0,-5.02),180,hands=HANDS(pose((.42,.40,-.17),(-.2,.7,.5),(-.6,-.5,0),40),pose((.42,.40,-.17),(-.2,.7,.5),(-.6,-.5,0),40)),look=at_(-.3,-4.5,1.3),face={'shock':[[0,.5]]},paint=REDH),j=P((-.98,-4.95),205,look=at_(-.2,-4.55,1.3),hands=HANDS(HANG,HANG,extra=reach('Right',[[0,(-.80,-4.60,.95)],[.30,(-.56,-4.42,1.13)]],d=.35))),do=[RH.welcome(MATF(),PR3+[(.24,.14,RH.RED,-9,.05)]),RH.showchart('j','Right',(-.50,0,1.3),size=.66)],cam=dict(at=[[0,(-.28,-3.22,1.36)],[2.9,(-.28,-3.34,1.36)]],look=(-.29,-4.6,1.28),lens=32,fstop=13,focus=(-.2,-4.56,1.28)),board=[1.5])
SH('It was me',4.7,'Extreme close-up','He looks at the print. He looks at his hand. The smile goes, one side at a time. "It was... me?"',vo=[('c_me',2.75)],**FRONT,
   c=P((0,-5.02),180,dance=lambda t:swing(t,0,.25),hands=HANDS(HANG,[[0,HANG],[.75,pose((.24,.32,.17),(.05,.0,1),(0,-1,.1),6,(.9,0,-.6))]],d=.55),look=looks((0,(-.25,-3.7,1.22)),(1.15,(-.10,-4.6,1.55)),(2.5,(0,-3.6,1.62)),d=.3),face={'smile':[[0,.5],[1.3,.4],[2.3,-.5]],'shock':[[0,.2],[1.3,.3],[2.3,1.3]],'sad':[[0,0],[2.0,0],[3.4,.7]]},paint=REDH,blinks=[1.9,4.4]),do=[RH.sweat('c',t0=1.7)],cam=dict(at=[[0,(.02,-3.75,1.64)],[5.,(.01,-4.12,1.645)]],look=[[0,(.0,-5.0,1.62)],[5,(.0,-5.0,1.63)]],lens=[[0,42],[5,48]],fstop=5.6,focus='c'),board=[1.5,3.4])
CHJ=pose((.05,.32,-.22),(-.2,.8,.2),(-1,0,0),50)
RUN=lambda y,t0=.15,**k:P((0,y),180,clip='09_01',t0=t0,walkc=(.3,.9),time=1.,**k)
FL2=pose((.34,.20,.36),(.3,.1,1),(0,1,0),4,(1,0,-.4))
SH('He runs',1.25,'Wide','Everybody looks at him. He runs.',**FRONT,
   c=P((0,-4.95),180,clip='09_01',t0=.10,walkc=(.3,.9),time=1.,hands=HANDS(BAG,FL2),look=at_(0,4,1.5),face={'shock':[[0,1.3]],'aa':[[0,.9]]},paint=REDH),
   k=P((1.02,-5.05),180,look=looks((0,(0,-5,1.6)),(.45,(0,-2,1.6))),stuck=[OPR]),j=P((-1.02,-5.05),180,look=looks((0,(0,-5,1.6)),(.45,(0,-2,1.6))),hands=HANDS(HANG,CHJ)),o=COOK(look=lambda t:(V((0,-4,1.6)),.7)),
   do=[RH.held(True),RH.welcome(UNDERMAT(),PR3+[(.24,.14,RH.RED,-9,.05)]),RH.showchart('j','Right',(-1.0,2,1.3),size=.75),PRIS(),LINK],cam=dict(at=(.72,-.75,1.45),look=(.55,-5.0,1.28),lens=27,fstop=11,focus=(.3,-4.6,1.4)),board=[.35,.95])
SH('It says walk',2.3,'Insert','Nobody chases him. There is a red hand. Ding. "It says walk."',set=ST(*HOME),vo=[('j_walk',.80)],do=[RH.signal(SIG,((-9,'hand'),(.62,'man')))],cam=dict(at=[[0,(2.0,-.95,2.62)],[2.3,(2.05,-.70,2.66)]],look=(2.53,2.4,2.98),lens=46,focus=(2.55,2.3,2.9)),board=[1.4])
W0=.45
def MARCH(at,t0=.9,**k): return P(at,180,clip='07_01',t0=0.,walkc=(.4,1.4),time=[[0,.12],[t0,.12],[t0+6,6.12]],**k)
def carpetwalk(at,t0=.9,v=1.22): return lambda t:(at[0],at[1]+v*max(0,t-t0),.05*abs(sin((t-t0)*pi/.52)) if t>t0 else 0.)
SH('They walk',2.3,'Wide','So they walk: two officers, a cook and a carpet.',**FRONT,
   k=MARCH(C_['k'],0.,look=at_(0,3,1.6),stuck=[OPR]),j=MARCH(C_['j'],0.,look=at_(0,3,1.6),hands=HANDS(HANG,CHJ)),o=MARCH(C_['o'],0.,hands=HANDS(OCUFF,OCUFF),paint=[(0,RH.RED,1.)],face={'frown':[[0,.6]]},look=at_(0,3,1.5)),
   do=[RH.showchart('j','Right',(-1.0,2,1.3),size=.75),RH.standing('redc',C_['carpet'],L=1.62,r=.135,path=carpetwalk(C_['carpet'],0.),z=lambda t:WK*(1-ramp(t,.30,.2))),RH.cuffsbetween('o',lambda t:(lambda p:(p[0]-.10,p[1]+.10,p[2]+.99))(carpetwalk(C_['carpet'],0.)(t)))],cam=dict(at=[[0,(.72,-.75,1.45)],[2.3,(.72,.95,1.42)]],look=[[0,(.62,-5.0,1.25)],[2.3,(.62,-3.3,1.20)]],lens=27,fstop=11,focus=(.3,-3.6,1.4)),board=[.3,1.7])
# ================================================================ 7. red hand
CS=(.0,-.55); FZ=-2.75       # where he turns round; where they stop
def FROZEN(x,y=FZ,tc=.62,**k): return P((x,y),180,clip='07_01',t0=tc,walkc=(.4,1.4),time=0.,**k)
STOPR=pose((.27,.46,.25),(.02,.0,1),(0,1,.03),0,(.8,-.1,-.6))
SH('Stop',2.4,'Wide, from behind','Halfway across he turns round and puts up his hand. "Stop!" It is a red hand. They stop.',set=ST(*HOME),vo=[('c_stop',.30)],
   c=P(CS,0,hands=HANDS(BAG,[[0,FL2],[.12,STOPR]],d=.18),look=at_(0,-5,1.6),face={'shock':[[0,1.3]]},paint=REDH,dance=lambda t:dict(hip=(0,-.06,-.05),pelvis=(-4,0,0),chest=(-4,0,8),knee=.4,feet=dict(Left=(.12,.1,0,14),Right=(.10,-.12,0,16)))),
   **{w:P((x,-3.35),180,clip='07_01',t0=.0,walkc=(.4,1.4),time=[[0,.62-.40/1.],[.45,.72]] if 0 else [[0,.30],[.48,.78]],**q) for w,x,q in(('k',1.02,{}),('j',-1.02,{}),('o',1.92,dict(hands=HANDS(OCUFF,OCUFF),paint=[(0,RH.RED,1.)])))},
   do=[RH.signal(SIG,((-9,'man'),)),RH.held(True),RH.welcome(UNDERMAT(),PR3+[(.24,.14,RH.RED,-9,.05)]),RH.standing('redc',(2.55,-3.0),L=1.62,r=.135,z=0.,tilt=-6)],cam=dict(at=(.12,-7.6,1.95),look=(.22,1.5,1.50),lens=37,fstop=11,focus=(0,-.6,1.5)),board=[.9])
SH('Red hand',1.3,'Insert','His hand, exactly as big as the light was.',set=ST(*HOME),c=P(CS,0,hands=HANDS(BAG,STOPR),look=at_(0,-5,1.6),face={'shock':[[0,.9]]},paint=REDH),do=[RH.signal(SIG,((-9,'man'),))],cam=dict(at=[[0,(-.13,-2.10,1.50)],[1.3,(-.13,-2.02,1.50)]],look=(-.23,-1.0,1.58),lens=46,fstop=4,focus=(-.2,-1.05,1.6)),board=[.6])
FF=dict(set=ST('TEA','HATS AND LIDS','SOUP','CLOCKS',near=True))
FRZ=lambda y=FZ,tc=.78:dict(k=FROZEN(.52,y,tc,look=at_(.0,-.6,1.7),stuck=[OPR]),j=FROZEN(-.52,y,tc,look=at_(.1,-.6,1.7),hands=HANDS(HANG,CHJ)),o=FROZEN(1.55,y-.05,tc,hands=HANDS(OCUFF,OCUFF),paint=[(0,RH.RED,1.)],face={'frown':[[0,.6]]},look=at_(.3,-.6,1.6)))
_f=FRZ()
SH('So we wait',4.2,'Medium wide','One foot in the air, all of them. The carpet too. "Red hand." "So, we wait."',vo=[('j_red4',.55),('k_wait2',2.55)],**FF,k=dict(_f['k'],look=looks((0,(.1,-.6,1.75)),(2.4,(-.5,-2.0,1.6)),(3.8,(.1,-.6,1.75)))),j=_f['j'],o=_f['o'],
   do=[RH.showchart('j','Right',(-.5,2,1.3),size=.75),RH.standing('redc',(2.18,FZ+.1),L=1.62,r=.135,z=.06,tilt=9),RH.cuffsbetween('o',lambda t:(2.06,FZ+.18,1.02))],cam=dict(at=[[0,(.55,1.05,1.45)],[4.6,(.55,.80,1.45)]],look=(.50,-2.7,1.18),lens=30,fstop=11,focus=(0,-2.7,1.5)),board=[1.0,3.0])
# he has one hand, one bag, and a habit
U1,D1,U2,D2=1.75,1.75,3.05,4.05
DOWN=INBAG
def stopgo(t):
    p=STOPR
    for a,b in((1.55,2.55),(3.75,4.70)):
        if a<=t<b:
            u=t-a; q=mixp(STOPR,INBAG,smooth(u/.22)) if u<.36 else mixp(INBAG,ATE,smooth((u-.36)/.20)) if u<.66 else mixp(ATE,STOPR,smooth((u-.66)/.14)); return q
    return p
HOLES=((1.72,2.30),(3.92,4.48))
def steps(t):
    """clip seconds: they walk only while his hand is down"""
    s=0.
    for a,b in HOLES: s+=max(0,min(t,b)-a)
    return s
TK=[[0,.78]]+[q for i,(a,b) in enumerate(HOLES) for q in([a,.78+.58*i],[b,.78+.58*(i+1)])]+[[9,.78+.58*2]]
WK_=lambda x,y=FZ,**k:P((x,y),180,clip='07_01',t0=0.,walkc=(.4,1.4),time=TK,**k)
CPW=lambda x,y:(lambda t:(x,y+1.18*steps(t),.05*abs(sin(steps(t)*pi/.5))))
SH('He is hungry',5.6,'Wide, from the side','It works. He looks at his hand. He looks at his bag. His hand goes down for one: crunch. They walk. Up. They stop. Down: crunch. They walk. Up.',set=ST('TEA','HATS AND LIDS','SOUP','CLOCKS',near=True),
   c=P(CS,0,hands=HANDS(BAG,stopgo),look=looks((0,(0,-3,1.6)),(.45,(-.25,-1.1,1.65)),(.95,(.1,-.95,1.25)),(1.4,(0,-3,1.6)),(3.1,(.1,-.95,1.25)),(3.5,(0,-2.5,1.6)),(5.0,(.1,-.95,1.25))),face={'shock':[[0,.8],[.6,.2],[2.4,1.],[3.0,.3],[4.6,1.2]],'smile':[[0,0],[.6,.7],[1.6,.5],[2.5,0]],'aa':[[0,0],[2.0,0],[2.12,.8],[2.3,.1],[4.18,0],[4.32,.8],[4.5,.1]]},paint=REDH),
   k=WK_(-.10,look=at_(.0,-.6,1.7),stuck=[OPR]),j=WK_(-1.1,FZ-.42,look=at_(.0,-.6,1.7),hands=HANDS(HANG,CHJ)),o=WK_(.95,FZ-.45,hands=HANDS(OCUFF,OCUFF),paint=[(0,RH.RED,1.)],look=at_(.0,-.6,1.7)),
   do=[RH.held(True),RH.welcome(UNDERMAT(),PR3+[(.24,.14,RH.RED,-9,.05)]),RH.standing('redc',(1.45,FZ-.55),L=1.62,r=.135,z=0.,path=CPW(1.45,FZ-.55)),RH.snackbit(lambda t:1.95<t<2.18 or 4.12<t<4.38,hot=True),RH.showchart('j','Right',(-.5,2,1.3),size=.75)],cam=dict(at=[[0,(-5.0,-2.35,1.45)],[5.6,(-4.4,-1.85,1.45)]],look=[[0,(0,-1.60,1.12)],[5.6,(0,-1.05,1.18)]],lens=33,fstop=11,focus=(0,-1.2,1.4)),board=[.8,2.05,5.2])
_c=FRZ(FZ+1.25,.78+1.16)
SH('One more',5.2,'Close-up','They are a hand away from him. The hand is up. The bag is open. He looks at them. He looks at the bag. His hand begins to shake.',set=ST(*HOME),
   c=P(CS,0,dance=lambda t:swing(t,0,.3),hands=HANDS(pose((.13,.34,-.28),(-.45,.85,.15),(-.9,0,.4),38,(.8,-.2,-.6)),lambda t:(lambda q,s:{**q,'at':(q['at'][0]+s*sin(t*47),q['at'][1],q['at'][2]-.05*ramp(t,3.6,1.3)+s*.6*sin(t*39))})(pose((.27,.44,.20),(.02,.0,1),(0,1,.03),0,(.8,-.1,-.6)),.007*ramp(t,2.4,1.5))),look=looks((0,(0,-3,1.62)),(1.15,(.10,-1.25,1.40)),(2.1,(0,-3,1.62)),(2.9,(.10,-1.25,1.40)),(3.7,(0,-3,1.62)),(4.35,(.10,-1.25,1.40)),d=.14,w=.75),face={'shock':[[0,.5],[2.,.8],[4.4,1.1]],'smile':[[0,.2],[1.2,.5],[2.1,-.3],[3.0,.4],[3.8,-.5],[4.4,.3]],'sad':[[0,.2],[3,.7]]},paint=REDH,blinks=[.7,2.6]),
   k=P((.56,-1.50),180,look=at_(0,-.6,1.6)),j=P((-.66,-1.50),180,look=at_(0,-.6,1.6)),do=[RH.held(True),RH.sweat('c',t0=.6),RH.signal(SIG,((-9,'man'),))],cam=dict(at=[[0,(-.03,-2.55,1.58)],[5.2,(-.02,-2.12,1.56)]],look=[[0,(-.02,-.6,1.46)],[5.2,(-.02,-.6,1.40)]],lens=[[0,34],[5.2,38]],fstop=5.6,focus='c'),board=[.6,2.6,4.8])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*FPS)/FPS
ID={}
for x in S_: ID.setdefault(x['name'],x['id'])
FILM=TOTAL; BLACK=1.35; CARD=3.4      # after the last picture: black with a crunch, and the title (join.sh)
TOTAL=FILM+BLACK+CARD
if __name__=='__main__':
    print(len(S_),round(TOTAL,2)); [print(x['id'],x['name'],round(x['s'],2),round(START[x['id']],2),[(n,round(t+dur(n)-x['s'],2)) for n,t in x.get('vo',[]) if t+dur(n)>x['s']]) for x in S_]
