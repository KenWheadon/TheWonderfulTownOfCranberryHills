"""CRIME OF FASHION: the badly dressed, the Fashion Police and their car, the gold boots, the coats, the papers.
MAKE[letter](d): a socks-and-sandals man, t striped woman, o man in a barrel, w the worst dressed man, k Captain, j Officer. d['boots'] puts the gold boots on Shrimp (stand anyone in boots at z+PF)."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, food as FD, noir as N, people as Q, folk as FO, crowd as CR, troupe as TR, shrimp as S, setpieces as SP, mel as ME, opinion as O, uniform as U, veh as VH, noise as NO, character as C
from base import box, boxes, mesh, tube, lathe
from people import mat, prim, link, cloth, fabric, attr
from setpieces import text
from motion import smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; WK=.125; PF=.07
M_=O.M_; group=O.group; Tr=Matrix.Translation; R_=NO.R_; CS=NO.CS
# ------------------------------------------------------------------ cloth and glitter
def glitter(name,col,scale=150,rough=.22,vec='rest'):
    """sequins: small discs, each tipped its own way"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,rough,1.); t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; a=attr(t).outputs['Vector'] if vec=='rest' else n.new('ShaderNodeTexCoord').outputs['Object']
    v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=scale; v.inputs['Randomness'].default_value=.45; L.new(a,v.inputs['Vector'])
    s=n.new('ShaderNodeVectorMath'); s.operation='SUBTRACT'; s.inputs[1].default_value=(.5,.5,.5); L.new(v.outputs['Color'],s.inputs[0]); k=n.new('ShaderNodeVectorMath'); k.operation='SCALE'; k.inputs['Scale'].default_value=.85; L.new(s.outputs[0],k.inputs[0]); g=n.new('ShaderNodeNewGeometry'); ad=n.new('ShaderNodeVectorMath'); L.new(g.outputs['Normal'],ad.inputs[0]); L.new(k.outputs[0],ad.inputs[1]); nn=n.new('ShaderNodeVectorMath'); nn.operation='NORMALIZE'; L.new(ad.outputs[0],nn.inputs[0]); L.new(nn.outputs[0],p.inputs['Normal'])
    sp=n.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0]); r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=.45; r.inputs[4].default_value=1.25; L.new(sp.outputs[0],r.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*col,1); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],p.inputs['Base Color']); p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=.22; return m
GOLD,PINK=(1.,.62,.12),(1.,.06,.38)
def person(eth,old,weight,skin,hair,garment,col,eyes='eyes_brown.png',brow='eyebrows_eyebrow003',extra={},b_={},shoe=None,fem=False,muscle='average',hide=None,keep=None):
    sh=FO.fem(eth,old) if fem else Q.shape(eth,old,muscle,weight,.35); dr=[]
    if garment: dr.append((garment,col if callable(col) else cloth(col,normal=1.2),keep))
    if shoe: dr.append((shoe[0],cloth(shoe[1],rough=.4),None))
    h=FO.Folk(dict(CR.base,shape={**sh,**extra},skin=skin,eye_colour=eyes,eyebrows=brow,base=b_,**({'hair':hair} if hair else {}),**({'hide':hide} if hide else {}),dress=dr)); CR.finish(h); TR.slim(h); h.TALL=1.; h.gn=garment; return h
def dip(h,col,z,stripe=None):
    """the feet up to z are socks"""
    m=h.parts['body'].data.materials[0]; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; old=p.inputs['Base Color'].links[0].from_socket
    if 'rest' not in h.parts['body'].data.attributes: FO.attrs(h.parts['body'])
    a=attr(t); q=n.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); last=old
    for zz,c in((z,col),):
        g=n.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=h.ground+zz; L.new(q.outputs[2],g.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); L.new(last,x.inputs[6]); x.inputs[7].default_value=(*c,1); last=x.outputs[2]
    if stripe:      # rings down the leg and along the foot
        def nd(op,x,y):
            m=n.new('ShaderNodeMath'); m.operation=op; L.new(x,m.inputs[0])
            if isinstance(y,float): m.inputs[1].default_value=y
            else: L.new(y,m.inputs[1])
            return m.outputs[0]
        ring=nd('LESS_THAN',nd('MODULO',nd('ADD',nd('ADD',q.outputs[1],q.outputs[2]),10.),.040),.020); on=nd('MULTIPLY',ring,nd('LESS_THAN',q.outputs[2],float(h.ground+z))); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(on,x.inputs[0]); L.new(last,x.inputs[6]); x.inputs[7].default_value=(*stripe,1); last=x.outputs[2]
    L.new(last,p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value=.02
def sandals(h,col=(.16,.075,.03)):
    b=h.rig.data.bones; g=h.ground; m=M_('SandalStrap',col,.55); so=M_('SandalSole',(.05,.035,.025),.8); B=C.to_blender(h.P)[:13380]
    for S_ in('Left','Right'):
        sx=1 if S_=='Left' else -1; F=B[(B[:,0]*sx>0)&(B[:,2]<g+.07)]; y0,y1=F[:,1].min(),F[:,1].max(); L=[]; P=[]; rows=16
        def ext(y,z=.06): q=F[(np.abs(F[:,1]-y)<.018)&(F[:,2]<g+z)]; return q[:,0].min(),q[:,0].max()
        for z in(-.022,.004):
            l=[];r=[]
            for i in range(rows): y=y0-.008+(y1-y0+.016)*i/(rows-1); a,c=ext(min(max(y,y0+.012),y1-.012)); k=.007*(1-abs(2*i/(rows-1)-1)**6)-.012*(abs(2*i/(rows-1)-1)**8); l.append((a-k,y,g+z)); r.append((c+k,y,g+z))
            P+=l+r[::-1]
        n=2*rows; L.append(mesh('sole',P,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n,2*n)),tuple(range(n))[::-1]],so,False))
        for u,w in((.24,.030),(.52,.034)):
            y=y0+(y1-y0)*u; q=B[(B[:,0]*sx>0)&(np.abs(B[:,1]-y)<.012)&(B[:,2]<g+.14)]; a,c=q[:,0].min(),q[:,0].max(); zt=q[:,2].max(); cx=(a+c)/2; rw=(c-a)/2+.004; V_=[]
            for i in range(15): t=pi*i/14; V_+=[(cx-rw*cos(t),y+s_*w/2,g+.0+(zt-g+.005)*max(0,sin(t))**.75) for s_ in(-1,1)]
            o=mesh('strap',V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(14)],m); o.modifiers.new('s','SOLIDIFY').thickness=.004; L.append(o); L.append(prim('box',V((c+.001 if sx>0 else a-.001,y,g+.028)),(.006,.022,.020),M_('Buckle',(.75,.6,.3),.3,1.),bevel=.002))
        h.rigid(S_+'Foot',L,'sandal'+S_)
# ------------------------------------------------------------------ the badly dressed
def sockman():      # his trousers stop short, so that nobody can miss the striped socks in his sandals
    h=person('caucasian',.45,'average','skin_middleage_caucasian_male.jpg','hair_short02',CS(5),(.45,.50,.36),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-oval':.5,'nose/nose-scale-depth-incr':.3},{'eyebrows-left-inner-up':.9,'eyebrows-right-inner-up':.9,'mouth-corner-puller':-.3},keep=lambda p,_:p[:,2]>.27); dip(h,(.86,.86,.84),.40,(.62,.03,.03)); sandals(h); CR.specs(h,mat('SpecK',(.012,.010,.010),.25)); return h
def weepy(d):
    h=sockman()
    if d.get('cry'):
        e=h.eye; f=h.eyef; redden(h,[((x,f,e.z-.01),.034,.5*d['cry']) for x in(-e.x,e.x)]+[((0,f-.03,e.z-.045),.030,.95*d['cry'])])
    return h
def loudstripes(t,v,q):
    n,L=t.nodes,t.links; w=n.new('ShaderNodeMath'); w.operation='PINGPONG'; w.inputs[1].default_value=.034; L.new(q.outputs[2],w.inputs[0]); g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.017; L.new(w.outputs[0],g.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); x.inputs[6].default_value=(.95,.42,.02,1); x.inputs[7].default_value=(.16,.03,.42,1); return x.outputs[2]
def stripewoman(): return person('african',.35,'average','skin_middleage_african_female.jpg','hair_ponytail01',CS(3),NO.zoned(loudstripes,(.02,.40,.36)),'eyes_brown.png','eyebrows_eyebrow004',{'head/head-round':.3},{'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6},shoe=('shoes_shoes05',(.8,.75,.1)),fem=True)
BZ0,BZ1,BR=.775,1.035,.102     # the tiny barrel: bottom, top (above the floor), inside radius
def squeeze(s):
    """the middle of him goes through a hole half his size; what does not fit comes out above and below"""
    B=C.to_blender(s.P).astype(float); g=B[:13380,2].min(); z=B[:,2]-g; ax=np.abs(B[:,0]); m=1-np.clip((ax-.25)/.06,0,1); tor=(np.arange(len(B))<13380)&(ax<.26); cy=.5*(B[tor&(np.abs(z-.95)<.05),1].min()+B[tor&(np.abs(z-.95)<.05),1].max()); zs=np.linspace(.40,1.50,56); X=[];Y=[]
    for q in zs: k=tor&(np.abs(z-q)<.02); X.append(ax[k].max()); Y.append(np.abs(B[k,1]-cy).max())
    rx,ry=np.interp(z,zs,X),np.interp(z,zs,Y); st=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); inn=st(BZ0-.035,BZ0+.02,z)*(1-st(BZ1-.02,BZ1+.035,z))
    up=np.exp(-((z-BZ1-.10)/.095)**2); dn=np.exp(-((z-BZ0+.085)/.070)**2); fx=(1-inn)*(1+.60*up+.36*dn)+inn*np.minimum(1,BR/rx); fy=(1-inn)*(1+.90*up+.50*dn)+inn*np.minimum(1,BR/ry)
    B[:,0]*=1+(fx-1)*m; B[:,1]=cy+(B[:,1]-cy)*(1+(fy-1)*m); r=np.hypot(B[:,0],B[:,1]-cy); B[:,2]-=m*.075*np.exp(-((z-BZ1-.05)/.05)**2)*np.clip((r-BR)/.10,0,1); B[:,2]+=m*.030*np.exp(-((z-BZ0+.04)/.04)**2)*np.clip((r-BR)/.10,0,1); s.bcy=cy; return FO.b2mh(B)
def redden(h,spots,col=(.75,.10,.07)):
    """flushed skin: [(rest point, radius, strength)]"""
    m=h.parts['body'].data.materials[0]; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; last=p.inputs['Base Color'].links[0].from_socket
    if 'rest' not in h.parts['body'].data.attributes: FO.attrs(h.parts['body'])
    a=attr(t)
    for c,r,k in spots:
        d=n.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=c; L.new(a.outputs['Vector'],d.inputs[0]); q=n.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=r; q.inputs[2].default_value=r*.25; q.inputs[4].default_value=k; L.new(d.outputs['Value'],q.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; L.new(q.outputs[0],x.inputs[0]); L.new(last,x.inputs[6]); x.inputs[7].default_value=(1.,col[1]*3.6,col[2]*4.2,1); last=x.outputs[2]
    L.new(last,p.inputs['Base Color'])
def barrelman():
    """a man of normal size in a barrel for a very small amount of pickles"""
    hd=lambda s:(lambda B:(B[:,2]>BZ0+.03)&(B[:,2]<BZ1-.03)&(np.abs(B[:,0])<.24))(C.to_blender(s.P)-[0,0,s.ground])
    FO_=FO.Folk; 
    class Sq(FO_):
        def __init__(s,cfg): super().__init__({**cfg,'sculpt':squeeze})
    FO.Folk=Sq
    try: h=person('caucasian',.75,'max','skin_old_caucasian_male.jpg','hair_short01',None,None,'eyes_grey.png','eyebrows_eyebrow008',{'head/head-oval':.5,'stomach/stomach-pregnant-incr':.5},{'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7},hide=hd)
    finally: FO.Folk=FO_
    FO.grey_hair(h,(.14,.135,.13),(.70,.69,.66),.7)
    g=h.ground; cy=h.bcy; w=FD.noisy('BarrelW',[(.3,(.20,.085,.03)),(.7,(.40,.19,.07))],7,.6,.4); st=M_('Hoop',(.18,.17,.16),.45,.9); z0,z1=g+BZ0,g+BZ1; n=12; P=[];F=[]; k=10; rr=lambda u:BR+.010+.026*sin(pi*u)
    for i in range(n):
        for e in(.03,.97):
            for j in range(k+1): u=j/k; r=rr(u); a=2*pi*(i+e)/n; P.append((r*cos(a),cy+r*sin(a),z0+(z1-z0)*u+(.006*((i*7)%3-1) if j in(0,k) else 0)))
        q=i*2*(k+1); F+=[(q+j,q+k+1+j,q+k+2+j,q+j+1) for j in range(k)]
    o=mesh('barrel',P,F,w,False); o.modifiers.new('s','SOLIDIFY').thickness=.012; FD.own(o.data); L=[o]
    for u in(.12,.34,.66,.88): r=rr(u)+.004; L.append(Q.ring(V((0,cy,z0+(z1-z0)*u)),lambda a,r=r:r,.018,st))
    h.rigid('Hips',L,'barrel'); e=h.eye; f=h.eyef
    redden(h,[((0,f-.01,e.z-.04),.17,.55),((0,cy,g+BZ1+.05),.30,.55)]); return h
def worst():
    """Hawaiian shirt, tie, propeller cap, bum bag, striped socks, sandals"""
    h=person('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS(5),NO.zoned(NO.hawaii,(.30,.36,.10),.98),'eyes_brown.png','eyebrows_eyebrow008',{'head/head-round':.6,'stomach/stomach-pregnant-incr':.9,'cheek/l-cheek-volume-incr':.6,'cheek/r-cheek-volume-incr':.6},{'mouth-corner-puller':.35}); dip(h,(.85,.80,.05),.30,(.03,.45,.12)); sandals(h); CR.specs(h,mat('SpecR',(.85,.03,.03),.25),.026,.0032)
    b=h.rig.data.bones; T=h.garments[CS(5)][0]; g=h.ground
    def front(x,z,w=.03): q=T[(np.abs(T[:,2]-z)<.03)&(np.abs(T[:,0]-x)<w)]; return float(q[:,1].min()) if len(q) else -.13
    # a tie, wide and brown with yellow dots, over the shirt
    zt=b['Neck'].head_local.z-.035; m=M_('TieB',(.30,.11,.03),.6); y_=M_('TieDot',(.95,.75,.05),.5); P=[];nn=16
    for i in range(nn): u=i/(nn-1); z=zt-.40*u; w=(.026+.034*u) if u<.93 else .060*(1-u)/.07+.002; y=front(0,z)-.016; P+=[(-w,y+.003,z),(0,y-.003,z),(w,y+.003,z)]
    o=mesh('tie',P,[(3*i+j,3*i+j+1,3*i+4+j,3*i+3+j) for i in range(nn-1) for j in(0,1)],m); L=[o,prim('box',V((0,front(0,zt)-.022,zt+.012)),(.044,.026,.036),m,(.2,0,0),.008)]
    for i in range(6): z=zt-.055-.055*i; L.append(prim('sph',V((((-1)**i)*.014,front(0,z)-.020,z)),(.019,.005,.019),y_,bevel=0,seg=12))
    h.rigid('Spine2',L,'tie')
    hz=g+1.0; q=T[np.abs(T[:,2]-hz)<.03]; y=float(q[:,1].min()); bg=M_('BumBag',(.95,.12,.50),.35,Coat_Weight=.4); h.rigid('Hips',[prim('sph',V((.02,y-.035,hz-.02)),(.24,.11,.13),bg,bevel=0,seg=28),prim('box',V((.02,y-.090,hz+.005)),(.15,.006,.007),M_('Zip',(.7,.7,.7),.3,1.),bevel=.001),Q.ring(V((0,(q[:,1].min()+q[:,1].max())/2,hz+.005)),lambda a:float(np.hypot(cos(a)*(np.abs(q[:,0]).clip(0,.24).max()+.012),sin(a)*((q[:,1].max()-q[:,1].min())/2+.012))),.035,M_('BumStrap',(.03,.03,.10),.7))],'bag')
    sk=h.sk; z=sk['top']-.060; R=Q.band_radius(sk,z,.014,.012); P=[];n,k=48,10; F=[]
    for i in range(k+1):
        u=i/k*pi/2
        for j in range(n): a=2*pi*j/n; r=R(a)*cos(u)**.8; P.append((r*cos(a),sk['y']+r*sin(a),z+.085*sin(u)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; cs=[M_('Bean%d'%i,c,.7) for i,c in enumerate(((.80,.03,.03),(.95,.72,.03),(.03,.22,.70),(.04,.50,.12)))]; o=mesh('beanie',P,F,cs[0]); [o.data.materials.append(x) for x in cs[1:]]; o.data.polygons.foreach_set('material_index',[(f%n)//6%4 for f in range(len(F))]); top=z+.085
    L=[o,tube([(0,sk['y'],top-.01),(0,sk['y'],top+.045)],.004,cs[1],8)]+[prim('box',V((s*.045,sk['y'],top+.045)),(.085,.030,.003),cs[0 if s>0 else 2],(s*.35,0,0),.001) for s in(-1,1)]+[prim('sph',V((0,sk['y'],top+.047)),(.016,.016,.016),cs[1],bevel=0)]; h.rigid('Head',L,'beanie'); return h
# ------------------------------------------------------------------ the boots
def bootmesh(x0,ya,yt,g,za,zk,m,sm):
    """a knee boot on a platform. -> (shaft objects, foot objects). Floor is g-PF"""
    n=26
    def loft(R,name):
        P=[(cx+rx*cos(2*pi*j/n),cy+ry*sin(2*pi*j/n),z) for cx,cy,z,rx,ry in R for j in range(n)]; return mesh(name,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(n)],m)
    H=zk-za; sh=loft([(x0,ya+.004,za-.03,.064,.074),(x0,ya+.006,za+.02,.062,.070),(x0,ya+.008,za+.25*H,.072,.082),(x0,ya+.008,za+.6*H,.088,.098),(x0,ya+.004,zk,.098,.106),(x0,ya+.004,zk+.012,.103,.111),(x0,ya+.004,zk+.008,.095,.103),(x0,ya+.004,zk-.10,.085,.094)],'shaft')
    yh=ya+.070; yf=yt-.095; P=[];k=20
    for i in range(k+1):
        u=i/k; y=yh+(yf-yh)*u; w=.046+.010*sin(pi*min(1,u*1.1))+.004*u; w*=min(1,((1-u)*5)**.5)*min(1,(u*8+.15)**.5); h_=(.135 if u<.35 else .135-.085*smooth((u-.35)/.45)); h_*=min(1,((1-u)*6+.12)**.5)
        for j in range(n): a=2*pi*j/n; c,s=cos(a),sin(a); P.append((x0+w*math.copysign(abs(c)**.8,c),y,g+max(0,h_*.5*(1+math.copysign(abs(s)**.75,s)))))
    ft=mesh('vamp',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]+[tuple(range(n)),tuple(k*n+j for j in range(n))[::-1]],m)
    def slab(y0,y1,z0,z1,w0,w1,rd): 
        P=[(x0+math.copysign(abs(cos(a))**.6,cos(a))*w,(y0+y1)/2+math.copysign(abs(sin(a))**.6,sin(a))*abs(y1-y0)/2,z) for z,w in((z0,w0),(z1,w1)) for a in np.linspace(0,2*pi,33)[:-1]]; return mesh('slab',P,[(j,(j+1)%32,32+(j+1)%32,32+j) for j in range(32)]+[tuple(range(32,64)),tuple(range(32))[::-1]],sm,False)
    return [sh],[ft,slab(yf-.004,ya-.050,g-PF,g+.006,.056,.058,0),slab(ya-.012,yh+.006,g-PF,g+.012,.048,.044,0)]
def boots(h,col=GOLD):
    b=h.rig.data.bones; g=h.ground; m=glitter('Boot%.2f'%sum(col),col,170,.18); sm=M_('BootSole%.2f'%sum(col),tuple(min(1,c*.9+.05) for c in col),.12,1.)
    for S_ in('Left','Right'):
        a=b[S_+'Foot'].head_local; t=b[S_+'ToeBase'].head_local; k=b[S_+'Leg'].head_local; sh,ft=bootmesh(a.x,a.y,t.y,g,a.z,k.z-.06,m,sm); h.rigid(S_+'Leg',sh,'shaft'+S_); h.rigid(S_+'Foot',ft,'boot'+S_)
    for n_ in list(h.parts):
        if n_.startswith('shoes'): bpy.data.objects.remove(h.parts.pop(n_))
    h.PF=PF
def emptyboots(at,yaw,col=GOLD,gap=.13):
    """what is left"""
    m=glitter('Boot%.2f'%sum(col),col,170,.18,'obj'); sm=M_('BootSole%.2f'%sum(col),tuple(min(1,c*.9+.05) for c in col),.12,1.); L=[]
    for s in(-1,1): a,b=bootmesh(0,0,-.135,PF,PF+.075,PF+.42,m,sm); g=group(a+b,'eboot'); g.matrix_world=Tr(at)@R_(math.radians(yaw),'Z')@Tr((s*gap,0,0))@R_(s*.10,'Z'); L.append(g)
    return L
# ------------------------------------------------------------------ the Fashion Police
def boa(h,col,seed=2,n=5200):
    b=h.rig.data.bones; T=h.garments[h.gn][0]; nk=b['Neck'].head_local; r=np.random.default_rng(seed); L=[]
    def front(x,z): q=T[(np.abs(T[:,2]-z)<.03)&(np.abs(T[:,0]-x)<.035)]; return float(q[:,1].min()) if len(q) else -.12
    path=[V((-.115,front(-.11,nk.z-.42)-.05,nk.z-.42)),V((-.125,front(-.12,nk.z-.22)-.05,nk.z-.22)),V((-.125,nk.y-.085,nk.z-.02)),V((-.105,nk.y+.05,nk.z+.045)),V((0,nk.y+.115,nk.z+.055)),V((.105,nk.y+.05,nk.z+.045)),V((.125,nk.y-.085,nk.z-.02)),V((.125,front(.12,nk.z-.22)-.05,nk.z-.22)),V((.115,front(.11,nk.z-.50)-.05,nk.z-.50))]
    P=np.array([tuple(p) for p in G.rail(path,120)]); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); V_=[];F=[]
    for i in range(n):
        j=r.integers(0,len(P)); d=r.normal(size=3); d-=D[j]*d.dot(D[j]); d/=np.linalg.norm(d); d=d+D[j]*r.normal()*.35; l=r.uniform(.035,.068); s=np.cross(d,r.normal(size=3)); s/=np.linalg.norm(s); p=P[j]; k=len(V_); w=r.uniform(.0022,.0040); dr=np.array([0,0,-1.])
        V_+=[p-s*w*.4,p+s*w*.4,p+d*l*.6-s*w,p+d*l*.6+s*w,p+d*l+dr*l*.25]; F+=[(k,k+1,k+3,k+2),(k+2,k+3,k+4)]
    h.rigid('Spine2',[mesh('boa',V_,F,M_('Feather%.2f'%sum(col),col,.7,Sheen_Weight=.5),False)],'boa')
def pads(h,col,w=.24):
    """shoulder pads with their own postcode"""
    b=h.rig.data.bones; m=glitter('Pad%.2f'%sum(col),col,130,.2); fr=M_('Fringe%.2f'%sum(col),col,.3,1.); T=h.garments[h.gn][0]
    for S_,s in(('Left',1),('Right',-1)):
        a=b[S_+'Arm'].head_local; x=a.x+s*.035; q=T[np.abs(T[:,0]-a.x)<.03]; zt=float(q[:,2].max()); L=[prim('sph',V((x,a.y,zt+.022)),(w,.21,.095),m,(0,-s*.20,0),0,32),prim('box',V((x,a.y,zt+.018)),(w*1.02,.215,.018),fr,(0,-s*.20,0),.006)]
        r=random.Random(3); cu=[]
        for i in range(46): t=-pi/2+pi*i/45; px=x+s*(w*.47*cos(t)); py=a.y+.105*sin(t); zz=zt+.022+.20*(w*.47*cos(t)); cu.append(([(px,py,zz),(px+s*.012,py,zz-.03),(px+s*.012+r.uniform(-.004,.004),py,zz-.10)],False))
        o=link(bpy.data.objects.new('fringe',SP.curves(cu,.0036,fr,'fringe',1))); L.append(o); h.rigid(S_+'Shoulder',L,'pad'+S_)
def lenses(h,r=.027,col=(.02,.01,.02)):
    c,y=h.eye,h.eyef-.014; m=mat('Lens%.2f'%sum(col),col,.06,0,Coat_Weight=1.); h.rigid('Head',[prim('cyl',V((s*c.x,y,c.z-.005)),(2*r+.004,2*r-.002,.003),m,(pi/2,0,0),0,32) for s in(-1,1)],'lens'); CR.specs(h,mat('SpecGold',(1.,.68,.22),.2,1.),r,.0028)
def tag(h,s,size=.030):
    """name strip: black, gold letters"""
    U.dress(h,h.gn,s,(1.,.80,.30),size=size,belt=True,radio=True)
def captain():
    h=person('african',.45,'average','skin_middleage_african_female.jpg','hair_toigo_blunt_bob',CS(3),lambda s,n,m:glitter('CapSuit',GOLD),'eyes_brown.png','eyebrows_eyebrow004',{'head/head-oval':.6,'cheek/l-cheek-bones-incr':.8,'cheek/r-cheek-bones-incr':.8},{'eye-left-slit':.35,'eye-right-slit':.35,'eyebrows-left-extern-up':.6,'eyebrows-right-extern-up':.6},shoe=('shoes_shoes01',(.5,.3,.05)),fem=True)
    FO.grey_hair(h,(.42,.42,.44),(.95,.95,.98),.5); U.cap(h,(.02,.018,.022),(.85,.55,.10)); tag(h,'FASHION POLICE',.020); pads(h,GOLD,.27); boots(h); return h
def officer():
    h=person('caucasian',.35,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS(3),lambda s,n,m:glitter('OffSuit',PINK),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-round':.5,'stomach/stomach-pregnant-incr':.6,'cheek/l-cheek-volume-incr':.5,'cheek/r-cheek-volume-incr':.5},{},shoe=('shoes_shoes01',(.4,.02,.15)))
    U.cap(h,(.90,.04,.34),(.95,.95,.95)); tag(h,'FASHION POLICE',.020); boa(h,(.98,.80,.88)); boots(h,PINK); return h
def shrimp(d):
    h=S.shrimp()
    if d.get('boots'): boots(h)
    return h
NO.MAKE.update(s=shrimp,a=weepy,t=lambda d:stripewoman(),o=lambda d:barrelman(),w=lambda d:worst(),k=lambda d:captain(),j=lambda d:officer())
# ------------------------------------------------------------------ the car
def car(fr,at,yaw,lamps=1):
    glitter('CopBlack',PINK,60,.25,'obj'); VH.paint('CopWhite',(.95,.93,.90),.18); M_('VBlack',(.85,.60,.18),.2,1.)
    c=NO.cruiser(); c.root.matrix_world=Tr((*at,0))@R_(math.radians(yaw),'Z'); ink=mat('PoliceInk',(.02,.015,.02),.4)
    for o in c.objs():
        if o.type=='FONT': o.data.body='FASHION\nPOLICE'; o.data.size=.235; o.data.space_line=.82; o.data.materials.clear(); o.data.materials.append(ink)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.27,segments=26,ring_count=15); b=bpy.context.object; b.data.shade_flat(); b.data.materials.append(mat('Mirror',(.92,.92,.95),.05,1.)); b.parent=c.root; b.location=(0,.26,1.92); m=b.modifiers.new('b','BEVEL'); m.width=.004; tube([(0,.26,1.5),(0,.26,1.70)],.03,VH.chrome(),12,parent=c.root)
    r=random.Random(4); W=c.root.matrix_world
    for i in range(16):      # what the mirror ball throws about
        a=r.uniform(0,6.28); p=W@V((0,.26,1.95)); q=p+V((3*cos(a),3*sin(a),r.uniform(-1.6,-.4))); N.spot(p+(q-p).normalized()*.33,q,60,3.5,((1,.45,.75),(1,.9,.6),(.6,.8,1.))[i%3],.01,.2)
    VH.flash(c,fr)
    if lamps:
        for s in(-1,1): N.spot(W@V((s*.63,-2.42,.62)),W@V((s*.8,-8,.35)),240,44,(1,.9,.72),.05,.6)
    return c
# ------------------------------------------------------------------ things
def scissors(op=.30):
    """two feet of gold, along +Z"""
    m=M_('ScGold',(1.,.66,.18),.14,1.); L=[]
    for s in(-1,1):
        P=[(-.030,0,0),(.030,0,0),(.026,0,.25),(.0,0,.56),(-.006,0,.56),(-.010,0,.25)]; q=mesh('blade',[(s*x,s*.006+y,z) for y in(-.004,.004) for x,_,z in P],[(0,1,2,5),(5,2,3,4),(6,11,8,7),(11,10,9,8)]+[(i,6+i,6+(i+1)%6,(i+1)%6) for i in range(6)],m,False)
        h=tube([(0,s*.006,0),(-s*.020,s*.004,-.10),(-s*.050,0,-.20)],[.016,.013,.013],m,12); r=tube([(-s*.092+.062*cos(a),0,-.275+.085*sin(a)) for a in np.linspace(0,2*pi,41)],.0135,m,12)
        for o in(q,h,r): o.data.transform(R_(s*op/2,'Y')); L.append(o)
    L.append(prim('cyl',V((0,0,0)),(.032,.032,.034),M_('ScPin',(.9,.9,.92),.15,1.),(pi/2,0,0),.003)); return group(L,'scissors')
def trench(): return M_('TrenchLoose',(.40,.27,.145),.85) if 0 else (bpy.data.materials.get('TrenchL') or FD.noisy('TrenchL',[(.3,(.33,.215,.11)),(.7,(.44,.30,.165))],5,.85,.5,.004,6))
def coat():
    """an empty trench coat hanging from its collar at the origin"""
    m=trench(); dk=M_('TrenchDk',(.25,.155,.075),.75); br=M_('BeltBr',(.75,.55,.25),.3,1.); n,k=64,30; P=[]
    for i in range(k+1):
        u=i/k; rx=.085+.135*smooth(u/.12)-.045*smooth((u-.15)/.25)+.12*smooth((u-.45)/.5); ry=.045+.025*sin(pi*min(1,u*1.4))+.03*u; z=-1.02*u+.0
        for j in range(n): a=2*pi*j/n; f=1+ (.02+.10*u)*sin(a*7+u*2)+.04*u*sin(a*13+1); P.append((rx*f*cos(a),ry*f*sin(a)+.012*sin(u*5),z-.02*sin(a*3)*u))
    o=mesh('coat',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)],m); FD.own(o.data); L=[o]
    for s in(-1,1):
        t=tube([(s*.185,0,-.075),(s*.235,-.01,-.20),(s*.265,-.015,-.36),(s*.275,-.03,-.52),(s*.270,-.035,-.62)],[.060,.066,.060,.058,.062],m,16); FD.own(t.data); L.append(t); L.append(tube([(s*.272,-.032,-.555),(s*.270,-.034,-.585)],.065,dk,16)); c=mesh('lapel',[(s*.015,-.070,-.30),(s*.12,-.055,-.12),(s*.10,-.050,.02),(s*.045,-.055,.03)],[(0,1,2,3)],m,False); c.modifiers.new('s','SOLIDIFY').thickness=.010; FD.own(c.data); L.append(c)
        L+=[prim('cyl',V((s*.05,-.112,-.42-.12*i)),(.022,.022,.007),dk,(pi/2,0,0),.001,16) for i in range(3)]
    P=[(.182*cos(a),.092*sin(a),z) for z in(-.475,-.425) for a in np.linspace(0,2*pi,49)[:-1]]; b=mesh('belt',P,[(j,(j+1)%48,48+(j+1)%48,48+j) for j in range(48)],dk); b.modifiers.new('s','SOLIDIFY').thickness=.007; L+=[b,prim('box',V((0,-.100,-.45)),(.06,.010,.062),br,bevel=.004)]; return group(L,'coat')
def coatpile(at,H=1.15,R=.80,n=46,seed=3):
    r=random.Random(seed); m=trench(); dk=M_('TrenchDk',(.25,.155,.075),.75); br=M_('BeltBr',(.75,.55,.25),.3,1.); at=V(at)
    for i in range(n):
        u=(i/n)**.8; z=H*u; rad=R*(1-u)**.75*r.uniform(.35,1.); a=r.uniform(0,6.28); p=at+V((rad*cos(a),rad*sin(a)*.8,z*.92+.03)); g=20; w,d=r.uniform(.30,.42),r.uniform(.24,.34); ph=[r.uniform(0,6) for _ in range(4)]; P=[]
        for x in range(g+1):
            for y in range(g+1): X,Y=2*x/g-1,2*y/g-1; e=max(abs(X),abs(Y)); P.append((X*w*(1-.12*Y*Y),Y*d*(1-.1*X*X),.035*sin(X*6+ph[0]+Y*2)+.03*sin(Y*8+ph[1]-X*3)+.018*sin(X*15+Y*9+ph[2])-.17*e**2.4))
        o=mesh('lump',P,[(x*(g+1)+y,(x+1)*(g+1)+y,(x+1)*(g+1)+y+1,x*(g+1)+y+1) for x in range(g) for y in range(g)],m); o.modifiers.new('s','SOLIDIFY').thickness=.012; FD.own(o.data); lean=.75*rad/R; o.matrix_world=Tr(p)@R_(a,'Z')@R_(lean,'Y')@R_(r.uniform(0,6),'Z')
        if i%2==0: t=tube([(0,0,.02),(.16,.03,.05),(.31,.05,.0),(.44,.03,-.12)],[.055,.062,.058,.060],m,14); FD.own(t.data); t.matrix_world=Tr(p+V((0,0,.05)))@R_(a+r.uniform(-.7,.7),'Z')@R_(lean*.7,'Y'); q=tube([(.415,.034,-.09),(.435,.031,-.115)],.064,dk,14); q.matrix_world=t.matrix_world
        if i%4==1: q=tube([(.0,0,.05),(.12,.06,.075),(.25,.02,.05),(.36,-.05,-.02)],.013,dk,6); q.scale=(1,2.2,1); q.matrix_world=Tr(p+V((0,0,.04)))@R_(a,'Z')@R_(lean,'Y'); b=prim('box',V((0,0,0)),(.07,.055,.010),br,bevel=.003); b.matrix_world=q.matrix_world@Tr((.30,-.02,.05))
def tape(at,w=1.9,z=(.88,1.25),y=.0):
    m=M_('TapeY',(1.,.50,.0),.5); k=M_('TapeInk',(.01,.01,.01),.6); x,y0=at
    for i,(zz,s,t) in enumerate(((z[0],'FASHION CRIME SCENE  ',.05),(z[1],'DO NOT WEAR  ',-.045))):
        o=box((-w,-.001,-.052),(w,.001,.052),m,'tape'); q=text((s*6)[:74 if i else 72],(0,-.0025,-.001),.078,k,(90,0,0),.0003); M=Tr((x,y0-.012*i,zz))@R_(t,'Y'); o.matrix_world=M; bpy.context.view_layer.update(); q.matrix_world=M@q.matrix_world
    for s in(-1,1): tube([(x+s*w,y0,WK),(x+s*w,y0,1.45)],.028,M_('Post',(.95,.10,.50),.3),12); lathe([(.16,0),(.16,.02),(.03,.05)],M_('Post',(.95,.10,.50),.3),24).location=(x+s*w,y0,WK)
def tapetex():
    def dr(im,d,f):
        k=(16,14,12); d.rectangle((0,0,2572,9),fill=k); d.rectangle((0,151,2572,160),fill=k); x=30
        for t in('FASHION CRIME SCENE','DO NOT WEAR'):
            d.text((x,82),t,font=f(112,'ExtraBold'),fill=k,anchor='lm'); x+=d.textlength(t,font=f(112,'ExtraBold'))+45
            for j in range(3): d.polygon([(x+j*34,130),(x+j*34+18,130),(x+j*34+48,30),(x+j*34+30,30)],fill=k)
            x+=175
        print('tape text ends',x)
    m=NO.page('tapewrap',2572,160,dr,(255,176,0)); m.use_backface_culling=False; m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.32; return m
def posed(h,names=None):
    """what the camera sees, in the world"""
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); out={}
    for n,o in h.parts.items():
        if names and n not in names: continue
        e=o.evaluated_get(dg); me=e.to_mesh(); q=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',q); M=np.array(e.matrix_world); q=q.reshape(-1,3)@M[:3,:3].T+M[:3,3]; out[n]=(q,[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear()
    return out
def ribbon(L,m,w):
    """L: rows of (lower, upper) points; the print runs along it"""
    P=[p for r in L for p in r]; n=len(L); o=mesh('tapeband',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],m); u=o.data.uv_layers.new(); d=[0.]
    for i in range(n-1): d.append(d[-1]+float(np.linalg.norm(np.array(L[i+1][0])-np.array(L[i][0]))))
    k=1/(w*16.07); vu=lambda v:(d[v//2]*k+L_off[0],v%2)
    for l in o.data.loops: u.data[l.index].uv=vu(l.vertex_index)
    o.modifiers.new('s','SOLIDIFY').thickness=.0012; return o
L_off=[0.]
def wrap(a,seed=5,roll=None):
    """somebody inside a whole roll of crime scene tape. a: the actor, standing still"""
    h=a.p; m=tapetex(); r=random.Random(seed); pts=np.concatenate([q for n,(q,_) in posed(h).items() if n not in('hair','eyelashes')]); fl=pts[:,2].min(); eye=a.point('Head',h.eye,0.); mo=a.mouth(0.); top=float(pts[:,2].max()); ph=np.linspace(0,2*pi,73)[:-1]; D=np.stack([np.cos(ph),np.sin(ph)],1); zs=np.arange(fl,top+.02,.012); T_=[]; Ce=[]; yaw=a.yaw
    for z in zs:
        q=pts[np.abs(pts[:,2]-z)<.022][:,:2]; q=q if len(q)>3 else pts[pts[:,2]>top-.03][:,:2]; c=(q.min(0)+q.max(0))/2; Ce.append(c); T_.append(((q-c)@D.T).max(0))
    Ce=np.array(Ce); T_=np.array(T_)
    for _ in range(2): T_[1:-1]=np.maximum(T_[1:-1],(T_[:-2]+T_[2:])/2*.99); Ce[1:-1]=(Ce[:-2]+Ce[2:]+2*Ce[1:-1])/4
    def at(t,z,off):
        i=min(max((z-fl)/.012,0),len(zs)-1.001); j=int(i); u=i-j; H_=T_[j]*(1-u)+T_[j+1]*u; c=Ce[j]*(1-u)+Ce[j+1]*u; k=np.cos(t-ph); g=k>.05; R=(H_[g]/k[g]).min()+off; return (c[0]+R*cos(t),c[1]+R*sin(t),z)
    B=[]; z=fl+.045; W=.088; neck=mo.z-.075
    while z<neck-.02: B.append((z,W,r.uniform(-.13,.13)*min(1,(z-fl)/.2+.15))); z+=r.uniform(.047,.060)
    B+=[(z+.0,W,.03)]*0+[(neck,.07,.05),(mo.z-.047,.050,-.03),((eye.z+mo.z)/2+.001,.034,.03),(eye.z+.052,.055,-.05),(eye.z+.095,.066,.06),(min(top-.035,eye.z+.135),.06,-.04)]
    gap=neck-.26; B=[b for b in B if abs(b[0]-gap)>.030]     # the sweater is still in there
    for i,(z,w,tl) in enumerate(B):
        L=[]; n=72; t0=r.uniform(0,6.28); L_off[0]=r.random(); off=.004+.0035*(i%3)
        for j in range(n+5): t=t0+2*pi*j/n; zz=z+tl*.30*cos(t-yaw)*(1 if w>.08 else .35)+.004*sin(3*t+i); L.append((at(t,zz-w/2,off+.0004*j/9),at(t,zz+w/2,off+.0004*j/9)))
        ribbon(L,m,w)
    if roll:           # the end of it runs down to the roll
        e=V(roll); s=V(at(yaw-pi/2+.9,fl+.62,.014)); L=[]; L_off[0]=.1
        for j in range(40): u=j/39; p=s.lerp(e+V((0,0,.085)),u)+V((0,0,-.10*sin(pi*u))); q=V((.0,.02*sin(u*5),.044)); L.append((tuple(p-q),tuple(p+q)))
        ribbon(L,m,.088); g=M_('Core',(.36,.24,.13),.9); lathe([(.052,0),(.085,0),(.085,.088),(.052,.088),(.052,0)],M_('TapeSide',(1.,.42,.0),.4),48,cap=False).location=e+V((.06,0,.0)); lathe([(.046,0),(.053,0),(.053,.09),(.046,.09),(.046,0)],g,40,cap=False).location=e+V((.06,0,0))
def tears(a,k=1.):
    """k .3: they gather; 1: both cheeks run"""
    from mathutils.bvhtree import BVHTree
    h=a.p; G_,P_=a.solve(0.); M=a.world(0.)@Tr(P_['Head'])@G_['Head'].to_4x4()@Tr(-a.head['Head']); I=np.array(M.inverted()); q,F=posed(h,['body'])['body']; q=q@I[:3,:3].T+I[:3,3]; bv=BVHTree.FromPolygons(q.tolist(),F); e=h.eye; f=h.eyef
    w=mat('Tear',(.80,.90,1.),.02,0,Alpha=.42,Coat_Weight=1.,Specular_IOR_Level=1.); w.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.8,.9,1,1); w.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.09; O=[]
    def on(x,z,o=.0006): p,n,_,_=bv.ray_cast(V((x,f-.15,z)),V((0,1,0))); return (p+n*o,n) if p else None
    def stream(x0,z0,x1,z1,wd,n=34,wob=.0012):
        R=[]
        for i in range(n+1):
            u=i/n; c=on(x0+(x1-x0)*u**1.4+wob*sin(u*9+x0*300),z0+(z1-z0)*u)
            if c: R.append((*c,u))
        V_=[];K=9
        for p,nr,u in R:
            s_=nr.cross(V((0,0,1))).normalized(); b=wd*(.55+.25*sin(u*11)**2+.55*max(0,1-abs(u-1)/.10))*min(1,u*12+.4); V_+=[tuple(p+s_*b*cos(pi*j/(K-1))+nr*(b*.62*sin(pi*j/(K-1))-.0004)) for j in range(K)]
        if len(R)>3: O.append(mesh('tear',V_,[(i*K+j,(i+1)*K+j,(i+1)*K+j+1,i*K+j+1) for i in range(len(R)-1) for j in range(K-1)],w))
    for sx in(-1,1):
        zl=e.z-.0085
        for j in range(9): x=sx*(e.x-.012+.003*j); c=on(x,zl-.0022*(1-((j-4)/4)**2),.0002); c and O.append(prim('sph',c[0],(.0052,.0034,.0036),w,bevel=0,seg=16))      # the lid is full
        L=.030+.055*k if sx>0 else .020+.060*k; stream(sx*e.x*1.02,zl-.003,sx*(e.x+.008),zl-L,.0030)
        if k>.6: stream(sx*(e.x+.009),zl-.001,sx*(e.x+.024),zl-L*.95,.0026); stream(sx*(e.x-.011),zl-.002,sx*(e.x-.004),zl-L*.55,.0022)
    if k>.6:
        for x in(-.020,.016): c=on(x,h.sk_mouth.z-.040,.002); c and O.append(prim('sph',c[0],(.0060,.0060,.0100),w,bevel=0,seg=20))
    for o in O: o.matrix_world=M@o.matrix_world
def bullets(at):
    """a till receipt and a box"""
    x,y,z=at; m=M_('AmmoBox',(.62,.05,.03),.55); w=M_('AmmoLid',(.86,.80,.62),.6); o=group([box((-.06,-.04,0),(.06,.04,.055),m,'ab',.002),box((-.061,-.0415,.018),(.061,-.0405,.042),w),text('BULLETS',(0,-.043,.030),.020,M_('InkF',(.02,.02,.025),.6),(90,0,0),.0002)],'ammo'); o.matrix_world=Tr((x+.115,y+.075,z))@R_(-.25,'Z'); br=mat('Brass',(.80,.52,.18),.22,1.); ld=mat('Lead',(.32,.29,.27),.4,1.); r=random.Random(5)
    for i in range(15):
        b=group([lathe([(.0,.0),(.0088,.0),(.0088,.002),(.0076,.003),(.0076,.028),(.0,.028)],br,18),lathe([(.0074,.028),(.0072,.034),(.004,.041),(0,.043)],ld,18,cap=False)],'bul')
        if i<10: b.matrix_world=o.matrix_world@Tr((-.045+.0225*(i%5),-.018+.030*(i//5),.034))
        else: b.matrix_world=Tr((x+.075+.026*(i-10)+r.uniform(-.01,.01),y-.045+r.uniform(-.03,.03),z+.0088))@R_(r.uniform(0,6),'Z')@R_(pi/2,'X')
    def dr(im,d,f):
        k=(30,30,34); T=lambda y,a,b,s=60: (d.text((60,y),a,font=f(s,'Medium'),fill=k),d.text((840,y),b,font=f(s,'Medium'),fill=k,anchor='ra')); d.text((450,100),'BULLET BARN',font=f(100,'ExtraBold'),fill=k,anchor='mm'); d.text((450,185),'open late',font=f(46,'MediumItalic'),fill=k,anchor='mm'); d.line((50,240,850,240),fill=k,width=5); T(290,'bullets x 6','6.00'); T(380,'bullets x 6','6.00'); T(470,'bullets x 6','6.00'); T(560,'bag','0.10'); d.line((50,660,850,660),fill=k,width=5); T(690,'TOTAL','18.10',80); d.text((450,860),'REASON FOR PURCHASE:',font=f(48,'Bold'),fill=k,anchor='mm'); d.text((450,940),'"what now?"',font=f(80,'MediumItalic'),fill=(24,44,130),anchor='mm')
    p=NO.sheetobj(NO.page('receipt',900,1030,dr,(244,242,236)),.150,.172); p.matrix_world=Tr((x-.055,y,z+.002))@R_(.12,'Z')@R_(-pi/2,'X')
def ticket():
    def dr(im,d,f):
        k=(28,28,34); r=(225,20,110); d.rectangle((0,0,1200,210),fill=r); d.text((600,105),'FASHION POLICE',font=f(118,'ExtraBold'),fill=(255,240,200),anchor='mm')
        for y,a,b in((250,'VIOLATION:','Socks. With sandals.'),(475,'HOW BAD:','Oh, honey.'),(700,'WITNESSES:','Everyone.')): d.text((70,y),a,font=f(50,'Bold'),fill=k); d.text((70,y+66),b,font=f(92,'MediumItalic'),fill=(24,44,130)); d.line((70,y+190,1130,y+190),fill=(150,150,150),width=3)
        d.text((70,925),'FINE:',font=f(50,'Bold'),fill=k); d.text((600,1060),'NO, YOU ARE NOT.',font=f(122,'ExtraBold'),fill=r,anchor='mm')
    return NO.sheetobj(NO.page('ticket',1200,1170,dr,(252,240,244)),.20,.195)
def mapboard(x0=-1.25,x1=.62,z0=1.05,z1=2.25,y=2.66):
    W,Hh=2000,int(2000*(z1-z0)/(x1-x0))
    def dr(im,d,f):
        r=random.Random(8); d.rectangle((0,0,W,Hh),fill=(214,200,168))
        d.line([(0,1020),(500,960),(900,1100),(1500,1010),(2000,1090)],fill=(130,160,175),width=70,joint='curve'); d.text((60,40),'THE ATTACKS',font=f(100,'ExtraBold'),fill=(40,34,30)); c=(1130,610)
        N_=['me, walking','me, lunch','me, bank','me, thinking','me, park','me again','me, asleep','me, dentist','me, waving','me, bus','still me']
        for i,s in enumerate(N_):
            a=2*pi*i/11+.25; R1=235; p=(c[0]+R1*cos(a)*1.2,c[1]+R1*sin(a)*.82); q=(c[0]+cos(a)*640,c[1]+sin(a)*430); q=(min(max(q[0],215),W-215),min(max(q[1],215),Hh-75)); d.line((*c,*p),fill=(205,20,20),width=16); d.line((*p,*q),fill=(205,20,20),width=12); d.ellipse((p[0]-21,p[1]-21,p[0]+21,p[1]+21),fill=(205,20,20)); w_=d.textlength(s,font=f(66,'ExtraBold'))/2+20; d.rectangle((q[0]-w_,q[1]-50,q[0]+w_,q[1]+50),fill=(255,255,255),outline=(10,10,10),width=8); d.text(q,s,font=f(66,'ExtraBold'),fill=(10,10,10),anchor='mm')
        d.ellipse((c[0]-120,c[1]-120,c[0]+120,c[1]+120),fill=(250,250,246),outline=(170,20,20),width=12); d.text(c,'ME',font=f(130,'ExtraBold'),fill=(30,30,34),anchor='mm')
    w=M_('DarkWood',(.085,.040,.020),.35); box((x0-.05,y,z0-.05),(x1+.05,y+.035,z1+.05),w,'mf',.008); o=NO.sheetobj(NO.page('map',W,Hh,dr,(214,200,168)),x1-x0,z1-z0); o.location=((x0+x1)/2,y-.003,(z0+z1)/2)
def photos():
    """a week of him, from the storyboard's own pictures"""
    from PIL import Image,ImageDraw,ImageFont
    D=os.path.expanduser('~/w/ref/'); src=sorted(os.listdir(D)) if os.path.isdir(D) else []
    def dr(im,d,f):
        k=(28,28,34); r=(225,20,110); d.rectangle((0,0,1800,150),fill=r); d.text((900,75),'SUSPECT: ONE COAT',font=f(100,'ExtraBold'),fill=(255,240,200),anchor='mm')
        for i,s in enumerate(('MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY','2006')):
            x,y=45+i%3*585,190+i//3*500; d.rectangle((x-12,y-12,x+552,y+462),fill=(255,255,255),outline=(190,190,190),width=3)
            if src: p=Image.open(D+src[i%len(src)]).convert('RGB').resize((540,380),Image.LANCZOS); p=p.convert('L').convert('RGB') if i==5 else p; im.paste(p,(x,y))
            d.text((x+270,y+420),s,font=f(62,'ExtraBold'),fill=k,anchor='mm'); d.ellipse((x+135,y+110,x+405,y+395),outline=r,width=11)
    m=NO.page('photos',1800,1200,dr,(248,236,240)); return group([NO.sheetobj(m,.66,.44),box((-.335,.002,-.225),(.335,.008,.225),M_('Clip',(.85,.60,.18),.2,1.))],'photos')
def label(at):
    """the inside of the collar"""
    x,y,z=at; m=trench(); g=60; P=[]
    for i in range(g+1):
        for j in range(g+1): X,Y=2*i/g-1,2*j/g-1; P.append((x+X*.34,y+.020*sin(X*4+Y*3+1)*abs(X)**1.5+.030*sin(Y*7+X*2)*abs(Y)**2+.006*sin(X*23+Y*8)*min(1,(X*X+Y*Y)*2),z+Y*.26))
    o=mesh('lining',P,[(i*(g+1)+j,(i+1)*(g+1)+j,(i+1)*(g+1)+j+1,i*(g+1)+j+1) for i in range(g) for j in range(g)],m); FD.own(o.data)
    def dr(im,d,f):
        k=(35,30,28); d.rectangle((18,18,1182,722),outline=(150,120,70),width=6); d.text((600,95),'GENUINE TRENCH COAT',font=f(66,'Bold'),fill=k,anchor='mm'); d.line((120,150,1080,150),fill=(150,120,70),width=4); d.text((600,235),'BEST BEFORE',font=f(100,'ExtraBold'),fill=k,anchor='mm'); d.text((600,420),'2006',font=f(260,'ExtraBold'),fill=(190,20,20),anchor='mm'); d.text((600,600),'hand wash. or do not.',font=f(58,'MediumItalic'),fill=k,anchor='mm'); d.text((600,670),'wearing after this date is a crime',font=f(44,'Medium'),fill=k,anchor='mm')
    t=NO.sheetobj(NO.page('label',1200,740,dr,(240,232,212)),.26,.160); t.location=(x,y-.014,z); th=M_('Thread',(.60,.44,.20),.8)
    for s in(-1,1):
        for i in range(12): q=-.074+.0135*i; tube([(x+s*.127,y-.0155,z+q),(x+s*.132,y-.012,z+q+.004)],.0010,th,5)
def radio():
    m=M_('RadioP',(.95,.10,.42),.25,Coat_Weight=.8); k=M_('Kit',(.012,.012,.014),.45); L=[box((-.034,-.020,-.075),(.034,.020,.075),m,'rad',.008),prim('cyl',V((.020,0,.125)),(.012,.012,.11),k,bevel=.002),box((-.031,-.0225,.018),(.031,-.019,.062),M_('RadScr',(.01,.02,.015),.15)),text('UPDATE',(0,-.0232,.040),.0150,ME.emit('RadLed',(.2,1.,.45),4.),(90,0,0),.0002)]
    L+=[box((-.024,-.0215,-.055+.012*i),(.024,-.0195,-.049+.012*i),k) for i in range(5)]; return group(L,'radio')
NO.PROP.update(radio=radio,scissors=scissors,photos=photos,ticket=lambda:group([ticket()],'ticketg'),coat=coat)
def rubble(at,z,seed,col,n=150):
    """sequins on the spaghetti"""
    r=random.Random(seed); m=mat('Seq%d'%seed,col,.25,.6,.55); P=[];F=[]
    for i in range(n):
        u=r.random()**.7; a=r.uniform(0,6.28); q=.62*u; c=V((at[0]+q*cos(a),at[1]+q*sin(a),WK+max(.006,z*(1-u*u*1.1)*.86+.05))); nr=V((r.gauss(0,.6)+.6*u*cos(a),r.gauss(0,.6)+.6*u*sin(a)-.3,1)).normalized(); e=nr.orthogonal().normalized(); f=nr.cross(e); k=len(P); P+=[tuple(c+(e*cos(b)+f*sin(b))*.011) for b in np.linspace(0,2*pi,9)[:-1]]; F.append(tuple(range(k,k+8)))
    mesh('seq',P,F,m,False)
def extras(shot,fr,T,key,A={}):
    for w_ in A:
        d=A[w_].d
        if d.get('wrap') or d.get('cry'): bpy.context.scene.frame_set(fr[len(fr)//2])
        if d.get('wrap'): wrap(A[w_],roll=d.get('roll'))
        if d.get('cry'): tears(A[w_],d['cry'])
    if 'fcar' in shot: car(fr,*shot['fcar'])
    if 'tape' in shot: tape(**shot['tape'])
    if 'bullets' in shot: bullets(shot['bullets'])
    if 'lying' in shot: o=ticket(); o.matrix_world=Tr(shot['lying'][0])@R_(shot['lying'][1],'Z')@R_(-pi/2,'X')
    if 'mapb' in shot: mapboard()
    if 'label' in shot: label(shot['label'])
    if 'coats' in shot: coatpile(shot['coats'],**shot.get('coatk',{}))
    for k in shot.get('eboots',[]): emptyboots(*k)
    for k in shot.get('rubble',[]): rubble(*k)
    for k in shot.get('stand',[]):          # a thing that is simply there
        o=NO.PROP[k['kind']](); o.matrix_world=Tr(k['at'])@R_(k.get('yaw',0),'Z')@R_(k.get('tilt',0),'X')@R_(k.get('roll',0),'Y')@Matrix.Scale(k.get('big',1.),4)
    for k in shot.get('beam',[]): N.spot(*k)
