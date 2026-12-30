"""MELIKOI, ALSO A DETECTIVE, a commercial for Volume 3. m Melikoi, hero Shrimp Detective (the statue), c the client with the pearls, h her husband."""
from shotkit import *
TITLE='MELIKOI, ALSO A DETECTIVE'
DT=.8216; PL=(1.22,1.62); PH=.24
F=[((-1.3,-1.4,2.5),(0,1.3,1.5),1.3,34,(1,.93,.84))]
S=Film('lair',fill=F)
ME_=lambda at,yaw=0,**k:P(at,yaw,**{**dict(look=at_(at[0]*.4,-2.,1.5),lean=lambda t:(2+sh(t,.35),0)),**k})
def statue(**k): return P(PL,0,**{**dict(z=PH,lean=lambda t:(0,0),time=0.,look=at_(PL[0]-.05,-3.,1.95,w=1.),hands=hands(R=H([.17,.24,-.02],(-.9,.45,.25),(0,-.35,1),35),L=hip)),**k})
STAT=lambda **k:statue(**k)
wide_arms=lambda t0:hands(**{n:H(lambda t:mix([.22,.10,-.30],[.56,.20,.34],smooth((t-t0)/.22)),lambda t:mix([0,.2,-1],[.75,.35,.8],smooth((t-t0)/.22)),(0,.6,.6),6,pole=(.5,-.1,-.8)) for n in 'LR'})
# 1
S('Also a detective',2.25,'Low angle, crash zoom','The camera flies over the desk at Melikoi, a blue shrimp whose office is a shrine to Shrimp Detective. He throws his arms wide.',blur=.3,say='MELIKOI: Melikoi! Also a detective!',vo=[('m1',.05)],sup=[(.08,.90,'MELIKOI','sell'),(.90,2.25,'ALSO A|DETECTIVE','sell')],hero=STAT(),
  m=ME_((-.10,1.42),4,lean=lambda t:(14-20*ramp(t,.05,.25)+sh(t,.5),0),hands=wide_arms(.05),face=dict(aa=con(1.),smile=con(.8),shock=con(.8))),
  cam=dict(at=[[0,(-1.0,-2.5,1.15)],[.45,(-.35,.02,1.28)],[2.,(-.30,.10,1.28)]],look=[[0,(0,1.5,1.5)],[.45,(.10,1.5,1.53)],[2.,(.10,1.5,1.53)]],lens=[[0,24],[.45,18],[2.,18]],roll=seq([0,8],[.45,-8],[2.,-5]),shake_at=[.45],shake=.02,fstop=9,focus='m'),board=[1.0])
# 2
S('Same day',2.05,'Extreme wide close-up','He slams a magnifying glass to his eye and shoves his whole face at the lens. The case file is already stamped.',blur=.25,say='MELIKOI: Every case solved! Same day!',vo=[('m2',.04)],sup=[(.06,1.16,'EVERY CASE|SOLVED','sellleft'),(1.16,2.05,'SAME DAY!','sellleft')],
  world=dict(statue=0,things=[dict(thing='mag',at=lambda t:Tr((-.085,.60,1.655+.004*sin(t*50)))@R_(.12,'Z')@R_(-.55,'Y')),dict(thing='solved',at=lambda t:Tr((.225,.60,1.565+.004*sin(t*44)))@R_(-.20,'Z')@R_(.10,'Y'))]),
  m=ME_((0,1.0),0,look=at_(.0,-1.2,1.62),lean=lambda t:(15*ramp(t,.0,.18)+sh(t,.4),0),hands=hands(R=H([-.02,.30,.02],(-.25,.5,.8),(-.8,.1,.2),66,pole=(1.,-.1,-.6)),L=H([.30,.36,.10],(-.3,.5,.8),(-.5,-.8,.1),44,pole=(.9,-.1,-.8))),face=dict(aa=con(.85),smile=con(.9),shock=con(1.))),
  cam=dict(at=[[0,(.05,-.45,1.50)],[.2,(.05,.09,1.53)],[2.,(.05,.12,1.53)]],look=[[0,(0,1.,1.50)],[.2,(.05,1.,1.56)],[2.,(.05,1.,1.56)]],lens=[[0,20],[.2,18],[2.,17]],roll=seq([0,-9],[.2,7],[2.,4]),shake_at=[.2],shake=.015,fstop=11,focus='m'),board=[.8])
# 3
BG=(-.36,.55,DT)
S('Looking into it',1.65,'Medium, tilted','No words. A client puts her handbag on his desk. His eyes light up, and the handbag is spaghetti.',vo=[],say='SOUND: zap.',
  world=dict(statue=0,things=[dict(thing='bag',name='bag',at=Tr(BG)@R_(.3,'Z'))]),
  c=P((-1.15,.02),128,look=at_(*BG[:2],1.0),hands=hands(R=H(lambda t:mix([.10,.52,-.22],[.08,.36,.02],ramp(t,.75,.2)),(-.1,1,.1),(0,0,-1),20),L=H(lambda t:mix([.10,.45,-.22],[.08,.30,.05],ramp(t,.75,.2)),(-.1,1,.1),(0,0,-1),20)),face=dict(shock=step(.62,0,1.),gape=step(.70,0,.5))),
  m=ME_((.22,1.42),-18,look=at_(BG[0],BG[1],.95),lean=lambda t:(14,0),hands=hands(**{n:H([.24,.34,-.40],(-.1,1,-.1),(0,0,-1),4) for n in 'LR'}),face=dict(shock=con(1.1),smile=con(.5))),
  beams=[dict(t0=.50,t1=.95,to=(BG[0],BG[1],DT+.12),speed=26.,light=40)],
  hit=[dict(t=.60,what='bag',at=BG[:2],z=DT,mid=.12,puff=.22,k=dict(R=.20,H=.14,n=300,meat=6,rad=.0055))],
  cam=dict(at=(1.55,-.95,1.55),look=(-.32,.75,1.14),lens=27,roll=seq([0,-5],[9,-5]),fstop=7,focus=(-.1,.8,1.2)),board=[.35,.56,1.6])
# 4
S('It was me',1.25,'Close-up from the desk','The case is solved. He is very proud of himself.',say='MELIKOI: It was me!',vo=[('m3',.06)],sup=[(.06,1.25,'IT WAS ME!','sell')],piles=[dict(at=(.40,.74),z=DT,k=dict(R=.20,H=.20,n=300,meat=6,rad=.0055))],world=dict(statue=0),
  m=ME_((0,1.30),0,look=at_(.05,-1.5,1.2),lean=lambda t:(4+sh(t,.5),0),hands=hands(R=H([.085,.20,.03],(-.75,-.5,.15),(-.3,-.7,-.5),70,pole=(.9,-.1,-.1),thumb=-10),L=hip),face=dict(aa=con(.9),smile=con(1.),shock=con(.4))),
  cam=dict(at=[[0,(.24,-.02,1.06)],[1.3,(.22,.08,1.07)]],look=(.06,1.25,1.40),lens=20,roll=seq([0,9],[9,9]),fstop=8,focus='m'),board=[.6])
# 5
HB=(.18,-.16); CB=(.72,-.42)
S('Missing husband',2.85,'Side on, tilted, then a push in','He looks at the husband. Two beams, and the husband is spaghetti too. Another case solved.',say='MELIKOI: Missing husband? Found him!',vo=[('m4',.05),('m5',1.76)],sup=[(.06,1.02,'MISSING|HUSBAND?','sell'),(1.78,2.85,'FOUND HIM!','sell')],
  world=dict(statue=0),
  c=P(CB,205,look=looks((0,(.1,1.4,1.6)),(1.15,(HB[0],HB[1],.9)),w=.9),hands=hands(**{n:H(lambda t:mix([.20,.10,-.38],[.05,.24,.12],ramp(t,1.2,.2)),lambda t:mix([0,.2,-1],[-.3,.1,1],ramp(t,1.2,.2)),(-.6,-.5,.1),16) for n in 'LR'}),face=dict(shock=step(1.1,0,1.2),gape=step(1.15,0,.7))),
  h=P(HB,195,look=at_(.1,1.42,1.62),face={}),
  m=ME_((.12,1.36),-14,look=lambda t:(V((HB[0],HB[1],1.55)).lerp(V((-1.4,.1,1.5)),ramp(t,1.60,.2)),.9),lean=lambda t:(10+6*ramp(t,.6,.2)+sh(t,.4),0),hands=hands(L=H([.25,.30,-.40],(-.1,1,-.1),(0,0,-1),4),R=H(lambda t:mix([.25,.30,-.40],[.16,.50,-.12],ramp(t,1.6,.15)),lambda t:mix([-.1,1,-.1],[-.1,1,-.55],ramp(t,1.6,.15)),(0,-.3,-1),62,point=True)),face=dict(aa=con(.7),smile=con(.9),shock=con(1.))),
  beams=[dict(t0=1.04,t1=1.44,to=(HB[0],HB[1]+.1,1.45),speed=26.,light=50)],
  hit=[dict(t=1.12,what='h',at=HB,mid=1.1,k=dict(R=.44,H=.50,n=700,meat=9,spread=(.38,.64)))],
  cam=dict(at=[[0,(-2.05,.10,1.55)],[1.5,(-2.05,.10,1.55)],[1.8,(-1.62,-.10,1.25)],[2.8,(-1.58,-.08,1.25)]],look=[[0,(.2,.60,1.26)],[1.5,(.2,.60,1.26)],[1.8,(.2,.56,1.02)],[2.8,(.2,.56,1.02)]],lens=[[0,24],[1.5,24],[1.8,21],[2.8,21]],roll=seq([0,6],[1.5,6],[1.8,-6],[2.8,-5]),shake=.02,fstop=8,focus=(.15,.5,1.3)),board=[.55,1.10,2.35])
# 6
MX=(.47,1.50)
S('Way cooler',4.1,'Medium two-shot, then dead still','He leans on his statue of Shrimp Detective and compares. The music stops. The statue turns its head.',say='MELIKOI: Same hat! Same coat! Way cooler!',vo=[('m6',.04)],sup=[(.06,.95,'SAME HAT!','sell'),(.95,1.88,'SAME COAT!','sell'),(1.88,3.02,'WAY COOLER!','sell')],
  m=ME_(MX,-4,look=looks((0,(.6,-1.5,1.62)),(3.55,(1.22,1.45,1.92)),w=.9),lean=lambda t:(0+sh(t,.35)*(t<3.05),-4),hands=hands(L=H([.50,.16,.06],(.9,.25,.35),(0,-1,.1),8,pole=(.6,-.3,-.7)),R=H(lambda t:mix([.12,.10,.55],mix([.24,.30,.0],[.10,.22,.02],ramp(t,1.86,.15)),ramp(t,.93,.15)),lambda t:mix([-.3,-.1,1],[-.7,-.4,.1],ramp(t,.93,.15)),(0,-1,.1),lambda t:12+50*ramp(t,1.86,.15),pole=(1.,.2,-.2))),face=dict(aa=seq([0,.9],[2.95,.9],[3.08,0],[9,0]),smile=seq([0,1.],[3.55,1.],[3.75,0],[9,0]),shock=seq([0,.4],[3.55,.4],[3.7,1.4],[9,1.4]))),
  hero=STAT(look=lambda t:(V((PL[0]-.05,-3.,1.95)).lerp(V((MX[0],MX[1]-.2,1.62)),ramp(t,3.18,.40)),1.),blinks=[3.14]),
  cam=dict(at=[[0,(.30,-.42,1.66)],[3.04,(.80,-.36,1.60)],[3.06,(.86,-.36,1.60)],[9,(.86,-.36,1.60)]],look=[[0,(.62,1.5,1.70)],[3.04,(.86,1.5,1.62)],[3.06,(.86,1.5,1.62)],[9,(.86,1.5,1.62)]],lens=[[0,21],[3.04,23],[9,23]],roll=seq([0,-7],[3.04,-5],[3.06,0],[9,0]),fstop=7,focus=(.85,1.45,1.6)),board=[.4,1.3,2.3,3.9])
# 7
T6=(.10,1.30); HIT=.55
S('Out of stock',2.15,'Wide two-shot, still','BANG.',say='SOUND: BANG. Then a wet slump, and a small flop.',world=dict(desk=0),
  m=ME_(T6,-62,look=at_(PL[0],PL[1],1.85),lean=lambda t:(-6*ramp(t,.1,.2),0),hands=hands(**{n:H([.24,.26,.12],(.1,.3,1),(0,1,0),6) for n in 'LR'}),face=dict(shock=con(1.5),aa=con(.3))),
  hero=STAT(at=PL,yaw=-62-0,look=at_(T6[0],T6[1],1.62),time=.3,gun=dict(to=(T6[0],T6[1],1.38),up=-.05,dur=.32,shots=[HIT])),
  hit=[dict(t=HIT,what='m',at=T6,keep='melhat',h0=1.75,rot=(.12,0,.3),k=dict(R=.46,H=.42,n=720,meat=10,spread=(.40,.66)),mid=1.0)],
  cam=dict(at=(.55,-1.55,1.42),look=(.62,1.4,1.12),lens=23,fstop=8,focus=(.6,1.3,1.3)),board=[.35,.62,2.05])
# 8
S('Case closed',3.5,'Close-up, still','Shrimp Detective, still on his plinth, tells us what this was.',say='SHRIMP DETECTIVE: Identity theft. Case closed. Same day.',vo=[('s1',.06)],
  hero=STAT(yaw=-24,time=.3,look=looks((0,(.10,1.30,.5)),(.18,(.62,-1.4,1.66)),w=1.),blinks=[1.5],hands=hands(R=H([.12,.30,-.10],(-.55,.6,.75),(-.6,-.5,0),60,pole=(.9,.1,-.8)),L=hip),face=dict(aa=con(.35))),
  cam=dict(at=(.72,.12,1.62),look=(1.14,1.62,1.66),lens=30,fstop=6,focus='s'),board=[1.2])
# 9
S('The book',1.75,'Card','Volume 3 stands on the desk next to what is left of Melikoi. His hat still has the price tag on.',say='MUSIC: one last sting.',sup=[(0,2.1,CREDIT,'credit')],
  world=dict(statue=0,book=((-.30,.52,DT),.16,-.06,.80)),piles=[dict(at=(.34,.50),z=DT,keep='melhat',dz=-.01,ks=.80,rot=(.10,0,.35),k=dict(R=.27,H=.20,n=460,meat=8,spread=(.40,.64)))],
  cam=dict(at=[[0,(.02,-1.42,1.32)],[2.,(.02,-1.33,1.32)]],look=(.03,.55,1.125),lens=42,fstop=7,focus=(-.1,.5,1.1)),board=[1.])
SHOTS=S.L
