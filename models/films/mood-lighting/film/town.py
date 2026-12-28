"""Main Street: BAKERY, FIRE EXTINGUISHERS, ICE, FIREWORKS ...  street(); engine(at,yaw); balloons, banner, cake."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, goods as GD
from base import texmat, box, boxes, put, lathe
from people import mat, prim, link, fabric
from setpieces import text, curves
from places import awning, far_city, sky
V=Vector; pi=math.pi
BAK=(-2.0,4.2); EXT=(-8.4,-2.0); ICE=(4.2,9.6); FWK=(9.6,15.4); HAY=(-14.4,-8.4)
def street(opening=True):
    asph=texmat('Asphalt','worn_asphalt',3.2,(.9,.88,.86)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.05,1.02,.98)); br=texmat('Brick','red_brick',2.2,(.95,.86,.80)); br2=texmat('Brick2','red_brick',2.2,(1.25,1.15,.95),sat=.35); con=texmat('Con','brushed_concrete',2,(1.6,1.55,1.4)); tr=mat('Trim',(.045,.05,.055),.35,.5); gl=mat('ShopG',(.06,.09,.10),.05,Coat_Weight=1.); wh=mat('Paint',(.72,.71,.66),.7); wd=mat('WinF',(.75,.73,.68),.5)
    box((-60,-60,-.3),(60,0,-.14),asph); box((-60,-.16,-.3),(60,0,.0),con,bevel=.012); box((-60,0,-.3),(60,60,-.002),walk); boxes([((x,-3.6,-.14),(x+1.6,-3.48,-.136)) for x in range(-30,30,3)],wh)
    shops=[(-22,-14.4,'CANDLES',.42,(.30,.16,.04),1),(*HAY,'HAY',.46,(.36,.22,.04),0),(*EXT,'FIRE EXTINGUISHERS',.34,(.50,.02,.02),1),(*BAK,'BAKERY',.48,(.52,.10,.20),0),(*ICE,'ICE',.50,(.04,.20,.42),1),(*FWK,'FIREWORKS',.44,(.10,.04,.22),0),(15.4,22,'CURTAINS',.42,(.12,.10,.25),1),(22,30,'HATS',.42,(.05,.05,.05),0)]
    for i,(a,b,nm,sz,c,k) in enumerate(shops):
        H=(7.6,9.4,8.4,10.2)[i%4]; m=(br,br2)[k]; box((a,3.25,3.3),(b,6,H),m); box((a,3.0,0),(a+.35,3.4,3.3),m); box((b-.35,3.0,0),(b,3.4,3.3),m); box((a-.05,2.95,H),(b+.05,6,H+.25),con); box((a,2.96,3.12),(b,3.4,3.42),tr)
        I=[]; J=[]; nw=max(2,int((b-a)/1.7))
        for zz in(4.3,6.6):
            if zz+1.6>H: continue
            for q in range(nw): xx=a+(q+.5)*(b-a)/nw; I.append(((xx-.45,3.20,zz),(xx+.45,3.27,zz+1.5))); J+= [((xx-.53,3.16,zz-.08),(xx+.53,3.30,zz)),((xx-.50,3.17,zz+1.5),(xx+.50,3.30,zz+1.58)),((xx-.02,3.17,zz),(xx+.02,3.2,zz+1.5)),((xx-.45,3.17,zz+.73),(xx+.45,3.2,zz+.77))]
        boxes(I,gl); boxes(J,wd)
        box((a+.35,3.2,.55),(b-.35,3.24,3.12),gl); box((a+.35,3.05,0),(b-.35,3.3,.55),tr); boxes([((x-.035,3.1,.5),(x+.035,3.26,3.12)) for x in np.linspace(a+.38,b-.38,5)],tr)
        GD.sign([(nm,sz,0,(.97,.92,.76))],((a+b)/2,2.94,3.74),min(5.4,b-a-.5),.72,c)
    pk,wt=mat('AwR',(.72,.10,.24),.8),mat('AwW',(.88,.85,.80),.8); awning(-1.6,3.8,3.0,3.10,pk,wt)
    # in the bakery window: loaves; at the ice shop: blocks of ice
    wood=mat('CrateW',(.42,.26,.12),.8); boxes([((-1.35,2.35,0),(-.15,2.95,.70))],wood,'stall',.006); GD.sign([('BREAD',.17,0,(.95,.90,.75))],(-.75,2.33,.42),.9,.30,(.52,.10,.20)); 
    for i in range(3):
        o=GD.bread(); o.location=(-1.10+.36*i,2.62,.70); o.rotation_euler=(0,0,1.3+.2*i)
    ice=mat('IceB',(.62,.80,.90),.08,Coat_Weight=1.); boxes([((5.0+.62*i,2.35,.0),(5.56+.62*i,2.90,.50)) for i in range(3)]+[((5.3+.62*i,2.38,.51),(5.86+.62*i,2.88,1.0)) for i in range(2)],ice,'ice',.03)
    for x in(-9.4,14.6): put('street_lamp_01',(x,.35,0),0)
    put('fire_hydrant',(4.55,.42,0),20); put('metal_trash_can',(-2.35,2.6,0),0); [put('planter_box_01',(x,2.75,0),0) for x in(-6.,-4.4,8.2)]
    for x in(18.5,-14.): put('covered_car',(x,-1.35,-.14),90)
    far_city((0,34),12,7,70,(14,40),20,'y'); r=random.Random(5); I=[((s*34+min(0,s*8)*1.,y,0),(s*34+max(0,s*8)*1.,y+7,r.uniform(9,24)),r.randrange(2)) for s in(-1,1) for y in range(-26,20,7)]; boxes(I,[br,br2],'ends').visible_shadow=False; boxes([((x,-17,0),(x+7,-11,r.uniform(8,15)),r.randrange(2)) for x in range(-35,35,7)],[br,br2],'across').visible_shadow=False
    sky(((-.60,-.70,.66),3.9,(1,.88,.74)),120,.85)
def banner(s='GRAND OPENING'):
    """hangs under the awning"""
    e=GD.sign([(s,.34,0,(.85,.06,.10))],(1.1,1.84,2.46),3.5,.50,(.95,.93,.86),name='banner'); return e
def balloon(col,i):
    m=mat('Bal%d'%i,col,.18,Coat_Weight=.7); o=lathe([(.001,-.20),(.03,-.17),(.10,-.09),(.145,.0),(.15,.06),(.12,.14),(.06,.185),(.001,.195)],m,28,'balloon'); w=mat('Str',(.8,.8,.8),.6); q=prim('cyl',V((0,0,-.62)),(.006,.006,.86),w,bevel=0,seg=6); q.parent=o; return o
def engine(at=(0,0),yaw=0):
    """a fire engine, 7.6 m, nose towards +X"""
    red=mat('FeRed',(.62,.012,.010),.18,Coat_Weight=1.); wh=mat('FeW',(.85,.84,.80),.25,Coat_Weight=.6); ch=mat('FeCh',(.75,.76,.78),.16,1.); k=mat('FeK',(.014,.014,.016),.55); gl=mat('FeG',(.03,.05,.06),.05,Coat_Weight=1.); yl=mat('FeY',(.85,.62,.03),.4); L=[]
    M=[red,wh,ch,k,gl,yl]; w=1.2
    I=[((1.5,-w,.55),(3.8,w,2.75),0),((-3.8,-w,.70),(1.42,w,2.55),0),((-3.8,-w+.05,.40),(3.7,w-.05,.72),3),((1.42,-w+.15,.75),(1.5,w-.15,2.4),3),((3.8,-w-.03,.42),(4.02,w+.03,.80),2),((3.8,-.62,.95),(3.86,.62,1.45),2),((3.79,-1.08,1.62),(3.83,1.08,2.52),4),((-3.82,-w-.012,1.12),(3.81,w+.012,1.30),1),((-3.82,-w-.014,1.33),(3.81,w+.014,1.37),5)]
    for s in(-1,1): I+=[((2.65,s*(w+.012)-.004,1.60),(3.62,s*(w+.012)+.004,2.50),4),((1.68,s*(w+.012)-.004,1.60),(2.45,s*(w+.012)+.004,2.50),4),((2.52,s*(w+.012)-.006,.62),(2.56,s*(w+.012)+.006,2.62),3)]+[((x,s*(w+.010)-.006,1.45),(x+1.12,s*(w+.010)+.006,2.42),2) for x in(-3.65,-2.40,.15)]+[((-1.12,s*(w+.012)-.004,.78),(.02,s*(w+.012)+.004,2.42),3)]+[((3.84,s*.90-.14,1.0),(3.90,s*.90+.14,1.28),1)]
    L.append(boxes(I,M,'engine',.018))
    J=[((-3.9,s*.28-.04+.35,2.78),(1.35,s*.28+.04+.35,2.88)) for s in(-1,1)]+[((x,.07,2.80),(x+.05,.63,2.86)) for x in np.arange(-3.8,1.3,.36)]+[((x,.1,2.55),(x+.08,.6,2.80)) for x in(-3.2,.7)]; L.append(boxes(J,[ch],'ladder',.004))
    for x in(2.75,-2.35):
        for s in(-1,1): L+=[prim('cyl',V((x,s*(w-.12),.50)),(1.0,1.0,.34),k,(pi/2,0,0),.03,40),prim('cyl',V((x,s*(w+.055),.50)),(.52,.52,.03),ch,(pi/2,0,0),.01,24)]
    for q in range(5): L.append(prim('cyl',V((-1.0+.23*q,-w-.05,1.10+.0*q)),(.13,.13,.10),ch if q%2 else yl,(pi/2,0,0),.01,20))
    f=GD.flat
    for s,r in((-1,0),(1,180)): t=f('FIRE DEPT.',(-1.9 if s<0 else -1.9,s*(w+.022),1.93),.40,(.95,.80,.20),(90,0,r)); L.append(t)
    L.append(f('FIRE',(3.838,0,2.62),.20,(.95,.80,.20),(90,0,90)))
    bars=[]
    for s,c in((-1,(1,.02,.01)),(1,(.95,.03,.02))): m=mat('FeL%d'%s,c,.2,emit=6.); m.cycles.emission_sampling='NONE'; o=prim('box',V((2.7,s*.55,2.86)),(.34,.85,.17),m,bevel=.03); L.append(o); bars.append(m)
    e=GD.grp(L,'engine'); e.location=(*at,-.14); e.rotation_euler=(0,0,math.radians(yaw)); e.scale=(1,1,1); return e,bars
def cake(soggy=False):
    """on a plate, z=0 under the plate; one candle"""
    c=mat('Icing',(.95,.62,.70),.35,Coat_Weight=.3); w=mat('Cream',(.95,.92,.85),.4); pl=mat('Plate',(.9,.9,.9),.15,Coat_Weight=1.); b=mat('Sponge',(.70,.45,.18),.8); r=mat('Candle',(.15,.45,.85),.4); L=[lathe([(.0,0),(.10,.0),(.17,.014),(.172,.020),(.10,.010),(0,.010)],pl,40,'plate',cap=False)]
    if not soggy:
        L.append(lathe([(.001,.012),(.128,.012),(.135,.022),(.135,.085),(.128,.098),(.001,.099)],c,48,'cake')); L.append(lathe([(.001,.098),(.088,.098),(.094,.106),(.094,.160),(.087,.170),(.001,.171)],w,48,'cake2'))
        for R,z,n,m in((.132,.026,22,w),(.118,.104,18,w),(.078,.176,12,c)): L+=[prim('sph',V((R*math.cos(2*pi*i/n),R*math.sin(2*pi*i/n),z)),(.030,.030,.026),m,bevel=0,seg=12) for i in range(n)]
        L.append(prim('cyl',V((0,0,.215)),(.012,.012,.09),r,bevel=.002)); L.append(prim('cyl',V((0,0,.266)),(.002,.002,.014),mat('Wick',(.02,.02,.02),.8),bevel=0,seg=6))
    else:
        rr=random.Random(4); n=48; prof=[(.001,.055),(.05,.060),(.10,.045),(.145,.026),(.165,.018),(.178,.004)]; o=lathe(prof[::-1],c,n,'mush',cap=False)
        for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); v.co.z*=1+.45*math.sin(a*3+1)*math.sin(v.co.x*40); q=1+.10*math.sin(a*5)+.05*math.sin(a*9+1); v.co.x*=q; v.co.y*=q
        L.append(o); L+=[prim('sph',V((rr.gauss(0,.06),rr.gauss(0,.06),.05)),(rr.uniform(.03,.07),rr.uniform(.03,.07),.035),rr.choice((w,b,c)),bevel=0,seg=14) for _ in range(14)]; L.append(prim('cyl',V((.03,.0,.085)),(.012,.012,.10),r,(.5,.35,0),.002))
    e=GD.grp(L,'cake'); e.rotation_mode='QUATERNION'; return e
