"""The past: a concert grand on a dark stage, and the sunny street where he once waved."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import base, bank as BK, noir as N, gear as G, food as FD
from base import box, boxes, mesh, texmat, tube
from people import mat, prim, link, fabric
V=Vector; pi=math.pi
KZ=.735; KY0,KY1=-.17,.03
def stage(res,spp):
    base.stage(res,spp); N.night((.004,.003,.004)); fl=texmat('OFloor','wood_floor',1.6,(.75,.48,.34)); box((-6,-6,-.05),(6,4,0),fl); red=fabric('Velvet',(.30,.008,.014),.9,300,.3); red.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.6
    n=220; P=[]; 
    for z in(0,6):
        for i in range(n): x=-7+14*i/(n-1); P.append((x,-4.2+.16*math.sin(x*7)+.05*math.sin(x*17),z))
    for turn,off in((0,(0,0)),(-90,(1.2,0))): o=mesh('curtain',P,[(i,i+1,n+i+1,n+i) for i in range(n-1)],red); o.rotation_euler=(0,0,math.radians(turn)); o.location=(off[0],off[1],0)
    piano(); N.spot((-.8,1.0,5.2),(0,.05,.9),1500,38,(1.,.86,.66),.10,.5); N.spot((-3.,-2.6,3.2),(0,.3,1.1),300,40,(1.,.78,.5),.25,.8); G.area((-2.4,1.6,2.2),(0,0,1.),1.2,34,(.5,.62,1.)); G.area((2.,2.4,3.),(0,-1.,.8),1.5,60,(1,.5,.35))
def piano():
    k=mat('PianoBlack',(.006,.006,.007),.06,Coat_Weight=1.); w=mat('KeyWhite',(.82,.80,.74),.18,Coat_Weight=.6); b=mat('KeyBlack',(.010,.010,.011),.25); g=mat('PianoGold',(.72,.46,.16),.35,1.)
    out=[(-.75,-.20),(-.75,-1.05),(-.62,-1.35),(-.30,-1.60),(-.02,-1.95),(.22,-2.30),(.50,-2.42),(.72,-2.30),(.75,-2.0),(.75,-.20)]; n=len(out)
    def slab(z0,z1,m,name,s=1.): P=[(x*s,(y+1.2)*s-1.2,z) for z in(z0,z1) for x,y in out]; return mesh(name,P,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m,False)
    slab(.66,1.0,k,'case'); slab(.99,1.003,g,'plate',.93)
    for i in range(40): x=-.62+i*.032; tube([(x,-.36,1.008),(x*.9+.05,-.7-.018*i-.6,1.008)],.0012,g,5)
    l=slab(0,.022,k,'lid'); l.matrix_world=Matrix.Translation((.75,0,1.02))@Matrix.Rotation(math.radians(38),4,'Y')@Matrix.Translation((-.75,0,0)); box((-.62,-.72,1.0),(-.60,-.70,1.62),k) if 0 else tube([(-.50,-.75,1.0),(-.22,-.75,1.72)],.010,k,8)
    box((-.75,-.20,.60),(.75,.05,.70),k,bevel=.006); box((-.75,-.205,.70),(.75,-.185,.90),k)
    for s in(-1,1): box((s*.75,-.20,.60),(s*.645,.06,.82),k,bevel=.01)
    it=[]; q=1.28/52
    for i in range(52): x=-.64+i*q; it.append(((x+.0008,KY0,.70),(x+q-.0008,KY1,KZ),0))
    for i in range(51):
        if i%7 in(0,1,3,4,5): x=-.64+(i+1)*q; it.append(((x-.0068,KY0,.70),(x+.0068,KY1-.075,KZ+.012),1))
    boxes(it,[w,b],'keys')
    for x,y in((-.62,-.35),(.62,-.35),(.45,-2.05)): prim('cyl',V((x,y,.33)),(.10,.10,.66),k); 
    box((-.36,.62,.40),(.36,.98,.50),mat('Bench',(.02,.012,.012),.35,Coat_Weight=.4),bevel=.02)
def past(res,spp):
    put=BK.put; import os; BK.put=lambda n,*a,**k: None if n in('fire_hydrant','tree_small_02') or not os.path.exists(base.DL+n) else put(n,*a,**k)
    try: BK.street()
    finally: BK.put=put
    base.stage(res,spp,sun=((-.35,-.62,.62),4.2,(1.,.90,.74))); w=bpy.context.scene.world.node_tree.nodes['Background']; w.inputs[0].default_value=(.62,.74,.92,1); w.inputs[1].default_value=.75
def handprint(at):
    """sauce on a wall that faces -Y: a palm, five long boneless fingers, drips"""
    import spag; m=spag.SAUCE(); L=[]; o=prim('sph',V((0,0,0)),(.115,.012,.125),m,bevel=0,seg=32); L.append(o); rg=np.random.default_rng(6)
    for i,(a,l) in enumerate(((-1.05,.26),(-.36,.44),(-.08,.52),(.20,.47),(.50,.36))):
        P=[];R=[]
        for j in range(26): u=j/25; w=.030*math.sin(u*9+i*1.7)*u; P.append((math.sin(a)*(.035+l*u)+w*math.cos(a),0,math.cos(a)*(.035+l*u)-w*math.sin(a))); R.append(.0165*(1-.45*u)*(1+.25*math.sin(u*23+i)))
        t=tube(P,R,m,10); t.scale=(1,.35,1); L.append(t)
        x,_,z=P[int(rg.integers(8,24))]; d=rg.uniform(.10,.30); t=tube([(x,0,z),(x+.003,0,z-d*.6),(x+.002,0,z-d)],[.007,.004,.0065],m,8); t.scale=(1,.4,1); L.append(t)
    for x,d in((-.03,.30),(.015,.46),(.04,.22)): t=tube([(x,0,-.03),(x+.004,0,-d*.7),(x+.003,0,-d)],[.010,.005,.0085],m,8); t.scale=(1,.4,1); L.append(t)
    for o in L: o.matrix_world=Matrix.Translation(at)@o.matrix_basis
