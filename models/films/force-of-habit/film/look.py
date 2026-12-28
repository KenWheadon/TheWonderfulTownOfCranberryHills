from jester import *
import time
w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.65,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
lamp((-3,-3,3.5),(0,0,1.),260,1.0,(1,.82,.60));lamp((3,-3,2.4),(0,0,1.),70,2,(.8,.88,1));lamp((1,3,3.5),(0,0,1.2),220,1,(1,.9,.8))
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(P('g',(.35,.32,.28),rough=.7))
t0=time.time();J=Jester();print('build',time.time()-t0)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(cam);SC.camera=cam
r=SC.render;r.engine='CYCLES';r.resolution_x=800;r.resolution_y=800;c=SC.cycles;c.samples=10;c.use_denoising=True;SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';SC.view_settings.exposure=.35;r.image_settings.file_format='JPEG'
V={'a':((-1.9,-3.0,1.35),(0,-.05,.92),50,{}),'b':((-3.4,.4,1.2),(0,.2,.9),45,dict(dist=.25,lean=4)),'c':((-.5,-1.75,1.5),(0,-.1,1.33),50,dict(lid=.0,brow=-1,mouth=1,tongue=.8,ear=1,tailup=1)),'d':((.6,-1.75,1.4),(0,-.1,1.33),50,dict(lid=.5,mouth=.4,look=(.6,-2,1.5)))}
for n in sys.argv[1]:
    p,t,l,k=V[n];t0=time.time();J.pose(**k);t1=time.time();cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;r.filepath=f'~/w/t/look_{n}.jpg';bpy.ops.render.render(write_still=True);print(n,'pose',round(t1-t0,2),'r',round(time.time()-t1,1))
