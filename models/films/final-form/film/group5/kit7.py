exec(open('~/w/g5/stand.py').read())
import bear,bureau
from bureau import *
BK=bear.Bucket();TG=bear.Tongs();use_basement()
class KForm:
    """bureau.Form9 with a bitten corner, a flutter and a blank back"""
    def __init__(s):
        s.F=Form9();s.o=s.F.ob;s.o.pass_index=2;nt=s.F.mats[0].node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=nt.nodes.new('ShaderNodeNewGeometry');x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.80,.78,.73,1);nt.links.new(g.outputs['Backfacing'],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],b.inputs['Base Color'])
    def at(s,M,bend=.012,bite=0,flut=0):
        s.o.hide_render=M is None
        if M is None:return
        s.F.last=None;s.F.place(M,bend=min(1.6,bend/.007));me=s.o.data;n=len(me.vertices);c=np.empty(n*3,np.float32);me.vertices.foreach_get('co',c);c=c.reshape(-1,3);x,y=c[:,0],c[:,1]
        if bite:                                  # three toothy arcs out of the lower left corner
            for cx,cy,r in((-.105,-.1485,.034),(-.078,-.150,.017),(-.108,-.120,.018)):
                dx,dy=x-cx,y-cy;d=np.hypot(dx,dy)+1e-6;k=d<r;an=np.clip(np.arctan2(np.maximum(dy,0),np.maximum(dx,1e-4)),0,1.57);x[k]=(cx+r*np.cos(an))[k];y[k]=(cy+r*np.sin(an))[k]
        if flut:c[:,2]+=flut*(.1485-y)/.297*np.sin(x*22)
        me.vertices.foreach_set('co',c.ravel());me.update()
FM=KForm()
if hasattr(bear,'Mould'):exec(open('~/w/g5/kmould.py').read())
else:MD=SMould();MD.top=lambda:MD.o.matrix_world@Vector((0,0,1.0));MD.H=1.83
_soon=soon
def soon(a):_soon(a is not None,0 if a is None else math.degrees(a))
def warm(k):pass
for q in(TG.objs):q.pass_index=2
