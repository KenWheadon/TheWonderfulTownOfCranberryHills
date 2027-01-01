"""scenes.py : what stands where in SMOKING GUN. sc() puts a street, Mr. Finley (f), Shrimp Detective (s) and anything else together; room() is the office.
Shrimp Detective is on the left. Mr. Finley always drives the same way round the block: past him to the left, and back from the right. Whoever is hit is on the right, so every bullet flies from left to right."""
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
def fin(s,pose='drive',at=(1.6,1.9),yaw=-90,z=0,wind=(0,0,0),cig=1,size=.30,fire=1,tilt=(0,0),M=None,k=1.,noodle=0,n=9,seed=1,kart=1):
    M=M if M is not None else Tr((*at,z))@Rz(yaw)@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); a=T.guest('fin',pose,M); s.A['f']=a
    a.d['yaw']=yaw+dict(glance=55,glancer=-55,left=24,right=-24,back=105,backt=105,backr=-105).get(pose,0)*.8
    if kart: a.kart=T.load('fin','kart_'+pose,M)
    a.lip=T.w_(a,'lip'); a.ld=M.to_3x3()@V(a.meta['lipd']); hd=T.w_(a,'head'); s.PT['head']=tuple(hd); s.PT['lip']=tuple(a.lip)
    if cig: s.PT['cig']=tuple(T.cig(a.lip,a.ld,k=1.7*k))
    if fire: s.fires.append((hd+V((0,0,.02)),size*k,wind,n,seed))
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
def drift(S):
    """speed lines on the road, round the same middle as his tyre marks"""
    for k,(r,a0,a1) in enumerate(((.62,.3,-3.6),(1.72,.8,-2.6),(1.95,.2,-3.9),(2.25,-.6,-3.0),(.80,-1.2,-4.6))):
        n=40; L=[];F=[]
        for i in range(n+1):
            a=a0+(a1-a0)*i/n; w=.045*math.sin(pi*min(1,i/n*1.0))**.6; c,q=math.cos(a),math.sin(a); L+=[(.30+c*(r-w),.55+q*(r-w),.006),(.30+c*(r+w),.55+q*(r+w),.006)]
            if i: j=2*i; F.append((j-2,j-1,j+1,j))
        PK.base.mesh('speed',L,F,T.m('PkK'),False)
    S.PT.update(w0=(1.55,.15,.1),w1=(1.75,.55,.15),w2=(1.35,1.15,.2),w3=(.55,1.65,.2))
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
def spots(S,n=5):
    """his spot, and n more to the left of it. Every one of them is empty"""
    for i in range(n+1): T.space(-3.3-3.35*i,.15-3.35*i); T.meter((-3.3-3.35*i,T.ROAD[1]+.35))
WORK=(9.2,16.0); DOOR=(WORK[0]+WORK[1])/2
MEET=dict(hole_=0,signs=(),shift=1.5,gaps=((-27.5,-20.5),(16.4,23.4)),work=WORK)      # one block: a side street at each end, the parking spaces on the left, his office on the right
def bul(at,d=(1,0,0),k=.09,hot=0,tl=1.6): return lambda S:(T.bullet(at,d,k,hot),S.PT.update(b0=tuple(at),b1=tuple(V(at)-V(d).normalized()*tl),br=(at[0],at[1],at[2]+.22*k)))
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
def fling(S,q=.5,L=.50,n=11,seed=4):
    """the bullet has just hit: half of the cigarette is still paper, the rest is spaghetti, thrown straight up"""
    import melt; a=S.A['f']; B=V(a.lip); d=a.ld.normalized(); k=1.7; l=.10*k; r=.0062*k; T.rods([(B-d*.03,B+d*l*.30,r*1.03)],'PkG','cig_f',14); T.rods([(B+d*l*.30,B+d*l*q,r)],'PkPaper','cig_p',14)
    o=B+d*l*q-d*.010; up=V((0,0,1)); sd=d.cross(up).normalized(); q_=random.Random(seed); A=[]
    for i in range(n):
        th=2*pi*i/n; h=L*q_.uniform(.62,1.08); s1,s2,ph=q_.uniform(-1,1),q_.uniform(-.5,1),q_.uniform(0,6.28); P=[]
        for j in range(60):
            u=j/59; w=u**1.4; P.append(np.array(o+(sd*math.cos(th)+up*math.sin(th))*r*.6*(1-u)+d*(.055*math.sin(min(1,u*3)*pi/2)*(1-.6*u)+.20*s2*w+.035*w*math.sin(ph+u*11))+up*(h*(u-.12*math.sin(pi*min(1,u*4))*.3))+sd*(.20*s1*w+.05*w*math.cos(ph+u*10))))
        A.append(np.array(P))
    melt.tubes(A,.0062); S.PT['noodle']=tuple(o); S.PT['nend']=tuple(V(o)+up*L*.6)
def slurp(S,L=.05): noodlecig(S,0,L,.8,2)
def slurping(S,n=9,L=.55,wild=1.,seed=3,up=0.,side=(-1,1),alt=1):
    """noodles on their way into his mouth: they start together between his lips, fly out in front of him and whip about at the end"""
    import melt; a=S.A['f']; d=a.ld.normalized(); up_=V((0,0,1)); sd=d.cross(up_).normalized(); B=V(a.lip)-d*.03; r=random.Random(seed); A=[]
    for i in range(n):
        th=2*pi*i/n; l=L*r.uniform(.62,1.1); s1,s2,ph=r.uniform(*side),r.uniform(-.7,1)*(-1 if i%2 and alt else 1),r.uniform(0,6.28); P=[]
        for j in range(60):
            u=j/59; w=u**1.5*wild; P.append(np.array(B+(sd*math.cos(th)+up_*math.sin(th))*.013*(1-.4*u)+d*l*(u-.18*u*u)+sd*(s1*.20*w+.055*w*math.sin(ph+u*10))+up_*((s2*.16+up)*w-.34*l*u*u+.055*w*math.cos(ph+u*9))))
        A.append(np.array(P))
    melt.tubes(A,.0075); S.PT['noodle']=tuple(B); S.PT['nend']=tuple(V(A[0][-1]))
# ------------------------------------------------------------------ the crab family. They come along the pavement from the right, and stop
CX=(3.1,4.70,6.30,7.95); CY=4.15; WHO=('dad','kid','mum','teen')      # dad crab, little crab, mom crab, other little crab (Ken)
CRABST=dict(MEET)
def walkers(x0=10.,step=1.75,phase=0.):
    """the four of them on their way, dad in front"""
    def g(S):
        for i,k in enumerate(WHO): S.A[k]=T.crab(k,(x0+(0,1.35,2.75,4.30)[i],CY-.1),-62,mouth=0,lid=.45,dist=phase+.35*i+.2,wdir=(-.45,-.9),look=(x0-8,CY-1.5,1.2))
    return g
def family(S,mouths=(.0,0,0,0),shock=(),looks=None,who=WHO,skip=(),yaws=(35,-20,-25,-35)):
    for i,k in enumerate(who):
        if k in skip: continue
        lk=(looks or {}).get(k,(CX[0],CY-1.2,1.5) if i else (CX[2],CY-1.8,.9)); sh=k in shock
        S.A[k]=T.crab(k,(CX[i],CY),yaws[i],mouth=1. if sh else mouths[i],lid=0. if sh else .45,look=lk,brow=-1 if sh else 0,**(dict(l=dict(q=(.62,-.25,1.15),d=(.3,-.2,1),open=1),r=dict(q=(-.62,-.25,1.15),d=(-.3,-.2,1),open=1)) if sh else {}))
def crabpile(S,i,k=1.,l=None,r=None,look=None,lid=.45,yaw=None,at=None):
    """a heap of spaghetti that has kept its eye stalks and its little pincers: the crab's own ones, on the noodles"""
    X_,Y_=at or (CX[i],CY); who=WHO[i]; s_=T.FAM[who]['s']; R_=.38*s_*k; h=.30*s_*k; PK.pile((X_,Y_),R_,h,int(300+160*s_),.0115*max(.75,s_/1.4),3 if who!='kid' else 1,seed=3+i,floor=.14)
    z=.14+h-.78*s_; zq=lambda w:(w-z)/s_; lo=.14+h*.62; a=T.crab(who,(X_,Y_),(8,-6,-6,-14)[i] if yaw is None else yaw,z=z,mouth=0,lid=lid,look=look or (X_-.6,Y_-3.,.9),l=l or dict(q=(.40,-.34,zq(lo+.10*s_)),d=(.55,-.45,.75),open=.55),r=r or dict(q=(-.42,-.34,zq(lo+.06*s_)),d=(-.60,-.45,.65),open=.55))
    import bmesh
    for n,p in a.crab.P.items():
        o=p['o']
        if n in('eyes','iris','pupil'): continue
        if n!='chitin': o.hide_render=True; continue
        b=bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); c0=8*126; c1=c0+2*a.crab.cn+2*144; c2=c1+4*96+2*60; bmesh.ops.delete(b,geom=[v for v in b.verts if v.index<c0 or c1<=v.index<c2],context='VERTS'); b.to_mesh(o.data); b.free()
    a._m=V((X_,Y_-.25,.14+h*.75)); S.A['p%d'%i]=a; S.PT['e%d'%i]=tuple(a.crab.eye_w[0]); return a
def heap4(S):
    """the last page: the four of them close together, the small ones to the front and bigger than they are, so that each of them shows behind dad"""
    for i,x,y,k,yw in((0,3.0,4.45,1.,-10),(1,3.95,3.62,1.8,-35),(2,5.10,4.45,1.45,-35),(3,5.85,3.62,1.9,-40)): crabpile(S,i,k=k,yaw=yw,at=(x,y),look=(.6,1.2,1.2))
def piles(S,looks={},**k): return [crabpile(S,i,**{**k,**({'look':looks[i]} if i in looks else {})}) for i in range(4)]
def eating(S):
    """dad helps himself to the heap next to him. His claw hangs on an arm of spaghetti that comes out of his own heap, and both his pupils show"""
    import melt; s_=T.FAM['dad']['s']; z=.14+.30*s_-.78*s_; tip=V((CX[1]-.34,CY-.40,.62)); dr=V((.62,-.10,-.55)).normalized(); a=crabpile(S,0,l=dict(p=tuple(tip),d=tuple(dr),open=.35),look=(CX[0]+.95,CY-2.2,.55),lid=.16,yaw=18); [crabpile(S,i) for i in(1,2,3)]
    A=[]; r=random.Random(4); M_=V((CX[0]+.10,CY-.52,.50)); g=V(a.crab.grip('l'))
    for i in range(11):
        o=V((r.uniform(-.05,.05),r.uniform(-.05,.05),r.uniform(-.04,.04))); e=V((CX[1]-.16+r.uniform(-.1,.12),CY-.24+r.uniform(-.08,.08),.26)); mid=g+o; P=[]
        for j in range(30): u=j/29; P.append(np.array(e*(1-u)**2+2*u*(1-u)*(mid+V((-.05,0,.22)))+u*u*(mid+V((-.05,0,.0)))))
        for j in range(1,36): u=j/35; q=mid+V((-.05,0,0)); c=(q+M_)/2-V((0,.10,.16+.02*i)); P.append(np.array(q*(1-u)**2+2*u*(1-u)*c+u*u*(M_+o*.7)))
        A.append(np.array(P))
    w=clawbase(a,g); p0=V((CX[0]+.34,CY-.10,.14+.30*s_*.80)); p1=p0+V((.05,-.02,.62)); p2=w-dr*.26+V((0,0,.10))      # his arm: a rope of noodles, out of the heap, over, and round the end of the claw
    for i in range(13):
        h=2*pi*i/13; P=[]; R=.030+.022*(i%3)
        for j in range(65):
            u=j/64; c=p0*(1-u)**3+3*u*(1-u)**2*p1+3*u*u*(1-u)*p2+u**3*(w+dr*.05); t=h+u*5.; P.append(np.array(c+V((math.cos(t)*.35,math.sin(t),math.cos(t)))*R*(1.25-.45*u)))
        A.append(np.array(P))
    melt.tubes(A,.013); S.PT['bite']=tuple(M_)
def clawbase(a,g):
    """the blunt end of his left claw: what is left of it that lies farthest from between the fingers"""
    o=a.crab.P['chitin']['o']; Q=[o.matrix_world@v.co for v in o.data.vertices]; Q=[q for q in Q if (q-g).length<.75 and q.z>.3]; Q.sort(key=lambda q:-(q-g).length); Q=Q[:30]; return sum(Q,V((0,0,0)))/len(Q)
def halves(S,f): S.half=getattr(S,'half',None) or []; S.half.append(f)
def crabhalf(who='dad',cut=.95,away=(1,.1,.2)):
    def g(S):
        import melt; bpy.context.view_layer.update(); a=S.A[who]; at=a.d['at']; s_=a.s; S.PT['hit_'+who]=S.PT['hit']=(at[0]-.5*s_,at[1]-.15,cut); O=list(a.p.parts.values())
        halves(S,lambda R:melt.melt(R,O,melt.below(cut),(at[0]-.40*s_,at[1]-.15,cut),away,n=460,fly=110,fl=(.4,1.2),floor=.14,rad=.0145))
    return g
# ------------------------------------------------------------------ the office. Its floor is z=0; the street door is in the left wall
def room(S,desk=1):
    c=T.cube; W0,W1,B,H=-4.6,6.4,3.6,3.1
    T.sheet(W0,-7,W1,B,0,'TnWalk','ground'); c(((W0+W1)/2,B+.1,H/2),(W1-W0,.2,H),'TnWall','wall',bevel=0); c(((W0+W1)/2,B-.02,.09),(W1-W0,.06,.18),'PkG','skirt',bevel=0); c(((W0+W1)/2,-1.5,H+.05),(W1-W0,11,.1),'TnTrim','ceil',bevel=0)
    for y0,y1 in((-7,-1.35),(1.35,B)): c((W0-.1,(y0+y1)/2,H/2),(.2,y1-y0,H),'TnWall','wall',bevel=0)
    c((W0-.1,0,H-.25),(.2,2.7,.5),'TnWall','wall',bevel=0); [c((W0,s*1.39,1.3),(.26,.10,2.6),'PkG','jamb',bevel=0) for s in(-1,1)]; c((W1+.1,-1.7,H/2),(.2,10.6,H),'TnWall','wall',bevel=0)
    for x in(-2.9,.55,4.6): c((x,B-.03,1.75),(1.5,.08,1.3),'TnTrim','winf',bevel=.01); c((x,B-.08,1.75),(1.34,.08,1.14),'PkPaper','win',bevel=0); [c((x,B-.13,1.25+.115*i),(1.36,.05,.045),'PkS','blind',bevel=0) for i in range(10)]
    if desk:
        def dk(x,y,k=1):
            c((x,y,.74),(1.6,.78,.06),'PkS','desk',bevel=.01); [c((x+s*.72,y,.36),(.08,.70,.72),'PkG','leg',bevel=0) for s in(-1,1)]; c((x+.25,y+.12,1.10),(.58,.06,.40),'PkK','mon',bevel=.02); c((x+.25,y+.12,.83),(.08,.06,.16),'PkK','mon',bevel=0); c((x+.25,y-.18,.785),(.46,.16,.03),'PkG','keys',bevel=.01); c((x-.45,y-.05,.80),(.30,.36,.07),'PkPaper','paper',bevel=0)
        dk(-1.1,2.75); dk(2.35,2.75); dk(5.2,2.75)
        c((3.95,3.25,.55),(.36,.36,1.1),'PkW','cooler',bevel=.03); T.ball((3.95,3.25,1.32),(.34,.34,.48),'PkS','bottle')
    for o in bpy.data.objects:      # the sun shines in as if there were no walls
        if o.name.startswith(('wall','ceil')): o.visible_shadow=False
def smooth_(P):
    import panels; return panels.smooth(P)
EX=(1.55,1.35)
BOT=1.5      # the bottle of eye drops is the same size in every panel (Ken, round 3): 23 cm
def eel(pose='stand',yaw=-72,at=None,drops=1,dropk=1.,fall=0,z=0.):
    def g(S):
        p_=at or EX; a=T.guest('eel',pose,Tr((*p_,z))@Rz(yaw)); S.A['e']=a; ey=[a.M@V(q) for q in a.meta['eyes']]; S.PT['eye']=tuple(ey[1]); R3=a.M.to_3x3(); g_=T.w_(a,'gripr'); S.PT['hand']=tuple(g_)
    return g
POCK=(-.125,-.20,1.05)      # the middle of the upper edge of his jacket pocket, in his own space
def pocket(S):
    """the pocket his hand goes into: a red patch on his jacket with a white edge. What is under the edge is in the pocket"""
    a=S.A['e']; P=[];F=[]; n,m_=16,12; X0,Y0,Z0=POCK; W_,H_=.100,.19
    f=lambda u,v:(X0+u*W_*(1-.10*v),Y0+.030-.090*(1-abs(u)**3.2)*(1-.55*v*v)+.0*v,Z0+.014*u-v*H_)
    for j in range(m_+1):
        for i in range(n+1): P.append(a.M@V(f(2*i/n-1,j/m_)))
    for j in range(m_):
        for i in range(n): q=j*(n+1)+i; F.append((q,q+1,q+n+2,q+n+1))
    PK.base.mesh('pocket',P,F,T.m('PkR'),True); T.rods([(P[i],P[i+1],.0075) for i in range(n)],'PkPaper','pocket_edge',10); S.PT['pocket']=tuple(P[n//2]); pockethand(a)
def pockethand(a,k=1.):
    """his hand on its way into the pocket, drawn plainly: the back of it with four fingers that go down behind the edge, and the thumb over the edge, in front of the pocket. The hand of the film is a thin one, seen from its side"""
    import bmesh
    X0,Y0,Z0=POCK; top=V((X0-.088,Y0-.004,Z0+.165)); kn=V((X0-.016,Y0-.032,Z0+.062)); u=(kn-top).normalized(); w=V((1,0,0)); w=(w-u*w.dot(u)).normalized(); n=w.cross(u).normalized(); n=n if n.y<0 else -n
    C=[(top,kn-u*.04,.028,.036)]+[(kn-u*.055+w*x*.5,kn-u*.004+w*x,.024,.0175) for x in(-.050,-.017,.017,.050)]+[(kn+w*x,kn+u*l+w*x*1.02+V((0,.060,0)),.0155,.0135) for x,l in((-.052,.085),(-.0175,.11),(.0175,.11),(.052,.085))]+[(kn-u*.065+w*.030+n*.008,kn-u*.018+w*.088+n*.022,.021,.016),(kn-u*.018+w*.088+n*.022,kn+u*.030+w*.098+n*.046,.016,.0135)]
    bm=bmesh.new()
    for p_,q_,r0,r1 in C:
        m_=max(2,int((q_-p_).length/.006))
        for i in range(m_+1): t=i/m_; bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r0+(r1-r0)*t,matrix=a.M@Tr(p_.lerp(q_,t)))
    me=bpy.data.meshes.new('pockethand'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('pockethand',me); bpy.context.scene.collection.objects.link(o)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.0032; r.use_smooth_shade=True; q=o.modifiers.new('s','SMOOTH'); q.iterations=5; me.materials.append(next(m for c in a.p.parts.values() if c.type=='MESH' for m in c.data.materials if m and 'skin' in m.name.lower()))
def eelhalf(cut=1.20):
    def g(S):
        import melt; bpy.context.view_layer.update(); a=S.A['e']; S.PT['hit']=(EX[0]-.18,EX[1]-.10,cut); O=list(a.p.parts.values())
        halves(S,lambda R:melt.melt(R,O,melt.below(cut),(EX[0]-.15,EX[1]-.12,cut),(1,-.1,.2),n=460,fly=100,fl=(.35,1.1),floor=0.))
    return g
def eelpile(S,drop=1,at=None):
    x,y=at or EX; PK.pile((x,y),.62,.42,620,.0125,5,seed=8,floor=0.); T.eyes_on([(x+u*.13,y-.16,.42+.16) for u in(-1,1)],.105,gaze=(-.35,-1,.12),lid=.10); S.A['e']=T.Doll([],(x,y-.4,.32)); S.PT['eye']=(x-.13,y-.2,.58)
    if drop: T.bottle(Tr((x-.80,y-.50,.153*BOT))@Rz(8)@Rx(180)@Rz(180),BOT,1)      # upside down for the bottle: it stands on its flat end, the nozzle up
# ------------------------------------------------------------------ Shrimp Detective's hands: the open gun, the eye drops
OWN=('hand',)
def opengun(n,own=1):
    """the revolver in his right hand, open, as the reference sheet has it (film/revolver.py): the cylinder out to his left on its arm. n: how many of the seven chambers have a bullet in them"""
    def g(S):
        import shrimp as S_,revolver as RV; a=S.A['s']; M=S_.gun_matrix(a,0); RV.revolver(1,n).matrix_world=M; S.gunM=M; S.cyl=RV.axis(M,1); S.PT['cyl']=tuple(S.cyl.translation)
        if own:
            for q_,ob in a.p.parts.items():
                if not q_.startswith(OWN): ob.hide_render=True      # we look with his eyes: his own head is not in the picture
    return g
def root_(n,M): return T.root(n,M)
def eyeat(S,s=1):
    """where his eye is: s 1 or -1"""
    bpy.context.view_layer.update(); a=S.A['s']; o=a.p.parts['eye%d'%s]; e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); return sum((e.matrix_world@v.co for v in e.data.vertices),V((0,0,0)))/len(e.data.vertices)
def longarm(S,D):
    """his raised right arm made longer, so that his hand gets D further than it can. Nobody measures it, and the hand is where it has to be"""
    bpy.context.view_layer.update(); a=S.A['s']; s0=S.shoulder(a); g=a.grip('Right',0).translation; u=g-s0; n=u.length_squared; dg=bpy.context.evaluated_depsgraph_get()
    for k,o in a.p.parts.items():
        if k!='body' and not k.startswith('outfit'): continue
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); W_=o.matrix_world.copy(); I=W_.inverted()
        for v in me.vertices:
            q=W_@v.co; t=min(1,max(0,(q-s0).dot(u)/n)); v.co=I@(q+D*(t*t*(3-2*t)))
        o.modifiers.clear(); o.data=me
    return g+D
def dropin(S,face=(1.,-.75,.10),gap=.05,hold=.240,fall=.35,r=.013,low=.3):
    """the bottle of eye drops straight up and down over his eye, nozzle down, the label the right way up and turned to us (face). He holds it by its upper end, and one drop is on its way"""
    e=eyeat(S,1); g=S.A['s'].grip('Right',0).translation; tip=V((e.x,e.y,e.z+.045+gap)); f=V(face); g=longarm(S,tip+V((0,0,hold))+f.normalized()*.030-g); T.bottle(Tr(tip)@Rz(math.degrees(math.atan2(f.x,-f.y))),BOT); T.drop((e.x,e.y,e.z+.045+gap*fall),r); S.PT['eye']=tuple(e); S.PT['eye2']=tuple(eyeat(S,-1)); S.PT['tip']=tuple(tip); S.PT['drop']=(e.x,e.y,e.z+.045+gap*fall)
    o=S.A['s'].p.parts['feelers']; me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); W_=o.matrix_world.copy(); I=W_.inverted(); z0=e.z+.03      # his feelers lie down, out of the way of the drop
    for v in me.vertices:
        q=W_@v.co
        if q.z>z0: q.z=z0+(q.z-z0)*low; v.co=I@q
    o.modifiers.clear(); o.data=me
def holdrop(S):
    g=S.A['s'].grip('Right',0).translation; T.bottle(Tr(g+V((-.020,.026,.228)))@Rz(44)@Rx(180)@Rz(180),BOT,1)
def eyes(S): S.PT.update(eye=tuple(eyeat(S,-1)),eye2=tuple(eyeat(S,1)))
