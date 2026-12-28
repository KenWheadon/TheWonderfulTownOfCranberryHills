"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders LOOSE CHANGE. MODE: board | draft | final. Re-running skips pictures already on disk."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(960,540),spp=20),'draft':dict(res=(768,432),spp=7),'final':dict(res=(1920,1080),spp=64)}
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
        else: val['blink']=min(1,bl)*(1-min(1,val.get('wince',0)))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    if kb.name=='slip': continue
                    kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import crowd as CR, cyclops as CY, deli as D, laundro as LA, gear as G, actor as X, props as K, people as Q
    K._c.clear(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); LA.build(); LA.light()
    w0=shot.get('wash'); late=shot['id']>='S16'; LA.spin(fr,T,lambda n,t:(5.2*(t if not w0 else max(0,t-w0)-.5*(1-math.exp(-2*max(0,t-w0)))) if late else 0) if n==f'W{LA.MINE}' else 5.2*t)
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f):
        for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    A={}
    for w in 'cdnkg':
        if w not in shot: continue
        h=CY.cyclops() if w=='c' else CR.MAKE[w](); h.TALL=CY.TALL if w=='c' else 1.; d=shot[w]; kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
        for S,g in (d.get('curl') or {}).items(): pass
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(w,'mouth',tuple(round(x,2) for x in a.mouth(0)))
    # ---- the food
    loaves=shot.get('loaf',[]); loaves=[loaves] if isinstance(loaves,dict) else loaves
    def slab(L,t,k): at,o,ti=L['at'](t); W=A[L['who']].world(t).to_3x3(); fw=W@V((0,-1,0)); n=(V((0,0,1))*math.cos(ti)-fw*math.sin(ti)).normalized(); sd=W@V((1,0,0)); a=max(0,o-.06)*4.2*k*(1 if k>0 else .3)*(-2 if (sd.cross(n)).dot(fw)>0 else 2)*-1; n2=Matrix.Rotation(a,3,sd)@n if k else n; return at+n*k*o,n2,sd,o   # k: -.5 bottom slice, .5 top
    for L in loaves:
        for k in(-.5,.5):
            b=D.bread()
            for f in fr: p,n,sd,_=slab(L,T(f),k); key(b,basis(sd,n,p)@Matrix.Rotation(math.pi/2,4,'X'),f,1.5)
        if 'fill' in L:
            t0,n=L['fill']; bl=shot['blast'][0]
            for i in range(n):
                th=t0+(bl.get('dur',.45)*(i+.6)/n*.75+.14)/bl.get('slow',1.); o=D.slice_obj(i+2); L.setdefault('hits',[]).append(th)
                for f in fr: t=T(f); p,nn,sd,gap=slab(L,t,-.5); key(o,basis(sd,nn,p+nn*(.013+min(.0085*i,(gap-.026)*i/n)))@Matrix.Rotation(i*2.4,4,'Z')@Matrix.Diagonal((1,1,.4,1)),f,1.3); o.scale[2]=.42; o.keyframe_insert('scale',frame=f); hide(o,t>=th,f)
    c=A.get('c')
    for bl in shot.get('blast',[]):
        b=dict(bl); to=b.pop('to'); fl=b.pop('flop',0); t0=b.pop('t0'); fx=c.world(0).to_3x3()@V((0,-1,0)); src=lambda t:c.mouth(t)+fx*.02+V((0,0,-.012)); kw=dict(dur=.45,speed=5.5); kw.update(b)
        if fl: aim=lambda t:src(t)+fx*.35+V((0,0,-.12))
        elif to=='loaf': L=loaves[0]; aim=lambda t:slab(L,t,0)[0]; kw['stop']=1.
        elif isinstance(to,str): v=A[to]; aim=lambda t:v.mouth(t)+V((0,0,.03)); kw.update(stick=(v,SH.SPLAT[to]),seed=SH.SEED[to],stop=1.); sl=kw.get('slow',1.); D.dusty(v.p,fr,T,t0+.16/sl)
        else: aim=lambda t:V(to); kw['stop']=1.
        D.burst(fr,T,t0,src,aim,**kw)
    for w in shot.get('worn',''):
        if w not in A: continue
        for i,(x,z,an,sl) in enumerate(SH.SPLAT[w]):
            o,_=D.draped(A[w].p,x,A[w].p.sk_mouth.z+z,an,SH.SEED[w]*10+i,sl); kb=o.data.shape_keys.key_blocks['slip']
            for f in fr: kb.value=1 if shot.get('slip')!=w else 1-.6*math.exp(-1.1*T(f)); kb.keyframe_insert('value',frame=f)
        D.dusty(A[w].p,fr,lambda f:9,0)
    for i,(x,y,z,r) in enumerate(shot.get('litter',[])): o=D.slice_obj(i+1); o.location=(x,y,z+.004); o.rotation_euler=(0,0,r); o.scale=(1.05,1.05,.45)
    if 'grime' in shot:
        rng=random.Random(2); m=Q.mat('NutDust',(.34,.19,.085),.9); L=[Q.prim('sph',V((x+rng.gauss(0,.08),y+rng.gauss(0,.06),z+.002)),(rng.uniform(.002,.005),)*3,m,bevel=0,seg=6) for x,y,z in shot['grime'] for _ in range(70)]; K.join(L,'grime'); o=D.nut(); o.location=(-2.55,-.02,.913); o.rotation_euler=(1.4,0,.6)
    # ---- money, cane, laundry
    if c and shot['id']<'S12' and shot['id']!='S01':
        S=shot.get('bill','Right'); b=D.bill()
        for f in fr:
            M=c.grip(S,T(f)); o=M.translation; fing=-(M.to_3x3()@V((0,1,0))); H=c.solve(T(f)); W=c.world(T(f)).to_3x3(); fing=(W@H[0][S+'Hand']@(c.head[S+'HandMiddle1']-c.head[S+'Hand'])).normalized(); key(b,basis(fing,V((0,0,1)),o+fing*.075) if fing.z<.6 else basis(W@V((1,0,0)),fing,o+fing*.075),f,1.25)
    held=shot['id'] in('S02','S03','S04','S06','S08','S18') and ('Left' if shot['id']!='S06' else 'Right')
    if c and (held or 'tap' in shot):
        S,tip=shot.get('tap',(held,None)); k=D.cane()
        for f in fr:
            t=T(f); o=c.grip(S,t).translation; p=tip(t,c) if tip else c.world(t)@V((.36 if S=='Left' else -.36,-.42,0)); p=V((p.x,p.y,.012)); key(k,basis((1,0,0),o-p,o),f,(o-p).length/1.265)
    if 'cane_at' in shot: a,b=map(V,shot['cane_at']); k=D.cane(); d=(a-b); a=b+d.normalized()*1.265; key(k,basis((1,0,0),d,a),1)
    if 'sack' in shot:
        s=D.sack()
        for f in fr: t=T(f); key(s,Matrix.Translation(c.grip(shot['sack'],t).translation+V((0,0,.02)))@Matrix.Rotation(.07*math.sin(t*3.1),4,'Y'),f,1.12)
    elif shot['id'] in('S02','S03','S04','S18'): s=D.sack(); s.location=(1.75,.55,.74); s.scale=(1.12,)*3
    g=A.get('g')
    def inmouth(t): return g.mouth(t)
    if 'munch' in shot or 'snack' in shot:   # granny and her sandwich
        s0,s1=D.sandwich(False,9),D.sandwich(True,9)
        def where(t):
            W=g.world(t).to_3x3(); fw=W@V((0,-1,0)); sd=W@V((1,0,0)); m=g.mouth(t)
            if 'munch' in shot: u=smooth(t/.35)-smooth((t-.80)/.5); p=(V(g.at)+fw*.34+sd*.16+V((0,0,1.16))).lerp(m+fw*.040+V((0,0,-.05)),u)
            else: p=V(g.at)+fw*.27+V((0,0,1.20))
            return p,fw,sd
        def hd(t,a):
            p,fw,sd=where(t); L=dict(at=p-V((0,0,.135))+sd*.05-fw*.02,dir=V((0,0,1))-sd*.35+fw*.1,palm=-sd*.3+fw*.95,pole=sd-V((0,0,.7)),grip=34,w=1); R=dict(at=p-V((0,0,.135))-sd*.05-fw*.02,dir=V((0,0,1))+sd*.35+fw*.1,palm=sd*.3+fw*.95,pole=-sd-V((0,0,.7)),grip=34,w=1)
            if 'munch' in shot:
                v=smooth((t-2.6)/.5); y=smooth((t-3.6)/.5); G2,P2=c.solve(4.3); R2=c.world(4.3)@(P2['RightHand']+G2['RightHand']@((c.head['RightHandMiddle1']-c.head['RightHand'])*.95))+V((.12,0,.15)); at=V(R['at']).lerp(V(g.at)+fw*.18-sd*.24+V((0,0,.92)),v).lerp(R2,y); R=dict(at=at,dir=V(R['dir']).lerp(fw,v),palm=V(R['palm']).lerp(V((0,0,-1)),v),pole=R['pole'],grip=34+30*v-45*smooth((t-4.25)/.15)*1,w=1)
            return {'Left':L,'Right':R}
        g.k['hands']=hd; g._memo.clear(); g.bake(fr)
        for f in fr:
            t=T(f); p,fw,sd=where(t); M=basis(sd,(0,0,1),p); bit='snack' in shot or t>=.62; key(s0,M,f,1.3); key(s1,M,f,1.3); hide(s0,not bit,f); hide(s1,bit,f)
        if 'munch' in shot:
            for i in range(4):
                q=D.coin(); t1=4.28+.07*i; p0=c.point('RightHandMiddle1',c.head['RightHandMiddle1'],4.3)+V((0,0,.11))
                for f in fr: t=T(f); G_,P_=c.solve(t); W=c.world(t); pal=W@(P_['RightHand']+G_['RightHand']@((c.head['RightHandMiddle1']-c.head['RightHand'])*.95+c.palm('Right')*.035)); u=max(0,t-t1); z=max(pal.z+.012+.004*i,p0.z-4.9*u*u); on=z<=pal.z+.013+.004*i; h=V((pal.x+.018*math.cos(i*1.7),pal.y+.018*math.sin(i*1.7),z)); key(q,Matrix.Translation(h)@Matrix.Rotation(0 if on else u*20+i,4,'X'),f,1.25); hide(q,t>=t1,f)
    if 'coin' in shot:
        q=D.coin(); st=shot['coin']
        for f in fr: t=T(f); M=c.solve(t); W=c.world(t); tip=W@(M[1]['RightHandIndex3']+M[0]['RightHandIndex3']@(c.tail['RightHandIndex3']-c.head['RightHandIndex3'])); key(q,Matrix.Translation(tip+V((0,.008+.03*smooth((t-st)/.2),0)))@Matrix.Rotation(math.pi/2,4,'Y'),f,1.2); hide(q,t<st+.2,f)
    if 'sackat' in shot: s=D.sack(); s.location=(-2.0,2.9,1.50); s.scale=(1.,1.,.55); s.location.z=1.16+.66*.55
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cv=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None; view={}
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.4)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=curve(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.keyframe_insert('lens',frame=f); cd.dof.focus_distance=max(.1,(fp-Pp).length); view[f]=Matrix.Translation(Pp)@r.to_matrix().to_4x4()
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if 'lens' in shot:   # it hits the glass, one slice after another, until there is only pastrami
        t0=shot['lens']; src=lambda t:c.mouth(t)+V((.02,0,-.012)); D.burst(fr,T,t0,src,lambda t:V((3.66,1.46,1.80)),n=22,dust=300,haze=5,nuts=6,dur=.8,speed=4.5,spread=.13)
        spots=[(.030,.012,.30),(-.040,-.014,.40),(.012,-.030,.52),(-.022,.030,.62),(.052,-.016,.72),(-.060,.020,.80),(0.,.0,.88)]
        for i,(x,y,dt) in enumerate(spots):
            s=D.slice_obj(i+1); m=s.data.copy(); s.data=m; mt=m.materials[0].copy(); m.materials[0]=mt; p=mt.node_tree.nodes['Principled BSDF']; mt.node_tree.links.new(p.inputs['Base Color'].links[0].from_socket,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.30; p.inputs['Subsurface Weight'].default_value=0
            for f in fr: t=T(f); u=max(0,t-t0-dt); z=-.115+.0045*i; e=min(1,(t-t0-dt+.12)/.12); key(s,view[f]@Matrix.Translation((x*(e if e<1 else 1),y-.006*u,z-.9*(1-max(0,e))))@Matrix.Rotation(i*1.3+.8*(1-max(0,e)),4,'Z'),f,.95); s.scale[2]=.3; s.keyframe_insert('scale',frame=f); hide(s,e>0,f)
    for l in shot.get('fill',[]): G.area(*l)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=QUALITY[mode]['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=QUALITY[mode]['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and shot['id'] in('S06','S08','S15'); r.motion_blur_shutter=.4; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.35); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or range(1,N+1):
            pth=f'{out}/{f:04d}.png'
            if not fr and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
