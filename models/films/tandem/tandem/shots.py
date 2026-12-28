"""The shot list of "Tandem". Times in seconds from the start of each shot; metres; the bike rides towards +X."""
import math
from mathutils import Matrix, Vector
from motion import curve, smooth
import bike as BK, rider as RD
YB=-.6; S2=('Left','Right')
def B(x,y=YB,roll=0.,yaw=0.,z=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(90+yaw),4,'Z')@Matrix.Rotation(math.radians(roll),4,'Y')
def still(x=0.,ang=.9,y=YB): return lambda t:(B(x,y),0.,ang)
def ride(x0,v,gear=.50,y=YB,ang0=0.,sway=.8): return lambda t:(B(x0+v*t,y,roll=sway*math.sin(v*t/gear)),v*t,ang0+v*t/gear)
def stand_pose(M,p,lean=0.,hands=None,spread=.10,**k):
    h=p.rig.data.bones['Hips'].head_local; b=p.rig.data.bones['LeftToeBase'].head_local; d=dict(M=M,hips=(0,h.y,h.z-p.ground-.012),spine=lean,feet={S:((sx*spread,b.y,0),0,9) for S,sx in(('Left',1),('Right',-1))},knee=.12,hands=hands or {}); d.update(k); return d
def head_at(p,M,off=(0,0,0)): return M@Vector(off)
osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def legs_pose(M,ang,t=0,**k):
    """the extra legs, pedalling the back seat's pedals from the front seat"""
    y,z=BK.SAD[0]; f={}
    for S in S2: sd=1 if S=='Left' else -1; a=ang+(math.pi if sd>0 else 0); f[S]=(BK.pedal(1,sd,ang)+Vector((-sd*.015,-.01,.012)),46+10*math.sin(a+.6),3)
    d=dict(M=M,hips=(0,y+.10,z+.045),pelvis=(0,0,2.2*math.sin(ang)),feet=f,knee=.34,pole=(0,-1,.5)); d.update(k); return d
def flyer_at(P,n,up=(0,0,1)):
    n=Vector(n).normalized(); z=(Vector(up)-n*Vector(up).dot(n)).normalized(); x=(-n).cross(z)*-1; x=z.cross(n)*1.; m=Matrix((x,-n,z)).transposed().to_4x4(); m.translation=P; return m
# ---- S02: he shows us the flyer
FN=Vector((.80,-.62,.05)).normalized()
def fly2(t):
    k=smooth(t/.45); P=Vector((.80,-.74,1.24+.17*k+.012*osc(t,1.6)*curve([[.5,1],[3,1],[3.4,0]],t))); return P
def hand_fly(P,n): return dict(at=P-Vector((0,0,.205))-Vector(n)*.082,dir=(0,0,1),palm=tuple(n),grip=22,pole=(-.2,-.5,-1))
def bar_hand(M,S,i=0): return RD.grip_bar(M,i,S)
SHOTS=[
 dict(id='S01',s=4.4,title='The city is that way',size='Wide',text='A country road. A pig man in overalls stands beside a tandem bike, looking at the city, five miles off.',board=[2.6],
  bike=still(.35),stand=True,pig=lambda t,c:stand_pose(Matrix.Translation((.72,.02,0))@Matrix.Rotation(math.radians(86),4,'Z'),c['p'],hands={'Right':RD.grip_bar(B(.35),0,'Left')} if 0 else {},head=(6*osc(t,.12),-3,0)),
  cam=dict(at=[[0,(-5.2,-2.9,1.25)],[4.4,(-4.5,-2.75,1.3)]],look=[[0,(28,3.6,3.2)],[4.4,(28,3.6,3.2)]],lens=31,focus=6.,fstop=9,ease=0),face={}),
 dict(id='S02',s=3.7,title='Big shoe sale',size='Medium',text='There is a shoe sale, and it ends today.',vo=[('p1',.25)],board=[1.6],
  bike=still(0),stand=True,pig=lambda t,c:stand_pose(Matrix.Translation((.30,-1.05,0))@Matrix.Rotation(math.radians(55),4,'Z'),c['p'],hands={'Left':hand_fly(fly2(t),FN)},head=(2+2*osc(t,.7),-2+3*osc(t,1.2),4*osc(t,.6)),look=((4,-3.2,1.65),.6)),
  flyer=lambda t:flyer_at(fly2(t),FN),face=dict(smile=[[0,.4],[.5,.9]],shock=[[0,0],[.4,.4],[3,.2]]),blinks=[1.9,3.3],
  cam=dict(at=[[0,(2.55,-2.75,1.52)],[3.7,(2.40,-2.62,1.52)]],look=(.42,-1.0,1.46),lens=58,focus='p',fstop=5)),
 dict(id='S03',s=3.3,title='Two seats. One me.',size='Medium wide',text='The bike has two seats. The pig man counts himself. There is one of him.',vo=[('p2',.35)],board=[1.8],
  bike=still(0),stand=True,pig=lambda t,c:stand_pose(Matrix.Translation((.55,.10,0))@Matrix.Rotation(math.radians(-12),4,'Z'),c['p'],lean=8,hands={},look=((lambda k:(Vector((-.60,-.6,.95)).lerp(Vector((.2,-.75,.9)),k)))(smooth((t-1.45)/.5)),.95)),
  face=dict(sad=[[0,.2],[1.5,.4],[2.4,.9]]),blinks=[1.6,2.9],cam=dict(at=[[0,(-1.9,-2.75,1.40)],[3.3,(-1.75,-2.6,1.40)]],look=(-.02,-.35,1.12),lens=42,focus='p',fstop=5.6)),
 # ---- the granny
 dict(id='S04',s=7.2,title='Other way!',size='Wide',text='First volunteer: a very sweet granny. She pedals. The bike leaves backwards.',vo=[('p3',.15),('g1',2.75),('p4',4.95)],board=[1.2,5.6],
  bike=(lambda f:lambda t:(B(1.2-f(t),YB,roll=1.6*osc(t,.8)*smooth((t-2)/1.5)),-f(t),.9-f(t)/.46))(lambda t:(lambda u:.42*u*u if u<1.6 else 1.0752+1.344*(u-1.6))(max(0,t-2.05))),
  pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=16,look=((lambda k:Vector((12,-1.,1.5)).lerp(c['M']@Vector((-1.2,.9,1.55)),k))(smooth((t-2.7)/.35)),.9)),
  granny=lambda t,c:RD.seat_pose(c['M'],1,c['ang'],c['g'],lean=12,look=((c['M']@Vector((-.55,-1.2,1.62))),.55),bounce=.008*osc(t,2.2)*smooth((t-2)/.4)),
  face=dict(smile=[[0,.8],[2.3,.7],[2.7,0]],shock=[[2.4,0],[2.7,.9]]),gface=dict(smile=[[0,.7]]),blinks=[2.35,4.3],gblinks=[1.3,3.9],cam=dict(at=[[0,(1.5,-5.4,1.35)],[2.4,(1.5,-5.4,1.35)],[7.2,(.1,-5.9,1.35)]],look=[[0,(1.15,-.6,1.02)],[2.4,(1.15,-.6,1.02)],[7.2,(-2.3,-.6,1.05)]],lens=44,focus='p',fstop=8)),
 # ---- the gym man
 dict(id='S05',s=5.9,title='I bike every single day',size='Medium, then wide',text='Second volunteer: a very confident gym guy. The bike has not moved yet. It falls over.',vo=[('b1',.3)],board=[1.8,4.45],
  bike=lambda t:(lambda r:(B(0,YB,roll=-r,z=.17*smooth(r/76)),0.,.9))(3.*osc(t,.5)*smooth((t-1.5)/1.2)*(1-smooth((t-3.3)/.2))+(lambda u:min(77,3+26*u*u+60*max(0,u-.4)**2*2) if u>0 else 0)(t-3.45)-5*math.sin(max(0,min(1,(t-4.68)/.22))*math.pi)),
  pig=lambda t,c:RD.seat_pose(c['M'],0,.9,c['p'],lean=14,look=((lambda k:Vector((10,-1.5,1.6)).lerp(Vector((3,-6,1.2)),k))(smooth((t-3.6)/.3)),.8)),
  bro=lambda t,c:RD.seat_pose(c['M'],1,.9,c['b'],lean=10,look=(Vector((2.6,-3.6,1.55)),.75*(1-smooth((t-3.5)/.4))),head=(0,-4+4*osc(t,.6),0)),
  face=dict(smile=[[0,.5],[3.5,.5],[3.7,0]],shock=[[3.5,0],[3.75,1]]),bface=dict(smirk=[[0,.9],[3.6,.9],[3.8,0]],shock=[[3.6,0],[3.85,1]]),blinks=[1.2,2.8,4.9],bblinks=[2.1],
  cam=dict(at=[[0,(3.1,-3.7,1.45)],[3.3,(2.95,-3.55,1.45)],[4.2,(3.0,-4.3,1.25)]],look=[[0,(-.02,-.55,1.28)],[3.4,(-.02,-.55,1.28)],[4.5,(-.05,-1.1,.62)]],lens=46,focus='p',fstop=8,shake=[[4.6,0],[4.66,.022],[5.0,0]])),
 dict(id='S06',s=2.9,title='At the gym',size='Low close-up',text='Ah.',vo=[('b2',.25)],board=[2.0],bike=lambda t:(B(0,YB,roll=-77,z=.17),0.,.9),
  pig=lambda t,c:RD.seat_pose(c['M'],0,.9,c['p'],lean=14),bro=lambda t,c:RD.seat_pose(c['M'],1,.9,c['b'],lean=10,head=(0,-6,0)),face=dict(tired=[[0,1]]),bface=dict(sad=[[0,.7]],tired=[[0,.7],[1.4,.2]]),blinks=[1.3],bblinks=[.5,1.35],
  cam=dict(at=[[0,(.62,-3.05,.34)],[2.9,(.56,-2.95,.34)]],look=(-.22,-2.02,.40),lens=50,focus='b',fstop=5.6)),
 # ---- the clown
 dict(id='S07',s=4.7,title='Are you even pedaling?',size='Medium close-up',text='Third volunteer. The pig man is pedaling for his life. Something is not right back there.',vo=[('p5',.1)],board=[2.6],
  bike=lambda t:(B(.10*t,YB,roll=1.8*osc(t,1.5)),.10*t,.5+9.*t),pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=22,bounce=.012*osc(t,2.86),head=(3*osc(t,1.4),6+3*osc(t,2.86),4*osc(t,1.4)),look=((lambda k:Vector((9,-1.2,1.3)).lerp(Vector((.0,-2.6,1.45)),k))(smooth((t-2.4)/.4)),.55)),
  clown='sit',face=dict(tired=[[0,.9]],strain=[[0,.25]]),blinks=[.8,2.3,3.9],cam=dict(at=[[0,(3.0,-2.35,1.50)],[4.7,(3.15,-2.25,1.50)]],look=[[0,(.05,-.48,1.36)],[4.7,(.40,-.48,1.36)]],lens=58,focus='p',fstop=5)),
 dict(id='S08',s=2.9,title="What's pedaling?",size='Close-up',text='The Cheeto Clown. Feet up. Snacking.',vo=[('c1',.75)],board=[1.5],
  bike=lambda t:(B(.10*t,YB,roll=1.8*osc(t,1.5)),.10*t,.5+9.*t),pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=22,bounce=.012*osc(t,2.86)),clown='sit',cface=dict(shock=[[0,.1],[.7,.45]],smile=[[0,.2]]),cblinks=[.55,2.4],chew=[[0,1],[.6,1],[.75,0],[2.3,0],[2.6,1]],
  cam=dict(at=[[0,(.75,-2.75,1.80)],[2.9,(.78,-2.65,1.80)]],look=(-.40,-.60,1.38),lens=54,focus='c',fstop=5)),
 dict(id='S09',s=4.0,title='Overtaken',size='Wide',text='A tortoise overtakes them. It does not look back.',board=[2.2],
  bike=lambda t:(B(.10*t,YB,roll=1.8*osc(t,1.5)),.10*t,.5+9.*t),pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=22,bounce=.012*osc(t,2.86),look=(Vector((-2.2+1.05*t,-1.9,.35)),.95*smooth((t-1.2)/.5))),
  clown='sit',tortoise=lambda t:(Vector((-2.5+1.05*t,-1.62,.012*abs(osc(t,1.5)))),2.5*osc(t,1.5)),face=dict(tired=[[0,.8],[1.6,.3]],sad=[[1.6,0],[2.2,.8]]),blinks=[1.5,3.1],cam=dict(at=(.45,-6.0,.95),look=(.25,-.8,.80),lens=44,focus='p',fstop=8)),
 # ---- the idea
 dict(id='S10',s=4.7,title='Does nobody know how to ride a bike?',size='Medium',text='Everyone in this town is terrible at bikes.',vo=[('p6',.2)],board=[2.6],bike=still(0),stand=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,.9,c['p'],lean=curve([[0,16],[.9,26]],t),head=(0,curve([[0,0],[.9,16],[1.4,2]],t),4*osc(t,.3)),look=(Vector((3.,-2.6,1.45)),curve([[1.1,0],[1.6,.6],[4,.5],[4.5,.2]],t))),face=dict(sad=[[0,.9]],tired=[[0,.5]]),blinks=[1.0,2.9,4.2],
  cam=dict(at=[[0,(2.3,-3.0,1.42)],[4.7,(2.12,-2.82,1.42)]],look=(.10,-.58,1.30),lens=52,focus='p',fstop=5)),
 dict(id='S11',s=2.1,title='The empty pedals',size='Insert',text='The back pedals turn over, with nobody on them. Creak.',board=[1.0],bike=lambda t:(B(0),0.,.4+1.9*smooth(t/2.0)),stand=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=16),cam=dict(at=[[0,(-1.15,-2.15,.50)],[2.1,(-1.0,-2.0,.47)]],look=(-.36,-.66,.36),lens=52,focus='look',fstop=5)),
 dict(id='S12',s=5.0,title='I just need more legs',size='Close-up',text='He looks at the pedals. He looks at his legs. It is so simple.',vo=[('p7',.15)],board=[2.8],bike=still(0,2.3),stand=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,2.3,c['p'],lean=12,head=(0,curve([[0,8],[.5,-3]],t),curve([[1.4,0],[2.1,7],[3.3,7],[3.7,0]],t)),look=((lambda k:Vector((-.4,-1.6,.4)).lerp(Vector((3.,-2.3,1.62)),k))(smooth((t-1.1)/.45)),.7)),
  face=dict(shock=[[0,.1],[.25,1],[1.3,.7],[1.9,.35]],smile=[[1.4,0],[2.2,.45],[3.9,.45],[4.4,.9]]),blinks=[1.3,3.45],cam=dict(at=[[0,(1.75,-1.85,1.60)],[5.0,(1.55,-1.65,1.60)]],look=[[0,(.22,-.60,1.57)],[5,(.24,-.60,1.58)]],lens=56,focus='p',fstop=5)),
 dict(id='S13',s=4.6,title='Pop. Pop.',size='Medium wide',text='He holds on tight and pushes. Two extra legs shoot out of the back of his overalls. They have trotters.',vo=[('p8',.05)],board=[1.6,3.5],bike=lambda t:(B(0,roll=curve([[0,0],[1,.9],[2.5,1.6],[2.6,0]],t)*osc(t,7)),0.,2.3),stand=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,2.3,c['p'],lean=curve([[0,14],[1.2,30],[2.55,36],[2.75,8],[3.3,14]],t)+.8*osc(t,9)*smooth(t-.3)*(t<2.6),hipz=.055+curve([[.6,0],[2.4,.05],[2.6,.07],[3.0,0]],t),head=(0,curve([[0,0],[1.3,14],[2.55,18],[2.75,-10],[3.4,0]],t),0),look=(c['M']@Vector((-.9,.8,.8)),curve([[3.1,0],[3.6,.9]],t))),
  sprout=(2.62,3.02),face=dict(strain=[[0,.5],[1.,1.],[2.55,1.2],[2.7,0]],shock=[[2.6,0],[2.75,1],[4.,.6]],smile=[[3.3,0],[3.8,.7]]),blinks=[3.35],cam=dict(at=[[0,(.35,-4.6,1.25)],[2.5,(.15,-4.0,1.2)],[2.8,(.10,-4.75,1.25)],[4.6,(.05,-4.65,1.25)]],look=[[0,(.10,-.6,1.06)],[2.5,(-.02,-.6,1.00)],[2.8,(-.04,-.6,1.07)]],lens=40,focus='p',fstop=6.3,shake=[[2.6,0],[2.66,.018],[2.9,.004],[3.02,.004],[3.08,.018],[3.4,0]])),
 dict(id='S14',s=2.8,title='There we go',size='Insert',text='The new trotters find the back pedals. Clop. Clop.',vo=[('p9',1.1)],board=[1.7],bike=lambda t:(B(0),0.,2.3),stand=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,2.3,c['p'],lean=14),landing=(.45,.80),cam=dict(at=[[0,(-1.35,-2.3,.62)],[2.8,(-1.2,-2.15,.60)]],look=(-.28,-.64,.52),lens=46,focus='look',fstop=6.3)),
 dict(id='S15',s=4.0,title='Tandem, solo',size='Tracking',text='Four legs, two seats, one pig.',vo=[('p10',.5)],board=[2.0],bike=ride(-9,4.6),legs=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=15,bounce=.008*math.sin(2*c['ang']),head=(0,-5,3*osc(t,.7)),look=(c['M']@Vector((-3,-3.,1.8)),.25)),face=dict(smile=[[0,1]],shock=[[0,.2]]),blinks=[2.6],wind=1,
  cam=dict(at=lambda t:(-9+4.6*t+1.5-.35*t,-4.7,1.15),look=lambda t:(-9+4.6*t+.05,-.6,1.0),lens=44,focus='p',fstop=5.6)),
 dict(id='S16',s=4.3,title='Show-off',size='Wide',text='He sails past everyone who could not help.',vo=[('g2',2.75)],board=[1.55],bike=ride(-7.2,4.4),legs=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=15,bounce=.008*math.sin(2*c['ang'])),row=True,face=dict(smile=[[0,1]]),gface=dict(frown=[[2.2,0],[2.6,.9]]),bface=dict(shock=[[.8,0],[1.4,.8]]),cface=dict(shock=[[.8,0],[1.5,.8]]),chew=[[0,1],[1.0,1],[1.4,0]],gblinks=[.6,2.4],bblinks=[.9,3.1],cblinks=[2.0],
  cam=dict(at=[[0,(.25,-5.3,1.40)],[4.3,(.25,-4.9,1.40)]],look=(.15,2.9,1.22),lens=43,focus=7.8,fstop=9)),
 dict(id='S17',s=3.2,title='Off to the city',size='Wide',text='Five miles is nothing with four legs.',board=[1.2],bike=ride(-1.4,4.6),legs=True,pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=15,bounce=.008*math.sin(2*c['ang'])),face={},
  cam=dict(at=[[0,(-5.0,-2.2,1.15)],[3.2,(-4.4,-2.1,1.55)]],look=[[0,(26,.4,2.6)],[3.2,(26,.4,3.0)]],lens=36,focus=8.,fstop=9)),
 # ---- the city
 dict(id='S18',s=4.2,title='Sole Mates',size='Wide',text='The city. The shoe shop. Screech.',set='city',board=[3.4],bike=lambda t:(lambda s:(B(s,1.05,roll=.7*math.sin(s/.5)*(1-smooth((t-2)/1))),s,s/.5+2.3))(-(lambda u:.0 if u<=0 else 1.05*u*u if u<1.6 else 2.688+3.36*(u-1.6))(3.05-t)),legs=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,c['ang'],c['p'],lean=curve([[1.4,15],[2.2,8],[3.1,20],[3.5,12]],t),look=(Vector((2.95,4.6,2.0)),curve([[3.0,0],[3.5,.9]],t))),face=dict(smile=[[0,.8]],shock=[[3.1,0],[3.5,.6]]),
  cam=dict(at=[[0,(-1.2,-6.9,1.5)],[4.2,(-.5,-6.5,1.5)]],look=[[0,(-.6,3,2.0)],[4.2,(.65,3,2.0)]],lens=34,focus=8.,fstop=9)),
 dict(id='S19',s=3.35,title='Buy 1 pair, get 1 pair free',size='Insert',text='The sign in the window.',vo=[('p11',.15,'off')],set='city',board=[1.6],cam=dict(at=[[0,(2.55,.9,1.75)],[3.35,(2.75,1.9,1.85)]],look=(2.95,4.6,1.93),lens=48,focus='look',fstop=8,ease=0)),
 dict(id='S20',s=2.9,title='Perfect',size='Close-up',text='He does the maths.',vo=[('p11',.15-3.35,'cont')],set='city',board=[1.2],bike=still(0,2.3,1.05),stand=True,legs=True,
  pig=lambda t,c:RD.seat_pose(c['M'],0,2.3,c['p'],lean=11,head=(0,curve([[1.5,0],[1.9,16],[2.9,16]],t),0),look=((lambda k:Vector((2.95,4.6,2.0)).lerp(Vector((.0,1.7,.3)),k))(smooth((t-1.55)/.3)),.75)),face=dict(shock=[[0,.5],[.7,.2]],smile=[[0,.3],[.9,1]]),blinks=[.55,1.6],
  cam=dict(at=[[0,(1.90,2.75,1.60)],[2.9,(1.75,2.6,1.60)]],look=(.22,1.08,1.53),lens=56,focus='p',fstop=5),exposure=.75),
 dict(id='S21',s=3.6,title='Two pairs',size='Insert',text='Two feet in sneakers. Two bare trotters. The trotters tap.',set='city',board=[1.6],afoot=True,
  cam=dict(at=[[0,(1.35,1.45,.42)],[3.6,(1.24,1.6,.40)]],look=(-.10,3.12,.30),lens=48,focus='look',fstop=7)),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
