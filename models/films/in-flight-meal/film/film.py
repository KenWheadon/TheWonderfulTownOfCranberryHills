"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders IN-FLIGHT MEAL. MODE: board | preview | draft. Pictures already on disk are skipped.
shots.py has the list, the lines and the timing; scenes.py has one function per shot that puts things in the air."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector; pi=math.pi
QUALITY={'board':dict(res=(640,360),spp=8),'preview':dict(res=(640,360),spp=4),'draft':dict(res=(1280,720),spp=6)}
from shots import SHOTS
from motion import curve, smooth
def lerp(k,t):
    """straight lines between keys: [(t,value or tuple),...]"""
    if t<=k[0][0]: return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b: u=(t-a)/(b-a); return x+(y-x)*u if not isinstance(x,(tuple,list)) else tuple(p+(q-p)*u for p,q in zip(x,y))
    return k[-1][1]
class Ctx:
    """everything a scene needs"""
    def __init__(s,shot,mode,frames):
        s.shot=shot; s.N=round(shot['s']*FPS); s.fr=list(range(0,s.N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); s.a=shot.get('a',0)/FPS; s.T=lambda f:(f-1)/FPS+s.a; s.vo=shot.get('vo',[]); s.A={}; s.W=None; s.cl=[]
    def key(s,o,M,f,sc=1.,on=True):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,((sc,)*3 if not isinstance(sc,tuple) else sc)
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
        s.hide(o,on,f)
    def hide(s,o,on,f):
        for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
    def world(s,H=900.,off=(0,0),slide=(0,0,0),**k):
        """the town H metres below the origin; slide: metres a second that it moves"""
        import air as A
        before=set(bpy.data.objects); A.town(0.,hills=H<310,**k); s.W=e=bpy.data.objects.new('W',None); bpy.context.scene.collection.objects.link(e)
        for o in set(bpy.data.objects)-before-{e}: o.parent=e
        e.location=(-off[0],-off[1],-H)
        if callable(slide) or any(slide):
            for f in s.fr: t=s.T(f); v=slide(t) if callable(slide) else V(slide)*t; e.location=V((-off[0],-off[1],-H))+V(v); e.keyframe_insert('location',frame=f)
        else:                                    # nothing moves: no parent, so the renderer keeps it in memory
            for o in list(e.children): o.parent=None; o.location=V(o.location)+V(e.location)
        return e
    def clouds(s,items,slide=(0,0,0),q=None,wrap=None):
        """items=[(at,width,kind)]; they face the camera. wrap=(low,high): a cloud that leaves at the top comes back below"""
        import air as A
        q=q or s.camq
        for at,w,k in items:
            o=A.cloud(at,w,k,q)
            if any(slide):
                for f in s.fr:
                    p=V(at)+V(slide)*s.T(f)
                    if wrap: p.z=wrap[0]+(p.z-wrap[0])%(wrap[1]-wrap[0])
                    o.location=p; o.keyframe_insert('location',frame=f)
    def person(s,w,pose,path,look=None,hands=None,face=None,blinks=(),until=None,since=None,soot=0,tint=None):
        import cast_air as C, fly as Y
        h=C.MAKE[w](); 
        if soot: C.soot(h,soot)
        a=Y.Fly(h,pose,path,look,hands); a.bake(s.fr); s.A[w]=a; s.face(h,w,face or {},blinks)
        if until is not None or since is not None:
            for ob in h.parts.values():
                for f in s.fr: t=s.T(f); ob.hide_render=(until is not None and t>=until) or (since is not None and t<since); ob.keyframe_insert('hide_render',frame=f)
        return a
    def face(s,h,who,keys,blinks):
        import lips
        for f in s.fr:
            t=s.T(f); v,loud=lips.mouth(s.vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
            for k,c in keys.items(): val[k]=val.get(k,0)+(curve(c,t) if isinstance(c,list) else c)
            val['blink']=min(1,bl+val.pop('shut',0))
            for ob in h.parts.values():
                if ob.data.shape_keys:
                    for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
    def loud(s,who,t):
        import lips; v,l=lips.mouth(s.vo,t,who); return min(1.,max(v['aa'],.7*v['oo'],.5*v['ee'],.7*l)) if l>.03 else 0.
    def cam(s,at,look,lens=35,shake=0.,hand=.5,roll=0.,far=30000,fstop=None,focus=None):
        """at, look: a place or keys [[t,(x,y,z)],...]"""
        sc=bpy.context.scene; cd=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',cd); sc.collection.objects.link(o); sc.camera=o; cd.clip_start=.05; cd.clip_end=far; cv=lambda v,t:V(v(t)) if callable(v) else V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None; o.rotation_mode='QUATERNION'
        if fstop: cd.dof.use_dof=True; cd.dof.aperture_fstop=fstop
        for f in s.fr:
            t=s.T(f); p,l=cv(at,t),cv(look,t); d=(l-p).length; wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.0016*hand*d; k=curve(shake,t) if isinstance(shake,list) else shake; wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*k*d*.01
            r=(l+wob-p).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(curve(roll,t) if isinstance(roll,list) else roll))
            if lq and lq.dot(r)<0: r.negate()
            lq=r.copy(); o.location=p; o.rotation_quaternion=r; cd.lens=curve(lens,t) if isinstance(lens,list) else lens; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); cd.keyframe_insert('lens',frame=f)
            if fstop: cd.dof.focus_distance=max(.1,((cv(focus,t) if focus else l)-p).length); cd.dof.keyframe_insert('focus_distance',frame=f)
        s.camera=lambda t:cv(at,t)
        m=s.a+s.shot['s']/2; s.camq=(cv(look,m)-cv(at,m)).to_track_quat('-Z','Y'); s.camat=cv(at,m); return o
    def fill(s,at,to,energy,size=2.,col=(1,.94,.86)):
        l=bpy.data.lights.new('fill','AREA'); l.energy=energy; l.size=size; l.color=col; o=bpy.data.objects.new('fill',l); bpy.context.scene.collection.objects.link(o); o.location=at; o.rotation_euler=(V(to)-V(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
    def poof(s,at,t,size=1.,seed=0,slow=1.,petals=36):
        import props as K, air as A; A.poof(at,t,s.fr,s.T,size,seed,slow); K.Poof(at,t,s.fr,size=min(size,2.2),seed=seed,slow=slow,petals=petals,smoke=False)
    def sushi(s,kind='salmon',path=None,size=3.,on=lambda t:True,spin=(5,3,4)):
        """a piece on its way. path(t)->place"""
        import props as K; o=K.sushi(kind)
        for f in s.fr: t=s.T(f); s.key(o,Matrix.Translation(path(t))@Matrix.Rotation(spin[0]*t,4,'X')@Matrix.Rotation(spin[1]*t,4,'Y')@Matrix.Rotation(spin[2]*t,4,'Z'),f,size,on(t))
        return o
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import props as K, birds as B, scenes; K._c.clear(); B._m.clear()
    try: import ducks as D; D._d.clear()
    except ImportError: pass
    sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; X=Ctx(shot,mode,frames); getattr(scenes,shot['id'])(X)
    for o in sc.objects:                         # straight lines between keys
        for d in(o,o.data):
            a=getattr(d,'animation_data',None)
    for m in bpy.data.materials: m.cycles.emission_sampling='NONE'      # the haze glows a little: without this every triangle of the town is a lamp
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; c=sc.cycles; c.samples=q['spp']; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=40; c.volume_bounces=0; c.volume_step_rate=2.; c.volume_max_steps=64; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.debug_bvh_type='DYNAMIC_BVH'; c.denoising_quality='BALANCED' if mode=='draft' else 'FAST'; c.denoising_prefilter='FAST'; r.use_simplify=mode!='draft'; r.simplify_subdivision_render=0 if mode!='draft' else 2; c.texture_limit_render='1024' if mode!='draft' else 'OFF'; r.use_persistent_data=os.environ.get('PERSIST','1')=='1'
    v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.35); r.image_settings.file_format='PNG'; r.image_settings.compression=15; r.use_motion_blur=False
    return sc,X.N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=HERE+'/../out'); p.add_argument('--threads',type=int,default=0); p.add_argument('--every',type=int,default=1); p.add_argument('--first',type=int,default=1); p.add_argument('--res'); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None; out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.mode=='board' or a.at: fr=[max(1,min(N,round(t*FPS)+1-shot.get('a',0))) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        elif all(os.path.exists(f'{out}/{f:04d}.png') for f in range(a.first,N+1,a.every)): continue
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or range(a.first,N+1,a.every):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
