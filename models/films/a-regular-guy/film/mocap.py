"""Real motion capture (CMU library, BVH) for the project's MakeHuman/Mixamo rig.
Clip(path) reads a file. World axes: Z up, metres, the T-pose faces -Y (like the rig).
Clip.sample(t) -> (hips position, {joint: 3x3 world rotation relative to the T-pose})."""
import numpy as np, os, pickle
def _rot(ax,d):
    a=np.radians(d); c,s=np.cos(a),np.sin(a); o,z=np.ones_like(a),np.zeros_like(a)
    M={'X':[o,z,z,z,c,-s,z,s,c],'Y':[c,z,s,z,o,z,-s,z,c],'Z':[c,-s,z,s,c,z,z,z,o]}[ax]
    return np.stack(M,-1).reshape(a.shape+(3,3))
C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)   # y-up facing +z  ->  z-up facing -y
SCALE=.0254*2.2222                              # the BVH unit
class Clip:
    def __init__(s,path):
        L=open(path).read().split('MOTION')
        s.names=[];s.par=[];s.off=[];ch=[];st=[];skip=False
        for l in L[0].split('\n'):
            w=l.split()
            if not w: continue
            if w[0] in('ROOT','JOINT'): s.names.append(w[1]); s.par.append(st[-1] if st else -1); cur=len(s.names)-1
            elif w[0]=='End': skip=True
            elif w[0]=='{': st.append(-9 if skip else cur)
            elif w[0]=='}':
                if st.pop()==-9: skip=False
            elif w[0]=='OFFSET' and not skip: s.off.append([float(x) for x in w[1:4]])
            elif w[0]=='CHANNELS': ch.append(w[2:])
        body=L[1].strip().split('\n'); s.dt=float(body[1].split()[-1]); D=np.array(' '.join(body[2:]).split(),float).reshape(len(body)-2,-1)
        s.off=np.array(s.off); k=0; n=len(s.names); G=np.zeros((len(D),n,3,3)); P=np.zeros((len(D),n,3))
        for j in range(n):
            R=np.broadcast_to(np.eye(3),(len(D),3,3)); pos=None
            for i,c in enumerate(ch[j]):
                if c.endswith('position'): pos=np.zeros((len(D),3)) if pos is None else pos; pos[:,'XYZ'.index(c[0])]=D[:,k+i]
                else: R=R@_rot(c[0],D[:,k+i])
            k+=len(ch[j]); p=s.par[j]
            if p<0: G[:,j]=R; P[:,j]=pos
            else: G[:,j]=G[:,p]@R; P[:,j]=P[:,p]+np.einsum('nij,j->ni',G[:,p],s.off[j])
        ref=G[0].copy()              # frame 0 is the T-pose
        s.D=C@(G@np.transpose(ref,(0,2,1))[None])@C.T; s.P=P@C.T*SCALE; s.T=s.P[0]; s.D=s.D[1:]; s.P=s.P[1:]; s.n=len(s.D); s.len=(s.n-1)*s.dt; s.i={a:b for b,a in enumerate(s.names)}
        s.floor=np.percentile(s.P[:,[s.i['LeftToeBase'],s.i['RightToeBase']],2].min(1),2)
    def sample(s,t):
        f=min(max(t/s.dt,0),s.n-1.001); a=int(f); u=f-a; R=s.D[a]*(1-u)+s.D[a+1]*u; U,_,V=np.linalg.svd(R)
        return s.P[a]*(1-u)+s.P[a+1]*u, U@V
CM=os.path.expanduser('~/w/cmu/data/'); CACHE=os.path.expanduser('~/w/mocap/')
def clip(name):
    os.makedirs(CACHE,exist_ok=True); p=CACHE+name+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    c=Clip(f'{CM}{int(name.split("_")[0]):03d}/{name}.bvh'); pickle.dump(c,open(p,'wb')); return c
# ---------------------------------------------------------------- fashion walks: a wandering clip, straightened out so that it goes down a runway
WALK=dict(cat=('137_24',1.9,8.0),strut=('132_42',1.35,5.3),att=('104_44',2.4,8.8),stern=('104_28',.6,3.2),reg=('07_01',.1,2.3))
def straight(base,t0,t1):
    c=_raw(base); n=int((t1-t0)/c.dt); I=np.arange(n)+int(t0/c.dt); I=I[I<c.n]; P=c.P[I].copy(); D=c.D[I].copy(); k=max(3,int(.55/c.dt)); g=np.hanning(2*k+1); g/=g.sum(); sm=lambda x:np.convolve(np.pad(x,k,mode='edge'),g,'valid')
    f=np.einsum('nij,j->ni',D[:,0],np.array([0,-1.,0])); h=np.unwrap(np.arctan2(f[:,1],f[:,0]))+np.pi/2; h=sm(h); a=-h; R=np.zeros((len(I),3,3)); R[:,0,0]=R[:,1,1]=np.cos(a); R[:,0,1]=-np.sin(a); R[:,1,0]=np.sin(a); R[:,2,2]=1
    H=P[:,0].copy(); v=np.diff(H,axis=0,prepend=H[:1]); v=np.einsum('nij,nj->ni',R,v); q=np.cumsum(v,0); lat=q[:,0]-sm(sm(q[:,0])); N=np.stack([lat,q[:,1],H[:,2]],1)
    c2=object.__new__(Clip); c2.__dict__.update({x:y for x,y in c.__dict__.items() if x not in('P','D')}); off=P-H[:,None]*np.array([1,1,0]); c2.P=np.einsum('nij,npj->npi',R,off)+N[:,None]*np.array([1,1,0]); c2.D=np.einsum('nij,npjk->npik',R,D); c2.n=len(I); c2.len=(c2.n-1)*c2.dt; return c2
_raw=clip
def clip(name): return straight(*WALK[name]) if name in WALK else _raw(name)
