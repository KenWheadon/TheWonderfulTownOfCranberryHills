"""MUSTARD FIXES IT: the hot dog stand by day, the six foot dog, the squeeze bottle and the vendor's folded hat."""
import bpy, math
from mathutils import Vector, Matrix
import opinion as O, noir as N, base, pizza as PZ, gear as G
from base import box, boxes, mesh, tube, lathe
from setpieces import text
M_=O.M_; V=Vector; pi=math.pi
BUN=V((2.35,.05,0)); BT=.80          # the six foot dog: middle, table top
WHEEL=[]; CART=[]
def vendor(d):
    h=O.vendor(); PZ.brows(h,M_('Brow',(.05,.022,.010),.6)); return h
def mustard_yellow(): return M_('Mustard2',(.90,.55,.008),.22,Coat_Weight=.6)
def bread():
    import food as FD
    return FD.noisy('BigBun',[(.3,(.60,.27,.07)),(.7,(.80,.47,.16))],6,.55,.2,.004,3,Subsurface_Weight=.15,Subsurface_Scale=.02)
def sph(at,r,m,name):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=at); o=bpy.context.object; o.scale=r; o.data.materials.append(m); o.data.shade_smooth(); o.name=name; return o
def cart():
    before=set(bpy.data.objects); O.cart(); new=[o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
    T=Matrix.Translation(-O.CT+V((0,0,0)))
    for o in new:
        if o.parent is None: o.matrix_world=T@o.matrix_world
    bpy.context.view_layer.update(); CART[:]=[o for o in new if o.parent is None]
    for o in new:
        if o.type=='LIGHT': continue
        P=[o.matrix_world@V(c) for c in o.bound_box]; hi=max(p.z for p in P); c=sum(P,V())/8
        if hi>1.8: o.location.x+=.75          # the umbrella, out of the way of his face
        elif c.z<.3 and abs(c.x)>.25 and hi<.5: WHEEL.append(o)
def flat(k):
    """k=1: the left tyre is squashed on the pavement"""
    import opinion as O
    w=sorted([o for o in WHEEL if o.matrix_world.translation.x<0],key=lambda o:o.name)
    if not k: return
    bpy.context.view_layer.update(); R=Matrix.Translation((.48,0,.225))@Matrix.Rotation(-.13,4,'Y')@Matrix.Translation((-.48,0,-.225))
    for o in CART:
        if o not in WHEEL: o.matrix_world=R@o.matrix_world
    for o in w:
        c=o.matrix_world.translation.copy(); S=Matrix.Translation((c.x,c.y,.0))@Matrix.Diagonal((1.25,1,.55,1))@Matrix.Translation((-c.x,-c.y,0)); o.matrix_world=S@o.matrix_world
def street(res,spp):
    base.stage(res,spp); N.night((.32,.55,.90),.85); WHEEL.clear()
    box((-9,-9,-.05),(9,2.4,0),M_('Walk',(.30,.29,.27),.85),'walk')
    for i in range(-9,10): box((i-.006,-9,0),(i+.006,2.4,.001),M_('Seam',(.12,.12,.11),.9),'seam')
    box((-9,2.4,0),(9,2.6,4.6),M_('BrickW',(.40,.13,.075),.85),'wall')
    for z in [i*.16 for i in range(2,28)]: box((-9,2.392,z),(9,2.4,z+.012),M_('Mortar',(.55,.45,.38),.9),'mortar')
    gl=M_('WinB',(.05,.10,.16),.08,.3); fr=M_('WinF',(.82,.78,.68),.6)
    for x in (-4.6,-2.4,2.6,4.8):
        box((x-.62,2.34,1.25),(x+.62,2.40,2.75),fr,'wf'); box((x-.54,2.33,1.33),(x+.54,2.345,2.67),gl,'wg')
    sun=bpy.data.lights.new('Sun','SUN'); sun.energy=2.2; sun.color=(1,.88,.70); sun.angle=.05; o=bpy.data.objects.new('Sun',sun); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.radians(48),0,math.radians(-28))
    G.area((-.3,-2.6,2.2),(.3,.3,1.2),2.0,30,(1,.90,.78))
    cart()
    # the six foot dog on its own table
    x,y,_=BUN; red=M_('ClothR',(.60,.025,.02),.8); wh=M_('ClothW',(.85,.84,.80),.8)
    box((x-1.15,y-.34,0),(x+1.15,y+.34,BT-.02),wh,'table',.01)
    for i in range(12): box((x-1.15+i*.2,y-.345,0),(x-1.05+i*.2,y-.34,BT-.02),red,'stripe')
    box((x-1.19,y-.38,BT-.02),(x+1.19,y+.38,BT),red,'ttop',.004)
    b=bread(); sph((x,y-.21,BT+.075),(1.14,.14,.11),b,'bunfront'); sph((x,y+.24,BT+.13),(1.14,.14,.17),b,'bunback'); sph((x,y+.01,BT+.02),(1.10,.24,.05),b,'bunbase')
    box((x-.62,y-.372,.33),(x+.62,y-.345,.62),M_('SignB',(.92,.66,.10),.5),'sign',.01); text('SIX FOOT DOG',(x,y-.376,.43),.135,red,(90,0,0),.003)
def bottle(scale=1.9):
    y=mustard_yellow(); o=lathe([(.0,0),(.030,0),(.032,.006),(.032,.115),(.026,.128),(.018,.132),(.016,.140),(.005,.180),(.0,.181)],y,28,'mbottle'); o.scale=(scale,)*3; return o
def aim(o,at,to):
    o.location=at; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(V(to)-V(at)).to_track_quat('Z','Y')
def stream(a,b,arc=.10,r=.014):
    a,b=V(a),V(b); P=[tuple(a.lerp(b,i/24)+V((.008*math.sin(i*1.7),0,arc*math.sin(pi*i/24)))) for i in range(25)]
    o=tube(P,r,mustard_yellow(),10,'stream'); sph(b,(.05,.05,.022),mustard_yellow(),'blob'); return o
def folded_hat():
    w=M_('PaperHatV',(.90,.89,.85),.8); rd=M_('HatStripeV',(.65,.02,.02),.7); n=48
    a=lathe([(.11,0),(.112,.02),(.11,.04),(.09,.085),(0,.095)],w,n,'vhat',cap=False); a.scale=(.80,1.2,1); s=lathe([(.114,.018),(.114,.036)],rd,n,'vstripe',cap=False); s.parent=a; return a
def book(res,spp):
    PZ.paper_hat=folded_hat; PZ.book(res,spp); b=bottle(1.9); b.location=(.68,.12,0)
def smear(shrimp_at,z):
    """the stripe of mustard down his coat"""
    x,y=shrimp_at; P=[(x+.035*math.sin(i*1.9),y-.175,z-i*.028) for i in range(14)]; tube(P,.013,mustard_yellow(),10,'smear')
def noodle(fr,T):
    """one noodle of him, creeping up to the bottle"""
    P=[(.52,-.22,.14),(.60,-.22,.30),(.70,-.14,.40),(.76,.02,.40),(.72,.10,.35)]; M=M_('Noodle',(.85,.66,.30),.35); n=len(P)-1
    for i in range(n):
        o=tube([P[i],P[i+1]],.013,M,8,'noodle')
        for f in fr: o.hide_render=T(f)<.35+.22*i; o.keyframe_insert('hide_render',frame=f)
def popper(fr,T,key,t0):
    """the flat tyre pops back round at t0, and the cart hops"""
    L=[o for o in CART if o.type!='LIGHT']; bpy.context.view_layer.update(); M0={o:o.matrix_world.copy() for o in L}
    flat(1); bpy.context.view_layer.update(); M1={o:o.matrix_world.copy() for o in L}
    for f in fr:
        t=T(f)-t0; u=0 if t<0 else 1-math.exp(-t*14)*math.cos(t*26); hop=.16*math.sin(pi*min(1,max(0,t/.28)))
        for o in L:
            a,b,c=M1[o].decompose(); d,e,g=M0[o].decompose()
            key(o,Matrix.LocRotScale(a.lerp(d,u)+V((0,0,hop)),b.slerp(e,min(1,max(0,u))),c.lerp(g,u)),f)
def stripe(fr,T,t0,t1):
    """mustard zigzagging down the six foot dog while we watch"""
    P=[(1.75+i*.06,-.02+(.07 if i%2 else -.07),BT+.37) for i in range(19)]
    for i in range(18):
        o=tube([P[i],P[i+1]],.022,mustard_yellow(),10,'stripe')
        for f in fr: o.hide_render=T(f)<t0+(t1-t0)*i/18; o.keyframe_insert('hide_render',frame=f)
