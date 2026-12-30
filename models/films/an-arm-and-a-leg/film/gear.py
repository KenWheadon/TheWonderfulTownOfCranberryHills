"""The POCKETMAX: a handheld the size of a television, its rubber neck strap, the X-ray spine, and the living room."""
import bpy, math, os, random
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
import props as K, kitset as KS, setpieces as S
V=Vector; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; SW,SH_=.90,.51; HW=.60   # screen size, half width of the whole thing
GAME=[]
def screen_mat(power=2.2):
    m=mat('Screen',(.01,.01,.01),.12); t=m.node_tree; p=t.nodes['Principled BSDF']; n=t.nodes.new('ShaderNodeTexImage'); n.name='game'; n.interpolation='Closest'
    GAME[:]=[bpy.data.images.load(f'{HERE}gen/game/{i:02d}.png',check_existing=True) for i in range(48)]; n.image=GAME[0]; t.links.new(n.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=power; return m
def show(frame): # called before each picture is rendered
    m=bpy.data.materials.get('Screen')
    if m: m.node_tree.nodes['game'].image=GAME[frame%48]
def console():
    """local axes: X width, Y up the screen, Z out of the screen"""
    c=mat('Shell',(.030,.032,.038),.42); g=mat('GripL',(.25,.62,.03),.38); o=mat('GripR',(.95,.20,.02),.38); k=mat('Rubber',(.012,.012,.013),.7); w=mat('Ink',(.85,.86,.88),.5); r=mat('Label',(.90,.70,.02),.5); B=[mat('B%d'%i,q,.3) for i,q in enumerate(((.8,.05,.05),(.9,.6,.02),(.05,.35,.8),(.05,.6,.2)))]
    pi=math.pi; L=[prim('box',V((0,0,-.005)),(.96,.60,.075),c,bevel=.018),prim('box',V((0,0,.034)),(SW+.03,SH_+.03,.006),k,bevel=.002)]
    for sx,m in((1,o),(-1,g)):
        x=sx*.542; L+=[prim('box',V((x,0,-.004)),(.124,.60,.092),m,bevel=.034),prim('box',V((x+sx*.005,-.17,-.055)),(.085,.20,.06),m,bevel=.028)]
        y=.16 if sx<0 else -.06; L+=[prim('cyl',V((x,y,.048)),(.074,.074,.012),k),prim('cyl',V((x,y,.066)),(.030,.030,.035),k),prim('cyl',V((x,y,.086)),(.060,.060,.014),k,bevel=.005)]
        L.append(prim('box',V((x,.302,-.004)),(.085,.022,.05),k,bevel=.008))
        y=-.06 if sx<0 else .14
        for i,(a,b) in enumerate(((.030,0),(0,.030),(-.030,0),(0,-.030))): L.append(prim('cyl',V((x+a,y+b,.048)),(.026,.026,.016),B[i] if sx>0 else k,bevel=.003))
        # lugs that hold the strap
        L.append(prim('cyl',V((sx*.455,.16,.045)),(.05,.05,.03),mat('Steel',(.6,.6,.62),.3,.9),(pi/2,0,0)))
    for i in range(14): L.append(prim('box',V((-.33+.025*i,.20,-.044)),(.010,.10,.006),k,bevel=0))
    for sx in(-1,1):
        L.append(prim('cyl',V((sx*.30,-.14,-.044)),(.20,.20,.006),k,bevel=0,seg=40))
        for a in range(7): L.append(prim('box',V((sx*.30,-.14,-.048)),(.18,.012,.004),mat('Fan',(.10,.10,.11),.5),(0,0,a*pi/7),0))
    L.append(prim('box',V((0,-.15,-.045)),(.30,.17,.006),r,bevel=.002)); R=(180,0,180)
    ob=K.join(L,'console'); T=[]
    def tx(s,at,size,m): q=S.text(s,at,size,m,(0,180,0),.0008); T.append(q)
    tx('POCKETMAX',(0,.055,-.0445),.115,w); tx('ULTRA PORTABLE',(-.13,.215,-.0445),.036,w) if 0 else None; tx('FITS IN ANY POCKET',(0,-.020,-.0445),.036,w); tx('NET WEIGHT',(0,-.105,-.0495),.032,k); tx('98 LB',(0,-.165,-.0495),.085,k)
    scr=bpy.data.meshes.new('scr'); a,b=SW/2,SH_/2; scr.from_pydata([(-a,-b,.0385),(a,-b,.0385),(a,b,.0385),(-a,b,.0385)],[],[(0,1,2,3)]); uv=scr.uv_layers.new()
    for l,p in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=p
    scr.materials.append(screen_mat()); so=link(bpy.data.objects.new('scr',scr)); e=link(bpy.data.objects.new('Console',None))
    for q in[ob,so]+T: q.parent=e
    return e
def rail(pts,n=40):
    """an even, smooth line through a few points (Catmull-Rom)"""
    P=[2*pts[0]-pts[1]]+pts+[2*pts[-1]-pts[-2]]; out=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(12): u=k/12; out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    out.append(pts[-1]); L=[0]
    for a,b in zip(out,out[1:]): L.append(L[-1]+(b-a).length)
    r=[];j=0
    for i in range(n):
        s=L[-1]*i/(n-1)
        while j<len(L)-2 and L[j+1]<s: j+=1
        r.append(out[j].lerp(out[j+1],(s-L[j])/max(1e-6,L[j+1]-L[j])))
    return r
class Strap:
    """thick slingshot rubber from one side of the console, round the back of the neck, to the other side"""
    def __init__(s,n=40):
        s.n=n; c=bpy.data.curves.new('strap','CURVE'); c.dimensions='3D'; c.bevel_depth=.0125; c.bevel_resolution=3; c.use_fill_caps=True; sp=c.splines.new('POLY'); sp.points.add(n-1); s.sp=sp; c.materials.append(mat('Sling',(.80,.50,.10),.45,Subsurface_Weight=.15)); link(bpy.data.objects.new('strap',c)); sp.use_smooth=True
    def key(s,pts,f):
        for p,q in zip(s.sp.points,rail(pts,s.n)): p.co=(*q,1); p.keyframe_insert('co',frame=f)
def tv(at):
    k=mat('TvK',(.01,.01,.011),.25); x,y,z=at; prim('box',V((x,y,z+.19)),(.50,.03,.30),k,bevel=.004); prim('box',V((x,y,z+.02)),(.05,.04,.06),k); prim('box',V((x,y-.01,z+.006)),(.22,.14,.012),k)
def room(ceil=True):
    lib=HERE+'lib'; fl=KS.mat_from(lib,'floor.oak'); wall=fabric('Wall',(.36,.44,.47),.85,140,.12); wh=mat('Trim',(.80,.78,.74),.5); x0,x1,y0,y1,h=-3.6,3.6,-4.2,2.7,2.9
    KS.quad('Floor',[(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],fl,1.); KS.quad('Back',[(x0,y1,0),(x1,y1,0),(x1,y1,h),(x0,y1,h)],wall); KS.quad('L',[(x0,y0,0),(x0,y1,0),(x0,y1,h),(x0,y0,h)],wall); KS.quad('R',[(x1,y1,0),(x1,y0,0),(x1,y0,h),(x1,y1,h)],wall)
    if ceil: KS.quad('C',[(x0,y1,h),(x1,y1,h),(x1,y0,h),(x0,y0,h)],mat('Ceil',(.75,.74,.72),.9))
    S.box((x0,y1-.02,0),(x1,y1,.12),wh); S.box((x0,y0,0),(x0+.02,y1,.12),wh); S.box((x1-.02,y0,0),(x1,y1,.12),wh)
    # a dusk window on the right hand wall
    sky=mat('Dusk',(.02,.02,.03),.5); p=sky.node_tree; g=p.nodes.new('ShaderNodeTexGradient'); tc=p.nodes.new('ShaderNodeTexCoord'); mp=p.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.radians(90),0); mp.inputs[1].default_value=(.5,0,0); p.links.new(tc.outputs['Object'],mp.inputs[0]); r=p.nodes.new('ShaderNodeValToRGB'); p.links.new(mp.outputs[0],g.inputs[0]); p.links.new(g.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(1.,.36,.14,1); e[1].color=(.10,.16,.42,1); q=p.nodes['Principled BSDF']; p.links.new(r.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=1.6
    o=prim('box',V((x1-.012,-.6,1.55)),(.01,1.7,1.25),sky,bevel=0)
    for y in(-1.47,-.6,.27): S.box((x1-.05,y-.03,.90),(x1,y+.03,2.20),wh)
    for z in(.90,1.62,2.20): S.box((x1-.05,-1.5,z-.03),(x1,.30,z+.03),wh)
    P=lambda a,x,y,z=0,t=0,s=1.: KS.place(lib,dict(asset=a,at=(x,y,z),turn=t,scale=s))
    P('sofa.three-seat',-.55,2.15); P('floor.carpet-wool',0,0) if 0 else None; P('plant.floor-tall',-2.9,2.1); P('table.side-low',1.05,2.2); P('decor.books',1.05,2.2,.46) if 0 else None; P('cabinet.wood-modern',2.45,2.4); P('chair.lounge-midcentury',-2.75,.75,0,-55); P('art.frame-landscape',-.55,2.67,1.45); P('shelf.display-oak',3.3,1.5,0,-90) if 0 else None; P('plant.floor-02',3.1,1.35)
    KS.print_panel(dict(at=(-.55,2.655,1.50),size=(.50,.34),noise=3.,colours=[(.05,.12,.2),(.75,.35,.12),(.85,.72,.5),(.12,.35,.38)]))
    bb=[q for q in bpy.data.objects if q.parent and q.parent.name.startswith('cabinet')]; bpy.context.view_layer.update(); z=max((q.matrix_world@V(c)).z for q in bb for c in q.bound_box); tv((2.45,2.35,z))
    rug=fabric('Rug',(.42,.13,.07),.95,260,.6); q=prim('box',V((0,-.35,.006)),(2.9,2.1,.012),rug,bevel=.004); prim('box',V((0,-.35,.0068)),(2.6,1.8,.0125),fabric('Rug2',(.62,.50,.34),.95,260,.6),bevel=.002)
    # a floor lamp behind him
    brass=mat('Brass',(.7,.45,.16),.3,.9); x,y=1.55,2.25; prim('cyl',V((x,y,.012)),(.28,.28,.024),brass); prim('cyl',V((x,y,.78)),(.018,.018,1.55),brass,bevel=0); sh=mat('Shade',(.9,.75,.5),.8,emit=0); sh.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.62,.28,1); sh.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.2; o=prim('cyl',V((x,y,1.62)),(.36,.36,.28),sh); o.visible_shadow=False
    l=bpy.data.lights.new('Lamp','POINT'); l.energy=42; l.color=(1,.66,.36); l.shadow_soft_size=.14; link(bpy.data.objects.new('Lamp',l)).location=(x,y,1.62)
def area(at,to,size,watts,col=(1,1,1)):
    l=bpy.data.lights.new('A','AREA'); l.shape='DISK'; l.size=size; l.energy=watts; l.color=col; o=link(bpy.data.objects.new('A',l)); o.visible_camera=False; o.visible_glossy=False; o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); return o
def light():
    area((-1.9,-2.6,2.75),(0,-.2,1.1),1.3,120,(1,.90,.78)); area((3.2,-.6,1.7),(0,-.1,1.1),1.3,55,(1,.62,.42)); area((.4,1.9,2.7),(0,0,1.4),.8,45,(.70,.82,1)); w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.42,.55,1); w.node_tree.nodes['Background'].inputs[1].default_value=.10
# ---------------------------------------------------------------- the X-ray
def glass(name,col,edge,core,power):
    """light at the edges of a body, clear in the middle"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=core; r.inputs[4].default_value=edge; L.new(w.outputs['Facing'],r.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); L.new(r.outputs[0],e.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); a=N.new('ShaderNodeAddShader'); L.new(e.outputs[0],a.inputs[0]); L.new(tr.outputs[0],a.inputs[1]); L.new(a.outputs[0],N['Material Output'].inputs[0]); return m
def bone_mat():
    m=glass('Bone',(.72,.90,1.),1.0,.30,1); o=bpy.context.scene; t=m.node_tree; e=[n for n in t.nodes if n.type=='EMISSION'][0]; i=t.nodes.new('ShaderNodeObjectInfo'); t.links.new(i.outputs['Color'],e.inputs[0]); return m
def vertebra(i,m):
    s=.62+.5*(1-i/23); L=[prim('cyl',V((0,0,0)),(.042*s,.034*s,.019),m,bevel=.004),prim('box',V((0,.034*s,-.004)),(.009,.042*s,.013),m,(-.5,0,0),.003)]+[prim('box',V((sx*.030*s,.014*s,0)),(.034*s,.010,.010),m,(0,0,sx*.35),.003) for sx in(-1,1)]; return K.join(L,'vert')
