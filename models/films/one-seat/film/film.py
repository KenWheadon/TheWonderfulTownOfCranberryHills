from lobby import *
import cast as K,lip as LP,os,time,json,soundfile as sf
FPS=24;LN=json.load(open('~/w/tts/lines.json'))
def track(k):
    a,sr=sf.read(f'~/w/tts/{k}.wav');n=int(len(a)/sr*FPS)+2;env=np.array([np.sqrt((a[max(0,int((i-.5)/FPS*sr)):int((i+.5)/FPS*sr)+1]**2).mean()) if i/FPS*sr<len(a) else 0 for i in range(n)]);env=np.clip(env/(env.max()*.6),0,1)
    seq=[[c,2.6 if c in '.,!?' else .25 if c==' ' else 1.5 if c in 'aɑæʌɐɒoɔʊəuɜeɛiɪ' else .9] for c in LN[k]['ph'] if c not in 'ˈˌː'];tot=sum(w for _,w in seq);v=np.full(n,.0);m=np.zeros(n);x=0
    for c,w in seq:
        t0,t1=x/tot*n,(x+w)/tot*n;x+=w;g=np.exp(-((np.arange(n)-(t0+t1)/2)/max((t1-t0)*.6,.9))**2)
        if c in 'mbpfv':m+=g
        else:v=np.maximum(v,g*(1 if c in 'aɑæʌɐɒ' else .75 if c in 'oɔəɛe' else .5 if c in 'uʊiɪɜ' else .28))
    return v*(.25+.75*env)*(1-.9*np.clip(m,0,1))*(env>.04)
TR={k:track(k) for k in LN}
OFFS={}
def line(t,k,o,g=.62):
    """mouth opening for line k starting at o"""
    OFFS.setdefault(SHOT[0],{})[k]=o;i=(t-o)*FPS
    if 0<=i<len(TR[k])-1:q=i-int(i);return min(1.05,float(TR[k][int(i)]*(1-q)+TR[k][int(i)+1]*q)**.72*1.12*g/.62)
    return 0.
SHOT=['']
def bl(t,seed=0,every=3.3):
    u=(t+seed)%every if every<8 else t+seed
    return max(0,1-abs(u-.1)/.1) if 0<=u<.22 else 0
# ---- cast
TOP=Llama('top',wool=(.80,.74,.64),suit=(.80,.02,.22),seed=1,chain=True);MID=Llama('mid',wool=(.50,.27,.12),suit=(.88,.48,.05),seed=2);BOT=Llama('bot',wool=(.16,.10,.07),suit=(.02,.42,.46),seed=3);GIR=Llama('gir',giraffe=True,necks=2.1,legs=1.5,seed=4)
ALL=[TOP,MID,BOT];GL=Glints();S_=.85
def bow(h):
    v=h.V[np.unique(K.LP.B['source'])] if hasattr(K,'LP') else h.V[np.unique(LP.B['source'])];z=h.head['neck_01'].z-.030;y=v[(abs(v[:,0])<.02)&(abs(v[:,2]-z)<.012)][:,1].min();m=P('bowt',(.012,.010,.012),rough=.35);b=Bldr=[]
    o1=mesh('bow',[(0,-.006,.006),(.045,-.004,.022),(.047,-.004,-.022),(0,-.006,-.006),(-.045,-.004,.022),(-.047,-.004,-.022),(0,.006,.006),(.045,.006,.022),(.047,.006,-.022),(0,.006,-.006),(-.045,.006,.022),(-.047,.006,-.022)],[(0,3,2,1),(0,4,5,3),(1,2,8,7),(4,10,11,5),(0,1,7,6),(3,9,8,2),(0,6,10,4),(3,5,11,9)],m);o2=ball('bowk',m,1);o2.parent=o1;o2.scale=(.011,.010,.012)
    o3=sign('tagd',pic('tagp','DEB',300,130,(40,14,12),(226,190,110),size=.75),0,0,.062,.027,0);z2=h.head['neck_01'].z-.145;y2=v[(abs(v[:,0]-.085)<.02)&(abs(v[:,2]-z2)<.02)][:,1].min()
    h.wr=[(o1,Matrix.Translation((0,y-.012,z))@Matrix.Rotation(-.25,4,'X'),'spine_03'),(o3,Matrix.Translation((.085,y2-.020,z2))@Matrix.Rotation(-.15,4,'X')@Matrix.Rotation(.18,4,'Z'),'spine_03')];h.xt=[o1,o2,o3]
DEB=K.Actor('deb',dict(gender=.08,age=.46,muscle=.45,weight=.5,race=dict(caucasian=.35,african=.25,asian=.4)),face=dict(eyeSize=-.2,lips=.2),items={'toigo_basic_tucked_t-shirt':dict(tint=(.52,.055,.07),gain=1.5,rough=.8,sheen=.3),'ponytail01':dict(tint=(.35,.25,.2),rough=.4),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'toigo_wool_pants':{}},skin='skin_young_asian_female.jpg',skintint=(.88,.74,.64),eyes='brown').init();bow(DEB)
DY=.66
def deb(t,ln=None,off=0,look=(0,0),gaze=(0,0),hands='counter',seed=0,lean=3,**f):
    """look (yaw, pitch); pitch<0 looks up. gaze likewise for the eyes"""
    DEB.show(True);DEB.put(0,DY,0,lean=lean,twist=.6*math.sin(t*.7),look=(look[0]+.6*math.sin(t*.9),look[1]+.5*math.sin(t*1.1)))
    j=.002*math.sin(t*1.6)
    DEB.hand('r',(-.20,.22,1.085+j),d=(.35,-1,-.10),curl=16)
    if hands=='sign':DEB.hand('l',(.40,.30,1.30),d=(.86,-.55,.35),curl=62);DEB.R['index_01_l']=DEB.R['index_02_l']=DEB.R['index_03_l']=Matrix.Identity(3)
    else:DEB.hand('l',(.20,.22,1.085+j),d=(-.35,-1,-.10),curl=16)
    if ln:OFFS.setdefault(SHOT[0],{})[ln]=off
    b=max(LP.blink(t,seed,3.7),f.pop('lid',0));T=LP.talk(ln,t-off) if ln else {};gz={}
    if gaze[0]>0:gz.update(eyeLookOutLeft=gaze[0]/30,eyeLookInRight=gaze[0]/30)
    else:gz.update(eyeLookInLeft=-gaze[0]/30,eyeLookOutRight=-gaze[0]/30)
    if gaze[1]<0:gz.update(eyeLookUpLeft=-gaze[1]/25,eyeLookUpRight=-gaze[1]/25)
    else:gz.update(eyeLookDownLeft=gaze[1]/25,eyeLookDownRight=gaze[1]/25)
    DEB.apply(LP.mix(T,dict(eyeBlink=b),dict(mouthFrown=.12),gz,f))
    for o,M,bn in DEB.wr:o.matrix_world=DEB.arm.matrix_world@Matrix.Translation(DEB.pos(bn))@DEB.glob(bn).to_4x4()@Matrix.Translation(-DEB.head[bn])@M
RISE=1.075
def stack(t,x=0,y=-1.10,yaw=180,z=0,pitch=0,dist=None,bunch=0,wob=1.,top={},mid={},bot={},whip=0,level=3):
    """BOT carries MID carries TOP; every level inherits the tilt of the one below"""
    fe=[(0,0,0)]*4;sag=.022+.004*math.sin(t*3.1);zz=0
    if bunch:fe=[(-sd*.025*bunch,(-.17 if h else .17)*bunch,0) for sd,h in FE]
    if dist is not None:
        fe=[];st=.46
        for i,(sd,h) in enumerate(FE):
            ph=(dist/(st*2)+(.5 if i in(1,2) else 0))%1
            if ph<.5:dy=-st/2+st*ph*2;dz=0;
            else:q=(ph-.5)*2;dy=st/2-st*float(ss(0,1,q));dz=.13*math.sin(q*math.pi)
            fe.append((0,dy/S_,dz/S_))
        sag+=.016*math.cos(dist/st*2*math.pi)
    d0=dict(t=t,s_=S_,neck=.50,lid=.56,brow=-.45,sag=sag,ear=(26,16),feet=fe);d0.update(bot);d0['lid']=max(d0['lid'],bl(t,.3,3.9));BOT.pose(x,y,z,yaw=yaw,pitch=pitch,**d0)
    lo=BOT;ls=sag;amp=wob*(1 if dist is None else 2.0)
    for i,(L,k,df) in enumerate(((MID,mid,dict(neck=.30,lid=.30,brow=-.6,ear=(8,8))),(TOP,top,dict(neck=.22,lid=.44,brow=.15,ear=(0,0))))):
        if i+2>level:break
        dy0=.075;feet=[(0,0,float(backz(.115,(.36 if h else -.34)+dy0))-RISE) for sd,h in FE];ph=dist*4.2 if dist is not None else t*1.35
        R_=lo.W@rot('y',amp*(.75*math.sin(ph+i*1.1)))@rot('x',amp*.35*math.sin(ph*1.3+i)+whip*(i+1));O=lo.world([.006*amp*math.sin(ph*.8+i*2),dy0,RISE-ls]);ls=.016+.004*math.sin(t*2.7+i)
        kk=dict(t=t+i*1.7,s_=S_,sag=ls,feet=feet);kk.update(df);kk.update(k);kk['lid']=max(kk['lid'],bl(t,1.3+i*1.1,3.4+i*.6));L.pose(M=(R_,O),**kk);lo=L
def gir(t,y=-5.6,**k):
    GIR.show(True);d=dict(t=t,s_=1.0,lid=.5,ear=(0,10),neck=.0,look=(0,0,1.9),chew=t*6.5);d.update(k);GIR.pose(d.pop('x',.15),y,yaw=d.pop('yaw',180),**d)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(CAM);SC.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,t=0,shake=0,gk=1.,roll=0):
    loc=Vector([float(q) for q in loc])+Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*41),0,math.cos(t*47)))*.012*shake;tgt=Vector([float(q) for q in tgt]);CAM.location=loc;q=(tgt-loc).to_track_quat('-Z','Y');CAM.rotation_euler=q.to_euler();d=CAM.data;d.lens=lens;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector([float(q) for q in(focus if focus is not None else tgt)])-loc).length;d.dof.aperture_fstop=fs
    GL.go([L for L in ALL if L.on],CAM,t,LS,gk)
def chair(on=True,x=-2.0,y=-1.7,yaw=90,pitch=0,broke=False):
    for o in CHP:o.hide_render=not on
    CH.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')
    if broke:LEG[2].hide_render=LEG[0].hide_render=True
def base(stk=True,d=True,g=True,ch=True,head=True):
    for L in ALL:L.show(stk)
    DEB.show(d);GIR.show(False)
    if g:gir(SHOT[1])
    chair(ch)
    for o in HEAD:o.hide_render=not head
    for o in BOOTH:o.hide_render=not head
    for o in SQ:o.hide_render=True
    NOR.hide_render=not head
CF=(0,DY-.10,1.52)
def port(L,ang,dist,up,lens,aim=(0,0,0),t=0,fs=3.):
    """portrait of a llama; ang: camera direction round the head, 0 = from the box office side (+y)"""
    f=A(L.headw);a=math.radians(ang);cam(f+A([math.sin(a)*dist,math.cos(a)*dist,up]),f+A(aim),lens,focus=L.eyes,fs=fs,t=t)
CK=lambda t,o=0:dict(chew=(t+o)*7.0)
# ---- shots
def s_door(t):
    base(g=False);d=min(t,4.6)*.62;d=d-0;y=-6.0+d*1.0;stack(t,y=y,dist=d,top=dict(mouth=line(t,'t1',.7),look=(-1.2,3,2.6),lid=.35),mid=dict(look=(-3.5,y+2,2.2)),bot=dict(mouth=line(t,'b1',3.45),look=(-.5,3,1.0)));deb(t,look=(0,16),gaze=(0,14));cam((-3.7+.1*t,-1.55-.05*t,1.15),(-.25,y+.1,1.72),21+0*t,focus=(0,y,1.8),fs=5,t=t)
def s_next(t):
    base(g=False);u=ss(1.15,1.6,t);stack(t);deb(t,'c1',.45,look=(-2,14-13*u),gaze=(0,12*(1-u)),browDown=.1);cam((-.30,-1.05,1.50),(0,DY,1.46),50,focus=(0,DY-.1,1.52),fs=3,t=t)
    for L in ALL:L.show(False)
    cam((-.30,-1.05,1.50),(.0,DY,1.45),44,focus=(0,DY-.1,1.52),fs=3,t=t)
def s_ask(t):
    base(d=False,head=False);l=(0,.7,1.45);stack(t,top=dict(mouth=line(t,'t2',.45),look=l,neck=.5),mid=dict(look=(0,.9,1.5),neck=.35,**CK(t)),bot=dict(look=(-.2,1,1.5),nz=.05,neck=.35));cam((-.40,1.22,1.44),(-.02,-1.2,2.14),16.2,focus=(0,-1.7,2.2),fs=6,t=t)
def s_up(t):
    base(g=False);a=ss(.3,.6,t);b=ss(1.05,1.4,t);c=ss(1.9,2.3,t);p=2-6*0*a-17*b-19*c;stack(t)
    for L in ALL:L.show(False)
    deb(t,'c2',2.95,look=(0,p),gaze=(0,-7*b-7*c),browOuterUp=.25*c,seed=1.2);cam((-.36,-.95,1.40),(0,DY,1.50),46,focus=(0,DY-.1,1.55),fs=3,t=t)
def s_no(t):
    base(d=False,head=False);stack(t,top=dict(mouth=line(t,'t3',.35),look=CF,hr=5*math.sin(t*5)*(t<1.4),lid=.38));port(TOP,-20,1.35,-.12,40,(0,0,-.05),t)
def s_three(t):
    base();stack(t,top=dict(look=CF),mid=dict(look=CF),bot=dict(look=CF));deb(t,'c3',.55,look=(0,-22),gaze=(0,-12));cam((-4.1,-1.35,1.75),(0,-.72,1.72),26,focus=(0,-.8,1.8),fs=6,t=t)
def s_one(t):
    base(d=False,head=False);u=ss(0,3.2,t);stack(t,top=dict(mouth=line(t,'t4',.4,.68),look=CF,lid=.24,brow=-.35,neck=.22+.18*ss(1.5,2.2,t)),mid=dict(look=CF));port(TOP,16,1.45-.25*u,-.16,38,(0,0,-.05),t)
def s_per(t):
    base(g=False);stack(t)
    for L in ALL:L.show(False)
    deb(t,'c4',.45,look=(0,-24),gaze=(0,-12),hands='sign',seed=.4);cam((-.30,-1.10,1.42),(.16,DY,1.42),36,focus=(0,DY-.1,1.55),fs=3,t=t)
def s_sign(t):
    base(stk=False,g=False,d=False);u=ss(.5,1.7,t);cam((1.52,-2.35+.95*u,1.60),(1.65,0,1.62-.16*u),42,fs=4,t=t)
def s_each(t):
    base(d=False,head=False);stack(t,mid=dict(mouth=line(t,'m1',.45),look=(1.62,.0,1.62),lid=.22,neck=.4),top=dict(look=(1.62,0,1.62)),bot=dict(look=(1.62,0,1.62)));port(MID,-22,1.35,-.02,38,(.0,0,.0),t)
def s_side(t):
    base(d=False,head=False);u=ss(.0,.35,t);v=ss(2.0,2.25,t);w=ss(1.0,1.5,t);stack(t,top=dict(mouth=line(t,'t5',.35),neck=.70+.25*u,nz=-.42*u,side=-.75*u,look=tuple(A([-.0,-.28,2.22])),lid=.42,brow=.8),mid=dict(mouth=line(t,'m2',2.1),neck=.35,look=tuple(A([-.5,2.2,2.2])*(1-w)+A([.35,.3,2.75])*w),hp=-8*(1-v),lid=.15,brow=-.8,ear=(30,20)));cam((-1.75,.62,2.35),(-.02,-1.62,2.42),32,focus=TOP.eyes,fs=5,t=t)
def s_legs(t):
    base(d=False,head=False);q=.5+.5*math.sin(t*9);stack(t,bot=dict(mouth=line(t,'b2',.55),look=(-.35,1.2,1.25),lid=.50+.08*q*(t<.5),brow=-.8,neck=.62,grit=.6 if t<.5 else 0,ear=(34,24)));port(BOT,-24,1.02,.13,30,(0,0,.06),t)
def s_watch(t):
    base(d=False,head=False);u=ss(1.45,1.8,t);stack(t,top=dict(mouth=line(t,'t6',.35),look=tuple(A(CF)*(1-u)+A([-2.4,-1.4,.5])*u),lid=.30,brow=.45),mid=dict(look=(-2,-1.0,1.8)));port(TOP,-8,1.3,-.10,40,(0,0,-.04),t)
CX,CY=-2.0,-1.75
def s_sit(t):
    base(g=True,d=True);t0=3.95;f=max(0,t-t0);k=ss(2.55,2.62,t)*(1-ss(2.9,3.3,t));p=1.5*ss(2.55,2.8,t)+ (60*f*f+5*ss(0,.08,f));w=.5+1.6*ss(2.5,2.8,t);look=lambda e:(-1.9,-6,2.2+e)
    b=ss(2.7,2.9,t);chair(True,CX,CY,90,pitch=p,broke=f>0);z=.46
    piv=A([CX+.20,CY,0.]);R_=rot('y',p);O=R_@(A([CX+.01,CY,z])-piv)+piv
    aim=(1.5,.4,1.2);gl=(CX+1.6,CY-3.5,2.2)
    stack(t,x=O[0],y=O[1],z=O[2],yaw=90,pitch=p,bunch=1,wob=w,whip=-1.0*min(f*10,1)+0*f,top=dict(mouth=line(t,'t7',.75),look=(1.0,-1.2,2.2) if t<2.7 else (CX+.9,CY-1.2,1.2),lid=.36-.36*b,brow=.3-1.2*b),mid=dict(look=(1.2,-1.0,1.8) if t<2.6 else (CX+.9,CY-1.,.3),lid=.3-.28*b),bot=dict(look=(1.4,-1.2,1.2) if t<2.6 else (CX+.6,CY-.5,.2),lid=.55-.4*b,grit=.5))
    deb(t,look=(-38,-14),gaze=(-14,-8));cam((-1.15,-6.3+.12*min(t,2.4),1.55),(-1.05,-1.2,1.93),20.5,focus=(CX,CY,2),fs=7,t=t,shake=.6*(f>0))
def s_crash(t):
    base(stk=False,g=False);r=np.random.default_rng(9);chair(False)
    deb(t,'c5',2.55,look=(-20*(1-ss(1.6,2.1,t))-14*ss(1.6,2.1,t),-4+12*ss(1.4,2.0,t)),gaze=(-10,6*ss(1.4,2.,t)),lid=max(0,1-abs(t-.36)/.1) if .26<t<.46 else 0,seed=1.0)
    for i,o in enumerate(SQ):
        a=r.uniform(0,1,8);x,y=(a[0]-.5)*1.5,-.75+a[1]*1.0;v=.40+.35*a[2];u=t-.35-1.5*a[3];z=2.35-v*max(u,0)
        if u<0:continue
        ld=1.050 if y>-.12 else .0;z=max(z,ld);mv=z>ld+.001;p=(x+.05*math.sin(u*5+a[4]*6)*mv,y+.04*math.cos(u*4+a[5]*6)*mv,z);o.matrix_world=Matrix.Translation(p)@(Matrix.Rotation(u*7+a[6]*6,4,'X')@Matrix.Rotation(u*5,4,'Y') if mv else Matrix.Identity(4));o.hide_render=False
    cam((-.26,-1.15,1.46),(0,DY,1.42),40,focus=(0,DY-.1,1.52),fs=4,t=t,shake=.9*max(0,1-t/.35))
HP=(-2.2,-2.3)
def lie(L,x,y,yaw,roll,h,**k):
    W=rot('z',yaw)@rot('y',roll);c=A([0,0,.88])*S_;c2=W@c;O=A([x,y,h])-c2;L.pose(M=(W,O),s_=S_,**k)
def heap(t,look=None,lift=1.,top={},mid={},bot={}):
    for L in ALL:L.show(True)
    leg=lambda a,q:[(sd*.10*q,(.10 if h else -.14)*q+.012*math.sin(t*2+i+a),.04*((i*7)%3)) for i,(sd,h) in enumerate(FE)]
    a=dict(t=t,feet=leg(0,1),lid=.5,ear=(10,40),look=look);a.update(bot);lie(BOT,HP[0]-.75,HP[1]+.55,-6,-94,.20,neck=.4,side=1.2*lift,hr=76*lift,nz=-.10-.15*lift,**a)
    a=dict(t=t,feet=leg(1,1.6),lid=.2,brow=-.7,ear=(10,-20),look=look);a.update(mid);lie(MID,HP[0]+.15,HP[1]+.75,6,178,.20,neck=1.5,nz=-.42,**a)
    a=dict(t=t,feet=leg(2,1.2),lid=.42,ear=(0,20),look=look);a.update(top);lie(TOP,HP[0]+1.05,HP[1]+.45,8,93,.21,neck=.35,side=-1.75*lift,hr=-80*lift,nz=-.10-.22*lift,**a)
    chair(True,HP[0]-.1,HP[1]+1.75,20,pitch=-88);CH.location.z=.32
def s_heap(t):
    base(g=False);deb(t,look=(-30,8));u=ss(1.2,1.9,t);heap(t,lift=u,look=tuple(A([-2.0,-6,.6])*(1-u)+A([-1.5,-5.5,.8])*u),mid=dict(lid=max(.2,bl(t,-1.0,9))));cam((-1.75,-5.3,.62),(-1.75,-1.6,.62),27,focus=(HP[0],HP[1]-.4,.5),fs=5,t=t)
    r=np.random.default_rng(3)
    for i,o in enumerate(SQ):x,y=HP[0]+.4+r.normal(0,1.0),HP[1]-.3+r.normal(0,.6);o.matrix_world=Matrix.Translation((x,y,.006))@Matrix.Rotation(r.uniform(-.4,.4),4,'X')@Matrix.Scale(1.4,4);o.hide_render=False
def gwin(t,m=0,**k):
    d=dict(y=-1.72,x=0,neck=1.15,nz=-1.0,look=CF,mouth=m,chew=None,lid=.46);d.update(k);gir(t,**d)
def s_gir(t):
    base(stk=False,g=False);gwin(t,line(t,'g1',.45,.5));deb(t,'c6',2.2,look=(0,-14),gaze=(0,-8),mouthSmile=.35*ss(2.0,2.4,t));cam((-3.7,-2.55,1.62),(-.05,-.62,1.62),27,focus=(0,-.6,1.9),fs=6,t=t)
def gwalk(t,x,y,d,**k):
    st=.62;fe=[]
    for i,(sd,h) in enumerate(FE):
        ph=(d/(st*2)+(.5 if i in(1,2) else 0))%1
        if ph<.5:dy=-st/2+st*ph*2;dz=0
        else:q=(ph-.5)*2;dy=st/2-st*float(ss(0,1,q));dz=.14*math.sin(q*math.pi)
        fe.append((0,dy,dz))
    gir(t,x=x,y=y,yaw=90,feet=fe,sag=.02+.02*math.cos(d/st*2*math.pi),neck=.12+.04*math.sin(d/st*2*math.pi),**k)
def s_end(t):
    base(g=False);d=.75*t;gx=.55+d;gwalk(t,gx,-.72,d,look=(6,-1.2,2.3),lid=.5);deb(t,look=(20,2));L_=(gx+.5,-.8,1.9);u=ss(2.75,3.0,t)
    heap(t,look=L_,top=dict(mouth=line(t,'t8',1.1),lid=.46,look=tuple(A(L_)*(1-u)+A([-1.6,-5.6,.7])*u)),mid=dict(lid=max(.22,bl(t,-3.0,9))));cam((-1.45,-4.55,.62),(-.62,-1.2,.98),25,focus=TOP.eyes,fs=8,t=t)
SHOTS=[('door',5.4,s_door),('next',2.2,s_next),('ask',4.0,s_ask),('up',4.5,s_up),('no',1.9,s_no),('three',2.5,s_three),('one',3.4,s_one),('per',1.9,s_per),('sign',2.1,s_sign),('each',1.9,s_each),('side',3.6,s_side),('legs',3.7,s_legs),('watch',2.3,s_watch),('sit',4.8,s_sit),('crash',4.3,s_crash),('heap',2.6,s_heap),('gir',4.6,s_gir),('end',4.0,s_end)]
ED=[];f0=0;_s=0.
for n,s,fn in SHOTS:_s+=s;k=round(_s*FPS)-f0;ED.append((n,f0,k,fn));f0+=k
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
def setup(w,spp,th):
    r=SC.render;c=SC.cycles;r.engine='CYCLES';c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=w*9//16;r.use_persistent_data=True;v=SC.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=th
def draw(f,out):
    n,a,k,fn=next(e for e in ED if e[1]<=f<e[1]+e[2]);SHOT[:]=[n,(f-a)/FPS+a/FPS];fn((f-a)/FPS);SC.cycles.seed=f;SC.render.filepath=out;bpy.ops.render.render(write_still=True)
def batch(who,lim,th=2):
    t00=time.time();setup(1152,2,th);last=8;os.makedirs('~/w/cl',exist_ok=True)
    for n,a,k,_ in ED:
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
    if sys.argv[1]=='test':      # test width spp threads shot@seconds,...
        setup(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
        for q in sys.argv[5].split(','):
            n,_,u=q.partition('@');a=next(e[1] for e in ED if e[0]==n);t0=time.time()
            try:draw(a+int(float(u)*FPS),f'~/w/t/{n}_{u}.jpg');print('OK',q,round(time.time()-t0,1),flush=True)
            except Exception:import traceback;traceback.print_exc()
