"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders SHORT STACK (the pancake man). MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=7),'final':dict(res=(1920,1080),spp=64)}
import shots as SH, lips
from shots import SHOTS, ev, Z0
from motion import curve, smooth
S_=smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,k=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(k if s==1. else (s,)*3)
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f): 
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
class Cam: pass
def face(h,a,fr,vo,who,T):
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],(1.1 if who=='p' else .5)*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+ev(c,t)
        
        for c0,c1 in a.get('chew',[]):
            if c0<=t<=c1: u=max(0,math.sin((t-c0)*2*math.pi*2.3)); val['aa']=max(val.get('aa',0),.42*u); val['mm']=max(val.get('mm',0),.8*(1-u)); val['oo']=max(val.get('oo',0),.3*math.sin((t-c0)*7)**2)
        val['blink']=max(bl,val.get('blink',0)); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def fly(x0,x1,u,arc=.15): u=min(1,max(0,u)); return x0.lerp(x1,u)+V((0,0,arc*4*u*(1-u)))
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import diner as D, pancakeman as PM, cust as C, uniform as U, base, gear as G, actor as X, people as Q
    base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=list(shot.get('vo',[])); sid=shot['id']; R=Cam(); link=Q.link; view=shot['view']; A={}; FS=1.9
    M_=D.build(view,shot.get('menu'),shot.get('cond',True))
    if shot.get('stools') and view=='K': D.stools(M_)
    def actor(w,d,h):
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','path','post','locb','scb','plant') if x in d}; a=X.Actor(h,d['clip'],at=d.get('at',(0,0)),yaw=d.get('yaw',0),**kw); a.d=d; v=a.c.sample(a.ct(d.get('t_face',0)))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; return a
    # ---- the pancake man
    hd=shot.get('hero'); st=None; gone=dict(shot.get('gone',{})); hidden_parts=[]
    if hd:
        cp=shot['cam']['at']; cp=cp[0][1] if isinstance(cp[0],(list,tuple)) else cp; hd.setdefault('look',lambda t:(V(cp)+V((.25*math.sin(t*1.9),0,.10*math.sin(t*2.7))),.9)); hd.setdefault('blinks',auto_blinks(sid,'p',shot['s'])); h=PM.make(); st=PM.Stack(h,dict(gone={k:g[0] for k,g in gone.items()},implode=shot.get('implode'))); a=actor('p',dict(hd,post=st.post,scb=st.scb,locb=('Spine','LeftShoulder','RightShoulder','Head')),h); a.st=st; R.st=st
    # ---- the hungry: their forks do as they are told
    who=shot.get('who',{})
    for w,d in who.items():
        d.setdefault('blinks',auto_blinks(sid,w,shot['s'])); hh=(C.MAKE.get(w) or U.MAKE[w])(); 
        if 'stab' in d or d.get('fork'):
            old=d.get('hands')
            def hands(t,a,d=d,old=old):
                W=a.world(t); f=W.to_3x3()@V((0,-1,0)); r=W.to_3x3()@V((-1,0,0)); q=getattr(a.p,'TALL',1.); o=dict(old(t,a)) if old else {}; c=W@(V((0,0,a.ground))); base_=c+f*.40+r*.20+V((0,0,1.48*q+.012*math.sin(t*2.3+a.at.x*3))); dr=(f*.35+V((0,0,1))).normalized()
                if d.get('fork')=='out': base_=c+f*.80+r*.10+V((0,0,1.36*q+.03*math.sin(t*5+a.at.x*7))); dr=(f*.7+V((0,0,.8))).normalized()
                keys=[(-9,base_,dr)]
                for ts,k,deg in SH.front(d.get('stab',[])):
                    if 'p' in A: p=st.rim(A['p'],k,deg,ts-.02); ctr=st.frame(A['p'],k,ts-.02).translation
                    n=(p-ctr); n.z=0; n.normalize(); sh=c+r*.18+V((0,0,1.38*q)); dd=(p-sh).normalized(); tip=p-n*.075; hold=d.get('hold_out')
                    m=a.mouth(ts); hm=c+f*.34+r*.24+V((0,0,1.36*q)); dm=(m-hm).normalized(); fm=m+f*.035
                    keys+=[(ts-.42,tip-dd*.30,dd),(ts-.10,tip-dd*.24,dd),(ts,tip,dd),(ts+.12,tip,dd)]+([(ts+.45,tip-dd*.52+V((0,0,.24)),(dd+V((0,0,1.0))).normalized())] if hold else [(ts+.50,fm+f*.05,dm),(ts+.62,fm,dm),(ts+.80,fm+f*.02,dm),(ts+1.15,base_,dr)])
                keys.sort(key=lambda x:x[0]); i=max(j for j in range(len(keys)) if keys[j][0]<=t); 
                if i+1<len(keys) and t>keys[i+1][0]-(.5 if keys[i+1][0]-keys[i][0]>.6 else 9): s0=max(keys[i][0],keys[i+1][0]-.5) if keys[i+1][0]-keys[i][0]>.6 else keys[i][0]; u=(t-s0)/(keys[i+1][0]-s0); u=u*u if abs(keys[i+1][0]-s0-.10)<.01 else S_(u); tip=keys[i][1].lerp(keys[i+1][1],u); dd=keys[i][2].lerp(keys[i+1][2],u).normalized()
                else: tip,dd=(base_,dr) if keys[i][1] is base_ or i==0 else keys[i][1:]
                o['Right']=X.blade_hand(tip-dd*.141*FS,dd,V((0,0,-1)) if abs(dd.z)<.7 else -f,grip=72,pole=(r*.35+V((0,0,-1.))-f*.25).normalized()); return o
            d['hands']=hands
        a=actor(w,d,hh); a.bake(fr); face(hh,d,fr,vo,w,T)
        if 'stab' in d or d.get('fork'): d.setdefault('hold',{})['Right']='fork'
    if hd: A['p'].bake(fr); face(A['p'].p,hd,fr,vo,'p',T)
    R.A=A; held={}
    for w,a in A.items():
        for hnd,what in a.d.get('hold',{}).items():
            o={'fork':D.fork,'knife':D.knife,'mug':PM.mug,'mustard':lambda:PM.squeeze((.90,.52,.02),'m'),'ketchup':lambda:PM.squeeze((.55,.015,.01),'k'),'mackerel':PM.mackerel,'plunger':PM.plunger,'bit':lambda:PM.chunk(PM.mats(),.09,5)}[what](); M0=a.d.get('turn',{}).get(hnd,Matrix()); sc_=Matrix.Scale(FS if what in('fork','knife') else a.d.get('hs',1.),4); held[w,hnd]=(a,hnd,M0@sc_)
            aim=a.d.get('aim',{}).get(hnd)
            for f in fr:
                g=a.grip(hnd,T(f)); 
                if aim: p=g.translation; g=Matrix.Translation(p)@(aim(T(f),R)-p).to_track_quat('Z','Y').to_matrix().to_4x4()
                key(o,g@M0@sc_,f)
            if 'drop' in a.d and hnd in a.d['drop']: [hide(o,T(f)<a.d['drop'][hnd],f) for f in fr]
    # ---- tools that move by themselves
    tool={}
    for nm,(mk,fn) in shot.get('tools',{}).items():
        o=getattr(PM,mk)(); tool[nm]=fn
        for f in fr: key(o,fn(T(f)),f)
    src=lambda s,t:(held[s,'Right'][0].grip('Right',t)@held[s,'Right'][2]) if (s,'Right') in held else tool[s](t)
    # ---- pancakes, bites and what comes off
    ms=[]
    if hd:
        h=A['p'].p; M=PM.mats(); ms=list(M)+[h.parts['body'].data.materials[0],h.parts['body'].data.materials[1]]; B=[dict(b,a=b['a']*.62,dp=b['dp']*1.35,r=b['r']*1.12) for b in shot.get('bites',[])]
        for w,d in who.items():
            for i,(ts,k,deg) in enumerate(SH.front(d.get('stab',[]))):
                if k in gone and abs(gone[k][0]-ts)<.3: continue
                B.append(dict(k=k,a=deg,dp=.155,r=.098,t=ts+.10)); B.append(dict(k=k,a=deg+11,dp=.10,r=.06,t=ts+.10)); c=PM.chunk(M,h.T,seed=i+ord(w)%7); off=Matrix.Translation((0,0,.105))@Matrix.Rotation(1.3,4,'X')
                for f in fr: t=T(f); on=ts+.10<=t<(ts+.66 if not d.get('hold_out') else 99); hide(c,on,f); key(c,src(w,max(t,ts))@off@Matrix.Translation((0,0,-h.T*.4)),f)
        r=random.Random(3); cm=bpy.data.meshes.new_from_object(Q.prim('sph',V((0,0,-9)),(.022,.018,.014),M[1],bevel=0,seg=8,name='cr'))
        for b in [b for b in B if b.get('t',-1)>0 and b['r']>.06]:
            p0=st.rim(A['p'],b['k'],b['a'],b['t']); n0=(p0-st.frame(A['p'],b['k'],b['t']).translation).normalized()
            for i in range(9):
                o=link(bpy.data.objects.new('crumb',cm)); v0=n0*r.uniform(.4,1.6)+V((r.gauss(0,.6),r.gauss(0,.6),r.uniform(.3,2.))); s_=r.uniform(.5,1.4)
                for f in fr: u=T(f)-b['t']; hide(o,0<=u<1.2,f); p=p0+v0*max(0,u)+V((0,0,-4.9*max(0,u)**2)); p.z=max(p.z,.01); key(o,Matrix.Translation(p)@Matrix.Rotation(max(0,u)*9,4,'X')@Matrix.Scale(s_,4),f)
        for k in range(PM.ND):
            if k in gone and gone[k][0]<0: continue
            bk=[b for b in B if b['k']==k]; tm=sorted({b.get('t',-1) for b in bk if b.get('t',-1)>0}); times=[-1]+tm
            for i,t0 in enumerate(times):
                o=PM.disc(k,h.T,h.zb+k*h.T,[(st.local(k,b['a']),b['dp'],b['r']) for b in bk if b.get('t',-1)<=t0],M); t1=times[i+1] if i+1<len(times) else 99
                for f in fr:
                    t=T(f); W=st.frame(A['p'],k,t); g=gone.get(k)
                    if g and t>=g[0]:
                        s0=src(g[1],g[0]); W=src(g[1],t)@s0.inverted()@st.frame(A['p'],k,g[0]-.001)
                        if len(g)>2: x=t-g[2]; W=(Matrix.Translation(V(g[3])*max(0,x)+V((0,0,-4.9*max(0,x)**2)))@src(g[1],min(t,g[2]))@s0.inverted()@st.frame(A['p'],k,g[0]-.001)) if x>0 else W
                    key(o,W,f); 
                    if len(times)>1 or t0>0: hide(o,t0<=t<t1,f)
        # ---- what he wears
        off_=shot.get('hair_off'); e=PM.butter(); tie=PM.tie(); a=A['p']; mz=V(h.sk_mouth)
        for f in fr:
            t=T(f); W=st.frame(a,PM.ND,t); key(e,W,f)
            if shot.get('implode') is not None and t>shot['implode']+.05:   # the butter and the tie drop
                u=t-shot['implode']-.05; q0=st.frame(a,PM.ND,shot['implode']-.01).translation; g0=a.world(t)@V((0,.02,h.zb+.063)); z=max(g0.z,q0.z-4.9*u*u); bo=.05*abs(math.sin((u-.4)*9))*math.exp(-(u-.4)*5) if u>.42 else 0; key(e,Matrix.Translation((g0.x+(q0.x-g0.x)*max(0,1-u*2.5),g0.y+(q0.y-g0.y)*max(0,1-u*2.5),z+bo))@Matrix.Rotation(.12,4,'Y')@Matrix.Scale(.62,4),f)
            sw=math.sin(t*5.1)*.05+math.sin(t*13)*shot.get('swing',.03); tw=min(t,shot['implode']) if shot.get('implode') is not None else t; m=a.mouth(tw) if shot.get('implode') is None or t<shot['implode'] else A['p'].world(t)@V((0,-.10,h.zb+.02)); Wr=a.world(t).to_quaternion().to_matrix().to_4x4(); key(tie,Matrix.Translation(m)@Wr@Matrix.Translation((0,.030,-.135) if shot.get('implode') is None or t<shot['implode'] else (0,-.02,0))@Matrix.Rotation(sw-.05,4,'X')@Matrix.Rotation(sw*.8,4,'Y'),f)
        if shot.get('nobutter'): [setattr(x,'hide_render',True) for x in [e]+list(e.children_recursive) if x.name.startswith('butter')]
        for i,w in enumerate(shot.get('wear',[])):
            o=PM.WEAR[w['w']](*([i] if w['w']=='mackerel' else [])); k=PM.ND if w['on']=='top' else w['on']; L=w.get('m',Matrix()); t0=w.get('t',-9)
            for f in fr:
                t=T(f); W=st.frame(a,k,t)@(Matrix.Identity(4) if k==PM.ND or k>=PM.ND-3 else Matrix.Rotation(-k*2.1,4,'Z'))@L
                if t<t0:
                    u=1-(t0-t)/.20; hide(o,u>0 and 'src' in w,f); 
                    if u>0 and 'src' in w: W=Matrix.Translation(V(w['src'])*(1-u))@W
                elif t0>0: hide(o,True,f); x=t-t0; q=1+.25*math.exp(-x*9)*math.cos(x*38); W=W@Matrix.Diagonal((1/math.sqrt(q),1/math.sqrt(q),q,1))
                if w.get('off') is not None and t>w['off']: hide(o,t<w['off']+.9,f); x=t-w['off']; W=Matrix.Translation(V(w.get('v',(0,-1,2)))*x+V((0,0,-4.9*x*x)))@W
                key(o,W,f)
        for g in shot.get('goo',[]): PM.goo(ms,g['col'],g['rough'],g['keys'],fr,T,seed=g.get('seed',0.),scale=g.get('scale',9.))
    # ---- squirts, falling cement, a drip
    for i,(t0,t1,col,p0,p1) in enumerate(shot.get('stream',[])):
        m=Q.mat(f'St{i}',col,.2,Coat_Weight=.6); o=Q.prim('cyl',V((0,0,0)),(1,1,1),m,bevel=0,seg=12,name='stream'); o.matrix_world=Matrix()
        for f in fr: t=T(f); a_,b_=p0(t,R),p1(t,R); d_=b_-a_; hide(o,t0<=t<t1,f); th=.016*(1+.25*math.sin(t*70)); key(o,Matrix.Translation((a_+b_)/2)@d_.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((th,th,d_.length,1)),f)
    for i,l in enumerate(shot.get('lumps',[])):
        o=PM.lump(l['col'],l['rough'],i,l.get('n',9),f'lump{i}')
        for f in fr: t=T(f); u=(t-l['t'])/l.get('d',.22); hide(o,0<=u<1.15,f); p=l['a'].lerp(l['b'],min(1,max(0,u))**1.6); q=max(0,u-1)/.15; key(o,Matrix.Translation(p)@Matrix.Diagonal((l.get('s',1)*(1+q),l.get('s',1)*(1+q),l.get('s',1)*(1-.8*q),1)),f)
    if 'bees' in shot:
        t0,n=shot['bees']; me=PM.bee(); r=random.Random(9)
        for i in range(n):
            o=link(bpy.data.objects.new('bee',me)); q=[r.uniform(0,6.28) for _ in range(4)]; rad,sp=r.uniform(.24,.75),r.uniform(3,7)*r.choice((-1,1)); el=r.uniform(-.35,.45); s_=r.uniform(1.,1.7)
            def pos(t): c=st.frame(A['p'],PM.ND,t).translation+V((0,0,.05)); k=min(1,max(.15,(t-t0)/.5)); return c+V((rad*k*math.cos(q[0]+sp*t),rad*k*math.sin(q[0]+sp*t),el*k+.12*math.sin(t*sp*1.7+q[1])))+V((math.sin(t*17+q[2]),math.sin(t*19+q[3]),math.sin(t*23)))*.03
            for f in fr: t=T(f); p=pos(t); d_=(pos(t+.02)-p); hide(o,t>=t0+i*.004,f); key(o,Matrix.Translation(p)@d_.to_track_quat('Y','Z').to_matrix().to_4x4()@Matrix.Scale(s_,4),f)
    for fn in shot.get('forks',[]):
        o=D.fork()
        for f in fr: key(o,fn(T(f),R)@Matrix.Scale(FS,4),f)
    if 'drip' in shot:
        o=PM.drip()
        for f in fr: key(o,shot['drip'](T(f),R),f)
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.clip_end=800; cd.sensor_width=36; mv=lambda v:callable(v) or isinstance(v[0],(list,tuple)); cv=lambda v,t:V(ev(v,t)); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam or isinstance(cam['lens'],list))
    for f in fr:
        t=T(f); Pp,look=cv(cam['at'],t),cv(cam['look'],t); fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else cv(fo,t)
        if 'shake' in cam: k=ev(cam['shake'],t); w_=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*k; Pp+=w_; look+=w_*.5
        r=(look-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=ev(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.dof.focus_distance=max(.05,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd,'lens'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0) if isinstance(cam['focus'],str) else cv(cam['focus'],0); d_=foc-c0; side=d_.cross(V((0,0,1))).normalized(); D_=d_.length; k=shot.get('key',1.)
    G.area(tuple(c0+side*-.55*D_+V((0,0,.60*D_))),tuple(foc),.55*D_,11*k*D_*D_,(1,.92,.80)); rim=-d_.normalized(); G.area(tuple(foc-rim*.55*max(.6,D_)+side*.5*D_+V((0,0,.55*D_))),tuple(foc),.4*D_,8*k*D_*D_,shot.get('rim',(1.,.93,.82)))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.12); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    R.tick=[]; R.go=lambda f:sc.frame_set(f); R.N=N; R.sc=sc; R.anim=False; return R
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
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--region',action='store_true'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('~/w/out2')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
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
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('full') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('full'):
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
