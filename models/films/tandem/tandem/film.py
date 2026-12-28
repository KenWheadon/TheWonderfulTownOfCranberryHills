"""film.py MODE [--shot S01,S02] [--at t1,t2] [--frames A-B] : renders "Tandem". MODE: board | draft | final"""
import bpy, sys, os, math, time, argparse
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from mathutils import Vector, Matrix
import base, bike as BK, rider as RD, folk as FK, sets, lips, cast as K, street as ST, animals as AN
from motion import curve, smooth
from actor import lerp_keys
from shots import SHOTS, B, stand_pose, legs_pose, osc
FPS=24; QUALITY={'board':((960,540),20),'draft':((768,432),8),'final':((1920,1080),48)}
def eyes(h):
    ob=h.parts['eyes']; return ob
def face(h,fr,vo,who,keys,blinks,chew=None,gain=1.):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*gain*loud*(1-cl))
        if chew and mx<.15: c=curve(chew,t); val['aa']=max(val['aa'],c*(.10+.13*math.sin(t*15))); val['mm']=max(val['mm'],c*(.3-.3*math.sin(t*15)))
        val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): val[k]=val.get(k,0)+curve(c,t)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def show(o,f,on): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
def put(o,f,M,s=1.): l,q,_=M.decompose(); o.location=l; o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.scale=(s,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
def bump(x): return 0 if x<=0 else 1.0-math.exp(-9*x)*math.cos(19*x)       # a springy pop
def clown_rig(shot,fr,C,world):
    """the clown: bag in the left hand, Cheetos to the mouth with the right. On the back seat with both feet on the bar, or standing."""
    h=K.clown(True); C['c']=h; mouth=Vector((0,float(h.K['nose'][1])+.02,float(h.K['corner'][2]))); sit=shot.get('clown')=='sit'
    def eat(t): u=(t/1.45)%1; return smooth(u/.30)*(1-smooth((u-.50)/.26)) if shot.get('vo',[('x',)])[0][0]!='c1' else (smooth((.35-t)/.35) if t<.5 else smooth((t-2.15)/.4))
    def pose(t):
        M=world(t)
        if sit:
            y,z=BK.SAD[1]; d=dict(M=M,hips=(0,y+.02,z+.075+.01*osc(t,1.5)),pelvis=(-14,0,0),spine=4,feet={S:((sx*.215,.055+.0,1.235+.012*osc(t,1.5,sx)),-78,10) for S,sx in(('Left',1),('Right',-1))},knee=.30,pole=(0,-.2,1),head=(-10,2,3*osc(t,.6)),look=(Vector(shot['look_c'](t)) if 'look_c' in shot else M@Vector((-2.2,-1.6,1.6)),.5))
        else: d=stand_pose(M,h,look=(C['pigpt'](t),.85),head=(0,0,0),spread=.15)
        R=M.to_3x3(); hz=d['hips'][2]; c=Vector((0,d['hips'][1]-.23,hz+.27)); bagp=M@(c+Vector((.10,0,0))); C['bag']=lambda tt,bagp=bagp:bagp
        w=eat(t); mw=r.point0(mouth,t) if 0 else None; hd=M@(Vector((0,d['hips'][1]-.02,hz+.60))) ; near=M@(c+Vector((-.05,.0,.17)))
        mo=C.get('mouthw',{}).get(round(t*2400),M@Vector((0,d['hips'][1]-.20,hz+.62)))
        up=R@Vector((.55,.35,.75)); tgt=near.lerp(mo-up.normalized()*.165,w); dr=(R@Vector((.35,-.15,-.9))).lerp(up,w); pl=(R@Vector((.2,.95,-.1))).lerp(R@Vector((.3,.9,-.5)),w)
        d['hands']={'Left':dict(at=bagp+R@Vector((.085,.02,-.03)),dir=R@Vector((-.75,-.45,.1)),palm=R@Vector((-.45,-.75,.0)),grip=30,pole=R@Vector((.6,.3,-.8))),'Right':dict(at=tgt,dir=dr,palm=pl,grip=38,pole=R@Vector((-.75,.2,-.6)))}; return d
    r=RD.Rider(h,pose); C['mouthw']={}
    for f in fr: t=(f-1)/FPS; C['mouthw'][round(t*2400)]=r.point('Head',mouth,t)
    r._memo.clear(); r.bake(fr); bag=base.link(bpy.data.objects.new('bag',ST.bag_mesh())); puff=base.link(bpy.data.objects.new('puff',ST.puff_mesh(1)))
    for f in fr:
        t=(f-1)/FPS; M=world(t); r.solve(t); pose(t); put(bag,f,Matrix.Translation(C['bag'](t))@M.to_quaternion().to_matrix().to_4x4()@Matrix.Rotation(math.radians(-12),4,'X'))
        G=r.grip('Right',t); u=(t/1.45)%1; put(puff,f,Matrix.Translation(G.translation+(-G.to_3x3().col[1])*.055)@G.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Z')); show(puff,f,.04<u<.48 if shot.get('vo',[('x',)])[0][0]!='c1' else (t<.4 or t>2.2))
    face(h,fr,shot.get('vo',[]),'c',shot.get('cface',{}),shot.get('cblinks',[1.7]),shot.get('chew',[[0,1]]),1.3); return r
def build(shot,mode,frames):
    sc=base.fresh(); res,spp=QUALITY[mode]; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); sets.sky(res,spp); C={}; vo=[v for v in shot.get('vo',[]) if len(v)<3 or v[2]!='off']; T=[(f-1)/FPS for f in fr]
    who={}
    if 'pig' in shot or 'afoot' in shot: C['p']=FK.pig(light=mode=='draft' and shot['size'] not in('Close-up','Medium','Medium close-up'))
    if shot.get('set')=='city':
        shoes=[]
        if 'p' in C and shot['id'] in('S18','S21'):
            src=C['p'].parts['shoes_shoes02'].data; import folk
            for i,c in enumerate(((.62,.03,.025),(.05,.16,.42),(.80,.77,.70),(.03,.03,.035),(.82,.45,.05))):
                me=src.copy(); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); v-=[v[:,0].mean(),(v[:,1].max()+v[:,1].min())/2,v[:,2].min()]; me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.materials.clear(); me.materials.append(base.mat(f'Shoe{i}',c,.4)); shoes.append(me)
        sets.city(shoes)
    else:
        x=shot['bike']((T[0]))[0].translation.x; x1=shot['bike'](T[-1])[0].translation.x; a=min(x,x1); b=max(x,x1); far=shot['id'] in('S01','S17'); sets.country(a-(6 if not far else 7),b+(9 if not far else 34),near=far,dense=1. if not far else .7)
    if 'bike' in shot:
        bk=BK.Tandem(); bf=shot['bike']
        for f in fr: M,d,a=bf((f-1)/FPS); bk.key(f,M,d,a,shot.get('stand',False))
        def ctx(t): M,d,a=bf(t); return {**C,'M':M,'ang':a}
    if 'pig' in shot:
        r=RD.Rider(C['p'],lambda t:shot['pig'](t,ctx(t))); r.bake(fr); who['p']=r; face(C['p'],fr,vo,'p',shot.get('face',{}),shot.get('blinks',[]),gain=1.35)
        if shot.get('wind'):
            pass
        C['pigpt']=lambda t:bf(t)[0]@Vector((0,-.25,1.65))
    if shot.get('legs'):
        l=FK.pig_legs(); RD.Rider(l,lambda t:legs_pose(bf(t)[0],bf(t)[2])).bake(fr)
    y0,z0=BK.SAD[0]
    def kick(t,sx): return Vector((sx*(.20+.03*osc(t,1.9,sx)),y0+.82+.05*osc(t,2.3,sx),.62+.13*osc(t,2.1,sx*1.3)))
    if 'sprout' in shot:
        for S,t0,sx in(('Left',shot['sprout'][0],1),('Right',shot['sprout'][1],-1)):
            l=FK.pig_legs((S,))
            def pose(t,S=S,t0=t0,sx=sx): d=legs_pose(bf(t)[0],2.3); d.update(grow=bump(t-t0),feet={S:(kick(t,sx),20+25*osc(t,2.4,sx),6)},pole=(0,-.55,-.2)); d['pole']=(0,-1,.2); return d
            RD.Rider(l,pose).bake(fr)
    if 'landing' in shot:
        l=FK.pig_legs(); tl=dict(Left=shot['landing'][1],Right=shot['landing'][0])
        def pose(t):
            d=legs_pose(bf(t)[0],2.3)
            for S,sx in(('Left',1),('Right',-1)):
                b,p,o=d['feet'][S]; u=smooth((t-tl[S]+.42)/.42); q=kick(t,sx).lerp(b+Vector((0,0,.10)),u) if u<1 else b+Vector((0,0,.10*max(0,1-(t-tl[S])/.06))); d['feet'][S]=(q,30+(p-30)*u,o)
            return d
        RD.Rider(l,pose).bake(fr)
    if 'granny' in shot: C['g']=FK.granny(); r=RD.Rider(C['g'],lambda t:shot['granny'](t,ctx(t))); r.bake(fr); who['g']=r; face(C['g'],fr,vo,'g',shot.get('gface',{}),shot.get('gblinks',[]))
    if 'bro' in shot: C['b']=FK.gymbro(); r=RD.Rider(C['b'],lambda t:shot['bro'](t,ctx(t))); r.bake(fr); who['b']=r; face(C['b'],fr,vo,'b',shot.get('bface',{}),shot.get('bblinks',[]),gain=1.1)
    if shot.get('clown')=='sit': who['c']=clown_rig(shot,fr,C,lambda t:bf(t)[0])
    if shot.get('row'):
        spots=dict(g=(-1.25,2.75),b=(.10,2.95),c=(1.45,2.75)); W=lambda k:Matrix.Translation((*spots[k],-.03))@Matrix.Rotation(math.radians(dict(g=8,b=0,c=-8)[k]),4,'Z')
        C['g']=FK.granny(); C['b']=FK.gymbro()
        def gp(t):
            k=smooth((t-2.45)/.3); M=W('g'); d=stand_pose(M,C['g'],look=(C['pigpt'](t),.85)); d['hands']={'Right':dict(at=M@Vector((-.33,-.30,1.42+.05*osc(t,3.2)*k)),dir=(0,0,1),palm=(0,-.3,.2),grip=68,w=k,pole=(-1,0,-1))}; return d
        def bp(t): return stand_pose(W('b'),C['b'],look=(C['pigpt'](t),.85),spread=.13,hands={S:dict(at=W('b')@Vector((sx*.20,-.06,1.02)),dir=W('b').to_3x3()@Vector((-sx*.6,-.6,-.2)),palm=W('b').to_3x3()@Vector((-sx*.5,.7,0)),grip=20,pole=(sx*1.,.3,0)) for S,sx in(('Left',1),('Right',-1))})
        for k,p in(('g',gp),('b',bp)): r=RD.Rider(C[k],p); r.bake(fr); who[k]=r; face(C[k],fr,vo,k,shot.get(k+'face',{}),shot.get(k+'blinks',[]))
        who['c']=clown_rig(shot,fr,C,lambda t:W('c'))
    if 'flyer' in shot:
        o=sets.flyer()
        for f in fr: put(o,f,shot['flyer']((f-1)/FPS))
    if 'tortoise' in shot:
        o=AN.animal('tortoise'); o.scale=(.72,)*3
        for f in fr: p,w=shot['tortoise']((f-1)/FPS); put(o,f,Matrix.Translation(p)@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(w),4,'Y')@Matrix.Rotation(math.radians(w*.5),4,'X'),.72)
    if shot.get('afoot'):   # standing at the window on all fours, so to speak
        M=Matrix.Translation((.0,3.15,.125))@Matrix.Rotation(math.radians(150),4,'Z'); p=C['p']; RD.Rider(p,lambda t:stand_pose(M,p,spread=.12)).bake(fr); l=FK.pig_legs()
        def pose(t):
            d=stand_pose(M,l); h=Vector(d['hips']); d['hips']=(0,h.y+.12,h.z-.02); d['feet']={}
            for S,sx in(('Left',1),('Right',-1)):
                k=smooth((t-1.0)/.2)*max(0,osc(t,2.2,0 if sx>0 else math.pi))**1.0*(1-smooth((t-2.75)/.2)); d['feet'][S]=((sx*.145,h.y+.36,.055*k),40-22*k,10)
            d['knee']=.30; d['pole']=(0,-1,.2); return d
        RD.Rider(l,pose).bake(fr)
    c=bpy.data.cameras.new('Cam'); c.clip_start=.03; c.clip_end=2000; o=base.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',5.6)
    lin=k.get('ease',1)==0
    def ev(v,t):
        if callable(v): return Vector(v(t))
        if isinstance(v[0],(list,tuple)): return Vector(v[0][1]).lerp(Vector(v[-1][1]),max(0,min(1,t/v[-1][0]))) if lin else Vector(curve([[a,list(b)] for a,b in v],t))
        return Vector(v)
    for f in fr:
        t=(f-1)/FPS; P,look=ev(k['at'],t),ev(k['look'],t); wob=Vector((math.sin(t*1.7)+.5*math.sin(t*3.1+1),math.sin(t*1.3+2)+.5*math.sin(t*2.7),math.sin(t*2.1+4)))*.0022
        if 'shake' in k: wob+=Vector((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(k['shake'],t)
        P=P+wob; fo=k.get('focus','p')
        if fo in who: fd=(who[fo].point('Head',who[fo].head['Head']+Vector((0,-.08,.09)),t)-P).length
        elif fo=='look': fd=(look-P).length
        else: fd=fo if isinstance(fo,(int,float)) else 5
        o.location=P; o.rotation_euler=(look+wob*.4-P).to_track_quat('-Z','Y').to_euler(); c.lens=k['lens']; c.dof.focus_distance=fd
        for i,p in((o,'location'),(o,'rotation_euler'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if shot['size'] in('Close-up','Medium','Medium close-up','Low close-up') and 'bike' in shot:   # a white card beside the lens
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=1.6; l.energy=28; l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; p=ev(k['at'],0); q=ev(k['look'],0); d=(q-p); lo.location=p+Vector((0,0,.7))-d.normalized()*.3; lo.rotation_euler=(q-lo.location).to_track_quat('-Z','Y').to_euler()
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF' and mode!='final': m.render_levels=min(m.render_levels,1)
    r=sc.render; cy=sc.cycles; r.fps=FPS; r.use_persistent_data=True
    if mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=10
    r.use_motion_blur=mode!='board'; r.motion_blur_shutter=.45; r.image_settings.compression=15; sc.view_settings.exposure=shot.get('exposure',.12); return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--frames'); p.add_argument('--out',default=os.path.expanduser('~/w/out')); p.add_argument('--res'); p.add_argument('--every',type=int,default=1); p.add_argument('--spp',type=int); a=p.parse_args()
    for shot in SHOTS:
        if a.shot and shot['id'] not in a.shot.split(','): continue
        if a.res: QUALITY[a.mode]=(tuple(map(int,a.res.split('x'))),QUALITY[a.mode][1])
        if a.spp: QUALITY[a.mode]=(QUALITY[a.mode][0],a.spp)
        t0=time.time(); N=round(shot['s']*FPS); fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.at.split(',')] if a.at else shot['board'])] if a.mode=='board' else None
        sc,N=build(shot,a.mode,fr); print('built',shot['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{shot['id']}"; os.makedirs(out,exist_ok=True)
        if fr is None: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=range(x,min(N,y)+1,a.every)
        for f in fr:
            pth=f'{out}/{f:04d}.png'
            if a.mode!='board' and os.path.exists(pth): continue
            if time.time()>float(os.environ.get('RENDER_UNTIL','inf')): return
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(shot['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
