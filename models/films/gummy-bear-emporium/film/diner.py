"""The diner. The counter runs along X at y=0, its top at Z0. The kitchen is at -Y, the customers and the street at +Y."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
from base import box, boxes, lathe, mesh, tube, put, texmat, DL
import base, setpieces as S, gear as G, toppings as TP
V=Vector; pi=math.pi; Z0=1.05; X0,X1,YK,YW,H=-5.6,5.6,-2.15,4.6,3.0
def pal():
    return dict(red=mat('Vinyl',(.42,.012,.016),.28,Coat_Weight=.5),teal=mat('Teal',(.10,.36,.34),.55),cream=mat('Cream',(.74,.66,.50),.6),chrome=mat('Chrome',(.78,.79,.81),.10,1.),steel=mat('Steel',(.50,.51,.53),.32,1.),white=mat('WhiteC',(.80,.79,.76),.2,Coat_Weight=.6),black=mat('BlackC',(.015,.015,.017),.35),wood=mat('WoodD',(.16,.065,.025),.45),top=mat('Laminate',(.70,.66,.58),.16,Coat_Weight=.5))
def floor():
    m=mat('Check',(.8,.8,.8),.18,Coat_Weight=.4); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/.40; c.inputs[1].default_value=(.70,.66,.56,1); c.inputs[2].default_value=(.018,.018,.020,1); mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(.011,.012,.013); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],c.inputs[0]); L.new(c.outputs[0],N['Principled BSDF'].inputs['Base Color']); return box((X0,YK,-.05),(X1,YW,0),m,'floor')
def plate(R=.150):
    m=mat('Plate',(.86,.85,.82),.10,Coat_Weight=1.); o=lathe([(.0,.004),(.060,.004),(.070,.001),(.074,.001),(.080,.005),(.108,.010),(R-.004,.019),(R,.0215),(R-.001,.0235),(R-.010,.0225),(.108,.0135),(.098,.0095),(.0,.0085)],m,72,'plate',cap=False); r=mat('PlateRim',(.50,.02,.02),.12,Coat_Weight=1.); q=lathe([(R-.018,.0212),(R-.018,.0222),(R-.014,.0232),(R-.0135,.0222)],r,72,'platerim',o,False); return o
PZ=.0088       # how high the plate carries the stack
def fork(L=.195):
    """origin where a fist would hold it; tines along +Z, bowed towards +Y"""
    m=mat('Chrome',(.78,.79,.81),.10,1.); P=[(0,.004,-.075),(0,.003,-.06),(0,.0,-.02),(0,-.002,.03),(0,.001,.060),(0,.004,.075)]; W=[.0085,.0080,.0055,.0036,.0040,.0060]; a=TP.sweep([V(p) for p in P],W,.0016,m,(0,1,0),12,'fork')
    b=TP.sweep([V((0,.004,.073)),V((0,.006,.080)),V((0,.007,.090)),V((0,.0065,.098))],[.0058,.0115,.0128,.0125],.0013,m,(0,1,0),12,'fk'); L_=[a,b]
    for x in(-.0104,-.0035,.0035,.0104): L_.append(TP.sweep([V((x,.0066,.096)),V((x,.0045,.112)),V((x*.98,.001,.128)),V((x*.96,-.0030,.141))],[.0021,.0019,.0016,.0005],[.0013,.0013,.0011,.0004],m,(0,1,0),8,'tine'))
    e=link(bpy.data.objects.new('fork',None)); e.rotation_mode='QUATERNION'
    for o in L_: o.parent=e
    return e
def knife():
    m=mat('Chrome',(.78,.79,.81),.10,1.); a=TP.sweep([V((0,0,-.085)),V((0,0,-.04)),V((0,0,.025))],[.0062,.0072,.0050],.0032,m,(0,1,0),12,'kn'); b=TP.sweep([V((0,0,.02)),V((.001,0,.05)),V((.002,0,.10)),V((.001,0,.125)),V((-.004,0,.14))],[.0055,.0090,.0095,.0080,.0015],.0008,m,(0,1,0),10,'bl'); e=link(bpy.data.objects.new('knife',None)); e.rotation_mode='QUATERNION'; a.parent=b.parent=e; return e
def dispenser(at,yaw=0):
    c=mat('Chrome',(.78,.79,.81),.10,1.); w=mat('Napkin',(.86,.85,.82),.9); k=mat('BlackC',(.015,.015,.017),.35); e=base.empty('disp',at,yaw)
    for o in(box((-.058,-.062,.0),(.058,.062,.165),c,'d',.010),box((-.040,-.064,.030),(.040,-.0600,.140),k,'d2',.003),box((-.036,-.067,.045),(.036,-.0615,.125),w,'d3',.002),box((-.036,-.090,.083),(.036,-.064,.0845),w,'d4'),box((-.066,-.070,-.0),(.066,.070,.010),c,'d5',.004)): o.parent=e
    return e
def bottle(at,col,name):
    m=mat('Bottle_'+name,col,.28,Coat_Weight=.4); e=base.empty('b_'+name,at); lathe([(0,0),(.030,0),(.0325,.004),(.0325,.030),(.0305,.045),(.0305,.085),(.0325,.10),(.0325,.128),(.029,.137),(.026,.140),(.024,.152),(.012,.160),(.0085,.170),(.0045,.205),(.002,.206)],m,36,name,e,False); return e
def shaker(at,col,cap):
    g=mat('Salt%.2f'%col[0],col,.3,Coat_Weight=1.); e=base.empty('shaker',at); lathe([(0,0),(.020,0),(.022,.004),(.018,.055),(.0165,.060)],g,24,'sh',e,False); lathe([(.0172,.058),(.0178,.062),(.0172,.074),(.010,.082),(0,.083)],cap,24,'cap',e,False); return e
class Box:
    """RAISINS"""
    W,D,H_=.072,.040,.105
    def __init__(s):
        c=mat('RaisinBox',(.50,.012,.018),.5,Coat_Weight=.2); y=mat('SunY',(.95,.62,.05),.5); w=mat('InkW',(.92,.90,.84),.5); k=mat('BoxIn',(.36,.27,.17),.9); e=s.root=link(bpy.data.objects.new('raisinbox',None)); e.rotation_mode='QUATERNION'; W,D,h=s.W,s.D,s.H_; t=.0012; L=[boxes([((-W/2,-D/2,0),(W/2,-D/2+t,h)),((-W/2,D/2-t,0),(W/2,D/2,h)),((-W/2,-D/2,0),(-W/2+t,D/2,h)),((W/2-t,-D/2,0),(W/2,D/2,h)),((-W/2,-D/2,0),(W/2,D/2,t))],c,'bx'),box((-W/2+t,-D/2+t,.080),(W/2-t,D/2-t,.081),mat('RaisinTop',(.035,.011,.010),.5),'fill')]
        for sy in(-1,1):
            r=0 if sy<0 else 180; q=lathe([(0,0),(.0215,0),(.0215,.0006),(0,.0006)],y,40,'sun'); q.matrix_basis=Matrix.Translation((0,sy*(D/2+.0002),.066))@Matrix.Rotation(pi/2*(1 if sy<0 else -1),4,'X'); L.append(q)
            for i in range(14): a=2*pi*i/14; q=box((-.0016,-.0003,.0235),(.0016,.0003,.0300),y,'ray'); q.matrix_basis=Matrix.Translation((0,sy*(D/2+.0003),.066))@Matrix.Rotation(a,4,'Y'); L.append(q)
            L.append(S.text('RAISINS',(0,sy*(D/2+.0008),.024),.0158,w,(90,0,r),.0002)); L.append(S.text('nobody asked',(0,sy*(D/2+.0008),.0105),.0068,w,(90,0,r),.0002,'Bold'))
        f=box((-W/2,-D/2,0),(W/2,-D/2+t,.030),c,'flap'); f.matrix_basis=Matrix.Translation((0,0,h))@Matrix.Translation((0,-D/2,0))@Matrix.Rotation(.9,4,'X')@Matrix.Translation((0,D/2,0)); L.append(f)
        for o in L: o.parent=e
def menu(lines):
    """the board above the pass; the price keeps up with fashion"""
    p=mat('BoardK',(.012,.016,.016),.6); c=mat('Chrome',(.78,.79,.81),.10,1.); w=mat('MenuW',(.95,.90,.78),.5,emit=.9); r=mat('MenuR',(1.,.22,.06),.5,emit=1.6); y=YK+.10; box((-1.0,YK,1.57),(1.0,YK+.06,2.19),c,'mf',.01); box((-.96,YK+.05,1.61),(.96,YK+.075,2.15),p,'mb')
    a,b,z=lines; S.text(a,(0,y-.02,2.045),.125,w,(90,0,180)); S.text(b,(0,y-.02,1.895),.092 if len(b)<20 else .074,w,(90,0,180),0,'Bold'); S.text(z,(0,y-.02,1.715),.165,r,(90,0,180))
HT=1.50
def kitchen(M,lines=('SHORT STACK','butter & syrup','$6')):
    R=random.Random(4); t=mat('TileK',(.72,.70,.62),.15,Coat_Weight=.6); n=t.node_tree; N,L=n.nodes,n.links; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(pi/2,0,0); b=N.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1.; b.inputs['Brick Width'].default_value=.20; b.inputs['Row Height'].default_value=.10; b.inputs['Mortar Size'].default_value=.004; b.inputs['Color1'].default_value=(.74,.71,.62,1); b.inputs['Color2'].default_value=(.66,.64,.56,1); b.inputs['Mortar'].default_value=(.30,.28,.25,1); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],b.inputs['Vector']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    y=YK; wl=[box((X0,y-.1,0),(-1.3,y,H),t,'wk'),box((1.3,y-.1,0),(X1,y,H),t,'wk'),box((-1.3,y-.1,0),(1.3,y,1.20),t,'wk'),box((-1.3,y-.1,HT),(1.3,y,H),t,'wk')]
    box((-1.34,y-.12,1.16),(1.34,y+.10,1.20),M['steel'],'sill',.004); box((-1.34,y-.02,HT-.02),(1.34,y+.03,HT+.02),M['steel'],'lint',.004); box((-3.6,y-1.7,0),(3.6,y-1.6,3.),mat('KitBack',(.42,.30,.18),.7),'kb'); 
    for x in(-.75,0,.75):  # heat lamps in the pass
        lathe([(.02,.10),(.05,.09),(.085,.02),(.09,0)],M['red'],28,'hl',base.empty('hl',(x,y-.05,HT-.14)),False); prim('sph',V((x,y-.05,HT-.125)),(.07,.07,.05),mat('HeatBulb',(1.,.50,.16),.4,emit=9),bevel=0,seg=16); prim('cyl',V((x,y-.05,HT-.02)),(.010,.010,.06),M['black'],bevel=0)
    for x in(-.42,.36): q=plate(.13); q.location=(x,y-.0,1.20)
    # back counter: coffee, cake stand, mugs, toaster
    box((X0,y,0),(X1,y+.55,.92),M['teal'],'bc'); box((X0,y,.92),(X1,y+.58,.96),M['steel'],'bt',.004)
    for i in range(12): x=X0+.5+i*.93; box((x-.42,y+.545,.12),(x+.42,y+.558,.84),mat('TealD',(.07,.28,.27),.5),'dr',.004); box((x-.10,y+.565,.74),(x+.10,y+.58,.755),M['chrome'],'hd')
    for cx in(-1.95,2.25):
        box((cx-.20,y+.06,.96),(cx+.20,y+.42,1.02),M['black'],'cm',.01); box((cx-.20,y+.06,1.02),(cx+.20,y+.20,1.42),M['steel'],'cm',.01); box((cx-.20,y+.06,1.30),(cx+.20,y+.42,1.46),M['steel'],'cm',.012); gl=mat('CoffeeG',(.05,.018,.008),.03,Coat_Weight=1.); lathe([(0,0),(.070,0),(.082,.03),(.080,.07),(.050,.125),(.052,.14),(0,.14)],gl,28,'pot',base.empty('p',(cx,y+.32,1.02))); prim('box',V((cx+.10,y+.32,1.09)),(.02,.02,.10),mat('PotH',(.75,.18,.02),.4)); prim('box',V((cx-.12,y+.424,1.38)),(.03,.01,.03),mat('LedR',(1.,.08,.03),.4,emit=5))
    put('carrot_cake',(-2.75,y+.30,1.02),30,1.); put('strawberry_chocolate_cake',(1.62,y+.30,1.02),30,1.)
    for cx in(-2.75,1.62): lathe([(.07,0),(.075,.004),(.015,.012),(.013,.05),(.16,.056),(.163,.062),(0,.062)],M['white'],36,'st',base.empty('p',(cx,y+.30,.96)),False)
    for k,(a,b) in enumerate(((-3.6,-1.5),(1.5,3.6))):
        for z in(1.62,1.98):
            box((a,y,z),(b,y+.24,z+.025),M['steel'],'sh',.003); x=a+.09
            while x<b-.06:
                if R.random()<.86: e=base.empty('mug',(x,y+.12,z+.025),R.uniform(-40,40)); mm=[M['white'],M['red'],M['teal'],M['cream']][R.choice((0,0,0,1,2,3))]; lathe([(0,0),(.034,0),(.040,.006),(.041,.09),(.037,.09),(.036,.012),(0,.010)],mm,20,'mg',e,False)
                x+=R.uniform(.10,.14)
    box((X0,y-.0,2.80),(X1,y+.05,2.86),M['chrome'],'tr'); menu(lines); 
    for x in(-4.3,4.3): S.text('PIE',(x*.62,y+.02,2.35),.36,mat('NeonR',(1.,.10,.16),.4,emit=8),(90,0,180),.004)
    return wl
def front(M,open_=False,street=True):
    """booths, windows, the door"""
    w=[box((X0,YW,0),(X1,YW+.1,.80),M['teal'],'wf'),box((X0,YW,2.45),(X1,YW+.1,H),M['teal'],'wf')]; f=M['chrome']; box((X0,YW-.02,.78),(X1,YW+.12,.83),f,'sill',.004); box((X0,YW-.02,2.43),(X1,YW+.12,2.48),f,'sill',.004)
    for x in(X0,-4.5,-3.5,-1.75,0,1.75,3.5,X1-.05): box((x-.03,YW-.01,.80),(x+.03,YW+.09,2.45),f,'mu',.004)
    box((-4.48,YW-.015,.0),(-3.52,YW+.02,.80),M['red'],'door'); box((-4.35,YW-.06,1.02),(-3.65,YW-.035,1.06),f,'bar',.01)
    # seen from inside, so the writing on the glass is back to front
    n=mat('NeonR',(1.,.10,.16),.4,emit=9); b=mat('NeonB',(.10,.85,.85),.4,emit=6)
    for t,x,z,s,m in(('EAT',.88,2.02,.42,n),('OPEN 24 HOURS',.88,1.68,.105,b)): S.text(t,(x,YW-.03,z),s,m,(90,0,0),.006)
    for i,x in enumerate((-2.62,-.88,.88,2.62,4.5)):
        box((x-.42,YW-1.15,.70),(x+.42,YW-.06,.735),M['cream'],'tb',.006); box((x-.425,YW-1.155,.705),(x+.425,YW-.055,.728),f,'tb2',.004); prim('cyl',V((x,YW-.6,.35)),(.07,.07,.70),f,bevel=0)
        for s in(-1,1):
            if x>4.4 and s>0: continue
            bx=x+s*.80; box((bx-.20 if s<0 else bx-.02,YW-1.15,.10),(bx+.02 if s<0 else bx+.20,YW-.05,.46),M['black'],'bb'); box((min(bx-s*.18,bx+s*.04),YW-1.17,.40),(max(bx-s*.18,bx+s*.04),YW-.05,.50),M['red'],'bs',.03); box((min(bx+s*.03,bx+s*.12),YW-1.17,.45),(max(bx+s*.03,bx+s*.12),YW-.05,1.16),M['red'],'bk',.03); box((min(bx+s*.02,bx+s*.13),YW-1.18,1.16),(max(bx+s*.02,bx+s*.13),YW-.05,1.185),f,'bc',.004)
        dispenser((x-.22,YW-.28,.735),20); e=bottle((x-.07,YW-.22,.735),(.55,.015,.01),'kt'); bottle((x+.02,YW-.26,.735),(.90,.52,.02),'ms')
    for x in(-2.62,-.88,.88,2.62): prim('cyl',V((x,YW-.62,2.55)),(.012,.012,.9),M['black'],bevel=0); lathe([(.03,.16),(.06,.15),(.15,.05),(.17,0),(.165,0)],M['red'],32,'pl',base.empty('pl',(x,YW-.62,1.98)),False); prim('sph',V((x,YW-.62,2.02)),(.10,.10,.08),mat('PenB',(1.,.72,.40),.4,emit=7),bevel=0,seg=16)
    return w
def stools(M):
    for x in(-2.7,-1.8,-.9,0,.9,1.8,2.7): prim('cyl',V((x,.86,.36)),(.06,.06,.72),M['chrome'],bevel=0); prim('cyl',V((x,.86,.02)),(.36,.36,.04),M['chrome'],bevel=.01,seg=32); prim('cyl',V((x,.86,.70)),(.38,.38,.07),M['chrome'],bevel=.01,seg=36); prim('cyl',V((x,.86,.755)),(.37,.37,.07),M['red'],bevel=.03,seg=36)
def counter(M):
    o=[box((X0+.6,-.36,Z0-.045),(X1-.6,.40,Z0),M['top'],'counter',.008),box((X0+.59,.385,Z0-.05),(X1-.59,.412,Z0-.004),M['chrome'],'edge',.006),box((X0+.59,-.372,Z0-.05),(X1-.59,-.345,Z0-.004),M['chrome'],'edge',.006),box((X0+.7,-.30,0),(X1-.7,.26,Z0-.045),M['red'],'cb')]
    for z in(.35,.55,.75): box((X0+.69,.255,z),(X1-.69,.268,z+.02),M['chrome'],'tr')
def condiments(M,home=(.36,.05),box_=False,catch=False):
    """a little town of things to hide behind"""
    x,y=home; dispenser((x,y,Z0),180+8); bottle((x+.13,y+.07,Z0),(.55,.015,.01),'ketchup'); bottle((x+.17,y-.03,Z0),(.90,.52,.02),'mustard'); shaker((x+.10,y-.07,Z0),(.85,.85,.83),M['chrome']); shaker((x+.055+.10,y-.115,Z0),(.05,.045,.045),M['chrome'])
def world():
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links; j=bpy.data.images.load(DL+'wide_street_01.hdr'); e=N.new('ShaderNodeTexEnvironment'); e.image=j; mp=N.new('ShaderNodeMapping'); c=N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2]=math.radians(WR); L.new(c.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); b=N['Background']; L.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.1; k=N.new('ShaderNodeBackground'); k.inputs[0].default_value=(1.,.90,.78,1); k.inputs[1].default_value=.34; lp=N.new('ShaderNodeLightPath'); m=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Diffuse Ray'],m.inputs[0]); L.new(b.outputs[0],m.inputs[1]); L.new(k.outputs[0],m.inputs[2]); L.new(m.outputs[0],N['World Output'].inputs[0]); w.cycles.sampling_method='NONE'
WR=0
def build(view,lines=None,cond=True):
    """view: 'K' towards the kitchen, 'W' towards the windows"""
    M=pal(); walls=[floor()]; counter(M)
    if view=='K': walls+=kitchen(M,*([lines] if lines else []))
    else: walls+=front(M); stools(M)
    walls+=[box((X0-.1,YK,0),(X0,YW,H),M['cream'],'ws'),box((X1,YK,0),(X1+.1,YW,H),M['cream'],'ws'),box((X0,YK,H),(X1,YW,H+.05),mat('CeilD',(.66,.62,.54),.9),'ceil')]
    for o in walls: o.visible_diffuse=False; o.visible_shadow=False
    walls[0].visible_diffuse=True
    if cond: condiments(M)
    world(); A=G.area
    if view=='K': A((-1.6,2.6,2.7),(0,0,1.1),1.6,95,(1.,.95,.88)); A((2.2,1.2,2.6),(.2,-.6,1.1),1.2,38,(1.,.84,.64)); A((0,-1.0,2.8),(0,-2.1,1.4),1.8,40,(1.,.82,.60)); A((-2.6,-1.2,2.5),(0,0,1.1),.8,34,(.70,.88,1.))
    else: A((.8,3.9,2.7),(0,0,1.2),2.2,120,(1.,.95,.86)); A((-1.8,-1.4,2.6),(.0,.8,1.3),1.4,64,(1.,.86,.68)); A((2.0,-1.0,2.4),(0,.7,1.3),1.2,34,(.85,.93,1.)); A((0,2.4,2.9),(0,3.8,.8),2.4,60,(1.,.92,.80))
    return M
