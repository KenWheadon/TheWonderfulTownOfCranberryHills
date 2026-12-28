import sys;sys.path.insert(0,'~/w/s')
import bpy,random;bpy.ops.wm.read_factory_settings(use_empty=True)
from crab import *;from gummy import Gummies;from mathutils import Vector,Matrix;from PIL import Image,ImageDraw,ImageFont
SC=bpy.context.scene;R=random.Random(5);link=SC.collection.objects.link
LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def P(n,c,**k):return mat_plain(n,c,**k)
def noisy(n,c1,c2,sc,rough=.7,stretch=(1,1,1),bump=.2):
    m=P(n,c1,rough=rough);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=4;r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.38;e[1].position=.64;e[0].color=(*c1,1);e[1].color=(*c2,1)
    L(t.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],x.inputs[0]);L(x.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    if bump:q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01;L(x.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal'])
    return m
def emis(n,c,e):m=P(n,c);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e;return m
def mesh(n,v,f,m,smooth=False,uv=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f])
    if smooth:me.shade_smooth()
    if uv is not None:me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    me.materials.append(m);o=bpy.data.objects.new(n,me);link(o);return o
def box(n,x0,x1,y0,y1,z0,z1,m,bev=.006):
    o=mesh(n,[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def lathe(n,pr,m,at=(0,0,0),k=36):
    v=[(r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),z) for r,z in pr for a in range(k)];o=mesh(n,v,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(pr)-1) for j in range(k)],m,True);o.location=at;return o
def ball(n,m,r=1,at=(0,0,0),k=24):a=np.linspace(-math.pi/2,math.pi/2,k//2+1);return lathe(n,[(r*math.cos(q)+1e-5,r*math.sin(q)) for q in a],m,at,k)
def pic(n,text,w,h,fg,bg,sub=None,size=.5):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);ls=text.split('\n');fs=int(h*size/len(ls));f=ImageFont.truetype(LB,fs)
    while max(d.textlength(l,font=f) for l in ls)>w*.86:fs-=2;f=ImageFont.truetype(LB,fs)
    for i,l in enumerate(ls):d.text((w/2,h/2+(i-(len(ls)-1)/2)*fs*1.18),l,font=f,fill=fg,anchor='mm')
    m=P(n,(1,1,1),rough=.8);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=img_from(n,np.asarray(im)[::-1]/255.);m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def sign(n,m,x,z,w,h,y,fr=None):
    """hangs on a wall facing -Y"""
    o=mesh(n,[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
    if fr:box(n+'f',x-w/2-.03,x+w/2+.03,y+.004,y+.03,z-h/2-.03,z+h/2+.03,fr)
    return o
def lamp(p,t,e,sz,c,typ='AREA'):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l',typ));l.data.energy=e;l.data.color=c;l.location=p
    if typ=='AREA':l.data.size=sz
    elif typ=='POINT':l.data.shadow_soft_size=sz
    l.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();link(l);l.visible_camera=False;return l
# ================= kitchen
KI=set(bpy.data.objects)
wall=noisy('wall',(.44,.41,.35),(.48,.45,.39),3,.9,bump=.05);skirt=P('skirt',(.55,.52,.47),rough=.5);wood=noisy('wood',(.20,.115,.06),(.30,.18,.10),3,.38,(1,9,9),.08);cab=noisy('cab',(.36,.37,.32),(.40,.41,.36),2,.5,bump=0);dark=P('dark',(.05,.045,.04),rough=.8);white=P('white',(.62,.62,.60),rough=.35,coat=.4);steel=P('steel',(.5,.5,.5),rough=.3,metal=1)
X0,X1,Y0,Y1,H=-3.4,3.4,-3.7,2.5,2.6
fl=mesh('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],[(0,1,2,3)],None if 0 else noisy('lino',(.33,.29,.24),(.38,.34,.28),5,.45,bump=0))
fm=fl.data.materials[0];nt=fm.node_tree;ck=nt.nodes.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=2.2;ck.inputs[1].default_value=(.36,.32,.26,1);ck.inputs[2].default_value=(.22,.20,.17,1);tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],ck.inputs[0]);nt.links.new(ck.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
mesh('ceil',[(X0,Y0,H),(X1,Y0,H),(X1,Y1,H),(X0,Y1,H)],[(3,2,1,0)],skirt)
for a in(((X0,Y0),(X0,Y1)),((X1,Y1),(X1,Y0)),((X1,Y0),(X0,Y0))):mesh('w',[(*a[0],0),(*a[1],0),(*a[1],H),(*a[0],H)],[(0,1,2,3)],wall)
W0,W1,WZ0,WZ1=-2.75,-1.25,.95,2.05
for x0,x1,z0,z1 in((X0,W0,0,H),(W1,X1,0,H),(W0,W1,0,WZ0),(W0,W1,WZ1,H)):box('wb',x0,x1,Y1,Y1+.12,z0,z1,wall,0)
for x in(W0,(W0+W1)/2-.02,W1-.04):box('wf',x,x+.04,Y1+.02,Y1+.08,WZ0,WZ1,white)
for z in(WZ0,WZ1-.04):box('wf',W0,W1,Y1+.021,Y1+.079,z,z+.04,white)
box('sill',W0-.08,W1+.08,Y1-.12,Y1+.02,WZ0-.04,WZ0,white);box('sk',X0,X1,Y1-.02,Y1,0,.1,skirt)
SKY=mesh('sky',[(-7,7,-1),(3,7,-1),(3,7,5),(-7,7,5)],[(0,1,2,3)],emis('skym',(.95,.72,.48),2.2));SKY.visible_shadow=False
cur=noisy('cur',(.42,.33,.27),(.47,.38,.31),6,.9)
for a,b in((W0-.22,W0+.16),(W1-.16,W1+.22)):
    n=50;u=np.linspace(0,1,n);v=[(a+(b-a)*q,Y1-.09+.028*math.sin(q*34),z) for z in(.75,2.2) for q in u];mesh('curtain',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],cur,True)
box('rod',W0-.3,W1+.3,Y1-.10,Y1-.08,2.2,2.22,steel)
box('cbase',-.95,1.75,1.95,Y1,.08,.80,cab);box('ctop',-.98,1.78,1.90,Y1,.80,.84,wood)
for i in range(4):
    x=-.93+.67*i;box('cd',x,x+.64,1.93,1.95,.12,.76,cab,.008);box('kn',x+.52,x+.60,1.905,1.93,.66,.68,steel,.004)
# upper cupboards standing open and bare
uz0,uz1=1.42,2.12
box('ub',-.75,1.6,2.46,2.49,uz0,uz1,dark)
for z in(uz0,(uz0+uz1)/2,uz1):box('us',-.75,1.6,2.16,2.48,z-.012,z+.012,cab)
for x in(-.75,.035,.82,1.6):box('uv',x-.012,x+.012,2.16,2.48,uz0,uz1,cab)
for x,g in((-.75,-1),(.035,-1),(.82,1),(1.6,1)):o=box('ud',-.0,.76,-.012,.012,0,uz1-uz0,cab,.006);o.location=(x,2.15,uz0);o.rotation_euler=(0,0,math.radians(-104 if g<0 else -76))
web=P('web',(.6,.6,.6),rough=.9)
sign('crossstitch',pic('cs','LIVE\nLAUGH\nCLAW',400,460,(120,60,45),(214,204,184),size=.62),-3.0+5.35+.3,2.1,.42,.48,Y1-.035,wood)
# fridge, camera can sit in it
FX0,FX1,FY=2.0,2.95,1.72
fr=P('fr',(.60,.59,.54),rough=.3,coat=.5);fi=P('fi',(.72,.75,.76),rough=.35)
for a in((FX0,FX0+.05,FY,Y1,0,1.72),(FX1-.05,FX1,FY,Y1,0,1.72),(FX0,FX1,FY,Y1,1.66,1.72),(FX0,FX1,FY,Y1,0,.22)):box('fg',*a,fr)
FBK=box('fb',FX0,FX1,Y1-.06,Y1-.01,0,1.7,fi)
FSH=[box('fs',FX0+.05,FX1-.05,FY+.06,Y1-.06,z,z+.012,fi,.003) for z in(.50,1.28)]
SODA=mesh('soda',[(x,y,z) for z in(0,.17) for x,y in((-.055,-.03),(.055,-.03),(.055,.03),(-.055,.03))],[(0,1,5,4),(2,3,7,6),(4,5,6,7),(1,2,6,5),(3,0,4,7)],pic('sd','BAKING\nSODA',300,460,(235,225,205),(150,70,40),size=.4),uv=[(0,0),(1,0),(1,1),(0,1)]*2+[(0,0)]*12);SODA.location=(2.24,2.02,.512);SODA.rotation_euler=(0,0,math.pi+.35)
FD=box('fd',-(FX1-FX0),0,-.07,0,.05,1.72,fr,.015);FD.location=(FX1,FY,0);h_=box('fh',-.90,-.86,-.12,-.07,.8,1.25,steel,.01);h_.parent=FD
FL=lamp((2.47,2.25,1.62),(2.42,.8,.8),5,.45,(.88,.95,1))
# table, plates, lamp
TZ=.50;box('tt',-1.2,1.2,-.42,.42,TZ-.045,TZ,wood,.012)
for x in(-1.1,1.1):
    for y in(-.33,.33):box('tl',x-.035,x+.035,y-.035,y+.035,0,TZ-.04,wood)
PL=[]
pl=[(0,.006),(.07,.006),(.085,.012),(.135,.026),(.137,.030),(.085,.018),(.0,.012)];bw=[(0,.005),(.045,.005),(.085,.05),(.09,.075),(.083,.075),(.075,.045),(0,.014)]
for x,y,k in((-.62,.22,pl),(.42,.24,bw),(-.95,-.08,pl),(.92,-.05,pl)):PL.append(lathe('plate',k[::-1],white,(x,y,TZ)))
def fork(x,y,a):
    o=box('fk',-.006,.006,-.09,.05,0,.004,steel,.001);o.location=(x,y,TZ+.002);o.rotation_euler=(0,0,a)
    for i in(-1,0,1):q=box('fkt',i*.008-.002,i*.008+.002,.05,.09,0,.004,steel,0);q.parent=o
fork(-.42,.2,.1);fork(-.80,-.2,1.4);fork(.76,-.2,-1.5)
for x,c in((.0,(.42,.40,.36)),(.09,(.10,.09,.08))):lathe('shk',[(0,0),(.022,0),(.024,.05),(.017,.075),(.0,.082)][::-1],P('sk%g'%x,c,rough=.3),(x,.02,TZ))
STL=lathe('stool',[(0,.40),(.20,.40),(.21,.385),(.20,.37),(.05,.36),(.05,.03),(.17,.02),(.17,0)],wood,(.50,.98,0))
shade=P('shade',(.36,.26,.17),rough=.7);lathe('pend',[(.05,1.98),(.27,1.78),(.262,1.78),(.045,1.97)],shade,(0,.1,0));box('cord',-.004,.004,.096,.104,1.97,H,dark,0);ball('bulb',emis('blb',(1,.8,.5),6),.045,(0,.1,1.83))
SUN=lamp((-6,9,5.2),(0,0,0),9,0,(1,.74,.46),'SUN');SUN.data.angle=.03;SUN.rotation_euler=Vector((.50,-1,-.42)).to_track_quat('-Z','Y').to_euler()
KL=[lamp((-2.0,2.35,1.6),(0,-.5,.5),70,1.2,(1,.82,.62)),lamp((-1.2,-3.3,2.3),(.3,.4,.7),165,1.8,(1,.91,.80)),lamp((3.1,-2.2,2.2),(0,.3,.7),45,1.2,(.72,.82,1)),lamp((0,.1,1.74),(0,.1,0),14,.3,(1,.78,.5))]
KS=[o for o in bpy.data.objects if o not in KI]
# ================= back room, centred on x=20
BI=set(bpy.data.objects);C=20.;BX0,BX1,BY0,BY1,BH=C-2.7,C+2.7,-3.6,2.3,2.5;D0,D1,DH=C-.78,C+.78,1.72
bw_=noisy('bwall',(.20,.19,.20),(.27,.25,.25),2.2,.95,bump=.15);bf=noisy('bfloor',(.17,.13,.10),(.24,.18,.135),2.5,.5,(1,7,1),.1)
mesh('bfl',[(BX0,BY0,0),(BX1,BY0,0),(BX1,BY1+3,0),(BX0,BY1+3,0)],[(0,1,2,3)],bf);mesh('bce',[(BX0,BY0,BH),(BX1,BY0,BH),(BX1,BY1,BH),(BX0,BY1,BH)],[(3,2,1,0)],bw_)
for a in(((BX0,BY0),(BX0,BY1)),((BX1,BY1),(BX1,BY0)),((BX1,BY0),(BX0,BY0))):mesh('w',[(*a[0],0),(*a[1],0),(*a[1],BH),(*a[0],BH)],[(0,1,2,3)],bw_)
for x0,x1,z0,z1 in((BX0,D0,0,BH),(D1,BX1,0,BH),(D0,D1,DH,BH)):box('bb',x0,x1,BY1,BY1+.12,z0,z1,bw_,0)
for a in((D0-.07,D0+.015,0,DH+.07),(D1-.015,D1+.07,0,DH+.07),(D0,D1,DH-.015,DH+.07)):box('fr',a[0],a[1],BY1-.03,BY1+.13,a[2],a[3],skirt)
HALL=mesh('hall',[(C-3,BY1+2.6,0),(C+3,BY1+2.6,0),(C+3,BY1+2.6,2.5),(C-3,BY1+2.6,2.5)],[(0,1,2,3)],emis('hm',(.62,.46,.30),.55));mesh('hallc',[(C-3,BY1+.12,2.5),(C+3,BY1+.12,2.5),(C+3,BY1+2.6,2.5),(C-3,BY1+2.6,2.5)],[(3,2,1,0)],wall)
sign('bless',pic('bl','BLESS THIS HOLE',620,170,(90,50,40),(206,192,168),size=.5),C-.62,1.62,.62,.17,BY1+2.58,wood)
box('hsk',C-3,C+3,BY1+2.57,BY1+2.6,0,.12,skirt)
for x in(C-2.2,C+2.2):mesh('hs',[(x,BY1+.12,0),(x,BY1+2.6,0),(x,BY1+2.6,2.5),(x,BY1+.12,2.5)],[(0,1,2,3)],wall)
DOOR=box('door',0,D1-D0,0,.045,.01,DH,cab,.006);DOOR.location=(D0,BY1+.05,0);q=ball('knob',steel,.035,(D1-D0-.1,-.05,.75));q.parent=DOOR
sign('nothing',pic('nt','NOTHING\nIN HERE',560,330,(40,35,32),(196,178,140),size=.66),C+1.65,2.05,.62,.37,BY1-.02)
GUM=Gummies(vox=.075)
for m_ in GUM.mats.values():   # thousands on screen: a coated, faintly glowing solid instead of true scattering
    I=m_.node_tree.nodes['Principled BSDF'].inputs;I['Subsurface Weight'].default_value=0;I['Transmission Weight'].default_value=0;I['Emission Strength'].default_value=.16
MD=[(C-1.85,.95,1.25,1.25),(C-2.1,-1.0,.95,1.15),(C+1.95,.9,1.45,1.30),(C+2.0,-1.15,1.0,1.1),(C-1.9,-2.7,.55,.9),(C+1.95,-2.75,.5,.85)]
def hoard_h(x,y):
    h=0*x
    for a,b,q,r in MD:d=np.hypot(x-a,y-b)/r;h=np.maximum(h,q*np.clip(1-d,0,1)**.9+.0*d)
    return h*(1+.06*np.sin(x*9+y*5)+.05*np.sin(y*11-x*4))
g=84;gx,gy=np.meshgrid(np.linspace(BX0,BX1,g),np.linspace(BY0,BY1,g));gh=hoard_h(gx,gy)-.045;under=P('under',(.30,.05,.02),rough=.4,coat=.3)
HU=mesh('hu',np.c_[gx.ravel(),gy.ravel(),gh.ravel()],[(j*g+i,j*g+i+1,(j+1)*g+i+1,(j+1)*g+i) for j in range(g-1) for i in range(g-1)],under,True)
pt=[];sp=.088;y=BY0+.05
KONLY=bool(__import__('os').environ.get('KONLY'))
while y<BY1-.05 and not KONLY:
    x=BX0+.05
    while x<BX1-.05:
        a,b=x+R.uniform(-.035,.035),y+R.uniform(-.035,.035);h=float(hoard_h(np.array(a),np.array(b)))
        if h>.03:
            sl=1+1.4*math.hypot((float(hoard_h(np.array(a+.05),np.array(b)))-h)/.05,(float(hoard_h(np.array(a),np.array(b+.05)))-h)/.05)*.5
            for q in range(1+(R.random()<sl-1)):pt.append((a+R.uniform(-.03,.03)*q,b+R.uniform(-.03,.03)*q,h-.02-.04*q))
        x+=sp
    y+=sp
for i in range(0 if KONLY else 90):
    a,b=C+R.uniform(-1.3,1.3),R.uniform(-3.2,1.9)
    if hoard_h(np.array(a),np.array(b))<.02:pt.append((a,b,.035))
PILE=GUM.pile(pt,.135,seed=3);print('hoard',len(pt))
lathe('bcord',[(.004,2.12),(.004,BH)],dark,(C+.1,-.3,0),6);ball('bbulb',emis('bbl',(1,.78,.45),9),.05,(C+.1,-.3,2.06));BB=bpy.data.materials['bbl'].node_tree.nodes['Principled BSDF']
STR=lathe('string',[(.003,1.42),(.003,2.05)],white,(C-.22,-.32,0),6)
BL=[lamp((C+.1,-.3,1.98),(C,-.3,0),88,.10,(1,.78,.50),'POINT'),lamp((C-.4,-3.3,2.2),(C,.3,.6),48,1.4,(1,.88,.76))]
HLL=lamp((C,BY1+1.6,2.3),(C,BY1-1.5,.2),55,1.0,(1,.78,.52));DRK=lamp((C-2.2,-3.2,2.3),(C,.8,.8),34,1.5,(.35,.5,1))
BS=[o for o in bpy.data.objects if o not in BI]
WD=bpy.data.worlds.new('w');SC.world=WD;WD.use_nodes=True;WB=WD.node_tree.nodes['Background'];WB.inputs[0].default_value=(.55,.55,.62,1)
VIS={o:o.hide_render for o in KS+BS}
def scene_on(k):
    for o in KS:o.hide_render=k!='k'
    for o in BS:o.hide_render=k!='b'
    WB.inputs[1].default_value=.30 if k=='k' else .05
