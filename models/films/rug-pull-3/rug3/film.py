"""film3.py MODE [--shot S01,S02] [--at t1,t2] [--frames A-B] : renders "Rug Pull 2". MODE: board | draft | final"""
import bpy, addon_utils, sys, os, math, time, argparse
import numpy as np
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
QUALITY={'board':dict(res=(960,540),spp=24,sub=1),'draft':dict(res=(768,432),spp=8,sub=1),'final':dict(res=(1920,1080),spp=48,sub=2)}
FPS=24
import setpieces as S, street as ST, cast as K, lips
from motion import Walker,curve,rot,smooth
import shots as SH, p1 as P1, extra as X, sushi as SU, people as PE, under as U
from shots import SHOTS,START
class Perf(Walker):
    """a performer whose root is any matrix, with reaching hands and an optional final pose tweak"""
    def __init__(s,h,act,root,body=None):
        super().__init__(h.rig,{**act,**({'type':'walk','speed':act['walk'][1],'step_time':act.get('step_time',.60),'stop_at':act['walk'][2]} if act.get('walk') else {'type':'stand'}),'from':(0,0),'heading':0},h.ground); s.root=root; s.body=body; s.cur=Matrix(); s.t=0; s.hands=(lambda t:act['hands'](t,s)) if act.get('hands') else None
    def to_local(s,p,_): return s.cur.inverted()@Vector(p)
    def L(s,x,y,z): return s.cur@Vector((x,y,z+s.ground))     # body space (x = the performer's left, -y = forward, z = height) to world
    def pose(s,t): s.cur=s.root(t); s.t=t; return super().pose(t)
    def _hands(s,t,ss,R,hip_off):
        if s.body: s.body(t,R,hip_off,s)
        super()._hands(t,ss,R,hip_off)
def eyes(h):
    ob=h.parts['eyes']; me=ob.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); ob.shape_key_add(name='Basis')
    for n,(ax,sg) in {'eyes_left':('z',1),'eyes_right':('z',-1),'eyes_down':('x',1),'eyes_up':('x',-1)}.items():
        a=math.radians(24)*sg; c,q=math.cos(a),math.sin(a); R=np.array([[c,-q,0],[q,c,0],[0,0,1]]) if ax=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]); x=v.copy()
        for sd in(v[:,0]>0,v[:,0]<=0): m=(v[sd].max(0)+v[sd].min(0))/2; x[sd]=(v[sd]-m)@R.T+m
        k=ob.shape_key_add(name=n); k.data.foreach_set('co',x.ravel()); k.value=0
def face(h,a,fr,vo,who,gain=1.):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.55*gain*loud*(1-cl))   # the jaw follows the loudness, the letters shape the lips
        ch=a.get('chew')
        if ch and mx<.15:
            c=curve(ch,t); val['aa']=max(val['aa'],c*(.10+.13*math.sin(t*15))); val['mm']=max(val['mm'],c*(.3-.3*math.sin(t*15)))
        val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        val['shock']=val.get('shock',0)+.18*loud*(who=='c')
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def bake(w,fr):
    for f in fr:
        w.pose((f-1)/FPS); l,q,_=w.cur.decompose(); w.rig.rotation_mode='QUATERNION'; w.rig.location=l; w.rig.rotation_quaternion=q; w.rig.keyframe_insert('location',frame=f); w.rig.keyframe_insert('rotation_quaternion',frame=f)
        for pb in w.rig.pose.bones: pb.keyframe_insert('rotation_quaternion',frame=f)
        w.rig.pose.bones['Hips'].keyframe_insert('location',frame=f)
def clown_root(a,h,box):
    hd=math.radians(a['heading']); x,y=a['walk'][0] if a.get('walk') else a['at']
    def root(t):
        M=a['move'](t) if 'move' in a else Matrix(); return Matrix.Translation((x,y,.014))@M@Matrix.Rotation(hd,4,'Z')@Matrix.Translation((0,-(box[0].s(t) if a.get('walk') else 0),-h.ground))
    return root
def chef_root(a,h,box):
    hd=math.radians(a['heading']); x,y=a['walk'][0] if a.get('walk') else a['at']
    def root(t): return Matrix.Translation((x,y,a.get('z',0)))@Matrix.Rotation(hd,4,'Z')@Matrix.Translation((0,-(box[0].s(t) if a.get('walk') else 0),-h.ground))
    return root
def make_chef():
    asian=os.path.join(HERE,'mpfb/targets/expression/units/asian'); PE.EX=EX={k:{a:b for a,b in v.items() if os.path.exists(f'{asian}/{a}.target.gz')} for k,v in {**K.EXPR,'talk':{'mouth-open':.45,'mouth-part-later':.2}}.items()}
    f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; f(s,cfg)
    PE.Person.__init__=init
    try: return PE.chef()
    finally: PE.Person.__init__=f
def hide_after(objs,fr,t1):
    for o in objs:
        for f in fr: o.hide_render=(f-1)/FPS>=t1; o.keyframe_insert('hide_render',frame=f)
def snake_body(t,R,hip_off,w):
    for b in('Hips','Spine','Spine1'): R[b]=Matrix.Identity(3)
    hip_off.x=hip_off.y=hip_off.z=0
def sit(t,R,hip_off,w):
    for sd,sx in(('Left',1),('Right',-1)): R[sd+'UpLeg']=rot(S_Z,sx*14)@rot(S_X,-84); R[sd+'Leg']=rot(S_X,12); R[sd+'Foot']=rot(S_X,-4)@rot(S_Z,sx*12); R[sd+'ToeBase']=Matrix.Identity(3)
    R['Hips']=rot(S_X,-6); R['Spine']=rot(S_X,9); R['Spine1']=rot(S_X,8)@R['Spine1']; hip_off.y=0
from motion import X as S_X,Z as S_Z
def hop(t,R,hip_off,w):
    k=smooth((t-SH.JT)/.18)
    for sd in('Left','Right'): R[sd+'UpLeg']=R[sd+'UpLeg'].lerp(Matrix.Identity(3),k); R[sd+'Leg']=R[sd+'Leg'].lerp(Matrix.Identity(3),k); R[sd+'Foot']=R[sd+'Foot'].lerp(rot(S_X,62),k) if k<1 else rot(S_X,62)
BODY={'sit':sit,'hop':hop}
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); K.C.bpy=bpy
    sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); vo=shot.get('vo',[])
    ctx=SH.CTX; ctx.clear(); st=shot.get('set')
    if st=='tunnel': U.tunnel()
    elif st=='chamber': ctx['tm']=U.chamber(fr,FPS,shot.get('door',0.),shot.get('solved'),not shot.get('nothread'),shot.get('goldfn',1.)); U.litter(9,(.4,1.2),.5,2.2,avoid=((*SH.HC,1.9),) if shot.get('build') and shot['id'] in('S12','S13') else ())
    else: S.daylight(); ST.TK=shot.get('tick','b'); ST.street(FPS,fr,shot.get('tick0',START[shot['id']])); ST.litter(shot.get('litter',0),runner='runner' in shot)
    if 'mat' in shot:
        mt=X.Tatami(shot['mat'][0][1] if isinstance(shot['mat'],list) else X.ML)
        if isinstance(shot['mat'],list): ST.baked(mt.ob,fr,lambda f:mt.at(curve(shot['mat'],(f-1)/FPS)))
    if 'runner' in shot: X.Runner(shot['runner']['path'],lambda t:max(lips.mouth(vo,t,'m')[1],0),fr,FPS)
    if 'snake' in shot:
        a=shot['snake']; K.RINGS=a.get('rings',400 if st else 230); h=K.Snake(); eyes(h); h.frame.hide_render=bool(st); h.frame.location=(*ST.HOLE,-h.lid_dz if hasattr(h,'lid_dz') else 0); cache={}
        def sweep(t):
            k=round(t*1000)
            if k not in cache: P,F=a['path'](t); cache[k]=h.sweep(P,F)
            return cache[k]
        w=Perf(h,a,lambda t:sweep(t)[1],snake_body)
        if not w.hands: w.hands=lambda t:{}
        ST.baked(h.tube,fr,lambda f:sweep((f-1)/FPS)[0]); bake(w,fr); face(h,a,fr,vo,'m',1.1); ctx['m']=w; ctx['mh']=h; mk=K.landmarks(h); ctx['mmouth']=(0,float(mk['nose'][1])+.012,float(mk['corner'][2]))
        if 'until' in a: hide_after([o for o in h.parts.values()]+[h.tube],fr,a['until'])
    elif not st:   # the cover sits in its frame, and so does the ring
        e,new=S.imported(S.DL+'water_manhole_cover/water_manhole_cover.gltf',(*ST.HOLE,0)); 
        lid=[o for o in new if o.type=='MESH' and 'frame' not in o.name][0]
        if 'lid' in shot:
            for f in fr: p,r=shot['lid']((f-1)/FPS); lid.location=p; lid.rotation_mode='XYZ'; lid.rotation_euler=r; lid.keyframe_insert('location',frame=f); lid.keyframe_insert('rotation_euler',frame=f)
    if 'clown' in shot:
        a=shot['clown']; h=K.clown(mode=='draft' and not shot.get('closeup')); eyes(h); m=h.K['corner']; g=h.ground; P1.MOUTH=SH.MOUTH=(0,float(h.K['nose'][1])+.02,float(m[2])-g-.006); ctx['hip']=h.rig.data.bones['Hips'].head_local.z-g; print('mouth',SH.MOUTH,'hip',ctx['hip'],'top',h.K['top']-g); box=[None]; w=Perf(h,a,clown_root(a,h,box),BODY.get(a.get('body'))); box[0]=w
        if not w.hands: w.hands=lambda t:{}
        bake(w,fr); face(h,a,fr,vo,'c',1.3); ctx['c']=w; ctx['ch']=h
        if 'until' in a: hide_after(list(h.parts.values()),fr,a['until'])
    if 'chef' in shot:
        a=shot['chef']; h=make_chef(); eyes(h); box=[None]; w=Perf(h,a,chef_root(a,h,box)); box[0]=w
        if not w.hands: w.hands=lambda t:{}
        bake(w,fr); face(h,a,fr,vo,'s',1.1); ctx['s']=w; ctx['sh']=h
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(m.render_levels,q['sub'])
    def at_t(w,t): w.cur=w.root(t); return w
    ctx['at']=at_t
    for i,(kind,fn) in enumerate(shot.get('props',[])):
        o={'nigiri':lambda:SU.sushi('salmon'),'dish':X.dish,'roll':X.roll_mesh,'giant':X.giant}[kind]() if kind in('nigiri','dish','roll','giant') else S.link(bpy.data.objects.new(kind,ST.bag_mesh() if kind=='bag' else ST.puff_mesh(i))); o.rotation_mode='QUATERNION'
        for f in fr:
            r=fn((f-1)/FPS,ctx)
            if r is None: o.scale=(1e-4,)*3
            else: M,sz=r; o.location,o.rotation_quaternion,_=M.decompose(); o.scale=(sz,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
            o.hide_render=r is None; o.keyframe_insert('hide_render',frame=f); o.keyframe_insert('scale',frame=f)
        a=o.animation_data.action
        ST.linear(o)
    if 'build' in shot: shot['build'](ctx,fr,FPS,shot)
    for p in shot.get('poofs',[]): p=dict(p); SU.Poof(p.pop('at'),p.pop('t'),fr,FPS,**p)
    c=bpy.data.cameras.new('Cam'); c.clip_start=.02; o=bpy.data.objects.new('Cam',c); sc.collection.objects.link(o); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',4)
    lin=shot['cam'].get('ease',1)==0; ev=lambda v,t:Vector(v(t,ctx)) if callable(v) else (Vector(v[0][1]).lerp(Vector(v[-1][1]),t/v[-1][0]) if lin else Vector(curve(v,t))) if isinstance(v[0],(list,tuple)) else Vector(v)
    for f in fr:
        t=(f-1)/FPS; pos,look=ev(k['at'],t),ev(k['look'],t); j=k.get('hand',.4)
        wob=Vector((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.005*j
        if 'shake' in k: a=curve(k['shake'],t); wob+=Vector((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*a
        P=pos+wob; fo=k.get('focus','c')
        if fo=='look': fd=(look-P).length
        elif fo in('c','m','s'): sc.frame_set(f); r=ctx[fo].rig; hb=r.pose.bones['Head']; fd=(r.matrix_world@hb.head.lerp(hb.tail,.42)-P).length-.07
        elif isinstance(fo,(int,float)): fd=fo
        else: fd=(ev(fo,t)-P).length
        o.location=P; o.rotation_euler=(look+wob*.4-P).to_track_quat('-Z','Y').to_euler(); c.lens=curve(k['lens'],t) if isinstance(k['lens'],list) else k['lens']; c.dof.focus_distance=max(.2,fd)
        for i,p in((o,'location'),(o,'rotation_euler'),(c,'lens'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for fx,fy,fz,tx,ty,tz,size,watts in shot.get('fill',[]):   # soft bounce cards near the camera
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=watts; l.color=(1,.91,.80); lo=bpy.data.objects.new('Fill',l); sc.collection.objects.link(lo); lo.visible_camera=False; lo.location=(fx,fy,fz); lo.rotation_euler=(Vector((tx,ty,tz))-lo.location).to_track_quat('-Z','Y').to_euler()
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.04
    cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; cy.caustics_reflective=cy.caustics_refractive=False; cy.volume_bounces=1; cy.volume_step_rate=3; cy.volume_max_steps=40
    if mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.use_light_tree=False; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=6
    r.use_motion_blur=mode!='board' and not (mode=='draft' and shot['id'] in STILL); r.motion_blur_shutter=.5; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.38); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
STILL={'S01','S02','S03','S04','S07','S08','S09','S13','S15'}  # calm dialogue shots: motion blur off in drafts, about 25% faster

def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out3')); p.add_argument('--res'); p.add_argument('--every',type=int,default=1); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board': fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if fr is None: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=range(x,min(N,y)+1,a.every)
        for f in fr:
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return  # stop cleanly between frames
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
