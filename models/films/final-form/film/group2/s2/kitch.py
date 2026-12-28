# shared by scene 2 and the burger ad: the closed burger kitchen, fried eel, crab wife and four-year-old, bucket and tongs
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from sets import *;from bear import *;from bear import _tubeob,steel_;import lip
from crab import Crab;from gummy import Gummies
A_np=np.array
ptex();s_=bpy.context.scene;w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.36,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.16;s_.view_settings.view_transform='AgX'
G=Set();G.steel=mat('steel',color=(.45,.45,.46),rough=.35,metal=1);G.dark=mat('dark',color=(.03,.03,.033),rough=.45)
class _FN:fh=object()
FN=_FN();rr=random.Random(21)
BOIL,KITO=track_new(kitchen);FXL=[]
def fx(kind,p,s=1,d=None,**k):FXL.append((kind,Vector(p),s,None if d is None else Vector(d),k))
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,up='Y'):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def plight(n,e,r,c=(1,.42,.11)):l=bpy.data.objects.new(n,bpy.data.lights.new(n,"POINT"));sc().objects.link(l);l.data.energy=e;l.data.shadow_soft_size=r;l.data.color=c;l.visible_camera=False;return l
FL_=[None]*3+[plight('fl3',0,.06)]
def vis(L,on):
    for o in L:o.hide_render=not on
