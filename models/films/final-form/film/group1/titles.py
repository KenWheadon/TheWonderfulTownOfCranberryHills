exec(open('~/w/base1.py').read())
from eel import Eel
import cast2 as c2;from bear import Bucket,fried
def isgrp(f):
    n0=set(bpy.context.scene.objects);r=f();return r,[o for o in bpy.context.scene.objects if o not in n0]
W_=os.environ.get('WHO','').split(',') if os.environ.get('WHO') else None
want=lambda n:W_ is None or n in W_
EE=Eel() if want('t_eel') else None;BK=Bucket() if want('t_puddle') else None;CK=c2.Clerk() if want('t_clerk') else None;NO=c2.Notary() if want('t_notary') else None;AN=c2.Anchor() if want('t_anchor') else None;SW=c2.SewerMan(length=5.2) if want('t_sewer') else None;GN=c2.Gnome(1) if want('t_gnome') else None
ALL=[a for a in(EE,BK,CK,NO,AN,SW,GN) if a]
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
# ---- photo booth: a height chart on a pale wall
im=Image.new('RGB',(2400,1500),(150,160,160));d=ImageDraw.Draw(im);S=500   # 500 px per metre, 4.8 x 3 m
for i in range(0,99):
    z=i*.0254;y=1500-z*S*1.0
    L=2400 if i%12==0 else 0
    if i%12==0:d.rectangle((0,y-2,2400,y+2),fill=(70,78,80));[d.text((x,y-26),f"{i//12}'0\"",font=font(38),fill=(70,78,80),anchor='mm') for x in range(120,2400,360)]
    elif i%6==0:d.rectangle((0,y-1,2400,y+1),fill=(112,122,122))
im=im.filter(ImageFilter.GaussianBlur(.6));im.save(TX+'chart.png')
quad('chart',[(-2.4,.62,0),(2.4,.62,0),(2.4,.62,3),(-2.4,.62,3)],mat('chart',TX+'chart.png',rough=.75));quad('bf',[(-4,-4,0),(4,-4,0),(4,.62,0),(-4,.62,0)],mat('bfl',color=(.16,.155,.15),rough=.5))
light('k','AREA',(-1.5,-2.2,2.5),(.6,.8,-.42),70,(1,.90,.78),size=.9);light('f','AREA',(1.8,-2.4,1.5),(-.6,.8,.02),22,(.84,.92,1),size=1.4);light('t','AREA',(0,-.2,2.95),(0,.2,-1),20,(1,.93,.84),size=1.6)
FLS=light('flash','AREA',(.12,-2.5,1.75),(-.03,1,-.05),0,(1,1,1),size=.16)
FT=22/24
def st(t,who):
    FXL.clear();BURN(1);[c.off() for c in CG];FN.show(who is FN)
    for l in FL_:l.data.energy=0;l.hide_render=True
    for a in ALL:a.show(a is who)
    FLS.data.energy=170 if t>=FT-.5/24 else 0
def cm(t,z,h,x=0,fs=8,y=-2.4):cam((x,y,z+.02),(x,0,z),abs(y)*20.25/h,focus=(x,-.05,z),fs=fs,t=0)
fl=lambda t:ss(FT-.09,FT-.01,t)
def t_fin(t):
    st(t,FN);[setattr(l,'hide_render',False) for l in FL_];FN.put(0,0,0,look=(-24,16+1.5*math.sin(t*3)),lean=1);FN.sides();FN.done(t,open=.1*fl(t));burning(t,1,.8);cm(t,1.66,.92)
def t_eel(t):
    st(t,EE);EE.put(0,0,0,z=-EE.floor,lean=1);EE.sides();fried(EE,True);k=fl(t);EE.done(t,yaw=-16+6*k,pitch=-5*k,roll=5*k,lids=[.44+.56*k,.44-.30*k],open=.22*k);cm(t,1.66,.80)
def t_puddle(t):
    st(t,BK);BK.at(0,0,.90,yaw=0,handle=80);BK.lid(None);BK.gum(t,level=.86,look=(0,-2.4,1.5),lid=.5-.3*fl(t),rise=1.,mouth=.25*fl(t),brow=.2);cm(t,1.40,.70)
def t_clerk(t):
    st(t,CK);CK.ribs(True);CK.put(0,0,0,z=.12,look=(0,1));CK.sides();CK.say(None,t,0,seed=.4,mouthSmile=.55*ss(.35,.75,t),browOuterUp=.25*ss(.35,.75,t));cm(t,1.40,.66)
TW=float(os.environ.get('TW','0'))
def t_notary(t):
    st(t,NO);u=ss(.1,.72,t);NO.put(0,0,0,look=(0,2),lean=2);w=6*math.sin(t*9)
    for k,g in(('l',1),('r',-1)):NO.hand(k,Vector((.28*g,-.18,1.05)).lerp(Vector((.085*g,-.42,1.44)),u),d=(-.12*g,-.10,1),tw=TW*g,curl=2+w*(1-u)*.5,pole=(g,.2,-.8))
    NO.noodle(0);NO.say(None,t,0,seed=2.,mouthSmile=.6,browOuterUp=.4);cm(t,1.58,.70)
def t_anchor(t):
    st(t,AN);k=ss(.0,.6,t);AN.put(0,.05,0,z=-AN.floor-.44-.05*fl(t),look=(0,10));AN.report(up=.02);AN.say(None,t,0,seed=2.4,browDown=.3);cm(t,1.42,.72)
def t_sewer(t):
    st(t,SW);s_=.02*math.sin(t*4);SW.put(-1.06,.0,0,z=1.12-SW.floor if 0 else 1.12,look=(0,2),lean=0);SW.arms('side');SW.path([(-1.06,.02,.98),(-.92,.04,.96),(-.68,.05,1.10+s_),(-.40,.04,1.26),(.0,.02,1.34-s_),(.45,.02,1.30),(.85,.03,1.36+s_),(1.08,.02,1.40),(1.24,.0,1.40+.03*math.sin(t*11))]);SW.apply(talkface(None,t,0,1.2,browDown=.6,mouthFrown=.4));cam((0,-3.4,1.50),(0,0,1.46),44,focus=(0,-.05,1.4),fs=9,t=0)
def t_gnome(t):
    st(t,GN);GN.put(0,0,0,z=1.02);GN.sides();GN.say(None,t,0,seed=.7,jawOpen=.5*fl(t),browDown=.5);cm(t,1.60,.62)
SHOTS=[(n,23/24,f) for n,f in(('t_fin',t_fin),('t_eel',t_eel),('t_puddle',t_puddle),('t_clerk',t_clerk),('t_notary',t_notary),('t_anchor',t_anchor),('t_sewer',t_sewer),('t_gnome',t_gnome))]
edit(SHOTS,6000);main()
