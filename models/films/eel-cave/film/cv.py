import os,sys,time;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from home import *
import lip
s_=bpy.context.scene;w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;WB=w.node_tree.nodes['Background'];s_.view_settings.view_transform='AgX'
FN=Fin();EE=Eel()
exec(open('~/w/burn.py').read())
MOM,K1,K2=family()
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
KEYON=[0,-1]
def camset(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=900;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
    KEY.hide_render=KEYON[0]<=0;D=(Vector(focus or tgt)-loc);r=D.normalized().cross(Vector((0,0,1))).normalized();KEY.location=loc+r*KEYON[1]*D.length*.45+Vector((0,0,.35*min(2.2,D.length)));KEY.rotation_euler=((Vector(focus or tgt)-KEY.location)).to_track_quat('-Z','Y').to_euler();KEY.data.energy=KEYON[0]*D.length**2
cam=camset
KEY=light('key','AREA',(0,0,0),(0,1,0),0,(1,.86,.72),size=.9)
DAYE=bpy.data.materials['daym'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def flo(x,y):
    if y>50:return 0
    z=surfz(x,y,False);return min(.35,(z if z is not None else 0))+.0
# ---- how stone spreads
def rkfin(co,o):
    x,y,z=co.T;z=z-FN.floor;xw=FN.head['hand_l'].x+.10;arm=np.where(x>.24,.02+(xw-x)/.62*.55,9);leg=.10+z*.72;leg=np.where((abs(x)>.24)&(z>.5),9,leg);k=np.minimum(arm,leg);return np.where(z>.92,np.minimum(arm,9),k)
def rkeel(co,o):
    x,y,z=co.T;z=z-EE.floor
    if o in EE.fh.all:return np.full(len(co),9.)
    xw=EE.head['hand_r'].x-.08;arm=np.where(x<-.24,.02+(x-xw)/.62*.35,9);arm2=np.where(x>.24,.55+(EE.head['hand_l'].x+.08-x)/.62*.3,9);body=.12+z*.50;body=np.where((abs(x)>.24)&(z>.5),9,body);return np.minimum(np.minimum(arm,arm2),body)
FG=[('lowerarm_l',(.52,-.0,1.02),.26,.30,True,.30),('lowerarm_l',(.44,.0,1.12),.17,.26,True,.38),('hand_l',(.64,-.02,.90),.16,.22,True,.18),('upperarm_l',(.215,.01,1.42),.20,.30,False,.55),('upperarm_l',(.27,.01,1.37),.12,.26,False,.60),('calf_l',(.13,-.06,.42),.13,.35,False,.42),('thigh_r',(-.13,-.08,.66),.11,.3,False,.62)]
FG=[(b,(FN.head[b].x+dx,FN.head[b].y,FN.head[b].z+dz),h,w_,dn,at) for b,dx,dz,h,w_,dn,at in(('hand_l',.03,-.03,.17,.26,True,.16),('lowerarm_l',.14,-.12,.27,.34,True,.24),('lowerarm_l',.04,-.05,.18,.30,True,.32),('upperarm_l',.02,.045,.20,.34,False,.52),('upperarm_l',.09,.01,.12,.28,False,.50),('calf_l',.0,.06,.13,.35,False,.40))]
EG=[(b,(EE.head[b].x+dx,EE.head[b].y,EE.head[b].z+dz),h,w_,dn,at) for b,dx,dz,h,w_,dn,at in(('hand_r',-.03,-.03,.16,.26,True,.12),('lowerarm_r',-.13,-.12,.24,.34,True,.2),('upperarm_r',-.03,.05,.26,.40,False,.42),('upperarm_r',-.10,.0,.15,.30,False,.40),('upperarm_l',.03,.05,.20,.36,False,.75),('upperarm_l',.10,.0,.13,.28,False,.72),('spine_03',-.09,.16,.13,.3,False,.78))]
FS_=Stone(FN,rkfin,FG,list(FN.objs.values()))
# the eel's head and neck: stone climbs from the collar to the snout
FN.put(0,0);FN.done();EE.put(0,0,z=-EE.floor);EE.sides();EE.done(0);BASEH=EE.fh.H.copy()
ES=Stone(EE,rkeel,EG,list(EE.objs.values())+[EE.col])
NNP=EE.fh.nr*NP;ringk=np.concatenate([np.linspace(.70,.95,NN),np.linspace(.95,1.32,NH)]);ek=np.full(EE.fh.NV,9.);ek[:NNP]=np.repeat(ringk,NP);ek[NNP:2*NNP]=np.repeat(ringk,NP);ek[2*NNP:]=1.2
def eelhead_attr():
    A_=np.zeros(EE.fh.NV*3,np.float32);EE.fh.ob.data.vertices.foreach_get('co',A_);A_=A_.reshape(-1,3)
    for o,k in((EE.fh.ob,ek),(EE.fh.dors,np.tile(np.r_[np.linspace(.70,.95,NN),np.linspace(.95,1.15,EE.fh.na-NN)],EE.fh.nb))):
        c=np.zeros(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',c);attr(o.data,'rk',k);attr(o.data,'rp',c.reshape(-1,3),True)
        for m in{m.name:m for m in o.data.materials}.values():ES.inject(m)
    fl=EE.fh.fl;c=np.zeros(len(fl.data.vertices)*3,np.float32);fl.data.vertices.foreach_get('co',c);attr(fl.data,'rk',np.repeat(np.interp(EE.fh.fr,[0,EE.fh.nr],[.70,1.32]),5));attr(fl.data,'rp',c.reshape(-1,3),True);ES.inject(EE.fh.fm)
eelhead_attr()
HD=EE.fh.ob.modifiers.new('stone','DISPLACE');HD.texture=STX;HD.texture_coords='LOCAL';HD.mid_level=.45;HD.strength=0;g=EE.fh.ob.vertex_groups.new(name='sv');g.add(list(range(2*NNP)),1,'REPLACE');HD.vertex_group='sv'
# rocks on top of the giant head
GSP=[(inst(SPK[i%6],'gsp'),random.Random(i+40).uniform(-.055,.055),random.Random(i+80).uniform(-.02,.17),random.Random(i+9).uniform(.025,.075)) for i in range(16)]
for o in s_.objects:
    if o.type=='MESH':o.pass_index=0
for o in list(FN.objs.values())+FN.fh.all+[q[0] for q in FS_.grow]:o.pass_index=1
for o in list(EE.objs.values())+EE.xt+[q[0] for q in ES.grow]+[HCR]+[o for b in BATS for o in b.ob]:o.pass_index=2
SMOK=[o for c in CG for o in c.ob]
for o in SMOK:o.pass_index=2
CRU=[]
for i in range(12):o=inst(CRB[0],'crumb');o.pass_index=2;CRU.append(o)
LOOSE=CRU+[HCR,DROP]+SPL+MND+[q[0] for q in RUB]+[q[0] for q in GSP]+[q[0] for q in FS_.grow+ES.grow]
def start(tun=0,ext=0,room=0,fin=1,eel_=0,fam=0):
    KEYON[:]=[5. if tun else 0,-1];FXL.clear();TUN.show(tun);CRY.show(tun);EXT.show(ext);MTH.show(ext);ROOM.show(room);FN.show(fin);EE.show(eel_);[h.show(fam) for h in(MOM,K1,K2)];BURN(1)
    for o in SMOK+LOOSE:o.hide_render=True
    for b in BATS:b.show(False)
    for l in FL_:l.hide_render=not fin
    HD.strength=0;WB.inputs[0].default_value=(.30,.38,.55,1) if not ext else (.62,.56,.56,1);WB.inputs[1].default_value=.035 if tun else .28
    TL[0].data.energy=120*tun;DAYE.default_value=.025+1.5*max(0,tun-1);TL[0].data.color=(.62,.78,1.) if tun==1 else (1,.70,.42);FL_[3].data.energy=0
LKD=14
def fin(t,x,y,yaw=0,look=(0,0),say=None,off=0,cig=True,arms='sides',lean=2,lv=0,g=1.,legs=None,z=None,fuse=None,L=.075,**k):
    FN.put(x,y,yaw,look=(look[0]+1.5*math.sin(t*.9),look[1]+LKD+1.2*math.sin(t*1.3)),lean=lean,legs=legs)
    if 1:FN.arm.matrix_world=Matrix.Translation((x,y,(flo(x,y) if z is None else z)-FN.floor))@Matrix.Rotation(D2(yaw),4,'Z');FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    if arms=='sides':FN.sides()
    elif arms:arms()
    FN.done(t,say,off,**k);FS_.set(lv,.028);burning(t,1,g)
    for l,m in zip(FL_,(4.2,1.5,1.5)):l.data.energy*=m
    if cig:mcig(0,L=L,ash=.6,off=(.012,0),sp=.25)
    if fuse:
        for i,s in enumerate((1,-1)):o=MND[i];q=FN.arm.matrix_world@(FN.pos('foot_'+'lr'[i]));o.hide_render=False;o.matrix_world=Matrix.Translation((q.x,q.y+.02,(z if z is not None else flo(x,y))-.02))@Matrix.Rotation(i*2,4,'Z')@Matrix.Diagonal((.45+.17*fuse,.45+.17*fuse,max(.02,.62*fuse),1))
def eel(t,x,y,yaw=0,hy=0,lv=0,arms='sides',lean=2,legs=None,z=0,sc_=1.,**k):
    z+=flo(x,y);EE.put(x,y,yaw,z=-EE.floor+z,lean=lean,legs=legs)
    if sc_!=1:EE.arm.matrix_world=EE.arm.matrix_world@Matrix.Scale(sc_,4)
    if arms=='sides':EE.sides()
    elif arms:arms()
    EE.done(t,yaw=hy,**k);ES.set(lv,.030);HD.strength=.035*ss(.75,1.3,lv);f_=ss(.35,.62,lv)
    if f_>0:
        for i in(0,1):o=MND[i+2];q=EE.arm.matrix_world@EE.pos('foot_'+'lr'[i]);o.hide_render=False;o.matrix_world=Matrix.Translation((q.x,q.y+.02,z-.02))@Matrix.Rotation(i*2+1,4,'Z')@Matrix.Diagonal((.6,.6,.6*f_,1))
def walk(a,ph):
    q=ph*2*math.pi;A=[]
    for k,g in(('l',0),('r',math.pi)):s=math.sin(q+g);a.rot('thigh_'+k,x=-22*s,y=-1.2*(1 if k=='l' else -1));a.rot('calf_'+k,x=max(4,34*max(0,math.cos(q+g))))
    return -.018*abs(math.sin(q))
def swing(a,ph,g=1.):
    for k,s in(('l',1),('r',-1)):u=math.sin(ph*2*math.pi)*s*g;a.reach(k,(.30*s,-.05+.17*u,a.pz+.02+.03*abs(u)),pole=(s*.7,.9,0),hand=(.05*s,-.25+.3*u,-1));a.curl(k,24)
def onpath(y,dx=0):return float(cx(y))+dx
def rubble(t,c,sx,sy,top,floor=0,rate=1.,n=26):
    for i,(o,a,b,ph,r,sp) in enumerate(RUB[:n]):
        u=((t*rate+ph)%1.)/1.*.95;z=top-4.9*u*u;o.hide_render=t<0;o.matrix_world=Matrix.Translation((c[0]+a*sx,c[1]+b*sy,max(floor+r*.5,z)))@Matrix.Rotation(sp*min(u,.6),4,Vector((a,b,.5)).normalized())@Matrix.Scale(r,4)
def dust(p,s=1.,d=(0,0,1)):fx('haze',p,s,d)
# ================= in the tunnel
def s_walk(t):
    start(2,eel_=1);TL[0].data.energy=420;ph=t*.92;y=7.4-.92*t*1.12
    def pre():
        global _z;swing(FN,ph)
    FN.put(0,0);fx_=onpath(y,.38);yw=6
    def f_():walk(FN,ph);swing(FN,ph)
    fin(t,fx_,y,yw,look=(-14*ss(.9,1.5,t)*(1-ss(4.1,4.5,t)),0),say='f1',off=1.55,arms=f_)
    y2=y+.75
    def e_():walk(EE,ph+.3);swing(EE,ph+.3)
    eel(t,onpath(y2,-.52),y2,4,hy=-8+34*math.sin(t*1.25-.5),arms=e_,pitch=15+3*math.sin(t*5.6))
    camset((onpath(1.2,.1)-.05*t,.75-.06*t,1.05),(onpath(5.5),6.0-.55*t,1.42),30,focus=(fx_,y-.1,1.6),fs=4,t=t)
EP2=(onpath(3.2,-.3),3.2)
def ftin(t,x=None,y=None,yaw=-60,**k):fin(t,onpath(3.1,.75) if x is None else x,3.1 if y is None else y,yaw,**k)
def s_drip(t):
    start(1,eel_=1);fin(t,EP2[0]+1.02,EP2[1]+.15,-50,look=(0,0));h=ss(.92,.98,t);b=max(0,1-abs(t-1.02)/.16);u=ss(.25,.75,t);eel(t,*EP2,yaw=20,hy=26+4*math.sin(t),say='e1' if t<2.95 else 'e2',off=1.25 if t<2.95 else 3.35,pitch=-14*u+10*ss(2.9,3.2,t),lids=[min(1,.40+.6*b),min(1,.44+.56*max(0,b-.3)+.5*max(0,1-abs(t-3.0)/.12))])
    e=EE.fh.eyes[1]['o'].matrix_world.translation+Vector((-.012,-.02,.024));k=t-.40;z=e.z+1.10-4.9*k*k*.72
    if 0<k and z>e.z:DROP.hide_render=False;DROP.matrix_world=Matrix.Translation((e.x,e.y,z))@Matrix.Diagonal((.011,.011,.016,1))
    ti=.40+math.sqrt(1.10/(4.9*.72));k=t-ti
    if 0<k<.5:
        for i,o in enumerate(SPL):a=i*.63;v=.35+.12*(i%3);p=e+Vector((math.cos(a)*v*k,math.sin(a)*v*k,(.9+.2*(i%2))*k-4.9*k*k));o.hide_render=False;o.matrix_world=Matrix.Translation(p)@Matrix.Scale(.0045,4)
    camset((EP2[0]+.28-.02*t,EP2[1]-1.18,1.66),(EP2[0]+.08,EP2[1]-.18,1.72),42,focus=e,fs=3.2,t=t)
GP=(float(CRP.x)-.62,1.62)
def cry_hand(t,p,ax=(0,-.1,1),sc=.085):
    g=EE.hold('r',Vector(p),d=(.75,-.35,.35),curl=38,thumb=18,pole=(-1,.4,-.6));a=Vector(ax).normalized();HCR.hide_render=False;HCR.matrix_world=Matrix.Translation(g-a*.02)@a.to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Diagonal((sc,sc,sc*1.1,1));return g
def s_gum(t):
    start(1,eel_=1);x,y=GP;u=ss(1.0,1.5,t)
    def a_():EE.sides();EE.hand('l',CRP+Vector((-.33,-.10,.02+.02*math.sin(t*3))),d=(1,-.05,.1),curl=16)
    fin(t,x-1.05,y+.75,30,look=(-24,4),say='f2',off=1.95);eel(t,x-.02,y+.08,58,hy=8,arms=a_,say='e3',off=.5,sniff=.5+.5*math.sin(t*22) if t<.5 else 0,head=(.10,.24,0),pitch=10-6*u);camset((x-.62+.03*t,y-1.95,1.42),(x+.04,y+.15,1.46),33,focus=(x+.05,y-.05,1.6),fs=3.6,t=t)
def s_crunch(t):
    start(1,eel_=1);x,y=GP;b=.95;o=ss(.40,.75,t)*(1-ss(b-.05,b+.05,t));ch=(.22+.22*math.sin((t-b)*19))*(b+.05<t<1.62);n_=t<b+.04
    def a_():
        EE.sides();k=ss(.05,.75,t);e=EE.arm.matrix_world@Vector((-.02,-.385,1.70+EE.floor));q=EE.arm.matrix_world@Vector((-.16,-.46,1.30+EE.floor));d=ss(b+.15,b+.6,t);p=q.lerp(e,k)*(1-d)+(q-Vector((0,0,.25)))*d
        if n_:cry_hand(t,p,sc=.075)
        else:EE.hold('r',p,d=(.75,-.35,.35),curl=38,thumb=18,pole=(-1,.4,-.6))
    fin(t,x-1.1,y+.75,30,look=(-20,2));eel(t,x-.02,y+.08,22,hy=-8,arms=a_,say='e4',off=1.75,open=max(1.05*o,ch),lid=.44+.4*ss(1.0,1.1,t)*(1-ss(1.5,1.6,t)),head=(.05,.26,0));HCR.hide_render=not n_;HCR.pass_index=2
    if t>b:
        for i,o_ in enumerate(CRU):
            k=t-b;v=.5+.2*(i%3);a=i*.7;p=EE.fh.tip()+Vector((math.cos(a)*v*k,math.sin(a)*v*k-.02,(.5+.3*(i%2))*k-4.9*k*k));o_.hide_render=k>.6;o_.matrix_world=Matrix.Translation(p)@Matrix.Rotation(k*14+i,4,Vector((1,.4*i,.3)).normalized())@Matrix.Diagonal((.05,.05,.016+.004*(i%4),1))
    camset((x+.10,y-1.45,1.58),(x+.06,y-.22,1.72),40,focus=(x+.08,y-.30,1.7),fs=3.2,t=t)
# facing each other in the wider part
FXY=(onpath(4.6,.62),4.6);EXY=(onpath(4.6,-.62),4.55)
def two(t,flv,elv,fk={},ek={}):
    start(1,eel_=1);fin(t,*FXY,**{**dict(yaw=-38,look=(-30,2),lv=flv,fuse=ss(.25,.6,flv)),**fk});eel(t,*EXY,**{**dict(yaw=38,hy=24,lv=elv),**ek})
def s_note(t):
    two(t,.16,.30,dict(say='f3',off=.5,look=(-30,2+14*ss(.1,.4,t))));camset((FXY[0]-.62,FXY[1]-1.12,1.56),(FXY[0]-.02,FXY[1]-.05,1.60),40,focus=FN.fh.H@Vector((0,-.1,.15)),fs=3,t=t)
def earm(t,u):
    def a_():
        EE.sides();M=EE.arm.matrix_world
        if u>.01:p=M@(Vector((-.31,-.03,EE.pz-.04)).lerp(Vector((-.25,-.42,1.40+EE.floor)),u));EE.hand('r',p,d=EE.arm.matrix_world.to_3x3()@Vector((.25*u,-.5*u,-1+1.75*u)),curl=26,pole=(-1,.3,-.6))
    return a_
def s_arm(t):
    u=ss(.1,.75,t);two(t,.18,.36,ek=dict(arms=earm(t,u),say='e5',off=.95,pitch=16*ss(.2,.7,t)-10*ss(2.2,2.6,t),yaw=22,hy=-42*u+60*ss(2.25,2.6,t),head=(.02,.26,0)));camset((EXY[0]+.16,EXY[1]-1.62,1.46),(EXY[0]-.02,EXY[1]-.1,1.47),36,focus=(EXY[0]-.05,EXY[1]-.35,1.5),fs=3.2,t=t)
def farm(t,u):
    def a_():
        FN.sides();M=FN.arm.matrix_world
        if u>.01:p=M@(Vector((.31,-.03,FN.pz-.04)).lerp(Vector((.42,-.36,1.30+FN.floor)),u));FN.hand('l',p,d=M.to_3x3()@Vector((.35*u,-.75*u,-1+1.05*u)),curl=20,pole=(1,.5,-.3))
    return a_
def s_stal(t):
    u=ss(.55,1.25,t);two(t,.44,.42,dict(arms=farm(t,u),yaw=-14,look=(24*ss(.7,1.2,t),2+12*ss(.7,1.2,t))),dict(say='e6',off=.35));camset((FXY[0]+.02,FXY[1]-1.95,1.36),(FXY[0]+.12,FXY[1],1.36),34,focus=(FXY[0]+.2,FXY[1]-.25,1.4),fs=3.4,t=t)
def s_suit(t):
    two(t,.50,.42,dict(arms=farm(t,1),yaw=-14,say='f4',off=.45,look=(24-34*ss(1.9,2.3,t),14-10*ss(1.9,2.3,t))));camset((FXY[0]-.22,FXY[1]-1.15,1.58),(FXY[0]+.05,FXY[1]-.05,1.58),40,focus=FN.fh.H@Vector((0,-.1,.15)),fs=3,t=t)
def s_feet(t):
    k=ss(.2,1.9,t);two(t,.10+.42*k,.42,dict(fuse=ss(.15,1.7,t),yaw=-14));camset((FXY[0]-.62+.05*t,FXY[1]-1.05,.30),(FXY[0]+.0,FXY[1]-.05,.22),38,focus=(FXY[0]-.02,FXY[1]-.12,.15),fs=3.4,t=t)
def s_bec(t):
    two(t,.62,.62,dict(say='f5',off=.55,arms=farm(t,1),yaw=-22,look=(-34*ss(2.75,3.1,t)+6,2)),dict(yaw=20,hy=22*ss(1.2,1.7,t),arms=earm(t,.0)));o=MND[0];camset((onpath(4.6)+.05,1.05+.05*t,1.12),(onpath(4.6),4.5,1.02),29,focus=(onpath(4.6),4.3,1.3),fs=5,t=t)
def s_roomy(t):
    two(t,.62,.66+.16*ss(.2,3.0,t),ek=dict(yaw=12,hy=8,say='e7',off=.8,pitch=8*ss(.1,.5,t)*(1-ss(.6,.9,t))));camset((EXY[0]+.36-.02*t,EXY[1]-1.35,1.66),(EXY[0]+.01,EXY[1]-.12,1.68),42,focus=(EXY[0]+.03,EXY[1]-.28,1.75),fs=3.2,t=t)
def s_bat(t):
    op=ss(.25,.5,t)*(1-ss(1.05,1.3,t));two(t,.62,.86,ek=dict(yaw=6,hy=-10,say='e8',off=1.6,open=1.25*op,pitch=-10*op))
    c=EE.fh.H@Vector((0,-.12,-.02));f=(EE.fh.H.to_3x3()@Vector((0,-1,-.05))).normalized()
    for i,b in enumerate(BATS[:3]):
        k=t-.45-.17*i
        if k>0 and k<1.2:gx=(-1,1,-.3)[i];p=c+f*(.15+.75*k)+Vector((gx*1.5*k*k+.03*math.sin(k*20),0,.55*k*k+.05*math.sin(k*17+i)));b.at(p,f+Vector((gx*1.6*k,0,.5*k)),t+i*.13,.45+.30*ss(0,.25,k))
    camset((EXY[0]-.32,EXY[1]-1.62,1.60),(EXY[0]-.01,EXY[1]-.15,1.70),38,focus=(EXY[0],EXY[1]-.35,1.75),fs=3.6,t=t)
def s_swell(t):
    k=ss(.2,2.2,t);two(t,.62,.90+.55*ss(.1,1.3,t),dict(look=(-34,-6*k)),dict(yaw=22,hy=6,sc_=1+.62*k**2.2,open=.9*ss(1.0,1.9,t),pitch=-16*ss(.8,1.8,t),lid=.44-.4*ss(.9,1.3,t)));rubble(t,(onpath(4.4),4.0),1.6,1.3,3.0,rate=.9)
    for i in range(3):dust((onpath(4)-.9+.9*i,3.7,.25),1.1*ss(.4,1.6,t),(0,0,1))
    camset((onpath(4.6)+.15,1.0,1.10),(onpath(4.6)-.05,4.5,1.25+.25*k),29,focus=(EXY[0],EXY[1]-.2,1.6),fs=5,t=t,shake=1.6*k)
# ================= the mountain
GPIT=-30.
EOB=list(EE.objs.values())+EE.xt
def giant(t,open=1.05,say=None,off=0,rate=1,lid=.40,gaze=(0,-10)):
    EE.show(True)
    for o in EOB:o.pass_index=0
    for o in list(EE.objs.values())+[EE.col,EE.fh.thr]:o.hide_render=True
    EE.put(0,0,0,z=0);EE.sides();e=0
    if say:
        T=TR[say];i=(t-off)*FPS
        if 0<=i<len(T)-1:e=T[int(i)]['jawOpen']/.22
    EE.apply();op=open*(1-.0*e)+.0;op=.78+.42*e if say else open;K_=dict(head=(.0,.27,0),pitch=GPIT,open=op,lid=lid,gaze=gaze,big=(1,1),low=.3)
    EE.arm.matrix_world=Matrix.Identity(4);EE.fh.pose(**K_);c=EE.fh.H@Vector((0,-MC-.0,HZ-.01));M=Matrix.Translation(Vector((0,298.6,MZ-.05)))@Matrix.Diagonal((GS*1.22,GS,GS,1))@Matrix.Translation(-c);EE.arm.matrix_world=M;EE.fh.pose(**K_);ES.set(3,0,True);HD.strength=.022
    for o,x,h,s in GSP:p=EE.fh.H@Vector((x,-h,float(np.interp(h,S_,TOP))*(1-(x/.075)**2*.5)-.004));o.hide_render=False;o.matrix_world=Matrix.Translation(p)@Matrix.Diagonal((GS*s*.8,GS*s*.8,GS*s,1))
FIY=295.1
def fing(t,**k):
    k.setdefault('look',(0,0));fin(t,.10,FIY,k.pop('yaw',0),lv=k.pop('lv',.62),z=MZ,fuse=k.pop('fuse',.0),arms=k.pop('arms',farm(t,.0)),g=.5,**k)
def s_big(t):
    start(0,1,eel_=1);giant(t,say='e9',off=1.75);fing(t,look=(0,0));u=t/5;camset((-6.2+1.2*u,279.5+1.0*u,groundz(-5,280)+1.4),(1.1,294,8.7),35,focus=(0,292,9),fs=11,t=t)
def s_spel(t):
    start(0,1,eel_=1);giant(t,open=.95);fing(t,say='f6',off=.75,look=(18*math.sin(t*1.1)*(t<.8),-4*ss(0,.4,t)*(1-ss(.5,.8,t))));camset((-.42+.04*t,FIY-2.55,MZ+1.40),(.06,FIY,MZ+1.52),31,focus=FN.fh.H@Vector((0,-.1,.15)),fs=4,t=t)
def s_fam(t):
    start(0,1,eel_=1);giant(t,open=.95);fing(t,say='f7',off=.65,look=(-8+8*ss(.4,.8,t),0),L=.07);camset((.34,FIY-1.30,MZ+1.62),(.08,FIY-.06,MZ+1.60),42,focus=FN.fh.H@Vector((0,-.1,.15)),fs=3,t=t)
def zoomcam(t):
    u=max(0,min(1,(t-.55)/2.95));u=u*u*(3-2*u)*.55+.45*u;D0,D1=1.95,79.6;D=D0*(D1/D0)**u;k=(D-D0)/(D1-D0);y=FIY-D;x=.10*(1-k);z=MZ+1.60+(1.36-MZ-1.60)*k+1.6*math.sin(math.pi*min(1,k))*(1-k);q=ss(.86,1.,u);tg=Vector((.08,FIY,MZ+1.60)).lerp(Vector((0,FIY,MZ+3.0)),ss(.2,.7,u)).lerp(Vector((0,FIY,-2.6)),ss(.93,1.,u)*.9);return (x,y,z),tg,(Vector((0,217.8,1.2)) if u>.93 else Vector((.1,FIY,MZ+1.5))),28
def s_zoom(t):
    start(0,1,1,eel_=1,fam=1);giant(t,open=.95);fing(t,look=(0,0));famset(t,(0,0));l,tg,fo,ln=zoomcam(t);camset(l,tg,ln,focus=fo,fs=11,t=0)
    for f_,dt in((9,-.5),(10,0),(11,.5)):
        a,b,_,_=zoomcam(t+dt/FPS);CAM.location=a;CAM.rotation_euler=(b-Vector(a)).to_track_quat('-Z','Y').to_euler();CAM.keyframe_insert('location',frame=f_);CAM.keyframe_insert('rotation_euler',frame=f_)
# ================= home
def handsup(a,z=.755,f=.34,w=.13,c=16):
    def g_():
        M=a.arm.matrix_world;R3=M.to_3x3()
        for k,g in(('l',1),('r',-1)):p=M@Vector((w*g,-f,0));p.z=z+.03;a.hand(k,p,d=R3@Vector((-.55*g,-1,-.10)),curl=c)
    return g_
def famset(t,say=(None,0),look1=(0,6),look2=(0,2),lookm=(0,8),who=None):
    def one(a,x,y,yaw,z,look,sk=None,w=.13,f=.34):
        a.put(x,y,yaw,sit=True,hip=z,look=(look[0]+1.5*math.sin(t*.8+x),look[1]+13),lean=3);handsup(a,w=w,f=f)();a.done(t,sk,say[1] if sk else 0)
    s=say[0];one(MOM,-.50,218.34,8,.575,lookm);one(K1,-1.28,217.40,90,.60,look1,'k1' if s=='k1' else None,.11,.30);one(K2,1.28,217.40,-90,.66,look2,'k2' if s=='k2' else None,.09,.25)
    fx('smoke',DCH+Vector((.17,.19,.82)),.8);fx('smoke',DCH+Vector((-.05,.0,.47)),.6)
def hstart():start(0,1,1,fin=0,eel_=1,fam=1);giant(0,open=.95);FN.put(.10,FIY);FN.arm.matrix_world=Matrix.Translation((.10,FIY,MZ-FN.floor));FN.sides();FN.done(0);FS_.set(.6);FN.show(True);[o.__setattr__('hide_render',True) for o,*_ in FS_.grow];[l.__setattr__('hide_render',True) for l in FL_]
def s_k1(t):
    hstart();famset(t,('k1',.85),look1=(-20*ss(.2,.6,t),0));e=K1.eye;camset((-.30,216.35+.02*t,1.24),(-1.24,217.50,1.13),39,focus=e,fs=3.2,t=t)
def s_k2(t):
    hstart();famset(t,('k2',.75),look2=(20*ss(.15,.5,t),0));e=K2.eye;camset((.30,216.42+.02*t,1.20),(1.28,217.56,1.12),39,focus=e,fs=3.4,t=t)
def s_hold(t):
    start(0,1,1,eel_=1,fam=1);giant(0,open=.95);fing(t);u=ss(.5,1.1,t);v=ss(.9,1.5,t);w_=ss(1.1,1.7,t);famset(t,look1=(-26*v+20*(1-v),2),look2=(26*w_-20*(1-w_),2),lookm=(34*u,4));camset((0,214.60+.10*t,1.40),(.02,218.6,1.25),27,focus=(.2,218.2,1.0),fs=7,t=t)
def s_sign(t):
    start(0,1,eel_=1);giant(t,say='e10',off=.7);fing(t,look=(0,0));camset((2.55-.05*t,284.6+.05*t,SGP.z+1.55),(2.75,291,SGP.z+2.55),30,focus=SGP+Vector((0,0,1.7)),fs=9,t=t)
def s_port(t):
    start(fin=1);BURN(0);WB.inputs[1].default_value=.4
    FN.put(0,-40,14,look=(-8,10));FN.sides();FN.done(0,open=.1);FS_.set(0)
    for l in FL_:l.hide_render=True
    L_=light('pl','AREA',(-1.2,-42,2.4),(.6,1,-.4),60,(1,.9,.8),size=1);q=quad('pbg',[(-3,-38.8,0),(3,-38.8,0),(3,-38.8,3),(-3,-38.8,3)],mat('pbgm',color=(.18,.24,.27),rough=.9));camset((0,-41.7,1.56),(0,-40,1.55),50,fs=5)
SHOTS=[('walk',4.5,s_walk),('drip',4.7,s_drip),('gum',3.6,s_gum),('crunch',3.0,s_crunch),('note',2.7,s_note),('arm',2.7,s_arm),('stal',2.4,s_stal),('suit',2.6,s_suit),('feet',2.2,s_feet),('bec',3.4,s_bec),('roomy',3.0,s_roomy),('bat',3.1,s_bat),('swell',2.5,s_swell),('big',4.6,s_big),('spel',3.1,s_spel),('fam',3.2,s_fam),('zoom',4.1,s_zoom),('k1',3.8,s_k1),('k2',3.9,s_k2),('hold',3.4,s_hold),('sign',4.6,s_sign)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
exec(open('~/w/render.py').read())
def draw(f,out,fnx=None):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    if fnx:n,fn=fnx
    t0=time.time();CAM.animation_data_clear();s=bpy.context.scene;mb=n=='zoom';s.render.use_motion_blur=mb;s.render.motion_blur_shutter=.5;s.frame_set(10);fn((f-a)/FPS)
    if mb:s.frame_set(10)
    t1=time.time();anchors(out[:-4]+'.json');s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='test':
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),int(os.environ.get('TH','1')))
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@')
        try:
            if n=='port':bpy.context.scene.render.resolution_x=640;bpy.context.scene.render.resolution_y=800;draw(0,f'~/w/t/port.exr',('port',s_port));setup(w,w*9//16,int(sys.argv[3]),1);continue
            a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*FPS),f'~/w/t/{n}_{u or .5}.exr')
        except Exception:import traceback;traceback.print_exc()
    print('TOTAL',TOTAL,TOTAL/FPS)
