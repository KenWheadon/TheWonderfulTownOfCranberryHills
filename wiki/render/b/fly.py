import people, actor, bpy, math
from mathutils import Vector as V
h=people.chef()
fist=lambda t,a:{'Right':actor.blade_hand(V((-.20,-.06,2.02)),V((0,-1,0)),V((0,0,1)),grip=85,pole=(-1,0,0)),
                 'Left':actor.blade_hand(V((.26,-.02,1.00)),V((0,-1,0)),V((0,0,-1)),grip=30,pole=(1,0,0))}
a=actor.Actor(h,'16_15',at=(0,0),yaw=0,t0=T0,time=1.,plant=False,look=lambda t:(V((0,-.4,3.5)),1.),hands=fist)
a.bake([1])
