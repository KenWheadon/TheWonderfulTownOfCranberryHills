"""MEGA MART: the returns desk, the wall of things people brought back, and the aisles behind the queue."""
import bpy, math, random
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
import props as K, setpieces as S, gear as G
V=Vector; pi=math.pi; X0,X1,Y0,Y1,H=-5.2,5.2,-9.6,3.0,3.5
CT=.90; CY0,CY1=.0,.62        # counter height and depth; customers stand at y<0, Todd at y=1.15
BELL=V((.62,.16,CT))
def floor():
    m=mat('Vinyl',(.62,.63,.62),.22,Coat_Weight=.25,Coat_Roughness=.10); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); c=N.new('ShaderNodeTexBrick'); c.offset=0; c.inputs['Scale'].default_value=1.; c.inputs['Brick Width'].default_value=.5; c.inputs['Row Height'].default_value=.5; c.inputs['Mortar Size'].default_value=.004; c.inputs['Color1'].default_value=(.60,.61,.60,1); c.inputs['Color2'].default_value=(.68,.69,.67,1); c.inputs['Mortar'].default_value=(.30,.30,.30,1); L.new(g.outputs['Position'],c.inputs[0]); L.new(c.outputs[0],p.inputs['Base Color']); return m
COL=[(.75,.05,.05),(.05,.25,.65),(.90,.55,.04),(.05,.45,.22),(.80,.78,.72),(.45,.10,.45),(.10,.55,.60),(.85,.30,.05)]
def shelf(x,y0,y1,face,seed,rows=4,d=.42):
    """a run of supermarket shelving along y, stocked with boxes; face +1 looks along +x"""
    r=random.Random(seed); st=mat('Gond',(.55,.56,.58),.45,.3); it=[]; hh=.46
    for k in range(rows+1): it.append(((min(x,x+face*d),y0,.10+hh*k),(max(x,x+face*d),y1,.125+hh*k),0))
    it.append(((x-.02,y0,0),(x+.02,y1,.15+hh*rows),0))
    for k in range(rows):
        y=y0+.03
        while y<y1-.2:
            w=r.uniform(.12,.30); h=r.uniform(.20,.38); c=r.randrange(8); n=r.randint(1,3)
            for q in range(n):
                if y+w>y1-.02: break
                a=x+face*(d-.03-r.uniform(0,.03)); b=x+face*.06; it.append(((min(a,b),y,.125+hh*k),(max(a,b),y+w-.012,.125+hh*k+h),1+c)); a2=a+face*.002; it.append(((min(a,a2),y+w*.15,.125+hh*k+h*.35),(max(a,a2),y+w*.78,.125+hh*k+h*.75),5 if c!=4 else 1)); y+=w
            y+=.02
    o=S.boxes(it,'shelf'); [o.data.materials.append(m) for m in [st]+[mat('Pk%d'%i,c,.4) for i,c in enumerate(COL)]]; return o
def sign(txt,at,size,w,h,col,ink,emit=0,rz=0,th=.05):
    b=prim('box',V((0,0,0)),(w,th,h),mat('Sg_'+txt[:8],col,.45,emit=emit),bevel=.01); t=S.text(txt,(0,0,0),size,mat('Ink_%.2f%.2f'%ink[:2],ink,.45,emit=1.2 if sum(ink)>2 else 0),(90,0,0),.002); R=Matrix.Translation(V(at))@Matrix.Rotation(rz,4,'Z'); b.matrix_world=R; t.matrix_world=R@Matrix.Translation((0,-th/2-.003,0))@Matrix.Rotation(pi/2,4,'X'); return b
RED,WH,INK=(.62,.012,.018),(.92,.92,.90),(.02,.02,.025)
JUNK=[]     # things on the return shelf that rattle
def returns():
    """shelves behind Todd"""
    st=mat('ShelfR',(.32,.33,.35),.5,.4); it=[]; JUNK.clear(); r=random.Random(8)
    for x0,x1 in((-4.2,-1.55),(1.55,4.2)):
        for z in(.45,1.05,1.65): it.append(((x0,2.45,z),(x1,2.95,z+.03),0))
        for x in(x0,x1): it.append(((x-.02,2.45,0),(x+.02,2.95,2.2),0))
    S.boxes(it,'rshelf').data.materials.append(st); tag=mat('TagY',(.95,.80,.08),.5)
    for x0,x1 in((-4.2,-1.55),(1.55,4.2)):
        for z in(.48,1.08,1.68):
            x=x0+.12
            while x<x1-.42:
                k=r.randrange(5); w=r.uniform(.24,.38); c=COL[r.randrange(8)]
                if k<=1: o=prim('box',V((0,0,.14)),(w,.32,.28),mat('Cb',(.42,.27,.14),.85),bevel=.006); L=[o,prim('box',V((0,-.001,.14)),(.05,.325,.285),mat('Tape2',(.62,.50,.30),.4),bevel=0)]
                elif k==2: L=[prim('sph',V((0,0,.12)),(.24,.24,.24),mat('Ball%.1f'%c[0],c,.5),bevel=0)]
                elif k==3: L=[prim('box',V((0,0,.09)),(.28,.17,.18),mat('Toast',(.75,.76,.78),.15,1.),bevel=.035),prim('box',V((0,0,.178)),(.20,.03,.01),mat('RubberB',(.012,.012,.013),.55)),prim('box',V((.15,0,.10)),(.02,.03,.03),mat('RubberB',(.012,.012,.013),.55))]
                else: L=[prim('cyl',V((0,0,.02)),(.14,.14,.03),mat('Lamp',c,.4)),prim('cyl',V((0,0,.14)),(.02,.02,.24),mat('Lamp',c,.4)),prim('cyl',V((0,0,.27)),(.22,.22,.14),mat('LShade',(.85,.80,.68),.8))]
                L.append(prim('box',V((.05,-.172 if k<2 else -.12,.10)),(.07,.004,.05),tag,bevel=0)); o=K.join(L,'junk'); o.location=(x+w/2,2.66,z); o.rotation_euler=(0,0,r.uniform(-.2,.2)); o['home']=(x+w/2,2.66,z); JUNK.append(o); x+=w+r.uniform(.05,.12)
def counter():
    a=mat('CtF',(.78,.78,.76),.4); t=mat('CtT',(.16,.17,.19),.30,Coat_Weight=.3); S.box((-1.75,CY0+.06,0),(1.75,CY1-.04,CT-.04),a); S.box((-1.75,CY0+.052,.52),(1.75,CY0+.06,.70),mat('CtR',RED,.4)); prim('box',V((0,(CY0+CY1)/2,CT-.02)),(3.56,CY1-CY0+.04,.04),t,bevel=.010)
    S.text('RETURNS',(-.95,CY0+.049,.61),.12,mat('CtW',WH,.4),(90,0,0),.001); S.text('NO WHINING',(.95,CY0+.049,.61),.09,mat('CtW',WH,.4),(90,0,0),.001)
    k=mat('Till2',(.05,.05,.055),.4); prim('box',V((-1.12,.34,CT+.06)),(.36,.36,.12),k,bevel=.01); prim('box',V((-1.12,.40,CT+.26)),(.34,.03,.24),k,(.25,0,0),.01); prim('box',V((-1.12,.424,CT+.265)),(.30,.004,.20),mat('TillS',(.10,.35,.75),.3,emit=1.5),(.25,0,0),0)
    ch=mat('ChromeB',(.80,.81,.83),.12,1.); K.join([prim('cyl',BELL+V((0,0,.006)),(.095,.095,.012),k),prim('sph',BELL+V((0,0,.014)),(.080,.080,.072),ch,bevel=0),prim('cyl',BELL+V((0,0,.056)),(.012,.012,.020),ch)],'bell')
def lights(on=1.):
    e=mat('Tube2',(1.,.98,.93),.4,emit=7.5); T=[(-2.6,1.0),(0,1.0),(2.6,1.0),(-2.6,-1.6),(0,-1.6),(2.6,-1.6),(-2.6,-4.6),(0,-4.6),(2.6,-4.6),(0,-7.4)]; L=[]
    for x,y in T:
        S.box((x-.62,y-.14,H-.05),(x+.62,y+.14,H-.012),e); l=bpy.data.lights.new('Tb','AREA'); l.shape='RECTANGLE'; l.size=1.3; l.size_y=.35; l.energy=62*on; l.color=(1.,.97,.90); o=link(bpy.data.objects.new('Tb',l)); o.location=(x,y,H-.07); o.visible_camera=False; o.visible_glossy=False; L.append(l)
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.55,.60,.66,1); b.inputs[1].default_value=.18; return L,e
def build(near=True,far=True):
    S.box((X0,Y0,-.05),(X1,Y1,0),floor()); w=mat('WallM',(.80,.80,.77),.7); r=mat('CtR',RED,.4); c=mat('CeilM',(.70,.70,.68),.9)
    S.box((X0,Y1,0),(X1,Y1+.1,H),w); S.box((X0-.1,Y0,0),(X0,Y1,H),w); S.box((X1,Y0,0),(X1+.1,Y1,H),w); S.box((X0,Y0-.1,0),(X1,Y0,H),w); S.box((X0,Y0,H),(X1,Y1,H+.05),c)
    S.box((X0,Y1-.012,2.32),(X1,Y1,2.40),r); S.box((X0,Y0,2.62),(X0+.01,Y1,2.80),r); S.box((X1-.01,Y0,2.62),(X1,Y1,2.80),r); S.box((X0,Y0,2.62),(X1,Y0+.01,2.80),r)
    sign('RETURNS',(0,Y1-.05,2.82),.40,2.9,.62,RED,WH,0); sign('30 DAY RETURN WINDOW',(0,Y1-.03,1.98),.135,2.35,.26,(.92,.92,.90),INK,.15,th=.03); sign('NO EXCEPTIONS. NOT EVEN YOU.',(0,Y1-.03,1.70),.078,1.75,.17,(.95,.78,.06),INK,.1,th=.03)
    if near: returns(); counter()
    if far:
        for x,f,s in((-4.55,1,1),(-2.05,-1,2),(-1.99,1,3),(2.05,-1,4),(2.11,1,5),(4.75,-1,6)): shelf(x,-8.0 if abs(x)>4 else -7.4,-3.6 if abs(x)<4 else -1.4,f,s)
        # the way out: glass doors into evening light
        d=mat('DoorL',(.95,.60,.34),.4,emit=2.2); S.box((-1.2,Y0+.002,0),(1.2,Y0+.02,2.3),d); f=mat('FrameA2',(.10,.11,.12),.35,.7)
        for x in(-1.24,-.03,1.18): S.box((x,Y0,0),(x+.06,Y0+.06,2.36),f)
        S.box((-1.24,Y0,2.3),(1.24,Y0+.06,2.38),f); sign('THANK YOU',(0,Y0+.09,2.95),.26,2.0,.40,RED,WH,0,pi); sign('KITCHEN',(-2.0,-3.58,2.36),.15,1.0,.26,(.05,.25,.60),WH,0,pi); sign('CURSED',(2.08,-3.58,2.36),.15,1.0,.26,(.30,.05,.38),WH,0,pi)
    return lights()
if __name__=='__main__':
    import sys,os,addon_utils; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); import look
    G.area=lambda *a,**k:None; build(); W=bpy.data.worlds; look.go(os.path.expanduser('/home/user/w/arms-length/t/store'),[((1.6,-3.2,1.6),(-.1,1,1.2),24),((1.2,1.9,1.7),(-.2,-3,1.2),24)],(960,540),12)
