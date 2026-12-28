import shrimp as S, actor
from mathutils import Vector as V, Matrix
h=S.shrimp(); yaw=90; import math
R=Matrix.Rotation(math.radians(yaw),3,'Z'); sh=V((0,0,1.44))+R@V((-.165,-.03,0)); tg=V((4,0,1.45))
a=actor.Actor(h,'37_01',at=(0,0),yaw=yaw,t0=2.,time=.2,plant=True,look=lambda t:(V((4,0,1.5)),1.),
  hands=lambda t,a:{'Right':S.aim_hand(sh,tg,.56,pole=tuple(R@V((-.35,.9,.1))))})
a.bake([1]); g=S.revolver(); g.matrix_world=S.gun_matrix(a,0.)
