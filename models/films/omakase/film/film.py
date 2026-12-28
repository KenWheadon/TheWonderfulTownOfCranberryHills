"""film.py MODE [--shot S01,S02] [--t 0.5,1.2] [--threads N] [--out DIR] : renders OMAKASE. MODE: board | draft | final"""
import bpy, addon_utils, sys, os, math, time, argparse, random
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
LT=os.environ.get('LT','1')=='1'
QUALITY={'board':dict(res=(960,540),spp=20),'draft':dict(res=(960,540),spp=8),'final':dict(res=(1920,1080),spp=48)}
from shots import SHOTS, rifle
from motion import curve
def trail_mesh():
    me=bpy.data.meshes.get('trail')
    if me: return me
    n=10; W=[(math.cos(2*math.pi*i/n)*(1-.9*z),math.sin(2*math.pi*i/n)*(1-.9*z),z) for z in(0,.33,.66,1) for i in range(n)]; me=bpy.data.meshes.new('trail'); me.from_pydata(W,[],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)]); me.shade_smooth()
    m=bpy.data.materials.new('Trail'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'],s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.34; r.inputs[4].default_value=0; L.new(s.outputs[2],r.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.72,.36,1); e.inputs[1].default_value=1.6; tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); me.materials.append(m); return me
def build(shot,mode,frames=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import people as Q, props as K, setroom as S, animals as A, actor as X
    K._c.clear(); random.seed(1); sc=bpy.context.scene; q=QUALITY[mode]; sc.render.fps=FPS; n=shot['f']; fr=list(range(0,n+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS
    S.room(ceil=shot.get('ceil',True),mid=shot.get('midlantern',True)); area=S.light(); S.board(); cam=shot['cam']
    if 'fill' in shot: a,b,s,e=shot['fill']; area(a,b,s,e,(1,.88,.74))
    def actor(p,d,**k):
        kw={x:d[x] for x in('time','t0','anchor','look','lean','curl','floor','z','plant','root','fling','pin') if x in d}; hd=d.get('hands') or None
        if hd: kw['hands']=hd
        a=X.Actor(p,d['clip'],at=d['at'],yaw=d['yaw'],**{**kw,**k}); 
        import numpy as np
        if 'travel' in d:   # run along the yaw
            i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); f=j-i
        else: f=a.c.sample(a.ct(d.get('face_yaw',0)))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(f[1],f[0])+math.pi/2); a._memo.clear()
        a.bake(fr); a.face(d.get('face',{}),fr); return a
    chef=None; team=[]
    def key(o,M,f):
        o.rotation_mode='QUATERNION'; l,r,s=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    if 'chef' in shot:
        chef=actor(Q.chef(),shot['chef'])
        if shot['chef'].get('knife'):
            k=K.knife()
            for f in fr: key(k,chef.grip('Right',T(f)),f)
    for d in shot.get('seals',[]):
        a=actor(Q.seal(d['k'],detail=len(shot['seals'])<3),d); a.d=d; team.append(a); g=K.carbine(); u=d.get('until',99); a.show(u,fr)
        for f in fr:
            t=T(f); td=d.get('drop',99); t_=min(t,td); aim=d['aim'](t_) if callable(d['aim']) else d['aim']; M=rifle(a,t_,aim,d['low'](t_))
            if t>td: tt=t-td; p=M.translation+V(d.get('toss',(.5,-.4,1.8)))*tt+V((0,0,-4.9*tt*tt)); p.z=max(p.z,.05); M=Matrix.Translation(p)@Matrix.Rotation(6*tt,4,V((.6,.5,.6)).normalized())@M.to_3x3().to_4x4()
            key(g,M,f); g.hide_render=T(f)>=u and td>90; g.keyframe_insert('hide_render',frame=f)
        if shot.get('lasers'):
            b=K.prim('cyl',V((0,0,0)),(.004,.004,1),Q.mat('Laser',(.1,1,.2),.4,emit=6),bevel=0); 
            for f in fr: M=rifle(a,T(f),d['aim'],0); p=M@V((-.03,-.42,.066)); e=V(d['aim'])+V((.1*math.sin(d['k']*3+f*.2),0,.1*math.cos(d['k']*2+f*.17))); key(b,Matrix.Translation((p+e)/2)@(e-p).to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Diagonal((1,1,(e-p).length,1)),f); b.hide_render=T(f)<.30; b.keyframe_insert('hide_render',frame=f)
    import fx
    fx.extra(shot,fr,T,chef,team,key,rifle)
    flights=[]
    for d in shot.get('fly',[]):
        o=K.sushi(d['kind']); tr=K.link(bpy.data.objects.new('trail',trail_mesh())); t0,t1=d['t0'],d['t1']; p0=V(d['frm']) if 'frm' in d else chef.grip(d['hand'],t0).translation; to=d['to']; e=d.get('ease',1)
        def pos(t,to=to,p0=p0,t0=t0,t1=t1,d=d,e=e):
            u=max(0,min(1,(t-t0)/(t1-t0))); w=u*e+(1-e)*u*u if e<1 else u; p1=team[to].mouth(t) if isinstance(to,int) else V(to); return p0.lerp(p1,w)+V((0,0,d['arc']*4*w*(1-w)))
        flights.append((d,pos))
        for f in fr:
            t=T(f); on=t<=t1 and (t>=t0-.6 if 'hand' in d else t>=t0); p=pos(t) if t>=t0 else (chef.grip(d['hand'],t).translation if 'hand' in d else p0); s=d['size']; sp=d['spin']; tt=max(0,t-t0); R=Matrix.Rotation(sp[0]*tt+.4,4,'Z')@Matrix.Rotation(sp[1]*tt,4,'Y')@Matrix.Rotation(sp[2]*tt*.4+.25,4,'X'); key(o,Matrix.Translation(p)@R@Matrix.Scale(s,4),f); o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
            b=pos(max(t0,t-.10)); L=(p-b).length; v=t0<t<=t1 and L>.02; key(tr,Matrix.Translation(p)@(b-p if v else V((0,0,1))).to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Diagonal((.012*s,.012*s,max(L,.01),1)),f); tr.hide_render=not v; tr.keyframe_insert('hide_render',frame=f)
    if 'fan' in shot: # sushi thrown in an arc, like stars
        d=shot['fan']; rng=random.Random(5)
        for i in range(d['n']):
            o=K.sushi(('salmon','maki_','tuna','tamago')[i%4]); tr=K.link(bpy.data.objects.new('trail',trail_mesh())); ti=d['t0']+i*.035; p0=chef.grip(d['hand'],ti).translation; an=math.radians(d['dir']+d['spread']*(i/(d['n']-1)-.5)); v=V((math.cos(an),math.sin(an),rng.uniform(-.02,.22)))*d['speed']*rng.uniform(.9,1.1)
            for f in fr:
                t=T(f); tt=t-ti; on=tt>=0; p=p0+v*max(tt,0); s=1.8; key(o,Matrix.Translation(p)@Matrix.Rotation(4*max(tt,0)+i,4,'Z')@Matrix.Rotation(1.2*max(0,tt)+i*.7,4,'Y')@Matrix.Scale(s,4),f); L=min(.16,v.length*max(tt,0)); key(tr,Matrix.Translation(p)@(-v).to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Diagonal((.02,.02,max(L,.01),1)),f)
                for x in(o,tr): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
    if 'dice' in shot:
        c=V(shot['dice']); b=K.salmon_block(); b.rotation_euler=(0,0,.05)
        N=16
        for f in fr: u=min(1,max(0,T(f)/1.3)); b.location=c-V((.06-.063*u,.0,0)); b.scale=(1-.6*u,1,1); b.keyframe_insert('location',frame=f); b.keyframe_insert('scale',frame=f)
        rng=random.Random(8)
        for i in range(N):
            o=K.slab(); ti=-.25+i*.085; vx=rng.uniform(-.15,.75); vy=rng.uniform(-.05,.55); vz=rng.uniform(1.5,2.5); w=[rng.uniform(-6,6) for _ in range(3)]
            for f in fr:
                t=T(f)-ti; tt=max(0,t)*.62; p=c+V((.055+vx*tt,vy*tt,.03+vz*tt-4.6*tt*tt)); 
                if p.z<c.z+.006: p.z=c.z+.006+.002*(i%5)
                key(o,Matrix.Translation(p)@Matrix.Rotation(w[0]*tt,4,'X')@Matrix.Rotation(1.45+w[1]*tt,4,'Y')@Matrix.Rotation(w[2]*tt,4,'Z'),f); o.hide_render=t<0; o.keyframe_insert('hide_render',frame=f)
        for i,k in enumerate(('salmon','tuna','tamago','salmon','maki_','maki_')): o=K.sushi(k); o.location=(.36+.052*(i%3)*1.25,-2.80-.09*(i//3),1.074); o.rotation_euler=(0,0,1.3); o.scale=(1.2,)*3
    if 'dots' in shot:
        m=Q.mat('Dot',(.15,1,.25),.4,emit=4)
        for i,(x,y,z) in enumerate(shot['dots']):
            o=K.prim('sph',V((0,0,0)),(.0055,.0055,.0055),m,bevel=0,seg=12)
            for f in fr: t=T(f); h=chef.world()@chef.solve(t)[1]['Head']; j=V((.006*math.sin(t*7+i*2),0,.006*math.cos(t*6+i))); tgt=h+V((x,.0,z+.02))+j; r0=V((tgt.x*.9,-1.,tgt.z+.0)); o.location=(tgt.x,h.y+.2,tgt.z); o['ray']=1; o.keyframe_insert('location',frame=f)
            o['dot']=1
    if 'burst' in shot:
        at=V(shot['burst']); K.Poof(at+V((0,.7,.1)),.04,fr,size=1.7,seed=0,slow=.55,petals=0); K.Poof(at+V((.3,-.6,-.5)),.12,fr,size=1.3,seed=2,slow=.6,petals=0); rng=random.Random(3); wood=bpy.data.materials['Beam']
        for i in range(34):
            o=K.prim('box',V((0,0,0)),(rng.uniform(.02,.10),rng.uniform(.015,.03),rng.uniform(.15,.75)),wood if i%2 else bpy.data.materials['Hinoki'],bevel=0); p0=V((rng.uniform(-.9,.9),4.5,rng.uniform(.2,2.1))); v=V((rng.gauss(0,1.5),-rng.uniform(1.5,6.5),rng.uniform(.2,2.6))); w=rng.uniform(4,14); ax=V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized()
            for f in fr:
                t=max(0,T(f)-.08); p=p0+v*(1-math.exp(-1.2*t))/1.2+V((0,0,-4.9*t*t)); 
                if p.z<.03: p.z=.03
                o.location=p; o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(w*min(t,.8),*ax); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_axis_angle',frame=f)
    def ground(i,t): q=team[i].solve(t)[1]['Hips']; P=team[i].world(t)@q; return V((P.x,P.y,0))
    for d in shot.get('poofs',[]):
        at=V(d['at']) if 'at' in d else ground(d['on'],d['t'])+V((0,0,.95)) if not d.get('air') else team[d['on']].point('Spine1',team[d['on']].head['Spine1'],d['t']); K.Poof(at,d['t'],fr,size=d['size'],seed=d['seed'],slow=d.get('slow',1),petals=d.get('petals',46))
    for d in shot.get('animals',[]):
        o=A.soldier(d['n']); p=V((*d['at'],0)) if 'at' in d else ground(d['on'],d['t'])
        for f in fr:
            t=T(f); tt=t-d['t']; e=1. if tt>.6 else 1-math.exp(-14*max(tt,0))*math.cos(26*max(tt,0)); e=max(.05,e); z=d['z'](t) if 'z' in d else 0; s=d.get('size',1.); br=1+.012*math.sin(t*5+p.x*3)
            o.rotation_mode='QUATERNION'; pq=d['path'](t) if 'path' in d else (p+V((0,0,z)),None); yq=Quaternion((0,0,1),math.radians(d['yaw'])); o.location=pq[0]; nq=pq[1]@yq if pq[1] else yq
            if o.get('lq') is not None and Quaternion(o['lq']).dot(nq)<0: nq.negate()
            o['lq']=list(nq); o.rotation_quaternion=nq; sq=.42*math.exp(-9*(t-d['land']))*math.cos(24*(t-d['land'])) if 'land' in d and t>=d['land'] else 0; o.scale=(s*e*br*(1+sq*.6),s*e*(1+sq*.6),s*(2*e-1 if e>.6 else e*.4)*br*(1-sq)); o.hide_render=tt<0; o.pass_index=1
            for x in('location','rotation_quaternion','scale','hide_render'): o.keyframe_insert(x,frame=f)
            for x in('turn','nod'):
                if x in d: b=o.data.shape_keys.key_blocks[x]; b.value=curve(d[x],t); b.keyframe_insert('value',frame=f)
    # camera
    c=bpy.data.cameras.new('Cam'); o=K.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.dof.use_dof=True; c.dof.aperture_fstop=cam['fstop']; c.dof.aperture_blades=9; c.clip_start=.02
    ev=lambda v,t:V(curve(v,t)) if isinstance(v[0],(list,tuple)) else V(v)
    for f in fr:
        t=T(f); pos,look=ev(cam['at'],t),ev(cam['look'],t); j=cam.get('hand',.4); wob=V((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.006*j
        if 'shake' in cam: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        P=pos+wob; fo=cam['focus']; fd=fo if isinstance(fo,(int,float)) else ((chef or team[0]).mouth(t)-P).length if fo=='face' else (flights[0][1](t)-P).length if fo=='fly' else (V(fo)-P).length
        o.location=P; q=(look+wob*.4-P).to_track_quat('-Z','Y'); q=q@Quaternion((0,0,1),math.radians(curve(cam['roll'],t))) if 'roll' in cam else q; o.rotation_mode='QUATERNION'
        if f!=fr[0] and lastq.dot(q)<0: q.negate()
        lastq=q.copy(); o.rotation_quaternion=q; c.lens=cam['lens']; c.dof.focus_distance=max(.1,fd)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    # laser dots sit on whatever they hit
    dots=[x for x in bpy.data.objects if x.get('dot')]
    if dots:
        for f in fr:
            sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
            for x in dots:
                p=x.location.copy(); hit=sc.ray_cast(dg,V((p.x,p.y-.012,p.z)),V((0,-1,0)))
                if hit[0] and not hit[4].get('dot'): x['h_%d'%f]=list(hit[1])
            for x in dots:
                x.location=V(x.get('h_%d'%f,(0,-9,-9))); x.keyframe_insert('location',frame=f)
    q=QUALITY[mode]; r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=4 if mode!='final' else 6; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.volume_bounces=1; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False; cy.volume_step_rate=3; cy.volume_max_steps=64
    if mode!='final': cy.use_light_tree=LT; cy.volume_max_steps=40; cy.diffuse_bounces=1; cy.max_bounces=3
    r.use_motion_blur=mode!='board'; r.motion_blur_shutter=.5; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.75); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    return sc
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--t'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--every',type=int,default=1); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]['res']=tuple(map(int,a.res.split('x')))
    if a.spp: QUALITY[a.mode]['spp']=a.spp
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); n=shot['f']; fr=None
        if a.mode=='board' or a.t: fr=[min(n,round(t*FPS)+1) for t in([float(x) for x in a.t.split(',')] if a.t else shot['board'])]
        out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True); sc=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True)
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        for f in fr or (range(n,0,-1) if os.environ.get("REV") else range(1,n+1,a.every)):   # REV=1: a second worker starts from the end
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and not a.t and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
