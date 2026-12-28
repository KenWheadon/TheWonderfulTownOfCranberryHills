from shots import *
import bath, dog
from bath import V as _V
def maskbelow(p,z):
    for o in [p.body,*p.objs.values()]:
        ix=[v.index for v in o.data.vertices if v.co.z<z]
        if not ix: continue
        g=o.vertex_groups.new(name='low'); g.add(ix,1,'REPLACE'); m=o.modifiers.new('low','MASK'); m.vertex_group='low'; m.invert_vertex_group=True; o.modifiers.move(len(o.modifiers)-1,0)
def make_woman():
    skin=mat_tex('skinW',TX+'skin_middleage_caucasian_female.jpg',.46,sss=.12,bump=.2,bscale=900)
    it=always('green'); it['eyebrow001']=mat_tex('browW',TX+'eyebrow001.webp',.7,alpha=True)
    it['toigo_blunt_bob']=mat_tex('hairW',TX+'toigo_blunt_bob.webp',.5,alpha=True,val=.9); it['toigo_basic_tucked_t-shirt']=mat_tex('tee',TX+'toigo_basic_tucked_t-shirt.jpg',.85,sat=0,tint=(.8,.79,.76),bump=.2,bscale=700)
    it['mindfront_kimono']=mat_tex('robe',TX+'mindfront_kimono.jpg',.95,sat=.35,val=1.0,tint=(.92,.97,.95),bump=1,bscale=700,sheen=.35)
    p=Person('Woman',dict(gender=0,age=.62,muscle=.45,weight=.55,race={'caucasian':1}),dict(noseSize=-.25,noseWidth=-.2,chinWidth=-.35,cheekbones=.4,lips=.55,eyeSize=.35,headWidth=-.1),skin,it); i=BN.index('pelvis'); maskbelow(p,p.head[i][2]-.02)
    o=p.objs['toigo_basic_tucked_t-shirt']; me=o.data; z0=p.head[BN.index('spine_01')][2]; ix=[v.index for v in me.vertices if abs(v.co.x)>.085 or v.co.y>0 or v.co.z<z0]
    zt=max(v.co.z for v in me.vertices)-.012; nr=[v.normal.copy() for v in me.vertices]
    for v,n_ in zip(me.vertices,nr): v.co-=n_*(.012*max(0,min(1,(zt-v.co.z)/.05))-.004*max(0,1-(zt-v.co.z)/.03))
    g=o.vertex_groups.new(name='side'); g.add(ix,1,'REPLACE'); m=o.modifiers.new('side','MASK'); m.vertex_group='side'; m.invert_vertex_group=True; o.modifiers.move(len(o.modifiers)-1,0); return p
def capobj(p):
    h=p.head[BN.index('head')]; Pp=conv(p.P[:13380]); top=Pp[:,2].max(); hd=Pp[Pp[:,2]>top-.13]; cy=(hd[:,1].min()+hd[:,1].max())/2; ry=(hd[:,1].max()-hd[:,1].min())/2; rx=hd[:,0].max()
    e=bpy.data.objects.new('cap',None); COL.objects.link(e); e.location=(0,cy+.012,top-.075); e.rotation_euler=(math.radians(-23),0,0); k=Kit(COL,e); r=np.random.default_rng(8); m=pm('capyel',(.80,.44,.02),.28,0,.35,noise=.35,nscale=45)
    for o in[p.objs['toigo_blunt_bob']]:
        Mi=Matrix.LocRotScale(e.location,e.rotation_euler,None).inverted(); g=o.vertex_groups.new(name='cap'); g.add([v.index for v in o.data.vertices if (Mi@v.co).z>-.004 or ((Mi@v.co).y<-.35*ry and abs((Mi@v.co).x)<.80*rx)],1,'REPLACE'); mo=o.modifiers.new('cap','MASK'); mo.vertex_group='cap'; mo.invert_vertex_group=True; o.modifiers.move(len(o.modifiers)-1,0)
        for v in o.data.vertices:
            q=Mi@v.co
            if q.z>-.05: k_=min(1,(q.z+.05)/.05); q2=V((q.x,q.y,0)); R_=((q.x/(rx-.002))**2+(q.y/(ry-.000))**2)**.5; f_=1+(min(1,1/max(R_,1e-3))-1)*k_; q=V((q.x*f_,q.y*f_,q.z)); v.co=Matrix.LocRotScale(e.location,e.rotation_euler,None)@q
    n=160; A=np.linspace(0,2*math.pi,n+1); T=np.linspace(-.42,math.pi/2,40)
    def fn(a,t):
        pu=.5+.5*math.cos(34*a+2*math.sin(3*a))
        if t<-.12: q=1.0+.09*(-.12-t)/.3*(1+.6*pu); z=-.012-(-.12-t)*.10
        else:
            u=(t+.12)/(math.pi/2+.12); b=u*2.05; q=1.0*math.cos(u*math.pi/2)**.8+.30*math.sin(min(math.pi,u*math.pi*1.15))**.8*(1-.5*u); q=q-.03*pu*max(0,1-u*2.2)*min(1,u*8); z=-.012+.105*math.sin(u*math.pi/2)**1.1+.004*math.sin(5*a+9*u)*math.sin(u*3.1)
        return (q*(rx+.006)*math.sin(a),q*(ry+.008)*math.cos(a),z)
    k.grid('capm',fn,A,T,m); bone_parent(e,p,'head'); return e
def make_anchor():
    skin=mat_tex('skinA',TX+'skin_middleage_african_male.jpg',.45,sss=.08,bump=.25,bscale=900)
    it=always('brown'); it['short02']=mat_tex('hairA',TX+'short02.webp',.45,alpha=True,sat=.2,val=.55); it['eyebrow009']=mat_tex('browA',TX+'eyebrow009.webp',.7,alpha=True,val=.5)
    it['male_elegantsuit01']=mat_tex('suit',TX+'male_elegantsuit01.jpg',.8,bump=.2,bscale=900,val=1.15)
    p=Person('Anchor',dict(gender=1,age=.68,muscle=.5,weight=.55,race={'african':1}),dict(chinWidth=.4,headWidth=.1),skin,it); maskbelow(p,p.head[BN.index('pelvis')][2]-.05); return p
class W3:
    "woman in her can: world placement, hop, reach"
    def __init__(s): s.bm=bath.beanmeshes(); s.can,s.pack=bath.can(COL,s.bm); s.p=make_woman(); s.cap=capobj(s.p); s.p.arm.parent=s.can; s.M=Matrix()
    def at(s,x,y,yaw,z=0,tx=0,ty=0):
        "yaw 0 faces camera(-y), -90 faces -x. tx/ty tilt forward/sideways in own frame, pivoting at the base"
        q=rot(z=yaw)@rot(x=tx,y=ty); s.M=Matrix.LocRotScale(V((x,y,z)),q,V((1,1,1))); s.can.location=(x,y,z); s.can.rotation_euler=q.to_euler(); s.yaw=yaw
    def body(s,lean=0,twist=0,side=0,dz=0):
        p=s.p; place(p,(0,0,.735+dz),rot()); turn(p,'spine_01',x=lean*.4,y=side*.4,z=twist*.3); turn(p,'spine_02',x=lean*.35,y=side*.35,z=twist*.35); turn(p,'spine_03',x=lean*.25,y=side*.25,z=twist*.35); p.solve()
    def L(s,w): return s.M.inverted()@V(w)
    def reach(s,sd,w,pole=None,local=False): s.p.arm_ik(sd,V(w) if local else s.L(w),pole or ((.7,.5,-1) if sd=='l' else (-.7,.5,-1)))
    def rest(s,j=0):
        s.reach('l',(.285,-.10+.01*j,.80+.01*j),(.8,.7,-.6),True); s.reach('r',(-.285,-.10-.01*j,.80-.01*j),(-.8,.7,-.6),True); fingers(s.p,18)
def render_setup(spp,res,nt=4):
    R=S.render; R.engine='CYCLES'; C=S.cycles; C.samples=spp; C.use_denoising=True; C.denoising_prefilter='FAST'; C.diffuse_bounces=2; C.glossy_bounces=2; C.transmission_bounces=2; C.transparent_max_bounces=8; C.caustics_reflective=C.caustics_refractive=False; C.use_adaptive_sampling=False; C.sample_clamp_indirect=3; C.use_light_tree=False; C.max_bounces=4; R.use_persistent_data=True; R.threads_mode='FIXED'; R.threads=nt
    R.resolution_x,R.resolution_y=res; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.6; R.image_settings.file_format='JPEG'; R.image_settings.quality=96; R.fps=24
