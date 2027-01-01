"""place.py : LIVING RECORDS, inside and from the street. x runs along the counter (y=0), Vice Principal Void stands behind it (+y), the back wall is at y=BK, the shop window and the door are at y=FR.
build(view): B towards the back wall, F towards the street, A both, E from the street, N nowhere (a back room with one lamp)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import room as RM, noon as NN, setpieces as SP, gear as G, void as VD, noise as NO, cyclops as CY, acting as AC, records as RC
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from acting import ev
V=Vector; pi=math.pi; FILL=26; AO=.55; EXPOSURE=.10
BK=2.05; FR=-4.0; XL,XR=-3.3,3.3; HT=3.25; TOP=1.0; GRAM=(.80,.02,TOP); DISC=V((.80,.02,TOP+.128))
MAKE=dict(n=NN.man,c=NO.chips,h=NO.loudshirt,y=CY.cyclops); KIND=dict(n='noon',y='cyclops'); EYES=('eyes','neye','niris','cyceye')
COLS=[(.62,.05,.10),(.88,.40,.03),(.04,.32,.36),(.20,.07,.36),(.80,.62,.10),(.06,.16,.40),(.70,.20,.32),(.10,.28,.12)]
TITLES=['YOU HAD|TO BE THERE','ONE HIT.|ONCE.','GREATEST|MISS','LA LA|LAST','GOING,|GOING','THE ONE|ABOUT RAIN','FINAL|ALBUM 4','UNFORGOTTEN|(FORGOTTEN)']
def sign(at,lines,w,h,bg,ink,rot=0,emit=0.,parent=None):
    """lines: (text, height above the middle, size)"""
    e=empty('sg',at,rot); e.parent=parent; b=mat('SgB',bg,.5); i=mat('SgI',ink,.5,emit=emit); box((-w/2-.02,-.008,-h/2-.02),(w/2+.02,.012,h/2+.02),i,'sb',.003,e); box((-w/2,-.014,-h/2),(w/2,.0,h/2),b,'sb',.002,e)
    for s,z,sz in lines: q=SP.text(s,(0,-.0165,z),sz,i); q.parent=e
    return e
def floor():
    a=mat('FlA',(.34,.20,.12),.35); b=mat('FlB',(.10,.045,.05),.35); n=.5; it=[((XL+i*n,FR+j*n,-.02),(XL+(i+1)*n,FR+(j+1)*n,0),(i+j)%2) for i in range(14) for j in range(13)]; boxes(it,[a,b],'fl')
def counter():
    w=mat('CtW',(.36,.12,.045),.35,Coat_Weight=.5); t=mat('CtT',(.10,.28,.27),.25,Coat_Weight=.5); c=mat('CtB',(.80,.55,.20),.25,1.); box((-1.75,-.24,0),(1.75,.24,TOP-.05),w,'ct',.01); box((-1.82,-.31,TOP-.05),(1.82,.30,TOP),t,'ct',.015)
    for i in range(7): x=-1.5+i*.5; box((x-.20,-.250,.18),(x+.20,-.238,.80),mat('CtP',(.55,.20,.07),.4),'cp',.006)
    box((-1.82,-.318,TOP-.045),(1.82,-.306,TOP-.008),c,'cb',0)
def jars(x0,x1,zs,y=BK-.16,seed=1,step=.165,gap=None):
    r=random.Random(seed); wd=mat('ShW',(.34,.13,.05),.45); k=0
    for z in zs:
        box((x0-.06,y-.11,z-.03),(x1+.06,BK,z),wd,'sh',.004); x=x0+.07
        while x<x1-.02:
            k+=1
            if gap is None or abs(x-gap[0])>.09 or abs(z-gap[1])>.1: RC.jar((x,y+r.uniform(-.02,.02),z),k,turn=r.uniform(-12,12),label='HEARD' if k%3 else 'GONE')
            x+=step
def sleeves(x0,x1,zs,y=BK-.05,seed=2,s=1.,step=.46,skip=None):
    r=random.Random(seed); k=seed; wd=mat('ShW2',(.34,.13,.05),.45)
    for z in zs:
        box((x0,BK-.14,z-.025),(x1,BK,z),wd,'sh',.004); n=int((x1-x0)/step)
        for i in range(n):
            k+=1
            if z==skip: continue
            RC.sleeve((x0+step*(i+.5),y-.06,z),COLS[k%8],TITLES[k%8],(-7,0,0),s=s,art=1+k%4)
def crate(at,turn=0,n=14,seed=3,label=None,pop=True):
    """a bin of records to go through. Customers stand at -y of it"""
    e=empty('crate',at,turn); w=mat('CrW',(.42,.20,.08),.5); r=random.Random(seed)
    for a,b in(((-.44,-.34,.55),(.44,-.31,.86)),((-.44,.31,.55),(.44,.34,1.0)),((-.44,-.34,.55),(-.41,.34,.90)),((.41,-.34,.55),(.44,.34,.90)),((-.42,-.33,.53),(.42,.33,.57))): box(a,b,w,'cr',.006,e)
    for x in(-.40,.40):
        for y in(-.30,.30): box((x-.025,y-.025,0),(x+.025,y+.025,.56),w,'cl',0,e)
    for j in(-1,1):
        for i in range(n): q=RC.sleeve((j*.205,-.25+i*.50/n,.60),COLS[r.randrange(8)],None,(-10-r.uniform(0,8),0,r.uniform(-2,2)),e,1.0,1+r.randrange(4) if i==0 else 0)
    if label: box((-.24,-.348,.66),(.24,-.338,.80),mat('CrL',(.92,.88,.74),.6),'cl',0,e); q=SP.text(label,(0,-.352,.73),.075,mat('CrI',(.05,.03,.05),.5)); q.parent=e
    return e
def back(neon=True,gap=None,plain=False,skip=None):
    m=mat('WallB',(.80,.44,.11),.85); d=mat('WallD',(.16,.055,.10),.6); s=mat('Stripe',(.93,.80,.52),.8); w=[box((XL,BK,0),(XR,BK+.1,HT),m,'wb'),box((XL,BK-.02,0),(XR,BK,1.05),d,'wd'),box((XL,BK-.03,1.05),(XR,BK,1.10),s,'wd')]
    if not plain: jars(-3.1,-1.15,(1.25,1.60,1.95,2.30),seed=3,gap=gap); sleeves(1.10,3.0,(1.25,1.78,2.31),s=1.12,step=.47,skip=skip)
    if neon:
        n=mat('NeonP',(1.,.10,.32),.4,emit=6.5); t=mat('NeonT',(.10,.95,.85),.4,emit=5.); box((-1.30,BK-.05,2.50),(1.0,BK-.02,3.08),mat('NeB',(.045,.015,.05),.5),'nb',.01); SP.text('LIVING RECORDS',(-.15,BK-.075,2.86),.235,n,(90,0,0),.008); SP.text('HEAR IT ONCE',(-.15,BK-.07,2.61),.125,t,(90,0,0),.006); l=bpy.data.lights.new('nl','AREA'); l.energy=26; l.size=1.6; l.color=(1.,.25,.5); o=link(bpy.data.objects.new('nl',l)); o.location=(-.15,BK-.25,2.8); o.rotation_euler=(math.radians(50),0,0); o.visible_camera=False
    return w
def sides():
    m=mat('WallS',(.05,.27,.28),.85); d=mat('WallD2',(.16,.055,.10),.6); o=[]
    for x,a in((XL,-.1),(XR,.1)): o+=[box((min(x,x+a),FR,0),(max(x,x+a),BK,HT),m,'ws'),box((min(x,x-a*.2),FR,0),(max(x,x-a*.2),BK,1.05),d,'wd')]
    o.append(box((XL-.1,FR-.1,HT),(XR+.1,BK+.1,HT+.05),mat('Ceil',(.30,.16,.14),.9),'ceil'))
    r=random.Random(4)          # posters
    for sx in(-1,1):
        for i in range(4): e=RC.sleeve((sx*(XR-.03),-3.1+i*1.15,1.35),COLS[(i*3+sx)%8],TITLES[(i*2+1+sx)%8],(0,0,90 if sx<0 else -90),s=1.9,art=1+i%4)
    return o
def front(out=False,banner=True,door=0.):
    """the wall to the street: a window from x=-2.9 to .7, and the door"""
    wn=mat('Front',(.07,.30,.31) if not out else (.50,.10,.14),.7); fr=mat('Frame',(.70,.48,.18),.3,.8); y0,y1=FR-.10,FR; o=[box(a,b,wn,'fw') for a,b in(((XL-.1,y0,0),(.72,y1,.62)),((XL-.1,y0,2.42),(XR+.1,y1,HT+(.9 if out else 0))),((XL-.1,y0,.6),(-2.95,y1,2.45)),((.68,y0,0),(1.02,y1,2.45)),((1.98,y0,0),(XR+.1,y1,2.45)))]
    for a,b in(((-2.97,y0-.02,.60),(.70,y1+.02,.66)),((-2.97,y0-.02,2.38),(.70,y1+.02,2.44)),((-2.99,y0-.02,.60),(-2.93,y1+.02,2.44)),((.66,y0-.02,.60),(.72,y1+.02,2.44)),((.99,y0-.02,0),(1.05,y1+.02,2.44)),((1.95,y0-.02,0),(2.01,y1+.02,2.44))): box(a,b,fr,'ff',.004)
    dr=empty('door',(1.95,FR-.05,0),-door); w=mat('DoorW',(.62,.22,.05),.4,Coat_Weight=.4); [setattr(box(a,b,w,'dr',.004,dr),'name','dr') for a,b in(((-.90,-.025,0),(0,.025,.75)),((-.90,-.025,.7),(-.78,.025,2.38)),((-.12,-.025,.7),(0,.025,2.38)),((-.90,-.025,2.22),(0,.025,2.38)))]
    if banner=='low': sign((-1.12,FR-.13,.34),[("PLEASE DON'T COME ON DOWN",0,.17)],2.9,.34,(.95,.88,.66),(.62,.02,.07))
    elif banner: sign((-1.12,FR+(.05 if not out else -.16),2.06),[("PLEASE DON'T",.085,.175),('COME ON DOWN',-.095,.175)],2.0,.46,(.95,.88,.66),(.62,.02,.07),0 if out else 180)
    return o,dr
def street():
    """what is across the road"""
    r=random.Random(5); g=mat('HsW',(.16,.22,.28),.3,emit=.25); fw=mat('HsF',(.92,.90,.84),.6,emit=.35); it=[]; fl=[mat('Hs%d'%i,c,.8,emit=.55) for i,c in enumerate(((.55,.36,.30),(.62,.55,.40),(.36,.44,.50),(.50,.34,.42)))]
    for i in range(8): box((-14+i*3.5,-12.2,0),(-10.55+i*3.5,-12,6.5),fl[i%4],'hs')
    for i in range(26):
        x=-12.6+i*.98
        for z in(1.9,3.6): it+=[((x-.30,-11.99,z-.50),(x+.30,-11.95,z+.50),1),((x-.24,-11.96,z-.43),(x+.24,-11.92,z+.43),0)]
    boxes(it,[g,fw],'hsw'); box((-15,-12,-.15),(15,-5.9,-.12),mat('Road',(.07,.07,.075),.8),'rd'); box((-15,-5.9,-.15),(15,FR-.1,-.01),mat('Pave',(.42,.40,.37),.8),'pv')
def lights(view):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1.,.86,.74,1) if view!='E' else (.72,.84,1.,1); b.inputs[1].default_value=.34 if view!='E' else .85; A=G.area
    if view in'BA': A((-1.2,-1.6,3.1),(-.1,.6,1.2),1.4,105,(1.,.88,.72)); A((2.0,-1.0,3.0),(.6,.9,1.2),1.1,55,(1.,.72,.50)); A((0,1.3,3.1),(0,BK,1.4),1.8,45,(1.,.80,.55)); A((-2.9,.2,2.6),(-.3,.8,1.6),1.,36,(.45,.60,1.))
    if view in'FA': A((1.2,1.1,3.1),(0,-1.2,1.2),1.5,105,(1.,.90,.76)); A((-2.2,.2,3.0),(0,-1.6,1.2),1.2,50,(1.,.74,.52)); A((0,-2.4,3.1),(0,-3.6,1.),2.,50,(.9,.93,1.))
    if view=='E': A((-3,-9,5.5),(0,-4,1.2),2.5,420,(1.,.95,.86)); A((0,-1.,3.1),(0,-2.5,1.),2.,120,(1.,.82,.6)); A((0,.5,3.1),(0,1.6,1.4),2.,90,(1.,.75,.5))
def gramo(R,rec=None,arm=0.,**k): return RC.gramophone(GRAM,0,R,arm=arm,s=1.05)
def build(R,view='B',gram=True,arm=0.,neon=True,bins=True,gap=None,plain=False,banner=True,door=0.,counter_=True,skip=None,**k):
    if view=='N': return nowhere(R)
    floor(); o=sides()
    if counter_: counter()
    if view in'BAE': o+=back(neon,gap,plain,skip)
    if view in'FAE':
        q,R.door=front(view=='E',banner,door); o+=q; 
        if view!='E': street()
    if view=='E': outside()
    if gram and counter_: gramo(R,arm=arm)
    if bins:
        if view in'FA' : crate((-2.45,-2.2,0),90,label='LOUD'); crate((2.5,-1.4,0),-90,seed=5,label='ONCE')
        if view in'BE': crate((-2.5,-1.2,0),90,label='LOUD',seed=9); crate((2.55,-1.0,0),-90,seed=5,label='ONCE')
    for x in o:
        if x.name.startswith(('ceil','ws','wb','fw')) : x.visible_diffuse=False; x.visible_shadow=view=='E' and not x.name.startswith('ceil')
    lights(view)
def outside():
    box((-15,-12,-.15),(15,-6.6,-.12),mat('Road',(.07,.07,.075),.8),'rd'); box((-15,-6.6,-.15),(15,FR-.1,-.01),mat('Pave',(.46,.43,.40),.8),'pv'); b=mat('SignB',(.06,.02,.06),.5); box((-2.9,FR-.24,2.66),(2.3,FR-.10,3.42),b,'sb',.01); n=mat('NeonP',(1.,.10,.32),.4,emit=5.5); SP.text('LIVING RECORDS',(-.3,FR-.255,3.06),.52,n,(90,0,0),.01); q=mat('BrN',(.34,.20,.17),.85); q2=mat('BrN2',(.46,.42,.33),.85); box((-15,FR-.02,0),(XL-.1,FR+.3,7),q,'nb'); box((XR+.1,FR-.02,0),(15,FR+.3,7),q2,'nb'); box((XL-.1,FR,HT+.9),(XR+.1,FR+.3,7),q,'nb'); g=mat('NbW',(.10,.13,.17),.2); f=mat('NbF',(.85,.82,.74),.6); it=[]
    for x in(-5.2,-7.4,4.9,7.1,-1.9,.1,2.1):
        for z in((1.6,4.9) if abs(x)>4 else (4.9,)): it+=[((x-.50,FR-.05,z-.72),(x+.50,FR+.05,z+.72),1),((x-.42,FR-.07,z-.64),(x+.42,FR+.05,z+.64),0)]
    boxes(it,[g,f],'nw')
def nowhere(R):
    """the back of the shop, after closing, as far as the one lamp reaches"""
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.12,.30,1); w.node_tree.nodes['Background'].inputs[1].default_value=.30; m=mat('NwW',(.10,.13,.27),.8); [setattr(o,'visible_shadow',False) for o in(box((-5,BK,0),(5,BK+.1,4),m,'nw'),box((-5,-5,-.1),(5,BK,0),mat('NwF',(.06,.05,.10),.35),'nf'))]
    jars(-2.9,2.9,(1.15,1.60,2.05,2.5),seed=6,step=.24,gap=(99,9)); G.area((-.4,-1.2,3.6),(0,.7,1.4),.5,85,(1.,.86,.66)); G.area((2.6,-.6,2.4),(0,.8,1.5),1.,42,(.40,.50,1.)); G.area((-2.6,.4,2.9),(0,1.9,1.6),1.2,34,(.55,.40,1.))
