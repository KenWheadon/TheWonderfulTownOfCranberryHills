from lip import *
import random,glob
from PIL import ImageDraw,ImageFont
R=random.Random(4);F='/usr/share/fonts/truetype/'
def font(sz,bold=True):
    c=[f for f in glob.glob(F+'**/*.ttf',recursive=True) if ('Bold' in f)==bold and 'Italic' not in f and 'Oblique' not in f and('DejaVuSans' in f or 'Liberation' in f)]
    return ImageFont.truetype(sorted(c)[0],sz) if c else ImageFont.load_default(sz)
def new(name,vs,fs,m,smooth=False,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in vs],[],[tuple(int(i) for i in f) for f in fs])
    if smooth:me.shade_smooth()
    if uv is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    if m:me.materials.append(m)
    o=bpy.data.objects.new(name,me);sc().objects.link(o);return o
def box(name,x0,x1,y0,y1,z0,z1,m,bev=0):
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    f=[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]
    o=new(name,v,f,m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def quad(name,p,m):
    return new(name,p,[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
def noise_mat(name,c1,c2,scale,rough,bump=.4,lo=.4,hi=.62,coat=0,sss=0):
    m=mat(name,color=c1,rough=rough,bump=bump,bumpscale=scale*1.6,coat=coat,sss=sss);nt=m.node_tree
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=lo;e[1].position=hi;e[0].color=(*c1,1);e[1].color=(*c2,1)
    nt.links.new(n.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);return m
