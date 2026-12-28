exec(open('~/w/g5/base5.py').read());SCN='s7a'
if os.path.exists('~/w/g5/kit7.py') and not os.environ.get('STAND'):exec(open('~/w/g5/kit7.py').read())
else:exec(open('~/w/g5/stand7.py').read())
exec(open('~/w/g5/pen.py').read());PEN=MPen()
for o in PEN.ob:o.pass_index=2
fried(True)
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
X=60.
def V(x,y,z=0):return Vector((X+x,y,z))
def hang(t,p,sw=0,lid=True,yaw=0):
    """bucket hanging from its handle at p"""
    BK.show(True);BK.hang(p,yaw,math.degrees(sw));BK.lid(0 if lid else None);BK.gum(t,level=.72,lid=.5,wob=abs(sw))
EEY=90
def carry(t,sw=0,swing=0):
    """right arm down with the bucket, left arm at the side"""
    EE.sides();M_=EE.arm.matrix_world;p=M_@Vector((-.30,-.05-.05*swing,EE.pz-.10));q=EE.hold('r',p,d=M_.to_3x3()@Vector((-.05,-.12,-1)),curl=70,thumb=30,pole=(-1,.9,0));hang(t,q+Vector((0,0,-.010)),sw,yaw=EEY)
FILL=light('g5fill','AREA',(X-1.6,-2.9,2.35),(.28,1,-.22),95,(1,.90,.78),size=2.2);FILL.visible_glossy=False
def reset():
    use_basement();paper(True);FN.show(False);EE.show(False)
    BK.show(False);TG.show(False);FM.at(None)
    MD.at(None);PEN.off();show([CR]+list(CR.children),False);hatch(0,0);hatch(1,0);soon(None);clock(16,17);warm(0)
def stand(p,yaw=0,tilt=0):MD.at(Matrix.Translation(p)@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(tilt),4,'X'))
def rattle(t,*ts):return sum(math.exp(-(t-a)*9)*math.sin((t-a)*70) for a in ts if t>a)
MP=V(-.95,2.70)
CR=box('crate',X+.05,X+.75,1.38,1.98,0,.30,noise_mat('crw',(.20,.11,.05),(.32,.19,.09),6,.6,.2),.01)
for i in range(3):q=box('crs',X+.04,X+.76,1.37,1.38,.02+.10*i,.09+.10*i,CR.data.materials[0],.004);q.parent=CR                               # where the mould lands
# ---- shots
@shot('est',6.0)
def s_est(t):
    reset();x,y,l,b,s=walk(FN,0,t,-.4,3.5,(X-1.2,-1.6),(X-1.2,3.05),180);finley(t,x,y,180,z=b,legs=l,arms=False,look=(-6*ss(3.9,4.3,t)*(1-ss(5.6,6,t)),4),pre=lambda:(FN.sides(),stride(FN,s)))
    x,y,l,b,s=walk(EE,0,t,-.4,3.5,(X+1.2,-1.6),(X+1.2,3.05),180);eel(t,x,y,180,z=b,legs=(l[0],l[1]),arms=lambda:(stride(EE,s),carry(t,.10*s,s)),lid=.44)
    for i in(0,1):hatch(i,.012*max(0,rattle(t,*((4.35,),(4.95,))[i],5.6)))
    cam(V(0,-3.35+.12*t,1.22),V(0,3,1.22),29,focus=V(0,2.4,1.3),fs=6,t=t)
@shot('ask',5.5)
def s_ask(t):
    reset();g=ss(4.1,4.5,t)
    finley(t,X-1.2,3.05,180,say='s7_01',off=.5,look=(38*g,4+3*ss(.3,.6,t)));eel(t,X+1.2,3.05,180,say='s7_02',off=2.35,lid=.44+.56*blink(t,1.4),arms=lambda:carry(t),hy=-34*g)
    cam(V(-2.75+.05*t,3.86,1.60),V(-.35,2.85,1.52),33,focus=V(-1.2,3.35,1.6) if t<2.05 else V(1.1,3.2,1.6),fs=2.2,t=t)
@shot('hatch',6.5)
def s_hatch(t):
    reset();o=ss(1.5,1.72,t)*(1-ss(5.0,5.12,t));r=rattle(t,.5,1.0,5.1);hatch(0,max(0,o+.010*r));hatch(1,max(0,o+.010*r));k=ss(4.0,4.4,t)
    a=ss(1.75,3.05,t);b=min(1,max(0,(t-3.05)/.60))**2;L=MD.H;zc=1.05+.33;c0=V(-1.2,4.9-.05,zc);c1=V(-1.12,3.35,zc)
    # lies on its back, feet first, then tips over the edge of the counter and lands on its feet
    ang=90*(1-b);feet=lerp(lerp(c0,c1,a)+Vector((0,-L/2,0)),MP,b) if b<1 else MP;jb=max(0,rattle(t,3.65))*.03
    if o>.02 or a>0:MD.at(Matrix.Translation(feet+Vector((0,0,jb)))@Matrix.Rotation(D2(-ang),4,'X'),sq=.76+.24*b)
    if t<1.7:MD.at(None)
    finley(t,X-1.95,2.75,160-40*k,look=(-30*ss(1.8,2.6,t)+20*k,2-14*k),flare=.6*ss(3,3.3,t)*(1-k))
    p=ss(1.9,2.5,t);eel(t,X+1.85,2.95,160+12*0,arms=lambda:carry(t),lid=.44,hy=16*ss(1.8,2.2,t),pitch=12*ss(2.1,2.6,t))
    if t>1.8:FM.at(Matrix.Translation(V(1.15,4.35-.50*p,1.056))@Matrix.Rotation(.12*(1-p)+.08,4,'Z'),bend=.004)
    soon(None if t<5.12 else .38*math.exp(-(t-5.12)*1.1)*math.cos((t-5.12)*6.5))
    cam(V(.05,-.30+.05*t,1.42),V(0,4,1.18),23,focus=V(-.6,3.6,1.3),fs=6,t=t)
@shot('look',3.5)
def s_look(t):
    reset();stand(MP,0);soon(0);u=ss(.5,1.5,t)-1.7*ss(1.9,2.8,t)
    finley(t,X-1.95,2.55,72,look=(0,2-20*u));cam(V(-1.55+.03*t,-.05,1.30),V(-1.50,2.7,1.22),38,focus=V(-1.9,2.5,1.6),fs=4,t=t)
def paperhand(t,p,n,k='l',up=(0,0,1),bite=0,**kw):
    """hand holds the lower edge of the sheet; p centre, n facing direction"""
    M=frame(p,n,up);c=M@Vector((.085 if k=='l' else -.085,-.105,-.002));R3=M.to_3x3();g=EE.hold(k,c,d=R3@Vector((-.35 if k=='l' else .35,.55,-.5)),curl=36,thumb=20,pole=(1 if k=='l' else -1,.5,-.7));FM.at(M,bite=bite,**kw)
@shot('paper',6.0)
def s_paper(t):
    reset();soon(0);up=ss(1.05,1.6,t)*(1-ss(2.0,2.5,t));sh=ss(3.0,3.2,t)*(1-ss(4.0,4.25,t));bt=1 if t>1.80 else 0
    def arm():
        carry(t);mth=EE.arm.matrix_world@Vector((.02,-.40,EE.floor*0+1.62+EE.floor))
        M_=EE.arm.matrix_world;a=M_@Vector((.07,-.36,EE.pz+.36));b=M_@Vector((.085,-.335,EE.pz+.665));p=lerp(a,b,up);n=(M_.to_3x3()@Vector((-.10,.90,.42-.30*up)));paperhand(t,p,n,bite=bt,bend=.010)
    op=.75*ss(1.25,1.55,t)*(1-ss(1.68,1.8,t))+(.16+.14*math.sin(t*15))*(1.9<t<3.1)
    eel(t,X+1.2,2.2,14,arms=arm,say='s7_03',off=4.45,lid=.44+.56*max(blink(t,2.0),0),open=op,pitch=20*(1-ss(2.3,2.7,t))-16*up,hy=17*math.sin((t-3.0)*8.2)*sh)
    cam(V(.86-.02*t,.52,1.72),V(1.25,2.1,1.70),40,focus=V(1.2,1.9,1.85),fs=3,t=t)
@shot('swap',5.0)
def s_swap(t):
    reset();soon(0);g=ss(.5,.9,t);h=ss(1.4,1.8,t)-ss(2.1,2.5,t);go=ss(2.8,4.3,t);rk=math.sin(t*9)*go*(1-ss(4.1,4.3,t))
    stand(lerp(V(-.72,2.55),V(.28,2.35),go)+Vector((0,0,.0)),8,0);MD.at(Matrix.Translation(lerp(V(-.72,2.55),V(.28,2.35),go))@Matrix.Rotation(.05*rk,4,'Y'))
    def push():
        FN.sides()
        if t>2.5:
            q=ss(2.5,2.9,t)
            for k,z in(('l',1.15),('r',1.0)):FN.hand(k,lerp(FN.arm.matrix_world@Vector((.31*(1 if k=='l' else -1),-.1,FN.pz)),lerp(V(-1.22,2.38),V(-.27,2.22),go)+Vector((0,0,z)),q),d=(.8,.1,.55),curl=8)
    finley(t,X-1.68+.95*go,2.35,78,look=(-6*h,-16*h+4),arms=False,pre=push,lean=2+8*ss(2.5,2.9,t))
    def arm():carry(t);M_=EE.arm.matrix_world;paperhand(t,M_@Vector((.12+.0*go,-.40-.10*go,EE.pz+.40+.08*go)),M_.to_3x3()@Vector((-.3,.8,.5)),bite=1)
    eel(t,X+1.62,2.45,-80,arms=arm,lid=.44,pitch=14*(1-g)+0*h,hy=8*h)
    cam(V(.02,-1.55+.06*t,1.36),V(.0,2.6,1.10),27,focus=V(0,2.4,1.4),fs=6,t=t)
def tonghold(t,p,ax,nrm_,side='r',dr=0,flut=0,bite=1):
    """tongs in the hand at p, jaws toward ax, holding the top edge of the form whose printed face looks along nrm_"""
    ax=Vector(ax).normalized();FN.hold(side,p,d=ax*.75+Vector((0,0,-.1)),curl=52,thumb=28,pole=(-1 if side=='r' else 1,.5,-.8));TG.show(True);TG.follow(FN,side,ax,nrm_,0);FM.at(TG.paper()@Matrix.Translation((0,-.1485+.010,0)),bite=bite,bend=.007,flut=flut)
@shot('choir',9.0)
def s_choir(t):
    reset();soon(0);warm(ss(.7,1.8,t)*(1-.6*ss(5,7,t)));FP=V(-.35,.55);lf=ss(.1,1.5,t)
    def arm():
        FN.sides();tonghold(t,V(-.66,.22,1.10+.18*lf),(.62,-.40,.50),(.42,-.90,.05),flut=.006*math.sin(t*3))
    finley(t,FP.x,FP.y,8,look=(-20,-2+8*(1-lf)),arms=False,pre=arm)
    # Eel behind him: warms the bucket over the flames, then pours
    a=ss(1.6,2.6,t);b=ss(4.6,5.6,t);pr=ss(5.9,7.0,t);end=ss(8.5,9.2,t);stand(V(1.22,1.62),-6);show([CR]+list(CR.children),True)
    B0=V(.38,1.38,1.30);B1=V(.10,1.12,1.88);B2=V(.66,1.50,2.34);p=lerp(lerp(B0,B1,a),B2,b)+Vector((0,0,.012*math.sin(t*2.6)*a*(1-b)));til=2.05*pr*(1-.5*end)
    MB_=Matrix.Translation(p)@Matrix.Rotation(D2(-32),4,'Z')@Matrix.Rotation(D2(118)*pr*(1-.5*end),4,'Y')@Matrix.Translation((0,0,-.18));lv=.72*(1-ss(6.3,8.7,t));BK.show(True);BK.at(0,M=MB_);BK.lid(None);BK.gum(t,level=lv,lid=.5-.2*a,rise=.8*a*(1-pr),face=1-pr,look=tuple(CAM.location),brow=.3*a,boil=.5*a*(1-b))
    def two():
        for k,g in(('l',1),('r',-1)):q=MB_@Vector((.0,-.0+.165*g*-1,.14)) if 0 else MB_@Vector((.03*g,.155*(1 if k=='l' else -1),.10));EE.hand(k,q,d=(MB_.to_3x3()@Vector((1,0,.3))),curl=24,pole=(g,.4,-.8))
    eel(t,X+.38+.0*b,1.70,-22+80*b,z=.30,arms=two,lid=.44+.56*blink(t,.7),pitch=10*pr,hy=0)
    MD.m.fill(.9*ss(6.6,8.8,t),t);BK.pour(MD.top()-Vector((0,0,.10)),ss(8.5,8.9,t),ss(6.2,6.6,t),t=t)
    cam(V(.10+.03*t,-1.65,1.52),V(.20,.8,1.60),29,focus=V(-.45,.2,1.5) if t<4.4 else V(-.45,.2,1.5),fs=2.8,t=t)
@shot('box1',2.5)
def s_box(t):
    reset();FP=V(-.35,.55)
    def arm():FN.sides();tonghold(t,V(-.66,.20,1.28),(.62,-.40,.50),(-.42,.90,.25),flut=.004*math.sin(t*3))
    finley(t,FP.x,FP.y,8,look=(-22,8),arms=False,pre=arm);c=FM.o.matrix_world@Vector((-.01,.055,0));n=FM.o.matrix_world.to_3x3()@Vector((0,0,1));cam(c+n*(.40-.02*t)+Vector((.0,0,.02)),c,46,focus=c,fs=5,t=t);show(FN.fh.all,False);show(SMOK,False);FXL.clear()     # too close for the smoke solver, the firelight stays
def penpose(t):
    reset();clock(16,20);FP=V(-.62,2.35);up=ss(.1,.9,t);m=ss(1.9,5.3,t)
    def arm():
        FN.sides();tonghold(t,V(-.32,2.0,1.02),(.10,-.42,.55),(.35,.9,.3),side='l')
        p=lerp(V(-.95,2.05,1.10),V(-.80,1.80,1.44),up);q=FN.hold('r',p,d=(.45,-.45,.75),curl=38,thumb=24,pole=(-1,.4,-.7));PEN.at(q,(.35,-.35,.75),m,t,drop=t-4.95);penpose.q=q
    finley(t,FP.x,FP.y,0,look=(-34+5*math.sin(t*.7),4-6*ss(1,1.6,t)),arms=False,pre=arm)
@shot('pen',3.3)
def s_pen(t):
    penpose(t);cam(V(-.30-.02*t,.55,1.50),V(-.30,2.6,1.76),30,focus=V(-.72,2.0,1.55),fs=4.5,t=t)
@shot('melt',2.7)
def s_melt(t):
    t+=3.3;penpose(t);q=penpose.q;cam(q+Vector((.10,-.50+.01*t,.05)),q+Vector((.03,0,-.005)),46,focus=q+Vector((.01,-.02,.01)),fs=5,t=t*.5);a=[e for e in FXL if e[0]=='smoke'];FXL.clear();fx('smoke',PEN.tip,.5)
finish()
