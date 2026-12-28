"""film.py MODE [--shot S01,S02] [--at t1,t2] [--frames A-B] : renders "Rugnarok". MODE: board | draft | final"""
import bpy, sys, os, math, time, argparse, random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from mathutils import Vector, Matrix, Quaternion
import base, bike as BK, rider as RD, folk as FK, lips, cast as CA, street as ST, animals as AN, people as PE, town as TW, levi as LV, fx as FX, fxchef as FC, props as PR, actor as AC
from motion import curve, smooth
from shots import SHOTS
V=Vector; FPS=24; QUALITY={'board':((960,540),20),'draft':((768,432),8),'final':((1920,1080),48)}
osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def make_chef():
    asian=os.path.join(HERE,'mpfb/targets/expression/units/asian'); PE.EX=EX={k:{a:b for a,b in v.items() if os.path.exists(f'{asian}/{a}.target.gz')} for k,v in {**CA.EXPR,'talk':{'mouth-open':.45,'mouth-part-later':.2}}.items()}; f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; f(s,cfg)
    PE.Person.__init__=init
    try: return PE.chef()
    finally: PE.Person.__init__=f
def face(h,fr,vo,who,keys={},blinks=(),chew=None,gain=1.):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*gain*loud*(1-cl))
        if chew and mx<.15: c=curve(chew,t); val['aa']=max(val['aa'],c*(.10+.13*math.sin(t*15))); val['mm']=max(val['mm'],c*(.3-.3*math.sin(t*15)))
        val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): val[k]=val.get(k,0)+curve(c,t)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def put(o,f,M,s=None): l,q,k=M.decompose(); o.location=l; o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.scale=(s,)*3 if s else k; [o.keyframe_insert(p,frame=f) for p in('location','rotation_quaternion','scale')]
def show(o,f,on): 
    for x in [o,*o.children_recursive]: x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def stand(M,p,lean=0.,spread=.10,**k):
    h=p.rig.data.bones['Hips'].head_local; b=p.rig.data.bones['LeftToeBase'].head_local; d=dict(M=M,hips=(0,h.y,h.z-p.ground-.012),spine=lean,feet={S:((sx*spread,b.y,0),0,9) for S,sx in(('Left',1),('Right',-1))},knee=.12); d.update(k); return d
def at(x,y,yaw=0,z=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')   # yaw 0 looks at -Y (away from the monster), 180 at it
def legs_pose(M,ang,**k):
    y,z=BK.SAD[0]; f={}
    for S in('Left','Right'): sd=1 if S=='Left' else -1; a=ang+(math.pi if sd>0 else 0); f[S]=(BK.pedal(1,sd,ang)+V((-sd*.015,-.01,.012)),46+10*math.sin(a+.6),3)
    d=dict(M=M,hips=(0,y+.10,z+.045),pelvis=(0,0,2.2*math.sin(ang)),feet=f,knee=.34,pole=(0,-1,.5)); d.update(k); return d
class Scene:
    def __init__(s,shot,mode,frames):
        s.sh,s.mode=shot,mode; s.sc=base.fresh(); s.res,s.spp=QUALITY[mode]; s.N=round(shot['s']*FPS); s.fr=list(range(0,s.N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); TW.sky(s.res,s.spp); s.vo=shot.get('vo',[]); s.cam=base.link(bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'))); s.sc.camera=s.cam; s.look=None; s.fog={}
    T=property(lambda s:[(f-1)/FPS for f in s.fr])
    def camera(s,P,look,lens=35,fstop=8,focus=None,shake=None,wob=1.,roll=0):
        c=s.cam.data; c.clip_start=.03; c.clip_end=3000; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_fstop=fstop
        def ev(v,t): 
            if callable(v): return V(v(t))
            if isinstance(v,list): return V(curve([[a,list(b)] for a,b in v],t))
            return V(v)
        for f in s.fr:
            t=(f-1)/FPS; p,l=ev(P,t),ev(look,t); w=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*wob
            if shake: w+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(shake,t)
            p=p+w; s.cam.location=p; d=l+w*.4*(l-p).length*.15-p; s.cam.rotation_mode='QUATERNION'; q=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(curve(roll,t) if isinstance(roll,list) else roll)); 
            if s.look and s.look.dot(q)<0: q.negate()
            s.look=q.copy(); s.cam.rotation_quaternion=q; c.lens=curve(lens,t) if isinstance(lens,list) else lens; c.dof.focus_distance=(ev(focus,t)-p).length if focus else d.length
            for i,x in((s.cam,'location'),(s.cam,'rotation_quaternion'),(c,'lens'),(c.dof,'focus_distance')): i.keyframe_insert(x,frame=f)
    def fill(s,at,look,e=40,size=1.6,col=(1,.93,.85)):
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=e; l.color=col; o=base.link(bpy.data.objects.new('Fill',l)); o.visible_camera=False; o.location=at; o.rotation_euler=(V(look)-V(at)).to_track_quat('-Z','Y').to_euler(); return o
    def actor(s,h,who,pose,keys={},blinks=(),chew=None,gain=1.):
        r=RD.Rider(h,pose); r.bake(s.fr); face(h,s.fr,s.vo,who,keys,blinks,chew,gain); return r
    def pig(s,pose,light=False,**k): h=FK.pig(light=light); return s.actor(h,'p',lambda t:pose(t,h),gain=1.35,**k)
    def chef(s,pose,**k): h=make_chef(); return s.actor(h,'s',lambda t:pose(t,h),gain=1.15,**k)
    def bike(s,bf,legs=True,stand=False):
        """bf(t) -> frame, metres rolled, crank angle"""
        b=BK.Tandem()
        for f in s.fr: M,d,a=bf((f-1)/FPS); b.key(f,M,d,a,stand)
        if legs: RD.Rider(FK.pig_legs(),lambda t:legs_pose(bf(t)[0],bf(t)[2])).bake(s.fr)
        return b
    def levi(s,E,pose,tips=None,tail=None,loose=None,ph=0.,arms=8,body=True,**k):
        """E(t) -> frame; pose(t,H) -> extra pose fields, where H(point, dir, palm, pole, grip) makes a hand target from world values"""
        l=s.l=LV.Levi(arms=arms,body=body); h=l.h
        def full(t):
            M=E(t); I=M.inverted(); R=M.to_3x3().normalized().inverted(); H=lambda p,d,n,pole=(0,0,-1),grip=40,w=1:dict(at=I@V(p),dir=R@V(d),palm=R@V(n),pole=R@V(pole),grip=grip,w=w); d=dict(M=Matrix(),hips=(0,l.hips.y,l.hips.z),spine=6,feet={}); q=pose(t,H); 
            if 'look' in q: q['look']=(I@V(q['look'][0]),q['look'][1])
            d.update(q); return d
        r=s.actor(h,'c',full,**k); 
        for f in s.fr: put(l.E,f,E((f-1)/FPS))
        fwd=lambda M:M.to_3x3().normalized()@V((0,-1,0)); path=tail or (lambda M,t:l.tail(M,t,ph))
        if body: co=lambda f:(lambda t:l.body.at(path(E(t),t),fwd(E(t)),t,loose))((f-1)/FPS); s.bodyob=l.body.make(co(s.fr[0])); ST.baked(s.bodyob,s.fr,co)
        if arms:
            ps=lambda t:[(tips(t,i,E(t),l) if tips else None) or l.wave(E(t),t,i,arms) for i in range(arms)]; ca=lambda f:l.arms.at(ps((f-1)/FPS)); s.armob=l.arms.make(ca(s.fr[0])); ST.baked(s.armob,s.fr,ca)
        l.pt=lambda b,off,t:E(t)@r.point(b,r.head[b]+V(off),t); l.grip=lambda S,t:E(t)@r.grip(S,t); l.r=r; return l
    def finish(s,exposure=.25,**fog):
        exposure+=.35
        TW.fogged(**fog); sc=s.sc
        for ob in bpy.data.objects:
            for m in ob.modifiers:
                if m.type=='SUBSURF' and s.mode!='final': m.render_levels=min(m.render_levels,1)
        r=sc.render; cy=sc.cycles; r.fps=FPS
        if s.mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2
        cy.transparent_max_bounces=24; r.use_motion_blur=s.mode!='board'; r.motion_blur_shutter=.45; r.image_settings.compression=15; sc.view_settings.exposure=exposure
# ------------------------------------------------------------------ stock poses
def ride(y0,v,x=0.,gear=.5,yaw=180,weave=None):
    """towards the monster (yaw 180) along the avenue"""
    def f(t):
        s=v*t; q=weave(t) if weave else 0.; dq=(weave(t+.02)-weave(t-.02))/.04 if weave else 0.; sg=1 if yaw==180 else -1; return at(x+q,y0+sg*s,yaw-sg*math.degrees(math.atan2(dq,v)))@Matrix.Rotation(math.radians((-dq*7 if sg>0 else dq*7)+.8*math.sin(s/gear)),4,'Y'),s,s/gear
    return f
def pig_ride(bf,lean=17,**k): return lambda t,h:RD.seat_pose(bf(t)[0],0,bf(t)[2],h,lean=lean,bounce=.008*math.sin(2*bf(t)[2]),**{a:(b(t) if callable(b) else b) for a,b in k.items()})
def on_saddle(M,h,turn=0,**k):
    """standing on the rear saddle"""
    y,z=BK.SAD[1]; R=M@Matrix.Translation((0,y,z+.012))@Matrix.Rotation(math.radians(turn),4,'Z'); d=stand(R,h,spread=.055); hp=V(d['hips']); d['hips']=(0,hp.y,hp.z-.11); f={}
    for S,sx in(('Left',1),('Right',-1)): b=h.rig.data.bones['LeftToeBase'].head_local.y; f[S]=((sx*.05,b+.02+sx*.03,0),0,8)
    d['feet']=f; d['knee']=.25; d.update(k); return d
def folded(M,h,z=1.24):
    """arms crossed over the chest"""
    R=M.to_3x3(); P=lambda x,y,zz:M@V((x,y,zz)); return {'Left':dict(at=P(-.09,-.27,z),dir=R@V((-1,.15,.1)),palm=R@V((0,1,0)),grip=18,pole=R@V((1,-.2,-.7))),'Right':dict(at=P(.09,-.24,z-.05),dir=R@V((1,.15,.15)),palm=R@V((0,1,0)),grip=18,pole=R@V((-1,-.2,-.7)))}
def held(H,S,p,**k): return {S:H(p,**k)}
LW=V((0,52,20))
def spread(H,W,t,dy=-9,dz=17,x=13):
    q=1.0*osc(t,.35); return {'Left':H(W+V((x,dy,dz+q)),(.35,-.45,1),(-.3,-1,-.1),(1,.3,-1),28),'Right':H(W+V((-x,dy,dz-q)),(-.35,-.45,1),(.3,-1,-.1),(-1,.3,-1),28)}
def slam(root,tip,t,t0,L=1.):
    """a tentacle that comes down on tip at t0 and lies there"""
    u=smooth((t-t0+.55)/.55)**1.6; r=V(root); p=V(tip); up=p+V((0,6,26)); e=up.lerp(p,u); m=r.lerp(e,.5)+V((0,0,11*(1-u)+7+1.0*math.exp(-max(0,t-t0)*5)*math.sin(max(0,t-t0)*25))); d=(r-p); d.z=0; d.normalize(); return [r,r.lerp(m,.55)+V((0,0,2)),m,e.lerp(m,.38)+V((0,0,-1.5*u)),e+d*4*u+V((0,0,.9*u)),e+V((0,0,.8*u))]
# ------------------------------------------------------------------ the shots
def S01(s):
    TW.Town(); b=LV.Shingles(L=150,R=5.2,step=3.6,plen=6.2)
    def path(t): return LV.spline([(-120+0,78,-5),(-70,76,20),(-38,72,42),(-14,68,33+2*osc(t,.2)),(3,66,22+2.2*osc(t,.25)),(20,68,36),(44,72,52),(80,76,30),(130,80,-5)],20)
    def co(f):
        t=(f-1)/FPS; P=path(t); s0=b.s0.copy(); b.s0=s0+ -26+11*t; X=b.at(P,(0,-1,.2),t); b.s0=s0; return X
    b.rad=lambda S:np.full_like(np.asarray(S,float),5.2); o=b.make(co(s.fr[0])); ST.baked(o,s.fr,co)
    FX.chunks(FX.shower((-11,63,40),1.0,16,1,6,(.4,1.6),4,2)+FX.shower((12,64,38),1.9,16,2,6,(.4,1.6),4,2),s.fr); 
    for i,(x,t0) in enumerate(((-10,1.2),(11,2.1),(-6,3.2),(6,3.6))): FX.dust((x,62,.5),t0+.9,s.fr,7,7,4,1.,i)
    TW.rubble([(-7,40,3,40),(6,52,4,60)]); s.camera([[0,(-1.6,-11,1.5)],[4.6,(-1.2,-9.4,1.6)]],[[0,(.6,30,10.5)],[4.6,(.6,30,13.)]],24,11,(0,30,5),[[0,0],[1.,.004],[2.,.012],[4.6,.010]]); s.finish()
def S02(s):
    TW.Town(); up=lambda t:smooth(t/1.5); W=lambda t:V((0,50,2+14.5*up(t)+.5*osc(t,.4)))
    E=lambda t:s_frame(W(t),3*osc(t,.23),16-14*smooth((t-2.6)/.6)*(1-smooth((t-4.2)/.7)))
    def pose(t,H): k=smooth((t-.5)/1.2); a=spread(H,W(t),t,-9+3*(1-k),17*k+4*(1-k),13*k+6*(1-k)); return dict(hands=a,spine=8,head=(3*osc(t,.4),curve([[0,14],[1.4,6],[2.6,-6],[3.2,-14],[4.6,2]],t)+4*osc(t,3.)*(4.2<t),0))
    s.levi(E,pose,keys=dict(frown=[[0,1.]]),gain=1.55); s.l.K
    FX.chunks(FX.shower((-9,48,16),.4,20,3,8,(.4,1.5),7,9)+FX.shower((9,48,16),.5,20,4,8,(.4,1.5),7,9),s.fr); FX.dust((0,48,0),.05,s.fr,9,14,4.5,1.6,1,1.2); TW.rubble([(-6,36,4,70),(6,30,3,40),(0,44,6,120)])
    s.camera([[0,(1.8,12,1.5)],[5.7,(1.2,17,1.5)]],[[0,(0,50,7)],[1.7,(0,50,21.5)],[5.7,(0,50,22.5)]],25,11,(0,50,20),[[0,.02],[1.5,.012],[2.4,.004],[2.8,.02],[4.4,.012],[5.2,.0]]); s.fill((0,22,16),(0,50,24),3000,8); s.finish(.5)
def s_frame(W,yaw=0,lean=0,roll=0,K=13.):
    hz=s_frame.h; return Matrix.Translation(W)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(lean),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Scale(K,4)@Matrix.Translation(-hz)
s_frame.h=V((-.0009,-.007,.9776))
def S03(s):
    TW.Town(lamps=False,cars=False); W=V((0,50,20)); E=lambda t:s_frame(W,-8,6+1.5*osc(t,.3)); b=TW.bus(); b.scale=(.36,)*3; b2=TW.bus(); k=.36; M0={}
    def pose(t,H):
        u=smooth((t-.15)/.6)*(1-smooth((t-1.15)/.5)); m=M0.get(round(t*2400),V((-.6,45.6,29.4))); far=V((-6.6,41.5,25.2)); p=far.lerp(m+V((-2.3,-2.1,-1.7)),u); return dict(hands={'Right':H(p-V((1.3,.1,.35)),(.75,-.55,.35),(.35,.75,.55),(-1,.3,-1),46),'Left':H(W+V((8,-7,9)),(-.2,-.7,.7),(-.6,-.6,.2),(1,.2,-1),35)},head=(8*u,-3+5*u+3*osc(t,2.6)*(t>1.2),0),spine=8)
    for _t in s.T: M0[round(_t*2400)]=V((-.2,45.3,28.9))
    l=s.levi(E,lambda t,H:pose(t,H),keys=dict(aa=[[.25,0],[.65,1.15],[.92,1.1],[1.02,.1]],smile=[[1.2,0],[1.8,.7]],shock=[[.2,0],[.6,.5],[1.,.1]],frown=[[0,.5],[1.4,.0]]),chew=[[1.02,0],[1.1,1.3],[3.4,1]],gain=1.2)
    mouth=(0,-.115,.045)
    for _k in range(3): M0.update({round(_t*2400):l.pt('Head',mouth,_t) for _t in s.T}); l.r._memo.clear()
    l.r.bake(s.fr)
    for f in s.fr:
        t=(f-1)/FPS; g=l.grip('Right',t).translation; m=l.pt('Head',mouth,t); d=(m-g).normalized(); q=(-d).to_track_quat('Y','Z').to_matrix().to_4x4(); c=t>=1.0; M=Matrix.Translation(g+d*.55)@q
        put(b,f,M@Matrix.Scale(k,4)); show(b,f,not c); put(b2,f,Matrix.Translation(g-d*.12)@q@Matrix.Diagonal((k,k*.62,k,1))); show(b2,f,c)
    m1=l.pt('Head',mouth,1.); R=random.Random(4); pm=ST.puff_mesh(1)
    for i in range(46):
        o=base.link(bpy.data.objects.new('crumb',base.mesh('c',[(x,y,z) for x in(-.1,.1) for y in(-.07,.07) for z in(-.05,.05)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],bpy.data.materials['BusY' if i%3 else 'BusG'],False).data)); v=V((R.gauss(-.5,1.6),R.gauss(-3,1.4),R.gauss(1.5,1.8))); r0=R.uniform(0,6); t0=1.+R.choice((0,0,.35,.7)); sc=R.uniform(.5,1.8)
        for f in s.fr: t=(f-1)/FPS-t0; show(o,f,t>0); t=max(0,t); o.location=m1+v*t+V((0,-.2,-4.9*t*t)); o.rotation_euler=(r0+7*t,r0+4*t,0); o.scale=(sc,)*3; [o.keyframe_insert(p,frame=f) for p in('location','rotation_euler','scale')]
    s.camera([[0,(-3.6,34.0,27.6)],[3.4,(-2.6,35.4,27.9)]],[[0,(-1.5,46,28.1)],[3.4,(-.6,46,28.5)]],38,16,(0,45.5,29),[[.95,0],[1.02,.03],[1.4,0]]); s.fill((-7,31,33),(0,46,29),2600,7); s.finish(.4)
def walk_pose(h,x,y0,v=1.25,yaw=180): return AC.Actor(h,'02_01',1.,(x,y0),yaw,.25,face=0.,curl=(18,18))
def S04(s):
    TW.Town(); W=V((0,60,20)); s.levi(lambda t:s_frame(W,8*osc(t,.2),4),lambda t,H:dict(hands=spread(H,W,t),head=(10*osc(t,.3),6,0)),keys=dict(frown=[[0,1]])); h=make_chef(); a=walk_pose(h,.25,.2); a.bake(s.fr); s.ca=a
    FX.chunks(FX.shower((-6,12,22),-.6,9,5,3,(.5,1.6),2,1)+FX.shower((5,18,26),.2,9,6,3,(.6,1.8),2,1)+[((3.2,5.5,17),(0,0,-3),1.5,-.1)],s.fr); FX.dust((3.2,5.5,.2),1.5,s.fr,2.6,9,2.4,1,2); FX.dust((-6,12,.2),1.2,s.fr,3,8,2.6,1,3); TW.rubble([(-5,8,2.4,40),(5,14,3,50),(-3,24,3,60)])
    s.camera([[0,(-.55,-3.4,.55)],[3.2,(-.45,-2.3,.60)]],[[0,(.3,14,5.2)],[3.2,(.3,14,5.8)]],24,8,(.25,2,1),[[0,0],[1.45,.0],[1.5,.03],[1.9,0]]); s.finish()
def S05(s):
    TW.Town(gap=None); M=at(0,0,180); kn=PR.knife()
    def pose(t,h): k=smooth((t-1.5)/.6); return stand(M,h,hands={'Right':dict(at=M@V((-.30,-.16-.10*k,.93+.27*k)),dir=M.to_3x3()@V((.1,-.5-.4*k,-1+1.3*k)),palm=M.to_3x3()@V((1,0,0)),grip=72,pole=M.to_3x3()@V((-.5,.6,-.6)))},look=(V((.3,30,20+3*k)),.55),head=(0,-2,0))
    r=s.chef(pose,keys=dict(frown=[[0,.55]]),blinks=[1.2,2.9])
    for f in s.fr: put(kn,f,r.grip('Right',(f-1)/FPS))
    FX.chunks(FX.shower((-4,-9,16),-.5,10,5,3,(.3,1.),2,1)+FX.shower((4,-14,20),.4,10,8,3,(.4,1.2),2,1),s.fr); FX.dust((-4,-9,.2),1.1,s.fr,2.4,8,2.6,1,2); TW.rubble([(-5,-8,2.4,40),(4,-12,3,60)])
    s.fill((1.2,2.4,2.2),(0,0,1.5),45); s.camera([[0,(.75,2.05,1.50)],[3.3,(.62,1.72,1.52)]],(.0,.0,1.50),45,4,lambda t:r.point('Head',r.head['Head']+V((0,-.08,.08)),t)); s.finish(.35)
def S06(s):
    TW.Town(); stop=lambda t:-(lambda u:0 if u<=0 else 2.6*u*u)(1.45-t); bf=lambda t:(at(-1.0,.35+stop(t),180+0*t)@Matrix.Rotation(math.radians(1.*osc(t,1.)),4,'Y'),stop(t),stop(t)/.5+2.3); s.bike(bf)
    hd=V((-1.0,.6,1.6)); ch=V((.75,1.0,1.62)); r=s.pig(lambda t,h:RD.seat_pose(bf(t)[0],0,bf(t)[2],h,lean=curve([[.5,18],[1.35,26],[1.8,10]],t),look=(ch,.95*smooth((t-1.2)/.4)),head=(0,3*osc(t,1.6),0)),keys=dict(smile=[[0,.4],[1.3,1.]],shock=[[.7,0],[1.1,.5],[1.6,.2]]),blinks=[2.2,3.6])
    M=at(.75,1.0,180); s.chef(lambda t,h:stand(M@Matrix.Rotation(math.radians(-38*smooth((t-1.6)/.7)),4,'Z'),h,hands=None,look=(hd,.95*smooth((t-1.0)/.5)),head=(0,curve([[3.2,0],[3.45,12],[3.8,0]],t),0)),keys=dict(frown=[[0,.35],[2.6,.0]],smirk=[[2.8,0],[3.3,.6]]),blinks=[1.1,3.0])
    FX.dust((-1.0,.9,.05),1.15,s.fr,.55,7,1.4,.5,3,1.,.5); TW.rubble([(-5,8,2.4,40),(4.5,6,2,40)]); s.fill((-1,5,3.4),(-.3,.8,1.4),130,2.4)
    s.camera([[0,(-.3,5.2,1.45)],[4,(-.3,4.7,1.45)]],(-.15,.6,1.12),36,5.6,(-.9,.3,1.5)); s.finish(.35)
def charge(s,y0,v,weave=None,x=0.): return ride(y0,v,x,weave=weave)
def S07(s):
    TW.Town(near=(-30,60)); bf=ride(-14,7.2,-.3); s.bike(bf); M=lambda t:bf(t)[0]; r=s.pig(pig_ride(bf,20,head=lambda t:(0,-6+3*osc(t,2.3),3*osc(t,1.1)),look=lambda t:(M(t)@V((.8,-6,2.2)),.35)),keys=dict(smile=[[0,.7]],shock=[[0,.25],[2.4,.6]]),blinks=[1.5,3.4]); kn=PR.knife()
    def cp(t,h): B=on_saddle(M(t),h,0,spine=10,head=(0,-2,2*osc(t,.8)),look=(M(t)@V((0,-20,8)),.4)); Q=B['M']; c=folded(Q,h,1.15+.0); B['hands']=c; return B
    c=s.chef(cp,keys=dict(frown=[[0,.6]]),blinks=[2.1]); FX.dust((0,-9,.1),.1,s.fr,1.2,6,2.5,.5,1,1.,.5); TW.rubble([(-5,-20,2.4,40),(5,-6,2,40),(-5.2,6,2,40)])
    FX.chunks(FX.shower((3,-13,18),-.6,8,5,3,(.3,1.),2,1)+FX.shower((-4,-2,20),1.,10,8,3,(.4,1.2),2,1),s.fr)
    s.camera(lambda t:V((1.75-.15*t,-14+7.2*t+4.1,1.0)),lambda t:V((-.32,-14+7.2*t-.3,1.42)),36,5.6,lambda t:M(t)@V((0,-.3,1.5)),[[0,.006],[4.2,.006]]); s.fill
    l=s.fill((0,0,3),(0,0,1),160,2.); 
    for f in s.fr: t=(f-1)/FPS; p=V((2.6,-14+7.2*t+5.5,3.2)); l.location=p; l.rotation_euler=(M(t)@V((0,0,1.4))-p).to_track_quat('-Z','Y').to_euler(); l.keyframe_insert('location',frame=f); l.keyframe_insert('rotation_euler',frame=f)
    s.finish(.35)
def S08(s):
    TW.Town(); wv=lambda t:1.7*math.sin(t*2.1-.6); bf=ride(3,6.8,0,weave=wv); s.bike(bf); M=lambda t:bf(t)[0]; s.pig(pig_ride(bf,20)); s.chef(lambda t,h:on_saddle(M(t),h,0,spine=12,hands={S:dict(at=M(t)@V((sx*.62,.5,1.95+.1*osc(t,1.2,sx))),dir=M(t).to_3x3()@V((sx,-.1,.1)),palm=M(t).to_3x3()@V((0,0,-1)),grip=10,pole=(0,.3,-1)) for S,sx in(('Left',1),('Right',-1))}))
    W=V((0,64,19)); hit={0:((-4.4,19,0),.95),1:((4.6,27,0),1.95),2:((-1.6,41,0),3.05)}
    def tips(t,i,E,l):
        if i in hit: p,t0=hit[i]; return slam(E@V((0,l.hips.y+.1,l.hips.z+.25)),p,t,t0)
    s.levi(lambda t:s_frame(W+V((2*osc(t,.25),0,osc(t,.4))),6*osc(t,.25),14),lambda t,H:dict(hands=spread(H,W,t),head=(0,10,0)),tips,keys=dict(frown=[[0,1]],aa=[[0,.5]]))
    for i,(p,t0) in hit.items(): FX.dust(p,t0,s.fr,2.6,9,2.2,.7,i); FX.chunks(FX.shower(V(p)+V((0,0,.6)),t0,22,i+4,3,(.15,.8),8,9),s.fr); FC.ring(dict(at=V(p)+V((0,0,.25)),t=t0,size=6.5,life=.5,col=(1,.75,.45),power=2.),s.fr,lambda f:(f-1)/FPS)
    TW.rubble([(-5,8,2.4,40),(5.4,14,2,40)]); s.camera(lambda t:V((.4*math.sin(t),3+6.8*t-6.0,2.5)),lambda t:V((.5*wv(t),3+6.8*t+14,5.0)),24,8,lambda t:M(t)@V((0,0,1.2)),[[0,.003],[.93,.003],[.97,.07],[1.35,.004],[1.93,.004],[1.97,.06],[2.4,.004],[3.03,.004],[3.07,.05],[3.5,.004]]); s.finish(.45)
def S09(s):
    TW.Town(near=(-30,60)); bf=ride(4,6.8,-.3); s.bike(bf); M=lambda t:bf(t)[0]; s.pig(pig_ride(bf,20),light=False,keys=dict(smile=[[0,.5]])); 
    def cp(t,h):
        B=on_saddle(M(t),h,0,spine=8); Q=M(t); R=Q.to_3x3(); k=smooth((t-.45)/.22); w=smooth(t/.35); a=Q@V((-.42,.62,2.15+.12*w)); b=Q@V((-.50,-.42,2.05)); B['twist']=18-40*k; B['hands']={'Right':dict(at=a.lerp(b,k),dir=R@V((-.1,.6-1.6*k,.8-.5*k)),palm=R@V((.3,-.8,.6-1.4*k)),grip=30-26*k,pole=R@V((-.8,.4,-.2))),'Left':dict(at=Q@V((.30,.30,1.95)),dir=R@V((-.2,-.8,.5)),palm=R@V((-.8,.2,0)),grip=12,pole=R@V((1,.2,-.6)))}; B['look']=(Q@V((0,-20,12)),.6); return B
    r=s.chef(cp,keys=dict(frown=[[0,.8]],aa=[[.4,0],[.55,.6],[.9,0]])); o=PR.sushi('salmon'); tr=FX.glow('Trail',(1.,.75,.35),6.)
    p0=r.grip('Right',.62).translation; vel=V((.12,17,8.))
    for f in s.fr:
        t=(f-1)/FPS; G=r.grip('Right',t); k=t-.62; p=G.translation if k<0 else p0+vel*k; o.location=p; o.rotation_mode='XYZ'; o.rotation_euler=(9*max(0,k),12*max(0,k),0); e=1.9; o.scale=(e,e,e); [o.keyframe_insert(q,frame=f) for q in('location','rotation_euler','scale')]
    FX.path_tube('trail',lambda t:[p0+vel*max(0,(t-.62)-.12*(1-i/11)) + V((0,0,-.0002*i)) for i in range(12)],s.fr,lambda t:.011 if t>.66 else .0001,tr,14)
    s.camera(lambda t:V((1.55,4+6.8*t+2.35,1.75)),lambda t:V((-.35,4+6.8*t-.35,1.95)),30,4.,lambda t:M(t)@V((0,.55,2.4)),[[0,.004],[1.8,.004]]); l=s.fill((0,0,3),(0,0,1),120,2.)
    for f in s.fr: t=(f-1)/FPS; p=M(t)@V((-2.2,-2.6,3.4)); l.location=p; l.rotation_euler=(M(t)@V((0,.5,2.1))-p).to_track_quat('-Z','Y').to_euler(); l.keyframe_insert('location',frame=f); l.keyframe_insert('rotation_euler',frame=f)
    s.finish(.35)
def S10(s):
    TW.Town(lamps=False,cars=False); W=V((0,50,20)); E=lambda t:s_frame(W,4,8+1.*osc(t,.3)); hitT=.55
    l=s.levi(E,lambda t,H:dict(hands={'Left':H(W+V((6.5,-7,8.5)),(-.2,-.7,.7),(-.6,-.6,.2),(1,.2,-1),30),'Right':H(W+V((-6.5,-7,8.5)),(.2,-.7,.7),(.6,-.6,.2),(-1,.2,-1),30)},spine=8,head=(curve([[1.3,0],[1.7,0],[2.1,-7],[3.,6]],t),curve([[0,0],[.55,0],[.7,-9],[1.,2],[1.8,0],[2.2,-4]],t),curve([[1.9,0],[2.4,7],[4.4,5]],t))),keys=dict(aa=[[0,.95],[.5,1.0],[.62,.1],[.7,0]],mm=[[.6,0],[.7,.7],[1.2,.7],[1.35,0]],shock=[[.5,0],[.7,.7],[1.2,.3],[1.9,.9]],frown=[[0,.8],[.5,0],[3.6,0]],smirk=[[2.,0],[2.6,.5]]),blinks=[.95,1.15,3.9],gain=1.2); m=lambda t:l.pt('Head',(0,-.10,.045),t)
    o=PR.sushi('salmon'); p0=V((-3.4,31,24.5))
    for f in s.fr: t=(f-1)/FPS; u=t/hitT; show(o,f,u<1); o.location=p0.lerp(m(t),min(1,u))+V((0,0,2.2*math.sin(math.pi*min(1,max(0,u))))); o.rotation_mode='XYZ'; o.rotation_euler=(t*14,t*9,0); o.scale=(8.5,)*3; [o.keyframe_insert(q,frame=f) for q in('location','rotation_euler','scale')]
    top=lambda t:l.pt('Head',(0,-.055,.325),t); FX.dust(top(1.4),1.38,s.fr,.75,12,1.1,.5,4,1.,.95); d=AN.animal('duck'); bb=[d.matrix_world@V(c) for q in [d,*d.children_recursive] if q.type=='MESH' for c in q.bound_box]; k=3.1/max(max(b[i] for b in bb)-min(b[i] for b in bb) for i in range(3)); s0=d.scale.x
    for f in s.fr: t=(f-1)/FPS; g=smooth((t-1.42)/.15)*(1+.25*math.exp(-max(0,t-1.5)*6)*math.sin(max(0,t-1.5)*22)); hp=.16*max(0,osc(t,1.3))*(t>2.2); put(d,f,Matrix.Translation(top(t)+V((0,0,.0+hp)))@Matrix.Rotation(math.radians(20*osc(t,.45)),4,'Z')@Matrix.Scale(max(.001,g*k*s0),4)); show(d,f,t>1.42)
    s.camera([[0,(-1.1,33.6,27.8)],[4.6,(-.9,35.2,28.2)]],[[0,(0,46,28.6)],[1.35,(0,46,28.7)],[1.8,(0,46,29.2)],[4.6,(0,46,29.5)]],31,16,(0,45.5,29)); s.fill((-7,30,33),(0,46,29),2400,7); s.finish(.4)
RT=1.95
def S11(s):
    TW.Town(near=(-14,40),cars=1); W=lambda t:V((0,43+3.5*smooth((t-RT+.35)/.35),9)); y0,v=8.,5.2; hb=RT+(33-(y0+v*2.35))/27.; bf0=ride(y0,v)
    def bf(t):
        if t<hb: return bf0(t)
        u=t-hb; M,d,a=bf0(hb); return Matrix.Translation((.25*u,v*.55*u,6.2*u-3.6*u*u))@Matrix.Translation(M.translation)@Matrix.Translation((0,0,.9))@Matrix.Rotation(-1.9*u,4,'X')@Matrix.Rotation(.5*u,4,'Z')@Matrix.Translation((0,0,-.9))@M.to_3x3().to_4x4(),d+u*4,a+u*9
    s.bike(bf); s.pig(pig_ride(bf,20),keys=dict(smile=[[0,.6],[hb,0]],shock=[[hb-.2,0],[hb,1]],aa=[[hb,0],[hb+.1,1]]))
    def cp(t,h):
        B=on_saddle(bf(t)[0],h,0,spine=8); u=max(0,t-hb); Q=bf(t)[0]
        if u>0: q=B['M']; B['M']=Matrix.Translation((.7*u,-1.6*u,1.9*u))@q@Matrix.Rotation(.8*u,4,'X')
        R=B['M'].to_3x3(); B['hands']={S:dict(at=B['M']@V((sx*(.62),-.1,1.25+.35*smooth(u/.2)+.05*osc(t,3,sx))),dir=R@V((sx,-.1,.5)),palm=R@V((0,-.3,-1)),grip=8,pole=(0,.3,-1)) for S,sx in(('Left',1),('Right',-1))}; return B
    s.chef(cp,keys=dict(shock=[[hb,0],[hb+.1,1.]]))
    pull=lambda t:4.5*smooth((t-RT)/.4)
    hands=lambda t:V((0,34.2+pull(t),1.6+3.4*smooth((t-RT)/.3)+1.*smooth((RT-t)/.4)*smooth(t-.6)))
    s.levi(lambda t:s_frame(W(t),0,34-26*smooth((t-RT+.05)/.35)),lambda t,H:dict(hands={S:H(hands(t)+V((sx*1.9,.7,.35)),(-sx*.25,-1,-.35),(0,.3,-1),(sx,.4,.2),72) for S,sx in(('Left',1),('Right',-1))},spine=10,look=(V((0,12,1)),.8)),keys=dict(frown=[[0,.7]],smile=[[0,.8]]),gain=1.4,arms=6)
    # the road is a rug
    nx,ny=14,190; y=np.linspace(-26,34.2,ny+1); x=np.linspace(-2.6,2.6,nx+1); m=LV.rug_mats()
    def co(f):
        t=(f-1)/FPS; p=pull(t); Y=np.repeat(y[:,None],nx+1,1); X=np.repeat(x[None],ny+1,0); c=33-27*(t-RT); a=1.7*smooth((t-RT)/.18)*(1-.92*smooth((t-hb-.05)/.35)); z=.035+a*np.exp(-((Y-c)/2.1)**2)+.35*a*np.exp(-((Y-c-7)/2.4)**2)+.012*np.sin(Y*3+X*2); e=np.clip((Y-24)/10.2,0,1); h=hands(t); z=z+(h.z)*e**2.2; Y=Y+p*np.clip((Y+30)/20,0,1) if 0 else Y+p*smooth_np((Y-c+1)/4); return np.stack([X*(1-.25*e**2),Y,z],-1).reshape(-1,3)
    F=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)]; UV=[((i/ny*60.2/8.2),j/nx) for i in range(ny+1) for j in range(nx+1)]; o=LV.mesh_uv('roadrug',co(s.fr[0]),F,UV,[0]*len(F),m); ST.baked(o,s.fr,co)
    FX.dust((0,31,.2),RT+.05,s.fr,3,10,2.,1,2); TW.rubble([(-5.4,18,2,40),(5.6,24,2,40)])
    s.camera([[0,(-5.6,4.6,1.7)],[2.2,(-5.2,11.5,1.7)],[3.7,(-5.1,12,1.7)]],[[0,(.4,22,4.6)],[2.3,(.6,24,4.4)],[3.7,(.6,25,5.6)]],25,9,lambda t:bf(t)[0]@V((0,0,1.2)),[[RT,0],[RT+.1,.03],[3.7,.02]]); s.fill((-6,14,14),(0,42,17),3500,7); s.finish(.5)
def smooth_np(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def S12(s):
    TW.Town(near=(-30,40)); P=at(-.55,.2,172); C=at(.62,.05,186)
    b=BK.Tandem(); 
    for f in s.fr: b.key(f,Matrix.Translation((.3,-1.6,.17))@Matrix.Rotation(math.radians(62),4,'Z')@Matrix.Rotation(math.radians(-77),4,'Y'),0,.9,False)
    def pp(t,h):
        R=P.to_3x3(); k=smooth((t-1.5)/.25); w=osc(t,2.6)*.05*(1+k); hd=V((.62,.1,1.0)); return dict(M=P,hips=(0,.10,.115+.012*abs(osc(t,2.6))),pelvis=(-8,0,0),spine=14,feet={S:((sx*.30,-.66,.07),-62,14) for S,sx in(('Left',1),('Right',-1))},knee=.5,pole=(0,-.2,1),head=(0,-3+4*osc(t,2.4),4*osc(t,1.3)),look=((V((0,30,18)).lerp(hd,smooth((t-1.2)/.3))),.8),hands={S:dict(at=P@V((sx*.34,-.34,.70+w*sx+.16*k)),dir=R@V((-sx*.15,-.35,1)),palm=R@V((-sx*.35,-1,0)),grip=12,pole=R@V((sx,.2,-.7))) for S,sx in(('Left',1),('Right',-1))})
    r=s.pig(pp,keys=dict(shock=[[0,.8]],sad=[[0,.5]]),blinks=[.6,2.6])
    def cp(t,h): R=C.to_3x3(); return dict(M=C,hips=(0,.16,.30),pelvis=(0,0,0),spine=3,feet={S:((sx*.11,.30,.02),68,4) for S,sx in(('Left',1),('Right',-1))},knee=.20,pole=(0,-1,.1),head=(0,-2,0),look=(V((0,40,24)),.35),hands={S:dict(at=C@V((sx*.17,-.13,.50)),dir=R@V((-sx*.3,-1,-.25)),palm=R@V((0,0,-1)),grip=8,pole=R@V((sx,.5,-.2))) for S,sx in(('Left',1),('Right',-1))})
    s.chef(cp,keys=dict(frown=[[0,.4]]),blinks=[1.7]); FX.dust((0,-1.4,.1),-.6,s.fr,1.1,9,3.4,.6,4,1.2,.7); TW.rubble([(-4,-6,2.4,60),(4,-8,2.4,60),(-2.4,-1.8,.8,14)]); s.fill((-.6,3.4,2.4),(0,0,.8),75,2.)
    s.camera([[0,(.0,3.05,.92)],[3.4,(.0,2.8,.94)]],(.04,0,.74),36,5,(-.4,.1,.8),[[0,.02],[.4,0]]); s.finish(.35)
def S13(s):
    TW.Town(near=(-30,40)); C=at(0,0,184); R=C.to_3x3(); K=lambda t:smooth((t-2.62)/.85)
    def cp(t,h): k=smooth((t-1.75)/.7); return stand(C,h,head=(-6*smooth((t-.2)/.3)*math.cos(t*9)*(t<.8),-2+4*k,0),look=(V((0,30,18)).lerp(C@V((-.12,-.55,1.42)),k*(1-smooth((t-3.7)/.25))),.6),hands={'Right':dict(at=C@V((-.17,-.36-.02*k,.95+.29*k)),dir=R@V((.12,-.10,1)),palm=R@V((.55,.80,0)),grip=curve([[2.2,8],[3.5,8],[3.95,64]],t),pole=R@V((-.8,.1,-.8)),w=1)})
    r=s.chef(cp,keys=dict(frown=[[0,.45],[3.4,.45],[3.8,.8]]),blinks=[.95,2.4]); FX.diamond(r.p,s.fr,K)
    hand=lambda t:r.grip('Right',t).translation; s.camera([[0,(.30,1.62,1.50)],[4.4,(.22,1.40,1.47)]],[[0,(.0,0,1.50)],[2.,(.0,0,1.46)],[4.4,(.03,0,1.46)]],46,3.2,lambda t:r.point('Head',r.head['Head']+V((0,-.08,.08)),t).lerp(hand(t),smooth((t-2.)/.5)*(1-smooth((t-3.75)/.2))*.9))
    FX.glints([lambda t:hand(t)+V((0,0,.05))],s.cam,s.fr,K,.05,2,7); l=bpy.data.lights.new('Dia','POINT'); l.color=(.6,.88,1); l.shadow_soft_size=.08; lo=base.link(bpy.data.objects.new('Dia',l))
    for f in s.fr: t=(f-1)/FPS; lo.location=hand(t)+V((-.03,-.16,.03)); l.energy=3*K(t); lo.keyframe_insert('location',frame=f); l.keyframe_insert('energy',frame=f)
    TW.rubble([(-4,-6,2.4,60),(4,-8,2.4,60)]); s.fill((1.3,2.4,2.2),(0,0,1.5),38); s.finish(.35)
def S14(s):
    TW.Town(near=(-30,40)); C=at(0,0,176); R=C.to_3x3(); K=lambda t:smooth((t-.25)/1.)
    def pp(t,h): k=smooth(t/.4); z=1.24; return stand(C,h,lean=4,head=(3*osc(t,.4),-3,0),look=(C@V((.16*osc(t,.45),-.8,1.46)),.8),hands={S:dict(at=C@V((sx*.17,-.46,1.17+.04*k+.02*osc(t,.8,sx))),dir=R@V((-sx*.10,.02,1)),palm=(R@V((-sx*.15,.9,0))).lerp(R@V((-sx*.8,-.5,0)),smooth((t-1.5)/.6)*.8),grip=8+10*max(0,osc(t,1.5,sx)),pole=R@V((sx,.2,-.8))) for S,sx in(('Left',1),('Right',-1))})
    r=s.pig(pp,keys=dict(shock=[[0,1.2],[1.6,1.]],smile=[[1.4,0],[2.,.9]]),blinks=[1.55]); FX.diamond(r.p,s.fr,K); gp=[(lambda t,S=S:r.grip(S,t).translation+V((0,0,.04))) for S in('Left','Right')]
    s.camera([[0,(.0,2.02,1.52)],[3,(.0,1.85,1.50)]],(0,0,1.42),44,4.5,lambda t:r.point('Head',r.head['Head']+V((0,-.12,.05)),t)); FX.glints(gp,s.cam,s.fr,K,.05,3,6)
    l=bpy.data.lights.new('Dia','POINT'); l.color=(.6,.88,1); l.shadow_soft_size=.1; lo=base.link(bpy.data.objects.new('Dia',l)); lo.location=C@V((0,-.42,1.26))
    for f in s.fr: l.energy=8*K((f-1)/FPS); l.keyframe_insert('energy',frame=f)
    TW.rubble([(-4,-6,2.4,60),(4,-8,2.4,60)]); s.fill((-1.4,2.6,2.4),(0,0,1.4),45); s.finish(.35)
def catchers(s,t0,yaw=(168,196),px=.62,faceP={},faceC={},gaze=None):
    """both heroes under the fist, palms up"""
    P=at(-px,-.10,yaw[0]); C=at(px,-.12,yaw[1]); g=gaze or V((0,1.4,5))
    def pose(M,sx0):
        def f(t,h):
            k=smooth((t-t0+.45)/.3); d=.10*math.exp(-max(0,t-t0)*3)*(t>=t0)+.045*(t>=t0); R=M.to_3x3(); q=stand(M,h,lean=-4*k,spread=.20,head=(0,-14*k,0),look=(g,.7*k)); hp=V(q['hips']); q['hips']=(0,hp.y,hp.z-.05*k-d); q['knee']=.3
            q['feet']={S:((sx*.21,h.rig.data.bones['LeftToeBase'].head_local.y+sx*sx0*.14,0),0,14) for S,sx in(('Left',1),('Right',-1))}; topz=CT-.03-d*.9+.012*osc(t,11,sx0)*(t>t0)
            q['hands']={S:dict(at=(M@V((sx*.27,-.30,1.0))).lerp(V((M.translation.x*.72,.16,0))+R@V((sx*.23,.05,0))+V((0,0,topz)),k),dir=(R@V((0,-.5,.8))).lerp(R@V((sx*.25,-1,.25)),k),palm=(R@V((0,-1,0))).lerp(V((0,0,1)),k),grip=6,pole=R@V((sx,-.1,-.5))) for S,sx in(('Left',1),('Right',-1))}; return q
        return f
    p=s.pig(pose(P,1),**faceP); c=s.chef(pose(C,-1),**faceC); [FX.diamond(r.p,s.fr,lambda t:1.) for r in(p,c)]; return p,c
CT=1.82
def fist(H,x,y,z,S='Right'): return H((x,y+.14,z+1.47),(.0,-.25,-1),(0,1,-.2),(-1 if S=='Right' else 1,.4,.3),80)
def S15(s):
    TW.Town(near=(-30,50)); t0=.95; W=lambda t:V((1.4,9.6-1.2*smooth((t-t0+.5)/.5),6.4-2.2*smooth((t-t0+.45)/.45))); fz=lambda t:CT+(9*(1-smooth((t-t0+.40)/.40)**1.5) if t<t0 else 0)-.12*math.exp(-max(0,t-t0)*3)*(t>=t0)
    l=s.levi(lambda t:s_frame(W(t),8,24+16*smooth((t-t0+.45)/.45)),lambda t,H:dict(hands={'Right':fist(H,0,.35+3*(1-smooth((t-t0+.40)/.40)),fz(t)),'Left':H((8.2,3.,5.5),(0,-.8,.6),(-.7,-.6,0),(1,.4,0),40)},spine=12,look=(V((0,0,1.5)),.7)),keys=dict(frown=[[0,1.1]],aa=[[0,.6],[t0,.9],[t0+.6,.3]],shock=[[t0+.3,0],[t0+.6,.8]]),arms=6)
    p,c=catchers(s,t0,faceP=dict(keys=dict(strain=[[t0-.2,0],[t0,1.]],shock=[[0,.8],[t0,0]])),faceC=dict(keys=dict(frown=[[0,.8]])))
    FC.ring(dict(at=(0,.3,.10),t=t0+.02,size=8,life=.6,col=(.75,.92,1),power=4.),s.fr,lambda f:(f-1)/FPS); FC.ring(dict(at=(0,.3,CT),t=t0,size=5,life=.45,col=(.75,.92,1),power=5.),s.fr,lambda f:(f-1)/FPS); FX.dust((0,2.2,.1),t0+.02,s.fr,1.5,9,1.5,.3,4,1.3,.35); FX.chunks(FX.shower((0,.3,.2),t0,34,5,3.,(.06,.32),9,6),s.fr); cracks(t0,s.fr)
    s.camera([[0,(-4.6,-3.9,.62)],[3.4,(-4.1,-3.5,.62)]],[[0,(.4,1.2,3.0)],[t0,(.3,1.1,2.55)],[3.4,(.3,1.,2.4)]],25,9,(0,.1,1.6),[[0,0],[t0-.04,0],[t0+.02,.09],[t0+.6,.012],[3.4,.006]]); FX.glints([(lambda t,r=r,S=S:r.grip(S,t).translation) for r in(p,c) for S in('Left','Right')],s.cam,s.fr,lambda t:1. if t>.3 else .4,.16,3,3); s.fill((-3,-4,3),(0,0,1.8),260,2.5); s.finish(.5)
def cracks(t0,fr,at=(0,.3)):
    R=random.Random(3); m=base.mat('Crack',(.012,.010,.009),1.); VV=[];F=[]
    for i in range(15):
        a=i/15*6.283+R.uniform(-.2,.2); p=V((at[0],at[1],.009)); w=.075; L=R.randint(7,13); prev=None
        for k in range(L):
            d=V((math.cos(a),math.sin(a),0)); n=V((-d.y,d.x,0)); q=w*(1-k/(L-1))+.004; VV+=[tuple(p-n*q),tuple(p+n*q)]; b=len(VV)
            if k: F.append((b-4,b-3,b-1,b-2))
            p=p+d*R.uniform(.25,.5); a+=R.gauss(0,.38)
    o=base.mesh('cracks',VV,F,m,False); o.location=(0,0,0)
    for f in fr: o.hide_render=(f-1)/FPS<t0; o.keyframe_insert('hide_render',frame=f)
def S16(s):
    TW.Town(near=(-30,50)); W=V((1.2,8.0,4.2)); fz=lambda t:CT+.06*osc(t,5.)*(t<1.7)+.05*math.sin(t*31)*.5
    l=s.levi(lambda t:s_frame(W+V((.12*math.sin(t*23),.1*osc(t,2.2),.1*osc(t,3))),6,40+2*osc(t,1.7)),lambda t,H:dict(hands={'Right':fist(H,0,.35,fz(t)),'Left':H((8.,1.8,6.),(0,-.8,.6),(-.7,-.6,0),(1,.4,0),60)},spine=12,head=(4*osc(t,2.1),-24,5*osc(t,1.6)),look=(V((0,-1.5,2.4)),.75)),keys=dict(frown=[[0,1.]],strain=[[0,.5]],shock=[[1.7,0],[2.1,.9]]),arms=6,gain=1.5)
    p,c=catchers(s,-1.,(180,186),.66,dict(keys=dict(strain=[[0,1.]],aa=[[1.9,0],[2.1,.9],[3.2,.8],[3.4,.3]])),dict(keys=dict(frown=[[0,1.]])),V((0,6,8)))
    s.camera([[0,(-2.1,-2.55,.80)],[4,(-1.9,-2.3,.80)]],[[0,(.75,2.4,3.75)],[4,(.75,2.4,3.75)]],24,10,(0,1.5,3),[[0,.008],[1.6,.008],[2.,.018],[4,.010]]); FX.glints([(lambda t,r=r,S=S:r.grip(S,t).translation) for r in(p,c) for S in('Left','Right')],s.cam,s.fr,lambda t:1.,.12,3,4); cracks(-1,s.fr); s.fill((-3,-3,3),(0,1,2.4),220,2.5); s.finish(.45)
def S17(s):
    TW.Town(near=(-60,40)); v=lambda t:.8*t*t if t<2.2 else 3.872+3.52*(t-2.2); bf=lambda t:(at(0,1.5-v(t),0)@Matrix.Rotation(math.radians(1.5*osc(t,2.2)),4,'Y'),v(t),2.3+v(t)/.24); s.bike(bf); M=lambda t:bf(t)[0]
    s.pig(pig_ride(bf,30,head=lambda t:(4*osc(t,2),10+4*osc(t,3),0),look=lambda t:(M(t)@V((-.2,-8,1.2)),.5)),keys=dict(strain=[[0,.6],[1.6,1.]],smile=[[0,.3]]),blinks=[]).p
    pull=lambda t:.10*osc(t,1.6)
    def cp(t,h):
        B=on_saddle(M(t),h,180); Q=B['M']; R=Q.to_3x3(); B['spine']=-16; B['pelvis']=(-10,0,0); B['head']=(0,8,0); B['look']=(V((0,24,14)),.5); g=Q@V((0,-.40+pull(t),1.17)); B['hands']={S:dict(at=g+R@V((sx*.10,.08 if sx>0 else -.05,-.02)),dir=R@V((-sx*.75,-.55,.25)),palm=R@V((-sx*.2,-.3,-1)),grip=74,pole=R@V((sx,.4,-.7))) for S,sx in(('Left',1),('Right',-1))}; return B
    c=s.chef(cp,keys=dict(frown=[[0,1.]],ee=[[.8,0],[1.4,.6]])); FX.diamond(c.p,s.fr,lambda t:1.)
    W=V((0,33,16)); l=s.levi(lambda t:s_frame(W+V((0,-4*smooth((t-1.4)/1.5),0)),10*osc(t,.7),8+16*smooth((t-1.2)/1.),6*osc(t,.9)),lambda t,H:dict(hands=spread(H,W,t,-6,14+2*osc(t,1.5),12),spine=10,look=(V((0,0,2)),.8)),keys=dict(shock=[[0,.4],[1.4,1.]],aa=[[1.2,0],[1.8,.7]]))
    kn=lambda t:l.pt('Spine',(0,-.24,.05),t); gm=FX.glow('Omega',(1.,.62,.14),9.)
    def th(t):
        a=c.grip('Left',t).translation; b=kn(t); sag=5.0*(1-smooth((t-.5)/1.)); return [a.lerp(b,u)+V((.10*math.sin(u*40+t*60)*(1-u)*u*4*(t>1.5),0,-sag*4*u*(1-u)+.0)) for u in np.linspace(0,1,40)]
    FX.path_tube('omega',th,s.fr,.030,gm,70); a2=lambda t:c.grip('Left',t).translation; FX.path_tube('omega2',lambda t:[a2(t),a2(t)+V((.12,-.10,-.15)),a2(t)+V((.18,-.35-.25*smooth(t),-.55)),a2(t)+V((.10,-.75-.4*smooth(t),-.72+.12*osc(t,1.8)))],s.fr,.024,gm,16)
    s.camera(lambda t:V((-1.55,-3.6-v(t)*.92,.95)),lambda t:V((.35,9-v(t)*.5,5.0)),25,8,lambda t:M(t)@V((0,0,1.5)),[[0,.003],[1.4,.008],[3.8,.012]]); l2=s.fill((0,0,3),(0,0,1),150,2.2)
    for f in s.fr: t=(f-1)/FPS; q=M(t)@V((-2.5,-4,3.2)); l2.location=q; l2.rotation_euler=(M(t)@V((0,0,1.6))-q).to_track_quat('-Z','Y').to_euler(); l2.keyframe_insert('location',frame=f); l2.keyframe_insert('rotation_euler',frame=f)
    FX.glints([(lambda t,S=S:c.grip(S,t).translation) for S in('Left','Right')],s.cam,s.fr,lambda t:1.,.08,3,4); TW.rubble([(-5.3,8,2,40),(5.3,12,2,40)]); s.fill((-4,6,8),(0,33,18),5000,6); s.finish(.5)
def S18(s):
    TW.Town(near=(-14,40)); K=lambda t:13*(1-.80*smooth((t-1.2)/3.2)); W=lambda t:V((0,34,17-13.2*smooth((t-1.0)/3.3)+.4*osc(t,2.))); yaw=lambda t:360*(.30*t*t+.05*t**3)
    E=lambda t:s_frame(W(t),yaw(t),6*osc(t,1.3),7*osc(t,1.1),K(t)); rng=np.random.default_rng(4)
    def loose(b,Y,t):
        n=len(Y); tr=.35+3.9*(1-(b.s0-b.s0.min())/(b.s0.max()-b.s0.min()))**.8+.25*b.rnd; tr=np.where(b.s0<16,1.4+2.6*np.clip(b.s0/16,0,1)+.3*b.rnd,tr) if 1 else tr; dt=np.clip(t-tr,0,None); c=Y.mean(1); w=W(t); o=c-np.array([w.x,w.y,0])*1.; o[:,2]=0; far=np.linalg.norm(o,axis=1,keepdims=True)+1e-6; o/=np.maximum(far,1.); a=b.a0+b.ph; o2=np.stack([np.cos(a),np.sin(a),0*a],1); o=np.where(far<6,o2,o*.4+o2*.6); tg=np.stack([-o[:,1],o[:,0],0*a],1); D=(o*9+tg*13)*dt[:,None]+np.stack([0*a,0*a,(9+8*b.rnd)*dt-4.2*dt**2],1)
        an=dt*(3+4*b.rnd); R=np.cos(an)[:,None,None]; S_=np.sin(an)[:,None,None]; Z=Y-c[:,None]; q=np.stack([Z[...,0],Z[...,1]*R[...,0]-Z[...,2]*S_[...,0],Z[...,1]*S_[...,0]+Z[...,2]*R[...,0]],-1); return c[:,None]+D[:,None]+q
    def tail(M,t): w=W(t); h=w.z; k=1-.6*smooth((t-1)/3); P=[w,w-V((0,0,1.))*min(3,h*.3),V((1.6*k*math.sin(t*5),34+1.6*k*math.cos(t*5),h*.5)),V((-2.*k*math.sin(t*5),36,max(2.2*k+.6,h*.2)))]; return LV.spline(P+[V((5*math.sin(.6*i-t*3),41+7.5*i,3.0+2.5*max(0,math.sin(i-t*3)))) for i in range(11)],14)
    def arm(t,i,M,l): 
        r=M@V((0,l.hips.y+.08,l.hips.z+.25)); a=yaw(t)*.0174533-.7*0+i*.785; L=16*K(t)/13; return [r]+[r+V((math.cos(a-q*1.3),math.sin(a-q*1.3),0))*L*q+V((0,0,2.5*math.sin(t*4+i+q*3)*q)) for q in(.25,.5,.75,1.)]
    s.levi(E,lambda t,H:dict(hands={S:H(W(t)+Matrix.Rotation(math.radians(yaw(t)),3,'Z')@V((sx*.9*K(t),-.2*K(t),.95*K(t))),Matrix.Rotation(math.radians(yaw(t)),3,'Z')@V((sx,0,.7)),(0,0,-1),(0,0,-1),6) for S,sx in(('Left',1),('Right',-1))},head=(0,-10,8*osc(t,2))),arm,tail,loose,keys=dict(shock=[[0,1.2]],aa=[[0,.4]]),gain=1.5)
    gm=FX.glow('Omega',(1.,.62,.14),9.); kn=lambda t:s.l.pt('Spine',(0,-.24,.05),t)
    FX.path_tube('omega',lambda t:[V((1.2,-3,1.2)).lerp(kn(t),u)+V((.35*math.sin(u*30+t*50)*u*(1-u)*3,0,.3*math.sin(u*23+t*40)*u*(1-u)*3)) for u in np.linspace(0,1,40)],s.fr,.05,gm,70)
    fl=FX.Flock(46,(4.4,2.7),4)
    def fn(i,t,P,r): t1=.3+3.8*r[0]; d=t-t1; w=W(max(0,t1)); 
    def fn(i,t,P,r):
        t1=.2+3.6*r[0]; d=t-t1
        if d<0: return P*0+np.array([0,34,-30.])
        a=r[1]*6.283; h=max(2,W(t1).z*(.3+1.1*r[2])); o=np.array([math.cos(a),math.sin(a),0]); g=np.array([-o[1],o[0],0]); c=np.array([0,34,h])+(o*8+g*12)*(1-math.exp(-1.1*d))/1.1*(.8+.9*r[3])+np.array([0,0,7*d*r[4]-1.6*d*d]); c[2]=max(c[2],.4); return FX.flutter(P,c,r[5]*6.283,t+r[6]*5,r[7]*6.28,.45,.9)
    fl.make(fn,s.fr); FX.dust((0,34,.3),.6,s.fr,6,12,4,1.,4,1.2,.6); TW.rubble([(-5,20,3,60),(5.5,26,3,60)])
    s.camera([[0,(-3.2,4.5,1.6)],[4.6,(-2.4,9.5,1.6)]],[[0,(0,34,18.5)],[1.2,(0,34,18)],[4.6,(0,34,7.5)]],25,11,(0,34,12),[[0,.01],[4.6,.02]]); s.fill((-3,8,9),(0,34,16),4500,6); s.finish(.6)
def S19(s):
    TW.Town(near=(-14,60)); fl=FX.Flock(230,(5.6,3.4),7)
    def fn(i,t,P,r):
        t0=.35*r[8]; d=t-t0; a=r[0]*6.283; 
        if d<0: return P*0+np.array([0,46,-30.])
        o=np.array([math.cos(a),math.sin(a),0]); sp=6+26*r[1]; k=1-math.exp(-2.2*d); c=np.array([0,46,8])+o*[.45,1,0]*sp*k*1.3+np.array([0,0,(16+36*r[2])*k-(1.5+4.5*r[3])*max(0,d-.5)**1.5]); return FX.flutter(P,c,r[5]*6.283,t+r[6]*5,r[7]*6.28,.5,.8)
    fl.make(fn,s.fr); FX.dust((0,46,6),.0,s.fr,13,18,3.6,1.1,4,1.1,.9); FX.dust((0,40,0),.25,s.fr,8,14,3.6,.4,6,2.,.8); FC.ring(dict(at=(0,46,6),t=.02,size=60,life=.9,col=(1,.8,.45),power=2.4),s.fr,lambda f:(f-1)/FPS); TW.rubble([(-5,20,3,60),(5.5,26,3,60)])
    l=bpy.data.lights.new('Boom','POINT'); l.color=(1,.6,.25); l.shadow_soft_size=4; o=base.link(bpy.data.objects.new('Boom',l)); o.location=(0,46,14)
    for f in s.fr: l.energy=400000*math.exp(-max(0,(f-1)/FPS)*5); l.keyframe_insert('energy',frame=f)
    s.camera([[0,(-1.6,-10,1.6)],[3.2,(-1.6,-11,1.8)]],[[0,(0,46,17)],[3.2,(0,46,19)]],24,11,(0,46,10),[[0,.10],[.8,.02],[3.2,.004]]); s.finish(.3)
def heap(cx,cy,R,Hh): return lambda x,y:Hh*np.clip(1-((x-cx)**2+(y-cy)**2)/R**2,0,1)**1.3
def rugpile(s,c,R,Hh,n,seed=2,floor=26,fall=9,size=(2.3,1.45),clear=()):
    H=heap(*c,R,Hh); fl=FX.Flock(n+floor+fall,size,seed); 
    def fn(i,t,P,r):
        if i<n: a=i*2.4; d=R*.92*math.sqrt((i+.5)/n); return FX.drape(P,(c[0]+d*math.cos(a),c[1]+d*math.sin(a)),r[0]*6.28,H,.022*(n-i)*.55+.02,r[1]*6)
        if i<n+floor: 
            x,y=(-9+18*r[2],c[1]-16+24*r[3]); 
            for qx,qy,qr in clear:
                if (x-qx)**2+(y-qy)**2<qr**2: y-=2*qr
            return FX.drape(P,(x,y),r[0]*6.28,H,.012+.006*(i%5),r[1]*6)
        z=5.5*r[4]+2-1.1*t; return FX.flutter(P,(c[0]-6+12*r[2],c[1]-9+8*r[3],max(.3,z)),r[0]*6.28,t*.8+r[5]*6,r[6]*6,.16,.35)
    fl.make(fn,s.fr); return H
def sat_clown(s,h,M,t0eat=None,ease=1.):
    """sitting on the heap, a bag in the left hand, a Cheeto on its way to the mouth"""
    mouth=V((0,float(h.K['nose'][1])+.02,float(h.K['corner'][2]))); R=M.to_3x3(); eat=t0eat or (lambda t:0.); C={}
    def pose(t):
        w=eat(t); b=M@V((.20,-.26,.42)); mo=C.get(round(t*2400),M@V((0,-.14,.80))); up=R@V((.45,.35,.75)); near=M@V((-.17,-.34,.46)); tg=near.lerp(mo-up.normalized()*.165,w)
        return dict(M=M,hips=(0,0,.13),pelvis=(-10,0,0),spine=10,feet={S:((sx*.34,-.72,.10),-60,18) for S,sx in(('Left',1),('Right',-1))},knee=.55,pole=(0,-.2,1),head=(4*osc(t,.3),2+2*osc(t,.7),3*osc(t,.5)),hands={'Left':dict(at=b+R@V((.085,.02,-.03)),dir=R@V((-.75,-.45,.1)),palm=R@V((-.45,-.75,0)),grip=30,pole=R@V((.6,.3,-.8))),'Right':dict(at=tg,dir=(R@V((.35,-.15,-.9))).lerp(up,w) if w>0 else R@V((.1,-.8,.4)),palm=(R@V((.2,.95,-.1))).lerp(R@V((.3,.9,-.5)),w),grip=38,pole=R@V((-.75,.2,-.6)))})
    r=RD.Rider(h,pose)
    for f in s.fr: t=(f-1)/FPS; C[round(t*2400)]=r.point('Head',mouth,t)
    r._memo.clear(); r.bake(s.fr); bag=base.link(bpy.data.objects.new('bag',ST.bag_mesh())); puff=base.link(bpy.data.objects.new('puff',ST.puff_mesh(1)))
    for f in s.fr: t=(f-1)/FPS; put(bag,f,Matrix.Translation(M@V((.20,-.26,.42)))@R.to_4x4()@Matrix.Rotation(math.radians(-12),4,'X')); G=r.grip('Right',t); put(puff,f,Matrix.Translation(G.translation+(-G.to_3x3().col[1])*.055)@G.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Z')); show(puff,f,eat(t)<.98 and not getattr(s,'ate',lambda t:False)(t))
    return r
def S20(s):
    TW.Town(near=(-14,60)); H=rugpile(s,(0,8),3.6,1.35,52,3,34,10); M=Matrix.Translation((0,7.6,1.62)); h=CA.clown(False); s.ate=lambda t:t>2.95; e=lambda t:smooth((t-2.45)/.42)*(1-smooth((t-3.15)/.4)); r=sat_clown(s,h,M,e); face(h,s.fr,s.vo,'c',dict(sad=[[0,.6],[2.4,.4]],shock=[[0,.5],[.9,.2],[2.2,.5]],aa=[[2.5,0],[2.8,.7],[2.95,.0]]),[.25,.5,2.1],[[2.95,0],[3.05,1.2],[3.6,1.2]],1.3)
    s.camera([[0,(.75,3.9,2.15)],[3.6,(.60,4.3,2.15)]],(0,7.6,2.12),42,5.,lambda t:r.point('Head',r.head['Head']+V((0,-.08,.08)),t)); s.fill((1.8,4,3.6),(0,7.6,2.2),90,2.); s.finish(.35)
HT=.82
def S21(s):
    TW.Town(near=(-20,60)); H=rugpile(s,(1.2,8.4),3.3,1.2,44,3,36,6,clear=((-.1,1.0,1.6),)); Mc=Matrix.Translation((1.1,7.7,1.42)); cl=CA.clown(True); s.ate=lambda t:.5<(t%1.9)<1.2; e=lambda t:(lambda u:smooth(u/.45)*(1-smooth((u-.75)/.4)))(t%1.9); sat_clown(s,cl,Mc,e); face(cl,s.fr,[],'c',dict(sad=[[0,.2]]),[1,3,5,7],[[0,1]],1.2)
    P=at(-.62,1.0,62); C=at(.36,1.06,-66); X=lambda t:V((-.05+.02*jig(t),.86,1.62+.03*jig(t)*.6)); jig=lambda t:osc(t,2.3)*smooth((t-1.75)/.2)*(1-smooth((t-2.9)/.3))+1.3*osc(t,3.1)*smooth((t-3.4)/.15)*(1-smooth((t-4.4)/.25))
    def side(M,S,sx,o):
        def f(t,h):
            R=M.to_3x3(); k=smooth((t-.18)/(HT-.18))**1.4; b=M@V((sx*.38,-.10,1.62)); d=(X(t)-M.translation); d.z=0; d.normalize(); tg=X(t)-d*.045+V((0,0,-.10)); g=1 if o=='p' else 0
            q=stand(M,h,lean=2+3*jig(t)*g*.5,head=(2*osc(t,.3),curve([[1.4,0],[1.7,5],[3.3,5],[4.6,0]],t)*g+(curve([[4.8,0],[5.2,9],[5.7,0]],t)*(1-g)),0),look=((X(t)+V((0,0,.0))).lerp((C if g else P)@V((0,-.1,1.60)),curve([[1.2,0],[1.5,1.],[3.2,1.],[3.45,0],[4.2,0],[4.6,1.]],t) if g else curve([[1.2,.6],[1.8,1.]],t)),.8)); q['hands']={S:dict(at=b.lerp(tg,k),dir=(R@V((0,.35,1))).lerp(V((0,0,1))+d*.10,k),palm=(R@V((0,-1,.2))).lerp(d,k),grip=5,pole=R@V((sx*.8,.1,-1)))}; return q
        return f
    p=s.pig(side(P,'Left',1,'p'),keys=dict(smile=[[0,1.],[1.3,.9],[1.7,.1],[6.8,.1],[7.3,.5]],shock=[[1.5,0],[1.9,.5],[4.9,.5],[5.3,.2]],sad=[[1.8,0],[2.4,.4],[5.2,.5],[6.8,.2]]),blinks=[1.45,3.2,5.6,7.2]); c=s.chef(side(C,'Right',-1,'s'),keys=dict(smirk=[[0,.3],[1.3,.5]],smile=[[6.9,0],[7.4,.5]]),blinks=[2.3,4.6,6.4])
    [FX.diamond(r.p,s.fr,lambda t:1.) for r in(p,c)]; s.camera([[0,(.0,-1.75,1.50)],[HT,(.0,-1.65,1.50)],[8.2,(.0,-1.35,1.50)]],(-.04,1.,1.42),37,5.6,(0,.75,1.6),[[HT-.03,0],[HT+.03,.012],[HT+.3,0]]); FX.glints([lambda t:X(t)],s.cam,s.fr,lambda t:1.,.075,3,8)
    FC.ring(dict(at=X(HT),t=HT,size=.75,life=.35,col=(.7,.92,1),power=3.,dir=(0,-1,0)),s.fr,lambda f:(f-1)/FPS); s.fill((-1.2,-2.2,2.7),(0,1,1.5),75,2.); s.finish(.35)
def build(shot,mode,frames): s=Scene(shot,mode,frames); globals()[shot['id']](s); return s.sc,s.N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--every',type=int,default=1); p.add_argument('--spp',type=int); a=p.parse_args()
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        q=QUALITY[a.mode]; QUALITY[a.mode]=(tuple(map(int,a.res.split('x'))) if a.res else q[0],a.spp or q[1])
        t0=time.time(); N=round(shot['s']*FPS); fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.at.split(',')] if a.at else shot['board'])] if a.mode=='board' else None
        if fr is None and a.frames: x,y=map(int,a.frames.split('-'))
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if fr is None: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=range(x,min(N,y)+1,a.every)
        for f in fr:
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
