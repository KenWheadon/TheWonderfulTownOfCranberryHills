# Final Form, scene 1: the office. Set, cast and effects anchors come from the fish-on-fire film.
import os,sys;sys.path.insert(0,'~/w')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
_src=open('~/w/s1/foff.py').read().split('# ================= shots')[0]
_src=_src.replace("~/w/base.py","~/w/s1/base.py").replace("ROOF=roof()","ROOF=[]")
_a=_src.index("KIT=Actor(");_b=_src.index("SUN=bpy.data.objects['sun']")
_src=_src[:_a]+"class _K:\n    def show(s,on=True):pass\nKIT=_K();KITO=[]\n"+_src[_b:]
exec(_src)
D=.52
# the door he comes in by, on the right wall, only in the opening shot
_dk=mat('dway',color=(.012,.011,.010),rough=1);_fr=mat('dfrm',color=(.50,.48,.44),rough=.5);_lf=mat('dleaf',color=(.20,.13,.075),rough=.4,coat=.2)
DOOR=[quad('dway',[(4.592,.72,0),(4.592,1.78,0),(4.592,1.78,2.12),(4.592,.72,2.12)],_dk)]+[box('dfr',4.555,4.60,a,b,c,d,_fr) for a,b,c,d in((.64,.72,0,2.20),(1.78,1.86,0,2.20),(.64,1.86,2.12,2.20))]
_l=box('dlf',0,1.02,-.02,.02,0.01,2.10,_lf,.004);_l.location=(4.55,1.80,0);_l.rotation_euler=(0,0,math.radians(118));_k=cyl('dkn',.03,-.05,.05,0,0,G.steel,18);_k.parent=_l;_k.rotation_euler=(math.pi/2,0,0);_k.location=(.94,0,1.0);DOOR+=[_l,_k]
def vis_(L,on):
    for o in L:o.hide_render=not on
def st(t,f=1,**k):
    vis_(DOOR,0)
    start(fire=1,dim=D,tile=True,mins=40,cup=0,**k);G.hh.rotation_euler=(0,(9+40/60)/12*2*math.pi,0);SUN.data.energy=9
    DA.show(True);G.chair2.location=(2.45,.20,0)
def seat(t,g=1,cig=True,**k):
    d=fin(t,**k);d();burning(t,1,g)
    if cig:mcig(L=.07,ash=.6,off=(.012,0),sp=.25)
def nof():
    FN.show(False);FXL.clear()
    for c in CG:c.off()
def boss_(t,**k):
    k.setdefault('arms','clasp');k.setdefault('look',(4,13));boss(t,**k)
def s_est(t):
    st(t);vis_(DOOR,1);w=np.clip((t-.7)/3.5,0,1);x=5.15-4.30*w;ph=x*4.4;sw=math.sin(ph)*(0<w<1);G.chair.location=(-.25,.25,0);G.chair.rotation_euler=(0,0,.5)
    FN.put(x,1.22+.012*abs(math.cos(ph)),-90+40*ss(4.2,4.8,t),look=(8*ss(4.4,5,t),4),lean=2,legs=(17*sw,7));FN.rot('thigh_l',x=-17*sw);FN.sides();FN.done(t);burning(t,1,1);mcig(L=.07,ash=.6,off=(.012,0),sp=.25)
    if x>4.60:FXL.clear()
    if x>4.75:FL_[0].hide_render=FL_[1].hide_render=FL_[2].hide_render=True
    lk=math.degrees(math.atan2(x-1.0,1.6));dave(t,look=(0,12));boss(t,x=1.02,y=-.42,yaw=-20-54*0,arms='clasp',look=(0,6)) if 0 else None
    BO.show(True);BO.put(.98,-.30,150-70*ss(2.4,4.2,t)*0,look=(max(-55,min(55,-lk)),4),lean=1)
    for k,g in(('l',1),('r',-1)):BO.reach(k,(.07*g,-.24,BO.pz+.10),pole=(g,.7,-.3),hand=(-g,-.35,-.1));BO.curl(k,25)
    BO.apply(talkface(None,t,0,.4))
    cam((-1.30+.10*t,-3.05+.04*t,1.52),(.62,0,1.06),26,focus=(.9,.6,1.35),fs=5,t=t)
def bcam(t,p=.03):cam((-.36+p*t*.4,-1.46+p*t,1.50),(.88,-.36,1.45),46,focus=(.93,-.40,1.5),fs=3.2,t=t)
def s_b1(t):
    st(t);seat(t,look=(24,4));dave(t,look=(0,12));boss_(t,say='s1_01',off=1.0,browDown=.15);bcam(t)
def fcam(t,s=1):cam((.62-.02*t,-1.58+.035*t,1.37),(.0,-.10,1.34),44,focus=(0,-.25,1.27),fs=3,t=t)
def s_f1(t):
    st(t);pf=ss(3.0,3.2,t)*(1-ss(3.7,4.0,t));seat(t,look=(22,3),say='s1_02',off=1.05,puff=.7*ss(2.7,3.1,t));gills(.2+2.2*pf,1+pf);dave(t,look=(0,12));fcam(t)
def s_b2(t):
    st(t);seat(t,look=(24,4));dave(t,look=(0,12));boss_(t,x=.96,say='s1_03',off=.45,look=(4,13-5*ss(1.8,2.2,t)),browDown=.12);cam((-.20+.012*t,-1.30+.03*t,1.52),(.90,-.38,1.48),50,focus=(.90,-.42,1.5),fs=3,t=t)
def s_two(t):
    T0=4.2;st(t);seat(t,look=(24,3+8*ss(2.6,3.0,t)*(1-ss(3.4,3.8,t))));dave(t,look=(-30*ss(1.9,2.3,t)*(1-ss(3.6,4,t)),10-6*ss(1.9,2.3,t)),typing=t<1.9);boss_(t,say='s1_03',off=.45-T0,look=(4,13));cam((-.95+.05*t,-2.72+.05*t,1.45),(.42,-.1,1.20),32,focus=(.3,-.25,1.35),fs=4,t=t)
def s_clock(t):
    st(t);seat(t);FN.show(False);FXL.clear();FL_[0].location=(.35,2.9,1.35);BO.show(False);DA.show(False);G.mh.rotation_euler=(0,(40/60+(t>1.1)/60)*2*math.pi,0);cam((.42+.01*t,1.95,1.92),(.65,3.56,2.04),52,focus=(.65,3.5,2.05),fs=4,t=t)
def s_b3(t):
    st(t);seat(t,look=(24,4));dave(t,look=(0,12));boss_(t,x=.90,say='s1_04',off=.75,look=(2,16),browInnerUp=.15);cam((-.12+.012*t,-1.14+.035*t,1.50),(.82,-.38,1.51),54,focus=(.84,-.42,1.52),fs=2.8,t=t)
def s_f2(t):
    st(t);seat(t,look=(22-30*ss(.35,.7,t)*(1-ss(1.15,1.5,t)),3-8*ss(.35,.7,t)*(1-ss(1.15,1.5,t))),say='s1_05',off=1.65,g=.9);dave(t,look=(0,12));cam((.50-.02*t,-1.34+.04*t,1.35),(.0,-.12,1.36),46,focus=(0,-.25,1.27),fs=2.8,t=t)
def s_b4(t):
    st(t);seat(t,look=(24,4-3*ss(2.7,3,t)));dave(t,look=(-32*ss(2.9,3.3,t),8),typing=t<2.9);boss_(t,say='s1_06',off=.7,look=(4+2*ss(.1,.4,t),13),browInnerUp=.3);cam((-.72+.03*t,-2.30+.05*t,1.44),(.46,-.2,1.28),36,focus=(.5,-.35,1.42),fs=4,t=t)
S0,S1=1.35,3.35
def s_ext(t):
    st(t);sp=S0<t<S1;dip=ss(S0+.15,S0+1.2,t)*(1-ss(S1+.25,S1+.75,t));big=ss(S1+.35,S1+1.0,t);seat(t,look=(24-22*ss(S0-.05,S0+.3,t)+20*ss(S1+.9,S1+1.4,t),4),flare=.2*(sp),g=1-.6*dip+.45*big,cig=False);FXL[0][4]['cut']=.80*dip
    a=list(FXL[0]);a[2]=1+.75*big;FXL[0]=tuple(a);BURN(1-.6*dip)
    y_=-.22;rk=ss(.1,1.0,t);DA.put(1.22+.55*(1-rk),y_+.25*(1-rk),-82,look=(0,10),lean=8+2*sp*math.sin(t*50)*.1);o0=Vector((.55*(1-rk),.25*(1-rk),-.18*(1-rk)));noz=Vector((.80,-.26,1.22))+o0;dr=(Vector((0,-.18,1.27))-Vector((.80,-.26,1.22))).normalized();EX.matrix_world=Matrix.Translation(Vector((1.08,-.50,.60))+o0)@Matrix.Rotation(1.45,4,'Z')
    top=EX.matrix_world@Vector((0,-.05,.444));DA.hand('r',top+Vector((.05,.02,.05)),d=(-.75,-.1,-.45),curl=42,pole=(.6,-.6,-.6));DA.hold('l',noz-dr*.05,d=(-.85,.05,.15),curl=40,thumb=24,pole=(.3,.8,-.6))
    for o in EXA:o.hide_render=False
    NZ.matrix_world=Matrix.Translation(noz-dr*.11)@dr.to_track_quat('Z','Y').to_matrix().to_4x4();b=hs.bezier_points;p0=EX.matrix_world@Vector((0,.025,.41));p1=noz-dr*.11
    for pt,co,h1,h2 in((b[0],p0,p0-Vector((-.15,0,0)),p0+Vector((-.17,0,.02))),(b[1],p1,p1-dr*.16-Vector((0,0,.05)),p1+dr*.05)):pt.co=co;pt.handle_left=h1;pt.handle_right=h2
    DA.apply(talkface(None,t,0,1,eyeSquint=.5,mouthPress=.4,browDown=.3));boss(t,x=1.80,y=.42,yaw=-60,look=(2,10),arms='clasp')
    if sp:fx('ext',noz+dr*.02,1,dr)
    cam((.06+.03*t,-2.80+.04*t,1.47),(.52,-.15,1.26),32,focus=(.2,-.25,1.3),fs=4,t=t)
def s_f3(t):
    st(t);seat(t,g=1.45,look=(25,3-2*ss(1.8,2.1,t)),say='s1_07',off=.95,cig=False);a=list(FXL[0]);a[2]=1.75;FXL[0]=tuple(a);DA.show(False);cam((.66-.02*t,-1.66+.03*t,1.38),(.0,-.10,1.37),42,focus=(0,-.25,1.27),fs=3,t=t)
def s_d(t):
    st(t);seat(t,g=1.3);nof();DA.put(1.22,-.22,-60,look=(-10+5*ss(.7,1,t),6+16*ss(1.0,1.5,t)),lean=2+2*ss(1,1.5,t));DA.sides();DA.apply(talkface(None,t,0,1,browInnerUp=.7,mouthFrown=.2));boss(t,x=1.75,y=.45,yaw=-60,look=(2,8),arms='clasp');fx('haze',(.75,-.35,1.15),.8,(1,.1,.2));cam((.36+.02*t,-1.42,1.60),(1.22,-.15,1.56),50,focus=(1.12,-.32,1.6),fs=2.8,t=t)
def s_push(t):
    st(t);seat(t,g=1.4,look=(-10,3),cig=False);a=list(FXL[0]);a[2]=1.6;FXL[0]=tuple(a);DA.show(False);u=ss(0,2.5,t)**1.2;S=Vector((.215,-.02,1.17));e=Vector((.60,-1.50,1.36)).lerp(S+Vector((.10,-.36,.07)),u);cam(e,Vector((.02,-.1,1.32)).lerp(S+Vector((.01,0,.12)),u),44,focus=S,fs=4,t=t)
SHOTS=[('est',5.0,s_est),('b1',3.3,s_b1),('f1',4.1,s_f1),('b2',4.2,s_b2),('two',4.0,s_two),('clock',1.9,s_clock),('b3',2.9,s_b3),('f2',3.9,s_f2),('b4',3.6,s_b4),('ext',5.1,s_ext),('f3',3.1,s_f3),('d',1.7,s_d),('push',2.5,s_push)]
if 0:'lines'
AT_=dict(b1=[('s1_01',1.0)],f1=[('s1_02',1.05)],b2=[('s1_03',.45)],b3=[('s1_04',.75)],f2=[('s1_05',1.65)],b4=[('s1_06',.7)],f3=[('s1_07',.95)])
exec(open('~/w/gfilm.py').read())
