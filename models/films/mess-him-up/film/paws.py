"""Spaghetti Hands: a concert pianist in tails whose hands are spaghetti.
man(hands=False) -> Folk, cut off at the cuffs (hands=True keeps his real ones).
Paw(actor,'Left',...) : one spaghetti hand. Five limp fingers of noodles hang from the cuff and are simulated; pose(t) can take over and make a hand of any size out of them. Call .tick(t)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import folk as FO, crowd as CR, oldcast as K, people as Q, spag, food as FD, character as C
from people import cloth, fabric, mat, link, prim
from motion import smooth
V=Vector; pi=math.pi
EX={**CR.EX,'strain':FO.EXPR['strain'],'glee':{'mouth-corner-puller':1.1,'mouth-part-later':.5,'mouth-open':.25,'eye-left-opened-up':.5,'eye-right-opened-up':.5,'eyebrows-left-up':.7,'eyebrows-right-up':.7}}
def man(hands=False,only=False):
    """only: nothing but two bare forearms, to stick out of a pile"""
    def hide(s):
        w=lambda *b:s.W[:,[s.bones.index(x) for x in s.bones if any(q in x for q in b)]].sum(1); o=w('Hand')
        return w('Hand','ForeArm')<.6 if only else o>.35 if not hands else o>9
    sh={**Q.shape('caucasian',.55,'min','min',.6),'head/head-oval':.8,'head/head-rectangular':.4,'nose/nose-scale-depth-incr':.7,'nose/nose-scale-vert-incr':.4,'nose/nose-hump-incr':.6,'chin/chin-prominent-incr':.5,'neck/neck-scale-vert-incr':.6}
    import os; from pathlib import Path; T=Path(FO.HERE)/'mpfb/targets'; sh={k:v for k,v in sh.items() if (T/(k+'.target.gz')).exists()}
    c=dict(CR.base,expressions=EX,shape=sh,skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_ice.png',hide=hide,base={'eyebrows-left-inner-up':.35,'eyebrows-right-inner-up':.35})
    if only: c={k:v for k,v in c.items() if k not in('eyes','eyelashes','teeth','tongue')}; h=FO.Folk(dict(c,dress=[])); h.sk_mouth=V((0,-.1,h.rig.data.bones['Head'].head_local.z)); return h
    c.update(eyebrows='eyebrows_eyebrow008',hair=__import__('os').environ.get('HAIR','hair_culturalibre_hair_05')); h=FO.Folk(dict(c,dress=[('outfit_toigo_suit_with_jacket_and_bowtie',eveningwear,None),('shoes_shoes01',cloth((.010,.010,.011),rough=.18),None)])); CR.finish(h); FO.grey_hair(h,(.10,.10,.11),(.80,.80,.78),.55); tails(h); cuffs(h,hands); return h
def cuffs(h,hands):
    b=h.rig.data.bones; w=fabric('CuffLinen',(.86,.85,.80),.7,500,.2); g=mat('Link',(.85,.62,.22),.25,1.)
    for S in('Left','Right'):
        a,e=b[S+'ForeArm'].head_local,b[S+'Hand'].head_local; d=(e-a).normalized(); n=32; P=[]
        for u,r in((-.050,.043),(-.004,.044),(.016,.045),(.016,.038),(-.03,.036)):
            x=d.orthogonal().normalized(); y=d.cross(x); c=e+d*u; P+=[tuple(c+(x*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n))*r) for j in range(n)]
        me=bpy.data.meshes.new('cuff'); me.from_pydata(P,[],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)]); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('cuff',me)); bpy.context.view_layer.update(); h.rigid(S+'ForeArm',[o,prim('sph',e+d*.004+V((0,-.045,0)),(.012,.012,.012),g,bevel=0)],'cuff'+S)
def eveningwear(s,name,meta):
    m=cloth((.016,.016,.020),rough=.55,normal=1.1)(s,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; k=p.inputs['Base Color'].links[0].from_socket; u=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs[0],x.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.745; L.new(x.outputs[0],g.inputs[0]); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(g.outputs[0],q.inputs[0]); L.new(k,q.inputs[6]); q.inputs[7].default_value=(.82,.81,.77,1); L.new(q.outputs[2],p.inputs['Base Color']); return m
def tails(h):
    """the two long tails of a tailcoat"""
    b=h.rig.data.bones; g=h.ground; hz=b['LeftUpLeg'].head_local.z; m=fabric('Tailcoat',(.016,.016,.020),.55,420,.3); I=h.bones.index; V_,F_,W_=h.garments['outfit_toigo_suit_with_jacket_and_bowtie']; T=V_[np.abs(V_[:,2]-hz-.03)<.05]; T=T[np.abs(T[:,0])<.25]; yb=float(np.percentile(T[:,1],98)); hw=float(np.percentile(np.abs(T[:,0]),97)); z0,z1=hz+.12,g+.42
    for s,S in((1,'Left'),(-1,'Right')):
        n,k=12,18; P=[]
        for i in range(k):
            u=i/(k-1); w1=(hw+.02)*(1-.45*u); 
            for j in range(n): q=j/(n-1); x=.004+(w1-.004)*q; P.append((s*x,yb+.018+.05*u-.085*q**2.2*(1-.5*u)+.006*math.sin(q*7+u*3)*u,z0+(z1-z0)*u))
        P=np.array(P); W=np.zeros((len(P),len(h.bones)),np.float32); d=np.clip((hz-P[:,2])/.45,0,1)*.45; W[:,I(S+'UpLeg')]=d; W[:,I('Hips')]=1-d; h.skinned('tail'+S,P,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)],W,m,.004,1)
# ------------------------------------------------------------------ noodles
class Skin:                      # borrows spag's tube maker
    def __init__(s,n,k,rad,sides,sauce,name): 
        s.sg=object.__new__(spag.Spag); s.sg.sides=sides; s.sg.rad=rad; v,F=s.sg.skin(np.cumsum(np.ones((n,k,3))*.01,1)); me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(spag.pasta()); a=me.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(np.broadcast_to(sauce,(n,k)).reshape(-1),sides).astype(np.float32)); s.o=link(bpy.data.objects.new('runner_'+name,me))
    def set(s,P,rad=None):
        if rad: s.sg.rad=rad
        P=P.copy(); P[:,-1]=P[:,-2]+(P[:,-1]-P[:,-2])*.25; n,k,_=P.shape; Q=s.sg.skin(P)[0].reshape(n,k,-1,3); Q[:,-1]=P[:,-1][:,None]; Q[:,0]=P[:,0][:,None]; me=s.o.data; me.vertices.foreach_set('co',Q.astype(np.float32).ravel()); me.update()
def frames(X):
    """frames that do not twist along curves X (g,k,3) -> T,A,B"""
    T=np.gradient(X,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; A=np.empty_like(T); a=np.cross(T[:,0],np.where(np.abs(T[:,0,:1])<.8,[[1.,0,0]],[[0,1.,0]])); a/=np.linalg.norm(a,axis=1,keepdims=True)
    for i in range(X.shape[1]): a=a-T[:,i]*(a*T[:,i]).sum(1,keepdims=True); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; A[:,i]=a
    return T,A,np.cross(T,A)
def core_mat():
    return mat('PastaCore',(.50,.28,.075),.5)
K_=26
class Paw:
    """L finger length, R finger radius, m noodles a finger. pose(t)->(5,K,3) with weight w(t). solids: [(lo,hi)] boxes the noodles lie on. grow(t) scales radius and length"""
    def __init__(s,a,S,L=.46,R=.0165,m=17,rad=.0046,floor=0.,pose=None,w=None,rr=None,solids=(),t1=6.,seed=1,meat=True,grow=None,hide=None,balls=True,wind=0.,nr=None,jolt=None,cols=(),damp=.988):
        s.a=a; s.S=S; s.L=np.array([.80,.98,1.,.93,.80])*L; s.R=R; s.floor=floor; s.pose=pose; s.w=w or (lambda t:0.); s.rr=rr; s.solids=solids; s.grow=grow or (lambda t:1.); s.hide=hide; s.nr=nr; s.rad=rad; s.wind=wind; s.jolt=jolt; s.cols=cols; s.damp=damp
        rg=np.random.default_rng(seed+(7 if S=='Left' else 0)); s.m=m; k=34; s.k=k; n=5*m; s.g=np.repeat(np.arange(5),m); s.rho=np.sqrt(rg.random(n))*.92+.05; s.ph=rg.uniform(0,2*pi,n); s.tw=rg.uniform(-4,4,n); s.end=rg.uniform(.80,1.10,n); s.wa=rg.uniform(.05,.40,n); s.wf=rg.uniform(3,9,n); s.wp=rg.uniform(0,6,n); s.u=np.linspace(0,1,k)
        if R<.004: s.end[:]=1.05
        s.sk=Skin(n,k,rad,6,np.clip(.62-1.0*s.u,-.2,.6)[None]+rg.uniform(-.15,.12,(n,1)),'paw'+S); n2=40; s.n2=n2; s.pq=(rg.uniform(0,2*pi,n2),rg.uniform(-1,1,n2),rg.uniform(.7,1.,n2)); s.palm=Skin(n2,30,rad,6,rg.uniform(.0,.62,(n2,1)),'palm'+S)
        c=12; q=[(i,j) for i in range(K_-1) for j in range(c)]; F=[(g*K_*c+i*c+j,g*K_*c+i*c+(j+1)%c,g*K_*c+(i+1)*c+(j+1)%c,g*K_*c+(i+1)*c+j) for g in range(5) for i,j in q]; me=bpy.data.meshes.new('core'); me.from_pydata(np.zeros((5*K_*c,3)).tolist(),[],F); me.shade_smooth(); me.materials.append(core_mat()); s.core=link(bpy.data.objects.new('runner_pawcore',me))
        s.stub=prim('sph',V((0,0,0)),(1,1,1),core_mat(),bevel=0,seg=20,name='runner_stub'); s.meat=[]
        if meat:
            for i,(x,y,r) in enumerate(((.012,.050,.027),(-.030,.040,.021))): s.meat.append((link(bpy.data.objects.new('runner_knuckle',FD.blob(i+seed,r,FD.BEEF(),squash=.92,sub=3,amp=.2))),x,y,r))
        s.sim(t1)
    def base(s,t):
        t=max(0,t); G,P=s.a.solve(t); W=s.a.world(t); R=W.to_3x3(); H=s.S+'Hand'; h=s.a.head; d=(h[H+'Middle1']-h[H]).normalized(); n=s.a.palm(s.S); d=(R@(G[H]@d)).normalized(); n=(R@(G[H]@n)); n=(n-d*n.dot(d)).normalized(); x=n.cross(d); 
        if (R@(G[H]@(h[H+'Index1']-h[H+'Pinky1']))).dot(x)<0: x=-x
        return np.array(W@P[H]),np.array(d),np.array(n),np.array(x)
    def roots(s,t):
        O,d,n,x=s.base(t); g=s.grow(t); o=np.array([1.1,.62,.05,-.5,-1.0])*.042; return O-d*.012+x[...,None,:]*o[:,None]*.75,d,n,x,O,g
    def sim(s,t1):
        dt=1/120; Kx=np.arange(K_)/(K_-1); D={}; s.X={}; r0,d,n,x,O,g=s.roots(0); seg=s.L[:,None]*g/(K_-1); X=r0[:,None]+d*(Kx[None,:,None]*s.L[:,None,None]*.25)+np.array([0,0,-1.])*(Kx[None,:,None]*s.L[:,None,None]*.7); Y=X.copy(); i0=-int(1.5/dt); st=np.clip(1-(np.arange(K_)-1)/6,0,1)[None,:,None]**1.5
        fan=np.array([.30,.12,0,-.10,-.24])
        ax=np.array(s.a.at)[:2]
        for i in range(i0,int(t1/dt)+6):
            t=i*dt; r,d,n,x,O,g=s.roots(t); seg=(s.L*g/(K_-1))[:,None]; v=(X-Y)*(s.damp if i>-60 else .95); Y=X.copy(); X=X+v+np.array([0,0,-9.8])*dt*dt+(s.wind*np.array([math.sin(t*2.1),.4*math.sin(t*1.3+1),0])*dt*dt if s.wind else 0)
            if s.jolt is not None and abs(t-s.jolt)<dt*2.1: X=X+np.array([.016,0,.003])*(Kx[None,:,None])
            dirs=d+x*fan[:,None]; tg=r[:,None]+dirs[:,None]*(Kx[None,:,None]*s.L[:,None,None]*g); X+=(tg-X)*st*.35; X[:,0]=r
            for _ in range(14):
                for o in(0,1):
                    a,b=X[:,o:-1:2],X[:,o+1::2]; e=b-a; l=np.linalg.norm(e,axis=2,keepdims=True)+1e-9; c=e*(1-seg[...,None]/l); wa=np.full((1,a.shape[1],1),.5)
                    if o==0: wa[0,0]=0
                    X[:,o:-1:2]+=c*wa; X[:,o+1::2]-=c*(1-wa)
                X[:,0]=r
            # bending resistance, then things to lie on
            X[:,1:-1]+=(X[:,:-2]+X[:,2:]-2*X[:,1:-1])*.06; R=s.R*g*.9
            lo=X[...,2]<s.floor+R; X[...,2]=np.where(lo,s.floor+R,X[...,2]); Y=np.where(lo[...,None],X-(X-Y)*[.5,.5,0],Y)
            q=X[...,:2]-ax; l=np.linalg.norm(q,axis=2); inn=(l<.165)&(X[...,2]<s.floor+1.45); X[...,:2]=np.where(inn[...,None],ax+q/(l[...,None]+1e-6)*.165,X[...,:2])
            for f0,tree,Q,Nn in s.cols:           # bodies: (from when, tree of skin points, the points, their normals). The noodles lie on them and slide
                if t<f0: continue
                x=X.reshape(-1,3); dd,j=tree.query(x); h_=((x-Q[j])*Nn[j]).sum(1); r_=R*.8; hit=(dd<.16)&(h_<r_); 
                if hit.any(): y=Y.reshape(-1,3); x[hit]+=Nn[j][hit]*(r_-h_[hit])[:,None]; y[hit]+=(x[hit]-y[hit])*.30; X=x.reshape(X.shape); Y=y.reshape(Y.shape); X[:,0]=r
            for a_,b_ in s.solids:
                a_,b_=np.array(a_),np.array(b_); ins=((X>a_-[R,R,0])&(X<b_+[R,R,R])).all(2); X[...,2]=np.where(ins,b_[2]+R,X[...,2]); Y=np.where(ins[...,None],X-(X-Y)*[.3,.3,0],Y)
            if i>=0 and i%5==0 or i==0: s.X[i//5]=X.copy()
    def guide(s,t):
        f=max(0,t)*24; i=int(f+1e-6); u=f-i; i=min(i,max(s.X)-1); X=s.X[i]*(1-u)+s.X[i+1]*u; w=s.w(t)
        return X if w<=0 else X*(1-w)+s.pose(t)*w
    def noodles(s,t):
        X=s.guide(t); g=s.grow(t); w=s.w(t); T,A,B=frames(X); Rg=np.broadcast_to((s.R*g*(1-.30*np.linspace(0,1,K_)))[None],(5,K_)); 
        if s.rr is not None and w>0: Rg=Rg*(1-w)+s.rr(t)*w
        u=np.clip(s.u[None]*(s.end*(1-w)+np.minimum(s.end,1)*w)[:,None],0,1)*(K_-1); i=np.minimum(u.astype(int),K_-2); f=(u-i)[...,None]; G=s.g[:,None]; L=lambda M:M[G,i]*(1-f)+M[G,i+1]*f
        c,a,b=L(X),L(A),L(B); r=(Rg[G,i]*(1-f[...,0])+Rg[G,i+1]*f[...,0]); over=np.maximum(0,s.u[None]*s.end[:,None]-1)*s.L.mean()*g; ph=s.ph[:,None]+s.tw[:,None]*s.u[None]; rho=s.rho[:,None]*(1+s.wa[:,None]*np.sin(s.wf[:,None]*s.u[None]*3+s.wp[:,None])*(.4+s.u[None])); flare=1+(.7-.6*w)*np.clip(s.u-.80,0,1)[None]/.2
        P=c+a*(r*rho*flare*np.cos(ph))[...,None]+b*(r*rho*flare*np.sin(ph))[...,None]+L(T)*over[...,None]*(1-w); P[...,2]=np.maximum(P[...,2],s.floor+s.rad); return P,X,Rg,A,B
    def tick(s,t):
        on=s.hide is None or not s.hide(t); obs=[s.sk.o,s.palm.o,s.core,s.stub]+[m[0] for m in s.meat]
        for o in obs: o.hide_render=not on
        if not on: return
        g=s.grow(t); P,X,Rg,A,B=s.noodles(t); nr=s.nr(t) if s.nr else s.rad; s.sk.set(P,nr); th=2*pi*np.arange(12)/12; C_=X[:,:,None]+(Rg*.66)[...,None,None]*(A[:,:,None]*np.cos(th)[:,None]+B[:,:,None]*np.sin(th)[:,None]); s.core.data.vertices.foreach_set('co',C_.astype(np.float32).ravel()); s.core.data.update()
        O,d,n,x=s.base(t); k=min(g,1.5)**.5; c=O+d*.040*k; e=(.050*k,.052*k,.027*k); a0,z0,rr=s.pq; v=np.linspace(0,1,30)[None]; th=a0[:,None]+v*7; ph=z0[:,None]*1.1+.5*np.sin(v*5+a0[:,None]); q=np.stack([np.cos(ph)*np.cos(th),np.cos(ph)*np.sin(th),np.sin(ph)],-1)*rr[:,None,None]; tl=a0[:,None]; q=np.stack([q[...,0]*np.cos(tl)-q[...,2]*np.sin(tl),q[...,1],q[...,0]*np.sin(tl)+q[...,2]*np.cos(tl)],-1); s.palm.set(c+x*(q[...,:1]*e[0])+d*(q[...,1:2]*e[1])+n*(q[...,2:]*e[2]))
        s.stub.matrix_world=Matrix.Translation(V(tuple(O+d*.022)))@Matrix((tuple(x),tuple(d),tuple(n))).transposed().to_4x4()@Matrix.Diagonal((.074*k,.100*k,.056*k,1))
        for o,a,b,r in s.meat: o.location=V(tuple(O+x*a*k+d*b*k-n*(.030*k))); o.scale=(k,)*3
# ---- shapes a paw can be told to take: each returns (5,K,3)
def bez(a,b,c,d,n): u=np.linspace(0,1,n)[:,None]; return a*(1-u)**3+3*b*u*(1-u)**2+3*c*u*u*(1-u)+d*u**3
def big_hand(root,rd,O,d,n,S,curl=.3,rope=10,wob=0.,left=1):
    """a hand of size S (palm width about .7 S) at wrist O, fingers along d, palm facing n, on a rope of noodles that leaves the cuff `root` along rd"""
    O,d,n,root,rd=(np.array(q,float) for q in(O,d,n,root,rd)); d/=np.linalg.norm(d); n=n-d*(n@d); n/=np.linalg.norm(n); x=np.cross(n,d)*left; D=np.linalg.norm(O-root); X=np.empty((5,K_,3)); curl=np.broadcast_to(curl,5); L=np.array([.62,.90,1.,.92,.72])*S; bx=np.array([.42,.34,.115,-.115,-.34])*S
    for i in range(5):
        r=bez(root,root+rd*D*.45,O-d*D*.35,O+x*bx[i]*.35,rope+1)[:-1]; m=K_-rope; b0=O+x*bx[i]*.35; b1=O+d*S*(.62 if i else .26)+x*bx[i]*(1. if i else 1.05); p=[b0+(b1-b0)*q for q in np.linspace(0,1,6)[:-1]]; nf=m-5; q=b1.copy(); a=0; dd=d*np.cos(.75)+x*np.sin(.75) if i==0 else d+x*bx[i]/S*.95; dd=dd/np.linalg.norm(dd)
        for j in range(nf): p.append(q.copy()); a=curl[i]*(j/(nf-1))**.8*1.6; q=q+(dd*math.cos(a)+n*math.sin(a))*L[i]/(nf-1)
        X[i]=np.concatenate([r,np.array(p)])
    if wob: X+=wob*np.sin(np.arange(K_)[None,:,None]*.5+np.array([0,2,4.])+np.arange(5)[:,None,None])
    return X
def big_r(S,rope=10): r=np.full((5,K_),.082*S); r[:,:rope]=np.linspace(.05,.115,rope)*S; r[:,rope:rope+5]=.150*S; r[:,-5:]*=np.linspace(1,.72,5); r[0]*=1.08; return r
def wrap(root,rd,c,z,rad,a0,turns=1.15,gap=.115,rope=12,side=1):
    """fingers wound round something upright at c (x,y), heights from z down"""
    root,rd=np.array(root,float),np.array(rd,float); X=np.empty((5,K_,3))
    for i in range(5):
        zz=z-gap*i; m=K_-rope; th=a0+side*np.linspace(0,2*pi*turns*(1 if i else .55),m)*(1 if i else -1); q=np.stack([c[0]+rad*np.cos(th),c[1]+rad*np.sin(th),zz+.03*np.sin(th*2+i)-.02*np.linspace(0,1,m)],1); tn=q[0]-q[1]; tn/=np.linalg.norm(tn); D=np.linalg.norm(q[0]-root); X[i]=np.concatenate([bez(root,root+rd*D*.4,q[0]+tn*D*.35,q[0],rope+1)[:-1],q])
    return X
