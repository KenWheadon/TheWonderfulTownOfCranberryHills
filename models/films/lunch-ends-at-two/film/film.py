"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders LUNCH ENDS AT TWO. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=6),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
O_ROT=0
from shots import SHOTS, ev
from motion import smooth; S=smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.); L=[]
    while t<s: L.append(t); t+=r.uniform(1.8,3.6)
    return L
def key(o,M,f):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,k
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def blinkv(a,t): return min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
def speech(a,vo,who,t,gain=1.1,jaw=.5):
    v,loud=lips.mouth(vo,t,who); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],jaw*loud*(1-cl)*(1-.7*v['oo']))
    for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)*((1-.6*min(1,loud*1.4)) if k in('smile','frown','gape') else 1)
    for c0,c1 in a.get('chew',[]):
        if c0<=t<=c1: u=max(0,math.sin((t-c0)*2*math.pi*2.2)); val['aa']=max(val['aa'],.34*u); val['mm']=max(val['mm'],.8*(1-u)); val['oo']=max(val['oo'],.3*math.sin((t-c0)*7)**2)
    return val,loud
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); val,_=speech(a,vo,who,t,1.15 if who in 'me' else 1.1,.75 if who in 'me' else .5); val['blink']=max(blinkv(a,t),val.get('blink',0))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Cam: pass
def hide(o,on,f):
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def make(w):
    import noon as NN, eel as EE, cust as CU
    if w=='n': return NN.man()
    if w=='d': return NN.doreen()
    if w=='e': return EE.eel()
    return CU.MAKE['t']()
def pig(d_,fr,T):
    """Pig Man and all his legs, outside on the road"""
    import bike as BI, rider as RD, folk as FK
    bk=BI.Tandem(); h=FK.pig(light=True); h.sk_mouth=h.mouth; osc=lambda t,f,p=0.:math.sin(6.2832*f*t+p); v=d_['v']; dist=lambda t:v*t; an=lambda t:-dist(t)/.335*.42+.9
    def M(t):
        B=Matrix.Translation((d_['x0']+v*t,d_['y'],-.14))@Matrix.Rotation(math.radians(90 if v>=0 else -90),4,'Z')
        return B@Matrix.Rotation(d_.get('tip',.035*math.sin(t*3.1)),4,'Y')
    def pose(t): return RD.seat_pose(M(t),0,an(t),h,lean=14+1.5*osc(t,.5),head=(0,-3,2*osc(t,.4)))
    def legs(t):
        y,z=BI.SAD[0]; f={}
        for S_ in RD.S2: sd=1 if S_=='Left' else -1; b=an(t)+(math.pi if sd>0 else 0); f[S_]=(BI.pedal(1,sd,an(t))+V((-sd*.015,-.01,.012)),46+10*math.sin(b+.6),3)
        return dict(M=M(t),hips=(0,y+.10,z+.045),pelvis=(0,0,0),feet=f,knee=.34,pole=(0,-1,.5))
    for f in fr: bk.key(f,M(T(f)),dist(T(f)),an(T(f)),stand=False)
    for a in(RD.Rider(h,pose),RD.Rider(FK.pig_legs(),legs)): a.clk=T.w; a.bake(fr)
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import base, room as RM, noon as NN, diner as D, gear as G, actor as X, slime as SL, people as Q
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); raw=lambda f:(f-1)/FPS; W_=shot.get('warp') or (lambda t:t); T=lambda f:W_(raw(f)); T.w=W_; free=shot.get('free',''); vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); foc={}; A=R.A={}; R.tick=[]
    Q._cur=sid; RO=R.room=RM.build(shot['view']); M=RO.M
    wide=lambda w:(raw if w in free else T)
    # ---- what turns, opens and rings
    for f in fr:
        RO.fan.rotation_euler=(0,0,shot.get('fan',5.)*(T(f)+3.)); RO.fan.keyframe_insert('rotation_euler',frame=f)
        if shot.get('door'): RO.door.rotation_euler=(0,0,-math.radians(82)*shot['door'](T(f))); RO.door.keyframe_insert('rotation_euler',frame=f)
        if shot.get('ding'): RO.bell.location.z=.050-.005*max(0,1-abs(T(f)-shot['ding'])/.10); RO.bell.keyframe_insert('location',frame=f)
    
    if shot['view']!='W': fl=NN.Flip((0,D.YK+.10,2.40)); fl.show(shot.get('flip',[(0,'200')]),fr,T)
    # ---- the cast
    for w,d_ in shot.get('who',{}).items():
        Tw=wide(w)
        if w=='g': pig(d_,fr,T); continue
        d_.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=make(w); kw={x:d_[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','plant') if d_.get(x) is not None}
        if d_.get('sit'): kw['post']=SH.sit; kw['floor']=False
        if isinstance(kw.get('lean'),list): kw['lean']=(lambda k:lambda t:(ev(k,t)[0]+.7*math.sin(t*1.7),ev(k,t)[1]))(kw['lean'])
        if w=='n' and d_.get('shake'): kw['lean']=(lambda g,s_:lambda t:(g(t)[0]+.45*ev(s_,t)*math.sin(t*61),g(t)[1]+.45*ev(s_,t)*math.sin(t*71+1)))(kw['lean'],d_['shake'])
        a=X.Actor(h,d_['clip'],at=d_.get('at',(0,0)),yaw=d_.get('yaw',0),**kw); v=a.c.sample(a.ct(d_.get('t_face',0)))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.d=d_; A[w]=a; a.headm=(lambda a:lambda t:SL.headm(a,t))(a); a.clk=(lambda t:t) if w in free else W_
        if w=='n': a.noon=NN.Noon(h,h.eo)
    for w,a in A.items():
        d_=a.d; h=a.p; Tw=wide(w); a.bake(fr); foc[w]={f:a.mouth(Tw(f)) for f in fr}
        if w=='n':
            foc[w]={f:a.headm(Tw(f))@(a.noon.c+V((0,-.06,0))) for f in fr}
            for f in fr:
                t=Tw(f); val,loud=speech(a.d,vo,'n',t,1.05,.62); b=max(blinkv(d_,t),0); lid=ev(d_.get('lid',.3),t); k=ev(d_.get('shake',0),t); e=ev(d_.get('eyes',(0,0)),t)
                a.noon.pose(f,a.headm(t),ev(d_['mins'],t),look=e,lid=lid+(1.02-lid)*min(1,b),low=ev(d_.get('low',.3),t),brow=ev(d_.get('brow',0),t),by=ev(d_.get('by',0),t),val=val,hat=ev(d_.get('hat',(0,0)),t),door=ev(d_.get('door',0),t),bird=ev(d_.get('bird',0),t),beak=ev(d_.get('beak',0),t),bturn=d_.get('bturn',0),spring=ev(d_.get('spring',0),t),t=t,hand=(k*.5*math.sin(t*67),k*.4*math.sin(t*59+2)))
            R.noon=a.noon
        else: face(h,d_,fr,vo,w,Tw)
        if w=='d':
            B=[NN.Bee(i) for i in range(7)]
            for f in fr: c=a.headm(Tw(f))@h.hivec; [b.key(f,c,Tw(f)+3) for b in B]
        for hnd,what in d_.get('hold',{}).items():
            o=PROPS[what](R)
            for f in fr: key(o,a.grip(hnd,Tw(f))@Matrix.Scale(1.15,4),f)
        if w=='p':
            g=d_['pie']; x,y=SH.XP,.20; o=D.plate(.125); o.location=(x,y,SH.Z0); 
            if callable(g):
                L={}
                for f in fr:
                    v=round(g(T(f)),2)
                    if v not in L: L[v]=base.empty('pie',(x,y,SH.Z0+.006),-90); L[v].scale=(1.15,)*3; NN.pie(L[v],v)
                for f in fr:
                    for v,e in L.items(): hide(e,round(g(T(f)),2)==v,f)
            else: e=base.empty('pie',(x,y,SH.Z0+.006),-90); e.scale=(1.15,)*3; NN.pie(e,g)
            r_=random.Random(3); cr=Q.mat('Crust',(.62,.36,.12),.7); [setattr(Q.prim('sph',V((x+r_.uniform(-.09,.09),y+r_.uniform(-.08,.08),SH.Z0+.012)),(.006,.005,.004),cr,seg=6),'name','cr') for _ in range(18)]
            if not any(k_=='cup' for k_,*_ in shot.get('props',[])): PROPS['cup'](R).location=(x+.21,.10,SH.Z0)
        if w=='e':
            o=PROPS['bottle'](R)
            for f in fr: key(o,SH.bottleM(T(f),1. if d_.get('bottle') else 0.),f)
            if not shot.get('noplate'): PROPS['eplate'](R).location=(SH.XE+.02,.07,SH.Z0)
    # ---- food and other things
    st=NN.steam() if shot.get('steam') is not None else None; bowlM={}
    for k_,fn,o_ in shot.get('props',[]):
        if k_ not in PROPS: continue
        o=PROPS[k_](R); first=None; mv_=False; Tp=raw if o_.get('raw') else T
        for f in fr:
            t=Tp(f); m=fn(t,R)
            if k_=='bowl': bowlM[f]=m
            if first is None: first=m.copy(); key(o,m,f)
            elif m!=first or mv_:
                if not mv_ and f>fr[0]: key(o,first,f-1)
                mv_=True; key(o,m,f)
            if 'on' in o_ or 'off' in o_: hide(o,o_.get('on',-9)<=t<o_.get('off',99),f)
    if st:
        if bowlM:
            for f in fr: st.e.location=bowlM[f].translation+V((0,0,.055)); st.e.keyframe_insert('location',frame=f)
        R.tick.append(lambda t:st.upd(t if shot['steam'] else 1.))
    if shot.get('dh'): doreen_hands(R,shot,fr,T,bowlM)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',cd); sc.collection.objects.link(o); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.01; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or not isinstance(cam['lens'],(int,float)))
    def fpt(f):
        q=cam['focus']; return foc[q][f if not R.locked else fr[len(fr)//2]] if isinstance(q,str) else V(q)
    for f in fr:
        t=raw(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t); cd.dof.focus_distance=max(.03,(fpt(f)-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    ff=fr[len(fr)//2]; c0=cv(cam['at'],raw(ff)); fc=fpt(ff); d_=fc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=max(.35,min(2.2,d_.length)); k=shot.get('key',.75); d_=d_.normalized()
    G.area(tuple(fc-d_*.75*D_+side*-.75*D_+V((0,0,.60*D_))),tuple(fc),.55*D_,10*k*D_*D_,(1.,.84,.62)); G.area(tuple(fc+d_*.6*D_+side*.6*D_+V((0,0,.6*D_))),tuple(fc),.4*D_,7*k*D_*D_,(1.,.74,.44))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.light_sampling_threshold=.05; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'; cy.denoising_quality='FAST'
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.2); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f):
        sc.frame_set(f)
        for k_ in R.tick: k_(max(0,T(f)))
    R.go=go; R.N=N; R.sc=sc; R.anim=False; return R
def doreen_hands(R,shot,fr,T,bowlM):
    """only her forearms: she stands outside the picture with the bowl"""
    import actor as X, noon as NN
    h=NN.doreen(); d=SH.dor(0); g=lambda sx:(lambda t,a:dict(at=SH.BM(t)@V((sx*.118,-.105,.045)),dir=V((-sx*.16,1,.0)),palm=V((-sx,.05,.1)),pole=V((sx*.6,-.3,-.7)),grip=12,w=1.))
    a=X.Actor(h,'77_02',t0=1.,time=.3,at=(0,-.56),yaw=180,pin=True,lean=lambda t:(8+12*S((t-1.)/.8)*(1-S((t-2.7)/.8)),0),look=lambda t:(V((0,.8,1.5)),.8),hands=lambda t,a:{'Right':g(1)(t,a),'Left':g(-1)(t,a)}); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.clk=T.w; a.bake(fr); face(h,dict(d,blinks=[2.]),fr,[],'d',T)
    import slime as SL
    B=[NN.Bee(i) for i in range(4)]
    for f in fr: [b.key(f,SL.headm(a,T(f))@h.hivec,T(f)+3) for b in B]
def _props():
    import base, diner as D, noon as NN, people as Q
    from base import lathe, box, empty
    def q(e): e.rotation_mode='QUATERNION'; return e
    def rootd(fn):
        def go(R): e=q(empty('prop')); fn(e,R); return e
        return go
    def cup(e,R):
        w=Q.mat('WhiteC',(.80,.79,.76),.2,Coat_Weight=.6); lathe([(0,0),(.034,0),(.040,.006),(.043,.088),(.039,.088),(.036,.012),(0,.010)],w,28,'cup',e,False); lathe([(0,.070),(.0378,.070)],Q.mat('CoffeeS',(.035,.012,.005),.05,Coat_Weight=1.),28,'cf',e,False); base.tube([(.040,0,.072),(.062,0,.066),(.066,0,.045),(.056,0,.026),(.038,0,.022)],.0055,w,8,'hd',e)
    def pot(e,R):
        gl=Q.mat('CoffeeG',(.05,.018,.008),.03,Coat_Weight=1.); lathe([(0,0),(.070,0),(.084,.03),(.082,.075),(.052,.125),(.055,.14),(0,.14)],gl,32,'pot',e,False); lathe([(.053,.128),(.060,.142),(.050,.150),(0,.152)],Q.mat('PotH',(.75,.18,.02),.4),32,'lid',e,False); base.tube([(-.050,0,.135),(-.105,0,.125),(-.112,0,.07),(-.080,0,.03)],.009,Q.mat('PotH',(.75,.18,.02),.4),10,'h',e)
    def eplate(e,R):
        import food as FD; D.plate(.125).parent=e
        try: b=FD.burger(); b.parent=e; b.location.z=.012
        except Exception as x: print('burger',x); burger(e)
    def burger(e):
        bu=Q.mat('Bun',(.56,.27,.07),.45,Coat_Weight=.2); pa=Q.mat('Patty',(.07,.028,.014),.7); le=Q.mat('Lett',(.18,.40,.05),.5); ch=Q.mat('Cheese',(.90,.46,.03),.4)
        lathe([(0,.006),(.050,.006),(.056,.014),(.054,.024),(0,.026)],bu,32,'b1',e,False); lathe([(0,.026),(.056,.026),(.059,.033),(.056,.041),(0,.042)],pa,32,'b2',e,False); c=box((-.050,-.050,.042),(.050,.050,.046),ch,'b3',.001,e); c.rotation_euler=(0,0,.5); lathe([(.030,.047),(.056,.050),(.066,.046),(.062,.050),(.030,.052)],le,28,'b4',e,False); lathe([(.0,.052),(.056,.052),(.059,.062),(.052,.082),(.032,.096),(0,.101)],bu,32,'b5',e,False)
        rr=random.Random(2)
        for _ in range(26): a=rr.uniform(0,6.28); u=rr.uniform(.0,.046); Q.prim('sph',V((u*math.cos(a),u*math.sin(a),.101-.40*u*u*18*.62)),(.005,.003,.0025),Q.mat('Sesame',(.86,.72,.45),.5),(0,0,a),seg=8).parent=e
    def pad(e,R): box((-.045,-.004,-.065),(.045,.004,.065),Q.mat('Pad',(.86,.88,.74),.8),'pad',.001,e); box((-.046,-.006,.052),(.046,.006,.067),Q.mat('PadT',(.10,.25,.16),.6),'padt',.001,e); [box((-.036,-.0046,.030-.016*i),(.030-.02*(i==4),-.0041,.0315-.016*i),Q.mat('PadI',(.05,.05,.10),.6),'l',0,e) for i in range(5)]
    def pencil(e,R): Q.prim('cyl',V((0,0,.01)),(.0085,.0085,.17),Q.mat('Pencil',(.85,.50,.03),.4),(0,0,0),0,8).parent=e; Q.prim('cyl',V((0,0,.100)),(.0088,.0088,.012),Q.mat('Eraser',(.75,.20,.22),.7),(0,0,0),0,12).parent=e; c=lathe([(.0001,-.095),(.0042,-.075)],Q.mat('PWood',(.80,.60,.36),.7),10,'tip',e,False)
    def crumbs(e,R):
        c=Q.mat('Crust',(.62,.36,.12),.7); ch=Q.mat('Cherry',(.42,.010,.014),.18,Coat_Weight=1.); rr=random.Random(6)
        for i in range(9): Q.prim('sph',V((rr.uniform(-.06,.06),rr.uniform(-.05,.05),rr.uniform(-.14,.05))),(.010,.008,.007) if i%3 else (.016,.016,.015),c if i%3 else ch,seg=10).parent=e
    def pour(e,R): base.tube([(0,0,-.02),(.002,0,.04),(.004,0,.10),(.012,0,.155)],[.0045,.0045,.005,.006],Q.mat('CoffeeS',(.035,.012,.005),.05,Coat_Weight=1.),10,'pour',e)
    return dict(fork=lambda R:D.fork(),spoon=lambda R:NN.spoon(),bowl=lambda R:NN.bowl(),bottle=rootd(lambda e,R:setattr(D.bottle((0,0,0),(.50,.012,.010),'KetchupN'),'parent',e)),glob=rootd(lambda e,R:setattr(NN.glob(Q.mat('KetGl',(.42,.012,.006),.12,Coat_Weight=1.)),'parent',e)),cup=rootd(cup),pot=rootd(pot),eplate=rootd(eplate),pad=rootd(pad),pencil=rootd(pencil),crumbs=rootd(crumbs),pour=rootd(pour))
class _P(dict):
    def __missing__(s,k): s.update(_props()); return dict.__getitem__(s,k)
    def __contains__(s,k):
        if not len(s): s.update(_props())
        return dict.__contains__(s,k)
PROPS=_P()
def movers():
    """meshes that move, bend or change during the shot"""
    L=[]
    for o in bpy.data.objects:
        if o.type not in('MESH','CURVE') : continue
        p=o; m=False
        while p and not m: m=bool(p.animation_data and p.animation_data.action); p=p.parent
        m=m or any(k.type=='ARMATURE' for k in o.modifiers) or bool(o.type=='MESH' and o.data.shape_keys and o.data.shape_keys.animation_data) or o.name.startswith(('runner','steam'))
        if m: L.append(o)
    return L
def region(R,res,margin=22):
    """the part of the picture where anything moves, as x0,y0,x1,y1 in pixels from the bottom left; None when it is most of it"""
    sc=R.sc; W,H=res; L=[o for o in movers() if not o.name.startswith('runner') or R.tick]; b=[1e9,1e9,-1e9,-1e9]; first={}
    for f in sorted({1,R.N,*[1+round((R.N-1)*k/55) for k in range(56)]}):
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
