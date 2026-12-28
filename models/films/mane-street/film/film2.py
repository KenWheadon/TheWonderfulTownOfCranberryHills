"""film2.py MODE [--shot S01,S02] [--frames A-B] [--every N] : renders "Mane Street". MODE: board | draft | final"""
import bpy, addon_utils, sys, os, math, time, argparse, json
import numpy as np
from mathutils import Vector, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
QUALITY={'board':dict(res=(960,540),spp=24,sub=1),'draft':dict(res=(768,432),spp=7,sub=1),'final':dict(res=(1920,1080),spp=48,sub=2)}
FPS=24
from shots import SHOTS
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import setpieces as S; from character import Human; from motion import Walker,curve; import unicorn as U
    sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)})
    S.daylight(); S.lot(); doors=S.facade(); S.dressing(); kit=S.CartKit(); S.corral(kit); S.cars()
    for c in shot.get('carts',[]): kit.make(*c)
    # doors
    for f in fr:
        o=curve(shot.get('doors',[[0,0]]),(f-1)/FPS)
        for e,sx in zip(doors,(-1,1)): e.location.x=sx*1.62*o; e.keyframe_insert('location',frame=f)
    ctx={'t':lambda f:(f-1)/FPS}
    uni=None
    if 'unicorn' in shot:
        uni=U.Unicorn(shot['unicorn'],FPS,fr,dens=1.0 if mode!='draft' else .8); ctx['mouth']=dict(zip(fr,uni.mouth))
        def mouth(t):
            f=t*FPS+1; a=int(math.floor(f)); a=min(max(a,fr[0]),fr[-1]); b=min(a+1,fr[-1]); a=a if a in ctx['mouth'] else fr[0]; b=b if b in ctx['mouth'] else a; u=f-math.floor(f); return ctx['mouth'][a]*(1-u)+ctx['mouth'][b]*u
        ctx['mouth_at']=mouth
    human=None
    if 'man' in shot:
        cast=json.load(open(HERE+'/cast.json')); human=Human(cast,HERE+'/human',HERE+'/mpfb'); eyes(human); a=shot['man']; w=Walker(human.rig,a,human.ground); ctx['w']=w
        h=math.radians(a['heading']); d=Vector((math.sin(h),-math.cos(h),0)); side=Vector((-d.y,d.x,0)); p0=Vector((*a['from'],0))
        ctx['man_at']=lambda t:p0+d*w.s(t)
        if 'cart' in a:
            GAP=.43; cart,wheels=kit.make((0,0),a['heading']-180); roll=a['cart'].get('roll')
            def cart_at(t):
                if roll and t>roll[0]: # let go: the cart coasts to its slot
                    s0=w.s(roll[0])+GAP; e=roll[2]; u=min(1,(t-roll[0])/(roll[1]-roll[0])); return p0+d*(s0+(e-s0)*(1-(1-u)**1.6))
                return p0+d*(w.s(t)+GAP)
            for f in fr:
                t=(f-1)/FPS; p=cart_at(t); cart.location=p; cart.keyframe_insert('location',frame=f); r=((p-p0).dot(d))/.062
                for k in wheels: k.rotation_euler=(-r,0,0); k.keyframe_insert('rotation_euler',frame=f)
            def hands(t):
                g=curve(a['cart'].get('hold',[[0,1]]),t); p=cart_at(t) if not(roll and t>roll[0]) else p0+d*(w.s(t)+GAP+.05)
                o={}
                for n,sx in(('Left',1),('Right',-1)): o[n]=dict(at=p+side*(.19*sx)-d*.072+Vector((0,0,1.02+.047)),w=g,dir=(0,-1,-.42),palm=(0,.30,-1),grip=1.)
                return o
            w.hands=hands
        if 'hands' in a: w.hands=lambda t:a['hands'](t,ctx)
        bake(w,human,a,fr); face(human,a,fr,curve)
        for ob in human.parts.values():
            for m in ob.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(m.render_levels,q['sub'])
    if 'bill' in shot:
        b=S.bill(); b.rotation_mode='QUATERNION'
        for f in fr:
            M=shot['bill']((f-1)/FPS,ctx); b.matrix_world=M; b.location,b.rotation_quaternion,_=M.decompose(); b.keyframe_insert('location',frame=f); b.keyframe_insert('rotation_quaternion',frame=f)
    c=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',c); sc.collection.objects.link(o); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',4)
    ev=lambda v,t:Vector(v(t,ctx)) if callable(v) else Vector(curve(v,t)) if isinstance(v[0],(list,tuple)) else Vector(v)
    for f in fr:
        t=(f-1)/FPS; pos,look=ev(k['at'],t),ev(k['look'],t); j=k.get('hand',.4)
        wob=Vector((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.005*j
        if 'shake' in k: a=curve(k['shake'],t); wob+=Vector((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*a
        P=pos+wob
        fo=k.get('focus','face')
        if fo=='face': sc.frame_set(f); hb=human.rig.pose.bones['Head']; fd=(human.rig.matrix_world@hb.head.lerp(hb.tail,.42)-P).length-.07
        elif isinstance(fo,(int,float)): fd=fo
        else: fd=(ev(fo,t)-P).length
        o.location=P; o.rotation_euler=(look+wob*.4-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=curve(k['lens'],t) if isinstance(k['lens'],list) else k['lens']
        c.dof.focus_distance=max(.2,fd)
        for i,p in((o,'location'),(o,'rotation_euler'),(c,'lens'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if 'fill' in shot:   # a soft bounce card beside the camera, the way a film crew would light a face
        dx,dy,dz,size,watts=shot['fill']; l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=watts; l.color=(1,.90,.78); lo=bpy.data.objects.new('Fill',l); sc.collection.objects.link(lo); lo.visible_camera=False
        tg=Vector((*(human.rig.location.xy),1.45)); lo.location=tg+Vector((dx,dy,dz)); lo.rotation_euler=(-Vector((dx,dy,dz))).to_track_quat('-Z','Y').to_euler()
        if shot['man']['type']=='walk':
            for f in fr: lo.location=ctx['man_at']((f-1)/FPS)+Vector((dx,dy,1.45+dz)); lo.keyframe_insert('location',frame=f)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.04
    cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.use_light_tree=False; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=6
    r.use_motion_blur=mode!='board'; r.motion_blur_shutter=.5; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.6); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def bake(w,human,a,fr):
    p0=Vector((*a['from'],0)); h=math.radians(a['heading']); d=Vector((math.sin(h),-math.cos(h),0)); w.rig.rotation_euler=(0,0,h)
    for f in fr:
        s=w.pose((f-1)/FPS); w.rig.location=p0+d*s+Vector((0,0,-w.ground)); w.rig.keyframe_insert('location',frame=f)
        for pb in w.rig.pose.bones: pb.keyframe_insert('rotation_quaternion',frame=f)
        w.rig.pose.bones['Hips'].keyframe_insert('location',frame=f)
def eyes(human):
    """lets the eyes turn: shape keys that rotate each eyeball"""
    ob=human.parts.get('eyes'); me=ob.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); ob.shape_key_add(name='Basis')
    for n,(ax,s) in {'eyes_left':('z',1),'eyes_right':('z',-1),'eyes_down':('x',1)}.items():
        a=math.radians(24)*s; c,q=math.cos(a),math.sin(a); R=np.array([[c,-q,0],[q,c,0],[0,0,1]]) if ax=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]); x=v.copy()
        for sd in(v[:,0]>0,v[:,0]<=0): m=(v[sd].max(0)+v[sd].min(0))/2; x[sd]=(v[sd]-m)@R.T+m
        k=ob.shape_key_add(name=n); k.data.foreach_set('co',x.ravel()); k.value=0
def face(human,a,fr,curve):
    for ob in human.parts.values():
        if not ob.data.shape_keys: continue
        for kb in ob.data.shape_keys.key_blocks[1:]:
            for f in fr:
                t=(f-1)/FPS
                if kb.name=='blink': v=max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])]); v=min(1,max(0,v)*1.4)
                else: v=curve(a['face'][kb.name],t) if kb.name in a.get('face',{}) else 0
                kb.value=v; kb.keyframe_insert('value',frame=f)
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--every',type=int,default=1); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board': fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.frames.split(',')] if a.frames else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if fr is None: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=range(x,min(N,y)+1,a.every)
        for f in fr:
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
main()
