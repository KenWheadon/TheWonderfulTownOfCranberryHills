import os,sys;sys.path.insert(0,'~/w/sm')
if os.environ.get('NOTEX'):
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
exec(open('~/w/sm/base_sm.py').read())
from types import SimpleNamespace as NS
FN=NS(fh=NS());FXL=[]
# ---- night: street lamps outside, warm pendants inside
s_=bpy.context.scene
w=s_.world.node_tree;[w.links.remove(l) for l in list(w.links) if l.to_node.type=='BACKGROUND'];bg=[n for n in w.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.10,.16,.34,1);bg.inputs[1].default_value=.10
def LT(n,e,c=None):
    l=[o for o in bpy.data.objects if o.type=='LIGHT' and o.name.split('.')[0]==n][0];l.data.energy=e
    if c:l.data.color=c
LT('sun',.0);LT('win1',9,(.45,.62,1));LT('win2',9,(1,.55,.22));LT('ceil',16,(1,.80,.55));LT('back',34,(1,.82,.60))
for x in(-1.6,0,1.6):
    l=bpy.data.objects.new('pend',bpy.data.lights.new('pend','SPOT'));l.location=(x,.75,2.52);l.data.energy=95;l.data.color=(1,.77,.52);l.data.spot_size=2.3;l.data.spot_blend=.8;l.data.shadow_soft_size=.06;s_.collection.objects.link(l);l.visible_camera=False
l=bpy.data.objects.new('key','x' and bpy.data.lights.new('key','AREA'));l.location=(-1.9,-.1,2.35);l.rotation_euler=(Vector((.1,-.52,1.6))-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=34;l.data.size=.7;l.data.color=(1,.84,.64);s_.collection.objects.link(l);l.visible_camera=False
for i in range(5):
    e=bpy.data.materials['b%d'%i].node_tree.nodes['Principled BSDF'];e.inputs['Emission Strength'].default_value=.035
wm=mat('litwin',color=(.02,.02,.02));e=wm.node_tree.nodes['Principled BSDF'];e.inputs['Emission Color'].default_value=(1,.62,.25,1);e.inputs['Emission Strength'].default_value=1.4;rq=random.Random(9)
for o in s_.objects:
    if o.name.startswith('bw') and rq.random()<.3:o.data.materials[0]=wm
# ---- his two shoes, both for the same foot
SHO=[new('ushoe',SM.shoe_co,SM.shoefaces[0],SM.shoemat_brown,True,SM.shoefaces[1]) for _ in range(2)]
def arml(m):return SM.arm.matrix_world@m
def spine():return SM.arm.matrix_world@Matrix.Translation(SM.pos('spine_03'))@SM.glob('spine_03').to_4x4()@Matrix.Translation(-SM.head['spine_03'])
def shoes(mode):
    for i,o in enumerate(SHO):
        o.hide_render=False
        if mode=='arm':o.matrix_world=spine()@Matrix.Translation((.265+.012*i,-.01,.155+.085*i))@Matrix.Rotation(.10*(1-2*i),4,'Z')@Matrix.Rotation(.12,4,'X')
        else:o.matrix_world=Matrix.Translation((.78+.13*i,.36,1.051))@Matrix.Rotation(2.7+.10*i,4,'Z')
def grip(k):return (SM.pos('thumb_03_'+k,True)+SM.pos('index_03_'+k,True))/2
def hold(k,p,**kw):
    p=Vector(p);q=p.copy();cu=kw.pop('curl',24)
    for _ in range(4):SM.reach(k,q,**kw);SM.curl(k,cu);q=q+(p-grip(k))
    SM.reach(k,q,**kw);SM.curl(k,cu);return grip(k)
def man(t,z=1.0,face={},look=(0,4),lean=0,arm='carry',r=None,l=None,wig=0,shoe='arm'):
    """Sewer Man at the counter; r, l: functions that pose one arm before the pose is applied"""
    app=SM.apply;st={}
    def ap(f):
        for k,g,fn in(('l',1,l),('r',-1,r)):
            if fn:st[k]=fn()
        app(f)
    SM.apply=ap
    try:sewer(t=t,z=z,arms='counter',face=face,look=look,lean=lean,wig=wig)
    finally:del SM.apply
    shoes(shoe);return st
CARRY=lambda:(SM.reach('l',(.30,-.215,.185),pole=(1,.7,-.2),hand=(-.45,-.8,.15)),SM.curl('l',26))
def lidarm(y,l):
    """right hand follows the front edge of the lid"""
    def f():
        a=math.radians(l);p=Vector((-.10,y+.23-.46*math.cos(a),1.052+.046+.46*math.sin(a)+.004));q=SM.arm.matrix_world.inverted()@p
        SM.reach('r',q+Vector((0,.10,.045)),pole=(-1,.6,-.4),hand=(.05,-1,-.35));SM.curl('r',14)
    return f
def rest(k):
    g=1 if k=='l' else -1;return lambda:(SM.reach(k,(.24*g,-.40,1.105-SM.arm.matrix_world.translation.z),pole=(g,.6,-.3),hand=(-.25*g,-1,-.05)),SM.curl(k,14))
TIRED=dict(browDown=.22,mouthFrown=.22,eyeSquint=.30)
def trem(t,k):return dict(mouthShrugUpper=k*(.35+.30*math.sin(t*31)),mouthPucker=k*(.16+.14*math.sin(t*37+1)),mouthFrown=.25*k,browInnerUp=.75*k)
SY=.12
def slices(gone=()):content('pepperoni',gone)
def wide(t):
    y=.44-(.44-SY)*ss(1.3,2.2,t);T=talk('t_01',t-1.35);nognomes()
    man(t,face=TIRED,look=(0,4+13*ss(1.7,2.5,t)),l=CARRY,r=rest('r'));deb(t,face=T,push=(0,y,1.09) if t<2.7 else None,look=(0,5+6*ss(1.2,1.8,t)*(1-ss(2.6,3.1,t))));BX.set(0,y);content()
    cam((-3.05+.10*t,-1.55,1.62),(-.10,-.05,1.24),29,focus=(0,-.4,1.6),fs=4,t=t)
def opn(t):
    l=106*ss(.25,.95,t);nognomes();man(t+4,face=TIRED,look=(0,20),l=CARRY,r=lidarm(SY,l));deb(t+4);BX.set(0,SY,lid=l);slices();cam((.40-.03*t,-.50+.03*t,1.72),(-.01,SY-.02,1.07),36,focus=(0,SY-.03,1.07),fs=4,t=t)
def med(t):
    nognomes();man(t+6,face=mix(TIRED,dict(browInnerUp=.35*ss(.5,1.2,t),eyeBlink=max(0,1-abs(t-.75)/.09))),look=(0,17-5*ss(.6,1.1,t)),l=CARRY,r=rest('r'));deb(t+6);BX.set(0,SY,lid=106);slices();cam((.50-.02*t,.78,1.62),(0,-.52,1.74),50,focus=HEAD,fs=2.6,t=t)
def again(t):
    l=106*(1-ss(.2,.75,t))+106*ss(1.45,2.0,t);nognomes();man(t+8,face=TIRED,look=(0,20),l=CARRY,r=lidarm(SY,l));deb(t+8);BX.set(0,SY,lid=l);slices();cam((.40-.03*t,-.50+.03*t,1.72),(-.01,SY-.02,1.07),36,focus=(0,SY-.03,1.07),fs=4,t=t)
def cu(t):
    k=ss(.3,1.1,t);nognomes();man(t+11,face=mix(trem(t,k),dict(eyeSquint=.15,eyeBlink=.10*k)),look=(0,12-3*k),l=CARRY,r=rest('r'));deb(t+11);BX.set(0,SY,lid=106);slices();cam((.16-.01*t,.36-.03*t,1.72),(0,-.52,1.79),62,focus=(0,-.60,1.80),fs=3.2,t=t)
ZS=.60
def sit(t):
    u=.5*ss(.2,1.7,t)+.5*ss(1.5,3.3,t);nognomes();man(t+14,z=1.0-(1.0-ZS)*u,face=mix(trem(t,.4*(1-u)),dict(browInnerUp=.4)),look=(0,12),l=rest('l'),r=rest('r'),shoe='counter',lean=3*math.sin(u*math.pi));deb(t+14,look=(0,10*u));BX.set(0,SY,lid=185);slices()
    cam((-2.35,-2.15+.05*t,1.02),(.05,-.55,1.02-.10*u),27,focus=(0,-.5,1.3),fs=5,t=t)
SLI=3;AM=SLI*math.pi/4+math.pi/8
def eat(t):
    b=.5-.5*math.cos(min(1,max(0,(t-.15)/.9))*2*math.pi) if t<1.05 else 0;ch=ss(.9,1.1,t);mo=mix(dict(jawOpen=.42*b+ch*(.09+.09*math.sin(t*11))),dict(mouthPucker=.18*ch,cheekSquint=.25*ch,browInnerUp=.55,eyeBlink=.85*ss(1.4,1.9,t)*(1-ss(2.4,2.7,t))))
    nognomes();st={}
    def r():
        H=SM.pos('head')+SM.glob('head')@Vector((0,-.135-.01,.035));p=H+Vector((-.03-.03*(1-b),-.120-.13*(1-b),-.115-.09*(1-b)));g=hold('r',p,pole=(-1,.4,-.8),hand=(.55,-.25,.55),curl=30);st['g']=g;st['m']=H;return g
    man(t+18,z=ZS,face=mo,look=(0,4+5*b),l=rest('l'),r=r,shoe='counter');deb(t+18);BX.set(0,SY,lid=185);slices()
    s=OK_.slices[SLI];W=SM.arm.matrix_world;g=W@st['g'];m=W@st['m'];d=(m-g).normalized();rr_=OK_.r*(.72 if t>.6 else .95)
    # crust in the fingers, tip towards the mouth
    X=-d;Z=(Vector((0,0,1))-X*X.z).normalized();Y=Z.cross(X);M=Matrix((X,Y,Z)).transposed().to_4x4();q=.80;s.matrix_world=Matrix.Translation(g-X*OK_.r*q*.9)@M@Matrix.Rotation(-AM,4,'Z')@Matrix.Scale(q,4)
    bpy.context.view_layer.update();cam((.30-.02*t,.70,1.46),(0,-.55,1.34),50,focus=(0,-.62,1.40),fs=2.8,t=t)
def enough(t):
    T=talk('t_02',t-1.15);w=ss(3.25,3.45,t);nognomes()
    def r():SM.reach('r',(-.055+.012*math.sin(t*3),-.225,.335+.012*math.cos(t*3)),pole=(-1,.5,-.3),hand=(1,-.12,.03));SM.curl('r',8)
    T={k:v*.75 for k,v in T.items()};man(t+22,z=ZS,face=mix(T,dict(mouthSmile=.42*(1-w)*ss(.1,.8,t),cheekSquint=.25*(1-w),eyeBlink=.42*ss(.2,.9,t)*(1-w),eyeWide=.95*w,browInnerUp=.35+.45*w,browOuterUp=.6*w)),look=(0,3-3*w),l=rest('l'),r=r,shoe='counter');deb(t+22);BX.set(-.50,SY+.02,lid=185,rot=.12);slices((SLI,))
    cam((.30-.02*t,.80-.06*t,1.66-.02*t),(0,-.54,1.12+.03*t),38,focus=(0,-.62,1.40),fs=2.8,t=t)
SHOTS=[('wide',4.4,wide),('opn',2.3,opn),('med',1.8,med),('again',2.8,again),('cu',2.4,cu),('sit',3.6,sit),('eat',2.8,eat),('enough',5.0,enough)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
exec(open('~/w/sm/render.py').read())
import time
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FXL.clear();[o.__setattr__('matrix_basis',Matrix.Identity(4)) for o in OK_.slices];fn((f-a)/FPS);t1=time.time();anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t0,2),flush=True)
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/sm/edit.json','w'))
if len(sys.argv)>1 and sys.argv[1]=='test':
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1)
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/sm/t/{n}_{u or .5}.exr')

