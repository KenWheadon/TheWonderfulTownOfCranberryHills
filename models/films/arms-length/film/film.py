"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders ARM'S LENGTH. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(960,540),spp=10),'draft':dict(res=(960,540),spp=4),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
O_ROT=0
from shots import SHOTS, ev
from motion import smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.); L=[]
    while t<s: L.append(t); t+=r.uniform(1.8,3.6)
    return L
def key(o,M,f):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,k
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def blinkv(a,t): return min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
def speech(a,vo,who,t,gain=1.1,jaw=.5):
    v,loud=lips.mouth(vo,t,who); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],jaw*loud*(1-cl)*(1-.7*v['oo']))
    for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)*((1-.6*min(1,loud*1.4)) if k in('smile','frown','gape') else 1)
    for c0,c1 in a.get('chew',[]):
        if c0<=t<=c1: u=max(0,math.sin((t-c0)*2*math.pi*2.2)); val['aa']=max(val['aa'],.34*u); val['mm']=max(val['mm'],.8*(1-u)); val['oo']=max(val['oo'],.3*math.sin((t-c0)*7)**2)
    return val,loud
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); val,_=speech(a,vo,who,t,1.15 if who in 'me' else 1.1,.75 if who in 'me' else .5); val['blink']=max(blinkv(a,t),val.get('blink',0))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Cam: pass
def hide(o,on,f):
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def make(w):
    import cat, eel as EE, uniform as U, cust as CU, people as Q
    if w=='m': return cat.meh()
    if w=='t':
        import nana; return nana.todd()
    if w=='k': return CU.MAKE['t']()
    if w=='e': return EE.eel()
    if w=='a': return U.man('african',0.,'average','skin_young_african_female.jpg','hair_afro01','outfit_female_elegantsuit01',(.16,.035,.06),brow='eyebrows_eyebrow004',fem=True)
    if w=='w': return U.office()
    if w=='y': return U.man('caucasian',.8,'average','skin_old_caucasian_male.jpg',None,'outfit_male_elegantsuit01',(.055,.06,.075),'eyes_grey.png','eyebrows_eyebrow008')
    return CU.MAKE[w]()
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import base, office as O, diner as D, gear as G, actor as X, slime as SL, cat, pancakeman as PM, food as FD
    base.reset(); FD.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); foc={}; A=R.A={}; R.tick=[]; SH.R_['A']=A; SH.R_['ham']=lambda t:SH.ham1(t,R).translation
    # ---- the place
    chairs={}
    import store as ST, reach as RE
    if shot['set']=='store':
        G0=G.area; ST.build(near=False,far=shot.get('far',True)); ST.returns(); R.counter=CG=RE.counter(); RE.line()
        for f in fr: y_,z_,r_=shot['float'](T(f)) if 'float' in shot else (0,0,0); key(CG,Matrix.Translation((0,y_,z_))@Matrix.Rotation(math.radians(r_),4,'Y'),f) if ('float' in shot or f==fr[0]) else None
    elif shot['set']=='diner': D.build('W',cond=shot.get('cond',True))
    else:
        M=O.pal(); O.world(shot.get('rot',O_ROT)); O.shell(M); O.lights()
        if shot['set']=='office' and shot.get('desk',True): O.desk(M); O.chair(M,(0,.62,0))
        if shot['set']=='office' and not shot.get('desk',True): O.desk(M,name=False).location if False else None
        if shot.get('todds_counter'): CG=RE.counter(); key(CG,Matrix.Translation((0,SH.OY,0))@Matrix.Rotation(math.pi,4,'Z'),1); RE.line(SH.OY+1.80,.9,True,flip=True)
        if shot['set']=='board':
            O.table(M,-2.6,1.7); O.chair(M,(-3.10,0,0),90); base.box((-2.4,-.05,.06),(1.5,.05,.70),M['wood'],'panel'); O.chart(M,(2.02,1.55,1.60),-20,1.15,.85,word='HAM',line='up',title='PROFITS')
    # ---- the cast
    for w,d_ in shot.get('who',{}).items():
        d_.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=make(w); kw={x:d_[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','plant','fling','face_') if d_.get(x) is not None}
        if d_.get('z',0)<-.2: kw['post']=SH.sit
        if 'post' in d_: kw['post']=d_['post']
        if isinstance(kw.get('lean'),(int,float)): kw['lean']=(lambda k:lambda t:(k+.6*math.sin(t*1.7),0))(kw['lean'])
        if isinstance(kw.get('lean'),list): kw['lean']=(lambda k:lambda t:(ev(k,t)[0]+.7*math.sin(t*1.7),ev(k,t)[1]))(kw['lean'])
        a=X.Actor(h,d_['clip'],at=d_.get('at',(0,0)),yaw=d_.get('yaw',0),**kw); v=a.c.sample(a.ct(d_.get('t_face',0)))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.d=d_; A[w]=a
    for w,a in A.items():
        d_=a.d; h=a.p
        for i,(p,r_,sd) in enumerate(shot.get('gobs',{}).get(w,[])):
            q=(h.P_((p[0],-.10+p[1]*.0,p[2])) if w=='m' else V(h.sk_mouth)+V(p)); 
            if w=='m': k=h.snap((p[0],-.10,p[2])); q=h.P_(k); nr=h.nrm((p[0],-.10,p[2]))
            else: nr=(p[0]*6,-1,.15)
            o=SL.splat(q,nr,r_,sd); bpy.context.view_layer.update(); h.rigid('Head',[o],f'gob{i}')
        if w=='m' and shot['set']=='store': RE.pocket(h,shot.get('pocket',shot['id']<'S27'))
        a.bake(fr); face(h,d_,fr,vo,w,T); foc[w]={f:a.mouth(T(f)) for f in fr}
        if w in shot.get('goo',{}):
            ms={m for o in h.parts.values() for m in o.data.materials if m and not any(x in m.name.lower() for x in('eye','teeth','tongue','snot'))}; g=shot['goo'][w]; PM.goo(list(ms),(.42,.52,.05),.10,g,fr,T,seed=len(w)+ord(w)%5)
        for hnd,what in d_.get('hold',{}).items():
            o=O.PROPS[what]()
            for f in fr: key(o,a.grip(hnd,T(f))@Matrix.Scale(1.25,4),f)
        if shot['set']=='board' and w in 'awy' and 'fling' not in d_:
            c=O.chair(M,(0,0,0)); 
            for f in fr: Wd=a.world(T(f)); key(c,Matrix.Translation((Wd.translation.x,Wd.translation.y,(d_.get('z',0)-SH.SEAT)))@Matrix.Rotation(Wd.to_euler().z,4,'Z')@Matrix.Translation((0,.24,0)),f)
    if shot.get('tail'):
        a=A['m']; tl=SL.Tubes('tail',1,30,cat.skin(),14)
        def tail(t):
            G,P=a.solve(t); W=a.world(t)@Matrix.Translation(P['Hips'])@G['Hips'].to_4x4()@Matrix.Translation(-a.head['Hips']); u=np.linspace(0,1,30); r=V(a.p.tailroot); L=np.array([[.30*math.sin(x*2.6+t*2.4)*x*1.6+.10*math.sin(t*4.8)*x,.10*x+.42*math.sin(x*1.5),-.10*math.sin(x*math.pi)+.62*x*x] for x in u])+np.array(r); tl.set(SL.app(W,L),.026*(1-.72*u)*np.minimum(1,(1-u)*14+.2)*(1+.07*np.sin(u*70)))
        R.tick.append(tail)
    if os.environ.get('PROBE'):
        print('PROBE',sid,[(w_,[tuple(round(x,3) for x in v) for v in(a_.mouth(0),a_.chest(0)[0],a_.grip('Right',0).translation,a_.grip('Left',0).translation)]) for w_,a_ in A.items()])
    # ---- what comes out of him
    if 'weep' in shot: SL.Weep(R,A['m'],**{'floor':0.,**shot['weep']})
    for i,s_ in enumerate(shot.get('sheets',[])): b=s_['b']; SL.Sheet(R,*b,s_['z'],s_['res'],s_['h'],name=f'sheet{i}')
    if 'splash' in shot:
        t0,p=shot['splash']; rr=random.Random(3); tb=SL.Tubes('spl',26,6,SL.snot('Coffee2',(.10,.04,.012),(.05,.018,.006),(.2,.09,.03)),6); dv=[(rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(.7,1.7),rr.uniform(.003,.007)) for _ in range(26)]; z_=np.linspace(-1,1,6)
        def spl(t,p=p,t0=t0,tb=tb,dv=dv,z_=z_): w=max(0,t-t0); tb.set([np.array(p)+np.array(v[:3])*w+np.array([0,0,-4.9*w*w])+np.outer(z_,[0,0,.010]) for v in dv],[np.sqrt(np.maximum(0,1-z_**2))*v[3]*(0<w<.6) for v in dv])
        R.tick.append(spl)
    # ---- food and other things
    def crust(): e=O.root('crust'); o=cat.crumb(.021,5); o.parent=e; return e
    def ring(): return O.root('ring')
    def bone(): return O.ham()
    MK=dict(O.PROPS,crust=crust,ring=ring,bone=bone,**RE.PROPS); R.obj={}
    for k_,fn,o_ in shot.get('props',[]):
        o=MK[k_](**o_.get('kw',{})); R.obj.setdefault(k_,[]).append(o); mv_=False; first=None
        if 'jaw' in o_: R.tick.append(lambda t,o=o,j=o_['jaw']:RE.jaws(o,ev(j,t)))
        for f in fr:
            t=T(f); m=fn(t,R)
            if first is None: first=m.copy(); key(o,m,f)
            elif m!=first or mv_: mv_=True; key(o,m,f)
            if 'on' in o_ or 'off' in o_: hide(o,o_.get('on',-9)<=t<o_.get('off',99),f)
    if shot.get('gobham'):
        r_=np.random.default_rng(2); tb=SL.Tubes('hamgoo',26,9,SL.snot(),7); off=r_.normal(size=(26,3)); off/=np.linalg.norm(off,axis=1,keepdims=True); u=np.linspace(0,1,9)
        def hg(t):
            PP=[];RR=[]
            for i in range(26):
                p1=np.array(SH.ham1(t,R)@V((off[i]*[.15,.12,.12]).tolist())); w=.10+.25*(i%5)/5; p2=np.array(SH.ham1(max(0,t-w),R)@V((off[i]*[.15,.12,.12]).tolist()))+[0,0,-1.2*w*w]; on=1.05<t<3.4; PP.append(p1+np.outer(u,p2-p1)*.55); RR.append((.012*(1-u)**1.2+.007*np.exp(-((u-.9)/.12)**2))*on)
            tb.set(PP,RR)
        R.tick.append(hg)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=bpy.data.objects.new('Cam',cd); sc.collection.objects.link(o); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.004; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam or not isinstance(cam['lens'],(int,float)))
    def fpt(f):
        q=ev(cam['focus'],T(f)) if not isinstance(cam['focus'],str) else cam['focus']; return foc[q][f if not R.locked else fr[len(fr)//2]] if isinstance(q,str) else V(q)
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t)
        if 'shake' in cam: k=ev(cam['shake'],t); w_=V((math.sin(t*23)+.5*math.sin(t*41),math.sin(t*19+1),math.sin(t*27+2)+.5*math.sin(t*47)))*k; Pp+=w_; look+=w_*.4
        r=(look-Pp).to_track_quat('-Z','Y')
        if cam.get('roll'): r=r@Quaternion((0,0,1),math.radians(ev(cam['roll'],t)))
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t); cd.dof.focus_distance=max(.03,(fpt(f)-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    ff=fr[len(fr)//2]; c0=cv(cam['at'],T(ff)); fc=V(shot['keyat']) if 'keyat' in shot else fpt(ff); d_=fc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=max(.18,min(3.,d_.length)); k=shot.get('key',1.); d_=d_.normalized()
    G.area(tuple(fc-d_*.85*D_+side*-.6*D_+V((0,0,.60*D_))),tuple(fc),.55*D_,10*k*D_*D_,shot.get('keycol',(1,.90,.78))); G.area(tuple(fc+d_*.6*D_+side*.6*D_+V((0,0,.6*D_))),tuple(fc),.4*D_,8*shot.get('rimk',k)*D_*D_,shot.get('rim',(1.,.80,.55)))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.light_sampling_threshold=.05; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',-.42 if shot['set']=='store' else .25); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def go(f):
        sc.frame_set(f)
        for k_ in R.tick: k_(max(0,T(f)))
    R.go=go; R.N=N; R.sc=sc; R.anim=False; return R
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
    for f in sorted({1,R.N,*[1+round((R.N-1)*k/55) for k in range(56)]}):
        R.go(f); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera; PM=np.array(cam.calc_matrix_camera(dg,x=W,y=H)@cam.matrix_world.inverted())
        for o in L:
            if o.hide_render and not (o.animation_data and o.animation_data.action): continue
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
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('full') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('full'):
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
            t=time.time(); pth=f'{out}/{f:04d}.png'; R.go(f); tg=time.time()-t
            if reg:
                tmp=f'{out}/tmp.png'; render(tmp); im=np.asarray(Image.open(tmp).convert('RGB'),np.float32); Image.fromarray((plate*(1-m)+im*m+.5).clip(0,255).astype(np.uint8)).save(pth+'.part.png',compress_level=1); os.replace(pth+'.part.png',pth)
            else: render(pth)
            print(shot['id'],f,round(time.time()-t,1),'pose',round(tg,1),flush=True)
        if reg and os.path.exists(f'{out}/tmp.png'): os.remove(f'{out}/tmp.png')
if __name__=='__main__': main()
