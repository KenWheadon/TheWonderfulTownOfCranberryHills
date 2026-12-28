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
# ------------------------------------------------------------------ the second pass: tears, tools at work, the vendor's hands
def glowing(name,col=(.9,.9,.9),e=.35):
    """white in the drawing, whatever the light"""
    import bpy; from people import mat
    return bpy.data.materials.get(name) or mat(name,col,.5,emit=e)
def _mesh(name,P,F,m,smooth=True):
    import bpy; from people import link
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); return link(bpy.data.objects.new(name,me))
def _frame(d):
    """two directions across d"""
    from mathutils import Vector as V
    d=V(d).normalized(); a=d.cross(V((0,0,1))); a=a.normalized() if a.length>1e-4 else V((1,0,0)); return d,a,a.cross(d)
def disc(name,c,d,r,m,n=72,wob=0.):
    from mathutils import Vector as V
    d,a,b=_frame(d); c=V(c); P=[c]+[c+(a*math.cos(6.2832*i/n)+b*math.sin(6.2832*i/n))*r*(1+wob*math.sin(i*.7)+wob*.6*math.sin(i*1.9+1)) for i in range(n)]; return _mesh(name,P,[(0,1+i,1+(i+1)%n) for i in range(n)],m)
def moon(at,r,far=3.,seas=1):
    """a very big moon that stands right behind the place at, `far` times as far from the camera"""
    def fn(bpy,R):
        from mathutils import Vector as V
        e=R.sc.camera.location; c=e+(V(at)-e)*far; d=(e-c).normalized(); disc('moon',c,d,r,glowing('Moon')); _,a,b=_frame(d); g=glowing('MoonSea',(.42,.42,.42),0.) if seas else None
        for x,y,q in((-.42,.38,.20),(-.10,.56,.13),(.44,.44,.17),(.62,.02,.11),(-.66,-.06,.13),(.50,-.50,.15),(-.38,-.60,.12)) if seas else (): disc('moonsea',c+d*.02+(a*x+b*y)*r,d,q*r,g,48,.05)
    return fn
def drop3(at,r,tip=(0,0,1),long=2.2,name='runner_tear'):
    """a tear: round below, drawn out to a point along tip"""
    from mathutils import Vector as V
    d,a,b=_frame(tip); c=V(at); n,k=28,18; P=[]
    for i in range(k+1):
        u=math.pi*i/k; q=math.sin(u)*(math.sin(u/2)**1.15); h=-math.cos(math.pi-u); z=h*(1 if h<0 else long)
        for j in range(n): t=6.2832*j/n; P.append(c+d*z*r+(a*math.cos(t)+b*math.sin(t))*q*r*1.12)
    return _mesh(name,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)],glowing('TearDrop'))
ER=.0265
def eye(R,who,s,t):
    from mathutils import Vector as V
    a=R.A[who]; c=a.point('Head',a.p.eye+V((s*.069,0,0)),t); f=a.point('Head',a.p.eye+V((s*.069+s*.045,-.088,.006)),t); u=a.point('Head',a.p.eye+V((s*.069,0,.1)),t); return c,(f-c).normalized(),(u-c).normalized()
def ateye(who,s,az,el,dist,lens,up=0.,side=0.,roll=0):
    """the camera round one eye"""
    def fn(bpy,R):
        from mathutils import Vector as V
        c=eye(R,who,s,R.pt)[0]; y=math.radians(R.A[who].d['yaw']+az); e=math.radians(el); d=V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e))); put(R,c+d*dist+V((0,0,up)),c+V((0,0,up)),lens,roll,side)
    return fn
def welling(who='s',s=1,fill=.0,run=.030,reflect=(-.28,.42),size=.27,drip=None):
    """a tear that fills the lower part of his eye and runs over; the moon stands in the black of it. drip: how far under the lid a drop already hangs in the air"""
    def fn(bpy,R):
        from mathutils import Vector as V
        c,_,up=eye(R,who,s,R.pt); cam=R.sc.camera.location; d=(cam-c).normalized(); x=up.cross(d).normalized(); y=d.cross(x); q=lambda a,b,r:c+(x*math.sin(a)*math.cos(b)+y*math.sin(b)+d*math.cos(a)*math.cos(b))*r
        n,k=40,14; P=[]; F=[]                 # the pool, a lens of water on the ball
        for i in range(k+1):
            for j in range(n+1):
                a=-1.25+2.5*j/n; top=math.asin(max(-1,min(1,fill-.42)))+.05*math.sin(a*5); b=-1.30+(top+1.30)*i/k; bul=math.sin(math.pi*min(1,i/k*1.0))**.5*math.cos(a/1.25*1.5)**.5 if abs(a)<1.25 else 0; P.append(q(a,b,ER*(1.10+.10*bul)))
        F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)]; _mesh('runner_pool',P,F,glowing('TearPool'))
        rx,ry=reflect; m=(x*rx+y*ry+d*math.sqrt(1-rx*rx-ry*ry)); disc('runner_glint',c+m*ER*1.012,m,ER*size,glowing('Glint')); m2=(x*(-rx*1.1)+y*(ry*.35)+d*.9).normalized(); disc('runner_glint',c+m2*ER*1.012,m2,ER*.085,glowing('Glint'))
        o=q(.10,-.62,ER*1.24); down=V((0,0,-1)); drop3(o+down*run,ER*.36,-down,2.9)
        if drip: g=o+down*drip; drop3(g,ER*.40,-down,2.4); R.PT['m0']=tuple(g); R.PT['u0']=tuple(g-down*.12); R.PT['r0']=tuple(g+x*ER*.4)
        R.PT['moon']=tuple(c+m*ER*1.02); R.PT['tear']=tuple(o+down*run)
    return fn
def tear(off,r,rise=.3,long=2.6):
    """in the air over her bowl"""
    def fn(bpy,R): import melt as M; from mathutils import Vector as V; at=tuple(at_bowl(R)+V(off)); drop3(at,r,(0,0,1),long); M.mark(R,0,at,r,rise)
    return fn
def at_bowl(R):
    import bpy
    return next(o for o in bpy.data.objects if o.parent is None and o.name.startswith('bowl')).matrix_world.translation.copy()
def splash(off,r=.05,seed=3):
    """the tear lands: a low ring of water, thin arms that rise out of it and bend outwards, a bead at the end of each, and more beads in the air"""
    def fn(bpy,R):
        import random,base; from mathutils import Vector as V
        c=at_bowl(R)+V(off); g=random.Random(seed); m=glowing('TearDrop'); pk=15; n,k=120,8; P=[]
        for i in range(k+1):
            u=i/k
            for j in range(n): a=6.2832*j/n; q=r*(.66+.46*u**1.4); P.append(c+V((q*math.cos(a),q*math.sin(a),r*(.34*u+.10*u*u*(1+math.cos(a*pk))))))
        o=_mesh('runner_crown',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)],m); o.modifiers.new('s','SOLIDIFY').thickness=r*.09
        for i in range(pk):
            a=6.2832*i/pk+g.uniform(-.07,.07); L=r*g.uniform(.55,1.45); out=g.uniform(.35,.75); d=V((math.cos(a),math.sin(a),0)); q=[c+d*(r*1.08+L*out*(v+.6*v*v))+V((0,0,r*.40+L*(1.15*v-.42*v*v))) for v in [x/10 for x in range(11)]]
            base.tube([tuple(p) for p in q],[r*(.15*(1-v)**1.6+.030) for v in [x/10 for x in range(11)]],m,10).name='runner_arm'; t=(q[-1]-q[-2]).normalized(); drop3(q[-1]+t*r*.05,r*g.uniform(.085,.125),-t,1.3)
            if g.random()<.75: drop3(q[-1]+t*r*g.uniform(.35,.75),r*g.uniform(.05,.10),-t,1.9)
        for i in range(9): a=g.uniform(0,6.28); q=r*g.uniform(1.6,3.2); z=r*g.uniform(1.6,3.4); drop3(c+V((q*math.cos(a),q*math.sin(a),z)),r*g.uniform(.05,.11),-V((math.cos(a),math.sin(a),.8)),1.9)
        base.tube([tuple(c+V((0,0,r*z))) for z in(.0,.25,.6,.95,1.2)],[r*v for v in(.42,.20,.10,.075,.06)],m,14).name='runner_arm'; drop3(c+V((0,0,r*1.36)),r*.17,(0,0,-1),1.2); drop3(c+V((0,0,r*2.3)),r*.13,(0,0,-1),2.0); R.PT['hit0']=tuple(c+V((0,0,r)))
    return fn
def thing(name,held=False):
    """a thing made of parts, by the name of its group; held: the highest one, when another stands on the counter"""
    import bpy
    L=[o for o in bpy.data.objects if o.parent is None and o.name.startswith(name)]; return max(L,key=lambda o:o.matrix_world.translation.z) if held else L[0]
def pose(name,M,sc=1.,held=False):
    from mathutils import Matrix
    import bpy
    o=thing(name,held); o.animation_data_clear(); o.matrix_world=M@Matrix.Scale(sc,4); bpy.context.view_layer.update(); return o
def aim(name,who,hand,tip,L,sc=1.,back=0.):
    """a tool in somebody's fist whose +Z end (L long) touches the place tip"""
    def fn(bpy,R):
        from mathutils import Vector as V
        g=V(R.A[who].grip(hand,R.pt).translation); p=V(tip); d=(p-g).normalized(); q=d.to_track_quat('Z','Y'); M=q.to_matrix().to_4x4(); M.translation=p-d*L*sc; pose(name,M,sc); R.PT['tip']=tuple(p)
    return fn
def noodles(fn_,rad=.0046):
    """fn_(np,rng,R) -> lines, drawn as loose noodles"""
    def fn(bpy,R): import numpy as np,melt as M; M.tubes(list(fn_(np,np.random.default_rng(4),R)),rad)
    return fn
def cutends(p,spread=.075):
    """one noodle, pulled up out of the pile and cut in two"""
    def f(np,g,R):
        p_=np.array(p); u=np.linspace(0,1,40)[:,None]; o=[]
        for s in(-1,1):
            for k in range(3): a=p_+np.array([s*(.010+.006*k),-.004*k,.006+.010*k]); b=p_+np.array([s*(spread+.02*k),-.02+.01*k,-.055]); m=(a+b)/2+np.array([s*.018,0,.050+.012*k]); o.append((1-u)**2*a+2*u*(1-u)*m+u*u*b)
        return o
    return noodles(f)
def twirl(tip,up,n=26,r=.026,h=.075):
    """noodles wound round the end of a fork, and the strands that still hang from it into the bowl"""
    def f(np,g,R):
        t=np.array(tip,float); d=np.array(up,float); d/=np.linalg.norm(d); a=np.cross(d,[0,1,0.]); a/=np.linalg.norm(a); b=np.cross(d,a); o=[]; u=np.linspace(0,1,64)
        for i in range(n):
            z=h*(i+.5)/n; q=r*(.55+.65*math.sin(math.pi*(i+1.5)/(n+2))); th=g.uniform(0,6.28)+u*g.uniform(5.5,8.5); s=z+.010*np.sin(u*5+i); o.append(t+np.outer(np.cos(th)*q,a)+np.outer(np.sin(th)*q,b)+np.outer(s,d))
        for i in range(14):
            th=6.283*i/14; v=np.linspace(0,1,64); x=np.array([math.cos(th),math.sin(th),0]); o.append(t+np.outer(r*.9*(1-v)+(.02+.075*g.random())*v**1.6,x)+np.outer(.012-.13*v,[0,0,1.])+np.outer(.006*np.sin(v*9+i),[1,0,0]))
        return o
    return noodles(f)
def shreds(c,w=.05,h=.24,n=110):
    """grated cheese on its way down, and a drift of it on the pile"""
    def fn(bpy,R):
        import numpy as np,base,opinion as O; g=np.random.default_rng(7); m=glowing('ParmShred'); u=np.linspace(0,1,7)
        for i in range(n):
            f=i<n*.55; z=g.uniform(0,h) if f else -h*0; p=np.array(c)+np.array([g.normal(0,w*(1.5 if f else 1.9)),g.normal(0,w*(.8 if f else 1.1)),-g.uniform(.0,h) if f else -h-g.uniform(0,.012)]); d=g.normal(0,1,3); d/=np.linalg.norm(d); e=np.cross(d,g.normal(0,1,3)); e/=np.linalg.norm(e); l=g.uniform(.012,.026); q=[tuple(p+d*l*(v-.5)+e*l*.35*math.sin(v*3.14)) for v in u]; o=base.tube(q,.0030,m,6); o.name='runner_shred'
    return fn
def lift(n=46,to=(0,0,.13),wide=.10,L=.15,held=False):
    """the tongs come up with a fat bundle that still hangs together with the bowl"""
    def f(np,g,R):
        from mathutils import Vector as V
        tip=np.array(thing('tongs',held).matrix_world@V((0,0,L))); c=np.array(at_bowl(R)+V(to)); u=np.linspace(0,1,50)[:,None]; o=[]
        for i in range(n):
            a=6.283*i/n; k=np.array([math.cos(a),math.sin(a),0]); s=tip+k*np.array([.020,.014,0])*g.uniform(.3,1)+np.array([0,0,g.uniform(-.035,.0)]); e=c+k*wide*g.uniform(.4,1.15); m=(s+e)/2+k*g.uniform(-.012,.012); m[2]-=.03; w=.006*np.sin(u*g.uniform(5,9)+i); o.append((1-u)**2*s+2*u*(1-u)*m+u*u*e+w*k)
        for i in range(9):          # ends that swing free
            a=g.uniform(0,6.28); k=np.array([math.cos(a),math.sin(a),0]); o.append(tip+k*.03*np.sin(u*2.6)+np.array([0,0,-1.])*u*g.uniform(.10,.22)+.010*np.sin(u*8+i)*k)
        return o
    return noodles(f)
def toss(path,n=62,r=.075,tail=.45):
    """a rope of noodles thrown through the air along path [(x,y,z)...], measured from the foot of the bowl; it opens up towards its end"""
    def f(np,g,R):
        K=np.array(path,float)+np.array(at_bowl(R)); s=np.linspace(0,1,len(K)); from numpy import interp
        def C(v): return np.stack([interp(v,s,K[:,j]) for j in range(3)],1)
        D=C(np.linspace(0,1,120))
        for _ in range(60): D[1:-1]=D[:-2]*.25+D[1:-1]*.5+D[2:]*.25
        S=np.linspace(0,1,120); C=lambda v:np.stack([interp(v,S,D[:,j]) for j in range(3)],1); o=[]
        for i in range(n):
            a0=g.uniform(0,.62); l=g.uniform(.30,.60); v=np.clip(a0+l*np.linspace(0,1,64),0,1.); e=1.0-g.uniform(0,.06); v=np.minimum(v,e); keep=np.r_[True,np.diff(v)>1e-5]; c=C(v); th=g.uniform(0,6.28)+v*5; q=r*g.uniform(.15,1)**.6*(.55+1.0*v**1.5); t=np.gradient(D,axis=0); T=np.stack([interp(v,S,t[:,j]) for j in range(3)],1); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; x=np.cross(T,[0,1,0.]); x/=np.linalg.norm(x,axis=1,keepdims=True)+1e-9; y=np.cross(T,x); p=c+x*(np.cos(th)*q)[:,None]+y*(np.sin(th)*q)[:,None]+.010*np.sin(v*17+i)[:,None]*x; p=p[keep]
            if len(p)>8: w=np.linspace(0,len(p)-1,56); o.append(np.stack([interp(w,np.arange(len(p)),p[:,j]) for j in range(3)],1))
        return o
    return noodles(f,.0075)
def squirt(sc=1.,rad=.0085,cross=6,wide=.105):
    """the ketchup: out of the nozzle, down, and in fat zigzags over her noodles"""
    def fn(bpy,R):
        import base,numpy as np; from mathutils import Vector as V
        o=thing('ketchup',True); m=bpy.data.materials['KetB']; b=at_bowl(R); p=o.matrix_world@V((0,0,.181)); Z=lambda x,y:.092+.095*max(0,1-(min(.158,math.hypot(x,y))/.158)**2.1)**.85+.014; n=220; L=[]
        for i in range(n+1): u=i/n; x=wide*math.sin(u*cross*math.pi)*math.sqrt(max(.05,1-(2*u-1)**2*.75)); y=.095-.19*u; L.append(b+V((x,y,Z(x,y))))
        base.tube([tuple(v) for v in L],rad*1.25,m,10).name='runner_ket'; e=L[-1]; base.tube([tuple(p.lerp(e,i/20)+V((.004*math.sin(i*1.1),0,.0))) for i in range(21)],[rad*(.55+.45*i/20) for i in range(21)],m,10).name='runner_ket'; R.PT['noz']=tuple(p); R.PT['land']=tuple(e)
    return fn
def card(who,hand,look,w=.25,h=.20,up=.10):
    """an ink blot on a card in somebody's hand, turned towards look"""
    def fn(bpy,R):
        import numpy as np,setpieces as SP; from people import mat,link; from mathutils import Vector as V
        g=V(R.A[who].grip(hand,R.pt).translation)+V((0,0,up)); d=(V(look)-g).normalized(); d,a,b=_frame(d); a=-a; b=V((0,0,1)); b=(b-d*b.dot(d)).normalized(); a=b.cross(d); Q=lambda x,y,z=0:g+a*x+b*y+d*z
        _mesh('runner_card',[Q(-w/2,-h/2),Q(w/2,-h/2),Q(w/2,h/2),Q(-w/2,h/2)],[(0,1,2,3)],bpy.data.materials.get('BlotPaper') or mat('BlotPaper',(.80,.77,.68),.8),False); k=bpy.data.materials.get('Blot') or mat('Blot',(.012,.010,.012),.5); r=np.random.default_rng(5); L=[]; f=w/.74
        for i in range(26):
            p=np.array([r.uniform(.01,.12),r.uniform(-.12,.12)]); t=r.uniform(0,6.3); q=[]
            for j in range(26): t+=r.normal(0,.42); p=p+.013*np.array([math.cos(t),math.sin(t)]); p[0]=min(abs(p[0]),.30); p[1]=np.clip(p[1],-.23,.23); q.append(p.copy())
            for s in(-1,1): L.append(([tuple(Q(s*x*f,y*f,.003)) for x,y in q],False))
        c=SP.curves(L,.0062*f,k,'runner_blot',2); c=c if isinstance(c,bpy.types.Object) else link(bpy.data.objects.new('runner_blot',c)); c.name='runner_blot'; R.PT['card']=tuple(g)
    return fn
