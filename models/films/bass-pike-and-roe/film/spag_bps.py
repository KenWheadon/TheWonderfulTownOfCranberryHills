"""spag_bps.py PTS.npy OUT : Mr. Finley (points on his skin) turns to spaghetti and falls on the desk. Writes OUT/spag.blend and OUT/spag.npz, 24 pictures a second from the moment of the change, in the pile's own space (scale .72, see pile() in bps.py)."""
import sys; PTS,OUT=sys.argv[1:]; sys.argv=sys.argv[:1]
import bpy, numpy as np, spag, bakelib as BL
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); S=.72; P0=np.array([-.18,-.50,.752]); spag.G=9.8/S
p=(np.load(PTS)-P0)/S; s=spag.Spag(p,(0,0),0.,R=.44,H=.40,n=760,meat=10,hold=.25,floor=0.,seed=3)
O=[s.o]+[m[0] for m in s.meat]+[s.leaf]; N=60
for o in O: o.hide_render=False
bpy.context.view_layer.update(); BL.KEPT.clear(); BL.keep('spag',O); BL.save(OUT,'spag',{}); names=[o.name for o in BL.KEPT]; A={}
for f in range(N):
    s.tick(f/24+1e-4); bpy.context.view_layer.update()
    for o,nm in zip(O,names):
        m=len(o.data.vertices); v=np.empty(m*3,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world,np.float32); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        if o.hide_render: v[:]=(0,0,-.5)
        A.setdefault(nm,[]).append(v)
np.savez(f'{OUT}/spag.npz',**{k:np.stack(v).astype(np.float32) for k,v in A.items()}); print('DONE T1',s.T1,names,[len(o.data.vertices) for o in O],len(BL.KEPT[0].data.vertices))
