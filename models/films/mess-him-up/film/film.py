"""film.py MODE [--shot S01,S02] [--at t1,t2] [--res 960x540] [--spp 4] [--threads 2] : renders MESS HIM UP.
MODE: board (single stills, the shot's `board` times) | test (small, every --every pictures) | draft (every picture; those on disk are skipped, so it can stop and go on, and run several times at once)."""
import bpy, sys, os, math, random, time, argparse, numpy as np
from mathutils import Vector, Matrix, Quaternion
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from motion import curve, smooth
from beats import FPS
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
QUALITY=dict(board=((960,540),12),test=((384,216),3),draft=((960,540),4))
from shots import SHOTS,STAINS
ev=lambda v,t:v(t) if callable(v) else curve([[a,list(b) if isinstance(b,(list,tuple)) else b] for a,b in v],t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); L=[]; t=r.uniform(.3,1.8)
    while t<s: L.append(t); t+=r.uniform(1.3,2.8)
    return L
def make(w):
    import folk as FO, paws as PW, frogs as FR
    h=dict(h=PW.man,g=FO.gymbro,b=lambda:FR.frog('boss'))[w]()
    if not hasattr(h,'sk_mouth'): import crowd as CR; CR.finish(h)
    return h
def face(h,d,fr,vo,w,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],(.75 if w=='g' else .5)*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d['blinks']])*1.4)
        for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        val['blink']=min(1,max(bl,val.get('blink',0)))
        for ob in h.parts.values():
            if getattr(ob.data,'shape_keys',None):
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=(lambda x:4*x*(1-x))(min(1,max(0,val.get(kb.name[3:],0)))) if kb.name[:3]=='mid' else val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def build(shot,mode,frames,res,spp):
    import base; sc=base.fresh()
    import place as PL, town as TW, food as FD, props as K, actor as X, snail as SN, lrset as LS, paws as PW, fight as FG, noir as N, opinion as OP
    K._c.clear(); FD.reset(); LS.clear(); sc=bpy.context.scene; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); TICK=[]
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    class R: pass
    R.fr=fr; R.T=T; R.key=key; R.hide=hide; R.A={}; R.TICK=TICK; R.shot=shot; R.paws={}; A=R.A
    st=shot['set']
    if st=='card': N.TITLE[:]=['MESS\nHIM UP',shot.get('size_',.24)]; N.card(res,spp)
    elif st=='space': OP.space()
    elif st=='sky': PL.sky(res,spp,**shot.get('sky_',{}))
    else:
        PL.street(res,spp,['PIANO LESSONS','DRY CLEANING','HATS AND LIDS','SOLE MATES','CLOCKS'],4.9,(-14,14),st.get('near',False),-2.6,props=False,sky_=st.get('sky')); R.shop=TW.PLACES['DRY CLEANING']
        for x in(-1.55,7.6,-9.5): o=LS.lamp()[0]; o.location=(x,4.15 if x==-1.55 else 2.5,PL.WK); R.lamp=o if x==-1.55 else R.__dict__.get('lamp')
        for i,x in enumerate((5.9,-6.1)): p=LS.planter()[0]; p.location=(x,4.4,PL.WK)
        R.bin=LS.bin_()[0]; R.bin.location=(-4.4,2.6,PL.WK); R.hyd=LS.hydrant()[0]; R.hyd.location=(-3.2,2.35,PL.WK)
    for w in 'hbg':
        if w not in shot: continue
        d=shot[w]; h=make(w); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); kw={k:d[k] for k in('dance','hands','root','look','lean','fling','plant','floor') if k in d}; kw.setdefault('plant',True)
        a=X.Actor(h,'77_02',at=d['at'],yaw=d.get('yaw',0),z=d.get('z',PL.WK),t0=2.2,time=0.,**kw); a.d=d; a.elbow=d.get('elbow',0); D0=a.c.sample(a.ct(0))[1]; v=D0[0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(h,d,fr,vo,w,T)
        if 'red' in d: FG.redden(h,fr,T,lambda t,d=d:ev(d['red'],t))
        if w=='b' and shot.get('hits'):
            FG.stain(h,STAINS,shot['hits'],fr,T)
        for f in fr:
            if 'until' in d:
                for n,o in h.parts.items(): (n in d.get('keep',())) or hide(o,T(f)<d['until'],f)
        for n in d.get('off',()): h.parts[n].hide_render=True
    if 'h' in A and shot.get('paws',1) is not None:
        pc=shot.get('paws',{}) or {}; t1=max(T(f) for f in fr)+.1; cols=[]
        if 'b' in A and shot.get('touch'): Q=FG.skin_points(A['b'],fr[0]); cols=[(-9,*Q)]
        if shot.get('own'): cols.append((shot['own'],*FG.skin_points(A['h'],min(fr,key=lambda f:abs(T(f)-shot['own'])),('body',))))
        for S_ in('Left','Right'):
            k=dict(L=.50,floor=PL.WK,t1=t1,cols=cols,damp=.984); k.update({q:x for q,x in pc.items() if q not in('Left','Right')}); k.update(pc.get(S_,{})); k.get('pose') is not None and hasattr(k['pose'],'R') and k.update(pose=k['pose'](R)); p=PW.Paw(A['h'],S_,**k); R.paws[S_]=p; TICK.append(p)
    if 'snail' in shot:
        d=dict(yaw=-90,v=.12,blinks=[1.1],z=PL.WK); d.update(shot['snail']); s=SN.Snail(d); s.bake(fr,T,[]); R.snail=s
    if 'wallet' in shot:
        w=FG.wallet(); at=shot['wallet']
        for f in fr: key(w,R.snail.world(T(f))@Tr((0,.20,.36))@R_(pi/2,'Z')@Matrix.Scale(1.5,4) if at=='snail' else Tr(at)@R_(.5,'Z')@Matrix.Scale(1.5,4),f)
        if at!='snail': hk=FG.hanky(at)
    for g in shot.get('do',[]): g(R)
    if 'b' in A and 'shoes_shoes01' in A['b'].d.get('off',()): FG.frogfeet(R)
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=base.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',8); cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=3000; cd.sensor_width=36; lq=None; SHK=shot.get('thud',[]); RUM=shot.get('rumble')
    for f in fr:
        t=T(f); pos,look=V(ev(cam['at'],t)),V(ev(cam['look'],t)); e=sum(math.exp(-(t-b)*(7))*(t>=b) for b in SHK)*cam.get('shake',.03)+(ev(RUM,t)*.018 if RUM else 0); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e+V((math.sin(t*1.7),math.sin(t*1.3+2),math.sin(t*2.1+4)))*cam.get('hand',.004); P=pos+wob; fo=cam.get('focus'); fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo) if fo else look; r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t); cd.dof.focus_distance=max(.1,(fp-P).length); cd.keyframe_insert('lens',frame=f)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if st not in('card','space'):
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=2.2; l.energy=shot.get('fill',60); l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.visible_glossy=False; lo.parent=o; lo.location=(0,.9,.2); lo.rotation_euler=(math.radians(-9),0,0)
    r=sc.render; cy=sc.cycles; r.resolution_x,r.resolution_y=res; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.use_light_tree=False; cy.adaptive_min_samples=3; cy.light_sampling_threshold=.05
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(1 if mode!='test' else 0,m.render_levels)
    if mode!='board':
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.node_tree else ()):
                if n.type=='TEX_NOISE' and not n.inputs['Detail'].is_linked: n.inputs['Detail'].default_value=min(2.5,n.inputs['Detail'].default_value)
    r.use_motion_blur=False; r.use_persistent_data=True; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; ex=shot.get('exposure',.25 if st!='card' else .4); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f):
        sc.frame_set(f); t=T(f); [x.tick(t) for x in TICK]; w=sum(6*math.exp(-(t-a)*k) for a,k in shot.get('white',[]) if t>=a-.001); v.exposure=ev(ex,t)+w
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
