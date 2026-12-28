SCENE='s5'
exec(open('~/w/g4base.py').read())
from kartworld import *
import kartworld as KW
from eel import Eel
from bear import Bucket
station();train();W=KW.W
EE=Eel()
_f=open('~/w/film.py').read();exec(_f[_f.index('BAT=noise_mat'):_f.index('# ---- mop bucket')]);fried(True)
def mk(name,g,age,race,items,skin,mus=.5,wt=.5,**k):
    it={'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'teeth_front':{},'tongue01':{}};it.update(items);return Actor(name,dict(gender=g,age=age,muscle=mus,weight=wt,race=dict(caucasian=race[0],african=race[1],asian=race[2])),items=it,skin=skin+'.jpg',**k).init()
PX=[mk('suit',1,.62,(.1,.9,0),{'male_elegantsuit01':dict(rough=.85,tint=(.9,.86,.78),gain=2.2),'eyebrow001':{},'short04':dict(tint=(.2,.18,.17),rough=.6),'shoes01':dict(rough=.3)},'skin_middleage_african_male'),
 mk('old',1,.86,(1,0,0),{'male_casualsuit04':dict(rough=.9,tex=grayt('male_casualsuit04.jpg',(.80,.70,.56))),'eyebrow003':dict(tint=(.8,.8,.8)),'fedora01':dict(rough=.9,tint=(.7,.62,.5)),'shoes01':dict(rough=.4)},'skin_old_caucasian_male',mus=.35),
 mk('blue',0,.55,(.1,.9,0),{'female_casualsuit02':dict(rough=.85,tint=(.75,.82,.88)),'eyebrow006':{},'afro01':dict(tint=(.35,.28,.24),rough=.7),'shoes02':dict(rough=.4)},'skin_young_african_female'),
 mk('big',1,.58,(1,0,0),{'male_casualsuit05':dict(rough=.9,tint=(.72,.74,.70)),'eyebrow001':{},'short01':dict(tint=(.6,.42,.28),rough=.5),'shoes01':dict(rough=.4)},'skin_middleage_caucasian_male',mus=.55,wt=.92),
 mk('work',1,.6,(.2,0,.8),{'male_worksuit01':dict(rough=.9,tint=(.85,.82,.72)),'eyebrow001':{},'short03':dict(tint=(.3,.26,.24),rough=.5),'shoes03':dict(rough=.6)},'skin_middleage_asian_male',mus=.7),
 mk('lady',0,.7,(1,0,0),{'female_elegantsuit01':dict(rough=.85,tint=(.62,.70,.72)),'eyebrow006':{},'bob01':dict(tint=(.75,.62,.45),rough=.45),'shoes02':dict(rough=.3)},'skin_middleage_caucasian_female')]
def area(loc,d,sx_,sy_,e,col=(1,.93,.80)):return lamp(loc,Vector(loc)+Vector(d),e,sx_,col,sy=sy_)
TRL=[area((4.92,y,PZ+2.28),(0,0,-1),.5,7,55) for y in(-19,-28,-37)];PLAL=[area((-.8,y,PZ+3.4),(0,0,-1),6,5,150,(1,.88,.72)) for y in(-15,-24,-33)]
KEY=area((4.35,-23.6,PZ+1.9),(1.4,-1.2,-.7),.7,.7,9);WBG=world((1,.88,.76),.16)
BK=Bucket()
# red on his lips
gr=mat('smear',color=(.50,.010,.008),rough=.10,coat=1);_i=gr.node_tree.nodes['Principled BSDF'].inputs;_i['Emission Color'].default_value=(.6,.01,.01,1);_i['Emission Strength'].default_value=.12
r=random.Random(12);SM=[];H_=EE.fh
bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1);bo=bpy.context.object;bpy.ops.object.shade_smooth();bo.data.materials.append(gr);BM_=bo.data;bpy.data.objects.remove(bo)
for sh,sg in((H_.up,1),(H_.lo,-1)):
    for g in(0,-1):
        h=.150
        while h<.262:
            i=int(np.argmin(abs(H_.hs-h)));j=(r.randint(0,3) if g==0 else -1-r.randint(0,3));p=sh[i,j];q=r.uniform(.0035,.0085)*(1.3 if h>.21 else .8);o=bpy.data.objects.new('sm',BM_);SC.collection.objects.link(o);SM.append((o,p.copy(),q,(q*.38,q*1.9,q*r.uniform(.8,1.7))));h+=r.uniform(.009,.017)
def smear(on):
    hide([s[0] for s in SM],not on)
    if on:
        for o,p,q,sc_ in SM:o.matrix_world=EE.fh.H@Matrix.Translation(Vector(p.tolist()))@SCL(*sc_)
D0=W.D0;SX,SY=5.99,D0-1.62      # his seat
IN=[o for o in W.train];ST=[W.stat,W.back]+[o for o in bpy.data.objects if o.name.startswith(('steps','hr','pave'))]
rat=lambda t:(.0035*math.sin(t*37)+.0025*math.sin(t*23.3+1))
sway=lambda t:1.5*math.sin(t*1.9+.4)+.5*math.sin(t*5.3)
SEAM=box('seam',3.525,3.534,D0-.006,D0+.006,PZ+.02,PZ+2.03,W.dark)
def base(t,plat=False,crowd=True):
    SEAM.hide_render=not plat or t<0
    hide(ST,not plat);hide(PLAL,not plat)
    for o in W.tun+[W.tw,W.tw2]:o.hide_render=plat
    for o in W.tun:o.location=(0,(t*17)%6+3,0)
    for p in PX:p.show(crowd)
    if not plat:doors(0)
    KEY.hide_render=False;fl=1-.75*(1 if math.sin(t*1.7+2)>.985 else 0)
    for l in TRL:l.data.energy=88*fl
def bpos(t):return (SX-.375,SY+rat(t)*.5,PZ+.668+rat(t+.3)*.8)
LIDS=TL(SX+.02,SY-.50,PZ+.485)@RO(35,'Z')
def eel(t,lid=None,crack=0,bp=0,byaw=90,hand='sides',say=None,off=0,red=False,lean=0,**k):
    a=sway(t);EE.show(True);EE.put(SX,SY,-90,sit=True,z=PZ+.47+.115-EE.pz+rat(t)*.4,lean=6+lean,twist=.4*a)
    for q,g in(('l',1),('r',-1)):EE.rot('thigh_'+q,x=-86,y=-4*g);EE.rot('calf_'+q,x=86)
    b=bpos(t);BK.show(True);BK.at(*b,yaw=byaw,pitch=bp,roll=.5*math.sin(t*2.1),handle=80 if byaw==90 else 88);BK.lid(0,M=LIDS) if crack is None else BK.lid(crack)
    ax=Vector(b)
    EE.hand('l',ax+Vector((.03,-.215,.20)),d=(-.75,.10,-.30),curl=20,pole=(1,.6,-.6),tw=0)
    if hand=='sides':EE.hand('r',ax+Vector((.03,.215,.20)),d=(-.75,-.10,-.30),curl=20,pole=(-1,.6,-.6))
    else:g=BK.ld.matrix_basis@Vector((.178,-.03,.004));EE.hold('r',g,d=(-.62,-.62,.10),curl=36,thumb=20,pole=(-1,.4,-.9))
    EE.done(t,say,off,yaw=k.pop('hy',0)+.8*a,roll=.6*a,**k);EE.fh.fl.hide_render=True;smear(red)
def gum(t,**k):
    k.setdefault('look',tuple(EE.fh.H@Vector((0,-.15,.03))));k.setdefault('lid',.42+.55*blink(t,1.9,3.7));BK.gum(t,wob=.35,**k)
def folk(t,tgt=None):
    """everybody at the far end, looking at the bucket"""
    b=Vector(tgt or bpos(t));L=[(4.28,-3.95,-.0),(4.82,-3.60,0),(5.42,-3.85,0),(4.55,-4.55,0),(5.12,-4.45,0),(5.72,-4.60,0)]
    for i,(p,(x,y,_)) in enumerate(zip(PX,[L[k] for k in(2,0,1,3,5,4)])):
        y=D0+y;w=math.degrees(math.atan2(b.x-x,-(b.y-y)));s=sway(t-.12*i)*1.1;h=Vector((x,y,PZ+1.55));d=b-h;pt=math.degrees(math.atan2(-d.z,math.hypot(d.x,d.y)))
        p.put(x+.012*s,y,w*.72,z=PZ-p.floor,look=(w*.28+.6*s,pt*.8),lean=-3,twist=.6*s)
        p.arm.matrix_world=Matrix.Translation((x,y,PZ))@RO(s,'Y')@Matrix.Translation((-x,-y,-PZ))@p.arm.matrix_world;p.inv=p.arm.matrix_world.inverted();p.ri=p.inv.to_3x3()
        for k,g in(('l',1),('r',-1)):
            if i in(1,2,5) and k=='r':p.reach(k,(-.10*1,-.20,p.pz+.36),pole=(-1,.4,-.8),hand=(.6,-.3,.6));p.curl(k,30)
            elif i in(0,3) and k=='l':p.reach(k,(.24,-.12,p.pz+1.04),pole=(1,.3,-.2),hand=(0,-.1,1));p.curl(k,50)
            else:p.reach(k,(.29*g,-.04,p.pz-.02),pole=(g,.9,0),hand=(.05*g,-.2,-1));p.curl(k,24)
        p.apply(mix(dict(eyeBlink=blink(t,i*.63+.2,3.4)),dict(eyeWide=.45,browInnerUp=.55,mouthPress=.25,mouthFrown=.35,jawOpen=.01+.02*(i%2))))
def HE(v=(0,-.05,.0)):return EE.fh.H@Vector(v)
def s_wide(t):
    base(t);eel(t,crack=0,head=(.0,.27,0),pitch=4,lid=.44+.56*blink(t,1.4));gum(t);folk(t);KEY.data.energy=12.6;cam((4.50,D0+.95-.10*t,PZ+1.42),(5.12,D0-2.6,PZ+1.02),25,focus=(SX-.2,SY,PZ+1.2),fs=5,t=t,shake=.25)
def lidk(t):return .20*ss(1.0,1.8,t)
def s_lid(t):
    base(t);a=ss(1.9,2.7,t)*(1-ss(3.5,4.1,t));sn=max(0,math.sin((t-2.4)*math.pi*1.55))*(2.4<t<3.7);folk(t)
    eel(t,crack=lidk(t),hand='lid' if t>.35 else 'sides',say='s5_01',off=4.15,lean=8*a,head=(.03+.10*a+.01*sn,.26-.10*a,0),pitch=12+16*a-4*ss(3.9,4.3,t),sniff=sn,lid=(.44-.10*a)+.5*blink(t,4.0,5.));gum(t);KEY.data.energy=16.2
    cam((SX-1.62+.03*t,D0-.62,PZ+1.50),(SX-.30,SY+.02,PZ+1.24),40,focus=HE(),fs=3.2,t=t,shake=.2)
def pudcam(t):b=Vector(bpos(t));cam(b+Vector((.30-.01*t,.13,.86)),b+Vector((-.02,.0,.24)),46,focus=b+Vector((0,0,.26)),fs=5,t=t,shake=.2)
def pud(t,say,off,lv=.78,red=False,**k):
    base(t,crowd=False);eel(t,crack=None,lid=.44,head=(.02,.27,0),pitch=20,red=red);b=Vector(bpos(t));gum(t,level=lv,say=say,off=off,look=tuple(b+Vector((.62,.10,.95))),**k);KEY.data.energy=16.2;pudcam(t)
    for o in EE.fh.all:o.hide_render=True
    smear(False)
def s_pud1(t):pud(t,'s5_02',.95)
def s_eel2(t):
    base(t);folk(t);eel(t,crack=None,say='s5_01b' if 0 else 's5_03',off=.75,head=(.03,.26,0),pitch=16,lid=.44+.56*blink(t,2.75,3.1));gum(t,level=.78);KEY.data.energy=16.2;ecam(t)
def ecam(t,d=0):cam((SX-1.30+d,D0-.88-.02*t,PZ+1.46),(SX-.14,SY,PZ+1.35),52,focus=HE((0,-.12,.02)),fs=2.8,t=t,shake=.2)
def s_pud2(t):pud(t,'s5_04',.65,brow=.15)
def s_eel3(t):
    base(t);folk(t);b=[max(0,1-abs(t-1.5)/.16),max(0,1-abs(t-1.68)/.16)];u=ss(2.3,3.2,t);eel(t,crack=None,head=(.03-.02*u,.26+.01*u,0),pitch=16-13*u,hy=-14*u,lids=[.44+.56*q for q in b],gaze=(0,0));gum(t,level=.78);KEY.data.energy=16.2;ecam(t,.05*t)
def s_rattle(t):
    base(t);folk(t);eel(t,crack=0);gum(t);KEY.data.energy=0;cam((5.05-.02*t,D0-1.75-.05*t,PZ+1.46),(5.0,D0-4.2,PZ+1.42),34,focus=(5.0,D0-3.75,PZ+1.5),fs=4,t=t,shake=.35)
def s_red(t):
    base(t);folk(t);c=.10*(.5-.5*math.cos(t*2*math.pi*2.0))*(t<1.0);eel(t,crack=.12,open=c,head=(.0,.27,0),pitch=3+12*ss(3.1,3.5,t),hy=-6+5*ss(3.1,3.5,t),lid=.44+.56*blink(t,1.2,3.2),red=True);gum(t,level=.62,say='s5_05',off=1.6);KEY.data.energy=16.2;ecam(t,.03*t)
def s_two(t):
    base(t);folk(t);sy=None;o1,o2=.85,4.95;l='s5_06' if t<3 else 's5_08';th=ss(3.95,4.4,t)*(1-ss(6.6,6.9,t));eel(t,crack=None,byaw=176,bp=20,say=l,off=o1 if t<3 else o2,head=(.03,.26,.02*th),pitch=20-15*th,hy=-12*th+4,lid=.44+.56*blink(t,1.0,3.3),red=True)
    gum(t,level=.90,rise=.45,say='s5_07',off=2.65,brow=.2*ss(2.5,2.8,t));KEY.data.energy=18.0
    cam((SX-1.22+.03*t,SY+1.38,PZ+1.86),(SX-.24,SY-.02,PZ+1.13),41,focus=(SX-.25,SY,PZ+1.2),fs=4.5,t=t,shake=.2)
def s_doors(t):
    base(0,plat=True);u=ss(1.75,2.65,t);doors(1-u);SEAM.hide_render=u<.99;folk(.3);eel(.2*t,crack=0,head=(0,.27,0),pitch=4,red=True,lid=.44+.56*blink(t,2.3,3.));gum(t);KEY.data.energy=16.2;p=ss(1.2,3.6,t)
    cam((1.55+.80*p,D0+1.25-1.10*p,PZ+1.36-.88*p),(SX-.3-1.4*p,SY+.1+1.40*p,PZ+.98-.62*p),36+4*p,focus=(SX-.3,SY,PZ+1.0) if t<2.2 else (3.55,D0,PZ+1.0),fs=5,t=t)
SHOTS=[('wide',6.5,s_wide),('lid',6.0,s_lid),('pud1',3.2,s_pud1),('eel2',2.6,s_eel2),('pud2',2.6,s_pud2),('eel3',4.2,s_eel3),('rattle',4.6,s_rattle),('red',4.2,s_red),('two',7.4,s_two),('doors',3.7,s_doors)]
EVEN=('wide','lid','eel2','eel3','rattle','red','two')
exec(open('~/w/g4run.py').read())
