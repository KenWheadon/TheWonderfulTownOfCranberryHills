# Mr. Finley goes to work. Scenes and shots; flames and smoke are added afterwards by fx.py from the anchors saved here.
import os,sys,time;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from world import *
station();train();KT=Kart()
exec(open('~/w/burn.py').read().split('BURN=burnable()')[0].split('def burnable')[0]) if 0 else None
FN=None
def mk(name,g,age,race,items,skin,mus=.5,wt=.5,**k):
    it={'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'teeth_front':{},'tongue01':{}};it.update(items);return Actor(name,dict(gender=g,age=age,muscle=mus,weight=wt,race=dict(caucasian=race[0],african=race[1],asian=race[2])),items=it,skin=skin+'.jpg',**k).init()
FN,BO,DA=people()
EX={}
EX['kit']=KIT=mk('kit',0,.52,(.35,.15,.5),{'female_casualsuit01':dict(rough=.85,tex=grayt('female_casualsuit01.jpg',(1.0,.93,.82))),'eyebrow006':{},'ponytail01':dict(tint=(.55,.36,.25),rough=.45),'shoes02':dict(rough=.4)},'skin_young_caucasian_female')
EX['suit']=mk('suit',1,.62,(.1,.9,0),{'male_elegantsuit01':dict(rough=.85,tint=(.9,.86,.78),gain=2.2),'eyebrow001':{},'short04':dict(tint=(.2,.18,.17),rough=.6),'shoes01':dict(rough=.3)},'skin_middleage_african_male')
EX['old']=mk('old',1,.86,(1,0,0),{'male_casualsuit04':dict(rough=.9,tex=grayt('male_casualsuit04.jpg',(.80,.70,.56))),'eyebrow003':dict(tint=(.8,.8,.8)),'fedora01':dict(rough=.9,tint=(.7,.62,.5)),'shoes01':dict(rough=.4)},'skin_old_caucasian_male',mus=.35)
EX['blue']=mk('blue',0,.55,(.1,.9,0),{'female_casualsuit02':dict(rough=.85,tint=(.75,.82,.88)),'eyebrow006':{},'afro01':dict(tint=(.35,.28,.24),rough=.7),'shoes02':dict(rough=.4)},'skin_young_african_female')
EX['big']=mk('big',1,.58,(1,0,0),{'male_casualsuit05':dict(rough=.9,tint=(.72,.74,.70)),'eyebrow001':{},'short01':dict(tint=(.6,.42,.28),rough=.5),'shoes01':dict(rough=.4)},'skin_middleage_caucasian_male',mus=.55,wt=.92)
EX['work']=mk('work',1,.6,(.2,0,.8),{'male_worksuit01':dict(rough=.9,tint=(.85,.82,.72)),'eyebrow001':{},'short03':dict(tint=(.3,.26,.24),rough=.5),'shoes03':dict(rough=.6)},'skin_middleage_asian_male',mus=.7)
EX['lady']=mk('lady',0,.7,(1,0,0),{'female_elegantsuit01':dict(rough=.85,tint=(.62,.70,.72)),'eyebrow006':{},'bob01':dict(tint=(.75,.62,.45),rough=.45),'shoes02':dict(rough=.3)},'skin_middleage_caucasian_female')
EX['dave']=DA;EX['boss']=BO
for o in FN.objs.values():o.pass_index=1
for o in FN.fh.all:o.pass_index=1
exec(open('~/w/burn.py').read())
for c in CG:
    for o in c.ob:o.pass_index=4
BURN(1)
# ---- lights
def area(n,loc,d,sx_,sy_,e,col=(1,.88,.72)):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,'AREA'));sc().objects.link(l);l.data.shape='RECTANGLE';l.data.size=sx_;l.data.size_y=sy_;l.data.energy=e;l.data.color=col;l.location=loc;l.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;l.visible_glossy=False;return l
CONL=[area('c%d'%i,(0,y,3.2),(0,.0,-1),5,3.2,130) for i,y in enumerate((4,10))]
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));sc().objects.link(sun);sun.data.energy=5.5;sun.data.color=(1,.66,.36);sun.data.angle=.012;sun.rotation_euler=Vector((-.22,-1,-.30)).to_track_quat('-Z','Y').to_euler();CONL.append(sun)
ESCL=[area('e%d'%i,(0,y,(3.4 if y>-2 else 3.4-(-2-y)*TAN)-.25),(0,-.45,-1),4.5,2.2,75) for i,y in enumerate((-2.2,-6,-10))]
PLAL=[area('p%d'%i,(-.8,y,PZ+3.4),(0,0,-1),6,5,150) for i,y in enumerate((-15,-24,-33,-42))]
TRL=[area('t%d'%i,(4.92,y,PZ+2.28),(0,0,-1),.5,7,60,(1,.93,.80)) for i,y in enumerate((-19,-28,-37,-46))]
w=bpy.data.worlds.new('w');sc();bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.88,.76,1);WB=w.node_tree.nodes['Background'].inputs[1]
def plight(n,r):l=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));sc().objects.link(l);l.data.energy=0;l.data.shadow_soft_size=r;l.data.color=(1,.42,.11);l.visible_camera=False;return l
FL_=[plight('fl%d'%i,r) for i,r in enumerate((.14,.10,.10,.05))]
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,K=None,roll=.6):
    """world camera, or mounted on the kart when K is given (loc, tgt, focus in kart space)"""
    up=Vector((0,0,1))
    if K is not None:
        up=(up*(1-roll)+(K.to_3x3()@up)*roll).normalized();loc,tgt=K@Vector(loc),K@Vector(tgt);focus=K@Vector(focus) if focus else None
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),math.sin(t*39+1),math.cos(t*53)))*.012*shake
    z=(loc-tgt).normalized();x=up.cross(z).normalized();y=z.cross(x);M=Matrix((x,y,z)).transposed().to_4x4();M.translation=loc;CAM.matrix_world=M;d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=120;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
# ---- crowd: people baked once per pose, then placed as rigid copies
BK={};POOL=[];PN_=[0]
def pose_(a,key):
    n=key.rstrip('0123456789');i=int(key[len(n):] or 0);f={}
    if n=='fly':
        q=i/8*2*math.pi;a.put(0,0,lean=-8,look=(0,-14));s=math.sin
        for k,g in(('l',1),('r',-1)):
            a.reach(k,(.55*g+.10*s(q+g),-.18+.22*s(q+g*1.3),a.pz+.62+.18*s(q*1+g*2)),pole=(g,.6,.2),hand=(.7*g,-.3,.8));a.curl(k,8);a.rot('thigh_'+k,x=-32+30*s(q+g*1.57),y=-20*g);a.rot('calf_'+k,x=40+26*s(q+g))
        f=dict(jawOpen=.75,browInnerUp=.8,eyeWideLeft=.8,eyeWideRight=.8)
    elif n=='walk':
        q=i/12*2*math.pi;a.put(0,0,lean=2);s=math.sin
        for k,g in(('l',1),('r',-1)):a.rot('thigh_'+k,x=-24*s(q+(0 if g>0 else math.pi)));a.rot('calf_'+k,x=8+26*max(0,s(q+1.6+(0 if g>0 else math.pi))));a.reach(k,(.27*g,-.05+.20*s(q+(0 if g>0 else math.pi)),a.pz+.02),pole=(g,.9,0),hand=(0,-.4,-1));a.curl(k,20)
    elif n=='phone':a.put(0,0,lean=4,look=(0,26));a.sides();a.reach('r',(-.10,-.32,a.pz+.36),pole=(-1,.4,-.8),hand=(.4,-.8,.4));a.curl('r',30)
    elif n=='sit':a.put(0,0,sit=True,lean=4,look=(0,10));[a.reach(k,(.12*g,-.36,a.pz+.06),pole=(g,.5,-.3),hand=(-.3*g,-1,-.2)) for k,g in(('l',1),('r',-1))]
    elif n=='up':      # sitting on the floor, dazed
        a.put(0,0,z=.12-a.pz,lean=14,look=(0,14))
        for k,g in(('l',1),('r',-1)):a.rot('thigh_'+k,x=-84,y=-12*g);a.rot('calf_'+k,x=14);a.reach(k,(.30*g,.16,a.pz-.05),pole=(g,.8,.2),hand=(.3*g,.3,-1))
        a.reach('r',(-.12,-.10,a.head['head'].z+.05-.10),pole=(-1,-.2,-.3),hand=(.5,.3,.8));f=dict(browDownLeft=.5,browDownRight=.5,eyeSquintLeft=.6,eyeSquintRight=.6,mouthFrownLeft=.5,mouthFrownRight=.5)
    elif n=='lean':a.put(0,0,lean=-14,look=(0,10));a.sides();f=dict(browInnerUp=.6,mouthPressLeft=.4,mouthPressRight=.4)
    elif n=='hang':a.put(0,0,lean=1,look=(-8,4));a.sides();a.reach('r',(-.26,-.12,a.pz+.95),pole=(-1,.3,-.4),hand=(0,-.1,1));a.curl('r',50)
    elif n=='shock':
        a.put(0,0,lean=-6,look=(0,2));f=dict(jawOpen=.5,browInnerUp=.9,eyeWideLeft=.9,eyeWideRight=.9)
        for k,g in(('l',1),('r',-1)):a.reach(k,(.28*g,-.30,a.pz+.42),pole=(g,.5,-.7),hand=(.2*g,-.3,1));a.curl(k,6)
    else:a.put(0,0,lean=1,look=(((i*37)%50)-25,(i*13)%9));a.sides()
    a.apply(f)
def bake(who,key):
    if (who,key) not in BK:
        a=EX[who];pose_(a,key);hid=[(o,o.hide_viewport,o.hide_render) for o in a.objs.values()]
        dg=bpy.context.evaluated_depsgraph_get();dg.update();r=[]
        for o in a.objs.values():
            e=o.evaluated_get(dg);m=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=False,depsgraph=dg);m.transform(a.arm.matrix_world);r.append(m)
        if key.startswith('fly') or key.startswith('stand') or 1:
            for m in r:
                if not m.materials:print('nomat',who)
        BK[who,key]=r
    return BK[who,key]
def place(who,key,M):
    for me in bake(who,key):
        if PN_[0]>=len(POOL):o=bpy.data.objects.new('inst',me);sc().objects.link(o);POOL.append(o)
        o=POOL[PN_[0]];PN_[0]+=1;o.data=me;o.matrix_world=M;o.hide_render=False
def stand(who,x,y,z,yaw,key='stand0'):place(who,key,Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z'))
C0=.95
def toss(who,tau,x,y,z,yaw,v,seed=0,spin=None,floor=None,ax=None,after=None):
    """rigid flight from a standing spot, tau seconds after the hit; lands flat and slides"""
    fl=z if floor is None else floor(y) if callable(floor) else floor;g=9.8;v=Vector(v);h=C0;R0=Matrix.Rotation(D2(yaw),3,'Z')
    T=(v.z+math.sqrt(max(.01,v.z**2+2*g*(z+C0-fl-.17))))/g;n=spin if spin is not None else (seed%2)
    ax=ax or Vector((0,0,1)).cross(Vector((v.x,v.y,0)));ax=Vector(ax).normalized();tot=math.pi/2+2*math.pi*n
    if tau<T:p=Vector((x+v.x*tau,y+v.y*tau,z+C0+v.z*tau-g*tau*tau/2));an=tot*tau/T;key='fly%d'%(int(tau*18+seed*3)%8)
    else:
        q=tau-T;e=(1-math.exp(-q*5))/5*.5;p=Vector((x+v.x*(T+e),y+v.y*(T+e),fl+.17+.12*abs(math.sin(min(q*9,math.pi)))*(q<.36)));an=tot;key='fly%d'%((int(T*18+seed*3)+int(4*e))%8)
        if after and q>after:stand(who,p.x,p.y,fl,yaw+40*seed,'up');return
    M=Matrix.Translation(p)@Matrix.Rotation(an,4,ax)@R0.to_4x4()@Matrix.Translation((0,0,-C0));place(who,key,M)
# small things that fly
PR={}
def props():
    lb=noise_mat('case',(.16,.085,.04),(.11,.055,.025),14,.5,.2,coat=.2);cw=mat('cupw',color=(.72,.70,.66),rough=.6);pa=mat('paper',color=(.75,.74,.70),rough=.8);ph=mat('phone',color=(.02,.02,.022),rough=.15,coat=1)
    PR['case']=[box('case%d'%i,-.20,.20,-.05,.05,-.14,.14,lb,.012) for i in range(5)];PR['cup']=[]
    for i in range(3):o=cyl('cup%d'%i,.028,-.055,.055,0,0,cw,20,.040);PR['cup'].append(o)
    PR['paper']=[quad('pap%d'%i,[(-.105,-.148,0),(.105,-.148,0),(.105,.148,0),(-.105,.148,0)],pa) for i in range(22)];cf=mat('coffee',color=(.06,.022,.006),rough=.08,coat=1);PR['drop']=[]
    q=random.Random(1)
    for i in range(16):bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q.uniform(.006,.022));o=bpy.context.object;o.data.materials.append(cf);bpy.ops.object.shade_smooth();PR['drop'].append(o)
    PR['butt']=[]
    for i in range(16):
        b=[];
        for src,m2 in((CG[0].f,Matrix.Identity(4)),(CG[0].p,Matrix.Translation((0,0,.026))@Matrix.Diagonal((1,1,.012,1)))):o=bpy.data.objects.new('bt',src.data);sc().objects.link(o);o.pass_index=4;b.append((o,m2))
        PR['butt'].append(b)
props()
def ball(o,tau,p,v,spin=9,fl=-99,seed=0,g=9.8):
    if tau<0:return
    q=Vector(p)+Vector(v)*tau;q.z=max(fl,q.z-g/2*tau*tau);ax=Vector((math.sin(seed*2.1),math.cos(seed*1.7),.4)).normalized();o.matrix_world=Matrix.Translation(q)@Matrix.Rotation(spin*(tau if q.z>fl else .7)+seed,4,ax);o.hide_render=False
def papers(tau,p,n=12,s=0,sp=1):
    q=random.Random(s)
    for i in range(n):
        v=Vector((q.uniform(-1.6,1.6),q.uniform(-2.2,1),q.uniform(1.2,3.4)))*sp;ph=q.uniform(0,6);dr=(1-math.exp(-2*tau))/2;o=PR['paper'][(s*5+i)%22]
        if tau>0:o.hide_render=False;o.matrix_world=Matrix.Translation(Vector(p)+Vector((v.x*dr+.1*math.sin(tau*5+ph),v.y*dr,v.z*dr-.45*tau*tau)))@Matrix.Rotation(tau*5+ph,4,Vector((math.sin(ph),math.cos(ph),.5)).normalized())
# ---- anchors
FXL=[]
def fx(kind,p,s=1,d=None,**k):FXL.append((kind,Vector(p),s,None if d is None else Vector(d),k))
SP_=[0,0,0]
def start(where,off=(0,0,0),fire=1):
    FXL.clear();PN_[0]=0
    for o in POOL:o.hide_render=True
    for l in PR.values():
        for o in l:
            for q in(o if isinstance(o,list) else[(o,0)]):q[0].hide_render=True
    for c in CG:c.off()
    for a in EX.values():a.show(False)
    FN.show(True);KT.show(True);steps(off)
    for n,L_ in dict(c=CONL,e=ESCL,p=PLAL,t=TRL).items():
        for l in L_:l.hide_render=n not in where
    tn='t' in where and 'p' not in where
    for o in W.tun+[W.tw,W.tw2]:o.hide_render=not tn
    for o in W.train:
        if o not in W.tun+[W.tw,W.tw2]:o.hide_render=where in('c','ce')
    WB.default_value=.16 if 'c' in where else .10;doors(0 if tn else 1)
def firelight(t,g=1):
    H=FN.fh.H;f=lambda s:1+.22*math.sin(t*17+s)+.16*math.sin(t*29.3+2.1*s)+.10*math.sin(t*47+s*3.3)
    for l,p,e,s in zip(FL_,((0,.10,.50),(.30,-.16,.20),(-.30,-.16,.20)),(26,4.5,4.5),(0,2,4)):l.location=H@Vector(p);l.data.energy=e*g*f(s);l.hide_render=False
# ---- the driver
def T3(x,y,z,yaw=0,pitch=0,roll=0):return Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y')
def road(x,y,t=0,back=False,bump=1,yaw=0,roll=0,dz=0):
    """kart matrix on the floor / escalator slope"""
    s=-1 if back else 1;zf,zr=line(y-.62*s),line(y+.60*s);on=0<(-(y))<L;p=math.degrees(math.atan2(zr-zf,1.22));j=.022*abs(math.sin(y*math.pi/SD))*on if bump else 0
    return T3(x,y,(zf+zr)/2+j+dz+.004*math.sin(t*61),yaw+(180 if back else 0),p+bump*on*1.6*math.sin(y*2*math.pi/SD),roll+.5*math.sin(t*37))
def ride(K,t,dist=0,steer=0,look=(0,0),say=None,off=0,lean=-9,hands='lr',jig=0,**k):
    """seat him in the kart. hands: which ones are on the wheel"""
    KT.at(K,dist,steer);FN.put(0,.235,0,z=.265-FN.pz,lean=lean+1.2*jig*math.sin(t*31),look=(look[0],look[1]+1.5*jig*math.sin(t*27)),twist=-steer*.25,legs=(-80,40))
    for q,g in(('l',1),('r',-1)):FN.rot('thigh_'+q,x=-80,y=-11*g);FN.rot('calf_'+q,x=36)
    M=K@FN.arm.matrix_world;FN.arm.matrix_world=M;FN.inv=M.inverted();FN.ri=FN.inv.to_3x3();K3=K.to_3x3();a=math.radians(steer*2.2)
    for q,g in(('l',1),('r',-1)):
        if q in hands:FN.hand(q,KT.rim((.15 if g>0 else math.pi-.15)+a)+K3@Vector((.012*g,.085,.035)),d=K3@Vector((-.12*g,-1,-.18)),curl=48,thumb=25,pole=(g*1.1,.35,-.7),tw=20*g)
    return lambda:FN.done(t,say,off,**k)
def gill(g):return FN.fh.H@Vector(surf(np.array(.56),np.array(.0 if g>0 else math.pi)).tolist())
def gills(s,v=1):
    R3=FN.fh.H.to_3x3()
    for g in(1,-1):fx('gill',gill(g),s,R3@Vector((g*.9,.75,.05)),v=v)
def mcig(i=0,L=.086,ash=1,smoke=1,off=(0,0),sp=0,sz=0,**k):
    H=FN.fh.H;R3=H.to_3x3();p=H@Vector((off[0],-.247,.148+off[1]));CG[i].at(p,R3@Vector((sp,-1,-.16+sz)),L,ash,**k)
    if smoke and k.get('lit',True):fx('smoke',CG[i].tip,smoke)
    return CG[i]
def hcig(i,g,ax,L=.086,smoke=1):
    a=Vector(ax).normalized();CG[i].at(Vector(g)-a*.018,a,L)
    if smoke:fx('smoke',CG[i].tip,smoke)
def burning(t,k=1,g=1):firelight(t,g);fx('fire',FN.fh.H@Vector((0,0,.15)),k)
def mouth(t,n=3,smoke=.8,a=.5,rate=.35):
    """n cigarettes in the lips, always burning down and being replaced"""
    for i in range(n):u=(t*rate+i/n)%1;mcig(i,L=.088-.050*u,ash=min(1,u*3)*.8,smoke=smoke,off=((i-(n-1)/2)*.0125,0),sp=(i-(n-1)/2)*.24)
    gills(a+.5*a*math.sin(t*7),1)
def hyper(t,n=5,per=.36,K=None,t0=0):
    """whole cigarettes vanish in a third of a second; the butts are spat out sideways"""
    e=0
    for i in range(n):
        q=(t-t0)/per+i/n;u=q%1;x=(i-(n-1)/2);b=max(0,min(1,(u-.12)/.75));mcig(i,L=.090-.060*b**.9,ash=.15,smoke=.6,off=(x*.0118,.004*math.cos(x)),sp=x*.20,el=1+2.2*(0<b<1));fx('glow',CG[i].tip,1.3*(0<b<1))
        for j in(0,1):       # spent ones
            k=int(q)-j
            if k<1:continue
            tau=(q-k)*per+0;H=FN.fh.H;sd=1 if (k+i)%2 else -1
            if tau<.42:
                p=H@(Vector((x*.012,-.26,.148))+Vector((sd*2.0,-.5+.3*x*.2,1.0+.2*x))*tau+Vector((0,0,-4.9*tau*tau)));M_=Matrix.Translation(p)@Matrix.Rotation(tau*30*sd+i,4,Vector((.4,.8,.3)).normalized())
                for o,m2 in PR['butt'][(i*3+j+k)%16]:o.matrix_world=M_@m2;o.hide_render=False
    v=.5+.5*math.sin((t-t0)/per*2*math.pi);gills(1.2+2.2*v,1.2+1.2*v);FL_[3].hide_render=False;FL_[3].location=FN.fh.H@Vector((0,-.36,.13));FL_[3].data.energy=1.2+1.2*v
PATH={};PPL={};HIT={}
def hits(n,dur):
    """when does the kart reach each person"""
    r=[]
    for p in PPL.get(n,[]):
        h=None
        for i in range(int(dur*96)):
            K=PATH[n](i/96);q=K.inverted()@Vector((p[1],p[2],K.translation.z))
            if abs(q.x)<.72 and -1.12<q.y<.2:h=i/96;break
        r.append(h)
    HIT[n]=r
def people_(n,t,floor=None,up=3.0,push=.75,side=1.5,extra=None,cut=None):
    P=PATH[n]
    for i,(p,h) in enumerate(zip(PPL[n],HIT[n])):
        who,x,y,yaw,key=p[:5];z=line(y) if floor is None else floor
        if len(p)>5:z=p[5]
        if h is None or t<h:
            if extra:x,y,z=extra(p,t,x,y,z)
            stand(who,x,y,z,yaw,key)
        else:
            a,b=P(max(0,h-1/48)),P(h+1/48);v=(b.translation-a.translation)*24;lx=(P(h).inverted()@Vector((x,y,z))).x;sd=(1 if lx>=0 else -1) if abs(lx)>.08 else (-1)**i;R=P(h).to_3x3();s_=R@Vector((sd*side*(.7+.5*((i*7)%5)/4),0,0));vv=Vector((v.x*push+s_.x,v.y*push+s_.y,up+.9*((i*3)%4)/3));
            toss(who,t-h,x,y,z,yaw,vv,i,floor=floor)
            if i%2==0 and i//2<5:ball(PR['case'][i//2],t-h,(x,y,z+.9),vv*.8+Vector((s_.x,0,1.2)),8,(floor if floor is not None else line(y-3))+.06,i)
            elif i%4==1:papers(t-h,(x,y,z+1.2),10,i)
# ================= shots
ALL=['suit','blue','old','kit','big','lady','work']
def spin_(t,v=6):return v*t
# 1 concourse, the calm before
def p_con(t):y=21-8.6*max(0,t-.75);return road(.9*math.sin((y-3)*.42),y,t,yaw=-22*math.cos((y-3)*.42)*.9)
PATH['con']=p_con;PPL['con']=[('suit',-.5,12.6,150,'phone'),('blue',.75,9.6,-10,'stand1'),('lady',-1.0,7.0,100,'phone'),('old',-3.0,9.0,40,'stand2'),('work',2.7,11.2,-60,'stand3'),('kit',.2,14.6,20,'phone'),('big',2.75,5.6,-120,'phone')]
def s_con(t):
    start('ce',(0,.5*t,-.5*t));K=p_con(t);ride(K,t,-8*t,6*math.sin(t*5),jig=1)();mouth(t);burning(t);people_('con',t,0);w_=(t*.85)%1;stand('dave',-1.9+.0*t,11.2-1.25*t,0,0,'walk%d'%int((t*1.0%1)*12))
    if t<.75 and 0:KT.show(False)
    cam((1.45-.05*t,2.0,.85),(-.05,10,1.25),27,focus=(0,7,1.2),fs=5,t=t,shake=1.2*ss(1.9,2.3,t))
def p_run(t):return road(.25*math.sin(t*3),14.6-5.4*t,t)
def CUb(t,K,**k):burning(t,1,.75)
def s_cu1(t):
    start('ce');K=p_run(t);d=ride(K,t,-6*t,5*math.sin(t*4),look=(12*math.sin(t*2.2)+6,2),say='o1',off=.35,jig=1,flare=.5,gaze=(8*math.sin(t*5),0));d();mouth(t,3,.8,.8);burning(t,1,.75);cam((.62,-1.35,1.18),(.02,.05,1.04),44,K=K,focus=(0,-.06,1.05),fs=3.4,t=t,shake=.5)
    stand('suit',1.6,7,0,100,'shock');stand('old',-1.8,5,0,-120,'shock');stand('lady',-1.7,11,0,-90,'shock')
def hyp(t,K,n,side=1,say=None,off=0,look=0,lens=64,per=.36,hands='lr',**k):
    d=ride(K,t,-6*t,4*math.sin(t*4),look=(look,3),say=say,off=off,open=.22,jig=1.6,flare=.6+.4*math.sin(t*2*math.pi/per),gaze=(7*math.sin(t*43),6*math.sin(t*37)),puff=.6,hands=hands,**k);return d
def s_hyp1(t):
    start('ce');K=p_run(t*.9);hyp(t,K,5)();hyper(t,5);burning(t,1.2,.7);cam((.52-.05*t,-1.02+.04*t,1.12),(.0,-.10,1.04),58,K=K,focus=(.0,-.2,1.05),fs=4.5,t=t,shake=.5)
def p_side(t):return road(.35*math.sin(t*2.4+.5),15.5-6.6*t,t,yaw=8*math.sin(t*2.4))
PATH['side']=p_side;PPL['side']=[('big',.2,12.2,30,'phone'),('kit',-.2,10.0,-60,'stand1'),('work',.4,7.8,10,'phone'),('blue',-.3,5.6,160,'stand2'),('suit',.3,3.6,-30,'phone')]
def s_side(t):
    start('ce',(0,.5*t,-.5*t));K=p_side(t);ride(K,t,-6.6*t,6*math.sin(t*6),look=(20,0),jig=1)();mouth(t,3,.9,.9);burning(t);people_('side',t,0,up=3.2);y=K.translation.y;cam((-3.0,max(y-2.2,1.9),.75),(.2,y-.75,.95),25,focus=(0,y-.3,.9),fs=5,t=t,shake=.5)
def p_edge(t):return road(0,6.2-5.4*t,t)
PATH['edge']=p_edge;PPL['edge']=[('lady',.35,2.4,180,'phone')]
def escfolk(t,L_,v=.5):
    for who,lane,k,yaw,key in L_:
        y,z=onstep(k,v*t if lane>=0 and lane!=-1.9 else -v*t);stand(who,lane+.25,y,z,yaw,key)
def s_edge(t):
    start('ce',(-.5*t,.5*t,.5*t));K=p_edge(t);ride(K,t,-5.4*t,0,jig=1)();mouth(t);burning(t);people_('edge',t,0);escfolk(t,[('suit',0,6,0,'stand1'),('big',0,11,0,'phone'),('old',1.9,5,0,'stand2'),('kit',-1.9,9,180,'phone')]);y=K.translation.y;cam((-.62,y+3.7,1.75),(.10,y-3.5,1.0),27,focus=(0,y,1),fs=5,t=t,shake=.4)
def p_esc(t):return road(.04*math.sin(t*9),.9-4.9*t,t)
PATH['escw']=p_esc;PPL['escw']=[(w_,.12*(-1)**i,*[onstep(k,0)[0]],0 if i!=2 else 150,ky,onstep(k,0)[1]) for i,(w_,k,ky) in enumerate([('suit',5,'phone'),('blue',9,'stand1'),('big',13,'phone'),('lady',17,'stand2'),('work',21,'phone')])]
def s_escw(t):
    start('ep',(-.5*t,.5*t,.5*t));K=p_esc(t);ride(K,t,-5*t,0,jig=2)();mouth(t);burning(t);people_('escw',t,up=2.6,push=.62,side=2.3);escfolk(t,[('old',1.9,14,0,'stand2'),('kit',-1.9,16,180,'phone')]);cam((.35,-L-4.1+.1*t,PZ+1.15),(0,-5.2-.5*t,PZ+3.5-.35*t),30,focus=(0,-6-1.2*t,-3),fs=5.6,t=t,shake=1.0*ss(1.6,2.2,t))
def s_cu2(t):
    start('ce',(-.5*t,.5*t,.5*t));K=road(0,-1.2-3.6*t,t);ride(K,t,-5*t,0,look=(4*math.sin(t*9),-14),say='o2',off=.25,jig=3,flare=.8,gaze=(0,8*math.sin(t*20)))();mouth(t,4,.8,1);burning(t,1,.75);cam((-.50,-1.32,1.20),(.0,.05,1.04),42,K=K,focus=(0,-.06,1.05),fs=3.6,t=t,shake=1.5,roll=.35)
CUPM=lambda g,d=(0,0,1):Matrix.Translation(Vector(g)+Vector((0,-.03,.0)))
def dave_up(t,x,y,z,yaw,say,off,look=(0,2),cup=True,**f):
    DA.show(True);DA.put(x,y,yaw,z=z-DA.floor,look=look,lean=1);DA.sides();R=Matrix.Rotation(D2(yaw),3,'Z');p=Vector((x,y,z))+R@Vector((-.13,-.33,1.14+.02*math.sin(t*1.7)));g=DA.hold('r',p,d=R@Vector((.55,-.8,.15)),curl=40,thumb=18,pole=(-1,.4,-.8));DA.apply(talkface(say,t,off,1.0,**f))
    if cup:o=PR['cup'][0];o.hide_render=False;o.matrix_world=Matrix.Translation(g+R@Vector((.0,-.035,.01)))
def s_dave1(t):
    start('ep',(-.5*t,.5*t,.5*t));y,z=onstep(14,.5*t);K=road(.05,y+8.6-4.0*t,t);ride(K,t,-5*t,0,jig=2)();mouth(t);burning(t);dave_up(t,-.18,y,z,0,'d1',.35,look=(28*ss(.05,.4,t),-3),browInnerUp=.15,mouthSmile=.12)
    cam((.62,y-1.55,z+1.42),(.08,y+.5,z+1.55),36,focus=(-.18,y-.1,z+1.55),fs=2.6,t=t,shake=.3)
def p_dhit(t):return road(0,-3.4-5.0*t,t)
PATH['dhit']=p_dhit;PPL['dhit']=[('dave',0,onstep(15,0)[0],0,'stand0',onstep(15,0)[1])]
def s_dhit(t):
    start('ep',(-.5*t,.5*t,.5*t));K=p_dhit(t);ride(K,t,-5*t,0,look=(0,-8),jig=2)();mouth(t);burning(t);people_('dhit',t,up=4.4,push=.55,side=.4);h=HIT['dhit'][0] or .3;y=PPL['dhit'][0][2];z=PPL['dhit'][0][5]
    for i,o in enumerate(PR['drop']):ball(o,t-h,(0,y-.3,z+1.2),(.5*math.sin(i*2.4),-3.2+.5*math.cos(i*1.9),3.2+.5*math.sin(i*5)),0)
    PR['cup'][0].hide_render=t<h;ball(PR['cup'][0],t-h,(0,y-.3,z+1.2),(.3,-2.6,3.6),10)
    if t<h:PR['cup'][0].hide_render=False;PR['cup'][0].matrix_world=Matrix.Translation((-.22,y-.25,z+1.0))
    yy=-6.5-1.2*t;cam((2.35,yy-2.6,line(yy)+1.75),(-.1,yy-.4,line(yy)+1.75),23,focus=(0,yy,line(yy)+1),fs=5,t=t,shake=.6*ss(h,h+.1,t))
JY=-L+.7
def p_jump(t):
    v=7.0;y=JY+1.0-v*t
    if y>JY:return road(0,y,t)
    q=(JY-y)/v;z=line(JY)+2.9*q-4.9*q*q;zf=PZ
    if z>zf+.0:return T3(.0-.25*q,y,z,-6*q,-12+38*q,7*math.sin(q*4))
    T=.0
    for i in range(200):
        if line(JY)+2.9*i*.005-4.9*(i*.005)**2<PZ and i>2:T=i*.005;break
    e=q-T;return T3(-.25*T-.5*e,y,PZ+.10*abs(math.sin(min(e*11,math.pi)))*(e<.28),-6*T-14*e,(-12+38*T)*math.exp(-14*e),7*math.exp(-6*e)*math.cos(e*20))
PATH['jump']=p_jump;PPL['jump']=[('old',-.35,-16.2,170,'stand1'),('work',.55,-15.0,190,'phone')]
def s_jump(t):
    start('ep',(-.5*t,.5*t,.5*t));K=p_jump(t);ride(K,t,-7*t,0,look=(0,0),jig=1.5,flare=1,open=.6)();mouth(t);burning(t,1.2);people_('jump',t,PZ,up=3.4);stand('lady',-2.3,-15.3,PZ,140,'shock');stand('suit',2.3,-14.6,PZ,-150,'shock');stand('kit',2.5,-17.8,PZ,-170,'phone')
    cam((-1.75,-18.0,PZ+.42),(-.05,-12.6-.9*t,PZ+1.35-.12*t),25,focus=(0,-13.5,PZ+1),fs=5.6,t=t,shake=1.8*math.exp(-abs(t-.95)*6))
def p_plat(t):return road(-.4+.5*math.sin(t*2.1),-16-6.4*t,t,yaw=9*math.cos(t*2.1))
PATH['plat']=p_plat;PPL['plat']=[(w_,-.4+.5*math.sin((s)*2.1)+o,-16-6.4*s-1.1,yw,ky) for w_,s,o,yw,ky in(('blue',.45,.35,90,'phone'),('big',.95,-.3,180,'stand1'),('old',1.4,.3,60,'stand2'),('lady',1.85,-.35,200,'phone'),('suit',2.3,.2,120,'phone'),('work',2.7,-.2,180,'stand3'))]
def s_plat(t):
    start('pt');K=p_plat(t);ride(K,t,-6.4*t,6*math.sin(t*4),look=(14*math.sin(t*3),0),say='o3',off=.3,jig=1.4,flare=.6)();mouth(t,3,.9,1);burning(t);people_('plat',t,PZ,up=3.3,push=.55);stand('kit',2.2,-24,PZ,-90,'shock');stand('dave',2.3,-33,PZ,-90,'phone');q=K.translation;cam((q.x+1.25,q.y-2.75,PZ+1.30),(q.x-.05,q.y+.0,PZ+.92),27,focus=(q.x,q.y+.1,PZ+1),fs=4.5,t=t,shake=.5)
def s_hyp2(t):
    start('pt');K=p_plat(t*.8+.4);d=hyp(t,K,3,hands='');K3=K.to_3x3();H0=K@Vector((0,-.09,1.05))
    for q,g,ph in(('l',1,0),('r',-1,.5)):
        u=(t/.30+ph)%1;b=.5-.5*math.cos(u*2*math.pi);tg=H0+K3@(Vector((.030*g,-.075,-.01))+Vector((.20*g,-.13,-.12))*(1-b));gp=FN.hold(q,tg,d=K3@Vector((-.55*g,.15,.80)),curl=26,thumb=14,tw=30*-g,pole=(g,.3,-.8));hcig(5 if g>0 else 6,gp,K3@Vector((.30*g,-.75,.25)),L=.055+.03*(1-b))
    d();hyper(t,3,.28);burning(t,.85,.7);cam((-.45,-1.22+.05*t,1.14),(.0,-.10,1.02),50,K=K,focus=(.0,-.2,1.05),fs=5,t=t,shake=.6)
def p_pins(t):return road(.1,-33.4-5.4*t,t)
PATH['pins']=p_pins;PPL['pins']=[(w_,.1+x,-39.2-r*.85,180,ky) for w_,x,r,ky in(('suit',0,0,'stand0'),('blue',-.42,1,'stand1'),('big',.42,1,'stand2'),('old',-.85,2,'phone'),('lady',0,2,'stand3'),('work',.85,2,'stand1'),('kit',-1.25,3,'stand2'),('boss',-.42,3,'stand0') if 0 else ('dave',-.42,3,'stand0'),('suit',.42,3,'phone'),('blue',1.25,3,'stand1'))]
def s_pins(t):
    start('pt');K=p_pins(t);ride(K,t,-5.4*t,0,jig=1)();mouth(t);burning(t)
    for i,p in enumerate(PPL['pins']):      # the outer pins go down too
        r=(-39.2-p[2])/.85;HIT['pins'][i]=HP+r*.13+.03*abs(p[1]-.1)
    people_('pins',t,PZ,up=3.0,push=.75,side=1.6);y=K.translation.y;cam((-.95,y+3.0-.25*t,PZ+2.25),(.15,y-3.6,PZ+.75),27,focus=(.1,y-2,PZ+1),fs=6,t=t,shake=1.2*ss(HP,HP+.05,t)*math.exp(-max(0,t-HP)*3))
def p_door(t):
    u=min(1,t/1.35);a,b,c,d=Vector((-.6,-15.2)),Vector((-.6,-22.2)),Vector((1.6,W.D0)),Vector((4.86,W.D0));e=u if u<.8 else u;e=1-(1-u)**1.6;f=lambda e:a*(1-e)**3+b*3*e*(1-e)**2+c*3*e*e*(1-e)+d*e**3;p=f(e);q=f(min(1,e+.01))-f(max(0,e-.01));yaw=math.degrees(math.atan2(q.x,-q.y)) if u<1 else 90;return T3(p.x,p.y,PZ+.004*math.sin(t*50),yaw,-3*math.exp(-abs(t-1.3)*12),7*math.sin(min(1,u*1.1)*math.pi))
PATH['door']=p_door;PPL['door']=[('big',2.35,W.D0+.15,-90,'phone'),('work',4.3,W.D0-.2,-90,'stand1')]
def s_door(t):
    start('pt');doors(1-ss(1.75,2.2,t));K=p_door(t);ride(K,t,-6*min(t,1.3),-14*math.sin(min(1,t/1.3)*math.pi),jig=1)();mouth(t);burning(t);people_('door',t,PZ,up=2.6,push=.28,side=1.9);stand('lady',5.9,W.D0-1.6,PZ,60,'hang');stand('suit',5.6,W.D0+1.9,PZ,120,'hang');stand('blue',4.4,W.D0+3.2,PZ,170,'phone')
    cam((-2.75+.1*t,W.D0+.9,PZ+1.50),(2.9,W.D0+.10,PZ+1.12),33,focus=(3.0,W.D0,PZ+1),fs=5,t=t,shake=.9*math.exp(-abs(t-1.3)*7))
KTR=lambda t:T3(4.90,W.D0-1.9,PZ+.006*math.sin(t*23),90,.3*math.sin(t*19),.7*math.sin(t*5.3))
def tunnel(t):
    for o in W.tun:o.location=(0,(t*17)%6+3,0)
def rider(t,sway=1):return 1.6*math.sin(t*5.3+.4)*sway
def folk_train(t,who):
    for w_,x,y,yaw,key,z in who:place(w_,key,T3(x,W.D0+y,PZ+z,yaw,0,rider(t)))
def s_tr1(t):
    start('t');tunnel(t);K=KTR(t);d=ride(K,t,0,0,look=(0,6-14*ss(1.55,2.0,t)),jig=.2,gaze=(0,10*ss(1.6,2.0,t)));d();mouth(t,5,1,.8);burning(t,.8);folk_train(t,[('suit',4.0,-3.55,150,'lean0',0),('lady',5.65,-3.9,200,'hang0',0),('old',4.15,-.15,30,'hang1',0),('blue',5.75,-.35,-30,'lean0',0),('big',4.05,-5.6,170,'phone0',0),('work',5.8,.95,-20,'phone0',0)])
    cam((4.72,W.D0+1.85-.10*t,PZ+1.38),(4.95,W.D0-2.2,PZ+1.12),25,focus=(4.9,W.D0-1.7,PZ+1.1),fs=5,t=t)
def s_kit1(t):
    start('t');tunnel(t);K=KTR(t+3.4);ride(K,t,0,0,look=(-40,8),jig=.2)();FN.show(False);KT.show(False);firelight(t,.55);KIT.show(True);x,y=5.42,W.D0-3.55;KIT.put(x,y,205,z=PZ-KIT.floor,look=(0,10),lean=-5);KIT.sides();KIT.hand('l',(x-.38,y+.05,PZ+1.62),d=(0,.1,1),curl=50);KIT.apply(talkface('k1',t,.35,.6,browInnerUp=.35));folk_train(t+3.4,[('big',4.2,-5.8,170,'phone0',0),('lady',5.75,-5.9,200,'hang0',0)])
    cam((4.62+.02*t,W.D0-1.75,PZ+1.36),(x-.02,y,PZ+1.46),44,focus=(x,y+.12,PZ+1.5),fs=2.8,t=t)
def s_f5(t):
    start('t');tunnel(t+2);K=KTR(t+5.3);ride(K,t,0,0,look=(-26*ss(0,.3,t)-6,6),say='o5',off=.35,jig=.2)();mouth(t,5,.9,1);burning(t,.9,.7);folk_train(t+5.3,[('blue',5.0,.0,0,'lean0',0),('old',4.15,.35,30,'hang1',0)]);cam((5.42,W.D0-3.12,PZ+1.22),(4.86,W.D0-1.88,PZ+1.06),42,focus=(4.95,W.D0-1.95,PZ+1.08),fs=3.2,t=t)
def p_ais(t):return T3(4.92+.10*math.sin(t*5),-25-6.2*t,PZ+.004*math.sin(t*61),4*math.cos(t*5),0,1.5*math.sin(t*9))
PATH['ais']=p_ais;PPL['ais']=[(w_,4.92+o,-25-6.2*s-1.1,yw,ky) for w_,s,o,yw,ky in(('suit',.42,.2,150,'phone'),('lady',.78,-.2,200,'stand1'),('big',1.15,.1,170,'phone'),('old',1.5,-.15,190,'stand2'),('blue',1.85,.2,160,'phone'))]
def s_ais(t):
    start('t');tunnel(t);K=p_ais(t);ride(K,t,-6*t,5*math.sin(t*6),look=(8*math.sin(t*5),0),say='o4',off=.2,jig=1.5,flare=.7)();mouth(t,4,.9,1);burning(t,.9);people_('ais',t,PZ,up=1.9,push=.5,side=.75)
    for i,y in enumerate((-29,-32.8,-36.6)):stand(['kit','work','dave'][i],6.0,y+.4,PZ-.02,-90,'sit')
    q=K.translation;cam((4.92+.22,q.y-2.75,PZ+2.12),(4.90,q.y-.15,PZ+.98),23,focus=(4.92,q.y,PZ+1),fs=5,t=t,shake=.5)
def p_stuck(t):return road(0,-5.6+.16*math.sin(t*2.3)+.05*math.sin(t*7),t,back=True)
DN=2.6
def stuckj(t):K=p_stuck(t);return K@T3(0,0,.012*abs(math.sin(t*31)),0,1.0*math.sin(t*33),.8*math.sin(t*23))
def s_stuck(t):
    start('ep',(-.5*t,DN*t,.5*t));K=stuckj(t);ride(K,t,-9*t,5*math.sin(t*6),jig=2,lean=2)();mouth(t,4,1,1.2);burning(t);escfolk(t,[('lady',1.9,9,0,'phone0'),('old',-1.9,18,180,'stand2')])
    fx('smoke',KT.K@KT.exh,1.6);cam((2.25-.05*t,-11.4+.12*t,PZ+3.15),(-.05,-5.9,line(-5.6)+.72),29,focus=(0,-5.6,line(-5.6)+.8),fs=5.6,t=t)
def s_cu3(t):
    start('ep',(-.5*t,DN*t,.5*t));K=stuckj(t+3);ride(K,t,-9*t,6*math.sin(t*7),look=(10*math.sin(t*4),4),say='o6',off=.2,jig=2.5,flare=.7,gaze=(6*math.sin(t*9),0))();mouth(t,4,.9,1);burning(t,1,.75);cam((.58,-1.34,1.20),(.02,.05,1.04),43,K=K,focus=(0,-.06,1.05),fs=3.5,t=t,shake=.7,roll=.4)
def s_dup(t):
    start('ep',(-1.15*t,DN*t,.5*t));K=stuckj(t+5.3);y0=-7.1;y=y0+1.15*t;q=onstep(int((-y0-SD/2)/SD),-1.15*t);yy,zz=q;ride(K,t,-9*t,3*math.sin(t*7),look=(8+30*ss(.3,.9,t)-0,2+4*math.sin(t*2)*0),jig=1.2)();mouth(t,4,.9,.9);burning(t,.9,.7);dave_up(t,-2.0,yy,zz,180,'d2',.55,look=(-46*ss(.2,.6,t),4),mouthSmile=.15)
    cam((2.15,-3.85,line(-5.6)+2.35),(-.62,-5.75,line(-5.6)+1.02),30,focus=(-.1,-5.7,line(-5.6)+1.2),fs=5,t=t,shake=.15)
def s_hyp3(t):
    start('ep',(-.5*t,DN*t,.5*t));K=stuckj(t+8);u=ss(.35,1.75,t);d=ride(K,t,-9*t,0,look=(0,4-8*u),open=.55,jig=2+2*u,flare=.6+.4*u,gaze=(9*math.sin(t*47),7*math.sin(t*41)),puff=1);d();k=0;b=np.clip((t-.3)/1.4,0,1)**1.3
    for r_,m,r in((0,1,0),(1,6,.0115),(2,12,.0225)):
        for j in range(m):a=2*math.pi*j/m+.2*r_;x,z=r*math.cos(a),r*.8*math.sin(a);mcig(k,L=.092-.062*b+.004*math.sin(k*2.3),ash=.1,smoke=.07 if k%3 else .2,off=(x,z),sp=x*13,sz=z*13,el=1+2.6*ss(.2,.5,t));fx('glow',CG[k].tip,.4+1.1*u);k+=1
    gills(.6+3*u,1+1.8*u);burning(t,.5+.3*u,.7);FL_[3].hide_render=False;FL_[3].location=FN.fh.H@Vector((0,-.38,.12));FL_[3].data.energy=1.6*u
    if 1.85<=t<2.0:fx('boom',FN.fh.H@Vector((0,0,.1)),1)
    cam((.40-.06*t,-1.14+.13*t,1.14),(.0,-.12,1.04),54,K=K,focus=(.0,-.26,1.05),fs=7,t=t,shake=.15+.35*u,roll=1)
def p_rkt(t):
    y=-L+.9+(8.2*max(0,t-.12)+4.0*max(0,t-.12)**2)
    if y<-.5:return road(0,y,t,back=True)
    q=(y+.5)/14;return T3(0,y,line(-.5)+6.6*q-4.9*q*q,180,-26+30*q,0)
def s_rkt(t):
    start('ce',(-.5*t,DN*t,.5*t));K=p_rkt(t);ride(K,t,-9*t,0,jig=2,flare=1,open=.7,lean=-14)();mouth(t);burning(t,1.5,1.3);R=K.to_3x3()
    for q in(0,.18):fx('burp',K@(KT.exh+Vector((.5*q,0,0))),1,R@Vector((-.1,1,.1)))
    escfolk(t,[('kit',1.9,8,0,'shock'),('big',-1.9,12,180,'shock')]);q=K.translation;y=min(q.y,1.6);cam((1.85,-1.9,line(-1.9)+2.25),(0,max(y,-7.8)+.3,line(max(y,-7.8))+.75+.5*ss(-1,1.6,y)),24,focus=(0,y,line(y)+.8),fs=6,t=t,shake=1.4*math.exp(-abs(y+1.9)*.8))
def p_top(t):
    y=-1.6+8.4*t;y0=-.4
    if y<y0:return road(0,y,t,back=True)
    q=(y-y0)/8.4;z0=line(y0);z=z0+4.3*q-4.9*q*q;T=.93
    if z>0 and q<T:return T3(0,y,z,180,-28+36*q,8*math.sin(q*3))
    e=q-.83;return T3(0,y0+8.4*.83+8.4*(1-math.exp(-1.7*e))/1.7,.09*abs(math.sin(min(e*11,math.pi)))*(e<.28),180+5*math.sin(e*5),0,5*math.exp(-6*e)*math.cos(e*20))
PATH['top']=p_top;PPL['top']=[('work',-.25,5.9,30,'phone')]
def s_top(t):
    start('ce',(-.5*t,DN*t,.5*t));K=p_top(t);ride(K,t,-9*t,0,jig=1,flare=1,open=.6*(t<1))();mouth(t);burning(t,1.2);people_('top',t,0,up=3.2,push=.5)
    stand('lady',-1.9,3.2,0,60,'shock');stand('old',2.2,4.2,0,-60,'shock');stand('suit',1.9,7.5,0,-30,'phone');q=K.translation;cam((-2.05,8.4,.45),(.0,1.0+1.8*t,1.55-.4*t),25,focus=(0,3,1),fs=5.6,t=t,shake=1.8*math.exp(-abs(t-1.05)*6))
KE=T3(0,6.9,0,180)
def bodies(t,s=0):
    for i,(w_,x,y,yw,ky) in enumerate([('work',-.9,3.6,40,'up'),('suit',1.5,2.6,-60,'up'),('blue',-1.9,1.2,100,'fly3'),('old',.5,.9,-20,'up'),('big',2.3,4.6,150,'fly1'),('lady',-2.4,4.6,70,'up')]):
        if ky=='up':stand(w_,x,y,0,yw,'up')
        else:place(w_,ky,Matrix.Translation((x,y,.17))@Matrix.Rotation(D2(yw),4,'Z')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Translation((0,0,-C0)))
def boss_(t,say=None,off=0,look=(0,14),**f):
    BO.show(True);BO.put(0,8.75,0,look=look,lean=2)
    for k,g in(('l',1),('r',-1)):BO.reach(k,(.07*g,-.24,BO.pz+.10),pole=(g,.7,-.3),hand=(-g,-.35,-.1));BO.curl(k,25)
    BO.apply(talkface(say,t,off,.4,**f))
def s_boss(t):
    start('ce');y=6.9-3.4*max(0,1-t/.45)**2;K=T3(0,y,0,180,2.6*math.exp(-abs(t-.42)*9)*(t>.2)-0,0);ride(K,t,-8*min(t,.45),0,look=(0,-10*ss(.4,.9,t)))();mouth(t,3,.9,.7);burning(t,.9);boss_(t,'b1',.85,browDown=.15);cam((-1.02,5.62+.03*t,1.42),(.10,8.5,1.28),33,focus=(0,8.6,1.45),fs=3.5,t=t,shake=.3*math.exp(-abs(t-.45)*8))
def s_f7(t):
    start('ce');ride(KE,t,0,0,look=(-3,-10+3*ss(1.9,2.3,t)),say='o7',off=.35)();mouth(t,3,.9,.8);burning(t,.95,.75);bodies(t);cam((.52,-1.42+.03*t,1.22),(-.02,.05,1.05),42,K=KE,focus=(0,-.06,1.05),fs=4.5,t=t)
def s_end(t):
    start('ce');j=1.0*ss(3.1,3.5,t);d=ride(KE@T3(0,0,.004*j*math.sin(t*60),0,.5*j*math.sin(t*41),0),t,0,0,look=(-3,-10),say='o8',off=1.35,jig=j,flare=.5*j,open=.25*j);d()
    if t<3.1:mouth(t,3,.9,.8)
    else:hyper(t,5,.24,t0=3.1)
    burning(t,1+.4*j);boss_(t,None,0,look=(26*ss(.5,1.0,t)*(1-ss(1.2,1.5,t)),14),browInnerUp=.5*ss(3.2,3.5,t),eyeWide=.4*ss(3.2,3.5,t));bodies(t);fx('smoke',KT.K@KT.exh,1+1.5*j)
    cam((-3.35+.10*t,9.35-.05*t,1.45),(.15,6.95,.95),25,focus=(0,7.2,1.1),fs=6,t=t)
SHOTS=[('con',2.9,s_con),('cu1',2.4,s_cu1),('hyp1',1.6,s_hyp1),('side',2.2,s_side),('edge',1.3,s_edge),('escw',2.7,s_escw),('cu2',1.7,s_cu2),('dave1',2.0,s_dave1),('dhit',1.5,s_dhit),('jump',1.6,s_jump),('plat',3.0,s_plat),('hyp2',1.7,s_hyp2),('pins',2.0,s_pins),('door',2.5,s_door),('tr1',3.4,s_tr1),('kit1',2.0,s_kit1),('f5',1.9,s_f5),('ais',2.1,s_ais),('stuck',2.9,s_stuck),('cu3',2.5,s_cu3),('dup',2.8,s_dup),('hyp3',2.1,s_hyp3),('rkt',1.4,s_rkt),('top',1.7,s_top),('boss',2.8,s_boss),('f7',2.6,s_f7),('end',4.3,s_end)]
ED=[];f0=0
for n,s,fn in SHOTS:
    k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
    if n in PATH:hits(n,s)
TOTAL=f0;HP=HIT['pins'][0]
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;v=s.view_layers[0];v.use_pass_z=True;v.use_pass_object_index=True
    i=r.image_settings;i.media_type='MULTI_LAYER_IMAGE';i.file_format='OPEN_EXR_MULTILAYER';i.color_depth='16';i.exr_codec='DWAA';r.threads_mode='FIXED';r.threads=threads
def anchors(p):
    M_=CAM.matrix_world.copy();I=M_.inverted();fpx=CAM.data.lens/36
    def pr(v):q=I@v;z=max(.05,-q.z);return [.5+q.x/z*fpx,.5*9/16-q.y/z*fpx,z]
    L=[]
    for k,q,s,d,o in FXL:
        a=pr(q);e=dict(k=k,p=a,s=float(s),m=fpx/a[2],**{x:float(y) for x,y in o.items()})
        if d is not None:b=pr(q+d*.05);e['d']=[(b[0]-a[0])/.05/e['m'],(b[1]-a[1])/.05/e['m']]
        L.append(e)
    h=FN.fh.H@Vector((0,0,.1));json.dump(dict(fx=L,fz=pr(h),cam=[list(r) for r in M_],f=fpx,head=list(h),kart=[list(r) for r in KT.K]),open(p,'w'))
TEST=len(sys.argv)>1 and sys.argv[1]=='test'
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time()
    for l in FL_:l.hide_render=True
    if TEST:fn((f-a-1)/FPS);PV=dict(cam=[list(r) for r in CAM.matrix_world],f=CAM.data.lens/36,kart=[list(r) for r in KT.K])
    fn((f-a)/FPS);anchors(out[:-4]+'.json')
    if TEST:j=json.load(open(out[:-4]+'.json'));j['prev']=PV;json.dump(j,open(out[:-4]+'.json','w'))
    s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(time.time()-t0,2),flush=True)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='test':
    json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'));json.dump(HIT,open('~/w/hits.json','w'));print('total',TOTAL,TOTAL/24,HIT)
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),int(os.environ.get('TH','4')))
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or ".5"}.exr')
