"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders "Well, Well, Well". MODE: board | draft | final"""
import bpy, sys, os, math, time, argparse, random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
if __name__=='__main__': sys.modules['film']=sys.modules['__main__']
from mathutils import Vector, Matrix
import base, bike as BK, rider as RD, folk as FK, sets, lips, cast as K, street as ST, gear as G, wpig as W, wset as S, wfx as X
from motion import curve, smooth
V=Vector; FPS=24; QUALITY={'board':((960,540),16),'draft':((768,432),8),'final':((1920,1080),48)}; pi=math.pi
osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def val(x,t): return x(t) if callable(x) else x
def face(h,fr,vo,who,keys,blinks,chew=None,gain=1.):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); vl={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); vl['aa']=max(vl['aa'],.5*gain*loud*(1-cl))
        if chew and mx<.15: c=curve(chew,t); vl['aa']=max(vl['aa'],c*(.10+.13*math.sin(t*15))); vl['mm']=max(vl['mm'],c*(.3-.3*math.sin(t*15)))
        vl['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): vl[k]=vl.get(k,0)+(c(t) if callable(c) else curve(c,t))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=vl.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def put(o,f,M,s=1.):
    l,q,_=M.decompose(); o.rotation_mode='QUATERNION'; o.location=l; o.rotation_quaternion=q; o.scale=(max(s,1e-4),)*3; o.hide_render=s<.01
    for p in('location','rotation_quaternion','scale','hide_render'): o.keyframe_insert(p,frame=f)
    if o.type=='EMPTY':
        for c in o.children: c.hide_render=s<.01; c.keyframe_insert('hide_render',frame=f)
def at(x,y,yaw,z=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')
def lie(z,y,p):
    """frame: axis z, front roughly y"""
    z=V(z).normalized(); y=V(y); y=(y-z*y.dot(z)).normalized(); x=y.cross(z); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=p; return M
def hold(p,axis,side,out,grip=66,pole=None,flip=1):
    """a hand round a stick: p on the stick, axis along it, out = where the fingers point across it"""
    a=V(axis).normalized(); d=V(out); d=(d-a*d.dot(a)).normalized(); n=a.cross(d)*(1 if side=='Right' else -1)*flip; return dict(at=V(p)-d*.080-n*.032,dir=d,palm=n,grip=grip,pole=V(pole or ((.6 if side=='Left' else -.6),.1,-.8)))
def jig(t,T,k=1.,f=5.2,d=3.2,fast=0):
    """damped wobble after each blow in T: [(time, strength)]"""
    o=0
    for a,s in T:
        if t>=a: o+=s*math.exp(-(t-a)*d)*math.sin(6.2832*f*(t-a)+pi/2*fast)
    return o*k
class Cast:
    def __init__(s,shot,fr,mode): s.shot,s.fr,s.mode,s.vo=shot,fr,mode,shot.get('vo',[]); s.r={}; s.h={}
    # ------------------------------------------------------------ poses of the pig: (body, extra legs)
    def rest(s,h): q=h.rig.data.bones['Hips'].head_local; b=h.rig.data.bones['LeftToeBase'].head_local; return q.y,q.z-h.ground,b.y
    def stand4(s,M,t,lean=0,squat=0.,**k):
        hy,hz,by=s.HR; z=hz-.014-squat; w=.010*osc(t,.5); d=dict(M=M,hips=(w,hy,z),spine=lean,feet={S_:((sx*.16,by-.02+.04*sx,0),0,12) for S_,sx in(('Left',1),('Right',-1))},knee=.14+squat); l=dict(M=M,hips=(w,hy+.05,z-.01),feet={S_:((sx*.25,by+.36-.05*sx,0),0,16) for S_,sx in(('Left',1),('Right',-1))},knee=.22+squat); d.update(k); return d,l
    def run4(s,M,ph,arms=1,lean=14):
        hy,hz,by=s.HR; z=hz-.06+.05*abs(math.sin(2*ph)); d=dict(M=M,hips=(0,hy,z),spine=lean,pelvis=(lean*.5,0,0),knee=.2); l=dict(M=M,hips=(0,hy+.06,z-.01),pelvis=(lean*.5,0,0),knee=.35)
        def feet(o,x,oy): r={}; [r.__setitem__(S_,((sx*x,by+oy-.42*math.cos(ph+o+(pi if sx>0 else 0)),.30*max(0,math.sin(ph+o+(pi if sx>0 else 0)))),18+30*math.cos(ph+o+(pi if sx>0 else 0)+1.),6)) for S_,sx in(('Left',1),('Right',-1))]; return r
        d['feet']=feet(0,.13,0); l['feet']=feet(1.6,.26,.22)
        if arms: d['hands']={S_:dict(at=M@V((sx*(.42+.10*math.sin(ph*1.3+sx)),-.10+.18*math.cos(ph+sx),1.86+.10*math.sin(ph*2+sx))),dir=M.to_3x3()@V((sx*.3,0,1)),palm=M.to_3x3()@V((0,-1,.2)),grip=8,pole=M.to_3x3()@V((sx,.3,0))) for S_,sx in(('Left',1),('Right',-1))}
        return d,l
    def flip(s,c,th): hy,hz,_=s.HR; return Matrix.Translation(c)@Matrix.Rotation(math.radians(th),4,'X')@Matrix.Translation((0,-hy,-hz))
    def stuck(s,t,kick=1.,dz=0.,th=134,spine=48,at_=(0,.13,.92),f=1.5,torch=False,droop=0.,arms=None):
        """head first in the well, four legs in the air"""
        hy,hz,_=s.HR; M=s.flip(V(at_)+V((0,0,val(dz,t))),th); k=val(kick,t); R=M.to_3x3(); dr=val(droop,t); d=dict(M=M,hips=(0,hy,hz),spine=spine,knee=.45,pole=(0,-1,.1)); l=dict(M=M,hips=(0,hy-.05,hz),knee=.8,pole=(0,-1,.2))
        d['feet']={S_:((sx*(.24+.05*k*osc(t,f*.7,sx)),hy-.42+.16*k*osc(t,f,sx*1.57),hz-.60+.15*k*osc(t,f*1.1,sx*1.5+1)+.5*dr),40+25*k*osc(t,f*1.3,sx),10) for S_,sx in(('Left',1),('Right',-1))}
        l['feet']={S_:((sx*(.56+.08*k*osc(t,f*.8,sx+2)),hy-.32+.18*k*osc(t,f*1.15,sx*1.57+2),hz-.52+.16*k*osc(t,f*.9,sx*1.5+3)+.5*dr),30+30*k*osc(t,f*1.2,sx+1),25) for S_,sx in(('Left',1),('Right',-1))}
        # both arms past his ears, down the shaft
        c=V(at_)+V((0,0,val(dz,t))); d['hands']=arms(t) if arms else {S_:dict(at=V((sx*.24,.10,c.z-1.12)),dir=V((0,.1,-1)),palm=V((-sx,.4,0)),grip=20,pole=V((sx,.2,.3))) for S_,sx in(('Left',1),('Right',-1))}; return d,l
    def dive(s,t,t0,tin,y0,yj=1.35,v=None,x0=0.,sink=.03,kick=1.):
        """runs from y0 towards -Y, leaves the ground at t0 at yj, is stuck at tin"""
        hy,hz,_=s.HR
        if t<t0: y=yj+(y0-yj)*(1-t/t0); x=x0*(1-t/t0); M=Matrix.Translation((x,y-hy*0,0)); return s.run4(M,(y0-y)/.42*pi/2)
        if t>=tin: a=t-tin; return s.stuck(t,kick=min(1.,.25+a*2)*kick*1.2,dz=-sink*math.exp(-a*6)*math.cos(a*38)*2.,f=2.1)
        u=(t-t0)/(tin-t0); c0=V((0,yj+hy,hz)); c1=V((0,.13,.92)); c=c0.lerp(c1,u); c.z=c0.z+(c1.z-c0.z)*u+4*.75*u*(1-u); th=134*smooth(u*1.02); M=s.flip(c,14*(1-u)+th); d,l=s.stuck(t,0.); a,b=s.run4(M,t*20); w=smooth((u-.35)/.65); R=M.to_3x3()
        for q,p in((d,a),(l,b)):
            q['M']=M; q['feet']={k_:(tuple(V(p['feet'][k_][0]).lerp(V(q['feet'][k_][0]),w)),p['feet'][k_][1]*(1-w)+q['feet'][k_][1]*w,8) for k_ in('Left','Right')}
        d['spine']=14+34*w; d['hands']={S_:dict(at=M@V((sx*.17,-.32,hz+1.05)),dir=R@V((-sx*.15,-.1,1)),palm=R@V((-sx*.6,-.8,0)),grip=4,pole=R@V((sx,0,-.2))) for S_,sx in(('Left',1),('Right',-1))}; return d,l
    def tubp(s,t,k):
        M=at(S.TUB,0,0); d=dict(M=M,hips=(0,.36,.33),pelvis=(-22,0,0),spine=val(k.get('lean',4),t),knee=.10,pole=(0,-.2,1),feet={S_:((sx*.13,-1.02,.86+.02*sx),-72+8*osc(t,.8,sx),10+6*osc(t,.6,sx)) for S_,sx in(('Left',1),('Right',-1))}); l=dict(M=M,hips=(0,.20,.33),pelvis=(-20,0,0),knee=.3,pole=(0,-.2,1),feet={S_:((sx*.34,-.98,.84-.02*sx),-66+9*osc(t,.7,sx+2),24+6*osc(t,.9,sx)) for S_,sx in(('Left',1),('Right',-1))}); return d,l
    def biked(s,Mf,ang,t,**k):
        M=Mf(t); y,z=BK.SAD[0]; a0=ang(t); d=RD.seat_pose(M,0,a0,None,lean=val(k.get('lean',20),t),bounce=.012*osc(t,3.1)); f={}
        for S_ in('Left','Right'): sd=1 if S_=='Left' else -1; a=a0+(pi if sd>0 else 0); f[S_]=(BK.pedal(1,sd,a0)+V((-sd*.015,-.01,.012)),46+10*math.sin(a+.6),3)
        l=dict(M=M,hips=(0,y+.10,z+.045+.012*osc(t,3.1)),pelvis=(0,0,2.2*math.sin(a0)),feet=f,knee=.34,pole=(0,-1,.5)); return d,l
    def pig(s,sp):
        fr=s.fr; h=s.h['p']=W.pig(s.mode!='final',sp.get('wet',0)); l=W.legs(sp.get('wet',0)); s.HR=s.rest(h); memo={}
        def both(t):
            q=round(t*2400)
            if q not in memo:
                d,e=sp['pose'](s,t); d=dict(d); d.setdefault('head',val(sp.get('head',(0,0,0)),t))
                if sp.get('hands'): o=sp['hands'](s,t); d['hands']={**d.get('hands',{}),**o} if o is not None else d.get('hands')
                if sp.get('look') and 'look' not in d: p,w=sp['look']; d['look']=(val(p,t),val(w,t))
                memo[q]=(d,e)
            return memo[q]
        r=RD.Rider(h,lambda t:both(t)[0]); s.r['p']=r; r.bake(fr); q=RD.Rider(l,lambda t:both(t)[1]); q.bake(fr); face(h,fr,s.vo,'p',sp.get('face',{}),sp.get('blinks',[1.3,3.1]),None,1.45); s.dentl=l
        if sp.get('torch'):
            o=W.torch()
            for f in fr: t=(f-1)/FPS; g=r.grip('Right',t); put(o,f,sp['torch'](t,g))
        return r
    def butt(s,t):
        """middle of his behind and the way it points"""
        r=s.r['p']; G_,P=r.solve(t); n=(r.world()@Matrix.Identity(4)).to_3x3()@G_['Hips']@V((0,1,0)); return r.point('Hips',s.h['p'].butt,t),n.normalized()
    def apex(s,t):
        """where the skin of his behind really is, stretched or not"""
        if not hasattr(s,'_ap'):
            h=s.h['p']; b=h.parts['body']; v=W.rest(b); i=int(np.argmin(np.linalg.norm(v-np.array(h.butt),axis=1))); s._ap={}; sc=bpy.context.scene
            for f in s.fr: sc.frame_set(f); e=b.evaluated_get(bpy.context.evaluated_depsgraph_get()); s._ap[f]=e.matrix_world@e.data.vertices[i].co
        F_=sorted(s._ap); x=t*FPS+1; i=min(F_,key=lambda f:abs(f-x)); return s._ap[i]
    # ------------------------------------------------------------ the clown
    def clown(s,sp):
        fr=s.fr; h=s.h['c']=G.clown(); Mf=sp['M'] if callable(sp['M']) else (lambda t,M=sp['M']:M); wv=sp.get('eat',lambda t:0.); b0=h.rig.data.bones['LeftToeBase'].head_local; H0=h.rig.data.bones['Hips'].head_local; mz=float(h.K['corner'][2])-h.ground; my=float(h.K['nose'][1])+.02; bagon=sp.get('bag',True)
        if 'wet' in sp:
            for n in('body','outfit'):
                for m in h.parts[n].data.materials: W.wetten(m,.6)
        def body(t):
            if sp.get('seat')is not None:
                d=sp['seat'](s,t,Mf(t))
            else:
                sq=val(sp.get('squat',0.),t); d=dict(M=Mf(t),hips=(.012*osc(t,.23),H0.y+val(sp.get('back',0.),t),H0.z-h.ground-.014-sq),spine=val(sp.get('lean',0),t),twist=val(sp.get('twist',0),t),pelvis=(val(sp.get('bend',0),t),0,0),feet={S_:((sx*sp.get('spread',.15),b0.y+.05*sx,0),0,10) for S_,sx in(('Left',1),('Right',-1))},knee=.12)
            d['head']=val(sp.get('head',(0,0,0)),t)
            if sp.get('look'): p,w=sp['look']; d['look']=(val(p,t),val(w,t))
            return d
        free=RD.Rider(h,body); free.ground=h.ground; ch=lambda t:free.point('Spine2',h.rig.data.bones['Spine2'].head_local+V((0,0,0)),t); s.free=free
        mouth0=V((0,my,float(h.K['corner'][2]))); up_=sp.get('bagat',(.13,-.31,-.10)); yaw=lambda t:Mf(t).to_3x3()
        def bagp(t): return ch(t)+yaw(t)@V(up_)
        def hands(t):
            o={}; R=yaw(t); b=bagp(t); mo=free.point('Head',mouth0,t); w=val(wv,t)
            if bagon:
                near=b+R@V((-.05,.02,.21)); up=R@V((.55,.35,.75)); tg=near.lerp(mo-up.normalized()*.165,w)
                o={'Left':dict(at=b+R@V((.085,.02,-.03)),dir=R@V((-.75,-.45,.1)),palm=R@V((-.45,-.75,.0)),grip=30,pole=R@V((.6,.3,-.8))),'Right':dict(at=tg,dir=(R@V((.35,-.15,-.9))).lerp(up,w),palm=(R@V((.2,.95,-.1))).lerp(R@V((.3,.9,-.5)),w),grip=38,pole=R@V((-.75,.2,-.6)))}
            if sp.get('hands'):
                q=sp['hands'](s,t,o) or {}; o={**o,**q}
            return o
        def pose(t): d=body(t); d['hands']=hands(t); return d
        r=RD.Rider(h,pose); s.r['c']=r; r.bake(fr); face(h,fr,s.vo,'c',sp.get('face',{}),sp.get('blinks',[1.1,3.4]),sp.get('chew'),1.35)
        if bagon:
            b=base.link(bpy.data.objects.new('bag',W.bag_mesh())); c=base.link(bpy.data.objects.new('chip',W.chip(1,.085)))
            for f in fr:
                t=(f-1)/FPS; put(b,f,Matrix.Translation(bagp(t))@yaw(t).to_quaternion().to_matrix().to_4x4()@Matrix.Rotation(math.radians(-12),4,'X'),val(sp.get('bagscale',1.),t)); w0,w1=val(wv,t),val(wv,t+.02); on=(.12<w0<.985 and w1>=w0) if not sp.get('chipon') else sp['chipon'](t); g=r.grip('Right',t); put(c,f,Matrix.Translation(g.translation+(-g.to_3x3().col[1])*.060)@g.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'X'),1. if on else 0.)
        return r
def eatc(T,d=.42,h=.25):
    """bites at times T"""
    def w(t):
        o=0
        for a in T: o=max(o,smooth((t-a)/d)*(1-smooth((t-a-d-h)/d)))
        return o
    return w
def build(shot,mode,frames):
    sc=base.fresh(); res,spp=QUALITY[mode]; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); C=Cast(shot,fr,mode); C.FPS=FPS
    if shot.get('inside'):
        base.stage(res,spp); bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.10,.14,.22,1); bg.inputs[1].default_value=.10; S.shaft(-2.6,2.2)
        for x,y,z,tx,ty,tz,size,e,col in shot.get('lights',[(.10,1.25,-.45,0,0,.22,.30,17,(1.,.80,.52)),(-.55,.6,.95,0,0,.2,.25,4,(.45,.65,1.)),(.35,-.40,1.05,.1,0,0,.15,4,(.7,.85,1.))]): l=bpy.data.lights.new('In','AREA'); l.shape='DISK'; l.size=size; l.energy=e; l.color=col; o=base.link(bpy.data.objects.new('In',l)); o.visible_camera=False; o.location=(x,y,z); o.rotation_euler=(V((tx,ty,tz))-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
    else:
        sets.sky(res,spp); loc=shot.get('at',0.); S.meadow(loc,front=shot.get('front',True),dense=shot.get('dense',1.),fence=shot.get('fence',9.5),clear=shot.get('clear',())); m,br=S.pipe(); C.pm=(m,br)
        if abs(loc-S.TUB)<18: C.rose=S.tub()
        if abs(loc-S.GAU)<14:
            C.sp,C.needle=S.standpipe(m,br)
        if abs(loc)<14 : S.well(deep=not shot.get('up'))
        if shot.get('up'): bpy.data.objects.remove(bpy.data.objects['meadow']); S.stones(S.RI,S.RI+.2,-2.6,-.05,bpy.data.materials['WellStone'],3)
    if 'pig' in shot: C.pig(shot['pig'])
    if 'bike' in shot:
        b=shot['bike']; bk=BK.Tandem(); Mf=b['M'] if callable(b['M']) else (lambda t,M=b['M']:M)
        for f in fr: t=(f-1)/FPS; bk.key(f,Mf(t),val(b.get('dist',0.),t),val(b.get('ang',2.3),t),b.get('stand',False))
    if 'clown' in shot: C.clown(shot['clown'])
    if 'build' in shot: shot['build'](C,fr)
    for x,y,z,tx,ty,tz,size,e,col in shot.get('fill',[]): l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=size; l.energy=e; l.color=col; o=base.link(bpy.data.objects.new('Fill',l)); o.visible_camera=False; o.location=(x,y,z); o.rotation_euler=(V((tx,ty,tz))-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('Cam'); c.clip_start=.03; c.clip_end=700; o=base.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',5.6); c.lens=k['lens']; moving='shake' in k or 'roll' in k or callable(k['at']) or callable(k['look']) or any(isinstance(k[q][0],(list,tuple)) for q in('at','look'))
    def ev(v,t):
        if callable(v): return V(v(t))
        if isinstance(v[0],(list,tuple)): return V(curve([[a,list(b)] for a,b in v],t))
        return V(v)
    for f in fr:
        t=(f-1)/FPS; P,look=ev(k['at'],t),ev(k['look'],t); wob=V((0,0,0))
        if 'shake' in k: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(k['shake'],t)
        P=P+wob; fd=k.get('focus',(look-P).length); u=k.get('up'); d=(look+wob*.4-P)
        Q=d.to_track_quat('-Z','Y') if u is None else lie(-d,u,V()).to_quaternion()
        if 'roll' in k: Q=Q@Matrix.Rotation(math.radians(curve(k['roll'],t)),3,'Z').to_quaternion()
        o.rotation_mode='QUATERNION'; o.location=P; o.rotation_quaternion=Q; c.dof.focus_distance=val(fd,t)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if not moving:
        for i in(o,c): i.animation_data_clear()
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF' and mode!='final': m.render_levels=min(m.render_levels,1)
    r=sc.render; cy=sc.cycles; r.fps=FPS
    if mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=16
    r.use_motion_blur=mode!='board'; r.motion_blur_shutter=.4; r.image_settings.compression=15; sc.view_settings.exposure=shot.get('exposure',(.25 if not shot.get('inside') else .4)); C.locked=not moving; C.N=N; C.sc=sc; return C
def movers():
    L=[]
    for o in bpy.data.objects:
        if o.type not in('MESH','CURVE'): continue
        p=o; m=False
        while p and not m: m=bool(p.animation_data and p.animation_data.action); p=p.parent
        if m or any(k.type in('ARMATURE','NODES') for k in o.modifiers) or bool(o.type=='MESH' and o.data.shape_keys and o.data.shape_keys.animation_data): L.append(o)
    return L
def region(R,res,margin=22):
    """the part of the picture where anything moves (x0,y0,x1,y1 from the bottom left); None when it is most of it"""
    sc=R.sc; W_,H=res; L=[o for o in movers()]; b=[1e9,1e9,-1e9,-1e9]; first={}
    for f in sorted({1,R.N,*[1+round((R.N-1)*k/9) for k in range(10)]}):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera; PM=np.array(cam.calc_matrix_camera(dg,x=W_,y=H)@cam.matrix_world.inverted())
        for o in L:
            e=o.evaluated_get(dg); me=e.data
            n=len(me.vertices) if hasattr(me,'vertices') else 0
            if not n: continue
            v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(e.matrix_world); v=v@M[:3,:3].T+M[:3,3]; q=np.c_[v,np.ones(n)]@PM.T; w=np.maximum(q[:,3],1e-3); p=np.c_[(q[:,0]/w+1)*W_/2,(q[:,1]/w+1)*H/2]; ok=q[:,3]>.03; p=np.clip(p,-3*W_,4*W_)
            if o.name not in first or len(first[o.name][0])!=n:
                new=o.name in first; first[o.name]=(p,ok)
                if not new: continue
                m=ok
            else: p0,ok0=first[o.name]; m=(np.abs(p-p0).max(1)>.35)&ok&ok0; p=np.r_[p[m],p0[m]]; m=np.ones(len(p),bool)
            p=p[m]
            if not len(p): continue
            lo,hi=p.min(0),p.max(0)
            if hi[0]<0 or lo[0]>W_ or hi[1]<0 or lo[1]>H: continue
            b=[min(b[0],lo[0]),min(b[1],lo[1]),max(b[2],hi[0]),max(b[3],hi[1])]
    x0,y0,x1,y1=(max(0,int(b[0]-margin)),max(0,int(b[1]-margin)),min(W_,int(b[2]+margin)),min(H,int(b[3]+margin))) if b[0]<1e8 else (0,0,0,0)
    return None if x1<=x0 or y1<=y0 or (x1-x0)*(y1-y0)>.88*W_*H else (x0,y0,x1,y1)
def main():
    from PIL import Image
    from shots import SHOTS
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]=(tuple(map(int,a.res.split('x'))),QUALITY[a.mode][1])
    if a.spp: QUALITY[a.mode]=(QUALITY[a.mode][0],a.spp)
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(shot['s']*FPS); fr=None; out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in([float(x) for x in a.at.split(',')] if a.at else shot['board'])]
        todo=fr or [f for f in range(1,N+1) if not os.path.exists(f'{out}/{f:04d}.png')]
        if not todo: continue
        R=build(shot,a.mode,fr); sc=R.sc; r=sc.render; print('built',shot['id'],round(time.time()-t0,1),flush=True); spp=sc.cycles.samples
        if a.threads: r.threads_mode='FIXED'; r.threads=a.threads
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None
        if not fr and R.locked and not shot.get('full'):
            reg=region(R,(r.resolution_x,r.resolution_y)); print(shot['id'],'moving part',reg,round(time.time()-t0,1),flush=True)
            if reg:
                pp=f'{out}/plate.png'
                if not os.path.exists(pp): sc.frame_set(1); sc.cycles.samples=spp*3; render(pp); sc.cycles.samples=spp
                plate=np.asarray(Image.open(pp).convert('RGB'),np.float32); W_,H=r.resolution_x,r.resolution_y; x0,y0,x1,y1=reg; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W_,x1/W_,y0/H,y1/H
                m=np.zeros((H,W_),np.float32); Yv,Xv=np.mgrid[0:H,0:W_]; up=H-1-Yv; e=lambda dist,open_:np.ones_like(m) if open_ else np.clip((dist-1.5)/10.,0,1)
                m=np.minimum.reduce([e(Xv-x0,x0==0),e(x1-1-Xv,x1==W_),e(up-y0,y0==0),e(y1-1-up,y1==H)])[...,None]
        for f in todo:
            t=time.time(); pth=f'{out}/{f:04d}.png'; sc.frame_set(f)
            if reg:
                tmp=f'{out}/tmp.png'; render(tmp); im=np.asarray(Image.open(tmp).convert('RGB'),np.float32); Image.fromarray((plate*(1-m)+im*m+.5).clip(0,255).astype(np.uint8)).save(pth+'.part.png',compress_level=1); os.replace(pth+'.part.png',pth)
            else: render(pth+'.part.png'); os.replace(pth+'.part.png',pth)
            print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
