import sys;from town import *
import time

cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(cam);SC.camera=cam
r=SC.render;r.engine='CYCLES';r.resolution_x=1280;r.resolution_y=720;c=SC.cycles;c.samples=8;c.use_denoising=True;SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='JPEG';r.threads_mode='FIXED';r.threads=2
def shot(n,p,t,l):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;r.filepath=f'~/w/t/{n}.jpg';bpy.ops.render.render(write_still=True)
J=Jester();c.max_bounces=3
place('t' if sys.argv[1]!='k' else 'k')
if sys.argv[1]=='t':J.pose(x=-3,y=0,yaw=90,dist=.2);shot('t_front',(1.6,-.55,1.25),(-3,-.1,1.35),30)
if sys.argv[1]=='s':J.pose(x=-.2,y=0,yaw=90,dist=.2);t0=time.time();shot('t_side',(-.6,-3.9,1.35),(0,.5,1.35),30);print('OK',time.time()-t0)
if sys.argv[1]=='k':J.pose(x=TX,y=0);shot('t_king',(TX-.6,-6.4,1.5),(TX,0,1.75),26)
