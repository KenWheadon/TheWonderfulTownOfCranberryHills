import bpy, numpy as np, math
from mathutils import Vector, Quaternion
def cap(a,b,r): return ('cap',np.array(a,float),np.array(b,float),r)
def box(c,h,R=None,r=.004): return ('box',np.array(c,float),np.array(h,float),np.eye(3) if R is None else np.array(R),r)
def torus(c,R,ra,r): return ('tor',np.array(c,float),np.array(R,float),ra,r)
def plane(z): return ('pl',z)
def push(P,c,rad):
    "returns displacement moving points out of the collider"
    if c[0]=='pl': d=np.zeros_like(P); d[...,2]=np.maximum(0,c[1]+rad-P[...,2]); return d
    if c[0]=='cap':
        _,a,b,r=c; ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab+1e-12),0,1); v=P-(a+t[...,None]*ab)
    elif c[0]=='tor':
        _,o,R,ra,r=c; q=(P-o)@R; xy=q[...,:2]; l=np.linalg.norm(xy,axis=-1,keepdims=True)+1e-9; near=np.concatenate([xy/l*ra,np.zeros_like(l)],-1); v=(q-near)@R.T
    else:
        _,o,h,R,r=c; q=(P-o)@R; cl=np.clip(q,-h,h); v=q-cl; ins=(np.abs(q)<h).all(-1)
        if ins.any():
            m=h-np.abs(q[ins]); k=m.argmin(1); vv=np.zeros_like(m); i=np.arange(len(k)); vv[i,k]=np.sign(q[ins][i,k])*(m[i,k]+r+rad); d=np.zeros_like(P); d[ins]=vv@R.T
        l=np.linalg.norm(v,axis=-1,keepdims=True); o2=np.where(l>1e-7,v/(l+1e-9)*np.maximum(0,r+rad-l),0)@R.T
        return o2+d if ins.any() else o2
    l=np.linalg.norm(v,axis=-1,keepdims=True)+1e-9; return v/l*np.maximum(0,r+rad-l)
class Noodles:
    def __init__(s,n=38,pts=22,rad=.0031,seed=0,lmin=.24,lmax=.38):
        r=np.random.default_rng(seed); s.n,s.k,s.rad=n,pts,rad; s.L=r.uniform(lmin,lmax,n)/(pts-1)
        a=r.uniform(0,2*np.pi,n); q=np.sqrt(r.uniform(0,1,n)); s.off=np.c_[np.cos(a)*q*.027,np.sin(a)*q*.019]; s.sp=r.normal(0,1,(n,2))*.35; s.curl=r.uniform(0,6.28,(n,2)); s.P=None; s.r=r; s.hist=[]; s.free=0
    def roots(s,o,x,y,d):
        "first four points ride with the wrist: o wrist, d along the forearm, x/y across"
        o,x,y,d=[np.array(v,float) for v in(o,x,y,d)]; base=o-d*.035+s.off[:,:1]*x+s.off[:,1:]*y; out=[base]
        dr=d+(s.off[:,:1]*x+s.off[:,1:]*y)*5+s.sp[:,:1]*x*.35+s.sp[:,1:]*y*.35; dr/=np.linalg.norm(dr,axis=1)[:,None]
        for i in range(1,5): out.append(out[-1]+(d if i<3 else dr)*s.L[:,None])
        return np.stack(out,1)
    def init(s,fr):
        R=s.roots(*fr); s.P=np.zeros((s.n,s.k,3)); s.P[:,:5]=R; d=R[:,4]-R[:,3]
        for i in range(5,s.k): 
            d=d*.75+np.array([0,0,-.3])*s.L[:,None]; d=d/np.linalg.norm(d,axis=1)[:,None]*s.L[:,None]; s.P[:,i]=s.P[:,i-1]+d
        s.V=np.zeros_like(s.P)
    def step(s,fr,cols,sub=8,it=10,dt=1/24,grav=(0,0,-9.8),fric=.5,damp=.985,wind=None,fr0=None):
        h=dt/sub; R1=s.roots(*fr) if fr is not None else None; R0=s.P[:,:5].copy(); inv=np.ones((s.n,s.k,1)); inv[:,:5]=0 if fr is not None else 1; L=s.L[:,None,None]
        for q in range(sub):
            s.V=(s.V+np.array(grav)*h)*damp; old=s.P.copy(); s.P=s.P+s.V*h
            if R1 is not None: s.P[:,:5]=R0+(R1-R0)*(q+1)/sub
            for i in range(it):
                for par in(0,1):
                    a=s.P[:,par:-1:2]; b=s.P[:,par+1::2]; wa=inv[:,par:-1:2]; wb=inv[:,par+1::2]; m=min(a.shape[1],b.shape[1]); a,b,wa,wb=a[:,:m],b[:,:m],wa[:,:m],wb[:,:m]
                    d=b-a; l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; c=d/l*(l-L)/(wa+wb+1e-6); a+=c*wa; b-=c*wb
                # slight stiffness so it bends like cooked pasta
                a=s.P[:,:-2]; b=s.P[:,2:]; d=b-a; l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; t=np.minimum(0,l-1.86*L)*.25*d/l; s.P[:,:-2]+=t*inv[:,:-2]; s.P[:,2:]-=t*inv[:,2:]
                if i%3==2 or i==it-1:
                    for c in cols: D=push(s.P,c,s.rad); s.P+=D*inv; hit=np.abs(D).sum(-1,keepdims=True)>0; s.P-=np.where(hit,(s.P-old)*fric*.25,0)*inv
            # cheap crowding: keep strands from collapsing into one line
            Q=s.P.reshape(-1,3); j=s.r.permutation(s.n)
            d=s.P-s.P[j]; l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9; s.P+=d/l*np.maximum(0,2*s.rad-l)*.4*inv
            s.V=np.clip((s.P-old)/h,-6,6)
        s.hist.append(s.P.astype('f4').copy()); return s.P
SIDE=7
def tubes(P,rad):
    n,k,_=P.shape; T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=-1,keepdims=True)+1e-9
    u=np.cross(T,np.array([.31,.52,.79])); u/=np.linalg.norm(u,axis=-1,keepdims=True)+1e-9; w=np.cross(T,u); a=np.arange(SIDE)*2*np.pi/SIDE
    R=np.full(k,rad); R[-1]*=.45; R=R[None,:,None,None]
    return (P[:,:,None]+(u[:,:,None]*np.cos(a)[None,None,:,None]+w[:,:,None]*np.sin(a)[None,None,:,None])*R).reshape(-1,3)
def smooth(P):
    "Catmull-Rom x2"
    p=np.concatenate([2*P[:,:1]-P[:,1:2],P,2*P[:,-1:]-P[:,-2:-1]],1); m=(-p[:,:-3]+9*p[:,1:-2]+9*p[:,2:-1]-p[:,3:])/16; o=np.zeros((P.shape[0],2*P.shape[1]-1,3)); o[:,::2]=P; o[:,1::2]=m; return o
def pasta():
    m=bpy.data.materials.get('pasta')
    if m: return m
    m=bpy.data.materials.new('pasta'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); at=N('ShaderNodeAttribute'); at.attribute_name='sauce'; r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].color=(.80,.50,.17,1); e[0].position=.45; e[1].color=(.42,.035,.008,1); e[1].position=.62; L(at.outputs['Fac'],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); I=b.inputs; I['Roughness'].default_value=.32; I['Subsurface Weight'].default_value=.25; I['Subsurface Radius'].default_value=(1,.6,.25); I['Subsurface Scale'].default_value=.004; I['Coat Weight'].default_value=.5; I['Coat Roughness'].default_value=.12; return m
def make_obj(nd,name,coll):
    k=2*nd.k-1; n=nd.n; S=SIDE; f=[]
    for s in range(n):
        b=s*k*S
        for i in range(k-1):
            for j in range(S): f.append((b+i*S+j,b+i*S+(j+1)%S,b+(i+1)*S+(j+1)%S,b+(i+1)*S+j))
        f.append(tuple(b+(k-1)*S+j for j in range(S))); f.append(tuple(b+j for j in range(S))[::-1])
    me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((n*k*S,3)).tolist(),[],f); me.shade_smooth(); a=me.attributes.new('sauce','FLOAT','POINT')
    r=np.random.default_rng(n); ph=r.uniform(0,6.28,(n,3)); t=np.linspace(0,1,k); v=np.stack([.5+.30*np.sin(t*9+ph[i,0])*np.sin(t*4+ph[i,1])+(.22 if r.random()<.22 else -.12)+.35*np.exp(-t*9) for i in range(n)]); a.data.foreach_set('value',np.repeat(v.reshape(-1),S).astype('f'))
    o=bpy.data.objects.new(name,me); coll.objects.link(o); me.materials.append(pasta()); return o
def set_obj(o,P,rad): o.data.vertices.foreach_set('co',tubes(smooth(P.astype(float)),rad).astype('f').reshape(-1)); o.data.update()
