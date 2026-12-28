"""Dylan (17, checked out) and Brenda (manager, 23 years of this), and customers' legs."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import folk as FO, crowd as CR, cust as C, uniform as U, people as Q, nana as NA
from people import cloth, mat, prim, link, fabric
from setpieces import text
V=Vector; pi=math.pi; CS3='outfit_male_casualsuit03'; TEAL=(.022,.135,.20)
EX=dict(CR.EX); EX['bored']={'eye-left-slit':.75,'eye-right-slit':.75,'eye-left-closure':.18,'eye-right-closure':.18,'mouth-depression':.3}; EX['fierce']={'eyebrows-left-down':1.1,'eyebrows-right-down':1.1,'eye-left-slit':.3,'eye-right-slit':.3,'nose-compression':.5,'mouth-retraction':.35}; EX['puzzled']={'eyebrows-left-up':.9,'eyebrows-right-inner-up':.7,'mouth-part-later':.25}
def tag(h,name,sub=None):
    s2=h.rig.data.bones['Spine2'].head_local; G=h.garments[CS3][0]; z=s2.z+.085; q=G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-.085)<.03)]; y=float(q[:,1].min())-.010; w=mat('Tag',(.92,.92,.90),.35); k=mat('TagInk',(.02,.02,.03),.5); r=mat('TagY',(.90,.50,.02),.4); hh=.036 if not sub else .046
    L=[prim('box',V((.085,y,z)),(.086,.005,hh),w,(0,0,.22),.002),prim('box',V((.085,y-.0004,z+hh/2-.005)),(.086,.0055,.010),r,(0,0,.22),.001)]
    for s,sz,dz in([(name,.020,-.009)] if not sub else [(name,.018,-.004),(sub,.0095,-.017)]): t=text(s,(0,0,0),sz,k,(90,0,0),.0004); t.matrix_world=Matrix.Translation((.085,y-.0036,z+dz))@Matrix.Rotation(.22,4,'Z')@Matrix.Rotation(pi/2,4,'X'); bpy.context.view_layer.update(); L.append(t)
    h.rigid('Spine2',L,'tag')
def dylan():
    h=FO.Folk(dict(CR.base,expressions=EX,shape={'macrodetails/caucasian-male-young':1.,'macrodetails/universal-male-young-minmuscle-averageweight':.7,'macrodetails/universal-male-young-minmuscle-minweight':.3,'head/head-oval':.6,'nose/nose-scale-vert-incr':.4,'neck/neck-scale-vert-incr':.5,'ears/l-ear-wing-incr':.7,'ears/r-ear-wing-incr':.7,'chin/chin-prominent-decr':.4},skin='skin_young_caucasian_male2.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow001',hair='hair_short02',base={'eye-left-slit':.3,'eye-right-slit':.3,'mouth-depression':.2},dress=[(CS3,cloth(TEAL,normal=1.2),None),('shoes_shoes05',None,None)])); CR.finish(h); C.trucker_cap(h,(.80,.42,.015),(.88,.50,.03)); tag(h,'DYLAN'); h.TALL=1.; return h
def brenda():
    f=FO.fem('caucasian',.6,'maxweight'); h=FO.Folk(dict(CR.base,expressions=EX,shape={**f,'head/head-square':.4,'cheek/l-cheek-volume-incr':.4,'cheek/r-cheek-volume-incr':.4,'chin/chin-prominent-incr':.3},skin='skin_middleage_caucasian_female.jpg',eye_colour='eyes_grey.png',eyebrows='eyebrows_eyebrow002',hair='hair_toigo_curled_under_bob_with_bangs',base={'eye-left-slit':.35,'eye-right-slit':.35,'mouth-depression':.35,'eyebrows-left-down':.15,'eyebrows-right-down':.15},dress=[(CS3,cloth(TEAL,normal=1.2),None),('shoes_shoes01',cloth((.02,.02,.022),rough=.4),None)])); CR.finish(h); FO.grey_hair(h,(.10,.030,.012),(.50,.20,.075),.7); tag(h,'BRENDA','MANAGER'); h.TALL=1.; return h
def customer(): return U.office()
MAKE=dict(d=dylan,b=brenda,c=customer,s=U.shopper)
