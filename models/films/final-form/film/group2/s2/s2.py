# Final Form, scene 2: the closed burger place. Dry Eye Eel is handed a bucket containing the crab who ate him.
exec(open('~/w/s2/kitch.py').read());exec(open('~/w/s2/eelbits.py').read())
HERE=set(bpy.context.scene.objects)
# ---- wire basket
def basket(X=.50,Y=.36,H=.17,d=.034):
    V=[];F=[]
    def pl(o,u,v,nu,nv):
        b=len(V)
        for i in range(nu+1):
            for j in range(nv+1):V.append(tuple(Vector(o)+Vector(u)*i/nu+Vector(v)*j/nv))
        for i in range(nu):
            for j in range(nv):F.append((b+i*(nv+1)+j,b+(i+1)*(nv+1)+j,b+(i+1)*(nv+1)+j+1,b+i*(nv+1)+j+1))
    nx,ny,nz=round(2*X/d),round(2*Y/d),round(H/d);pl((-X,-Y,0),(2*X,0,0),(0,2*Y,0),nx,ny)
    for y in(-Y,Y):pl((-X,y,0),(2*X,0,0),(0,0,H),nx,nz)
    for x in(-X,X):pl((x,-Y,0),(0,2*Y,0),(0,0,H),ny,nz)
    m=steel_('bsk',(.46,.40,.30),.35,20);o=new('basket',V,F,m);w_=o.modifiers.new('w','WIREFRAME');w_.thickness=.0052;w_.use_replace=True;L=[o]
    r=_tubeob('brim',[(-X,-Y,H),(0,-Y,H),(X,-Y,H),(X,0,H),(X,Y,H),(0,Y,H),(-X,Y,H),(-X,0,H),(-X,-Y,H)],.006,m,8);L.append(r)
    for g in(1,-1):L.append(_tubeob('bh',[(-.34+g*.09,-Y,H-.05),(-.34+g*.075,-Y-.05,H+.06),(-.34+g*.03,-Y-.20,H+.16)],.006,m,8,up=(1,0,0)))
    L.append(_tubeob('bg',[(-.34,-Y-.18,H+.147),(-.34,-Y-.27,H+.21),(-.34,-Y-.36,H+.27)],.017,mat('bgr',color=(.40,.02,.015),rough=.4,coat=.3),14,up=(1,0,0)))
    e=bpy.data.objects.new('bskt',None);sc().objects.link(e)
    for q in L:q.parent=e
    return e,L
BSK,BSKO=basket()
# ---- prep table with the folded tracksuit
TX0,TX1,TY0,TY1,TZ=1.24,2.30,-.62,-.04,.74
kst_=bpy.data.materials['kst'];TAB=[box('tt',TX0,TX1,TY0,TY1,TZ-.035,TZ,kst_,.006),box('tsh',TX0+.05,TX1-.05,TY0+.05,TY1-.05,.20,.22,kst_,.004)]+[cyl('tl',.02,0,TZ-.03,x,y,kst_,14) for x in(TX0+.05,TX1-.05) for y in(TY0+.05,TY1-.05)]
COB=(.05,.20,.72)
def suitcloth(name,stripes,ax='X',w=.052):
    im=Image.new('RGB',(256,8),tuple(int(255*v**(1/2.2)) for v in COB));d_=ImageDraw.Draw(im)
    if stripes:
        for c in(-1,0,1):d_.rectangle((128+c*30-5,0,128+c*30+5,8),fill=(236,236,232))
    im.save(TX+name+'.png');m=mat(name,TX+name+'.png',rough=.6,sheen=.35);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=16;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.3;c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector']);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.6;u.inputs['Distance'].default_value=.02;nt.links.new(n.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal']);return m
cl0,cl1=suitcloth('cobp',0),suitcloth('cobs',1);SUIT=[]
for i,(z0,z1,q) in enumerate(((0,.040,0),(.036,.074,.012),(.070,.100,.02))):
    o=box('fold',1.86+q,2.24-q*.5,-.52+q,-.14-q,TZ+z0,TZ+z1,cl0,.017);o.modifiers['b'].segments=4;o.data.shade_smooth();SUIT.append(o)
def sleeve():
    """flat empty sleeve over the right edge of the table"""
    P=[(2.02,-.33,TZ+.108),(2.16,-.34,TZ+.110),(2.26,-.345,TZ+.098),(2.325,-.35,TZ+.040),(2.338,-.352,TZ-.05),(2.342,-.356,TZ-.17),(2.346,-.350,TZ-.28),(2.352,-.345,TZ-.38)];P=cr(np.array(P),np.linspace(0,1,40));n=len(P);W=np.interp(np.linspace(0,1,n),[0,.4,1],[.105,.090,.066]);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Y=np.tile([0,1.,0],(n,1));N=np.cross(T,Y);k=24;V=[];uv=[]
    for i in range(n):
        for j in range(k):a=2*math.pi*j/k;V.append(P[i]+Y[i]*W[i]*math.cos(a)+N[i]*(.017+.005*math.sin(i*.8+3*a))*math.sin(a))
    F=[];U=[]
    for i in range(n-1):
        for j in range(k):F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j));f=lambda q:.5-.5*math.cos(2*math.pi*q/k);U+=[(f(j),i/n),(f(j+1),i/n),(f(j+1),(i+1)/n),(f(j),(i+1)/n)]
    return new('sleeve',V,F,cl1,True,U),P[-1],P[26]
SLV,SE,SL=sleeve();SUIT.append(SLV);cu_=cyl('cuff',.074,-.045,.0,0,0,mat('cufr',color=tuple(.6*v for v in COB),rough=.7),28,.068);cu_.matrix_world=Matrix.Translation(Vector(SE.tolist()))@Matrix.Diagonal((.30,1,1,1));SUIT.append(cu_)
GUM=Gummies();LINT=GUM.bear('red',.030);LINT.rotation_mode='QUATERNION'
BK=Bucket();TG=Tongs()
# ---- crab wife and four-year-old
MUM=Crab('mum',shell=(.50,.17,.12),belly=(.74,.52,.40),suit=(.46,.39,.34),stripe=(.72,.68,.60),stache=.22,eye=(.20,.32,.16));KID=Crab('kid',shell=(.66,.26,.14),belly=(.84,.62,.46),suit=(.50,.36,.34),stripe=(.78,.74,.70),stache=.15,spines=False,eye=(.16,.26,.36));XT={'mum':[],'kid':[]}
def ball(n,m,k=28):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=k,ring_count=k//2,radius=1);o=bpy.context.object;o.name=n;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
TL=lambda x,y,z:Matrix.Translation((x,y,z));SCL=lambda a,b,c:Matrix.Diagonal((a,b,c,1));hair=noise_mat('hairm',(.20,.16,.13),(.32,.27,.22),14,.7);prm=mat('pearl',color=(.78,.74,.68),rough=.18,coat=1);bwm=mat('bow',color=(.52,.10,.12),rough=.6)
for z,r,h_ in((.05,.20,.15),(.235,.085,.075)):XT['mum'].append((ball('hr',hair),TL(0,.07,.93+z)@SCL(r,r*.9,h_)))
PRL=[ball('prl',prm,12) for _ in range(23)]
XT['kid'].append((ball('kn',bwm),TL(0,-.06,.97)@SCL(.035,.03,.035)))
for g in(1,-1):XT['kid'].append((ball('bw',bwm),TL(g*.085,-.06,.985)@Matrix.Rotation(g*-.35,4,'Y')@SCL(.075,.03,.052)))
def smv(a,b,x):u=np.clip((x-a)/(b-a),0,1);return float(u*u*(3-2*u))
def put(c,x,y,s,say=None,off=0,t=0,base=0.,bl=.4,lid=.5,**k):
    c.show(True);c.pose(x,y,s=s,t=t,mouth=max(base,.40*mouth_of(say,t,off)),lid=max(lid,blink(t,bl)),**k);M=Matrix(c.mat().tolist())
    for o,L in XT[c.name]:o.matrix_world=M@L;o.hide_render=False
    if c is MUM:
        for i,o in enumerate(PRL):a=-math.pi/2+(i-11)*.088;f=max(0,-math.sin(a));z=.600-.105*smv(.35,.95,f)+.028-.034*math.cos((i-11)/11*1.2);p=c.body_pt((.500*math.cos(a)*1.02,-.415*abs(math.sin(a))-.022,z));o.matrix_world=TL(*p)@Matrix.Scale(.021*s,4);o.hide_render=False
# ---- burner under the fryer, built away from the set
BY=-20.;BRN=[];iron=noise_mat('iron',(.045,.04,.038),(.10,.08,.065),30,.6,.6);BRN.append(quad('bbk',[(-.6,BY+.35,-.2),(.6,BY+.35,-.2),(.6,BY+.35,.5),(-.6,BY+.35,.5)],iron));BRN.append(box('bvat',-.6,.6,BY-.12,BY+.34,.175,.45,steel_('vat',(.30,.27,.25),.4,12),.02));BRN.append(quad('bfl',[(-.6,BY-.6,-.02),(.6,BY-.6,-.02),(.6,BY+.35,-.02),(-.6,BY+.35,-.02)],iron))
for y in(-.03,.13):
    o=cyl('btube',.019,-.6,.6,0,0,iron,24);o.rotation_euler=(0,math.pi/2,0);o.location=(0,BY+y,.045);BRN.append(o)
    for i in range(27):BRN.append(cyl('bjet',.0052,.060,.069,-.39+.03*i,BY+y,G.steel,10))
BL=[plight('bl%d'%i,0,.05,(1,.50,.20)) for i in range(3)]
# ---- light coming out of the bucket
TRS=plight('trs',0,.10,(1,.30,.12))
CAST_=[MUM,KID];W1=(1.98,.62);KP=(2.86,-.40)
DOORW=[quad('dwf',[(3.4,-4,0),(6.5,-4,0),(6.5,1.7,0),(3.4,1.7,0)],bpy.data.materials['kfloor']),quad('dwb',[(3.4,1.69,0),(6.5,1.69,0),(6.5,1.69,2.9),(3.4,1.69,2.9)],bpy.data.materials['kpl'])]
for o in KITO:
    if o.name in('ksun','kfr','kc1'):o.visible_glossy=o.name=='kc1'
KR=[o for o in KITO if o.name.startswith('kr')];FXO=[o for o in KITO if o.name.startswith(('hood','hr'))]
for o in bpy.context.scene.objects:
    if o.type=='MESH':o.pass_index=0
def start(burner=False,suit=True):
    FXL.clear();vis(KITO,not burner);vis(BSKO+TAB,not burner);vis(SUIT+[LINT],suit and not burner);vis(BRN,burner)
    for l in BL:l.data.energy=0;l.hide_render=not burner
    TRS.data.energy=0;TRS.hide_render=True;BK.show(False);TG.show(False);EE.show(False)
    for c in CAST_:
        c.show(False)
        for o,_ in XT[c.name]:o.hide_render=True
    vis(PRL+[b[0] for b in BB]+[d[0] for d in DR]+[c[0] for c in CR]+DOORW,False)
def table(t,cov=None,gum=True,**k):
    BK.show(True);BK.at(1.52,-.36,TZ,yaw=-18,handle=80);BK.lid(cov)
    if gum:BK.gum(t,level=.72,**k)
    TG.show(True);TG.at((.40,-.52,.965),toward=(-1,.02,.0),side=(0,.3,1),open=0)
def lintat(M=None):
    LINT.hide_render=False;LINT.matrix_world=M if M is not None else TL(SL[0]+.021,SL[1]+.012,SL[2]-.012)@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(.3,4,'Y')@Matrix.Scale(.032,4)
def glow(t,k):TRS.hide_render=k<=0;TRS.location=BK.M@Vector((0,-.02,.42));TRS.data.energy=5.5*k*(1+.05*math.sin(t*3))
# folded in the basket
FYAW=30
def folded(t,z=0,hy=0,**k):
    """neatly folded, knees up, hands on his shins. z is the lift of the basket floor above the resting height"""
    bz=.90+z;BSK.location=(0,0,bz);EE.show(True);EE.put(-.05,.13,FYAW,z=bz+.115-EE.pz,lean=24,legs=(-128,146));R3=EE.arm.matrix_world.to_3x3();o=EE.arm.matrix_world@Vector((0,0,EE.pz))
    for q,g in(('l',1),('r',-1)):EE.hand(q,o+R3@Vector((.10*g,-.47,.13+.02*g)),d=R3@Vector((-.75*g,-.35,-.25)),curl=20,pole=(g,.3,-.5))
    EE.done(t,yaw=hy,**k);fried(True);EE.fh.fl.hide_render=True
def stand(t,x=.94,y=-.20,yaw=52,arms='sides',hy=0,lean=2,**k):
    BSK.location=(0,0,.90);EE.show(True);EE.put(x,y,yaw,z=-EE.floor,lean=lean)
    if arms=='sides':EE.sides()
    elif arms:arms()
    EE.done(t,yaw=hy,**k);fried(True);EE.fh.fl.hide_render=True
CR=[]   # crumbs that fall off his crust
for i in range(16):
    v,f=__import__('eel').crumb(rr,rr.uniform(.0025,.006));CR.append((new('crb',v,f,BAT),rr.uniform(-.05,.05),rr.uniform(-.04,.04),rr.uniform(0,.9),rr.uniform(-9,9)))
def crumbs(t,p,t0=0,n=16):
    for i,(o,x,y,d,s) in enumerate(CR):
        u=t-t0-d;o.hide_render=not(0<u<.8 and i<n) if p is not None else True
        if p is not None and 0<u<.8:o.matrix_world=Matrix.Translation(Vector(p)+Vector((x*(1+u),y,-4.9*u*u)))@Matrix.Rotation(s*u,4,'X')
DR=[(inst(BM_,'drp'),rr.random(),rr.uniform(-.5,.5),rr.choice([-1,1]),rr.uniform(.004,.007)) for _ in range(46)]
def drips(t,z,k):
    for i,(o,ph,x,g,r) in enumerate(DR):
        u=(t*(1.1+.5*ph)+ph)%1;h=(.90+z)-4.9*(u*.42)**2;o.hide_render=i>=k*len(DR) or h<.865;o.location=(x,(ph*2-1)*.36,h-.006);o.scale=(r*.7,r*.7,r*1.5)
# ================= shots
def s_burn(t):
    start(True);k=.35+.65*math.exp(-t*2.6)
    for l,x in zip(BL,(-.22,.02,.26)):l.location=(x,BY-.05,.13);l.data.energy=(.10+1.3*k)*(1+.1*math.sin(t*23+x*30))
    if t<1.0:fx('pfire',(0,BY-.03,.075),1.25*(1-ss(.35,.95,t)),None,w=.30)
    for y in(.13,-.03):
        for i in range(-7,8):fx('jet',(.03*i+(.0 if y<0 else .015),BY+y,.066),1+.25*math.sin(t*17+i*2.1)*math.sin(t*9+i))
    cam((.10-.012*t,BY-.62+.012*t,.128),(.0,BY,.100),42,focus=(0,BY-.03,.09),fs=4,t=t)
def risez(t):return -1.22+1.26*(1-(1-min(1,max(0,(t-.3)/3.6)))**1.7)
def s_rise(t):
    start();z=risez(t);BOIL(t,.9-.5*ss(2.5,4,t));folded(t,z,hy=-38,lid=1-.56*ss(3.9,4.4,t),pitch=10*(1-ss(3.7,4.5,t))+2,head=(.03,.27,0));bubbles(t,.95-.45*ss(2,4,t),(0,0),near=1);drips(t,z,1-ss(3.3,5.4,t)*.9);fx('haze',(0,.15,max(1.02,1.0+z*.5)),1.0-.4*ss(3,5,t),(.1,0,1));vis(TAB+SUIT+[LINT],False)
    cam((.24-.03*t,-3.05+.07*t,1.50),(-.02,0,1.18+.16*ss(.8,3.6,t)),33,focus=(0,-.05,1.25),fs=5,t=t)
def s_port(t):
    start();BOIL(t,.3);folded(t,.04,hy=-26,lid=.44+.56*max(blink(t,.5,3.4),blink(t,1.0,99) if 0 else 0),pitch=1+1.5*math.sin(t*.7)-7*ss(4.55,4.9,t)*(1-ss(6.4,6.9,t)),head=(.03,.27,.0));fx('haze',(-.02,.1,1.72),.42,(.12,0,1));vis(TAB+SUIT+[LINT],False);crumbs(t,(-.02,-.10,1.66),5.9,5)
    cam((.52-.035*t,-1.02+.012*t,1.80),(.03,-.02,1.77),44,focus=(.02,-.14,1.80),fs=3.2,t=t)
def wife(t,say=None,off=0,look=None,x=None,**k):
    k.setdefault('l',dict(q=(.44,-.50,.44),d=(-.6,-.6,-.1)));k.setdefault('r',dict(q=(-.40,-.52,.46),d=(.6,-.6,-.1)));put(MUM,W1[0] if x is None else x,W1[1],1.60,say,off,t,look=look,bl=.4,**k)
def kid(t,say=None,off=0,look=(1.5,-.4,1.1),yaw=-42,x=None,**k):put(KID,KP[0] if x is None else x,KP[1],.68,say,off,t,look=look,yaw=yaw,bl=2.1,**k)
EH=(.02,-.10,1.80);EH2=(1.02,-.30,1.80);WE=(1.98,.05,1.52)
def s_enter(t):
    start();BOIL(t,.3);vis(KR,False);vis(DOORW,True);w_=np.clip(t/2.9,0,1);w2=w_*w_*(3-2*w_)*.5+w_*.5;x=4.5+(W1[0]-4.5)*w2;d=4.5-x;dn=ss(3.0,3.7,t);folded(t,.04,hy=-26+38*ss(.6,1.3,t),lid=.44+.56*blink(t,2.0),pitch=3)
    hp=Vector((x-.62,W1[1]-.86,1.33+.012*math.sin(t*9)*(w_<1)));tp=Vector((1.52,-.36,TZ+.482));up=Vector((0,0,.10*math.sin(math.pi*dn)));p=hp.lerp(tp,dn)+up;rel=ss(3.95,4.4,t)
    TG.show(True);TG.at((.40,-.52,.965),toward=(-1,.02,0),side=(0,.3,1),open=0);BK.show(True);BK.hang(p,yaw=-18*dn,side=5*math.sin(t*6)*(1-dn),swing=0)
    if t>3.72:BK.at(1.52,-.36,TZ,yaw=-18,handle=80*ss(3.95,4.3,t))
    BK.lid(0);BK.gum(t,level=0)
    g=p+Vector((-.0,.02,.01))+Vector((.12,.32,-.06))*rel;wife(t,x=x,look=(.0,-.1,1.7) if t<2.6 or t>3.9 else(1.5,-.4,1.0),yaw=0,dist=d*(w_<1)+.0001*0,wdir=(-1,0),r=dict(p=tuple(g),d=(-.25,-.8,-.25),open=.10+.35*rel))
    kd=max(0,min(1,(t-.55)/3.0));kx=5.0+(KP[0]-5.0)*kd;kid(t,x=kx,yaw=0-42*ss(3.4,3.9,t),dist=(5-kx)*(kd<1),wdir=(-1,0),look=(.2,-.3,1.5))
    cam((.95-.02*t,-3.55+.03*t,1.42),(.92,0,1.03),25,focus=(1.2,0,1.3),fs=5.6,t=t)
def wcam(t,z=0):cam((1.80+.012*t,-1.62+.03*t+z,1.36),(W1[0]-.06,W1[1]-.40,1.25),28,focus=(W1[0],W1[1]-.55,1.4),fs=3.2,t=t)
def s_w1(t):
    start();BOIL(t,.3);folded(t,.04);table(t,0,False);BK.gum(t,level=0);wife(t,'s2_03',.75,look=(0,-.1,1.78),brow=-.1);kid(t);wcam(t)
def s_e1(t):
    start();BOIL(t,.3);folded(t,.04,hy=14,lid=.44+.56*blink(t,2.45,9),say='s2_04',off=1.05,pitch=2+5*ss(1.0,1.2,t)*(1-ss(1.4,1.8,t)),head=(.03,.27,0));table(t,0,False);BK.gum(t,level=0);fx('haze',(-.02,.1,1.72),.35,(.12,0,1));cam((.80-.02*t,-1.10,1.70),(.06,-.05,1.70),42,focus=(.06,-.15,1.78),fs=3.2,t=t)
def s_w2(t):
    start();BOIL(t,.3);folded(t,.04);table(t,0,False);BK.gum(t,level=0);wife(t,'s2_05',.45,look=(0,-.1,1.78),brow=-.25,lid=.45);kid(t);wcam(t,.12)
def s_w3(t):
    start();BOIL(t,.3);stand(t,hy=12,lid=.44+.56*blink(t,1.0),pitch=6+8*ss(3.5,3.9,t));o_=ss(3.75,4.4,t);table(t,o_,True,face=0);wife(t,'s2_06',.4,look=(1.0,-.3,1.75) if t<3.3 else(1.5,-.4,1.1));glow(t,o_);g=BK.lidgrip();re=ss(3.1,3.6,t);h=Vector((1.62,-.10,.95)).lerp(g,re)
    wife(t,'s2_06',.4,look=(1.0,-.3,1.75) if t<3.3 else(1.5,-.4,1.1),r=dict(p=tuple(h),d=(-.45,-.75,-.25),open=.3-.2*re));kid(t,look=(1.52,-.36,1.1))
    cam((1.32+.015*t,-3.0+.03*t,1.50),(1.55,0,1.12),30,focus=(1.4,-.2,1.4),fs=5,t=t)
def s_lid(t):
    start();BOIL(t,.3);u=ss(1.15,2.2,t);table(t,None,True,face=u,look=(1.12,-.62,1.75) if t>2.4 else(1.5,-1.2,1.5),lid=.50-.10*ss(2.3,2.6,t)+.4*blink(t,1.15,2.6)*(t>2.2),say='s2_07',off=2.85,brow=-.1+.5*ss(3.6,4.1,t),rise=.10,wob=.25*(1-ss(1.8,2.8,t)));glow(t,.28);wife(t,look=(1.5,-.4,1.0));cam((1.44+.01*t,-.92+.03*t,1.60),(1.52,-.35,1.00),40,focus=(1.52,-.39,1.02),fs=4,t=t)
def s_e2(t):
    start();BOIL(t,.3);u=ss(.35,2.1,t);table(t,None,True,look=(1.2,-.4,1.7),lid=.6,brow=.4,rise=.1);glow(t,1.1);stand(t,x=.94,y=-.20,yaw=70,hy=-34*(1-.25*u),lean=6+22*u,pitch=8+17*u,say='s2_08',off=2.75,lid=.44-.14*u,head=(.05+.10*u,.26-.05*u,0));wife(t,look=(1.0,-.3,1.7));crumbs(t,(1.10,-.28,1.62),.7,12);cam((1.74-.03*t,-1.90+.03*t,1.42),(1.22,-.25,1.45),35,focus=(1.15,-.32,1.6),fs=4,t=t)
def s_w4(t):
    start();BOIL(t,.3);stand(t,hy=10);table(t,None,True,rise=.1,look=(1.9,0,1.5));glow(t,.7);wife(t,'s2_09',.5,look=(1.02,-.3,1.70),lid=.6,brow=.1);kid(t);wcam(t,.08)
def s_e3(t):
    start();BOIL(t,.3);table(t,None,True,rise=.1,brow=.4);glow(t,1.1);u=ss(1.7,2.1,t);stand(t,x=.94,y=-.20,yaw=70,hy=-24,lean=22,pitch=10+10*u,say='s2_10',off=.55,lid=.32+.68*blink(t,1.1,9),head=(.12,.22,0));cam((1.78-.02*t,-1.30,1.62),(1.26,-.32,1.68),44,focus=(1.28,-.42,1.72),fs=3.4,t=t)
def s_w5(t):
    start();BOIL(t,.3);stand(t,hy=10);table(t,None,True,rise=.1,look=(1.9,0,1.5));glow(t,.7);wife(t,'s2_11',.45,look=(1.02,-.3,1.70),lid=.58,brow=.75*ss(.3,.5,t));kid(t);wcam(t,.22)
SLP=Vector((float(SL[0])+.03,float(SL[1])+.01,float(SL[2])))
def kbase(t,look,p,**k):
    start();BOIL(t,.3);table(t,None,True,rise=.1);lintat();put(KID,KP[0],KP[1]+.02,.68,k.pop('say',None),k.pop('off',0),t,look=look,yaw=-66,bl=1.4,lid=.42,r=dict(p=tuple(p[0]),d=tuple(p[1]),open=p[2]),**k)
def s_kid(t):
    e=ss(1.1,1.9,t);b=ss(2.25,3.0,t);o_=.10+.45*ss(.9,1.4,t)*(1-ss(1.95,2.15,t));rest=Vector((2.52,-.60,.36));held=Vector((2.52,-.62,.60));p=rest.lerp(SLP+Vector((.012,-.0,.0)),e).lerp(held,b);kbase(t,tuple(SLP) if t<2.4 else tuple(held),(p,(-.8,.35*e,.15+.3*b),o_),brow=-.2)
    if t>2.12:lintat(Matrix.Translation(Vector(KID.grip('r').tolist())+Vector((0,0,-.004)))@Matrix.Rotation(1.2,4,'Z')@Matrix.Scale(.032,4))
    cam((2.86-.02*t,-1.52+.03*t,.78),(2.60,-.38,.60),40,focus=(2.55,-.45,.62),fs=4,t=t)
def s_lint(t):
    a=ss(2.55,3.05,t);held=Vector((2.52,-.64,.60));pk=Vector((2.70,-.66,.26));p=held.lerp(pk,a);wl=(1.98,.0,1.5);kbase(t,tuple(held) if t<.9 else wl if t<2.4 or t>3.1 else tuple(pk),(p,(-.7+.9*a,.1,.45-.7*a),.10),say='s2_13',off=1.60,brow=-.2)
    lintat(Matrix.Translation(Vector(KID.grip('r').tolist())+Vector((0,0,-.004)))@Matrix.Rotation(1.2,4,'Z')@Matrix.Scale(.032,4));LINT.hide_render=t>3.0;wife(t,'s2_12',.30,look=(2.55,-.55,.6))
    cam((3.02-.02*t,-2.12+.03*t,1.02),(2.33,-.10,.89),27,focus=(2.70,-.5,.66),fs=4.5,t=t)
def s_take(t):
    start();BOIL(t,.3);u=ss(.5,1.3,t);g0=Vector((1.52,-.36,TZ+.482));g1=Vector((1.30,-.80,1.02));l_=ss(1.35,2.0,t);p=g0.lerp(g1,l_);r=ss(1.5,2.3,t);tg0=Vector((.40,-.52,.965));tg1=Vector((.56,-.66,1.10));q=tg0.lerp(tg1,r);P={}
    table(t,None,False);BK.hang(p,yaw=-18,side=3*math.sin(t*5)*l_);BK.lid(None)
    if t<1.35:BK.at(1.52,-.36,TZ,yaw=-18,handle=80*(1-u))
    def arms():
        EE.sides();P['b']=EE.hold('l',BK.grip()+Vector((0,0,.0)) if t>.9 else Vector((1.25,-.5,1.05)).lerp(BK.grip(),ss(.2,.9,t)),d=(.5,-.45,-.55),curl=60,thumb=30,pole=(.6,.4,-.7));re=ss(.6,1.5,t);P['t']=EE.hold('r',Vector((.70,-.70,.95)).lerp(q,re),d=(-.55,-.45,-.45),curl=55,thumb=28,pole=(-.8,.5,-.6))
    BK.gum(t,level=.72,rise=.1,look=(1.0,-.4,1.8),wob=.6*l_,lid=.55);stand(t,x=.94,y=-.24,yaw=20,arms=arms,hy=10-18*ss(2.2,2.7,t),pitch=16-14*ss(2.3,2.8,t),lid=.44+.56*blink(t,.8,9));TG.at(tuple(q),toward=tuple(Vector((-1,.02,0)).lerp(Vector((-.30,-.30,.90)),r)),side=tuple(Vector((0,.3,1)).lerp(Vector((1,-.2,.2)),r)),open=.22*r+.6*ss(2.35,2.5,t)*(1-ss(2.6,2.75,t)));glow(t,.3);TRS.location=p+Vector((0,-.02,-.02))
    wife(t,look=(1.0,-.4,1.7));kid(t,look=(1.2,-.5,1.3));cam((1.08+.01*t,-3.05+.05*t,1.40),(1.22,-.2,1.15),30,focus=(1.0,-.4,1.5),fs=5,t=t)
def s_clang(t):
    start();BOIL(t,.3);T0=.70;BK.show(True);b=Vector((1.52,-.36,TZ));BK.at(*b,yaw=0,handle=88);BK.gum(t,level=.75,rise=.05,look=(1.52+.25*(1-ss(.2,.6,t)),-.42,1.9),lid=.42,brow=-.8*ss(.2,.5,t));TRS.hide_render=t>T0;TRS.location=b+Vector((0,0,.6));TRS.data.energy=3
    q=t-T0;zc=b.z+BK.H+.004;u0=min(1,max(0,(t-.22)/(T0-.22)));h=.34*(1-u0**2)+.02*(u0<1) if q<0 else .04*abs(math.sin(q*24))*math.exp(-q*13);w_=.35*(1-u0) if q<0 else .05*math.exp(-q*8)*math.sin(q*38);BK.lid(0,M=Matrix.Translation((b.x+.62*(1-u0)**1.1,b.y+.03*(1-u0),zc+h))@Matrix.Rotation(w_*.4,4,'X')@Matrix.Rotation(-w_,4,'Y')@Matrix.Rotation(.5*(1-u0),4,'Z'));vis(SUIT+[LINT],False)
    sh=math.exp(-q*9) if q>0 else 0;u=ss(.75,1.6,t);cam((b.x,b.y,zc+.98-.36*u),(b.x,b.y,zc),36,focus=(b.x,b.y,zc),fs=6,t=t,shake=sh);CAM.rotation_euler=(0,0,0)
SHOTS=[('burn',2.6,s_burn),('rise',6.8,s_rise),('port',7.4,s_port),('enter',5.0,s_enter),('w1',3.2,s_w1),('e1',2.6,s_e1),('w2',3.8,s_w2),('w3',4.7,s_w3),('lid',5.3,s_lid),('e2',4.7,s_e2),('w4',2.0,s_w4),('e3',2.3,s_e3),('w5',2.2,s_w5),('kid',3.4,s_kid),('lint',3.8,s_lint),('take',3.4,s_take),('clang',1.6,s_clang)]
AT_=dict(rise=[('s2_01',1.35)],port=[('s2_02',.5)],w1=[('s2_03',.75)],e1=[('s2_04',1.05)],w2=[('s2_05',.45)],w3=[('s2_06',.4)],lid=[('s2_07',2.85)],e2=[('s2_08',2.75)],w4=[('s2_09',.5)],e3=[('s2_10',.55)],w5=[('s2_11',.45)],lint=[('s2_12',.30),('s2_13',1.60)])
exec(open('~/w/gfilm.py').read())
