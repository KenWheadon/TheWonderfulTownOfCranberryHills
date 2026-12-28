"""group 5 base: Finley, Eel, camera, helpers. Kit pieces are used when they exist, stand-ins otherwise."""
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from props import *;from sets import light,track_new;from eel import Eel,RED
import lip
ptex();s_=bpy.context.scene;w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.36,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.16;s_.view_settings.view_transform='AgX'
FN=Fin();EE=Eel()
exec(open('~/w/burn.py').read())
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);s_.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
_f=open('~/w/film.py').read()
exec(_f[_f.index('# ---- crispy batter'):_f.index('# ---- mop bucket')])      # BAT, FRIED, fried()
SMOK=[o for c in CG for o in c.ob]
def lerp(a,b,k):return Vector(a)*(1-k)+Vector(b)*k
def show(L,on):
    for o in L:o.hide_render=not on
def finley(t,x,y,yaw,look=(0,0),say=None,off=0,cig=True,arms=True,lean=2,pre=None,g=1,z=0,legs=None,**k):
    FN.show(True);FN.put(x,y,yaw,z=-FN.floor+z,look=(look[0]+1.2*math.sin(t*.9),look[1]+1.0*math.sin(t*1.3)),lean=lean,legs=legs)
    if arms:FN.sides()
    if pre:pre()
    FN.done(t,say,off,**k);burning(t,1,.8*g)
    if cig:mcig(0,L=.075,ash=.6,off=(.012,0),sp=.25)
def eel(t,x,y,yaw,z=0,arms='sides',hy=0,lean=2,legs=None,crust=True,**k):
    EE.show(True);EE.put(x,y,yaw,z=-EE.floor+z,lean=lean,legs=legs)
    if arms=='sides':EE.sides()
    elif arms:arms()
    EE.done(t,yaw=hy,**k);EE.fh.fl.hide_render=True
def walk(A,k0,t,a,b,p0,p1,yaw,hz=1.65,amp=17):
    """straight walk from p0 to p1 between times a and b: returns x,y,legs,bob"""
    u=max(0,min(1,(t-a)/(b-a)));e=u if 0 else u-(math.sin(2*math.pi*u)/(2*math.pi))*.35;p=lerp((*p0,0),(*p1,0),e);m=ss(0,.12,u)*(1-ss(.88,1,u));s=math.sin((t-a)*hz*math.pi*1.15);return p.x,p.y,(amp*s*m,8*m),abs(s)*.012*m,s*m
def stride(A,s,amp=17):A.rot('thigh_r',x=-amp*s);A.rot('calf_r',x=10*max(0,s));A.rot('calf_l',x=10*max(0,-s))
SHOTS=[]
def shot(name,sec):
    def d(f):SHOTS.append((name,sec,f));return f
    return d
def finish():
    """edit list, renderer and command line, same as film.py"""
    global ED,TOTAL,draw
    ED=[];f0=0
    for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
    TOTAL=f0;import time
    def draw(f,out):
        for n,a,k,fn in ED:
            if a<=f<a+k:break
        t0=time.time();FXL.clear();[o.__setattr__('hide_render',True) for o in SMOK+[FL_[3]]];fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
    json.dump([(n,a,k) for n,a,k,_ in ED],open(f'~/w/{SCN}/edit.json','w'))
    if len(sys.argv)>1 and sys.argv[1]=='test':
        w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),int(os.environ.get('TH','1')))
        for q in sys.argv[4].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
    print('TOTAL',TOTAL,TOTAL/FPS)
exec(open('~/w/render.py').read())
