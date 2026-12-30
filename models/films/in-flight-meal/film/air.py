"""The sky over Cranberry Hills: a sky with painted clouds, the town and the sea far below, a small airline and its one airliner,
the cabin, a cockpit nose, an explosion, a big splash. Everything is made in code. Metres, Z up, people face -Y."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
V=Vector; pi=math.pi
HAZE=(.42,.60,.86)
def mesh(name,v,f,m=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,x)) for x in v],[],f)
    if smooth: me.shade_smooth()
    if m: me.materials.append(m)
    if col is not None: me.color_attributes.new('Color','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[np.asarray(col,float),np.ones(len(v))].astype(np.float32).ravel())
    return link(bpy.data.objects.new(name,me))
def painted(name,rough=.8,haze=0.,**k):
    """base colour from the Color attribute; haze: metres at which 63 percent is lost to the air"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(.8,.8,.8),rough,**k); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='Color'; L.new(a.outputs['Color'],p.inputs['Base Color'])
    if haze: airy(m,haze)
    return m
def airy(m,haze,col=HAZE):
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; o=N['Material Output']; c=N.new('ShaderNodeCameraData'); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=-1/haze; L.new(c.outputs['View Distance'],q.inputs[0]); e=N.new('ShaderNodeMath'); e.operation='EXPONENT'; L.new(q.outputs[0],e.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1; L.new(e.outputs[0],s.inputs[1])
    em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=.95; x=N.new('ShaderNodeMixShader'); L.new(s.outputs[0],x.inputs[0]); L.new(p.outputs[0],x.inputs[1]); L.new(em.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs['Surface'])
def sky(sun=(.55,-.45,.62),energy=5.2,warm=(1,.90,.74),strength=.72,dusk=0.):
    """gradient sky, brighter near the horizon, haze below it"""
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=N.new('ShaderNodeValToRGB'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.25; mr.inputs[2].default_value=1; L.new(s.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=.16; e[0].color=(.42,.60,.86,1); e[1].position=.92; e[1].color=(.030,.11,.42,1)
    for p,cc in((.205,(.72,.80,.90)),(.27,(.36,.58,.90)),(.45,(.12,.32,.76))): k=e.new(p); k.color=(*cc,1)
    L.new(r.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=strength; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
    l=bpy.data.lights.new('Sun','SUN'); l.energy=energy; l.color=warm; l.angle=.02; o=link(bpy.data.objects.new('Sun',l)); o.rotation_euler=V(sun).to_track_quat('Z','Y').to_euler(); return o
# ---------------------------------------------------------------- clouds
_im={}
def cloud_image(i):
    if i in bpy.data.images: return bpy.data.images[i]
    k=int(i[-1]); r=np.random.default_rng(40+k); W,H=512,288; y,x=np.mgrid[0:H,0:W]; X=x/W*16/9*1.; Y=y/H; h=np.zeros((H,W)); n=26
    for j in range(n):
        u=r.uniform(-1,1); cx=.89+.62*u*r.uniform(.6,1); base=.24; R=(.07+.17*(1-abs(u))**.8)*r.uniform(.7,1.15); cy=base+R*r.uniform(.4,.95)+.16*(1-abs(u))*r.uniform(0,1); d=((X-cx)**2+((Y-cy)*1.12)**2)/R**2; b=np.sqrt(np.clip(1-d,0,None))*R; h=np.maximum(h,b)
    def fbm(f0,o=5):
        out=np.zeros((H,W)); a=1
        for q in range(o):
            f=f0*2**q; g=r.normal(size=(int(f)+3,int(f*16/9)+4)); from scipy.ndimage import map_coordinates; out+=a*map_coordinates(g,[Y*f,X*f],order=3,mode='nearest'); a*=.55
        return out
    nz=fbm(7); from scipy.ndimage import gaussian_filter as G
    h=G(h,2.2)*(1+.16*nz)+.010*nz*(h>0); al=np.clip((h-.016)/.050,0,1)**1.2; al*=np.clip((Y-.20-.012*nz)/.055,0,1); al*=np.clip(np.minimum(X,1.777-X)/.08,0,1)*np.clip((1-Y)/.06,0,1)
    gy,gx=np.gradient(G(h,2.5)*300); nn=np.sqrt(gx**2+gy**2+1); lit=(-gx*-.5+-gy*.75+.55)/nn; s=np.clip(.52+.48*lit,0,1)*np.clip(.55+1.1*(Y-.2),.5,1.05); s=np.clip(G(s,.8),0,1)[:,:,None]
    c=np.array([.50,.60,.76])*(1-s)+np.array([1.,.985,.95])*s; px=np.concatenate([c,al[:,:,None]],2).astype(np.float32); im=bpy.data.images.new(i,W,H,alpha=True,float_buffer=False); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); return im
def cloud(at,size,k=0,face=None,turn=0.,a=1.):
    """a painted cloud, width `size` metres, that faces the point `face`"""
    nm=f'Cloud{k}_{a}'; m=bpy.data.materials.get(nm)
    if not m:
        m=bpy.data.materials.new(nm); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); i=N.new('ShaderNodeTexImage'); i.image=cloud_image(f'cl{k%6}'); i.extension='CLIP'; e=N.new('ShaderNodeEmission'); e.inputs[1].default_value=1.05; L.new(i.outputs[0],e.inputs[0]); tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); al=N.new('ShaderNodeMath'); al.operation='MULTIPLY'; al.inputs[1].default_value=a; L.new(i.outputs[1],al.inputs[0]); L.new(al.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs['Surface'])
    w,h=size/2,size*9/32; o=mesh('cloud',[(-w,0,-h),(w,0,-h),(w,0,h),(-w,0,h)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; o.location=at
    if face is not None: o.rotation_euler=(face@Matrix.Rotation(-pi/2,3,'X').to_quaternion()).to_euler()   # face: the camera's rotation
    return o
def clouds(items,face): return [cloud(at,s,k,face) for at,s,k in items]
# ---------------------------------------------------------------- the town and the sea
COAST=lambda y:620+70*math.sin(y/330.)+25*math.sin(y/97.+1)
def town(z=0.,seed=2,R=1500,fine=0,hills=True,dens=1.,haze=8000.):
    """streets, houses, a small downtown at the origin, trees, a beach at x of about 620 and the sea beyond it"""
    r=random.Random(seed); P=46.; bv,bf,bc=[],[],[]; V_=[];F_=[];C_=[]
    wall=[(.80,.66,.52),(.72,.40,.30),(.86,.80,.68),(.58,.66,.70),(.70,.56,.44),(.84,.60,.46),(.60,.30,.24)]; roof=[(.42,.20,.15),(.30,.30,.33),(.50,.32,.20),(.24,.28,.34),(.56,.52,.46)]
    def box(x,y,w,d,h,c,rc,gable=False,z0=0):
        k=len(V_); 
        if gable:
            q=[(x-w,y-d,z0),(x+w,y-d,z0),(x+w,y+d,z0),(x-w,y+d,z0),(x-w,y-d,h),(x+w,y-d,h),(x+w,y+d,h),(x-w,y+d,h)]; V_.extend(q); C_.extend([c]*8); F_.extend([tuple(k+i for i in f) for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]); k=len(V_); o=.7
            V_.extend([(x-w-o,y-d-o,h-.4),(x+w+o,y-d-o,h-.4),(x+w+o,y+d+o,h-.4),(x-w-o,y+d+o,h-.4),(x-w-o,y,h+d*.75),(x+w+o,y,h+d*.75)]); C_.extend([rc]*6); F_.extend([tuple(k+i for i in f) for f in((0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4))])
        else:
            V_.extend([(x-w,y-d,z0),(x+w,y-d,z0),(x+w,y+d,z0),(x-w,y+d,z0),(x-w,y-d,h),(x+w,y-d,h),(x+w,y+d,h),(x-w,y+d,h)]); C_.extend([c]*8); F_.extend([tuple(k+i for i in f) for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]); k=len(V_); V_.extend([(x-w,y-d,h),(x+w,y-d,h),(x+w,y+d,h),(x-w,y+d,h)]); C_.extend([rc]*4); F_.append((k,k+1,k+2,k+3))
    trees=[]; n=int(R/P)
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x,y=i*P,j*P; q=math.hypot(x,y)
            if q>R or x>COAST(y)-70: continue
            core=math.exp(-(q/260)**2); park=r.random()<.07 and core<.5
            for a in(-1,1):
                for b in(-1,1):
                    cx,cy=x+a*9.6,y+b*9.6
                    if park or r.random()>dens*(.95-.35*min(1,q/R)): trees+= [(cx+r.uniform(-7,7),cy+r.uniform(-7,7),r.uniform(2.6,5.)) for _ in range(4)]; continue
                    if core>.35 and r.random()<core: h=14+r.random()**1.6*88*core; w=r.uniform(6.6,8.6); box(cx,cy,w,r.uniform(6.6,8.6),h,r.choice(wall+[(.46,.56,.64),(.62,.68,.74)]),r.choice(roof[1:])); box(cx+r.uniform(-3,3),cy+r.uniform(-3,3),1.6,1.2,h+2,(.55,.55,.56),(.4,.4,.42),z0=h)
                    else: h=r.uniform(4.5,9); box(cx,cy,r.uniform(4.6,7.4),r.uniform(4.2,6.6),h,r.choice(wall),r.choice(roof),r.random()<.75)
                    if r.random()<.5: trees.append((x+a*18.6,cy+r.uniform(-6,6),r.uniform(2,3.6)))
    M=painted('TownWalls',.85,haze); t=M.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); oc=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(oc.outputs['Object'],s.inputs[0]); nn=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],nn.inputs[0])
    def ma(op,a,b=0.,c=None): x=N.new('ShaderNodeMath'); x.operation=op; [L.new(v,x.inputs[i]) if hasattr(v,'links') else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((a,b)+((c,) if c is not None else ()))]; return x.outputs[0]
    win=ma('MULTIPLY',ma('GREATER_THAN',ma('FRACT',ma('DIVIDE',ma('ADD',s.outputs[0],s.outputs[1]),2.6)),.45),ma('GREATER_THAN',ma('FRACT',ma('DIVIDE',s.outputs[2],3.4)),.42)); win=ma('MULTIPLY',win,ma('LESS_THAN',ma('ABSOLUTE',nn.outputs[2]),.3)); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; at=[n_ for n_ in N if n_.type=='ATTRIBUTE'][0]; L.new(win,x.inputs[0]); L.new(at.outputs['Color'],x.inputs[6]); x.inputs[7].default_value=(.10,.15,.20,1); L.new(x.outputs[2],p.inputs['Base Color']); L.new(ma('SUBTRACT',.85,ma('MULTIPLY',win,.6)),p.inputs['Roughness'])
    o=mesh('town',V_,F_,M,False,C_); o.location.z=z
    # trees: low blobs
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); b=bpy.context.object; bvx=np.array([v.co for v in b.data.vertices]); bfx=[list(q.vertices) for q in b.data.polygons]; bpy.data.objects.remove(b)
    if not fine: bvx=np.array([(1,0,-.2),(-.5,.87,-.2),(-.5,-.87,-.2),(0,0,1)]); bfx=[[0,1,3],[1,2,3],[2,0,3]]
    TV=[];TF=[];TC=[]; rn=np.random.default_rng(5)
    for x,y,s_ in trees: k=len(TV); TV+= (bvx*[s_,s_,s_*1.1]*rn.uniform(.85,1.15,(len(bvx),1))+[x,y,s_*.95]).tolist(); TF+=[[k+q for q in f] for f in bfx]; c=np.array([.12,.24,.07])*rn.uniform(.7,1.4)+[rn.uniform(0,.06),0,0]; TC+=[c]*len(bvx)
    o=mesh('trees',TV,TF,painted('TownTrees',.95,haze),True,TC); o.location.z=z
    # ground: grass with streets painted by position
    G=mat('TownGround',(.30,.38,.18),.95); t=G.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Object'],s.inputs[0])
    rd=lambda a:ma('LESS_THAN',ma('ABSOLUTE',ma('SUBTRACT',ma('FRACT',ma('ADD',ma('DIVIDE',a,P),0.)),.5)),.095); road=ma('MULTIPLY',ma('MAXIMUM',rd(s.outputs[0]),rd(s.outputs[1])),ma('LESS_THAN',ma('ADD',ma('MULTIPLY',s.outputs[0],s.outputs[0]),ma('MULTIPLY',s.outputs[1],s.outputs[1])),(R+20)**2)); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.02; nz.inputs['Detail'].default_value=6; L.new(g.outputs['Object'],nz.inputs[0]); cr=N.new('ShaderNodeValToRGB'); L.new(nz.outputs[0],cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=.35; e[0].color=(.10,.20,.045,1); e[1].position=.65; e[1].color=(.30,.36,.10,1); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(road,x.inputs[0]); L.new(cr.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.27,.27,.28,1)
    # sand near the coast
    cx=N.new('ShaderNodeAttribute'); cx.attribute_name='sand'; x2=N.new('ShaderNodeMix'); x2.data_type='RGBA'; L.new(cx.outputs['Fac'],x2.inputs[0]); L.new(x.outputs[2],x2.inputs[6]); x2.inputs[7].default_value=(.82,.70,.48,1); L.new(x2.outputs[2],p.inputs['Base Color']); airy(G,haze)
    ys=np.r_[-14000,np.linspace(-6000,6000,121),14000]; vs=[];fs=[];sd=[]
    for y in ys:
        c=COAST(y); 
        for x_,q,dz in((-14000,0,0),(c-62,0,0),(c-52,1,0),(c-8,1,-.4),(c+14,1,-3)): vs.append((x_,y,dz)); sd.append(q)
    for i in range(len(ys)-1):
        for k in range(4): a=i*5+k; fs.append((a,a+1,a+6,a+5))
    o=mesh('ground',vs,fs,G,True); o.data.attributes.new('sand','FLOAT','POINT').data.foreach_set('value',np.array(sd,np.float32)); o.location.z=z-.02
    sea(z-1.5,haze)
    if not hills: return
    H=[];HF=[];HC=[]; na,nr=120,9        # hills behind the town
    for i in range(na+1):
        a=math.radians(78+204*i/na)
        for k in range(nr): q=k/(nr-1); R_=1750+2600*q; h=(math.sin(pi*min(1,q*1.15))**1.3)*(150+90*math.sin(a*7)+70*math.sin(a*13+1)+50*math.sin(a*23+q*5))*(.35+.65*min(1,abs(a-math.radians(78))*3)); H.append((R_*math.cos(a),R_*math.sin(a),max(-2,h))); g=.8+.3*math.sin(a*31+q*9); HC.append((.12*g,.22*g,.075*g))
    HF=[(i*nr+k,(i+1)*nr+k,(i+1)*nr+k+1,i*nr+k+1) for i in range(na) for k in range(nr-1)]; o=mesh('hills',H,HF,painted('TownHills',.95,haze),True,HC); o.location.z=z
def sea(z=0.,haze=8000.,scale=.05,x0=520,strength=.55,deep=(.010,.095,.17)):
    m=mat('Sea',deep,.13); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=5; n.name='waves'; mp=N.new('ShaderNodeMapping'); mp.name='drift'; mp.inputs['Scale'].default_value=(1,.45,1); L.new(g.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=.12/scale; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); airy(m,haze)
    return mesh('sea',[(x0,-9000,z),(9000,-9000,z),(9000,9000,z),(x0,9000,z)],[(0,1,2,3)],m,False)
# ---------------------------------------------------------------- the airliner. nose at the origin pointing -Y, axis at z=0
def text(s,size,m,ext=.004):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; f='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; c.font=bpy.data.fonts.load(f,check_existing=True); o=link(bpy.data.objects.new('t',c)); c.materials.append(m); return o
LEN=31.; RAD=2.05
def section(y):
    """radius and height of the fuselage's middle at y metres from the nose"""
    u=y/LEN
    if y<5.2: q=1-(1-y/5.2)**2; r=RAD*max(0,q)**.56; z=-.42*(1-y/5.2)**1.6
    elif u>.66: q=(u-.66)/.34; r=RAD*(1-q**1.7*.90); z=.95*q**1.6
    else: r,z=RAD,0.
    return r,z
def airliner(glass=True):
    e=link(bpy.data.objects.new('plane',None)); e.rotation_mode='QUATERNION'; white=painted('PlanePaint',.28,Coat_Weight=.6); red=mat('PlaneRed',(.55,.018,.045),.3,Coat_Weight=.5); grey=mat('PlaneGrey',(.52,.55,.59),.35,.4); dark=mat('PlaneDark',(.012,.014,.018),.12,Coat_Weight=1.); O=[]
    ys=np.r_[np.linspace(0.02,1,9)**1.6*5.2,np.linspace(5.7,LEN*.66,18),np.linspace(LEN*.68,LEN,16)]; n=96; P=[];C=[]
    for y in ys:
        r,z=section(y)
        for j in range(n):
            a=2*pi*j/n; x,h=r*math.cos(a),r*math.sin(a); P.append((x,y,z+h)); hh=math.sin(a); c=(.90,.90,.88)
            if hh<-.42: c=(.55,.018,.045)
            elif hh<-.30: c=(.95,.62,.10)
            C.append(c)
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(ys)-1) for j in range(n)]+[tuple(range(n))]; O.append(mesh('fus',P,F,white,True,C))
    for sx in(-1,1):        # passenger windows and doors
        for k in range(26):
            y=6.2+k*.62
            if 13.6<y<14.4: continue
            r,z=section(y); a=.17; x=sx*(r*math.cos(a)+.006); O.append(prim('box',V((x,y,z+r*math.sin(a))),(.03,.27,.40),dark,(0,-sx*a,0),.012))
        def surf(root,tip,y0,y1,cr,ct,z0,z1,th,m,sweep=0):
            pts=[]
            for u in(0,1): 
                x=root+(tip-root)*u; c=cr+(ct-cr)*u; y=y0+(y1-y0)*u; zz=z0+(z1-z0)*u; t=th*(1-.6*u)
                for q,h in((0,0),(.08,.5),(.3,1),(.65,.7),(1,0),(.65,-.35),(.3,-.45),(.08,-.3)): pts.append((sx*x,y+c*q,zz+h*t))
            f=[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[tuple(range(8)),tuple(range(8,16))]; o=mesh('wing',pts,f,m,True); o.data.set_sharp_from_angle(angle=math.radians(40)); return o
        O.append(surf(1.6,15.2,11.2,17.6,6.2,1.7,-1.0,.15,.42,grey)); O.append(surf(15.1,15.5,17.6,18.4,1.7,.8,.15,1.5,.10,red)); O.append(surf(.5,5.6,26.2,29.0,3.0,1.2,1.0,1.4,.2,grey))
        # engines
        pr=[(.80,-.05),(.98,.25),(1.04,.9),(1.0,2.0),(.74,3.1),(.50,3.4)]; q=[(r*math.cos(2*pi*j/28),y,r*math.sin(2*pi*j/28)) for r,y in pr for j in range(28)]; f=[(i*28+j,(i+1)*28+j,(i+1)*28+(j+1)%28,i*28+(j+1)%28) for i in range(5) for j in range(28)]; o=mesh('eng',q,f,red,True); o.location=(sx*5.3,10.6,-1.75); bpy.context.view_layer.update(); O.append(o)
        o=prim('cyl',V((sx*5.3,10.95,-1.75)),(1.75,1.75,.05),dark,(pi/2,0,0),0,28); O.append(o); O.append(prim('sph',V((sx*5.3,10.80,-1.75)),(.5,.7,.5),grey,bevel=0)); O.append(prim('box',V((sx*5.3,12.6,-.8)),(.16,2.2,.7),grey,(.2,0,0),.03))
    fin=[(0,25.2,2.0),(0,29.8,7.6),(0,31.6,7.6),(0,31.0,1.7)]; O.append(mesh('fin',[(sx*.14*(1 if i in(0,3) else .4),y,z) for sx in(-1,1) for i,(x,y,z) in enumerate(fin)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],red,False))
    for sx in(-1,1):
        t=text('CRANBERRY AIR',1.12,red,.005); t.data.offset=0; t.matrix_world=Matrix.Translation((sx*(RAD+.012)*math.cos(.50),10.4,RAD*math.sin(.50)+.02))@Matrix.Rotation(sx*pi/2,4,'Z')@Matrix.Rotation(pi/2-.50,4,'X'); bpy.context.view_layer.update(); O.append(t)
    # windscreen: panes laid on the nose
    for sx in(-1,1):
        for a0,a1,y0,y1 in((.02,.60,1.45,2.35),(.66,1.12,1.75,2.7)):
            p=[]; k=8
            for i in range(k+1):
                for j in range(k+1): a=a0+(a1-a0)*j/k; y=y0+(y1-y0)*i/k+.10*j/k; r,z=section(y); th=pi/2-sx*a; p.append(((r+.012)*math.cos(th),y,z+(r+.012)*math.sin(th)))
            O.append(mesh('pane',p,[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(k) for j in range(k)],dark,True))
    for o in O:
        if o.parent is None: o.parent=e
    return e
def cabin(rows=4,extra=()):
    """a stretch of cabin: aisle along Y at x=0, seats face -Y, camera ahead of them looking +Y"""
    wall=mat('CabWall',(.80,.80,.77),.55); seat=mat('CabSeat',(.10,.16,.36),.85,Sheen_Weight=.4); head=mat('CabHead',(.80,.78,.74),.8); arm=mat('CabArm',(.10,.10,.11),.5); fl=mat('CabFloor',(.16,.17,.22),.95); lit=mat('CabLight',(1,.95,.86),.5,emit=3.2); win=mat('CabSky',(.45,.68,1.),.5,emit=1.7); fr=mat('CabFrame',(.70,.70,.68),.4)
    R=1.95; P=[];n=26; y0,y1=-3.4,rows*.95+2.
    for y in(y0,y1):
        for j in range(n+1): a=-.45+(pi+.9)*j/n; P.append((R*math.cos(a),y,.95+R*math.sin(a)*.92))
    mesh('shell',P,[(j,j+1,n+2+j,n+1+j) for j in range(n)],wall)
    prim('box',V((0,(y0+y1)/2,-.03)),(4,y1-y0,.06),fl,bevel=0); prim('box',V((0,y1,1.2)),(4,.05,3.6),mat('CabCurtain',(.42,.02,.05),.9),bevel=0)
    for sx in(-1,1):
        prim('box',V((sx*1.20,(y0+y1)/2,2.08)),(.80,y1-y0,.40),wall,(0,sx*.18,0),.10); prim('box',V((sx*.62,(y0+y1)/2,2.24)),(.10,y1-y0,.03),lit,bevel=.01)
        for i in range(int((y1-y0)/.62)):
            y=y0+.35+.62*i; prim('box',V((sx*1.845,y,1.26)),(.05,.34,.46),fr,(0,-sx*.13,0),.10); prim('box',V((sx*1.822,y,1.26)),(.04,.25,.36),win,(0,-sx*.13,0),.09)
        for r in range(rows):
            y=.95*r
            for x in(.62,1.18): seatobj((sx*x,y,0),seat,head,arm)
    for x,y in((.0,-.6),(.0,1.6)):
        l=bpy.data.lights.new('cab','AREA'); l.energy=38; l.size=1.4; l.color=(1,.95,.88); o=link(bpy.data.objects.new('cab',l)); o.location=(x,y,2.5)
def seatobj(at,seat=None,head=None,arm=None,yaw=0.):
    import props as K
    if seat is None: seat=mat('CabSeat',(.10,.16,.36),.85,Sheen_Weight=.4); head=mat('CabHead',(.80,.78,.74),.8); arm=mat('CabArm',(.10,.10,.11),.5)
    me=bpy.data.meshes.get('seat')
    if me: o=link(bpy.data.objects.new('seat',me))
    else:
        L=[prim('box',V((0,-.04,.43)),(.46,.48,.15),seat,(-.05,0,0),.05),prim('box',V((0,.26,.80)),(.46,.13,.76),seat,(-.16,0,0),.055),prim('box',V((0,.255,1.10)),(.30,.10,.20),head,(-.16,0,0),.03)]+[prim('box',V((sx*.255,.03,.64)),(.05,.40,.05),arm,bevel=.02) for sx in(-1,1)]+[prim('box',V((sx*.18,0,.20)),(.04,.40,.36),arm,bevel=.01) for sx in(-1,1)]
        o=K.join(L,'seat'); o.data.name='seat'
    o.location=at; o.rotation_euler=(0,0,yaw); return o
def trolley():
    """the drinks trolley: 30 cm wide, faces -Y, stands on z=0"""
    import props as K
    al=mat('TrolleyAl',(.72,.74,.77),.3,.7); red=mat('TrolleyRed',(.50,.02,.05),.4); wh=mat('TrolleyWhite',(.85,.85,.82),.5); L=[prim('box',V((0,0,.56)),(.34,.62,.90),al,bevel=.02),prim('box',V((0,0,1.02)),(.36,.66,.03),wh,bevel=.01),prim('box',V((0,-.316,.60)),(.30,.012,.66),red,bevel=.004)]+[prim('cyl',V((sx*.12,sy*.24,.055)),(.10,.10,.04),mat('TrolleyWheel',(.02,.02,.02),.6),(0,pi/2,0),.004) for sx in(-1,1) for sy in(-1,1)]+[prim('cyl',V((sx*.12,sy,1.12)),(.07,.07,.17),c,bevel=.008) for sx,sy,c in((-1,.1,mat('Juice',(.90,.42,.05),.3)),(0,.2,mat('Cola',(.10,.03,.02),.2)),(1,.12,wh))]+[prim('box',V((x,-.14,1.07)),(.13,.20,.05),mat('MealBox',(.85,.75,.55),.7),(0,0,.1),.01) for x in(-.08,.09)]
    t=text('CRANBERRY AIR',.034,wh,.001); t.matrix_world=Matrix.Translation((0,-.326,.78))@Matrix.Rotation(pi/2,4,'X'); bpy.context.view_layer.update(); return K.join(L+[t],'trolley')
# ---------------------------------------------------------------- bang
def fire_mat(i):
    m=bpy.data.materials.new(f'Fire{i}'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.name='roll'; mp.inputs[1].default_value=(i*3.1,i*1.7,0); L.new(c.outputs['Object'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.9; n.inputs['Detail'].default_value=6; n.inputs['Roughness'].default_value=.62; L.new(mp.outputs[0],n.inputs[0]); h=N.new('ShaderNodeValue'); h.name='heat'; a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(n.outputs[0],a.inputs[0]); L.new(h.outputs[0],a.inputs[1]); r=N.new('ShaderNodeValToRGB'); L.new(a.outputs[0],r.inputs[0]); q=r.color_ramp.elements; q[0].position=.30; q[0].color=(.045,.035,.035,1); q[1].position=.98; q[1].color=(1.,.90,.55,1)
    for p,cc in((.44,(.10,.055,.04)),(.55,(.62,.045,.002)),(.72,(1.,.22,.004)),(.88,(1.,.52,.04))): k=q.new(p); k.color=(*cc,1)
    L.new(r.outputs[0],e.inputs[0]); s=N.new('ShaderNodeMapRange'); s.inputs[1].default_value=.42; s.inputs[2].default_value=.9; s.inputs[3].default_value=.8; s.inputs[4].default_value=2.8; L.new(a.outputs[0],s.inputs[0]); L.new(s.outputs[0],e.inputs[1])
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.25; tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); fa=N.new('ShaderNodeValue'); fa.name='gone'; g=N.new('ShaderNodeMath'); g.operation='SUBTRACT'; g.use_clamp=True; mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY_ADD'; L.new(lw.outputs[1],mm.inputs[0]); mm.inputs[1].default_value=-1.5; mm.inputs[2].default_value=1.75; L.new(mm.outputs[0],g.inputs[0]); L.new(fa.outputs[0],g.inputs[1]); L.new(g.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs['Surface']); return m
def boom(at,t0,fr,T,size=10.,n=15,seed=1,slow=1.,cool=1.):
    """a fireball that rolls up into dark smoke, and pieces of airliner"""
    r=random.Random(seed); at=V(at); g=mat('Lump',(1,1,1)); base=bpy.data.meshes.get('fireball')
    if not base:
        from mathutils import noise
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); o=bpy.context.object; base=o.data; base.name='fireball'
        for v in base.vertices: v.co*=1+.22*noise.fractal(v.co*1.7,.8,2,4)+.10*abs(noise.noise(v.co*4))
        base.shade_smooth(); bpy.data.objects.remove(o)
    for i in range(n):
        o=link(bpy.data.objects.new('fire',base.copy())); m=fire_mat(i+seed*20); o.data.materials.append(m); nd=m.node_tree.nodes; d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(.1,.8))).normalized()*(r.uniform(.2,1.) if i else 0); s=r.uniform(.34,.60) if i else .75; dl=r.uniform(0,.12)*(i>3); w=[r.uniform(-.8,.8) for _ in range(3)]; o.rotation_euler=[r.uniform(0,6) for _ in range(3)]; ro=list(o.rotation_euler); o.visible_shadow=False
        for f in fr:
            t=(T(f)-t0-dl)*slow; on=t>=0; tt=max(0,t); e=1-math.exp(-tt*5.5); o.location=at+d*size*(.80*e+.10*tt)+V((0,0,.05*size*tt*tt)); o.scale=(max(.001,size*s*(.25+.75*e+.10*tt)),)*3; o.rotation_euler=[a+b*tt for a,b in zip(ro,w)]; o.hide_render=not on
            for p in('location','scale','rotation_euler','hide_render'): o.keyframe_insert(p,frame=f)
            for k,v in(('heat',.40-.62*min(1.4,tt*cool)),('gone',max(0,(tt*cool-1.1)*.9))): q=nd[k].outputs[0]; q.default_value=v; q.keyframe_insert('default_value',frame=f)
    l=bpy.data.lights.new('Boom','POINT'); l.color=(1,.55,.2); l.shadow_soft_size=size*.2; q=link(bpy.data.objects.new('Boom',l)); q.location=at
    for f in fr: t=(T(f)-t0)*slow; l.energy=9000*size*size/25*math.exp(-t*3.2) if t>=0 else 0; l.keyframe_insert('energy',frame=f)
def debris(at,t0,fr,T,n=40,speed=16.,seed=3,fall=6.,size=1.,rise=0.):
    r=random.Random(seed); ms=[painted('PlanePaint',.28),mat('PlaneRed',(.55,.018,.045),.3),mat('PlaneGrey',(.52,.55,.59),.35,.4),mat('Case1',(.28,.13,.06),.5),mat('Case2',(.05,.22,.26),.5),mat('Case3',(.62,.42,.06),.5)]
    for i in range(n):
        k=i%7; s=[r.uniform(.3,1.5)*size,r.uniform(.2,1.1)*size,.06*size] if k<4 else [.62,.24,.42]; o=prim('box',V((0,0,0)),s,ms[k%3] if k<4 else ms[k-1],bevel=.03 if k>3 else 0)
        if k<4 and k%3==0: o.data.color_attributes.new('Color','FLOAT_COLOR','POINT').data.foreach_set('color',[.9,.9,.88,1]*len(o.data.vertices))
        d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8))).normalized()*r.uniform(.35,1.)*speed; w=V([r.uniform(-7,7) for _ in range(3)])
        for f in fr:
            t=T(f)-t0; tt=max(0,t); o.location=V(at)+d*(1-math.exp(-1.3*tt))/1.3+V((0,0,-fall*tt*tt*.5+rise*tt)); o.rotation_euler=w*tt; o.hide_render=t<0
            for p in('location','rotation_euler','hide_render'): o.keyframe_insert(p,frame=f)
def splash(at,t0,fr,T,size=12.,n=460,seed=2,slow=.75):
    """a crown of water: many drops, foam in the middle, a ring that runs out"""
    r=random.Random(seed); w=mat('Spray',(.90,.95,1.),.35,Subsurface_Weight=.3); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); b=bpy.context.object; me=b.data; me.materials.append(w); me.shade_smooth(); bpy.data.objects.remove(b); at=V(at)
    for i in range(n):
        o=link(bpy.data.objects.new('drop',me)); a=r.uniform(0,2*pi); k=r.random(); rad=size*.42*math.sqrt(k); vz=size*r.uniform(.25,1.)*(2.1-1.3*k)*(1+.25*math.sin(a*5)); vr=size*(.12+.95*k)*r.uniform(.6,1.1); s=size*(.008+.034*r.random()**2); dl=r.uniform(0,.16)
        for f in fr:
            t=(T(f)-t0-dl)*slow; tt=max(0,t); z=vz*tt-.5*9.8*1.25*tt*tt; p=at+V((math.cos(a)*(rad+vr*tt),math.sin(a)*(rad+vr*tt),z)); on=t>=0 and z>-1; o.location=p; st=1+.05*abs(vz-12*tt); o.scale=(s,s,s*min(2.4,st)) if on else (0,0,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
    for i in range(3):
        R=[];n_=72
        for j in range(n_):
            a=2*pi*j/n_
            for q,h in((.86,0),(.95,.05),(1.,.075),(1.05,.04),(1.14,0)): R.append((q*math.cos(a),q*math.sin(a),h*(1+.4*math.sin(a*7+i)+.3*math.sin(a*13))))
        o=mesh('ring',R,[(j*5+k,((j+1)%n_)*5+k,((j+1)%n_)*5+k+1,j*5+k+1) for j in range(n_) for k in range(4)],w); o.location=at
        for f in fr: t=(T(f)-t0-.25*i)*slow; tt=max(0,t); e=size*(.3+.9*tt**.8); o.scale=(e,e,max(.001,size*1.3*math.exp(-tt*1.3))) if t>=0 else (0,0,0); o.keyframe_insert('scale',frame=f)

def puff_mat(i,col,emit=.55):
    m=bpy.data.materials.new(f'Puff{i}'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=1; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit; p.inputs['Specular IOR Level'].default_value=0
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.8; n.inputs['Detail'].default_value=4; mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(i*2.3,i*1.1,0); L.new(c.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0])
    fa=N.new('ShaderNodeValue'); fa.name='gone'; a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; L.new(lw.outputs[1],a.inputs[0]); a.inputs[1].default_value=-2.3; a.inputs[2].default_value=1.75; b=N.new('ShaderNodeMath'); b.operation='MULTIPLY_ADD'; L.new(n.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.4; L.new(a.outputs[0],b.inputs[2]); d=N.new('ShaderNodeMath'); d.operation='SUBTRACT'; d.use_clamp=True; L.new(b.outputs[0],d.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='ADD'; q.inputs[1].default_value=.7; L.new(fa.outputs[0],q.inputs[0]); L.new(q.outputs[0],d.inputs[1])
    tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(d.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(p.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs['Surface']); return m
_pn=[0]
def lump():
    b=bpy.data.meshes.get('lump')
    if b: return b
    from mathutils import noise
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; b=o.data; b.name='lump'
    for v in b.vertices: v.co*=1+.16*noise.noise(v.co*1.6)+.10*abs(noise.noise(v.co*3.4))
    b.shade_smooth(); bpy.data.objects.remove(o); return b
def ball(col,emit=.55):
    _pn[0]+=1; o=link(bpy.data.objects.new('puff',lump().copy())); m=puff_mat(_pn[0],col,emit); o.data.materials.append(m); o.visible_shadow=False; o.visible_diffuse=False; return o,m.node_tree.nodes['gone'].outputs[0]
def setball(o,g,f,at,r,gone,on=True,top=1.4):
    o.location=at; o.scale=(max(r,1e-3),)*3; o.hide_render=not on or gone>=top; g.default_value=gone; g.keyframe_insert('default_value',frame=f); [o.keyframe_insert(p,frame=f) for p in('location','scale','hide_render')]
PASTEL=((1.,.74,.84),(1.,.98,.95),(.98,.86,.62),(.80,.86,1.))
def poof(at,t0,fr,T,size=1.,seed=0,slow=1.,n=11):
    """a burst of magic smoke"""
    r=random.Random(seed+5); at=V(at)
    for i in range(n):
        o,g=ball(PASTEL[(i+seed)%4],.42); d=V((r.gauss(0,1),r.gauss(-.3,.8),r.gauss(.15,.9))).normalized()*(r.uniform(.35,.75) if i else 0); s=r.uniform(.40,.62) if i else .80; dl=.015*i; o.rotation_euler=[r.uniform(0,6) for _ in range(3)]
        for f in fr: t=(T(f)-t0)*slow; tt=max(0,t-dl*.5); e=1-math.exp(-tt*10); setball(o,g,f,at+d*size*(.25+.75*e+.22*tt)+V((0,0,.25*size*tt)),size*s*(.35+.65*e+.20*tt),max(0,(tt-.12)*(1.75+.08*(i%5)))**1.15,t>=0)
    l=bpy.data.lights.new('Flash','POINT'); l.color=(1,.85,.8); l.shadow_soft_size=.25*size; q=link(bpy.data.objects.new('Flash',l)); q.location=at
    for f in fr: t=(T(f)-t0)*slow; l.energy=260*size*size*math.exp(-t*11) if t>=0 else 0; l.keyframe_insert('energy',frame=f)
