"""SOLE MATES SHOES, a commercial for Volume 3. v the salesman, who has been crying since 1994, p Pig Man, g Granny, hero Shrimp Detective and m Melikoi, one red shoe each. The shop's back wall is at +Y; people face the camera at -Y (yaw 0)."""
from shotkit import *
TITLE='SOLE MATES SHOES'; YS=2.12; BX=1.05
S=Film('shop')
VE=lambda at,yaw=0,**k:P(at,yaw,**{**dict(look=at_(at[0]*.3,-3.,1.6,w=.8),lean=lambda t:(3+2*sin(t*5),0),face=dict(weep=con(1.),aa=con(.45))),**k})
HE=lambda at=(-BX,YS),yaw=0,**k:P(at,yaw,**{**dict(shoe='Left',look=at_(-BX,-3.,1.55),hands=hands(L=hip,R=hip)),**k})
MB=lambda at=(BX,YS),yaw=0,**k:P(at,yaw,**{**dict(shoe='Right',look=at_(BX,-3.,1.55),hands=hands(L=hip,R=hip)),**k})
KEY=lambda x,y=0.,z=1.4:[((x-1.0,y-2.0,2.4),(x,y,z),.9,42,(1,.92,.86)),((x+1.2,y-1.6,1.9),(x,y,z),.6,16,(1,.74,.78))]
def fly(i,t,p,q):
    """the boxes start as a wall and go everywhere"""
    a=i*2.399; vx,vy,vz=1.5*cos(a),-1.1-.5*sin(a*3)-.3,1.6+1.2*sin(a*1.7); u=max(0,t-.04); z=p[2]+vz*u-4.9*u*u*.8
    return Tr((p[0]+vx*u,p[1]+vy*u,max(.02,z)))@R_(q[0]*.02+u*3*cos(a),'Z')@R_(u*5*sin(a),'X')
WALL=[((-.63+.21*(i%7)+.02*sin(i*5),-.42+.02*cos(i*3),.115*(4+i//7)),(0,0,0),1+(i%5==0)) for i in range(63)]
# 1
S('Sole Mates Shoes',1.95,'Close-up, wide lens','A wall of shoeboxes bursts open. Behind it is a salesman in tears, hugging one red shoe.',blur=.3,say='SELLER: Sole Mates Shoes!',vo=[('v1',.40)],sup=[(.38,1.95,'SOLE MATES|SHOES','sell')],
  v=VE((0,.02),lean=lambda t:(6+3*sin(t*6),0),look=at_(0,-1.6,1.55),hands=hands(L=H([.03,.27,.02],(-.95,.1,.25),(0,-1,.1),30,pole=(.9,.1,-.7)),R=H([.10,.19,-.09],(-.75,.5,.1),(-.1,.1,1),20,pole=(.9,.1,-.7))),face=dict(weep=con(1.),aa=con(.9))),
  world=dict(boxes=WALL,boxfly=fly,drops=8,things=[dict(thing='shoe',at=Tr((-.10,-.235,1.235))@R_(-.25,'Y')@R_(1.45,'Z'),k={})]),fill=KEY(0),
  cam=dict(at=[[0,(0,-2.6,1.5)],[.5,(.02,-1.02,1.42)],[1.8,(.02,-.92,1.42)]],look=(0,.1,1.43),lens=21,roll=seq([0,8],[.5,-6],[1.8,-4]),shake_at=[.06],shake=.02,fstop=8,focus='v'),board=[.10,1.1])
# 2
S('Sold single',1.9,'One shoe at the lens','He offers us the shoe. The tag says SINGLE. He is not taking questions about the other one.',say='SELLER: Every shoe sold single!',vo=[('v2',.05)],sup=[(.06,1.9,'EVERY SHOE|SOLD SINGLE','sell')],blur=.2,
  v=VE((.16,.05),look=at_(-.1,-1.6,1.5),lean=lambda t:(9,0),hands=hands(R=H(lambda t:[.16,.16+.34*ramp(t,.0,.16),.05],(-.2,1,.15),(-.2,.1,1),16,pole=(.8,-.1,-.7)),L=H([.02,.12,.02],(-.6,.3,.6),(0,-1,0),10)),face=dict(weep=con(1.),aa=con(.8))),
  world=dict(drops=8,things=[dict(thing='shoe',at=lambda t:Tr((-.13,-.38-.24*ramp(t,.0,.16),1.40))@R_(-1.15,'Z')@R_(-.12,'X')),dict(thing='tag',at=lambda t:Tr((-.17,-.53-.24*ramp(t,.0,.16),1.56))@R_(.12*sin(t*7),'Y')@Matrix.Scale(1.1,4))]),fill=KEY(0),
  cam=dict(at=[[0,(-.04,-1.42,1.47)],[2.,(-.04,-1.34,1.47)]],look=(.0,0,1.47),lens=24,roll=con(7),fstop=8,focus=(-.1,-.5,1.4)),board=[1.0])
# 3
HP=lambda t,p=0.:.16*abs(sin(pi*(t/.45+p))); HX=lambda t:1.45-.95*min(1,max(0,t)/1.7)
S('A lonely shoe',1.75,'Wide, low, still','No words. Pig Man has one red shoe. So does Granny. They hop toward each other.',say='SOUND: hop. Hop. Hop. A violin.',vo=[],
  p=P((-1,0),0,shoe='Left',path=lambda t:(-HX(t),.55,62),plant=False,floor=False,root=lambda t:(0,0,HP(t)),legs=lambda t:{'Right':(38,6,82)},look=at_(1.,.5,1.35),hands=hands(**{q:H([.30,.36,.06],(-.1,1,.3),(0,0,-1),8) for q in 'LR'}),face=dict(smile=con(.8))),
  g=P((1,0),0,shoe='Right',path=lambda t:(HX(t),.55,-62),plant=False,floor=False,root=lambda t:(0,0,HP(t,.5)),legs=lambda t:{'Left':(8,4,84)},look=at_(-1.,.5,1.45),hands=hands(**{q:H([.28,.36,.08],(-.1,1,.3),(0,0,-1),8) for q in 'LR'}),face=dict(smile=con(1.))),
  fill=[((0,-1.6,2.8),(0,.55,.7),1.2,60,(1,.90,.84))],cam=dict(at=(0,-2.75,.52),look=(0,.55,.86),lens=26,fstop=9,focus=(0,.55,.8)),board=[1.0])
# 4
S('A perfect match',1.65,'Three heads, crash zoom','He squeezes them together. He is crying on both of them.',say='SELLER: A perfect match!',vo=[('v3',.12)],sup=[(.12,1.65,'A PERFECT|MATCH','sell')],blur=.2,
  v=VE((0,.42),lean=lambda t:(5+3*sin(t*7),0),hands=hands(**{q:H([.46,.16,.10],(.15,.9,-.35),(-1,.1,0),24,pole=(.8,-.4,.3)) for q in 'LR'}),face=dict(weep=con(1.),aa=con(.9))),
  p=P((-.36,.06),14,shoe='Left',look=at_(-.1,-1.6,1.4),lean=lambda t:(0,0),hands=hands(L=hip,R=hip),face=dict(shock=con(.6))),g=P((.36,.06),-14,shoe='Right',look=at_(.1,-1.6,1.4),hands=hands(L=hip,R=hip),face=dict(shock=con(.5))),
  world=dict(drops=10,confetti=(0,-.1,1.5,.6)),fill=KEY(0),
  cam=dict(at=[[0,(0,-2.2,1.5)],[.3,(0,-1.30,1.46)],[1.8,(0,-1.22,1.46)]],look=(0,.2,1.47),lens=24,roll=seq([0,-8],[9,-6]),fstop=9,focus='v'),board=[1.0])
# 5
FALL=lambda t0,sx:(lambda t:(lambda a:(V((.95*sin(a)*1.,0,.95*(cos(a)-1)+.16*ramp(t,t0,.5))),Quaternion((0,1,0),a)))(sx*1.50*ramp(t,t0,.5)**1.6))
FT=lambda A,t:(A['p'].point('LeftFoot',A['p'].head['LeftFoot']+V((0,-.05,.0)),t),A['g'].point('RightFoot',A['g'].head['RightFoot']+V((0,-.05,.0)),t))
S('Tied for life',2.0,'On the floor, tilted','The two red shoes, tied together with one bow. Then the rest of them falls over, one to each side.',say='SELLER: Tied for life! SOUND: two thuds.',vo=[('v4',.05)],sup=[(.05,2.0,'TIED FOR LIFE','selltop')],
  p=P((-.25,.30),4,shoe='Left',fling=FALL(1.02,-1),hands=hands(**{q:H([.36,.24,.12],(.8,.4,.2),(0,0,-1),4) for q in 'LR'}),look=at_(0,-1,.2),face=dict(shock=con(1.))),g=P((.25,.30),-4,shoe='Right',fling=FALL(1.14,1),hands=hands(**{q:H([.36,.24,.12],(.8,.4,.2),(0,0,-1),4) for q in 'LR'}),look=at_(0,-1,.2),face=dict(shock=con(.8))),
  world=dict(laces=FT),fill=[((-.6,-1.6,1.4),(0,.1,.1),.7,30,(1,.90,.84))],cam=dict(at=[[0,(.06,-.70,.20)],[.95,(.06,-.70,.20)],[1.45,(.02,-2.75,.55)],[9,(.02,-2.75,.55)]],look=[[0,(0,.3,.20)],[.95,(0,.3,.20)],[1.45,(0,.3,.38)]],lens=24,roll=con(-6),fstop=9,focus=(0,.15,.1)),board=[.5,1.8])
# 6
OP=(lambda t:ramp(t,1.42,.40),)*2
S('Your sole mate',4.0,'Two curtains','A game show. Two curtains, one red shoe under each. He pulls the cord. The music stops. Shrimp Detective and Melikoi look down at the shoes, and then at each other.',say='SELLER: And YOUR sole mate... is HIM!',vo=[('v5',.03)],sup=[(.05,1.42,'YOUR SOLE MATE','sell')],
  world=dict(booths=1,open=OP,unseen=dict(s=1.43,m=1.43)),v=VE((0,1.72),hands=hands(**{q:H(lambda t:[.18+.40*ramp(t,1.36,.22),.16,.0+.10*ramp(t,1.36,.22)],(.6,.6,.5),(0,.4,1),8) for q in 'LR'}),face=dict(weep=con(.8),glee=con(.7),aa=con(.8))),
  hero=HE(look=looks((0,(-BX,-3.,1.5)),(2.42,(0,1.5,.05)),(3.12,(BX,YS,1.62)),w=1.)),m=MB(look=looks((0,(BX,-3.,1.5)),(2.50,(0,1.5,.05)),(3.22,(-BX,YS,1.62)),w=1.)),
  fill=[((-1.4,-.6,2.6),(-BX,YS,1.2),.7,40,(1,.92,.84)),((1.4,-.6,2.6),(BX,YS,1.2),.7,40,(1,.92,.84))],
  cam=dict(at=[[0,(0,-1.95,1.24)],[1.9,(0,-1.62,1.24)],[9,(0,-1.62,1.24)]],look=(0,YS,1.24),lens=22,fstop=9,focus=(0,1.9,1.2)),board=[.35,3.75])
# 7
HIT=.62
S('A double portion',2.15,'Wide, still','They have both stepped out. They do not look at each other again. BANG and ZAP, at the same moment.',say='SOUND: BANG and ZAP together. Then a wet slump, and a small flop.',vo=[],
  world=dict(booths=1,open=(1,1)),v=VE((0,1.40),lean=lambda t:(0,0),look=looks((0,(-1.,1.2,1.5)),(.30,(1.,1.2,1.5)),w=1.),hands=hands(**{q:H([.26,.26,.14],(.1,.5,1),(0,1,0),6) for q in 'LR'}),face=dict(shock=con(1.3),weep=con(.5))),
  hero=HE(at=(-1.0,1.52),yaw=80,look=at_(0,1.40,1.5,w=1.),gun=dict(to=(0,1.40,1.32),up=.02,dur=.30,shots=[HIT]),left=hands(L=hip)),m=MB(at=(1.0,1.52),yaw=-80,look=at_(0,1.40,1.45,w=1.),face=dict(frown=con(.8))),
  beams=[dict(t0=HIT-.07,t1=1.05,to=(0,1.40,1.42),speed=26.,light=60)],
  hit=[dict(t=HIT,what='v',at=(0,1.40),keep='heart',h0=1.9,rot=(0,0,.2),k=dict(R=.50,H=.50,n=820,meat=12,spread=(.40,.66)),mid=1.0)],
  cam=dict(at=(0,-1.62,1.24),look=(0,YS,1.17),lens=22,fstop=9,focus=(0,1.9,1.2)),board=[.40,.72,2.0])
# 8
S('Case closed',3.7,'Both of them, still','He puts the gun away. Melikoi tries his foot.',say='SHRIMP DETECTIVE: Matchmaking is a crime. MELIKOI: They do fit, though.',vo=[('s3',.08),('m7',2.08)],
  world=dict(booths=1,open=(1,1)),piles=[dict(at=(0,1.62),keep='heart',rot=(0,0,.2),k=dict(R=.46,H=.46,n=760,meat=12))],
  hero=HE(at=(-.92,1.50),yaw=16,look=looks((0,(0,1.5,.5)),(.12,(-.2,-2.,1.5)),(3.0,(BX,YS,1.6)),w=1.),blinks=[1.1],face=dict(aa=seq([0,.35],[1.85,.35],[1.95,0]))),
  m=MB(at=(.92,1.50),yaw=-14,look=looks((0,(-.2,.2,1.15)),(1.95,(.50,-.1,.35)),w=1.),legs=lambda t:{'Right':(21*ramp(t,1.98,.3),3,6*ramp(t,1.98,.3),-30*ramp(t,1.98,.3))},face=dict(aa=con(.3),smile=step(2.05,0,.7))),
  cam=dict(at=(0,-1.35,1.18),look=(0,1.5,1.02),lens=25,fstop=9,focus=(0,1.9,1.2)),board=[1.0,3.0])
# 9
S('The book',1.8,'Card','Volume 3 stands in front of the salesman. The red shoe is still single.',say='MUSIC: one last sting.',sup=[(0,2.1,CREDIT,'credit')],
  world=dict(shelves=1,book=((.26,-.62,0.),-.12,-.06,1.),things=[dict(thing='box',at=Tr((-.42,-.74,0))@R_(.35,'Z'),k=dict(cols=1)),dict(thing='shoe',at=Tr((-.42,-.60,.122))@R_(.95,'Z'))]),
  piles=[dict(at=(-.36,.05),keep='heart',rot=(0,0,.2),k=dict(R=.50,H=.50,n=820,meat=12))],fill=[((-1.,-2.4,1.9),(0,-.3,.4),.9,40,(1,.92,.84))],
  cam=dict(at=[[0,(0,-2.42,.62)],[2.,(0,-2.32,.62)]],look=(0,-.3,.42),lens=30,fstop=9,focus=(.2,-.6,.4)),board=[1.])
SHOTS=S.L
