"""Runtime unicorn: poses it (gallop, stop, stand, nod), grows mane and tail, and bakes to shape keys so motion blur works."""
import bpy, numpy as np, math, os
HERE=os.path.dirname(os.path.abspath(__file__))
D=np.load(os.path.join(HERE,'unicorn.npz')); B=[str(b) for b in D['B']]; P=D['P']; H=D['H']; T=D['T']; nB=len(B)
SIZE=.97; STRIDE=5.2; PERIOD=.50
def rx(a): a=math.radians(a); c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a): a=math.radians(a); c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def orth(R): U,_,Vt=np.linalg.svd(R); return U@np.diag([1,1,np.linalg.det(U@Vt)])@Vt
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def gallop(ph):
    """global rotations and trunk position at stride phase ph (0..1)"""
    x=(ph%1)*15; i=int(x)%15; u=x-int(x); j=(i+1)%15
    return np.array([orth(D['R'][i][b]*(1-u)+D['R'][j][b]*u) for b in range(nB)]), D['root'][i]*(1-u)+D['root'][j]*u
def aim(b,ang):
    """global rotation (about x) that turns bone b's rest direction to `ang` degrees from straight down, + = forward"""
    i=B.index(b); v=T[i]-H[i] if b[-1]=='3' or b in('trunk','neck','head') else H[[k for k in range(nB) if P[k]==i][0]]-H[i]
    return rx(math.degrees(math.atan2(-v[1],-v[2]))-ang)   # rest angle measured the same way
STAND={'hindL':(2,-26,3,30),'hindR':(9,-22,-6,24),'foreL':(-5,5,2,28),'foreR':(-1,2,-3,24)}
def stand(neck=14,head=6,yaw=0,lift=0,shift=0.):
    R=[None]*nB; R[0]=rx(0); R[1]=rz(yaw*.6)@rx(-neck); R[2]=rz(yaw)@rx(-neck-head)
    for leg,a in STAND.items():
        for k in range(4):
            x=a[k]
            if leg=='foreL' and lift: x=[a[0]+48*lift,a[1]-30*lift,a[2]-55*lift,a[3]-40*lift][k]
            R[B.index(f'{leg}{k}')]=aim(f'{leg}{k}',x)
    return np.array(R),None
def joints(R,root):
    J=np.zeros((nB,3)); J[0]=root
    for b in range(1,nB): J[b]=J[P[b]]+R[P[b]]@(H[b]-H[P[b]])
    return J
def low(R,J):
    return min((J[b]+R[b]@(D['v'][HOOF[b]]-H[b]).T.reshape(3,-1) if False else ((D['v'][HOOF[b]]-H[b])@R[b].T+J[b]))[:,2].min() for b in HOOF)
HOOF={b:np.nonzero(D['W'][:,b]>.9)[0] for b in range(nB) if B[b][-1]=='3'}
def blend(A,Bp,w):
    """blend two poses joint by joint"""
    (Ra,ra),(Rb,rb)=A,Bp; L=np.zeros_like(Ra)
    for b in range(nB):
        la=Ra[b] if P[b]<0 else Ra[P[b]].T@Ra[b]; lb=Rb[b] if P[b]<0 else Rb[P[b]].T@Rb[b]
        l=orth(la*(1-w)+lb*w); L[b]=l if P[b]<0 else L[P[b]]@l
    return L,ra*(1-w)+rb*w
def grounded(p):
    R,_=p; root=H[0].copy(); J=joints(R,root); root[2]-=low(R,J); return R,root
def skin(P0,W,p):
    R,root=p; J=joints(R,root); out=np.zeros_like(P0)
    for b in range(nB):
        w=W[:,b]; k=w>1e-4
        out[k]+=w[k,None]*((P0[k]-H[b])@R[b].T+J[b])
    return out
def _relax():
    from scipy.sparse import csr_matrix
    v,f=D['v'],D['f']; e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); G=csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(v),)*2); G=((G+G.T)>0).astype(float)
    y,z=v[:,1],v[:,2]; m=np.clip((y+.60)/.12,0,1)*np.clip((.62-y)/.2,0,1)*np.clip((z-.62)/.1,0,1)*np.clip((1.22-z)/.1,0,1)
    return csr_matrix(G.multiply(1/np.asarray(G.sum(1)))),m[:,None]
RELAX=_relax()
def body(p):
    x=skin(D['v'],D['W'],p); G,m=RELAX
    for _ in range(40): x=x+m*.8*(G@x-x)
    return x
def frame_of(p,b): R,root=p; return R[b],joints(R,root)[b]
SC,ANG=D['bust']; RXb=rx(math.degrees(ANG))
def bust(q): return (np.asarray(q,float)-D['bbase'])*SC@RXb.T+D['bat']   # bust sculpt space -> rest pose

# ---------------- hair: strands rooted on the body, simulated as damped chains, drawn as thin tubes
class Hair:
    def __init__(s,roots,W,lengths,dirs,bones,seg=9,seed=1,rad=.0011,stiff=.35,curl=.012,soft=26,lock=26):
        s.root,s.W,s.L,s.dir,s.seg,s.rad,s.stiff=roots,W,lengths,dirs,seg,rad,stiff; s.b=bones; s.soft=soft; s.rng=np.random.default_rng(seed)
        n=len(roots); s.n=n; s.x=None; s.phase=s.rng.uniform(0,6.28,n); s.curl=curl*s.rng.uniform(.3,1.3,n); s.kmul=s.rng.uniform(.8,1.2,n)
        from scipy.spatial import cKDTree
        lead=s.rng.choice(n,max(4,n//lock),replace=False); s.lead=lead[cKDTree(roots[lead]).query(roots+s.rng.normal(0,.004,roots.shape))[1]]; s.tight=s.rng.uniform(.45,.93,n); s.phase=s.phase[s.lead]+s.rng.normal(0,.35,n)
        s.dir=s.dir[s.lead]*.7+s.dir*.3; s.dir/=np.linalg.norm(s.dir,axis=1,keepdims=True); s.L=s.L[s.lead]*s.rng.uniform(.82,1.03,n)
    def rest(s,p,root):
        R=p[0]; d=np.stack([R[b]@v for b,v in zip(s.b,s.dir)]); return d
    def step(s,p,vel,dt,push=None):
        """each segment's direction chases a mix of root direction, gravity, airflow and bounce, lagging more towards the tip"""
        r=skin(s.root,s.W,p); d=s.rest(p,r); k=np.arange(s.seg); s.t=getattr(s,'t',0)+dt
        vz=np.zeros(3) if s.x is None else np.clip((r.mean(0)-s.r0)/dt,-3,3); s.r0=r.mean(0)
        a=np.zeros((s.n,s.seg,3)); a[...,2]=-9.8-2.6*vz[2]*(k/s.seg); a[...,1]=1.5*vel*s.kmul[:,None]
        ph=s.phase[:,None]-k*.7; amp=(.5+.55*vel)*(k/s.seg); a[...,0]=np.sin(s.t*8+ph)*amp*.8; a[...,2]+=np.sin(s.t*11+ph*1.3)*amp
        a+=d[:,None]*(s.soft*np.exp(-k/1.4))[None,:,None]; a/=np.linalg.norm(a,axis=2,keepdims=True)
        if s.x is None: s.d=a
        g=1-np.exp(-dt/(.02+.16*k/s.seg)); s.d=s.d+(a-s.d)*g[None,:,None]; s.d/=np.linalg.norm(s.d,axis=2,keepdims=True)
        sl=(s.L/s.seg)[:,None]; x=[r]
        for j in range(s.seg):
            q=x[-1]+s.d[:,j]*sl
            if push is not None and j>0: q=push(q)
            x.append(q)
        s.x=np.stack(x,1); return s.x
    def tubes(s,x):
        # wave plus three-sided tube
        k=np.arange(s.seg+1)/s.seg; x=x+(x[s.lead]-x)*(s.tight[:,None]*np.clip(k*1.6,0,1)[None])[...,None]; t=np.gradient(x,axis=1); t/=np.linalg.norm(t,axis=2,keepdims=True)+1e-9
        a=np.cross(t,np.array([.3,.2,.93])); a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-9; b=np.cross(t,a)
        w=np.sin(k[None]*9+s.phase[:,None])*s.curl[:,None]*k[None]; w2=np.cos(k[None]*7+s.phase[:,None]*2)*s.curl[:,None]*k[None]
        c=x+a*w[...,None]+b*w2[...,None]; r=s.rad*(1-.75*k**2)[None,:,None]
        return np.stack([c+r*(a*math.cos(q)+b*math.sin(q)) for q in(0,2.094,4.189)],2).reshape(-1,3)
    def faces(s):
        S=s.seg+1; i=np.arange(s.n)[:,None,None]*S*3; k=np.arange(s.seg)[None,:,None]*3; q=np.arange(3)[None,None]
        a=i+k+q; b=i+k+(q+1)%3; return np.stack([a,b,b+3,a+3],-1).reshape(-1,4)
def nearW(p):
    from scipy.spatial import cKDTree
    return D['W'][cKDTree(D['v']).query(p)[1]]
def make_hair(rng=np.random.default_rng(3),dens=1.0):
    from scipy.spatial import cKDTree
    inb=(D['v']-D['bat'])@RXb/SC+D['bbase']; ih=B.index('head'); inn=B.index('neck')
    # mane: crest line in bust space, from between the ears to the withers
    crest=np.array([[-9.4,38.3],[-6.5,38.6],[-3,38.2],[0,37.6],[3,36],[5.6,33],[7.2,29.5],[8.2,26],[8.6,22.5],[9,19.5]])*.01
    s=np.linspace(0,1,len(crest)); N=int(4200*dens); u=rng.uniform(0,1,N)
    y=np.interp(u,s,crest[:,0]); z=np.interp(u,s,crest[:,1]); x=rng.normal(0,.0055,N)
    # pull the crest slightly inside so the roots are buried
    c=np.array([-.03,.27]); dd=np.stack([y,z],1)-c; dd*=.955; y,z=(c+dd).T
    r=bust(np.stack([x,y,z],1)); side=np.where(rng.uniform(0,1,N)<.8,-1,1)
    dr=np.stack([side*rng.uniform(.5,1.1,N),rng.uniform(.25,.7,N),rng.uniform(.15,.8,N)],1); dr/=np.linalg.norm(dr,axis=1,keepdims=True)
    mane=Hair(r,nearW(r),rng.uniform(.34,.62,N)*(.75+.35*np.sin(u*3.1)),dr,np.where(u<.18,ih,inn),seg=9,seed=1,rad=.0016,stiff=.30,curl=.018,lock=45)
    Nf=int(650*dens); xf=rng.normal(0,.007,Nf); rf=bust(np.stack([xf,rng.uniform(-.112,-.092,Nf),np.full(Nf,.378)],1))
    df=np.stack([np.sign(xf)*rng.uniform(.1,.9,Nf),-rng.uniform(.6,1,Nf),rng.uniform(0,.4,Nf)],1); df/=np.linalg.norm(df,axis=1,keepdims=True)
    fore=Hair(rf,nearW(rf),rng.uniform(.07,.14,Nf),df,np.full(Nf,ih),seg=7,seed=2,rad=.0013,stiff=.4)
    Nt=int(3600*dens); q=rng.uniform(0,6.28,Nt); m=np.sqrt(rng.uniform(0,1,Nt))*.032
    rt=np.stack([m*np.cos(q),.865+m*np.sin(q)*.5+0,1.255+m*np.sin(q)*.9],1); dt=np.stack([m*np.cos(q)*6,np.full(Nt,.9),.55+m*np.sin(q)*4],1); dt/=np.linalg.norm(dt,axis=1,keepdims=True)
    Wt=np.zeros((Nt,nB)); Wt[:,0]=1
    tail=Hair(rt,Wt,rng.uniform(.75,1.12,Nt),dt,np.zeros(Nt,int),seg=13,seed=3,rad=.0018,stiff=.34,curl=.03,lock=60)
    return dict(mane=mane,forelock=fore,tail=tail)

def horn_mesh():
    a=bust([0,-.1265,.3695]); d=RXb@np.array([0,-.60,.80]); L=.46; n=170; m=28; e1=np.array([1,0,0]); e2=np.cross(d,e1); v=[];f=[]
    for i in range(n+1):
        t=i/n; r=.0235*(1-t)**.92+.0009
        for j in range(m):
            q=j/m*2*math.pi; rr=r*(1-.17*abs(math.sin((q-t*2*math.pi*5.5)))**6*1.0)
            v.append(a+d*(t*L-.03)+rr*(e1*math.cos(q)+e2*math.sin(q)))
    for i in range(n):
        for j in range(m): f.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
    return np.array(v),f
def eye_mesh(sx):
    c=bust([.0305 if sx>0 else -.0326,-.1378,.3490]); r=.0285; v=[];f=[];n,m=16,24
    for i in range(n+1):
        for j in range(m):
            a,b=math.pi*i/n,2*math.pi*j/m; v.append(c+r*np.array([math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)]))
    for i in range(n):
        for j in range(m): f.append([i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m])
    return np.array(v),f
MOUTH=[0,-.2175,.2865]

# ---------------- materials
def mat(name,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): p.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,p
def coat():
    m,t,p=mat('Coat',Roughness=.52,Sheen_Weight=.35,Sheen_Roughness=.4,Subsurface_Weight=.12,Subsurface_Scale=.01)
    N,L=t.nodes,t.links; a=N.new('ShaderNodeVertexColor'); a.layer_name='tint'; L.new(a.outputs[0],p.inputs['Base Color'])
    c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(420,60,150); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=3
    at=N.new('ShaderNodeAttribute'); at.attribute_name='restpos'
    L.new(at.outputs['Vector'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.0022
    L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def hairmat(name):
    m,t,p=mat(name,Roughness=.36,Sheen_Weight=.3,Subsurface_Weight=.0); N,L=t.nodes,t.links; a=N.new('ShaderNodeVertexColor'); a.layer_name='tint'; L.new(a.outputs[0],p.inputs['Base Color']); return m
PASTEL=np.array([[.90,.20,.42],[.72,.32,.80],[.28,.36,.88],[.18,.66,.74],[.92,.70,.86],[.95,.55,.30]])
def tint_body():
    v=D['v']; q=D['inb']; bst=np.clip((q[:,2]-.2)/.03,0,1)*(v[:,1]<-.3); c=np.tile([.74,.725,.71],(len(v),1))
    def to(w,col): 
        nonlocal c; c=c*(1-w[:,None])+np.array(col)*w[:,None]
    muzzle=np.clip((.050-np.linalg.norm(q-np.array([0,-.217,.297]),axis=1))/.035,0,1)*bst; to(muzzle*.8,[.50,.33,.32])
    nos=np.clip((.0085-np.minimum(np.linalg.norm(q-np.array([.0155,-.2115,.3065]),axis=1),np.linalg.norm(q-np.array([-.0155,-.2115,.3065]),axis=1)))/.004,0,1)*bst; to(nos*.9,[.08,.04,.04])
    for sx in(1,-1):
        e=np.linalg.norm((q-np.array([sx*.034,-.1375,.3492]))*[.6,1,1.25],axis=1); to(np.clip((.0135-e)/.006,0,1)*bst*.85,[.16,.12,.12])
    ear=np.clip((q[:,2]-.385)/.01,0,1)*(np.abs(q[:,0])<.03)*(np.abs(q[:,0])>.018)*(q[:,1]<-.1045)*bst; to(ear*.6,[.75,.5,.5])
    # sculpted mane gets the hair colour
    cr=np.interp(q[:,1],[-.115,-.10,-.06,0,.03,.045,.06],[.374,.377,.37,.352,.32,.27,.16]); mn=np.clip((q[:,2]-cr)/.008,0,1)*bst*(q[:,1]>-.095)*(np.abs(q[:,0])<.2)
    mn=np.maximum(mn,np.clip((-.055-q[:,0])/.008,0,1)*bst*(q[:,2]>.225)*(q[:,1]>-.09)); mn*=1-ear; to(mn,[.78,.36,.74]); fl=np.clip((-q[:,0]-.027)/.004,0,1)*bst*(q[:,2]>.366)*(q[:,1]<-.108)*(q[:,1]>-.14); fl=np.maximum(fl,bst*(q[:,2]>.374)*(q[:,1]<-.108)*(q[:,1]>-.14)*(q[:,0]<.012)); to(fl*(1-ear),[.80,.26,.50])
    hoof=np.zeros(len(v)); 
    for b,ix in HOOF.items():
        R,J=np.eye(3),H[b]; t=(v[ix]-H[b])@((T[b]-H[b])/np.linalg.norm(T[b]-H[b])); hoof[ix]=np.clip((t-.095)/.015,0,1)
    to(hoof,[.80,.55,.16]); return np.concatenate([c,np.ones((len(c),1))],1)
def obj(name,v,f,m,tint=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist()); 
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    if tint is not None:
        a=me.color_attributes.new('tint','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.asarray(tint,np.float32).ravel())
    return o
def bake_keys(o,frames,seq):
    """one shape key per frame, cross-faded linearly"""
    o.shape_key_add(name='Basis')
    if len(frames)==1: return
    for f,v in zip(frames,seq):
        k=o.shape_key_add(name=f'f{f}'); k.data.foreach_set('co',np.asarray(v,np.float32).ravel()); k.value=0
        for g,val in((f-1,0),(f,1),(f+1,0)): k.value=val; k.keyframe_insert('value',frame=g)
    for fc in fcurves(o.data.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def fcurves(idb):
    a=idb.animation_data.action
    try: return list(a.fcurves)
    except AttributeError: return [fc for l in a.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]

class Unicorn:
    """poses: function t -> (pose, xyz, heading degrees, air speed). Baked in world space."""
    def __init__(s,fn,fps,frames,dens=1.0,warm=1.2):
        s.hair=make_hair(dens=dens); v0,W=D['v'],D['W']; hv,hf=horn_mesh(); e=[eye_mesh(1),eye_mesh(-1)]
        ih=B.index('head'); Wh=lambda n:(lambda w:(w.__setitem__((slice(None),ih),1),w)[1])(np.zeros((n,nB)))
        parts={'body':(v0,D['f'],W),'horn':(hv,hf,Wh(len(hv))),'eyeL':(*e[0],Wh(len(e[0][0]))),'eyeR':(*e[1],Wh(len(e[1][0])))}
        seq={k:[] for k in list(parts)+list(s.hair)}; s.mouth=[]; s.headR=[]
        nw=int(warm*fps); want=set(frames); ts=[(f-1)/fps for f in range(frames[0]-nw,frames[-1]+1)]
        for i,t in enumerate(ts):
            p,xyz,hd,air=fn(max(t,(frames[0]-1)/fps) if False else t); Rz=rz(hd)
            wp=lambda q:(q*SIZE)@Rz.T+np.asarray(xyz)
            for n,h in s.hair.items():
                x=h.step(p,air,1/fps,push=s.collide(p,n))
                if frames[0]-nw+i in want: seq[n].append(wp(h.tubes(x)))
            if frames[0]-nw+i in want:
                for n,(a,b,c) in parts.items(): seq[n].append(wp(body(p) if n=='body' else skin(a,c,p)))
                Rh,Jh=frame_of(p,ih); s.mouth.append(wp((bust([MOUTH])-H[ih])@Rh.T+Jh)[0]); s.headR.append(Rz@Rh@RXb)
        s.objs={}
        mats={'body':coat(),'horn':mat('Horn',Base_Color=(.95,.70,.34,1),Metallic=.75,Roughness=.24)[0],'eyeL':mat('UEye',Base_Color=(.018,.010,.012,1),Roughness=.06,Coat_Weight=1.)[0]}; mats['eyeR']=mats['eyeL']; hm=hairmat('UHair')
        for n,(a,b,c) in parts.items():
            o=obj(n,seq[n][0],b,mats[n],tint_body() if n=='body' else None); s.objs[n]=o
            if n=='body':
                at=o.data.attributes.new('restpos','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.asarray(v0,np.float32).ravel())
            bake_keys(o,frames,seq[n])
        for n,h in s.hair.items():
            r=np.random.default_rng(5); g=h.root[:,1]+h.root[:,2]*.5; g=(g-g.min())/(np.ptp(g)+1e-6)*3.4 if n!='tail' else (np.arctan2(h.root[:,2]-1.255,h.root[:,0])/6.283+.5)*4.5
            i=np.clip(g+r.normal(0,.35,h.n),0,4.99); a=i.astype(int); u=(i-a)[:,None]; col=PASTEL[a]*(1-u)+PASTEL[a+1]*u; col=(col**1.7)*r.uniform(.75,1.05,(h.n,1)); 
            k=np.repeat(np.arange(h.seg+1)/h.seg,3)[None,:,None]; cc=col[:,None,:]*(1-.35*k)+np.array([.95,.9,.95])*.35*k; cc=np.concatenate([cc,np.ones((*cc.shape[:2],1))],2)
            o=obj(n,seq[n][0],h.faces(),hm,cc.reshape(-1,4)); s.objs[n]=o; bake_keys(o,frames,seq[n])
    def collide(s,p,n):
        """keeps hair outside a capsule along the neck (mane) and off the hindquarters (tail)"""
        ih,inn=B.index('head'),B.index('neck'); R,J=frame_of(p,inn); a=(bust([[0,.0,.19]])-H[inn])@R.T+J; b=(bust([[0,-.035,.345]])-H[inn])@R.T+J; a,b=a[0],b[0]
        if n=='tail':
            R0,J0=frame_of(p,0); a=(np.array([0,.55,1.1])-H[0])@R0.T+J0; b=(np.array([0,.52,.92])-H[0])@R0.T+J0; r0,r1=.27,.24
        else: r0,r1=.17,.105
        ab=b-a
        def f(x):
            t=np.clip(((x-a)@ab)/(ab@ab),0,1); c=a+t[:,None]*ab; r=r0+(r1-r0)*t; q=x-c; l=np.linalg.norm(q,axis=1); k=l<r
            x=x.copy(); x[k]=c[k]+q[k]/l[k,None]*r[k,None]; return x
        return f
