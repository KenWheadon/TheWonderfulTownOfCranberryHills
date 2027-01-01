"""What the three shot lists share. 24 pictures a second, metres and seconds. Hands: H([outwards, forwards, up] from the middle of the chest, fingers, palm, grip)."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix, ev
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; NQ=Quaternion(); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
def P(at,yaw,/,**k): d=dict(clip='77_02',t0=1.0+abs(at[0]*1.7)%2,time=.4,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={},blinks=[]); d.update(k); return d
sh=lambda t,a=1.:a*sin(t*61)+.6*a*sin(t*97+1); ramp=lambda t,a,d:smooth((t-a)/d); con=lambda v:seq([0,v],[9,v])
step=lambda t0,a,b:seq([0,a],[t0-.021,a],[t0-.02,b],[9,b])
hip=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4))
class Film:
    def __init__(s,set_,**k): s.L=[]; s.k=dict(set=set_,**k)
    def __call__(s,name,sec,size,what,**k): d=dict(id=f'S{len(s.L)+1:02d}',name=name,s=sec,size=size,what=what,say='',vo=[],sup=[]); d.update(s.k); d.update(k); d.setdefault('board',[sec*.5]); s.L.append(d)
CREDIT='Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.'
