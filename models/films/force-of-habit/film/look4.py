import sys;from people import *
import time

cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(cam);SC.camera=cam
r=SC.render;r.engine='CYCLES';r.resolution_x=1280;r.resolution_y=720;c=SC.cycles;c.samples=8;c.use_denoising=True;SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='JPEG';r.threads_mode='FIXED';r.threads=2
def shot(n,p,t,l):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;r.filepath=f'~/w/t/{n}.jpg';bpy.ops.render.render(write_still=True)
c.max_bounces=3;c.samples=6;r.resolution_x=1024;r.resolution_y=576
for h in(BAK,MAN,MOM,KIN):h.show(False)
lamp((-1,-4,3),(0,0,1.2),120,2,(1,.9,.8))
place('t');q=sys.argv[1]
if q=='1':
    for i,(h,x) in enumerate(((BAK,-1.6),(MAN,-.6),(MOM,.4),(KIN,1.4))):h.show(True);h.put(x+6,0,0);h.sides();h.apply(dict(mouthSmileLeft=.2));ride(h)
    HAT.at(MAN.arm.matrix_world@Matrix.Translation(MAN.pos('head'))@MAN.glob('head').to_4x4()@Matrix.Translation(-MAN.head['head'])@HATM);CRN.at(KIN.arm.matrix_world@CRM_);shot('cast',(5.8,-4.6,1.3),(5.95,0,.95),42)
if q=='2':
    c.samples=8;r.resolution_x=900;baby((6,0,1.3),rot('z',20));CRAD.at(MM((6.75,.1,.62)));shot('baby',(5.9,-1.5,1.6),(6.0,0,1.42),60);baby((6,0,1.3),rot('z',-15),mouth=.9,smile=1,lid=.35,look=(10,-8));shot('baby2',(5.9,-1.5,1.6),(6.1,0,1.42),60)
