"""Tracksuit crab, shared by the crab family film and the Dry Eye Eel adventure. Needs bpy and numpy only.

    from crab import Crab
    c = Crab('dad')                                   # cobalt tracksuit, orange-brown shell (the film star)
    c.pose(x, y, yaw=0, s=1.4, ...)                   # once per frame, nothing depends on the frame number
    c.show(False)

Faces -Y at yaw 0. s=1 is about 1.05 m to the top of the shell (eyes a bit higher), so s=2.7 is about 3 m.
pose() arguments
    z height, yaw/pitch/roll degrees (pitch>0 leans forward), crouch 0..1
    dist  metres walked (drives the legs), wdir local walking direction, default sideways (1,0)
    l, r  claws ('l' is his left, +X at yaw 0): dict(p=world point to grip, d=world finger direction, open=0..1, roll=deg)
          or dict(q=point in crab units relative to him, ...) ; None rests
    mouth 0..1 talking range is about 0..0.45, 1 is wide enough to swallow someone (about .52*s wide, .46*s tall)
    gaze (yaw, pitch) degrees, look (x,y,z) world point overrides it ; lid 0 open .. 1 shut, default .5 deadpan ; brow -1 sad .. 1 angry
    chew  phase in radians or None ; t seconds for idle motion ; warp function(world verts)->world verts applied last
voice for his line: kokoro v1.0 "bm_lewis", lang en-gb, then 2.5 semitones down by resampling (create at speed .92*2**(2.5/12)=1.063, play back at 2**(-2.5/12)).
c.mouth_world() gives the centre of the open mouth, c.grip('r') the point between the claw fingers.
"""
import bpy,numpy as np,math
A=np.array
def ss(a,b,t):
    u=np.clip((t-a)/(b-a),0,1);return u*u*(3-2*u)
def rot(ax,d):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d));return A({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],float)
def nrm(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def vnoise(p,f,seed=0):
    q=p*f+seed*7.3;return (np.sin(q[:,0]*1.7+q[:,1]*2.3+1)+np.sin(q[:,1]*2.9-q[:,2]*1.9+2)+np.sin(q[:,2]*2.6+q[:,0]*1.3+4)+np.sin((q[:,0]+q[:,2])*3.7+q[:,1]))/4
def tube_faces(n,k,cap=True,b=0):
    f=[(b+i*k+j,b+i*k+(j+1)%k,b+(i+1)*k+(j+1)%k,b+(i+1)*k+j) for i in range(n-1) for j in range(k)]
    if cap:f+=[tuple(b+j for j in range(k))[::-1],tuple(b+(n-1)*k+j for j in range(k))]
    return f
def tube(P,R,k,up=(0,0,1),R2=None):
    """rings of k points round path P; R in the side direction, R2 along 'up'"""
    P=np.asarray(P,float);R=np.asarray(R,float);R2=R if R2 is None else np.asarray(R2,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    u=np.asarray(up,float);U=np.zeros_like(P)
    for i in range(len(P)):
        u=u-T[i]*(u@T[i]);n=np.linalg.norm(u);u=u/n if n>1e-6 else nrm(np.cross(T[i],(1,.3,.1)));U[i]=u
    S=np.cross(T,U);a=np.arange(k)*2*math.pi/k
    return (P[:,None]+S[:,None]*(np.cos(a)[None,:,None]*R[:,None,None])+U[:,None]*(np.sin(a)[None,:,None]*R2[:,None,None])).reshape(-1,3)
def bez(p,n):
    p=np.asarray(p,float);t=np.linspace(0,1,n)[:,None]
    while len(p.shape)==2 and p.shape[0]>1:
        if p.shape[0]==3:return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
        if p.shape[0]==4:return (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
        break
    return p[0]+(p[-1]-p[0])*t
def mat_shell(name,sat=1):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];L=nt.links.new
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='Col';n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=5
    co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest';L(co.outputs['Vector'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[1].position=.66;e[0].color=(.52,.42,.40,1);e[1].color=(1.12,1.1,1.05,1)
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L(n.outputs['Fac'],r.inputs[0]);L(at.outputs['Color'],x.inputs[6]);L(r.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color'])
    n2=nt.nodes.new('ShaderNodeTexVoronoi');n2.feature='SMOOTH_F1';n2.inputs['Scale'].default_value=30;L(co.outputs['Vector'],n2.inputs['Vector']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.16;bp.inputs['Distance'].default_value=.02;bp.invert=True;L(n2.outputs['Distance'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.36;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.12;return m
def mat_cloth(name,img):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];L=nt.links.new
    i=nt.nodes.new('ShaderNodeTexImage');i.image=img;L(i.outputs[0],b.inputs['Base Color']);co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest'
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=11;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.2;L(co.outputs['Vector'],n.inputs['Vector']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.45;bp.inputs['Distance'].default_value=.03;L(n.outputs['Fac'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.55;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Sheen Roughness'].default_value=.4;return m
def mat_plain(name,c,rough=.4,coat=0,metal=0,sss=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Metallic'].default_value=metal;b.inputs['Subsurface Weight'].default_value=sss;return m
def img_from(name,a):
    """a: HxWx3 linear-ish display colours 0..1, row 0 at the bottom"""
    h,w=a.shape[:2];im=bpy.data.images.new(name,w,h);q=np.ones((h,w,4),np.float32);q[...,:3]=a;im.pixels.foreach_set(q.ravel());im.pack();return im
NT,NP=144,64;ZC,HW,HD=.66,.53,.37;TOP,BOT=.27,.37;ZM=.585;MW=.25
LEGS=[(g,i) for g in(1,-1) for i in range(4)]
class Crab:
    COBALT=(.05,.20,.72)
    def __init__(s,name='crab',shell=(.62,.17,.045),belly=(.80,.52,.30),suit=COBALT,stripe=(.90,.90,.88),stache=1.,big='r',back=None,spines=True,eye=(.62,.36,.05)):
        s.name=name;s.P={};s.stache=stache;s.big=big;s.sh=A(shell);s.be=A(belly);s.ms=mat_shell(name+'_shell')
        n=256;a=np.ones((8,n,3),np.float32)*A(suit,np.float32)
        for c in(-.052,0,.052):a[:,[int((.0+c)%1*n)+q for q in range(-2,4)]]=stripe
        s.mc=mat_cloth(name+'_sleeve',img_from(name+'_sl',a));w,h=1024,512;a=np.ones((h,w,3),np.float32)*A(suit,np.float32)
        a[:,w//4*3-7:w//4*3+7]=(.35,.35,.36);a[::6,w//4*3-7:w//4*3+7]=(.12,.12,.12);a[:int(h*.10)]*=.75
        for g in(-1,1):
            for c in(0,1,2):a[int(h*.12):,w//4*3+g*(178+c*17)-4:w//4*3+g*(178+c*17)+4]=stripe
        if back is not None:   # boolean mask, row 0 at the bottom, printed on the back
            H_,W_=back.shape;y0,x0=int(h*.40),w//4-W_//2;a[y0:y0+H_,x0:x0+W_][back]=stripe
        s.mj=mat_cloth(name+'_jacket',img_from(name+'_jk',a));dk=A(suit)*.55;s.mr=mat_cloth(name+'_rib',img_from(name+'_rb',np.where((np.arange(256)%8<5)[None,:,None],A(suit)*.85,dk).astype(np.float32).repeat(4,0)))
        s.mm=mat_plain(name+'_mouth',(.16,.018,.018),.35,.3);s.mt=mat_plain(name+'_teeth',(.72,.62,.44),.35,.3);s.mw=mat_plain(name+'_eye',(.80,.77,.70),.12,1);s.mz=mat_plain(name+'_zip',(.55,.55,.56),.3,0,1)
        s.mi=mat_plain(name+'_iris',eye,.15,1);s.mp=mat_plain(name+'_pupil',(.004,.004,.005),.08,1)
        s.base(spines);s.hidden=None;s.first=True;s.pose(0,0,s=1.)
    # ---- surfaces in body space
    def surf(s,phi,th,off=0):
        sp=np.sin(phi);cp=np.cos(phi);r=sp**.78;z=ZC+np.where(cp>0,TOP*np.abs(cp)**.9,-BOT*np.abs(cp)**.95)
        edge=np.exp(-((z-(ZC+.055))/.035)**2);r=r*(1+.055*edge)-.03*np.exp(-((z-ZM)/.07)**2)
        front=np.clip(-np.sin(th),0,1);fx=np.cos(th);sq=np.sign(fx)*np.abs(fx)**.9
        x=(HW+off)*r*sq;y=(HD+off)*r*np.sin(th)*(1-.06*front);z=z+off*cp
        z=z+.055*np.exp(-((z-(ZC+.055))/.10)**2)*(-.5*fx**2+.25*front)          # the edge dips at the sides
        m=ss(.04,.2,-y);z=z-.035*np.clip(np.abs(x)/MW,0,1.3)**2*np.exp(-np.abs(z-ZM)/.07)*m
        return np.stack([x,y,z],-1)
    def add(s,k,F,m,uv=None,col=None,n=None,smooth=True):s.P[k]=dict(F=F,m=m,uv=uv,col=col)
    def base(s,spines):
        th=np.arange(NT)*2*math.pi/NT;ph=np.linspace(.02,math.pi-.02,400);z=s.surf(ph,np.full(400,-math.pi/2))[:,2];pm=ph[np.argmin(np.abs(z-ZM))]
        k0=int(NP*.62);rows=np.r_[np.linspace(.03,pm,k0),np.linspace(pm,math.pi-.03,NP-k0)];s.k0=k0
        G=np.stack([s.surf(np.full(NT,p),th) for p in rows]);V=G.reshape(-1,3);s.up=np.repeat(np.arange(NP)<k0,NT)
        lip=np.exp(-((V[:,2]-ZM+.035*np.clip(np.abs(V[:,0])/MW,0,1.3)**2)/.022)**2)*(V[:,1]<-.1)*(1-ss(MW*.95,MW*1.2,np.abs(V[:,0])))
        V[:,1]-=.020*lip;V[:,2]+=.010*np.maximum(0,vnoise(V,9))*(V[:,2]>ZC+.05)+.012*np.exp(-(V[:,0]/.07)**2)*(V[:,2]>ZC+.12)*np.cos(V[:,1]*9)
        s.V0=V;F=tube_faces(NP,NT);F=[f for i,f in enumerate(F) if not (k0-1)*NT<=i<k0*NT]
        t=ss(ZC-.0,ZC+.08,V[:,2])[:,None];C=s.be*(1-t)+s.sh*t;C=C*(1-.35*lip[:,None]*A([.6,1,1]));C*=(1-.25*np.exp(-((V[:,2]-(ZC+.03))/.02)**2))[:,None]
        S=[V];n=len(V)
        if spines:
            for g in(1,-1):
                for i in range(6):
                    a=-math.pi/2+g*(.62+.25*i);p=s.surf(A([1.36]),A([a]))[0];q=p*A([1,1,0]);d=nrm(q/A([HW**2,HD**2,1]))+A([0,-.35,.25]);d=nrm(d);L=.085-.007*i
                    X=tube(np.stack([p-d*.02,p+d*L*.35,p+d*L*.75,p+d*L]),A([.030,.021,.010,.002]),8);F+=tube_faces(4,8,b=n);n+=32;S.append(X);C=np.r_[C,np.r_[np.tile(s.sh,(16,1)),np.tile(s.sh*.5+.35,(16,1))]]
        s.SP=np.concatenate(S);s.up=np.r_[s.up,np.ones(len(s.SP)-len(V),bool)];s.add('shell',F,s.ms,col=C)
        # jacket: offset skin from the collar line down
        nj=26;u=np.linspace(0,1,nj);fr=np.clip(-np.sin(th),0,1)**1.0;zt=.600-.105*ss(.35,.95,fr)
        J=[]
        PH=np.linspace(1.2,math.pi-.02,300)
        for j,a in enumerate(th):
            z=s.surf(PH,np.full(300,a))[:,2];p0=np.interp(-zt[j],-z,PH);J.append(s.surf(p0+(math.pi-.02-p0)*u,np.full(nj,a),.022+.012*np.sin(u*math.pi)))
        J=np.stack(J,1).reshape(-1,3);J+=(vnoise(J,13,2)*.007)[:,None]*nrm(1)*A([1,1,0])*np.sign(J);s.J0=J;F=tube_faces(nj,NT,cap=False)
        uv=[]
        for f in F:
            i,j=f[0]//NT,f[0]%NT;uv+=[(j/NT,1-i/(nj-1)),((j+1)/NT,1-i/(nj-1)),((j+1)/NT,1-(i+1)/(nj-1)),(j/NT,1-(i+1)/(nj-1))]
        s.add('jacket',F,s.mj,uv=uv)
        # stand-up collar, open at the front
        T=J[:NT];c=[]
        for dz,o in((-.02,.012),(.0,.018),(.035,.030),(.052,.028),(.050,.012),(.02,.004),(-.02,.0)):c.append(T*A([1,1,1])+np.c_[np.cos(th)*o,np.sin(th)*o,np.full(NT,dz)*(1-.35*fr)])
        s.C0=np.concatenate(c);F=[f for f in tube_faces(7,NT,cap=False) if abs((f[0]%NT)-NT*3//4+.5)>1.5];s.add('collar',F,s.mr,uv=sum([[(f[0]%NT/NT*6%1,.1),((f[0]%NT+1)/NT*6%1 or 1,.1),((f[0]%NT+1)/NT*6%1 or 1,.9),(f[0]%NT/NT*6%1,.9)] for f in F],[]))
        zp=T[NT*3//4]+A([0,-.03,-.035]);s.Z0=np.concatenate([tube(np.stack([zp,zp+A([0,-.004,-.05])]),[.012,.012],10,up=(0,1,0),R2=[.005,.005]),tube(np.stack([zp+A([0,-.004,-.05]),zp+A([0,-.004,-.085])]),[.006,.009],10,up=(0,1,0),R2=[.003,.003])]);s.add('zip',tube_faces(2,10)+tube_faces(2,10,b=20),s.mz)
        s.xs=np.sin(np.linspace(-math.pi/2,math.pi/2,25))*MW;row=s.V0[(k0-1)*NT:k0*NT];f=row[:,1]<0;o=np.argsort(row[f][:,0]);s.lx,s.ly,s.lz=(row[f][o][:,i] for i in range(3))
        K=48;s.add('cavity',tube_faces(7,K,cap=False)+[tuple(6*K+j for j in range(K))],s.mm)
        s.add('teeth',sum([[(b+0,b+1,b+2,b+3),(b+4,b+5,b+1,b+0),(b+5,b+6,b+2,b+1),(b+6,b+7,b+3,b+2),(b+7,b+4,b+0,b+3)] for b in range(0,64,8)],[]),s.mt)
        s.add('tongue',tube_faces(9,12),mat_plain(s.name+'_tng',(.50,.13,.11),.3,.5,0,.1))
        # limbs
        F=[];uv=[];n=0
        for q in range(10):
            f=tube_faces(22,20,cap=False,b=n);F+=f;n+=22*20
            for g in f:
                i,j=(g[0]%(440))//20,g[0]%20;a=(j-5)/20;uv+=[(a,i/21),(a+.05,i/21),(a+.05,(i+1)/21),(a,(i+1)/21)]
        s.add('limbs',F,s.mc,uv=uv);F=[];n=0
        for q in range(10):F+=tube_faces(5,20,b=n);n+=100
        s.add('cuffs',F,s.mr,uv=sum([[(f[0]%20/20*4%1,.1),((f[0]%20/20*4%1)+.2,.1),((f[0]%20/20*4%1)+.2,.9),(f[0]%20/20*4%1,.9)] if len(f)==4 else [(0,0)]*20 for f in F],[]))
        F=[];n=0;C=[]
        for q in LEGS:F+=tube_faces(9,14,b=n);n+=126;t=np.linspace(0,1,9).repeat(14)[:,None];C.append((s.sh*(1-t)+t*A([.10,.05,.035])))
        for g in(1,-1):s.claw_topo(F,C,n);n+=s.cn
        for q in range(2):F+=tube_faces(12,12,b=n);n+=144;C.append(np.tile(s.sh*.8+s.be*.15,(144,1)))
        for q in range(4):F+=tube_faces(12,8,b=n);n+=96;t=np.linspace(0,1,12).repeat(8)[:,None];C.append((s.sh*.55+s.be*.5)*(1-t)+t*s.sh*.35)
        for q in range(2):F+=tube_faces(12,5,b=n);n+=60;C.append(np.tile(s.sh*.5,(60,1)))
        for q in range(4):F+=[tuple(b+n for b in f) for f in s.lid_faces()];n+=13*16;C.append(np.tile(s.sh*.62+s.be*.12,(208,1)))
        F=[tuple(f) for f in F];s.add('chitin',F,s.ms,col=np.concatenate(C));F=[];n=0
        for q in range(2):F+=tube_faces(14,24,b=n);n+=14*24
        s.add('eyes',F,s.mw);F=[];n=0
        for q in range(2):F+=tube_faces(4,20,b=n);n+=80
        s.add('iris',F,s.mi);s.add('pupil',F,s.mp)
    def lid_faces(s):return [(i*16+j,i*16+j+1,(i+1)*16+j+1,(i+1)*16+j) for i in range(12) for j in range(15)]
    # ---- claw in its own space: x along, z up, hinge on top
    def claw_topo(s,F,C,n):
        b=n;F+=tube_faces(20,18,b=b);b+=360;F+=tube_faces(14,14,b=b);b+=196;s.cn=b-n+14*8*0
        t=np.linspace(0,1,20).repeat(18)[:,None];k=ss(.72,.86,t);C.append((s.sh*(1-.25*t)+s.be*.12)*(1-k)+k*A([.055,.032,.028]));t=np.linspace(0,1,14).repeat(14)[:,None];k=ss(.45,.68,t);C.append((s.sh*.9)*(1-k)+k*A([.055,.032,.028]))
    def claw(s,op,big):
        u=np.linspace(0,1,20);x=u*.98;zc=-.018*np.sin(u*math.pi)-.050*ss(.42,.60,u)+.075*ss(.70,1,u)**1.3
        h=np.interp(u,[0,.06,.2,.38,.50,.58,.72,.88,1],[.045,.07,.135,.150,.125,.062,.052,.034,.004]);w=np.interp(u,[0,.06,.2,.38,.52,.7,.88,1],[.045,.062,.095,.100,.075,.046,.030,.004])
        tooth=.012*np.abs(np.sin(u*46))*(u>.56)*(u<.93);a=tube(np.c_[x,0*x,zc],w,18,R2=h);a[:,2]+=(tooth.repeat(18))*(a[:,2]>zc.repeat(18))
        u=np.linspace(0,1,14);px=.44+.55*u;pz=.085+.055*np.sin(u*math.pi*.8)-.105*ss(.35,1,u);h=np.interp(u,[0,.15,.5,.85,1],[.045,.055,.045,.026,.003]);w=np.interp(u,[0,.15,.5,.85,1],[.045,.052,.040,.024,.003])
        d=tube(np.c_[px,0*px,pz],w,14,R2=h);d[:,2]-=(.011*np.abs(np.sin(u*30))*(u>.3)*(u<.93)).repeat(14)*(d[:,2]<pz.repeat(14));H=A([.46,0,.075]);d=(d-H)@rot('y',-(4+44*op)).T+H
        L=.46*(1.22 if big else .98);return np.r_[a,d]*L,L
    # ---- mouth shape applied to anything on the body
    def md(s,V,o,up):
        w=MW*(1+.10*o);x=V[:,0]/w;g=.46*o*np.sqrt(np.clip(1-x*x,0,1));m=ss(.02,.16,-V[:,1]);dz=np.abs(V[:,2]-ZM);V=V.copy()
        V[:,2]+=np.where(up,.40*g*np.exp(-dz/.17),-.60*g*np.exp(-dz/.20))*m;V[:,1]-=np.where(up,.02,.10)*g*np.exp(-dz/.15)*m;return V
    def pose(self,x,y,yaw=0,s=1.4,z=0,pitch=0,roll=0,crouch=0,dist=0,wdir=(1,0),l=None,r=None,mouth=0,gaze=(0,0),look=None,lid=.5,brow=0,chew=None,t=0,warp=None,eyes=1.,**k):
        S=s;s=self;W=rot('z',yaw);O=A([x,y,z],float);tow=lambda V:V@W.T*S+O;tol=lambda p:W.T@((np.asarray(p,float)-O)/S)
        B=rot('z',k.get('twist',0))@rot('y',roll)@rot('x',pitch);bob=-.20*crouch+.006*math.sin(t*2.1)+.012*abs(math.sin(dist/S*math.pi/.17))*(dist!=0);pv=A([0,0,.40]);bod=lambda V:(V-pv)@B.T+pv+A([0,0,bob]);o=float(mouth);D={}
        if chew is not None:o=max(o,.10+.09*math.sin(chew))
        s._w=(tow,bod,o);cx=.02*math.sin(chew*.5) if chew is not None else 0
        br=1+.006*math.sin(t*2.1);V=s.SP*A([br,br,1]);D['shell']=bod(s.md(V,o,s.up));f=np.zeros(1,bool);D['jacket']=bod(s.md(s.J0,o,np.zeros(len(s.J0),bool)));D['collar']=bod(s.md(s.C0,o,np.zeros(len(s.C0),bool)));D['zip']=bod(s.md(s.Z0,o,np.zeros(20*2,bool)))
        # inside of the mouth
        xs=s.xs*(1+.10*o);P=np.c_[xs,np.interp(xs,s.lx,s.ly),np.interp(xs,s.lx,s.lz)];U=s.md(P,o,np.ones(25,bool));Lw=s.md(P,o,np.zeros(25,bool));lp=np.r_[U,Lw[-2:0:-1]];c=lp.mean(0);R=[]
        for q,sc in((-.004,1.0),(.03,1.04),(.09,1.12),(.18,1.05),(.28,.8),(.34,.45),(.36,.1)):R.append((lp-c)*A([sc,1,sc])+c+A([0,q,0]))
        D['cavity']=bod(np.concatenate(R));T=[]
        for i in range(8):
            X=(i-3.5)*.046;j=np.interp(X,xs,np.arange(25));i0=int(j);p=U[i0]+(U[min(24,i0+1)]-U[i0])*(j-i0);w=.0205;h=.048-.003*abs(i-3.5)+.004*((i*7)%3);p=p+A([0,.022,.014]);sg=.004
            T+=[p+A(q) for q in((-w,-.006,0),(w,-.006,0),(w-sg,-.004,-h),(-w+sg,-.004,-h),(-w,.016,0),(w,.016,0),(w-sg,.012,-h),(-w+sg,.012,-h))]
        T=A(T);T[:,2]+=(1-ss(0,.10,o))*.03;D['teeth']=bod(T);u=np.linspace(0,1,9);q=Lw[12]+A([cx,.02,-.012]);D['tongue']=bod(tube(np.c_[0*u+q[0],q[1]+.02+.24*u,q[2]-.01+.025*np.sin(u*3)],.095*np.sin(np.clip(u*.9+.1,0,1)*math.pi)**.5+.002,12,R2=.022*np.sin(np.clip(u*.9+.1,0,1)*math.pi)**.5+.002))
        LM=[];CF=[];CH=[]
        # legs
        wd=nrm(A([*wdir,0.]));st=.17
        for n,(g,i) in enumerate(LEGS):
            hip=bod(A([[g*(.30+.035*math.sin(i*1.05)),-.17+.12*i,.40]]))[0];ft=A([g*(.53+.10*math.sin((i+.6)*.8)),-.30+.215*i,0.])
            if dist:
                p=(dist/S/(st*1.7)+(.5 if (i+(g<0))%2 else 0)+.07*i)%1;ft=ft+wd*st*((.5-(p-.4)/.6) if p>.4 else (-.5+p/.4));ft[2]+=.075*math.sin(p/.4*math.pi) if p<.4 else 0
            kn=(hip+ft)/2+A([g*.17,(i-1.5)*.05,.13+.06*crouch]);an=kn+(ft-kn)*.62;pa=bez([hip*A([.75,.75,1])+A([0,0,.02]),hip*.45+kn*.55+A([g*.05,0,.09]),kn+A([g*.05,0,.03]),an],22);u=np.linspace(0,1,22)
            rr=np.interp(u,[0,.25,.55,.7,1],[.098,.090,.076,.070,.056])*(1+.05*np.sin(u*34+n)*ss(.2,.6,u)+.05*np.sin(u*19+n*2));side=nrm(A([g,(i-1.5)*.35,.55]));LM.append(tube(pa,rr,20,up=side));q=LM[-1];m_=(q[:,2]>.25)&(q[:,0]*g<.35);q[m_,0]=g*.35   # and the hips
            dn=nrm(ft-kn);CF.append(tube(np.stack([an-dn*.012,an-dn*.004,an+dn*.012,an+dn*.024,an+dn*.030]),[.058,.061,.060,.056,.030],20,up=side));q=np.linspace(0,1,9);CH.append(tube(an+(ft-an)*q[:,None]*A([1,1,1])+A([g*.012,0,0])*np.sin(q*math.pi)[:,None],np.interp(q,[0,.3,.7,1],[.036,.042,.026,.003]),14,up=side))
        s._g={}
        CL=[]
        for g,key,c in((1,'l',l),(-1,'r',r)):
            c=dict(c or {});sh=bod(A([[g*.40,-.17,.50]]))[0];op=c.get('open',.12);cl,L=s.claw(op,key==s.big)
            if 'p' in c:p=tol(c['p']);d=nrm(W.T@nrm(c.get('d',(0,-1,0))))
            else:p=A(c.get('q',(g*.47,-.50,.40+.004*math.sin(t*1.7+g))),float);d=nrm(c.get('d',(-g*.45,-.75,.12)))
            wr=p-d*L*.72;v=wr-sh;n_=np.linalg.norm(v);L1=L2=max(.27,n_*.52);a=n_/2;hh=math.sqrt(max(1e-6,L1*L1-a*a));pole=A(c.get('pole',(g*1.,.25,-.55)),float);e=v/(n_+1e-9);pole=nrm(pole-e*(pole@e));el=sh+v/2+pole*hh
            pa=np.r_[bez([sh*A([.82,.8,1])+A([0,0,-.02]),(sh*.4+el*.6),el*.93+sh*.035+wr*.035],12)[:-1],bez([el*.93+sh*.035+wr*.035,el*.6+wr*.4,wr],11)];u=np.linspace(0,1,22);rr=np.interp(u,[0,.2,.5,.85,1],[.115,.105,.095,.080,.064])*(1+.05*np.sin(u*36+g)*np.exp(-((u-.5)/.22)**2)+.04*np.sin(u*17+g*2));side=nrm(A([g*.6,-.2,1.]));LM.append(tube(pa,rr,20,up=side));q=LM[-1];m_=(q[:,1]>-.36)&(q[:,0]*g<.37);q[m_,0]=g*.37   # keep the shoulder out of the mouth
            CF.append(tube(np.stack([wr-d*.012,wr-d*.004,wr+d*.014,wr+d*.028,wr+d*.034]),[.066,.071,.070,.062,.04],20,up=side))
            up=A([0,0,1.])-d*d[2]
            if np.linalg.norm(up)<.15:up=A([0,-1.,0])-d*(-d[1])
            up=nrm(up);sd=np.cross(up,d);Q=np.stack([d,sd,up],1)@rot('x',c.get('roll',g*18));CL.append(cl@Q.T+wr+d*.01);s._g[key]=tow((wr+d*L*.72)[None])[0]
        CH+=CL
        # eyes
        EY=[];IR=[];PU=[];ST=[];LD=[];lk=None if look is None else tol(look)
        for g in(1,-1):
            b0=s.md(A([[g*.135,-.335,ZC+.060]]),o,A([True]))[0];hE=.245*eyes;tp=b0+A([g*.030+.006*math.sin(t*1.3+g),-.045+.006*math.sin(t*1.9+g*2),hE]);b0,tp=bod(np.stack([b0-A([0,-.05,.03]),tp]));r_=.074;m_=(b0+tp)/2+B@A([g*-.012,-.02,0]);q=np.linspace(0,1,12);ST.append(tube(bez([b0,m_,tp-A([0,0,.03])],12),np.interp(q,[0,.15,.6,.85,1],[.046,.036,.031,.040,.046]),12,up=(0,1,0)))
            if lk is not None:d=nrm(lk-tp)
            else:d=B@rot('z',gaze[0])@rot('x',gaze[1])@A([0,-1.,0])
            d=nrm(d+A([g*.05,0,0]));u_=nrm(A([0,0,1.])-d*d[2]);s_d=np.cross(d,u_);an=np.linspace(.05,math.pi-.05,14);EY.append(tube(tp+d*(np.cos(an)*r_)[:,None],np.sin(an)*r_,24,up=u_))
            f=lambda R,off,sq=1:tube(np.stack([tp+d*(math.sqrt(max(0,r_**2-(R*v)**2))+off) for v in(1,.8,.45,.02)]),A([1,.8,.45,.02])*R,20,up=u_,R2=A([1,.8,.45,.02])*R*sq)
            IR.append(f(.036,.0012));PU.append(f(.0215,.0030,.62))
            # upper and lower lids: shells swinging round the eye's side axis
            F_=B@A([0,-1.,0]);F_=nrm(F_*.55+d*.45);up=nrm(A([0,0,1.])-F_*F_[2]);sx=np.cross(F_,up);tl=-g*brow*20;ct,st_=math.cos(math.radians(tl)),math.sin(math.radians(tl));up2,sx2=up*ct+sx*st_,sx*ct-up*st_
            for top in(1,-1):
                lo=(95-105*lid) if top>0 else -(66-40*max(0,lid-.5)*1.5);A_=np.radians(np.linspace(lo,175 if top>0 else -175,13));R_=r_*(1.10 if top>0 else 1.09)
                az=np.linspace(-math.pi*.53,math.pi*.53,16);p=[tp+R_*(sx2*math.sin(b_)+math.cos(b_)*(F_*math.cos(a_)+up2*math.sin(a_))) for a_ in A_ for b_ in az];LD.append(A(p))
        CH+=ST
        for g in(1,-1):
            for i in range(2):
                p=s.md(A([[g*(.035+.075*i),-.345+.012*i,ZM+.050]]),o,A([True]))[0];wg=(.02*math.sin(t*9+i*2+g)*min(1,o*4)+.005*math.sin(t*2.2+i))*1.0;ln=s.stache*(1 if i else .8);q=np.linspace(0,1,12)
                CH.append(bod(tube(bez([p+A([0,.03,0]),p+A([g*.05*ln,-.055,.012+wg]),p+A([g*.14*ln,-.055,-.015+wg]),p+A([g*(.20-.03*i)*ln,-.030,-.105*ln+wg*2])],12),np.interp(q,[0,.3,.45,.7,1],[.020,.024,.018,.017,.003])*(.5+.5*s.stache),8)))
        for g in(1,-1):
            p=A([g*.05,-.355,ZC+.06]);q=np.linspace(0,1,12);CH.append(bod(tube(bez([p,p+A([g*.03,-.10,.06]),p+A([g*.10,-.17,.12+.01*math.sin(t*3+g)]),p+A([g*.17,-.16,.17+.02*math.sin(t*2.3+g)])],12),.0065*(1-.8*q),5)))
        CH+=LD
        D.update(limbs=np.concatenate(LM),cuffs=np.concatenate(CF),chitin=np.concatenate(CH),eyes=np.concatenate(EY),iris=np.concatenate(IR),pupil=np.concatenate(PU));s.eye_w=[tow(e.mean(0)[None])[0] for e in EY]
        if s.first:s.make(D);s.first=False
        s.W={}
        for k_,V in D.items():
            V=tow(V);V=warp(V,k_) if warp else V;s.W[k_]=V;me=s.P[k_]['o'].data;me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.update()
    def make(s,D):
        for k,V in D.items():
            p=s.P[k];assert max(max(f) for f in p['F'])<len(V) and (p['col'] is None or len(p['col'])==len(V)),(k,len(V));me=bpy.data.meshes.new(s.name+'_'+k);me.from_pydata(V.tolist(),[],[tuple(int(i) for i in f) for f in p['F']]);me.shade_smooth()
            if k=='teeth':me.shade_flat()
            if p['uv'] is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(p['uv'],np.float32).ravel())
            a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',V.astype(np.float32).ravel())
            if p['col'] is not None:a=me.attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[p['col'],np.ones(len(V))].astype(np.float32).ravel())
            me.materials.append(p['m']);o=bpy.data.objects.new(me.name,me);bpy.context.scene.collection.objects.link(o);p['o']=o
    @property
    def objs(s):return [p['o'] for p in s.P.values()]
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on;o.hide_viewport=not on
    def mouth_world(s):
        tow,bod,o=s._w;return tow(bod(A([[0,-.33,ZM-.05*o]])))[0]
    def body_pt(s,p):
        """a point given in crab units on the resting body -> world, follows lean and mouth"""
        tow,bod,o=s._w;p=A([p],float);return tow(bod(s.md(p,o,p[:,2]>ZM)))[0]
    def mat(s):
        """4x4 (numpy) taking crab units on the body to world, for hats and the like"""
        tow,bod,o=s._w;q=tow(bod(A([[0,0,0],[1,0,0],[0,1,0],[0,0,1]],float)));M=np.eye(4);M[:3,3]=q[0];M[:3,:3]=(q[1:]-q[0]).T;return M
    def grip(s,k):return s._g[k]
