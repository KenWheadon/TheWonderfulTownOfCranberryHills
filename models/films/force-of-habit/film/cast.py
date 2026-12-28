from town import *
from lip import talk,blink,mix
D2=math.radians
class Actor(Human):
    def init(s):
        s.floor=min(v.co.z for o in s.objs.values() for v in o.data.vertices);s.pz=s.head['pelvis'].z;s.reset();return s
    def show(s,on=True):
        for o in list(s.objs.values())+getattr(s,'xt',[]):o.hide_render=not on
    def put(s,x,y,yaw=0,sit=False,z=None,pitch=0,lean=0,twist=0,look=(0,0),legs=None,spread=8):
        s.reset();z=((.575-s.pz) if sit else -s.floor) if z is None else z
        s.arm.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')
        s.rot('spine_01',x=lean*.4,z=twist*.4);s.rot('spine_02',x=lean*.35,z=twist*.35);s.rot('spine_03',x=lean*.25,z=twist*.25)
        s.rot('neck_01',x=look[1]*.4-lean*.35,z=look[0]*.4);s.rot('head',x=look[1]*.6-lean*.45,z=look[0]*.6)
        a,b=(-84,82) if sit else legs or (0,0)
        for k,g in(('l',1),('r',-1)):s.rot('thigh_'+k,x=a,y=-spread*g*(1 if sit else .15));s.rot('calf_'+k,x=b)
        s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3()
    def hand(s,k,p,d=(0,-1,0),tw=0,pole=None,curl=18,thumb=0):
        """wrist to world point p, fingers along world direction d"""
        g=1 if k=='l' else -1;s.reach(k,s.inv@Vector(p),pole=pole or(g,.6,-.6),hand=s.ri@Vector(d),twist=tw);s.curl(k,curl)
        if thumb:
            n=(s.head['pinky_01_'+k]-s.head['index_01_'+k]).normalized()
            s.R['thumb_02_'+k]=Matrix.Rotation(D2(thumb)*(1 if k=='l' else -1),3,n);s.R['thumb_01_'+k]=Matrix.Rotation(D2(thumb*.5)*(1 if k=='l' else -1),3,n)
    def grip(s,k):
        return s.arm.matrix_world@((s.pos('thumb_03_'+k,True)+s.pos('index_03_'+k,True))/2)
    def hold(s,k,p,**kw):
        """like hand(), but puts the pinch point of thumb and index at p"""
        q=Vector(p)
        for _ in range(4):s.hand(k,q,**kw);q=q+(Vector(p)-s.grip(k))
        s.hand(k,q,**kw);return s.grip(k)
    def fold(s,z=.76,y=-.42,w=.17,j=0):
        """hands folded on the desk in front, world axes for yaw 0"""
        M_=s.arm.matrix_world
        for k,g in(('l',1),('r',-1)):
            p=Vector((M_.translation.x+w*g,M_.translation.y+y+.01*j*g,z+.045));s.hand(k,p,d=(-.55*g,-1,-.12),curl=14)
    def sides(s):
        for k,g in(('l',1),('r',-1)):s.reach(k,(.31*g,-.03,s.pz-.04),pole=(g,.9,0),hand=(.05*g,-.2,-1));s.curl(k,22)

BASE={'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'teeth_front':{},'tongue01':{}}
def who(n,body,items,skin,tint,eyes='brown',face={},**k):return Actor(n,body,face=face,items={**items,**BASE},skin=skin,skintint=tint,eyes=eyes,**k).init()
def wear(h,prop,bone,M):
    """rigid prop riding on a bone; M in rest armature space"""
    h.wr=getattr(h,'wr',[])+[(prop,M,bone)]
def ride(h):
    for q,M,bn in getattr(h,'wr',[]):
        if q.on:q.at(h.arm.matrix_world@Matrix.Translation(h.pos(bn))@h.glob(bn).to_4x4()@Matrix.Translation(-h.head[bn])@M)
        else:q.show(False)
def top(h):
    v=h.V[np.unique(B_src)];return v
import human as HU
B_src=HU.B['source']
def crownpt(h):
    v=h.V[np.unique(B_src)];z=v[:,2].max();k=v[v[:,2]>z-.09];return A([0,(k[:,1].min()+k[:,1].max())/2,z]),(k[:,0].max()-k[:,0].min())/2,(k[:,1].max()-k[:,1].min())/2
