# Group 3: Bureau lobby and Window One. Shared part of film3.py: cast, helpers, props.
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from world import *
import world
import cast2 as C2
import bureau as BR
s_=bpy.context.scene
W.steel=mat('ssteel',color=(.50,.50,.49),rough=.32,metal=1);W.dsteel=mat('sdst',color=(.16,.165,.17),rough=.42,metal=.6);W.rub=mat('srub',color=(.018,.018,.02),rough=.45,coat=.2);W.dark=mat('sdark',color=(.03,.03,.032),rough=.6)
signs();KT=Kart()
for o in KT.ob:o.pass_index=0
FN=Fin();exec(open('~/w/burn.py').read());BURN(1)
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=80;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def show(ob,on=True):
    for o in ob:o.hide_render=not on
SMOK=[o for c in CG for o in c.ob]
# ---- Finley
def finley(t,x,y,yaw,look=(0,0),say=None,off=0,cig=True,arms=True,lean=2,pre=None,g=1,walk=None,z=None,**k):
    """walk: phase in radians, or None when he stands"""
    legs=None;bob=0
    if walk is not None:legs=(22*math.sin(walk),0);bob=.018*abs(math.cos(walk))
    FN.put(x,y,yaw,look=(look[0]+1.5*math.sin(t*.9),look[1]+1.2*math.sin(t*1.3)),lean=lean,legs=legs)
    if walk is not None:
        q=walk;FN.rot('thigh_l',x=-24*math.sin(q));FN.rot('calf_l',x=6+30*max(0,math.sin(q+1.7)));FN.rot('thigh_r',x=24*math.sin(q));FN.rot('calf_r',x=6+30*max(0,-math.sin(q+1.7)))
    FN.arm.matrix_world.translation.z+=(z or 0)-.012*(walk is not None)+bob;FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    if arms:
        FN.sides()
        if walk is not None:
            for s,gg in(('l',1),('r',-1)):FN.reach(s,(.28*gg,-.04+.16*math.sin(walk)*gg,FN.pz-.02),pole=(gg,.9,0),hand=(.05*gg,-.3,-1));FN.curl(s,22)
    if pre:pre()
    FN.show(True);FN.done(t,say,off,**k);burning(t,1,.8*g)
    if cig:mcig(0,L=.075,ash=.6,off=(.012,0),sp=.25)
def nofin():
    FN.show(False);show(SMOK,False);FXL.clear()
    for l in FL_:l.hide_render=True
def drive(t,x,y,yaw,dist,steer=0,look=(0,0),jig=0,arms=True,**k):
    K=Matrix.Translation((x,y,.004*jig*math.sin(t*37)))@Matrix.Rotation(math.radians(yaw),4,'Z');KT.at(K,dist,steer)
    FN.put(0,.235,0,z=.265-FN.pz,lean=0+1.2*jig*math.sin(t*31),look=(look[0],look[1]+1.5*jig*math.sin(t*27)),twist=-steer*.25,legs=(-80,40))
    FN.arm.matrix_world=K@FN.arm.matrix_world;FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    if arms:
        R_=FN.arm.matrix_world.to_3x3()
        for s,g in(('l',1),('r',-1)):FN.hand(s,KT.rim(math.radians(20 if g>0 else 160)-math.radians(steer*2.2)*0)+R_@Vector((.02*g,.07,.03)),d=R_@Vector((-.15*g,-1,-.2)),curl=48,pole=(g,.5,-.7))
    FN.show(True);FN.done(t,**k);burning(t,1,.8);mcig(0,L=.075,ash=.6,off=(.012,0),sp=.25)
# ---- a route walked at constant speed
class Route:
    def __init__(s,P,n=None):
        s.C,s.L=C2._spl([(*q,0) if len(q)==2 else q for q in P],.02)
    def at(s,d):
        u=max(0,min(1,d/s.L))*(len(s.C)-1);i=int(min(u,len(s.C)-2));return Vector(s.C[i]+(s.C[i+1]-s.C[i])*(u-i))
    def yaw(s,d):
        a=s.at(d-.12);b=s.at(d+.12);return math.degrees(math.atan2(b.y-a.y,b.x-a.x))+90

# ---- small paper things
def signtex(fn,w,h,items,bg=(236,232,220),edge=None):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    if edge:d.rectangle((14,14,w-15,h-15),outline=edge,width=8)
    for x,y,t,sz,c in items:d.text((x,y),t,font=font(sz),fill=c,anchor='mm')
    im.save(TX+fn);return TX+fn
class Tickets:
    """a strip of paper numbers. Local: hangs down from the origin along -z, face to -y"""
    N=40;H=.085;Wd=.058
    def __init__(s):
        mats=[mat('tk%d'%k,signtex('tk%d.png'%k,290,425,[(145,60,'BUREAU',44,(60,60,64)),(145,215,str(n),120,(24,24,28)),(145,350,'PLEASE WAIT',34,(60,60,64))],bg=(242,238,226)),rough=.8) for k,n in enumerate((3117,3118,3119,3120))]
        s.o=[];ch=mat('char',color=(.02,.017,.015),rough=1)
        for i in range(s.N):
            o=new('tkt',[(-s.Wd/2,0,-s.H),(s.Wd/2,0,-s.H),(s.Wd/2,0,0),(-s.Wd/2,0,0),(-s.Wd/2,.0004,-s.H),(s.Wd/2,.0004,-s.H),(s.Wd/2,.0004,-s.H+.006),(-s.Wd/2,.0004,-s.H+.006)],[(0,1,2,3)],mats[i%4],uv=[(0,0),(1,0),(1,1),(0,1)]);o.pass_index=2;s.o.append(o)
        s.ch=[box('chr',-s.Wd/2,s.Wd/2,-.0006,.0006,-.004,.002,ch) for _ in range(3)];s.off()
    def off(s):show(s.o+s.ch,False)
    def single(s,M,burn=0,i=0):
        """burn 0..1 eats it from the bottom up"""
        s.off();o=s.o[i];k=1-burn
        if k<=.03:return None
        o.hide_render=False;o.matrix_world=M@Matrix.Diagonal((1,1,k,1))
        o.data.uv_layers[0].data.foreach_set('uv',[0,burn,1,burn,1,1,0,1])
        p=M@Vector((0,0,-s.H*k))
        if burn>0:c=s.ch[0];c.hide_render=False;c.matrix_world=Matrix.Translation(p)@M.to_3x3().to_4x4()
        return p
    def strip(s,pts,n=40,burn=0):
        """tickets along world points (a polyline sampled by length); the part before burn*n is gone"""
        s.off();C,L=C2._spl(pts,.004);st=min(s.H,L/n);ed=None
        for i in range(n):
            if i<burn*n:continue
            a=Vector(C[int(min(len(C)-1,i*st/L*(len(C)-1)))]);b=Vector(C[int(min(len(C)-1,(i+1)*st/L*(len(C)-1)))]);d=(b-a)
            if d.length<1e-4:continue
            z=-d.normalized();x=Vector((0,1,0)).cross(z);x=(x if x.length>.2 else Vector((1,0,0))).normalized();x=(x-z*x.dot(z)).normalized() if 0 else x
            y=z.cross(x);o=s.o[i];o.hide_render=False;o.matrix_world=Matrix.Translation(a)@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Diagonal((1,1,d.length/s.H,1));o.data.uv_layers[0].data.foreach_set('uv',[0,0,1,0,1,1,0,1])
            if ed is None:ed=a
        return ed
