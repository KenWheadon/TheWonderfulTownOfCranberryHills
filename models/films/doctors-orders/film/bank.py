"""First National Bank: the street front, the marble hall, the teller's window, and the giant burger ticker."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base
from base import texmat, box, boxes, tube, put, empty, lathe, mesh
from setpieces import text
from people import link, mat, prim, fabric
import gear as G, food as FD
V=Vector; pi=math.pi
SUN=Vector((.42,-.70,.58)).normalized()
def flat(x0,y0,x1,y1,z,m,name='flat'): return mesh(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,False)
# ------------------------------------------------------------------ the street. The skater goes towards +X along the pavement
YS=4.6; WALK=.125
def street():
    R=random.Random(5); asph=texmat('Asphalt','worn_asphalt',3.0,(1.05,1.02,.98)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.1,1.07,1.02)); kerb=texmat('Kerb','brushed_concrete',2,(1.7,1.6,1.45)); white=mat('Paint',(.74,.73,.68),.7); brick=texmat('Brick','red_brick',2.2,(1.0,.92,.86)); stone=texmat('Stone','brushed_concrete',3.,(2.9,2.75,2.45),bump=.4); tan=texmat('Tan','brushed_concrete',3.,(2.0,1.6,1.15),bump=.4)
    flat(-90,-30,60,-.4,0,asph); box((-90,-.4,-.1),(60,-.22,.13),kerb,'kerb',.012); box((-90,-.22,-.1),(60,YS+.1,WALK),walk)
    for i in range(-22,13): flat(i*3.,-4.25,i*3.+1.6,-4.12,.004,white)
    gold=mat('Gold',(1,.72,.30),.3,1.); dark=mat('DarkIn',(.03,.025,.02),.6); win=mat('Pane',(.05,.07,.09),.06,Specular_IOR_Level=.9); cream=mat('Cream',(.80,.74,.62),.6); wood=mat('OakDoor',(.22,.09,.035),.35); ink=mat('Engraved',(.06,.05,.045),.7); Y=YS
    # the bank: steps would spoil the ride, so it has a ramp-flat front, four columns and a pediment
    box((-5.4,Y+1.2,0),(5.4,Y+7,8.0),stone); box((-5.6,Y-.05,5.35),(5.6,Y+1.4,6.55),stone); box((-5.75,Y-.20,6.55),(5.75,Y+1.4,6.75),cream); box((-5.7,Y-.12,5.22),(5.7,Y+1.4,5.36),cream)
    P=[(-5.75,Y-.18,6.75),(5.75,Y-.18,6.75),(0,Y-.18,8.55),(-5.75,Y+1.4,6.75),(5.75,Y+1.4,6.75),(0,Y+1.4,8.55)]; mesh('pediment',P,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],stone,False)
    text('FIRST NATIONAL BANK',(0,Y-.075,5.95),.74,ink,depth=.02); m=lathe([(.62,-.03),(.62,.03),(.52,.05),(.50,.03)],gold,40); m.rotation_euler=(pi/2,0,0); m.location=(0,Y-.2,7.35); text('$',(0,Y-.26,7.33),.85,gold,depth=.03)
    for x in(-4.6,-1.75,1.75,4.6):
        prof=[(.44,.125),(.44,.30),(.40,.36),(.345,.42)]+[(.345-.055*(i/9)**1.5,.42+4.45*i/9) for i in range(10)]+[(.36,4.95),(.42,5.05),(.46,5.10),(.46,5.23)]; n=48; Q=[]
        for i,(r,z) in enumerate(prof):
            for j in range(n): fl=1-.055*(j%4 in(1,2))*(3<=i<=12); Q.append((x+r*fl*math.cos(6.2832*j/n),Y+.45+r*fl*math.sin(6.2832*j/n),z))
        mesh('col',Q,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)],stone); box((x-.48,Y-.03,.12),(x+.48,Y+.93,.20),cream)
    box((-1.15,Y+1.05,.125),(1.15,Y+1.25,3.5),cream,bevel=.02); box((-.98,Y+1.02,.125),(.98,Y+1.1,3.3),wood)
    for sx in(-1,1):
        for z0,z1 in((.35,1.25),(1.45,3.05)): box((sx*.12 if sx>0 else -.86,Y+.98,z0),(.86 if sx>0 else -.12,Y+1.03,z1),wood,bevel=.02)
        tube([(sx*.07,Y+.94,1.0),(sx*.07,Y+.94,1.5)],.018,gold,8); box((sx*3.2-.62,Y+1.12,1.1),(sx*3.2+.62,Y+1.25,3.6),cream); box((sx*3.2-.52,Y+1.10,1.2),(sx*3.2+.52,Y+1.14,3.5),win)
    fascia=[(.02,.17,.19),(.60,.03,.03),(.05,.16,.42),(.78,.40,.06),(.05,.05,.06),(.10,.36,.20)]
    for x0,x1,h,m,s in((-17,-5.8,9.5,brick,1),(5.8,18,11,tan,2),(-31,-17,12,tan,3),(18,36,10,brick,4),(-47,-31,9,brick,5),(-66,-47,12.5,tan,0)):
        box((x0,Y,0),(x1,Y+6,h),m); box((x0-.05,Y-.2,h),(x1+.05,Y+6,h+.3),cream); n=int((x1-x0)/2.1); q=(x1-x0)/n; it=[]
        for i in range(n):
            x=x0+(i+.5)*q
            for z in np.arange(4.4,h-1.6,2.9): it+=[((x-.55,Y-.05,z),(x+.55,Y+.05,z+1.8),0),((x-.46,Y-.06,z+.09),(x+.46,Y-.03,z+1.71),1)]
            it+=[((x-.85,Y-.04,.5),(x+.85,Y+.02,2.7),1),((x-.92,Y-.07,2.7),(x+.92,Y+.05,2.82),0),((x-.92,Y-.07,.40),(x+.92,Y+.05,.5),0)]
        boxes(it,[cream,win],'win'); box((x0,Y-.12,3.1),(x1,Y+.1,3.7),mat(f'Fascia{s}',fascia[s],.4))
        aw=mat(f'Awn{s}',tuple(min(1,c*1.5+.02) for c in fascia[(s+2)%6]),.7)
        for i in range(0,n,2): x=x0+(i+.5)*q; mesh('awning',[(x-1,Y-.05,3.05),(x+1,Y-.05,3.05),(x+1,Y-1.0,2.55),(x-1,Y-1.0,2.55),(x-1,Y-1.0,2.36),(x+1,Y-1.0,2.36)],[(0,1,2,3),(3,2,5,4)],aw,False)
    for x in(-52,-40,-28,-12.2,-7.2,9): put('street_lamp_01',(x,.25,WALK),0)
    for x in(-46,-34,-22,-10.8,13): t=put('jacaranda_tree' if 0 else 'tree_small_02',(x,.55,WALK),x*37%360,1.15)
    put('fire_hydrant',(7.0,.35,WALK),160); put('metal_trash_can',(-6.4,3.9,WALK)); [put('planter_box_01',(x,Y-.35,WALK),0,1.) for x in(-3.2,3.2)]
    box((-90,-20,0),(60,-18,11),tan); it=[]
    for i in range(46):
        x=-89+i*3.1; it.append(((x,-18.05,.4),(x+2.4,-17.95,2.7),0))
        for z in(4.2,7.2): it+=[((x+.4,-18.05,z),(x+1.9,-17.95,z+1.9),0),((x+.3,-18.03,z-.12),(x+2.0,-17.9,z),1)]
    boxes(it,[win,cream],'opposite')
def noskate(at,turn=0):
    """a low folding board: NO SKATEBOARDING"""
    y=mat('SignY',(.90,.62,.03),.45); k=mat('SignK',(.02,.02,.02),.5); w=mat('SignW',(.90,.89,.85),.5); r=mat('SignR',(.75,.02,.02),.45); L=[prim('box',V((0,-.085,.20)),(.74,.014,.41),y,(-.36,0,0),.006),prim('box',V((0,.085,.20)),(.74,.014,.41),y,(.36,0,0),.006)]
    M=Matrix.Translation((0,-.094,.20))@Matrix.Rotation(-.36,4,'X'); p=prim('box',V((0,0,0)),(.66,.004,.33),w,bevel=.002); p.matrix_world=M; L.append(p)
    for s,z,h in(('NO',.095,.13),('SKATE-',-.012,.115),('BOARDING',-.105,.108)): t=text(s,(0,0,0),h,k if s!='NO' else r,(90,0,0),.0008); t.matrix_world=M@Matrix.Translation((0,-.004,z))@Matrix.Rotation(pi/2,4,'X'); L.append(t)
    import props as K; o=K.join(L,'nosign'); o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(math.radians(turn),4,'Z'); return o
def daylight(res,spp): base.stage(res,spp,'kloofendal_48d_partly_cloudy_puresky',.95,(tuple(SUN),4.4,(1,.90,.76)),rot=40)
# ------------------------------------------------------------------ the hall. The counter runs along Y=0; customers stand on the -Y side; the ticker hangs on the -X wall over the doors
X0,X1,Y0,Y1,H=-8.6,5.6,-4.8,4.4,6.4
CT=1.06     # counter height
def marble(name,a,b,scale=1.2,rough=.12,tile=None,tb=None):
    m=mat(name,a,rough,Coat_Weight=.3,Coat_Roughness=.05); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=1.6; L.new(g.outputs['Position'],n.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='SUBTRACT'; L.new(n.outputs[0],s.inputs[0]); s.inputs[1].default_value=.5; q=N.new('ShaderNodeMath'); q.operation='ABSOLUTE'; L.new(s.outputs[0],q.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.075; r.inputs[3].default_value=.8; r.inputs[4].default_value=0; L.new(q.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*a,1); x.inputs[7].default_value=(*b,1); out=x.outputs[2]
    if tile:
        c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/tile; mp=N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.013,.017,.011); mp.inputs['Rotation'].default_value=(0,0,pi/4); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],c.inputs[0]); c.inputs[1].default_value=(1,1,1,1); c.inputs[2].default_value=(*tb,1); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; L.new(out,y.inputs[6]); L.new(c.outputs[0],y.inputs[7]); out=y.outputs[2]
    L.new(out,p.inputs['Base Color']); return m
def vault(at):
    st=mat('VaultSt',(.55,.57,.60),.28,.95); dk=mat('VaultDk',(.16,.17,.19),.35,.9); br=mat('BrassV',(.85,.58,.22),.22,1.); e=empty('vault',at); L=[]
    def d(prof,m,n=64): o=lathe(prof,m,n); o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(pi/2,4,'X'); return o
    d([(1.55,-.05),(1.55,.10),(1.42,.16),(1.34,.10)],dk); d([(1.30,.0),(1.30,.20),(1.22,.26),(.95,.27),(.92,.23),(.50,.23),(.47,.30),(.2,.31)],st)
    for i in range(16): a=6.2832*i/16; prim('cyl',V(at)+V((1.09*math.cos(a),-.28,1.09*math.sin(a))),(.10,.10,.05),br,(pi/2,0,0),.008)
    for i in range(5): a=6.2832*i/5+.3; tube([(at[0],at[1]-.42,at[2]),(at[0]+.52*math.cos(a),at[1]-.42,at[2]+.52*math.sin(a))],.024,br,8); prim('sph',V(at)+V((.54*math.cos(a),-.42,.54*math.sin(a))),(.09,.09,.09),br)
    prim('cyl',V(at)+V((0,-.36,0)),(.22,.22,.16),br,(pi/2,0,0),.02)
SCR=dict(y0=-3.9,y1=3.9,z0=3.05,z1=5.85,x=X0+.17); PX=(1040,372); IMG=[None]
def hall(screen=True):
    fl=marble('FloorM',(.80,.76,.68),(.45,.38,.30),1.1,.10,.62,(.17,.25,.21)); wl=marble('WallM',(.66,.57,.44),(.42,.31,.20),.8,.30); gr=marble('GreenM',(.035,.12,.085),(.30,.42,.34),2.2,.12); wood=mat('Mahog',(.20,.055,.022),.28,Coat_Weight=.4); br=mat('BrassB',(.85,.58,.22),.22,1.); cr=mat('Plaster',(.78,.72,.60),.8); dk=mat('ScreenFr',(.02,.02,.022),.35)
    box((X0,Y0,-.05),(X1,Y1,0),fl); box((X0-.1,Y0,0),(X0,Y1,H),wl); box((X1,Y0,0),(X1+.1,Y1,H),wl); box((X0,Y1,0),(X1,Y1+.1,H),wl); box((X0,Y0-.1,0),(X1,Y0,H),wl); box((X0,Y0,H),(X1,Y1,H+.1),cr)
    it=[((X0,Y0+1.84*i-.10,H-.28),(X1,Y0+1.84*i+.10,H),0) for i in range(6)]+[((X0+2.03*i-.10,Y0,H-.28),(X0+2.03*i+.10,Y1,H),0) for i in range(8)]+[((X0,Y0,H-.5),(X1,Y0+.16,H-.28),0),((X0,Y1-.16,H-.5),(X1,Y1,H-.28),0)]; boxes(it,cr,'coffers')
    for a,b in(((X0,Y0,0),(X1,Y0+.05,.9)),((X0,Y1-.05,0),(X1,Y1,.9)),((X1-.05,Y0,0),(X1,Y1,.9)),((X0,Y0,0),(X0+.05,-1.25,.9)),((X0,1.25,0),(X0+.05,Y1,.9))): box(a,b,gr)
    for x in(-6.6,-3.6,-.6,2.4,5.0):    # pilasters with lamps along both long walls
        for y,s in((Y0,1),(Y1,-1)):
            box((x-.26,y,0),(x+.26,y+s*.16,H-.5),cr,bevel=.01); box((x-.32,y,H-.85),(x+.32,y+s*.24,H-.5),cr,bevel=.02)
            if s>0 or x<-2 or x>3: g=mat('Globe',(1.,.86,.62),.4,emit=5.); g.cycles.emission_sampling='NONE'; prim('sph',V((x,y+s*.34,2.75)),(.24,.24,.24),g); prim('cyl',V((x,y+s*.25,2.58)),(.05,.05,.12),br); tube([(x,y+s*.16,2.35),(x,y+s*.34,2.42),(x,y+s*.34,2.62)],.018,br,8)
    # the teller's counter, open in the middle, brass and glass either side
    box((-3.4,-.22,0),(3.6,.34,CT-.05),wood); box((-3.45,-.34,CT-.05),(3.65,.42,CT),gr,bevel=.012); box((-3.4,-.25,0),(3.6,-.20,.14),gr); box((-3.4,.34,0),(-3.3,Y1,CT),wood)
    for i in range(7): x=-2.95+.985*i; box((x-.40,-.245,.24),(x+.40,-.215,.90),wood,bevel=.018)
    glass=mat('CtGlass',(.85,.93,.90),.02,Alpha=.03,Specular_IOR_Level=.15)
    for x in(-3.3,-1.85,-.62,.62,1.85,3.5): box((x-.028,.03,CT),(x+.028,.09,2.32),br,bevel=.006)
    box((-3.36,.0,2.30),(3.56,.12,2.44),wood,bevel=.01); box((-3.36,-.01,2.44),(3.56,.13,2.47),br)
    for a,b in((-3.3,-1.85),(-1.85,-.62),(.62,1.85),(1.85,3.5)): box((a,.045,CT+.12),(b,.075,CT+.15),br)
    box((-.42,-.02,2.47),(.42,.10,2.70),wood,bevel=.01); text('LOANS',(0,-.026,2.585),.15,mat('SignGold',(1,.74,.32),.35,emit=.7),(90,0,0),.004)
    text('TELLER',(1.23,-.026,2.585),.13,mat('SignGold',(1,.74,.32),.35,emit=.7),(90,0,0),.004); box((.86,-.02,2.47),(1.60,.10,2.70),wood,bevel=.01)
    # things on the counter
    k=mat('BlackPl',(.02,.02,.022),.4); prim('box',V((-.98,-.05,CT+.015)),(.26,.18,.03),k); tube([(-.92,-.07,CT+.03),(-.88,-.12,CT+.17)],.006,br,6); prim('sph',V((-.92,-.07,CT+.04)),(.03,.03,.03),br)
    for i in range(1,11): prim('sph',V((-1.05+.012*i,-.10+.016*math.sin(i*.9),CT+.034)),(.008,.008,.008),br,seg=8)
    o=prim('cyl',V((1.0,-.12,CT+.045)),(.12,.12,.09),br); [prim('sph',V((1.0+.028*math.cos(2.1*i),-.12+.028*math.sin(2.1*i),CT+.095)),(.05,.05,.05),mat(f'Mint{i%2}',((.9,.9,.88),(.75,.05,.05))[i%2],.3)) for i in range(5)]
    till=mat('Till',(.16,.15,.14),.4,.3); prim('box',V((2.5,.62,CT+.09)),(.42,.36,.20),till,bevel=.02); prim('box',V((2.5,.60,CT+.30)),(.34,.05,.24),k,(.25,0,0),.012); [box((a,.42,.90),(b,.95,.93),wood) for a,b in((-3.3,-.55),(.55,3.5))]; 
    # behind her: the vault
    vault((1.55,Y1-.12,1.95))
    # velvet ropes
    red=mat('Velvet',(.36,.010,.020),.85,Sheen_Weight=.6)
    P=[(-2.0,-2.5),(-3.6,-2.5),(-2.0,-3.7),(-3.6,-3.7),(3.0,-1.6),(4.4,-1.6)]
    for x,y in P: prim('cyl',V((x,y,.015)),(.32,.32,.03),br); prim('cyl',V((x,y,.50)),(.045,.045,.95),br,bevel=0); prim('sph',V((x,y,.99)),(.09,.09,.09),br)
    for a,b in((0,1),(2,3),(4,5)): A,B=V((*P[a],.90)),V((*P[b],.90)); tube([tuple(A.lerp(B,i/14)-V((0,0,.26*(1-(2*i/14-1)**2)))) for i in range(15)],.024,red,10)
    # doors under the ticker
    fr=mat('DoorFr',(.62,.42,.17),.25,1.); day=mat('DayOut',(.75,.86,1.),.5,emit=2.4); day.cycles.emission_sampling='NONE'
    box((X0-.02,-1.25,0),(X0+.12,-1.05,2.75),fr); box((X0-.02,1.05,0),(X0+.12,1.25,2.75),fr); box((X0-.02,-1.25,2.55),(X0+.12,1.25,2.75),fr); flat_=mesh('out',[(X0+.012,-1.05,0),(X0+.012,1.05,0),(X0+.012,1.05,2.55),(X0+.012,-1.05,2.55)],[(0,1,2,3)],day,False)
    # giant screen
    s=SCR; box((X0,s['y0']-.12,s['z0']-.12),(s['x']-.01,s['y1']+.12,s['z1']+.12),dk,bevel=.02)
    im=bpy.data.images.new('ticker',*PX); IMG[0]=im; m=bpy.data.materials.new('Ticker'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(.01,.01,.01,1); p.inputs['Roughness'].default_value=.25; n=N.new('ShaderNodeTexImage'); n.image=im; IMG.append(n) if len(IMG)<2 else IMG.__setitem__(1,n); L.new(n.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=2.1; m.cycles.emission_sampling='NONE'
    me=bpy.data.meshes.new('tick'); me.from_pydata([(s['x'],s['y0'],s['z0']),(s['x'],s['y1'],s['z0']),(s['x'],s['y1'],s['z1']),(s['x'],s['y0'],s['z1'])],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    me.materials.append(m); link(bpy.data.objects.new('tick',me))
def door(open_):
    """two brass-framed glass leaves; returns function(frame, amount)"""
    fr=mat('DoorFr',(.62,.42,.17),.25,1.); gl=mat('DoorGl',(.8,.9,1.),.03,Alpha=.12); L=[]
    for sy in(-1,1):
        e=empty('leaf',(X0+.10,sy*1.05,0)); y=lambda a:-sy*a
        for a,b in(((-.02,0,0),(.03,y(.09),2.53)),((-.02,y(.95),0),(.03,y(1.04),2.53)),((-.02,0,0),(.03,y(1.04),.22)),((-.02,0,2.42),(.03,y(1.04),2.53)),((-.02,0,1.0),(.03,y(1.04),1.08))): boxes([(a,b)],fr,'df',0,e)
        boxes([((0,0,.2),(.008,y(1.0),2.45))],gl,'dg',0,e); L.append((e,sy))
    def key(f,a):
        for e,sy in L: e.rotation_euler=(0,0,sy*a*1.45); e.keyframe_insert('rotation_euler',frame=f)
    return key
def hall_light(k=1.):
    for x,y in((-5.6,-1.8),(-1.2,-2.6),(1.6,1.6)): G.area((x,y,H-.35),(x,y,0),1.9,250*k,(1.,.89,.72))
    for x in(-6.6,-3.6,-.6,2.4,5.0):
        if x not in(-3.6,2.4): continue
        l=bpy.data.lights.new('Gl','POINT'); l.energy=30*k; l.color=(1.,.78,.5); l.shadow_soft_size=.14; o=link(bpy.data.objects.new('Gl',l)); o.location=(x,Y0+.45,2.75); o.visible_glossy=False
    G.area((X0+.5,0,1.6),(X0+4,0,1.),1.8,90*k,(.78,.88,1.))
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.75,.55,1); w.node_tree.nodes['Background'].inputs[1].default_value=.18
# ------------------------------------------------------------------ what the screen says at film-clock second c (0 = the eel walks in). CRASH: when burgers fall. TACO: when tacos do
CRASH=6.75; TACO=15.6
from PIL import Image, ImageDraw, ImageFont
F_={}
def fnt(s,w='ExtraBold'):
    if (s,w) not in F_: F_[(s,w)]=ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
    return F_[(s,w)]
_r=np.random.default_rng(12); NZ=np.cumsum(_r.normal(size=4000))*.9; NZ-=np.linspace(NZ[0],NZ[-1],4000)
def price(c):
    up=35+395*(max(0,c+6)/12.75)**2.6+1.0*min(0,c+6)+2.2*NZ[int((c+30)*40)%4000]*.35
    if c<CRASH: return max(5,up)
    a=430.; u=(c-CRASH)/1.55; return max(0,a*(1-min(1,u)**1.25)+(14*math.sin(c*31)*(1-u) if u<1 else 0))
def ticker(c):
    """a picture of the board"""
    W,H_=PX; dead=c>=CRASH+1.55; down=c>=CRASH; taco=c>=TACO; gr,rd=(40,255,110),(255,38,26); col=rd if down else gr; im=Image.new('RGB',PX,(3,5,8)); d=ImageDraw.Draw(im); blink=(int(c*6)%2==0)
    if down and blink: d.rectangle((0,0,W,H_),fill=(46,2,2))
    name='TACOS' if taco else 'BURGERS'; p=0. if taco else price(c); d.text((22,12),name,font=fnt(74),fill=(255,214,70)); w=d.textlength(name,font=fnt(74)); 
    s=f'${p:,.2f}'; d.text((W-24,10),s,font=fnt(78),fill=col,anchor='ra'); x0=22; y0=112
    if down: pc='-100%' if (dead or taco) else f'-{min(99,int(100*(1-price(c)/430)))}%'
    else: pc=f'+{max(3,int(100*(p/40-1)))}%'
    tx=22+w+26; tri=[(tx,30),(tx+44,30),(tx+22,66)] if down else [(tx,66),(tx+44,66),(tx+22,30)]; d.polygon(tri,fill=col); d.text((tx+56,24),pc,font=fnt(40),fill=col)
    # the line
    bx=(22,y0,W-22,H_-64); d.rectangle(bx,outline=(38,46,56),width=2)
    for i in range(1,5): y=bx[1]+(bx[3]-bx[1])*i/5; d.line((bx[0],y,bx[2],y),fill=(20,26,34),width=1)
    n=150; T=np.linspace(c-7.5,c,n); P=[price(t)*(1 if not taco else max(0,1-(t-(TACO-.1))/.1) if t>TACO-.1 else 1) for t in T]; hi=440; pts=[(bx[0]+(bx[2]-bx[0]-14)*i/(n-1),bx[3]-(bx[3]-bx[1])*min(1,max(0,v)/hi)*.95-3) for i,v in enumerate(P)]
    d.polygon(pts+[(pts[-1][0],bx[3]),(bx[0],bx[3])],fill=tuple(int(q*.16) for q in col)); d.line(pts,fill=col,width=7,joint='curve'); x,y=pts[-1]; d.ellipse((x-9,y-9,x+9,y+9),fill=(255,255,255))
    if dead or taco:
        if blink: d.text((W/2,(bx[1]+bx[3])/2),'OH NO' if not taco else 'ALSO TACOS',font=fnt(110,'Black'),fill=(255,230,220),anchor='mm',stroke_width=6,stroke_fill=(90,0,0))
    # the crawl
    d.rectangle((0,H_-54,W,H_),fill=(14,16,22)); L=[('FRIES','4.10',1),('PICKLES','2.75',1),('KETCHUP','0.99',1),('MAYO','1.20',0),('TACOS','0.00' if taco else '3.50',0 if taco else 1),('ONION RINGS','6.00',1),('MONEY','0.00',0)]; x=-(c*150)%1900-1900
    while x<W:
        for a,b,u in L:
            u=u and not dead; q=gr if u else rd; d.text((x,H_-45),a,font=fnt(30,'Bold'),fill=(255,190,60)); x+=d.textlength(a,font=fnt(30,'Bold'))+10; d.text((x,H_-45),b,font=fnt(30,'Bold'),fill=q); x+=d.textlength(b,font=fnt(30,'Bold'))+8; d.polygon([(x,H_-20),(x+20,H_-20),(x+10,H_-38)] if u else [(x,H_-38),(x+20,H_-38),(x+10,H_-20)],fill=q); x+=48
    return im
def show(c):
    if IMG[0] is None: return
    # a fresh picture each time: with persistent data Cycles keeps showing the old pixels of an image it already has
    a=np.asarray(ticker(c).convert('RGBA'),np.float32)[::-1]/255; old=IMG[0]; im=bpy.data.images.new('ticker',*PX); im.pixels.foreach_set(a.ravel()); im.update(); IMG[1].image=im; IMG[0]=im; bpy.data.images.remove(old)
