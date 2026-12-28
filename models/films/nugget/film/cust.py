"""The hungry. b the businessman, f the foodie, t the trucker, n Nana."""
import bpy, math
from mathutils import Vector, Matrix
import uniform as U, nana as NA, folk as FO, people as Q
from people import mat, prim, link, fabric, cloth
from base import mesh
V=Vector
def napkin(h,g):
    """a white napkin tucked into the collar"""
    import numpy as np
    G=h.garments[g][0]; w=fabric('Bib',(.84,.83,.80),.9,500,.2); z1=h.rig.data.bones['Neck'].head_local.z-.012; P=[];F=[]; n,k=12,14
    def front(x,z): q=G[(np.abs(G[:,2]-z)<.025)&(np.abs(G[:,0]-x)<.03)]; return float(q[:,1].min()) if len(q) else -.12
    for i in range(k+1):
        u=i/k; z=z1-.30*u; hw=.035+.105*min(1,u*1.6)
        for j in range(n+1): x=hw*(2*j/n-1); P.append((x,min(front(x,z),front(x*.6,z))-.010-.006*math.cos(j*1.9)*u-.004*u,z+(.018*abs(2*j/n-1)*(1-u))))
    F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)]; o=mesh('bib',P,F,w); o.modifiers.new('s','SOLIDIFY').thickness=.002; h.rigid('Spine2',[o],'bib')
def business(): h=U.man('asian',.3,'average','skin_middleage_asian_male.jpg','hair_short04','outfit_male_elegantsuit01',(.10,.13,.22),base={'mouth-corner-puller':.2}); napkin(h,'outfit_male_elegantsuit01'); return h
def trucker():
    h=U.man('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02',U.CS1,(.42,.045,.030),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-square':.5,'cheek/l-cheek-volume-incr':.6,'cheek/r-cheek-volume-incr':.6,'stomach/stomach-pregnant-incr':.7,'chin/chin-prominent-incr':.3},{}); U.cap(h,(.06,.16,.08),band=(.75,.72,.62)); return h
MAKE=dict(b=business,f=U.shopper,t=trucker,n=NA.nana)
def trucker_cap(h,a=(.05,.16,.07),b=(.72,.70,.62)):
    """foam front, mesh back, bill"""
    import numpy as np
    sk=h.sk; z=sk['top']-.066; R=Q.band_radius(sk,z,.013,.015); c=V((0,sk['y'],z)); m=mat('CapA',b,.8); d=mat('CapB',a,.8); n=48; k=12; pi=math.pi; tl=Matrix.Rotation(math.radians(-6),3,'X')
    P=[tuple(c+tl@V((R(2*pi*j/n)*math.cos(2*pi*j/n)*math.cos(i/k*pi/2)**.55,R(2*pi*j/n)*math.sin(2*pi*j/n)*math.cos(i/k*pi/2)**.55,(.088+.016*max(0,-math.sin(2*pi*j/n)))*math.sin(i/k*pi/2)))) for i in range(k+1) for j in range(n)]
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; o=mesh('cap',P,F,d); o.data.materials.append(m); o.data.polygons.foreach_set('material_index',[1 if 26<=i%n<=45 else 0 for i in range(len(F))]); L=[o]; P=[];w=22; A=[-pi/2+(-.95+1.9*j/w) for j in range(w+1)]
    for i in range(8):
        u=i/7
        for x in A: e=max(0,math.cos((x+pi/2)/.95*pi/2))**.6; q=R(x)+.072*u*e; P.append(tuple(c+tl@V((q*math.cos(x),q*math.sin(x),.004-.020*u*e-.010*(abs(math.cos(x))**2)*u))))
    o=mesh('bill',P,[(i*(w+1)+j,i*(w+1)+j+1,(i+1)*(w+1)+j+1,(i+1)*(w+1)+j) for i in range(7) for j in range(w)],d); o.modifiers.new('t','SOLIDIFY').thickness=.003; L.append(o); h.rigid('Head',L,'cap')
def tache(h,col=(.10,.045,.02)):
    import random, numpy as np; from setpieces import curves
    mc=h.sk_mouth; r=random.Random(2); L=[]
    for i in range(420):
        sd=r.choice((-1,1)); x0=r.uniform(.001,.030); a=r.uniform(-.004,.004); q=[(sd*(x0+.010*u),mc.y-.006-.007*math.sin(u*2.2+.3)+.012*(x0/.03)**2,mc.z+.0185+a-.014*u-.006*(x0/.03)**2) for u in np.linspace(0,1,6)]; L.append((q,False))
    h.weld('tache',curves(L,.0008,mat('Tache',col,.6),'tache',1),'Head')
def trucker():
    h=U.man('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02',U.CS1,(.42,.045,.030),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-square':.5,'cheek/l-cheek-volume-incr':.6,'cheek/r-cheek-volume-incr':.6,'stomach/stomach-pregnant-incr':.7,'chin/chin-prominent-incr':.3},{}); trucker_cap(h); tache(h); return h
def phone():
    k=mat('PhoneK',(.012,.012,.014),.15,Coat_Weight=1.); c=mat('PhoneC',(.85,.25,.40),.35); L=prim('box',V((0,0,.02)),(.074,.009,.152),c,bevel=.004,name='phone'); e=link(bpy.data.objects.new('phone',None)); e.rotation_mode='QUATERNION'; q=prim('cyl',V((.018,-.0052,.075)),(.018,.018,.003),k,(math.pi/2,0,0),.0005); L.parent=q.parent=e; return e
MAKE['t']=trucker
def tan(k):
    """hold bright skin back under the daylight from the windows"""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('tan'): continue
        t=m.node_tree
        for n in list(t.nodes):
            if n.type=='TEX_IMAGE' and n.image and 'skin_' in n.image.name:
                L=list(n.outputs[0].links)
                if not L: continue
                x=t.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=k; to=[l.to_socket for l in L]; t.links.new(n.outputs[0],x.inputs[0]); [t.links.new(x.outputs[0],s) for s in to]; m['tan']=1
def _t(f,k):
    def go(): h=f(); tan(k); return h
    return go
for _w,_k in dict(b=(.66,.58,.50),t=(.72,.62,.55),n=(.74,.64,.57)).items(): MAKE[_w]=_t(MAKE[_w],_k)
