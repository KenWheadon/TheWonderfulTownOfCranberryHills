"""AN ARM AND A LEG: the staging, one function per shot. Each builds who and what is in the shot and returns the camera."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, mortgage as PL, man as MN, pancakeman as PM, crowd as CR, actor as X, people as Q, diner as D, toppings as TP
from shots import ev
from motion import curve, smooth as S
from film import key, hide, face, auto_blinks
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; T=Matrix.Translation; RO=Matrix.Rotation; HOME=PL.HOME; FS=1.9
RZ=lambda d:RO(math.radians(d),4,'Z')
GRIN={'grin':[[0,.95],[99,.95]]}
RUN=dict(clip='09_01',ct=lambda t:.467+(t+.1)%.75)
HOP=dict(clip='49_02',ct=lambda t:7.66+.02*sin(t*2)+max(0,t-1.30)); ONELEG=dict(clip='49_02',ct=lambda t:7.66+.03*sin(t*2))
STAND=dict(clip='77_02',ct=lambda t:1.+.32*t)
WALK=dict(clip='17_08',ct=lambda t:.4+.95*t)
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q_):
    """places relative to the chest: x outwards, y forwards, z up; or world=1"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}
        for n,h in Q_.items():
            if callable(h): h=h(t,a)
            if h is None: continue
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t); ww=h.get('world')
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if ww else W@(c+f(at)),dir=V(ev(h['dir'],t)) if ww==2 else M@f(ev(h['dir'],t)),palm=V(ev(h['palm'],t)) if ww==2 else M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':g(h['thumb'])} if 'thumb' in h else {}))
        return o
    return go
SIDE=hands(R=H([.26,.02,-.50],(.0,.12,-1),(-1,.1,0),26),L=H([.26,.02,-.50],(.0,.12,-1),(-1,.1,0),26))
FLAIL=hands(L=H(lambda t:(.36+.10*sin(t*17),.10+.12*sin(t*13),.42+.10*sin(t*19)),(.2,.1,1),(-1,.3,0),6),R=H(lambda t:(.36+.10*sin(t*16+2),.10+.12*sin(t*14+1),.42+.10*sin(t*18+2)),(.2,.1,1),(-1,.3,0),6))
def both(a,b):
    """hands of a, with those of b on top"""
    def go(t,x): o=dict(a(t,x)); o.update(b(t,x)); return o
    return go
def lean(k=0.,z=0.,p=0.,s=.8): return lambda t:((ev(k,t) if not isinstance(k,(int,float)) else k)+s*sin(t*1.7+p),(ev(z,t) if not isinstance(z,(int,float)) else z)+s*sin(t*1.1+p))
def actor(R,w,h,mo=STAND,at=(0,0),yaw=0,world=None,tl=None,**k):
    d=dict(face=k.pop('face',{}),blinks=k.pop('blinks',auto_blinks(R.sid,w,R.s) if w!='g' else [])); k.setdefault('pin',True); a=X.Actor(h,mo['clip'],at=(0,0),yaw=0,**k); a.ct=mo['ct']; a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear()
    pf=at if callable(at) else (lambda t:at); yf=yaw if callable(yaw) else (lambda t:yaw)
    def W(t=None):
        t=a.tw if t is None else t; p=pf(t); return T(V((p[0],p[1],(p[2] if len(p)>2 else 0)-a.ground)))@RZ(yf(t))
    a.base=W; a.world=(lambda t=None:world(a.tw if t is None else t,W(a.tw if t is None else t),a)) if world else W; R.A[w]=a; return a
def finish(R,w,a,fr=None): a.bake(fr or R.fr); face(a.p,a.d,R.fr,R.vo,w,R.T); return a
# ------------------------------------------------------------------ Pancake Man
def pancake(R,mo=STAND,mug=None,swing=.03,parts=(),bites=(),**k):
    h=PM.make(); st=PM.Stack(h,dict(gone={},implode=None)); k.setdefault('hands',SIDE); k.setdefault('lean',lean()); a=actor(R,'p',h,mo,post=st.post,scb=st.scb,locb=('Spine','LeftShoulder','RightShoulder','Head'),**k); a.st=st; finish(R,'p',a); M=PM.mats(); fr,T_=R.fr,R.T
    for i in range(PM.ND):
        o=PM.disc(i,h.T,h.zb+i*h.T,[(st.local(i,b[1]),b[2],b[3]) for b in bites if b[0]==i],M)
        for f in fr: key(o,st.frame(a,i,T_(f)),f)
    e=PM.butter(); tie=PM.tie(); a.butter=e
    for f in fr:
        t=T_(f); key(e,st.frame(a,PM.ND,t),f); sw=sin(t*5.1)*.05+sin(t*13)*swing; key(tie,T(a.mouth(t))@a.world(t).to_quaternion().to_matrix().to_4x4()@T((0,.030,-.135))@RO(sw-.05,4,'X')@RO(sw*.8,4,'Y'),f)
    if mug: held(R,PM.mug(),a,'Right' if mug=='R' else 'Left',RO(0,4,'X'))
    return a
def loc(a,t):
    """his own space: x to his left, -y in front, z up from the floor he stands on"""
    return a.world(t)@T((0,0,a.ground))
def held(R,o,a,hand,M=Matrix(),s=1.):
    for f in R.fr: key(o,a.grip(hand,R.T(f))@M@Matrix.Scale(s,4),f)
    return o
MUGR=dict(R=H([.13,.34,-.16],(-.55,.85,.0),(-.8,-.55,0),62,pole=(.9,-.3,-.7)))      # the mug in front of him
# ------------------------------------------------------------------ Gold Suit Man
def gold(R,lost=(),lose=None,cut=None,mo=STAND,tilt=None,**k):
    k['face']={**GRIN,**k.get('face',{})}; h=MN.man(lost,lose); k.setdefault('hands',SIDE); a=actor(R,'g',h,mo,**k)
    if tilt: W0=a.world; a.world=lambda t=None:(lambda t:(lambda W:T(W.translation+V((0,0,.95)))@tilt(t)@T(-W.translation-V((0,0,.95)))@W)(W0(t)))(a.tw if t is None else t)
    fr=R.fr if cut is None else sorted(set(R.fr)|{round(cut*24)+1}); a.bake(fr); face(h,a.d,R.fr,R.vo,'g',R.T); a.piece=None
    if lose:
        for f in R.fr:
            for o in h.parts.values(): o.hide_render=False
            MN.gone(h,R.T(f)>=cut)
            for o in h.parts.values(): o.keyframe_insert('hide_render',frame=f)
        bpy.context.scene.frame_set(round(cut*24)+1); a.cutat=a.point(dict(armL='LeftArm',armR='RightArm',legL='LeftUpLeg',legR='RightUpLeg')[lose],h.joint[lose],cut); a.piece=MN.freeze(h,lose,a.cutat,'piece_'+lose)
    return a
THUMB=hands(L=H([.30,.10,-.46],(.0,.05,-1),(-1,.1,0),84,thumb=-60),R=H([.30,.10,-.46],(.0,.05,-1),(-1,.1,0),84,thumb=-60)); STIFF=hands(R=H([.30,.03,-.52],(.0,.05,-1),(-1,.1,0),16),L=H([.30,.03,-.52],(.0,.05,-1),(-1,.1,0),16))
def part(k,h_=STIFF):
    """one loose part of Gold Suit Man, as an object with its cut end at the origin and its length down -Z"""
    h=MN.man((),k); a=X.Actor(h,STAND['clip'],at=(0,0),yaw=0,pin=True,hands=h_); a.ct=STAND['ct']; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.bake([1]); bpy.context.scene.frame_set(1); q=MN.freeze(h,k,a.point(dict(armL='LeftArm',armR='RightArm',legL='LeftUpLeg',legR='RightUpLeg')[k],h.joint[k],0),'part_'+k)
    for o in list(h.parts.values()): bpy.data.objects.remove(o)
    bpy.data.objects.remove(h.rig); return q
# ------------------------------------------------------------------ Nelson
CHAIR=(PL.TX+.56,PL.TY)
def sit(t,s,G,P):
    for S_ in('Left','Right'): r=RO(math.radians(-84),3,'X'); s._turn(G,P,S_+'UpLeg',r); s._turn(G,P,S_+'Leg',r.inverted())
REST=hands(R=H([.20,.42,-.36],(-.45,.9,-.05),(-.3,0,-1),14),L=H([.20,.42,-.36],(-.45,.9,-.05),(-.3,0,-1),14))
def fork_at(tip,dr,w=1.,n=(0,0,-1)):
    """right hand holding the fork so that its points are at tip(t), pointing along dr(t)"""
    def go(t,a): p,d=V(ev(tip,t)),V(ev(dr,t)).normalized(); W=a.world(t).to_3x3(); return {'Right':X.blade_hand(p-d*.141*FS,d,V(n) if abs(d.z)<.7 else W@V((0,1,0)),grip=72,pole=(W@V((-.35,.25,-1.))).normalized())}
    return go
def nelson(R,seat=True,fork=True,bib=False,wet=False,**k):
    h=CR.nelson(); hh=h.rig.data.bones['Hips'].head_local.z-h.ground
    if seat: k.setdefault('at',(CHAIR[0],CHAIR[1],.50-hh)); k.setdefault('yaw',-90); k.update(post=sit,floor=False); k.setdefault('hands',REST)
    k.setdefault('hands',SIDE); k.setdefault('lean',lean(3,0,1.)); a=actor(R,'n',h,**k)
    if bib: napkin(h,R,bib if callable(bib) else None)
    finish(R,'n',a)
    if fork: a.fork=held(R,D.fork(),a,'Right',Matrix(),FS)
    return a
def napkin(h,R,show=None):
    """a white napkin tied round his neck, lying on the shirt"""
    m=Q.fabric('Napkin',(.92,.92,.90),.85,400,.3); B=h.rig.data.bones; src=np.concatenate([np.array([tuple(v.co) for v in o.data.vertices]) for n,o in h.parts.items() if n.startswith(('body','outfit'))]); nk=B['Neck'].head_local; n,mz=17,15; P=[];F=[]
    for j in range(mz):
        z=nk.z+.035-.36*j/(mz-1); hw=(.07+.13*min(1,j/6))*(1 if j<11 else 1-.12*(j-10)); 
        for i in range(n):
            x=(i/(n-1)*2-1)*hw; q=src[(np.abs(src[:,0]-x)<.018)&(np.abs(src[:,2]-z)<.022)]; y=q[:,1].min() if len(q) else nk.y-.08; P.append([x,y-.012-.004*sin(i*1.3+j*.5),z])
    A=np.array(P).reshape(mz,n,3)
    for _ in range(3): A[1:-1,:,1]=np.minimum(A[1:-1,:,1],(A[:-2,:,1]+2*A[1:-1,:,1]+A[2:,:,1])/4); A[:,1:-1,1]=np.minimum(A[:,1:-1,1],(A[:,:-2,1]+2*A[:,1:-1,1]+A[:,2:,1])/4)
    F=[(j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1) for j in range(mz-1) for i in range(n-1)]; o=base.mesh('napkin',A.reshape(-1,3),F,m); o.modifiers.new('s','SOLIDIFY').thickness=.004; c=[base.tube([(s*.07,A[0,0,1]+.01,nk.z+.035),(s*.075,nk.y+.0,nk.z+.05),(s*.05,nk.y+.075,nk.z+.055),(0,nk.y+.085,nk.z+.055)],.008,m,8) for s in(-1,1)]; h.rigid('Spine2',[o]+c,'napkin')
    if show:
        for x in [h.parts['napkin']]:
            for f in R.fr: x.hide_render=not show(R.T(f)); x.keyframe_insert('hide_render',frame=f)
def LK(p,w=.9): return lambda t:(V(ev(p,t)),w)
def Cam(at,look,lens,focus,fstop=8.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def door(R,h,a):
    lf=[c for c in h.children if c.name.startswith('leaf')][0]
    for f in R.fr: lf.rotation_euler=(0,0,math.radians(-ev(a,R.T(f)) if not isinstance(a,(int,float)) else -a)); lf.keyframe_insert('rotation_euler',frame=f)
def move(R,h,M):
    for f in R.fr: key(h,M(R.T(f)),f)
def spin(R,c,k):
    for f in R.fr: c.rotation_euler=(math.radians(ev(k,R.T(f))),0,0); c.keyframe_insert('rotation_euler',frame=f)
def bob(t,p=0.): return V((.05*sin(t*1.1+p),.03*sin(t*.9+1+p),.10*sin(t*1.4+p)))
# ================================================================== the shots
def S01(R):
    h,b,c=PL.out(R,level=0); door(R,h,[[0,20],[.5,105]]); y=lambda t:3.55-.62*max(0,t-.25)
    pancake(R,WALK,mug='R',at=lambda t:(0,y(t)),yaw=0,hands=hands(**MUGR,L=H([.27,.05,-.48],(0,.2,-1),(-1,0,0),22)),face={'smile':.6},look=LK((.6,-6,1.4),.5)); nelson(R,hands=both(REST,fork_at(lambda t:V((4.10,1.72,1.18+.01*sin(t*2))),(-.12,0,1))),look=lambda t:(V((0,y(t),1.45)),.9),face={'smile':.25})
    return Cam([[0,(-1.0,-8.6,2.35)],[4.4,(-.7,-7.6,2.1)]],[[0,(.2,3.2,1.75)],[4.4,(.35,3.,1.6)]],32,(0,2.5,1.4),11.)
def S02(R):
    PL.out(R,level=0); P0=(2.42,-.05); ts=.42; tip=lambda t:V((P0[0]+.30+.55*(1-S(t/ts))+(.05*abs(sin((t-ts)*7)) if ts<t<1.2 else 0),P0[1]-.10,1.40+.01*sin(t*5)))
    pancake(R,mug='R',at=P0,yaw=lambda t:8+30*S((t-.65)/.3),hands=hands(**MUGR,L=H([[0,(.27,.05,-.48)],[1.7,(.27,.05,-.48)],[2.2,(.16,.34,.02)]],[[0,(0,.2,-1)],[1.8,(0,.2,-1)],[2.2,(-.7,.3,.5)]],(-.6,-.8,0),14)),look=lambda t:(V((2.2,-3,1.5)).lerp(V((3.45,-.95,1.25)).lerp(V((3.5,-1.0,1.62)),S((t-1.5)/.3)),S((t-.5)/.22)),.9),face={'shock':[[0,0],[.45,0],[.6,.75],[4,.6]],'panic':[[0,0],[2.2,0],[2.5,.5],[4,.6]],'eyes_left':[[0,0],[.45,0],[.55,.8],[1.2,.3]]})
    nelson(R,seat=False,at=(3.62,-.42),yaw=-108,lean=lean(10),hands=both(hands(L=H([.18,.30,-.18],(-.2,1,0),(0,0,-1),20)),fork_at(tip,(-1,0,-.04),n=(0,1,.35))),look=LK((2.45,0,1.35)),face={'smile':.2})
    return Cam([[0,(2.62,-3.35,1.55)],[4,(2.66,-3.0,1.56)]],(2.86,0,1.42),36,'p',5.6)
def S03(R):
    PL.out(R,level=0); P0=(2.05,-.1)
    pancake(R,mug='L',at=P0,yaw=lambda t:40-12*S((t-1.5)/.3),lean=lean([[0,2],[.4,-4],[.7,8],[1.5,3],[1.9,0]]),hands=hands(L=H([.20,.30,-.20],(-.5,.85,0),(-.8,-.5,0),62,pole=(.9,-.3,-.7)),R=H([[0,(.10,.33,-.02)],[1.45,(.10,.33,-.02)],[1.75,(.62,-.02,.22)]],[[0,(-.8,.3,.3)],[1.45,(-.8,.3,.3)],[1.75,(1,-.20,.16)]],[[0,(0,-1,0)],[1.45,(0,-1,0)],[1.75,(0,0,-1)]],[[0,10],[1.5,10],[1.8,70]],pole=(.5,-.5,-.7),thumb=20)),look=LK((3.5,-1.4,1.6),.85),face={'mad':[[0,.2],[.5,.7],[3,.6]],'shock':.3})
    return Cam([[0,(3.55,-2.9,1.62)],[3.6,(3.35,-2.75,1.58)]],[[0,(1.75,.4,1.52)],[1.4,(1.75,.4,1.52)],[2.0,(1.35,.8,1.62)]],[[0,33],[1.4,33],[2.,27]],'p',9.)
def S04(R):
    PL.out(R,level=0); tip=lambda t:V((3.02,-.12,1.36)).lerp(V((3.18,-.34,1.20)),S((t-.55)/.5)); a=nelson(R,seat=False,at=(3.66,-.02),yaw=-68,lean=lean([[0,6],[.6,6],[1.1,0]]),hands=both(hands(L=H([.18,.30,-.18],(-.2,1,0),(0,0,-1),20)),fork_at(tip,lambda t:V((-1,-.05,.1)).lerp(V((-.8,-.1,.75)),S((t-.55)/.5)))),look=lambda t:(V((2.2,-.4,1.6)).lerp(V((3.1,-.4,1.05)),S((t-1.45)/.25)*(1-S((t-2.2)/.2))),.9),face={'shock':[[0,.25],[.6,.25],[1,0]],'sad':[[0,0],[.8,.35]]})
    return Cam([[0,(2.2,-1.75,1.58)],[2.6,(2.3,-1.6,1.58)]],(3.55,-.03,1.47),42,'n',4.5)
def S05(R):
    h,b,c=PL.out(R,level=0); hit=1.05; v=3.4; x=lambda t:-3.55+v*(t-hit); spin(R,c,lambda t:0 if t<hit else 180+1800*(1-S((t-hit)/1.7)**.5) if t<hit+1.7 else 180) ; at=V((-3.62,-.82,1.42))
    k=lambda t:S((t-hit+.42)/.3)*(1-S((t-hit-.10)/.25)); gold(R,mo=RUN,at=lambda t:(x(t),-1.35+.0*t),yaw=90,lean=lambda t:(8,-14*k(t)),hands=lambda t,a:({'Left':dict(at=V((x(t)-.0,-1.35,1.4)).lerp(at,.9)+V((.0,0,.30*(1-S((t-hit+.1)/.16)))),dir=V((.3,.7,.6)),palm=V((.5,.8,-.2)),pole=V((-.4,-.2,-1)),grip=6,w=k(t))} if k(t)>0 else {}),look=lambda t:(V((-3.6,-.6,1.4)).lerp(V((x(t)+1.5,-5.5,1.6)),S((t-hit-.05)/.2)),.9))
    return Cam([[0,(-3.5,-5.2,1.55)],[3.4,(-3.3,-4.7,1.55)]],[[0,(-3.55,-.6,1.50)],[3.4,(-3.5,-.6,1.42)]],30,(-3.6,-.8,1.4),8.)
def up(t,t0=1.35,a=2.4,z1=99): u=max(0,t-t0); return min(z1,a*u*u if u<1.2 else a*1.44+2*a*1.2*(u-1.2))
def hang(H_,kick=1.,sway=1.,hand='R'):
    """dangling by one hand from the door knob; H_(t) is the house"""
    def world(t,W,a): k=H_(t)@PL.KNOB; return T(k)@RO(.10*sway*sin(t*2.6),4,'X')@RO(.16*sway*sin(t*2.1+1),4,'Y')@T(V((.30,-.20,-2.02-a.ground)))
    grip=lambda t,a:{'Right':dict(at=H_(t)@(PL.KNOB+V((-.03,-.03,-.10))),dir=V((.1,.5,.9)),palm=V((0,1,0)),pole=V((-.8,-.6,-.3)),grip=60,w=1.)}
    return world,grip
KICK=dict(clip='09_01',ct=lambda t:.467+(t*1.15+.1)%.75)
def S06(R):
    h,b,c=PL.out(R,state='dirt',level=0,rate=('9%','4%')); go=1.35; HM=lambda t:T(HOME+V((0,0,up(t)+(.02*sin(t*60) if .7<t<go else 0))))@RO(.02*sin(max(0,t-go)*2.2),4,'Y'); move(R,h,HM); door(R,h,0); K=lambda t:HM(t)@PL.KNOB; w,grip=hang(HM); lift=1.72
    feet=lambda t:V((.62,2.42,0))
    def world(t,W,a):
        W1=w(t,W,a); u=S((t-lift)/.30); q=W.to_quaternion().slerp(W1.to_quaternion(),u); return T(W.translation.lerp(W1.translation,u))@q.to_matrix().to_4x4()
    mo=dict(clip='09_01',ct=lambda t:.467+(t*1.15+.1)%.75)
    a=pancake(R,mo,at=feet,yaw=180,world=world,floor=False,swing=.08,lean=lambda t:(-6,0),hands=lambda t,a:{**grip(t,a),**({'Left':dict(at=loc(a,t)@V((.62,.0+.12*sin(t*13),1.75+.12*sin(t*17))),dir=V((.3,0,1)),palm=V((0,-1,0)),pole=V((.7,0,-.7)),grip=8,w=S((t-1.5)/.2))} if t>1.5 else {})},look=lambda t:(V((.5,-4,-.5)).lerp(V((1.,-3,0)),.5),S((t-1.4)/.25)*.95),face={'panic':[[0,0],[1.2,0],[1.5,1.]],'shock':[[0,0],[1.35,0],[1.6,.6]]})
    clods=PL.dust((0,4.8,0),go,160,1.6,4,(.12,.07,.04),1.2); R.tick.append(clods.set); D2=falling(R,HM,go)
    return Cam([[0,(-3.0,-4.0,1.2)],[3.8,(-2.6,-4.2,1.1)]],[[0,(.1,3,1.55)],[1.4,(.1,3,1.6)],[2.4,(.2,3,3.0)],[3.8,(.2,3,8.5)]],[[0,33],[1.4,33],[3,27]],(0,3,2),11.,shake=[[0,0],[.7,0],[.9,.010],[1.8,.012],[2.6,.0]])
def falling(R,HM,t0,n=46):
    """earth dropping from under the house as it goes up"""
    r=np.random.default_rng(8); p=np.stack([r.uniform(-2.2,2.2,n),4.8+r.uniform(-1.7,1.7,n),0*r.random(n)],1); ts=t0+r.uniform(0,2.6,n)**1.; z=np.array([HM(t).translation.z for t in ts]); vz=np.array([(HM(t+.01).translation.z-HM(t).translation.z)*60 for t in ts])*.55; p[:,2]=z-.1; s=PL.Spray(p,np.stack([0*vz,0*vz,vz],1),ts,r.uniform(.03,.11,n),Q.mat('Clod2',(.10,.06,.035),.95),floor=.0,name='clod2'); R.tick.append(s.set); return s
def S07(R):
    h,b,c=PL.out(R,state='dirt',level=0,rate=('9%','4%')); Z=lambda t:19+3.6*t; HM=lambda t:T(HOME+V((0,0,Z(t))))@RO(.03*sin(t*1.7),4,'Y'); move(R,h,HM); door(R,h,0); w,grip=hang(HM)
    a=pancake(R,KICK,yaw=0,world=w,floor=False,swing=.08,lean=lambda t:(4,0),hands=lambda t,a:{**grip(t,a),'Left':dict(at=loc(a,t)@V((.60,-.25+.12*sin(t*9),1.35+.14*sin(t*11))),dir=V((.5,-.6,.3)),palm=V((0,0,-1)),pole=V((.7,0,-.7)),grip=8,w=1)},look=lambda t:(HM(t)@V((1.2,-4.,-8)).lerp(V((.4,-5.5,2.6)),S((t-1.5)/.3)*(1-S((t-2.3)/.3))),.95),face={'panic':1.,'shock':.5})
    m=PM.mug(); p0=HM(.25)@PL.KNOB+V((.75,-.55,-.75))
    for f in R.fr: t=R.T(f); u=max(0,t-.25); key(m,T(p0+V((.25*u,-.25*u,3.6*u-4.9*u*u)))@RO(u*7,4,'X')@RO(u*3,4,'Y')@Matrix.Scale(1.5,4),f)
    r=np.random.default_rng(3); n=60; s=PL.Spray(np.array(p0)[None]+r.normal(0,.03,(n,3)),np.stack([.25+r.normal(0,.35,n),-.25+r.normal(0,.35,n),3.6+r.normal(0,.5,n)],1),.27+r.uniform(0,.35,n),r.uniform(.010,.034,n),Q.mat('CoffeeD',(.06,.022,.008),.1,Coat_Weight=1.),name='cof'); R.tick.append(s.set)
    return Cam(lambda t:HM(t)@V((1.55,-4.3,3.9)),lambda t:HM(t)@V((.35,-2.4,-.55)),25,'p',11.,hand=2.,fill=.12)
def S08(R):
    h,b,c=PL.out(R,state='dirt',level=0,rate=('9%','4%')); h.matrix_world=T(HOME+V((0,0,60))); j=PL.jug(); j.rotation_mode='QUATERNION'; e=V((PL.TX+.20,PL.TY-.37,PL.TH+.004)); down=1.55
    hp=lambda t:V((PL.TX+.22,PL.TY-.55,1.06)).lerp(e+V((.10,-.02,.10)),S((t-down+.45)/.45)); hm=lambda t:hp(t) if t<down+.15 else hp(t).lerp(V((PL.TX+.34,PL.TY-.22,.86)),S((t-down-.15)/.3))
    a=nelson(R,look=lambda t:(V((0,3.,18)).lerp(V((PL.TX+.1,PL.TY-.35,.8)),S((t-1.15)/.2)*(1-S((t-1.8)/.2))),1.),hands=lambda t,x:{**fork_at((4.12,1.72,1.12),(-.15,0,1))(t,x),'Left':dict(at=hm(t),dir=V((-.9,.1,.1)),palm=V((0,1,0)),pole=V((.3,-.6,-.8)),grip=52 if t<down+.12 else 20,w=1.)},face={'smile':.15,'shock':[[0,.3],[1,.1]]})
    for f in R.fr: t=R.T(f); p=a.grip('Left',min(t,down)).translation; k=S((t-down+.12)/.12); key(j,T((p+V((-.02,0,-.10))).lerp(e,k))@RO(pi,4,'Z')@Matrix.Scale(1.25,4),f)
    return Cam([[0,(1.95,-.75,1.36)],[2.6,(2.12,-.55,1.34)]],(4.26,1.36,1.10),40,'n',5.6)
def S09(R):
    h,b,c=PL.out(R,state='dirt',level=1,rate=('9%','0%')); h.matrix_world=T(HOME+V((0,0,60))); hit=2.2; spin(R,c,lambda t:0 if t<hit else 180*S((t-hit)/.32)+26*math.exp(-max(0,t-hit-.3)*5)*sin(max(0,t-hit-.3)*16)); tip=V((-3.70,-.83,1.62))
    gold(R,at=(-4.55,-1.02),yaw=lambda t:38+22*S((t-1.7)/.35)*(1-S((t-2.65)/.3)),look=lambda t:(V((-3.4,-4.4,1.65)).lerp(V((-3.6,-.7,1.35)),S((t-1.65)/.22)*(1-S((t-2.6)/.2))),.95),hands=lambda t,a:{**{'Right':dict(at=loc(a,t)@V((-.30,-.02,.92)),dir=V((0,0,-1)),palm=V((1,0,0)),pole=V((-1,.3,0)),grip=26,w=1.)},'Left':dict(at=loc(a,t)@V((.34,-.30,1.42)).lerp(V((0,0,0)),0) if t<1.75 else (loc(a,t)@V((.34,-.30,1.42))).lerp(tip+V((-.17,-.02,.03-.30*S((t-hit)/.12))),S((t-1.75)/.4)*(1-S((t-hit-.25)/.4))),dir=V((.2,-.2,1)).lerp(V((1,.1,-.1)),S((t-1.8)/.3)*(1-S((t-hit-.25)/.4))),palm=V((.4,-1,0)).lerp(V((0,0,-1)),S((t-1.8)/.3)*(1-S((t-hit-.25)/.4))),pole=V((.4,-.4,-1)),grip=30,w=1.)},lean=lean(2))
    return Cam([[0,(-3.35,-3.5,1.62)],[3.2,(-3.45,-3.15,1.6)]],(-4.05,-.75,1.50),40,'g',6.3)
def S10(R):
    h,b,c=PL.out(R,state='hole',level=1,rate=('0%','9%')); hit=.95; g=26.
    def HM(t): z=.5*g*(hit*hit-t*t)*.9 if t<hit else -4.05*(1-math.exp(-(t-hit)*7))+.18*sin((t-hit)*5)*math.exp(-(t-hit)*1.2); return T(HOME+V((0,0,z)))@RO(.05*math.exp(-max(0,t-hit)*2)*sin(t*4),4,'Y')
    move(R,h,HM); door(R,h,0); w=PL.Water(lambda t:.02 if t<hit else .04+.16*math.exp(-(t-hit)*1.5)); R.tick.append(w.set); plug=[]
    lawn=[o for o in bpy.data.objects if o.name.startswith('pond')]; cv=PL.patch(-PL.HOLE[0],PL.HOLE[0],4.8-PL.HOLE[1],4.8+PL.HOLE[1],.0,bpy.data.materials['Dirt'],'plug')
    for f in R.fr: hide(cv,R.T(f)<hit,f); hide(w.o,R.T(f)>=hit,f)
    r=np.random.default_rng(5); n=900; an=r.uniform(0,2*pi,n); k=r.random(n); ed=np.stack([2.7*np.cos(an),4.8+2.2*np.sin(an),0*an],1); sp=3.+9.*k; el=r.uniform(.9,1.45,n); v=np.stack([np.cos(an)*np.cos(el)*sp,np.sin(an)*np.cos(el)*sp,np.sin(el)*sp],1); R.tick.append(PL.Spray(ed,v,hit+r.uniform(0,.45,n),.02+.085*r.random(n)**2.2,floor=-.12).set); R.tick.append(PL.Crown((0,4.8,0),hit,2.7,2.2,3.3,1.25).set); R.tick.append(PL.dust((0,4.8,0),hit,120,5.,3,(.12,.07,.04),7.).set); R.tick.append(bubbles((1.2,5.35,0),hit+.8,28).set)
    a=nelson(R,look=lambda t:(V((0,4.8,max(.5,HM(t).translation.z+1))),.9),face={'shock':[[0,.1],[hit,.2],[hit+.15,.8]]},fork=True)
    return Cam([[0,(-1.6,-6.8,2.7)],[3.2,(-1.4,-6.3,2.7)]],[[0,(.6,4.8,3.6)],[hit,(.7,4.8,1.9)],[3.2,(.7,4.8,1.2)]],30,(0,4.8,1),11.,shake=[[0,0],[hit-.02,0],[hit+.04,.05],[hit+.5,.02],[hit+1.2,0]])
def bubbles(at,t0,n=30,v=.35,seed=2,sz=.05,spread=.5,life=1.6,flat=True):
    """bubbles that sit on the water for a while"""
    r=np.random.default_rng(seed); p=np.stack([at[0]+r.normal(0,spread,n),at[1]+r.normal(0,spread,n),at[2]-.07+0*r.random(n)],1); return PL.Spray(p,np.zeros((n,3)),t0+r.uniform(0,2.,n),r.uniform(.4,1.4,n)*sz,g=0.,life=life,name='bub')
def fish(seed): o=PM.mackerel(seed); return o
def S11(R):
    h,b,c=PL.out(R,state='hole',level=2,rate=('0%','9%')); h.matrix_world=T(HOME+V((0,0,-4.05))); w=PL.Water(lambda t:.025); R.tick.append(w.set); a=nelson(R,look=lambda t:(V((.6,4.4,.0)).lerp(V((1.4,-.9,1.25)),S((t-.45)/.2)).lerp(V((PL.TX+.1,PL.TY,.80)),S((t-2.25)/.2)),1.),hands=both(REST,fork_at((4.18,1.70,1.15),(-.12,0,1))),face={'smile':[[0,0],[2.2,0],[2.5,.4]]}); soak(R,a)
    fi=fish(3)
    for f in R.fr: t=R.T(f); q=max(0,1-(t%.9)/.35) if t>.2 else 0; key(fi,T((PL.TX+.10,PL.TY,PL.TH+.075+.05*sin(pi*(1-q))*(q>0)))@RO(.35+.5*sin(t*22)*q,4,'Z')@RO(.10*sin(t*25)*q,4,'X'),f)
    r=np.random.default_rng(3); n=70; p=np.stack([r.uniform(3.4,5.2,n),r.uniform(.3,2.2,n),0*r.random(n)+4.5],1); R.tick.append(PL.Spray(p,np.stack([0*r.random(n),0*r.random(n),-3-r.random(n)],1),r.uniform(-1.2,.9,n),r.uniform(.010,.024,n),floor=0.).set)
    return Cam([[0,(1.95,-.75,1.36)],[2.9,(2.12,-.55,1.34)]],(4.26,1.36,1.10),40,'n',5.6)
def soak(R,a):
    """weed on his head, drops off the end of his nose and the table"""
    h=a.p; g=Q.mat('Weed',(.035,.13,.03),.25,Coat_Weight=.8); top=h.sk['top'] if 'top' in h.sk else h.eye.z+.13; r=random.Random(4); L=[]
    for i in range(7):
        x=r.uniform(-.06,.06); y=h.eye.y+.10+r.uniform(-.05,.05); s=1 if i%2 else -1; P=[(x,y,h.eye.z+.135),(x+s*.05,y-.03,h.eye.z+.125),(x+s*.088,y-.05,h.eye.z+.06),(x+s*.100,y-.055,h.eye.z-.03-.05*r.random())]; L.append(base.tube(P,[.012,.013,.011,.004],g,6))
    a.p.rigid('Head',L,'weed'); n=26; ts=np.sort(np.random.default_rng(1).uniform(-.3,R.s,n)); P=np.array([tuple(a.mouth(max(0,t))+V((-.045,0,.035)) if i%2 else (PL.TX-.36,PL.TY-.45+.9*((i*.37)%1),PL.TH-.17)) for i,t in enumerate(ts)]); R.tick.append(PL.Spray(P,np.zeros((n,3)),ts,np.full(n,.009),floor=0.,name='drip').set)
def water_in(R,n=70,seed=1,up_=lambda t:V((0,0,1))):
    """bubbles going up through the kitchen"""
    r=np.random.default_rng(seed); p=np.stack([r.uniform(-1.6,1.6,n),r.uniform(-1.3,1.6,n),r.uniform(-1.4,.6,n)],1); s=PL.Spray(p,np.stack([r.normal(0,.05,n),0*r.random(n),r.uniform(.5,1.1,n)],1),r.uniform(-1.8,R.s,n),r.uniform(.006,.030,n)**1.,Q.mat('Bub',(.55,.85,.95),.04,Coat_Weight=1.,emit=.12),g=0.,life=1.7,name='bub'); s.set0=s.set; R.tick.append(s.set); return s
def murk(R):
    import shop; shop.area((0,-1.2,1.33),(0,.3,-1),1.6,70,(.50,.95,1.)); shop.area((-1.3,-3.2,.8),(0,0,0),1.4,60,(.55,.90,1.)); shop.area((0,2.6,.5),(0,1.2,.2),1.1,60,(.35,.85,1.)); o=PL.box((-3,2.9,-2),(3,3.0,2),Q.mat('Deep',(.03,.30,.38),1.,emit=1.1),'deep'); return o
def swim(R,L,W=lambda t:Matrix()):
    for o,p,v,ph in L:
        for f in R.fr: t=R.T(f); x=p+V((v*(t-R.s/2),.10*sin(t*.8+ph),.07*sin(t*1.1+ph))); key(o,W(t)@T(x)@RO(0 if v<0 else pi,4,'Z')@RO(.22*sin(t*9+ph),4,'Z')@RO(pi/2*0,4,'X'),f)
def S12(R):
    e=PL.inside(R); murk(R); water_in(R); FL=-PL.RH; L=[(fish(i),V(p),v,i*1.3) for i,(p,v) in enumerate((((-.9,.6,.55),.30),((.85,.9,.75),-.35),((1.2,-.2,-.1),-.28),((-1.1,-.3,-.35),.25),((.2,1.2,1.0),.4)))]; swim(R,L)
    hf=fish(8); hb=fish(9); jolt=lambda t:S((t-1.0)/.16)
    a=pancake(R,at=lambda t:(0.05,.42+.10*jolt(t),FL-.30+.30*jolt(t)+.04*sin(t*1.8)),yaw=lambda t:-10+20*jolt(t),floor=False,swing=.16,lean=lean([[0,6],[1.0,8],[1.15,-6],[2,0]]),mug='R',hands=lambda t,x:hands(R=H([[0,(.13,.34,-.10)],[.6,(.05,.36,.10)],[1.0,(.05,.36,.10)],[1.2,(.55,.18,.30)],[3,(.60,.20,.25)]],(-.55,.85,.0),(-.8,-.55,0),62,pole=(.9,-.3,-.7)),L=H([[0,(.28,.25,-.30)],[1.0,(.28,.25,-.30)],[1.25,(.55,.22,.45)],[2.2,(.62,.15,.30)],[3,(.55,.2,.5)]],[[0,(0,1,0)],[1.2,(.2,.1,1)]],(-1,.3,0),6))(t,x),look=lambda t:(V((0,-5,-.1)).lerp(V((.9,-1.0,.0)),S((t-1.05)/.1)*(1-S((t-1.7)/.2))),.9),face={'smile':[[0,.3],[.9,.3],[1,0]],'panic':[[0,0],[.95,0],[1.1,1.]],'shock':[[0,0],[1.,0],[1.1,.7]],'eyes_down':[[0,.3],[.9,.6],[1.05,0]]})
    for f in R.fr: t=R.T(f); key(hf,a.st.frame(a,PM.ND,t)@T((.02,-.02,.10))@RO(.5+.3*sin(t*14),4,'Z'),f); g=a.grip('Left',t); key(hb,a.st.frame(a,6,t)@RO(12.6,4,'Z')@T((.15,-.30,.02))@RO(.7+.4*sin(t*17),4,'Y'),f)
    return Cam([[0,(.1,-3.9,.22)],[4,(.0,-3.45,.18)]],(0,.6,.10),33,'p',8.,hand=5.,ao=.5,fill=0,exposure=.05,roll=lambda t:2.2*sin(t*1.1),shake=[[0,0],[.98,0],[1.02,.03],[1.35,0]])
def S13(R):
    h,b,c=PL.out(R,state='hole',level=2,rate=('0%','9%'),brd=False); HM=lambda t:T(HOME+V((0,0,-4.05+.35*S((t-2.2)/.6)+.03*sin(t*2))))@RO(.10*S((t-2.2)/.6),4,'Y'); move(R,h,HM); w=PL.Water(lambda t:.03+.05*S((t-.5)/.4)*(1-S((t-2.4)/.8))); R.tick.append(w.set); s=PL.spatula(); push=lambda t:S((t-.15)/1.9)
    SM=lambda t:T(V((-7.0,4.5,1.15)).lerp(V((-3.15,4.5,.15)),push(t)))@RO(.08+.16*push(t),4,'Y')     # the blade goes down into the pond
    for f in R.fr: key(s,SM(R.T(f)),f)
    g1=lambda t:SM(t)@V((-2.5,0,.58)); g2=lambda t:SM(t)@V((-3.3,0,.79)); feet=lambda t:(SM(t)@V((-2.95,0,0)))
    gold(R,mo=dict(clip='17_08',ct=lambda t:.4+1.1*2*push(t)),at=lambda t:(feet(t).x,4.02),yaw=78,lean=lean(16),look=lambda t:(V((-1,4.4,.2)).lerp(V((-4,-3,1.7)),S((t-.75)/.2)*(1-S((t-2.4)/.3))),.95),hands=lambda t,a:{'Left':dict(at=g1(t)+V((-.06,-.10,.02)),dir=V((.3,.6,.4)),palm=V((.2,.9,-.3)),pole=V((-.2,-.8,-.6)),grip=58,w=1.),'Right':dict(at=g2(t)+V((-.06,-.10,.02)),dir=V((.3,.6,.4)),palm=V((.2,.9,-.3)),pole=V((-.4,-.8,-.5)),grip=58,w=1.)})
    R.tick.append(bubbles((1.2,5.35,0),0.,30).set); return Cam([[0,(-5.7,-1.0,2.0)],[3,(-4.6,-1.0,2.0)]],[[0,(-6.6,4.6,1.05)],[3,(-4.0,4.6,.90)]],27,'g',11.)
def S14(R):
    e=PL.inside(R); murk(R); water_in(R,50,3); FL=-PL.RH; s=PL.spatula(); L=[(fish(i),V(p),v,i*1.3) for i,(p,v) in enumerate((((-.5,.5,.55),.30),((.7,.9,-.2),-.35)))]; swim(R,L)
    for f in R.fr: t=R.T(f); key(s,T((-3.2+3.0*S((t-.1)/1.3),2.55,-.25+.6*S((t-.1)/1.3)))@RO(-.12,4,'Y')@RO(-1.15,4,'X')@Matrix.Scale(.45,4),f)
    a=pancake(R,at=(-.10,.15,FL),yaw=lambda t:-8+16*S((t-.95)/.2),swing=.12,hands=SIDE,look=lambda t:(V((-.3,-5,.25)).lerp(V((2.6,-1.3,.42)),S((t-.45)/.18)*(1-S((t-.95)/.15))),.95),face={'shock':[[0,.1],[.5,.7],[1,.6]],'sad':[[0,0],[1.,0],[1.3,1.]],'eyes_right':[[0,0],[.35,0],[.45,.9],[.9,.9],[1.05,0]]})
    return Cam([[0,(.55,-1.75,.42)],[2.4,(.50,-1.50,.42)]],(.12,.9,.30),30,'p',5.,hand=4.,ao=.5,fill=0,exposure=.05,roll=lambda t:2.*sin(t*1.3+1))
def flip(t,t0=.55,t1=2.45,top=5.6):
    """the house from the pond, once over, to its roof in the hole"""
    u=min(1,max(0,(t-t0)/(t1-t0))); a=HOME+V((0,0,-4.05)); b=PL.FLIPPED.translation; c0=a+V((0,0,2.1)); c1=HOME+V((0,0,PL.WH-2.1)); c=c0.lerp(c1,u)+V((0,0,4*top*u*(1-u))); an=pi*(1.08*S(u*1.02) if u<1 else 1.); an=pi*u+.0; return T(c)@RO(an,4,'Y')@T((0,0,-2.1))
def S15(R):
    h,b,c=PL.out(R,state='hole',level=2,rate=('0%','9%'),brd=False); t0,t1=.55,2.9; HM=lambda t:flip(t,t0,t1,6.2); move(R,h,HM); door(R,h,lambda t:0 if t<1.1 else 60+50*sin(t*6)); w=PL.Water(lambda t:.03+.14*S((t-t0)/.1)*math.exp(-max(0,t-t0)*1.2)); R.tick.append(w.set); s=PL.spatula(); k=lambda t:-.05+.55*0+(.55-.95*S((t-t0+.12)/.22))
    SM=lambda t:T(V((-3.15,4.5,.15+.55*S((t-t0+.1)/.25))))@RO(.24-.44*S((t-t0+.12)/.25)+.05*math.exp(-max(0,t-t0-.2)*4)*sin((t-t0)*22),4,'Y')
    for f in R.fr: key(s,SM(R.T(f)),f)
    g1=lambda t:SM(t)@V((-2.5,0,.58)); g2=lambda t:SM(t)@V((-3.3,0,.79)); gold(R,at=(-6.05,4.02),yaw=78,lean=lean([[0,10],[t0-.1,6],[t0+.15,30],[2,20]]),root=lambda t:(0,0,-.16*S((t-t0+.1)/.2)),look=lambda t:(HM(t)@V((0,0,2)),.95),hands=lambda t,a:{'Left':dict(at=g1(t)+V((-.06,-.10,.02)),dir=V((.3,.6,.4)),palm=V((.2,.9,-.3)),pole=V((-.2,-.8,-.6)),grip=58,w=1.),'Right':dict(at=g2(t)+V((-.06,-.10,.02)),dir=V((.3,.6,.4)),palm=V((.2,.9,-.3)),pole=V((-.4,-.8,-.5)),grip=58,w=1.)})
    r=np.random.default_rng(6); n=1100; ts=t0+.05+r.random(n)**1.4*1.7; q=np.stack([r.uniform(-2.5,2.5,n),r.uniform(-1.9,1.9,n),r.uniform(0,4.,n)],1); p=[];v=[]
    for t,x in zip(ts,q): A=HM(t)@V(x); B=HM(t+.02)@V(x); p.append(tuple(A)); v.append(tuple((B-A)/.02*.75))
    nelson(R,look=lambda t:(HM(t)@V((0,0,2)),1.),face={'shock':[[0,.1],[.6,.6]]},hands=both(REST,fork_at((4.12,1.72,1.18),(-.12,0,1))))
    R.tick.append(PL.Spray(p,np.array(v)+r.normal(0,.5,(n,3)),ts,.015+.075*r.random(n)**2.4,floor=-.1).set); R.tick.append(PL.Crown((0,4.8,0),t0,2.4,1.6,2.4,1.).set)
    for i in range(5):
        o=fish(i); tt=.9+.22*i; A=HM(tt)@V((-1+.5*i,-1.9,1.5)); B=HM(tt+.02)@V((-1+.5*i,-1.9,1.5)); vv=(B-A)/.02*.7+V((0,-1.5,1))
        for f in R.fr: t=R.T(f); u=t-tt; hide(o,u>0,f); key(o,T(A+vv*max(0,u)+V((0,0,-4.9*max(0,u)**2)))@RO(u*8+i,4,'Y')@Matrix.Scale(1.6,4),f)
    return Cam([[0,(-3.4,-6.6,2.2)],[3.4,(-2.4,-6.9,2.2)]],[[0,(-1.8,4.8,1.2)],[t0,(-1.7,4.8,1.4)],[1.5,(-1.0,4.8,4.2)],[2.2,(-.9,4.8,4.3)],[3.0,(-.6,4.8,2.2)]],23,(0,4.8,3),11.,shake=[[0,0],[t0,0],[t0+.06,.03],[t0+.5,0]])
def S16(R):
    e=PL.inside(R); murk(R); W=lambda t:RO(-(pi*1.0*S(min(1,t/2.6))+.0),4,'Y'); an=lambda t:-(pi*S(min(1,t/2.6)))
    for f in R.fr: key(e,W(R.T(f)),f)
    lp=PL.lamp()
    for f in R.fr: t=R.T(f); key(lp,T(W(t)@V((0,.4,PL.RH)))@RO(.5*sin(t*7),4,'Y'),f)
    fl=lambda t:-min(PL.RH,1.9)-.0; u=lambda t:.5*sin(t*2.6)
    def pos(t): a=abs(an(t)); return V((.75*sin(a*1.5)*1.,.35,-.10+.22*sin(t*6)))
    def world(t,Wb,a): return T(pos(t))@RO(-1.15*pi*2*S(min(1,t/2.7)),4,'Y')@T(V((0,0,-1.05-a.ground)))
    a=pancake(R,KICK,world=world,floor=False,swing=.25,hands=FLAIL,lean=lambda t:(10*sin(t*7),14*sin(t*5)),face={'panic':1.,'shock':.6})
    r=random.Random(5)
    for i in range(6):
        o=fish(i) if i<5 else PM.mug(); p=[r.uniform(-1.2,1.2),r.uniform(-.8,.9)]; ph=r.uniform(0,6)
        for f in R.fr: t=R.T(f); q=t*3.4+ph; key(o,T((1.15*cos(q)+.2*p[0],p[1],.95*sin(q)))@RO(-q*1.3,4,'Y')@RO(i,4,'Z')@Matrix.Scale(1.25 if i<5 else 1.6,4),f)
    r=np.random.default_rng(4); n=260; an_=r.uniform(0,2*pi,n); q=np.stack([1.3*np.cos(an_),r.uniform(-1.2,1.4,n),1.1*np.sin(an_)],1); v=np.stack([-np.sin(an_)*2.5,0*an_,np.cos(an_)*2.5+1.],1); R.tick.append(PL.Spray(q,v,r.uniform(-.5,2.8,n),r.uniform(.008,.04,n),life=.7).set)
    return Cam((0,-3.9,.0),(0,.5,0),27,'p',8.,hand=5.,ao=.5,fill=0,exposure=.08,shake=[[0,.015],[3,.015]])
def S17(R):
    h,b,c=PL.out(R,state='hole',level=2,rate=('0%','9%'),brd=False); hit=.62; HM=lambda t:(T(V((0,0,6.5*(1-(t/hit)**2))))@T(HOME+V((0,0,PL.WH/2)))@RO(.55*(1-t/hit)*-1,4,'Y')@T(-HOME-V((0,0,PL.WH/2)))@PL.FLIPPED if t<hit else T(V((0,0,-.30*math.exp(-(t-hit)*6)*cos((t-hit)*17)+.0)))@PL.FLIPPED); move(R,h,HM); door(R,h,lambda t:75+(35*sin(t*7)*math.exp(-t*.8)))
    w=PL.Water(lambda t:.04); R.tick.append(w.set); R.tick.append(PL.dust((0,4.8,0),hit,520,6.,3,(.13,.075,.04),4.5).set); r=np.random.default_rng(2); n=500; an=r.uniform(0,2*pi,n); sp=2+6*r.random(n); el=r.uniform(.6,1.3,n); R.tick.append(PL.Spray(np.stack([2.6*np.cos(an),4.8+2.2*np.sin(an),0*an],1),np.stack([np.cos(an)*np.cos(el)*sp,np.sin(an)*np.cos(el)*sp,np.sin(el)*sp],1),hit+r.uniform(0,.1,n),.02+.05*r.random(n)**2,floor=-.1).set)
    fi=fish(2)
    for f in R.fr: t=R.T(f); u=t-1.15; hide(fi,u>0,f); z=max(.06,5.5-4.9*max(0,u)**2*1.4); key(fi,T((-1.35,1.6,z+(.25*abs(sin((u-.9)*9))*math.exp(-(u-.9)*5) if u>.9 else 0)))@RO(u*6 if u<.9 else 5.4,4,'Y')@Matrix.Scale(1.5,4),f)
    return Cam([[0,(-2.0,-5.6,1.5)],[2.4,(-1.8,-5.1,1.5)]],(.15,4.8,1.75),30,(0,3,1.5),11.,shake=[[0,0],[hit-.02,0],[hit+.03,.07],[hit+.35,.02],[hit+.8,0]])
def upside(R,level=2,brd=False,rate=('0%','9%'),open_=100,HM=None):
    h,b,c=PL.out(R,state='hole',level=level,rate=rate,brd=brd); move(R,h,HM or (lambda t:PL.FLIPPED)); door(R,h,open_); w=PL.Water(lambda t:.02,z=-.55); R.tick.append(w.set); return h,b,c
SILL=PL.WH-PL.DOORH      # the top of the door is now the step
def S18(R):
    upside(R); pop=.28; a=pancake(R,at=lambda t:(.02,3.30-.30*S((t-.1)/.35),SILL+.02),yaw=8,swing=.10,lean=lean([[0,40],[.3,30],[.55,10],[1.2,14],[1.7,-8],[2.4,-4]],[[0,0],[.5,8],[1.6,-10]]),hands=hands(R=H([[0,(.45,.20,.10)],[.9,(.45,.20,.10)],[1.35,(.16,-.24,-.28)]],[[0,(0,.3,1)],[1.,(0,.3,1)],[1.35,(-.6,-.5,-.4)]],[[0,(-1,0,0)],[1.35,(0,1,0)]],10),L=H([[0,(.42,.24,.20)],[2,(.44,.26,.15)]],(0,.3,1),(.3,1,0),12)),look=LK((-.3,-4,1.9),.9),face={'mad':[[0,.2],[.6,.9],[2,.6]],'panic':.4,'disgust':.3})
    r=np.random.default_rng(3); n=60; R.tick.append(PL.Spray(np.stack([r.uniform(-.55,.55,n),2.95+0*r.random(n),0*r.random(n)+2.75],1),np.zeros((n,3)),r.uniform(-.6,3,n),r.uniform(.010,.022,n),floor=0.).set); return Cam([[0,(-.50,-.6,2.0)],[3,(-.40,-.1,2.0)]],(.08,3.,1.86),38,'p',6.3)
def S19(R):
    upside(R,3); g=PL.glass(); br=bottle()
    pour=lambda t:S((t-.15)/.3)*(1-S((t-1.0)/.3)); gp=V((PL.TX-.14,PL.TY+.26,PL.TH+.004)); bp=lambda t:gp+V((.17,.02,.34))+V((.06*(1-pour(t)),0,.02))
    BM=lambda t:T(bp(t))@RO(-1.75*pour(t)-.12,4,'Y')
    for f in R.fr: key(br,BM(R.T(f)),f)
    bpy.data.objects.remove(g); a=nelson(R,fork=False,look=lambda t:(V((PL.TX-.1,PL.TY+.25,.95)).lerp(V((1.4,-.9,1.25)),S((t-.5)/.22)*(1-S((t-2.0)/.25))),.95),hands=lambda t,x:{'Right':dict(at=BM(t)@V((.02,.05,-.12)),dir=V((-.7,-.6,0)),palm=V((-.2,-1,0)),pole=V((.3,.7,-.6)),grip=60,w=1.),'Left':REST(t,x)['Left']},face={'smile':.3})
    s=Q.mat('WineS',(.30,.008,.03),.1,Coat_Weight=1.); o=Q.prim('cyl',V((0,0,0)),(1,1,1),s,bevel=0,seg=10,name='stream')
    for f in R.fr: t=R.T(f); A=BM(t)@V((0,0,.17)); B=gp+V((0,0,.16)); d=B-A; hide(o,.32<t<1.08,f); key(o,T((A+B)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((.009,.009,d.length,1)),f)
    return Cam([[0,(1.95,-.75,1.36)],[2.6,(2.12,-.55,1.34)]],(4.26,1.36,1.10),40,'n',5.6)
def bottle():
    g=Q.mat('BotG',(.02,.06,.025),.06,Coat_Weight=1.); l=Q.mat('BotL',(.88,.84,.72),.7); o=base.joined([base.lathe([(0,-.17),(.040,-.17),(.042,-.16),(.042,.02),(.034,.06),(.015,.095),(.014,.17),(.017,.17),(0,.171)],g,26,'bot'),base.lathe([(.0425,-.12),(.0425,-.02)],l,26,'lab',cap=False)],'bottle'); return o
SG=V((-1.55,-.55,0))
def S20(R):
    upside(R); hits=(.35,.85); s=PL.sign(); dz=lambda t:.42*(1-S((t-hits[0])/.05)*.5-S((t-hits[1])/.05)*.5); nod=lambda t:sum(math.exp(-(t-h)*9)*sin((t-h)*45)*.05 for h in hits if t>h)
    for f in R.fr: t=R.T(f); key(s,T(SG+V((0,0,dz(t))))@RZ(-4)@RO(nod(t),4,'X')@RO(-.03,4,'Y'),f)
    sw=lambda t:max(0,*[1-abs(t-h)/.10 if t<h else 1-(t-h)/.32 for h in hits]) ; top=lambda t:SG+V((.0,-.02,1.80+dz(t))); dn=lambda t:S(sw(t)); hm=hammer()
    hh=lambda t:(top(t)+V((.30,-.22,.05))).lerp(top(t)+V((.42,-.30,.52)),1-dn(t)) if t<1.12 else (top(t)+V((.42,-.30,.52))).lerp(top(t)+V((.55,-.55,-.55)),S((t-1.12)/.35))
    a=pancake(R,at=(SG.x+.82,SG.y-.12),yaw=lambda t:-62+66*S((t-1.1)/.25),swing=.10,lean=lean([[0,4],[1.1,8],[1.4,-6],[2.3,-10]]),hands=lambda t,x:{'Right':dict(at=hh(t),dir=(V((-.7,.3,.3)) if t<1.15 else V((-.5,-.6,.2))),palm=V((-.2,.6,-.6)) if t<1.15 else V((.6,-.5,-.3)),pole=V((.3,-.5,-.8)),grip=66,w=1.),'Left':dict(at=loc(x,t)@V((.36,-.14,.95)).lerp(V((.62,-.30,1.72)),S((t-1.3)/.3)),dir=V((.2,-.2,1)),palm=V((0,-1,0)),pole=V((.7,0,-.7)),grip=10,w=1.)},look=lambda t:(top(t).lerp(V((-1.5,-6,1.6)),S((t-1.1)/.2)),.95),face={'mad':[[0,.7],[1.2,.9],[3,.7]],'panic':[[0,0],[1.3,0],[1.6,.5]]})
    for f in R.fr: t=R.T(f); g=a.grip('Right',t); d=V((-.75,.25,-.35)).lerp(V((-.35,.15,.95)),1-dn(t)) if t<1.12 else V((-.35,.15,.95)); key(hm,T(g.translation)@d.to_track_quat('Z','X').to_matrix().to_4x4(),f)
    return Cam([[0,(-1.35,-4.25,1.40)],[3.2,(-1.30,-3.75,1.42)]],(-1.12,-.5,1.36),33,'p',8.,shake=[[0,0],[.34,0],[.36,.012],[.5,0],[.84,0],[.86,.012],[1.,0]])
def hammer():
    w=Q.mat('HmW',(.55,.36,.17),.5); s=Q.mat('HmS',(.35,.36,.39),.3,1.); return base.joined([base.tube([(0,0,-.12),(0,0,.30)],.015,w,10),base.tube([(-.07,0,.30),(.08,0,.30)],[.026,.026],s,12)],'hammer')
def signs(R):
    s=PL.sign(); s.matrix_world=T(SG)@RZ(-4); return s
def S21(R):
    upside(R); signs(R); cut=2.05; G0=(SG.x-.78,SG.y-.35)
    pull=lambda t:S((t-1.55)/.35); arm=lambda x,t:x.point('LeftArm',V((0,0,0))+x.head['LeftArm'].lerp(x.head['LeftForeArm'],.85),t)
    def hd(t,x):
        W=loc(x,t); L=dict(at=W@V((.40,-.32,1.30)),dir=V((.2,-.3,1)),palm=V((-.5,-.6,0)),pole=V((.5,.2,-.9)),grip=20,w=S((t-1.0)/.4)); q=W@V((.30,-.22,1.36)); e=V((-.05,-.04,.0))*S((t-1.7)/.3); r=W@V((-.30,-.02,.92)); p=r.lerp(W@V((.16,-.32,1.36)),pull(t)); out=S((t-cut)/.16); p=p.lerp(W@V((-.10,-.62,1.42)),out); return {'Left':L,'Right':dict(at=p,dir=V((0,0,-1)).lerp(W.to_3x3()@V((1,-.1,.1)),pull(t)),palm=V((1,0,0)).lerp(W.to_3x3()@V((0,1,0)),pull(t)),pole=V((-.6,-.3,-.7)),grip=26+36*pull(t),w=1.)}
    a=gold(R,lose='armL',cut=cut,at=G0,yaw=lambda t:44-22*S((t-.85)/.25),lean=lambda t:(2,10*S((t-1.7)/.3)-22*S((t-cut)/.12)),look=lambda t:(V((SG.x,SG.y,1.35)).lerp(V((-1.7,-5,1.62)),S((t-.8)/.18)),.95),hands=hd); g0=a.grip('Right',cut).inverted()@T(a.cutat)
    for f in R.fr: t=R.T(f); hide(a.piece,t>=cut,f); key(a.piece,a.grip('Right',max(t,cut))@g0,f)
    return Cam([[0,(-1.55,-3.5,1.56)],[3,(-1.65,-3.1,1.54)]],(-1.88,-.6,1.46),38,'g',6.3)
AW=None
def stem(R,a,arm_=None,leg_=None,W=lambda t:1.):
    """the arm (hand up) and the leg (shoe up) in his two arms, like a big bunch of flowers"""
    f_=lambda x,y,z,rz,ry:(lambda t:a.world(t)@T(a.solve(t)[1]['Spine1']-a.head['Spine1'])@T(V((x,y,z+a.ground)))@RO(ry,4,'Y')@RO(pi+rz*0,4,'X')@RZ(rz)); A=f_(.17,-.41,.82,0,.20); L=f_(-.19,-.44,.70,180,-.24)
    for o,M in((arm_,A),(leg_,L)):
        if o:
            for f in R.fr: key(o,M(R.T(f)),f)
    return A,L
HUG=hands(R=H([.02,.52,-.36],(-.95,.1,.25),(.1,-1,0),18,pole=(.8,-.1,-.7)),L=H([.02,.49,-.26],(-.95,.1,.15),(.1,-1,0),18,pole=(.8,-.1,-.7)))
def S22(R):
    h,b,c=upside(R); signs(R); PX=(SG.x+.95,SG.y-.25); give=.85; al=part('armL'); lg=part('legL'); 
    a=pancake(R,at=PX,yaw=lambda t:-58+18*S((t-2.0)/.5)-0*t,hands=HUG,swing=.05,look=lambda t:(V((-2.2,-1.2,1.6)).lerp(V((-3.6,-3.,1.5)),S((t-2.4)/.4)),.95),face={'shock':[[0,.5],[1.2,.6],[2,.2]],'smile':[[0,0],[1.6,0],[2.2,.7]]}); A,L=stem(R,a,al)
    d0=V((-2.62,-.80,0)); door_=V((.0,2.6,0)); hopt=lambda t:max(0,t-1.62)
    def pos(t): u=min(1,hopt(t)/2.4); p=d0.lerp(V((.05,3.05,SILL)),u); x=V((-2.62,-.8,0)); q=(1-u)**2*d0+2*u*(1-u)*V((-2.3,1.9,0))+u*u*V((.03,3.1,0)); q.z=SILL*S((u-.86)/.14); return q
    def yw(t): p,q=pos(max(1.56,t)),pos(max(1.56,t)+.05); d=q-p; w=math.degrees(math.atan2(d.x,-d.y)); k=S((t-1.5)/.25); y0=62; w=w if w>-60 else w+360; return y0+(w-y0)*k
    offer=lambda x,t:loc(x,t)@V((-.18,-.62,1.12)); g=gold(R,lost=('armL','legL'),mo=HOP,at=pos,yaw=yw,look=lambda t:(V((-.6,-.8,1.6)).lerp(V((.05,3.2,2.0)),S((t-1.5)/.3)),.9),hands=lambda t,x:{'Right':dict(at=(loc(x,t)@V((-.42,-.12,1.05))).lerp(offer(x,t),S(t/.3)*(1-S((t-1.15)/.35))),dir=x.world(t).to_3x3()@V((.1,-1,.1)),palm=V((0,0,1)),pole=V((-.6,.2,-.7)),grip=40,w=1. if t<1.5 else 1-S((t-1.5)/.3))})
    for f in R.fr:
        t=R.T(f); M0=T(offer(g,t)+V((.06,0,.05)))@RO(-.5,4,'Y')@RO(pi/2,4,'X')@T((0,0,.35)); M1=L(t); u=S((t-give+.18)/.36); p=M0.translation.lerp(M1.translation,u); q=M0.to_quaternion().slerp(M1.to_quaternion(),u); key(lg,T(p)@q.to_matrix().to_4x4(),f)
    nelson(R,look=LK((-.6,-.7,1.4)),hands=both(REST,fork_at((4.12,1.72,1.18),(-.12,0,1))),face={'smile':.3})
    return Cam([[0,(-4.6,-3.9,1.65)],[4.2,(-4.9,-3.7,1.8)]],[[0,(-1.65,-.7,1.28)],[1.6,(-1.6,-.6,1.32)],[4.2,(-1.15,.8,1.45)]],27,(-1.2,-.4,1.4),11.)
def S23(R):
    upside(R,4); tie=.95; a=nelson(R,bib=lambda t:t>.0,fork=False,look=lambda t:(V((-.6,-.7,1.4)),.95),hands=lambda t,x:both(REST,lambda t,x:fork_at(lambda t:V((4.12,1.70,1.06)).lerp(V((3.98,1.72,1.36)),S((t-1.35)/.25)),lambda t:V((-.4,0,.9)))(t,x) if t>1.1 else {})(t,x) if t>1.35 else {n:dict(at=x.world(t)@(x.head['Neck']+V((s*(.16+.05*abs(sin(t*9))),.05,.02))).lerp(V((s*.26,-.42,1.02+x.ground)),S((t-1.0)/.3)),dir=V((.3,-s*.8,.5)),palm=V((-1,0,0)),pole=V((.1,s*.9,-.5)),grip=50,w=1.) for n,s in(('Left',1),('Right',-1))},face={'smile':[[0,.2],[1.2,.2],[1.5,.6]]})
    k=D.fork(); 
    for f in R.fr: t=R.T(f); key(k,(a.grip('Right',t)@Matrix.Scale(FS,4)) if t>1.35 else T((PL.TX+.16,PL.TY+.22,PL.TH+.03))@RO(-pi/2,4,'Y')@Matrix.Scale(FS,4),f)
    return Cam([[0,(1.95,-.75,1.36)],[2.2,(2.12,-.55,1.34)]],(4.26,1.36,1.10),40,'n',5.)
PF=(2.36,-.10)
def S24(R):
    upside(R,4); a=pancake(R,at=PF,yaw=-6,hands=HUG,swing=.03,lean=lean([[0,0],[.7,4],[1.1,-7],[2.4,-5]]),look=lambda t:(V((2.1,-4,1.9)).lerp(V((2.0,-4,2.6)),S((t-.7)/.4)),.8),face={'smile':[[0,.2],[.6,.4],[1.2,.9]],'sad':[[0,.3],[1.2,.35]],'blink':[[0,0],[1.6,0],[1.9,.9],[2.5,.9]]}); stem(R,a,part('armL'),part('legL'))
    k=D.fork(); up_=lambda t:S((t-1.05)/1.3)
    for f in R.fr: t=R.T(f); key(k,T(V((2.93,.18,.78+.86*up_(t))))@RO(-.12+.03*sin(t*3),4,'Y')@Matrix.Scale(FS*1.05,4),f)
    return Cam([[0,(2.25,-2.2,1.66)],[3,(2.30,-2.0,1.66)]],(2.52,0,1.56),36,'p',7.)
def S25(R):
    up5=lambda t:.55*max(0,t-2.25)**2; upside(R,4,HM=lambda t:T(V((0,0,up5(t)+(.012*sin(t*60) if 2.0<t<2.5 else 0))))@PL.FLIPPED); tap=.22; tip=lambda t:V((PF[0]+.30+.40*(1-S(t/tap))+.07*abs(sin((t-tap)*8))*(t<.8),PF[1]-.06,1.36)); a=pancake(R,at=PF,yaw=lambda t:-4+24*S((t-.35)/.2)-74*S((t-2.75)/.35),hands=HUG,swing=.05,lean=lean([[0,0],[.5,8],[1.5,4],[2.4,0]]),look=lambda t:(V((2.1,-4,1.8)).lerp(V((3.3,-1.6,1.60)),S((t-.3)/.15)).lerp(V((2.3,-2.2,.7)),S((t-2.1)/.2)).lerp(V((.3,-1.9,1.75)).lerp(V((.3,-1.5,2.7)),S((t-3.1)/.6)),S((t-2.7)/.22)),.95),face={'mad':[[0,.0],[.5,.8],[1.9,.6],[2.3,0]],'shock':[[0,.4],[.6,.3],[2.2,.2],[2.5,.8],[4,.9]],'sad':[[0,0],[2.4,0],[3.1,.8]]}); stem(R,a,part('armL'),part('legL'))
    nelson(R,seat=False,bib=True,at=(3.60,-.40),yaw=-106,lean=lean(8),hands=both(hands(L=H([.18,.30,-.18],(-.2,1,0),(0,0,-1),20)),fork_at(tip,(-1,0,-.04),n=(0,1,.35))),look=LK((2.45,0,1.5)),face={'smile':.3})
    return Cam([[0,(2.30,-2.4,1.64)],[2.4,(2.32,-2.25,1.64)],[4,(2.30,-2.0,1.64)]],[[0,(2.64,0,1.52)],[2.6,(2.62,0,1.52)],[4,(2.50,0,1.54)]],36,'p',6.3)
def S26(R):
    Z=lambda t:1.6+.75*t+.35*t*t; HM=lambda t:T(V((0,0,Z(t))))@T(HOME+V((0,0,1.4)))@RO(.06*sin(t*1.3),4,'Y')@T(-HOME-V((0,0,1.4)))@PL.FLIPPED; h,b,c=upside(R,4,HM=HM,brd=True,rate=('0%','9%')); signs(R); spin(R,c,[[0,140],[.18,186],[.32,177],[.45,180]]); a=gold(R,lost=('armL','legL'),mo=ONELEG,world=lambda t,W,x:HM(t)@PL.FLIPPED.inverted()@T((.0,2.98,SILL-x.ground))@RZ(-6),look=LK((-.8,-6,1.8),.9),hands=lambda t,x:{'Right':dict(at=loc(x,t)@V((-.42+.10*sin(t*9),-.22,1.92)),dir=x.world(t).to_3x3()@V((.35*sin(t*9),-.1,1)),palm=x.world(t).to_3x3()@V((0,-1,0)),pole=V((-.8,-.2,-.5)),grip=8,w=1.)})
    r=np.random.default_rng(3); n=90; ts=r.uniform(-1,2.8,n); p=[tuple(HM(t)@V((r.uniform(-2.2,2.2),r.uniform(-2,2),3.6))) for t in ts]; R.tick.append(PL.Spray(p,np.zeros((n,3)),ts,r.uniform(.012,.03,n),floor=-.4).set); w=[o for o in bpy.data.objects if o.name=='pond'][0]
    return Cam([[0,(-1.3,-6.2,1.35)],[3,(-1.2,-6.0,1.35)]],[[0,(-.7,3.6,2.4)],[3,(-.3,3.8,5.6)]],25,(0,3,3),11.,fill=.15)
def S27(R):
    h,b,c=PL.out(R,state='hole',level=4,rate=('9%','0%'),brd=False); h.matrix_world=T(HOME+V((-3.,16,17)))@RO(pi,4,'Y'); w=PL.Water(lambda t:.010,z=-.22); R.tick.append(w.set); P1=(2.40,1.10); up_=4.95; ar=part('armL'); ar2=part('armL',THUMB)
    a=pancake(R,at=P1,yaw=lambda t:20+14*S((t-2.6)/.4),hands=HUG,swing=.03,lean=lean([[0,2],[.8,8],[1.3,0]]),look=lambda t:(V((2.2,-.6,1.55)).lerp(V((2.5,-5,1.5)),S((t-1.0)/.2)).lerp(V((4.5,-.1,1.40)),S((t-2.55)/.25)),.95),face={'smile':[[0,.5],[.9,.5],[1.1,0]],'sad':[[0,0],[1.,0],[1.4,1.]],'shock':[[0,0],[1.,0],[1.2,.5],[3,.6],[6,.6]]}); stem(R,a,None,part('legL')); A,_=stem(R,a)
    for f in R.fr: t=R.T(f); on=t>=up_; q=1+.18*math.exp(-max(0,t-up_)*7)*cos(max(0,t-up_)*28)*(t>=up_); hide(ar,not on,f); hide(ar2,on,f); key(ar,A(t),f); key(ar2,A(t)@Matrix.Scale(q,4),f)
    tip=lambda t:V((4.10,1.0,1.10)).lerp(V((3.55,.98,1.32)),S((t-2.5)/.3)); nelson(R,bib=True,hands=both(REST,fork_at(tip,lambda t:V((-.12,0,1)).lerp(V((-.75,-.1,.55)),S((t-2.5)/.3)))),look=lambda t:(V((2.5,1.0,1.55)).lerp(V((2.45,.85,1.2)),S((t-2.6)/.2)*(1-S((t-4.4)/.2))),.95),face={'smile':[[0,.25],[2.6,.3],[3.4,.9]],'shock':[[0,0],[2.5,0],[2.8,.3],[3.4,0]]})
    return Cam([[0,(2.95,-2.3,1.50)],[4.8,(3.0,-2.0,1.50)]],(3.30,1.2,1.30),32,(3.0,1.0,1.4),8.)
def S28(R):
    h,b,c=PL.out(R,state='hole',level=4,rate=('9%','0%'),brd=False); h.matrix_world=T(HOME+V((-3.,16,17)))@RO(pi,4,'Y'); w=PL.Water(lambda t:.010,z=-.22); R.tick.append(w.set); up_=.55; ar=part('armL'); ar2=part('armL',THUMB)
    a=pancake(R,at=(2.40,1.10),yaw=26,hands=HUG,swing=.02,lean=lean(0,0),look=lambda t:(V((2.9,-1.2,1.5)).lerp(V((2.72,.62,1.30)),S((t-up_-.22)/.15)),.8),face={'sad':.9,'shock':[[0,.4],[.7,.4],[.9,.8]],'eyes_left':[[0,0],[.7,0],[.85,.7]]}); stem(R,a,None,part('legL')); A,_=stem(R,a)
    for f in R.fr: t=R.T(f); on=t>=up_; q=1.+.12*S((t-up_)/.1)+.16*math.exp(-max(0,t-up_)*7)*cos(max(0,t-up_)*28)*on; hide(ar,not on,f); hide(ar2,on,f); key(ar,A(t),f); key(ar2,T((0,-.06*S((t-up_+.04)/.16),.17*S((t-up_+.04)/.16)))@A(t)@T((0,0,-.26))@RO(-1.02*S((t-up_+.04)/.16)-.10*math.exp(-max(0,t-up_-.1)*6)*sin(max(0,t-up_-.1)*24),4,'Y')@T((0,0,.26))@RZ(-125*S((t-up_+.04)/.16))@Matrix.Scale(q,4),f)
    nelson(R,bib=True,look=LK((2.45,.85,1.4)),face={'smile':.8})
    return Cam([[0,(3.0,-.75,1.50)],[2.2,(3.0,-.65,1.50)]],(2.78,1.0,1.42),35,(2.6,.7,1.35),9.)
