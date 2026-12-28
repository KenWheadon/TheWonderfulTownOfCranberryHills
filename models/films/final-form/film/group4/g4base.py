"""group 4 shared base: people, camera, walking, shot runner. A scene file sets SCENE, defines shots, then exec's g4run.py"""
import sys,os;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cast import *
from crab import img_from,Crab,tube,bez,nrm,A as AR
import lip
SC=bpy.context.scene;SC.view_settings.view_transform='AgX'
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));SC.collection.objects.link(CAM);SC.camera=CAM
D=lambda k:LN[k]['dur'];TL=lambda x,y,z:Matrix.Translation((x,y,z));RO=lambda a,ax:Matrix.Rotation(math.radians(a),4,ax);SCL=lambda a,b,c:Matrix.Diagonal((a,b,c,1))
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,roll=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=((tgt-loc).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=900;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus if focus is not None else tgt)-loc).length;d.dof.aperture_fstop=fs
def lamp(p,t,e,sz,c,typ='AREA',sy=None):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l',typ));l.data.energy=e;l.data.color=c;l.location=p
    if typ=='AREA':
        l.data.size=sz
        if sy:l.data.shape='RECTANGLE';l.data.size_y=sy
    elif typ=='POINT':l.data.shadow_soft_size=sz
    l.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(l);l.visible_camera=False;l.visible_glossy=False;return l
def sun(d,e,c,ang=1.2):
    l=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));l.data.energy=e;l.data.color=c;l.data.angle=math.radians(ang);SC.collection.objects.link(l);l.rotation_euler=Vector(d).normalized().to_track_quat('Z','Y').to_euler();return l
def world(c=(.3,.36,.45),e=.16,sky=None):
    w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;nt=w.node_tree;b=nt.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
    if sky is not None:
        S=Vector(sky).normalized();k=nt.nodes.new('ShaderNodeTexSky');k.sky_type='MULTIPLE_SCATTERING';k.sun_disc=False;k.sun_elevation=math.asin(S.z);k.sun_rotation=math.atan2(S.x,S.y);k.air_density=1.2;k.aerosol_density=1.6;nt.links.new(k.outputs[0],b.inputs[0])
    return b
def picmat(name,im,rough=.6,coat=0,em=0,alpha=False):
    """material from a PIL image, without files"""
    m=mat(name,color=(1,1,1),rough=rough,coat=coat);nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=img_from(name,np.asarray(im.convert('RGB'))[::-1]/255.);nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if em:nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return m
def lathe(n,pr,m,at=(0,0,0),k=36):
    v=[(r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),z) for r,z in pr for a in range(k)];o=new(n,v,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(pr)-1) for j in range(k)],m,True);o.location=at;return o
def ball(n,m,r=1,at=(0,0,0),k=24):a=np.linspace(-math.pi/2,math.pi/2,k//2+1);return lathe(n,[(r*math.cos(q)+1e-5,r*math.sin(q)) for q in a],m,at,k)
def hide(obs,h=True):
    for o in obs:o.hide_render=h
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=Vector(ank)-a;D_=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D_*D_-Lb*Lb)/(2*La*D_)));p=Vector(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D_)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.6,lift=.08,drop=.035,lean=2,look=(0,0),amp=1,arms=1,twist=5,run=0,floor=0.):
    dx,dy=math.sin(D2(yaw)),-math.cos(D2(yaw));ph=math.sin(2*math.pi*(d/(2*L)+.25));bz=floor-drop-(.012+.03*run)*amp*math.cos(4*math.pi*d/(2*L))
    s.put(x,y,yaw,z=-s.floor+bz,lean=lean,look=look,twist=twist*ph*amp);sz=s.pz/.95
    for k,off,g in(('l',0,1),('r',.5,-1)):
        c=d/(2*L)+off;n=math.floor(c);u=c-n;D_=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D_+=2*L*q*q*(3-2*q);up=math.sin(math.pi*q);pt=(32+30*run)*math.sin(math.pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;D_*=amp;up*=amp;an=s.head['foot_'+k];leg(s,k,(an.x,an.y-D_,an.z+drop+lift*up+.05*max(0,pt)/26*amp),pt)
    if arms:
        for k,g in(('l',1),('r',-1)):
            q=ph*g*amp
            if run:s.reach(k,(.25*g*sz,(-.08-.24*q)*sz,s.pz+(.20+.12*q)*sz),pole=(g*.6,1,-.2),hand=(-.1*g,-.8,.35));s.curl(k,48)
            else:s.reach(k,(.31*g*sz,(-.05-.17*q*arms)*sz,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
    return ph
