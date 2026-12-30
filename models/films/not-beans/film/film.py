"""film.py MODE [--shot S01,S02] [--at t1,t2] [--res 960x540] [--spp 4] [--threads 2] : renders NOT BEANS.
MODE: board (single stills, the shot's `board` times) | test (small, every --every pictures) | draft (every picture; those on disk are skipped, so it can stop and go on, and run several times at once)."""
import bpy, sys, os, math, random, time, argparse, numpy as np
from mathutils import Vector, Matrix, Quaternion
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from motion import curve, smooth
from shots import SHOTS,START,FPS
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
QUALITY=dict(board=((960,540),10),test=((384,216),3),draft=((960,540),2))
ev=lambda v,t:v(t) if callable(v) else curve([[a,list(b) if isinstance(b,(list,tuple)) else b] for a,b in v],t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); L=[]; t=r.uniform(.6,2.2)
    while t<s: L.append(t); t+=r.uniform(2.0,4.0)
    return L
def make(w):
    import zebra as Z, cast3 as C3, noise as NO, people as PE
    h=dict(z=Z.zebra,b=C3.barb,w=C3.beanlady,q=NO.mime)[w]()
    if not hasattr(h,'sk_mouth'):
        try: h.sk_mouth=PE.mouth_point(h)
        except Exception: b=h.rig.data.bones['Head']; h.sk_mouth=b.head_local+V((0,-.10,.06))
    return h
def face(h,d,fr,vo,w,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*(1.1 if w=='z' else 1.) for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d['blinks']])*1.4)
        for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        val['blink']=min(1,max(bl,val.get('blink',0)))
        if w=='z': val['lid']=val.get('lid',.40)*(1-val['blink'])*(1-min(1,val.get('shock',0))); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if getattr(ob.data,'shape_keys',None):
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
        if hasattr(h,'extra_face'): h.extra_face(val,f)
def headm(a,t): G,P=a.solve(t); return a.world(t)@Tr(P['Head'])@G['Head'].to_4x4()@Tr(-a.head['Head'])
def bonem(a,t,b): G,P=a.solve(t); return a.world(t)@Tr(P[b])@G[b].to_4x4()@Tr(-a.head[b])
def trunk(fn,t):
    """where a point of the unicorn's body goes: world matrix of the trunk, for things on its back"""
    import unicorn as U
    p,xyz,hd,_=fn(t); R,J=U.frame_of(p,0); M=Matrix(R.tolist()).to_4x4(); M.translation=V((J*U.SIZE).tolist()); return Tr(xyz)@R_(math.radians(hd),'Z')@M
def build(shot,mode,frames,res,spp):
    import base; sc=base.fresh()
    import market as MK, cast3 as C3, props as K, food as FD, people as Q, actor as X, zebra as Z, house as HO, noir as N, unicorn as U, setpieces as SP, gear as G
    K._c.clear(); FD.reset(); base.reset(); MK._can.clear(); sc=bpy.context.scene; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); TICK=[]
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    class R: pass
    R.fr=fr; R.T=T; R.key=key; R.hide=hide; R.A={}; R.TICK=TICK; R.shot=shot; A=R.A; st=shot['set']; kw=dict(shot.get('st',{}))
    # ---- the place
    if st=='front': R.S=MK.front(res,spp,**kw)
    elif st=='aisle': R.S=MK.aisle(res,spp,**kw)
    elif st=='locks': R.S=MK.locks(res,spp,**kw)
    elif st=='yard': R.S=HO.yard(); sc=bpy.context.scene
    elif st=='pad': R.S=HO.pad(**kw)
    elif st=='card': N.TITLE[:]=['NOT\nBEANS',shot.get('size_',.26)]; N.card(res,spp); R.S={}
    if st in('yard','pad'): [R.S['door'](f,ev(shot.get('door',0.),T(f))) for f in(fr if 'door' in shot else fr[:1])]
    if st=='front':
        if 'belt' in shot:
            for f in fr: R.S['till'].ribs.location.x=ev(shot['belt'],T(f))%.13; R.S['till'].ribs.keyframe_insert('location',frame=f)
        if 'doors' in shot:
            for f in fr:
                for e,x,sx in R.S['door']: e.location.x=x+sx*1.18*ev(shot['doors'],T(f)); e.keyframe_insert('location',frame=f)
    # ---- people
    for w in 'zbwq':
        if w not in shot: continue
        d=shot[w]; h=make(w); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); kw={}
        for k in('hands','root','look','lean','fling','travel','floor','plant','pin','dance'):
            if k in d: kw[k]=d[k]
        if w!='z': kw.setdefault('plant',True)
        if w=='w':       # she stands in her can, and it slides
            zc=C3.HC+.01-(h.hipz+.8195); can=C3.beancan(); R.can=can; mv=d.get('slide',lambda t:(0.,0.,0.)); d['z']=zc; kw['plant']=False; kw['floor']=False
            def fl(t,mv=mv): x,y,tl=mv(t); return V((x,y,0)),Quaternion((0,1,0),tl)
            kw['fling']=fl
        a=X.Actor(h,d.get('clip','77_02'),at=d['at'],yaw=d.get('yaw',0),z=d.get('z',0.),t0=d.get('t0',2.2),time=d.get('time',.32 if w=='z' else .4),**kw); a.d=d; P0,D0=a.c.sample(a.ct(0))
        if 'walk' in d: i,j=(a.c.sample(x)[0][0] for x in d['walk']); v=j-i
        else: v=D0[0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(h,d,fr,vo,w,T)
        if w=='z' and d.get('noplume'): h.parts['zplume'].hide_render=True
        if w=='z' and d.get('cane',1):
            c=Z.cane(); R.cane=c; tl=d.get('tilt')
            for f in fr:
                t=T(f); M=a.grip(d.get('canehand','Right'),t); W=a.world(t).to_3x3(); up=W@V(tl(t)) if tl else V((0,0,1)); z=up.normalized(); fw=W@V((0,-1,0)); y=-(fw-z*fw.dot(z)).normalized(); x=y.cross(z); MM=Matrix((x,y,z)).transposed().to_4x4(); MM.translation=M.translation; key(c,MM,f)
        if w=='b':
            b=C3.badge(h); B0=b.matrix_world.copy()
            for f in fr: key(b,bonem(a,T(f),'Spine2')@B0,f)
        if w=='w':
            cp=C3.showercap(h); ya=R_(math.radians(d.get('yaw',0)),'Z')
            for f in fr: t=T(f); key(cp,headm(a,t),f); x,y,tl=mv(t); key(can,Tr((d['at'][0]+x,d['at'][1]+y,0))@R_(tl,'Y')@ya,f)
    # ---- the unicorn
    if 'u' in shot:
        d=shot['u']; fn=d['fn']; u=U.Unicorn(fn,FPS,fr,dens=d.get('dens',.7),warm=d.get('warm',.6)); R.u=u; idx=sorted(fr); full=list(range(fr[0],fr[-1]+1))
        it=dict(bill=lambda:SP.bill(.40,.17),opener=lambda:MK.opener(1.7))[d['mouth']]() if d.get('mouth') else None; R.item=it; want=[f for f in full if f in set(fr)]
        if it:
            for f,m,h_ in zip(want,u.mouth,u.headR):
                H4=Matrix(np.array(h_).tolist()).to_4x4(); H4=Matrix(tuple(tuple(r) for r in np.array(h_)[:3,:3])).to_4x4(); off=d.get('off',(0,0,0)); key(it,Tr(V(m.tolist()))@H4@Tr(off)@R_(math.radians(d.get('mz',0)),'Z')@R_(math.radians(d.get('mx',0)),'X')@Tr((-(d.get('mid',.20)),0,0)),f)
        class M_:
            def mouth(s,t): return V(u.mouth[min(range(len(want)),key=lambda i:abs(want[i]-(t*FPS+1)))].tolist())
        A['u']=M_()
    for g in shot.get('do',[]): g(R)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=base.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',8); cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=2000; cd.sensor_width=36; lq=None; SHK=shot.get('thud',[])
    for f in fr:
        t=T(f); pos,look=V(ev(cam['at'],t)),V(ev(cam['look'],t)); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*cam.get('shake',.014); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e+V((math.sin(t*1.7),math.sin(t*1.3+2),math.sin(t*2.1+4)))*cam.get('hand',.004); P=pos+wob; fo=cam.get('focus'); fp=A[fo].mouth(t) if isinstance(fo,str) else V(ev(fo,t)) if fo else look; r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if 'roll' in cam: r=r@Quaternion((0,0,1),math.radians(ev(cam['roll'],t)))
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if not isinstance(cam['lens'],(list,tuple)) else curve(cam['lens'],t); cd.dof.focus_distance=max(.1,(fp-P).length); cd.keyframe_insert('lens',frame=f)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if st!='card':     # a soft light that goes with the camera, so that faces are not in shade
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=1.6; l.energy=shot.get('fill',26); l.color=shot.get('fillc',(1,.95,.88)); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.visible_glossy=False; lo.parent=o; lo.location=(-.5,.7,.2); lo.rotation_euler=(math.radians(-9),math.radians(-6),0)
        for q in shot.get('extra',()): G.area(*q)
    r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; r.resolution_x,r.resolution_y=res; r.resolution_percentage=100; cy.samples=spp; cy.use_adaptive_sampling=True; cy.use_light_tree=False; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.adaptive_min_samples=3; cy.light_sampling_threshold=.05
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(1 if mode!='test' else 0,m.render_levels)
    if mode!='board':
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.node_tree else ()):
                if n.type=='TEX_NOISE' and not n.inputs['Detail'].is_linked: n.inputs['Detail'].default_value=min(2.5,n.inputs['Detail'].default_value)
    r.use_motion_blur=False; r.use_persistent_data=True; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',dict(yard=.35,pad=.15,card=.4,front=-.15,locks=-.15,aisle=-.15 if shot.get('st',{}).get('day',1) else 0.).get(st,0.)); r.image_settings.file_format='PNG'; r.image_settings.compression=15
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
