"""Mop, clipboard, loose fries."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
from base import tube, empty, box, mesh
import setpieces as S
V=Vector; pi=math.pi
def mop():
    """origin on the floor in the middle of the head, handle up +Z; the head is .34 wide along X"""
    e=link(bpy.data.objects.new('mop',None)); e.rotation_mode='QUATERNION'; r=random.Random(3); P=[]; m=mat('MopS',(.55,.53,.46),.95)
    for i in range(170):
        x=r.uniform(-.13,.13); sy=r.choice((-1,1)); L=r.uniform(.10,.19); a=r.uniform(-.5,.5); y=sy*.012; q=[(x,y,.085),(x+a*.03,y+sy*.03,.070),(x+a*.07,y+sy*.05,.035),(x+a*.10,y+sy*(.055+.3*L),.010+r.uniform(0,.012)),(x+a*.16,y+sy*(.05+.75*L),.008+r.uniform(0,.008))]; from gear import rail; P.append((rail([V(p) for p in q],14),False))
    o=link(bpy.data.objects.new('mopstrings',S.curves(P,.0042,m,'mopstrings',1))); o.parent=e
    for a in(prim('box',V((0,0,.092)),(.27,.045,.035),mat('MopC',(.75,.10,.02),.4),bevel=.008),prim('cyl',V((0,0,.80)),(.026,.026,1.40),mat('MopH',(.45,.26,.10),.5),bevel=0)): a.parent=e
    return e
def clipboard():
    e=link(bpy.data.objects.new('clipb',None)); e.rotation_mode='QUATERNION'
    for o in(box((-.115,-.004,-.05),(.115,.0,.27),mat('ClipB',(.20,.09,.03),.6),'cb',.004),box((-.105,-.0055,-.04),(.105,-.0042,.245),mat('Paper',(.85,.84,.80),.8),'pa'),box((-.04,-.014,.238),(.04,.002,.275),mat('ClipM',(.6,.6,.62),.25,1.),'cl',.004)): o.parent=e
    return e
def loose(L):
    m=mat('FryPlain',(.78,.48,.11),.5,Coat_Weight=.15); r=random.Random(2)
    for x,y,z,a in L: prim('box',V((x,y,z+.0055)),(r.uniform(.07,.10),.011,.011),m,(0,0,a),.002)
