import sys,os,time;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from posters import *
if os.environ.get('NOTEX'):Image.Image.save=lambda *a,**k:None
G=build();FILL=lights();FILL.hide_render=True;postertex();BOARD=board()
s_=bpy.context.scene;s_.view_settings.view_transform='AgX'
FN=Fin();exec(open('~/w/burn.py').read())
MOM,K1,K2=family();FAM=(MOM,K1,K2);BURN(1)
PA,PA2,PB,PC,PD=Poster('pA',1),Poster('pA',2),Poster('pB',3),Poster('pC',4),Poster('pD',5,.42,.566);PE=Poster('pE',6);PT=Poster('pB',7,bend=.05);PF=Poster('pF',8,4.6,6.2);PG=Poster('pG',9);PC2=Poster('pC',10);MILK=Milk();PS=(PA,PA2,PB,PC,PD,PE,PT,PF,PG,PC2);SG=Stapler()
for i,(x,y,r) in enumerate([(W-1.0,-19.5,0),(W-1.0,-11.6,0),(1.0,8.2,1),(1.0,14.6,1),(W-1.0,4.5,0),(W-1.0,16,0),(1.0,23,1)]):G.cars[i].location=(x,y,0);G.cars[i].rotation_euler=(0,0,math.pi*r)
for o in s_.objects:
    if o.name.startswith('bin'):o.hide_render=True
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
KEY=light('key','AREA',(0,0,0),(0,1,0),0,(1,.88,.74),size=1.1);KEY.visible_glossy=False
PL=light('pl','POINT',(0,0,0),(0,0,1),0,(1,.42,.11),shadow_soft_size=.08)
GD=.145
for o in s_.objects:
    if o.type=='MESH':o.pass_index=0
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
for a in FAM:
    for o in list(a.objs.values())+a.xt:o.pass_index=2
for o in SG.b+[SG.h]+[o for c in CG for o in c.ob]:o.pass_index=2
def cam(loc,tgt,lens,focus=None,fs=2.8,t=0,shake=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((0,math.sin(t*47),math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def key(loc,tgt,en,sz=1.1):KEY.hide_render=False;KEY.location=loc;KEY.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();KEY.data.energy=en;KEY.data.size=sz
def start(fam=0,fin=0):
    FXL.clear();KEY.hide_render=PL.hide_render=True;SG.hide();SG.a=math.pi/2;MILK.hide();G.opn.hide_render=False;FN.show(fin)
    for a in FAM:a.show(fam)
    for p in PS:p.hide();p.ob.pass_index=0
    for c in CG:c.off()
    for l in FL_:l.hide_render=not fin;l.visible_glossy=False
    for o in BOARD:o.hide_render=False
SZ=1.53
def noboard():
    for o in BOARD+[o for p in PS for o in [p.ob]+p.st]:o.hide_render=True
def slot(i):return wallM(BDX+.006,BDY+(-.74,0,.74)[i],SZ,(-1.2,.9,-.6)[i])
PIL=wallM(-3.555,-11.1,1.54,1.);WIN=wallM(-3.80,-12.35,1.54,-1.5)
def smokes(p,s=.5,k=2):
    for u,v in((.2,-.80),(-.85,.1),(.82,.35))[:k]:fx('smoke',p.p(u,v),s)
def burnt(p,M_,k=.80,s=0,em=0):
    p.at(M_,k,em)
    if s:smokes(p,s)
def burn(p,M_,t,t0,d=1.7,g=1.,k1=.80):
    """burning: flames follow the rim of the hole"""
    u=max(0,min(1,(t-t0)/d));k=-.22+(k1+.22)*u**.8 if t>t0 else -1.;on=ss(0,.12,u)*(1-ss(.86,1.,u));p.at(M_,k,6*ss(0,.05,u)*(1-.92*ss(.9,1.,u)) if t>t0 else 0,.006*on,t)
    if t<=t0:return
    r=max(.06,k)
    if on>.02:
        fx('pfire',p.p(0,-r,-.03),on*g,w=.23*max(.12,r))
        for q in(-1,1):fx('pfire',p.p(q*r*.95,-.15*r,-.03),on*g*.8,w=.035);fx('pfire',p.p(q*r*.9,.45*r,-.03),on*g*.7,w=.03)
        fx('pfire',p.p(0,r,-.03),on*g*.9,w=.18*r);fx('embers',p.p(0,0,-.05),1)
        PL.hide_render=False;PL.location=p.p(0,-.1,-.22);PL.data.energy=4.5*on*g*(1+.25*math.sin(t*31)+.15*math.sin(t*53))
    else:smokes(p,.8,3)
def base(a,x,y,yaw,look=(0,0),lean=2,drop=0,twist=0,t=0):
    c=getattr(a,'sc',1) if a is not FN else 1.;Actor.put(a,x,y,yaw,z=GD-(a.floor+drop)*c,look=(look[0]+1.2*math.sin(t*.8+x*3),look[1]+13+1.0*math.sin(t*1.2+y)),lean=lean+.4*math.sin(t*1.7+y*2),twist=twist)
    if c!=1:a.arm.matrix_world=a.arm.matrix_world@Matrix.Scale(c,4);a.inv=a.arm.matrix_world.inverted();a.ri=a.inv.to_3x3().normalized()
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=Vector(ank)-a;D=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=Vector(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.58,lift=.08,drop=.035,amp=1.,arms=1,**kw):
    c=s.sc if s in FAM else 1.;d=d/c;ph=math.sin(2*math.pi*(d/(2*L)+.25));dr=drop*amp+.012*amp*math.cos(4*math.pi*d/(2*L));base(s,x,y,yaw,drop=dr,twist=5*ph*amp,**kw)
    for k,off in(('l',0),('r',.5)):
        q_=d/(2*L)+off;n=math.floor(q_);u=q_-n;D=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D+=2*L*q*q*(3-2*q);up=math.sin(math.pi*q);pt=32*math.sin(math.pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;an=s.head['foot_'+k];leg(s,k,(an.x,an.y-D*amp,an.z+dr+lift*up*amp+.05*max(0,pt)/26*amp),pt)
    for k,g in(('l',1),('r',-1)):
        q=ph*g*amp*arms;s.reach(k,(.31*g,-.05-.17*q,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
def stopwalk(t,v,t1,d0):
    """distance walked at speed v, easing to a stop at t1 after d0 metres; returns distance and gait size"""
    if t>=t1:return d0,0.
    T_=.45;r=t1-t;return d0-(v*(r-T_/2) if r>T_ else v*r*r/(2*T_)),min(1.,r/T_)
def fin(t,x,y,yaw=0,look=(0,0),say=None,off=0,lean=2,arms=None,cig=True,L=.075,gait=None,g=1.,sp=.25,**k):
    if gait:walk(FN,x,y,yaw,gait[0],amp=gait[1],look=look,lean=lean,t=t)
    else:base(FN,x,y,yaw,look,lean,t=t);FN.sides()
    if arms:arms()
    FN.done(t,say,off,**k);burning(t,1,g)
    for l,m in zip(FL_,(1.9,.9,.9)):l.data.energy*=m
    if cig:mcig(0,L=L,ash=.6,off=(.012,0),sp=sp)
def per(a,t,x,y,yaw,look=(0,0),say=None,off=0,arms=None,lean=2,gait=None,**k):
    if gait:walk(a,x,y,yaw,gait[0],L=.52,amp=gait[1],look=look,lean=lean,t=t)
    else:base(a,x,y,yaw,look,lean,t=t);a.sides()
    if arms:arms()
    a.done(t,say,off,**k)
def pressing(t,ks):return max([max(0,1-abs(t-k)/.09) for k in ks]+[0])
# ================= shots
def s_put(t):
    start(1);PA.at(slot(0));y=BDY-.74
    per(MOM,t,-2.10,y-.20,-90,(8+34*ss(1.75,2.1,t),2-6*ss(1.75,2.1,t)),'m1',1.75,staple(PA,t,(.45,1.15)))
    per(K1,t,-1.72,y+.72,-112,(-14+10*ss(2.2,2.6,t),0));per(K2,t,-1.42,y+1.25,-112,(-20,-6))
    key((.2,-9.2,2.6),(-1.9,y,1.4),60,1.6);cam((.42-.05*t,-9.55+.06*t,1.52),(-1.95,-6.35,1.33),33,focus=(-1.98,y-.1,1.5),fs=4,t=t)
def s_back(t):
    start(1);burnt(PA,slot(0),.80,.55,1.3);y=BDY-.74;v=.95;D=1.62;d,a=stopwalk(t,v,1.9,D);r=D-d
    f=(-1.62,-.34);n=math.hypot(*f);yw=math.degrees(math.atan2(f[0],-f[1]))
    lk=-14*ss(1.6,2.1,t)
    for k,(a_,ex_,ey,o) in enumerate(((MOM,-1.55,y+.02,0),(K1,-1.45,y+.80,.35),(K2,-1.25,y+1.45,.7))):per(a_,t+k,ex_+r*.62,ey+r*.79,-38-52*ss(1.3,2.0,t),(-16*(1-ss(1.2,1.8,t))-6*k,0),gait=(d+o,a))
    key((.6,-9.0,2.4),(-1.5,y,1.4),60,1.6);cam((-.30-.03*t,-9.35+.03*t,1.50),(-1.92,-6.35,1.42),32,focus=(-1.6,y,1.5),fs=4.5,t=t)
def trio(t,m={},a={},b={}):
    y=BDY-.74;per(MOM,t,-1.55,y-.10,-90,**m);a=dict(a,off=a.get('off',0)+1);b=dict(b,off=b.get('off',0)+2);per(K1,t+1,-1.62,y+.55,-94,**a);per(K2,t+2,-1.66,y+1.05,-98,**b)
def s_mom(t):
    start(1);burnt(PA,slot(0),.80,.3);u=ss(.15,.5,t);trio(t,dict(look=(-2,4),say='m3',off=.45),dict(look=(-30*u,-6)),dict(look=(-30*u,-12)));y=BDY-.74
    key((-2.5,y-1.6,2.3),(-1.6,y,1.5),40,1.2);noboard();cam((-2.66,y-.36,1.60),(-1.55,y-.02,1.60),36,focus=MOM.eye,fs=3.2,t=t)
FX_,FY_=-1.62,BDY+.80
def onboard():burnt(PA,slot(0),.80,0);burnt(PB,slot(1),.80,0)
def s_walk(t):
    start(0,1);onboard();PA2.at(slot(2));d,a=stopwalk(t,1.05,3.1,3.4);u=ss(2.7,3.1,t);w=ss(3.7,4.1,t)
    fin(t,FX_+.15,FY_+.1+3.4-d,0-30*w,(-62*u+22*w,2),gait=(d,a));cam((-1.05-.03*t,-9.7+.10*t,1.42),(-1.65,-5.0,1.42),40,focus=(FX_+.1,FY_+3.4-d,1.6),fs=3.6,t=t)
def s_read(t):
    start(0,1);onboard();PA2.at(slot(2));fin(t,-1.78,BDY+1.16,-66,(4,0),'f1',.6);cam((-.66-.04*t,BDY+.30,1.70),(-2.6,BDY+.92,1.54),33,focus=slot(2).translation,fs=6,t=t)
def s_law(t):
    start(0,1);onboard();PA2.at(slot(2));lk=34*ss(1.45,1.75,t)*(1-ss(2.15,2.5,t))-38*ss(2.15,2.5,t)*(1-ss(2.95,3.2,t))
    fin(t,-1.72,FY_-.12,-90,(lk,2),'f2' if t<2.3 else 'f3',.35 if t<2.3 else 3.25,L=.07,sp=.0);y=FY_-.12;key((-2.5,y-1.5,2.2),(-1.72,y,1.6),30,1.);noboard();cam((-2.86,y-.70,1.66),(-1.74,y-.02,1.70),41,focus=FN.fh.H@Vector((0,-.1,.15)),fs=3.2,t=t)
def s_burn(t):
    start(0,1);onboard();u=ss(.15,.8,t)*(1-ss(1.35,1.8,t));burn(PA2,slot(2),t,.95,1.9);y=BDY+.74
    fin(t,-1.86-.08*u,y,-90,(2,2-4*u),'f4',2.55,lean=2+17*u,L=.10,sp=0.,puff=.6*u);cam((-1.05,y-1.95,1.60),(-2.22,y-.05,1.56),36,focus=(-2.2,y,1.6),fs=5,t=t)
def s_art(t):
    start(0,1);u=ss(3.3,3.8,t);burn(PD,WIN,t,3.85,1.4);y=WIN.translation.y;x=WIN.translation.x+1.02;tl=ss(.7,1.2,t)*(1-u)
    fin(t,x-.10*u,y+.06,-90,(-4,2+3*tl),'f6',1.25,lean=2+14*u,sp=0.,L=.085);cam((x+.80,y-1.30,1.66),(x-.72,y-.02,1.58),34,focus=(x-.55,y,1.6),fs=7,t=t)
MX,MYF,MYM=-1.45,-5.02,-6.02
def ringM(p=(MX,MYM+.52,1.50),yaw=180):return Matrix.Translation(p)@Matrix.Rotation(D2(yaw),4,'Z')
def s_dadq(t):
    start(1,1);burnt(PA,slot(0),.80);burnt(PB,slot(1),.80);burnt(PD,slot(2),.80);u=ss(.05,.5,t);M_=ringM((MX,MYM+.34,1.12))
    per(MOM,t,MX,MYM,180,(0+28*ss(2.35,2.7,t)*0,4+3*u),'m6',2.75,arms=holdring(PC,M_));per(K1,t+1,MX-.62,MYM-.10,176,(12*ss(1.,1.4,t),-4));per(K2,t+2,MX+.56,MYM-.02,184,(-38*ss(.4,.7,t)*(1-ss(2.2,2.5,t))+14*ss(2.2,2.6,t),-8+nod(t,.8,2.2)),'k2b',2.85)
    d=t*1.0;fin(t,MX+.80,-7.35-d,0,(0,0),gait=(d,1.));key((MX+.9,-3.8,2.5),(MX,MYM,1.4),52,1.4);cam((MX+.22,-4.02-.05*t,1.46),(MX+.20,-6.1,1.33),32,focus=(MX,MYM+.1,1.5),fs=4.5,t=t)
# ================= second version
def rotz(M_):e=M_@Vector((1,0,0))-M_.translation;return math.atan2(e.y,e.x)
def staple(p,t,ks,cor=(.88,.42)):
    """mom's right hand with the staple gun on a corner; works for a poster facing any way"""
    def a_():
        a=rotz(p.M);SG.a=a;Q=Matrix.Rotation(a,3,'Z');MOM.sides();q=pressing(t,ks);n=sum(t>k+.12 for k in ks);v=cor[1]-(1.05)*ss(ks[0]+.12,ks[0]+.45,t) if n and len(ks)>1 else cor[1]
        out=.05*(1-q)+.12*ss(ks[-1]+.2,ks[-1]+.6,t);w=p.p(cor[0],v,-.012-out);h=SG.at(w,q);MOM.hold('r',h+Vector((.0,0,.012)),d=Q@Vector((-.1,1,.25)),curl=38,thumb=16,pole=(-1,.3,-.8));MOM.hand('l',p.p(-.98,-.55,-.045),d=Q@Vector((.45,.45,.75)),curl=6)
    return a_
def face(a,t,M_,lx,out,look=(0,0),say=None,off=0,arms=None,yaw=0,**k):
    """stand somebody in front of a poster: lx along the poster, out metres away from it"""
    p=M_@Vector((lx,0,0));r=rotz(M_);per(a,t,p.x+out*math.sin(r),p.y-out*math.cos(r),math.degrees(r)-180+yaw,look,say,off,arms,**k)
def pcam(M_,a,b,lens,t=0,fs=5,f=(0,0,0)):cam(M_@Vector(a),M_@Vector(b),lens,focus=M_@Vector(f),fs=fs,t=t)
def away():
    for i,a in enumerate(FAM):per(a,0,3.0,-34-i,-90)
def close(p,M_,t,d=(1.42,1.42,0,1),k=-1.,sc=1.):
    """push from the whole poster (d[0] metres) to the small print (d[1]) between seconds d[2] and d[3]"""
    u=ss(d[2],d[3],t);y=(d[0]*(1-u)+d[1]*u-.008*t)*sc;z=(-.243*u+.01*(1-u))*sc;p.at(M_,k,.9*(1-ss(.4,2.2,t)) if k>0 else 0)
    if k>0:smokes(p,2.2*sc)
    if M_ is DOOR or M_ is CAR:key(M_@Vector((.8,-2.2,.9)),M_.translation,26 if M_ is DOOR else 14,1.2)
    pcam(M_,(.03*(1-u)*sc,-y,z),(0,0,z),42,t,8,(0,0,z))
def s_post(t):start(1);away();PA.at(slot(0));pcam(slot(0),(.03,-(1.42-.04*t),.01),(0,0,.005),42,t,8)
def nod(t,a,b):return 4*math.sin(t*9)*ss(a,a+.2,t)*(1-ss(b-.2,b,t))
def s_kid(t):
    start(1);PA.at(slot(0));y=BDY-.74;per(MOM,t,-1.55,y-.10,-90);per(K1,t+1,-1.62,y+.60,-94,(-22+14*ss(1.6,1.9,t),-3+nod(t,.2,2.1)),'k1a',1.25);per(K2,t+2,-1.66,y+1.10,-98,(-6,-8))
    key((-2.5,y-.9,2.3),(-1.6,y+.6,1.4),46,1.3);noboard();cam((-2.55,y+.22,1.36),(-1.6,y+.66,1.35),42,focus=K1.eye,fs=3.6,t=t)
def s_small(t):start(1);away();close(PA,slot(0),t,(1.40,.40,.45,1.75))
def s_char(t):start(1);away();close(PA,slot(0),t,(1.40,.55,1.2,2.4),.80)
def s_dad(t):
    start(1);burnt(PA,slot(0),.80,.3);trio(t,dict(look=(0,2)),dict(look=(4+14*ss(.8,1.2,t),-4)),dict(look=(-22+30*ss(1.9,2.2,t),-6+nod(t,.6,2.)),say='k2a',off=.6));y=BDY-.74
    key((-2.5,y-.6,2.1),(-1.6,y+1.0,1.1),46,1.3);noboard();cam((-2.55,y+.70,1.24),(-1.6,y+.97,1.15),38,focus=K2.eye,fs=4,t=t)
Rz=lambda x,y,z,a,tl=0:Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Rotation(math.radians(tl),4,'Y')
CAR=Rz(.055,8.0,.86,-90,1.2);TREE=Rz(-.9,-12.70,1.52,0,-1.);DOOR=Rz(W+3.6-.27,0,1.55,-90,1.);BILL=Rz(W+3.9,-15.6,5.4,-90)
def wide(p,M_,cm,tg,lens,kids=((.75,.75,-20),(1.15,.95,-30))):
    def f(t):
        start(1);G.opn.hide_render=M_ is DOOR;p.at(M_);face(MOM,t,M_,-.14,.50,(6,-4),arms=staple(p,t,(.45,1.05)))
        for a,(x,o,y) in zip((K1,K2),kids):face(a,t+x,M_,x,o,(0,-2),yaw=y)
        pcam(M_,cm,tg,lens,t,6);key(M_@Vector((1.6,-2.6,1.3)),M_@Vector((.1,-.3,0)),70 if M_ is DOOR else 26,1.4)
    return f
def pr(p,M_,sc=1.):
    def f(t):start(1);away();G.opn.hide_render=M_ is DOOR;close(p,M_,t,(.95,.40,.0,.9),sc=sc)
    return f
def found(p,M_,cm,tg,lens,who):
    """same frame as the stapling shot: the family is back and the poster is burnt"""
    def f(t):
        start(1);G.opn.hide_render=M_ is DOOR;p.at(M_,.80,.9*(1-ss(.2,1.6,t)));smokes(p,2.2)
        for a,(x,o,y) in zip(FAM,who):face(a,t+x,M_,x,o,(0,-2+8*ss(.5,.9,t)),yaw=y)
        pcam(M_,cm,tg,lens,t,6);key(M_@Vector((1.6,-2.6,1.3)),M_@Vector((.1,-.3,0)),70 if M_ is DOOR else 26,1.4)
    return f
def bill(k):
    def f(t):
        start(1);PF.at(BILL,.80 if k else -1.,2.*k);x=W+1.2
        if k:smokes(PF,7.)
        for a,y,e in zip(FAM,(-15.5,-14.8,-14.25),(0,6,-6)):per(a,t+y,x-.9,y,90+e,(0,-16))
        cam((x-5.0,-15.0,.75),(W+3.9,-15.4,4.0),25,focus=(x,-15,1.6),fs=9,t=t)
    return f
def whoset(t,m={},a={},b={}):start(1);burnt(PA,slot(0),.80,.0);burnt(PB,slot(1),.80,.3);trio(t,m,a,b)
def k1cam(t):y=BDY-.74;key((-2.5,y-.9,2.3),(-1.6,y+.6,1.4),46,1.3);noboard();cam((-2.66,y+.26,1.36),(-1.6,y+.66,1.33),38,focus=K1.eye,fs=3.6,t=t)
def s_who(t):whoset(t,{},dict(look=(-16,-5+nod(t,.3,1.7)),say='k1b',off=.3),dict(look=(4,-4)));k1cam(t)
def momcam(t):y=BDY-.74;key((-2.5,y-1.6,2.3),(-1.6,y+.1,1.5),42,1.2);noboard();cam((-3.0,y+.06,1.51),(-1.6,y+.36,1.39),31,focus=MOM.eye,fs=4.2,t=t)
def s_who2(t):whoset(t,dict(look=(0,2),say='m4',off=.35),dict(look=(-22,-10)),dict(look=(-16,-12)));momcam(t)
def s_sixp(t):start(0,1);FN.show(0);away();close(PA2,PIL,t,(.52,.36,0,1.8))
def s_six(t):
    start(0,1);PA2.at(PIL);y=PIL.translation.y;x=PIL.translation.x+.98;lk=26*ss(.2,.55,t)*(1-ss(2.2,2.5,t))
    burn(PA2,PIL,t,2.85,1.9);fin(t,x-.10*ss(2.4,2.8,t),y+.02,-90,(lk+2,3),'f5b',.45,lean=2+13*ss(2.3,2.8,t),sp=0.,L=.09)
    cam((x+.72,y-1.42,1.66),(x-.62,y-.0,1.60),34,focus=(x-.4,y,1.6),fs=7,t=t)
def hands(M_):
    def a_():
        MOM.sides()
        for k,g in(('l',1),('r',-1)):MOM.hold(k,M_@Vector((g*.198,.004,-.14)),d=(-.25*g,.75,.65),curl=30,thumb=22,pole=(g,-.2,-1))
    return a_
def holdring(P_,M_,k=.80):P_.at(M_,k,0,0,0,False);P_.ob.pass_index=2;return hands(M_)
def meet(t,m={},a={},b={},f={},M_=None,up=1,k=-1.):
    M_=M_ or ringM((MX,MYM+.30+.22*up,1.04+.14*up));burnt(PA,slot(0),.80);burnt(PB,slot(1),.80);burnt(PD,slot(2),.80);f=dict(f)
    per(MOM,t,MX,MYM,180,arms=holdring(PC,M_,k) if k is not None else hands(M_),**m);per(K1,t+1,MX-.62,MYM-.20,172,**a);per(K2,t+2,MX+.52,MYM-.22,190,**b);fin(t,MX+f.pop('dx',0),MYF+f.pop('dy',0),f.pop('yaw',0),sp=f.pop('sp',.25),**f)
def s_ask(t):
    start(1,1);d,a=stopwalk(t,1.0,1.3,1.4);meet(t,dict(say='m5',off=1.0,look=(0,-3)),dict(look=(0,-10)),dict(look=(0,-14)),dict(dy=1.52-d,gait=(d,a),look=(0,2+7*ss(2.4,2.9,t))),up=ss(1.0,1.7,t))
    key((1.2,-6.6,2.6),(MX,-5.6,1.4),26,1.6);cam((1.30-.05*t,-5.05,1.52),(MX,-5.62,1.32),31,focus=(MX,-5.7,1.5),fs=5,t=t)
def s_held(t):      # what he sees: an unburnt poster in mom's hands
    start(1,1);meet(t,dict(look=(0,2)),dict(look=(-6,-10)),dict(look=(6,-14)),dict(dy=1.9));FN.show(0);KEY.hide_render=False;key((MX+.9,-4.2,2.4),(MX,MYM+.4,1.4),34,1.2);u=ss(.7,1.7,t)
    c=PC.M.translation;cam((MX+.02,c.y+1.20-.62*u,c.z+.14-.33*u),(MX,c.y,c.z+.10-.33*u),36,focus=c,fs=8,t=t)
def s_oh(t):        # over mom's shoulder: he leans in to look. "Oh."
    start(1,1);u=ss(.15,.8,t);meet(t,{},{},{},dict(dy=.16-.10*u,say='f8',off=1.05,look=(0,8-3*u-8*ss(1.75,2.0,t)),lean=2+9*u,sp=.05,L=.07));key((MX+.9,MYM+.1,2.3),(MX,MYF,1.6),28,.9)
    cam((MX+.62,MYM+.34,1.70),(MX-.10,MYF,1.57),30,focus=(MX,MYF-.05,1.65),fs=4,t=t)
def s_ring(t):      # through mom's eyes: the back of the poster, then a hole, then him
    start(1,1);M_=ringM((MX,MYM+.66,1.655+.003*math.sin(t*2)));k=ss(3.0,3.5,t)*(1-ss(4.4,4.8,t));meet(t,{},{},{},dict(dy=.06,say='f7',off=3.55,look=(-24*ss(1.8,2.3,t)+50*ss(2.45,3.0,t)-26*ss(3.15,3.5,t),-3+3*k),sp=.3,L=.07),M_=M_,k=None)
    burn(PC,M_,t,.55,2.0);PC.ob.pass_index=2
    for q in PC.st+MOM.xt:q.hide_render=True
    key((MX+.9,MYM-.1,2.3),(MX,MYF,1.6),28,.9);cam((MX,MYM-.04,1.66),(MX,MYF,1.675),22,focus=(MX,MYF-.15,1.6),fs=9,t=t)
def s_bring(t):
    start(0,1);FN.show(0);away();M_=slot(2);PA2.at(M_);u=ss(0,1.6,t);z=-.215-.045*u;pcam(M_,(0,-(.50-.20*u),z),(0,0,z),42,t,8,(0,0,z))
def s_bribe(t):
    start(0,1);onboard();PA2.at(slot(2));lk=34*ss(1.7,2.0,t)*(1-ss(2.2,2.5,t))-38*ss(2.2,2.5,t)*(1-ss(2.75,3.0,t))
    fin(t,-1.72,FY_-.12,-90,(lk,2),'f9' if t<2.2 else 'f10',.35 if t<2.2 else 3.1,L=.07,sp=.0);y=FY_-.12;key((-2.5,y-1.5,2.2),(-1.72,y,1.6),30,1.);noboard();cam((-2.80,y+.72,1.66),(-1.74,y+.02,1.70),41,focus=FN.fh.H@Vector((0,-.1,.15)),fs=3.2,t=t)
SHOTS=[('put',4.1,s_put),('post',2.3,s_post),('kid',2.4,s_kid),('small',6.8,s_small),('back',3.4,s_back),('char',4.2,s_char),('dad',2.5,s_dad),('mom',2.0,s_mom),
('a1',1.8,wide(PT,TREE,(-1.05,-2.5,.05),(.15,0,-.22),34)),('p1',3.1,pr(PT,TREE)),('b1',1.7,found(PT,TREE,(-1.05,-2.5,.05),(.15,0,-.22),34,((.62,.55,38),(1.08,.70,42),(1.45,.85,46)))),
('a2',1.8,wide(PE,CAR,(-1.5,-2.2,.75),(.30,0,.12),32,((.85,.65,-25),(1.3,.85,-35)))),('p2',3.1,pr(PE,CAR)),('b2',1.7,found(PE,CAR,(-1.5,-2.2,.75),(.30,0,.12),32,((.70,.62,40),(1.15,.72,44),(1.52,.90,48)))),
('a3',1.8,wide(PC2,DOOR,(-1.5,-3.0,.0),(.2,0,-.15),32)),('p3',3.0,pr(PC2,DOOR)),('b3',1.7,found(PC2,DOOR,(-1.5,-3.0,.0),(.2,0,-.15),32,((.62,.60,38),(1.08,.75,42),(1.5,.92,46)))),
('a4',2.4,bill(0)),('p4',3.0,pr(PF,BILL,10.)),('b4',2.1,bill(1)),
('who',2.1,s_who),('who2',1.9,s_who2),('walk',4.6,s_walk),('read',2.4,s_read),('law',5.6,s_law),('burn',4.6,s_burn),('sixp',2.6,s_sixp),('six',4.6,s_six),('art',4.7,s_art),
('ask',4.0,s_ask),('held',3.0,s_held),('oh',2.4,s_oh),('ring',5.9,s_ring),('dadq',5.0,s_dadq),
('bring',2.3,s_bring),('bribe',6.0,s_bribe)]
FPS=24;ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
exec(open('~/w/render.py').read())
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();s=bpy.context.scene;fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='test':
    json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),int(os.environ.get('TH','1')))
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
        try:draw(a+int(float(u or .5)*FPS),f'~/w/t/{n}_{u or .5}.exr')
        except Exception:import traceback;traceback.print_exc()
    print('TOTAL',TOTAL,TOTAL/FPS)
