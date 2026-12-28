from park import *
import json,os,sys,time,soundfile as sf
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
def bl(t,seed=0,every=3.3):
    if every>8:u=t+seed
    else:u=(t+seed)%every
    return max(0,1-abs(u-.1)/.1) if 0<=u<.22 else 0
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
DX,DY,DYAW,DS=1.92,-.12,-58,1.25
def fam(t,look='dad',m=0,te=0,k=0,dad=None,lids=(.5,.55,.42),brow=(-.3,.1,-.8),spoon=0):
    """family round the table"""
    L=dict(dad=(DX-.4,DY-.2,1.3)).get(look,look)
    P_(MUM,-.62,1.02,1.05,yaw=14,mouth=m,look=L,lid=max(lids[0],bl(t,.4)),brow=brow[0],t=t,l=dict(q=(.36,-.60,.57),d=(-.7,-.6,-.1)),r=dict(q=(-.36,-.60,.57),d=(.7,-.6,-.1)))
    P_(TEEN,-1.86,-.10,.86,yaw=62,mouth=te,look=L,lid=max(lids[1],bl(t,1.7)),brow=brow[1],t=t+2,crouch=.1)
    P_(KID,.50,.98,.56,yaw=10,z=.40,mouth=k,look=L,lid=max(lids[2],bl(t,2.6,2.7)),brow=brow[2],t=t+4,r=dict(q=(-.42,-.62,.50+.03*math.sin(t*3)*spoon),d=(.1,-.9,.35),open=.05))
    g=KID.grip('r');SPN.matrix_world=TL(*g)@Matrix.Rotation(.25,4,'X')@Matrix.Rotation(.2,4,'Y');SPN.hide_render=b_.hide_render=False

# ---- props
PWH,PRED,PTL=A([.90,.93,.92]),A([.80,.035,.03]),A([.03,.52,.50])
def stripe_img():
    a=np.ones((8,240,3),np.float32)*PWH.astype(np.float32)
    for c in(20,100,180):a[:,c-11:c+11]=PRED;a[:,c+18:c+40]=PTL
    return a
pst=P('paste',(1,1,1),rough=.22,coat=.8);_t=pst.node_tree.nodes.new('ShaderNodeTexImage');_t.image=img_from('pst',stripe_img());pst.node_tree.links.new(_t.outputs[0],pst.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
RN,RK=90,24;RIB=Part('rib',tube_faces(RN,RK),pst,tuv(RN,RK)+[(.0,.5)]*(2*RK));RIB.set(np.random.rand(RN*RK,3))
def ribbon(P_n,r):
    """P_n path points (any count), r radii at those points"""
    P_n=A(P_n,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_n,axis=0),axis=1))];q=np.linspace(0,d[-1],RN);X=np.stack([np.interp(q,d,P_n[:,i]) for i in range(3)],1);RIB.set(tube(X,np.interp(q,d,r),RK,up=(0,0,1)));RIB.o.hide_render=False
tooth=P('tbh',(.05,.30,.75),rough=.25,coat=.8);brs=P('brs',(.85,.88,.90),rough=.7)
BR=box('brh',-.30,.24,-.022,.022,-.016,.016,tooth,.012);_h=box('brk',.22,.46,-.034,.034,-.016,.014,tooth,.012);_h.parent=BR;_b=[_h]
for i in range(9):
    for j in range(3):o=box('bri',.235+i*.025,.255+i*.025,-.030+j*.021,-.012+j*.021,.012,.085,brs,.003);o.parent=BR;_b.append(o)
BRS=[BR]+_b;SCB=1.0
def brush(p,d,up=(0,0,1),s=1.):
    """p: where the handle is held (local x=-.12)"""
    d=Vector(d).normalized();z=(Vector(up)-d*Vector(up).dot(d)).normalized();y=z.cross(d);M=Matrix((d,y,z)).transposed().to_4x4();M=Matrix.Translation(Vector(p))@M@Matrix.Scale(s,4)@TL(.12,0,0);BR.matrix_world=M
    for o in BRS:o.hide_render=False
    return lambda x,y_,z_:A(M@Vector((x,y_,z_)))
def noz(M,g=1.):
    """a finished swirl of paste sitting on the bristles, g 0..1 laid so far"""
    x=np.linspace(.25,.25+.19*g,60);w=np.linspace(0,1,60)*g;P=[M(a,.010*math.sin(b*24),.105+.016*abs(math.sin(b*14))) for a,b in zip(x,w)];r=.034*np.minimum(1,np.minimum((w+.03)/.10,1));return P,r
tl=Image.new('RGB',(900,900),(232,240,238));d_=ImageDraw.Draw(tl);d_.rectangle((0,560,900,700),fill=(200,30,34));d_.rectangle((0,710,900,760),fill=(20,140,140));fo=ImageFont.truetype(LB,118)
im2=Image.new('RGBA',(620,300),(0,0,0,0));dd=ImageDraw.Draw(im2);dd.text((310,80),'PINCER',font=fo,fill=(18,50,120),anchor='mm');dd.text((310,205),'MINT',font=fo,fill=(18,50,120),anchor='mm');im2=im2.resize((300,330));tl.paste(im2,(675-150,170),im2)
tbm=P('tubm',(1,1,1),rough=.3,coat=.6);_t=tbm.node_tree.nodes.new('ShaderNodeTexImage');_t.image=img_from('tubt',np.asarray(tl)[::-1]/255.);tbm.node_tree.links.new(_t.outputs[0],tbm.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
q=np.linspace(0,1,30);V=tube(np.c_[.010*np.sin(q*9),.012*np.sin(q*13),.26*q],np.interp(q,[0,.08,1],[.030,.062,.080]),32,up=(0,1,0),R2=np.interp(q,[0,.08,.3,.6,1],[.028,.022,.008,.006,.003]));V[:,1]+=.004*np.sin(V[:,0]*70+V[:,2]*50)
TUB=mesh('tub',V,tube_faces(30,32),tbm,True,uv=[(1.5-u_,v_) for u_,v_ in tuv(30,32)]+[(0,0)]*64);_c=lathe('tcap',[(.0,-.05),(.026,-.05),(.026,-.004),(.0,-.004)],tooth,k=20);_c.parent=TUB;TUBS=[TUB,_c]
# ---- paste on dad: fused blobs, three stages, in crab units
import gummy
def blobs(stage):
    r=np.random.default_rng(4);V=DAD.SP[:NP*NT];L=[];ok=np.where((V[:,1]<-.10)&(V[:,2]>.52)&~((np.abs(V[:,0])<.27)&(V[:,2]<.70)&(V[:,2]>.44)))[0]
    for j in r.choice(ok,(26,62,120)[stage],False):p=V[j];q=r.uniform(.045,.085)*(.8+.1*stage);L.append((*p,q,q*.75,q*.8))
    if stage>0:
        for g,h in((1,1.02),(-1,.99)):          # caps on the eyestalks, a big swirl on his head
            for i in range(4):L.append((g*.165+.012*math.sin(i*2),-.335+.012*i,h+.035*i-.01,.066-.014*i,.062-.012*i,.036))
        for i in range(34):u=i/33;a=u*17;L.append((.17*(1-u)*math.cos(a),-.02+.15*(1-u)*math.sin(a),.93+.26*u,.075*(1-.72*u),.075*(1-.72*u),.06*(1-.6*u)))
        for i in range(9):x=r.uniform(-.42,.42);x=x if abs(x)>.27 else .30*np.sign(x);[L.append((x,-.40+.10*(abs(x)>.35),.60-.045*k,.026,.024,.034)) for k in range(int(r.integers(2,5)))]
    return L
cpm=P('cpaste',(1,1,1),rough=.24,coat=.8);nt=cpm.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');wv=nt.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=2.6;wv.inputs['Distortion'].default_value=5;wv.inputs['Detail'].default_value=1;wv.wave_profile='SAW';rm=nt.nodes.new('ShaderNodeValToRGB');rm.color_ramp.interpolation='LINEAR';e=rm.color_ramp.elements;e[0].position=0;e[0].color=(*PWH,1);e[1].position=1;e[1].color=(*PWH,1)
for a,c in((.40,PWH),(.43,PRED),(.55,PRED),(.58,PWH),(.68,PWH),(.71,PTL),(.82,PTL),(.85,PWH)):x=e.new(a);x.color=(*c,1)
nt.links.new(tc.outputs['Object'],wv.inputs[0]);nt.links.new(wv.outputs[1],rm.inputs[0]);nt.links.new(rm.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
SPL=[]
for i in range(3):me=gummy._mesh('spl%d'%i,blobs(i),.014,4);me.materials.append(cpm);o=bpy.data.objects.new('spl',me);link(o);SPL.append(o)
def splat(i):SPL[i].matrix_world=Matrix(DAD.mat().tolist());SPL[i].hide_render=False
rq=np.random.default_rng(9);DRP=[ball('drp',cpm,1,k=12) for _ in range(46)];DR=[(rq.uniform(.18,1.6),rq.normal(0,.5,3),rq.uniform(.012,.036)) for _ in DRP]
stm=emis('star',(1,1,1),14);STA=mesh('star',[p for i in range(8) for p in [((1 if i%2==0 else .13)*(1 if i%4==0 else .7 if i%2==0 else 1)*math.sin(i*math.pi/4),0,(1 if i%2==0 else .13)*(1 if i%4==0 else .7 if i%2==0 else 1)*math.cos(i*math.pi/4))]],[tuple(range(8))],stm);STA.visible_shadow=False
EXTRA=PRL+[SPN,b_,RIB.o,STA]+BRS+TUBS+SPL+DRP;GS=1.15
def base(k):
    scene_on(k);GO.show(k=='p')
    for c in CAST.values():
        c.show(False)
        for o,_ in XT.get(c.name,[]):o.hide_render=True
    for o in EXTRA:o.hide_render=True
# ---- staging at the pond
GX_,GY_,GYAW=.10,0.,-58
def goose(t,teeth=False,**k):
    a=dict(t=t,lid=max(.40,bl(t,1.1,2.9)));a.update(k);yw=a.pop('yaw',GYAW);GO.pose(GX_,GY_,yw,GS,**a);GO.show(True,teeth)
def pdad(t,m=0,**k):
    a=dict(yaw=46,mouth=m,look=tuple(GO.eyes),lid=max(.5,bl(t,.6)),t=t);a.update(k);P_(DAD,-1.72,-.10,DS,**a)
def pkids(t,te=0,k=0,look=None,kid={},teen={}):
    L=tuple(GO.eyes) if look is None else look
    a=dict(yaw=-36,mouth=te,look=L,lid=max(.55,bl(t,1.9)),t=t+2);a.update(teen);P_(TEEN,1.72,.78,.86,**a)
    a=dict(yaw=-52,mouth=k,look=L,lid=max(.36,bl(t,2.6,2.7)),t=t+4);a.update(kid);P_(KID,1.12,-.22,.60,**a)
def gcu(yaw,dist,up,lens,t,aim=(0,0,0),fs=4):f=A(GO.eyes);a=math.radians(yaw);cam(f+A([math.sin(a)*dist,-math.cos(a)*dist,up]),f+A(aim),lens,focus=f,fs=fs,t=t)
def dadbrush(t,**k):
    p=A([-1.42,-1.02,.62]);pdad(t,r=dict(p=tuple(p),d=(.1,-.45,.85),open=.05),**k);M=brush(DAD.grip('r'),(-.22,-.12,.9),(.85,-.3,.3),.9);return M
def solo(c):
    c.show(False)
    for o,_ in XT.get(c.name,[]):o.hide_render=True
# ---- shots
def s_empty(t):
    base('k');sq=ss(.25,.45,t)*(1-ss(.6,.75,t))+ss(.85,1.0,t)*(1-ss(1.15,1.3,t));m=say(t,('d1',1.75));dn=ss(1.35,1.7,t)
    P_(DAD,DX,DY,DS,yaw=DYAW+6,mouth=m,t=t,look=tuple(A([1.05,-.95,.95])*(1-dn)+A([-.9,-.3,.9])*dn),lid=max(.5,bl(t,.5)),brow=-.55,r=dict(q=(-.20,-.70,.60-.05*dn),d=(.35,-.35,.85),open=.22-.12*sq),l=dict(q=(.46,-.56,.42),d=(-.4,-.7,.1)));fam(t);g=DAD.grip('r')
    TUB.matrix_world=TL(*(A(g)+A([0,-.0,-.10])))@Matrix.Rotation(math.radians(-34),4,'Z')@Matrix.Rotation(.12*math.sin(t*2)+.15,4,'Y')@Matrix.Diagonal((1-.10*sq,1,1,1))@Matrix.Scale(1.35,4)
    for o in TUBS:o.hide_render=False
    cu(DAD,-40,2.05,.02,30,(0,0,-.06),t,fs=6)
def s_buy(t):
    base('k');P_(DAD,DX,DY,DS,yaw=DYAW,t=t,look=(-.9,-.3,.9));fam(t,te=say(t,('t1',.35)));cu(TEEN,48,1.4,.03,36,(0,0,.02),t)
def s_need(t):
    base('k');u=ss(1.9,2.4,t);P_(DAD,DX,DY,DS,yaw=DYAW,mouth=say(t,('d2',.45)),t=t,look=tuple(A([-.9,-.4,.9])*(1-u)+A([-3.2,-.9,2.0])*u),lid=max(.5-.15*u,bl(t,.3)),brow=-.2,pitch=-3*u,r=dict(q=(-.44,-.54,.56+.14*u),d=(.1,-.7,.5+.4*u),open=.15+.2*u),l=dict(q=(.46,-.56,.42),d=(-.4,-.7,.1)));fam(t);cu(DAD,-46,1.95-.12*ss(0,3.9,t),.04,31,(0,0,-.02),t)
def s_wide(t):
    base('p');goose(t,hy=14*ss(2.8,3.3,t));pdad(t,say(t,('d3',1.0)),look=tuple(A([1.4,-.4,.8])*(1-ss(2.3,2.8,t))+A(GO.eyes)*ss(2.3,2.8,t)),r=dict(p=(-1.0,-.62,.80+.16*ss(2.2,2.7,t)),d=(.75,-.1,.4),open=.25));pkids(t);cam((.10-.05*t,-4.75+.10*t,1.18),(.08,.3,.80),25,focus=(0,0,1),fs=8,t=t)
def s_honk(t):
    base('p');h=ss(1.18,1.26,t)*(1-ss(1.62,1.78,t));goose(t,hy=6,beak=.85*h,neck=.10*h,stretch=.25*h,lid=max(.42-.15*h,bl(t,-.55,9)),hp=-4*h);pdad(t);pkids(t);gcu(-26,1.12,.03,42,t,(0,0,-.09))
def s_thing(t):
    base('p');goose(t);pdad(t);pkids(t,te=say(t,('t2',.3)),look=(-1.3,-.4,1.2));solo(KID);cu(TEEN,-34,1.5,.05,35,(0,0,.02),t)
def s_polite(t):
    base('p');h=ss(3.95,4.02,t)*(1-ss(4.35,4.5,t));b=ss(1.75,2.15,t)*(1-ss(3.45,3.8,t));goose(t,beak=.8*h,stretch=.2*h,neck=.25*h,lid=.40-.12*h);pdad(t,say(t,('d4',.35)),pitch=13*b,lid=max(.5+.25*b,bl(t,.6)),r=dict(q=(-.30+.12*b,-.60,.50+.04*b),d=(.5,-.6,.3),open=.08),l=dict(q=(.46,-.56,.46),d=(-.3,-.7,.2)));pkids(t)
    cam((-.62,-3.05,1.24),(-.66,.1,.95),28,focus=(-.5,-.2,1.1),fs=6,t=t)
def s_tickle(t):
    base('p');u=ss(1.5,2.1,t);w=u*(t>2.0);wb=ss(2.1,2.5,t);goose(t,wob=.7*wb,lid=.42-.30*ss(2.2,2.5,t)+.25*ss(3.2,3.6,t),stretch=.22*wb,hy=10*math.sin(t*3)*wb,puff=.25*ss(3.0,4.2,t));c=A([-.42,-.42,.62]);k=A([.03*math.sin(t*27),0,.035*math.cos(t*31)])*w;p=A([-1.05,-.72,.62])*(1-u)+c*u+k
    pdad(t,say(t,('d5',.3)),look=tuple(A(GO.eyes)*(1-u)+A([-.2,-.2,.6])*u),r=dict(p=tuple(p),d=(.93,.32,.1),open=.12+.22*abs(math.sin(t*15))*w));pkids(t);cam((-.55+.05*t,-2.55,1.02),(-.52,.05,.86),27,focus=(-.2,-.3,.8),fs=6,t=t)
def s_neck(t):
    base('p');u=float(np.clip((t-.25)/1.55,0,1));goose(t,yaw=GYAW-14,wob=.35*(1-ss(1.6,2,t)),stretch=.30,bulge=.12+.92*u,amp=ss(0,.3,t)*(1-ss(.9,1.0,u)),cheek=1.0*ss(1.55,1.95,t),lid=.12+.0*t,gaze=(0,0),hp=-3,beak=.0,puff=.2*(1-u));pdad(t);pkids(t);gcu(-10,1.55,-.05,36,t,(.02,0,-.24),fs=5)
def s_squirt(t):
    base('p');g=float(np.clip((t-.95)/1.45,0,1));o=ss(.25,.5,t)*(1-ss(2.45,2.75,t));goose(t,yaw=GYAW-14,beak=.42*o,cheek=1-ss(.6,2.3,t),stretch=.25,lid=.30+.25*ss(2.5,3,t),hp=8,bulge=.9 if t<2.3 else None,amp=.35*o)
    mo=A(GO.mouth);md=A(GO.mdir);tip=.25+.19*g;bp0=mo+md*.10+A([0,0,-.34]);dr=nrm(A([.80,.40,.0]));hold=bp0-dr*(tip+.12);pull=ss(2.7,3.2,t);hold=hold+(A([-.10,-.18,.05]))*pull
    pdad(t,say(t,('d6',2.3)),look=tuple(bp0),r=dict(p=tuple(hold),d=tuple(nrm(dr*.9+A([0,0,.2]))),open=.05),l=dict(q=(.46,-.56,.42),d=(-.4,-.7,.1)));M=brush(hold,dr,(0,0,1),1.)
    P,r=noz(M,max(g,.02))
    if t<2.62:
        f=float(ss(.42,.95,t));land=A(P[-1]);c=mo+md*.13;s0=mo-md*.03;arc=bez([s0,c,land+A([0,0,.12]),land],40);rr=np.full(40,.024)
        if f<1:arc=arc[:max(3,int(40*f))];rr=rr[:len(arc)]*np.minimum(1,(len(arc)-np.arange(len(arc)))/3.);ribbon(arc,rr) if t>.42 else None
        elif t<2.45:ribbon(np.r_[P,arc[::-1][1:]],np.r_[r,rr[1:]])
        else:
            u=(t-2.45)/.17;k=max(2,int(39*(1-u)));ribbon(np.r_[P,arc[::-1][1:k]],np.r_[r,rr[1:k]*np.linspace(1,.15,k-1)])
    else:ribbon(P,np.r_[r[:-5],r[-5:]*np.linspace(.9,.1,5)])
    pkids(t);a=mo;cam((a[0]-.28,a[1]-1.42,a[2]+.02),(a[0]-.13,a[1],a[2]-.13),36,focus=a,fs=5,t=t)
def loaded(t,**k):
    M=dadbrush(t,**k);P,r=noz(M);ribbon(P,np.r_[r[:-5],r[-5:]*np.linspace(.9,.1,5)])
def s_stripes(t):
    base('p');goose(t);loaded(t);pkids(t,te=say(t,('t3',.35)),look=(-1.0,-.8,1.1),teen=dict(brow=.3,lid=.25));solo(KID);cu(TEEN,-34,1.35,.05,36,(0,0,.02),t)
def s_try(t):
    base('p');goose(t);loaded(t,m=say(t,('d7',.35)),look=(1.2,-.3,.7));pkids(t);cu(DAD,38,1.95,.05,32,(.04,0,-.05),t)
def s_kid(t):
    base('p');w=ss(.35,.6,t);goose(t,yaw=GYAW,wob=1.5*w,puff=.25+.75*ss(.8,2.9,t),stretch=.5*w,lid=.30-.25*w,hy=16*math.sin(t*17)*w,cheek=1.2*ss(1.8,2.6,t),bulge=(t*1.6)%1 if t>.8 else None,amp=.8);pdad(t,lid=.3);k=lambda g:dict(p=(.44+.05*math.sin(t*35+g),-.20-g*.12,.50+.09*math.sin(t*29+g*1.7)),d=(-.95,.1,.15),open=.15+.35*abs(math.sin(t*23+g)))
    pkids(t,k=say(t,('k1',.3)),look=(.1,0,.7),kid=dict(l=k(1),r=k(-1),lid=.25,brow=.35,roll=3*math.sin(t*20)*w));cam((.78,-2.5,.98),(.36,.05,.80),28,focus=(.4,-.2,.7),fs=6,t=t,shake=.5*w)
def s_blast(t):
    base('p');o=ss(.42,.5,t)*(1-ss(2.35,2.6,t));goose(t,wob=1.3*(1-ss(2.2,2.6,t)),puff=1.0*(1-ss(.5,2.4,t)),stretch=.45,cheek=1.3*(1-ss(.5,.9,t)),beak=1.0*o,lid=.05+.4*ss(2.4,2.8,t),neck=.12*o,hp=2);hit=ss(.55,.75,t)
    st=ss(.6,.8,t);pdad(t,.0 if t<.6 else .12*(1-ss(.7,.9,t)),lid=.25+.75*st,pitch=-9*st*(1-ss(2.3,2.8,t))-0,roll=1.6*math.sin(t*37)*o*st,l=dict(q=(.62,-.45,.62+.2*st),d=(.4,-.4,.8),open=.6),r=dict(q=(-.62,-.45,.62+.2*st),d=(-.4,-.4,.8),open=.6));pkids(t)
    if t>.62:splat(0 if t<.95 else 1 if t<1.5 else 2)
    mo=A(GO.mouth);fc=A(DAD.body_pt((0,-.34,.80)))
    if .45<t<2.55:
        f=np.clip((t-.45)/.2,0,1);b=np.clip((t-2.33)/.2,0,1);q=np.linspace(b,f,40);w_=.05*np.sin(q*9-t*40);p=mo[None]*(1-q[:,None])+(fc)[None]*q[:,None];p[:,2]+=.16*np.sin(q*math.pi)+w_*q;p[:,0]+=0;p[:,1]+=.05*np.cos(q*8-t*37)*q;ribbon(p,(.026+.055*q)*(1+.15*np.sin(q*22-t*60)))
    for o_,(t0,v,s_) in zip(DRP,DR):
        u=t-.45-t0
        if u>0:
            p=fc+A([.35+.5*abs(v[0]),v[1]*1.3,.9+1.2*abs(v[2])])*u+A([0,0,-4.0])*u*u
            if p[2]>.02 and u<1.4:o_.matrix_world=TL(*p)@SCL(s_,s_,s_*1.3);o_.hide_render=False
    cam((-.68,-3.0+.0*t,1.16),(-.72,.1,.98),27,focus=(-1.2,-.3,1.),fs=7,t=t,shake=.8*o)
def cov(t,m=0,**k):
    a=dict(lid=max(.5,bl(t,-.75,9)),look=(.9,-1.6,1.2));a.update(k);pdad(t,m,**a);splat(2)
def s_covered(t):
    base('p');goose(t);u=ss(1.0,1.3,t)*(1-ss(3.4,3.7,t));cov(t,say(t,('d8',1.75)),lid=max(.42,1-ss(.55,.75,t),bl(t,-1.05,9)),brow=-.3,look=(-.55,-2.4,1.15));pkids(t)
    p=A(DAD.body_pt((.17,-.40,1.0)));y=max(0,t-.95);q=p+A([.0,-.05,-.03*ss(.3,.95,t)-3.2*y*y]);DRP[0].matrix_world=TL(*q)@SCL(.036,.036,.05);DRP[0].hide_render=q[2]<.05
    cu(DAD,28,2.05,.06,31,(0,0,.06),t,fs=6)
def s_did(t):
    base('p');goose(t);cov(t);u=abs(math.sin(t*8))*ss(.3,.5,t);k=lambda g:dict(q=(g*.62,-.35,.92+.12*u),d=(g*.2,-.2,.95),open=.5);pkids(t,k=say(t,('k2',.4)),look=(-1.2,-.5,1.1),kid=dict(l=k(1),r=k(-1),z=.07*u,lid=.15,brow=.0));solo(TEEN);cu(KID,-34,1.25,.02,34,(0,0,.05),t)
def grin(t,a,b,**k):u=ss(a,b,t);k0=dict(hy=36*u,beak=.36*u,lid=.42-.04*u,cheek=.25*u,hp=-3*u);k0.update(k);goose(t,teeth=u>.02,**k0)
def star(t,t0):
    u=(t-t0)/.55
    if 0<u<1:
        m=CAM.matrix_world.to_3x3() if False else CAM.rotation_euler.to_matrix();p=A(GO.mouth)+A(m@Vector((-.045,-.005,.14)));s_=.062*math.sin(u*math.pi);STA.matrix_world=TL(*p)@m.to_4x4()@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Rotation(u*1.2,4,'Y')@Matrix.Scale(s_,4);STA.hide_render=False
def s_teeth(t):
    base('p');grin(t,.55,1.35);cov(t);pkids(t);gcu(6,1.02,-.02,46,t,(-.05,0,-.07),fs=5);star(t,1.55)
def s_why(t):
    base('p');grin(9,.55,1.25);cov(t);pkids(t,te=say(t,('t4',.35)),teen=dict(lid=.12,brow=-.6));solo(KID);cu(TEEN,-34,1.3,.05,36,(0,0,.02),t)
def s_end(t):
    base('p');grin(9+t,.5,1.2,hy=36,lid=max(.38,bl(t,-2.6,9)));cov(t,say(t,('d9',.6)),lid=max(.5,bl(t,-2.1,9)),look=(.2,-3.0,1.25));pkids(t,look=(-1.2,-.5,1.1));cam((-.55,-3.35-.10*t,1.18),(-.55,.1,.92),27,focus=(-.6,-.2,1.1),fs=7,t=t);star(t,2.35)
SHOTS=[('empty',4.0+.2,s_empty),('buy',1.9,s_buy),('need',3.9,s_need),('wide',4.9,s_wide),('honk',2.3,s_honk),('thing',2.2,s_thing),('polite',4.9,s_polite),('tickle',4.3,s_tickle),('neck',2.6,s_neck),('squirt',4.3,s_squirt),('stripes',1.9,s_stripes),('try',2.5,s_try),('kid',3.0,s_kid),('blast',3.0,s_blast),('covered',3.8,s_covered),('did',2.0,s_did),('teeth',2.7,s_teeth),('why',2.2,s_why),('end',3.4,s_end)]
ED=[];f0=0;_s=0.
for n,s,fn in SHOTS:_s+=s;k=round(_s*FPS)-f0;ED.append((n,f0,k,fn));f0+=k
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
def setup(w,spp,th):
    r=SC.render;c=SC.cycles;r.engine='CYCLES';c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=w*9//16;r.use_persistent_data=True;v=SC.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=th
def draw(f,out):
    n,a,k,fn=next(e for e in ED if e[1]<=f<e[1]+e[2]);fn((f-a)/FPS);SC.cycles.seed=f;SC.render.filepath=out;bpy.ops.render.render(write_still=True)
def batch(who,lim,th=2):
    t00=time.time();setup(1024,2,th);last=8;os.makedirs('~/w/cl',exist_ok=True)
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
