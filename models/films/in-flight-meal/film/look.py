"""quick look at one thing: look.py THING OUT.png"""
import bpy,sys,math,os,addon_utils; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector as V, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
import air as A, birds as B, people as Q
w,out=sys.argv[1:3]; res=(640,360); I=Matrix.Identity(4); lens=40
A.sky()
def qq(at,look): return (V(look)-V(at)).to_track_quat('-Z','Y')
def cam(at,look,l=40):
    c=bpy.data.cameras.new('c'); c.lens=l; c.clip_end=20000; o=Q.link(bpy.data.objects.new('c',c)); o.location=at; o.rotation_euler=(V(look)-V(at)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
if w=='town': A.town(0); cam((-330,-480,260),(140,0,20),26); A.clouds([((300,900,420),520,0),((-250,1100,460),600,1),((900,1300,400),700,2)],qq((-330,-480,260),(140,0,20)))
if w=='down': A.town(0); cam((60,-60,900),(120,40,0),24); A.clouds([((-150,150,420),260,3),((330,-90,380),240,4)],qq((60,-60,900),(120,40,0)))
if w=='plane': A.airliner(); cam((-15,-17,1.5),(0,9,.2),30)
if w=='nose': A.airliner(); cam((.6,-7,1.2),(0,2,.3),35)
if w=='birds':
    for c,x,s in((B.Hen,-1.,1.7),(B.Penguin,0,1.15),(B.Ostrich,1.25,1.)): b=c(s); b.pose(1,Matrix.Translation((x,0,0))@Matrix.Rotation(.45,4,'Z'),lid=.1,jaw=(12,0,0))
    cam((.3,-6,1.4),(.2,0,.95),45)
if w=='whale': b=B.Whale(); b.pose(1,Matrix.Rotation(.9,4,'Z'),lid=.05,jaw=(-14,0,0),finL=(0,15,0),finR=(0,-15,0)); b.swim(1,.3); cam((-2,-27,1.5),(1.5,0,0),32)
if w=='whale2': b=B.Whale(); b.pose(1,Matrix.Rotation(-.7,4,'Z'),lid=.05,jaw=(0,0,0),finL=(0,15,0),finR=(0,-15,0)); b.swim(1,-.3); cam((3,-24,9),(-1,0,0),30)
if w.startswith('smw'): b=B.Whale(who='sushi'); b.pose(1,Matrix.Rotation({'smw1':.9,'smw2':-.5,'smw3':.35}[w],4,'Z'),lid=.25,jaw=(4,0,0),finL=(0,15,0),finR=(0,-15,0)); b.swim(1,.3); cam({'smw1':(-2,-27,1.5),'smw2':(3,-25,8),'smw3':(-1.,-25,2.5)}[w],{'smw1':(1.5,0,0),'smw2':(0,-2,0),'smw3':(3,-8,0)}[w],{'smw1':32,'smw2':32,'smw3':60}[w])
sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.use_denoising=True; r.resolution_x,r.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.3; r.filepath=out; r.threads_mode='FIXED'; r.threads=2; bpy.ops.render.render(write_still=True)
