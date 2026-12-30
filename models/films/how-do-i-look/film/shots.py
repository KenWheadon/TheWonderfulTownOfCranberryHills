"""HOW DO I LOOK? 24 pictures a second, metres and seconds. c the Cyclops, w Eye Witness, h Madame Hem, n Nana, k Kaylee, e Nelson, plus a goat and the snail.
People face -Y at yaw 0, +X at 90. The runway runs from the curtain (y=5.4) to its end (y=-2.2), its top is .5 up. The counter is on the right, she stands behind it at x=4.75."""
import math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; RZ=.50; END=-2.2
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S_):
    """R=..., L=...: each an H(), from the middle of the chest [out to that side, forward, up], or in the room with world=1"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,P0.z*(a.d.get('z',0)==0))); k=a.p.__dict__.get('TALL',1.); o={}
        for n,h in S_.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t) if not (h.get('world') and callable(h['at'])) else h['at'](t); wd=h.get('wd')
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*k),dir=V(ev(h['dir'],t)) if wd else M@f(ev(h['dir'],t)),palm=V(ev(h['palm'],t)) if wd else M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':h['thumb']} if 'thumb' in h else {}))
        return o
    return go
# ------------------------------------------------ how they stand and breathe
FOLD=dict(R=H([.05,.37,-.26],(-.75,.75,-.1),(-.1,-.3,-1),18),L=H([.10,.36,-.29],(-.75,.75,-.1),(-.1,-.3,-1),16))
HIP=H([.31,-.02,-.40],(-.35,.75,-.55),(-.8,.1,-.5),18,pole=(1,-.5,.1)); HANG=H([.27,.03,-.55],(0,.1,-1),(-1,0,0),22,pole=(.5,-.8,-.3))
def C(**k): d=dict(clip='77_02',t0=.5,time=.4,lean=lambda t:(5+1.*sin(t*1.9),0),lid=32,face={}); d.update(k); return d
def E(**k): d=dict(clip='77_02',t0=2.6,time=.4,lean=lambda t:(2+.6*sin(t*2.1),0),face={}); d.update(k); return d
def HM(**k): d=dict(clip='77_02',t0=1.4,time=.3,at=(4.76,-3.0),yaw=-90,z=.10,lean=lambda t:(0,0),face={},hands=hands(L=H([.13,.33,-.30],(-.5,.8,-.2),(0,-.2,-1),16),R=H([.13,.33,-.30],(-.5,.8,-.2),(0,-.2,-1),16))); d.update(k); return d
at=lambda *p,w=.85:(lambda t:(V(p),w))
def glance(*ks):
    """ks=(time, point): looks there from then on"""
    def f(t):
        p=V(ks[0][1])
        for q,v in ks[1:]: p=p.lerp(V(v),S((t-q)/.28))
        return (p,.9)
    return f
def blow(t0,d=.6,k=1,b=5): return lambda t:(b-7*k*S((t-t0+.55)/.4)+15*k*S((t-t0+.06)/.14)-9*k*S((t-t0-d)/.5)+1.2*k*sin(t*31)*(t0<t<t0+d),0)
def spit(t0,d=.6,**k): return {'gape':seq([t0-.10,0],[t0+.03,1.],[t0+d,1.],[t0+d+.25,.12]),'puff':seq([t0-.6,0],[t0-.25,1.],[t0-.08,1.],[t0,0]),'brow_up':seq([t0-.4,.2],[t0,1.],[t0+d,1.],[t0+d+.4,.3]),**k}
def lidspit(t0,d=.6,rest=32): return seq([t0-.6,rest],[t0-.2,24],[t0,46],[t0+d,46],[t0+d+.4,rest])
def SIT(x,y,**k): d=dict(clip='77_02',t0=1.,time=.25,at=(x,y),yaw=-90 if x>0 else 90,sit=1,look_at=at(0,1.,1.7,w=.7),lean=lambda t:(2,0),hands=hands(L=H([.10,.30,-.30],(-.7,.6,-.2),(0,-.3,-1),18),R=H([.10,.30,-.30],(-.7,.6,-.2),(0,-.3,-1),18)),face={}); d.update(k); return d
def nana(**k): return SIT(2.13,-1.35,**k)
def kay(**k): return SIT(-2.13,-1.35,**{**dict(face={'disgust':.35}),**k})
def nel(**k): return SIT(-2.13,-.25,**k)
def crowd(p=(0,1.,1.7),**k): return dict(n=nana(look_at=at(*p,w=.8),**k.get('n',{})),k=kay(look_at=at(*p,w=.8),**k.get('k',{})),e=nel(look_at=at(*p,w=.8),**k.get('e',{})))
def walk(clip,x,y,t0=0.,sp=1.,**k): d=dict(clip=clip,t0=t0,time=sp,at=(x,y),yaw=0,z=RZ,lean=lambda t:(0,0)); d.update(k); return d
def SN(y,v=.05,**k): return dict(at=(.98,y),v=v,**k)
# ------------------------------------------------ things
def place(R,o,M,on=None):
    for f in R.fr:
        t=R.T(f); R.key(o,M(t) if callable(M) else M,f)
        if on: R.hide(o,on(t),f)
def Tm(p,yaw=0,x=0,y=0,s=1.): return Matrix.Translation(V(p))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(x),4,'X')@Matrix.Rotation(math.radians(y),4,'Y')@Matrix.Scale(s,4)
def till(R,n=.5,ding=None,grow=None):
    """the register on the counter, with n metres of receipt; ding: when the drawer jumps out and the flag goes up"""
    e,d,f=R.S.register(); e.location=(3.99,-2.62,1.04); e.rotation_euler=(0,0,pi/2)
    for q in R.fr:
        t=R.T(q); u=0 if ding is None else S((t-ding)/.08); f.location=(0,.0,.30+.155*u+(.02*math.exp(-8*max(0,t-(ding or 0)))*sin(40*t) if u else 0)); f.keyframe_insert('location',frame=q); d.location=(0,-.215-.14*u,0); d.keyframe_insert('location',frame=q)
    r=R.S.receipt(n); r.location=(4.04,-3.0,1.043); r.rotation_euler=(0,0,pi); return e,r
def splats(R,x,L,seed=1,on=None,yaw=-90,s=1.25):
    """slices of pastrami flat on something that faces -X (yaw -90) or -Y (0); L=[(along, z, turn, when)]"""
    for i,(y,z,an,t0) in enumerate(L):
        o=R.D.slice_obj(seed+i); M=(Matrix.Translation((x,y,z)) if yaw==-90 else Matrix.Translation((y,x,z)))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(pi/2,4,'X')@Matrix.Rotation(an,4,'Z')@Matrix.Scale(s,4)
        def go(t,M=M,t0=t0): q=M.copy(); q.translation+=V((0,0,-.05*S((t-t0-.3)/2.5))); return q
        place(R,o,go,(lambda t,t0=t0:t>=t0) if t0>0 else None)
def held_shirt(R,w='w',S_='Right',splat=None,back=False):
    """a white shirt on its hanger in somebody's fist"""
    e=R.S.shirt(R.Q.fabric('ShirtW',(.90,.90,.89),.8,500,.25)); a=R.A[w]; kids=[]
    if splat is not None:
        for i,(x,z,an) in enumerate([(.03,-.20,.4),(-.10,-.33,1.3),(.09,-.42,2.2),(-.03,-.52,.1),(.12,-.24,1.9)]): o=R.D.slice_obj(i+3); o.parent=e; o.matrix_local=Matrix.Translation((x,-.052 if not back else .052,z))@Matrix.Rotation(pi/2,4,'X')@Matrix.Rotation(an,4,'Z')@Matrix.Scale(1.2,4); kids.append((o,splat+.05*i))
    def M(t): g=a.grip(S_,t).translation; W=a.world(t).to_quaternion().to_matrix().to_4x4(); W.translation=g+V((0,0,-.045)); kick=0 if splat is None else math.exp(-6*max(0,t-splat))*(t>=splat); return W@Matrix.Rotation(.45*kick*(-1 if back else 1)+.03*sin(t*2.4),4,'X')
    place(R,e,M)
    for o,t0 in kids:
        for f in R.fr: R.hide(o,R.T(f)>=t0,f)
    return e
def brolly(R,who=None,S_='Right',at_=None,up=None,col=(.02,.02,.025),M=None,tilt=(0,0),s=1.):
    """an umbrella; up=(t0,t1) opens it, or up=0 always open"""
    o=R.S.umbrella(col); kb=o.data.shape_keys.key_blocks['open']; a=R.A.get(who)
    for f in R.fr:
        t=R.T(f)
        if M: m=M(t)
        else: p=a.grip(S_,t).translation if a else V(at_); m=Tm(p,0,tilt[0],tilt[1],s)
        R.key(o,m,f); u=1. if up in(0,None) else S((t-up[0])/(up[1]-up[0])); kb.value=u+(.16*math.exp(-9*max(0,t-up[1]))*sin((t-up[1])*38) if up not in(0,None) and t>up[1] else 0); kb.keyframe_insert('value',frame=f)
    return o
def flood(R,at_,t0,**k): F=R.S.Flood(at_,t0,**k); R.tick.append(F.set); R.F=F; return F
def drops(R,box,n=60,seed=3,sp=1.):
    """water still falling off everything"""
    r=random.Random(seed); m=R.S.water()
    for i in range(n):
        x,y,z0=[r.uniform(a,b) for a,b in box]; p=r.uniform(0,1.4); o=R.S.tear(); o.scale=(.022,)*3
        for f in R.fr:
            u=((R.T(f)*sp+p)%1.4); z=z0-4.9*max(0,u-.5)**2; o.location=(x,y,z); o.scale=(.022*min(1,u*2+.2),)*3; o.hide_render=z<.02; [o.keyframe_insert(q,frame=f) for q in('location','scale','hide_render')]
RED=(.62,.03,.06); COLS=dict(n=(.86,.16,.42),g=(.62,.03,.06),k=(.95,.62,.08),e=(.10,.30,.62))
def audience_brollies(R,up=0,who='nkeg'):
    for q in who:
        if q=='g': brolly(R,at_=(2.18,-.62,.62),up=up,col=COLS['g'],tilt=(0,-8))
        else: brolly(R,q,'Right' if q=='n' else 'Left',up=up,col=COLS[q],tilt=(0,-6 if q=='n' else 6))
HOLD=lambda S_:hands(**{S_:H([.02,.30,-.02],(-.2,.9,.3),(-1,0,0),78),('L' if S_=='R' else 'R'):H([.10,.30,-.30],(-.7,.6,-.2),(0,-.3,-1),18)})
POINT=lambda t0:H([.16,.42,.05],(.3,.6,.9),(0,-1,.2),6,w=lambda t:S((t-t0)/.25),pole=(.8,-.4,-.7))
# ------------------------------------------------ one-offs
def cane(R,rest=None):
    k=R.D.cane(); a=R.A['c']
    def basis(z,o): z=V(z).normalized(); x=V((1,0,0)); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    if rest: o,p=map(V,rest); place(R,k,basis(o-p,p+(o-p).normalized()*1.265)); return
    def M(t): o=a.grip('Left',t).translation; W=a.world(t).to_3x3(); p=a.point('Hips',a.head['Hips']+V((.12+.32*sin(t*4.2),-1.15,0)),t); p=V((p.x,p.y,.012)); m=basis(o-p,o); return m@Matrix.Scale((o-p).length/1.265,4,(0,0,1))
    place(R,k,M)
def pat(t,a):
    """his big hand on the eyeball, twice"""
    import __main__; w=a.run.A['w'] if hasattr(a,'run') else None; c=V((1.78,-3.25,1.66)); r=.165+.045*(1-max(math.exp(-((t-.75)/.13)**2),math.exp(-((t-1.30)/.13)**2)))+.30*S((t-1.75)/.35); u=S((t+.1)/.45); p=c+V((r+.03,-.02,.03)); return dict(Right=dict(at=V((2.45,-3.45,1.45)).lerp(p+V((.10,.0,-.02)),u),dir=V((-.45,.10,.85)),palm=V((-1,0,-.1)),pole=V((.3,-.8,-.6)),grip=14),Left=dict(at=a.world(t)@(a.head['Spine2']+V((.12*1.24,-.36*1.24,-.36))),dir=V((-.5,-.6,-.1)),palm=V((0,0,-1)),pole=V((.3,.8,-.6)),grip=16))
def mess(R):
    a=R.A['c']; h=a.p; R.W.smear(h,R.W.WHT,[(.04,.02,1.5),(-.12,-.16,1.1),(.13,-.24,1.0)]); R.W.stain(h,R.W.WHT,[(.03,.0,.4),(-.12,-.10,1.3),(.12,-.18,2.2),(-.04,-.27,.2),(.16,.03,1.7)],5,1.25)
def sweater(R):
    """a cream turtleneck on a hanger"""
    m=R.W.rib('KnitS',R.W.CREAM,60,1.); e=R.S.shirt(m,1.,3,btn=False,name='sweater'); a=R.A['w']; me,_=R.W.tube(R.W.folds([(-.03,.075,.045,0),(.0,.070,.042,0),(.12,.072,.044,0),(.125,.066,.038,0)]),R.W.rib('KnitS2',R.W.CREAM,30,1.4),'collar'); o=R.Q.link(R.sc and __import__('bpy').data.objects.new('collar',me)); o.parent=e
    def M(t): g=a.grip('Right',t).translation; W=a.world(t).to_quaternion().to_matrix().to_4x4(); W.translation=g+V((0,0,-.16)); return W@Matrix.Rotation(.04*sin(t*2.4),4,'X')
    place(R,e,M)
def off(clip,x,y,sp):
    """walks off the end and goes on walking for as long as he can"""
    from mocap import clip as K; k=K(clip); SC=1.334 if x<-.4 else 1.086; y_=lambda t:y+k.sample(.6+t*sp)[0][0][1]*SC-k.sample(.6)[0][0][1]*SC
    te=next(t for t in np.arange(0,4,.02) if y_(t)<END-.12)
    H=RZ+(1.12 if x<-.4 else .95)
    def fl(t): u=max(0,t-te); return V((0,y_(min(t,te))-2.1*min(u,.62)-y_(t),-min(H-.27,4.9*u*u))),Quaternion((1,0,0),min(1.50,3.2*u*u+1.1*u)),V((x,y_(t),H))
    return walk(clip,x,y,.6,sp,look='neck',look_at=at(x,-12,2.2,w=.8),fling=fl,lid=26)
def pop(R,t0):
    """the collar gives up"""
    a=R.A['c']; o=a.p.parts['neck']
    for f in R.fr: R.hide(o,R.T(f)<t0,f)
    r=random.Random(2); m=R.W.rib('KnitC',R.W.CREAM,34,1.6); import bpy
    for i in range(46):       # bits of wool
        q=R.Q.prim('box',(0,0,0),(r.uniform(.02,.07),r.uniform(.02,.06),.006),m,bevel=.002,name='wool'); d=V((r.gauss(0,1),r.gauss(-.6,.8),r.gauss(.5,.7))).normalized()*r.uniform(1.5,4.2); c=a.mouth(t0)+V((0,.05,-.08)); w=[r.uniform(-9,9) for _ in range(3)]
        def M(t,d=d,c=c,w=w): u=max(0,t-t0); p=c+d*(1-math.exp(-2.6*u))/2.6*1.4+V((0,0,-1.6*u*u)); p.z=max(.01,p.z); return Matrix.Translation(p)@Matrix.Rotation(w[0]*u,4,'X')@Matrix.Rotation(w[1]*u,4,'Y')@Matrix.Rotation(w[2]*u,4,'Z')
        place(R,q,M,lambda t:t>=t0)
    for i,(p,n) in enumerate([((-.2,-5.4,1.7),26),((2.2,-3.6,1.6),16),((-2.6,-3.4,1.6),16),((-.6,-3.4,3.4),12)]): R.D.burst(R.fr,R.T,t0,lambda t:a.mouth(t)+V((0,.02,-.05)),lambda t,p=p:V(p),n=n,dur=.12,speed=5.,spread=.30,seed=i+3,nuts=3,dust=240,haze=3)
def served(R):
    a=R.A['n']; h=a.p; k=.72
    for i,(x,z,an) in enumerate([(.02,.105,.3),(-.05,.01,1.2)]): o,_=R.D.draped(h,x*k,h.sk_mouth.z+z*k,an,i+2)
    r=random.Random(4)
    for i,(x,y,z,p,y_) in enumerate([(2.16,-.22,.512,.0,.2),(2.05,-.33,.516,.1,1.),(2.10,-1.62,.56,.1,.4),(2.02,-1.20,.55,.0,1.4),(1.75,-2.0,.012,0,2.),(1.62,-1.55,.012,0,1.7),(2.6,-1.75,.012,0,.7),(3.0,-.9,.012,0,1.2)]): o=R.D.slice_obj(i); o.location=(x,y,z); o.rotation_euler=(p,.1*(i%3),y_); o.scale=(1.35,1.35,.8)
def shield(R,t0):
    a=R.A['w']
    def M(t): g=(a.grip('Right',t).translation); d=V((0,1,.10)).normalized(); q=d.to_track_quat('Z','X').to_matrix().to_4x4(); q.translation=g+V((0,0,0)); k=math.exp(-5*max(0,t-1.95))*(t>1.95); q.translation+=V((0,-.10*k*abs(sin(t*30)),0)); return q@Matrix.Scale(1.15,4)
    brolly(R,up=(t0,t0+.14),col=RED,M=M)
def sprinkle(R):
    """nutmeg in the light, coming down slowly on one very large eye"""
    r=np.random.default_rng(5); import bpy; m=R.Q.mat('NutDust',(.34,.19,.085),.9); c=R.A['w'].mouth(1.5); n=2600; P0=np.stack([r.normal(0,.13,n),r.normal(.10,.12,n),r.uniform(.05,1.15,n)],1)+np.array([c.x,c.y,c.z+.02]); sz=r.uniform(.0008,.0022,n); tet=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])*.8; ph=r.uniform(0,6.3,(n,2))
    o=R.base.mesh('dust',np.zeros((n*4,3)),[(i*4+a,i*4+b,i*4+q) for i in range(n) for a,b,q in((0,1,2),(0,2,3),(0,3,1),(1,3,2))],m,False)
    def tick(t):
        P=P0.copy(); P[:,2]-=.34*t+.02; P[:,0]+=.02*np.sin(t*2+ph[:,0]); P[:,1]+=.02*np.sin(t*1.7+ph[:,1]); d=P-np.array([c.x,c.y-.158,c.z]); l=np.linalg.norm(d,axis=1,keepdims=True); k=(l<.160)[:,0]; P[k]=np.array([c.x,c.y-.158,c.z])+d[k]/np.maximum(l[k],1e-6)*.160; o.data.vertices.foreach_set('co',(P[:,None]+tet[None]*sz[:,None,None]).astype(np.float32).ravel()); o.data.update()
    R.tick.append(tick); nu=[R.D.nut() for _ in range(3)]
    for i,q in enumerate(nu): place(R,q,lambda t,i=i:Matrix.Translation((c.x-.16+.17*i,c.y+.20-.05*i,c.z+.55+.18*i-.36*t))@Matrix.Rotation(t*2+i,4,'X')@Matrix.Scale(1.2,4))
def well(R):
    """the eye fills up from below: a skin of water on the eyeball, thickest at the bottom, held up by the lower lid"""
    import bpy; from ew import R as ER
    a=R.A['w']; na,ne=61,28; A_=np.linspace(-1.25,1.25,na); F=[(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j) for i in range(ne-1) for j in range(na-1)]; o=R.base.mesh('well',np.zeros((na*ne,3)),F,R.S.water(),True)
    def tick(t):
        u=S((t-.45)/1.95); top=-.62+.78*u; g=S((top+.40)/.30); o.hide_render=u<=0; W=a.world(t).to_3x3(); p=a.point('Head',a.p.c,t); q=(a.point('Head',a.p.c+V((0,-.1,0)),t)-p).normalized(); up=(a.point('Head',a.p.c+V((0,0,.1)),t)-p).normalized(); sd=q.cross(up); P=[]
        for i in range(ne):
            k=i/(ne-1)
            for x in A_:
                lv=top+.030*sin(5*x+t*9)*u-.16*abs(x)**3*.4; e=lv+(-1.0-lv)*k; r=ER*(1.012+.022*min(1,k*9)**.5)+.052*g*sin(pi*min(1,k*1.05))**1.2*cos(x*.95)**2*(1+.10*sin(t*21+k*5))
                P.append(p+r*(q*(cos(e)*cos(x))+sd*(cos(e)*sin(x))+up*sin(e)))
        o.data.vertices.foreach_set('co',np.array(P,np.float32).ravel()); o.data.update()
    R.tick.append(tick)
def onetear(R,t0):
    audience_brollies(R,who='nkg'); a=R.A['w']; o=R.S.tear(); p1=a.point('Head',a.p.c,.6)+V((.02,-.16,-.10))
    def M(t): u=S(t/1.1); s=.18+.80*u; v=max(0,t-1.2); p=p1+V((0,-.10*u-.32*S((t-.9)/.4),-.42*u)); p.z=max(RZ+.05,p.z-4.9*v*v); j=.05*sin(t*17)*u; return Matrix.Translation(p)@Matrix.Diagonal((s*(1+j),s*(1+j),s*(1-j),1))
    place(R,o,M,lambda t:t<t0); flood(R,(-.28,.40),t0-.06,v=4.6,level=1.0,crest=1.0)
    s=R.snail; base_=s.pos; F=R.F
    def pos(t):
        p=base_(t); u=t-t0-.25
        if u>0: p=V((p.x+.1*u,p.y-3.6*u,max(p.z,F.height(p.x,p.y-3.6*u,t)-.12)))
        return p
    s.pos=pos; s.bake(R.fr,R.T,[]); d=R.dummy; d._memo.clear(); d.bake(R.fr)
def surf(R):
    F=flood(R,(-.28,1.6),-.55,v=4.4,level=1.05,crest=.9); s=R.snail; b=V((.75,-2.0,0))
    def pos(t): y=-2.4-2.3*t; x=.62-.20*t; return V((x,y,max(.0,F.height(x,y,t)-.10+.05*sin(t*7))))
    s.pos=pos; s.bake(R.fr,R.T,[]); d=R.dummy; d._memo.clear(); d.bake(R.fr)
def wethem(R,ding=2.75):
    till(R,4.6,ding=ding); a=R.A['h']; h=a.p; m=h.parts['hair'].data.materials[0].node_tree.nodes['Principled BSDF']; m.inputs['Roughness'].default_value=.12; m.inputs['Coat Weight'].default_value=1.
    for g in list(h.garments): q=h.parts[g].data.materials[0].node_tree.nodes['Principled BSDF']; q.inputs['Roughness'].default_value=.55; q.inputs['Coat Weight'].default_value=0.; q.inputs['Specular IOR Level'].default_value=.75
    sk=h.parts['body'].data.materials[0].node_tree.nodes['Principled BSDF']; sk.inputs['Coat Weight'].default_value=1.; sk.inputs['Coat Roughness'].default_value=.05
    r=random.Random(3)
    for i in range(26):
        o=R.S.tear(); x,y,z=r.uniform(4.45,5.0),r.uniform(-3.5,-2.5),r.uniform(1.3,1.9); q=r.uniform(0,1.1)
        for f in R.fr: u=(R.T(f)+q)%1.1; o.location=(x,y,z-4.9*max(0,u-.4)**2); o.scale=(.020*min(1,u*3),)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
def own(R):
    """he has done it again, to himself; and one slice has found the eye"""
    a=R.A['c']; h=a.p; v=R.W.smear(h,R.W.TUN,[(.04,.0,1.5),(-.11,-.18,1.1),(.12,-.26,1.0)])
    for q,x in((0,0.),(.20,0.),(.42,1.),(9,1.)): v.outputs[0].default_value=x; v.outputs[0].keyframe_insert('default_value',frame=round(q*24)+1)
    L=R.W.stain(h,R.W.TUN,[(.03,.03,.4),(-.12,-.08,1.3),(.12,-.14,2.2),(-.04,-.25,.2),(.16,.06,1.7),(-.02,-.40,2.6)],5,1.3)
    for i,o in enumerate(L):
        for f in R.fr: R.hide(o,R.T(f)>=.24+.05*i,f)
    w=R.A['w']; from ew import R as ER; o=R.D.slice_obj(4)
    def M(t): W=w.world(t).to_3x3(); p=w.point('Head',w.p.c,t); d=(w.point('Head',w.p.c+V((-.018,-ER*1.10,.022)),t)-p); n=d.normalized(); q=n.to_track_quat('Z','Y').to_matrix().to_4x4(); q.translation=p+d+V((0,0,-.030*S((t-.9)/1.6))); return q@Matrix.Rotation(.5,4,'Z')@Matrix.Scale(1.15,4)
    place(R,o,M,lambda t:t>=.34); drops(R,((-1.6,1.6),(-.9,1.6),(1.6,3.0)),34)
# ------------------------------------------------ the film
SHOTS=[
 dict(id='S01',s=4.2,title=(1.5,4.2),board=[1.6],name="Madame Hem's",size='Wide',vo=[],what='A quiet clothes shop with a runway where the fitting rooms should be. TRY IT ON. WALK IT OUT. A snail is already walking out in something, very slowly. The blind Cyclops taps his way in.',
  who=dict(c=C(look='tunic',clip='att',t0=.3,time=.74,at=(-1.15,-3.85),yaw=80,lean=lambda t:(4,0),hands=hands(L=H([.24,.42,-.22],(0,1,-.2),(-1,0,0),75)),look_at=at(4.5,-3.3,1.8,w=.5)),h=HM(look_at=at(1.,-4.5,1.9)),**crowd((.9,3.,1.2))),
  goat=dict(turn=[[0,-.3]]),snail=SN(3.6),do=lambda R:(till(R,.3),cane(R)),
  cam=dict(at=seq([0,(-3.1,-6.0,1.75)],[4.2,(-2.7,-5.9,1.72)]),look=seq([0,(.75,.0,1.40)],[1.2,(.8,.0,1.4)],[4.2,(1.55,.0,1.40)]),lens=23,fstop=11,focus=(0,-2,1.5))),
 dict(id='S02',s=4.4,board=[1.6],name='One clean shirt',size='Medium',vo=[],sub=[('Good morning. One clean shirt, please.',.45,3.6)],what='The blind Cyclops has pastrami down his front. All he wants is one clean shirt. He asks nicely. Then he takes a breath.',
  who=dict(c=C(look='tunic',at=(2.92,-3.10),yaw=90,hands=hands(**FOLD),look_at=at(4.7,-3.05,1.62,w=.7),face={'smile':seq([0,.7],[3.2,.8],[3.6,0]),'hope':seq([.2,.2],[1.4,.5],[3.3,0]),'puff':seq([3.6,0],[4.0,1.]),'brow_up':seq([0,.3],[4.0,.9])},lid=seq([0,32],[3.4,32],[4.0,24]),lean=lambda t:(6-5*S((t-3.4)/.5),0)),**{k:v for k,v in crowd((.9,3.,1.2)).items() if k!='k'}),
  goat=dict(turn=[[0,-.2]]),snail=SN(3.35),do=lambda R:cane(R,((2.62,-3.55,1.18),(2.55,-3.62,.012))),
  cam=dict(at=seq([0,(4.95,-3.92,1.78)],[4.4,(4.75,-3.80,1.80)]),look=(2.72,-2.92,1.60),lens=33,fstop=4.5,focus='c')),
 dict(id='S03',s=2.8,board=[1.15],name='Pastrami. And nutmeg',size='Side on, slow motion',vo=[],what='What comes out is pastrami. And nutmeg. It goes past Madame Hem and lands on a clean shirt.',
  who=dict(c=C(look='tunic',at=(2.92,-3.30),yaw=90,time=.1,hands=hands(**FOLD),look_at=at(5.2,-3.45,1.6,w=.7),lean=blow(.4,1.5),face=spit(.4,1.5),lid=lidspit(.4,1.5)),h=HM(at=(4.74,-2.45),yaw=-100,look_at=glance((0,(2.9,-3.3,1.85)),(1.0,(5.2,-3.6,1.45))),blinks=[])),
  do=lambda R:(till(R,.3),splats(R,5.215,[(-3.60,1.61,.3,.95),(-3.72,1.45,1.2,1.15),(-3.56,1.37,2.1,1.35),(-2.98,1.57,.8,1.5),(-3.08,1.41,1.9,1.7),(-4.22,1.49,.2,1.9)])),
  blast=[dict(to=(5.22,-3.55,1.16),t0=.4,slow=.26,n=34,dust=700,haze=6,nuts=7,dur=.36,speed=6.,spread=.05,vanish=False,stop=1.)],
  cam=dict(at=seq([0,(3.55,-5.85,1.68)],[2.8,(3.70,-5.75,1.66)]),look=(3.98,-3.1,1.55),lens=29,fstop=8,focus=(3.9,-3.2,1.6))),
 dict(id='S04',s=3.0,board=[1.2],name='You stain it, you buy it',size='Medium',vo=[('h1',.45)],what='Madame Hem has rules. "You stain it, you buy it." DING.',
  who=dict(h=HM(look_at=at(2.9,-3.2,1.95),hands=hands(R=POINT(.15),L=H([.13,.33,-.30],(-.5,.8,-.2),(0,-.2,-1),16)))),do=lambda R:(till(R,.5,ding=2.3),splats(R,5.215,[(-3.60,1.56,.3,0),(-3.72,1.40,1.2,0),(-3.56,1.32,2.1,0),(-2.98,1.52,.8,0),(-3.08,1.36,1.9,0),(-4.22,1.44,.2,0)])),
  cam=dict(at=seq([0,(2.75,-3.75,1.62)],[3.0,(2.90,-3.70,1.62)]),look=(4.9,-3.02,1.66),lens=31,fstop=5,focus='h')),
 dict(id='S05',s=2.0,board=[.8],name='I saw that',size='Close-up',vo=[('w1',.45)],what='Next in line: Eye Witness. He has one shirt to buy, and he has seen everything. "I saw that."',
  who=dict(w=E(look='suit',at=(1.55,-3.30),yaw=90,look_at=at(3.2,-3.35,1.75,w=.6),face={'shock':seq([0,.8],[1.4,.5])},pupil=lambda t:.62,gaze=lambda t:(0,3),hands=hands(R=H([.10,.40,.12],(-.2,.9,.2),(-1,0,0),75)))),goat=dict(turn=[[0,-.4]]),snail=SN(3.0),do=lambda R:held_shirt(R),
  cam=dict(at=seq([0,(3.0,-3.60,1.58)],[2.,(2.92,-3.58,1.58)]),look=(1.5,-3.24,1.44),lens=33,fstop=3.5,focus='w')),
 dict(id='S06',s=4.4,board=[.95],name="That's my eye",size='Two-shot',vo=[('w2',2.15)],what='The Cyclops feels for the voice and finds a face. It is mostly eye. Squeak, squeak. "That\'s my eye."',
  who=dict(c=C(look='tunic',at=(2.72,-3.25),yaw=-90,look_at=at(1.6,-3.25,1.75,w=.6),lean=lambda t:(12,0),face={'hope':seq([1.4,0],[2.,.6]),'brow_up':seq([0,.4],[1.3,.9])},hands=lambda t,a:pat(t,a)),w=E(look='suit',at=(1.78,-3.25),yaw=90,look_at=at(3.0,-3.95,1.70,w=.7),face={'blink':lambda t:.55*max(math.exp(-((t-.75)/.14)**2),math.exp(-((t-1.30)/.14)**2))+.15*(t<1.6),'worry':.7},pupil=lambda t:.55+.3*S((t-1.7)/.4),gaze=lambda t:(5,12*S((t-1.7)/.3)))),snail=SN(2.8),goat=dict(turn=[[0,-.5]]),
  cam=dict(at=seq([0,(2.30,-5.75,1.72)],[4.4,(2.32,-5.45,1.74)]),look=(2.34,-3.2,1.68),lens=38,fstop=5,focus=(2.2,-3.25,1.7))),
 dict(id='S07',s=3.4,board=[1.2],name='How do I look?',size='Close-up',vo=[],sub=[('An eye! Perfect. How do I look?',.35,2.6)],what='A blind man who needs a shirt has met a man who is all eye. He is so happy. He takes a breath.',
  who=dict(c=C(look='tunic',at=(2.98,-3.25),yaw=-90,look_at=at(1.6,-3.35,1.75,w=.7),hands=hands(**FOLD),lean=lambda t:(7-5*S((t-2.5)/.5),0),face={'smile':seq([0,.3],[.4,1.],[2.5,.9],[2.8,0]),'hope':seq([0,.3],[.5,.8],[2.5,.6],[2.7,0]),'puff':seq([2.6,0],[3.1,1.]),'brow_up':seq([0,.6],[3.,1.])},lid=seq([0,36],[2.5,36],[3.1,24])),w=E(look='suit',at=(1.72,-3.25),yaw=90,look_at=at(3.0,-3.25,1.85,w=.8))),
  do=lambda R:(till(R,.5)),cam=dict(at=seq([0,(1.02,-3.72,1.98)],[3.4,(1.12,-3.70,1.97)]),look=(2.95,-3.12,1.80),lens=38,fstop=4,focus='c')),
 dict(id='S08',s=2.0,board=[.75],name='A quick thinker',size='Medium',vo=[],what='Eye Witness holds up his clean shirt just in time. It was a clean shirt. DING.',
  who=dict(w=E(look='suit',at=(1.72,-3.25),yaw=90,look_at=at(3.0,-3.25,1.80,w=.8),lean=lambda t:(-3-6*math.exp(-6*max(0,t-.35))*(t>.35),0),hands=hands(R=H([.02,.46,.14],(-.1,.9,.35),(-1,0,0),75),L=H([.24,.20,-.02],(.1,.6,.8),(0,1,0),10)),face={'shock':seq([0,.6],[.9,1.]),'worry':.3},pupil=lambda t:.5,gaze=lambda t:(0,-14*S((t-1.0)/.25)))),snail=SN(2.55),
  do=lambda R:held_shirt(R,splat=.32),blast=[dict(to=(1.75,-3.25,1.45),t0=.02,src=lambda t:V((3.3,-3.25,1.82)),n=18,dust=300,haze=3,nuts=4,dur=.25,speed=7.,spread=.10,stop=.8)],
  cam=dict(at=(3.35,-4.05,1.62),look=(1.72,-3.14,1.40),lens=35,fstop=4.5,focus='w')),
 dict(id='S09',s=3.0,board=[1.5],name='Walk it out',size='Medium',vo=[('h2',.5)],what='There are no fitting rooms. "Try it on. Walk it out." Everybody walks.',
  who=dict(h=HM(at=(4.76,-2.75),yaw=-128,look_at=glance((0,(2.9,-3.3,1.9)),(1.25,(0,3.,1.4))),hands=hands(R=H([.30,.46,.02],(.35,.9,.05),(0,-.2,-1),8,w=lambda t:S((t-1.0)/.3),pole=(.8,-.3,-.7)),L=H([.13,.33,-.30],(-.5,.8,-.2),(0,-.2,-1),16)))),do=lambda R:till(R,.8),
  cam=dict(at=seq([0,(3.25,-4.55,1.62)],[3.,(3.30,-4.45,1.62)]),look=(4.42,-2.72,1.42),lens=36,fstop=5,focus='h')),
 dict(id='S10',room=dict(dim=.2),fillk=.75,s=4.0,board=[3.1],name='Look one',size='Wide',vo=[],what='Look one. The curtain, the lights, the music. The Cyclops walks like he was born up there. He goes round the snail.',
  who=dict(c=walk('strut',-.42,4.4,0.,1.,look='white',look_at=at(-.3,-6,2.4,w=.8),face={'smile':.35,'brow_up':.3},lid=26),w=E(look='suit',at=(-1.55,-2.75),yaw=170,look_at=at(-.4,1.5,2.1)),**crowd((-.4,1.8,2.1))),goat=dict(turn=[[0,.4]]),snail=SN(2.2),
  cam=dict(at=seq([0,(.15,-4.9,.98)],[4.,(.10,-3.75,1.05)]),look=seq([0,(-.02,1.,1.68)],[4.,(-.05,1.,1.72)]),lens=29,fstop=8,focus='c')),
 dict(id='S11',room=dict(dim=.2),fillk=.75,s=2.2,board=[1.1],name='He has it',size='Medium, moving with him',vo=[],what='From the side. He cannot see a thing, and he is magnificent.',
  who=dict(c=walk('strut',-.42,1.6,1.2,1.,look='white',look_at=at(-.4,-6,2.35,w=.9),face={'smile':.3,'brow_up':.3},lid=24),n=nana(look_at=lambda t:(V((-.4,1.4-1.1*t,2.2)),.9))),goat=dict(turn=[[0,.4]]),snail=SN(2.0),
  cam=dict(at=lambda t:(-2.75,-.15-1.12*t,2.02),look=lambda t:(-.42,1.35-1.12*t,1.98),lens=32,fstop=4.5,focus='c')),
 dict(id='S12',s=3.0,board=[1.7],name="It's beautiful",size='Close-up',vo=[('w3',.9)],what='At the end of the runway, Eye Witness opens up completely. "It\'s... beautiful."',
  who=dict(w=E(look='suit',at=(-.42,-3.35),yaw=180,look_at=at(-.42,-1.6,2.35,w=.5),face={'shock':seq([0,.1],[.8,.9])},pupil=lambda t:.8+1.0*S((t-.25)/.8),gaze=lambda t:(0,16),hands=hands(L=H([.06,.24,-.05],(-.7,.2,.7),(0,-1,0),24),R=H([.06,.24,-.09],(-.7,.2,.7),(0,-1,0),24)))),
  cam=dict(at=seq([0,(-.20,-2.15,1.78)],[3.,(-.24,-2.32,1.74)]),look=(-.42,-3.35,1.58),lens=34,fstop=3.2,focus='w')),
 dict(id='S13',room=dict(dim=.2),fillk=1.1,s=3.6,board=[1.0,2.85],name='And how do I look?',size='Medium',vo=[],sub=[('How do I look?',.4,1.9)],what='He strikes a pose, and has to ask. So he tells the whole front row about it.',
  who=dict(c=C(look='white',at=(-.42,-1.75),yaw=0,z=RZ,look_at=at(-.42,-3.4,1.8,w=.7),hands=hands(R=H([.29,.10,-.26],(-.6,.5,-.5),(-.6,-.2,-.7),18,pole=(1,-.4,.1)),L=HANG),lean=lambda t:(blow(2.5,.8)(t)[0]-3,4),face={**spit(2.5,.8),'smile':seq([0,.8],[1.7,.8],[2.0,0]),'hope':seq([.2,.2],[.6,.6],[1.8,0])},lid=lidspit(2.5,.8,34)),n=nana(look_at=at(-.4,-1.7,2.3,w=.9)),k=kay(look_at=at(-.4,-1.7,2.3,w=.9))),goat=dict(turn=[[0,.5]]),snail=SN(1.7),
  blast=[dict(to=(-.25,-4.9,1.55),t0=2.5,n=34,dust=600,haze=5,nuts=7,dur=.7,speed=6.,spread=.16,slow=.55)],
  cam=dict(at=seq([0,(.10,-4.95,1.62)],[2.2,(.04,-4.72,1.64)]),look=(-.32,-1.7,1.98),lens=35,fstop=6,focus='c')),
 dict(id='S14',s=2.8,board=[1.1],name='It was beautiful',size='Two-shot',vo=[('w4',.8)],what='A moment ago it was a white jacket. Eye Witness only says what he saw. "It was beautiful." DING.',
  who=dict(c=C(look='white',at=(-.42,-1.85),yaw=-28,z=RZ,look_at=at(-.42,-3.4,1.7,w=.7),hands=hands(R=HANG,L=HANG),face={'smile':.6,'hope':.5},stains=1),w=E(look='suit',at=(-.42,-3.15),yaw=218,look_at=at(-.42,-1.85,2.25,w=.6),face={'worry':.8,'blink':.25},pupil=lambda t:.75,gaze=lambda t:(0,10)),n=nana(look_at=at(-.4,-1.8,2.1))),goat=dict(turn=[[0,.4]]),do=lambda R:mess(R),
  cam=dict(at=seq([0,(-3.35,-4.05,1.78)],[2.8,(-3.22,-3.98,1.78)]),look=(-.42,-2.35,1.76),lens=34,fstop=5.6,focus=(-.42,-2.6,1.8))),
 dict(id='S15',s=1.4,board=[.9],name='DING',size='Insert',vo=[],what='The register keeps count. The receipt goes over the edge of the counter.',do=lambda R:till(R,1.15,ding=.45),
  cam=dict(at=(2.72,-3.62,1.42),look=(3.98,-2.80,1.12),lens=42,fstop=5,focus=(3.9,-2.75,1.15))),
 dict(id='S16',room=dict(dim=.2),fillk=1.,fillt=1.8,s=2.0,board=[1.0],name='Look two',size='Wide',vo=[],what='Look two: florals. He asks. DING.',
  who=dict(c=walk('cat',-.42,1.6,.9,1.05,look='floral',look_at=at(-.3,-6,2.3,w=.85),face={**spit(1.45,.5),'smile':seq([0,.6],[1.,0.])},lid=lidspit(1.45,.5,26)),**crowd((-.4,0,2.0))),goat=dict(turn=[[0,.4]]),snail=SN(1.45),blast=[dict(to=(.3,-4.6,1.6),t0=1.45,n=26,dust=300,haze=4,nuts=5,dur=.4,speed=7.,spread=.15)],
  cam=dict(at=seq([0,(-.95,-4.35,.95)],[.7,(-.95,-4.5,.95)],[2.,(-.98,-5.75,1.0)]),look=(-.16,-.2,1.62),lens=30,fstop=7,focus='c')),
 dict(id='S17',room=dict(dim=.2),fillk=.75,s=2.0,board=[.9],name='Look three',size='Medium wide',vo=[],what='Look three: country. Eye Witness has got into it now. DING.',
  who=dict(c=walk('strut',-.80,1.3,.2,1.05,look='work',look_at=at(-.8,-6,2.3,w=.85),face={**spit(1.45,.5),'smile':seq([0,.6],[1.,0.])},lid=lidspit(1.45,.5,26)),w=walk('strut',.12,1.3,.2,1.05,look='work',look_at=at(.1,-6,2.0,w=.8),pupil=lambda t:.9,face={'frown':.3}),k=kay(look_at=at(-.4,0,2.),face={'disgust':1.}),e=nel(look_at=at(-.4,0,2.))),snail=SN(1.35),blast=[dict(to=(-1.6,-4.6,1.6),t0=1.45,n=26,dust=300,haze=4,nuts=5,dur=.4,speed=7.,spread=.15)],
  cam=dict(at=seq([0,(.75,-3.95,1.15)],[2.,(.78,-4.75,1.15)]),look=(-.30,-.2,1.62),lens=31,fstop=7,focus='c')),
 dict(id='S18',room=dict(dim=.2),fillk=.75,s=3.0,board=[1.9],name='Look four',size='Wide',vo=[],what='Look four: evening. Nobody says a word. For nearly a second. DING.',
  who=dict(c=walk('cat',-.86,3.4,.6,.62,look='zebra',look_at=at(-.8,-6,2.3,w=.85),face={**spit(2.45,.5),'smile':0},lid=lidspit(2.45,.5,22)),w=walk('cat',.14,2.95,.6,.62,look='zebra',look_at=at(.1,-6,2.0,w=.8),pupil=lambda t:.8,face={'frown':.6}),**crowd((-.3,.3,2.0))),goat=dict(turn=[[0,.4]]),snail=SN(1.2),blast=[dict(to=(-.6,-4.9,1.4),t0=2.45,n=30,dust=300,haze=4,nuts=5,dur=.4,speed=7.,spread=.18)],
  cam=dict(at=seq([0,(-.36,-4.5,.92)],[3.,(-.36,-4.75,.92)]),look=(-.36,.2,1.50),lens=32,fstop=8,focus='c')),
 dict(id='S19',s=1.5,board=[.9],name='DING. DING. DING.',size='Insert',vo=[],what='The receipt has reached the floor.',do=lambda R:till(R,4.6,ding=.3),
  cam=dict(at=(2.10,-4.05,.80),look=seq([0,(3.68,-2.98,.95)],[.25,(3.68,-2.98,.95)],[1.0,(3.68,-2.98,.30)]),lens=30,fstop=6,focus=(3.65,-3.0,.5))),
 dict(id='S20',s=2.8,board=[1.3],name='Cover the mouth',size='Close-up',vo=[('w5',.9)],what='Eye Witness has seen the problem. He has an idea, and it is a turtleneck. "Cover the mouth."',
  who=dict(w=E(look='suit',at=(1.35,-3.85),yaw=60,look_at=at(2.6,-5.0,1.8,w=.7),face={'frown':seq([0,.9],[.6,0]),'shock':seq([.5,0],[.8,.9])},pupil=lambda t:.6+.5*S((t-.5)/.3),gaze=lambda t:(-6,8),hands=hands(R=H([.10,.40,.12],(-.2,.9,.2),(-1,0,0),75)))),do=lambda R:sweater(R),
  cam=dict(at=seq([0,(2.95,-5.15,1.58)],[2.8,(2.88,-5.05,1.58)]),look=(1.42,-3.72,1.36),lens=33,fstop=3.5,focus='w')),
 dict(id='S21',room=dict(dim=.2),fillk=.75,s=2.6,board=[1.2],name='Look five',size='Medium',vo=[],what='Look five: turtlenecks. His covers the mouth. The other one covers the whole head, because it is all eye.',
  who=dict(c=C(look='neck',at=(-.80,4.35),yaw=6,z=RZ,look_at=at(-.7,-3,2.3,w=.7),hands=hands(R=HANG,L=HANG),lid=30),w=E(look='neck',at=(.02,4.35),yaw=-6,z=RZ,look_at=lambda t:(V((-.4,0,2.)).lerp(V((3.,3.6,2.1)),S((t-.8)/.35)-S((t-1.8)/.35)),.9),lean=lambda t:(3+8*(math.exp(-((t-1.35)/.13)**2)+math.exp(-((t-1.65)/.13)**2)),0),hands=hands(R=HANG,L=HANG))),snail=SN(.9),
  cam=dict(at=seq([0,(-.36,1.10,2.02)],[2.6,(-.36,1.35,2.02)]),look=(-.38,4.35,1.96),lens=38,fstop=5,focus='c')),
 dict(id='S22',room=dict(dim=.2),fillk=.75,s=3.0,board=[1.4],name='Neither of them can see',size='Wide, moving back',vo=[],what='Two men who cannot see walk side by side, in step, beautifully.',
  who=dict(c=walk('cat',-.86,3.5,.55,.85,look='neck',look_at=at(-.8,-9,2.3,w=.85),lid=26),w=walk('cat',.10,3.1,.55,.85,look='neck',look_at=at(.1,-9,2.,w=.8)),**{k:v for k,v in crowd((-.3,0,2.0)).items() if k!='e'}),goat=dict(turn=[[0,.4]]),snail=SN(.75),
  cam=dict(at=lambda t:(-.36,-1.95-1.35*t,1.15),look=lambda t:(-.36,2.6-1.35*t,1.55),lens=30,fstop=8,focus='c')),
 dict(id='S23',s=2.8,board=[1.35,2.5],name='The end of the runway',size='Wide, side on',vo=[],what='The runway ends. They do not. CRASH.',
  who=dict(c=off('cat',-.86,.15,1.35),w=off('cat',.10,.15,1.35),k=kay(look_at=lambda t:(V((-.4,-.2-1.5*min(t,2.2),2.0)).lerp(V((-.4,-3.1,.3)),S((t-1.45)/.25)),.9))),snail=SN(.6),
  cam=dict(at=(-3.95,-4.35,1.45),look=(.0,-2.35,1.10),lens=24,fstop=9,focus=(-.4,-2.6,1.2),shake=lambda t:.03*math.exp(-7*max(0,t-1.62))*(t>1.62))),
 dict(id='S24',s=2.8,board=[1.7],name='I saw nothing',size='Medium',vo=[('w6',.95)],what='Eye Witness comes up. For the first time in his life he has nothing to report. "I saw... nothing."',
  who=dict(w=E(look='neck',at=(.14,-3.05),yaw=0,root=lambda t:(0,0,-1.25*(1-S((t-.05)/.7))),floor=False,look_at=lambda t:(V((.14,-6,1.6)).lerp(V((-2.5,-6,1.6)),.5*sin(t*1.8)),.7),hands=hands(R=HANG,L=HANG)),n=nana(look_at=at(0,-2.9,1.2))),goat=dict(turn=[[0,.55]]),snail=SN(.4),
  cam=dict(at=(.05,-5.25,1.62),look=(.02,-2.6,1.50),lens=38,fstop=5,focus='w')),
 dict(id='S25',s=4.8,board=[2.75],name='The question',size='Two-shot',vo=[],sub=[('So... how did we look?',.5,2.5)],what='The Cyclops still has to know. This time it has nowhere to go. Eye Witness pulls his collar down and sees it.',
  who=dict(c=C(look='neck',at=(-.62,-3.05),yaw=8,look_at=at(.3,-4.4,1.75,w=.6),hands=hands(R=HANG,L=HANG),lid=seq([0,32],[2.2,32],[3.4,46]),face={'brow_up':seq([0,.4],[3.,1.]),'puff':.3,'bulge':lambda t:(1.9*S((t-1.0)/2.7)+.05*sin(t*23)*S((t-2.)/.6)) if t<4.05 else -.15}),w=E(look='neck',at=(.24,-3.05),yaw=-14,look_at=lambda t:(V((.2,-6,1.6)).lerp(V((-.62,-3.35,1.75)),S((t-2.3)/.3)),.8),face={'down':seq([1.75,0],[2.15,1.]),'shock':seq([2.3,0],[2.7,1.])},pupil=lambda t:1-.6*S((t-2.4)/.4),gaze=lambda t:(-10*S((t-2.4)/.3),0),hands=hands(R=H([.10,.17,.12],(-.3,.3,.9),(0,-1,0),70,w=lambda t:S((t-1.4)/.3)-S((t-2.3)/.3)),L=H([.10,.17,.12],(-.3,.3,.9),(0,-1,0),70,w=lambda t:S((t-1.4)/.3)-S((t-2.3)/.3))))),goat=dict(turn=[[0,.55]]),snail=SN(.2),do=lambda R:pop(R,4.05),
  cam=dict(at=seq([0,(-.18,-5.60,1.68)],[4.,(-.22,-5.20,1.70)]),look=seq([0,(-.18,-3.,1.56)],[4.,(-.28,-3.,1.60)]),lens=36,fstop=5.6,focus='c',shake=lambda t:.04*math.exp(-6*max(0,t-4.05))*(t>4.05))),
 dict(id='S26',s=2.2,board=[1.0],name='The front row',size='Medium',vo=[],what='The front row, wearing it. Nobody moves. The goat tries some. DING. DING. DING.',
  who=dict(n=nana(yaw=-120,look_at=at(-.5,-4.6,1.5,w=.6),face={'bored':.8},pastrami=1)),goat=dict(at=(2.55,-.35,0),yaw=-125,turn=[[0,-.1]],nod=lambda t:-.35+.25*sin(t*9)),do=lambda R:served(R),
  cam=dict(at=seq([0,(.95,-3.05,1.22)],[2.2,(1.02,-2.95,1.20)]),look=(2.32,-1.05,.90),lens=36,fstop=6,focus=(2.2,-1.2,1.1))),
 dict(id='S27',room=dict(dim=.2),fillk=.75,s=3.8,board=[3.2],name='Look six',size='Wide, slow motion',vo=[],what='Look six: they are ready for him now. So is the front row.',
  who=dict(c=walk('strut',-.84,3.6,.1,.62,look='rain',look_at=at(-.8,-9,2.3,w=.85),lid=22,face={'brow_down':.5}),w=walk('strut',.12,3.6,.1,.62,look='rain',look_at=at(.1,-9,2.,w=.8),pupil=lambda t:.8,face={'frown':.6}),n=nana(look_at=at(-.4,2,2.),hands=HOLD('R')),k=kay(look_at=at(-.4,2,2.),hands=HOLD('L')),e=nel(look_at=at(-.4,2,2.),hands=HOLD('L'))),goat=dict(turn=[[0,.4]]),snail=SN(-.1),do=lambda R:audience_brollies(R),
  cam=dict(at=seq([0,(-.36,-4.9,.95)],[3.8,(-.36,-4.3,.95)]),look=(-.36,1.,1.60),lens=31,fstop=8,focus='c')),
 dict(id='S28',s=3.6,board=[2.35],name='The test',size='Side on',vo=[],sub=[('How do I look?',.3,1.5)],what='He asks. Eye Witness opens his umbrella. Everything bounces off.',
  who=dict(c=C(look='rain',at=(-.30,2.75),yaw=0,z=RZ,look_at=at(-.3,.6,1.95,w=.7),hands=hands(**FOLD),lean=blow(1.9,.8),face={**spit(1.9,.8),'smile':seq([0,.5],[1.3,0])},lid=lidspit(1.9,.8,28)),w=E(look='rain',at=(-.30,.55),yaw=180,z=RZ,look_at=at(-.3,2.4,1.9,w=.6),lean=lambda t:(12,0),hands=hands(R=H([.04,.42,.02],(-.2,.9,.2),(-1,0,0),80),L=H([.02,.36,-.10],(-.2,.9,.2),(-1,0,0),80)))),snail=SN(-.35),do=lambda R:shield(R,1.25),
  blast=[dict(to=(-.30,1.98,2.1),t0=1.9,n=34,dust=500,haze=5,nuts=8,dur=.7,speed=6.,spread=.10,stop=.80,slow=.6,floor=RZ+.01)],
  cam=dict(at=seq([0,(-5.0,.75,1.95)],[3.6,(-4.8,.85,1.95)]),look=(-.3,1.62,1.92),lens=35,fstop=7,focus=(-.3,1.4,1.9))),
 dict(id='S29',s=4.2,board=[2.6],name='No stains',size='Medium',vo=[('w7',.7)],what='He looks. He looks again. "No stains. I see no stains!" He has never been this happy, and pushes his goggles up to see it better.',
  who=dict(w=E(look='rain2',at=(-.30,.55),yaw=180,z=RZ,look_at=lambda t:(V((-.3,2.4,1.5)).lerp(V((-.3,2.4,2.2)),.5+.5*sin(t*2.6)),.6),face={'shock':seq([.4,0],[1.2,.8]),'worry':0},pupil=lambda t:.9+.7*S((t-1.)/.8),gaze=lambda t:(6*sin(t*3.1),4+4*sin(t*2.3)),hands=hands(R=H([.24,.24,.10],(.2,.2,.95),(0,1,0),8),L=H([.24,.24,.10],(.2,.2,.95),(0,1,0),8)))),
  cam=dict(at=seq([0,(.28,2.35,2.18)],[4.2,(.20,2.15,2.15)]),look=(-.30,.55,2.02),lens=34,fstop=4,focus='w')),
 dict(id='S30',s=3.8,board=[1.7],name='One last thing',size='Close-up, slow motion',vo=[('w8',1.5)],what='One last thing comes down, slowly. "Oh no. Nutmeg."',
  who=dict(w=E(look='rain2',at=(-.30,.55),yaw=180,z=RZ,time=.1,look_at=at(-.3,2.0,3.3,w=.8),face={'shock':.8},pupil=lambda t:1.5-1.15*S((t-1.3)/.4),gaze=lambda t:(0,14))),do=lambda R:sprinkle(R),
  cam=dict(at=seq([0,(.10,1.72,2.62)],[3.8,(.02,1.50,2.58)]),look=(-.30,.55,2.22),lens=40,fstop=4,focus='w')),
 dict(id='S31',s=2.6,board=[1.7],name='Not the eye',size='Extreme close-up',vo=[],what='All of it, in the eye.',
  who=dict(w=E(look='rain2',at=(-.30,.55),yaw=180,z=RZ,time=.1,look_at=at(-.3,3.0,2.0,w=.8),lean=lambda t:(.8*sin(t*38)*S((t-.6)/.8),0),face={'blink':lambda t:.34*S((t-.3)/.5)+.10*sin(t*26)*S((t-.5)/.5),'worry':1.},pupil=lambda t:.38+.05*sin(t*21),gaze=lambda t:(1.5*sin(t*31),0))),do=lambda R:well(R),
  cam=dict(at=seq([0,(-.28,1.55,2.12)],[2.6,(-.28,1.38,2.12)]),look=(-.30,.55,2.12),lens=38,fstop=5,focus='w')),
 dict(id='S32',s=3.0,board=[1.3],name='That good?',size='Close-up',vo=[],sub=[('Are you crying? That good?',.5,2.7)],what='The Cyclops hears a sniff, and is deeply touched.',
  who=dict(c=C(look='rain',at=(-.30,2.35),yaw=0,z=RZ,look_at=at(-.1,.6,2.62,w=.85),hands=hands(R=H([.03,.20,-.02],(-.8,.1,.6),(0,-1,0),14,pole=(.8,-.2,-.8)),L=H([.10,.36,-.29],(-.75,.75,-.1),(-.1,-.3,-1),16)),face={'smile':.6,'hope':.7,'brow_sad':.8},lid=30)),
  cam=dict(at=seq([0,(.50,.62,2.12)],[3.,(.44,.75,2.12)]),look=(-.26,2.35,2.28),lens=40,fstop=3.5,focus='c')),
 dict(id='S33',s=3.8,board=[1.2,2.2],name='One tear',size='Wide',vo=[],what='One tear. It is a large eye. The front row looks up at its umbrellas, and then at the tear.',
  who=dict(c=C(look='rain',at=(-.55,2.6),yaw=0,z=RZ,look_at=at(-.3,.6,2.1,w=.7),hands=hands(**FOLD),face={'smile':.5}),w=E(look='rain2',at=(-.30,.95),yaw=20,z=RZ,look_at=at(.3,-2,1.6,w=.6),face={'worry':1.,'blink':.3},lean=lambda t:(16,0),pupil=lambda t:.5),n=nana(look_at=at(-.3,.3,1.9,w=.9),hands=HOLD('R')),k=kay(look_at=at(-.3,.3,1.9,w=.9),hands=HOLD('L'))),goat=dict(turn=[[0,.4]]),snail=SN(-.95,.0),do=lambda R:onetear(R,1.75),
  cam=dict(at=(-.3,-5.6,1.65),look=(-.18,.6,1.55),lens=28,fstop=9,focus=(-.3,.6,1.8),shake=lambda t:.03*S((t-1.8)/.1)*math.exp(-1.2*max(0,t-1.8)))),
 dict(id='S34',s=2.6,board=[1.2],name='Walk it out',size='Wide',vo=[],what='The snail, who has been walking out since this morning, is out. With the suit.',
  snail=dict(at=(.75,-2.3),yaw=6,v=0.,face={'shock':[[0,.8]],'smile':[[0,.9]]}),do=lambda R:surf(R),
  cam=dict(at=(-3.3,-1.0,2.35),look=(.25,-5.6,1.35),lens=27,fstop=9,focus=(.3,-4.5,1.4),shake=lambda t:.012)),
 dict(id='S35',s=5.6,board=[4.2],name='One clean shirt',size='Two-shot',vo=[('w9',.9)],what='Quiet. Dripping. The flood has washed the old shirt under his raincoat, and it is spotless. "I see... a clean shirt." It is the one he came in with.',
  who=dict(c=C(look='clean',at=(-.72,.35),yaw=12,z=RZ,look_at=at(-.5,-2.5,1.9,w=.5),hands=hands(R=H(seq([3.4,[.10,.36,-.30]],[4.0,[.06,.22,-.02]],[4.7,[.08,.22,-.22]],[5.4,[.05,.22,-.04]]),(-.8,.2,.1),(0,-1,0),10),L=H([.10,.34,-.29],(-.75,.75,-.1),(-.1,-.3,-1),16)),face={'smile':seq([3.4,.2],[4.1,1.]),'hope':seq([3.4,.2],[4.1,.9]),'brow_up':seq([3.4,.1],[4.1,.7])},lid=34),w=E(look='suit',at=(.22,.35),yaw=-30,z=RZ,look_at=at(-.6,-.2,2.0,w=.7),face={'worry':.8,'blink':.12},pupil=lambda t:.9+.5*S((t-1.4)/.5),gaze=lambda t:(-10,2))),goat=dict(turn=[[0,.5]]),do=lambda R:drops(R,((-1.6,1.6),(-.9,1.6),(1.6,3.0)),50),
  cam=dict(at=seq([0,(-.25,-2.75,1.90)],[5.6,(-.25,-2.40,1.92)]),look=(-.25,.35,1.86),lens=32,fstop=6,focus='c')),
 dict(id='S36',s=2.3,board=[.9],name='My own shirt',size='Close-up',vo=[],sub=[("My own shirt! It's clean!",.05,1.62)],what='It is the shirt he came in with. He has never been so happy. He looks down at it, and he has to say something.',
  who=dict(c=C(look='clean',at=(-.72,.35),yaw=8,z=RZ,look_at=glance((0,(-.62,-2.5,2.35)),(1.28,(-.68,-.55,1.45))),hands=hands(R=H(seq([0,[.12,.25,-.04]],[.22,[.14,.24,-.24]],[.46,[.12,.25,-.03]],[.70,[.15,.24,-.24]],[.95,[.12,.25,-.06]],[2.3,[.12,.25,-.10]]),(-.7,.2,.6),(0,-1,0),40),L=H(seq([0,[.13,.24,-.24]],[.22,[.12,.25,-.05]],[.46,[.14,.24,-.24]],[.70,[.12,.25,-.05]],[.95,[.13,.25,-.14]],[2.3,[.12,.25,-.12]]),(-.7,.2,.6),(0,-1,0),40)),face={'smile':seq([0,1.],[1.45,1.],[1.75,0]),'hope':seq([0,.9],[1.45,.9],[1.7,0]),'puff':seq([1.62,0],[2.1,1.]),'brow_up':seq([0,.8],[2.,1.])},lid=seq([0,36],[1.6,34],[2.1,24]),lean=lambda t:(4-6*S((t-1.6)/.5),0))),do=lambda R:drops(R,((-1.6,.4),(-.2,1.6),(1.8,3.0)),26),
  cam=dict(at=seq([0,(-.38,-1.95,2.16)],[2.3,(-.42,-1.80,2.16)]),look=(-.70,.35,2.10),lens=34,fstop=4,focus='c')),
 dict(id='S37',s=2.5,board=[.32,1.9],name='It was clean',size='Two-shot',vo=[],what='SPLAT. All down his own clean shirt. He is still smiling. Eye Witness, who sees everything, sees pastrami.',
  who=dict(c=C(look='clean',at=(-.72,.35),yaw=12,z=RZ,look_at=glance((0,(-.68,-.50,1.40)),(1.15,(-.3,-3.,2.1))),hands=hands(R=H([.24,.22,-.16],(-.3,.5,.7),(-.3,-1,0),20),L=H([.24,.22,-.18],(-.3,.5,.7),(-.3,-1,0),20)),lean=lambda t:(blow(.12,.45)(t)[0]+6*(1-S((t-.8)/.5)),0),face={**spit(.12,.45),'smile':seq([.9,0],[1.35,1.]),'hope':seq([.9,0],[1.35,.8])},lid=lidspit(.12,.45,34)),w=E(look='suit',at=(.22,.35),yaw=-24,z=RZ,look_at=glance((0,(-.62,-.2,2.05)),(1.25,(.10,-3.,1.95))),face={'blink':lambda t:.75*math.exp(-((t-.30)/.16)**2)+1.*math.exp(-((t-1.85)/.09)**2),'shock':seq([.2,0],[.5,.6],[1.2,.2])},pupil=lambda t:1.3-.7*S((t-.2)/.2),gaze=lambda t:(-8*(1-S((t-1.25)/.3)),0))),goat=dict(turn=[[0,.5]]),do=lambda R:own(R),
  blast=[dict(to=(-.70,-.06,1.35),t0=.12,n=26,dust=360,haze=4,nuts=6,dur=.42,speed=5.,spread=.16,stop=1.1,floor=RZ+.01),dict(to=(.18,-.10,2.05),t0=.14,n=7,dust=60,haze=1,nuts=1,dur=.25,speed=6.,spread=.10,stop=.95,seed=4,floor=RZ+.01)],
  cam=dict(at=seq([0,(-.25,-2.66,1.96)],[2.5,(-.25,-2.54,1.96)]),look=(-.25,.35,1.93),lens=32,fstop=6,focus='c',shake=lambda t:.018*math.exp(-6*max(0,t-.15))*(t>.15))),
 dict(id='S38',s=2.7,board=[1.1],name='You stain it, you buy it',size='Medium',vo=[('h1',.30)],what='Madame Hem, dripping, has rules. "You stain it, you buy it." It is his own shirt. DING. Black.',
  who=dict(h=HM(look_at=at(0,.3,2.1),hands=hands(R=POINT(.05),L=H([.13,.33,-.30],(-.5,.8,-.2),(0,-.2,-1),16)),blinks=[])),do=lambda R:wethem(R,2.2),
  cam=dict(at=seq([0,(2.60,-3.72,1.60)],[2.7,(2.74,-3.67,1.60)]),look=(4.60,-2.62,1.50),lens=44,fstop=5,focus='h')),
]
# the second cut: which seconds of each shot are in the film; a shot that is not here is out
CUT=dict(S01=(.45,3.7),S02=(1.0,4.4),S03=(.3,2.55),S04=(.25,2.75),S05=(.3,1.9),S06=(.3,3.5),S07=(.65,3.25),S08=(0,1.55),S09=(.25,2.5),S10=(1.5,4.0),S12=(.5,2.65),S13=(.7,3.2),S14=(.45,2.65),S16=(.5,2.0),S17=(.5,2.0),S18=(1.,3.),S19=(.15,1.4),S20=(.4,2.2),S21=(.45,2.2),S22=(1.,3.),S23=(.55,2.35),S24=(.15,2.7),S25=(.55,4.6),S26=(.5,1.8),S27=(1.5,3.6),S28=(.6,3.0),S29=(.45,3.4),S30=(.6,3.6),S31=(.6,2.6),S32=(.35,2.7),S33=(.5,3.0),S34=(.5,2.5),S35=(.55,4.15),S36=(0,2.3),S37=(0,2.4),S38=(.1,2.6))
FILM=[s for s in SHOTS if s['id'] in CUT]; IN={k:round(a*24)/24 for k,(a,b) in CUT.items()}; OUT={k:round(b*24)/24 for k,(a,b) in CUT.items()}
START={}; TOTAL=0.
for _s in FILM: START[_s['id']]=TOTAL; TOTAL+=OUT[_s['id']]-IN[_s['id']]
