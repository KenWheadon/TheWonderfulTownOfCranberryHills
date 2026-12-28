import sys,time;sys.path[:0]=['~/w','~/w/g6']
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from gnomes import *
t=time.time();C=Crowd(4);print('bake',time.time()-t,sum(len(m.vertices) for r in C.R for m in r))
for i in range(4):C.runner(i,-1+i*.5,0,0,0,i*1.2);C.eater(i,-1+i*.5,.8,0,0,.2*i);C.stander(i,-1+i*.5,1.6,0,0)
print(C.hm[0],[max(v.co.z for v in m.vertices) for m in C.S])
s=bpy.context.scene;s.camera=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(s.camera);s.camera.location=(-.25,-4,1.2);s.camera.rotation_euler=(Vector((-.25,.6,.35))-s.camera.location).to_track_quat('-Z','Y').to_euler();s.camera.data.lens=50
l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN'));l.data.energy=4;l.rotation_euler=(.8,.3,0);sc().objects.link(l);w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.5
quad('f',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],mat('f',color=(.4,.4,.4)))
exec(open('~/w/render.py').read().split('def anchors')[0]);setup(960,540,4,2);s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='JPEG';s.render.filepath='/tmp/g.jpg';s.view_settings.view_transform='AgX';t=time.time();bpy.ops.render.render(write_still=True);print('r',time.time()-t)
