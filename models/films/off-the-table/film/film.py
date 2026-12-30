"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders OFF THE TABLE. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector; pi=math.pi
QUALITY={'strip':dict(res=(256,144),spp=2),'board':dict(res=(768,432),spp=10),'preview':dict(res=(768,432),spp=4),'draft':dict(res=(1280,720),spp=8),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
O_ROT=0
from shots import SHOTS, ev
from motion import smooth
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
def make(w,d):
    import cat, uniform as U, man as MN
    if w=='m': return cat.meh()
    if w=='a': return U.man('african',0.,'average','skin_young_african_female.jpg','hair_afro01','outfit_female_elegantsuit01',(.16,.035,.06),brow='eyebrows_eyebrow004',fem=True)
    if w=='z': import zebra; return zebra.zebra()
    if w=='p': return MN.man(d.get('lost',()),d.get('lose'))
def sweat(h):
    """beads of sweat on a head"""
    import base; from people import prim; m=base.mat('Sweat',(.80,.88,.92),.03,Coat_Weight=1.); o=[x for x in h.region['head'] if x.name.startswith('body')][0]; P=np.array([tuple(v.co) for v in o.data.vertices]); L=[]; e=h.eye
    for x,dz,r in((-.045,.058,.0052),(-.012,.072,.0044),(.030,.060,.0058),(.058,.040,.0048),(-.066,.020,.0050),(.050,-.050,.0050),(-.052,-.045,.0058),(.012,.050,.0036)):
        q=P[(np.abs(P[:,0]-x)<.008)&(np.abs(P[:,2]-(e.z+dz))<.008)]
        if len(q): p=q[np.argmin(q[:,1])]; L.append(prim('sph',V((p[0],p[1]-r*.12,p[2])),(2*r,1.3*r,2.8*r),m,bevel=0,seg=12))
    bpy.context.view_layer.update(); h.rigid('Head',L,'sweat')
def heap(R,M,fr,T):
    """the floor at the end: everything he was offered, and him"""
    import deal as DL, cat, actor as X, food as FD, slime as SL, setpieces as SP
    FX,FY=SH.FX,SH.FY; r=random.Random(5); RO=Matrix.Rotation
    def limb(k,p,ang,z=.09,bend=0,pn=(0,0,-1),curl=None):
        d=V((math.cos(math.radians(ang)),math.sin(math.radians(ang)),.02)); d2=Matrix.Rotation(math.radians(bend),3,'Z')@d; q=dict(w=V((*p,z)),d1=d,d2=d2,hd=d2 if k[:3]=='arm' else V((-d2.y,d2.x,.1)),pn=pn if k[:3]=='arm' else d2*-1,pa=(0,0,1) if k[:3]=='leg' else pn,curl=curl or [(20,20,12)]*4,thumb=14); a=DL.Limb(k,lambda t:q); a.bake(fr[:1]); return a
    limb('armR',(FX+1.12,FY+.50),24); limb('armL',(FX+1.28,FY+.02),-20,bend=25); limb('legR',(FX-.42,FY-.66),-8,z=.10); limb('legL',(FX-1.30,FY-.22),196,z=.10,bend=-30)
    b=DL.Whole(DL.keep('body'),lambda t:Matrix.Translation((FX-.62,FY+.52,.13))@RO(math.radians(14),4,'Z')@RO(pi/2,4,'Y')@RO(math.radians(-90),4,'Z')); b.bake(fr[:1])
    c=DL.case(); c.location=(FX+.98,FY-.56,.02); c.rotation_mode='XYZ'; c.rotation_euler=(0,0,2.0); q=DL.pen(); q.location=(FX+.70,FY+.66,.05); q.rotation_mode='XYZ'; q.rotation_euler=(0,0,.7); g=DL.sign(); g.location=(FX+.12,FY-.86,.03); g.rotation_mode='XYZ'; g.rotation_euler=(-pi/2+.1,0,.22); g.rotation_euler=Matrix.Rotation(.22,3,'Z').to_4x4().to_euler(); g.matrix_world=Matrix.Translation((FX+.26,FY+.72,.05))@RO(pi-.10,4,'Z')@RO(-pi/2,4,'X')
    bm=[SP.bill(.235,.10) for _ in range(1)][0].data; bpy.data.objects.remove([o for o in bpy.data.objects if o.data is bm][0])
    for i in range(150):
        a=r.uniform(0,2*pi); d=1.55*math.sqrt(r.random()); o=bpy.data.objects.new('bill',bm); bpy.context.scene.collection.objects.link(o); o.location=(FX+d*math.cos(a)*1.15,FY+d*math.sin(a)*.72,.004+.05*max(0,1-d)*r.random()+.0004*i); o.rotation_euler=(r.uniform(-.12,.12),r.uniform(-.12,.12),r.uniform(0,2*pi)); o.scale=(.95,)*3
    for i in range(34): w=DL.wad(); w.location=(FX+r.gauss(0,.62),FY+r.gauss(0,.42),.012+.03*r.random()); w.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6.28))
    # the cat
    h=cat.meh(); BR=lambda t:.5+.5*math.sin(t*2*pi/2.6)
    HD=V((FX+.08,FY-.39,.15))
    place=lambda t:Matrix.Translation((FX+.12,FY+.13,.30+.006*BR(t)))@RO(math.radians(8),4,'Z')@RO(math.radians(-82),4,'Y')
    class Cat(X.Actor):
        def world(s,t=None):
            t=s.tw if t is None else t; G,P=s.solve0(t); return place(t)@Matrix.Translation(-P['Hips'])
        def solve0(s,t):
            k=round(t*2400)
            if k not in s.m0:
                hd=s.k.pop('hands'); s.m0[k]=X.Actor.solve(s,t); s._memo.pop(k,None); s.k['hands']=hd
            return s.m0[k]
    def DR(a,t,v,sx=1):
        q=place(t).to_3x3().inverted()@V(v); return V((sx*q.x,-q.y,q.z))          # a direction in the room, as shots.hands wants it
    a=Cat.__new__(Cat); a.m0={}; hh=SH.hands(L=SH.H(tuple(HD+V((.02,.17,.12))),dir=lambda t:DR(a,t,(-.05,-1,-.10)),palm=lambda t:DR(a,t,(0,-.1,-1)),grip=26,world=True,pole=(.5,-.5,.5)),R=SH.H(tuple(HD+V((-.20,.13,-.04))),dir=lambda t:DR(a,t,(.35,-1,.1),-1),palm=lambda t:DR(a,t,(1,.2,.2),-1),grip=30,world=True,pole=(.5,-.5,-.5)))
    X.Actor.__init__(a,h,'77_02',at=(0,0),yaw=0,t0=1.,time=.05,pin=True,floor=False,post=SH.curl,hands=hh); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.d=dict(face=dict(blink=1.,smile=.8,flat=[(0,.25),(2.9,.25),(3.0,.6),(3.15,.25)],perk=0.),blinks=[])
    a.bake(fr); face(h,a.d,fr,[],'m',T); R.A['m']=a; SL.Weep(R,a,cry=.12,snot_=0.,hang=.02,floor=0.)
    tl=SL.Tubes('tail',1,30,cat.skin(),14)
    def tail(t):
        u=np.linspace(0,1,30); G,P=a.solve(t); W=a.world(t); p0=np.array(W@(P['Hips']+G['Hips']@(V(h.tailroot)-a.head['Hips']))); an=np.radians(20-205*u); cx,cy=FX+.10,FY+.02; rx,ry=.62,.56; e=np.stack([cx+rx*np.cos(an),cy+ry*np.sin(an),np.full(30,.10)+.02*np.sin(u*5)],1); k=np.clip(u/.22,0,1)[:,None]; k=k*k*(3-2*k); e=p0*(1-k)+e*k; e[:,2]+=.05*np.sin(np.pi*np.clip(u/.25,0,1)); w=np.clip((u-.80)/.2,0,1); e[:,1]+=w*.05*np.sin(t*2.2); tl.set(e,.026*(1-.66*u)*np.minimum(1,(1-u)*14+.2))
    R.tick.append(tail)
    hd=DL.Whole(DL.keep('head'),lambda t:Matrix.Translation(HD)@RO(math.radians(168),4,'Z')@RO(math.radians(-84),4,'X'),head=True); hd.d=dict(face=dict(grin=[(0,.95)]),blinks=[]); hd.bake(fr); face(hd.p,hd.d,fr,[],'p',T); R.A['p']=hd
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import base, office as O, gear as G, actor as X, slime as SL, cat, food as FD, deal as DL, man as MN, setpieces as SPb
    O.put=lambda *a,**k:None                                     # the two potted plants came from Poly Haven; the room does without
    base.reset(); FD.reset(); K_=SPb.bill(.17,.074); [k.co.__setitem__(0,k.co.x-.085) for k in K_.data.vertices]; FD._c.update({('bill',i):K_.data for i in range(6)}); K_.location=(0,9,-9); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); foc={}; A=R.A={}; R.tick=[]; SH.R_['A']=A
    # ---- the place
    M=O.pal(); O.world(shot.get('rot',O_ROT)); O.shell(M); O.lights()
    if not shot.get('heap'): DL.table(M)
    who=shot.get('who',{}); ch=shot.get('chairs',[])
    if 'm' in who or 'm' in ch: O.chair(M,(who.get('m',{}).get('at',(-2.84,0))[0]-.26,0,0),90)
    if 'p' in who or 'p' in ch: O.chair(M,(.02,0,0),-90)
    if shot.get('heap'): O.chair(M,(-3.10,0,0),90); heap(R,M,fr,T)
    # ---- the cast
    for w,d_ in who.items():
        d_.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=make(w,d_); kw={x:d_[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','plant','fling') if d_.get(x) is not None}
        if d_.get('z',0)<-.2: kw['post']=SH.sit
        if isinstance(kw.get('lean'),list): kw['lean']=(lambda k:lambda t:(ev(k,t)[0]+.7*math.sin(t*1.7),ev(k,t)[1]))(kw['lean'])
        if isinstance(kw.get('lean'),(int,float)): kw['lean']=(lambda k:lambda t:(k+.6*math.sin(t*1.7),0))(kw['lean'])
        a=X.Actor(h,d_['clip'],at=d_.get('at',(0,0)),yaw=d_.get('yaw',0),**kw); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.d=d_; A[w]=a
    for w,a in list(A.items()):
        if w not in who: continue
        d_=a.d; h=a.p; a.bake(fr); face(h,d_,fr,vo,w,T)
        for hnd,what in d_.get('hold',{}).items():
            o=DL.PROPS[what]()
            for f in fr: key(o,a.grip(hnd,T(f)),f)
        if w in 'az':
            c=O.chair(M,(0,0,0))
            for f in fr: Wd=a.world(T(f)); key(c,Matrix.Translation((Wd.translation.x,Wd.translation.y,(d_.get('z',0)-SH.SEAT)))@Matrix.Rotation(Wd.to_euler().z,4,'Z')@Matrix.Translation((0,.24,0)),f)
        if d_.get('lose'):
            tl=d_['tl']; k=d_['lose']; f0=round(tl*FPS)+1
            if f0 not in fr: a.bake([f0])
            MN.gone(h,False); sc.frame_set(f0); j=a.point('RightArm',h.joint[k],tl); pc=MN.freeze(h,k,j,'piece'); G0=a.grip('Left',tl); I=G0.inverted()@Matrix.Translation(j)
            for f in fr:
                t=T(f); MN.gone(h,t>=tl)
                for o in h.parts.values(): o.keyframe_insert('hide_render',frame=f)
                key(pc,(a.grip('Left',max(t,tl))@I),f); hide(pc,t>=tl,f)
    for k,fn in shot.get('limbs',[]):
        a=DL.Limb(k,fn); a.bake(fr); A[k]=a; w_=shot.get('show',{}).get(k)
        if w_:
            for f in fr:
                for o in a.p.parts.values(): o.hide_render=not(w_[0]<=T(f)<w_[1]); o.keyframe_insert('hide_render',frame=f)
    if 'bodyonly' in shot: a=DL.Whole(DL.keep('body'),shot['bodyonly']); a.bake(fr); A['body']=a
    for nm in('bust','head'):
        if nm not in shot: continue
        d_=dict(shot[nm]); d_['blinks']=[]; h=MN.man(d_['lost']) if nm=='bust' else DL.keep('head')
        if d_.get('sweat'): sweat(h)
        a=DL.Whole(h,d_['M'],nm=='head'); a.d=d_; a.bake(fr); face(h,d_,fr,vo,'p',T); A['p']=a
    if 'm' in A and not shot.get('heap'): SL.Weep(R,A['m'],floor=0.,cry=.12,snot_=0.,hang=.02)
    for w,a in A.items():
        if w in 'mpaz': foc[w]={f:a.mouth(T(f)) for f in fr}
    if 'pupil' in shot:
        nd=[n for n in bpy.data.materials['MehEye'].node_tree.nodes if n.type=='MATH' and n.operation=='DIVIDE']; px=[n for n in nd if abs(n.inputs[1].default_value-.27)<1e-4]; py=[n for n in nd if abs(n.inputs[1].default_value-.52)<1e-4]
        for f in fr:
            v=ev(shot['pupil'],T(f))
            for L,x in((px,v[0]),(py,v[1])):
                for n in L: n.inputs[1].default_value=x; n.inputs[1].keyframe_insert('default_value',frame=f)
    for i,(t0,p,n,sp,up,*sl) in enumerate(shot.get('bills',[])): FD.debris(fr,T,t0,p,{'bill':n},seed=3+i,speed=sp,up=up,spread=.40 if sl else .16,big=1.25,slow=sl[0] if sl else 1.)
    # ---- the things
    for k_,fn,o_ in shot.get('props',[]):
        o=DL.PROPS[k_](); mv_=False; first=None
        for f in fr:
            t=T(f); m=fn(t,R)
            if first is None: first=m.copy(); key(o,m,f)
            elif m!=first or mv_: mv_=True; key(o,m,f)
            if 'on' in o_ or 'off' in o_: hide(o,o_.get('on',-9)<=t<o_.get('off',99),f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',cd); sc.collection.objects.link(o); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.004; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam or not isinstance(cam['lens'],(int,float)))
    def fpt(f):
        q=ev(cam['focus'],T(f)) if not isinstance(cam['focus'],str) else cam['focus']; return foc[q][f if not R.locked else fr[len(fr)//2]] if isinstance(q,str) else V(q)
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t)
        if 'shake' in cam: k=ev(cam['shake'],t); w_=V((math.sin(t*23)+.5*math.sin(t*41),math.sin(t*19+1),math.sin(t*27+2)+.5*math.sin(t*47)))*k; Pp+=w_; look+=w_*.4
        r=(look-Pp).to_track_quat('-Z','Y')
        if cam.get('roll'): r=r@Quaternion((0,0,1),math.radians(ev(cam['roll'],t)))
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t); cd.dof.focus_distance=max(.03,(fpt(f)-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    ff=fr[len(fr)//2]; c0=cv(cam['at'],T(ff)); fc=V(shot['keyat']) if 'keyat' in shot else fpt(ff); d_=fc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=max(.18,min(3.,d_.length)); k=shot.get('key',1.); d_=d_.normalized()
    G.area(tuple(fc-d_*.85*D_+side*-.6*D_+V((0,0,.60*D_))),tuple(fc),.55*D_,10*k*D_*D_,shot.get('keycol',(1,.90,.78))); G.area(tuple(fc+d_*.6*D_+side*.6*D_+V((0,0,.6*D_))),tuple(fc),.4*D_,8*shot.get('rimk',k)*D_*D_,shot.get('rim',(1.,.80,.55)))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.light_sampling_threshold=.05; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    for m_ in bpy.data.materials: m_.cycles.emission_sampling='NONE'       # small glowing things need not be lamps
    X_=os.environ.get('XT','cf' if mode in('preview','strip') else '')
    if 'a' in X_: cy.max_bounces=2; cy.glossy_bounces=1
    if 'b' in X_: cy.denoising_prefilter='NONE'
    if 'c' in X_: cy.denoising_quality='FAST'
    if 'd' in X_: cy.use_adaptive_sampling=False
    if 'e' in X_: r.use_simplify=True; r.simplify_subdivision_render=0
    if 'f' in X_: cy.light_sampling_threshold=.2
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.25); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f):
        sc.frame_set(f)
        for k_ in R.tick: k_(max(0,T(f)))
    R.go=go; R.N=N; R.sc=sc; R.anim=False; return R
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
