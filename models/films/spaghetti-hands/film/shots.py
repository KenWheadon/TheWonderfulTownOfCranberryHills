import sys,os,time,math,glob; sys.path.insert(0,os.path.expanduser('~/w'))
import bpy, numpy as np
from mathutils import Vector, Quaternion, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
import car, env, noodles as nd
from chars import *
from car import pm, Kit
V=Vector; S=bpy.context.scene; COL=S.collection
def K(t,*kv):
    "smooth keyframes: K(t,(frame,value),...)"
    if t<=kv[0][0]: return kv[0][1]
    for (a,x),(b,y) in zip(kv,kv[1:]):
        if t<=b:
            u=(t-a)/(b-a); u=u*u*(3-2*u)
            return x+(y-x)*u if not isinstance(x,(tuple,list)) else tuple(p+(q-p)*u for p,q in zip(x,y))
    return kv[-1][1]
def wob(t,s=0,f=.6): return math.sin(t/24*6.28*f+s)*.6+math.sin(t/24*6.28*f*1.83+s*2.1)*.4
def blink(t,*at): return max([0]+[max(0,1-abs(t-a)/2.6) for a in at])
def bone_parent(o,p,b):
    p.arm.data.pose_position='REST'; bpy.context.view_layer.update(); pb=p.arm.data.bones[b]
    o.parent=p.arm; o.parent_type='BONE'; o.parent_bone=b; o.matrix_parent_inverse=(pb.matrix_local@Matrix.Translation((0,pb.length,0))).inverted(); p.arm.data.pose_position='POSE'
def apply(p):
    p.solve(); pb=p.arm.pose.bones
    for i,n in enumerate(BN):
        gp=p.gG[PAR[i]] if PAR[i]>=0 else Quaternion(); R=p.restR[i]; pb[n].rotation_quaternion=R.inverted()@(gp.inverted()@p.gG[i])@R; pb[n].scale=[p.scale.get(n,1)]*3
    pb['Root'].location=p.restR[0].inverted()@p.root[0]
    for o in p.keyed:
        for k in o.data.shape_keys.key_blocks[1:]: k.slider_max=2; k.value=p.f.get(k.name,0)
def place(p,at,q):
    "put the pelvis at `at` with body orientation q"
    i=BN.index('pelvis'); p.root=(V(at)-V(p.head[0])-q@V(p.head[i]-p.head[0]),q); p.G={}; p.q={}; p.solve()
def turn(p,b,**k): p.q[b]=rot(**k)
def world(p,b,q): p.G[b]=q; p.solve()
def hidehands(p,on=True):
    H=[BN[i] for i in range(len(BN)) if BN[i][:-2] in('hand',) or BN[i].split('_')[0] in('index','middle','ring','pinky','thumb')]
    o=p.body
    if 'nohand' not in o.vertex_groups:
        gi={o.vertex_groups[h].index for h in H if h in o.vertex_groups}; g=o.vertex_groups.new(name='nohand')
        ix=[v.index for v in o.data.vertices if sum(e.weight for e in v.groups if e.group in gi)>.55]; g.add(ix,1,'REPLACE'); m=o.modifiers.new('mask','MASK'); m.vertex_group='nohand'; m.invert_vertex_group=True; m.threshold=.5
        o.modifiers.move(len(o.modifiers)-1,0)
    o.modifiers['mask'].show_render=on; o.modifiers['mask'].show_viewport=on
def sauce_mat():
    m=pm('sauce',(.36,.022,.006),.22,0,.8,noise=.5,nscale=160); return m
def blob(p,side):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); r=np.random.default_rng(3)
    ph=r.uniform(0,6,(5,4))
    for v in bm.verts:
        c=v.co; n=1+sum(.07*math.sin(6*(c.x*math.cos(a)+c.y*math.sin(a))+b)*math.sin(5*c.z+d) for a,b,d,_ in ph); v.co=(c.x*.024*n,c.y*.030*n,c.z*.036*n)
    me=bpy.data.meshes.new('blob'); bm.to_mesh(me); me.shade_smooth(); me.materials.append(sauce_mat()); o=bpy.data.objects.new('blob'+side,me); COL.objects.link(o)
    a=V(p.head[BN.index('lowerarm_'+side)]); b=V(p.head[BN.index('hand_'+side)]); d=(b-a).normalized(); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.location=b-d*.004; bone_parent(o,p,'lowerarm_'+side); return o
def frame_of(p,side):
    i=BN.index('lowerarm_'+side); j=BN.index('hand_'+side); G=p.gG[i]; d=V(p.head[j]-p.head[i]).normalized(); y=V((0,1,0)); x=d.cross(y).normalized(); y=x.cross(d); return (p.gp[j],G@y,G@x,G@d)
def hat(p):
    h=p.head[BN.index('head')]; top=conv(p.P[:13380])[:,2].max(); c=(0,h[1]-.005,top-.047); navy=pm('hatn',(.012,.018,.045),.75,noise=.3,nscale=300,sheen=.1)
    e=bpy.data.objects.new('hat',None); COL.objects.link(e); e.location=c; k=Kit(COL,e)
    prof=[(0,.0),(0,.093),(.035,.097),(.05,.105),(.075,.135),(.085,.137),(.095,.12),(.10,.0)]; o=k.lathe('crown',prof,navy,64,'z'); o.scale=(.92,1.12,1)
    b=k.lathe('band',[(.002,.0955),(.034,.099),(.036,.097)],pm('blackplastic',(.018,.018,.02),.4),64,'z'); b.scale=(.925,1.125,1)
    A=np.linspace(-1.15,1.15,24); k.grid('visor',lambda a,r:((.092+r*.040)*math.sin(a)*.92,-(.095+r*.052*math.cos(a*.9))*math.cos(a)*1.10,.004-r*.024+.0*abs(a)),A,np.linspace(0,1,6),pm('patent',(.01,.01,.012),.12,0,1),solid=.003)
    k.lathe('hb',[(-.0,.0),(.004,.014),(.0,.022)],pm('gold',(.75,.5,.15),.25,1),8,'y').location=(0,-.128,.060); e.children[-1].rotation_euler=(.35,0,0)
    e.rotation_euler=(math.radians(-3),0,0); bone_parent(e,p,'head'); return e
def badge(p):
    e=bpy.data.objects.new('badge',None); COL.objects.link(e); 
    P=conv(p.P[:13380]); q=P[(abs(P[:,0]-.09)<.012)&(abs(P[:,2]-p.head[BN.index('upperarm_l')][2]+.13)<.012)]; y=q[:,1].min(); e.location=(.09,y-.024,p.head[BN.index('upperarm_l')][2]-.13); k=Kit(COL,e); g=pm('gold',(.75,.5,.15),.25,1)
    st=[(math.sin(i*math.pi/5)*(.026 if i%2==0 else .014),0,math.cos(i*math.pi/5)*(.026 if i%2==0 else .014)) for i in range(10)]; k.add('star',st+[(0,-.007,0)],[(i,(i+1)%10,10) for i in range(10)],g,smooth=False); bone_parent(e,p,'spine_03')
def sit(p,at=(.38,.25,.475),lean=-12,feet=True):
    place(p,at,rot(x=lean))
    if feet:
        for s_,x in(('l',.47),('r',.27)): p.leg_ik(s_,(x,-.46,.37),pole=(.15 if s_=='l' else -.1,-.4,1)); 
def look(p,yaw=0,pitch=0,roll=0,eyes=(0,0)):
    "head: +yaw looks to his left, +pitch looks down (world-ish, on top of the torso)"
    turn(p,'neck_01',x=pitch*.4,y=roll*.4,z=yaw*.4); turn(p,'head',x=pitch*.6,y=roll*.6,z=yaw*.6)
    for e in('eye_l','eye_r'): turn(p,e,x=eyes[1],z=eyes[0])
    p.solve()
BUILT={}
def setup(cop=False,copcar=False,shoes=True,man=True):
    B=BUILT; B['car']=car.build(COL); B['car']['w2L'].hide_render=True; B['env']=env.build(COL)
    if man:
        m=B['man']=make_man(shoes=shoes); m.arm.parent=B['car']['root']; hidehands(m); B['blobs']=[blob(m,'l'),blob(m,'r')]
        B['nl']=nd.Noodles(seed=1); B['nr']=nd.Noodles(seed=2); B['ol']=nd.make_obj(B['nl'],'spagL',COL); B['or']=nd.make_obj(B['nr'],'spagR',COL)
        for o in(B['ol'],B['or']): o.parent=B['car']['root']
    if cop: c=B['cop']=make_cop(); hat(c); badge(c)
    if copcar: B['cc']=car.build(COL,'cop',pm('polblack',(.015,.016,.02),.3,0,1),True); B['cc']['root'].location=(0,7.5,0)
    return B
def fill(loc,at,e,size=.6,col=(1,.9,.8)):
    l=bpy.data.lights.new('fill','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('fill',l); COL.objects.link(o); o.location=loc; o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; o.visible_transmission=False; return o
def cam(loc,at,lens,f=2.8,foc=None,roll=0):
    o=S.camera
    if not o: o=bpy.data.objects.new('c',bpy.data.cameras.new('c')); COL.objects.link(o); S.camera=o
    o.location=loc; q=(V(at)-V(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q@Quaternion((0,0,1),math.radians(roll))).to_euler(); c=o.data; c.lens=lens; c.clip_start=.01; c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(V(foc or at)-V(loc)).length
SWN=np.array([0,math.sin(math.radians(64)),math.cos(math.radians(64))]); SWR=np.array([[1,0,0],[0,.4384,-.8988],[0,.8988,.4384]]).T
SWR=np.array(Matrix.Rotation(math.radians(-64),3,'X')); SWC=np.array([.38,-.13,.86])
def ccar(wheel=True):
    c=[nd.box((0,-.60,.76),(.74,.235,.17)),nd.box((.38,.27,.36),(.25,.26,.085)),nd.box((-.38,.27,.36),(.25,.26,.085)),nd.box((.38,.60,.72),(.24,.07,.31)),nd.box((.79,.1,.6),(.05,1,.33)),nd.plane(.275),nd.box((0,-.15,.34),(.09,.27,.08))]
    if wheel: c+=[nd.torus(SWC,SWR,.185,.0145),nd.cap((.38,-.13,.85),(.38,-.4,.72),.045),nd.cap(SWC-SWR[:,0]*.18,SWC+SWR[:,0]*.18,.011),nd.box(SWC,(.075,.055,.02),SWR)]
    return c
def cbody(p,legs=True,torso=True):
    g=p.pos; c=[]
    if legs:
        for s_ in 'lr': c+=[nd.cap(g('thigh_'+s_),g('calf_'+s_),.075),nd.cap(g('calf_'+s_),g('foot_'+s_),.05)]
    if torso: c+=[nd.cap(g('pelvis'),g('spine_03'),.125)]
    return c
SH={}
def curlax(p,f,side):
    h=lambda n:V(p.head[BN.index(n+'_'+side)]); d=(h('middle_02')-h('middle_01')).normalized(); l=(h('index_01')-h('pinky_01')).normalized(); n=d.cross(l).normalized(); th=h('thumb_03')-h('index_01')
    if n.dot(th)<0: n=-n
    if f=='thumb': d=(h('thumb_03')-h('thumb_02')).normalized(); return d.cross((n*.5-l).normalized()).normalized()
    return d.cross(n).normalized()
def fingers(p,curl,sides='lr'):
    for sd in sides:
        for i,f in enumerate(('index','middle','ring','pinky','thumb')):
            c=curl(i,sd) if callable(curl) else curl; ax=curlax(p,f,sd)
            for k in(1,2,3): p.q[f'{f}_0{k}_{sd}']=Quaternion(ax,math.radians(c*((.95,1.1,.8)[k-1] if f!='thumb' else (.05,.25,.5)[k-1])))
def shot(n,**setupkw):
    def d(f): SH[f.__name__]=(n,setupkw,f); return f
    return d
# each shot returns pose(t), cols(t), camera(t) and optional extra(t)
STAND=lambda p,x,y,z=-90: place(p,(x,y,.94),rot(z=z))
def standing(p,x,y,z=-90,bend=0):
    q=rot(z=z); pel=V(p.head[BN.index('pelvis')]-p.head[0]); place(p,(x,y,pel.z+.005),q)
    
@shot(80)
def s01(B):
    m=B['man']
    def pose(t):
        standing(m,1.27,.06); a=K(t,(0,0),(14,0),(34,1),(80,1)); r=K(t,(0,(1.12,.25,1.22)),(12,(1.12,.25,1.22)),(32,(.96,.21,1.02)),(44,(.92,.25,.97)),(56,(1.03,.27,1.04)),(68,(.92,.22,.99)),(80,(1.02,.27,1.02)))
        turn(m,'spine_02',x=4+20*a); m.solve(); m.arm_ik('r',V(r),(.3,.8,-1)); m.arm_ik('l',V((1.02,-.15,K(t,(0,1.30),(20,1.16),(80,1.14))+.008*wob(t))),(.3,-.8,-1)); look(m,yaw=-6,pitch=K(t,(0,26),(16,24),(34,34),(80,36)),eyes=(0,6)); m.f=dict(browInnerUp=.35,mouthFrownLeft=.25,mouthFrownRight=.25,eyeBlinkLeft=blink(t,18,60),eyeBlinkRight=blink(t,18,60))
    cols=lambda t:[nd.box((.79,.2,.6),(.045,2,.34)),nd.cap((.872,.17,.81),(.872,.31,.81),.0105),nd.plane(0)]+[nd.cap(m.pos('pelvis'),m.pos('spine_03'),.13)]
    return pose,cols,lambda t:cam((K(t,(0,2.35),(80,1.95)),-3.7,1.34),(.98,.15,1.08),50,2.8,foc=(1.1,.1,1.2)),None
@shot(72)
def s02(B):
    m=B['man']; fill((1.5,-1.3,1.3),(.92,.2,.9),14,.6,(1,.86,.7))
    def pose(t):
        standing(m,1.27,.06); turn(m,'spine_01',x=10); turn(m,'spine_02',x=16); m.solve()
        r=K(t,(0,(1.00,.17,1.09)),(13,(.905,.17,1.00)),(20,(.90,.23,.975)),(32,(1.04,.27,1.03)),(42,(.90,.16,1.00)),(51,(.895,.24,.965)),(66,(1.06,.27,1.01)),(72,(1.06,.27,1.01)))
        m.arm_ik('r',V(r),(.3,.8,-.6)); m.arm_ik('l',V((1.45,-.38,1.35)),(.3,-.8,-1)); look(m,pitch=36)
    cols=lambda t:[nd.box((.79,.2,.6),(.045,2,.34)),nd.cap((.872,.17,.81),(.872,.31,.81),.0105),nd.plane(0)]
    return pose,cols,lambda t:cam((K(t,(0,1.06),(72,1.00)),-.50,.98),(.91,.23,.83),48,3.5,foc=(.90,.20,.83)),None
@shot(60)
def s03(B):
    m=B['man']; fill((-.6,-1.6,2.3),(1.27,.06,1.5),45,1.0,(1,.86,.7))
    def pose(t):
        standing(m,1.27,.06); turn(m,'spine_02',x=4); m.solve(); m.arm_ik('r',V((.98,.22,1.44+.004*wob(t))),(.2,.8,-1)); m.arm_ik('l',V((1.0,-.12,1.43+.004*wob(t,1))),(.2,-.8,-1))
        a=K(t,(0,0),(26,0),(36,1),(60,1)); look(m,yaw=-42*a+K(t,(0,-8),(10,-8),(16,8),(26,8),(36,0),(60,0)),pitch=26-10*a,eyes=(-10*a,8-3*a)); u=K(t,(34,0),(42,1),(60,1)); m.f=dict(browInnerUp=.4*(1-a),browOuterUpLeft=.6*u,browOuterUpRight=.25*u,mouthFrownLeft=.3,mouthFrownRight=.3,mouthPressLeft=.5*u,mouthPressRight=.5*u,eyeBlinkLeft=blink(t,8,31,50),eyeBlinkRight=blink(t,8,31,50))
    cols=lambda t:[nd.cap(m.pos('pelvis'),m.pos('neck_01'),.13)]
    return pose,cols,lambda t:cam((K(t,(0,.02),(60,.10)),-.50,1.66),(1.23,.06,1.56),46,2.8,foc=(1.2,.03,1.62)),None
@shot(84)
def s04(B):
    m=B['man']; Q=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_quaternion()
    def pose(t):
        x=K(t,(0,1.10),(16,1.00),(26,1.02),(44,.80),(54,.82),(84,.52)); w=math.sin(t*.75); place(m,(x,.80+.012*w,1.105+.01*math.sin(t*1.5)),Quaternion((1,0,0),math.radians(6*w))@Q)
        turn(m,'spine_01',x=8,z=5*w); turn(m,'spine_02',x=12); turn(m,'spine_03',x=8); a=26*math.sin(t*.55); b=26*math.sin(t*.55+2.6)
        turn(m,'thigh_l',x=-14+a*.75,y=-5); turn(m,'calf_l',x=26+a*.9); turn(m,'thigh_r',x=-14+b*.75,y=5); turn(m,'calf_r',x=26+b*.9); turn(m,'foot_l',x=22+a*.5); turn(m,'foot_r',x=22+b*.5); turn(m,'neck_01',x=20); turn(m,'upperarm_l',x=-120); turn(m,'upperarm_r',x=-120); m.solve()
    return pose,lambda t:[nd.box((0,1.03,.38),(.68,.23,.1))],lambda t:cam((3.35,K(t,(0,3.0),(84,2.65)),1.22),(.95,.72,.96),42,2.8,foc=(1.1,.8,1.05)),None
@shot(76,shoes=False)
def s05(B):
    m=B['man']; fill((0,-.1,1.33),(0,.5,1.0),2.2,.5)
    def pose(t):
        w=math.sin(t*.42); y=K(t,(0,1.42),(20,1.26),(28,1.28),(48,1.06),(56,1.08),(76,.90)); place(m,(.03*w,y,1.10+.008*math.sin(t*.84)),rot(z=5*w)@rot(x=84)); turn(m,'spine_02',x=-6,z=-5*w); turn(m,'spine_03',x=-8,z=-5*w)
        turn(m,'thigh_l',x=5+8*w); turn(m,'thigh_r',x=5-8*w); turn(m,'calf_l',x=30); turn(m,'calf_r',x=30); look(m,yaw=5*w,pitch=-58,roll=6*w,eyes=(0,-8)); h=m.pos('spine_03')
        m.arm_ik('l',V((.245,h.y-.36-.05*w,1.085)),(1,.3,.1)); m.arm_ik('r',V((-.245,h.y-.36+.05*w,1.085)),(-1,.3,.1)); m.f=dict(mouthPressLeft=.9,mouthPressRight=.9,browDownLeft=.6,browDownRight=.6,eyeSquintLeft=.3+.3*abs(w),eyeSquintRight=.3+.3*abs(w),cheekSquintLeft=.4,cheekSquintRight=.4,eyeBlinkLeft=blink(t,24,60),eyeBlinkRight=blink(t,24,60))
    c=ccar()+[nd.box((-.38,.60,.72),(.24,.07,.31))]+[nd.box((x,.69,1.09),(.135,.042,.075)) for x in(.38,-.38)]
    return pose,lambda t:c,lambda t:cam((.10,K(t,(0,-.50),(76,-.56)),1.17),(0,.6,1.09),27,2.8,foc=(0,m.pos('head').y-.1,1.12)),None
KEYCAM=lambda t,n,z=0:cam((-.25+.03*t/n,-.10,.87+z),(.170,-.275,.755+z*.3),40,3.5,foc=(.155,-.27,.72))
KEYC=[nd.cap((.155,-.32,.72),(.155,-.262,.72),.014),nd.box((.155,-.29,.72),(.003,.02,.016)),nd.cap((.155,-.36,.72),(.155,-.325,.72),.027)]
@shot(66,shoes=False)
def s06(B):
    m=B['man']; fill((-.2,.25,1.25),(.15,-.3,.7),6,.35)
    def pose(t):
        sit(m,at=(.36,.20,.475),lean=9); turn(m,'spine_01',x=8); turn(m,'spine_02',x=14); m.solve(); m.arm_ik('l',V((.60,-.05,.70)),(1,.3,-.5)); r=K(t,(0,(.22,-.08,.95)),(12,(.18,-.235,.90)),(20,(.145,-.25,.865)),(28,(.21,-.22,.885)),(36,(.13,-.25,.86)),(44,(.20,-.22,.88)),(52,(.155,-.25,.87)),(66,(.22,-.06,.96))); m.arm_ik('r',V(r),(.1,.6,1)); look(m,yaw=-15,pitch=30)
    def ex(t): B['car']['key'].children[-1].rotation_euler=(0,.3*math.sin(t*.6),0)
    return pose,lambda t:ccar()+KEYC,lambda t:KEYCAM(t,66),ex
@shot(72,shoes=False)
def s07(B):
    m=B['man']; fill((-.2,.25,1.25),(.15,-.3,.7),6,.35)
    def pose(t):
        sit(m,(.38,.33,.49),-24); tw=K(t,(0,0),(38,0),(48,1),(72,1)); vib=K(t,(50,0),(53,1),(72,.5))*.0015*math.sin(t*2.7)
        a=K(t,(0,(.20,.10,.50)),(10,(.19,.05,.60)),(24,(.150,-.055,.665)),(30,(.150,-.075,.672)),(72,(.150,-.075,.672))); m.leg_ik('r',V(a)+V((0,0,vib)),(-.35,-.2,1)); world(m,'foot_r',rot(y=38*tw)@rot(x=K(t,(0,-5),(20,-32),(72,-34)))); c=K(t,(0,0),(18,-30),(30,12),(72,16))+4*wob(t,0,1.4)*(1-tw); turn(m,'ball_r',x=c); m.solve()
        m.arm_ik('l',V((.60,.10,.72)),(1,.4,-.4)); m.arm_ik('r',V((-.02,.32,.62)),(-1,.4,-.4)); look(m,yaw=-10,pitch=40)
    def ex(t): B['car']['key'].rotation_euler=(0,math.radians(K(t,(0,0),(38,0),(48,42),(50,50),(56,38),(72,38))),0)
    return pose,lambda t:ccar(),lambda t:KEYCAM(t,72,.02),ex
def drive(B,n,v=8.5,weave=1):
    e=B['env']; e.location=(0,0,0)
    for f in range(-1,n+3):
        e.location=(-.75*0+weave*.35*math.sin(f/24*1.7)-.9,-30+f/24*v,0); e.rotation_euler=(0,0,weave*math.radians(2.2)*math.cos(f/24*1.7)); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
def wheelturn(B,a): B['car']['steer'].rotation_euler=(Matrix.Rotation(math.radians(-64),3,'X')@Matrix.Rotation(math.radians(a),3,'Z')).to_euler()
@shot(84,shoes=False)
def s08(B):
    m=B['man']; drive(B,84); fill((.35,-.35,1.36),(.38,.2,1.0),4,.3)
    W=lambda t:22*math.sin(t/24*1.7+.5)
    def pose(t):
        sit(m); j=.003*math.sin(t*1.9)*math.sin(t*.7)
        def h(s,ph): 
            u=(t+ph)%42; return K(u,(0,(s*.15,-.05,1.13)),(9,(s*.13,-.10,1.085)),(18,(s*.18,-.075,1.03)),(28,(s*.24,-.02,.99)),(41,(s*.15,-.05,1.13)))
        for sd,s,ph in(('l',1,0),('r',-1,21)): a=h(s,ph); m.arm_ik(sd,V((.38+a[0],a[1],a[2]+j)),(s,.2,-.7))
        look(m,yaw=4*wob(t,1),pitch=K(t,(0,16),(30,20),(44,4),(60,18),(84,16)),eyes=(3*wob(t,2),2)); m.f=dict(browInnerUp=.7,mouthFrownLeft=.5,mouthFrownRight=.5,eyeWideLeft=.3,eyeWideRight=.3,jawOpen=.06,eyeBlinkLeft=blink(t,20,58),eyeBlinkRight=blink(t,20,58))
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,.02),(84,.12)),-1.50,1.36),(.36,.1,1.05),46,2.8,foc=(.38,.0,1.1)),lambda t:wheelturn(B,W(t))
_w=np.abs(FACE['w_uw_07']).sum(1)
def mouth_off(p): i=_w>_w.max()*.55; return V(conv(p.P[i]).mean(0)-p.head[BN.index('head')])
VIS=[(0,'aa_02',.0),(3,'aa_02',.55),(6,'mouthPressLeft',.3),(9,'ow_08',.35),(12,'aa_02',.4),(15,'ey_eh_uh_04',.3),(19,'aa_02',.75),(23,'aa_02',.35),(25,'ey_eh_uh_04',.3),(28,'aa_02',0)]
def talk(f,t,vis):
    for (a,n,v),(b,n2,v2) in zip(vis,vis[1:]):
        if a<=t<b: u=(t-a)/(b-a); f[n]=f.get(n,0)+v*(1-u); f[n2]=f.get(n2,0)+v2*u
@shot(110,shoes=False)
def s09(B):
    m=B['man']; MOUTH=mouth_off(m); print('mouth',MOUTH); drive(B,110); fill((-.1,-.1,1.36),(.38,.1,1.0),1.5,.3)
    st=lambda t:K(t,(0,0),(78,0),(110,1))*16*math.sin((t-78)/24*3.2)
    def pose(t):
        a=K(t,(50,0),(70,1),(110,1)); tilt=st(t); sit(m,lean=-10+18*a); turn(m,'spine_01',x=9*a); turn(m,'spine_02',x=9*a); turn(m,'spine_03',x=6*a); m.solve(); 
        for sd,s in(('l',1),('r',-1)): m.arm_ik(sd,V((.38+s*(.27+.03*a),-.02+.06*a,.93-.08*a+.004*wob(t,s))),(s,.3,-.6))
        look(m,yaw=K(t,(0,-3),(8,-3),(14,0),(50,0),(70,0)),pitch=K(t,(0,24),(8,24),(14,4),(48,6),(70,-14),(110,-14)),roll=-tilt*.8*a,eyes=(0,K(t,(0,8),(12,0),(48,2),(66,-12),(110,-14))))
        j=K(t,(46,0),(58,1.05),(67,1.0),(72,.42),(110,.40)); m.f=dict(jawOpen=j,browDownLeft=.7*K(t,(8,0),(16,1)),browDownRight=.7*K(t,(8,0),(16,1)),browInnerUp=K(t,(0,.6),(12,0)),eyeWideLeft=.5*a,eyeWideRight=.5*a,cheekSquintLeft=.6*a,cheekSquintRight=.6*a,eyeBlinkLeft=blink(t,11,90),eyeBlinkRight=blink(t,11,90)); talk(m.f,t-18,VIS)
        # bring the open mouth exactly onto the rim
        if a>0:
            q=m.gG[BN.index('head')]; mouth=m.pos('head')+q@MOUTH; want=V((.38,-.215,1.047)); d=(want-mouth)*a; m.root=(m.root[0]+V((d.x,d.y,d.z*.9)),m.root[1]); m.solve()
            for s_,x in(('l',.47),('r',.27)): m.leg_ik(s_,(x,-.46,.37),pole=(.15 if s_=='l' else -.1,-.4,1))
            for sd,s in(('l',1),('r',-1)): m.arm_ik(sd,V((.38+s*(.27+.03*a),-.02+.06*a,.93-.08*a+.004*wob(t,s))),(s,.3,-.6))
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,-.20),(50,-.14),(72,.08),(110,.12)),K(t,(0,-.44),(50,-.44),(72,-.50)),K(t,(0,1.17),(50,1.17),(72,1.12))),K(t,(0,(.38,.05,1.10)),(50,(.38,.05,1.10)),(72,(.38,-.10,1.05)),(110,(.38,-.10,1.05))),30,2.8,foc=tuple(m.pos('head')+V((0,-.09,.03)))),lambda t:wheelturn(B,st(t))
@shot(76,copcar=True,shoes=False)
def s10(B):
    m=B['man']
    def pose(t):
        sit(m,lean=8); [turn(m,b,x=9) for b in('spine_01','spine_02','spine_03')]; m.solve(); look(m,pitch=-10); m.arm_ik('l',V((.64,.06,.88)),(1,.3,-.6)); m.arm_ik('r',V((.12,.06,.88)),(-1,.3,-.6)); m.f=dict(jawOpen=.4)
    def pos(t): y=13-t/24*6.2; return (.95+.75*math.sin(y*.42),y,math.atan(.75*.42*math.cos(y*.42))*.55)
    def ex(t):
        x,y,a=pos(t); r=B['car']['root']; r.location=(x,y,0); r.rotation_euler=(0,0,a); x,y,a=pos(t-30); c=B['cc']['root']; c.location=(2.1,y,0)
        for C in('car','cc'):
            for w in B[C]['wheels']: w.rotation_euler=(-(B[C]['root'].location.y)/.31*-1,0,0)
        on=int(t/4)%2
        for i in(0,1): bsdf(B['cc']['lb%d'%i].data.materials[0]).inputs['Emission Strength'].default_value=22 if on==i else .4
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((4.9,K(t,(0,-9.3),(76,-12.0)),1.15),(1.2,B['car']['root'].location.y+1.8,.85),K(t,(0,62),(76,34)),4,foc=tuple(B['car']['root'].location)),ex
def copwin(c,t,near=0,nod=0):
    q=rot(z=-90); pel=V(c.head[BN.index('pelvis')]-c.head[0]); place(c,(1.58,.10,pel.z-.03),q); [turn(c,b,x=a) for b,a in(('spine_01',36),('spine_02',24),('spine_03',14))]; c.solve(); c.arm_ik('l',V((1.02,-.24,1.02)),(1,-.6,-.4)); c.arm_ik('r',V((1.36,.40,.97)),(1,.8,-.2)); look(c,pitch=-80+nod,yaw=0,roll=0)
    fingers(c,14)
def lapman(m,t,yaw=0,pitch=8,lift=0):
    sit(m); m.arm_ik('l',V((.50,-.02,.70+lift)),(1,.4,-.4)); m.arm_ik('r',V((.26,-.02,.70+lift)),(-1,.4,-.4)); look(m,yaw=yaw,pitch=pitch)
COPV=[(0,'aa_02',0),(4,'aa_02',.45),(8,'ey_eh_uh_04',.3),(12,'ey_eh_uh_04',.4),(16,'w_uw_07',.3),(20,'aa_02',.3),(24,'ey_eh_uh_04',.4),(28,'aa_02',.35),(32,'w_uw_07',.45),(36,'aa_02',.1),(39,'ey_eh_uh_04',.5),(43,'w_uw_07',.45),(47,'aa_02',.3),(52,'aa_02',0)]
def flash(B,t):
    on=int(t/4)%2
    for i in(0,1): bsdf(B['cc']['lb%d'%i].data.materials[0]).inputs['Emission Strength'].default_value=22 if on==i else .4
@shot(92,cop=True,copcar=True,shoes=False)
def s11(B):
    m,c=B['man'],B['cop']; B['car']['w1L'].hide_render=True; fill((.3,-.2,1.36),(1.05,.05,1.2),9,.35); B['cc']['root'].location=(.2,7.2,0)
    def pose(t):
        lapman(m,t,yaw=K(t,(0,20),(12,52),(92,54)),pitch=2); m.f=dict(browInnerUp=.6,mouthFrownLeft=.3,mouthFrownRight=.3); copwin(c,t,nod=K(t,(0,0),(14,0),(20,3),(40,-2),(66,2),(92,0))); c.f=dict(eyeBlinkLeft=blink(t,10,72),eyeBlinkRight=blink(t,10,72),mouthFrownLeft=.3,mouthFrownRight=.3,browDownLeft=.35,browDownRight=.35); talk(c.f,t-15,COPV)
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,-.30),(92,-.24)),-.12,1.13),(1.05,.09,1.20),40,2.4,foc=tuple(c.pos('head')+V((-.09,0,.03)))),lambda t:flash(B,t)
@shot(34,shoes=False)
def s12(B):
    m=B['man']; fill((0,.35,1.3),(-.4,-.3,.75),7,.4)
    return (lambda t:lapman(m,t)),lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,-.02),(34,-.08)),.36,1.08),(-.36,-.36,.75),45,2.8),None
@shot(40,shoes=False)
def s13(B):
    m=B['man']; fill((.2,-.1,1.34),(.38,.0,.7),2,.4)
    return (lambda t:lapman(m,t,pitch=30,lift=K(t,(0,.26),(40,.30))+.004*wob(t,0,2))),lambda t:ccar()+cbody(m),lambda t:cam((.24,-.50,1.25),(.38,-.03,.96),K(t,(0,40),(40,44)),2.8,foc=(.38,-.02,.98)),None
@shot(100,cop=True,copcar=False,shoes=False)
def s14(B):
    m,c=B['man'],B['cop']; B['car']['w1L'].hide_render=True; fill((.2,-.45,1.33),(.38,.1,1.1),2.4,.3)
    def pose(t):
        y=K(t,(0,0),(26,0),(36,1),(92,1),(100,.8)); sh=y*(.5+.5*math.sin(t*2.3))
        sit(m,lean=-12+K(t,(20,0),(27,-5),(36,6),(100,3))); up=K(t,(0,0),(8,0),(18,.7),(28,.7),(38,1),(100,1)); j=.006*y*math.sin(t*2.9)
        for sd,s in(('l',1),('r',-1)): m.arm_ik(sd,V((.38+s*(.12+.06*up),-.02-.05*up,.72+.33*up+j*s)),(s*.4,.2,-1))
        look(m,yaw=K(t,(0,-34),(8,-34),(16,0),(100,0))+1.5*sh,pitch=K(t,(0,14),(8,14),(16,20),(24,18),(27,24),(36,-14),(100,-10)),roll=2*y*math.sin(t*1.7),eyes=(0,K(t,(0,6),(26,8),(36,0)))); a=K(t,(14,0),(26,.35),(27,.3),(36,1),(100,1))
        m.f=dict(jawOpen=1.15*y+.08*sh,aa_02=.45*y,browDownLeft=.8*y,browDownRight=.8*y,browInnerUp=.9*(1-y)*K(t,(0,.5),(14,1)),eyeSquintLeft=.35*y,eyeSquintRight=.35*y,cheekSquintLeft=.6*y,cheekSquintRight=.6*y,mouthFrownLeft=.4*(1-y),mouthFrownRight=.4*(1-y),eyeWideLeft=.7*(1-y)*K(t,(8,0),(16,1)),eyeWideRight=.7*(1-y)*K(t,(8,0),(16,1)),eyeBlinkLeft=blink(t,12),eyeBlinkRight=blink(t,12)); copwin(c,t); c.f=dict(mouthFrownLeft=.3,mouthFrownRight=.3,eyeBlinkLeft=blink(t,70),eyeBlinkRight=blink(t,70))
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,.14),(100,.26))+.0015*math.sin(t*2.1),K(t,(0,-.52),(26,-.50),(100,-.36)),1.17),(.38,.08,1.10),28,2.4,foc=tuple(m.pos('head')+V((0,-.09,.05)))),None
@shot(34,cop=True,shoes=False)
def s15(B):
    m,c=B['man'],B['cop']; B['car']['w1L'].hide_render=True; fill((.55,-.2,1.36),(1.05,.05,1.2),8,.3)
    def pose(t): lapman(m,t,yaw=0,lift=.3); copwin(c,t); c.f=dict(mouthFrownLeft=.35,mouthFrownRight=.35,browDownLeft=.3,browDownRight=.3,browOuterUpLeft=K(t,(12,0),(20,.9)),eyeBlinkLeft=blink(t,9),eyeBlinkRight=blink(t,9))
    return pose,lambda t:ccar(),lambda t:cam((.42,-.02-.0*t,1.20),(1.08,.09,1.215),K(t,(0,50),(34,53)),2.4,foc=tuple(c.pos('head')+V((-.09,0,.03)))),None
@shot(84,shoes=False)
def s16(B):
    m=B['man']; fill((.2,-.35,1.36),(.38,-.05,1.0),2.4,.35)
    DROP=20; B['drop']=(DROP,DROP+5)
    def pose(t):
        sit(m,lean=-14); q=K(t,(0,1),(18,1),(30,0)); 
        for sd,s,d in(('l',1,0),('r',-1,5)): p=K(t-d,(23,0),(29,1.12),(34,.94),(39,1)); m.scale['hand_'+sd]=max(.02,p); m.arm_ik(sd,V((.38+s*.15,-.08,1.07+.006*q*math.sin(t*2.7+s)+K(t-d,(30,0),(35,.02),(44,0)))),(s*.35,.25,-1))
        fingers(m,lambda i,s_:K(t,(24,60),(39,5))+30*(.5-.5*math.cos(max(0,t-50)*.36-i*.8))*K(t,(48,0),(54,1),(74,1),(84,.3))); look(m,pitch=26); m.solve()
        for sd in 'lr':
            G=m.gG[BN.index('lowerarm_'+sd)]; m.G['hand_'+sd]=G@rot(x=0)
        m.solve(); m.f=dict(jawOpen=.5,browInnerUp=1)
        for i,sd in enumerate('lr'):
            z=1-K(t,(DROP+5*i,0),(DROP+5*i+9,1)); B['blobs'][i].scale=(max(.001,z),)*3; B['blobs'][i].hide_render=z<.02
    return pose,lambda t:ccar()+cbody(m),lambda t:cam((K(t,(0,.20),(84,.28)),-.50,1.27),(.38,-.04,1.06),K(t,(0,29),(84,33)),4.5,foc=(.38,-.13,1.12)),lambda t:hidehands(m,t<23)
YESV=[(0,'aa_02',0),(3,'ey_eh_uh_04',.6),(7,'ey_eh_uh_04',1.0),(11,'ey_eh_uh_04',.6),(15,'y_iy_ih_ix_06',.5),(20,'aa_02',0)]
@shot(84,cop=True,shoes=False)
def s17(B):
    m,c=B['man'],B['cop']; B['car']['w1L'].hide_render=True; hidehands(m,False); [setattr(o,'hide_render',True) for o in(*B['blobs'],B['ol'],B['or'])]; fill((.3,-.35,1.36),(.38,.1,1.1),2.0,.3); fill((.6,-.3,1.34),(1.1,.1,1.2),2.6,.25)
    def pose(t):
        u=K(t,(0,0),(14,0),(20,1.08),(26,.95),(32,1),(84,1)); pump=.03*math.sin(max(0,t-26)*.8)*K(t,(26,0),(30,1),(50,0)); sit(m,lean=-12-2*u)
        for sd,s in(('l',1),('r',-1)): m.arm_ik(sd,V((.38+s*(.17+(.13 if s<0 else .07)*u),-.10+.08*u,1.0+.10*u+pump)),(s*.8,.3,-1))
        fingers(m,lambda i,sd:K(t,(0,10),(12,42),(19,-6),(26,3),(84,3))+15*(.5-.5*math.cos(max(0,t-30)*.38-i*.8))*K(t,(30,0),(36,1),(84,1))); look(m,yaw=K(t,(0,-4),(50,0),(60,40),(84,40)),pitch=K(t,(0,24),(12,24),(20,-6),(50,-2),(84,2)))
        m.f=dict(browInnerUp=K(t,(0,.8),(16,.2)),mouthSmileLeft=K(t,(0,.3),(16,.6),(34,1),(84,1)),mouthSmileRight=K(t,(0,.3),(16,.6),(34,1),(84,1)),cheekSquintLeft=.6,cheekSquintRight=.6,eyeWideLeft=.4*(1-u),eyeWideRight=.4*(1-u),eyeBlinkLeft=blink(t,10,55),eyeBlinkRight=blink(t,10,55)); talk(m.f,t-16,YESV); m.f['jawOpen']=K(t,(16,0),(23,.5),(33,.1),(84,.05))
        copwin(c,t); look(c,pitch=-80,yaw=0); c.f=dict(mouthFrownLeft=.3,mouthFrownRight=.3,eyeBlinkLeft=blink(t,44,70),eyeBlinkRight=blink(t,44,70))
    return pose,lambda t:[],lambda t:cam((K(t,(0,.10),(84,.02)),-.52,1.17),(K(t,(0,.42),(50,.44),(84,.56)),.08,1.10),25,4,foc=tuple(m.pos('head')+V((0,-.09,.05)))),None
ORDER=['s01','s02','s03','s04','s05','s06','s07','s08','s09','s10','s11','s12','s13','s14','s15','s16','s17']
def main(name,frames=None,res=(960,540),spp=6,out=None):
    n,kw,fn=SH[name]; t0=time.time(); B=setup(**kw); pose,cols,cm,ex=fn(B); m=B['man']; H={'l':[],'r':[]}
    frames=frames if frames is not None else range(n); last=max(frames)
    for i,(sd,N_) in enumerate((('l',B['nl']),('r',B['nr']))):
        pose(0); m.solve(); N_.init(frame_of(m,sd))
    if name!='s17':
        for t in list(range(-22,0))+list(range(last+1)):
            pose(max(0,t)); m.solve(); c=cols(max(0,t))
            for i,(sd,N_) in enumerate((('l',B['nl']),('r',B['nr']))):
                dr='drop' in B and t>=B['drop'][i]; N_.step(None if dr else frame_of(m,sd),c); 
                if t>=0: H[sd].append(N_.hist[-1])
    print(name,'sim',round(time.time()-t0,1),flush=True)
    R=S.render; R.engine='CYCLES'; C=S.cycles; C.samples=spp; C.use_denoising=True; C.denoising_prefilter='FAST'; C.max_bounces=5; C.diffuse_bounces=2; C.glossy_bounces=2; C.transmission_bounces=2; C.transparent_max_bounces=8; C.caustics_reflective=C.caustics_refractive=False; C.use_adaptive_sampling=False; C.sample_clamp_indirect=3; C.use_light_tree=False; C.max_bounces=4; R.use_persistent_data=True; R.threads_mode='FIXED'; R.threads=int(os.environ.get('NT','4'))
    R.resolution_x,R.resolution_y=res; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.25 if name in('s01','s02','s03','s04','s10') else .75
    R.image_settings.file_format='JPEG'; R.image_settings.quality=96; out=out or os.path.expanduser('~/w/out'); os.makedirs(out,exist_ok=True); S.render.fps=24
    if name in('s08','s09'): R.use_motion_blur=True; R.motion_blur_shutter=.4
    for f in frames:
        p=f'{out}/{name}_{f:04d}.jpg'
        if os.path.exists(p) and 'test' not in out: continue
        if time.time()>float(os.environ.get('STOP','inf')): break
        t=time.time(); S.frame_set(f); pose(f); apply(m)
        if 'cop' in B: apply(B['cop'])
        for sd,o,N_ in(('l',B['ol'],B['nl']),('r',B['or'],B['nr'])):
            if H[sd]: nd.set_obj(o,H[sd][f],N_.rad)
        if ex: ex(f)
        cm(f); C.seed=f; R.filepath=p; bpy.ops.render.render(write_still=True); print(name,f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='test':
        nm=sys.argv[2]; n=SH[nm][0]; fr=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [int(n*.12),int(n*.5),int(n*.88)]; main(nm,fr,(480,270),6,'/tmp/test')
    else: main(sys.argv[1],range(*map(int,sys.argv[2].split(':'))) if len(sys.argv)>2 else None)
