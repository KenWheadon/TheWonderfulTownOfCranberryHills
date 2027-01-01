"""Gummy bears and gummy boogers. Standalone: needs only bpy and numpy.
  from gummy import Gummies
  g=Gummies()                       # builds the meshes and materials once
  o=g.bear('red', size=.022)        # new linked object, height=size metres, stands on z=0, faces -Y; colours: red orange yellow green clear
  o=g.booger(i, size=.022)          # i picks one of 3 shapes: a bear that has sagged into snot
  g.pile(list_of_(x,y,z), size, booger=False, seed=0)   # many instances
"""
import bpy,math,random,numpy as np
from mathutils import Vector,Matrix
COL=dict(red=(.80,.02,.015),orange=(.90,.20,.01),yellow=(.90,.55,.02),green=(.10,.50,.03),clear=(.80,.70,.48))
def _mat(n,c,trans=.35,rough=.16,speck=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=rough;I['IOR'].default_value=1.38;I['Transmission Weight'].default_value=trans;I['Subsurface Weight'].default_value=.55;I['Subsurface Radius'].default_value=(1,.8,.5);I['Subsurface Scale'].default_value=.006;I['Coat Weight'].default_value=.6;I['Coat Roughness'].default_value=.08
    I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=.10      # stands in for light glowing through
    if speck:
        t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=3;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],t.inputs[0]);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[1].position=.68;e[0].color=(.20,.27,.03,1);e[1].color=(.66,.62,.13,1);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],I['Base Color'])
    return m
def _mesh(name,balls,vox=.035,smooth=6,fn=None):
    """balls (x,y,z,rx,ry,rz) in units of the bear's height; voxel-fused into one skin"""
    vs=[];fs=[]
    for x,y,z,a,b,c in balls:
        k=len(vs);n,m=18,10
        for j in range(m+1):
            t=math.pi*j/m
            for i in range(n):p=2*math.pi*i/n;vs.append((x+a*math.sin(t)*math.cos(p),y+b*math.sin(t)*math.sin(p),z+c*math.cos(t)))
        for j in range(m):
            for i in range(n):q=(i+1)%n;fs.append((k+j*n+i,k+(j+1)*n+i,k+(j+1)*n+q,k+j*n+q))
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;s=o.modifiers.new('s','SMOOTH');s.iterations=smooth;s.factor=.5
    dg=bpy.context.evaluated_depsgraph_get();out=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);out.name=name
    if fn:
        c=np.empty(len(out.vertices)*3,np.float32);out.vertices.foreach_get('co',c);c=fn(c.reshape(-1,3));out.vertices.foreach_set('co',c.astype(np.float32).ravel());out.update()
    out.shade_smooth();return out
BEAR=[(0,.02,.34,.225,.17,.27),(0,-.03,.40,.17,.17,.18),(0,-.02,.745,.195,.165,.185),(0,-.165,.70,.095,.085,.075),(0,-.245,.725,.032,.028,.026)]
for g in(1,-1):BEAR+=[(.150*g,0,.915,.075,.055,.078),(.175*g,-.145,.47,.062,.115,.066),(.145*g,-.215,.475,.055,.06,.06),(.150*g,-.125,.105,.092,.17,.100),(.150*g,-.255,.115,.082,.06,.098),(.072*g,-.172,.795,.021,.02,.021)]
def _sag(seed):
    r=random.Random(seed);ph=[r.uniform(0,6.3) for _ in range(9)];lx,ly=r.uniform(-.16,.16),r.uniform(-.1,.1)
    def f(c):
        c=c.copy();z=c[:,2].copy();x,y=c[:,0].copy(),c[:,1].copy()
        w=.045*(np.sin(9*x+ph[0])*np.sin(8*z+ph[1])+np.sin(13*y+ph[2]+5*z)*.7+.6*np.sin(17*z+ph[3]+9*x))
        n=np.stack([x,y,(z-.4)*.6],1);n/=np.linalg.norm(n,axis=1)[:,None]+1e-6;c+=n*w[:,None]
        c[:,0]+=lx*z*z;c[:,1]+=ly*z*z;k=1+.55*np.clip(.45-z,0,1)**1.2;c[:,0]*=k;c[:,1]*=k;c[:,2]=z*(.80-.06*np.sin(3*x+ph[4]))+.02*np.sin(7*x+ph[5]);c[:,2]=np.maximum(c[:,2],0);return c
    return f
class Gummies:
    def __init__(s,vox=.032):
        s.me={'bear':_mesh('gbear',BEAR,vox)};s.mats={k:_mat('gum_'+k,c) for k,c in COL.items()};s.bm=_mat('gum_booger',(.42,.48,.06),.18,.09,True)
        for i in range(3):
            r=random.Random(i+5);ex=[(r.uniform(-.2,.2),r.uniform(-.2,.1),r.uniform(.03,.7),q,q*.8,q) for q in(.13,.10,.08,.06)]+[(r.uniform(-.38,.38),r.uniform(-.38,.3),.03,.13,.11,.05) for _ in range(3)]
            s.me['bg%d'%i]=_mesh('gbooger%d'%i,BEAR[:4]+BEAR[5:]+ex,vox,9,_sag(i+1))
            s.me['bg%d'%i].materials.append(s.bm)
        s.me['bear'].materials.append(s.mats['red'])
    def _o(s,k,size):o=bpy.data.objects.new('gum',s.me[k]);bpy.context.scene.collection.objects.link(o);o.scale=(size,)*3;return o
    def bear(s,col='red',size=.022):o=s._o('bear',size);o.material_slots[0].link='OBJECT';o.material_slots[0].material=s.mats[col];return o
    def booger(s,i=0,size=.022):return s._o('bg%d'%(i%3),size)
    def pile(s,pts,size=.022,booger=False,seed=0):
        r=random.Random(seed);out=[]
        for p in pts:
            o=s.booger(r.randrange(3),size*r.uniform(.85,1.15)) if booger else s.bear(r.choice(list(COL)),size);o.location=p;o.rotation_euler=(r.uniform(-1.6,1.6),r.uniform(-1.6,1.6),r.uniform(0,6.3));out.append(o)
        return out
