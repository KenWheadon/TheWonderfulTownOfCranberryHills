from llama import *
import sys,time
w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.55,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
lamp((-3,-3,3.5),(0,0,1.3),260,1.0,(1,.80,.58));lamp((3,-3,2.4),(0,0,1.3),70,2,(.8,.88,1));lamp((1,3,3.5),(0,0,1.4),220,1,(1,.9,.8))
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(P('g',(.35,.32,.28),rough=.7))
t0=time.time()
T_=Llama('top',wool=(.80,.74,.64),suit=(.80,.02,.22),seed=1,chain=True,band=(.75,.02,.2));M_=Llama('mid',wool=(.50,.27,.12),suit=(.85,.48,.06),seed=2);B_=Llama('bot',wool=(.16,.10,.07),suit=(.02,.42,.46),seed=3)
G_=Llama('gir',giraffe=True,necks=2.0,legs=1.5,seed=4);print('build',time.time()-t0)
def stackpose(L,z,i,**k):
    f=[(0,.02,float(backz(.115,-.34+.02+.06))-1.095+.0) if i else (0,0,0) for _ in range(4)]
    L.pose(0,.06*i,z,yaw=0,s_=.85,feet=f,**k)
S=.85
for i,(L,k) in enumerate(((B_,dict(neck=.45,lid=.55,brow=-.4,sag=.03)),(M_,dict(neck=.3,mouth=.5,lid=.2)),(T_,dict(lid=.42,mouth=.0,brow=.2)))):stackpose(L,i*(1.095)*S-.02*i,i,**k)
G_.pose(1.9,.4,yaw=-25,s_=1.0)
gl=Glints();cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(cam);SC.camera=cam
r=SC.render;r.engine='CYCLES';r.resolution_x=1280;r.resolution_y=720;c=SC.cycles;c.samples=12;c.use_denoising=True;SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';SC.view_settings.exposure=.35;r.image_settings.file_format='JPEG'
V={'a':((-3.6,-4.4,2.1),(.3,-.2,1.65),32),'b':((-.75,-2.0,3.25),(0,-.5,3.05),42),'c':((-1.7,-1.6,1.5),(0,-.45,1.5),32),'d':((-2.2,-3,1.2),(0,0,1.0),40)}
for n in sys.argv[1]:
    p,t,l=V[n];cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;gl.go([T_,M_,B_],cam,0,[(-3,-3,3.5),(3,-3,2.4)]);r.filepath=f'~/w/t/look_{n}.jpg';t0=time.time();bpy.ops.render.render(write_still=True);print(n,time.time()-t0)
