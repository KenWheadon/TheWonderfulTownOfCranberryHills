"""The crew. c the Chief, b Brenda, r Kevin; k the baker, o the office man, i the ice shop owner, n Nana.  MAKE[letter]()
Everybody of the crew has a FIRE tank and a WATER tank on the back, a flame nozzle in the right hand and a water nozzle in the left."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import people as Q, uniform as U, cust as CU, nana as NA, folk as FO, base
from people import mat, prim, link, fabric, cloth
from setpieces import text, curves
from base import mesh, lathe
import crowd as CR
FACES={'shock':{'eye-left-opened-up':1.4,'eye-right-opened-up':1.4,'eyebrows-left-up':1.3,'eyebrows-right-up':1.3,'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.,'mouth-open':.35},'panic':{'eye-left-opened-up':1.4,'eye-right-opened-up':1.4,'eyebrows-left-inner-up':1.3,'eyebrows-right-inner-up':1.3,'mouth-depression':.2,'mouth-retraction':.8,'mouth-open':.45},'mad':{'eyebrows-left-down':1.1,'eyebrows-right-down':1.1,'nose-compression':.6,'mouth-retraction':.35,'eye-left-opened-up':.4,'eye-right-opened-up':.4}}
for _d in(CR.EX,NA.EX): _d.update(FACES)
V=Vector; pi=math.pi; CS1,CS3='outfit_male_casualsuit01','outfit_male_casualsuit03'
def turnout(col):
    """heavy coat and trousers with reflective bands. The bands are a distance written on every point"""
    def make(s,name,meta):
        m=cloth(col,normal=1.3,rough=.9)(s,name,meta); m.name='Turnout'; Vx,F,W=s.garments[name]; B=s.rig.data.bones; J=list(s.bones); top=np.argmax(W,1); d=np.full(len(Vx),.3)
        def near(v): 
            v=np.asarray(v); i=np.abs(v).argmin(0); return v[i,np.arange(v.shape[1])]
        for S in('Left','Right'):
            ar=np.isin(top,[J.index(S+b) for b in('Arm','ForeArm','Hand')]); a=np.array(B[S+'Arm'].head_local); w=np.array(B[S+'Hand'].head_local); L=np.linalg.norm(w-a); u=(Vx-a)@((w-a)/L); d=np.where(ar,near([u-L*.82,u-L*.36]),d)
        h=lambda b:B[b].head_local.z; tr=np.isin(top,[J.index(b) for b in('Spine','Spine1','Spine2','Neck','LeftShoulder','RightShoulder')]); d=np.where(tr,near([Vx[:,2]-(h('Spine2')+.02),Vx[:,2]-(h('Hips')+.02)]),d); lg=np.isin(top,[J.index(S+b) for S in('Left','Right') for b in('UpLeg','Leg','Foot','ToeBase')]+[J.index('Hips')]); kn=h('LeftLeg'); an=h('LeftFoot'); d=np.where(lg,near([Vx[:,2]-(an+.42*(kn-an)),Vx[:,2]-(h('Hips')+.02)]),d)
        ob=s.parts[name]; at=ob.data.attributes.new('bd','FLOAT','POINT'); at.data.foreach_set('value',d.astype(np.float32)); t=m.node_tree; N,L_=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='bd'; ab=N.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; L_.new(a.outputs['Fac'],ab.inputs[0])
        for lim,c in((.036,(.72,.95,.03,1)),(.016,(.86,.87,.88,1))):
            k=N.new('ShaderNodeMath'); k.operation='LESS_THAN'; k.inputs[1].default_value=lim; L_.new(ab.outputs[0],k.inputs[0]); i=p.inputs['Base Color']; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L_.new(k.outputs[0],x.inputs[0]); 
            if i.links: L_.new(i.links[0].from_socket,x.inputs[6])
            else: x.inputs[6].default_value=i.default_value
            x.inputs[7].default_value=c; L_.new(x.outputs[2],i)
        return m
    return make
def helmet(h,col,name,shield=(.80,.60,.10),big=1.):
    """the old leather kind: ribs, a wide brim that is long at the back, a shield on the front"""
    sk=h.sk; z=sk['top']-.072; R=Q.band_radius(sk,z,.016,.016); c=V((0,sk['y'],z)); m=mat('Helm'+name,col,.28,Coat_Weight=.7); n=72; k=12; P=[]; tl=Matrix.Rotation(math.radians(-6),3,'X')
    for i in range(k+1):
        u=i/k*pi/2
        for j in range(n): a=2*pi*j/n; rib=1+.035*max(0,math.cos(a*4))**14*math.cos(u)**.3; q=R(a)*math.cos(u)**.62*rib; P.append(tuple(c+tl@V((q*math.cos(a),q*math.sin(a)*1.04,.128*math.sin(u)**.95*rib))))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; L=[mesh('dome',P,F,m)]; P=[]
    for i in range(7):
        u=i/6
        for j in range(n): a=2*pi*j/n; w=.026+.070*max(0,math.sin(a))**1.6+.004*max(0,-math.sin(a)); q=R(a)+w*u*big; P.append(tuple(c+tl@V((q*math.cos(a),q*math.sin(a)*1.04,.004-.030*u**1.5*(.5+.8*max(0,math.sin(a)))+.006*max(0,-math.sin(a))*u))))
    o=mesh('brim',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(6) for j in range(n)],m); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.007; L.append(o)
    g=mat('HelmGold',shield,.25,.9); k_=mat('HelmInk',(.02,.02,.02),.5); y=R(-pi/2)*.98+.004; at=c+tl@V((0,-y,.062)); Rt=tl.to_4x4()@Matrix.Rotation(-.34,4,'X'); me=[(-.046,0,.050),(.046,0,.050),(.050,0,.005),(.030,0,-.040),(0,0,-.058),(-.030,0,-.040),(-.050,0,.005)]; o=mesh('shield',me,[tuple(range(7))],g,False); o.matrix_world=Matrix.Translation(at)@Rt; o.modifiers.new('s','SOLIDIFY').thickness=.010; L.append(o)
    for s,sz,zz in((name,.030 if len(name)<6 else .024,.014),('F.D.',.020,-.018)): t=text(s,(0,0,0),sz,k_,(90,0,0),.0006); t.matrix_world=Matrix.Translation(at)@Rt@Matrix.Translation((0,-.012,zz))@Matrix.Rotation(pi/2,4,'X'); L.append(t)
    bpy.context.view_layer.update(); h.rigid('Head',L,'helm')
def pack(h):
    """two tanks on the back. FIRE and WATER"""
    B=h.rig.data.bones; G=h.garments[h.gar][0]; s2=B['Spine2'].head_local; q=G[(np.abs(G[:,2]-s2.z)<.10)&(np.abs(G[:,0])<.12)]; y=float(q[:,1].max()); L=[]; r=mat('TankR',(.72,.014,.010),.2,Coat_Weight=1.); b=mat('TankB',(.012,.10,.62),.2,Coat_Weight=1.); ch=mat('TankC',(.75,.75,.77),.2,1.); k=mat('TankK',(.015,.015,.017),.6); w=(.97,.95,.88); h.port={}
    for s,m,t in((1,b,'WATER'),(-1,r,'FIRE')):   # his left is +X
        x=s*.115; yy=y+.115; z0=s2.z-.27; o=lathe([(.001,0),(.06,.004),(.092,.03),(.098,.07),(.098,.46),(.090,.51),(.055,.55),(.024,.56),(.024,.60),(.001,.60)],m,40,'tank'); o.location=(x,yy,z0); L.append(o); L+=[prim('cyl',V((x,yy,z0+.62)),(.075,.075,.018),ch,bevel=.004),prim('cyl',V((x,yy,z0+.10)),(.203,.203,.022),ch,bevel=.003,seg=40),prim('cyl',V((x,yy,z0+.44)),(.203,.203,.022),ch,bevel=.003,seg=40)]
        t_=text(t,(0,0,0),.088 if s<0 else .068,mat('TankT',w,.5),(90,90,180),.001); t_.matrix_world=Matrix.Translation((x,yy+.100,z0+.27))@Matrix.Rotation(pi,4,'Z')@Matrix.Rotation(pi/2,4,'X')@Matrix.Rotation(-pi/2,4,'Z'); L.append(t_); h.port['Left' if s>0 else 'Right']=V((x*1.75,yy,z0+.03))
    L.append(prim('box',V((0,y+.028,s2.z)),(.30,.05,.42),k,bevel=.015))
    bpy.context.view_layer.update(); h.rigid('Spine2',L,'pack')
    fr=lambda x,z:float(G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-x)<.03)][:,1].min())
    S=[]
    for s in(-1,1):
        pts=[V((s*.115,fr(s*.115,z)-.007,z)) for z in np.linspace(s2.z-.12,s2.z+.13,7)]; S.append(([tuple(p) for p in pts],False))
    h.weld('straps',curves(S,.012,k,'straps',2),'Spine2')
def fighter(eth,old,weight,skin,hair,col,hat,name,eyes='eyes_brown.png',brow='eyebrows_eyebrow003',extra={},base_={},fem=False,muscle='average',**k):
    g=CS1; bulk=lambda B:np.full(len(B),.016 if weight!='max' else .012)*np.clip((B[:,2]-.02)/.2,0,1)*np.clip((1.52-B[:,2])/.10,0,1)
    sh=FO.fem(eth,old) if fem else Q.shape(eth,old,muscle,weight,.35); import crowd as CR, troupe as TR
    h=FO.Folk(dict(CR.base,shape={**sh,**extra},skin=skin,eye_colour=eyes,eyebrows=brow,base=base_,puff={g:bulk},**({'hair':hair} if hair else {}),dress=[(g,turnout(col),None),('shoes_shoes01',cloth((.02,.02,.02),rough=.5),None)],**k)); CR.finish(h); TR.slim(h); h.TALL=1.; h.gar=g; helmet(h,hat,name); pack(h); return h
BLK=(.040,.036,.032); TANC=(.36,.25,.12)
def bigtache(h,col=(.075,.030,.012)):
    """a huge handlebar moustache; h.tips: where it burns"""
    mc=h.sk_mouth; r=random.Random(2); L=[]
    for i in range(760):
        sd=r.choice((-1,1)); x0=r.uniform(.0,.034); a=r.gauss(0,.0036); b=r.gauss(0,.003); q=[]
        for u in np.linspace(0,1,9): x=x0+(.092-x0)*u*1.; w=x/.092; q.append((sd*x,mc.y-.010-.016*math.sin(min(1,w*1.3)*pi)*.7+b*(1-w)+.040*w*w,mc.z+.020-.020*math.sin(w*pi*.75)+.052*max(0,w-.55)**1.4*1.6+a*(1-w**2)))
        L.append((q,False))
    h.weld('tache',curves(L,.0011,mat('TacheBig',col,.6),'tache',1),'Head'); w=1.; h.tips=[V((s*.092,mc.y-.010+.040,mc.z+.020-.020*math.sin(pi*.75)+.052*.45**1.4*1.6)) for s in(-1,1)]
def chief():
    h=fighter('caucasian',.45,'average','skin_middleage_caucasian_male.jpg',None,TANC,(.88,.87,.83),'CHIEF','eyes_blue.png','eyebrows_eyebrow008',{'head/head-square':.7,'chin/chin-prominent-incr':.7,'chin/chin-jaw-drop-incr':.3,'neck/neck-scale-horiz-incr':.4},{},muscle='max'); bigtache(h); return h
def brenda():
    h=fighter('african',.55,'average','skin_middleage_african_female.jpg','hair_ponytail01',BLK,(.60,.02,.015),'ENG 4','eyes_darkbrown.png','eyebrows_eyebrow004',{'head/head-oval':.3},{'eye-left-slit':.5,'eye-right-slit':.5,'eye-left-closure':.18,'eye-right-closure':.18,'mouth-corner-puller':-.25},fem=True); return h
def kevin():
    h=fighter('caucasian',0.,'min','skin_young_caucasian_male.jpg','hair_short04',BLK,(.95,.62,.02),'KEVIN','eyes_green.png' if False else 'eyes_blue.png','eyebrows_eyebrow006',{'head/head-rectangular':.5,'nose/nose-scale-depth-incr':.5,'neck/neck-scale-vert-incr':.6},{'mouth-corner-puller':.35}); return h
def apron(h,g,m):
    Vx,F,W=h.garments[g]; C=np.array([Vx[f].mean(0) for f in F]); A=np.array([np.cross(Vx[f[1]]-Vx[f[0]],Vx[f[-1]]-Vx[f[0]]) for f in F]); A/=np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-9); B=h.rig.data.bones; s2=B['Spine2'].head_local.z; kn=B['LeftLeg'].head_local.z
    top=np.array([W[f].mean(0).argmax() for f in F]); J=list(h.bones); arm=np.isin(top,[J.index(S+b) for S in('Left','Right') for b in('Arm','ForeArm','Hand')])
    h.layer('apron',g,[i for i in range(len(F)) if not arm[i] and A[i,1]<-.10 and B['Hips'].head_local.z-.11<C[i,2]<s2+.09 and abs(C[i,0])<(.12 if C[i,2]>s2-.08 else .22)],.007,m,.003)
def baker():
    import cyclops
    h=U.man('caucasian',.4,'max','skin_middleage_caucasian_male.jpg',None,CS1,(.82,.80,.76),'eyes_brown.png','eyebrows_eyebrow011',{'head/head-round':.8,'stomach/stomach-pregnant-incr':.9,'cheek/l-cheek-volume-incr':.8,'cheek/r-cheek-volume-incr':.8},{'mouth-corner-puller':.2}); apron(h,CS1,fabric('ApronP',(.80,.22,.34),.9,500,.2))
    sk=h.sk; z=sk['top']-.060; R=Q.band_radius(sk,z,.014,.010); w=fabric('Toque',(.90,.89,.86),.9,500,.2); P=[]; n=72; prof=((1.,-.004),(1.02,.05),(1.03,.085),(1.30,.13),(1.46,.19),(1.36,.245),(.9,.268),(.3,.272),(.01,.272))
    for i,(r,dz) in enumerate(prof):
        for j in range(n): a=2*pi*j/n; q=R(a)*r*(1+(.035*math.cos(a*12) if i>2 else 0)); P.append((q*math.cos(a),sk['y']+q*math.sin(a)*(1 if r<1.05 else .95),z+dz+(.012*math.sin(a*3+1) if i>4 else 0)))
    h.rigid('Head',[mesh('toque',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)],w)],'toque'); CU.tan(V((.80,.72,.66)) if False else (.80,.72,.66)); return h
def iceman():
    h=U.man('african',.5,'average','skin_middleage_african_male.jpg','hair_short02',CS3,(.10,.42,.72),'eyes_darkbrown.png','eyebrows_eyebrow008',{'head/head-oval':.4},{'mouth-corner-puller':-.1}); return h
import bombman as BM, eel as EE
MAKE=dict(m=BM.man,t=NA.todd,e=EE.eel,c=chief,b=brenda,r=kevin,k=baker,i=iceman,o=U.office,n=NA.nana)
# ------------------------------------------------------------ nozzles: held at the origin, they shoot along +Z, up is +Y
TIP=V((0,.055,.47))
def nozzle(fire):
    c=mat('NzR',(.70,.014,.010),.2,Coat_Weight=1.) if fire else mat('NzB',(.012,.11,.65),.2,Coat_Weight=1.); k=mat('NzK',(.016,.016,.018),.5); b=mat('NzBr',(.80,.50,.16),.22,1.) if not fire else mat('NzS',(.16,.15,.15),.35,1.); y=.055; L=[prim('box',V((0,-.022,-.006)),(.034,.125,.044),k,(.12,0,0),.010)]
    A=lambda pr,m:lathe(pr,m,32,'nz'); o=A([(.001,-.13),(.024,-.13),(.024,-.10),(.040,-.09),(.044,-.03),(.044,.16),(.036,.19)],c); p=A([(.030,.18),(.030,.29),(.034,.30),(.036,.36),(.056,.46),(.050,.465),(.030,.38),(.001,.37)],b); q=A([(.047,.02),(.049,.03),(.049,.05),(.047,.06)],b)
    for x in(o,p,q): x.location=(0,y,0); L.append(x)
    if fire: L+=[prim('cyl',V((0,y-.052,.34)),(.012,.012,.25),k,bevel=0,seg=10)]
    else: L+=[prim('box',V((0,y+.062,.08)),(.016,.05,.10),b,(-.5,0,0),.005)]
    from goods import grp
    t=text('FIRE' if fire else 'WATER',(0,0,0),.050 if fire else .040,mat('NzT',(.95,.93,.86),.5),(0,0,0),.0005)
    for s in(-1,1):
        u=t if s<0 else t.copy(); 
        if s>0: link(u)
        u.matrix_world=Matrix.Translation((s*.0455,y-.004,.065))@Matrix((((0,0,s,0),(0,1,0,0),(-s,0,0,0),(0,0,0,1)))).to_4x4(); L.append(u)
    bpy.context.view_layer.update(); e=grp(L,'nozzle'); e.rotation_mode='QUATERNION'; return e
class Hose:
    """from the tank to the nozzle; a mesh whose points are set for every picture"""
    def __init__(s,fire,n=26,k=10,r=.013):
        s.n,s.k,s.r=n,k,r; m=mat('Hose%d'%fire,(.10,.010,.008) if fire else (.012,.03,.12),.45); s.o=mesh('runner_hose',[(0,0,0)]*(n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)],m)
    def set(s,a,da,b,db):
        L=(b-a).length; q=.55*L+.18; c1,c2=a+da*q,b+db*q*.8; P=[]
        for i in range(s.n): u=i/(s.n-1); p=a*(1-u)**3+c1*3*u*(1-u)**2+c2*3*u*u*(1-u)+b*u**3; P.append(p)
        ref=V((0,0,1)); O=[]
        for i,p in enumerate(P):
            d=(P[min(i+1,s.n-1)]-P[max(i-1,0)]).normalized(); x=d.cross(ref); x=x.normalized() if x.length>1e-3 else V((1,0,0)); y=x.cross(d); O+=[c for j in range(s.k) for c in p+s.r*(x*math.cos(2*pi*j/s.k)+y*math.sin(2*pi*j/s.k))]
        s.o.data.vertices.foreach_set('co',np.array(O,np.float32)); s.o.data.update()
def arms(d):
    """what the two hands do. d['fire'], d['water']: dict(aim=point or fn(t), up=keys 0 (hanging) .. 1 (raised and aiming)). Right hand fire, left hand water"""
    from motion import curve, smooth
    ev=lambda v,t:v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
    own=d.get('hands')
    def hold(t,a,S):
        q=d['fire' if S=='Right' else 'water']; W=a.world(t); R=W.to_3x3(); f=R@V((0,-1,0)); r=R@V((-1,0,0))*(1 if S=='Right' else -1); c=V((*W.translation[:2],W.translation.z+a.ground)); w=ev(q.get('up',0.),t); s=getattr(a.p,'TALL',1.); sh=c+r*.20+V((0,0,1.40*s)); lo=c+r*.36+f*.20+V((0,0,.96*s+.012*math.sin(t*2.1+a.at.x*3))); dl=(f*.75+V((0,0,-.42))+r*.10).normalized(); aim=V(ev(q.get('aim',c+f*4+V((0,0,1.3))),t)); da=(aim-sh).normalized(); hi=sh+da*.50+r*.05+V((0,0,-.07)); k=q.get('kick'); u=smooth(min(1,max(0,w)))
        if k:
            for t0,t1 in k:
                if t0<=t<=t1: hi+=V((math.sin(t*61),math.sin(t*53+1),math.sin(t*71+2)))*.007-da*.02
        g=lo.lerp(hi,u)+f*.10*math.sin(pi*u); D=dl.lerp((aim-g).normalized(),u).normalized(); return g,D,r
    def hands(t,a):
        o={}
        for S in('Right','Left'):
            if S in d.get('free',()): continue
            g,D,r=hold(t,a,S); pn=(-r-D*(-r).dot(D)).normalized(); o[S]=dict(at=g-D*.083-pn*.030,dir=D,palm=pn,grip=68,pole=(r*.55+V((0,0,-.8))-D*.35).normalized())
        if own: o.update(own(t,a))
        return o
    def matrix(t,a,S): g,D,r=hold(t,a,S); M=D.to_track_quat('Z','Y').to_matrix().to_4x4(); M.translation=g; return M
    return hands,matrix
