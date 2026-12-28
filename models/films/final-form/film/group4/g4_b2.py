SCENE='b2'
exec(open('~/w/g4base.py').read())
from gummy import Gummies
SUND=Vector((-.62,.70,.40)).normalized();BG=world(sky=SUND,e=.17);SU=sun(SUND,5.2,(1,.80,.55))
FILL=lamp((1.5,-3.2,2.6),(0,.5,1),90,2.6,(1,.92,.82))
# ---- meadow
rg=np.random.default_rng(3)
gx,gy=np.meshgrid(np.linspace(-150,150,121),np.linspace(-40,260,121));gz_=9*np.clip((gy-45)/150,0,1)**1.4*(1+.35*np.sin(gx*.03+1)+.2*np.sin(gx*.07+gy*.02))
GR=noise_mat('ground',(.105,.125,.028),(.22,.20,.055),.35,1,.3);g=121;new('ground',np.c_[gx.ravel(),gy.ravel(),gz_.ravel()],[(j*g+i,j*g+i+1,(j+1)*g+i+1,(j+1)*g+i) for j in range(g-1) for i in range(g-1)],GR,True)
def blademat(n,c):
    m=mat(n,color=c,rough=.55);I=m.node_tree.nodes['Principled BSDF'].inputs;I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=.10;return m
BM=[blademat('b0',(.20,.25,.045)),blademat('b1',(.33,.31,.08)),blademat('b2',(.13,.19,.035)),blademat('fw',(.82,.80,.70)),blademat('fy',(.85,.55,.04)),blademat('fr',(.72,.10,.05))]
def patch(seed,n,h0,h1,sz=2.):
    r=np.random.default_rng(seed);p=np.c_[r.uniform(-sz/2,sz/2,(n,2)),0*np.zeros(n)];a=r.uniform(0,6.28,n);h=r.uniform(h0,h1,n);d=np.c_[np.cos(a),np.sin(a),0*a];ln=r.normal(0,.09,(n,2))*(h/.35)[:,None];w=r.uniform(.0025,.0055,n)[:,None]
    mid=p+np.c_[ln*.3,h*.55];top=p+np.c_[ln,h];V=np.stack([p-d*w,p+d*w,mid+d*w*.8,mid-d*w*.8,top],1).reshape(-1,3);F=[];M=[]
    for i in range(n):b=5*i;F+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)];q=int(r.integers(0,3));M+=[q,q]
    V=V.tolist()
    for i in range(int(n*.022)):     # flower heads
        x,y=r.uniform(-sz/2,sz/2,2);z=r.uniform(h0,h1*1.12);s=r.uniform(.014,.026);b=len(V);tx,ty=r.normal(0,.35,2);k=7;V+=[[x+s*math.cos(6.283*j/k),y+s*math.sin(6.283*j/k),z+s*(tx*math.cos(6.283*j/k)+ty*math.sin(6.283*j/k))] for j in range(k)];F.append(tuple(range(b,b+k)));M.append(3+int(r.choice(3,p=[.55,.3,.15])))
    me=bpy.data.meshes.new('patch');me.from_pydata(V,[],F)
    for m in BM:me.materials.append(m)
    me.polygons.foreach_set('material_index',M);return me
PA=[patch(i,3000,.14,.40) for i in range(3)];PF=[patch(9+i,1500,.2,.5,4.) for i in range(2)]
for m in PF:pass
def scatter(ms,x0,x1,y0,y1,st):
    for x in np.arange(x0,x1,st):
        for y in np.arange(y0,y1,st):o=bpy.data.objects.new('gp',ms[int(rg.integers(len(ms)))]);SC.collection.objects.link(o);o.location=(x+st/2,y+st/2,0);o.rotation_euler=(0,0,math.pi/2*int(rg.integers(4)))
scatter(PA,-10,10,-10,16,2.);scatter(PF,-34,34,16,48,4.)
import env
lm=[env.leafmat('lf%d'%i,c) for i,c in enumerate([(.12,.15,.035),(.17,.18,.045),(.09,.115,.03)])];bark=noise_mat('bark',(.09,.07,.05),(.17,.13,.10),14,1,.5);TM=[]
for s in range(3):r2=np.random.default_rng(s);cs=[(r2.normal(0,1.5),r2.normal(0,1.5),3.0+r2.uniform(0,3.6),r2.uniform(.9,1.7)) for _ in range(20)];TM.append(env.leafmesh('lv',cs,9000,.17,lm,r2))
for i in range(46):
    x,y=(-20+rg.normal(0,3),30+rg.normal(0,4)) if i<4 else (rg.uniform(-120,120),rg.uniform(72,150));k=int(rg.integers(3));h=float(np.interp(y,[45,195],[0,8]));o=bpy.data.objects.new('lv',TM[k]);SC.collection.objects.link(o);o.location=(x,y,h);q=rg.uniform(.9,1.6);o.scale=(q,q,q);o.rotation_euler=(0,0,i);cyl('tk',.16*q,h,h+3.6*q,x,y,bark,10,.08*q)
# ---- children
RCE=lambda a,b,c:dict(caucasian=a,african=b,asian=c)
def kid(n,g,age,race,hair,skin,shirt,htint,face={},tr='toigo_wool_pants',ptint=(.5,.55,.7),brow='eyebrow006',w=.5):
    return Actor(n,dict(gender=g,age=age,muscle=.45,weight=w,race=race),face=dict(eyeSize=.5,**face),items={'toigo_basic_tucked_t-shirt':dict(tint=shirt,gain=1.3,rough=.85),tr:dict(tint=ptint,rough=.9),'shoes05':dict(rough=.5),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},brow:{},'teeth_front':{},'tongue01':{},hair:dict(tint=htint,rough=.5)},skin=skin).init()
KD=[kid('ka',0,.175,RCE(.2,.8,0),'afro01','skin_young_african_female.jpg',(.95,.62,.10),(.28,.22,.2)),
    kid('kc',0,.165,RCE(.1,0,.9),'toigo_blunt_bob_with_bangs','skin_young_asian_female.jpg',(.85,.22,.18),(.25,.2,.2)),
    kid('kb',1,.16,RCE(1,0,0),'short02','skin_young_caucasian_male.jpg',(.20,.45,.70),(.75,.55,.35)),
    kid('kd',1,.18,RCE(.5,.2,.3),'short02','skin_young_caucasian_male.jpg',(.35,.60,.28),(.4,.3,.25))]
HS=1.17
for k in KD:
    k.apply=(lambda ap:lambda face={},scale={}:ap(face,{'head':HS,**scale}))(k.apply)
print('heights',[round(max(v.co.z for v in k.objs['body'].data.vertices)-k.floor,2) for k in KD])
# ---- packet: a soft pillow bag, front faces -Y, base at origin, .16 x .21
f=font
def front():
    w,h=640,840;im=Image.new('RGB',(w,h),(186,206,52));d=ImageDraw.Draw(im)
    for i in range(18):a=i*math.pi/9;d.polygon([(w/2,h*.42),(w/2+900*math.cos(a),h*.42+900*math.sin(a)),(w/2+900*math.cos(a+.17),h*.42+900*math.sin(a+.17))],fill=(202,220,80))
    d.rectangle((0,0,w,52),fill=(150,170,40));d.rectangle((0,h-52,w,h),fill=(150,170,40));d.text((w/2,h*.17),'GUMMY',font=f(138),fill=(200,30,24),anchor='mm',stroke_width=9,stroke_fill=(255,250,230));d.text((w/2,h*.33),'BOOGERS',font=f(104),fill=(60,96,20),anchor='mm',stroke_width=9,stroke_fill=(255,250,230))
    d.ellipse((130,h*.43,w-130,h*.43+330),fill=(250,246,226));r=random.Random(3)
    for i in range(17):x,y,q=r.uniform(225,415),h*.43+r.uniform(90,250),r.uniform(26,46);d.ellipse((x-q,y-q*.8,x+q,y+q*.8),fill=r.choice([(120,140,28),(150,164,44),(98,122,24)]));d.ellipse((x-q*.4,y-q*.5,x,y-q*.2),fill=(214,224,130))
    d.text((w/2,h*.885),"They're chewy!",font=f(58),fill=(200,30,24),anchor='mm');return im
def back():
    w,h=640,840;im=Image.new('RGB',(w,h),(240,236,214));d=ImageDraw.Draw(im);d.rectangle((0,0,w,52),fill=(150,170,40));d.rectangle((0,h-52,w,h),fill=(150,170,40));d.rectangle((40,95,w-40,h-200),outline=(30,30,30),width=6);d.text((w/2,165),'INGREDIENTS',font=f(64),fill=(25,25,25),anchor='mm');d.line((60,222,w-60,222),fill=(25,25,25),width=8);d.text((w/2,370),'Boogers.',font=f(100),fill=(25,25,25),anchor='mm')
    d.text((w/2,520),'May contain gummy.',font=f(42,False),fill=(25,25,25),anchor='mm')
    for i in range(38):d.rectangle((150+i*9,h-170,150+i*9+[3,6,4,7][i%4],h-75),fill=(20,20,20))
    return im
def bag():
    n,m=17,21;W_,H_=.16,.21;V=[];F=[];uv=[]
    for sd in(-1,1):
        for j in range(m):
            for i in range(n):u,v=i/(n-1),j/(m-1);p=(max(0,math.sin(math.pi*u))**.6)*(max(0,math.sin(math.pi*min(1,max(0,(v-.05)/.9))))**.6);wr=.0018*math.sin(u*23+v*9)*math.sin(v*31+u*5);V.append(((u-.5)*W_*(1-.06*p),sd*(.0225*p+wr*p),v*H_))
    b=n*m
    for j in range(m-1):
        for i in range(n-1):
            a=j*n+i;F.append((a,a+1,a+n+1,a+n));uv+=[(i/(n-1),j/(m-1)),((i+1)/(n-1),j/(m-1)),((i+1)/(n-1),(j+1)/(m-1)),(i/(n-1),(j+1)/(m-1))]
    for j in range(m-1):
        for i in range(n-1):
            a=b+j*n+i;F.append((a+1,a,a+n,a+n+1));uv+=[(1-(i+1)/(n-1),j/(m-1)),(1-i/(n-1),j/(m-1)),(1-i/(n-1),(j+1)/(m-1)),(1-(i+1)/(n-1),(j+1)/(m-1))]
    o=new('bag',V,F,MF,True,uv);o.data.materials.append(MBK);o.data.polygons.foreach_set('material_index',[0]*(len(F)//2)+[1]*(len(F)//2));return o
MF=picmat('packf',front(),.28,.5);MBK=picmat('packb',back(),.32,.4);BAGS=[bag()]
for i in range(3):o=bpy.data.objects.new('bag',BAGS[0].data);SC.collection.objects.link(o);BAGS.append(o)
GU=Gummies(.03);I=GU.bm.node_tree.nodes['Principled BSDF'].inputs;I['Subsurface Weight'].default_value=0;I['Transmission Weight'].default_value=0;I['Emission Strength'].default_value=.16
BO=[GU.booger(i,.035) for i in range(16)]
STUMP=lathe('stump',[(.0,.42),(.20,.42),(.235,.40),(.24,.2),(.30,.0),(.36,-.05)][::-1],noise_mat('stk',(.10,.065,.04),(.20,.13,.08),9,.95,.8),(0,0,0),40);rg_=noise_mat('rings',(.40,.27,.14),(.52,.37,.20),9,.8,.2);TOPD=cyl('sttop',.215,.42,.424,0,0,rg_,40)
def base(show=(0,1,2,3),stump=False):
    for i,k in enumerate(KD):k.show(i in show)
    hide(BAGS+BO);hide([STUMP,TOPD],not stump);FILL.hide_render=False
def bagin(i,k,g,yaw=0,tilt=0,back=False,dz=.10):
    o=BAGS[i];o.hide_render=False;o.matrix_world=Matrix.Translation(g)@RO(yaw+(180 if back else 0),'Z')@RO(tilt if not back else -tilt,'X')@TL(0,0,-dz)
def face(t,i,smile=.7,chew=1.,**k):
    c=max(0,math.sin(t*7.5+i*1.7))*chew;return mix(dict(mouthSmile=smile*(1-.3*c),cheekSquint=.4*smile,jawOpen=.10*c+.02,eyeBlink=blink(t,i*.8)),dict(mouthPress=.3*(1-c)*chew),k)
# ---- shots
def s_run(t):
    base();V=2.5
    for i,(x,y0,ph,w) in enumerate(((-.62,1.0,.0,0),(.42,.35,.33,4),(1.35,1.7,.6,-3),(-1.65,2.3,.8,5))):
        d=V*t*(1+.02*math.sin(t+i))+ph;k=KD[i];y=y0+8-V*t*(1+.02*math.sin(t+i));walk(k,x+.08*math.sin(t*1.1+i),y,w,d,L=.78,lift=.20,drop=.05,lean=9,look=(6*math.sin(t*1.7+i*2),-6),run=1,twist=9)
        k.hold('r' if i%2 else 'l',k.arm.matrix_world@Vector(((-.20 if i%2 else .20),-.24,k.pz+.36+.05*math.sin(d*4))),d=(0,-.4,.9),curl=45,thumb=20);g=k.grip('r' if i%2 else 'l');bagin(i,'l',g,w,-8+6*math.sin(d*4),dz=.16);k.apply(mix(dict(mouthSmile=.9,cheekSquint=.6,jawOpen=.35+.12*math.sin(t*3+i),mouthUpperUpLeft=.3,mouthUpperUpRight=.3),dict(eyeBlink=blink(t,i))))
    cy=8-V*t;FILL.location=(1.6,cy-3.4,2.4);cam((.10+.15*math.sin(t*.5),cy-2.6,.80),(-.02,cy+1.0,.86),31,focus=(.42,cy+.3,1.0),fs=4,t=t,shake=.5)
def grp():
    return ((-.78,.45,14),(-.24,.02,6),(.32,.10,-8),(.86,.55,-16))
def s_chew(t):
    base();FILL.location=(1.5,-3.2,2.4)
    for i,(x,y,w) in enumerate(grp()):
        k=KD[i];up=ss(.5+.25*i,1.0+.25*i,t);k.put(x,y,w,look=(4*math.sin(t*.9+i),-3+3*math.sin(t*1.8+i)),lean=2,twist=2*math.sin(t*1.6+i));k.hand('l',k.arm.matrix_world@Vector((.27,-.03,k.pz-.02)),d=(.05,-.25,-1),curl=24)
        g=k.hold('r',k.arm.matrix_world@Vector((-.13,-.26,k.pz+.22+.13*up+.01*math.sin(t*3+i))),d=(.25,-.35,.85),curl=42,thumb=24,pole=(-1,.4,-.7));bagin(i,'r',g+Vector((.02,-.025,0)),w,-6);k.apply(face(t,i,.95 if i!=2 else .8))
    cam((.12-.05*t,-2.30+.06*t,1.12),(.02,.2,.98),36,focus=(0,.05,1.15),fs=3.2,t=t)
def s_stop(t):
    base();FILL.location=(1.5,-3.0,2.2);q=ss(2.0,2.5,t);rd=ss(2.7,3.2,t)
    for i,(x,y,w) in enumerate(((-.95,1.3,10),(-.42,1.75,6),(0,0,-8),(.80,1.35,-14))):
        k=KD[i]
        if i!=2:
            k.put(x,y,w,look=(5*math.sin(t+i),-3+3*math.sin(t*2+i)),lean=2,twist=3*math.sin(t*1.6+i));k.hand('l',k.arm.matrix_world@Vector((.27,-.03,k.pz-.02)),d=(.05,-.25,-1),curl=24);g=k.hold('r',k.arm.matrix_world@Vector((-.13,-.26,k.pz+.30)),d=(.25,-.35,.85),curl=42,thumb=24,pole=(-1,.4,-.7));bagin(i,'r',g+Vector((.02,-.025,0)),w,-6);k.apply(face(t,i,.95));continue
        k.put(0,0,w,look=(0,-2+24*rd),lean=2+3*rd);p=k.arm.matrix_world@Vector((-.045,-.25,k.pz+.20+.03*rd));g=k.hold('r',p,d=(.55,-.35,.65),curl=42,thumb=24,pole=(-1,.4,-.7));k.hold('l',k.arm.matrix_world@Vector((.085,-.25,k.pz+.20+.03*rd)),d=(-.55,-.35,.65),curl=42,thumb=24,pole=(1,.4,-.7));bagin(2,'r',g+(k.arm.matrix_world.to_3x3()@Vector((.065,-.01,.0))),w,-30*rd,dz=.10)
        e=ss(5.0,5.35,t);k.R['head']=(k.R.get('head',Matrix.Identity(3)))@Matrix.Rotation(D2(-20*e),3,'X');k.apply(face(t,2,.8*(1-q),1-ss(1.9,2.3,t),browInnerUp=.15*q+.3*e,browDown=.35*rd*(1-e),eyeWide=.55*e,eyeLookDownLeft=.5*rd*(1-e),eyeLookDownRight=.5*rd*(1-e),cheekPuff=.35*q))
    cam((.30-.02*t,-1.50+.03*t,1.24),(.0,-.02,1.17),46,focus=(0,-.10,1.25),fs=2.4,t=t)
def s_back(t):
    base((2,));FILL.location=(.5,-2.2,2.2);k=KD[2];k.put(0,0,180,look=(0,20),lean=5)
    P=Vector((0,0,k.pz+.36));k.show(True);R3=k.arm.matrix_world
    g=k.hold('r',R3@Vector((-.075,-.27,k.pz+.34)),d=(.35,-.55,.65),curl=42,thumb=24,pole=(-1,.4,-.7));h=k.hold('l',R3@Vector((.075,-.27,k.pz+.34)),d=(-.35,-.55,.65),curl=42,thumb=24,pole=(1,.4,-.7));k.apply({},{'head':.01,'neck_01':.01});c=(g+h)/2;[o.__setattr__('hide_render',n not in('body','toigo_basic_tucked_t-shirt','toigo_wool_pants','shoes05')) for n,o in k.objs.items()]
    o=BAGS[0];o.hide_render=False;o.matrix_world=Matrix.Translation(c+Vector((0,.01,.01)))@RO(-26,'X')@TL(0,0,-.085)@RO(180,'Z')
    cam(c+Vector((.02-.01*t,-.30+.02*t,.20)),c+Vector((0,.01,.02)),36,focus=c+Vector((0,0,.03)),fs=5,t=t*.6);CAM.data.clip_start=.06
def s_end(t):
    base((2,),True);FILL.location=(.9,-2.6,2.0);k=KD[2];k.put(1.15,5.8,-10,look=(4,4),lean=1);k.sides();k.apply(face(t,2,0,0,browInnerUp=.5,eyeWide=.3,cheekPuff=.4,mouthFrown=.3))
    o=BAGS[0];o.hide_render=False;o.matrix_world=TL(-.03,.03,.424)@RO(8,'Z')@RO(-8,'X')
    r=random.Random(4)
    for i,b in enumerate(BO):a=r.uniform(-2.9,-.2);q=r.uniform(.09,.17);b.hide_render=False;b.matrix_world=TL(q*math.cos(a)*1.0,q*math.sin(a)*.8-.02,.424)@RO(r.uniform(0,360),'Z')@RO(r.uniform(-25,25),'X')@Matrix.Scale(.036,4)
    cam((.03,-.98+.035*t,.62),(.03,.0,.565),42,focus=(0,-.0,.52),fs=4,t=t*.6)
SHOTS=[('run',6.5,s_run),('chew',4.5,s_chew),('stop',6.0,s_stop),('back',2.5,s_back),('end',5.5,s_end)]
EVEN=('chew','stop','back')
exec(open('~/w/g4run.py').read())
