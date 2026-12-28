import sys;sys.path.insert(0,'~/w/s')
import bpy,time;bpy.ops.wm.read_factory_settings(use_empty=True)
from crab import *;from mathutils import Vector
sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.5,.6,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
def light(p,t,e,sz,c):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l','AREA'));l.data.energy=e;l.data.size=sz;l.data.color=c;l.location=p;l.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(l)
light((-3,-3,3),(0,0,1),300,1.2,(1,.82,.6));light((3,-2,2),(0,0,1),60,2,(.7,.8,1));light((1,3,3),(0,0,1),200,1,(1,.9,.8))
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(mat_plain('g',(.35,.33,.30),.8))
c=Crab('dad');d=Crab('d2',suit=(.5,.45,.38),shell=(.5,.2,.1),stache=.3);t0=time.time()
c.pose(-.15,0,yaw=8,s=1.4,mouth=.3,t=.5);d.pose(2.4,.3,yaw=-35,s=1.4,mouth=1,dist=.9,lid=.1,brow=-.8,r=dict(q=(-.5,-.75,.9),d=(0,-.5,.8),open=1),t=1);print('pose',time.time()-t0)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam
r=sc.render;r.engine='CYCLES';r.resolution_x=1280;r.resolution_y=720;sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;r.image_settings.file_format='JPEG'
for n,p,t,l in(('a',(.7,-5.2,1.5),(1.05,0,.85),38),('b',(-.6,-2.6,1.35),(-.15,0,1.0),45)):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;r.filepath=f'~/w/t/look_{n}.jpg';t0=time.time();bpy.ops.render.render(write_still=True);print(n,time.time()-t0)
