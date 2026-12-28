import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from sets import light,track_new
from crew import *
import lip,time
ptex();s_=bpy.context.scene;w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;WB=w.node_tree.nodes['Background'];WB.inputs[0].default_value=(.30,.36,.45,1);WB.inputs[1].default_value=.16;s_.view_settings.view_transform='AgX'
G=Set();G.steel=mat('steel',color=(.45,.45,.46),rough=.35,metal=1);G.dark=mat('dark',color=(.03,.03,.033),rough=.45)
FN=Fin();exec(open('~/w/burn.py').read())
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
exec(open('~/w/render.py').read())
def edit(SHOTS,base):
    global ED,TOTAL
    ED=[];f0=base
    for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
    TOTAL=f0-base;print('TOTAL',TOTAL,TOTAL/FPS)
    old=json.load(open('~/w/edit.json')) if os.path.exists('~/w/edit.json') else []
    nm={n for n,*_ in ED};json.dump([e for e in old if e[0] not in nm]+[(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
def main():
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED' and m.name not in KEEPSSS:n.inputs['Subsurface Weight'].default_value=0
    if len(sys.argv)>1 and sys.argv[1]=='test':
        w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1 if len(sys.argv[4].split(','))<9 else 4)
        for q in sys.argv[4].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
KEEPSSS=set()
