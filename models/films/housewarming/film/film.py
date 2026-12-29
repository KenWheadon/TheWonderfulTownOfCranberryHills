"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders HOUSEWARMING. MODE: board | draft | final. The renderer is the one of Job Security (film0.py); this file builds the shots."""
import film0
from film0 import *
import shots as SH
film0.SHOTS=SH.SHOTS; QUALITY.update(test=dict(res=(384,216),spp=2),board=dict(res=(768,432),spp=8),draft=dict(res=(960,540),spp=4))
TIP_=V((0,.055,.47))
def pig(d_,fr,T,soot=False):
    """Pig Man and all his legs on the tandem. d_['bike']: M(t) the bike's matrix, dist(t) metres rolled"""
    import bike as BI, rider as RD, folk as FK, blaze as BZ
    bk=BI.Tandem(); h=FK.pig(light=True); h.sk_mouth=h.mouth; osc=lambda t,f,p=0.:math.sin(6.2832*f*t+p); M=d_['bike']['M']; dist=d_['bike']['dist']; an=lambda t:-dist(t)/.335*.42+.9
    hd=d_.get('head')
    def head(t):
        if not hd: return (0,-3,2*osc(t,.4))
        p=V(hd(t)[0]); L=M(t).inverted()@p; return (max(-80,min(80,math.degrees(math.atan2(L.x,-L.y)))),-3+(d_['nod'](t) if d_.get('nod') else 0),0)
    moving=lambda t:abs(dist(t+.05)-dist(t))>1e-4
    def pose(t): return RD.seat_pose(M(t),0,an(t),h,lean=14+1.5*osc(t,.5)*moving(t),head=head(t))
    def legs(t):
        y,z=BI.SAD[0]; f={}
        for S_ in RD.S2: sd=1 if S_=='Left' else -1; b=an(t)+(math.pi if sd>0 else 0); f[S_]=(BI.pedal(1,sd,an(t))+V((-sd*.015,-.01,.012)),46+10*math.sin(b+.6),3)
        return dict(M=M(t),hips=(0,y+.10,z+.045),pelvis=(0,0,0),feet=f,knee=.34,pole=(0,-1,.5))
    for f in fr: bk.key(f,M(T(f)),dist(T(f)),an(T(f)),stand=False)
    L=FK.pig_legs()
    for a in(RD.Rider(h,pose),RD.Rider(L,legs)): a.clk=lambda t:t; a.bake(fr)
    face(h,dict(blinks=auto_blinks('pig','g',30)),fr,d_['vo'],'g',T)
    if soot:
        for x in(h,L): BZ.soot(x,lambda t:1.,fr,T,seed=3.3)
    return h
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import house as HS, crew as CW, blaze as BZ, base, gear as G, actor as X, people as Q, opinion as OP, sets2 as S2
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); link=Q.link; A={}; B=BZ.Blaze(); R.B=B; R.A=A
    MAKE=dict(c=CW.chief,d=HS.delivery,v=OP.vendor)
    swing=HS.room(shot.get('door',0.),shot.get('burnt',0.))
    for f in fr: swing(f,T(f))
    if 'cart' in shot:
        st=HS.stand()
        for f in fr: key(st,Matrix.Translation(shot['cart'](T(f))),f)
    # ---- who is there
    for w,d in shot['who'].items():
        if w=='g': pig(dict(d,vo=vo),fr,T,d.get('soot',False)); continue
        d=dict(d); h=MAKE[w](); d.setdefault('blinks',auto_blinks(sid,w,shot['s']))
        if 'fire' in d: d['hands'],d['mx']=CW.arms(d)
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','post') if x in d}; a=X.Actor(h,d['clip'],at=d.get('at',(0,0)),yaw=d.get('yaw',0),**kw); a.d=d
        v=np.mean([a.c.sample(a.ct(x))[1][0]@np.array([0,-1,0]) for x in((0,.3,.6,.9,1.2) if 'path' in d else (0,))],0); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items():
        d=a.d; h=a.p
        a.bake(fr); face(h,d,fr,vo,w,T)
        if 'soot' in d: BZ.soot(h,d['soot'],fr,T,seed=ord(w)*.37)
        if 'fire' in d:
            for S,k in(('Right','fire'),('Left','water')):
                if S in d.get('free',()): continue
                o=CW.nozzle(k=='fire'); hs=CW.Hose(k=='fire')
                for f in fr: key(o,d['mx'](T(f),a,S),f)
                def tube(t,a=a,S=S,hs=hs,d=d): M=d['mx'](t,a,S); W=a.world(t).to_3x3(); hs.set(a.point('Spine2',a.p.port[S],t),(W@V(((1 if S=='Left' else -1)*.8,.25,-.7))).normalized(),M@V((0,.055,-.13)),(M.to_3x3()@V((0,-.35,-1))).normalized())
                B.tubes.append(tube)
                if k=='fire': B.add(lambda t,a=a,d=d:[('flame0',d['mx'](t,a,'Right')@V((0,.02,.475)),.035,.075,t*20+a.at.x*9,.9,.9)])
    noz=lambda w,k:(lambda t:(lambda M:(M@TIP_,(M.to_3x3()@V((0,0,1))).normalized()))(A[w].d['mx'](t,A[w],'Right' if k=='fire' else 'Left')))
    for i,(w,k,on,L) in enumerate(shot.get('jets',[])):
        src=noz(w,k); B.add(BZ.jet(src,on,k,L=L,seed=i*991,life=.5 if L>1.5 else .32,w=(1. if L>1.5 else .72)*(1.5 if k=='water' else 1.),rate=(46 if L>1.5 else 60)*(1.7 if k=='water' else 1)))
        if k=='fire': B.light(lambda t,src=src,L=L:(lambda q:q[0]+q[1]*L*.6+V((0,-.25,.1)))(src(t)),lambda t,on=on:120*max([1. if a_<=t<=b_+.15 else 0 for a_,b_ in on]))
    for i,(p,t0,z) in enumerate(shot.get('whoomp',[])): B.add(BZ.fwoomp(p,t0,z,seed=i*13)); B.light(lambda t,p=p:V(p)+V((0,-.8,.3)),lambda t,t0=t0,z=z:300*z*max(0,1-abs(t-t0-.2)/.4))
    for i,q in enumerate(shot.get('fires',[])):
        p,w,h_,t0=q[:4]; t1=q[4] if len(q)>4 else 99
        k_=lambda t,t0=t0,t1=t1:min(1,max(0,(t-t0)/.5))*min(1,max(0,1-(t-t1)/.6))
        B.add(BZ.flames([(p,w,h_)],k_,seed=i*5+1)); B.light(lambda t,p=p:V(p)+V((0,-.4,.8)),lambda t,k_=k_:60*k_(t))
    for i,(p,k) in enumerate(shot.get('smoke',[])): B.add(BZ.column(p,lambda t,k=k:k,4.,2.2,(.10,.55),.55,(.08,0),seed=i*17,alpha=.40,st=1.4,spread=.05))
    # ---- things they hold. A prop is (name, matrix(t,R))
    MK=dict(pillow=HS.pillow,clip=HS.clipboard,phone=S2.phone,lighter=S2.lighter)
    for n_,fn in shot.get('props',[]):
        o=MK[n_](); sc_=o.scale.x
        for f in fr: key(o,fn(T(f),R)@Matrix.Scale(sc_,4),f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.05,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0) if isinstance(cam['focus'],str) else V(cam['focus']); d_=foc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=min(d_.length,3.2); rim=d_.normalized()
    G.area(tuple(foc-rim*D_*.8+side*-.5*D_+V((0,0,.5*D_))),tuple(foc),.6*D_,(3.5 if shot.get('burnt') else 6.0)*D_*D_,(1.,.86,.70))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.transparent_max_bounces=160; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False
    cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=1; sc.world.cycles.sampling_method='NONE'; cy.use_light_tree=False; cy.use_adaptive_sampling=False; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; cy.denoising_prefilter='FAST'
    [setattr(k,'show_render',False) for o in bpy.data.objects if shot['size'] not in('Close-up','Insert') and any(q.type=='ARMATURE' for q in o.modifiers) for k in o.modifiers if k.type=='SUBSURF']
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.45 if not shot.get('burnt') else .75); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[1]; R.go=lambda f:(sc.frame_set(f),B.tick((f-1)/FPS,sc.camera)); R.N=N; R.sc=sc; R.anim=bool(shot.get('fires') or shot.get('jets') or shot.get('whoomp')); return R
film0.build=build
if __name__=='__main__': film0.main()
