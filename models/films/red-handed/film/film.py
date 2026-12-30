"""film.py MODE [--shot S01,S02] [--at t1,t2] [--res 960x540] [--spp 4] [--threads 2] : renders RED-HANDED.
MODE: board (single stills, the shot's `board` times) | test (small, every --every pictures) | draft (every picture; those on disk are skipped, so it can stop and go on, and run several times at once)."""
import bpy, sys, os, math, random, time, argparse, numpy as np
from mathutils import Vector, Matrix, Quaternion
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from motion import curve, smooth
FPS=24; BT=.5
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
QUALITY=dict(board=((960,540),12),test=((384,216),3),draft=((960,540),4))
from shots import SHOTS,START
ev=lambda v,t:v(t) if callable(v) else curve([[a,list(b) if isinstance(b,(list,tuple)) else b] for a,b in v],t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); L=[]; t=r.uniform(.3,1.8)
    while t<s: L.append(t); t+=r.uniform(1.3,2.8)
    return L
def make(w,d):
    """c the Cheeto Clown, k the officer, j his partner, g Granny, z the Zebra, o Tony's cook"""
    import people as PE, oldcast as OC, uniform as U, noise as NO, crowd as CR
    if w=='c': h=OC.clown()
    elif w=='k': h=NO.hecop()
    elif w=='j': h=U.cop()
    elif w=='g': h=CR.granny()
    elif w=='z': import zebra; h=zebra.zebra()
    elif w=='o': import pizza; h=pizza.cook(d)
    if not hasattr(h,'sk_mouth'):
        try: h.sk_mouth=PE.mouth_point(h)
        except Exception: b=h.rig.data.bones['Head']; h.sk_mouth=b.head_local+V((0,-.10,.06))
    return h
def face(h,d,fr,vo,w,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d['blinks']])*1.4)
        for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        if w=='z': val['blink']=min(1,max(bl,val.get('blink',0))); val['lid']=val.get('lid',.25)*(1-bl)
        else: val['blink']=min(1,max(bl,val.get('blink',0)))
        if 0: val['sway']=.45*math.sin(t*1.9)+.25*math.sin(t*4.3+1)+.5*loud*math.sin(t*17); val['frown']=val.get('frown',0)*(1-bl); val['smile']=val.get('smile',0)*(1-bl)
        for ob in h.parts.values():
            if getattr(ob.data,'shape_keys',None):
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    if kb.name[:3]=='wag': continue
                    kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def headm(a,t): G,P=a.solve(t); return a.world(t)@Tr(P['Head'])@G['Head'].to_4x4()@Tr(-a.head['Head'])
def gunner(d,base):
    """his revolver arm on top of whatever he is dancing. gun=dict(to=point or f(t), up=second it rises, down=, hold=1, shots=[...])"""
    import shrimp as S
    g=d['gun']; kick=lambda t:max([0]+[math.exp(-(t-b)*9)*min(1,(t-b)/.03) for b in g.get('shots',[]) if t>=b])
    def go(t,a):
        o=base(t,a) if base else {}; G,P=a.solve(t); W=a.world(t); sh=W@P['RightArm']; u=1. if g.get('hold') else smooth((t-g['up'])/g.get('dur',.22)) if 'up' in g else 0.
        if 'down' in g: u*=1-smooth((t-g['down'])/.4)
        fw=W.to_3x3()@V((0,-1,0)); tg=V(ev(g['to'],t)); lo=sh+fw*.62-V((0,0,1.15)); q=lo.lerp(tg,u); q=sh+(q-sh).normalized()*max(1.,(q-sh).length); D=(q-sh).length; k=kick(t); r=S.aim_hand(sh,q+V((0,0,.5*k*D)),(.36+.20*u)-.06*k,pole=(0,.2,-1)); r['w']=max(u,g.get('carry',1.)); o['Right']=r; return o
    return go
def build(shot,mode,frames,res,spp):
    import base; sc=base.fresh()
    import place as PL, people as Q, food as FD, props as K, actor as X, spag, noir as N, folk as FO, lrset as LS, setpieces as SP, rh as RH, rugs as RG
    K._c.clear(); FD.reset(); LS.clear(); sc=bpy.context.scene; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); TICK=[]; b0=shot.get('beat')
    beat=lambda t:(b0 if b0 is not None else 0)+t/BT
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    class R: pass
    R.fr=fr; R.T=T; R.key=key; R.hide=hide; R.A={}; R.TICK=TICK; R.shot=shot; R.beat=beat; A=R.A
    # ---- the place
    st=dict(shot['set']); cross=st.pop('cross',None); PL.street(res,spp,**st); cross and RH.crossing(*cross)
    if st.get('near'): RH.bounce(shot.get('bounce',1.))
    # ---- people
    for w in 'ckjgzo':
        if w not in shot: continue
        d=shot[w]; h=make(w,d); R.h=h
        if w=='c': RH.handcolor(h,RH.ORANGE,1.,d.get('paint'),R)
        if w=='o' and 'paint' in d: RH.handcolor(h,RH.RED,1.,d['paint'],R)
        for k in d.get('stuck',[]):
            q=RH.onbody(h,**{x:y for x,y in k.items() if x!='t'})
            if 't' in k: [hide(q,T(f)>=k['t'],f) for f in fr]
        d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); kw={}; seq=d.get('seq'); z=d.get('z',0.)
        for k in('dance','hands','root','look','lean','fling','travel','plant','floor','pin','curl'):
            if k in d: kw[k]=d[k]
        if 'move' in d: r0=kw.get('root'); mv=d['move']; kw['root']=(lambda r0,mv:lambda t:tuple(p+q for p,q in zip(r0(t) if r0 else (0,0,0),mv(t))))(r0,mv)
        kw.setdefault('plant',True); a=X.Actor(h,d.get('clip','77_02'),at=d['at'],yaw=d.get('yaw',0),z=z,t0=d.get('t0',2.2),time=d.get('time',.25 if 'clip' not in d else 1.),**kw); a.d=d; P0,D0=a.c.sample(a.ct(0))
        if 'walkc' in d: v=a.c.sample(d['walkc'][1])[0][0]-a.c.sample(d['walkc'][0])[0][0]
        elif 'walk' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['walk']); v=j-i
        else: v=D0[0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); 
        face(h,d,fr,vo,w,T)
    for g in shot.get('do',[]): g(R)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=base.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',8); cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=2000; cd.sensor_width=36; lq=None; SHK=shot.get('thud',[])
    for f in fr:
        t=T(f); pos,look=V(ev(cam['at'],t)),V(ev(cam['look'],t)); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*cam.get('shake',.014); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e+V((math.sin(t*1.7),math.sin(t*1.3+2),math.sin(t*2.1+4)))*cam.get('hand',.004); P=pos+wob; fo=cam.get('focus'); fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo) if fo else look; r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if not isinstance(cam['lens'],(list,tuple)) else curve(cam['lens'],t); cd.dof.focus_distance=max(.1,(fp-P).length); cd.keyframe_insert('lens',frame=f)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if 1:     # a soft light that goes with the camera, so that faces are not in shade
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=2.2; l.energy=shot.get('fill',60); l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.parent=o; lo.location=(0,.9,.2); lo.rotation_euler=(math.radians(-9),0,0)
    r=sc.render; cy=sc.cycles; r.resolution_x,r.resolution_y=res; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=int(os.environ.get('MB','3')); cy.diffuse_bounces=1; cy.glossy_bounces=int(os.environ.get('GB','2')); cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.use_light_tree=False; cy.adaptive_min_samples=3; cy.light_sampling_threshold=.05
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(1 if mode!='test' else 0,m.render_levels)
    if mode!='board':
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.node_tree else ()):
                if n.type=='TEX_NOISE' and not n.inputs['Detail'].is_linked: n.inputs['Detail'].default_value=min(2.5,n.inputs['Detail'].default_value)
    r.use_motion_blur=False; r.use_persistent_data=True; v=sc.view_settings; v.view_transform='AgX'; v.look=os.environ.get('LOOK','AgX - Punchy'); v.exposure=shot.get('exposure',.48); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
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
        sc,go,_=build(shot,a.mode,fr,res,spp); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in todo:
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            t=time.time(); go(f); sc.render.filepath=f'{out}/tmp{os.getpid()}.png'; bpy.ops.render.render(write_still=True); os.replace(f'{out}/tmp{os.getpid()}.png',pth); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
