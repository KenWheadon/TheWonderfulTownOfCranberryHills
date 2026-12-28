"""Builds the unicorn once (mesh, weights, joints, gallop) and stores it in unicorn.npz.
Body and gallop: Mirada, ROME / 3 Dreams of Black (Apache-2.0). Head and neck sculpt: Poly Haven horse_head (CC0)."""
import bpy, numpy as np, math, os
from scipy.spatial import cKDTree
W='~/w/'
d=np.load(W+'t/horse.npz'); V=d['V'][1:]*.01; F=d['F'][:,:3]; C=d['C']; V=V.astype(float)
REST=13; R0=V[REST]
# joints in the rest frame (y, z in cm) for each side; side +1 = red set, -1 = blue set
J={'hindL':[(58,112),(55,80),(97,58),(84,17),(68,1)],'hindR':[(58,112),(68,80),(124,62),(138,18),(127,0)],
   'foreL':[(-52,105),(-55,82),(-103,72),(-94,34),(-81,23)],'foreR':[(-52,105),(-55,80),(-86,57),(-108,26),(-125,20)]}
B=['trunk','neck','head']; par={'trunk':None,'neck':'trunk','head':'neck'}
head={'trunk':(0,20,118),'neck':(0,-48,128),'head':(0,-100,160)}; tail={'trunk':(0,-40,118),'neck':(0,-100,160),'head':(0,-117,110)}
for leg,p in J.items():
    x=(1 if leg[-1]=='L' else -1)*13
    prev='trunk'
    for k in range(4):
        n=f'{leg}{k}'; B.append(n); par[n]=prev; prev=n
        head[n]=(x*(.7 if k==0 else 1),*p[k]); tail[n]=(x,*p[k+1])
H=np.array([head[b] for b in B])*.01; T=np.array([tail[b] for b in B])*.01
# initial labels: nearest bone segment, then refine by which bone's rigid motion explains the vertex best
def segd(P,a,b):
    ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); return np.linalg.norm(P-(a+t[:,None]*ab),axis=1)
def dists(P):
    D=np.stack([segd(P,H[i],T[i]) for i in range(len(B))],1)
    D[:,0]=np.minimum(D[:,0],segd(P,np.array([0,.75,1.18]),np.array([0,-.45,1.15])))-.16
    for i,b in enumerate(B):
        if b[-2:-1]=='L': D[P[:,0]<-.02,i]+=1
        if b[-2:-1]=='R': D[P[:,0]>.02,i]+=1
    return D
tailv=(R0[:,1]>.86)&(R0[:,2]>1.02)&((C[:,0]<.2)|(R0[:,1]>.95))
def kabsch(P,Q,w):
    w=w/w.sum(); a=w@P; b=w@Q; U,S,Vt=np.linalg.svd((P-a).T@((Q-b)*w[:,None])); D=np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])
    R=Vt.T@D@U.T; return R,b-R@a
D0=dists(R0); lab=D0.argmin(1); lab[tailv]=-1
for it in range(8):
    RT=[[kabsch(R0[lab==b],V[f][lab==b],np.ones((lab==b).sum())) for b in range(len(B))] for f in range(15)]
    err=np.zeros((len(R0),len(B)))
    for b in range(len(B)):
        for f in range(15): err[:,b]+=((R0@RT[f][b][0].T+RT[f][b][1]-V[f])**2).sum(1)/15
    err=np.sqrt(err); new=(err+.25*np.clip(D0,0,9)).argmin(1); new[tailv]=-1
    if (new==lab).all(): break
    lab=new
ok=~tailv; print('iterations',it,'rigid rms cm',100*np.sqrt((err[np.arange(len(lab)),lab][ok]**2).mean())); print({B[b]:int((lab==b).sum()) for b in range(len(B))})
# joints: the point carried the same way by a bone and its parent
for i,b in enumerate(B):
    if par[b] is None: continue
    p=B.index(par[b]); A=[];y=[]
    for f in range(15):
        A.append(RT[f][i][0]-RT[f][p][0]); y.append(RT[f][p][1]-RT[f][i][1])
    A=np.concatenate(A);y=np.concatenate(y); lam=.5; h=np.linalg.solve(A.T@A+lam*np.eye(3)*.5,A.T@y+lam*.5*H[i]); h[0]=H[i][0] if b not in('neck','head') else 0
    if b[:4]=='hind' and b[-1] in '01': h=H[i]*(1 if b[-1]=='0' else .6)+h*(0 if b[-1]=='0' else .4)
    print(b,(H[i]*100).round(),'->',(h*100).round()); H[i]=h
# the top leg bones carry too few points for a clean fit: aim them from hip to knee instead
def turn(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
for i,b in enumerate(B):
    if b[-1]!='0': continue
    for f in range(15):
        R,t=RT[f][0]; h=R@H[i]+t; R1,t1=RT[f][i+1]; k=R1@H[i+1]+t1
        q=R.T@(k-h); q[0]=(H[i+1]-H[i])[0]; RT[f][i]=(R@turn(H[i+1]-H[i],q),0)
# ---- high-resolution body
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mk(n,v,f):
    me=bpy.data.meshes.new(n); me.from_pydata(np.asarray(v).tolist(),[],[list(map(int,q)) for q in f]); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); return o
def ev(o):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.empty(len(e.vertices)*3); e.vertices.foreach_get('co',v); e.calc_loop_triangles(); f=np.empty(len(e.loop_triangles)*3,int); e.loop_triangles.foreach_get('vertices',f); return v.reshape(-1,3),f.reshape(-1,3)
HEADCUT=(lab==B.index('head'))
r=R0.copy(); 
# sink the old head and neck into the new neck; drop the old tail inside the rump
r[HEADCUT]=np.array([0,-.62,1.33])+(r[HEADCUT]-np.array([0,-1.05,1.4]))*.12
nk=lab==B.index('neck'); r[nk]=np.array([0,-.45,1.27])+(r[nk]-np.array([0,-.45,1.27]))*.62
r[tailv]=np.array([0,.78,1.18])+(r[tailv]-np.array([0,1.2,1.25]))*.02
o=mk('low',r,F); s=o.modifiers.new('s','SUBSURF'); s.levels=3; bv,bf=ev(o)
bpy.ops.import_scene.gltf(filepath=W+'dl/horse_head/horse_head.gltf'); g=[q for q in bpy.data.objects if q.type=='MESH' and q!=o][0]
gv,gf=ev(g); keep=(gv[gf][:,:,2]>.0605).all(1); gf=gf[keep]
SC,ANG=3.45,math.radians(27); base=np.array([0,.0,.17]); at=np.array([0,-.455,1.285])
ca,sa=math.cos(ANG),math.sin(ANG); RX=np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]])
def bust(p): return (np.asarray(p)-base)*SC@RX.T+at
k=np.clip((.185-gv[:,2])/.09,0,1)*np.clip((gv[:,1]+.095)/.04,.35,1); gv=gv.copy(); gv[:,0]*=1-.42*k; b2=np.clip((gv[:,1]-.045)/.03,0,1)*np.clip((.235-gv[:,2])/.05,0,1); gv[:,1]-=.024*b2
gw=bust(gv)
o1=mk('b',bv,bf); o2=mk('g',gw,gf); 
for q in(o1,o2):
    q.select_set(False)
bpy.ops.object.select_all(action='DESELECT'); o1.select_set(True); o2.select_set(True); bpy.context.view_layer.objects.active=o1; bpy.ops.object.join()
m=o1.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.0052; m.adaptivity=0
hv,hf=ev(o1); print('remesh',hv.shape)
# keep the outer shell only
from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import connected_components
e=np.concatenate([hf[:,[0,1]],hf[:,[1,2]],hf[:,[2,0]]]); G=csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(hv),)*2); G=((G+G.T)>0).astype(float)
nc,cc=connected_components(G); big=np.bincount(cc).argmax(); print('shells',np.sort(np.bincount(cc))[-4:])
# smooth: strongly at the join, gently on the body, not at all on the head sculpt
kb=cKDTree(gw[np.unique(gf)]); kl=cKDTree(bv); db=kb.query(hv)[0]; dl=kl.query(hv)[0]
inb=(hv-at)@RX/SC+base   # position in bust space
seam=np.clip(1-(inb[:,2]-.185)/.06,0,1); isb=db<dl; headish=np.clip((inb[:,2]-.17)/.05,0,1)*(db<.03)
lam=np.clip(np.where(db<.14,1.,.0)*np.where(dl<.14,1,0)*seam+.30*(1-headish),0,1)
rib=np.clip((hv[:,1]+.62)/.1,0,1)*np.clip((.75-hv[:,1])/.15,0,1)*np.clip((hv[:,2]-.66)/.1,0,1)*(1-headish); lam=np.maximum(lam,rib)
deg=np.asarray(G.sum(1)).ravel(); 
for it in range(330):
    k=lam if it<300 else lam*.4; hv=hv+(k*.6)[:,None]*(G@hv/deg[:,None]-hv)
o3=mk('h',hv,hf[cc[hf[:,0]]==big]); m=o3.modifiers.new('d','DECIMATE'); m.ratio=.13; dv,df=ev(o3)
used=np.unique(df); rm=np.full(len(dv),-1); rm[used]=np.arange(len(used)); dv=dv[used]; df=rm[df]; print('final',dv.shape,df.shape)
# ---- weights
def soft(P,lowlab,k=6):
    t=cKDTree(R0[ok]); D,I=t.query(P,k=k); w=1/(D+.012)**2.0; X=np.zeros((len(P),len(B)))
    for j in range(k): np.add.at(X,(np.arange(len(P)),lowlab[ok][I[:,j]]),w[:,j])
    return X/X.sum(1,keepdims=True)
X=soft(dv,lab); inb=(dv-at)@RX/SC+base; isbust=np.clip((inb[:,2]-.10)/.08,0,1)*np.clip((.13-inb[:,1])/.02,0,1)*(dv[:,1]<-.2)
hw=np.clip((-.045-inb[:,1])/.055,0,1)*np.clip((inb[:,2]-.235)/.035,0,1); hw=hw*hw*(3-2*hw); hw[(inb[:,1]<-.105)&(inb[:,2]>.262)]=1
nw=np.clip((inb[:,2]-.12)/.14,0,1); nw=nw*nw*(3-2*nw)
Y=np.zeros_like(X); Y[:,2]=hw; Y[:,1]=(1-hw)*nw; Y[:,0]=(1-hw)*(1-nw)
X[:,1:3]*=0; X/=np.maximum(X.sum(1,keepdims=True),1e-9); X=X*(1-isbust[:,None])+Y*isbust[:,None]
e=np.concatenate([df[:,[0,1]],df[:,[1,2]],df[:,[2,0]]]); G=csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(dv),)*2); G=((G+G.T)>0).astype(float); G=G.multiply(1/np.asarray(G.sum(1)))
hs=np.clip((inb[:,2]-.25)/.05,0,1)*isbust
for _ in range(45): X=X*(1-.6*(1-hs[:,None]))+.6*(1-hs[:,None])*(G@X)
X/=X.sum(1,keepdims=True)
Rg=np.array([[RT[f][b][0] for b in range(len(B))] for f in range(15)]); 
tr=np.array([RT[f][0][0]@H[0]+RT[f][0][1] for f in range(15)])
np.savez(os.path.dirname(os.path.abspath(__file__))+'/unicorn.npz',v=dv,f=df,W=X,H=H,T=T,B=np.array(B),P=np.array([-1 if par[b] is None else B.index(par[b]) for b in B]),R=Rg,root=tr,inb=inb,bust=np.array([SC,ANG]),bbase=base,bat=at)
