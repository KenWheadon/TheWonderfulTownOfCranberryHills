"""The zebra's house.  pad(): his front room, x along the room, front door in the wall at -X.   yard(): the outside, front door at (0,3) facing -Y, path, pavement, street.
Both return a dict; 'door' is a function key(frame, 0 shut .. 1 wide open)."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, setpieces as S, goods as GD, loot as LT
from base import texmat, box, boxes, lathe, mesh, tube, put, empty, link, mat
from people import prim
from rooms import glb, spot, ART
V=Vector; pi=math.pi
def paper():
    from PIL import Image,ImageDraw
    p=ART+'zpaper.png'
    if not os.path.exists(p):
        N=768; im=Image.new('RGB',(N,N),(150,58,20)); d=ImageDraw.Draw(im)
        for cx,cy in((0,0),(N,0),(0,N),(N,N),(N//2,N//2)):
            for r,c in((262,(196,104,30)),(212,(232,182,92)),(160,(150,58,20)),(112,(214,136,44)),(62,(96,30,22)),(26,(236,200,120))): d.rounded_rectangle((cx-r*.72,cy-r,cx+r*.72,cy+r),radius=r*.70,fill=c)
        im.save(p)
    m=mat('ZPaper',(1,1,1),.6); t=m.node_tree; g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.05,)*3; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); n.projection='BOX'; t.links.new(g.outputs['Position'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs[0]); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def portrait(at,w,rot=0):
    im=bpy.data.images.load(ART+'zebra.png',check_existing=True); h=w*im.size[1]/im.size[0]; m=mat('ArtZ',(1,1,1),.4,Coat_Weight=.2); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=im; t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); g=mat('GiltZ',(.85,.52,.14),.22,1.); e=empty('art',at,rot); o=mesh('canvas',[(-w/2,-.02,-h/2),(w/2,-.02,-h/2),(w/2,-.02,h/2),(-w/2,-.02,h/2)],[(0,1,2,3)],m,False,e); u=o.data.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
    for f,y,b in((.13,-.05,.03),(.07,-.09,.02)): boxes([((-w/2-f,y,h/2),(w/2+f,0,h/2+f)),((-w/2-f,y,-h/2-f),(w/2+f,0,-h/2)),((-w/2-f,y,-h/2),(-w/2,0,h/2)),((w/2,y,-h/2),(w/2+f,0,h/2))],g,'frame',b,e)
def leaf(hinge,axis_deg,w=1.26,h=2.13,out=False):
    """the front door: purple, gold studs, a lion-size knocker. Hinged at its left edge; leaf runs along local +X"""
    pv=empty('hinge',hinge,axis_deg); m=mat('DoorP',(.16,.010,.30),.25,Coat_Weight=.6); g=mat('DoorG',(.95,.62,.18),.2,1.); box((0,-.03,.01),(w,.03,h),m,'leaf',.006,pv)
    for y in(-.036,.036):
        s=1 if y>0 else -1
        for zz,hh in((.18,.62),(.98,.95)): 
            for a,b in((.16,w/2-.05),(w/2+.05,w-.16)): boxes([((a,y-.006,zz),(b,y+.006,zz+.03)),((a,y-.006,zz+hh),(b,y+.006,zz+hh+.03)),((a,y-.006,zz),(a+.03,y+.006,zz+hh)),((b-.03,y-.006,zz),(b,y+.006,zz+hh+.03))],g,'panel',0,pv)
        k=prim('sph',V((w-.09,y+s*.045,1.02)),(.07,.07,.07),g); k.parent=pv
    def key(f,u): pv.rotation_euler=(0,0,math.radians(axis_deg)-math.radians(100 if out else 165)*-u); pv.keyframe_insert('rotation_euler',frame=f)
    return key
def neon(txt,at,size,col,rot=(90,0,0),emit=9,w=.0):
    m=mat('Neon'+txt,col,.4,emit=emit); o=S.text(txt,at,size,m,rot,.012); return o
def ball(at,r=.24):
    n,k=36,18; P=[];F=[]
    for i in range(k):
        for j in range(n):
            a0,a1=pi*i/k+.012,pi*(i+1)/k-.012; b0,b1=2*pi*j/n+.02,2*pi*(j+1)/n-.02; q=len(P); P+=[(r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)) for a,b in((a0,b0),(a1,b0),(a1,b1),(a0,b1))]; F.append((q,q+1,q+2,q+3))
    o=mesh('disco',P,F,mat('Mirror',(.9,.9,.95),.03,1.),False); o.location=at; prim('sph',V(at),(2*r*.985,)*3,mat('DiscoIn',(.05,.05,.06),.4)); tube([(at[0],at[1],at[2]+r),(at[0],at[1],at[2]+r+.6)],.008,mat('Chr',(.6,.6,.6),.2,1.),8); return o
X0,X1,Y0,Y1,HH=-3.6,4.0,-3.8,2.5,2.9
def pad(sofa=True,lampgone=False):
    w=paper(); gold=mat('PGold',(.92,.60,.18),.22,1.); fl=mat('Shag',(.30,.018,.030),.95,Sheen_Weight=.6); t=fl.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=85; n.inputs['Detail'].default_value=3; g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],n.inputs[0]); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1.; b.inputs['Distance'].default_value=.03; t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    cl=mat('PCeil',(.42,.36,.30),.8); wt=gold
    box((X0,Y0,-.1),(X1,Y1,0),fl); box((X0,Y1,0),(X1,Y1+.15,HH),w); box((X1,Y0,0),(X1+.15,Y1,HH),w); boxes([((X0-.15,Y0,0),(X0,-.85,HH)),((X0-.15,.45,0),(X0,Y1,HH)),((X0-.15,-.85,2.15),(X0,.45,HH))],w); box((X0,Y0-.15,0),(X1,Y0,HH),w); box((X0,Y0,HH),(X1,Y1,HH+.1),cl)
    boxes([((X0,Y1-.03,0),(X1,Y1,.15)),((X1-.03,Y0,0),(X1,Y1,.15)),((X0,Y0,0),(X0+.03,-.95,.15)),((X0,.55,0),(X0+.03,Y1,.15)),((X0-.17,-.95,0),(X0+.04,-.85,2.25)),((X0-.17,.45,0),(X0+.04,.55,2.25)),((X0-.17,-.95,2.15),(X0+.04,.55,2.27)),((X0,Y1-.05,2.74),(X1,Y1,2.84)),((X0,Y0,2.74),(X0+.05,Y1,2.84)),((X1-.05,Y0,2.74),(X1,Y1,2.84))],wt,'trim',.006)
    # what you see through the open door: his porch and an evening sky
    box((X0-3.4,-4,-.1),(X0-.15,4,-.005),mat('PorchF',(.40,.37,.35),.8)); box((X0-14,-14,-.2),(X0-3.4,14,-.02),mat('Lawn',(.10,.20,.06),.95)); box((X0-15,-16,-1),(X0-14.9,16,9),mat('Eve',(.62,.58,.80),.6,emit=1.1))
    boxes([((X0-3.5,y,0),(X0-3.44,y+.10,.85)) for y in [k*.16 for k in range(-28,29)] if abs(y+.15)>.65]+[((X0-3.44,-4.5,h),(X0-3.42,-.85,h+.07)) for h in(.25,.6)]+[((X0-3.44,.45,h),(X0-3.42,4.5,h+.07)) for h in(.25,.6)],mat('FenceW',(.85,.84,.82),.6))
    for y,r in((-3.4,1.5),(2.6,1.9),(5.2,1.4)): bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=r,location=(X0-9,y,2.6)); bpy.context.object.data.materials.append(mat('TreeE',(.10,.26,.09),.95,emit=.12)); box((X0-9.1,y-.1,0),(X0-8.9,y+.1,2),mat('TrunkE',(.08,.05,.03),.9))
    out={'door':leaf((X0-.06,.45,0),-90)}
    if sofa:
        so=S.imported(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib/sofa.three-seat.glb'),(1.75,1.92,0),0,1)[0]
    glb('plant.floor-02',(3.5,1.9,0),0); glb('plant.floor-tall',(-3.1,2.0,0),0); glb('table.side-tall',(3.05,.95,0),0)
    leop=mat('LeopRug',(1,1,1),.95,Sheen_Weight=.4); t=leop.node_tree; g=t.nodes.new('ShaderNodeNewGeometry'); v=t.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=9; t.links.new(g.outputs['Position'],v.inputs['Vector']); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(.42,.20,.05,1); e[1].position=.30; e[1].color=(.02,.010,.006,1); q=e.new(.47); q.color=(.66,.42,.16,1); t.links.new(v.outputs['Distance'],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); lathe([(1.5,0),(1.5,.018),(.001,.018)],leop,72,cap=False).scale=(1.45,.85,1)
    portrait((-.55,Y1-.01,1.72),.86); neon('MY HOUSE',(1.75,Y1-.05,2.08),.36,(1.,.05,.45)); box((.75,Y1-.02,1.98),(2.75,Y1-.005,2.42),mat('NeonB',(.012,.010,.014),.3))
    for x in(-2.35,): lathe([(.13,0),(.13,.03),(.10,.05),(.10,.95),(.13,.98),(.13,1.02)],gold,40).location=(x,2.05,0); e=LT.vase(); e.root.location=(-2.35,2.05,1.02); e.root.scale=(.62,)*3
    ball((.4,-.2,2.42)); wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1,.72,.5,1); b.inputs[1].default_value=.10
    k=.6 if lampgone else 1.; G.area((-.2,-3.2,2.75),(0,.6,.9),2.2,165*k,(1,.80,.58)); G.area((2.6,-1.2,2.75),(1.6,1.6,.8),1.5,80*k,(1,.62,.40)); G.area((-3.0,-2.2,2.7),(-2.2,0,1.),1.3,60*k,(1,.75,.55)); G.area((X0-1.6,-.2,2.3),(-2.6,-.2,1.),1.0,70,(.62,.55,1)); G.area((1.75,1.9,2.2),(1.2,0,.8),1.,34,(1,.10,.45))
    return out
def siding(name,col):
    m=mat(name,col,.55,Coat_Weight=.15); t=m.node_tree; g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],s.inputs[0]); q=t.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=.17; t.links.new(s.outputs[2],q.inputs[0]); f=t.nodes.new('ShaderNodeMath'); f.operation='FRACT'; t.links.new(q.outputs[0],f.inputs[0]); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.03; t.links.new(f.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); return m
def gable(x0,x1,y0,y1,z,rise,m,over=.35):
    c=(x0+x1)/2; P=[]; 
    for y in(y0-over,y1): P+=[(x0-over,y,z-.12),(c,y,z+rise),(x1+over,y,z-.12)]
    o=mesh('roof',P,[(0,1,4,3),(1,2,5,4)],m,False); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.14; return o
def window(x,y,z,w,h,glow,tr,face=-1):
    box((x-w/2,y-.02,z),(x+w/2,y+.01,z+h),glow); boxes([((x-w/2-.09,y-.07,z-.09),(x+w/2+.09,y,z)),((x-w/2-.09,y-.07,z+h),(x+w/2+.09,y,z+h+.09)),((x-w/2-.09,y-.07,z),(x-w/2,y,z+h)),((x+w/2,y-.07,z),(x+w/2+.09,y,z+h)),((x-.02,y-.05,z),(x+.02,y,z+h)),((x-w/2,y-.05,z+h*.52),(x+w/2,y,z+h*.52+.04))],tr,'win',.006)
def yard():
    base.stage((768,432),8,'qwantani_dusk_2_puresky',1.15,None,150,clamp=8); gr=texmat('Grass','leafy_grass',1.6,(.75,1.0,.55),1.4,sat=1.15); walk=texmat('Walk2','concrete_pavement_02',2.2,(1.0,.97,.94)); asph=texmat('Asph2','worn_asphalt',3.2,(.8,.78,.78)); con=texmat('Con2','brushed_concrete',2,(1.5,1.45,1.35))
    box((-40,-2.0,-.3),(40,40,-.03),gr); box((-40,-3.9,-.3),(40,-2.0,0),walk); box((-40,-4.05,-.3),(40,-3.9,.0),con); box((-40,-30,-.4),(40,-4.05,-.14),asph); box((-.75,-2.0,-.2),(.75,2.2,.0),walk,bevel=.01); boxes([((x,-7.6,-.14),(x+1.7,-7.48,-.137)) for x in range(-30,30,3)],mat('PaintY',(.7,.68,.6),.7))
    r=random.Random(2); P=[];F=[]     # blades of grass near the path, so the lawn has an edge
    for i in range(15000):
        x=r.uniform(-6.5,6.5); y=r.uniform(-1.98,2.9)
        if abs(x)<.77: x=math.copysign(.77+abs(x)*.5,x)
        a=r.uniform(0,6.28); l=r.uniform(.04,.10); k=len(P); dx,dy=.006*math.cos(a),.006*math.sin(a); tx,ty=r.gauss(0,.025),r.gauss(0,.025); P+=[(x-dx,y-dy,-.03),(x+dx,y+dy,-.03),(x+tx,y+ty,l-.03)]; F.append((k,k+1,k+2))
    mesh('blades',P,F,mat('Blade',(.09,.17,.035),.6),False)
    pur=siding('SidP',(.23,.055,.36)); gold=mat('YGold',(.92,.60,.18),.25,1.); wh=mat('YWhite',(.78,.74,.68),.5); roof=mat('Roof',(.045,.035,.05),.8); glow=mat('Glow',(1.,.62,.28),.4,emit=1.7)
    boxes([((-4.6,3.0,0),(-.63,8,3.3)),((.63,3.0,0),(4.6,8,3.3)),((-.63,3.0,2.15),(.63,3.2,3.3))],pur); gable(-4.6,4.6,3.0,8,3.3,2.2,roof); mesh('gab',[(-4.6,3.0,3.3),(4.6,3.0,3.3),(0,3.0,5.5)],[(0,1,2)],pur,False); boxes([((-4.62,2.95,3.2),(4.62,3.02,3.34)),((-4.66,2.94,0),(-4.5,3.05,3.3)),((4.5,2.94,0),(4.66,3.05,3.3)),((-.75,2.93,0),(-.63,3.2,2.27)),((.63,2.93,0),(.75,3.2,2.27)),((-.75,2.93,2.15),(.75,3.2,2.27))],gold,'trim',.01)
    box((-.63,3.2,0),(.63,3.25,.001),wh); box((-3,6.5,-.02),(3,6.6,3.3),mat('InW',(.45,.17,.06),.8,emit=.35)); box((-3,3.2,-.03),(3,6.5,0),mat('InF',(.26,.02,.03),.9)); box((-1.25,2.2,-.1),(1.25,3.0,.0),con,bevel=.01)
    box((-.45,2.25,.0),(.45,2.78,.018),mat('MatD',(.10,.05,.03),.95)); S.text('MINE',(0,2.40,.021),.22,mat('MatT',(.85,.62,.2),.8),(0,0,0),.002)
    for x in(-2.7,2.7): window(x,3.0,1.0,1.5,1.35,glow,gold)
    window(0,3.0,3.85,.7,.7,glow,gold)
    for x in(-1.12,1.12): lathe([(.11,0),(.11,.12),(.075,.16),(.065,1.4),(.068,2.5),(.10,2.56),(.12,2.62)],wh,32).location=(x,2.35,0); prim('sph',V((x*.80,2.90,1.95)),(.17,.17,.20),mat('PorchL',(1.,.72,.40),.4,emit=9))
    box((-1.4,2.1,2.62),(1.4,3.0,2.78),gold,bevel=.02); neon('MY HOUSE',(0,2.07,2.86),.42,(1.,.05,.45),emit=7); box((-1.35,2.10,2.80),(1.35,2.16,3.28),mat('SignB',(.012,.010,.014),.3))
    # hedge, fence, letter box, neighbours
    fn=[]; 
    for sx in(-1,1):
        for i in range(24): x=sx*(1.0+.16*i); fn+=[((x-.045,-1.86,0),(x+.045,-1.83,.62)),((x-.03,-1.86,.62),(x+.03,-1.83,.68))]
        fn+=[((sx*.95,-1.83,.18),(sx*4.8,-1.80,.25)),((sx*.95,-1.83,.46),(sx*4.8,-1.80,.53))]
    boxes(fn,wh,'fence',.004); put('garden_gnome',(1.5,1.7,-.03),-15,1.5); put('garden_gnome',(-1.9,1.2,-.03),25,1.5); 
    for x in(-3.6,3.5): put('potted_plant_04',(x,2.4,-.02),30*x,2.6)
    e=empty('mail',(1.35,-2.25,0),0); st=mat('MailW',(.80,.77,.72),.35); bk=mat('MailB',(.012,.010,.012),.35); box((-.045,-.045,0),(.045,.045,1.0),gold,parent=e); boxes([((-.11,-.25+.0625*i,1.0),(.11,-.25+.0625*(i+1),1.22),i%2) for i in range(8)],[st,bk],'mailbox',.004,e); box((.112,-.10,1.12),(.125,-.02,1.33),mat('Flag',(.8,.02,.03),.4),parent=e); S.text('Z',(1.35,-2.255-.25,1.05),.16,gold,(90,0,0),.004)
    for i,(x,c) in enumerate(((-14.5,(.30,.36,.40)),(14.5,(.46,.36,.22)))):
        m=siding(f'Sid{i}',c); box((x-4.2,3.4,0),(x+4.2,8,3.),m); gable(x-4.2,x+4.2,3.4,8,3.,1.9,roof); mesh('gab',[(x-4.2,3.4,3.),(x+4.2,3.4,3.),(x,3.4,4.8)],[(0,1,2)],m,False); [window(x+q,3.4,1.,1.2,1.2,glow if q<0 else mat('WinD',(.03,.04,.06),.1),wh) for q in(-2.4,2.4)]; box((x-.5,3.33,0),(x+.5,3.4,2.1),wh)
    rr=random.Random(5); lf=mat('Tree',(.030,.060,.022),.9)
    for x,y,h in((-8.2,5,5.2),(8.4,4.6,5.8),(-19,9,7),(20,9,7),(-6,13,8),(6.5,13,9)):
        tube([(x,y,0),(x+.1,y,h*.5)],[.16,.10],mat('Bark',(.08,.05,.035),.9),8)
        P=[];F=[]
        for i in range(2600): a=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized()*(rr.uniform(.6,1)**.4); c=V((x,y,h*.68))+V((a.x*h*.26,a.y*h*.26,a.z*h*.36)); u=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized(); w=u.orthogonal().normalized(); k=len(P); s=h*.028; P+=[tuple(c-u*s),tuple(c+w*s*.6),tuple(c+u*s),tuple(c-w*s*.6)]; F.append((k,k+1,k+2,k+3))
        mesh('leaves',P,F,lf,False)
    put('street_lamp_01',(-4.6,-3.4,0),0); put('covered_car',(6.6,-5.3,-.14),90)
    G.area((-4.5,-6.5,4.2),(0,0,1.0),3.0,420,(1,.72,.48)); G.area((5,-5,3.6),(0,1,1.0),2.5,120,(.62,.58,1)); l=bpy.data.lights.new('porch','POINT'); l.energy=60; l.color=(1,.70,.40); l.shadow_soft_size=.15; o=link(bpy.data.objects.new('porch',l)); o.location=(0,2.3,2.3)
    return {'door':leaf((-.63,3.12,0),0,out=True)}
def cupboard():
    """looking out from inside a kitchen cupboard; opening at y=0, camera behind it at +y"""
    wd=mat('CupW',(.26,.12,.05),.5); boxes([((-.52,0,-.02),(.52,.62,0)),((-.52,0,.62),(.52,.62,.64)),((-.54,0,0),(-.52,.62,.62)),((.52,0,0),(.54,.62,.62))],wd); D=[]
    for sx in(-1,1):
        p=empty('cd',(sx*.52,0,0)); box((0 if sx<0 else -.515,-.022,0),(.515 if sx<0 else 0,0,.62),mat('CupD',(.70,.52,.24),.35),parent=p); D.append((p,sx))
    c=mat('Can',(.70,.10,.06),.3,.6); [setattr(lathe([(.0,0),(.045,0),(.045,.13),(.0,.13)],mat(f'Can{i}',q,.3,.5),32),'location',(x,y,0)) for i,(x,y,q) in enumerate(((-.40,.16,(.75,.08,.05)),(-.30,.26,(.08,.35,.15)),(.38,.18,(.85,.55,.08)),(.29,.10,(.10,.18,.55))))]
    return D
def cup():
    """looking up out of a coffee cup; the rim is at z=.16"""
    lathe([(.105,.0),(.118,.05),(.128,.13),(.131,.160),(.138,.163),(.144,.158),(.140,.12),(.13,.0)],mat('China',(.82,.78,.70),.12,Coat_Weight=1.),72,cap=False)
