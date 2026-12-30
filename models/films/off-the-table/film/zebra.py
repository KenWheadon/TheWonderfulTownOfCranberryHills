"""The zebra: a man-shaped zebra dressed as an over-the-top 1980s big shot. Giant fluffy purple striped coat, cane with a
diamond gorilla head, giant glitzed aviators, gold helmet with a plume, chain with a medallion.   zebra() -> person;  cane() -> object, origin where the hand holds it
Face keys: aa ee oo mm ff smile frown shock blink lid perk flat slip eyes_left eyes_right eyes_up eyes_down"""
import bpy, math, os, pickle, numpy as np
from mathutils import Vector, Matrix
import people as Q, folk as FO, crowd as CR, zhead
from people import cloth, mat, prim, link
from character import to_blender
from eel import smin, ell, cone
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=os.path.expanduser('~/w/t/')
sst=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
S=2.35; BASE=np.array([0,-.025,.205]); AT=np.array([0,.0,.725]); T=lambda q:(np.asarray(q,float)-BASE)*S+AT
PUR=np.array([.20,.012,.42]); LAV=np.array([.66,.40,.92]); DKP=np.array([.030,.004,.075])
GOLD=lambda:mat('ZGold',(1.,.66,.20),.16,1.)
def gemmat(n='Diamond',c=(.93,.96,1.)): return mat(n,c,.03,.85,emit=.10)
_G=None
def gems(P,N,size,m,name='gems'):
    """many cut stones in one mesh, each sitting on P and facing N"""
    prof=[(.0,-.35,1),(1.,.0,8),(.62,.32,8),(.0,.32,1)]; Vs=[];F=[]; size=np.broadcast_to(size,(len(P),))
    for p,n,s in zip(P,N,size):
        n=V(n).normalized(); a=n.orthogonal().normalized(); b=n.cross(a); k=len(Vs); p=V(p); s=float(s)
        Vs.append(p-n*.35*s)
        for r,z in((1.,.0),(.62,.34)): Vs+=[p+(a*math.cos(2*pi*j/8)+b*math.sin(2*pi*j/8))*r*s+n*z*s for j in range(8)]
        F+=[(k,k+1+(j+1)%8,k+1+j) for j in range(8)]+[(k+1+j,k+1+(j+1)%8,k+9+(j+1)%8,k+9+j) for j in range(8)]+[tuple(k+9+j for j in range(8))]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(q) for q in Vs],[],F); me.materials.append(m); return link(bpy.data.objects.new(name,me))
def furmat(name,rough=.75):
    m=mat(name,(1,1,1),rough,Sheen_Weight=.5,Sheen_Roughness=.4); t=m.node_tree; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; t.links.new(a.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.25; return m
def setcol(o,c): a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
def tufts(h,name,P,N,L,W,col,m,wd=.0030,droop=.45,messy=.28,seed=1,lift=.8):
    """fur: one bent blade of hair per point"""
    r=np.random.default_rng(seed); n=len(P); D=N*lift+np.array([0,0,-1.])*droop+r.normal(size=(n,3))*messy; D/=np.linalg.norm(D,axis=1,keepdims=True); s=np.cross(D,r.normal(size=(n,3))); s/=np.linalg.norm(s,axis=1,keepdims=True); L=(np.broadcast_to(L,(n,))*r.uniform(.65,1.2,n))[:,None]; g=np.array([0,0,-1.])*droop+r.normal(size=(n,3))*messy*.6
    X=np.stack([P-N*.004-s*wd,P-N*.004+s*wd,P+D*L*.55+s*wd*.85,P+D*L*.55-s*wd*.85,P+D*L*.9+g*L*.28],1).reshape(-1,3); k=np.arange(n)*5; F=np.concatenate([np.stack([k,k+1,k+2,k+3],1).tolist(),]).tolist()+np.stack([k+3,k+2,k+4],1).tolist()
    o=h.skinned(name,X,F,np.repeat(W,5,0),m,0,0); c=np.repeat(col*r.uniform(.75,1.2,(n,1)),5,0).reshape(n,5,3); c[:,:2]*=.45; c[:,2:4]*=.95; c[:,4]*=1.25; setcol(o,np.clip(c.reshape(-1,3),0,1)); return o
def sample(v,f,n,r,keep=None):
    a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); ar=np.linalg.norm(a,axis=1); w=ar.copy()
    if keep is not None: w*=keep(v[f].mean(1),a/np.maximum(ar,1e-12)[:,None])
    i=r.choice(len(f),n,p=w/w.sum()); b=r.dirichlet((1,1,1),n); return np.einsum('ni,nij->nj',b,v[f[i]]),a[i]/ar[i][:,None],i,b
# ------------------------------------------------------------------ head
AX=np.array([0,-.852,-.524]); P0=np.array([0,-.085,.365]); EYE=np.array([.0295,-.1400,.3500]); ER=.0118
def head(h):
    if not os.path.exists(HERE+'/zhead.npz'): raise SystemExit('run zhead.py first')
    d=np.load(HERE+'/zhead.npz'); q,f=d['v'].astype(float),d['f']; x,y,z=q.T; line=zhead.MZ(y); front=y<-.1685; near=np.exp(-((z-line)/.007)**2)*sst(-.164,-.170,y); q[:,2]=z-np.where(z>=line,1,-1)*.0021*near; x,y,z=q.T.copy(); z0_=z
    # ears: bigger, and able to move
    ear=sst(.366,.384,z)*(np.abs(x)>.012)*(y<-.082)*(y>-.128); sg=np.sign(x); eb=np.stack([sg*.026,np.full(len(q),-.101),np.full(len(q),.368)],1); q0=q.copy(); q=eb*ear[:,None]+q*(1-ear[:,None])+(q-eb)*1.9*ear[:,None]
    def rot(P,c,ax,deg): a=np.radians(np.broadcast_to(deg,(len(P),))); k=np.array(ax,float); p=P-c; return c+p*np.cos(a)[:,None]+np.cross(k,p)*np.sin(a)[:,None]+k*(p@k)[:,None]*(1-np.cos(a))[:,None]
    jw=np.where(front,(z<line)*1.,sst(-.112,-.166,y)*sst(line+.006,line-.012,z)); JP=np.array([0,-.118,.300]); jaw=lambda P,w,a:rot(P,JP,(1,0,0),a*w)
    up=np.where(front,(z>=line)*1.,0)*sst(-.180,-.212,y)*sst(line+.026,line+.002,z)    # the upper lip
    lips=sst(-.19,-.215,y)*sst(.026,.006,np.abs(z-line)); cor=np.exp(-((y+.170)/.012)**2-((z-line)/.012)**2)*(np.abs(x)>.006)
    K={}; K['aa']=jaw(q,jw,17)+up[:,None]*[0,-.001,.0035]; K['ee']=jaw(q,jw,8)+up[:,None]*[0,-.0015,.0060]+cor[:,None]*np.stack([sg*.003,0*x+.004,0*x+.003],1); K['oo']=jaw(q,jw,10)+lips[:,None]*np.stack([-x*.42,0*x-.007,0*x],1); K['mm']=jaw(q,jw,-1.5); K['ff']=jaw(q,jw,3)+up[:,None]*[0,.002,-.001]
    K['smile']=q+cor[:,None]*np.stack([sg*.002,0*x+.004,0*x+.0075],1)+up[:,None]*[0,0,.0015]; K['frown']=q+cor[:,None]*np.array([0,0,-.006]); K['shock']=jaw(q,jw,9)
    K['perk']=rot(q,eb,(1,0,0),14*ear)+ear[:,None]*[0,0,.004]; K['flat']=np.where(ear[:,None]>0,rot(rot(q,eb,(1,0,0),-48*ear),eb,(0,1,0),26*ear*sg),q)
    # weights
    hw=sst(.232,.300,z-.30*(y+.06)); W=np.zeros((len(q),len(h.bones)),np.float32); W[:,h.bones.index('Head')]=hw; W[:,h.bones.index('Neck')]=1-hw
    # stripes, as a phase the material cuts into bands
    s=(q0-P0)@AX; up_=np.array([0,-.524,.852]); hh=(q0-P0)@up_; nr=np.zeros_like(q0); t=np.cross(q0[f[:,1]]-q0[f[:,0]],q0[f[:,2]]-q0[f[:,0]]); [np.add.at(nr,f[:,i],t) for i in range(3)]; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-12
    side=(s+.35*hh)/.0150; fr=2.0+np.abs(x)/.0062+s*6; neck=(z+.42*y)/.0190+.3; fw=sst(.55,.86,nr@up_)*sst(.0,.03,s); face=sst(.000,.030,s+.55*hh*0+.35*(-.035-y)*-1*0); wn=sst(-.055,-.090,y)*sst(.246,.272,z-.1*(y+.10)); ph=(side*(1-fw)+fr*fw)*wn+neck*(1-wn)
    thr=(wn*(1-wn)*4)**.6*(1-sst(.274,.290,z)); dark=sst(.043,.026,np.linalg.norm((q0-[0,-.212,.281])*[1.,1,1],axis=1)); nos=sst(.0085,.0045,np.minimum(np.linalg.norm(q0-[.0155,-.2115,.3065],axis=1),np.linalg.norm(q0-[-.0155,-.2115,.3065],axis=1)))
    hw_=np.array([.0]); inside=((((q0-[0,-.186,zhead.MZ(-.186)])/[.0165,.030,.0095])**2).sum(1)<1.05)*(y>-.214)*(np.abs(x)<.0150)
    slit=front&(np.abs(z-line)<.0012)&(np.abs(x)<.013); inside=np.maximum(inside*1.,slit*1.)
    m=mat('ZHide',(1,1,1),.55,Sheen_Weight=.4,Sheen_Roughness=.4); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; A=lambda n:(lambda o:(setattr(o,'attribute_name',n),o)[1])(N.new('ShaderNodeAttribute'))
    def M(op,a,b=0.,c=0.):
        o=N.new('ShaderNodeMath'); o.operation=op
        for i,u in enumerate((a,b,c)):
            if hasattr(u,'links'): L.new(u,o.inputs[i])
            else: o.inputs[i].default_value=u
        return o.outputs[0]
    def mix(fac,a,b):
        o=N.new('ShaderNodeMix'); o.data_type='RGBA'
        for i,u in((0,fac),(6,a),(7,b)):
            if hasattr(u,'links'): L.new(u,o.inputs[i])
            else: o.inputs[i].default_value=u
        return o.outputs[2]
    rs=A('rest'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9; nz.inputs['Detail'].default_value=2; L.new(rs.outputs['Vector'],nz.inputs[0]); tri=M('PINGPONG',M('ADD',A('phase').outputs['Fac'],M('MULTIPLY',nz.outputs[0],1.1)),.5); band=N.new('ShaderNodeMapRange'); band.interpolation_type='SMOOTHSTEP'; band.inputs[1].default_value=.225; band.inputs[2].default_value=.265; L.new(tri,band.inputs[0])
    c=mix(band.outputs[0],(.80,.76,.70,1),(.012,.010,.012,1)); c=mix(A('dark').outputs['Fac'],c,(.020,.016,.017,1)); c=mix(A('inside').outputs['Fac'],c,(.30,.05,.055,1)); L.new(c,p.inputs['Base Color'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=260; L.new(rs.outputs['Vector'],n2.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.002; L.new(n2.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    o=h.skinned('zhead',T(q),f.tolist(),W,m,0,0)
    for n_,a in dict(phase=ph,dark=np.maximum(np.maximum(dark,nos),thr),inside=inside).items(): o.data.attributes.new(n_,'FLOAT','POINT').data.foreach_set('value',np.asarray(a,np.float32))
    def keys(o,D):
        o.shape_key_add(name='Basis')
        for k,P in D.items(): a=o.shape_key_add(name=k); a.data.foreach_set('co',np.asarray(P,np.float32).ravel()); a.slider_min=-1; a.slider_max=2; a.value=0
    keys(o,{k:T(P) for k,P in K.items()})
    # teeth: big, square, two of them gold
    def teeth(lo):
        P=[];F=[];mi=[]; n=11
        for i in range(n):
            a=(i-(n-1)/2)/((n-1)/2)*1.25; cx,cy=.0135*math.sin(a),-.2005-.0125*math.cos(a)+(.004 if lo else 0); zz=float(zhead.MZ(cy)); u=np.array([math.cos(a),math.sin(a),0]); w=np.array([math.sin(a),-math.cos(a),0]); hgt=.0085; z0=zz-.0012 if not lo else zz+.0008; z1=z0+hgt*(1 if not lo else -1); k=len(P)
            for zc,sc in((z0,.92),(z1,1.)):
                for du,dw in((-1,-1),(1,-1),(1,1),(-1,1)): P.append(np.array([cx,cy,zc])+u*du*.00172*sc+w*dw*.0014*sc)
            F+=[tuple(k+j for j in e) for e in((0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0))]; mi+=[1 if (i in(4,8) and not lo) or (lo and i==6) else 0]*6
        return np.array(P),F,mi
    ivory=mat('ZTooth',(.86,.80,.64),.22,Coat_Weight=.6)
    for lo in(0,1):
        P,F,mi=teeth(lo); Wt=np.zeros((len(P),len(h.bones)),np.float32); Wt[:,h.bones.index('Head')]=1; o=h.skinned(f'zteeth{lo}',T(P),F,Wt,[ivory,GOLD()],0,0); o.data.polygons.foreach_set('material_index',mi); b_=o.modifiers.new('b','BEVEL'); b_.width=.0012; b_.segments=2
        if lo: one=np.ones(len(P)); keys(o,{k:T(jaw(P,one,a)) for k,a in dict(aa=17,ee=8,oo=10,mm=-1.5,ff=3,shock=9).items()})
    # tongue
    P=[];F=[];n=14;m_=10
    for i in range(n+1):
        u=i/n; yy=-.160-.044*u; w_=.0085*math.sqrt(max(0,1-(max(0,u-.55)/.45)**2))+.0005
        for j in range(m_): a=2*pi*j/m_; P.append((w_*math.cos(a),yy,zhead.MZ(yy)-.0048+.0026*math.sin(a)))
    F=[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(n) for j in range(m_)]; P=np.array(P); Wt=np.zeros((len(P),len(h.bones)),np.float32); Wt[:,h.bones.index('Head')]=1; o=h.skinned('ztongue',T(P),F,Wt,mat('ZTongue',(.52,.12,.14),.3,Coat_Weight=.5),0,0); keys(o,{k:T(jaw(P,np.ones(len(P)),a)) for k,a in dict(aa=16,ee=7,oo=9,mm=-1.,ff=3,shock=8).items()})
    # eyes with lids
    nu,nv=28,20; sph=np.array([(math.sin(pi*i/nv)*math.cos(2*pi*j/nu),math.sin(pi*i/nv)*math.sin(2*pi*j/nu),math.cos(pi*i/nv)) for i in range(nv+1) for j in range(nu)]); Fs=[(i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu) for i in range(nv) for j in range(nu)]
    R=lambda deg,ax:np.array(Matrix.Rotation(math.radians(deg),3,ax)); wh=mat('ZEyeW',(.92,.90,.86),.08,Coat_Weight=1.); ir=mat('ZIris',(.30,.12,.015),.1,Coat_Weight=1.); pu=mat('ZPupil',(.003,.003,.004),.04,Coat_Weight=1.); lid=mat('ZLid',(.10,.045,.14),.35,Sheen_Weight=.3)
    E={k:[] for k in('b','eyes_left','eyes_right','eyes_up','eyes_down','shock')}; Lk={k:[] for k in('b','blink','lid','shock','angry')}; FE=[];mE=[];FL=[]; look=np.stack([sph[:,0],-sph[:,2],sph[:,1]],1)
    for i,sx in enumerate((-1,1)):
        c=T(EYE*[sx,1,1]); r=ER*S; tw=R(sx*30,'Z')     # each eye points forward and a little outwards
        pol=np.arccos(np.clip(sph[:,2],-1,1)); g=lambda A,k=1.: c+(look@A.T)*r*k
        E['b'].append(g(tw)); E['eyes_left'].append(g(R(26,'Z')@tw)); E['eyes_right'].append(g(R(-26,'Z')@tw)); E['eyes_up'].append(g(R(-20,'X')@tw)); E['eyes_down'].append(g(R(22,'X')@tw)); E['shock'].append(g(tw,1.22)+[0,-.004,.004])
        k=i*len(sph); FE+=[tuple(k+a for a in t_) for t_ in Fs]; mE+=[2 if pol[t_[1]]<.30 else 1 if pol[t_[1]]<.56 else 0 for t_ in Fs]
        half=sph[:(nv//2+1)*nu]; Fh=Fs[:nv//2*nu]; up_l=lambda a,k=1.10,rl=0.: c+((half@R(a,'X').T)@R(rl*sx,'Y').T@tw.T)*r*k; lw=c+((half*[1,1,-1])@R(30,'X').T@tw.T)*r*1.10
        k=sum(len(a) for a in Lk['b']); Lk['b']+=[up_l(-28),lw]; Lk['blink']+=[up_l(62),c+((half*[1,1,-1])@R(8,'X').T@tw.T)*r*1.10]; Lk['lid']+=[up_l(30),lw]; Lk['shock']+=[up_l(-62,1.2),c+((half*[1,1,-1])@R(52,'X').T@tw.T)*r*1.2]; Lk['angry']+=[up_l(12,1.1,24),lw]; FL+=[tuple(k+a for a in t_) for t_ in Fh]+[tuple(k+len(half)+a for a in t_[::-1]) for t_ in Fh]
    for nm,D,F_,mm_,mi in(('zeyes',E,FE,[wh,ir,pu],mE),('zlids',Lk,FL,lid,None)):
        D={k:np.concatenate(a) for k,a in D.items()}; Wt=np.zeros((len(D['b']),len(h.bones)),np.float32); Wt[:,h.bones.index('Head')]=1; o=h.skinned(nm,D['b'],F_,Wt,mm_,0,0); b0=D.pop('b'); keys(o,D)
        if mi: o.data.polygons.foreach_set('material_index',mi)
    h.zk=keys; h.sk_mouth=V(T([0,-.205,.275]).tolist()); h.nr=nr; return q0,q,f,nr
def shades(h):
    gold=GOLD(); lens=bpy.data.materials.new('ZLens'); lens.use_nodes=True; t=lens.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.03; g.inputs['Color'].default_value=(.95,.80,1,1); tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.16; u=N.new('ShaderNodeAttribute'); u.attribute_name='grad'; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(.97,.74,.80,1); e[1].color=(.62,.34,.74,1); L.new(u.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],tr.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    A=.088; Bz=.074; n=64; out=[]
    for j in range(n):      # the drop shape: flat on top, low towards the outside
        a=2*pi*j/n; c,s=math.cos(a),math.sin(a); r_=1/((abs(c)**2.5+abs(s)**2.5)**(1/2.5)); X=c*r_*A*(1-.10*max(0,-s)); Z=s*r_*Bz*(.80 if s>0 else 1.10); X+=.012*max(0,-s); out.append((X,Z))
    L_=[]; ends=[]; gp=[];gn=[]
    for sx in(-1,1):
        c=V(T(EYE*[sx,1,1]).tolist())+V((sx*.040,-.050,-.004)); nrm=V((sx*.42,-.90,.12)).normalized(); ex=V((0,0,1)).cross(nrm).normalized()*1.; ex=ex if ex.x*sx>0 else -ex; ez=ex.cross(nrm); ez=ez if ez.z>0 else -ez
        P=lambda X,Z,bul=0.:c+ex*X+ez*Z+nrm*bul
        ring=[P(X,Z) for X,Z in out]; vs=[tuple(P(0,0,.012))]+[tuple(P(X*k,Z*k,.012*(1-k*k))) for k in(.35,.7,1.) for X,Z in out]; fs=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in(0,1) for j in range(n)]
        me=bpy.data.meshes.new('lens'); me.from_pydata(vs,[],fs); me.shade_smooth(); me.materials.append(lens); o=link(bpy.data.objects.new('lens',me)); zz=np.array([0]+[Z*k for k in(.35,.7,1.) for X,Z in out]); me.attributes.new('grad','FLOAT','POINT').data.foreach_set('value',np.clip((zz+Bz)/(1.8*Bz),0,1).astype(np.float32)); o.visible_shadow=False; L_.append(o)
        import base; R=ring+ring[:3]; L_.append(base.tube([tuple(p) for p in R],.0050,gold,10)); 
        for j in range(0,n,2): X,Z=out[j]; gp.append(P(X*1.0,Z*1.0,.0055)); gn.append(nrm)
        ends.append((P(-A*.96,Bz*.42),P(-A*.80,Bz*.74),P(A*.98,Bz*.45),nrm,ex))
        a=ends[-1][2]; b=V(T([sx*.040,-.095,.352]).tolist()); L_.append(base.tube([tuple(a),tuple(a+V((sx*.012,.03,.0))),tuple(b.lerp(a,.4)+V((sx*.012,0,0))),tuple(b)],.0045,gold,8))
    for k,zz in((0,.0),(1,.008)): a,b=ends[0][k],ends[1][k]; m=(a+b)/2+V((0,-.012,zz)); L_.append(base.tube([tuple(a),tuple(a.lerp(m,.6)),tuple(m),tuple(b.lerp(m,.6)),tuple(b)],.0048,gold,10))
    L_.append(gems(gp,gn,.0062,gemmat()))
    # rigid() would lose the lens gradient, so build it by hand
    ob=h.rigid('Head',L_[:],'zshades'); 
    g_=ob.data.attributes.get('grad')
    if g_ is None: v=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',v); z=v.reshape(-1,3)[:,2]; zc=T(EYE)[2]; ob.data.attributes.new('grad','FLOAT','POINT').data.foreach_set('value',np.clip((z-zc+Bz)/(1.8*Bz),0,1).astype(np.float32))
    v=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); h.zk(ob,{'slip':v+np.array([0,-.058,-.080])}); return ob
def helmet(h,q,f,nr):
    """a gold helmet, stones round the brim, a tall striped plume, ears through the sides"""
    import base; gold=GOLD(); c=np.array([0,-.068,.3700]); rr=np.array([.057,.071,.064]); tilt=np.array(Matrix.Rotation(math.radians(9),3,'X')); n=72; k=16; P=[]
    def pt(a,u,ex=1.): p=np.array([math.cos(a)*math.cos(u),math.sin(a)*math.cos(u),math.sin(u)])*rr*ex; return T(c+tilt@p)
    prof=[(-.10,1.16),(-.05,1.17),(.0,1.04)]+[(x,1.) for x in np.linspace(.06,1.54,k)]
    for u,ex in prof:
        for j in range(n): a=2*pi*j/n; flute=1+.022*abs(math.sin(a*6))*(math.cos(u)**.5)*(ex==1.); P.append(tuple(pt(a,u,ex*flute)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; o=base.mesh('helm',P,F,gold); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.005; t.offset=0; L=[o]; ctr=T(c)
    G=[pt(2*pi*j/34,.015,1.07) for j in range(34)]; N=[p-ctr for p in G]; L.append(gems(G,N,.0100,gemmat())); G=[pt(2*pi*(j+.5)/17,.30,1.012) for j in range(17)]; L.append(gems(G,[p-ctr for p in G],.0115,gemmat('Amethyst',(.45,.10,.85))))
    b=pt(-pi/2,.30,1.03); L.append(prim('cyl',V(b.tolist()),(.062,.062,.014),gold,(pi/2-.35,0,0),.003,40)); L.append(gems([b+np.array([0,-.010,.004])],[(0,-1,.35)],.024,gemmat('Ruby',(.85,.02,.10)))); L.append(gems([b+np.array([.027*math.cos(a),-.009-.0*math.sin(a),.027*math.sin(a)*.95+.004]) for a in np.linspace(0,2*pi,15)[:-1]],[(0,-1,.35)]*14,.0052,gemmat()))
    for sx in(-1,1):      # little gold wings
        for i in range(5):
            a0=pt(0 if sx>0 else pi,.12+.10*i,1.02); d=np.array([sx*(.55-.05*i),.62-.06*i,.55+.10*i]); d/=np.linalg.norm(d); l=.135-.014*i; w=np.cross(d,[sx,0,0]); w/=np.linalg.norm(w); X=[]; 
            for u_ in np.linspace(0,1,8): wd=.0125*math.sin(pi*min(1,.18+u_*.82))**.7+.001; X+=[tuple(a0+d*l*u_+w*wd+np.array([sx*.010*u_*u_,0,0])),tuple(a0+d*l*u_-w*wd+np.array([sx*.010*u_*u_,0,0]))]
            o=base.mesh('wing',X,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(7)],gold); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.005; t.offset=0; L.append(o)
    h.rigid('Head',L,'zhelmet')
    r=np.random.default_rng(5); N_=5200; u=r.uniform(0,1,N_); a=-.12+u*2.45; P=np.zeros((N_,3)); D=np.zeros((N_,3))   # the plume, over the top from front to back
    for i in range(N_):
        p=c+tilt@(np.array([0,-math.cos(a[i]+.55),math.sin(a[i]+.55)])*rr*1.0); P[i]=T(p); D[i]=tilt@np.array([0,-math.cos(a[i]+.55)*.75,math.sin(a[i]+.55)+.15])
    D/=np.linalg.norm(D,axis=1,keepdims=True); P[:,0]+=r.normal(0,.011,N_); D[:,0]+=P[:,0]*7; D/=np.linalg.norm(D,axis=1,keepdims=True); st=(np.floor(u*13)%2)[:,None]; col=np.where(st>0,PUR*1.5,np.array([.88,.84,.80])); W=np.zeros((N_,len(h.bones)),np.float32); W[:,h.bones.index('Head')]=1
    tufts(h,'zplume',P,D,.155+.05*np.sin(u*pi),W,np.broadcast_to(col,(N_,3)),h.fur,.0032,.02,.09,6,1.)
    # the mane down the back of the neck
    k_=(np.abs(q[:,0])<.0045)&(nr[:,1]>.2)&(q[:,1]>-.05)&(q[:,2]<.375)&(q[:,2]>.215); I=np.nonzero(k_)[0]; i=r.choice(I,4200); P=T(q[i]+r.normal(0,.0016,(4200,3))); D=nr[i]+np.array([0,.2,.55]); D/=np.linalg.norm(D,axis=1,keepdims=True); hw=sst(.232,.300,q[i,2]-.30*(q[i,1]+.06)); W=np.zeros((4200,len(h.bones)),np.float32); W[:,h.bones.index('Head')]=hw; W[:,h.bones.index('Neck')]=1-hw; st=(np.floor((q[i,2]+.42*q[i,1])/.0095+.3)%2)[:,None]
    tufts(h,'zmane',P,D,.085,W,np.where(st>0,np.array([.012,.010,.012]),np.array([.80,.76,.70])),h.fur,.0028,.02,.10,7,1.)
# ------------------------------------------------------------------ coat
ARM=[(.195,-.022,.634),(.369,-.02,.435),(.514,-.232,.294)]
def coat_field():
    from skimage.measure import marching_cubes
    g=.0125; x=np.arange(0-.70,.7001,g); y=np.arange(-.50,.46,g); z=np.arange(-.66,.90,g); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]; AX_=np.abs(X)
    d=ell(X,Y,Z,(0,-.02,.42),(.285,.225,.36)); d=smin(d,ell(X,Y,Z,(0,-.01,.62),(.265,.175,.13)),.06)
    a,b,c=ARM; e=tuple(np.array(b)+(np.array(c)-np.array(b))*.90); d=smin(d,cone(AX_,Y,Z,a,b,.112,.102),.045); d=smin(d,cone(AX_,Y,Z,b,e,.102,.118),.03)
    u=np.clip((.32-Z)/.90,0,1); sk=np.sqrt((X/(.262+.115*u))**2+((Y+.015)/(.215+.105*u))**2); s=(sk-1)*(.215+.105*u); s=np.maximum(s,Z-.34); s=np.maximum(s,-.60-Z); d=smin(d,s,.05); inn=(sk-1)*(.215+.105*u)+.062; d=np.where(Z<.10,np.maximum(d,-inn),d)
    gap=.052+.075*np.clip((.45-Z)/.9,0,1)**1.0+.05*np.clip((Z-.45)/.25,0,1); d=np.maximum(d,-np.maximum(AX_-gap,Y+.03))
    cl=np.sqrt((np.sqrt((X/1.06)**2+(Y+.015)**2)-.168)**2+(Z-.715-.28*(Y+.02))**2)-.082; cl=np.maximum(cl,-np.maximum(AX_-.075,Y+.02)); d=smin(d,cl,.02); d=smin(d,cone(AX_,Y,Z,(.145,-.160,.650),(.128,-.245,.30),.072,.052),.02)       # the big shawl collar
    v,f,_,_=marching_cubes(d,0,spacing=(g,)*3); v+=np.array([x[0],y[0],z[0]]); return v,f[:,::-1] if True else f
def coat(h):
    p=CACHE+'zcoat.pkl'
    if not os.path.exists(p): pickle.dump(coat_field(),open(p,'wb'))
    v,f=pickle.load(open(p,'rb')); from scipy.spatial import cKDTree
    n=np.zeros_like(v); t=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); [np.add.at(n,f[:,i],t) for i in range(3)]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; k=np.argmax(v[:,1]+v[:,2]*.0)
    if n[k][1]<0: f=f[:,::-1]; n=-n
    B=to_blender(h.P[:13380]); D,I=cKDTree(B).query(v,k=12); w=1/(D+.02)**2; W=np.einsum('ij,ijk->ik',w,h.W[I]); 
    for b in('Head','Neck'): j=h.bones.index(b); W[:,h.bones.index('Spine2')]+=W[:,j]*.8; W[:,j]*=.2
    for i,b in enumerate(h.bones):
        if 'Hand' in b: S_='Left' if b.startswith('Left') else 'Right'; W[:,h.bones.index(S_+'ForeArm')]+=W[:,i]; W[:,i]=0
    W/=W.sum(1,keepdims=True); low=sst(.22,.02,v[:,2])*(np.abs(v[:,0])<.46)*(1-sst(.02,.10,np.abs(v[:,0])-(.262+.115*np.clip((.32-v[:,2])/.9,0,1)))); X=np.zeros_like(W); l=sst(-.16,.16,v[:,0]); a=.62*sst(.18,-.45,v[:,2]); X[:,h.bones.index('Hips')]=1-a; X[:,h.bones.index('LeftUpLeg')]=a*l; X[:,h.bones.index('RightUpLeg')]=a*(1-l); W=W*(1-low[:,None])+X*low[:,None]
    # what is collar, what is lining
    col_=((np.sqrt((np.sqrt((v[:,0]/1.06)**2+(v[:,1]+.015)**2)-.168)**2+(v[:,2]-.715-.28*(v[:,1]+.02))**2)<.092)&(v[:,2]>.60))|((np.abs(v[:,0])<.215)&(v[:,1]<-.165)&(v[:,2]>.26)&(v[:,2]<.72)&(np.abs(v[:,0])>.06)&(np.abs(np.abs(v[:,0])-.137)<.062)&(v[:,1]<-.20+.05*(v[:,2]>.5)))
    arm=np.abs(v[:,0])>.255
    def ph(P,col_,arm):
        A,Bb,C_=[np.array(q) for q in ARM]; ab=np.abs(P[:,0]); Pa=np.stack([ab,P[:,1],P[:,2]],1); s1=((Pa-A)@(Bb-A))/np.linalg.norm(Bb-A); s2=np.linalg.norm(Bb-A)+((Pa-Bb)@(C_-Bb))/np.linalg.norm(C_-Bb); s=np.where(s1<np.linalg.norm(Bb-A),s1,s2); wv=.022*np.sin(P[:,0]*17+1)+.018*np.sin(np.arctan2(P[:,1],P[:,0])*3)
        return np.where(arm,s/.092,(P[:,2]+wv)/.105)
    def colour(P,cl,arm): a=(np.floor(ph(P,cl,arm))%2)[:,None]; c=np.where(a>0,PUR,LAV); return np.where(cl[:,None],np.array([.86,.80,.90]),c)
    inside=sst(.0,.3,-(n[:,0]*v[:,0]*8+n[:,1]*(v[:,1]+.015)*8))*(v[:,2]<.10); m=furmat('ZCoat',.9); C0=colour(v,col_,arm)*.42; C0=np.where((inside>.4)[:,None],np.array([.75,.42,.06]),C0); o=h.skinned('zcoat',v,f.tolist(),W,m,0,0); setcol(o,C0)
    r=np.random.default_rng(2); NT=62000; keep=lambda c,nn:1.*~((c[:,2]<.09)&((nn[:,0]*c[:,0]+nn[:,1]*(c[:,1]+.015))<0)); P,N,i,b=sample(v,f,NT,r,keep); Wt=np.einsum('ni,nij->nj',b,W[f[i]]); cl=col_[f[i,0]]; ar=arm[f[i,0]]; co=colour(P,cl,ar); spots=cl&(np.sin(P[:,0]*70+3*np.sin(P[:,2]*40))*np.sin(P[:,2]*75+2*np.sin(P[:,0]*50))>.42); co[spots]=np.array([.03,.012,.05]); L=np.where(cl,.060,.050)
    tufts(h,'zcoatfur',P,N,L,Wt,co,h.fur,.0036,.50,.30,3,.75)
def bling(h):
    """the chain, the medallion and the rings"""
    gold=GOLD(); L=[]; n=46; pts=[]
    for i in range(n+1):
        a=2*pi*i/n; x=.150*math.sin(a); u=(1+math.cos(a))/2; z=.80-.44*u**1.15 if True else 0; y=.115-.36*sst(0,.55,u)-.035*u; pts.append(V((x*(1.12 if u<.6 else 1),float(y),z)))
    for i in range(n):
        c=(pts[i]+pts[i+1])/2; d=(pts[i+1]-pts[i]); bpy.ops.mesh.primitive_torus_add(major_radius=.0155,minor_radius=.0052,major_segments=18,minor_segments=8); o=bpy.context.object; o.data.materials.append(gold); o.data.shade_smooth(); out=V((c.x,c.y+.02,0)).normalized() if abs(c.x)+abs(c.y)>.01 else V((0,-1,0)); X=d.normalized(); Z=(out-X*out.dot(X)).normalized(); Z=Z if i%2 else X.cross(Z); Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4()@Matrix.Diagonal((1.35,.95,1,1)); M.translation=c; o.matrix_world=M; L.append(o)
    c=pts[0]+V((0,-.022,-.095)); R=.098; tl=.10; L.append(prim('cyl',c,(2*R,2*R,.018),gold,(pi/2+tl*0,0,0),.004,64)); a=np.linspace(0,2*pi,31)[:-1]; L.append(gems([c+V((R*.90*math.cos(q),-.010,R*.90*math.sin(q))) for q in a],[(0,-1,0)]*30,.0085,gemmat())); L.append(prim('cyl',c+V((0,-.0065,0)),(1.62*R,1.62*R,.010),mat('ZEnamel',(.10,.004,.22),.12,Coat_Weight=1.),(pi/2,0,0),.002,64))
    w=.050; q=[(-w+2*w*u,w*1.05) for u in np.linspace(0,1,8)]+[(w-2*w*u,w*1.05-2.1*w*u) for u in np.linspace(.12,.88,10)]+[(-w+2*w*u,-w*1.05) for u in np.linspace(0,1,8)]; L.append(gems([c+V((x,-.0125,z)) for x,z in q],[(0,-1,0)]*len(q),.0088,gemmat()))
    bpy.context.view_layer.update(); h.rigid('Spine2',L,'zchain')
    B=h.rig.data.bones
    for S_ in('Left','Right'):
        for k,fg in enumerate(('Index1','Middle1','Ring1')):
            b=B[f'{S_}Hand{fg}']; a,e=b.head_local,b.tail_local; d=(e-a).normalized(); p=a.lerp(e,.55); n_=(B[S_+'HandIndex1'].head_local-B[S_+'Hand'].head_local).cross(B[S_+'HandPinky1'].head_local-B[S_+'Hand'].head_local).normalized(); n_=n_ if n_.z>0 else -n_
            bpy.ops.mesh.primitive_torus_add(major_radius=.0112,minor_radius=.0032,major_segments=24,minor_segments=8); o=bpy.context.object; o.data.materials.append(gold); o.matrix_world=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); g=gems([p+n_*.0135],[n_],.0105,gemmat(*[('Diamond',(.93,.96,1.)),('Ruby',(.85,.02,.10)),('Emerald',(.02,.65,.20))][k])); bpy.context.view_layer.update(); h.rigid(f'{S_}Hand{fg}',[o,g],f'ring{S_}{k}')
def hands(h):
    """striped hide on the hands"""
    m=mat('ZHand',(1,1,1),.5,Sheen_Weight=.3); t=m.node_tree; N,L=t.nodes,t.links; ob=h.parts['body']; v=np.empty(len(ob.data.vertices)*3,np.float32); (ob.data.shape_keys.key_blocks[0].data if ob.data.shape_keys else ob.data.vertices).foreach_get('co',v); v=v.reshape(-1,3); A,B_=np.array(ARM[1]),np.array(ARM[2]); d=(B_-A)/np.linalg.norm(B_-A); s=((np.abs(v)*[1,0,0]+v*[0,1,1])-B_)@d; ob.data.attributes.new('ph','FLOAT','POINT').data.foreach_set('value',s.astype(np.float32))
    a=N.new('ShaderNodeAttribute'); a.attribute_name='ph'; q=N.new('ShaderNodeMath'); q.operation='PINGPONG'; q.inputs[1].default_value=.0145; L.new(a.outputs['Fac'],q.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.45; r.color_ramp.elements[0].color=(.015,.012,.014,1); r.color_ramp.elements[1].position=.55; r.color_ramp.elements[1].color=(.78,.74,.68,1); k=N.new('ShaderNodeMath'); k.operation='DIVIDE'; k.inputs[1].default_value=.0145; L.new(q.outputs[0],k.inputs[0]); L.new(k.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    ob.data.materials.clear(); ob.data.materials.append(m)
def zebra():
    hide=lambda s:to_blender(s.P)[:,2]>.735
    h=FO.Folk(dict(expressions=CR.EX,shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-averagemuscle-averageweight':.7,'macrodetails/universal-male-young-maxmuscle-averageweight':.3},skin='skin_young_caucasian_male.jpg',hide=hide,
        dress=[('outfit_male_elegantsuit01',cloth((.80,.50,.10),rough=.45,sheen=.6),None),('shoes_shoes01',cloth((.90,.88,.86),rough=.15),None)]))
    h.TALL=1.; h.fur=furmat('ZFur'); q0,q,f,nr=head(h); shades(h); helmet(h,q0,f,nr); coat(h); bling(h); hands(h); return h
# ------------------------------------------------------------------ the cane
def gorilla_field():
    from skimage.measure import marching_cubes
    g=.0022; x=np.arange(-.10,.1001,g); y=np.arange(-.13,.11,g); z=np.arange(-.10,.14,g); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]; A=np.abs(X)
    d=ell(X,Y,Z,(0,.015,.020),(.060,.072,.064)); d=smin(d,ell(X,Y,Z,(0,.022,.076),(.026,.056,.034)),.030)          # skull and the crest on top
    d=smin(d,cone(A,Y,Z,(.012,-.056,.034),(.044,-.046,.030),.0165,.014),.012)                                        # the heavy brow
    d=smin(d,ell(X,Y,Z,(0,-.056,-.030),(.040,.038,.032)),.022); d=smin(d,ell(X,Y,Z,(0,-.042,-.056),(.035,.034,.020)),.012)  # muzzle, jaw
    d=smin(d,cone(A,Y,Z,(.004,-.076,.010),(.016,-.088,-.008),.012,.0125),.008); d=smin(d,ell(A,Y,Z,(.064,.020,.012),(.012,.017,.021)),.006); d=smin(d,ell(A,Y,Z,(.042,-.022,-.022),(.022,.030,.032)),.02)
    d=np.maximum(d,-ell(A,Y,Z,(.0125,-.1005,-.010),(.0062,.010,.0050))); d=np.maximum(d,-ell(A,Y,Z,(.025,-.069,.015),(.0125,.013,.0088))); d=np.maximum(d,-np.maximum(np.abs(Z+.042-1.8*X**2)-.0016,Y+.055)); d=smin(d,cone(X,Y,Z,(0,.01,-.04),(0,.012,-.09),.026,.021),.02)
    v,f,_,_=marching_cubes(d,0,spacing=(g,)*3); return v+np.array([x[0],y[0],z[0]]),f
def cane(size=1.0):
    """held just under the gorilla; the shaft goes down along -Z for .92 m; the gorilla looks to -Y"""
    import base; p=CACHE+'gorilla.pkl'
    if not os.path.exists(p): pickle.dump(gorilla_field(),open(p,'wb'))
    v,f=pickle.load(open(p,'rb')); gold=GOLD(); e=base.empty('cane'); c=np.array([0,0,.115]); n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); flip=-1 if (n*(v[f].mean(1))).sum()<0 else 1; k=1.12
    L=[base.mesh('gorilla',v*k+c,f.tolist(),mat('GorSilver',(.62,.66,.75),.22,1.))]; r=np.random.default_rng(4)
    keep=lambda q,nn:1.*(np.linalg.norm(np.stack([np.abs(q[:,0])-.025,q[:,1]+.066,q[:,2]-.015],1),axis=1)>.0125)*(np.linalg.norm(np.stack([np.abs(q[:,0])-.0125,q[:,1]+.10,q[:,2]+.010],1),axis=1)>.009)*~((np.abs(q[:,2]+.042-1.8*q[:,0]**2)<.004)&(q[:,1]<-.05))*(q[:,2]>-.075)
    P,N,_,_=sample(v,f,16000,r,keep); I=[]; cell={}; sp=.0070
    for i,q in enumerate(P):
        g=tuple((q/sp).astype(int)); near=[j for a in(-1,0,1) for b in(-1,0,1) for d in(-1,0,1) for j in cell.get((g[0]+a,g[1]+b,g[2]+d),[])]
        if all(((P[j]-q)**2).sum()>sp*sp for j in near): cell.setdefault(g,[]).append(i); I.append(i)
    L.append(gems(P[I]*k+c+N[I]*flip*.0008,N[I]*flip+r.normal(0,.22,(len(I),3)),r.uniform(.0038,.0050,len(I)),gemmat())); L.append(gems([(s*.025*k,-.0665*k,.015*k+.115) for s in(-1,1)],[(s*.15,-1,0) for s in(-1,1)],.0095,mat('RubyEye',(1.,.02,.05),.05,.3,emit=1.2)))
    L.append(base.lathe([(.0,.032),(.030,.032),(.032,.022),(.026,.014),(.030,.006),(.022,.0)],gold,40)); L.append(base.lathe([(.0165,.004),(.0150,-.45),(.0125,-.86)],mat('CaneBlack',(.006,.004,.010),.08,Coat_Weight=1.),32)); L.append(base.lathe([(.0145,-.855),(.0165,-.862),(.0165,-.915),(.012,-.922),(.0,-.922)],gold,32)); L.append(base.lathe([(.0172,-.20),(.0186,-.205),(.0186,-.225),(.0170,-.23)],gold,32))
    for o in L: o.parent=e
    e.scale=(size,)*3; e['parts']=len(L); return e
