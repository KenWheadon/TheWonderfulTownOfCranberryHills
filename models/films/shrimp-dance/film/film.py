"""film.py MODE [--shot S01,S02] [--at t1,t2] [--res 960x540] [--spp 4] [--threads 2] : renders THE SHRIMP DANCE.
MODE: board (single stills, the shot's `board` times) | test (small, every --every pictures) | draft (every picture; those on disk are skipped, so it can stop and go on, and run several times at once)."""
import bpy, sys, os, math, random, time, argparse, numpy as np
from mathutils import Vector, Matrix, Quaternion
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from motion import curve, smooth
from beats import BT, FPS
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
QUALITY=dict(board=((960,540),12),test=((384,216),3),draft=((960,540),4))
from shots import SHOTS,START,SONG0
ev=lambda v,t:v(t) if callable(v) else curve([[a,list(b) if isinstance(b,(list,tuple)) else b] for a,b in v],t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); L=[]; t=r.uniform(.3,1.8)
    while t<s: L.append(t); t+=r.uniform(1.3,2.8)
    return L
def make(w,d):
    import people as PE, oldcast as OC, folk as FO, noon as NN, cyclops as CY, ew, noise as NO, shrimp as S
    h=dict(s=S.shrimp,c=OC.clown,d=NN.doreen,p=FO.pig,y=CY.cyclops,m=OC.Snake,w=ew.witness,q=NO.mime,l=NO.librarian,n=NN.man,h=PE.chef)[w]()
    if not hasattr(h,'sk_mouth'):
        try: h.sk_mouth=PE.mouth_point(h)
        except Exception: b=h.rig.data.bones['Head']; h.sk_mouth=b.head_local+V((0,-.10,.06))
    return h
def face(h,d,fr,vo,w,T):
    import lips, cyclops as CY
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,w); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d['blinks']])*1.4)
        for k,c in d.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        if w=='y': u=32; val.update(CY.lid_weights('lidU',u+(-31-u)*bl)); val.update(CY.lid_weights('lidL',-31+6*bl)); val['gaze_x']=.35*math.sin(t*.9+1); val['gaze_z']=.12+.2*math.sin(t*.6)
        elif w=='w': b=max(bl,val.get('blink',0)); val['blinkA']=2*b if b<.5 else 2-2*b; val['blink']=max(0,2*b-1); val['shock']=val.get('shock',0)*(1-b)
        else: val['blink']=min(1,max(bl,val.get('blink',0)))
        if w=='s': val['sway']=.45*math.sin(t*1.9)+.25*math.sin(t*4.3+1)+.5*loud*math.sin(t*17); val['frown']=val.get('frown',0)*(1-bl); val['smile']=val.get('smile',0)*(1-bl)
        for ob in h.parts.values():
            if getattr(ob.data,'shape_keys',None):
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    if kb.name[:3]=='wag': continue
                    kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def headm(a,t): G,P=a.solve(t); return a.world(t)@Tr(P['Head'])@G['Head'].to_4x4()@Tr(-a.head['Head'])
def gunner(d,base):
    """his revolver arm on top of whatever he is dancing. gun=dict(to=point or f(t), up=second it rises, down=, hold=1, shots=[...])"""
    import shrimp as S
    g=d['gun']; kick=lambda t:max([0]+[math.exp(-(t-b)*9)*min(1,(t-b)/.03) for b in g.get('shots',[]) if t>=b])
    def go(t,a):
        o=base(t,a) if base else {}; G,P=a.solve(t); W=a.world(t); sh=W@P['RightArm']; u=1. if g.get('hold') else smooth((t-g['up'])/g.get('dur',.22)) if 'up' in g else 0.
        if 'down' in g: u*=1-smooth((t-g['down'])/.4)
        fw=W.to_3x3()@V((0,-1,0)); tg=V(ev(g['to'],t)); lo=sh+fw*.62-V((0,0,1.15)); q=lo.lerp(tg,u); q=sh+(q-sh).normalized()*max(1.,(q-sh).length); D=(q-sh).length; k=kick(t); r=S.aim_hand(sh,q+V((0,0,.5*k*D)),(.36+.20*u)-.06*k,pole=(0,.2,-1)); r['w']=max(u,g.get('carry',1.)); o['Right']=r; return o
    return go
def build(shot,mode,frames,res,spp):
    import base; sc=base.fresh()
    import place as PL, people as Q, food as FD, props as K, actor as X, shrimp as S, spag, noon as NN, noir as N, deli as DE, snail as SN, folk as FO, lrset as LS, dance as DA, setpieces as SP
    K._c.clear(); FD.reset(); LS.clear(); sc=bpy.context.scene; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); TICK=[]; b0=shot.get('beat')
    beat=lambda t:(b0 if b0 is not None else 0)+t/BT
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    class R: pass
    R.fr=fr; R.T=T; R.key=key; R.hide=hide; R.A={}; R.TICK=TICK; R.shot=shot; R.beat=beat; A=R.A
    # ---- the place
    st=shot['set']; sign=None
    if st=='stop': sign=PL.stop(res,spp,near=shot.get('near',False),hole='m' in shot); 'm' in shot or None
    elif st=='card': N.TITLE[:]=['THE SHRIMP\nDANCE',shot.get('size_',.20)]; N.card(res,spp)
    else: PL.street(res,spp,**st)
    if 'hole' in shot: PL.manhole(shot['hole'][0],shot['hole'][1] if len(shot['hole'])>1 else None)
    if 'poster' in shot:
        po=PL.Poster(); fn=shot['poster']
        class Pt:
            def tick(s,t): po.set(*(fn(t) if callable(fn) else (0.,None)))
        TICK.append(Pt()); R.poster=po
        if sign is not None and 'shake' in shot:
            for f in fr: t=T(f); sign.rotation_euler=(0,.05*math.sin((t-shot['shake'])*38)*math.exp(-(t-shot['shake'])*4)*(t>shot['shake']),0); sign.keyframe_insert('rotation_euler',frame=f)
    # ---- people
    for w in 'scdpymwqlnh':
        if ('hero' if w=='s' else w) not in shot: continue
        d=shot['hero' if w=='s' else w]; h=make(w,d); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); kw={}; seq=d.get('seq'); z=d.get('z',0.)
        if seq is not None: kw.update(DA.routine([(q,n) for q,n in seq],b0 if b0 is not None else 0,d.get('ph',0),d.get('k',1.),arms=d.get('arms'),start=d.get('start',0.)))
        for k in('dance','hands','root','look','lean','fling','travel'):
            if k in d: kw[k]=d[k]
        if 'move' in d: r0=kw.get('root'); mv=d['move']; kw['root']=(lambda r0,mv:lambda t:tuple(p+q for p,q in zip(r0(t) if r0 else (0,0,0),mv(t))))(r0,mv)
        if w=='m':       # he only ever comes up to the waist
            h.tube.hide_render=True; b=h.rig.data.bones; z=z-(h.zc-h.ground)-.03; r0=kw.get('root'); kw['root']=(lambda r0:lambda t:(0,0,d.get('rise',lambda t:0)(t)-(.0 if not seq else .20*sum(1 for _ in [0] if [n for q,n in sorted(seq) if q<=beat(t)][-1:] in (['down'],['back'])))))(r0); kw['plant']=False; kw['floor']=False
            h.frame.hide_render=True; [setattr(q,'hide_render',True) for q in h.frame.children]
        if 'gun' in d: kw['hands']=gunner(d,kw.get('hands'))
        kw.setdefault('plant',True); a=X.Actor(h,d.get('clip','77_02'),at=d['at'],yaw=d.get('yaw',0),z=z,t0=d.get('t0',2.2),time=d.get('time',.0 if 'clip' not in d else 1.),**kw); a.d=d; P0,D0=a.c.sample(a.ct(0))
        if 'walk' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['walk']); v=j-i
        else: v=D0[0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); 
        if w=='n':
            face(h,dict(d,face={}),fr,[],w,T); no=NN.Noon(h,h.eo); import lips
            for f in fr:
                t=T(f); v,loud=lips.mouth(vo,t,'n'); val={k:x*1.05 for k,x in v.items()}; val['aa']=max(val['aa'],.45*loud*(1-max(v['mm'],v['ff']))); bl=max([0]+[1-abs(t-b)/.10 for b in d['blinks']]); no.pose(f,headm(a,t),ev(d['mins'],t),look=ev(d.get('eyes',(0,0)),t),lid=min(1.02,ev(d.get('lid',.34),t)+.8*max(0,bl)),low=.28,brow=ev(d.get('brow',.1),t),val={k:x for k,x in val.items() if k in NN.KEYS},t=t)
        else: face(h,d,fr,vo,w,T)
        if w=='w': h.gaze(fr,T,d.get('gaze',lambda t:(3*math.sin(t*1.7),2*math.sin(t*1.1)))); h.pupil(fr,T,d.get('pupil',lambda t:1.))
        if w=='d' and shot.get('bees',1):
            for i in range(5):
                B=NN.Bee(i)
                for f in fr: t=T(f); B.key(f,headm(a,min(t,d.get('bees_to',99)))@h.hivec,t+7)
        if w=='s':       # his tail keeps time
            h.parts['tail'].hide_render=abs((d.get('yaw',0)+180)%360-180)<=45      # from the front only its tip shows under the coat, and it looks like something else
            o=h.parts['tail']; me=o.data; n=len(me.vertices); v=np.empty(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); u=np.clip((v[:,1]-.12)/.42,0,1)**1.2; me.shape_keys or o.shape_key_add(name='Basis')
            for nm,ax,g in(('wagside',0,.30),('wagup',2,.26)): q=v.copy(); q[:,ax]+=u*g; kb=o.shape_key_add(name=nm); kb.data.foreach_set('co',q.ravel()); kb.slider_min=-2; kb.slider_max=2
            wg=d.get('wag',(lambda t:(.8*math.sin(beat(t)*pi),.35*abs(math.sin(beat(t)*pi)))) if b0 is not None else (lambda t:(.1*math.sin(t*2),0)))
            for f in fr:
                for nm,x in zip(('wagside','wagup'),wg(T(f))): kb=me.shape_keys.key_blocks[nm]; kb.value=x; kb.keyframe_insert('value',frame=f)
        if w=='s' and 'sit' in d:       # sitting down: the coat lies flat on his legs, or you look into it like a pipe
            o=h.parts['skirt']; me=o.data; n=len(me.vertices); v=np.empty(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); bb=h.rig.data.bones; H0,K0=bb['LeftUpLeg'].head_local,bb['LeftLeg'].head_local; z1,z0=v[:,2].max(),v[:,2].min(); u=np.clip((z1-.03-v[:,2])/.16,0,1); u=u*u*(3-2*u); m=np.clip((H0.z-v[:,2])/(H0.z-K0.z),0,1.3); yc=H0.y+(K0.y-H0.y)*m; q=v.copy(); f=v[:,1]<yc; q[:,1]=yc+(v[:,1]-yc)*np.where(f,1-u*.60,1-u*.97); q[:,0]*=1-.10*u
            me.shape_keys or o.shape_key_add(name='Basis'); kb=o.shape_key_add(name='sit'); kb.data.foreach_set('co',q.ravel())
            for f in fr: kb.value=d['sit'](T(f)); kb.keyframe_insert('value',frame=f)
        if w=='p' and 'extra' in d:          # POP: more little legs, second d['extra']
            t0=d['extra']; R.legs=[]
            for i,(dy,ph) in enumerate(((-.13,0),(.17,.5),(.02,.25))):
                l=FO.pig_legs(); sc_=(.62,.62,.50)[i]; hz=l.rig.data.bones['LeftUpLeg'].head_local.z; yaw=d.get('yaw',0); off=Matrix.Rotation(math.radians(yaw),3,'Z')@V((0,dy,0)); top=.84
                b=X.Actor(l,'77_02',at=(a.at.x+off.x,a.at.y+off.y),yaw=yaw,t0=2.2,time=0.,z=l.ground+top-hz*sc_+z,dance=(lambda ph:lambda t:DA.legs(beat(t)*1.15+ph))(ph),plant=False,floor=False); b.turn=a.turn; b.bake(fr); R.legs+=list(l.parts.values())
                for f in fr:
                    t=T(f); G,P=a.solve(t); q=a.world(t)@P['Hips']; k=1. if t0<=-5 else max(.001,min(1,(t-t0)/.10)*(1+.35*math.exp(-(t-t0)*9)*math.sin((t-t0)*26))) if t>=t0 else .001; l.rig.scale=(sc_*k,)*3; l.rig.location=(q.x+off.x,q.y+off.y,q.z-.06-hz*sc_*k); l.rig.keyframe_insert('scale',frame=f); l.rig.keyframe_insert('location',frame=f)
                    for o in l.parts.values(): hide(o,t>=t0,f)
    # ---- the boombox, and who is under it
    if 'snail' in shot:
        d=dict(yaw=0,v=.12,blinks=[1.1]); d.update(shot['snail']); d['z']=d['at'][2]; d['at']=d['at'][:2]; s=SN.Snail(d); s.bake(fr,T,[]); R.snail=s
    if 'box' in shot:
        k=shot['box']; bx=PL.Boombox(); amp=k.get('amp',1.)
        for f in fr:
            t=T(f); M=s.world(t)@Tr((0,.20,k.get('dz',.345)))@R_(math.radians(k.get('turn',0)),'Z')@R_(.02*math.sin(beat(t)*pi),'Y') if 'on' in k else Tr(ev(k['at'],t))@R_(math.radians(k.get('yaw',0)),'Z'); key(bx.e,M,f); bx.tick(f,ev(amp,t),beat(t))
    # ---- the revolver
    if 's' in A and 'gun' in A['s'].d:
        a=A['s']; D=a.d['gun']; g=S.revolver(); star=N.star()
        for f in fr:
            t=T(f); M=S.gun_matrix(a,t); key(g,M,f); on=[b for b in D.get('shots',[]) if 0<=t-b<.085]; key(star,M@Tr(S.MUZZLE)@R_(f*1.3,'Y'),f,1. if on and t-on[0]<.045 else .6); hide(star,bool(on),f); hide(g,t>=D.get('from',-9),f)
        for i,b in enumerate(D.get('shots',[])): mz=S.gun_matrix(a,b)@S.MUZZLE; dr=(S.gun_matrix(a,b).to_3x3()@V((0,-1,0))); FD.flash(fr,T,b,mz+dr*.10,160); FD.puff(fr,T,b+.03,mz+dr*.08,.17,6,3+i,(.75,.75,.78),life=1.1)
    # ---- what gets shot turns into spaghetti, and something of theirs lands on top
    def solid(L,name):
        """what these objects look like now, as one still thing about its own middle"""
        dg=bpy.context.evaluated_depsgraph_get(); VV=[];FF=[];mi=[];ms=[]
        for o in L:
            e=o.evaluated_get(dg); me=e.to_mesh(); n=len(VV); VV+=[tuple(e.matrix_world@v.co) for v in me.vertices]; b=len(ms); ms+=[m for m in o.data.materials] or [None]
            for p in me.polygons: FF.append([n+i for i in p.vertices]); mi.append(b+min(p.material_index,len(ms)-b-1))
            e.to_mesh_clear()
        P=np.array(VV); c=(P.max(0)+P.min(0))/2; me=bpy.data.meshes.new(name); me.from_pydata((P-c).tolist(),[],FF); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.shade_smooth(); return base.link(bpy.data.objects.new(name,me)),V(c),float(np.ptp(P[:,2]))
    for i,k in enumerate(shot.get('hit',[])):
        t0=k['t']; w=k['who']; a=A[w]; OB=[o for o in a.p.parts.values()]+(R.legs if w=='p' and hasattr(R,'legs') else []); f0=round(t0*FPS)+1; a.bake([f0]); sc.frame_set(f0); bpy.context.view_layer.update(); q=a.world(t0)@a.solve(t0)[1]['Hips']; at=(q.x,q.y); keep=[a.p.parts[n] for n in k.get('keep',[]) if n in a.p.parts]
        if k.get('keep') and not keep: print('no such part',w,k['keep'],list(a.p.parts))
        it=solid(keep,'kept') if keep else None; fl=k.get('z',PL.WK if at[1]>1.95 else 0.); vis=[o for o in OB if not o.hide_render]
        s=spag.Spag(vis,at,t0,floor=fl,seed=i+3,hold=.16,R=k.get('R',.46),H=k.get('H',.27),n=430); TICK.append(s)
        for o in OB:
            for f in fr: hide(o,T(f)<t0 and not(w=='p' and o in getattr(R,'legs',[]) and False),f)
        FD.puff(fr,T,t0,V((*at,fl+.9)),.50,7,20+i,(.95,.80,.55),life=.5)
        if it:
            o,c,hh=it; zt=s.top()+hh*k.get('sink',.36); tl=t0+.12
            for f in fr: t=T(f); u=max(0,t-tl); z=max(zt,c.z-4.9*u*u); tn=math.sqrt(max(.01,c.z-zt)/4.9); v=u-tn; z+=.06*abs(math.sin(v*11))*math.exp(-v*7) if v>0 else 0; m=min(1,u/tn); key(o,Tr(c.lerp(V((*at,z)),m) if False else V((c.x+(at[0]-c.x)*m,c.y+(at[1]-c.y)*m,z)))@R_(k.get('tip',.25)*m,'X')@R_(k.get('spin',.6)*m,'Z'),f); hide(o,t>=t0,f)
    for i,k in enumerate(shot.get('piles',[])):
        s=spag.Spag(None,k['at'],-9,floor=k.get('z',PL.WK if k['at'][1]>1.95 else 0.),still=True,seed=k.get('seed',3+i),R=k.get('R',.46),H=k.get('H',.27),n=430); TICK.append(s)
        if 'item' in k:        # (who, parts): built only for the thing on top
            w,parts=k['item']; h=make(w,{}); print('PARTS',w,list(h.parts)); bpy.context.view_layer.update(); o,c,hh=solid([h.parts[n] for n in parts if n in h.parts],'kept'); o.matrix_world=Tr((*k['at'],s.top()+hh*k.get('sink',.36)))@R_(k.get('tip',.25),'X')@R_(k.get('spin',.6),'Z'); [setattr(q,'hide_render',True) for q in list(h.parts.values())+([h.tube,h.frame]+list(h.frame.children) if w=='m' else [])]
    for g in shot.get('do',[]): g(R)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=base.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam.get('fstop',8); cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=2000; cd.sensor_width=36; lq=None; SHK=[k['t'] for k in shot.get('hit',[])]+shot.get('thud',[])
    for f in fr:
        t=T(f); pos,look=V(ev(cam['at'],t)),V(ev(cam['look'],t)); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*cam.get('shake',.014); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e+V((math.sin(t*1.7),math.sin(t*1.3+2),math.sin(t*2.1+4)))*cam.get('hand',.004); P=pos+wob; fo=cam.get('focus'); fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo) if fo else look; r=(look+wob*.4-P).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=P; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if not isinstance(cam['lens'],(list,tuple)) else curve(cam['lens'],t); cd.dof.focus_distance=max(.1,(fp-P).length); cd.keyframe_insert('lens',frame=f)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if st!='card':     # a soft light that goes with the camera, so that faces are not in shade
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=2.2; l.energy=shot.get('fill',60); l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.parent=o; lo.location=(0,.9,.2); lo.rotation_euler=(math.radians(-9),0,0)
    r=sc.render; cy=sc.cycles; r.resolution_x,r.resolution_y=res; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.use_light_tree=False; cy.adaptive_min_samples=3; cy.light_sampling_threshold=.05
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF': m.render_levels=min(1 if mode!='test' else 0,m.render_levels)
    if mode!='board':
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.node_tree else ()):
                if n.type=='TEX_NOISE' and not n.inputs['Detail'].is_linked: n.inputs['Detail'].default_value=min(2.5,n.inputs['Detail'].default_value)
    r.use_motion_blur=False; r.use_persistent_data=True; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.25 if st!='card' else .4); r.image_settings.file_format='PNG'; r.image_settings.compression=15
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
