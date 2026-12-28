"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders THE CUT. MODE: board | draft | final. Re-running skips pictures already on disk.
When the camera is locked off, only the part of the picture where something moves is rendered again; the rest comes from one cleaner still."""
import bpy, addon_utils, sys, os, math, time, argparse, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); FPS=24; V=Vector
QUALITY={'board':dict(res=(768,432),spp=10),'draft':dict(res=(768,432),spp=6),'final':dict(res=(1920,1080),spp=64)}
import shots as SH
from shots import SHOTS
from motion import curve, smooth
S_=smooth
def auto_blinks(sid,w,s):
    r=random.Random(sid+w); t=r.uniform(.6,2.2); L=[]
    while t<s: L.append(t); t+=r.uniform(2.2,4.2)
    return L
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items():
            if c: val[k]=val.get(k,0)+curve(c,t)
        val['blink']=min(1,bl)
        if who in'dbgk': val['croak']=val.get('croak',0)+.10*max(0,math.sin(t*5.2+ord(who)))**2*(1-min(1,loud)); val['shock']=val.get('shock',0)*(1-val['blink'])
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
        if hasattr(h,'extra_face'): h.extra_face(val,f)
class Cam: pass
def key(o,M,f,s=1.):
    o.rotation_mode='QUATERNION'; l,r,_=M.decompose()
    if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
    o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,(s,)*3
    for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
# ---- the boss and his sword: where the grip is, where the blade points, where the edge looks (relative to where he stands, 'low' is on the table)
SW=dict(hip=((.27,.12,1.02),(.25,-.85,-.45),(0,-.4,1)),rest=((.27,.30,1.02),(.06,.16,-1),(0,1,.1)),high=((.10,.26,1.86),(-.22,-.50,.85),(0,1,.4)),low=((-.06,.36,.972),(-.03,1,-.035),(0,0,-1)),guard=((.06,.44,1.20),(-.22,.42,.88),(0,1,-.4)),swing=((.10,.34,1.74),(-.80,.30,.52),(-.52,0,-.80)),lift=((.10,.30,1.78),(-.70,.12,.70),(-.70,0,-.70)))      # the last two are for the comic: the blade across the picture
def sword_at(k,at,t):
    a=k[0];b=k[0]
    for p,q in zip(k,k[1:]):
        if t>=p[0]: a,b=p,q
    u=S_((t-a[0])/max(1e-6,b[0]-a[0])) if b[0]>a[0] else 0
    if t>=k[-1][0]: a=b=k[-1]
    A,B=SW[a[1]],SW[b[1]]; o,d,e=(V(x).lerp(V(y),u) for x,y in zip(A,B)); return V((at[0],at[1],0))+o,d.normalized(),e
def blend(f0,f1,u):
    """one set of hands into another"""
    def go(t,a):
        k=u(t); A=f0(t,a) if k<1 else {}; B=f1(t,a) if k>0 else {}; o={}
        for s in('Left','Right'):
            p,q=A.get(s),B.get(s)
            if p and q: o[s]={**{x:V(p[x]).lerp(V(q[x]),k) for x in('at','dir','palm','pole')},'grip':p['grip']*(1-k)+q['grip']*k,'w':1}
            elif q: o[s]={**q,'w':k}
            elif p: o[s]={**p,'w':1-k}
        return o
    return go
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import den as D, frogs as FR, cast2 as C2, noodle as ND, shrimpy as SP, food as FD, base, gear as G, actor as X, props as K, people as Q
    K._c.clear(); FD.reset(); base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); sid=shot['id']; TICK=[]; R=Cam(); link=Q.link; bangs=shot.get('bang',[]); rng=random.Random(sid)
    fr=sorted(set(fr)|{round(shot[w]['spag']*FPS)+1 for w in 'dbgkm' if w in shot and 'spag' in shot[w]})
    D.build(); D.light()
    # ---- people
    A={}; KIND=dict(d='deal',b='boss',g='big',k='small')
    for w in 'hdbgkm':
        if w not in shot: continue
        d=shot[w]; d.setdefault('blinks',auto_blinks(sid,w,shot['s'])); h=FR.frog(KIND[w]) if w in KIND else C2.mark() if w=='m' else SP.shrimp(shot); kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling') if x in d}
        if 'fan' in d or 'throw' in d:
            t0=d.get('fan',-9); tt=d.get('throw'); base_=d['hands']; up=SH.hands(R=SH.H([.13,.40,-.02],(-.15,.45,.9),(-.55,.8,-.1),42),L=SH.H([.15,.36,-.12],(-.5,.7,.5),(-.3,.8,.3),30)); kw['hands']=blend(base_,up,lambda t,t0=t0:S_((t-t0+.18)/.2))
            if tt is not None: out=SH.hands(R=SH.H([.02,.58,.10],(-.1,1,.1),(0,-.1,-1),2),L=SH.H([.08,.52,.04],(-.1,1,.1),(0,-.1,-1),2)); kw['hands']=blend(kw['hands'],out,lambda t,tt=tt:S_((t-tt+.12)/.16))
        if d.get('sword'):
            def sh(t,a,d=d,X=X): o,b,e=sword_at(d['sword'],d['at'],t); r=X.blade_hand(o,b,e); r['pole']=V((.7,-.5,-.5)); r['w']=1; two=t>-1 and SW and any(k[1] in('high','guard','low') and k[0]-.3<=t for k in d['sword']); l=d['base'](t,a).get('Left'); return {'Right':r,**({'Left':l} if l else {})}
            d['base']=d['hands']; kw['hands']=sh
        if w=='h': kw=SP.arms(shot,d,kw,X)
        a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d; v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a
    R.A=A; h=A.get('h'); gun=SP.Gun(shot,h,bangs) if h else None; R.gun=gun
    for w,a in A.items(): a.bake(fr); face(a.p,a.d,fr,vo,w,T); print(sid,w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
    if gun: gun.bake(fr,T,key,hide)
    # ---- the boss's sword
    b=A.get('b')
    if b:
        if b.d.get('sword'):
            ka=D.katana(); ss=b.d.get('swordspag')
            if ss is not None: hl=ka; bl=None
            for f in fr:
                M_=b.grip('Right',T(f)); key(ka,M_,f)
            if ss is not None: ND.split_blade(ka,ss,fr,T,hide); TICK.append(ND.Droop(lambda t:b.grip('Right',t),ss,off=b.d.get('spag',99)))
            if 'spag' in b.d:
                for o in [ka]+list(ka.children):
                    if o is not ka or ss is None:
                        for f in fr: hide(o,T(f)<b.d['spag'],f)
    # ---- fans of cards
    for w,a in A.items():
        d=a.d
        if 'fan' in d or 'throw' in d:
            o=D.fan(7,ord(w)); t0=d.get('fan',-9)
            for f in fr:
                t=T(f); u=min(1,max(0,(t-t0)/.10)); M_=a.grip('Right',t); W=a.world(t).to_3x3(); fw=W@V((0,-1,0)); up=(M_.to_3x3()@V((0,0,1))*.4+V((0,0,1))+fw*.12).normalized(); key(o,basis(up.cross(-fw),-fw,M_.translation+up*.015),f,1.25*(.2+.8*u)); hide(o,u>0 and not('throw' in d and t>=d['throw']) and t<d.get('spag',99),f)
    # ---- the deck
    DK=shot.get('deck','none'); Z=D.T+V((0,0,.003)); r90=Matrix.Rotation(math.pi/2,4,'Z')
    if DK in('table','near','slide','halves'):
        hv=[D.half(s) for s in(-1,1)]; cut=shot.get('cut')
        for f in fr:
            t=T(f)
            for o,s in zip(hv,(1,-1)):
                e=0
                if DK=='halves': e=.055
                elif cut is not None: e=.055*(1-math.exp(-max(0,t-cut)*9))
                p=Z+V((s*e,.012*s*(e>0)*e/.055,0))
                if DK=='near': p=Z+V((.02,.22,0))
                if DK=='slide': p=Z+V((.12,-.20+.28*S_((t-2.35)/.8),0))
                key(o,Matrix.Translation(p)@Matrix.Rotation(-s*.10*(e/.055),4,'Z')@r90,f)
    if DK=='hand':
        o=D.half(0); a=A['d']
        for f in fr: M_=a.grip('Right',T(f)); up=V((0,0,1)); key(o,basis(V((-1,0,0)),V((.25,1,.10)),M_.translation+V((-.0,.028,.055)))@Matrix.Translation((0,0,-.012)),f)
    if DK=='halves' or shot.get('litter') or DK=='none': pass
    # ---- his wallet, and the tongue that takes it
    a=A.get('d'); tg=shot.get('tongue'); wp=None
    if 'wal' in shot:
        w_=shot['wal']; o=D.wallet(); wh=A[w_['who']]; front=SP.CHEST if w_['who']=='h' else .150; W0=lambda t:wh.point('Spine2',wh.p.CH if hasattr(wh.p,'CH') else V((w_['at'][0],-front,w_['at'][1]+wh.ground)),t); wp=W0
        pk=Q.prim('box',V((0,0,0)),(.135,.085,.008),Q.cloth((.72,.36,.04) if w_['who']=='m' else (.36,.24,.13),normal=.0) if 0 else Q.mat('Pocket',(.50,.21,.022) if w_['who']=='m' else (.33,.21,.11),.9),bevel=.003)
        for f in fr: t=T(f); W=wh.world(t).to_3x3(); key(pk,basis(W@V((1,0,0)),W@V((0,-1,0)),W0(t)+W@V((0,-.014,-.030))),f)
    if tg:
        t0,t1,t2,t3=tg['t']; to=(lambda t,t2=t2:wp(min(t,t2))) if tg['to']=='wallet' else (lambda t:gun.muzzle(t))
        u=lambda t,t0=t0,t1=t1,t2=t2,t3=t3:S_((t-t0)/(t1-t0))*(1-S_((t-t2)/max(1e-6,t3-t2))); mo=lambda t,a=a:a.mouth(t)+(a.world(t).to_3x3()@V((0,.06,0)))+V((0,0,-.012))
        n0=tg.get('nood'); tu=u; TICK.append(D.Tongue(lambda t:D.lash(mo(t),to(t),tu(t),.06,tg.get('wob',.0)*(1 if t<(n0[0] if n0 else 9) else .3),t),(lambda t:S_((t-n0[0])/(n0[1]-n0[0]))*1.01) if n0 else None))
        if n0: TICK[-1].path=lambda t,P=TICK[-1].path:ND.sagging(P(t),max(0,t-n0[0]),D.lash,mo(t),to(t))
    if 'wal' in shot:
        for f in fr:
            t=T(f); W=wh.world(t).to_3x3(); p=wp(t)
            if tg and t>tg['t'][1]: k=tu(t) if t>tg['t'][2] else 1; p=mo(t).lerp(to(t),max(k,.02))
            key(o,basis(W@V((1,0,0)),W@V((0,-1,0)),p),f); hide(o,not(tg and t>=tg['t'][3]-.02),f)
    if shot.get('bill'):       # a corner of the money, still sticking out of his mouth
        o=Q.prim('box',V((0,0,0)),(.050,.055,.0016),Q.mat('Note',(.30,.45,.28),.8),bevel=0)
        for f in fr: t=T(f); W=a.world(t).to_3x3()@a.solve(t)[0]['Head']; p=a.point('Head',a.p.P_((.055,-.185,.116)),t); key(o,W.to_4x4()@Matrix() if 0 else Matrix.Translation(p)@W.to_4x4()@Matrix.Rotation(.35,4,'X')@Matrix.Rotation(.3,4,'Z'),f); hide(o,t<2.45,f)
    if shot.get('limp'): TICK.append(ND.Limp(lambda t:a.mouth(t)+V((0,.0,-.004)),shot.get('spagsnd',99)))
    if shot.get('note'):
        m=A['m']; o=Q.link(bpy.data.objects.new('note',FD.bill_mesh()))
        for f in fr: t=T(f); M_=m.grip('Right',t); W=m.world(t).to_3x3(); fw=W@V((0,-1,0)); key(o,basis(W@V((1,0,0)),V((0,0,.8))-fw*.6,M_.translation+fw*.065+V((0,0,.03))),f,1.35)
    # ---- cards in the air, on the floor
    def fly(n,src,dst,t0s,seed,spin=16,keep=None,sp=(6.5,9.5)):
        r=random.Random(seed)
        for i in range(n):
            o=D.card(r.randrange(6)); p0=V(src(r)); p1=V(dst(r)); v=(p1-p0).normalized()*r.uniform(*sp); ts=r.uniform(*t0s); ax=V((r.gauss(0,.35),r.gauss(0,.35),1)).normalized(); w=r.uniform(.5,1)*spin*r.choice((-1,1)); q0=Quaternion((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)),r.uniform(-.5,.5)); ph=r.uniform(0,6)
            for f in fr:
                t=T(f)-ts; p=p0+v*max(0,t)+V((.10*math.sin(t*5+ph),0,-.6*max(0,t)**2)); key(o,Matrix.Translation(p)@(q0@Quaternion(ax,ph+w*max(0,t))).to_matrix().to_4x4(),f,1.1); hide(o,t>=0 and p.z>.02,f)
    if 'spray' in shot:
        for w in 'dgk': c=A[w]; fly(26,lambda r,c=c:c.grip('Right',.2).translation+V((r.gauss(0,.06),.05,r.gauss(0,.05))),lambda r:V((r.gauss(.05,.55),1.75,r.gauss(1.5,.30))),shot['spray'],ord(w))
    if shot.get('past'):
        def off(r):
            while 1:
                x,z=r.uniform(-1.3,1.3),r.uniform(.7,2.2)
                if abs(x)>.40 or z>1.98: return V((x,1.7,z))
        L={}
        def src(r): p=off(r); L['p']=p; return p+V((r.gauss(0,.1),-2.6,r.gauss(0,.1)))
        fly(70,src,lambda r:L['p'],(-.35,1.5),9,sp=(5.5,8.))
    if shot.get('litter'):
        r=random.Random(77)
        for i in range(95):
            o=D.card(r.randrange(6)); x,y=r.gauss(0,1.1),r.gauss(1.5,1.1); on=abs(x)<.9 and -.75<y<.05; o.matrix_world=Matrix.Translation((x,y,.906+.002*r.random() if on else .004+.002*r.random()))@Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Rotation(math.pi*(r.random()<.5),4,'X')
            if -.92<y<.22 and abs(x)<1.1 and not on: o.hide_render=True
    # ---- what Shrimp's bullets do
    ST=None
    if shot.get('stool'): ST=D.SR.load('wooden_stool_01'); ST.location=D.STOOL; ST.rotation_euler=(0,0,.6)
    SP.spaghetti(shot,A,ST,fr,T,TICK,mode,key,hide)
    for t0,what in bangs:
        p=gun.muzzle(t0) if gun else V((0,1.2,1.5)); FD.flash(fr,T,t0,p+V((0,-.05,.05)),150 if gun else 60,(1,.72,.38))
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=link(bpy.data.objects.new('Cam',cd)); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); cv=lambda v,t:V(curve(v,t)) if mv(v) else V(v); lq=None
    R.locked=not(mv(cam['at']) or mv(cam['look']) or 'shake' in cam)
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); wob=V((0,0,0))
        if 'shake' in cam: wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(cam['shake'],t)
        Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    # a soft light near the lens, so faces read in the dark room
    if isinstance(cam['focus'],str):
        c0=cv(cam['at'],0); foc=A[cam['focus']].mouth(0); d_=(foc-c0); side=d_.cross(V((0,0,1))).normalized(); D_=d_.length; G.area(tuple(c0+side*-.55*D_+V((0,0,.55*D_))),tuple(foc),.5*D_,9*D_*D_,(1,.86,.70)); G.area(tuple(foc-d_.normalized()*-.9+side*.8+V((0,0,.6))),tuple(foc),.4,16,(.45,.65,1))
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=16; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and bool(shot.get('spray') or shot.get('past')); r.motion_blur_shutter=.35; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',-.35); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def tick(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
    R.tick=TICK; R.go=tick; R.N=N; R.sc=sc; R.anim=bool(bangs or tg or shot.get('spray') or shot.get('past') or shot.get('limp')); return R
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
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--region',action='store_true'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--out',default=os.path.expanduser('/root/c2/out')); p.add_argument('--res'); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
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
        if a.region: g=region(R,(768,432)) if R.locked and not R.anim and not shot.get('blur') else None; print('REG',shot['id'],N,g,1. if g is None else 0. if g=='still' else round((g[2]-g[0])*(g[3]-g[1])/768/432,2),flush=True); continue
        def render(path): r.filepath=path; bpy.ops.render.render(write_still=True)
        reg=None; plate=None
        if not fr and R.locked and not R.anim and not shot.get('blur'):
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
