"""extras.py : small things that happen in Time Out: a hat that hangs in the air, chips, a coffee pot that goes on pouring, a grey slice, a holiday drink."""
import bpy, math, random
from mathutils import Vector, Matrix, Quaternion
from acting import KH, H, HANG, TABLE, frame_hands, ev, smooth
V=Vector; pi=math.pi; Tr=Matrix.Translation
def key(o,M,f,s=1.):
    from film import key as k; k(o,M,f,s)
def hatstay(R,w,t0,t1):
    """he goes, the hat stays until t1"""
    from film import headm; no=R.NO[w]; o=no.hat; l=o.location.copy(); o.animation_data_clear(); o.parent=None; a=R.A[w]
    for f in R.fr:
        t=R.T(f); M=headm(a,min(t,t0-.03))@Tr(l); u=max(0,t-t1); key(o,Tr((0,0,-7.4*u*u+(.03*math.sin((t-t0)*9)*math.exp(-(t-t0)*3) if t>t0 else 0)))@M,f)
def hatoff(R,w,at,rot):
    no=R.NO[w]; o=no.hat; o.animation_data_clear(); o.parent=None; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=[math.radians(x) for x in rot]
BAG=H(.12,.24,-.12,(-.6,.7,.35),(-.6,-.6,0),46,(.9,-.2,-.8)); DIP=H(.02,.25,-.02,(-.3,.4,-1),(-.3,-.6,-.2),50,(.9,.1,-.7)); BITE=H(.045,.215,.225,(-.55,-.35,.8),(-.3,-1,0),52,(.9,.1,-.8))
def EAT(*T,rest=None):
    """the bag in the left hand; a chip goes in at each T"""
    r=rest or HANG; K=[(0,dict(L=BAG,R=DIP))]
    for t in T: K+=[(t-.35,dict(L=BAG,R=BITE)),(t+.12,dict(L=BAG,R=DIP))]
    return KH(*K,d=.22)
def chips(R,w,T,grey=False):
    import noise as NO, void as VD; a=R.A[w]; b=NO.chipbag(); c=NO.chip(); [setattr(o,'rotation_mode','QUATERNION') for o in(b,c)]; W=lambda t:a.world(t).to_3x3()
    if grey: VD.hollow(R,[b,c]+list(b.children_recursive)+list(c.children_recursive),1.)
    for f in R.fr:
        t=R.T(f); g=a.grip('Left',t).translation; key(b,Tr(g+W(t)@V((-.02,-.05,.03)))@(W(t)@Matrix.Rotation(-.25,3,'X')).to_4x4(),f,1.05); q=a.grip('Right',t).translation; key(c,Tr(q+W(t)@V((-.03,.0,.035)))@(W(t)@Matrix.Rotation(1.1,3,'X')).to_4x4(),f,1.15); on=any(x-.40<t<x for x in T); R.hide(c,on,f); fl=a.k.get('fling')
def POUR(pot,back=None):
    """right hand on the coffee pot. back: the second she takes it again"""
    def go(t,a):
        p=V(pot); h=dict(at=p+V((.115,-.045,.075)),dir=V((-.4,.75,-.3)),palm=V((-.8,-.4,0)),grip=58,pole=V((1,-.5,-.4))); o=frame_hands(a,t,dict(Left=TABLE,Right=TABLE)); l=o['Left']; r=o['Right']
        if back is None or t<1.: o['Right']=h
        else:
            u=smooth((t-back+.3)/.3)
            if u>0: o['Right']=dict(h,at=V(r['at']).lerp(h['at'],u),dir=V(r['dir']).lerp(h['dir'],u),palm=V(r['palm']).lerp(h['palm'],u),pole=V(r['pole']).lerp(h['pole'],u))
        return o
    return go
def pour(R,w,pot,mug,leave=None,back=None):
    import place as PL
    e=PL.pot(); PL.coffee(R,mug); p=V(pot); tl=lambda t:-.95 if back is None or t<back-.05 else -.95*(1-smooth((t-back+.05)/.25))
    for f in R.fr:
        t=R.T(f); b=.006*math.sin(t*2.6) if leave is not None and leave<t<(back or 9) else 0; key(e,Tr(p+V((0,0,b)))@Matrix.Rotation(math.radians(-78),4,'Z')@Matrix.Rotation(tl(t),4,'Y'),f,1.)
    PL.stream(R,(mug[0]+.004,mug[1]-.035,pot[2]+.02),(mug[0],mug[1]-.005,mug[2]+.07),lambda t:back is None or t<back)
def topple(t0,t1):
    """he leans on the wall, and finds out"""
    def f(t):
        u=max(0,min(1,(t-t0)/(t1-t0))); u=u*u; b=0 if t<t1 else 5*math.exp(-(t-t1)*9)*abs(math.sin((t-t1)*16)); a=-88*u+b; r=math.radians(-a); return V((.55*u,-.05*u,-.95*(1-math.cos(r))+.167*math.sin(r)**2)),Quaternion((0,1,0),math.radians(-a))
    return f
def greyslice(R,t0):
    import deli as D, void as VD; o=D.slice_obj(3); VD.hollow(R,[o],1.); a=R.A['y']
    for f in R.fr: t=R.T(f); u=max(0,t-t0); m=a.mouth(t)+a.world(t).to_3x3()@V((0,-.05-.10*min(1,u*3),0)); key(o,Tr(m+V((0,0,-min(1.6,2.2*u*u))))@Matrix.Rotation(1.2-.8*u,4,'X'),f,1.35); R.hide(o,t>t0,f)
def specs(R,at,t0,t1):
    """the glasses stay a little longer than what was behind them. Seen from the back"""
    from base import mat, tube, empty; g=mat('VGold2',(.85,.60,.20),.22,1.); e=empty('sp')
    for sd in(-1,1): tube([(sd*.068+.050*math.cos(a),0,.042*math.sin(a)*(1 if math.sin(a)<0 else .12)) for a in [2*pi*i/32 for i in range(33)]],.0052,g,8,'g',e); tube([(sd*.117,0,.0),(sd*.150,-.09,.016),(sd*.162,-.18,.03)],.0046,g,8,'g',e)
    tube([(-.019,0,.004),(0,0,.014),(.019,0,.004)],.005,g,8,'g',e); e.rotation_mode='QUATERNION'
    for f in R.fr: t=R.T(f); u=max(0,t-t1); key(e,Tr((at[0],at[1]-.17,1.853-7.4*u*u+.02*math.sin((t-t0)*8)))@Matrix.Rotation(pi,4,'Z'),f,1.1); R.hide(e,t0<t,f)
DR=lambda u:dict(at=(.20-.08*u,.30+.01*u,-.10+.23*u),dir=(-.75,.55,.25),palm=(-.3,-.6,.0),curl=.55)
DRINKH=lambda t,k=None:dict(R=DR(ev(k,t) if k else 0.),L=dict(at=(.10,.27,-.30),dir=(-.8,.3,-.3),palm=(0,-1,-.3),curl=.5))
def drink(R):
    """a coconut, a straw, a small umbrella"""
    from base import mat, tube, empty, lathe; from people import prim; e=empty('coco'); e.rotation_mode='QUATERNION'; c=mat('Coco',(.20,.095,.035),.85); w=mat('CocoW',(.90,.88,.80),.5); lathe([(0,-.075),(.045,-.066),(.072,-.035),(.080,.0),(.074,.035),(.060,.052)],c,28,'co',e,False); lathe([(.060,.052),(.052,.055),(.050,.040),(0,.036)],w,28,'cw',e,False)
    tube([(.018,.0,.035),(.030,.025,.125),(.030,.055,.175)],.0055,mat('Straw',(.90,.10,.25),.4),10,'st',e); tube([(-.02,-.01,.03),(-.045,-.03,.16)],.0025,mat('Stk',(.75,.55,.30),.6),6,'us',e); pk=[mat('Um%d'%i,q,.6) for i,q in enumerate(((1.,.25,.45),(1.,.80,.15)))]; from base import mesh
    for i in range(10): a,b=2*pi*i/10,2*pi*(i+1)/10; o=mesh('um',[(0,0,.022),(.062*math.cos(a),.062*math.sin(a),0),(.062*math.cos(b),.062*math.sin(b),0)],[(0,1,2)],pk[i%2],False,e); o.location=(-.045,-.03,.150); o.rotation_euler=(-.15,-.25,0)
    v=R.V
    def upd(t):
        p,d,_,_,_=v.hand(t,1); O,Z,*_r=v.frame(t); e.location=p+Z@V((.075,-.075,.035)); e.rotation_quaternion=(Z@Matrix.Rotation(-.10,3,'X')).to_quaternion(); e.scale=(1.15,)*3
        h=t if False else None
    R.TICK.append(upd); upd(0)
def strawhat(at):
    from base import mat, empty, lathe; e=empty('sh',at); e.rotation_euler=(-.35,.12,.3); st=mat('VStraw',(.80,.60,.26),.8); lathe([(.155,.0),(.165,.015),(.36,.005),(.40,.025),(.36,.022),(.17,.032),(.155,.11),(.13,.135),(0,.14)],st,40,'hat',e,False); lathe([(.172,.032),(.168,.065)],mat('VBand',(.85,.12,.30),.6),40,'hb',e,False)
def cream(R):
    """who, me?"""
    from base import mat; from people import prim; w=mat('Cream4',(.95,.93,.88),.5); r=mat('Cherry2',(.55,.010,.014),.15,Coat_Weight=1.); a=math.radians(ev(150,0)); F=Vector((math.sin(a),-math.cos(a),0)); X=Vector((math.cos(a),math.sin(a),0)); L=[(prim('sph',V((0,0,0)),(s*1.3,s,s),m,seg=16),q) for s,m,q in((.055,w,(.0,.035,.062)),(.040,w,(.035,.02,.045)),(.036,w,(-.038,.015,.050)),(.028,w,(.02,.01,-.055)),(.030,r,(.0,.055,.095)))]
    for f in R.fr:
        c=R.gmouth(R.T(f))
        for o,q in L: o.location=c+X*q[0]+F*(q[1]-.02)+V((0,0,q[2]-.062)); o.keyframe_insert('location',frame=f)
