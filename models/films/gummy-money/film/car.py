import bpy, bmesh, numpy as np, math
from mathutils import Vector, Matrix
from mathutils.geometry import delaunay_2d_cdt
def pm(name,col,rough=.5,metal=0,coat=0,spec=.5,emit=0,noise=0,nscale=60,sheen=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.04; I['Specular IOR Level'].default_value=spec; I['Sheen Weight'].default_value=sheen
    if emit: I['Emission Color'].default_value=(*col,1); I['Emission Strength'].default_value=emit
    if noise:
        c=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nscale; n.inputs['Detail'].default_value=3
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=noise; u.inputs['Distance'].default_value=.002
        nt.links.new(c.outputs['Object'],n.inputs[0]); nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],I['Normal'])
    return m
def glass(name='glass',tint=(.86,.9,.88),refl=1.0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    o=N('ShaderNodeOutputMaterial'); x=N('ShaderNodeMixShader'); t=N('ShaderNodeBsdfTransparent'); g=N('ShaderNodeBsdfGlossy'); f=N('ShaderNodeLayerWeight'); p=N('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=4; k=N('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=.55*refl; k.inputs[2].default_value=.045*refl
    t.inputs[0].default_value=(*tint,1); g.inputs['Roughness'].default_value=.01; 
    L(f.outputs['Facing'],p.inputs[0]); L(p.outputs[0],k.inputs[0]); L(k.outputs[0],x.inputs[0]); L(t.outputs[0],x.inputs[1]); L(g.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
class Kit:
    def __init__(s,coll,parent=None): s.c=coll; s.p=parent
    def add(s,name,verts,faces,mat,smooth=True,bevel=0,seg=2,solid=0,sub=0,ang=35):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in verts],[],[tuple(map(int,f)) for f in faces]); me.validate()
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if not solid else None; bm.to_mesh(me); bm.free()
        o=bpy.data.objects.new(name,me); s.c.objects.link(o); me.materials.append(mat); o.parent=s.p
        if solid: m=o.modifiers.new('s','SOLIDIFY'); m.thickness=solid; m.offset=-1
        if bevel: m=o.modifiers.new('b','BEVEL'); m.width=bevel; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.harden_normals=False
        if sub: m=o.modifiers.new('u','SUBSURF'); m.levels=sub; m.render_levels=sub
        if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)) if not sub and not bevel else None
        return o
    def box(s,name,c,d,mat,bevel=.01,seg=3,rot=None,sub=0,taper=None):
        v=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)])*np.array(d)
        f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
        o=s.add(name,v,f,mat,bevel=min(bevel,min(d)*.49),seg=seg,sub=sub); o.location=c
        if rot: o.rotation_euler=[math.radians(a) for a in rot]
        return o
    def tube(s,name,pts,r,mat,closed=False,n=10):
        cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=closed; sp.use_smooth=True
        for p,q in zip(sp.points,pts): p.co=(*map(float,q),1)
        cu.bevel_depth=r; cu.bevel_resolution=n//4; cu.use_fill_caps=True; o=bpy.data.objects.new(name,cu); s.c.objects.link(o); cu.materials.append(mat); o.parent=s.p; return o
    def lathe(s,name,prof,mat,n=48,axis='x'):
        v=[];f=[]; k=len(prof)
        for i in range(n):
            a=2*math.pi*i/n
            for (h,r) in prof: v.append((h,r*math.cos(a),r*math.sin(a)) if axis=='x' else ((r*math.cos(a),r*math.sin(a),h) if axis=='z' else (r*math.cos(a),h,r*math.sin(a))))
        for i in range(n):
            for j in range(k-1): f.append((i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j))
        return s.add(name,v,f,mat)
    def grid(s,name,fn,us,vs,mat,solid=0):
        v=[fn(u,w) for u in us for w in vs]; k=len(vs); f=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(us)-1) for j in range(k-1)]
        return s.add(name,v,f,mat,solid=solid)
def arc(c,r,a0,a1,n=16): return [(c[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)),c[1]+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def dens(p,st=.05):
    o=[]
    for a,b in zip(p,p[1:]+p[:1]):
        n=max(1,int(math.dist(a,b)/st)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    return o
def roundp(p,r,only=None):
    o=[]; n=len(p)
    for i in range(n):
        a,b,c=[np.array(p[(i+k)%n],float) for k in(-1,0,1)]; rr=min(r,np.linalg.norm(a-b)*.4,np.linalg.norm(c-b)*.4)
        d1=b+(a-b)/np.linalg.norm(a-b)*rr; d2=b+(c-b)/np.linalg.norm(c-b)*rr
        for t in(0,.25,.5,.75,1): o.append(tuple((1-t)**2*d1+2*t*(1-t)*b+t*t*d2))
    return o
def inp(p,q):
    x,y=p; c=False
    for (a,b),(d,e) in zip(q,q[1:]+q[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def hw(y,z):
    "half width of the body side at (y,z)"
    w=.84-.10*max(0,(abs(y)-1.1)/1.1)**2
    w-=.03*max(0,(.60-z)/.36)**2+.012*max(0,(z-.66)/.26)**1.5 if z<.92 else .012+.34*(z-.92)
    if .70<z<.725: w-=.004
    return w
def panel(k,name,poly,holes,mat,off=0,thick=.028,bev=.004,st=.05):
    P=dens(poly,st); H=[dens(h,st) for h in holes]; pts=list(P); ed=[(i,(i+1)%len(P)) for i in range(len(P))]
    for h in H: b=len(pts); pts+=h; ed+=[(b+i,b+(i+1)%len(h)) for i in range(len(h))]
    ys=[p[0] for p in P]; zs=[p[1] for p in P]
    B=np.array(pts)
    for y in np.arange(min(ys)+.03,max(ys),.06):
        for z in np.arange(min(zs)+.03,max(zs),.045):
            if inp((y,z),P) and not any(inp((y,z),h) for h in H) and np.min(np.hypot(B[:,0]-y,B[:,1]-z))>.02: pts.append((y,z))
    v,e,f,*_=delaunay_2d_cdt([Vector(p) for p in pts],ed,[],0,1e-5)
    F=[]
    for t in f:
        c=(sum(v[i][0] for i in t)/3,sum(v[i][1] for i in t)/3)
        if inp(c,P) and not any(inp(c,h) for h in H): F.append(t)
    for sgn in(1,-1):
        V=[(sgn*(hw(p[0],p[1])-off),p[0],p[1]) for p in v]; G=[]
        for t in F:
            a,b,c=[np.array(V[i]) for i in t]; G.append(t if np.cross(b-a,c-a)[0]*sgn>0 else t[::-1])
        k.add(f'{name}{"L" if sgn>0 else "R"}',V,G,mat,solid=thick,bevel=bev,seg=2,ang=50)
FD=[(-.79,.26),(-.79,.925),(-.335,1.34),(.375,1.35),(.375,.26)]
W1=[(-.67,.95),(-.31,1.295),(.33,1.305),(.33,.95)]
RD=[(.385,.26),(.385,1.35),(1.15,1.35),(1.30,1.16),(1.31,.90),(1.20,.72),(1.0,.55),(.96,.26)]
W2=[(.435,.95),(.435,1.305),(1.13,1.305),(1.24,1.15),(1.24,.95)]
def build(coll,name='car',paint=None,police=False):
    root=bpy.data.objects.new(name,None); coll.objects.link(root); k=Kit(coll,root); C={'root':root,'k':k}
    paint=paint or pm('paint',(.36,.014,.010),.42,0,.8,.5)
    P2=pm('polwhite',(.75,.75,.73),.35,0,1) if police else paint
    blk=pm('blackplastic',(.018,.018,.02),.55,noise=.15,nscale=250); rub=pm('rubber',(.015,.015,.016),.8); chrome=pm('chrome',(.75,.75,.76),.12,1); dark=pm('under',(.008,.008,.008),.9)
    vin=pm('vinyl',(.30,.205,.13),.55,noise=.35,nscale=300); vind=pm('vinyldark',(.075,.055,.042),.5,noise=.35,nscale=300); clo=pm('seatcloth',(.36,.27,.185),.95,noise=.6,nscale=220,sheen=.3); head=pm('headliner',(.5,.46,.4),.95,noise=.3,nscale=200); carp=pm('carpet',(.06,.05,.045),1,noise=.8,nscale=150)
    gl=glass()
    ra=.36; fa,rb=(-1.36,.31),(1.40,.31)
    archf=arc(fa,ra,-8,188,20); archr=arc(rb,ra,-8,188,20)
    F=[(-.80,.24),(-.80,.925),(-1.4,.885),(-2.08,.83),(-2.15,.80),(-2.17,.52),(-2.10,.30)]+[(-1.75,.27)]+archf[::-1]
    Q=[(1.33,.90),(1.32,1.16),(1.17,1.352),(1.25,1.38),(1.75,.965),(2.22,.93),(2.27,.90),(2.27,.52),(2.2,.32),(1.78,.28)]+archr+[(1.03,.26),(.97,.26),(1.01,.545),(1.21,.715)]
    R=[(-.80,.935),(-.34,1.35),(.38,1.36),(1.16,1.36),(1.24,1.388),(.4,1.402),(-.355,1.39),(-.86,.94)]
    panel(k,'fender',F,[],paint); panel(k,'fdoor',FD,[roundp(W1,.03)],P2); panel(k,'rdoor',RD,[roundp(W2,.03)],P2); panel(k,'quarter',Q,[],paint); panel(k,'rail',R,[],P2,bev=0,st=.09)
    # window trims, glass
    for sgn,sd in((1,'L'),(-1,'R')):
        for nm,W in(('w1',W1),('w2',W2)):
            k.tube(f'{nm}trim{sd}',[(sgn*(hw(y,z)+.001),y,z) for y,z in dens(roundp(W,.03),.04)],.006,blk,True)
            Y=[p[0] for p in W];
            panel_pts=dens(W,.08)
            me=[(sgn*(hw(y,z)-.014),y,z) for y,z in panel_pts]; o=k.add(f'{nm}glass{sd}',me+[tuple(np.mean(me,0))],[(i,(i+1)%len(me),len(me)) for i in range(len(me))],gl); C[f'{nm}{sd}']=o
        # belt trim + handles + side moulding
        k.tube('belt'+sd,[(sgn*(hw(y,.935)+.003),y,.935) for y in np.arange(-.78,1.32,.06)],.006,chrome)
        k.tube('mould'+sd,[(sgn*(hw(y,.60)+.004),y,.60) for y in np.arange(-.98,1.03,.06)],.013,blk)
        for y,nm in((.24,'h1'),(1.13,'h2')):
            x=sgn*hw(y,.80)
            k.box('hcup'+nm+sd,(x-sgn*.004,y,.80),(.012,.17,.055),blk,.005)
            k.tube('handle'+nm+sd,[(x,y-.075,.808),(x+sgn*.028,y-.066,.81),(x+sgn*.034,y,.81),(x+sgn*.028,y+.066,.81),(x,y+.075,.808)],.0105,chrome)
            k.lathe('lock'+nm+sd,[(-.005,0),(.004,.001),(.004,.011),(-.004,.012)],chrome,20).location=(x+sgn*.004,y+.12,.805)
        k.box('mirarm'+sd,(sgn*.80,-.60,.965),(.08,.05,.03),blk,.01); k.box('mirror'+sd,(sgn*.90,-.60,1.0),(.17,.075,.115),paint if not police else P2,.025,4); k.box('mirglass'+sd,(sgn*.90,-.561,1.0),(.145,.006,.09),pm('mirrorm',(.8,.8,.8),.02,1),.002)
        # inner door card
        for nm,(a,b) in(('ca',(-.78,.36)),('cb',(.40,1.0))):
            o=k.box(f'card{nm}{sd}',(sgn*.745,(a+b)/2,.60),(.045,b-a,.64),vin,.015); k.box(f'arm{nm}{sd}',(sgn*.71,(a+b)/2+.05,.66),(.07,(b-a)*.6,.05),vind,.02); k.box(f'sill{nm}{sd}',(sgn*.765,(a+b)/2,.925),(.075,b-a,.03),vind,.012)
            k.tube(f'crank{nm}{sd}',[(sgn*.72,(a+b)/2-.1,.52),(sgn*.70,(a+b)/2-.1,.52),(sgn*.695,(a+b)/2-.02,.555)],.007,chrome)
    for s_ in(1,-1):
        k.tube('trimroof',[(s_*(hw(y,1.37)-.026),y,1.372) for y in np.arange(-.36,1.26,.08)],.026,head); k.tube('trimA',[(s_*(hw(z_y[0],z_y[1])-.040),z_y[0],z_y[1]) for z_y in[(-.80,.93),(-.58,1.13),(-.36,1.37)]],.026,head)
        k.tube('fill',[(s_*(hw(y,z)-.013),y,z) for y,z in[(-.86,.94),(-.6,1.165),(-.36,1.385)]+[(y,float(np.interp(y,[-.355,.4,1.24],[1.387,1.398,1.384]))) for y in np.arange(-.3,1.24,.1)]+[(1.24,1.38),(1.5,1.17),(1.75,.96)]],.013,blk)
        k.tube('trimB',[(s_*(hw(.38,z)-.045),.38,z) for z in(.90,1.1,1.25,1.37)],.024,head); k.tube('trimC',[(s_*(hw(y,z)-.045),y,z) for y,z in((1.24,1.37),(1.36,1.14),(1.44,.90))],.035,head)
    zc=lambda y:np.interp(y,[-2.15,-2.08,-1.4,-.86],[.80,.83,.885,.938]); zt=lambda y:np.interp(y,[1.75,2.22,2.27],[.965,.93,.90]); zr=lambda y:np.interp(y,[-.355,.4,1.24],[1.39,1.402,1.388])
    def top(zf,crown,inset=0): 
        def fn(y,t): z=zf(y); w=hw(y,z)-inset; return (t*w,y,z+crown*min(1,max(0,(y+2.12)/.5))*(1-t*t))
        return fn
    T=np.linspace(-1,1,25)
    k.grid('hood',top(zc,.035,.012),np.linspace(-2.12,-.87,30),T,paint,.012).modifiers['s'].offset=0; k.grid('roof',top(zr,.03),np.linspace(-.355,1.24,30),T,P2 if police else paint,.02); k.grid('headl',lambda y,t:(t*(hw(y,1.36)-.03),y,zr(y)-.028+.03*(1-t*t)),np.linspace(-.33,1.22,20),T,head); k.grid('trunk',top(zt,.02),np.linspace(1.74,2.265,16),T,paint)
    for s_ in(-1,1):
        k.tube('gutter',[(s_*(hw(y,z)+.002),y,z) for y,z in[(-.86,.945),(-.6,1.17),(-.36,1.392)]+[(y,zr(y)+.002) for y in np.arange(-.3,1.24,.1)]+[(1.245,1.385),(1.5,1.175),(1.75,.965)]],.007,blk)
        k.box('hoodcrease',(s_*.35,-1.45,.918),(.012,1.05,.012),paint,.005,rot=(4.4,0,0))
    def lerpq(a,b,cr,bow):
        def fn(u,t):
            y=a[0]+(b[0]-a[0])*u; z=a[1]+(b[1]-a[1])*u; w=hw(y,z)-.012; return (t*w,y+bow*(1-t*t),z+cr*(1-t*t)) 
        return fn
    U=np.linspace(0,1,8)
    C['ws']=k.grid('windshield',lerpq((-.85,.945),(-.36,1.387),.02,-.05),U,T,gl); k.grid('rearglass',lerpq((1.25,1.385),(1.73,.97),.02,.03),U,T,gl)
    k.tube('wstrim',[lerpq((-.85,.945),(-.36,1.387),.02,-.05)(0,t) for t in T],.012,rub); k.box('cowl',(0,-.87,.945),(1.42,.09,.02),blk,.006)
    for xx in(.05,.5): k.tube('wiper',[(xx,-.90,.965),(xx+.1,-.855,.985),(xx-.38,-.87,.995)],.005,blk)
    # nose, tail
    k.box('nose',(0,-2.09,.66),(1.44,.12,.30),paint,.03); k.box('grille',(0,-2.153,.70),(.78,.03,.16),blk,.008)
    for i in range(6): k.box('slat',(0,-2.172,.635+i*.026),(.76,.012,.007),chrome,.002)
    k.tube('grsur',[(x,-2.17,z) for x,z in dens([(-.395,.615),(.395,.615),(.395,.785),(-.395,.785)],.2)],.007,chrome,True)
    hl=pm('headlamp',(1,.93,.8),.15,0,1,emit=.6)
    for s_ in(-1,1):
        k.box('hlb',(s_*.55,-2.155,.70),(.27,.03,.165),chrome,.012); k.box('hl',(s_*.55,-2.172,.70),(.245,.02,.14),hl,.01); k.box('ind',(s_*.715,-2.135,.70),(.05,.05,.15),pm('amber',(.8,.25,.02),.2,0,1),.01)
        k.box('tail',(s_*.56,2.265,.74),(.30,.03,.17),pm('tailred',(.5,.01,.01),.15,0,1,emit=.25),.012); k.box('tail2',(s_*.40,2.27,.74),(.05,.03,.16),pm('rev',(.8,.8,.8),.15,0,1),.01)
    for y,sg in((-2.2,-1),(2.32,1)):
        k.box('bumper',(0,y,.47),(1.60,.14,.15),chrome if not police else blk,.035,4); k.box('bumprub',(0,y+sg*.068,.475),(1.56,.02,.045),rub,.008)
        for s_ in(-1,1): k.box('bumpside',(s_*.775,y-sg*.13,.47),(.06,.30,.14),chrome if not police else blk,.028,4)
    k.box('tailp',(0,2.21,.70),(1.46,.10,.36),paint,.03); k.box('valF',(0,-2.08,.40),(1.40,.12,.18),blk,.03); k.box('valR',(0,2.18,.40),(1.4,.12,.2),blk,.03)
    pl=pm('plate',(.75,.74,.68),.4)
    for y,z in((-2.285,.47),(2.29,.70)):
        k.box('plate',(0,y,z),(.31,.008,.155),pl,.003)
        cu=bpy.data.curves.new('pt','FONT'); cu.body='N00DLE' if not police else 'POL 1CE'; cu.size=.095; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.002; o=bpy.data.objects.new('pt',cu); coll.objects.link(o); cu.materials.append(pm('platetxt',(.03,.06,.2),.4)); o.parent=root
        o.location=(0,y+(-.006 if y<0 else .006),z); o.rotation_euler=(math.pi/2,0,0 if y<0 else math.pi)
    # under, wells, wheels
    k.box('floor',(0,.1,.25),(1.50,1.74,.05),carp,.01); k.box('chassis',(0,0,.24),(1.0,4.1,.06),dark,.01); k.box('firewall',(0,-.83,.58),(1.5,.04,.70),dark,.005); k.box('engine',(0,-1.45,.55),(.9,1.15,.55),dark,.02); k.box('boot',(0,1.75,.56),(.95,.9,.68),dark,.02); k.box('shelf',(0,1.36,.90),(1.42,.42,.04),vind,.01)
    C['wheels']=[]
    for y in(-1.36,1.40):
        for s_ in(-1,1):
            e=bpy.data.objects.new('hub',None); coll.objects.link(e); e.parent=root; e.location=(s_*.715,y,.31); kk=Kit(coll,e)
            kk.lathe('tyre',[(-.09,.19),(-.10,.24),(-.098,.285),(-.08,.306),(-.045,.31),(-.043,.303),(-.037,.303),(-.035,.31),(0,.31),(.002,.303),(.008,.303),(.01,.31),(.045,.31),(.08,.306),(.098,.285),(.10,.24),(.09,.19)],rub,64)
            f=s_; kk.lathe('rim',[(f*.085,.20),(f*.095,.195),(f*.07,.175),(f*.06,.12),(f*.075,.06),(f*.09,.045),(f*.095,0)],pm('steel',(.55,.55,.56),.28,1),48)
            for i in range(12): a=i*math.pi/6; kk.box('slot',(f*.066,math.cos(a)*.145,math.sin(a)*.145),(.012,.03,.045),dark,.005,rot=(math.degrees(a)+90,0,0))
            kk.box('well',(-f*.13,0,.09),(.05,.72,.6),dark,.01).parent=root; bpy.context.view_layer.update()
            w=coll.objects[-1] if 0 else kk; 
            C['wheels'].append(e)
            for o in list(coll.objects):
                if o.name.startswith('well') and o.parent==root and o.location.length<.3: o.location=(s_*.56,y,.42)
    # interior
    dp=[(-.80,.93),(-.52,.955),(-.40,.935),(-.365,.90),(-.36,.62),(-.42,.56),(-.80,.52)]
    v=[(x,y,z) for x in(-.74,.74) for y,z in dp]; n=len(dp); k.add('dash',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],vind,bevel=.02,seg=4)
    k.box('dashstrip',(0,-.357,.875),(1.46,.012,.03),pm('wood',(.16,.07,.03),.35,0,.6),.004)
    k.box('binn',(.38,-.41,.955),(.40,.20,.09),vind,.03,4); k.box('gauges',(.38,-.306,.955),(.34,.01,.065),blk,.004)
    for i,x in enumerate((.29,.38,.47)): k.lathe('dial',[(.0,0),(.0,.026),(.004,.028)],pm('dial',(.75,.72,.6),.4,emit=.15) ,32,'y').location=(x,-.299,.955)
    C['glove']=k.box('glove',(-.40,-.352,.735),(.44,.03,.20),vin,.012,4); k.box('glovelatch',(-.40,-.333,.80),(.07,.016,.028),chrome,.006); k.box('gap',(-.40,-.358,.735),(.455,.02,.215),blk,.004)
    k.box('radio',(0,-.352,.74),(.20,.03,.07),blk,.005); 
    for x in(-.075,.075): k.lathe('knob',[(.03,0),(.03,.012),(0,.014)],chrome,20,'y').location=(x,-.34,.74)
    k.box('tape',(0,-.336,.745),(.09,.006,.018),dark,.002); k.box('vent',(0,-.355,.82),(.22,.02,.05),blk,.004)
    k.box('console',(0,-.15,.34),(.18,.55,.16),vind,.03); k.tube('shift',[(0,-.12,.40),(0,-.10,.56)],.008,chrome); k.box('shiftk',(0,-.098,.585),(.045,.045,.055),blk,.02,4)
    # steering
    sw=bpy.data.objects.new('steer',None); coll.objects.link(sw); sw.parent=root; sw.location=(.38,-.13,.86); sw.rotation_euler=(math.radians(-64),0,0); ks=Kit(coll,sw); C['steer']=sw   # local z -> toward the driver
    ks.tube('swrim',[(.185*math.cos(a),.185*math.sin(a),0) for a in np.linspace(0,2*math.pi,64,endpoint=False)],.0145,pm('swlea',(.02,.018,.017),.42,noise=.4,nscale=300),True,16)
    ks.box('swpad',(0,-.01,-.03),(.15,.11,.04),blk,.02,4)
    for a in(0,180,270): ks.tube('spoke',[(.05*math.cos(math.radians(a)),.05*math.sin(math.radians(a)),-.03),(.18*math.cos(math.radians(a)),.18*math.sin(math.radians(a)),-.002)],.011,blk)
    k.tube('column',[(.38,-.17,.835),(.38,-.45,.70)],.04,blk)
    C['keyholder']=k.lathe('ign',[(0,.0),(.0,.024),(-.004,.027),(-.03,.03)],pm('ignsteel',(.42,.41,.40),.38,.6),28,'y'); C['keyholder'].location=(.155,-.325,.72); k.box('ignb',(.155,-.35,.72),(.075,.05,.075),pm('ignp',(.12,.10,.085),.45),.012)
    ke=bpy.data.objects.new('key',None); coll.objects.link(ke); ke.parent=root; ke.location=(.155,-.325,.72); kk=Kit(coll,ke); C['key']=ke
    kk.box('blade',(0,.012,0),(.003,.03,.008),chrome,.0008); kk.lathe('bow',[(-.003,0),(-.003,.019),(.003,.019),(.003,0)],chrome,28,'x').location=(0,.044,0); kk.tube('ring',[(.0,.058+.012*math.cos(a),.012*math.sin(a)-.008) for a in np.linspace(0,6.28,24,endpoint=False)],.001,chrome,True); kk.box('fob',(0,.064,-.047),(.007,.026,.05),pm('fob',(.6,.08,.03),.5),.004)
    # seats
    for x in(.38,-.38):
        k.box('sb',(x,.27,.36),(.50,.52,.17),clo,.055,5,rot=(6,0,0)); k.box('sbk',(x,.585,.72),(.48,.13,.62),clo,.055,5,rot=(-14,0,0)); k.box('hr',(x,.70,1.09),(.27,.085,.15),clo,.035,5,rot=(-10,0,0))
        for q in(-.06,.06): k.tube('hrp',[(x+q,.66,1.0),(x+q,.695,1.09)],.006,chrome)
        for q in(-1,1): k.box('bol',(x+q*.215,.26,.41),(.075,.46,.10),vin,.035,4,rot=(6,0,0)); k.box('bol2',(x+q*.20,.545,.73),(.085,.10,.54),vin,.04,4,rot=(-14,0,0))
    k.box('rb',(0,1.03,.38),(1.36,.46,.20),clo,.06,5); k.box('rbk',(0,1.27,.67),(1.36,.15,.52),clo,.06,5,rot=(-14,0,0))
    k.box('rvm',(0,-.36,1.30),(.22,.03,.06),blk,.012); k.box('rvmg',(0,-.343,1.30),(.205,.004,.05),pm('mirrorm',(.8,.8,.8),.02,1),.002); k.tube('rvs',[(0,-.37,1.31),(0,-.36,1.375)],.007,blk)
    if police:
        k.box('lbb',(0,.35,1.45),(1.15,.26,.03),blk,.01)
        for i,(x,c) in enumerate((( .33,(1,.02,.02)),(-.33,(.03,.08,1)))): C['lb%d'%i]=(k.box('lb%d'%i,(x,.35,1.50),(.46,.24,.10),pm('lb%d'%i,c,.15,0,1,emit=1),.03,4))
        cu=bpy.data.curves.new('pol','FONT'); cu.body='POLICE'; cu.size=.22; cu.align_x='CENTER'; cu.extrude=.0015
        for s_ in(1,-1): o=bpy.data.objects.new('pol',cu); coll.objects.link(o); o.parent=root; o.location=(s_*.832,.15,.62); o.rotation_euler=(math.pi/2,0,s_*math.pi/2)
        cu.materials.append(pm('poltxt',(.01,.01,.012),.4))
    return C
