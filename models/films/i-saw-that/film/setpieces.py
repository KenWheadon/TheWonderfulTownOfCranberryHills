"""The grocery store, parking lot, carts, corral, cars and $100 bill."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
DL='/home/claude/w/i-saw-that/dl/'; HERE=os.path.dirname(os.path.abspath(__file__))
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mat(name,col=(.8,.8,.8),rough=.5,metal=0.,emit=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    for a,v in k.items(): p.inputs[a.replace('_',' ')].default_value=v
    return m
def texmat(name,folder,size,tint=(1,1,1),rough=1.,bump=1.):
    m=mat(name); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3
    L.new(g.outputs['Position'],mp.inputs[0]); 
    def im(f,data):
        n=N.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(DL+folder+'/'+f,check_existing=True); n.projection='BOX'; n.projection_blend=.1
        if data: n.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],n.inputs[0]); return n
    d=im('Diffuse.jpg',0); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1)
    L.new(d.outputs[0],mx.inputs[6])
    # large soft stains break up the repeat
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.35; n.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n.inputs[0])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.72; r.inputs[4].default_value=1.12; L.new(n.outputs[0],r.inputs[0])
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(mx.outputs[2],m2.inputs[6]); L.new(r.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],p.inputs['Base Color'])
    ro=im('Rough.jpg',1); L.new(ro.outputs[0],p.inputs['Roughness']); 
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5*bump; b.inputs['Distance'].default_value=.01; bw=N.new('ShaderNodeRGBToBW'); L.new(d.outputs[0],bw.inputs[0]); L.new(bw.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    return m
def box(lo,hi,m,name='box',bevel=0):
    lo,hi=Vector(lo),Vector(hi); v=[(x,y,z) for x in(lo.x,hi.x) for y in(lo.y,hi.y) for z in(lo.z,hi.z)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m); o=link(bpy.data.objects.new(name,me))
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2
    return o
def boxes(items,name):
    """many boxes in one mesh; items = (lo,hi,material index)"""
    v=[];f=[];mi=[]
    for lo,hi,k in items:
        i=len(v); v+=[(x,y,z) for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]
        f+=[tuple(i+q for q in s) for s in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]; mi+=[k]*6
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.polygons.foreach_set('material_index',mi); return link(bpy.data.objects.new(name,me))
FONT='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def text(s,at,size,m,rot=(90,0,0),depth=.0,font='ExtraBold',align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=depth; c.align_x=align; c.align_y='CENTER'; c.font=bpy.data.fonts.load(FONT%font,check_existing=True); c.materials.append(m)
    o=link(bpy.data.objects.new('t',c)); o.location=at; o.rotation_euler=[math.radians(a) for a in rot]; return o
def curves(paths,r,m,name,res=2):
    """paths: list of (points, closed). Round-cornered tubes turned into one mesh."""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    for pts,cl in paths:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cl
        for p,q in zip(s.points,pts): p.co=(*q,1)
    o=link(bpy.data.objects.new(name,c)); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); me.shade_smooth(); return me
def rnd(pts,r=.04,n=5,closed=False):
    """rounds the corners of a polyline"""
    P=[Vector(p) for p in pts]; out=[]; N=len(P)
    for i,p in enumerate(P):
        if not closed and i in(0,N-1): out.append(p); continue
        a=(P[i-1]-p); b=(P[(i+1)%N]-p); k=min(r,a.length*.45,b.length*.45); a=p+a.normalized()*k; b=p+b.normalized()*k
        for j in range(n+1): t=j/n; out.append(a*(1-t)**2+p*2*t*(1-t)+b*t*t)
    return out

HANDLE_Y,HANDLE_Z=0.0,1.02
class CartKit:
    """A wire shopping cart, facing +Y with its handle at the origin. Meshes are shared by every cart."""
    def __init__(s):
        chrome=mat('Chrome',(.62,.63,.65),.22,1.); red=mat('Handle',(.62,.03,.03),.35); rub=mat('Rubber',(.03,.03,.032),.6); grey=mat('Plastic',(.33,.34,.36),.45); s.red=red
        yb,yf=.06,.92; wb,wf=.275,.205; zt0,zt1=.985,.90; zb0,zb1=.50,.58
        def P(u,side,top): # u 0 back .. 1 front
            y=yb+(yf-yb)*u-(0 if top else .06*u); w=(wb+(wf-wb)*u)*(1 if top else .86); z=(zt0+(zt1-zt0)*u) if top else (zb0+(zb1-zb0)*u); return Vector((side*w,y,z))
        big=[(rnd([P(0,-1,1),P(1,-1,1),P(1,1,1),P(0,1,1)],.07,6,True),True),(rnd([P(0,-1,0),P(1,-1,0),P(1,1,0),P(0,1,0)],.05,5,True),True)]
        for sd in(-1,1):
            big.append((rnd([(sd*.27,-.0,1.02),(sd*.272,.06,.99),(sd*.255,.10,.50),(sd*.235,.03,.20),(sd*.235,.03,.155)],.06),False))
            big.append((rnd([(sd*.235,.03,.20),(sd*.165,.86,.215),(sd*.165,.86,.155)],.04),False))
            big.append((rnd([(sd*.232,.07,.215),(sd*.24,.12,.50)],.03),False))
        big.append(([( -.235,.03,.2),(.235,.03,.2)],False)); big.append(([(-.165,.86,.215),(.165,.86,.215)],False))
        thin=[]
        for k in range(1,19):
            u=k/19
            for sd in(-1,1): thin.append(([P(u,sd,1),P(u,sd,0)],False))
            thin.append(([P(u,-1,0),P(u,1,0)],False))
        for k in range(1,10):
            t=k/10; q=lambda u,top: P(u,-1,top).lerp(P(u,1,top),t)
            thin.append(([q(1,1),q(1,0)],False)); thin.append(([q(0,1)-Vector((0,0,.0)),q(0,0)],False)); thin.append(([q(0,0),q(1,0)],False))
            thin.append(([Vector((-.21+.42*t,.05,.205)),Vector((-.15+.30*t,.85,.22))],False))
        for z in(.2,.4,.6,.8):
            c=[P(0,-1,1).lerp(P(0,-1,0),z),P(1,-1,1).lerp(P(1,-1,0),z),P(1,1,1).lerp(P(1,1,0),z),P(0,1,1).lerp(P(0,1,0),z)]; thin.append((rnd(c,.05,4,True),True))
        s.parts=[curves(big,.0095,chrome,'cartframe',2),curves(thin,.0026,chrome,'cartwire',1),curves([([(-.262,0,1.02),(.262,0,1.02)],False)],.0155,red,'handle',4)]
        # child seat flap, handle sign, casters
        o=boxes([((-.235,.075,.80),(.235,.085,.955),0),((-.10,-.012,1.034),(.10,.014,1.05),1)]+[((x-.006,y-.02+dy,.07),(x+.006,y+.02+dy,.155),2) for sx,y,w in((1,.03,.235),(-1,.03,.235),(1,.86,.165),(-1,.86,.165)) for dx,dy in((-.018,0),(.018,0)) for x in(sx*w+dx,)],'cartbits')
        for m in(red,red,chrome): o.data.materials.append(m)
        s.parts.append(o.data); bpy.data.objects.remove(o)
        bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=.026,vertices=28,rotation=(0,math.pi/2,0)); w=bpy.context.object; bpy.ops.object.transform_apply(rotation=True); bv=w.modifiers.new('b','BEVEL'); bv.width=.006; bv.segments=2
        s.wheel=bpy.data.meshes.new_from_object(w.evaluated_get(bpy.context.evaluated_depsgraph_get())); s.wheel.materials.append(rub); s.wheel.shade_smooth(); bpy.data.objects.remove(w)
    def make(s,at=(0,0),turn=0,z=0):
        """returns (empty, wheels)"""
        e=link(bpy.data.objects.new('Cart',None)); e.location=(*at,z); e.rotation_euler=(0,0,math.radians(turn))
        for m in s.parts: link(bpy.data.objects.new('cart',m)).parent=e
        wh=[]
        for x,y in((.235,.03),(-.235,.03),(.165,.86),(-.165,.86)):
            w=link(bpy.data.objects.new('wheel',s.wheel)); w.parent=e; w.location=(x,y,.064); wh.append(w)
        return e,wh

def imported(path,at,turn=0,scale=1,keep=None):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new=[o for o in bpy.data.objects if o not in b]; e=link(bpy.data.objects.new('imp',None))
    for o in new:
        if o.parent is None: o.parent=e
    e.location=at; e.rotation_euler=(0,0,math.radians(turn)); e.scale=(scale,)*3; return e,new
def copy_of(new,at,turn=0,scale=1,swap=None):
    """linked copy of an imported group"""
    e=link(bpy.data.objects.new('copy',None)); mp={}
    for o in new:
        c=o.copy(); link(c); mp[o]=c
        if swap and o.type=='MESH' and any(m and m.name in swap for m in o.data.materials):
            c.data=o.data.copy()
            for i,m in enumerate(c.data.materials):
                if m and m.name in swap: c.data.materials[i]=swap[m.name]
    for o,c in mp.items():
        c.parent=mp.get(o.parent,e); c.matrix_parent_inverse=o.matrix_parent_inverse.copy() if o.parent in mp else Matrix()
    e.location=at; e.rotation_euler=(0,0,math.radians(turn)); e.scale=(scale,)*3; return e

CAR_X,CORRAL_X=-8.4,5.4; SLOT=2.8
def lot(cars=True):
    asph=texmat('Asphalt','clean_asphalt',3.2,(1.02,.98,.94)); walk=texmat('Walk','concrete_pavement',2.6,(1.05,1.02,.98)); 
    white=mat('Paint',(.72,.72,.69),.65); yellow=mat('YellowPaint',(.78,.50,.05),.6)
    def flat(x0,y0,x1,y1,z,m):
        me=bpy.data.meshes.new('flat'); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); me.materials.append(m); return link(bpy.data.objects.new('flat',me))
    flat(-60,-60,60,10.6,0,asph); box((-60,10.6,-.1),(60,40,.012),walk)
    for t in(white,):   # worn paint
        N,L=t.node_tree.nodes,t.node_tree.links; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; g=N.new('ShaderNodeNewGeometry'); L.new(g.outputs['Position'],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.27; r.inputs[2].default_value=.42; L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Alpha'])
    for i in range(-9,10):
        x=i*SLOT+1.2
        flat(x-.05,-2.6,x+.05,2.9,.004,white); flat(x-.05,-15.5,x+.05,-10,.004,white)
    for i in range(9): flat(-1.9+i*.45,4.2,-1.68+i*.45,10.1,.004,white)      # crossing in front of the doors
    flat(-60,10.42,60,10.6,.02,yellow)
def facade():
    brick=texmat('Brick','red_brick',2.2,(.95,.9,.88)); cream=texmat('Cream','brushed_concrete',4,(2.6,2.4,2.0),bump=.4); dark=mat('Frame',(.045,.05,.055),.35,.6); green=mat('Green',(.035,.17,.11),.45); lit=mat('Letters',(1,.93,.78),.4,emit=2.2); lit.cycles.emission_sampling='NONE'
    Y=14.; W=17; H=6.2
    glass=mat('Glass',(.85,.93,.92),.02,Alpha=.16,Specular_IOR_Level=.9)
    box((-W,Y,0),(-9.6,Y+.4,H),brick); box((9.6,Y,0),(W,Y+.4,H),brick); box((-9.6,Y,3.3),(9.6,Y+.4,H),cream); box((-W-.1,Y-.12,H),(W+.1,Y+.5,H+.25),dark)
    box((-3.2,Y-.35,3.25),(3.2,Y+.1,H+.9),green,bevel=.03)
    text('MANE STREET',(0,Y-.40,5.75),.92,lit,depth=.04); text('M A R K E T',(0,Y-.40,4.75),.62,lit,depth=.04)
    text('OPEN 24 HOURS',(0,Y-.37,3.95),.26,lit,font='SemiBold')
    for sx in(-1,1):   # striped awnings
        for k in range(16):
            x0=sx*3.3+sx*k*.4; me=bpy.data.meshes.new('awn'); a,b=sorted((x0,x0+sx*.4)); me.from_pydata([(a,Y,3.45),(b,Y,3.45),(b,Y-1.3,2.85),(a,Y-1.3,2.85),(a,Y-1.3,2.62),(b,Y-1.3,2.62)],[],[(0,1,2,3),(3,2,5,4)]); me.materials.append(green if k%2 else cream); link(bpy.data.objects.new('awn',me))
        for a,b in((1.75,5.4),(5.4,9.6)):
            a,b=sorted((sx*a,sx*b)); box((a,Y+.12,.5),(b,Y+.14,3.3),glass); box((a,Y,0),(b,Y+.3,.5),brick)
            for x in(a,(a+b)/2,b): box((x-.035,Y+.05,.5),(x+.035,Y+.2,3.3),dark)
        px=sx*3.9; box((px-.85,Y+.07,1.25),(px+.85,Y+.10,2.45),mat('Poster',(.93,.90,.80) if sx<0 else (.93,.45,.07),.6)); pc=mat('PosterInk',(.45,.03,.02) if sx<0 else (.98,.95,.86),.6)
        text('FRESH APPLES' if sx<0 else 'CARROTS',(px,Y+.06,2.18),.19,pc); text('99¢' if sx<0 else '2 FOR $1',(px,Y+.06,1.72),.62 if sx<0 else .36,pc)
    box((-1.8,Y+.0,2.75),(1.8,Y+.3,3.3),dark); 
    for x in(-1.78,1.78): box((x-.05,Y,0),(x+.05,Y+.3,2.8),dark)
    text('ENTER',(0,Y-.03,2.98),.2,lit,font='SemiBold')
    doors=[]
    for sx in(-1,1):
        e=link(bpy.data.objects.new('door',None)); 
        x0,x1=sorted((0,sx*1.72))
        for o in(box((x0,Y+.16,.05),(x1,Y+.17,2.72),glass),*(box((x-.03,Y+.13,.02),(x+.03,Y+.20,2.74),dark) for x in(x0+.03,x1-.03)),box((x0,Y+.13,2.66),(x1,Y+.2,2.74),dark),box((x0,Y+.13,.02),(x1,Y+.2,.14),dark)): o.parent=e
        doors.append(e)
    # interior: ceiling lights, shelves full of coloured goods
    inner=mat('Inner',(.62,.60,.56),.7,emit=.55); inner.cycles.emission_sampling='NONE'; shelf=mat('Shelf',(.55,.55,.53),.5); tile=mat('Tile',(.55,.53,.50),.18)
    box((-W,Y+13,0),(W,Y+13.2,4),inner); box((-W,Y+.4,3.9),(W,Y+13,4.0),inner); box((-W,Y+.4,.012),(W,Y+13,.016),tile); box((-W,Y+.4,0),(-W+.1,Y+13,4),inner); box((W-.1,Y+.4,0),(W,Y+13,4),inner)
    tube=mat('Tube',(1,.95,.86),.5,emit=9); tube.cycles.emission_sampling='NONE'; boxes([((x-.1,Y+1+k*2.6,3.8),(x+.1,Y+3+k*2.6,3.86),0) for x in range(-14,15,4) for k in range(5)],'tubes').data.materials.append(tube)
    r=random.Random(4); cols=[(.65,.08,.06),(.80,.45,.04),(.12,.35,.12),(.08,.17,.45),(.78,.72,.55),(.55,.12,.30),(.85,.75,.12),(.20,.45,.50)]; it=[]
    for ax in(-13,-10.6,-8.2,-5.8,-3.4,3.4,5.8,8.2,10.6,13):
        it.append(((ax-.03,Y+2.2,0),(ax+.03,Y+11,1.9),8))
        for lv in range(5):
            z=.12+lv*.38; it.append(((ax-.42,Y+2.2,z-.03),(ax+.42,Y+11,z),8)); 
            for sd in(-1,1):
                y=Y+2.25
                while y<Y+10.9:
                    w=r.uniform(.08,.2); c=r.randrange(8)
                    for _ in range(r.randrange(1,4)):
                        h=r.uniform(.18,.31); it.append(((ax+min(sd*.12,sd*.4),y,z),(ax+max(sd*.12,sd*.4),y+w*.92,z+h),c)); y+=w
        for k in range(7): z=.12+(k//3)*.38; it.append(((ax-.38+(k%3)*.26,Y+1.9,z),(ax-.16+(k%3)*.26,Y+2.2,z+.28),r.randrange(8)))
    o=boxes(it,'goods')
    for i,c in enumerate(cols): o.data.materials.append(mat(f'goods{i}',c,.45))
    o.data.materials.append(shelf)
    return doors
def dressing():
    e,n=imported(DL+'planter_box_01/planter_box_01.gltf',(-6.5,13.1,.012),0,1.5); 
    for x in(-4.0,4.0,6.5): copy_of(n,(x,13.1,.012),0,1.5)
    s,sn=imported(DL+'shrub_03/shrub_03.gltf',(-6.9,13.1,.5),20,1.8)
    k=0
    for x in(-6.3,-4.4,-3.8,3.7,4.3,6.2,6.8): k+=1; copy_of([o for o in sn],(x,13.1,.5),k*70,1.8)
    imported(DL+'metal_trash_can/metal_trash_can.gltf',(2.5,13.2,.012))
    bol=mat('Bollard',(.80,.55,.04),.45)
    for x in(-3.0,-2.3,2.3,3.0):
        bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=1.0,location=(x,10.95,.5),vertices=24); o=bpy.context.object; o.data.materials.append(bol); o.data.shade_smooth(); b=o.modifiers.new('b','BEVEL'); b.width=.03; b.segments=3
def cars():
    e,n=imported(DL+'car.glb',(CAR_X,.45,.159),0,.93)   # nose towards the camera side is -Y in the file
    e.rotation_euler=(0,0,math.pi)
    names={m.name for o in n if o.type=='MESH' for m in o.data.materials if m}; paint=[m for m in names if 'aint' in m or 'ody' in m or 'Car' in m]; None
    def paintjob(c,i): return {p:mat(f'paint{i}{p}',c,.28,.35,Coat_Weight=1.) for p in names if p in PAINT}
    for i,(x,y,t,c) in enumerate([(CAR_X-SLOT,.3,180,(.55,.56,.58)),(CAR_X-3*SLOT,.6,180,(.02,.03,.05)),(CORRAL_X+2*SLOT,.4,180,(.05,.13,.30)),(CORRAL_X+3*SLOT+.05,.4,0,(.70,.68,.62)),(-7,-12.6,0,(.03,.18,.13)),(4.2,-12.8,0,(.5,.5,.52)),(12.6,-12.7,180,(.35,.03,.03))]):
        copy_of(n,(x,y,.159),t,.93,paintjob(c,i))
PAINT={'Paint 1 Carmine','Paint 2 Carmine'}
def corral(kit,skip_last=False):
    """open end towards -Y; four carts already nested inside"""
    x=CORRAL_X; m=mat('CorralSteel',(.45,.47,.48),.35,.9); blue=mat('CorralBlue',(.02,.13,.42),.4); w=.62; y0,y1=-2.3,2.5; P=[]
    for sx in(-1,1):
        for z in(.35,.95): P.append((rnd([(x+sx*w,y0,z),(x+sx*w,y1,z),(x,y1,z)],.15),False))
        for y in(y0,y0+1.6,y0+3.2,y1-.1): P.append(([(x+sx*w,y,0),(x+sx*w,y,.95)],False))
        P.append((rnd([(x+sx*w,y0,.95),(x+sx*w,y0,2.55),(x,y0,2.55)],.12),False))
    link(bpy.data.objects.new('corral',curves(P,.026,m,'corral',3)))
    box((x-.56,y0-.025,1.98),(x+.56,y0+.025,2.48),blue,bevel=.01)
    wt=mat('SignWhite',(.85,.85,.83),.5,emit=.15)
    for y,r in((y0-.03,(90,0,0)),(y0+.03,(90,0,180))): text('CART',(x,y,2.33),.21,wt,r); text('RETURN',(x,y,2.12),.21,wt,r)
    xs=x-w; link(bpy.data.objects.new('corral2',curves([(rnd([(xs,y0+1.6,.95),(xs,y0+1.6,2.55),(xs,y0,2.55)],.12),False)],.026,m,'corral2',3)))
    box((xs-.025,y0+.12,1.98),(xs+.025,y0+1.48,2.48),blue,bevel=.01); text('CART',(xs-.03,y0+.8,2.33),.21,wt,(90,0,-90)); text('RETURN',(xs-.03,y0+.8,2.12),.21,wt,(90,0,-90))
    for k in range(5): kit.make((x,1.35-k*.27),0)
    return 1.35-5*.27   # handle position for the next cart
def bill_image():
    p=HERE+'/bill.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1200,510),(206,216,190)); d=ImageDraw.Draw(im); g=(38,78,52); f=lambda n,w='ExtraBold':ImageFont.truetype(FONT%w,n)
    d.rectangle((14,14,1185,495),outline=g,width=8); d.rectangle((32,32,1167,477),outline=g,width=2)
    for k in range(46): d.arc((420-k*9,-60-k*4,780+k*9,570+k*4),0,360,fill=(180,197,168),width=1)
    d.ellipse((450,85,750,425),fill=(188,203,175),outline=g,width=6)
    # simple unicorn head
    q=[(560,400),(575,300),(555,262),(505,300),(488,280),(545,195),(590,165),(598,140),(612,165),(660,200),(690,280),(700,400)]; d.polygon(q,fill=g); d.polygon([(566,178),(584,166),(528,98)],fill=(170,125,30)); d.ellipse((566,205,578,217),fill=(206,216,190))
    for x,y,s in((60,48,110),(960,48,110),(60,355,110),(960,355,110)): d.text((x,y),'100',font=f(s),fill=g)
    d.text((600,455),'ONE HUNDRED DOLLARS',font=f(34),fill=g,anchor='mm'); d.text((600,58),'BANK OF MANE STREET',font=f(34),fill=g,anchor='mm'); d.text((250,255),'GOOD\nDEED',font=f(50),fill=(150,60,40),anchor='mm',align='center'); d.text((950,255),'$100',font=f(78),fill=(150,110,25),anchor='mm')
    im.save(p); return p
def bill(w=.235,h=.10):
    """origin at one short edge, extends along +X"""
    nx,ny=16,6; v=[((i/nx)*w,(j/ny-.5)*h,.012*math.sin(i/nx*4.4)+.004*math.sin(j)) for i in range(nx+1) for j in range(ny+1)]; f=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
    me=bpy.data.meshes.new('bill'); me.from_pydata(v,[],f); uv=me.uv_layers.new()
    for l,lp in zip(uv.data,me.loops): i,j=divmod(lp.vertex_index,ny+1); l.uv=(i/nx,j/ny)
    me.shade_smooth(); m=mat('Bill',(1,1,1),.7); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(bill_image()); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); return link(bpy.data.objects.new('Bill',me))
SUN_DIR=Vector((-.62,-.56,.60)).normalized()
def daylight():
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links
    i=bpy.data.images.load(DL+'wide_street_01.hdr'); a=np.empty(i.size[0]*i.size[1]*4,np.float32); i.pixels.foreach_get(a); np.clip(a,0,6,out=a); j=bpy.data.images.new('sky',*i.size,float_buffer=True); j.pixels.foreach_set(a); j.pack()
    e=N.new('ShaderNodeTexEnvironment'); e.image=j; mp=N.new('ShaderNodeMapping'); c=N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2]=math.atan2(.59,-.81)-math.atan2(SUN_DIR.y,SUN_DIR.x)
    L.new(c.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); L.new(e.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=1.0
    s=bpy.data.lights.new('Sun','SUN'); s.energy=5.; s.color=(1,.90,.76); s.angle=math.radians(.7); o=link(bpy.data.objects.new('Sun',s)); o.rotation_euler=SUN_DIR.to_track_quat('Z','Y').to_euler()
