"""The sushi bar at night: hinoki counter, cedar walls, paper windows, lanterns. Metres. The door is at +Y, the counter at -Y."""
import bpy, math, os, random
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
import props as K
DL=os.path.expanduser('~/w/dl/ph/'); W2,D2,H=4.6,4.6,3.0
JP='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
def tex(name,folder,size,tint=(1,1,1),rough=(0,1),bump=.6,rot=(0,0,0),stretch=(1,1,1)):
    m=mat(name); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=rot; mp.inputs['Scale'].default_value=tuple(x/size for x in stretch); L.new(g.outputs['Object'],mp.inputs[0])
    def im(f,data):
        n=N.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{DL}{folder}/{f}.jpg',check_existing=True); n.projection='BOX'; n.projection_blend=.1
        if data: n.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],n.inputs[0]); return n
    d=im('diff',0); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); L.new(d.outputs[0],x.inputs[6]); L.new(x.outputs[2],p.inputs['Base Color'])
    r=im('rough',1); q=N.new('ShaderNodeMapRange'); q.inputs[3].default_value,q.inputs[4].default_value=rough; L.new(r.outputs[0],q.inputs[0]); L.new(q.outputs[0],p.inputs['Roughness']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.006; w=N.new('ShaderNodeRGBToBW'); L.new(d.outputs[0],w.inputs[0]); L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def load(n,scale=1.):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{DL}{n}/{n}.gltf'); new=[o for o in bpy.data.objects if o not in before]; e=bpy.data.objects.new(n,None); link(e)
    for o in new:
        if o.parent is None: o.parent=e
    e.scale=(scale,)*3; return e
def text(s,at,size,m,rot,depth=.01): 
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=depth; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load(JP,check_existing=True); c.materials.append(m); o=link(bpy.data.objects.new('t',c)); o.location=at; o.rotation_euler=rot; return o
def box(lo,hi,m,b=.004): lo,hi=Vector(lo),Vector(hi); return prim('box',(lo+hi)/2,hi-lo,m,bevel=b)
def lantern(at,r=.17,h=.40,red=True,power=16):
    nm='LanternRed' if red else 'LanternWhite'; m=bpy.data.materials.get(nm)
    if not m:
        c=(1.,.10,.035) if red else (1.,.62,.30); m=mat(nm,(.6,.04,.02) if red else (.85,.78,.65),.7); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=1.0 if red else 2.0
    n=36; V=[];F=[]; k=28
    for j in range(k*3+1):
        u=j/(k*3); z=(u-.5)*h; q=r*(1-abs(2*u-1)**3*.45)+.0035*abs(math.cos(u*k*math.pi))
        for i in range(n): a=2*math.pi*i/n; V.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(k*3):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.get('lantern'+nm+str(r)) 
    if not me: me=bpy.data.meshes.new('lantern'+nm+str(r)); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(m)
    o=link(bpy.data.objects.new('lantern',me)); o.location=at; o.visible_shadow=False; blk=mat('Lacquer',(.012,.010,.010),.3); at=Vector(at)
    for s in(-1,1): prim('cyl',at+Vector((0,0,s*h/2)),(r*1.18,r*1.18,.03),blk)
    prim('cyl',at+Vector((0,0,h/2+(H-at.z-h/2)/2)),(.008,.008,H-at.z-h/2),blk,bevel=0)
    l=bpy.data.lights.new('Lan','POINT'); l.energy=power; l.color=(1,.30,.12) if red else (1,.66,.36); l.shadow_soft_size=r*.8; q=link(bpy.data.objects.new('Lan',l)); q.location=at; return o
def room(tables=True,broken=True,ceil=True,mid=True):
    wood=tex('Cedar','japanese_cedar_planks',1.6,(.42,.30,.22),(.35,.8)); floor=tex('Floor','dark_wooden_planks',2.4,(.55,.45,.38),(.12,.55)); hin=tex('Hinoki','hinoki_planks',1.6,(1.0,.86,.68),(.2,.55),.3); plas=tex('Plaster','clay_plaster',2.,(.42,.34,.25),(.7,1)); beam=mat('Beam',(.030,.019,.012),.45); blk=mat('Lacquer',(.012,.010,.010),.3); gold=mat('Gold',(.8,.52,.18),.3,1.)
    box((-W2,-D2,-.1),(W2,D2,0),floor,0); 
    if ceil: box((-W2,-D2,H),(W2,D2,H+.1),mat('Ceil',(.045,.030,.020),.7),0)
    # walls: cedar below, clay above
    def wall(x0,y0,x1,y1,t=.1):
        a,b=min(x0,x1),max(x0,x1); c,d=min(y0,y1),max(y0,y1)
        if a==b: b=a+t if a>0 else a; a=b-t if a<=0 else a
        if c==d: d=c+t if c>0 else c; c=d-t if c<=0 else c
        box((a,c,0),(b,d,1.0),wood,0); box((a,c,1.0),(b,d,H),plas,0)
    wall(-W2,-D2,W2,-D2); wall(-W2,-D2,-W2,D2); wall(W2,-D2,W2,D2); wall(-W2,D2,-1.0,D2); wall(1.0,D2,W2,D2); box((-1.0,D2,2.25),(1.0,D2+.1,H),plas,0)
    for x in(-W2+.05,-1.05,1.05,W2-.05): box((x-.06,D2-.06,0),(x+.06,D2+.02,H),beam)
    for x in(-W2+.05,-2.3,0,2.3,W2-.05): box((x-.06,-D2,0),(x+.06,-D2+.06,H),beam)
    for y in(-D2+.05,-2.2,0,2.2,D2-.05):
        for s in(-1,1): box((s*(W2-.03)-.05,y-.06,0),(s*(W2-.03)+.05,y+.06,H),beam)
        if ceil: box((-W2,y-.07,H-.16),(W2,y+.07,H),beam)
    box((-1.1,D2-.05,2.2),(1.1,D2+.03,2.34),beam)
    for s in(-1,1): box((s*(W2-.035)-.03,-D2,.97),(s*(W2-.035)+.03,D2,1.05),beam)
    box((-W2,D2-.05,.97),(-1.05,D2,1.05),beam); box((1.05,D2-.05,.97),(W2,D2,1.05),beam)
    # shoji windows glow with the street outside
    paper=mat('Shoji',(.85,.80,.70),.9,emit=0); p=paper.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(.55,.68,1.,1); p.inputs['Emission Strength'].default_value=.55
    for s in(-1,1):
        for y in(-1.1,1.1):
            x=s*(W2-.012); box((x-.004,y-.95,1.12),(x+.004,y+.95,2.5),paper,0)
            for i in range(7): yy=y-.95+i*1.9/6; box((x-s*.03-.008,yy-.011,1.12),(x-s*.03+.008,yy+.011,2.5),beam,0)
            for i in range(5): z=1.12+i*1.38/4; box((x-s*.03-.008,y-.95,z-.011),(x-s*.03+.008,y+.95,z+.011),beam,0)
    # counter
    box((-2.7,-2.75,.0),(2.7,-2.68,1.0),wood,0); box((-2.8,-3.02,1.0),(2.8,-2.42,1.06),hin,.008); box((-2.7,-3.38,.0),(2.7,-3.32,.86),wood,0); box((-2.7,-3.40,.86),(2.7,-3.0,.90),mat('SteelTop',(.5,.5,.52),.3,1.),.004)
    # back wall: shelf, bottles, sign
    for z in(1.35,1.75): box((-2.2,-D2,z),(2.2,-D2+.26,z+.035),hin)
    rng=random.Random(2); g1=mat('Sake1',(.02,.10,.05),.08); g2=mat('Sake2',(.16,.07,.02),.08); g3=mat('Porc',(.75,.74,.70),.2); lab=mat('Label',(.80,.76,.66),.8); x=-2.05
    while x<2.05:
        for z in(1.385,1.785):
            if rng.random()<.82:
                h=rng.uniform(.20,.28); m=rng.choice((g1,g2,g3)); y=-D2+.13; prim('cyl',Vector((x,y,z+h/2)),(.075,.075,h),m,bevel=.012); prim('cyl',Vector((x,y,z+h+.03)),(.026,.026,.08),m,bevel=.003); prim('cyl',Vector((x,y,z+h*.5)),(.0765,.0765,h*.5),lab,bevel=0)
        x+=rng.uniform(.10,.17)
    box((-.95,-D2+.0,2.22),(.95,-D2+.07,2.72),beam); text('お任せ',(0,-D2+.075,2.47),.40,gold,(math.pi/2,0,math.pi))
    # lanterns
    for x in((-2.1,0,2.1) if mid else(-2.1,2.1)): lantern((x,-2.6,2.28),.15,.36,True,14)
    for x in((-2.4,2.4) if ceil else ()): lantern((x,.6,2.45),.22,.44,False,38)
    for x in(-1.75,1.75): lantern((x,D2-.55,2.25),.16,.42,True,14)
    if tables:
        for k,(x,y,r) in enumerate(((-3.5,-.5,0),(3.5,-.4,0),(-3.5,2.4,0),(3.55,2.3,0))):
            t=prim('box',Vector((x,y,.70)),(.75,1.1,.05),hin,bevel=.006); L=[prim('box',Vector((x+a*.3,y+b*.45,.34)),(.06,.06,.68),beam) for a in(-1,1) for b in(-1,1)]
        for x,y in((-2.0,-1.95),(-1.0,-1.9),(1.05,-1.95),(2.0,-1.9)): e=load('wooden_stool_01'); e.location=(x,y,0); e.rotation_euler=(0,0,x*2)
    # the street outside: soft lights in the dark
    for i in range(46):
        c=rng.choice(((1,.25,.12),(1,.62,.25),(.25,.6,1),(1,.2,.5),(1,.85,.6))); z=rng.uniform(.3,4.2); m=mat('City%d'%(i%9),c,.5,emit=rng.uniform(1.5,5)); y=rng.uniform(11,17); w=rng.uniform(.05,.22); prim('box',Vector((rng.uniform(-6,6),y,z)),(w*rng.choice((1,1,3)),.05,w*rng.choice((1,1,4))),m,bevel=0)
    box((-9,D2+.1,-.12),(9,18,-.02),mat('Street',(.03,.03,.035),.18),0)
    if broken: # the door they came through
        for i in range(26):
            o=prim('box',Vector((0,0,0)),(rng.uniform(.02,.06),rng.uniform(.12,.5),rng.uniform(.008,.03)),beam if i%3 else hin,bevel=0); o.location=(rng.gauss(0,1.0),D2-abs(rng.gauss(.5,.9)),.02); o.rotation_euler=(rng.uniform(-.1,.1),rng.uniform(-.1,.1),rng.uniform(0,6))
def board(at=(0,-2.72,1.06),yaw=0):
    e=load('wooden_cutting_board'); e.location=at; e.rotation_euler=(0,0,yaw); return e
def light(night=.05,key=True):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.45,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=night
    def area(at,to,size,e,c): l=bpy.data.lights.new('A','AREA'); l.size=size; l.energy=e; l.color=c; o=link(bpy.data.objects.new('A',l)); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
    area((0,D2+1.6,2.4),(0,0,.8),1.8,520,(.45,.62,1.)); area((0,-1.9,2.9),(0,-2.8,1.),1.2,45,(1,.80,.58)); area((0,.8,2.95),(0,.8,0),3.2,95,(1,.76,.52)); return area
