"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders THE NUGGET WHO KNEW TOO MUCH. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=8),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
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
    for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)*((1-.6*min(1,loud*1.4)) if k in('smile','frown') else 1)
    return val,loud
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); val,_=speech(a,vo,who,t); ch=val.pop('chew',0); val['aa']=val.get('aa',0)+(ch*.28*max(0,math.sin(t*15))*(1.3<t<4.5 or t>5.2)); val['blink']=max(blinkv(a,t),val.get('blink',0))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
class Cam: pass
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import base, rest as R_, nug as N_, gull as GU, staff as ST, gear as G, actor as X, extras as E
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); foc={}
    # ---- the place
    out=shot['set']=='lot'; M=None; sun=((-.42,-1.,.20),3.2,(1.,.50,.20)) if out or shot['set']=='floor' else None
    R_.sky(shot.get('sky',.85 if out else .6),shot.get('rot',0),sun); M=R_.pal(); d=None
    if shot['set']=='pass': R_.floor(); R_.counter(M,lamps=shot.get('lamps',(-.5,0,.5))); R_.kitchen(M); R_.menus(M); R_.lobby(M); R_.lights(shot.get('lit',1.))
    if shot['set']=='floor': R_.floor(); R_.counter(M,clear=True); R_.kitchen(M); R_.menus(M); a,b=R_.lobby(M); d=R_.door(M,a,b); R_.lot(M,False); R_.tables(M,shot.get('tables')); R_.lights()
    if shot['set']=='lot': R_.lot(M,shot.get('facade',False)); 
    if shot['set']=='lot' and shot.get('facade'): a,b=R_.lobby(M); d=R_.door(M,a,b); R_.floor(); R_.counter(M); R_.kitchen(M); R_.menus(M); R_.tables(M); R_.lights()
    if d and 'door' in shot:
        for f in fr: d.rotation_euler.z=ev(shot['door'],T(f)); d.keyframe_insert('rotation_euler',frame=f)
    if shot.get('box'):
        R_.carton(M,SH.BOX); sk=N_.nugskin()
        PL={}; pin_=shot.get('plains',range(5))
        for i,(x,y,z,a,b) in enumerate(((-.070,.024,.0155,.2,20),(-.026,-.012,.0150,-.1,80),(.024,.020,.0155,.15,140),(.075,-.028,.0152,.1,-20),(-.075,-.036,.0150,-.1,55))):
            if i not in pin_: continue
            o=N_.plain(i+1,sk); PL[i]=o; o.matrix_world=Matrix.Translation(V(SH.BOX)+V((x,y,z)))@Matrix.Rotation(math.radians(b),4,'Z')@Matrix.Rotation(a,4,'X')
    if shot.get('fries'): E.loose(shot['fries'])
    for p in shot.get('tubs',[]):
        e=R_.tub(p[:3],*p[4:]); e.scale=(p[3],)*3 if len(p)>3 else (1,1,1)
    # ---- Nug and Fry
    if 'n' in shot:
        a=shot['n']; a.setdefault('blinks',auto_blinks(sid,'n',shot['s'])); n=N_.Nug()
        for f in fr:
            t=T(f); val,loud=speech(a,vo,'n',t,1.15,.75); at=V(ev(a['at'],t)); yaw=math.radians(ev(a.get('yaw',0),t)); run=ev(a.get('run',0),t); ph=a.get('ph',lambda t:2*math.pi*4.2*t)(t); sq=ev(a.get('sq',1.),t)*(1+.05*loud); gz=a.get('ground',at.z) if not callable(a.get('ground')) else a['ground'](t); air=max(0,at.z-gz); bob=.0035*abs(math.sin(ph))*run+.0008*math.sin(t*2.6)
            B=Matrix.Translation(at)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(math.radians(ev(a.get('lean',0),t)+14*run),4,'X')@Matrix.Rotation(math.radians(ev(a.get('roll',0),t)+7*run*math.sin(ph)),4,'Y')@Matrix.Translation((0,0,n.HIP+bob))@Matrix.Diagonal((1/math.sqrt(sq),1/math.sqrt(sq),sq,1)); W=Matrix.Translation(at)@Matrix.Rotation(yaw,4,'Z'); feet=[]
            for sx in(1,-1):
                p=ph+(0 if sx>0 else math.pi); y=-.019*math.cos(p)*run; z=.013*max(0,math.sin(p))*run; tilt=-.7*math.sin(p)*run*(math.sin(p)>0)
                if air>.004: k=min(1,air/.03); y=y*(1-k)+k*(-.006*sx+.002); z=z*(1-k)+k*.006; tilt=tilt*(1-k)+.5*k
                feet.append(W@Matrix.Translation((sx*.011,y,z))@Matrix.Rotation(sx*.25*(1-run),4,'Z')@Matrix.Rotation(tilt,4,'X'))
            n.pose(f,B,val,ev(a.get('look',(0,0)),t),max(blinkv(a,t),ev(a.get('lid',0),t)),ev(a.get('low',0),t),ev(a.get('brow',(.2,.2)),t),ev(a.get('wide',.2),t)); pu=SH.HANDS['run'](ph); H=a.get('hands',SH.HANDS['idle']); h=H(t); n.limbs(f,B,[V(x)*(1-run)+V(y)*run for x,y in zip(h,pu)],feet,a.get('poles')); foc.setdefault('n',{})[f]=B@V((0,-.018,.036)); 
    if 'f' in shot:
        a=shot['f']; a.setdefault('blinks',[b+.4 for b in auto_blinks(sid,'f',shot['s'])]); n=N_.Fry()
        for f in fr:
            t=T(f); val,loud=speech(a,vo,'f',t,.85,.45); B=Matrix.Translation(V(ev(a['at'],t)))@Matrix.Rotation(math.radians(ev(a.get('yaw',0),t)+1.2*math.sin(t*.9)),4,'Z')@Matrix.Rotation(math.radians(ev(a.get('lean',0),t)+2.2*loud),4,'X')@Matrix.Rotation(math.radians(ev(a.get('roll',0),t)+.8*math.sin(t*1.3)),4,'Y'); n.pose(f,B,val,ev(a.get('look',(0,0)),t),max(blinkv(a,t),ev(a.get('lid',.42),t)),ev(a.get('low',.25),t),ev(a.get('brow',(0,.2)),t)); n.arms(f,B,[V(x) for x in a.get('hands',SH.HANDS['fry'])(t)],[(1,.2,-.6),(-1,.2,-.6)]); foc.setdefault('f',{})[f]=B@V((0,-.012,.085))
    # ---- the bird
    if 'g' in shot:
        a=shot['g']; g=GU.Gull(); a.setdefault('blinks',auto_blinks(sid,'g',shot['s'])); import ducks as DK; tk=DK.talk(vo,'g',.95)
        for f in fr:
            t=T(f); k={x:ev(a[x],t) for x in('turn','nod','tilt','fly','fat','gulp','pitch','sq','sit') if x in a}; k['lid']=max(ev(a.get('lid',.12),t),blinkv(a,t)*.95); W=Matrix.Translation(V(ev(a['at'],t)))@Matrix.Rotation(math.radians(ev(a['yaw'],t)),4,'Z'); g.pose(f,W,quack=max(tk(t),ev(a.get('quack',0),t)),**k); foc.setdefault('g',{})[f]=W@V((0,-.15,.38))
    # ---- people
    A={}
    for w,d_ in shot.get('who',{}).items():
        d_.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=ST.MAKE[w](); kw={x:d_[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','plant','fling','face_') if x in d_}; a=X.Actor(h,d_['clip'],at=d_.get('at',(0,0)),yaw=d_.get('yaw',0),**kw); v=a.c.sample(a.ct(d_.get('t_face',0)))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(h,d_,fr,vo,w,T); foc[w]={f:a.mouth(T(f)) for f in fr}
    R.A=A
    # ---- nuggets that get taken
    for w,hnd,i,t0 in shot.get('grab',[]):
        o=PL[i]; bpy.context.view_layer.update(); M0=o.matrix_world.copy(); g0=A[w].grip(hnd,t0).inverted()@M0
        for f in fr: key(o,M0 if T(f)<t0 else A[w].grip(hnd,T(f))@Matrix.Translation(-g0.translation*smooth((T(f)-t0)/.25))@g0,f)
    if 'h' in shot:
        if 0:
         for w in A: print('MOUTH',w,[tuple(round(x,3) for x in A[w].mouth(T(f))) for f in fr][:4],[tuple(round(x,3) for x in A[w].grip('Right',T(f)).translation) for f in fr][:3])
        import eaten as EA
        a=shot['h']; a.setdefault('blinks',[]); n=N_.Nug(); n.o.name='body_h'; co=None; ct=None
        if 'coat' in a: co=EA.cap(n)
        if 'bite' in a: ct=EA.bite(n,[n.o]+([co] if co else []))
        for f in fr:
            t=T(f); val,loud=speech(a,vo,'h',t,1.15,.75); B=a['at'](t)
            n.pose(f,B,val,ev(a.get('look',(0,0)),t),max(blinkv(a,t),ev(a.get('lid',0),t)),0,ev(a.get('brow',(.8,.4)),t),ev(a.get('wide',.6),t)); n.limbs(f,B,[V(x) for x in a['hands'](t)],[B@Matrix.Translation((sx*.007,.0,-.021)) for sx in(1,-1)],None); foc.setdefault('h',{})[f]=B@V((0,-.018,.036))
            if co: co.scale=(1,1,1) if t>=a['coat'] else (.001,)*3; co.location=(0,0,0) if t>=a['coat'] else (0,0,.03); co.keyframe_insert('scale',frame=f); co.keyframe_insert('location',frame=f)
            if ct: ct.location=(.013,-.004,.0665) if t>=a['bite'] else (0,0,5.); ct.keyframe_insert('location',frame=f)
        if 'bite' in a and fr[-1]/FPS>a['bite']: EA.crumbs(a['at'](a['bite'])@V((0,0,.045)),a['bite'],fr,T,key)
    if 'mop' in shot:
        o=E.mop()
        for f in fr: key(o,shot['mop'](T(f)),f)
    if 'clip' in shot: 
        o=E.clipboard()
        for f in fr: key(o,A['b'].grip('Left',T(f))@shot['clip'],f)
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
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.25); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[]; R.go=lambda f:sc.frame_set(f); R.N=N; R.sc=sc; R.anim=False; return R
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
            t=time.time(); pth=f'{out}/{f:04d}.png'; R.go(f)
            if reg:
                tmp=f'{out}/tmp.png'; render(tmp); im=np.asarray(Image.open(tmp).convert('RGB'),np.float32); Image.fromarray((plate*(1-m)+im*m+.5).clip(0,255).astype(np.uint8)).save(pth+'.part.png',compress_level=1); os.replace(pth+'.part.png',pth)
            else: render(pth)
            print(shot['id'],f,round(time.time()-t,1),flush=True)
        if reg and os.path.exists(f'{out}/tmp.png'): os.remove(f'{out}/tmp.png')
if __name__=='__main__': main()
