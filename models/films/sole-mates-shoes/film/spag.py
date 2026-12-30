"""Shot things turn to spaghetti. Spag(objects or points, at, t0) : the victim stands for a moment as itself, made of noodles, then slumps into a pile with sauce and meatballs.
Call .tick(t) before every picture. .top(t) is the height of the pile, so a hat can land on it."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat
import food as FD
V=Vector; pi=math.pi; G=9.8
def pasta():
    m=bpy.data.materials.get('Pasta')
    if m: return m
    m=mat('Pasta',(.88,.60,.22),.30,Coat_Weight=.45,Coat_Roughness=.12,Subsurface_Weight=.25,Subsurface_Scale=.006); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='sauce'; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=4; L.new(g.outputs['Position'],n.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(n.outputs[0],s.inputs[0]); s.inputs[1].default_value=1.; L.new(a.outputs['Fac'],s.inputs[2]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.74; r.inputs[2].default_value=.98; L.new(s.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=(.90,.62,.24,1); x.inputs[7].default_value=(.66,.075,.012,1); L.new(x.outputs[2],p.inputs['Base Color']); return m
SAUCE=lambda:FD.noisy('Sauce',[(.3,(.36,.020,.006)),(.55,(.56,.040,.010)),(.75,(.72,.12,.025))],22,.22,.55,.004,Coat_Weight=.7,Coat_Roughness=.08,Subsurface_Weight=.1,Subsurface_Scale=.01)
BASIL=lambda:mat('Basil',(.07,.26,.03),.4,Subsurface_Weight=.2,Subsurface_Scale=.004)
def surface(objs,n=26000,seed=1):
    """points spread over the skins of objects as they are now (world space)"""
    dg=bpy.context.evaluated_depsgraph_get(); P=[];w=[]; rg=np.random.default_rng(seed)
    for o in objs:
        if o.type not in('MESH','CURVE','FONT'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); nv=len(me.vertices)
        if not nv or not len(me.polygons): e.to_mesh_clear(); continue
        me.calc_loop_triangles(); v=np.empty(nv*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(e.matrix_world); v=v@M[:3,:3].T+M[:3,3]; f=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',f); P.append(v[f.reshape(-1,3)]); e.to_mesh_clear()
    T=np.concatenate(P); a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); k=rg.choice(len(T),n,p=a/a.sum()); u,v=rg.random((2,n)); s=u+v>1; u[s],v[s]=1-u[s],1-v[s]; return T[k,0]+(T[k,1]-T[k,0])*u[:,None]+(T[k,2]-T[k,0])*v[:,None]
def heap(n,k,R,H,rg,step):
    """n noodles lying in a mound: loops that follow its surface"""
    c=rg.normal(size=(n,2)); c/=np.linalg.norm(c,axis=1,keepdims=True); c*=(R*.80*rg.random(n)**.55)[:,None]; r=rg.uniform(.10,.34,n)*R+.02; th=rg.uniform(0,2*pi,n)[:,None]+np.sign(rg.random(n)-.5)[:,None]*np.arange(k)[None]*step/r[:,None]; wob=1+.25*np.sin(th*.37+rg.uniform(0,6,n)[:,None]); x=c[:,:1]+r[:,None]*wob*np.cos(th); y=c[:,1:]+r[:,None]*wob*np.sin(th); q=np.hypot(x,y)/R
    lay=(np.arange(n)/n)[:,None]**.6; top=H*np.clip(1-q**2.1,0,1)**.85; z=top*(.35+.65*lay)+.010+.35*step*np.abs(np.sin(th*1.7+rg.uniform(0,6,n)[:,None]))*(q<.95)+.006*lay; return np.stack([x,y,z],-1)
class Spag:
    def __init__(s,src,at,t0,R=.52,H=.30,n=520,k=40,rad=.0058,hold=.34,floor=0.,seed=1,sides=6,meat=5,still=False,drop=1.,spread=(.12,.40),name='runner_spag'):
        """src: list of objects, or an (N,3) array of points, or None when the pile is only ever seen settled (still=True)"""
        from scipy.spatial import cKDTree
        rg=np.random.default_rng(seed); s.t0=t0; s.hold=hold; s.floor=floor; s.H=H; s.R=R; s.at=np.array([at[0],at[1],floor]); s.rad=rad; s.sides=sides; s.still=still or src is None; s.seed=seed
        if not s.still:
            pts=src if isinstance(src,np.ndarray) else surface(src); zt=pts[:,2].max(); zb=pts[:,2].min(); size=np.linalg.norm(np.ptp(pts,axis=0)); step=max(.006,min(.042,size/44)); tr=cKDTree(pts); i=rg.integers(0,len(pts),n); p=pts[i].copy(); p=p[np.argsort(p[:,2])]; A=[p]; h=rg.uniform(0,2*pi,n); d=np.stack([np.cos(h)*.8,np.sin(h)*.8,-rg.uniform(.15,1.2,n)],1)
            for _ in range(k-1):
                d+=rg.normal(0,.28,(n,3)); d[:,2]-=.05; d/=np.linalg.norm(d,axis=1,keepdims=True); q=p+d*step; _,j=tr.query(q,k=4); q2=pts[j].mean(1); mv=q2-p; L=np.linalg.norm(mv,axis=1,keepdims=True); stuck=L[:,0]<step*.45; d=np.where(stuck[:,None],d*[-1,-1,-.6]+rg.normal(0,.4,(n,3)),.6*d+.4*mv/(L+1e-9)); p=np.where(stuck[:,None],p+d*step*.5,q2); A.append(p)
            P=np.stack(A,1); ker=np.array([.25,.5,.25])
            for _ in range(2): Q=P.copy(); Q[:,1:-1]=P[:,:-2]*.25+P[:,1:-1]*.5+P[:,2:]*.25; P=Q
            s.P0=P+rg.normal(0,rad*.8,(n,1,3))
        else: step=.03
        s.P1=heap(n,k,R,H,rg,min(.045,max(.012,R*.085)))+s.at; s.delay=rg.uniform(0,.07,(n,1)); s.n,s.k=n,k; s.ph=rg.uniform(0,6.28,(n,1)); s.amp=rg.uniform(.3,1,(n,1))
        s.T1=t0+hold+.62*(1 if s.still else min(1.2,math.sqrt(max(.05,(zt-floor))/1.5)))
        s.done=0; P=s.P1; p,f=s.skin(P); me=bpy.data.meshes.new(name); me.from_pydata(p.tolist(),[],f.tolist()); me.shade_smooth(); me.materials.append(pasta()); q=np.hypot(*(s.P1[...,:2]-s.at[:2]).transpose(2,0,1))/R; sc=np.clip(.62-q*.75,-.2,.6)*np.linspace(.6,1.1,n)[:,None]; at_=me.attributes.new('sauce','FLOAT','POINT'); at_.data.foreach_set('value',np.repeat(sc.reshape(-1),sides).astype(np.float32)); s.o=link(bpy.data.objects.new(name,me))
        # a dark sauce core, so there are no holes, and a ladle of sauce on top
        s.core=s.dome('runner_core',R*.86,H*.80,.04,0); s.cap=s.dome('runner_sauce',R*.50,H*.30,.30,1); r=random.Random(seed); s.meat=[]
        for i in range(meat):
            a=6.28*i/max(1,meat)+r.uniform(-.4,.4); q=R*r.uniform(*spread); o=link(bpy.data.objects.new('runner_meat',FD.blob(i+seed,min(.052,R*.10)*r.uniform(.85,1.15),FD.BEEF(),squash=.92,sub=3,amp=.22))); z=s.hgt(q)+min(.03,R*.05); s.meat.append((o,V((at[0]+q*math.cos(a),at[1]+q*math.sin(a),z)),r.uniform(.0,.18),r.uniform(3,9)))
        s.leaf=link(bpy.data.objects.new('runner_basil',s.basil())); s.leaf.scale=(min(1,R/.45),)*3; s.tick(t0-1)
    def hgt(s,r): return s.floor+s.H*max(0,1-(r/s.R)**2.1)**.85+.02
    def top(s): return s.hgt(0)+min(.06,.06*s.H/.3)
    def dome(s,name,R,H,jag,cap):
        n,k=64,14; P=[]; rr=np.random.default_rng(s.seed+cap); ph=rr.uniform(0,6,4)
        for i in range(k+1):
            u=i/k
            for j in range(n):
                a=2*pi*j/n; e=1+jag*(.5*math.sin(a*3+ph[0])+.35*math.sin(a*5+ph[1])+.25*math.sin(a*8+ph[2])); r=R*u*e; z=(s.hgt(r)-s.floor+.010+.018*(1-u**4)*math.sin(min(1,(1-u)*5)*pi/2)) if cap else H*max(0,1-u**2.1)**.85; P.append((r*math.cos(a),r*math.sin(a),z-(.030 if cap and i==k else 0)))
        me=FD.mesh(name,P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)],SAUCE()); o=link(bpy.data.objects.new(name,me)); o.location=s.at; return o
    def basil(s):
        P=[];F=[]
        for l in range(3):
            a=2.1*l; c=len(P)
            for i in range(9):
                u=i/8; w=.022*math.sin(pi*u**.8)
                for j in range(5): q=j/2-1; x,y,z=u*.062+.004,q*w,.012+.020*math.sin(u*2.6)+.006*q*q; P.append((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z))
            F+=[(c+i*5+j,c+i*5+j+1,c+(i+1)*5+j+1,c+(i+1)*5+j) for i in range(8) for j in range(4)]
        return FD.mesh('basil',P,F,BASIL())
    def pos(s,t):
        """where every noodle is at film time t"""
        if s.still or t>=s.T1+3: return s.P1
        u=t-s.t0; P0=s.P0; P1=s.P1; j=.006*math.exp(-max(0,u)*9)*math.sin(u*60); A=P0+j
        f=np.maximum(0,u-s.hold-s.delay-.10*np.clip((P0[...,2]-s.floor)/1.7,0,1)); drop=.5*G*f*f; H=np.maximum(P0[...,2]-P1[...,2],1e-3); q=np.clip(drop/H,0,1); up=P0[...,2]<P1[...,2]; q=np.where(up,np.clip(f/.45,0,1)**2,q); xy=q**1.25*(1.) ; z=np.where(up,P0[...,2]+(P1[...,2]-P0[...,2])*q,np.maximum(P1[...,2],P0[...,2]-drop)); o=np.empty_like(P0); o[...,:2]=A[...,:2]+(P1[...,:2]-A[...,:2])*xy[...,None]; bulge=np.sin(np.clip(q,0,1)*pi)*.10; o[...,:2]+=(o[...,:2]-s.at[:2])*bulge[...,None]
        since=np.maximum(0,f-np.sqrt(2*H/G)); w=np.where(q>=1,np.exp(-since*7)*np.sin(since*26),0)*.05*s.H/.3; o[...,2]=z+np.maximum(-.5*(P1[...,2]-s.floor),w*(P1[...,2]-s.floor)/max(s.H,.01)); return o
    def skin(s,A):
        n,k,_=A.shape; T=np.empty_like(A); T[:,1:-1]=A[:,2:]-A[:,:-2]; T[:,0]=A[:,1]-A[:,0]; T[:,-1]=A[:,-1]-A[:,-2]; T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; ref=np.where(np.abs(T[...,2:3])<.85,[[[0,0,1.]]],[[[1.,0,0]]]); a=np.cross(T,ref); a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-9; b=np.cross(T,a); th=2*pi*np.arange(s.sides)/s.sides
        P=A[:,:,None]+s.rad*(a[:,:,None]*np.cos(th)[:,None]+b[:,:,None]*np.sin(th)[:,None]); i=np.arange(n*k*s.sides).reshape(n,k,s.sides); j=np.roll(i,-1,2); return P.reshape(-1,3),np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4)
    def tick(s,t):
        on=s.still or t>=s.t0; s.o.hide_render=not on; me=s.o.data
        if on and not (s.still and getattr(s,'done',0)): me.vertices.foreach_set('co',s.skin(s.pos(t))[0].astype(np.float32).ravel()); me.update(); s.done=1
        g=1. if s.still else max(0,min(1,(t-s.T1+.25)/.30)); g=g*g*(3-2*g); s.core.hide_render=g<=0; s.core.scale=(g,g,max(.01,g)); c=1. if s.still else max(0,min(1,(t-s.T1-.02)/.22)); c=1-(1-c)**2; s.cap.hide_render=c<=0; s.cap.scale=(.25+.75*c,.25+.75*c,1); s.cap.location.z=s.floor+.0+(1-c)*.10
        for o,p,d,w in s.meat+[(s.leaf,V((s.at[0]+.02,s.at[1]-.05*s.R/.5,s.hgt(.05*s.R/.5)+.012)),.30,2.)]:
            u=9 if s.still else t-s.T1-d+.35; o.hide_render=u<=0; fall=max(0,.9-.5*G*u*u) if u>0 else .9; v=max(0,u-.43); b=.05*abs(math.sin(v*14))*math.exp(-v*9); o.location=p+V((0,0,min(fall,.9)*min(1.,s.R*1.6)+b)); o.rotation_euler=(max(0,.5-u)*w,.3*w,w)
