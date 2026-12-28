from people import *
import os,time,json,soundfile as sf
FPS=24;LN=json.load(open('~/w/tts/lines.json'))
def track(k):
    a,sr=sf.read(f'~/w/tts/{k}.wav');n=int(len(a)/sr*FPS)+2;env=np.array([np.sqrt((a[max(0,int((i-.5)/FPS*sr)):int((i+.5)/FPS*sr)+1]**2).mean()) if i/FPS*sr<len(a) else 0 for i in range(n)]);env=np.clip(env/(env.max()*.6),0,1)
    seq=[[c,2.6 if c in '.,!?' else .25 if c==' ' else 1.5 if c in 'aɑæʌɐɒoɔʊəuɜeɛiɪ' else .9] for c in LN[k]['ph'] if c not in 'ˈˌː'];tot=sum(w for _,w in seq);v=np.full(n,.0);m=np.zeros(n);x=0
    for c,w in seq:
        t0,t1=x/tot*n,(x+w)/tot*n;x+=w;g=np.exp(-((np.arange(n)-(t0+t1)/2)/max((t1-t0)*.6,.9))**2)
        if c in 'mbpfv':m+=g
        else:v=np.maximum(v,g*(1 if c in 'aɑæʌɐɒ' else .75 if c in 'oɔəɛe' else .5 if c in 'uʊiɪɜ' else .28))
    return v*(.25+.75*env)*(1-.9*np.clip(m,0,1))*(env>.04)
TR={k:track(k) for k in LN};OFFS={};SHOT=['',0]
def off(k,o):OFFS.setdefault(k,(SHOT[0],o))
def line(t,k,o,g=.62):
    off(k,o);i=(t-o)*FPS
    if 0<=i<len(TR[k])-1:q=i-int(i);return min(1.05,float(TR[k][int(i)]*(1-q)+TR[k][int(i)+1]*q)**.72*1.12*g/.62)
    return 0.
def bl(t,seed=0,every=3.3):u=(t+seed)%every;return max(0,1-abs(u-.1)/.1) if u<.22 else 0
def S(a,b,t):return float(ss(a,b,t))
# ---------------------------------------------------------------- cast and props
J=Jester();FS=fishset(18);BL=Blast(FS[:15],3,wall=FY-.02,scale=1.55,name='bl1');BL2=Blast(FS[:13],11,wall=FY-.02,scale=1.3,name='bl2');BLK=Blast(FS[:15],7,wall=None,scale=1.9,name='bl3')
IT=dict(b0=jball(0),b1=jball(1),b2=jball(2),pie=pie(),hat=HAT,chk=chicken(),crn=CRN,sce=sceptre());PIES=[pie(),pie()];DOL=[dollop('d%d'%i,i) for i in range(5)];CREW=dict(bak=BAK,man=MAN,mom=MOM,kin=KIN)
CRATE=Prop([box('crate',-.30,.30,-.24,.24,0,.46,wood2),box('cr2',-.32,.32,-.26,.26,.36,.42,wood),box('cr3',-.32,.32,-.26,.26,.04,.10,wood)])
KEY=lamp((0,-3,2.4),(0,0,1.2),55,1.4,(1,.90,.78));CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(CAM);SC.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=3.,t=0,shake=0,key=55):
    loc=Vector([float(q) for q in loc])+Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.005+Vector((math.sin(t*41),0,math.cos(t*47)))*.02*shake;tgt=Vector([float(q) for q in tgt]);CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector([float(q) for q in(focus if focus is not None else tgt)])-loc).length;d.dof.aperture_fstop=fs
    v=(loc-tgt).normalized();sd=v.cross(Vector((0,0,1))).normalized();KEY.location=tgt+v*1.9+sd*.9+Vector((0,0,.9));KEY.rotation_euler=(tgt-KEY.location).to_track_quat('-Z','Y').to_euler();KEY.data.energy=key
def base(place_='t'):
    place(place_)
    for h in CREW.values():
        h.show(False)
        for q,_,_ in getattr(h,'wr',[]):q.show(False)
    J.show(False);baby(0,show=False);CRAD.show(False);CRATE.show(False)
    for q in list(IT.values())+PIES+DOL:q.show(False)
    for f in FS:f.show(False)
    for b_ in(BL,BL2,BLK):b_.c.show(False)
    KEY.hide_render=False
    if place_=='t':
        for q,x in zip(PIES,(-.52,.50)):q.at(MM((x,.86,.916),rot('z',x*60)))
def person(h,**f):h.apply(f);ride(h)
def face(h,ln,t,o,seed=0,gaze=(0,0),lid=0,**f):
    if ln:off(ln,o)
    T=talk(ln,t-o) if ln else {};g={}
    if gaze[0]>0:g.update(eyeLookOutLeft=gaze[0]/30,eyeLookInRight=gaze[0]/30)
    else:g.update(eyeLookInLeft=-gaze[0]/30,eyeLookOutRight=-gaze[0]/30)
    if gaze[1]<0:g.update(eyeLookUpLeft=-gaze[1]/25,eyeLookUpRight=-gaze[1]/25)
    else:g.update(eyeLookDownLeft=gaze[1]/25,eyeLookDownRight=gaze[1]/25)
    h.apply(mix(T,dict(eyeBlink=max(lid,blink(t,seed,3.7))),g,f));ride(h)
# ---------------------------------------------------------------- juggling: a real three-object cascade
class Casc:
    def __init__(s,tau=.34,dw=.42,w=.17,y=-.52,z=.88,dx=.075,dip=.07,raise_=0):s.t,s.d,s.w,s.y,s.z,s.dx,s.dip=tau,dw,w,y,z,dx,dip;s.F=3*tau-dw
    def thr(s,k):g=1 if k==0 else -1;return A([g*(s.w-s.dx),s.y,s.z+.03])
    def cat(s,k):g=1 if k==0 else -1;return A([g*(s.w+s.dx),s.y,s.z])
    def hand(s,k,t):
        p=(t-k*s.t)%(2*s.t);e=2*s.t-s.d
        if p<e:u=p/e;u=u*u*(3-2*u);q=s.thr(k)*(1-u)+s.cat(k)*u;q[2]+=.05*math.sin(math.pi*min(1,p/e*1.4)) if p/e<.71 else 0;return q
        u=(p-e)/s.d;v=u*u*(3-2*u);q=s.cat(k)*(1-v)+s.thr(k)*v;q[2]-=s.dip*math.sin(u*math.pi)*(1-.35*u);return q
    def obj(s,j,t):
        """position over the palm, seconds in the air or None, throw count"""
        n=math.floor(t/s.t+1e-9);m=n-((n-j)%3);u=t-m*s.t;k=m%2
        if u<s.F:a,b=s.thr(k),s.cat(1-k);q=a+(b-a)*u/s.F;q[2]+=G_/2*u*(s.F-u);return q,u,m
        return s.hand(1-k,t),None,m
OFFZ=dict(b0=.075,b1=.075,b2=.075,pie=.035,hat=.02,chk=.23,baby=.26,crn=.05,sce=.05,fish=.06)
def item(k,p,t,seed=0,W=None,**kw):
    """p: palm-level point in world space"""
    p=A(p,float)+[0,0,OFFZ.get(k,.05)]
    if k=='pie':W=rot('z',t*220)@rot('x',16*math.sin(t*3)) if W is None else W
    elif k=='hat':W=rot('z',t*260)@rot('x',20*math.sin(t*4)) if W is None else W
    elif k=='chk':W=rot('z',30*math.sin(t*1.7)+kw.get('yaw',0))@rot('x',12*math.sin(t*5)) if W is None else W
    elif k=='crn':W=rot('z',t*160)@rot('x',18*math.sin(t*3)) if W is None else W
    elif k=='sce':W=rot('y',t*400) if W is None else W
    elif k=='baby':baby(p,W if W is not None else rot('z',kw.pop('yaw',0)+14*math.sin(t*2.3))@rot('y',10*math.sin(t*2.9)),**{q:v for q,v in kw.items() if q!='yaw'});return p
    elif k.startswith('f'):FS[int(k[1:])].pose(p,(rot('y',t*330+seed*50)@rot('z',90)) if W is None else W,.4*math.sin(t*22+seed));return p
    else:W=rot('x',t*300+seed*90)@rot('z',40) if W is None else W
    IT[k].at(MM(p,W));return p
def juggle(t,slots,x,y,yaw=90,cs=None,dist=None,swap=None,ph=0,kws={},**k):
    """swap=(beat n, item, world rest point, rest W): left hand fetches the item and throws it on beat n (even)"""
    cs=cs or CS;tt=t+ph;Wj=rot('z',yaw);O=A([x,y,k.pop('z',0.)]);loc=lambda w:Wj.T@(A(w,float)-O);wd_=lambda l:Wj@l+O;hl,hr=cs.hand(0,tt),cs.hand(1,tt);pos=[cs.obj(j,tt)[0] for j in range(3)];sl=list(slots);bz=0
    if swap:
        n,it,rest,RW=swap;tn=n*cs.t;tc=tn-cs.d;tg=tn-.24;j=n%3
        if tt<tn:
            w=S(tn-2*cs.t+.02,tg,tt)*(1-S(tg+.05,tn,tt));hl=hl*(1-w)+(loc(rest)-A([0,0,.02]))*w
            if tt<tg:item(it,A(rest)-[0,0,OFFZ.get(it,.05)],0,W=RW)
            else:item(it,wd_(hl),0 if tt<tn else tt,W=RW)
            if tt>=tc:   # the ball he forgot carries on to the ground
                q=cs.cat(0);v0=-G_/2*cs.F;u=tt-tc;z=q[2]+v0*u-.5*G_*u*u;tf=(v0+math.sqrt(v0*v0+2*G_*(q[2]+.02)))/G_
                if u>tf:z=-.02+abs(math.sin((u-tf)*7.5))*.28*math.exp(-(u-tf)*2.2)
                q=A([q[0]+.1*u,q[1]-.5*u*0,z]);item(sl[j],wd_(q),tt,j);sl[j]=None
        else:
            sl[j]=it;u=tt-tc;q=cs.cat(0);z=-.02+abs(math.sin((u-.25)*7.5))*.28*math.exp(-(u-.25)*2.2);item(slots[j],A([x+.45,y+.25,z]),0,j)
    P_=[]
    for j in range(3):
        if sl[j]:P_.append(item(sl[j],wd_(pos[j])+(rot('z',yaw)@A([0,-.06,0]) if sl[j]=='baby' else 0),tt,j,yaw=yaw,**{q:v for q,v in kws.get(sl[j],{}).items() if q!='yaw'}) if sl[j]!='chk' else item(sl[j],wd_(pos[j]),tt,j,yaw=yaw))
        else:P_.append(None)
    k.setdefault('bnc',.6*math.sin(tt/cs.t*math.pi));J.show(True);J.pose(x=x,y=y,z=O[2],yaw=yaw,t=t,dist=dist,hl=hl,hr=hr,grip=.45,**k);return P_
CS=Casc()
def flail(t,x,y,yaw,**k):
    a=t*21;hl=(.42+.06*math.sin(a),-.28+.05*math.cos(a*1.1),1.42+.09*math.sin(a*1.3));hr=(-.42-.06*math.cos(a),-.28+.05*math.sin(a),1.42+.09*math.cos(a*1.2));d=dict(lid=.0,brow=-1,mouth=1.05,tongue=.8,ear=1,tailup=1,splay=.8,crouch=.12,nl=(.2,-1,.2),nr=(-.2,-1,.2),fl=(.3,0,1),fr=(-.3,0,1),bnc=math.sin(a));d.update(k);J.show(True);J.pose(x=x,y=y,yaw=yaw,t=t,hl=hl,hr=hr,**d)
def creamed(n=3,fish=None,t=0):
    """leftovers from the last bang, riding on the jester"""
    H=J.W@J.H;q=J.world(J.hc)
    for i,(p,sc,R_) in enumerate((((.04,.02,.225),.058,rot('x',-10)),((-.055,-.18,.07),.026,rot('x',20)),((.075,-.02,.16),.034,rot('y',50)))[:n]):DOL[i].at(MM(q+H@A(p),H@R_,sc))
    s_=J.W@A([-.20,.05,1.10+J.bob])+J.O;DOL[3].at(MM(s_,J.W@rot('y',-25),.075))
    if fish is not None:FS[fish].pose(J.W@A([.19,.03,1.145+J.bob])+J.O,J.W@rot('z',12)@rot('y',86),.55+.12*math.sin(t*17))
def baker(t,x=.10,y=1.62,look=(0,0),lean=6,**f):
    BAK.show(True);BAK.put(x,y,f.pop('yaw',0),lean=lean,look=look)
    for k,g in(('l',1),('r',-1)):BAK.hand(k,(x+.24*g,.93+.10,.965),d=(-.25*g,-1,-.05),curl=16)
    f.setdefault('seed',.7);face(BAK,f.pop('ln',None),t,f.pop('off',0),**f)
def boomcam(t,t0):return max(0,1-(t-t0)/.5)*1.3 if t>t0 else 0
def fall(p0,v,t):return A(p0,float)+A(v,float)*t-A([0,0,.5*G_*t*t])
# ---------------------------------------------------------------- shots
V_=.75
def s_walk(t):
    base();x=-9.6+V_*t;juggle(t,['b0','b1','b2'],x,-.35,dist=V_*t,look=(x+3,-.55-.3*math.sin(t*.8),1.38),lid=max(.46,bl(t,.4)),brow=.0,mouth=line(t,'a1',.55),sway=1.5*math.sin(V_*t/.62*math.pi));cam((x+2.45,-1.75,1.22),(x+.02,-.33,1.20),35,focus=(x+.3,-.35,1.3),fs=4,t=t)
PT=(-.10,.80,.916)
def s_grab(t):
    base();n=6;x=-1.86+V_*t;u=S(1.75,2.0,t);px=x+.5;juggle(t,['b0','b1','b2'],x,.12,dist=V_*t,swap=(n,'pie',PT,np.eye(3)),look=(x+3,-.25,1.45),lid=max(.55,bl(t,1.2)),brow=.1,mouth=.10+.08*math.sin(t*9),hroll=4*math.sin(t*4.5),sway=1.5*math.sin(V_*t/.62*math.pi))
    w=S(1.9,2.3,t);baker(t,look=(-30*(1-S(.3,1.7,t))+34*S(1.9,3.0,t),10*S(1.6,1.8,t)*(1-w)+4),gaze=(10*w,8*(1-w)),browOuterUp=.7*S(1.95,2.15,t));cam((-.35+.10*t,-3.35,1.42),(-.25+.14*t,.2,1.24),31,focus=(x,.1,1.2),fs=5,t=t)
def s_mypie(t):
    base();baker(t,x=.18,look=(44,2),gaze=(12,0),ln='k1',off=.35,browDown=.25,lean=12);cam((1.30,-.30,1.52),(.22,1.36,1.40),44,focus=(.2,1.4,1.5),fs=3.2,t=t,key=40)
def s_deny(t):
    base();x=1.9+.6*t;c=Casc(.36,.44);a=S(2.05,2.2,t);b=S(3.45,3.7,t);sl=['b0','pie','b2'];Pp=juggle(t,sl,x,-.35,cs=c,dist=.6*t);pt=Pp[1];l0=A([x+3,-.9,1.42]);tgt=l0*(1-a)+(Pp[0] if t<2.75 else Pp[2])*a;tgt=tgt*(1-b)+pt*b;juggle(t,sl,x,-.35,cs=c,dist=.6*t,look=tgt,hy=10*math.sin(t*7)*(t<1.0)*S(.3,.4,t),lid=max(.5-.18*b-.1*S(4.3,4.5,t),bl(t,1.6)),brow=.15-.6*S(4.3,4.6,t),mouth=max(line(t,'a2',.35),line(t,'a2b',4.3)),ear=S(4.2,4.4,t));cam((x+1.85,-1.55,1.28),(x+.06,-.32,1.25),35,focus=(x+.3,-.35,1.32),fs=4,t=t)
def s_notball(t):
    base();x=5.2;u=S(.1,.35,t);v=S(1.65,1.75,t);J.show(True);j=v*.5+.2*S(.4,.5,t);J.pose(x=x,y=-.35,yaw=90,t=t,hl=(.36,-.40,1.0),hr=(-.36,-.40,1.0),look=(x+3,-.5,1.34),lid=.5-.5*u,brow=-1*u,ear=u,mouth=max(line(t,'a3',.4,.8),1.1*v),tongue=.9*v,hroll=3*math.sin(t*50)*j,bnc=math.sin(t*40)*j,tailup=u,hp=-6*v,crouch=.05*u);off('s1',1.65);cam((x+1.32-.20*S(0,2.4,t),-1.02,1.38),(x+.17,-.34,1.31),36,focus=J.eyes[1],fs=4,t=t,shake=.25*v)
B1=(1.75,-.25,0)
def s_boom1(t):
    base();ti=.92;x=3.35;flail(t,x,-.45,40+20*math.sin(t*3),hp=-20+20*S(.4,.9,t)) if t<ti+.35 else flail(t,x,-.45,-20,mouth=.35,tongue=0,crouch=.35,look=(1.75,-.25,.6),brow=-1)
    p0=(x-.35,-.40,1.45);v=((B1[0]-p0[0])/ti,(B1[1]-p0[1])/ti,(.5*G_*ti*ti-1.42)/ti)
    if t<ti:item('pie',fall(p0,v,t),t*1.8);item('b0',fall((x+.3,-.5,1.4),(.9,-.3,3.5),t),t,0);item('b2',fall((x+.1,-.6,1.4),(.3,-.8,4.1),t),t,1)
    baker(t,x=.16,look=(40,6*S(.5,.9,t)),gaze=(12,4),lean=11,browOuterUp=.5,lid=1. if t>ti+.05 else 0,jawOpen=.25*S(.3,.6,t)) if t<ti+.12 else baker(t,x=.16,look=(20,0),lean=2,lid=1.)
    BL.go(B1,t-ti);cam((1.75,-4.7,1.15),(1.72,.1,1.30),27.5,focus=(1.8,0,1),fs=7,t=t,shake=boomcam(t,ti),key=70)
def s_apple(t):
    base();baker(t,x=.10,look=(4*S(1.6,2.,t),1),ln='k2',off=.95,lean=5,seed=2.,lid=max(0,1-S(.35,.5,t)));e=BAK.arm.matrix_world;hd=A(e@BAK.pos('head'));y0=hd[1]
    for i,(dx,dz,dy,sc,R_) in enumerate(((.004,.012,-.128,.024,rot('x',80)),(-.062,-.012,-.085,.030,rot('x',70)@rot('y',-50)),(.075,.17,-.06,.055,rot('x',30)@rot('y',40)),(.16,-.17,-.02,.07,rot('y',25)),(-.20,-.22,-.02,.06,rot('y',-25)))):DOL[i].at(MM(hd+A([dx,dy,dz]),R_,sc))
    FS[1].pose(hd+A([.0,-.04,.305]),rot('y',-6)@rot('z',96),.10+.25*math.sin(t*19)*math.exp(-((t*1.3)%1.6)*3));cam((.42,-.55,1.50),(.10,1.45,1.515),43,focus=(.1,1.42,1.5),fs=4,t=t,key=40)
def s_new(t):
    base();x=5.6+V_*t;juggle(t,['b0','b1','b2'],x,-.35,dist=V_*t,look=(x+3,-.6,1.36),lid=max(.5,bl(t,2.2)),brow=.5,mouth=line(t,'a4',.55),sway=1.5*math.sin(V_*t/.62*math.pi));creamed(3,5,t);cam((x+2.1,-1.65,1.24),(x+.03,-.33,1.24),35,focus=(x+.3,-.35,1.3),fs=4,t=t)
MX=10.2;MY=.70
def man(t,look=(0,0),hat_=True,**f):
    CRATE.at(MM((MX,MY+.12,0)));MAN.show(True);MAN.put(MX,MY,0,sit=True,z=.52-MAN.pz,look=look)
    for k,g in(('l',1),('r',-1)):MAN.hand(k,(MX+.17*g,MY-.36,.66),d=(-.1*g,-1,-.35),curl=20)
    face(MAN,f.pop('ln',None),t,f.pop('off',0),seed=1.3,**f);M=MAN.arm.matrix_world@Matrix.Translation(MAN.pos('head'))@MAN.glob('head').to_4x4()@Matrix.Translation(-MAN.head['head'])@HATM
    if hat_:HAT.at(M)
    return M
def s_hat(t):
    base();n=4;x=MX-1.50+V_*t;tn=n*CS.t;g=tn-.24;M=man(t,hat_=False,look=(0,16-16*S(g+.25,g+.5,t)),lid=.95*(1-S(g+.05,g+.2,t)));hp_=A(M.translation);RW=A(M.to_3x3());RW=RW/np.linalg.norm(RW,axis=0)
    juggle(t,['b0','b1','b2'],x,.10,dist=V_*t,swap=(n,'hat',hp_,RW),look=(x+3,-.1,1.42),lid=.55,brow=.3,sway=1.5*math.sin(V_*t/.62*math.pi));creamed(3,5,t);cam((MX-.35,-3.1,1.36),(MX-.15,.2,1.10),31,focus=(MX-.2,.4,1.1),fs=5,t=t)
def s_bald(t):
    base();w=S(.45,.75,t);man(t,hat_=False,look=(34*w,14-10*w),gaze=(8*w,-4*w),lid=.95*(1-S(.05,.2,t)) if t<.3 else 0,ln='h1',off=.55,browOuterUp=.6*w);cam((MX+.55,-1.25,1.25),(MX+.02,.45,1.10),42,focus=(MX,.35,1.2),fs=4,t=t,key=45)
def quick(t,it,x,y,ti,cy,yaw=20,sd=0,bl_=None,low=0):
    base();creamed(3);flail(t+sd,x,y,yaw,hp=-10)
    creamed(3)
    if t<ti:item(it,fall((x+.05,y-1.0,OFFZ[it]*0+.5*G_*ti*ti-.4*ti),(0,0,.4),t),t+2,W=None)
    (bl_ or BL2).go((x+.05,y-1.0,0),t-ti);cam((x+.5,y-cy,.55 if low else 1.15),(x+.05,y-.4,1.02),27,focus=(x,y-.6,1),fs=6,t=t,shake=boomcam(t,ti),key=70)
def s_boom2(t):quick(t,'hat',12.2,-.5,.22,3.9,yaw=15)
def s_chick(t):
    base();x=13.4+.6*t;c=Casc(.36,.44);sl=['b0','chk','b2'];b=S(1.85,2.05,t);P_=juggle(t,sl,x,-.35,cs=c,ph=.3,dist=.6*t);l0=A([x+3,-.6,1.40]);juggle(t,sl,x,-.35,cs=c,ph=.3,dist=.6*t,look=l0*(1-b)+P_[1]*b,lid=.55-.55*S(2.0,2.15,t),brow=.3-1.3*S(2.,2.15,t),ear=b);off('c1',.3);creamed(3,5,t);cam((x+1.95,-1.6,1.26),(x+.06,-.33,1.27),33,focus=(x+.3,-.35,1.3),fs=4,t=t)
def s_boom3(t):quick(t,'chk',16.0,-.9,.18,3.1,yaw=-20,sd=.4,bl_=BL,low=1)
CX=19.0
def cradle():CRAD.at(MM((CX-.62,.52,.62),rot('z',4)))
def mom(t,x=CX,y=.42,yaw=0,look=(0,0),arms=None,**f):
    MOM.show(True);MOM.put(x,y,yaw,look=look,lean=f.pop('lean',2))
    a=math.radians(yaw);R_=rot('z',yaw);
    for k,g in(('l',1),('r',-1)):
        q=A([.15*g,-.24,1.02]) if arms is None else A(arms)*[g,1,1];MOM.hand(k,R_@q+A([x,y,0]),d=R_@A([-.75*g,-.55,.2]) if arms is None else R_@A([.1*g,-.2,1]),curl=18)
    face(MOM,f.pop('ln',None),t,f.pop('off',0),seed=.2,**f)
def s_mom(t):
    base();cradle();x=CX+.75+.55*t;b=dict(baby=dict(mouth=.55+.25*math.sin(t*9),smile=1,lid=.2));juggle(t,['b0','baby','b2'],x,-.72,cs=Casc(.37,.46,y=-.56),ph=.2,dist=.85*t,look=(x+3,-.8,1.42),lid=.5,brow=.2,hp=-6,kws=b);u=S(.1,.5,t);v=S(.55,1.,t);w=S(1.2,2.8,t);mom(t,look=(-34*(1-v)-26*v*(1-w)+34*w,26*(1-v)),gaze=(-6+14*w,6*(1-v)),ln='m1',off=.95,browOuterUp=.4*v);cam((CX+.30,-3.75,1.42),(CX+.55,.0,1.20),29.5,focus=(CX,.2,1.3),fs=6,t=t)
def s_full(t):
    base();x=CX+2.8+.45*t;c=Casc(.37,.46,y=-.56);b=dict(baby=dict(mouth=.5+.35*math.sin(t*8),smile=1,lid=.25,look=(0,4)));l=A([x+2.2,1.6,1.5])*(1-S(2.2,2.6,t))+A([x+3,-.8,1.42])*S(2.2,2.6,t);juggle(t,['b0','baby','b2'],x,-.35,cs=c,ph=.1,dist=.45*t,look=l,lid=max(.55,bl(t,.9)),brow=.35,mouth=line(t,'a5',.4),kws=b);cam((x+2.15,-1.65,1.28),(x+.08,-.33,1.32),32,focus=(x+.4,-.35,1.3),fs=5,t=t)
FX=CX+5.0
def s_baby(t):
    base();J.show(True);x=FX;k=S(1.55,1.7,t);z=1.10;bp=A([x+.755,-.35,z+.20]);J.pose(x=x,y=-.35,yaw=90,t=t,hl=(.075,-.60,z-.02),hr=(-.075,-.60,z-.02),look=bp+A([0,0,.30]),lid=max(.42-.12*S(1.4,1.6,t),bl(t,2.75,3.3)),brow=-.35*k,mouth=line(t,'a6',.65),ear=.6*k,hp=4);baby(bp+A([-.10,0,.02]),rot('z',-62+5*math.sin(t*2)),look=(-16,3),mouth=.15+.65*S(2.0,2.2,t)*(1-0*t),smile=1,lid=max(.15,bl(t,3.0-1.3,3.2)),gaze=(0,0));cam((x+.36,-2.35,1.50),(x+.36,-.3,1.45),42,focus=(x+.4,-.42,1.45),fs=5,t=t)
def s_scream(t):
    base();x=FX;v=S(1.15,1.25,t);J.show(True);J.pose(x=x,y=-.35,yaw=90,t=t,hl=(.36,-.38,1.05+.35*v),hr=(-.36,-.38,1.05+.35*v),look=(x+3,-.5,1.40),lid=0,brow=-1,ear=1,mouth=max(line(t,'a7',.12,.9),1.15*v),tongue=1.*v,hroll=4*math.sin(t*50)*(.3+.7*v),bnc=math.sin(t*40),tailup=1,hp=-8*v,nl=(0,-1,.3),nr=(0,-1,.3),fl=(.2,0,1),fr=(-.2,0,1));off('s2',1.15);cam((x+1.28-.2*S(0,2,t),-1.02,1.36),(x+.17,-.35,1.33),33,focus=J.eyes[0],fs=4,t=t,shake=.3+.4*v)
def s_momscr(t):
    base();cradle();v=S(.05,.15,t);mom(t,yaw=25,look=(10,-14*v),arms=(.13,-.16,1.40),jawOpen=.75*v,eyeWide=.8,browOuterUp=.8,mouthFrown=.3);off('s3',.08);cam((CX+.42,-1.25,1.45),(CX+.02,.4,1.46),42,focus=(CX,.3,1.5),fs=4,t=t,shake=.3)
def s_up(t):
    base();x=FX;u=t-1.35;z=4.5-1.2*u*u if u<0 else 4.5-2.4*u*u;W=rot('x',-62)@rot('z',30+t*85)@rot('y',20*math.sin(t*1.4));baby((x+.15*t,-1.5,z),rot('z',90)@W,mouth=.75+.2*math.sin(t*9),smile=1,lid=.3,look=(0,-4),sc=1.);item('b0',(x+1.1-.1*t,-2.1,z-1.0-.6*(t-1)**2),t);item('b2',(x-.8,-1.1,z-.4-.8*(t-.8)**2),t,1);cam((x-1.5,-1.9,.9),(x+.15,-1.55,4.15),27,focus=(x+.2,-1.5,4.4),fs=8,t=t,key=75)
def s_boom4(t):
    base();ti=1.35;x=FX;P0=A([x+.55,-1.05,0]);zb=.5*G_*max(0,ti-t)*(ti-t+1.4);lk=P0+[0,0,min(9,zb+.4)];cradle();dn=t<ti;hug=S(ti,ti+.1,t)
    J.show(True);J.pose(x=x-.35,y=-.10,yaw=25,t=t,hl=(.30,-.42,1.25+.05*math.sin(t*20)),hr=(-.30,-.42,1.25+.05*math.cos(t*20)),look=lk if dn else P0+[0,0,.5],lid=0,brow=-1,mouth=.35+.3*hug,ear=1,tailup=1,crouch=.18*hug,hp=0,nl=(0,-.5,1),nr=(0,-.5,1))
    p=S(.0,1.2,t);mom(t,x=x+1.45,y=.05,yaw=-30,look=(-10,-38 if t<.75 else -38+58*S(.95,ti,t)),arms=(.16,-.25,1.30),jawOpen=.35,eyeWide=.7,browOuterUp=.9,lid=1. if ti<t<ti+.45 else 0)
    if t<ti:
        q=P0+[0,0,zb]
        if zb<3.6:baby(q+[0,0,.25],rot('z',20)@rot('x',-15),mouth=.8,smile=1)
    BL.go(P0,t-ti);cam((x+.55,-5.0,1.12),(x+.55,.0,1.22),29,focus=(x+.5,-.4,1.2),fs=7,t=t,shake=boomcam(t,ti),key=80)
def s_again(t):
    base();x=FX;P0=A([x+.55,-1.05,0]);u=S(.75,1.05,t);bz=.12+.56*u+.03*math.sin(max(0,t-1.0)*9)*math.exp(-max(0,t-1.0)*2);BL.go(P0,3.+t,skip=(1,));o=P0+[0,-.32,0]
    J.show(True);J.pose(x=x-.10,y=-.05,yaw=35,t=t,hl=(.22,-.40,1.05),hr=(-.22,-.40,1.05),look=o+[0,0,.7],lid=.12,brow=-1,mouth=.25+.15*(t>1),ear=1,crouch=.12);mom(t,x=x+1.18,y=.0,yaw=-38,look=(-4,26),arms=(.13,-.20,1.32),jawOpen=.25,browOuterUp=.9,eyeWide=.5);DOL[4].show(False)
    baby(o+[0,0,bz],rot('y',4*math.sin(t*3)*u),mouth=max(line(t,'b1',2.0,.9),.45*S(2.75,2.9,t)*(.7+.3*math.sin(t*20))),smile=1,lid=max(1-S(.95,1.15,t),bl(t,1.3,3.3)),gaze=(-14*S(1.45,1.6,t),-14*S(1.45,1.6,t)),look=(-12*S(1.45,1.65,t),-8*S(1.45,1.65,t)))
    DOL[0].at(MM(BABY.eyes+A([.02,.01,.112]),rot('y',4*math.sin(t*3)),.062));FS[1].pose(o+[.02,-.185,bz-.0],rot('y',10)@rot('z',94),.35*math.sin(t*21)*math.exp(-((t*1.1)%1.5)*2.5)+.15,.85) if u>.1 else FS[1].show(False);cam((x+.50,-3.05+.12*t,.72),(x+.55,-.6,.78),33,focus=o+[0,-.1,.6],fs=5,t=t,key=65)
KC=Casc(.50,.52,w=.36,y=-.42,z=1.36,dx=.10,dip=.10)
def king(p,yaw=0,ln=None,t=0,o=0,roll=0,pitch=0,crown_=False,look=(0,0),knees=True,**f):
    """seat of the king at world p"""
    KIN.show(True);KIN.put(0,0,0,sit=True,z=0,look=look);KIN.arm.matrix_world=MM(p,rot('z',yaw)@rot('y',roll)@rot('x',pitch))@Matrix.Translation((0,0,-KIN.pz+.13));KIN.inv=KIN.arm.matrix_world.inverted();KIN.ri=KIN.inv.to_3x3();M=KIN.arm.matrix_world
    for k,g in(('l',1),('r',-1)):q=M@Vector((.17*g,-.40,KIN.pz+.12));KIN.hand(k,q,d=M.to_3x3()@Vector((-.12*g,-1,-.25)),curl=20)
    face(KIN,ln,t,o,seed=1.1,**f)
    if crown_:CRN.at(M@Matrix.Translation(KIN.pos('head'))@KIN.glob('head').to_4x4()@Matrix.Translation(-KIN.head['head'])@CRM_)
JK=(TX,-.6)
def kingjug(t,ph=0,**k):
    tt=t+ph;c=KC;hl,hr=c.hand(0,tt),c.hand(1,tt);O=A([JK[0],JK[1],0]);kp=c.obj(0,tt)[0]+O;P1,P2=c.obj(1,tt)[0]+O,c.obj(2,tt)[0]+O;item('crn',P1,tt);item('sce',P2,tt);J.show(True);J.pose(x=JK[0],y=JK[1],yaw=0,t=t,hl=hl,hr=hr,nl=(0,0,1),nr=(0,0,1),fl=(.35,-.6,0),fr=(-.35,-.6,0),bnc=.6*math.sin(tt*2*math.pi),splay=.4,**k);return kp
def s_cured(t):
    base('k');kingjug(t,look=(TX+.1,-4,1.38),lid=max(.52,bl(t,1.7)),brow=.25,mouth=line(t,'a8',.45));
    for q in('crn','sce'):IT[q].show(False)
    cam((TX+.42,-2.80+.1*t,1.16),(TX+.01,-.72,1.19),40,focus=J.eyes[0],fs=4,t=t,key=26)
def s_king(t):
    base('k');kp=kingjug(t,ph=.62);king(kp,ln='q1',t=t,o=.65,browDown=.3,mouthFrown=.25,lid=.2,look=(4*math.sin(t*2),2),roll=3*math.sin(t*2.6));c=kp+A([0,-.1,.62]);cam((TX+.05+.6*(kp[0]-TX),-3.1,.35*c[2]+1.35),(kp[0],-.95,c[2]-.02),40,focus=(kp[0],-1.05,c[2]),fs=5,t=t,key=26)
def s_wide(t):
    base('k');kp=kingjug(t,ph=.1,look=(TX,-5,1.36),lid=max(.52,bl(t,2.6)),brow=.3);king(kp,t=t,browDown=.3,mouthFrown=.25,lid=.2,roll=3*math.sin(t*2.6));cam((TX-.7,-6.3+.12*t,1.25),(TX,-.4,1.88),30,focus=(TX,-.7,2),fs=8,t=t,key=0)
def s_ohno(t):
    base('k');u=S(.25,.5,t);v=S(.85,1.0,t);kp=kingjug(t*.0+.2);[IT[q].show(False) for q in('crn','sce')];J.pose(x=JK[0],y=JK[1],yaw=0,t=t,hl=(.33,-.42,1.40),hr=(-.33,-.42,1.40),fl=(.35,-.6,0),fr=(-.35,-.6,0),look=A([TX,-4,1.38])*(1-u)+A([TX+.25,-1.5,2.7])*u,lid=.52-.52*v,brow=.25-1.25*v,ear=v,mouth=line(t,'a9',.95));cam((TX-.12,-2.35,1.30),(TX,-.7,1.34),42,focus=J.eyes[0],fs=4,t=t,key=26)
KP=A([TX-.45,-2.0,0])
def s_boom5(t):
    base('k');ti=.62;v=S(ti,ti+.2,t);flail(t,JK[0]+.35,JK[1]+.1,-10,hp=-14)
    if t<ti:q=KP+A([0,0,.16+.5*G_*(ti-t)*(ti-t+.5)]);king(q,t=t,lid=0,browDown=.3,pitch=-8);item('crn',fall((TX+.2,-1.4,2.6),(.3,0,.6),t),t);item('sce',fall((TX+.8,-1.2,2.4),(.4,0,.6),t),t)
    BLK.go(KP,t-ti,h=.034);cam((TX-.6,-6.2,1.2),(TX-.1,-.8,1.42),28,focus=(TX,-1.2,1.2),fs=8,t=t,shake=boomcam(t,ti)*1.5,key=0)
def s_end(t):
    base('k');BLK.go(KP,4+t,h=.034,skip=(1,2,3,4,6),mound=.92);king(KP+A([0,-.12,.62]),yaw=6,t=t,lid=max(.35,0),browDown=.35,mouthFrown=.5,look=(18*S(2.2,2.7,t),0),gaze=(10*S(2.1,2.5,t),0));M=KIN.arm.matrix_world;hd=A(M@KIN.pos('head'))
    FS[1].pose(hd+A([0,-.03,.205]),rot('y',7)@rot('z',84),.10+.22*math.sin(t*19)*math.exp(-((t*.9)%1.5)*3),1.05)
    for i,(p,sc,R_) in enumerate((((.075,-.075,-.005),.030,rot('y',50)@rot('x',60)),((-.23,-.05,-.17),.10,rot('y',-20)),((.20,-.02,-.16),.085,rot('y',20)))):DOL[i+1 if i else 4].at(MM(hd+A(p),R_,sc))
    x,y=TX+.72,-1.55;c=Casc(.30,.36,z=.80,w=.19);u=S(2.95,3.2,t);v=S(3.55,3.65,t);sl=['f2','f3','f4'];look=A([TX+.3,-6,1.36]);P_=juggle(t,sl,x,y,yaw=-8,cs=c);b=S(.55,.85,t);lk=look*(1-b)+(P_[0]+A([0,0,.0]))*b;juggle(t,sl,x,y,yaw=-8,cs=c,look=lk*(1-v)+look*v,lid=.5-.5*u*1.0,brow=.2-.6*b-.8*u,mouth=max(line(t,'a10',1.15),1.1*v),tongue=.8*v,ear=max(b*.5,u),hroll=4*math.sin(t*50)*v);DOL[0].at(MM(J.world(J.hc)+J.W@J.H@A([.03,.02,.225]),J.W@J.H,.062));cam((TX+.10,-5.3+.12*t,1.22),(TX+.12,-1.7,1.12),33,focus=(TX+.2,-1.9,1.2),fs=7,t=t,key=20)
CARD=None
def s_card(t):
    global CARD
    base('k')
    for o in KS+TS:o.hide_render=True
    if CARD is None:
        CARD=mesh('card',[(-1.6,0,-.9),(1.6,0,-.9),(1.6,0,.9),(-1.6,0,.9)],[(0,1,2,3)],emis('cdm',(1,1,1),1),uv=[(0,0),(1,0),(1,1),(0,1)]);im=Image.new('RGB',(1600,900),(22,12,14));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',150);d.text((800,430),'Force of Habit',font=f,fill=(228,176,72),anchor='mm');m=CARD.data.materials[0];q=m.node_tree.nodes.new('ShaderNodeTexImage');q.image=img_from('cardi',np.asarray(im)[::-1]/255.);b_=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(q.outputs[0],b_.inputs['Emission Color']);b_.inputs['Base Color'].default_value=(0,0,0,1);b_.inputs['Specular IOR Level'].default_value=0;CARD.location=(TX,-60,20)
    CARD.hide_render=False;WB.inputs[1].default_value=.0
    y=-60.25;DOL[0].at(MM((TX-.52,y,20.10),rot('x',60),.11));DOL[1].at(MM((TX+.66,y,19.86),rot('x',60)@rot('z',70),.13));DOL[2].at(MM((TX+.15,y,19.70),rot('x',60)@rot('z',160),.07));z=20.16-.10*max(0,t-.3)-.25*max(0,t-1.0)**2;FS[1].pose((TX+.05,y,z),rot('z',0)@rot('x',90)@rot('z',0)@rot('y',0),.12*math.sin(t*9),1.0);FS[1].pose((TX+.32,y,z),rot('y',62)@rot('z',90),.25*math.sin(t*9),1.0);cam((TX,-62.6,20),(TX,-60,20),30,fs=16,t=0,key=60)
SHOTS=[('walk',5.5,s_walk),('grab',3.2,s_grab),('mypie',2.7,s_mypie),('deny',5.4,s_deny),('notball',2.5,s_notball),('boom1',3.1,s_boom1),('apple',2.8,s_apple),('new',3.2,s_new),('hat',2.0,s_hat),('bald',1.9,s_bald),('boom2',1.4,s_boom2),('chick',2.4,s_chick),('boom3',1.4,s_boom3),('mom',3.4,s_mom),('full',3.6,s_full),('baby',2.9,s_baby),('scream',2.1,s_scream),('momscr',.9,s_momscr),('up',2.3,s_up),('boom4',3.1,s_boom4),('again',3.6,s_again),('cured',4.6,s_cured),('king',2.6,s_king),('wide',2.5,s_wide),('ohno',2.3,s_ohno),('boom5',2.3,s_boom5),('end',4.1,s_end),('card',2.2,s_card)]
ED=[];f0=0;_s=0.
for n_,s_,fn in SHOTS:_s+=s_;k=round(_s*FPS)-f0;ED.append((n_,f0,k,fn));f0+=k
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
def setup(w,spp,th):
    for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
    wd.cycles.sampling_method='NONE'
    r=SC.render;c=SC.cycles;r.engine='CYCLES';c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=1;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=w*9//16;r.use_persistent_data=True;v=SC.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=th
def draw(f,out):
    n,a,k,fn=next(e for e in ED if e[1]<=f<e[1]+e[2]);SHOT[:]=[n,f/FPS]
    if CARD:CARD.hide_render=True
    fn((f-a)/FPS);SC.cycles.seed=f;SC.render.filepath=out;bpy.ops.render.render(write_still=True)
def batch(who,lim,th=2,rev=False):
    t00=time.time();setup(1152,2,th);last=8
    for n,a,k,_ in(ED[::-1] if rev else ED):
        for c in range(a,a+k,8):
            todo=[f for f in range(c,min(c+8,a+k)) if not os.path.exists(f'~/w/fr/{f:05d}.jpg')]
            if not todo:continue
            try:os.mkdir(f'~/w/cl/{c}')
            except FileExistsError:continue
            for f in todo:
                if time.time()-t00+last*1.3>lim:os._exit(0)
                t=time.time();o=f'~/w/st{who}.jpg';draw(f,o);os.replace(o,f'~/w/fr/{f:05d}.jpg');last=time.time()-t
if __name__=='__main__':
    if sys.argv[1]=='batch':batch(sys.argv[2],float(sys.argv[3]));os._exit(0)
    print('frames',f0,f0/FPS)
    if sys.argv[1]=='test':
        setup(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
        for q in sys.argv[5].split(','):
            n,_,u=q.partition('@');a=next(e[1] for e in ED if e[0]==n);t0=time.time()
            try:draw(a+int(float(u)*FPS),f'~/w/t/{n}_{u}.jpg');print('OK',q,round(time.time()-t0,1),flush=True)
            except Exception:import traceback;traceback.print_exc()
