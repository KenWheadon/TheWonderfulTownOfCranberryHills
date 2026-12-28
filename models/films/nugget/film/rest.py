"""HAPPY CLUCK. Counter along X, its top at Z0, front edge at y=0, staff at y>.9, kitchen wall at y=3.2; lobby y<0, glass front at y=YF with the door; car park beyond. Customers' side is -Y."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
from base import box, boxes, lathe, mesh, tube, put, texmat, empty, DL
import base, setpieces as S, gear as G
V=Vector; pi=math.pi; Z0=.95; X0,X1,YK,YF,H=-4.2,4.2,3.2,-5.2,2.9; DX0,DX1=-2.05,-1.15     # the door opening
YEL,BLU,ORA=(.86,.47,.02),(.018,.115,.175),(.80,.16,.015)
def tiles(name,a,b,g,sz,rough=.22,rot=(0,0,0),w=None,off=0.,mort=.02):
    m=mat(name,a,rough,Coat_Weight=.3); t=m.node_tree; N,L=t.nodes,t.links; q=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=rot; k=N.new('ShaderNodeTexBrick'); k.offset=off; k.inputs['Scale'].default_value=1.; k.inputs['Brick Width'].default_value=w or sz; k.inputs['Row Height'].default_value=sz; k.inputs['Mortar Size'].default_value=sz*mort; k.inputs['Mortar Smooth'].default_value=.3; k.inputs['Color1'].default_value=(*a,1); k.inputs['Color2'].default_value=(*b,1); k.inputs['Mortar'].default_value=(*g,1); L.new(q.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],k.inputs['Vector'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=6; L.new(q.outputs['Position'],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.80; r.inputs[4].default_value=1.12; L.new(n.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(k.outputs[0],x.inputs[6]); L.new(r.outputs[0],x.inputs[7]); p=N['Principled BSDF']; L.new(x.outputs[2],p.inputs['Base Color']); r2=N.new('ShaderNodeMapRange'); r2.inputs[3].default_value=rough*.6; r2.inputs[4].default_value=rough*1.7; L.new(n.outputs[0],r2.inputs[0]); L.new(r2.outputs[0],p.inputs['Roughness']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.5; u.inputs['Distance'].default_value=.002; u.invert=True; L.new(k.outputs['Fac'],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
def pal():
    st=mat('Steel',(.56,.57,.59),.24,1.); t=st.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2,160,160); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.22; r.inputs[4].default_value=.33; L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Roughness'])
    return dict(steel2=mat('Steel2',(.50,.51,.53),.33,1.),steel=st,yel=mat('Yel',YEL,.35,Coat_Weight=.3),blu=mat('Blu',BLU,.35,Coat_Weight=.3),ora=mat('Ora',ORA,.35,Coat_Weight=.3),white=mat('Whi',(.80,.79,.76),.35),black=mat('Bla',(.014,.014,.016),.4),card=mat('Card',(.80,.77,.70),.7),wood=mat('WoodR',(.30,.14,.05),.4),oil=mat('Oil',(.45,.20,.02),.05,Coat_Weight=1.))
def logo(at,size,rot,M,lit=0,two=True):
    a=mat('LogoW%d'%lit,(1.,.92,.75),.4,emit=lit); b=mat('LogoY%d'%lit,(1.,.55,.03),.4,emit=lit*.8); R=Matrix.Rotation(math.radians(rot[2]),3,'Z')
    if two: S.text('HAPPY',V(at)+V((0,0,size*.95)),size,a,rot,size*.03); S.text('CLUCK',at,size,b,rot,size*.03)
    else: S.text('HAPPY CLUCK',at,size,a,rot,size*.03)
def carton(M,at=(0,0,0),turn=0):
    """an open six-piece box: x wide, y deep, lid up at the back"""
    e=empty('carton',at,turn); w,d,h,t=.108,.066,.036,.0012; o=mat('BoxOut',(.88,.50,.03),.45,Coat_Weight=.25); i=mat('BoxIn',(.20,.40,.42),.7); s=1.10
    def panel(a,b,c,d_,n):     # a sheet with an outside and an inside
        for q,m in((0,o),(1,i)): off=V(n)*(t*(1-q)); p=mesh('pan',[V(x)+off for x in(a,b,c,d_)],[(0,1,2,3)],m,False,e)
    A=[(-w,-d,0),(w,-d,0),(w,d,0),(-w,d,0)]; B=[(x*s,y*s,h) for x,y,_ in A]
    mesh('bot',[(x,y,.0008) for x,y,_ in A],[(0,1,2,3)],i,False,e)
    for k,n in enumerate(((0,-1,0),(1,0,0),(0,1,0),(-1,0,0))): j=(k+1)%4; panel(A[k],A[j],B[j],B[k],n)
    r=tube([(*p[:2],h) for p in B+B[:1]],.0010,i,6,'rim',e)
    L=[V((-w*s,d*s,h)),V((w*s,d*s,h)),V((w*s*.97,d*s+.034,h+.112)),V((-w*s*.97,d*s+.034,h+.112))]; panel(*L,(0,1,.3)); 
    for sx in(-1,1): panel((sx*w*s,d*s,h),(sx*w*s*.97,d*s+.034,h+.112),(sx*w*s*.95,d*s+.008,h+.100),(sx*w*s*.99,d*s-.010,h+.006),(sx,0,0))
    ink=mat('BoxInk',(.02,.10,.16),.5); S_=[S.text('HAPPY CLUCK',(0,-d*1.055-.0022,h*.44),.0185,mat('BoxInkW',(.95,.92,.84),.5),(97,0,0)),S.text('SIX-PIECE',(0,-d*1.03-.0022,h*.13),.0088,ink,(97,0,0))]
    for q in S_: q.parent=e
    return e
def tub(at,col=(.80,.47,.025),label=False):
    e=empty('tub',at)
    if label:
        for w,z in(('HONEY',.0125),('MUSTARD',.0065)): q=S.text(w,(0,-.0205-.30*z-.0006,z),.0052,mat('TubInk',(.95,.62,.05),.5,emit=.5),(107,0,0)); q.parent=e
    m=mat('TubP',(.86,.84,.78),.3); lathe([(0,.0),(.019,.0),(.025,.020),(.0275,.0205),(.0275,.0215),(.0245,.0212),(.0225,.017),(0,.017)],m,36,'tub',e,False); lathe([(0,.0176),(.012,.0178),(.0225,.0172)],mat('Mustard%.2f'%col[1],col,.18 if not label else .6,Coat_Weight=.6 if not label else .1),36,'dip',e,False); return e
def cups(at,n,M,c='yel'):
    for i in range(n): lathe([(.030,0),(.042,.115),(.0445,.117),(.0435,.119),(.040,.117),(.029,.003),(0,.003)],M[c],28,'cup',empty('c',V(at)+V((0,0,i*.018))),False)
def counter(M,box_=True,clear=False,lamps=(-.5,0,.5)):
    """the steel pass with lamps over it"""
    boxes([((X0+.6,.04,0),(X1,.66,Z0-.04))],M['blu'],'cb'); boxes([((X0+.6,0,Z0-.045),(X1,.70,Z0))],M['steel'],'ct',.006)
    for i in range(8): x=X0+1.05+i*.98; box((x-.44,.03,.14),(x+.44,.042,.80),M['yel'] if i%2 else M['white'],'pn',.006)
    box((X0+.6,.02,0),(X1,.05,.10),M['black'],'kick')
    # gantry with heat lamps
    for x in(-.75,.75): box((x-.018,.46,Z0),(x+.018,.50,Z0+.66),M['steel2'],'po',.004)
    box((-.95,.34,Z0+.62),(.95,.62,Z0+.665),M['steel2'],'ga',.006); hb=mat('HeatBulb',(1.,.46,.13),.4,emit=14)
    for x in(-.5,0,.5):
        G.area((x,.34,Z0+.42),(x,.30,Z0),.09,1.5,(1.,.62,.28))
        if x not in lamps: continue
        prim('cyl',V((x,.36,Z0+.58)),(.012,.012,.10),M['black'],bevel=0); lathe([(.018,.10),(.035,.095),(.075,.035),(.082,.0),(.078,.0),(.070,.034),(.030,.085)],M['ora'],36,'lamp',empty('hl',(x,.36,Z0+.44)),False); prim('sph',V((x,.36,Z0+.475)),(.075,.075,.07),hb,bevel=0,seg=20)
    if clear: return
    # till, straws, napkins, trays, a bell
    box((1.75,.20,Z0),(2.05,.46,Z0+.05),M['black'],'till',.01); o=box((-.19,-.012,-.13),(.19,.012,.13),M['black'],'scr',.008); o.location=(1.9,.34,Z0+.24); o.rotation_euler=(.3,0,.0); 
    cups((-1.05,.46,Z0),7,M); cups((-1.17,.40,Z0),5,M,'ora'); cups((-1.10,.55,Z0),9,M)
    for i in range(6): box((-1.95,.10,Z0+i*.012),(-1.50,.44,Z0+.009+i*.012),M['ora'],'tray',.004)
    e=empty('bell',(.42,.12,Z0)); lathe([(.036,0),(.038,.006),(.030,.007),(.029,.020),(.016,.034),(.005,.037),(.005,.044),(0,.045)],mat('Brass',(.85,.60,.20),.15,1.),32,'bell',e,False)
def kitchen(M):
    w=tiles('TileW',(.62,.72,.72),(.56,.67,.68),(.30,.33,.33),.10,.16,(pi/2,0,0),.20,.5); boxes([((X0,YK,0),(X1,YK+.1,H))],w,'kw')
    # fryers under a hood
    for i,x in enumerate((-.95,-.30,.35)):
        boxes([((x-.31,YK-.82,0),(x+.31,YK-.02,.90)),((x-.31,YK-.20,.90),(x+.31,YK-.02,1.18))],M['steel'],'fr',.008); box((x-.25,YK-.74,.885),(x+.25,YK-.26,.905),M['oil'],'oil'); box((x-.10,YK-.835,.60),(x+.10,YK-.822,.72),M['black'],'pn'); prim('box',V((x+.06,YK-.838,.67)),(.03,.006,.014),mat('LedG',(.1,1.,.25),.4,emit=6)); prim('cyl',V((x-.05,YK-.84,.66)),(.04,.04,.02),M['steel'],(pi/2,0,0))
        for k in(-1,1):   # baskets: wire
            P=[]; bx=x+k*.115; 
            for u in np.linspace(-.10,.10,8): P.append(([(bx+u,YK-.70,1.03),(bx+u,YK-.68,.92),(bx+u,YK-.32,.92),(bx+u,YK-.30,1.03)],False))
            for z in(.95,.99,1.03): P.append(([(bx-.10,YK-.70,z),(bx+.10,YK-.70,z),(bx+.10,YK-.30,z),(bx-.10,YK-.30,z)],True))
            P.append(([(bx,YK-.70,1.03),(bx,YK-.95,1.10)],False)); link(bpy.data.objects.new('bask',S.curves(P,.0022,M['steel'],'bask',1))); prim('cyl',V((bx,YK-.97,1.105)),(.024,.024,.13),M['ora'],(pi/2+.28,0,0),.004)
    boxes([((-1.5,YK-.95,1.98),(.95,YK,2.30)),((-1.0,YK-.6,2.30),(.4,YK,H))],M['steel'],'hood',.01); box((-1.3,YK-.8,1.972),(.75,YK-.2,1.985),mat('HoodL',(1.,.90,.70),.4,emit=5),'hl')
    # drinks machine
    x=-2.5; boxes([((x-.55,YK-.75,0),(x+.55,YK-.02,.92))],M['blu'],'db'); boxes([((x-.50,YK-.62,.92),(x+.50,YK-.05,.99)),((x-.50,YK-.30,.99),(x+.50,YK-.05,1.65)),((x-.50,YK-.62,1.42),(x+.50,YK-.05,1.72))],M['steel'],'dm',.01); box((x-.47,YK-.632,1.46),(x+.47,YK-.615,1.69),mat('DrinkP',(.95,.42,.05),.4,emit=1.6),'dp')
    for i in range(6): cx=x-.38+i*.152; box((cx-.05,YK-.64,1.50),(cx+.05,YK-.63,1.60),mat('Dk%d'%i,((.6,.02,.02),(.05,.35,.08),(.8,.35,.02),(.25,.06,.02),(.02,.2,.6),(.7,.7,.1))[i],.3,emit=1.2),'br',.003); prim('cyl',V((cx,YK-.56,1.39)),(.028,.028,.07),M['black']); 
    # shelves with boxes and cups on the right
    x=2.35; boxes([((x-1.1,YK-.65,.0),(x+1.4,YK-.02,.90))],M['steel'],'sb',.006)
    r=random.Random(7)
    for z in(1.38,1.78):
        box((x-1.1,YK-.38,z),(x+1.4,YK-.02,z+.025),M['steel'],'sh',.003); q=x-1.0
        while q<x+1.25:
            k=r.random()
            if k<.6: h=r.choice((2,3,4)); [box((q,YK-.30,z+.026+i*.052),(q+.17,YK-.10,z+.074+i*.052),[M['yel'],M['white'],M['ora']][r.randrange(3)],'bx',.003) for i in range(h)]; q+=.20
            else: cups((q+.05,YK-.20,z+.026),r.choice((4,6,8)),M,r.choice(('yel','ora','white'))); q+=.13
    for i in range(3): cups((x-.7+i*.13,YK-.35,.90),10+i*3,M,('ora','yel','white')[i])
    # order screens
    for sx,s_ in((-1.62,('#45','6 PC','FRIES')),(1.30,('#47','SIX-PIECE','DIP: H. MUSTARD'))):
        box((sx-.25,YK-1.30,1.98),(sx+.25,YK-1.26,2.30),M['black'],'sc',.008); box((sx-.23,YK-1.303,2.0),(sx+.23,YK-1.301,2.28),mat('ScrB',(.02,.07,.12),.3,emit=1.),'sf'); prim('cyl',V((sx,YK-1.28,2.6)),(.03,.03,.62),M['black'],bevel=0)
        for i,q in enumerate(s_): S.text(q,(sx,YK-1.306,2.20-.075*i),(.085,.052,.040)[i],mat('ScrT%d'%(i==0),(1.,.62,.10) if i==0 else (.85,.95,1.),.4,emit=3),(90,0,0))
def menus(M):
    """lit boards over the counter"""
    for i,(a,L) in enumerate((('NUGGETS',('SIX-PIECE   4.99','TWENTY   11.99','REGRET   FREE')),('COMBOS',('NUG + FRY   7.49','BIG CLUCK   8.99','FAMILY   24.99')),('DIPS',('HONEY MUSTARD','BBQ','THE OTHER ONE')))):
        x=-1.75+i*1.75; box((x-.80,1.02,2.20),(x+.80,1.10,2.78),M['black'],'mb',.01); box((x-.77,1.012,2.23),(x+.77,1.018,2.75),mat('MenuB',(.010,.075,.115),.4,emit=.7),'mf'); S.text(a,(x,1.008,2.61),.115,mat('MenuY',(1.,.55,.05),.4,emit=2.6),(90,0,0))
        for k,q in enumerate(L): S.text(q,(x,1.008,2.49-.095*k),.066,mat('MenuW',(1.,.95,.85),.4,emit=1.9),(90,0,0),0,'Bold')
def floor(): 
    t=tiles('FloorT',(.50,.47,.40),(.45,.42,.36),(.16,.15,.13),.30,.16); box((X0,YF,-.05),(X1,YK,0),t,'floor')
def lobby(M,ceil=True):
    pl=mat('WallP',(.62,.56,.44),.7); w=tiles('TileY',(.80,.46,.05),(.74,.41,.04),(.45,.36,.2),.10,.2,(pi/2,0,pi/2),.20,.5)
    for x,s in((X0,-1),(X1,1)): boxes([((x,YF,1.1),(x+s*.1,YK,H))],pl,'sw'); boxes([((x,YF,0),(x+s*.1,YK,1.1))],w,'sw2')
    if ceil:
        box((X0,YF,H),(X1,YK,H+.05),mat('Ceil',(.70,.69,.66),.9),'ceil'); e=mat('Panel',(1.,.93,.82),.4,emit=5)
        for x in(-2.6,0,2.6):
            for y in(-3.7,-1.3,1.9): box((x-.55,y-.28,H-.012),(x+.55,y+.28,H-.004),e,'pan')
    # glass front
    fr=mat('Alu',(.05,.055,.06),.35,.8); g=mat('Glass',(1,1,1),0.); t=g.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeBsdfTransparent'); b=N.new('ShaderNodeBsdfGlossy'); b.inputs['Roughness'].default_value=.02; x=N.new('ShaderNodeMixShader'); f=N.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.35; L.new(f.outputs[0],x.inputs[0]); L.new(a.outputs[0],x.inputs[1]); L.new(b.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    B=[((X0,YF-.05,2.45),(X1,YF+.05,2.55)),((X0,YF-.05,0),(DX0-.06,YF+.05,.12)),((DX1+.06,YF-.05,0),(X1,YF+.05,.12)),((DX0-.06,YF-.05,2.10),(DX1+.06,YF+.05,2.17))]
    for x in(X0,DX0-.06,DX1,.35,1.85,X1-.06): B.append(((x,YF-.05,0),(x+.06,YF+.05,2.5)))
    boxes(B,fr,'fr',.004); boxes([((X0,YF-.05,2.55),(X1,YF+.05,H))],M['blu'],'fas')
    for a_,b_ in((X0,DX0-.06),(DX1+.06,X1)): mesh('gl',[(a_,YF,.12),(b_,YF,.12),(b_,YF,2.45),(a_,YF,2.45)],[(0,1,2,3)],g,False)
    return fr,g
def door(M,fr,g):
    """hinged at DX0 (camera right when you look at the street), opens outwards. Rotate .rotation_euler.z"""
    e=empty('door',(DX0,YF,0)); w=DX1-DX0; boxes([((0,-.022,.008),(.075,.022,2.09)),((w-.075,-.022,.008),(w,.022,2.09)),((0,-.022,.008),(w,.022,.045)),((0,-.022,2.0),(w,.022,2.09))],fr,'dr',.004,e); mesh('dg',[(.075,0,.045),(w-.075,0,.045),(w-.075,0,2.0),(.075,0,2.0)],[(0,1,2,3)],g,False,e)
    box((w-.20,.03,.98),(w-.10,.06,1.02),M['steel'],'hd',.006,e); box((.10,.045,.99),(w-.10,.065,1.02),M['steel'],'bar',.006,e); t=S.text('PLEASE COME BACK',(w/2,.004,1.42),.062,mat('DoorT',(.95,.93,.88),.5,emit=.4),(90,0,180)); t.parent=e; return e
def tables(M,only=None):
    for i,(x,y) in enumerate(((2.5,-2.2),(2.6,-3.9),(-3.2,-2.3),(1.0,-4.35))):
        if only is not None and i not in only: continue
        prim('cyl',V((x,y,.74)),(.80,.80,.03),M['white'],bevel=.006,seg=48); prim('cyl',V((x,y,.37)),(.07,.07,.72),M['steel']); prim('cyl',V((x,y,.012)),(.44,.44,.024),M['black'],bevel=.006,seg=36)
        for a in(.5,2.6,4.6): p=V((x+.66*math.cos(a),y+.66*math.sin(a),0)); prim('cyl',p+V((0,0,.46)),(.34,.34,.05),M['ora'],bevel=.012,seg=36); prim('cyl',p+V((0,0,.22)),(.05,.05,.44),M['steel']); prim('cyl',p+V((0,0,.012)),(.32,.32,.024),M['black'],bevel=.006,seg=36)
def sky(strength=.9,rot=0,sun=None,grade=((2.1,.92,.38),(.95,.74,.80))): base.stage((768,432),8,'suburban_parking_area',strength,sun,rot,30,grade)
def lot(M,facade=True,cars=True,lines=True):
    a=texmat('Asph','asphalt_02',1.1,(1.05,.98,.95),1.2,.82); box((-60,-60,-.12),(60,YF-1.5,-.02),a,'lot'); k=mat('Kerb',(.42,.40,.37),.85); box((-45,YF-1.62,-.12),(45,YF-1.5,.0),k,'kerb',.01); box((-60,YF+.05,-.13),(60,70,-.03),a,'lotb'); box((-45,YF-1.5,-.12),(45,YF-.05,.0),texmat('Pave','concrete_tiles_02',1.6,(1.,.95,.9),1.,.8),'pave')
    if lines:
        w=mat('Paint',(.72,.69,.60),.7); 
        for i in range(-7,8): box((i*2.6-.05+1.3,-12.0,-.0195),(i*2.6+.05+1.3,YF-2.2,-.0178),w,'ln')
        for i in range(-7,8): box((i*2.6-.05+1.3,-24.0,-.0195),(i*2.6+.05+1.3,-18.5,-.0178),w,'ln')
    if cars:
        for x,y,t in((5.2,-9.4,2),(-7.8,-9.5,181),(7.8,-21.2,1),(-5.2,-21.3,180),(-2.6,-21.1,2)): put('covered_car',(x,y,-.02),t,1.)
        for x,y in((-9.2,-15.2),(9.2,-15.2)): put('street_lamp_01',(x,y,-.02),0,1.)
        put('metal_trash_can',(2.9,YF-.7,0),20,1.)
    if facade:
        b=mat('FacW',(.62,.58,.50),.8); boxes([((X0-.3,YF-.02,H),(X1+.3,YK+.1,H+1.1)),((X0-.3,YF-.0,0),(X0-.11,YK+.1,H)),((X1+.11,YF-.0,0),(X1+.3,YK+.1,H))],b,'fac'); box((X0-.35,YF-.35,H-.12),(X1+.35,YF+.1,H+.16),M['yel'],'aw',.02); box((-1.9,YF-.16,H+.28),(1.9,YF-.02,H+1.30),M['blu'],'sg',.02); S.text('HAPPY CLUCK',(0,YF-.19,H+.62),.46,mat('SignW',(1.,.86,.55),.4,emit=5),(90,0,0),.02)
def lights(k=1.):
    for x in(-2.4,0,2.4): G.area((x,-1.6,H-.05),(x,-1.2,0),1.2,34*k,(1.,.92,.80)); G.area((x,1.9,H-.05),(x,2.0,0),1.0,26*k,(.95,.97,1.))
