from sets import *
import json,os,time,soundfile as sf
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
def say(t,*ls):
    """ls: (line, start)"""
    for k,o in ls:
        i=(t-o)*FPS
        if 0<=i<len(TR[k])-1:q=i-int(i);return float(TR[k][int(i)]*(1-q)+TR[k][int(i)+1]*q)*.36
    return 0.
def bl(t,seed=0,every=3.3):u=(t+seed)%every;return max(0,1-abs(u-.1)/.1) if u<.22 else 0
# ---- cast
DAD=Crab('dad');MUM=Crab('mum',shell=(.50,.17,.12),belly=(.74,.52,.40),suit=(.46,.39,.34),stripe=(.72,.68,.60),stache=.22,eye=(.20,.32,.16))
TEEN=Crab('teen',shell=(.46,.22,.08),belly=(.70,.52,.30),suit=(.20,.22,.20),stripe=(.55,.55,.50),stache=.42);KID=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36))
CAST=dict(dad=DAD,mum=MUM,teen=TEEN,kid=KID);XT={}
def stick(c,o,M):XT.setdefault(c.name,[]).append((o,M));return o
hair=noisy('hair',(.20,.16,.13),(.32,.27,.22),4,.6,(1,1,14),.5);pm=P('pearl',(.78,.74,.68),rough=.18,coat=1);cm=noisy('capm',(.40,.29,.10),(.44,.33,.12),8,.8);bm=P('bow',(.52,.30,.28),rough=.6)
TL=lambda x,y,z:Matrix.Translation((x,y,z));SCL=lambda a,b,c:Matrix.Diagonal((a,b,c,1))
for z,r,h_ in((.05,.20,.15),(.235,.085,.075)):stick(MUM,ball('hr',hair,1),TL(0,.07,.93+z)@SCL(r,r*.9,h_))
PRL=[ball('prl',pm,1,k=12) for _ in range(23)]
cap=lathe('cap',[(.235*math.cos(q),.17*math.sin(q)) for q in np.linspace(0,1.55,10)],cm);stick(TEEN,cap,TL(0,.05,.875)@Matrix.Rotation(.10,4,'X'))
stick(TEEN,box('brim',-.13,.13,.17,.40,-.006,.010,cm,.006),TL(0,.05,.885)@Matrix.Rotation(-.12,4,'X'))
stick(KID,ball('kn',bm,1),TL(0,-.06,.97)@SCL(.035,.03,.035))
for g in(1,-1):stick(KID,ball('bw',bm,1),TL(g*.085,-.06,.985)@Matrix.Rotation(g*-.35,4,'Y')@SCL(.075,.03,.052))
SPN=box('spn',-.007,.007,-.006,.0,-.16,.12,steel,.002);b_=ball('spb',steel,1);b_.parent=SPN;b_.matrix_local=TL(0,-.004,.14)@SCL(.026,.008,.036)
SG=GUM.bear('red',.15);HG=GUM.bear('red',.10);HGS=[GUM.bear(c,.10) for c in('green','yellow','orange','red','clear')];EXTRA=PRL+[SPN,b_,SG,HG]+HGS
VB=4*208
def after(c):
    """hats and jewellery follow the crab"""
    M=Matrix(c.mat().tolist())
    for o,L in XT.get(c.name,[]):o.matrix_world=M@L;o.hide_render=False
    if c is MUM:
        for i,o in enumerate(PRL):
            a=-math.pi/2+(i-11)*.088;f=max(0,-math.sin(a));z=.600-.105*float(ss(.35,.95,np.clip(f,0,1)))+.028-.034*math.cos((i-11)/11*1.2);p=c.body_pt((.500*math.cos(a)*1.02,-.415*abs(math.sin(a))-.022,z));o.matrix_world=TL(*p)@Matrix.Scale(.021*c._s,4);o.hide_render=False
def P_(c,x,y,s,**k):c._s=s;c.show(True);c.pose(x,y,s=s,**k);after(c)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));link(CAM);SC.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,t=0,shake=0):
    loc=Vector(loc)+Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*41),0,math.cos(t*47)))*.012*shake;tgt=Vector(tgt);CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus if focus is not None else tgt)-loc).length;d.dof.aperture_fstop=fs
def cu(c,yaw,dist,up,lens,aim=(0,0,0),t=0,fs=3.2):
    """portrait of a crab from direction yaw"""
    f=(Vector(c.eye_w[0])+Vector(c.eye_w[1]))/2*.45+Vector(c.mouth_world())*.55;a=math.radians(yaw);cam(f+Vector((math.sin(a)*dist,-math.cos(a)*dist,up)),f+Vector(aim),lens,focus=(Vector(c.eye_w[0])+Vector(c.eye_w[1]))/2,fs=fs,t=t)
def base(k):
    scene_on(k)
    for c in CAST.values():
        c.show(False)
        for o,_ in XT.get(c.name,[]):o.hide_render=True
    for o in EXTRA+PUD+COAT:o.hide_render=True
    FD.rotation_euler=(0,0,0);FL.data.energy=0;DOOR.rotation_euler=(0,0,0);STR.location=(C-.22,-.32,0)
def kin(p,**k):return dict(p=p,**k)
DX,DY,DYAW,DS=1.92,-.12,-58,1.25
def fam(t,look='dad',m=0,te=0,k=0,dad=None,lids=(.5,.55,.42),brow=(-.3,.1,-.8),spoon=0):
    """family round the table"""
    L=dict(dad=(DX-.4,DY-.2,1.3)).get(look,look)
    P_(MUM,-.62,1.02,1.05,yaw=14,mouth=m,look=L,lid=max(lids[0],bl(t,.4)),brow=brow[0],t=t,l=dict(q=(.36,-.60,.57),d=(-.7,-.6,-.1)),r=dict(q=(-.36,-.60,.57),d=(.7,-.6,-.1)))
    P_(TEEN,-1.86,-.10,.86,yaw=62,mouth=te,look=L,lid=max(lids[1],bl(t,1.7)),brow=brow[1],t=t+2,crouch=.1)
    P_(KID,.50,.98,.56,yaw=10,z=.40,mouth=k,look=L,lid=max(lids[2],bl(t,2.6,2.7)),brow=brow[2],t=t+4,r=dict(q=(-.42,-.62,.50+.03*math.sin(t*3)*spoon),d=(.1,-.9,.35),open=.05))
    g=KID.grip('r');SPN.matrix_world=TL(*g)@Matrix.Rotation(.25,4,'X')@Matrix.Rotation(.2,4,'Y');SPN.hide_render=b_.hide_render=False
LK=(-.9,-.55,.9)
def dad(t,m=0,look=LK,gum=True,**k):
    a=dict(lid=max(.5,bl(t,.9)),mouth=m,look=look,t=t,yaw=DYAW,l=dict(q=(.62,-.50,.60),d=(-.25,-.35,.8),pole=(.35,.25,-1)),r=dict(q=(-.44,-.52,.50),d=(.55,-.7,.1)));a.update(k);P_(DAD,DX,DY,DS,**a)
    if gum:sleeve(SG)
def sleeve(o,lift=.0):
    """gummy stuck on the front of the left forearm (limb 8)"""
    W=DAD.W['limbs'][8*440:];g=W[17*20:18*20];c=g.mean(0);f=nrm(A([math.sin(math.radians(DYAW+10)),-math.cos(math.radians(DYAW+10)),.15]));p=g[int(np.argmax((g-c)@f))];ax=Vector(W[18*20:19*20].mean(0)-W[14*20:15*20].mean(0)).normalized();stickon(o,p,p-c,ax,.15);return p
def stickon(o,p,n,up,sz):
    """bear's back on the surface at p, facing out along n"""
    n=Vector(n).normalized();y=-n;z=(Vector(up)-n*Vector(up).dot(n)).normalized();x=y.cross(z);M=Matrix((x,y,z)).transposed().to_4x4();o.matrix_world=Matrix.Translation(Vector(p)+n*sz*.10-z*sz*.45)@M@Matrix.Scale(sz,4);o.hide_render=False
# ---- shots
def s_wide(t):
    base('k');dad(t,say(t,('d1',1.5)),look=(-.8+.3*math.sin(t*1.1),-.55,.85));fam(t);cam((-.35+.05*t,-3.45+.07*t,1.42),(.10,.35,.72),24,focus=(0,.6,.9),fs=5,t=t)
def s_fridge(t):
    base('k');u=ss(.25,1.0,t);FD.rotation_euler=(0,0,math.radians(112*u));FL.data.energy=42*u;FD.rotation_euler=(0,0,math.radians(118*u));m=say(t,('d2',1.55))
    P_(DAD,2.42,.52,DS,yaw=178,pitch=7*ss(.7,1.3,t),mouth=m,gaze=(14*math.sin(t*2.2)*(t<1.6),-10+6*math.sin(t*1.5)),lid=.42,brow=-.4,t=t,r=dict(p=(2.42-.62+(-.0)*u,.95,1.0),d=(.3,.7,.2),open=.4));cam((2.42,2.39,1.02),(2.44,.6,.86),17,focus=(2.4,.95,1.1),fs=5,t=t)
def s_m1(t):
    base('k');fam(t,m=say(t,('m1',.4)),brow=(-.9,.1,-.8),lids=(.40,.55,.42));dad(t);cu(MUM,22,1.6,.04,33,(0,0,.06),t)
def s_d3(t):
    base('k');fam(t);dad(t,say(t,('d3',.35)),look=(-.9+.3*ss(1.5,1.9,t),-.6,.9),r=dict(q=(-.44,-.54,.56+.12*ss(.7,1.1,t)),d=(.1,-.7,.5),open=.2+.3*ss(.7,1.1,t)));cu(DAD,-44,2.0,.05,31,(0,0,-.06),t)
def s_t1(t):
    base('k');fam(t,te=say(t,('t1',.35)),look=(DX-.35,DY-1.0,.75));dad(t);cu(TEEN,48,1.4,.03,36,(0,0,.02),t)
def s_lint(t):
    base('k');fam(t,look=(DX-.35,DY-1.0,.75));m=say(t,('d4',1.05));up=ss(.1,.5,t)*(1-ss(2.5,2.9,t));e=ss(1.75,2.05,t);eat=ss(2.2,2.5,t);bk=ss(2.62,2.95,t);op=.50*ss(2.1,2.35,t)*(1-ss(2.52,2.66,t));gone=t>=2.05
    down=ss(.3,.5,t)*(1-ss(.85,1.0,t))+ss(1.55,1.75,t)*(1-ss(2.1,2.3,t))
    L_=dict(q=(.62-.02*up,-.50-.06*up,.60+.16*up),d=(-.25-.05*up,-.35,.8),pole=(.35,.25,-1));kw=dict(gum=not gone,lid=.5-.08*down,chew=(t-2.66)*13 if t>2.66 else None,l=L_)
    dad(t,max(m,op),**kw);s_=A(sleeve(SG));tgt=A(LK)*(1-down)+s_*down
    o0=A(DAD.body_pt((-.44,-.52,.50)));mo=A(DAD.body_pt((-.02,-.50,.56)));f=A([math.sin(math.radians(DYAW)),-math.cos(math.radians(DYAW)),0]);sg=s_+f*.07
    p=o0*(1-e)+sg*e;p=p*(1-eat)+mo*eat;p=p*(1-bk)+o0*bk;x=A([math.cos(math.radians(DYAW)),math.sin(math.radians(DYAW)),0]);d0=x*.55+f*.7+A([0,0,.1]);d1=x*.95+f*.15+A([0,0,.15]);d2=x*.55-f*.45+A([0,0,.25]);d=d0*(1-e)+d1*e;d=d*(1-eat)+d2*eat;d=d*(1-bk)+d0*bk
    dad(t,max(m,op),look=tuple(tgt),r=dict(p=tuple(p),d=tuple(d),open=.12+.4*ss(1.65,1.85,t)*(1-ss(2.0,2.1,t))),**kw);SG.hide_render=t>2.56
    if gone and t<=2.56:SG.matrix_world=TL(*DAD.grip('r'))@Matrix.Rotation(.5,4,'Y')@TL(0,0,-.07)@Matrix.Scale(.15,4)
    cu(DAD,-46,2.0,.05,31,(0,0,-.07),t)
def s_k1(t):
    base('k');fam(t,k=say(t,('k1',.35)),spoon=1);dad(t,gum=False);cu(KID,20,1.0,.0,36,(0,0,.0),t)
def s_d5(t):
    base('k');fam(t);dad(t,say(t,('d5',.4)),gum=False,look=(-.9+.35*ss(1.6,2.0,t),-.75+.35*ss(1.6,2.,t),.9),lid=max(.55,bl(t,.2,2.4)),brow=-.35,r=dict(q=(-.42,-.56,.55+.05*ss(1.3,1.7,t)),d=(-.25,-.8,.4),open=.35),l=dict(q=(.42,-.56,.55+.05*ss(1.3,1.7,t)),d=(.25,-.8,.4),open=.35));cu(DAD,-50,2.05-.09*t,.04,32,(0,0,-.03),t)
def s_k2(t):
    base('k');fam(t,k=say(t,('k2',.55)),lids=(.5,.55,.36));dad(t,gum=False);cu(KID,20,.92,.0,37,(0,0,.01),t)
def s_d6(t):
    base('k');fam(t);dad(t,say(t,('d6',.35)),gum=False,look=(-.5,-.2,.8),lid=max(.6,bl(t,.0,2.9)));cu(DAD,-50,1.62,.04,32,(0,0,.03),t)
def s_exit(t):
    base('k');d=max(0,t-.5)*.98+.0;x=1.75-d
    P_(DAD,x,-1.22,DS,yaw=0,dist=d,wdir=(-1,0),mouth=say(t,('d7',.75)),gaze=(-4,0),lid=.58,brow=-.5,t=t);fam(t,look=(x,-1.6,1.0));cam((-.15,-3.55,1.18),(-.12,0,.80),23,focus=(x,-1.6,1.),fs=7,t=t)
def coated(t,amt):pass
def s_dark(t):
    base('b');u=ss(.15,.75,t)*(1-ss(1.75,2.2,t));DOOR.rotation_euler=(0,0,math.radians(100*u));lit=u
    for l in BL:l.hide_render=True
    BB.inputs['Emission Strength'].default_value=.02
    y=2.35-1.35*ss(.5,1.75,t)*1.0;d=(2.35-y);P_(DAD,C,y+.75*(1-ss(.3,1.0,t)),DS,yaw=0,dist=d+.001,wdir=(0,-1),mouth=say(t,('d8',2.75)),gaze=(26*ss(2.2,2.5,t)*(1-ss(2.6,2.75,t))-22*ss(2.45,2.65,t)*(1-ss(2.8,3.,t)),0),lid=.4,t=t);cam((C+.12,-2.55+.05*t,1.02),(C,.8,.80),27,focus=(C,.6,1),fs=4,t=t)
def bright():
    for l in BL:l.hide_render=False
    BB.inputs['Emission Strength'].default_value=9;DRK.hide_render=True
def s_hoard(t):
    base('b');on=t>.42
    if on:bright()
    else:
        for l in BL:l.hide_render=True
        BB.inputs['Emission Strength'].default_value=.02
    pull=ss(.1,.42,t)*(1-ss(.5,.8,t));up=ss(.75,1.2,t);a=.5+.5*math.sin(t*5)
    P_(DAD,C,.35,DS,yaw=0,mouth=max(say(t,('d9',1.0)),.30*ss(3.0,3.2,t)),gaze=(18*math.sin(t*1.7)*up,4),lid=.5-.35*up,brow=.0,t=t,pitch=-7*up,r=dict(p=tuple(A([C-.24,-.33,1.62-.12*pull])*(1-up)+A([C-1.05,-.35,1.72+.05*a])*up),d=(-.25*up,-.25,.9),open=.1+.6*up),l=dict(q=(.47+.33*up,-.50+.1*up,.40+.88*up+.04*a*up),d=(.3*up-.4*(1-up),-.35-.3*(1-up),.85*up+.1),open=.1+.6*up))
    STR.location=(C-.22,-.32,-.12*pull);cam((C+.1-.03*t,-3.35-.03*t,1.72),(C,.1,.72),21,focus=(C,-.1,1.1),fs=7,t=t)
def s_aye(t):
    base('b');bright();e=ss(.35,.75,t)*(1-ss(.95,1.35,t));op=.62*ss(.2,.5,t)*(1-ss(.86,1.0,t));ch=(t-1.0)*13 if 1.0<t<1.7 else (t-2.95)*12 if t>2.95 else None
    mo=A([C-.02,.35-.62,.66]);lo=A([C-.62,-.42,.42]);p=lo*(1-e)+mo*e
    P_(DAD,C,.35,DS,yaw=0,mouth=max(op,say(t,('d10',1.72))),chew=ch,gaze=(-10*(1-ss(.8,1.1,t)),-6*(1-ss(.8,1.1,t))),lid=.45+.3*ss(1.0,1.2,t)*(1-ss(1.6,1.8,t)),t=t,r=dict(p=tuple(p),d=tuple(nrm(A([.55,.35,.35])*e+A([.2,-.7,.2])*(1-e))),open=.35))
    if t<.86:
        g=A(DAD.grip('r'))
        for i,o in enumerate(HGS):a=i*1.26;o.hide_render=False;o.matrix_world=TL(*(g+A([.05*math.cos(a),.05*math.sin(a),-.03+.03*(i%3)])))@Matrix.Rotation(a*2,4,Vector((1,.4*i,.3)).normalized())@Matrix.Scale(.13,4)
    cam((C+.35-.02*t,-1.95+.05*t,1.12),(C,.0,.96),31,focus=(C,-.15,1.1),fs=3.4,t=t)
# ---- gummies sticking to him
NC=1150;rc=np.random.default_rng(8)
def pick():
    out=[];q=DAD.P;rest={k:None for k in('shell','jacket','limbs','chitin')}
    V=DAD.SP[:NP*NT];th=np.arange(NP*NT)%NT;i=np.arange(NP*NT);ok=(V[:,2]>.60)&~((np.abs(V[:,0])<.31)&(V[:,1]<-.10)&(V[:,2]<.80))&~((np.abs(np.abs(V[:,0])-.135)<.06)&(V[:,1]<-.2)&(V[:,2]>.6))
    w=ok*np.sin(np.linspace(.03,math.pi-.03,NP)).repeat(NT);out+=[('shell',int(j),NT) for j in rc.choice(i,760,False,w/w.sum())]
    ok=np.zeros(len(DAD.J0));ok[3*NT:20*NT]=1;ok*=(DAD.J0[:,1]<.1)+.3;out+=[('jacket',int(j),NT) for j in rc.choice(len(ok),380,False,ok/ok.sum())]
    for q in range(10):
        ok=np.zeros(440);ok[(4 if q<8 else 7)*20:21*20]=1;out+=[('limbs',int(q*440+j),20) for j in rc.choice(440,84 if q>=8 else 54,False,ok/ok.sum())]
    b=8*126;out+=[('chitin',int(b+j),18) for j in rc.integers(18*3,18*11,26)]+[('chitin',int(b+556+j),18) for j in rc.integers(18*3,18*11,26)]
    return out
CO=pick();CO=CO[:0] if KONLY else CO;cc=['red','orange','yellow','green','clear'];COAT=[GUM.bear(cc[int(rc.integers(5))],.10) for _ in CO];CT=None;CR=[(rc.uniform(0,6.28),rc.uniform(.115,.150),rc.uniform(-1.3,1.3),rc.uniform(-.4,.9)) for _ in CO];print('coat',len(CO))
def times():
    """arrival order: his right claw first, then from the ground up"""
    global CT;CT=[]
    P_(DAD,C,.35,DS,yaw=0)
    for i,(k,j,n) in enumerate(CO):
        p=DAD.W[k][j];q=.10+.90*np.clip(p[2]/1.35,0,1)**1.15+rc.normal()*.05
        if (k=='limbs' and j>=9*440+10*20) or (k=='chitin' and j>=8*126+556):q=rc.uniform(-.30,.0)
        CT.append(float(q))
    CT[:]=[float(x) for x in CT]
times()
def coat(a,puddle=0.,float_=None):
    """a: 0 only the claw's first few .. 1 all of him"""
    if CT is None:times()
    ct=DAD.W['shell'][:NP*NT].mean(0)
    for i,(o,(k,j,n),T,(ph,sz,sx_,lz)) in enumerate(zip(COAT,CO,CT,CR)):
        u=(a-T)/.09
        if u<=0:continue
        W=DAD.W[k];p=W[j];m=len(W)
        if k in('shell','jacket'):q=j%NT;j2=j-q+(q+1)%NT;a_,b_=W[j2]-p,W[min(m-1,j+NT)]-p;nn=-np.cross(a_,b_)
        else:r=j-j%n if k=='limbs' else j-(j-8*126)%556%n;nn=p-W[r:r+n].mean(0);
        nn=nrm(nn)
        if k in('shell','jacket') and nn@(p-ct)<0:nn=-nn
        up=nrm(np.cross(nn,A([math.cos(ph),math.sin(ph),.3])));p=p+nn*.004
        if u<1:s_=A([p[0]+(p[0]-C)*.9+.2*math.cos(ph),p[1]-.35*abs(math.sin(ph)),.06]);v=ss(0,1,u);p=s_*(1-v)+p*v+nn*.20*math.sin(v*math.pi)
        if puddle>0:p=A([p[0],p[1],max(p[2],puddle)]);nn=nrm(nn*(1-ss(.3,.9,MELT[0]))+A([.2*math.cos(ph),-.5+.4*math.sin(ph),1.])*ss(.3,.9,MELT[0]))
        stickon(o,p,nn,up,sz)
        if puddle>0 and i%14>0:o.hide_render=bool(MELT[0]>.30+.62*((i*37)%100)/100)
MELT=[0.]
def body_c(t,a,m=0,**k):
    P_(DAD,C,.35,DS,yaw=k.pop('yaw',0),mouth=m,t=t,**k);coat(a)
def s_stick(t):
    base('b');bright();sh=ss(1.05,1.2,t)*(1-ss(2.5,2.8,t));w=math.sin(t*24)*sh;ink=ss(.1,.4,t);p=A([-.36+.06*w,-.62,.66+.05*w])
    body_c(t,-.02+.13*ss(1.3,3.3,t),say(t,('d11',.95)),lid=.5-.2*ss(.5,.7,t),brow=.5*ss(1,1.3,t),look=tuple(A([C-.45,-.42,.85])),r=dict(q=tuple(p),d=(.25+.2*w,-.35,.8),open=.35+.3*abs(w)));cam((C+.25,-2.15,1.05),(C-.12,.0,.84),35,focus=(C-.2,-.35,1.0),fs=4,t=t)
def s_coat(t):
    base('b');bright();a=.10+.68*np.clip(t/3.3,0,1)**1.1;w=math.sin(t*11)*(1-.5*ss(2,3,t))
    body_c(t,a,say(t,('d12',1.35)),lid=.22,brow=-.6,roll=2.5*w,gaze=(16*math.sin(t*3.1),-22*(1-ss(1.2,1.5,t))),r=dict(q=(-.55,-.50,.62+.10*w),d=(-.2,-.5,.7),open=.5),l=dict(q=(.55,-.50,.62-.10*w),d=(.2,-.5,.7),open=.5));cam((C+.05,-3.0+.12*t,1.35),(C,.1,.68),30,focus=(C,-.1,.9),fs=5,t=t)
def s_ohno(t):
    base('b');bright();body_c(t,.80+.30*ss(0,1.0,t),say(t,('d13',.75)),lid=.18+.3*ss(1.5,1.8,t),brow=-1,gaze=(0,3),r=dict(q=(-.5,-.52,.45),d=(-.1,-.7,.3),open=.2));cam((C+.06,-1.55+.06*t,1.02),(C,.0,.96),32,focus=(C,-.2,1.05),fs=4,t=t)
# ---- puddle
PC=A([C,-.12]);NR,NA=70,200;pa=np.arange(NA)*2*math.pi/NA;prr=np.linspace(0.004,1,NR)**.9
RO=.98*(1+.10*np.sin(pa*3+1)+.07*np.sin(pa*5+2.2)+.045*np.sin(pa*8+.4)+.03*np.sin(pa*13))*np.where(np.sin(pa)>0,.80,1.0)*(1+.22*np.cos(pa)**2)
def ptex():
    n=1100;y,x=np.mgrid[0:n,0:n].astype(np.float32)/n*2.8-1.4;r=np.random.default_rng(2);wx,wy=x.copy(),y.copy()
    for f,a in((1.6,.34),(3.1,.16),(6.3,.06)):
        p=r.uniform(0,6.28,4);wx,wy=wx+a*np.sin(f*wy+p[0]+.6*np.sin(f*wx+p[1])),wy+a*np.sin(f*wx+p[2]+.6*np.sin(f*wy+p[3]))
    s=lambda a,b,q:ss(a,b,q)[...,None];B,O,CR_=A([.04,.17,.66]),A([.62,.20,.06]),A([.82,.58,.36]);c=np.tile(B,(n,n,1));o=np.sin(wx*3.1+1)+np.sin(wy*2.5-wx*1.2+.6);c=c*(1-s(.5,.62,o))+O*s(.5,.62,o);c=c*(1-s(1.25,1.36,o))+CR_*s(1.25,1.36,o)
    q=o+.62
    for k in(-.13,0,.13):m=(1-s(.030,.044,np.abs(q-k)));c=c*(1-m)+.88*m
    g=np.sin(wy*4.1+2)+np.sin(wx*3.7-wy+4);m=s(1.55,1.65,g);c=c*(1-m)+A([.72,.03,.03])*m;m=s(1.5,1.6,-g);c=c*(1-m)+A([.86,.50,.04])*m;m=1-s(.12,.45,np.hypot(x/1.5,(y+.42)/.8));c=c*(1-m)+(CR_*.92)*m;return c
pmt=P('pudm',(1,1,1),rough=.16,coat=1,sss=.15);_t=pmt.node_tree.nodes.new('ShaderNodeTexImage');_t.image=img_from('pudt',ptex());pmt.node_tree.links.new(_t.outputs[0],pmt.node_tree.nodes['Principled BSDF'].inputs['Base Color']);pmt.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.03
px=(prr[:,None]*RO*np.cos(pa)).ravel();py=(prr[:,None]*RO*np.sin(pa)).ravel();f_=tube_faces(NR,NA,cap=False)+[tuple(range(NA))[::-1]];PM=mesh('pud',np.c_[px,py,0*px],[f[::-1] for f in f_],pmt,True,uv=sum([[((px[i])/2.8+.5,(py[i])/2.8+.5) for i in f[::-1]] for f in f_],[]))
MC=A([0,-.46]);lipm=P('plip',(.70,.40,.24),rough=.18,coat=1,sss=.1);LP=mesh('plip',np.zeros((48*12,3)),[(i*12+j,((i+1)%48)*12+j,((i+1)%48)*12+(j+1)%12,i*12+(j+1)%12) for i in range(48) for j in range(12)],lipm,True);HO=mesh('phole',np.zeros((49,3)),[(48,i,(i+1)%48) for i in range(48)],DAD.mm);PT=[box('pt',-.024,.024,-.010,.010,0,.05,DAD.mt,.004) for _ in range(6)]
FLT=[GUM.bear(cc[i%5],.10) for i in range(34)];rf=np.random.default_rng(4);FP=[]
while len(FP)<34:
    a,r=rf.uniform(0,6.28),rf.uniform(.25,.93);x,y=r*np.interp(a,np.r_[pa,6.29],np.r_[RO,RO[0]])*A([math.cos(a),math.sin(a)])
    if math.hypot(x/.34,(y+.46)/.22)>1 and min(math.hypot(x-.27,y-.02),math.hypot(x+.27,y-.02))>.17:FP.append((x,y,rf.uniform(-1.1,1.1),rf.uniform(-1.2,1.2),rf.uniform(0,6.28)))
PUD=[PM,LP,HO]+PT+FLT
SZ=lambda x,y:0
def puddle(t,g,o,teeth=True,wob=0.):
    """g: grown 0..1, o: mouth"""
    r=np.repeat(prr,NA);dm=np.hypot(px-MC[0],(py-MC[1])*1.4);z=.062*np.sqrt(np.clip(1-r**3.2,0,1))+.004*np.sin(px*7+t*1.7)*np.sin(py*6-t*1.3)*(1-r)+(.010*wob+.012*o)*np.sin(dm*26-t*17)*np.exp(-dm*3.2)
    q=.12+.88*g;PM.hide_render=g<=0;v=np.c_[px*q+PC[0],py*q+PC[1],z*min(1,g*1.6)+.002];PM.data.vertices.foreach_set('co',v.astype(np.float32).ravel());PM.data.update()
    if g<.98:return
    zt=.066;w,h=.235-.03*o,.012+.26*o;a=np.arange(48)*2*math.pi/48;L=np.c_[PC[0]+MC[0]+w*np.cos(a),PC[1]+MC[1]+h*np.sin(a)-.035*np.cos(a)**2*(1-o),np.full(48,zt+.006)];T=np.roll(L,-1,0)-np.roll(L,1,0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S=np.cross(T,[0,0,1.]);b=np.arange(12)*2*math.pi/12;rr=(.026+.004*np.sin(a*3+t))[:,None,None]
    LP.data.vertices.foreach_set('co',(L[:,None]+S[:,None]*np.cos(b)[None,:,None]*rr+A([0,0,1.])*np.sin(b)[None,:,None]*rr*.8).astype(np.float32).ravel());LP.data.update();HO.data.vertices.foreach_set('co',np.r_[L,L.mean(0)[None]].astype(np.float32).ravel());HO.data.update()
    for x in(LP,HO):x.hide_render=False
    for i,x in enumerate(PT):X=(i-2.5)/2.5*w*.62;x.hide_render=not(teeth and o>.05);x.matrix_world=TL(PC[0]+X,PC[1]+MC[1]+h*math.sqrt(max(0,1-(X/w)**2))-.018,zt+.012)@Matrix.Rotation(1.35,4,'X')
    for i,(x,(a_,b_2,rx,ry,rz)) in enumerate(zip(FLT,FP)):x.hide_render=False;x.matrix_world=TL(PC[0]+a_,PC[1]+b_2,.050+.004*math.sin(t*1.5+i))@Matrix.Rotation(rz+.05*math.sin(t+i),4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(.095,4)
EP=[A([.27,-.02]),A([-.27,-.02])]
def mwarp(m,g=1,t=0,hide=False):
    """melting: everything runs down and sinks under the puddle, the eyes ride down and float"""
    ey=[A(e) for e in DAD.eye_w] ;S=DS
    def lerp_eye(i):
        e=ey[i];u=ss(.05,.95,m);return A([e[0]*(1-u)+(PC[0]+EP[i][0])*u,e[1]*(1-u)+(PC[1]+EP[i][1])*u,e[2]*(1-m)**1.0+(.094+.005*math.sin(t*1.6+i))*m])-e
    def f(V,k):
        V=V.copy()
        if k in('eyes','iris','pupil'):n=len(V)//2;V[:n]+=lerp_eye(0);V[n:]+=lerp_eye(1);return V
        ld=None
        if k=='chitin':ld=V[-VB:].copy();ld[:416]+=lerp_eye(0);ld[416:]+=lerp_eye(1)
        h=V[:,2].copy();n1=vnoise(V-A([C,0,0]),5,1);zz=h*np.clip(1-m*(1.04+.16*n1),0,1)**1.15;sp=1+.42*np.sin(np.clip(m*1.2,0,1)*math.pi/2)*(1-np.clip(h/1.5,0,1))*(1-.75*ss(.6,1,m));cx,cy=PC[0],.35*(1-m)+PC[1]*m
        V[:,0]=cx+(V[:,0]-C)*sp*(1-.45*ss(.5,1,m));V[:,1]=cy+(V[:,1]-.35)*sp*(1-.45*ss(.5,1,m));V[:,2]=zz-.10*ss(.55,.95,m)
        if ld is not None:V[-VB:]=ld
        return V
    return f
def melted(t,m,o,g,lid=.5,gaze=(0,0),brow=0,wob=0):
    k=dict(yaw=0,t=t*.3,gaze=gaze,lid=lid,brow=brow,r=dict(q=(-.5,-.52,.45),d=(-.1,-.7,.3),open=.2));P_(DAD,C,.35,DS,mouth=o*(m<.9),**k);w=mwarp(m,g,t);P_(DAD,C,.35,DS,mouth=o*(m<.9),warp=w,**k);puddle(t,g,o if g>.98 else 0,wob=wob);MELT[0]=m
    if m>=1:
        for q in('limbs','cuffs','jacket','collar','zip','shell','cavity','teeth','tongue'):DAD.P[q]['o'].hide_render=True
def s_melt(t):
    base('b');bright();m=float(np.clip((t-.45)/3.0,0,1));m=.35*m+.65*m*m*(3-2*m);g=float(ss(.7,3.6,t));melted(t,min(m,.999),.22*ss(.6,1,t)*(1-ss(2,3,t)),min(g,.97),lid=.2+.25*ss(2.8,3.5,t),gaze=(0,-14*ss(.3,.8,t)*(1-ss(1.6,2.4,t))+26*m),brow=-1)
    coat(1.2,puddle=.045);cam((C+.10,-3.0,1.30-.05*t),(C,-.05,.70-.50*ss(.5,3.4,t)),31,focus=(C,-.15,.6),fs=5,t=t)
def pudbase(t,o=0,lid=.5,gaze=(0,40),wob=0,**k):melted(t,1.,o,1.,lid=lid,gaze=gaze,wob=wob,**k)
def doorfam(t,k=0,te=0,m=0):
    L=(C,-.2,.05);y=BY1+.62
    P_(MUM,C+.02,y+.62,1.05,yaw=0,z=.0,look=L,lid=.4,brow=-.5,t=t,mouth=m,crouch=-.35);P_(TEEN,C-.38,y+.10,.74,yaw=8,look=L,lid=.5,t=t+2,mouth=te);P_(KID,C+.36,y-.05,.60,yaw=-6,look=L,lid=.3,brow=-.6,t=t+4,mouth=k)
def s_door(t):
    base('b');bright();DOOR.rotation_euler=(0,0,math.radians(103*ss(.7,1.5,t)));pudbase(t,gaze=(0,40-0*ss(1,1.4,t)),lid=max(.45,bl(t,2.9)));doorfam(t,k=say(t,('k3',2.0)));cam((C-.05,-2.35+.05*t,1.12),(C,1.0,.36),30,focus=(C,2.0,.6),fs=6,t=t)
def s_soup(t):
    base('b');bright();DOOR.rotation_euler=(0,0,math.radians(103));pudbase(t);doorfam(t,te=say(t,('t2',.45)));cam((C+.02,-.05,.80),(C-.02,2.8,.78),33,focus=(C-.2,2.6,.85),fs=3.2,t=t)
def s_pud(t):
    base('b');bright();DOOR.rotation_euler=(0,0,math.radians(103));o=say(t,('d14',1.55));e=ss(.7,.95,t);pudbase(t,min(1,o*2.4),lid=max(.5,bl(t,2.3)),gaze=(14*(1-e)-0,30*(1-e)+12*e),wob=ss(1.4,1.6,t)*(1-ss(3.3,4.2,t)));u=ss(0,5,t);cam((C+.0,-1.75+.22*u,1.02-.10*u),(C,-.30,.05),35,focus=(C,-.35,.1),fs=5,t=t)
D=lambda k:LN[k]['dur']
SHOTS=[('wide',4.3,s_wide),('fridge',3.3,s_fridge),('m1',1.7,s_m1),('d3',2.6,s_d3),('t1',2.5,s_t1),('lint',3.7,s_lint),('k1',2.6,s_k1),('d5',5.0,s_d5),('k2',2.2,s_k2),('d6',3.3,s_d6),('exit',5.0,s_exit),('dark',4.0,s_dark),('hoard',4.0,s_hoard),('aye',3.7,s_aye),('stick',3.2,s_stick),('coat',3.4,s_coat),('ohno',2.0,s_ohno),('melt',4.4,s_melt),('door',3.4,s_door),('soup',2.1,s_soup),('pud',5.4,s_pud)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
def setup(w,spp,th):
    r=SC.render;c=SC.cycles;r.engine='CYCLES';c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=w*9//16;r.use_persistent_data=True;v=SC.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=th
def draw(f,out):
    n,a,k,fn=next(e for e in ED if e[1]<=f<e[1]+e[2]);fn((f-a)/FPS);SC.cycles.seed=f;SC.render.filepath=out;bpy.ops.render.render(write_still=True)
def batch(who,lim,th=2):
    t00=time.time();setup(1280,3,th);last=20;os.makedirs('~/w/cl',exist_ok=True)
    for n,a,k,_ in ED:
        if KONLY and a>=next(e[1] for e in ED if e[0]=='dark'):break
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
