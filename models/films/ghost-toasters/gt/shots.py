"""The shot list of "Ghost Toasters". Times in seconds from the start of each shot; metres. The kitchen's back wall is +Y."""
import math
from mathutils import Matrix, Vector
from motion import curve, smooth
V=Vector; osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def at(x,y,yaw,z=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')
def bk(x,y,yaw=0.,roll=0.): return Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(90+yaw),4,'Z')@Matrix.Rotation(math.radians(roll),4,'Y')
ramp=lambda a,b:(lambda t:smooth((t-a)/(b-a)))
pulse=lambda t,p,a=.45:(lambda u:smooth(u/.30)*(1-smooth((u-.50)/.26)))((t/p)%1)
def snake(x,y,face,tail,z=1.12,back=.30,amp=.02,ph=0.,wind=()):
    """upright at (x,y), chest towards face; the body goes back along the floor through wind to the shod tail"""
    f=V((*face,0)).normalized(); tl=V((*tail,0))
    def path(t):
        s=amp*math.sin(t*2.1+ph); q=amp*math.cos(t*1.6+ph); o=V((x,y,0)); nxt=V((*(wind[-1] if wind else (o-f*.9).xy),0)); d=(nxt-tl); d=d.normalized() if d.length>.01 else V((1,0,0))
        P=[tl+V((0,0,.10)),tl+d*.05+V((0,0,.27)),tl+d*.24+V((s*.5,0,.34)),tl+d*.50+V((0,s,.17))]+[V((a+s*(i%2*2-1),b,.15)) for i,(a,b) in enumerate(wind)]+[o-f*back*1.5+V((s,0,.17)),o-f*back*.8+V((-s,0,.42)),o-f*back*.15+V((s,q,z*.72)),o+V((s,q,z))]; return P,tuple(f)
    return path
# ---- where everyone stands
FR=V((2.0,1.68,1.18))                        # the fridge's mouth
PA=dict(M=at(.05,-1.9,180)); PB=dict(M=at(.85,-2.0,176))
ROWB=bk(-1.55,-2.35,52)
BATB=bk(-.55,-2.45,0)
BAT=dict(chef=at(.35,-.75,200),clown=at(-.75,-.85,205))
hop=lambda f,a,ph=0,tw=6:(lambda t:Matrix.Translation((.02*osc(t,f*.5,ph),0,a*abs(osc(t,f*.5,ph+1))))@Matrix.Rotation(math.radians(tw)*osc(t,f*.5,ph),4,'Y'))
shiver=lambda a:(lambda t:Matrix.Rotation(math.radians(a)*osc(t,9),4,'Y')@Matrix.Rotation(math.radians(a*.6)*osc(t,7.3,1),4,'X'))
def fl(t,b=.85): return b*(.55+.45*(math.sin(t*31)*math.sin(t*17+1)>-.2))
AWAKE=dict(toaster=dict(eye=1,mouth=lambda t:.5+.5*osc(t,2.6),M=hop(3.1,.10)),washer=dict(eye=1,look=lambda t:(osc(t,.9),osc(t,.7,1)),M=hop(2.3,.05,1,3)),stove=dict(eye=1,mouth=lambda t:.5+.5*osc(t,1.9,2),M=shiver(1.2)),microwave=dict(eye=1,M=hop(2.7,.05,2,4)),kettle=dict(eye=1,M=lambda t:Matrix.Translation((0,-.25,.35+.10*osc(t,.8)))@Matrix.Rotation(.5*osc(t,.6),4,'Y')))
FRI=dict(eye=1,mouth=lambda t:.55+.25*osc(t,1.3),M=shiver(.8))
def fly(p0,v,t0,spin,seed=0,g=6.):
    def f(t):
        u=t-t0
        if u<0 or u>1.6: return None
        p=V(p0)+V(v)*u-V((0,0,.5*g*u*u)); 
        if p.z<.05: return None
        return Matrix.Translation(p)@Matrix.Rotation(spin*u+seed,4,'X')@Matrix.Rotation(spin*.6*u,4,'Y')
    return f
SLOT=V((-.62,2.02,1.30))
def popped(sx,t0):
    def f(t):
        u=t-t0; y=.05*sx; z=1.10+(0 if u<0 else (.75*u*3.2-4.9*(u*1.25)**2)); 
        if u>0 and z<1.13: z=1.13+.01*abs(math.sin(u*20))*math.exp(-u*5)
        return Matrix.Translation((-.62,2.02+y,z))@Matrix.Rotation(.12*sx*smooth(u*2),4,'Y')
    return f
WARM=(1.,.82,.62); COOL=(.62,.78,1.)
def ball(a,b,t0,t1,h=.4,sw=.25,ph=0):
    """a looping flight from a to b"""
    a,b=V(a),V(b)
    def p(t): u=max(0,min(1,(t-t0)/(t1-t0))); u=u*u*(3-2*u); return a.lerp(b,u)+V((sw*math.sin(u*9+ph)*(1-u),0,h*math.sin(math.pi*u)+sw*.6*math.cos(u*8+ph)*(1-u)*min(1,u*6)))
    return p
def facing(path,to=None):
    def f(t):
        if to is not None: return (V(to)-V(path(t))).normalized()
        d=V(path(t+.05))-V(path(t-.05)); return (d+V((0,-.02,0))).normalized()
    return f
def phone(C,fr,fps):
    from people import prim; from base import mat; import sushi as SU, film
    m=mat('Phone',(.62,.03,.03),.25,Coat_Weight=1.); o=SU.join([prim('box',V((0,0,0)),(.035,.045,.17),m,bevel=.012),prim('cyl',V((0,-.025,.075)),(.055,.055,.035),m,(math.pi/2,0,0),.008),prim('cyl',V((0,-.025,-.075)),(.055,.055,.035),m,(math.pi/2,0,0),.008)],'phone')
    r=C.r['g']
    for f in fr: g=r.grip('Right',(f-1)/fps); film.put(o,f,g)
GM=at(-1.05,.15,12)
def phone_hand(t): return {'Right':dict(at=GM@V((-.125,.0+.004*osc(t,.5),1.33)),dir=GM.to_3x3()@V((.12,-.18,1)),palm=GM.to_3x3()@V((1,.15,0)),grip=62,pole=GM.to_3x3()@V((-.8,.1,-.7))),'Left':dict(at=GM@V((.20,-.10,1.0)),dir=GM.to_3x3()@V((-.9,-.3,.1)),palm=GM.to_3x3()@V((0,1,0)),grip=25,pole=GM.to_3x3()@V((.9,.3,-.4)))}
# ---- the ride
VR=4.3; XB=lambda t:-7.2+VR*t
def rideM(t): return bk(XB(t),.35,0,.7*math.sin(VR*t/.5))
def trailM(t): return Matrix.Translation((0,0,.012*osc(t,3.1)))@bk(XB(t)-2.42,.35,0)
def ride_build(C,fr,fps):
    import gear as G,film,bpy; e,W=G.trailer()
    for dx,y,z,en,col,sz in((-1.2,-5.2,3.4,150,(.85,.90,1.),2.2),(2.8,-3.0,2.6,90,(1.,.74,.45),1.)):
        l=bpy.data.lights.new('Ride','AREA'); l.shape='DISK'; l.size=sz; l.energy=en; l.color=col; o=bpy.data.objects.new('Ride',l); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; o.rotation_euler=(V((-1.4,.35,1.1))-V((dx,y,z))).to_track_quat('-Z','Y').to_euler()
        for f in fr: o.location=(XB((f-1)/fps)+dx,y,z); o.keyframe_insert('location',frame=f)
    for f in fr:
        t=(f-1)/fps; film.put(e,f,trailM(t))
        for w in W: w.rotation_euler=(VR*t/.30,0,0); w.keyframe_insert('rotation_euler',frame=f)
def ride_snake(t):
    x=XB(t)-2.42; y=.35; w=.22*math.sin(t*3.2); u=.18*math.sin(t*3.2-1.2); return [V((x-3.7,y+w*1.7,.10)),V((x-3.62,y+w*1.6,.30)),V((x-3.3,y+w,.42)),V((x-2.7,y+u,.34)),V((x-2.0,y-u,.55)),V((x-1.45,y-.05,.80)),V((x-1.05,y-.12,.98)),V((x-.84,y-.17,1.24)),V((x-.76,y-.18,1.56))],(1,-.25,0)
# ---- pulling the plug
PULL=3.42; SK=V((3.28,1.35,.42)); SF=(.45,-.90)
def plug_snake(t):
    s=.012*math.sin(t*2); k=smooth((t-PULL)/.18); return [V((-.5,-1.4,.10)),V((-.4,-1.3,.27)),V((-.1,-1.05,.30)),V((.4,-.6,.16)),V((1.1,.1,.15)),V((1.9,.75,.15)),V((2.42,1.18,.17)),V((2.60,1.30,.30)),V((2.62-.03*k,1.20+s,.60+.02*k))],(*SF,0)
def plug_at(t):
    k=smooth((t-PULL)/.16) if t>PULL else 0; return SK+V((-.30,-.18,.42))*k
def plugM(t,C=None): k=smooth((t-PULL)/.16); return Matrix.Translation(plug_at(t))@Matrix.Rotation(-.9*k,4,'Y')@Matrix.Rotation(-.5*k,4,'Z')
def plug_hands(t0,on=0.):
    def f(t):
        k=max(on,smooth((t-t0)/.5)); p=plug_at(t)+V((-.075,0,0)); d=V((.75,.10,-.45)).normalized(); n=V((.45,.15,-.8)); n=(n-d*n.dot(d)).normalized(); return {'Left':dict(at=p-d*.085-n*.035,w=k,dir=d,palm=n,grip=60*k+10,pole=(-.3,-.6,-.6))}
    return f
# ---- the shoes dance
def dance(t0):
    def f(t,d,s):
        k=smooth((t-t0)/.25)
        if k<=0: return d
        F={}; b=2*math.pi*2.1*(t-t0)
        for S,sx in(('Left',1),('Right',-1)):
            ph=b+(0 if sx>0 else math.pi); lift=max(0,math.sin(ph)); q=V((sx*(.27+.10*math.sin(b*.5+sx)),s.y+.40+.10*math.cos(ph*.5),.01+.22*lift)); a=d['feet'][S]; F[S]=(V(a[0]).lerp(q,k),a[1]*(1-k)+(-26*lift+22*max(0,math.sin(ph*2)))*k,a[2]*(1-k)+(14+16*math.sin(b*.5))*k)
        return dict(d,hips=(0,s.y+.10,s.z+.045-.075*k),feet=F,pelvis=(0,8*math.sin(b*.5)*k,0),knee=.34+.15*k*math.sin(b))
    return f
DGO=1.25
def shoe_glow(C,fr,fps):
    import bpy,base
    for S in('Left','Right'):
        l=bpy.data.lights.new('SG','POINT'); l.color=(.25,.85,1.); l.shadow_soft_size=.06; o=base.link(bpy.data.objects.new('SG',l)); r=C.r['l']
        for f in fr: t=(f-1)/fps; p=r.point(S+'Foot',r.head[S+'ToeBase'],t); o.location=p+V((0,0,.14)); o.keyframe_insert('location',frame=f); l.energy=3.*smooth((t-DGO+.1)/.2)*(.8+.2*math.sin(t*23)); l.keyframe_insert('energy',frame=f)
GB=lambda path,size,**k:dict(path=path,size=size,face=k.pop('face',None) or facing(path),**k)
BAGC=V((-.05,-.60,1.30))
def suck(a,t0,t1,s,h=.5,ph=0,**k): p=ball(a,BAGC,t0,t1,h,.35,ph); return dict(path=p,size=lambda t:s*(1-.93*smooth((t-t0-(t1-t0)*.55)/((t1-t0)*.45)))*(t<t1),face=facing(p,(.2,1.6,1.4)),mouth=lambda t:1.,**k)
CLO=lambda t:at(-.05,-1.0,180)
SHOTS=[
 dict(id='S01',s=3.4,title='Crusty',size='Close-up',text='Night. A quiet kitchen. The toast pops. Then the toaster opens its eyes.',vo=[('a1',.35)],board=[2.5],lamp=lambda t:.10,haunt=lambda t:.55*smooth((t-1.0)/.5),exposure=.7,
  things=dict(toaster=dict(eye=ramp(1.05,1.30),look=lambda t:(.7*smooth((t-1.35)/.1)*(1-smooth((t-1.6)/.1)),-.2),voice='a1',M=lambda t:Matrix.Translation((0,0,.03*max(0,math.sin((t-.6)*16))*(.6<t<.8))))),toast=[popped(-1,.6),popped(1,.6)],
  cam=dict(at=[[0,(-.30,.55,1.28)],[3.4,(-.46,.98,1.18)]],look=[[0,(-.62,2.,1.12)],[3.4,(-.62,2.,1.09)]],lens=42,fstop=4)),
 dict(id='S02',s=5.0,title='Making the call',size='Medium close-up',text='Granny is on the phone about it. Behind her, the toaster has a few more words.',vo=[('g1',.1)],board=[2.6],lamp=lambda t:.75,haunt=lambda t:.15,
  granny=dict(M=GM,hands=phone_hand,look=((-.3,-1.8,1.42),.5),head=lambda t:(0,2+3*osc(t,.35),3*osc(t,.22)),face=dict(frown=[[0,.2],[1.6,.9]],shock=[[2.8,0],[3.5,.6]]),blinks=[.8,2.5,4.2]),build=phone,
  things=dict(toaster=dict(eye=ramp(1.5,1.7),mouth=lambda t:max(0,osc(t,3))*(t>3.2),look=(-.6,.1),M=lambda t:Matrix.Translation((0,0,.03*abs(osc(t,1.5))*(t>3.2))))),
  cam=dict(at=[[0,(-.62,-1.42,1.47)],[5,(-.66,-1.30,1.47)]],look=(-.86,.2,1.36),lens=44,focus='g',fstop=5.6)),
 dict(id='S03',s=4.4,title='Ghost Toasters',size='Tracking wide',text='Here they come. One tandem, one trailer, one siren. The tail brings its own shoe.',board=[2.2],set='street',exposure=.45,
  pig=dict(M=rideM,ang=lambda t:VR*t/.5,dist=lambda t:VR*t,parked=False,lean=16,bounce=lambda t:.008*math.sin(4*VR*t),power=lambda t:.5,face=dict(smile=[[0,.8]]),look=(lambda t:V((XB(t)+4,-2.5,1.5)),.4)),
  chef=dict(M=lambda t:trailM(t)@at(0,.27,0,.42),carry='wand',spread=.17,raise_=1,aim=lambda t:V((XB(t)+.9,-1.3,3.3)),look=(lambda t:V((XB(t)+3,-3.5,1.7)),.5)),clown=dict(M=lambda t:trailM(t)@at(0,-.22,0,.42),carry='bag',sit=True,bagat=(.10,-.24,.52),chew=[[0,1]],look=(lambda t:V((XB(t)-.5,-5,1.6)),.6)),
  snake=dict(path=ride_snake,carry=None,toe=lambda t:90+18*math.cos(t*3.2),hands=None,look=(lambda t:V((XB(t),-3.5,1.7)),.5),face=dict(smile=[[0,.7]])),build=ride_build,
  cam=dict(at=lambda t:(XB(t)-1.5+.25*t,-6.3,1.05),look=lambda t:(XB(t)-2.05+.12*t,.35,1.18),lens=30,focus='look',fstop=8)),
 dict(id='S04',s=4.7,title='Nice shoes',size='Low tracking insert',text='Four red ones, two brown ones, two enormous ones. And one.',vo=[('p1',.1),('m1',2.45)],board=[.6,3.6],front=True,
  pig=dict(M=ROWB,down=True),chef=dict(M=at(.05,-1.95,168)),clown=dict(M=at(.80,-1.95,180),carry='bag',spread=.17),
  snake=dict(path=lambda t:(lambda P,F:([P[0]+V((.10,-.05,.42))*(1-smooth((t-2.1)/.35)),P[1]+V((.08,-.05,.36))*(1-smooth((t-2.1)/.35)),P[2]+V((0,0,.16))*(1-smooth((t-2.1)/.35))]+P[3:],F))(*snake(2.05,-2.1,(-.2,1),(1.45,-1.55),wind=((1.75,-2.75),))(t)),toe=200,tilt=lambda t:-24*(1-smooth((t-2.2)/.3))-10*max(0,osc(t,1.6))*(t>3.2)),
  fill=[(.2,.2,1.2,.1,-2,.1,1.4,26,WARM)],cam=dict(at=[[0,(-2.75,-1.30,.24)],[1.1,(-2.60,-1.22,.24)],[2.5,(1.22,-.48,.20)],[4.7,(1.32,-.52,.20)]],look=[[0,(-1.72,-2.55,.22)],[1.1,(-1.62,-2.50,.22)],[2.5,(1.22,-1.9,.17)],[4.7,(1.36,-1.9,.19)]],lens=30,fstop=6.3)),
 dict(id='S05',s=6.3,title='The professionals',size='Wide',text='The whole team, in the doorway. Granny has a question. They look at each other.',vo=[('s1',.1),('g2',3.1)],board=[1.4,6.0],front=True,
  pig=dict(M=ROWB,down=True,face=dict(smile=[[0,.8],[5.2,.7],[5.6,.1]]),look=(lambda t:V((.1,1.4,1.4)).lerp(V((.05,-1.9,1.6)),smooth((t-5.2)/.3)),.85),blinks=[1.2,3.3,5.8]),
  chef=dict(M=at(.05,-1.95,180),look=(lambda t:V((.0,1.4,1.45)).lerp(V((.8,-2.0,1.6)),smooth((t-5.35)/.3)),.85),blinks=[2.2,4.4]),clown=dict(M=at(.80,-1.95,184),carry='bag',eat=lambda t:pulse(t,1.5) if t<4.6 else 0,chew=[[0,1],[4.6,1],[4.9,.0]],spread=.17,look=(lambda t:V((.1,1.4,1.4)).lerp(V((1.6,-2.,1.6)),smooth((t-5.2)/.3)),.85),blinks=[.8,2.9,5.6]),
  snake=dict(path=snake(1.75,-2.25,(-.25,1),(1.45,-1.45),wind=((2.3,-2.95),(2.45,-1.95))),toe=190,look=(lambda t:V((.1,1.4,1.4)).lerp(V((-1.2,-1.8,1.5)),smooth((t-5.1)/.3)),.85),face=dict(smile=[[0,.5]])),
  fill=[(.2,1.0,2.3,.1,-2,1.2,1.4,45,WARM)],cam=dict(at=[[0,(.12,1.45,1.18)],[6.3,(.12,1.15,1.22)]],look=(.10,-2.2,.93),lens=28,focus='s',fstop=8)),
 dict(id='S06',s=3.6,title='Looks normal to me',size='Medium',text='The clown has checked. Behind them, one by one, the eyes open.',vo=[('c1',.05)],board=[.9,3.2],lamp=lambda t:1. if t<2.0 else fl(t,.8),haunt=lambda t:.7*smooth((t-2.0)/.8),
  clown=dict(M=at(-.30,-1.35,8),carry='bag',chew=[[0,.6],[.3,0],[2.1,0],[2.3,1]],eat=lambda t:smooth((t-2.1)/.4)*(1-smooth((t-2.9)/.3)),look=((-.2,-3.4,1.6),.6),blinks=[.4,2.4]),chef=dict(M=at(.75,-.55,190),look=((1.6,2,1.3),.6),blinks=[1]),
  things=dict(washer=dict(eye=ramp(1.75,1.9)),microwave=dict(eye=ramp(2.05,2.2),look=(.5,-.3)),toaster=dict(eye=ramp(1.5,1.65),look=(.3,-.2)),stove=dict(eye=ramp(2.3,2.45),look=(-.4,0)),kettle=dict(eye=ramp(2.5,2.65),look=(-.6,0)),fridge=dict(eye=ramp(2.8,3.05),look=(-.6,-.4))),
  fill=[(-.9,-3.0,1.9,-.3,-1.3,1.5,.8,16,WARM)],cam=dict(at=[[0,(-.02,-3.15,1.52)],[3.6,(.06,-3.25,1.52)]],look=[[0,(-.10,0,1.32)],[3.6,(.10,0,1.30)]],lens=27,focus='c',fstop=8)),
 dict(id='S07',s=4.3,title='Who left my door open?',size='Low wide',text='The fridge has had it up to here.',vo=[('a2',.2)],board=[2.95],lamp=lambda t:fl(t,.45),haunt=lambda t:1.,things={**AWAKE,'fridge':dict(eye=1,voice='a2',look=lambda t:(-.3+.3*osc(t,.4),-.6),M=lambda t:Matrix.Rotation(math.radians(5)*smooth((t-.2)/.5),4,'X')@shiver(1.1)(t))},
  cam=dict(at=[[0,(1.45,-.75,.80)],[4.3,(1.62,-.25,.78)]],look=[[0,(1.85,2.,1.30)],[4.3,(1.95,2.,1.36)]],lens=27,fstop=6.3,shake=[[.3,0],[.6,.008],[3.4,.012],[3.9,.002]])),
 dict(id='S08',s=3.3,title='Breakfast is served',size='Wide',text='Everything goes off at once. Incoming toast.',board=[1.3],lamp=lambda t:fl(t,.6),haunt=lambda t:1.,things={**AWAKE,'fridge':FRI},cup=lambda t,i:max(0,osc(t,1.5+.23*i,i*1.3)),
  toast=[fly(SLOT,(vx,vy,vz),t0,sp,i) for i,(vx,vy,vz,t0,sp) in enumerate(((.3,-3.8,2.3,.15,9),(-.5,-3.5,2.6,.5,-11),(1.1,-3.6,2.1,.85,8),(.0,-4.3,2.3,1.2,12),(-1.0,-3.3,2.5,1.5,-9),(.7,-3.9,2.5,1.85,10),(.15,-4.2,2.2,2.2,-12),(-.4,-3.7,2.6,2.5,9)))],
  chef=dict(M=lambda t:BAT['chef']@at(.10*osc(t,.5),0,0),lean=lambda t:6+16*max(0,osc(t,.9)),look=(FR,.7)),clown=dict(M=lambda t:BAT['clown']@at(.08*osc(t,.6,1),0,0),carry='bag',lean=lambda t:4+18*max(0,osc(t,.8,2)),look=((-.6,2,1.2),.8)),
  snake=dict(path=lambda t:(lambda P,F:(P[:-2]+[P[-2]+V((.12*osc(t,.8),0,-.05)),P[-1]+V((.24*osc(t,.8),0,-.12*abs(osc(t,.8))))],F))(*snake(1.35,-.75,(.15,1),(.15,-1.75),wind=((.75,-1.75),(1.5,-1.65)))(t)),toe=180,look=(FR,.6)),
  cam=dict(at=[[0,(-.15,-3.25,1.62)],[3.3,(.05,-3.05,1.58)]],look=(.12,1.2,1.12),lens=24,fstop=8,shake=[[0,.006],[3.3,.010]])),
 dict(id='S09',s=3.3,title='Pig. Pedal.',size='Medium',text='The packs run on pig power.',vo=[('s2',.15)],board=[.6,2.9],front=True,lamp=lambda t:fl(t,.8),haunt=lambda t:.6,
  chef=dict(M=at(.45,-.75,176),raise_=0,look=(lambda t:V((1.,1.8,1.4)),.6),blinks=[.8],face=dict(frown=[[0,.7]])),pig=dict(M=BATB,ang=lambda t:2.3+(lambda u:0 if u<0 else 7*u*u if u<1.1 else 8.5+15.4*(u-1.1))(t-1.75),power=ramp(2.0,2.8),lean=lambda t:12+10*smooth((t-1.8)/.4),bounce=lambda t:.010*osc(t,3)*(t>2.2),look=(lambda t:V((.4,-.4,1.5)),lambda t:.8*(1-smooth((t-1.9)/.3))),face=dict(shock=[[1.2,0],[1.5,.9],[2.1,.2]],strain=[[1.9,0],[2.3,.8]]),blinks=[1.45]),
  toast=[fly((-1.2,1.6,1.7),(.9,-3.4,1.2),.35,9),fly((.9,1.7,1.7),(-.6,-3.6,1.1),1.5,-9,1)],fill=[(.9,1.2,2.1,.3,-1.,1.4,.9,20,WARM)],
  cam=dict(at=[[0,(.12,1.35,1.42)],[3.3,(-.02,1.25,1.42)]],look=[[0,(.12,-1.2,1.28)],[1.6,(.10,-1.2,1.26)],[2.3,(-.20,-1.6,1.12)]],lens=30,focus='s',fstop=8)),
 dict(id='S10',s=3.6,title='Fire',size='Wide',text='Three beams, one fridge.',board=[2.1],front=True,lamp=lambda t:fl(t,.4),haunt=lambda t:.8,things={**AWAKE,'fridge':dict(FRI,mouth=lambda t:.5+.45*smooth((t-.8)/.3)*(.8+.2*osc(t,5)))},cup=lambda t,i:.5*max(0,osc(t,1.5+.23*i,i*1.3)),
  chef=dict(M=BAT['chef'],raise_=1,aim=FR+V((-.2,0,.45)),look=(FR,.6),lean=6),clown=dict(M=BAT['clown'],raise_=1,carry='gunbag',aim=FR+V((-.35,0,-.25)),look=(FR,.6),lean=4),snake=dict(path=snake(1.42,-.10,(.25,1),(1.35,-1.75),wind=((2.0,-1.75),(1.75,-1.05))),toe=180,raise_=1,aim=FR+V((.2,0,.1)),look=(FR,.6)),
  pig=dict(M=BATB,ang=lambda t:15.4*t,power=lambda t:1.,lean=22,bounce=lambda t:.010*osc(t,3),face=dict(strain=[[0,.8]])),
  cam=dict(at=[[0,(-3.2,.35,1.62)],[3.6,(-2.95,.55,1.58)]],look=(.95,-.10,1.02),lens=22,fstop=8,shake=[[0,.002],[.5,.010],[3.6,.012]])),
 dict(id='S11',s=2.95,title='Not running shoes',size='Medium wide',text='All four of them.',vo=[('p3',-.95)],board=[1.6],front=True,lamp=lambda t:fl(t,.7),haunt=lambda t:.5,
  pig=dict(M=BATB,ang=lambda t:18*t,power=lambda t:.8+.2*osc(t,4),lean=lambda t:24+2*osc(t,3),bounce=lambda t:.014*osc(t,3),head=lambda t:(0,3*osc(t,3),5*osc(t,1.5)),look=((.6,1.5,1.4),.7),face=dict(strain=[[0,.9]],tired=[[0,.5]]),blinks=[1.5]),
  fill=[(-.2,.2,1.8,-.5,-2.4,1.,1.2,22,(1.,.55,.42))],cam=dict(at=[[0,(.05,.40,.78)],[2.95,(-.05,.20,.78)]],look=(-.50,-2.45,.92),lens=30,focus='p',fstop=8,shake=[[0,.004],[2.9,.006]])),
 dict(id='S12',s=5.5,title='Frost-free',size='Low wide',text='The beams sputter out. The fridge is very proud of itself.',vo=[('a3',-.45)],board=[.4,4.9],lamp=lambda t:fl(t,.35),haunt=lambda t:1.,things={**AWAKE,'fridge':dict(eye=1,voice='a3',look=lambda t:(-.4+.4*osc(t,.3),-.6),M=lambda t:Matrix.Rotation(math.radians(6)*smooth((t-1.2)/.4)-math.radians(5)*smooth((t-3.0)/.4),4,'X')@shiver(1.)(t)@Matrix.Translation((0,0,.05*abs(osc(t,2.4))*(t<1.1))))},
  build=lambda C,fr,fps:loose_beams(fr,fps),cam=dict(at=[[0,(1.05,-1.05,.95)],[5.5,(1.45,-.35,.80)]],look=[[0,(1.72,2.,1.22)],[5.5,(1.92,2.,1.36)]],lens=27,fstop=6.3,shake=[[0,.012],[1.2,.004],[2.9,.010],[5.4,.006]])),
 dict(id='S13',s=2.95,title="It's plugged in",size='Medium wide',text='Meanwhile, the long guy has gone round the side.',vo=[('m3',.1)],board=[1.7],lamp=lambda t:fl(t,.6),haunt=lambda t:.8,things={**AWAKE,'fridge':FRI},
  snake=dict(path=plug_snake,carry=None,hands=plug_hands(9),toe=150,look=(lambda t:V((3.2,.75,.95)).lerp(V((1.6,-1.6,1.25)),1-smooth((t-1.2)/.3)+smooth((t-2.45)/.3)),.55),face=dict(smirk=[[1.4,0],[1.9,.6]]),blinks=[1.3,2.5]),
  fill=[(1.7,-.9,1.5,2.8,1.2,.8,.8,22,WARM)],cam=dict(at=[[0,(1.75,-1.30,1.05)],[2.95,(1.85,-1.10,1.02)]],look=(2.75,1.3,.72),lens=33,focus='m',fstop=6.3)),
 dict(id='S14',s=4.6,title='Everything gets pulled',size='Medium close-up',text='If anybody knows about this, he does.',vo=[('m4',.1)],board=[1.4,3.95],lamp=lambda t:fl(t,.6) if t<PULL+.05 else .25,haunt=lambda t:.8*(1-smooth((t-PULL)/.5)),things={'fridge':dict(eye=lambda t:1. if t<PULL+.1 else .5,mouth=lambda t:.5+.2*osc(t,1.3) if t<PULL else .7,M=shiver(.8))},plug=plugM,
  snake=dict(path=plug_snake,carry=None,hands=plug_hands(.9),toe=150,look=(lambda t:V((3.1,.45,.98)).lerp(V((1.7,-1.5,1.2)),1-smooth((t-1.6)/.3)+smooth((t-3.75)/.25)),.85),head=lambda t:(0,0,6*smooth((t-2.0)/.3)),face=dict(smirk=[[0,.5],[3.4,.4],[3.9,1.]],shock=[[2.0,0],[2.3,.4],[3.2,.1]]),blinks=[.7,2.6,4.1]),build=lambda C,fr,fps:sparks(SK+V((-.03,0,0)),PULL+.03,fr,fps),
  fill=[(1.9,-.7,1.5,2.8,1.2,.8,.8,22,WARM)],cam=dict(at=[[0,(1.98,-.62,1.0)],[4.6,(2.08,-.48,.98)]],look=(2.83,1.25,.80),lens=36,focus='m',fstop=6.3,shake=[[PULL,0],[PULL+.05,.012],[PULL+.5,0]])),
 dict(id='S15',s=4.2,title='My leftovers',size='Wide',text='The power goes. The ghosts have nowhere left to live.',vo=[('a4',.1)],board=[3.4],lamp=lambda t:.35+.35*smooth((t-3)/.8),haunt=lambda t:1-smooth((t-.4)/2.4),
  things={'fridge':dict(eye=lambda t:1-smooth((t-.6)/2.2),voice='a4',ang=lambda t:1-1.6*smooth((t-.3)/.8),look=(-.1,-.7),mouth=lambda t:.55*smooth((t-1.9)/.3)*(1-smooth((t-3.4)/.4))),'toaster':dict(eye=lambda t:1-smooth((t-1.0)/.4)),'stove':dict(eye=lambda t:1-smooth((t-1.3)/.4)),'washer':dict(eye=lambda t:1-smooth((t-.8)/.4)),'microwave':dict(eye=lambda t:1-smooth((t-1.1)/.4)),'kettle':dict(eye=lambda t:1-smooth((t-1.5)/.4))},
  ghosts=[dict(path=lambda t:(2.0-.35*smooth((t-2.4)/1.5),1.55-.5*smooth((t-1.9)/1.2),1.15+.95*smooth((t-2.0)/1.4)+.04*osc(t,.6)),size=lambda t:.95*smooth((t-1.9)/.9),face=lambda t:(-.35,-1,-.1),mouth=lambda t:.5+.5*smooth((t-2.6)/.4)),dict(path=lambda t:(.66,1.85-.4*smooth((t-1.5)/1),.9+.85*smooth((t-1.5)/1.3)+.04*osc(t,.7,1)),size=lambda t:.55*smooth((t-1.4)/.7),face=lambda t:(.1,-1,-.1),col=(1.,.55,.20)),dict(path=lambda t:(-.62,1.95-.35*smooth((t-1.2)/1),1.15+.70*smooth((t-1.2)/1.2)+.04*osc(t,.8,2)),size=lambda t:.42*smooth((t-1.1)/.6),face=lambda t:(.15,-1,-.1),col=(1.,.85,.30))],
  cam=dict(at=[[0,(.55,-2.35,1.35)],[4.2,(.55,-2.15,1.40)]],look=(.78,1.8,1.24),lens=25,fstop=8)),
 dict(id='S16',s=3.1,title='Get in the bag',size='Medium wide',text='The trap is an empty Cheetos bag. It is all they had.',vo=[('c2',.35)],board=[1.35],front=True,lamp=lambda t:.8,haunt=lambda t:.3*(t<2.4),
  clown=dict(M=CLO(0),carry='bag',bagat=(0.,-.42,1.06),bagscale=lambda t:1.55+.12*sum(math.exp(-((t-a)/.09)**2) for a in(1.45,1.95,2.45)),hands=None,face=dict(shock=[[0,.6]],smile=[[1.5,0],[2.7,1]]),look=(lambda t:V((.2,1.5,1.9)).lerp(BAGC,smooth((t-1.6)/.4)),.7),lean=lambda t:-4*osc(t,2)*(t<2.5),spread=.2),
  pig=dict(M=bk(-1.35,-2.55,8),down=True,look=((.0,-.8,1.7),.9),face=dict(shock=[[0,.8]])),chef=dict(M=at(1.05,-1.55,165),look=((.0,-.9,1.6),.9)),
  ghosts=[suck((1.25,-.1,1.5),-.3,2.45,.50,.25,0),suck((-1.35,-.2,1.95),-.4,1.95,.38,.2,2,col=(1.,.55,.20)),suck((-.75,.2,.95),-.6,1.45,.30,.35,4,col=(1.,.85,.30))],
  fill=[(.6,1.0,2.1,0,-1.,1.5,1.,18,WARM)],cam=dict(at=[[0,(.10,1.55,1.30)],[3.1,(.02,1.05,1.36)]],look=(-.02,-1.2,1.36),lens=30,focus='c',fstop=8)),
 dict(id='S17',s=4.9,title='Nobody open the bag',size='Medium wide',text='A solemn moment. Then, a crunch.',vo=[('s3',.1)],board=[2.0,4.6],front=True,
  chef=dict(M=at(-.10,-1.35,178),look=(lambda t:V((.0,1.2,1.5)).lerp(V((.75,-1.35,1.55)),smooth((t-4.25)/.3)),.9),face=dict(frown=[[0,.4]]),blinks=[1.2,2.6,4.2]),
  clown=dict(M=at(.75,-1.40,186),carry='bag',eat=lambda t:smooth((t-3.2)/.7)*(1-smooth((t-4.15)/.3)) if t>3.2 else 0,chew=[[4.0,0],[4.1,1]],look=(lambda t:V((.2,1.2,1.5)),.7),face=dict(smile=[[0,.4]]),blinks=[.9,3.]),
  granny=dict(M=at(-.98,-1.25,160),look=(lambda t:V((-.1,-1.2,1.5)).lerp(V((.75,-1.3,1.5)),smooth((t-4.3)/.3)),.85),face=dict(smile=[[0,.6],[4.2,.5],[4.5,0]],shock=[[4.3,0],[4.6,.7]]),blinks=[1.6,3.8]),
  pig=dict(M=bk(-1.02,-2.65,0),down=True,look=(lambda t:V((.0,1.,1.5)).lerp(V((.8,-1.3,1.5)),smooth((t-4.35)/.3)),.9),face=dict(smile=[[0,.7]])),
  fill=[(.4,1.0,2.2,0,-1.4,1.4,1.2,34,WARM)],cam=dict(at=[[0,(-.05,1.15,1.42)],[4.9,(-.02,.85,1.42)]],look=(-.08,-1.4,1.33),lens=33,focus='s',fstop=8)),
 dict(id='S18',s=3.9,title='Tastes like toast',size='Close-up',text='They opened the bag.',vo=[('c3',.2)],board=[1.7,3.6],front=True,
  clown=dict(M=at(.75,-1.40,186),carry='bag',chew=[[0,1],[.2,.6],[.35,0]],look=(lambda t:V((.55,.6,1.6)).lerp(V((.5,.5,2.1)),smooth((t-.4)/.3)*(1-smooth((t-1.1)/.3))),.8),head=lambda t:(0,-10*smooth((t-3.0)/.2),0),face=dict(shock=[[2.6,0],[3.0,1.1]],aa=[[2.95,0],[3.1,.9],[3.8,.7]],smile=[[1.2,0],[1.9,.5],[2.6,.1]]),blinks=[.5,1.6,2.75]),
  build=lambda C,fr,fps:belly_glow(C,fr,fps),ghosts=[dict(path=lambda t:V((.72,-1.62+.28,1.56)).lerp(V((.05,-.75,1.86)),smooth((t-3.0)/.95)) if t>3.0 else V((.72,-1.34,1.56)),size=lambda t:.27*smooth((t-3.05)/.6),face=lambda t:(-.35,1,.05),lag=.30,tail=(.35,-.85,-.35),mouth=lambda t:.8)],
  fill=[(.2,.3,2.1,.75,-1.4,1.5,.9,20,WARM)],cam=dict(at=[[0,(.50,.05,1.60)],[2.8,(.53,-.12,1.60)],[3.2,(.48,.12,1.62)]],look=(.70,-1.4,1.50),lens=44,focus='c',fstop=5.6)),
 dict(id='S19',s=5.6,title='Not the good shoes',size='Wide',text='The ghost picks a new home. Two of the four shoes start to dance.',vo=[('p4',1.55)],board=[.75,3.3],front=True,
  pig=dict(M=lambda t:bk(-.15,-2.2,0,1.4*osc(t,2.1)*(t>DGO)),down=True,dance=dance(DGO),power=lambda t:0.,look=(lambda t:V((-.5,.2,1.6)).lerp(V((-.75,-1.6,.15)),smooth((t-1.35)/.3)),.9),lean=lambda t:12+3*osc(t,2.1)*(t>DGO),face=dict(shock=[[.1,0],[.4,1.]],sad=[[1.8,0],[2.4,.8]]),blinks=[1.4,3.6]),
  chef=dict(M=at(-1.75,-1.75,140),look=(lambda t:V((-.6,-1.9,.5)),.85),face=dict(shock=[[1.2,0],[1.6,.6]])),clown=dict(M=at(1.45,-1.85,205),carry='bag',eat=lambda t:pulse(t+.9,1.6)*(t>2.2),chew=[[2.6,0],[2.8,1]],look=(lambda t:V((-.4,-1.9,.6)),.85),face=dict(shock=[[0,.8],[2.5,.3]])),
  ghosts=[dict(path=(lambda q:lambda t:q(t))(ball((1.6,.5,1.95),(-.62,-2.15,.12),-.1,1.25,.25,.25,1)),size=lambda t:.46*(1-.95*smooth((t-.75)/.5))*(t<1.27),face=facing(ball((1.6,.5,1.95),(-.62,-2.15,.12),-.1,1.25,.25,.25,1)),mouth=lambda t:.9)],build=shoe_glow,
  fill=[(.0,1.0,2.0,-.2,-2.2,.7,1.4,34,WARM)],cam=dict(at=[[0,(-.10,1.15,1.05)],[1.6,(-.15,.95,.92)],[5.6,(-.22,.50,.86)]],look=[[0,(-.10,-2.2,.98)],[1.6,(-.16,-2.2,.82)],[5.6,(-.22,-2.2,.76)]],lens=29,focus='p',fstop=9)),
]
def loose_beams(fr,fps):
    import gear as G
    for k,a,b in(('s',(.3,-1.4,1.35),(-.15,0,.42)),('c',(-.75,-1.3,1.25),(-.35,0,-.25)),('m',(1.9,-1.6,1.45),(.2,0,.15))): G.beam(lambda t,a=a:V(a),lambda t,b=b:FR+V(b),(lambda t,k=k:1. if t<.55 else (.6*max(0,math.sin(t*40+ord(k)))) if t<1.05+.1*(ord(k)%3) else 0.),k,fr,fps,ord(k)%7)
def sparks(p,t0,fr,fps,n=34):
    import bpy,random,film; from gear import glow; from people import prim
    r=random.Random(3); m=glow('SparkM',(1.,.75,.3),22.); me=prim('sph',V((0,0,0)),(.012,.012,.012),m,bevel=0,seg=8).data; l=bpy.data.lights.new('SP','POINT'); l.color=(.7,.85,1.); lo=bpy.data.objects.new('SP',l); bpy.context.scene.collection.objects.link(lo); lo.location=p+V((-.15,0,.05))
    for f in fr: t=(f-1)/fps-t0; l.energy=60*math.exp(-max(0,t)*9)*(t>=0); l.keyframe_insert('energy',frame=f)
    for i in range(n):
        o=bpy.data.objects.new('sp',me); bpy.context.scene.collection.objects.link(o); v=V((-r.uniform(.3,2.6),r.gauss(0,1.1),r.uniform(-.3,2.4))); L=r.uniform(.3,.8)
        for f in fr: t=(f-1)/fps-t0; q=p+v*max(0,t)-V((0,0,4.9*max(0,t)**2)); q.z=max(q.z,.01); film.put(o,f,Matrix.Translation(q),(1-t/L) if 0<=t<L else 0)
def belly_glow(C,fr,fps):
    import bpy,base
    l=bpy.data.lights.new('BG','POINT'); l.color=(.25,.85,1.); l.shadow_soft_size=.12; o=base.link(bpy.data.objects.new('BG',l)); o.location=(.72,-1.72+.42,1.40)
    for f in fr: t=(f-1)/fps; l.energy=22*smooth((t-1.5)/1.2)*(.7+.3*math.sin(t*19)); l.keyframe_insert('energy',frame=f)
for s in SHOTS:
    for k in('chef','clown','snake'):
        if k in s and 'raise_' in s[k]:
            s[k]['raise']=s[k].pop('raise_')
            if s[k].get('aim') is not None and s['id']!='S03': s[k]['beam']=(lambda d:lambda t:smooth((t-.45-d)/.10))({'chef':0,'clown':.18,'snake':.33}[k])
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
