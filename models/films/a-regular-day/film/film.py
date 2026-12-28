"""film.py MODE [--shot S01,S02] [--frames 0.5,1.2] [--every N]   MODE: board | draft | final"""
import argparse, time, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
import place, ox as OX, sea, props
from people import Person, Actor, CAST, curve, shared_chef
FPS=24
FAST={'S07','S08','S11','S12','S13','S17','S18','S19','S20'}   # shots that need motion blur even in a draft
Q={'board':dict(res=(960,540),spp=12),'tiny':dict(res=(384,216),spp=4),'draft':dict(res=(640,360),spp=7),'final':dict(res=(1920,1080),spp=48)}
class Shot:
    """what a shot function gets to work with"""
    def __init__(s,fr,mode): s.fr=fr; s.mode=mode; s.fps=FPS; s.board=mode in('board','tiny')
    def t(s,f): return (f-1)/FPS
    def times(s): return [(f,(f-1)/FPS) for f in s.fr]
    def actor(s,who,**act):
        p=shared_chef() if who=='chef' else Person(CAST[who])
        if who!='chef' and who in props.WEAR: props.WEAR[who](p)
        a=Actor(p,act,FPS,s.fr); a.who=who; return a
    def move(s,o,fn,scale=False):
        """fn(t) -> 4x4 matrix or location"""
        o.rotation_mode='QUATERNION'; last=None
        for f,t in s.times():
            m=fn(t)
            if isinstance(m,Matrix): l,q,k=m.decompose(); 
            else: l,q,k=Vector(m),None,None
            o.location=l; o.keyframe_insert('location',frame=f)
            if q is not None:
                if last and last.dot(q)<0: q.negate()
                last=q; o.rotation_quaternion=q; o.keyframe_insert('rotation_quaternion',frame=f); o.scale=k; o.keyframe_insert('scale',frame=f)
        return o
    def show(s,o,a=-99,b=1e9):
        """visible from a to b seconds (children too)"""
        L=[o]+list(o.children_recursive)
        for x in L:
            if x.type not in('MESH',): continue
            for f,t in s.times(): x.hide_render=not(a<=t<b); x.keyframe_insert('hide_render',frame=f)
            if x.animation_data:
                pass
    def camera(s,at,look,lens=40,fstop=4,focus=None,hand=.4,shake=None):
        c=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',c)); bpy.context.scene.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.aperture_blades=9; s.cam=o; c.clip_start=.02
        ev=lambda v,t:Vector(v(t)) if callable(v) else Vector(curve(v,t)) if isinstance(v[0],(list,tuple)) else Vector(v)
        for f,t in s.times():
            P,L=ev(at,t),ev(look,t); w=Vector((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.004*hand
            if shake: k=curve(shake,t); w+=Vector((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*k
            o.location=P+w; o.rotation_euler=(L+w*.4-P-w).to_track_quat('-Z','Y').to_euler(); c.lens=curve(lens,t) if isinstance(lens,list) else lens
            F=ev(focus,t) if focus is not None and not isinstance(focus,(int,float)) else None; c.dof.focus_distance=max(.1,(F-P).length if F is not None else focus or (L-P).length)
            for i,p in((o,'location'),(o,'rotation_euler'),(c,'lens'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    def light(s,at,to,size,watts,col=(1,.88,.74)):
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=watts; l.color=col; o=link(bpy.data.objects.new('Fill',l)); o.visible_camera=False; o.visible_glossy=False; o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); return o
    def bone_at(s,a,name,t,off=(0,0,0)):
        """world place of a bone of an actor at time t (uses the keyed pose)"""
        s.scrub(t); pb=a.p.rig.pose.bones[name]; return a.p.rig.matrix_world@(pb.matrix@Vector(off))
    def scrub(s,t): f=t*FPS+1; bpy.context.scene.frame_set(int(math.floor(f)),subframe=f-math.floor(f))
def main():
    from shots import SHOTS
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--every',type=int,default=1); p.add_argument('--threads',type=int,default=0); p.add_argument('--res'); p.add_argument('--spp',type=int); a=p.parse_args(); q=dict(Q[a.mode])
    if a.res: q['res']=tuple(map(int,a.res.split('x')))
    if a.spp: q['spp']=a.spp
    for S in SHOTS:
        if a.shot and S['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(S['s']*FPS); board=a.mode in('board','tiny'); want=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.frames.split(',')] if a.frames else S['board'])] if board or a.frames else list(range(1,N+1,a.every)); fr=sorted({f+d for f in want for d in(-1,0,1)}) if board or a.frames else list(range(0,N+2))
        out=f"{a.out}/{a.mode}/{S['id']}"; os.makedirs(out,exist_ok=True); todo=[f for f in want if board or not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        sc=fresh(); sc.render.fps=FPS; c=Shot(fr,a.mode); look=S['make'](c) or place.DAWN; stage(q['res'],q['spp'],**look); sc.view_settings.exposure=S.get('exposure',.35); r=sc.render
        r.use_motion_blur=a.mode=='final' or a.mode=='draft' and S['id'] in FAST; r.motion_blur_shutter=.5; r.image_settings.compression=15; r.resolution_percentage=100
        if a.mode!='final':
            sc.cycles.max_bounces=3; sc.cycles.diffuse_bounces=1
        if a.threads: r.threads_mode='FIXED'; r.threads=a.threads
        print('built',S['id'],round(time.time()-t0,1),flush=True)
        for f in todo: t=time.time(); sc.frame_set(f); shoot(f'{out}/{f:04d}.png'); print(S['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
