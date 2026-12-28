"""rock, cave tunnel, eel mountain, valley and the Finleys' dining room"""
from cast import *
from eel import Eel,RED,NN,NH,NP,MC,HZ,S_,TOP
from scipy.ndimage import map_coordinates,gaussian_filter
_r=np.random.default_rng(12);_n=gaussian_filter(_r.standard_normal((48,48,48)),1.1,mode='wrap');_n/=_n.std()
def n3(p,f):p=np.asarray(p,float);return map_coordinates(_n,(p*f).reshape(-1,3).T,order=1,mode='grid-wrap').reshape(p.shape[:-1])
def fbm(p,f,o=4,g=.5):return sum(n3(np.asarray(p)+7.3*i,f*2.03**i)*g**i for i in range(o))
def attr(me,n,v,vec=False):
    a=me.attributes.get(n) or me.attributes.new(n,'FLOAT_VECTOR' if vec else 'FLOAT','POINT');a.data.foreach_set('vector' if vec else 'value',np.asarray(v,np.float32).ravel())
def rocknodes(nt,vec,sc=1.,c1=(.125,.112,.105),c2=(.42,.385,.35),wet=.35):
    """rock BSDF inside node tree nt; returns the shader socket"""
    N=nt.nodes.new;L=nt.links.new;b=N('ShaderNodeBsdfPrincipled');a=N('ShaderNodeTexNoise');a.inputs['Scale'].default_value=1.7*sc;a.inputs['Detail'].default_value=3;a.inputs['Distortion'].default_value=.6;L(vec,a.inputs['Vector'])
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.34;e[1].position=.70;e[0].color=(*c1,1);e[1].color=(*c2,1);q=e.new(.52);q.color=(*[(x+y)/2 for x,y in zip(c1,c2)],1);L(a.outputs[0],r.inputs[0])
    f=N('ShaderNodeTexNoise');f.inputs['Scale'].default_value=11*sc;f.inputs['Detail'].default_value=3;f.inputs['Roughness'].default_value=.66;L(vec,f.inputs['Vector']);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=.36;mr.inputs[2].default_value=.62;mr.inputs[3].default_value=.42;mr.inputs[4].default_value=1.18;L(f.outputs[0],mr.inputs[0]);mm=N('ShaderNodeVectorMath');mm.operation='SCALE';L(r.outputs[0],mm.inputs[0]);L(mr.outputs[0],mm.inputs['Scale']);L(mm.outputs[0],b.inputs['Base Color']);u=N('ShaderNodeBump');u.inputs['Strength'].default_value=1.;u.inputs['Distance'].default_value=.075/sc;L(f.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.62;b.inputs['Coat Weight'].default_value=wet;b.inputs['Coat Roughness'].default_value=.28;return b.outputs[0]
def rockmat(name,sc=1.,obj=True,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];nt.nodes.remove(nt.nodes['Principled BSDF']);t=nt.nodes.new('ShaderNodeTexCoord' if obj else 'ShaderNodeNewGeometry');nt.links.new(rocknodes(nt,t.outputs['Object' if obj else 'Position'],sc,**k),o.inputs[0]);return m
ROCK=rockmat('rock',obj=False);ROCKO=rockmat('rocko',2.2)
class Group:
    """remembers the objects made while it is open"""
    def __enter__(s):s.n0=set(bpy.context.scene.objects);return s
    def __exit__(s,*a):s.ob=[o for o in bpy.context.scene.objects if o not in s.n0]
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
def light(n,t,loc,dr,en,col,**k):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
    for a,b in k.items():setattr(l.data,a,b)
    sc().objects.link(l);l.visible_camera=False;return l
def spike(name,seed,m=None,n=18,k=16):
    """unit stalagmite: base radius about .16, height 1, pointing up"""
    q=np.linspace(0,1,k);th=np.arange(n)/n*2*np.pi;Q,T=np.meshgrid(q,th,indexing='ij');r=.16*(1-Q)**.95*(1+.9*np.exp(-Q/.07))+.012*(1-Q);p=np.stack([np.cos(T),np.sin(T),Q*5+seed*9],-1);r=r*(1+.16*n3(p,1.6)+.10*n3(p*[1,1,.15],3.));x=r*np.cos(T)+.05*Q*math.sin(seed)*Q;y=r*np.sin(T)+.05*Q*Q*math.cos(seed*2)
    me=newm(name,np.stack([x,y,Q],-1).reshape(-1,3),gridf(k,n,True),m or ROCKO).data;return me
def dropme(me):
    for o in [o for o in bpy.data.objects if o.data==me]:bpy.data.objects.remove(o)
SPK=[spike('spk%d'%i,i+1) for i in range(6)];[dropme(m) for m in SPK]
def inst(me,name='i'):o=bpy.data.objects.new(name,me);sc().objects.link(o);return o
def SP(i,p,h,w=1.,down=False,tilt=(0,0),rz=0):
    o=inst(SPK[i%6],'spike');o.matrix_world=Matrix.Translation(Vector(p))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt[0]+(math.pi if down else 0),4,'X')@Matrix.Rotation(tilt[1],4,'Y')@Matrix.Diagonal((w*h**.6,w*h**.6,h,1));return o
# ================= tunnel. y runs from the camera side (-6) to the daylight at 13
cx=lambda y:.9*np.sin(np.asarray(y)*.27+.4)-.35
with Group() as TUN:
    ny,nt=250,190;Y=np.linspace(-7,13.,ny);T=np.arange(nt)/nt*2*np.pi;YY,TT=np.meshgrid(Y,T,indexing='ij');W_=2.35+.45*np.sin(YY*.55);H_=1.62+.28*np.sin(YY*.4+1);c,s=np.cos(TT),np.sin(TT);p0=np.stack([W_*c,YY,H_*s],-1);k=1+.115*fbm(p0,.55,5,.55)+.05*np.abs(n3(p0*[1,1,2.],1.6))
    X=cx(YY)+W_*c*k;Z=1.42+H_*s*k*1.06;fl=np.where(s<0,sm(-.25,-.62,s),0);path=np.exp(-((X-cx(YY))/1.0)**4);zf=.10*fbm(np.stack([X,YY,0*X],-1),.8,4)*(1-.8*path)-.02+.30*np.maximum(0,np.abs(X-cx(YY))-1.15);Z=Z*(1-fl)+zf*fl;TV=np.stack([X,YY,Z],-1);newm('tunnel',TV.reshape(-1,3),gridf(ny,nt,True),ROCK)
    CG_=TV.reshape(-1,3);from scipy.spatial import cKDTree as KD;_t=KD(CG_[:,:2]*1.0);R_=random.Random(8)
    def surfz(x,y,top):
        i=_t.query_ball_point((x,y),.14);z=[CG_[j][2] for j in i];return (max(z) if top else min(z)) if z else None
    for i in range(95):
        y=R_.uniform(-3.5,12);x=float(cx(y))+R_.gauss(0,1.15);z=surfz(x,y,True);h=R_.choice([.18,.25,.35,.5,.8])*R_.uniform(.8,1.2);off=abs(x-float(cx(y)))
        if z is None or z<2:continue
        if off<.75:h=min(h,z-2.35)
        if h>.05:SP(i,(x,y,z+.05),h,R_.uniform(.8,1.3),True,(R_.uniform(-.08,.08),R_.uniform(-.08,.08)),R_.uniform(0,6))
    for i in range(60):
        y=R_.uniform(-3.5,12);g=R_.choice((-1,1));x=float(cx(y))+g*R_.uniform(1.15,2.);z=surfz(x,y,False);h=R_.choice([.12,.2,.35,.55,.9])*R_.uniform(.8,1.2)
        if z is not None and z<.9:SP(i,(x,y,z-.04),h,R_.uniform(.9,1.5),False,(R_.uniform(-.1,.1),R_.uniform(-.1,.1)),R_.uniform(0,6))
    GLO=quad('daysky',[(-7,16,-3),(7,16,-3),(7,16,7),(-7,16,7)],emis(mat('daym',color=(0,0,0)),(1,.62,.32),1.));GLO.visible_shadow=False
    TL=[light('tsun','AREA',(cx(12)+.3,14.5,2.6),(-.05,-1,-.16),650,(1,.70,.42),size=2.4),light('tfill','AREA',(.2,-3.0,2.2),(0,1,-.15),60,(.55,.72,1.),shape='RECTANGLE',size=3,size_y=1.6),light('tside','AREA',(-1.5,2.0,2.2),(.6,-.6,-.5),16,(.6,.78,1.),size=1.2)]
# gummy coloured crystals on the right wall
def wallx(y,z,g=1):
    m=(abs(CG_[:,1]-y)<.12)&(abs(CG_[:,2]-z)<.12)&((CG_[:,0]-float(cx(y)))*g>0);return float((CG_[m,0]*g).min())*g
CRP=Vector((wallx(1.6,1.22)+.05,1.6,1.22))
def crystal(m):
    n=6;pr=[(.10,0),(.13,.12),(.135,.70),(.10,.86),(.012,1.0)];o=new('cr',[(r*math.cos(i*math.pi/3),r*math.sin(i*math.pi/3),z) for r,z in pr for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)],m);o.modifiers.new('b','BEVEL').width=.018;return o
CC=[(.80,.02,.015),(.95,.26,.01),(.90,.62,.02),(.08,.55,.06),(.85,.80,.70)];CM=[]
for i,c in enumerate(CC):CM.append(emis(mat('crm%d'%i,color=c,rough=.12,coat=1),c,.35))
CRB=[crystal(m).data for m in CM];[dropme(m) for m in CRB]
def cluster(P,nrm,n,s,seed,tn=0):
    q=random.Random(seed);nrm=Vector(nrm).normalized();a=nrm.orthogonal().normalized();b=nrm.cross(a)
    for i in range(n):
        r=s*1.1*math.sqrt(q.random());t=q.uniform(0,6.28);d=(a*math.cos(t)+b*math.sin(t));p=Vector(P)+d*r;ax=(nrm+d*r/s*.55+Vector((q.gauss(0,.12),q.gauss(0,.12),q.gauss(0,.12)))).normalized();h=s*q.uniform(.55,1.15)*(1-.35*r/s);o=inst(CRB[q.randrange(5)],'cry');o.matrix_world=Matrix.Translation(p-ax*.05)@ax.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((h*1.25,h*1.25,h,1))
with Group() as CRY:
    cluster(CRP,(-1,-.25,.12),30,.30,3);cluster((wallx(2.85,.77)+.04,2.85,.77),(-1,-.1,.3),16,.24,4);cluster((wallx(.5,.6)+.04,.5,.6),(-1,.1,.4),14,.20,5);cluster((wallx(4.,.75,-1)-.04,4.0,.75),(1,-.3,.4),20,.28,6)
HCR=crystal(CM[0]);HCR.name='heldcrystal'
# rock mounds that grow over their feet
def mound(seed):
    n=40;V=[];q=np.linspace(0,1,14)
    for r in q:
        for j in range(n):
            a=j/n*2*math.pi;p=np.array([r*math.cos(a)*3,r*math.sin(a)*3,seed*5.]);R0=.30*(1+.22*float(n3(p/3*2.2,.8)));z=.17*(1-r**1.6)*(1+.5*float(n3(p,.9)))-.05*r;V.append((R0*r*math.cos(a)*1.15,R0*r*math.sin(a),z))
    return newm('mound',V,gridf(14,n,True),ROCKO)
MND=[mound(i) for i in(1,2,3,4)]
RUB=[]
for i in range(26):
    q=random.Random(i);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);o=bpy.context.object;v=np.array([p.co[:] for p in o.data.vertices]);v*=(1+.28*n3(v+i*3,.9))[:,None]*[1,.8,.7];o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.materials.append(ROCKO);RUB.append((o,q.uniform(-1,1),q.uniform(-1,1),q.uniform(0,1),q.uniform(.02,.085),q.uniform(-7,7)))
# drop of water
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1);DROP=bpy.context.object;bpy.ops.object.shade_smooth();DROP.data.materials.append(emis(mat('water',color=(.55,.68,.75),rough=.03,coat=1),(.6,.8,1),.5));SPL=[inst(DROP.data,'spl') for _ in range(10)]
# bats
class Bat:
    def __init__(s,i):
        m=bpy.data.materials.get('bat') or mat('bat',color=(.035,.025,.022),rough=.8,sheen=.3);bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=10,radius=.032);b=bpy.context.object;b.data.materials.append(m);bpy.ops.object.shade_smooth();b.scale=(1,1.45,1);s.b=b
        s.w=[new('wing',[(0,-.03,0),(0,.05,0),(.09*g,-.055,.012),(.19*g,-.02,0),(.155*g,.055,0),(.10*g,.035,0),(.055*g,.07,0)],[(0,2,5,1),(2,3,4,5),(1,5,6)],m) for g in(1,-1)];s.e=[new('ear',[(-.010+x,-.03,.024),(.010+x,-.03,.024),(x*1.4,-.034,.056)],[(0,1,2)],m) for x in(-.016,.016)];s.ob=[b]+s.w+s.e;s.show(False)
    def show(s,on):
        for o in s.ob:o.hide_render=not on
    def at(s,p,d,t,sc=1.):
        s.show(True);M=Matrix.Translation(Vector(p))@Vector(d).normalized().to_track_quat('-Y','Z').to_matrix().to_4x4()@Matrix.Scale(sc,4);s.b.matrix_world=M@Matrix.Diagonal((1,1.45,1,1))
        for o,g in zip(s.w,(1,-1)):o.matrix_world=M@Matrix.Rotation(-g*(.15+.85*math.sin(t*46)),4,'Y')
        for o in s.e:o.matrix_world=M
BATS=[Bat(i) for i in range(4)]
# ================= turning to stone
class Stone:
    def __init__(s,act,rk,grow,objs,skip=()):
        """rk(rest position)->when each point turns (0..1.4)"""
        s.a=act;s.val=[];s.mods=[];s.grow=[];done={}
        for o in objs:
            if o in skip or not o.data.materials:continue
            me=o.data;n=len(me.vertices);co=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);k=rk(co,o);attr(me,'rk',k);attr(me,'rp',co,True);g=o.vertex_groups.new(name='stonev')
            idx=np.where(k<1.15)[0]
            if len(idx):
                g.add([int(i) for i in idx],1,'REPLACE');d=o.modifiers.new('stone','DISPLACE');d.texture=STX;d.texture_coords='LOCAL';d.mid_level=.40;d.vertex_group='stonev';d.strength=0;s.mods.append(d)
            for m in me.materials:
                if m and m.name not in done:done[m.name]=1;s.inject(m)
        for bn,p,h,w,dn,at in grow:o=inst(SPK[len(s.grow)%6],'grow');s.grow.append((o,bn,Vector(p),h,w,dn,at))
    def inject(s,m):
        nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];src=o.inputs[0].links[0].from_socket;v=N('ShaderNodeValue');v.outputs[0].default_value=-1;s.val.append(v)
        a=N('ShaderNodeAttribute');a.attribute_name='rk';r=N('ShaderNodeAttribute');r.attribute_name='rp';z=N('ShaderNodeTexNoise');z.inputs['Scale'].default_value=16;z.inputs['Detail'].default_value=2;L(r.outputs['Vector'],z.inputs['Vector'])
        f=N('ShaderNodeMath');f.operation='MULTIPLY_ADD';f.inputs[1].default_value=.30;f.inputs[2].default_value=-.15;L(z.outputs[0],f.inputs[0]);p=N('ShaderNodeMath');p.operation='ADD';L(a.outputs['Fac'],p.inputs[0]);L(f.outputs[0],p.inputs[1]);d=N('ShaderNodeMath');d.operation='SUBTRACT';L(v.outputs[0],d.inputs[0]);L(p.outputs[0],d.inputs[1]);g=N('ShaderNodeMapRange');g.inputs[1].default_value=-.012;g.inputs[2].default_value=.012;L(d.outputs[0],g.inputs[0]);x=N('ShaderNodeMixShader');L(g.outputs[0],x.inputs[0]);L(src,x.inputs[1]);L(rocknodes(nt,r.outputs['Vector'],2.6,c1=(.20,.185,.17),c2=(.52,.49,.45),wet=.1),x.inputs[2]);L(x.outputs[0],o.inputs[0])
    def set(s,lv,disp=.03,hide=False):
        """call after the pose is applied"""
        for v in s.val:v.outputs[0].default_value=lv if lv>0 else -1
        for d in s.mods:d.strength=disp*ss(.05,.5,lv);d.show_render=d.show_viewport=lv>.02
        A_=s.a.arm.matrix_world
        for o,bn,p,h,w,dn,at in s.grow:
            k=ss(at,at+.18,lv);o.hide_render=hide or k<=.01
            if k>.01:q=A_@(s.a.pos(bn)+s.a.glob(bn)@(p-s.a.head[bn]));o.matrix_world=Matrix.Translation(q)@Matrix.Rotation(math.pi if dn else 0,4,'X')@Matrix.Diagonal((w*k**.5,w*k**.5,h*k,1))
STX=bpy.data.textures.new('stonetex','CLOUDS');STX.noise_scale=.075;STX.noise_depth=2
