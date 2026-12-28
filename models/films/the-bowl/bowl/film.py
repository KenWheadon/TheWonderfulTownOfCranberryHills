"""film.py MODE [--shot S01,S02] [--at t1,t2] [--frames A-B] : renders "THE BOWL". MODE: board | draft | final"""
import bpy, sys, os, math, time, argparse, random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from mathutils import Vector, Matrix
import base, bowl as B, units as U, chips as CH, crowd as CW, lips, street as ST, props as PR, crew as CR, rider as RD
from motion import curve, smooth
from shots import SHOTS, BAGC, swim, LV
FPS=24; QUALITY={'board':((960,540),20),'draft':((768,432),8),'final':((1920,1080),48)}; V=Vector; osc=U.osc
WHO={'a1':'a','a6':'f'}; GAIN=dict(c=1.3,p=1.35,g=1.1,m=1.1,s=1.1,a=1.2,f=1.2)
DEF=dict(c=dict(smile=[[0,.7]]),p=dict(smile=[[0,.8]],shock=[[0,.3]]),g=dict(smile=[[0,.7]]),m=dict(shock=[[0,.4]],smile=[[0,.4]]),n=dict(grin=[[0,1]],aa=[[0,.3]]),s={})
def face(h,fr,vo,who,keys,blinks,chew,gain):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); mx=max(v['aa'],v['ee'],v['oo']); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*gain*loud*(1-cl))
        if chew and mx<.15: c=curve(chew,t); val['aa']=max(val['aa'],c*(.10+.13*math.sin(t*15))); val['mm']=max(val['mm'],c*(.3-.3*math.sin(t*15)))
        val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): val[k]=val.get(k,0)+curve(c,t)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def emitter(u,at,v):
    """world origin and velocity of something thrown from a moving unit"""
    def e(t): M=u.path(t); o=M@V(at); d=(u.path(t+.01)@V((0,0,.5))-u.path(t-.01)@V((0,0,.5)))/.02; return o,d+M.to_3x3()@V(v)
    return e
def stuck(u,fr):
    """chips that hit an agent and stay there"""
    rg=random.Random(3); n=0
    for key,L in(('a1',((.02,-.125,.115,.75),(-.055,-.10,.03,1.0),(.05,-.095,.175,1.25),(-.02,-.10,.20,1.6),(.075,-.05,.09,1.9),(-.03,-.115,.075,2.2))),('a2',((.0,-.125,.11,.55),(.05,-.10,.03,.9),(-.05,-.09,.17,1.35),(.06,-.07,.13,1.7),(-.06,-.06,.07,2.1)))):
        r=u.who[key]; o0=r.head['Head']
        for x,y,z,t0 in L:
            o=base.link(bpy.data.objects.new('stuck',CH.chip_mesh(n%4,.085))); n+=1; o.parent=u.root; q=Matrix.Rotation(math.pi/2+rg.uniform(-.3,.3),3,'X')@Matrix.Rotation(rg.uniform(0,6),3,'Z')
            for f in fr: t=(f-1)/FPS; G,P=r.solve(t); W=r.world(); M=(W.to_3x3()@G['Head']@q).to_4x4(); M.translation=r.point('Head',o0+V((x,y,z)),t); U.put(o,f,M); U.show(o,f,t>=t0)
def swimmers(fr,C):
    L=((6,0.,.15,-4,lambda t:.10-.02*t,0),(1,-1.25,1.2,14,lambda t:.05-.10*t,1),(2,1.25,1.5,-16,lambda t:-.06-.15*t,2.2),(3,-2.3,2.7,18,lambda t:.0-.09*t,3.1),(4,.45,2.9,-4,lambda t:.02-.12*t,4.),(5,2.5,3.2,-20,lambda t:.05-.08*t,5.2))
    for k,x,y,yaw,dz,ph in L:
        h=CR.agent(k); dz=(lambda t,q=dz:q(t)+.16); hp=h.rig.data.bones['Hips'].head_local; hz=hp.z-h.ground; P=swim(k,x,y,yaw,dz,ph); mo=V((0,-.125,.055))
        def pose(t,h=h,k=k,hp=hp,hz=hz,P=P,ph=ph):
            d=P(t,hp,hz); M=d['M']; D=M.to_3x3(); H={}
            for S,sx in(('Left',1),('Right',-1)):
                a=osc(t,1.5,ph+sx); H[S]=dict(at=M@V((sx*(.46+.05*a),hp.y-.18,hz+.80+.20*a)),dir=D@V((sx*.25,-.2,1)),palm=D@V((0,-1,.1)),grip=8,pole=D@V((sx,.3,-.3)))
            if k==6:
                w=smooth((t-2.55)/.45)*(1-smooth((t-3.7)/.5)); q=1-smooth((t-2.0)/.6); c=M@V((-.05,hp.y-.265,hz+.58)); H['Right']=dict(at=V(H['Right']['at']).lerp(M@V((-.24,hp.y-.36,hz+.50)),1-q).lerp(c+D@V((-.10,-.04,-.10)),w),dir=V(H['Right']['dir']).lerp(D@V((.5,.25,.8)),1-q),palm=V(H['Right']['palm']).lerp(D@V((.6,.8,-.2)),1-q),grip=8+34*(1-q),pole=D@V((-1,.2,-.6)))
                d['head']=(4*osc(t,.5)*q,-4+5*(1-q),4*osc(t,.6)); d['look']=(V((.1,-3.2,3.95)),.5*(1-w))
            d['hands']=H; return d
        r=RD.Rider(h,pose); r.bake(fr); C['who'][f'a{k}']=r; C['person'][f'a{k}']=h
        if k==6:
            o=base.link(bpy.data.objects.new('bite',CH.chip_mesh(2,.10)))
            for f in fr: t=(f-1)/FPS; G=r.grip('Right',t); U.put(o,f,Matrix.Translation(G.translation+(-G.to_3x3().col[1])*.06)@G.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Y')); U.show(o,f,1.9<t<3.25)
def rug(u,fr):
    n,m=48,30; m_=ST.rug_mat('persian',ST.PERSIAN,7); X=np.linspace(-1.15,1.15,n+1); Y=np.linspace(-.72,.72,m+1)
    def at(t): 
        P=[]
        for y in X:
            for x in Y: e=abs(y)/1.15; w=.055*math.sin(y*4.6-t*7)*(.3+e**2)+.03*math.sin(x*5+t*5+y*2)*(abs(x)/.72)**2; P.append((x,y,w+(.10*max(0,-y-.75)*2 if y<-.75 else 0)))
        return P
    F=[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(n) for j in range(m)]; o=base.mesh('rug',at(0),F,m_,True,u.root); uv=o.data.uv_layers.new()
    for l,lp in zip(uv.data,o.data.loops): i,j=divmod(lp.vertex_index,m+1); l.uv=(i/n,j/m)
    CH.keys(o,fr,lambda f:at((f-1)/FPS)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02; q.offset=-1
    wool=base.mat('Fringe',(.8,.72,.55),.9)
    def height(x,y,t): e=abs(y)/1.15; return .055*math.sin(y*4.6-t*7)*(.3+e**2)+.03*math.sin(x*5+t*5+y*2)*(abs(x)/.72)**2+(.20*max(0,-y-.75) if y<-.75 else 0)
    P0=[];F0=[]                      # the fringe is one mesh, so that it rides the wave of the edge it hangs from
    for sy in(-1,1):
        for k in range(48):
            x=-.70+1.40*k/47; h=.006
            for i,(dx,dy,dz) in enumerate(((0,-.01,-.008),(.006*math.sin(k*3),.06,-.012),(.012*math.sin(k*5),.12,-.035))): P0+=[(x+dx-h,sy*(1.15+dy),dz,x,sy*1.15),(x+dx+h,sy*(1.15+dy),dz,x,sy*1.15),(x+dx,sy*(1.15+dy),dz+.010,x,sy*1.15)]
            q=len(P0)-9; F0+=[(q+3*i+j,q+3*i+(j+1)%3,q+3*i+3+(j+1)%3,q+3*i+3+j) for i in range(2) for j in range(3)]
    fa=lambda t:[(a,b,c+height(x,y,t)) for a,b,c,x,y in P0]; fo=base.mesh('fringe',fa(0),F0,wool,True,u.root); CH.keys(fo,fr,lambda f:fa((f-1)/FPS))
def moon(sc,d,R=11.):
    m=base.mat('Moon',(1,.93,.78),1.,emit=2.4); t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=6; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Generated'],n.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.38; e[0].color=(.55,.50,.42,1); e[1].position=.62; e[1].color=(1,.94,.80,1); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Emission Color']); bpy.ops.mesh.primitive_uv_sphere_add(radius=R,segments=64,ring_count=32,location=d); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.visible_diffuse=o.visible_glossy=o.visible_shadow=False
def build(shot,mode,frames):
    sc=base.fresh(); res,spp=QUALITY[mode]; N=round(shot['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); B.stage(sc,res,spp); B.sky(sc); vo=[v for v in shot.get('vo',[]) if len(v)<3 or v[2]!='off']; hole=B.HOLE if shot.get('hole') else None
    ids=shot['id']; B.arena(hole,strings=True)
    if hole or ids in('S01','S26'): B.outside(hole)
    if not shot.get('moon'): CW.people(fr,FPS,skip=None)
    if shot.get('hole')=='patch':
        B.patch(fr,shot['burst'],FPS); l=B.light('SPOT','Beam',(17,0,1.6),(0,0,1.4),9000,(1,.93,.82),.5); l.data.spot_size=.8
        for f in fr: l.data.energy=14000 if (f-1)/FPS>shot['burst']-.02 else 0; l.data.keyframe_insert('energy',frame=f)
    C=dict(u={},who={},person={})
    for k,(cls,pf,kw) in shot.get('units',{}).items():
        u=getattr(U,cls)(pf(),fr,**kw); C['u'][k]=u; C['who'].update(u.who)
        for w,r in u.who.items(): C['person'][w]=r.p
    if shot.get('swim'): swimmers(fr,C)
    rg=random.Random(ids)
    for w,h in C['person'].items():
        if w=='legs': continue
        l=WHO.get(w,w); bl=[]; t=rg.uniform(.3,1.6)
        while t<shot['s']: bl.append(t); t+=rg.uniform(1.2,2.8)
        fc=dict(DEF.get(w,{})) if w in DEF else {}; fc.update(shot.get('face',{}).get(l,{})); 
        if shot.get('swim') and w!='a6': fc=dict(aa=[[0,.7]],shock=[[0,1]])
        face(h,fr,vo,l,fc,bl,shot.get('chew') if w=='c' else ([[3.2,0],[3.3,1],[5.8,1]] if shot.get('swim') and w=='a6' else [[0,1]] if w=='c' and C['u'].get('clown') and C['u']['clown'].k.get('mode','eat')=='eat' else None),GAIN.get(l,1.))
    lv=shot.get('level')
    if lv: CH.sea(fr,lv,FPS)
    if 'jet' in shot:
        j=shot['jet']; CH.jet(fr,emitter(C['u'][j['on']],j['at'],j['v']),j['n'],FPS,j['t0'],j['t1'],lv or (lambda t:-9),spread=j.get('spread',1.6),box=j.get('box',(.18,.18,.10)))
    if shot.get('erupt'):
        for i,(k,t0) in enumerate((('riga',-.1),('rigb',.25),('fed',.5))): CH.jet(fr,emitter(C['u'][k],(-.3,-.3,.2),(0,3.,4.6)),900,FPS,t0,t0+.75,lv,seed=11+i,spread=2.3,box=(.7,1.,.2))
    if shot.get('stuck'): stuck(C['u']['riga'],fr)
    if 'bigbag' in shot:
        tr=shot['bigbag']; u=C['u']['clown']; a=base.link(bpy.data.objects.new('bagc',ST.bag_mesh(1.15,False))); b=base.link(bpy.data.objects.new('bago',ST.bag_mesh(1.,True)))
        for o in(a,b): o.parent=u.root; s=o.modifiers.new('s','SUBSURF'); s.render_levels=1
        for f in fr:
            t=(f-1)/FPS; k=smooth((t-.05)/.4) if tr>0 else 1; sh=.02*osc(t,9)*(t>tr-.8); pop=1+.10*math.exp(-max(0,t-tr)*8)*(t>=tr); M=Matrix.Translation(BAGC(t)+V((sh,.02*osc(t,7),-.55*(1-k))))@Matrix.Rotation(math.radians(-16*smooth((t-tr)/.15)-6),4,'X')@Matrix.Rotation(sh*2,4,'Z')
            for o,on in((a,t<tr),(b,t>=tr)): U.put(o,f,M,5.0*pop); U.show(o,f,on)
    if 'toss' in shot:
        t1=shot['toss']; u=C['u']['chef']; r=u.who['s']
        for i,(kd,dx) in enumerate((('salmon',-.9),('tuna',.2),('tamago',1.3))):
            o=PR.sushi(kd); o.parent=u.root; G1=r.grip('Right',t1).translation+V((0,0,.05*(i-1)))
            for f in fr:
                t=(f-1)/FPS; q=t-t1
                if q<0: G=r.grip('Right',t); M=G.copy(); M.translation=G.translation+G.to_3x3()@V((0,-.07,.055*(i-1)))
                else: M=Matrix.Translation(G1+V((dx*q-.3*q,-6.5*q,1.0*q+.25*(i-1)*q)))@Matrix.Rotation(9*q+i,4,'X')@Matrix.Rotation(6*q,4,'Z')
                U.put(o,f,M,1.9); U.show(o,f,t>.80)
    if 'poof' in shot:
        for i,(k,t0) in enumerate(shot['poof'].items()):
            u=C['u'][k]; T=lambda t,u=u:u.path(t)@V((-.35,-.2,1.0)); o=PR.sushi(('salmon','tuna','tamago')[i]); src=V((-2.,-1.,7.5))
            for f in fr: t=(f-1)/FPS; q=(t-t0+.55)/.55; p=src.lerp(T(t0),max(0,min(1,q)))+V((0,0,1.2*math.sin(math.pi*max(0,min(1,q))))); U.put(o,f,Matrix.Translation(p)@Matrix.Rotation(t*14,4,'X')@Matrix.Rotation(t*9,4,'Z'),4.2); U.show(o,f,0<q<1)
            for j,(dt,sz,off) in enumerate(((0,1.25,0.),(.05,1.05,.13))): PR.Poof(T(t0+off),t0+dt,fr,FPS,sz*1.6,seed=i*2+j,petals=36 if j==0 else 0,floor=.8)
    if shot.get('rug'): rug(C['u']['chef'],fr)
    if shot.get('moon'): C['moon']=1
    c=bpy.data.cameras.new('Cam'); c.clip_start=.04; c.clip_end=600; o=base.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; k=shot['cam']; c.dof.aperture_fstop=k.get('fstop',5.6); c.lens=k['lens']; on=C['u'].get(k.get('on')); upu=on or C['u'].get(k.get('upon')); lq=None
    def ev(v,t):
        if callable(v): return V(v(t))
        if isinstance(v[0],(list,tuple)): return V(curve([[a,list(b)] for a,b in v],t))
        return V(v)
    for f in fr:
        t=(f-1)/FPS; M=on.path(t) if on else Matrix(); w=V((math.sin(t*2.9)+.5*math.sin(t*5.1+1),math.sin(t*2.3+2)+.5*math.sin(t*4.7),math.sin(t*3.1+4)))*(.008 if on else .003); wl=V((math.sin(t*2.1+3),math.sin(t*2.7+1),math.sin(t*3.7)))*(.010 if on else .003)
        if 'shake' in k: w+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(k['shake'],t)
        P=M@(ev(k['at'],t)+w); L=M@(ev(k['look'],t)+wl); z=(P-L).normalized(); up=V((0,0,1)) if abs(z.z)<.985 else V((0,1,0))
        if upu: up=up.lerp(upu.path(t).to_3x3().col[2],k.get('up',0)).normalized()
        x=up.cross(z).normalized(); R=Matrix((x,z.cross(x),z)).transposed(); q=R.to_quaternion()
        if lq and lq.dot(q)<0: q.negate()
        lq=q; o.rotation_mode='QUATERNION'; o.location=P; o.rotation_quaternion=q; fo=k.get('focus','look')
        if fo in C['who']:
            r=C['who'][fo]; uu=next((u for u in C['u'].values() if fo in u.who),None); h=r.point('Head',r.head['Head']+V((0,-.08,.09)),t); h=uu.path(t)@h if uu else h; fd=(h-P).length
        else: fd=(L-P).length if fo=='look' else fo
        c.dof.focus_distance=fd
        for i,p in((o,'location'),(o,'rotation_quaternion'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if C.get('moon'):   # the moon stands behind him
        k_=2.2; M=on.path(k_); P=M@V(ev(k['at'],k_)); L=M@V(ev(k['look'],k_)); d=(L-P).normalized(); sd=d.cross(V((0,0,1))).normalized(); c_=P+d*110+sd*(-17)+V((0,0,24)); moon(sc,c_,15.); B.light('SUN','MoonL',c_,L,1.6,(.70,.80,1.),.02); B.light('SUN','MoonF',P+sd*3+V((0,0,3)),L,6.5,(1.,.84,.68),.05)
    if on and not shot.get('moon'):   # a soft card beside the lens
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=2.2; l.energy=170; l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=lo.visible_glossy=False; lo.parent=on.root; p=ev(k['at'],0); q=ev(k['look'],0); lo.location=p+V((.5,0,.8))-(q-p).normalized()*.3; lo.rotation_euler=(q-V(lo.location)).to_track_quat('-Z','Y').to_euler()
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF' and mode!='final': m.render_levels=min(m.render_levels,1)
        a=ob.animation_data and ob.animation_data.action
        if a: ST.linear(ob)
    r=sc.render; cy=sc.cycles; r.fps=FPS
    if mode!='final': cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=10
    r.use_motion_blur=mode!='board' and not shot.get('noblur'); r.motion_blur_shutter=shot.get('shutter',.45); r.image_settings.compression=15; sc.view_settings.exposure=shot.get("exposure",.18); return sc,N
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
