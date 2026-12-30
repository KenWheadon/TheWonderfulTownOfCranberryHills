"""The diner for LUNCH ENDS AT TWO: both sides of the room at once, a door that opens, a fan, the hot street outside."""
import bpy, math, random
from mathutils import Vector, Matrix
from people import link, mat, prim
from base import box, boxes, lathe, mesh, tube, empty
import diner as D, setpieces as S, gear as G, noon as N
V=Vector; pi=math.pi; X0,X1,YK,YW,H,Z0=D.X0,D.X1,D.YK,D.YW,D.H,D.Z0
def cake(n,at,turn=0,scale=1,**k):
    e=empty('cake',at,turn); a=mat('CakeA',(.42,.20,.07) if 'carrot' in n else (.60,.12,.16),.8); i=mat('Icing',(.84,.80,.70),.45,Subsurface_Weight=.2,Subsurface_Scale=.01); lathe([(0,0),(.105,0),(.108,.006),(.108,.030),(.104,.034),(.108,.038),(.108,.068),(.104,.080),(0,.082)],i,40,'ck',e,False)
    for j in range(10): q=2*pi*j/10; prim('sph',V((.084*math.cos(q),.084*math.sin(q),.088)),(.024,.024,.022),a,seg=14).parent=e
    return e
def front(M,door=None):
    """booths, windows, a door that opens. door(t) 0 shut .. 1 open"""
    f=M['chrome']; DX0,DX1=-4.48,-3.52; L=[box((X0,YW,0),(DX0,YW+.1,.80),M['teal'],'wf'),box((DX1,YW,0),(X1,YW+.1,.80),M['teal'],'wf'),box((X0,YW,2.45),(X1,YW+.1,H),M['teal'],'wf')]
    for a,b in((X0,DX0),(DX1,X1)): box((a,YW-.02,.78),(b,YW+.12,.83),f,'sill',.004)
    box((X0,YW-.02,2.43),(X1,YW+.12,2.48),f,'sill',.004)
    for x in(X0,-4.5,-3.5,-1.75,0,1.75,3.5,X1-.05): box((x-.03,YW-.01,.0 if x in(-4.5,-3.5) else .80),(x+.03,YW+.09,2.45),f,'mu',.004)
    e=empty('door',(DX0+.02,YW+.03,0)); w=DX1-DX0-.04; P=[((0,-.02,.03),(w,.02,.78),M['red']),((0,-.025,.76),(w,.025,.84),f),((0,-.025,2.32),(w,.025,2.41),f),((0,-.025,.03),(.055,.025,2.41),f),((w-.055,-.025,.03),(w,.025,2.41),f),((.08,-.07,1.02),(w-.08,-.045,1.055),f)]
    for lo,hi,m in P: box(lo,hi,m,'dr',.005,e)
    n=mat('NeonR',(1.,.10,.16),.4,emit=9); b=mat('NeonB',(.10,.85,.85),.4,emit=6)
    for t,x,z,s,m in(('EAT',.88,2.12,.36,n),('OPEN 24 HOURS',.88,1.86,.095,b)): S.text(t,(x,YW-.03,z),s,m,(90,0,0),.006)
    for i,x in enumerate((-2.62,-.88,.88,2.62,4.5)):
        box((x-.42,YW-1.15,.70),(x+.42,YW-.06,.735),M['cream'],'tb',.006); box((x-.425,YW-1.155,.705),(x+.425,YW-.055,.728),f,'tb2',.004); prim('cyl',V((x,YW-.6,.35)),(.07,.07,.70),f,bevel=0)
        for s in(-1,1):
            if x>4.4 and s>0: continue
            bx=x+s*.80; box((bx-.20 if s<0 else bx-.02,YW-1.15,.10),(bx+.02 if s<0 else bx+.20,YW-.05,.46),M['black'],'bb'); box((min(bx-s*.18,bx+s*.04),YW-1.17,.40),(max(bx-s*.18,bx+s*.04),YW-.05,.50),M['red'],'bs',.03); box((min(bx+s*.03,bx+s*.12),YW-1.17,.45),(max(bx+s*.03,bx+s*.12),YW-.05,1.08),M['red'],'bk',.03); box((min(bx+s*.02,bx+s*.13),YW-1.18,1.08),(max(bx+s*.02,bx+s*.13),YW-.05,1.105),f,'bc',.004)
        D.dispenser((x-.22,YW-.28,.735),20); D.bottle((x-.07,YW-.22,.735),(.55,.015,.01),'kt'); D.bottle((x+.02,YW-.26,.735),(.90,.52,.02),'ms')
    for x in(-2.62,-.88,.88,2.62): prim('cyl',V((x,YW-.62,2.60)),(.012,.012,.8),M['black'],bevel=0); lathe([(.03,.16),(.06,.15),(.15,.05),(.17,0),(.165,0)],M['red'],32,'pl',empty('pl',(x,YW-.62,2.10)),False); prim('sph',V((x,YW-.62,2.14)),(.10,.10,.08),mat('PenB',(1.,.72,.40),.4,emit=7),bevel=0,seg=16)
    return L,e
def fan(M,at=(0,1.6,2.62)):
    """a slow ceiling fan; returns what turns"""
    w=mat('FanW',(.10,.045,.018),.5); prim('cyl',V((at[0],at[1],(at[2]+H)/2)),(.03,.03,H-at[2]),M['chrome'],bevel=0); e=empty('fan',at); lathe([(0,-.09),(.05,-.085),(.09,-.05),(.10,0),(.08,.04),(.03,.06)],M['chrome'],28,'fh',e,False)
    for i in range(4): q=box((.10,-.065,-.006),(.72,.065,.006),w,'bl',.004); q.parent=e; q.rotation_euler=(.18,0,i*pi/2)
    return e
def street():
    """two in the afternoon, too bright to look at"""
    R=random.Random(8); g=mat('Dust',(.52,.40,.27),.9); r=mat('Road',(.30,.26,.22),.85); w=mat('Walk',(.60,.53,.43),.85); box((-60,YW+.12,-.20),(60,6.6,-.02),w,'walk'); box((-60,6.6,-.25),(60,12.6,-.14),r,'road'); box((-60,12.6,-.25),(60,15.0,-.02),w,'walk2'); box((-70,15,-.3),(70,60,-.05),g,'dust'); k=mat('WinD',(.05,.06,.07),.15,Coat_Weight=1.)
    for i in range(6): box((-40+i*14,9.5,-.139),(-36+i*14,9.62,-.136),mat('Line',(.75,.62,.28),.8),'ln')
    x=-34; cols=((.56,.30,.17),(.62,.50,.34),(.30,.38,.36),(.60,.40,.24),(.44,.20,.13),(.66,.58,.44)); nm=['HARDWARE','HATS','FIRST NATIONAL','SHOES','LAUNDRY','GEESE','BAIT & LAW','PENS','RUGS']; j=0
    while x<34:
        W=R.uniform(6.,8.5); hh=R.uniform(4.2,7.); c=cols[j%6]; m=mat('Fac%d'%(j%6),c,.85); box((x,15,-.05),(x+W-.12,22,hh),m,'fac'); box((x-.05,14.85,hh-.35),(x+W-.07,15.1,hh+.12),mat('FacT%d'%(j%6),tuple(q*.6 for q in c),.8),'cor'); box((x+.5,14.9,.55),(x+W-1.9,15.02,2.6),k,'sw'); box((x+W-1.6,14.9,0),(x+W-.6,15.02,2.5),k,'sd'); box((x+.3,14.3,2.75),(x+W-.4,15.0,2.85),mat('Awn%d'%(j%3),((.5,.08,.06),(.08,.22,.2),(.55,.42,.15))[j%3],.8),'aw')
        q=N.txt(nm[j%9],(x+W/2,14.84,3.35),.62,mat('SgnI',(.90,.84,.66),.6),(90,0,0),0)
        for z in((4.4,) if hh>5.6 else ()): [box((x+.9+u*2.0,14.95,z),(x+1.9+u*2.0,15.02,z+1.),k,'uw') for u in range(int((W-1)/2))]
        x+=W; j+=1
def light(view):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N_,L=t.nodes,t.links; c=N_.new('ShaderNodeTexCoord'); s=N_.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=N_.new('ShaderNodeValToRGB'); L.new(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(1.,.80,.52,1); e[1].position=.5; e[1].color=(.42,.60,.78,1); b=N_['Background']; L.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.25; k=N_.new('ShaderNodeBackground'); k.inputs[0].default_value=(1.,.84,.64,1); k.inputs[1].default_value=.20; lp=N_.new('ShaderNodeLightPath'); m=N_.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Diffuse Ray'],m.inputs[0]); L.new(b.outputs[0],m.inputs[1]); L.new(k.outputs[0],m.inputs[2]); L.new(m.outputs[0],N_['World Output'].inputs[0]); w.cycles.sampling_method='NONE'
    l=bpy.data.lights.new('Sun','SUN'); l.energy=8.5; l.color=(1.,.76,.46); l.angle=math.radians(1.0); o=link(bpy.data.objects.new('Sun',l)); o.rotation_euler=V((.34,1.,.33)).to_track_quat('Z','Y').to_euler()
    l=bpy.data.lights.new('Sun2','SUN'); l.energy=7.5; l.color=(1.,.84,.62); o2=link(bpy.data.objects.new('Sun2',l)); o2.rotation_euler=V((-.4,-1.,1.1)).to_track_quat('Z','Y').to_euler(); o2.data.use_shadow=True      # lights the street fronts; the roof keeps it out of the room
    A=G.area
    if view!='W': A((-1.6,2.6,2.7),(0,0,1.1),1.6,70,(1.,.92,.80)); A((2.2,1.2,2.6),(.2,-.6,1.1),1.2,34,(1.,.80,.56)); A((0,-1.0,2.8),(0,-2.1,1.6),1.8,46,(1.,.80,.56)); A((-2.6,-1.2,2.5),(0,0,1.1),.8,26,(.70,.88,1.))
    else: A((.8,3.4,2.7),(0,.4,1.2),2.2,70,(1.,.90,.74)); A((-1.8,-1.4,2.6),(.0,.8,1.3),1.4,52,(1.,.84,.62)); A((2.0,-1.0,2.4),(0,.7,1.3),1.2,28,(.85,.93,1.)); A((0,-1.0,2.8),(0,-2.1,1.6),1.8,30,(1.,.80,.56))
class Room: pass
def bell(at):
    e=empty('bell',at); c=mat('Chrome',(.78,.79,.81),.10,1.); lathe([(.046,.008),(.045,.016),(.036,.034),(.018,.045),(.004,.048),(0,.048)],c,36,'bd',e,False); lathe([(0,0),(.050,0),(.050,.007),(0,.008)],mat('BlackC',(.015,.015,.017),.35),36,'bb',e,False); s=empty('btn',(0,0,.050)); s.parent=e; lathe([(0,0),(.006,0),(.006,.007),(.010,.009),(.010,.013),(0,.015)],c,20,'bt',s,False); return s
def build(view):
    """view: 'W' towards the windows (no kitchen, so the camera may stand where it was), 'K' towards the kitchen, 'A' both"""
    R=Room(); M=R.M=D.pal(); D.put=cake; D.menu=lambda *_a:None; D.floor(); D.counter(M); wl=D.kitchen(M) if view!='W' else []; f,R.door=front(M); D.stools(M); R.fan=fan(M)
    ends=[box((X0-.1,YK,0),(X0,YW,H),M['cream'],'ws'),box((X1,YK,0),(X1+.1,YW,H),M['cream'],'ws')]; ce=box((X0-.2,YK-2.,H),(X1+.2,YW+.12,H+.05),mat('CeilD',(.60,.55,.46),.9),'ceil')
    for o in wl+ends: o.visible_diffuse=False; o.visible_shadow=False
    for o in f+[ce]: o.visible_diffuse=False
    b4=set(bpy.data.objects); street()
    for o in set(bpy.data.objects)-b4: o.visible_shadow=False
    if view!='W': N.signs(M)
    light(view); R.bell=bell((.86,YK,1.20)) if view!='W' else None; D.condiments(M,(-1.62,-.02)); D.condiments(M,(1.98,-.12)); return R
