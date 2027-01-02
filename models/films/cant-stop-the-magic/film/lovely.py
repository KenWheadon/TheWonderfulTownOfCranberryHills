"""lovely.py : A LOVELY BOOK, from Mood Lighting (sets2.py), by itself."""
import bpy, math, random
from mathutils import Vector, Matrix
from base import mat, link, mesh, boxes
from people import prim
from setpieces import text
V=Vector
class GD:
    @staticmethod
    def grp(L,name='grp'):
        e=link(bpy.data.objects.new(name,None)); bpy.context.view_layer.update()
        for o in L:
            if o.parent is None: M=o.matrix_world.copy(); o.parent=e; o.matrix_parent_inverse=Matrix(); o.matrix_basis=M
        return e
def book(open_=False):
    """A LOVELY BOOK, 17 x 24 cm. Closed: flat in X (width) and Z (height), front to -Y, middle at the origin. Open: lies back to -Y... the pages face +Y"""
    c=mat('BookC',(.10,.045,.23),.42,Coat_Weight=.25); g=mat('BookG',(.90,.62,.20),.25,.9); p=mat('BookP',(.86,.80,.66),.8); ink=mat('BookI',(.05,.04,.04),.8); w,h=.185,.255; L=[]
    def front(x,rz=0):
        O=[text(s,(0,0,z),sz,g,(90,0,0),.0006) for s,sz,z in(('A',.030,.080),('LOVELY',.036,.045),('BOOK',.036,.008))]+[prim('box',V((0,0,z)),(.12,.002,.003),g,bevel=0) for z in(.103,-.020)]+[prim('sph',V((sx*.011,0,-.058)),(.026,.003,.026),g,bevel=0,seg=20) for sx in(-1,1)]+[mesh('heart',[(-.0225,-.0014,-.064),(.0225,-.0014,-.064),(0,-.0014,-.092)],[(0,1,2)],g,False)]
        return O
    if not open_:
        L=boxes([((-w/2,-.019,-h/2),(w/2,-.015,h/2),0),((-w/2,.015,-h/2),(w/2,.019,h/2),0),((-w/2-.003,-.019,-h/2),(-w/2+.003,.019,h/2),0),((-w/2+.003,-.015,-h/2+.005),(w/2-.005,.015,h/2-.005),1)],[c,p],'bk',.0015); T=front(0); bpy.context.view_layer.update()
        for o in T: o.location.y-=.0205
        e=GD.grp([L]+T,'book')
    else:
        a=.30; e=link(bpy.data.objects.new('book',None)); 
        for s in(-1,1):
            q=link(bpy.data.objects.new('half',None)); q.parent=e; q.rotation_euler=(0,0,s*a); lo,hi=sorted((0,s*w)); o=boxes([((lo,-.019,-h/2),(hi,-.015,h/2),0),((lo+.004*(s<0),-.015,-h/2+.005),(hi-.004*(s>0),-.001,h/2-.005),1)],[c,p],'half',.0012); o.parent=q; LN=[]; rr=random.Random(s+5); 
            for i in range(17): z=h/2-.035-.0115*i; ln=(.135 if rr.random()>.2 else rr.uniform(.05,.12)); LN.append(((s*.022 if s>0 else -.022-.135,-.0008,z),((s*.022 if s>0 else -.157)+ln,-.0003,z+.0036)))
            o=boxes(LN,ink,'lines'); o.parent=q
            if s>0:       # seen from behind, the front cover is on his right
                pass
            else:
                pass
        T=front(0); q=[x for x in e.children][1]      # -X half carries the front: read from -Y
        for o in T: o.parent=q; o.location.x+=w/2; o.location.y=-.0205
    e.rotation_mode='QUATERNION'; return e
