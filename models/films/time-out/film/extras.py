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

# ---- what three seconds do to food
def soggy(R,w,T,drips=(),k=.45,mouth=None):
    """a chip that has been away for centuries: it hangs from her fingers like a wet leaf. In at each T, out of sight afterwards"""
    from base import mat, mesh, empty; from people import prim; import noise as NO, void as VD; a=R.A[w]; W=lambda t:a.world(t).to_3x3()
    b=NO.chipbag(); b.rotation_mode='QUATERNION'; VD.hollow(R,[b]+list(b.children_recursive),.55); wm=mat('Wet',(.20,.11,.02),.10,Coat_Weight=1.)
    m=mat('Soggy',(.46,.27,.055),.12,Coat_Weight=1.,Subsurface_Weight=.2,Subsurface_Scale=.004); n=16; q=8; e=empty('soggy'); e.rotation_mode='QUATERNION'; P=[];L=.105
    for i in range(n+1):
        u=i/n; an=min(1.,u*3.2)*1.75; y=-.030*min(1.,u*3.2)-.004*math.sin(u*9); z=.012*(1-u)-L*max(0,u-.12)-.0; wd=.030*(math.sin(pi*min(1.,.16+.80*u))**.6)
        for j in range(q+1): v=2*j/q-1; P.append((v*wd,y-.006*v*v+.003*math.sin(u*14+v*3),z+.006*math.sin(v*4+u*5)*u))
    o=mesh('sg',P,[(i*(q+1)+j,i*(q+1)+j+1,(i+1)*(q+1)+j+1,(i+1)*(q+1)+j) for i in range(n) for j in range(q)],m,True,e); o.modifiers.new('s','SOLIDIFY').thickness=.0035
    for f in R.fr:
        t=R.T(f); g=a.grip('Left',t).translation; key(b,Tr(g+W(t)@V((-.02,-.05,.02)))@(W(t)@Matrix.Rotation(-.55,3,'X')).to_4x4()@Matrix.Diagonal((1.06,1.25,.86,1)),f,1.05)
        p=a.grip('Right',t).translation; sw=.16*math.sin(t*7.5)*(.35+.65*math.exp(-((t*1.7)%1.7))); key(e,Tr(p+W(t)@V((-.026,-.022,-.034)))@(W(t)@Matrix.Rotation(sw,3,'X')).to_4x4(),f,1.12)
        if mouth: u=smooth((t-mouth[0])/(mouth[1]-mouth[0])); q=a.mouth(t)+W(t)@V((0,-.022,.012+.10*u)); u2=max(.02,1-u); key(e,Tr(a.mouth(t)+W(t)@V((0,-.020+.012*u,-.004)))@(W(t)@Matrix.Rotation(sw*.6,3,'X')).to_4x4()@Matrix.Diagonal((1-.45*u,1,u2,1)),f,1.15)
        R.hide(e,any(x-9<t<x for x in T[:1]),f)
    for i,t0 in enumerate(drips):
        d=prim('sph',V((0,0,0)),(.011,.011,.017),wm,seg=10); d.rotation_mode='QUATERNION'; p0=a.grip('Right',t0).translation+W(t0)@V((-.026,-.05,-.165))
        for f in R.fr: u=R.T(f)-t0; key(d,Tr(p0+V((0,0,-4.9*max(0,u)**2))),f,1.); R.hide(d,0<=u<.5,f)
    return e
def moldmat():
    from base import mat
    m=mat('Mold',(.12,.13,.06),.72); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=26; n.inputs['Detail'].default_value=5; L.new(c.outputs['Object'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs['Fac'],r.inputs[0]); E=r.color_ramp.elements; E[0].position=.36; E[0].color=(.085,.050,.032,1); E[1].position=.72; E[1].color=(.62,.70,.60,1)
    for q,k in((.46,(.10,.12,.035,1)),(.53,(.10,.26,.14,1)),(.60,(.16,.40,.32,1))): x=E.new(q); x.color=k
    L.new(r.outputs[0],p.inputs[0]); return m
def moldy(seed,R=None):
    """a slice from a very old sandwich, with fur"""
    import deli as D, numpy as np; from base import mat, mesh, empty; import setpieces as SP; o=D.slice_obj(seed); o.data.materials.clear(); o.data.materials.append(moldmat()); r=random.Random(seed); me=o.data; vs=[v.co.copy() for v in me.vertices]; ns=[v.normal.copy() for v in me.vertices]; cs=[r.choice(vs) for _ in range(5)]; H=[]
    for i in range(1500):
        k=r.randrange(len(vs)); d=min((vs[k]-c).length for c in cs)
        if d>.020: continue
        p=vs[k]+V((r.uniform(-.003,.003),r.uniform(-.003,.003),r.uniform(-.003,.003))); nn=(ns[k]*r.choice((-1,1))+V((r.uniform(-.6,.6),r.uniform(-.6,.6),r.uniform(-.6,.6)))).normalized(); H.append(([tuple(p),tuple(p+nn*.004),tuple(p+nn*.009+V((r.uniform(-.002,.002),)*3))],False))
    f=link_(bpy.data.objects.new('fur',SP.curves(H,.00035,mat('Fur',(.72,.80,.74),.9),'fur',1))); f.parent=o; return o
def link_(o):
    from base import link; return link(o)
def nutlump(i):
    """not a pinch of nutmeg. A piece of nutmeg"""
    from people import prim; import bmesh; from base import mat; r=random.Random(i+3); m=mat('NutLump',(.105,.050,.024),.85); m2=mat('NutLump2',(.24,.14,.075),.9); o=prim('sph',V((0,0,0)),(.050,.042,.040),m if i%3 else m2,seg=20); bm=bmesh.new(); bm.from_mesh(o.data); c=[(V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(),r.uniform(.55,.85)) for _ in range(9)]; mx=max(v.co.length for v in bm.verts)
    for v in bm.verts:
        for d,h in c: q=v.co.dot(d)-h*mx; v.co-=d*max(0,q)
    for f in bm.faces: f.smooth=False
    bm.to_mesh(o.data); bm.free(); o.rotation_mode='QUATERNION'; return o
def oldwords(R,t0,to,n=3,nuts=5,who='y',s=1.6,dur=.55,floor=None):
    """what he says when he has been away for three seconds"""
    a=R.A[who]; ax=V((.6,.5,.6)).normalized(); r=random.Random(4)
    for i in range(n+nuts):
        q=i<n; o=moldy(i+1) if q else nutlump(i); o.rotation_mode='QUATERNION'; ts=t0+(.13*i if q else .06+.07*(i-n)); e=V(to)+V((r.uniform(-.22,.22),r.uniform(-.12,.12),r.uniform(-.05,.05))); g=0. if floor is None else floor
        for f in R.fr:
            t=R.T(f); u=(t-ts)/dur; m=a.mouth(max(t0,min(t,ts)))+a.world(t).to_3x3()@V((0,-.04,-.01)); p=m.lerp(e,max(0,u))+V((0,0,.28*u*(1-u)*4*.5-(2.2*(u-1)**2 if u>1 else 0))); key(o,Tr(p)@Matrix.Rotation(5*u+i,4,ax),f,s*min(1.,.35+3*max(0,u)) if q else 1.25); R.hide(o,t>=ts and p.z>g,f)
def onthecounter(R,L,z=1.05):
    """L: [(kind, seed, x, y, turned, second it lands)]"""
    for k,i,x,y,w,t0 in L:
        o=moldy(i) if k=='m' else nutlump(i); o.rotation_mode='QUATERNION'
        for f in R.fr:
            u=R.T(f)-t0; b=0 if k=='m' else .10*abs(math.sin(min(u,.5)*2*pi))*math.exp(-u*5)*(u>0); h=2.2*min(0,u)**2 if u<0 else 0; r_=(1-min(1,max(0,u)/.45))*5 if k!='m' else (0 if u>=0 else u*9); key(o,Tr((x-(.0 if k=='m' else .16*(1-min(1,max(0,u)/.5))),y,z+(.012 if k=='m' else .022)+b+h))@Matrix.Rotation(w,4,'Z')@Matrix.Rotation(r_,4,'Y'),f,1.55 if k=='m' else 1.); R.hide(o,u>-.35,f)
# ---- dressed for dinner
def bib(R,t0=None):
    """a napkin in its collar. It has thought about this"""
    from base import mat, mesh; v=R.V; w=mat('Napkin',(.86,.85,.82),.8); rd=mat('NapEdge',(.62,.03,.04),.8); n=18; P=[];F=[]; y=lambda x,z:-(.150+.075*min(1,(1.56-z)/.12)-.9*x*x)
    for i in range(n+1):
        for j in range(n+1): u,q=i/n,2*j/n-1; hw=.185*(1-u)**.85*min(1,.45+u*6)+.003; x=q*hw; z=1.548-.40*u-.012*(1-q*q)*(1-u); P.append((x,y(x,z)-.006*math.sin(q*7+u*3)*(1-u),z))
    F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)]; o=mesh('bib',P,F,w,True,v.C); o.modifiers.new('s','SOLIDIFY').thickness=.004
    m=mesh('bibl',[(p[0],p[1]-.0045,p[2]) for p in P],[f for k,f in enumerate(F) if k%n in(2,n-3) and k//n<n-1],rd,True,v.C); return o
def fork(R,i=1,s=1.):
    from base import mat, tube, empty; v=R.V; c=mat('ForkC',(.80,.81,.83),.14,1.); e=empty('fork'); e.rotation_mode='QUATERNION'; tube([(0,0,-.11),(0,0,.0),(0,-.004,.07)],[.0075,.0055,.0045],c,10,'fk',e); tube([(-.022,-.004,.082),(0,-.003,.070),(.022,-.004,.082)],.005,c,8,'fk',e)
    for x in(-.022,-.0073,.0073,.022): tube([(x,-.004,.080),(x,-.010,.11),(x,-.006,.150)],[.0042,.0036,.0018],c,8,'fk',e)
    def upd(t):
        p,d,q,_,_=v.hand(t,i); e.location=p+d*.075+q*.022; e.rotation_quaternion=Matrix.Rotation(math.radians(v.g('yaw',t)),3,'Z').to_quaternion(); e.scale=(s,)*3
    R.TICK.append(upd); upd(0)
def crumbs(R,w,t0,n=16):
    from people import prim; from base import mat; a=R.A[w]; m=mat('ChipCr',(.88,.60,.16),.5); r=random.Random(6)
    for i in range(n):
        o=prim('sph',V((0,0,0)),(.013,.010,.006),m,seg=8); o.rotation_mode='QUATERNION'; v=V((r.uniform(-.9,.9),r.uniform(-1.6,-.5),r.uniform(.1,1.3)))
        for f in R.fr: t=R.T(f); u=t-t0; p=a.mouth(t0)+a.world(t0).to_3x3()@V((v.x*max(0,u),v.y*max(0,u)-.02,0))+V((0,0,v.z*max(0,u)-4.9*max(0,u)**2)); key(o,Tr(p)@Matrix.Rotation(9*u+i,4,V((.5,.6,.6)).normalized()),f,.8+.7*(i%5)/5); R.hide(o,0<=u<.7,f)
# ---- the loudest chip in town
ATM=H(.150,.235,.150,(-.95,-.05,.30),(-.1,-1,.1),40,(.7,.1,-1))
def EAT2(t0,t1,stay=False):
    """to the mouth at t0, away again after t1"""
    return KH((0,dict(L=BAG,R=ATM if stay else DIP)),*([] if stay else [(t0-.28,dict(L=BAG,R=ATM)),(t1,dict(L=BAG,R=DIP))]),d=.24)
def mouthchip(R,w,t0,t1,s=1.55):
    """a chip where chips go. t0: it arrives, t1: CRUNCH"""
    import noise as NO; a=R.A[w]; c=NO.chip(); c.rotation_mode='QUATERNION'; W=lambda t:a.world(t).to_3x3()
    for f in R.fr:
        t=R.T(f); u=smooth((t-t0+.28)/.24); m=a.mouth(t)+W(t)@V((-.012,-.030,.002)); q=a.grip('Right',t).translation; p=q.lerp(m,u) if u<1 else m; key(c,Tr(p)@(W(t)@Matrix.Rotation(1.15,3,'X')@Matrix.Rotation(.3,3,'Y')).to_4x4(),f,s); R.hide(c,t0-.28<t<t1,f)
