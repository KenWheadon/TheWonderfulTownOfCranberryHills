"""The regular guy. He lives in the sewer and he eats pickles. He has no name and there is nothing unusual about him."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, crowd as CR, base as B
from people import cloth, mat
from folk import Folk
V=Vector
SHIRT=(.30,.50,.78); TROU=(.56,.43,.26); BELT=(.10,.045,.02)
def split(h,part,zb):
    """one outfit, three colours: shirt above the belt, trousers below it"""
    t=h.parts[part].data.materials[0].node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; a=PE.attr(t); x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=zb-.1; mr.inputs[2].default_value=zb+.1; L.new(x.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(*TROU,1); e[1].position=.42; e[1].color=(*BELT,1); q=e.new(.60); q.color=(*SHIRT,1)
    m=N.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; L.new(s,m.inputs[6]); L.new(r.outputs[0],m.inputs[7]); L.new(m.outputs[2],p.inputs['Base Color'])
def man():
    sh={**PE.shape('caucasian',.55,'average','average',.0),'macrodetails/universal-male-old-averagemuscle-maxweight':.35,'stomach/stomach-pregnant-incr':.55,'head/head-round':.6,'head/head-fat-incr':.45,'nose/nose-scale-depth-incr':.45,'nose/nose-scale-horiz-incr':.8,'nose/nose-scale-vert-incr':.3,'neck/neck-scale-vert-decr':.35,'ears/l-ear-wing-incr':.7,'ears/r-ear-wing-incr':.7,'mouth/mouth-scale-horiz-incr':.5}
    h=Folk(dict({**CR.base,'expressions':{**CR.EX,'sniff':{'nose-left-dilatation':1.3,'nose-right-dilatation':1.3,'mouth-compression':.3}}},shape=sh,skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_blue.png',eyebrows='eyebrows_eyebrow008',base={'mouth-corner-puller':.40,'eyebrows-left-inner-up':.45,'eyebrows-right-inner-up':.45},dress=[('outfit_male_casualsuit01',cloth((.92,.92,.92)),None),('shoes_shoes05',None,None)]))
    CR.finish(h); split(h,'outfit_male_casualsuit01',h.at('Hips').z+.045); combover(h); return h
def combover(h):
    """what hair there is, arranged. Plus the ring round the back."""
    m=mat('Strand',(.085,.055,.035),.35,Coat_Weight=.4); sk=h.sk; src=np.array([tuple(v.co) for v in h.parts['body'].data.vertices]); top=sk['top']; hd=src[src[:,2]>h.eye.z-.06]; L=[]
    from mathutils.bvhtree import BVHTree
    me=h.parts['body'].data; bv=BVHTree.FromPolygons([v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); c=V((0,sk['y'] if 'y' in sk else .0,h.eye.z+.02))
    def on(az,el,off=.0025):
        d=V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); q=bv.ray_cast(c+d*.4,-d); return (q[0]+d*off) if q[0] else c+d*.1
    for i in range(12):       # strands from one ear over the top to the other
        y0=-1.02+.135*i; P=[]
        for k in range(21):
            u=k/20; a=math.radians(36+108*u); d=V((math.cos(a),y0*(.55+.45*math.sin(a))+.035*math.sin(u*7+i*1.9),math.sin(a))).normalized(); q=bv.ray_cast(c+d*.4,-d)
            if q[0]: P.append(tuple(q[0]+d*(.0012+.0010*math.sin(i*2.1))))
        if len(P)>4: L.append(B.tube(P,[.0008]+[.0019]*(len(P)-2)+[.0006],m,5))
    for s in(-1,1):          # the sides and the back, short
        for i in range(90):
            j=i%3; az=s*math.radians(84+96*(i//3)/29); el=math.radians(8-7*j+2*math.sin(i*2.7)); P=[tuple(on(az+.03*s*k,el+.05*(4-k),.0005+.0006*(j))) for k in range(7)]; L.append(B.tube(P,[.0010]+[.0042]*5+[.0010],m,5))
    h.rigid('Head',L,'hair2')
MAKE=man
