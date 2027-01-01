"""scenes.py : what stands where in CLEANING HOUSE. h Shrimp Detective in his apron, w Salandra, c Chief Eel, k Mr. Finley's son.
In the house he is on the left and what he shoots is on the right. In the yard he is at the window on the right and the boy is on the left, in the kitchen too, so the bullet always flies to the left there."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import house as H,park as PK
from house import Tr,Rx,Ry,Rz
pi=math.pi
EXPR=dict(calm={},frown=dict(frown=.7),talk=dict(aa=.5),shut=dict(blink=1.),shock=dict(shock=1.2,aa=.35),wide=dict(shock=1.),stern=dict(frown=1.),squint=dict(frown=.9,blink=.30),tired=dict(blink=.45),shout=dict(gape=.7,aa=.8,frown=.8),smile=dict(smile=.8),oh=dict(oo=1.,shock=.8),half=dict(blink=.5),chew=dict(mm=1.,blink=.4))
E=lambda n:EXPR[n] if isinstance(n,str) else n
A_=lambda at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
SIDE=A_((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26); HIP=A_((.24,.02,-.38),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0)); HOLD=A_((.14,.38,-.06),(-.2,.9,.4),(-1,0,0),62); LOW=A_((.10,.40,-.30),(-.4,.8,-.2),(-.4,-.3,.9),40); UPH=A_((.34,.16,.34),(.1,.2,1),(0,1,.1),4,(1,-.2,-.6)); SHOW=A_((.10,.40,.02),(-.2,.6,.8),(-.6,.2,.6),36)
TABLE=A_((.18,.36,-.24),(-.3,1,-.05),(0,0,-1),8); FORK=A_((.10,.36,.04),(-.7,.6,.3),(-.3,.2,.9),50)
def who(s,k,kind,at,yaw,look=None,f='calm',R=SIDE,L=SIDE,aim=None,ext=.50,gun=0,**kw):
    left=kw.pop('hand','Right')=='Left'; to=s.aim(aim,ext,S='Left' if left else 'Right') if aim else None      # hand: the one that holds the revolver
    a=s.stand(k,kind,at,yaw,look=look or (at[0]+3*math.sin(math.radians(yaw)),at[1]-3*math.cos(math.radians(yaw)),1.55),R=to if aim and not left else R,L=to if aim and left else L,face=E(f),**kw)
    if aim or gun: s.shoot(k,'Left' if left else 'Right')
    return a
def h_(s,at,yaw,kind='husband',**k): return who(s,'h',kind,at,yaw,**k)
def w_(s,at,yaw,**k): return who(s,'w','salandra',at,yaw,**k)
def c_(s,at,yaw,**k): return who(s,'c','moray',at,yaw,**k)
def held(s,k,side='Right',off=(0,0,0),turn=0,tilt=0):
    """a place in somebody's fist, upright, its front the way they face. off: out to their left, back, up"""
    a=s.A[k]; q=Rz(a.d['yaw']); return Tr(a.grip(side,0).translation+q.to_3x3()@V(off))@q@Rz(turn)@Rx(tilt)
BLANK=None
def light(s,k=1.):
    s.lamp((-1.5,-3.2,2.6),(-.5,1,.8),70*k,2.); s.lamp((2.5,-2.5,2.6),(1,1,.8),45*k,2.)
def room(*G,bump=0,rug={},cab=1,vase=1,st=1,clock=(10,0),pic=1,table=0,jar=1,sides='blr',ceil=1,door=0.,ends=0):
    def fn(s):
        H.shellroom(sides,ceil,door); light(s)
        if rug is not None: H.rug(**{**dict(bump=bump,ends=ends),**rug})
        if cab: H.cabinet()
        if vase: H.vase()
        if cab and jar: H.jar(Tr((-2.08,1.88,H.CZ)),gun=max(0,jar-1))
        if clock: H.clock(h=clock[0],mi=clock[1])
        if pic: H.picture(-3.05,1.85,.52,.66); H.picture(2.75,1.85,.70,.54)
        if st: H.stand(s=s)
        if table: H.table(); [H.chair(a,y) for a,y in CHAIRS]
        for g in G: g(s)
    return fn
def kit(*G,**k):
    def fn(s):
        H.kitchen(**k); s.lamp((-.5,-3.,2.7),(0,.5,.9),70,2.)
        for g in G: g(s)
    return fn
def yard(*G,**k):
    def fn(s):
        H.yard(**k); [g(s) for g in G]
    return fn
def front(*G):
    def fn(s): H.drive(); [g(s) for g in G]
    return fn
def hatin(k='h',side='Left',off=(0,-.02,.02),tilt=(0,0,0),K=1.05):
    """his hat in his hand"""
    def g(s): p=held(s,k,side,off).translation; H.fedora(tuple(p),tilt,K); s.PT['hat']=tuple(p)
    return g
def mirror(s,x,y,w=.86,h=1.86,z=.10):
    """a standing mirror across the room at y, its glass w x h: call reflect() once the camera stands"""
    s.glass=(x-w/2,x+w/2,z,z+h,y); a,b,c,d=s.glass[:4]
    for u,v in((a,b),): H.cube(((u+v)/2,y,c-.04),(w+.16,.05,.08),'HsWood','mframe',bevel=.01); H.cube(((u+v)/2,y,d+.04),(w+.16,.05,.08),'HsWood','mframe',bevel=.01)
    for u in(a-.04,b+.04): H.cube((u,y,(c+d)/2),(.08,.05,h+.16),'HsWood','mframe',bevel=.01); H.cube((u,y,.03),(.09,.46,.06),'HsWood','mfoot',bevel=.01)
def reflect(bpy,R):
    """a mirrored copy of him behind the glass, cut to what the camera sees through the frame, on plain white"""
    import bmesh; s=R.S; a,b,c,d,y=s.glass; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); E_=R.sc.camera.matrix_world.translation.copy(); K=[V(q) for q in((a,y,c),(b,y,c),(b,y,d),(a,y,d))]; mid=V(((a+b)/2,y,(c+d)/2)); N=[]
    for i in range(4):
        n=(K[i]-E_).cross(K[(i+1)%4]-E_).normalized(); N.append(n if n.dot(mid-E_)>0 else -n)
    Q=Tr((0,y,0))@Matrix.Diagonal((1,-1,1,1))@Tr((0,-y,0)); n_=0
    for o in list(s.A['h'].p.parts.values())+[o for o in bpy.data.objects if o.name.startswith(('badgehat','revolver'))]:
        if o.hide_render or o.type not in('MESH','CURVE'): continue
        for m_ in o.modifiers:
            if m_.type=='SUBSURF': m_.levels=min(2,m_.render_levels)
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg)
        if not len(me.polygons): continue
        me.transform(Q@e.matrix_world); me.flip_normals(); bm=bmesh.new(); bm.from_mesh(me)
        for n in N: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=E_,plane_no=n,clear_inner=True)
        bm.to_mesh(me); bm.free()
        if len(me.polygons): bpy.context.scene.collection.objects.link(bpy.data.objects.new(o.name+'_refl',me)); n_+=1
    f=lambda p:E_+(p-E_)*((2.12-E_.y)/(p.y-E_.y)); H.quad([f(p) for p in K],'PkPaper','mglass'); print('reflected',n_,'parts')
CHAIRS=[((H.TAB[0]-.86,H.TAB[1]),90),((H.TAB[0]+.86,H.TAB[1]),-90),((H.TAB[0],H.TAB[1]+.86),0)]
def on(fn,*a,**k): return lambda s:fn(s,*a,**k)
