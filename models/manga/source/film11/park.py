"""park.py : the amusement park of chapter 11. Everything is built from code, in metres, for ink: plain shapes, plain colours.
wheel() the Ferris wheel and its cars, stand() its legs, lever() the operator's lever with SLOW, FAST, DON'T, track() a coaster track along any curve, train() its cars, booth() the prize booth, bear() the plush, arch(), sign(), box().
Names of materials decide how ink.py prints them: PkR red, PkW white, PkK black, PkG grey, PkS pale steel, PkInk black letters, PkBulb a lit bulb."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Euler
import base
from people import mat,prim,link
from setpieces import text
pi=math.pi; Tr=Matrix.Translation; Rx=lambda a:Matrix.Rotation(math.radians(a),4,'X'); Ry=lambda a:Matrix.Rotation(math.radians(a),4,'Y'); Rz=lambda a:Matrix.Rotation(math.radians(a),4,'Z')
COL=dict(PkR=(.60,.02,.02),PkW=(.86,.85,.82),PkK=(.010,.010,.012),PkG=(.22,.22,.23),PkS=(.62,.63,.64),PkInk=(.010,.010,.010),PkInkR=(.62,.01,.01),PkGround=(.26,.26,.27),PkFur=(.62,.55,.46),PkPad=(.85,.80,.74),PkRope=(.80,.74,.62),PkWood=(.30,.22,.15),PkBack=(.10,.10,.11),PkPaper=(.90,.89,.86),PkGold=(.8,.6,.2))
def m(n):
    q=bpy.data.materials.get(n)
    if q: return q
    if n=='PkBulb': return mat(n,(1.,.93,.80),.5,emit=6)
    if n=='PkMoon': return mat(n,(.95,.95,.92),.5,emit=2)
    return mat(n,COL[n],.6)
def root(name,M=None):
    e=link(bpy.data.objects.new(name,None))
    if M is not None: e.matrix_world=M
    return e
def rods(L,mt,name='rod',n=8,parent=None):
    """L: (a,b,r) straight bars, all in one mesh"""
    P=[];F=[]
    for a,b,r in L:
        a,b=V(a),V(b); d=(b-a).normalized(); x=d.cross(V((0,0,1))); x=x.normalized() if x.length>1e-3 else V((1,0,0)); y=d.cross(x); i=len(P)
        for c in(a,b): P+=[c+(x*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n))*r for j in range(n)]
        F+=[(i+j,i+(j+1)%n,i+n+(j+1)%n,i+n+j) for j in range(n)]+[tuple(range(i,i+n))[::-1],tuple(range(i+n,i+2*n))]
    return base.mesh(name,P,F,m(mt),False if n<7 else True,parent)
def ball(at,size,mt,name='p',parent=None,seg=28,rot=(0,0,0)):
    o=prim('sph',V(at),size if hasattr(size,'__len__') else (size,)*3,m(mt),rot,0,seg,name); o.parent=parent; return o
def cube(at,size,mt,name='p',parent=None,rot=(0,0,0),bevel=.01):
    o=prim('box',V(at),size,m(mt),rot,bevel,24,name); o.parent=parent; return o
def words(s,at,size,mt='PkInk',rot=(90,0,0),parent=None,align='CENTER',depth=.002):
    o=text(s,at,size,m(mt),rot,depth,align=align); o.name='words'; o.parent=parent; return o
def bulbs(P,r=.07,parent=None,name='bulbs'):
    n,k=10,6; v=[];f=[]
    for p in P:
        i=len(v); v+=[V(p)+V((math.sin(pi*a/k)*math.cos(2*pi*b/n),math.sin(pi*a/k)*math.sin(2*pi*b/n),math.cos(pi*a/k)))*r for a in range(k+1) for b in range(n)]; f+=[(i+a*n+b,i+(a+1)*n+b,i+(a+1)*n+(b+1)%n,i+a*n+(b+1)%n) for a in range(k) for b in range(n)]
    return base.mesh(name,v,f,m('PkBulb'),True,parent)
def shell(rings,mt,name,parent=None,n=48,e=4.,thick=.03,cap=True):
    """rings: (half width, half depth, z, shift in y). A tub with rounded corners, open at the top"""
    P=[]; c=lambda a:math.copysign(abs(math.cos(a))**(2/e),math.cos(a)); s=lambda a:math.copysign(abs(math.sin(a))**(2/e),math.sin(a))
    for w,d,z,dy in rings: P+=[(w*c(2*pi*j/n),dy+d*s(2*pi*j/n),z) for j in range(n)]
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rings)-1) for j in range(n)]+([tuple(range(n))[::-1]] if cap else [])
    o=base.mesh(name,P,F,m(mt),True,parent); o.data.set_sharp_from_angle(angle=.7)
    if thick: o.modifiers.new('s','SOLIDIFY').thickness=thick
    return o
def canopy(w,d,h,parent,z=0,n=64,parts=16,name='canopy',sag=.05):
    P=[(0,0,z+h)]; k=6
    for i in range(1,k+1):
        u=i/k
        for j in range(n): a=2*pi*j/n; g=1-.05*(1-abs(math.cos(a*parts/4)))*u; P.append((w*u*g*math.cos(a),d*u*g*math.sin(a),z+h*(1-u**1.5)))
    for j in range(n): x,y,q=P[1+(k-1)*n+j]; P.append((x,y,q-.16-sag*abs(math.sin(2*pi*j/n*parts/2))))
    F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,k+1) for j in range(n)]
    o=base.mesh(name,P,F,m('PkR'),True,parent); o.data.materials.append(m('PkW')); o.data.polygons.foreach_set('material_index',[((i if i<n else (i-n)%n)*parts//n)%2 for i in range(len(F))]); o.modifiers.new('s','SOLIDIFY').thickness=.012; return o
# ------------------------------------------------------------------ the wheel
WR=7.2; WN=10; HUB=9.55; DROP=1.95; WD=.95      # radius, number of cars, height of the hub, floor of a car under its axle, half the width of the wheel
def car(M,i,bar=1,full=True):
    """a car of the wheel, hung from M. Its people face -Y, and stand on z=-DROP"""
    g=root(f'car{i}',M); z=-DROP
    shell([(.70,.42,z-.02,0),(.86,.54,z+.06,0),(.93,.60,z+.34,0),(.95,.62,z+.62,0),(.97,.64,z+.66,0)],'PkR','tub',g)
    shell([(.985,.655,z+.62,0),(.985,.655,z+.69,0)],'PkW','rimw',g,thick=.02,cap=False)
    cube((0,.36,z+.24),(1.60,.42,.42),'PkG','bench',g); cube((0,.56,z+.78),(1.70,.07,.62),'PkW','backrest',g,bevel=.05)
    rods([((sx*.93,.50,z+.6),(sx*.93,.12,-.02),.028) for sx in(-1,1)]+[((sx*.93,-.36,z+.6),(sx*.93,-.10,-.02),.028) for sx in(-1,1)],'PkW','posts',8,g)
    canopy(1.16,.86,.34,g,.0); ball((0,0,.38),.16,'PkW','knob',g)
    rods([((-1.1,0,-.02),(1.1,0,-.02),.045)],'PkS','axle',10,g)
    if bar: lap=root('lap',None); lap.parent=g; rods([((-.90,-.26,z+.80),(.90,-.26,z+.80),.034),((-.90,-.26,z+.80),(-.90,-.50,z+.58),.030),((.90,-.26,z+.80),(.90,-.50,z+.58),.030)],'PkK','bar',10,lap)
    if full: ball((0,-.625,z+.36),(.34,.05,.34),'PkW','plate',g); words(str(i%WN+1),(0,-.662,z+.35),.24,parent=g)
    return g
def rimpoint(phase,i): a=math.radians(phase)+2*pi*i/WN; return V((WR*math.sin(a),0,-WR*math.cos(a)))
def wheel(M=None,phase=0.,swing=0.,cars=True,skip=(),broken=0,lit=1,front=True):
    """M: where the hub is and how the wheel leans. phase in degrees: car 0 hangs at the bottom at 0 and moves to the right. swing 0: cars hang straight, 1: they stand out like spokes. Returns the places of the cars"""
    M=Tr((0,0,HUB)) if M is None else M; g=root('wheel',M); L=[]; S=[]; n=60; rg=random.Random(4)
    for y in(-WD,WD) if front else (WD,):      # front=False: nothing between us and the people in a car
        for r,q in((WR,.075),(WR-.75,.045)): c=[(r*math.sin(2*pi*j/n),y,-r*math.cos(2*pi*j/n)) for j in range(n)]; L+=[(c[j],c[(j+1)%n],q) for j in range(n) if not(broken and rg.random()<.10)]
        for i in range(WN):
            p=rimpoint(phase,i)
            if broken and rg.random()<.3: S.append(((p.x*.5,y,p.z*.5),(p.x,y,p.z),.042)); continue
            S.append(((0,y*.6,0),(p.x,y,p.z),.042)); a=math.radians(phase)+2*pi*(i+.5)/WN; S.append(((p.x*.52,y*.8,p.z*.52),((WR-.75)*math.sin(a),y,-(WR-.75)*math.cos(a)),.026)); a-=2*pi/WN; S.append(((p.x*.52,y*.8,p.z*.52),((WR-.75)*math.sin(a),y,-(WR-.75)*math.cos(a)),.026))
    for i in range(WN) if front else (): p=rimpoint(phase,i); S.append(((p.x,-WD,p.z),(p.x,WD,p.z),.05))
    rods(L,'PkW','rim',8,g); rods(S,'PkS','spokes',6,g); h=base.lathe([(0,-1.05),(.35,-1.05),(.62,-.98),(.62,-.80),(.30,-.76),(.30,.76),(.62,.80),(.62,.98),(.35,1.05),(0,1.05)],m('PkR'),40,'hub',g); h.rotation_euler=(pi/2,0,0)
    st=[(.40*(1 if k%2 else .42)*math.sin(2*pi*k/10),-1.075,.40*(1 if k%2 else .42)*math.cos(2*pi*k/10)) for k in range(10)]; base.mesh('star',st+[(0,-1.10,0)],[(k,(k+1)%10,10) for k in range(10)],m('PkW'),False,g)
    if lit and front: bulbs([(r*math.sin(2*pi*j/40),-WD-.09,-r*math.cos(2*pi*j/40)) for r in(WR,) for j in range(40)]+[(rimpoint(phase,i)*u+V((0,-WD*(.6+.4*u)-.08,0))) for i in range(WN) for u in(.3,.5,.7)],.075,g)
    bpy.context.view_layer.update(); G=[]
    for i in range(WN):
        p=rimpoint(phase,i); a=math.degrees(math.atan2(p.x,-p.z)); Q=M@Tr(p); R3=M.to_3x3(); up=Tr(Q.translation)@Matrix.Rotation(math.atan2(R3[1][0],R3[0][0]),4,'Z')
        X=Q@Ry(-a) if swing>=1 else up@Ry(-a*swing) ; G.append(X)
        if cars and i not in skip: car(X,i)
    return G
def stand(bolt=True,z=HUB,rail=True):
    """two legs, front and back, a platform with a rail, and a sign"""
    g=root('stand'); L=[]
    for y in(-1.55,1.55): L+=[((sx*3.4,y*1.25,0),(sx*.12,y,z),.13) for sx in(-1,1)]+[((-2.05,y*1.15,z*.40),(2.05,y*1.15,z*.40),.075),((-1.15,y*1.08,z*.68),(1.15,y*1.08,z*.68),.06)]
    rods(L,'PkW','legs',12,g); rods([((0,-1.75,z),(0,1.75,z),.16)],'PkS','shaft',14,g)
    if bolt: b=base.lathe([(0,0),(.26,0),(.26,.13),(0,.13)],m('PkS'),6,'boltbig',g); b.rotation_euler=(pi/2,0,0); b.location=(0,-1.72,z)
    cube((0,0,.12),(5.2,2.6,.24),'PkG','deck',g); cube((0,-1.46,.06),(2.4,.40,.12),'PkS','step',g)
    return g
LV=dict(SLOW=-48,FAST=2,DONT=52)
def lever(at,pos='SLOW',yaw=0,name='lever'):
    """a post with a plate that says SLOW, FAST, DON'T, and a handle with a red ball. pos: a name from LV, or degrees"""
    g=root(name,Tr(at)@Rz(yaw)); a=LV.get(pos,pos); cube((0,.02,.48),(.30,.26,.96),'PkG','post',g,bevel=.02); cube((0,-.06,1.12),(.86,.10,.56),'PkW','platebig',g,bevel=.03); cube((0,-.02,1.12),(.92,.10,.62),'PkK','plateb',g,bevel=.03)
    for s,q in(('SLOW',-48),('FAST',2),("DON'T",52)): r=.375; x,z=r*math.sin(math.radians(q)),r*math.cos(math.radians(q)); words(s,(x*1.0,-.118,.93+z*.98),.088 if s!="DON'T" else .092,'PkInkR' if s=="DON'T" else 'PkInk',parent=g); rods([((x*.66,-.115,.93+z*.66),(x*.76,-.115,.93+z*.76),.006)],'PkInk','tick',6,g)
    h=root('handle',None); h.parent=g; h.location=(0,-.13,.93); h.rotation_euler=(0,math.radians(a),0); rods([((0,0,0),(0,-.02,.14),.020),((0,-.02,.14),(0,-.10,.20),.020)],'PkK','stick',10,h); ball((0,-.12,.21),.095,'PkR','grip',h); ball((0,0,0),(.09,.06,.09),'PkK','pivot',h)
    return g
# ------------------------------------------------------------------ the coaster
def path(K,n=400):
    from scipy.interpolate import CubicSpline
    K=np.array(K,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; C=CubicSpline(d,K); s=np.linspace(0,d[-1],n); P=C(s); T=C(s,1); T/=np.linalg.norm(T,axis=1,keepdims=True); return P,T
def loop(cx,r,z0,y0=0.,dy=1.6,k=13): return [(cx+r*math.sin(a),y0+dy*(a/(2*pi)),z0+r*(1-math.cos(a))*1.12) for a in np.linspace(0,2*pi,k)]
LINE=[(-6,0,1.3),(-3,0,1.3),(0,0,1.3),(3,0,1.35),(5.5,0,2.4),(9,0,6.4),(12.6,0,10.6),(15,0,12.1),(16.6,0,11.9),(18.4,0,9.6),(20.6,0,5.4),(22.6,0,2.6),(25.2,0,1.3)]+loop(29.4,3.5,1.1)+[(33.4,1.6,1.5),(36.4,1.6,3.6),(39.4,1.6,6.4),(42.2,1.6,7.2),(45.4,1.6,5.6),(48.8,1.6,2.6),(53,1.6,1.4)]
class Line:
    """the track as a curve. frame(s) with s in metres: where a car stands, with its front to -Y and its floor at z=0"""
    def __init__(q,K=LINE,n=700): q.P,q.T=path(K,n); q.d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q.P,axis=0),axis=1))]; q.len=q.d[-1]
    def at(q,s): i=int(np.clip(np.searchsorted(q.d,s),1,len(q.d)-1)); u=(s-q.d[i-1])/(q.d[i]-q.d[i-1]); p=V(q.P[i-1]).lerp(V(q.P[i]),u); t=V(q.T[i-1]).lerp(V(q.T[i]),u).normalized(); return p,t
    def frame(q,s,up=.42):
        p,t=q.at(s); y=V((0,1,0)); y=(y-t*y.dot(t)).normalized(); n=t.cross(y)*1.; n=n if True else -n; X=y; Y=-t; Z=X.cross(Y); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=p+Z*up; return M
    def sx(q,x):      # the first place where the track passes x
        return q.d[int(np.argmax(q.P[:,0]>=x))]
def track(q,s0=0,s1=None,gap=None,posts=True,lit=True,name='track',step=.62):
    """rails, ties, spine and posts from s0 to s1. gap: (from, to) is missing, with bent ends"""
    s1=q.len if s1 is None else s1; g=root(name); R=[];S=[];T=[];B=[];Q=[]; s=np.arange(s0,s1,.31); ok=lambda a:not(gap and gap[0]<a<gap[1]); F=[q.frame(a,0) for a in s]
    for a,b,M,N in zip(s,s[1:],F,F[1:]):
        if not(ok(a) and ok(b)): continue
        for x in(-.52,.52): R.append((M@V((x,0,0)),N@V((x,0,0)),.055))
        S.append((M@V((0,0,-.42)),N@V((0,0,-.42)),.11))
    for i,(a,M) in enumerate(zip(s,F)):
        if not ok(a): continue
        if i%2==0: T+=[(M@V((-.52,0,0)),M@V((0,0,-.42)),.032),(M@V((.52,0,0)),M@V((0,0,-.42)),.032)]
        if lit and i%3==0: B.append(M@V((-.70,0,-.05)))
        p=M@V((0,0,-.5))
        if posts and i%10==4 and p.z>.5 and (M.to_3x3()@V((0,0,1))).z>.35: Q.append(((p.x,p.y,0),(p.x,p.y,p.z+.05),.085)); p.z>5 and Q.extend([((p.x,p.y-1.7,0),(p.x,p.y,p.z*.7),.06),((p.x,p.y+1.7,0),(p.x,p.y,p.z*.7),.06)])
    if gap:
        for e,sg in((gap[0],1),(gap[1],-1)):
            M=q.frame(e,0)
            for x,b in((-.52,.5),(.52,-.7)): pts=[M@V((x+b*.10*u*u*4,-sg*u*.9,-.30*u*u*4+.05*math.sin(u*9))) for u in np.linspace(0,.8,7)]; R+=[(c,d,.055) for c,d in zip(pts,pts[1:])]
            pts=[M@V((0,-sg*u*.5,-.42-.25*u*u)) for u in np.linspace(0,.9,6)]; S+=[(c,d,.11) for c,d in zip(pts,pts[1:])]
    rods(R,'PkR','rails',8,g); rods(S,'PkW','spine',10,g); rods(T,'PkW','ties',6,g); Q and rods(Q,'PkS','trestle',8,g); B and bulbs(B,.06,g); return g
def cart(M,i=0,bar=1,nose=True):
    """a coaster car. Front to -Y, people on z=0, seats at x -.36 and .36"""
    g=root(f'cart{i}',M)
    shell([(.52,.66,-.16,.05),(.66,.82,-.06,.02),(.74,.92,.22,.0),(.75,.94,.52,.0),(.77,.96,.60,.0)],'PkR','cbody',g,e=3.2)
    shell([(.785,.975,.56,.0),(.785,.975,.63,.0)],'PkW','crim',g,e=3.2,thick=.02,cap=False)
    if nose: ball((0,-.86,.16),(1.24,.50,.56),'PkR','cnose',g,40); ball((0,-1.09,.20),(.26,.12,.26),'PkBulb','lamp',g)
    cube((0,.44,.24),(1.30,.44,.44),'PkG','cbench',g); cube((0,.70,.66),(1.36,.10,.92),'PkK','cback',g,bevel=.05)
    for x in(-.52,.52): [ball((x,y,-.28),(.12,.26,.26),'PkK','cwheel',g,18) for y in(-.5,.55)]
    if bar: rods([((-.68,-.18,.84),(.68,-.18,.84),.036),((-.68,-.18,.84),(-.68,-.50,.60),.030),((.68,-.18,.84),(.68,-.50,.60),.030)],'PkW','cbar',10,g)
    return g
def platform(x0,x1,y=1.1,z=1.0,roof=True):
    g=root('platform'); cube(((x0+x1)/2,y+1.5,z/2),(x1-x0,2.6,z),'PkG','pdeck',g); cube(((x0+x1)/2,y+.22,z+.01),(x1-x0,.18,.03),'PkW','pedge',g)
    if roof:
        rods([((x,y+2.5,z),(x,y+2.5,z+3.1),.07) for x in np.linspace(x0+.4,x1-.4,4)],'PkW','pposts',10,g)
        n=int((x1-x0)/.5)
        for i in range(n): o=cube((x0+.25+.5*i,y+1.4,z+3.15),(.5,2.9,.10),'PkR' if i%2 else 'PkW','proof',g,(-.12,0,0),.004); cube((x0+.25+.5*i,y-.04,z+2.86),(.5,.05,.34),'PkR' if i%2 else 'PkW','pval',g,bevel=.004)
        bulbs([(x,y-.10,z+2.66) for x in np.arange(x0+.25,x1,.5)],.06,g)
    return g
# ------------------------------------------------------------------ the booth
BW=2.5; BD=2.2; BC=.98      # half width, depth, height of the counter
def bottle(at,parent,k=1.):
    o=base.lathe([(0,0),(.052,0),(.056,.01),(.056,.115),(.048,.150),(.026,.185),(.026,.225),(.031,.228),(.031,.245),(0,.245)],m('PkW'),20,'bottle',parent); o.scale=(k,)*3; o.location=at
    r=base.lathe([(.0575,.045),(.0575,.085)],m('PkR'),20,'bottleband',parent,False); r.scale=(k,)*3; r.location=at; return o
def booth(bottles=True,little=True,shelf=True,sign_=True,awn=True):
    """front to -Y, the counter runs along y=0. The big plush sits at the right, behind the counter"""
    g=root('booth'); G={}; k=root('bframe'); k.parent=g
    for i in range(20): cube((-BW+.125+.25*i*1.,-.04,BC*.5-.03),(.25,.10,BC-.06),'PkR' if i%2 else 'PkW','front',k,bevel=.004)
    cube((0,.16,BC),(2*BW+.2,.62,.07),'PkK','counter',k,bevel=.015); cube((0,BD,1.5),(2*BW,.06,3.0),'PkBack','bback',k)
    for sx in(-1,1): cube((sx*BW,BD/2,1.5),(.06,BD,3.0),'PkBack','bside',k); rods([((sx*(BW+.02),-.02,0),(sx*(BW+.02),-.02,3.05),.06)],'PkW','bpost',10,k)
    if shelf:
        s=root('shelves'); s.parent=g
        for z in(1.15,1.72,2.29): cube((-.62,BD-.28,z),(3.3,.42,.05),'PkW','shelf',s,bevel=.005)
        if bottles:
            for z in(1.175,1.745,2.315):
                for cx in(-1.72,-.62,.48): [bottle((cx+(j-(3-r-1)/2)*.150,BD-.30,z+r*.215),s,.86) for r in range(3) for j in range(3-r)]
    if awn:
        a=root('awning'); a.parent=g; n=20
        for i in range(n):
            x=-BW-.12+(2*BW+.24)*(i+.5)/n; w=(2*BW+.24)/n; P=[(x-w/2,.25,3.32),(x+w/2,.25,3.32),(x+w/2,-.95,2.80),(x-w/2,-.95,2.80)]; F=[(0,1,2,3)]
            q=[(x-w/2+w*u,-.955,2.80-.26-.07*math.sin(pi*u)) for u in np.linspace(0,1,9)]; P+=q; F.append((3,2)+tuple(range(4+8,3,-1))); base.mesh('awn',P,F,m('PkR' if i%2 else 'PkW'),False,a)
        bulbs([(x,-1.0,2.86) for x in np.linspace(-BW,BW,17)],.05,a)
    if sign_:
        s=root('bsign'); s.parent=g; cube((0,.0,3.86),(4.5,.10,1.02),'PkK','sboard',s,bevel=.03); cube((0,-.03,3.86),(4.36,.10,.90),'PkPaper','sface',s,bevel=.02); words('KNOCK EVERYTHING DOWN.',(0,-.09,4.07),.295,'PkInk',parent=s); words('WIN THE BIG ONE.',(0,-.09,3.66),.345,'PkInkR',parent=s)
        bulbs([(x,-.06,z) for x in np.linspace(-2.35,2.35,20) for z in(3.30,4.42)],.05,s); rods([((sx*1.9,.0,3.0),(sx*1.9,.0,3.5),.045) for sx in(-1,1)],'PkS','sposts',8,s)
    p=root('price'); p.parent=g; cube((-1.55,-.12,.52),(1.30,.03,.44),'PkPaper','pface',p,bevel=.01); words('3 SHOTS  $5',(-1.55,-.142,.52),.20,'PkInk',parent=p)
    if little:
        for i,x in enumerate((-1.95,-1.35,-.75,-.15,.45)): b=bear(Tr((x,-.30,2.02))@Rz(-8+9*(i%3)),.20,f'little{i}',tied=1); rods([((x,-.30,2.40),(x,-.30,2.95),.012)],'PkRope','lrope',6,g)
    return g
def bear(M,k=1.,name='bear',tied=0,tag=0,face=0.):
    """a plush bear that sits, 2.2 m high at k=1, with button eyes. tied: with a rope round it. tag: a label on its ear"""
    g=root(name,M@Matrix.Scale(k,4)); s=20 if k<.5 else 44; f='PkFur'; B=lambda *a,**q:ball(*a,name=name+'_part',parent=g,seg=s,**q)
    B((0,.06,.74),(1.42,1.16,1.46),f); B((0,-.02,1.72),(1.22,1.08,1.08),f)
    for x in(-1,1): B((x*.47,.02,2.16),(.44,.26,.44),f); B((x*.47,-.09,2.16),(.27,.10,.27),'PkPad'); B((x*.74,-.22,.92),(.44,.50,.96),f,rot=(-.55,x*-.40,0)); B((x*.46,-.66,.27),(.52,1.02,.52),f,rot=(0,0,x*.22)); B((x*.57,-1.13,.29),(.38,.12,.40),'PkPad',rot=(0,0,x*.22))
    B((0,-.50,1.56),(.56,.40,.42),'PkPad'); B((0,-.70,1.66),(.21,.13,.15),'PkK'); rods([((0,-.700,1.60),(0,-.705,1.49),.012),((0,-.705,1.49),(-.09,-.685,1.53),.012),((0,-.705,1.49),(.09,-.685,1.53),.012)],'PkK',name+'_mouth',6,g)
    for x in(-1,1):
        c=V((x*.25,-.535,1.87)); o=base.lathe([(0,-.02),(.085,-.02),(.110,-.005),(.112,.012),(.098,.022),(.080,.012),(0,.012)],m('PkK'),28,name+'_eye',g); o.rotation_euler=(pi/2+.12,0,x*.20); o.location=c
        for a,b in((-1,-1),(1,1)): rods([(c+V((a*.024,-.022,b*.024)),c+V((-a*.024,-.022,-b*.024)),.007)],'PkW',name+'_thread',6,g); rods([(c+V((a*.024,-.024,-b*.024)),c+V((-a*.024,-.024,b*.024)),.007)],'PkW',name+'_thread',6,g)
    for x in(-1,1): B((x*.24,-.52,1.25),(.44,.13,.32),'PkR',rot=(0,x*.18,0))
    B((0,-.57,1.25),(.14,.13,.16),'PkR')
    if tied:
        for z,w in((.62,.76),(.80,.78),(.98,.72)): n=40; q=[(w*math.cos(2*pi*j/n)*1.10,-.06+w*.90*math.sin(2*pi*j/n)-.16*max(0,-math.sin(2*pi*j/n)),z+.05*math.sin(2*pi*j/n+z*5)) for j in range(n)]; rods([(q[j],q[(j+1)%n],.045) for j in range(n)],'PkRope',name+'_rope',8,g)
    if tag:
        t=root(name+'_tag',None); t.parent=g; t.location=(.68,-.10,2.10); t.rotation_euler=(.0,.35,-.2); cube((.16,-.03,-.16),(.40,.012,.30),'PkPaper',name+'_card',t,bevel=.004); rods([((-.02,0,.02),(.06,-.03,-.03),.008)],'PkK',name+'_string',6,t); words('MADE BY',(.16,-.04,-.10),.055,parent=t); words('KIDS',(.16,-.04,-.19),.085,parent=t)
    return g
def label(M=None):
    """the bear's label, for a close look: .60 x .44"""
    g=root('label',M); cube((0,0,0),(.62,.010,.46),'PkPaper','lcard',g,bevel=.012); cube((0,-.006,.120),(.62,.004,.012),'PkInkR','lline',g,bevel=0) if 0 else None
    words('MADE BY KIDS,',(0,-.009,.135),.070,'PkInk',parent=g); words('FOR KIDS',(0,-.009,.045),.086,'PkInkR',parent=g); rods([((-.25,-.008,-.025),(.25,-.008,-.025),.0025)],'PkInk','lrule',6,g); words('AGES 3 AND UP',(0,-.009,-.075),.056,'PkInk',parent=g); words('100% FLUFF',(0,-.009,-.155),.036,'PkInk',parent=g)
    r=base.lathe([(.020,-.006),(.034,-.006),(.034,.006),(.020,.006)],m('PkS'),24,'eyelet',g,False); r.rotation_euler=(pi/2,0,0); r.location=(-.265,-.004,.185); rods([((-.265,0,.185),(-.30,.01,.33),.006),((-.30,.01,.33),(-.27,.03,.50),.006)],'PkK','lstring',6,g); return g
# ------------------------------------------------------------------ the rest of the park
def ground(z=0.,s=90): o=base.mesh('ground',[(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],[(0,1,2,3)],m('PkGround'),False); return o
def arch(at=(0,0,0),w=3.4,h=4.6):
    g=root('arch',Tr(at)); L=[]
    for sx in(-1,1):
        for i in range(8): z=i*h/8; cube((sx*w,0,z+h/16),(.62,.62,h/8),'PkR' if i%2 else 'PkW','pillar',g,bevel=.02)
        ball((sx*w,0,h+.32),.66,'PkR','pball',g)
    n=24; A=[(w*1.0*math.cos(pi*j/n),0,h-.35+1.55*math.sin(pi*j/n)) for j in range(n+1)]; P=[(x*q,y,(h-.35)+(z-(h-.35))*q+dz) for q,dz in((1.,0.),(1.,1.0)) for x,_,z in A for y in(-.12,.12)]; b=2*(n+1)
    F=[(i*2,(i+1)*2,b+(i+1)*2,b+i*2) for i in range(n)]+[(i*2+1,b+i*2+1,b+(i+1)*2+1,(i+1)*2+1) for i in range(n)]+[(b+i*2,b+(i+1)*2,b+(i+1)*2+1,b+i*2+1) for i in range(n)]; base.mesh('board',P,F,m('PkK'),False,g)
    s='FUN  PARK'; ks=np.linspace(-.78,.78,len(s))
    for c,k in zip(s,ks):
        if c==' ': continue
        a=pi/2-k*.98; x=w*math.cos(a); z=h-.35+1.55*math.sin(a)+.50; words(c,(x,-.15,z),.86,'PkBulb',(90,0,0),g,depth=.01).rotation_euler=(pi/2,math.radians(0)+math.atan2(1.55*math.cos(a),w*math.sin(a)),0)
    bulbs([(x,-.17,z+d) for x,_,z in A for d in(.05,.95)],.055,g); return g
def sign(at,lines,w=1.5,h=.62,z=1.9,mt='PkPaper',ink='PkInk',arrow=0,yaw=0,size=.30):
    g=root('sign',Tr(at)@Rz(yaw)); rods([((0,.04,0),(0,.04,z),.05)],'PkS','spost',10,g); cube((0,0,z+h/2),(w,.06,h),'PkK','sb',g,bevel=.02); cube((0,-.02,z+h/2),(w-.10,.06,h-.10),mt,'sf',g,bevel=.02)
    for i,l in enumerate(lines): words(l,(-.18 if arrow else 0,-.055,z+h/2+((len(lines)-1)/2-i)*size*1.1),size,ink,parent=g)
    if arrow: x=w/2-.36; q=[(x-.14,-.056,z+h/2-.045),(x+.02,-.056,z+h/2-.045),(x+.02,-.056,z+h/2-.13),(x+.18,-.056,z+h/2),(x+.02,-.056,z+h/2+.13),(x+.02,-.056,z+h/2+.045),(x-.14,-.056,z+h/2+.045)]; base.mesh('arrow',q,[tuple(range(7))],m('PkInkR'),False,g)
    return g
def lights(P,Q,n=24,sag=.8):
    """a string of bulbs between two posts"""
    P,Q=V(P),V(Q); f=lambda u:P.lerp(Q,u)-V((0,0,sag*4*u*(1-u))); rods([(f(i/n),f((i+1)/n),.012) for i in range(n)],'PkK','wire',6); bulbs([f((i+.5)/n)-V((0,0,.06)) for i in range(n)],.055)
def stall(at,w=2.,yaw=0,name='stall'):
    g=root(name,Tr(at)@Rz(yaw)); n=8
    for i in range(n): cube((-w/2+w*(i+.5)/n,0,.55),(w/n,w*.7,1.1),'PkR' if i%2 else 'PkW','sfront',g,bevel=.003)
    rods([((sx*w*.48,sy*w*.33,1.1),(sx*w*.48,sy*w*.33,2.3),.035) for sx in(-1,1) for sy in(-1,1)],'PkW','sp',8,g); canopy(w*.75,w*.6,.7,g,2.3); return g
def moon(at,r):
    """a flat disc that faces -Y"""
    o=base.lathe([(0,0),(r,0)],m('PkMoon'),120,'moon',None,False); o.rotation_euler=(pi/2,0,0); o.location=at; return o
def valuables(M=None):
    """the operator's box: wallets, phones, watches, a string of pearls"""
    g=root('valuables',M); cube((0,0,.0),(.50,.34,.02),'PkW','vbot',g)
    for a,b in(((0,-.17,.11),(.50,.02,.24)),((0,.17,.11),(.50,.02,.24)),((-.25,0,.11),(.02,.36,.24)),((.25,0,.11),(.02,.36,.24))): cube(a,b,'PkW','vwall',g,bevel=.003)
    words('VALUABLES',(0,-.184,.11),.082,'PkInk',parent=g); rg=random.Random(3)
    for i in range(5): x,y=-.17+.085*i,rg.uniform(-.06,.08); w=root('wallet',None); w.parent=g; w.location=(x,y,.20+.012*(i%3)); w.rotation_euler=(rg.uniform(-.5,.5),rg.uniform(-.6,.6),rg.uniform(-1,1)); cube((0,0,0),(.12,.10,.022),'PkK' if i%2 else 'PkR','wl',w,bevel=.006); cube((0,.008,.0),(.11,.10,.010),'PkPaper','wn',w,bevel=.001)
    for i,(x,y) in enumerate(((-.12,.02),(.10,-.05),(.16,.07))): p=root('phone_',None); p.parent=g; p.location=(x,y,.265+.01*i); p.rotation_euler=(.7-.5*i,.5*i-.4,.6*i); cube((0,0,0),(.072,.145,.010),'PkK','ph',p,bevel=.008); cube((0,0,.006),(.062,.125,.002),'PkS','phs',p,bevel=.002)
    for x,y,r in((-.02,-.07,.036),(.05,.05,.034)): w=base.lathe([(r-.004,-.010),(r,-.010),(r,.010),(r-.004,.010)],m('PkK'),24,'strap',g,False); w.location=(x,y,.285); w.rotation_euler=(1.2,.3,0); o=base.lathe([(0,.0),(.022,0),(.022,.010),(0,.010)],m('PkW'),20,'dial',g); o.location=(x,y-r-.004,.292); o.rotation_euler=(1.4,0,0)
    return g

# ------------------------------------------------------------------ the people who work here. All three wear a straw hat with a red band and a red bow tie
def uniform(h,bow=True,hat=True):
    import people as Q
    sk=h.sk; z=sk['top']-.045; y=sk['y']; k=sk['w']/.078
    if hat:
        a=base.lathe([(.0,.092),(.094,.092),(.098,.086),(.099,.006),(.172,.004),(.174,-.002),(.170,-.006),(.092,-.004)],m('PkPaper'),48,'boater',None,False); b=base.lathe([(.1005,.010),(.1005,.046)],m('PkR'),48,'boaterband',None,False)
        for o in(a,b): o.scale=(k*1.0,k*1.14,1); o.location=(0,y,z); o.rotation_euler=(.07,0,0)
        bpy.context.view_layer.update(); h.rigid('Head',[a,b],'boater')
    if bow:
        n=h.rig.data.bones['Neck'].head_local; g=h.garments.get(h.gn) if hasattr(h,'gn') else None; zz=n.z-.012; yy=-.10
        if g is not None: q=g[0]; f=q[(np.abs(q[:,2]-zz)<.03)&(np.abs(q[:,0])<.05)]; yy=float(f[:,1].min()) if len(f) else yy
        L=[ball((x*.038,yy-.018,zz),(.070,.026,.050),'PkR','bow',rot=(0,x*.18,0)) for x in(-1,1)]+[ball((0,yy-.024,zz),(.024,.026,.030),'PkR','bow')]; bpy.context.view_layer.update(); h.rigid('Spine2',L,'bow')
    return h
def tache(h,w=.05,curl=.022):
    c=V(h.sk_mouth)+V((0,-.012,.016)); L=[]
    for x in(-1,1): q=[c+V((x*w*u,.018*u*u,-.010*math.sin(pi*u)+curl*u**3)) for u in np.linspace(0,1,9)]; L.append(base.tube([tuple(p) for p in q],[.0075*(1-.75*u) for u in np.linspace(0,1,9)],m('PkK'),8,'tache'))
    bpy.context.view_layer.update(); h.rigid('Head',L,'tache'); return h
def wheelman():
    import noise as NO,folk as FO
    h=NO.man('caucasian',.9,'average','skin_old_caucasian_male.jpg','hair_short02','outfit_male_elegantsuit01',(.80,.80,.78),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-oval':.5,'nose/nose-scale-depth-incr':.6},{'eye-left-slit':.45,'eye-right-slit':.45}); FO.grey_hair(h); return uniform(h)
def coasterman():
    import noise as NO
    h=NO.man('caucasian',.10,'average','skin_young_caucasian_male.jpg','hair_short04',NO.CS(1),(.80,.80,.78),'eyes_green.png','eyebrows_eyebrow011',{'chin/chin-prominent-incr':.5,'head/head-rectangular':.6,'mouth/mouth-scale-horiz-incr':.6},{'mouth-corner-puller':.6}); return uniform(h)
def barker():
    import noise as NO
    h=NO.man('caucasian',.5,'max','skin_middleage_caucasian_male.jpg','hair_short01','outfit_male_elegantsuit01',NO.zoned(NO.stripes,(.014,.014,.018),.95),'eyes_brown.png','eyebrows_eyebrow003',{'head/head-round':.6,'stomach/stomach-pregnant-incr':.5},{'mouth-corner-puller':.4}); return tache(uniform(h))
def _f(mod,fn): return lambda:getattr(__import__(mod),fn)()
PEOPLE=dict(wheelman=wheelman,coasterman=coasterman,barker=barker,granny=_f('crowd','granny'),cyclops=_f('cyclops','cyclops'),librarian=_f('noise','librarian'),bongoman=_f('noise','bongoman'),chips=_f('noise','chips'),elbows=_f('noise','elbows'))
# ------------------------------------------------------------------ spaghetti
def pile(at,R=.55,H=.32,n=520,rad=.0072,meat=5,seed=3,floor=0.):
    import spag; return spag.Spag(None,at,-9,R=R,H=H,n=n,rad=rad,meat=meat,seed=seed,still=True,floor=floor)
def drape(a,over,b,n=26,rad=.0125,spread=.10,seed=2,arc=.18,k=34):
    """noodles thrown from a, over a thing at `over`, hanging down to b"""
    import melt; rg=np.random.default_rng(seed); A=[]
    from scipy.interpolate import CubicSpline
    for i in range(n):
        o=rg.normal(0,spread,3)*[1,.6,.5]; q=rg.normal(0,spread*.35,3); e=rg.normal(0,spread*1.2,3)*[1,.7,1]; P=np.array([np.array(a)+o,(np.array(a)+np.array(over))/2+[0,0,arc]+o*.6,np.array(over)+q+[0,0,.02],(np.array(over)+np.array(b))/2+[.02,0,.03]+e*.5,np.array(b)+e]); A.append(CubicSpline([0,.3,.55,.78,1],P)(np.linspace(0,1,k)))
    return melt.tubes(A,rad)
def splash(at,n=70,L=(.4,1.2),up=(.1,1.),seed=4,rad=.0125,floor=0.):
    import melt; rg=np.random.default_rng(seed); d=rg.normal(0,1,(n,3)); d[:,2]=rg.uniform(*up,n); d/=np.linalg.norm(d,axis=1,keepdims=True); return melt.tubes(list(melt.burst(np.array(at)+rg.normal(0,.08,(n,3)),d,34,rg.uniform(*L,n),rg,.08,.45,floor)),rad)
def boater(at,tilt=(0,0,0)):
    """a straw hat without a head"""
    a=base.lathe([(.0,.092),(.094,.092),(.098,.086),(.099,.006),(.172,.004),(.174,-.002),(.170,-.006),(.092,-.004)],m('PkPaper'),48,'boaterair',None,False); b=base.lathe([(.1005,.010),(.1005,.046)],m('PkR'),48,'boaterair',None,False)
    for o in(a,b): o.matrix_world=Tr(at)@Rx(tilt[0])@Ry(tilt[1])@Rz(tilt[2])@Matrix.Scale(1.25,4)
def boothsign(at=(0,.9,0),up=0.):
    """the booth's sign, still up when the booth is gone"""
    s=root('bsign',Tr(at)@Tr((0,0,up))); cube((0,.0,3.86),(4.5,.10,1.02),'PkK','sboard',s,bevel=.03); cube((0,-.03,3.86),(4.36,.10,.90),'PkPaper','sface',s,bevel=.02); words('KNOCK EVERYTHING DOWN.',(0,-.09,4.07),.295,'PkInk',parent=s); words('WIN THE BIG ONE.',(0,-.09,3.66),.345,'PkInkR',parent=s); bulbs([(x,-.06,z) for x in np.linspace(-2.35,2.35,20) for z in(3.30,4.42)],.05,s); rods([((sx*2.0,.06,-up),(sx*2.0,.06,3.5),.06) for sx in(-1,1)],'PkW','sposts',10,s); return s
def button(M,r=.11):
    """a sewn button eye, faces -Y"""
    g=root('button',M); o=base.lathe([(0,-.18*r),(.76*r,-.18*r),(r,-.05*r),(1.02*r,.11*r),(.89*r,.20*r),(.73*r,.11*r),(0,.11*r)],m('PkK'),36,'btn',g); o.rotation_euler=(pi/2,0,0)
    q=.22*r; rods([(V((-q,-.20*r,-q)),V((q,-.20*r,q)),.065*r),(V((-q,-.22*r,q)),V((q,-.22*r,-q)),.065*r)],'PkW','thread',6,g); return g
def bowtie(M,k=1.):
    g=root('bowbig',M@Matrix.Scale(k,4)); [ball((x*.24,0,0),(.44,.13,.32),'PkR','bowb',g,rot=(0,x*.18,0)) for x in(-1,1)]; ball((0,-.05,0),(.14,.13,.16),'PkR','bowb',g)
