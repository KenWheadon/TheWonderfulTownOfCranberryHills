"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders ONE BOMB. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=4),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
from shots import SHOTS, ev
from motion import curve, smooth
S_=smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(k if s==1. else (s,)*3)
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f): 
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
class Cam: pass
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        
        for c0,c1 in a.get('chew',[]):
            if c0<=t<=c1: u=max(0,math.sin((t-c0)*2*math.pi*2.3)); val['aa']=max(val.get('aa',0),.42*u); val['mm']=max(val.get('mm',0),.8*(1-u)); val['oo']=max(val.get('oo',0),.3*math.sin((t-c0)*7)**2)
        val['blink']=max(bl,val.get('blink',0)); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def drip(a,n=16):
    r=random.Random(3); Q=[(r.choice(('Head','LeftHand','RightHand','Spine2','LeftForeArm','RightForeArm')),V((r.uniform(-.10,.10),r.uniform(-.14,-.02),r.uniform(-.08,.10))),r.uniform(0,.8)) for _ in range(n)]
    def go(t):
        for b,o,p in Q:
            u=((t+p)%.8); q=a.point(b,V(a.head[b])+o,t-u)-V((0,0,4.9*u*u))
            if q.z>0: yield('spray',q,.028,.06,14,1.3,.95,0,V((0,0,1)))
    return go
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import town as TN, crew as CW, blaze as BZ, base, gear as G, actor as X, people as Q
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); link=Q.link; A={}; B=BZ.Blaze(); R.B=B
    import bombman as BM; FC=None; TN.street(ruin=bool(shot.get('ruin')),face=True)
    if shot.get('ruin'): BM.rubble(door=(5.9,7.9) if sid=='S29' else None)
    if shot.get('ruin')!='bare': BM.shop(wreck=bool(shot.get('ruin')))
    if not shot.get('ruin') and sid>='S08': FC=BM.Face()
    BZ.char(shot.get('char',[]),fr,T)
    crew_=[]
    for w,d in shot['who'].items():
        h=CW.MAKE[w](); d.setdefault('blinks',auto_blinks(sid,w,shot['s']) if not d.get('burn') else [])
        if 'fire' in d: d['hands'],d['mx']=CW.arms(d)
        if 'travel' in d: c0,c1=d['travel']; d['time']=lambda t,c0=c0,c1=c1:c0+(t%(c1-c0)); d['t0']=0
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','dance','fling') if x in d}; a=X.Actor(h,d['clip'],at=d.get('at',(0,0)),yaw=d.get('yaw',0),**kw); a.d=d
        v=np.mean([a.c.sample(a.ct(x))[1][0]@np.array([0,-1,0]) for x in((0,.2,.4,.6,.8) if 'travel' in d else (0,))],0); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
        a.bake(fr); face(h,d,fr,vo,w,T)
        if 'soot' in d: BZ.soot(h,d['soot'],fr,T,seed=ord(w)*.37)
        if 'wet' in d: BZ.wet(h,d['wet'],fr,T)
        if 'burn' in d: B.add(BZ.body(a,d['burn'],d.get('bsize',1.),seed=ord(w),B=B)); B.light(lambda t,a=a:a.chest(t)[0]+V((0,-.45,.25)),lambda t,d=d:75*d['burn'](t))
        if 'fire' in d:
            crew_.append(w)
            for S,k in(('Right','fire'),('Left','water')):
                if S in d.get('free',()): continue
                o=CW.nozzle(k=='fire'); hs=CW.Hose(k=='fire')
                for f in fr: key(o,d['mx'](T(f),a,S),f)
                def tube(t,a=a,S=S,hs=hs,d=d): M=d['mx'](t,a,S); W=a.world(t).to_3x3(); hs.set(a.point('Spine2',a.p.port[S],t),(W@V(((1 if S=='Left' else -1)*.8,.25,-.7))).normalized(),M@V((0,.055,-.13)),(M.to_3x3()@V((0,-.35,-1))).normalized())
                B.tubes.append(tube)
                if k=='fire': B.add(lambda t,a=a,d=d:[('flame0',d['mx'](t,a,'Right')@V((0,.02,.475)),.035,.075,t*20+a.at.x*9,.9,.9)])
        if hasattr(h,'tips'):
            for q in h.tips: B.add(lambda t,a=a,q=q:[('flame%d'%(q.x>0),a.point('Head',q,t)-V((0,0,.012)),.048,.105+.02*math.sin(t*13+q.x*50),t*21+q.x*99,.9,.95)])
        if d.get('radio'):
            m=Q.mat('Radio',(.02,.02,.022),.45); o=base.boxes([((-.030,-.018,-.02),(.030,.018,.12)),((.012,-.008,.12),(.024,.008,.25)),((-.022,-.021,.06),(.022,-.017,.11))],[m],'radio',.004); 
            for f in fr: key(o,a.grip('Left',T(f)),f)
        if 'cig' in d:
            o=base.lathe([(.001,0),(.004,0),(.004,.075),(.001,.076)],Q.mat('Cig',(.9,.9,.86),.7),12,'cig')
            for f in fr: t=T(f); key(o,a.grip('Right',t)@Matrix.Translation((0,-.055,.025))@Matrix.Rotation(math.pi/2,4,'X'),f); hide(o,t<d['cig'],f)
    R.A=A; noz=lambda w,k:(lambda t:(lambda M:(M@CW.TIP,(M.to_3x3()@V((0,0,1))).normalized()))(A[w].d['mx'](t,A[w],'Right' if k=='fire' else 'Left')))
    for i,(w,k,on,L) in enumerate(shot.get('jets',[])):
        src=noz(w,k); B.add(BZ.jet(src,on,k,L=L,seed=i*991,life=.5 if L>1.5 else .32,w=(1. if L>1.5 else .72)*(1.5 if k=='water' else 1.),rate=(46 if L>1.5 else 60)*(1.7 if k=='water' else 1)))
        if k=='fire': B.light(lambda t,src=src,L=L:(lambda q:q[0]+q[1]*L*.6+V((0,-.25,.1)))(src(t)),lambda t,on=on:120*max([1. if a_<=t<=b_+.15 else 0 for a_,b_ in on]))
    for i,(p,on,n,z) in enumerate(shot.get('splash',[])): B.add(BZ.splash((lambda t,p=p:V(p)),on,n,z,seed=i*77,back=V((0,-.5,.25)) if z>1.3 else V((-.35,-.25,.2))))
    for i,(p,t0,z) in enumerate(shot.get('whoomp',[])): B.add(BZ.fwoomp(p,t0,z,seed=i*13)); B.light(lambda t,p=p:V(p)+V((0,-.8,.3)),lambda t,t0=t0,z=z:300*z*max(0,1-abs(t-t0-.2)/.4))
    # ---- the building talks
    if FC:
        fa=shot.get('bface',{}); lk=fa.get('look')
        for f in fr:
            t=T(f); v,l=lips.mouth(vo,t,'f'); FC.set(f,max(ev(fa.get('open',0.),t),.95*l*(.45+.55*max(v['aa'],v['oo'],v['ee']))),ev(lk,t) if lk is not None else (A['m'].mouth(t) if 'm' in A else (0,-6,2)),ev(fa.get('brow',.55),t))
        B.light(lambda t:V((FC.x,2.2,1.4)),lambda t:60)
    # ---- the bomb
    if 'bomb' in shot:
        b=shot['bomb']; o=BM.bomb(); mt=b['m']; lit=b.get('lit'); end=b.get('end',1e9)
        for f in fr: t=T(f); key(o,mt(t,A),f); hide(o,t<end,f)
        if lit is not None:
            tip=lambda t:mt(t,A)@BM.TIP
            def spark(t):
                if t<lit or t>end: return
                p=tip(t); yield('flame0',p-V((0,0,.02)),.13,.24,t*26,1.,.95)
                for i in range(22):
                    r=random.Random(i*7+int(t*24)); d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(.5,.8))).normalized(); q=r.random(); yield('ball',p+d*.34*q-V((0,0,.12*q*q)),.035,.035,20,3.,1-q*.6,0)
            B.add(spark); B.light(tip,lambda t:26 if lit<=t<end else 0,(1,.6,.25),.04)
            B.add(BZ.column((0,0,0),lambda t:0.))
    if shot.get('bag'):
        o=BM.bag()
        for f in fr: t=T(f); p=A['t'].grip('Left',t).translation; key(o,Matrix.Translation(p+V((0,-.02,-.02))),f); hide(o,t>.7,f)
    if 'ember' in shot:
        eb=shot['ember']; me=Q.prim('sph',V((0,0,0)),(.045,.035,.030),base.mat('EmberC',(1.,.34,.05),.5,emit=14.),bevel=0,seg=12); [key(me,Matrix.Translation(V(ev(eb,T(f)))),f) for f in fr]; B.light(lambda t:V(ev(eb,t))+V((0,-.1,0)),lambda t:3.,(1,.5,.2),.03); B.add(lambda t:[('ball',V(ev(eb,t)),.05,.05,20,3.,1.,0),('ball',V(ev(eb,t)),.20,.20,20,1.2,.75,0)])
    if 'flip' in shot:
        fp,t0=shot['flip']; o=BM.flip(fp)
        for f in fr: key(o,Matrix.Translation(fp)@Matrix.Rotation(math.pi*S_(min(1,max(0,(T(f)-t0)/.35))),4,'Z'),f)
    if 'boom' in shot:
        import food as FD
        t0=shot['boom']; c=V((6.9,2.4,1.6)); FD.flash(fr,T,t0,(6.9,-1.,3.),9000); FD.debris(fr,T,t0,c,dict(shard=60,cube=0) if 0 else dict(shard=60),seed=4,speed=(6,17),up=1.6,big=7.)
        for i,(x,z,s_) in enumerate(((6.9,1.6,7.),(4.,2.2,5.5),(9.8,2.2,5.5),(6.9,5.,7.5),(1.2,2.,4.5),(12.6,2.,4.5),(5.2,8.,6.5),(8.8,8.6,6.5))): B.add(BZ.fwoomp((x,1.4,z),t0+.05*i,s_,26,seed=i*7,up=2.2)); B.add(BZ.fwoomp((x,1.8,z+1),t0+.35+.06*i,s_*1.1,20,seed=i*9+3,up=3.))
        for i in range(16): B.add(BZ.fwoomp((2.2+(i*5.3)%10.5,-.3,.9+(i%3)*1.3),t0+.45+.10*i,6.5,24,seed=100+i*7,up=2.0))
        for i in range(10): B.add(BZ.fwoomp((2.+(i*3.7)%11,.9,4.+(i%3)*2.),t0+.7+.13*i,7.5,20,seed=300+i*7,up=2.6))
        B.light(lambda t:V((6.9,-2.5,3.5)),lambda t:9000*max(0,1-(t-t0)/1.6) if t>=t0 else 0,(1,.55,.2),1.)
        for i,x in enumerate((2.,5.,8.,11.)): B.add(BZ.column((x,2.,2.),lambda t:1. if t>t0+.3 else 0,9.,3.,(2.5,7.),4.5,seed=i*5,alpha=.85,st=.5))
    # ---- shops on fire
    for i,((x0,x1),k) in enumerate(shot.get('burning',[])):
        r=random.Random(i+int(x0*3)); L=[((x+r.uniform(-.15,.15),r.uniform(2.35,2.75),.35),1.75,r.uniform(1.8,2.9)) for x in np.arange(x0+.5,x1-.1,.42)]+[((x+r.uniform(-.1,.1),r.uniform(2.0,2.5),2.85),1.4,r.uniform(1.4,2.2)) for x in np.arange(x0+.6,x1-.3,.6)]+[((x,2.72,4.2),1.5,r.uniform(2.,2.9)) for x in np.arange(x0+1.,x1-.5,1.6)]+[((x,2.72,6.35),1.5,r.uniform(2.,2.9)) for x in np.arange(x0+1.,x1-.5,1.6)]+[((x,3.6,8.4),2.,r.uniform(2.2,3.6)) for x in np.arange(x0+.6,x1,1.2)]
        B.add(BZ.flames(L,k,seed=i)); B.add(BZ.embers((x0,1.4,1.2),(x1,2.9,6.),k,46,i)); xm=(x0+x1)/2
        for q in(-1.4,1.4): B.light(lambda t,q=q,xm=xm:V((xm+q,2.0,1.9)),lambda t,k=k:230*k(t),size=.6)
        for q in(-1.6,1.6): B.add(BZ.column((xm+q,3.4,5.6),k,3.,3.6,(1.6,4.6),2.2,seed=i*9+int(q*7),alpha=.75,st=.45))
    if shot.get('roof'): B.add(BZ.flames([((x,3.5,8.35),2.,r_) for x,r_ in zip(np.arange(-8.0,-2.,1.1),(2.6,3.4,2.8,3.6,2.5,3.1))],lambda t:1.,seed=51)); B.add(BZ.flames([((x,2.75,.02),.75,.9) for x in(-8.2,-2.2)],lambda t:1.,seed=52)); shot.get('noemb') or B.add(BZ.embers((-8,-3,0),(10,2.6,6.),lambda t:1.,60,8))
    if shot.get('icefire'): B.add(BZ.flames([((5.05+.31*q,2.36-.03*(q%2),.45 if q%3 else .95),.62,1.0+.3*(q%3)) for q in range(7)],lambda t:1.,seed=77))
    if 'glow' in shot: x,y,z,e=shot['glow']; [B.light(lambda t,g=V((x+q,y,z)):g,lambda t,e=e:e/2,size=.6) for q in(-.8,.8)]
    for i,(p,k) in enumerate(shot.get('smoke',[])): B.add(BZ.column(p,lambda t,k=k:k,3.2,4.,(.6,3.0),1.35,seed=i*17,alpha=.62,st=1.25))
    for i,(p,k,z) in enumerate(shot.get('steam',[])): B.add(BZ.column(p,k,13.,1.1,(.35*z,1.5*z),1.7,(0,0),seed=i*19+5,kind='steam',alpha=.55,st=1.,spread=.22*z))
    if shot.get('bits'): B.add(BZ.flames([((x,2.75,.02),.75,.85+.35*math.sin(x*3)) for x in(-7.1,-4.6,-1.2,2.6,5.4,8.9,11.7)],lambda t:.9,seed=5)); B.add(BZ.embers((-6,-1.5,0),(8,2.6,5.),lambda t:1.,46,3))
    # ---- cake
    if 'cake' in shot:
        import crew
        a=A['n']; o=TN.cake(shot['cake']=='soggy'); td=shot.get('douse',99); wk=V((0,0,.268))
        def cm(t): g=(a.grip('Left',t).translation+a.grip('Right',t).translation)/2; W=a.world(t).to_3x3().to_4x4(); W.translation=g+V((0,0,.030))+(a.world(t).to_3x3()@V((0,-.09,0))); return W
        for f in fr: key(o,cm(T(f)),f)
        if shot['cake']=='lit':
            if td<99:
                o2=TN.cake(True); [(key(o2,cm(T(f)),f),hide(o2,T(f)>=td+.12,f),hide(o,T(f)<td+.12,f)) for f in fr]
            B.add(lambda t:[('flame0',cm(t)@wk-V((0,0,.004)),.030,.070+.008*math.sin(t*11),t*18,.9,.95)] if t<td else []); B.light(lambda t:cm(t)@V((0,-.03,.32)),lambda t:1.6 if t<td else 0,(1,.62,.25),.02)
        if 'pillar' in shot: pk=shot['pillar']; B.add(lambda t:list(BZ.flames([(cm(t)@V((x,y,.02)),w,h) for x,y,w,h in((0,0,.42,1.35),(.06,-.03,.32,.95),(-.07,-.02,.32,.85),(.0,-.06,.36,.65),(.10,.02,.26,.6),(-.11,.02,.26,.55))],pk,seed=3)(t))); B.light(lambda t:cm(t)@V((0,-.15,.5)),lambda t:55*pk(t),size=.12)
    if shot.get('opening'):
        TN.banner(); tb=shot['balloons']; r=random.Random(2); cols=((.85,.05,.10),(.95,.70,.05),(.10,.35,.85),(.12,.60,.22))
        for i,(x,y) in enumerate([(-1.75,1.7),(-1.5,1.85),(-1.95,1.95),(-1.7,2.1),(3.75,1.7),(3.95,1.9),(3.55,1.95),(3.8,2.15)]):
            o=TN.balloon(cols[i%4],i%4); t1=tb+.12*i+r.uniform(0,.1)
            for f in fr: t=T(f); key(o,Matrix.Translation((x+.03*math.sin(t*1.3+i),y,1.95+.20*(i%3)+.02*math.sin(t*1.7+i*2)))@Matrix.Rotation(.08*math.sin(t*1.1+i),4,'Y'),f); hide(o,t<t1,f)
    if 'truck' in shot:
        x,y,w=shot['truck']; e,bars=TN.engine((x,y),w)
        for i,m in enumerate(bars):
            s_=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            for f in fr: s_.default_value=14. if (T(f)*2.6+i*.5)%1<.5 else .4; s_.keyframe_insert('default_value',frame=f)
    if shot.get('drips'):
        for w in[x for x in('k','n','o') if x in A and 'wet' in A[x].d]: B.add(drip(A[w]))
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam or isinstance(cam['lens'],list))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else cv(fo,t)
        if 'shake' in cam: k=ev(cam['shake'],t); w_=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*k; Pp+=w_; look+=w_*.5
        r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.dof.focus_distance=max(.05,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0) if isinstance(cam['focus'],str) else cv(cam['focus'],0); d_=foc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=d_.length; k=shot.get('key',2.)
    G.area(tuple(c0+side*-.50*D_+V((0,0,.28*D_))),tuple(foc),.55*D_,11*k*D_*D_,(1,.92,.80)); rim=-d_.normalized(); G.area(tuple(foc-rim*.55*max(.6,D_)+side*.5*D_+V((0,0,.55*D_))),tuple(foc),.4*D_,8*k*D_*D_,shot.get('rim',(1.,.93,.82)))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=160; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.glossy_bounces=1; sc.world.cycles.sampling_method='NONE'; [setattr(k,'show_render',False) for o in bpy.data.objects if any(q.type=='ARMATURE' for q in o.modifiers) for k in o.modifiers if k.type=='SUBSURF']; cy.use_light_tree=False; cy.use_adaptive_sampling=False; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; cy.denoising_prefilter='FAST'
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.12); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[1]; R.go=lambda f:(sc.frame_set(f),B.tick((f-1)/FPS,sc.camera)); R.N=N; R.sc=sc; R.anim=False; return R
def movers():
    """meshes that move, bend or change during the shot"""
    L=[]
    for o in bpy.data.objects:
        if o.type not in('MESH','CURVE') : continue
        p=o; m=False
        while p and not m: m=bool(p.animation_data and p.animation_data.action); p=p.parent
        m=m or any(k.type=='ARMATURE' for k in o.modifiers) or bool(o.type=='MESH' and o.data.shape_keys and o.data.shape_keys.animation_data) or o.name.startswith('runner')
        if m: L.append(o)
    return L
def region(R,res,margin=22):
    """the part of the picture where anything moves, as x0,y0,x1,y1 in pixels from the bottom left; None when it is most of it"""
    sc=R.sc; W,H=res; L=[o for o in movers() if not o.name.startswith('runner') or R.tick]; b=[1e9,1e9,-1e9,-1e9]; first={}
    for f in sorted({1,R.N,*[1+round((R.N-1)*k/9) for k in range(10)]}):
        R.go(f); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera; PM=np.array(cam.calc_matrix_camera(dg,x=W,y=H)@cam.matrix_world.inverted())
        for o in L:
            if o.hide_render and not (o.animation_data and o.animation_data.action): continue
            e=o.evaluated_get(dg); me=e.to_mesh() if o.type!='MESH' else e.data; n=len(me.vertices)
            if not n: continue
            v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(e.matrix_world); v=v@M[:3,:3].T+M[:3,3]; q=np.c_[v,np.ones(n)]@PM.T; w=np.maximum(q[:,3],1e-3); p=np.c_[(q[:,0]/w+1)*W/2,(q[:,1]/w+1)*H/2]; ok=q[:,3]>.03; p=np.clip(p,-3*W,4*W)
            if o.name not in first or len(first[o.name][0])!=n: 
                new=o.name in first; first[o.name]=(p,ok)
                if not new: continue
                m=ok
            else: p0,ok0=first[o.name]; m=(np.abs(p-p0).max(1)>.35)&ok&ok0; p=np.r_[p[m],p0[m]]; m=np.ones(len(p),bool)
            p=p[m]
            if not len(p): continue
            lo,hi=p.min(0),p.max(0)
            if hi[0]<0 or lo[0]>W or hi[1]<0 or lo[1]>H: continue
            b=[min(b[0],lo[0]),min(b[1],lo[1]),max(b[2],hi[0]),max(b[3],hi[1])]
    x0,y0,x1,y1=(max(0,int(b[0]-margin)),max(0,int(b[1]-margin)),min(W,int(b[2]+margin)),min(H,int(b[3]+margin))) if b[0]<1e8 else (0,0,0,0)
    if x1<=x0 or y1<=y0: return 'still'
    return None if (x1-x0)*(y1-y0)>.9*W*H else (x0,y0,x1,y1)
def main():
    from PIL import Image
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--region',action='store_true'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        shot['full']=any(k in shot for k in('burning','jets','boom','bomb','whoomp','glow','pillar','truck')) or any('burn' in d for d in shot['who'].values())
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None; out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        todo=fr or [f for f in range(1,N+1) if a.region or not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        R=build(shot,a.mode,fr); sc=R.sc; r=sc.render; print('built',shot['id'],round(time.time()-t0,1),flush=True); spp=sc.cycles.samples
        if a.threads: r.threads_mode='FIXED'; r.threads=a.threads
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('full') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('full'):
            reg=region(R,(r.resolution_x,r.resolution_y)); print(shot['id'],'moving part',reg,round(time.time()-t0,1),flush=True)
            if reg:
                pp=f'{out}/plate.png'
                if not os.path.exists(pp): R.go(1); sc.cycles.samples=spp*3; render(pp); sc.cycles.samples=spp
                plate=np.asarray(Image.open(pp).convert('RGB'),np.float32)
                if reg=='still': [os.path.exists(f'{out}/{f:04d}.png') or Image.fromarray(plate.astype(np.uint8)).save(f'{out}/{f:04d}.png',compress_level=1) for f in todo]; continue
                W,H=r.resolution_x,r.resolution_y; x0,y0,x1,y1=reg; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W,x1/W,y0/H,y1/H
                m=np.zeros((H,W),np.float32); Yv,Xv=np.mgrid[0:H,0:W]; up=H-1-Yv; F=10.
                e=lambda dist,open_:np.ones_like(m) if open_ else np.clip((dist-1.5)/F,0,1)
                m=np.minimum.reduce([e(Xv-x0,x0==0),e(x1-1-Xv,x1==W),e(up-y0,y0==0),e(y1-1-up,y1==H)])[...,None]
        for f in todo:
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); pth=f'{out}/{f:04d}.png'; R.go(f)
            if reg:
                tmp=f'{out}/tmp.png'; render(tmp); im=np.asarray(Image.open(tmp).convert('RGB'),np.float32); Image.fromarray((plate*(1-m)+im*m+.5).clip(0,255).astype(np.uint8)).save(pth+'.part.png',compress_level=1); os.replace(pth+'.part.png',pth)
            else: render(pth)
            print(shot['id'],f,round(time.time()-t,1),flush=True)
        if reg and os.path.exists(f'{out}/tmp.png'): os.remove(f'{out}/tmp.png')
if __name__=='__main__': main()
