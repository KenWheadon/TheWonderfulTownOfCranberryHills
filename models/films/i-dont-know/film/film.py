"""film.py MODE [--shot S01,S02] [--at t1,t2] [--res 960x540] [--spp 4] [--threads 2] : renders the film that shots.py describes, in the places and with the people of place.py.
MODE: board (single stills, the shot's `board` times) | test (small, every --every pictures) | draft (every picture; those on disk are skipped, so it can stop and go on, and run several times at once)."""
import bpy, sys, os, math, random, time, argparse, numpy as np
from mathutils import Vector, Matrix, Quaternion
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from motion import curve, smooth
from beats import BT, FPS
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
QUALITY=dict(board=((960,540),10),test=((384,216),2),draft=((960,540),4))
from shots import SHOTS,START,ev
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); L=[]; t=r.uniform(.3,1.8)
    while t<s: L.append(t); t+=r.uniform(1.5,3.2)
    return L
def lipsync(d,vo,w,t,gain=1.1,jaw=.5):
    import lips
    v,loud=lips.mouth(vo,t,w); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],jaw*loud*(1-cl)*(1-.7*v['oo']))
    for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
    for a,b in d.get('chew',[]):
        if a<=t<=b: u=max(0,math.sin((t-a)*2*pi*2.4)); val['aa']=max(val['aa'],.36*u); val['mm']=max(val['mm'],.8*(1-u))
    return val,loud
def face(h,d,fr,vo,w,T):
    import cyclops as CY
    for f in fr:
        t=T(f); val,loud=lipsync(d,vo,w,t,d.get('lips',1.1),d.get('jaw',.5)); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d['blinks']])*1.4)
        if d.get('kind')=='cyclops': u=ev(d.get('lid',32),t); val.update(CY.lid_weights('lidU',u+(-31-u)*bl)); val.update(CY.lid_weights('lidL',-31+6*bl)); val['gaze_x']=.35*math.sin(t*.9+1); val['gaze_z']=.12+.2*math.sin(t*.6)
        else: val['blink']=min(1,max(bl,val.get('blink',0)))
        if 'lidU1' in h.parts: import jugg; val.update(jugg.lids(val,val['blink']))
        for ob in h.parts.values():
            if getattr(ob.data,'shape_keys',None):
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    if kb.name[:3]=='wag': continue
                    kb.slider_min=-1; kb.slider_max=3; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def headm(a,t): G,P=a.solve(t); return a.world(t)@Tr(P['Head'])@G['Head'].to_4x4()@Tr(-a.head['Head'])
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f):
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def gunner(d,base):
    """his revolver arm on top of whatever else he does. gun=dict(to=point or f(t), up=second it rises, down=, hold=1, shots=[...])"""
    import shrimp as S
    g=d['gun']; kick=lambda t:max([0]+[math.exp(-(t-b)*9)*min(1,(t-b)/.03) for b in g.get('shots',[]) if t>=b])
    def go(t,a):
        o=base(t,a) if base else {}; G,P=a.solve(t); W=a.world(t); sh=W@P['RightArm']; u=1. if g.get('hold') else smooth((t-g['up'])/g.get('dur',.22)) if 'up' in g else 0.
        if 'down' in g: u*=1-smooth((t-g['down'])/.4)
        if u<=0 and g.get('rest'): return o
        fw=W.to_3x3()@V((0,-1,0)); tg=V(ev(g['to'],t)); lo=sh+fw*.62-V((0,0,1.15)); q=lo.lerp(tg,u); q=sh+(q-sh).normalized()*max(1.,(q-sh).length); D=(q-sh).length; k=kick(t); r=S.aim_hand(sh,q+V((0,0,.5*k*D)),(.36+.20*u)-.06*k,pole=(0,.2,-1)); r['w']=1.; o['Right']=r; return o
    return go
class Run: pass
def build(shot,mode,frames,res,spp):
    import base; sc=base.fresh()
    import place as PL, people as Q, props as K, actor as X, dance as DA, noon as NN
    K._c.clear(); sc=bpy.context.scene; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); b0=shot.get('beat')
    R=Run(); R.fr=fr; R.T=T; R.key=key; R.hide=hide; R.A={}; R.TICK=[]; R.shot=shot; R.beat=lambda t:(b0 or 0)+t/BT; R.res,R.spp,R.sc,R.vo=res,spp,sc,vo; A=R.A
    PL.build(R,**shot.get('set',{}))
    for w,d in shot.get('who',{}).items():
        h=PL.make(w[0],d); w0=w[0]
        if not hasattr(h,'sk_mouth'):
            try: h.sk_mouth=Q.mouth_point(h)
            except Exception: b=h.rig.data.bones['Head']; h.sk_mouth=b.head_local+V((0,-.10,.06))
        d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); d['kind']=PL.KIND.get(w0); kw={}; seq=d.get('seq')
        if seq is not None: kw.update(DA.routine([(q,n) for q,n in seq],b0 or 0,d.get('ph',0),d.get('k',1.),arms=d.get('arms'),start=d.get('start',0.)))
        for k in('dance','hands','root','look','lean','fling','post','pin','floor'):
            if k in d: kw[k]=d[k]
        if 'move' in d: r0=kw.get('root'); mv=d['move']; kw['root']=(lambda r0,mv:lambda t:tuple(p+q for p,q in zip(r0(t) if r0 else (0,0,0),mv(t))))(r0,mv)
        if 'gun' in d: kw['hands']=gunner(d,kw.get('hands'))
        kw.setdefault('plant',True); a=X.Actor(h,d.get('clip','77_02'),at=d['at'],yaw=d.get('yaw',0),z=d.get('z',0.),t0=d.get('t0',2.2),time=d.get('time',0.),**kw); a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items():
        h,d=a.p,a.d; a.bake(fr)
        if d['kind']=='noon':
            face(h,dict(d,face={}),fr,[],w[0],T); no=NN.Noon(h,h.eo)
            for f in fr:
                t=T(f); val,loud=lipsync(d,vo,w[0],t,1.05,.45); bl=max([0]+[1-abs(t-b)/.10 for b in d['blinks']]); no.pose(f,headm(a,t),ev(d.get('mins',300),t),look=ev(d.get('eyes',(0,0)),t),lid=min(1.02,ev(d.get('lid',.34),t)+.8*max(0,bl)),low=.28,brow=ev(d.get('brow',.1),t),by=ev(d.get('by',0),t),hat=ev(d.get('hat',(0,0)),t),val={k:x for k,x in val.items() if k in NN.KEYS},t=t)
        else: face(h,d,fr,vo,w[0],T)
        if d['kind']=='doreen':
            for i in range(5):
                B=NN.Bee(i)
                for f in fr: B.key(f,headm(a,T(f))@h.hivec,T(f)+7)
    for w,a in A.items():
        if 'gun' not in a.d: continue
        import shrimp as S, noir as N, food as FD
        D=a.d['gun']; g=S.revolver(); star=N.star()
        for f in fr:
            t=T(f); M=S.gun_matrix(a,t); key(g,M,f); on=[b for b in D.get('shots',[]) if 0<=t-b<.085]; key(star,M@Tr(S.MUZZLE)@R_(f*1.3,'Y'),f,1. if on and t-on[0]<.045 else .6); hide(star,bool(on),f); hide(g,D.get('from',-9)<=t<D.get('until',99),f)
        for i,b in enumerate(D.get('shots',[])): mz=S.gun_matrix(a,b)@S.MUZZLE; dr=(S.gun_matrix(a,b).to_3x3()@V((0,-1,0))); FD.flash(fr,T,b,mz+dr*.10,160); FD.puff(fr,T,b+.03,mz+dr*.08,D.get('puff',.17),6,3+i,(.75,.75,.78),life=1.1)
    for g in shot.get('do',[]): g(R)
    PL.after(R)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=base.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',8); cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=500; cd.sensor_width=36; lq=None; SHK=shot.get('thud',[])
    for f in fr:
        t=T(f); pos,look=V(ev(cam['at'],t)),V(ev(cam['look'],t)); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*cam.get('shake',.014); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e+V((math.sin(t*1.7),math.sin(t*1.3+2),math.sin(t*2.1+4)))*cam.get('hand',.004); P=pos+wob; fo=cam.get('focus'); fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo) if fo else look; r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t); cd.dof.focus_distance=max(.1,(fp-P).length); cd.keyframe_insert('lens',frame=f)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if shot.get('fill',1):     # a soft light that goes with the camera, so that faces are not in shade
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=1.6; l.energy=shot.get('fill',PL.FILL); l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.visible_glossy=False; lo.parent=o; lo.location=(0,.7,.2); lo.rotation_euler=(math.radians(-9),0,0)
    r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; r.resolution_x,r.resolution_y=res; r.resolution_percentage=100; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=False; cy.adaptive_min_samples=3; cy.light_sampling_threshold=.05; sc.world.cycles.sampling_method='NONE'; cy.use_fast_gi=True; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; sc.world.light_settings.distance=3.; sc.world.light_settings.ao_factor=PL.AO
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(1 if shot['size'] in('Close-up','Extreme close-up') else 0,m.render_levels)
    if mode!='board':
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.node_tree else ()):
                if n.type=='TEX_NOISE' and not n.inputs['Detail'].is_linked: n.inputs['Detail'].default_value=min(2.5,n.inputs['Detail'].default_value)
    r.use_motion_blur=False; r.use_persistent_data=True; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',PL.EXPOSURE); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f): sc.frame_set(f); [x(T(f)) for x in R.TICK]
    return sc,go,NF
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--every',type=int,default=5); p.add_argument('--out',default=H_+'/../out'); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args(); res,spp=QUALITY[a.mode]; res=tuple(map(int,a.res.split('x'))) if a.res else res; spp=a.spp or spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        N=round(shot['s']*FPS); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True); t0=time.time(); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        elif a.mode=='test': fr=list(range(1,N+1,a.every))
        todo=fr or [f for f in range(1,N+1) if not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        try: sc,go,_=build(shot,a.mode,fr,res,spp)
        except Exception:
            import traceback; print('FAILED',shot['id'],flush=True); traceback.print_exc(); 
            if a.mode=='draft': sys.exit(1)
            continue
        print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in todo:
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            t=time.time(); go(f); sc.render.filepath=f'{out}/tmp{os.getpid()}.png'; bpy.ops.render.render(write_still=True); os.replace(f'{out}/tmp{os.getpid()}.png',pth); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
