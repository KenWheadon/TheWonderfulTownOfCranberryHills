KEYL=globals().get('KEYL') or plight('crewfill',0,.8);KEYL.data.color=(1,.80,.58)
def crewfill(e=60,p=(120.6,.9,H0+2.6)):KEYL.location=p;KEYL.data.energy=e;KEYL.hide_render=e<=0
# ================= scene 12
def tongstrip(t,p,toward,burnt=.09,wet=0):
    p=W(*p) if len(p)==3 and p[0]<50 else p
    toward=Vector(toward).normalized();FN.hold('r',p,d=(toward+Vector((0,0,-.15))),curl=48,thumb=30,pole=(-1,.5,-.6));TG.show(True);TG.follow(FN,'r',toward,(0,0,1));M=TG.paper(up=toward,depth=.012)
    M=M@Matrix(((0,-1,0,0),(1,0,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Translation((.105,0,0));ST.place(M,burnt=burnt,wet=wet,bend=1);return M
TD=Vector((.86,-.42,-.03));TP=(-.62,1.62,1.08)
def edge(M,b,x):return M@Vector((x,(b-.5)*.0508,.004))
def a_tear(t):      # the strip burns, Eel bends over to read it, the tear lets go
    start();b=ss(.9,2.4,t);bu=.05+.11*min(1,t/4.7);fput(t,x=-.62,y=2.05,yaw=20,look=(16,10+8*b),lean=5);FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1));wt=ss(4.62,5.0,t);M=tongstrip(t,TP,TD,bu*.55,wt);FN.done(t);burning(t,1,.8);mcig(0,L=.05,ash=.6,off=(.012,0),sp=.25)
    k=1-ss(4.66,4.82,t)
    for x in(-.05,.02,.08):fx('pfire',edge(M,bu*.55,x),.95*k,w=.030)
    fx('haze',edge(M,bu,.03),1.0*ss(4.62,4.75,t)*(1-.7*ss(5,5.4,t)),(0,0,1))
    T_=M@Vector((.075,-.002,.004));eel(t,x=.52,y=1.80,yaw=-62,lean=4+36*b,head=(.02+.10*b,.27-.07*b,0),pitch=44*b,lid=.44+.56*max(0,1-abs(t-3.9)/.14))
    if 3.0<t<4.68:EJ.tear(min(1,ss(3.0,3.7,t)*.34 if t<3.7 else .34+.38*(t-3.7)/.5 if t<4.2 else .72+.28*(t-4.2)/.45),T_)
    cam((120.05+.05*t,-.75+.06*t,H0+1.50),(119.93,1.80,H0+1.37),44,focus=W(.05,1.6,1.3),fs=4,t=t)
def a_wet(t):       # insert: wet, not burning, Box 1
    start();fput(t,x=-.62,y=2.05,yaw=20,look=(16,18),lean=5);M=tongstrip(t,TP,TD,BUR,ss(.2,.7,t));FN.done(t);burning(t,1,.8);n=M.to_3x3();k=1-ss(.28,.45,t);FXL[:]=[]
    for x in(-.04,.01,.05,.09):fx('pfire',edge(M,BUR,x),.9*k,w=.011)
    fx('haze',M@Vector((.03,0,.01)),.22*ss(.25,.4,t)*(1-ss(.9,1.6,t)),(0,0,1));tq=t/.22
    if tq<1:TEAR.hide_render=False;TEAR.matrix_world=Matrix.Translation(M@Vector((.06,-.002,.004+.24*(1-tq*tq))))@Matrix.Scale(1.4,4)
    c=M@Vector((.004,.002,0));cam(c+n@Vector((.0,-.17,.25))+Vector((.006*t,0,0)),c,46,focus=c,fs=5.6,t=t)
def a_pen(t):
    start();fput(t,x=-.42,y=2.0,yaw=0,look=(-16+34*ss(.15,.7,t),4),lean=2);FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1));tongstrip(t,W(-.74,1.62,1.06),Vector((.80,-.55,-.02)),BUR,1);FN.done(t,'s12_01',.55);burning(t,1,.8);mcig(0,L=.045,ash=.6,off=(.012,0),sp=.25)
    if 'EE' in WANT:eel(t,x=.55,y=2.05,yaw=-30,lean=10,pitch=16,head=(.02,.27,0))
    cam((120.05-.02*t,.35,H0+1.52),(119.70,1.95,H0+1.50),44,focus=W(-.42,1.8,1.55),fs=2.8,t=t)
SNP=(.95,1.95,2.85)
def a_snap(t):      # Dave with a boxful. Snap, snap, snap
    start();flat();i=sum(t>=s+.42 for s in SNP);i=min(i,2);sn=t-SNP[i];AX=Vector((-.28,.45,.80)).normalized();pr=ss(-.45,-.08,sn);tip=W(-.07,PY-.012,PZ+.007+.10*(1-pr)+.0)
    fput(t,x=-.10,y=1.98,yaw=0,look=(20*(1-ss(.5,.8,t))+4*(t>3.3)*0,20),lean=12);FN.hand('l',W(.15,1.52,PZ+.05),d=(-.5,-1,-.1),curl=12);FN.hold('r',tip+AX*.047,d=(.42,-.78,-.30),tw=55,curl=30,thumb=20,pole=(-1,.5,-.2));PNS[i].at(tip,AX,sn if sn>=0 else None,floor=H0+PZ+.006,ink=True)
    for j in range(i):PNS[j].at(W(-.22+.06*j,1.30+.05*j,PZ+.007),(.8,.5-j,.05),None);PNS[j].hi.hide_render=True;PNS[j].ob[2].hide_render=True
    FN.done(t);burning(t,1,.8);mcig(0,L=.045,ash=.6,off=(.012,0),sp=.25)
    u=ss(0,.55,t);x=1.75-.97*u;who(DA,x,1.62,-78,look=(8,16),lean=6,legs=(14*math.sin(t*9)*(1-u),6));c=W(x-.36,1.52,1.05+.02*abs(math.sin(t*9))*(1-u));BXE.matrix_world=Matrix.Translation(c)@Matrix.Rotation(1.57+.2,4,'Z')
    for o in BXO:o.hide_render=False
    for k,g in(('l',1),('r',-1)):DA.hand(k,c+Vector((.13,-.17*g,.02)),d=(-1,.35*g,-.1),curl=20)
    wn=max([max(0,1-abs(t-s-.08)/.12) for s in SNP]);DA.apply(talkface(None,t,0,1.3,browInnerUp=.6,eyeBlink=.9*wn))
    cam((120.32-.02*t,-.85+.05*t,H0+1.50),(120.22,1.7,H0+1.22),38,focus=W(-.05,1.6,1.2),fs=4,t=t)
def a_last(t):      # the last cigarette he has; he puts it out on the marble
    start();u=ss(1.7,2.35,t);fput(t,x=-.12,y=2.0,yaw=0,look=(-12+6*u,14+8*u),lean=5+7*u);FN.hand('l',W(.17,1.52,PZ+.05),d=(-.5,-1,-.1),curl=12)
    p=W(-.20,1.58,1.42).lerp(W(-.26,1.36,PZ+.075),u);ax=Vector((.25,-.35,.75)).lerp(Vector((.05,-.10,-1)),ss(1.3,1.9,t)).normalized();g=FN.hold('r',p,d=(.35,-.60,.55-1.1*u),curl=34,thumb=18,pole=(-1,.4,-.5));tw=.004*math.sin(t*22)*(2.35<t<2.95)
    CG[0].at(g-ax*.018+Vector((tw,0,0)),ax,.062-.006*ss(2.3,2.8,t),ash=.6*(1-u),lit=t<2.45);fx('smoke',CG[0].tip,1.*(1-ss(2.5,2.9,t))+.05);FN.done(t);burning(t,1,.8);flat()
    cam((120.18-.02*t,-.05,H0+1.55),(119.92,1.72,H0+1.32),46,focus=W(-.2,1.6,1.4),fs=3.2,t=t)
def a_write(t):     # writes with the burnt end; the strip is seen from the far side of his hand
    start();fput(t,x=-.12,y=2.0,yaw=0,look=(-4,28),lean=13);FN.hand('l',W(.16,1.50,PZ+.05),d=(-.7,-1,-.1),curl=12);u=min(1,max(0,(t-.3)/2.5));x=.062-.118*u;x=-x;tip=W(-x*1. if 0 else .062-.118*u,PY-.018+.006*math.sin(t*23),PZ+.007+.004*max(0,math.sin(t*11)));ax=Vector((-.30,.45,.75)).normalized()
    g=FN.hold('r',tip+ax*.040,d=(.42,-.78,-.30),tw=55,curl=30,thumb=20,pole=(-1,.5,-.2));CG[0].at(tip+ax*.052,-ax,.052,ash=.35,lit=False);flat();CG[0].a.hide_render=False
    FN.done(t);burning(t,1,.8);cam((120.30-.02*t,-.10,H0+1.42),(119.98,1.62,H0+1.20),42,focus=W(.0,1.42,.98),fs=4,t=t)
HP=[(120.76,-4.12,1.0),(121.5,-3.72,.40),(122.9,-3.2,.05),(123.1,-2.4,.05),(121.9,-1.95,.05),(120.6,-2.15,.05),(119.75,-2.75,.45)]
def crewpos(t,aim=1,d=None):
    crewfill()
    y=CR['young'];who(y,-.55,-2.25,176,look=(0,-8),lean=6,z=0);p=Vector((119.62,-1.62,1.22+.12*aim));HOSE.show(True);dr=d or (W(-.3,1.9,1.5)-p);y.aimhose(HOSE,p,dr,HP);return y
def a_time(t):
    start(False);y=crewpos(t,ss(1.5,1.9,t));y.done(t,seed=1.2,face=dict(browInnerUp=.6));o=CR['old'];who(o,.55,-2.45,170,look=(10-34*ss(.9,1.2,t),-6),lean=1,z=0);up=ss(1.0,1.3,t);o.sides();o.hand('r',o.loc(-.28-.10*up,-.12-.18*up,.95+.62*up),d=o.arm.matrix_world.to_3x3()@Vector((-.1,-.5,1-1.6*(1-up))),curl=8);o.done(t,'s12_04',.45,seed=.4,face=dict(browDown=.25))
    if 'EN' in WANT:ENG.at(119.8,-5.6,0);ENG.lights(t)
    q=CR['third'];who(q,1.75,-2.95,185,look=(0,-6),z=0);q.sides();q.done(t,seed=2)
    cam((120.35+.02*t,.95,H0+1.18),(120.0,-2.2,1.42),34,focus=(120.3,-1.95,1.6),fs=4,t=t)
def smput(t,**k):SM.show(True);SM.stand(119.0,1.80,yaw=k.pop('yaw',28),tail=[(118.95,2.7),(119.25,3.7),(119.7,5.2),(120.0,7.6)],length=8.6,floor=H0,t=t,**k)
def shoehold(sm,k='l'):
    pass
def a_ask(t):       # Would you say the thing?
    start();fput(t,x=-.02,y=2.0,yaw=-24,look=(-30,0),lean=2);FN.hand('l',W(.20,1.52,PZ+.05),d=(-.5,-1,-.1),curl=12);FN.hand('r',FN.arm.matrix_world@Vector((-.31,-.03,FN.pz-.04)),d=(0,0,-1));FN.done(t,'s12_05',.35);burning(t,1,.8);flat(answer=True)
    smput(t,yaw=44,arms='side',look=(18*ss(.2,.6,t),4),lean=2);g=SM.hold('l',W(-.78,1.45,1.18),d=(.5,-.7,.1),curl=40,thumb=24);SHA(g);SM.say('s12_06',t,2.55,seed=.6,browDown=.55,mouthFrown=.2)
    cam((119.62+.02*t,-.62+.03*t,H0+1.50),(119.50,1.85,H0+1.44),40,focus=W(-.7,1.75,1.5),fs=4,t=t)
def SHOE2_at(g,yaw=30):SHOE2.hide_render=False;SHOE2.matrix_world=Matrix.Translation(Vector(g)+Vector((.02,-.05,-.03)))@Matrix.Rotation(math.radians(yaw),4,'Z')
def a_read(t):      # What are you? Still Mister Finley. ... That's a name. It's asking what.
    start(False);o=CR['old'];who(o,.52,.86,158,look=(-4,22*(1-ss(2.9,3.3,t))+2),lean=3);chold(o);o.done(t,'s12_08' if t<4.0 else 's12_09',.5 if t<4.0 else 4.55,seed=.7,face=dict(browDown=.1,browInnerUp=.2))
    cam((119.92+.02*t,2.42-.02*t,H0+1.58),(120.46,.86,H0+1.47),39,focus=(120.5,.95,H0+1.6),fs=2.8,t=t)
def chold(o,dz=0):
    """chief holds the strip in both hands, its face towards him"""
    R3=o.arm.matrix_world.to_3x3();c=o.loc(0,-.36,1.30+dz);n=(R3@Vector((0,.75,.62))).normalized();rt=(R3@Vector((-1,0,0))).normalized();up=n.cross(rt)
    for k,g in(('l',-1),('r',1)):o.hold(k,c+rt*(.095*g),d=tuple(up*.5-rt*.45*g-n*.35),curl=30,thumb=16,pole=(-g,.4,-.8))
    ST.place(Matrix.Translation(c)@Matrix((rt,up,n)).transposed().to_4x4(),burnt=BUR,wet=1,filed=True,bend=.6)
def a_again(t):
    start();fput(t,x=-.12,y=2.0,yaw=8,look=(8,2),lean=2);FN.sides();FN.done(t,'s12_10',.45);burning(t,1,.8);cam((120.18-.02*t,.55,H0+1.55),(119.90,1.95,H0+1.53),46,focus=W(-.1,1.8,1.55),fs=2.8,t=t)
def a_hat(t):
    start(False);o=CR['old'];rd=1-ss(2.3,2.7,t);who(o,.52,.86,158,look=(-4+5*math.sin(min(t,2.2)*2.6)*rd,20*rd+3),lean=3);u=ss(2.2,3.6,t);chold(o)
    head=o.arm.matrix_world@Matrix.Translation(o.pos('head'))@o.glob('head').to_4x4()@Matrix.Translation(-o.head['head'])@o.hrest;k=ss(2.75,3.6,t);hr=ss(2.1,2.7,t)
    q0=head@Vector((-.135,-.02,.01));dn=o.loc(-.17,-.36,1.27)
    if hr>0:
        h1=Matrix.Translation(dn)@head.to_3x3().normalized().to_4x4()@Matrix.Diagonal((.93,.93,.90,1));lift=Vector((0,0,.16*math.sin(math.pi*min(1,k*1.15)) if k<.87 else 0));HM=head.lerp(h1,k);HM.translation+=lift;gp=HM@Vector((-.135,-.02,.01));st_=o.loc(-.20,-.36,1.30);o.hold('r',st_.lerp(gp,hr),d=(o.arm.matrix_world.to_3x3()@Vector((.3,-.5,.8-.6*k))),curl=30,thumb=18,pole=(-1,.4,-.6))
    o.done(t,'s12_11',4.0,seed=1.6,face=dict(browInnerUp=.45*ss(2.0,2.8,t)),helmet=False)
    o.helmet_at(HM if hr>0 else head)
    cam((119.92+.02*t,2.42-.05*t,H0+1.58),(120.46,.86,H0+1.47),39,focus=(120.5,.95,H0+1.6),fs=2.8,t=t)
def a_cry(t):
    start(False);crewfill(75);y=CR['young'];who(y,-.55,-2.25,176,look=(0,12+3*math.sin(t*1.4)),lean=6,z=0);R3=y.arm.matrix_world.to_3x3();p=y.loc(.02,-.36,1.24);d=R3@Vector((.35,-1,.25));HOSE.show(True);sb=.010*abs(math.sin(t*5.5))*ss(.9,1.4,t);p.z+=sb
    HOSE.nozzle(p+d.normalized()*.24,d);HOSE.path([p+d.normalized()*q for q in(-.16,-.10,-.02,.05,.10)]);dn=d.normalized()
    for k,q in(('r',.09),('l',-.08)):y.hold(k,p+dn*q,d=tuple(dn+Vector((0,0,-.3))),curl=55,thumb=30,pole=((1 if k=='l' else -1),.6,-.7))
    c=ss(.5,1.3,t);y.done(t,seed=1.1,face=dict(browInnerUp=.95*c,mouthFrown=.85*c,eyeSquint=.6*c,mouthPucker=.15*c,jawOpen=.05*c*(1+math.sin(t*11)),mouthShrugLower=.5*c));q=y.arm.matrix_world@Matrix.Translation(y.pos('head'))@y.glob('head').to_4x4()@Matrix.Translation(-y.head['head'])
    if 'EN' in WANT:ENG.at(119.8,-5.6,0);ENG.lights(t,False)
    cam((119.74+.02*t,-.72,1.62),(119.50,-2.2,1.38),36,focus=(119.46,-2.1,1.6),fs=2.8,t=t)
def a_five(t):      # the clock on the facade starts to strike
    global CK
    CK=(4,59+min(1,ss(.42,.50,t)+.12*math.sin((t-.5)*40)*math.exp(-(t-.5)*14)*(t>.5)));start(False);CK=(4,58);cam((121.3,-1.0+.03*t,H0+1.9),(120,3.95,5.62),66,focus=(120,3.95,5.7),fs=5.6,t=t)
def clerk(t,x=.68,y=1.98,yaw=-6,**k):CLK.show(True);CLK.put(120+x,y,yaw,z=H0,**k);CLK.simmer(t,.4)
def a_slide(t):     # without looking up the clerk slides him a second shoe. It is the same foot
    start(False);flat(x=.20,y=1.34,answer=True);u=ss(.55,1.75,t);clerk(t,x=.62,y=1.95,yaw=-14,lean=6+8*u,look=(6,24));sx_=.10-.30*u;SHOE2.hide_render=False;SHOE2.matrix_world=Matrix.Translation(W(sx_,1.50,PZ))@Matrix.Rotation(math.radians(-80),4,'Z')
    CLK.hand('r',W(sx_+.15,1.56,PZ+.055),d=(-1,-.25,-.15),curl=12,pole=(-.4,.4,-1));CLK.hand('l',W(.44,1.50,PZ+.035),d=(-.2,-1,-.1),curl=14);CLK.apply(talkface(None,t,0,.7))
    smput(t,yaw=52,look=(6,24*ss(.9,1.4,t)),lean=4);g=SM.hold('l',W(-.70,1.42,1.16),d=(.5,-.7,.1),curl=40,thumb=24);SHA(g);SM.apply(talkface(None,t,0,2.2,browDown=.4,browInnerUp=.2*u))
    cam((119.98+.02*t,-1.10+.04*t,H0+1.62),(119.80,1.65,H0+1.28),37,focus=W(-.05,1.5,1.05),fs=4.5,t=t)
def SHA(g,yaw=30,**k):SHOE3.hide_render=False;SHOE3.matrix_world=Matrix.Translation(Vector(g)+Vector((.02,-.05,-.03)))@Matrix.Rotation(math.radians(yaw),4,'Z')
def a_enough(t):
    start(False);u=ss(.35,.62,t)*(1-.25*ss(1.7,2.1,t));smput(t,yaw=34,arms='rage',u=u,look=(-6,6-12*u),lean=2+4*u,z=1.0+.22*u);SM.say('s12_07',t,.55,seed=.3,browDown=.9*u,noseSneerLeft=.6*u,noseSneerRight=.6*u,jawOpen=.25*u*(.55<t<1.55))
    SHA(SM.grip('l'),50);SHOE2.hide_render=False;SHOE2.matrix_world=Matrix.Translation(SM.grip('r')+Vector((-.02,-.05,-.03)))@Matrix.Rotation(math.radians(10),4,'Z');sh=ss(.5,.7,t)*(1-ss(1.4,1.8,t));cam((119.66+.01*t,-.10,H0+1.50),(119.02,1.75,H0+1.62+.16*u),33,focus=W(-.95,1.6,1.7),fs=3.2,t=t,shake=.5*sh)
def a_gnomes(t):    # they suck in the hose like one long noodle, from the nozzle to the truck
    start(False);crewpos(t,1).done(t,seed=1.2,face=dict(browInnerUp=.7,jawOpen=.10*ss(1.8,2.4,t)));p=Vector((119.62,-1.62,1.34));dr=(W(-.3,1.9,1.5)-p).normalized();u=min(1,max(0,(t-1.55)/3.5));b=1-.985*u**1.15;C=HOSE.path(HP+[p-dr*.75,p-dr*.42,p-dr*.20,p-dr*.10],0,b)
    o=CR['old'];who(o,.55,-2.80,170,look=(-30*ss(1.6,2.2,t)+10,-2+14*ss(1.6,2.2,t)),z=0);o.sides();o.done(t,seed=.4);q=CR['third'];who(q,1.9,-2.95,185,look=(20,8),z=0);q.sides();q.done(t,seed=2);ENG.at(119.8,-5.6,0);ENG.lights(t)
    e=C[-1];d=C[-8]-C[-1];h=math.degrees(math.atan2(d[0],-d[1]));GN.clear();rr=random.Random(6)
    for i in range(20):
        la=i//2*.17;sd=1 if i%2 else -1;s0=(t-.05-la)*3.5;pa=[(120+.45*sd,4.6),(119.6+.25*sd,1.4),(119.2+.3*sd,-1.7),(119.75+.2*sd,-2.3)];L_=[math.dist(pa[j],pa[j+1]) for j in range(3)];ar=sum(L_)
        if s0<0:continue
        if s0<ar or t<1.55:
            s1=min(s0,ar-.35*(i//4));j=0
            while j<2 and s1>L_[j]:s1-=L_[j];j+=1
            k=min(1,max(0,s1/L_[j]));x=pa[j][0]+(pa[j+1][0]-pa[j][0])*k;y=pa[j][1]+(pa[j+1][1]-pa[j][1])*k;yw=math.degrees(math.atan2(pa[j+1][0]-pa[j][0],-(pa[j+1][1]-pa[j][1])));GN.set(i,x,y,yw,z=stepz(y),pose='run',ph=s0*7.5)
        else:       # round the end of the hose, the first two have it in their mouths
            r_=.10+.34*((i//2)%4)+.12*(i//8);a_=math.radians(h);fw=Vector((math.sin(a_),-math.cos(a_)));sd_=Vector((-fw.y,fw.x))
            bk=.30+.30*(i//2) if i>1 else .16;x=e[0]-fw.x*bk*.8+sd_.x*sd*(.10+.17*((i//2)%3));y=e[1]-fw.y*bk*.8+sd_.y*sd*(.10+.17*((i//2)%3));GN.set(i,x,y,h,z=stepz(y),pose='chew' if i<6 else 'run',ph=t*14+i if i<6 else t*20+i)
    cam((117.55+.10*t,.75,H0+1.35),(120.75,-2.75,.62),30,focus=(120.3,-2.2,.7),fs=5.6,t=t)
def nfin(t,x=-.98,y=2.18,yaw=34,look=(14,6)):fput(t,x=x,y=y,yaw=yaw,look=look,lean=2);FN.sides();FN.done(t);burning(t,1,.8)
def a_step(t):      # the notary steps up, cracks his beautiful knuckles, lifts the stamp; the fingers go
    start();nfin(t);flat(answer=True);w=1-ss(0,1.0,t);yl=ss(3.95,4.15,t)*(1-ss(5.2,5.5,t));yh=ss(3.95,4.15,t);x=.10+1.5*w;st_=math.sin(t*7.5)*(t<1.0)
    who(NOT,x,2.02-.0*w,-64*w,look=(0,8+10*ss(2.9,3.2,t)*(1-yl)-10*yl),lean=2-4*yl,legs=(14*st_,6));A_=NOT.arm.matrix_world
    ck=ss(1.05,1.35,t)*(1-ss(1.95,2.2,t));pu=.5*(1-math.cos(min(1,max(0,(t-1.4)/.25))*math.pi))*(1-ss(1.75,1.95,t));kn=.18*ss(2.95,3.25,t)+.82*ss(3.55,4.3,t);NOT.noodle(kn,'r',t=t,floor=H0+PZ);NOT.noodle(.0+.95*ss(4.1,4.6,t),'l') if 0 else None
    NOT.nk['l']=ss(4.0,4.6,t);up=ss(2.15,2.75,t);H=A_@Vector((-.17,-.40,NOT.pz+.36+.05*yl));low=W(.02,1.62,PZ+.03) if w<.05 else A_@Vector((-.28,-.06,NOT.pz-.03))
    STM.show(True)
    if ck>.02:
        for k,g in(('l',1),('r',-1)):rest=A_@Vector((.30*g,-.05,NOT.pz-.03));p=rest.lerp(A_@Vector((.055*g,-.36-.09*pu,NOT.pz+.30)),ck);NOT.hand(k,p,d=A_.to_3x3()@Vector((-.75*g,-.55-.3*pu,.25*(1-ck)-.1)),curl=20-14*pu,pole=(g,.3,-.4))
        STM.put(W(-.20,1.36,PZ+.0),(0,0,1),20);NOT.apply(talkface(None,t,0,.8,mouthPress=.2))
    elif t<2.1:NOT.sides();STM.put(W(-.20,1.36,PZ),(0,0,1),20);NOT.apply(talkface(None,t,0,.8))
    else:
        if w<.05:NOT.hand('l',A_@Vector((.30,-.12-.2*yh,NOT.pz+.0+.36*yh)),d=A_.to_3x3()@Vector((.1,-.6,-.8+.9*yh)),curl=14)
        p0=W(-.20,1.36,PZ);P=p0.lerp(H,up);NOT.grab('r',STM,P,(0,0,1))
        NOT.say('s12_02',t,4.05,seed=.8,browInnerUp=.6*ss(3.0,3.3,t),eyeWide=.6*ss(3.0,3.3,t),jawOpen=.55*yl) if t>3.9 else NOT.apply(talkface(None,t,0,.8,browInnerUp=.6*ss(3.0,3.3,t),eyeWide=.5*ss(3.0,3.3,t)))
        q=(t-4.15)/.75
        if q>0:
            a=NOT.strand('r',0);b=NOT.strand('r',.97);fl=W(.02,1.44,PZ)
            if q<1:STM.put(NOT.strand('r',.97*q*q),(math.sin(q*5)*.35,.25,1))
            else:f=min(1,(q-1)*.75/.16);z=b.z+(fl.z-b.z)*f*f;STM.put(Vector((b.x,b.y,z)).lerp(Vector((fl.x,fl.y,z)),f),(1,.15,.02+(1-f)*.6),0);STM.e.location.z+=0
            if q>=1 and f>=1:STM.put(fl+Vector((-.04,0,.030)),(1,.15,.03),0)
    cam((120.20-.02*t,-.72+.05*t,H0+1.50),(119.88,1.85,H0+1.36),38,focus=W(.08,1.8,1.45),fs=4,t=t)
def a_bite(t):
    start(False);flat(answer=True);who(NOT,.10,2.02,0,look=(-4,26-24*ss(.75,1.0,t)),lean=6);NOT.noodle(1,'lr',t=t,floor=H0+PZ);A_=NOT.arm.matrix_world
    for k,g in(('l',1),('r',-1)):NOT.hand(k,A_@Vector((.27*g,-.34,NOT.pz+.40)),d=A_.to_3x3()@Vector((-.1*g,-.8,-.1)),curl=14)
    STM.show(True);STM.put(W(-.02,1.44,PZ+.030),(1,.15,.03));NOT.say('s12_03',t,.85,seed=.9,browDown=.2);cam((120.32-.02*t,.10,H0+1.50),(120.08,1.95,H0+1.40),40,focus=W(.1,1.85,1.55),fs=3,t=t)
def a_butt(t):      # stamp in teeth. Thunk
    start(False);NOT.noodle(1,'lr',t=t,floor=None);NOT.bite(STM);STM.show(True);NOT.show(True);k=-.10*ss(.25,.75,t)*(1-ss(.85,.9,t))+1.0*(min(1,max(0,(t-.88)/.17))**2)-1.0*ss(1.95,2.75,t)
    h=NOT.butt(120+.02,1.98,0,PZ+.008,1);NOT.butt(120+.02,1.98,0,PZ+.008,k);NOT.arm.matrix_world=Matrix.Translation((0,0,H0))@NOT.arm.matrix_world;NOT.inv=NOT.arm.matrix_world.inverted();j=math.exp(-max(0,t-1.05)*9)*(t>1.05)
    ST.place(Matrix.Translation((h.x-.060,h.y-.004,H0+PZ+.006+.012*j*abs(math.sin(t*50))))@Matrix.Rotation(math.pi,4,'Z'),burnt=BUR,wet=1,answer=True,filed=t>1.05,bend=.3);NOT.apply(talkface(None,t,0,.9,browDown=.9,eyeSquint=.7*(k>.4)));NOT.bite(None)
    cam((121.25-.03*t,.10,H0+1.42),(119.98,1.66,H0+1.27),33,focus=W(.02,1.6,1.15),fs=4.5,t=t,shake=1.2*j)
def a_filed(t):
    start(False);flat(x=0,y=1.42,yaw=0,answer=True,filed=True) if 0 else None;M=Matrix.Translation(W(0,1.42,PZ+.006))@Matrix.Rotation(math.pi,4,'Z');ST.place(M,burnt=BUR,wet=1,answer=True,filed=True,bend=.3);c=M@Vector((.0635,.0082,.0));n=Vector((0,.10,.19));cam(c+n+Vector((.002*t,0,0)),c,135,focus=c,fs=5.6,t=t)
# ================= scene 13
PKT=[]
def packet():
    m=mat('pkt',color=(.62,.60,.55),rough=.5,coat=.3);r_=mat('pktr',color=(.45,.03,.02),rough=.45,coat=.3);b=box('pk',-.028,.028,-.011,.011,0,.058,m,.001);b2=box('pk2',-.0283,.0283,-.0113,.0113,.012,.040,r_,.001);l=box('pkl',-.0285,.0285,-.0115,.0115,0,.026,m,.001);c=[cyl('pkc',.0040,.006,.066,-.018+.009*i,0,filt,10) for i in range(5)]
    for o in(b2,*c):o.parent=b
    for o in(b,b2,l,*c):PEOPLE.append(o);o.pass_index=2
    PKT.extend([b,l,b2,*c])
if 'KID' in WANT and not PKT:packet()
def z_kid(t):       # does it hurt?
    start();FN.put(119.62,.12,30,sit=True,z=H0-.45+.575-FN.pz-.19+.10,lean=8,look=(32,8+2*math.sin(t*.8)));A_=FN.arm.matrix_world;cl=ss(5.0,5.35,t)
    g=FN.hold('l',A_@Vector((.16,-.42,FN.pz+.30)),d=A_.to_3x3()@Vector((-.35,-.75,.35)),curl=38,thumb=20);FN.hand('r',A_@Vector((-.17,-.44,FN.pz+.13)),d=A_.to_3x3()@Vector((.1,-1,-.3)),curl=16)
    n=(A_.to_3x3()@Vector((.25,-.9,.3))).normalized();up=(Vector((0,0,1))-n*n.z).normalized();rt=up.cross(n)*-1;M=Matrix.Translation(g+up*-.030+n*.004)@Matrix((rt,-n,up)).transposed().to_4x4()
    for o in PKT:o.hide_render=False
    PKT[0].matrix_world=M;PKT[1].matrix_world=M@Matrix.Translation((0,.0115,.056))@Matrix.Rotation(-math.radians(118*(1-cl)),4,'X')@Matrix.Translation((0,-.0115,0))
    FN.done(t,'s13_05' if t<3 else 's13_07',2.05 if t<3 else 5.35);burning(t,1,.8);mcig(0,L=.07,ash=.6,off=(.012,0),sp=.25)
    ln,of=('s13_04',.40) if t<2.6 else('s13_06',3.15);e=(119.85,-.05,H0+1.05);pk=(g.x,g.y,g.z);KIDC.show(True);u=ss(2.75,3.05,t)*(1-ss(4.95,5.3,t));KIDC._s=.60;[o.__setattr__('hide_render',True) for o in PL]
    KIDC.pose(120.60,.06,yaw=-62,z=H0-.30,s=.60,t=t,mouth=bear.mouth_of(ln,t,of)*.5,look=e if t<2.6 or t>5.5 else pk,lid=max(.40,blink(t,1.6)),brow=-.8,r=dict(q=(-.42,-.66,.60+.10*u),d=(-.2,-.9,.3),open=.35*u) if u>.02 else None)
    Mk=Matrix(np.asarray(KIDC.mat()).tolist())
    for o,L in BOW:o.matrix_world=Mk@L;o.hide_render=False
    cam((120.62-.02*t,-2.55+.03*t,H0+.84),(120.13,.10,H0+.55),42,focus=(120.1,0,H0+.7),fs=4,t=t)
def z_eelw(t):      # Eel alone on the steps at the end of the day
    start(False);ES(t);cam((123.2-.05*t,-4.4+.05*t,1.10),(120.55,.5,1.42),55,focus=(120.3,.2,1.6),fs=5.6,t=t)
PG={}
def plug(k,M,d,r,b):
    # batter filling the end of the sleeve, so no empty cuff shows
    if k not in PG:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1);o=bpy.context.object;[setattr(p,'use_smooth',True) for p in o.data.polygons]
        for v in o.data.vertices:v.co*=1+.06*math.sin(v.co.x*7+1)*math.sin(v.co.y*6)+.05*math.sin(v.co.z*9+v.co.x*4)
        m=EE._fry[0];o.data.materials.append(m);PG[k]=o
    o=PG[k];o.hide_render=False;o.matrix_world=Matrix.Translation(M@EE.pos('hand_'+k)+d*b)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r*.9,.07,1))
def ES(t,**k):
    [o.__setattr__('hide_render',True) for o in PL]
    EE.show(True);EE.put(120.2,.16,14,sit=True,z=H0-.30-.27-EE.pz+.40,lean=10);bear.fried(EE,True);M=EE.arm.matrix_world
    for s,x in(('l',1),('r',-1)):
        d=Vector((0,-.7,-.7));w=lambda:(M@EE.pos('hand_'+s)-M@EE.pos('lowerarm_'+s)).normalized()
        for _ in range(5):EE.hand(s,M@Vector((x*.20,-.40,EE.pz+.15)),d=d,curl=16);d=w().lerp(Vector((0,-.6,-.8)),.25)
        plug(s,M,w(),.042,-.01)
    EJ.pose(t,**k)
def z_eelc(t):
    start(False);b=max(0,1-abs(t-2.72)/.20,.0);ES(t,lid=.44+.56*b,pitch=2);e=eyeof(EE,1);cam(e+Vector((.34-.01*t,-1.10+.03*t,.05)),e+Vector((.02,.10,-.05)),52,focus=e,fs=2.8,t=t)
SH_12=[('tear',5.8,a_tear,'EE'),('wet',2.6,a_wet,''),('pen',2.8,a_pen,'EE'),('snap',4.3,a_snap,'DA'),('last',3.3,a_last,''),('write',3.1,a_write,''),('step',6.4,a_step,'NO'),('bite',2.4,a_bite,'NO'),('five',1.5,a_five,''),('time',2.4,a_time,'CR,EN'),('ask',5.4,a_ask,'SM,SHOE'),('slide',2.8,a_slide,'SM,SHOE,CL'),('enough',2.6,a_enough,'SM,SHOE'),('gnomes',5.8,a_gnomes,'CR,EN,GN'),('butt',2.8,a_butt,'NO'),('filed',1.8,a_filed,''),('read',7.0,a_read,'CR'),('again',2.2,a_again,''),('hat',6.0,a_hat,'CR'),('cry',4.0,a_cry,'CR,EN')]
SH_13=[('kid',7.9,z_kid,'KID'),('eelw',7.6,z_eelw,'EE'),('eelc',5.9,z_eelc,'EE')]
NEED={n:w for n,s,f,w in SH_12+SH_13};begin([(n,s,f) for n,s,f,w in SH_12+SH_13])
