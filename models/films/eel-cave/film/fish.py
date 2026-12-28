"""Fish head that replaces a Human's head. Profiles are (y,z) in metres from the neck joint; the fish faces -Y."""
from human import *
import math
from PIL import Image,ImageFilter
TX='~/w/tex/'
sc=lambda:bpy.context.scene.collection
OUT=np.array([(.072,-.09),(.070,-.02),(.076,.06),(.082,.13),(.070,.20),(.030,.257),(-.03,.285),(-.10,.283),(-.165,.258),(-.215,.226),(-.250,.198)])-[0,.03]
INN=np.array([(-.060,-.09),(-.062,-.03),(-.066,.010),(-.072,.040),(-.080,.060),(-.098,.072),(-.125,.082),(-.155,.095),(-.19,.115),(-.222,.140),(-.250,.166)])-[0,.03]
WID=np.array([.064,.066,.073,.080,.086,.090,.086,.076,.062,.047,.034])
def cr(P,t):
    P=np.asarray(P,float);P=P[:,None] if P.ndim==1 else P;n=len(P)-1;Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);x=np.clip(t,0,1)*n;i=np.minimum(x.astype(int),n-1);f=(x-i)[:,None];a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]
    return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
NU,NT,NL,NI=190,120,9,10
UOP=.50           # where the gill cover ends at mid height
def uop(s):       # gill-cover edge as a function of s=sin(theta) (-1 belly .. 1 back)
    return UOP-.13*np.exp(-((s+.12)/.55)**2)+.16*sm(.45,.95,s)+.10*sm(-.55,-1,s)
def surf(u,th):
    """rest surface at (u,theta); theta 0 = left side (+x), pi/2 = back"""
    u=np.asarray(u,float);th=np.asarray(th,float);O=cr(OUT,u.ravel()).reshape(*u.shape,2);I=cr(INN,u.ravel()).reshape(*u.shape,2);w=cr(WID,u.ravel()).reshape(u.shape)
    s,c=np.sin(th),np.cos(th);e=.92
    S=np.sign(s)*abs(s)**e;C_=np.sign(c)*abs(c)**e
    # slimmer towards the back ridge, fuller cheeks
    w=w*(1-.16*np.clip(s,0,1)**2*sm(.2,.6,u))
    d=u-uop(s);op=np.where(d>0,np.exp(-d/.16),0)*sm(-.004,.006,d)*.0085*np.clip(1.15-s*s,0,1)
    d2=u-(uop(s)+.135);op=op+np.where(d2>0,np.exp(-d2/.07),0)*sm(-.004,.01,d2)*.0032*np.clip(1-s*s,0,1)
    m=(O+I)/2;h=(O-I)/2;hl=np.linalg.norm(h,axis=-1)
    y=m[...,0]+h[...,0]*S*(1+op/hl);z=m[...,1]+h[...,1]*S*(1+op/hl);x=(w+op)*C_
    return np.stack([x,y,z],-1)
def paint():
    H=2048;rng=np.random.default_rng(5);v,h=np.mgrid[0:H,0:H]/H;u=1-v;th=h*2*np.pi;s=np.sin(th)
    def nz(k):
        a=rng.standard_normal((k,k));im=Image.fromarray(a.astype(np.float32)).resize((H,H),Image.BICUBIC);return np.asarray(im)
    n1,n2,n3=nz(9),nz(40),nz(200)
    back=np.array([150,30,12.]);side=np.array([222,84,20.]);gold=np.array([238,140,52.]);bel=np.array([238,206,172.])
    t=s+.10*n1+.03*n2
    k1=sm(.15,.85,t)[...,None];k2=sm(-.75,-.15,t)[...,None];k3=sm(-.35,.25,t)[...,None]
    c=bel*(1-k2)+(gold*(1-k3)+side*k3)*k2;c=c*(1-k1)+back*k1
    # overlapping scales, free edges toward the collar
    A,Bn=.0135,34;L=.47;row=u*L/(A*.62);col=h*Bn
    hgt=np.zeros((H,H));edge=np.ones((H,H));done=np.zeros((H,H),bool)
    for r in range(3,-3,-1):
        k=np.floor(row)+r;cx=np.round(col-.5*(k%2))+.5*(k%2);dx=(col-cx)/.5*.98;dy=(row-k)*.62
        q=np.hypot(dx*.80,np.where(dy<0,dy*.92,dy*.8));hit=(q<.90)&~done&(dy<.95);hgt[hit]=(.35+.6*q-1.0*np.clip(q-.80,0,1)*4)[hit]*1;edge[hit]=q[hit];done|=hit
    d=u-uop(s);sc_=1-sm(-.006,.004,d)
    cs=c*(1.10-.55*sm(.62,.90,edge)+.10*np.exp(-(edge/.45)**2))[...,None]
    cs=cs*(1-.12*sm(.3,.9,s)[...,None]);cheek=c*(1+.05*n2+.05*n3)[...,None]
    fre=sm(1.25,1.9,n3*.6+n2*.8+n1*.5)*sm(-.2,.4,s);cheek=cheek*(1-.45*fre[...,None])
    c=cs*sc_[...,None]+cheek*(1-sc_[...,None])
    g=np.exp(-((d+.007)/.008)**2)*np.clip(1.25-s*s*1.1,0,1);c=c*(1-.72*g[...,None])+np.array([70,8,8.])*.6*g[...,None]
    d2=u-(uop(s)+.135);g2=np.exp(-(d2/.007)**2)*np.clip(1-s*s*1.2,0,1);c=c*(1-.35*g2[...,None])
    lip=sm(.955,.985,u)[...,None];c=c*(1-lip)+(np.array([214,112,74.])*(1+.05*n2)[...,None])*lip
    for a in(math.radians(52),math.radians(128)):   # nostrils
        q=np.hypot((u-.905)*L,(h-a/2/np.pi)*.24);c=c*(1-.9*np.exp(-(q/.0032)**2))[...,None]
    hh=np.where(sc_>.5,hgt,.5+.05*n3+.05*n2)-.8*g-.4*g2
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(TX+'fish.png');a=hh-hh.min();a/=a.max();Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).save(TX+'fishb.png')
    # fins: rays along v
    H=512;v,h=np.mgrid[0:H,0:H]/H;ray=(.5+.5*np.cos(h*2*np.pi*15))**4;c=(np.array([225,92,26.])*(1-v[...,None])+np.array([150,26,10.])*v[...,None])*(.72+.45*ray[...,None]);Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(TX+'fin.png')
def finmat():
    m=mat('fin',TX+'fin.png',rough=.35,coat=.3);nt=m.node_tree;b=nt.nodes['Principled BSDF'];o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0]
    q=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(t.outputs[0],q.inputs[0]);x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.38;nt.links.new(b.outputs[0],x.inputs[1]);nt.links.new(q.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
def newm(name,co,fs,m,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata(np.asarray(co).tolist(),[],[tuple(map(int,f)) for f in fs]);me.shade_smooth()
    if uv is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    for q in(m if isinstance(m,list) else[m]):me.materials.append(q)
    o=bpy.data.objects.new(name,me);sc().objects.link(o);return o
def gridf(a,b,wrap=False):
    f=[]
    for i in range(a-1):
        for j in range(b if wrap else b-1):k=(j+1)%b;f.append((i*b+j,i*b+k,(i+1)*b+k,(i+1)*b+j))
    return f
class FishHead:
    def __init__(s,hum):
        s.h=hum;(paint() if not __import__('os').environ.get('NOTEX') else None);s.n0=np.array(hum.head['neck_01'])
        th=np.arange(NT)/NT*2*np.pi;uu=np.linspace(0,1,NU)
        U,T_=np.meshgrid(uu,th,indexing='ij');P=surf(U,T_)
        # lips: roll forward and inwards, then the inside of the mouth
        R_=P[-1];cen=R_.mean(0);rel=R_-cen;L=[];sn=np.sin(th)[:,None]
        for k in range(1,NL+1):
            a=k/NL*math.pi*1.12;f=.0085*math.sin(a);q=.0125*(1-math.cos(a))/2
            r=rel*np.array([1-q/.034*1.0,1,1]);r[:,2]=rel[:,2]*max(.02,(1-q/.0160*1.22)) if True else 0;r=r+cen;r[:,1]-=f*1.25;L.append(r)
        e=L[-1]
        for k in range(1,NI+1):
            t=k/NI;r=e.copy();r[:,1]+=t*.13;r[:,0]*=1+.5*math.sin(t*2.6);r[:,2]=cen[2]+(e[:,2]-cen[2])*(1+t*2)-.012*t;L.append(r)
        s.P=np.vstack([P.reshape(-1,3)]+L);s.U=np.r_[U.ravel(),np.full(NT*(NL+NI),1.)];s.T=np.r_[T_.ravel(),np.tile(th,NL+NI)]
        nr=NU+NL+NI;fs=gridf(nr,NT,True);uv=[]
        ru=np.r_[uu,np.linspace(.99,1,NL+NI)]
        for i in range(nr-1):
            for j in range(NT):uv+=[(j/NT,ru[i]),((j+1)/NT,ru[i]),((j+1)/NT,ru[i+1]),(j/NT,ru[i+1])]
        sk=mat('fishskin',TX+'fish.png',rough=.34,spec=.6,coat=.55,sss=.05);nt=sk.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Coat Roughness'].default_value=.12
        t=nt.nodes.new('ShaderNodeTexImage');t.image=img(TX+'fishb.png',True);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0022;nt.links.new(t.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
        s.skin=sk;ins=mat('mouth',color=(.30,.045,.035),rough=.35,coat=.3)
        s.ob=newm('fishhead',s.P,fs,[sk,ins],uv);s.ob.data.polygons.foreach_set('material_index',[1 if i//NT>=NU+NL-2 else 0 for i in range(len(fs))])
        fm=finmat();s.parts=[]
        # dorsal fin with spines
        na,nb=61,8;a=np.linspace(0,1,na);u=.10+.50*a;base=surf(u,np.full(na,np.pi/2));O=cr(OUT,u);d=np.gradient(O,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];nrm=np.stack([d[:,1],-d[:,0]],1);nrm*=np.sign((nrm*(O-cr(INN,u))).sum(1))[:,None]
        ht=.066*np.sin(np.pi*np.clip(a*.93+.05,0,1))**.7*(1-.30*a);ht*=.80+.20*abs(np.cos(a*np.pi*10))**.7
        co=[];
        for j in range(nb):
            q=j/(nb-1);p=base.copy();p[:,1]+=nrm[:,0]*(ht*q-.004)-d[:,0]*.030*q;p[:,2]+=nrm[:,1]*(ht*q-.004)-d[:,1]*.030*q;p[:,0]+=.003*np.sin(a*np.pi*10+j*.3)*q;co.append(p)
        co=np.vstack(co);f=gridf(nb,na);uv=[(k%na/(na-1)*.667,1-k//na/(nb-1)) for q in f for k in q]
        s.dors=newm('dorsal',co,f,fm,uv);s.dors.modifiers.new('s','SOLIDIFY').thickness=.0022;s.parts.append((s.dors,co,np.tile(u,nb),None))
        # pectoral fins, set just behind the gill covers like ears
        s.pec=[]
        for g in(1,-1):
            na,nb=33,12;an=np.linspace(-1,1,na);co=[]
            root=surf(np.array(.335),np.array(-.12 if g>0 else math.pi+.12))
            for j in range(nb):
                q=j/(nb-1);L_=.125*(1-.35*((an+.25)/1.25)**2)*(.95+.05*np.cos(an*np.pi*8));w=an*.62
                r=q*L_;yy=r*np.cos(w)+.004*0;zz=r*np.sin(w)+an*.014*(1-q);xx=.010*np.sin(q*2.6)+.0025*np.cos(an*np.pi*7.5)*q-.02*q*an*an
                co.append(np.stack([xx*g,yy,zz],1))
            co=np.vstack(co);f=gridf(nb,na);uv=[(k%na/(na-1)*.6,1-k//na/(nb-1)) for q in f for k in q]
            o=newm('pec',co,f,fm,uv);o.modifiers.new('s','SOLIDIFY').thickness=.002;s.pec.append((o,co,np.array(root),g))
        # eyes
        s.eyes=[]
        em=mat('fisheye',color=(1,1,1),rough=.05,coat=1);nt=em.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0])
        mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.03;mr.inputs[2].default_value=.03;nt.links.new(sp.outputs['Z'],mr.inputs[0]);r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(mr.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
        # colour by height along the gaze axis (z of the ball, radius .029)
        z=lambda deg:(.029*math.cos(math.radians(deg))+.03)/.06
        e=r.color_ramp.elements;e[0].position=0;e[0].color=(.10,.03,.015,1);e[1].position=1;e[1].color=(.002,.002,.002,1)
        for dg,c in((66,(.16,.05,.02)),(60,(.80,.46,.10)),(42,(.95,.68,.22)),(36.5,(.55,.28,.05)),(35,(.002,.002,.002))):x=e.new(z(dg));x.color=(*c,1)
        rim=mat('rim',color=(.42,.07,.02),rough=.35,coat=.4)
        for g in(1,-1):
            p=surf(np.array(.715),np.array(.36 if g>0 else math.pi-.36));p1=np.array(p)-np.array([.0125*g,0,.002])
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=.029);o=bpy.context.object;o.name='eye';o.data.materials.append(em);bpy.ops.object.shade_smooth()
            bpy.ops.mesh.primitive_torus_add(major_segments=48,minor_segments=12,major_radius=.0262,minor_radius=.0052);k=bpy.context.object;k.data.materials.append(rim);bpy.ops.object.shade_smooth()
            s.eyes.append((o,k,p1,g))
        # barbels
        s.barb=[]
        for g in(1,-1):
            n=14;q=np.linspace(0,1,n);rt=surf(np.array(.955),np.array(-.28 if g>0 else math.pi+.28));cp=np.stack([rt[0]+g*(.004+.020*q),rt[1]-.012*np.sin(q*2.2),rt[2]-.040*q**1.3],1);r=.0030*(1-.8*q);co=[];
            for i in range(n):
                for j in range(8):t=j/8*2*math.pi;co.append(cp[i]+r[i]*np.array([math.cos(t),math.sin(t),0]))
            co=np.array(co);o=newm('barb',co,gridf(n,8,True),rim);s.barb.append((o,co))
        s.all=[s.ob,s.dors]+[p[0] for p in s.pec]+[x for e in s.eyes for x in e[:2]]+[b[0] for b in s.barb]
    def pose(s,open=0,gaze=(0,0),flare=0,t=0,puff=0,glub=0):
        """gaze: degrees (yaw, pitch) for both eyes; flare 0..1 lifts the side fins; puff opens the gills"""
        h=s.h;M=np.array(h.arm.matrix_world)
        def bm(b):return np.array((Matrix.Translation(h.pos(b))@h.glob(b).to_4x4()@Matrix.Translation(-h.head[b])))
        Ms,Mn,Mh=bm('spine_03'),bm('neck_01'),bm('head')
        def skin(p,u):
            q=np.c_[p+s.n0,np.ones(len(p))];a=1-sm(.06,.22,u);c=sm(.16,.42,u);b=np.clip(1-a-c,0,1);k=a+b+c
            return ((q@Ms.T)*(a/k)[:,None]+(q@Mn.T)*(b/k)[:,None]+(q@Mh.T)*(c/k)[:,None])[:,:3]
        def jaw(p,th=None,low=None):
            p=p.copy();lo=low if low is not None else np.clip((1-np.sin(th))/2,0,1);f=sm(-.12,-.235,p[:,1]);a=math.radians(34)*open*lo*f
            y0,z0=-.150,.120;dy,dz=p[:,1]-y0,p[:,2]-z0;c,q=np.cos(a),np.sin(a);p[:,1]=y0+dy*c-dz*q*-1*-1;p[:,2]=z0+dy*q+dz*c
            up=(1-lo)*f*open;p[:,1]-=.010*up;p[:,2]+=.007*up;p[:,0]*=1-.20*open*sm(-.20,-.25,p[:,1]);return p
        P=s.P.copy();s_=np.sin(s.T)
        if puff:
            d=s.U-uop(s_);k=np.where(d>0,np.exp(-d/.10),0)*np.clip(1-s_**2,0,1)*(s.U<.99);P[:,0]+=np.sign(P[:,0])*k*.012*puff
        P=jaw(P,s.T);u=np.where(np.arange(len(P))<NU*NT,s.U,1.)
        def put(o,co):o.data.vertices.foreach_set('co',co.astype(np.float32).ravel());o.data.update();o.matrix_world=h.arm.matrix_world
        put(s.ob,skin(P,u));put(s.dors,skin(s.parts[0][1],s.parts[0][2]))
        H=h.arm.matrix_world@Matrix(Mh.tolist())@Matrix.Translation(s.n0.tolist());s.H=H
        for o,co,rt,g in s.pec:
            a=math.radians(24+34*flare+4*math.sin(t*2.1+g*.4));o.matrix_world=H@Matrix.Translation(rt.tolist())@Matrix.Rotation(a*g*-1,4,'Z')@Matrix.Rotation(math.radians(8-22*flare),4,'X')
        for o,k,p,g in s.eyes:
            n=Vector((g*1.0,-.34,.16)).normalized();q=n.to_track_quat('Z','Y').to_matrix().to_4x4();k.matrix_world=H@Matrix.Translation((p+np.array(n)*.0125).tolist())@q
            y,x=math.radians(gaze[0]),math.radians(gaze[1]);d=Matrix.Rotation(y,3,'Z')@Matrix.Rotation(-x*g,3,'Y')@n;o.matrix_world=H@Matrix.Translation(p.tolist())@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for o,co in s.barb:put(o,skin(jaw(co,low=np.full(len(co),.35)),np.ones(len(co))))
