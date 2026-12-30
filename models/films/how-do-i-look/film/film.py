"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders HOW DO I LOOK?  MODE: board | test | draft. Pictures already on disk are skipped."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector; pi=math.pi; OUT=os.environ.get('FILM_OUT','~/w/out')
QUALITY={'board':dict(res=(960,540),spp=10),'test':dict(res=(384,216),spp=2),'draft':dict(res=(960,540),spp=3)}
import shots as SH, lips
from shots import SHOTS, ev
from motion import curve, smooth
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
def face(h,a,fr,vo,w,T):
    import cyclops as CY
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        if w=='c':
            u=ev(a.get('lid',32),t) if isinstance(a.get('lid',32),list) else a.get('lid',32); val.update(CY.lid_weights('lidU',u+(-31-u)*bl)); val.update(CY.lid_weights('lidL',-31+6*bl)); val['gaze_x']=.35*math.sin(t*.9+1); val['gaze_z']=.12+.2*math.sin(t*.6)
        elif w=='w': b=max(bl,val.get('blink',0)); val['blinkA']=2*b if b<.5 else 2-2*b; val['blink']=max(0,2*b-1); val['shock']=val.get('shock',0)*(1-b)
        else: val['blink']=min(1,max(bl,val.get('blink',0)))
        if w=='w' and a.get('look')=='neck': L=h.parts['lashes']; L.hide_render=val.get('down',0)<.75; L.keyframe_insert('hide_render',frame=f)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=3; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Run: pass
def sit(t,s,G,P):
    for S in('Left','Right'): r=Matrix.Rotation(math.radians(-84),3,'X'); s._turn(G,P,S+'UpLeg',r); s._turn(G,P,S+'Leg',r.inverted())
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import base, shop as S, wear as W, actor as X, people as Q, props as K, nana as NA, crowd as CR, bar as B, animals as AN, snail as SN, deli as D
    base.reset(); K._c.clear(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); R=Run(); R.fr,R.T,R.sc,R.tick,R.A,R.S,R.W,R.D,R.Q,R.base,R.X,R.B=fr,T,sc,[],{},S,W,D,Q,base,X,B; R.key,R.hide=key,hide; R.shot=shot; R.mode=mode
    S.build(**shot.get('room',{}))
    MAKE=dict(c=W.cyc,w=W.wit,h=lambda l:W.hem(),n=lambda l:NA.nana(),k=lambda l:CR.kaylee(),e=lambda l:CR.nelson(),d=lambda l:W.dummy())
    for w,d in shot.get('who',{}).items():
        d=dict(d); h=MAKE[w](d.get('look')); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); hh=h.rig.data.bones['Hips'].head_local.z-h.ground
        if d.get('sit'): d['post']=sit; d['z']=.50-hh; d['pin']=True; d['floor']=False
        kw={x:d[x] for x in('time','t0','look_at','lean','floor','z','root','hands','pin','path','post','fling') if x in d}
        if 'look_at' in kw: kw['look']=kw.pop('look_at')
        a=X.Actor(h,d['clip'],at=d.get('at',(0,0)),yaw=d.get('yaw',0),**kw); a.d=d
        if d['clip'] in X.WALK: a.turn=0.
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2)
        a._memo.clear(); R.A[w]=a; pass
    for w,a in R.A.items():
        a.bake(fr); face(a.p,a.d,fr,vo,w,T)
        if w=='w': a.p.gaze(fr,T,a.d.get('gaze',lambda t:(3*math.sin(t*1.7),2*math.sin(t*1.1)))); a.p.pupil(fr,T,a.d.get('pupil',lambda t:1.))
    # ---- the snail, in the background, on the runway, all film long
    if 'snail' in shot:
        d=dict(yaw=0,v=.05,z=S.RZ,blinks=[1.4]); d.update(shot['snail']); s=SN.Snail(d); s.bake(fr,T,[]); R.snail=s; du=W.dummy(); W_=lambda t:s.world(t); a=X.Actor(du,'77_02',t0=1.,time=0.,at=(0,0)); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a.world=lambda t=None,a=a:W_(a.tw if t is None else t)@Matrix.Translation((0,.20,.335-du.ground)); a._memo.clear(); a.bake(fr); R.dummy=a
    if 'goat' in shot:
        d=shot['goat']; o=B.goat(False); B.tie(o); o.rotation_mode='XYZ'; o.location=d.get('at',(2.35,-.25,0)); o.rotation_euler=(0,0,math.radians(d.get('yaw',-90))); R.goat=o; kb=o.data.shape_keys.key_blocks
        for f in fr:
            for x in('turn','nod'): kb[x].value=ev(d[x],T(f)) if x in d else .1*math.sin(T(f)*1.3+2*(x=='nod')); kb[x].keyframe_insert('value',frame=f)
    if 'do' in shot: shot['do'](R)
    for bl in shot.get('blast',[]):
        b=dict(bl); a=R.A.get('c'); to=b.pop('to'); t0=b.pop('t0'); kw=dict(dur=.45,speed=5.5,floor=.012); kw.update(b); fw=lambda t:a.world(t).to_3x3()@V((0,-1,0)); src=b.get('src') or (lambda t:a.mouth(t)+fw(t)*.02+V((0,0,-.012))); kw.pop('src',None)
        if 'stick' in kw: kw['stick']=(R.A[kw['stick'][0]],kw['stick'][1])
        D.burst(fr,T,t0,src,(lambda t:V(to(t,R))) if callable(to) else (lambda t:V(to)),**kw)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',6.3); cd.dof.aperture_blades=9; cd.clip_start=.02; lq=None; cv=lambda v,t:V(ev(v,t))
    for f in fr:
        t=T(f); P,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.35)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*ev(cam['shake'],t)
        P=P+wob; fo=cam['focus']; fp=R.A[fo].mouth(t) if isinstance(fo,str) else cv(fo,t); r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.dof.focus_distance=max(.1,(fp-P).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    ft=shot.get('fillt',0); c0=cv(cam['at'],ft); foc=R.A[cam['focus']].mouth(ft) if isinstance(cam['focus'],str) else cv(cam['focus'],ft); d=foc-c0; side=d.cross(V((0,0,1))).normalized(); D_=min(d.length,3.); k=shot.get('fillk',1.); S.area(tuple(foc-d.normalized()*D_*.9+side*-.55*D_+V((0,0,.42*D_))),tuple(foc),.6*D_,7.*k*D_*D_,(1,.95,.88))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=32; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=False; sc.world.cycles.sampling_method='NONE'; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; sc.world.light_settings.distance=3.; sc.world.light_settings.ao_factor=.55
    if shot['size'] not in('Close-up','Extreme close-up'):
        for o in bpy.data.objects:
            if any(m.type=='ARMATURE' for m in o.modifiers):
                for m in o.modifiers:
                    if m.type=='SUBSURF': m.show_render=False
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',-.12); r.image_settings.file_format='PNG'; r.image_settings.compression=15; return sc,N,R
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
