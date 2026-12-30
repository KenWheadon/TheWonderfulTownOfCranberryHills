"""Juggernaut: a very large chinchilla on two legs, with a small handbag. Her fur is so dense that spaghetti only happens to the top of it.
h=juggernaut(spots=[...]) -> a Folk (rig faces -Y, feet at h.ground, about 2.15 m to the ears). The fur is one mesh of soft tufts that moves with the rig; h.patches[i] is the fur round spot i, h.noodles[i] the spaghetti that takes its place.
A spot is (turn, height): degrees round the body from the front, metres above the floor. Shape keys on the head: aa ee oo mm ff gape chew (mouth), frown shock smile (ears), lids() for the eyelids, gaze_x gaze_z.  bag(): the handbag.  donut(bites)"""
import bpy, math, os, pickle, random, numpy as np
from mathutils import Vector, Matrix
import folk as FO, crowd as CR, character as C, people as Q
from people import link, mat, prim, attr
from character import to_blender
from folk import sst, b2mh
from cyclops import keyed
from eel import smin, ell, cone
V=Vector; pi=math.pi; K=1.20; HS=1.20; HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=HERE+'/../t/jugg_%s.pkl'
MZ=.098; HG=np.array([0,-.015,.120]); EYE=(.108,-.112,.212); ER=.046       # mouth line, jaw hinge, eyes; head space: origin at the neck, -Y forward
SHAPE={**FO.fem('caucasian',.3,'averageweight'),**{f'hands/{q}-hand-scale-incr':1. for q in 'lr'},**{f'feet/{q}-foot-scale-incr':1. for q in 'lr'}}
def sculpt(s):
    H=to_blender(s.P).astype(float)*K; ax=np.abs(H[:,0]); z=H[:,2]; H[:,0]+=np.sign(H[:,0])*(.135*np.maximum(sst(.07,.19,ax)*sst(.02,.12,z),sst(.28,.36,ax))+.045*sst(.02,.09,ax)*sst(.06,-.06,z)); s.ground=float(H[:13380,2].min()); return b2mh(H)
def cached(name,make):
    f=CACHE%name
    if not os.path.exists(f): os.makedirs(os.path.dirname(f),exist_ok=True); d=make(); pickle.dump(d,open(f+str(os.getpid()),'wb')); os.replace(f+str(os.getpid()),f)
    return pickle.load(open(f,'rb'))
def cubes(fn,lo,hi,h):
    from skimage.measure import marching_cubes
    x,y,z=[np.arange(a,b,h) for a,b in zip(lo,hi)]; X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]; v,f,_,_=marching_cubes(fn(X,Y,Z),0,spacing=(h,)*3); return v+np.array([x[0],y[0],z[0]]),f
def normals(v,F):
    t=v[F]; k=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n=np.zeros_like(v); [np.add.at(n,F[:,i],k) for i in range(3)]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; return n
# ------------------------------------------------------------------ the head
def headform(X,Y,Z):
    d=ell(X,Y,Z,(0,.015,.182),(.166,.166,.140)); d=smin(d,cone(X,Y,Z,(0,.02,-.06),(0,.02,.12),.130,.120),.06)
    mz=ell(X,Y,Z,(0,-.135,.128),(.082,.092,.056)); d=smin(d,mz,.05)                               # muzzle
    d=smin(d,ell(X,Y,Z,(0,-.120,.170),(.055,.100,.045)),.03)                                        # bridge of the nose
    for s in(-1,1): d=smin(d,ell(X,Y,Z,(s*.104,-.055,.108),(.084,.088,.074)),.035); d=smin(d,ell(X,Y,Z,(s*.030,-.200,.118),(.036,.036,.028)),.016)      # cheeks, and the two pads whiskers grow on
    lo=ell(X,Y,Z,(0,-.105,.068),(.052,.095,.032)); d=smin(d,lo,.016)
    line=MZ+.010*np.clip((np.abs(X)-.012)/.05,0,1); half=.0020+.0022*np.clip((-Y-.10)/.08,0,1); w=np.maximum(np.maximum(np.abs(Z-line)-half,Y+.105),np.abs(X)-.062); inn=ell(X,Y,Z,(0,-.140,MZ+.001),(.036,.070,.013)); d=np.maximum(np.maximum(d,-w),-inn)
    d=np.maximum(d,-np.maximum(np.maximum(np.abs(X)-.0016,np.abs(Z-MZ-.012)-.014),Y+.205)); return d      # the split lip
def jawweight(v): line=MZ+.010*np.clip((np.abs(v[:,0])-.012)/.05,0,1); return np.where(v[:,2]<line,1.,0)*np.clip((-v[:,1]-.045)/.05,0,1)*np.clip((v[:,2]+.0)/.045,0,1)*np.clip((.072-np.abs(v[:,0]))/.024,0,1)
def jaw(P,w,deg): a=np.radians(deg)*w; y,z=P[:,1]-HG[1],P[:,2]-HG[2]; o=P.copy(); o[:,1]=HG[1]+y*np.cos(a)-z*np.sin(a); o[:,2]=HG[2]+y*np.sin(a)+z*np.cos(a); return o
JAW=dict(aa=17,ee=8,oo=12,mm=-1.5,ff=0.,gape=26,chew=9)
def facial(P,w,front):
    """the same mouth shapes for skin and for fur. front: how much a point belongs to the lips"""
    o={}
    for k,d in JAW.items():
        q=jaw(P,w,d)
        if k in('ee','smile'): q[:,0]*=1+.14*front
        if k=='oo': q[:,0]*=1-.20*front; q[:,1]-=.012*front
        if k=='chew': q[:,0]+=.010*w
        o[k]=q
    q=P.copy(); c=np.exp(-((np.abs(P[:,0])-.060)/.030)**2-((P[:,2]-MZ)/.03)**2)*(P[:,1]<-.06); q[:,2]+=.016*c; q[:,0]+=np.sign(P[:,0])*.008*c; o['smile']=q
    q=P.copy(); c=np.exp(-((np.abs(P[:,0])-.100)/.050)**2-((P[:,2]-.105)/.05)**2); q[:,0]+=np.sign(P[:,0])*.028*c; q[:,1]-=.012*c; o['cheeks']=q; return o
def earform(sx,n=34,k=12):
    """round, thin, far too large"""
    P=[]; o=V((sx*.106,.045,.258)); up=V((sx*.52,.10,.84)).normalized(); side=V((sx*.62,-.74,-.25)); side=(side-up*side.dot(up)).normalized(); nr=side.cross(up).normalized(); nr=nr if nr.y<0 else -nr
    for i in range(k+1):
        u=i/k
        for j in range(n): a=2*pi*j/n; x,y=math.cos(a)*u*.142,.112+math.sin(a)*u*.140; x*=1-.42*max(0,-math.sin(a))*u; P.append(o+side*x+up*y+nr*(.034*u*u-.012+.006*math.sin(a*3+1)*u*u))
    return np.array(P),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)],np.array(o)
def turned(P,o,ax,deg): R=np.array(Matrix.Rotation(math.radians(deg),3,ax)); return (P-o)@R.T+o
# ------------------------------------------------------------------ the body under the fur
def torsoform(X,Y,Z):
    d=ell(X,Y,Z,(0,-.035,.035),(.395,.375,.400)); d=smin(d,ell(X,Y,Z,(0,-.005,.40),(.285,.255,.300)),.22); return smin(d,ell(X,Y,Z,(0,.005,.600),(.205,.185,.130)),.08)
def limb(a,b,c,r): return lambda X,Y,Z:smin(cone(X,Y,Z,a,b,r[0],r[1]),cone(X,Y,Z,b,c,r[1],r[2]),.03)
# ------------------------------------------------------------------ eyelids, in degrees round the eye
LID=dict(lidU=dict(rest=-19,blink=52,frown=12,shock=-48,smile=-6),lidL=dict(rest=-152,blink=-132,frown=-146,shock=-160,smile=-136)); LIDS=dict(lidU=range(-68,61,8),lidL=range(-168,-119,8))
def lids(val,bl):
    """how much of which eyelid shape: val, the face (frown, shock, smile); bl, how far into a blink (0 to 1)"""
    o={'tilt':val.get('frown',0)*(1-bl)}
    for n,L in LID.items():
        a=L['rest']+sum(val.get(k,0)*(L[k]-L['rest']) for k in('frown','shock','smile')); a+=(L['blink']-a)*bl; A=list(LIDS[n]); a=min(max(a,A[0]),A[-1]); i=min(int((a-A[0])//8),len(A)-2); u=(a-A[i])/8; o[f'{n}{A[i]}']=1-u; o[f'{n}{A[i+1]}']=u
    return o
# ------------------------------------------------------------------ fur
def roots(v,F,n,rg,dens=None):
    T=v[F]; a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); a=a*(dens(T.mean(1)) if dens else 1); k=rg.choice(len(T),n,p=a/a.sum()); u,w=rg.random((2,n)); s=u+w>1; u[s],w[s]=1-u[s],1-w[s]; b=np.stack([1-u-w,u,w],1); return (T[k]*b[:,:,None]).sum(1),F[k],b
RING=np.array([0,.45,.82])
def tufts(p,n,flow,L,w,rg):
    """soft three-sided blades. p, n, flow (N,3); L, w (N,) -> verts (N*10,3), faces, how far along (N*10)"""
    N=len(p); d=n*.78+flow*.55+rg.normal(0,.16,(N,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); e=d+flow*.70+np.array([0,0,-.18]); e/=np.linalg.norm(e,axis=1,keepdims=True); r=rg.normal(size=(N,3)); a=np.cross(d,r); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(d,a); P=[];U=[]
    c=lambda u:p+(d*(u-.5*u*u)+e*(.5*u*u))[...]*L[:,None]*1.08 if np.isscalar(u) else None
    for u,k in zip(RING,(1.,.86,.46)):
        for j in range(3): q=2*pi*j/3; P.append(c(u)+(a*math.cos(q)+b*math.sin(q))*(w*k)[:,None]); U.append(np.full(N,u))
    P.append(c(1.)); U.append(np.ones(N)); P=np.stack(P,1).reshape(-1,3); U=np.stack(U,1).ravel(); i=np.arange(N)[:,None]*10
    f4=np.concatenate([i+np.array([[r*3+j,r*3+(j+1)%3,r*3+3+(j+1)%3,r*3+3+j]]) for r in(0,1) for j in range(3)]); f3=np.concatenate([i+np.array([[6+j,6+(j+1)%3,9]]) for j in range(3)]); return P,f4,f3,U
def furmesh(h,name,p,n,flow,L,w,W,white,rg,bone=None,shapes=None,dark=None):
    """W: (N, bones) weights per tuft, or bone: the whole of it on one bone"""
    P,f4,f3,U=tufts(p,n,flow,L,w,rg); me=bpy.data.meshes.new(name); nf=len(f4)+len(f3); lo=np.concatenate([f4.ravel(),f3.ravel()]); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.loops.add(len(lo)); me.loops.foreach_set('vertex_index',lo.astype(np.int32)); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.concatenate([np.arange(len(f4))*4,len(f4)*4+np.arange(len(f3))*3]).astype(np.int32)); me.update(calc_edges=True); me.shade_smooth()
    rep=lambda x:np.repeat(np.asarray(x,np.float32),10); r=rg.random(len(p))
    for k,x in(('fu',U),('fr',rep(r)),('white',rep(white)),('dark',rep(dark if dark is not None else np.zeros(len(p))))): a=me.attributes.new(k,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(x,np.float32))
    me.materials.append(furmat()); s=n*.75+flow*.25+rg.normal(0,.20,n.shape); s/=np.linalg.norm(s,axis=1,keepdims=True); me.normals_split_custom_set_from_vertices(np.repeat(s,10,0).tolist())
    o=link(bpy.data.objects.new(name,me)); o.parent=h.rig
    if bone: g=o.vertex_groups.new(name=bone); g.add(range(len(P)),1,'REPLACE')
    else:
        W=np.round(W/W.sum(1,keepdims=True),2)
        for j,b in enumerate(h.bones):
            x=W[:,j]
            if x.max()<.01: continue
            g=o.vertex_groups.new(name=b)
            for q in np.unique(x[x>0]): i=np.nonzero(x==q)[0]; g.add((i[:,None]*10+np.arange(10)).ravel().tolist(),float(q),'REPLACE')
    if shapes:
        o.shape_key_add(name='Basis'); 
        for k,x in shapes(P,np.repeat(np.arange(len(p)),10)).items(): q=o.shape_key_add(name=k); q.value=0; q.slider_min=-2; q.slider_max=3; q.data.foreach_set('co',np.asarray(x,np.float32).ravel())
    m=o.modifiers.new('Rig','ARMATURE'); m.object=h.rig; h.parts[name]=o; return o
def furmat():
    m=bpy.data.materials.get('Chinchilla')
    if m: return m
    m=mat('Chinchilla',(.4,.4,.45),.62,Sheen_Weight=.35,Specular_IOR_Level=.25); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; at=lambda n:attr(t,n).outputs['Fac']
    def ramp(c):
        r=N.new('ShaderNodeValToRGB'); L.new(at('fu'),r.inputs[0]); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*c[0],1); e[1].position=1.; e[1].color=(*c[2],1); e.new(.52).color=(*c[1],1); return r.outputs[0]
    def mix(f,a,b,ty='MIX'): x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=ty; (L.new(f,x.inputs[0]) if not isinstance(f,(int,float)) else setattr(x.inputs[0],'default_value',f)); L.new(a,x.inputs[6]); L.new(b,x.inputs[7]) if not isinstance(b,tuple) else setattr(x.inputs[7],'default_value',(*b,1)); return x.outputs[2]
    g=mix(at('white'),ramp(((.030,.032,.045),(.150,.160,.205),(.430,.450,.520))),ramp(((.20,.19,.20),(.62,.60,.58),(.93,.90,.86)))); g=mix(at('dark'),g,(.030,.030,.040)); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.72; r.inputs[4].default_value=1.22; L.new(at('fr'),r.inputs[0]); cx=N.new('ShaderNodeCombineColor'); [L.new(r.outputs[0],cx.inputs[i]) for i in range(3)]; L.new(mix(1.,g,cx.outputs[0],'MULTIPLY'),p.inputs['Base Color']); return m
def noodle_mesh(h,name,c,nr,W,rg,n=95,R=.105,out=.10):
    """a patch of spaghetti that grows where fur was"""
    import spag; from shrimp import tubes
    t1=np.cross(nr,[0,0,1.]); t1/=np.linalg.norm(t1); t2=np.cross(nr,t1); t2=t2 if t2[2]<0 else -t2; P=[]; k=30
    for i in range(n):
        a,q=rg.uniform(0,2*pi),R*math.sqrt(rg.random()); o=c+t1*q*math.cos(a)+t2*q*math.sin(a)-nr*.02; ln=rg.uniform(.20,.46); th=rg.uniform(0,6.28); r=rg.uniform(.018,.045); s=rg.choice([-1,1]); u=np.linspace(0,1,k); lift=out*(1-(q/R)**2*.45)*rg.uniform(.75,1.15)
        x=r*np.cos(th+s*u*ln/r)-r*math.cos(th); y=r*np.sin(th+s*u*ln/r)-r*math.sin(th); P.append(o+nr*(lift*sst(0,.22,u))[:,None]+t1*x[:,None]+t2*(y+u**1.6*ln*.38)[:,None]+nr*(.012*np.sin(u*17+th))[:,None])
    p,F=tubes(P,np.full((n,k),.0052),6); o=h.skinned(name,p,F.tolist(),np.repeat(W[None],len(p),0),spag.pasta(),0,0); a=o.data.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(rg.uniform(-.3,.55,n),k*6).astype(np.float32)); return o
# ------------------------------------------------------------------ all of her
def juggernaut(spots=(),R=.115,light=1.):
    h=FO.Folk(dict(shape=SHAPE,expressions=CR.EX,base={},expression_set='caucasian',skin='skin_young_caucasian_female.jpg',dress=[],sculpt=sculpt,hide=lambda s:hidden(s))); b=h.rig.data.bones; g=h.ground; I=h.bones.index; nb=len(h.bones); rg=np.random.default_rng(7); H=lambda n:np.array(b[n].head_local); O=H('Neck')+np.array([0,-.005,.045]); h.eo=V(O.tolist()); lay=lambda P:P*HS+O
    paws(h)
    # ---- torso: weights by height
    v,F=cached('torso',lambda:cubes(torsoform,(-.62,-.60,-.50),(.62,.55,.85),.016)); n=normals(v,F); ZK=[b[q].head_local.z for q in('Hips','Spine','Spine1','Spine2','Neck')]
    def tw(z,x):
        W=np.zeros((len(z),nb)); k=[ZK[0]+.02,ZK[1]+.09,ZK[2]+.07,ZK[3]+.08,ZK[4]+.06]; nm=['Hips','Spine','Spine1','Spine2','Head']
        for i,q in enumerate(nm):
            u=np.ones_like(z)
            if i>0: u=u*np.clip((z-k[i-1])/(k[i]-k[i-1]),0,1)
            if i<4: u=u*np.clip((k[i+1]-z)/(k[i+1]-k[i]),0,1)
            W[:,I(q)]=u
        d=np.clip((ZK[0]-.02-z)/.35,0,1)*.45; W[:,I('Hips')]*=1-d; lf=np.clip(.5+x/.24,0,1); W[:,I('LeftUpLeg')]=d*lf; W[:,I('RightUpLeg')]=d*(1-lf); return W
    under=mat('Undercoat',(.045,.047,.062),.9); h.skinned('hull',v-n*.012,F.tolist(),tw(v[:,2],v[:,0]),under,0,0)
    belly=lambda p,n:sst(.20,.75,-n[:,1])*sst(.36,.22,np.abs(p[:,0]))*sst(.84,.70,p[:,2])
    N_=int(56000*light); p,fi,bc=roots(v,F,N_,rg); nn=(n[fi]*bc[:,:,None]).sum(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True); fl=np.tile([0,.05,-1.],(N_,1)); fl-=nn*(fl*nn).sum(1,keepdims=True); L=.088*rg.uniform(.72,1.2,N_); wd=.0050*rg.uniform(.8,1.25,N_); wh=belly(p,nn); Wt=tw(p[:,2],p[:,0]); near=np.full(N_,-1); h.spot=[]; h.patches=[]; h.noodles=[]
    for i,(az,zz) in enumerate(spots):
        a=math.radians(az); d=np.array([math.sin(a),-math.cos(a)]); m=np.abs(v[:,2]-(g+zz))<.02; q=v[m]; q=q[np.argmax(q[:,:2]@d)] if False else q[np.argmax((q[:,:2]/np.linalg.norm(q[:,:2],axis=1,keepdims=True))@d)]; j=int(np.argmin(np.linalg.norm(v-q,axis=1))); near[(np.linalg.norm(p-q,axis=1)<R*rg.uniform(.82,1.12,N_))&(near<0)]=i; h.spot.append((V(q.tolist()),V(n[j].tolist()))); ws=tw(q[None,2],q[None,0])[0]; h.noodles.append(noodle_mesh(h,f'noodle{i}',q,n[j],ws/ws.sum(),rg)); 
    for i in range(-1,len(spots)):
        m=near==i; o=furmesh(h,f'fur{i}' if i>=0 else 'fur',p[m],nn[m],fl[m],L[m],wd[m],Wt[m],wh[m],rg)
        if i>=0: h.patches.append(o)
    # ---- arms and legs
    for S,sx in(('Left',1),('Right',-1)):
        for nm,(A,B,E),r,N2,ln in(('arm',(S+'Arm',S+'ForeArm',S+'Hand'),(.100,.082,.050),11000,.060),('leg',(S+'UpLeg',S+'Leg',S+'Foot'),(.175,.125,.066),9500,.062)):
            a,c,e=H(A),H(B),H(E); e=e+(e-c)/np.linalg.norm(e-c)*(.0 if nm=='arm' else -.01); a0=a if nm=='leg' else a-(c-a)*.30; lo=np.minimum(np.minimum(a0,c),e)-.24; hi=np.maximum(np.maximum(a0,c),e)+.24; v,F=cached(f'{nm}{S}',lambda:cubes(limb(a0,c,e,r),lo,hi,.011)); n=normals(v,F)
            def lw(P):
                u=(P-c)@((e-a0)/np.linalg.norm(e-a0)); w=np.clip(.5+u/.12,0,1); W=np.zeros((len(P),nb)); W[:,I(A)]=1-w; W[:,I(B)]=w; return W
            h.skinned(f'hull{nm}{S}',v-n*.008,F.tolist(),lw(v),under,0,0); N2=int(N2*light); p,fi,bc=roots(v,F,N2,rg); nn=(n[fi]*bc[:,:,None]).sum(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True); d1=(c-a0)/np.linalg.norm(c-a0); d2=(e-c)/np.linalg.norm(e-c); w=lw(p)[:,I(B)][:,None]; fl=d1*(1-w)+d2*w; fl=fl-nn*(fl*nn).sum(1,keepdims=True); en=np.clip(((e-p)@d2)/.10,0,1); L=ln*(.45+.55*en)*rg.uniform(.75,1.2,N2); furmesh(h,f'fur{nm}{S}',p,nn,fl,L,.0046*rg.uniform(.8,1.2,N2),lw(p),np.zeros(N2),rg)
    head(h,lay,rg,light); tail(h,rg,light); h.sk_mouth=h.eo+V((0,-.225,MZ))*HS; h.eye=h.eo+V((0,EYE[1],EYE[2]))*HS; h.TALL=K; return h
def hidden(s):
    """only hands and feet are bare"""
    W=s.W; I=s.bones.index; hand=sum(W[:,i] for i,x in enumerate(s.bones) if 'Hand' in x); foot=sum(W[:,i] for i,x in enumerate(s.bones) if 'Foot' in x or 'Toe' in x); return (hand<.4)&(foot<.4)
def paws(h):
    m=h.parts['body'].data.materials[0]; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(s,bw.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.08; e[0].color=(.17,.085,.085,1); e[1].position=.60; e[1].color=(.56,.33,.32,1); L.new(r.outputs[0],p.inputs['Base Color'])
def skinmat():
    m=bpy.data.materials.get('JFace')
    if m: return m
    m=mat('JFace',(.2,.2,.24),.6,Subsurface_Weight=.12,Subsurface_Scale=.006); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=attr(t,'pinks'); i=attr(t,'inside'); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(a.outputs['Fac'],x.inputs[0]); x.inputs[6].default_value=(.060,.062,.080,1); x.inputs[7].default_value=(.52,.27,.27,1); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(i.outputs['Fac'],y.inputs[0]); L.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.16,.018,.022,1); L.new(y.outputs[2],p.inputs['Base Color']); return m
def put(o,k,x): a=o.data.attributes.new(k,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(x,np.float32))
def head(h,lay,rg,light):
    v,F=cached('head',lambda:cubes(headform,(-.24,-.28,-.12),(.24,.24,.36),.0042)); n=normals(v,F); w=jawweight(v); front=np.clip((-v[:,1]-.12)/.08,0,1)*np.exp(-((v[:,2]-MZ)/.05)**2); sk=skinmat()
    line=MZ+.010*np.clip((np.abs(v[:,0])-.012)/.05,0,1); ins=((np.abs(v[:,0])<.052)&(np.abs(v[:,2]-line)<.016)&(v[:,1]<-.07)&((n[:,2]*np.sign(line-v[:,2]))>.3)).astype(float); sh={k:lay(q) for k,q in facial(v-n*.004,w,front).items()}
    o=keyed(h,'head',lay(v-n*.004),F.tolist(),sh,sk); lip=np.exp(-((v[:,2]-line)/.007)**2)*(v[:,1]<-.10); put(o,'inside',ins); put(o,'pinks',np.clip(lip*.8,0,1))
    # ---- fur on it: long behind, short on the muzzle, none on eyes, nose and lips
    eyes=np.array(EYE); de=lambda p:np.linalg.norm(p*[1,1,1]-[0,0,0]-np.stack([np.sign(p[:,0]+1e-9)*eyes[0],np.full(len(p),eyes[1]),np.full(len(p),eyes[2])],1),axis=1); N_=int(26000*light); p,fi,bc=roots(v,F,N_,rg,lambda c:(ins[F].max(1)<.5)*(1+2.2*np.clip((-c[:,1]-.05)/.10,0,1))*(c[:,2]>-.05)*(np.where((np.hypot(c[:,0]/1.2,c[:,2]-.140)<.017)&(c[:,1]<-.20),0,1))*(de(c)>ER*.98)); nn=(n[fi]*bc[:,:,None]).sum(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    back=np.clip((p[:,1]+.235)/.26,0,1); dl=np.abs(p[:,2]-MZ-.010*np.clip((np.abs(p[:,0])-.012)/.05,0,1)); L=(.0095+.052*back**1.25)*np.clip(.45+dl/.03,0,1)*np.clip(.35+(de(p)-ER)/.035,0,1)*rg.uniform(.75,1.2,N_); ck=np.exp(-((np.abs(p[:,0])-.13)/.05)**2-((p[:,2]-.09)/.05)**2); L*=1+.55*ck; wd=(.0021+.0030*back)*rg.uniform(.8,1.2,N_); fl=p-np.array([0,-.24,.135]); fl/=np.linalg.norm(fl,axis=1,keepdims=True); fl=fl+np.array([0,.25,-.18]); fl-=nn*(fl*nn).sum(1,keepdims=True); fl/=np.linalg.norm(fl,axis=1,keepdims=True)+1e-9
    chin=sst(.105,.080,p[:,2])*sst(.12,-.02,p[:,1]); ring=np.exp(-((de(p)-ER-.012)/.012)**2)*.75; wh=np.clip(np.maximum(chin,ring*.8),0,1); jw=jawweight(p); fr=np.clip((-p[:,1]-.12)/.08,0,1)*np.exp(-((p[:,2]-MZ)/.05)**2)
    def shapes(P,i): return {k:lay(q) for k,q in facial((P-np.array(h.eo))/HS,jw[i],fr[i]).items()}
    furmesh(h,'furhead',lay(p),nn,fl,L*HS,wd*HS*.92,None,wh,rg,'Head',shapes)
    # ---- ears
    for s in(-1,1):
        P,FE,o0=earform(s); up=V((s*.52,.10,.84)).normalized(); X=V((1,0,0)); e=keyed(h,f'ear{s}',lay(P),FE,dict(shock=lay(turned(P,o0,X,14)),frown=lay(turned(turned(P,o0,X,-34),o0,V((0,1,0)),s*22)),smile=lay(turned(P,o0,V((0,1,0)),s*9)),flick=lay(turned(P,o0,up,s*34))),sk); u=np.linalg.norm(P-(o0+np.array(up)*.112),axis=1)/.138; put(e,'pinks',np.clip(1.15-u*.55,0,1)); put(e,'inside',np.zeros(len(P))); t=e.modifiers.new('t','SOLIDIFY'); t.thickness=.007; t.offset=0; e.modifiers.move(len(e.modifiers)-1,0)
        # short fur along the rim and on the back
        F3=np.array([(a,b,c) for a,b,c,d in FE]+[(a,c,d) for a,b,c,d in FE]); nE=normals(P,F3); nb_=nE if nE[:,1].mean()>0 else -nE; q,fi,bc=roots(P,F3,int(1900*light),rg); nq=(nb_[fi]*bc[:,:,None]).sum(1); nq/=np.linalg.norm(nq,axis=1,keepdims=True); fo=q-(o0+np.array(up)*.03); fo/=np.linalg.norm(fo,axis=1,keepdims=True); ed=np.clip(np.linalg.norm(q-(o0+np.array(up)*.112),axis=1)/.138,0,1)
        def es(Pp,i,s=s,o0=o0,up=up): Z=(Pp-np.array(h.eo))/HS; return dict(shock=lay(turned(Z,o0,X,14)),frown=lay(turned(turned(Z,o0,X,-34),o0,V((0,1,0)),s*22)),smile=lay(turned(Z,o0,V((0,1,0)),s*9)),flick=lay(turned(Z,o0,up,s*34)))
        furmesh(h,f'furear{s}',lay(q+nq*.003),nq,fo,(.010+.012*ed)*rg.uniform(.7,1.2,len(q)),np.full(len(q),.0026),None,np.zeros(len(q)),rg,'Head',es)
    # ---- eyes: dark brown, with enough white to see where they go
    em=mat('JEye',(.02,.01,.008),.06,Coat_Weight=1.,Coat_Roughness=.02); t=em.node_tree; N,Lk=t.nodes,t.links; r=N.new('ShaderNodeValToRGB'); Lk.new(attr(t,'ang').outputs['Fac'],r.inputs[0]); E=r.color_ramp; E.interpolation='LINEAR'; e=E.elements; e[0].position=.0; e[0].color=(.004,.003,.003,1); e[1].position=1.; e[1].color=(.78,.72,.66,1)
    for q,c in((.255,(.004,.003,.003)),(.285,(.115,.045,.014)),(.440,(.060,.020,.007)),(.475,(.012,.005,.003)),(.505,(.74,.68,.62))): e.new(q).color=(*c,1)
    Lk.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    def ball(r,half=0,n=36,k=22): e_=.5 if half else 1; return np.array([(math.sin(pi*i/k*e_)*math.cos(2*pi*j/n),math.sin(pi*i/k*e_)*math.sin(2*pi*j/n),math.cos(pi*i/k*e_)) for i in range(k+1) for j in range(n)])*r,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]
    for s in(-1,1):
        c=np.array([s*EYE[0],EYE[1],EYE[2]]); d=V((s*.50,-.86,.04)).normalized(); fw=V((s*.26,-.96,.0)).normalized(); P,FE=ball(ER); g0=lambda x,z:P@np.array((Matrix.Rotation(math.radians(x),3,'Z')@Matrix.Rotation(math.radians(z),3,'X')@fw).to_track_quat('Z','Y').to_matrix()).T+c; o=keyed(h,f'eye{s}',lay(g0(0,0)),FE,dict(gaze_x=lay(g0(30,0)),gaze_n=lay(g0(-30,0)),gaze_z=lay(g0(0,-24)),gaze_d=lay(g0(0,20))),em); put(o,'ang',np.arccos(np.clip(P[:,2]/ER,-1,1))/pi*1.35)
        o2=mat('JLid',(.17,.175,.21),.8)
        for nm in LID:
            rest=LID[nm]['rest']; tab={f'{nm}{a}':a for a in LIDS[nm]}      # one shape for every few degrees, so that a lid slides over the eye and never through it
            P,FE=ball(ER*1.075,1); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side)
            B0=Matrix((side,up.cross(side),up)).transposed(); R0=lambda deg,tilt=0:np.array(Matrix.Rotation(math.radians(tilt*s),3,d)@Matrix.Rotation(math.radians(deg),3,side)@B0)
            def tr(deg,tilt=0): return P@R0(deg,tilt).T+c
            keyed(h,f'{nm}{s}',lay(tr(rest)),FE,{**{k:lay(tr(x)) for k,x in tab.items()},**({'tilt':lay(tr(rest,-10))} if nm=='lidU' else {})},o2)
            # the lid is as furry as the rest of her: the tufts turn with it
            FT=np.array([(a,b_,c_) for a,b_,c_,d_ in FE]+[(a,c_,d_) for a,b_,c_,d_ in FE]); FT=FT[(FT[:,0]!=FT[:,1])&(FT[:,1]!=FT[:,2])]; q,fi,bc=roots(P,FT,3400,rg); nq=q/np.linalg.norm(q,axis=1,keepdims=True); fo=np.stack([nq[:,0],nq[:,1],np.zeros(len(q))-.35],1); fo-=nq*(fo*nq).sum(1,keepdims=True); fo/=np.linalg.norm(fo,axis=1,keepdims=True)+1e-9; Rr=R0(rest)
            furmesh(h,f'fur{nm}{s}',lay(q@Rr.T+c),nq@Rr.T,fo@Rr.T,.0085*rg.uniform(.7,1.2,len(q)),np.full(len(q),.0030),None,np.full(len(q),.55 if nm=='lidL' else .30),rg,'Head',lambda Pp,i,Rr=Rr,R0=R0,tab=tab,c=c,nm=nm,rest=rest:{k:lay((((Pp-np.array(h.eo))/HS-c)@Rr)@R0(x,w).T+c) for k,x,w in [(k,x,0) for k,x in tab.items()]+([('tilt',rest,-10)] if nm=='lidU' else [])})
    # ---- nose, two orange teeth, whiskers
    import oldcast as KK; from setpieces import curves
    nm=mat('JNose',(.40,.17,.18),.30,Coat_Weight=.5,Subsurface_Weight=.2,Subsurface_Scale=.004); O=h.eo; q=KK.sphere(tuple(O+V((0,-.232,.141))*HS),.0165*HS,nm,'nose',scale=(1.25,.75,.82)); h.weld('nose',q,'Head')
    for s in(-1,1): q=KK.sphere(tuple(O+V((s*.0095,-.2425,.139))*HS),.0045*HS,mat('JNostril',(.05,.012,.014),.5),'nostril',scale=(.8,.6,1.2)); h.weld(f'nostril{s}',q,'Head')
    iv=mat('JTooth',(.86,.42,.07),.25,Coat_Weight=.6); L=[prim('box',O+V((s*.0088,-.212,MZ-.004))*HS,(.0190,.0085,.040),iv,(.10,0,s*.02),.003) for s in(-1,1)]; h.rigid('Head',L,'incisors'); r=random.Random(5); W=[]
    for s in(-1,1):
        for i in range(12): a=O+V((s*(.034+.006*(i%3)),-.222+.012*(i//3),.128-.009*(i%3)))*HS; d=V((s,-.10+.16*(i//3),.30-.22*(i%3)+r.uniform(-.06,.06))).normalized(); ln=r.uniform(.19,.32); W.append(([tuple(a+d*ln*u+V((0,.02*u*u,-.075*u*u))) for u in np.linspace(0,1,9)],False))
    h.weld('whiskers',curves(W,.0009,mat('JWhisker',(.70,.70,.72),.4),'whiskers',1),'Head')
def tail(h,rg,light):
    """a bottle brush"""
    g=h.ground; H=h.rig.data.bones['Hips'].head_local; pts=np.array([(0,.32,H.z-.16),(0,.48,H.z-.20),(0,.62,H.z-.08),(0,.70,H.z+.10),(0,.70,H.z+.30)]); from shrimp import spline
    P=spline(pts,60); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); n=int(4200*light); i=rg.integers(0,60,n); a=rg.uniform(0,2*pi,n); x=np.tile([1.,0,0],(n,1)); y=np.cross(T[i],x); nr=x*np.cos(a)[:,None]+y*np.sin(a)[:,None]; u=i/59; W=np.zeros((n,len(h.bones))); W[:,h.bones.index('Hips')]=1; furmesh(h,'furtail',P[i]+nr*.02,nr,T[i],(.085+.05*np.sin(u*pi))*rg.uniform(.7,1.2,n),.0065*rg.uniform(.8,1.2,n),W,np.zeros(n),rg,dark=.75*sst(.35,.8,u)*rg.random(n))
# ------------------------------------------------------------------ what she carries
def bag():
    """a very small, very good handbag. Origin at the top of the handle"""
    from base import lathe, tube, empty, box
    m=mat('BagL',(.36,.020,.060),.28,Coat_Weight=.6); br=mat('BagG',(.90,.62,.22),.2,1.); e=empty('bag'); L=[prim('box',V((0,0,-.215)),(.190,.075,.125),m,bevel=.022),prim('box',V((0,0,-.150)),(.200,.082,.030),m,bevel=.012),prim('box',V((0,0,-.133)),(.196,.030,.012),br,bevel=.004),prim('sph',V((-.011,0,-.120)),(.020,.020,.020),br,bevel=0),prim('sph',V((.011,0,-.120)),(.020,.020,.020),br,bevel=0),tube([(-.070,0,-.135),(-.066,0,-.060),(-.040,0,-.012),(0,0,0),(.040,0,-.012),(.066,0,-.060),(.070,0,-.135)],.0075,m,10)]
    for o in L: o.parent=e
    return e
def donut(bites=0,big=1.35):
    """pink, with sprinkles. bites: how many are gone, always from the same side. Flat, hole along Z"""
    from base import empty; do=mat('Dough',(.52,.26,.08),.7); ic=mat('IceP',(.86,.30,.46),.3,Coat_Weight=.5); e=empty('donut'); r0,r1=.040*big,.020*big; n,k=56,16; L=[]
    for m_,a0,rr in((do,0,r1),(ic,1,r1*1.07)):
        P=[];F=[]
        for i in range(n+1):
            t=-pi/2+2*pi*i/n
            for j in range(k):
                a=2*pi*j/k; z=math.sin(a)*rr*.9; w=.10*math.sin(t*7+1)*rr; 
                if a0: z=max(z,.18*rr+w)
                P.append(((r0+rr*math.cos(a))*math.cos(t),(r0+rr*math.cos(a))*math.sin(t),z))
        cut=[]
        for q in range(bites): a=-pi/2+(-.36,.36,-1.05,1.05)[q]; cut.append((math.cos(a)*r0*1.35,math.sin(a)*r0*1.35))
        for i in range(n):
            t=-pi/2+2*pi*(i+.5)/n; c=(r0*math.cos(t),r0*math.sin(t))
            if any(math.hypot(c[0]-x,c[1]-y)<r0*.62 for x,y in cut): continue
            F+=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for j in range(k)]
        me=bpy.data.meshes.new('dn'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m_); o=link(bpy.data.objects.new('dn',me)); o.parent=e; L.append(o)
    r=random.Random(3); cs=((.95,.85,.2),(.2,.6,.9),(.95,.95,.95),(.3,.8,.35))
    for q in range(26):
        t=r.uniform(0,2*pi); a=r.uniform(.6,2.5); 
        if bites and abs((t+pi/2+pi)%(2*pi)-pi)<.55+.35*bites: continue
        o=prim('box',V(((r0+r1*1.1*math.cos(a))*math.cos(t),(r0+r1*1.1*math.cos(a))*math.sin(t),r1*.97*math.sin(a))),(.0075*big,.0022*big,.0022*big),mat('Spr%d'%(q%4),cs[q%4],.4),(0,0,r.uniform(0,3)),0); o.parent=e
    return e
