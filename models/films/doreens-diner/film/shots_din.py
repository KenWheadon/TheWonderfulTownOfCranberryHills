"""DOREEN'S DINER, a commercial for Volume 3. d Doreen, hero Shrimp Detective (the customer who has been waiting), m Melikoi (the cook), t the trucker, g Granny. The counter runs along X, its top at Z0; customers sit at +Y and face -Y (yaw 0), Doreen stands at -Y and faces +Y (yaw 180)."""
from shotkit import *
from v3 import sit
TITLE="DOREEN'S DINER"; Z0=1.05; ST=-.075; YK=-2.15; XS=.9
S=Film('diner',view='K')
DO=lambda at,yaw=180,**k:P(at,yaw,**{**dict(look=at_(at[0]*.5,3.,1.5,w=.8),lean=lambda t:(2+.5*sin(t*1.5),0),hands=hands(**{q:H([.21,.36,-.215],(-.45,1,-.1),(0,0,-1),14) for q in 'LR'}),face=dict(bored=con(.5))),**k})
SI=lambda x,**k:P((x,.86),0,**{**dict(z=ST,post=sit,floor=False,plant=False,look=at_(x,-1.5,1.5),lean=lambda t:(3+.6*sin(t*1.4),0),hands=hands(**{q:H([.17,.40,-.235],(-.35,1,0),(0,0,-1),16) for q in 'LR'})),**k})
COOK=lambda x=0.,**k:P((x,-2.66),180,**{**dict(cook=1,look=at_(x,1.,1.5),lean=lambda t:(3,0),hands=hands(**{q:H([.22,.34,-.18],(-.2,1,.1),(0,0,-1),10) for q in 'LR'})),**k})
FL=lambda x,y=.6:[((x-.9,y+1.2,2.3),(x,-.6,1.45),.7,16,(1,.88,.72))]
FW=lambda x:[((x-.8,-1.3,2.2),(x,.8,1.4),.7,18,(1,.88,.72)),((x+1.,-.9,1.9),(x,.8,1.4),.5,9,(1,.80,.60))]
# 1
S("Doreen's Diner",1.7,'Crash zoom over the counter','The camera is the only one here in a hurry. It flies past a customer in a trench coat and stops at Doreen, who has bees in her hair and does not care.',blur=.3,say="DOREEN: Doreen's Diner.",vo=[('d1',.42)],sup=[(.08,1.8,"DOREEN'S DINER",'sell')],
  d=DO((0,-.62),face=dict(bored=con(.9),aa=con(.12))),hero=SI(XS),m=COOK(-.55,look=at_(-1.6,-1.5,1.4)),fill=FL(0),
  cam=dict(at=[[0,(.62,2.9,1.62)],[.45,(.10,.34,1.46)],[2.,(.09,.27,1.46)]],look=[[0,(.25,-.6,1.42)],[.45,(.0,-.7,1.55)],[2.,(.0,-.7,1.55)]],lens=[[0,24],[.45,20],[2.,20]],roll=seq([0,-8],[.45,8],[2.,6]),shake_at=[.45],shake=.02,fstop=9,focus='d'),board=[1.1])
# 2
S('Fresh honey',2.4,'Wide close-up, tilted','She holds the pancakes out to us with no expression at all.',say='DOREEN: Fresh honey. Straight from the waitress.',vo=[('d2',.04)],sup=[(.06,.98,'FRESH|HONEY','sellmidleft'),(.98,2.4,'STRAIGHT|FROM THE|WAITRESS','sellmidleft')],blur=.2,
  world=dict(things=[dict(thing='pancakes',at=lambda t:Tr((.02,-.42+.34*ramp(t,.0,.18),1.205))@R_(.16,'X'),k=dict(honey=0))]),fill=FL(0),
  d=DO((0,-.60),lean=lambda t:(6,0),hands=hands(**{q:H(lambda t:[.125,.20+.31*ramp(t,.0,.18),-.10],(-.25,1,.1),(-.3,.1,1),18,pole=(.9,-.1,-.6)) for q in 'LR'}),face=dict(bored=con(.9),aa=con(.12))),
  cam=dict(at=[[0,(-.10,.70,1.50)],[2.3,(-.06,.52,1.48)]],look=(.30,-.6,1.50),lens=20,roll=seq([0,-9],[9,-7]),fstop=9,focus=(0,-.35,1.4)),board=[1.4])
# 3
SK=(-.02,-.205)
S('Straight from the waitress',1.75,'Low, side on','No words. She tips her head, and honey runs out of the front door of the hive.',say='SOUND: a long, slow glug.',vo=[],
  world=dict(things=[dict(thing='pancakes',at=Tr((*SK,Z0)),k=dict(honey=0))],pour=dict(t0=.35,dur=.30,to=(*SK,Z0+.108),grow=1),bees=9),fill=[((-1.2,.9,2.0),(0,-.3,1.3),.7,18,(1,.86,.66))],
  d=DO((-.02,-.80),look=lambda t:(V((-.02,.10,.55)),.95),lean=lambda t:(30*ramp(t,-.1,.35)+4,0),hands=hands(**{q:H([.30,.30,-.42],(-.35,1,-.2),(0,0,-1),10) for q in 'LR'}),face=dict(bored=con(.8))),
  cam=dict(at=(-1.02,.42,1.27),look=(-.03,-.26,1.31),lens=30,roll=seq([0,5],[9,5]),fstop=7,focus=(0,-.1,1.2)),board=[1.35])
# 4
S('Bees included',1.4,'Close-up, tilted the other way','A happy customer. Doreen shows him off with her pencil.',view='W',say='DOREEN: Bees included.',vo=[('d3',.12)],sup=[(.12,1.4,'BEES INCLUDED','sell')],
  world=dict(beeson='t',nbees=26,bees=5,things=[dict(thing='pancakes',at=Tr((-.92,.18,Z0)),k=dict(honey=1.)),dict(thing='fork',who='t',hand='Right')]),fill=FW(-.9),
  t=SI(-.9,look=at_(-.7,-1.,1.5),hands=hands(R=H([.20,.32,.10],(-.5,.6,.6),(-.5,-.3,.3),62),L=H([.17,.40,-.235],(-.35,1,0),(0,0,-1),16)),face=dict(smile=con(.5),mm=con(.3))),
  d=DO((-1.52,-.52),16,look=at_(-.4,-2.,1.5,w=.8),hands=hands(L=H([.30,.34,.10],(.75,.4,.25),(0,-.4,-1),62,point=True),R=hip),face=dict(bored=con(.6),aa=con(.35))),
  cam=dict(at=[[0,(-.95,-1.62,1.50)],[1.6,(-.98,-1.48,1.50)]],look=(-1.13,.6,1.50),lens=29,roll=seq([0,8],[9,8]),fstop=8,focus='t'),board=[.8])
# 5
MN=lambda t:Tr((XS,.47,1.265-.36*ramp(t,9,.3)))@R_(-.12,'X')
HM=hands(**{n:H([.245,.40,.01],(-.75,.62,.15),(.1,-.6,.0),40,pole=(.8,.1,-.8)) for n in "LR"})
WEBS=[((XS-.15,.74,1.795),(XS-.50,.33,Z0+.19),(XS-.23,.74,1.43)),((XS+.15,.74,1.795),(XS+.50,.33,Z0+.19),(XS+.23,.74,1.43))]
BOTTLES=[dict(thing='ketchup',at=Tr((XS+q*.50,.33,Z0))) for q in(-1,1)]
S('Slow food',2.35,'The camera races along the counter','It passes the man with the bees and Granny, who has fallen asleep, and stops at a customer behind a menu. He has been here so long that he has cobwebs.',view='W',blur=.25,say='DOREEN: Slow food. Slower service.',vo=[('d4',.05)],sup=[(.06,1.14,'SLOW FOOD','sell'),(1.14,2.35,'SLOWER SERVICE','sell')],
  world=dict(beeson='t',nbees=14,web=WEBS,things=[dict(thing='menu',at=MN(0)),*BOTTLES,dict(thing='pancakes',at=Tr((-.92,.18,Z0)))]),fill=FW(-.4)+FW(XS),
  t=SI(-.9),g=SI(0.,look=at_(0,.2,.9,w=.6),lean=lambda t:(26+1.2*sin(t*2),6),face=dict(blink=con(1.),mm=con(.4)),hands=hands(**{q:H([.10,.34,-.20],(-.6,.8,.1),(0,0,-1),10) for q in 'LR'})),hero=SI(XS,hands=HM),
  cam=dict(at=[[0,(-1.35,-1.05,1.50)],[.35,(-1.05,-1.05,1.50)],[1.15,(.50,-.75,1.52)],[2.4,(.62,-.58,1.52)]],look=[[0,(-.75,.8,1.38)],[.35,(-.55,.8,1.38)],[1.15,(XS,.8,1.47)],[2.4,(XS,.8,1.47)]],lens=[[0,22],[2.4,24]],roll=seq([0,-7],[1.15,6],[2.4,3]),fstop=8,focus=(.1,.75,1.45)),board=[.25,1.75])
# 6
S('That is a crime',3.85,'Close-up, still','The menu goes down. It is Shrimp Detective. The music stops, and the gun comes up.',view='W',say="SHRIMP DETECTIVE: I ordered spaghetti. Yesterday. That's a crime.",vo=[('s2',.30)],
  world=dict(web=WEBS,things=[*BOTTLES,dict(thing='menu',at=lambda t:Tr((XS,.47-.10*ramp(t,.05,.3),1.265-.62*ramp(t,.05,.3)))@R_(-.12-1.0*ramp(t,.05,.3),'X'),t1=.32)]),fill=FW(XS),
  hero=SI(XS,look=at_(XS-.35,-1.5,1.50,w=1.),blinks=[1.3],gun=dict(to=(XS-.42,-1.6,1.42),up=2.62,dur=.35),left=hands(L=H([.17,.40,-.235],(-.35,1,0),(0,0,-1),16)),face=dict(aa=con(.35))),
  cam=dict(at=(.70,-.66,1.50),look=(.88,.86,1.49),lens=29,fstop=7,focus='s'),board=[.9,3.4])
# 7
S('One spaghetti',1.35,'Over his shoulder, still','Doreen looks at the gun. Then she calls the order through to the kitchen.',view='K',say='DOREEN: One spaghetti.',vo=[('d5',.24)],fill=FL(.4),
  hero=SI(XS,gun=dict(to=(.42,-.7,1.40),hold=1)),m=COOK(-.42,look=at_(-1.6,-1.5,1.4)),
  d=DO((.36,-.72),look=lambda t:(V((.9,.9,1.45)).lerp(V((-1.7,-.95,1.5)),ramp(t,.10,.25)),.95),hands=hands(L=H([.12,.34,.02],(-.5,.8,.5),(-.3,-.2,1),35),R=H([.10,.36,.10],(-.5,.5,-.6),(-.4,-.4,-.6),62)),face=dict(bored=con(.6),aa=con(.4))),
  world=dict(things=[dict(thing='pad',who='d',hand='Left',off=Tr((0,-.03,.06)))]),
  cam=dict(at=(.38,1.80,1.62),look=(.34,-.7,1.50),lens=26,fstop=7,focus='d'),board=[.75])
# 8
S('The cook',1.1,'Push in on the kitchen hatch','The cook is Melikoi, in a paper hat with the price tag still on. His eyes light up.',view='K',say='SOUND: a rising hum.',vo=[],fill=[((-.8,-.7,2.1),(0,-2.6,1.6),.6,16,(1,.85,.65)),((.9,-.9,1.8),(0,-2.6,1.6),.4,8,(.6,.8,1.))],
  m=COOK(0.,look=at_(.6,1.,1.52,w=1.),face=dict(smile=con(1.),frown=con(.2),aa=con(.25))),charge=[.25,.5],
  cam=dict(at=[[0,(.12,-.55,1.52)],[1.2,(.08,-1.12,1.57)]],look=(0,-2.6,1.66),lens=27,fstop=5.6,focus='m'),board=[.95])
# 9
PT=(XS-.12,.10); HIT=.42
S('Served',2.05,'Wide, side on, still','The beams go right past Doreen. Shrimp Detective gets his spaghetti.',view='A',say='SOUND: zap. Then a wet slump, and a small flop.',vo=[],fill=[((-1.4,.9,2.4),(.5,0,1.3),.9,26,(1,.88,.70))],
  hero=SI(XS,gun=dict(to=(-.10,-.7,1.40),hold=1),face=dict(shock=step(.30,0,1.4))),m=COOK(.42,look=at_(XS,.86,1.45,w=1.),face=dict(smile=con(1.))),
  d=DO((-.22,-.70),look=at_(.0,.2,1.1,w=.8),hands=hands(L=H([.10,.32,-.02],(-.5,.8,.5),(-.3,-.2,1),35),R=H([.08,.33,.06],(-.5,.5,-.6),(-.4,-.4,-.6),62)),face=dict(bored=con(.7))),
  world=dict(things=[dict(thing='plate',at=Tr((*PT,Z0))),dict(thing='pad',who='d',hand='Left',off=Tr((0,-.03,.06)))]),
  beams=[dict(t0=.25,t1=.80,to=(XS,.80,1.46),speed=26.,light=60)],
  hit=[dict(t=HIT,what='s',at=PT,z=Z0,pc=(XS,.80,1.30),keep='hat',h0=1.95,dz=-.012,ks=.62,rot=(.10,0,3.4),k=dict(R=.155,H=.15,n=420,meat=6,rad=.0052))],
  cam=dict(at=(-1.92,.98,1.72),look=(.42,-.42,1.33),lens=21,fstop=9,focus=(.5,-.2,1.3)),board=[.36,.60,1.95])
# 10
S('Order up',1.4,'Low, over the plate','She puts his plate under the light. In the hatch the cook has never been happier.',view='K',say='DOREEN: Order up. SOUND: ding.',vo=[('d6',.18)],fill=FL(.3),
  world=dict(things=[dict(thing='plate',at=Tr((.30,.12,Z0)))]),piles=[dict(at=(.30,.12),z=Z0+.012,keep='hat',dz=-.012,ks=.62,rot=(.10,0,3.4),k=dict(R=.15,H=.15,n=420,meat=6,rad=.0052))],
  d=DO((.02,-.64),look=at_(.2,1.6,1.42,w=.9),face=dict(bored=con(.6),aa=con(.35))),m=COOK(-1.0,look=at_(.2,.6,1.3,w=1.),face=dict(smile=con(1.2),aa=con(.3))),
  cam=dict(at=[[0,(.30,1.12,1.33)],[1.6,(.28,1.04,1.33)]],look=(-.02,-.7,1.44),lens=25,fstop=8,focus='d'),board=[.7])
# 11
S('The book',1.8,'Card','Volume 3 stands on the counter next to his spaghetti. Behind it, a blue hand reaches for the hat.',view='K',say='MUSIC: one last sting.',sup=[(0,2.1,CREDIT,'creditleft')],fill=[((.9,1.5,2.1),(.1,0,1.3),.8,20,(1,.90,.78))],
  world=dict(book=((.27,.02,Z0),pi+.14,-.06,.70),things=[dict(thing='plate',at=Tr((-.27,.08,Z0))@Matrix.Scale(1.35,4))]),
  piles=[dict(at=(-.27,.08),z=Z0+.014,keep='hat',dz=-.012,ks=.78,rot=(.10,0,3.3),k=dict(R=.20,H=.19,n=460,meat=7,rad=.0054))],
  m=P((-.72,-.62),180-24,look=at_(-.27,.10,1.32,w=1.),cook=1,lean=lambda t:(16*ramp(t,.4,.5),0),hands=hands(L=H([.22,.10,-.38],(0,.2,-1),(-1,0,0),20),R=H(lambda t:mix([-.50,-.25,1.25],[-.30,-.075,1.485],ramp(t,.5,.5)),(-.1,1,-.35),(0,-.35,-1),22,world=1,pole=(.9,-.1,.1))),face=dict(smile=con(1.))),
  cam=dict(at=[[0,(.0,1.66,1.44)],[2.,(.0,1.58,1.44)]],look=(-.03,-.05,1.45),lens=32,fstop=7,focus=(0,.05,1.3)),board=[1.4])
SHOTS=S.L
