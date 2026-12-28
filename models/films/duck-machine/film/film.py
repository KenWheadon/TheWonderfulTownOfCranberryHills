"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders DUCK MACHINE. MODE: board | draft | final. Re-running skips pictures already on disk."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(960,540),spp=20),'draft':dict(res=(768,432),spp=6),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
def wface(h,a,fr,vo,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,'w'); val={k:x*1.05 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.45*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        val['blink']=bl
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import ducks as D, gary as GA, resto as R, gear as GE, people as Q, setpieces as S
    D.Duck.n=0; sc=bpy.context.scene; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); R.build(end='end' in shot); R.light(); ev=SH.ev; g=d=w=None
    if 'g' in shot:
        g=GA.Gary(); k=shot['g']; tk=D.talk(vo,'g',k.get('talk',.65)); keys=('tilt','look','lid','low','brow','by','shake','squash','wild','win'); 
        for f in fr: t=T(f); g.pose(f,ev(k['m'],t),flap=max(ev(k.get('flap',0),t),.95*tk(t)),t=t,**{n:ev(k[n],t) for n in keys if n in k})
        if 'disp' in k:      # the little screen changes its mind
            L=[(a,x,g.disp if i==0 else None) for i,(a,x) in enumerate(k['disp'])]
            for i,(a,x,o) in enumerate(L):
                if o is None: o=g.disp.copy(); o.animation_data_clear(); o.data=g.disp.data.copy(); bpy.context.scene.collection.objects.link(o)
                o.data.body=x; b=L[i+1][0] if i+1<len(L) else 99
                for f in fr: o.hide_render=not(a<=T(f)<b or (i==0 and T(f)<a)); o.keyframe_insert('hide_render',frame=f)
        if 'vend' in k:      # the middle top duck comes forward as its coil turns
            a,b=k['vend']; q,p,i=g.d[0]
            for f in fr: t=T(f); u=max(0,min(1,(t-a)/(b-a))); g.spin(0,f,-u*4*math.pi); up=smooth((t-b)/.55); q.pose(f,Matrix.Translation(p+V((0,-.16*u,.42*up)))@Matrix.Rotation(.12*math.sin(u*12),4,'Z')); q.face(f,turn=.8*math.sin(t*4),nod=0,quack=max(0,math.sin(t*9))*(a<t<a+.7))
    if 'd' in shot:
        d=D.Denise(); k=shot['d']; tk=D.talk(vo,'d',1.); qq=D.quacks(k.get('qq',())); bb=D.talk(vo,'b',1.1); names=('open','turn','nod','bob','arms','glasses','sway','lean','step','ph')
        if 'kick' in k:      # something moves under the coat
            c=d.coat; c.shape_key_add(name='kick',from_mix=False); kb=c.data.shape_keys.key_blocks['kick']; co=np.empty(len(c.data.vertices)*3); c.data.shape_keys.key_blocks[0].data.foreach_get('co',co); co=co.reshape(-1,3); e=np.exp(-(((co[:,0]+.03)/.10)**2+((co[:,2]-1.06)/.10)**2))*(co[:,1]<0); co[:,1]-=.075*e; kb.data.foreach_set('co',co.astype(np.float32).ravel())
            for f in fr: kb.value=k['kick'](T(f)); kb.keyframe_insert('value',frame=f)
            bs_=[]      # the buttons ride on the coat
            for o in d.belt:
                q=sum((V(v) for v in o.bound_box),V())/8; q=o.matrix_basis@q
                if .9<q.z<1.2 and abs(abs(q.x)-.066)<.02 and max(o.dimensions)<.05: bs_.append((o,o.location.y,.075*math.exp(-(((q.x+.03)/.10)**2+((q.z-1.06)/.10)**2))))
            assert len(bs_)==6,len(bs_)
            for f in fr:
                for o,y,e in bs_: o.location.y=y-e*k['kick'](T(f)); o.keyframe_insert('location',frame=f)
        for f in fr:
            t=T(f); st=None
            if 'stackf' in k:
                st={i:dict(k['stackf'](i,t)) for i in range(4)}
                for x in st.values():
                    if x.get('quack')=='b': x['quack']=bb(t)
            d.pose(f,ev(k['m'],t),quack=max(tk(t),qq(t),ev(k.get('quack2',0),t)),stack=st,**{n:ev(k[n],t) for n in names if n in k})
    if 'w' in shot:
        import actor as X; k=shot['w']; h=R.waiter(); a=X.Actor(h,k['clip'],at=k['at'],yaw=k['yaw'],**{x:k[x] for x in('time','t0','look','lean','hands') if x in k}); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); a.bake(fr); wface(h,k,fr,vo,T); w=a; top=V((0,h.sk['y'],h.sk['top']))
    groups={}; cv=lambda v,t:V(v(t)) if callable(v) else V(v) if isinstance(v,Vector) or not isinstance(v[0],(list,tuple)) else V(curve([[a,tuple(b)] for a,b in v],t)); camp=lambda t:cv(shot['cam']['at'],t)
    for x in shot.get('ducks',[]):
        q=D.Duck(x['kind'],x.get('scale',1.),own=x.get('own',False),tag=x.get('tag',''),wings='fly' in x); fly=x.get('fly',lambda t:None)
        if 'on_' in x:
            who,(px,py,pz,yw)=x['on_']; M=SH.put(px,py,yw,pz)
            if who=='g': q.o.parent=g.b
            if who=='hat': q.o.parent=d.h
            for f in fr:
                if who=='w': P=w.point('Head',top,T(f)); M=Matrix.Translation(P+V((0,0,-.022)))
                q.pose(f,M)
        else:
            for f in fr: t=T(f); q.pose(f,x['m'](t),fly=fly(t),on=x['on'](t) if 'on' in x else True,sc=x['sc'](t) if 'sc' in x else 1.)
        if 'tuck' in x: q.k['tuck'].value=x['tuck']
        if x.get('own'):
            qk=D.quacks(x.get('quack',()))
            for f in fr: t=T(f); q.face(f,quack=qk(t),turn=ev(x.get('turn',0),t),nod=ev(x.get('nod',0),t),fly=float(fly(t) is not None))
        else: groups[q.o.data.name]=(q,'fly' in x)
    for n,(q,fl) in groups.items():
        r=random.Random(n); a,b,c=(r.uniform(0,6) for _ in range(3)); sl=.35 if fl else 1.
        for f in fr: t=T(f)*sl; q.face(f,quack=(max(0,math.sin(t*9+a)) if fl else max(0,math.sin(t*2.3+a)*math.sin(t*13+b)-.55)*2),turn=.8*math.sin(t*1.2+b)*(.4 if fl else 1),nod=.35*math.sin(t*1.9+c),fly=float(fl))
    if 'feathers' in shot:
        n,t0=shot['feathers']; r=random.Random(8); m=Q.mat('Down',(.85,.83,.76),.8); P=[];F=[]
        for i in range(9): u=i/8; hw=.011*math.sin(math.pi*min(1,u*1.05+.03))**.7; P+=[(-hw,u*.062,.010*math.sin(u*2.6)+.004),(0,u*.062,.010*math.sin(u*2.6)),(hw,u*.062,.010*math.sin(u*2.6)+.004)]
        F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(8) for j in(0,1)]; me=bpy.data.meshes.new('feather'); me.from_pydata(P,[],F); me.materials.append(m); me.shade_smooth()
        for i in range(n):
            o=Q.link(bpy.data.objects.new('feather',me)); x0,y0,z0=r.uniform(-1.6,2.0),r.uniform(-1.5,1.6),r.uniform(1.6,3.6); a,b=r.uniform(0,6),r.uniform(1.6,2.6); v=r.uniform(.16,.30)
            for f in fr: t=T(f)-t0; z=z0-v*max(0,t); o.location=(x0+.14*math.sin(t*b+a),y0+.10*math.cos(t*b*.8+a),max(.01,z)); k=1 if z>.01 else 0; o.rotation_euler=(.7*math.sin(t*b+a)*k,.6*math.cos(t*b+a)*k,a+t*.5*k); o.hide_render=t<0 or (o.location-camp(T(f))).length<1.0; [o.keyframe_insert(p,frame=f) for p in('location','rotation_euler','hide_render')]
    if 'chips' in shot:
        k=shot['chips']; bag=R.chips(); p1=V(k['to']); p0=V(k.get('src',(-.60,-.03,1.33)))
        for f in fr: t=T(f); u=max(0,min(1,(t-k['t0'])/.42)); b=max(0,t-k['t0']-.42); p=p0.lerp(p1,u)+V((0,0,.10*4*u*(1-u)+.03*abs(math.sin(b*16))*math.exp(-b*7))); bag.location=p; bag.rotation_quaternion=(Matrix.Rotation(-.15,3,'Z')@Matrix.Rotation(-math.pi/2*u,3,'X')@Matrix.Rotation(.12*math.sin(b*16)*math.exp(-b*7),3,'Y')).to_quaternion(); [x.__setattr__('hide_render',t<k['t0']) or x.keyframe_insert('hide_render',frame=f) for x in bag.children]; bag.keyframe_insert('location',frame=f); bag.keyframe_insert('rotation_quaternion',frame=f)
    if 'bag' in shot:
        bag=R.chips(); bag.scale=(1.,)*3
        for f in fr: t=T(f); M=w.grip('Right',t); G_,P_=w.solve(t); W=w.world(t); tip=W@(P_['RightHandIndex3']+G_['RightHandIndex3']@(w.tail['RightHandIndex3']-w.head['RightHandIndex3'])); bag.location=tip+V((0,-.012,-.118)); bag.rotation_quaternion=(Matrix.Rotation(-.12,3,'Z')@Matrix.Rotation(.10*math.sin(t*2.7),3,'Y')).to_quaternion(); bag.keyframe_insert('location',frame=f); bag.keyframe_insert('rotation_quaternion',frame=f)
    if 'alarm' in shot:
        l=bpy.data.lights.new('alarm','AREA'); l.size=.6; l.color=(1.,.06,.03); o=Q.link(bpy.data.objects.new('alarm',l)); o.location=SH.gl(-.9,-1.6,2.5); o.rotation_euler=(SH.gl(0,-.3,1.4)-o.location).to_track_quat('-Z','Y').to_euler()
        for f in fr: t=T(f); l.energy=70*smooth(t/1.5)*max(0,math.sin(t*(7+t*1.5)))**1.5; l.keyframe_insert('energy',frame=f)
    if 'hearts' in shot:   # one small glow, where they touch
        l=bpy.data.lights.new('spark','POINT'); l.color=(1.,.35,.40); l.shadow_soft_size=.08; o=Q.link(bpy.data.objects.new('spark',l)); o.location=(-.46,-.62,1.32)
        for f in fr: t=T(f); l.energy=3.5*(smooth((t-1.4)/.2)-smooth((t-2.1)/.4)); l.keyframe_insert('energy',frame=f)
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; lq=None
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.0014
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']
        if fo=='d': m=ev(shot['d']['m'],t); fp=m@V((0,-.22,1.5))
        elif fo=='w': fp=w.mouth(t)
        else: fp=V(fo)
        r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=QUALITY[mode]['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=QUALITY[mode]['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.use_light_tree=False; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and 'blur' in shot; r.motion_blur_shutter=.35; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.45); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if not fr and all(os.path.exists(f'{out}/{f:04d}.png') for f in range(1,N+1)): continue
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or range(1,N+1):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
