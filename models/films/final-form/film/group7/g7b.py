# bathroom: the anchor hears the water, stands up for the first time and brushes off his suit
import os,sys;sys.path[:0]=['~/w']
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cast import *
sys.path.append(os.path.expanduser('~/w'));import bath
COL=bpy.context.scene.collection;bath.textures();RM=bath.room(COL);bath.set_curtain(RM['curtain'],.03,1.42);DK,SHEETS=bath.desk(COL);DX,DY=2.72,2.35;DK.location=(DX,DY,0)
import cast2 as c2;AN=c2.Anchor()
BM=bath.beanmeshes();BEAN=bpy.data.objects.new('bean',BM[1]);COL.objects.link(BEAN);BEAN.scale=(1.25,)*3
class NoFin:pass
FN=NoFin();FN.fh=NoFin();FXL=[]
def fx(kind,p,s=1,d=None,**k):FXL.append((kind,Vector(p),s,None if d is None else Vector(d),k))
def al(loc,at,e,sz,col):
    l=bpy.data.objects.new('kf',bpy.data.lights.new('kf','AREA'));COL.objects.link(l);l.data.energy=e;l.data.size=sz;l.data.color=col;l.location=loc;l.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();l.visible_camera=l.visible_glossy=False
al((1.5,.6,2.0),(DX,DY+.4,1.45),46,.5,(1,.76,.50));al((3.9,.9,1.5),(DX,DY+.4,1.4),14,.7,(.85,.92,1))
NAME='b';OFF=20000;exec(open('~/w/g7core.py').read())
def bathr(t):
    FXL.clear();k=ss(.95,1.85,t);z=(.575-AN.pz)*(1-k)-AN.floor*k;br=ss(1.95,2.15,t)*(1-ss(2.75,3.0,t));ph=t*11
    hear=ss(.35,.65,t)*(1-ss(1.0,1.5,t));AN.put(DX+.02,DY+.42,0,z=z,lean=4+16*math.sin(math.pi*k)*(k<1),look=(-34*hear-5*br,6+16*br-3*hear),legs=(-84*(1-k),82*(1-k)))
    for q,g in(('l',1),('r',-1)):
        desk=Vector((DX+.17*g,DY+.05,.80));A_=AN.arm.matrix_world
        side=A_@Vector((.30*g,-.05,AN.pz-.04));p=desk.lerp(side,ss(1.2,1.9,t))
        if q=='r':p=p.lerp(A_@Vector((.06+.03*math.sin(ph),-.215,AN.pz+.33+.045*math.sin(ph))),br)
        p+=Vector((0,0,.0));AN.hand(q,p,d=(-.5*g,-1,-.1) if k<.5 else ((.9,-.2,.25) if q=='r' and br>.5 else (.05*g,-.2,-1)),curl=16)
    AN.holds(None);AN.mic.put(Vector((DX-.40,DY+.12,.80)),(1,.15,.02),20);AN.apply(talkface('s13_03',t,3.05,.2,browInnerUp=.35*hear));sp=AN.arm.matrix_world@Matrix.Translation(AN.pos('spine_03'))@AN.glob('spine_03').to_4x4()@Matrix.Translation(-AN.head['spine_03'])
    BEAN.matrix_world=sp@Matrix.Translation(BP)@Matrix.Rotation(.5,4,'Y')@Matrix.Scale(1.25,4)
    fx('haze',(.95,2.45,2.02),6,(.35,0,1));fx('haze',(1.40,2.4,1.9),5,(.6,0,.7));fx('haze',(1.42,2.3,1.0),2.5,(.6,0,.6))
    cam((2.12+.03*t,-1.75+.05*t,1.40+.10*k),(2.02,2.6,1.23+.20*k),44,focus=(DX,DY+.4,1.3),fs=4,t=t)
def chest():
    o=AN.objs['male_elegantsuit01'];z=AN.head['spine_03'].z+.055;v=[q.co for q in o.data.vertices if abs(q.co.x)<.02 and abs(q.co.z-z)<.03];return Vector((.004,min(c.y for c in v)-.008,z))
BP=chest()
begin([('bath',4.6,bathr)]);tests()
