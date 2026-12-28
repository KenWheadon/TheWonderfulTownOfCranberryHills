import os,sys
sys.path[:0]=['~/w','~/w/g6']
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from sets import *;import json,time
import cast2 as c2,bureau as BU
from bureau import *
from cast import *
NAME=os.environ['SCENE'];OUT=f'~/w/g6/{NAME}/'
for d in('t','ex','fr','cl'):os.makedirs(OUT+d,exist_ok=True)
s_=bpy.context.scene;s_.view_settings.view_transform='AgX'
w_=bpy.data.worlds.new('w');s_.world=w_;w_.use_nodes=True
NEED=set(os.environ.get('NEED','fin').split(','))
FN=Fin();exec(open('~/w/burn.py').read())
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM;CAMX=[]
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,off='steps'):
    O=OFF[off];loc=Vector(loc)+O;tgt=Vector(tgt)+O;fo=(Vector(focus)+O) if focus is not None else tgt
    loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(fo-loc).length;d.dof.aperture_fstop=fs
def finmarks():
    for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
finmarks()
exec(open('~/w/render.py').read())
EX0=-.45 if NAME=='s10' else .24
def finish(SHOTS):
    global ED,TOTAL
    ED=[];f0=0
    for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
    TOTAL=f0;json.dump([(n,a,k) for n,a,k,_ in ED],open(OUT+'edit.json','w'));print('TOTAL',TOTAL,TOTAL/FPS,flush=True);A_=sys.argv
    if A_[1]=='test':
        w=int(A_[2]);setup(w,w*9//16,3,1)
        for q in A_[3].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),OUT+f't/{n}_{u or "0.5"}.exr')
    elif A_[1]=='run':batch(A_[2],float(A_[3]))
def exof(n,t):e=getattr(sys.modules['__main__'],'EXPO',{}).get(n,EX0);return e(t) if callable(e) else e
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FXL.clear();fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');J_=json.load(open(out[:-4]+'.json'));J_['ex']=exof(n,(f-a)/FPS);json.dump(J_,open(out[:-4]+'.json','w'));s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
def isfull(n,i):   # FULL=shot,shot:from_frame : the shots (or their ends) where every frame is rendered
    for q in os.environ.get('FULL','').split(','):
        m,_,b=q.partition(':')
        if m==n and i>=int(b or 0):return True
    return False
def batch(W,lim):
    T0=time.time();setup(1280,720,int(os.environ.get('SPP',3)),int(os.environ.get('THR',1)));last=20
    for n in os.environ['SH'].split(','):
        a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
        for c in range(a,a+k,8):
            todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(OUT+f'ex/{f:05d}.exr')]
            if not todo:continue
            try:os.mkdir(OUT+f'cl/{c}')
            except FileExistsError:continue
            for f in todo:
                if time.time()-T0+last*1.4>lim:os._exit(0)
                if not isfull(n,f-a) and (f-a)%2 and f!=a+k-1:
                    q=OUT+f'ex/{f:05d}.json'
                    if not os.path.exists(q):
                        FXL.clear();[fn for m,_,_,fn in ED if m==n][0]((f-a)/FPS);anchors(q);J_=json.load(open(q));J_['ex']=exof(n,(f-a)/FPS);json.dump(J_,open(q,'w'))
                    continue
                t=time.time();o=OUT+f'st{W}.exr';draw(f,o);os.replace(o[:-4]+'.json',OUT+f'ex/{f:05d}.json');os.replace(o,OUT+f'ex/{f:05d}.exr');last=time.time()-t
