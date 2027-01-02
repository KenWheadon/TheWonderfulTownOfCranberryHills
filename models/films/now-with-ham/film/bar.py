"""Hold the Pastrami: the sushi bar as it looks tonight, pastrami sushi, the salmon, the goat who drove here."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import people as Q, props as K, setroom as S, deli as D, animals as AN
from people import mat, prim, link, fabric
from setpieces import text
V=Vector; pi=math.pi
TOP=1.06; GOAT=V((1.62,-1.80,.52)); LLAMA=V((-1.62,-1.72,0)); DUCK=V((-2.25,-2.62,TOP))
def words(s,at,size,m,font='Bold',yaw=180): return text(s,at,size,m,(90,0,yaw),.002,font)
def room(board=True):
    keep=S.load
    def load(n,scale=1.):
        e=keep(n,scale)
        if 'stool' in n:                       # a standing bar tonight
            for o in list(e.children_recursive)+[e]: bpy.data.objects.remove(o)
            return bpy.data.objects.new('none',None)
        return e
    S.load=load
    try: S.room(broken=False,mid=False)
    finally: S.load=keep
    area=S.light(night=.09); board and S.board((0.,-2.86,TOP))
    # a sea of little plaques: the menu is short
    wd=mat('Plaque',(.62,.43,.24),.55); ink=mat('PlaqueInk',(.02,.012,.010),.6); red=mat('PlaqueRed',(.55,.03,.02),.5)
    for x,w,L in((1.62,1.16,[('TONIGHT',.085,red,'Bold',.125),('SALMON',.215,ink,'ExtraBold',-.045)]),(-1.66,1.22,[('PLEASE NOTE',.078,red,'Bold',.160),('CUSTOMERS',.150,ink,'ExtraBold',.030),('MAY CHANGE',.150,ink,'ExtraBold',-.125)])):
        prim('box',V((x,-S.D2+.085,2.43)),(w,.03,.52),wd,bevel=.006)
        for s,z,m,f,dz in L: words(s,(x,-S.D2+.104,2.43+dz),z,m,f)
    p=bpy.data.materials['Shoji'].node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value=.20; p.inputs['Base Color'].default_value=(.60,.56,.50,1)
    be=bpy.data.materials['Beam']; hin=bpy.data.materials['Hinoki']      # a bench for guests who need one
    prim('box',GOAT+V((0,0,-.03)),(1.25,.40,.06),hin,bevel=.008); [prim('box',V((GOAT.x+a*.5,GOAT.y+b*.13,.23)),(.07,.07,.46),be) for a in(-1,1) for b in(-1,1)]
    return area
# ------------------------------------------------ sushi
def pnigiri():
    """rice under a slice of pastrami; one shared mesh each, so a hundred cost nothing"""
    r=bpy.data.meshes.get('price'); t=bpy.data.meshes.get('ptop')
    if not r:
        a,b,c=.029,.0125,.0115
        def smp(q):
            u=V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); s=[abs(x)**.62*(1 if x>0 else -1) for x in u]; return(s[0]*a,s[1]*b,s[2]*c+c)
        o=K.join([prim('sph',V((0,0,c)),(a*1.9,b*1.9,c*1.9),K.rice_mat(),bevel=0),K.grains(420,smp,1)],'price'); r=o.data; r.name='price'; bpy.data.objects.remove(o)
        nx,ny=30,16; P=[];U=[]; La,Lb=.043,.019
        for i in range(nx+1):
            for j in range(ny+1):
                u=i/nx*2-1; v=j/ny*2-1; e=1-.06*math.sin(u*9+1)*abs(v)**3; x=u*La*(1-.05*v*v); y=v*Lb*e*(1-.10*u*u); z=2*c+.0042-.95*max(0,abs(u)-.55)**1.6*La-.75*abs(v)**2.4*Lb*.75+.0011*math.sin(u*11+v*3)+.0008*math.sin(v*9+u*5)
                P.append((x,y,z)); U.append((x*1.35,y*1.35,max(abs(u)**3,abs(v)**3)*.99))
        F=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
        t=bpy.data.meshes.new('ptop'); t.from_pydata(P,[],F); t.shade_smooth(); t.materials.append(D.meat_mat()); q=t.attributes.new('uvr','FLOAT_VECTOR','POINT'); q.data.foreach_set('vector',np.array(U,np.float32).ravel())
    o=link(bpy.data.objects.new('pn',r)); k=link(bpy.data.objects.new('pt',t)); k.parent=o; D.thicken(k,.0042); return o
def piece(kind): return pnigiri() if kind=='pastrami' else K.nigiri(kind)
def tray(w=.34,d=.17):
    e=link(bpy.data.objects.new('tray',None)); m=mat('Tray',(.012,.010,.010),.22,Coat_Weight=.6); r=mat('TrayTop',(.70,.72,.64),.25,Coat_Weight=.5)
    L=[prim('box',V((0,0,.030)),(w,d,.014),m,bevel=.005),prim('box',V((0,0,.0378)),(w-.03,d-.03,.002),r,bevel=.0005)]+[prim('box',V((x*w*.32,0,.012)),(.022,d*.92,.024),m,bevel=.003) for x in(-1,1)]
    for o in L: o.parent=e
    return e
TZ=.0392
def served(kind,n=2,k=1.7,w=.34,seed=0):
    """a tray with pieces on it"""
    e=tray(w); r=random.Random(seed)
    for i in range(n): o=piece(kind); o.scale=(k,)*3; o.location=((i-(n-1)/2)*.082*(k/1.7)*(1.15 if n<4 else 1.),r.uniform(-.004,.004),TZ); o.rotation_euler=(0,0,pi/2+.25+r.uniform(-.05,.05)); o.parent=e
    return e
def pyramid(kind,at,n,k=1.7,seed=1):
    e=link(bpy.data.objects.new('pyr',None)); r=random.Random(seed); s=.066*k/1.7; h=.050*k/1.7
    for l in range(n):
        for i in range(n-l):
            for j in range(max(1,(n-l)//2+ (n-l)%2)): o=piece(kind); o.scale=(k,)*3; o.location=((i-(n-l-1)/2)*s,(j-(max(1,(n-l)//2+(n-l)%2)-1)/2)*s*2.05,l*h); o.rotation_euler=(0,0,pi/2+r.uniform(-.08,.08)); o.parent=e
    e.location=at; return e
def boat(at,yaw=0,k=1.,cargo=26):
    """a wooden boat, the way a party orders it"""
    e=link(bpy.data.objects.new('boat',None)); w=bpy.data.materials['Hinoki']; dk=mat('BoatDark',(.16,.075,.03),.5); n,m=26,14; P=[];F=[]
    for i in range(n+1):
        u=i/n*2-1; b=.150*(1-abs(u)**2.6)**.8+.004; rise=.12*max(0,u)**3+.07*max(0,-u)**3; x=.56*u
        for j in range(m+1): a=pi*j/m; P.append((x,b*math.cos(a),rise+.115-(.115)*math.sin(a)**.55*(1-.25*abs(u)**4)))
    F=[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(n) for j in range(m)]; me=bpy.data.meshes.new('hull'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('hull',me)); o.modifiers.new('s','SOLIDIFY').thickness=.010; o.parent=e
    for q in(prim('box',V((0,0,.098)),(.86,.23,.010),dk,bevel=.002),prim('cyl',V((-.10,0,.32)),(.014,.014,.46),dk,bevel=.001)): q.parent=e
    fl=mat('BoatFlag',(.62,.03,.02),.8); f=prim('box',V((.03,0,.47)),(.24,.003,.13),fl,bevel=.001); f.parent=e; r=random.Random(3)
    for i in range(cargo):
        x=-.36+.072*(i%11); row=i//11; o=pnigiri(); o.scale=(1.6,)*3; o.location=(x+.02*row,(-.055 if row==0 else .055 if row==1 else 0),.104+(.048 if row==2 else 0)); o.rotation_euler=(0,0,pi/2+r.uniform(-.15,.15)); o.parent=e
    e.location=at; e.rotation_euler=(0,0,yaw); e.scale=(k,)*3; return e
# ------------------------------------------------ one whole salmon: nose at -Y, length 1, from the koi of A Regular Day
def fish_mesh():
    ys=np.linspace(0,1,34); X=[0,.02,.06,.14,.26,.40,.55,.70,.82,.90]; hh=np.interp(ys,X,[.006,.026,.044,.072,.098,.104,.090,.062,.038,.034]); ww=np.interp(ys,X,[.004,.022,.036,.050,.058,.057,.046,.030,.016,.009]); ys=ys*.88
    P=[];F=[];M=[];n=28
    for y,h,w in zip(ys,hh,ww):
        for j in range(n): a=2*pi*j/n; P.append((w*math.sin(a),y,h*math.cos(a)))
    for i in range(len(ys)-1):
        for j in range(n): F.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n)); M.append(0)
    F.append(tuple(range(n))); M.append(0); F.append(tuple((len(ys)-1)*n+j for j in range(n))[::-1]); M.append(0)
    def fin(rows):
        k=len(P); r=len(rows); c=len(rows[0]); P.extend(p for q in rows for p in q)
        for i in range(r-1):
            for j in range(c-1): F.append((k+i*c+j,k+(i+1)*c+j,k+(i+1)*c+j+1,k+i*c+j+1)); M.append(1)
    def tail(u,v): e=abs(v)**1.4; return (.004*math.sin(v*9+u*6)*u,.85+u*(.085+.07*e),v*(.030+.095*u**.8*(.6+.4*abs(v))))
    fin([[tail(i/8,-1+2*j/16) for j in range(17)] for i in range(9)])
    fin([[(.003*math.sin(j*2)*i/5,.36+.15*j/10+.04*i/5,.098+.072*(1-j/10*.75)*math.sin(min(1,(j+1)/2.2)*1.57)*i/5) for j in range(11)] for i in range(6)])
    fin([[(0,.70+.03*j/6+.03*i/4,.058+.026*i/4) for j in range(7)] for i in range(5)])
    fin([[(0,.62+.08*j/6+.04*i/5,-.070-.055*i/5*(1-j/9)) for j in range(7)] for i in range(6)])
    for sx in(-1,1): fin([[(sx*(.046+.055*i/6),.175+.04*j/6+.08*i/6,-.042-.050*i/6) for j in range(7)] for i in range(7)]); fin([[(sx*(.028+.035*i/5),.46+.04*j/6+.05*i/5,-.088-.030*i/5) for j in range(7)] for i in range(6)])
    for sx in(-1,1):
        k=len(P); r=.0125; c=(sx*.031,.060,.014); q=10
        for i in range(q+1):
            for j in range(q): a,b=pi*i/q,2*pi*j/q; P.append((c[0]+r*.6*math.sin(a)*math.cos(b),c[1]+r*math.sin(a)*math.sin(b),c[2]+r*math.cos(a)))
        for i in range(q):
            for j in range(q): F.append((k+i*q+j,k+(i+1)*q+j,k+(i+1)*q+(j+1)%q,k+i*q+(j+1)%q)); M.append(2)
    return np.array(P),F,M
def fish_mats():
    m=mat('SalmonSkin',(.6,.6,.62),.24,.35,Coat_Weight=.7,Coat_Roughness=.12); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0])
    r=N.new('ShaderNodeValToRGB'); g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=-.09; g.inputs[2].default_value=.10; L.new(x.outputs[2],g.inputs[0]); L.new(g.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.12; e[0].color=(.80,.74,.70,1); e[1].position=.86; e[1].color=(.055,.085,.115,1)
    for q,c in((.38,(.72,.62,.58)),(.52,(.80,.40,.33)),(.64,(.42,.44,.46))): w=e.new(q); w.color=(*c,1)
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=34; L.new(a.outputs['Vector'],v.inputs[0]); d=N.new('ShaderNodeMapRange'); d.inputs[1].default_value=.16; d.inputs[2].default_value=.24; L.new(v.outputs[0],d.inputs[0]); up=N.new('ShaderNodeMapRange'); up.inputs[1].default_value=.012; up.inputs[2].default_value=.035; up.inputs[3].default_value=1; up.inputs[4].default_value=0; L.new(x.outputs[2],up.inputs[0]); mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; L.new(d.outputs[0],mx.inputs[0]); L.new(up.outputs[0],mx.inputs[1])
    q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(mx.outputs[0],q.inputs[0]); q.inputs[6].default_value=(.02,.025,.03,1); L.new(r.outputs[0],q.inputs[7]); L.new(q.outputs[2],p.inputs['Base Color'])
    s=N.new('ShaderNodeTexVoronoi'); s.inputs['Scale'].default_value=95; L.new(a.outputs['Vector'],s.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.002; L.new(s.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    return [m,mat('SalmonFin',(.20,.20,.22),.35,Coat_Weight=.4),mat('SalmonEye',(.012,.010,.008),.05,Coat_Weight=1.)]
def salmon():
    """shapes: 'flap' bends it to its left, 'wrap' lays it round a face (belly side), 'droop' lets both ends hang"""
    P,F,M=fish_mesh(); P=np.array(P-[0,.44,0],float)
    up=list(range(len(P)))                                    # which points hang together
    def root(i):
        while up[i]!=i: up[i]=up[up[i]]; i=up[i]
        return i
    for f in F:
        for i in f[1:]: up[root(i)]=root(f[0])
    R_=np.array([root(i) for i in range(len(P))]); big=max(set(R_),key=lambda r:(R_==r).sum()); B_=P[R_==big]
    for r in set(R_)-{big}:                                   # a fin that floats gets sewn on
        k=R_==r; q=P[k]
        if np.abs(q[:,0]).max()>.045 and len(q)>30: continue
        lo=q[q[:,2].argmin()]; hi=q[q[:,2].argmax()]; t=B_[np.abs(B_[:,1]-q[:,1].mean())<.045]
        if not len(t): continue
        top,bot=t[:,2].max(),t[:,2].min(); print('fin',len(q),q.mean(0).round(3),'z',lo[2].round(3),hi[2].round(3),'body',top.round(3),bot.round(3))
        if lo[2]>top-.022: P[k,2]-=lo[2]-(top-.022)
        elif hi[2]<bot+.022: P[k,2]+=(bot+.022)-hi[2]
    me=bpy.data.meshes.new('salmon'); me.from_pydata(P.tolist(),[],F); me.shade_smooth()
    for m in fish_mats(): me.materials.append(m)
    me.polygons.foreach_set('material_index',M); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',P.astype(np.float32).ravel()); o=link(bpy.data.objects.new('salmon',me)); o.shape_key_add(name='Basis')
    def bend(axis,R):
        y=P[:,1]; th=y/R; q=P.copy(); d=P[:,axis]; q[:,1]=(R-d)*np.sin(th); q[:,axis]=R-(R-d)*np.cos(th); return q
    for n,q in(('flap',bend(0,.62)),('wrap',bend(0,.30)),('droop',bend(2,-.55))): k=o.shape_key_add(name=n); k.slider_min=-2; k.slider_max=2; k.value=0; k.data.foreach_set('co',q.astype(np.float32).ravel())
    s=o.modifiers.new('s','SUBSURF'); s.levels=0; s.render_levels=1; o.rotation_mode='QUATERNION'; return o
# ------------------------------------------------ the goat who drove here
def car_keys():
    g=mat('KeyMetal',(.75,.76,.78),.25,1.); b=mat('KeyFob',(.55,.02,.015),.3,Coat_Weight=1.); L=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=.020,minor_radius=.0018); r=bpy.context.object; r.data.materials.append(g); L.append(r)
    L+=[prim('box',V((.0,-.046,.0)),(.032,.056,.012),b,(0,0,.1),.005),prim('box',V((.030,-.036,0)),(.010,.050,.0025),g,(0,0,.65),.0008),prim('cyl',V((.018,-.018,0)),(.020,.020,.003),g,(0,0,0),.0008)]; o=K.join(L,'keys'); return o
def jaw(o):
    """a mouth for a goat with something to say: everything under a line along the muzzle swings down"""
    me=o.data; B=me.shape_keys.key_blocks['Basis']; P=np.array([v.co for v in B.data]); hy,hz=-.470,.692; lo=(P[:,1]<hy)&(P[:,2]>.60)&(P[:,2]<.655+.40*(P[:,1]+.567)); me.materials.append(mat('GoatMouth',(.020,.004,.005),.5)); m=len(me.materials)-1
    L_=.655+.40*(P[:,1]+.567); cut=set()
    for f in me.polygons:
        q=[lo[i] for i in f.vertices]
        if any(q) and not all(q) and f.center.y<hy+.004: f.material_index=m; cut|=set(f.vertices)
    c=np.array(sorted(cut)); d=np.zeros(len(P)); d[c]=np.where(lo[c],L_[c]-.0007,L_[c]+.0007)-P[c,2]; d*=np.clip((hy-P[:,1])/.012,0,1)
    for k in me.shape_keys.key_blocks:                     # the lips meet in one clean line
        for i in c: k.data[i].co.z+=d[i]
    P[:,2]+=d
    a=math.radians(24); X=P.copy(); y,z=P[lo,1]-hy,P[lo,2]-hz; X[lo,1]=hy+math.cos(a)*y-math.sin(a)*z; X[lo,2]=hz+math.sin(a)*y+math.cos(a)*z; k=o.shape_key_add(name='jaw'); k.value=0; k.data.foreach_set('co',X.astype(np.float32).ravel())
def goat(keys=False):
    """glasses, a tie, and somewhere to be"""
    keep=Q.helmet_prop
    def prop(k=0):
        blk=mat('GoatSpecs',(.01,.01,.012),.25); red=fabric('GoatTie',(.42,.02,.025),.6,600,.2); wh=fabric('GoatCollar',(.85,.85,.83),.8,500,.1); L=[]; import setpieces as SP
        for sx in(-1,1):
            c=V((sx*.050,-.105,-.110)); pts=[(c.x+.036*math.cos(a)*1.0,c.y-.012*abs(math.cos(a)),c.z+.030*math.sin(a)) for a in np.linspace(0,2*pi,28)[:-1]]; me=SP.curves([(pts,True),([(sx*.086,-.105,-.108),(sx*.088,.02,-.080)],False)],.0042,blk,'gs'); L.append(link(bpy.data.objects.new('gs',me)))
        me=SP.curves([([(-.016,-.112,-.104),(0,-.118,-.100),(.016,-.112,-.104)],False)],.0042,blk,'gb'); L.append(link(bpy.data.objects.new('gb',me)))
        if keys: o=car_keys(); o.scale=(1.9,)*3; o.rotation_euler=(pi/2,0,0); o.location=(.03,-.262,-.275); L.append(o)
        bpy.context.view_layer.update(); return K.join(L,'dress')
    Q.helmet_prop=prop
    try: o=AN.soldier('goat')
    finally: Q.helmet_prop=keep
    for k in o.data.shape_keys.key_blocks:            # nothing underneath: this is a respectable goat
        for v in k.data:
            if .10<v.co.y<.42 and abs(v.co.x)<.075 and .26<v.co.z<.42: v.co.z=.42
    o.rotation_mode='XYZ'; return o
def tie(parent):
    red=fabric('GoatTie',(.42,.02,.025),.6,600,.2); wh=fabric('GoatCollar',(.85,.85,.83),.8,500,.1); e=link(bpy.data.objects.new('tiebox',None))
    r=Q.ring(V((0,0,0)),lambda a:.092,.040,wh,name='collar'); r.rotation_euler=(.72,0,0); r.location=(0,-.262,.690)
    for q in(r,prim('box',V((0,-.350,.612)),(.040,.026,.040),red,(-.30,0,0),.009),prim('box',V((0,-.332,.505)),(.056,.009,.200),red,(.30,0,0),.003)): q.parent=e
    e.parent=parent; return e
def goat_car():
    """he drives past the open door with his head out of the roof"""
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.expanduser('~/w/dl/car.glb')); new=[o for o in bpy.data.objects if o not in b]; e=link(bpy.data.objects.new('ride',None))
    for o in new:
        if o.name.startswith(('BodyRoofPanel','InteriorCage','BodyRearwindow')): o.hide_render=True
        if o.parent is None: o.parent=e
    g=goat(False); g.parent=e; g.location=(-.05,.02,.60); g.scale=[v*1.35 for v in g.scale]; tie(g); hl=mat('Beam2',(1.,.95,.82),.3,emit=18)
    for sx in(-1,1): q=prim('box',V((sx*.72,-2.30,.655)),(.22,.03,.05),hl,bevel=.01); q.parent=e; l=bpy.data.lights.new('HL','SPOT'); l.energy=260; l.spot_size=1.0; l.color=(1,.93,.80); k=link(bpy.data.objects.new('HL',l)); k.parent=e; k.location=(sx*.72,-2.36,.66); k.rotation_euler=(pi/2-.06,0,0)
    l=bpy.data.lights.new('Cabin','POINT'); l.energy=150; l.color=(1,.88,.72); l.shadow_soft_size=.2; k=link(bpy.data.objects.new('Cabin',l)); k.parent=e; k.location=(-1.7,-1.5,2.3); return e,g
