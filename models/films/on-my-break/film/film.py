"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders ON MY BREAK. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=6),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
S_=smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,'m' if who=='V' else who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items():
            if c: val[k]=val.get(k,0)+curve(c,t)
        val['blink']=min(1,bl)-(.45*(1-min(1,bl)) if who=='u' else 0)
        if who in'dbgk': val['croak']=val.get('croak',0)+.10*max(0,math.sin(t*5.2+ord(who)))**2*(1-min(1,loud)); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
        if hasattr(h,'extra_face'): h.extra_face(val,f)
class Cam: pass
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import uniform as U, goods as GD, places as PL, rooms as RM, snail as SN, loot as LT, food as FD, base, gear as G, actor as X, props as K, people as Q
    K._c.clear(); FD.reset(); base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; TICK=[]; R=Cam(); link=Q.link; st=shot['set']; out=st=='street'
    if st=='nana': RM.nanas()
    elif st=='street': PL.street('banana')
    elif st=='mall': PL.mall('gnome')
    else: RM.museum(st,shot.get('ped',True))
    spec={w:shot[w] for w in 'ucln' if w in shot}; A={}
    for w,d in spec.items():
        d.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=U.MAKE[w](); kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin') if x in d}
        if 'ride' in d: yw=math.radians(d['yaw']); kw['fling']=lambda t,rd=d['ride'],yw=yw:(V((math.sin(yw),-math.cos(yw),0))*(rd(t) if callable(rd) else curve(rd,t)),Quaternion((0,0,1),0))
        if 'turn' in d: kw['fling']=lambda t,g=d['turn']:(V((0,0,0)),Quaternion((0,0,1),math.radians(g(t))))
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    R.A=A
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T)
    if 'snail' in shot:
        d=shot['snail']; d.setdefault('blinks',auto_blinks(sid,'s',shot['s'])); s=SN.Snail(d); s.bake(fr,T,vo); A['s']=s
        if d.get('trail',2.): SN.slime(s,d.get('trail',2.),T,fr)
        if 'loot' in d:
            k=s.pack=LT.MAKE[d['loot']](); r=k.root; r.parent=s.rig; sc_=d.get('lscale',{'atm':.88,'shell':1.38}.get(d['loot'],1.)); r.scale=(sc_,)*3; tn=math.radians(d.get('lturn',0))
            for f in fr: t=T(f); r.location=SN.BACK+V((0,.02,-.045-(.03 if d['loot']=='shell' else 0))); r.rotation_euler=(.012*math.sin(t*1.6),.012*math.sin(t*2.1+1),tn); r.keyframe_insert('rotation_euler',frame=f)
            for nm in('on','pull','lever','cash','page'):
                if nm in d:
                    for f in fr: getattr(k,nm)(f,d[nm](T(f)))
            if d.get('smoke'):
                bpy.context.view_layer.update(); top=lambda t:s.world(t)@(SN.BACK+V((0,.02,-.03+k.top*sc_))); LT.smoke(top,fr,T,1,1.0,.20,.75)
        if d.get('cig') and d.get('smoke',1): LT.smoke(lambda t:(lambda q:q[0]@q[2]@V((.123,-1.056,.655)))(s.pose(t)),fr,T,5,.7,.06,.6)
    if shot.get('alarm') is not None: al=RM.Alarm(shot['alarm']); [al.key(f,T(f)) for f in fr]
    if shot.get('torch'):
        a=A['u']; tm=GD.mat('Torch',(.02,.02,.025),.35,.4); o=Q.prim('cyl',V((0,0,0)),(.042,.042,.22),tm); o2=Q.prim('cyl',V((0,0,-.12)),(.062,.062,.05),tm); o3=Q.prim('cyl',V((0,0,-.147)),(.052,.052,.004),GD.mat('TorchL',(1,.95,.8),.3,emit=14)); o2.parent=o3.parent=o; l=RM.spot((0,0,-.16),(0,0,-3),420,(1,.94,.82),30); lo=[q for q in bpy.data.objects if q.data is l][0]; lo.parent=o; lo.rotation_euler=(0,0,0); aim=shot['torch']
        for f in fr: M=a.grip('Right',T(f)); p=V(aim(T(f))) if callable(aim) else V(aim); z=(M.translation-p).normalized(); key(o,basis(V((0,0,1)).cross(z),z,M.translation),f)
    if shot.get('coffee'):
        a=A['u']; cu=GD.mat('Cup',(.85,.83,.78),.6); o=base.lathe([(.030,-.06),(.042,.055)],cu,28); li=base.lathe([(.044,.053),(.044,.066),(.036,.070),(.036,.064)],GD.mat('Lid',(.06,.035,.025),.4),28); sl=base.lathe([(.0345,-.025),(.0405,.03)],GD.mat('Sleeve',(.36,.20,.09),.9),28,cap=False); li.parent=sl.parent=o
        for f in fr: M=a.grip('Left',T(f)); key(o,Matrix.Translation(M.translation+V((0,0,.02))),f)
    if shot.get('billhand'):
        import setpieces as SP
        a=A['c']
        for i in(0,1):
            o=SP.bill(.17,.075)
            for f in fr: M=a.grip('Right',T(f)); W=a.world(T(f)).to_3x3(); key(o,basis(W@V((.25+.35*i,-.45,.95)),W@V((.1,-1,-.35)),M.translation+W@V((.0,-.03-.004*i,.0))),f)
    if shot.get('note'):      # a card left on the empty plinth
        x,y,z,rt=shot['note']; GD.sign([('SMOKE BREAK',.150,.085,(.08,.07,.06)),('BACK IN 10',.130,-.100,(.62,.03,.02))],(x,y,z),1.20,.46,(.95,.93,.86),rt,th=.012); [Q.prim('box',V((x+q,y+.06,z-.10)),(.02,.12,.12),GD.mat('Plinth',(.72,.71,.68),.45)) for q in(-.3,.3)]
    if shot.get('scooter'):
        a=A['l']; o=GD.scooter(); lt=bpy.data.lights.new('B','POINT'); lt.color=(1,.35,.03); lt.shadow_soft_size=.05; lo=link(bpy.data.objects.new('B',lt)); lo.parent=o; lo.location=(0,-.34,1.40); em=[m for m in bpy.data.materials if m.name.startswith('Beacon')][0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for f in fr:
            t=T(f); W=a.world(t); p=W@V((0,0,0)); key(o,Matrix.Translation((p.x,p.y,0))@W.to_3x3().to_4x4(),f)
            u=max(0,math.sin(t*2*math.pi/.62)) if shot['scooter']==1 else 0; lt.energy=26*u; lt.keyframe_insert('energy',frame=f); em.default_value=.4+12*u; em.keyframe_insert('default_value',frame=f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); cv=lambda v,t:V(curve(v,t)) if mv(v) else V(v); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if isinstance(cam['focus'],str):       # a soft light near the lens, so faces read
        c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0); d_=(foc-c0); side=d_.cross(V((0,0,1))).normalized(); D_=min(d_.length,2.6); d_=d_.normalized()*D_; c0=foc-d_; kk={'street':42,'mall':10,'nana':6,'dark':0,'morning':11}.get(st,8)*shot.get('fill',1.)
        if kk: G.area(tuple(c0+side*-.5*D_+V((0,0,.6*D_))),tuple(foc),.7*D_,kk*D_*D_,(1,.92,.80))
        if st in('night','late','dark','nana'): G.area(tuple(foc+d_.normalized()*.9+side*.8+V((0,0,.7))),tuple(foc),.4,14,(.45,.62,1))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1 if out else 2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',{'night':.25,'late':.35,'plinth':.35,'dark':1.0,'morning':.25,'nana':.25,'street':0,'mall':0}[st]); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def tick(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
    R.tick=TICK; R.go=tick; R.N=N; R.sc=sc; R.anim=bool(shot.get('whole') or shot.get('alarm') is not None or shot.get('scooter')==1); return R
def movers():
    """meshes that move, bend or change during the shot"""
    L=[]
    for o in bpy.data.objects:
        if o.type not in('MESH','CURVE') : continue
        p=o; m=False
        while p and not m: m=bool(p.animation_data and p.animation_data.action); p=p.parent
        m=m or any(k.type=='ARMATURE' for k in o.modifiers) or bool(o.type=='MESH' and o.data.shape_keys and o.data.shape_keys.animation_data) or o.name.startswith('runner')
        if m: L.append(o)
    return L
def region(R,res,margin=22):
    """the part of the picture where anything moves, as x0,y0,x1,y1 in pixels from the bottom left; None when it is most of it"""
    sc=R.sc; W,H=res; L=[o for o in movers() if not o.name.startswith('runner') or R.tick]; b=[1e9,1e9,-1e9,-1e9]; first={}
    for f in sorted({1,R.N,*[1+round((R.N-1)*k/9) for k in range(10)]}):
        R.go(f); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera; PM=np.array(cam.calc_matrix_camera(dg,x=W,y=H)@cam.matrix_world.inverted())
        for o in L:
            if o.hide_render and not (o.animation_data and o.animation_data.action): continue
            if o.name.startswith('smoke'): p=np.array([(PM@np.r_[np.array(o.matrix_world.translation)+np.array(d),1.]) for d in((-.35,-.35,0),(.35,.35,0),(-.35,.35,1.05),(.35,-.35,1.05))]); p=np.c_[(p[:,0]/p[:,3]+1)*W/2,(p[:,1]/p[:,3]+1)*H/2]; b=[min(b[0],p[:,0].min()),min(b[1],p[:,1].min()),max(b[2],p[:,0].max()),max(b[3],p[:,1].max())]; continue
            e=o.evaluated_get(dg); me=e.to_mesh() if o.type!='MESH' else e.data; n=len(me.vertices)
            if not n: continue
            v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(e.matrix_world); v=v@M[:3,:3].T+M[:3,3]; q=np.c_[v,np.ones(n)]@PM.T; w=np.maximum(q[:,3],1e-3); p=np.c_[(q[:,0]/w+1)*W/2,(q[:,1]/w+1)*H/2]; ok=q[:,3]>.03; p=np.clip(p,-3*W,4*W)
            if o.name not in first or len(first[o.name][0])!=n: 
                new=o.name in first; first[o.name]=(p,ok)
                if not new: continue
                m=ok
            else: p0,ok0=first[o.name]; m=(np.abs(p-p0).max(1)>.35)&ok&ok0; p=np.r_[p[m],p0[m]]; m=np.ones(len(p),bool)
            p=p[m]
            if not len(p): continue
            lo,hi=p.min(0),p.max(0)
            if hi[0]<0 or lo[0]>W or hi[1]<0 or lo[1]>H: continue
            b=[min(b[0],lo[0]),min(b[1],lo[1]),max(b[2],hi[0]),max(b[3],hi[1])]
    x0,y0,x1,y1=(max(0,int(b[0]-margin)),max(0,int(b[1]-margin)),min(W,int(b[2]+margin)),min(H,int(b[3]+margin))) if b[0]<1e8 else (0,0,0,0)
    if x1<=x0 or y1<=y0: return 'still'
    return None if (x1-x0)*(y1-y0)>.9*W*H else (x0,y0,x1,y1)
def main():
    from PIL import Image
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--region',action='store_true'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None; out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        todo=fr or [f for f in range(1,N+1) if a.region or not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        R=build(shot,a.mode,fr); sc=R.sc; r=sc.render; print('built',shot['id'],round(time.time()-t0,1),flush=True); spp=sc.cycles.samples
        if a.threads: r.threads_mode='FIXED'; r.threads=a.threads
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('blur') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('blur'):
            reg=region(R,(r.resolution_x,r.resolution_y)); print(shot['id'],'moving part',reg,round(time.time()-t0,1),flush=True)
            if reg:
                pp=f'{out}/plate.png'
                if not os.path.exists(pp): R.go(1); sc.cycles.samples=spp*3; render(pp); sc.cycles.samples=spp
                plate=np.asarray(Image.open(pp).convert('RGB'),np.float32)
                if reg=='still': [os.path.exists(f'{out}/{f:04d}.png') or Image.fromarray(plate.astype(np.uint8)).save(f'{out}/{f:04d}.png',compress_level=1) for f in todo]; continue
                W,H=r.resolution_x,r.resolution_y; x0,y0,x1,y1=reg; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W,x1/W,y0/H,y1/H
                m=np.zeros((H,W),np.float32); Yv,Xv=np.mgrid[0:H,0:W]; up=H-1-Yv; F=10.
                e=lambda dist,open_:np.ones_like(m) if open_ else np.clip((dist-1.5)/F,0,1)
                m=np.minimum.reduce([e(Xv-x0,x0==0),e(x1-1-Xv,x1==W),e(up-y0,y0==0),e(y1-1-up,y1==H)])[...,None]
        for f in todo:
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); pth=f'{out}/{f:04d}.png'; R.go(f)
            if reg:
                tmp=f'{out}/tmp.png'; render(tmp); im=np.asarray(Image.open(tmp).convert('RGB'),np.float32); Image.fromarray((plate*(1-m)+im*m+.5).clip(0,255).astype(np.uint8)).save(pth+'.part.png',compress_level=1); os.replace(pth+'.part.png',pth)
            else: render(pth)
            print(shot['id'],f,round(time.time()-t,1),flush=True)
        if reg and os.path.exists(f'{out}/tmp.png'): os.remove(f'{out}/tmp.png')
if __name__=='__main__': main()
