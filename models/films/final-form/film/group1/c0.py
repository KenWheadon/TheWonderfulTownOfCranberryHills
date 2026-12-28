exec(open('~/w/base1.py').read());exec(open('~/w/flat.py').read())
CR_=crew();O,Y,T3=CR_['old'],CR_['young'],CR_['third'];CB=Clipboard();HS=Hose();FL=flat();P1=Paper(corner=(0,0));P2=Paper(corner=(0,.35));BRD,TOAST=slice_()
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
for o in [BRD,P1.o,P2.o]+CB.ob+[o for c in CG for o in c.ob]:o.pass_index=2
TX_,TY_=-1.0,.35;LKD=16;DX,DY=1.60,1.30;OX,OY=1.60,2.44
def start(door=1):
    FXL.clear();BURN(1);FN.show(True);[c.off() for c in CG];P1.off();P2.off();FL.door.rotation_euler=(0,0,math.radians(96*door));CB.show(False);HS.show(False);BRD.hide_render=True
    for f in(O,Y,T3):f.show(False)
def nofin(t,g=1.):FN.put(DX,DY,180);FN.sides();FN.done(t);burning(t,1,.8*g);FN.show(False);FXL.clear()
def bread(c,n,up=(0,0,1),k=0):BRD.hide_render=False;BRD.matrix_world=frame(c,n,up);TOAST(k)
def seat(t,look=(0,14),bp=None,k=0,g=1,open=0,say=None,off=0):
    FN.put(TX_,.97,0,sit=True,look=(look[0]+1.2*math.sin(t*.8),look[1]+LKD-14+1.0*math.sin(t*1.3)),lean=4)
    FN.hand('l',(TX_+.27,.52,.79),d=(-.4,-1,-.12),curl=16)
    if bp is None:FN.hand('r',(TX_-.25,.50,.79),d=(.4,-1,-.12),curl=16);bread((TX_-.02,.20,.765),(0,0,1),(.3,1,0),k)
    else:
        g_=FN.hold('r',Vector(bp)+Vector((-.050,.004,-.022)),d=(.62,-.45,.62),curl=30,thumb=22,pole=(-1,.3,-.7));bread(bp,(.18,-1,.12),k=k)
    FN.done(t,say,off,open=open);burning(t,1,.8*g);fx('haze',FL.mug,.12,(0,0,1))
def fin(t,say=None,off=0,look=(0,0),arms=True,lean=2,x=DX,y=DY,yaw=180,pre=None,**k):
    FN.put(x,y,yaw,look=(look[0]+1.3*math.sin(t*.9),look[1]+LKD+1.0*math.sin(t*1.3)),lean=lean)
    if arms:FN.sides()
    if pre:pre()
    FN.done(t,say,off,**k);burning(t,1,.8)
def armr(F,k=0):F.hand('r',F.loc(-.31,-.03,F.pz-.04-F.floor),d=F.arm.matrix_world.to_3x3()@Vector((0,-.2,-1)),pole=(-1,.9,0),curl=22)
def men(t,say=None,off=0,up=0,look=(0,-2),lift=0,wave=0,rarm=None,brow=0,ylook=(0,4),read=0):
    """the three on the landing"""
    for f in(O,Y,T3):f.show(True)
    b=1.2*math.sin(t*.7)
    O.put(OX,OY,0+b*.4,look=(look[0]+b*.5,look[1]+math.sin(t*1.1)),lean=1);O.clip(CB,up)
    if rarm:rarm()
    elif wave>0:O.hand('r',O.loc(-.31,-.03,O.pz-.04-O.floor).lerp(Vector((OX-.46,OY+.10,1.24+.05*math.sin(t*9)*wave)),wave),d=Vector((0,-.2,-1)).lerp(Vector((-.45,.2,-.55)),wave),pole=(-1,.6,-.3),curl=22-14*wave)
    else:armr(O)
    O.done(t,say,off,1,face=dict(browDown=.25+brow,mouthFrown=.15))
    Y.put(OX+.50,OY+.66,-14,look=(-3+ylook[0],ylook[1]+math.sin(t*1.7)),lean=2-1*lift);p=Y.loc(-.05,-.40-.10*lift,.98+.34*lift);R_=Y.arm.matrix_world.to_3x3();Y.aimhose(HS,p,(R_@Vector((-.06,-1,-.55+.62*lift))),[(3.2,4.9,.04),(2.75,4.2,.04),(2.35,3.75,.10+.1*lift)]);Y.done(t,seed=2.,face=dict(browOuterUp=.7*lift,mouthSmile=.35*lift,eyeWide=.25*lift,browInnerUp=.4+.3*lift))
    T3.put(OX-.52,OY+.62,12,look=(4+2*math.sin(t*.5),3),lean=1);T3.sides();T3.done(t,seed=.9,face=dict(browDown=.1))
SOLO=dict(fs=2.8)
# ---- breakfast
def s_rail(t):
    start(0);nofin(t,0);seat(t);FN.show(False);cam((-2.15+.03*t,-.55+.06*t,1.88),(-3.09,.30+.04*t,2.10),42,focus=(-3.09,.2,2.15),fs=4,t=t)
def s_est(t):
    start(0);u=ss(2.3,3.6,t);p=Vector((TX_-.02,.20,.775)).lerp(Vector((TX_-.10,.50,1.10)),u);p.z+=.0
    seat(t,look=(-2*u,22-10*u),bp=None if t<2.2 else p);cam((.75-.05*t,-2.25+.07*t,1.42),(-1.0,.95,1.10),29,focus=(-1,.8,1.2),fs=5,t=t)
def s_toast(t):
    start(0);k=ss(1.2,4.3,t);nod=ss(4.8,5.1,t)*(1-ss(5.2,5.6,t));b=ss(6.75,7.1,t)
    seat(t,look=(-5+42*b,12+11*nod-3*b),bp=(TX_-.10,.52-.02*nod,1.145-.03*b),k=k);fx('haze',(TX_-.10,.50,1.21),.55*ss(1.5,2.6,t)*(1-.6*ss(4.4,6,t)),(.1,0,1))
    cam((-.62-.012*t,-.86+.02*t,1.32),(-1.03,.72,1.23),43,focus=(TX_-.08,.56,1.2),fs=4.5,t=t)
# ---- the door
def ots(t,x=.88,y=.10,z=1.60,L=36):cam((x+.015*t,y+.015*t,z),(1.62,2.5,1.43),L,focus=(OX,OY,1.6),fs=4.5,t=t)
def s_door(t):
    start(ss(.35,1.25,t));men(t,'c0_01',2.35,look=(0,8-10*ss(1.6,2.0,t)));fin(t,x=1.80,yaw=172);cam((.86+.015*t,.02+.02*t,1.60),(1.56,2.5,1.40),34,focus=(OX,OY,1.6),fs=4.5,t=t)
def fs_(say,off,look=(0,0),x=1.98,y=2.62,L=46,**k):
    def f(t):
        start();fin(t,say,off,look=(look(t) if callable(look) else look),**k);cam((x-.01*t,y,1.60),(1.57,DY+.02,1.54),L,focus=(DX,DY+.15,1.55),fs=2.8,t=t)
    return f
def ms(say,off,L=46,x=1.38,y=.95,look=(0,-2),tx=OX,**k):
    def f(t):
        start();nofin(t);men(t,say,off,look=look(t) if callable(look) else look,**{a:(b(t) if callable(b) else b) for a,b in k.items()});cam((x-.008*t,y+.01*t,1.62),(tx,OY,1.50),L,focus=(OX,OY-.1,1.62),fs=3.2,t=t)
    return f
def three(t0=0):pass
def s_us(t):
    start();nofin(t);l=ss(3.3,4.3,t)*(1-ss(5.7,6.5,t));w_=ss(5.0,5.5,t)*(1-ss(6.8,7.3,t));men(t,'c0_07',.5,lift=l,wave=w_,ylook=(0,2+6*ss(6.0,6.6,t)));cam((1.50+.008*t,.28,1.58),(1.70,2.6,1.42),42,focus=(OX,OY-.05,1.6),fs=5.6,t=t)
# ---- notices
def side(t):cam((-.10+.02*t,.42+.01*t,1.50),(1.55,1.98,1.32),40,focus=(1.55,1.9,1.35),fs=5,t=t)
PN_=Vector((-.80,-.58,.10));REST=Vector((1.44,2.18,1.12));GIVE=Vector((1.58,1.98,1.24));KEEP=Vector((1.60,1.80,1.22))
def s_note(t):
    start();P=[0,0];ext=[ss(.35,1.0,t)*(1-ss(1.45,2.0,t)),ss(4.0,4.6,t)*(1-ss(5.0,5.5,t)),.42*ss(7.0,7.5,t)*(1-ss(7.9,8.5,t))];e=max(ext);tk=[ss(.75,1.2,t),ss(4.35,4.75,t)];who=[t>1.3,t>4.85];b=[max(0,min(1,(t-1.55)/1.45)),max(0,min(1,(t-5.05)/1.15))]
    c=REST.lerp(GIVE,e);sheet=0 if t<2.2 else 1 if t<5.6 else 2;M0=frame(c,PN_);sx_=1 if (M0@Vector((1,0,0))-c).y>0 else -1
    def ra():
        if e<.02 and not(t>5.6):armr(O)
        else:O.hold('r',(M0@Vector((sx_*.092,.085,0))),d=(-.10,-.85,-.35),curl=30,thumb=20,pole=(-1,.5,-.5))
    lk=(0,8) if t<3.4 or 4.0<t<6.6 else (0,16);men(t,rarm=ra,look=(0,4+14*(ss(3.0,3.4,t)*(1-ss(4.1,4.5,t))+ss(6.6,7.0,t))),brow=.2*ss(6.8,7.2,t))
    hold_=[c,c]
    def fa():
        u=max(ss(.6,1.15,t)*(1-ss(3.1,3.7,t)),ss(4.2,4.7,t)*(1-ss(6.6,7.2,t)));FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1),curl=22)
        i=0 if t<3.8 else 1;own=who[i];q=(GIVE.lerp(KEEP,ss(1.3,1.7,t) if i==0 else ss(4.85,5.2,t)));M_=frame(q,PN_);P[i]=M_;g=M_@Vector((-sx_*.088,-.05,0));rest=FN.arm.matrix_world@Vector((-.31,-.06,FN.pz-.02));g=rest.lerp(g,u)
        FN.hold('r',g,d=Vector((0,.1,-1)).lerp(Vector((-.05,.95,.10)),u),curl=22+10*u,thumb=20,pole=(-1,.4,-.6))
    fin(t,arms=False,pre=fa,look=(0,2+9*(ss(1.3,1.7,t)*(1-ss(3.3,3.8,t))+ss(4.9,5.2,t)*(1-ss(6.6,7.1,t)))))
    for i,PP in enumerate((P1,P2)):
        on=(i==0 and .2<t<3.0) or (i==1 and 3.9<t<6.2) or (i==0 and t>6.85)
        if not on:continue
        if i==0 and t>6.85:PP.at(M0,0,t=t);continue
        M_=P[i] if who[i] and P[i] else M0;PP.at(M_,b[i],t=t)
        if 0<b[i]<.97:fx('pfire',PP.front(b[i]),.95,w=.07);fx('haze',PP.front(b[i])+Vector((0,0,.05)),.5,(0,0,1))
    side(t)
def s_read(t):
    start();nofin(t)
    c=Vector((1.50,2.05,1.39));M0=frame(c,(-.10,.93,.42))
    def ra():O.hold('r',M0@Vector((.092,-.05,0)),d=(.35,-.45,.75),curl=32,thumb=20,pole=(-1,.4,-.7))
    men(t,'c0_08',.75,rarm=ra,look=(-3,19-15*ss(5.55,5.9,t)),brow=.1);P1.at(M0,0,t=t);cam((1.42+.005*t,.98,1.60),(1.57,OY,1.53),48,focus=(OX,OY-.12,1.62),fs=3.5,t=t)
# ---- the light
def s_light(t):
    start();a=ss(.2,1.25,t);b=ss(2.05,2.95,t);dn=ss(3.35,4.0,t);H=[0]
    lit=t>1.65;sh=FN
    def pre():
        FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1),curl=22);A_=FN.arm.matrix_world;R3=A_.to_3x3();S0=A_@Vector((-.28,-.12,FN.pz+.02));S1=A_@Vector((.085,-.215,FN.pz+.49));S2=A_@Vector((-.02,-.365,FN.pz+.525))
        p=S0.lerp(S1,a).lerp(S2,b).lerp(S0,dn);d=Vector((0,-.2,-1)).lerp(Vector((.75,-.25,.55)),a).lerp(Vector((.55,.45,.70)),b).lerp(Vector((0,-.2,-1)),dn);H[0]=(FN.hold('r',p,d=R3@d,curl=26,thumb=20,pole=(-1,-.1,-.8)),R3)
    fin(t,arms=False,pre=pre,look=(26*a*(1-b),6*a*(1-b)-2*dn),puff=.6*ss(3.2,3.6,t)*(1-ss(4.0,4.4,t)));g,R3=H[0]
    if b<.97:hc_=CG[0];ax=R3@Vector((.86,.42,.18)).lerp(Vector((-.1,-1,.0)),b);CG[0].at(g-ax.normalized()*.018,ax,.086,.3*lit,lit=lit,el=1.6);fx('smoke',CG[0].tip,.9) if lit else None
    else:mcig(0,L=.086,ash=.4,el=1.4+1.6*ss(3.0,3.3,t)*(1-ss(3.7,3.9,t)))
    if 1.3<t<1.9:fx('glow',CG[0].tip,1.2)
    if t>3.9:gills(1.1*(1-ss(4.4,4.9,t)))
    cam((1.86-.012*t,2.42-.02*t,1.60),(1.545,DY,1.555),50,focus=(DX,DY+.18,1.55),fs=3.2,t=t)
SHOTS=[('c_rail',3.0,s_rail),('c_est',5.6,s_est),('c_toast',7.7,s_toast),('c_door',4.9,s_door),('c_me',2.6,fs_('c0_02',.75)),('c_made',2.6,ms('c0_03',.6)),('c_im',3.0,fs_('c0_04',.75)),
('c_long',8.6,ms('c0_05',3.7,look=lambda t:(-3*ss(.4,.8,t)*(1-ss(3.1,3.6,t)),-2+21*ss(.4,.9,t)*(1-ss(3.1,3.6,t))),up=lambda t:1.7*ss(.4,.9,t)*(1-ss(3.2,3.7,t)))),('c_less',3.4,fs_('c0_06',.65,look=lambda t:(9*ss(2.6,2.9,t),0))),('c_us',7.9,s_us),('c_note',9.0,s_note),('c_read',6.5,s_read),
('c_ifi',2.6,fs_('c0_09',.6)),('c_put',2.4,ms('c0_10',.55)),('c_out',2.3,fs_('c0_11',.55)),('c_just',3.2,ms('c0_12',.8,L=42,tx=OX+.12,lift=lambda t:.9*ss(1.9,2.6,t),ylook=lambda t:(0,1)))  ,('c_light',4.7,s_light)]
edit(SHOTS,0);main()
