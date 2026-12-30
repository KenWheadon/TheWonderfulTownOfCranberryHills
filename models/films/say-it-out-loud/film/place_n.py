"""place_n.py : small things that happen in Say It Out Loud: the order pad with a slice on it, pastrami in Mr. Noon's face, pastrami coming down."""
import math, random
from mathutils import Vector, Matrix
V=Vector; pi=math.pi
def pad(R,w,slice_=None):
    """an order pad in the left hand and a pencil in the right; slice_: the second at which the slice on it is eaten (the right hand takes it instead of the pencil)"""
    import base, deli as D
    from base import mat, box
    from people import prim
    e=base.empty('pad'); box((-.055,-.005,-.085),(.055,.005,.085),mat('Pad',(.86,.88,.74),.8),'pad',.001,e); box((-.057,-.007,.068),(.057,.007,.087),mat('PadT',(.10,.25,.16),.6),'padt',.001,e); [box((-.042,-.0058,.044-.022*i),(.036-.02*(i==4),-.0050,.0458-.022*i),mat('PadI',(.05,.05,.10),.6),'l',0,e) for i in range(5)]
    a=R.A[w]
    if slice_ is None: k=prim('cyl',V((0,0,.02)),(.0095,.0095,.17),mat('Pencil',(.85,.50,.03),.4),bevel=0,seg=8)
    else: s=D.slice_obj(3)
    for f in R.fr:
        t=R.T(f); g=a.grip('Left',t); up=V((0,-.35,1)).normalized(); o=g.translation+V((.0,-.02,.05)); M=Matrix.Translation(o)@a.world(t).to_3x3().to_4x4()@Matrix.Rotation(-1.05,4,'X')@Matrix.Scale(1.25,4); R.key(e,M,f)
        if slice_ is None: R.key(k,a.grip('Right',t),f)
        else:
            if t<.55: S=M@Matrix.Translation((0,-.012,-.01))@Matrix.Rotation(pi/2,4,'X')
            else: g=a.grip('Right',t); S=Matrix.Translation(g.translation+V((-.035,.02,.045)))@Matrix.Rotation(1.35,4,'X')@Matrix.Rotation(.4,4,'Z')
            R.key(s,S,f,1.0); R.hide(s,t<slice_,f)
def facefull(R,w,L,src):
    """L: (second, place on the clock face (x, out, z), turn, size): slices that fly in from src and stick to Mr. Noon's face, and slide a little"""
    import deli as D; from film import headm
    a=R.A[w]; c=a.p.eo['c'] if isinstance(getattr(a.p,'eo',None),dict) and 'c' in a.p.eo else None
    for i,(t0,p,an,s) in enumerate(L):
        o=D.slice_obj(i+2)
        for f in R.fr:
            t=R.T(f); m=a.p.sk_mouth; q=V((p[0],m.y-.075+p[1],m.z+.045+p[2]-.035*max(0,min(1,(t-t0-.3)/2.)))); M=headm(a,t)@Matrix.Translation(q)@Matrix.Rotation(pi/2,4,'X')@Matrix.Rotation(an,4,'Z')
            if t<t0: u=max(0,1-(t0-t)/.22); M=Matrix.Translation(V(src).lerp(M.translation,u))@Matrix.Rotation((1-u)*5,4,'X')@M.to_3x3().to_4x4()
            R.key(o,M,f,s); R.hide(o,t>t0-.22,f)
def rain(R,n,t0,t1,at,seed=1):
    """slices coming down on a party"""
    import deli as D; r=random.Random(seed)
    for i in range(n):
        o=D.slice_obj(i); x=at[0]+r.uniform(-2.6,2.9); y=at[1]+r.uniform(-.9,1.1); q=r.uniform(t0-.8,t1-.3); w=r.uniform(4,9); ax=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
        for f in R.fr: t=R.T(f); u=t-q; z=3.6-2.2*u-.8*u*u; R.key(o,Matrix.Translation((x+.1*math.sin(u*5),y,max(.02,z)))@Matrix.Rotation(w*u if z>.02 else 0,4,ax),f,1.3); R.hide(o,u>0,f)
def tear(R,w,t0,t1):
    """one tear, from a man who does not"""
    from film import headm; from base import mat; from people import prim
    a=R.A[w]; o=prim('sph',V((0,0,0)),(.024,.018,.034),mat('Tear',(.62,.82,1.),.05,Transmission_Weight=.6,Coat_Weight=1.),seg=16)
    for f in R.fr: t=R.T(f); u=max(0,min(1,(t-t0)/(t1-t0))); m=a.p.sk_mouth; R.key(o,headm(a,t)@Matrix.Translation(V((-.052,m.y-.066,m.z+.052-.125*u*u))),f,min(1,.2+u*6)); R.hide(o,t>=t0,f)
