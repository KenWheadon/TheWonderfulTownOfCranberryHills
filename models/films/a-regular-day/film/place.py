"""The koi garden with its house, the country road, and the market street."""
from base import *
import sea
def nz(x,y,s=0): return math.sin(x*.9+s)*.5+math.sin(y*1.1+s*2+x*.3)*.35+math.sin(x*2.3-y*1.7+s)*.2
# ---------------------------------------------------------------- pond outline
def pond_r(a): return 1+.13*math.sin(2*a+.6)+.10*math.sin(3*a+2)+.05*math.sin(5*a)
PX,PY=6.0,4.0
def pond_d(x,y):
    """<1 inside the pond"""
    a=math.atan2(y/PY,x/PX); return math.hypot(x/PX,y/PY)/pond_r(a)
def shore(a,k=1.): r=pond_r(a)*k; return PX*r*math.cos(a),PY*r*math.sin(a)
def height(x,y):
    d=pond_d(x,y); h=.05*nz(x*.5,y*.5)*min(1,max(0,d-1.1)*2)
    if d<1.12: h=-.85+.85*sm((d-.72)/.36)
    if y>7.2: h*=1-sm((y-7.2)/.6)
    return h+(.06*max(0,-y-7) if y<-7 else 0)
def ground(m,n=150,size=60):
    v=[];f=[]; k=lambda i:math.copysign(abs(2*i/n-1)**1.9,2*i/n-1)*size/2
    for i in range(n+1):
        for j in range(n+1): x,y=k(i),k(j); v.append((x,y,height(x,y)))
    for i in range(n):
        for j in range(n): f.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
    return mesh('ground',v,f,m)
def ground_mat():
    m=texmat('Moss','leafy_grass',2.4,(.62,.80,.42),bump=1.4,sat=.9); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; base=p.inputs['Base Color'].links[0].from_socket
    g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.10; r.inputs[2].default_value=-.26; L.new(s.outputs[2],r.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[0],mx.inputs[0]); L.new(base,mx.inputs[6]); mx.inputs[7].default_value=(.030,.040,.022,1); L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Specular IOR Level'].default_value=.25; return m
def water(z=-.14,size=(7.6,5.4),tint=(.55,.72,.62),ripple=None,wave=1.,fps=24,fr=()):
    """clear water: sees through when looked down on, mirrors at a glance. ripple=[(x,y,t0)]"""
    n=2; o=mesh('water',[(-size[0],-size[1],z),(size[0],-size[1],z),(size[0],size[1],z),(-size[0],size[1],z)],[(0,1,2,3)]); m=bpy.data.materials.new('Water'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); out=N.new('ShaderNodeOutputMaterial')
    tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); gl=N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03; fr_=N.new('ShaderNodeFresnel'); fr_.inputs[0].default_value=1.33; mx=N.new('ShaderNodeMixShader'); L.new(fr_.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(gl.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    g=N.new('ShaderNodeNewGeometry'); tm=N.new('ShaderNodeValue'); dr=tm.outputs[0].driver_add('default_value').driver; dr.expression=f'frame/{fps}'; cb=N.new('ShaderNodeCombineXYZ'); L.new(tm.outputs[0],cb.inputs[2]); ad=N.new('ShaderNodeVectorMath'); L.new(g.outputs['Position'],ad.inputs[0]); L.new(cb.outputs[0],ad.inputs[1])
    a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=2.2; a.inputs['Detail'].default_value=3; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1.6,.28); L.new(ad.outputs[0],mp.inputs[0]); L.new(mp.outputs[0],a.inputs[0]); h=a.outputs[0]
    for x,y,t0 in ripple or []:
        sb=N.new('ShaderNodeVectorMath'); sb.operation='SUBTRACT'; sb.inputs[1].default_value=(x,y,z); L.new(g.outputs['Position'],sb.inputs[0]); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(sb.outputs[0],ln.inputs[0])
        def M(op,p,q):
            k=N.new('ShaderNodeMath'); k.operation=op
            for i,s in enumerate((p,q)):
                if s is None: continue
                if hasattr(s,'links'): L.new(s,k.inputs[i])
                else: k.inputs[i].default_value=s
            return k.outputs[0]
        age=M('MAXIMUM',M('SUBTRACT',tm.outputs[0],t0),0.); front=M('SUBTRACT',ln.outputs['Value'],M('MULTIPLY',age,.75)); env=M('EXPONENT',M('MULTIPLY',M('MULTIPLY',front,front),-9.),None); w=M('MULTIPLY',M('SINE',M('MULTIPLY',front,38.),None),env); amp=M('MULTIPLY',M('MULTIPLY',M('EXPONENT',M('MULTIPLY',age,-.9),None),M('MINIMUM',M('MULTIPLY',age,8.),1.)),2.2); h=M('ADD',h,M('MULTIPLY',w,amp))
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.10*wave; b.inputs['Distance'].default_value=.05; L.new(h,b.inputs['Height']); L.new(b.outputs[0],gl.inputs['Normal']); L.new(b.outputs[0],fr_.inputs['Normal']); o.data.materials.append(m); return o
# ---------------------------------------------------------------- mist
def fog(at,w,h,a=.5,col=(.86,.88,.90),seed=0,turn=0,drift=(.10,.02),scale=.35,flat=False,power=1.,fps=24,soft=.35,emit=1.,base=0):
    """a soft drifting sheet of mist, upright (or lying flat)"""
    q=[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)] if not flat else [(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]
    o=mesh('fog',q,[(0,1,2,3)]); uv=o.data.uv_layers.new(); 
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    o.location=at; o.rotation_euler=(0,0,math.radians(turn)); m=bpy.data.materials.new('Fog'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=emit; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(tr.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['UV'],s.inputs[0]); mp=N.new('ShaderNodeMapping'); L.new(c.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1,1,1.7)
    for i,v in enumerate(drift): d=mp.inputs['Location'].driver_add('default_value',(0,1 if flat else 2)[i]).driver; d.expression=f'{seed*7.3}+frame/{fps}*{-v}'
    d=mp.inputs['Location'].driver_add('default_value',2 if flat else 1).driver; d.expression=f'{seed*3.1}+frame/{fps}*.05'
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=5; n.inputs['Roughness'].default_value=.55; n.inputs['Distortion'].default_value=.6; L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.5-soft; r.inputs[2].default_value=.5+soft; L.new(n.outputs[0],r.inputs[0])
    def ramp(sock,lo,hi):
        k=N.new('ShaderNodeMapRange'); k.interpolation_type='SMOOTHSTEP'; k.inputs[1].default_value=lo; k.inputs[2].default_value=hi; L.new(sock,k.inputs[0]); return k.outputs[0]
    def mul(x,y):
        k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; L.new(x,k.inputs[0]); 
        if hasattr(y,'links'): L.new(y,k.inputs[1])
        else: k.inputs[1].default_value=y
        return k.outputs[0]
    f=mul(r.outputs[0],a); f=mul(f,ramp(s.outputs[0],0,.18)); f=mul(f,ramp(s.outputs[0],1,.82)); f=mul(f,ramp(s.outputs[1],1,.15 if not flat else .75)); 
    if not flat and base: f=mul(f,ramp(s.outputs[1],0,base))

    if flat: f=mul(f,ramp(s.outputs[1],0,.25))
    lp=N.new('ShaderNodeLightPath'); f2=mul(f,1.); iv=N.new('ShaderNodeMath'); iv.operation='MAXIMUM'; L.new(lp.outputs['Is Camera Ray'],iv.inputs[0]); L.new(lp.outputs['Is Glossy Ray'],iv.inputs[1]); L.new(mul(f2,iv.outputs[0]),mx.inputs[0]); m.cycles.emission_sampling='NONE'; o.visible_shadow=False; o.data.materials.append(m); return o
# ---------------------------------------------------------------- planting
FLORA=HERE+'/flora.blend'
def flora(names):
    """heavy plants are kept in one .blend and appended by name"""
    if not os.path.exists(FLORA):
        raise SystemExit('run make_flora.py first')
    have={o.name.split('.')[0]:o for o in bpy.data.objects if o.name.startswith('fl_')}; need=[n for n in names if n not in have]
    if need:
        with bpy.data.libraries.load(FLORA) as (a,b): b.objects=[n for n in a.objects if n in need]
        for o in b.objects: have[o.name.split('.')[0]]=o
    return [have[n] for n in names]
def bamboo_kinds(k=3):
    g=mat('Culm',(.16,.27,.07),.32); lf=mat('BambooLeaf',(.13,.26,.045),.5,Subsurface_Weight=.0); t=lf.node_tree; N,L=t.nodes,t.links; ob=N.new('ShaderNodeObjectInfo'); tl=N.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.30,.45,.08,1); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.4; L.new(N['Principled BSDF'].outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0]); out=[]
    for q in range(k):
        r=random.Random(q); V=[];F=[];M=[]; H=r.uniform(6.5,8.5); bend=r.uniform(.6,1.5); S=30; n=8
        c=lambda u:Vector((bend*u**2.6,.2*math.sin(u*3)*u,H*u*(1-.05*u)))
        for i in range(S+1):
            u=i/S; p=c(u)
            for rr,dz in((.034*(1-.75*u),0),(.039*(1-.75*u),.012),(.034*(1-.75*u),.03)):
                for j in range(n): a=2*math.pi*j/n; V.append((p.x+rr*math.cos(a),p.y+rr*math.sin(a),p.z+dz))
        for i in range(3*(S+1)-1):
            for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); M.append(0)
        for i in range(int(S*.35),S+1):
            u=i/S
            for b in range(3):
                a=r.uniform(0,6.28); L_=r.uniform(.4,1.1)*(1.15-u*.5); d=Vector((math.cos(a),math.sin(a),r.uniform(.1,.6))); p0=c(u)
                for s in range(13):
                    w=(s+1)/13; p=p0+d*L_*w+Vector((0,0,-.35*L_*w*w)); a2=a+r.uniform(-1.3,1.3); ln=r.uniform(.10,.19); dd=Vector((math.cos(a2),math.sin(a2),r.uniform(-.9,.05))).normalized(); sd=dd.cross(Vector((0,0,1))).normalized()*.011; m=len(V); V+=[tuple(p),tuple(p+dd*ln*.35+sd),tuple(p+dd*ln),tuple(p+dd*ln*.35-sd)]; F.append((m,m+1,m+2,m+3)); M.append(1)
        o=mesh(f'bamboo{q}',V,F); o.data.materials.append(g); o.data.materials.append(lf); o.data.polygons.foreach_set('material_index',M); o.hide_render=True; out.append(o)
    return out
def inst(objs,pts,name='i'):
    for (x,y,z),turn,s,i in pts:
        o=objs[i%len(objs)]; c=link(bpy.data.objects.new(name,o.data)); c.location=(x,y,z); c.rotation_euler=(0,0,math.radians(turn)); c.scale=(s,)*3; c.hide_render=False
def rock(at,turn=0,s=.4,i=0,sz=None,tilt=(0,0)):
    L=asset('rock_moss_set_02')+asset('rock_moss_set_01'); o=L[i%len(L)]; c=link(bpy.data.objects.new('rock',o.data)); c.location=at; c.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(turn)); c.scale=(s,s,s*(sz or 1)); return c
def toro(at,s=1.,turn=0,lit=0):
    """stone lantern"""
    m=texmat('LanternStone','mossy_rock',1.1,(.9,.92,.88),coord='Object',stain=None); e=empty('toro',at,turn); e.scale=(s,)*3
    def pr(prof,n=6): o=lathe(prof,m,n,'toro',e); o.data.shade_flat(); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2
    pr([(.30,0),(.30,.10),(.24,.15)]); pr([(.105,.14),(.095,.40),(.105,.72)],16); pr([(.15,.70),(.27,.82),(.27,.90)]); pr([(.20,.90),(.20,.94)]); pr([(.205,1.20),(.205,1.24)]); pr([(.46,1.235),(.46,1.275),(.33,1.36),(.10,1.52),(.08,1.54)]); pr([(.03,1.52),(.075,1.60),(.06,1.68),(.008,1.76)],16)
    for k in range(6): a=math.radians(60*k); box((-.022,-.022,.93),(.022,.022,1.21),m,parent=e).location=(.175*math.cos(a),.175*math.sin(a),0)
    if lit: lathe([(.05,.95),(.06,1.05),(.02,1.12)],mat('Flame',(1,.55,.18),.5,emit=lit),12,'flame',e)
    return e
def bridge(at,turn=0,L=4.2,w=1.15,h=.62):
    red=mat('BridgeRed',(.42,.035,.018),.42); n=red.node_tree.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; b=red.node_tree.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.12; red.node_tree.links.new(n.outputs[0],b.inputs['Height']); red.node_tree.links.new(b.outputs[0],red.node_tree.nodes['Principled BSDF'].inputs['Normal']); wood=texmat('BridgeDeck','weathered_planks',1.4,(.9,.8,.7),coord='Object'); e=empty('bridge',at,turn)
    z=lambda x:h*(1-(2*x/L)**2); N=30
    for i in range(N): x=-L/2+L*(i+.5)/N; o=box((-L/N*.46,-w/2,-.03),(L/N*.46,w/2,.02),wood,parent=e); o.location=(x,0,z(x)); o.rotation_euler=(0,math.atan(4*h*2*x/L/L),0)
    for sy in(-1,1):
        y=sy*(w/2-.04); P=[(-L/2+L*i/24,y,0) for i in range(25)]
        for dz,r in((-.10,.07),(.44,.028),(.78,.042)): tube([(p[0]*(1.02 if dz>0 else 1),y,z(p[0])+dz) for p in P],r,red,8,'rail',e)
        for i in range(6): x=-L/2+L*i/5; lathe([(.05,0),(.05,.86),(.062,.87),(.062,.90),(.03,.93),(.045,.98),(.005,1.04)],red,14,'post',e).location=(x,y,z(x)-.06)
    return e
def paving(pts,m,r=.34,seed=0,z=.0):
    """irregular flat stepping stones"""
    R=random.Random(seed)
    for x,y in pts:
        n=9; ph=R.uniform(0,6); ring=[(r*R.uniform(.8,1.1)*math.cos(2*math.pi*j/n+ph)*1.12,r*R.uniform(.8,1.1)*math.sin(2*math.pi*j/n+ph)) for j in range(n)]; g=height(x,y)+z; o=mesh('stone',[(a,b,-.08) for a,b in ring]+[(a*.97,b*.97,.035) for a,b in ring],[tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],m,False); o.location=(x,y,g); b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=3; o.data.shade_smooth()
# ---------------------------------------------------------------- building
def tiled(x0,x1,ridge_y,ridge_z,eave_y,eave_z,m,pitch=.27,course=.24,parent=None):
    """one curved slope of round grey tiles, from ridge to eave"""
    nx=int((x1-x0)/pitch); L=math.hypot(eave_y-ridge_y,eave_z-ridge_z); nc=int(L/course); V=[];F=[]; prof=[(0,0),(.12,.0),(.5,-.028),(.70,-.02),(.74,.028),(.86,.052),(.97,.028)]; k=len(prof); C=nx*k+1
    for i in range(nc+1):
        for lip in(0,1):
            u=min(1,(i+(.0 if lip==0 else .999))/nc); y=ridge_y+(eave_y-ridge_y)*u; z=ridge_z+(eave_z-ridge_z)*(u+.16*math.sin(math.pi*u)); up=.022*lip
            for a in range(nx):
                for p,q in prof: V.append((x0+(a+p)*pitch,y,z+q+up))
            V.append((x0+nx*pitch,y,z+up))
    for r in range(2*(nc+1)-1):
        for c in range(C-1): F.append((r*C+c,(r+1)*C+c,(r+1)*C+c+1,r*C+c+1))
    return mesh('roof',V,F,m,True,parent)
def roof(x0,x1,y0,y1,ze,zr,m,wood,over=.9,gable=.5,parent=None):
    ym=(y0+y1)/2; X0,X1=x0-gable,x1+gable
    for ey in(y0-over,y1+over): tiled(X0,X1,ym,zr,ey,ze,m,parent=parent)
    lathe_=tube([(X0-.05,ym,zr+.10),(X1+.05,ym,zr+.10)],.13,m,12,'ridge',parent); boxes([((X0-.03,ym-.15,zr-.08),(X1+.03,ym+.15,zr+.08))],m,'ridgebase',.02,parent)
    for x in(X0,X1):   # barge boards and gable
        for ey in(y0-over,y1+over): tube([(x,ym+(ey-ym)*u,zr+(ze-zr)*(u+.16*math.sin(math.pi*u))-.06) for u in np.linspace(0,1,14)],.06,wood,6,'barge',parent)
    for x in(x0+.02,x1-.02): mesh('gable',[(x,y0,ze+.12),(x,y1,ze+.12),(x,ym,zr-.05)],[(0,1,2)],bpy.data.materials.get('Plaster') or wood,False,parent)
    # soffit and rafters
    for ey,s in((y0-over,1),(y1+over,-1)):
        mesh('soffit',[(X0,ym+(ey-ym)*u,zr+(ze-zr)*(u+.16*math.sin(math.pi*u))-.075) if e==0 else (X1,ym+(ey-ym)*u,zr+(ze-zr)*(u+.16*math.sin(math.pi*u))-.075) for u in np.linspace(0,1,10) for e in(0,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(9)],wood,True,parent)
        yb=y0 if s>0 else y1; u0=abs(yb-ym)/abs(ey-ym); zz=lambda u:zr+(ze-zr)*(u+.16*math.sin(math.pi*u))-.10
        n=int((X1-X0)/.45); boxes([((X0+.2+i*.45-.03,min(ey,yb),zz(1)-.02),(X0+.2+i*.45+.03,max(ey,yb),zz(1)+.03)) for i in range(n)],wood,'rafters',0,parent)
def shoji(x0,x1,y,z0,z1,wood,paper,nx=3,nz_=5,parent=None):
    it=[((x0,y-.018,z0),(x0+.045,y+.018,z1)),((x1-.045,y-.018,z0),(x1,y+.018,z1)),((x0,y-.018,z1-.05),(x1,y+.018,z1)),((x0,y-.018,z0),(x1,y+.018,z0+.06)),((x0,y-.016,z0+.42),(x1,y+.016,z0+.46))]
    for i in range(1,nx): x=x0+(x1-x0)*i/nx; it.append(((x-.007,y-.012,z0+.44),(x+.007,y+.006,z1)))
    for j in range(1,nz_): z=z0+.44+(z1-z0-.44)*j/nz_; it.append(((x0,y-.012,z-.007),(x1,y+.006,z+.007)))
    e=empty('shoji'); e.parent=parent; boxes(it,wood,'shoji',0,e); box((x0+.02,y+.006,z0+.44),(x1-.02,y+.009,z1-.02),paper,parent=e); box((x0+.02,y-.006,z0+.05),(x1-.02,y+.006,z0+.44),wood,parent=e); return e
def house_mats():
    paper=mat('Paper',(.86,.80,.68),.9); t=paper.node_tree; tl=t.nodes.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.9,.82,.66,1); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.6; t.links.new(t.nodes['Principled BSDF'].outputs[0],mx.inputs[1]); t.links.new(tl.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],t.nodes['Material Output'].inputs[0])
    return dict(cedar=texmat('Cedar','japanese_cedar_planks',1.6,(.50,.42,.35),coord='Object',sat=.62),hinoki=texmat('Hinoki','hinoki_planks',1.5,(.80,.70,.58),coord='Object',rough=.38,sat=.7),dark=texmat('DarkWood','dark_wooden_planks',1.3,(.55,.45,.38)),plaster=texmat('Plaster','white_plaster_02',2.6,(.86,.81,.72)),tile=texmat('Tiles','mossy_rock',2.5,(.42,.45,.50),rough=.5,bump=.5),tatami=texmat('Tatami','tatami_mat',1.82,(1.,.95,.78),coord='Object'),paper=paper)
HY=8.6; FZ=.46   # veranda edge and floor height
def house(open_=True):
    M=house_mats(); W=5.2; D0,D1=HY+1.15,HY+5.6; H=FZ+2.35; stone=texmat('Footing','mossy_rock',1.4)
    # floor, veranda, posts
    box((-W,D0,FZ-.10),(W,D1,FZ),M['tatami']); it=[]
    for i in range(9): y=HY+i*.128; it.append(((-W-.2,y+.004,FZ-.05),(W+.2,y+.124,FZ)))
    boxes(it,M['hinoki'],'veranda',.006); box((-W-.2,HY,FZ-.20),(W+.2,HY+.06,FZ-.05),M['cedar'])
    P=[]
    for i in range(7):
        x=-W+2*W*i/6
        for y,z in((HY+.08,H-.04),(D0,H+.1)): P.append(((x-.06,y-.06,.06 if y<D0 else 0),(x+.06,y+.06,z)))
        rock((x,HY+.08,-.02),i*50,.12,i)
    P+=[((-W-.1,D0-.07,H-.12),(W+.1,D0+.07,H+.10)),((-W-.1,HY+.02,H-.16),(W+.1,HY+.14,H)),((-W-.06,D1-.07,H-.1),(W+.06,D1+.07,H+.1)),((-W,D0-.05,FZ-.03),(W,D0+.05,FZ+.03)),((-W,D0-.05,FZ+1.92),(W,D0+.05,FZ+2.0))]
    boxes(P,M['cedar'],'posts',.008)
    # walls
    box((-W,D1-.05,FZ),(W,D1+.05,H+.1),M['plaster']); box((-W-.05,D0,FZ),(-W+.05,D1,H+.1),M['plaster']); box((W-.05,D0,FZ),(W+.05,D1,H+.1),M['plaster']); box((-W,D0-.03,FZ+2.0),(W,D0+.03,H),M['plaster']); box((-W,D0,H+.06),(W,D1,H+.12),M['cedar'])
    boxes([((-W-.07,D0+k*1.11-.05,0),(-W+.07,D0+k*1.11+.05,H)) for k in range(5)]+[((W-.07,D0+k*1.11-.05,0),(W+.07,D0+k*1.11+.05,H)) for k in range(5)]+[((-W+.05,D1-.07,FZ+.7),(W-.05,D1-.045,FZ+.76))],M['cedar'],'timber',.006)
    b=2*W/6
    for i in range(6):    # sliding doors: the middle two are pushed aside
        x0=-W+b*i; off=0
        if open_ and i in(2,3): continue
        y=D0+(.03 if i%2 else -.03); shoji(x0+.05,x0+b/2+.03,y,FZ+.03,FZ+1.92,M['cedar'],M['paper']); shoji(x0+b/2-.02,x0+b-.05,y+.045,FZ+.03,FZ+1.92,M['cedar'],M['paper'])
    if open_:
        for x0 in(-b-.0,b-.88): shoji(x0+.02,x0+.88,D0-.07,FZ+.03,FZ+1.92,M['cedar'],M['paper'])
    roof(-W,W,HY+.55,D1,H+.0,H+2.05,M['tile'],M['cedar'],over=1.05,gable=.7)
    box((-.9,HY-.52,.0),(.9,HY-.08,.22),stone,bevel=.04)   # stepping block
    return M
def room(M):
    """what stands inside: bedding, screen, scroll, tea, lamp"""
    y1=HY+5.55; q=texmat('Quilt','rough_linen',1.2,(.80,.78,.72),coord='Object'); ind=texmat('QuiltBlue','rough_linen',1.2,(.10,.15,.32),coord='Object')
    b=box((-.62,HY+1.75,FZ),(.62,HY+3.95,FZ+.13),q,'futon',.05); b.modifiers['b'].segments=4
    p=mesh('pillow',[],[]); bpy.data.objects.remove(p); p=lathe([(.02,-.24),(.10,-.23),(.115,-.1),(.115,.1),(.10,.23),(.02,.24)],q,20,'pillow'); p.rotation_euler=(0,math.pi/2,0); p.scale=(.8,1.2,1); p.location=(0,HY+3.66,FZ+.20)
    s=put('chinese_screen_panels',(-2.0,HY+4.6,FZ),20,1.05); put('chinese_tea_table',(2.0,HY+3.2,FZ),0,.8); put('tea_set_01',(2.05,HY+3.15,FZ+.40),20,.7); l=put('wooden_lantern_01',(-1.05,HY+3.6,FZ),25,.8); put('antique_ceramic_vase_01',(1.2,y1-.35,FZ),0,1.1)
    sc=box((-.38,y1-.055,FZ+.95),(.38,y1-.045,FZ+2.05),M['paper']); boxes([((-.44,y1-.07,FZ+2.05),(.44,y1-.03,FZ+2.09)),((-.44,y1-.07,FZ+.90),(.44,y1-.03,FZ+.95))],M['dark'],'scroll'); ink=mat('Ink',(.012,.012,.015),.8)
    fs=mesh('inkfish',[(.13*math.cos(a)*(1+.25*math.cos(a)),0,.30*math.sin(a)) for a in np.linspace(0,2*math.pi,40)[:-1]]+[(0,0,-.28),(.15,0,-.46),(0,0,-.40),(-.13,0,-.47)],[tuple(range(39)),(39,40,41,42)],ink,False); fs.location=(0,y1-.058,FZ+1.52); fs.rotation_euler=(0,.35,0); return ind
def quilt(m,y0,y1,z,puff=.0,fold=0.):
    """bed cover draped over the sleeper"""
    nx,ny=34,44; V=[]
    for i in range(ny+1):
        for j in range(nx+1):
            u=j/nx*2-1; v=i/ny; x=u*.80; y=y0+(y1-y0)*v; b=max(0,1-abs(u/.42)**2.4); e=max(0,1-abs(u/.42)**2.4); h=.15*e*(.75+.25*math.cos((v-.5)*2))+(.10*math.exp(-((v-.04)/.05)**2)*max(0,1-abs(u/.3)**2)); V.append((x,y,z+.02+h-(.13*sm((abs(u)-.70)/.2))+.008*math.sin(x*21+y*9)+.010*math.sin(y*17+x*5)))
    F=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)]; o=mesh('quilt',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.035; s.offset=1; k=o.modifiers.new('ss','SUBSURF'); k.render_levels=1; return o
DAWN=dict(hdri='kloofendal_misty_morning_puresky',strength=.80,sun=((.80,-.26,.27),7.5,(1,.62,.32)),grade=((1.25,.86,.58),(.62,.78,1.02)))
def garden(view='wide',mist=1.,inside=False,fps=24,ripple=None,koi=True,plants=True,fr=(1,),pondfog=10):
    R=random.Random(5); ground(ground_mat()); water(ripple=ripple,fps=fps); M=house(); stone=texmat('StepStone','mossy_rock',1.7,(.95,.95,.92))
    # shore: rocks all round, bigger at the far side
    n=58
    for i in range(n):
        a=2*math.pi*i/n+R.uniform(-.03,.03); x,y=shore(a,1.03+R.uniform(-.03,.05)); near=math.hypot(x-KNEEL[0],y-KNEEL[1])<1.2; s=R.uniform(.20,.44)*(1.25 if y>0 else 1)*(.62 if near else 1); rock((x,y,-.20-(.05 if near else 0)),R.uniform(0,360),s,R.randrange(13))
    for x,y,s,i in((-5.2,3.6,1.0,8),(4.9,3.9,.9,9),(-1.2,-1.0,.55,3),(-.6,-.55,.38,5),(6.9,-1.5,.8,11)): rock((x,y,-.3),R.uniform(0,360),s,i)
    # path from the veranda to the water and round to the gate
    pts=[(0,7.5),(.55,6.9),(1.35,6.45),(2.2,6.1),(3.1,5.75),(4.0,5.3),(4.85,4.75),(5.65,4.1),(6.3,3.3),(6.75,2.4),(6.95,1.5),(6.85,.6),(6.6,-.3)]
    paving(pts,stone,.36,2); paving([(-.8,7.35),(-1.7,7.1),(-2.7,6.8),(-3.7,6.55),(-4.7,6.3),(-5.7,6.0),(-6.7,5.7),(-7.7,5.4),(-8.7,5.2),(-9.7,5.1)],stone,.36,4)
    toro((4.0,4.35,-.02),1.,12,lit=14); toro((-6.6,4.6,0),.85,30); bridge((-3.4,1.2,.02),62,L=5.6)
    fence()
    if not plants: return M
    fe=asset('fern_02'); pts=[]
    for i in range(46):
        a=R.uniform(0,6.28); x,y=shore(a,R.uniform(1.10,1.30)); 
        if y<7.2 and math.hypot(x-KNEEL[0],y-KNEEL[1])>1.1 and pathfree(x,y): pts.append(((x,y,height(x,y)-.02),R.uniform(0,360),R.uniform(.5,1.0),R.randrange(4)))
    inst(fe,pts,'fern'); gr=[o for o in asset('grass_medium_01') if 'tiny' not in o.name]; pts=[]
    for i in range(2600):
        x,y=R.uniform(-10,10),R.uniform(-8.5,8.2); d=pond_d(x,y)
        if d>1.05 and pathfree(x,y) and nz(x*1.3,y*1.3,3)>-.25: pts.append(((x,y,height(x,y)-.01),R.uniform(0,360),R.uniform(.45,1.0),R.randrange(11)))
    inst(gr,pts,'grass'); reeds=[o for o in gr if 'tall' in o.name]; pts=[]
    for c in range(9):
        a=R.uniform(.3,3.0) if c<6 else R.uniform(3.6,4.4); 
        for k in range(16): x,y=shore(a+R.uniform(-.09,.09),R.uniform(.93,1.02)); pts.append(((x,y,-.22),R.uniform(0,360),R.uniform(1.6,3.0),k))
    inst(reeds,pts,'reed'); lilies(R)
    bam=bamboo_kinds(); pts=[]
    for i in range(70): pts.append(((R.uniform(-15,-8.2) if i%2 else R.uniform(7.2,14),R.uniform(7.5,16) ,0),R.uniform(0,360),R.uniform(.75,1.1),i))
    inst(bam,pts,'bam')
    m,i2,pn=flora(['fl_maple','fl_island','fl_pine']); redden(); fresher(); inst([m],[((-5.9,5.9,-.05),40,1.0,0),((7.9,3.2,-.05),200,.92,0),((-9,-4.5,-.05),100,1.1,0)],'maple'); inst([i2],[((8.2,-3.6,-.05),120,.9,0),((-7.6,-1.2,-.05),10,.8,0)],'isl')
    inst([pn],[((R.choice((-1,1))*R.uniform(8,24),R.uniform(17,34),-.3),R.uniform(0,360),R.uniform(1.0,1.9),0) for _ in range(26)]+[((x,R.uniform(17,21),-.3),R.uniform(0,360),R.uniform(1.1,1.5),0) for x in(-6,-2.5,1,4,7)],'pine')
    inst(asset('shrub_04'),[((R.choice((-1,1))*R.uniform(7,10.5),R.uniform(-7,7),0),R.uniform(0,360),R.uniform(1.5,2.6),0) for _ in range(20)],'sh')
    for q in clipped(R): pass
    if mist:
        for y,h,a,s in((16.5,4.5,.34,1),(21,6.5,.36,2),(27,8.5,.42,3),(36,11,.6,4),(60,15,.8,5)): fog((0,y,-.5),90,h,a*mist,FOGC,s,drift=(.25,.02),scale=.12,soft=.45)
        hills(); [fog((x,2,-.4),70,h,a*mist,FOGC,30+k,turn=90,drift=(.2,.02),scale=.13,soft=.45) for k,(x,h,a) in enumerate(((-19,4,.35),(-28,7,.45),(22,5,.4)))]
        for k in range(pondfog): fog((R.uniform(-1.5,1.5),-3.6+k*8.2/pondfog,-.20),16,R.uniform(.8,1.5),.36*mist,FOGC,10+k,turn=R.uniform(-6,6),drift=(.22+.03*k,.05),scale=.55,soft=.30,base=.30)
    return M
FOGC=(.92,.82,.72); KNEEL=(5.65,-2.15)
def pathfree(x,y):
    for px,py in((0,7.5),(1.35,6.45),(3.1,5.75),(4.85,4.75),(6.3,3.3),(6.95,1.5),(6.6,-.3),(-2.7,6.8),(-5.7,6.0),(-8.7,5.2)):
        if math.hypot(x-px,y-py)<.85: return False
    return math.hypot(x-KNEEL[0]-.4,y-KNEEL[1])>.8
def clipped(R):
    """cloud-pruned azaleas: a dome dressed in small leaves"""
    lf=mat('AzaleaLeaf',(.075,.16,.035),.45); core=mat('AzaleaCore',(.02,.04,.012),.9); V=[];F=[]; r=random.Random(8)
    for i in range(5200):
        z=r.uniform(0,1); a=r.uniform(0,6.28); q=math.sqrt(1-z*z); n=Vector((q*math.cos(a),q*math.sin(a),z)); p=n*r.uniform(.93,1.03); d=(n+Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,1)))*.9).normalized(); s=d.cross(Vector((r.random(),r.random(),r.random()))).normalized()*.017; k=len(V); V+=[tuple(p),tuple(p+d*.028+s),tuple(p+d*.062),tuple(p+d*.028-s)]; F.append((k,k+1,k+2,k+3))
    o=mesh('azalea',V,F,lf,False); o.hide_render=True; bpy.ops.mesh.primitive_uv_sphere_add(radius=.95,segments=24,ring_count=12); c=bpy.context.object; c.data.materials.append(core); c.hide_render=True
    for x,y,s,h in((-2.9,5.75,.75,.6),(-3.9,5.35,.55,.5),(2.6,5.05,.6,.5),(3.3,4.75,.42,.36),(7.8,1.2,.7,.6),(8.3,.2,.9,.75),(-7.4,3.2,.95,.8),(-6.9,2.2,.6,.5),(7.6,-2.6,.6,.5),(-4.3,7.6,.6,.62),(4.3,7.7,.7,.62)):
        for q in(o,c): e=link(bpy.data.objects.new('az',q.data)); e.location=(x,y,height(x,y)-.05); e.scale=(s,s,h); e.rotation_euler=(0,0,x)
    return []
def lilies(R):
    m=mat('Lily',(.07,.17,.05),.28,Coat_Weight=.4); n=22; V=[(0,0,0)]+[(math.cos(.22+a*(2*math.pi-.44)/n),math.sin(.22+a*(2*math.pi-.44)/n),.03) for a in range(n+1)]; F=[(0,i+1,i+2) for i in range(n)]; o=mesh('lily',V,F,m); o.hide_render=True; o2=mat('LotusP',(.85,.55,.62),.5,Subsurface_Weight=.3)
    for c in((-1.9,-2.0),(.6,2.3),(3.4,1.7),(-4.2,-.6)):
        for k in range(9): x,y=c[0]+R.gauss(0,.42),c[1]+R.gauss(0,.32); inst([o],[((x,y,-.133+.002*k),R.uniform(0,360),R.uniform(.09,.19),0)],'lily')
def fence():
    """bamboo fence with a roofed gate on the west side"""
    b=mat('BambooPole',(.42,.33,.15),.45); d=mat('BambooDark',(.09,.06,.03),.7); it=[]
    def run(p,q):
        p,q=Vector((*p,0)),Vector((*q,0)); L=(q-p).length; n=int(L/.085); vs=[]
        for i in range(n): c=p.lerp(q,(i+.5)/n); o_=None; vs.append((c.x,c.y))
        V=[];F=[]
        for (x,y) in vs:
            k=len(V); h=1.35+.02*math.sin(x*40+y*31)
            for z in(0,h):
                for j in range(7): a=2*math.pi*j/7; V.append((x+.036*math.cos(a),y+.036*math.sin(a),z))
            F+=[(k+j,k+(j+1)%7,k+7+(j+1)%7,k+7+j) for j in range(7)]+[tuple(k+7+j for j in range(7))]
        mesh('fence',V,F,b)
        for z in(.3,.8,1.22): 
            for s in(-.05,.05): nrm=Vector((-(q-p).y,(q-p).x,0)).normalized()*s; tube([tuple(p+nrm+Vector((0,0,z))),tuple(q+nrm+Vector((0,0,z)))],.024,b,8,'rail')
    run((-10.4,4.2),(-10.4,-6)); run((-10.4,6.1),(-10.4,8.4))
GATE=(-10.4,5.15)
def gate(M):
    x,y=GATE; boxes([((x-.09,y-.95,0),(x+.09,y-.77,2.25)),((x-.09,y+.77,0),(x+.09,y+.95,2.25)),((x-.07,y-1.2,2.15),(x+.07,y+1.2,2.32))],M['cedar'],'gate',.01); e=empty('gr',(x,y,0),90); roof(-1.15,1.15,-.32,.32,2.30,2.72,M['tile'],M['cedar'],over=.34,gable=.2,parent=e)
def redden():
    m=bpy.data.materials.get('tree_small_02_leaves')
    if not m or 'red' in m.keys(): return
    m['red']=1; t=m.node_tree
    for n in list(t.nodes):
        if n.type=='BSDF_PRINCIPLED':
            i=n.inputs['Base Color']
            if i.is_linked:
                s=i.links[0].from_socket; bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(s,bw.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.09,.006,.004,1); r.color_ramp.elements[1].position=.42; r.color_ramp.elements[1].color=(.80,.12,.02,1); t.links.new(bw.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],i)

def fresher():
    """the scanned plants are dark and dry: lift them to a wet morning green"""
    for n,(g,sat,val) in {'pine_sapling_medium_twig':((.55,.85,.35),1,2.6),'grass_medium_01':((.75,1,.45),1.1,2.0),'island_tree_02_leaves':((.7,1,.5),1,1.7),'shrub_04':((.8,1,.55),1,1.6),'fern_02':((.85,1,.6),1,1.3)}.items():
        for m in bpy.data.materials:
            if not m.name.startswith(n) or 'fresh' in m.keys(): continue
            m['fresh']=1; t=m.node_tree
            for q in list(t.nodes):
                if q.type=='BSDF_PRINCIPLED' and q.inputs['Base Color'].is_linked:
                    s=q.inputs['Base Color'].links[0].from_socket; h=t.nodes.new('ShaderNodeMix'); h.data_type='RGBA'; h.blend_type='MULTIPLY'; h.inputs[0].default_value=1; h.clamp_result=False; h.inputs[7].default_value=(*(c*val for c in g),1); t.links.new(s,h.inputs[6]); t.links.new(h.outputs[2],q.inputs['Base Color'])
def ridge(y,h,col,seed,peak=None,gap=None):
    """a ring of hills round the whole set, y metres away; peak=(bearing deg from north, half width deg, height)"""
    r=random.Random(seed); n=1440; v=[];f=[]; ph=[r.uniform(0,6) for _ in range(5)]
    for i in range(n+1):
        b=2*math.pi*i/n; x=b*70; z=h*(.55+.20*math.sin(5*b+ph[0])+.13*math.sin(13*b+ph[1])+.06*math.sin(31*b+ph[2])+.03*math.sin(83*b+ph[3]))
        if peak: d=abs((math.degrees(b)-peak[0]+180)%360-180)/peak[1]; z=max(z,min(peak[2]*(.93+.012*math.sin(90*b)+.01*math.sin(210*b)),peak[2]*1.12*max(0,1-d)**1.9)+z*.12*(d>.1))
        v+=[(y*math.sin(b),y*math.cos(b),-4),(y*math.sin(b),y*math.cos(b),z)]
        if i: k=2*i; f.append((k-2,k,k+1,k-1))
    m=mat('Ridge',col,1.,emit=1.); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Specular IOR Level'].default_value=0; m.cycles.emission_sampling='NONE'; o=mesh('ridge',v,f,m); o.visible_shadow=False; return o
def hills(warm=0.):
    k=lambda c:tuple(a*(1-warm)+b*warm for a,b in zip(c,(.95,.72,.50)))
    ridge(75,19,k((.30,.34,.41)),1); ridge(105,34,k((.45,.48,.54)),2); ridge(150,36,k((.52,.545,.60)),3,peak=(-16,38,62))
def cloth(x0,x1,y,z0,z1,m,slits=3,parent=None,sway=.03,seed=0):
    """noren: a hanging split curtain"""
    n=8
    for s in range(slits):
        a=x0+(x1-x0)*s/slits+.012; b=x0+(x1-x0)*(s+1)/slits-.012; V=[(a+(b-a)*i/n,y+sway*(1-j/n)**0*(j/n)*math.sin(i*1.1+s+seed)*1.0,z1-(z1-z0)*j/n) for j in range(n+1) for i in range(n+1)]; mesh('noren',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],m,True,parent)
def shop(at,turn,M,w=5.,col=(.05,.09,.22),seed=0):
    """two-storey wooden shop, front along local -Y"""
    e=empty('shop',at,turn); R=random.Random(seed); D=5.; hw=w/2; z1=2.75; z2=5.0; it=[((-hw,.0,0),(-hw+.12,D,z2)),((hw-.12,0,0),(hw,D,z2)),((-hw,0,z1-.12),(hw,.14,z1+.12)),((-hw,.0,z2-.14),(hw,.14,z2)),((-hw,0,.0),(hw,.10,.22))]
    for x in(-hw/3,hw/3): it.append(((x-.06,.0,0),(x+.06,.12,z1)))
    n=int(w/.11)
    for i in range(n):   # upstairs lattice, one side of the ground floor latticed too
        x=-hw+.12+i*(w-.24)/n; it.append(((x,.02,z1+.35),(x+.035,.07,z2-.15)))
        if x<-hw/3-.08 or (seed%2 and x>hw/3+.05): it.append(((x,.02,.22),(x+.035,.07,z1-.12)))
    boxes(it,M['dark'],'frame',0,e); box((-hw+.1,.12,z1),(hw-.1,.16,z2),M['paper'],parent=e); box((-hw+.1,D-.2,0),(hw-.1,D,z2),M['plaster'],parent=e); box((-hw+.03,.2,0),(-hw+.09,D,z2),M['plaster'],parent=e); box((hw-.09,.2,0),(hw-.03,D,z2),M['plaster'],parent=e); box((-hw,.1,z1-.05),(hw,D,z1),M['dark'],parent=e); box((-hw,.1,.0),(hw,D,.20),M['dark'],parent=e)
    g=empty('eave',(0,0,0)); g.parent=e; tiled(-hw-.1,hw+.1,.05,z1+.42,-1.05,z1-.02,M['tile'],parent=e); boxes([((x-.03,-1.0,z1-.06),(x+.03,.1,z1-.0)) for x in np.linspace(-hw+.1,hw-.1,9)],M['dark'],'raft',0,e)
    roof(-hw,hw,0,D,z2+.05,z2+1.6,M['tile'],M['dark'],over=.8,gable=.12,parent=e)
    c=mat(f'Noren{seed}',col,.9); cloth(-hw/3+.08,hw/3-.08,-.03,1.55,2.35,c,3,e,.03,seed)
    l=mat('LanternPaper',(.80,.16,.06) if seed%2 else (.86,.74,.52),.8,emit=.5); l.cycles.emission_sampling='NONE'
    for x in(-hw/3-.35,hw/3+.35): o=lathe([(.07,-.24),(.13,-.19),(.165,-.08),(.17,.03),(.15,.14),(.075,.22)],l,18,'lantern',e); o.location=(x,-.75,2.28); lathe([(.075,.22),(.075,.25)],M['dark'],14,'cap',o)
    return e
STALLS={'fish':-2.9,'veg':0.,'pots':2.9}; SX=-2.9   # stall centres along the street, and their distance from its middle
def stall(kind,M,FPS=24):
    y=STALLS[kind]; e=empty('stall',(SX,y,0),90); w=1.12; H=.78; wd=M['cedar']; it=[((-w,-.42,H-.05),(w,.42,H)),((-w,-.42,H-.20),(w,-.38,H-.05))]
    for x in(-w+.05,w-.05):
        for yy in(-.38,.38): it.append(((x-.035,yy-.035,0),(x+.035,yy+.035,H-.05)))
        it+= [((x-.03,-.60,0),(x+.03,-.54,2.32)),((x-.03,.95,0),(x+.03,1.01,2.62))]
    boxes(it,wd,'stall',.005,e); a,b={'fish':((.07,.11,.20),(.58,.53,.44)),'veg':((.13,.18,.09),(.58,.51,.38)),'pots':((.26,.07,.05),(.58,.51,.41))}[kind]; ma,mb=mat('Aw1',a,.9),mat('Aw2',b,.9); N_=10
    for k in range(N_):
        x0=-w-.1+(2*w+.2)*k/N_; x1=x0+(2*w+.2)/N_; V=[]; 
        for j in range(9): v=j/8; V+=[(x0,1.05-1.95*v,2.68-.36*v-.10*math.sin(math.pi*v)),(x1,1.05-1.95*v,2.68-.36*v-.10*math.sin(math.pi*v))]
        V+=[(x0,-.905,2.12),(x1,-.905,2.12)]; o=mesh('awning',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(9)],ma if k%2 else mb,True,e)
    R=random.Random(3); T_=lambda n,x,y_,t=0,s=1,z=H,**k: put(n,(x,y_,z),t,s,parent=e,**k)
    if kind=='fish':
        T_('wooden_bucket_02',-.72,-.02,0,.75); T_('wicker_basket_01',.62,-.05,20,1.25)
        leaf=mat('Leaf',(.05,.14,.03),.4); ms=sea.koi_mats('shiro',1); sv=mat('Silver',(.42,.47,.52),.22,.35,Coat_Weight=.7)
        for k in range(9):
            o=sea.Koi('kohaku' if k in(2,) else 'shiro',k+3); o.swim(1,.2*k,1.2,bend=R.uniform(-14,14)); o.rig.parent=e; 
            if k not in(2,): o.ob.data.materials[0]=sv
            if k<5: o.rig.location=(-.28+.12*k,.05-.08,H+.03); o.rig.rotation_euler=(0,math.radians(82),math.radians(90+R.uniform(-9,9))); o.rig.rotation_euler=(math.radians(0),math.radians(80),math.radians(R.uniform(-8,8))); o.rig.scale=(.42,)*3
            else: o.rig.location=(-.72+.09*(k-6.5),.05,H+.20); o.rig.rotation_euler=(math.radians(-55),0,math.radians(40*k)); o.rig.scale=(.36,)*3
    if kind=='veg':
        for x,n,c,s in((-.78,'sweet_potato',26,1.35),(-.22,'yellow_onion',22,1.25),(.32,'food_apple_01',18,1.),(.82,'food_pomegranate_01',14,1.)):
            T_('wicker_basket_01',x,-.04,90,1.05); sz=max(asset(n)[0].dimensions[:2])*s
            for k in range(c): r=R.random()**.6*.13; a=R.uniform(0,6.28); T_(n,x+r*math.cos(a)*.8,-.04+r*math.sin(a)*1.1,R.uniform(0,360),s,H+.06+sz*.42*(k//6),tilt=(R.uniform(60,120),R.uniform(0,40)))
    if kind=='pots':
        for n,x,y_,s in(('ceramic_vase_01',-.85,.12,1.),('ceramic_vase_02',-.55,-.05,1.),('antique_ceramic_vase_01',-.15,.14,1.05),('ceramic_vase_03',.12,-.10,.95),('jug_01',.40,-.05,1.),('brass_pot_01',.80,.08,1.),('wooden_bowl_01',-.25,-.22,.6),('tea_set_01',.46,-.26,.8)): T_(n,x,y_,R.uniform(0,360) if n!='tea_set_01' else 0,s)
    return e
def road_ground(folder='park_dirt',size=2.4,tint=(.95,.82,.68)): return texmat('Road',folder,size,tint,bump=1.2)
def street(mist=1.,merch=True,fps=24):
    M=house_mats(); mesh('road',[(-40,-60,0),(40,-60,0),(40,90,0),(-40,90,0)],[(0,1,2,3)],road_ground()); cols=[(.05,.09,.22),(.30,.05,.04),(.10,.16,.08),(.35,.25,.10),(.12,.05,.14)]
    for i in range(6):
        y=-9+i*5.25; shop((-5.6,y,0),90,M,5.,cols[i%5],i); shop((5.4,y+1.2,0),-90,M,5.,cols[(i+2)%5],i+7)
    for k in STALLS: stall(k,M)
    R=random.Random(2)
    for x,y,n,s in((3.9,-1.2,'wooden_barrels_01',1),(3.8,4.6,'wooden_crate_01',1.2),(3.9,-5.5,'wooden_crate_01',1.2),(-3.9,6.2,'wooden_crate_01',1.1),(3.7,7.5,'wicker_basket_02',2.2),(-3.8,-6.4,'wooden_bucket_02',1.),(3.8,1.6,'wooden_bucket_02',1.2)): put(n,(x,y,0),R.uniform(0,360),s,part='barrel0' if 'barrels' in n else None)
    b=bamboo_kinds(2); inst(b,[((R.uniform(-13,13),R.uniform(26,36),0),R.uniform(0,360),R.uniform(1,1.3),i) for i in range(30)],'bam'); pn,=flora(['fl_pine']); fresher(); inst([pn],[((R.uniform(-22,22),R.uniform(28,44),-.2),R.uniform(0,360),R.uniform(1,1.5),0) for _ in range(16)],'pine')
    if mist:
        for y,h,a,s in((14,5,.22,1),(23,8,.40,2),(34,11,.5,3)): fog((0,y,-.3),70,h,a*mist,(.96,.86,.72),s,drift=(.2,.02),scale=.14,soft=.45)
    hills(.12); return M
DAY=dict(hdri='kloofendal_misty_morning_puresky',strength=1.0,sun=((.72,-.42,.62),6.5,(1,.83,.62)),grade=((1.12,.98,.80),(.55,.76,1.10)))
def road(mist=1.,length=60):
    """country track between wet rice fields; the ox walks north along x=0"""
    R=random.Random(9); g=ground_mat(); grd=texmat('Track','park_dirt',2.2,(.95,.82,.66),bump=1.3); n=80; V=[];F=[]
    prof=[(-1.7,.02),(-1.2,.03),(-.75,-.015),(-.35,.03),(0,.045),(.35,.03),(.75,-.015),(1.2,.03),(1.7,.02)]
    for i in range(n+1):
        for x,z in prof: V.append((x+.08*nz(x,i*.7),-length/2+length*2*i/n,z+.012*nz(x*4,i)))
    k=len(prof); mesh('track',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n) for j in range(k-1)],grd)
    for s in(-1,1): 
        o=mesh('bank',[(s*1.6,-40,.0),(s*3.2,-40,-.05),(s*3.6,-40,-.5),(s*1.6,90,.0),(s*3.2,90,-.05),(s*3.6,90,-.5)],[(0,1,4,3),(1,2,5,4)] ,g); mesh('paddy',[(s*3.4,-40,-.32),(s*60,-40,-.32),(s*60,90,-.32),(s*3.4,90,-.32)],[(0,1,2,3)],mat('Paddy',(.03,.04,.03),.04,Specular_IOR_Level=.9)); 
        for y in(-14,2,18,36): box((s*3.4,y,-.5),(s*60,y+.6,-.12),g)
    gr=[o for o in asset('grass_medium_01') if 'tiny' not in o.name]; tall=[o for o in gr if 'tall' in o.name]; P=[]
    for i in range(1500): s=R.choice((-1,1)); P.append(((s*R.uniform(1.35,3.3),R.uniform(-9,30),-.02),R.uniform(0,360),R.uniform(.7,1.5),R.randrange(11)))
    inst(gr,P,'grass'); P=[]
    for s in(-1,1):
        for i in range(26):
            for j in range(80):
                if R.random()<.93: P.append(((s*(4.1+i*.32)+R.uniform(-.03,.03),-10+j*.42+R.uniform(-.04,.04),-.33),R.uniform(0,360),R.uniform(1.1,1.7),j))
    inst(tall,P,'rice'); m,i2,pn=flora(['fl_maple','fl_island','fl_pine']); redden(); fresher(); inst([pn],[((R.choice((-1,1))*R.uniform(9,34),R.uniform(24,60),-.3),R.uniform(0,360),R.uniform(1,1.7),0) for _ in range(36)],'pine'); inst([m],[((-5.0,9,-.1),30,1.2,0),((5.6,17,-.1),100,1.3,0)],'maple'); toro((2.35,5.5,0),.85,10); b=bamboo_kinds(2); inst(b,[((R.choice((-1,1))*R.uniform(13,30),R.uniform(12,24),-.2),R.uniform(0,360),R.uniform(1,1.3),i) for i in range(50)],'bam')
    for y,h,a,s in((11,2.6,.26,1),(20,5,.36,2),(31,8,.45,3),(50,13,.6,4)): fog((0,y,-.4),110,h,a*mist,(.96,.86,.74),s,drift=(.3,.02),scale=.13,soft=.45)
    hills(.08)

def room_light(e=70):
    """light through the open doors, plus a low warm lamp, so the room reads"""
    for at,to,size,w,col in(((.2,HY+.75,2.0),(0,HY+3.6,.7),1.7,e,(1,.80,.58)),((-3.2,HY+2.2,2.3),(0,HY+3.6,.8),1.6,e*.32,(.72,.82,1))):
        l=bpy.data.lights.new('Room','AREA'); l.size=size; l.energy=w; l.color=col; o=link(bpy.data.objects.new('Room',l)); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False
