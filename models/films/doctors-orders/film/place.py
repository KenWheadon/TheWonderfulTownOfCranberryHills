"""place.py : the examination room, and everybody in it: the doctor (d), Cheeto Clown (c), Cheeto Clown in shape (t; he still speaks as c). The goat in the tie comes from acting.goat."""
import orders as OR, oldcast as OC, opinion as O, triangle as TG
import bpy, numpy as np, math
from mathutils import Vector, Matrix
FILL=26; AO=.62; EXPOSURE=.10
def eyes(h):
    """shape keys that turn the eyes: gx to his left, gz up, cross towards the nose"""
    o=h.parts['eyes']; n=len(o.data.vertices); P=np.empty(n*3); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3)
    if not o.data.shape_keys: o.shape_key_add(name='Basis')
    for k in('gx','gz','cross'):
        Q=P.copy()
        for s in(-1,1):
            m=P[:,0]*s>0; c=(P[m].max(0)+P[m].min(0))/2; a=math.radians(27); R=Matrix.Rotation(a if k=='gx' else -s*a,3,'Z') if k!='gz' else Matrix.Rotation(-a*.8,3,'X'); Q[m]=(P[m]-c)@np.array(R).T+c
        q=o.shape_key_add(name=k); q.slider_min=-2; q.slider_max=2; q.data.foreach_set('co',Q.astype(np.float32).ravel())
    return h
MAKE=dict(d=lambda:eyes(O.doctor()),c=lambda:eyes(OC.clown()),t=lambda:eyes(TG.clown())); KIND={}
def build(R,**k): OR.room(R,**k)
