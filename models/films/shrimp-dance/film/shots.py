"""THE SHRIMP DANCE as data: who stands where, what they dance, camera, lines, seconds. 24 pictures a second, metres.
s Shrimp Detective ('hero' in the finished list), n Mr. Noon, c Cheeto Clown, d Doreen, p Pig Man, y the blind Cyclops, m Manhole Man, w Eye Witness, q the mime, l the librarian, h Sushi Man (flies past, denies it).
From shot 4 to shot 27 the length of a shot is a number of beats (beats.py), so every cut sits on the beat. seq = dance steps, in beats of the song (dance.py)."""
import math
from mathutils import Vector, Quaternion
from motion import smooth
from beats import *
V=Vector; pi=math.pi; WK=.128
S_=[]; _b=[None]
def SH(name,size,what,sec=None,beats=None,**k):
    """sec, or beats: from where the last one stopped"""
    d=dict(id=f'S{len(S_)+1:02d}',name=name,size=size,what=what,**k)
    if 's' in d: d['hero']=d.pop('s')          # d['s'] is the length of the shot
    if beats: _b[0]=0 if _b[0] is None else _b[0]; d['beat']=_b[0]; d['s']=beats*BT; _b[0]+=beats
    else: d['s']=sec
    d.setdefault('board',[d['s']*.5]); S_.append(d)
def P(at,yaw=0,seq=((-99,'idle'),),**k): d=dict(at=at,yaw=yaw,seq=list(seq),z=WK if at[1]>1.95 else 0.); d.update(k); return d
at_=lambda *p,w=.9:(lambda t:(V(p),w))
def looks(*k,w=.9,d=.22):
    """[(second, place), ...]"""
    def go(t):
        p=V(k[0][1])
        for t0,q in k[1:]: p=p.lerp(V(q),smooth((t-t0)/d))
        return p,w
    return go
CAM=at_(.2,-9,1.6); HAPPY={'smile':[[0,.7]]}; JOY={'smile':[[0,.9]],'shock':[[0,.25]]}; STERN={'frown':[[0,.45]]}; SCARED={'shock':[[0,1.1]]}
# ---- Mr. Noon, on the bench. His face says what time it is
KNEES=lambda t,a:{S:dict(at=a.world(t)@(a.solve(t)[1][S+'Leg']+V((0,-.02,.085))),dir=V((-sx*.1,-1,-.15)),palm=V((0,0,-1)),grip=14,pole=V((sx*.8,.5,-.3))) for S,sx in(('Left',1),('Right',-1))}
SIT=lambda t:dict(hip=(0,-.02,-.415),pelvis=(-6,0,0),chest=(4+1.0*math.sin(t*1.6),0,0),knee=.22,feet=dict(Left=(.03,.42,0,10),Right=(.03,.42,0,10)))
def NOON(mins,**k): return {**dict(at=(-3.72,4.80),yaw=0,z=WK,dance=SIT,hands=KNEES,mins=mins),**k}
ALONE=lambda *q:((-99,'groove'),)+q
# ---------------------------------------------------------------- 1. one man, one poster
def pat(ts,hold=None):
    """hands that press the four corners of a poster"""
    def go(t,a):
        o=V((-2.05,3.985,1.93)); k=[(q,V((x,0,z))) for q,x,z in ts]; p=k[0][1]
        for q,x in k[1:]: p=p.lerp(x,smooth((t-q)/.18))
        push=.03*math.exp(-min(abs(t-q) for q,_ in k)*14); R=dict(at=o+p+V((.03,-.13+push,-.09)),dir=V((-.25,.35,1)),palm=V((0,1,-.2)),grip=6,pole=V((.6,-.2,-1))); L=dict(at=o+V((-.20,-.13,-.36)),dir=V((-.1,.4,1)),palm=V((0,1,-.2)),grip=6,pole=V((-.5,-.2,-1))); return {'Right':R,'Left':L}
    return go
SH('One poster','Wide','A bus stop. Mr. Noon, who has a clock for a head, waits for the bus. Shrimp Detective tapes up a poster, over a sign.',3.6,set='stop',poster=1,n=NOON(3,eyes=[[0,(.1,0)],[.8,(.1,0)],[1.0,(.9,.1)]]),s=dict(at=(-2.0,3.42),yaw=176,z=WK,dance=lambda t:dict(hip=(0,0,-.01),knee=.25),hands=pat([(0,.24,.34),(.9,-.22,.34),(1.7,.24,-.30),(2.5,-.22,-.30)]),look=at_(-2.05,4.,2.0)),box=dict(at=(-1.35,3.35,WK),yaw=-12,amp=0.),cam=dict(at=[[0,(.35,-1.9,1.55)],[3.6,(.10,-1.2,1.55)]],look=[[0,(-1.65,4.2,1.30)],[3.6,(-1.9,4.2,1.36)]],lens=30,focus=(-2.2,3.6,1.5)),board=[1.4])
SH('Everybody welcome','Insert','The poster: THE SHRIMP DANCE. EVERYBODY WELCOME. Something red looks out from behind it. Nobody mentions it.',2.2,set='stop',poster=1,s=dict(at=(-1.62,3.42),yaw=205,z=WK,dance=lambda t:dict(hip=(0,0,-.01),knee=.25),hands=pat([(0,.24,.36),(.55,.28,-.36)]),look=at_(-2.05,4.,1.9)),cam=dict(at=[[0,(-2.18,2.25,1.93)],[2.2,(-2.14,2.45,1.93)]],look=(-2.03,4.0,1.92),lens=40,focus=(-2.05,4.,1.93)),board=[1.5])
def press(t,a):
    u=smooth((t-.75)/.30); o=V((-1.47,3.24,.235)); g=dict(at=o+V((.06,-.03,.13)),dir=V((-.2,.1,-1)),palm=V((-.2,1,0)),grip=50,point=1,pole=V((1,-.3,0)),w=1-u); return {'Right':g}
SH('This is the Shrimp Dance','Medium','He presses PLAY. A very cheap drum machine starts. "This... is the Shrimp Dance."',3.4,set='stop',poster=1,vo=[('s_intro',1.0)],n=NOON(4,eyes=(.8,.1)),s=dict(at=(-.95,3.45),yaw=-12,z=WK,dance=lambda t:(lambda u:dict(hip=(0,-.22*u,-.42*u),pelvis=(34*u,0,0),chest=(58*u,0,0),knee=.7,feet=dict(Left=(.08*u,0,0,18*u),Right=(.08*u,0,0,18*u))))(1-smooth((t-.75)/.40)),hands=press,look=looks((0,(-1.45,3.3,.3)),(.85,(-.3,-4,1.5))),face={'frown':[[0,.3]]}),box=dict(at=(-1.45,3.48,WK),yaw=0,amp=lambda t:0. if t<.7 else .7),cam=dict(at=[[0,(-.75,.55,1.05)],[1.2,(-.75,.55,1.35)],[3.4,(-.80,.85,1.45)]],look=[[0,(-1.2,3.4,.72)],[1.2,(-1.05,3.4,1.28)],[3.4,(-1.02,3.4,1.42)]],lens=30,focus='s'),board=[.4,2.3])
# ---------------------------------------------------------------- 2. nobody (beat 0)
SH('Hands up. Get down.','Wide','The song starts. He says the steps, does the steps, and leaves a gap for everybody to say them back. Nobody does. "Hands up." ... "Get down."',beats=8,set='stop',poster=1,vo=[('s_hands',at(0)),('s_down',at(4))],n=NOON(4,eyes=(.9,0)),s=P((.35,2.75),0,ALONE((0,'up'),(4,'down')),look=looks((0,(.2,-6,1.5)),(at(2.2),(-3.7,4.6,1.4)),(at(4),(.2,-6,1.0)),(at(6.4),(-3.7,4.6,1.3)))),box=dict(at=(-.95,3.35,WK),yaw=8,amp=.7),cam=dict(at=[[0,(-1.2,-2.6,1.45)],[at(8),(-1.2,-2.2,1.42)]],look=(-1.35,3.6,1.30),lens=30,focus='s'),board=[at(1.),at(5.4)])
SH('Little legs. Step back.','Full','"Little legs." ... "Step back." He steps back. There is still nobody there.',beats=8,set='stop',poster=1,vo=[('s_legs',at(0)),('s_back',at(4))],n=NOON(5,eyes=(.9,0)),s=P((.35,2.55),0,((-99,'down'),(8,'legs'),(12,'back')),look=looks((0,(.6,-6,1.)),(at(2.4),(-2.8,-2,1.4)),(at(4),(.6,-6,1.)),(at(6.6),(2.8,-2,1.4)))),box=dict(at=(-.95,3.35,WK),yaw=8,amp=.7),cam=dict(at=(1.15,-1.9,1.0),look=(.05,3.1,.98),lens=33,focus='s'),board=[at(1.),at(5.)])
SH("That's your part",'Two-shot','He turns to the only audience he has. "That\'s your part." Mr. Noon: "I\'m waiting for the bus."',beats=8,set='stop',poster=1,vo=[('s_part',at(.3)),('n1',at(3.4))],n=NOON(5,eyes=[[0,(.9,.1)],[at(3.),(.95,.25)],[at(7.),(.95,.25)],[at(7.4),(0,0)]],look=looks((0,(-1.3,3.6,1.7)),(at(7.2),(-3.5,-3,1.4)),w=.6)),s=P((-1.30,3.95),282,((-99,'idle'),),look=at_(-3.6,4.5,1.42),face=STERN),cam=dict(at=(-2.45,1.05,1.42),look=(-2.52,4.5,1.36),lens=30,focus=(-2.5,4.4,1.5)),board=[at(1.2),at(5.)])
GO=dict(yaw=90,v=.42)
SH('The music leaves','Low','The boombox slides out of the picture by itself. Under it is the Snail, who is a boombox now. Shrimp Detective has to go where the music goes.',beats=4,set='stop',poster=1,snail=dict(GO,at=(-1.25,3.05,WK)),box=dict(on=1,amp=.7,dz=.36),s=P((-1.75,3.95),20,((-99,'idle'),),look=lambda t:(V((-1.25+.42*t,3.05,.8)),.9)),cam=dict(at=(.25,.10,.72),look=[[0,(-.75,3.1,.80)],[at(4),(-.45,3.1,.80)]],lens=29,focus=(-.8,3.1,.6)),board=[at(2)])
# ---------------------------------------------------------------- 3. four arrests that turn into dancing
def bag(t0):
    """a bag of Cheetos goes up, and comes down on everybody"""
    def go(R):
        import base, street as ST, random; from mathutils import Matrix
        a=R.A['c']; b=base.link(__import__('bpy').data.objects.new('bag',ST.bag_mesh())); r=random.Random(4); ps=[ST.puff_mesh(i) for i in range(5)]; g=a.grip('Left',t0).translation.copy()
        for f in R.fr:
            t=R.T(f); u=max(0,t-t0); p=a.grip('Left',t).translation if u<=0 else g+V((.10,-.25,2.9))*u-V((0,0,4.9*u*u)); p.z=max(p.z,WK+.03); R.key(b,Matrix.Translation(p)@Matrix.Rotation(min(u,1.1)*5,4,'X'),f,1.25)
        for i in range(18):
            o=base.link(__import__('bpy').data.objects.new('cheeto',ps[i%5])); v=V((r.gauss(0,.6),r.gauss(-.3,.4),r.uniform(2.2,4.4))); w=r.uniform(-12,12)
            for f in R.fr: u=max(0,R.T(f)-t0-.05); p=g+v*u-V((0,0,4.9*u*u)); p.z=max(p.z,WK+.02); R.key(o,Matrix.Translation(p)@Matrix.Rotation(w*min(u,1.),4,'Y'),f,2. if u>0 else 1e-4)
    return go
def snack(t0):
    def go(t,a):
        if t>t0+.15: return {}
        c,_=a.chest(t); R=a.world(t).to_3x3(); m=.5+.5*math.sin(t*9); return {'Left':dict(at=c+R@V((.13,-.27,-.10)),dir=R@V((-.5,-.8,.2)),palm=R@V((-.4,-.1,-.9)),grip=34,pole=R@V((.7,.4,-.6))),'Right':dict(at=c+R@V((-.06,-.27,-.02+.16*m)),dir=R@V((.4,-.3,.5)),palm=R@V((.4,.8,0)),grip=40,pole=R@V((-.8,.2,-.6)))}
    return go
CR=lambda names,mid=0.:dict(names=names,mid=mid,x=(-12,12))
BG=lambda x,y=4.15,**k:dict(snail=dict(dict(yaw=90,v=.30),at=(x,y,WK)),box=dict(on=1,amp=k.get('amp',.8),dz=.36))
B0=lambda n:_b[0]+n
b=28
SH('Hands up','Two-shot','Cheeto Clown, with a snack and a guilty conscience. "Hands up." Up go his hands. And the Cheetos. "Hands up!" It is catching.',beats=8,set=CR(['RUG EXCHANGE','SOLE MATES','HATS AND LIDS']),vo=[('s_hands2',at(0)),('c_song',None)],s=P((-.75,2.85),38,ALONE((28,'up'),(34.6,'groove')),look=looks((0,(.6,3.,1.6)),(at(5),(.2,-4,1.5)))),c=P((.70,3.05),-18,((-99,'nod'),(29,'up')),arms=snack(at(1)),look=looks((0,(.6,-1,.9)),(at(.5),(-.7,2.8,1.7)),(at(3.2),(.2,-5,1.6))),face={'shock':[[0,0],[at(.8),0],[at(1),1.2],[at(3),.9],[at(4),.2]],'smile':[[0,0],[at(3.4),0],[at(4),.8]]}),do=[bag(at(1.05))],**BG(-2.6,4.2),cam=dict(at=[[0,(.0,-1.05,1.42)],[at(8),(.0,-.75,1.42)]],look=(.0,3.1,1.42),lens=31,focus='c'),board=[at(.4),at(4.6)])
def FLY(t0,x0=4.2,v=5.2,y=3.05,z=1.62):
    """Sushi Man, flying. Ask him and he will say that he was not"""
    q=Quaternion((0,-1,0),math.radians(84)); w=lambda t:math.sin((t-t0)*15)
    return dict(at=(0,y),yaw=270,z=0,plant=False,floor=False,dance=lambda t:dict(hip=(0,0,0),chest=(-10,0,0),knee=.1,feet=dict(Left=(-.02,-.06,.0,0,40),Right=(-.02,-.06,.0,0,40))),fling=lambda t:(V((x0-v*(t-t0),0,z-.95+.05*w(t-.05))),q),hands=lambda t,a:(lambda c,R:{S:dict(at=c+R@V((sx*.56,-.05-.30*w(t),.06)),dir=R@V((sx*1.,-.5*w(t),0)),palm=R@V((0,-1,0)),grip=4,pole=R@V((sx*.4,.5,-.3))) for S,sx in(('Left',1),('Right',-1))})(a.chest(t)[0],a.world(t).to_3x3()),look=lambda t:(V((x0-v*(t-t0)-6,y,z+.2)),.9))
SH('Get down','Two-shot','Doreen from the diner. "Get down." She gets down. Something flies over her head. It is Sushi Man, who cannot fly, and will tell you so. "Get down!"',beats=8,set=CR(["DOREEN'S DINER",'CLOCKS','SOUP']),vo=[('s_down2',at(0)),('d_song',None),('c_song',None)],s=P((-.85,2.80),35,ALONE((36,'down'),(42.8,'groove')),look=looks((0,(.6,3.,1.5)),(at(4.4),(.2,-4,1.2)))),d=P((.55,2.95),-12,((-99,'idle'),(36.9,'down')),look=looks((0,(.8,-3,1.5)),(at(.4),(-.8,2.8,1.6)),(at(1.3),(.2,-4,1.)),(at(2.2),(-3,2.6,1.7)),(at(4),(.2,-5,1.2))),face={'smile':[[0,0],[at(4),0],[at(4.6),.7]]}),c=P((-1.95,3.75),12,ALONE((40,'down')),look=CAM,face=HAPPY),h=FLY(at(1.55),4.0,5.4),**BG(-3.4,4.35),cam=dict(at=[[0,(.05,-1.25,1.30)],[at(8),(.05,-.95,1.28)]],look=(-.05,3.1,1.25),lens=31,focus='d'),board=[at(.5),at(2.45),at(5.)])
SH('Little legs','Full','Pig Man. "Little legs." He looks at his legs. He has two. POP. "Little legs!"',beats=8,set=CR(['SANDWICHES','PIANO LESSONS','BUTTONS']),vo=[('s_legs2',at(0)),('p_song',None),('c_song',None),('d_song',None)],s=P((-.85,2.70),35,ALONE((44,'legs')),look=looks((0,(.6,3.,1.5)),(at(4.4),(.2,-4,1.2)))),p=P((.65,2.80),-10,((-99,'idle'),(47.6,'legs')),extra=at(3),look=looks((0,(.3,-4,1.5)),(at(.3),(-.8,2.7,1.6)),(at(1.5),(.6,2.3,.3)),(at(3.8),(.2,-5,1.4))),face={'shock':[[0,0],[at(2.9),0],[at(3.1),.9],[at(4),.2]],'smile':[[0,0],[at(3.8),0],[at(4.2),.8]]}),c=P((-2.05,3.75),12,ALONE((48,'legs')),ph=.12,look=CAM,face=HAPPY),d=P((1.95,3.70),-12,ALONE((48,'legs')),ph=.25,look=CAM,face=HAPPY),**BG(-3.6,4.4),cam=dict(at=[[0,(.10,-2.3,1.0)],[at(8),(.10,-1.9,.98)]],look=(.0,3.0,.94),lens=32,focus='p'),board=[at(1.9),at(5.)])
def pastrami(t0,to,n=22,seed=2,who='y'):
    def go(R):
        import deli as D; a=R.A[who]; D.burst(R.fr,R.T,t0,lambda t:a.mouth(t)+V((0,-.02,-.04)),lambda t:V(to),n=n,dur=.18,speed=4.6,spread=.22,seed=seed,nuts=3,dust=160,haze=3)
    return go
def cane(R):
    import deli as D; from mathutils import Matrix
    o=D.cane(); a=R.A['y']
    for f in R.fr: t=R.T(f); g=a.grip('Right',t).translation; tip=V((.12 if t<at(1) else -.55,.75,.02)); z=(g-tip).normalized(); q=z.to_track_quat('Z','Y'); R.key(o,Matrix.Translation(g)@q.to_matrix().to_4x4(),f)
canehand=lambda t,a:(lambda c,R:{'Right':dict(at=c+R@V((-.24,-.36,-.42)),dir=R@V((0,-1,-.3)),palm=R@V((1,0,0)),grip=60,pole=R@V((-.6,.6,-.5)))})(a.chest(t)[0],a.world(t).to_3x3())
SH('Step back','Wide','The blind Cyclops, one step from an open manhole. "Step back." He steps back. That is a dance step and also his life. He would like to sing along, but it comes out as pastrami.',beats=8,set=CR(['DUCK LAUNDRY','BUTTONS','SOUP']),hole=[(.35,.80,0),(.85,-.35)],vo=[('s_back2',at(0)),('c_song',None),('d_song',None),('p_song',None)],s=P((1.95,1.05),285,ALONE((52,'back'),(55,'groove')),look=looks((0,(-.5,.9,1.8)),(at(5),(.2,-5,1.4)))),y=P((-.52,.80),82,((-99,'idle'),(53,'back')),arms=canehand,look=looks((0,(3,.8,1.6)),(at(3.5),(1.4,-4,1.7))),face={'smile':[[0,.3],[at(3),.3],[at(3.6),.9]],'aa':[[0,0],[at(4.4),0],[at(4.7),1.],[at(5.4),1.],[at(6),0]]}),c=P((-1.95,3.2),8,ALONE((56,'back')),look=CAM,face=HAPPY),d=P((.25,3.35),0,ALONE((56,'back')),ph=.2,look=CAM,face=HAPPY),p=P((1.55,3.3),-8,ALONE((56,'back')),ph=.1,extra=-9,look=CAM,face=HAPPY),do=[cane,pastrami(at(4.8),(1.6,-2.4,1.5))],cam=dict(at=[[0,(.55,-3.7,1.55)],[at(8),(.45,-3.3,1.5)]],look=(.30,1.6,1.10),lens=30,focus='y'),board=[at(.5),at(5.3)])
SH('He lives here','Low','Out of the hole comes Manhole Man, with the lid on. "Step back!" That makes five.',beats=4,set=CR(['DUCK LAUNDRY','BUTTONS','SOUP']),hole=[(.35,.80,0),(4.,0)],vo=[('m_song',None),('d_song',None),('p_song',None)],m=P((.35,.80),0,((-99,'up'),),z=0.,rise=lambda t:-.95*(1-smooth((t+.05)/.34))+.04*math.sin(t*2*pi/BT),look=CAM,face=JOY),y=P((-1.35,.95),30,ALONE(),look=CAM,face=HAPPY),d=P((-.35,3.2),0,ALONE((60,'back')),look=CAM,face=HAPPY),p=P((1.35,3.2),-8,ALONE((60,'back')),ph=.1,extra=-9,look=CAM,face=HAPPY),cam=dict(at=[[0,(.55,-1.75,.80)],[at(4),(.50,-1.45,.80)]],look=(.25,.9,.80),lens=30,focus='m'),board=[at(1.6)])
# ---------------------------------------------------------------- 4. the chorus goes through town
sing=lambda ws:[(w+'_song',None) for w in ws]
FWD=lambda v=.32:(lambda t:(0,-v*t,0))
G=lambda ph=0.,**k:dict(ph=ph,look=CAM,face=k.pop('face',HAPPY),**k)
MAIN=dict(names=['HATS AND LIDS','SOLE MATES','SOUP','CLOCKS'],mid=0.,x=(-14,14),ys=5.6)
SH('Do the shrimp dance','Wide','The chorus. "Shrimp, shrimp, do the shrimp dance!" Five people, down the middle of the street.',beats=8,set=MAIN,vo=sing('cdp'),s=P((0,-.35),0,ALONE((68,'up'),(70,'groove')),move=FWD(),look=CAM,face=STERN),c=P((-1.05,.55),4,ALONE((68,'up'),(70,'groove')),move=FWD(),**G(.12)),d=P((1.35,.55),-4,ALONE((68,'up'),(70,'groove')),move=FWD(),**G(.2)),p=P((-2.0,1.65),6,ALONE((68,'up'),(70,'groove')),move=FWD(),extra=-9,**G(.08)),y=P((.80,1.9),0,ALONE((68,'up'),(70,'groove')),move=FWD(),**G(.25)),hole=[(2.15,1.15,0),(4.,0)],m=P((2.15,1.15),-8,((-99,'up'),),z=0.,**G(.1)),cam=dict(at=[[0,(.0,-5.4,1.35)],[at(8),(.0,-5.8,1.30)]],look=[[0,(0,1.5,1.25)],[at(8),(0,1.2,1.22)]],lens=30,focus='s'),board=[at(4.6)])
SH('Nowhere to go','Insert','"Nowhere to go..." Trench coat shoes, clown shoes, flip-flops, and a great many small trotters.',beats=4,set=MAIN,s=P((.0,-.6),0,((-99,'legs'),),move=FWD(.2)),c=P((-.85,-.25),4,((-99,'legs'),),ph=.12,move=FWD(.2)),p=P((.95,-.35),-4,((-99,'legs'),),ph=.05,extra=-9,move=FWD(.2)),y=P((-1.75,.35),0,((-99,'legs'),),ph=.2,move=FWD(.2)),cam=dict(at=(.05,-3.1,.32),look=(-.05,.0,.38),lens=30,focus=(0,-.6,.2)),board=[at(1.6)])
SH('Nowhere to be','Medium','"...nowhere to be!" Eye Witness has seen it. The mime sings every word, and not a sound comes out.',beats=4,set=CR(['PIANO LESSONS','CLOCKS','SOUP']),vo=sing('wq'),w=P((-.25,3.0),6,((-99,'idle'),(77.2,'groove')),look=CAM,face={'shock':[[0,.9],[at(1.4),.2]],'smile':[[0,0],[at(1.6),.7]]},pupil=lambda t:1.+.5*math.sin(min(1,t*2.4)*pi)),q=P((.78,3.05),-6,((-99,'idle'),(77.8,'groove')),**G()),cam=dict(at=(.2,-.25,1.45),look=(.25,3.0,1.34),lens=30,focus='w'),board=[at(2.6)])
def LINE(x,ph,**k): return dict(P((x,.55),90,ALONE((84,'up'),(86,'groove')),ph=ph,move=FWD(.55),look=lambda t:(V((x+8+.55*t,.55,1.5)),.7)),**k)
SH('A troupe','Side, travelling','Seven people and one snail, in a line, through the middle of town. "Shrimp, shrimp, do the shrimp dance!"',beats=8,set=dict(names=['SOLE MATES','BUTTONS','HATS AND LIDS','SOUP','SANDWICHES'],mid=1.,x=(-14,16),ys=4.9),vo=sing('cdpwq'),snail=dict(at=(4.15,.55,0),yaw=90,v=.55,blinks=[1.2]),box=dict(on=1,amp=1.,dz=.36),s=LINE(2.35,0),c=LINE(1.35,.12,face=HAPPY),d=LINE(.38,.2,face=HAPPY),p=LINE(-.62,.06,extra=-9,face=HAPPY),y=LINE(-1.70,.25,face=HAPPY),w=LINE(-2.75,.15),q=LINE(-3.65,.1,face=HAPPY),cam=dict(at=[[0,(.7,-6.0,1.45)],[at(8),(2.7,-6.0,1.45)]],look=[[0,(.5,.6,1.12)],[at(8),(2.5,.6,1.12)]],lens=24.5,focus=(.5,.5,1.2)),board=[at(3)])
# where everybody stands at the bus stop
F=dict(s=(.45,2.25),c=(-.62,2.80),d=(1.50,2.80),p=(-.35,3.95),y=(.72,4.35),w=(1.85,3.95),q=(2.62,3.15),m=(2.75,.85))
PH=dict(c=.12,d=.18,p=.06,y=.24,w=.14,q=.1,m=.08)
def CROWD(who,seq,face=JOY,**k):
    o={}
    for x in who: o[x]={**P(F[x],-3*F[x][0],seq if x!='m' else [(q,n) for q,n in seq],ph=PH[x],look=CAM,face=dict(face) if x not in 'w' else {'shock':[[0,.3]]}),**({'extra':-9} if x=='p' else {}),**({'z':0.} if x=='m' else {}),**k}
    return o
HOME=(('snail',dict(at=(-3.1,5.75,WK),yaw=270,v=.05,blinks=[.8])),('box',dict(on=1,amp=1.,dz=.36)))
SH('Stand around with me','Wide','Back at the bus stop, with everybody. "Stand around with me!" They do. Mr. Noon has not moved. It is ten to five.',beats=8,set='stop',poster=1,vo=sing('cdpmw')+[('q_song',None)],n=NOON(290,eyes=(.8,.1)),s=P(F['s'],0,ALONE((91,'up')),look=CAM,face={'smile':[[0,.5]]}),**CROWD('cdpywqm',ALONE((91,'up'))),cam=dict(at=[[0,(-.4,-4.9,1.75)],[at(8),(-.35,-4.3,1.70)]],look=(-.40,3.4,1.28),lens=29,focus=(.4,2.6,1.3)),board=[at(4)])
# ---------------------------------------------------------------- 5. they know the words
VERSE=((-99,'groove'),(96,'up'),(100,'down'),(104,'legs'),(108,'back'))
SH('All together','Wide','"Hands up!" "Hands up!" "Get down!" "Get down!" Every one of them, on the beat.',beats=8,set='stop',poster=1,vo=[('s_hands2',at(0)),('s_down2',at(4))]+sing('cdpmw')+[('q_song',None)],s=P(F['s'],0,VERSE,look=CAM,face={'smile':[[0,.5]]}),**CROWD('cdpywqm',VERSE),cam=dict(at=[[0,(.75,-2.9,1.55)],[at(8),(.75,-2.5,1.45)]],look=(.80,3.1,1.18),lens=29,focus='s'),board=[at(2.4),at(6.2)])
SH('They know the words','Close-up','"Little legs! Little legs!" He did not even have to say it. "They know the words."',beats=4,set='stop',poster=1,vo=[('s_words',at(.35))]+sing('cd'),s=P(F['s'],8,((-99,'nod'),),look=looks((0,(1.1,-3,1.6)),(at(1.9),(1.9,-1.2,1.75))),face={'smile':[[0,.4],[at(2),.9]],'shock':[[0,.2]]},blinks=[at(3.1)]),**CROWD('cdy',VERSE),cam=dict(at=[[0,(.98,.42,1.72)],[at(4),(.92,.66,1.72)]],look=(.42,2.3,1.74),lens=36,fstop=2.8,focus='s'),board=[at(2.)])
SH('Step back!','Low wide','"STEP BACK!" Eight people land at the same moment. The pole shakes.',beats=4,set='stop',poster=lambda t:(.12*smooth((t-at(2.8))/.3),None),shake=at(2),thud=[at(2)],vo=sing('cdpmw'),n=NOON(291,eyes=(.8,.1)),s=P(F['s'],0,VERSE,look=CAM,face={'smile':[[0,.6]]}),**CROWD('cdpywqm',VERSE),cam=dict(at=(-.45,-2.3,.62),look=(-.28,3.4,1.24),lens=27.5,focus=(.4,2.6,1.3),shake=.03),board=[at(.9)])
# ---------------------------------------------------------------- 6. the sign
SH('Thank you','Insert','The tape lets go. The poster comes off. NO LOITERING. THANK YOU.',beats=6,set='stop',shake=0.,poster=lambda t:(.12+.55*smooth((t-.10)/.45),None) if t<.55 else (.67,t-.55),cam=dict(at=[[0,(-1.85,1.75,1.86)],[at(6),(-1.95,2.25,1.93)]],look=[[0,(-2.02,4.0,1.90)],[at(6),(-2.05,4.0,1.93)]],lens=38,focus=(-2.05,4.,1.93)),board=[.75,at(5)])
SH('Oh no','Extreme close-up','He reads it. Behind him they are still singing "nowhere to go, nowhere to be". "Oh no."',beats=6,set='stop',vo=[('s_ohno',at(2.6))],s=P(F['s'],300,((-99,'idle'),),look=looks((0,(-2.05,3.9,1.95)),(at(4.4),(-1.2,-.4,1.65))),face={'shock':[[0,.2],[at(.8),1.3],[at(6),1.4]],'smile':[[0,.3],[at(.8),-.5]]},blinks=[],wag=lambda t:(0,0)),**CROWD('cdw',ALONE((120,'up'))),cam=dict(at=[[0,(-.85,1.10,1.84)],[at(6),(-.42,1.45,1.84)]],look=(.42,2.24,1.84),lens=[[0,40],[at(6),46]],fstop=2.4,focus='s'),board=[at(3.4)])
XS=(-1.45,2.05)       # he has run round to the front of them
wave=lambda b1:(lambda t,a:(lambda c,R,w:{S:dict(at=c+R@V((sx*(.30+.12*w),-.42,.16+.10*w*sx)),dir=R@V((sx*(.35+.5*w),-.9,.5)),palm=R@V((sx*.2,-1,.1)),grip=6,pole=R@V((sx*.9,.2,-.5))) for S,sx in(('Left',1),('Right',-1))})(a.chest(t)[0],a.world(t).to_3x3(),math.sin(t*13)))
SH('Move along','Wide','He tries to clear the area. "Move along!" They love it. A new verse. "MOVE ALONG!"',beats=4,set='stop',poster=lambda t:(.67,3.),vo=[('s_move',at(.1))]+sing('cdpmw')+[('q_song',None)],s=dict(P(XS,68,((-99,'nod'),)),arms=wave(0),look=at_(1.2,3.2,1.6),face=SCARED,wag=lambda t:(.1*math.sin(t*20),.2)),**CROWD('cdpywqm',ALONE((126,'up')),look=lambda t:(V((-1.4,2.0,1.6)),.6)),cam=dict(at=[[0,(-1.30,-3.2,1.60)],[at(4),(-1.20,-2.9,1.58)]],look=(-.05,3.0,1.28),lens=29,focus='s'),board=[at(2.7)])
SH('Not in the song','Medium','"That\'s not in the song!" "NOT IN THE SONG!" It is now.',beats=6,set='stop',vo=[('s_song',at(0))]+sing('cdpw'),s=dict(P((-1.05,1.75),70,((-99,'nod'),)),arms=wave(0),look=at_(1.2,3.2,1.6),face=SCARED),**CROWD('cdpyw',ALONE((131,'up')),look=lambda t:(V((-1.0,1.6,1.6)),.6)),cam=dict(at=[[0,(-.70,-1.55,1.55)],[at(6),(-.60,-1.25,1.52)]],look=(.15,2.7,1.38),lens=30,focus='c'),board=[at(1.2),at(3.9)])
# ---------------------------------------------------------------- 7. the law
FT=lambda x,z=1.15:(F[x][0],F[x][1],z+(WK if F[x][1]>1.95 else 0))
def aims(*k,d=.10):
    """he swings from one to the next. ((second, letter), ...): there just before that second"""
    def go(t):
        p=V(k[0][1])
        for t0,q in k[1:]: p=p.lerp(V(q),smooth((t-t0+d+.06)/d))
        return p
    return go
b1,b2,b3=at(1.5),at(2.5),at(3.5)
SH('Sorry','Wide','He has no choice. "Sorry!" BANG. "Sorry!" they sing, a little thinner. BANG. BANG.',beats=4,set='stop',vo=[('s_sorry',0.)]+sing('dpw'),s=dict(P((-1.30,1.35),112,((-99,'nod'),)),gun=dict(up=-.12,dur=.2,to=aims((0,FT('c')),(b2,FT('m',.9)),(b3,FT('w',1.4))),shots=[b1,b2,b3]),look=aims((0,FT('c')),(b2,FT('m',.9)),(b3,FT('w',1.4))) and (lambda t,f=aims((0,FT('c')),(b2,FT('m',.9)),(b3,FT('w',1.4))):(f(t),.9)),face=SCARED),**CROWD('cdpywqm',ALONE((136,'up'))),hit=[dict(t=b1+.03,who='c',keep=['wig','nose']),dict(t=b2+.03,who='m',keep=['lid']),dict(t=b3+.03,who='w')],cam=dict(at=[[0,(.35,-3.9,1.62)],[at(4),(.45,-3.5,1.58)]],look=(.62,2.9,1.18),lens=28,focus=(.4,2.5,1.2)),board=[at(1.15),at(3.05)])
SH('Loitering','Reverse','From behind them: his face, and what is left of the back row. "Loitering!" BANG. "Loitering!" BANG. BANG.',beats=4,set='stop',near=True,vo=[('s_loiter',0.)]+sing('d'),s=dict(P((.02,1.75),180,((-99,'nod'),)),gun=dict(hold=1,to=aims((0,FT('p')),(b2,(1.02,4.25,1.6)),(b3,(2.0,2.6,1.25))),shots=[b1,b2,b3]),look=lambda t,f=aims((0,FT('p')),(b2,(1.02,4.25,1.6)),(b3,(2.0,2.6,1.25))):(f(t),.9),face=SCARED),fill=90,**{k:dict({a:b for a,b in v.items() if a!='extra'},at=dict(q=(2.0,2.6),y=(1.02,4.25)).get(k,v['at'])) for k,v in CROWD('pyqd',ALONE((140,'up')),look=lambda t:(V((.5,-3,1.6)),.7)).items()},hit=[dict(t=b1+.03,who='p'),dict(t=b2+.03,who='y',keep=['curls','hair','brow']),dict(t=b3+.03,who='q',keep=['beret','hat'])],piles=[dict(at=F['c'],item=('c',['wig','nose']),seed=3),dict(at=F['w'],seed=5)],cam=dict(at=[[0,(.10,6.05,1.72)],[at(4),(.10,5.85,1.70)]],look=(.22,1.8,1.22),lens=27,focus='s'),board=[at(1.15),at(3.05)])
SH('Lovely footwork','Two-shot','One left. Doreen, still going, all alone. "Lovely footwork." "Thank you, hon." BANG.',beats=7,set='stop',vo=[('s_foot',at(.2)),('d_thanks',at(3.4))],s=dict(P((-.08,2.35),75,((-99,'idle'),)),gun=dict(up=at(4.6),dur=.45,to=(1.50,2.80,1.35),shots=[at(5.75)]),look=at_(1.5,2.8,1.6),face={'shock':[[0,.1]],'frown':[[0,.2]]}),d={**P(F['d'],-22,ALONE((145.2,'idle'))),'look':looks((0,(.6,-3,1.5)),(at(1.4),(-.35,2.3,1.65))),'face':{'smile':[[0,.7]]}},hit=[dict(t=at(5.75)+.03,who='d',keep=['hive'])],piles=[dict(at=(-.75,3.35),item=('c',['wig','nose']),seed=3),dict(at=F['p'],seed=4),dict(at=F['y'],seed=6),dict(at=F['w'],seed=5),dict(at=F['q'],seed=8)],cam=dict(at=[[0,(.55,-1.55,1.50)],[at(7),(.55,-1.30,1.48)]],look=(.55,2.7,1.22),lens=32,focus='d'),board=[at(1.2),at(4.6),at(6.7)])
def tagdance(t): u=smooth((t-2.75)/.5); return dict(hip=(0,.42*(1-u)-.02*u,-.415*u),pelvis=(-6*u,0,0),chest=(4+14*math.sin(min(1,u)*pi),0,-34*(1-u)),knee=.22,feet=dict(Left=(.03,.42,.05*math.sin(pi*u),10),Right=(.03,.42,0,10)))
SH('Me too','Two-shot','The gun swings round to Mr. Noon. "I\'m waiting for the bus." It is true, and it is legal. Shrimp Detective looks at the sign, then at himself, standing there. He sits down. "Me too."',5.6,set='stop',vo=[('n2',.45),('s_metoo',4.05)],n=NOON(294,eyes=[[0,(.9,.3)],[2.5,(.9,.3)],[2.7,(0,0)],[4.7,(0,0)],[4.9,(.9,0)]],look=looks((0,(-2.6,3.4,1.6)),(2.6,(-3.4,-3,1.5)),w=.5)),s=dict(at=(-2.90,4.80),yaw=0,z=WK,dance=tagdance,sit=lambda t:smooth((t-2.75)/.5),hands=lambda t,a:{S:dict(h,at=h['at']+V((0,.03,.045))) for S,h in KNEES(t,a).items()} if t>2.9 else {},gun=dict(hold=1,to=(-3.72,4.62,1.45),down=2.2,carry=0.),look=looks((0,(-3.7,4.5,1.4)),(1.95,(-2.05,3.9,2.0)),(2.55,(-2.8,3.7,.2)),(3.2,(-2.7,-3,1.5))),face={'frown':[[0,.3]],'shock':[[0,0],[1.95,0],[2.2,.8],[3.,.2]]},blinks=[1.2,3.5]),piles=[dict(at=(-.75,3.35),item=('c',['wig','nose']),seed=3),dict(at=F['d'],item=('d',['hive']),seed=9),dict(at=F['p'],seed=4)],snail=dict(at=(-1.2,5.75,WK),yaw=270,v=.16,blinks=[1.4]),box=dict(on=1,amp=.6,dz=.36),cam=dict(at=[[0,(-2.35,.55,1.42)],[5.6,(-2.45,.95,1.38)]],look=(-2.62,4.6,1.18),lens=29,focus=(-3.1,4.5,1.3)),board=[.9,4.4])
SH('The Shrimp Dance','Card','The title, written in spaghetti.',3.4,set='card',cam=dict(at=(0,-.62,1.95),look=(0,-.075,0),lens=50,fstop=11,focus=(0,0,0),hand=0),board=[2.])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*FPS)/FPS
ID={x['name']:x['id'] for x in S_}
SONG0=START[ID['Hands up. Get down.']]            # beat 0 of the song
for x in S_:
    x['vo']=[(n,SONG0-START[x['id']] if t is None else t) for n,t in x.get('vo',[])]
    if 'poster' in x and x['poster']==1: x['poster']=lambda t:(0.,None)
if __name__=='__main__':
    print(len(S_),round(TOTAL,2)); [print(x['id'],x['name'],round(x['s'],2),x.get('beat'),round(START[x['id']],2)) for x in S_]
