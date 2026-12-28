"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders DUTY FREE. MODE: board | draft | final. Re-running skips pictures already on disk.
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
def at_body(a,t,o):
    """a point given from the chest: [to the left, forward, up], and which way the body looks"""
    W=a.world(t); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); return Matrix.Translation(W@(c+V((o[0],-o[1],o[2]))))@W.to_3x3().to_4x4()
def heap(n,seed,c,h0,R=.30,hh=.20):
    """where n wallets come to rest: a pile on the table"""
    r=random.Random(seed); L=[]
    for i in range(n):
        u=i/n; q=R*(1-u)**.55*math.sqrt(r.random()); b=r.uniform(0,6.283); p=V((c.x+q*1.25*math.cos(b),c.y+q*.85*math.sin(b),h0+.012+hh*(1-(q/R)**1.2)*(.15+.85*u)*.95)); L.append((p,Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.gauss(0,.22),4,'X')@Matrix.Rotation(r.gauss(0,.22),4,'Y')))
    return L
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import den as D, frogs as FR, uniform as U, scam as SC, goods as GD, places as PL, food as FD, base, gear as G, actor as X, props as K, people as Q
    K._c.clear(); FD.reset(); base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; TICK=[]; R=Cam(); link=Q.link; st=shot['set']; out=st in('border','banana','milk')
    if st=='den': D.build(); D.light()
    elif st=='border': PL.border()
    elif st in('banana','milk'): PL.street(st)
    else: PL.mall(st)
    scam=SC.Scam(shot['scam'],X) if 'scam' in shot else None; spec={w:shot[w] for w in 'bkdgoclun' if w in shot}; make=dict(b=lambda:FR.frog('boss'),k=lambda:FR.frog('small'),d=lambda:FR.frog('deal'),g=lambda:FR.frog('big'),**{w:U.MAKE[w] for w in 'oclun'})
    if scam: spec.update(scam.spec); make.update(scam.who); vo+=scam.vo
    A={}
    for w,d in spec.items():
        d.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=make[w]()
        if 'stuffed' in d: GD.stuffed(h,d['stuffed'])
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling') if x in d}
        if 'ride' in d: rd=d['ride']; yw=math.radians(d['yaw']); kw['fling']=lambda t,rd=rd,yw=yw:(V((math.sin(yw),-math.cos(yw),0))*curve(rd,t),Quaternion((0,0,1),0))
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    R.A=A
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(sid,w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
    if scam: scam.props(A,fr,T,key,hide,TICK)
    zr=lambda d:Matrix.Rotation(math.radians(d),4,'Z')
    # ---- what they are carrying
    c=shot.get('case')
    if c:
        o=GD.Case(); far=c.get('hingefar')
        for f in fr:
            t=T(f); o.open(f,-curve(c['open'],t) if 'open' in c and not far else 0)
            if 'pos' in c: M=Matrix.Translation(c['pos'])@zr(c.get('rot',0)+(0 if far else 180))
            elif 'hang' in c: a=A[c['hang']]; g=a.grip('Right',t).translation; W=a.world(t).to_3x3().to_4x4(); M=Matrix.Translation(g+V((0,0,-.045)))@W@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Translation((0,GD.Case.DP/2,-GD.Case.H/2))
            else: a=A[c['who']]; M=at_body(a,t,c['at'])
            if far: o.open(f,-curve(c['open'],t) if 'open' in c else 0)
            key(o.root,M,f)
    if c and o.loaf:          # the loaf is squashed flat under a shut lid and springs up when it opens
        for f in fr: u=S_(curve(c['open'],T(f))/45) if 'open' in c else 0; o.loaf.scale=(1.1,1.1,.30+.70*u); o.loaf.location=(0,0,.012+.018*u); o.loaf.keyframe_insert('scale',frame=f); o.loaf.keyframe_insert('location',frame=f)
    if shot.get('phone'):
        a=A[shot['phone']]; o=GD.banana(.21,.020)
        for f in fr:
            M=a.grip('Right',T(f)); W=a.world(T(f)).to_3x3(); z=(W@V((.10,-.25,1))).normalized(); key(o,basis(W@V((0,-1,0)),z,M.translation)@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(0,4,'Z'),f)
    if shot.get('env'):
        a=A[shot['env']]; o=GD.envelope()
        for f in fr: M=a.grip('Right',T(f)); W=a.world(T(f)).to_3x3(); key(o,basis(W@V((.55,-1,0)),V((0,0,1)),M.translation+W@V((.02,-.075,.015))),f)
    if 'cousin' in shot:
        c=shot['cousin']; o=GD.Cousin(c['at']); [o.on(f,1. if 'on' in c and T(f)>=c['on'] else 0) for f in fr]
    if 'pram' in shot:
        p=shot['pram']; r_,g=GD.pram(); r_.location=(*p['at'],0); r_.rotation_euler=(0,0,math.radians(p['yaw'])); g.parent=r_; g.location=(0,.07,.585); g.rotation_euler=(-.16,0,0); 
    c=shot.get('cooler')
    if c:
        o=GD.Cooler()
        for f in fr: t=T(f); o.open(f,-curve(c['open'],t) if 'open' in c else 0); key(o.root,Matrix.Translation(c['pos'])@zr(c['rot']) if 'pos' in c else at_body(A[c['who']],t,c['at']),f)
    if shot.get('milkhand'):
        a=A['n']; o=GD.milk()
        for f in fr: M=a.grip('Right',T(f)); W=a.world(T(f)).to_3x3(); key(o,basis(W@V((1,0,0)),V((0,0,1)),M.translation+W@V((.035,-.01,-.10))),f,.92)
    if shot.get('purse'):
        import nana as NA
        a=A['n']; o=NA.purse(); hd='Right' if shot['purse']==1 else 'Left'
        for f in fr: g=a.grip(hd,T(f)).translation; W=a.world(T(f)).to_3x3().to_4x4(); key(o,Matrix.Translation(g+V((0,0,.004)))@W@zr(90)@Matrix.Rotation(.05*math.sin(T(f)*2),4,'Y'),f)
    if shot.get('scooter'):
        a=A['l']; o=GD.scooter()
        for f in fr: W=a.world(T(f)); p=W@V((0,0,0)); key(o,Matrix.Translation((p.x,p.y,0))@W.to_3x3().to_4x4(),f)
    if shot.get('goods'):       # the day's haul on the table
        z=.902; b_=GD.bread(); b_.location=(.34,-.52,z); b_.rotation_euler=(0,0,.35); base.put('bananas',(.72,-.45,z+.03),40,1.1); base.put('garden_gnome',(.05,-.62,z),8,.62); m=GD.milk(); m.location=(.55,-.18,z); m.rotation_euler=(0,0,math.pi-.3)
    if 'pour' in shot:
        n=84; t0=shot['pour']; W0=D.wallet(); L=heap(n,4,V((-.36,-.36,0)),.902); r=random.Random(2); g=9.8
        for i,(p,Rm) in enumerate(L):
            o=link(bpy.data.objects.new('w',W0.data)) if i else W0; ts=t0+i*2.1/n; dur=r.uniform(.30,.40); q0=Quaternion((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)),r.uniform(2,6)); s0=p if t0<-5 else None
            for f in fr:
                t=T(f)-ts
                if t0<-5: 
                    if f==fr[0]: o.matrix_world=Matrix.Translation(p)@Rm
                    continue
                m=A['d'].mouth(ts)+V((r.gauss(0,.0),.0,0)); u=min(1,max(0,t/dur)); x=m.lerp(p,u); x.z=m.z+(p.z-m.z)*u*u+.05*math.sin(math.pi*u); key(o,Matrix.Translation(x)@(q0.slerp(Quaternion(),u).to_matrix().to_4x4())@Rm,f,.55+.45*min(1,u*3)); hide(o,t>=0,f)
    tg=shot.get('tongue')
    if tg:
        t0,t1,t2,t3=tg['t']; d=A.get('d'); mo=(lambda t:d.mouth(t)+d.world(t).to_3x3()@V((0,.05,0))+V((0,0,-.012))) if d else (lambda t:V(tg['src'])); end=(lambda t:V(tg['end'])) if 'end' in tg else (lambda t:A['n'].grip('Right',t).translation+V((-.035,0,.0)) if t>t1-.03 else SH.CATCH)
        u=lambda t:S_((t-t0)/(t1-t0))*(1-S_((t-t2)/max(1e-6,t3-t2))); TICK.append(D.Tongue(lambda t:D.lash(mo(t),end(t),u(t),.12 if 'end' not in tg or 1 else .05,.02*(sid=='S42')*math.exp(-max(0,t-t1)*5)*(t>t1)+(.004 if sid!='S42' else 0),t),r=.019,tip=.032))
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); cv=lambda v,t:V(curve(v,t)) if mv(v) else V(v); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    # a soft light near the lens, so faces read
    if isinstance(cam['focus'],str):
        c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0); d_=(foc-c0); side=d_.cross(V((0,0,1))).normalized(); D_=d_.length
        if st=='den': G.area(tuple(c0+side*-.55*D_+V((0,0,.55*D_))),tuple(foc),.5*D_,9*D_*D_,(1,.86,.70)); G.area(tuple(foc-d_.normalized()*-.9+side*.8+V((0,0,.6))),tuple(foc),.4,16,(.45,.65,1))
        else: G.area(tuple(c0+side*-.5*D_+V((0,0,.6*D_))),tuple(foc),.7*D_,(42 if out else 10)*D_*D_,(1,.95,.88))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1 if st=='den' or out else 2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',{'den':-.35,'milk':.3}.get(st,.0)); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def tick(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
    R.tick=TICK; R.go=tick; R.N=N; R.sc=sc; tau=shot['scam']['tau'] if scam else 99; R.anim=bool(tg or 'pour' in shot and shot['pour']>-5 or 'cousin' in shot or (tau<7.8 and tau+shot['s']>7.15)); return R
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
