"""Madame Hem's shop: a runway where the fitting rooms should be.  build() makes the room.
The runway runs along y, from the curtain at y=5.4 to its end at y=-2.2, 2.8 wide and .5 high. The counter is on the right, x=3.7..4.3, y=-4.4..-2.2; she stands behind it. The street is at y=-6.4."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, people as Q, wear as W
from people import mat, prim, link, fabric
from base import box, boxes, lathe, mesh, tube
from setpieces import text
V=Vector; pi=math.pi
RZ=.50; END=-2.2; TOP=1.04; CX=3.70; CUR=5.4
def planks(name,a,b,w=.14,rough=.42):
    m=mat(name,a,rough,Coat_Weight=.25,Coat_Roughness=.25); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); br=N.new('ShaderNodeTexBrick'); br.offset=.37; br.inputs['Color1'].default_value=(*a,1); br.inputs['Color2'].default_value=(*b,1); br.inputs['Mortar'].default_value=(a[0]*.45,a[1]*.42,a[2]*.4,1); br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=.004; br.inputs['Brick Width'].default_value=1.7; br.inputs['Row Height'].default_value=w; mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,pi/2); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],br.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=4; m2=N.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(40,2.2,1); L.new(g.outputs['Position'],m2.inputs[0]); L.new(m2.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.78; r.inputs[4].default_value=1.14; L.new(n.outputs[0],r.inputs[0]); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; L.new(br.outputs[0],q.inputs[6]); L.new(r.outputs[0],q.inputs[7]); L.new(q.outputs[2],p.inputs['Base Color']); return m
def area(at,look,size,e,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('A','AREA'); l.energy=e; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=link(bpy.data.objects.new('A',l)); o.location=at; o.rotation_euler=(V(look)-V(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def shirt(m,s=1.,seed=0,btn=True,name='shirt'):
    """a shirt on a hanger, seen from the front: x across, z down from the hook, thin in y; faces -y"""
    r=random.Random(seed); OUT=[(-.075,0),(-.215,-.055),(-.330,-.42),(-.255,-.455),(-.185,-.215),(-.190,-.74),(-.10,-.765),(0,-.75)]; pts=OUT+[(-x,z) for x,z in OUT[-2::-1]]; P=[];F=[]; n=len(pts); wav=lambda x,z:.010*math.sin(x*42+seed)*min(1,-z*2.2)
    dens=[]
    for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
        k=max(1,int(math.hypot(c-a,d-b)/.05)); dens+=[(a+(c-a)*i/k,b+(d-b)*i/k) for i in range(k)]
    n=len(dens); cx,cz=0,-.36
    for sd in(-1,1):
        for f,th in((1.,0.),(.96,.022),(.80,.032),(.45,.036),(.0,.038)):
            for x,z in dens: X=cx+(x-cx)*f; Z=cz+(z-cz)*f; P.append((X*s,(sd*th+wav(X,Z))*s,Z*s))
    for k in range(2):
        for i in range(4):
            for j in range(n): q=k*5*n; f=(q+i*n+j,q+i*n+(j+1)%n,q+(i+1)*n+(j+1)%n,q+(i+1)*n+j); F.append(f if k else f[::-1])
    o=mesh(name,P,F,m); L=[o]
    for sx in(-1,1): L.append(prim('box',V((sx*.040*s,-.030*s,-.018*s)),(.075*s,.010*s,.050*s),m,(0,sx*.62,sx*.30),.003))
    if btn:
        w=mat('Btn',(.95,.95,.93),.3); L.append(prim('box',V((0,-.040*s,-.40*s)),(.030*s,.006*s,.66*s),m,bevel=.001)); L+=[prim('cyl',V((0,-.046*s,(-.10-.105*i)*s)),(.012*s,.012*s,.004),w,(pi/2,0,0),0,10) for i in range(6)]
    st=mat('Hook',(.75,.75,.77),.2,1.); L.append(tube([(0,0,.0),(0,0,.045*s),(.022*s,0,.070*s),(0,0,.095*s),(-.022*s,0,.080*s)],.0035*s,st,8)); e=link(bpy.data.objects.new(name,None))
    for q in L: q.parent=e
    return e
def rail(at,yaw,cols,seed=1,n=16,w=1.5,z=1.75):
    """a rail of clothes hanging side by side, seen end-on from the front"""
    r=random.Random(seed); st=mat('Rail',(.80,.62,.30),.22,1.); e=link(bpy.data.objects.new('rail',None)); e.location=at; e.rotation_euler=(0,0,math.radians(yaw)); L=[tube([(-w/2,0,0),(-w/2,0,z),(w/2,0,z),(w/2,0,0)],.013,st,10)]
    for i in range(n):
        x=-w/2+.08+(w-.16)*i/(n-1); c=cols[i%len(cols)]; m=Q.fabric('Gar%.2f%.2f%.2f'%c,c,.9,300,.3); hh=r.uniform(.72,1.05); a=[(-.23,-.09),(-.10,-.02),(.10,-.02),(.23,-.09),(.26,-.35),(.22,-hh),(-.22,-hh),(-.26,-.35)]; t=.022; P=[(x+sd*t*(1+.4*math.sin(k*2.1+i)),yy,z+zz) for sd in(-1,1) for k,(yy,zz) in enumerate(a)]; F=[tuple(range(8))[::-1],tuple(range(8,16))]+[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)]; o=mesh('gar',P,F,m,False); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; L.append(o); L.append(tube([(x,0,z-.02),(x,0,z+.03)],.003,st,6))
    for o in L: o.parent=e
    return e
def curtain():
    m=mat('Velvet',(.30,.012,.075),.85,Sheen_Weight=.9,Sheen_Roughness=.35)
    for sx in(-1,1):
        P=[];n=110;k=18
        for j in range(k+1):
            z=RZ+.01+2.62*j/k; u=j/k; gather=1-.55*math.exp(-((u-.42)/.10)**2)*1.0      # tied back at hip height
            for i in range(n+1): x=i/n; wd=1.05*gather; X=sx*(1.62-wd*x*(1.0)); P.append((X,CUR+.07*math.sin(x*2*pi*9)*(.5+.5*gather)+.02*math.sin(x*31),z))
        F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)]; o=mesh('curtain',P,F,m); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.012
        gold=mat('TieBack',(.95,.66,.20),.3,1.); o=tube([(sx*(1.66-.52*q),CUR-.10*math.sin(pi*q),RZ+1.11-.06*math.sin(pi*q)) for q in np.linspace(0,1,12)],.022,gold,10)
def chair(at,yaw):
    g=mat('ChairGold',(.85,.62,.26),.28,1.); s=fabric('ChairSeat',(.55,.05,.12),.8,400,.3); e=link(bpy.data.objects.new('chair',None)); e.location=at; e.rotation_euler=(0,0,math.radians(yaw)); L=[prim('cyl',V((0,0,.44)),(.42,.42,.05),s,bevel=.02),prim('cyl',V((0,0,.405)),(.43,.43,.03),g,bevel=.005)]
    for a in(45,135,225,315): x,y=.17*math.cos(math.radians(a)),.17*math.sin(math.radians(a)); L.append(tube([(x,y,.40),(x*1.15,y*1.15,0)],.012,g,8))
    L.append(tube([(.17*math.cos(t),.17*abs(math.sin(t))**.5*0+.18,.42+.48*math.sin(t)) for t in np.linspace(0,pi,16)],.013,g,8))
    for o in L: o.parent=e
    return e
def register():
    """an old brass cash register with NO SALE flags; faces the shopkeeper's side. Returns (root, drawer, flag)"""
    br=mat('Brass',(.80,.55,.22),.24,1.); dk=mat('RegD',(.05,.03,.02),.4); wh=mat('RegW',(.95,.93,.86),.5); red=mat('RegR',(.65,.02,.02),.4); e=link(bpy.data.objects.new('reg',None)); L=[boxes([((-.23,-.22,0),(.23,.20,.15)),((-.21,-.12,.15),(.21,.18,.30)),((-.21,.02,.30),(.21,.18,.46))],[br],'regb',.014),boxes([((-.235,-.225,-.012),(.235,.205,.004))],[dk],'regf',.004)]
    for i in range(5):
        for j in range(3): L.append(prim('cyl',V((-.15+.075*i,-.145-.0*j,.185+.045*j)),(.034,.034,.03),wh if (i+j)%4 else red,(pi/2-.4,0,0),.003,14))
    L.append(boxes([((-.18,.19,.33),(.18,.205,.44))],[dk],'win',.004)); d=boxes([((-.20,-.02,.03),(.20,.02,.13))],[br],'drawer',.006); d.location=(0,-.215,0); L.append(d); f=link(bpy.data.objects.new('flag',None)); q=boxes([((-.13,.09,.0),(.13,.105,.13))],[wh],'flagp',.004); q.parent=f; tx=text('$$$',(0,.107,.064),.085,mat('FlagInk',(.70,.02,.02),.5),(90,0,180),.001); tx.parent=f; f.location=(0,0,.30); L.append(f)
    for o in L: o.parent=e
    return e,d,f
def receipt(n=1.):
    """a strip of paper from the register over the edge of the counter to the floor; n = metres of it"""
    m=mat('Paper',(.96,.95,.91),.7); ink=mat('PapInk',(.05,.05,.07),.7); P=[];F=[]; path=[]; L=0; x,z=0.,0.
    N=int(n/.025); hx=0
    for i in range(N+1):
        s=i*.025
        if s<.42: p=(s,.004+.012*max(0,math.sin(s*7.4)))
        elif s<.42+1.02: q=s-.42; p=(.425+.010*math.sin(q*14),-q+.0)
        else: q=s-1.44; k=int(q/.34); f=(q%.34)/.34; f=f if k%2==0 else 1-f; p=(.44+.32*f+.03*math.sin(k*2.),-TOP+.012+.020*k+.05*math.sin(pi*((q%.34)/.34)))
        path.append(p)
    for i,(x,z) in enumerate(path):
        tw=.03*math.sin(i*.21)
        for y in(-.045,.045): P.append((x+tw*(y/.045)*.3,y,z))
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)]; me=bpy.data.meshes.new('receipt'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); me.materials.append(ink); o=link(bpy.data.objects.new('receipt',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.0012
    B=[];G=[]                       # printed lines
    for i in range(3,N-1):
        if i%3==0: continue
        (x0,z0),(x1,z1)=path[i],path[i+1]; nx,nz=-(z1-z0),(x1-x0); l=math.hypot(nx,nz)+1e-9; nx,nz=nx/l*.0016,nz/l*.0016; w=.015+.018*((i*7)%5)/5; u0,u1=.25,.6; k=len(B); B+=[(x0+(x1-x0)*u+nx,y,z0+(z1-z0)*u+nz) for u,y in((u0,-.034),(u0,-.034+w),(u1,-.034+w),(u1,-.034))]+[(x0+(x1-x0)*u+nx,y,z0+(z1-z0)*u+nz) for u,y in((u0,.018),(u0,.034),(u1,.034),(u1,.018))]; G+=[(k,k+1,k+2,k+3),(k+4,k+5,k+6,k+7)]
    q=mesh('ink',B,G,ink,False); q.parent=o; return o
def umbrella(col=(.02,.02,.025)):
    """opens with o['open'] through its shape key: origin in the hand, up is +z"""
    c=mat('Umb%.2f%.2f%.2f'%col,col,.35,Coat_Weight=.6,Coat_Roughness=.2); st=mat('UmbS',(.7,.7,.72),.25,1.); wd=mat('UmbW',(.22,.09,.03),.4); n=64; k=10; R=.56; P=[];S=[]
    for i in range(k+1):
        u=i/k
        for j in range(n): a=2*pi*j/n; sc=1-.10*abs(math.sin(a*4))**.6*u**2; r=R*math.sin(u*1.25)/math.sin(1.25)*sc; z=.86-.30*(1-math.cos(u*1.25))/(1-math.cos(1.25))+.03*abs(math.sin(a*4))*u**2; P.append((r*math.cos(a),r*math.sin(a),z)); rr=.030+.018*math.sin(pi*u)+.010*math.sin(a*8)*u; S.append((rr*math.cos(a),rr*math.sin(a),.86-.62*u))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; o=mesh('umbrella',S,F,c); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.002; o.shape_key_add(name='Basis'); b=o.shape_key_add(name='open'); b.slider_max=1.3; b.data.foreach_set('co',np.array(P,np.float32).ravel()); b.value=0
    for q in(tube([(0,0,-.06),(0,0,.90)],.006,st,8),tube([(0,0,.90),(0,0,.95)],[.006,.002],st,8),tube([(0,0,.06),(0,0,-.10),(0,.012,-.135),(0,.04,-.150),(0,.068,-.135),(0,.076,-.105)],.013,wd,10)): q.parent=o
    return o
# ---------------------------------------------------------------- one enormous tear
def water(k=.62):
    m=bpy.data.materials.get('Water')
    if m: return m
    m=mat('Water',(.10,.42,.62),.04,Coat_Weight=1.,Coat_Roughness=.02); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.62,.88,.97,1); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.30; r.inputs[4].default_value=1.; L.new(lw.outputs['Facing'],r.inputs[0]); a=N.new('ShaderNodeAttribute'); a.attribute_name='foam'; mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; L.new(r.outputs[0],mx.inputs[0]); L.new(a.outputs['Fac'],mx.inputs[1]); x=N.new('ShaderNodeMixShader'); L.new(mx.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(p.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); c=N.new('ShaderNodeMix'); c.data_type='RGBA'; L.new(a.outputs['Fac'],c.inputs[0]); c.inputs[6].default_value=(.10,.42,.62,1); c.inputs[7].default_value=(.93,.97,1.,1); L.new(c.outputs[2],p.inputs['Base Color']); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; L.new(a.outputs['Fac'],q.inputs[0]); q.inputs[1].default_value=.6; q.inputs[2].default_value=.04; L.new(q.outputs[0],p.inputs['Roughness'])
    g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.05; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def tear(r=1.):
    """a drop, round below, pointed above, 1 m across at size 1; origin in its middle"""
    pr=[(max(.0005,.5*math.sin(a)*(1-.0*a)),-.5*math.cos(a)) for a in np.linspace(0,pi*.62,20)]; r0,z0=pr[-1]; pr+=[(max(.0005,r0*(1-u)**1.15),z0+.72*u**.95) for u in np.linspace(0,1,14)[1:]]; o=lathe(pr,water(),48,'tear',cap=False); return o
class Flood:
    """a ring of water running out from (x0,y0) over everything. set(t) rebuilds it; front(t) is its radius"""
    def __init__(s,at,t0,v=5.2,level=.95,crest=.85):
        s.at,s.t0,s.v,s.level,s.crest=at,t0,v,level,crest; n=s.n=132; m=s.m=150; x=np.linspace(-5.35,5.35,n); y=np.linspace(-6.3,6.0,m); s.X,s.Y=np.meshgrid(x,y,indexing='ij'); s.d=np.hypot(s.X-at[0],(s.Y-at[1])); P=np.stack([s.X,s.Y,0*s.X-1],-1).reshape(-1,3); F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n-1) for j in range(m-1)]; s.o=mesh('flood',P,F,water()); s.o.data.attributes.new('foam','FLOAT','POINT')
        spr=mat('Spray',(.90,.96,1.),.15,Coat_Weight=1.); r=np.random.default_rng(4); s.ang=r.uniform(0,2*pi,420); s.k=r.uniform(0,1,(420,4)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); q=bpy.context.object; v=np.array([p.co for p in q.data.vertices]); f=[tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q); s.bv=v; K=len(v); s.sp=mesh('spray',np.tile(v*0-5,(420,1)),[tuple(i*K+j for j in t) for i in range(420) for t in f],spr)
    def front(s,t): u=max(0,t-s.t0); return .25+s.v*u
    def height(s,x,y,t):
        d=math.hypot(x-s.at[0],y-s.at[1]); return float(s._h(np.array([d]),np.array([x]),np.array([y]),t)[0][0])
    def _h(s,d,X,Y,t):
        R=s.front(t); q=R-d; w=.16*np.sin(X*2.3+Y*1.7+t*5)+.10*np.sin(X*4.1-Y*3.3+t*7.3)+.06*np.sin(X*9+Y*7-t*11); q=q+.55*w; up=1/(1+np.exp(-(q)/.075)); cr=np.exp(-((q-.42)/.42)**2); u=max(0,t-s.t0); g=min(1,u/.30); z=up*(s.level*(.55+.45*g)+s.crest*cr*g*(1-.25*min(1,u/2))+.22*w*(1-cr*.4)); return z,up,cr,q
    def set(s,t):
        on=t>=s.t0; s.o.hide_render=s.sp.hide_render=not on
        if not on: return
        z,up,cr,q=s._h(s.d,s.X,s.Y,t); lean=.42*cr*up*np.clip(z-.7,0,1); ux=(s.X-s.at[0])/np.maximum(s.d,.01); uy=(s.Y-s.at[1])/np.maximum(s.d,.01); P=np.stack([s.X+ux*lean,s.Y+uy*lean,np.where(up<.02,-.6,z)],-1).reshape(-1,3).astype(np.float32); s.o.data.vertices.foreach_set('co',P.ravel()); n=np.sin(s.X*13+t*9)*np.sin(s.Y*11-t*8); f=np.clip(.95*np.exp(-((q-.62)/.13)**2)*(.6+.4*n)+.50*cr*np.clip(n*1.5-.35,0,1)+.35*np.exp(-((q-.02)/.05)**2)+.12*(n>.8),0,1); s.o.data.attributes['foam'].data.foreach_set('value',f.astype(np.float32).ravel()); s.o.data.update()
        u=t-s.t0; R=s.front(t); a=s.ang; k=s.k; age=(u*1.3+k[:,0])%1.; r0=R-.1-k[:,1]*.5+age*.9; x=s.at[0]+np.cos(a)*r0; y=s.at[1]+np.sin(a)*r0; z=.9+s.crest*.8+age*(1.4+1.6*k[:,2])-3.4*age**2+.3*k[:,3]; sz=(.010+.030*k[:,3]**3)*(1-age*.5)*(u>.08); P=(s.bv[None]*sz[:,None,None]+np.stack([x,y,z],1)[:,None]).reshape(-1,3).astype(np.float32); s.sp.data.vertices.foreach_set('co',P.ravel()); s.sp.data.update()
# ---------------------------------------------------------------- the room
SEATS=dict(R1=(2.15,-1.35),R2=(2.15,-.25),R3=(2.15,.95),L1=(-2.15,-1.35),L2=(-2.15,-.25),L3=(-2.15,.95))
def signs(wet=False):
    ink=mat('SignInk',(.055,.035,.05),.5); red=mat('SignRed',(.62,.02,.05),.5); cr=mat('SignCream',(.93,.87,.72),.6); gd=mat('SignGold',(.95,.66,.22),.25,1.)
    boxes([((-1.75,CUR-.02,3.28),(1.75,CUR+.06,4.12))],[cr],'sg',.02); boxes([((-1.82,CUR-.0,3.21),(1.82,CUR+.05,4.19))],[gd],'sgf',.02); text('TRY IT ON.',(0,CUR-.032,3.90),.36,ink,(90,0,0),.004); text('WALK IT OUT.',(0,CUR-.032,3.52),.36,red,(90,0,0),.004)
    X=5.38; boxes([((X-.05,-4.25,2.12),(X,-2.35,2.98))],[cr],'sg2',.015); boxes([((X-.035,-4.31,2.06),(X+.01,-2.29,3.04))],[gd],'sgf2',.015); text('YOU STAIN IT,',(X-.055,-3.30,2.73),.25,ink,(90,0,-90),.003); text('YOU BUY IT.',(X-.055,-3.30,2.37),.25,red,(90,0,-90),.003)
def build(people=True,shirts=True,counter=True,hang=(0,1,2,3),sheer=1.,dim=1.):
    """dim: 1 the shop; .3 the house lights go down and the runway comes up"""
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.80,.86,1.,1); b.inputs[1].default_value=.55*(.12+.88*dim)
    wall=mat('Wall',(.60,.72,.66),.85); wall2=mat('Dado',(.36,.50,.46),.6); trim=mat('Trim',(.92,.88,.78),.5); ceil=mat('Ceil',(.90,.87,.80),.9); fl=planks('Floor',(.42,.23,.11),(.34,.18,.085)); wh=mat('Runway',(.90,.89,.88),.16,Coat_Weight=.8,Coat_Roughness=.06); edge=mat('RunEdge',(.05,.04,.06),.4); lamp=mat('RunLamp',(1,.90,.70),.4,emit=6.); gd=mat('SignGold',(.95,.66,.22),.25,1.)
    box((-5.4,-6.4,-.05),(5.4,6.2,0),fl); box((-5.5,-6.5,4.5),(5.5,6.3,4.6),ceil)
    boxes([((-5.5,-6.5,0),(-5.4,6.3,4.5)),((5.4,-6.5,0),(5.5,6.3,4.5)),((-5.4,CUR+.12,0),(-1.62,CUR+.22,4.5)),((1.62,CUR+.12,0),(5.4,CUR+.22,4.5)),((-1.62,CUR+.12,3.15),(1.62,CUR+.22,4.5))],[wall],'walls'); boxes([((-5.4,-6.4,0),(-5.36,CUR+.12,1.0)),((5.36,-6.4,0),(5.4,CUR+.12,1.0)),((-5.4,CUR+.08,0),(-1.7,CUR+.12,1.0)),((1.7,CUR+.08,0),(5.4,CUR+.12,1.0))],[wall2],'dado'); boxes([((-5.4,-6.4,1.0),(-5.33,CUR+.12,1.06)),((5.33,-6.4,1.0),(5.4,CUR+.12,1.06)),((-5.4,CUR+.05,1.0),(-1.7,CUR+.12,1.06)),((1.7,CUR+.05,1.0),(5.4,CUR+.12,1.06)),((-5.4,-6.4,4.36),(-5.30,CUR+.12,4.5)),((5.30,-6.4,4.36),(5.4,CUR+.12,4.5)),((-5.4,CUR+.0,4.36),(5.4,CUR+.12,4.5)),((-1.80,CUR+.0,RZ),(-1.62,CUR+.12,3.25)),((1.62,CUR+.0,RZ),(1.80,CUR+.12,3.25))],[trim],'trim',.008)
    dk=mat('Backstage',(.012,.008,.012),.9); boxes([((-1.7,6.9,0),(1.7,7.0,4)),((-1.75,CUR+.2,0),(-1.7,7,4)),((1.7,CUR+.2,0),(1.75,7,4))],[dk],'back'); box((-1.7,CUR,0),(1.7,7,RZ),wh)
    # the runway
    boxes([((-1.4,END,RZ-.05),(1.4,CUR+.2,RZ)),],[wh],'run',.012); boxes([((-1.36,END+.04,0),(1.36,CUR,RZ-.05))],[edge],'runb'); boxes([((sx*1.375-.012,y,RZ-.115),(sx*1.375+.012,y+.20,RZ-.075)) for sx in(-1,1) for y in np.arange(END+.1,CUR-.2,.40)]+[((x,END+.012,RZ-.115),(x+.20,END+.036,RZ-.075)) for x in np.arange(-1.25,1.2,.40)],[lamp],'lamps')
    curtain(); signs()
    # the street side: two windows and a door, and a bright day
    fr=mat('ShopFrame',(.30,.012,.075),.35,Coat_Weight=.6); boxes([((-5.4,-6.5,0),(-1.0,-6.36,.55)),((1.0,-6.5,0),(5.4,-6.36,.55)),((-.98,-6.47,0),(-.90,-6.40,3.3)),((.90,-6.47,0),(.98,-6.40,3.3)),((-.98,-6.47,2.55),(.98,-6.40,2.63)),((-5.4,-6.5,3.35),(5.4,-6.36,4.5))]+[((x-.06,-6.5,.5),(x+.06,-6.36,3.4)) for x in(-5.34,-3.1,-1.0,1.0,3.1,5.34)],[fr],'front',.01); boxes([((-.8,-6.3,0),(.8,-5.5,.012))],[mat('Mat',(.12,.10,.09),.9)],'gap')
    sky=mat('Sky',(.72,.86,1.),1.,emit=2.6); box((-12,-17.1,-1),(12,-17,12),sky); pv=mat('Pave',(.55,.52,.48),.9,emit=.55); box((-12,-17,-.06),(12,-6.5,-.02),pv); r=random.Random(5); cols=((.80,.45,.35),(.90,.76,.50),(.55,.68,.72),(.78,.60,.66)); x=-11
    i=0
    while x<11: w=r.uniform(2.4,3.6); h_=r.uniform(4,7.5); c=cols[i%4]; box((x,-16.6,0),(x+w-.05,-15.6,h_),mat('Hs%d'%i,c,.9,emit=.75)); boxes([((x+.3+q*.95,-15.62,1.0+1.7*z),(x+.9+q*.95,-15.58,2.0+1.7*z)) for q in range(int((w-.5)/.95)) for z in range(int(h_/1.8))],[mat('Hw%d'%i,(.20,.26,.34),.4,emit=.4)],'hw'); x+=w; i+=1
    # rails and shelves of clothes along the walls
    P1=((.70,.16,.14),(.86,.55,.20),(.90,.82,.62),(.24,.38,.48),(.12,.16,.24),(.52,.26,.36)); P2=((.20,.38,.30),(.80,.72,.55),(.62,.30,.14),(.30,.22,.40),(.88,.62,.62))
    if 0 in hang: rail((-4.75,-3.2,0),90,P1,1,18,1.9)
    if 1 in hang: rail((-4.75,-.6,0),90,P2,2,18,1.9)
    if 2 in hang: rail((-4.75,2.2,0),90,P1[::-1],3,18,1.9)
    if 3 in hang: rail((4.75,1.0,0),90,P2[::-1],4,18,1.9); rail((4.75,3.4,0),90,P1,5,16,1.7)
    for i,(k,(x,y)) in enumerate(SEATS.items()): chair((x,y,0),90 if x>0 else -90) if False else chair((x,y,0),-90 if x>0 else 90)
    # shirts on the wall behind the counter
    if shirts:
        w=fabric('ShirtW',(.90,.90,.89),.8,500,.25)
        st=mat('Rail',(.80,.62,.30),.22,1.); boxes([((5.30,-4.6,1.92),(5.33,-2.0,1.95))],[st],'shr')
        for i in range(4): e=shirt(w,1.,i); e.location=(5.27,-4.25+.62*i,1.88); e.rotation_euler=(0,0,-pi/2)
    if counter:
        wood=mat('CounterW',(.20,.07,.035),.32,Coat_Weight=.5); top=mat('CounterT',(.86,.82,.74),.18,Coat_Weight=.6); boxes([((CX,-4.4,0),(CX+.60,-2.2,TOP-.05))],[wood],'cnt',.01); boxes([((CX-.02,-4.3+.52*i,.14),(CX+.01,-3.86+.52*i,TOP-.16)) for i in range(4)],[mat('CounterP',(.27,.10,.05),.32,Coat_Weight=.5)],'pan',.01); boxes([((CX-.05,-4.45,TOP-.05),(CX+.65,-2.15,TOP))],[top],'ct',.012)
    # light: soft, from above the runway and from the street
    for y in(-1.2,1.6,4.2): area((0,y,4.4),(0,y,0),1.6,95*(1+1.5*(1-dim)),(1,.95,.86),1.2)
    area((0,-6.0,2.6),(0,0,1.0),6.0,260*(.12+.88*dim),(.86,.93,1.),2.4); area((4.3,-3.2,4.3),(4.0,-3.2,0),1.4,60*dim,(1,.92,.80)); area((-4.2,0,4.3),(-4.4,0,0),1.4,60*dim,(1,.92,.80),6.); area((4.2,2,4.3),(4.4,2,0),1.4,45*dim,(1,.92,.80),5.)
    return area
