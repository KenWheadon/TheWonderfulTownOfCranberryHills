"""acting.py : short words for what people do in a shot. Places are metres; for hands: out to that side, forward, up, from the middle of the chest."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import smooth, curve
from beats import BT
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
def ev(v,t): return v(t) if callable(v) else curve([[a,list(b) if isinstance(b,(list,tuple)) else b] for a,b in v],t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
at_=lambda *p,w=.9:(lambda t:(V(p),w))
def looks(*k,w=.9,d=.22):
    """[(second, place), ...]: looks there from then on"""
    def go(t):
        p=V(k[0][1])
        for t0,q in k[1:]: p=p.lerp(V(q),smooth((t-t0)/d))
        return p,w
    return go
def H(x,f,u,dir=(0,.3,-1),palm=(-1,0,0),grip=22,pole=(.8,-.2,-.7),**k): return dict(at=(x,f,u),dir=dir,palm=palm,grip=grip,pole=pole,**k)
HANG=H(.24,.04,-.50,(0,.1,-1),(-1,0,0),26,(.3,-1,0)); HEART=H(.00,.19,-.03,(-1,.12,.28),(0,-1,0),14,(1,.1,-.5)); OPEN=H(.56,.26,.02,(.8,.45,.35),(-.1,.45,1),6,(.6,-.5,-.8)); UP=H(.30,.06,.46,(.1,0,1),(0,1,.1),6,(1,-.05,-.3)); FIST=H(.26,.10,.44,(0,0,1),(-.3,1,0),74,(1,-.05,-.3)); PLEAD=H(.13,.36,.02,(-.15,.75,.65),(-.2,-.3,1),10,(.8,-.1,-.8)); FOLD=H(.03,.24,-.16,(-1,.2,.1),(0,-.5,-1),26,(1,.1,-.6)); LAP=H(.12,.30,-.36,(-.5,.8,-.2),(0,-.2,-1),16,(.9,-.2,-.3)); MIC=H(.05,.30,.15,(-.35,.25,1),(-.7,-.5,0),64,(.9,-.1,-.7)); TABLE=H(.20,.36,-.26,(-.45,1,-.1),(0,0,-1),14,(.8,-.3,-.5)); CLAP=lambda b:H(.05+.13*abs(sin(b*pi)),.32,.02,(-.1,.6,.8),(-1,0,0),4)
def frame_hands(a,t,spec):
    c,_=a.chest(t); M=a.world(t).to_3x3(); k=getattr(a.p,'TALL',1.); o={}
    for S,h in spec.items():
        sx=1 if S=='Left' else -1; f=lambda v:M@V((sx*v[0],-v[1],v[2])); o[S]=dict(at=c+f(h['at'])*k,dir=f(h['dir']),palm=f(h['palm']),pole=f(h['pole']),grip=h['grip'],**{n:h[n] for n in('w','thumb','point') if n in h})
    return o
def KH(*K,d=.24,wob=.008):
    """hands that move from pose to pose: (second, {L:pose, R:pose}) or (second, pose for both). A pose may be a function of the time"""
    K=[(t,dict(L=p,R=p) if callable(p) or 'at' in p else p) for t,p in K]
    def go(t,a):
        o={}
        for S,n in(('Left','L'),('Right','R')):
            L=[(t0,p[n]) for t0,p in K if n in p]
            if not L: continue
            g=lambda p:p(t) if callable(p) else p; h=g(L[0][1])
            for t0,p in L[1:]:
                u=smooth((t-t0)/d)
                if u<=0: break
                q=g(p); mx=lambda x,y:tuple(i+(j-i)*u for i,j in zip(x,y)); h=dict(q,at=mx(h['at'],q['at']),dir=mx(h['dir'],q['dir']),palm=mx(h['palm'],q['palm']),pole=mx(h['pole'],q['pole']),grip=h['grip']+(q['grip']-h['grip'])*u)
            z=1. if n=='L' else 2.; h=dict(h,at=(h['at'][0]+wob*sin(t*2.1+z),h['at'][1]+wob*sin(t*1.7+2*z),h['at'][2]+wob*sin(t*2.6+z))); o[S]=h
        return frame_hands(a,t,o)
    return go
def ONB(*K,b0=0.,**k):
    """the same with beats of the song in place of seconds"""
    return KH(*[((b-b0)*BT,p) for b,p in K],**k)
def seat(z=.79,hip=.93,fwd=.34,up=.30,chest=lambda t:(3,0,0),pelvis=(-4,0,0),y=0.):
    """sitting: z of the seat, height of this person's hips standing"""
    def go(t): c=chest(t); return dict(hip=(0,y,z+.10-hip),pelvis=pelvis,chest=c,knee=.26,feet=dict(Left=(.04,fwd,up,12),Right=(.04,fwd,up,12)))
    return go
def P(x,y,yaw=0,z=0.,**k):
    """somebody standing there. seq=dance steps, in beats of the song"""
    d=dict(at=(x,y),yaw=yaw,z=z)
    if 'seq' not in k: d.update(dance=lambda t:dict(hip=(.006*sin(t*1.3),0,-.006),chest=(2+.9*sin(t*1.9),0,0),knee=.25),hands=KH((0,HANG)))
    d.update(k); return d
def spit(t0,d=.6,**k): return {'gape':[[t0-.10,0],[t0+.03,1.],[t0+d,1.],[t0+d+.25,.12]],'puff':[[t0-.6,0],[t0-.25,1.],[t0-.08,1.],[t0,0]],'brow_up':[[t0-.4,.2],[t0,1.],[t0+d,1.],[t0+d+.4,.3]],**k}
def spits(L,d=.35):
    """several, one after another"""
    g=[[L[0]-.5,0]];p=[[L[0]-.6,0]]
    for t in L: g+=[[t-.09,.05],[t+.03,1.],[t+d,1.],[t+d+.14,.10]]; p+=[[t-.34,0],[t-.16,.9],[t-.08,.9],[t-.01,0]]
    return {'gape':g,'puff':p,'brow_up':[[0,.6]]}
def rear(L,d=.5,b=3,k=1.):
    """what a big man's back does when the words come out: back, then forward"""
    return lambda t:b+sum(k*(-8*smooth((t-q+.50)/.38)+22*smooth((t-q+.05)/.14)-14*smooth((t-q-d)/.45)) for q in L)
# ---- things in the air
def toss(R,t0,t1,p0,p1,h=.5,seed=1,big=1.25,stay=None,until=None,spin=7.,flat=(0,0,0),slow=None):
    """one slice of pastrami from p0 to p1 (places, or functions of the time). stay: it lies there afterwards, turned by flat"""
    import deli as D; o=D.slice_obj(seed); g=lambda p,t:V(p(t)) if callable(p) else V(p); ax=V((.6,.35+.1*(seed%4),.7)).normalized()
    for f in R.fr:
        t=R.T(f); u=(t-t0)/(t1-t0); u=slow(u) if slow and 0<u<1 else u; on=0<=u<1 or (stay and u>=1 and (until is None or t<until)); q=min(1,max(0,u)); p=g(p0,t0).lerp(g(p1,t),q)+V((0,0,4*h*q*(1-q))); w=spin*(q-1)*(t1-t0)*1.6; M=Matrix.Translation(p)@Matrix.Rotation(flat[2],4,'Z')@Matrix.Rotation(flat[0],4,'X')@Matrix.Rotation(flat[1],4,'Y')@Matrix.Rotation(w,4,ax); R.key(o,M,f,big*min(1,.4+q*4)); R.hide(o,on,f)
    return o
def blast(R,t0,to,n=20,who='y',dur=.3,speed=5.5,spread=.16,nuts=3,seed=2,dust=160,haze=4,big=1.1,**k):
    import deli as D; a=R.A[who]; fw=lambda t:a.world(t).to_3x3()@V((0,-1,0)); D.burst(R.fr,R.T,t0,lambda t:a.mouth(t)+fw(t)*.03+V((0,0,-.012)),(lambda t:V(to(t))) if callable(to) else (lambda t:V(to)),n=n,dur=dur,speed=speed,spread=spread,seed=seed,nuts=nuts,dust=dust,haze=haze,big=big,**k)
def goat(R,at,yaw=0,z=0.,bob=0.,nod=0.,turn=None,chew=(),jaw=1.,letter='g',tilt=0.,s=1.,jawk=None):
    """the goat in the tie. at, z, yaw, nod, turn: numbers or functions of the time; bob: how much of him keeps time; he sings what the shot's vo has under his letter"""
    import bar as B, lips, bpy; o=B.goat(False); B.jaw(o); singer_mouth(o); B.tie(o); o.rotation_mode='XYZ'; kb=o.data.shape_keys.key_blocks; kb['jaw'].slider_max=3
    for k in('nod','turn'): kb[k].slider_min=-3; kb[k].slider_max=3
    def place(t): p=ev(at,t); q=abs(sin(R.beat(t)*pi)) if bob else 0; return V((p[0],p[1],ev(z,t)+.05*bob*q)),q
    def mouth(t):
        p,_=place(t); a=math.radians(ev(yaw,t)); n=ev(nod,t); return p+Matrix.Rotation(a,3,'Z')@V((0,-.60*s,(.66+.10*n)*s))
    for f in R.fr:
        t=R.T(f); v,loud=lips.mouth(R.vo,t,letter); m=max(v['aa'],.8*v['oo'],.55*v['ee'],.75*loud)*(1-max(v['mm'],v['ff'])*.8)
        for a,b in chew:
            if a<=t<=b: m=max(m,.45*max(0,sin((t-a)*2*pi*2.3)))
        if jawk is not None: m=max(m,ev(jawk,t))
        kb['jaw'].value=jaw*1.45*m; kb['nod'].value=ev(nod,t)+.55*bob*math.exp(-(R.beat(t)%1)*3)+.5*m*jaw*(loud>.1); kb['turn'].value=ev(turn,t) if turn is not None else .12*sin(t*1.3)
        for k in('jaw','nod','turn'): kb[k].keyframe_insert('value',frame=f)
        p,q=place(t); o.location=p; o.rotation_euler=(ev(tilt,t),.05*bob*sin(R.beat(t)*pi),math.radians(ev(yaw,t))); o.scale=(s*(1+.03*bob*(1-q)),s,s*(1-.05*bob*(1-q)))
        for k in('location','rotation_euler','scale'): o.keyframe_insert(k,frame=f)
    R.goat=o; R.gmouth=mouth; return o
def singer_mouth(o):
    """after bar.jaw: no curtain between the lips: dark red inside, a tongue, and the bottom teeth, which are the only front teeth a goat has"""
    import bpy, bmesh, numpy as np; from base import mat, mesh
    me=o.data; names=[m.name for m in me.materials]; gm=names.index('GoatMouth'); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index==gm],context='FACES_ONLY'); bm.to_mesh(me); bm.free()
    m=me.materials[0]; T=m.node_tree; out=[n for n in T.nodes if n.type=='OUTPUT_MATERIAL'][0]; l=out.inputs['Surface'].links[0]; src=l.from_socket; g=T.nodes.new('ShaderNodeNewGeometry'); d=T.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.10,.008,.010,1); x=T.nodes.new('ShaderNodeMixShader'); T.links.new(g.outputs['Backfacing'],x.inputs[0]); T.links.new(src,x.inputs[1]); T.links.new(d.outputs[0],x.inputs[2]); T.links.new(x.outputs[0],out.inputs['Surface'])
    L=lambda y:.655+.40*(y+.567); hy,hz=-.470,.692; P=[];F=[];M=[]
    def ball(c,r,k,n=12):
        b=len(P)
        for i in range(n+1):
            for j in range(n): a=pi*i/n; q=2*pi*j/n; P.append((c[0]+r[0]*sin(a)*cos(q),c[1]+r[1]*sin(a)*sin(q),c[2]+r[2]*cos(a)))
        for i in range(n):
            for j in range(n): F.append((b+i*n+j,b+(i+1)*n+j,b+(i+1)*n+(j+1)%n,b+i*n+(j+1)%n)); M.append(k)
    ball((0,-.515,L(-.515)-.007),(.017,.046,.0065),0); [ball((sx*(.0045+.0085*i),-.566+.010*i*i*.6,L(-.566+.010*i*i*.6)-.0025),(.0044,.0036,.0085),1,8) for i in range(2) for sx in(-1,1)]
    n0=len(me.vertices); Kd={k.name:np.array([v.co for v in k.data]) for k in me.shape_keys.key_blocks}; B=Kd['Basis']; sel=(B[:,1]<-.475)&(B[:,2]>.60)&(B[:,2]<L(B[:,1])+.06)&(abs(B[:,0])<.05); Q=np.c_[B[sel],np.ones(sel.sum())]
    X=np.array(P); q=mesh('gm',P,F,None); q.data.materials.append(mat('GTongue',(.62,.13,.14),.35)); q.data.materials.append(mat('GTeeth',(.82,.78,.62),.3)); q.data.polygons.foreach_set('material_index',M)
    for a in list(bpy.context.selected_objects): a.select_set(False)
    q.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.join(); me=o.data; n=len(me.vertices); assert n==n0+len(P)
    for k in me.shape_keys.key_blocks[1:]:
        if k.name=='jaw': a=math.radians(24*.93); y,z=X[:,1]-hy,X[:,2]-hz; Y=np.c_[X[:,0],hy+cos(a)*y-sin(a)*z,hz+sin(a)*y+cos(a)*z]
        else: A,_,_,_=np.linalg.lstsq(Q,Kd[k.name][sel],rcond=None); Y=np.c_[X,np.ones(len(X))]@A
        for i in range(len(P)): k.data[n0+i].co=Y[i]
