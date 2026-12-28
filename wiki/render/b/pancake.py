import pancakeman as PM, actor
from mathutils import Vector as V
h=PM.make(); st=PM.Stack(h,dict(gone={},implode=None))
a=actor.Actor(h,'37_01',at=(0,0),yaw=0,t0=2.,time=.5,plant=True,look=lambda t:(V((0,-5,1.6)),1.),post=st.post,scb=st.scb,locb=('Spine','LeftShoulder','RightShoulder','Head')); a.bake([1])
M=PM.mats(); t=sorted(st.raw)[0]/2400
for k in range(PM.ND):
    o=PM.disc(k,h.T,h.zb+k*h.T,[],M); o.matrix_world=st.frame(a,k,t)
e=PM.butter(); e.matrix_world=st.frame(a,PM.ND,t)
