SCENE='s6'
exec(open('~/w/g4base.py').read());exec(open('~/w/g4house.py').read())
try:from cast2 import Anchor
except ImportError:Anchor=None
import env
OY=-60.;n0=set(bpy.data.objects)
SUND=Vector((-.62,-.55,.42)).normalized();WS=world(sky=SUND,e=.17);WOUT=SC.world
SU=sun(SUND,4.8,(1,.76,.52));OL=[SU]
# ---- pavement, garden wall, houses, road. everything along x
conc=noise_mat('conc',(.205,.185,.155),(.275,.25,.21),3,.9,.25);jt=mat('jt',color=(.10,.095,.09),rough=1);asph=noise_mat('asph',(.050,.050,.053),(.085,.083,.081),14,.85,.5);lawn=noise_mat('lawn',(.075,.10,.028),(.14,.145,.05),5,1,.5);brick=noise_mat('brickw',(.30,.15,.09),(.38,.21,.14),6,.9,.4);cop=noise_mat('cope',(.36,.34,.30),(.44,.42,.37),4,.9,.2)
def bx(*a,m):return new('bx',[(x,y,z) for z in(a[4],a[5]) for x,y in((a[0],a[2]),(a[1],a[2]),(a[1],a[3]),(a[0],a[3]))],[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],m)
bx(-60,60,OY-1.1,OY+1.2,-.2,0,m=conc);bx(-60,60,OY-1.25,OY-1.1,-.2,.005,m=cop);bx(-60,60,OY-12,OY-1.25,-.3,-.13,m=asph);bx(-60,60,OY+1.2,OY+14,-.2,.0,m=lawn);bx(-60,60,OY-30,OY-12,-.3,-.1,m=lawn)
for i in range(-14,26):bx(i*1.2,i*1.2+.012,OY-1.1,OY+1.2,-.01,.0012,m=jt)
GX=(-1.0,.35)      # the gate
for a,b in((-60,GX[0]),(GX[1],60)):bx(a,b,OY+1.25,OY+1.45,0,.62,m=brick);bx(a,b,OY+1.21,OY+1.49,.62,.68,m=cop)
for x in GX:bx(x-.16,x+.16,OY+1.18,OY+1.52,0,.95,m=brick);bx(x-.19,x+.19,OY+1.15,OY+1.55,.95,1.02,m=cop)
bx(GX[0]+.16,GX[1]-.16,OY+1.2,OY+9,-.1,.006,m=conc)
rh=np.random.default_rng(5);lm=[env.leafmat('hf%d'%i,c) for i,c in enumerate([(.05,.09,.025),(.075,.11,.03),(.10,.12,.04)])]
HM=env.leafmesh('hedge',[(x,rh.normal(0,.06),.55+rh.normal(0,.12),.34) for x in np.arange(-1.4,1.5,.18)],7000,.045,lm,rh)
for i in range(-7,10):
    x=i*2.9+.6
    if GX[0]-1.7<x<GX[1]+1.7:continue
    o=bpy.data.objects.new('hedge',HM);SC.collection.objects.link(o);o.location=(x,OY+1.95,.30);o.rotation_euler=(0,0,math.pi*(i%2))
wl=[noise_mat('hw%d'%i,c,tuple(q*1.12 for q in c),2.2,.9,.3) for i,c in enumerate([(.46,.42,.34),(.34,.20,.14),(.40,.41,.40),(.50,.45,.33)])];roof=noise_mat('roof',(.14,.09,.075),(.21,.13,.10),6,.8,.5);wn=mat('wn',color=(.03,.04,.05),rough=.05,coat=1);tr=mat('trimw',color=(.60,.58,.53),rough=.5);dr=[mat('dr%d'%i,color=c,rough=.4,coat=.3) for i,c in enumerate([(.30,.05,.035),(.05,.12,.16),(.10,.16,.09),(.22,.16,.06)])]
for i in range(-4,6):
    x0=i*8.2-3.9;x1=x0+6.6;y=OY+9;w_=wl[i%4];bx(x0,x1,y,y+7,0,5.0,m=w_);new('roof',[(x0-.3,y-.35,4.95),(x1+.3,y-.35,4.95),(x1+.3,y+3.5,7.4),(x0-.3,y+3.5,7.4)],[(0,1,2,3)],roof);bx(x0-.3,x1+.3,y-.4,y-.3,4.8,5.0,m=tr)
    dx=x0+2.9;bx(dx-.08,dx+1.08,y-.05,y+.01,0,2.25,m=tr);bx(dx,dx+1.0,y-.08,y,.05,2.15,m=dr[i%4]);bx(dx-.3,dx+1.3,y-.9,y,0,.14,m=cop)
    for a,b,c,d in((x0+.5,x0+2.2,.9,2.2),(x0+4.5,x0+6.1,.9,2.2),(x0+.6,x0+2.0,3.0,4.3),(x0+4.6,x0+6.0,3.0,4.3),(x0+2.8,x0+3.9,3.1,4.3)):bx(a-.08,b+.08,y-.05,y+.01,c-.08,d+.08,m=tr);bx(a,b,y-.06,y,c,d,m=wn);bx((a+b)/2-.025,(a+b)/2+.025,y-.075,y,c,d,m=tr)
bark=noise_mat('bark',(.09,.07,.05),(.17,.13,.10),14,1,.6);TM=[]
for s in range(2):r2=np.random.default_rng(s+3);cs=[(r2.normal(0,.9),r2.normal(0,.9),3.1+r2.uniform(0,2.6),r2.uniform(.6,1.1)) for _ in range(20)];TM.append(env.leafmesh('lv',cs,10000,.09,[env.leafmat('tf%d'%i,c) for i,c in enumerate([(.12,.13,.04),(.18,.15,.05),(.09,.11,.04)])],r2))
for i,x in enumerate((-13,-6.2,5.6,13.5,21)):o=bpy.data.objects.new('lv',TM[i%2]);SC.collection.objects.link(o);o.location=(x,OY+4.6,0);o.rotation_euler=(0,0,i*1.7);cyl('tk',.12,0,3.8,x,OY+4.6,bark,12,.07)
OFILL=lamp((3,OY-4.2,3),(3,OY+.4,.5),45,2.6,(1,.92,.84))
# ---- beans: a glazed haricot bean
def beanmesh():
    n,k=18,12;V=[]
    for i in range(n+1):
        a=math.pi*i/n;r=math.sin(a)**.75;c=np.array([-math.cos(a)*.0125,.0040*math.cos(a)**2,0.])
        for j in range(k):b=2*math.pi*j/k;V.append((c[0],c[1]+r*.0072*math.cos(b)*(1-.12*(math.cos(b)>0)),.0066*r*math.sin(b)))
    o=new('bean',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)],mat('beanm',color=(.52,.17,.035),rough=.18,coat=1),True);return o
B0=beanmesh();rb=random.Random(7);BN=[B0]+[bpy.data.objects.new('bean',B0.data) for _ in range(27)]
for o in BN[1:]:SC.collection.objects.link(o)
sauce=mat('sauce',color=(.42,.075,.015),rough=.12,coat=1)
def spot(r):k=20;q=random.Random(int(r*1e5));return new('spot',[(r*(1+.25*math.sin(3*a+1)+.12*math.sin(5*a))*math.cos(a),r*.8*(1+.2*math.sin(2*a))*math.sin(a),.0022) for a in np.linspace(0,2*math.pi,k,endpoint=False)],[tuple(range(k))],sauce)
SP=[spot(.016+.001*(i%5)) for i in range(28)]
BS=2.1      # beans are as big as a crab child thinks they are
def beanat(i,p,s=BS,rz=None,stain=True):
    o=BN[i];o.hide_render=False;o.matrix_world=Matrix.Translation(p)@RO(i*77 if rz is None else rz,'Z')@Matrix.Scale(s,4)
    if stain:SP[i].hide_render=False;SP[i].matrix_world=TL(p[0]+.006,p[1]-.004,0)@RO(i*50,'Z')@Matrix.Scale(s*.62,4)
def ground(i,x,y,**k):beanat(i,Vector((x,y,.0066*BS)),**k)
# ---- backpack, in the crab's own units; back of the shell is +y
pk=noise_mat('pack',(.78,.42,.02),(.86,.50,.04),40,.7,.15);pd=mat('packd',color=(.30,.12,.02),rough=.6)
PK=[_box('pb',-.19,.19,.0,.17,-.21,.17,pk,.05),_box('pp',-.145,.145,.15,.215,-.19,-.02,pk,.03),_box('pf',-.17,.17,-.005,.19,.10,.185,pd,.03)]
for g in(1,-1):
    pts=bez(AR([[g*.13,.02,.13],[g*.17,-.16,.30],[g*.30,-.60,.20],[g*.34,-.60,-.08]]),14);pts=np.r_[pts,bez(AR([[g*.34,-.60,-.08],[g*.48,-.35,-.20],[g*.20,.02,-.17]]),10)[1:]];V=tube(pts,np.full(len(pts),.022),8,R2=np.full(len(pts),.008));PK.append(mesh('pstr',V,tube_faces(len(pts),8),pd,True))
PM_=[o.matrix_world.copy() for o in PK]
PREST=TL(0,.44,.60)
def pack(M):
    for o in PK:o.hide_render=False;o.matrix_world=M
def packon(c):pack(Matrix(c.mat().tolist())@PREST)
OS=[o for o in bpy.data.objects if o not in n0]
AN=Anchor() if Anchor else None
VK=[o for o in KS]
def base(out):
    nofam();hide(BN+SP+PK);hide(KS,out);hide(OS,not out)
    if out:hide(BN+SP+PK)
    SC.world=WOUT if out else WKI;SC.cycles.use_fast_gi=False
    if AN:AN.show(False)
    FD.rotation_euler=(0,0,0);FL.data.energy=0
# ---- kitchen
def fams(t,look,m=(0,0,0),kx=2.42,**k):
    P_(MUM,1.50,.78,1.05,yaw=152,look=look,lid=max(.42,bl(t,.4)),brow=-.5,t=t);P_(TEEN,3.12,.72,.86,yaw=196,look=look,lid=max(.55,bl(t,1.7)),t=t+2);P_(KID,kx,.62,.56,yaw=180,look=look,lid=max(.40,bl(t,2.6,2.7)),brow=-.4,t=t+4)
def s_fridge(t):
    base(0);u=ss(.35,1.25,t);FD.rotation_euler=(0,0,math.radians(116*u));FL.data.energy=42*u
    a=ss(0,1.0,t);P_(MUM,1.42,.55,1.05,yaw=165,look=(2.4,2,1.0),lid=.5,t=t,r=dict(p=(2.06-.0*u,1.58-.95*ss(.35,.8,t),1.05-.25*ss(.4,1.1,t)),d=(.25,.95,.0),open=.25+.3*ss(.4,.7,t)));P_(TEEN,3.05,.05,.86,yaw=190,look=(2.4,2,1.0),lid=.5,t=t+2);P_(KID,2.42,.30,.56,yaw=180,look=(2.4,2,.9),lid=.4,t=t+4)
    cam((2.40,-1.75+.10*t,1.22),(2.45,1.7,.98),34,focus=(2.45,1.75,1.0),fs=4,t=t)
def s_look(t):
    base(0);FD.rotation_euler=(0,0,math.radians(116));FL.data.energy=95
    k=ss(2.0,2.3,t);l2=ss(3.6,3.9,t);L=(2.45,2.4,.55+.75*ss(.7,1.3,t))
    P_(MUM,1.93,-.10,1.05,yaw=170,look=L,lid=max(.44,bl(t,.4)),brow=-.5,t=t,mouth=.05);P_(TEEN,3.00,.12,.86,yaw=192,look=L if t<2.7 else (2.2,.5,.6),lid=max(.55,bl(t,1.7)),t=t+2)
    lk=L if t<1.9 else ((1.8,-.2,1.25) if t<2.8 else ((3.0,0,1.0) if t<3.6 else (2.42,3.2,.82)));P_(KID,2.42,.86,.56,yaw=180,z=.0,look=lk,lid=max(.38,bl(t,2.6,2.7)),brow=-.5*(1-l2)+.2,t=t+4)
    cam((2.42,2.40,1.02),(2.42,.6,.80),17,focus=(2.4,.95,.9),fs=5,t=t*.7)
def s_pack(t):
    base(0);x,y,s=.35,-1.15,.56;u=ss(1.0,2.1,t);on=t>=2.1;hop=.05*max(0,math.sin(math.pi*min(1,max(0,(t-2.1)/.28))));sl=dict(q=(.40,-.52,.42+.20*ss(.5,.9,t)*(1-ss(1.7,2.1,t))),d=(-.35,-.75,.2),open=.3);sr=dict(q=(-.40,-.52,.42+.20*ss(.5,.9,t)*(1-ss(1.7,2.1,t))),d=(.35,-.75,.2),open=.3)
    if on:sl,sr=[dict(q=(g*.40,-.50,.52-.10*ss(2.9,3.3,t)),d=(-g*.3,-.6,.5),open=.1) for g in(1,-1)]
    go=max(0,t-3.55);dg=.75*go*min(1,go*2);x0=x;x=x+dg;tn=ss(3.0,3.6,t);P_(KID,x,y,s,yaw=18+72*tn,dist=dg,wdir=(0,-1),z=hop,look=None if t<2.5 else ((1.4,-3.2,.75) if t<3.0 else (3.4,y-.3,.5)),gaze=(0,14*(1-ss(1.2,1.8,t))),lid=max(.42-.1*ss(2.6,2.9,t),bl(t,.6,2.2)),brow=-.7,t=t,l=sl,r=sr,pitch=5*math.sin(math.pi*u))
    M=Matrix(KID.mat().tolist());a=TL(0,-.72,.62)@RO(180,'Z');b=PREST;p=a.translation.lerp(b.translation,u)+Vector((0,0,.62*math.sin(math.pi*u)));pack(M@Matrix.Translation(p)@RO(180-180*u,'Z')@RO(-60*math.sin(math.pi*u),'X'))
    for c,(cx,cy,cs,yw) in((MUM,(1.85,.55,1.05,-25)),(TEEN,(-.95,1.05,.86,28))):P_(c,cx,cy,cs,yaw=yw,look=(x,y,.5),lid=max(.5,bl(t,.3 if c is MUM else 1.2)),t=t)
    cam((.95-.03*t,-3.05+.06*t,.74),(x0+.12+.3*tn,y,.56),36,focus=(x,y-.2,.6),fs=3.2,t=t)
# ---- outside
VX=.72
def eat(c,x,y,s,t,tp,xb,yb,bi,key='r'):
    """claw takes the bean (xb,yb) at time tp and brings it to the mouth. returns (claw dict, mouth, chew, look)"""
    a=ss(tp-.42,tp,t)*(1-ss(tp+.08,tp+.45,t));b=ss(tp+.08,tp+.45,t)*(1-ss(tp+.55,tp+.85,t));g=1 if key=='l' else -1;W=lambda q:AR([x+q[0]*s,y+q[1]*s,q[2]*s])
    rest,down,mo=W((g*.46,-.56,.42)),AR([xb,yb+.03,.055+.05*s]),W((g*.03,-.56,.60));p=rest*(1-a)*(1-b)+down*a+mo*b if a+b<=1 else (down*a+mo*b)/(a+b)
    if a+b<=1:p=rest*(1-a-b)+down*a+mo*b
    d=nrm(AR([-g*.45,-.75,.1])*(1-a)*(1-b)+AR([0,-.35,-.9])*a+AR([-g*.7,.25,.45])*b);return dict(p=tuple(p),d=tuple(d),open=.10+.28*ss(tp-.4,tp-.1,t)*(1-ss(tp-.05,tp+.05,t))),.5*ss(tp+.2,tp+.42,t)*(1-ss(tp+.55,tp+.65,t)),(t-tp-.65)*13 if tp+.65<t<tp+1.35 else None
def s_bean(t):
    """the four-year-old comes out of the gate and finds one"""
    base(1);OFILL.location=(.8,OY-4.0,2.4);d=.62*min(t,2.05);x,y=-.33+.10*ss(0,2,t),OY+1.55-d;tp=3.05;xb,yb=-.02,OY-.10;c,m,ch=eat(KID,x,y,.56,t,tp,xb,yb,0)
    P_(KID,x,y,.56,yaw=12,dist=d,wdir=(0,-1),look=(xb,yb,0) if t<3.4 else ((1.6,OY-.3,0) if t>4.5 else (xb+.1,yb-1.2,.4)),lid=max(.36,bl(t,.9,2.6)),brow=.0 if t<4.4 else .3,t=t,mouth=max(m,.08*ss(1.9,2.1,t)*(t<2.6)),chew=ch,r=c,crouch=.55*ss(2.5,2.95,t)*(1-ss(3.1,3.5,t)));packon(KID)
    if t<tp:ground(0,xb,yb,rz=25)
    else:
        SP[0].hide_render=False;SP[0].matrix_world=TL(xb+.006,yb-.004,0)@Matrix.Scale(BS*.62,4)
        if t<tp+.52:beanat(0,Vector(KID.grip('r'))+Vector((0,0,-.012)),stain=False)
    for i in range(1,6):ground(i,xb+.42*i,yb-.05*math.sin(i*2))
    cam((.34-.01*t,OY-1.55,.30+.02*t),(-.10,OY+.5,.36),34,focus=(xb,yb,.1) if t<1.2 else (x,y-.2,.3+.0*t),fs=5.6,t=t)
def lane(x):return OY-.28+.05*math.sin(x*1.9)
FX0=dict(kid=3.05,teen=2.30,mum=1.35)
def s_trail(t):
    base(1);v=VX;cx=2.0+v*t;OFILL.location=(cx+.6,OY-4.2,2.6)
    cr=[(KID,FX0['kid'],.56,OY+.18),(TEEN,FX0['teen'],.86,OY+.42),(MUM,FX0['mum'],1.05,OY+.52)];sp=.30
    held={}
    for q,(c,x0,s,y) in enumerate(cr):
        x=x0+v*t;best=None
        for i in range(27):
            xb=x0+.12+(i-1)*sp*0
        ks=[i for i in range(27) if i%3==q];pk_=None
        for i in ks:
            xb=2.45+sp*i;tp=(xb-(x0-.30*s))/v
            if tp-.45<t<tp+1.4:pk_=(i,xb,tp);
            if t<tp:ground(i,xb,lane(xb))
            elif t<tp+.5:held[i]=c
        if pk_:i,xb,tp=pk_;cl,m,ch=eat(c,x,y,s,t,tp,xb,lane(xb),i)
        else:cl,m,ch=None,0,None
        P_(c,x,y,s,yaw=6,dist=v*t+.001,wdir=(1,0),mouth=m,chew=ch,look=(x+.9*s,lane(x),0) if not(pk_ and pk_[2]-.5<t<pk_[2]+.1) else (pk_[1],lane(pk_[1]),0),lid=max(.42 if c is not KID else .34,bl(t,.7*q)),t=t+q,**({'r':cl} if cl else {}))
        if c is KID:packon(c)
        for i in ks:
            if held.get(i) is c:beanat(i,Vector(c.grip('r'))+Vector((0,0,-.01)),stain=False)
    cam((cx+.95,OY-3.35,.92),(cx+.62,OY+.2,.56),30,focus=(cx+.6,OY-.1,.6),fs=5,t=t)
AX,AY=7.6,OY-.28      # his hips
def anchor(t,say=None,off=0,mic=1,arm=0,look=0,**f):
    if not AN:return
    ANCH(t,say,off,mic,arm,look,**f)
def famstop(t,te=0,k=True,kl=None):
    P_(MUM,5.05,OY+.62,1.05,yaw=48,look=(6.6,OY-.4,.2),lid=max(.45,bl(t,.4)),brow=-.4,t=t);P_(TEEN,5.62,OY+.30,.86,yaw=52,look=(6.7,OY-.4,.25),lid=max(.52,bl(t,1.7)),t=t+2,mouth=te)
    if k:P_(KID,5.95,OY-.52,.56,yaw=70,look=kl or (6.7,OY-.4,.2),lid=max(.38,bl(t,2.6,2.7)),t=t+4);packon(KID)
CHX,CHY=7.18,OY-.26       # under his chest; he lies along the trail with his head toward the family, left arm on the camera side
HAND0=Vector((CHX-.42,CHY-.13,.045));BNX,BNY=CHX-.40,CHY-.27
def ANCH(t,say,off,mic,arm,look,hand=None,**f):
    AN.show(True);AN.lie(CHX,CHY,-90,up=-.17*(1-mic),t=t);tgt,kk=look
    if kk>0:       # head to a world point, then the microphone again in front of the turned mouth
        R0=(AN.R['neck_01'].copy(),AN.R['head'].copy());AN.look_at(tgt);R1=(AN.R['neck_01'].copy(),AN.R['head'].copy())
        for n,a,b in zip(('neck_01','head'),R0,R1):AN.R[n]=a.to_quaternion().slerp(b.to_quaternion(),kk).to_matrix()
        yw=-90+AN_TURN*kk;W3=RO(yw,'Z').to_3x3();W0=RO(-90,'Z').to_3x3();tip=AN.mouth()+W3@Vector((-.01,-.060,-.035-.17*(1-mic)));ax=(W3@Vector((.10,.35,.93))).normalized();AN.maxis=ax;p=tip-ax*.118;p.z=max(p.z,.075);q=p.copy();d=W0@Vector((.70,-.60,.25))
        for _ in range(5):AN.hand('r',q,d=d,pole=AN.ri@(W0@Vector((-.25,-.15,-1))),curl=62,thumb=AN.TH);q=q+(p-AN._palm('r'))
    if arm>0:
        p=hand or HAND0;AN.hand('l',p,d=Vector((-.80,-.35,-.05-.45*arm)),pole=(.8,-.6,-.8),curl=14+16*arm)
    if say:AN.say(say,t,off,seed=2,**f)
    else:AN.apply(mix(dict(eyeBlink=blink(t,1.3,3.1)),f))
AN_TURN=48
LENS=Vector((6.0,OY-2.75,.60))
def anch(*a,**k):
    if AN:ANCH(*a,**k)
def s_news(t):
    base(1);OFILL.location=(5.9,OY-4.2,2.4);famstop(t);anch(t,'s6_01',1.35,ss(.55,1.05,t),0,(LENS,ss(.2,.8,t)));cam((6.02-.04*t,OY-2.75+.05*t,.62),(6.62,OY-.05,.44),31,focus=(6.72,OY-.35,.35),fs=5,t=t)
def s_ask(t):
    base(1);OFILL.location=(5.9,OY-4.0,2.4);q=ss(1.7,2.1,t);famstop(t,csay(t,'s6_02',.55));anch(t,'s6_03',2.45,1,0,(LENS+Vector((.05,.8,0)),.95*q),browDown=.15);cam((6.05-.02*t,OY-1.95,.60),(6.50,OY-.12,.42),34,focus=(6.72,OY-.32,.35),fs=5.6,t=t)
def s_arm(t):
    base(1);OFILL.location=(6.2,OY-4.0,2.4);famstop(t,k=False);tp=1.75;up=ss(.60,1.05,t)*(1-ss(2.75,3.15,t));drop=.0
    KX,KY,yw,s=6.24,OY-.86,118,.56;R_=lambda q:Vector((KX,KY,0))+RO(yw,'Z').to_3x3()@Vector(q)*s
    h=HAND0+Vector((-.02*up,.05*up,.27*up));anch(t,None,0,1,1 if up>0 else 0,(LENS,.55),hand=h,browInnerUp=.12*up)
    # his left claw lifts the wrist, his right one takes the bean from under it
    w=Vector((h.x+.02,h.y-.03,h.z+.0));k=ss(.15,.60,t)*(1-ss(3.15,3.55,t));r0=R_((.46,-.56,.42));lp=r0.lerp(w+Vector((-.03,-.03,-.01)),k)
    a=ss(tp-.42,tp,t)*(1-ss(tp+.08,tp+.45,t));b=ss(tp+.08,tp+.45,t)*(1-ss(tp+.55,tp+.85,t));q0=R_((-.46,-.56,.42));q1=Vector((BNX,BNY,.083));q2=R_((-.03,-.56,.60));rp=q0*(1-a-b)+q1*a+q2*b
    fd=RO(yw,'Z').to_3x3();dr=(fd@Vector((.45,-.75,.1)))*(1-a)*(1-b)+Vector((.35,.25,-.9))*a+(fd@Vector((.7,.25,.45)))*b
    P_(KID,KX,KY,s,yaw=yw,look=(BNX,BNY,.05) if t<2.1 else ((HAND0.x,HAND0.y,.1) if t<3.4 else (KX-.6,KY-2.0,.45)),lid=max(.38,bl(t,1.1,2.9)),t=t,mouth=.5*ss(tp+.2,tp+.42,t)*(1-ss(tp+.55,tp+.65,t)),chew=(t-tp-.65)*13 if tp+.65<t<tp+1.35 else None,l=dict(p=tuple(lp),d=tuple((fd@Vector((-.2,-.95,.1)))),open=.34-.26*ss(.52,.62,t)*(1-ss(3.12,3.2,t))),r=dict(p=tuple(rp),d=tuple(dr.normalized()),open=.10+.28*ss(tp-.4,tp-.1,t)*(1-ss(tp-.05,tp+.05,t))));packon(KID)
    if t<tp:ground(0,BNX,BNY)
    elif t<tp+.5:beanat(0,Vector(KID.grip('r')),stain=False)
    cam((6.30,OY-2.75,.74),(6.62,OY-.45,.30),33,focus=(6.70,OY-.55,.25),fs=5.6,t=t)
SHOTS=[('fridge',4.0,s_fridge),('look',5.0,s_look),('pack',4.5,s_pack),('bean',5.0,s_bean),('trail',6.0,s_trail),('news',5.0,s_news),('ask',6.0,s_ask),('arm',4.5,s_arm)]
EVEN=('look','news','ask')
exec(open('~/w/g4run.py').read())
