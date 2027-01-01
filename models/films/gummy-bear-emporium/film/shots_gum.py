"""THE GUMMY BEAR EMPORIUM, a commercial for Volume 3. y the man in the loud shirt, who is a guy selling gummy bears; g Granny, hero Shrimp Detective; the Tracksuit Crab (blue sleeve, claw) and Dry Eye Eel (red sleeve, hand) come through the wall from next door. That wall is at +Y; people face the camera at -Y (yaw 0). Customers stand at +X, the guy at -X."""
from shotkit import *
TITLE='GUMMY BEAR EMPORIUM'; HC=(1.0,2.3,1.42); CT=.98
S=Film('gum')
GY=lambda at,yaw=0,**k:P(at,yaw,**{**dict(look=at_(at[0]*.3,-3.,1.6,w=.8),lean=lambda t:(3+1.5*sin(t*5),0)),**k})
KEY=lambda x,y=0.,z=1.4:[((x-1.0,y-2.0,2.5),(x,y,z),.9,34,(1,.95,.90)),((x+1.3,y-1.5,1.9),(x,y,z),.6,12,(1,.80,.84))]
BAR=[(-1.3+2.6*((i*37)%101)/100,-.57+.17*sin(i*2.4),CT+.03+.05*((i*13)%7)/7*(1-abs(-1.3+2.6*((i*37)%101)/100)/1.5)) for i in range(330)]
COUNTER=dict(thing='heap',at=Tr((0,0,0)),k=dict(pts=BAR,size=.06))
flap=lambda *k:(lambda t:max([0]+[ramp(t,a,.10)*(1-ramp(t,b,.16)) for a,b in k]))
# 1
S('Gummy Bear Emporium',1.9,'Crash zoom over the counter','He bursts out of a counter full of gummy bears with his arms in the air. The shelves behind him are full. So far.',blur=.3,say='GUY: Gummy Bear Emporium!',vo=[('y1',.30)],sup=[(.28,1.9,'GUMMY BEAR|EMPORIUM','sell')],
  y=GY((0,0),root=lambda t:(0,0,-.75*(1-ramp(t,.02,.24))),floor=False,plant=False,hands=hands(**{q:H(lambda t:[.34,.22,.10+.30*ramp(t,.06,.22)],(.3,.3,1),(0,1,.1),8,pole=(.9,-.1,-.4)) for q in 'LR'}),face=dict(glee=con(1.),smile=con(.8),aa=con(.9))),
  world=dict(things=[COUNTER],burst=(0,-.5,CT+.06,70,.05)),fill=KEY(0),
  cam=dict(at=[[0,(0,-2.9,1.66)],[.42,(.02,-1.62,1.62)],[1.9,(.02,-1.52,1.62)]],look=(.05,.2,1.40),lens=21,roll=seq([0,8],[.42,-6],[1.9,-4]),shake_at=[.05],shake=.02,fstop=9,focus='y'),board=[1.0])
# 2
S('Here until we are not',2.0,'Close-up, tilted','He leans in to tell us. Behind him the poster lifts, and a claw in a blue tracksuit sleeve takes a jar.',blur=.2,say="GUY: We're here until we're not!",vo=[('y2',.05)],sup=[(.05,.72,"WE'RE HERE",'sellleft'),(.72,1.9,"UNTIL|WE'RE NOT",'sellleft')],
  y=GY((-.34,.10),8,lean=lambda t:(13,0),look=at_(-.1,-1.8,1.5),hands=hands(L=H([.16,.46,.06],(-.1,1,.5),(0,-.2,-1),60,point=True),R=hip),face=dict(smile=con(.9),aa=con(.6))),
  world=dict(things=[COUNTER],flap=flap((.35,1.35)),arms=[dict(kind='claw',jobs=[dict(t=.86,what=32,out=.34,pull=.36,hold=.1)])],gone=[]),fill=KEY(-.2),
  cam=dict(at=[[0,(.10,-1.22,1.52)],[2.,(.12,-1.12,1.52)]],look=(.12,.4,1.46),lens=23,roll=con(7),fstop=11,focus='y'),board=[.90])
# 3
G3=[7,8,9,16,17,20,21,28,29,32]
S('Before everything is stolen',1.7,'The wall, level, wide','No words. Two arms clear the shelves like a card trick. Then the poster drops back, perfectly straight.',say='SOUND: clink, clink, clink, clink. Then a very neat flap.',vo=[],shutter=.12,
  world=dict(counter=0,flap=flap((.0,1.42)),gone=[32],arms=[dict(kind='claw',jobs=[dict(t=.24,what=20,out=.16,pull=.12),dict(t=.56,what=31,out=.14,pull=.12),dict(t=.88,what=8,out=.14,pull=.12),dict(t=1.20,what=19,out=.14,pull=.14)]),
    dict(kind='eel',jobs=[dict(t=.38,what=21,out=.16,pull=.12),dict(t=.70,what=9,out=.14,pull=.12),dict(t=1.02,what=33,out=.14,pull=.14)])]),
  cam=dict(at=(.62,-.62,1.40),look=(.62,2.3,1.36),lens=24,fstop=11,focus=(.6,2.1,1.4)),board=[.24,1.02])
# 4
S('Not kidding',2.45,'He holds the camera','He grabs the camera and shakes it. Behind him a whole shelf empties.',say="GUY: Buy them before they're stolen! I'm not kidding!",vo=[('y3',.04)],sup=[(.05,1.22,"BEFORE THEY'RE|STOLEN",'sell'),(1.22,2.3,"NOT KIDDING",'sell')],
  y=GY((-.12,-.05),lean=lambda t:(12+2*sin(t*17),0),look=at_(0,-1.3,1.55),hands=hands(**{q:H([.30,.50,.14],(.05,1,.25),(-1,.1,0),30,pole=(.9,-.1,-.5)) for q in 'LR'}),face=dict(frown=con(.6),shock=con(.5),aa=con(.9))),
  world=dict(counter=0,flap=lambda t:1.,gone=[32,20,31,8,19,21,9,33],arms=[dict(kind='claw',jobs=[dict(t=.35,what=7,out=.2,pull=.2),dict(t=.95,what=23,out=.2,pull=.2),dict(t=1.6,what=10,out=.2,pull=.2)]),dict(kind='eel',jobs=[dict(t=.65,what=22,out=.2,pull=.2),dict(t=1.3,what=34,out=.2,pull=.2),dict(t=1.95,what=11,out=.2,pull=.2)])]),fill=KEY(0),
  cam=dict(at=lambda t:V((.02+.018*sin(t*31),-.98+.02*sin(t*23),1.54+.014*sin(t*37))),look=lambda t:V((.14+.03*sin(t*29),.5,1.50+.02*sin(t*33))),lens=20,roll=lambda t:5*sin(t*19),fstop=11,focus='y'),board=[.65])
# 5
S('Please pay us',2.45,'Side on, tilted','At last, a customer with money. He begs. Granny holds out a dollar. The red arm gets there first. Behind her, somebody in a hat is next in line.',say='GUY: Nobody pays us! Please! Pay us!',vo=[('y4',.03)],sup=[(.85,2.3,'PLEASE PAY US','selltop')],
  y=GY((-.30,.25),68,look=at_(.9,.25,1.35,w=1.),lean=lambda t:(14+3*sin(t*9),0),hands=hands(**{q:H(lambda t:[.10+.06*abs(sin(t*6)),.40,.02],(-.25,1,.25),(-.3,0,1),16) for q in 'LR'}),face=dict(frown=con(-.3),shock=con(.7),aa=con(.7))),
  g=P((1.02,.25),-78,look=looks((0,(-.3,.25,1.5)),(1.70,(.5,.3,1.2)),w=1.),hands=hands(R=H([.10,.42,-.02],(-.1,1,.1),(-.9,0,-.3),50),L=hip),face=dict(smile=step(1.6,.5,0))),
  hero=P((1.78,.95),-80,look=at_(-.4,.25,1.5),hands=hands(R=H([.14,.34,-.02],(-.1,1,.3),(-.9,0,-.3),50),L=hip)),
  world=dict(counter=0,flap=lambda t:1.,gone=.72,things=[dict(thing='dollar',who='g',hand='Right',off=R_(pi/2,'Z')@Tr((0,0,.05)),name='buck',t1=1.50),dict(thing='dollar',who='s',hand='Right',off=R_(pi/2,'Z')@Tr((0,0,.05)))],arms=[dict(kind='eel',jobs=[dict(t=1.50,what='buck',at=(.56,.27,1.24),out=.35,pull=.35,hold=.05)])]),fill=KEY(.1,0),
  cam=dict(at=(.42,-1.85,1.42),look=(.45,.4,1.36),lens=24,roll=con(-6),fstop=10,focus='y'),board=[.6,1.49])
# 6
S('Just a guy',2.55,'Wide, a slow push in','He is back behind the counter with his arms out. Every shelf is empty. He has one gummy bear left, and then he does not.',say="GUY: It's me! Just a guy with some gummy bears!",vo=[('y5',.04)],sup=[(.05,.72,"IT'S ME",'sell'),(.72,2.3,'A GUY WITH SOME|GUMMY BEARS','sell')],
  y=GY((-.05,0),look=looks((0,(0,-3,1.6)),(2.12,(.45,-.4,1.3)),w=.9),hands=hands(L=H([.24,.44,.17],(.1,1,.1),(0,0,1),6,pole=(.8,-.2,-.7)),R=H([.50,.16,.16],(.8,.5,.3),(0,.3,1),6,pole=(.7,-.2,-.7))),face=dict(smile=seq([0,1.],[2.0,1.],[2.15,0]),aa=con(.6))),
  world=dict(gone=1.,flap=lambda t:1.,things=[dict(thing='bear',who='y',hand='Left',off=Tr((-.02,-.01,.0))@R_(-pi/2,'Y'),k=dict(size=.20,col='red'),name='last',t1=1.95)],arms=[dict(kind='claw',jobs=[dict(t=1.95,what='last',at=(.20,-.46,1.60),out=.28,pull=.24,hold=.05)])]),fill=KEY(0),
  cam=dict(at=[[0,(.12,-2.15,1.52)],[2.5,(.12,-1.75,1.50)]],look=(.16,.4,1.44),lens=23,roll=seq([0,4],[2.5,0]),fstop=10,focus='y'),board=[.9,1.95])
# 7
HIT=4.35
S('One gummy bear, please',5.45,'Two-shot, level, still','The music stops. The next customer puts a dollar down in the air between them. It is Shrimp Detective. The guy looks at his shop. There is nothing in it. BANG.',say="SHRIMP DETECTIVE: One gummy bear, please. GUY: I'm... just a guy.",vo=[('s1',.25),('y6',2.25)],
  y=GY((-.62,.95),60,look=looks((0,(.6,.95,1.5)),(1.55,(-1.3,2.3,1.5)),(2.15,(.6,.95,1.55)),w=1.),lean=lambda t:(1,0),hands=hands(**{q:H([.24,.22,-.16],(.1,.6,-.5),(0,.5,1),10) for q in 'LR'}),face=dict(shock=seq([0,0],[1.6,0],[1.9,.8]),aa=con(.2))),
  hero=P((.66,.95),-80,look=at_(-.62,.95,1.50,w=1.),gun=dict(to=(-.62,.95,1.30),up=3.45,dur=.35,shots=[HIT]),left=hands(L=H([.10,.40,-.02],(-.1,1,.3),(-.9,0,-.3),50))),
  world=dict(counter=0,gone=1.,flap=lambda t:1-ramp(t,.05,.16),things=[dict(thing='dollar',who='s',hand='Left',off=R_(pi/2,'Z')@Tr((0,0,.05)))]),
  hit=[dict(t=HIT,what='y',at=(-.62,.95),keep='tag',h0=1.9,rot=(0,0,.25),k=dict(R=.44,H=.44,n=760,meat=11,spread=(.40,.62)),mid=1.0)],fill=[((-.6,-1.6,2.6),(0,.95,1.2),1.,40,(1,.95,.90))],
  cam=dict(at=(0,-2.1,1.22),look=(0,.95,1.04),lens=28,fstop=9,focus=(0,.95,1.3)),board=[.8,1.95,4.15,5.38])
# 8
S('False advertising',2.7,'Close-up, still','He tells us what this was. Behind him the poster swings up. The Tracksuit Crab and Dry Eye Eel look out, chewing. He does not turn around.',say='SHRIMP DETECTIVE: False advertising is a crime.',vo=[('s2',.12)],
  hero=P((-.16,.30),8,look=at_(-.05,-2.,1.52,w=1.),blinks=[1.9],hands=hands(R=hip,L=hip),face=dict(aa=con(.35))),
  world=dict(counter=0,gone=1.,flap=lambda t:ramp(t,.55,.22),crab=dict(x=1.20,y=2.70,z=.83,s=.66,look=(.2,-.9,1.45),lid=.35,chew=lambda t:t*13,mouth=.06),eel=dict(at=(.80,2.74,-.16),facing=28,open=lambda t:.10+.10*sin(t*12),lid=.45)),fill=KEY(-.1,.3)+[((.9,1.3,2.0),(1.0,2.7,1.4),.3,9,(1,.95,.88))],
  cam=dict(at=(.34,-1.05,1.50),look=(.38,1.2,1.46),lens=31,fstop=20,focus=(.1,1.1,1.5)),board=[1.5])
# 9
S('The book',2.2,'Card','Volume 3 stands on the counter next to what is left of the guy. Then a claw comes and takes that too.',say='MUSIC: one last sting.',sup=[(0,2.3,CREDIT,'creditleft')],
  world=dict(gone=1.,flap=lambda t:1.,book=((.30,-.52,CT),-.14,-.06,.72),arms=[dict(kind='claw',jobs=[dict(t=1.50,what='vol',at=(.36,-.50,CT+.56),out=.35,pull=.32,hold=.22)])]),
  piles=[dict(at=(-.34,-.55),z=CT,keep='tag',ks=.8,rot=(0,0,.15),k=dict(R=.22,H=.20,n=460,meat=7,rad=.0054))],fill=[((-.8,-2.2,2.3),(0,-.5,1.2),.9,26,(1,.94,.88))],
  cam=dict(at=[[0,(.02,-2.05,1.42)],[2.1,(.02,-1.97,1.42)]],look=(.02,-.4,1.28),lens=32,fstop=9,focus=(.2,-.55,1.3)),board=[.9,1.55])
SHOTS=S.L
