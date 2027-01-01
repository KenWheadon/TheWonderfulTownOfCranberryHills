"""lot.py : Extreme Big Market seen from outside, for ink: the store front, the parking lot, carts, the cart corral, Daniel, the unicorn, and Shrimp Detective in an apron. Metres, Z up.
Chapters 17 and 18 share it. It needs town.py and park.py (chapter 13), unicorn.py and unicorn.npz (Mane Street) and setpieces.py.
lot() the ground, front() the store at y=FY with its doors at x=0, corral() the cart return at x=CX, its open end towards -Y, cart() one shopping cart, parked() cars, daniel(), unicorn(), apron(h)."""
import bpy,math,random,os,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,base,setpieces as SP
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__))
PK.COL.update(LtRed=(.62,.02,.02),LtW=(.9,.9,.9),LtWire=(.012,.012,.014),LtGrey=(.35,.35,.36),LtWheel=(.02,.02,.02),LtPale=(.80,.80,.80),LtApron=(.62,.015,.015),LtCar0=(.80,.80,.80),LtCar1=(.03,.03,.03),LtCar2=(.35,.35,.35),LtCarW=(.05,.05,.06),LtDoor=(.02,.02,.022))
FY=14.; CX=5.4; Y0,Y1=-2.3,2.5      # the corral's open end and its closed end
SLOT=2.8
def flat(x0,y0,x1,y1,z,mt,name='flat'): return T.sheet(x0,y0,x1,y1,z,mt,name)
def lot():
    flat(-60,-60,60,10.6,0,'TnRoad','ground'); cube((0,25,.03),(120,28.8,.14),'TnWalk','walk',bevel=0)
    for i in range(-9,10):
        x=i*SLOT+1.2
        for a,b in((-2.6,2.9),(-15.5,-10)): flat(x-.06,a,x+.06,b,.006,'PkPaper','line')
    for i in range(9): flat(-1.9+i*.45,4.2,-1.66+i*.45,10.1,.006,'PkPaper','line')
def front(doors=0.,name='EXTREME BIG MARKET'):
    """doors: 0 shut .. 1 open"""
    W=17; H=6.2; Y=FY
    for a,b in((-W,-1.8),(1.8,W)): cube(((a+b)/2,Y+.25,H/2),(b-a,.4,H),'TnWall','wall',bevel=0)
    cube((0,Y+.25,(H+2.8)/2),(3.6,.4,H-2.8),'TnWall','wall',bevel=0); cube((0,Y+.2,H+.12),(2*W+.3,.7,.28),'TnTrim','cap',bevel=.02)
    a,b=name.split(' ',1) if ' ' in name else (name,'')      # EXTREME is the biggest word in town, and the hours stand on top of it all
    cube((0,Y-.12,6.05),(12.6,.34,4.7),'PkK','board',bevel=.04); words(a,(0,Y-.31,7.05),2.62,'LtW'); words(b,(0,Y-.31,4.72),1.62,'LtW')
    cube((0,Y-.14,9.62),(14.6,.36,2.2),'LtRed','opensign',bevel=.04); words('OPEN 24 HOURS A DAY',(0,Y-.34,9.62),1.30,'LtW')
    for sx in(-1,1):
        for k in range(29):
            a,b=sorted((sx*(4.1+k*.42),sx*(4.1+(k+1)*.42))); base.mesh('awn',[(a,Y,3.6),(b,Y,3.6),(b,Y-1.4,2.95),(a,Y-1.4,2.95),(a,Y-1.4,2.70),(b,Y-1.4,2.70)],[(0,1,2,3),(3,2,5,4)],m('LtRed' if k%2 else 'PkPaper'),False)
        for a,b in((2.3,6.2),(6.6,11.),(11.4,16.2)):
            x=sx*(a+b)/2; cube((x,Y,1.7),(b-a+.2,.2,2.5),'TnTrim','wf',bevel=0); cube((x,Y-.06,1.7),(b-a,.16,2.3),'TnGlass','glass',bevel=0); cube((x,Y-.15,1.7),(.07,.06,2.3),'TnTrim','mull',bevel=0)
        cube((sx*4.2,Y-.17,1.75),(1.5,.03,1.3),'PkPaper','poster',bevel=0); words('CARROTS' if sx>0 else 'FRESH APPLES',(sx*4.2,Y-.20,2.12),.24 if sx>0 else .19); words('2 FOR $1' if sx>0 else '99¢',(sx*4.2,Y-.20,1.62),.34 if sx>0 else .55,'PkInkR')
        cube((sx*1.84,Y,1.4),(.12,.5,2.8),'TnTrim','jamb',bevel=0)
    cube((0,Y+.9,1.4),(3.6,.05,2.8),'LtDoor','inside',bevel=0); cube((0,Y-.02,2.86),(3.8,.5,.16),'TnTrim','lintel',bevel=0)
    for sx in(-1,1):
        o=sx*1.62*doors; x=sx*.89+o
        cube((x,Y+.17,1.36),(1.70,.03,2.70),'TnGlass','door',bevel=0)
        for q in(-.83,.83): cube((x+q,Y+.15,1.36),(.08,.08,2.70),'PkS','doorbar',bevel=0)
        cube((x,Y+.15,2.68),(1.72,.08,.08),'PkS','doorbar',bevel=0); cube((x,Y+.15,.10),(1.72,.08,.16),'PkS','doorbar',bevel=0)
    for x in(-3.,-2.3,2.3,3.): rods([((x,10.95,.1),(x,10.95,1.05),.08)],'PkG','bollard',18); ball((x,10.95,1.05),.16,'PkG','bollard')
def kit():
    """a shopping cart for ink: fewer and thicker wires than the film's, or it prints as a black box"""
    k=KIT.get('k')
    try:
        if k and k.parts[0].name: return k
    except ReferenceError: pass
    k=type('K',(),{})(); w=m('LtWire'); yb,yf=.06,.92
    def P(u,sd,top): return V((sd*(.275-.07*u)*(1 if top else .86),yb+(yf-yb)*u-(0 if top else .06*u),(.985-.085*u) if top else (.50+.08*u)))
    big=[(SP.rnd([P(0,-1,1),P(1,-1,1),P(1,1,1),P(0,1,1)],.07,6,True),True),(SP.rnd([P(0,-1,0),P(1,-1,0),P(1,1,0),P(0,1,0)],.05,5,True),True)]; thin=[]
    for sd in(-1,1): big+=[(SP.rnd([(sd*.27,0,1.02),(sd*.272,.06,.99),(sd*.255,.10,.50),(sd*.235,.03,.20),(sd*.235,.03,.12)],.06),False),(SP.rnd([(sd*.235,.03,.20),(sd*.165,.86,.215),(sd*.165,.86,.12)],.04),False)]
    big+=[([(-.235,.03,.2),(.235,.03,.2)],False),([(-.165,.86,.215),(.165,.86,.215)],False)]
    for i in range(1,8): thin+=[([P(i/8,sd,1),P(i/8,sd,0)],False) for sd in(-1,1)]
    for i in range(1,5): t=i/5; q=lambda u,top:P(u,-1,top).lerp(P(u,1,top),t); thin+=[([q(1,1),q(1,0)],False),([q(0,1),q(0,0)],False),([q(0,0),q(1,0)],False)]
    for z in(.35,.68): thin.append((SP.rnd([P(u,sd,1).lerp(P(u,sd,0),z) for u,sd in((0,-1),(1,-1),(1,1),(0,1))],.05,4,True),True))
    k.parts=[SP.curves(big,.0125,w,'cartframe',2),SP.curves(thin,.0045,w,'cartwire',1),SP.curves([([(-.275,0,1.02),(.275,0,1.02)],False)],.022,m('LtRed'),'handle',4)]
    o=rods([((x-.016,y,.064),(x+.016,y,.064),.066) for x,y in((.235,.03),(-.235,.03),(.165,.86),(-.165,.86))],'LtWheel','wheels',20); k.parts.append(o.data); bpy.data.objects.remove(o)
    def make(at=(0,0),turn=0,z=0):
        e=root('Cart',Tr((*at,z))@Rz(turn))
        for me in k.parts: SP.link(bpy.data.objects.new('cart',me)).parent=e
        return e,[]
    k.make=make; KIT['k']=k; return k
KIT={}
def cart(at=(0,0),turn=0,z=0,load=0,seed=4):
    """the handle is over `at`, the basket points to +Y at turn 0. load 0..1: how full of spaghetti"""
    e,_=kit().make(at,turn,z); bpy.context.view_layer.update()
    for i,c in enumerate(e.children): c.name='cartpart'
    if load:
        c=e.matrix_world@V((0,.50,0)); import melt; rg=np.random.default_rng(seed); A=[]; n=int(170*load); u=np.linspace(0,1,34); R=np.array(e.matrix_world.to_3x3())
        for i in range(n):
            a=rg.uniform(0,6.283); r=.95*rg.uniform(.05,1)**.5; w=rg.uniform(1.,2.6)*rg.choice([-1,1]); th=a+w*u; q=r*(1-.25*np.sin(u*3.1)*rg.uniform(0,1)); x=.215*q*np.cos(th); y=.37*q*np.sin(th); zz=.66+.62*load*(1-q**2.2)*.62+.30*load+.02*np.sin(u*9+i); A.append(np.stack([x,.50+y,zz],1))
        for i in range(int(46*load)):      # over the sides
            s=rg.choice([-1,1]); y0=rg.uniform(.12,.86); d=rg.uniform(.10,.46); q=u; x=np.where(q<.4,s*(.05+.24*q/.4),s*(.29+.012*np.sin(q*9+i))); zz=np.where(q<.4,1.04+.14*load*np.cos(q*3.),1.04+.05*load-d*np.clip((q-.4)/.6,0,1)); A.append(np.stack([x,y0+.05*np.sin(q*5+i),zz],1))
        P=np.array(e.matrix_world); A=[a@P[:3,:3].T+P[:3,3] for a in A]; melt.tubes(A,.014)
    return e
def corral(out=0.,n=5,first=1.35,sign=1):
    """n carts nested in it; the last one sticks out by `out` metres more. Returns the handle place of the last cart"""
    x=CX; w=.62; L=[]
    for sx in(-1,1):
        for z in(.40,.98): L+=[((x+sx*w,Y0,z),(x+sx*w,Y1,z),.036)]
        for y in(Y0,Y0+1.6,Y0+3.2,Y1): L.append(((x+sx*w,y,0),(x+sx*w,y,1.0),.036))
        L.append(((x+sx*w,Y0,.95),(x+sx*w,Y0,2.62),.036))
    for z in(.40,.98): L.append(((x-w,Y1,z),(x+w,Y1,z),.036))
    L.append(((x-w,Y0,2.62),(x+w,Y0,2.62),.036)); rods(L,'PkS','corralbar',12)
    if sign:
        cube((x,Y0,2.27),(1.16,.06,.62),'PkK','csign',bevel=.01)
        for y,r in((Y0-.04,(90,0,0)),(Y0+.04,(90,0,180))): words('CART',(x,y,2.42),.27,'LtW',r); words('RETURN',(x,y,2.14),.27,'LtW',r)
        cube((x-w,Y0+.85,2.27),(.06,1.36,.62),'PkK','csign',bevel=.01); words('CART',(x-w-.04,Y0+.85,2.42),.27,'LtW',(90,0,-90)); words('RETURN',(x-w-.04,Y0+.85,2.14),.27,'LtW',(90,0,-90)); rods([((x-w,Y0+1.5,.95),(x-w,Y0+1.5,2.6),.03)],'PkS','corralbar',12)
    y=first
    for k in range(n): y=first-k*.27-(out if k==n-1 else 0); cart((x,y),0)
    return y
def car(at,turn=0,k=0):
    """a plain family car, nose to -Y"""
    g=root('pcar',Tr((*at,0))@Rz(turn)); mt=f'LtCar{k%3}'
    def loft(R,mt,n):
        P=[];F=[]; N=20
        for y,w,z0,z1 in R: P+=[(w*math.copysign(abs(math.cos(a))**.45,math.cos(a)),y,(z0+z1)/2+(z1-z0)/2*math.copysign(abs(math.sin(a))**.45,math.sin(a))) for a in(2*pi*i/N for i in range(N))]
        for i in range(len(R)-1): F+=[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for j in range(N)]
        F+=[tuple(range(N))[::-1],tuple(range((len(R)-1)*N,len(R)*N))]; o=base.mesh(n,P,F,m(mt),True,g); o.data.set_sharp_from_angle(angle=.8); return o
    loft([(-2.18,.70,.34,.62),(-2.10,.84,.26,.76),(-1.2,.90,.24,.88),(-.75,.91,.24,.94),(1.6,.91,.24,.98),(2.05,.84,.28,.92),(2.15,.72,.36,.80)],mt,'pcar_body')
    loft([(-.85,.70,.90,.96),(-.15,.66,.90,1.42),(.95,.66,.90,1.44),(1.65,.70,.90,1.02)],'LtCarW','pcar_glass'); loft([(-.18,.60,1.40,1.47),(.98,.60,1.41,1.49)],mt,'pcar_roof')
    for sx in(-1,1):
        rods([((sx*.70,-.80,.95),(sx*.62,-.15,1.44),.035),((sx*.62,.95,1.45),(sx*.70,1.62,1.0),.04),((sx*.68,.40,.95),(sx*.64,.40,1.44),.035)],mt,'pcar_post',8,g)
        for y in(-1.38,1.32): rods([((sx*.70,y,.33),(sx*.925,y,.33),.33)],'PkK','pcar_wheel',28,g); rods([((sx*.90,y,.33),(sx*.935,y,.33),.19)],'PkS','pcar_hub',20,g)
        ball((sx*.60,-2.12,.60),(.30,.12,.18),'PkPaper','pcar_lamp',g)
    return g
def parked(which=(-3,-1,2,3),row2=1):
    for i in which: car((i*SLOT+(-8.4 if i<0 else CX),.4),180 if i%2 else 0,i%3)
    if row2: [car((x,-12.7),t,k) for x,t,k in((-7,0,1),(-1.5,180,0),(4.2,0,2),(12.6,180,0))]
# ------------------------------------------------------------------ people
def daniel():
    """the man who returns his cart: Mane Street's own body, clothes and face, in the newer body system"""
    import json,folk as FO,crowd as CR
    c=json.load(open(HERE+'/daniel.json')); ex={**CR.EX,**{'proud':c['expressions']['grin'],'soft':c['expressions']['soften'],'think':c['expressions']['think']}}
    h=FO.Folk(dict(CR.base,expressions=ex,expression_set='african',shape=c['shape'],skin=c['skin'],eye_colour=c['eye_colour'],eyebrows=c['eyebrows'],dress=[(c['outfit'],None,None),(c['shoes'],None,None)])); CR.finish(h); h.TALL=1.; return h
def apron(h):
    """a plain red apron over the trench coat"""
    from scipy.spatial import cKDTree
    B=h.rig.data.bones; nb=len(h.bones); Q=[];W=[]
    for n in('skirt','outfit_toigo_male_double-breasted_suit','belt','collar'):
        o=h.parts[n]; me=o.data; v=np.empty(len(me.vertices)*3); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3); w=np.zeros((len(v),nb)); gi=[h.bones.index(g.name) if g.name in h.bones else -1 for g in o.vertex_groups]
        for i,q in enumerate(me.vertices):
            for g in q.groups:
                if gi[g.group]>=0: w[i,gi[g.group]]=g.weight
        Q.append(v); W.append(w)
    Q=np.concatenate(Q); W=np.concatenate(W); arm=[h.bones.index(b) for b in h.bones if 'Arm' in b or 'Hand' in b]; k=(W[:,arm].sum(1)<.25)&(Q[:,1]<.06); Q=Q[k]; W=W[k]
    hz=B['LeftUpLeg'].head_local.z; wz=hz+.127; top=B['Spine2'].head_local.z+.115; bot=h.ground+.47; nx,nz=25,34; P=[]; Z=np.linspace(top,bot,nz)
    def hw(z): return .105+.02*(top-z)/(top-wz) if z>wz+.03 else .225+.05*(wz-z)
    Y=np.zeros((nz,nx)); X=np.zeros((nz,nx))
    for i,z in enumerate(Z):
        for j in range(nx):
            x=hw(z)*(2*j/(nx-1)-1); d=np.hypot((Q[:,0]-x),(Q[:,2]-z)); s=d<.045; X[i,j]=x; Y[i,j]=np.percentile(Q[s,1],4) if s.sum()>2 else np.nan
    for i in range(nz):
        r=Y[i]; ok=~np.isnan(r); Y[i]=np.interp(np.arange(nx),np.nonzero(ok)[0],r[ok]) if ok.any() else Y[i-1]
    for _ in range(5): Z_=Y.copy(); Z_[1:-1]=np.minimum(Y[1:-1],(Y[:-2]+Y[2:]+2*Y[1:-1])/4); Z_[:,1:-1]=np.minimum(Z_[:,1:-1],(Z_[:,:-2]+Z_[:,2:]+2*Z_[:,1:-1])/4); Y=Z_
    Y-=.022; P=np.stack([X,Y,np.repeat(Z[:,None],nx,1)],2).reshape(-1,3); tr=cKDTree(Q); d,ix=tr.query(P,k=8); w=W[ix].mean(1); w/=w.sum(1,keepdims=True)+1e-9
    F=[(i*nx+j,(i+1)*nx+j,(i+1)*nx+j+1,i*nx+j+1) for i in range(nz-1) for j in range(nx-1)]; h.skinned('apron',P,F,w.astype(np.float32),m('LtApron'),.007,1)
    L=[]; iw=int(np.argmin(abs(Z-(wz+.02))))      # the strings: round the waist, and up to the collar
    for s in(0,nx-1):
        a=V(P[s]); b=V((np.sign(X[0,s])*.085,h.eo.y-.035,h.eo.z-.015)); L.append(base.tube([tuple(a),tuple((a+b)/2+V((0,-.022,.0))),tuple(b)],.0075,m('LtApron'),8))
    h.rigid('Spine2',L,'apronstrap'); return h
class Uni(T.Doll):
    pass
def unicorn(at=(0,0),yaw=0,pose='stand',neck=14,head=6,turn=0,lift=0,ph=.30,bill=1,bw=.40,bturn=0,k=1.,dens=.16,rad=3.4,air=.0,z=0.):
    """yaw 0: it faces -Y. pose stand, or gallop at stride phase ph. Returns a Doll with places: mouth, eyeL, eyeR"""
    import unicorn as U
    old=U.make_hair
    def hair(rng=np.random.default_rng(3),dens=1.):
        H=old(np.random.default_rng(3),dens)
        for h in H.values(): h.rad*=rad
        return H
    U.make_hair=hair
    def fn(t):
        if pose=='gallop': p=U.gallop(ph); return p,(at[0],at[1],z),yaw,1.6+air
        return U.grounded(U.stand(neck=neck,head=head,yaw=turn,lift=lift)),(at[0],at[1],z),yaw,air
    try: u=U.Unicorn(fn,24,[1],dens=dens,warm=.7)
    finally: U.make_hair=old
    bpy.context.view_layer.update(); mo=V(u.mouth[0]); H=np.array(u.headR[0]); D=T.Doll(list(u.objs.values()),mo,yaw,at,Tr((*at,z))@Rz(yaw)); D.u=u; D.fwd=V(H@np.array([0,-1,0])); D.up=V(H@np.array([0,0,1]))
    for s,n in((1,'eyeL'),(-1,'eyeR')): q=np.empty(len(u.objs[n].data.vertices)*3); u.objs[n].data.vertices.foreach_get('co',q); setattr(D,n,V(q.reshape(-1,3).mean(0)))
    if bill:
        b=SP.bill(bw,bw*.43); U_=V((0,0,1)); X=(Matrix.Rotation(math.radians(bturn),3,'Z')@V(H@np.array([1,0,0]))); X=(X-U_*X.dot(U_)).normalized(); b.matrix_world=Tr(mo-X*bw*.5+D.fwd*.012-U_*bw*.13)@Matrix((X,U_,X.cross(U_))).transposed().to_4x4(); b.name='ubill'; D.bill=b
    return D
def money(M,w=.34):
    b=SP.bill(w,w*.43); b.matrix_world=M; b.name='ubill'; return b
