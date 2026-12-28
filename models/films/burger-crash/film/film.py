import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from sets import *;from eel import Eel,RED;from puddle2 import Puddle,DOOR,ROOMO,GUM,BB,BLB,BLE
import lip
ptex();s_=bpy.context.scene;w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.36,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.16;s_.view_settings.view_transform='AgX'
G=Set();G.steel=mat('steel',color=(.45,.45,.46),rough=.35,metal=1);G.dark=mat('dark',color=(.03,.03,.033),rough=.45)
FN=Fin();EE=Eel();PU=Puddle()
exec(open('~/w/burn.py').read())
BOIL,KITO=track_new(kitchen)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
BGM=burger_mesh();FRM=fry_meshes();BAG=[Bag(),Bag()];SHK=Shaker();PH=Phone()
SIGN=quad('sign',[(-.40,-.30,0),(.40,-.30,0),(.40,.30,0),(-.40,.30,0)],mat('signm',TX+'sign.png',rough=.75));SIGNB=[SIGN];SIGN.matrix_world=frame((0,1.55,1.55),(0,-1,0))
# ---- food pile where the eel will come up
EP=Vector((0,.42,0));rr=random.Random(21);NF=330;FR=[];BU=[]
for i in range(NF):
    o=inst(rr.choice(FRM),'fry');u=i/NF;s=.30*(1-.45*u);face=i%14==0;x,y=(rr.gauss(0,.30),rr.gauss(-.18,.12)) if face else(rr.gauss(0,s),rr.gauss(0,s*.62));d=math.hypot(x,y/.62)
    z=.085+(.05 if face else .19*u*math.exp(-(d/.34)**2)+rr.uniform(0,.02));FR.append(dict(o=o,p=EP+Vector((x,y,z)),u=u,s=(rr.uniform(-.05,.05),rr.uniform(-.04,.04)),e=(rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(0,6.28)),sp=(rr.uniform(-9,9),rr.uniform(-9,9),rr.uniform(-4,4)),a=rr.uniform(-.4,.4),h=rr.uniform(.2,.7)))
BPOS=[(-.02,.02,.24),(-.27,-.02,.15),(.25,.03,.17),(.08,-.17,.17),(-.13,-.18,.15),(-.42,.10,.10),(.43,.10,.10),(-.10,.18,.22),(.14,.16,.22),(.30,-.19,.11),(-.34,-.21,.11)]
for i,(x,y,z) in enumerate(BPOS):BU.append(dict(o=inst(BGM,'bur'),p=EP+Vector((x,y,z)),e=(rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(0,6)),sp=rr.uniform(-5,5)))
HB=inst(BGM,'headb');HANDB=inst(BGM,'handb')
def eul(e):return Matrix.Rotation(e[2],4,'Z')@Matrix.Rotation(e[1],4,'Y')@Matrix.Rotation(e[0],4,'X')
def food(f0=None,f1=None,tf=0,src=None,nb=0,tb=None,out=0,jig=0,t=0,flen=2.):
    """fries number u<f0 already lie there, the ones up to f1 fall during flen seconds from src; nb burgers lie there, tb = time since the next ones started falling; out pushes the pile away from the eel"""
    for q in FR:
        o=q['o'];u=q['u'];o.hide_render=False;p=q['p'].copy();R_=eul(q['e'])
        if f0 is None or u>=f1:o.hide_render=True;continue
        if u>=f0:
            ts=(u-f0)/(f1-f0)*flen;d=.46+.1*q['h'];k=(tf-ts)/d
            if k<=0:o.hide_render=True;continue
            if k<1:a=src+Vector((q['s'][0],q['s'][1],0));p=a.lerp(p,k);p.z=a.z+(q['p'].z-a.z)*k*k;g=(1-k)*d;R_=eul([q['e'][j]+q['sp'][j]*g for j in range(3)])
        if out:p,R_=shove(p,R_,q['a'],q['h'],out,q['sp'][0])
        p.z+=jig*.02*abs(math.sin(t*23+u*90));o.matrix_world=Matrix.Translation(p)@R_
    for i,q in enumerate(BU):
        o=q['o'];o.hide_render=False;p=q['p'].copy();R_=eul(q['e']);sq=1
        if i>=nb:
            if tb is None:o.hide_render=True;continue
            q_=tb-(i-nb)*.24;k=q_/.5
            if k<=0:o.hide_render=True;continue
            if k<1:a=Vector((p.x*.4-.12,p.y-.05,1.75));a.z=1.75;p=a.lerp(p,k);p.z=a.z+(q['p'].z-a.z)*k*k;R_=eul((q['e'][0]+q['sp']*(1-k)*.6,q['e'][1],q['e'][2]))
            else:z=(q_-.5);sq=1-.28*math.exp(-z*11)*math.cos(z*38)
        if out:p,R_=shove(p,R_,q['sp']*.05,.4,out,q['sp']*.7)
        p.z+=jig*.03*abs(math.sin(t*21+i*2));o.matrix_world=Matrix.Translation(p)@Matrix.Scale(1.12,4)@Matrix.Diagonal((1/sq**.5,1/sq**.5,sq,1))@R_
def shove(p,R_,a,h,out,sp):
    d=Vector((p.x-EP.x,p.y-EP.y));r=max(d.length,.02);ang=math.atan2(d.y,d.x)+a*.5;w=max(0,1-r/.42);r1=r+(.36-.55*r)*w+.05;k=min(1,out*(1.2+.4*h));q=Vector((EP.x+r1*math.cos(ang),EP.y+r1*.8*math.sin(ang),.055+.05*w*h));s=p.lerp(q,k);s.z+=(.12+.45*h)*w*4*k*(1-k)*1.;return s,Matrix.Rotation(sp*k*(1-k)*2,4,'X')@R_
# ---- salt grains and bubbles
0
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1);io=bpy.context.object;SM=io.data;SM.materials.append(mat('grain',color=(.92,.92,.92),rough=.25));bpy.data.objects.remove(io);GR=[(inst(SM,'gr'),rr.random(),rr.gauss(0,1),rr.gauss(0,1),rr.uniform(.0016,.0034)) for _ in range(260)]
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1);io=bpy.context.object;bpy.ops.object.shade_smooth();BM_=io.data;BM_.materials.append(mat('obub',color=(.80,.46,.12),rough=.05,coat=1));bpy.data.objects.remove(io);BB=[(inst(BM_,'bb'),rr.random(),rr.uniform(-1,1),rr.uniform(-1,1),rr.uniform(.006,.022),rr.uniform(1.6,3.4)) for _ in range(210)]
def grains(p,t,on,spread=.11,floor=.12):
    for o,ph,a,b,r in GR:
        o.hide_render=True;u=(t*1.9+ph)%1;born=t-u/1.9
        if on(born):d=u*.95;o.hide_render=False;z=p.z-2.6*d*d-.3*d;o.location=(p.x+a*spread*d*1.3+.015*a,p.y+b*spread*d*1.0+.012*b,max(floor,z));o.scale=(r,)*3
def bubbles(t,k,c=(0,0),z=.86,sx=.58,sy=.38,near=.0):
    for i,(o,ph,a,b,r,v) in enumerate(BB):
        o.hide_render=i>=k*len(BB);n=int(t*v+ph);u=(t*v+ph)%1;h=lambda s:(math.sin((i+1)*12.9898+n*78.233+s)*43758.5453)%1*2-1
        x,y=h(0),h(3.1)
        if near and i%3:an=h(5)*math.pi;q=.17+.10*abs(h(7));x,y=(c[0]+q*math.cos(an))/sx,(c[1]+q*.9*math.sin(an))/sy
        g=r*min(1,u*3)*(1 if u<.9 else (1-u)*10);o.location=(max(-1,min(1,x))*sx,max(-1,min(1,y))*sy,z+g*.25);o.scale=(g,g,g*.8)
# ---- crispy batter
BAT=noise_mat('batter',(.20,.062,.010),(.56,.25,.045),17,.5,1.0,.34,.62,coat=.22,sss=.05)
def crunchy():
    nt=BAT.node_tree;b=nt.nodes['Principled BSDF'];u=[n for n in nt.nodes if n.type=='BUMP'][0];u.inputs['Distance'].default_value=.012
    for n in nt.nodes:
        if n.type=='TEX_NOISE' and n.outputs[0].links[0].to_node==u:n.inputs['Scale'].default_value=75;n.inputs['Detail'].default_value=6
crunchy();tx=bpy.data.textures.new('crunch','CLOUDS');tx.noise_scale=.028;tx.noise_depth=2;FRIED=[]
for o in list(EE.objs.values())+EE.xt:
    e=[x for q in EE.fh.eyes for x in q['obs']]
    if o in e or o in EE.fh.teethob or o is EE.fh.thr or o in EE.fh.nos:continue
    for i,m in enumerate(o.data.materials):
        if i==0:FRIED.append((o,i,m))
    if o not in(EE.fh.fl,EE.fh.dors):d=o.modifiers.new('crunch','DISPLACE');d.texture=tx;d.strength=.030;d.mid_level=.42;d.texture_coords='LOCAL';d.show_render=d.show_viewport=False
def fried(on):
    for o,i,m in FRIED:
        o.data.materials[i]=BAT if on else m
        if 'crunch' in o.modifiers:o.modifiers['crunch'].show_render=o.modifiers['crunch'].show_viewport=on
# ---- mop bucket
def bucket():
    y=mat('bky',color=(.80,.46,.02),rough=.35,coat=.4);n=40;pr=[(.17,.05),(.235,.36),(.245,.365),(.245,.38),(.225,.38),(.16,.07),(0,.07)];e=[newm('bk',[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)],gridf(len(pr),n,True),y)]
    for a in range(4):q=a*math.pi/2+.7;e.append(cyl('bw',.025,0,.05,.14*math.cos(q),.14*math.sin(q),G.dark,14))
    return e
BKP=Vector((1.02,-.62,0));BK=bucket()
for o in BK:o.location=o.location+BKP
MOV=[q['o'] for q in FR+BU]+[HB,HANDB]+BAG[0].ob+BAG[1].ob+SHK.ob+PH.ob+[g[0] for g in GR]+[b[0] for b in BB]
SMOK=[o for c in CG for o in c.ob]
for o in bpy.context.scene.objects:
    if o.type=='MESH':o.pass_index=0
for o in MOV+PU.ob+list(EE.objs.values())+EE.xt+BK:o.pass_index=2
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
# ================= staging
def start(kit=False):
    FXL.clear();fried(False);BURN(1);BLB.data.energy=BLE
    for o in ROOMO:o.hide_render=kit
    for o in KITO+BK:o.hide_render=not kit
    for o in MOV+SMOK+SIGNB:o.hide_render=True
    FN.show(True);EE.show(False);PU.show(not kit);DOOR.rotation_euler=(0,0,math.radians(103))
FX,FY,FW=-1.10,.36,62;LKD=16
def finley(t,x=FX,y=FY,yaw=FW,look=(0,14),say=None,off=0,cig=True,arms=True,lean=2,pre=None,g=1,**k):
    FN.put(x,y,yaw,look=(look[0]+1.5*math.sin(t*.9),look[1]+LKD+1.2*math.sin(t*1.3)),lean=lean)
    if arms:FN.sides()
    if pre:pre()
    FN.done(t,say,off,**k);burning(t,1,.8*g)
    if cig:mcig(0,L=.075,ash=.6,off=(.012,0),sp=.25)
def nofin(t,**k):finley(t,**k);FN.show(False);[o.__setattr__('hide_render',True) for o in SMOK];FXL.clear()
def talkm(k,t,off,base=0.):
    T=lip.TR[k];i=(t-off)*FPS
    if not 0<=i<len(T)-1:return base
    f=T[int(i)];return min(.75,max(base,f['jawOpen']/.22*.42+.28*f.get('aa_02',0)+.18*f.get('ow_08',0)))
EYE=Vector((FX+.1,FY-.1,1.55))
def pud(t,say=None,off=0,**k):
    k.setdefault('look',(-1.1,-1.5,1.5));k.setdefault('lid',.42+.58*blink(t,2.2));PU.pose(t=t,mouth=talkm(say,t,off,k.pop('mouth',.0)) if say else k.pop('mouth',.02+.02*math.sin(t*2)),**k)
def bagat(i,k,p,rot_=None,**kw):
    g=FN.hold(k,p,**kw);BAG[i].at(Matrix.Translation(g)@(rot_ or Matrix.Identity(4))@Matrix.Translation((0,0,-.335)))
def eel(t,x=0,y=None,yaw=0,z=0,arms='sides',hy=0,**k):
    BLB.data.energy=BLE*.30;EE.show(True);EE.put(x,EP.y if y is None else y,yaw,z=-EE.floor+z,lean=k.pop('lean',2))
    if arms=='sides':EE.sides()
    elif arms:arms()
    EE.done(t,yaw=hy,**k)
def headburger(t):
    HB.hide_render=False;HB.matrix_world=EE.fh.H@Matrix.Translation((0,-.055,.092))@Matrix.Rotation(.12,4,'X')@Matrix.Rotation(.10*math.sin(t*2),4,'Y')@Matrix.Scale(1.0,4)
def stuck(t,n=7):
    """fries caught on his shoulders"""
    M_=EE.arm.matrix_world@Matrix.Translation(EE.pos('spine_03'))@EE.glob('spine_03').to_4x4()@Matrix.Translation(-EE.head['spine_03']);nk_=EE.head['neck_01']
    for i,(x,y,z,a) in enumerate(((.115,-.01,-.012,.4),(-.125,.0,-.016,-.5),(.150,-.03,-.030,1.4),(-.095,-.035,.0,2.0),(-.155,.02,-.030,.9))[:n]):o=FR[-1-i]['o'];o.hide_render=False;o.matrix_world=M_@Matrix.Translation(nk_+Vector((x,y,z)))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(.25,4,'Y')
# ================= shots, back room
def s_est(t):
    start();nofin(t,x=.1,y=3.5,g=1.1*ss(1.5,2.6,t));DOOR.rotation_euler=(0,0,math.radians(4*ss(2.4,2.9,t)));pud(t,'p1',.75,look=(.5,-2.2+.2*t,.9) if t<2.3 else(-2.2,-.3,.8),lid=.6);cam((.55-.12*t,-2.75+.10*t,.98-.03*t),(.0,.25,.42),28,focus=(0,-.4,.15),fs=4,t=t)
def s_door(t):
    start();k=ss(.15,.75,t);DOOR.rotation_euler=(0,0,math.radians(103*k));w_=ss(.8,1.9,t);y=3.75-1.15*w_;st=math.sin(t*7.5)*(.8<t<1.95)
    FN.put(.0,y,4,look=(0,6),lean=2,legs=(16*st,6));FN.rot('thigh_l',x=-16*st);FN.sides();FN.done(t);burning(t);mcig(0,L=.075,ash=.6,off=(.012,0),sp=.25)
    pud(t,look=(-2.2,-.5,.9),lid=.35);cam((.38,-2.35+.07*t,1.02),(-.04,1.4,.84),30,focus=(0,2.8,1.5),fs=4,t=t)
def s_f1(t):
    start();pud(t);finley(t,say='f1',off=.75,look=(0,16+6*ss(.2,.6,t)));cam((-.18-.02*t,-.78,1.28),(FX+.06,FY-.05,1.55),44,focus=(FX+.1,FY-.15,1.55),fs=2.8,t=t)
def s_p2(t):
    start();nofin(t);pud(t,'p2',.45,brow=.3);cam((-.28+.04*t,-1.90,1.02),(.0,-.36,.08),37,focus=(0,-.45,.12),fs=3.2,t=t)
def s_f2(t):
    start();pud(t,look=(-1.1,-1.5,1.5));finley(t,say='f2',off=.5,look=(0,26));cam((1.35-.05*t,-2.35+.05*t,1.15),(-.36,.20,.78),28,focus=(FX+.2,FY,1.4),fs=5,t=t)
def s_p3(t):
    start();nofin(t);b=ss(1.75,1.85,t)*(1-ss(2.05,2.35,t));pud(t,'p3',.45,mouth=.02+.45*b,bump=.6*b,wob=b,look=(.7,-1.6,.9) if 1.3<t<1.7 else (-1.1,-1.5,1.5),lid=.5+.3*b)
    if b>.05:FL_[3].hide_render=True
    cam((.34-.03*t,-1.78,.92),(.02,-.36,.08),37,focus=(0,-.45,.12),fs=3.2,t=t)
def lift(t,a=.2,b=.8):
    u=ss(a,b,t);R_=FN.arm.matrix_world.to_3x3()
    for i,(k,g) in enumerate((('l',1),('r',-1))):
        p=FN.arm.matrix_world@Vector((.27*g,-.30-.10*u,FN.pz+.10+.30*u));bagat(i,k,p,Matrix.Rotation(math.radians(FW+8*g),4,'Z'),d=R_@Vector((-.1*g,-.8,-.45)),curl=45,thumb=25,pole=(g,.6,-.7))
def s_f3(t):
    start();pud(t);finley(t,say='f3',off=.95,look=(0,14),arms=False,pre=lambda:lift(t));cam((.42-.04*t,-1.55,1.18),(FX+.12,FY-.05,1.32),38,focus=(FX+.2,FY-.2,1.4),fs=3.5,t=t)
def s_f4(t):
    start();pud(t);finley(t,say='f4',off=.2,look=(0,14),arms=False,pre=lambda:lift(t+2));cam((-.12-.02*t,-.95,1.42),(FX+.08,FY-.05,1.52),42,focus=(FX+.1,FY-.15,1.55),fs=2.8,t=t)
def s_sign(t):
    start(True);PU.show(False);nofin(t,x=-1.3,y=.3,g=0)
    for o in SIGNB:o.hide_render=False
    for o in KITO:
        if o.name.startswith(('hood','hr')):o.hide_render=True
    cam((-.22+.05*t,.20,1.48),(0,1.55,1.55),46,focus=(0,1.55,1.55),fs=2.8,t=t)
def pourarm(t,w_,both=True):
    R_=FN.arm.matrix_world.to_3x3()
    for i,(k,g) in enumerate((('l',1),('r',-1))):
        if i and not both:break
        q=Vector((-.30+.04*g,EP.y-.18*g,1.12+.02*math.sin(w_*17+g)));ax=(Vector((.62,.0,-.80))).normalized();M=ax.to_track_quat('Z','X').to_matrix().to_4x4();FN.hold(k,q+Vector((-.10,-.02*g,.12)),d=(.8,-.1*g,-.45),curl=50,thumb=25,pole=(g,.6,-.7));BAG[i].at(Matrix.Translation(q-ax*.36)@M)
SRC=Vector((-.24,.42,1.08))
def s_pour(t):
    start();finley(t,x=-1.0,look=(4,22),arms=False,lean=8,pre=lambda:pourarm(t,t));food(0,.72,t-.15,SRC,flen=2.9);pud(t,'p4',1.6,look=(-.5,-.9,1.4),lid=.25);cam((1.15-.06*t,-2.45,1.12),(-.36,.30,.88),32,focus=(-.1,.2,.7),fs=5,t=t)
def s_burg(t):
    start();nofin(t,x=-1.0);food(.72,1.0,t,Vector((-.1,.42,1.4)),flen=1.6,nb=0,tb=t-.05);pud(t,look=(-.1,-1.2,1.6),lid=.2,mouth=.16+.10*math.sin(t*9));cam((.32-.03*t,-2.0,.95),(0,-.06,.16),33,focus=(0,0,.2),fs=4,t=t)
def shakearm(t):
    sh=.035*math.sin(t*21)*(.2<t<2.0);p=Vector((-.13,.16,.98+sh));ax=Vector((.25,-.02,-1)).normalized();g=FN.hold('r',p,d=(.75,-.45,-.25),curl=40,thumb=26,pole=(-1,.4,-.6));SHK.at(Matrix.Translation(g-ax*.034)@ax.to_track_quat('Z','X').to_matrix().to_4x4());return g+ax*.06
def s_salt(t):
    start();P=[0]
    def pre():FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1));P[0]=shakearm(t)
    finley(t,x=-.92,y=.40,look=(8,26),arms=False,lean=12,pre=pre);food(1,1.01,9,SRC,nb=11);grains(P[0],t,lambda b:b>.2);pud(t,'p5',1.3,look=(-.4,-.9,1.3),lid=.35+.5*ss(1.1,1.4,t),brow=-.8*ss(.9,1.3,t),salt=.62*ss(.4,2.4,t));cam((.85-.03*t,-2.45,1.16),(-.26,.20,.78),31,focus=(-.05,.1,.6),fs=5,t=t)
def s_rum(t):
    start();nofin(t,x=-1.0);k=ss(.15,1.6,t);food(1,1.01,9,SRC,nb=11,jig=k,t=t);pud(t,look=(.25,-1.2,.5),lid=.1,mouth=.10+.10*k,bump=k,bulge=.16*k,salt=.62);cam((.10,-1.95+.06*t,.88),(0,.0,.18),33,focus=(0,.1,.2),fs=4,t=t,shake=k*.8)
def risez(t):return -1.95+1.95*(1-(1-min(1,max(0,(t-.15)/1.25)))**2.6)
def s_rise(t):
    start();zz=risez(t);finley(t,x=-1.15,y=.55,yaw=70,look=(0,6-10*ss(.2,.7,t)),flare=.8*ss(.2,.4,t)*(1-ss(1,1.6,t)));out=ss(.05,.75,t);food(1,1.01,9,SRC,nb=11,out=out,jig=.4*(1-ss(.8,1.4,t)),t=t)
    up=1-ss(1.5,2.2,t);k=.5*ss(.3,.8,t)*up
    def arm():
        EE.sides()
        if k>.01:
            for q,g in(('l',1),('r',-1)):EE.reach(q,(.31*g+.30*g*k,-.03-.2*k,EE.pz-.04+.55*k),pole=(g,.9,0),hand=(.4*g,-.4,-.4+1.4*k));EE.curl(q,18)
    eel(t,yaw=6,z=zz,arms=arm,lid=1-.55*ss(1.2,1.7,t),open=.9*ss(.35,.6,t)*(1-ss(1.1,1.5,t)),pitch=-22*(1-ss(.9,1.5,t)),hy=-24*ss(1.1,1.8,t));headburger(t);stuck(t);BU[0]['o'].hide_render=True
    pud(t,look=(.1,-.9,1.4),lid=.05,mouth=.22*(1-ss(1,2,t)),bump=.8*(1-ss(.8,1.8,t)),bulge=.14*(1-ss(.3,1.0,t)),salt=.62);cam((.55-.05*t,-3.25+.05*t,1.0),(-.22,.40,1.03),29,focus=(0,.4,1.1),fs=5.6,t=t,shake=.8*(1-ss(.6,1.3,t)))
def after(t,nofinl=True,**k):
    start()
    if nofinl:nofin(t,x=-1.15,y=.55,yaw=70)
    food(1,1.01,9,SRC,nb=11,out=1);BU[0]['o'].hide_render=True
    pud(t,look=(.1,-.9,1.4),lid=.4,salt=.62)
def s_e1(t):
    after(t);eel(t,yaw=8,say='e1',off=.45,lid=.44+.56*blink(t,.9),yaw_=0) if 0 else eel(t,yaw=8,say='e1',off=.45);headburger(t);stuck(t);cam((.62-.03*t,-.98,1.72),(.0,.27,1.77),42,focus=(.02,.15,1.8),fs=3.5,t=t)
def s_e2(t):
    after(t);u=ss(.1,.8,t);P=[0]
    def arm():
        EE.sides();P[0]=EE.hold('r',Vector((-.13,.04,1.20+.14*u)),d=(.35,-.55,.55),curl=30,thumb=12,pole=(-1,.4,-.6))
    eel(t,yaw=4,arms=arm,say='e2',off=.7,pitch=12*u,yaw_=0) if 0 else eel(t,yaw=4,arms=arm,say='e2',off=.7,pitch=10*u,head=(.02,.25,.0));HANDB.hide_render=False;HANDB.matrix_world=Matrix.Translation(P[0]+Vector((.045,-.03,-.022)))@Matrix.Rotation(-.25,4,'Y')@Matrix.Rotation(.25,4,'X');stuck(t);headburger(t);cam((-.58+.03*t,-1.38,1.55),(-.02,.25,1.61),42,focus=(-.02,.10,1.6),fs=3.5,t=t)
    bpy.data.objects['string'].hide_render=True  # it hung right across his face in this shot
def phonehand(t,c,n):
    EE.sides();n=Vector(n).normalized();M=frame(c,n);g=EE.hold('r',Vector(c)-Vector(M.col[0][:3])*.034-Vector(M.col[1][:3])*.045,d=tuple(Vector(M.col[1][:3])*.75+Vector(M.col[0][:3])*.55-n*.35),tw=0,curl=34,thumb=8,pole=(-1,.5,-.7));PH.at(M)
def s_phone(t):
    after(t);eel(t,yaw=0,arms=lambda:phonehand(t,(-.10,.08,1.32),(.05,.72,.70)),pitch=30,lid=.4,head=(.03,.25,0));cam((-.02+.01*t,.44,1.80),(-.095,.085,1.315),62,focus=(-.10,.08,1.32),fs=4,t=t);[o.__setattr__('hide_render',True) for o in EE.fh.all]
def s_e3(t):
    after(t);b=max(0,1-abs(t-.55)/.22,1-abs(t-2.35)/.25);l=[min(1,.44+.56*b),min(1,.44+.56*max(0,1-abs(t-.68)/.22,1-abs(t-2.35)/.25))];eel(t,yaw=0,arms=lambda:phonehand(t,(-.10,.05,1.36),(.05,.72,.70)),say='e3',off=1.05,pitch=16-12*ss(1.7,2.1,t),lids=l,head=(.02,.26,0));headburger(0);stuck(t);cam((.46-.02*t,-.92+.08*t,1.62),(.0,.18,1.74),44,focus=(.02,.12,1.78),fs=3.2,t=t)
def s_f5(t):
    after(t,False);finley(t,x=-1.15,y=.55,yaw=48,look=(24,2),say='f5',off=.65);cam((-.42,-.75,1.56),(-1.10,.50,1.56),44,focus=(-1.08,.4,1.56),fs=2.8,t=t)
# ================= shots, kitchen
KFX,KFY,KFW=-1.22,.10,48;HY=dict(hy=-26)
def kst(t,say=None,off=0,look=(14,4),mouth=0,pl=(0,0,1.5),fin=True,psay=None,poff=0,**k):
    start(True);PU.show(True);BOIL(t,k.pop('boil',.3));f=finley if fin else nofin;f(t,x=KFX,y=KFY,yaw=KFW,look=look,say=say,off=off)
    pud(t,psay,poff,x=BKP.x,y=BKP.y,z=.352,yaw=-16,r=.205,droop=1.5,look=pl,mouth=mouth,salt=.25)
def s_fry(t):
    kst(t,look=(18,2),boil=.4);u=ss(2.5,3.6,t);eel(t,y=.02,yaw=-14,z=.18-.62*u,say='e4',off=.4,arms='sides',lid=.44,**HY);bubbles(t,.55+.4*u,(0,.02),near=1);fx('haze',(.0,.1,.98),.5+.5*u,(.1,0,1));cam((.20-.05*t,-3.85+.10*t,1.45),(-.02,0,1.16),29,focus=(0,0,1.3),fs=5.6,t=t)
def s_dunk(t):
    kst(t,fin=False,boil=1);u=(t/1.9);eel(t,y=.02,yaw=-14,z=-.62-.62*min(1,u)**1.1-.35*ss(1.5,2.1,t),arms='sides',lid=.44+.56*ss(1.2,1.5,t),head=(0,.27,0));bubbles(t,1,(0,.02),near=1);fx('haze',(.05,.1,.95),1.1,(.15,0,1));cam((.62-.03*t,-1.35,1.32),(.0,.0,1.0),42,focus=(0,-.05,1.02),fs=4,t=t)
def s_wait(t):
    kst(t,look=(24-46*ss(1.0,1.4,t)*(1-ss(1.9,2.2,t)),2),boil=1,pl=(0,0,1.0) if t<1.1 or t>2 else(-1.1,0,1.6),mouth=.05);bubbles(t,1);fx('haze',(0,.1,.95),.9,(.1,0,1));cam((.12,-3.45+.06*t,1.40),(-.04,0,1.0),29,focus=(0,-.1,1.1),fs=5.6,t=t)
def s_up(t):
    kst(t,look=(20,-2),boil=.6,pl=(0,0,1.8));zz=-1.55+1.73*(1-(1-min(1,max(0,(t-.2)/.95)))**2.4);k=ss(.3,.8,t)*(1-ss(1.2,1.7,t));fr_=lambda:EE.sides();eel(t,y=.02,yaw=-14,z=zz,**HY,arms=fr_,say='e5',off=1.7,lid=1-.6*ss(1.1,1.5,t));fried(True);EE.fh.fl.hide_render=True;bubbles(t,.9,(0,.02),near=1);fx('haze',(0,.1,1.0),1.0,(.1,0,1));fx('haze',(.05,.0,1.6),.5*ss(.8,1.2,t),(.1,0,1));cam((.20-.04*t,-3.75+.22*t,1.45),(-.04,0,1.22),31,focus=(0,-.05,1.5),fs=5,t=t)
def s_crisp(t):
    kst(t,fin=False,boil=.4,pl=(0,0,1.8));eel(t,y=.02,yaw=6,z=.18,lid=.44+.56*blink(t,2.3),pitch=6*math.sin(t*2.2));fried(True);EE.fh.fl.hide_render=True;bubbles(t,.6,(0,.02),near=1);fx('haze',(.0,.0,1.75),.55,(.15,0,1));cam((.55-.03*t,-1.05,1.92),(.0,-.12,1.95),44,focus=(.02,-.25,1.97),fs=3.5,t=t)
def s_f6(t):
    kst(t,look=(18+8*ss(1.4,1.7,t),2),say='f6',off=.45,boil=.4);cam((-.35,-1.15+.03*t,1.52),(KFX+.05,KFY-.05,1.54),44,focus=(KFX+.1,KFY-.1,1.55),fs=2.8,t=t)
def s_p6(t):
    kst(t,fin=False,boil=.3,psay='p6',poff=.95,pl=(.75,-2.2,.9),mouth=.0)
    for i in range(6):o=FR[i]['o'];o.hide_render=False;a=i*1.05;o.matrix_world=Matrix.Translation(BKP+Vector((.02+.09*math.cos(a),-.02+.055*math.sin(a),.41+.012*i)))@Matrix.Rotation(a*1.7,4,'Z')@Matrix.Rotation(.3,4,'Y')
    cam((.70+.02*t,-1.62+.07*t,.90),(BKP.x,BKP.y,.39),50,focus=(BKP.x-.03,BKP.y-.08,.44),fs=3.2,t=t)
SHOTS=[('est',3.3,s_est),('door',2.5,s_door),('f1',2.2,s_f1),('p2',1.9,s_p2),('f2',2.6,s_f2),('p3',2.5,s_p3),('f3',2.6,s_f3),('f4',1.75,s_f4),('sign',2.2,s_sign),('pour',3.2,s_pour),('burg',2.3,s_burg),('salt',2.6,s_salt),('rum',1.7,s_rum),('rise',2.7,s_rise),('e1',3.2,s_e1),('e2',3.2,s_e2),('phone',1.9,s_phone),('e3',2.8,s_e3),('f5',1.9,s_f5),('fry',3.7,s_fry),('dunk',2.3,s_dunk),('wait',2.5,s_wait),('up',2.9,s_up),('crisp',1.6,s_crisp),('f6',2.0,s_f6),('p6',3.3,s_p6)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
exec(open('~/w/render.py').read())
import time
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FL_[3].hide_render=True;fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
if len(sys.argv)>1 and sys.argv[1]=='test':
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1)
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
print('TOTAL',TOTAL,TOTAL/FPS)
