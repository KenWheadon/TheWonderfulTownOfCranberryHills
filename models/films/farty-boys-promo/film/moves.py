"""moves.py : dance steps for Actor(dance=...). A step is a function of time that says where the hips, the pelvis, the chest and the feet are (see Actor._dance).
120 beats a minute, so a beat is 12 pictures. b counts beats; a shot that starts on a beat starts at b=0."""
import math
from mathutils import Vector
from motion import smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; BT=.5
def tri(x): x=x%1; return smooth(2*x) if x<.5 else smooth(2-2*x)
def bump(b,k=3.): return math.exp(-(b%1)*k)                     # 1 on the beat, then falls
def ease(t,t0,d=.35): return smooth((t-t0)/d)
def blend(x,y,u):
    """from pose x to pose y"""
    f=lambda a,c,n:tuple(p+(q-p)*u for p,q in zip(a or (0,)*n,c or (0,)*n)); o={k:f(x.get(k),y.get(k),3) for k in('hip','pelvis','chest')}
    o['up']=x.get('up',0)*(1-u)+y.get('up',0)*u; o['knee']=x.get('knee',.35)*(1-u)+y.get('knee',.35)*u; o['feet']={S:f(x.get('feet',{}).get(S),y.get('feet',{}).get(S),5) for S in('Left','Right')}; return o
def switch(*k,d=.30):
    """[(time, step), ...]"""
    def go(t):
        o=k[0][1](t)
        for t0,m in k[1:]:
            if t>t0-d/2: o=blend(o,m(t),ease(t,t0-d/2,d))
        return o
    return go
def stand(t): b=t/BT; return dict(hip=(.008*sin(b*pi/2),0,-.004),knee=.25)
def nod(t,k=1.):
    """he is not dancing. His knees are"""
    b=t/BT; q=bump(b,3.5); return dict(hip=(0,0,-.012-.034*k*q),pelvis=(4*k*q,0,0),chest=(2+3*k*q,0,0),knee=.3)
def sway(t,k=1.,ph=0):
    b=t/BT+ph; s=sin(b*pi/2+pi/4); s=math.copysign(abs(s)**.6,s); return dict(hip=(.075*k*s,0,-.03-.03*k*bump(b)),pelvis=(2,-9*k*s,6*k*s),chest=(3,5*k*s,-4*k*s),knee=.35)
def step(t,ph=0,k=1.):
    """step, touch, step, touch, with a lot of hip"""
    b=t/BT+ph; c=(b/2)%2; s=1 if c<1 else -1; u=smooth((c%1)*2.4); x=.15*k*(s*(2*u-1)); lift=sin(pi*min(1,(c%1)*2))*.10*k; f=.16*k
    L=(.04+max(0,x)*.9,0,lift if s<0 else 0,14); R=(.04+max(0,-x)*.9,0,lift if s>0 else 0,14); return dict(hip=(x,0,-.055-.035*bump(b)),pelvis=(6,-13*k*sin(b*pi/2-pi/4),10*sin(b*pi/2)),chest=(4+3*bump(b),7*k*sin(b*pi/2-pi/4),-14*sin(b*pi/2)),knee=.5,feet=dict(Left=L,Right=R))
def twerk(t,rate=2.,ph=0,k=1.,low=.33,turn=0.):
    """hands on the knees, back flat, and then the part he will deny. rate: bounces in a beat"""
    b=t/BT+ph; w=sin(b*rate*2*pi); return dict(hip=(.0,-.20-.025*w*k,-low+.030*k*w),pelvis=(38+24*k*w,0,turn),chest=(47-3*k*w,0,turn*.5),knee=.75,feet=dict(Left=(.13,.0,0,26),Right=(.13,.0,0,26)))
def shimmy(t,ph=0):
    """the same thing from side to side"""
    b=t/BT+ph; w=sin(b*2*pi); return dict(hip=(.07*w,-.15,-.27),pelvis=(30,-13*w,9*w),chest=(48,4*w,-3*w),knee=.75,feet=dict(Left=(.12,0,0,24),Right=(.12,0,0,24)))
def pump(t,ph=0):
    b=t/BT+ph; q=bump(b,3.); s=1 if int(b)%2==0 else -1; return dict(hip=(.05*s*q,0,-.03-.08*q),pelvis=(8*q,-6*s*q,0),chest=(6+10*q,4*s*q,8*s*q),knee=.45,feet=dict(Left=(.08,0,0,16),Right=(.08,0,0,16)))
def tap(t):
    """one shoe"""
    b=t/BT; q=min(1,(b%1)*3)*(1-smooth(((b%1)-.72)/.24)); return dict(nod(t,.5),feet=dict(Right=(0,0,0,0,-24*q)))
def tap2(t): b=t/BT; q=min(1,(b%1)*3)*(1-smooth(((b%1)-.72)/.24)); return dict(nod(t,.5),feet=dict(Left=(0,0,0,0,-24*q)))
def bumps(at,s=1):
    """one hip, thrown out at each of these seconds, left and right in turn"""
    def go(t):
        x=0
        for i,a in enumerate(at): x+=(1,-1)[i%2]*s*smooth((t-a+.12)/.12)*(1-smooth((t-a-.16)/.2))
        return dict(hip=(.12*x,0,-.05-.03*abs(x)),pelvis=(3,-17*x,8*x),chest=(3,9*x,-5*x),knee=.4)
    return go
def held(f,t0): return lambda t,*a:f(t0,*a)
# ---- arms
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
def on_knees(t,a):
    """both hands on the knees, wherever they are"""
    G,P=a.solve(t); W=a.world(t); M=W.to_3x3(); o={}
    for S,sx in(('Left',1),('Right',-1)):
        kn=P[S+'Leg']; up=(P[S+'UpLeg']-kn).normalized(); at=kn+up*.10+V((sx*.015,-.085,.03)); d=(-up*.8+V((-sx*.35,-.15,-.25))).normalized(); o[S]=dict(at=W@at,dir=M@d,palm=M@V((-sx*.1,.75,-.5)),grip=26,pole=M@V((sx*1.,.35,.2)))
    return o
def crossed(t,a):
    """arms folded. This is police business"""
    M=a.world(t).to_3x3(); c,R=a.chest(t); R=a.world(t).to_3x3(); o={}
    for S,sx,x,z,y in(('Left',1,-.125,-.055,.255),('Right',-1,.105,-.115,.285)): o[S]=dict(at=c+R@V((sx*.0+x,-y,z+.02)),dir=R@V((-sx*1.,.15,.12)),palm=R@V((0,1,.1)),grip=18,pole=R@V((sx*.9,-.15,-.75)))
    return o
def roof(ph=0,k=1.):
    """raise it"""
    def go(t,a):
        b=t/BT+ph; q=1-tri(b); c,R=a.chest(t); R=a.world(t).to_3x3(); return {S:dict(at=c+R@V((sx*.30,-.20,.30+.17*k*q)),dir=R@V((sx*.1,.1,1)),palm=R@V((0,-.35,1)),grip=8,pole=R@V((sx*1.,.1,-.5))) for S,sx in(('Left',1),('Right',-1))}
    return go
def swing(ph=0):
    """elbows bent, one fist, then the other"""
    def go(t,a):
        b=t/BT+ph; w=sin(b*pi/2); c,R=a.chest(t); R=a.world(t).to_3x3(); return {S:dict(at=c+R@V((sx*.21-.05*w,-.24-.12*sx*w,-.09+.10*sx*w)),dir=R@V((-sx*.25,-1,.45)),palm=R@V((-sx*1.,0,.1)),grip=62,pole=R@V((sx*.8,.5,-.7))) for S,sx in(('Left',1),('Right',-1))}
    return go
def mouthcover(t,a):
    """that did not come from him"""
    m=a.mouth(t) if t in a._memo else None; c,R=a.chest(t); R=a.world(t).to_3x3(); G,P=a.solve(t); m=a.world(t)@(P['Head']+G['Head']@(a.p.sk_mouth-a.head['Head'])); f=(a.world(t).to_3x3()@G['Head'])@V((0,-1,0)); return {S:dict(at=m+f*.055+R@V((sx*.105,0,-.07)),dir=R@V((-sx*.75,.05,.65)),palm=-f,grip=8,pole=R@V((sx*.9,-.2,-.7))) for S,sx in(('Left',1),('Right',-1))}
def point(ph=0):
    """Saturday night: a finger to the sky and a hand on the belt"""
    def go(t,a):
        b=t/BT+ph; u=tri(b/2); c,R=a.chest(t); R=a.world(t).to_3x3(); lo=V((.10,-.30,-.30)); hi=V((-.42,-.12,.42)); p=lo.lerp(hi,u); return dict(Right=dict(at=c+R@p,dir=R@V((.55-1.3*u,-.25,-.6+1.6*u)),palm=R@V((0,-1,.1)),grip=60,point=1,pole=R@V((-.9,.2,-.5))),Left=dict(at=c+R@V((.25,-.03,-.36)),dir=R@V((-.6,-.6,-.4)),palm=R@V((-.8,.5,0)),grip=25,pole=R@V((1.,.5,.1))))
    return go
def arms(*k,d=.30):
    """[(time, arms), ...] one after another"""
    def go(t,a):
        i=max([j for j,(t0,_) in enumerate(k) if t>=t0-d/2] or [0]); o=k[i][1](t,a); u=ease(t,k[i][0]-d/2,d) if i else 1.
        if u<1:
            q=k[i-1][1](t,a)
            for S in o: 
                if S in q: x,y=q[S],o[S]; o[S]={**y,**{n:V(x[n]).lerp(V(y[n]),u) for n in('at','dir','palm','pole')},'grip':x['grip']*(1-u)+y['grip']*u}
        return o
    return go
