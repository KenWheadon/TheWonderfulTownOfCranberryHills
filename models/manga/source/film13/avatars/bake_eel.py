"""bake_eel.py : Dry Eye Eel, the same way, with the tools of the film Burger Crash.
    python models/tools/setup_avatar_film.py burger-crash --to ~/av/burger-crash ; cd ~/av/burger-crash ; python THIS FOLDER"""
import sys,os; W0=os.path.expanduser('~/av/burger-crash'); sys.path.insert(0,W0); DEST_=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.chdir(W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from eel import *
from bakelib import keep,save
E=Eel(); META={}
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
save(DEST_,'eel',META)
