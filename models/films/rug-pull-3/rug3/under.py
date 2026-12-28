"""Under the street: the brick tunnel, the puzzle door, the Omega Thread, and the heaps of bags and rugs."""
import bpy,bmesh,math,random
import numpy as np
from mathutils import Vector,Matrix,noise
from setpieces import *
import street as ST, setpieces as S
V=Vector
GOLD=(1.,.62,.16); ORANGE=(1.,.24,.015); GREEN=(.15,1.,.25)
def world(c=(.020,.026,.040)):
    w=bpy.data.worlds.new('U'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1)
def point(at,watts,col=(1,.62,.30),r=.06):
    l=bpy.data.lights.new('P','POINT'); l.energy=watts; l.color=col; l.shadow_soft_size=r; o=link(bpy.data.objects.new('P',l)); o.location=at; return l
def area(at,to,watts,size,col):
    l=bpy.data.lights.new('A','AREA'); l.shape='DISK'; l.size=size; l.energy=watts; l.color=col; o=link(bpy.data.objects.new('A',l)); o.visible_camera=False; o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); return l
def glow(name,col,e): m=mat(name,col,.5,emit=e); m.cycles.emission_sampling='NONE'; return m
def key(idb,path,fn,fr,fps):
    for f in fr: setattr(idb,path,fn((f-1)/fps)); idb.keyframe_insert(path,frame=f)
def litter(n,c,r0,r1,seed=1,avoid=()):
    r=random.Random(seed); fl=ST.bag_mesh(.16,False); ps=[ST.puff_mesh(k) for k in range(5)]
    for k in range(n*5):
        a,d=r.uniform(0,6.28),r.uniform(r0,r1); x,y=c[0]+d*math.cos(a),c[1]+d*math.sin(a)
        if any((x-u)**2+(y-w)**2<q*q for u,w,q in avoid): continue
        if k<n: o=link(bpy.data.objects.new('empty',fl)); o.location=(x,y,.022); o.rotation_euler=(math.radians(-90+r.uniform(-7,7)),r.uniform(-.08,.08),r.uniform(0,6.28))
        else: o=link(bpy.data.objects.new('crumb',ps[k%5])); o.location=(x,y,.009); o.rotation_euler=(r.uniform(0,6),0,r.uniform(0,6))
# ---------- the tunnel runs along Y
def tunnel():
    world((.012,.016,.022)); br=texmat('TBrick','medieval_red_brick',1.9,(.75,.66,.60)); fl=texmat('TFloor','rock_tile_floor',2.4,(.55,.55,.55),bump=1.5); wet=mat('Water',(.02,.028,.022),.04,Coat_Weight=1.); n=28; R=1.55; H=.95; Y0,Y1=-14,24
    P=[(R,0)]+[(R*math.cos(math.pi*k/n),H+R*math.sin(math.pi*k/n)) for k in range(n+1)]+[(-R,0)]; me=bpy.data.meshes.new('tube'); me.from_pydata([(x,y,z) for y in(Y0,Y1) for x,z in P],[],[(k,k+1,len(P)+k+1,len(P)+k) for k in range(len(P)-1)]); me.materials.append(br); link(bpy.data.objects.new('tube',me))
    box((-R,Y0,-.1),(R,Y1,0),fl); box((.62,Y0,-.05),(1.12,Y1,.004),wet)
    box((-2,Y1-.1,-.1),(2,Y1,3),mat('End',(.004,.004,.004),1.))
    rb=mat('Pipe',(.20,.09,.05),.5,.7)
    for x,z,r in((-1.44,1.55,.07),(-1.40,1.75,.045),(1.42,1.62,.055)): link(bpy.data.objects.new('pipe',curves([([(x,Y0,z),(x,Y1,z)],False)],r,rb,'pipe',4)))
    for y in range(-14,24,2): link(bpy.data.objects.new('rib',curves([([(R*.985*math.cos(math.pi*k/n),y+.5,H+R*.985*math.sin(math.pi*k/n)) for k in range(n+1)],False)],.035,rb,'rib',2)))
    cage=mat('Cage',(.05,.05,.05),.4,.8); bulb=glow('Bulb',(1,.72,.38),14)
    for k,y in enumerate(range(-12,24,3)):
        x=.0; z=H+R-.17; ob=link(bpy.data.objects.new('bulb',__import__('cast').sphere((x,y,z),.055,bulb,'bulb'))); link(bpy.data.objects.new('cage',curves([([(x+.085*math.cos(a)*math.cos(b),y+.085*math.sin(a)*math.cos(b),z+.02+.10*math.sin(b)) for b in np.linspace(-1.5,1.2,9)],False) for a in np.linspace(0,6.28,7)[:-1]],.005,cage,'cage',1))); ob.visible_shadow=False; point((x,y,z-.10),24,(1,.66,.34),.06)
# ---------- the chamber: the door is in the wall at y=5
DW=2.15; DH=3.3; TX,TY=.10,6.90
def split(ob,side):
    """the half of a mesh left (-1) or right (1) of the middle"""
    bm=bmesh.new(); bm.from_mesh(ob); bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(0,0,0),plane_no=(side,0,0),clear_inner=True); me=bpy.data.meshes.new('half'); me.materials.append(ob.materials[0]); bm.to_mesh(me); bm.free(); return me
def text_mesh(s,at,size,m,depth,align='CENTER'):
    o=text(s,at,size,m,depth=depth,align=align); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); return me
def chamber(fr,fps,door=0.,solved=None,thread=True,gold=1.,lanterns=125):
    """door: 0 shut .. 1 open, number or function of time; solved: when the ? turns into a 0"""
    world(); f=door if callable(door) else (lambda t:door)
    st=texmat('Stone','large_sandstone_blocks_01',2.6,(.62,.56,.48),bump=1.6); fl=texmat('CFloor','rock_tile_floor',2.6,(.60,.55,.50),bump=1.5); tr=texmat('Trim','brushed_concrete',2.,(1.0,.86,.66)); dk=texmat('DoorStone','brushed_concrete',2.4,(.42,.38,.36))
    box((-6.5,-9,-.1),(6.5,11,0),fl); box((-6.5,5,0),(-DW,5.7,7.5),st); box((DW,5,0),(6.5,5.7,7.5),st); box((-DW,5,DH),(DW,5.7,7.5),st); box((-6.9,-9,0),(-6.5,5,7.5),st); box((6.5,-9,0),(6.9,5,7.5),st); box((-6.9,-9.4,0),(6.9,-9,7.5),st); box((-6.9,-9.4,7.5),(6.9,11,7.6),st)
    for x in(-DW-.32,DW): box((x,4.80,0),(x+.32,5.02,DH+.32),tr,bevel=.03)
    box((-DW-.55,4.74,DH),(DW+.55,5.02,DH+.38),tr,bevel=.03)
    for sx in(-1,1):   # pillars
        for y in(3.9,-.4,-4.6):
            x=sx*5.2; bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=7.5,vertices=40,location=(x,y,3.75)); o=bpy.context.object; o.data.materials.append(st); o.data.shade_smooth(); box((x-.6,y-.6,0),(x+.6,y+.6,.35),tr,bevel=.04)
    gm=mat('OGold',(.85,.52,.15),.32,.9,Emission_Strength=0.); 
    link(bpy.data.objects.new('omega',text_mesh('Ω',(0,4.99,4.98),2.1,gm,.05)))
    link(bpy.data.objects.new('motto',text_mesh('SOLVE THE SOLUTIONS',(0,4.73,DH+.19),.215,gm,.006)))
    L=[link(bpy.data.objects.new('leaf',None)) for _ in(0,1)]; q=glow('Puzzle',ORANGE,1.4); g=glow('Solved',GREEN,1.8); eq=text_mesh('1 RUG − 1 RUG =',(1.18,5.115,2.12),.435,q,.012,'RIGHT')
    for e,sd in zip(L,(-1,1)):
        x0,x1=sorted((0,sd*(DW+.1))); box((x0,5.14,0),(x1,5.44,DH+.1),dk,bevel=.012).parent=e
        for a,b,c,d in((.10,.22,DW-.12,1.45),(.10,2.78,DW-.12,3.18)): u,v=sorted((sd*a,sd*c)); box((u,5.115,b),(v,5.16,d),dk,bevel=.02).parent=e
        link(bpy.data.objects.new('eq',split(eq,sd))).parent=e; key(e,'location',lambda t,sd=sd:(sd*(DW+.02)*f(t),.0,0),fr,fps); ST.linear(e)
    for s,m,on in(('?',q,lambda t:solved is None or t<solved),('0',g,lambda t:solved is not None and t>=solved)):
        o=link(bpy.data.objects.new('ans',text_mesh(s,(1.52,5.10,2.12),.50,m,.016))); o.parent=L[1]; key(o,'hide_render',lambda t,on=on:not on(t),fr,fps)
    # banners and rolled rugs
    ms=[ST.rug_mat('teal',ST.TEAL,3),ST.rug_mat('persian',ST.PERSIAN,7),ST.rug_mat('cream',ST.CREAM,5),ST.rug_mat('plum',ST.PLUM,9)]
    for x,m in((-3.75,ms[1]),(3.75,ms[0])): hang((x,4.93),1.45,1.0,3.9,m)
    for sx in(-1,1):
        imported(DL+'wooden_lantern_01/wooden_lantern_01.gltf',(sx*2.95,4.35,.62),20*sx,1.3); box((sx*2.95-.24,4.11,0),(sx*2.95+.24,4.59,.62),tr,bevel=.03); point((sx*2.95,4.05,1.05),lanterns,(1,.55,.22),.10)
        for k in range(3): bpy.ops.mesh.primitive_cylinder_add(radius=.12,depth=1.75,vertices=24,location=(sx*(4.35+k*.05),3.2-.27*k,.87),rotation=(math.radians(5),math.radians(-9*sx),k)); o=bpy.context.object; o.data.materials.append(ms[(k+(sx>0))%4]); o.data.shade_smooth()
    area((1.5,-1.0,7.2),(0,2.2,0),420,2.2,(.55,.70,1.))      # a cold shaft from the street
    point((0,-6.,4.6),150,(1,.60,.30),.4); area((-2.5,-4.5,5.5),(0,2,1.),120,2.5,(1,.78,.55))
    # ---- the room behind
    rm=texmat('RoomStone','large_sandstone_blocks_01',2.6,(.80,.72,.60)); box((-3.2,5.7,0),(-2.9,11,7.5),rm); box((2.9,5.7,0),(3.2,11,7.5),rm); box((-3.2,10.7,0),(3.2,11,7.5),rm)
    if thread:
        tm=glow('Thread',(1.,.55,.10),3.2); r=random.Random(5); P=[]
        for k in range(44):
            a=6.2832*k/44; R=r.uniform(1.0,2.75); P.append(([(TX+R*u*u*math.cos(a),TY+max(R*math.sin(a),-1.0)*u*u,2.35+4.9*u) for u in np.linspace(0,1,14)],False))
        for x,i in((-1.75,0),(0.1,1),(1.95,3)): hang((x,10.62),1.35,.9,3.6,ms[i])
        link(bpy.data.objects.new('fan',curves(P,.0045,glow('Fan',(1.,.55,.10),1.6),'fan',1)))
        if gold: 
            for z,w in((2.9,190),(1.3,45)):
                l=point((TX,TY+.05,z),w,(1,.70,.34),.12)
                if callable(gold): key(l,'energy',lambda t,w=w:w*gold(t),fr,fps)
        return tm
def hang(xy,w,z0,z1,m,name='banner'):
    nx=18; x0,y0=xy; me=bpy.data.meshes.new(name); me.from_pydata([(x0-w/2+w*i/nx,y0+.025*math.sin(i*1.4+x0)-.02,z) for i in range(nx+1) for z in(z0,z1)],[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)]); u=me.uv_layers.new()
    for l,lp in zip(u.data,me.loops): i,j=divmod(lp.vertex_index,2); l.uv=(j,i/nx)
    me.shade_smooth(); me.materials.append(m); return link(bpy.data.objects.new(name,me))
class Thread:
    """a glowing thread along path(t), a list of control points"""
    N=90
    def __init__(s,path,m,fr,fps,r=.0075):
        s.p,s.r=path,r; F=[(k*6+j,k*6+(j+1)%6,k*6+6+(j+1)%6,k*6+6+j) for k in range(s.N-1) for j in range(6)]; me=bpy.data.meshes.new('thread'); me.from_pydata(s.at(0).tolist(),[],F); me.materials.append(m); me.shade_smooth(); s.ob=link(bpy.data.objects.new('thread',me)); ST.baked(s.ob,fr,lambda f:s.at((f-1)/fps))
    def at(s,t):
        P=np.array([tuple(p) for p in s.p(t)],float); a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; g=np.linspace(0,a[-1],s.N); C=np.stack([np.interp(g,a,P[:,k]) for k in range(3)],1); k=np.array([1,2,3,2,1])/9.
        for _ in range(3): Q=np.vstack([2*C[0]-C[2:0:-1],C,2*C[-1]-C[-2:-4:-1]]); C=np.stack([np.convolve(Q[:,i],k,'valid') for i in range(3)],1)
        T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; A=np.cross(T,[.3,.9,.1]); A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9; B=np.cross(T,A); w=np.arange(6)*math.pi/3; return (C[:,None]+s.r*(np.cos(w)[None,:,None]*A[:,None]+np.sin(w)[None,:,None]*B[:,None])).reshape(-1,3)
# ---------- heaps
def plateau(c,R,H): return lambda x,y:H*np.maximum(0,1-(np.hypot(np.asarray(x)-c[0],np.asarray(y)-c[1])/R)**3.6)
def bag_heap(c,R,H,n,seed):
    r=random.Random(seed); fl=ST.bag_mesh(.20,False); full=ST.bag_mesh(.55,False); z=plateau(c,R,H); out=[]; m=56
    me=bpy.data.meshes.new('heap'); g=[(c[0]+R*k/16*math.cos(6.2832*j/m),c[1]+R*k/16*math.sin(6.2832*j/m)) for k in range(17) for j in range(m)]; me.from_pydata([(x,y,float(z(x,y))-.03+.02*noise.noise(V((x*6,y*6,1)))) for x,y in g],[],[(k*m+j,k*m+(j+1)%m,k*m+m+(j+1)%m,k*m+m+j) for k in range(16) for j in range(m)]); me.materials.append(mat('HeapIn',(.55,.09,.02),.5)); out.append(link(bpy.data.objects.new('heap',me)))
    for k in range(n):
        d=R*1.04*math.sqrt(r.random()); d=R*r.uniform(.70,1.03) if k%3 else d; a=r.uniform(0,6.28); x,y=c[0]+d*math.cos(a),c[1]+d*math.sin(a); e=.02; h=float(z(x,y)); N=V((-(float(z(x+e,y))-h)/e,-(float(z(x,y+e))-h)/e,1)).normalized()
        q=N.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(math.radians(-90+r.gauss(0,13)),4,'X')@Matrix.Rotation(r.gauss(0,.18),4,'Z'); o=link(bpy.data.objects.new('b',full if k%5==0 else fl)); o.matrix_world=Matrix.Translation(V((x,y,max(.02,h)))+N*r.uniform(.0,.035))@q; out.append(o)
    return out
def rug_heap(z,L,ms,seed=3):
    """rugs draped over the height function z; L: (x,y,turn)"""
    out=[]; nx,ny=44,30
    for i,(cx,cy,a) in enumerate(L):
        W,D=1.55,1.0; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); X=[];U=[]
        for p in range(nx+1):
            for q in range(ny+1):
                u,v=(p/nx-.5)*W,(q/ny-.5)*D; x=cx+u*ca-v*sa; y=cy+u*sa+v*ca; e=.10; s=float(z(x,y)+z(x+e,y)+z(x-e,y)+z(x,y+e)+z(x,y-e))/5; w=noise.noise(V((x*2.6+i*3,y*2.6,i)))+.5*noise.noise(V((x*6+i,y*6,i*2.))); X.append((x,y,max(.012+.004*i*.3,s+.007*i+.045*w*(1 if s>.08 else .25)+.02))); U.append((p/nx,q/ny))
        me=bpy.data.meshes.new('drape'); me.from_pydata(X,[],[(p*(ny+1)+q,(p+1)*(ny+1)+q,(p+1)*(ny+1)+q+1,p*(ny+1)+q+1) for p in range(nx) for q in range(ny)]); ul=me.uv_layers.new()
        for l,lp in zip(ul.data,me.loops): l.uv=U[lp.vertex_index]
        me.shade_smooth(); me.materials.append(ms[i%len(ms)]); o=link(bpy.data.objects.new('drape',me)); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.014; so.offset=1; out.append(o)
    return out
# ---------- thinking
SYM=['RUG²','√CHEESE','∫ RUG dx','1 − 1','π','÷ 9 A.M.','+40%','Ω','x = ?','∑','SHAG³','= 2 RUG?']
def maths(center,cam,fr,fps,on,drop=None,seed=2):
    """symbols circling their head; on(t) 0..1 how many are lit; after drop they fall and go out"""
    r=random.Random(seed); C=V(center); m=glow('Maths',ORANGE,1.5)
    for i,s in enumerate(SYM):
        o=text(s,(0,0,0),.082 if len(s)>2 else .125,m,depth=.002,font='Bold'); o.rotation_mode='QUATERNION'; a0=6.2832*i/len(SYM); h=(.30,-.10,.12)[i%3]+r.uniform(-.05,.05); vd=(V(cam)-C); vd.z=0; vd.normalize(); sd=V((-vd.y,vd.x,0)); fall=r.uniform(0,.35)
        for f in fr:
            t=(f-1)/fps; a=a0+t*.55; k=max(0,min(1,on(t)*len(SYM)-i)); p=C+sd*math.cos(a)*.62+vd*(.30*math.sin(a)-.05)+V((0,0,h+.03*math.sin(t*2+i))); spin=0
            if drop is not None and t>drop+fall: u=t-drop-fall; p.z-=2.2*u*u; spin=u*(2 if i%2 else -2); k*=max(0,1-u/.75)
            o.location=p; o.rotation_quaternion=(V(cam)-p).to_track_quat('Z','Y')@Matrix.Rotation(spin,4,'Z').to_quaternion(); o.scale=(max(k,1e-3),)*3; o.hide_render=k<.02
            for q in('location','rotation_quaternion','scale','hide_render'): o.keyframe_insert(q,frame=f)
        ST.linear(o)
