"""Things that are only in ARM'S LENGTH: the grabber, its tag, the receipt, the counter that floats, the yellow line, the scanner and the stamp."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
import setpieces as S, store as ST
V=Vector; pi=math.pi; LEN=.93          # grip to rubber cups
def root(n): e=link(bpy.data.objects.new(n,None)); e.rotation_mode='QUATERNION'; return e
def par(e,L):
    for o in L:
        if o.parent is None and o is not e and o!=e: o.parent=e
    return e
def since(n0): return [o for o in bpy.data.objects if o.name not in n0]
def aim(p,q,roll=0):
    """held at p, cups at q: local +Y runs along the tube, +Z is up"""
    d=(V(q)-V(p)).normalized(); x=d.cross(V((0,0,1))).normalized(); z=x.cross(d); m=Matrix((x,d,z)).transposed().to_4x4()@Matrix.Rotation(math.radians(roll),4,'Y'); m.translation=V(p); return m
def tag(e,at=(0,.30,-.03),k=1.):
    c=mat('TagCard',(.95,.80,.10),.6); i=mat('TagInk2',(.03,.03,.035),.5); r=mat('TagRed2',(.72,.02,.02),.45); g=root('tagr'); g.parent=e; g.location=at
    L=[prim('box',V((0,0,-.085)),(.004,.150,.095),c,bevel=.001),prim('cyl',V((0,0,.007)),(.003,.003,.096),i)]
    for s,rz in((1,90),(-1,-90)):
        for t,z,sz,m in(('THE',-.062,.013,i),('REACHER',-.084,.0285,r),('NEVER REACH AGAIN',-.107,.0118,i),('$9.99',-.124,.0125,r)): L.append(S.text(t,(s*.0026,0,z),sz,m,(90,0,rz),.0003))
    par(g,L); g['tag']=1; return g
def grabber(op=.0,tagged=True):
    """returns the root; its two jaws are called runner_jaw and turn in local Z: 0 is shut, 1 wide open"""
    e=root('grab'); red=mat('GrabRed',(.70,.02,.02),.32,Coat_Weight=.4); al=mat('GrabAl',(.78,.79,.81),.22,1.); bl=mat('GrabBl',(.025,.025,.028),.5); ye=mat('GrabYe',(.95,.62,.03),.4)
    L=[prim('box',V((0,-.005,-.035)),(.030,.044,.115),red,(-.25,0,0),.012),prim('box',V((0,.045,.028)),(.034,.135,.042),red,bevel=.010),prim('box',V((0,.052,-.022)),(.016,.018,.075),bl,(.22,0,0),.006),prim('cyl',V((0,.45,.028)),(.024,.024,.72),al,(pi/2,0,0),bevel=0),prim('cyl',V((0,.805,.028)),(.036,.036,.05),red,(pi/2,0,0),bevel=.003),prim('box',V((0,.832,.028)),(.052,.03,.022),bl,bevel=.004)]
    par(e,L); e['jaws']=[]
    for s in(-1,1):
        j=root('runner_jaw'); j.rotation_mode='XYZ'; j.parent=e; j.location=(s*.020,.838,.028); j['s']=s
        a=prim('box',V((s*.012,.030,0)),(.010,.066,.018),bl,(0,0,-s*.42),.003); b=prim('box',V((s*.018,.080,0)),(.010,.052,.018),bl,(0,0,s*.35),.003); c=prim('cyl',V((s*.002,.098,0)),(.036,.036,.014),ye,(0,pi/2,0),bevel=.004); par(j,[a,b,c])
    if tagged: tag(e)
    return e
def jaws(e,k):
    for j in e.children:
        if j.name.startswith('runner_jaw'): j.rotation_euler=(0,0,-j['s']*(-.10+.75*k)); j.update_tag()
def receipt(l=.17,w=.058):
    """hangs from the origin, printed side towards -Y"""
    e=root('receipt'); p=mat('Paper',(.93,.93,.90),.7); i=mat('RInk',(.05,.05,.07),.6); n=14; P=[];F=[]
    for a in range(n+1):
        z=-l*a/n; y=.010*math.sin(a/n*4.4)+(a/n)**3*.02; P+=[(-w/2,y,z),(w/2,y,z)]
        if a: F.append((2*a-2,2*a-1,2*a+1,2*a))
    me=bpy.data.meshes.new('rc'); me.from_pydata(P,[],F); me.materials.append(p); me.shade_smooth(); L=[link(bpy.data.objects.new('rc',me))]
    def tx(t,z,s,al='CENTER',x=0): a=-z/l*n; y=.010*math.sin(a/n*4.4)+(a/n)**3*.02; L.append(S.text(t,(x,y-.0012,z),s,i,(90,0,0),.0001,align=al))
    tx('MEGA MART',-.018,.0095); tx('1 REACHER   9.99',-.036,.0062); tx('REASON:',-.052,.0062); tx('IT WAS THERE',-.064,.0062); tx('TOTAL   9.99',-.082,.0072); tx('NO EXCEPTIONS',-.102,.0062); tx('||| || |||| | |||',-.124,.012); return par(e,L)
def sign(e=None):
    """the wet floor sign, with words that can be read"""
    import base
    y=mat('SignY',(.95,.72,.02),.42); k=mat('SignK',(.02,.02,.02),.5); e=root('wet'); L=[]
    for s in(-1,1): L.append(prim('box',V((0,s*.115,.31)),(.30,.012,.64),y,(s*.36,0,0),.02))
    for t,z in(('CAUTION',.505),('WET',.385),('FLOOR',.275)):
        a=.36; yy=-.115-.0075-(-(z-.31))*math.tan(a)*1.; o=S.text(t,(0,0,0),.052 if t=='CAUTION' else .088,k,(0,0,0),.0006); o.matrix_world=Matrix.Translation((0,-.115+(z-.31)*math.tan(a)-.0078,z))@Matrix.Rotation(-(a),4,'X')@Matrix.Rotation(pi/2,4,'X'); L.append(o)
    return par(e,L)
def line(y=-1.83,x=1.1,words=True,flip=False):
    m=mat('LineY',(.95,.66,.02),.5); L=[S.box((-x,y-.045,.0015),(x,y+.045,.004),m)]
    if words: L.append(S.text('WAIT HERE',(0,y-.30,.0042),.21,m,(0,0,180 if flip else 0),.0002))
    return L
def counter():
    n0={o.name for o in bpy.data.objects}; ST.counter(); return par(root('counter'),since(n0))
def scanner():
    e=root('scan'); b=mat('ScanB',(.03,.03,.034),.4); r=mat('ScanR',(1.,.03,.02),.3,emit=9.); return par(e,[prim('box',V((0,0,-.05)),(.030,.036,.12),b,(-.2,0,0),.010),prim('box',V((0,.03,.03)),(.050,.110,.045),b,bevel=.012),prim('box',V((0,.087,.03)),(.036,.004,.018),r,bevel=0)])
def form():
    """returns form on the counter, for the stamp"""
    e=root('form'); p=mat('Paper',(.93,.93,.90),.7); i=mat('RInk',(.05,.05,.07),.6); r=mat('TagRed2',(.72,.02,.02),.45); L=[prim('box',V((0,0,.001)),(.21,.29,.002),p,bevel=0)]
    for t,x,y,s,m in(('MEGA MART RETURNS',0,.115,.0155,r),('ITEM',-.09,.080,.0125,i),('1 REACHER',-.02,.080,.0125,i),('REASON',-.09,.056,.0125,i),('DOES NOT WORK',-.02,.056,.0125,i)): L.append(S.text(t,(x,y,.0022),s,m,(0,0,0),.0001,align='CENTER' if x==0 else 'LEFT'))
    for y in(.070,.046,-.10): L.append(prim('box',V((0,y,.0022)),(.18,.0008,.0004),i,bevel=0))
    return par(e,L)
def inked():
    e=root('ink'); r=mat('StampInk',(.75,.01,.02),.6); L=[S.text('WORKS',(0,-.004,.0024),.052,r,(0,0,0),.0001)]
    for x,y,w,h in((0,.032,.19,.004),(0,-.040,.19,.004),(-.095,-.004,.004,.076),(.095,-.004,.004,.076)): L.append(prim('box',V((x,y,.0024)),(w,h,.0003),r,bevel=0))
    return par(e,L)
def stamp():
    e=root('stamp'); w=mat('StampW',(.30,.12,.04),.35,Coat_Weight=.4); k=mat('GrabBl',(.025,.025,.028),.5); return par(e,[prim('box',V((0,0,.012)),(.20,.082,.024),k,bevel=.004),prim('box',V((0,0,.035)),(.19,.072,.026),w,bevel=.008),prim('cyl',V((0,0,.085)),(.030,.030,.09),w,bevel=.004),prim('sph',V((0,0,.14)),(.052,.052,.046),w,bevel=0)])
PROPS=dict(grabber=grabber,receipt=receipt,wet=sign,scanner=scanner,form=form,ink=inked,stamp=stamp)
def pocket(h,full=True):
    """the breast pocket of his suit, on his left, and what sticks out of it"""
    import cat
    G=h.garments[cat.SUIT][0]; z=h.rig.data.bones['Spine2'].head_local.z+.060; x=.093
    fy=lambda x,z:float((lambda q:q[:,1].min() if len(q) else -.13)(G[(np.abs(G[:,2]-z)<.012)&(np.abs(G[:,0]-x)<.012)]))
    d=mat('PockD',(.012,.012,.016),.8); w=mat('PockW',(.10,.10,.125),.75); P=[]; n=8
    def strip(z0,z1,o,m,nm):
        P=[];F=[]
        for i in range(n+1):
            a=x-.046+.092*i/n; dz=.010*(i/n)
            for zz in(z0,z1): P.append((a,fy(a,zz+dz)-o,zz+dz))
            if i: F.append((2*i-2,2*i,2*i+1,2*i-1))
        me=bpy.data.meshes.new(nm); me.from_pydata(P,[],F); me.materials.append(m); s=me; o_=link(bpy.data.objects.new(nm,me)); q=o_.modifiers.new('s','SOLIDIFY'); q.thickness=.0022; q.offset=0; return o_
    L=[strip(z-.011,z+.011,.0050,w,'welt'),strip(z+.010,z+.0135,.0032,d,'slot')]
    if full:
        p=mat('Paper',(.93,.93,.90),.7); i=mat('RInk',(.05,.05,.07),.6); y=fy(x,z+.02)-.0042; a=math.radians(-9)
        b=prim('box',V((0,0,0)),(.050,.0012,.060),p,bevel=0); b.matrix_world=Matrix.Translation((x-.004,y,z+.016))@Matrix.Rotation(a,4,'Y'); L.append(b)
        for t,dz,s in(('MEGA MART',.021,.0088),('1 REACHER 9.99',.009,.0058)): o=S.text(t,(0,0,0),s,i,(0,0,0),.0001); o.matrix_world=Matrix.Translation((x-.004,y,z+.016))@Matrix.Rotation(a,4,'Y')@Matrix.Translation((0,-.0010,dz))@Matrix.Rotation(pi/2,4,'X'); L.append(o)
    bpy.context.view_layer.update(); h.pock=(x,fy(x,z)-.012,z); h.rigid('Spine2',L,'pocket')
