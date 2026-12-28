import sys;sys.path.insert(0,'~/w/s')
import sys
import bpy,random;bpy.ops.wm.read_factory_settings(use_empty=True)
from crab import *;from mathutils import Vector,Matrix;from PIL import Image,ImageDraw,ImageFont
SC=bpy.context.scene;R=random.Random(5);link=SC.collection.objects.link
LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def P(n,c,**k):return mat_plain(n,c,**k)
def noisy(n,c1,c2,sc,rough=.7,stretch=(1,1,1),bump=.2):
    m=P(n,c1,rough=rough);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=4;r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.38;e[1].position=.64;e[0].color=(*c1,1);e[1].color=(*c2,1)
    L(t.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],x.inputs[0]);L(x.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    if bump:q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01;L(x.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal'])
    return m
def emis(n,c,e):m=P(n,c);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e;return m
def mesh(n,v,f,m,smooth=False,uv=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f])
    if smooth:me.shade_smooth()
    if uv is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    me.materials.append(m);o=bpy.data.objects.new(n,me);link(o);return o
def box(n,x0,x1,y0,y1,z0,z1,m,bev=.006):
    o=mesh(n,[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def lathe(n,pr,m,at=(0,0,0),k=36):
    v=[(r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),z) for r,z in pr for a in range(k)];o=mesh(n,v,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(pr)-1) for j in range(k)],m,True);o.location=at;return o
def ball(n,m,r=1,at=(0,0,0),k=24):a=np.linspace(-math.pi/2,math.pi/2,k//2+1);return lathe(n,[(r*math.cos(q)+1e-5,r*math.sin(q)) for q in a],m,at,k)
def pic(n,text,w,h,fg,bg,sub=None,size=.5):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);ls=text.split('\n');fs=int(h*size/len(ls));f=ImageFont.truetype(LB,fs)
    while max(d.textlength(l,font=f) for l in ls)>w*.86:fs-=2;f=ImageFont.truetype(LB,fs)
    for i,l in enumerate(ls):d.text((w/2,h/2+(i-(len(ls)-1)/2)*fs*1.18),l,font=f,fill=fg,anchor='mm')
    m=P(n,(1,1,1),rough=.8);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=img_from(n,np.asarray(im)[::-1]/255.);m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def sign(n,m,x,z,w,h,y,fr=None):
    """hangs on a wall facing -Y"""
    o=mesh(n,[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
    if fr:box(n+'f',x-w/2-.03,x+w/2+.03,y+.004,y+.03,z-h/2-.03,z+h/2+.03,fr)
    return o
def lamp(p,t,e,sz,c,typ='AREA'):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l',typ));l.data.energy=e;l.data.color=c;l.location=p
    if typ=='AREA':l.data.size=sz
    elif typ=='POINT':l.data.shadow_soft_size=sz
    l.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();link(l);l.visible_camera=False;return l
