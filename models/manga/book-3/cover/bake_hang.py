"""bake_hang.py DIR : Mr. Finley and Dry Eye Eel pegged on a clothes line, for the cover of Volume 3. Saves DIR/finhang.blend and DIR/eelhang.blend, which town.guest() loads.
Set the two films up as ../../source/film13/HANDOFF.md says, then, with ../../source/film13/avatars on PYTHONPATH:
    cd ~/av/in-my-way ; NOTEX= v/bin/python THIS fin ~/w/av13        cd ~/av/burger-crash ; NOTEX= v/bin/python THIS eel ~/w/av13"""
import sys,os,math; WHO,DEST_=sys.argv[1],os.path.abspath(sys.argv[2]); W0=os.path.expanduser('~/av/'+dict(fin='in-my-way',eel='burger-crash')[WHO]); sys.path.insert(0,W0); sys.argv=sys.argv[:1]; os.chdir(W0)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
if WHO=='fin': from world import *
else: from eel import *
from bakelib import keep,save
from mathutils import Vector,Matrix
E=Fin() if WHO=='fin' else Eel(); META={}
def shrug(up=24):
    """a jacket that hangs by its shoulders rides up, and so do the shoulders"""
    for q,g in(('l',1),('r',-1)): E.rot('clavicle_'+q,y=-up*g)
def legs(a=(3,-5),b=(7,16),f=(38,46),out=(1,4)):
    """they dangle: knees a little bent, toes down"""
    for i,(q,g) in enumerate((('l',1),('r',-1))): E.rot('thigh_'+q,x=a[i],y=-out[i]*g); E.rot('calf_'+q,x=b[i]); E.rot('foot_'+q,x=f[i])
def limp(k='lr',out=.34,y=-.04):
    for q,g in(('l',1),('r',-1)):
        if q in k: E.hand(q,E.arm.matrix_world@Vector((out*g,y,E.pz+.03)),d=(.12*g,-.12,-1),pole=(g,.7,0),curl=20)
def cross():
    """arms crossed, in no hurry"""
    M=E.arm.matrix_world; z=E.pz+.285
    E.hand('l',M@Vector((-.085,-.240,z-.015)),d=(-1,.22,.16),pole=(1,.0,-.9),curl=16); E.hand('r',M@Vector((.090,-.205,z+.035)),d=(1,.30,.05),pole=(-1,.0,-.9),curl=16)
def pose(n,look=(0,0),lean=0,hands=limp,leg={},sh=24,**k):
    E.put(0,0,0,look=look,lean=lean); shrug(sh); legs(**leg); hands(); E.done(0,**k); bpy.context.view_layer.update(); H=E.fh.H; M=E.arm.matrix_world
    m=dict(H=[list(r) for r in H],peg=[list(M@E.pos('upperarm_'+q)) for q in 'lr'],grip=list(E.grip('r')),gripl=list(E.grip('l')))
    if WHO=='fin': m.update(lip=list(H@Vector((0,-.262,.152))),lipd=list(H.to_3x3()@Vector((0,-1,-.16))),head=list(H@Vector((0,-.02,.13)))); O=list(E.objs.values())+E.fh.all
    else: m.update(tip=list(E.fh.tip()),eyes=[list(e['F'].translation) for e in E.fh.eyes]); O=list(E.objs.values())+E.fh.all+[E.col]
    META[n]=m; keep(f'{WHO}hang_{n}',O)
if WHO=='fin':
    pose('cross',look=(20,0),hands=cross,open=.10,gaze=(8,0)); pose('limp',look=(24,4),open=.12,gaze=(10,0))
else:
    for e in E.fh.eyes:      # white, iris and pupil as three materials, as in bake_eel.py
        me=e['o'].data; me.materials.clear()
        for n,c in(('eelwhite',.8),('eeliris',.3),('eelpupil',.004)): q=bpy.data.materials.get(n) or bpy.data.materials.new(n); q.use_nodes=True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(c,c,c,1); me.materials.append(q)
        for f in me.polygons: a=math.degrees(f.center.normalized().angle(Vector((0,0,1)))); f.material_index=2 if a<20 else 1 if a<40 else 0
    def up(): limp('l'); E.hold('r',(-.13,-.24,2.08),d=(.40,-.05,.9),curl=40,thumb=25,pole=(-1,-.2,-.3))
    def show(): limp('l'); E.hold('r',(-.36,-.34,1.50),d=(-.10,-.55,.85),curl=62,thumb=20,pole=(-1,.1,-.9))
    pose('cross',look=(-24,0),hands=cross,open=.04,lid=.48); pose('limp',look=(-26,4),open=.05,lid=.44); pose('show',look=(-26,0),hands=show,open=.05,lid=.44); pose('drops',hands=up,look=(0,0),pitch=-14,open=.16,lid=.10,gaze=(0,34))
save(DEST_,WHO+'hang',META)
