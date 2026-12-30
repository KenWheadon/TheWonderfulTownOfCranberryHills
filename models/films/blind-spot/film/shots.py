D9=(.75,.12,-150)                 # the doctor beside him
E0=(.25,2.78,.075)                # where the eye comes to rest
K2=(-.95,-1.55)                   # Bean Can Woman later on
def hop(t,p=.42):q=(t%p)/p;return .16*4*q*(1-q)
def s_walk(t):
    base();d=.70*t;y=1.9-d;ph=2*math.pi*d/.62;walk(E,EX,y,0,d,L=.62,lift=.07,lean=3);bear();lk=ss(2.2,2.7,t)-ss(3.4,4.0,t)*1.7;E.done(t,'e1' if t<2.7 else 'e2',.45 if t<2.7 else 2.95,head=(.03+.02*math.sin(ph),.27+.008*math.sin(ph+1),.012*math.sin(ph/2)),yaw=26*lk,pitch=3);cam((EX+.42,y-2.05,1.62),(EX+.03,y,1.60),40,focus=(EX,y-.25,1.72),fs=2.6,t=t)
def s_door(t):
    T=1.75;base();d=min(t,T)*.80;x=-1.80-d;walk(E,x,0,-90,d,L=.62,lift=.07,lean=3,amp=1-ss(T-.15,T+.15,t));B_=bear();b=ss(T-.02,T+.05,t);w=b*math.exp(-max(0,t-T)*7)*math.cos(max(0,t-T)*26);E.done(t,head=(.03-.11*b-.05*w,.27+.02*w,0),pitch=2-9*b+9*w,roll=5*w,open=.10*b*(t<T+.2),lid=.44+.4*b*(t<T+.35))
    cam((.55,-3.05,1.45),(-2.95,-.05,1.90),30,focus=(-3.0,0,1.7),fs=4,t=t,shake=.5*b*math.exp(-max(0,t-T)*9))
def atdesk(t,say=None,off=0,**k):
    stand(CX+RX,RY,RYAW);B_=bear();kk=dict(head=(0,.27+br(t),0),pitch=8);kk.update(k);E.done(t,say,off,**kk);return B_
def s_desk(t):
    base('clinic',clerk=True);atdesk(t,'e3',1.75);clerk(CX+KX,KY,KYAW,t,'k2',.35,look=(0,2+14*(1-ss(.0,.3,t))));u=ss(1.5,2.5,t);cam(P(1.05,.05,1.55),P(-1.12,-1.62,1.17),30,focus=P(-1.2,-1.6,1.4),fs=5,t=t)
def s_reason(t):
    base('clinic',clerk=True);atdesk(t);clerk(CX+KX,KY,KYAW,t,'k3',.30,look=(0,1),browInnerUp=.2);cam(P(-.42,-1.95,1.62),P(KX+.02,KY,1.32),46,focus=P(KX,KY-.05,1.38),fs=2.8,t=t)
def s_two(t):
    base('clinic',clerk=True);atdesk(t,'e4',.50,yaw=6*math.sin(t*.8));clerk(CX+KX,KY,KYAW,t);cam(P(-1.62,-1.72,1.68),P(RX-.02,RY-.02,1.69),36,focus=E.fh.H@Vector((0,-.12,0)),fs=2.6,t=t)
def s_food(t):
    base('clinic',clerk=True);atdesk(t);u=ss(.15,.55,t)-ss(1.9,2.2,t);clerk(CX+KX,KY,KYAW,t,'k4',.65,look=(-16*u,2),side=-9*u,browDown=.35);cam(P(-.78,-1.62,1.52),P(KX+.0,KY+.02,1.33),50,focus=P(KX,KY-.05,1.38),fs=3.2,t=t)
GNOT=(CX+RX+.55*math.sin(D2(RYAW))*-1,RY+.55*math.cos(D2(RYAW)),RYAW);NCAM=((RX-2.0*math.cos(D2(RYAW)),RY-2.0*math.sin(D2(RYAW)),1.45),(RX,RY,1.42),31)
def s_noticed(t):
    base('clinic',clerk=True);atdesk(t,'e5',.55);h=2.0*hop(t+.1,.55);cam(P(*NCAM[0]),P(*NCAM[1]),NCAM[2],focus=E.fh.H@Vector((0,-.12,0)),fs=5,t=t)
PUP=(-1.30,-1.56)
def s_beans(t):
    base('clinic',clerk=True);T0=3.95;dn=ss(1.15,1.75,t)-ss(T0-.1,T0+.45,t);stand(CX+RX,RY,RYAW,lean=42*dn,arms=dn<.05);bear()
    if dn>=.05:
        for k,g in(('l',1),('r',-1)):E.reach(k,(.33*g,.02,E.pz-.02),pole=(g*.4,1,.4),hand=(.1*g,.3,-.9));E.curl(k,25)
    c=E.arm.matrix_world@E.pos('neck_01');tg=P(PUP[0]+.10,PUP[1]-.06,.30);f=(E.arm.matrix_world.to_3x3().inverted()@(tg-c));s=sn(t,1.6,2.0,4.6);E.done(t,'e6',2.05,head=(.0*(1-dn)+(-f.y-.30)*dn,.27*(1-dn)+(f.z+.02)*dn,f.x*dn),pitch=8+30*dn,sniff=s,lid=.44-.1*dn,stretch=1.0)
    clerk(CX+KX,KY,KYAW,t,'k5',4.0,look=(10*dn,8+16*dn-26*ss(3.7,4.0,t)*0));q=Vector((math.sin(D2(KYAW)),-math.cos(D2(KYAW)),0));PU.drip(P(*PUP),t+.55,P(KX,KY,.80)+q*.27,every=.085);u=ss(T0+.15,T0+1.25,t);RUG.W=.74;RUG.at(P(-2.12,-2.42),P(-.35,-.55),2.35*u+.02,L=2.35);u and PU.cover(P(-2.12,-2.42),P(-.35,-.55),2.35*u);cam(P(.12,-.62,.50),P(-1.25,-1.62,.50),30,focus=P(PUP[0],PUP[1],.2),fs=5,t=t)
DY=(.42,-3.50,172)
def s_chart1(t):
    base('clinic',doc=True);stand(CX+SX,SY,6);B_=bear();E.done(t,head=(0,.27+br(t),0));u=ss(.1,.6,t);doc(CX+DY[0],DY[1],DY[2],t,'d1',.55,look=(-6,2),rh=(P(.62+.26*u,-3.72-.12*u,1.45+.42*u),(.6,-.4,.2)),swing=sway(t,.6));cam(P(-.42,2.75,1.86),P(.42,-1.2,1.52),38,focus=P(.8,-3.9,1.6),fs=5.6,t=t)
def s_e1(t):
    base('clinic');stand(CX+SX,SY,6);bear();E.done(t,'e7',.55,head=(.02,.27+br(t),0),pitch=4,lid=.44+.26*ss(.1,.4,t)*(1-ss(1.9,2.2,t)));cam(P(.62,-.62,1.70),P(SX+.03,SY-.1,1.66),46,focus=E.fh.H@Vector((0,-.12,0)),fs=2.6,t=t)
def s_chart2(t):
    base('clinic',doc=True);E.show(False);BG.hide_render=True;u=ss(.0,.5,t);doc(CX+DY[0],DY[1],DY[2],t,'d2',.35,look=(-4,2),rh=(P(.86,-3.86,1.87-.17*u),(.6,-.4,.0)),swing=sway(t,.8));cam(P(.62,-1.35,1.55),P(.84,-4.1,1.50),42,focus=P(.9,-3.9,1.5),fs=4,t=t)
def s_e2(t):
    base('clinic');stand(CX+SX,SY,6,lean=4);bear();E.done(t,'e8',.50,head=(.08,.25+br(t),0),pitch=6,lid=.62);cam(P(-.42,-.05,1.74),P(SX+.02,SY-.16,1.68),58,focus=E.fh.H@Vector((0,-.12,0)),fs=2.6,t=t)
def s_chart3(t):
    base('clinic',doc=True);doc(CX+DY[0],DY[1],DY[2],t,'d3',.25,look=(-4-22*ss(1.7,2.2,t),2+16*ss(1.7,2.2,t)),rh=(P(.84,-3.84,1.62-.22*ss(0,.4,t)),(.6,-.3,-.3)),swing=sway(t,.7));u=ss(1.45,2.25,t);bx,by=1.98,-2.72;stand(CX+bx,by,-28,lean=26*u,arms=False);E.sides();bear();c=E.arm.matrix_world@E.pos('neck_01');tg=P(1.42,-3.80,1.16);f=E.arm.matrix_world.to_3x3().inverted()@(tg-c);E.done(t,'e9',2.95,head=(-.25*(1-u)+(-f.y)*u,.27*(1-u)+f.z*u,f.x*u),pitch=6+2*u,yaw=-2*u,lid=.44+.22*u-.24*ss(2.6,2.8,t),stretch=1.)
    cam(P(.70,-1.55,1.46),P(1.0,-4.1,1.36),36,focus=P(1.1,-4.0,1.3),fs=4.5,t=t)
def dangle(k,u,t,a=.2,roll=0):
    p=DR.strand(k,u);q=DR.strand(k,max(0,u-.25));ax=(q-p).normalized();ax=(ax+Vector((0,0,1.2))).normalized();BT.show();BT.put(p-ax*.13*BT.k,ax,roll)
def s_diag(t):
    base('clinic',doc=True,eel=False);u=ss(.1,.7,t);doc(CX+D9[0],D9[1],D9[2],t,'d4',.65,look=(0,2),rh=(P(.40,.56,1.12+.32*u),(-.5,.5,.2)),swing=sway(t,.7));dangle('r',.80,t,roll=math.degrees(math.atan2(-.55,-.9))+190);cam(P(-.06,1.62,1.58),P(.60,.30,1.385),33,focus=P(.45,.5,1.4),fs=4,t=t)
def s_hold(t):
    base('clinic',doc=True);w=1+.9*ss(1.5,2.0,t);tl=ss(.0,.3,t);stand(CX+SX,SY,0,lean=-6);bear();E.done(t,'e10',1.85,head=(-.02,.27,0),pitch=-56*tl,lid=.30);sx=.16*math.sin(t*6.3)*w*.6;sy=.10*math.cos(t*5.1)*w*.6;doc(CX+.46,.44,-160,t,'d5',.35,look=(0,-4),lean=8,up=.33,rh=(P(.29+sx*.5,.93+sy*.5,2.36),(0,.6,.2)),swing=(-1.6*math.cos(t*6.3)*w*.45,1.3*math.sin(t*5.1)*w*.45,0),browDown=.4);dangle('r',.78,t,roll=90);cam(P(-1.85,.30,1.70),P(.30,.66,1.72),33,focus=P(.3,.7,1.8),fs=5,t=t)
def s_drop(t):
    T1=.85;T2=1.95;base('clinic');stand(CX+SX,SY,0,lean=-4);bear();b=ss(T1,T1+.05,t)-ss(T1+.16,T1+.34,t);j=(t>T1+.45)*(t<T2)*.0016*math.sin(t*95);g=t>=T2;lk=ss(1.35,1.45,t)*8;E.done(t,head=(-.02,.27,0),pitch=-24,lid=.30+.45*b if not g else .30+.70*ss(T2+.22,T2+.36,t),low=.18-.2*b+(.0 if not g else .55*ss(T2+.22,T2+.36,t)),gaze=(lk*math.sin(t*9),0));q=eyew(0);H3=E.fh.H.to_3x3().normalized();out=H3@Vector((.9,-.42,.05))
    nz=q+Vector((.030,-.014,.074+.03*ss(T1+.05,T1+.4,t)));BT.show(t<T1+.4);BT.put(nz+Vector((.003*math.sin(t*7),0,.002*math.sin(t*9))),(.12,-.05,1),200)
    if t<T1:sw=ss(.12,.60,t);DP.hide_render=False;DP.matrix_world=Matrix.Translation(nz.lerp(q+Vector((.026,-.012,.018)),max(0,(t-.62)/(T1-.62))**1.6)+Vector((0,0,-.010*sw)))@Matrix.Scale(.15+1.45*sw,4)
    if g:
        gone(0);z=t-T2;p=q+out*(.030*ss(0,.12,z)+.05*z)+Vector((0,0,-4.9*max(0,z-.10)**2));ball(0,p,d=out,roll=6*max(0,z-.1),ax=H3@Vector((0,0,1)).cross(Vector((0,0,1))) if False else (0,1,0),k=1.26)
    else:E.fh.eyes[0]['o'].matrix_world=Matrix.Translation(out*j)@E.fh.eyes[0]['o'].matrix_world
    if T1<t<T2:FA.at(t,[(T1,.05,q+Vector((.03,0,.02)),.02,6,.0016,'c')])
    cam(q+H3@Vector((.37-.01*t,-.23,.05)),q+Vector((0,-.004,-.006)),72,focus=q+H3@Vector((.03,-.01,0)),fs=5.6,t=t*.3)
def s_work(t):
    T=.55;base('clinic',doc=True);stand(CX+SX,SY,0);bear();u=1-ss(.1,.5,t);g=t>=T;E.done(t,head=(0,.27,0),pitch=-20*u,yaw=0,lids=(1,.40 if not g else .4+.6*ss(T+.1,T+.24,t)),low=.18+.55*g);gone(0);q=eyew(1);dn=ss(T+.25,T+.55,t)-ss(1.75,2.05,t)
    if g:
        gone(1);z=t-T;zz=q.z-4.9*z*z;fl=RB;TF=math.sqrt((q.z-fl)/4.9);p=q+Vector((-.10*min(1,z*3),-.16*min(1,z*2),0));p.z=zz if z<TF else fl+.30*abs(math.sin(min(1,(z-TF)/.42)*math.pi))*(z<TF+.42)+.08*abs(math.sin(min(1,(z-TF-.42)/.22)*math.pi))*(TF+.42<z<TF+.64);p.y-=.10*max(0,min(z,1.6)-TF);ball(1,p,d=(-.7,-.6,.2),roll=2.2*min(z,1.0),k=1.9)
    doc(CX+D9[0]+.05,D9[1]+.38,-128,t,'d6',1.95,look=(6*dn,4+26*dn),lh=(P(.62,.36,1.28),(-.5,.1,.0)),swing=sway(t,.4));dangle('l',.8,t,roll=200);cam(P(-.10,-1.62,1.55),P(.46,.75,1.42),40,focus=E.fh.H@Vector((0,-.1,0)),fs=5,t=t)
def s_shoes(t):
    base('clinic');stand(CX+SX,SY,0);bear();E.done(t,lid=1,low=.7);gone(0,1);h=math.sin(math.pi*max(0,min(1,(t-1.9)/.28)))+math.sin(math.pi*max(0,min(1,(t-2.25)/.28)));E.R['foot_l']=E.R.get('foot_l',Matrix.Identity(3))@Matrix.Rotation(D2(-20*h),3,'X');E.done(t,lid=1,low=.7);gone(0,1);w=1-ss(0,.35,t);cam(P(.40,.24,.085),P(.25,1.0,.30),20,focus=P(.3,.85,.12).lerp(P(.3,.42,.1),1-ss(.1,.6,t)),fs=1.6,t=t,roll=26*w*math.cos(t*9)*math.exp(-t*3))
def s_eat(t):
    base('clinic');cp=P(-.02,.10,.09);a=ss(.0,.75,t);b=ss(1.75,2.12,t);stand(CX+SX,SY,14,lean=18+40*a+4*b,arms=False);bear()
    for k,g in(('l',1),('r',-1)):E.reach(k,(.36*g,.04,E.pz-.02),pole=(g*.4,1,.4),hand=(.1*g,.3,-.9));E.curl(k,25)
    c=E.arm.matrix_world@E.pos('neck_01');tg=(P(.10,.45,.95).lerp(P(.02,.40,.62),a)).lerp(cp+Vector((.0,.23,.055)),b);f=E.arm.matrix_world.to_3x3().inverted()@(tg-c);op=1.25*ss(1.62,1.85,t)*(1-ss(2.14,2.24,t));E.done(t,'e12',.45,open=op,head=(-f.y,f.z,f.x),pitch=30+22*a-34*b,sniff=sn(t,.0,.5,4.6),lid=1,low=.7);gone(0,1);cam(cp,cp.lerp(P(.05,.5,.80),1)+Vector((0,0,-.25*b)),20,focus=E.fh.tip(),fs=2.8,t=t)
def s_salty(t):
    base('clinic',doc=True);stand(CX+SX,SY,0);bear();sw=None if t<.75 else 1.05-.95*ss(.75,1.3,t);E.done(t,'e13',1.45,open=chew(t,-.2,.75),head=(0,.27+br(t),0),pitch=2,yaw=-14*ss(2.6,3.0,t),lid=1,low=.7,swallow=sw);gone(0,1);doc(CX+D9[0]+.05,D9[1]+.30,-132,t,'d7',2.85,look=(4,4),swing=sway(t,.4),browInnerUp=.3);cam(P(-.75,-1.10,1.62),P(.42,.72,1.54),42,focus=E.fh.H@Vector((0,-.1,0)),fs=4.5,t=t)
ROFF=float(os.environ.get('ROFF','-1.7'))
def s_roll(t):
    T=.62;base('clinic');stand(CX+SX,SY,0);bear();E.done(t,lid=1,low=.7);k=ss(.15,.45,t);j=ss(.45,.70,t);an=E.head['foot_r'];a=(an.x-.03,an.y-.14*k+.30*j,an.z+.07*math.sin(math.pi*ss(.1,.75,t)));leg(E,'r',a,18*(k-j));E.done(t,lid=1,low=.7,yaw=10*math.sin(t));gone(0,1);z=max(0,t-T);r=RB;x0,y0=.20,.58;d=2.15*(1-math.exp(-z*2.0))/(1-math.exp(-1.2*2.0));tt=2.15/r;K_=(2*math.pi*round(tt/2/math.pi)+ROFF)/tt;y=y0+min(2.15,d);p=P(x0+(E0[0]-x0)*(y-y0)/2.2,y,r);ball(1,p,d=(-.45,-1,.22),roll=-(y-y0-2.15)/r*K_,ax=(1,0,0));cam(P(-1.35+.75*ss(.7,1.9,t),1.45+.35*ss(.7,1.8,t),.26-.06*ss(.7,1.9,t)),P(.2,1.0,.18).lerp(p,ss(.6,1.0,t)*.85),32,focus=p,fs=4,t=t)
def pov(t,tgt=(.12,1.0,1.12),foc=None,lens=17,roll=0):cam(P(*E0),P(*tgt),lens,focus=foc or P(SX,SY+.2,1.2),fs=5.6,t=t*.4,roll=roll)
def lookback(t,say=None,off=0,**k):
    stand(CX+SX,SY,0);B_=bear();kk=dict(head=(0,.27+br(t),0),lid=1,low=.7);kk.update(k);E.done(t,say,off,**kk);gone(0,1);return B_
def s_pov1(t):
    base('clinic',doc=True,clerk=True);clerk(CX+KX,KY,KYAW,t);lookback(t,yaw=10*math.sin(t*1.1));doc(CX+D9[0]+.15,D9[1]+.25,-140,t,look=(0,4),swing=sway(t,.4));k=ss(.35,1.35,t);z=ss(1.5,3.3,t);pov(t,tgt=(.12+.08*z,1.0,1.12+.14*z),foc=P(SX,SY+.2,1.2).lerp(P(.25,2.55,.2),1-k),lens=18+20*z,roll=9*(1-ss(0,.5,t)))
    CAM.data.dof.aperture_fstop=5.6 if k>.99 else .25+5.3*k
def s_close(t):
    base('clinic');lookback(t,'e14',1.15,pitch=2-6*ss(.4,1.1,t),yaw=2*math.sin(t*.9));u=ss(0,3.2,t);cam(P(SX+.10,SY-1.35+.30*u,1.70),E.fh.H@Vector((0,-.10,.0)),62,focus=E.fh.H@Vector((0,-.16,0)),fs=2.6,t=t)
def s_guy(t):
    base('clinic',doc=True);u=ss(3.7,4.1,t);p=ss(.25,.6,t);stand(CX+SX,SY,0,arms=False);E.reach('l',(.31,-.03,E.pz-.04),pole=(1,.9,0),hand=(.05,-.2,-1));E.curl('l',22);w=E.arm.matrix_world@Vector((-.30,-.06,E.pz-.02));q=P(SX-.24,SY-.50,1.36);E.hand('r',w.lerp(q,p),d=(.1*p,-.4-.6*p,-1+1.05*p),curl=22,pole=(-1,.4,-.6))
    for f_ in('middle','ring','pinky'):
        for n in'123':E.R[f'{f_}_0{n}_r']=Matrix.Rotation(D2(22+44*p)*-1,3,(E.head['pinky_01_r']-E.head['index_01_r']).normalized())
    bear();say=('e15',.5) if t<3 else ('e16',4.0);E.done(t,*say,head=(0,.27+br(t),0),lid=1,low=.7,pitch=2);gone(0,1);a=ss(2.2,2.6,t);doc(CX+.62,.02,-160+30*a,t,'d9',2.65,look=(38*a-24*ss(4.6,5.0,t),2),swing=sway(t,.4),browDown=.3);cam(P(2.35,.02,1.55),P(.34,.72,1.42),34,focus=P(.3,.8,1.5),fs=5,t=t)
def wave(t,a,b):
    u=ss(a,a+.4,t)-ss(b-.4,b,t);w=E.arm.matrix_world@Vector((-.31,-.03,E.pz-.04));q=E.arm.matrix_world@Vector((-.36+.10*math.sin((t-a)*11),-.18,E.head['neck_01'].z+.36));E.reach('l',(.31,-.03,E.pz-.04),pole=(1,.9,0),hand=(.05,-.2,-1));E.curl('l',22);E.hand('r',w.lerp(q,u),d=(.25*math.sin((t-a)*11)*u,-.15,-1+2*u),curl=22-16*u,pole=(-1,.5,-.5));return u
def s_pov2(t):
    base('clinic',doc=True,clerk=True);clerk(CX+KX,KY,KYAW,t);stand(CX+SX,SY,0,arms=False);wave(t,1.75,4.0);bear();E.done(t,'e17' if t<3.2 else 'e18',.45 if t<3.2 else 4.05,head=(0,.27+br(t),0),lid=1,low=.7);gone(0,1);u=ss(2.9,3.3,t)-ss(4.6,5.0,t);doc(CX+D9[0]+.15,D9[1]+.10,-150,t,look=(20*u,4),rh=(P(1.22,.42,1.08+.46*u),(.3,.1,.9*u-.6)),swing=(1.4*math.sin(t*9)*u,0,0));pov(t,tgt=(.14,1.0,1.14),lens=20)
RYW=math.degrees(math.atan2(-1.30,4.85))
def runpos(s):
    """metres run from the test spot towards the door"""
    a=D2(RYW);return SX+math.sin(a)*s,SY-math.cos(a)*s
def spd(t):
    """distance after t seconds: walks, then runs"""
    return .55*max(0,t-.35)+(0 if t<1.9 else 1.15*(t-1.9)**2)
def sidewrist(x,y,yaw):return Matrix.Translation((x,y,-DR.floor))@Matrix.Rotation(D2(yaw),4,"Z")@Vector((-.31,-.03,DR.pz-.04))      # where the doctor's right wrist hangs
def s_pov3(t):
    base('clinic',doc=True,clerk=True);d=spd(t);j=1-ss(0,.65,t);x,y=runpos(d);r=ss(1.9,2.4,t);walk(E,CX+x,y,RYW*ss(.3,.9,t),d,L=.42+.38*r,lift=.07+.08*r,lean=2+12*r,amp=ss(.3,.7,t),run=0 if t<2.1 else 1);E.arm.matrix_world=Matrix.Translation((0,0,.035*j))@E.arm.matrix_world;bear();E.done(t,'e19',.35,head=(.02+.05*r,.27-.04*r,0),lid=1,low=.7);gone(0,1);doc(CX+D9[0]+.15,D9[1]+.10,-150+60*ss(.6,1.6,t),t,look=(20*ss(.6,1.6,t),4),swing=tuple((1-j)*q for q in sway(t,.4)),rh=(sidewrist(CX+D9[0]+.15,D9[1]+.10,-150).lerp(P(1.22,.42,1.08),j),(.3*j,.1*j-.2*(1-j),-.6-.4*(1-j))) if j>0 else None);clerk(CX+KX,KY,KYAW,t,look=(0,4));gd=max(0,d-.62);gx,gy=runpos(gd-.35);k=ss(.6,3.2,t);pov(t+5.8*j,tgt=(.12-.40*k+.02*j,1.0-1.4*k,1.12-.24*k+.02*j),foc=P(x,y+.2,1.1),lens=17+3*j)

# ---------------------------------------------------------------- the door that turns over
DY_=cl.Y0-.06;DH=1.15
def door(th):
    """turned th degrees about a level axis at half its height; the top goes inwards"""
    C.door.location=P(DX[1],0)+Vector((0,DY_,DH))+Matrix.Rotation(-D2(th),3,'X')@Vector((0,0,-DH));C.door.rotation_euler=(-D2(th),0,0)
def on_door(th,up=0):return Matrix.Translation((0,DY_,DH))@Matrix.Rotation(-D2(th),4,'X')@Matrix.Translation((0,-DY_,up-DH))
def mixm(a,b,k):
    la,qa,_=a.decompose();lb,qb,_=b.decompose();return Matrix.Translation(la.lerp(lb,k))@qa.slerp(qb,k).to_matrix().to_4x4()
def s_rev(t):
    base();d=3.5+.62*t;y=1.9-d;walk(E,EX,y,0,d,L=.62,lift=.07,lean=2);B_=bear();E.done(t,head=(.03,.27,0),yaw=24*math.sin(t*2.0));cam((EX+.50,y+2.75-.18*t,1.50),(EX+.02,y,1.42),36,focus=B_.translation+Vector((0,.05,.15)),fs=3.2,t=t)
def s_flip(t0):
    t=t0 if t0<.5 else min(.5+(t0-.5)*.7,1.9) if t0<2.5 else t0-.6            # the turn itself plays slower, so that it can be read
    base('clinic',clerk=True);th=7*ss(.15,.55,t)+111*ss(.55,1.12,t)**1.3+62*ss(1.72,2.10,t);z=t-2.10;th+=(16*math.exp(-3.2*z)*math.sin(z*13) if z>0 else 0);door(th)
    x=CX-1.05;f=ss(.55,1.35,t);E.put(x,DY_-.31+.06*f,180,z=-E.floor-.02,lean=6*(1-f));A=E.arm.matrix_world.copy();up=.75*max(0,min(1,(t-.85)/.55))**2
    T1=1.40;end_=-2.38;land=ss(1.18,1.48,t);v=max(0,t-1.30);ys=-3.55+(end_+3.55)*(1-math.exp(-v*3.2));fl=Matrix.Translation((x,cl.Y0+0+(ys-cl.Y0)-.0,.17))@Matrix.Rotation(-D2(90),4,'X')@Matrix.Rotation(math.pi,4,'Z')
    bump=.05*abs(math.sin(min(1,max(0,(t-1.48)/.22))*math.pi));A2=on_door(th if t<1.42 else 118,up)@A;M_=mixm(A2,Matrix.Translation((0,0,bump))@fl,land);E.arm.matrix_world=M_
    E.sides();bear();sq=1-ss(.70,1.0,t);g=ss(.9,1.3,t);E.done(t,head=(.175*sq-.02*g,.25-.10*ss(.1,.6,t)*sq+.03*g,.03*sq),pitch=-4*sq-84*g,yaw=62*sq,roll=-14*sq,open=.22*sq+.5*ss(.6,.9,t)*(1-ss(1.5,1.9,t))+.05,lids=(.44+.3*ss(.6,.8,t)*(1-ss(2.1,2.3,t)),.30+.4*ss(.6,.8,t)*(1-ss(2.1,2.3,t))),low=.18+.1*sq)
    k=ss(1.5,2.1,t);clerk(CX+KX,KY,KYAW+14*k,t0,'k1',3.35,look=(4*k,4+20*k*(1-.55*ss(2.55,2.75,t))));cam(P(*FCAM[0]),P(*FCAM[1]),FCAM[2],focus=P(-1.1,-2.6,.8),fs=6,t=t,shake=.5*(t>1.46)*math.exp(-max(0,t-1.46)*9))
FCAM=((.75,.30,1.12),(-1.15,-2.75,.88),25)
OD0=2.03
def s_out(t):
    TH=.98;base('clinic',doc=True,clerk=True);d=min(OD0+3.0*t,OD0+3.0*TH);x,y=runpos(d);yw=RYW*(1-ss(.6,TH,t));u=max(0,t-TH);th=-(8*ss(0,.10,u)+118*ss(.10,.62,u)**1.2+234*ss(.62,1.25,u));z=u-1.25;th-=(14*math.exp(-3.*z)*math.sin(z*12) if z>0 else 0);door(th)
    xe=CX-1.05;X=CX+x+(xe-CX-x)*ss(.5,TH,t);walk(E,X,min(1e9,max(y,DY_+.33)),yw,d,L=.80,lift=.15,lean=14-10*ss(0,.1,u),amp=1-ss(0,.1,u),run=1-ss(0,.1,u))
    if u>0:
        A=E.arm.matrix_world.copy();up=.2*ss(.15,.5,u)+4.2*max(0,u-.45)**1.5;E.arm.matrix_world=on_door(max(th,-122),up)@A
    if u>1.05:E.show(False);BG.hide_render=True
    else:bear();E.done(t,head=(.07-.02*ss(0,.1,u),.23,0),pitch=-30*ss(.1,.5,u),lid=1,low=.7,open=.2*ss(0,.1,u)*(1-ss(.3,.5,u)));gone(0,1)
    h=.035*abs(math.sin(min(1,max(0,u-.02)/.24)*math.pi));ball(1,Vector(P(E0[0],E0[1]))+Vector((0,0,RB+h)),d=Vector((-.12+.06*math.sin(u*9)*math.exp(-u*3),-.02,.80)).lerp(Vector((.36,.90,.26)),ss(1.5,2.1,u)),k=1.95)
    q=ss(.1,1.3,t);doc(CX+1.12,-.45,-150+88*q,t,look=(18*q,4),swing=sway(t,.5));clerk(CX+KX,KY,KYAW-22*ss(.6,1.4,t),t,look=(-26*ss(.6,1.4,t),4));cam(P(*OCAM[0]),P(*OCAM[1]),OCAM[2],focus=P(E0[0],E0[1],.1).lerp(P(-.9,-3,1),ss(.1,.5,t)*.8),fs=11,t=t*.4,shake=.35*(u>0)*math.exp(-u*9))
OCAM=((.46,3.27,.13),(-.40,-1.0,.43),28)
SHOTS=[('walk',5.1,s_walk),('rev',2.8,s_rev),('door',2.45,s_door),('flip',4.7,s_flip),('desk',3.6,s_desk),('reason',1.8,s_reason),('two',2.6,s_two),('food',2.4,s_food),('noticed',2.3,s_noticed),('beans',6.0,s_beans),
('chart1',2.5,s_chart1),('e1',2.2,s_e1),('chart2',1.8,s_chart2),('e2',2.7,s_e2),('chart3',5.1,s_chart3),('diag',2.8,s_diag),('hold',3.9,s_hold),('drop',2.9,s_drop),('work',3.7,s_work),('shoes',2.9,s_shoes),('eat',2.6,s_eat),('salty',4.8,s_salty),('roll',2.3,s_roll),
('pov1',3.2,s_pov1),('close',5.2,s_close),('guy',6.2,s_guy),('pov2',5.8,s_pov2),('pov3',2.7,s_pov3),('out',4.1,s_out)]
