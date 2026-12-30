"""Dennis, the moth lawyer: a suit on the project's human rig, with a furry moth head that talks, chews and blinks, big amber eyes, feather antennae and wings."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import folk as FO, people as PE
from people import cloth, mat, link, skull
from folk import Folk
from character import to_blender
V=Vector; pi=math.pi; sst=FO.sst
R=np.array([.128,.122,.130]); TILT=math.radians(17); T0,T1=.30,1.15
# mouth shapes: half width, up, down, smile, muzzle push
M0=dict(A=.36,U=.012,D=.016,S=.05,P=0.,cl=0.,cr=0.,puff=0.)
SH={'aa':dict(U=.05,D=.40,A=.30),'ee':dict(U=.05,D=.13,A=.44,S=.09),'oo':dict(U=.09,D=.20,A=.16,P=.012),'mm':dict(U=.0,D=.0,A=.33),'ff':dict(U=.02,D=.05),'smile':dict(S=.17,A=.45),'sad':dict(S=-.10,A=.30),'gape':dict(U=.10,D=.50,A=.36),
    'chewL':dict(cl=1.,A=.30,D=.07,S=.02),'chewR':dict(cr=1.,A=.30,D=.0,S=.02),'puff':dict(puff=1.,A=.22,D=.0,S=.0)}
AX=np.array([0,-math.cos(TILT),-math.sin(TILT)]); EX=np.array([1.,0,0]); EY=np.cross(EX,AX)*-1; EY=EY if EY[2]>0 else -EY
def unit(q):
    """tangent-plane coordinates around the mouth -> direction"""
    a=np.linalg.norm(q,axis=-1,keepdims=True); s=np.where(a<1e-6,1,np.sin(a)/np.maximum(a,1e-6)); return AX*np.cos(a)+(EX*q[...,:1]+EY*q[...,1:])*s
def surf(th,ph,c,kw,depth=None):
    m=dict(M0); m.update(kw); k=1-sst(T0,T1,th); cp,sp=np.cos(ph),np.sin(ph)
    lip=np.stack([m['A']*cp,np.where(sp>0,m['U'],m['D'])*sp+m['S']*(cp*cp-.35)-.01],-1); circ=np.stack([th*cp,th*sp],-1); q=circ*(1-k[...,None])+lip*k[...,None]
    # past the lips the skin keeps its distance from them
    d=unit(q); r=1+.17*np.exp(-(np.linalg.norm(q,axis=-1)/.50)**2)+m['P']*8*np.exp(-(np.linalg.norm(q,axis=-1)/.35)**2)
    for sx,w in((1,m['cl']+m['puff']),(-1,m['cr']+m['puff'])): e=np.array([sx*.80,-.52,-.36]); e/=np.linalg.norm(e); r=r+.30*w*np.exp(-((1-d@e)/.13))
    rr=r
    if depth is not None: d=unit(q*(1-.25*depth[...,None])); rr=r*(1-.62*depth)
    return c+d*R*rr[...,None]
def dish(d):
    """how far fur thins around the eyes"""
    o=np.zeros(len(d))
    for sx in(-1,1): e=np.array([sx*.60,-.66,.42]); e/=np.linalg.norm(e); o=np.maximum(o,np.exp(-((1-d@e)/.075)**2))
    return o
def furmat(name='MothFur',dark=(.20,.105,.050),light=(.80,.66,.46)):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(.5,.4,.3),.85,Sheen_Weight=.25,Specular_IOR_Level=.15); t=m.node_tree; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='tone'; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(*dark,1); e[1].color=(*light,1); k=e.new(.5); k.color=(.46,.27,.13,1); t.links.new(a.outputs['Fac'],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def tone(d): # d: directions. pale muzzle and cheeks, brown crown
    return np.clip(.90-.75*sst(-.05,.75,d[:,2]+.35*d[:,1]+.25),0,1)
def setattr_(me,n,v): a=me.attributes.new(n,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(v,np.float32))
def meshob(h,name,P,F,m,bone,shapes=None,tn=None,smooth=True,sub=0):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(P,float).tolist(),[],F); me.materials.append(m)
    if smooth: me.shade_smooth()
    if tn is not None: setattr_(me,'tone',tn)
    ob=h.weld(name,me,bone)
    if shapes:
        ob.shape_key_add(name='Basis')
        for k,p in shapes.items(): s=ob.shape_key_add(name=k); s.value=0; s.data.foreach_set('co',np.asarray(p,np.float32).ravel())
    if sub: u=ob.modifiers.new('s','SUBSURF'); u.levels=0; u.render_levels=sub
    return ob
def blades(root,dirn,L,w,bend,rg):
    """flat tapering hairs; returns verts (n,5,3) offsets from the root and faces"""
    n=len(root); s=np.cross(dirn,rg.normal(size=(n,3))); s/=np.linalg.norm(s,axis=1,keepdims=True); w=np.broadcast_to(np.asarray(w,float).reshape(-1,1),(n,1)); L=np.asarray(L).reshape(-1,1)
    o=np.stack([-s*w,s*w,dirn*L*.55+bend*L*.25+s*w*.8,dirn*L*.55+bend*L*.25-s*w*.8,dirn*L+bend*L],1); b=np.arange(n)[:,None]*5; F=(b+np.array([[0,1,2,3]])).tolist()+(b+np.array([[3,2,4]])).tolist(); return o,F
def head(h,c,light):
    m=furmat(); nt,nf=34,56; th=np.concatenate([[T0],T0+(pi-.02-T0)*np.linspace(0,1,nt-1)[1:]**1.25]); th=np.append(th,pi-.004); ph=np.arange(nf)*2*pi/nf; TH,PH=np.meshgrid(th,ph,indexing='ij'); TH,PH=TH.ravel(),PH.ravel(); n=len(th); F=[(i*nf+j,i*nf+(j+1)%nf,(i+1)*nf+(j+1)%nf,(i+1)*nf+j) for i in range(n-1) for j in range(nf)]
    P=surf(TH,PH,c,{}); S={k:surf(TH,PH,c,v) for k,v in SH.items()}; d=(P-c)/R; d/=np.linalg.norm(d,axis=1,keepdims=True); meshob(h,'mhead',P,F,m,'Head',S,tone(d),sub=1)
    # mouth inside
    dp=np.linspace(0,1,7); DP,PH2=np.meshgrid(dp,ph,indexing='ij'); DP,PH2=DP.ravel(),PH2.ravel(); t=np.full(len(DP),T0); F2=[(i*nf+(j+1)%nf,i*nf+j,(i+1)*nf+j,(i+1)*nf+(j+1)%nf) for i in range(6) for j in range(nf)]+[tuple(6*nf+j for j in range(nf))]
    meshob(h,'mouthin',surf(t,PH2,c,{},DP),F2,mat('Maw',(.16,.018,.020),.45),'Head',{k:surf(t,PH2,c,v,DP) for k,v in SH.items()})
    # two buck teeth under the upper lip
    tm=mat('Buck',(.86,.82,.68),.25,Coat_Weight=.5); q=[]
    for k in [None,*SH]:
        kw=SH.get(k,{}); L=surf(np.array([T0]),np.array([pi/2]),c,kw)[0]; q.append(L)
    for sx in(-1,1):
        from people import prim
        o=prim('box',V((sx*.0098,q[0][1]+.004,q[0][2]-.012)),(.0175,.0055,.030),tm,(math.radians(-10),0,sx*math.radians(6)),.003); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); bpy.data.objects.remove(o); ob=h.weld(f'tooth{sx}',me,'Head'); v=np.array([x.co for x in me.vertices]); ob.shape_key_add(name='Basis')
        for k,p in zip(SH,q[1:]): s=ob.shape_key_add(name=k); s.value=0; s.data.foreach_set('co',(v+(p-q[0])).astype(np.float32).ravel())
    # fur
    rg=np.random.default_rng(3); n=9000 if light else 17000; u=rg.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1,keepdims=True); e=dish(u); u=u[rg.random(n)>e*1.4]; ca=np.clip(u@AX,-1,1); t=np.arccos(ca); pp=np.arctan2(u@EY,u@EX); k=t>T0+.015; t,pp,u=t[k],pp[k],u[k]
    P=surf(t,pp,c,{}); N=(P-c)/R**2; N/=np.linalg.norm(N,axis=1,keepdims=True); away=N-AX*(N@AX)[:,None]; away-=N*(away*N).sum(1)[:,None]*.0; f=t/pi; comb=np.where((t<1.2)[:,None],(N-AX)*.8,np.array([0,.55,.15])); dr=N*.75+comb*.55+rg.normal(size=N.shape)*.20; dr/=np.linalg.norm(dr,axis=1,keepdims=True); up=u[:,2]>.62
    L=np.where(t<.62,rg.uniform(.006,.012,len(t)),rg.uniform(.014,.027,len(t)))*np.where(up,1.5,1.); o,F=blades(P,dr,L,.00075,np.array([0,.0,-.35]),rg); tn=np.clip(tone(u)+rg.normal(size=len(u))*.13,0,1); meshob(h,'mfur',(P[:,None]+o).reshape(-1,3),F,m,'Head',{k:(surf(t,pp,c,v)[:,None]+o).reshape(-1,3) for k,v in SH.items()},np.repeat(tn,5),False)
ER=.050
def eye_mat():
    m=bpy.data.materials.get('MothEye')
    if m: return m
    m=mat('MothEye',(.8,.3,.03),.10,Coat_Weight=1.,Coat_Roughness=.02); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='tone'; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.004,.003,.003,1); e[1].position=1.; e[1].color=(.16,.045,.008,1)
    for x,c in((.40,(.004,.003,.003,1)),(.43,(.95,.42,.04,1)),(.62,(.72,.22,.015,1))): k=e.new(x); k.color=c
    L.new(a.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); c=N.new('ShaderNodeTexCoord'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=190; L.new(c.outputs['Object'],v.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.0012; b.invert=True; L.new(v.outputs['Distance'],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def eyes(h,c):
    h.ec={}
    for sx in(-1,1):
        d=np.array([sx*.60,-.66,.42]); d/=np.linalg.norm(d); o=c+d*R*.86; h.ec[sx]=V(o); f=V((sx*.30,-1,.05)).normalized(); X=V((0,0,1)).cross(-f).normalized(); X=X if X.x>0 else -X; Z=(-f).cross(X); Z=Z if Z.z>0 else -Z; B=np.array([X,-f,Z]).T  # columns: right, back, up
        nu,nv=40,28; Pl=[];A=[]
        for i in range(nv+1):
            a=pi*i/nv
            for j in range(nu): b=2*pi*j/nu; Pl.append((math.sin(a)*math.cos(b),-math.cos(a),math.sin(a)*math.sin(b))); A.append(min(1,a/1.45))
        Pl=np.array(Pl)*ER; F=[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(nv) for j in range(nu)]; tf=lambda P:P@B.T+o; S={}
        for n,(ax,g) in {'eyes_left':('z',1),'eyes_right':('z',-1),'eyes_down':('x',1),'eyes_up':('x',-1)}.items(): S[n]=tf(Pl@np.array(Matrix.Rotation(math.radians(24)*g,3,ax.upper())).T)
        meshob(h,f'meye{sx}',tf(Pl),F,eye_mat(),'Head',S,A)
        def lid(edge,back,rr,tilt=0.):
            nu,nv=22,12; q=[]
            for i in range(nv+1):
                for j in range(nu+1):
                    la=(j/nu-.5)*pi*.98; e=edge+tilt*math.sin(la)*sx; lo=math.radians(back+(e-back)*i/nv); x=math.sin(la); y=math.cos(la); q.append((x,-y*math.cos(lo),y*math.sin(lo)))
            return tf(np.array(q)*ER*rr)
        F=[(i*23+j,i*23+j+1,(i+1)*23+j+1,(i+1)*23+j) for i in range(12) for j in range(22)]; lm=mat('Lid',(.36,.20,.095),.8,Sheen_Weight=.3)
        for n,open_,back,g in(('U',56,175,1),('L',-50,-175,-1)):
            K={'lidA':lid(24 if g>0 else -34,back,1.05),'lidB':lid(-10,back,1.05),'shock':lid(open_+22*g,back,1.05),'frown':lid(open_-(24 if g>0 else -6),back,1.05,-26 if g>0 else 0),'worry':lid(open_-(10 if g>0 else -4),back,1.05,24 if g>0 else 0)}
            ob=meshob(h,f'mlid{n}{sx}',lid(open_,back,1.05),F,lm,'Head',K); q=ob.modifiers.new('t','SOLIDIFY'); q.thickness=.004; q.offset=1
def antennae(h,c):
    m=mat('Antenna',(.30,.16,.07),.7,Sheen_Weight=.3); P=[];F=[];A=[];B=[]
    def add(p,q,w0,w1,n,L):
        k=len(P); d=(q-p).normalized(); s=d.cross(n).normalized()
        for x in(p-s*w0,p+s*w0,q+s*w1,q-s*w1): P.append(x); 
        F.append((k,k+1,k+2,k+3))
    out={}
    for key,(lift,dr) in {'Basis':(1.,0.),'perk':(1.55,-.03),'droop':(-.1,.05)}.items():
        P.clear(); F.clear()
        for sx in(-1,1):
            root=V(c+np.array([sx*.045,-.055,.112])); pts=[]
            for i in range(31):
                u=i/30; pts.append(root+V((sx*(.02+.17*u**1.15),-.075*u+dr*u,.205*lift*(u-.46*u*u)*1.25)))
            for i in range(30):
                a,b=pts[i],pts[i+1]; w=.0035*(1-.6*i/30); add(a,b,w,w,V((0,-1,0)),0); add(a,b,w,w,V((0,0,1)),0)
                if i>2:
                    t=(b-a).normalized(); s=t.cross(V((0,-1,0))).normalized(); l=.050*math.sin(pi*min(1,(i-1)/30))**.7
                    for g in(-1,1):
                        for f in(0,.5): p=a.lerp(b,f); q=p+(s*g+t*.55).normalized()*l+V((0,-.012,0)); add(p,q,.0016,.0005,V((0,-1,0)),0)
        out[key]=np.array([tuple(p) for p in P])
    meshob(h,'antennae',out['Basis'],list(F),m,'Head',{k:v for k,v in out.items() if k!='Basis'},smooth=False)
def ruff(h,light):
    b=h.rig.data.bones; nk=b['Neck'].head_local; rg=np.random.default_rng(5); n=5000 if light else 9000; a=rg.uniform(0,2*pi,n); q=rg.uniform(-.6,1.5,n); r1,r2=np.array([.088,.080]),.040; cen=np.stack([np.cos(a)*r1[0],np.sin(a)*r1[1]+nk.y+.005,np.full(n,nk.z+.018)-.020*(-np.sin(a))],1); o=np.stack([np.cos(a)*np.cos(q),np.sin(a)*np.cos(q),np.sin(q)],1); P=cen+o*r2*.8; d=o*.8+np.array([0,0,-.35])+rg.normal(size=(n,3))*.25; d/=np.linalg.norm(d,axis=1,keepdims=True); bl,F=blades(P,d,rg.uniform(.035,.070,n),.0011,np.array([0,0,-.5]),rg); meshob(h,'mruff',(P[:,None]+bl).reshape(-1,3),F,furmat(),'Spine2',tn=np.repeat(np.clip(.93+rg.normal(size=n)*.10,0,1),5),smooth=False)
    nu,nv=40,10; T=[];F=[]
    for i in range(nu):
        for j in range(nv): x,y=2*pi*i/nu,2*pi*j/nv; T.append((math.cos(x)*(r1[0]+r2*.8*math.cos(y)),math.sin(x)*(r1[1]+r2*.8*math.cos(y))+nk.y+.005,nk.z+.018+.020*math.sin(x)+r2*.8*math.sin(y)))
    F=[(i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv) for i in range(nu) for j in range(nv)]; meshob(h,'mruffb',T,F,furmat(),'Spine2',tn=[.85]*len(T))
# ---------------- wings
def outline(a): # a: radians from straight out, up positive
    d=np.degrees(a); fore=.98*np.exp(-np.abs((d-17)/40)**2.6); hind=.70*np.exp(-np.abs((d+48)/34)**3.); return np.maximum(.10,(fore**7+hind**7)**(1/7))
def wing_color(x,z,r,rmax,a):
    f=r/rmax; d=np.degrees(a); base=np.array([.50,.32,.16]); C=np.tile(base,(len(x),1)); wob=.018*np.sin(a*23)+.012*np.sin(a*51+1)
    def lay(m,c): C[:]=C*(1-m[:,None])+np.array(c)*m[:,None]
    lay(np.clip(1-f/.35,0,1)*.8,(.72,.55,.34)); band=lambda q,w:np.exp(-((f-q+wob)/w)**2)
    lay(band(.44,.022),(.10,.045,.02)); lay(band(.50,.030)*.9,(.80,.62,.40)); lay(band(.78,.020),(.09,.04,.02)); lay(band(.835,.028)*.9,(.80,.60,.38)); lay(sst(.92,.97,f+wob*.5),(.13,.06,.028))
    for ang,q,s in((19,.63,.075),(-47,.62,.062)):
        t=math.radians(ang); rr=q*outline(np.array([t]))[0]; e=np.hypot(x-rr*math.cos(t),z-rr*math.sin(t))/s; lay(sst(1.05,.98,e),(.07,.03,.015)); lay(sst(.86,.80,e),(.88,.62,.18)); lay(sst(.60,.54,e),(.05,.12,.20)); lay(sst(.34,.28,e),(.01,.01,.012)); k=np.hypot(x-rr*math.cos(t)+s*.22,z-rr*math.sin(t)-s*.22)/s; lay(sst(.16,.12,k),(.9,.9,.85))
    v=np.abs(((d+100)/9.)%1-.5); lay(sst(.06,.02,v)*.35*(f>.12),(.12,.06,.03)); return np.clip(C*(1+.10*np.sin(x*240)*np.sin(z*190))[:,None],0,1)
def wing_mesh(sx):
    na,nr=150,56; A=np.radians(np.linspace(62,-100,na)); U=np.linspace(.03,1,nr); a,u=np.meshgrid(A,U,indexing='ij'); a,u=a.ravel(),u.ravel(); rm=outline(a)*(1+.012*np.sin(a*46)); r=u*rm; x,z=r*np.cos(a),r*np.sin(a); y=.06*np.sin(u*2.6)*(x)+.010*np.cos(a*40)*u; P=np.stack([x*sx,y,z],1); F=[(i*nr+j,i*nr+j+1,(i+1)*nr+j+1,(i+1)*nr+j) for i in range(na-1) for j in range(nr-1)]; F=F if sx>0 else [f[::-1] for f in F]
    me=bpy.data.meshes.new('wing'); me.from_pydata(P.tolist(),[],F); me.shade_smooth(); c=me.color_attributes.new('col','FLOAT_COLOR','POINT'); c.data.foreach_set('color',np.concatenate([wing_color(x,z,r,rm,a),np.ones((len(x),1))],1).astype(np.float32).ravel()); m=bpy.data.materials.get('Wing')
    if not m: m=mat('Wing',(1,1,1),.75,Sheen_Weight=.35,Specular_IOR_Level=.2); t=m.node_tree; n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name='col'; t.links.new(n.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color'])
    me.materials.append(m); return me
class Wings:
    """fold: 0 spread .. 1 hanging down his back; flap: angle in degrees, forward positive"""
    def __init__(s,h):
        b=h.rig.data.bones['Spine2'].head_local; s.h=h; s.o={sx:link(bpy.data.objects.new(f'wing{sx}',wing_mesh(sx))) for sx in(-1,1)}; s.root={sx:V((sx*.055,h.backy+.012,b.z+.13)) for sx in(-1,1)}
    def at(s,a,t,fold=1.,flap=0.):
        G,P=a.solve(t); W=a.world(t); j=a.head['Spine2']; B=W@Matrix.Translation(P['Spine2'])@G['Spine2'].to_4x4()@Matrix.Translation(-j); o={}
        for sx in s.o: o[sx]=B@Matrix.Translation(s.root[sx])@Matrix.Rotation(math.radians(sx*(16+22*fold-flap)),4,'Z')@Matrix.Rotation(math.radians(sx*(58*fold-6*(1-fold))),4,'Y')@Matrix.Rotation(math.radians(8*fold),4,'X')
        return o
SUIT=['outfit_toigo_suit_with_jacket_and_bowtie']
def dennis(light=False,suit=None):
    def hide(s):
        w=s.W[:,[s.bones.index(x) for x in('Head',)]].sum(1); nk=s.rig.data.bones['Neck']; return (w>.02)|(to_blender(s.P)[:,2]>nk.head_local.z+.02)&(np.abs(to_blender(s.P)[:,0])<.2)
    h=Folk(dict(shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-averagemuscle-averageweight':.6,'macrodetails/universal-male-young-minmuscle-minweight':.4},expressions={},skin='skin_young_african_male.jpg' if 0 else 'skin_middleage_caucasian_male.jpg',hide=hide,dress=[(suit or SUIT[0],None,None),('shoes_shoes01',cloth((.05,.03,.02),rough=.35),None)]))
    h.sk=sk=skull(h); c=np.array([0,sk['y']-.012,sk['top']-.112]); h.hc=V(c); P=to_blender(h.P)[:13380]; z=h.rig.data.bones['Spine2'].head_local.z; g=h.parts[suit or SUIT[0]]; v=np.empty(len(g.data.vertices)*3); g.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); q=v[(np.abs(v[:,2]-z-.1)<.05)&(np.abs(v[:,0])<.1)]; h.backy=float(q[:,1].max())
    # hands: dark brown and downy
    t=h.parts['body'].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(.42,.27,.17,1); t.links.new(s,x.inputs[6]); t.links.new(x.outputs[2],p.inputs['Base Color']); p.inputs['Sheen Weight'].default_value=.5
    # he gets rounder with every exhibit
    zw=h.rig.data.bones['Spine'].head_local.z+.02
    for n,ob in list(h.parts.items()):
        if n!=(suit or SUIT[0]): continue
        v=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); arm=np.array([sum(k.weight for k in q.groups if 'Arm' in ob.vertex_groups[k.group].name or 'Hand' in ob.vertex_groups[k.group].name) for q in ob.data.vertices]); cy=np.median(v[np.abs(v[:,2]-zw)<.05][:,1]); k=np.exp(-((v[:,2]-zw-.02)/.20)**2)*(1-np.clip(arm*1.6,0,1)); d=v-[0,cy,0]; d[:,2]=0; l=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),.02); f=np.where(d[:,1:2]<0,.17,.05)
        ob.shape_key_add(name='Basis'); s=ob.shape_key_add(name='belly'); s.value=0; s.data.foreach_set('co',(v+d/l*k[:,None]*(f*2.1*np.abs(d[:,1:2])/l+.15*np.abs(d[:,:1])/l)*np.clip(l/.10,0,1)).astype(np.float32).ravel())
    head(h,c,light); eyes(h,c); antennae(h,c); ruff(h,light); L=surf(np.array([T0]),np.array([-pi/2]),c,{})[0]; h.sk_mouth=V((0,float(L[1]),float(L[2]))); h.eye=h.ec[1]; h.wings=Wings(h); return h
