"""bake_kid.py : poses Mr. Finley's son with the tools of the film Wanted and saves every pose as plain meshes, so that he can play in Shrimp Detective's yard.
    python models/tools/setup_avatar_film.py wanted --to ~/av/wanted ; python THIS FILE ~/w/av16      (bakelib.py is chapter 13's, put its folder on PYTHONPATH)"""
import sys,os; W0=os.path.expanduser('~/av/wanted'); DEST=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.chdir(W0); sys.path.insert(0,W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from fam import *
from bakelib import keep,save
mom,k1,K=family()
for a in(mom,k1): a.show(False)
H=(K.pz-K.floor)*K.sc; META={}
def arm(**A):
    def f():
        K.sides()
        for k,(p,d,c) in A.items(): K.hand(k,p,d=d,curl=c,pole=(1 if k=='l' else -1,.6,-.6))
    return f
#      look(yaw,pitch) lean open gaze  legs(thigh,calf)   arms, wrists in world places
P=dict(
 stand=((0,0),2,.05,(0,0),None,arm()),
 kick =((0,14),-10,.35,(0,-10),'kick',arm(l=((.42,-.10,.95),(1,-.2,.3),12),r=((-.42,.05,.95),(-1,.2,.3),12))),
 oops =((0,0),-2,.95,(0,6),None,arm(l=((.16,-.20,1.08),(-.3,0,1),14),r=((-.16,-.20,1.08),(.3,0,1),14))),
 up   =((0,-6),-6,1.3,(0,8),None,arm(l=((.42,-.12,1.36),(.4,0,1),6),r=((-.42,-.12,1.36),(-.4,0,1),6))),
 aw   =((0,-4),0,.8,(0,-14),None,arm(l=((.36,-.16,.72),(.7,-.6,.1),10),r=((-.36,-.16,.72),(-.7,-.6,.1),10))),
)
for n,(look,lean,op,gz,legs,arms) in P.items():
    K.put(0,0,0,hip=H,look=look,lean=lean)
    if legs=='kick': K.rot('thigh_r',x=-62); K.rot('calf_r',x=12); K.rot('thigh_l',x=6); K.rot('calf_l',x=6)
    arms(); K.done(0,open=op,gaze=gz); bpy.context.view_layer.update()
    h=K.fh.H; p=h@Vector((0,.01,-.05)); Q=Matrix.Translation(p)@Matrix.Scale(K.hs,4)@Matrix.Translation(-p)@h
    META[n]=dict(lip=list(Q@Vector((0,-.262,.152))),head=list(Q@Vector((0,-.02,.13))),eye=list(K.eye),chest=list(K.arm.matrix_world@K.pos('spine_03')),foot=list(K.arm.matrix_world@K.pos('foot_r')))
    keep(f'kid_{n}',list(K.objs.values())+K.xt); print(n,{k:[round(x,2) for x in v] for k,v in META[n].items()})
save(DEST,'kid',META)
