"""look.py what out.png : quick test renders of the cast"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math
from base import *; import base, folk
from mathutils import Vector
fresh(); what=sys.argv[1]; out=sys.argv[2]
stage((900,700),16,'kloofendal_48d_partly_cloudy_puresky',.9,((.5,-.6,.6),4,(1,.92,.8))); box((-20,-20,-.02),(20,20,0),mat('g',(.2,.25,.15),.9))
h=getattr(folk,what)(); h.rig.location.z=-h.ground
v=dict(a.split('=') for a in sys.argv[3:]); face=v.get('face')
if face:
    for ob in h.parts.values():
        if ob.data.shape_keys:
            for k in face.split(','):
                n,x=k.split(':')
                if n in ob.data.shape_keys.key_blocks: ob.data.shape_keys.key_blocks[n].value=float(x)
top=h.sk['top']-h.ground if hasattr(h,'sk') else 1.75
for i,(p,l,L) in enumerate([((1.2,-1.6,top+.0),(0,-.05,top-.13),75),((0,-2,top-.05),(0,-.05,top-.13),75),((2,-.1,top-.05),(0,-.05,top-.13),75),((1.6,-4.2,1.2),(0,0,.9),45)]):
    if v.get('only') and str(i) not in v['only']: continue
    camera(p,l,L); shoot(out.replace('.png',f'{i}.png'))
