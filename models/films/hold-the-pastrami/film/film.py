"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders HOLD THE PASTRAMI. MODE: board | draft. Pictures already on disk are skipped."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector; pi=math.pi
QUALITY={'board':dict(res=(960,540),spp=14),'draft':dict(res=(960,540),spp=6)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
def face(h,a,fr,vo,who,T):
    import lips, cyclops as CY
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        if who=='c':
            u=a['lid']; u=curve(u,t) if isinstance(u,list) else u; val.update(CY.lid_weights('lidU',u+(-31-u)*bl)); val.update(CY.lid_weights('lidL',-31+6*bl)); val['gaze_x']=.35*math.sin(t*.9+1); val['gaze_z']=.12+.2*math.sin(t*.6)
        else: val['blink']=min(1,bl+val.get('shut',0))*(1-min(1,val.get('wince',0)))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def chef():
    import people as PE, crowd as CR
    d=os.path.join(HERE,'mpfb/targets/expression/units/asian'); EX={k:{a:b for a,b in v.items() if os.path.exists(f'{d}/{a}.target.gz')} for k,v in {**CR.EX,'talk':{'mouth-open':.45,'mouth-part-later':.2}}.items()}; f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; f(s,cfg)
    PE.Person.__init__=init
    try: h=PE.chef()
    finally: PE.Person.__init__=f
    h.TALL=1.; return h
def office():
    import uniform as U
    return U.man('caucasian',.35,'average','skin_middleage_caucasian_male.jpg','hair_short02','outfit_male_elegantsuit01',(.075,.085,.115),base={'mouth-corner-puller':.1},eyes='eyes_lightblue.png')
def specs(h):
    import crowd as CR, people as Q; from people import prim, fabric
    G_=h.garments['outfit_male_elegantsuit01'][0]; nz=h.rig.data.bones['Neck'].head_local.z; red=fabric('GoatTie',(.42,.02,.025),.6,600,.2); wh=fabric('GoatCollar',(.85,.85,.83),.8,500,.1)
    def front(x,z): q=G_[(np.abs(G_[:,2]-z)<.03)&(np.abs(G_[:,0]-x)<.04)]; return float(q[:,1].min()) if len(q) else -.12
    L=[prim('box',V((0,front(0,nz-.035)-.014,nz-.030)),(.040,.026,.036),red,(.2,0,0),.008)]; P=[(z,front(0,z)-.010) for z in np.linspace(nz-.05,nz-.34,6)]
    for (z0,y0),(z1,y1) in zip(P,P[1:]): L.append(prim('box',V((0,(y0+y1)/2,(z0+z1)/2)),(.056,.007,z0-z1+.004),red,(math.atan2(y1-y0,z0-z1),0,0),.001))
    for sx in(-1,1): L.append(prim('box',V((sx*.026,front(sx*.02,nz-.05)+.012,nz-.012)),(.044,.006,.034),wh,(-.55,0,sx*.55),.002))
    h.rigid('Spine2',L,'tie')
    CR.specs(h,__import__('people').mat('GoatSpecs',(.01,.01,.012),.25)); return h
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import cyclops as CY, deli as D, actor as X, props as K, people as Q, bar as B, animals as AN, omfx
    K._c.clear(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); area=B.room(not shot.get('noboard'))
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f):
        for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    A={}; MAKE=dict(c=CY.cyclops,s=chef,g=lambda:specs(office()))
    for w in 'csg':
        kw_='u' if w=='s' else w
        if kw_ not in shot: continue
        h=MAKE[w](); h.TALL=CY.TALL if w=='c' else 1.; d=shot[kw_]; kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(w,'mouth',tuple(round(x,2) for x in a.mouth(0)),tuple(round(x,2) for x in a.mouth(shot['s'])))
    c,s,g=A.get('c'),A.get('s'),A.get('g')
    if g and 'gone' in shot: g.show(shot['gone'],fr)
    def palm(a,S,t): G_,P_=a.solve(t); W=a.world(t); H=S+'Hand'; m=a.head[H+'Middle1']-a.head[H]; n=a.palm(S); R=W.to_3x3()@G_[H]; return W@P_[H]+R@(m*.95+n*.020),(R@n).normalized(),(R@m).normalized()
    if s and not shot.get('noknife'):
        k=K.knife()
        for f in fr: key(k,s.grip('Right',T(f)),f)
    if s and 'arcs' in shot: omfx.arcs(shot['arcs'],fr,T,s)
    # ---- the food in the air, and what the chef does with it
    if 'stack' in shot:
        st=shot['stack']; r=random.Random(4); hits=[-1]*st.get('n0',0)
        for a_,b_,n in st.get('add',[]): hits+=[a_+(b_-a_)*(i+.5)/n for i in range(n)]
        for i,th in enumerate(hits):
            o=D.slice_obj(i+2); dx,dy,an=r.uniform(-.010,.010),r.uniform(-.010,.010),r.uniform(0,6.3)
            for f in fr:
                t=T(f); p,n,m=palm(s,'Left',t); up=n.lerp(V((0,0,1)),.6).normalized(); up=(up+V((-.12,1,0))*st.get('tip',0)).normalized(); h=.010+.0056*i; sway=.05*h*math.sin(t*3.3)*(h/.1); u=max(0,1-(t-th)/.10) if t>=th else 0; key(o,basis(m,up,p+up*(h+.10*u)+V((dx+sway,dy,0)))@Matrix.Rotation(an,4,'Z'),f,1.25); o.scale[2]=.45; o.keyframe_insert('scale',frame=f); hide(o,t>=th,f)
    for bl in shot.get('blast',[]):
        b=dict(bl); to=b.pop('to'); t0=b.pop('t0'); fx_=c.world(0).to_3x3()@V((0,-1,0)); src=lambda t:c.mouth(t)+fx_*.02+V((0,0,-.012)); kw=dict(dur=.45,speed=5.5,stop=1.,vanish=to=='palm'); kw.update(b); aim=(lambda t:palm(s,'Left',t)[0]+V((0,0,shot.get('stack',{}).get('n0',0)*.0056+.02))) if to=='palm' else (lambda t:V(to)); D.burst(fr,T,t0,src,aim,**kw)
    if 'nutdrop' in shot:                         # one nutmeg bounces off the headband
        o=D.nut(); t0=shot['nutdrop']
        for f in fr:
            t=T(f); hd=s.point('Head',V((0,s.p.sk['f']+.01,s.p.sk['top']-.05)),t0); u=t-t0; p=hd+V((.0,.55,.20))*(-u/.18) if u<0 else hd+V((.06,.36,.9))*u+V((0,0,-4.9*u*u)); key(o,Matrix.Translation(p)@Matrix.Rotation(u*15,4,'X'),f,1.5); hide(o,u>-.18 and p.z>B.TOP,f)
    for d in shot.get('food',[]):
        k=d['k']; o=B.served(d.get('kind','pastrami'),d.get('n',2),d.get('size',1.7),d.get('w',.34),d.get('seed',0)) if k=='tray' else B.pyramid(d.get('kind','pastrami'),(0,0,0),d['n']) if k=='pyr' else B.boat((0,0,0),d.get('yaw',0),d.get('size',1.)) if k=='boat' else B.piece(d.get('kind','pastrami'))
        if k=='piece': o.scale=(d.get('size',1.7),)*3; o.rotation_euler=(0,0,d.get('yaw',1.8))
        elif 'yaw' in d: o.rotation_euler=(0,0,d['yaw'])
        for f in (fr if 'path' in d or 't' in d or 'until' in d else fr[:1]):
            t=T(f); o.location=V(curve(d['path'],t)) if 'path' in d else V(d['at']); o.keyframe_insert('location',frame=f)
            if 't' in d or 'until' in d: hide(o,d.get('t',-9)<=t<d.get('until',99),f)
    for d in shot.get('bite',[]):                 # a piece on its way to a mouth
        a=A[d['who']]; o=B.piece(d['kind']); sz=d.get('size',1.7); I=d.get('S','Right')+'HandIndex3'
        for f in fr:
            t=T(f); p=a.point(I,a.tail[I],t)+V(d.get('off',(0,0,0))); u=smooth((t-d['t0']+.12)/.12); p=V(d['rest']).lerp(p,u); key(o,Matrix.Translation(p)@Matrix.Rotation(d.get('yaw',1.7),4,'Z'),f,sz); [c_.keyframe_insert('scale',frame=f) for c_ in o.children]; hide(o,t<d['t1'],f)
    if 'chop' in shot:                            # slices leap off the board
        cc=V(shot['chop']); r=random.Random(8)
        for i in range(24):
            o=D.slice_obj(i); ti=-.3+i*.075; vx=r.uniform(-.55,.55); vy=r.uniform(-.05,.55); vz=r.uniform(1.4,2.4); w=[r.uniform(-7,7) for _ in range(3)]
            for f in fr:
                t=T(f)-ti; tt=max(0,t)*.62; p=cc+V((.04+vx*tt,vy*tt,.03+vz*tt-4.6*tt*tt)); p.z=max(p.z,cc.z+.006+.002*(i%6)); key(o,Matrix.Translation(p)@Matrix.Rotation(w[0]*tt,4,'X')@Matrix.Rotation(w[1]*tt,4,'Y')@Matrix.Rotation(w[2]*tt+i,4,'Z'),f,1.15); hide(o,t>=0,f)
        for i in range(12): o=D.slice_obj(i); o.location=cc+V((-.05,0,.004+.005*i)); o.rotation_euler=(0,0,i*2.4); o.scale=(1.2,1.2,.45)
    for d in shot.get('salmon',[]):
        o=B.salmon()
        for f in fr:
            t=T(f); P=d['path'](t,A,palm); on=P is not None
            if on: M,sz,sh=P; key(o,M,f,sz); [(setattr(o.data.shape_keys.key_blocks[k],'value',x),o.data.shape_keys.key_blocks[k].keyframe_insert('value',frame=f)) for k,x in {**dict(flap=0,wrap=0,droop=0),**sh}.items()]
            hide(o,on,f)
    for d in shot.get('poof',[]): K.Poof(d['at'],d['t'],fr,size=d['size'],seed=d.get('seed',0),slow=d.get('slow',1.),petals=d.get('petals',46))
    # ---- the regulars
    def beast(o,d,at):
        o.rotation_mode='XYZ'; o.scale=(d.get('size',1.),)*3
        for f in fr:
            t=T(f); o.location=V(curve(d['path'],t)) if 'path' in d else V(at); o.rotation_euler=(0,0,math.radians(d['yaw'])); o.keyframe_insert('location',frame=f)
            for x in('turn','nod'): b=o.data.shape_keys.key_blocks[x]; b.value=curve(d[x],t) if x in d else .1*math.sin(t*1.3+at[0]*3); b.keyframe_insert('value',frame=f)
            if 'grow' in d: tt=t-d['grow']; e=1. if tt>.6 else 1-math.exp(-14*max(tt,0))*math.cos(26*max(tt,0)); o.scale=(max(.05,e)*d.get('size',1.),)*3; o.keyframe_insert('scale',frame=f); hide(o,tt>=0,f)
            if 'until' in d: hide(o,t<d['until'],f)
    for d in shot.get('goat',[]): o=B.goat(d.get('keys',False)); B.tie(o); beast(o,{**dict(yaw=-90),**d},d.get('at',B.GOAT))
    if 'gtalk' in shot:                           # the goat himself says it
        import lips; B.jaw(o); k=o.data.shape_keys.key_blocks['jaw']
        for f in fr: v,l=lips.mouth(vo,T(f),'g'); k.value=min(1,.12+max(v['aa'],.75*v['oo'],.6*l)) if l>.03 else 0; k.keyframe_insert('value',frame=f)
    if 'llama' in shot: beast(AN.soldier('llama'),{**dict(yaw=0),**shot['llama']},shot['llama'].get('at',B.LLAMA))
    if 'duck' in shot: beast(AN.soldier('duck'),{**dict(yaw=180,size=.9),**shot['duck']},shot['duck'].get('at',B.DUCK))
    if 'keys' in shot:
        o=B.car_keys(); o.location=(*shot['keys'],B.TOP+.012); o.scale=(1.9,)*3; o.rotation_euler=(0,0,.7)
        if 'keys_until' in shot: [hide(o,T(f)<shot['keys_until'],f) for f in fr]
    if 'ride' in shot:
        e,gg=B.goat_car(); e.rotation_euler=(0,0,pi/2)
        for f in fr: e.location=V(curve(shot['ride'],T(f))) if 0 else V([np.interp(T(f),[k[0] for k in shot['ride']],[k[1+i] for k in shot['ride']]) for i in range(3)]); e.keyframe_insert('location',frame=f)
        gg.data.shape_keys.key_blocks['turn'].value=0
    if c and 'cane' in shot:
        k=D.cane()
        if shot['cane']=='tap':
            for f in fr: t=T(f); o=c.grip('Left',t).translation; p=c.point('Hips',c.head['Hips']+V((.12+.32*math.sin(t*4.2),-1.15,0)),t); p=V((p.x,p.y,.012)); key(k,basis((1,0,0),o-p,o),f,(o-p).length/1.265)
        else: a_,b_=map(V,shot['cane']); d=a_-b_; key(k,basis((1,0,0),d,b_+d.normalized()*1.265),1)
    # ---- camera and light
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cv=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.35)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t) if isinstance(fo,str) else cv(fo,t); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=curve(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.keyframe_insert('lens',frame=f); cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): area(*l)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=QUALITY[mode]['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=QUALITY[mode]['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.volume_bounces=1; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False; cy.volume_step_rate=3; cy.volume_max_steps=40; cy.use_light_tree=True; cy.denoising_prefilter='FAST' if mode=='draft' else 'ACCURATE'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and shot.get('blur',False); r.motion_blur_shutter=shot.get('shutter',.4); v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.85); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default='~/w/out'); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); p.add_argument('--every',type=int,default=1); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or range(1,N+1,a.every):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
