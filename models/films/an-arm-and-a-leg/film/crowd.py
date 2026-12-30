"""The other four: Dot behind the counter, Nelson and his whites, Kaylee, and the granny with the rye bread."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as PE, folk as FO, oldcast as K, character as C
from people import cloth, fabric, mat, link, prim, skull
from folk import Folk, fem, grey_hair, EXPR
V=Vector
EX={**{k:v for k,v in EXPR.items() if k not in('strain','tired')},'gape':{'mouth-open':1.0},'wince':{'eye-left-closure':.85,'eye-right-closure':.85,'eyebrows-left-down':1.,'eyebrows-right-down':1.,'mouth-compression':.8,'mouth-retraction':.5,'nose-compression':.8},
 'disgust':{'eyebrows-left-down':.8,'eyebrows-right-down':.5,'eye-left-slit':.5,'eye-right-slit':.4,'mouth-upward-retraction':.6,'mouth-depression':.8,'nose-compression':.7},'chew':{'mouth-compression':.5,'mouth-open':.12}}
base=dict(expressions=EX,eyes='eyes_high-poly',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01')
def finish(h):
    import cast; cast.eyes(h)
    h.sk=skull(h); P=C.to_blender(h.P); d=np.linalg.norm(C.read_target(f'{h.mp}/targets/expression/units/caucasian/mouth-corner-puller.target.gz',h.n)[:13380],axis=1); mc=P[int(np.argmax(np.where(P[:13380,0]>.01,d,0)))]; q=P[:13380]; k=(np.abs(q[:,0])<.008)&(np.abs(q[:,2]-mc[2])<.012); h.sk_mouth=V((0,float(q[k,1].min())+.008,float(mc[2]))); h.mc=V(mc)
    ey=np.empty(len(h.parts['eyes'].data.vertices)*3); h.parts['eyes'].data.vertices.foreach_get('co',ey); ey=ey.reshape(-1,3); e=ey[ey[:,0]>0]; h.eye=V(((e.max(0)+e.min(0))/2).tolist()); h.eyef=float(e[:,1].min()); return h
def specs(h,m,r=.021,w=.0016,sq=1.):
    from setpieces import curves
    c,y,sk=h.eye,h.eyef-.013,h.sk; P=[]
    for sx in(-1,1):
        P.append(([(sx*c.x+(r+.003)*math.copysign(abs(math.cos(6.2832*k/36))**sq,math.cos(6.2832*k/36)),y,c.z-.005+r*math.copysign(abs(math.sin(6.2832*k/36))**sq,math.sin(6.2832*k/36))) for k in range(36)],True)); P.append(([(sx*(c.x+r+.003),y,c.z),(sx*(sk['w']+.004),y+.03,c.z+.004),(sx*(sk['w']+.004),c.y+.085,c.z+.002)],False))
    P.append(([(-c.x+r+.003,y,c.z),(0,y-.004,c.z+.005),(c.x-r-.003,y,c.z)],False)); h.weld('specs',curves(P,w,m,'specs',3),'Head')
def tint(h,col,part='body'):
    t=h.parts[part].data.materials[0].node_tree; p=t.nodes['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*col,1); t.links.new(s,x.inputs[6]); t.links.new(x.outputs[2],p.inputs['Base Color'])
def dot():
    h=Folk(dict(base,shape={**fem('caucasian',.55),'head/head-round':.3,'nose/nose-scale-depth-incr':.3,'mouth/mouth-scale-horiz-incr':.3,'macrodetails/universal-female-old-averagemuscle-maxweight':.35},skin='skin_middleage_caucasian_female.jpg',eye_colour='eyes_green.png',eyebrows='eyebrows_eyebrow002',hair='hair_toigo_curled_under_bob_with_bangs',base={'mouth-corner-puller':.15},dress=[('outfit_female_casualsuit02',cloth((.78,.20,.26)),None),('shoes_shoes04',None,None)])); finish(h)
    grey_hair(h,(.16,.035,.010),(.62,.20,.06),.75); b=[prim('box',V((.085,h.sk['f']-.0,h.rig.data.bones['Spine2'].head_local.z+.02)),(.07,.004,.024),mat('Badge',(.88,.86,.78),.4),bevel=.002)] if 0 else []; return h
def nelson():
    h=Folk(dict(base,shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-minmuscle-averageweight':.6,'macrodetails/universal-male-young-minmuscle-minweight':.4,'head/head-oval':.7,'neck/neck-scale-vert-incr':.5,'nose/nose-scale-vert-incr':.4,'ears/l-ear-wing-incr':.8,'ears/r-ear-wing-incr':.8,'chin/chin-prominent-decr':.6},skin='skin_young_caucasian_male2.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow001',hair='hair_short01',base={'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4},dress=[('outfit_male_casualsuit03',cloth((.62,.60,.30),normal=1.2),None),('shoes_shoes05',None,None)])); finish(h); specs(h,mat('SpecK',(.012,.010,.010),.25),.0215,.0021,.75); return h
def kaylee():
    h=Folk(dict(base,shape={**fem('african',0.),'head/head-oval':.3},expression_set='african',skin='skin_young_african_female.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow004',hair='hair_ponytail01',dress=[('outfit_female_sportsuit01' if 0 else 'outfit_female_casualsuit01',None,None),('shoes_shoes02',None,None)])); return finish(h)
def granny(): 
    FO.EXPR=EX; h=FO.granny(); return finish(h)
MAKE=dict(d=dot,n=nelson,k=kaylee,g=granny)
