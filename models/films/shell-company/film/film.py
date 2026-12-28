"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders SHELL COMPANY. MODE: board | draft | final. Re-running skips pictures already on disk."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=12),'draft':dict(res=(768,432),spp=7),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        if who=='g': val['aa']=max(0,min(val['aa'],.60-.45*val['oo'])); val['gape']=val.get('gape',0)*(1-val['aa']/.62)   # wider than this and the inside of the mouth shows through the chin
        if who=='e': val['aa']=min(val['aa'],.8); val['swell']=val.get('swell',0)*(1+.10*math.sin(t*75))
        val['blink']=min(1,bl)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import troupe as TR, eel as EE, food as FD, bank as BK, base, gear as G, actor as X, props as K, people as Q, eel
    K._c.clear(); FD.reset(); base.reset(); BK.IMG[0]=None; sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); street=shot.get('set')=='street'; sid=shot['id']
    if street: BK.street(); BK.daylight(q['res'],q['spp'])
    else: BK.hall(); BK.hall_light(); dk=BK.door(0); [dk(f,curve(shot['door'],T(f)) if 'door' in shot else 0) for f in fr]
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    A={}
    for w in 'gte':
        if w not in shot: continue
        d=shot[w]; h=TR.teller() if w=='t' else EE.eel() if w=='e' else TR.guy(not d.get('bare'),'tboom' in shot); kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin') if x in d}
        if w=='e' and 'boom' in shot: pass
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    g,te,e=(A.get(w) for w in 'gte'); board=None
    def sole(a,S,t):   # lowest height under a foot, and the middle of it
        ba=a.head[S+'ToeBase']; an=a.head[S+'Foot']; L=[a.point(S+'Foot',(an.x,an.y+y,a.ground),t) for y in(.05,-.02,-.10,-.17)]; return min(p.z for p in L),(L[1]+L[2])/2
    if street:   # the board stays under the feet, whatever they do
        dur=shot['s']; ts=np.arange(-.1,dur+.15,1/48); R=[sole(g,'Right',t) for t in ts]; L=[sole(g,'Left',t) for t in ts]; hop=g.d.get('hop'); rz=np.array([r[0] for r in R]); lz=np.array([l[0] for l in L]); base_=float(np.median(rz[rz<np.percentile(rz,60)])) if hop else float(np.median(rz)); g.z=BK.WALK+FD.DECK-base_; g._memo.clear()
        rp=np.array([tuple(r[1]) for r in R]); lp=np.array([tuple(l[1]) for l in L]); on=np.abs(lz-rz)<.05; ker=lambda s:(lambda k:k/k.sum())(np.exp(-.5*(np.arange(-30,31)/s)**2)); sm=lambda a,s:np.stack([np.convolve(np.pad(a[:,i],30,mode='reflect',reflect_type='odd'),ker(s),'valid') for i in range(a.shape[1])],1)
        d=np.gradient(sm(rp[:,:2],10),axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; mid=((lp-rp)[:,:2]*d).sum(1)/2; off=float(np.median(mid[on])) if on.any() else -.2; print('skate base',round(base_,3),'off',round(off,3),'on',on.mean().round(2),'jump',round(float(rz.max()-base_),2))
        c=sm(rp[:,:2]+d*off,3); air=np.maximum(0,np.minimum(rz,lz)-base_-.012) if hop else np.zeros(len(ts)); boost=1.35; b=FD.board()
        if hop:
            s_=np.convolve(np.pad(air,30,mode='edge'),ker(2),'valid'); tj=ts[np.argmax(s_)]; para=np.maximum(0,.56*(1-((ts-tj)/.36)**2)); hopz=np.maximum(para,s_); go=np.where(ts<tj-.5,0,np.where(ts<tj,(ts-tj+.5)**2/1.0,.25+(ts-tj)*1.0))*.85; c[:,0]+=go; g.k['root']=lambda t:tuple(g.world(t).to_3x3().inverted()@V((float(np.interp(t,ts,go)),0,float(np.interp(t,ts,hopz-s_))))); g._memo.clear()   # go: carries him on past the sign; print('jump at',round(float(tj),2),'board x',np.interp(tj,ts,c[:,0]).round(2),'height',s_.max().round(2))
        else: hopz=np.zeros(len(ts))
        tl=np.clip((rz-lz)/.45,-.35,.35)*(air>.02) if hop else np.zeros(len(ts)); tl=np.convolve(np.pad(tl,30,mode='edge'),ker(2.5),'valid')
        def board(t): x,y=np.interp(t,ts,c[:,0]),np.interp(t,ts,c[:,1]); hd=V((np.interp(t,ts,d[:,0]),np.interp(t,ts,d[:,1]),0)).normalized(); z=BK.WALK+np.interp(t,ts,hopz); return V((x,y,z)),hd,float(np.interp(t,ts,tl))
        for f in fr: p,hd,ti=board(T(f)); fw=(hd+V((0,0,ti))).normalized(); side=V((0,0,1)).cross(fw).normalized(); key(b,basis(side,fw.cross(side)*1,p),f)
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(sid,w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
    if 'sign' in shot: x,y,tu=shot['sign']; o=BK.noskate((0,0,0),0); o.matrix_world=Matrix.Translation((x,y,BK.WALK))@Matrix.Rotation(math.radians(tu),4,'Z')@Matrix.Scale(.78,4)
    if 'shed' in shot or 'hop' in (shot.get('g') or {}):
        for i in range(7 if 'shed' in shot else 1):
            t0=-.6+.45*i if 'shed' in shot else float(tj)+.55; p,_,_=board(max(0,t0)); FD.debris(fr,T,t0,p+V((-.25+(0 if t0>0 else t0*1.6),0,.32)),dict(leaf=2,shred=2) if 'shed' in shot else dict(leaf=7,shred=9,beef=4,tomato=4,shard=3),seed=i+4,speed=(.3,1.1) if 'shed' in shot else (.7,2.2),floor=BK.WALK,spread=.06)
    # ---- burgers on the counter, in his hand, on the floor
    if 'stack' in shot:
        t0,t1=shot['stack']; B=[(FD.burger(),x,0.,r) for x,r in((-.135,.2),(0,-.1),(.135,.15))]+[(FD.burger(),.0,.0975,.35)]
        slide=lambda t:.36-.46*smooth((t-t0)/(t1-t0))
        if 'held' in shot: hb=B.pop(); bpy.data.objects.remove(hb[0])
        for o,x,z,r in B:
            for f in fr: t=T(f); key(o,Matrix.Translation((x,slide(t)+.0,BK.CT+z))@Matrix.Rotation(r,4,'Z'),f,1.12)
        if te:
            def th(t,a):
                y=slide(t); u=smooth((t-t1-.15)/.45); M=lambda s:dict(at=V((s*(.245+.05*u),y+.17+.16*u,BK.CT+.055)),dir=V((-s*.55,-1,-.10)),palm=V((-s*1.,-.1*0,-.35)),pole=V((s*.8,.4,-.5)),grip=16,w=1); return {'Left':M(1),'Right':M(-1)}
            te.k['hands']=th; te._memo.clear(); te.bake(fr)
    if 'held' in shot:
        o=FD.burger()
        for f in fr:
            t=T(f); G_,P_=g.solve(t); W=g.world(t); H='RightHand'; pal=W@(P_[H]+G_[H]@((g.head[H+'Middle1']-g.head[H])*1.0+g.palm('Right')*.030)); up=(W.to_3x3()@(G_[H]@g.palm('Right'))).normalized(); up=(up+V((0,0,1.2))).normalized(); key(o,basis((math.cos(.5+t*.35),math.sin(.5+t*.35),0),up,pal),f,1.12)
    if not street:   # his board leans on the counter once he is there
        if g and sid!='S04': b=FD.board(); b.matrix_world=Matrix.Translation((-.80,-.52,.395))@Matrix.Rotation(-.17,4,'X')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.pi,4,'Y')
    if 'crumbs' in shot:
        W0=g.world(0)@V((0,0,0)); dr=(g.mouth(2)-g.mouth(0)); dr.z=0; dr.normalize()
        for i in range(8): FD.debris(fr,T,-1.4+.42*i,V((*(V(g.at)+dr*(.95*(-1.4+.42*i))).xy,.12)),dict(shard=2,shred=3,leaf=1,beef=1),seed=20+i,speed=(.2,.9),spread=.07,big=.8)
    if e and 'case' in shot:
        o=EE.briefcase()
        for f in fr: t=T(f); M=e.grip('Right',t); W=e.world(t).to_3x3(); fw=W@V((0,-1,0)); key(o,basis(V((0,0,1)).cross(-fw),(0,0,1),M.translation),f); hide(o,not('boom' in shot and t>=shot['boom']),f)
    # ---- the explosions
    if 'alarm' in shot:
        l=G.area((BK.X0+.6,0,4.4),(-3.,0,1.2),2.2,0,(1.,.06,.03)).data
        for f in fr: t=T(f); l.energy=(260 if t>=shot['alarm'] else 0)*(.35+.65*(.5+.5*math.sin((shot['clk']+t)*6*math.pi))); l.keyframe_insert('energy',frame=f)
    if 'boom' in shot:
        t0=shot['boom']; c=V((-4.6,0,1.35)); e.show(t0,fr); FD.flash(fr,T,t0,c+V((.5,-.4,.3)),2600); FD.puff(fr,T,t0,c,1.05,12,1,(.80,.90,.90),life=.95); FD.debris(fr,T,t0,c,dict(cloth=42,drop=70,shell=7,button=6,bill=10),1,(2.,7.5),1.2,spread=.22,big=1.25)
        FD.debris(fr,T,t0+.02,c+V((.1,-.3,-.6)),dict(burger=20,cheese=5,leaf=16),2,(2.5,6.5),2.0,spread=.15,big=1.15)
    if 'splash' in shot:
        FD.debris(fr,T,-.12,(-3.4,-.6,1.5),dict(drop=26,cloth=5,leaf=9,burger=3),5,(3.5,6.5),.5,cone=((1,0,.12),2.2),spread=.25); lf=FD.obj(FD.leaf(3,.085,.045)); p1=g.point('Head',V((.025,g.p.sk['y']-.02,g.p.sk['top']+.002)),2.)
        for f in fr: t=T(f); u=smooth((t-.35)/1.2); w=1-min(1,max(0,(t-.35)/1.2)); p=g.point('Head',V((.025,g.p.sk['y']-.02,g.p.sk['top']+.002)),t)+V((.10*math.sin(t*6)*w,.12*math.cos(t*5)*w,.62*w)); key(lf,Matrix.Translation(p)@Matrix.Rotation(.7*math.sin(t*6)*w,4,'X')@Matrix.Rotation(.6*math.cos(t*5)*w+.1,4,'Y')@Matrix.Rotation(.5,4,'Z'),f,1.3)
    old=dict(burger=9,cloth=16,leaf=10,drop=14,shell=2,cheese=2,button=3)
    if 'after' in shot or 'tboom' in shot or 'splash' in shot: FD.debris(fr,T,-9 if 'after' in shot else -7,(-4.3,-.4,1.3),old,2,(2.5,7.),1.,spread=.3,big=1.2)
    if 'tboom' in shot:
        t0=shot['tboom']
        for S,dt,sd in(('Left',0,0),('Right',.13,1)):
            o=g.p.parts['taco'+S]; P=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); an=g.head[S+'Foot']; o.shape_key_add(name='Basis'); k=o.shape_key_add(name='shiver'); cc=np.array([P[:,0].mean(),P[:,1].mean(),g.ground]); n_=P-cc; k.data.foreach_set('co',(cc+n_*[1.22,1.10,1.16]).astype(np.float32).ravel()); k.slider_min=-1; k.slider_max=2
            for f in fr: t=T(f); u=smooth((t-.35)/(t0-.35)); k.value=u*(.45+.5*math.sin(t*95+sd)); k.keyframe_insert('value',frame=f); hide(o,t<t0+dt,f)
            at=g.point(S+'Foot',(an.x,an.y-.06,g.ground+.10),t0); FD.flash(fr,T,t0+dt,at+V((-.2,-.2,.35)),130); FD.puff(fr,T,t0+dt,at,.34,8,5+sd,(.93,.80,.55),life=.9); FD.debris(fr,T,t0+dt,at,dict(shard=34,leaf=18,shred=34,beef=26,tomato=16),11+sd,(1.2,4.2),1.3,spread=.05)
        for f in fr: hide(g.p.parts['feet'],T(f)>=t0,f)
    if 'after' in shot:
        for sd,x in((3,.15),(4,-.05)): FD.debris(fr,T,-1.1,(x,-.95,.12),dict(shard=24,leaf=16,shred=26,beef=18,tomato=12),sd,(1.,3.6),1.2,spread=.06)
        for i in range(9): FD.debris(fr,T,-.4+.3*i,(.2+.5*math.sin(i*2.),-1.1+.45*math.cos(i*3.),2.9),dict(leaf=2,shred=1),40+i,(.1,.5),0,spread=.25)
        FD.puff(fr,T,-1.5,(.05,-.95,.25),.34,8,9,(.93,.82,.60),life=2.6,slow=.8)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.sensor_width=36; cv=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.4)
        if cam.get('follow'): bp=board(t)[0]; bp=V((bp.x,g.at.y+.75*(bp.y-g.at.y),BK.WALK)); pos,look=pos+bp,look+bp
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=board(t)[0]+V((0,-.1,.15)) if fo=='board' else sole(g,'Left',t)[1]+V((0,0,.1)) if fo=='foot' else A[fo].mouth(t) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if sid=='S01':   # the camera rolls straight through a street lamp and past the trees: keep their shadows, hide them from the camera
        for q_ in bpy.data.objects:
            if q_.type=='MESH' and q_.name.split('.')[0]!='Cam':
                bb=[q_.matrix_world@V(c) for c in q_.bound_box]; lo=[min(b[i] for b in bb) for i in(0,1,2)]; hi=[max(b[i] for b in bb) for i in(0,1,2)]
                if hi[2]>2 and hi[0]-lo[0]<8 and any(lo[0]-.3<(p_:=cv(cam['at'],T(f))+V((board(T(f))[0].x,g.at.y,0))).x<hi[0]+.3 and lo[1]-.3<p_.y<hi[1]+.3 for f in fr): q_.visible_camera=False; print('hidden from the camera',q_.name)
    if not street and (g or te) and sid in('S05','S08','S15'): p=cv(cam['at'],0); G.area((p.x-.9*(1 if sid!='S15' else 0)-.3,p.y+(.2 if sid!='S15' else -.5),2.2),g.mouth(0),.8,26 if sid!='S15' else 42,(1,.93,.84))
    if te and sid in('S06','S09'): G.area((-1.3,-1.1,2.2),te.mouth(0),.8,30,(1,.93,.84))
    if e and sid in('S11','S13','S10','S14'): G.area((-2.6,-1.6,2.3),(-4.7,0,1.7),.8,55,(1,.93,.84))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and sid in('S01','S02','S03'); r.motion_blur_shutter=.35; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.1 if street else .35); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    import bank as BK
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        for f in fr or range(1,N+1):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f)
            if 'clk' in shot: BK.show(shot['clk']+(f-1)/FPS)
            sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
