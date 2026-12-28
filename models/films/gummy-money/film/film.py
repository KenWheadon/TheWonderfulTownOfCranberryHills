import sys,os,time;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *
if os.environ.get('NOTEX'):Image.Image.save=lambda *a,**k:None
from eel import Eel
G=build();FILL=lights();ptex();drains(G);bucket(G);sack(G);shop(G);BX,BY=-.62,-3.3;bench(G,BX,BY);DB=deb();E=Eel()
OUTS=[o for o in sc().objects if o.name.startswith('zz')]
CR=None
if os.path.exists('~/w/crab.py'):
    from crab import Crab;CR=Crab('dad')
gz=lambda x:.145 if x<0 or x>W else 0.
def gs(x,w=.28):return .145*(1-ss(-w,w,x)+ss(W-w,W+w,x))
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=Vector(ank)-a;D=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=Vector(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.6,lift=.08,drop=.035,lean=2,amp=1,arms=1,twist=5,floor=None):
    dx,dy=math.sin(D2(yaw)),-math.cos(D2(yaw));ph=math.sin(2*math.pi*(d/(2*L)+.25));g0=gs(x) if floor is None else floor;bz=g0-drop-.012*amp*math.cos(4*math.pi*d/(2*L))
    s.put(x,y,yaw,z=-s.floor+bz,lean=lean,twist=twist*ph*amp)
    for k,off,g in(('l',0,1),('r',.5,-1)):
        c=d/(2*L)+off;n=math.floor(c);u=c-n;D=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D+=2*L*q*q*(3-2*q);up=math.sin(math.pi*q);pt=32*math.sin(math.pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;D*=amp;up*=amp;wx=x+dx*D;an=s.head['foot_'+k];gw=gz(wx) if floor is None else floor;leg(s,k,(an.x,an.y-D,an.z+drop+gw-g0+lift*up+.05*max(0,pt)/26*amp),pt)
    if arms:
        for k,g in(('l',1),('r',-1)):
            q=ph*g*amp;s.reach(k,(.31*g,-.05-.17*q*arms,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
    return ph
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,roll=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),math.sin(t*39),math.cos(t*53)))*.014*shake
    CAM.location=loc;CAM.rotation_euler=((tgt-loc).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(D2(roll),3,'Z')).to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def area(n,loc,d,en,col,sz):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,'AREA'));l.data.energy=en;l.data.color=col;l.data.size=sz;l.location=loc;l.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;l.visible_glossy=False;sc().objects.link(l);l.hide_render=True;return l
PITL=[area('pl%d'%i,(.33,y+.1,-.86),(0,-.1,1),5,(1,.86,.66),.3) for i,y in enumerate(DRAINS)]+[area('ptop',(.33,DRAINS[1],-.10),(0,0,-1),5.5,(1,.9,.72),.4)]
KEY=area('key',(0,0,0),(0,0,-1),1,(1,.88,.74),1.2)
def key(loc,tgt,en,sz=1.2):KEY.hide_render=False;KEY.location=loc;KEY.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();KEY.data.energy=en;KEY.data.size=sz
# parked cars
for i,(x,y,r) in enumerate([(W-1.0,-19.5,0),(W-1.0,-12.2,0),(1.0,8.2,1),(1.0,14.6,1),(W-1.0,9.5,0),(W-1.0,16,0),(1.0,23,1)]):G.cars[i].location=(x,y,0);G.cars[i].rotation_euler=(0,0,math.pi*r)
# loose things for mouths and hands
HB=[GM.booger(i,.036) for i in range(4)];BL=[note(G,i) for i in range(5)];CN=[coin(G,i%3==0) for i in range(26)];STR=new('str',[(0,0,0)]*(9*8),[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(8) for j in range(8)],GM.bm,True)
def string(a,b,sag=.05,r=.0035):
    STR.hide_render=False;a,b=Vector(a),Vector(b);co=[]
    for i in range(9):
        u=i/8;p=a.lerp(b,u)-Vector((0,0,sag*math.sin(math.pi*u)));q=r*(.35+1.3*abs(u-.5)*2);
        for j in range(8):t=j/8*6.2832;co.append((p.x+q*math.cos(t)*.7,p.y+q*math.cos(t)*.7,p.z+q*math.sin(t)))
    STR.data.vertices.foreach_set('co',np.array(co,np.float32).ravel());STR.data.update()
def tooth():
    o=lathe_=cyl('tooth',.0062,0,.014,0,0,mat('tth',color=(.75,.68,.50),rough=.35),14,.0045);return o
TT=tooth()
INT=set('shop deb1 all slam'.split())
def setmat(o,loc,rot=(0,0,0),s=1):o.hide_render=False;o.matrix_world=Matrix.Translation(loc)@(Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X'))@Matrix.Scale(s,4)
def base(name,eel=True,pail=None,lev=0,sk=None,db=False):
    inn=name in INT
    for o in G.shop+G.shopl:o.hide_render=not inn
    for o in PITL+[KEY,STR,TT]+HB+BL+CN:o.hide_render=True
    if SHOE:SHOE.hide_render=True
    FILL.hide_render=name not in('door',);E.show(eel);DB.show(db);showg(G.pail,pail is not None)
    if pail is not None:G.pail.matrix_world=Matrix.Translation(pail);G.level(lev);G.bail.rotation_euler=(D2(104),0,0)
    showg(G.sack,sk is not None)
    if CR:CR.show(False)
def sackat(x,y,z,yaw,op,sale=1,fall=0,rz=0,rx=0):G.sack.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(rx),4,'X');G.sackst(op,sale,fall)
def headto(p,yaw=0,pitch=0,**k):
    """skull origin at world point p; angles are relative to the body"""
    M_=E.pos('spine_03')+E.glob('spine_03')@(E.head['neck_01']-E.head['spine_03']);q=E.inv@Vector(p)-M_;return dict(head=(-q.y,q.z,q.x),yaw=yaw,pitch=pitch,**k)
def kneel(x,y,yaw,lean=50,th=-38,g=.145):
    E.put(x,y,yaw,z=0,lean=lean,legs=(th,90-th),spread=60)
    for k in'lr':E.R['foot_'+k]=Matrix.Rotation(D2(52),3,'X')
    z=g+.075-E.pos('calf_l').z;E.arm.matrix_world=Matrix.Translation((0,0,z))@E.arm.matrix_world;E.inv=E.arm.matrix_world.inverted();E.ri=E.inv.to_3x3()
def standE(x,y,yaw,lean=0,z=None,twist=0):E.put(x,y,yaw,z=-E.floor+(gz(x) if z is None else z),lean=lean,twist=twist);E.sides()
def carry(k='r',lev=3,swing=0,p=None):
    g=E.grip(k);G.bail.rotation_euler=(0,0,0);G.pail.matrix_world=Matrix.Translation(g)@Matrix.Rotation(E.arm.matrix_world.to_euler().z,4,'Z')@Matrix.Rotation(swing,4,'X')@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Translation((0,0,-.402))
def holdpail(k='r',swing=0,lev=3):
    g_=-1 if k=='r' else 1;E.reach(k,(.33*g_,-.06-.05*swing,E.pz-.02),pole=(g_,.9,0),hand=(0,-.12,-1));E.curl(k,62);carry(k,lev,.12*swing)
def mouthbills(n=3,op=.3):
    H=E.fh.H
    for i in range(n):BL[i].hide_render=False;BL[i].matrix_world=H@Matrix.Translation((.012*(i-1),-.235-.012*i,-.012-.006*i))@Matrix.Rotation(D2(20*(i-1)),4,'Z')@Matrix.Rotation(D2(16*(i-1)),4,'Y')
D1=DRAINS[1]
# ---------------- shots
def s_wide(t):
    base('wide',pail=(0,0,0),lev=0);u=min(t,1.9)-.25*ss(1.4,1.9,t);v=.85;d=v*u;y=D1-1.55+d;st=ss(1.55,1.95,t);ph=walk(E,-.55,y,180,d,L=.46,lift=.05,lean=6+4*st,amp=1-st,arms=1);holdpail('r',ph*(1-st))
    sn=ss(2.0,2.2,t);E.done(t,head=(.12+.05*sn+.03*math.sin(t*3.6)*(1-st),.24-.10*ss(2.7,3.2,t),-.02+.12*ss(2.6,3.1,t)),yaw=-38*ss(2.5,3.0,t)*-1*-1,pitch=14+34*ss(2.6,3.1,t)-16*sn*(1-ss(2.5,2.8,t)),sniff=abs(math.sin(t*13))*sn*(t<2.8),lid=.44)
    cam((3.1-.10*t,D1-3.6+.10*t,1.35),(-.35,D1-.05,1.02),37,focus=(-.5,y,1.4),fs=4,t=t)
def s_pit(t):
    base('pit',eel=False);PITL[3].hide_render=False;cam((.33,D1-.34+.03*t,.50-.05*t),(.33,D1+.03,-.95),33,focus=(.33,D1,-.93),fs=5,t=t)
def s_cu(t):
    base('cu');standE(-.40,D1,90,lean=14);b=ss(1.15,1.35,t)*(1-ss(1.5,1.7,t));E.done(t,say='e2',off=.75,head=(.16+.02*math.sin(t*1.6),.24,.0),pitch=24-14*ss(.25,.6,t),yaw=8,lid=.42+.5*b)
    key((1.5,D1-1.6,2.1),(0,D1,1.5),16);cam((1.42-.03*t,D1-.86,1.86),(-.10,D1,1.88),50,focus=E.fh.tip(),fs=3.6,t=t)
def drainhead(dy,z,x=.33,t=0,op=0,wob=0,kx=-.50,lean=58,**k):
    kneel(kx,dy,90,lean=lean)
    for q,g in(('l',1),('r',-1)):E.hand(q,(-.03+.0*g,dy+.40*g,.185),d=(1,.12*g,-.25),curl=6,pole=(-.2,.8*g,.5))
    E.done(t,open=op,**headto((x+.012*math.sin(t*9)*wob,dy+.012*math.cos(t*7)*wob,z),pitch=90,yaw=0,**k))
def s_below(t):
    base('below');PITL[1].hide_render=False;u=ss(.35,1.15,t)-.22*ss(1.75,2.05,t)*(1-ss(2.2,2.4,t))-1.1*ss(2.65,3.1,t);dy=D1+.03-(.385/4 if 0 else 0);op=.95*ss(.9,1.35,t)*(1-ss(1.68,1.80,t))
    z=.42-.50*u-.13*ss(1.45,1.75,t)*(1-ss(2.5,2.9,t));drainhead(DGAP,z,t=t,op=op,wob=ss(.4,.8,t),lid=.30,big=(1,1))
    for i in range(3):
        BL[i].hide_render=False
        if t<1.72:setmat(BL[i],(.33+.025*(i-1),DGAP+.02*i-.02,-.60+.006*i),(.3*i,.25*(i-1),i*.7))
        else:BL[i].matrix_world=E.fh.H@Matrix.Translation((.018*(i-1),-.225,-.010))@Matrix.Rotation(D2(22*(i-1)),4,'Z')@Matrix.Rotation(D2(14*(i-1)),4,'Y')
    cam((.33+.13,DGAP-.17,-.86),(.33,DGAP+.015,-.05),17,focus=(.33,DGAP,-.42),fs=5.6,t=t,shake=.5*ss(1.68,1.72,t)*(1-ss(1.8,2.1,t)))
DGAP=D1+.5*(2*DH-.07)/4
def s_neck(t):
    base('neck',pail=(-.26,D1-.78,.145),lev=1);w=math.sin(t*8);z=-.10+.05*w+.02*math.sin(t*19);drainhead(DGAP,z,t=t,wob=1.4,lean=58+2*w)
    cam((2.3-.05*t,D1-1.75,.52),(-.02,D1+.02,.42),38,focus=(.1,D1,.35),fs=4,t=t)
def s_spit(t):
    P=Vector((-.30,D1-.70,.145));base('spit',pail=P,lev=1 if t<1.05 else 2);kneel(-.70,D1-.45,55,lean=30);E.sides();h=P+Vector((-.33,.12,.50+.10*(1-ss(.1,.5,t))+.06*ss(1.2,1.6,t)))
    d=(P+Vector((0,0,.2)))-h;op=.75*ss(.62,.82,t)*(1-ss(1.35,1.6,t));E.done(t,open=op,**headto(h,yaw=math.degrees(math.atan2(d.x,-d.y))-55,pitch=36,lid=.40))
    m=E.fh.H@Vector((0,-.215,-.01))
    for i in range(3):
        if t<.80:BL[i].hide_render=False;BL[i].matrix_world=E.fh.H@Matrix.Translation((.018*(i-1),-.235,-.008))@Matrix.Rotation(D2(22*(i-1)),4,'Z')@Matrix.Rotation(D2(14*(i-1)),4,'Y')
        elif t<1.10:q=(t-.8-.03*i)/.24;setmat(BL[i],m.lerp(P+Vector((.02*(i-1),0,.17)),max(0,min(1,q)))+Vector((0,0,.03*math.sin(3.1*max(0,min(1,q))))),(q*2,i,q+i))
    r=random.Random(4)
    for i,o in enumerate(CN[:20]):
        q=(t-.74-.022*i)/.22;tx,ty=r.uniform(-.07,.07),r.uniform(-.07,.07)
        if 0<=q<=1:setmat(o,m.lerp(P+Vector((tx,ty,.16)),q)-Vector((0,0,.05*(q*q-q))),(q*9+i,i,0))
    cam((.80,D1-1.65+.03*t,.92),(-.38,D1-.62,.47),40,focus=(P.x-.1,P.y,.45),fs=3.6,t=t)
MT=[(0,0,1),(.8,1,2),(1.6,2,3)]
def s_mont(t):
    i=2 if t>=1.6 else 1 if t>=.8 else 0;q=t-MT[i][0];dy=DRAINS[i];g=dy+.5*(2*DH-.07)/4;base('mont',pail=(-.24,dy-.80,.145),lev=MT[i][2]);k=math.sin(q*11);z=-.08+.05*k;up=0
    if i==2:z=.10+.42*ss(.05,.35,q);
    drainhead(g,z,t=t,wob=1.2 if i<2 else .2,lean=58+3*k*(i<2),lid=.4)
    if i==2:mouthbills(3)
    c=[((2.6,dy+2.1,.85),(-.05,dy,.45),40),((.95,dy+1.55,1.75),(.0,dy-.12,.25),32),((1.75,dy-1.35,.42),(.02,dy-.1,.42),36)][i];cam(c[0],c[1],c[2],focus=(.0,dy,.4),fs=4,t=t)
def s_count(t):
    base('count',pail=(0,0,0),lev=3);standE(-.75,D1+.2,60);
    for k,g in(('l',1),('r',-1)):
        a=Vector((-.75,D1+.2,0));f=Vector((math.sin(D2(60)),-math.cos(D2(60)),0));l=Vector((math.cos(D2(60)),math.sin(D2(60)),0));c=a+f*.36;E.hand(k,Vector((c.x,c.y,1.13))+l*.135*g,d=f*.9-l*.45*g+Vector((0,0,-.15)),curl=22,pole=(l*g-Vector((0,0,.9))))
    G.pail.matrix_world=Matrix.Translation((c.x,c.y,1.02))@Matrix.Rotation(D2(60),4,'Z')
    T=2.55;up=ss(.35,.7,t)*(1-ss(2.15,2.4,t));E.done(t,say='e3' if t<T-.2 else 'e4',off=.65 if t<T-.2 else T,head=(.16,.27,0),pitch=36-28*up,yaw=0,lid=.44)
    TT.hide_render=False;TT.matrix_world=Matrix.Translation((c.x+.035,c.y-.045,1.02+.262))@Matrix.Rotation(1.0,4,'X')@Matrix.Scale(1.9,4)
    key((1.2,D1-2.0,2.2),(-.4,D1,1.4),18);cam((1.05-.05*t,D1-1.75,1.78),(-.50,D1+.06,1.60),40,focus=E.fh.tip(),fs=3.4,t=t)
def s_door(t):
    base('door',pail=(0,0,0),lev=3);d=.85*t;ph=walk(E,7.75+d,-.10,90,d,L=.46,lift=.05,lean=4);holdpail('r',ph);E.done(t,head=(.12+.03*math.sin(t*3.8),.27,0),pitch=4,sniff=abs(math.sin(t*14))*ss(.8,1,t));cam((5.9,-2.7+.05*t,1.45),(XF-.7,.05,1.85),26,focus=(8.6,-.1,1.6),fs=5,t=t)
EY=SY-.52
def debpose(t,say=None,off=0,look=(0,2),lean=0,dx=.05,**f):
    DB.put(SX+dx,1.06,0,look=look,lean=lean)
    for k,g in(('l',1),('r',-1)):DB.hand(k,(SX+.05+.24*g,.60,1.035),d=(-.25*g,-1,-.12),curl=8,pole=(g,.6,-.2))
    DB.apply(talkface(say,t,off,.7,**f));DB.tag.matrix_world=DB.arm.matrix_world@Matrix.Translation(DB.pos('spine_03'))@DB.glob('spine_03').to_4x4()@Matrix.Translation(-DB.head['spine_03'])@DB.tag_rest
def eelshop(t,**k):
    E.put(SX-.0,EY,180,z=-E.floor,lean=3)
    for q,g in(('l',1),('r',-1)):E.hand(q,(SX-.27*g,-.02,1.03),d=(.1*g,1,-.1),curl=8,pole=(-g,-.4,-.6))
    E.done(t,**k)
def s_shop(t):
    base('shop',db=True,pail=(SX+.52,.20,.985),lev=3);d=ss(.0,.42,t)
    if t<.45:G.pail.location.z+=.30*(1-ss(.0,.22,t));
    eelshop(t,say='e5',off=.95,head=(.16,.26,0),pitch=6,yaw=6);
    if t<.8:
        u=1-ss(.35,.75,t);p=Vector((SX+.27,-.02,1.03)).lerp(Vector((SX+.52,.17,1.385+.30*(1-ss(0,.22,t)))),u)
        E.hold('l' if 0 else 'r',p,d=(.35,1,-.25),curl=8+45*u,pole=(1,-.4,-.6));E.done(t,head=(.16,.26,0),pitch=6,yaw=6)
    debpose(t,look=(-14*(t<1.0)*1.0+0,8-6*ss(.8,1.1,t)));cam((SX-2.35+.05*t,-1.15,1.72),(SX+.16,.22,1.56),28,focus=(SX,-.4,1.8),fs=5,t=t)
def s_deb1(t):
    base('deb1',db=True,pail=(SX+.52,.20,.985),lev=3);eelshop(t,head=(.16,.26,0),pitch=4);u=ss(.15,.35,t)*(1-ss(.6,.85,t));debpose(t,'k1',1.0,look=(-26*u*-1,14*u+2),browInnerUp=.35*ss(.9,1.1,t),browDown=.0)
    cam((SX-.62,-1.12+.03*t,1.72),(SX+.12,1.0,1.47),50,focus=(SX+.05,.98,1.55),fs=3,t=t)
def s_all(t):
    base('all',pail=(SX+.52,.20,.985),lev=3);eelshop(t,say='e6',off=.45,head=(.17,.25,0),pitch=5,lid=.44+.5*(ss(1.25,1.33,t)*(1-ss(1.42,1.5,t))));cam((SX+.42,.92-.03*t,1.58),(SX+.0,-.45,1.60),44,focus=E.fh.tip(),fs=3.4,t=t)
def s_slam(t):
    T=.42;q=max(0,t-T);z=.985+(1.1*(1-(t/T)**2) if t<T else .02*abs(math.sin(q*16))*math.exp(-q*8));base('slam',sk=1,db=True);sackat(SX+.32,.28,z,-24,False);E.show(True);E.put(SX+.0,EY-.35,180,z=-E.floor,lean=0);E.sides();j=math.exp(-q*5)*math.sin(q*22)*(t>T);E.done(t,head=(.14-.03*ss(T,T+.1,t),.28+.02*j,0),pitch=6-10*j)
    debpose(t,'k2',1.05,look=(4,3),dx=-.10);
    for k,g in(('l',1),('r',-1)):DB.hand(k,(SX+.27+.21*g,.50,z+.40),d=(-.5*g,-.9,.0),curl=14,pole=(g,.6,-.2))
    debpose_apply(t);cam((SX-1.02,-1.45+.04*t,1.58),(SX+.12,.40,1.42),33,focus=(SX,.15,1.35),fs=4.5,t=t,shake=.9*(t>T)*math.exp(-q*7))
def debpose_apply(t):DB.apply(talkface('k2',t,1.05,.7))
SKY=BY+.62;EB=BY-.18
def sitE(t,lean=4,x=None):E.put(BX-.16,EB,90,sit=True,z=.145+.575-E.pz-.0,lean=lean,spread=9);[E.hand(k,(BX+.22,EB+.155*g,.145+.64),d=(1,0,-.28),curl=10,pole=(-.4,.8*g,-.4)) for k,g in(('l',1),('r',-1))]
def sackb(fall=0,sale=1):sackat(BX-.17,SKY,.145+.452,90,True,sale,fall)
def handful(k='l',n=4,on=True):
    g=E.grip(k)
    for i in range(n):setmat(HB[i],g+Vector((.020*(i-1.5),.018*(i%2),.016*i-.012)),(i,1.2*i,i*2.),1);HB[i].scale=(.052,)*3
def MW(z=0,f=-.262):return E.fh.H@Vector((0,f,z))
def s_bench(t):
    base('bench',sk=1);sackb();sitE(t);u=ss(1.55,2.15,t);v=ss(2.5,3.1,t);hd=dict(head=(.13,.26,.03*u),pitch=6+8*u*(1-v),yaw=26*u*(1-v),lid=.44);inb=Vector((BX-.12,SKY-.10,.145+.45+.70-.10*math.sin(math.pi*min(1,u*1.0))));out=Vector((BX+.33,EB+.10,.145+1.18))
    p=Vector((BX+.22,EB+.155,.145+.64)).lerp(inb,u).lerp(out,v)
    if u>0:E.hold('l',p,d=(.35+.4*v,.9*(1-v)-.25*v,-.65*(1-v)+.5*v),curl=26+20*v,pole=(-.3,.7,-.8))
    E.done(t,say='e7',off=.55,**hd)
    if v>.02:handful('l')
    cam((2.45-.06*t,BY-1.05,1.22),(BX,BY+.12,1.02),40,focus=(BX,EB,1.4),fs=4.2,t=t)
def s_chew(t):
    base('chew');sitE(t);tip=Vector((BX+.27,EB+.01,1.52));a=ss(0,.35,t);b=ss(.62,1.0,t);op=.85*ss(.05,.3,t)*(1-ss(.52,.66,t));c=0
    if t>.8:s_=max(0,1-ss(1.9,2.7,t));c=.17*(.5-.5*math.cos((t-.8)*(9.5-1.5*ss(1.5,2.5,t))))*s_
    E.done(t,open=max(op,c),head=(.13,.25,0),pitch=4,yaw=10,lid=.40-.14*ss(2.35,2.75,t),gaze=(0,0));m=MW(-.02,-.21)
    if b<1:
        p=m.lerp(Vector((BX+.33,EB+.10,1.325)),max(1-a,b));E.hold('l',p,d=(-.75,.0,.45),curl=36,pole=(-.1,.9,-.7));E.done(t,open=max(op,c),head=(.13,.25,0),pitch=4,yaw=10,lid=.40)
        if t<.55:handful('l')
    key((1.5,BY-1.6,2.0),(BX,BY,1.5),12);cam((.92-.03*t,BY-.95,1.50),(BX+.13,EB,1.53),62,focus=(BX+.2,EB,1.55),fs=3.4,t=t)
def s_goo(t):
    base('goo');sitE(t);p=Vector((BX+.40,EB+.02,1.30));u=ss(.5,1.3,t);E.hold('l',p,d=(.35,-.75,.62),curl=30,thumb=14,pole=(-.3,.9,-.6));E.hold('r',p+Vector((.0,-.055-.075*u,.006)),d=(.35,.75,.62),curl=34,thumb=14,pole=(-.3,-.9,-.6));E.done(t,head=(.13,.27,0),pitch=30)
    g=E.grip('l');g2=E.grip('r');setmat(HB[0],g+Vector((0,-.004,-.004)),(.0,.2,1.5),.050);HB[0].scale=(.050,)*3
    string(g+Vector((0,-.012,.018)),g2+Vector((0,.004,0)),sag=.004+.016*u,r=.0042-.0016*u);cam((BX+.86,EB-.10+.015*t,1.44),(BX+.38,EB-.035,1.315),62,focus=g,fs=4,t=t)
def s_label(t):
    base('label',eel=True,sk=1);f=max(0,t-.75);sackb(fall=(f/.42)**1.6 if f>0 else .10*ss(.3,.7,t)*0,sale=1 if f<.62 else 0);sitE(t);E.done(t,head=(.13,.26,0),pitch=10,yaw=20)
    cam((BX+1.12-.05*t,SKY-.10,.145+.45+.36),(BX-.05,SKY,.145+.45+.29),44,focus=(BX,SKY,.9),fs=5,t=t)
def s_dang(t):
    base('dang');sitE(t);b=ss(.35,.5,t)*(1-ss(.62,.78,t));E.done(t,say='e8',off=1.05,head=(.13,.25,0),pitch=4+8*ss(2.0,2.5,t),yaw=30-32*ss(.15,.5,t),lid=.42+.5*b)
    key((1.5,BY-1.6,2.0),(BX,BY,1.5),12);cam((1.0-.05*t,EB-.42,1.52),(BX+.08,EB,1.49),56,focus=E.fh.tip(),fs=3.4,t=t)
CS=2.0;KX=-2.25;KY=BY-.05
def tuck(V,n,y):
    '''keep the shoulder ends of the sleeves out of the open mouth'''
    if n!='limbs':return V
    V=V.copy();q=(V[:,1]-y)/CS;m=(V[:,0]<KX+.36*CS)&(V[:,2]<.145+.60*CS)&(abs(q)<.37);V[m,1]=y+np.where(q[m]>=0,1,-1)*.37*CS;return V
def crab(y=KY,x=KX,say=None,off=0,t=0,mouth=0,**k):
    if say:
        T=TR[say];i=(t-off)*FPS
        if 0<=i<len(T)-1:q=T[int(i)];mouth=max(mouth,min(.5,q['jawOpen']/.22*.34+.16*q.get('aa_02',0)))
    CR.show(True)
    if not k.get('look'):k['look']=tuple(E.fh.tip())
    CR.pose(x,y,yaw=90,s=CS,z=.145,t=t,mouth=mouth,dist=y+9,warp=lambda V,n:tuck(V,n,y),**k)
def held(P,t,pitch=0,kick=1,dy=0,**k):
    """eel hanging from world point P (between the shoulder blades)"""
    a=math.sin(t*13)*kick;b=math.sin(t*13+2.3)*kick;E.put(0,0,90,z=0,pitch=pitch,legs=(-10,20));R3=E.arm.matrix_world.to_3x3()
    E.rot('thigh_l',x=-22+26*a,y=-6);E.rot('thigh_r',x=-22+26*b,y=6);E.rot('calf_l',x=32+22*b);E.rot('calf_r',x=32+22*a)
    q=E.arm.matrix_world@(E.pos('spine_03')+Vector((0,.10,.08)));E.arm.matrix_world=Matrix.Translation(Vector(P)-q)@E.arm.matrix_world;E.inv=E.arm.matrix_world.inverted();E.ri=E.inv.to_3x3()
    for q,g in(('l',1),('r',-1)):E.reach(q,(.36*g+.03*a*g,-.22-.06*b,E.pz+.34+.08*a*g),pole=(g,.6,-.4),hand=(.3*g,-.6,.5));E.curl(q,14)
    E.done(t,**k)
SHOE=None
def shoe(show=True):
    global SHOE
    if SHOE is None:
        o=E.objs['shoes05'];me=o.data;co=np.array([v.co[:] for v in me.vertices]);f=[list(p.vertices) for p in me.polygons if co[p.vertices[0],0]>0];uv=[tuple(me.uv_layers[0].data[l].uv) for p in me.polygons if co[p.vertices[0],0]>0 for l in p.loop_indices];u=np.unique([i for q in f for i in q]);rm={int(i):j for j,i in enumerate(u)};c=co[u];c-=np.array([c[:,0].mean(),c[:,1].mean(),c[:,2].min()]);SHOE=new('shoe1',c,[[rm[i] for i in q] for q in f],me.materials[0],True,uv)
    SHOE.hide_render=not show
def eats(t,t0,op_=1):
    """one more handful from the sack; returns extra head args"""
    q=t-t0;u=ss(0,.45,q);v=ss(.6,1.15,q);w=ss(1.3,1.7,q);inb=Vector((BX-.12,SKY-.10,1.25));rest=Vector((BX+.22,EB+.155,.785));op=.8*ss(.9,1.15,q)*(1-ss(1.3,1.45,q));c=.16*(.5-.5*math.cos(q*9))*(q>1.45)
    E.done(t,open=op,head=(.13,.25,0),pitch=6,yaw=20*u*(1-v));m=MW(-.02,-.21);p=rest.lerp(inb,u).lerp(m,v).lerp(rest,w);E.hold('l',p,d=Vector((.35,.9,-.65)).lerp(Vector((-.75,0,.45)),v).lerp(Vector((1,0,-.28)),w),curl=30,pole=(-.3,.8,-.7));return dict(open=max(op,c),head=(.13,.25,0),pitch=6,yaw=20*u*(1-v)),(.5<q<1.35)
def s_loom(t):
    base('loom',sk=1);sackb(1.0,0);sitE(t);k,h=eats(t,.25);E.done(t,**k)
    if h:handful('l')
    y=KY-6.0*(1-ss(1.0,2.75,t));CR and crab(y,t=t,look=(BX+.6,BY+.4,.9) if t<2.7 else None,mouth=.04)
    cam((5.0-.08*t,BY-.9,1.05),(BX-.4,BY+.10,1.50),37,focus=(BX,BY,1.3),fs=5.6,t=t)
def s_aye(t):
    base('aye',eel=False)
    crab(t=t,say='c1',off=1.15,look=(BX-.1,SKY,1.1) if t<.8 else (BX+1.6,BY-.6,1.75),lid=.5-.18*ss(.75,1.0,t),brow=.25*ss(.8,1.1,t));key((1.2,BY-2.2,2.6),(KX+1,BY,1.7),40,1.6);cam((1.75-.10*t,BY-.95,1.55),(KX+.7,BY+.02,1.72),40,focus=(KX+1.0,BY,1.8),fs=4.5,t=t)
def s_boog(t):
    base('boog',sk=1);sackb(1.0,0);sitE(t);u=ss(.15,.65,t);E.done(t,say='e9',off=1.0,head=(.12-.03*u,.27,.0),pitch=6-44*u,yaw=0+60*u*0,lid=.44-.1*u)
    if CR:crab(t=t,mouth=.10,lid=.45)
    cam((1.05-.03*t,EB-.50,1.32),(BX+.05,EB+.02,1.55),42,focus=E.fh.tip(),fs=4,t=t)
GP=Vector((BX-.22,EB,1.42))
def s_grab(t):
    base('grab',sk=1);sackb(1.0,0);u=ss(.1,.6,t);op=1-.72*ss(.62,.74,t);l=ss(1.05,1.9,t);P=GP+Vector((-.05*l,-.10*l,.75*l))
    if t<1.05:
        sitE(t);E.done(t,head=(.10,.27,0),pitch=-38+20*ss(.65,.8,t),lid=.36-.2*ss(.66,.75,t));p=GP+Vector((-.05,-.35,.85))*(1-u)
    else:held(P,t,pitch=8*l,kick=l,head=(.14,.25,0),pitch_=0,lid=.2) if 0 else held(P,t,kick=l,head=(.14,.25,0),lid=.2);p=P
    crab(t=t,mouth=.12+.2*l,r=dict(p=tuple(p),d=(.45,.5,-.7),open=op,pole=(-1,.1,-.1)),brow=0);cam((3.0-.05*t,BY-2.0,1.35),(BX-.6,BY+.05,1.72),30,focus=(BX,EB,1.6),fs=5,t=t,shake=.35*(.62<t<.95))
def s_eat(t):
    base('eat',sk=1);sackb(1.0,0);a=ss(0,.75,t);b=ss(.75,1.25,t);c=ss(1.95,2.45,t);m0=Vector((KX+.70,KY,1.20));P=(GP+Vector((-.05,-.10,.75))).lerp(m0+Vector((.92,0,.0)),a)-Vector((1.22*b+1.25*c,0,0));sh=c>.98
    held(P,t,pitch=-84*a,kick=1.0+.5*b,head=(.10-.02*a,.30+.05*a,0),pitch_=0,open=.9*ss(.15,.35,t)*(1-ss(1.2,1.3,t)),lid=.15) if 0 else held(P,t,pitch=-84*a,kick=1.0+.5*b,head=(.10,.32,0),open=.9*ss(.15,.35,t),lid=.15)
    E.show(not sh);mo=max(ss(.2,.6,t)*(1-.62*ss(1.25,1.36,t))+.30*ss(1.8,1.95,t),0)*(1-ss(2.42,2.55,t));g=P+Vector((.0,0,0)) if a<1 else P+Vector((.55,0,.0))
    gp=P+Vector((.42*a,-.02,.05+.10*a));rel=ss(.85,1.2,t);gp=gp.lerp(Vector((KX+1.05,KY-1.15,1.0)),rel)
    crab(t=t,mouth=mo,r=dict(p=tuple(gp),d=(-.2-.3*a+.8*rel,.35,-.8+.7*rel),open=.28+.5*rel,pole=(-1,.1,-.1)),look=(P.x+.8,P.y,P.z) if not sh else (BX+2.5,BY-1.5,1.6),chew=(t-2.55)*8 if t>2.55 else None,lid=.45)
    cam((2.9-.06*t,BY-2.5,1.55),(BX-.75,BY+.02,1.55),29,focus=(BX-.6,BY,1.5),fs=5.6,t=t,shake=.5*(1.28<t<1.6))
def s_after(t):
    base('after',eel=False,sk=1);sackb(1.0,0);shoe();SHOE.matrix_world=Matrix.Translation((.30,EB-.15,0.0))@Matrix.Rotation(D2(130),4,'Z') if 0 else Matrix.Translation((-.17,EB-.25,.145))@Matrix.Rotation(D2(60),4,'Z')
    u=ss(2.55,3.05,t);v=ss(3.15,3.8,t);S0=Vector((BX-.17,SKY,.145+.452));L=Vector((-.25*v,-.15*v,.75*v));g=S0+Vector((0,.0,.62))+L;p=Vector((BX-.3,SKY+.9,1.1)).lerp(g,u)
    sackat(S0.x+L.x,S0.y+L.y,S0.z+L.z,90,True,0,1);crab(t=t,say='c2',off=1.35,chew=t*8 if t<1.15 else None,look=(1.9,BY-.6,1.5) if t<2.4 else tuple(S0+Vector((0,0,.7))+L),l=dict(p=tuple(p),d=(.3,-.2,-.9),open=.9-.65*ss(2.95,3.12,t)),mouth=.02+.5*v)
    cam((3.5-.10*t,BY-1.5,1.0),(BX-.55,BY+.12,1.28),30,focus=(BX,BY,1.2),fs=6,t=t)
SHOTS=[('wide',3.9,s_wide),('pit',2.0,s_pit),('cu',3.1,s_cu),('below',3.2,s_below),('neck',2.2,s_neck),('spit',2.2,s_spit),('mont',2.4,s_mont),('count',4.0,s_count),('door',2.4,s_door),('shop',4.0,s_shop),('deb1',2.4,s_deb1),('all',1.8,s_all),('slam',2.7,s_slam),('bench',3.4,s_bench),('chew',3.4,s_chew),('goo',2.0,s_goo),('label',2.3,s_label),('dang',2.9,s_dang),('loom',3.8,s_loom),('aye',3.2,s_aye),('boog',2.6,s_boog),('grab',2.2,s_grab),('eat',3.6,s_eat),('after',4.0,s_after)]
def s_out(t):
    base('out',eel=False);cam((XF-.1,.0,1.7),(XN,.0,2.3),18,fs=1.2,focus=(XF-2,0,1.7))
if os.environ.get('OUT'):SHOTS=[('out',1,s_out)]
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
