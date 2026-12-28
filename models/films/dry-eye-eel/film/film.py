import sys;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
import os,time
from PIL import Image
if os.environ.get('NOTEX'):Image.Image.save=lambda *a,**k:None   # parallel renders share the finished textures
from sets import *
OUT0=set(bpy.data.objects);G=build();lights()
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in('bin','binl','h1','h2','h3','fill'):bpy.data.objects.remove(o)
for i,o in enumerate(G.cars+[G.truck]):
    P=[(6.15,7.5),(6.15,-7.2),(6.15,-13.4),(6.15,14.5)]
    if i<4:o.location=(*P[i],0);o.rotation_euler=(0,0,math.pi)
    else:
        for c in o.children:c.hide_render=True
        o.hide_render=True
openbin(-2.5,-2.2);CO=Cone();bench(-2.0,3.2)
STREET=[o for o in bpy.data.objects if o not in OUT0 and not o.hide_render and o not in CO.ob]
SH=shop();E=Eel()
CS=Actor('cash',dict(gender=0,age=.55,muscle=.4,weight=.5,race=dict(caucasian=.25,african=0,asian=.75)),items={'female_casualsuit02':dict(rough=.85,tex=grayt('female_casualsuit02.jpg',(.72,.78,.74))),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'ponytail01':dict(tint=(.22,.18,.16),rough=.45),'shoes02':dict(rough=.4)},skin='skin_young_asian_female.jpg',skintint=(.80,.76,.72)).init()
FA=Fall(E.fh.fm,E.fh.crust);GU=Gummies(.02);BG=GU.bear('green',.05);BD=GU.bear('red',1.0)
gm=bpy.data.materials['gum_red'].copy();b_=gm.node_tree.nodes['Principled BSDF'];b_.inputs['Transmission Weight'].default_value=.45;b_.inputs['Subsurface Scale'].default_value=.22;b_.inputs['Emission Strength'].default_value=.03;b_.inputs['Base Color'].default_value=(.60,.008,.010,1);b_.inputs['Subsurface Weight'].default_value=.35;BD.material_slots[0].material=gm
DR=[];d_=mat('dback',color=(.05,.02,.014),rough=1);DR.append(box('dback',X0-9,X0+9,56,56.2,-6,6,d_))
for nm,en,loc,col,sz in(('dk',150,(X0-2.4,46.6,2.6),(1,.86,.66),1.4),('db',700,(X0+1.6,53.2,1.8),(1,.55,.25),1.2),('df',25,(X0+2.5,46,-.6),(1,.7,.5),2)):
    l=bpy.data.objects.new(nm,bpy.data.lights.new(nm,'AREA'));sc().objects.link(l);l.data.energy=en;l.data.size=sz;l.data.color=col;l.location=loc;l.rotation_euler=(Vector((X0,50,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;DR.append(l)
am=mat('amber',color=(.80,.27,.015),rough=.35,coat=.5,sss=.3)
for e_ in E.fh.eyes:e_['big'].data.materials.clear();e_['big'].data.materials.append(am)
ZT=box('ztab',-.0045,.0045,-.003,.001,-.026,0,mat('ztab',color=(.6,.58,.54),rough=.25,metal=1),.001)
RC=quad('rcpt',[(-.028,0,0),(.028,0,0),(.028,.012,-.13),(-.028,.012,-.13)],mat('rcpt',color=(.62,.60,.55),rough=.8))
SKY=bpy.context.scene.world.node_tree.nodes['Background'];SUN_=bpy.data.objects['sun']
Z0=.145
gz=lambda x:Z0 if x<0 else 0.
gs=gz
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=Vector(ank)-a;D=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=Vector(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.6,lift=.08,drop=.035,lean=2,look=(0,0),amp=1,arms=1,twist=5,run=0):
    """body at (x,y) moving along yaw after distance d; feet stay planted"""
    dx,dy=math.sin(D2(yaw)),-math.cos(D2(yaw));ph=math.sin(2*math.pi*(d/(2*L)+.25));bz=gs(x)-drop-.012*amp*math.cos(4*math.pi*d/(2*L))
    s.put(x,y,yaw,z=-s.floor+bz,lean=lean,look=look,twist=twist*ph*amp)
    for k,off,g in(('l',0,1),('r',.5,-1)):
        c=d/(2*L)+off;n=math.floor(c);u=c-n;D=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D+=2*L*q*q*(3-2*q);up=math.sin(math.pi*q);pt=32*math.sin(math.pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;D*=amp;up*=amp;wx=x+dx*D;an=s.head['foot_'+k];leg(s,k,(an.x,an.y-D,an.z+drop+gz(wx)-gs(x)+lift*up+.05*max(0,pt)/26*amp),pt)
    if arms:
        for k,g in(('l',1),('r',-1)):
            q=ph*g*amp
            if run:s.reach(k,(.27*g,-.05-.26*q,s.pz+.18+.10*q),pole=(g*.6,1,-.2),hand=(-.1*g,-.8,.35));s.curl(k,48)
            else:s.reach(k,(.31*g,-.05-.17*q*arms,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),math.sin(t*39),math.cos(t*53)))*.014*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs

def base(name,t,where='street',cone=None,cash=False,eel=True,bell=False):
    st,sh,dr=where=='street',where=='shop',where=='dream'
    for o in STREET:o.hide_render=not st
    for o in SH.ob:o.hide_render=not sh
    for o in DR:o.hide_render=not dr
    c=bpy.context.scene.cycles;c.use_fast_gi=st;c.fast_gi_method='REPLACE';c.ao_bounces_render=1
    BD.hide_render=not dr;SUN_.hide_render=dr;SKY.inputs[1].default_value=.0 if dr else .15
    BG.hide_render=ZT.hide_render=RC.hide_render=True;CO.at(*(cone or (0,0)),whole=not cone or cone_ok[0],on=bool(cone));CS.show(cash);E.show(eel);FA.at(t,[])
    for o in SH.bell:o.hide_render=not bell;o.matrix_world=Matrix.Translation(SH.bellp)
cone_ok=[True]
def stand(x,y,yaw,lean=0,look=0,z=Z0,arms=True,twist=0):
    E.put(x,y,yaw,z=-E.floor+z,lean=lean,twist=twist)
    if arms:E.sides()
sn=lambda t,a,b,f=5.2:(max(0,math.sin((t-a)*math.pi*f))**.7 if a<t<b else 0)
chew=lambda t,a,b,f=2.1:(.16*(.5-.5*math.cos((t-a)*2*math.pi*f)) if a<t<b else 0)
br=lambda t:.004*math.sin(t*1.9)
EX=-1.7
def eyew(i=0,k=1.):return (E.fh.H@Vector(((E.fh.eyes[i]['p'])*[k,1,1]).tolist()))
def s_wide(t):
    base('wide',t);d=.80*t;y=1.6-d;ph=2*math.pi*d/.62;walk(E,EX,y,0,d,L=.62,lift=.07,lean=3,arms=1);E.done(t,head=(.03+.02*math.sin(ph),.27+.008*math.sin(ph+1),.012*math.sin(ph/2)),yaw=8*math.sin(t*1.3),pitch=2)
    cam((1.9,-5.4+.10*t,1.10),(-1.55,-.1-.35*t,1.10),34,focus=(EX,y,1.5),fs=3.2,t=t)
def s_intro(t):
    base('intro',t);stand(EX,0,12);k='e1' if t<2.45 else 'e2';E.done(t,k,.5 if t<2.45 else 2.65,head=(.0,.27+br(t),0),yaw=4*math.sin(t*.7),pitch=1);p=E.fh.H@Vector((0,-.05,-.08))
    FA.at(t,[(.9,2.0,p,.07,7,.0045,'f'),(3.9,.7,p,.08,22,.0060,'f')]);cam((-1.12,-1.95+.05*t,1.97),(-1.665,-.12,1.90),56,focus=(EX-.02,-.27,1.98),fs=2.4,t=t)
def s_eye(t):
    base('eye',t);stand(EX,0,0);b=ss(1.55,1.85,t)-ss(2.05,2.45,t);E.done(t,head=(0,.27+br(t),0),lid=.42+.58*b,low=.18-.4*b,gaze=(8*ss(.6,.75,t)-14*ss(1.05,1.2,t),0));p=eyew(0,1.25)
    FA.at(t,[(1.62,.35,p+Vector((0,0,-.012)),.022,16,.0022,'c'),(2.1,.3,p,.02,8,.0022,'m')]);q=eyew(0);cam(q+Vector((.36-.012*t,-.19,.035)),q+Vector((0,-.008,-.004)),92,focus=q+Vector((.028,0,0)),fs=5.6,t=t*.3)
def s_suit(t):
    base('suit',t);u=ss(1.45,2.15,t);stand(EX,0,14,arms=False);E.reach('l',(.31,-.03,E.pz-.04),pole=(1,.9,0),hand=(.05,-.2,-1));E.curl('l',22);M=E.arm.matrix_world;zz=E.head['spine_03'].z;p=M@Vector((0,-.158+.022*u,zz-.03+.27*u));E.hold('r',p,d=(.75,.35,.25),tw=0,curl=46,pole=(-1,.2,-.5));E.done(t,'e4',.25,head=(-.01,.27+br(t),0),pitch=6*(1-u)+2);ZT.hide_render=False;ZT.matrix_world=Matrix.Translation(p+Vector((0,0,.008)))@Matrix.Rotation(D2(14),4,'Z')
    cam((-1.28,-1.66+.04*t,1.62),(-1.70,-.03,1.53),42,focus=(EX,-.15,1.42),fs=2.8,t=t)
def s_sniff(t):
    base('sniff',t);stand(EX,0,-38);a=ss(.25,.42,t);s=max(sn(t,.55,1.32),sn(t,2.75,3.3));E.done(t,'e5',1.55,head=(.0+.07*a+.012*s,.25+.06*a,0),pitch=10-24*a,yaw=-10*a+14*ss(.8,1.0,t)*a,sniff=s,lid=.62-.34*a)
    cam((-.72,-1.62+.03*t,1.95),(-1.86,-.16,2.02),50,focus=E.fh.H@Vector((.03,-.15,.02)),fs=2.4,t=t)
def s_track(t):
    base('track',t);d=.62*t;y=1.3-d;walk(E,EX,y,0,d,L=.42,lift=.07,drop=.20,lean=62,arms=0);q=math.sin(t*3.4)
    for k,g in(('l',1),('r',-1)):E.reach(k,(.33*g,.02,E.pz-.02),pole=(g*.4,1,.4),hand=(.1*g,.5,-.8));E.curl(k,25)
    c=E.pos('neck_01');s=sn(t,0,9,4.6);E.done(t,head=(.30+.02*s,-(c.z-(.145+E.floor-gz(-1)+0)+ -.0)+.215,.13*q),yaw=26*math.cos(t*3.4),pitch=20,sniff=s,lid=.30,stretch=.9) if False else E.done(t,head=(.34+.02*s,(Z0+.13)-(E.arm.matrix_world@c).z,.13*q),yaw=-24*q,pitch=14,sniff=s,lid=.30,stretch=1.0)
    m=E.fh.tip();FA.at(t,[(.3,2.5,E.arm.matrix_world@Vector((0,-.5,-.1)),.10,14,.005,'f')])
    cam((-.35,-1.75-d*1.0+1.15,.42),(EX+.05,y-.52,.58),26,focus=m,fs=3.2,t=t)
BINP=(-2.5,-2.2)
def s_bin(t):
    base('bin',t);u=ss(1.35,1.75,t);stand(-2.5,-1.62,0,lean=30-27*u,arms=False)
    for k,g in(('l',1),('r',-1)):E.hand(k,(-2.5+.25*g,-2.09+.03*u,1.02+.02),d=(-.25*g,-.8,-.5),curl=38,pole=(g,.8,-.2))
    c=E.arm.matrix_world@E.pos('neck_01');w=.03*math.sin(t*13)*(1-u);y0=-(BINP[1]-c.y);s=sn(t,0,1.3,4.6);E.done(t,'e6',2.15,head=(y0*(1-u)*.98+.02*u,(.72-c.z)*(1-u)+.27*u,w),pitch=78*(1-u)+2,yaw=40*w/.03*(1-u)+18*ss(1.9,2.1,t),sniff=s,lid=.42+.1*u);RC.hide_render=u<.02
    RC.matrix_world=E.fh.H@Matrix.Translation((.0,-.215,.052))@Matrix.Rotation(math.radians(8*math.sin(t*4)),4,'Y')@Matrix.Rotation(math.radians(-16),4,'X');cam((-.55,-3.75+.05*t,1.55),(-2.42,-1.95,1.47),35,focus=(-2.45,-1.85,1.45),fs=3.2,t=t)
CP=(EX,-.78)
def s_cone(t):
    base('cone',t,cone=CP);a=ss(.35,.8,t);b=ss(2.35,2.75,t);stand(EX,0,0,lean=8*a);E.done(t,'e7',1.1,head=(.02+.14*a,.27-.10*a,.02*b),pitch=2+44*a,roll=16*b,lid=.5-.15*a);cam((1.55-.03*t,-1.10,1.10),(EX+.05,-.40,1.14),32,focus=(EX,-.45,1.2),fs=2.8,t=t)
def s_bite(t):
    T=.62;cone_ok[0]=t<T;base('bite',t,cone=CP);cone_ok[0]=True;a=ss(.12,.50,t);u=ss(.78,1.25,t);l=a*(1-u);stand(EX,0,0,lean=6+30*l);c=E.arm.matrix_world@E.pos('neck_01');tx=Vector((CP[0],CP[1],Z0+.63));f=(-(tx.y-c.y)-.10);up=tx.z-c.z+.27;o=1.15*ss(.10,.40,t)*(1-ss(T-.10,T,t))
    E.done(t,'e8',1.85,open=max(o,.22*(1-u)*(t>=T),chew(t,1.2,1.85),chew(t,3.0,9)),head=(.16*(1-l)*(1-u)+f*l+.02*u,(.17*(1-u)+.27*u)*(1-l)+up*l,0),pitch=46*(1-l)*(1-u)+70*l+3*u,lid=.40+.12*u,yaw=-14*u)
    FA.at(t,[(T,.05,tx,.05,12,.007,'c')]);cam((1.45-.02*t,-1.20,1.15),(EX+.05,-.40,1.16+.03*u),33,focus=(EX,-.40,1.4),fs=2.8,t=t)
def cash(t,line=None,off=0,look=(0,0),**f):
    CS.put(X0+.98,-.18,-90,look=look,z=-CS.floor+.0);M=CS.arm.matrix_world
    for k,g in(('l',1),('r',-1)):CS.hand(k,(X0+.52,-.18+.17*g*1,1.045),d=(-1,-.25*g,-.1),curl=14,pole=(g,.6,-.5))
    CS.apply(talkface(line,t,off,.7,**f))
def s_shop(t):
    base('shop',t,'shop',cash=True,bell=True);stand(X0-.46,-.22,90,z=0);E.done(t,'e9',.4,head=(0,.27+br(t),0),pitch=6);cash(t,'c1',2.45,browOuterUp=.2,mouthFrown=.15);cam((X0-.30+.03*t,-2.80,1.52),(X0+.18,.0,1.40),32,focus=(X0-.3,-.22,1.6),fs=3.2,t=t)
def s_peg(t):
    base('peg',t,'shop',eel=False);p=SH.peg;cam(p+Vector((-.20,-1.15+.06*t,.10)),p+Vector((0,0,-.05)),48,focus=p+Vector((0,-.17,-.05)),fs=2.8,t=t)
def s_bell(t):
    T=1.42;base('bell',t,'shop',bell=t<T);a=ss(.35,.75,t);l=ss(1.12,1.36,t)*(1-ss(1.52,1.95,t));stand(X0-.46,-.22,90,z=0,lean=4+26*l);c=E.arm.matrix_world@E.pos('neck_01');q=SH.bellp;f=q.x-c.x-.20;up=q.z+.15-c.z;E.done(t,open=max(1.0*ss(1.08,1.30,t)*(1-ss(T-.06,T,t)),chew(t,1.95,9)),head=(.02+.10*a*(1-l)+f*l-.02*l,(.27-.04*a)*(1-l)+up*l,0),pitch=2+36*a*(1-l)*(1-ss(1.6,1.95,t))+50*l,lid=.44-.1*a)
    cam((X0+.46,-1.72+.03*t,1.52),(X0-.12,-.20,1.45),31,focus=(X0-.1,-.22,1.4),fs=3.0,t=t)
def s_cash(t):
    base('cash',t,'shop',cash=True);stand(X0-.52,-.22,90,z=0);E.done(t,open=chew(t,-1,9),head=(0,.27,0));cash(t,'c2',.30,look=(0,-2),browDown=.25,browInnerUp=.25);cam((X0-.36,-.62+.02*t,1.56),(X0+.98,-.13,1.40),62,focus=(X0+.92,-.18,1.55),fs=2.6,t=t)
def s_chewy(t):
    base('chewy',t,'shop');stand(X0-.46,-.22,90,z=0);sw=None if t<1.75 else 1.05-.95*ss(1.75,2.6,t);E.done(t,'e10',.45,open=chew(t,-1,.42),head=(0,.27+br(t),0),pitch=1-7*ss(1.6,1.9,t)*(1-ss(2.3,2.6,t)),swallow=sw);cam((X0+.92-.03*t,-1.10,1.76),(X0-.34,-.20,1.74),46,focus=(X0-.25,-.25,1.72),fs=2.4,t=t)
BX,BY=-2.0,3.2
def sit(lean=0,arms=True):
    E.put(BX,BY-.02,0,sit=True,z=Z0+.45+.115-E.pz,lean=lean)
    for k,g in(('l',1),('r',-1)):
        E.rot('thigh_'+k,x=-86,y=-7*g);E.rot('calf_'+k,x=86)
        if arms:E.hand(k,(BX+.15*g,BY-.40,Z0+.66),d=(-.15*g,-1,-.18),curl=16,pole=(g,.7,-.4))
def s_crust(t):
    base('crust',t);T=.75;sit(arms=False);E.hand('r',(BX-.15,BY-.40,Z0+.66),d=(.15,-1,-.18),curl=16,pole=(-1,.7,-.4));h=ss(.25,.7,t);c=E.arm.matrix_world@E.pos('neck_01');W_=Vector((BX+.20,BY-.27,c.z-.10));W_=Vector((BX+.17,BY-.40,Z0+.68)).lerp(W_,h);eat=ss(3.0,3.35,t)*(1-ss(3.55,3.95,t));gone=t>3.42
    E.hand('l',W_+Vector((0,0,.05*eat)),d=(-.55,-.80,.05),tw=PALM,curl=20-6*h,pole=(1,.5,-.8));pm_=E.arm.matrix_world@((E.pos('middle_01_l')*.62+E.pos('hand_l')*.38));lk=ss(1.0,1.45,t)*(1-ss(3.6,4.0,t));tgt=pm_+Vector((0,0,.03))
    hd=(.02+.05*lk,.27-.04*lk,.03*lk);f=-(tgt.y-c.y)-.16;hd=tuple(np.array(hd)*(1-eat)+np.array([f,tgt.z-c.z+.27,tgt.x-c.x])*eat)
    E.done(t,'e11' if t<3.2 else 'e12',1.65 if t<3.2 else 4.25,open=max(.75*ss(2.95,3.25,t)*(1-ss(3.38,3.46,t)),chew(t,3.7,4.25)),head=hd,pitch=2+34*lk*(1-eat)+52*eat,yaw=14*lk*(1-eat),big=(t<T,1),lid=None if t>4 else .44-.12*lk)
    B0=E.fh.eyes[0]['big'];
    if t<T:pass
    else:
        E.fh.eyes[0]['big'].hide_render=gone;st=CR0(t);q=t-T;pz=st.z-4.9*q*q;e=Vector((pm_.x-.012,pm_.y-.035,pm_.z+.046));k=min(1,q/.27);p=Vector((st.x+(e.x-st.x)*k,st.y+(e.y-st.y)*k,max(e.z+.018*abs(math.sin(min(1,max(0,q-.27)/.16)*math.pi))*(q<.43),pz) if q>.2 else max(pz,e.z)));B0.matrix_world=Matrix.Translation(p)@Matrix.Rotation(q*9 if q<.4 else 3.6,4,'X')@Matrix.Scale(1.25+1.25*min(1,q/.25),4)
    FA.at(t,[(T,.15,CR0(t)+Vector((0,-.01,0)),.012,8,.0018,'c')])
    cam((BX+.98-.03*t,BY-1.36,1.62),(BX+.05,BY-.22,1.39),43,focus=(BX+.07,BY-.25,1.52),fs=3.0,t=t)
PALM=270
def CR0(t):
    return E.fh.H@Vector((E.fh.eyes[0]['p']+np.array([.026,-.018,-.016])).tolist())
def s_think(t):
    base('think',t);sit();c=ss(3.45,3.85,t);E.done(t,'e13',.25,head=(0,.27+br(t)+.02*c,0),pitch=2-12*c,yaw=-8*ss(1.7,2.1,t)+8*c,**({} if c==0 else dict(lid=.44+.56*c)));cam((BX+.42,BY-2.15+.05*t,1.52),(BX,BY-.12,1.38),44,focus=(BX,BY-.28,1.50),fs=2.4,t=t)
def s_dream(t):
    base('dream',t,'dream',eel=False);BD.matrix_world=Matrix.Translation((X0,50,-.50+.02*math.sin(t*2)))@Matrix.Rotation(D2(-26+15*t),4,'Z');cam((X0+.05,46.75+.12*t,.12),(X0,50,-.02),54,focus=(X0,49.75,.1),fs=1.2,t=t*.5)
def s_air(t):
    base('air',t);sit();T=.95;o=1.05*ss(.25,.80,t)*(1-ss(T-.08,T,t));f=ss(.5,T,t)*(1-ss(1.05,1.5,t));sw=None if t<1.95 else 1.05-.95*ss(1.95,2.6,t);E.done(t,'e14',2.55,open=max(o,chew(t,1.1,1.95)),head=(.0+.10*f,.29+.02*f,0),pitch=-10+4*f+8*ss(2.2,2.5,t),lid=1-.56*ss(2.35,2.7,t),swallow=sw)
    FA.at(t,[(T,.3,E.fh.H@Vector((0,-.05,-.08)),.07,10,.005,'f')]);cam((BX+.95,BY-1.30+.03*t,1.55),(BX-.02,BY-.28,1.50),54,focus=(BX,BY-.30,1.52),fs=2.6,t=t)
def s_end(t):
    base('end',t);d=.55*max(0,t-4.05)+.18*max(0,t-4.6)**2;walk(E,EX,-.2-d,0,d,L=.62,lift=.07,lean=2,arms=1,amp=ss(0,.15,d));s=sn(t,.35,1.25,4.4);l=ss(1.35,1.6,t)-ss(2.55,2.85,t);r=ss(2.55,2.85,t)-ss(3.25,3.5,t);E.done(t,'e15' if t<2.95 else 'e16',1.55 if t<2.95 else 3.35,head=(.02+.02*s,.27+.02*s,.03*(l-r)),yaw=78*l-78*r,pitch=-6*s,sniff=s)
    B_=bk();BG.hide_render=False;BG.matrix_world=B_;cam((EX+.42,1.62,1.80),(EX+.0,-.2-.55*ss(4,6,t),1.66-.06*ss(4,6,t)),38,focus=B_.translation.lerp(Vector((EX,-.3-d,1.5)),ss(3.9,4.5,t)),fs=3.2,t=t)
def bk():
    """gummy bear stuck between the shoulder blades"""
    m=E.arm.matrix_world@(Matrix.Translation(E.pos('spine_03'))@E.glob('spine_03').to_4x4()@Matrix.Translation(-E.head['spine_03']));p=E.head['spine_03']+Vector((.0,BKY,-.05));return m@Matrix.Translation(p)@Matrix.Scale(.34,4)@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(D2(-6),4,'X')@Matrix.Rotation(D2(14),4,'Y')
BKY=.15
SHOTS=[('wide',3.6,s_wide),('intro',4.6,s_intro),('eye',2.6,s_eye),('suit',2.7,s_suit),('sniff',3.2,s_sniff),('track',2.8,s_track),('bin',3.2,s_bin),('cone',3.1,s_cone),('bite',3.5,s_bite),('shop',3.5,s_shop),('peg',1.7,s_peg),('bell',2.4,s_bell),('cash',1.5,s_cash),('chewy',2.6,s_chewy),('crust',5.5,s_crust),('think',4.2,s_think),('dream',2.5,s_dream),('air',3.7,s_air),('end',6.2,s_end)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter=os.environ.get('PF','FAST');c.denoising_quality=os.environ.get('DQ','HIGH')
    c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.use_motion_blur=False;r.motion_blur_shutter=float(os.environ.get('SH','.5'));r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=EXPO;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=threads
EXPO=.45
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();fn((f-a)/FPS);sc_=bpy.context.scene;sc_.frame_set(10);t1=time.time();sc_.cycles.seed=f;sc_.render.filepath=out;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t1,2),flush=True)
if __name__=='__main__':
    json.dump(dict(ed=[(n,a,k) for n,a,k,_ in ED]),open('~/w/edit.json','w'))
    w=int(sys.argv[3]) if len(sys.argv)>3 else 0
    if sys.argv[1]=='test':
        setup(w,w*9//16,int(sys.argv[4]),int(sys.argv[2]))
        for q in sys.argv[5].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
            try:draw(a+min(k-1,int(float(u or 1)*FPS)),f'~/w/t/{n}_{u or 1}.jpg')
            except Exception as e:import traceback;traceback.print_exc()
    elif sys.argv[1]=='render':
        setup(w,w*9//16,int(sys.argv[4]),int(sys.argv[2]))
        for m in sys.argv[5:]:
            for n,a,k,_ in ED:
                if n==m:
                    for f in range(a,a+k):
                        o=f"~/w/fr/{f:05d}.jpg"
                        if not os.path.exists(o):draw(f,o)
                    print('DONE',n,flush=True)
    else:print(TOTAL,TOTAL/FPS)
