"""The birds that cannot fly, and what they become. Sculpted in code: smooth blobs, turned into a mesh, with painted colours.
Hen, Penguin, Ostrich, Whale. All face -Y. pose(f, M, ...) sets a key for frame f. Ducks and the gull are in ducks.py and gull.py."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from skimage.measure import marching_cubes
from people import link, mat, prim, fabric
from air import mesh, painted
V=Vector; pi=math.pi
_m={}
def sculpt(name,parts,h,k=.05,smooth=True):
    """parts=[('e',centre,radii,colour) | ('c',a,b,ra,rb,colour)], h: grid step, k: how softly they melt together"""
    if name in _m and name in bpy.data.meshes: return link(bpy.data.objects.new(name,bpy.data.meshes[name]))
    lo=np.min([np.minimum(p[1],p[2] if p[0]=='c' else p[1])-np.max(p[2] if p[0]=='e' else p[3:5]) for p in parts],0)-4*h; hi=np.max([np.maximum(p[1],p[2] if p[0]=='c' else p[1])+np.max(p[2] if p[0]=='e' else p[3:5]) for p in parts],0)+4*h
    ax=[np.arange(a,b,h) for a,b in zip(lo,hi)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    def dist(p,Q):
        if p[0]=='e': r=np.array(p[2]); q=(Q-np.array(p[1]))/r; n=np.linalg.norm(q,axis=-1); g=np.linalg.norm(q/r,axis=-1)+1e-9; return n*(n-1)/g
        a,b=np.array(p[1]),np.array(p[2]); ab=b-a; t=np.clip(((Q-a)@ab)/(ab@ab),0,1); return np.linalg.norm(Q-a-t[...,None]*ab,axis=-1)-(p[3]+(p[4]-p[3])*t)
    acc=0
    for p in parts: acc=acc+np.exp(-np.clip(dist(p,G)/k,-60,60))
    d=-k*np.log(acc+1e-30); v,f,_,_=marching_cubes(d,0.,spacing=(h,)*3); v=v+lo; W=np.stack([np.exp(-np.clip(dist(p,v)/(k*.45),-60,60)) for p in parts],1); W/=W.sum(1,keepdims=True); C=W@np.array([p[-1] for p in parts],float)
    o=mesh(name,v,f[:,::-1].tolist(),None,True,C); _m[name]=1; return o
def plumage(name,rough=.8,scale=60.,bump=.5,dist=.012,sheen=.25):
    m=painted(name,rough,Sheen_Weight=sheen)
    if m.get('p'): return m
    m['p']=1; t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.5,.7); L.new(c.outputs['Object'],mp.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=scale; L.new(mp.outputs[0],v.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=dist; b.invert=True; L.new(v.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
def recolour(o,fn):
    me=o.data; n=len(me.vertices); P=np.empty(n*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); a=me.color_attributes['Color']; C=np.empty(n*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); C[:,:3]=np.clip(fn(P,C[:,:3]),0,1); a.data.foreach_set('color',C.ravel())
def eye(at,r,n,parent,iris=(.85,.45,.06),white=None,lid=(.8,.5,.4),pup=.5):
    """an eye that looks along n, with a lid that closes: returns the lid's pivot"""
    n=V(n).normalized(); R=n.to_track_quat('Z','Y').to_matrix().to_4x4(); B=Matrix.Translation(at)@R; L=[]; blk=mat('EyeBlack',(.004,.004,.005),.05,Coat_Weight=1.); wh=mat('Glint',(1,1,1),.3,emit=2.2)
    a=prim('sph',V((0,0,0)),(2*r,)*3,mat('EyeW%.2f%.2f'%(white or iris)[:2],white or iris,.12,Coat_Weight=1.),bevel=0,seg=32); L.append(a)
    if white: b=prim('sph',V((0,0,r*.30)),(1.36*r,1.36*r,1.5*r),mat('Iris%.2f'%sum(iris),iris,.15,Coat_Weight=1.),bevel=0,seg=32); L.append(b)
    L.append(prim('sph',V((0,0,r*(.42 if white else .30))),(2*pup*r,2*pup*r,1.42*r),blk,bevel=0,seg=32)); L.append(prim('sph',V((r*.28,r*.36,r*.92)),(.26*r,.26*r,.16*r),wh,bevel=0,seg=16))
    bpy.context.view_layer.update(); PI=parent.matrix_world.inverted()
    for o in L: o.matrix_world=B@o.matrix_world; o.parent=parent; o.matrix_parent_inverse=PI
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.10*r,segments=32,ring_count=20); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(mat('Lid%.2f'%sum(lid),lid,.6))
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-1e-5],context='VERTS'); bm.to_mesh(o.data); bm.free(); e=link(bpy.data.objects.new('lid',None)); e.matrix_world=B; e.parent=parent; e.matrix_parent_inverse=PI; o.parent=e; o.rotation_mode='XYZ'; return o
class Bird:
    def base(s,size=1.):
        s.e=link(bpy.data.objects.new(type(s).__name__,None)); s.e.rotation_mode='QUATERNION'; s.lq=None; s.size=size; s.piv={}; s.lids=[]; s.all=[]
    def pivot(s,n,at,parent=None): p=link(bpy.data.objects.new(n,None)); p.location=at; p.parent=parent or s.e; p.rotation_mode='XYZ'; s.piv[n]=p; return p
    def put(s,o,parent=None):
        """o was made in the bird's own space; it now moves with a pivot"""
        p=parent or s.e; bpy.context.view_layer.update(); o.parent=p; o.matrix_parent_inverse=p.matrix_world.inverted(); return o
    def pose(s,f,M,on=True,sc=1.,lid=0.,**rot):
        """rot: pivot name -> (x,y,z) degrees; lid 0 open .. 1 shut"""
        l,r,k=M.decompose()
        if s.lq and s.lq.dot(r)<0: r.negate()
        s.lq=r.copy(); s.e.location=l; s.e.rotation_quaternion=r; s.e.scale=(max(1e-4,s.size*sc*k.x),)*3
        for p in('location','rotation_quaternion','scale'): s.e.keyframe_insert(p,frame=f)
        for n,a in rot.items(): s.piv[n].rotation_euler=[math.radians(x) for x in a]; s.piv[n].keyframe_insert('rotation_euler',frame=f)
        for o in s.lids: o.rotation_euler=(math.radians(-8+92*lid),0,0); o.keyframe_insert('rotation_euler',frame=f)
        for o in s.e.children_recursive:
            if o.type!='EMPTY': o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    def at(s,f_M,p): return f_M@Matrix.Scale(s.size,4)@V(p)
def gingham(q,attr=None):
    """red and white check, squares of q metres"""
    n='Gingham%.4f%s'%(q,attr or ''); m=bpy.data.materials.get(n)
    if m: return m
    m=mat(n,(.9,.9,.9),.9,Sheen_Weight=.3); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeAttribute' if attr else 'ShaderNodeTexCoord'); 
    if attr: c.attribute_name=attr
    s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Vector' if attr else 'Object'],s.inputs[0]); o=[]
    for i in(0,2 if q<.3 else 1):
        a=N.new('ShaderNodeMath'); a.operation='DIVIDE'; L.new(s.outputs[i],a.inputs[0]); a.inputs[1].default_value=2*q; f=N.new('ShaderNodeMath'); f.operation='FRACT'; L.new(a.outputs[0],f.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; L.new(f.outputs[0],g.inputs[0]); g.inputs[1].default_value=.5; o.append(g)
    a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(o[0].outputs[0],a.inputs[0]); L.new(o[1].outputs[0],a.inputs[1]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; h=N.new('ShaderNodeMath'); h.operation='MULTIPLY'; h.inputs[1].default_value=.45; L.new(a.outputs[0],h.inputs[0]); L.new(h.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.92,.90,.86,1); e[1].position=.8; e[1].color=(.55,.012,.02,1); k=e.new(.3); k.color=(.80,.30,.28,1); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
def bib(w,h,z,front,n=14,k=16,name='bib',wave=.02):
    """a napkin: w wide, h long, hanging from z; front(x,z) gives the y of the chest"""
    P=[]
    for i in range(k+1):
        u=i/k; zz=z-h*u; hw=w*(.25+.75*min(1,u*1.7))/2
        for j in range(n+1): x=hw*(2*j/n-1); P.append((x,front(x,zz)-wave*(.6+.5*math.cos(j*1.9)*u),zz))
    o=mesh(name,P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)],gingham(w/9.)); o.modifiers.new('s','SOLIDIFY').thickness=wave*.25; return o
def ell(c,r): return lambda x,z:c[1]-r[1]*math.sqrt(max(0.,1-((x-c[0])/r[0])**2-((z-c[2])/r[2])**2))
class Hen(Bird):
    """the man who ordered the chicken. .62 m tall at size 1"""
    def __init__(s,size=1.):
        s.base(size); w=(.42,.155,.045); cr=(.58,.25,.075); red=(.72,.03,.02)
        b=sculpt('hen_body',[('e',(0,.02,.27),(.125,.175,.125),w),('e',(0,-.075,.29),(.10,.10,.115),cr),('e',(0,.17,.34),(.055,.10,.07),w),('e',(0,.235,.42),(.028,.055,.085),w),('e',(0,.27,.40),(.024,.05,.06),(.05,.05,.045)),('c',(0,-.10,.33),(0,-.125,.43),.066,.046,cr)],.011,.028); b.data.materials.clear(); b.data.materials.append(plumage('HenF',.85,48,.7,.010)); s.put(b)
        h=s.pivot('head',(0,-.12,.43)); bpy.context.view_layer.update()
        q=sculpt('hen_head',[('e',(0,-.130,.475),(.046,.054,.050),cr),('c',(0,-.122,.42),(0,-.128,.47),.050,.044,cr)],.006,.012); q.data.materials.clear(); q.data.materials.append(plumage('HenF')); s.put(q,h)
        rm=mat('Comb',red,.45,Subsurface_Weight=.2); L=[prim('sph',V((0,-.165+.030*i,.530+.010*math.sin(i*1.1+.4))),(.016,.036,.050),rm,(-.25*i+.3,0,0),0) for i in range(4)]+[prim('sph',V((sx*.012,-.176,.425)),(.016,.018,.044),rm,bevel=0) for sx in(-1,1)]; [s.put(o,h) for o in L]
        yl=mat('Beak',(.90,.48,.06),.35); u=mesh('bu',[(0,-.232,.466),(-.018,-.172,.474),(.018,-.172,.474),(0,-.172,.498),(-.016,-.172,.464),(.016,-.172,.464)],[(0,3,1),(0,2,3),(0,1,4),(0,5,2),(0,4,5)],yl,False); u.modifiers.new('b','BEVEL').width=.004; s.put(u,h)
        j=s.pivot('jaw',(0,-.170,.462),h); bpy.context.view_layer.update(); j.location=h.matrix_world.inverted()@V((0,-.170,.462)); bpy.context.view_layer.update(); lo=mesh('bl',[(0,-.218,.458),(-.014,-.170,.464),(.014,-.170,.464),(0,-.170,.446)],[(0,1,2),(0,3,1),(0,2,3),(1,3,2)],yl,False); s.put(lo,j)
        for sx in(-1,1): s.lids.append(eye(V((sx*.036,-.158,.487)),.0165,(sx*.80,-.62,.08),h,iris=(.85,.40,.05),white=(.93,.92,.88),lid=(.86,.62,.50),pup=.42))
        for sx in(-1,1):
            p=s.pivot('wing'+'RL'[sx>0],(sx*.10,-.02,.33)); bpy.context.view_layer.update(); w_=sculpt('hen_wing%d'%sx,[('e',(sx*.120,.00,.30),(.020,.075,.062),w),('e',(sx*.128,.075,.265),(.015,.08,.040),(.26,.085,.03)),('e',(sx*.126,.12,.245),(.011,.06,.025),(.05,.045,.04))],.008,.014); w_.data.materials.clear(); w_.data.materials.append(plumage('HenF')); s.put(w_,p)
            g=s.pivot('leg'+'RL'[sx>0],(sx*.05,.01,.17)); bpy.context.view_layer.update(); L=[prim('cyl',V((sx*.052,.012,.095)),(.014,.014,.17),yl,bevel=0)]+[prim('cyl',V((sx*.052+.022*math.sin(a),.012-.028*math.cos(a),.010)),(.010,.010,.062),yl,(pi/2,0,a),0) for a in(-.5,0,.5,pi)]; [s.put(o,g) for o in L]
        s.put(bib(.135,.17,.395,lambda x,z:min(ell((0,-.075,.29),(.10,.10,.115))(x,z),ell((0,.02,.27),(.125,.175,.125))(x,z),-.150 if z>.37 else 0)-.022,wave=.010))
        s.TOP=.55
class Penguin(Bird):
    """the man who slept through it: sleep mask, neck pillow, .95 m"""
    def __init__(s,size=1.):
        s.base(size); k=(.022,.026,.036); w=(.93,.93,.90); y=(.98,.66,.08)
        b=sculpt('pen_body',[('e',(0,.0,.42),(.185,.165,.36),k),('e',(0,.10,.13),(.09,.12,.06),k),('c',(0,0,.66),(0,-.005,.80),.125,.105,k)],.018,.05); b.data.materials.clear(); b.data.materials.append(plumage('PenF',.55,90,.25,.006,.1)); 
        recolour(b,lambda P,C:np.where(((P[:,1]<-.035)&(np.abs(P[:,0])<.135*np.sqrt(np.clip(1-((P[:,2]-.40)/.36)**2,0,1))+.02)&(P[:,2]<.72))[:,None],np.array(w)*(1-np.clip((P[:,2]-.56)/.16,0,1))[:,None]+np.array([.98,.80,.35])*np.clip((P[:,2]-.56)/.16,0,1)[:,None],C)); s.put(b)
        h=s.pivot('head',(0,0,.80)); bpy.context.view_layer.update(); q=sculpt('pen_head',[('e',(0,-.012,.885),(.098,.108,.095),k),('c',(0,0,.78),(0,0,.86),.105,.09,k)],.010,.02); q.data.materials.clear(); q.data.materials.append(plumage('PenF')); recolour(q,lambda P,C:np.where(((np.abs(P[:,0])>.066)&(P[:,1]>-.05)&(P[:,2]<.90)&(P[:,2]>.80)&(P[:,1]<.05))[:,None],np.array(y),C)); s.put(q,h)
        bk=mat('PenBeak',(.02,.02,.024),.3); u=mesh('pb',[(0,-.235,.868),(-.024,-.105,.885),(.024,-.105,.885),(0,-.105,.908),(-.02,-.105,.872),(.02,-.105,.872)],[(0,3,1),(0,2,3),(0,1,4),(0,5,2),(0,4,5)],bk,False); s.put(u,h); j=s.pivot('jaw',(0,-.10,.868),h); bpy.context.view_layer.update(); j.location=h.matrix_world.inverted()@V((0,-.10,.868)); bpy.context.view_layer.update(); s.put(mesh('pbl',[(0,-.215,.860),(-.018,-.10,.870),(.018,-.10,.870),(0,-.10,.848)],[(0,1,2),(0,3,1),(0,2,3),(1,3,2)],mat('PenBeak2',(.90,.42,.08),.35),False),j)
        # sleep mask with shut eyes painted on, and the pillow
        mk=mat('SleepMask',(.10,.035,.36),.6,Sheen_Weight=.5); s.put(sleepmask(V((0,-.012,.905)),.104,.114,.062),h)
        s.put(neckpillow(V((0,-.005,.765)),.125,.052))
        for sx in(-1,1):
            p=s.pivot('wing'+'RL'[sx>0],(sx*.165,0,.64)); bpy.context.view_layer.update(); w_=sculpt('pen_wing%d'%sx,[('e',(sx*.195,.0,.50),(.022,.060,.17),k),('e',(sx*.200,.02,.36),(.014,.038,.07),k)],.011,.02); w_.data.materials.clear(); w_.data.materials.append(plumage('PenF')); s.put(w_,p)
            g=s.pivot('leg'+'RL'[sx>0],(sx*.08,.0,.10)); bpy.context.view_layer.update(); f=mat('PenFoot',(.05,.045,.045),.5); s.put(prim('sph',V((sx*.08,-.05,.030)),(.11,.20,.05),f,bevel=0),g)
def sleepmask(c,rx,ry,h,m=None,n=48):
    m=m or mat('SleepMask',(.10,.035,.36),.6,Sheen_Weight=.5); P=[]
    for i in range(n):
        a=2*pi*i/n; q=max(0,-math.sin(a))**.5; hh=h*(.30+.70*q)
        for u in(-1,-.5,0,.5,1): P.append((c.x+(rx+.006*(rx/.1))*math.cos(a),c.y+(ry+.012*(rx/.1)*q)*math.sin(a),c.z+hh*u*.5-.0*q))
    o=mesh('mask',P,[(i*5+k,((i+1)%n)*5+k,((i+1)%n)*5+k+1,i*5+k+1) for i in range(n) for k in range(4)],m); o.modifiers.new('s','SOLIDIFY').thickness=.05*rx; L=[o]; wl=mat('MaskLash',(.95,.92,.80),.5)
    from air import V as _v
    for sx in(-1,1):
        q=[]
        for j in range(9): a=pi*(j/8); x=sx*rx*(.42+.20*math.cos(a)); z=c.z-h*(.06+.16*math.sin(a)); an=math.acos(max(-1,min(1,x/rx))); q.append((c.x+x,c.y-(ry*1.0+.030*(rx/.1))*math.sin(an),z))
        from base import tube; L.append(tube(q,.035*rx,wl,6,'lash'))
    import props as K; return K.join(L,'sleepmask')
def neckpillow(c,R,r,col=(.08,.42,.46)):
    m=mat('Pillow',col,.9,Sheen_Weight=.5); from base import tube; q=[(c.x+(R+.02)*math.sin(a),c.y+(R+.02)*math.cos(a)*1.0,c.z) for a in np.linspace(-2.55,2.55,30)]; o=tube(q,[r*(.55 if i in(0,29) else .86 if i in(1,28) else 1) for i in range(30)],m,14,'pillow'); return o
def scarf(c,rx,ry,r,m): from base import tube; q=[(c.x+rx*math.cos(a),c.y+ry*math.sin(a),c.z+.0*a) for a in np.linspace(0,2*pi,33)]; return tube(q,r,m,10,'scarf')
def pillbox(c,r,h,m,g,tilt=(0,0,0)):
    """the cabin crew's little hat"""
    import props as K; R=Matrix.Translation(c)@Matrix.Rotation(tilt[0],4,'X')@Matrix.Rotation(tilt[1],4,'Y'); a=prim('cyl',V((0,0,h/2)),(2*r,2*r,h),m,bevel=.12*r,seg=36); b=prim('cyl',V((0,0,h*.22)),(2.06*r,2.06*r,h*.20),g,bevel=0,seg=36); d=prim('sph',V((0,-r*1.02,h*.62)),(.5*r,.14*r,.34*r),g,bevel=0)
    for o in(a,b,d): o.matrix_world=R@o.matrix_world
    bpy.context.view_layer.update(); return K.join([a,b,d],'pillbox')
RED=lambda:mat('CrewRed',(.62,.02,.05),.7,Sheen_Weight=.3)
GOLD=lambda:mat('CrewGold',(.95,.66,.20),.25,1.)
class Ostrich(Bird):
    """the flight attendant: hat, scarf, 2.0 m. Her legs run whether there is ground or not"""
    def __init__(s,size=1.):
        s.base(size); k=(.030,.026,.028); w=(.92,.91,.88); pk=(.80,.52,.44)
        b=sculpt('ost_body',[('e',(0,.05,1.02),(.25,.36,.25),k),('e',(0,.36,1.10),(.13,.16,.15),k),('e',(0,.50,1.16),(.12,.13,.15),w),('e',(0,.58,1.08),(.09,.09,.13),w),('e',(0,-.24,1.06),(.13,.14,.15),k),('c',(0,-.30,1.10),(0,-.34,1.22),.10,.062,pk)],.026,.06); b.data.materials.clear(); b.data.materials.append(plumage('OstF',.95,30,1.,.03,.4)); s.put(b)
        n1=s.pivot('neck',(0,-.33,1.18)); bpy.context.view_layer.update(); q=sculpt('ost_neck',[('c',(0,-.33,1.14),(0,-.40,1.40),.062,.043,pk),('c',(0,-.40,1.40),(0,-.38,1.74),.043,.040,pk)],.014,.02); q.data.materials.clear(); q.data.materials.append(plumage('OstSkin',.7,160,.3,.004)); s.put(q,n1)
        h=s.pivot('head',(0,-.38,1.74),n1); bpy.context.view_layer.update(); h.location=n1.matrix_world.inverted()@V((0,-.38,1.74)); bpy.context.view_layer.update()
        q=sculpt('ost_head',[('e',(0,-.40,1.80),(.072,.090,.066),pk),('e',(0,-.47,1.785),(.045,.05,.035),pk),('e',(0,-.36,1.80),(.066,.07,.06),(.50,.36,.30))],.010,.018); q.data.materials.clear(); q.data.materials.append(plumage('OstSkin')); s.put(q,h)
        bk=mat('OstBeak',(.72,.42,.26),.4); s.put(prim('sph',V((0,-.525,1.782)),(.085,.17,.034),bk,(.10,0,0),0),h); j=s.pivot('jaw',(0,-.45,1.768),h); bpy.context.view_layer.update(); j.location=h.matrix_world.inverted()@V((0,-.45,1.768)); bpy.context.view_layer.update(); s.put(prim('sph',V((0,-.512,1.758)),(.075,.15,.024),bk,(.10,0,0),0),j)
        for sx in(-1,1):
            s.lids.append(eye(V((sx*.050,-.435,1.822)),.036,(sx*.66,-.74,.05),h,iris=(.32,.16,.05),white=(.95,.94,.92),lid=(.70,.42,.36),pup=.46))
            for i in range(5): a=-.9+.45*i; s.put(prim('cyl',V((sx*(.050+.030*.66)+.022*math.sin(a),-.435-.030,1.862+.004*math.cos(a))),(.005,.005,.040),mat('Lash',(.01,.01,.01),.5),(.9,.6*math.sin(a),0),0),h)
        s.put(pillbox(V((0,-.385,1.855)),.058,.050,RED(),GOLD(),(-.10,.12)),h); s.put(scarf(V((0,-.395,1.46)),.062,.062,.024,RED()),n1); s.put(prim('box',V((.055,-.43,1.40)),(.045,.012,.13),RED(),(.2,.35,0),.004),n1)
        for sx in(-1,1):
            p=s.pivot('wing'+'RL'[sx>0],(sx*.22,-.10,1.10)); bpy.context.view_layer.update(); w_=sculpt('ost_wing%d'%sx,[('e',(sx*.255,.06,1.02),(.035,.20,.13),k),('e',(sx*.265,.24,.94),(.028,.12,.085),w),('e',(sx*.262,.14,.90),(.026,.12,.07),w)],.018,.03); w_.data.materials.clear(); w_.data.materials.append(plumage('OstF')); s.put(w_,p)
            sk=plumage('OstSkin'); t=s.pivot('thigh'+'RL'[sx>0],(sx*.12,.06,.88)); bpy.context.view_layer.update(); q=sculpt('ost_thigh%d'%sx,[('c',(sx*.12,.06,.88),(sx*.12,-.02,.52),.095,.036,pk)],.018,.02); q.data.materials.clear(); q.data.materials.append(sk); s.put(q,t)
            c=s.pivot('shin'+'RL'[sx>0],(0,0,0),t); c.location=t.matrix_world.inverted()@V((sx*.12,-.02,.52)); bpy.context.view_layer.update(); q=sculpt('ost_shin%d'%sx,[('c',(sx*.12,-.02,.52),(sx*.12,.06,.07),.034,.024,pk),('c',(sx*.12,.06,.05),(sx*.115,-.12,.025),.030,.022,pk),('c',(sx*.12,.04,.05),(sx*.17,-.06,.022),.022,.016,pk)],.012,.012); q.data.materials.clear(); q.data.materials.append(sk); s.put(q,c)
    @staticmethod
    def run(ph):
        """leg angles while running"""
        o={}
        for S,q in(('R',0.),('L',pi)): a=ph+q; o['thigh'+S]=(-18-42*math.sin(a),0,0); o['shin'+S]=(-10-50*max(0,math.cos(a+.3))+10,0,0)
        return o
# ---------------------------------------------------------------- one giant whale
class Whale(Bird):
    """22 m of humpback, nose at y=-11. It keeps what people were wearing: who='three' the napkin, the sleep mask and the little red hat;
    who='sushi' Sushi Man's hair and topknot, headband, beard, eyebrows and apron."""
    N=64
    def prof(s,y):
        """half width, top, bottom, at y"""
        K=((-11,.25,-.15,-.55),(-10.4,1.05,.30,-.95),(-9,1.85,.85,-1.55),(-7,2.35,1.45,-2.15),(-4.5,2.65,1.95,-2.45),(-1,2.60,2.10,-2.35),(3,1.95,1.75,-1.65),(6.5,1.05,1.15,-.75),(9,.52,.75,-.10),(10.6,.30,.55,.10)); a=[k[0] for k in K]; from scipy.interpolate import PchipInterpolator as I
        if not hasattr(s,'I'): s.I=[I(a,[k[i] for k in K]) for i in(1,2,3)]
        return [float(f(y)) for f in s.I]
    def __init__(s,size=1.,wet=True,who='three'):
        s.base(size); dk=np.array((.075,.115,.165)); wh=np.array((.80,.82,.82)); n=s.N; ys=np.r_[np.linspace(-11,-9,9),np.linspace(-8.6,10.6,58)]; HJ=-6.3; s.HJ=HJ
        skin=painted('WhaleSkin',.32,Coat_Weight=.5); 
        if not skin.get('b'):
            skin['b']=1; t=skin.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=1.6; q.inputs['Detail'].default_value=7; L.new(c.outputs['Object'],q.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.15; L.new(q.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
        def ring(y,part):
            w,t,b=s.prof(y); u_=max(0,min(1,(y-HJ)/4.)); u_=u_*u_*(3-2*u_); m=(t+b)/2-.18*(t-b)*(1-u_); mouth=m; P=[];C=[]
            for j in range(n):
                a=2*pi*j/n; ca,sa=math.cos(a),math.sin(a); x=w*math.copysign(abs(ca)**.92,ca); z=m+(t-m)*sa if sa>0 else m+(m-b)*sa; low=max(0,min(1,(-sa-.10)/.30)); g=.5+.5*math.cos(a*46); 
                if low>0 and -10.8<y<2: q=low*min(1,(2-y)/3)*min(1,(y+10.8)/1.5); x*=1-.030*g*q; z+=.075*g*q
                P.append([x,y,z]); sp=.5+.5*math.sin(x*3.1+y*1.7)*math.sin(y*2.3+z*2.9); e=max(0,min(1,(-sa-.22+.10*sp)/.12))*max(0,min(1,(5-y)/2)); C.append(dk*(1+.35*sp)*(1-e)+wh*(1-.30*g*low)*e)
            return P,C,mouth
        def loft(rows,sel,name,close=True):
            P=[];C=[]
            for r in rows: P+=r[0]; C+=r[1]
            k=len(rows[0][0]); F=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(len(rows)-1) for j in range(k if close else k-1)]; return P,C,F
        def split(y,up):
            """the head is cut along the mouth line into an upper and a lower half"""
            P,C,_=ring(y,0); w,t,b=s.prof(y); zc=(t+b)/2-.18*(t-b)*(1-.0*y); k=n//2+1; Q=[];D=[]
            for j in range(k):
                a=pi*j/(k-1) if up else -pi*j/(k-1); ca,sa=math.cos(a),math.sin(a); x=w*math.copysign(abs(ca)**.92,ca)*(1. if up else .985); z=zc+(t-zc)*sa if up else zc+(zc-b)*sa; g=.5+.5*math.cos(a*46)
                sp=.5+.5*math.sin(x*3.1+y*1.7)*math.sin(y*2.3+z*2.9)
                if not up: q=min(1,abs(sa)*4)*min(1,(y+11)/1.); x*=1-.03*g*q; z+=.075*g*q; e=min(1,abs(sa)*3.2); c=dk*(1+.35*sp)*(1-e)+wh*(1-.30*g)*e
                else: c=dk*(1+.35*sp)
                Q.append([x,y,z]); D.append(c)
            m=9; pink=np.array((.62,.22,.22))
            for i in range(1,m):      # the roof or the floor of the mouth
                u=i/m; x=-w*(1-2*u)*(1. if up else .985); 
                if not up: x=-x*1.
                else: x=x
                dz=(.45 if up else -.45)*math.sin(pi*u)*min(1,(y+11)/2.); Q.append([Q[k-1][0]*(1-u)+Q[0][0]*u,y,zc+dz]); D.append(pink)
            return Q,D
        yb=[y for y in ys if y>=HJ]; yb=[HJ]+[y for y in yb if y>HJ+.1]; P,C,F=loft([ring(y,0) for y in yb],0,'b'); k=len(P); P+=[[0,HJ,-.2],[0,10.6,.33]]; C+=[np.array((.35,.10,.10)),dk]; F+=[(k,j,(j+1)%n) for j in range(n)]+[(k+1,(len(yb)-1)*n+(j+1)%n,(len(yb)-1)*n+j) for j in range(n)]
        b=mesh('whale_body',P,F,skin,True,np.array(C)); s.body=b; yh=[y for y in ys if y<HJ-.1]+[HJ+.12]
        def half(up):
            P,C,F=loft([split(y,up) for y in yh],0,'h'); k=len(P); m=len(split(-8,up)[0]); P.append([0,-11.05,-.35]); C.append(dk if up else wh*.8); F+=[(k,j,(j+1)%m) for j in range(m)]
            if not up: F=[f[::-1] for f in F]
            return mesh('whale_'+('up' if up else 'low'),P,F,skin,True,np.array(C))
        s.up=half(True); s.low=half(False)
        # tail flukes, back fin, long side fins
        fl=[]
        for sx in(-1,1): fl+=[('e',(sx*.55,10.7,.32),(.9,.75,.16),dk),('e',(sx*1.6,11.25,.32),(1.15,.62,.11),dk*1.05),('e',(sx*2.7,11.95,.32),(.75,.42,.07),dk*1.1)]
        t_=sculpt('whale_fluke',fl+[('e',(0,10.2,.33),(.34,.9,.26),dk)],.11,.14); t_.data.materials.clear(); t_.data.materials.append(skin)
        fn=sculpt('whale_fin',[('e',(0,3.7,1.75),(.14,.75,.34),dk),('e',(0,4.05,2.05),(.09,.42,.26),dk)],.07,.10); fn.data.materials.clear(); fn.data.materials.append(skin)
        s.bend=[b,t_,fn]
        for o in(b,t_,fn,s.up): s.put(o)
        for sx in(-1,1):
            p=s.pivot('fin'+'RL'[sx>0],(sx*2.35,-3.6,-1.0)); bpy.context.view_layer.update(); q=sculpt('whale_side%d'%sx,[('e',(sx*3.2,-3.4,-1.05),(1.1,.62,.16),dk),('e',(sx*4.7,-2.9,-1.10),(1.2,.52,.12),dk*1.2),('e',(sx*5.9,-2.3,-1.12),(.85,.38,.08),wh*.8)],.10,.12); q.data.materials.clear(); q.data.materials.append(skin); s.put(q,p)
        j=s.pivot('jaw',(0,HJ,-.75)); bpy.context.view_layer.update(); s.put(s.low,j)
        for sx in(-1,1):
            w,t,bo=s.prof(-6.75); s.lids.append(eye(V((sx*(w*.93),-6.85,.12)),.62,(sx*.90,-.42,.06),s.e,iris=(.20,.33,.42),white=(.93,.93,.90),lid=(.095,.135,.185),pup=.46))
        # what they were wearing
        if who=='sushi': s.sushi_wear(j,n)
        else: s.three_wear(j)
        s.SEAT=V((0,-8.95,s.prof(-8.95)[1])); s.BLOW=V((0,-5.0,s.prof(-5.)[1]))
        # swimming: the back half bends
        for o in s.bend:
            me=o.data; k=len(me.vertices); Q=np.empty(k*3); me.vertices.foreach_get('co',Q); Q=Q.reshape(-1,3); o.shape_key_add(name='Basis'); u=np.clip((Q[:,1]+1.)/12.5,0,1.1)
            for nm in('up','side'):
                X=Q.copy(); 
                if nm=='up': X[:,2]+=2.9*u**2.1; X[:,1]-=.9*u**3
                else: X[:,0]+=3.2*u**2.; X[:,1]-=.9*u**3
                b_=o.shape_key_add(name=nm); b_.slider_min=-2; b_.slider_max=2; b_.data.foreach_set('co',X.astype(np.float32).ravel()); b_.value=0
    def three_wear(s,j):
        def front(x,z): return -11.2
        P=[];nx,ny=18,14
        for i in range(ny+1):
            y=-8.7+3.9*i/ny; w,t,bo=s.prof(y)
            for q in range(nx+1): u=2*q/nx-1; hw=1.0+.75*min(1,i/4); a=-pi/2+u*hw*.62; x=w*1.035*math.copysign(abs(math.cos(a))**.92,math.cos(a)); m=(t+bo)/2-.18*(t-bo); P.append((x,y,m+(m-bo)*1.05*math.sin(a)-.05*math.cos(q*1.9)*i/ny))
        nb=mesh('bigbib',P,[(i*(nx+1)+q,(i+1)*(nx+1)+q,(i+1)*(nx+1)+q+1,i*(nx+1)+q+1) for i in range(ny) for q in range(nx)],gingham(.42)); nb.modifiers.new('s','SOLIDIFY').thickness=.05; s.put(nb,j)
        w,t,bo=s.prof(-7.9); m=(t+bo)/2; hh=(t-bo)/2; mm=mat('SleepMask',(.10,.035,.36),.6,Sheen_Weight=.5); P=[]
        for i in range(41):
            a=-.10+(pi+.20)*i/40; q=max(0,math.sin(a))**.7; 
            for u in(-1,-.5,0,.5,1): y=-7.75+u*(.18+.52*q); w_,t2,b2=s.prof(y); m2=(t2+b2)/2; P.append((w_*1.035*math.copysign(abs(math.cos(a))**.92,math.cos(a)),y,m2+((t2-m2) if math.sin(a)>0 else (m2-b2))*1.05*math.sin(a)+.02))
        mk=mesh('bigmask',P,[(i*5+k,(i+1)*5+k,(i+1)*5+k+1,i*5+k+1) for i in range(40) for k in range(4)],mm); mk.modifiers.new('s','SOLIDIFY').thickness=.10; s.put(mk); s.band=[mk]
        from base import tube
        for sx in(-1,1):
            q=[]
            for k in range(9): b_=pi*k/8; a=pi/2-sx*(.42+.20*math.cos(b_)); y=-7.62-.30*math.sin(b_); w_,t2,b2=s.prof(y); m2=(t2+b2)/2; q.append((w_*1.07*math.copysign(abs(math.cos(a))**.92,math.cos(a)),y,m2+(t2-m2)*1.09*math.sin(a)+.04))
            s.put(tube(q,.055,mat('MaskLash',(.95,.92,.80),.5),6,'lash')); s.band.append(s.e.children[-1])
        w,t,bo=s.prof(-5.6); s.put(pillbox(V((.0,-5.5,t-.06)),.62,.52,RED(),GOLD(),(-.10,.10)))
    def on(s,y,a,k=1.):
        """a place on the skin: y along the body, a the angle (0 its left, pi/2 the top)"""
        w,t,b=s.prof(y); m=(t+b)/2-(.18*(t-b)*max(0,1-max(0,min(1,(y-s.HJ)/4.)))); q=math.sin(a); return V((w*k*math.copysign(abs(math.cos(a))**.92,math.cos(a)),y,m+(((t-m) if q>0 else (m-b))*q)*k))
    def wrap(s,name,ys,a0,a1,k,m,n=64,th=.08,bend=False):
        """cloth laid on the skin. ys(u,a): y for u from -1 to 1"""
        P=[];r=8
        for i in range(n+1):
            a=a0+(a1-a0)*i/n
            for q in range(r+1): P.append(tuple(s.on(ys(2*q/r-1,a),a,k+.006*math.sin(a*23+q))))
        o=mesh(name,P,[(i*(r+1)+q,(i+1)*(r+1)+q,(i+1)*(r+1)+q+1,i*(r+1)+q+1) for i in range(n) for q in range(r)],m); s.put(o)
        if bend: s.bend.append(o)
        else: o.modifiers.new('s','SOLIDIFY').thickness=th
        return o
    def sushi_wear(s,j,n):
        from base import tube
        hair=mat('WhaleHair',(.012,.012,.014),.55,Sheen_Weight=.4); lin=mat('WhaleLinen',(.90,.89,.85),.9,Sheen_Weight=.3); F=lambda a:-6.0-1.55*max(0,math.sin(a))**1.5      # the headband: over the brow in front, behind the eyes at the sides
        s.wrap('whair',lambda u,a:F(a)+(1.5+1.6*max(0,math.sin(a)))*(u+1)/2,.42,pi-.42,1.022,hair,th=.05)
        s.wrap('wband',lambda u,a:F(a)+.36*u,-.35,pi+.35,1.045,lin)
        top=s.on(-4.7,pi/2)
        for o in(prim('sph',top+V((0,.05,.62)),(1.35,1.35,1.30),hair,bevel=0),prim('cyl',top+V((0,.02,.08)),(.86,.86,.34),lin,bevel=.05),prim('sph',top+V((0,.30,1.25)),(.60,.80,.55),hair,bevel=0)): s.put(o)
        for sx in(-1,1):       # the knot, with two tails that stream back
            k=s.on(-5.95,.42 if sx>0 else pi-.42,1.07)
            s.put(prim('sph',k,(.40,.62,.52),lin,bevel=0))
            for q in(0,1): s.put(tube([k+V((sx*.06*i,.45*i,(.10-.16*q)*i-.02*i*i)) for i in range(6)],[.10,.17,.19,.20,.20,.12],lin,8,'tail'))
            s.put(tube([s.on(-8.35+.42*i,(lambda q:q if sx>0 else pi-q)(.98-.13*i+.02*i*i),1.045) for i in range(5)],[.07,.17,.20,.17,.07],hair,8,'brow'))
        w,t,b=s.prof(-10.4); q=sculpt('whale_beard',[('e',(0,-10.75,b+.10),(.42,.34,.30),(0,0,0)),('e',(0,-10.85,b-.30),(.26,.24,.42),(0,0,0))],.05,.10); q.data.materials.clear(); q.data.materials.append(hair); s.put(q,j)
        for sx in(-1,1): s.put(tube([(sx*(.10+.26*i),-11.02+.10*i*i,-.02-.07*i) for i in range(4)],[.07,.08,.07,.03],hair,8,'moustache'))
        # the apron, all the way round
        s.wrap('wapron',lambda u,a:-.75+1.55*u+.10*math.sin(a*9),-pi,pi,1.035,lin,n=96,bend=True)
    def swim(s,f,up,side=0.):
        for o in s.bend:
            for n,v in(('up',up),('side',side)): b=o.data.shape_keys.key_blocks[n]; b.value=v; b.keyframe_insert('value',frame=f)
    def cups(s,X,WM,k):
        """the sleep mask, worn properly: a cup over each eye. k(t): 0 over the eyes .. 1 pushed up"""
        from base import tube
        mm=mat('SleepMask',(.10,.035,.36),.6,Sheen_Weight=.5); cr=mat('MaskLash',(.95,.92,.80),.5); y0=-6.9
        for sx in(-1,1):
            e=link(bpy.data.objects.new('cup',None)); c=prim('sph',V((0,0,0)),(1.75,1.55,.80),mm,bevel=0,seg=48); q=[]
            for i in range(11): a=-pi*(.12+.76*i/10); x,y=.52*math.cos(a),.46*math.sin(a)*.8+.10; q.append((x,y,.40*math.sqrt(max(0,1-(x/.875)**2-(y/.775)**2))+.02))
            l=tube(q,.045,cr,6,'cuplash')
            for o in(c,l): o.parent=e
            for f in X.fr:
                u=max(0,k(X.T(f))); a=.10+1.02*u; y=y0-.45*u; w,t,b=s.prof(y); m=(t+b)/2; r=1.02+.10*(1-u); p=V((sx*w*r*math.cos(a)**.92,y,m+.12+(t-m)*math.sin(a))); n=V((sx*(math.cos(a)+.15),-.42*(1-u)-.15,math.sin(a)*1.1)).normalized(); up=V((0,0,1)); xx=up.cross(n).normalized(); yy=n.cross(xx); M=Matrix((xx,yy,n)).transposed().to_4x4(); M.translation=p; X.key(e,WM(X.T(f))@M,f)
