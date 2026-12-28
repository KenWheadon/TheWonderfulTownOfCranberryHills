"""Things: sushi, the knife, the carbine, and the poof."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix, noise
from people import link, mat, prim, fabric
DL=os.path.expanduser('~/w/dl/ph/')
def join(objs,name):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); V=[];F=[];M=[];mats=[];S=[]
    for o in objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); mw=o.matrix_world.copy(); k=len(V); V+=[tuple(mw@v.co) for v in me.vertices]; idx=[]
        for x in me.materials:
            if x not in mats: mats.append(x)
            idx.append(mats.index(x))
        for p in me.polygons: F.append([k+v for v in p.vertices]); M.append(idx[p.material_index] if idx else 0); S.append(p.use_smooth)
    for o in objs: bpy.data.objects.remove(o)
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F)
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',M); me.polygons.foreach_set('use_smooth',S); return link(bpy.data.objects.new(name,me))
# ---------------------------------------------------------------- sushi (metres, slightly larger than life so it reads on camera)
def rice_mat():
    m=mat('Rice',(.86,.84,.77),.35); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Weight'].default_value=.35; p.inputs['Subsurface Radius'].default_value=(1,.9,.7); p.inputs['Subsurface Scale'].default_value=.003; return m
def fish_mat(kind):
    n='Fish_'+kind; m=bpy.data.materials.get(n)
    if m: return m
    a,b={'salmon':((.86,.17,.045),(.95,.52,.32)),'tuna':((.40,.012,.018),(.55,.05,.05)),'tamago':((.90,.56,.08),(.93,.66,.18))}[kind]
    m=mat(n,a,.22); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,.65); L.new(c.outputs['Object'],mp.inputs[0]); w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=27 if kind=='salmon' else 20; w.inputs['Distortion'].default_value=5.; w.inputs['Detail'].default_value=2; w.inputs['Detail Scale'].default_value=.6; L.new(mp.outputs[0],w.inputs[0])
    r=N.new('ShaderNodeValToRGB'); L.new(w.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.78 if kind=='salmon' else .4; e[0].color=(*a,1); e[1].position=.93; e[1].color=(*b,1); L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value=.3; p.inputs['Subsurface Radius'].default_value=(1,.3,.15); p.inputs['Subsurface Scale'].default_value=.006; p.inputs['Coat Weight'].default_value=.7; p.inputs['Coat Roughness'].default_value=.08; return m
def grains(n,sampler,seed,L=.0052,R=.0014):
    """n rice grains in one mesh"""
    rng=random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); g=bpy.context.object; gv=np.array([v.co for v in g.data.vertices]); gf=[list(p.vertices) for p in g.data.polygons]; bpy.data.objects.remove(g); V=[];F=[]
    for i in range(n):
        p=sampler(rng); q=Matrix.Rotation(rng.uniform(0,6.3),3,'Z')@Matrix.Rotation(rng.uniform(-.9,.9),3,'Y'); s=rng.uniform(.85,1.15); v=(gv*[L/2*s,R*s,R*s])@np.array(q).T+np.array(p); F+=[[len(V)*0+k+i*len(gv) for k in f] for f in gf]; V+=v.tolist()
    me=bpy.data.meshes.new('rice'); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(rice_mat()); return link(bpy.data.objects.new('rice',me))
_c={}
def _cached(k,f):
    m=bpy.data.meshes.get('sushi_'+k)
    if m: return link(bpy.data.objects.new(k,m))
    o=f(); o.data.name='sushi_'+k; return o
def nigiri(kind='salmon'):
    def make():
        a,b,c=.029,.0125,.0115
        def smp(r):
            while 1:
                u=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); s=[abs(x)**.62*(1 if x>0 else -1) for x in u]; return(s[0]*a,s[1]*b,s[2]*c+c)
        core=prim('sph',Vector((0,0,c)),(a*1.9,b*1.9,c*1.9),rice_mat(),bevel=0); r=grains(420,smp,1); nx,ny=24,14; V=[];F=[]; La,Lb=.039,.0165; rng=random.Random(4)
        for th in(0,1):
            for i in range(nx+1):
                for j in range(ny+1):
                    u=i/nx*2-1; v=j/ny*2-1; edge=max(0,1-abs(u)**7)**.5*max(0,1-abs(v)**7)**.5; x=u*La*(1-.03*v*v); y=v*Lb*(1-.12*u*u)+.002*math.sin(u*3); top=2*c+.0015; z=top-.62*max(0,abs(u)-.55)**1.6*La*1.3-.55*abs(v)**2.6*Lb*.62+(.0052*edge if th else 0)+.0006*math.sin(u*9+v*4); V.append((x,y,z))
        q=lambda t,i,j:t*(nx+1)*(ny+1)+i*(ny+1)+j
        for i in range(nx):
            for j in range(ny): F+=[(q(1,i,j),q(1,i+1,j),q(1,i+1,j+1),q(1,i,j+1)),(q(0,i,j+1),q(0,i+1,j+1),q(0,i+1,j),q(0,i,j))]
        me=bpy.data.meshes.new('f'); me.from_pydata(V,[],F); me.materials.append(fish_mat(kind)); me.shade_smooth(); f=link(bpy.data.objects.new('f',me)); L=[core,r,f]
        if kind=='tamago':
            nori=mat('Nori',(.008,.014,.008),.42); L.append(prim('box',Vector((0,0,c*1.05)),(.011,b*2.55,c*2.75),nori,bevel=.003))
        o=join(L,kind); o.data.transform(Matrix.Translation((0,0,-c))); return o
    return _cached('nigiri_'+kind,make)
def maki(kind='salmon'):
    def make():
        R,H=.0185,.022; nori=mat('Nori',(.008,.014,.008),.42)
        t=prim('cyl',Vector((0,0,0)),(2*R,2*R,H),nori,bevel=.0012,seg=40); L=[t]
        def smp(r): a=r.uniform(0,6.3); q=R*.93*math.sqrt(r.uniform(.2,1)); return(q*math.cos(a),q*math.sin(a),(H/2+.0004)*r.choice((-1,1)))
        L.append(prim('cyl',Vector((0,0,0)),(2*R*.95,2*R*.95,H+.0012),rice_mat(),bevel=0,seg=32)); L.append(grains(330,smp,2)); av=mat('Avocado',(.36,.46,.10),.4)
        L+=[prim('box',Vector((.0035,.001,0)),(.0085,.010,H+.0045),fish_mat(kind),(0,0,.3),.0012),prim('box',Vector((-.0055,-.001,0)),(.0062,.009,H+.004),av,(0,0,-.2),.0012)]; return join(L,'maki')
    return _cached('maki_'+kind,make)
def sushi(k): return maki(k[5:] or 'salmon') if k.startswith('maki') else nigiri(k)
def salmon_block():
    o=prim('box',Vector((0,0,.022)),(.21,.085,.044),fish_mat('salmon'),bevel=.012); u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=2; return o
def slab(): # one slice in the air
    m=bpy.data.meshes.get('slab')
    if m: return link(bpy.data.objects.new('slab',m))
    o=prim('box',Vector((0,0,0)),(.075,.034,.006),fish_mat('salmon'),bevel=.0025); o=join([o],'slab'); o.data.name='slab'; return o
# ---------------------------------------------------------------- knife: handle along -Z..0, blade up +Z, edge towards -Y
def knife():
    steel=mat('Steel',(.74,.75,.77),.34,.9); wood=mat('Magnolia',(.42,.27,.14),.5); horn=mat('Horn',(.015,.013,.012),.3); V=[];F=[]; n=40; Lb=.29
    for i in range(n+1):
        u=i/n; z=.055+Lb*u; w=.036*(1-.16*u)*(1-max(0,(u-.72)/.28)**2.1*.98); spine=.012; e=spine-w
        for y,x in((spine,.0016),(spine-w*.55,.0014),(e,.00005),(spine-w*.55,-.0014),(spine,-.0016)): V.append((x*(1-.55*u),y,z))
    for i in range(n):
        for k in range(5): a=i*5+k; b=i*5+(k+1)%5; F.append((a,b,b+5,a+5))
    F+=[(4,3,2,1,0),tuple(n*5+k for k in range(5))]; me=bpy.data.meshes.new('blade'); me.from_pydata(V,[],F); me.materials.append(steel); b=link(bpy.data.objects.new('blade',me))
    L=[b,prim('cyl',Vector((0,0,-.022)),(.023,.028,.125),wood,bevel=.002,seg=8),prim('cyl',Vector((0,0,.047)),(.024,.029,.020),horn,bevel=.002,seg=8)]; return join(L,'knife')
# ---------------------------------------------------------------- carbine: barrel along -Y, grip at the origin
def carbine():
    k=mat('Gun',(.022,.022,.024),.42,.5); t=mat('GunTan',(.12,.10,.07),.6); B=lambda a,s,m=k,r=(0,0,0),b=.003:prim('box',Vector(a),s,m,r,b); C=lambda a,s,m=k,r=(math.pi/2,0,0):prim('cyl',Vector(a),s,m,r,.001,16)
    L=[B((0,-.075,.062),(.030,.20,.052)),B((0,-.055,.028),(.028,.13,.030)),B((0,.010,-.030),(.026,.036,.10),t,(.32,0,0),.006),B((0,-.105,-.045),(.022,.055,.155),t,(-.16,0,0),.004),B((0,-.295,.066),(.040,.245,.044),t,b=.006),C((0,-.50,.066),(.017,.017,.20)),C((0,-.60,.066),(.036,.036,.15)),B((0,.10,.058),(.018,.14,.022)),B((0,.185,.040),(.030,.095,.105),t,b=.010),B((0,-.10,.094),(.022,.17,.014)),B((0,-.075,.108),(.018,.05,.02)),C((0,-.075,.132),(.034,.034,.085)),B((0,-.33,.030),(.026,.050,.055),t,b=.006),B((.030,-.36,.075),(.020,.075,.028)),C((-.030,-.37,.066),(.026,.026,.08))]
    g=mat('Muzzle',(.3,1,.35),.2,emit=0); o=join(L,'carbine'); return o
# ---------------------------------------------------------------- the poof
def smoke_mat(i,tint):
    m=bpy.data.materials.new(f'Smoke{i}'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); v=N.new('ShaderNodeVolumePrincipled'); L.new(v.outputs[0],N['Material Output'].inputs['Volume']); v.inputs['Color'].default_value=(*tint,1); v.inputs['Anisotropy'].default_value=.25; v.inputs['Emission Color'].default_value=(*tint,1)
    c=N.new('ShaderNodeTexCoord'); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(c.outputs['Object'],ln.inputs[0]); mp=N.new('ShaderNodeMapping'); mp.name='drift'; mp.inputs[1].default_value=(i*3.7,i*1.9,0); L.new(c.outputs['Object'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=3.5; n.inputs['Roughness'].default_value=.6; L.new(mp.outputs[0],n.inputs[0])
    def M(op,a,b): x=N.new('ShaderNodeMath'); x.operation=op; [L.new(q,x.inputs[k]) if hasattr(q,'links') else setattr(x.inputs[k],'default_value',q) for k,q in enumerate((a,b))]; return x.outputs[0]
    er=N.new('ShaderNodeValue'); er.name='erode'; dn=N.new('ShaderNodeValue'); dn.name='dens'; em=N.new('ShaderNodeValue'); em.name='glow'
    f=M('SUBTRACT',M('ADD',M('SUBTRACT',.78,ln.outputs['Value']),M('MULTIPLY',M('SUBTRACT',n.outputs[0],.5),2.3)),er.outputs[0]); f=M('MINIMUM',M('MAXIMUM',M('MULTIPLY',f,4.),0.),1.); f=M('MULTIPLY',f,M('LESS_THAN',ln.outputs['Value'],.99)); d=M('MULTIPLY',f,dn.outputs[0]); L.new(d,v.inputs['Density']); L.new(M('MULTIPLY',f,em.outputs[0]),v.inputs['Emission Strength']); return m
PINK=((1,.80,.86),(.86,.93,1),(1,.92,.74),(.90,.84,1))
class Poof:
    """a burst of magic smoke, cherry petals and gold sparks at a place and time"""
    def __init__(s,at,t0,frames,fps=24,size=1.,seed=0,slow=1.,petals=46,smoke=True,floor=.10):
        s.floor=floor; rng=random.Random(seed+11); at=Vector(at); T=lambda f:((f-1)/fps-t0)*slow
        if smoke:
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; m=smoke_mat(seed+1,PINK[seed%4]); o.data.materials.append(m); nd=m.node_tree.nodes; o.visible_shadow=True; s.o=o
            for f in frames:
                t=T(f); on=0<=t<1.7; g=1-math.exp(-max(0,t)*9); r=(.25+.75*g+.10*max(0,t))*size; o.location=at+Vector((0,0,.10*t)); o.scale=(r*.95,r*.95,r*1.08) if on else (.001,)*3; o.hide_render=not on
                for p in('location','scale','hide_render'): o.keyframe_insert(p,frame=f)
                for k,v in(('erode',-.02+1.05*max(0,t-.08)/1.1),('dens',16/size*max(.15,1-t*.55)),('glow',5.0*math.exp(-max(0,t)*8)+s.floor)):
                    q=nd[k].outputs[0]; q.default_value=v; q.keyframe_insert('default_value',frame=f)
                d=nd['drift'].inputs[1]; d.default_value=(seed*3.7,seed*1.9,-.5*max(0,t)); d.keyframe_insert('default_value',frame=f)
            l=bpy.data.lights.new('Flash','POINT'); l.color=PINK[seed%4]; l.shadow_soft_size=.25; q=link(bpy.data.objects.new('Flash',l)); q.location=at
            for f in frames: t=T(f); l.energy=900*size*math.exp(-t*11) if t>=0 else 0; l.keyframe_insert('energy',frame=f)
        pm=mat('Petal',(.95,.42,.55),.5); pm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.2; gm=mat('Spark',(1,.62,.18),.4,emit=30)
        pme=bpy.data.meshes.get('petal')
        if not pme:
            V=[(0,-.010,0),(.006,-.004,.0015),(.0078,.003,.003),(.004,.010,.002),(0,.0075,.001),(-.004,.010,.002),(-.0078,.003,.003),(-.006,-.004,.0015),(0,0,-.001)]; pme=bpy.data.meshes.new('petal'); pme.from_pydata([tuple(1.5*x for x in v) for v in V],[],[(8,i,(i+1)%8) for i in range(8)]); pme.materials.append(pm); pme.shade_smooth()
        sme=bpy.data.meshes.get('spark')
        if not sme: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.0055); sme=bpy.context.object.data; sme.name='spark'; sme.materials.append(gm); bpy.data.objects.remove(bpy.context.object)
        for i in range(petals):
            sp=i%3==0; o=link(bpy.data.objects.new('bit',sme if sp else pme)); d=Vector((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(.35,.8))).normalized(); v=rng.uniform(1.6,4.6)*size; ax=Vector((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized(); w=rng.uniform(4,14); ph=rng.uniform(0,6.3); k=4.5 if not sp else 3.; life=rng.uniform(.35,.8) if sp else 9
            for f in frames:
                t=T(f); on=0<=t<life; tt=max(0,t); p=at+d*(.12+v*(1-math.exp(-k*tt))/k)+Vector((.05*math.sin(2*tt+ph),.05*math.cos(1.7*tt+ph),-(.35 if not sp else 1.2)*tt*tt if tt<1 else -(.35 if not sp else 1.2)*(2*tt-1))); p.z=max(p.z,.012); o.location=p; o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(ph+w*tt*.6,*ax); o.scale=(1,)*3 if on else (0,)*3
                if sp and on: o.scale=(1-t/life,)*3
                for q in('location','rotation_axis_angle','scale'): o.keyframe_insert(q,frame=f)
def join_uv(objs,name):
    """like join, but keeps the pictures: evaluated meshes are merged with their UV maps"""
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); L=[]
    for o in objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
        if me.uv_layers: me.uv_layers[0].name='UV'
        L.append(link(bpy.data.objects.new(name,me)))
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); return L[0]
