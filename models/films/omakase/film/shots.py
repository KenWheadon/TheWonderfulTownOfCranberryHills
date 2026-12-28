"""OMAKASE, 15 seconds, 24 pictures a second. What happens in each shot, and where the camera is. Metres and seconds.
The door is at +Y, the counter at -Y. yaw 0 faces -Y (towards the counter), 180 faces the door."""
import math, random
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from actor import blade_hand
V=Vector
# ------------------------------------------------ holding things
def rifle(a,t,aim,low=0.,back=0.):
    """carbine at the right shoulder, pointing at aim(t); low = degrees below the target"""
    G,P=a.solve(t); W=a.world(); sh=W@(P['RightArm'].lerp(P['Neck'],.30)); R=(W.to_3x3()@G['Spine2']); f=(R@V((0,-1,0))); d=(V(aim)-sh).normalized(); d=d.lerp(f,.15).normalized()
    if low: d=Matrix.Rotation(math.radians(low),3,d.cross(V((0,0,1))).normalized()).inverted()@d
    y=-d; x=y.cross(V((0,0,1))).normalized(); z=x.cross(y); m=Matrix((x,y,z)).transposed(); butt=sh+f*.07+V((0,0,.0)); m4=m.to_4x4(); m4.translation=butt-m@V((0,.232,.045)); return m4
def hold_rifle(aim,low=lambda t:0.,w=lambda t:1.):
    def h(t,a):
        M=rifle(a,t,aim(t) if callable(aim) else aim,low(t)); R=M.to_3x3(); q=w(t)
        return {'Right':dict(at=M@V((-.028,.085,-.018)),w=q,dir=R@V((.12,-1,-.10)),palm=R@V((1,.1,0)),pole=R@V((-.75,.25,-.75)),grip=48),
                'Left':dict(at=M@V((.030,-.215,.004)),w=q,dir=R@V((-.25,-1,.22)),palm=R@V((-.35,.1,1)),pole=R@V((.55,.15,-1)),grip=40)}
    return h
def seal(k,clip,at,yaw,aim=(0,-3.2,1.3),low=0.,**q):
    lowf=low if callable(low) else (lambda t:low); wf=q.pop('hold',lambda t:1.); d=dict(k=k,clip=clip,at=at,yaw=yaw,aim=aim,low=lowf,hands=hold_rifle(aim,lowf,wf)); d.update(q); return d
def hop(t0,rate=2.2,h=.10): return lambda t: h*abs(math.sin((t-t0)*rate*math.pi)) if t>t0 else 0
CH=(0,-3.42)
def slow(*k): return [list(x) for x in k]
# ------------------------------------------------ chef hands
def chop(at,rate=7.,lift=.045):
    def h(t,a):
        z=lift*abs(math.sin(math.pi*t*rate))**.8; x=.03*math.sin(t*1.9); p=V(at); roc=.9*z/lift*.16
        return {'Right':blade_hand(p+V((.075+x*.3,-.165,.020+z)),(-.22,1,-.10+roc),(0,-.1,-1),pole=(.8,-.35,-.6)),'Left':dict(at=p+V((-.125,-.070,.068)),dir=(.62,.70,-.42),palm=(.2,-.15,-1),pole=(-.8,-.45,-.5),grip=42)}
    return h
def lift_knife(t,a):
    u=smooth((t-.45)/.40); B=V((-.22,1,-.1)).lerp(V((-.42,.06,.90)),u); E=V((0,-.1,-1)).lerp(V((-.5,.85,-.2)),u)
    return {'Right':blade_hand(V((.09,-3.10,1.13)).lerp(V((.215,-3.27,1.33)),u),B,E,pole=(.8,-.3,-.7)),'Left':dict(at=(-.20,-3.20,1.13),dir=(.4,.85,-.25),palm=(0,-.1,-1),pole=(-.8,-.4,-.6),grip=25)}
# ------------------------------------------------ the squad's places: number 1 to 8 (k = 0 to 7). They keep them until they are fed.
FORM=[(0,1.15),(-1.35,1.45),(1.35,1.55),(-.72,2.45),(.78,2.55),(-2.15,2.75),(2.2,2.85),(.05,3.45)]
POSE=[('77_03',2.6),('139_05',.5),('77_03',3.6),('77_03',5.),('139_05',1.2),('77_03',4.2),('77_03',6.),('139_05',2.)]
LINE=[(-.38,.55),(-1.36,.65),(.58,.6),(-.78,1.45),(.80,1.5),(-1.52,1.35),(1.50,1.4),(.02,1.75)]   # the firing line
def man(k,aim,**q): c,t0=POSE[k]; d=dict(t0=t0,time=.5); d.update(q); return seal(k,d.pop('clip',c),d.pop('at',FORM[k]),d.pop('yaw',math.degrees(math.atan2(-FORM[k][0],FORM[k][1]+3))*-.6),aim=aim,**d)
QI=Quaternion()
def key3(K,t):
    """smooth path through [time,(x,y,z)] points"""
    return V(curve([[a,p] for a,p in K],t))
def parry(t,a):
    """a wild figure of eight in front of the body"""
    w=2*math.pi*3.1*t; W=a.world(); R=W.to_3x3(); c=a.chest(t)[0] if False else W@V((0,-.02,a.head['Spine2'].z)); O=c+R@V((-.16+.27*math.sin(w),-.46,.02+.24*math.sin(2*w))); B=R@V((-.75*math.cos(w),-.55,.75*math.cos(2*w)+.25)); E=R@V((-math.cos(w),-.2,-.8*math.cos(2*w)))
    return {'Right':blade_hand(O,B,E,pole=R@V((-.8,.35,-.6))),'Left':dict(at=c+R@V((.34,.10,-.16)),dir=R@V((.5,-.6,.4)),palm=R@V((0,-.6,-.6)),pole=R@V((.8,.4,-.5)),grip=20)}
# number 1 is kicked: up, back and over the others, turning head over heels
K1=[[.70,(0,0,0)],[.92,(.20,.32,.80)],[1.30,(.40,.48,1.18)],[1.65,(.42,.55,.95)],[2.05,(.30,.60,.10)]]
def thrown(t):
    if t<.70: return V((0,0,0)),QI
    return key3(K1,t),Quaternion((1,.12,.1),-3.6*(1-math.exp(-1.6*(t-.70))))
def pigfly(t): o,q=thrown(t); return V((FORM[0][0],FORM[0][1],.55))+o*1.0,Quaternion((1,.2,.1),-5.0*(t-1.25)+.9)
# the tornado lifts numbers 4 to 8
EYE=V((0,1.35,0))
def swirl(k):
    i=k-3; a0=math.atan2(FORM[k][1]-EYE.y,FORM[k][0]-EYE.x); a1=a0
    def f(t):
        u=smooth((t-.22-.03*i)/.55); a=a1+max(0,t-.22)*3.3*smooth((t-.22)/.5); R=1.62+.14*math.sin(2.1*t+i); z=(.12+.17*i%.55)+.20*smooth((t-.5)/1.2)+.10*math.sin(4*t+i*1.7); p=V((FORM[k][0],FORM[k][1],0)).lerp(EYE+V((R*math.cos(a),R*math.sin(a),z)),u); return p-V((FORM[k][0],FORM[k][1],0)),Quaternion((0,0,1),(a-a0)*1.0)@Quaternion((math.cos(i*2.),math.sin(i*2.),.2),u*(.55*math.sin(2.6*t+i*1.9)+.35))
    return f
def whirl(k):
    f=swirl(k); 
    def g(t): o,q=f(t); return V((FORM[k][0],FORM[k][1],.62))+o,Quaternion((.3,1,.2),2.6*(t-1.2))@q
    return g
def spin(rate,t0=0.,up=0.): return lambda t:(V((0,0,up*smooth((t-.25)/.6))),Quaternion((0,0,1),-rate*(max(0,t-t0)-.12*(1-math.exp(-max(0,t-t0)/.12)))))
def drop(t0,h=2.6,b=.16): # falls in, squashes, bounces once
    def z(t):
        T0=math.sqrt(2*h/9.8)
        if t<t0: return max(0,h-4.9*(t-t0+T0)**2) if t>t0-T0 else h
        u=(t-t0)/.34; return b*4*u*(1-u) if u<1 else 0
    return z
SHOTS=[
 dict(id='S01',f=42,use=(1,40),board=[1.15],name='Party of eight',size='Wide, over his shoulder',what='A quiet sushi bar. The door explodes. Eight Navy SEALs storm in, rifles up. The chef keeps chopping.',
  chef=dict(clip='80_02',at=CH,yaw=180,time=1.,t0=2.0,hands=chop((0,-2.80,1.11)),knife=1,look=lambda t:((0,-2.6,1.0),.6)),
  seals=[seal(0,'139_11',(-.15,4.9),0,travel=(0,1),time=1.15,t0=.95),seal(1,'139_11',(.65,5.6),4,travel=(0,1),time=1.1,t0=.9),seal(2,'77_10',(-.6,5.8),-4,travel=(0,1),time=1.25,t0=1.35),seal(3,'139_11',(.1,6.5),0,travel=(0,1),time=1.25,t0=1.0),seal(4,'77_10',(-.35,7.3),0,travel=(0,1),time=1.3,t0=1.5),
   seal(5,'139_11',(.05,6.05),13,travel=(0,1),time=1.2,t0=1.05),seal(6,'139_11',(-.05,6.6),-14,travel=(0,1),time=1.3,t0=.92),seal(7,'77_10',(.3,8.0),3,travel=(0,1),time=1.3,t0=1.4)],
  burst=(0,4.4,1.1),lasers=1,cam=dict(at=[[0,(.66,-4.28,1.82)],[1.75,(.56,-4.22,1.80)]],look=[[0,(-.25,3,1.12)],[1.75,(-.25,3,1.12)]],lens=27,fstop=5.6,focus=(0,2.4,1.2),shake=[[.12,0],[.18,.030],[.7,.004],[1.7,.004]])),
 dict(id='S02',f=30,use=(6,29),board=[1.05],name='He looks up',size='Close-up',what='Laser dots gather on his headband. He raises his eyes, then the knife.',
  chef=dict(clip='80_02',at=CH,yaw=180,time=.4,t0=2.0,hands=lift_knife,knife=1,look=lambda t:((0,-2.75,1.05) if t<.30 else V((0,-2.75,1.05)).lerp(V((.12,0,1.58)),smooth((t-.30)/.25)),1.),face={'fierce':[[.3,.15],[.6,.55]],'smirk':[[.7,0],[1.0,.8]],'blink':[[.22,0],[.30,1],[.40,0]]}),
  dots=[(.004,.0,.115),(-.030,.004,.107),(-.012,.0,.045),(.07,.03,-.17),(-.06,.03,-.20)],
  cam=dict(at=[[0,(.30,-2.30,1.55)],[1.25,(.24,-2.50,1.56)]],look=(.03,-3.6,1.47),lens=52,fstop=2.4,focus='face',hand=.6),fill=((1.5,-2.6,2.0),(0,-3.5,1.5),.5,24)),
 dict(id='S03',f=30,use=(1,22),board=[.75],name='The knife goes to work',size='Insert',what='The blade is a blur. Perfect slices of salmon leap off the board.',
  chef=dict(clip='80_02',at=CH,yaw=180,time=1.,t0=2.0,hands=chop((0,-2.74,1.11),11.,.05),knife=1,look=lambda t:((0,-2.6,1.0),.6)),dice=(0,-2.72,1.095),
  cam=dict(at=[[0,(-.56,-2.06,1.36)],[1.25,(-.46,-2.02,1.28)]],look=[[0,(.05,-2.80,1.15)],[1.25,(.06,-2.80,1.21)]],lens=40,fstop=4,focus=(.03,-2.72,1.13),hand=1.),fill=((.6,-2.0,2.0),(0,-2.9,1.1),.5,14)),
 dict(id='S04',f=42,board=[.95],name='Sushi versus bullets',size='Wide, from behind the squad',what='All eight open fire. He stands on the counter and dices the bullets into sushi.',
  chef=dict(clip='88_06',at=(0,-2.98),yaw=180,z=1.06,time=.02,t0=.13,face_yaw=0,knife=1,hands=parry,look=lambda t:((0,2,1.5),.7)),
  seals=[man(k,lambda t:V((0,-2.9,2.25)),at=LINE[k],low=lambda t,k=k:2.2*math.sin(40*t+k)*(t>.15),face={'yell':[[0,.2],[.2,1]]}) for k in range(8)],
  guns=dict(start=.12,every=.24,n=7,speed=13.),midlantern=False,arcs=dict(t=(0,2),span=.13),
  fill=((1.3,-.4,2.75),(0,-2.98,2.0),.9,190),cam=dict(at=[[0,(-.30,5.0,1.98)],[1.75,(.0,4.65,2.05)]],look=[[0,(0,-2.9,1.80)],[1.75,(0,-2.9,1.88)]],lens=34,fstop=8,focus=(0,-1.5,1.4),shake=[[0,.002],[.16,.012],[1.7,.012]])),
 dict(id='S05',f=48,board=[.80,1.52],name='Table service',size='Low three-quarter, slow motion on the hit',what2='Number 1 is a pig now. Pink helmet band, still airborne.',what='A flying kick from the counter sends number 1 over his own team. Salmon catches him in mid-air. POOF: a flying pig.',
  chef=dict(clip='90_07',at=(0,0),yaw=180,pin=True,floor=False,time=slow([0,5.36],[.30,5.50],[.60,5.62],[1.05,5.70],[1.45,6.02],[2.,6.25]),anchor=.6,face_yaw=.6,knife=1,curl=lambda t:(20,64),fling=lambda t:(key3([[0,(0,-2.75,1.06)],[.16,(0,-2.60,1.10)],[.45,(0,-1.0,.95)],[.70,(0,.20,.30)],[1.10,(0,.34,.22)],[1.45,(0,.36,.0)],[2.05,(0,.36,0)]],t),QI),face={'fierce':[[0,.9]]}),
  seals=[man(0,lambda t:V((0,-2.,2.0)),clip='90_12',t0=0,time=slow([0,3.68],[.70,3.80],[.95,4.02],[1.4,4.22],[2.,4.4]),face_yaw=.0,yaw=0,pin=True,fling=thrown,hold=lambda t:1-smooth((t-.70)/.10),drop=.72,toss=(1.1,.2,2.0),until=1.28,face={'yell':[[0,.8],[.68,1],[.8,0]],'gape':[[.7,0],[.85,1.1]]})]+[man(k,lambda t:key3([[0,(0,-2.6,2.2)],[.7,(0,.1,1.7)],[1.5,(0,.3,1.2)]],t),face={'shock':[[.6,0],[.9,1]],'gape':[[.8,0],[1.1,.6]]}) for k in range(1,8)],
  fly=[dict(kind='salmon',hand='Left',to=0,t0=.80,t1=1.17,arc=.10,spin=(6,2,3),size=1.8)],
  rings=[dict(at=(0,1.0,1.25),t=.70,size=1.25,dir=(0,1,.1),life=.42),dict(at=(0,1.0,1.25),t=.76,size=.75,dir=(0,1,.1),life=.36,col=(1,.6,.7))],arcs=dict(t=(0,1.3),span=.07),
  poofs=[dict(on=0,air=1,t=1.22,size=1.0,slow=1.5,seed=0,petals=70)],animals=[dict(n='pig',at=(0,0),yaw=0,t=1.28,path=pigfly,nod=[[1.3,.8],[1.7,-.4]])],
  cam=dict(at=[[0,(2.45,-2.30,.72)],[.7,(2.35,-1.95,.70)],[2.,(2.15,-1.55,.80)]],look=[[0,(-.10,-.7,1.75)],[.55,(-.10,.75,1.50)],[1.2,(-.25,1.6,1.68)],[2.,(-.45,2.2,1.35)]],lens=21,fstop=5.6,focus=(0,1.0,1.3),shake=[[.68,0],[.72,.04],[1.0,.0]]),fill=((2.2,-2.2,2.6),(0,1.,1.4),1.2,110)),
 dict(id='S06',f=44,board=[.80,1.55],name='Two at once, upside down',size='Low wide',what2='Number 2, yellow, is a llama. Number 3, red, is a rooster.',what='He flips over the next two and feeds them both upside down. Number 2 is a llama. Number 3 is a rooster.',
  chef=dict(clip='88_01',at=(0,1.15),yaw=180,pin=True,time=slow([0,.27],[.25,.36],[.50,.46],[1.05,.585],[1.35,.70],[1.83,.95]),anchor=.3,face_yaw=0,knife=1,curl=lambda t:(20,64),root=lambda t:(0,0,curve([[.15,0],[.55,.50],[.95,.46],[1.30,0]],t)),fling=lambda t:(V((0,-.75*smooth((t-.2)/1.1),0)),QI),face={'fierce':[[0,.8]]}),
  seals=[man(k,lambda t:V((0,.8,1.5+.9*smooth(t/.5))),at=(-1.30,1.05) if k==1 else (1.30,1.10),yaw=(28 if k==1 else -28),hold=lambda t:1-.0*t,look=lambda t:((0,.6,2.3),.9),until=1.13+.14*(k-1),face={'yell':[[0,.7],[.4,.6],[.6,0]],'gape':[[.45,0],[.75,1.1]]}) for k in(1,2)]+[man(k,lambda t:V((0,.8,1.5+.9*smooth(t/.5))),face={'gape':[[.5,0],[1.2,.8]]}) for k in range(3,8)],
  fly=[dict(kind='tuna',hand='Left',to=0,t0=.70,t1=1.02,arc=.06,spin=(9,3,5),size=1.8),dict(kind='maki_',hand='Right',to=1,t0=.82,t1=1.16,arc=.06,spin=(3,14,2),size=1.8)],arcs=dict(t=(.2,1.4),span=.08),
  poofs=[dict(on=0,t=1.08,size=1.05,slow=1.8,seed=1),dict(on=1,t=1.22,size=1.05,slow=1.8,seed=2)],
  animals=[dict(n='pig',at=(-2.35,.95),yaw=38,t=-1,nod=[[0,.2],[.8,1]],turn=[[.3,.2],[1.,-.6]]),dict(n='llama',on=0,yaw=22,t=1.16,turn=[[1.2,0],[1.6,-.8]]),dict(n='rooster',on=1,yaw=-20,t=1.30,size=1.35,z=hop(1.34,2.4,.24))],
  cam=dict(at=[[0,(.10,-2.45,.62)],[1.83,(-.05,-2.35,.70)]],look=[[0,(0,1.0,1.30)],[.6,(0,1.0,1.55)],[1.83,(0,1.0,1.15)]],lens=19.5,fstop=5.6,focus=(0,.9,1.4),hand=1.),fill=((-1.2,-2.4,2.5),(0,.8,1.4),1.2,100)),
 dict(id='S07',f=58,board=[.95,1.95],name='The sushi tornado',size='Low wide, circling',what2='Goat, duck, tortoise, frog and seal, all still going round.',what='He spins until the room lifts off. The last five are swept up, fed in mid-air, and go off like popcorn.',
  chef=dict(clip='88_06',at=(0,1.35),yaw=180,pin=True,time=.01,t0=.155,face_yaw=0,knife=1,curl=lambda t:(20,64),fling=spin(17.,.0,.42),face={'fierce':[[0,.9]]}),
  seals=[man(k,lambda t:V((0,1.35,1.3)),clip='90_12',t0=0,time=slow([0,3.68],[.25,3.80],[.6,4.02],[1.6,4.24],[2.4,4.4]),pin=True,face_yaw=0,fling=swirl(k),hold=lambda t:1-smooth((t-.28)/.12),drop=.30+.03*(k-3),toss=(.5*(-1)**k,.3,2.6),until=1.32+.19*(k-3),face={'yell':[[0,.6],[.4,1],[.9,0]],'gape':[[.6,0],[1.0,1.1]]}) for k in range(3,8)],
  tornado=dict(at=(0,1.35),t=.10,n=64),arcs=dict(t=(0,2.5),span=.10,power=3.5),
  fly=[dict(kind=('salmon','tuna','maki_','tamago','salmon')[i],frm=(.45*math.cos(i*2.5),1.35+.45*math.sin(i*2.5),1.6),to=i,t0=.88+.19*i,t1=1.22+.19*i,arc=.12,spin=(8,3,4),size=2.) for i in range(5)],
  poofs=[dict(on=i,air=1,t=1.27+.19*i,size=.92,slow=1.9,seed=i,petals=30) for i in range(5)],
  animals=[dict(n=n,at=(0,0),yaw=0,t=1.33+.19*i,path=whirl(i+3)) for i,n in enumerate(('goat','duck','tortoise','frog','seal'))]+[dict(n='pig',at=(-3.0,1.9),yaw=55,t=-1,nod=[[0,.2],[.8,1]]),dict(n='llama',at=(-2.7,3.5),yaw=35,t=-1,nod=[[0,0],[1.,.8]]),dict(n='rooster',at=(2.75,2.0),yaw=-50,t=-1,size=1.35,z=hop(.2,2.6,.2))],
  cam=dict(at=[[0,(.75,-2.45,.72)],[2.42,(-.75,-2.40,.62)]],look=[[0,(0,1.35,1.20)],[.9,(0,1.35,1.42)],[2.42,(0,1.35,1.42)]],lens=18,fstop=8,focus=(0,.8,1.4),hand=1.,roll=[[0,-4],[2.4,6]],shake=[[.3,0],[.8,.008],[2.3,.012]]),fill=((1.2,-2.4,2.6),(0,1.2,1.3),1.4,210)),
 dict(id='S08',f=44,board=[.42,1.35],name='Raining animals',size='Wide',what2='Eight SEALs came in. Eight animals, same numbers, same colours.',what='Goat, duck, tortoise, frog and seal drop out of the air and land among the others.',
  rings=[dict(at=(x,y,.03),t=t,size=.55*s,life=.35,col=(.8,.75,.7),power=1.2) for x,y,t,s in((0,-.35,.62,1.5),(1.75,.75,.20,1.2),(1.0,1.75,.40,1.3),(-1.45,-.75,.32,.9),(.72,-.80,.50,.9))],
  poofs=[dict(at=(-1.9,1.9,1.9),t=-.45,size=1.0,seed=1,petals=40),dict(at=(1.6,2.2,2.0),t=-.3,size=1.0,seed=2,petals=40),dict(at=(.2,2.6,2.1),t=-.35,size=1.0,seed=3,petals=40)],
  animals=[dict(n='seal',at=(0,-.35),yaw=-6,t=-1,z=drop(.62),land=.62,nod=[[0,.8],[.6,.8],[.75,-.3],[1.0,.9],[1.25,.2],[1.6,.8]]),dict(n='pig',at=(-1.55,.55),yaw=28,t=-1,turn=[[.2,-.4],[.9,.7],[1.7,.7]]),dict(n='goat',at=(1.75,.75),yaw=-32,t=-1,z=drop(.20),land=.20,nod=[[0,-.5],[.6,.5],[1.2,-.2]],turn=[[0,0],[.8,-.6]]),dict(n='llama',at=(-.62,1.65),yaw=12,t=-1,turn=[[.3,.6],[1.2,-.8]]),dict(n='tortoise',at=(1.0,1.75),yaw=-14,t=-1,z=drop(.40,b=.08),land=.40,nod=[[.4,0],[1.5,.8]]),dict(n='rooster',at=(1.55,-.55),yaw=-38,t=-1,z=hop(.7,2.1,.2)),dict(n='duck',at=(-1.45,-.75),yaw=40,t=-1,z=drop(.32),land=.32),dict(n='frog',at=(.72,-.80),yaw=-20,t=-1,z=lambda t:drop(.50)(t)+hop(1.25,1.6,.3)(t),land=.50)],
  cam=dict(at=[[0,(.25,-2.75,1.42)],[1.83,(.1,-2.45,1.30)]],look=(0,.6,.55),lens=21.5,fstop=5.6,focus=(0,-.3,.6),hand=.8,shake=[[.18,0],[.21,.008],[.6,.004],[.63,.022],[.9,0]]),fill=((-1.,-2.6,2.6),(0,.4,.5),1.4,150)),
 dict(id='S09',f=40,use=(3,40),board=[.75,1.55],name='"Yeah."',size='Medium close-up',what2='One last piece, straight at you.',what='He raises the blade, nods, "Yeah." Then he flicks one last piece straight at you.',
  chef=dict(clip='77_02',at=(0,-.4),yaw=180,time=.8,t0=2.,knife=1,hands='shoulder',look=lambda t:((.25,2.2,1.60-.30*max(0,math.sin((t-.45)*math.pi/.4)) if .45<t<.85 else 1.60),1.),face={'smirk':[[0,.5],[.4,1.]],'talk':[[.40,0],[.50,1.],[.62,.5],[.80,0]],'blink':[[1.0,0],[1.06,1],[1.14,0]]}),
  animals=[dict(n='llama',at=(-.95,-2.2),yaw=150,t=-1,turn=[[0,.5],[1.2,-.6]]),dict(n='pig',at=(1.0,-2.0),yaw=200,t=-1)],
  fly=[dict(kind='salmon',hand='Left',to=(.262,1.36,1.52),t0=1.22,t1=1.70,arc=.02,spin=(4,1,2),size=1.15)],
  cam=dict(at=[[0,(.30,1.55,1.50)],[1.67,(.26,1.42,1.52)]],look=(0,-.4,1.42),lens=48,fstop=2.6,focus='face',hand=.5),fill=((-1.6,.5,2.2),(0,-.4,1.5),.5,48)),
]
def shoulder(t,a):
    u=smooth((t-.95)/.27); v=smooth((t-1.20)/.10)   # the left hand comes up, then flicks towards the lens
    L=V((-.30,-.15,1.00)).lerp(V((-.23,-.08,1.30)),u).lerp(V((-.17,.16,1.42)),v)
    return {'Right':blade_hand((.215,-.10,1.33),(.30,-.25,.9),(.95,.0,-.25),pole=(.8,.1,-.7)),'Left':dict(at=L,w=u,dir=V((.25,.3,.9)).lerp(V((.12,.95,.3)),v),palm=(.3,-.6,-.2),pole=(-.8,-.1,-.7),grip=40-30*v)}
SHOTS[8]['chef']['hands']=shoulder
