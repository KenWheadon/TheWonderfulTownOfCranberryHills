"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders NO STANDING. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=6),'final':dict(res=(1920,1080),spp=64)}
from shots import SHOTS
import shots as SH, run as RU
from motion import curve, smooth
from film_court import chewing
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items():
            if c: val[k]=val.get(k,0)+curve(c,t)
        if who=='d':
            q=chewing(a,t)*(1-min(1,loud*1.5)); val['chewL'],val['chewR']=max(0,q),max(0,-q); val['aa']*=.85; val['lidA']=2*bl if bl<.5 else 2-2*bl; val['lidB']=0 if bl<.5 else 2*bl-1; val['shock']=val.get('shock',0)*(1-bl); val['belly']=a.get('belly',0); val['eyes_left']=max(0,.25*math.sin(t*.9+1)); val['eyes_right']=max(0,-.25*math.sin(t*.9+1))
        else: val['blink']=min(1,bl)*(1-min(1,val.get('wince',0)))
        if who=='e': val['aa']=min(val['aa'],.8); val['swell']=val.get('swell',0)*(1+.10*math.sin(t*75))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Cam: pass
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import court as CO, bank as BK, moth, gown, troupe as TR, eel as EE, food as FD, base, gear as G, actor as X, props as K, people as Q, folk as FK, street as ST, bike as BI, rider as RD
    K._c.clear(); FD.reset(); base.reset(); BK.IMG[0]=None; sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); set_=shot['set']; TICK=[]; R=Cam(); R.tick=TICK
    link=Q.link; new=lambda n,me=None:link(bpy.data.objects.new(n,me))
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    # ---- places
    if set_=='court':
        S=CO.build(dict(witness=False,nocarpet=True)); k=shot.get('carpet',{})
        if k!=0 and 'carpet' in shot or 'carpet' not in shot: r=RU.Runner([(0,3.1,0),(0,-5.15,0)],.62,scroll=k.get('scroll'),rip=k.get('rip'),flip=1); TICK.append(r) if r.moves else None
        if shot.get('witness'):      # the back seat, sworn in
            t=BI.Tandem(); sd=[o for o in bpy.data.objects if o.name.startswith('saddle')][1]; me=bpy.data.meshes.new_from_object(sd); 
            for o in [t.root]+list(t.root.children_recursive): o.hide_render=True
            y,z=BI.SAD[1]; o=new('witness',me); C=CO.STAND+V((0,-.02,1.36)); o.matrix_world=Matrix.Translation(C)@Matrix.Rotation(-.30,4,'X')@Matrix.Scale(1.45,4)@Matrix.Translation((0,-y,-z)); ch=Q.mat('ChromeS',(.75,.76,.78),.18,1.); base.tube([tuple(C+V((0,.02,-.03))),tuple(C+V((0,.05,-.72)))],.017,ch,14)
            for x in(-.07,.07): base.tube([tuple(C+V((x+.026*math.cos(q*.9),.10+.026*math.sin(q*.9),-.115+.0034*q))) for q in range(26)],.0042,ch,6)
    elif set_=='bank':
        BK.hall(); BK.hall_light(); dk=BK.door(0); [dk(f,1.) for f in fr]; pl=shot.get('pull'); c=shot.get('c'); B=[p for p in RU.BANK]
        if 'alarm' in shot:
            l=G.area((BK.X0+.6,0,4.4),(-3.,0,1.2),2.2,0,(1.,.06,.03)).data
            for f in fr: t=T(f); l.energy=(260 if t>=shot['alarm'] else 0)*(.35+.65*(.5+.5*math.sin((shot['clk']+t)*6*math.pi))); l.keyframe_insert('energy',frame=f)
        if not pl and not shot.get('corner'): r=RU.Runner(B,.5)
    else:
        BK.street(); BK.daylight(q_['res'],q_['spp']); k=shot['street']; r=RU.Runner([(-70,1.75,BK.WALK),(-3.2,1.75,BK.WALK),(-1.4,2.0,BK.WALK),(-.35,2.9,BK.WALK),(0,4.2,BK.WALK),(0,5.75,BK.WALK)],.62,.08,scroll=k['scroll'],rip=k['rip'],flip=1,amp=.16,wave=1.6); TICK.append(r) if r.moves else None; box=Q.prim('box',V((0,5.62,.9)),(1.9,.03,1.75),Q.mat('Gap',(.02,.015,.012),.8),bevel=0)
        for o in bpy.data.objects: 
            if o.name.lower().startswith('door'): o.hide_render=True
        if k['rip']:
            for i,(t0,v,h,kk) in enumerate(((-.15,8.5,.35,1.7),(.55,7.6,.55,1.5))):
                o=CO.cone((0,0,0),0,kk*1.3); 
                for f in fr:
                    t=T(f)-t0; u=-9.+v*t; q=(u if u<-2.2 else min(0,-2.2+(u+2.2)*.55)); y=1.75 if u<-2.2 else 1.75+max(0,(u+2.2))*.9; key(o,Matrix.Translation((q,min(y,9),BK.WALK+.28+h*abs(math.sin(t*6+i))))@Matrix.Rotation(-t*7-i,4,'Y')@Matrix.Rotation(.5+i,4,'X')@Matrix.Translation((0,0,-.3)),f,kk*1.3); hide(o,y<5.6,f)
    # ---- people
    A={}; MK=dict(d=lambda d:moth.dennis(mode!='final'),j=lambda d:gown.judge(),p=lambda d:gown.prosecutor(),c=lambda d:gown.clown(),t=lambda d:TR.teller(),e=lambda d:EE.eel())
    for w in 'cdjpte':
        if w not in shot: continue
        d=shot[w]; h=MK[w](d); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling') if x in d}
        if 'along' in d:             # standing still on a moving carpet
            al=d['along']; W0=V((0,0,0))
            def fl(t,al=al): x,y,_=RU.bank_at(al(t)); return V((x,y,0)),Quaternion()
            kw['fling']=fl
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    if 'q' in shot:                  # the pig man on his tandem, all four feet on the pedals
        d=shot['q']; d.setdefault('blinks',auto_blinks(shot['id'],'q',shot['s'])); bk=BI.Tandem(); h=FK.pig(light=mode!='final'); h.sk_mouth=h.mouth; ang=.9; yaw=math.radians(d['yaw']); osc=lambda t,f,p=0.:math.sin(6.2832*f*t+p); dist=lambda t:0.
        if shot.get('witness') or shot['set']=='bank' or (shot['set']=='court' and shot['id']>'S38'):   # the back seat has been called away
            o=[o for o in bpy.data.objects if o.name.startswith('saddle')][1]; o.hide_render=True
        def M(t):
            if 'along' in d: x,y,a=RU.bank_at(d['along'](t)); B_=Matrix.Translation((x,y,.015))@Matrix.Rotation(a+math.pi/2,4,'Z')
            else: s=d['slip'](t) if 'slip' in d else (0,0,0); B_=Matrix.Translation((d['at'][0]+s[0],d['at'][1]+s[1],.012+s[2]))@Matrix.Rotation(yaw,4,'Z')
            if 'tip' in d: u=d['tip'](t); B_=B_@Matrix.Translation((.05,0,0))@Matrix.Rotation(u,4,'Y')@Matrix.Translation((-.05,0,.10*math.sin(min(1.3,abs(u)))*0))
            return B_@Matrix.Rotation(math.radians(-2.),4,'Y') if 'tip' not in d else B_
        for f in fr: t=T(f); bk.key(f,M(t),(t*5 if d.get('spin') else 0),ang,stand='tip' not in d)
        def pose(t):
            p=RD.seat_pose(M(t),0,ang,h,lean=12+.8*osc(t,.28),head=(0,-3+.8*osc(t,.33),1.5*osc(t,.21)),look=d['look'](t) if d.get('look') else None)
            if shot.get('held')=='q':
                R3=M(t).to_3x3(); hd=RD.S2; f=lambda v:M(t)@V(v); p['hands']=dict(p['hands']); p['hands']['Right']=dict(at=f((-.17,-.62,1.30+.01*osc(t,.4))),dir=R3@V((.25,-.55,.8)),palm=R3@V((.2,-.1,1)),grip=26,pole=R3@V((-.8,.2,-.8)))
            return p
        a=RD.Rider(h,pose); a.d=d; A['q']=a; lg=FK.pig_legs()
        def legs(t):
            y,z=BI.SAD[0]; f={}
            for S_ in RD.S2: sd=1 if S_=='Left' else -1; b=ang+(math.pi if sd>0 else 0); f[S_]=(BI.pedal(1,sd,ang)+V((-sd*.015,-.01,.012)),46+10*math.sin(b+.6),3)
            return dict(M=M(t),hips=(0,y+.10,z+.045),pelvis=(0,0,0),feet=f,knee=.34,pole=(0,-1,.5))
        RD.Rider(lg,legs).bake(fr)
        if d.get('card'):
            import setpieces as SP
            pc=Q.mat('Card',(.88,.85,.76),.6); b=Q.prim('box',V((0,-1.105,.93)),(.30,.006,.12),pc,bevel=.002); tx=SP.text('EXHIBIT A',(0,-1.1095,.93),.052,Q.mat('InkB',(.02,.02,.025),.6),(90,0,0),.0006); bpy.context.view_layer.update()
            for o in(b,tx): m=o.matrix_world.copy(); o.parent=bk.root; o.matrix_parent_inverse=Matrix(); o.matrix_basis=m
    for w,a in A.items():
        if w=='j' and a.d.get('hidden'):     # all that can be seen of the judge is a hand with a gavel, and some wig
            a.k['fling']=lambda t:(V((-.62,-.28,-.60)),Quaternion()); g0=a.k['hands']; up=lambda t:smooth((t-.45)/.5)
            def hh(t,a_): o=g0(t,a_); o={'Right':o['Right']}; o['Right']['at']=V((-.52,3.86,1.02+.50*up(t)))+V((0,0,.12*g0.lift(t))); return o
            hh.lift=g0.lift; a.k['hands']=hh; a._memo.clear()
        a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(shot['id'],w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
    if 'd' in A:
        a=A['d']; wing=a.d.get('wing',lambda t:(.92+.02*math.sin(t*2),0))
        for f in fr:
            for sx,M_ in a.p.wings.at(a,T(f),*wing(T(f))).items(): key(a.p.wings.o[sx],M_,f)
    c=A.get('c')
    if c and not shot.get('nobag'):
        bag=new('bag',ST.bag_mesh()); puff=new('puff',ST.puff_mesh(3))
        for f in fr:
            t=T(f); W=c.world(t).to_3x3(); fw=W@V((0,-1,0)); g=c.grip('Left',t).translation; key(bag,basis(W@V((1,0,0)),V((0,0,1))-fw*.12,g+fw*.015+V((0,0,.035))-(W@V((1,0,0)))*.05),f,1.05)
            GR,PR_=c.solve(t); M_=c.world(t); tp=lambda b:M_@(PR_[b]+GR[b]@(c.tail[b]-c.head[b])); a_=tp('RightHandIndex3'); e=c.mouth(t); key(puff,basis((e-a_).normalized()+V((0,0,.6))+fw*.5,fw,a_+fw*.016+V((0,0,.014))+(e-a_).normalized()*.022),f,1.5); hide(puff,any(x-.48<t<x+.02 for x in c.d['te']),f)
    if c and shot.get('corner'):       # the end of the carpet, held up by one corner
        def path(t):
            L=c.grip('Left',t).translation; n=150; o=[]
            for i in range(n):
                q=5.2*(i/(n-1)); x,y=L.x-.02-q,L.y+(-1.10-L.y)*smooth(q/1.1); z=L.z+.07-.10*smooth(q/.1)-(L.z-.03)*smooth((q-.02)/.62); o.append((x,y,max(.004,z)))
            return o
        r=RU.Runner(path,.5,side=(0,1,0),wide=lambda q:.16+.84*np.clip(q/.75,0,1)**.8,rip=None); TICK.append(r); RU.Runner([p for p in B[:4]]+[(-3.4,-1.10,0),(-5.2+.4,-1.10,0)][:1],.5)
    if c and shot.get('pull'):
        G0=shot['pull']
        def path(t,g=G0):
            m=(c.grip('Left',t).translation+c.grip('Right',t).translation)/2; n=170; o=[(m.x+.30,m.y,.03),(m.x+.24,m.y,.25*m.z),(m.x+.13,m.y,.72*m.z)]
            for i in range(n):
                q=(BPL)*(i/(n-1)); x=m.x-q; y=np.interp(-x,[3.4,4.4,5.4,6.8,9],[-1.10,-1.0,-.72,-.46,-.45]) if -x>3.4 else -1.10; tight=max(0,g['rip'](t)); z=m.z*(1-smooth(q/(.75+.5*tight)))+.004; o.append((x,float(y),float(z)))
            return o
        BPL=8.3; r=RU.Runner(path,.5,scroll=G0['met'],rip=lambda t:.8*G0['rip'](t),side=(0,1,0),flip=-1,wide=lambda q:.62+.38*np.clip((q-.6)/.7,0,1)); TICK.append(r)
    if 'heap' in shot:
        k=shot['heap']; RU.pile((.62,-1.35),.5,1.0) if isinstance(k,float) else RU.pile(k[:2],.5,k[2])
    if 'j' in A and shot.get('held')!='j' and not shot.get('after'):
        a=A['j']; g=CO.gavel(); lf=getattr(a.d['hands'],'lift',None)
        for f in fr:
            t=T(f); M_=a.grip('Right',t)
            if lf: u=lf(t); d=V((.08,-1,.05+1.0*u)).normalized(); up=V((0,0,1)); key(g,basis(d.cross(up),up-d*up.dot(d),M_.translation+d*.235),f)
            else: Z=M_.to_3x3().col[2]; Y_=M_.to_3x3().col[1]; key(g,basis(Z.cross(-Y_),-Y_,M_.translation+Z*.16)@Matrix.Rotation(0,4,'X'),f)
    # ---- burgers
    if 'stack' in shot:
        t0,t1=shot['stack']; o=FD.burger(); sl=lambda t:.42-.52*smooth((t-t0)/(t1-t0)); e=A['e']
        for f in fr: key(o,Matrix.Translation((0,sl(T(f)),BK.CT))@Matrix.Rotation(.2,4,'Z'),f,1.3)
        def th(t,a): y=sl(t); u=smooth((t-t1-.15)/.4); return {'Right':dict(at=V((-.03-.10*u,y+.215+.20*u,BK.CT+.075)),dir=V((.12,-1,-.12)),palm=V((0,-.2,-1)),pole=V((-.8,.4,-.5)),grip=10,w=1),'Left':dict(at=V((.24,.36,BK.CT+.05)),dir=V((-.5,-1,-.1)),palm=V((0,0,-1)),pole=V((.8,.4,-.5)),grip=8,w=1)}
        e.k['hands']=th; e._memo.clear(); e.bake(fr)
    if 'held' in shot:
        a=A[shot['held']]; o=FD.burger(); H=shot.get('heldside','Right')+'Hand'
        for f in fr:
            t=T(f); G_,P_=a.solve(t); W=a.world(t); pal=W@(P_[H]+G_[H]@((a.head[H+'Middle1']-a.head[H])*1.0+a.palm(H[:-4])*.030)); up=(W.to_3x3()@(G_[H]@a.palm(H[:-4]))).normalized(); up=(up+V((0,0,1.2))).normalized(); key(o,basis((math.cos(.5+t*.2),math.sin(.5+t*.2),0),up,pal),f,1.12)
    # ---- the explosion and what is left of lunch
    KIND=dict(burger=26,cloth=12,leaf=22,drop=10,cheese=8,button=4,shred=14)
    if 'boom' in shot:
        t0=shot['boom']; ce=V((0,.75,1.5)); A['e'].show(t0,fr); FD.flash(fr,T,t0,ce+V((-.3,-.6,.4)),2600); FD.puff(fr,T,t0,ce,1.05,12,1,(.80,.90,.90),life=.95); FD.debris(fr,T,t0,ce+V((0,-.2,.1)),dict(cloth=36,drop=50,shell=6,button=6,bill=8),1,(2.,7.),1.2,spread=.22,big=1.25,cone=((0,-1,.6),.9)); FD.debris(fr,T,t0+.02,ce+V((0,-.3,.0)),dict(burger=30,cheese=8,leaf=16),2,(2.5,6.),1.6,spread=.18,big=1.2,cone=((0,-1,.7),1.))
    if 'after' in shot: FD.debris(fr,T,-9,(-.2,-1.2,1.6),KIND,2,(1.,4.6),.8,spread=.4,big=1.2); FD.debris(fr,T,-9,(-1.6,-1.9,1.6),dict(burger=10,leaf=12,shred=10,cheese=4),7,(.6,2.6),.8,spread=.4,big=1.2)
    for i,w in enumerate(shot.get('hats',[])):
        a=A[w]; o=FD.burger(); tp=a.p.sk['top']+(-.012 if w=='j' else .002)
        for f in fr: p=a.point('Head',V((.02,a.p.sk['y']+.01,tp)),T(f)); G_=a.solve(T(f))[0]['Head']; key(o,Matrix.Translation(p)@(a.world(T(f)).to_3x3()@G_@Matrix.Rotation(.12,3,'Y')).to_4x4(),f,1.15)
    if 'ticket' in shot:
        a=A['p']; o=Q.prim('box',V((0,0,0)),(.13,.20,.012),Q.mat('Pad',(.90,.82,.30),.6),bevel=.002)
        for f in fr: M_=a.grip('Right',T(f)); key(o,Matrix.Translation(M_.translation+V((0,0,.03)))@Matrix.Rotation(math.radians(a.d['yaw']),4,'Z')@Matrix.Rotation(1.0,4,'X'),f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=new('Cam',cd); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); cv=lambda v,t:V(curve(v,t)) if mv(v) else V(v); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam); f0=None
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((0,0,0))
        if 'shake' in cam: wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): G.area(*l)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    dim=set_=='court' and shot['id'] not in('S01','S19','S50','S53','S55')      # courtroom shots with no window in view
    if mode=='draft' and dim: b=sc.world.node_tree.nodes['Background']; b.inputs[0].default_value=(.45,.275,.175,1); b.inputs[1].default_value=1.
    if mode=='draft' and (set_=='bank' or dim): cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces=1; cy.ao_bounces_render=1      # second bounces come from the ambient estimate: a third faster, looks the same
    if mode=='draft' and (set_=='bank' or dim) and sc.world: sc.world.light_settings.distance=3.
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and bool(shot.get('blur')); r.motion_blur_shutter=.35; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.1 if set_=='street' else .35); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def tick(f):
        sc.frame_set(f); [x.tick(sc,T(f)) if hasattr(x,'cam') else x.tick(T(f)) for x in TICK]
        if set_=='bank' and ('clk' in shot or not R.shown): BK.show(shot['clk']+T(f) if 'clk' in shot else shot.get('still',-12)); R.shown=True
    R.shown=False; R.go=tick; R.N=N; R.sc=sc; R.anim='clk' in shot or 'alarm' in shot; return R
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
        if a.shot and shot['id'] not in a.shot.split(',') or shot['set']=='card': continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None; out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        todo=fr or [f for f in range(1,N+1) if a.region or not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        R=build(shot,a.mode,fr); sc=R.sc; r=sc.render; print('built',shot['id'],round(time.time()-t0,1),flush=True); spp=sc.cycles.samples
        if a.threads: r.threads_mode='FIXED'; r.threads=a.threads
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('blur') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('blur'):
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
