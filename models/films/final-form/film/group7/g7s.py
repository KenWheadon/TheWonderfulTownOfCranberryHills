# the Bureau steps: scene 12 (Box 1) and the two steps moments of scene 13
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cast import *
WANT=set((os.environ.get('WHO') or 'FN,EE').split(','))
exec(open('~/w/g7strip.py').read())
try:
    import bureau;KITSET=True
except ImportError:KITSET=False
s_=bpy.context.scene
H0=1.2
def W(x,y,z=0):return Vector((120+x,y,H0+z))       # landing local -> world, z above the landing
if KITSET:
    from bureau import *;from bureau import OFF as BOFF;use_steps()
else:
    w=bpy.data.worlds.new('w');s_.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.46,.55,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
    mb=noise_mat('marb',(.50,.47,.42),(.60,.57,.51),2.2,.35,.03);st_=noise_mat('road',(.12,.12,.12),(.16,.155,.15),30,.9,.4);dk=mat('dkd',color=(.10,.06,.035),rough=.45)
    box('land',112,128,1,8,.0,H0,mb);[box('st',115,125,-1.6+i*.33,1.0,0,H0-(7-i)*.15,mb,.01) for i in range(8)];box('pav',100,140,-3,-1.6+.0,-.1,.0,mb);box('rd',95,145,-14,-3,-.2,-.05,st_)
    for x0,x1 in((112,118.6),(121.4,128)):box('fac',x0,x1,4,4.5,H0,9,mb)
    box('lint',118.6,121.4,4,4.5,H0+3.2,9,mb)
    for g in(-1,1):box('door',120+g*1.4-.05,120+g*1.4+.05,4.3,5.6,H0,H0+3.1,dk)
    box('back',112,128,8,8.2,H0,9,noise_mat('bk',(.25,.23,.20),(.30,.27,.23),2,.8,.05))
    def L(n,t,loc,dr,en,col,**k):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
        for a,b in k.items():setattr(l.data,a,b)
        sc().objects.link(l);l.visible_camera=False;return l
    L('sun','SUN',(0,0,5),(.80,.62,-.36),5.5,(1,.70,.42),angle=.02)
SETOB=set(s_.objects)
# people, only those the shots need
FN=Fin();exec(open('~/w/burn.py').read())
G=Set();G.steel=mat('steel',color=(.45,.45,.46),rough=.35,metal=1);G.dark=mat('dark',color=(.03,.03,.033),rough=.45)
if 'EE' in WANT:
    from eel import Eel;EE=Eel();
if 'DA' in WANT:DA=people_dave()if 0 else Actor('dave',dict(gender=1,age=.56,muscle=.4,weight=.68,race=dict(caucasian=.3,african=0,asian=.7)),face=dict(headWidth=.2),items={'male_casualsuit02':dict(rough=.85,tex=grayt('male_casualsuit02.jpg',(1.02,.97,.88)) if not os.environ.get('NOTEX') else TX+'male_casualsuit02.jpg.png'),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow001':dict(tint=(.4,.35,.3)),'teeth_front':{},'tongue01':{},'short02':dict(tint=(.35,.3,.28),rough=.5),'shoes01':dict(rough=.4)},skin='skin_young_asian_male.jpg').init()
if WANT&{'CR'}:
    import crew as crw;CR=crw.crew();HOSE=crw.Hose();CR_ALL=list(CR.values())
if 'EN' in WANT:import crew as crw;ENG=crw.Engine()
if WANT&{'SM','CL','NO','GN','KID','SHOE'}:import cast2 as c2
if 'SM' in WANT:SM=c2.SewerMan(9.5)
if 'GN' in WANT:GN=c2.Gnomes(26)
if 'CL' in WANT:CLK=c2.Clerk()
if 'NO' in WANT:NOT=c2.Notary();STM=c2.Stamp()
if 'KID' in WANT:
    from crab import Crab;KIDC=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36));bwm=mat('bow',color=(.52,.30,.28),rough=.6);BOW=[]
    def bl_(L):bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(bwm);BOW.append((o,L))
    bl_(Matrix.Translation((0,-.06,.97))@Matrix.Diagonal((.035,.03,.035,1)))
    for g in(1,-1):bl_(Matrix.Translation((g*.085,-.06,.985))@Matrix.Rotation(g*-.35,4,'Y')@Matrix.Diagonal((.075,.03,.052,1)))
if 'SHOE' in WANT:SHOE2=c2.sewer_shoe();SHOE3=c2.sewer_shoe()
import bear;TG=bear.Tongs()
if 'EE' in WANT:EJ=bear.EelJaws(EE)
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
# the plinth beside the steps that everybody works on
PX,PY,PZ=0.,1.42,.94;pm_=noise_mat('plin',(.52,.49,.44),(.62,.59,.53),3,.35,.03) if not KITSET else bureau.M('smarble')
PL=[box('pl',120+PX-.36,120+PX+.36,PY-.23,PY+.23,H0+PZ-.07,H0+PZ,pm_,.008),box('pl',120+PX-.30,120+PX+.30,PY-.18,PY+.18,H0+.08,H0+PZ-.07,pm_,.004),box('pl',120+PX-.36,120+PX+.36,PY-.23,PY+.23,H0,H0+.10,pm_,.008)]
ST=strip()
tear=mat('tear',color=(.62,.70,.74),rough=.03,coat=1);tear.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.6
def drop_():
    v=[];n=14
    for j in range(9):
        a=math.pi*j/8;r=.0062*math.sin(a)*(1 if j>3 else .55+.15*j);z=.0085*math.cos(a)*(1.5 if j<4 else 1)
        v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    return newm('tear',np.array(v),gridf(9,n,True),tear)
TEAR=drop_();WETO=blob('wet',mat('wetm',color=(.40,.38,.33),rough=.08,coat=1),9,.011)
PNS=[Pen(c) for c in((.015,.05,.22),(.03,.03,.035),(.30,.02,.015))]
# Dave's carton of pens
BXM=noise_mat('carton',(.36,.24,.13),(.42,.29,.16),20,.9,.1);BXE=bpy.data.objects.new('bx',None);sc().objects.link(BXE);BXO=[box('bx',*q,BXM,.002) for q in((-.15,.15,-.105,-.10,0,.13),(-.15,.15,.10,.105,0,.13),(-.15,-.145,-.10,.10,0,.13),(.145,.15,-.10,.10,0,.13),(-.15,.15,-.10,.10,0,.004))];rp=random.Random(3)
for i in range(46):
    for q in(PNS[i%3].lo,PNS[i%3].hi):o=bpy.data.objects.new('bp',q.data);sc().objects.link(o);BXO.append(o);o['i']=i
    x,y=rp.uniform(-.12,.12),rp.uniform(-.075,.075)
    for o in BXO[-2:]:o.matrix_basis=Matrix.Translation((x,y,.02+rp.uniform(0,.03)))@Vector((rp.uniform(-.4,.4),rp.uniform(-.3,.3),1)).to_track_quat('Z','Y').to_matrix().to_4x4()
for o in BXO:o.parent=BXE;o.hide_render=False
NAME='s';OFF=0;exec(open('~/w/g7core.py').read())
PEOPLE=[o for o in s_.objects if o not in SETOB and o.type in('MESH','CURVE') and o not in PL]
exec(open('~/w/g7help.py').read())
exec(open('~/w/g7shots.py').read())
tests()
