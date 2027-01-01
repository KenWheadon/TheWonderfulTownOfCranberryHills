"""frogid.py : how a reader tells the four Yakuza frogs apart (Ken, December 31, 2026). Lime, the dealer, always has a visor. Dart, the small one, has a lighter grey suit, a very large pupil in the eye that sees, and one blind eye, white with no pupil, with a flat straight scar right below it that is part of the head.
Rock Salt reads by his size and his dark glasses, and the Boss is the Boss. mark(h, kind) goes on every frog straight after frogs.frog(kind); any chapter with these frogs can use it. The ink rules are 'Visor', 'ScarInk', 'BlindEye' and 'SuitDart' in ../film/ink.py"""
import bpy,math
import numpy as np
from mathutils import Vector as V
from people import mat,link
import frogs as FR
pi=math.pi; EC,ER=FR.EC,FR.ER
def mesh(n,P,F,m,th=.004):
    me=bpy.data.meshes.new(n); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); o=link(bpy.data.objects.new(n,me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=th; return o
def visor(h):
    """a card dealer's eyeshade, worn like a cap with no top: a high band that dips to the back of his head, and a long bill that comes out over his eyes and curves down at both sides"""
    a,b=EC[0]+ER+.016,ER+.052; yc=EC[1]+.030; n=72
    Z=lambda t:EC[2]+ER*.10+ER*.98*(.5+.5*math.cos(t))**.8      # height of the band's lower edge: over the eyes in front, low at the back
    Q=lambda t:(a*math.sin(t),yc-b*math.cos(t)); P=[]
    for t in np.linspace(-pi,pi,n+1): x,y=Q(t); w=.030+.030*(.5+.5*math.cos(t)); P+=[tuple(h.P_((x,y,Z(t)))),tuple(h.P_((x*.94,y+.012*math.cos(t),Z(t)+w)))]
    band=mesh('visorband',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],mat('VisorBand',(.02,.02,.02),.8),.006)
    P=[]; m=10; A=1.22
    for t in np.linspace(-A,A,n+1):
        k=max(0.,math.cos(t/A*pi/2))**.50; x,y=Q(t); z=Z(t)
        for j in range(m+1): u=j/m; P.append(tuple(h.P_((x*(1+.06*u*k),y-.155*u*k,z+.004-.050*(u*k)**1.5-.040*(t/A)**2*u))))
    brim=mesh('visorbrim',P,[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)],mat('VisorBrim',(.03,.30,.06),.2,Coat_Weight=.6),.007)
    h.rigid('Head',[band,brim],'visor')
def blind(h):
    """his left eye has no colour and no pupil, and the one that sees has a pupil that nearly fills it, so that nobody misses which is which"""
    me=h.parts['eyeL'].data; m=mat('BlindEye',(.93,.92,.90),.25); [me.materials.__setitem__(i,m) for i in range(len(me.materials))]
    for q in h.parts['eyeR'].data.materials:
        for n in q.node_tree.nodes:      # frogs.eye_mat draws the pupil as an ellipse .50 wide and .235 high
            if n.type=='MATH' and n.operation=='DIVIDE': v=n.inputs[1]; v.default_value={.50:PUPIL[0],.235:PUPIL[1]}.get(round(v.default_value,3),v.default_value)
PUPIL=(.68,.62); CUT=(.176,.126,.0062)      # the scar: from under the eye, down to the corner of the mouth, and half its width, on a head of size 1
def scar(h):
    """one flat, straight cut, straight down from under the blind eye. It is part of the head: a strip laid on the skin itself, which goes where the face goes in every picture"""
    from mathutils.bvhtree import BVHTree
    o=h.parts['froghead']; me=o.data; O=np.array(h.P_((0,0,0))); v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=(v.reshape(-1,3)-O)/h.k
    T=BVHTree.FromPolygons(v.tolist(),[tuple(p.vertices) for p in me.polygons]); d=V((.50,-.86,0)).normalized(); s=V((0,0,1)).cross(d); c=V((EC[0],EC[1],0))+d*ER*.9; a,b,w=CUT; n=24; P=[]
    for i in range(n+1):
        z=a+(b-a)*i/n; e=w*min(1,.45+4*i/n,.25+5*(n-i)/n)
        for u in(-1,-.33,.33,1):
            q,nr,_,_=T.ray_cast(c+s*e*u+V((0,0,z))+d*.2,-d); P.append(q)
    P=[q+d*.0012 for q in P]; h.rigid('Head',[mesh('scar',[tuple(h.P_(tuple(q))) for q in P],[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(n) for j in range(3)],mat('ScarInk',(.01,.005,.005),.8),.0024)],'scar')
def mark(h,kind):
    if kind=='deal': visor(h)
    if kind=='small':
        blind(h); scar(h)
        for o in list(h.parts.values()):      # a light grey, whatever the light does
            for i,q in enumerate(o.data.materials):
                if q and q.name.startswith('outfit_toigo_male'): c=q.copy(); c.name='outfit_toigo_male_SuitDart'; o.data.materials[i]=c
    return h
