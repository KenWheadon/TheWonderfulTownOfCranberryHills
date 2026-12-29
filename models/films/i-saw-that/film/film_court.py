"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders RUG COURT. MODE: board | draft | final. Re-running skips pictures already on disk."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(960,540),spp=20),'draft':dict(res=(768,432),spp=7),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
def chewing(a,t):
    """-1..1, which cheek it is in"""
    return next((math.sin((t-x)*15.5)*min(1,(t-x)/.12)*min(1,max(0,y-t)/.12) for x,y in a.get('chew',[]) if x<=t<y),0)
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        if who=='d':
            q=chewing(a,t)*(1-min(1,loud*1.5)); val['chewL'],val['chewR']=max(0,q),max(0,-q); val['aa']*=.85; val['lidA']=2*bl if bl<.5 else 2-2*bl; val['lidB']=0 if bl<.5 else 2*bl-1; val['shock']=val.get('shock',0)*(1-bl); b=a.get('belly',0); val['belly']=b if not isinstance(b,tuple) else b[0]+(b[1]-b[0])*smooth((t-b[2])/.8)
            val['eyes_left']=max(0,.25*math.sin(t*.9+1)); val['eyes_right']=max(0,-.25*math.sin(t*.9+1))
        else: val['blink']=min(1,bl)*(1-min(1,val.get('wince',0)))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def bitten(names,C,R,fr,T):
    """a mouthful missing out of everything made of these materials, round a place in the room"""
    for n in names:
        m=bpy.data.materials.get(n); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=16; L.new(g.outputs['Position'],z.inputs[0]); d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=C; L.new(g.outputs['Position'],d.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.16; a.inputs[2].default_value=-.08; L.new(z.outputs[0],a.inputs[0]); s=N.new('ShaderNodeMath'); L.new(d.outputs['Value'],s.inputs[0]); L.new(a.outputs[0],s.inputs[1]); c=N.new('ShaderNodeMath'); c.operation='GREATER_THAN'; L.new(s.outputs[0],c.inputs[0]); L.new(c.outputs[0],N['Principled BSDF'].inputs['Alpha'])
        for f in fr: c.inputs[1].default_value=R(T(f)); c.inputs[1].keyframe_insert('default_value',frame=f)
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import court as CO, moth, gown, street as ST, gear as G, actor as X, props as K, people as Q
    K._c.clear(); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[])
    if isinstance(shot['rack'].get('shape'),float): z0=shot['rack']['shape']; shot['rack']['shape']=lambda x,z:CO.moth_shape(x,z+z0,.93)
    S=CO.build(shot)
    if shot['rack'].get('bites'): CO.bite_time(S['rack'],fr,T)
    if 'bite' in shot: b=shot['bite']; bitten(['Coir','InkB'],b['at'],lambda t:b['r'] if t>=b['t'] else -1,fr,T)
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    A={}
    for w in 'cdjp':
        if w not in shot: continue
        h=moth.dennis(mode!='final') if w=='d' else gown.MAKE[w](); d=shot[w]; kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(w,'mouth',tuple(round(x,2) for x in a.mouth(0)))
    if 'd' in A:
        a=A['d']; wing=a.d.get('wing',lambda t:(.92+.02*math.sin(t*2),0))
        for f in fr:
            for sx,M in a.p.wings.at(a,T(f),*wing(T(f))).items(): key(a.p.wings.o[sx],M,f)
    c=A.get('c')
    if c and not shot.get('held'):      # the bag, and one Cheeto at a time
        bag=Q.link(bpy.data.objects.new('bag',ST.bag_mesh())); puff=Q.link(bpy.data.objects.new('puff',ST.puff_mesh(3)))
        for f in fr:
            t=T(f); W=c.world(t).to_3x3(); fw=W@V((0,-1,0)); g=c.grip('Left',t).translation; key(bag,basis(-(W@V((1,0,0)))*-1,V((0,0,1))-fw*.12,g+fw*.015+V((0,0,.035))-(W@V((1,0,0)))*.05),f,1.05)
            GR,PR_=c.solve(t); M=c.world(t); tip=lambda b:M@(PR_[b]+GR[b]@(c.tail[b]-c.head[b])); a_,b_=tip('RightHandIndex3'),tip('RightHandThumb3'); e=c.mouth(t); near=(a_-e).length; key(puff,basis((e-a_).normalized()+V((0,0,.6))+fw*.5,fw,a_+fw*.016+V((0,0,.014))+(e-a_).normalized()*.022),f,1.5); hide(puff,any(x-.48<t<x+.02 for x in c.d['te']),f)
    if 'j' in A:
        a=A['j']; g=CO.gavel()
        for f in fr: t=T(f); u=a.d['hands'].lift(t); o=a.grip('Right',t).translation; d=V((.08,-1,.05+1.0*u)).normalized(); up=V((0,0,1)); key(g,basis(d.cross(up),up-d*up.dot(d),o+d*.235),f)
    if 'swing' in shot:
        L=S['lamp'][0]; from shots import fly
        for f in fr:
            t=T(f); off=V((0,0,0))
            for b in shot['swing']:
                if t>b: an=fly(b)[0]; off-=V((math.cos(an),math.sin(an),0))*.20*math.sin((t-b)*7)*math.exp(-(t-b)*1.6)
            r=V((0,0,1)).rotation_difference(V((-off.x,-off.y,1.45)).normalized()); key(L,Matrix.Translation(CO.LAMP+off)@r.to_matrix().to_4x4(),f)
    if 'yank' in shot:
        o=S['carpet']
        for f in fr: u=max(0,(T(f)-shot['yank'])/.55); o.location=(0,-5.5*min(1,u)**1.6,.0); o.keyframe_insert('location',frame=f)
    if 'held' in shot:                  # what is left of the carpet, in two guilty hands
        n=90; P=[]; L_,R_=(c.grip(s,1.).translation for s in('Left','Right')); m=(L_+R_)/2
        for i in range(n):
            u=i/(n-1); y=m.y-.05+.10*smooth(u*5)+2.6*max(0,u-.12); z=m.z+.02 if u<.02 else m.z*(1-smooth((u-.02)/.24))+.012+.10*abs(math.sin(u*26))*(1-u)*smooth((u-.2)/.1); w=.60+.02*smooth(u/.35)
            P.append([(m.x+(j/8*2-1)*w,y+.012*math.sin(j*2.1),z+.018*math.sin(j*2.4+u*9)*(1-u)) for j in range(9)])
        CO.sheet(np.array(P),CO.carpet_mat(),'held')
    if 'paid' in shot:                  # the fee
        w=c.p.parts['wig']; w.hide_render=True; dg=bpy.context.evaluated_depsgraph_get(); me=w.data.copy(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); v=(v-(v.max(0)+v.min(0))/2)*[.42,.36,.36]; me.vertices.foreach_set('co',v.ravel()); o=Q.link(bpy.data.objects.new('fee',me)); a=A['d']
        for f in fr: t=T(f); W=a.world(t).to_3x3(); G_=W@a.solve(t)[0]['Head']; k=chewing(a.d,t); key(o,Matrix.Translation(a.mouth(t)+G_@V((.004*k,-.010,-.030+.008*abs(k))))@(G_@Matrix.Rotation(.10*k,3,'Y')).to_4x4(),f)
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=Q.link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cv=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v); lq=None; view={}
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*cam.get('hand',.4)
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length); view[f]=Matrix.Translation(Pp)@r.to_matrix().to_4x4()
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): G.area(*l)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=QUALITY[mode]['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=QUALITY[mode]['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and shot['id'] in('S10','S11','S12','S14','S17','S22'); r.motion_blur_shutter=.4; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.35); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('/home/claude/w/i-saw-that/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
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
