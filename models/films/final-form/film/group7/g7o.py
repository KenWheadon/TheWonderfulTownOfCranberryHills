# the office: the boss reads the filed strip
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cast import *
G=build();lights();FN,BO,DA=people();exec(open('~/w/burn.py').read());exec(open('~/w/g7strip.py').read())
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
strip_tex('stripF.png',1,True);ST=strip_obj('stripF','stripF.png')
NAME='o';OFF=10000;exec(open('~/w/g7core.py').read())
G.chair.location=(0,.06,0);G.chair.rotation_euler=(0,0,.06);G.mh.rotation_euler=(0,.35,0);G.hh.rotation_euler=(0,9.03/12*2*math.pi,0)
for o in G.sheets:o.hide_render=True
# where the hero shot sees it, her body hides nobody
def office(t):
    FXL.clear();BURN(1);DA.show(False);BO.show(True);FN.show(True)
    FN.put(0,.06,sit=True,lean=5+.6*math.sin(t*1.5),look=(20,10+LK(t)));FN.fold();FN.done(t,'s13_09',2.36);burning(t,1,.8);mcig(0,L=.07,ash=.6,off=(.012,0),sp=.25)
    rd=1-ss(.55,1.0,t)+ss(4.0,4.4,t)*.0;BO.put(.98,-.40,-68,look=(4+4*(1-rd),8+20*rd),lean=2)
    c=Vector((.60,-.60,1.22-.03*(1-rd)));n=Vector((.92,.32,.62)).normalized();up=(Vector((0,0,1))-n*n.z).normalized();rt=up.cross(n)
    for k,g in(('l',1),('r',-1)):BO.hold(k,c+rt*(.092*g*SG_)-up*.012,d=tuple(up*.5-rt*.45*g*SG_-n*.45),curl=30,thumb=16,pole=(g,.4,-.8))
    ST.matrix_world=Matrix.Translation(c)@Matrix((rt,up,n)).transposed().to_4x4()
    BO.apply(talkface('s13_08',t,.35,.4,browDown=.12*(1-rd),browInnerUp=.12));cam((-.55+.05*t,-2.05+.03*t,1.42),(.40,-.25,1.30),39,focus=(.55,-.40,1.4),fs=4,t=t)
LK=lambda t:4*ss(1.9,2.3,t);SG_=-1
begin([('office',4.2,office)]);tests()
