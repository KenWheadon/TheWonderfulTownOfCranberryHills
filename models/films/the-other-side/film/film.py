import sys;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from street import *
from chicken import Chicken
import os,time
if os.environ.get('NOTEX'):Image.Image.save=lambda *a,**k:None   # parallel renders share the finished textures
G=build();FILL=lights();FN=Fin();HEN=Chicken()
def whitehair():
    a=np.asarray(Image.open(A+'textures/ponytail01.webp').convert('RGBA')).astype(float);g=a[...,:3].mean(2,keepdims=True);g=130+(g-g.mean())*1.6;a[...,:3]=np.clip(g*np.array([1.04,1.03,1.0]),40,235);Image.fromarray(a.astype(np.uint8)).save(TX+'wh.png');return TX+'wh.png'
OL=Actor('lady',dict(gender=0,age=.98,muscle=.35,weight=.55,race=dict(caucasian=1,african=0,asian=0)),items={'toigo_fisherman_sweater':dict(rough=.95,sheen=.3,tex=grayt('toigo_fisherman_sweater.jpg',(1.02,.95,.84))),'toigo_long_full_skirt':dict(rough=.9,tex=grayt('toigo_long_full_skirt.jpg',(.60,.62,.62))),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':dict(tint=(1.6,1.6,1.6)),'teeth_front':{},'tongue01':{},'ponytail01':dict(tex=whitehair(),rough=.55),'shoes02':dict(rough=.4)},skin='skin_old_caucasian_female.jpg').init()
H0=-FN.floor
gz=lambda x:.145 if x<0 or x>W else 0.
def gs(x,w=.28):return .145*(1-ss(-w,w,x)+ss(W-w,W+w,x))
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
def stand(s,x,y,yaw,lean=0,look=(0,0),twist=0,arms=True,spread=0):
    look=(look[0],look[1]+(10 if s is FN else 0))
    s.put(x,y,yaw,z=-s.floor+gz(x),lean=lean,look=look,twist=twist)
    if arms:s.sides()
# briefcase
lea=noise_mat('lea',(.10,.045,.022),(.15,.07,.035),30,.42,.35,coat=.3);brs=mat('brs',color=(.75,.55,.25),rough=.3,metal=1);b=MB();b.box(-.22,.22,-.045,.045,-.36,-.05,lea);b.box(-.223,.223,-.006,.006,-.363,-.047,mat('seam',color=(.03,.015,.01),rough=.6))
for x in(-.13,.13):b.box(x-.02,x+.02,-.05,-.044,-.12,-.07,brs)
BC=b.done('case');bv=BC.modifiers.new('b','BEVEL');bv.width=.012;bv.segments=3
HD=carmod.Kit(sc()).tube('hdl',[(-.085,0,-.055),(-.080,0,-.015),(-.05,0,.003),(.05,0,.003),(.080,0,-.015),(.085,0,-.055)],.011,lea);HB=[box('hb',x-.012,x+.012,-.012,.012,-.066,-.050,brs) for x in(-.085,.085)]
for h in HB:h.parent=HD
def case(s,k,on=True,yaw=None,swing=0):
    g=s.grip(k);a=D2(yaw) if yaw is not None else math.atan2(s.arm.matrix_world[1][0],s.arm.matrix_world[0][0])+math.pi/2;M_=Matrix.Translation(g)@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(swing,4,'Y')
    for o in[HD]+HB:o.hide_render=False
    HD.matrix_world=M_;BC.hide_render=not on
    if on:BC.matrix_world=M_
    return M_
# handbag and cane for the lady
b=MB();bl=mat('bag',color=(.05,.045,.05),rough=.35,coat=.4);b.box(-.13,.13,-.045,.045,-.36,-.19,bl);BAG=b.done('bag');m_=BAG.modifiers.new('b','BEVEL');m_.width=.02;m_.segments=3;BH=carmod.Kit(sc()).tube('bh',[(-.09,0,-.20)]+[(-.09*math.cos(a),0,-.13+.13*math.sin(a)) for a in np.linspace(0,math.pi,12)]+[(.09,0,-.20)],.006,bl);BH.parent=BAG
wd=mat('cane',color=(.16,.07,.03),rough=.35,coat=.6);CN=carmod.Kit(sc()).tube('cn',[(0,0,0),(0,0,.74)]+[(0,-.05+.05*math.cos(a),.74+.05*math.sin(a)) for a in np.linspace(0,math.pi,10)]+[(0,-.10,.72)],.010,wd)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),math.sin(t*39),math.cos(t*53)))*.014*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
# --- traffic. every vehicle has two linear keys around frame 10 so Cycles blurs it
VEH=G.cars+[G.truck];FC=[]
bpy.context.scene.frame_set(10)
for o in VEH:
    for f,y in((9,0),(11,1)):o.location=(0,y,0);o.keyframe_insert('location',frame=f)
    ac=o.animation_data.action;cb=ac.layers[0].strips[0].channelbags[0];fc=[c for c in cb.fcurves]
    for c in fc:
        for k in c.keyframe_points:k.interpolation='LINEAR'
    FC.append(fc)
def veh(i,x,y,vy,pitch=0,z=0):
    """place vehicle i; vy in m/s (its sign gives the direction it faces)"""
    o=VEH[i];o.hide_render=False;dy=vy/FPS
    for c in o.children:c.hide_render=False
    for c in FC[i]:
        a={0:(x,x),1:(y-dy,y+dy),2:(z,z)}[c.array_index]
        for k,v in zip(c.keyframe_points,a):k.co[1]=v;k.handle_left[1]=v;k.handle_right[1]=v
        c.update()
    o.rotation_euler=(D2(pitch),0,0 if vy<=0 else math.pi)
NX,FX=1.85,5.35
PASS={}         # shot -> [(time at y=0, lane, vehicle, speed)]
def traffic(name,t):
    for T,ln,i,v in PASS.get(name,[]):
        y=v*(t-T)
        if abs(y)<60:veh(i,NX if ln=='n' else FX,-y if ln=='n' else y,-v if ln=='n' else v)
def gust(name,t,x=-.45):
    """0..1 wind on somebody standing at x"""
    g=0
    for T,ln,i,v in PASS.get(name,[]):
        d=t-T;w=1 if ln=='n' else .45
        if d>-.05:g=max(g,w*min(1,(d+.05)/.08)*math.exp(-max(0,d-.03)/.38))
    return g
def base(name,t,sigN='dont',sigF='dont',led=0,fin=True,lady=False,hen=False):
    for i,o in enumerate(VEH):
        o.hide_render=True
        for c in o.children:c.hide_render=True
    for o in[BC,HD]+HB+[BAG,BH,CN]:o.hide_render=True
    for q,s_ in((G.sigN,sigN),(G.sigF,sigF)):q.data.materials.clear();q.data.materials.append(G.don if s_=='dont' else G.wal)
    G.led.data.materials[0]=G.leds[led];G.btn.matrix_world=Matrix.Translation(Vector(G.btnp)+Vector((0,.004,0)))@Matrix.Rotation(math.pi/2,4,'X')
    FILL.hide_render=name not in('door','moved','no2');FN.show(fin);OL.show(lady);HEN.show(hen);traffic(name,t)
def fdone(t,g=0,say=None,off=0,flare=0,**k):
    FN.done(t,say,off,flare=flare+g*(.75+.35*math.sin(t*41)),**k)
    # ripple the side fins in the wind
CX=-.42
# ---------------- shots
def s_wide(t):
    n='wide';base(n,t);g=gust(n,t);stand(FN,CX,0,90,lean=-3*g,look=(6*math.sin(t*.8),0));FN.apply();case(FN,'r',swing=.25*g);fdone(t,g)
    cam((-2.75,-5.2+.10*t,1.62),(1.9,1.0,1.55),25,focus=(CX,0,1.4),fs=5,t=t,shake=.10*g)
def s_f1(t):
    n='f1';base(n,t);g=gust(n,t);stand(FN,CX,0,90,lean=-4*g,look=(-3,3));case(FN,'r',swing=.2*g);fdone(t,g,'f1',.55)
    cam((4.4,-2.5+.05*t,1.52),(CX,.02,1.52),104,focus=(CX+.2,0,1.6),fs=3.2,t=t,shake=.12*g)
def s_shoe(t):
    n='shoe';base(n,t);u=ss(.35,.85,t)-ss(1.12,1.24,t);stand(FN,CX+.10,0,90,lean=6*u);an=FN.head['foot_r'];leg(FN,'r',(an.x,an.y-.42*u,an.z-.13*u+.07*math.sin(math.pi*u)*(t<.9)),12*u);case(FN,'l');fdone(t)
    cam((-.62,-1.75+.04*t,.33),(.35,.05,.16),34,focus=(.05,-.1,.15),fs=3.2,t=t,shake=.9*gust(n,t))
def s_f2(t):
    n='f2';base(n,t);g=gust(n,t);stand(FN,CX,0,90,lean=-7*g,look=(-16*ss(.1,.4,t)+22*ss(1.1,1.5,t),2));case(FN,'r');fdone(t,g,'f2',.75,gaze=(0,0))
    cam((1.15-.03*t,-1.05,1.68),(CX+.10,-.02,1.62),50,focus=(CX+.2,-.05,1.68),fs=2.6,t=t,shake=.15*g)
LEDT=[(0,0),(.45,1),(1.1,2),(1.75,3)]
def s_speed(t):
    n='speed';base(n,t,led=[i for a,i in LEDT if t>=a][-1],fin=False);x,y,z=G.spd;cam((x+1.05-.03*t,y+3.0,1.75),(x+.42,y,2.12),40,focus=(x,y,2.1),fs=3.5,t=t,shake=.35*gust(n,t))
BP=[.35,.75,1.0,1.18,1.36,1.52,1.68,1.84,2.0]
def s_button(t):
    n='button';base(n,t);p=max([0]+[1-min(1,abs(t-b)/.09) for b in BP]);q=Vector(G.btnp)+Vector((0,-.010-.055*(1-p)*(1 if t<.9 else .55),0));G.btn.location.y+=.008*p
    FN.put(-.80,1.33,180-10,z=H0+.145,lean=3,look=(0,18));FN.sides()
    # index finger at q
    d=Vector((.06,1,.02)).normalized();w=q-d*.17
    for _ in range(5):
        FN.hand('r',w,d=d,tw=0,curl=62,pole=(-.6,.4,-1));
        for j in'123':FN.R[f'index_0{j}_r']=Matrix.Identity(3)
        w=w+(q-FN.arm.matrix_world@FN.pos('index_03_r',True))
    FN.hand('r',w,d=d,tw=0,curl=62,pole=(-.6,.4,-1))
    for j in'123':FN.R[f'index_0{j}_r']=Matrix.Identity(3)
    fdone(t);cam((-.02,1.22+.02*t,1.33),(-.655,1.80,1.18),42,focus=(-.62,1.81,1.12),fs=3.6,t=t)
def s_signal(t):
    n='signal';w='walk' if .95<t<1.20 else 'dont';base(n,t,sigF=w,fin=False);cam((3.1+.05*t,.9,1.9),(W+.65,1.66,2.54),75,focus=(W+.6,1.65,2.55),fs=3.4,t=t)
def s_case(t):
    n='case';base(n,t);ts=PASS[n][-1][0]-.02;g=gust(n,t)*(t>ts-.1);u=ss(.25,.95,t);stand(FN,CX+.05,0,90,lean=5*u*(1-ss(ts,ts+.15,t)),look=(0,10*u-6*ss(ts+.5,ts+.8,t)+14*ss(ts+.7,ts+1.0,t)));v=ss(ts+.35,ts+.85,t)
    p=Vector((CX+.42+.42*u-.45*v,-.24,.80+.42*u+.16*v));FN.hold('r',p,d=(1,.05,-.25+.2*u),tw=0,curl=50,pole=(-.4,.6,-1));case(FN,'r',on=t<ts,yaw=0,swing=-.5*g*math.cos((t-ts)*16)*(t>ts))
    if t>=ts:
        T,_,i,v_=PASS[n][-1];q=t-ts;BC.hide_render=False;BC.matrix_world=Matrix.Translation((1.0+.6*q,-.2-v_*.7*q,1.25+3*q-3*q*q))@Matrix.Rotation(q*17,4,Vector((1,.4,.2)).normalized())
    fdone(t,g,open=.45*ss(ts+.1,ts+.3,t)*(1-ss(ts+.9,ts+1.2,t)))
    cam((2.9,-3.3+.05*t,1.45),(.05,-.05,1.28),38,focus=(CX+.2,-.1,1.5),fs=3.6,t=t,shake=.5*g)
def s_f4(t):
    n='f4';base(n,t);stand(FN,CX,0,90,look=(-6,20-16*ss(.25,.6,t)),arms=True);FN.hold('r',(CX+.42,-.22,1.34),d=(.6,.1,.65),tw=0,curl=50,pole=(-.5,.5,-1));case(FN,'r',on=False,yaw=10);fdone(t,0,'f4',.6,gaze=(0,-8+8*ss(.3,.6,t)))
    cam((1.55-.03*t,-.75,1.60),(CX+.12,-.06,1.55),50,focus=(CX+.22,-.08,1.62),fs=2.8,t=t)
def cane(s,k,g0,yaw):
    CN.hide_render=False;CN.matrix_world=Matrix.Translation(g0-Vector((0,0,.785)))@Matrix.Rotation(D2(yaw),4,'Z')
def ladyprops(s,yaw):
    BAG.hide_render=BH.hide_render=False;BAG.matrix_world=Matrix.Translation(s.grip('l'))@Matrix.Rotation(D2(yaw)+math.pi/2,4,'Z')
LY=-.82
def s_lady(t):
    n='lady';base(n,t,lady=True);g=gust(n,t);stand(FN,CX,.0,90,lean=-5*g,look=(-26*ss(.5,.9,t),4-2*ss(.5,.9,t)));fdone(t,g)
    st=2.95;d=.75*max(0,t-st);walk(OL,CX-.03+d,LY,90,d,L=.36,lift=.05,lean=13,look=(24*ss(.25,.6,t)*(1-ss(2.45,2.8,t)),-8),amp=ss(0,.12,d),arms=0);p=Vector((CX+.34+d*.9,LY-.20,.93+gs(CX+d)));OL.hold('r',p,d=(.8,0,-.6),tw=0,curl=40,pole=(-.5,.6,-.6));OL.reach('l',(.27,-.03,OL.pz-.02),pole=(1,.9,0),hand=(0,-.2,-1));OL.curl('l',45);cane(OL,'r',OL.grip('r'),90);ladyprops(OL,90)
    OL.apply(talkface('l1',t,.75,.3,mouthSmile=.35,browInnerUp=.15))
    cam((2.9-.04*t,.75,1.50),(CX,-.44,1.36),42,focus=(CX+.15,-.5,1.5),fs=4,t=t,shake=.12*g)
def ladywalk(t,x0,v=.78,look=(0,-6)):
    d=v*t;x=x0+d;walk(OL,x,LY+.4,90,d+.2,L=.36,lift=.05,lean=13,look=look,arms=0);c=(d+.2)%.72;OL.hold('r',(x+.34+.06*math.sin(t*6),LY+.2,.92+gs(x)),d=(.8,0,-.6),tw=0,curl=40,pole=(-.5,.6,-.6));OL.reach('l',(.27,-.03,OL.pz-.02),pole=(1,.9,0),hand=(0,-.2,-1));OL.curl('l',45);cane(OL,'r',OL.grip('r'),90);ladyprops(OL,90);OL.apply(talkface(None,t,0,.5,mouthSmile=.4))
def s_lwalk(t):
    n='lwalk';base(n,t,lady=True);ladywalk(t,2.55);g=gust(n,t);stand(FN,CX,0,90,look=(-4,4),lean=-4*g);fdone(t,g)
    cam((9.3-.04*t,-3.0,1.42),(2.9,-.1,1.12),46,focus=(3.6,-.4,1.3),fs=4.5,t=t,shake=.3*g)
def s_f5(t):
    n='f5';base(n,t);u=ss(1.75,2.25,t);g=gust(n,t);stand(FN,CX,0,90,lean=-3*g+13*u,look=(-12+12*ss(.55,.9,t),4-10*u),arms=u<.02)
    if u>=.02:
        for k,s_ in(('l',1),('r',-1)):FN.reach(k,(.31*s_-.03*s_*u,-.05-.30*u*s_*-1*(s_<0)+.16*u*(s_>0),FN.pz-.04+.26*u),pole=(s_*.7,1,-.1),hand=(0,-.2-.8*u,-1+1.2*u));FN.curl(k,22+30*u)
    fdone(t,g,'f5',.85,flare=.4*u);cam((1.75,-1.35+.03*t,1.58),(CX+.12,-.02,1.46),44,focus=(CX+.2,-.05,1.6),fs=2.8,t=t,shake=.1*g)
def s_run(t):
    n='run';base(n,t);v=4.3;d=max(0,t-.12)*v;x=CX+d;xe=3.55;q=0
    if x>xe-.35:tt=(xe-.35-CX)/v+.12;q=t-tt;x=xe-.35*math.exp(-q*v/.35);d=x-CX
    b=1-ss(.05,.30,q);walk(FN,x,0,90,d,L=.95,lift=.20,drop=.045*b+.0,lean=17*b-6*(1-b)*math.exp(-q*3),look=(0,-12*b),run=1 if b>.4 else 0,amp=max(.0,b)*ss(-.1,.4,d),arms=1);g=gust(n,t)*(q>0);fdone(t,g,open=.5*b,flare=.7*b)
    cam((3.5,-6.6,1.22),(2.45,0,1.02),31,focus=(2.6,0,1.2),fs=4.5,t=t,shake=.5*gust(n,t))
def s_mid(t):
    n='mid';base(n,t);g=gust(n,t);w=math.sin(t*37)*g;stand(FN,3.6,0,28,lean=-2*g,twist=2.5*w,look=(24-42*ss(.35,.6,t)+34*ss(1.0,1.25,t)-16*ss(1.65,1.9,t),3),arms=False)
    for k,s_ in(('l',1),('r',-1)):FN.reach(k,(.215*s_,-.04,FN.pz-.02),pole=(s_*.5,1,0),hand=(0,-.1,-1));FN.curl(k,8)
    fdone(t,g,'f6',2.05,flare=-.4);cam((3.62,-3.9+.12*t,1.50),(3.6,0,1.33),40,focus=(3.6,-.15,1.6),fs=3.5,t=t,shake=.35*g)
HY=-.55
def hen(t,x0,v,yaw=90,y=HY,**k):d=v*t;s_=math.sin(D2(yaw));x=x0+d*s_;HEN.pose(x,y,gz(x),yaw,d,**k);return x
def s_hen(t):
    n='hen';base(n,t,hen=True);x=hen(t,.55,.42,turn=-20*ss(1.2,1.35,t)+20*ss(1.7,1.8,t));stand(FN,3.6,0,28,look=(-52*ss(.5,.9,t),14*ss(.5,.9,t)));fdone(t)
    cam((1.75+.05*t,-2.35,.30),(1.02+.32*t,HY,.27),42,focus=(x,HY,.28),fs=3.6,t=t)
def s_screech(t):
    n='screech';base(n,t,hen=True);T=1.0;a=46.;ye=2.17+HY+.36;y=ye+(.5*a*(T-t)**2 if t<T else 0);v=a*max(0,T-t);dip=(1.5*min(1,v/3) if t<T else 1.5*math.exp(-(t-T)*7)*math.cos((t-T)*15));veh(1,NX,y,-max(v,1e-4),pitch=dip,z=-.012*dip)
    HEN.pose(1.62+.34*min(t,.80)+.34*max(0,t-1.95),HY,0,90,.34*min(t,.80)+.34*max(0,t-1.95),turn=62*ss(.98,1.06,t)-62*ss(1.75,1.85,t),walk=1)
    stand(FN,3.6,0,28,look=(-52,14));fdone(t)
    cam((3.35,-2.75+.04*t,.52),(1.80,.15,.47),38,focus=(1.85,HY,.35),fs=4,t=t,shake=.5*ss(.7,.9,t)*(1-ss(1.0,1.3,t)))
def jam():
    veh(1,NX,2.17+HY+.36,-1e-4);veh(0,NX,2.17+HY+5.9,-1e-4);veh(4,NX,2.17+HY+11.4,-1e-4);veh(3,NX,2.17+HY+17.4,-1e-4);veh(7,FX,-1.75-3.2,1e-4);veh(2,FX,-1.75-9.0,1e-4);veh(6,FX,-1.75-14.6,1e-4)
def s_after(t):
    n='after';base(n,t,hen=True);jam();x=hen(t,3.05,.62);d=.60*max(0,t-1.15);walk(FN,3.6-.35+d,.0,90,d,L=.40,lift=.15,drop=.05,lean=5,look=(-10,16),amp=ss(0,.2,d),arms=.7);fdone(t,0,'f7',.25)
    cam((8.95,1.15-.10*t,1.45),(4.1,-.85,.92),31,focus=(3.9,-.2,1.2),fs=5,t=t)
def s_truck(t):
    n='truck';base(n,t);jam();v=.60;h=ss(.55,.9,t);d=v*min(t,.8)+1.7*max(0,t-2.0);x=5.55+d;walk(FN,x,.15,90,d,L=.40 if t<2 else .55,lift=.10,drop=.04,lean=3+6*ss(2.0,2.2,t),look=(-62*h*(1-ss(1.75,2.0,t)),6),amp=1-.8*ss(.7,.9,t)+.8*ss(2.0,2.2,t),arms=.8)
    fdone(t,flare=.8*ss(1.2,1.5,t)*(1-ss(2.3,2.6,t)),open=.3*ss(1.2,1.5,t)*(1-ss(1.8,2,t)))
    cam((9.45,1.55-.05*t,1.60),(6.35,-1.45,1.62),29,focus=(6.1,.1,1.6),fs=5.6,t=t)
def s_door(t):
    n='door';base(n,t);d=.95*min(t,1.25);x=8.35+d;u=ss(1.0,1.5,t);walk(FN,x,-.10,90,d,L=.5,lift=.06,lean=1,look=(0,2+3*u),amp=1-ss(1.0,1.25,t));
    if u>0:
        a=FN.arm.matrix_world@Vector((-.31,-.05,FN.pz-.03));p=a.lerp(Vector((XF-.16,-.40,1.22)),u*.85);FN.hand('r',p,d=(.7,.0,-.7+.7*u),curl=24,pole=(-.6,.6,-.8))
    fdone(t,0,'f8',.35);cam((7.75,-2.35+.06*t,1.62),(XF-.4,.20,1.66),30,focus=(x,-.1,1.6),fs=4.5,t=t)
def s_moved(t):
    base('moved',t,fin=False);cam((XF-.98+.05*t,-.10,1.63),(XF,.0,1.63),40,fs=5,t=t)
def s_no(t):
    n='no';base(n,t);g=gust(n,t);u=ss(.75,1.55,t);stand(FN,9.55,-.10,90-172*u+0,look=(0,3));fdone(t,g*.3,'f9',2.25)
    rk=ss(1.75,2.05,t)
    cam((10.32,-1.02,1.56),(8.55,.20,1.80),26,focus=Vector((9.45,-.1,1.65)),fs=4,t=t)
def s_no2(t):
    n='no2';base(n,t);g=gust(n,t);stand(FN,8.0,-.10,-90,look=(0,-4));fdone(t,g*.5,'f9',1.25,flare=0)
    f=ss(.55,.95,t);A_=Vector((8.0,-.1,1.6)).lerp(Vector((XN,0,3.1)),f);cam((9.75-.04*t,-.95,1.72),(1.0,.62,2.12),36,focus=A_,fs=3.2,t=t)
def s_end(t):
    n='end';base(n,t,hen=True);g=gust(n,t);r=ss(3.05,3.25,t)-ss(4.0,4.15,t);d1=.42*min(t,2.95)+.42*max(0,t-4.25);HEN.pose(4.65-d1,HY+.35,0,-90,d1,turn=-105*r,walk=1)
    stp=ss(.7,1.1,t)-ss(1.42,1.55,t);stand(FN,W+.42,0,-90,lean=-4*g+3*stp,look=(-4,3+5*stp));an=FN.head['foot_l'];leg(FN,'l',(an.x,an.y-.34*stp,an.z+.05*math.sin(math.pi*stp)),6*stp);fdone(t,g,'f10',2.1)
    cam((9.85,-4.7+.07*t,1.62),(4.6,.55,1.45),27,focus=(W-.6,0,1.4),fs=6,t=t,shake=.10*g)
def s_title(t):pass
PASS.update(wide=[(.35,'f',2,46),(.95,'n',0,48),(1.75,'f',4,50),(2.05,'n',3,50),(2.75,'n',5,52),(3.0,'f',6,48)],
 f1=[(.28,'n',4,46),(3.0,'n',1,50)],shoe=[(1.10,'n',5,46)],f2=[(.30,'n',2,52),(2.55,'n',0,52)],speed=[(.52,'n',6,46),(1.18,'n',3,56),(1.80,'n',7,60)],
 button=[(.6,'n',0,50),(1.7,'n',4,50)],signal=[(.40,'f',5,46),(1.32,'f',0,50),(1.55,'n',2,50)],case=[(.30,'f',4,50),(1.35,'n',3,46)],f4=[(1.95,'n',6,54)],
 lady=[(.35,'n',2,50),(2.55,'n',4,54)],lwalk=[(.55,'n',0,46),(1.05,'f',6,46),(1.75,'n',5,48),(2.55,'n',2,48)],f5=[(.35,'n',3,52)],run=[(.10,'n',5,46),(1.22,'n',0,44),(1.55,'f',2,46)],
 mid=[(.25,'n',1,46),(.62,'f',0,48),(1.02,'n',4,46),(1.45,'f',5,48),(1.78,'n',2,48),(3.0,'f',3,48),(3.25,'n',6,46)],hen=[(.35,'f',4,46),(1.9,'f',2,48)],
 no2=[(.40,'n',0,48),(.75,'f',3,50),(2.0,'n',5,50),(2.35,'f',2,50)],end=[(.35,'n',2,48),(1.40,'f',5,46),(1.95,'n',0,50),(3.55,'n',4,48),(3.9,'f',6,48),(4.75,'f',3,50),(5.1,'n',1,50)])
SHOTS=[('wide',3.6,s_wide),('f1',3.5,s_f1),('shoe',2.0,s_shoe),('f2',2.9,s_f2),('speed',2.5,s_speed),('button',2.3,s_button),('signal',1.9,s_signal),('case',2.9,s_case),('f4',2.2,s_f4),('lady',4.2,s_lady),('lwalk',3.0,s_lwalk),('f5',2.7,s_f5),('run',2.0,s_run),('mid',3.7,s_mid),('hen',2.3,s_hen),('screech',2.4,s_screech),('after',3.8,s_after),('truck',2.9,s_truck),('door',2.2,s_door),('moved',1.9,s_moved),('no2',2.7,s_no2),('end',5.6,s_end)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter=os.environ.get('PF','FAST');c.denoising_quality=os.environ.get('DQ','HIGH')
    c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.use_motion_blur=True;r.motion_blur_shutter=float(os.environ.get('SH','.5'));r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=EXPO;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=threads
EXPO=.45
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();fn((f-a)/FPS);sc_=bpy.context.scene;sc_.frame_set(10);t1=time.time();sc_.cycles.seed=f;sc_.render.filepath=out;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t1,2),flush=True)
if __name__=='__main__':
    json.dump(dict(ed=[(n,a,k) for n,a,k,_ in ED],ps=PASS,bp=BP),open('~/w/edit.json','w'))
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
