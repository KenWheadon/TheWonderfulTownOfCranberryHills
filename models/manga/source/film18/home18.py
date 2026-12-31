"""home18.py : the home of Shrimp Detective and Salandra for HOUSE ARREST. The room is chapter 16's (house.py). New here: a window to the street in the back wall, the fridge, his hat on a peg by the front door, and burglars who leave a little less of it on every page.
room(s,gone) : gone counts what has been carried off. 0 nothing, 1 the pictures and the clock, 2 also the cabinet and the rug, 3 also the table and all chairs but the two they sit on, 4 also those and the fridge. night=1 the evening."""
import bpy,math
from mathutils import Vector as V,Matrix
import house as H,arrest as A,park as PK,base
from house import Tr,Rx,Ry,Rz,cube,ball,rods,root,m
WX=(-3.30,-2.0); WZ=(.98,2.10); CX=-1.18; H.CAB=(CX,1.93); CTOP=H.CZ
PEG=(1.42,2.17,1.72); FR=(2.45,1.83); H.TAB=(1.35,-.75); TAB=H.TAB; TZ=H.TZ
def wall():
    Y,X0,X1,CH=H.Y1,H.X0,H.X1,H.CH; a,b=WX; d0,d1=H.DX
    for i,(p,q,lo,hi) in enumerate(((X0,a,.9,CH),(a,b,.9,WZ[0]),(a,b,WZ[1],CH),(b,d0,.9,CH),(d0,d1,H.DH,CH),(d1,X1,.9,CH))): H.stripes((p,Y),(q,Y),lo,hi,'pap%d'%i)
    for p,q in((X0,d0-.08),(d1+.08,X1)): cube(((p+q)/2,Y-.01,.42),(q-p,.03,.84),'HsWood','wain',bevel=0); cube(((p+q)/2,Y-.03,.88),(q-p,.06,.07),'HsTrim','rail',bevel=0)
    for x in(d0-.04,d1+.04): cube((x,Y-.02,H.DH/2+.03),(.09,.10,H.DH+.06),'HsTrim','frame',bevel=0)
    cube(((d0+d1)/2,Y-.02,H.DH+.05),(d1-d0+.18,.10,.10),'HsTrim','frame',bevel=0)
    for c,z in(((a+b)/2,WZ[0]-.03),((a+b)/2,WZ[1]+.03)): cube((c,Y,z),(b-a+.20,.20,.08),'HsTrim','winf',bevel=0)
    for x in(a-.03,b+.03): cube((x,Y,(WZ[0]+WZ[1])/2),(.08,.18,WZ[1]-WZ[0]+.1),'HsTrim','winf',bevel=0)
def door(open_=0.):
    w=H.DX[1]-H.DX[0]; g=root('door',Tr((H.DX[1],H.Y1+.02,0))@Rz(open_)); cube((-w/2,0,H.DH/2),(w,.045,H.DH),'HsDoor','leaf',g,bevel=0)
    for z,h in((.55,.72),(1.45,.86)): cube((-w/2,-.026,z),(w*.68,.012,h),'HsWood','panel',g,bevel=.008)
    ball((-w+.08,-.06,1.0),.07,'HsSteel','knob',g)
def street(night=0):
    H.flat(-14,H.Y1+.05,14,16,-.02,'HsPath','walk')
    if night:
        for a,b,z0,z1 in((WX[0]-.1,WX[1]+.1,.9,2.2),(H.DX[0]-.05,H.DX[1]+.05,0,2.2)): cube(((a+b)/2,H.Y1+.35,(z0+z1)/2),(b-a+.5,.02,z1-z0+.4),'PkK','night',bevel=0)
    if not night: H.picket(-9,9,8.0,gap=(-.6,1.8)); H.tree((-4.6,9.0),1.2); H.tree((3.6,9.4),1.1)
def room(s,gone=0,night=0,door_=0.,hat=1,sides='blr',ceil=1,out=1,bill=0,jar=2,table=1,cab=None):
    H.shellroom(sides.replace('b',''),ceil); wall(); door(door_)
    if out: street(night)
    s.lamp((-1.5,-3.2,2.6),(-.5,1,.8),70*(.5 if night else 1),2.); s.lamp((2.5,-2.5,2.6),(1,1,.8),45*(.5 if night else 1),2.)
    if gone<1: H.clock(x=-.36,z=2.02,h=5,mi=0); H.picture(CX,1.80,.62,.50)
    if gone<2: H.rug(at=(-1.1,.1)); H.cabinet()
    if jar: A.jar(Tr((CX-.25,1.86,CTOP if gone<2 else .0))@Rz(8)@Matrix.Scale(1.25 if jar==2 else 1.,4),lid=jar!=2,gun=A.STICK if jar==2 else 0)      # jar=2: open, and the gun looks out of it
    if gone<3 and table: H.table(TAB); [H.chair(a,y) for a,y in(((TAB[0]-.90,TAB[1]),90),((TAB[0]+.90,TAB[1]),-90))]
    if gone<4: A.fridge(Tr((*FR,0)))
    if bill: A.bill(Tr((FR[0]+.02,FR[1]-.385,1.46))@Rz(0)@Ry(-4),1.5); A.magnet((FR[0]+.02,FR[1]-.40,1.56),.022)
    A.hook(PEG,hat)
def chairsit(s,k,who,at,yaw,**kw):
    H.chair(at,yaw); return s.sit(k,who,Tr((*at,0))@Rz(yaw),0.,**{**dict(y=.02,z=.56,feet=((.11,-.40,0),(.11,-.40,0))),**kw})
def cloth(at,k=1.):
    """his apron on the floor"""
    import numpy as np; n=36; P=[]
    for i in range(n+1):
        for j in range(n+1):
            u,v=i/n*2-1,j/n*2-1; r=math.hypot(u,v); a=math.atan2(v,u); q=1+.16*math.sin(a*5)+.08*math.sin(a*9+1); P.append((at[0]+u*.34*k*q,at[1]+v*.24*k*q,at[2]+.012+max(0,1-r)*(.13+.07*math.sin(u*9+v*5)+.05*math.sin(v*13-u*4))*k))
    o=base.mesh('dropapron',P,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],m('PkR')); return o
