"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders PORTABLE. MODE: board | draft | final. Re-running skips pictures already on disk."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(960,540),spp=20),'draft':dict(res=(864,486),spp=8),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS, cM
from motion import curve
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import cast as C, gear as G, actor as X, props as K, fx, people as Q
    K._c.clear(); K._c; sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); xr='xray' in shot
    if not xr: G.room(); G.light()
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def actor(h,d,who):
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','fling','hands','pin') if x in d}; a=X.Actor.__new__(X.Actor); a.busy=None; a.d=d
        a.__init__(h,d['clip'],at=d.get('at',(0,0)),yaw=d['yaw'],**kw); solve=a.solve; hf=a.k.get('hands')
        if hf:   # the hands ask where the console is while the pose is half solved
            def hands(t,s):
                s.busy=s._memo[round(t*2400)]
                try: return hf(t,s)
                finally: s.busy=None
            a.k['hands']=hands
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        elif 'aim' in d:   # the kicking leg points along the yaw
            Ps,D=a.c.sample(a.ct(d['aim'])); i=int(a.ct(d['aim'])/a.c.dt); L=a.c.P[i]; F={S:L[a.c.i[S+'Foot']]-L[0] for S in('Left','Right')}; a.leg=max(F,key=lambda S:np.hypot(*F[S][:2])); v=F[a.leg]; print('kicks with',a.leg,v.round(2))
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear()
        if 'turnkeys' in d: w0=a.world; b=a.yaw; a.world=lambda t=None:(setattr(a,'yaw',b+math.radians(curve(d['turnkeys'],a.tw if t is None else t))),w0(t))[1]
        return a
    man=kick=None
    if 'man' in shot: h=C.gamer(); man=actor(h,shot['man'],'p')
    if 'kick' in shot: hk=C.kicker(); kick=actor(hk,shot['kick'],'k')
    if 'hit' in shot:   # put the sole of his shoe on the other man's face
        t=shot['hit']; mouth=man.mouth(t-.01)+V((0,-.03,.03)); toe,heel=(kick.point(kick.leg+'Foot',kick.head[kick.leg+'ToeBase'],t),kick.point(kick.leg+'Foot',kick.head[kick.leg+'Foot'],t)); d=mouth-(toe*.6+heel*.4+V((0,.03,0))); kick.at+=V((d.x,d.y,0)); dz=d.z; print('kick lift',round(dz,3),'mouth',tuple(round(x,2) for x in mouth)); fly=shot['kick']['fly']; kick.k['root']=lambda t:(0,curve(fly,t),dz+.16*SH.smooth((t-1.08)/.45)); kick._memo.clear(); shot['at_hit']=mouth
    for a,who,d in((man,'p',shot.get('man')),(kick,'k',shot.get('kick'))):
        if a: a.bake(fr); C.face(a.p,d,fr,vo,who)
    if man:
        c=G.console(); st=G.Strap(); h=man.head; nk=h['Neck']; back=[('Neck',V((sx*.085,nk.y-.005,nk.z+.018))) for sx in(-1,1)]; bk=('Neck',V((0,nk.y+.080,nk.z+.045))); fr_=[('Spine2',V((sx*.115,nk.y-.115,nk.z-.075))) for sx in(-1,1)]
        for f in fr:
            t=T(f); M=cM(man,t); key(c,M,f); p=lambda b:man.point(b[0],b[1],t); lug=lambda sx:M@V((-sx*.455,.16,.058)); a,b=lug(-1),lug(1)   # his right first
            st.key([a,a.lerp(p(fr_[0]),.5),p(fr_[0]),p(back[0]),p(bk),p(back[1]),p(fr_[1]),b.lerp(p(fr_[1]),.5),b],f)
    if 'small' in shot:
        c=G.console(); s=.155
        for f in fr:
            t=T(f); M=kick.grip('Right',t); R=Matrix(((-1,0,0),(0,.25,.97),(0,-.97,.25))).transposed().to_4x4()
            key(c,Matrix.Translation(M.translation+V((.035,-.030,.040)))@Matrix.Rotation(.25,4,'Z')@Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))),f,s)
            for o in [c]+list(c.children): o.hide_render=t<shot['small']; o.keyframe_insert('hide_render',frame=f)
    for d in shot.get('rings',[]): fx.ring(dict(d,at=shot['at_hit']),fr,T)
    if 'dust' in shot:
        rng=random.Random(4); m=Q.mat('Dust',(.55,.50,.44),.9)
        for i in range(70):
            o=Q.prim('sph',V((0,0,0)),(.012,)*3,m,bevel=0,seg=8); a=rng.uniform(0,6.28); v=rng.uniform(.8,2.6); up=rng.uniform(.4,1.7); z0=.03; p0=V((rng.uniform(-.6,.6),rng.uniform(.1,1.6),z0))
            for f in fr: t=max(0,T(f)-shot['dust']); o.location=p0+V((math.cos(a)*v*t*math.exp(-t),math.sin(a)*v*t*math.exp(-t),max(0,up*t-2.4*t*t))); o.hide_render=T(f)<shot['dust'] or o.location.z<=z0 and t>.1; o.keyframe_insert('location',frame=f); o.keyframe_insert('hide_render',frame=f)
    if 'glow' in shot:   # the screen lights his face from below
        G.area((0,-.62,1.14),(0,-.05,1.60),.55,14*shot['glow'],(.62,.82,1.))
    if xr:
        w=bpy.data.worlds.new('X'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.002,.006,.018,1); body=G.glass('XBody',(.12,.42,1.),.42,.012,1); gear=G.glass('XGear',(.10,.35,.9),.30,.006,1)
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.data.materials:
                g=o.parent is None or o.parent.name.startswith('Console')
                if o.name in('eyes','eyelashes','hair','eyebrows','teeth','tongue') or o.type=='FONT': o.hide_render=True
                for i in range(len(o.data.materials)): o.data.materials[i]=gear if g else body
        bm=G.bone_mat(); n=23; B=[G.vertebra(i,bm) for i in range(n)]; H=man.head; line=[('Hips',H['Hips']+V((0,.055,-.02))),('Spine',H['Spine']+V((0,.070,.0))),('Spine1',H['Spine1']+V((0,.080,0))),('Spine2',H['Spine2']+V((0,.085,.02))),('Neck',H['Neck']+V((0,.035,.0))),('Head',H['Head']+V((0,.02,.03)))]; big=shot['xray']; pop=[.35+i*.040 for i in range(n)]
        star=[Q.prim('box',V((0,0,0)),(.006,.006,.12),Q.mat('Spark',(1,.75,.2),.4,emit=9),bevel=0) for _ in range(14)]
        ribs=[]
        for i in range(8,18):
            k=1-abs(i-12)/11; pts=[(.125*k*math.sin(a)*sx,.02-.105*k*(1-math.cos(a)),-.055*math.sin(a/2)) for sx in(1,) for a in [math.radians(x) for x in range(-150,151,12)]]; me=S_curve(pts,.0042,bm); o=Q.link(bpy.data.objects.new('rib',me)); ribs.append((i,o))
        for f in fr:
            t=T(f); P=G.rail([man.point(b,p,t) for b,p in line],n); R=man.world(t).to_3x3(); mats=[]
            for i,o in enumerate(B):
                u=(P[min(n-1,i+1)]-P[max(0,i-1)]).normalized(); x=R@V((1,0,0)); y=u.cross(x).normalized(); x=y.cross(u); M=Matrix((x,y,u)).transposed().to_4x4(); e=t-pop[i]; j=.016*math.exp(-7*e)*math.cos(38*e)*(-1)**i if e>0 else 0; e2=t-big; z=0
                if e2>0: j+=.030*math.exp(-1.2*e2)*math.sin(i*1.35+1)*(1+.4*math.cos(30*e2)*math.exp(-6*e2)); 
                if i==9 and e2>0: z=.11*(1-math.exp(-9*e2))
                M.translation=P[i]+x*j+y*(abs(j)*.6+z); key(o,M@Matrix.Rotation(j*14,4,'Y'),f); hot=max(math.exp(-6*e) if e>0 else 0,(1 if i in(8,9,10) else .35)*math.exp(-1.1*e2) if e2>0 else 0); o.color=(.70+1.8*hot,.88*(1-.92*min(1,hot)),1-.97*min(1,hot),1); o.keyframe_insert('color',frame=f); mats.append(M)
            for i,o in ribs: key(o,mats[i],f)
            c0=mats[9].translation
            for i,o in enumerate(star):
                a=6.283*i/14; e2=t-big; on=0<=e2<.42; d=V((.25*math.sin(i*2.),math.cos(a),math.sin(a))).normalized(); key(o,Matrix.Translation(c0+d*(.10+.62*(1-math.exp(-6*max(0,e2)))))@d.to_track_quat('Z','X').to_matrix().to_4x4(),f,max(.01,1.6*(1-e2/.42)) if on else .001); o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    cam=shot['cam']; c=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.dof.use_dof=True; c.dof.aperture_fstop=cam['fstop']; c.dof.aperture_blades=9; c.clip_start=.02; ev=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None
    for f in fr:
        t=T(f); pos,look=ev(cam['at'],t),ev(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.005*cam.get('hand',.4)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        P=pos+wob; fo=cam['focus']; fp=man.mouth(t) if fo=='man' else kick.mouth(t) if fo=='kick' else cM(man,t).translation if fo=='con' else V(fo); r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; c.lens=cam['lens']; c.dof.focus_distance=max(.1,(fp-P).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): G.area(*l)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    if xr: cy.transparent_max_bounces=48; cy.max_bounces=3; cy.use_denoising=True
    r.use_motion_blur=mode!='board' and shot['id'] not in('S01','S10','S11','S06'); r.motion_blur_shutter=.5; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.55); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def S_curve(pts,r,m): import setpieces as S; return S.curves([(pts,False)],r,m,'rib')
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args(); import gear as G
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        f0=round(SH.START[shot['id']]*FPS)
        for f in fr or range(1,N+1):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); G.show(f0+f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
