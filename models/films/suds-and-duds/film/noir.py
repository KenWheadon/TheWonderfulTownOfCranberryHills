"""Places and things for AL DENTE: a wet night street, Shrimp's office, the chief's office, a rotary phone, the client, pearls, a badge, a fork, muzzle flashes."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, bank as BK, food as FD, folk as FO, crowd as CR, people as Q, setpieces as SP
from base import box, boxes, mesh, tube, lathe, texmat
from people import mat, prim, link, cloth
V=Vector; pi=math.pi; WALK=BK.WALK; YS=BK.YS
def spot(at,to,watts,deg=50,col=(1,1,1),soft=.05,blend=.35):
    l=bpy.data.lights.new('Sp','SPOT'); l.energy=watts; l.color=col; l.shadow_soft_size=soft; l.spot_size=math.radians(deg); l.spot_blend=blend; o=link(bpy.data.objects.new('Sp',l)); o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); return o
def point(at,watts,col,soft=.1): l=bpy.data.lights.new('Pt','POINT'); l.energy=watts; l.color=col; l.shadow_soft_size=soft; o=link(bpy.data.objects.new('Pt',l)); o.location=at; o.visible_glossy=False; return o
def night(col=(.010,.016,.036),k=1.): w=bpy.context.scene.world.node_tree.nodes['Background']; w.inputs[0].default_value=(*col,1); w.inputs[1].default_value=k
def pick(n,want,off,at,turn=0,scale=1.,tilt=0):
    """some of the parts of an asset, moved by off first. Returns the objects"""
    M=Matrix.Translation(at)@Matrix.Rotation(math.radians(turn),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Scale(scale,4)@Matrix.Translation(off); L=[]
    for o in base.asset(n):
        if want(o.name): c=o.copy(); c.hide_render=False; link(c); c.matrix_world=M@o.matrix_world; L.append(c)
    return L
def hydrant(at): return pick('fire_hydrant',lambda n:'aged' not in n,(.30,0,0),at,-60,1.12)
def neon(s,at,size,col,power=9,rot=(90,0,0)):
    m=mat('Neon'+s,col,.4,0,power) if 0 else bpy.data.materials.new('Neon'+s); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=power; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); o=SP.text(s,at,size,m,rot,.0,'SemiBold'); o.data.fill_mode='NONE'; o.data.bevel_depth=size*.030; return o
def wetten(m,lo=.10,hi=.42,scale=.9):
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.44; r.inputs[2].default_value=.60; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi; L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Roughness'])
    c=p.inputs['Base Color']; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(.42,.44,.50,1)
    if c.links: L.new(c.links[0].from_socket,x.inputs[6])
    else: x.inputs[6].default_value=c.default_value
    L.new(x.outputs[2],c); p.inputs['Specular IOR Level'].default_value=.8
HYD=V((12.2,1.35,WALK)); CLEAR=[]      # x of lamps and trees that would stand in front of this shot
def street(res,spp,hyd=True):
    put=BK.put; BK.put=lambda n,*a,**k: None if (a and a[0][0] in CLEAR) or n in('fire_hydrant','metal_trash_can') or not os.path.exists(base.DL+n) else put(n,*a,**k)
    try: BK.street()
    finally: BK.put=put
    base.stage(res,spp); night(); D=bpy.data.materials
    for n in('Asphalt','Walk'): wetten(D[n])
    14.9 in CLEAR or put('street_lamp_01',(14.9,.25,WALK),0); lampc=(1.,.68,.34)
    for x in(9.,14.9): spot((x,.25,WALK+3.45),(x+.0,1.2,0),1000,118,lampc,.10,.6)
    spot((8.6,-2.6,4.6),(11.2,1.4,.9),900,50,(1.,.74,.44),.18,.8)
    for x in(-7.2,20.5): spot((x,.25,WALK+3.45),(x,1.2,0),420,120,lampc,.10,.6)
    # shop windows with somebody's light still on
    lit=BK.mat('LitPane',(.9,.6,.3),.5,0,0); t=lit.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.42,.11,1); g=t.nodes.new('ShaderNodeNewGeometry'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; t.links.new(g.outputs['Position'],n.inputs[0]); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.10; r.inputs[4].default_value=.55; t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],e.inputs[1]); t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    q=12.2/5
    for i,on in enumerate((0,1,0,1,1)):
        x=5.8+(i+.5)*q
        if on: box((x-.80,YS-.055,.56),(x+.80,YS-.045,2.65),lit)
        boxes([((x+u-.022,YS-.09,.5),(x+u+.022,YS-.05,2.7),0) for u in(-.8,-.27,.27,.8)]+[((x-.85,YS-.09,z-.022),(x+.85,YS-.05,z+.022),0) for z in(.52,1.95,2.68)],[mat('Mull',(.05,.10,.07),.4)],'mull')
    for x,z in((9.5,4.5),(14.35,7.4),(1.75,5.0),(21,4.5),(24.2,7.4)): box((x-.43,YS-.075,z),(x+.43,YS-.065,z+1.6),lit)
    neon('OYSTER BAR',(12.0,YS-.17,3.40),.52,(1.,.10,.07),8)
    G.area((12,YS-.9,3.3),(12,1.2,.4),1.6,70,(1,.16,.10)); G.area((10.5,-6.5,3.4),(11.6,1.3,1.0),3.5,110,(.35,.52,1.)); G.area((17.5,2.5,3.8),(11.,1.2,1.2),1.6,240,(.45,.62,1.))
    pick('metal_trash_can',lambda n:'rust' not in n,(-.5,0,0),(15.9,3.9,WALK)); return hydrant(HYD) if hyd else []
# ------------------------------------------------------------------ the two offices. The desk runs along X at y=.55; the boss stands behind it at y=1.45 facing -Y
SIGN=[None]; TITLE=['AL DENTE',.30]
DT=.79*1.04; DY=.55; X0,X1,Y0,Y1,HH=-2.7,2.7,-2.7,2.7,2.95; DOOR=(.95,Y0)
def blind_window(y0,y1,z0,z1,m,x=X0):
    fr=mat('WinFrame',(.10,.06,.04),.45); n=24; it=[]
    for y in(y0-.07,y1): boxes([((x-.10,y,z0-.07),(x+.05,y+.07,z1+.07),0)],[fr],'wf')
    for z in(z0-.07,z1): boxes([((x-.10,y0-.07,z),(x+.05,y1+.07,z+.07),0)],[fr],'wf')
    P=[];F=[]; a=math.radians(26); w=.026
    for i in range(n):
        z=z0+(i+.5)*(z1-z0)/n; k=len(P); P+=[(x+.02-w*math.cos(a),y0,z-w*math.sin(a)),(x+.02-w*math.cos(a),y1,z-w*math.sin(a)),(x+.02+w*math.cos(a),y1,z+w*math.sin(a)),(x+.02+w*math.cos(a),y0,z+w*math.sin(a))]; F.append((k,k+1,k+2,k+3))
    mesh('slats',P,F,m,False)
def office(chief=False,open_=True,lamp=True,door=0.,bright=1.):
    """open_: the +X wall is left out, for a camera standing there"""
    base.stage((768,432),6); night((.012,.014,.02)); wall=texmat('OWall','brushed_concrete',2.6,(1.05,1.10,.80) if chief else (1.25,.98,.68),bump=.25); low=mat('Wains',(.10,.055,.03) if not chief else (.045,.075,.05),.38); floor=texmat('OFloor','wood_floor',2.0,(.55,.42,.34)); wd=mat('DarkWood',(.085,.040,.020),.35); cr=mat('Ceil',(.30,.27,.22),.9)
    box((X0,Y0,-.05),(X1+1.6,Y1,0),floor); box((X0,Y0,HH),(X1,Y1,HH+.05),cr); box((X0,Y1,0),(X1+1.6,Y1+.1,HH),wall)
    wy0,wy1,wz0,wz1=-.30,1.55,1.00,2.35
    boxes([((X0-.1,Y0,0),(X0,wy0,HH),0),((X0-.1,wy1,0),(X0,Y1,HH),0),((X0-.1,wy0,0),(X0,wy1,wz0),0),((X0-.1,wy0,wz1),(X0,wy1,HH),0)],[wall],'lw')
    dx0,dx1=DOOR[0]-.47,DOOR[0]+.47; boxes([((X0,Y0-.1,0),(dx0,Y0,HH),0),((dx1,Y0-.1,0),(X1,Y0,HH),0),((dx0,Y0-.1,2.15),(dx1,Y0,HH),0)],[wall],'fw')
    if not open_: box((X1,Y0,0),(X1+.1,Y1,HH),wall); box((X1-.02,Y0,0),(X1,Y1,.95),low)
    box((X0,Y1-.02,0),(X1+1.6,Y1,.95),low); box((X0,Y1-.035,.95),(X1+1.6,Y1,1.0),wd); box((X0,Y0,0),(X0+.02,Y1,.95),low); boxes([((X0,Y0,0),(dx0-.09,Y0+.02,.95),0),((dx1+.09,Y0,0),(X1,Y0+.02,.95),0),((dx0-.09,Y0,0),(dx0,Y0+.035,2.24),1),((dx1,Y0,0),(dx1+.09,Y0+.035,2.24),1),((dx0,Y0,2.15),(dx1,Y0+.035,2.24),1)],[low,wd],'fl')
    blind_window(wy0,wy1,wz0,wz1,mat('Slat',(.55,.48,.36),.5)); box((X0-3.2,-6,-1),(X0-3.1,8,6),mat('Outside',(.02,.03,.06),.9))
    # the door, with its frosted glass, lit from the corridor
    h=base.empty('door',(dx0,Y0-.03,0)); h.rotation_euler=(0,0,-door*1.75 if 0 else door*1.45)
    gl=bpy.data.materials.new('Frost'); gl.use_nodes=True; p=gl.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.75,.72,.6,1); p.inputs['Roughness'].default_value=.35; p.inputs['Emission Color'].default_value=(1,.80,.48,1); p.inputs['Emission Strength'].default_value=1.0
    W=dx1-dx0; boxes([((0,-.02,0),(W,.02,1.05),0),((0,-.02,1.95),(W,.02,2.14),0),((0,-.02,1.05),(.12,.02,1.95),0),((W-.12,-.02,1.05),(W,.02,1.95),0)],[wd],'dr',0,h); box((.12,-.006,1.05),(W-.12,.006,1.95),gl,'glass',0,h); kb=lathe([(.0,.07),(.022,.066),(.028,.05),(.012,.035),(.012,0)],mat('Knob',(.75,.52,.2),.25,1.),20); kb.parent=h; kb.rotation_euler=(-pi/2,0,0); kb.location=(W-.06,.02,.98)
    k=mat('DoorInk',(.02,.015,.01),.6)
    for s,z,sz in SIGN[0] or ((('CHIEF',1.52,.13),) if chief else (('SHRIMP',1.60,.135),('DETECTIVE',1.43,.088))): t=SP.text(s,(0,0,0),sz,k,(90,0,0),.001); t.parent=h; t.location=(W/2,-.009 if SIGN[0] else .009,z)
    if door>0: box((dx0-1.5,Y0-2.2,-.05),(dx1+1.5,Y0-.1,0),floor); box((dx0-1.5,Y0-2.3,0),(dx1+1.5,Y0-2.2,HH),mat('Hall',(.55,.42,.24),.8)); G.area((DOOR[0],Y0-1.5,2.7),(DOOR[0],Y0+.4,.8),.7,70,(1,.76,.45))
    # furniture
    base.put('metal_office_desk',(0,DY,0),180,1.04); 
    if chief: base.put('vintage_cabinet_01',(1.55,2.40,0),0,.85); base.put('wall_clock',(-.62,Y1-.02,2.15),0,1.3)
    elif SIGN[0]: base.put('drawer_cabinet',(2.15,2.42,0),0,.95)
    if not chief and not SIGN[0]: base.put('drawer_cabinet',(-1.85,2.42,0),0,.95); SIGN[0] or (base.put('wall_clock',(.80,Y1-.02,2.12),0,1.3), base.put('wooden_bookshelf_worn',(2.0,2.38,0),0,.95))
    base.put('GreenChair_01',(-1.5,-1.7,0),140); hat=base.put('office_notepads',(.62 if chief else .72,DY-.02,DT),20,.8,part='yellow_pad')
    # the street's lamp through the blinds, a lamp over the desk, and a cold fill
    k_=bright; o=spot((X0-2.9,.62-1.05,3.05),(.1,1.05,.95),4200*k_,50,(1.,.80,.52),.035,.3); spot((0,DY+.1,2.75),(0,DY+.2,0),70*k_,120,(1,.72,.42),.12,.8); G.area((2.5,-2.0,2.5),(0,.8,1.2),1.8,42*k_,(.45,.58,1.)); G.area((-1.2,-1.8,2.5),(0,1.4,1.4),1.,34*k_,(1,.82,.62)); G.area((1.6,2.4,2.6),(0,1.,1.5),.7,34*k_,(.55,.68,1.)); return h
def lamp(at): return pick('desk_lamp_arm_01',lambda n:True,(0,0,.09),at,150,.72)
def fern(at): pot=lathe([(.062,0),(.075,.02),(.088,.12),(.092,.13),(.080,.13),(.078,.115),(.0,.112)],mat('Terra',(.45,.15,.06),.75),36); pot.location=at; bpy.context.view_layer.update(); return pick('fern_02',lambda n:n.endswith('_b'),(.03,.02,0),V(at)+V((0,0,.115)),0,.62)+[pot]
def phone(at,turn=0):
    """a black rotary telephone. Returns the parts; the last one is the handset"""
    k=mat('Bakelite',(.012,.011,.012),.12,Coat_Weight=.6); br=mat('Knob',(.75,.52,.2),.25,1.); iv=mat('DialCard',(.80,.75,.62),.5); M=Matrix.Translation(at)@Matrix.Rotation(math.radians(turn),4,'Z'); L=[]
    prof=[(0,.105,.085),(.012,.108,.088),(.030,.100,.080),(.065,.070,.056),(.095,.052,.042),(.112,.048,.038),(.118,.040,.030)]; n=36; P=[]
    for z,a,b in prof:
        for j in range(n): t=2*pi*j/n; c,s=math.cos(t),math.sin(t); P.append((a*abs(c)**.6*math.copysign(1,c),b*abs(s)**.6*math.copysign(1,s),z))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]+[tuple(range((len(prof)-1)*n,len(prof)*n))]; L.append(mesh('phone',P,F,k)); D=Matrix.Translation((0,-.070,.055))@Matrix.Rotation(math.radians(56),4,'X')
    a=lathe([(.0,.004),(.046,.004),(.048,0),(.0,0)],iv,40); a.matrix_world=D; L.append(a); b=lathe([(.018,.012),(.044,.010),(.046,.006),(.018,.006)],br,40,cap=False); b.matrix_world=D; L.append(b); c=lathe([(.0,.014),(.017,.013),(.019,.004)],k,30); c.matrix_world=D; L.append(c)
    for i in range(10): t=.6+i*.52; q=lathe([(.0,.0125),(.0058,.0125),(.0058,.011)],k,14); q.matrix_world=D@Matrix.Translation((.032*math.cos(t),.032*math.sin(t),0)); L.append(q)
    for sx in(-1,1): L.append(tube([(sx*.040,0,.108),(sx*.052,0,.128),(sx*.050,-.026,.142)],.007,k,10)); L.append(tube([(sx*.040,0,.108),(sx*.052,0,.128),(sx*.050,.026,.142)],.007,k,10))
    H=[tube([(-.088,0,.158),(-.06,0,.168),(0,0,.173),(.06,0,.168),(.088,0,.158)],.0135,k,16)]
    for sx in(-1,1): e=lathe([(.0,-.034),(.030,-.032),(.033,-.022),(.026,-.004),(.014,.010),(.0,.014)],k,30); e.location=(sx*.098,0,.156); e.rotation_euler=(0,sx*.18,0); H.append(e)
    bpy.context.view_layer.update(); import props as K; h=K.join(H,'handset'); h.name='handset'
    for o in L: o.matrix_world=M@o.matrix_world
    h.matrix_world=M; return L+[h]
def cord(a,b,m=None):
    P=[]; a,b=V(a),V(b); n=150
    for i in range(n): u=i/(n-1); c=a.lerp(b,u)+V((0,0,-.10*math.sin(pi*u))); P.append(tuple(c+V((.007*math.cos(i*1.0),0,.007*math.sin(i*1.0)))))
    return tube(P,.0022,mat('Bakelite',(.012,.011,.012),.12),6)
# ------------------------------------------------------------------ people and keepsakes
def beads(R=(.075,.066),n=30,r=.0062,sag=0.,m=None):
    pm=mat('Pearl',(.88,.82,.74),.18,Coat_Weight=1.,Sheen_Weight=.3,Subsurface_Weight=.2,Subsurface_Scale=.004); L=[]; 
    for i in range(n): a=2*pi*i/n; o=prim('sph',V((R[0]*math.cos(a),R[1]*math.sin(a),-sag*max(0,-math.sin(a))**1.5)),(r,r,r),pm,bevel=0,seg=12); L.append(o)
    import props as K; bpy.context.view_layer.update(); return K.join(L,'pearls')
def client():
    h=FO.Folk(dict(CR.base,shape={**FO.fem('caucasian',.12),'head/head-oval':.5,'nose/nose-scale-depth-incr':.1,'mouth/mouth-scale-vert-incr':.4},skin='skin_young_caucasian_female.jpg',eye_colour='eyes_green.png',eyebrows='eyebrows_eyebrow003',hair='hair_toigo_curled_under_bob',base={'eye-left-slit':.35,'eye-right-slit':.35,'mouth-corner-puller':.1},dress=[('outfit_toigo_halter_dress_midi',cloth((.30,.012,.020),rough=.45),None),('shoes_shoes04',None,None)])); CR.finish(h); FO.grey_hair(h,(.012,.008,.007),(.10,.055,.035),.6)
    b=h.rig.data.bones; nk=b['Neck'].head_local; T=np.array([v.co for v in h.parts['body'].data.vertices]) if 'body' in h.parts else None; L=[]
    for z,R,sag in((.030,(.064,.062),.030),(.012,(.078,.076),.052)): q=beads(R,38 if R[0]>.07 else 32,.0062,sag); q.location=nk+V((0,-.004,z)); L.append(q)
    h.rigid('Neck',L,'pearls'); return h
def badge():
    g=mat('Badge',(.85,.62,.22),.22,1.); P=[]; n=60
    for z in(0,.006):
        for j in range(n): a=2*pi*j/n; r=.040+.0065*abs(math.cos(a*3.5))**3; P.append((r*math.sin(a),r*1.12*math.cos(a),z))
    a=mesh('badge',P,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))],g,False); k=mat('BadgeInk',(.05,.03,.01),.5); L=[a]+[SP.text(s,(0,y,.0075),z,k,(0,0,0),.0012) for s,y,z in(('POLICE',.012,.0165),('SHRIMP',-.010,.0125))]; bpy.context.view_layer.update(); import props as K; return K.join(L,'badgeO')
def fork():
    s=mat('Silver',(.80,.79,.76),.16,1.); L=[tube([(0,0,-.13),(0,.004,-.08),(0,0,-.02),(0,-.004,.0)],.0034,s,10)]
    for x in(-.0105,-.0035,.0035,.0105): L.append(tube([(x*.3,-.004,0),(x,-.008,.014),(x,-.004,.034),(x,.004,.055)],.0014,s,8))
    bpy.context.view_layer.update(); import props as K; return K.join(L,'fork')
def star():
    """the flame at the muzzle, pointing along -Y"""
    m=bpy.data.materials.new('MuzzleFire'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.62,.20,1); e.inputs[1].default_value=26; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); P=[];F=[]; r=random.Random(3)
    for d,L,w in [((0,-1,0),.30,.050)]+[((math.cos(a)*.8,-.55,math.sin(a)*.8),r.uniform(.11,.19),.022) for a in np.arange(0,6.2,.9)]:
        d=V(d).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); c=len(P); P+=[tuple(d*L)]+[tuple(d*L*.25+(u*math.cos(k*pi/3)+v*math.sin(k*pi/3))*w) for k in range(6)]+[(0,0,0)]; F+=[(c,c+1+k,c+1+(k+1)%6) for k in range(6)]+[(c+7,c+1+(k+1)%6,c+1+k) for k in range(6)]
    o=link(bpy.data.objects.new('muzzle',FD.mesh('muzzle',P,F,m,False))); o.visible_shadow=False; return o
def mirror(at,turn,k=1.95):
    """a gilt mirror whose glass is real. Hangs with its back on the wall"""
    L=pick('ornate_mirror_01',lambda n:True,(0,0,.04),at,turn,k); return L
def card(res,spp):
    """the end card: AL DENTE in noodles, on a checked tablecloth"""
    import spag
    base.stage(res,spp); night((.05,.045,.04)); t_=bpy.data.materials.new('Cloth'); t_.use_nodes=True; t=t_.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); o=[]
    for k in(0,1):
        m=N.new('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=7.5; L.new(s.outputs[k],m.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='FRACT'; L.new(m.outputs[0],f.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='GREATER_THAN'; q.inputs[1].default_value=.5; L.new(f.outputs[0],q.inputs[0]); o.append(q)
    a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(o[0].outputs[0],a.inputs[0]); L.new(o[1].outputs[0],a.inputs[1]); d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=2; L.new(a.outputs[0],d.inputs[0]); r=N.new('ShaderNodeMix'); r.data_type='RGBA'; L.new(d.outputs[0],r.inputs[0]); r.inputs[6].default_value=(.62,.58,.50,1); r.inputs[7].default_value=(.42,.018,.018,1); L.new(r.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9; p.inputs['Sheen Weight'].default_value=.3
    box((-3,-3,-.02),(3,3,0),t_); pa=spag.pasta(); rg=np.random.default_rng(4); w=0
    tx=SP.text(TITLE[0],(0,0,0),TITLE[1],pa,(0,0,0),0.,'ExtraBold'); bpy.context.view_layer.update(); c=tx.data; c.fill_mode='FRONT'; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(tx.evaluated_get(dg)); me.calc_loop_triangles(); v=np.array([x.co for x in me.vertices]); f=np.array([x.vertices for x in me.loop_triangles]); T=v[f]; bpy.data.objects.remove(tx)
    A=np.abs(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2]); k=rg.choice(len(T),30000,p=A/A.sum()); u,q=rg.random((2,30000)); fl=u+q>1; u[fl],q[fl]=1-u[fl],1-q[fl]; P=T[k,0]+(T[k,1]-T[k,0])*u[:,None]+(T[k,2]-T[k,0])*q[:,None]; P[:,2]=.012+rg.random(30000)*.022
    s=object.__new__(spag.Spag); s.sides=7; s.rad=.0052
    from scipy.spatial import cKDTree
    tr=cKDTree(P[:,:2]); n=620; pt=P[rg.integers(0,len(P),n)].copy(); h=rg.uniform(0,6.28,n); W=[pt.copy()]
    for i in range(34):
        h+=rg.normal(0,.30,n); nx=pt+np.stack([np.cos(h),np.sin(h),0*h],1)*.0095; dd,_=tr.query(nx[:,:2]); bad=dd>.0045; h=np.where(bad,h+rg.uniform(1.2,2.4,n),h); pt=np.where(bad[:,None],pt+np.stack([np.cos(h),np.sin(h),0*h],1)*.003,nx); W.append(pt.copy())
    v,F=s.skin(np.stack(W,1)); me=bpy.data.meshes.new('title'); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(pa); link(bpy.data.objects.new('title',me)); a=me.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(v),.02,np.float32))
    r=random.Random(5)
    for i,(x,y) in enumerate(((-.93,-.20),(.90,.23),(.80,-.24))): link(bpy.data.objects.new('ball',FD.blob(i+3,.052,FD.BEEF(),squash=.92,sub=3,amp=.22))).location=(x,y,.045)
    fk=fork(); fk.scale=(2.1,)*3; fk.location=(1.03,-.06,.015); fk.rotation_euler=(-pi/2+.0,0,0); g=__import__('shrimp').revolver(); g.scale=(.95,)*3; g.matrix_world=Matrix.Translation((-.02,-.235,.03))@Matrix.Rotation(-pi/2+.1,4,'Z')@Matrix.Rotation(pi/2,4,'Y')
    spot((-1.4,1.6,2.0),(0,0,0),190,60,(1.,.80,.55),.12,.9); G.area((1.4,-1.,1.8),(0,0,0),1.,14,(.6,.7,1.))
