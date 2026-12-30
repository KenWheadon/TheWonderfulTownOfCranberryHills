"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders AN ARM AND A LEG.  MODE: board | test | draft. Pictures already on disk are skipped."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector; pi=math.pi; OUT=os.environ.get('FILM_OUT',HERE+'/../out')
QUALITY={'board':dict(res=(960,540),spp=8),'test':dict(res=(384,216),spp=2),'draft':dict(res=(960,540),spp=3)}
import shots as SH, lips
from shots import SHOTS, ev
def key(o,M,f):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,k
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f):
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def face(h,d,fr,vo,w,T):
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff'])
        if w=='g': val['mm']*=.6; val['oo']*=.55
        val['aa']=max(val['aa'],{'p':1.1,'g':.75}.get(w,.5)*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d.get('blinks',[])])*1.4)
        for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        val['blink']=min(1,max(bl,val.get('blink',0))); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=3; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Run: pass
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); sys.modules['film']=sys.modules[__name__]
    import base, mortgage_acts as acts, people as Q, mortgage as PL
    base.reset(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); R=Run(); R.fr,R.T,R.sc,R.tick,R.A,R.vo,R.sid,R.s,R.shot,R.mode,R.light=fr,(lambda f:(f-1)/FPS),sc,[],{},shot.get('vo',[]),shot['id'],shot['s'],shot,mode,{}
    cam=getattr(acts,shot['id'])(R); T=R.T
    cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',6.3); cd.dof.aperture_blades=9; cd.clip_start=.03; cd.clip_end=400; lq=None; cv=lambda v,t:V(ev(v,t))
    for f in fr:
        t=T(f); P,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.5)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*ev(cam['shake'],t)
        P=P+wob; fo=cam['focus']; fp=R.A[fo].mouth(t) if isinstance(fo,str) else cv(fo,t); r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if 'roll' in cam: r=r@Quaternion((0,0,1),math.radians(ev(cam['roll'],t)))
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.dof.focus_distance=max(.1,(fp-P).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    k=cam.get('fill',.35)
    if k:
        import shop; ft=cam.get('fillt',shot['s']/2); c0=cv(cam['at'],ft); foc=R.A[cam['focus']].mouth(ft) if isinstance(cam['focus'],str) else cv(cam['focus'],ft); d=foc-c0; side=d.cross(V((0,0,1))).normalized(); D_=min(d.length,3.); shop.area(tuple(foc-d.normalized()*D_*.9+side*-.55*D_+V((0,0,.42*D_))),tuple(foc),.6*D_,7.*k*D_*D_*4,(1,.95,.88))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.resolution_percentage=100; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=False; sc.world.cycles.sampling_method='NONE'; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; sc.world.light_settings.distance=3.; sc.world.light_settings.ao_factor=cam.get('ao',.62)
    if shot['size'] not in('Close-up','Medium close-up'):
        for o in bpy.data.objects:
            if any(m.type=='ARMATURE' for m in o.modifiers):
                for m in o.modifiers:
                    if m.type=='SUBSURF': m.show_render=False
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=cam.get('exposure',-.10); r.image_settings.file_format='PNG'; r.image_settings.compression=15; return sc,N,R
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); p.add_argument('--every',type=int,default=1); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        try: sc,N,R=build(shot,a.mode,fr)
        except Exception:
            import traceback; print('FAILED',shot['id']); traceback.print_exc(); continue
        print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{OUT}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or range(1,N+1,a.every):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); [g((f-1)/FPS) for g in R.tick]; sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
