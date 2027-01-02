"""rats.py : ordinary rats, a lot of them. mesh(pose) one rat, nose to -Y, paws on z=0, 30 cm without the tail. Swarm(R, n, where) puts them somewhere at every moment."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from base import mat, link, tube
import food as FD
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
POSES=dict(   # spine heights, paws (y offsets front, back), how far the back is bent up
 run=dict(arch=.0,front=-.055,back=.060,lift=.0,st=1.12), gather=dict(arch=.030,front=.030,back=-.045,lift=.0,st=.90), stand=dict(arch=.008,front=.0,back=.0,lift=0.,st=1.), leap=dict(arch=-.004,front=-.085,back=.095,lift=.030,st=1.20))
def sdf(P,balls,caps,k=.020):
    d=None
    def add(e):
        nonlocal d
        if d is None: d=e; return
        h=np.clip(.5+.5*(d-e)/k,0,1); d=d*(1-h)+e*h-k*h*(1-h)
    for c,r in balls: add(np.sqrt(((P-np.array(c))**2).sum(-1))-r)
    for a,b,r0,r1 in caps: a,b=np.array(a),np.array(b); q=b-a; u=np.clip(((P-a)@q)/(q@q),0,1); add(np.sqrt(((P-a-u[...,None]*q)**2).sum(-1))-(r0+(r1-r0)*u))
    return d
def mats():
    f=FD.noisy('RatCoat',[(.30,(.045,.032,.024)),(.55,(.105,.078,.058)),(.75,(.19,.15,.115))],34,.78,.9,.004); return [f,mat('RatSkinP',(.62,.30,.25),.45,Subsurface_Weight=.2,Subsurface_Scale=.004),mat('RatEye',(.004,.003,.003),.05,Coat_Weight=1.),mat('RatIvory',(.88,.76,.42),.3)]
_m={}
def mesh(pose='stand'):
    if pose in _m:
        try: _m[pose].name; return _m[pose]
        except ReferenceError: pass
    from skimage.measure import marching_cubes
    p=POSES[pose]; s=p['st']; A=p['arch']; L=p['lift']; z=lambda y:.062+L+A*max(0,1-((y+.0)/.10)**2)
    Y=lambda y:y*s
    balls=[((0,Y(.085),z(.085)-.006),.050),((0,Y(.040),z(.040)),.060),((0,Y(-.010),z(-.01)),.054),((0,Y(-.055),z(-.055)),.045),((0,Y(-.095),z(-.095)+.004),.036),((0,Y(-.13),z(-.13)+.010),.033),((0,Y(-.158),z(-.158)+.003),.022),((0,Y(-.180),z(-.18)-.001),.0125)]; caps=[]
    for sx in(-1,1):
        caps+=[((sx*.030,Y(.070),z(.07)-.010),(sx*.040,Y(.055)+p['back']*.5,.028+L*.9),.030,.014),((sx*.040,Y(.055)+p['back']*.5,.028+L*.9),(sx*.040,Y(.05)+p['back'],.008+L*.7),.013,.008),((sx*.026,Y(-.075),z(-.075)-.012),(sx*.030,Y(-.080)+p['front'],.008+L*.8),.017,.008)]
    N=.0045; lo=np.array([-.085,-.25,-.01]); hi=np.array([.085,.19,.16]); ax=[np.arange(a,b,N) for a,b in zip(lo,hi)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); v,f,_,_=marching_cubes(sdf(G,balls,caps),0.); v=v*N+lo
    me=bpy.data.meshes.new('rat_'+pose); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); M=mats(); [me.materials.append(m) for m in M]; me.shade_smooth()
    yn=Y(-.18); pinkv=(v[:,1]<yn-.004)|(v[:,2]<.012+L*.7); fi=np.zeros(len(f),int); fi[pinkv[f].all(1)]=1; me.polygons.foreach_set('material_index',fi); FD.own(me); ob=link(bpy.data.objects.new('r',me)); O=[ob]
    from people import prim
    hz=z(-.13)+.010
    for sx in(-1,1):
        e=prim('sph',V((sx*.0235,Y(-.150),hz+.012)),(.0125,.0125,.0125),M[2],seg=14); O.append(e)
        q=prim('sph',V((sx*.030,Y(-.118),hz+.030)),(.034,.008,.036),M[1],(.25,0,sx*.55),seg=16); O.append(q)
        O.append(prim('box',V((sx*.0035,Y(-.18)+.000,z(-.18)-.014)),(.006,.003,.012),M[3],bevel=.001))
    T=[(.018*sin(u*6+len(pose)),Y(.125)+.26*u,max(.010,(z(.085)-.01)*(1-u*1.3)+L*u*2.)) for u in np.linspace(0,1,18)]; O.append(tube(T,[.0085*(1-.75*i/17) for i in range(18)],M[1],8,'tail'))
    o=FD.join(O,'rat'); me=o.data; me.name='rat_'+pose; bpy.data.objects.remove(o); me.use_fake_user=True; _m[pose]=me; return me
def put(at,yaw=0,pose='stand',s=1.35,pitch=0,roll=0):
    o=link(bpy.data.objects.new('rat',mesh(pose))); o.matrix_world=Matrix.Translation(V(at))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Scale(s,4); return o
class Swarm:
    """where(i, t) -> None, or (matrix without scale, pose name) for rat i at second t"""
    def __init__(s,R,n,where,size=1.35,seed=1):
        r=random.Random(seed); s.w=where; s.M={p:mesh(p) for p in POSES}; s.L=[(link(bpy.data.objects.new('rat',s.M['run'])),size*r.uniform(.78,1.18)) for _ in range(n)]; R.TICK.append(s.tick)
    def tick(s,t):
        for i,(o,k) in enumerate(s.L):
            q=s.w(i,t); o.hide_render=q is None
            if q: o.data=s.M[q[1]]; o.matrix_world=q[0]@Matrix.Scale(k,4)
def gait(u): return ('run','gather')[int(u*2)%2]
