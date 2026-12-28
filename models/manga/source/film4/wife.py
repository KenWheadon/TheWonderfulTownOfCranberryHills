"""wife.py : Shrimp's wife for the page. In the film she is a smooth figure with thin noodles on it; here thick noodles are wound round her, so she keeps her head, neck, shoulders and sleeves and still reads as spaghetti.
wind(R) goes in a panel's `fn` while she sits. sag(R,...) is the moment she lets go, drop(R,...) her hat and pearls in the air over the pile."""
import bpy,math,numpy as np
from mathutils import Matrix,Vector as V
import spag,melt
RAD=.0072
def her(R): return next(x for x in R.tick if type(x).__name__=='Wife')
def skin(objs,n=60000,seed=1):
    """points on her and the way each one faces"""
    dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in objs:
        e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); M=np.array(e.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; f=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',f); P.append(v[f.reshape(-1,3)]); e.to_mesh_clear()
    T=np.concatenate(P); c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); a=np.linalg.norm(c,axis=1); rg=np.random.default_rng(seed); k=rg.choice(len(T),n,p=a/a.sum()); u,v=rg.random((2,n)); s=u+v>1; u[s],v[s]=1-u[s],1-v[s]; return T[k,0]+(T[k,1]-T[k,0])*u[:,None]+(T[k,2]-T[k,0])*v[:,None],c[k]/(a[k][:,None]+1e-12)
def wound(P,N,n,k,step,rg,rad,fall=.45):
    """lines that run round the figure and slowly down it, close to its skin"""
    from scipy.spatial import cKDTree
    tr=cKDTree(P); i=rg.choice(len(P),n); p=P[i].copy(); sg=np.where(rg.random(n)<.86,1.,-1.)[:,None]; tilt=fall+rg.normal(0,.22,(n,1)); d=np.zeros((n,3)); up=np.array([0,0,1.]); off=rad*rg.uniform(.2,1.7,(n,1)); A=[]
    for j in range(k):
        q,ix=tr.query(p,k=8); m=N[ix].mean(1); m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-9; c=P[ix].mean(1); A.append(c+m*off); r=np.cross(m,up)*sg; w=r-up*tilt+.35*np.stack([melt.wave(p,1.),melt.wave(p,2.),melt.wave(p,3.)],1)*.3; w-=m*(w*m).sum(1,keepdims=True); w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9; d=.55*d+.45*w; d-=m*(d*m).sum(1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; p=c+d*step
    return melt.smooth(np.stack(A,1),2)
def loose(P,N,n,k,rg,L=(.06,.20),low=.35):
    """ends that have come undone and hang"""
    f=np.nonzero((N[:,2]<-low))[0]; i=rg.choice(f,n); d=N[i]*.5+np.array([0,0,-1.])+rg.normal(0,.22,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); return melt.burst(P[i],d,k,rg.uniform(*L,n),rg,.022,.9,.0)
def figure(w):
    P=[]; O=[o for o in w.body if len(o.data.polygons)]; return O
def clear(w):
    for o in [w.s.o,w.s.core,w.s.cap,w.s.leaf]+[m[0] for m in w.s.meat]: o.animation_data_clear(); o.hide_render=True
def wind(R,n=950,k=30,rad=RAD,ends=46,seed=2,feel=True):
    w=her(R); clear(w); O=figure(w); big=[o for o in O if max(o.dimensions)>.0]; P,N=skin(big); rg=np.random.default_rng(seed); A=list(wound(P,N,n,k,rad*1.75,rg,rad)); T=melt.tubes(A,rad,'runner_wife',-.62); T+=melt.tubes(list(loose(P,N,ends,k,rg)),rad,'runner_ends',-.62); R.PT['w']=tuple(w.eye); R.PT['hat']=tuple(w.hat.matrix_world.translation); return w,P,N
def sag(R,cut=.98,fly=60,seed=3):
    """she lets go from the hem up: over `cut` she is still wound tight, under it the noodles hang loose and spill"""
    w,P,N=wind(R,n=1); 
    for o in bpy.data.objects:
        if o.name.startswith(('runner_wife','runner_ends')): o.hide_render=True
    rg=np.random.default_rng(seed); f=melt.below(cut,.10)
    for o in w.body: o.hide_render=False
    for o in list(w.body): melt.freeze(o,f)
    A=[a for a in wound(P,N,950,30,RAD*1.75,rg,RAD) if a[:,2].mean()>cut-.02]; melt.tubes(A,RAD,'runner_wife',-.62); Q=P[f(P)>-.02]; e=P[np.abs(f(P))<.05]
    B=list(melt.comb(Q,Q[rg.choice(len(Q),260)],34,.020,rg,.47,spread=.03)); s=e[rg.integers(0,len(e),fly)]; d=s-P.mean(0); d[:,2]*=.2; d/=np.linalg.norm(d,axis=1,keepdims=True); B+=list(melt.burst(s,d+rg.normal(0,.3,(fly,3)),34,rg.uniform(.15,.55,fly),rg,.05,1.1,.47)); melt.tubes(B,RAD*1.25,'runner_loose',-.62)
def drop(R,hat=(-.86,0,1.32),pearls=(-.84,-.02,1.08),rise=.42,rot=(.25,.35,.5),balls=()):
    """her hat and her pearls in the air over the pile"""
    w=her(R)
    for o,at,r in((w.hat,hat,rot),(w.p,pearls,(.5,-.35,0))):
        if at is None: continue
        o.matrix_world=Matrix.Translation(at)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Y')
    if hat: melt.mark(R,'h',(hat[0],hat[1],hat[2]+.03),.09,rise)
    if pearls: melt.mark(R,'p',pearls,.07,rise)
    for i,(x,y,z,r) in enumerate(balls): melt.meatball((x,y,z),r,i+2); melt.mark(R,i,(x,y,z),r,rise)
