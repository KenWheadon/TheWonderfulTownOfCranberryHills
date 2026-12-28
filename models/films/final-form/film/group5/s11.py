exec(open('~/w/g5/base5.py').read());SCN='s11'
import bear;from bureau import *
BC=bear.BearCrab();FN.show(False)
EJ=bear.EelJaws(EE);bear._set(EJ.wat,Emission_Strength=.045,Transmission_Weight=.85);bear.fried(EE,True)
exec(open('~/w/g5/fam5.py').read())
use_lobby()
def V(x,y,z=0):return Vector((x,y,z))
FILL=light('g5fill','AREA',(2.6,-8.0,2.6),(-.75,.62,-.42),110,(1,.86,.70),size=1.8);FILL.visible_glossy=False
RIM=light('g5rim','AREA',(-2.6,-3.6,2.4),(.62,-.6,-.42),90,(1,.74,.46),size=1.2);RIM.visible_glossy=False
CX,CY=.10,-4.75                       # his feet; he lies on his back with the head toward the doors (-y)
def reset(sh=True):
    use_lobby();doors(1);shutter(0);shafts(sh);paper(False);serving(4);clock(16,46);ropes(False);EJ.show(False);LINT.at(None);REFL(None);nofam();EE.show(False);BC.show(False)
def lying(t,**k):
    BC.show(True);k.setdefault('lid',max(.35,.35+.65*blink(t,.7)));k.setdefault('l','mould');k.setdefault('r','mould');BC.glow(.22);BC.pose(CX,CY,180,fall=1,on='back',t=t,**k)
lying(0);EYC=BC.eyec.mean(0).tolist();KX,KY=-2.55,-5.2
def family(t,look=None,kid=True,kx=None,mum=0,**k):
    lk=look or (CX,-6.2,.5);crab_(MUM,KX-.55,KY+.75,1.24,yaw=72,look=lk,lid=max(.45,blink(t,.4)),brow=-.3,t=t,mouth=mum);crab_(TEEN,KX-.75,KY-.75,1.02,yaw=96,look=lk,lid=max(.5,blink(t,1.7)),brow=.1,t=t+2)
    if kid:crab_(KID,KX+.25,KY-.05,.66,yaw=84,look=lk,lid=max(.36,blink(t,2.6,2.7)),brow=-.6,t=t+4,**k)
def eeljaw(t,x,y,yaw,arms,lean,wide=0,inner=0,bite=.6,hy_=0,**k):
    k['yaw']=hy_
    EE.show(True);EE.put(x,y,yaw,z=-EE.floor,lean=lean);arms();EJ.pose(t,wide=wide,inner=inner,bite=bite,**k);EE.fh.fl.hide_render=True
# Eel stands on the crab's left side (+x) and bends over his face
EX,EY_=.98,-6.02
def loom(t,k=1,z=0,turn=0,**kw):
    """k 1 bent right over him, 0 upright"""
    def arm():
        EE.sides();M_=EE.arm.matrix_world
        for q,g in(('l',1),('r',-1)):EE.hand(q,lerp(M_@Vector((.31*g,-.05,EE.pz-.04)),M_@Vector((.19*g,-.30,EE.pz-.16)),k),d=M_.to_3x3()@Vector((-.05*g,-.35*k-.1,-1)),curl=20,pole=(g,.6,.1))
    kw.setdefault('head',(.0+.36*k,.27-.13*k,0));kw.setdefault('pitch',44*k);kw.setdefault('lid',.44);eeljaw(t,EX,EY_,-104,kw.pop('arms',None) or arm,4+70*k,hy_=turn,**kw)
# ---- tear and the reflection in the eye
RF=[]
def REFL(k,i=0,p=(0,.0)):
    """tiny standing-over view of the bear in the cornea"""
    if k is None:
        for o in RF:o.hide_render=True
        return
    if not RF:
        rm=emis(mat('rfm',color=(.45,.006,.005),rough=.2,coat=1),(.70,.008,.005),.35)
        for src in(BC.g.ob,BC.mo.ob,BC.ey.e.ob,BC.ey.pu.ob,BC.ey.ld.ob):
            o=bpy.data.objects.new('rf',src.data);sc().objects.link(o);RF.append(o)
            if src is BC.g.ob:o.material_slots[0].link='OBJECT';o.material_slots[0].material=rm
    # his mesh is in world space, lying down: head (-y) goes up in the eye, front (+z) goes out of it
    R0_=EE.fh.R0;S=.0128*k/1.83;xc,yc=CX,CY-.92;M=EE.fh.eyes[i]['F']@Matrix.Translation((p[0],p[1],R0_*1.0))@Matrix.Rotation(-.5,4,'Z')@Matrix(((-S,0,0,S*xc),(0,-S,0,S*yc),(0,0,S*.12,0),(0,0,0,1)))
    for o in RF:o.hide_render=False;o.matrix_world=M
# ---- shots
@shot('jaws',5.0)
def s_jaws(t):
    reset();lying(t,look=tuple(V(.35,-6.2,1.6)),mouth=.0,brow=.5,r=dict(k='mould',add=(0,0,.02*math.sin(t*2))));loom(t,.80+.10*ss(0,5,t),wide=.9,inner=ss(.4,1.7,t),bite=.25+.75*ss(1.5,2.1,t)+.08*math.sin(t*3))
    cam(V(-1.62+.10*t,-7.05,.66),V(.22,-6.05,.98),33,focus=V(.35,-6.2,1.1),fs=5,t=t)
@shot('eatme',6.0)
def s_eatme(t):
    reset();a=ss(.9,1.25,t)*(1-ss(2.2,2.5,t));up=V(.35,-5.6,1.7);lk=lerp(up,V(KX,KY,.7),a);lying(t,look=tuple(lk),head=(-34*a,4*a,0),say='s11_01',off=2.9,brow=.5-.2*a,lid=max(.38+.1*a,blink(t,2.1)))
    c=V(CX,-6.42,.50) if t<0 else Vector(EYC);cam(V(.30,-5.52+.02*t,1.72-.03*t),c+V(.0,.16,-.05),35,focus=c,fs=3.5,t=t)
@shot('kids',2.5)
def s_kids(t):
    reset();family(t,l=dict(q=(.36,-.52,.42)),r=dict(q=(-.36,-.52,.42)));cam(V(KX+2.15-.05*t,KY-.25,.74),V(KX-.25,KY+.03,.70),31,focus=V(KX+.2,KY,.55),fs=4,t=t)
@shot('eye',10.5)
def s_eye(t):
    reset(False);lying(t,look=(.4,-6.2,1.5));k=.90+.06*ss(0,8,t);loom(t,k,wide=.55,lid=.36+.10*ss(2,6,t)-.06*ss(7.6,8.2,t)+.0*t,gaze=(0,2*math.sin(t*.5)));e=EE.fh.eyes[0];F=e['F'];c=F.translation;n=F.to_3x3()@Vector((0,0,1))
    REFL(1.55+.2*ss(0,9,t),0,(.0005*math.sin(t*.7),.0002));up=F.to_3x3()@Vector((0,1,0));side=F.to_3x3()@Vector((1,0,0))
    cam(c+n*(.36-.012*t)+side*.03+up*.01,c-up*.002,68,focus=c+n*.024,fs=9,t=t*.35)
@shot('close',5.0)
def s_close(t):
    reset();lying(t,look=(.4,-6.2,1.6));o=.9*(1-ss(1.25,1.5,t));u=ss(1.9,2.6,t);loom(t,.86-.42*u,wide=o,say='s11_04' if t>2 else None,off=2.65,lid=.44+.56*blink(t,1.2),inner=1-ss(.62,1.05,t),bite=1-ss(.35,.5,t))
    H=EE.fh.H.translation;cam(V(-1.05,-7.05+.03*t,1.12+.15*u),lerp(H,V(.35,-6.1,1.35),.35)+V(-.05,0,-.05),36,focus=H+V(-.2,-.05,0),fs=3.4,t=t)
@shot('walk',5.0)
def s_walk(t):
    reset();lying(t,look=(-.8,-6.0,.6),head=(-16,0,0));w_=ss(0,2.5,t);x=KX+.25+(1.55)*min(1,max(0,t/2.5));pk=ss(2.6,3.0,t)*(1-ss(3.1,3.5,t));up=ss(3.2,3.8,t)
    family(t,kid=False,look=(x,KY,.5));KP=lerp(V(x+.10,KY-.30,.30),V(x+.36,KY-.42,.74),up);d=x-(KX+.25)
    crab_(KID,x,KY-.25,.66,yaw=70,dist=d if t<2.5 else 0,wdir=(math.sin(math.radians(20)),-1),look=(EX-.3,EY_,1.5),lid=max(.4,blink(t,1.3)),mouth=ctalk('s11_05',t,3.55),t=t,r=dict(p=tuple(lerp(KP,V(x-.05,KY-.35,.26),pk)),d=(.45,-.25,.6*up+.1),open=.10),brow=-.5)
    if t>3.15:g=KID.grip('r');LINT.at(Matrix.Translation(Vector(g.tolist())+V(.018,-.010,.028))@Matrix.Rotation(1.1,4,'Z'),.032)
    loom(t,.44-.10*ss(3,4,t),lid=.44+.56*blink(t,.2),turn=-26*ss(1.0,1.8,t),pitch=22+10*up);cam(V(-.95+.03*t,-8.05,1.02),V(-.42,-5.4,.98),21,focus=V(-.3,-5.9,.9),fs=6,t=t)
LP=V(-.18,-5.80,.76)
@shot('lint',2.0)
def s_lint(t):
    reset();x=KX+1.80;crab_(KID,x,KY-.25,.66,yaw=70,look=(.6,EY_,1.5),lid=.4,t=t,r=dict(p=tuple(V(x+.36,KY-.42,.74)),d=(.45,-.25,.7),open=.06+.25*ss(1.45,1.65,t)))
    g=Vector(KID.grip('r').tolist());q=ss(.55,1.25,t);pp=g+V(.004,-.030,.044);p=lerp(g+V(.30,-.10,.12),pp+V(.004,0,.004),q)+V(.10,-.03,.06)*ss(1.6,2.0,t)
    def arm():EE.sides();EE.hold('r',p,d=(-.85,.30,-.42),curl=30,thumb=14,pole=(-.2,-1,-.2))
    eeljaw(t,EX-.62,EY_-.10,-100,arm,22);LINT.at(Matrix.Translation(pp-V(0,0,.013)+V(.10,-.03,.06)*ss(1.6,2.0,t))@Matrix.Rotation(.45,4,'Z'),.032)
    cam(pp+V(.03,-.50+.01*t,.04),pp+V(.004,0,.004),52,focus=pp,fs=4.5,t=t*.5)
@shot('cherry',3.7)
def s_cherry(t):
    reset();e=ss(.15,.75,t);bk=ss(1.05,1.5,t);op=.75*ss(.2,.5,t)*(1-ss(.95,1.15,t));ch=(.10+.09*math.sin(t*13))*(1.15<t<2.3)
    def arm():
        EE.sides();M_=EE.arm.matrix_world;m=M_@Vector((-.03,-.38,EE.pz+.76));a=M_@Vector((-.20,-.40,EE.pz+.40));p=lerp(lerp(a,m,e),a,bk);q=EE.hold('r',p,d=lerp(M_.to_3x3()@Vector((.35,-.25,.8)),M_.to_3x3()@Vector((.40,.05,.75)),e*(1-bk)),curl=32,thumb=14,pole=(-1,.4,-.6))
        if t<1.0:LINT.at(Matrix.Translation(q-V(0,0,.004))@Matrix.Rotation(-1.8,4,'Z'),.032)
    eeljaw(t,EX,EY_,-62,arm,6,wide=max(op,ch)*.6,say='s11_06',off=2.45,lid=.44+.56*ss(1.2,1.7,t),pitch=6-6*e);H=EE.fh.H.translation;cam(H+V(-.82,-1.05+.03*t,-.02),H+V(-.12,-.10,-.02),40,focus=H+V(-.15,-.12,0),fs=3.2,t=t)
@shot('tear',5.3)
def s_tear(t):
    reset(False);op=ss(.9,1.5,t);eeljaw(t,EX,EY_,-62,EE.sides,6,say='s11_07',off=2.25,lid=1-.54*op,pitch=4,gaze=(0,-4*ss(2.6,3,t)));TEARK=.34*ss(1.0,2.1,t)+.37*ss(4.2,5.15,t);e=EE.fh.eyes[0];F=e['F'];c=F.translation;n=F.to_3x3()@Vector((0,0,1));u=ss(2.4,3.2,t)
    cam(c+n*(.42+.12*u)+V(-.02,-.05,.02),c+(EE.fh.H.to_3x3()@Vector((0,-.055*u-.005,-.022))),62-8*u,focus=c+n*.018,fs=7,t=t*.4);EJ.tear(TEARK,EE.fh.H.translation+V(-.1,-.1,-.6),eye=0)
finish()
