exec(open('~/w/core3.py').read())
SM=C2.SewerMan(12);TK=Tickets()
CLK=C2.Clerk();CLK.ribs(True)
NTR=C2.Notary() if hasattr(C2,'Notary') else None
# ---- Sewer Man at Window One, facing +y (yaw 180 = his back to the counter)
QX,QY=0.,7.62
STERN=dict(browDown=.35,mouthFrown=.15)
QTAIL=[(.02,6.7),(-.1,5.9),(-.8,5.0),(-2.2,4.4),(-3.6,3.6),(-4.3,2.2),(-4.4,.6),(-4.4,-2)]
def sman(t,yaw=0,z=1.0,say=None,off=0,face={},look=(0,0),lean=0,arms='counter',spread=0,x=QX,y=QY,tail=None,nod=1,hold=None,length=11.5):
    """yaw 0 looks at the clerk (+y); hold(SM) poses the arms itself"""
    T=talk(say,t-off) if say else {};n=2.5*math.sin(t*5)*(sum(T.values())>.2)*nod
    SM.stand(x,y,yaw+180,tail=tail or QTAIL,length=length,arms=arms,u=spread,z=z,t=t,lean=lean,look=(look[0],look[1]+n))
    if hold:hold(SM)
    SM.apply(mix(T,dict(eyeBlink=blink(t,.7),eyeSquint=.15,browDown=.12),face))
def smshow(on):SM.show(on)
# ---- clerk
def clerk(t,say=None,off=0,look=(0,3),face={},push=None,x=0,lean=0,away=False):
    """push: world point her hands rest on / slide to"""
    a=CLK;a.put(x,9.32,0,z=.2,lean=lean,look=(look[0],look[1]+1.2*math.sin(t*4)*(bool(say) and off<t<off+LN[say]['dur'])))
    if push:
        for k,g in(('l',1),('r',-1)):a.hand(k,(push[0]+.13*g,push[1]+.15,push[2]+.05),d=(-.35*g,-1,-.1),curl=14)
    elif not away:a.counter(1.10)
    a.apply(talkface(say,t,off,1.9,**face))
# ---- the forms
BSH=C2.sewer_shoe();BSHS=Matrix.Scale(1.1,4)
def shoe(x=0,y=8.42,yaw=60,on=True,z=1.103):BSH.hide_render=not on;BSH.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@BSHS
def ladder_():
    al=mat('alu',color=(.62,.62,.60),rough=.33,metal=1);bl=mat('lblue',color=(.03,.10,.24),rough=.5);L=3.4;m=MB()
    for g in(-1,1):m.box(g*.19-.013,g*.19+.013,0,L,-.035,.035,al);m.box(g*.19-.017,g*.19+.017,-.02,.06,-.04,.04,bl);m.box(g*.19-.017,g*.19+.017,L-.06,L+.02,-.04,.04,bl)
    for i in range(12):m.box(-.18,.18,.15+i*.28-.015,.15+i*.28+.015,-.012,.012,al)
    return m.make('ladder')
LAD=ladder_()
def ladder(k,on=True):
    """k metres of it have come out over the counter towards the customer"""
    LAD.hide_render=not on;LAD.matrix_world=Matrix.Translation((.02,8.62-k,1.155))@Matrix.Rotation(-.02,4,'X')
CUP=[]
def cup_():
    w=mat('cupw',color=(.80,.79,.75),rough=.7);wt=mat('cupwa',color=(.30,.38,.40),rough=.03,coat=1);pr=[(.027,0),(.036,.092),(.0375,.093),(.0375,.096),(.035,.095),(.026,.004)];n=40
    vs=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)];c=new('cup',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)],w,True)
    rs=np.linspace(.0008,.0338,26);vs=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),.076) for r in rs for i in range(n)];q=new('cupwt',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(25) for i in range(n)],wt,True);q.parent=c;return [c,q]
CUP=cup_()
def cup(x,y,z,a=0,t=0,on=True):
    show(CUP,on);CUP[0].location=(x,y,z);n=40;v=np.array([p.co for p in CUP[1].data.vertices]) if 0 else None
    r=np.repeat(np.linspace(.0008,.0338,26),n);an=np.tile(np.arange(n)*2*math.pi/n,26);h=.076+a*.0016*np.sin(r*900-t*55)*(.4+.6*np.cos(r*60));CUP[1].data.vertices.foreach_set('co',np.stack([r*np.cos(an),r*np.sin(an),h],1).astype(np.float32).ravel());CUP[1].data.update()
def area_(n,loc,d,sx,sy,e,col=(1,.80,.58)):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,'AREA'));sc().objects.link(l);l.data.shape='RECTANGLE';l.data.size=sx;l.data.size_y=sy;l.data.energy=e;l.data.color=col;l.location=loc;l.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;l.visible_glossy=False;return l
KCU=area_('kcust',(-1.0,8.70,2.35),(.62,-1,-.42),.9,.7,15);KCL=area_('kclerk',(-1.1,7.35,2.3),(.62,1.9,-.65),.9,.7,15);KNO=area_('knot',(-4.3,-5.3,2.7),(-1.5,-2.6,-1.25),1.2,.9,55)
# ---- state every shot starts from
def start(clk=True,sm=True,fin=False,sh=False,lad=None,sv=4,hm=(15,20),key=1):
    """key 1 lights the customer from the window, 2 the clerk from the hall, 0 neither"""
    KCU.hide_render=key!=1;KCL.hide_render=key!=2;KNO.hide_render=key!=3;
    FXL.clear();globals().get('COUP',LAD).hide_render=True;BR.use_lobby();BR.paper(True);BR.shutter(1);BR.doors(0);BR.ndoor(0);BR.ladies(0);BR.ropes(True);BR.shafts(False);BR.roof(True);BR.clock(*hm);BR.serving(sv);KT.show(False);TK.off();cup(0,0,-9,on=False);shoe(on=sh);ladder(lad or 0,lad is not None);CLK.show(clk);clk and CLK.ribs(True);NTR and NTR.show(False);smshow(sm)
    if not fin:nofin()
# ================= scene 4, Window One
HEAD=Vector((0,7.70,1.86));CHD=Vector((0,9.22,1.62))
def smcam(t,cl=0,x=.62):cam((x-.03*t,9.14-.25*cl,1.70),(0,7.62,1.76+.07*cl),44+22*cl,focus=(0,7.70,1.84),fs=2.4,t=t)
def ckcam(t,cl=0,x=-.62):cam((x+.03*t,7.52+.25*cl,1.72),(.02,9.25,1.52+.08*cl),54+14*cl,focus=CHD,fs=2.4,t=t)
def s_shoe(t):
    start(sh=True);y=8.78-.36*ss(.5,1.35,t);shoe(0,y,60);sman(t,look=(0,22*ss(.9,1.5,t)),face=STERN);clerk(t,push=(0,y,1.10) if t<1.9 else None,look=(0,14*(1-ss(1.6,2.1,t))));cam((.50-.04*t,7.88,1.62),(0,8.50,1.10),36,focus=(0,8.45,1.14),fs=4,t=t)
def s_sh1(t):start(sh=True);shoe();clerk(t);sman(t,say='s4_01',off=.7,face=STERN,look=(-3,20-15*ss(.35,.7,t)));smcam(t)
def s_ck1(t):start(key=2,sh=True);shoe();sman(t,face=STERN);clerk(t,'s4_02',.5);ckcam(t)
def s_lad(t):
    k=2.3*ss(.2,2.4,t);start(lad=k);sman(t,look=(0,14),lean=-6*ss(.6,1.4,t),arms='side',face=mix(STERN,dict(browInnerUp=.4*ss(1,2,t))),x=-.52);clerk(t,push=(0,8.62-.12*abs(math.sin(t*4)),1.17),look=(0,8));cam((2.75-.05*t,7.20,1.75),(-.05,8.05,1.28),30,focus=(0,8,1.4),fs=5.6,t=t)
def s_ld1(t):start(lad=2.3);clerk(t);sman(t,x=-.52,say='s4_03',off=.5,face=STERN,look=(-6,16-12*ss(.2,.6,t)),arms='side');cam((.50-.03*t,9.10,1.74),(-.46,7.62,1.76),44,focus=(-.52,7.7,1.84),fs=2.4,t=t)
def s_ck2(t):start(key=2,lad=2.3);sman(t,x=-.52,face=STERN,arms='side');clerk(t,'s4_04',.5,look=(-3,3));ckcam(t,.3,x=.55)
def lean_in(t,u,say=None,off=0,**k):finley(t,.80-.12*u,7.45,180-20,look=(12,4),lean=2+14*u,say=say,off=off,**k)
def s_ask(t):
    start(lad=2.3,fin=True);u=ss(.3,1.1,t);sman(t,x=-.52,arms='side',face=STERN,look=(-32*ss(3.6,4.3,t),4));clerk(t,look=(16*ss(.8,1.3,t),2));lean_in(t,u,'s4_05',1.2);cam((.26-.02*t,9.14,1.68),(.12,7.6,1.62),28,focus=(.9,7.6,1.62),fs=4,t=t)
def s_line(t):
    start(lad=2.3,fin=True);a=ss(1.7,2.1,t)*(1-ss(3.3,3.6,t))
    if t<2.0:S=('s4_06',.4)
    else:S=('s4_08',3.75)
    sman(t,x=-.52,arms='side',say=S[0],off=S[1],face=mix(STERN,dict(browDown=.3*ss(3.4,3.8,t))),look=(-46+8*a,2));clerk(t);lean_in(t,1,'s4_07',2.1);cam((.24,9.14-.02*t,1.72),(.09,7.6,1.68),31,focus=(-.2,7.65,1.80),fs=5,t=t)
def s_ck3(t):start(key=2,fin=True);sman(t,x=-.52,arms='side',face=STERN);clerk(t,'s4_09',.8,look=(18,2));lean_in(t,1);cam((.10+.02*t,7.55,1.68),(.06,9.25,1.52),50,focus=CHD,fs=2.6,t=t)
def s_ck4(t):start(key=2,fin=True);sman(t,x=-.52,arms='side');lean_in(t,1);clerk(t,'s4_10',.4,look=(18,2),face=dict(mouthSmile=.18));cam((.18,7.78,1.68),(.07,9.25,1.56),58,focus=CHD,fs=2.6,t=t)
def s_what(t):start(fin=True);clerk(t);sman(t,x=-.52,arms='side',face=STERN);lean_in(t,1,'s4_11',.5);cam((.42-.02*t,8.95,1.66),(.64,7.6,1.62),50,focus=(.68,7.55,1.62),fs=2.6,t=t)
def s_drip(t):
    d=ss(1.25,1.4,t)*(1-ss(2.2,2.5,t));start(key=2,fin=True);sman(t,x=-.52,arms='side');lean_in(t,1);clerk(t,look=(18-18*d,2+4*d),face=dict(eyeWide=.25*d));cam((.18,7.80+.05*t,1.68),(.07,9.25,1.57),60,focus=CHD,fs=2.6,t=t)
def s_none(t):start(key=2,fin=True);sman(t,x=-.52,arms='side');lean_in(t,1);clerk(t,'s4_12',.6,look=(18,1));cam((.18,7.97,1.69),(.07,9.25,1.58),62,focus=CHD,fs=2.6,t=t)
def s_wipe(t):
    start(fin=True);clerk(t);sman(t,x=-.52,arms='side',face=STERN,look=(-30,4));lean_in(t,1-ss(.6,1.4,t));H=FN.fh.H@Vector((0,-.2,.14));cam((.50,8.95-.16*t,1.64),(.74,7.5,1.62),38,focus=(.72,7.5,1.6),fs=2.8,t=t)
    if t>1.0:fx('haze',H,2.2*ss(1.0,2.2,t),(.2,0,1));fx('haze',H+Vector((-.25,.1,-.1)),2.6*ss(1.4,2.6,t),(-.3,0,.6));fx('haze',H+Vector((.25,.2,0)),2.6*ss(1.6,2.8,t),(.5,0,.6))
S4=[('shoe',3.0,s_shoe),('sh1',2.8,s_sh1),('ck1',2.3,s_ck1),('lad',2.6,s_lad),('ld1',2.6,s_ld1),('ck2',2.4,s_ck2),('ask',5.0,s_ask),('line',6.2,s_line),('ck3',4.0,s_ck3),('ck4',2.4,s_ck4),('what',2.2,s_what),('drip',3.2,s_drip),('none',2.6,s_none),('wipe',3.7,s_wipe)]
# ================= "That's enough!"
def s_shut(t):start(clk=t<.9,sh=True,hm=(16,22));k=min(1,(max(0,t-.55)/.22))**2;BR.shutter(1-k);shoe();sman(t,face=mix(STERN,dict(eyeBlink=max(0,1-abs(t-.85)/.12))),look=(0,3+20*ss(1.5,2.1,t)));clerk(t,away=True);cam((1.55-.03*t,7.02,1.72),(-.02,8.35,1.42),34,focus=(0,8.2,1.5),fs=5.6,shake=.8*max(0,1-abs(t-.80)/.18),t=t)
def s_look(t):start(clk=False,sh=True,hm=(16,22));BR.shutter(0);shoe();sman(t,face=mix(STERN,dict(browDown=.45*ss(.6,2.0,t),eyeSquint=.3)),look=(0,24-20*ss(1.1,1.9,t)));cam((.40-.03*t,8.66,1.42),(0,7.64,1.72),32,focus=(0,7.7,1.82),fs=3.2,t=t)
def s_enough(t):
    start(clk=False,sh=True,hm=(16,22));BR.shutter(0);shoe();u=ss(.25,.75,t);y=ss(.5,.65,t)*(1-ss(1.6,2.1,t));T={k:min(1.2,v*1.5) for k,v in talk('s7_05',t-.5).items()}
    sman(t*.6,z=1.0+.62*u,arms='rage',spread=u,lean=-4+12*u,look=(0,2+8*u),face=mix(T,dict(browDown=.35+.8*u,mouthFrown=.3,jawOpen=.35*y,eyeWide=.5*u,cheekSquint=.4*y)));cam((.42-.05*t,8.68,1.34),(0,7.66,1.78+.45*u),25,focus=(0,7.7,1.85+.6*u),fs=4,shake=y,t=t)
def s_cup(t):start(clk=False,sm=False,sh=False,hm=(16,22));BR.shutter(0);a=ss(.0,.1,t)*(1-ss(.5,1.0,t))+sum(max(0,1-(t-q)/.4)*(t>q) for q in(1.3,1.72,2.1,2.4,2.65));cup(1.05,8.40,1.102,min(1,a),t);cam((1.01,8.12+.01*t,1.36),(1.05,8.40,1.165),58,focus=(1.05,8.39,1.18),fs=5.6,t=t)
def s_hush(t):start(clk=False,sh=True,hm=(16,22));BR.shutter(0);shoe();sman(t,z=1.62-.05*ss(0,2,t),arms='side',face=dict(browInnerUp=.4),look=(-10*ss(.8,1.4,t),4+22*ss(.9,1.8,t)));cam((2.6,3.9,2.3),(-.1,7.8,1.5),28,focus=(0,7.6,1.8),fs=5.6,t=t)
S7=[('shut',3.0,s_shut),('look',2.5,s_look),('enough',3.2,s_enough),('cup',3.2,s_cup),('hush',3.1,s_hush)]
S3=[]
if os.path.exists('~/w/scene3.py'):exec(open('~/w/scene3.py').read())
SHOTS=S3+S4+S7;SC={'s3':[q[0] for q in S3],'s4':[q[0] for q in S4],'s7b':[q[0] for q in S7]}
exec(open('~/w/tail3.py').read())
