"""frogid.py : how a reader tells the four Yakuza frogs apart (Ken, December 31, 2026). Lime, the dealer, always has a visor. Dart, the small one, has a lighter grey suit and a scar over his eye.
Rock Salt reads by his size, and the Boss is the Boss. mark(h, kind) goes on every frog straight after frogs.frog(kind); any chapter with these frogs can use it. The ink rules are 'Visor', 'Scar' and 'SuitDart' in ../film/ink.py"""
import bpy,math
import numpy as np
from mathutils import Vector as V
from people import mat,prim,link
import frogs as FR
pi=math.pi; EC,ER=FR.EC,FR.ER
def mesh(n,P,F,m,th=.004):
    me=bpy.data.meshes.new(n); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new(n,me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=th; return o
def visor(h):
    """a card dealer's eyeshade: a band round both eyes and a stiff brim over them"""
    a,b=EC[0]+ER+.012,ER+.030; y0=EC[1]+.012; z0=EC[2]+ER*.62; n=72; w=.034; Q=lambda t,r=0:((a+r)*math.sin(t),y0-(b+r)*math.cos(t))      # t=0 is the front
    P=[];F=[]
    for t in np.linspace(-pi,pi,n+1): x,y=Q(t); P+=[tuple(h.P_((x,y,z0))),tuple(h.P_((x*.98,y,z0+w)))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; band=mesh('visorband',P,F,mat('VisorBand',(.90,.89,.86),.8))
    P=[];F=[]; m=5; T=np.linspace(-1.30,1.30,n+1)
    for t in T:
        k=math.cos(t/1.30*pi/2)**.55
        for j in range(m+1): u=j/m; x,y=Q(t); P.append(tuple(h.P_((x*(1+.10*u*k),y-.170*u*k,z0+.006-.030*u*k+.010*math.cos(t)*u))))
    F=[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)]; brim=mesh('visorbrim',P,F,mat('VisorBrim',(.03,.30,.06),.2,Coat_Weight=.6),.005)
    h.rigid('Head',[band,brim],'visor')
def scar(h):
    """a cut across his left eye, from the lid down to the cheek, with stitches"""
    me=h.parts['froghead'].data; O=np.array(h.P_((0,0,0))); v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=(v.reshape(-1,3)-O)/h.k
    d=V((.50,-.86,.06)).normalized(); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side); c=V(EC); m=mat('ScarInk',(.01,.005,.005),.8); L=[]; S=lambda i:.010*math.sin(i*1.3)
    lid=[c+(d*math.cos(g)+up*math.sin(g))*(ER*1.13)+side*(.010-.012*q) for q,g in((q,math.radians(98-62*q)) for q in np.linspace(0,1,9))]
    def skin(x,z): k=(np.abs(v[:,0]-x)<.007)&(np.abs(v[:,2]-z)<.007)&(v[:,1]<.0); return V((x,v[k,1].min()-.003,z)) if k.any() else None
    ck=[c+(d*math.cos(g)+up*math.sin(g))*(ER*1.13)+side*(.004+.014*q) for q,g in((q,math.radians(-34-38*q)) for q in np.linspace(0,1,4))]; ck+=[p for p in(skin(EC[0]+.030+.022*q,EC[2]-ER-.006-.045*q) for q in np.linspace(0,1,8)) if p]      # over the lower lid, then down the cheek
    from base import tube
    for A in(lid,ck):
        if len(A)<3: continue
        n=len(A); L.append(tube([tuple(h.P_(tuple(p))) for p in A],[.0072*h.k*(.35+.65*math.sin(pi*(.15+.7*i/(n-1)))) for i in range(n)],m,8))
        for i in((n//2,) if A is lid else(3,n//2+1,n-2)): t=(A[i+1]-A[i-1]).normalized(); f=(d if A is lid else V((.3,-.95,0))); s=t.cross(f).normalized()*.021; L.append(tube([tuple(h.P_(tuple(A[i]-s))),tuple(h.P_(tuple(A[i]+f*.004))),tuple(h.P_(tuple(A[i]+s)))],[.0046*h.k]*3,m,6))
    h.rigid('Head',L,'scar')
def mark(h,kind):
    if kind=='deal': visor(h)
    if kind=='small':
        scar(h)
        for o in list(h.parts.values()):      # a light grey, whatever the light does
            for i,q in enumerate(o.data.materials):
                if q and q.name.startswith('outfit_toigo_male'): c=q.copy(); c.name='outfit_toigo_male_SuitDart'; o.data.materials[i]=c
    return h
