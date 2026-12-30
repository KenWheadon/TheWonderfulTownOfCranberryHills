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
def calm(c,name,sig=14):
    """a man standing still trembles in the recording; slowed down and seen close, that is a twitch"""
    if name=='77_02' and not getattr(c,'calm',False):
        from scipy.ndimage import gaussian_filter1d as g
        c.D=g(c.D,sig,axis=0,mode='nearest'); c.P=g(c.P,sig,axis=0,mode='nearest'); c.calm=True
    return c
def clip(name):
    os.makedirs(CACHE,exist_ok=True); p=CACHE+name+'.pkl'
    if os.path.exists(p): return calm(pickle.load(open(p,'rb')),name)
    c=Clip(f'{CM}{int(name.split("_")[0]):03d}/{name}.bvh'); pickle.dump(c,open(p,'wb')); return calm(c,name)
