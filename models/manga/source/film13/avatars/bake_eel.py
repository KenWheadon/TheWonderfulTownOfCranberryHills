"""bake_eel.py : Dry Eye Eel, the same way, with the tools of the film Burger Crash.
    python models/tools/setup_avatar_film.py burger-crash --to ~/av/burger-crash ; cd ~/av/burger-crash ; python THIS FOLDER"""
import sys,os; W0=os.path.expanduser('~/av/burger-crash'); sys.path.insert(0,W0); DEST_=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.chdir(W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from eel import *
from bakelib import keep,save
from mathutils import Vector as V_
E=Eel(); META={}
# his eyes: in the film their colour hangs on the ball's own axes, which a baked mesh has no longer. Here white, iris and pupil are three materials
for e in E.fh.eyes:
    me=e['o'].data; me.materials.clear()
    for n,c in(('eelwhite',.8),('eeliris',.3),('eelpupil',.004)): q=bpy.data.materials.get(n) or bpy.data.materials.new(n); q.use_nodes=True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(c,c,c,1); me.materials.append(q)
    for f in me.polygons: a=math.degrees(f.center.normalized().angle(V_((0,0,1)))); f.material_index=2 if a<20 else 1 if a<40 else 0
def pose(n,hand=None,lean=0,**k):
    E.put(0,0,0,lean=lean); E.sides()
    if hand: hand()
    E.done(0,**k); bpy.context.view_layer.update(); H=E.fh.H
    META[n]=dict(H=[list(r) for r in H],tip=list(E.fh.tip()),eyes=[list(e['F'].translation) for e in E.fh.eyes],gripr=list(E.grip('r')),gripl=list(E.grip('l'))); keep(f'eel_{n}',list(E.objs.values())+E.fh.all+[E.col])
pose('stand',open=.05,lid=.40); pose('talk',open=.55,lid=.40)
def up(): E.hold('r',(-.13,-.24,2.08),d=(.40,-.05,.9),curl=40,thumb=25,pole=(-1,-.2,-.3))
pose('drops',up,pitch=-14,open=.16,lid=.10,gaze=(0,34)); 
def arms():
    for q,g in(('l',1),('r',-1)): E.hand(q,(.50*g,-.22,1.62),d=(.4*g,-.2,1),curl=4,pole=(g,.3,-.4))
pose('shock',arms,open=1.1,lid=.0,pitch=-6)
# in the office: he only looks, his hand goes into his jacket, and comes out with something. Then his heap needs nothing of him but his eyes
pose('stare',open=.03,lid=.52)
pose('ask',open=.30,lid=.22,pitch=-5,gaze=(0,4))
def pocket(): E.hold('r',(-.125,-.225,1.075),d=(.20,.10,-1),curl=6,thumb=-24,pole=(-1,.55,.1))      # down into the pocket of his jacket: scenes.pocket() draws it over his fingers
pose('pocket',pocket,open=.05,lid=.48,gaze=(0,-14))
def draw(): E.hold('r',(-.10,-.56,1.50),d=(-.05,-1,.12),curl=62,thumb=20,pole=(-1,.1,-.6))
pose('draw',draw,open=.05,lid=.48)
save(DEST_,'eel',META)
