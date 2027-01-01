"""The gamer and the kicker. MakeHuman CC0 data, faces that can talk."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as Q, oldcast as K, lips
from people import Person, prim, mat, shape, cloth, fabric, skull, mouth_point
from motion import curve
EXPR=dict(K.EXPR); EXPR['pain']={'eyebrows-left-inner-up':1.1,'eyebrows-right-inner-up':1.1,'eye-left-slit':.8,'eye-right-slit':.8,'mouth-retraction':.6,'mouth-upward-retraction':.4}
EXPR['gape']={'mouth-open':1.2}
EXPR['manic']={'eyebrows-left-down':1.5,'eyebrows-right-down':1.5,'eyebrows-left-extern-up':1.6,'eyebrows-right-extern-up':1.6,'eye-left-opened-up':1.9,'eye-right-opened-up':1.9,'nose-compression':.5}   # Tony's Pizza: a man shouting about pizza
class Talker(Person):
    chin=K.Actor.chin
    def _proxy(s,kind,name): return K.Actor._proxy(s,kind,name) if kind in('teeth','tongue') else Person._proxy(s,kind,name)
def eyes(h):
    ob=h.parts['eyes']; me=ob.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); ob.shape_key_add(name='Basis')
    for n,(ax,sg) in {'eyes_left':('z',1),'eyes_right':('z',-1),'eyes_down':('x',1),'eyes_up':('x',-1)}.items():
        a=math.radians(24)*sg; c,q=math.cos(a),math.sin(a); R=np.array([[c,-q,0],[q,c,0],[0,0,1]]) if ax=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]); x=v.copy()
        for sd in(v[:,0]>0,v[:,0]<=0): m=(v[sd].max(0)+v[sd].min(0))/2; x[sd]=(v[sd]-m)@R.T+m
        k=ob.shape_key_add(name=n); k.data.foreach_set('co',x.ravel()); k.value=0
def finish(s):
    s._proxy('tongue','tongue_tongue01'); eyes(s); s.sk=skull(s); s.sk_mouth=mouth_point(s); s.mk=K.landmarks(s); return s
def gamer():
    s=Talker(dict(shape={**shape('caucasian',.12,'average','average',.35),'head/head-oval':.4,'nose/nose-scale-depth-incr':.35,'ears/l-ear-wing-incr':.5,'ears/r-ear-wing-incr':.5},expression_set='caucasian',expressions=EXPR,skin='skin_young_caucasian_male.jpg',eye_colour='eyes_green.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow001',base={'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5},eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',hair='hair_short04',hide=under_collar,
      dress=[(OUT[0],OUT[1],None),(__import__('os').environ.get('SH','shoes_shoes05'),None,None)])); return finish(s)
OUT=['outfit_male_casualsuit04',None]
def under_collar(s):   # neck skin well below the collar's edge is never seen, and pokes through the shirt when he looks down
    B=Q.to_blender(s.P)-[0,0,s.ground]; m=(np.abs(B[:,0])<.12)&(B[:,2]>1.3)&(B[:,2]<1.455+(B[:,1]+.082)*.42); m[13380:]=False; return m
def kicker():
    s=Talker(dict(shape={**shape('caucasian',.45,'average','average',.8),'chin/chin-prominent-incr':.5,'head/head-square':.5},expression_set='caucasian',expressions=EXPR,skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_blue.png',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow008',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',hair='hair_short02',
      dress=[('outfit_male_elegantsuit01',None,None),('shoes_shoes06' if 0 else 'shoes_shoes01',cloth((.015,.015,.017),rough=.35),None)])); finish(s)
    e=s.mk['eye']; blk=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); y=s.mk['eye'][1]-.022; L=[prim('box',Vector((sx*e[0]*1.08,y+.004,e[2]-.003)),(.052,.005,.038),blk,(0,0,sx*.22),.0024) for sx in(-1,1)]+[prim('box',Vector((0,y-.004,e[2]+.006)),(.022,.005,.006),blk,bevel=.001)]
    for sx in(-1,1): a=Vector((sx*(e[0]*1.08+.026),y+.008,e[2]+.006)); b=Vector((sx*(s.sk['w']+.004),e[1]+.085,e[2]+.004)); d=b-a; o=prim('box',(a+b)/2,(.004,.007,d.length),blk,bevel=.001); o.matrix_world=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','X').to_matrix().to_4x4(); L.append(o)
    s.rigid('Head',L,'shades'); return s
def face(h,a,fr,vo,who,gain=1.15,fps=24):
    for f in fr:
        t=(f-1)/fps; v,loud=lips.mouth(vo,t,who); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*gain*loud*(1-cl)*(1-.7*v['oo']))
        val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items(): val[k]=val.get(k,0)+curve(c,t)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]:
                    kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
