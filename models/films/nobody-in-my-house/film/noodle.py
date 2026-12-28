"""Pasta that used to be something else: the tongue's droop, the sword's droop, the noodle on the dealer's lip, the noodles in the wallet."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat
from motion import smooth as S
V=Vector; pi=math.pi
def pasta(): return bpy.data.materials.get('Pasta1') or mat('Pasta1',(.90,.70,.34),.28,Coat_Weight=.6,Coat_Roughness=.15,Subsurface_Weight=.25,Subsurface_Scale=.004)
def tubes(o,L,r,n=6):
    me=o.data; me.clear_geometry(); VV=[];F=[]
    for P in L:
        if len(P)<2: continue
        k=len(VV); m=len(P); a0=None
        for i,p in enumerate(P):
            d=(P[min(m-1,i+1)]-P[max(0,i-1)]); d=d.normalized() if d.length>1e-7 else V((0,0,1)); a=(a0-d*a0.dot(d)) if a0 else d.orthogonal(); a=a.normalized() if a.length>1e-5 else d.orthogonal().normalized(); a0=a; b=d.cross(a); VV+=[tuple(p+(a*math.cos(2*pi*j/n)+b*math.sin(2*pi*j/n))*r) for j in range(n)]
        F+=[(k+i*n+j,k+i*n+(j+1)%n,k+(i+1)*n+(j+1)%n,k+(i+1)*n+j) for i in range(m-1) for j in range(n)]
    me.from_pydata(VV,[],F); me.shade_smooth(); me.update()
def ob(name='runnerNoodles'): o=link(bpy.data.objects.new(name,bpy.data.meshes.new('noodles'))); o.data.materials.append(pasta()); return o
def split_blade(ka,t0,fr,T,hide):
    """the steel leaves the sword at t0; grip and guard stay"""
    me=ka.data; c=np.array([max(me.vertices[v].co.z for v in p.vertices) for p in me.polygons]); lo=np.array([min(me.vertices[v].co.z for v in p.vertices) for p in me.polygons]); keep=c<.1235
    b=ka.copy(); b.data=me.copy(); b.animation_data_clear() if 0 else None; link(b); b.name='hilt'
    import bmesh
    for o,k in((b,keep),(ka,~keep)):
        bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[f for f,q in zip(bm.faces,k) if not q],context='FACES'); bm.to_mesh(o.data); bm.free()
    b.animation_data_clear(); b.parent=ka; b.matrix_parent_inverse=Matrix(); b.matrix_basis=Matrix(); b.location=(0,0,0); b.rotation_quaternion=(1,0,0,0); b.scale=(1,1,1)
    for f in fr: hide(ka,T(f)<t0,f)
class Droop:
    def __init__(s,grip,t0,n=17,L=.80,off=99):
        s.off=off; s.g,s.t0,s.o,s.L=grip,t0,ob(),L; r=random.Random(5); s.k=[(r.gauss(0,.006),r.gauss(0,.011),r.uniform(.85,1.08),r.uniform(0,6),r.gauss(0,.10)) for _ in range(n)]
    def tick(s,t):
        if t<s.t0 or t>=s.off: s.o.data.clear_geometry(); return
        M=s.g(t); R=M.to_3x3(); B=R@V((0,0,1)); u=t-s.t0; dr=1-math.exp(-max(0,u-.06)*4.2); P=[]
        for x,y,l,ph,sd in s.k:
            p=M@V((x,y,.12)); d=B.copy(); L=[p.copy()]; m=30; ds=s.L*l/m
            for i in range(m):
                q=i/m; bend=min(1,dr*(q*2.6)**.8*1.25); d=(B*(1-bend)+V((sd+.05*math.sin(u*7+ph)*dr,(.30+sd)*(1-q),-1))*bend).normalized(); p=p+d*ds; p.z=max(p.z,.01); L.append(p.copy())
            P.append(L)
        tubes(s.o,P,.0042)
def sagging(P,u,lash,a,b):
    """the stretched tongue, once it is only a noodle, sags in the middle"""
    if not P or u<=0: return P
    k=(1-math.exp(-u*2.2)); n=len(P); return [p+V((0,0,-.42*k*math.sin(pi*i/(n-1))+.05*math.exp(-u*3)*math.sin(u*26)*math.sin(pi*i/(n-1)))) for i,p in enumerate(P)]
class Limp:
    """one long noodle hanging from a lip"""
    def __init__(s,at,off): s.at,s.off,s.o=at,off,ob()
    def tick(s,t):
        if t>s.off: s.o.data.clear_geometry(); return
        p=s.at(t); L=[]
        for k in range(3):
            q=p+V((.018*(k-1),.0,0)); d=V((.1*(k-1),1,.0)); M=[q.copy()]
            for i in range(34):
                w=min(1,i/5); g=d*(1-w)+V((.10*math.sin(i*.4+k*2+t*2.2),.05*math.sin(t*3+i*.3+k),-1))*w; q=q+g.normalized()*(.0165-.002*k); 
                if q.z<.925: q.z=.925; q=q+V((.012*math.sin(i+k),.012,0))
                M.append(q.copy())
            L.append(M)
        tubes(s.o,L,.0052,8)
class Purse:
    """noodles that come out of an opened wallet"""
    def __init__(s,at,t0): s.at,s.t0,s.o=at,t0,ob(); r=random.Random(3); s.k=[(r.uniform(-.045,.045),r.uniform(.10,.30),r.uniform(0,6),r.gauss(0,.35)) for _ in range(22)]
    def tick(s,t):
        u=1-math.exp(-max(0,t-s.t0)*3.2)
        if u<=.01: s.o.data.clear_geometry(); return
        M=s.at(t); L=[]
        for x,l,ph,sd in s.k:
            p=M@V((x,.030,.0)); d=(M.to_3x3()@V((sd*.6,1,.45))).normalized(); Q=[p.copy()]
            for i in range(24): w=min(1,(i/24)*2.4); p=p+(d*(1-w)+V((sd*.3+.10*math.sin(i*.5+ph+t*2),0,-1))*w).normalized()*(l*u/24); Q.append(p.copy())
            L.append(Q)
        tubes(s.o,L,.0040)
