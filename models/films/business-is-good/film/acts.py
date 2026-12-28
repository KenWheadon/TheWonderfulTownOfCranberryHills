"""BUSINESS IS GOOD: the staging, one function per shot. Each builds who and what is in the shot and returns the camera."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, man as MN, actor as X, frogs as FR, nana as NA, shrimp as SR, snail as SN, food as FD, goods as GD, den as D, people as Q, setpieces as SP, street as ST, shots as SH, scam as SC
from shots import P, H, hands, SIDE, FOLD, Cam, ev, sway
from motion import curve, smooth as S
from film import key, hide, basis, face, auto_blinks
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
TR=Matrix.Translation; RZ=lambda d:Matrix.Rotation(math.radians(d),4,'Z'); RO=Matrix.Rotation
GRIN={'grin':[[0,.95],[99,.95]]}
RUN=dict(clip='09_01',ct=lambda t:.467+(t*1.0+.1)%.75)
HOP=dict(clip='49_02',ct=lambda t:8.0+t%3.8)
STAND=dict(clip='77_02',ct=lambda t:1.+.32*t)
def bounce(t,p,h): u=(t%p)/p; return 4*h*u*(1-u)
# ------------------------------------------------------------------ the man
def man(R,lost=(),lose=None,tl=None,pos=None,yaw=90,mo=RUN,win=(-9,99),tilt=None,only=None,frame=None,scale=1.,who='p',floor=0.,**k):
    """pos(t): where his feet are; frame(t): instead, the matrix of the middle of his head (for a loose head). only: names of the regions that show"""
    h=MN.man(lost,lose); fc={**GRIN,**k.pop('face',{})}; a=X.Actor(h,mo['clip'],at=(0,0),yaw=0,pin=True,**k); a.ct=mo['ct']; a.d=dict(face=fc,blinks=[]); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); yf=yaw if callable(yaw) else (lambda t:yaw)
    HC=V((0,h.sk['y'] if 'y' in h.sk else 0,h.sk_mouth.z+.045)); a.HC=HC
    if frame:
        def world(t=None):
            t=a.tw if t is None else t; G,Pp=a.solve(t); x=Pp['Head']+G['Head']@(HC-a.head['Head']); return frame(t)@G['Head'].inverted().to_4x4()@TR(-x*scale)
        h.rig.scale=(scale,)*3
    else:
        c=V((0,0,.95))
        def world(t=None):
            t=a.tw if t is None else t; W=TR(V(pos(t))+V((0,0,-a.ground)))@RZ(yf(t)); 
            if tilt: q=tilt(t); W=TR(V(pos(t))+c)@q@TR(-V(pos(t))-c)@W
            return W
    a.world=world; T=R.T; fr=R.fr if tl is None else sorted(set(R.fr)|{round(tl*24)+1}); a.bake(fr); face(h,a.d,R.fr,R.vo if who=='p' else [],'p',T); R.A[who]=a; a.piece=None
    def show(f):
        t=T(f); on=win[0]<=t<win[1]
        for o in h.parts.values(): o.hide_render=False
        if lose: MN.gone(h,t>=(tl if tl is not None else 99))
        if only is not None:
            for r,L in h.region.items():
                for o in L: o.hide_render=r not in only
            for o in h.whole: o.hide_render=True
        for o in h.parts.values(): o.hide_render=o.hide_render or not on; o.keyframe_insert('hide_render',frame=f)
    if lose and tl is not None:
        bpy.context.scene.frame_set(round(tl*24)+1); j=h.joint['head' if lose=='body' else lose]; b=dict(armL='LeftArm',armR='RightArm',legL='LeftUpLeg',legR='RightUpLeg',body='Spine')[lose]
        if lose=='body': j=a.head['Spine1']
        a.cutat=a.point(b,j,tl); a.piece=MN.freeze(h,lose,a.cutat,'piece_'+lose)
    [show(f) for f in R.fr]; return a
def part(R,k,mo=STAND):
    """one loose part of him, as an object with its cut end at the origin"""
    h=MN.man((),k); a=X.Actor(h,mo['clip'],at=(0,0),yaw=0,pin=True,hands=SIDE()); a.ct=mo['ct']; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.bake([1]); bpy.context.scene.frame_set(1); b=dict(armL='LeftArm',legR='RightUpLeg')[k]; q=MN.freeze(h,k,a.point(b,h.joint[k],0),'part_'+k)
    for o in list(h.parts.values()): bpy.data.objects.remove(o)
    return q
# ------------------------------------------------------------------ everybody else
MAKE=dict(b=lambda:FR.frog('boss'),k=lambda:FR.frog('small'),d=lambda:FR.frog('deal'),g=lambda:FR.frog('big'),n=NA.nana,h=SR.shrimp)
def who(R,w,at,yaw,p=0.,walk=0.,**k):
    d=P(at,yaw,p,**k)
    if walk: d.update(clip='17_08',time=.80,t0=.4+p*.2); d.pop('lean')
    d['blinks']=auto_blinks(R.sid,w,R.s); h=MAKE[w](); kw={x:d[x] for x in('time','t0','look','lean','floor','z','hands','pin') if x in d}
    if walk: y=math.radians(yaw); kw['fling']=lambda t:(V((sin(y),-cos(y),0))*walk*t,Quaternion((0,0,1),0))
    a=X.Actor(h,d['clip'],at=at,yaw=yaw,**kw); a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.bake(R.fr); face(h,d,R.fr,R.vo,w,R.T); R.A[w]=a; return a
def case(R,w):
    a=R.A[w]; o=GD.Case(); o.open(R.fr[0],0)
    for f in R.fr: t=R.T(f); o.open(f,0); g=a.grip('Right',t).translation; W=a.world(t).to_3x3().to_4x4(); key(o.root,TR(g+V((0,0,-.045)))@W@RO(pi/2,4,'Z')@RO(-pi/2,4,'X')@TR((0,GD.Case.DP/2,-GD.Case.H/2)),f)
def purse(R):
    a=R.A['n']; o=NA.purse()
    for f in R.fr: g=a.grip('Left',R.T(f)).translation; W=a.world(R.T(f)).to_3x3().to_4x4(); key(o,TR(g+V((0,0,.004)))@W@RZ(90),f)
def snail(R,at,yaw,loot='lamp',**k):
    import loot as LT
    d=dict(at=at,yaw=yaw,blinks=auto_blinks(R.sid,'s',R.s),**k); s=SN.Snail(d); s.bake(R.fr,R.T,R.vo); R.A['s']=s; SN.slime(s,2.2,R.T,R.fr)
    if loot=='lamp': r=LT.MAKE['lamp']().root; r.parent=s.rig; r.location=SN.BACK+V((0,.02,-.045))
    else:
        for k_,loc,rot in(('armL',SN.BACK+V((.05,-.09,.02)),(pi,.16,.5)),('legR',SN.BACK+V((-.05,.10,.04)),(pi+.10,-.14,2.6))): q=part(R,k_); q.parent=s.rig; q.location=loc; q.rotation_mode='XYZ'; q.rotation_euler=rot
    return s
def money(R,t0,at,n=10,c=16,floor=0.,up=1.4,seed=1,big=1.5,cone=None,speed=(1.5,4.2)):
    FD.debris(R.fr,R.T,t0,at,{'bill':n,'button':c},seed=seed,speed=speed,up=up,floor=floor,big=big,cone=cone)
def track(R,o,M,t0=-9,t1=99):
    for f in R.fr: t=R.T(f); key(o,M(t),f); hide(o,t0<=t<t1,f)
def hole(at,cover=True):
    x,y=at; n=48; blk=base.mat('HoleBlack',(0,0,0),1.); blk.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; r=.40; base.mesh('hole',[(x,y,.004)]+[(x+r*cos(2*pi*j/n),y+r*sin(2*pi*j/n),.004) for j in range(n)],[(0,1+j,1+(j+1)%n) for j in range(n)],blk)
    base.tube([(x+r*cos(2*pi*j/n),y+r*sin(2*pi*j/n),.006) for j in range(n+2)],.016,base.mat('Iron',(.10,.10,.11),.5,.8),8)
    if cover: base.put('water_manhole_cover',(x+.78,y+.52,.0),25)
ground=lambda x0,v,y,z=0.:(lambda t:(x0+v*t,y,z))
wave=lambda s,f=9.:H(lambda t:(.36+.12*sin(t*f),.16,.42),(0,.1,1),(0,1,0),2,pole=(.8,-.2,-.5))
# ------------------------------------------------------------------ the shots
def S01(R):
    p=ground(-7.4,3.0,1.25); a=man(R,pos=p,face={'aa':0.}); who(R,'b',(-3.6,2.25),75,0.,look=lambda t:(V(p(t))+V((0,0,1.6)),.7)); who(R,'k',(-2.6,2.0),75,3.,hands=FOLD,look=lambda t:(V(p(t))+V((0,0,1.6)),.8)); case(R,'b'); snail(R,(.9,-.95),90,z=-.14,v=.12,look=lambda t:(V(p(t))+V((0,0,1.6)),.7))
    return Cam(lambda t:(p(t)[0]+2.55,.70,1.22),lambda t:(p(t)[0]+.1,1.22,1.15),28,'p')
def S02(R):
    tl=2.5; LP=V((8.2,.45,0)); p=ground(8.2-3.0*tl-.10,3.0,1.02); wv=hands(L=wave(1),R=H([[0,(.30,.18,-.05)],[tl-.9,(.40,.18,.05)],[tl-.5,(.62,.10,.02)],[9,(.62,.10,.02)]],(.9,.3,.25),(0,1,0),2,pole=(.2,-.6,-.7))); a=man(R,lose='armR',tl=tl,pos=p,hands=wv)
    c=a.cutat; hp=V((LP.x,LP.y,c.z)); 
    def arm(t):
        u=max(0,t-tl); w=S((u-.75)/.35); return TR(hp+V((-.13,-.10,0))*w)@RO(w*(.72+.40*sin((u-.75)*13)),4,'Y')@RO(-2*pi*2.0*(1-math.exp(-3.4*u))/(1-math.exp(-3.4*3))-S(u/.7)*pi/2,4,'Z')@TR(-hp+c)
    track(R,a.piece,arm,tl); money(R,tl,c+V((.05,-.1,.1)),12,18); who(R,'n',(4.3,2.3),20,1.,look=lambda t:(V(p(min(t,3.4)))+V((0,0,1.5)),.8)); purse(R); who(R,'b',(6.3,2.15),-15,0.,look=lambda t:(V(p(min(t,2.9)))+V((0,0,1.6)),.8)); who(R,'k',(10.4,2.1),-40,3.,hands=FOLD,look=lambda t:(V(p(t)).lerp(hp,S((t-3)/.3))+V((0,0,1.4*(1-S((t-3)/.3)))),.85))
    cx=lambda t:min(p(t)[0],7.45)+.45
    return Cam(lambda t:(cx(t)+.4,-3.0,1.45),lambda t:(cx(t),1.0,1.18),31,'p',11.)
def S03(R):
    p=ground(-6.5,2.6,1.4); m=lambda t:V(p(t))+V((0,0,1.55)); a=man(R,lost=('armR',),pos=p,look=lambda t:(m(t)+V((.45,-.5,-.45)).lerp(V((1.4,-.42,.05)),S((t-.62)/.22)),.95),hands=None or hands(L=H([.30,.20,-.30],(0,1,.2),(-1,0,0),30)),face={'grin':[[0,.1],[.55,.1],[.85,.9],[1.9,.9],[2.15,1.35]],'shock':[[0,.4],[.6,.4],[.8,0]]}); who(R,'g',(-4.2,2.35),60,2.,hands=FOLD)
    return Cam(lambda t:(p(t)[0]+1.28,1.4-.50,1.55),lambda t:(p(t)[0]+.02,1.4-.06,1.49),38,'p',5.)
def table(R,at,t0,cut=None,deckcut=True):
    """the frogs' card game, seen from the street: dealer and swordsman behind the table"""
    s=type('s',(),{})(); M=TR((*at,0))@RZ(180); GD.card_table().matrix_world=M; s.M=M; return s
def nocar():
    for o in list(bpy.data.objects):
        if o.type=='MESH' and 'car' in o.name.lower() and o.matrix_world.translation.x>5: bpy.data.objects.remove(o)
def S04(R):
    bpy.context.view_layer.update(); nocar()
    tl=1.5; TX,TY=12.6,1.95; tau=lambda t:t+5.0-tl; p=ground(TX+.02-3.0*tl,3.0,1.02); eye=lambda t:V(p(t))+V((0,0,1.55)); s=table(R,(TX,TY),0); W=lambda x,y,z=0:s.M@V((x,y,z)); big=W(.10,-.99); dk=W(.0,0,.95)
    reach=hands(L=H([[0,(.36,.14,.40)],[tl-.75,(.36,.14,.40)],[tl-.35,(.66,.02,.03)],[9,(.66,.02,.03)]],(.95,.15,.1),(0,0,-1),2,pole=(.1,-.7,-.7)))
    a=man(R,lost=('armR',),lose='armL',tl=tl,pos=p,hands=reach,look=lambda t:(V((TX,TY+.7,1.6)) if t<tl else eye(t)+V((3,-.8,0)),.8*(1-S((t-tl)/.3)*.4)))
    sw=[[0,'hip'],[3.4,'hip'],[4.2,'high'],[4.86,'high'],[5.0,'low'],[5.9,'low'],[6.6,'rest'],[99,'rest']]
    def grip(t,b): o,bl,e=SC.sword_at(sw,(big.x,big.y),0.,tau(t)); r=X.blade_hand(o,bl,e); r['pole']=V((.7,-.5,-.5)); r['w']=1; return dict(Right=r,Left=SIDE()(t,b)['Left'])
    g=who(R,'g',(big.x,big.y),0,2.,hands=grip,look=lambda t:(dk,.7),lean=lambda t:(1+9*S((tau(t)-4.86)/.14)*(1-S((tau(t)-5.9)/.5)),0)); k=D.katana()
    for f in R.fr: key(k,g.grip('Right',R.T(f)),f)
    hd=lambda t:eye(t) if t<tl+.3 else V((TX,TY,1.0)); d=who(R,'d',(TX+.62,TY+.95),-8,1.,hands=hands(R=H([.15,.34,-.20],(-.4,1,.1),(0,0,-1),12),L=H([.17,.30,-.34],(-.4,1,-.2),(0,0,-1),12)),look=lambda t:(hd(t),.85),face={'shock':[[tl,0],[tl+.1,.9],[tl+1.2,.5]],'gape':[[tl,0],[tl+.1,.3],[tl+.9,.1]]}); who(R,'b',(TX-1.25,TY+.75),12,0.,hands=FOLD,look=lambda t:(hd(t),.85),face={'shock':[[tl,0],[tl+.1,.7],[tl+1.4,.3]]})
    for sg in(1,-1):
        o=D.half(-sg)
        for f in R.fr: t=tau(R.T(f)); e=0 if t<5 else .10*(1-math.exp(-(t-5)*9)); key(o,s.M@TR(V((.30+sg*e,0,.905)))@RO(-sg*e*1.8,4,'Z')@RO(pi/2,4,'Z'),f)
    c=a.cutat; end=V((TX-.28,TY-.10,1.0))
    def arm(t): u=max(0,t-tl); q=min(1,u/.42); z=c.z+(end.z-c.z)*q*q+.35*4*q*(1-q)*.6+bounce(max(0,u-.42),.22,.10)*(.42<u<.64); x=c.lerp(end,q); return TR((x.x,x.y,z))@RO(-q*2*pi+0,4,'Y')@RO(q*.25,4,'X')
    track(R,a.piece,arm,tl); money(R,tl,c+V((0,.1,.1)),12,16,seed=4)
    return Cam((TX+.05,-2.05,1.60),(TX+.05,1.9,1.14),30,(TX,TY+.4,1.4),11.)
def S05(R):
    TX,TY=12.6,1.95; s=table(R,(TX,TY),0); arm=V((TX-.20,TY-.02,.955)); up=lambda t:S((t-.45)/.30)
    h_=hands(L=H(lambda t:V((.42,.33,-.30)).lerp(V((.36,.10,.20)),up(t)),lambda t:V((0,1,0)).lerp(V((-1,.25,.05)),up(t)),lambda t:V((-1,0,0)).lerp(V((0,-1,0)),up(t)),lambda t:14+66*S((t-.75)/.18),pole=(.5,-.7,-.6),thumb=lambda t:14-34*S((t-.75)/.18)))
    a=man(R,lose='armL',pos=lambda t:(0,0,0),yaw=0,mo=dict(clip='77_02',ct=lambda t:1.),hands=h_,only=('armL',),who='x')
    j=a.point('LeftForeArm',a.head['LeftForeArm'],0); off=arm+V((.14,0,.045))-j; z0=a.world; W0={}
    for f in R.fr:      # stand the elbow on the table
        t=R.T(f); e=a.point('LeftForeArm',a.head['LeftForeArm'],t); W0[f]=arm+V((.14,0,.05+.03*bounce(max(0,t-.8),.3,.6)*(t<1.4)))-e
    rg=a.rig
    for f in R.fr: rg.location=a.world(R.T(f)).translation+W0[f]; rg.keyframe_insert('location',frame=f)
    look=lambda t:(arm+V((.1,0,.2)),.95); FL=dict(shock=[[0,.6],[1.2,.6],[1.6,.2]]); who(R,'g',(TX-.62,TY+.95),12,2.,hands=SIDE(),look=look,lean=lambda t:(12,0)); who(R,'d',(TX+.62,TY+.92),-14,1.,hands=FOLD,look=look,face=FL,lean=lambda t:(10,0)); who(R,'b',(TX+.02,TY+1.0),0,0.,hands=FOLD,look=lambda t:(arm.lerp(V((TX+.6,TY+.8,1.6)),S((t-1.55)/.2)),.95),lean=lambda t:(11,0),blinks=[1.45])
    for sg in(1,-1): D.half(-sg).matrix_world=s.M@TR(V((-.28+sg*.10,.05,.905)))@RO(-sg*.2,4,'Z')@RO(pi/2,4,'Z')
    r=random.Random(5); [money(R,-3,(TX+r.uniform(-.3,.3),TY-.1,1.1),4,5,floor=.902,seed=8,speed=(.2,.7))]
    return Cam((TX+.08,TY-1.75,1.42),(TX+.02,TY+.6,1.28),30,(TX,TY+.1,1.1),9.)
HX=18.0; HY=1.2
def S06(R):
    tl=1.62; hole((HX,HY)); p1=lambda t:(HX+.02-3.0*(tl-min(t,tl)),HY+.10,-.75*S((t-tl)/.12)); lift=lambda t:-.75*(1-S((t-tl-.42)/.16)) if t<tl+.6 else 0.
    sh=lambda t:V((.02*sin(t*60),0,0))*(tl+.12<t<tl+.45); a=man(R,lost=('armL','armR'),pos=lambda t:V(p1(t))+sh(t),win=(-9,tl+.45),tilt=lambda t:RO(.35*S((t-tl)/.12),4,'Y'),floor=False,look=lambda t:(V((HX+4,HY-1.2,1.5 if t<tl else 1.0)),.6))
    t1=tl+.45; p2=lambda t:(HX+.05+.62*max(0,t-t1-.12),HY+.05-.45*S((t-t1)/1.5),lift(t)+.35*math.sin(pi*min(1,max(0,(t-t1)/.42)))); b=man(R,lost=('armL','armR','legR'),pos=p2,mo=dict(clip='49_02',ct=lambda t:8.0+max(0,t-t1)),win=(t1,99),floor=False,look=lambda t:(V((HX+3.4,-.9,1.1)),.7)); money(R,t1,(HX,HY,.3),12,18,seed=6,up=2.2,speed=(2.,5.)); who(R,'n',(HX-2.6,2.3),30,1.,look=lambda t:(V((HX,HY,1.2)),.8)); purse(R)
    return Cam((HX+3.75,-.65,.66),lambda t:(HX+.15+.35*S((t-tl)/1.5),HY,.92),29,(HX,HY,1.),11.)
def S07(R):
    import cast as K, oldcast as OC
    OC.RINGS=230; hole((HX,HY),False); h=OC.Snake(); h.frame.hide_render=True; up=lambda t:S((t-.15)/.55); at=V((HX,HY+.04,0)); FA=(.12,-1,0); c={}
    def sweep(t):
        q=round(t*1000)
        if q not in c: z=-.25+.98*up(t); c[q]=h.sweep([at+V((0,0,-3.)),at+V((0,0,-2.)),at+V((0,0,-1.2)),at+V((0,0,z-.8)),at+V((0,0,z-.35)),at+V((.0,0,z))],FA)
        return c[q]
    leg=part(R,'legR'); a=X.Actor(h,'77_02',at=(0,0),yaw=0,pin=True,look=lambda t:(at+V((-.48,-.62,1.32)).lerp(V((.35,-3.6,1.15)),S((t-1.75)/.2)),.9),hands=hands(R=H([.22,.36,.02],(-.4,.75,.35),(-.6,0,.8),48),L=H([.30,.10,-.30],(.2,.6,-1),(-1,.1,0),20))); a.ct=lambda t:1.+.2*t; v=a.c.sample(1.)[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear()
    def world(t=None):
        t=a.tw if t is None else t; G,Pp=X.Actor.solve(a,t) if False else base_solve(t); x=TR(Pp['Spine1'])@G['Spine1'].to_4x4()@TR(-a.head['Spine1']); return sweep(t)[1]@x.inverted()
    bare=X.Actor(h,'77_02',at=(0,0),yaw=0,pin=True); bare.ct=a.ct; bare.turn=a.turn
    def base_solve(t): return bare.solve(t)
    def rigid(M): l,r,_=M.decompose(); return TR(l)@r.to_matrix().to_4x4()
    a.world=lambda t=None:rigid(world(t)); a.bake(R.fr); face(h,dict(blinks=[1.6],face={'shock':[[0,0]]}),R.fr,[],'m',R.T); R.A['m']=a; ST.baked(h.tube,R.fr,lambda f:sweep(R.T(f))[0])
    for f in R.fr: t=R.T(f); g=a.grip('Right',t).translation; key(leg,TR(g+V((-.13,-.03,.0)))@RO(.12*sin(t*2.2),4,'Y')@RO(pi+.12,4,'X')@RZ(150)@TR((0,0,.42)),f)
    who(R,'k',(HX+1.5,2.4),-20,3.,hands=FOLD,look=lambda t:(at+V((0,0,1.)),.8))
    return Cam((HX-.05,HY-2.35,1.05),(HX-.10,HY,.98),34,(HX,HY,1.1),7.)
def shade(R,at,r,name='shade'):
    m=base.mat('ShadeM',(.01,.01,.015),1.,Alpha=.55); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; o=base.mesh(name,[(.5*cos(2*pi*j/40),.5*sin(2*pi*j/40),0) for j in range(40)],[tuple(range(40))],m,False)
    for f in R.fr: t=R.T(f); key(o,TR(V(at(t))+V((0,0,.006)))@Matrix.Scale(max(.001,r(t)),4),f)
    return o
def S08(R):
    v=1.35; p=lambda t:(-7.6+v*t,1.25,0); a=man(R,lost=('armL','armR','legR'),pos=p,mo=HOP,look=lambda t:(V(p(t))+V((3,-1.,1.55)).lerp(V((.4,-.2,5)),S((t-3.25)/.25)),.8)); who(R,'h',(-6.0,2.35),-10,2.,look=lambda t:(V(p(t))+V((0,0,1.5)),.8)); who(R,'b',(-3.7,2.2),-25,0.,look=lambda t:(V(p(t))+V((0,0,1.5)).lerp(V((0,0,7)),S((t-2.6)/.3)),.85))
    shade(R,lambda t:p(t),lambda t:.2+2.0*S((t-1.6)/2.1)); return Cam(lambda t:(p(t)[0]+2.7,-.75,.95),lambda t:(p(t)[0]+.25,1.25,.98),29,'p')
def safe():
    """a bank safe, 1.2 m wide, on z=0, its door towards -Y; returns the body and the door (hinge on the left)"""
    g=base.mat('SafeG',(.075,.13,.12),.35,.5); e=base.mat('SafeE',(.55,.42,.16),.3,1.); st=base.mat('SafeS',(.6,.6,.62),.25,1.); ins=base.mat('SafeI',(.03,.03,.035),.8); W,D_,H_=.62,.55,1.42; r=base.empty('safe'); w=.09
    base.boxes([((-W,-D_,0),(-W+w,D_,H_),0),((W-w,-D_,0),(W,D_,H_),0),((-W,-D_,0),(W,D_,w),0),((-W,-D_,H_-w),(W,D_,H_),0),((-W,D_-w,0),(W,D_,H_),1)],[g,ins],'safebody',.012,r); h=base.empty('safedoor',(-W+w,-D_-.005,0)); h.parent=r; X1=2*(W-w)
    base.boxes([((0,-.06,w),(X1,.05,H_-w),0),((.05,-.068,w+.05),(X1-.05,-.058,H_-w-.05),1),((.07,-.072,w+.07),(X1-.07,-.06,H_-w-.07),0)],[g,e],'door',.008,h)
    o=Q.prim('cyl',V((X1*.5,-.10,.62)),(.20,.20,.06),st,(pi/2,0,0),.006,40); o.parent=h
    for i in range(5): a=2*pi*i/5; q=base.tube([(X1*.5+.09*cos(a),-.13,.62+.09*sin(a)),(X1*.5+.21*cos(a),-.14,.62+.21*sin(a))],.013,st,10); q.parent=h
    t=SP.text('$',(X1*.5-.0,-.085,1.04),.34,e,(90,0,0),.01); t.parent=h; return r,h
def S09(R):
    tl=.55; SX=-1.0-1.6; SX=5.3; r,h=safe(); g=lambda t:max(0,9.5*(1-(t/tl)**2)) if t<tl else 0; A_=('armL','armR','legR'); a=man(R,lost=A_,pos=lambda t:(SX,1.35,0),yaw=lambda t:25,mo=HOP,win=(-9,tl),look=lambda t:(V((SX,.8,6)),.9),who='q')
    op=lambda t:112*S((t-1.75)/.28)+6*sin((t-2)*14)*math.exp(-max(0,t-2)*4)*(t>2)
    for f in R.fr:
        t=R.T(f); u=t-tl; j=.05*math.exp(-u*7)*abs(sin(u*22)) if u>0 else 0; rat=.012*sin(t*70)*(1.35<t<1.75); key(r,TR((SX+rat,1.35,g(t)+j))@RO(.02*(u>0),4,'Y'),f); key(h,TR((-.53,-.555,0))@RZ(-op(t)),f)
    shade(R,lambda t:(SX,1.35,0),lambda t:2.2 if t<tl else 0.001); FD.puff(R.fr,R.T,tl,(SX,1.0,.2),1.0,9,2); FD.debris(R.fr,R.T,tl,(SX,.8,.05),{'shard':16},seed=3,speed=(1.5,4.),up=1.,big=1.6)
    A2=A_+('legL',); zs=.80; t2=1.88; pt=lambda t:(SX+.03,1.25-1.35*S((t-t2)/.75),-zs+.09+(.02 if t<t2 else 0)+(.55*4*(lambda q:q*(1-q))(min(1,(t-t2)/.5)) if t2<t<t2+.5 else bounce(max(0,t-t2-.5),.42,.26))-.09*S((t-t2)/.5)); b=man(R,lost=A2,pos=pt,yaw=0,mo=STAND,win=(1.7,99),look=lambda t:(V((SX+.2,-6,1.0)),.9),tilt=lambda t:RO(.10*sin(t*7.5),4,'Y')); money(R,1.86,(SX,.75,.7),34,30,seed=9,cone=((0,-1,.35),1.2),speed=(1.5,4.5),up=.8)
    who(R,'k',(SX+2.0,2.2),-60,3.,look=lambda t:(V((SX,1.0,1.0 if t>tl else 5)),.9),face={'shock':[[0,.6],[tl,1.],[3,.5]]}); z=lambda t:S((t-1.78)/.75); return Cam(lambda t:V((SX+.25,-3.6,1.15)).lerp(V((SX+.35,-2.35,.82)),z(t)),lambda t:V((SX+.22,1.2,1.0)).lerp(V((SX+.10,1.2,.66)),z(t)),30,(SX,.7,.8),11.,shake=[[0,0],[tl-.02,0],[tl,.10],[tl+.5,0],[99,0]])
A4=('armL','armR','legR','legL')
def S10(R):
    zs=.80; p=lambda t:(-2.55+.62*t,.55,-zs+bounce(t,.44,.24)); a=man(R,lost=A4,pos=p,yaw=72,mo=STAND,tilt=lambda t:RO(.12*sin(t*2*pi/.88),4,'Y'),look=lambda t:(V((p(t)[0]+2.5,-1.6,.95)),.7)); snail(R,(-4.75,1.45),90,v=0,go=lambda t:1.18*t+.0,look=lambda t:((V((p(t)[0],.55,.8)),.85) if t<2.3 else (V((p(t)[0],.55,.8)).lerp(V((6,1.4,1.)),S((t-2.3)/.3)),.85)),face={'lid':[[0,.45]]}); who(R,'n',(1.35,1.95),-50,1.,look=lambda t:(V((p(t)[0],.5,.8)),.8)); purse(R); money(R,-.1,(-2.9,.5,.4),6,8,seed=2)
    return Cam(lambda t:(p(t)[0]+.60+.2*t,-2.25,.80),lambda t:(p(t)[0]+.25+.12*t,.95,.66),31,'p',9.)
def S11(R):
    tl=.62; zs=.80; RX,RY=1.2,-1.35; g=-.14; p=lambda t:(RX+.5*(min(t,tl)-tl),RY,g-zs+(bounce(t+.10,.44,.24) if t<tl else bounce(tl+.1,.44,.24))); a=man(R,lost=A4,lose='body',tl=tl,pos=p,yaw=58,mo=STAND,look=lambda t:(V((RX+1.6,-7,1.0)),.85 if t<9 else 0),face={'grin':[[0,1],[tl,1],[tl+.1,.7],[2.,1.05]],'smile':[[tl,0],[1.2,.4]]},floor=False)
    # after the accident the head hangs in the air, thinks, and drops
    z=lambda t:0. if t<tl else .16*S((t-tl)/.35)+.02*sin((t-tl)*3)-4.9*max(0,t-3.05)**2; old=a.world; a.world=lambda t=None:TR((0,0,z(a.tw if t is None else t)))@old(t); a.bake(R.fr)
    car=base.put('covered_car',(0,0,0),90); carx=lambda t:RX-2.45+17*(t-tl); e=base.empty('carroot'); car.parent=e; car.location=(0,0,0)
    for f in R.fr: key(e,TR((carx(R.T(f)),RY,g)),f)
    c=a.cutat; track(R,a.piece,lambda t:TR((c.x+17*max(0,t-tl)+.0,c.y,c.z+.10*min(1,max(0,t-tl)*8)))@RO(.5*S((t-tl)/.15),4,'Y'),tl); money(R,tl,c,18,24,seed=12,floor=-.14,cone=((1,0,.5),1.),speed=(2.,6.))
    who(R,'b',(.3,1.75),5,0.,look=lambda t:(V((RX+min(9,max(0,17*(t-tl))),RY,1.)).lerp(V((RX,RY,.9)),S((t-1.1)/.3)),.9),face={'shock':[[0,0],[tl,0],[tl+.15,.9],[3,.6]]}); who(R,'k',(2.35,1.8),-8,3.,hands=FOLD,look=lambda t:(V((RX+min(9,max(0,17*(t-tl))),RY,1.)).lerp(V((RX,RY,.9)),S((t-1.2)/.3)),.9),face={'shock':[[0,0],[tl,0],[tl+.15,.9],[3,.6]]})
    return Cam(lambda t:(RX+.30-.18*S((t-1.0)/1.6),-4.55+1.25*S((t-1.0)/1.6),.72+.10*S((t-.7)/.8)),lambda t:(RX+.18-.13*S((t-1.0)/1.6),0,.66+.16*S((t-.7)/.8)),36,(RX,RY,.9),7.,shake=[[0,0],[tl-.05,.0],[tl,.05],[tl+.4,0],[99,0]])
RH=.135
def S12(R):
    v=1.55; x=lambda t:-5.4+v*t; fr=lambda t:TR((x(t),.62,RH+.02+.035*abs(sin(t*5.1))))@RO(v*t/RH*.72,4,'Y')@RZ(8); man(R,lost=('body',),mo=dict(clip='77_02',ct=lambda t:1.),frame=fr); eye=lambda t:V((x(t),.62,.2)); L=lambda t:(eye(t),.9)
    who(R,'b',(-4.2,1.9),0,0.,look=L); who(R,'k',(-3.3,2.0),-5,3.,hands=FOLD,look=L); who(R,'n',(-.9,1.75),0,1.,look=L); purse(R); who(R,'h',(.7,2.02),0,2.,look=L); snail(R,(3.6,1.35),-90,v=.10,look=lambda t:(eye(t),.8)); return Cam(lambda t:(x(t)+.36,-1.22,.42),lambda t:(x(t)+.34,1.,.69),24,lambda t:(x(t),.62,.2),11.)
def teeth(R,frame,scale,face=None,**k):
    """what is left: the pointed teeth wearing the disco glasses"""
    a=man(R,lost=('body',),mo=dict(clip='77_02',ct=lambda t:1.),frame=frame,scale=scale,who='p',face=face or {}); h=a.p
    for n,o in h.parts.items():
        if n.split('_')[0].split('.')[0] not in('fangs','glasses','teeth'):
            o.animation_data and o.animation_data_clear(); o.hide_render=True
        else:                                   # bigger teeth, and the glasses sit right on them
            gl=n.startswith('glasses'); c=np.array(h.sk_mouth); K_=[k.data for k in o.data.shape_keys.key_blocks] if o.data.shape_keys else [o.data.vertices]
            for d in K_+([o.data.vertices] if o.data.shape_keys else []): v=np.empty(len(d)*3,np.float32); d.foreach_get('co',v); v=v.reshape(-1,3); v=v+[0,.035,.016] if gl else c+(v-c)*1.65+[0,.012,0]; d.foreach_set('co',v.astype(np.float32).ravel())
    return a
def S13(R):
    hole((HX,HY)); td=.86; x=lambda t:HX-1.55*max(0,td-t)*1.05; z=lambda t:RH+.02 if t<td else RH+.02-5.*(t-td)**2-.6*(t-td); man(R,lost=('body',),mo=dict(clip='77_02',ct=lambda t:1.),win=(-9,1.35),frame=lambda t:TR((x(t)+.12*S((t-td)/.2),HY-.02,z(t)))@RO(1.55*min(t,td+.1)/RH*.8+.9,4,'Y')@RZ(8),who='q')
    t0=2.62; q=lambda t:min(1,max(0,(t-t0)/.46)); fr=lambda t:TR((HX+.62*q(t)+.05*max(0,t-t0-.46),HY-.62*q(t),-.35+.52*q(t)+1.05*4*q(t)*(1-q(t))*.75+(bounce(t-t0-.46,.16,.045) if t>t0+.46 else 0)))@RZ(-6+20*(1-q(t)))@RO(-2*pi*(1-q(t)),4,'X')
    teeth(R,fr,2.2,{'aa':lambda t:.55+.55*sin(t*2*pi*6.2),'grin':[[0,.5]]}); L=lambda t:(V((HX,HY,.0)).lerp(V((HX+.6,HY-.6,.2)),S((t-t0)/.2)),.95); SK={'shock':[[0,.2],[t0,.2],[t0+.12,1.]]}; who(R,'b',(HX-.35,2.35),2,0.,hands=FOLD,look=L,face=SK,lean=lambda t:(12*S((t-1.3)/.4)*(1-S((t-t0)/.12)),0)); who(R,'k',(HX+.75,2.4),-10,3.,look=L,face=SK,lean=lambda t:(14*S((t-1.5)/.4)*(1-S((t-t0)/.12)),0))
    return Cam((HX+.25,-1.75,1.02),(HX+.17,1.5,.62),28,(HX+.2,HY,.5),11.)
def S14(R):
    HY_=V((7.0,.45,0)); top=.78; k=2.3; hz=.21; t1=1.05; q=lambda t:min(1,max(0,(t-t1)/.42)); talk=lambda t:3.55<t<5.2
    def fr(t):
        if t<t1: P_=V((8.9-1.35*t/t1,.30,hz+bounce(t,.175,.07)))
        else: P_=V((7.55,.30,hz)).lerp(V((6.72,.31,top+hz)),q(t))+V((0,0,.40*4*q(t)*(1-q(t))))
        w=1. if t<2.0 else 0; return TR(P_)@RZ(-52+16*q(t))@RO(.10*sin(t*36)*w,4,'Y')
    teeth(R,fr,k,{'aa':lambda t:(.45+.5*sin(t*2*pi*6.2)) if t<1.75 else 0.,'grin':[[0,.4],[4.5,.4],[4.75,.9]]}); snail(R,(5.33,.62),90,loot='parts',v=.0,look=lambda t:(fr(t).translation+V((0,0,.05)),.9),face={'lid':[[0,.42]],'smile':[[0,.1]],'shock':[[0,.0]]}); who(R,'b',(6.2,2.35),12,0.,hands=FOLD,look=lambda t:(fr(t).translation,.8)); who(R,'d',(8.1,2.3),-14,1.,hands=FOLD,look=lambda t:(fr(t).translation,.8))
    return Cam(lambda t:V((6.50,-2.55,1.05)).lerp(V((6.74,-1.25,1.10)),S((t-1.0)/1.1)),lambda t:V((6.28,.6,.86)).lerp(V((6.66,.55,.96)),S((t-1.0)/1.1)),31,(6.8,.45,.95),8.)
