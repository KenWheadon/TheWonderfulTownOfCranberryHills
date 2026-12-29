"""scenes.py : what stands where in SMOKING GUN. sc() puts a street, Mr. Finley (f), Shrimp Detective (s) and anything else together.
Shrimp Detective is on the left. Mr. Finley comes from the right. Whoever is hit by accident is on the right too, so every bullet flies from left to right."""
import bpy,math,random,json
import numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T
from town import Tr,Rx,Ry,Rz
pi=math.pi
EXPR=dict(calm={},frown=dict(frown=.7),talk=dict(aa=.45),shut=dict(blink=1.),shock=dict(shock=1.,gape=.5),stern=dict(frown=1.),squint=dict(frown=.9,blink=.30),tired=dict(blink=.45),pant=dict(aa=.7,blink=.35,frown=.4),shout=dict(gape=.7,aa=.8,frown=.8),smile=dict(smile=.7))
E=lambda n:EXPR[n] if isinstance(n,str) else n
HIP=dict(at=(.24,.02,-.38),dir=(-.8,.4,-.6),palm=(-.5,-.2,1),grip=30,pole=(1,-.3,0))
POINT=dict(at=(.10,.50,.20),dir=(0,1,.05),palm=(0,0,-1),grip=62,point=1)
BADGE=dict(at=(.05,.34,.16),dir=(-.3,.5,.8),palm=(0,-1,0),grip=20)
CHIN=dict(at=(.02,.26,.30),dir=(-.5,.1,.9),palm=(0,-1,.1),grip=50)
RUNR=dict(at=(.20,.30,.05),dir=(-.2,.6,.8),palm=(-1,0,0),grip=62); RUNL=dict(at=(.26,-.20,-.22),dir=(0,.8,-.4),palm=(-1,0,0),grip=62)
FINZ=.96
def fin(s,pose='drive',at=(1.6,1.9),yaw=-90,z=0,wind=(0,0,0),cig=1,size=.25,fire=1,tilt=(0,0),M=None,k=1.,noodle=0,n=9,seed=1,kart=1):
    M=M if M is not None else Tr((*at,z))@Rz(yaw)@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); a=T.guest('fin',pose,M); s.A['f']=a
    a.d['yaw']=yaw+dict(glance=55,glancer=-55,left=24,right=-24).get(pose,0)*.8
    if kart: a.kart=T.load('fin','kart_'+pose,M)
    a.lip=T.w_(a,'lip'); a.ld=M.to_3x3()@V(a.meta['lipd']); hd=T.w_(a,'head'); s.PT['head']=tuple(hd); s.PT['lip']=tuple(a.lip)
    if cig: s.PT['cig']=tuple(T.cig(a.lip,a.ld,k=1.7*k))
    if fire: s.fires.append((hd+V((0,0,.03)),size*k,wind,n,seed))
    return a
def tracks(P,name='track'):
    """tyre marks along a line of points"""
    P=[V((*p,0)) for p in P]
    for o in(-.47,.47):
        L=[];F=[]
        for i,p in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); q=V((-d.y,d.x,0)); L+=[p+q*(o-.065)+V((0,0,.005)),p+q*(o+.065)+V((0,0,.005))]
            if i: j=2*i; F.append((j-2,j-1,j+1,j))
        PK.base.mesh(name,L,F,T.m('PkK'),False)
def licks(s,P,size=.16):
    for i,p in enumerate(P): s.fires.append((V((*p,.12+.02*(i%3))) if len(p)==2 else V(p),size*(1+.35*math.sin(i*2.3)),(0,0,0),5,10+i))
def shr(s,at=(-1.7,1.9),yaw=80,look=None,f='calm',R=None,L=None,aim=None,clip='77_02',t0=None,lean=(0,0),tail=True,gun=0,z=0,ext=.50):
    a=s.stand('s','shrimp',at,yaw,look=look or (3,1.9,1.1),R=s.aim(aim,ext) if aim else R,L=L,face=E(f),clip=clip,t0=t0,lean=lean,tail=tail,z=z)
    if aim or gun: s.shoot('s')
    return a
def sc(st={},f=None,s=None,x=None):
    def fn(S):
        S.fires=[]
        if st is not None: T.street(**st)
        if s is not None: shr(S,**s)
        if f is not None: fin(S,**f)
        for g in(x or ()): g(S)
    return fn
SPOT=dict(x0=-3.3,x1=.15)
spot=lambda S:(T.space(**SPOT),T.meter((-3.3,T.ROAD[1]+.35)))
MEET=dict(at=(6,0),signs=((-5.6,'NO','PARKING'),(4.6,'NO','PARKING'),(9.5,'NO PARKING','HERE EITHER')),shift=1.5)
def bul(at,d=(1,0,0),k=.09,hot=0): return lambda S:(T.bullet(at,d,k,hot),S.PT.update(b0=tuple(at),b1=tuple(V(at)-V(d).normalized()*1.6),br=(at[0],at[1],at[2]+.22*k)))
def extra(fn,*a,**k): return lambda S:fn(*a,**k)
def mark(**k): return lambda S:S.PT.update(k)
# ------------------------------------------------------------------ the cigarette
def noodlecig(S,q=.5,L=.20,curl=1.,n=3):
    """q: how much of the cigarette is still paper, from the lips on"""
    import melt; a=S.A['f']; B=V(a.lip); d=a.ld.normalized(); k=1.7; l=.10*k; r=.0062*k
    if q>0: T.rods([(B-d*.03,B+d*l*.30,r*1.03)],'PkG','cig_f',14); T.rods([(B+d*l*.30,B+d*l*max(.32,q),r)],'PkPaper','cig_p',14)
    o=B+d*l*max(0,q)-d*.012; A=[]; sd=d.cross(V((0,0,1))).normalized()
    for i in range(n):
        a_=2*pi*i/n; e=(sd*math.cos(a_)+V((0,0,1))*math.sin(a_))*r*.62; P=[]
        for j in range(40): u=j/39; x=L*min(u*1.6,.55)*(.5 if q>0 else .22); P.append(o+e*(1-.3*u)+d*x*(1-.35*u)+V((0,0,-L*max(0,u-.12)**1.25*curl))+sd*(.030*math.sin(u*7+i*2.1)+.022*(i-(n-1)/2))*u+d*.012*math.sin(u*9+i)*u)
        A.append(np.array(P))
    melt.tubes(A,.0050); S.PT['noodle']=tuple(o)
def slurp(S,L=.05): noodlecig(S,0,L,.8,2)
# ------------------------------------------------------------------ the crab family, in a line along the pavement
CX=(3.1,5.05,6.75,8.05); CY=4.15
CRABST=dict(at=(-1.5,0),shift=-6.6,signs=((1.2,'NO','PARKING'),(9.2,'NO','PARKING')))
def family(S,mouths=(.0,0,0,0),shock=(),looks=None,who=('dad','mum','teen','kid'),skip=(),yaws=(35,-20,-25,-35)):
    for i,k in enumerate(who):
        if k in skip: continue
        lk=(looks or {}).get(k,(CX[0],CY-1.2,1.5) if i else (CX[2],CY-1.8,.9)); sh=k in shock
        S.A[k]=T.crab(k,(CX[i],CY),yaws[i],mouth=1. if sh else mouths[i],lid=0. if sh else .45,look=lk,brow=-1 if sh else 0,**(dict(l=dict(q=(.62,-.25,1.15),d=(.3,-.2,1),open=1),r=dict(q=(-.62,-.25,1.15),d=(-.3,-.2,1),open=1)) if sh else {}))
def crabpile(S,i,k=1.,eyes=1):
    who=('dad','mum','teen','kid')[i]; s_=T.FAM[who]['s']; r=.36*s_*k; h=.30*s_*k; PK.pile((CX[i],CY),r,h,int(300+160*s_),.0115*max(.75,s_/1.4),3 if i<3 else 1,seed=3+i,floor=.14)
    if eyes: T.eyes_on([(CX[i]+x*.12*s_,CY-.10*s_,.14+h+.13*s_) for x in(-1,1)],.058*s_,gaze=(0,-1,.05) if i else (.25,-1,0),stalk=.16*s_,lid=.12)
    S.A['p%d'%i]=T.Doll([],(CX[i],CY-.2,.14+h*.7))
def crabhalf(who='dad',cut=.95,away=(1,.1,.2)):
    def g(S):
        import melt; bpy.context.view_layer.update(); a=S.A[who]; at=a.d['at']; s_=a.s; S.PT['hit']=(at[0]-.5*s_,at[1]-.15,cut); O=list(a.p.parts.values())
        S.half=lambda R:melt.melt(R,O,melt.below(cut),(at[0]-.40*s_,at[1]-.15,cut),away,n=460,fly=110,fl=(.4,1.2),floor=.14,rad=.0145)
    return g
# ------------------------------------------------------------------ Dry Eye Eel at the corner
EX=(3.4,4.15)
EELST=dict(at=(-1.5,0),shift=2.0,signs=((6.4,'NO','PARKING'),(0.9,'NO','PARKING')))
def eel(pose='stand',yaw=-25,at=EX,drops=1,dropk=1.,fall=0):
    def g(S):
        a=T.guest('eel',pose,Tr((*at,.14))@Rz(yaw)); S.A['e']=a; ey=T.w_(a,'eyes') if 0 else [a.M@V(q) for q in a.meta['eyes']]; S.PT['eye']=tuple(ey[1])
        if pose=='drops' and drops:
            g_=T.w_(a,'gripr')+a.M.to_3x3()@V((-.03,-.01,.055)); tip=ey[1]+a.M.to_3x3()@V((.0,-.022,.052)); d=(tip-g_).normalized(); T.dropper(tip,d,max(.6,(tip-g_).length/.155)); T.drop(tip+V((0,0,-.020-fall)),.013*dropk)
    return g
def eelhalf(cut=1.15):
    def g(S):
        import melt; bpy.context.view_layer.update(); a=S.A['e']; S.PT['hit']=(EX[0]-.20,EX[1]-.12,cut); O=list(a.p.parts.values())
        S.half=lambda R:melt.melt(R,O,melt.below(cut),(EX[0]-.15,EX[1]-.12,cut),(1,-.1,.2),n=460,fly=100,fl=(.35,1.1),floor=.14)
    return g
def eelpile(S,dr=None):
    PK.pile(EX,.62,.42,620,.0125,5,seed=8,floor=.14); T.eyes_on([(EX[0]+x*.13,EX[1]-.16,.14+.42+.16) for x in(-1,1)],.105,gaze=(0,-1,.12),lid=.10)
    S.A['e']=T.Doll([],(EX[0],EX[1]-.4,.45)); S.PT['eye']=(EX[0]-.13,EX[1]-.2,.72)
    if dr is not None: T.drop((EX[0]+.42,EX[1]-.30,.62+dr),.030)
# ------------------------------------------------------------------ Manhole Man. His own metres, times 1.5, from the manhole at (0,0)
MH=(0,0)
def man(up=.9,facing=(-.35,-1,0),look=(-3,-3,1.6),face={},lean=(0,0),hands=None,lid=1,at=MH,head=(0,0,0)):
    """up: how far his waist is above the road"""
    def g(S):
        x,y=lean; C=[(0,.0,-6),(0,0,-4),(0,0,-2.2),(0,0,-1.),(x*.15,y*.15,-.3+up*.3),(x*.6,y*.6,up*.7),(x,y,up)]
        S.A['m']=T.snake(S,C,facing,look,face=face,lid=lid,at=at,hands=hands); S.PT['top']=tuple(S.A['m'].top)
    return g
OPEN=(((.46,-.12,.98) if 0 else (.44,-.30,1.10),(.6,-.4,.5),(0,-.4,1),8),((-.44,-.30,1.10),(-.6,-.4,.5),(0,-.4,1),8))
def grate(M,k=1.0): return lambda S:(T.cover(M,k),S.PT.update(g0=tuple(M.translation),gr=tuple(M@V((.5*k,0,0)))))
def going(S,part=.0):
    """he has left the hole and goes after his hat, and goes, and goes"""
    P=[(0,0,-1.2),(0.02,0,-.35),(.15,-.02,.10),(.55,-.10,.17),(1.1,.10,.17),(1.8,.42,.17),(2.6,.35,.17),(3.3,-.05,.17),(3.95,-.30,.20),(4.35,-.28,.46),(4.5,-.20,.85)]
    S.A['m']=T.snake(S,P,(1,-.1,0),(9,-.3,.4),lid=0,at=MH,hands=(((.30,-.55,1.25),(.1,-1,.1),(0,0,-1),6),((-.25,-.60,1.32),(0,-1,.2),(0,0,-1),6)),face=dict(frown=.8,aa=.4))
def tailout(S):
    P=[(.02,0,.42),(.18,0,.52),(.50,-.03,.42),(.95,-.06,.20),(1.6,.1,.17),(2.4,.3,.17),(3.4,.2,.17),(4.6,-.1,.17),(5.8,-.2,.17),(6.6,-.2,.30),(7.0,-.2,.75)]
    S.A['m']=T.snake(S,P,(1,-.1,0),(14,-.3,.4),lid=0,at=MH,shoe_=100)
HOLE=dict(at=(0,0),lid=0,shift=-2.4,signs=((-4.6,'NO','PARKING'),(3.2,'NO','PARKING')))
HOLEL=dict(HOLE,lid=1)
def plunge(S,z=.62,t=78):
    M=Tr((0,-.0,z))@Rz(-90)@Rx(t)@Matrix.Scale(.93,4)@Tr((0,.30,-.35)); fin(S,'fall',M=M,wind=(.25,0,.6),cig=0,size=.33,n=11)
# ------------------------------------------------------------------ the end: from the bottom, looking up
def frombelow(S):
    """the round of daylight over the manhole, and two heads over its edge"""
    S.fires=[]; T.street(at=(0,0),lid=0,signs=(),dash=0,houses=0); bpy.data.objects['holewall'].hide_render=True
    shr(S,at=(-.98,.10),yaw=88,look=(0,0,-3),f='calm',lean=(34,0),L=dict(at=(.16,.26,-.40),dir=(0,.3,-1),palm=(0,-1,0),grip=20),R=dict(at=(.16,.26,-.40),dir=(0,.3,-1),palm=(0,-1,0),grip=20)); standing((0,0,-3),{},(-.52,-.06))(S)

def standing(look,face={},lean=(0,0)):
    """he is out of the hole: his body lies on the road and he stands up at the end of it"""
    def g(S):
        x,y=lean; P=[(3.4,.9,.17),(2.7,.75,.17),(2.0,.95,.17),(1.35,.75,.17),(.95,.42,.17),(.78,.18,.24),(.76,.10,.50),(.76+x*.6,.08+y*.6,.72),(.76+x,.06+y,.98)]
        S.A['m']=T.snake(S,[(a/1.5*1.5,b,c_/1.5*1.) for a,b,c_ in P],(-.8,-.7,0),look,k=1.35,face=face,lid=1,at=(.25,.15))
    return g
