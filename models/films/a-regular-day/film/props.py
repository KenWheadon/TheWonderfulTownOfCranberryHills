"""Hats, sushi, knife, smoke, letters: everything small."""
from base import *
def headbox(p):
    """head measurements in rest-pose body space"""
    z=p.P; from character import to_blender
    B=to_blender(p.P)[:13380]; top=B[:,2].max(); h=B[(B[:,2]>top-.13)]; return Vector(((h[:,0].min()+h[:,0].max())/2,(h[:,1].min()+h[:,1].max())/2,top)),(h[:,0].max()-h[:,0].min())/2,(h[:,1].max()-h[:,1].min())/2
def oval(o,rx,ry): o.scale=(rx,ry,1); return o
def bake(o):
    bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world=Matrix(); return o
def cap(parent=None):
    """postman's peaked cap; origin at the brow line, faces -Y, fits a unit head"""
    n=mat('CapBlue',(.025,.04,.11),.75,Sheen_Weight=.3); k=mat('CapBand',(.012,.014,.02),.35); g=mat('Badge',(.85,.62,.18),.28,1.); e=empty('cap'); e.parent=parent
    lathe([(1.03,-.005),(1.04,.032),(1.05,.036)],k,40,'band',e,False); o=lathe([(1.04,.034),(1.20,.062),(1.30,.082),(1.29,.094),(1.1,.103),(.6,.107),(.02,.108)],n,40,'crown',e,False)
    for v in o.data.vertices: v.co.z+=.022*max(0,-v.co.y)*(v.co.z/.1)
    V=[];F=[]
    for i in range(17):
        a=math.radians(-62+124*i/16); c=max(0,math.cos(a*1.38)); 
        for r,z in((1.02,.004),(1.02+.24*c,-.010-.012*c),(1.02+.46*c,-.030*c-.004)): V.append((r*math.sin(a),-r*math.cos(a),z))
    for i in range(16):
        for j in range(2): F.append((i*3+j,(i+1)*3+j,(i+1)*3+j+1,i*3+j+1))
    p=mesh('peak',V,F,k,True,e); s=p.modifiers.new('s','SOLIDIFY'); s.thickness=.03
    w=mat('BadgeWhite',(.85,.83,.76),.5); b=empty('b'); b.parent=e; b.location=(0,-1.20,.060); b.rotation_euler=(-.35,0,0); box((-.21,-.012,-.018),(.21,.012,.026),w,parent=b); 
    for s in(-1,1): m=mesh('flap',[(s*.21,-.016,.026),(0,-.016,.002),(s*.19,-.016,.026)],[(0,1,2)],g,False,b); m.modifiers.new('s','SOLIDIFY').thickness=.01
    return e
def fit(e,p,dz,k=1.,tilt=0.):
    c,rx,ry=headbox(p); e.location=(c.x,c.y,c.z-dz); e.scale=(rx*k,ry*k,1); e.rotation_euler=(math.radians(tilt),0,0); bpy.context.view_layer.update()
    ob=p.on('Head',e); return ob
def kasa(parent=None):
    s=texmat('Straw','thatch_roof_angled',.55,(1.,.82,.52),coord='Object',rough=.8); e=empty('kasa'); e.parent=parent; o=lathe([(2.55,-.045),(1.9,.02),(1.2,.085),(.5,.150),(.08,.185),(.01,.187)],s,44,'kasa',e,False)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); v.co.z+=.0025*math.sin(a*44)
    o.modifiers.new('s','SOLIDIFY').thickness=.012; return e
def band(col=(.82,.80,.74),knot=1,parent=None,mark=None):
    m=mat('Hachimaki',col,.85); e=empty('band'); e.parent=parent; o=lathe([(1.03,-.020),(1.065,-.012),(1.07,.010),(1.035,.020)],m,44,'band',e,False)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); v.co.z+=.004*math.sin(a*7)
    if knot:
        for s in(-1,1): t=mesh('tail',[(s*.03+s*.13*u+.10*w,1.07+.18*u,-.004-.085*u+.010*math.sin(u*6)) for u in np.linspace(0,1,8) for w in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(7)],m,True,e)
        k=lathe([(.01,-.02),(.12,-.012),(.13,.01),(.01,.02)],m,14,'knot',e); k.location=(0,1.07,0)
    if mark: d=mat('Mark',mark,.7); q=lathe([(.001,0),(.13,.0)],d,24,'dot',e,False); q.rotation_euler=(math.pi/2,0,0); q.scale=(1,.012/.13*1.0,1); q.location=(0,-1.078,0); q.scale=(1.,.11,1)
    return e
def roundcap(parent=None):
    m=texmat('CapCloth','rough_linen',.3,(.55,.30,.16),coord='Object'); e=empty('rc'); e.parent=parent; lathe([(1.05,-.03),(1.09,.0),(1.09,.035),(1.0,.075),(.7,.102),(.3,.112),(.01,.114)],m,40,'rc',e,False); return e
def apron(p):
    """white half apron with a bib, tied round the waist, riding on the hips"""
    m=texmat('ApronCloth','rough_linen',.8,(.95,.93,.88),coord='Object'); from character import to_blender
    ob=p.parts['wear1']; v=np.array([tuple(x.co) for x in ob.data.vertices]); zg=p.ground; V=[];F=[]; nx,nz_=22,18
    for j in range(nz_+1):
        z=zg+1.04-.62*j/nz_; b=v[(abs(v[:,2]-max(z,zg+.76))<.04)]; rx=(b[:,0].max()-b[:,0].min())/2; ry=-b[:,1].min(); 
        for i in range(nx+1): a=math.radians(-86+172*i/nx); r=1.03+.07*j/nz_+.010*math.sin(i*1.9+j*.2)*(j/nz_); V.append((rx*r*math.sin(a),-(ry*r+.012)*math.cos(a)**.8 if math.cos(a)>0 else 0,z))
    F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz_) for i in range(nx)]; o=mesh('apron',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; o.parent=p.rig
    g={b:o.vertex_groups.new(name=b) for b in('Hips','LeftUpLeg','RightUpLeg')}
    for i,q in enumerate(V):
        d=min(1,max(0,(zg+.93-q[2])/.30)); l=sm(.5+q[0]/.24); g['Hips'].add([i],1-d,'REPLACE'); g['LeftUpLeg'].add([i],d*l,'REPLACE'); g['RightUpLeg'].add([i],d*(1-l),'REPLACE')
    a=o.modifiers.new('Rig','ARMATURE'); a.object=p.rig; o.modifiers.move(1,0); return o
def satchel(p):
    """leather mailbag on a strap, letters poking out"""
    m=texmat('Leather','brown_leather',.5,(.85,.55,.35),coord='Object') if os.path.exists(DL+'brown_leather') else mat('Leather',(.16,.07,.03),.5); w=mat('Envelope',(.80,.74,.60),.8); g=p.ground; e=empty('bag'); o=box((-.075,-.16,-.13),(.075,.16,.10),m,'bag',.03,e); f=box((.05,-.165,-.04),(.085,.165,.115),m,'flap',.015,e)
    for i in range(6): b=box((-.05,-.10,0),(-.047,.10,.13),w,parent=e); b.location=(.016*i,.012*(i%3)-.01,.045+.012*(i%4)); b.rotation_euler=(.12*(i%3-1),.05*(i%2),0)
    e.location=(.235,.02,g+.86); st=tube([(.24,.10,g+.94),(.19,.135,g+1.15),(.02,.13,g+1.36),(-.10,.05,g+1.485),(-.10,-.05,g+1.46),(.02,-.145,g+1.30),(.19,-.12,g+1.08),(.24,-.08,g+.94)],.013,m,8,'strap'); bpy.context.view_layer.update(); p.on('Spine',st); p.on('Hips',e); return e
def _hat(fn,dz,k=1.05,tilt=0,**kw): return lambda p:fit(fn(**kw),p,dz,k,tilt)
def _mail(p): p.hat=fit(cap(),p,.095,1.06,-4); satchel(p)
def _chef(p): fit(band(mark=(.55,.03,.02)),p,.085,1.05); apron(p)
def _fish(p): p.hat=fit(band((.20,.30,.55)),p,.082,1.10)
def _veg(p): p.hat=fit(kasa(),p,.075,1.05,4)
def _pots(p): p.hat=fit(roundcap(),p,.062,1.12)
WEAR=dict(mailman=_mail,chef=_chef,fish=_fish,veg=_veg,pots=_pots)
# ---------------------------------------------------------------- food
_sushi={}
def nigiri(kind=0,parent=None):
    """rice with a slice of koi; 6 cm long, along X"""
    e=empty('nigiri'); e.parent=parent; r=random.Random(kind); rice=mat('Rice',(.86,.84,.78),.35,Subsurface_Weight=.4,Subsurface_Scale=.004); V=[];F=[]
    def grain(p,d,s=1.):
        k=len(V); d=d.normalized(); a=d.cross(Vector((.3,.5,.8))).normalized(); b=d.cross(a)
        for i,(u,q) in enumerate(((-1,.0),(-.7,.75),(0,1),(.7,.75),(1,0))):
            for j in range(6): t=2*math.pi*j/6; V.append(tuple(p+d*u*.0034*s+(a*math.cos(t)+b*math.sin(t))*q*.0013*s))
        for i in range(4):
            for j in range(6): F.append((k+i*6+j,k+i*6+(j+1)%6,k+(i+1)*6+(j+1)%6,k+(i+1)*6+j))
    for _ in range(620):
        a,b=r.uniform(0,6.28),math.acos(r.uniform(-1,1)); c=lambda x:math.copysign(abs(x)**.6,x); p=Vector((.027*c(math.sin(b)*math.cos(a)),.0125*c(math.sin(b)*math.sin(a)),.011+.0105*c(math.cos(b)))); grain(p,Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,.6))))
    mesh('rice',V,F,rice,True,e); bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(rice); o.scale=(.0265,.012,.0100); o.location=(0,0,.011); o.parent=e; o.data.shade_smooth()
    f=mat('KoiMeat',(.88,.22,.07),.22,Coat_Weight=.6,Subsurface_Weight=.35,Subsurface_Scale=.006); t=f.node_tree; w=t.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=62; w.inputs['Distortion'].default_value=3.5; w.inputs['Detail'].default_value=2; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,.6); t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],w.inputs[0]); cr=t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.72; cr.color_ramp.elements[0].color=(.86,.20,.05,1) if kind%2==0 else (.62,.05,.05,1); cr.color_ramp.elements[1].position=.95; cr.color_ramp.elements[1].color=(.92,.62,.44,1); t.links.new(w.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    n,m=22,10; V=[]
    for i in range(n+1):
        for j in range(m+1): u=2*i/n-1; v=2*j/m-1; x=.036*u*(1-.07*v*v); y=.0155*v*(1-.12*u**4); V.append((x,y,.0245-.0095*abs(u)**3.2-.0065*abs(v)**2.6))
    s=mesh('neta',V,[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)],f,True,e); q=s.modifiers.new('s','SOLIDIFY'); q.thickness=.0055; q.offset=1; b=s.modifiers.new('b','BEVEL'); b.width=.0015; b.segments=2
    if kind%3==1: nori=mat('Nori',(.010,.018,.010),.4); tube_=[]; boxes([((-.004,-.0165,.004),(.004,.0165,.0305))],nori,'nori',.003,e)
    return e
def knife(parent=None):
    """yanagiba, handle at the origin, blade along -Y, edge down"""
    e=empty('knife'); e.parent=parent; st=mat('Steel',(.62,.64,.66),.12,1.); wd=mat('Ho',(.52,.36,.20),.5); hn=mat('Horn',(.015,.013,.012),.3); lathe([(.012,-.06),(.0135,-.02),(.0125,.055)],wd,12,'h',e).rotation_euler=(math.pi/2,0,0); lathe([(.0128,.054),(.0130,.075)],hn,12,'b',e).rotation_euler=(math.pi/2,0,0)
    P=[(.075,.010,-.012),(.10,.013,-.018),(.22,.013,-.018),(.31,.010,-.012),(.352,.004,.002),(.36,.006,.006)]; V=[]
    for y,zt,zb in P: V+=[(-.0014,-y,zt),(.0014,-y,zt),(0,-y,zb)]
    F=[(0,1,2)]+[(3*i+a,3*i+b,3*i+3+b,3*i+3+a) for i in range(5) for a,b in((0,1),(1,2),(2,0))]; mesh('blade',V,F,st,False,e); return e
# ---------------------------------------------------------------- poof
def poof(c,at,t0,size=1.,seed=0,col=(.95,.93,.90),n=34,dur=1.5):
    """a burst of soft smoke balls that swell, rise and thin out"""
    r=random.Random(seed); at=Vector(at); bpy.context.scene.cycles.transparent_max_bounces=81   # fewer turns thick smoke black
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); src=bpy.context.object; tx=bpy.data.textures.new('puff','CLOUDS'); tx.noise_scale=.55; d=src.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.55; me=bpy.data.meshes.new_from_object(src.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(src); me.shade_smooth()
    m=bpy.data.materials.new('Smoke'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=.28; p.inputs['Subsurface Weight'].default_value=.0
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.42; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.5; L.new(iv.outputs[0],pw.inputs[0]); oi=N.new('ShaderNodeObjectInfo'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(pw.outputs[0],mu.inputs[0]); L.new(oi.outputs['Alpha'],mu.inputs[1]); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=4; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],no.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.32; mr.inputs[2].default_value=.62; L.new(no.outputs[0],mr.inputs[0]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(mu.outputs[0],m2.inputs[0]); L.new(mr.outputs[0],m2.inputs[1]); L.new(m2.outputs[0],p.inputs['Alpha']); me.materials.clear(); me.materials.append(m)
    for k in range(n):
        o=link(bpy.data.objects.new('puff',me)); o.visible_shadow=k%8==0; o.visible_diffuse=o.visible_glossy=o.visible_transmission=False; a=r.uniform(0,6.28); z=r.uniform(-.75,1.); q=math.sqrt(max(0,1-z*z*.8)); D=Vector((q*math.cos(a),q*math.sin(a),z)); R=r.uniform(.45,1.)*size; s0=r.uniform(.22,.42)*size; sp=r.uniform(-1.2,1.2); o.rotation_euler=(r.uniform(0,6),r.uniform(0,6),0); dl=r.uniform(0,.07)
        for f,t in c.times():
            u=(t-t0-dl)/dur
            if u<=0 or u>=1: o.hide_render=True
            else: o.hide_render=False
            o.keyframe_insert('hide_render',frame=f); u=min(1,max(0,u)); g=1-(1-u)**4; o.location=at+D*R*g*.95+Vector((0,0,.55*size*u*u+.1*g)); o.scale=(s0*(.25+1.1*g+.4*u),)*3; o.rotation_euler.z=sp*u; o.color=(1,1,1,.95*(1-sm((u-.18)/.82))**1.2)
            for h in('location','scale','rotation_euler','color'): o.keyframe_insert(h,frame=f)
def yam(parent=None):
    """one very large sweet potato, standing on end"""
    e=empty('yam'); e.parent=parent; o=asset('sweet_potato')[0]; c=o.copy(); c.hide_render=False; link(c); c.parent=e; c.location=(0,0,.048); return e
