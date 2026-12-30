"""Chez Bernard: a small candle-lit restaurant at night. Also the waiter, the bag of chips and the chalkboard."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric, cloth
import props as K, setpieces as S, gear as G, kitset as KS
V=Vector; pi=math.pi; LIB=KS.HERE+'/lib'
X0,X1,Y0,Y1,H=-5.2,5.2,-4.8,3.3,3.1
TABLES=[(-3.2,1.75),(3.0,1.85),(-3.5,-2.0),(3.7,-1.7),(-1.15,2.35)]
def noisy(name,a,b,scale,rough=.7,stretch=(1,1,1),bump=.2):
    m=mat(name,a,rough); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.70; r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].color=(*b,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.004; L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
def lathe(pr,m,at,n=32,name='lathe'):
    P=[(r*math.cos(2*pi*j/n),r*math.sin(2*pi*j/n),z) for r,z in pr for j in range(n)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new(name,me)); o.location=at; return o
def table(at,R=.40,h=.76,near=False):
    """round table with a white cloth, a candle, and glasses"""
    c=fabric('Cloth',(.80,.78,.73),.9,420,.3); n=96; P=[];F=[]; rows=[(0.,h),(.6*R,h),(.93*R,h),(R,h-.004),(R*1.012,h-.02)]+[(R*(1.02+.10*u),h-.02-.36*u) for u in np.linspace(.1,1,9)]
    for i,(r,z) in enumerate(rows):
        for j in range(n): a=2*pi*j/n; u=max(0,(h-.02-z)/.36); w=1+u*(.085*math.sin(a*11+at[0]*3)+.03*math.sin(a*5+1)); P.append((r*w*math.cos(a),r*w*math.sin(a),z+.012*u*math.cos(a*11)))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(rows)-1) for j in range(n)]; me=bpy.data.meshes.new('cloth'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(c); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); o=link(bpy.data.objects.new('cloth',me)); o.location=(*at,0)
    k=mat('Iron',(.02,.02,.022),.4,.6); prim('cyl',V((*at,h/2)),(.07,.07,h-.03),k,bevel=0); prim('cyl',V((*at,.015)),(.46,.46,.03),k,bevel=.008,seg=40)
    x,y=(at[0]+.02,at[1]+.20) if near else at; candle((x,y,h)); g=mat('Glass',(.93,.96,.96),.02,Alpha=.16,Coat_Weight=1.)
    for dx,dy in(((-.27,.13),(.27,.13)) if near else ((-.18,.12),(.18,-.12))): lathe([(.0,.002),(.032,.002),(.030,.005),(.004,.010),(.0035,.085),(.012,.092),(.030,.112),(.036,.140),(.032,.178),(.0305,.180)],g,(at[0]+dx,at[1]+dy,h),name='wine')
def candle(at):
    w=mat('Wax',(.85,.78,.62),.5,Subsurface_Weight=.4,Subsurface_Scale=.02); b=mat('Brass',(.72,.48,.18),.25,1.); lathe([(0,.0),(.045,.0),(.047,.006),(.018,.012),(.011,.03),(.018,.05),(.019,.062),(0,.062)],b,at); prim('cyl',V(at)+V((0,0,.125)),(.022,.022,.13),w,bevel=.002); f=mat('Flame',(1.,.55,.16),.5,emit=26); lathe([(0,.0),(.005,.008),(.0062,.015),(.0038,.028),(.0,.042)],f,V(at)+V((0,0,.193)),12)
    l=bpy.data.lights.new('candle','POINT'); l.energy=2.2; l.color=(1.,.60,.27); l.shadow_soft_size=.03; o=link(bpy.data.objects.new('candle',l)); o.location=V(at)+V((0,0,.26)); o.visible_camera=False
def pendant(x,y,z=2.15,w=26):
    b=mat('Brass',(.72,.48,.18),.25,1.); sh=mat('Shade',(.018,.060,.045),.35,Coat_Weight=.5); o=lathe([(.02,.16),(.035,.155),(.06,.13),(.13,.06),(.17,.0),(.168,-.002)],sh,(x,y,z)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.004; prim('cyl',V((x,y,(z+.16+H)/2)),(.008,.008,H-z-.16),b,bevel=0); prim('sph',V((x,y,z+.035)),(.075,.075,.075),mat('Bulb',(1.,.78,.48),.4,emit=14),seg=16)
    l=bpy.data.lights.new('pend','SPOT'); l.energy=w*7; l.spot_size=2.2; l.spot_blend=.8; l.color=(1.,.80,.56); l.shadow_soft_size=.09; q=link(bpy.data.objects.new('pend',l)); q.location=(x,y,z-.01); q.visible_camera=False
def frame(x,z,w,h,col):
    b=mat('Brass',(.72,.48,.18),.25,1.); y=Y1-.01; prim('box',V((x,y-.02,z)),(w+.09,.04,h+.09),b,bevel=.012); q=noisy('Art%.2f%.2f'%(x,z),col[0],col[1],1.6+w,.6,(1,1,1.6),.1); prim('box',V((x,y-.043,z)),(w,.006,h),q,bevel=0)
def board(end=False):
    """the specials"""
    x,z=.80,1.86; prim('box',V((x,Y1-.03,z)),(1.02,.04,1.02),mat('BoardF',(.16,.08,.04),.5),bevel=.01); prim('box',V((x,Y1-.053,z)),(.92,.012,.92),noisy('Slate',(.018,.022,.020),(.035,.042,.038),3,.85),bevel=0); c=mat('Chalk',(.85,.85,.80),.9); o=mat('ChalkO',(1.,.50,.12),.9); y=Y1-.0605
    S.text('TONIGHT',(x,y,z+.31),.125,c,(90,0,0),0,'Bold'); S.text('DUCK',(x,y,z+.09),.225,o,(90,0,0),0); S.text("A L'ORANGE",(x,y,z-.09),.105,c,(90,0,0),0,'Bold')
    if end:
        for a in(.10,-.06): q=prim('box',V((x,y-.002,z+.02)),(.86,.002,.030),mat('ChalkR',(.85,.06,.04),.9),(0,a*2.2,0),0)
        S.text('SOUP',(x,y,z-.30),.20,c,(90,0,0),0)
    else: S.text('$24',(x,y,z-.29),.13,c,(90,0,0),0,'Bold')
def build(end=False,near=True):
    fl=KS.mat_from(LIB,'floor.walnut'); KS.quad('Floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],fl,.7)
    gr=noisy('WallG',(.012,.055,.045),(.020,.078,.062),1.3,.75); wd=noisy('Wains',(.050,.020,.009),(.115,.050,.022),7,.38,(1,1,.10),.25); S.box((X0,Y1,0),(X1,Y1+.1,H),gr); S.box((X1,Y0,0),(X1+.1,Y1,H),gr); S.box((X0,Y0-.1,0),(X1,Y0,H),gr); S.box((X0,Y0,H),(X1,Y1,H+.05),mat('Ceil',(.10,.075,.055),.9))
    S.box((X0,Y1-.03,0),(X1,Y1,1.08),wd); S.box((X1-.03,Y0,0),(X1,Y1,1.08),wd); prim('box',V((0,Y1-.035,1.10)),(X1-X0,.07,.045),wd,bevel=.01); prim('box',V((X1-.035,(Y0+Y1)/2,1.10)),(.07,Y1-Y0,.045),wd,bevel=.01)
    for i in range(17): x=X0+.32+.60*i; prim('box',V((x,Y1-.036,.58)),(.46,.016,.74),wd,bevel=.008)
    for i in range(13): y=Y0+.32+.60*i; prim('box',V((X1-.036,y,.58)),(.016,.46,.74),wd,bevel=.008)
    # window on the street, left
    f=mat('FrameD',(.05,.022,.011),.4); n=mat('Night',(.01,.01,.012),.5); t=n.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1.7; L.new(g.outputs['Position'],v.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.04; r.inputs[2].default_value=.15; r.inputs[3].default_value=.9; r.inputs[4].default_value=0; L.new(v.outputs['Distance'],r.inputs[0]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(r.outputs[0],m.inputs[0]); m.inputs[6].default_value=(.008,.016,.045,1); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=(1.,.55,.22,1); L.new(hs.outputs[0],m.inputs[7]); sp=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.42; mr.inputs[4].default_value=.55; L.new(sp.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Hue']); L.new(m.outputs[2],N['Principled BSDF'].inputs['Emission Color']); N['Principled BSDF'].inputs['Emission Strength'].default_value=1.2; S.box((X0-1.6,Y0-2,-.2),(X0-1.5,Y1+2,3.6),n)
    S.box((X0-.1,Y0,0),(X0,Y1,.70),wd); S.box((X0-.1,Y0,2.6),(X0,Y1,H),gr); S.box((X0-.06,Y0,.7),(X0-.05,Y1,2.6),mat('PaneG',(.02,.025,.03),.04,Alpha=.2))
    for y in np.arange(Y0,Y1,1.15): S.box((X0-.09,y,.7),(X0+.02,y+.07,2.6),f)
    S.box((X0-.09,Y0,1.9),(X0+.02,Y1,1.95),f)
    for x,z,w,h,c in((-3.9,1.95,.55,.70,((.45,.16,.05),(.08,.12,.10))),(-2.95,1.95,.55,.70,((.50,.33,.10),(.10,.03,.02))),(-1.15,1.95,1.05,.72,((.05,.12,.20),(.55,.42,.25))),(2.35,1.95,.70,.70,((.45,.10,.05),(.65,.45,.20))),(3.75,1.95,.95,.70,((.06,.16,.12),(.55,.50,.33)))): frame(x,z,w,h,c)
    board(end)
    for i,(x,y) in enumerate(TABLES):
        table((x,y)); pendant(x,y,2.15,16)
        for a in((20,200) if i%2 else (-15,160)): r=math.radians(a); KS.place(LIB,dict(asset='chair.dining',at=(x+.66*math.cos(r),y+.66*math.sin(r),0),turn=a-90+(0 if True else 180)))
    for at in((-4.6,2.7,0),(4.6,2.75,0)): KS.place(LIB,dict(asset='plant.floor-tall',at=at))
    if near: table((0,0),near=True); pendant(0,.05,2.42,20)
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.42,.34,1); w.node_tree.nodes['Background'].inputs[1].default_value=.10
def light():
    G.area((-1.6,-3.6,2.7),(-.6,0,1.2),1.6,64,(1.,.84,.66)); G.area((2.6,-3.0,2.6),(.8,0,1.2),1.4,44,(1.,.80,.60)); G.area((-2.9,1.9,2.6),(-.9,0,1.5),.7,22,(.55,.72,1.)); G.area((2.9,2.2,2.6),(.9,0,1.3),.7,24,(1.,.62,.36)); G.area((.0,1.9,2.9),(0,3.3,1.7),1.2,18,(1.,.80,.58))
def chips():
    """a pillow bag, 20 cm wide, standing, front to -Y"""
    f=mat('Foil',(.86,.50,.03),.24,.55,Coat_Weight=.5); n=24; P=[];F=[]
    for s in(-1,1):
        for i in range(n+1):
            for j in range(n+1): u,v=i/n*2-1,j/n*2-1; e=max(0,1-abs(u)**3)**.6*max(0,1-abs(v)**4)**.6; P.append((u*.100*(1-.05*math.cos(v*2)),s*(.036*e+.0015)*(1+.12*math.sin(u*9+v*5)*math.sin(v*11+s)),v*.135+(.004*math.sin(u*40) if abs(v)>.93 else 0)))
    q=lambda s,i,j:s*(n+1)**2+i*(n+1)+j; F=[(q(0,i,j),q(0,i+1,j),q(0,i+1,j+1),q(0,i,j+1)) for i in range(n) for j in range(n)]+[(q(1,i,j+1),q(1,i+1,j+1),q(1,i+1,j),q(1,i,j)) for i in range(n) for j in range(n)]; me=bpy.data.meshes.new('bag'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(f); o=link(bpy.data.objects.new('bag',me)); e=link(bpy.data.objects.new('chips',None)); e.rotation_mode='QUATERNION'
    r=mat('ChipR',(.60,.02,.02),.35); b=prim('sph',V((0,-.0375,.005)),(.150,.010,.095),r,seg=32); t=S.text('CHIPS',(0,-.0445,.005),.050,mat('White',(.9,.9,.88),.4),(90,0,0),.0005); 
    for x in(o,b,t): x.parent=e
    return e
def waiter():
    import folk as FO, crowd as CR
    from people import shape
    h=FO.Folk(dict(CR.base,shape={**shape('caucasian',.75,'average','average',.5),'head/head-oval':.6,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'neck/neck-scale-vert-incr':.4,'chin/chin-prominent-incr':.3},skin='skin_old_caucasian_male.jpg',eye_colour='eyes_ice.png',eyebrows='eyebrows_eyebrow008',hair='hair_short02',base={'eyebrows-left-up':.45,'eyebrows-right-up':.45,'eye-left-slit':.45,'eye-right-slit':.45,'mouth-depression':.35},dress=[('outfit_toigo_suit_with_jacket_and_bowtie',None,None),('shoes_shoes01',cloth((.015,.015,.017),rough=.35),None)])); CR.finish(h); FO.grey_hair(h,(.10,.10,.10),(.62,.61,.59))
    # a waxed moustache
    from setpieces import curves
    mc=h.sk_mouth; rng=random.Random(2); L=[]
    for i in range(260):
        sd=rng.choice((-1,1)); o=rng.random(); a=rng.uniform(-.004,.005); q=[]
        for u in np.linspace(0,1,9): q.append((sd*(.004+.046*u*(.45+.55*o)),mc.y-.010-.004*math.sin(u*pi)+.020*u*u,mc.z+.0155+a*(1-u*.9)-.007*math.sin(u*pi*.8)+.017*u**4*(.45+.55*o)))
        L.append((q,False))
    h.weld('tache',curves(L,.0008,mat('Tache',(.20,.19,.18),.5),'tache',1),'Head'); return h
