"""The rug Leviathan: the Cheeto Clown from the waist up, thirteen times life size, on a sea serpent's body shingled with rugs, with a hood and tentacles of rugs."""
import bpy, bmesh, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, cast as CA, street as ST, rider as RD
from base import link, mat
from motion import smooth, curve
V=Vector
RUGS=(('persian',ST.PERSIAN,7),('teal',ST.TEAL,8),('plum',ST.PLUM,9),('cream',ST.CREAM,10))
def rug_mats():
    L=[bpy.data.materials.get('Rug_'+n) or ST.rug_mat(n,c,s) for n,c,s in RUGS]; f=bpy.data.materials.get('RugFringe') or mat('RugFringe',(.74,.62,.40),.9); return L+[f]
def mesh_uv(name,co,F,UV,MI,mats,smooth_=True):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(co).tolist(),[],F); u=me.uv_layers.new()
    lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); u.data.foreach_set('uv',np.asarray(UV,np.float32)[lv].ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',np.asarray(MI,np.int32)); me.polygons.foreach_set('use_smooth',[smooth_]*len(F)); return link(bpy.data.objects.new(name,me))
def spline(P,n=24):
    P=np.asarray([tuple(p) for p in P],float); e=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(len(P)-1):
        a,b,c,d=e[i:i+4]; u=np.linspace(0,1,n,endpoint=False)[:,None]; o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    return np.vstack(o+[P[-1:]])
def frames(P,S,f0):
    """points, tangents and carried normals at arc lengths S (extrapolated at both ends)"""
    seg=np.linalg.norm(np.diff(P,axis=0),axis=1); a=np.r_[0,np.cumsum(seg)]; C=np.stack([np.interp(S,a,P[:,k]) for k in range(3)],1)
    t0=(P[1]-P[0])/max(seg[0],1e-6); lo=S<0; C[lo]=P[0]+t0*S[lo][:,None]; t1=(P[-1]-P[-2])/max(seg[-1],1e-6); hi=S>a[-1]; C[hi]=P[-1]+t1*(S[hi]-a[-1])[:,None]
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.empty_like(T); n=np.asarray(f0,float)
    for i in range(len(S)): n=n-T[i]*n.dot(T[i]); n/=np.linalg.norm(n)+1e-9; N[i]=n
    return C,T,N,np.cross(T,N)
NU,NV,NF=10,7,22      # panel: across, along, tassels
class Shingles:
    """the serpent's body: rings of overlapping rugs. at(P,f0,t) gives every vertex for a path P that starts at the waist"""
    def __init__(s,L=105.,R=3.55,step=2.9,plen=5.0,n=6,seed=3):
        r=random.Random(seed); s.pan=[]; F=[];UV=[];MI=[]; k=0; s.L=L; s.R0=R
        for i in range(int((L+3)/step)):
            for j in range(n): s.pan.append((-3.+i*step+r.uniform(-.25,.25),(j+.5*(i%2))/n*2*math.pi+r.uniform(-.06,.06),r.uniform(0,6.28),r.uniform(.9,1.12),r.random()))
        for q in range(len(s.pan)):
            m=r.randrange(4); b=q*((NU+1)*(NV+1)+NF*3); UV+=[(v/NV,u/NU) for v in range(NV+1) for u in range(NU+1)]+[(0,0)]*(NF*3)
            F+=[(b+v*(NU+1)+u,b+v*(NU+1)+u+1,b+(v+1)*(NU+1)+u+1,b+(v+1)*(NU+1)+u) for v in range(NV) for u in range(NU)]; MI+=[m]*(NU*NV); c=b+(NU+1)*(NV+1); F+=[(c+3*x,c+3*x+1,c+3*x+2) for x in range(NF)]; MI+=[4]*NF
        s.F,s.UV,s.MI=F,UV,MI; s.n=n; s.plen=plen; A=np.array(s.pan); s.s0,s.a0,s.ph,s.sc,s.rnd=A.T
    def rad(s,S): x=np.clip(S/s.L,0,1); return s.R0*(np.clip(.80+.30*np.clip(S/7,0,1),0,1.1))*(1-x**2.2*.90)
    def at(s,P,f0,t,loose=None):
        G=np.arange(-4,s.L+8,.35); C,T,N,B=frames(P,G,f0); u=np.linspace(-.5,.5,NU+1); v=np.linspace(0,1,NV+1); S=s.s0[:,None]+v[None]*s.plen*s.sc[:,None]; R=s.rad(s.s0)[:,None]; w=2*math.pi/s.n*1.22
        lift=.10+.10*s.rnd[:,None]+.75*v[None]**2.2*(R/3.5); I=lambda A:np.stack([np.interp(S,G,A[:,k]) for k in range(3)],-1)
        c,n,b=I(C),I(N),I(B); a=s.a0[:,None,None]+u[None,None]*w; rr=(R+lift)[:,:,None]+(.13*np.sin(u*17+s.ph[:,None,None]+t*2.)*v[None,:,None]+.10*np.sin(t*3.1+s.ph[:,None,None]+u*5)*v[None,:,None]**2)*(R[:,:,None]/3.5)
        X=c[:,:,None]+n[:,:,None]*(np.cos(a)*rr)[...,None]+b[:,:,None]*(np.sin(a)*rr)[...,None]      # panels, along, across, xyz
        e=X[:,-1]; g=e-X[:,-2]; g/=np.linalg.norm(g,axis=2,keepdims=True)+1e-9; x=(np.arange(NF)+.5)/NF*NU; i=np.floor(x).astype(int); f=(x-i)[None,:,None]; p=e[:,i]*(1-f)+e[:,i+1]*f; q=g[:,i]; wd=(e[:,1:]-e[:,:-1])[:,i]*.17*(NU/10); tip=p+q*(.62*(R[:,:,None]/3.5+.2)); fr=np.stack([p-wd,p+wd,tip],2).reshape(len(X),-1,3)
        Y=np.concatenate([X.reshape(len(X),-1,3),fr],1)
        if loose is not None: Y=loose(s,Y,t)
        Y[...,2]=np.maximum(Y[...,2],.06); return Y.reshape(-1,3)
    def make(s,co): return mesh_uv('serpent',co,s.F,s.UV,s.MI,rug_mats())
class Arms:
    """tentacles: long rolled rugs"""
    N,J=34,12
    def __init__(s,k=8,R=1.05,seed=2):
        s.k,s.R=k,R; s.F=[];s.UV=[];s.MI=[]
        for i in range(k):
            b=len(s.UV); s.UV+=[(n/s.N*2.+.13*i,j/s.J) for n in range(s.N+1) for j in range(s.J+1)]; s.F+=[(b+n*(s.J+1)+j,b+n*(s.J+1)+j+1,b+(n+1)*(s.J+1)+j+1,b+(n+1)*(s.J+1)+j) for n in range(s.N) for j in range(s.J)]; s.MI+=[(i*3+1)%4]*(s.N*s.J); b=len(s.UV); s.UV+=[(0,0)]*36; s.F+=[(b+3*x,b+3*x+1,b+3*x+2) for x in range(12)]; s.MI+=[4]*12
    def at(s,paths):
        o=[]
        for P in paths:
            Q=spline(P,12); L=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(); C,T,N,B=frames(Q,np.linspace(0,L,s.N+1),(.3,-1,.2)); u=np.linspace(0,1,s.N+1); r=s.R*(1-.66*u)+.05*np.sin(u*60); a=np.linspace(0,2*math.pi,s.J+1); X=C[:,None]+(N[:,None]*np.cos(a)[None,:,None]+B[:,None]*np.sin(a)[None,:,None])*r[:,None,None]; o.append(X.reshape(-1,3))
            aa=np.arange(12)/12*2*math.pi; d=N[-1]*np.cos(aa)[:,None]+B[-1]*np.sin(aa)[:,None]; e=-N[-1]*np.sin(aa)[:,None]+B[-1]*np.cos(aa)[:,None]; p=C[-1]+d*r[-1]; o.append(np.stack([p-e*.09,p+e*.09,p+T[-1]*1.0+d*.28],1).reshape(-1,3))
        X=np.vstack(o); X[:,2]=np.maximum(X[:,2],.05); return X
    def make(s,co): return mesh_uv('tentacles',co,s.F,s.UV,s.MI,rug_mats())
def hood(h):
    """rugs standing out behind the head like a cobra's hood"""
    nk=h.rig.data.bones['Neck'].head_local; c=np.array([0,nk.y+.055,nk.z+.03]); r=random.Random(6); co=[];F=[];UV=[];MI=[]; nu,nv=8,12
    for lay,(cnt,L,W,off) in enumerate(((13,.70,.235,.05),(12,.52,.22,.0))):
        for i in range(cnt):
            a=math.radians(-38+256*(i+(.0 if lay==0 else .5))/(cnt-(1 if lay==0 else 0))); d=np.array([math.cos(a),0,math.sin(a)]); e=np.array([-math.sin(a),0,math.cos(a)]); b=len(co); l=L*r.uniform(.92,1.08); tw=r.uniform(-.25,.25)
            for v in range(nv+1):
                for u in range(nu+1):
                    y=v/nv; x=u/nu-.5; w=W*(.35+.65*min(1,y*1.5)); p=c+d*(.06+l*y)+e*(x*w); p[1]+=off+.10*y-.16*y*y*(1 if lay else .7)+.030*math.cos(x*5)*y+tw*x*w+.010*math.sin(y*13+i); co.append(p); UV.append((y,u/nu))
            q=lambda v,u:b+v*(nu+1)+u; F+=[(q(v,u),q(v,u+1),q(v+1,u+1),q(v+1,u)) for v in range(nv) for u in range(nu)]; MI+=[(i+lay*2)%4]*(nu*nv); k=len(co); tip=[np.array(co[q(nv,u)]) for u in range(nu+1)]
            for z in range(14): x=(z+.5)/14*nu; j=int(x); p=tip[j]+(tip[j+1]-tip[j])*(x-j); dx=(tip[j+1]-tip[j])*.2; co+=[p-dx,p+dx,p+d*.055]; UV+=[(0,0)]*3; F.append((k+3*z,k+3*z+1,k+3*z+2)); MI.append(4)
    o=mesh_uv('hood',co,F,UV,MI,rug_mats()); h.weld('hood',o,'Spine2')
def strip_legs(h):
    b=h.rig.data.bones; hz=b['Hips'].head_local.z
    for n in [k for k in h.parts if k.startswith(('shoe','sole'))]: bpy.data.objects.remove(h.parts.pop(n))
    for n in('body','outfit'):
        o=h.parts[n]; g={x.index:x.name for x in o.vertex_groups}; kill=[sum(q.weight for q in v.groups if any(k in g[q.group] for k in('UpLeg','Leg','Foot','Toe')))>.55 for v in o.data.vertices]; bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i,k in enumerate(kill) if k],context='VERTS'); bm.to_mesh(o.data); bm.free()
class Levi:
    def __init__(s,K=13.,body=True,arms=8,light=True):
        s.K=K; h=s.h=CA.clown(light); strip_legs(h); hood(h); s.hips=h.rig.data.bones['Hips'].head_local.copy(); s.hips.z-=h.ground;  s.E=base.empty('levi'); h.rig.parent=s.E
        m=h.parts['eyes'].data.materials[0]; p=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
        c=p.inputs['Base Color']; 
        if c.is_linked:
            mx=m.node_tree.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(1,.50,.10,1); m.node_tree.links.new(c.links[0].from_socket,mx.inputs[6]); m.node_tree.links.new(mx.outputs[2],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=2.2; m.cycles.emission_sampling='NONE'
        s.body=Shingles() if body else None; s.arms=Arms(arms) if arms else None
    def frame(s,W,yaw=0,lean=0,roll=0,k=None):
        """waist at W (world), facing -Y turned by yaw, whole torso leaning forward by lean"""
        return Matrix.Translation(W)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(lean),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Scale(k or s.K,4)@Matrix.Translation(-V((s.hips.x,s.hips.y,s.hips.z)))
    def tail(s,E,t,ph=0.,sway=5.,dirn=(0,1),end=None):
        """default path: out of the waist, down to the street, then away in humps"""
        w=E@s.hips; R=E.to_3x3().normalized(); up=R@V((0,0,1)); bk=V((dirn[0],dirn[1],0)); sd=V((-bk.y,bk.x,0)); h=w.z; P=[w,w-up*min(4,h*.3)]
        if h>8: b=math.sin(t*.9+ph); P+=[w-up*(h*.42)+bk*2.2+sd*(3.2+.8*b),V((w.x,w.y,0))+bk*1.-sd*(3.+.8*b)+V((0,0,max(4.2,h*.22)))]
        g=V((w.x,w.y,0))+bk*(7 if h>8 else 6); 
        for k in range(12): x=k*8.; a=.55*k-t*1.15+ph; P.append(g+bk*x+sd*(sway*math.sin(a)*min(1,.25+k*.3))+V((0,0,3.3+4.6*max(0,math.sin(a*.9+1.2))**2*min(1,k*.4))))
        return spline(P,14)
    def wave(s,E,t,i,n):
        """tentacle i swaying behind the shoulders"""
        sx=1 if i%2 else -1; j=i//2; root=E@V((sx*.10,s.hips.y+.10,s.hips.z+.22+.07*j)); R=E.to_3x3().normalized(); a=math.radians(12+34*j); d=R@V((sx*math.cos(a),.25,math.sin(a))); u=R@V((0,0,1)); sd=R@V((sx,0,0)); L=(17-1.2*j)*s.K/13; w=lambda q:math.sin(t*1.7+i*1.9-q*2.4); P=[root]
        for q in(.25,.5,.75,1.): P.append(root+d*(L*q)+u*(2.6*w(q)*q*s.K/13+3.*q*q*(1 if j else .4))+sd*(1.8*math.cos(t*1.3+i-q*2)*q)+R@V((0,-1,0))*(4.5*q*q*(.6+.4*w(q+.3))))
        return P
def curl_fist(g=78): return g
