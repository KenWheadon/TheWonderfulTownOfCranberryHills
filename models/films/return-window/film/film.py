"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders RETURN WINDOW. MODE: board | draft | final. Re-running skips pictures already on disk."""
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
        else: val['blink']=min(1,max(bl,val.get('blink',0)))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def receipt_mat():
    """white till paper with rows of print"""
    import people as Q
    m=Q.mat('Till3',(.93,.93,.90),.6); t=m.node_tree; N,L=t.nodes,t.links
    if 'uvn' in N: return m
    p=N['Principled BSDF']; uv=N.new('ShaderNodeTexCoord'); uv.name='uvn'; s=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'],s.inputs[0])
    def M(op,x,y): q=N.new('ShaderNodeMath'); q.operation=op; [L.new(z,q.inputs[i]) if hasattr(z,'links') else setattr(q.inputs[i],'default_value',z) for i,z in enumerate((x,y))]; return q.outputs[0]
    row=M('MULTIPLY',s.outputs[1],62.); inrow=M('GREATER_THAN',M('FRACT',row,0),.5); wn=N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='2D'; c=N.new('ShaderNodeCombineXYZ'); L.new(M('FLOOR',row,0),c.inputs[1]); L.new(M('FLOOR',M('MULTIPLY',s.outputs[0],26.),0),c.inputs[0]); L.new(c.outputs[0],wn.inputs[0]); ink=M('MULTIPLY',inrow,M('GREATER_THAN',wn.outputs[0],.42)); ink=M('MULTIPLY',ink,M('MULTIPLY',M('GREATER_THAN',s.outputs[0],.10),M('LESS_THAN',s.outputs[0],.90)))
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(ink,x.inputs[0]); x.inputs[6].default_value=(.90,.90,.87,1); x.inputs[7].default_value=(.10,.10,.13,1); L.new(x.outputs[2],p.inputs['Base Color']); return m
def ribbon(P,side,w,name='receipt',v0=0.,v1=1.):
    import people as Q
    n=len(P); me=bpy.data.meshes.new(name); me.from_pydata([tuple(p+s*k*w/2) for p,s in zip(P,side) for k in(-1,1)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]); u=me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv=(l.vertex_index%2,v0+(v1-v0)*(1-(l.vertex_index//2)/(n-1)))
    me.materials.append(receipt_mat()); me.shade_smooth(); return Q.link(bpy.data.objects.new(name,me))
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import nana as NA, haunt as HA, store as ST, cyclops as CY, gear as G, actor as X, props as K, people as Q, fx as FX, lips
    K._c.clear(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[])
    tubes,tm=ST.build(near=shot.get('near',1),far=shot.get('far',1)); area0=len(bpy.data.objects)
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    if 'dark' in shot:
        e=tm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; b=sc.world.node_tree.nodes['Background'].inputs[1]; e0,b0,l0=e.default_value,b.default_value,tubes[0].energy
        for f in fr:
            k=max(.05,shot['dark'](T(f))); e.default_value=e0*k; e.keyframe_insert('default_value',frame=f); b.default_value=b0*k; b.keyframe_insert('default_value',frame=f)
            for l in tubes: l.energy=l0*k; l.keyframe_insert('energy',frame=f)
    A={}
    for w in 'wtc':
        if w not in shot: continue
        h=CY.cyclops() if w=='c' else NA.nana() if w=='w' else NA.todd(); d=shot[w]
        if w=='c': h.TALL=CY.TALL
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(w,'mouth',tuple(round(x,2) for x in a.mouth(0)))
    if ('slimed' in shot or 'toddslime' in shot) and 't' in A: NA.slime(A['t'].p)
    # ---- the blender
    if 'b' in shot:
        d=dict(shot['b']); g=d['at']; d['at']=lambda t:g(t,A.get('w')); h=HA.Haunt(); h.bake(fr,T,d,vo,lips); A['b']=h
        if 'champs' in shot:
            gold=Q.mat('BeltGold',(.95,.62,.16),.20,1.); red=Q.mat('BeltRed',(.65,.02,.05),.25,.2); L=[HA.lathe([(.0725,.118),(.0745,.120),(.0715,.146),(.0695,.148)],Q.mat('BeltL2',(.02,.016,.018),.5),'bb'),Q.prim('cyl',V((0,-.079,.128)),(.062,.052,.008),gold,(math.pi/2-.2,0,0),.002,32),Q.prim('cyl',V((0,-.084,.129)),(.038,.032,.008),red,(math.pi/2-.2,0,0),.001,24)]; o=K.join(L,'bbelt'); o.parent=h.root
        if 'slip' in shot:   # the receipt pops up
            t0=shot['slip']; P=[V((.004*math.sin(i*.9),-.010+.03*(i/14)**2,.30+.022*i)) for i in range(15)]; o=ribbon(P,[V((1,0,0))]*15,.058,v1=.3); o.parent=h.root
            for f in fr: u=smooth((T(f)-t0)/.18); o.location=(0,0,-.16+.20*u); o.hide_render=u<=0; o.keyframe_insert('location',frame=f); o.keyframe_insert('hide_render',frame=f)
    if 'glow' in shot: # the blender is off screen, its light is not
        at,e=shot['glow']; l=bpy.data.lights.new('Gl','POINT'); l.color=(.25,1.,.30); l.shadow_soft_size=.12; o=Q.link(bpy.data.objects.new('Gl',l)); o.location=at
        for f in fr: t=T(f); l.energy=e*(1+.25*math.sin(t*23)+.15*math.sin(t*41+1)); l.keyframe_insert('energy',frame=f)
    # ---- handbag
    if 'c' in A or shot['id'] in('S01','S02','S03','S04','S06'):
        o=NA.purse(); w,c=A.get('w'),A.get('c')
        for f in fr:
            t=T(f); gr=lambda a,S:a.grip(S,t).translation; sw=.10*math.sin(t*4.1)
            if 'holds' in shot: p=gr(c,'Right' if shot['holds']=='Right' else 'Left'); y=c.yaw
            elif shot['id']=='S08': u=shot['purse'](t); p=gr(w,'Right').lerp(gr(c,'Left'),u); y=w.yaw; sw*=.4+math.sin(math.pi*u)
            else: G_,P_=w.solve(t); p=w.world(t)@(P_['RightForeArm']+G_['RightForeArm']@((w.head['RightHand']-w.head['RightForeArm'])*.45)); y=w.yaw
            key(o,Matrix.Translation(p+V((0,0,-.004)))@Matrix.Rotation(y+math.pi/2*(shot['id']!='S08'),4,'Z')@Matrix.Rotation(sw,4,'Y'),f)
    # ---- weather in the store
    rng=random.Random(5)
    if 'rattle' in shot:
        for o in ST.JUNK:
            ph=rng.uniform(0,6); r0=o.rotation_euler.z
            for f in fr: t=T(f); k=smooth((t-.4)/1.2); hp=.022*k*max(0,math.sin(t*rng.uniform(22,24)+ph)); o.location=V(o['home'])+V((.006*k*math.sin(t*37+ph),0,hp)); o.rotation_euler=(0,.05*k*math.sin(t*29+ph),r0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    if 'papers' in shot:
        c=V((.15,.45,1.45))
        for i in range(shot['papers']):
            o=ribbon([V((0,0,z*.021+.006*math.sin(z+i))) for z in range(-3,4)],[V((1,0,0))]*7,.105,'paper'); r=rng.uniform(.45,1.25); a0=rng.uniform(0,6.28); w=rng.uniform(1.8,3.4); z0=rng.uniform(-.45,.75); ax=V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized(); wo=rng.uniform(3,8)
            for f in fr: t=T(f); k=smooth((t-(.7 if shot['id']=='S06' else -1)-i*.03)/.8); a=a0+w*t; key(o,Matrix.Translation(c+V((r*math.cos(a),r*math.sin(a)*.8,z0*k+.18*math.sin(t*1.7+i)-(1-k)*.8)))@Matrix.Rotation(wo*t,4,ax),f,max(.001,k))
    if 'confetti' in shot:
        cols=[Q.mat('Cf%d'%i,x,.5) for i,x in enumerate(((.9,.62,.10),(.75,.03,.35),(.10,.65,.20),(.10,.35,.85),(.9,.9,.88)))]
        B=[]
        for i in range(560): B.append((rng.uniform(-1.7,1.7),rng.uniform(-6.2,-.2),rng.uniform(1.2,5.6),rng.uniform(.55,.95),V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized(),rng.uniform(4,10)))
        for f in fr:   # one mesh a picture, far quicker than 560 animated objects
            t=T(f); v=[]; q_=[]; mi=[]
            for i,(x,y,z,sp,ax,wo) in enumerate(B):
                zz=z-sp*t
                if zz>3.3: continue
                M=Matrix.Translation((x+.12*math.sin(t*2+i),y,max(.004,zz)))@(Matrix.Rotation(wo*t+i,4,ax) if zz>.004 else Matrix.Rotation(i,4,'Z')); k=len(v); v+=[tuple(M@V((a,b,0))) for a,b in((-.02,-.03),(.02,-.03),(.02,.03),(-.02,.03))]; q_.append((k,k+1,k+2,k+3)); mi.append(i%5)
            me=bpy.data.meshes.new('cf'); me.from_pydata(v,[],q_); [me.materials.append(m) for m in cols]; me.polygons.foreach_set('material_index',mi); FX.only(Q.link(bpy.data.objects.new('cf',me)),f)
    for d in shot.get('rings',[]): FX.ring(dict(col=(1.,.95,.75),power=3.,**d),fr,T)
    # ---- a very long receipt
    if 'receipt' in shot:
        a=A['t']; n=46
        for f in fr:
            t=T(f); r=a.grip('Right',t).translation; l=a.grip('Left',t).translation; top=V(((r.x+l.x)/2-.01,min(r.y,l.y)-.022,r.z+.05)); P=[]
            for i in range(n): u=i/(n-1); z=top.z-1.05*u; P.append(V((top.x+.010*math.sin(u*9+t*1.3)*u*2,top.y-.10*math.sin(min(1,u*2.4)*1.57)*(.5)+.012*math.sin(u*14-t*2)*u,z)) if z>.93 else V((top.x+.03*math.sin(u*8),top.y-.05-.62*(u-(top.z-.93)/1.05),.915+.012*abs(math.sin(u*30)))))
            FX.only(ribbon(P,[V((1,.05,0)).normalized()]*n,.082,v1=1.),f)
    if 'slimed' in shot or 'toddslime' in shot:   # everything behind him too
        g=Q.mat('Goo',(.10,.36,.022),.12,Coat_Weight=.6); L=[]
        for i in range(260):
            a=rng.uniform(0,6.28); d=abs(rng.gauss(0,.62)); s=rng.uniform(.015,.10)*(1.3-min(1,d)); x,z=math.cos(a)*d*1.5,1.45+math.sin(a)*d
            if z<.1: continue
            L.append(Q.prim('sph',V((x,2.99,z)),(s,.018,s*rng.uniform(1,1.5)),g,bevel=0,seg=10))
            if s>.05: L.append(Q.prim('sph',V((x+s*.2,2.99,z-s*1.4)),(s*.22,.014,s*rng.uniform(2,4)),g,bevel=0,seg=8))
        for i in range(60): s=rng.uniform(.012,.06); L.append(Q.prim('sph',V((rng.uniform(-1.,1.),rng.uniform(.05,.58),.902)),(s,s*rng.uniform(.7,1.3),.010),g,bevel=0,seg=10))
        K.join(L,'goo')
        if 'slimed' in shot:  # one drop runs off his fringe
            o=Q.prim('sph',V((0,0,0)),(.014,.014,.020),g,bevel=0,seg=14); a=A['t']; e=a.p.eye
            for f in fr: t=T(f); u=(t%1.6)/1.6; p=a.point('Head',V((-e.x*.9,a.p.eyef-.030,e.z-.002)),t); st=smooth(u/.55); fall=max(0,u*1.6-.88); key(o,Matrix.Translation(p+V((0,-.004,-.012*st-4.9*fall*fall)))@Matrix.Diagonal((1,1,1+.7*st*(fall==0),1)),f,max(.01,min(1,u*3)))
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cv=lambda v,t:V(v(t,A)) if callable(v) else V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None
    if callable(cam['at']): # a tracking camera glides, it does not bob with her steps
        f0=cam['at']; cam=dict(cam,at=lambda t,A:sum((V(f0(max(0,min(shot['s'],t+d)),A)) for d in(-.5,-.25,0,.25,.5)),V((0,0,0)))/5)
        l0=cam['look']; cam['look']=lambda t,A:sum((V(l0(max(0,min(shot['s'],t+d)),A)) for d in(-.5,-.25,0,.25,.5)),V((0,0,0)))/5
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.0016
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=QUALITY[mode]['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=QUALITY[mode]['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and shot['id'] in('S09','S10','S11','S16'); r.motion_blur_shutter=.4; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',-.15); r.image_settings.file_format='PNG'; r.image_settings.compression=15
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
