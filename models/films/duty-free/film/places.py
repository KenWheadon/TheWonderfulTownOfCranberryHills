"""Where they get caught: the border post, a shopping street, the mall.   border(), street(kind), mall(kind)"""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, goods as GD, gear as G
from base import texmat, box, boxes, put
from people import mat, prim, link, fabric
from setpieces import text, curves
V=Vector; pi=math.pi
def far_city(at,n,seed,w,rng=(18,70),d=30,axis='x'):
    r=random.Random(seed); I=[]
    for i in range(n): x=at[0]+(i/(n-1)-.5)*w+r.uniform(-2,2); b=r.uniform(5,11); h=r.uniform(*rng)*(1-.55*abs(i/(n-1)-.5)*2); y=at[1]+r.uniform(0,d); I.append(((x-b/2,y,0),(x+b/2,y+8,h),r.randrange(3)) if axis=='x' else ((y,x-b/2,0),(y+8,x+b/2,h),r.randrange(3)))
    boxes(I,[winmat('FarA',(.42,.50,.58)),winmat('FarB',(.52,.55,.58)),winmat('FarC',(.36,.44,.54))],'far')
def winmat(n,c):
    m=mat(n,c,.6); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); b=N.new('ShaderNodeTexBrick'); b.offset=0; mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(pi/2,0,0); L.new(g.outputs['Position'],mp.inputs[0]); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=1.6; b.inputs['Row Height'].default_value=2.4; b.inputs['Mortar Size'].default_value=.35; b.inputs['Color1'].default_value=(c[0]*.55,c[1]*.6,c[2]*.7,1); b.inputs['Color2'].default_value=(c[0]*.7,c[1]*.74,c[2]*.8,1); b.inputs['Mortar'].default_value=(*c,1); L.new(mp.outputs[0],b.inputs[0]); L.new(b.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
def sky(sun,rot=0,strength=.9): base.stage((768,432),8,'kloofendal_48d_partly_cloudy_puresky',strength,sun,rot,clamp=5)
def cone(x,y):
    o=mat('ConeO',(.90,.20,.02),.45); w=mat('ConeW',(.88,.88,.86),.4)
    for p,m in(([(.13,.02),(.105,.20)],o),([(.105,.20),(.080,.34)],w),([(.080,.34),(.058,.46)],o),([(.058,.46),(.028,.62),(.001,.625)],o)): base.lathe(p,m,24,cap=False).location=(x,y,0)
    box((x-.18,y-.18,0),(x+.18,y+.18,.025),o)
def border():
    """the road runs along Y. The frogs come from -Y; the city is at +Y"""
    asph=texmat('Asphalt','worn_asphalt',3.2,(1,.97,.94)); g=mat('Dry',(.30,.25,.13),.95); t=g.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.6; n.inputs['Detail'].default_value=8; q=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(q.outputs['Position'],n.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.16,.17,.055,1); e[1].position=.65; e[1].color=(.42,.33,.17,1); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    box((-4.6,-160,-.2),(4.6,160,0),asph); box((-200,-160,-.3),(200,160,-.03),g); wh=mat('Paint',(.72,.71,.66),.7); yel=mat('PaintY',(.75,.50,.05),.7); boxes([((x-.05,-160,0),(x+.05,160,.004),0) for x in(-4.2,4.2)],wh); boxes([((-.06,y,0),(.06,y+2.4,.004)) for y in range(-60,-6,5)],yel); boxes([((-4.1,2.35,0),(.9,2.65,.004))],wh)
    # hills on the country side
    P=[];nx,ny=70,14
    for j in range(ny):
        for i in range(nx): x=(i/(nx-1)-.5)*420; y=-150-j*12; P.append((x,y,-2+30*math.sin(pi*j/(ny-1))**1.0*(.45+.8*noise.noise(V((x*.012,j*.16,3)))+.25*noise.noise(V((x*.05,j*.4,1))))))
    base.mesh('hills',P,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],mat('Hill',(.27,.31,.22),1.)); far_city((0,120),26,4,170)
    # the booth
    w=mat('BoothW',(.78,.78,.74),.5); b=mat('BoothB',(.05,.12,.28),.4); gl=mat('BoothG',(.10,.16,.19),.06,Coat_Weight=1.); m=mat('Pole',(.30,.31,.33),.4,.8); x0,x1,y0,y1=1.7,3.9,1.2,3.6
    boxes([((x0,y0,0),(x1,y1,1.0),0),((x0,y0,2.2),(x1,y1,2.45),0),((x0+.04,y0+.04,1.0),(x1-.04,y1-.04,2.2),2),((x0-.5,y0-.7,2.45),(x1+.4,y1+.5,2.62),1),((x0-.01,y0-.01,.72),(x1+.01,y1+.01,.86),1)]+[((x-.04,y-.04,1.),(x+.04,y+.04,2.2),0) for x in(x0+.04,x1-.04,(x0+x1)/2) for y in(y0+.04,y1-.04,(y0+y1)/2)],[w,b,gl],'booth',.008)
    GD.sign([('BORDER CONTROL',.20,0,(.95,.93,.85))],((x0+x1)/2-.05,y0-.72,2.80),2.5,.34,(.05,.12,.28))
    # the arm, down across the road behind the officer
    red=mat('ArmR',(.70,.03,.03),.4); box((1.10,1.75,0),(1.42,2.10,1.10),mat('ArmBox',(.85,.55,.04),.4),bevel=.02); boxes([((1.1-.5*(i+1),1.90,1.0),(1.1-.5*i,1.94,1.10),i%2) for i in range(11)],[red,wh],'arm'); box((-4.45,1.86,0),(-4.35,1.98,1.0),m)
    # gantry over the road towards the city
    boxes([((-4.9,5.0,0),(-4.7,5.2,5.4)),((4.7,5.0,0),(4.9,5.2,5.4)),((-4.9,5.0,5.2),(4.9,5.2,5.4))],m); GD.sign([('WELCOME TO THE CITY',.46,.28,(.95,.95,.92)),('BREAD AVAILABLE EVERYWHERE',.26,-.36,(.95,.95,.92))],(0,4.9,4.5),6.6,1.6,(.02,.23,.12))
    # country side: a board for people arriving, barriers, cones, lamp posts
    GD.sign([('FRESH BREAD',.50,.42,(.97,.93,.80)),('$3',.80,-.40,(1.,.80,.10))],(5.4,-13.,2.9),4.0,2.0,(.45,.06,.03),200); [box((x-.06,-12.95,0),(x+.06,-12.85,2.),m) for x in(4.2,6.6)]
    for y in(-3.0,-5.2,-7.4,-9.6): put('concrete_road_barrier',(4.75,y,0),90)
    for x,y in((-3.9,-1.9),(1.55,-1.2),(1.55,-2.9),(1.55,-4.6)): cone(x,y)
    for y in(-9,-24,-40): curvepole(-5.4,y,m)
    sky(((-.75,.45,.62),4.2,(1,.83,.64)),40,.85)
def curvepole(x,y,m): link(bpy.data.objects.new('lp',curves([([(x,y,0),(x,y,5.2),(x+.3,y,5.8),(x+1.4,y,6.0)],False)],.06,m,'lp',3))); box((x+1.2,y-.12,5.9),(x+1.9,y+.12,6.0),m)
def awning(x0,x1,y,z,c1,c2,d=1.1):
    n=int((x1-x0)/.28); w=(x1-x0)/n; I=[];P=[];F=[];M=[]
    for i in range(n):
        k=len(P); a,b=x0+i*w,x0+(i+1)*w; P+=[(a,y,z),(b,y,z),(b,y-d,z-.42),(a,y-d,z-.42),(b,y-d,z-.60),(a,y-d,z-.60)]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5)]; M+=[i%2]*2
    o=base.mesh('awning',P,F,c1,False); o.data.materials.append(c2); o.data.polygons.foreach_set('material_index',M); o.modifiers.new('t','SOLIDIFY').thickness=.012
def street(kind='banana'):
    """facades at y=3 looking at -Y, pavement 0..3, road below 0"""
    asph=texmat('Asphalt','worn_asphalt',3.2,(.9,.88,.86)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.05,1.02,.98)); br=texmat('Brick','red_brick',2.2,(.95,.86,.80)); br2=texmat('Brick2','red_brick',2.2,(1.25,1.15,.95),sat=.35); con=texmat('Con','brushed_concrete',2,(1.6,1.55,1.4)); tr=mat('Trim',(.045,.05,.055),.35,.5); gl=mat('ShopG',(.06,.09,.10),.05,Coat_Weight=1.); wh=mat('Paint',(.72,.71,.66),.7); wd=mat('WinF',(.75,.73,.68),.5)
    box((-60,-60,-.3),(60,0,-.14),asph); box((-60,-.16,-.3),(60,0,.0),con,bevel=.012); box((-60,0,-.3),(60,60,-.002),walk); boxes([((x,-3.6,-.14),(x+1.6,-3.48,-.136)) for x in range(-30,30,3)],wh)
    shops=[(-14,-7.6,'LAUNDRY',(.10,.22,.32),0),(-7.6,-2.0,'BOOKS',(.05,.17,.10),1),(-2.0,4.2,None,None,0),(4.2,9.6,'RUGS',(.24,.02,.04),1),(9.6,15.4,'TACOS',(.55,.24,.03),0),(15.4,22,'SHOES',(.12,.10,.25),1),(22,30,'HATS',(.05,.05,.05),0)]
    for i,(a,b,nm,c,k) in enumerate(shops):
        H=(7.6,9.4,8.4,10.2)[i%4]; m=(br,br2)[k]; box((a,3.25,3.3),(b,6,H),m); box((a,3.0,0),(a+.35,3.4,3.3),m); box((b-.35,3.0,0),(b,3.4,3.3),m); box((a-.05,2.95,H),(b+.05,6,H+.25),con); box((a,2.96,3.12),(b,3.4,3.42),tr)
        I=[]; J=[]; nw=max(2,int((b-a)/1.7))
        for zz in(4.3,6.6):
            if zz+1.6>H: continue
            for q in range(nw): xx=a+(q+.5)*(b-a)/nw; I.append(((xx-.45,3.20,zz),(xx+.45,3.27,zz+1.5))); J+= [((xx-.53,3.16,zz-.08),(xx+.53,3.30,zz)),((xx-.50,3.17,zz+1.5),(xx+.50,3.30,zz+1.58)),((xx-.02,3.17,zz),(xx+.02,3.2,zz+1.5)),((xx-.45,3.17,zz+.73),(xx+.45,3.2,zz+.77))]
        boxes(I,gl); boxes(J,wd)
        box((a+.35,3.2,.55),(b-.35,3.24,3.12),gl); box((a+.35,3.05,0),(b-.35,3.3,.55),tr); boxes([((x-.035,3.1,.5),(x+.035,3.26,3.12)) for x in np.linspace(a+.38,b-.38,5)],tr)
        if nm: GD.sign([(nm,.42,0,(.95,.88,.70))],((a+b)/2,2.94,3.66),min(4.2,b-a-.5),.62,c)
    red,wt,gr=mat('AwR',(.62,.03,.03),.8),mat('AwW',(.85,.83,.76),.8),mat('AwG',(.03,.28,.10),.8); I=[(('FRUIT',.44,0,(.95,.90,.70)),(.04,.25,.10)),(('CORNER STORE',.38,0,(.95,.90,.75)),(.08,.14,.36))][kind!='banana']; GD.sign([I[0]],(1.1,2.94,3.72),4.6,.62,I[1]); awning(-1.6,3.8,3.0,3.10,gr if kind=='banana' else red,wt)
    wood=mat('CrateW',(.42,.26,.12),.8)
    if kind=='banana':       # stalls full of bananas, and what they cost
        for i,x in enumerate((-.9,.35,1.6,2.85)):
            boxes([((x-.55,2.25,0),(x+.55,2.95,.62)),((x-.58,2.16,.62),(x+.58,2.20,.80)),((x-.58,2.95,.62),(x+.58,2.99,1.0)),((x-.58,2.16,.62),(x-.54,2.99,.84)),((x+.54,2.16,.62),(x+.58,2.99,.84))],wood,'stall',.004)
            r=random.Random(i)
            for u in range(4):
                for w in range(3): put('bananas',(x-.40+.27*u,2.32+.24*w,.66+.07*w),r.uniform(0,360),1.15,tilt=(r.uniform(-15,15),r.uniform(-15,15)))
        GD.sign([('BANANAS',.17,.10,(.10,.07,.02)),('25¢',.24,-.11,(.62,.03,.02))],(1.0,2.14,1.18),.92,.50,(.96,.84,.18)); box((.98,2.15,.6),(1.02,2.18,1.0),wood)
    else:
        GD.sign([('MILK',.26,.16,(.05,.16,.50)),('$3',.34,-.17,(.62,.03,.02))],(1.35,3.02,1.95),1.05,.80,(.95,.95,.92)); GD.sign([('COLD!',.13,0,(.95,.95,.95))],(1.35,3.01,1.38),.62,.20,(.05,.16,.50)); GD.sign([('EGGS  $4',.16,0,(.1,.1,.1))],(-.2,3.02,2.0),.95,.34,(.95,.92,.80)); put('painted_wooden_bench',(2.9,2.55,0),0)
    put('street_lamp_01',(-3.4,.45,0),0); put('street_lamp_01',(8.2,.45,0),0); put('fire_hydrant',(7.0,.45,0),20); put('metal_trash_can',(3.95,2.5,0),0); put('metal_trash_can',(-4.4,2.6,0),0); [put('planter_box_01',(x,2.75,0),0) for x in(6.2,7.6)]; [put('potted_plant_04',(x,2.72,.0),40*x,2.2) for x in(-6.,-5.0)]
    for x in(11.5,-9.5): put('covered_car',(x,-1.35,-.14),90)
    # the far ends of the street
    far_city((0,34),12,7,70,(14,40),20,'y'); r=random.Random(5); I=[((s*34+min(0,s*8)*1.,y,0),(s*34+max(0,s*8)*1.,y+7,r.uniform(9,24)),r.randrange(2)) for s in(-1,1) for y in range(-26,20,7)]; boxes(I,[br,br2],'ends').visible_shadow=False; boxes([((x,-17,0),(x+7,-11,r.uniform(8,15)),r.randrange(2)) for x in range(-35,35,7)],[br,br2],'across').visible_shadow=False
    sky(((-.55,-.62,.75),4.0,(1,.93,.84)) if kind=='banana' else ((-.62,-.80,.62),4.6,(1,.84,.66)),120,.9)
def mall(kind='gnome'):
    """a corridor along X, 6.6 wide, shops both sides"""
    fl=mat('MallFl',(.6,.6,.58),.12,Coat_Weight=.4); t=fl.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1.25; c.inputs['Color1'].default_value=(.70,.67,.60,1); c.inputs['Color2'].default_value=(.55,.50,.43,1); L.new(g.outputs['Position'],c.inputs[0]); L.new(c.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    w=mat('MallW',(.80,.77,.70),.7); d=mat('MallD',(.10,.10,.11),.4); W=3.3; H=4.0; X0,X1=-16,26; box((X0,-W,-.1),(X1,W,0),fl); box((X0-.2,-W-4,0),(X0,W+4,H),w); box((X1,-W-4,0),(X1+.2,W+4,H),w); lit=mat('Panel',(1,.96,.88),.5,emit=5.); lit.cycles.emission_sampling='NONE'
    box((X0,-W,H),(X1,W,H+.1),w); boxes([((x,-.55,H-.03),(x+1.6,.55,H-.01)) for x in range(-15,26,3)],lit); boxes([((X0,s*W-(.0 if s>0 else .25),3.05),(X1,s*W+(.25 if s>0 else 0),H)) for s in(-1,1)],w)
    A=[('LAMPS  $12' if kind=='lamp' else 'GARDEN WORLD',(.05,.30,.12) if kind!='lamp' else (.45,.28,.05)),('SOCKS',(.55,.05,.20)),('PRETZELS',(.45,.24,.05)),('PHONES',(.05,.15,.45)),('MATTRESS',(.20,.08,.40)),('CANDLES',(.50,.32,.10))]; ins=[(.95,.80,.55),(.70,.82,.95),(.95,.70,.60),(.75,.92,.75)]
    for s in(-1,1):
        for i,x in enumerate(range(-15,26,5)):
            k=(i-3)%6 if s>0 else (i+1)%6; nm,cl=A[k]; y=s*W; a,b=x,x+5; col=ins[(i+(s>0))%4]; inn=mat('In%d'%((i+(s>0))%4),col,.8,emit=.55); inn.cycles.emission_sampling='NONE'; box((a+.2,y+s*2.4,0),(b-.2,y+s*2.5,3.05),inn); box((a,min(y,y+s*2.5),0),(a+.2,max(y,y+s*2.5),3.05),w); box((a,min(y,y+s*2.5),-.02),(b,max(y,y+s*2.5),.01),d); box((a,min(y,y+s*2.5),3.0),(b,max(y,y+s*2.5),3.06),inn)
            GD.sign([(nm,.34,0,(1.,.95,.80))],(x+2.5,y-s*.05,3.45),3.6,.56,cl,0 if s>0 else 180,emit=0); boxes([((q-.03,y-.04,0),(q+.03,y+.04,3.05)) for q in(a+.2,a+1.8,b-1.8,b-.2)],d); r=random.Random(i*7+s)
            if not(s>0 and i==3): boxes([((q,y+s*1.6-.2,0),(q+.5,y+s*1.6+.2,r.uniform(.7,1.9)),r.randrange(3)) for q in np.arange(a+.5,b-.7,.75)],[mat('It%d'%z,cq,.6) for z,cq in enumerate(((.55,.12,.10),(.12,.25,.50),(.80,.70,.45)))],'stock')
    # the shop next to them: exactly the thing they smuggled
    y=W+.55
    if kind=='gnome':
        sh=mat('ShelfW',(.62,.45,.26),.6); boxes([((.35,y-.22,z-.04),(4.6,y+.25,z)) for z in(.35,1.05,1.75)],sh); r=random.Random(2)
        for z in(.35,1.05,1.75):
            for q in range(9): put('garden_gnome',(.65+.46*q,y,z),r.uniform(-14,14),1.)
        GD.sign([('GNOMES',.20,.13,(.08,.30,.10)),('$4',.36,-.13,(.65,.03,.02))],(2.5,W+.12,2.50),1.25,.66,(.96,.90,.62))
    else:
        for q in range(5): x=.7+.85*q; base.lathe([(.12,0),(.12,.02),(.012,.05),(.012,1.2)],mat('Chrome',(.62,.63,.65),.22,1.),24).location=(x,y+.2,0); base.lathe([(.20,1.18),(.12,1.46)],mat('LitShade',(1,.80,.50),.7,emit=1.6),32,cap=False).location=(x,y+.2,0)
    for x in(-6.,7.2,13.): put('planter_box_01',(x,-1.9,0),90); put('potted_plant_01',(x,-1.9,.32),x*50,1.5)
    for x in(9.2,-9.): put('painted_wooden_bench',(x,2.3,0),0)
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(1,.94,.86,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.35
    for x in(-9,-3,3,9,16): G.area((x,0,3.9),(x,0,0),2.6,150,(1,.95,.86))
