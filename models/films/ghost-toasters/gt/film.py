"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders "Ghost Toasters". MODE: board | draft | final"""
import bpy, sys, os, math, time, argparse
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from mathutils import Vector, Matrix
import base, bike as BK, rider as RD, folk as FK, sets, lips, cast as K, street as ST, kitchen as KI, gear as G
from motion import curve, smooth
from shots import SHOTS
V=Vector; FPS=24; QUALITY={'board':((960,540),16),'draft':((768,432),8),'final':((1920,1080),48)}
osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def val(x,t): return x(t) if callable(x) else x
def face(h,fr,vo,who,keys,blinks,chew=None,gain=1.):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); vl={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); vl['aa']=max(vl['aa'],.5*gain*loud*(1-cl))
        if chew and mx<.15: c=curve(chew,t); vl['aa']=max(vl['aa'],c*(.10+.13*math.sin(t*15))); vl['mm']=max(vl['mm'],c*(.3-.3*math.sin(t*15)))
        vl['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): vl[k]=vl.get(k,0)+curve(c,t)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=vl.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def put(o,f,M,s=1.):
    l,q,_=M.decompose(); o.rotation_mode='QUATERNION'; o.location=l; o.rotation_quaternion=q; o.scale=(max(s,1e-4),)*3; o.hide_render=s<.01
    for p in('location','rotation_quaternion','scale','hide_render'): o.keyframe_insert(p,frame=f)
def stand(M,p,spread=.13,step=0,**k):
    h=p.rig.data.bones['Hips'].head_local; b=p.rig.data.bones['LeftToeBase'].head_local; return {**dict(M=M,hips=(0,h.y,h.z-p.ground-.014),spine=0,feet={S:((sx*spread,b.y+.05*sx,0),0,10) for S,sx in(('Left',1),('Right',-1))},knee=.12),**k}
def at(x,y,yaw,z=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')
GP=V((-.11,-.29,1.10))
class Cast:
    def __init__(s,shot,fr,mode): s.shot,s.fr,s.mode,s.vo=shot,fr,mode,shot.get('vo',[]); s.r={}; s.h={}; s.mouthrest={}
    def gun(s,k,Mf,sp):
        """returns wand matrix fn; low and ready unless there is a target"""
        def W(t):
            M=Mf(t); R=M.to_3x3(); a=val(sp.get('raise',0.),t); p=M@(GP+V((0,-.02,.10*a))+V(sp.get('gunoff',(0,0,0)))); low=(R@V((.16,-1,-.42))).normalized(); tg=sp.get('aim'); hi=(V(val(tg,t))-p).normalized() if tg is not None else low; d=low.lerp(hi,a).normalized()
            if a>.3 and sp.get('beam'): e=val(sp['beam'],t); p=p+V((math.sin(t*63),math.sin(t*51+1),math.sin(t*57+2)))*.006*e-d*.02*e
            return G.aimed(p,d)
        return W
    def bag(s,k,Mf,sp):
        h=s.h[k]; mz=float(h.K['corner'][2])-h.ground; my=float(h.K['nose'][1])+.02; hy=lambda M:M@V((0,my,mz)); wv=sp.get('eat',lambda t:0.)
        def bagp(t): return Mf(t)@(V(sp.get('bagat',(.10,-.31,1.13))))
        def hands(t):
            M=Mf(t); R=M.to_3x3(); b=bagp(t); w=val(wv,t); near=b+R@V((-.05,.02,.21)); up=R@V((.55,.35,.75)); mo=hy(M); tgt=near.lerp(mo-up.normalized()*.165,w)
            return {'Left':dict(at=b+R@V((.085,.02,-.03)),dir=R@V((-.75,-.45,.1)),palm=R@V((-.45,-.75,.0)),grip=30,pole=R@V((.6,.3,-.8))),'Right':dict(at=tgt,dir=(R@V((.35,-.15,-.9))).lerp(up,w),palm=(R@V((.2,.95,-.1))).lerp(R@V((.3,.9,-.5)),w),grip=38,pole=R@V((-.75,.2,-.6)))}
        return bagp,hands
    def person(s,k,sp):
        fr=s.fr; mk=dict(s=G.chef,c=G.clown,g=FK.granny)[k]; h=s.h[k]=mk(); Mf=sp['M'] if callable(sp['M']) else (lambda t,M=sp['M']:M); carry=sp.get('carry','wand' if k!='g' else None); pk=G.pack(h,k) if k!='g' else None; W=None; hands=sp.get('hands')
        if carry in('wand','gunbag'):
            W=s.gun(k,Mf,sp)
            if hands is None: hands=lambda t:G.wand_hands(W(t))
        if carry in('bag','gunbag'):
            bagp,bh=s.bag(k,Mf,sp)
            if carry=='bag': hands=bh
            else: hands=lambda t:{'Right':G.wand_hands(W(t))['Right'],'Left':bh(t)['Left']}
        def pose(t):
            d=stand(Mf(t),h,sp.get('spread',.14)); d.update(spine=val(sp.get('lean',0),t),head=val(sp.get('head',(0,0,0)),t),twist=val(sp.get('twist',0),t))
            if sp.get('sit'): d=dict(d,hips=(0,.05,.17),spine=6,feet={S:((sx*.20,-.52,.10),-50,12) for S,sx in(('Left',1),('Right',-1))},knee=.35,pole=(0,-.2,1))
            if hands: d['hands']=hands(t)
            if sp.get('look'): p,w=sp['look']; d['look']=(val(p,t),val(w,t))
            d['hips']=tuple(V(d['hips'])+V((.012*osc(t,.23,len(k)+ord(k)),0,.004*osc(t,.45,ord(k))))); return d
        r=RD.Rider(h,pose); s.r[k]=r; r.bake(fr); face(h,fr,s.vo,k,sp.get('face',{}),sp.get('blinks',[1.1,3.4]),sp.get('chew'),dict(s=1.1,c=1.3,g=1.)[k])
        if W: s.armed(k,W,sp,pk)
        if carry in('bag','gunbag'):
            b=base.link(bpy.data.objects.new('bag',ST.bag_mesh())); pf=base.link(bpy.data.objects.new('puff',ST.puff_mesh(1))); wv=sp.get('eat',lambda t:0.); bs=sp.get('bagscale',1.)
            for f in fr:
                t=(f-1)/FPS; M=Mf(t); put(b,f,Matrix.Translation(bagp(t))@M.to_quaternion().to_matrix().to_4x4()@Matrix.Rotation(math.radians(-12),4,'X'),val(bs,t))
                w0,w1=val(wv,t),val(wv,t+.02); on=carry=='bag' and .12<w0<.985 and w1>=w0; g=r.grip('Right',t) if on else Matrix(); put(pf,f,Matrix.Translation(g.translation+(-g.to_3x3().col[1])*.055)@g.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Z'),1. if on else 0.)
        return r
    def armed(s,k,W,sp,pk):
        w=G.wand(k); r=s.r[k]
        for f in s.fr: put(w,f,W((f-1)/FPS))
        G.hose(lambda t:r.point('Spine2',pk,t),lambda t:W(t)@G.REAR,s.fr,FPS)
        if sp.get('beam') : G.beam(lambda t:W(t)@G.TIP,sp['hit'] if callable(sp.get('hit')) else (lambda t:V(sp.get('hit',val(sp['aim'],t)))),sp['beam'],k,s.fr,FPS,ord(k)%7)
    def snake(s,sp):
        fr=s.fr; K.RINGS=230; h=s.h['m']=K.Snake(); h.frame.hide_render=True; pk=G.pack(h,'m') if sp.get('pack',True) else None; cache={}; RI=np.arange(K.RINGS)*K.DS
        def sweep(t):
            q=round(t*2400)
            if q not in cache:
                P,F=sp['path'](t); vv,M=h.sweep(P,F); L=h.length; vv=vv.copy(); c=vv.mean(1,keepdims=True); u=np.clip((L-RI)/.75,0,1); k=.34+.66*u*u*(3-2*u); vv=c+(vv-c)*k[:,None,None]; vv[RI>L]=np.array(P[0]); cache[q]=(vv.reshape(-1,3),M@Matrix.Translation((0,0,h.ground)),P)
            return cache[q]
        ST.baked(h.tube,fr,lambda f:sweep((f-1)/FPS)[0]); Mf=lambda t:sweep(t)[1]; hb=h.rig.data.bones['Hips'].head_local; W=s.gun('m',Mf,sp) if sp.get('carry','wand')=='wand' else None; hands=sp.get('hands') or ((lambda t:G.wand_hands(W(t))) if W else None)
        def pose(t):
            d=dict(M=Mf(t),hips=(hb.x,hb.y,hb.z-h.ground),spine=0,feet={},head=val(sp.get('head',(0,0,0)),t))
            if hands: d['hands']=hands(t)
            if sp.get('look'): p,w=sp['look']; d['look']=(val(p,t),val(w,t))
            return d
        r=RD.Rider(h,pose); s.r['m']=r; r.bake(fr); face(h,fr,s.vo,'m',sp.get('face',{}),sp.get('blinks',[.9,2.8]),None,1.1)
        if W: s.armed('m',W,sp,pk)
        o=G.one_shoe()
        for f in fr:
            t=(f-1)/FPS; P=V(sweep(t)[2][0]); toe=val(sp.get('toe',0),t); tl=val(sp.get('tilt',0),t); put(o,f,Matrix.Translation(P-V((0,0,.10)))@Matrix.Rotation(math.radians(toe),4,'Z')@Matrix.Rotation(math.radians(tl),4,'X')@Matrix.Translation((0,.0,0)))
        return r
    def bike(s,sp):
        """the pig man, four shoes, one tandem"""
        fr=s.fr; Mf=sp['M'] if callable(sp['M']) else (lambda t,M=sp['M']:M); ang=sp.get('ang',lambda t:2.3); dist=sp.get('dist',lambda t:0.); bk=BK.Tandem(); s.bk=bk; G.bike_gear(bk,fr,FPS,sp.get('power',lambda t:0.))
        for f in fr: t=(f-1)/FPS; bk.key(f,Mf(t),dist(t),ang(t),sp.get('parked',True))
        h=s.h['p']=G.pig(s.mode=='draft'); l=G.pig_legs(); y,z=BK.SAD[0]; down=sp.get('down')
        def pose(t):
            d=RD.seat_pose(Mf(t),0,ang(t),h,lean=val(sp.get('lean',13),t),bounce=val(sp.get('bounce',0.),t),head=val(sp.get('head',(0,0,0)),t))
            if down: d['hips']=(0,y+.02,.925); d['feet']={S:((sx*.21,y-.16+.03*sx,0),0,12) for S,sx in(('Left',1),('Right',-1))}; d['knee']=.25
            if sp.get('look'): p,w=sp['look']; d['look']=(val(p,t),val(w,t))
            return d
        def lpose(t):
            M=Mf(t); y,z=BK.SAD[0]; f={}; a0=ang(t)
            for S in('Left','Right'): sd=1 if S=='Left' else -1; a=a0+(math.pi if sd>0 else 0); f[S]=(BK.pedal(1,sd,a0)+V((-sd*.015,-.01,.012)),46+10*math.sin(a+.6),3)
            d=dict(M=M,hips=(0,y+.10,z+.045),pelvis=(0,0,2.2*math.sin(a0)),feet=f,knee=.34,pole=(0,-1,.5))
            if down: d.update(hips=(0,y+.10,.915),pelvis=(0,0,0),feet={S:((sx*.25,y+.30-.02*sx,0),0,14) for S,sx in(('Left',1),('Right',-1))},knee=.30,pole=(0,-1,.2))
            if sp.get('dance'): d=sp['dance'](t,d,V((0,y,z)))
            return d
        r=RD.Rider(h,pose); s.r['p']=r; r.bake(fr); q=RD.Rider(l,lpose); q.bake(fr); s.r['l']=q; face(h,fr,s.vo,'p',sp.get('face',{}),sp.get('blinks',[1.3,3.1]),None,1.35); return r
def build(shot,mode,frames):
    sc=base.fresh(); res,spp=QUALITY[mode]; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); vo=shot.get('vo',[]); C=Cast(shot,fr,mode)
    base.stage(res,spp); bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.10,.16,.36,1); bg.inputs[1].default_value=.10
    if shot.get('set')=='street': sets.city(); night_street()
    else:
        ki=KI.Kitchen(front=shot.get('front',False)); ki.lights(fr,FPS,shot.get('lamp',lambda t:1.),shot.get('haunt',lambda t:0.)); C.ki=ki; th=shot.get('things',{})
        for n,a in ki.all.items():
            e=th.get(n,{}); 
            for f in fr:
                t=(f-1)/FPS; loud=lips.mouth([v for v in vo if v[0]==e['voice']],t,'a')[1] if 'voice' in e else 0; a.key(f,e['M'](t) if 'M' in e else None,val(e.get('eye',0.),t),val(e.get('look',(0,0)),t),val(e.get('ang',1.),t),max(val(e.get('mouth',0.),t),min(1,1.15*loud)))
        for i,(e,sg) in enumerate(ki.doors):
            for f in fr: t=(f-1)/FPS; e.rotation_euler=(0,0,sg*math.radians(100)*val(shot.get('cup',lambda t,i:0.),0)if 0 else sg*math.radians(100)*shot['cup'](t,i) if 'cup' in shot else 0); e.keyframe_insert('rotation_euler',frame=f)
        pl=KI.plug(); pf=shot.get('plug')
        for f in fr: t=(f-1)/FPS; put(pl,f,pf(t,C) if pf else Matrix.Translation(KI.PLUG))
        end=lambda t:(pf(t,C) if pf else Matrix.Translation(KI.PLUG))@V((-.15,0,-.005))
        def cord(t): a=end(t); b=V((KI.FX+.40,KI.FY+.30,.16)); return G.bez(a,a+V((-.10,0,-.30)),V((2.75,1.75,.0)),b,24)*[1,1,1]*1.0,.013
        def cordz(t): p,r=cord(t); p[:,2]=np.maximum(p[:,2],.016); return p,r
        G.live_tube(cordz,fr,FPS,base.mat('CordOr',(.80,.24,.01),.45),8,'cord')
    if 'pig' in shot: C.bike(shot['pig'])
    for k,n in(('s','chef'),('c','clown'),('g','granny')):
        if n in shot: C.person(k,shot[n])
    if 'snake' in shot: C.snake(shot['snake'])
    if 'build' in shot: shot['build'](C,fr,FPS)
    for g in shot.get('ghosts',[]): g=dict(g); G.Ghost(g.pop('path'),g.pop('size'),g.pop('face'),fr,FPS,**g)
    for tf in shot.get('toast',[]):
        o=G.toast()
        for f in fr: M=tf((f-1)/FPS); put(o,f,M or Matrix(),1.25 if M else 0.)
    for x,y,z,tx,ty,tz,size,e,col in shot.get('fill',[]): l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=e; l.color=col; o=base.link(bpy.data.objects.new('Fill',l)); o.visible_camera=False; o.location=(x,y,z); o.rotation_euler=(V((tx,ty,tz))-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('Cam'); c.clip_start=.03; c.clip_end=500; o=base.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',5.6); c.lens=k['lens']
    def ev(v,t):
        if callable(v): return V(v(t))
        if isinstance(v[0],(list,tuple)): return V(curve([[a,list(b)] for a,b in v],t))
        return V(v)
    for f in fr:
        t=(f-1)/FPS; P,look=ev(k['at'],t),ev(k['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.0022
        if 'shake' in k: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(k['shake'],t)
        P=P+wob; fo=k.get('focus','look')
        if fo in C.r: r=C.r[fo]; fd=(r.point('Head',r.head['Head']+V((0,-.08,.09)),t)-P).length
        elif fo=='look': fd=(look-P).length
        else: fd=fo
        o.location=P; o.rotation_euler=(look+wob*.4-P).to_track_quat('-Z','Y').to_euler(); c.dof.focus_distance=fd
        for i,p in((o,'location'),(o,'rotation_euler'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF' and mode!='final': m.render_levels=min(m.render_levels,1)
    r=sc.render; cy=sc.cycles; r.fps=FPS
    if mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=10
    r.use_motion_blur=mode!='board'; r.motion_blur_shutter=.4; r.image_settings.compression=15; sc.view_settings.exposure=shot.get('exposure',.45); return sc,N
def night_street():
    for x in(-5.9,9.0,-20): l=bpy.data.lights.new('Lamp','SPOT'); l.energy=900; l.color=(1.,.72,.42); l.spot_size=2.3; l.shadow_soft_size=.15; o=base.link(bpy.data.objects.new('Lamp',l)); o.location=(x,1.9,4.6)
    l=bpy.data.lights.new('Moon','SUN'); l.energy=.55; l.color=(.55,.68,1.); l.angle=.05; o=base.link(bpy.data.objects.new('Moon',l)); o.rotation_euler=V((.35,-.75,.6)).to_track_quat('Z','Y').to_euler()
    l=bpy.data.lights.new('Shop','AREA'); l.energy=170; l.size=8; l.shape='RECTANGLE'; l.size_y=2; l.color=(1.,.78,.5); o=base.link(bpy.data.objects.new('Shop',l)); o.location=(0,4.4,2.3); o.rotation_euler=(math.radians(68),0,0); o.visible_camera=False
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); a=p.parse_args()
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        if a.res: QUALITY[a.mode]=(tuple(map(int,a.res.split('x'))),QUALITY[a.mode][1])
        if a.spp: QUALITY[a.mode]=(QUALITY[a.mode][0],a.spp)
        t0=time.time(); N=round(shot['s']*FPS); fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.at.split(',')] if a.at else shot['board'])] if a.mode=='board' else None
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if fr is None: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=range(x,min(N,y)+1)
        for f in fr:
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
