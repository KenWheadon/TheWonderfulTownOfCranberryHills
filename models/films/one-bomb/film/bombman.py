"""ONE BOMB: the man, the giant bomb, the BOMBS shop, the building with a face."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import people as Q, uniform as U, goods as GD, base
from base import mesh, lathe, box, boxes, tube
from people import mat, prim, link
from setpieces import text, curves
V=Vector; pi=math.pi; R=.55
def man():
    """a demolition man at the end of his stock: orange overalls, goggles on the forehead, singed hair standing straight up"""
    h=U.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg',None,U.CS1,(.80,.24,.03),'eyes_blue.png','eyebrows_eyebrow011',{'head/head-rectangular':.6,'nose/nose-scale-depth-incr':.5,'nose/nose-scale-vert-incr':.3,'chin/chin-jaw-drop-incr':.4},{'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5})
    U.dress(h,U.CS1,'DEMOLITION',(1.,.80,.15),radio=False,badge=False,size=.026)
    sk=h.sk; r=random.Random(7); c=V((0,sk['y'],sk['top']-.085)); RR=Q.band_radius(sk,sk['top']-.06,.014,.0); L=[]
    for i in range(620):                                   # singed hair, straight up and out
        a=r.uniform(-pi,pi); u=r.uniform(.10,1.)**.6
        if math.sin(a)<-.35 and u>.72: continue            # a high forehead
        k=RR(a); p=c+V((math.cos(a)*k*u*.98,math.sin(a)*k*u*.98,.080*math.sqrt(max(0,1-u*u))-.004)); d=(V((math.cos(a)*u*1.1,math.sin(a)*u*1.1+.15,.9))+V((r.gauss(0,.16),r.gauss(0,.16),0))).normalized(); l=r.uniform(.06,.17)*(1.1-.35*u); w=V((r.gauss(0,.012),r.gauss(0,.012),0)); L.append(([tuple(p+d*l*q+w*math.sin(q*7+i)) for q in(0,.25,.5,.75,1)],False))
    h.weld('singed',curves(L,.0016,mat('Singed',(.045,.030,.022),.8),'singed',1),'Head')
    z=sk['top']-.070; RB=Q.band_radius(sk,z,.014,.006); k=mat('GogB',(.02,.02,.022),.6); br=mat('GogBr',(.75,.48,.14),.25,1.); gl=mat('GogG',(.02,.10,.09),.04,Coat_Weight=1.); O=[Q.ring(V((0,sk['y'],z)),RB,.022,k,tilt=math.radians(-6),name='strap')]
    for s in(-1,1):
        a=-pi/2+s*.36; q=RB(a)+.012; p=V((q*math.cos(a),sk['y']+q*math.sin(a)+.006,z+.032)); O+=[prim('cyl',p,(.066,.066,.034),br,(pi/2-.12,0,s*.36),.006,28),prim('cyl',p+V((math.cos(a),math.sin(a),.1))*.013,(.054,.054,.014),gl,(pi/2-.12,0,s*.36),.004,28)]
    bpy.context.view_layer.update(); h.rigid('Head',O,'goggles'); h.tips=[]; return h
def bomb():
    """origin in the middle, fuse on top, LAST ONE on both sides. Returns the empty; the fuse ends at TIP"""
    ir=base.mat('BombIron',(.018,.019,.022),.34,.55,Coat_Weight=.6); n=mat('BombCap',(.05,.05,.055),.4,.8); fu=mat('Fuse',(.62,.50,.30),.9); w=mat('BombT',(.95,.92,.84),.6); L=[]
    o=lathe([(max(.001,R*math.sin(pi*i/40)),-R*math.cos(pi*i/40)) for i in range(41)],ir,72,'bomb'); L.append(o); L.append(lathe([(.10,R-.03),(.115,R-.02),(.115,R+.075),(.10,R+.09),(.001,R+.09)],n,40,'neck')); P=[(0,0,R+.08),(.0,0,R+.16),(.03,0,R+.24),(.09,0,R+.29),(.16,.01,R+.30),(.22,.0,R+.34)]; L.append(tube(P,.017,fu,10,'fuse'))
    for r_ in(0,pi):
        for s,z,sz in(('LAST',.085,.21),('ONE',-.12,.21)):
            t=text(s,(0,0,0),sz,w,(0,0,0),.0); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
            import bmesh; bm=bmesh.new(); bm.from_mesh(me); [bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.03],cuts=2) for _ in range(2)]; bm.to_mesh(me)
            for v in me.vertices:                         # wrapped on the ball
                x,y=v.co.x,v.co.y+z; a=x/R; e=y/R; v.co=Matrix.Rotation(r_,3,'Z')@V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*(R+.004)
            me.materials.clear(); me.materials.append(w); L.append(link(bpy.data.objects.new('lastone',me)))
    e=GD.grp(L,'bomb'); e.rotation_mode='QUATERNION'; return e
TIP=V((.22,0,R+.34))
def small(at,r=.16,name='sb'):
    ir=mat('BombIron2',(.018,.019,.022),.34,.55); a=prim('sph',V(at),(2*r,2*r,2*r),ir,bevel=0,seg=24); b=prim('cyl',V(at)+V((0,0,r)),(r*.5,r*.5,r*.3),ir,bevel=0,seg=14); c=tube([V(at)+V((0,0,r)),V(at)+V((.01,0,r*1.5)),V(at)+V((r*.4,0,r*1.8))],.008,mat('Fuse2',(.62,.50,.30),.9),6); return [a,b,c]
def shop(x0=4.2,x1=9.6,wreck=False,closed=None):
    """BOMBS. A counter in front, pyramids of bombs, a price board, an OPEN sign. wreck: only the door frame and the sign are left"""
    wd=mat('CntW',(.40,.24,.11),.6); red=(.70,.03,.02); cr=(.97,.92,.76); xm=(x0+x1)/2; sg=None
    if not wreck:
        for x in(x0+.75,x1-.75):
            for lv,(n,z) in enumerate(((3,.17),(2,.42),(1,.67))):
                for i in range(n):
                    for j in range(n): small((x+(i-(n-1)/2)*.33,2.45+(j-(n-1)/2)*.33,z))
        box((xm-1.15,1.75,0),(xm+1.15,2.25,.98),wd,'cnt',.01); box((xm-1.25,1.68,.98),(xm+1.25,2.32,1.04),mat('CntT',(.55,.36,.18),.4),'cntt',.01); small((xm+.95,2.0,1.04+.13),.13)
        GD.sign([('BOMBS',.40,.10,cr),('ALL SIZES. PLENTY.',.135,-.24,cr)],(xm,1.735,.52),2.1,.80,red)
        GD.sign([('BOMBS',.62,0,(1.,.86,.20))],(xm,2.86,3.78),5.0,.92,red,emit=1)
        GD.sign([('BUY ONE BOMB',.175,.14,(.05,.05,.05)),('GET TEN BOMBS',.175,-.12,(.70,.03,.02))],(xm-1.60,2.95,2.40),1.62,.64,(.96,.93,.82)); GD.sign([('OPEN',.26,0,(.05,.45,.12))],(xm+1.55,2.95,2.40),1.0,.42,(.96,.93,.82))
    else:
        k=mat('DoorW',(.10,.07,.05),.8); boxes([((xm-.58,1.75,0),(xm-.46,1.90,2.2)),((xm+.46,1.75,0),(xm+.58,1.90,2.2)),((xm-.58,1.75,2.2),(xm+.58,1.90,2.34))],k,'dframe',.006)
        s=GD.sign([('BOMBS',.24,0,(1.,.86,.20))],(xm,1.80,2.56),1.15,.36,red,rot=0); s.rotation_euler=(0,math.radians(-5),0)
    return xm
def flip(at):
    """a small board: OPEN on one side, CLOSED on the other; turn it about Z"""
    a=GD.sign([('OPEN',.115,0,(.05,.45,.12))],(0,0,0),.50,.20,(.90,.86,.74)); b=GD.sign([('CLOSED',.105,0,(.70,.03,.02))],(0,0,0),.50,.20,(.90,.86,.74)); b.rotation_euler=(0,0,pi); o=base.empty('flip',at); a.parent=o; b.parent=o; o.rotation_mode='QUATERNION'; return o
class Face:
    """the fire extinguisher shop wakes up: windows are eyes, the shutter is the mouth. set(open 0..1, look point, brow)"""
    def __init__(s,x0=-8.4,x1=-2.):
        s.x=(x0+x1)/2; wh=mat('EyeW',(.92,.90,.82),.35,emit=.25); ir=mat('EyeI',(.85,.22,.02),.3,emit=1.2); pu=mat('EyeP',(.01,.01,.01),.2); lid=base.texmat('Brick9','red_brick',2.2,(.62,.42,.36),coord='Object'); dk=mat('Maw',(.10,.008,.006),.8); tg=mat('Tongue',(.70,.05,.06),.4,Coat_Weight=.5); th=mat('Teeth',(.86,.82,.68),.4); sh=mat('Shut',(.42,.43,.45),.4,.6)
        s.eyes=[]
        for q in(-1.45,1.45):
            c=V((s.x+q,3.02,5.35)); w=prim('sph',c,(1.9,.55,1.75),wh,bevel=0,seg=40); i=prim('sph',c,(.88,.30,.88),ir,bevel=0,seg=32); p=prim('sph',c,(.42,.24,.46),pu,bevel=0,seg=24); l=box((-1.12,-.34,-.16),(1.12,.30,.20),lid,'lid',.03); l.location=c+V((0,-.10,.78)); s.eyes.append((c,i,p,l,q))
        a,b=s.x-2.55,s.x+2.55; s.a,s.b=a,b; box((a,2.92,.02),(b,3.04,3.10),dk,'maw'); s.top=boxes([((a-.02,2.62,-.0),(b+.02,2.80,.42))]+[((a+.10+i*(b-a-.2)/8,2.60,-.34),(a+.02+(i+1)*(b-a-.2)/8,2.78,.02)) for i in range(8)],[th],'teetht',.03); s.low=boxes([((a+.10+i*(b-a-.2)/7,2.60,0),(a+.02+(i+1)*(b-a-.2)/7,2.78,.34)) for i in range(7)],[th],'teethl',.03)
        s.shut=boxes([((a-.02,2.70+.03*(i%2),i*.1),(b+.02,2.84,(i+1)*.1)) for i in range(10)],[sh],'shut'); s.ton=prim('sph',V((s.x,2.5,.18)),(2.9,1.9,.42),tg,bevel=0,seg=36)
        for o in(s.top,s.shut,s.low,s.ton): o.rotation_mode='XYZ'
    def set(s,f,op,at,brow=0.):
        op=min(1,max(0,op)); zt=.75+1.95*op; s.top.location=(0,0,zt); s.top.keyframe_insert('location',frame=f); s.shut.location=(0,0,zt+.40); s.shut.scale=(1,1,max(.05,(3.12-zt-.40))); s.shut.keyframe_insert('location',frame=f); s.shut.keyframe_insert('scale',frame=f); s.ton.location=(s.x,2.5-.35*op,.16+.16*op); s.ton.scale=(1,1,.7+.6*op) if 0 else s.ton.scale; s.ton.keyframe_insert('location',frame=f)
        for c,i,p,l,q in s.eyes:
            d=(V(at)-c).normalized(); d=V((d.x*.55,-1,d.z*.40)).normalized(); e=V((d.x*.80,-.20+.10*abs(d.x),d.z*.62)); i.location=c+e; p.location=c+e+V((d.x*.10,-.12,d.z*.06)); l.rotation_euler=(0,math.radians((1 if q<0 else -1)*(16*brow)),0); l.location=c+V((0,-.10,.80-.34*max(0,brow)+.18*op))
            for o,k in((i,'location'),(p,'location'),(l,'rotation_euler'),(l,'location')): o.keyframe_insert(k,frame=f)
def bag():
    """a small paper bag, held at the top"""
    k=mat('BagP',(.52,.36,.20),.85); o=mesh('bag',[(-.09,-.05,-.27),(.09,-.05,-.27),(.09,.05,-.27),(-.09,.05,-.27),(-.09,-.045,-.02),(.09,-.045,-.02),(.09,.045,-.02),(-.09,.045,-.02),(-.07,0,.05),(.07,0,.05)],[(0,3,2,1),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7),(4,5,9,8),(6,7,8,9),(5,6,9),(7,4,8)],k,False); t=text('BOMBS',(0,-.0515,-.15),.045,mat('BagT',(.70,.03,.02),.6),(90,0,0),.0004); t.parent=o; o.rotation_mode='QUATERNION'; return o
def rubble(x0=-2.,x1=15.4,door=None):
    """what is left of three shops"""
    r=random.Random(11); k=mat('Rub',(.030,.027,.025),.95); k2=mat('Rub2',(.060,.045,.038),.95); I=[]; x=x0
    while x<x1:
        w=r.uniform(.25,.6); h=min(1.5,max(.1,.6+.6*math.sin(x*1.3)+r.uniform(-.4,.5))); 
        if not(door and door[0]<x+w/2<door[1]): I.append(((x,3.0,0),(x+w,3.4,h),r.randrange(2)))
        I.append(((x,5.6,0),(x+w,6.,max(.2,min(2.1,h*1.2+r.uniform(-.5,.5)))),r.randrange(2))); x+=w
    boxes(I,[k,k2],'stumps',.01)
    for i in range(170):
        s=r.uniform(.06,.34); q=prim('box',V((r.uniform(x0,x1),r.triangular(1.2,5.4,3.6),s*.3)),(s,s*r.uniform(.5,1.),s*.6),k if i%2 else k2,(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3)),0)
    for i in range(12): x=r.uniform(x0,x1); prim('box',V((x,r.uniform(3.6,5.2),.7)),(.10,.10,r.uniform(1.6,3.2)),k,(r.uniform(-.9,.9),r.uniform(-.9,.9),0),0)
