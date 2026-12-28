import sys;from props import *
import time
exec(open('~/w/s/look.py').read().split("t0=time.time();J=Jester()")[0].split('import time\n')[1])
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(cam);SC.camera=cam
r=SC.render;r.engine='CYCLES';r.resolution_x=1280;r.resolution_y=720;c=SC.cycles;c.samples=8;c.use_denoising=True;SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='JPEG';r.threads_mode='FIXED';r.threads=2
def shot(n,p,t,l):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;r.filepath=f'~/w/t/{n}.jpg';bpy.ops.render.render(write_still=True)
if sys.argv[1]=='p':
    J=Jester();J.pose(x=1.0,y=.3,hl=(.2,-.55,.88),hr=(-.2,-.55,.88))
    X=[jball(0),pie(),hat(),crown(),sceptre(),chicken()]
    for i,q in enumerate(X):q.at(MM((-1.1+.32*i,-.5,.25 if i!=5 else .3),rot('x',25)@rot('z',30)))
    fs=fishset(4)
    for i,f in enumerate(fs):f.pose((-1.2+.45*i,-.4,.85),rot('z',90),bend=.3*(i-1))
    shot('props',(0,-3.2,.9),(.0,0,.72),42)
if sys.argv[1]=='b':
    B=Blast(fishset(14),1)
    for t in(.08,.35,1.6):t0=time.time();B.go((0,0,0),t);print('blast',t,time.time()-t0,len(B.c.o.data.vertices));shot('blast%g'%t,(0,-4.2,1.3),(0,0,.7),32)
