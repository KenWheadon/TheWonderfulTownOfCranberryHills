"""turns.py : what the panels of chapter 6 do to a film shot just before it is drawn. All of these run inside Blender, from comic.py.
cu(who,az,el,dist,lens) puts the camera round a face or a hand; rise() is the wife coming back out of her bowl, half person and half noodles."""
import math
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def root(o): return o if o.parent is None else root(o.parent)
def nest(n=86,loose=26,over=12,k=44,seed=5):
    """noodles for her bowl, combed like hair: they start under the hat, wind down side by side, and some hang over the rim; a few loose ones lie across. Metres, from the foot of the bowl"""
    import numpy as np
    rg=np.random.default_rng(seed); u=np.linspace(0,1,k); Z=lambda q:.080+.095*np.clip(1-(np.minimum(q,.158)/.158)**2.1,0,1)**.85; A=[]
    for g in range(2):          # two layers, the lower one fills the gaps
        for i in range(n):
            a=6.283*(i+.5*g+rg.uniform(-.2,.2))/n; r0=(.022,.05,.085,.035)[i%4]; r=r0+(.150-r0)*u; th=a+1.15*u+.10*np.sin(u*5+a*3)+.05*np.sin(u*11+i); A.append(np.stack([r*np.cos(th),r*np.sin(th),np.maximum(Z(r)+(.011 if g else .003)+.0025*np.sin(u*7+i*1.7),.112)],1))
    for i in range(over):
        a=6.283*(i+rg.uniform(-.35,.35))/over; L=rg.uniform(.03,.11); q=np.linspace(0,1,k); m=.62; r=np.where(q<m,.07+(.176-.07)*(q/m),.176+.006*np.sin((q-m)*14+i)); z=np.where(q<m,np.maximum(Z(r)+.021,.128+.006*np.sin(q/m*3.14)),.128-L*np.clip((q-m)/(1-m),0,1)**1.1); th=a+.8*np.minimum(q,m)+.10*np.sin(q*9+i); A.append(np.stack([r*np.cos(th),r*np.sin(th),z],1))
    for i in range(loose):
        a=rg.uniform(0,6.283); r=rg.uniform(.05,.11); w=rg.choice([-1,1])*rg.uniform(1.2,2.4); th=a+w*u; q=r+.028*np.sin(u*rg.uniform(3,7)+i); A.append(np.stack([q*np.cos(th),q*np.sin(th),Z(q)+.022],1))
    import melt as M; return M.smooth(np.stack(A),5)
def tidy(bpy,R):
    """her bowl is filled again for the drawing: noodles that read one by one"""
    import numpy as np,melt as M
    for o in [o for o in bpy.data.objects if o.name.startswith('runner_spag') and root(o).name.startswith('bowl')]:
        b=root(o); X=np.array(b.matrix_world); hid=o.hide_render; o.animation_data_clear(); o.hide_render=True; P=nest()@X[:3,:3].T+X[:3,3]
        if hid: continue
        for c in M.tubes(list(P),.0046): c.parent=b; c.matrix_parent_inverse=b.matrix_world.inverted()
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0):
    """who: a person, looked at `up` above the mouth, or (person,'Right'/'Left') for a hand, or '@name' for a thing (it faces -Y). az, el in degrees, from the way that person faces; side shifts the aim across the picture"""
    def fn(bpy,R):
        from mathutils import Vector as V,Quaternion
        t=R.pt; yaw=0
        if who[0]=='@': c=next(o for o in bpy.data.objects if o.parent is None and o.name.startswith(who[1:])).matrix_world.translation.copy()
        else: a=R.A[who[0]]; yaw=a.d['yaw']; c=V(a.mouth(t)) if isinstance(who,str) else V(a.grip(who[1],t).translation)
        c.z+=up; y=math.radians(yaw+az); e=math.radians(el); d=V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Vector as V,Quaternion
    o=R.sc.camera; o.animation_data_clear(); o.data.animation_data_clear(); q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def gone(*names):
    """hides everything that hangs under these names"""
    def fn(bpy,R):
        for o in bpy.data.objects:
            if root(o).name.startswith(names): o.animation_data_clear(); o.hide_render=True
    return fn
def mark(**k):       # places for the lettering
    def fn(bpy,R): R.PT.update({a:tuple(b) for a,b in k.items()})
    return fn
def ball(at,r,rise=.4,i=0,seed=6):
    """the meatball that leaves her, bigger than in the film"""
    def fn(bpy,R):
        import melt as M
        for o in bpy.data.objects:
            if o.name.startswith('runner_x'): o.animation_data_clear(); o.hide_render=True
        M.meatball(at,r,seed); M.mark(R,i,at,r,rise)
    return fn
def drop(name,at,rot,r=.09,rise=.6,i=0,sc=1.):
    """puts a thing made of parts somewhere in the air"""
    def fn(bpy,R):
        import melt as M; from mathutils import Euler
        for o in bpy.data.objects:
            if o.parent is None and o.name.startswith(name): o.animation_data_clear(); o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(sc,)*3
        M.mark(R,i,at,r,rise)
    return fn
def half(who,cut,hit,away,**k):
    def fn(bpy,R): import melt as M; M.melt(R,list(R.A[who].p.parts.values()),M.below(cut),hit,away,**k)
    return fn
def rise(who,cut,bowl,n=330,rad=.0085,seed=2,fly=54):
    """somebody comes up out of a bowl: whole above `cut`, combed noodles from there down into it"""
    def fn(bpy,R):
        import numpy as np,melt as M,spag
        rg=np.random.default_rng(seed); O=[o for o in R.A[who].p.parts.values() if not o.hide_render and o.type in('MESH','CURVE')]; c=np.array(bowl,float); rim=c[2]+.12; F=M.below(cut)
        pts=spag.surface(O,70000,seed); pts=pts[pts[:,2]>rim+.03]; f=F(pts); ins=pts[f>-.01]; [M.freeze(o,F) for o in O]
        w=ins[:,2]-rim; w=.15+w/w.max(); s=ins[rg.choice(len(ins),n,p=w/w.sum())]; P=M.comb(ins,s,40,.021,rg,c[2]+.085,spread=.02)
        u=np.clip((P[...,2]-rim)/(cut-rim),0,1); mx=.135+(.30-.135)*u**1.5; d=P[...,:2]-c[:2]; q=np.hypot(d[...,0],d[...,1]); k=np.minimum(1,mx/np.maximum(q,1e-6)); tw=.9*(1-u); d=d*k[...,None]; P[...,0]=c[0]+d[...,0]*np.cos(tw)-d[...,1]*np.sin(tw); P[...,1]=c[1]+d[...,0]*np.sin(tw)+d[...,1]*np.cos(tw); N=list(P)
        a=rg.uniform(0,2*np.pi,fly); el=rg.uniform(-.1,.75,fly); D=np.stack([np.cos(a)*np.cos(el),np.sin(a)*np.cos(el)*.5,np.sin(el)],1); g=c+np.stack([np.cos(a)*.11,np.sin(a)*.11,np.full(fly,.12)],1); N+=list(M.burst(g,D,40,rg.uniform(.25,.75,fly),rg,.06,.9,c[2]-.5))
        e=pts[np.abs(f)<.03]
        if len(e): m=46; s=e[rg.integers(0,len(e),m)]; r=s-e.mean(0); r[:,2]=0; r/=np.linalg.norm(r,axis=1,keepdims=True)+1e-6; r=r+rg.normal(0,.35,(m,3)); r[:,2]=np.minimum(r[:,2],.05); r/=np.linalg.norm(r,axis=1,keepdims=True); N+=list(M.burst(s,r,40,rg.uniform(.06,.2,m),rg,.03,1.6,c[2]))
        M.tubes(N,rad)
    return fn
