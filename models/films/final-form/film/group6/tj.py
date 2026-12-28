import sys,math;sys.path[:0]=['~/w','~/w/g6']
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from eel import Eel
from jaws2 import *
E_=Eel();s_=bpy.context.scene;src=open('~/w/film.py').read();EE=E_;exec(src[src.index('# ---- crispy batter'):src.index('# ---- mop bucket')]);fried(True)
J=Jaws2(E_);s=s_;s.camera=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(s.camera)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.4,.45,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN'));l.data.energy=4;l.rotation_euler=(.7,-.8,0);sc().objects.link(l)
exec(open('~/w/render.py').read().split('def anchors')[0]);setup(640,360,4,2);s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='JPEG'
for i,(o,k,q) in enumerate(((1,0,0),(1,1,.1),(1,1,1))):
    E_.put(0,0,0,z=-E_.floor,lean=10);E_.sides();E_.done(0,open=o,pitch=12,lid=.3);J.pose(k,q);p=E_.fh.H.translation;s.camera.location=(p.x+.62,p.y-.72,p.z+.05);s.camera.rotation_euler=(p+Vector((0,-.15,-.05))-s.camera.location).to_track_quat('-Z','Y').to_euler();s.camera.data.lens=50;s.render.filepath=f'/tmp/j{i}.jpg';bpy.ops.render.render(write_still=True)
