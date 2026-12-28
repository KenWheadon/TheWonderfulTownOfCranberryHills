from human import *
import math,random
from PIL import Image,ImageDraw,ImageFilter
from mathutils.bvhtree import BVHTree
R=random.Random(4);TX='~/w/tex/'
sc=lambda:bpy.context.scene.collection
def new(name,vs,fs,m,smooth=False,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in vs],[],[tuple(int(i) for i in f) for f in fs])
    if smooth:me.shade_smooth()
    if uv is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    if m:me.materials.append(m)
    o=bpy.data.objects.new(name,me);sc().objects.link(o);return o
TEAL=np.array([10,124,126.])
def textures():
    im=np.asarray(Image.open(A+'textures/male_elegantsuit01.jpg').convert('RGB').resize((2048,2048))).astype(np.float32)
    g=im.mean(2);k=np.clip((95-g)/40,0,1);H=2048
    yy,xx=np.mgrid[0:H,0:H]/H
    tie=(xx>.33)&(xx<.49)&(yy<.19);sat=np.asarray(Image.fromarray(np.clip((im[...,2]-im[...,0])*8,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)));k[tie&(sat>38)]=0
    rng=np.random.default_rng(1)
    weave=1+.06*rng.standard_normal((H,H))+.05*np.sin(xx*H*.9)*np.sin(yy*H*.9)
    sh=np.clip(g/36,.25,1.7)*weave
    o=im*(1-k[...,None])+(TEAL*sh[...,None])*k[...,None]
    t=im.copy();s=t.max(2)-t.min(2)     # tie: cream with dark-teal stripes stays as is
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(TX+'suit.png')
    H=1024;yy,xx=np.mgrid[0:H,0:H]/H
    w=1+.06*rng.standard_normal((H,H))+.05*np.sin(xx*H*.9)*np.sin(yy*H*.9)
    d=abs(xx-.5);w*=1-.5*np.exp(-((d-.035)/.0022)**2);w*=1-.25*np.exp(-((d-.031)/.0015)**2)*(np.sin(yy*400)>0)
    w*=1-.35*np.exp(-(np.minimum(xx,1-xx)/.003)**2)
    Image.fromarray(np.clip(TEAL*w[...,None],0,255).astype(np.uint8)).save(TX+'tube.png')
def spline(P,n):
    """arc-length resampled Catmull-Rom"""
    P=np.asarray(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    t=np.linspace(0,1,24,endpoint=False)[:,None]
    for i in range(len(P)-1):
        a,b,c,d=Q[i:i+4];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.vstack(o+[P[-1:]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]
    s=np.linspace(0,L[-1],n);return np.stack([np.interp(s,L,o[:,k]) for k in range(3)],1),L[-1]
def grate(m_iron,r=.138,th=.022):
    """round cast-iron sewer grate, centred at origin, axis z"""
    vs=[];fs=[]
    def ring(r0,r1,z0,z1,n=56):
        b=len(vs)
        for i in range(n):
            c,s=math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n)
            for r_,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1)):vs.append((r_*c,r_*s,z))
        for i in range(n):
            j=(i+1)%n
            for k in range(4):fs.append((b+i*4+k,b+j*4+k,b+j*4+(k+1)%4,b+i*4+(k+1)%4))
    def bar(x0,x1,y0,y1,z0,z1):
        b=len(vs);vs.extend([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
        fs.extend([(b,b+3,b+2,b+1),(b+4,b+5,b+6,b+7)]+[(b+k,b+(k+1)%4,b+4+(k+1)%4,b+4+k) for k in range(4)])
    ring(r*.86,r,-th/2,th/2);ring(r*.87,r*.95,th/2,th/2+.004)
    q=r*.87
    for i in range(-4,5):
        x=i*r*.185;h=math.sqrt(max(0,q*q-x*x));bar(x-r*.045,x+r*.045,-h,h,-th*.42,th*.42)
    for y in(-r*.42,0,r*.42):
        h=math.sqrt(q*q-y*y);bar(-h,h,y-r*.05,y+r*.05,-th*.46,th*.36)
    o=new('grate',vs,fs,m_iron);b=o.modifiers.new('b','BEVEL');b.width=.0022;b.segments=2;return o
def iron():
    m=mat('iron',color=(.09,.085,.08),rough=.55,metal=.75,bump=.6,bumpscale=120);nt=m.node_tree;b=nt.nodes['Principled BSDF']
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.45;r.color_ramp.elements[0].color=(.10,.098,.095,1);r.color_ramp.elements[1].position=.68;r.color_ramp.elements[1].color=(.20,.09,.04,1)
    nt.links.new(n.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color']);return m
def mustache(h):
    src=B['source'].astype(int);tri=src[B['indices'].reshape(-1,3).astype(int)];V=h.V
    bvh=BVHTree.FromPolygons(V.tolist(),tri.tolist());hz=h.head['head'].z
    ray=lambda x,z:bvh.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))
    # profile on the midline: nose tip, then the notch under it, then the lip
    zs=np.linspace(hz-.05,hz+.12,300);ys=np.array([(ray(.0005,z)[0] or Vector((0,9,0))).y for z in zs])
    nose=zs[np.argmin(ys)];sub=(zs<nose-.008)&(zs>nose-.03);base=zs[sub][np.argmax(ys[sub])]
    h.nose=nose;h.sub=base
    refs=[];ws=[];off=[];fs=[]
    def vert(x,z,lift):
        p,n,i,_=ray(x,z);t=tri[i];a,b,c=[Vector(V[k]) for k in t]
        M=np.array([b-a,c-a]).T;uv=np.linalg.lstsq(M,np.array(p-a),rcond=None)[0]
        o=n*(-1 if n.y>0 else 1)*lift*10
        refs.append(t);ws.append((1-uv.sum(),uv[0],uv[1]));off.append((o.x,o.z,-o.y));return len(refs)-1
    top=nose-.0195
    for sg in(-1,1):
        for k in range(230):
            u=R.random();x=.0012+u*.027;line=top-.0005-.0052*(u**1.6)
            z=line+R.gauss(0,.00055)*(1-.6*u);L=.0042*(.8+.4*R.random());a=.28+.35*u+R.gauss(0,.10)
            dx,dz=L*math.cos(a),-L*math.sin(a);wd=.00042
            i=vert(sg*x,z+wd,.0004);j=vert(sg*x,z-wd,.0004);l=vert(sg*(x+dx),z+dz,.0008);fs.append((i,j,l) if sg<0 else(j,i,l))
    m=mat('stache',color=(.012,.009,.008),rough=.45)
    for n in m.node_tree.nodes: pass
    return('stache',np.array(refs),np.array(ws),np.array(off),np.array(fs),None,m)
class SewerMan(Human):
    NR=240;NS=28
    def __init__(s):
        textures()
        super().__init__('sewer',dict(gender=1,age=.70,muscle=.5,weight=.42,race=dict(caucasian=1,african=0,asian=0)),
          face=dict(noseLength=.35,noseHump=.4,headLength=.35,cheekbones=.5,chinWidth=-.4,noseDepth=.3),
          items={'male_elegantsuit01':dict(tex=TX+'suit.png',rough=.75,sheen=.25,cut=lambda co,uv:(uv[:,:,1].mean(1)>.545)|(co[:,:,2].mean(1)>.3)|(abs(co[:,:,0]).mean(1)>.21+np.maximum(0,.32-co[:,:,2].mean(1))*.6)),
                 'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow001':dict(tint=(.25,.2,.18)),'short04':dict(tint=(.35,.3,.28),rough=.5,spec=.3),'teeth_front':dict(rough=.25),'tongue01':dict(rough=.4)},
          eyes='grey',bodycut=lambda v:v[:,2]>-.2,extra=lambda h:[mustache(h)])
        s.iron=iron();s.grate=grate(s.iron);top=s.V[(abs(s.V[:,0])<.02)][:,2].max()
        s.top=s.headtop()
        s.grate_rest=Matrix.Translation((0,s.head['head'].y-.012,s.top+.004))@Matrix.Rotation(math.radians(13),4,'X')@Matrix.Rotation(math.radians(24),4,'Z')
        s.tm=mat('tube',TX+'tube.png',rough=.75,sheen=.25,bump=.35,bumpscale=14)
        nr,ns=s.NR,s.NS;fs=[];uv=[]
        for i in range(nr-1):
            for j in range(ns):
                a,b=i*ns+j,i*ns+(j+1)%ns;fs.append((a,a+ns,b+ns,b));u0,u1=j/ns,(j+1)/ns;v0,v1=i*.12,(i+1)*.12
                uv+=[(u0,v0),(u0,v1),(u1,v1),(u1,v0)]
        s.tube=new('tube',np.zeros((nr*ns,3)),fs,s.tm,True,uv)
        bm=mat('button',color=(.02,.05,.05),rough=.25,coat=.5);s.btn=[]
        me=None
        for i in range(30):
            if me is None:
                bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.0125,depth=.006);o=bpy.context.object;o.data.materials.append(bm);md=o.modifiers.new('b','BEVEL');md.width=.0015;me=o.data
            else:
                o=bpy.data.objects.new('btn',me);sc().objects.link(o)
            s.btn.append(o)
        # a single dress shoe on the end of the tail
        inf=J('items/shoes01.json');b=Bin('items/shoes01.bin',inf['layout']);r=b['refs'].reshape(-1,3).astype(int)
        co=cv((s.P[r]*b['weights'].reshape(-1,3)[...,None]).sum(1)+b['offsets'].reshape(-1,3));t=b['indices'].reshape(-1,3).astype(int)
        f=b['source'].astype(int)[t];u=b['uv'].reshape(-1,2)[t];k=(co[f][:,:,0]>0).all(1)&~((u[:,:,0].mean(1)>.82)&(u[:,:,1].mean(1)>.72));f=f[k];u=u[k]
        us=np.unique(f);rm=np.zeros(len(co),int);rm[us]=range(len(us));c=co[us];s.shoe_co=c-[c[:,0].mean(),c[:,1].max()-.045,c[:,2].min()]
        s.shoemat=mat('shoe',A+'textures/shoes01.jpg',rough=.28,coat=.4,tint=(.16,.13,.12))
        s.shoefaces=(rm[f],u);s.shoe=new('tailshoe',s.shoe_co,rm[f],s.shoemat,True,u)
        s.shoemat_brown=mat('shoe2',A+'textures/shoes01.jpg',rough=.4,coat=.2)
    def headtop(s):
        hz=s.head['head'].z;v=s.V[np.unique(B['source'])];return v[(abs(v[:,0])<.04)&(v[:,2]>hz)][:,2].max()
    def rigid(s,o,bone,rest):
        m=Matrix.Translation(s.pos(bone))@s.glob(bone).to_4x4()@Matrix.Translation(-s.head[bone]);o.matrix_world=s.arm.matrix_world@m@rest
    def body(s,path,wob=0,shoe=True,twist=2.6):
        """path: world control points from the waist to the tail tip"""
        mw=s.arm.matrix_world;a=mw@s.pos('spine_02');p=mw@s.pos('pelvis');d=(p-a).normalized()
        P=[a+(p-a)*.25,p+d*.02]+[Vector(q) for q in path];C,L=spline(P,s.NR);nr,ns=s.NR,s.NS
        T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]
        f=np.array(mw.to_3x3()@(s.glob('pelvis')@Vector((0,-1,0))));F=np.zeros_like(C)
        for i in range(nr):
            f=f-T_[i]*f.dot(T_[i]);f/=np.linalg.norm(f);F[i]=f
        D=np.linspace(0,L,nr);tw=np.clip((D-.9)/1.2,0,1);tw=tw*tw*(3-2*tw)*twist
        S_=np.cross(T_,F);F2=F*np.cos(tw)[:,None]+S_*np.sin(tw)[:,None];S2=np.cross(T_,F2)
        r=.150-.012*np.clip(D/1.,0,1);end=np.clip((L-D)/1.6,0,1);r=r*(.36+.64*end**.7)
        q0=np.clip((D-.30)/.35,0,1);r=r*(.70+.30*q0*q0*(3-2*q0))
        r=r*(1+.012*np.sin(D*31)+.010*np.sin(D*47+1.3))
        j=np.arange(ns)/ns*2*math.pi+math.pi;c=np.cos(j);q=np.sin(j)
        co=C[:,None]+(r[:,None,None]*(F2[:,None]*c[None,:,None]*.94+S2[:,None]*q[None,:,None]))
        # folds bunch on the inside of bends
        K=np.gradient(T_,axis=0)/(L/nr);dt=np.einsum('ik,ijk->ij',K,(co-C[:,None])/r[:,None,None])
        co+=(co-C[:,None])*(np.clip(dt,0,3)*.018*np.sin(D*95)[:,None])[...,None]
        co[...,2]=np.maximum(co[...,2],.004)
        s.tube.data.vertices.foreach_set('co',co.astype(np.float32).ravel());s.tube.data.update();s.path=C;s.L=L
        for k,o in enumerate(s.btn):
            x=.42+k*.17
            i=np.searchsorted(D,x)
            if x>L-.5: o.hide_render=True;continue
            o.hide_render=False;n=Vector(F2[i]);t=Vector(T_[i]);M=Matrix((n.cross(t),t,n)).transposed().to_4x4()
            o.matrix_world=Matrix.Translation(Vector(C[i])+n*(r[i]*.94+.001))@M
        s.shoe.hide_render=not shoe
        if shoe:
            t=Vector(T_[-1]);h=math.atan2(t.y,t.x);s.shoe.matrix_world=Matrix.Translation((C[-1][0],C[-1][1],.003+max(0,C[-1][2]-.06)))@Matrix.Rotation(h+math.pi/2,4,'Z')
    def finish(s):
        s.rigid(s.grate,'head',s.grate_rest)
