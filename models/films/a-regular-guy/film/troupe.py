"""The skater and the teller (the eel is in eel.py)."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as Q, folk as FO, crowd as CR, food as FD, character as C
from people import cloth, mat
V=Vector
def feet_hide(s):    # the feet are inside the tacos
    B=C.to_blender(s.P)-[0,0,s.ground]; m=B[:,2]<.060; m[13380:]=False; return m
def tint_hair(h,a,b,pos=.5): FO.grey_hair(h,a,b,pos)
def cfg(**k):
    return dict(CR.base,shape={**Q.shape('caucasian',.0,'average','minweight' if 0 else 'average',.5),'head/head-oval':.4,'nose/nose-scale-vert-incr':.3,'mouth/mouth-scale-horiz-incr':.5,'chin/chin-prominent-incr':.2},skin='skin_young_caucasian_male.jpg',eye_colour='eyes_bluegreen.png',eyebrows='eyebrows_eyebrow006',hair='hair_culturalibre_hair_05',base={'mouth-corner-puller':.2,'eye-left-opened-up':.15,'eye-right-opened-up':.15},**k)
def guy(tacos=True,both=False):
    """tacos: he wears them. both: bare feet are there as well, ready for when the tacos are gone"""
    h=FO.Folk(cfg(hide=feet_hide if tacos else None,dress=[('outfit_male_casualsuit05',None,None)]) if tacos else cfg(dress=[('outfit_male_casualsuit05',None,None)])); CR.finish(h)
    FO.grey_hair(h,(.10,.045,.015),(.62,.36,.12),.55)
    slim(h)
    if tacos: FD.wear(h)
    if both:
        k=FO.Folk({**{a:b for a,b in cfg(dress=[]).items() if a not in('eyes','eyelashes','teeth','tongue','hair','eyebrows')},'hide':lambda s:(C.to_blender(s.P)-[0,0,s.ground])[:,2]>.085}); h.feet=k; ob=k.parts['body']; ob.parent=h.rig; ob.modifiers['Rig' if 'Rig' in ob.modifiers else ob.modifiers[0].name].object=h.rig; bpy.data.objects.remove(k.rig); h.parts['feet']=ob
    return h
def slim(h,k=(.84,.90,.86),back=.004):
    """a slightly smaller set of teeth, so the gums stay inside the cheeks when he shouts"""
    o=h.parts['teeth']; me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); B=a.reshape(-1,3); c=(B.min(0)+B.max(0))/2; c[1]=B[:,1].max()
    def fix(src): q=np.empty(n*3,np.float32); src.foreach_get('co',q); q=q.reshape(-1,3); d=(q-B).mean(0); src.foreach_set('co',(((q-c-d)*np.array(k,np.float32)+c+d+[0,back,0]).astype(np.float32)).ravel())
    if me.shape_keys: [fix(b.data) for b in me.shape_keys.key_blocks]
    fix(me.vertices)
def teller():
    h=FO.Folk(dict(CR.base,shape={**FO.fem('caucasian',.62),'head/head-oval':.4,'nose/nose-scale-depth-incr':.5,'mouth/mouth-scale-horiz-decr':.3},skin='skin_middleage_caucasian_female.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow003',hair='hair_toigo_blunt_bob_with_bangs',base={'eye-left-slit':.45,'eye-right-slit':.45,'mouth-corner-puller':-.25},dress=[('outfit_female_elegantsuit01',cloth((.10,.20,.17)),None),('shoes_shoes04',None,None)])); CR.finish(h); FO.grey_hair(h,(.10,.09,.085),(.62,.58,.52),.6); CR.specs(h,mat('SpecRed',(.45,.02,.03),.25),.0215,.0022,.65); return h
