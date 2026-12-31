"""bake_fin.py : poses Mr. Finley in his go-kart with the tools of the film In My Way and saves every pose as plain meshes, so that he can stand in a manga scene beside Shrimp Detective.
    python models/tools/setup_avatar_film.py in-my-way --to ~/av/in-my-way ; cd ~/av/in-my-way ; NOTEX= python THIS FOLDER"""
import sys,os,json; W0=os.path.expanduser('~/av/in-my-way'); sys.path.insert(0,W0); DEST_=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.chdir(W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from world import *
station(); KT=Kart(); FN=Fin(); fx=lambda *a,**k:None; FPS=24
T=open(W0+'/film.py').read(); exec(T[T.index('def T3('):T.index('def gill(')])
from bakelib import keep,save
#        steer  look(yaw,pitch) open gaze     lean  hands
POSE=dict(
 drive =(0,   (0,0),    .04,(0,0),   -9,'lr'),
 talk  =(0,   (0,-6),   .55,(0,0),   -9,'lr'),
 shout =(0,   (0,-10),  1.0,(0,0),   -4,'lr'),
 down  =(0,   (0,14),   .10,(0,-30), -9,'lr'),
 left  =(22,  (24,0),   .20,(12,0),  -9,'lr'),
 right =(-22, (-24,0),  .20,(-12,0), -9,'lr'),
 glance=(10,  (55,0),   .45,(15,0),  -9,'lr'),
 glancer=(-10,(-55,0),  .45,(-15,0), -9,'lr'),
 hold  =(0,   (0,0),    .10,(0,0),   -9,'l'),
 fall  =(0,   (0,-16),  1.0,(0,20),  -14,''),
 munch =(0,   (0,-3),   .12,(0,0),   -9,'lr'),
 slurp =(0,   (0,-9),   .30,(0,20),  -6,'lr'),
 back  =(8,   (100,-4), .12,(20,0),  -9,'lr'),
 backt =(8,   (100,-6), .55,(20,0),  -9,'lr'),
 backr =(-8,  (-100,-6),.55,(-20,0), -9,'lr'))
META={}
for n,(st,look,op,gz,lean,hd) in POSE.items():
    f=ride(Matrix(),1.,.1,st,look,lean=lean,hands=hd,open=op,gaze=gz)
    if n=='hold': FN.hand('r',(-.16,-.62,1.02),d=(.35,-.5,1),curl=30,thumb=20,pole=(-1,.2,-.6))
    if n=='fall':
        for q,g in(('l',1),('r',-1)): FN.hand(q,(.34*g,-.02,1.42),d=(.25*g,-.1,1),curl=6,pole=(g,.3,-.3))
    f(); bpy.context.view_layer.update(); H=FN.fh.H
    META[n]=dict(H=[list(r) for r in H],lip=list(H@Vector((0,-.262,.152))),lipd=list(H.to_3x3()@Vector((0,-1,-.16))),head=list(H@Vector((0,-.02,.13))),grip=list(FN.grip('r')))
    keep(f'fin_{n}',list(FN.objs.values())+FN.fh.all); keep(f'kart_{n}',KT.ob)
save(DEST_,'fin',META)
