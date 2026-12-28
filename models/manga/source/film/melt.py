"""melt.py : the moment in between. Part of somebody is still themselves, the rest is already spaghetti, and the noodles burst out where the bullet went in.
melt(R,who,...) is called from a panel's `fn` just before the shot lands: it freezes the victim, cuts away the part that has turned and lays noodles in its shape.
Noodles are combed: neighbours run side by side and hang down, so ink reads them as spaghetti and not as scribble. They are split over eight objects, so ink.py can put a line between any two."""
import bpy,bmesh,math,random,numpy as np
from mathutils import Vector as V
import spag
from people import link
pi=math.pi; RAD=.0125; TUBE=8; SPLIT=8
def wave(p,s):       # a slow, smooth unevenness
    return np.sin(p[...,0]*9+s)+np.sin(p[...,1]*11+s*2.1)*.7+np.sin(p[...,2]*13+s*.7+p[...,0]*6)*.8
def tubes(A,rad,name='runner_noodle',sauce=-.6):
    """A: list of (k,3) lines -> inked noodles"""
    sg=object.__new__(spag.Spag); sg.sides=TUBE; sg.rad=rad; O=[]
    for g in range(SPLIT):
        B=np.array([a for i,a in enumerate(A) if i%SPLIT==g],float)
        if not len(B): continue
        v,f=sg.skin(B); me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist()); me.shade_smooth(); me.materials.append(spag.pasta()); a=me.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(v),sauce,np.float32)); O.append(link(bpy.data.objects.new(f'{name}{g}',me)))
    return O
def smooth(P,n=2):
    for _ in range(n): Q=P.copy(); Q[:,1:-1]=P[:,:-2]*.25+P[:,1:-1]*.5+P[:,2:]*.25; P=Q
    return P
def comb(pts,seed_at,k,step,rg,floor,hang=1.,spread=.02):
    """lines that start at seed_at, run down the skin made of pts, and hang free where the skin ends"""
    from scipy.spatial import cKDTree
    tr=cKDTree(pts); p=seed_at.copy(); n=len(p); off=rg.uniform(0,spread,(n,1)); c=pts.mean(0); A=[p]; free=np.zeros(n,bool); fl=floor+rg.uniform(.008,.05,n); th=rg.uniform(0,2*pi,n); d=np.tile([0,0,-1.],(n,1))
    for i in range(k-1):
        w=np.stack([.30*wave(p,1.),.30*wave(p,2.7),np.full(n,-1.)],1); d=.5*d+.5*w/np.linalg.norm(w,axis=1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True)
        q=p+d*step; dist,j=tr.query(q,k=6); m=pts[j].mean(1); on=dist[:,0]<step*1.1; free|=~on; q=np.where((on&~free)[:,None],m*.75+q*.25,q); 
        low=q[:,2]<fl; th+=rg.normal(.35,.25,n); q=np.where(low[:,None],np.stack([p[:,0]+np.cos(th)*step*.9,p[:,1]+np.sin(th)*step*.9,fl],1),q); p=q; A.append(p)
    P=smooth(np.stack(A,1),2); r=P-np.array([c[0],c[1],0]); r[...,2]=0; r/=np.linalg.norm(r,axis=2,keepdims=True)+1e-6; return P+r*off[:,None]
def burst(org,dirs,k,L,rg,curl=.05,g=.55,floor=0.):
    """noodles thrown out of org along dirs: (n,3) each. They arc, sag and curl at the end"""
    n=len(org); u=np.linspace(0,1,k)[None,:,None]; L=L[:,None,None]; a=np.cross(dirs,[0,0,1.]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(dirs,a); ph=rg.uniform(0,6.28,(n,1,1)); tw=rg.uniform(4,10,(n,1,1))*np.sign(rg.random((n,1,1))-.5)
    P=org[:,None]+dirs[:,None]*L*u**.85+(a[:,None]*np.cos(ph+tw*u)+b[:,None]*np.sin(ph+tw*u)-a[:,None]*np.cos(ph)-b[:,None]*np.sin(ph))*curl*u**.7; P[...,2]-=g*(L*u)[...,0]**2; P[...,2]=np.maximum(P[...,2],floor+.01); return P
def freeze(o,field,keep_all=False):
    """a still copy of o as it is now, without the faces where field(centre)>0"""
    for m in o.modifiers:
        if m.type=='SUBSURF': m.levels=min(2,m.render_levels)
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); c=bpy.data.objects.new('half_'+o.name,me); c.matrix_world=e.matrix_world.copy(); link(c); c.matrix_world=e.matrix_world.copy()
    if len(me.polygons):
        M=np.array(e.matrix_world); q=np.empty(len(me.polygons)*3); me.polygons.foreach_get('center',q); q=q.reshape(-1,3)@M[:3,:3].T+M[:3,3]; k=field(q)>0
        if k.any(): b=bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[b.faces[i] for i in np.nonzero(k)[0]],context='FACES'); b.to_mesh(me); b.free()
    o.animation_data_clear(); o.hide_render=True; return c
def below(z,rough=.05): return lambda p:z-p[...,2]+rough*.5*wave(p,.4)
def around(at,r,rough=.03): return lambda p:r-np.linalg.norm(p-np.array(at),axis=-1)+rough*.5*wave(p,.4)
def either(*F): return lambda p:np.max([f(p) for f in F],0)
def melt(R,objs,field,hit,away=(1,0,.2),n=420,k=34,step=.032,rad=RAD,floor=0.,fly=70,fl=(.35,1.0),cone=.8,fringe=90,seed=1,skip=(),lid=.24):
    """objs: the victim. field(p)>0 is spaghetti. hit: where the bullet went in, away: the way it was going"""
    rg=np.random.default_rng(seed); objs=[o for o in objs if not o.hide_render and o.type in('MESH','CURVE','FONT') and not any(s in o.name for s in skip)]
    pts=spag.surface(objs,70000,seed); f=field(pts); inside=pts[f>-.01]; H=[freeze(o,field) for o in objs]; N=[]
    if len(inside)>50:
        # start most lines high in the part that has turned, so they run all the way down it
        w=(inside[:,2]-inside[:,2].min()); w=.25+(w/(w.max()+1e-6)); s=inside[rg.choice(len(inside),n,p=w/w.sum())]; N+=list(comb(inside,s,k,step,rg,floor))
        edge=pts[np.abs(f)<.03]
        if len(edge) and fringe:      # ends that stick out over the part that is still him
            s=edge[rg.integers(0,len(edge),fringe)]; c=pts.mean(0); r=s-c; r[:,2]*=.2; r/=np.linalg.norm(r,axis=1,keepdims=True)+1e-6; d=r+np.array(away)*.5+rg.normal(0,.35,(fringe,3)); d[:,2]=np.minimum(d[:,2],.1); d/=np.linalg.norm(d,axis=1,keepdims=True); N+=list(burst(s,d,k,rg.uniform(.08,.26,fringe)*min(1,rad/.010),rg,.03,1.6,floor))
    if fly:
        a=np.array(away,float); a/=np.linalg.norm(a); d=a+rg.normal(0,cone,(fly,3)); d[:,2]=np.minimum(d[:,2],.30); d/=np.linalg.norm(d,axis=1,keepdims=True); o=np.array(hit)+rg.normal(0,.06*min(1,rad/.010),(fly,3)); N+=list(burst(o,d,k,rg.uniform(*fl,fly),rg,.07,.45,floor))
    top=hit[2]+lid; N=[a for i,a in enumerate(N) if i<n or a[:,2].max()<top]      # nothing may cross the face that is still there
    return H,tubes(N,rad)
def meatball(at,r,seed=1):
    import food as FD
    o=link(bpy.data.objects.new('runner_meat_fall',FD.blob(seed,r,FD.BEEF(),squash=.95,sub=4,amp=.16))); o.location=at; return o

def split():
    """a pile is one object; give every eighth noodle an object of its own, for the lines between them"""
    for o in [o for o in bpy.data.objects if 'per' in o and not o.hide_render]:
        me=o.data; per=o['per']; nv=len(me.vertices); v=np.empty(nv*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); f=np.empty(len(me.polygons)*4,int); me.polygons.foreach_get('vertices',f); f=f.reshape(-1,4); at=me.attributes.get('sauce'); sa=np.zeros(nv,np.float32)
        if at: at.data.foreach_get('value',sa)
        for g in range(SPLIT):
            kv=(np.arange(nv)//per)%SPLIT==g; ix=np.cumsum(kv)-1; kf=kv[f[:,0]]
            if not kf.any(): continue
            n=bpy.data.meshes.new('runner_split'); n.from_pydata(v[kv].tolist(),[],ix[f[kf]].tolist()); n.shade_smooth(); n.materials.append(me.materials[0]); a=n.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',sa[kv]); q=link(bpy.data.objects.new(f'runner_split{g}',n)); q.matrix_world=o.matrix_world
        o.animation_data_clear(); o.hide_render=True
def show(objs):
    for o in objs: o.animation_data_clear(); o.hide_render=False
def hang(R,who,parts,keep=()):
    """what somebody wore stays in the air for a moment after they are gone"""
    show([o for n,o in R.A[who].p.parts.items() if n.startswith(tuple(parts))])
    for o in bpy.data.objects:
        if o.name.startswith(tuple(keep) or ('~',)): o.animation_data_clear(); o.hide_render=True
def falling(R,balls,rise=.6,thing=None):
    """meatballs in the air over the pile. balls: (x,y,z,radius). Hands the places to the lettering: m0 the ball, u0 where it came from, r0 its rim"""
    for o in bpy.data.objects:
        if o.name.startswith(('runner_meat','runner_basil')): o.animation_data_clear(); o.hide_render=True
    for i,(x,y,z,r) in enumerate(balls): meatball((x,y,z),r,i+2); mark(R,i,(x,y,z),r,rise)
    if thing:
        n,at,rot,sc=thing; L=[o for o in bpy.data.objects if o.name.startswith(n)]
        for o in L: o.animation_data_clear(); o.hide_render=True
        if L: o=L[-1]; o.hide_render=False; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(sc,)*3; mark(R,'t',at,.10,rise)
def mark(R,i,at,r,rise): x,y,z=at; R.PT.update({f'm{i}':(x,y,z),f'u{i}':(x,y,z+rise),f'r{i}':(x,y,z+r)})
def above(z,rough=.03): return lambda p:p[...,2]-z+rough*.5*wave(p,.4)
