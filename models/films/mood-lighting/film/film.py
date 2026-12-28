"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders MOOD LIGHTING. MODE: board | draft | final. The renderer is the one of Job Security (film0.py); this file builds the shots."""
import film0
from film0 import *
import shots as SH
film0.SHOTS=SH.SHOTS; QUALITY.update(test=dict(res=(384,216),spp=2),board=dict(res=(768,432),spp=8),draft=dict(res=(960,540),spp=4))
TIP_=V((0,.055,.47))
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import sets2 as S2, crew as CW, blaze as BZ, base, gear as G, actor as X, people as Q, toad as TD, rat as RT, uniform as U, nana as NA, snail as SN, town as TN
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); link=Q.link; A={}; B=BZ.Blaze(); R.B=B; R.A=A; place=shot['set']; night=place!='day'
    MAKE=dict(r=lambda:RT.rat(mode!='final'),t=TD.toad,o=U.office,n=NA.nana,c=CW.chief,b=CW.brenda,k=CW.kevin,h=S2.clerk,p=U.cop)
    lit=shot.get('lit'); warm=lit is not None and lit<0
    if place=='home': S2.home(1 if warm else 0,True)
    elif place=='day': TN.street()
    elif place=='night': S2.night()
    else: S2.lobby(True,back=sid=='S18')
    if place!='day': sc.render.engine='CYCLES'
    # ---- who is there
    for w,d in shot['who'].items():
        d=dict(d); h=MAKE[w](); d.setdefault('blinks',auto_blinks(sid,w,shot['s']) if not d.get('burn') else [])
        if 'fire' in d: d['hands'],d['mx']=CW.arms(d)
        if w in shot.get('tiptoe',{}):
            t0=shot['tiptoe'][w]; d.update(clip='07_01',t0=0,time=lambda t,t0=t0:.35+(max(0,t-t0)*.98/1.36)%2.18,lean=lambda t,t0=t0:(2+9*SH.S((t-t0)/.4),0))
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','post','fling') if x in d}; a=X.Actor(h,d['clip'],at=d.get('at',(0,0)),yaw=d.get('yaw',0),**kw); a.d=d
        v=np.mean([a.c.sample(a.ct(x))[1][0]@np.array([0,-1,0]) for x in((0,.3,.6,.9,1.2) if 'path' in d else (0,))],0); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items():
        d=a.d; h=a.p
        if 'point' in d:      # one straight finger
            g0=a.solve; t0,t1=d['point']; old=a._reach
            def reach(G,P_,S_,q,a=a,old=old):
                old(G,P_,S_,q)
                if S_=='Right':
                    u=SH.S((a.tw-t0)/(t1-t0))
                    if u>0:
                        for b_ in('RightHandIndex1','RightHandIndex2','RightHandIndex3'): p=a.parent[b_]; M=G[p]; G[b_]=G[b_].to_quaternion().slerp(M.to_quaternion(),u).to_matrix() if b_[-1]=='1' else G[p]; P_[b_]=P_[p]+G[p]@(a.head[b_]-a.head[p])
            a._reach=reach
        a.bake(fr); face(h,d,fr,vo,w,T)
        if 'soot' in d: BZ.soot(h,d['soot'],fr,T,seed=ord(w)*.37)
        if w=='t': TD.twinkle(h,fr,T,.55)
        if 'burn' in d: B.add(BZ.body(a,d['burn'],1.,seed=ord(w),B=B)); B.light(lambda t,a=a:a.chest(t)[0]+V((0,-.45,.25)),lambda t,d=d:75*d['burn'](t))
        if 'fire' in d:
            for S,k in(('Right','fire'),('Left','water')):
                o=CW.nozzle(k=='fire'); hs=CW.Hose(k=='fire')
                for f in fr: key(o,d['mx'](T(f),a,S),f)
                def tube(t,a=a,S=S,hs=hs,d=d): M=d['mx'](t,a,S); W=a.world(t).to_3x3(); hs.set(a.point('Spine2',a.p.port[S],t),(W@V(((1 if S=='Left' else -1)*.8,.25,-.7))).normalized(),M@V((0,.055,-.13)),(M.to_3x3()@V((0,-.35,-1))).normalized())
                B.tubes.append(tube)
                if k=='fire': B.add(lambda t,a=a,d=d:[('flame0',d['mx'](t,a,'Right')@V((0,.02,.475)),.035,.075,t*20+a.at.x*9,.9,.9)])
        if hasattr(h,'tips'):
            for q in h.tips: B.add(lambda t,a=a,q=q:[('flame%d'%(q.x>0),a.point('Head',q,t)-V((0,0,.012)),.048,.105+.02*math.sin(t*13+q.x*50),t*21+q.x*99,.9,.95)])
    noz=lambda w,k:(lambda t:(lambda M:(M@TIP_,(M.to_3x3()@V((0,0,1))).normalized()))(A[w].d['mx'](t,A[w],'Right' if k=='fire' else 'Left')))
    for i,(w,k,on,L) in enumerate(shot.get('jets',[])):
        src=noz(w,k); B.add(BZ.jet(src,on,k,L=L,seed=i*991,life=.5 if L>1.5 else .32,w=1. if L>1.5 else .72,rate=46 if L>1.5 else 60)); B.light(lambda t,src=src,L=L:(lambda q:q[0]+q[1]*L*.6+V((0,-.25,.1)))(src(t)),lambda t,on=on:120*max([1. if a_<=t<=b_+.15 else 0 for a_,b_ in on]))
    for i,(p,t0,z) in enumerate(shot.get('whoomp',[])): B.add(BZ.fwoomp(p,t0,z,seed=i*13)); B.light(lambda t,p=p:V(p)+V((0,-.8,.3)),lambda t,t0=t0,z=z:300*z*max(0,1-abs(t-t0-.2)/.4))
    for i,(p,w,h_,t0) in enumerate(shot.get('fires',[])):
        if w: B.add(BZ.flames([(p,w,h_)],lambda t,t0=t0:min(1,max(0,(t-t0)/.5)),seed=i*5+1)); B.light(lambda t,p=p:V(p)+V((0,-.4,.8)),lambda t,t0=t0:50*min(1,max(0,(t-t0)/.5)))
    if 'glow' in shot: x,y,z,e=shot['glow']; B.light(lambda t:V((x,y,z)),lambda t:e,size=.5)
    for i,(p,k) in enumerate(shot.get('smoke',[])): B.add(BZ.column(p,lambda t,k=k:k,4.,2.2,(.10,.55),.55,(.08,0),seed=i*17,alpha=.40,st=1.4,spread=.05))
    # ---- small flames, the candle, the match
    for q in shot.get('flames',[]):
        t0,t1=q['on']; pos=(lambda t,q=q:V(q['p'](t,R)) if callable(q['p']) else V(q['p'])); w_,h_=q['w'],q['h']; B.add(lambda t,pos=pos,w_=w_,h_=h_,t0=t0,t1=t1:[('flame0',pos(t)-V((0,0,.004)),w_*min(1,(t-t0)/.1),h_*min(1,(t-t0)/.1)*(1+.10*math.sin(t*11)),t*18,.9,.95)] if t0<t<t1 else [])
        is_c=q is SH.WARM; B.light(lambda t,pos=pos,is_c=is_c:pos(t)+V((0,-.04 if not is_c else -.10,.07 if not is_c else .10)),lambda t,t0=t0,t1=t1,is_c=is_c:(48. if is_c else 1.5)*(t0<t<t1),(1,.55,.20),.05 if is_c else .02)
    if 'blow' in shot:
        t0=shot['blow']['t0']; tm=lambda t:shot['props'][0][1](t,R); src=lambda t:(tm(t)@V((0,-.205,.24)),(tm(t).to_3x3()@V((0,-1,0))).normalized()); m=Q.mat('BlowF',(.10,.35,1.),.5,emit=9.); m.cycles.emission_sampling='NONE'; mm=Q.mat('BlowC',(.75,.92,1.),.5,emit=22.); mm.cycles.emission_sampling='NONE'
        for L_,r_,mt in((.50,.050,m),(.24,.022,mm)):
            o=base.lathe([(.35*r_,0),(r_,.16*L_),(.92*r_,.45*L_),(.45*r_,.82*L_),(.001,L_)],mt,24,'blow',cap=False); o.visible_shadow=False
            if mt is m:
                nt=m.node_tree; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; nt.links.new(lw.outputs['Facing'],mx.inputs[0]); nt.links.new(nt.nodes['Principled BSDF'].outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0])
            for f in fr:
                t=T(f); p,d_=src(t); M=d_.to_track_quat('Z','Y').to_matrix().to_4x4(); k=min(1,max(0,(t-t0)/.12))*(1+.07*math.sin(t*71)+.05*math.sin(t*113)); M=M@Matrix.Diagonal((max(k,.001)**.5,max(k,.001)**.5,max(k,.001),1)); M.translation=p; key(o,M,f); hide(o,t>=t0,f)
        B.light(lambda t:src(t)[0]+src(t)[1]*.3+V((0,-.12,.05)),lambda t:26.*(t>=t0),(.30,.55,1.),.10)
    if 'blue' in shot: B.light(lambda t:V(shot['blue']),lambda t:34.,(.30,.55,1.),.10)
    if shot.get('hand'):      # a hand, a match, a wick
        h=RT.rat(True); wk=SH.WK; tipo=V((-.012,-.006,.010))
        mp=lambda t:V((-.045+.055*math.sin(max(0,min(1,(t-.55)/.20))*math.pi/2),.42,.885)) if t<.80 else V((.010,.42,.885)).lerp(wk+tipo,SH.S((t-.95)/.75)) if t<2.25 else (wk+tipo).lerp(V((-.38,.48,.98)),SH.S((t-2.25)/.6))
        ax=V((.72,-.10,.45)).normalized()
        def hand(t,a): p=mp(t)-ax*.080; d_=V((.80,-.42,.10)).normalized(); e=V((.130,.43,.850)).lerp(V((.50,.60,.55)),SH.S((t-.85)/.5)); d2=V((-.80,-.42,.10)).normalized(); return dict(Right=dict(at=p-d_*.115+V((0,.012,.012)),dir=d_,palm=(.25,.1,-1),pole=(-.8,.4,-.6),grip=38),Left=dict(at=e-d2*.11+V((0,.01,.012)),dir=d2,palm=(-.2,.1,-1),pole=(.8,.4,-.6),grip=36))
        a=X.Actor(h,'77_02',t0=1.,time=.3,at=(.0,1.02),yaw=0,pin=True,z=SH.SEAT,post=SH.sit,hands=hand,look=lambda t:(wk,.5)); a.turn=0; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.bake(fr); A['x']=a
        m_=S2.match(); mb=S2.matchbook(0,big=1.5)
        for f in fr:
            t=T(f); M=ax.to_track_quat('Z','Y').to_matrix().to_4x4(); M.translation=mp(t)-ax*.060; key(m_,M@Matrix.Scale(1.5,4),f); g=a.grip('Left',t).translation; key(mb,SH.TR(V((.095,.405,.850)).lerp(V((.465,.57,.56)),SH.S((t-.85)/.5)),0,-20,0)@Matrix.Scale(1.5,4),f)
        fl=lambda t:.0 if t<.72 else 1.9*math.exp(-(t-.72)*5)+.8
        B.add(lambda t:[('flame1',mp(t)-V((0,0,.004)),.026*fl(t),.055*fl(t),t*19,.95,.95)] if .72<t<2.9 else []); B.light(lambda t:mp(t)+V((0,-.03,.05)),lambda t:3.*fl(t) if t<2.9 else 0,(1,.55,.20),.02)
        B.add(lambda t:[('flame0',wk-V((0,0,.004)),.030*min(1,(t-lit)/.35),.072*min(1,(t-lit)/.35),t*18,.9,.95)] if t>lit else []); B.light(lambda t:wk+V((0,-.10,.10)),lambda t:20.*min(1,max(0,(t-lit)/.8)),(1,.55,.20),.05)
    # ---- the snail, always somewhere behind them
    if 'snail' in shot:
        s=SN.Snail(dict(shot['snail'],blinks=[1.6])); s.bake(fr,T,[]); c=S2.crate()
        for f in fr: key(c,s.world(T(f))@Matrix.Translation((0,.20,.345)),f)
    # ---- things they hold. A prop is (name, matrix(t,R))
    import nana
    MK=dict(candle=S2.candle,book=S2.book,openbook=lambda:S2.book(True),lighter=S2.lighter,torch=S2.torch,purse=nana.purse,phone=S2.phone,key=S2.key_,mb=lambda:S2.matchbook(0,big=1.35))
    for n_,fn in shot.get('props',[]):
        o=MK[n_](); sc_=o.scale.x
        for f in fr: key(o,fn(T(f),R)@Matrix.Scale(sc_,4),f)
    # ---- his lights go round the room
    if 'spots' in shot and 't' in A or 'spots' in shot and place=='home':
        q=shot['spots']; a=A.get('t'); pw=dict(home=420,day=900,night=520,lobby=520)[place]*q['k']; bk=S2.disco((.95,.1,1.35),pw,1.,q.get('rate',15.),6. if place!='day' else 7.); off=q.get('off'); bk(fr,T,(lambda t:a.mouth(t)+V((0,-.12,.10))) if a else None,(lambda t:1-SH.S((t-off[0])/(off[1]-off[0]))) if off else None)
    if shot.get('cops'):
        for i,(c_,x) in enumerate((((1,.03,.02),1.5),((.05,.15,1),2.9))):
            l=bpy.data.lights.new('cop','POINT'); l.color=c_; l.shadow_soft_size=.12; o=link(bpy.data.objects.new('cop',l)); o.location=(x,3.4,1.9); l2=bpy.data.lights.new('cop2','AREA'); l2.size=.8; l2.color=c_; o2=link(bpy.data.objects.new('cop2',l2)); o2.location=(2.2,1.95,1.7); o2.rotation_euler=(V((-.5,-.6,.9))-o2.location).to_track_quat('-Z','Y').to_euler(); o2.visible_camera=False
            for f in fr: u=max(0,math.sin((T(f)*1.7+i*.5)*2*math.pi))**.6; l.energy=260*u; l2.energy=46*u; l.keyframe_insert('energy',frame=f); l2.keyframe_insert('energy',frame=f)
        G.area((1.2,.4,2.5),(2.15,2.0,1.4),.8,70,(1,.80,.60))
    if shot.get('gold'): G.area((-.42,.25,1.05),(-.25,-.8,1.5),.5,44,(1,.76,.36))
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.05,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0) if isinstance(cam['focus'],str) else V(cam['focus']); d_=foc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=min(d_.length,3.2); rim=d_.normalized()
    if place=='day': k=shot.get('key',2.); G.area(tuple(foc-rim*D_+side*-.50*D_+V((0,0,.28*D_))),tuple(foc),.55*D_,11*k*D_*D_,(1,.92,.80)); G.area(tuple(foc+rim*.55*max(.6,D_)+side*.5*D_+V((0,0,.55*D_))),tuple(foc),.4*D_,8*k*D_*D_,(1.,.93,.82))
    elif place=='night': G.area(tuple(foc-rim*D_*.8+side*.6*D_+V((0,0,.6*D_))),tuple(foc),.6*D_,7*D_*D_,(.62,.72,1.)); G.area(tuple(foc+rim*.6*D_+side*-.6*D_+V((0,0,.5*D_))),tuple(foc),.4*D_,8*D_*D_,(1,.40,.42))
    elif place=='home' and warm: G.area(tuple(foc-rim*D_*.8+side*.4*D_+V((0,0,.5*D_))),tuple(foc),.7*D_,8.*D_*D_,(1,.70,.42)); G.area((0,.3,2.5),(0,.5,0),1.6,34,(1,.64,.34)); G.area((0,-1.8,2.2),(0,2.2,1.3),1.2,30,(1,.64,.34))
    elif place=='home': G.area(tuple(foc-rim*D_*.8+side*-.5*D_+V((0,0,.5*D_))),tuple(foc),.6*D_,(6.5 if not shot.get('hand') else 1.5)*D_*D_,(.72,.80,1.))
    else: G.area(tuple(foc-rim*D_*.8+side*.5*D_+V((0,0,.45*D_))),tuple(foc),.6*D_,5.5*D_*D_,(1,.86,.68))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.transparent_max_bounces=160; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False
    cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=1; sc.world.cycles.sampling_method='NONE'; cy.use_light_tree=False; cy.use_adaptive_sampling=False; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; cy.denoising_prefilter='FAST'
    [setattr(k,'show_render',False) for o in bpy.data.objects if shot['size'] not in('Close-up','Insert') and any(q.type=='ARMATURE' for q in o.modifiers) for k in o.modifiers if k.type=='SUBSURF']
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',dict(day=.12,home=.6 if warm else .5,night=.40,lobby=.38)[place]); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[1]; R.go=lambda f:(sc.frame_set(f),B.tick((f-1)/FPS,sc.camera)); R.N=N; R.sc=sc; R.anim=bool('spots' in shot or shot.get('flames') or shot.get('cops') or shot.get('hand')); return R
film0.build=build
if __name__=='__main__': film0.main()
