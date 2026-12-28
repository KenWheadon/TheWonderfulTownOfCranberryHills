"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders SHORT STACK. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=7),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
from shots import SHOTS, ev, Z0
from motion import curve, smooth
S_=smooth; ORDER='gmjd'
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(k if s==1. else (s,)*3)
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f): 
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
class Cam: pass
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        val['blink']=max(bl,val.get('blink',0)); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def cakeface(vo,w,t,c,sid):
    v,loud=lips.mouth(vo,t,w); g=c.get('gain',1.); cl=max(v['mm'],v['ff']); val={k:x*g for k,x in v.items()}; val['aa']=max(val['aa'],.55*loud*(1-cl)*(1-.7*v['oo'])*g)
    for k,x in c.get('face',{}).items(): val[k]=val.get(k,0)+ev(x,t)
    m=val.get('aa',0)+val.get('big',0)+.6*val.get('oo',0); 
    for k in('smile','frown'): val[k]=val.get(k,0)*(1-.55*min(1,m))
    return val
def spoken(vo,t):
    """who in the stack is talking now"""
    for n,s,*_ in vo:
        if n[0] in ORDER:
            W=lips.TEXT[n]
            if s+W[0][0]-.05<=t<=s+W[-1][1]+.25: return n[0]
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import diner as D, stack as ST, toppings as TP, cust as C, base, gear as G, actor as X, people as Q
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); link=Q.link; view=shot['view']
    D.build(view,shot.get('menu'),shot.get('cond',True)); zr=lambda d:Matrix.Rotation(math.radians(d),4,'Z'); A={}
    # ---- people
    for w,d in shot.get('who',{}).items():
        d.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=C.MAKE[w](); kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin') if x in d}
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(h,d,fr,vo,w,T); print(sid,w,'mouth',tuple(round(x,2) for x in a.mouth(shot['s']/2)))
        for hd,what in d.get('hold',{}).items():
            o={'fork':D.fork,'knife':D.knife,'phone':C.phone,'forkr':D.fork}[what](); M0=d.get('turn',{}).get(hd,Matrix())
            for f in fr: key(o,a.grip(hd,T(f))@M0,f); 
            if what=='forkr':
                q=link(bpy.data.objects.new('bite',TP.raisin_mesh(1))); q.parent=o; q.location=(0,-.001,.134); [hide(q,T(f)<d['bite'],f) for f in fr]
            if 'drop' in d: [hide(o,T(f)<d['drop'],f) for f in fr]
    R.A=A
    # ---- the stack
    def tower(st,who,kinds):
        P=D.plate() if st.get('plate',True) else None; cakes={w:ST.Cake(w) for w in who}; pos=st['at'] if callable(st['at']) else (lambda t,p=st['at']:(p[0],p[1],0.)); E={}
        for w in who: E[w]=link(bpy.data.objects.new('top_'+w,None)); E[w].rotation_mode='QUATERNION'
        tops=[]
        if 'top' in st:
            for i,(nm,t0,t1) in enumerate(st['top'] if isinstance(st['top'],list) else [(st['top'],-1,99)]):
                g={}
                for w in 'jd': g[w]=link(bpy.data.objects.new(f'g{i}{w}',None)); g[w].parent=E[w]; g[w].rotation_mode='QUATERNION'
                TP.MAKE[nm](g['j'],g['d']); tops.append((g,t0,t1,nm))
        R.PO=getattr(R,'PO',{}); R.pose_at=lambda w,f:R.PO[w,f]
        for f in fr:
            t=T(f); x,y,z=pos(t); yb=ev(st.get('yaw',0),t); q=1+.007*math.sin(t*2.1)+ev(st.get('sq',0),t); K=1/math.sqrt(q); tl=ev(st.get('tilt',(0,0)),t); B=Matrix.Translation((x,y,Z0+z))
            if P: key(P,B@Matrix.Rotation(math.radians(tl[0]),4,'X')@Matrix.Rotation(math.radians(tl[1]),4,'Y'),f)
            M=B@Matrix.Rotation(math.radians(tl[0]),4,'X')@Matrix.Rotation(math.radians(tl[1]),4,'Y')@Matrix.Translation((0,0,D.PZ if P else 0))@Matrix.Diagonal((K,K,q,1)); talk=spoken(vo,t)
            for i,w in enumerate(who):
                c=st.get('ch',{}).get(w,{}); lag=pos(t-.035*(i+1)); off=V((lag[0]-x,lag[1]-y,0)); off=off*min(1,.035/max(1e-6,off.length)) if off.length>.035 else off
                jit=ev(c.get('shake',st.get('shake',0)),t); off+=V((math.sin(t*61+i*2)*jit,0,0)); yw=math.radians(yb+ev(c.get('yaw',(0,)[0]),t)+2.5*math.sin(t*.9+i*1.7)); Mi=Matrix.Translation(off)@M@Matrix.Rotation(yw,4,'Z'); val=cakeface(vo,w,t,c,sid)
                if 'look' in c: lk=ev(c['look'],t)
                elif talk and talk!=w and talk in who: lk=(.35*math.sin(i*2+1),.85 if who.index(talk)>i else -.85)
                else: lk=(.12*math.sin(t*.8+i*2.2),.05*math.sin(t*1.1+i))
                ls=c.setdefault('_l',list(lk)); k=1. if f==fr[0] or frames else .42; ls[0]+=(lk[0]-ls[0])*k; ls[1]+=(lk[1]-ls[1])*k       # eyes flick, they do not glide
                bl=c.setdefault('_b',auto_blinks(sid,w,shot['s']) if c.get('blinks',True) is True else c['blinks']); b=min(1,max([0]+[1-abs(t-u)/.09 for u in bl])*1.5); lid=ev(c.get('lid',ST.SPEC[w]['lid']+(.30 if w=='g' else 0)),t); lid=lid+(1-lid)*b
                cakes[w].pose(f,Mi,val,tuple(ls),lid,ev(c.get('low',.18 if w=='g' else 0),t),ev(c.get('slant',{'g':-.35,'m':.55}.get(w,0)),t),ev(c.get('wide',{'m':.2}.get(w,0)),t)); M=cakes[w].top(Mi,val,yw)@Matrix.Identity(4); R.PO[w,f]=M@Matrix.Rotation(yw,4,'Z')@Matrix.Translation((0,0,.0035)); key(E[w],R.PO[w,f],f)
            for g,t0,t1,nm in tops:
                u=(t-t0)/.14; s=0 if u<0 else min(1,u)*(1+.18*math.exp(-max(0,t-t0-.1)*9)*math.sin(max(0,t-t0-.1)*34)); fl=max(0,t-t1)
                for w in 'jd': key(g[w],Matrix.Translation((2.2*fl,.0,.9*fl-3.2*fl*fl))@Matrix.Rotation(fl*5,4,'Y')@Matrix.Diagonal((max(s,.001),)*2+(max(.001,s**1.6 if s<1 else s),1)),f); hide(g[w],u>=0 and fl<.6,f)
        return E,P
    if 'st' in shot: R.E,R.plate=tower(shot['st'],shot['st'].get('cakes',ORDER),None)
    if 'wal' in shot: tower(shot['wal'],'a',None)
    for p in shot.get('plates',[]): q=D.plate(); q.location=(*p,Z0)
    # ---- loose forks
    for fn in shot.get('forks',[]):
        o=D.fork()
        for f in fr: M=fn(T(f)); key(o,M if M is not None else Matrix.Translation((0,0,-5)),f)
    # ---- the box and its raisins
    if 'box' in shot:
        b=D.Box()
        for f in fr: key(b.root,shot['box'](T(f)),f)
    if 'raisins' in shot:
        k=shot['raisins']; spots=TP.raisin_spots(); me=[TP.raisin_mesh(i) for i in range(5)]; r=random.Random(5); t0=k.get('t0',-99); slow=k.get('slow',1.); keep=k.get('keep')
        order=sorted(range(len(spots)),key=lambda i:(spots[i][0]!='p')*0+r.random()*.35+spots[i][1].z*12)
        for n,i in enumerate(order):
            fr_,p=spots[i]
            if keep is not None and i not in keep: continue
            if fr_=='j' and p.y<0 and abs(p.x)<.036 and keep is None and sid in('S26','S27','S28','S29'): continue      # leave Dollar's face clear
            o=link(bpy.data.objects.new('raisin',me[i%5])); o.rotation_mode='QUATERNION'; R0=Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.gauss(0,.35),4,'X'); ts=t0+k.get('span',2.4)*n/len(order); a0=V((r.gauss(0,.010),r.gauss(0,.008),r.gauss(0,.006))); sp=r.uniform(3,8)*r.choice((-1,1))
            for f in fr:
                t=T(f); base_=None if fr_!='p' else Matrix.Translation((*(shot['st']['at'](t) if callable(shot['st']['at']) else shot['st']['at'])[:2],Z0)); 
                W=R.pose_at(fr_,f)@p if fr_!='p' else base_@p; 
                if t0<-50: key(o,Matrix.Translation(W)@R0,f); continue
                u=(t-ts)*slow; dur=.30
                if u<0: hide(o,False,f); key(o,Matrix.Translation(W),f); continue
                hide(o,True,f); s0=V(k['src'])+a0; x=min(1,u/dur); q=s0.lerp(W,x); q.z=s0.z+(W.z-s0.z)*x*x+.018*math.sin(math.pi*x); bo=0
                if x>=1: v=(u-dur); bo=.011*abs(math.sin(v*22))*math.exp(-v*13)
                key(o,Matrix.Translation(q+V((0,0,bo)))@Matrix.Rotation(sp*(1-x),4,'Y')@R0,f)
    # ---- a camera flash
    if 'flash' in shot:
        l=bpy.data.lights.new('fl','POINT'); l.shadow_soft_size=.03; o=link(bpy.data.objects.new('fl',l)); o.location=shot['flash'][1]
        for f in fr: u=T(f)-shot['flash'][0]; l.energy=26*math.exp(-u*16) if u>=0 else 0; l.keyframe_insert('energy',frame=f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam or isinstance(cam['lens'],list))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else cv(fo,t)
        if 'shake' in cam: k=ev(cam['shake'],t); w_=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*k; Pp+=w_; look+=w_*.5
        r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.dof.focus_distance=max(.05,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0) if isinstance(cam['focus'],str) else cv(cam['focus'],0); d_=foc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=d_.length; k=shot.get('key',1.)
    G.area(tuple(c0+side*-.55*D_+V((0,0,.60*D_))),tuple(foc),.55*D_,11*k*D_*D_,(1,.92,.80)); rim=-d_.normalized(); G.area(tuple(foc-rim*.55*max(.6,D_)+side*.5*D_+V((0,0,.55*D_))),tuple(foc),.4*D_,8*k*D_*D_,shot.get('rim',(1.,.93,.82)))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.12); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[]; R.go=lambda f:sc.frame_set(f); R.N=N; R.sc=sc; R.anim='raisins' in shot and shot['raisins'].get('t0',-99)>-50; return R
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
