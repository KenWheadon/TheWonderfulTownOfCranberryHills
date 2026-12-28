"""Cinema lobby. Box office counter front at y=0, ticket seller at y=.62 facing -y, street doors at y=-8."""
from llama import *
L0=set(bpy.data.objects);rl=np.random.default_rng(8)
HT=4.6;XA,XB,YA,YB=-6.2,6.2,-8.,1.75
plas=noisy('plas',(.40,.34,.27),(.45,.385,.31),2.2,.9,bump=.06);panel=noisy('panel',(.13,.062,.034),(.20,.10,.055),3,.36,(9,9,1),.07);brass=P('brass',(.80,.55,.24),rough=.28,metal=1);cream=P('creamp',(.55,.49,.40),rough=.6);dk=P('dkk',(.03,.025,.022),rough=.7);velvet=P('velvet',(.30,.018,.022),rough=.85);velvet.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.8;marb=noisy('marb',(.52,.47,.40),(.62,.57,.50),2,.2,bump=0);steel=P('steel',(.5,.5,.5),rough=.3,metal=1)
def carpet(n=1024):
    y,x=np.mgrid[0:n,0:n].astype(np.float32)/n;c=np.ones((n,n,3),np.float32)*A([.17,.055,.05]);u,v=(x*2)%1-.5,(y*2+.5*np.floor(x*2))%1-.5;r=np.hypot(u,v);an=np.arctan2(v,u)
    f=(r<.17+.12*np.abs(np.cos(an*4)))&(r>.13+.12*np.abs(np.cos(an*4)));c[f]=(.38,.24,.10);c[r<.07]=(.38,.24,.10);c[(np.abs(np.abs(u)+np.abs(v)-.49)<.014)]=(.07,.10,.11);return c*(1+.10*rl.normal(0,1,(n,n,1)))
def texm(n,a,rough=.9,uvs=1.):
    m=P(n,(1,1,1),rough=rough);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=img_from(n,np.clip(a,0,1).astype(np.float32));m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
cm=texm('carpet',carpet(),.95);mesh('floor',[(XA,YA,0),(XB,YA,0),(XB,YB,0),(XA,YB,0)],[(0,1,2,3)],cm,uv=[(0,0),(6.2,0),(6.2,4.9),(0,4.9)])
mesh('ceil',[(XA,YA,HT),(XB,YA,HT),(XB,YB,HT),(XA,YB,HT)],[(3,2,1,0)],cream)
box('wb',XA,XB,YB,YB+.1,0,HT,plas,0);box('wl',XA-.1,XA,YA,YB,0,HT,plas,0);box('wr',XB,XB+.1,YA,YB,0,HT,plas,0)
# wainscot, rail, cornice
for a in((XA,XB,YB-.03,YB,0,1.05),(XA,XA+.03,YA,YB,0,1.05),(XB-.03,XB,YA,YB,0,1.05)):box('wn',*a,panel,.004)
for a in((XA,XB,YB-.055,YB,1.05,1.10),(XA,XA+.055,YA,YB,1.05,1.10),(XB-.055,XB,YA,YB,1.05,1.10)):box('rl',*a,brass,.008)
for z,d in((HT-.16,.16),(HT-.30,.08)):
    for a in((XA,XB,YB-d,YB),(XA,XA+d,YA,YB),(XB-d,XB,YA,YB)):box('cr',*a,z,z+.14,cream,.01)
for y in np.arange(-7,1.5,1.7):
    for x,s_ in((XB-.05,1),(XA+.05,-1)):box('st',x-.02,x+.02,y-.03,y+.03,.12,.98,panel,.004)
# street front: piers and glass doors with low sun and a pale street behind
for x0,x1 in((XA,-4.4),(-1.5,-1.2),(1.2,1.5),(4.4,XB)):box('pier',x0,x1,YA-.2,YA,0,3.0,plas,0)
box('lin',XA,XB,YA-.2,YA,3.0,HT,plas,0)
for x in np.r_[np.linspace(-4.4,-1.5,4),np.linspace(-1.2,1.2,3),np.linspace(1.5,4.4,4)]:box('mul',x-.03,x+.03,YA-.12,YA-.04,0,3.0,brass,.005)
for z in(.0,1.0,2.35,2.96):box('mh',-4.4,4.4,YA-.11,YA-.05,z,z+.05,brass,.004)
def street(n=512):
    y,x=np.mgrid[0:n,0:2*n].astype(np.float32);y/=n;x/=n;c=A([1.0,.80,.55])*(1-y[...,None])+A([.86,.80,.74])*y[...,None]
    for k in range(9):a=rl.uniform(0,2);w=rl.uniform(.12,.3);h=rl.uniform(.45,.85);m=(np.abs(x-a)<w/2)&(y<h);c[m]=c[m]*.25+A([.50,.36,.27])*.75*rl.uniform(.7,1.1);q=m&(((x*22)%1<.5)&((y*16)%1<.5));c[q]*=.72
    c[y<.12]=(.42,.34,.28);return c
sm=emis('strm',(1,1,1),1.);_n=sm.node_tree;_t=_n.nodes.new('ShaderNodeTexImage');_t.image=img_from('street',street().astype(np.float32));_n.links.new(_t.outputs[0],_n.nodes['Principled BSDF'].inputs['Emission Color']);_n.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);_n.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.15
o=mesh('strt',[(-9,-13,-.3),(9,-13,-.3),(9,-13,6),(-9,-13,6)],[(0,1,2,3)],sm,uv=[(1,0),(0,0),(0,1),(1,1)]);o.visible_shadow=False
mesh('pave',[(-9,-13,-.01),(9,-13,-.01),(9,-8,-.01),(-9,-8,-.01)],[(0,1,2,3)],P('pave',(.4,.36,.32),rough=.9))
# ---- box office
BX0,BX1=-1.05,2.25;BOOTH=[]
def bb(*a,**k):o=box(*a,**k);BOOTH.append(o);return o
box('bf',BX0,BX1,0,.06,0,1.0,panel,.004)
for x in np.linspace(BX0+.1,BX1-.75,5):box('bfp',x,x+.44,-.018,0,.14,.88,panel,.012)
box('bft',BX0-.03,BX1+.03,-.03,.02,0,.10,dk,.005);box('ctr',BX0-.06,1.12,-.16,.42,1.0,1.045,marb,.010);box('ctb',BX0-.065,1.125,-.17,-.155,.985,1.05,brass,.004)
box('bsl',BX0,BX0+.06,.06,YB,0,1.0,panel,.004);box('bsr',BX1-.06,BX1,.06,YB,0,2.25,panel,.004);box('bpan',1.06,BX1,.0,.06,1.0,2.25,panel,.004)
bb('pl',BX0,BX0+.09,.0,.09,1.0,2.3,brass,.01);bb('pr',1.0,1.09,-.01,.08,1.0,2.3,brass,.01)
HEAD=[box('hd',BX0-.08,BX1+.08,-.12,.5,2.25,2.80,panel,.015),box('hd1',BX0-.11,BX1+.11,-.15,.5,2.21,2.27,brass,.01),box('hd2',BX0-.11,BX1+.11,-.15,.5,2.78,2.84,brass,.01)]
bl=emis('bulbm',(1,.70,.36),7.);bls=[]
for x in np.linspace(BX0,BX1,17):
    for z in(2.32,2.73):HEAD.append(ball('bu',bl,.022,(float(x),-.135,z),10))
HEAD.append(sign('bo',pic('bot','BOX OFFICE',1400,220,(250,226,170),(58,14,16),size=.78),.60,2.525,2.3,.30,-.125))
# price board
pb=Image.new('RGB',(760,960),(26,24,24));d=ImageDraw.Draw(pb);f=lambda z:ImageFont.truetype(LB,z);d.rectangle((18,18,742,942),outline=(196,150,80),width=6);d.text((380,110),'TICKETS',font=f(104),fill=(240,205,130),anchor='mm')
for i,(a,b) in enumerate((('ADULT','$12'),('CHILD','$8'),('SENIOR','$9'),('LLAMA','$12'))):y=265+i*138;c=(240,236,224) if i<3 else (255,214,90);d.text((70,y),a,font=f(84),fill=c,anchor='lm');d.text((690,y),b,font=f(84),fill=c,anchor='rm')
d.text((380,810),'(EACH)',font=f(92),fill=(255,214,90),anchor='mm');PBM=texm('price',np.asarray(pb)[::-1]/255.,.6)
sign('priceb',PBM,1.66,1.62,.82,1.036,-.03,brass)
# little things on the counter
box('till',.45,.85,.12,.40,1.045,1.13,dk,.012);o=box('scr',-.17,.17,-.012,.012,0,.24,dk,.008);o.location=(.66,.30,1.15);o.rotation_euler=(-.25,0,math.pi+.3)
lathe('bell',[(.045,0),(.045,.008),(.038,.012),(.036,.03),(.022,.045),(.004,.050),(.004,.060),(0,.062)][::1],brass,(-.52,.02,1.045))
lathe('roll',[(0,0),(.05,0),(.05,.05),(.012,.05),(.012,.0)],P('tick',(.75,.45,.20),rough=.8),(.30,.20,1.045))
NOR=sign('nor',pic('norf','NO REFUNDS',500,120,(60,20,18),(222,206,170),size=.6),-.80,1.12,.30,.075,-.165)
box('cbk',BX0+.06,BX1-.06,YB-.32,YB-.05,0,2.3,panel,.004)
for z in(1.25,1.62,1.99):
    box('shf',BX0+.1,1.0,YB-.36,YB-.3,z-.02,z,brass,.003)
    for i in range(9):
        x=-.85+i*.21;kd=(i*2+int(z*9))%5;nm,c,fg=(('MINTS',(20,60,70),(235,230,210)),('GUMMY\nBEARS',(130,26,24),(250,214,120)),('BEANS',(176,120,40),(70,16,12)),('SALTY\nNOODLES',(196,176,130),(110,24,20)),('FISH\nSNAX',(44,64,96),(240,200,120)))[kd];hh=(.13,.19,.15,.22,.17)[kd];box('cand',x,x+.15,YB-.36,YB-.31,z,z+hh,P('cn%d'%kd,tuple((q/255.)**2.2 for q in c),rough=.45) if 'cn%d'%kd not in bpy.data.materials else bpy.data.materials['cn%d'%kd],.004)
        mk='cl%d'%kd;m=bpy.data.materials.get(mk) or pic(mk,nm,300,int(300*hh/.15*.94),fg,c,size=.42);X_=x+.075;mesh('candl',[(X_-.071,YB-.3625,z+.005),(X_+.071,YB-.3625,z+.005),(X_+.071,YB-.3625,z+hh-.005),(X_-.071,YB-.3625,z+hh-.005)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
# posters of the earlier pictures
def poster(k,title,sub,c0,x0,crop,at,wall='b'):
    w,h=600,900;im=Image.new('RGB',(w,h),c0);src=Image.open(f'~/w/tex/P_{k}.jpg').convert('RGB');W_,H_=src.size;hh=H_;ww=int(H_*w/640);x=int((W_-ww)*x0);im.paste(src.crop((x,0,x+ww,hh)).resize((w,640)),(0,60));d=ImageDraw.Draw(im);z=150;ls=title.split('\n')
    while max(d.textlength(l,font=f(z)) for l in ls)>w*.90 or z*len(ls)>165:z-=2
    for i,l in enumerate(ls):d.text((w/2,718+(i+.5)*(z*1.04)),l,font=f(z),fill=(246,232,196),anchor='mm')
    d.text((w/2,31),sub,font=f(26),fill=(246,232,196),anchor='mm');m=texm('ps'+k+str(at),(np.asarray(im)[::-1]/255.)**1.0,.35);X,Y,Z=at;W,H=.86,1.29
    if wall=='b':pts=[(X-W/2,Y,Z-H/2),(X+W/2,Y,Z-H/2),(X+W/2,Y,Z+H/2),(X-W/2,Y,Z+H/2)];fr=(X-W/2-.06,X+W/2+.06,Y+.005,Y+.04,Z-H/2-.06,Z+H/2+.06)
    elif wall=='r':pts=[(X,Y+W/2,Z-H/2),(X,Y-W/2,Z-H/2),(X,Y-W/2,Z+H/2),(X,Y+W/2,Z+H/2)];X-=0;fr=(X+.005,X+.04,Y-W/2-.06,Y+W/2+.06,Z-H/2-.06,Z+H/2+.06)
    else:pts=[(X,Y-W/2,Z-H/2),(X,Y+W/2,Z-H/2),(X,Y+W/2,Z+H/2),(X,Y-W/2,Z+H/2)];fr=(X-.04,X-.005,Y-W/2-.06,Y+W/2+.06,Z-H/2-.06,Z+H/2+.06)
    mesh('poster',pts,[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)]);box('pfr',*fr,brass,.01)
yb=YB-.06
poster('sh','SPAGHETTI\nHANDS 2','NOW SHOWING',(40,16,14),.5,None,(-1.95,yb,1.95));poster('gm','GUMMY\nMONEY','COMING SOON',(14,24,44),.5,None,(-3.25,yb,1.95));poster('sm','SEWER MAN','HELD OVER',(10,44,44),.5,None,(-4.55,yb,1.95));poster('gt','GOOSE\nTOOTHPASTE','FAMILY MATINEE',(20,50,40),.5,None,(3.15,yb,1.95));poster('ff','FINAL FORM','SOLD OUT',(56,20,10),.5,None,(4.5,yb,1.95))
xr=XB-.06
poster('sh','SPAGHETTI\nHANDS 2','NOW SHOWING',(40,16,14),.5,None,(xr,-.2,1.95),'r');poster('gt','GOOSE\nTOOTHPASTE','FAMILY MATINEE',(20,50,40),.5,None,(xr,-4.6,1.95),'r')
# auditorium doors on the right wall
for y in(-2.95,-2.05):box('ad',XB-.09,XB-.03,y-.44,y+.44,0,2.3,velvet,.02);box('adh',XB-.13,XB-.09,y+(.32 if y<-2.5 else -.32)-.02,y+(.32 if y<-2.5 else -.32)+.02,.9,1.25,brass,.008)
box('adf',XB-.11,XB-.02,-3.5,-3.39,0,2.42,brass,.01);box('adf',XB-.11,XB-.02,-1.61,-1.5,0,2.42,brass,.01);box('adf',XB-.11,XB-.02,-3.5,-1.5,2.3,2.42,brass,.01)
o=mesh('scn',[(XB-.12,-1.9,2.55),(XB-.12,-3.1,2.55),(XB-.12,-3.1,2.85),(XB-.12,-1.9,2.85)],[(0,1,2,3)],pic('scnp','SCREEN 1',800,200,(255,220,150),(60,14,16),size=.7),uv=[(0,0),(1,0),(1,1),(0,1)])
# rope line
def stan(x,y):lathe('stn',[(0,0),(.14,0),(.14,.02),(.03,.035),(.018,.06),(.018,.92),(.035,.94),(.03,.99),(0,1.0)],brass,(x,y,0),20)
def rope(a,b):q=np.linspace(0,1,16)[:,None];p=A(a)*(1-q)+A(b)*q;p[:,2]-=(.22*4*q*(1-q)).ravel();mesh('rope',tube(p,np.full(16,.020),10),tube_faces(16,10),velvet,True)
for x in(1.25,):
    ys=(-1.3,-2.9,-4.5)
    for y in ys:stan(x,y)
    for a,b in zip(ys[:-1],ys[1:]):rope((x,a,.90),(x,b,.90))
# sconces and hanging globes
glb=emis('globe',(1,.80,.55),2.6)
for x,y in((-3.2,-2.6),(3.2,-2.6),(-3.2,-6),(3.2,-6)):ball('gl',glb,.17,(x,y,3.75),20);box('gr',x-.008,x+.008,y-.008,y+.008,3.9,HT,brass,0)
for x in(-2.6,-3.9,3.82):ball('sc',glb,.075,(x,YB-.13,2.85),14);box('scb',x-.03,x+.03,YB-.10,YB,2.70,2.76,brass,.005)
# the seat: an old cinema chair, its own origin on the floor, faces -y, breaks at the front leg
CH=bpy.data.objects.new('chair',None);link(CH);CHP=[]
def cb(*a,**k):o=box(*a,**k);o.parent=CH;CHP.append(o);return o
SZ=.46;cb('cs',-.25,.25,-.25,.23,SZ-.10,SZ,velvet,.035);cb('cbk',-.25,.25,.20,.29,SZ+.02,SZ+.52,velvet,.04);cb('csh',-.26,.26,.285,.31,SZ-.05,SZ+.54,panel,.02)
for g in(1,-1):cb('arm',g*.28-.03,g*.28+.03,-.20,.27,SZ+.17,SZ+.21,panel,.012);cb('ars',g*.28-.012,g*.28+.012,-.10,.26,.16,SZ+.18,velvet,.006)
LEG=[cb('leg',x-.02,x+.02,y-.02,y+.02,0,SZ-.10,brass,.005) for x in(-.22,.22) for y in(-.20,.20)]
# ---- light: low sun through the doors, warm globes, a soft key by the box office
LS=[]
def LA(p,t,e,sz,c):l=lamp(p,t,e,sz,c);LS.append(p);return l
LSUN=lamp((0,0,9),(0,0,0),4.2,0,(1,.66,.36),'SUN');LSUN.data.angle=.03;LSUN.rotation_euler=Vector((.30,1,-.30)).to_track_quat('-Z','Y').to_euler()
KEY=LA((-3.0,-2.4,3.7),(0,-.4,1.5),190,1.1,(1,.82,.62));FIL=LA((3.4,-3.2,2.6),(0,-.4,1.6),55,2.2,(.80,.87,1));FRT=LA((-.75,.55,3.1),(0,-1.2,2.1),42,.9,(1,.86,.70));RIM=LA((2.4,1.2,4.2),(0,-.8,2.0),95,.8,(1,.80,.58));BKL=LA((0,-6.8,3.9),(0,-2,1.0),150,2.6,(1,.80,.60));BTH=LA((-.35,-.05,2.18),(0,.7,1.4),12,.4,(1,.86,.68))
WD=bpy.data.worlds.new('w');SC.world=WD;WD.use_nodes=True;WB=WD.node_tree.nodes['Background'];WB.inputs[0].default_value=(.60,.52,.46,1);WB.inputs[1].default_value=.42
for o in bpy.data.objects:
    if o.name.startswith(('ceil','wl','wr','wb','cr')):o.visible_shadow=False        # soft world light reaches the room, the sun still needs the doors
bpy.data.objects['ceil'].visible_shadow=True
# sequins on the loose
SQ=[]
for i in range(60):
    c=[(.85,.03,.25),(.90,.52,.08),(.03,.48,.52)][i%3];o=lathe('sq',[(0,0),(.010,0),(.010,.001),(0,.001)][::-1],P('sqm%d'%(i%3),c,rough=.15,metal=.9) if i<3 else bpy.data.materials['sqm%d'%(i%3)],k=8);SQ.append(o)
