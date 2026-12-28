"""museum(mode) and nanas(): the two new places.  Museum modes: night (alarm), late, plinth, dark, morning."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, setpieces as S, goods as GD
from base import texmat, box, boxes, lathe, mesh, tube, put, empty, link, mat
from people import prim
V=Vector; pi=math.pi; ART=os.path.expanduser('~/w/t/art/'); LIB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib/')
def painting(i,at,w,rot=0):
    im=bpy.data.images.load(ART+f'p{i}.png',check_existing=True); h=w*im.size[1]/im.size[0]; m=mat('Art%d'%i,(1,1,1),.45,Coat_Weight=.2); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=im; t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); g=mat('Gilt',(.55,.34,.09),.35,.9)
    e=empty('art',at,rot); o=mesh('canvas',[(-w/2,-.02,-h/2),(w/2,-.02,-h/2),(w/2,-.02,h/2),(-w/2,-.02,h/2)],[(0,1,2,3)],m,False,e); u=o.data.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); f=.10; boxes([((-w/2-f,-.07,h/2),(w/2+f,0,h/2+f)),((-w/2-f,-.07,-h/2-f),(w/2+f,0,-h/2)),((-w/2-f,-.07,-h/2),(-w/2,0,h/2)),((w/2,-.07,-h/2),(w/2+f,0,h/2))],g,'frame',.018,e); boxes([((-w/2-.02,-.085,h/2),(w/2+.02,-.03,h/2+.025)),((-w/2-.02,-.085,-h/2-.025),(w/2+.02,-.03,-h/2)),((-w/2-.025,-.085,-h/2),(-w/2,-.03,h/2)),((w/2,-.085,-h/2),(w/2+.025,-.03,h/2))],g,'bead',.006,e); return h
def spot(at,to,w,col=(1,.86,.68),deg=34):
    l=bpy.data.lights.new('S','SPOT'); l.energy=w; l.color=col; l.spot_size=math.radians(deg); l.spot_blend=.7; l.shadow_soft_size=.08; o=link(bpy.data.objects.new('S',l)); o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); return l
def rope(pts):
    g=mat('RopeGold',(.80,.55,.20),.2,1.); r=mat('RopeRed',(.40,.008,.02),.8,Sheen_Weight=.5)
    for x,y in pts: lathe([(.15,0),(.15,.02),(.05,.045),(.020,.06),(.020,.92),(.034,.94),(.034,.98),(.012,1.0),(.0005,1.0)],g,28).location=(x,y,0)
    for (a,b),(c,d) in zip(pts,pts[1:]): tube([(a+(c-a)*u,b+(d-b)*u,.93-.20*4*u*(1-u)) for u in np.linspace(0,1,16)],.019,r,10)
def pedestal(x,y,label=None,h=1.0,w=.46):
    m=mat('Plinth',(.72,.71,.68),.45); box((x-w/2,y-w/2,0),(x+w/2,y+w/2,h),m,bevel=.012); box((x-w/2-.03,y-w/2-.03,0),(x+w/2+.03,y+w/2+.03,.10),m,bevel=.01); box((x-w/2-.025,y-w/2-.025,h),(x+w/2+.025,y+w/2+.025,h+.04),m,bevel=.008)
    if label: GD.sign([(label[0],.040,.022,(.08,.07,.05)),(label[1],.021,-.030,(.2,.18,.14))],(x,y-w/2-.012,h-.20),.36,.13,(.80,.64,.32),0,th=.012)
def museum(mode='night',empty_ped=True):
    fl=texmat('Marble','marble_01',2.6,(.80,.78,.76),.0,rough=.10,stain=None); fl.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4; wl=mat('MusW',(.13,.045,.050),.75) ; tr=mat('MusT',(.62,.58,.50),.5); dk=mat('MusD',(.05,.03,.022),.35,Coat_Weight=.3); X0,X1,Y0,Y1,H=-9.2,8.2,-5.2,4.4,5.2
    box((X0,Y0,-.1),(X1,Y1,0),fl); box((X0,Y1,0),(X1,Y1+.2,H),wl); box((X0-.2,Y0,0),(X0,Y1,H),wl); box((X1,Y0,0),(X1+.2,Y1,H),wl); box((X0,Y0-.2,0),(X1,Y0,H),wl); box((X0,Y0,H),(X1,Y1,H+.1),mat('MusC',(.30,.28,.26),.9)); boxes([((X0,Y1-.05,0),(X1,Y1,.30)),((X0,Y1-.06,3.75),(X1,Y1,3.95)),((X0,Y1-.03,1.02),(X1,Y1,1.08)),((X0,Y0,0),(X0+.05,Y1,.30)),((X0,Y0,3.75),(X0+.06,Y1,3.95)),((X1-.05,Y0,0),(X1,Y1,.30))],tr,'trim',.008)
    for x in(-6.4,-2.35,3.35,6.9): L=lathe([(.36,0),(.36,.14),(.31,.18),(.29,.26),(.255,.30),(.225,3.4),(.25,3.45),(.32,3.62),(.36,3.70)],tr,40); L.location=(x,3.85,0); box((x-.37,3.48,3.68),(x+.37,4.22,3.78),tr)
    for i,x,w,z in((0,-4.35,1.35,2.35),(2,.45,2.5,2.35),(1,5.1,1.7,2.35)): painting(i,(x,Y1-.02,z),w); spot((x,2.4,4.8),(x,Y1,2.3),(150 if mode!='morning' else 60),deg=46)
    painting(3,(X0+.02,2.4,2.2),1.5,90); painting(4,(X1-.02,.2,2.2),1.6,-90)
    # the way out, a long way off
    ex=mat('ExitS',(.01,.32,.09),.4,emit=2.2); box((X0,-1.0,0),(X0+.06,1.0,2.5),dk,bevel=.01); boxes([((X0,-1.12,0),(X0+.10,-1.0,2.6)),((X0,1.0,0),(X0+.10,1.12,2.6)),((X0,-1.12,2.5),(X0+.10,1.12,2.62))],tr); boxes([((X0+.05,-.05,.95),(X0+.13,-.02,1.25)),((X0+.05,.02,.95),(X0+.13,.05,1.25))],mat('RopeGold',(.80,.55,.20),.2,1.)); GD.sign([('EXIT',.26,0,(1,1,1))],(X0+.12,0,2.92),.95,.38,(.01,.32,.09),90,emit=1.2)
    # other treasures
    pedestal(-3.4,2.5,('GARDEN GNOME','Smuggled, $600')); put('garden_gnome',(-3.4,2.5,1.04),-10,1.25); pedestal(2.2,2.9,('BANANA','On the phone')); put('bananas',(2.2,2.9,1.06),30,1.5); spot((-3.4,1.2,4.8),(-3.4,2.5,1.2),170); spot((2.2,1.5,4.8),(2.2,2.9,1.2),170)
    if mode in('night','late','morning') and empty_ped: pedestal(2.35,.25,('THE VASE','Ming, 1420')); rope([(1.75,.95),(2.95,.95)]); spot((2.35,-1.2,4.9),(2.35,.25,1.0),260,deg=26)
    if mode in('plinth','dark','morning'):
        x,y=(.10,.55) if mode!='morning' else (1.6,.8); m=mat('Plinth',(.72,.71,.68),.45); box((x-1.25,y-.48,0),(x+1.25,y+.48,.42),m,bevel=.015); box((x-1.30,y-.53,0),(x+1.30,y+.53,.09),m,bevel=.01); GD.sign([('SNAIL',.135,.030,(.08,.07,.05)),('Origin unknown. Please do not touch.',.042,-.078,(.2,.18,.14))],(x,y-.500,.24),1.0,.26,(.80,.64,.32),0,th=.014)
        if mode!='morning': rope([(x-1.55,y-.95),(x-.55,y-.95),(x+.55,y-.95),(x+1.55,y-.95)])
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.35,.45,.75,1); b.inputs[1].default_value=.05
    if mode=='morning': G.area((-1,-4.5,4.6),(0,2,.8),3.2,520,(1,.80,.58)); G.area((3,-1,5),(1,0,0),3.,190,(1,.92,.82)); G.area((-6,0,5),(-6,0,0),3.,120,(1,.9,.8))
    elif mode=='dark': G.area((2.5,-4.6,4.8),(0,.8,.6),1.6,210,(.42,.58,1)); G.area((-5,-3,4.8),(-5,3,1),2.,60,(.42,.58,1))
    else:
        k=1. if mode=='night' else 1.5; G.area((1.5,-4.6,4.7),(0,.8,.6),1.8,230*k,(.55,.68,1)); G.area((-1.2,-.4,5.0),(-.6,.2,.6),1.5,150*k,(1,.84,.64)); G.area((-6,0,5),(-6.5,0,0),2.5,110,(.6,.7,1)); G.area((5.5,-2,5),(5.5,1,0),2.5,90,(.6,.7,1))
class Alarm:
    """two red beacons that sweep round, on until t1"""
    def __init__(s,t1):
        s.t1=t1; s.L=[]
        for x in(-1.6,4.4): l=bpy.data.lights.new('Al','POINT'); l.color=(1,.03,.02); l.shadow_soft_size=.15; o=link(bpy.data.objects.new('Al',l)); o.location=(x,1.9,4.5); s.L.append(l)
        s.m=mat('Beacon2',(1,.02,.01),.3,emit=6); [prim('cyl',V((x,2.0,5.05)),(.20,.20,.22),s.m) for x in(-1.6,4.4)]
    def key(s,f,t):
        u=(max(0,math.sin(t*2*pi/.9))**1.5 if t<s.t1 else 0)
        for l in s.L: l.energy=1100*u; l.keyframe_insert('energy',frame=f)
        i=s.m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; i.default_value=.2+9*u; i.keyframe_insert('default_value',frame=f)
def glb(n,at,turn=0,scale=1): return S.imported(LIB+n+'.glb',at,turn,scale)[0]
def nanas(lit=0):
    """x along the room; the hall door is at -X, Nana comes from there; the lamp's table is at +X"""
    from PIL import Image,ImageDraw
    p=ART+'paper.png'
    if not os.path.exists(p):
        im=Image.new('RGB',(512,512),(196,172,128)); d=ImageDraw.Draw(im)
        for x in(0,256): d.rectangle((x,0,x+110,512),fill=(186,158,112))
        for x,y in((55,70),(311,326),(183,200),(439,456),(55,330),(311,70)):
            for k in range(6): a=k*pi/3; d.ellipse((x+17*math.cos(a)-11,y+17*math.sin(a)-11,x+17*math.cos(a)+11,y+17*math.sin(a)+11),fill=(168,70,64))
            d.ellipse((x-9,y-9,x+9,y+9),fill=(226,190,90)); d.line((x,y+26,x,y+60),fill=(84,104,60),width=5); d.ellipse((x,y+34,x+24,y+48),fill=(84,104,60))
        im.save(p)
    w=mat('Paper',(1,1,1),.8); t=w.node_tree; g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,1.6); n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); n.projection='BOX'; t.links.new(g.outputs['Position'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs[0]); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    fl=texmat('Boards','red_brick',2.,(1,1,1)) if 0 else mat('Wood',(.20,.095,.040),.35,Coat_Weight=.2); wt=mat('NTrim',(.72,.68,.58),.5); X0,X1,Y0,Y1,H=-3.6,4.0,-3.6,2.5,2.9
    box((X0-2.5,Y0,-.1),(X1,Y1,0),fl); boxes([((X0,y,-.001),(X1,y+.006,.0015)) for y in np.arange(Y0,Y1,.14)],mat('Gap',(.05,.02,.01),.9)); box((X0,Y1,0),(X1,Y1+.15,H),w); box((X1,Y0,0),(X1+.15,Y1,H),w); boxes([((X0-.15,Y0,0),(X0,-.85,H)),((X0-.15,.45,0),(X0,Y1,H)),((X0-.15,-.85,2.15),(X0,.45,H))],w); box((X0-2.5,Y0-.15,0),(X1,Y0,H),w); box((X0-2.5,Y0,H),(X1,Y1,H+.1),mat('NCeil',(.7,.67,.6),.9)); box((X0-2.5,Y0,0),(X0-2.4,Y1,H),w)
    boxes([((X0,Y1-.03,0),(X1,Y1,.16)),((X1-.03,Y0,0),(X1,Y1,.16)),((X0-.17,-.95,0),(X0+.03,-.85,2.25)),((X0-.17,.45,0),(X0+.03,.55,2.25)),((X0-.17,-.95,2.15),(X0+.03,.55,2.27)),((X0,Y1-.05,2.72),(X1,Y1,2.82))],wt,'ntrim',.006)
    # window with the moon
    sky=mat('NSky',(.035,.07,.20),.5,emit=1.1); box((-1.55,Y1-.02,1.0),(-.25,Y1-.01,2.3),sky); prim('cyl',V((-.62,Y1-.03,2.0)),(.20,.20,.01),mat('Moon',(1,.96,.82),.5,emit=5),(pi/2,0,0),0,40); boxes([((-1.62,Y1-.07,.93),(-.18,Y1,1.0)),((-1.62,Y1-.07,2.3),(-.18,Y1,2.37)),((-1.62,Y1-.07,1.),(-1.55,Y1,2.3)),((-.25,Y1-.07,1.),(-.18,Y1,2.3)),((-.92,Y1-.05,1.),(-.88,Y1,2.3)),((-1.55,Y1-.05,1.63),(-.25,Y1,1.67))],wt)
    cu=mat('Curtain',(.32,.05,.06),.9,Sheen_Weight=.4)
    for a,b in((-1.95,-1.50),(-.30,.15)): P=[(a+(b-a)*i/40,Y1-.10+.035*math.sin(i*1.1),z) for z in(.75,2.45) for i in range(41)]; mesh('curtain',P,[(i,i+1,42+i,41+i) for i in range(40)],cu)
    glb('sofa.two-seat',(1.6,1.95,0),0); glb('table.side-tall',(2.75,.10,0),0); glb('chair.arm-classic',(-2.7,1.75,0),35); glb('plant.floor-02',(3.45,1.9,0),0)
    r=mat('RugN',(.36,.06,.055),.95,Sheen_Weight=.3); lathe([(1.45,0),(1.45,.012),(.001,.012)],r,64,cap=False).scale=(1.35,.80,1); lathe([(1.34,.0125),(1.24,.0128)],mat('RugN2',(.70,.55,.30),.95),64,cap=False).scale=(1.35,.80,1)
    painting(5,(.95,Y1-.02,1.95),.62); S.box  # portraits of friends
    painting(0,(2.3,Y1-.02,1.95),.55); painting(1,(X1-.02,-.4,1.8),.8,-90)
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.3,.42,.8,1); b.inputs[1].default_value=.05
    G.area((-5.2,-.2,2.4),(-1.,0,.8),.9,150,(1,.74,.42)); G.area((-1.0,-3.2,2.6),(.2,.4,.7),1.6,70,(.50,.64,1)); G.area((1.5,-2.6,2.7),(.9,.6,.5),1.4,38,(.62,.72,1))
