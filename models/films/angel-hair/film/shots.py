"""ANGEL HAIR. 24 pictures a second, metres and seconds. s = Detective Shrimp, e = Chief Eel, c = the Cheeto Clown, l = the client, d = Dennis the moth, w = Eye Witness, k = the other one (only ever a shape). v = Shrimp's narration."""
import math
from mathutils import Vector, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
V=Vector; sin,pi=math.sin,math.pi; WK=.125; DT=.79*1.04
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
def WLK(at,yaw,t0,**k): d=dict(clip='16_15',t0=t0,time=1.,at=at,yaw=yaw,travel=(0,2.),face={}); d.update(k); return d
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
# ------------------------------------------------ the walk home
SH('Already home',5.9,'Wide','Night, rain, one good lamp. "Some cases come to you. This one... was already home."',set='street',vo=[('v1',.7)],hero=WLK((7.45,1.45),90,.05,clip='37_01',time=.75,z=WK,look=at_(20,.6,1.5,w=.5)),fill=[((8.2,-1.6,3.2),(8.6,1.4,1.1),1.2,120,(1.,.76,.5)),((8.0,3.6,3.2),(8.9,1.4,1.4),.8,70,(.5,.66,1.))],cam=dict(at=(12.3,-1.7,.60),look=(9.3,1.5,1.42),lens=26,fstop=5.6,focus=(9.4,1.4,1.4)),board=[4.2])
# ------------------------------------------------ the dining room. She sits at x=-.86 facing him, he sits at x=+.86
LOW=-.45; WF=V((-.80,0,1.17)); HF=V((.80,0,1.17))
eatw=hands(L=H([.17,.33,-.03],(-.5,1,-.05),(0,0,-1),8,pole=(1,0,-.5)),R=H([.17,.33,-.03],(-.5,1,-.05),(0,0,-1),8,pole=(1,0,-.5)))
def HU(**k): d=P((.89,0),-90,z=LOW,look=at_(*WF),hands=eatw); d.update(k); return d
hfill=[((.05,-.75,1.95),(.8,0,1.2),.5,13,(1,.80,.55))]; hcu=dict(at=(-.18,-.36,1.27),look=(.80,.01,1.175),lens=40,fstop=3.2,focus='s'); wcu=dict(at=(.16,-.30,1.27),look=(-.84,.0,1.15),lens=36,fstop=3.5,focus=(-.74,0,1.17)); wfill=[((-.05,-.75,1.95),(-.8,0,1.2),.5,13,(1,.80,.55))]
SH("Honey, I'm home",3.6,'Over the shoulder','He opens the door. Dinner is on the table and his wife is waiting. "Honey. I\'m home."',set='home',world=dict(door=(.25,.7)),vo=[('s2',1.35)],hero=P((2.72,-.72),-97,look=at_(*WF),blinks=[1.2,3.],fling=lambda t:(V((.62*(1-smooth((t-.55)/.85)),0,.022*abs(sin((t-.55)*7.4))*(.55<t<1.4))),Quaternion())),fill=[((1.7,-1.5,2.3),(2.7,-.7,1.5),.7,34,(1,.80,.55))],cam=dict(at=(-1.76,.50,1.37),look=(1.7,-.36,1.24),lens=32,fstop=4.,focus=(2.6,-.7,1.5)),board=[2.])
SH('She was mad',5.4,'Medium','His wife: a small red hat, a flower, pearls, and spaghetti from head to toe. "She didn\'t answer. She was mad. So I gave her space."',set='home',vo=[('v3',.75)],fill=wfill,cam=dict(at=[[0,(.40,-.72,1.33)],[5.4,(.12,-.52,1.27)]],look=(-.84,.0,1.13),lens=29,fstop=4.,focus=(-.74,0,1.15)),board=[3.4])
SH('Eleven days',2.5,'Wide','They sit at the table, looking at each other. "Eleven days."',set='home',vo=[('v4',.6)],hero=HU(blinks=[2.1]),cam=dict(at=(0,-3.35,1.42),look=(0,0,1.20),lens=36,fstop=5.6,focus=(0,0,1.2)),board=[1.3])
SH('Not hungry',2.8,'Close-up','"You\'ve barely touched your food."',set='home',vo=[('s5',.45)],hero=HU(look=looks((0,WF),(.35,(-.36,0,.80)),(1.9,WF)),blinks=[2.35]),fill=hfill,cam=hcu,board=[1.1])
def drop(t): u=max(0,t-.62); r=smooth((t-.25)/.4); z=.915-4.9*max(0,u)**2; return (-.655+.05*r+.16*u,-.06,max(.80,z) if u<.6 else .80)
SH('She drops a hint',1.7,'Close-up','A meatball rolls out of her sleeve and onto the plate. She says nothing.',set='home',fill=wfill,ball=dict(r=.030,at=drop,roll=lambda t:(0,t*5 if t<.9 else 4.5,0)),cam=dict(wcu,at=(.22,-.46,1.26),look=(-.80,-.02,1.10),lens=30),board=[.4])
SH('Wait',3.7,'Close-up','A detective notices things. "Wait... You\'re spaghetti."',set='home',vo=[('s6',.55),('s7',2.15)],hero=HU(face={'frown':seq([0,0],[.9,.9],[1.8,.9],[2.1,0]),'shock':seq([1.9,0],[2.15,.8])},lean=lambda t:(1.5+9*smooth((t-1.)/.9),0),blinks=[1.75]),fill=hfill,cam=dict(hcu,at=[[0,(-.18,-.36,1.27)],[3.7,(-.02,-.30,1.25)]]),board=[2.6])
SH('The scene of the crime',4.4,'Wide','She slides down into a pile on her chair. The hat lands on top. "Somebody... turned my wife into spaghetti."',set='home',wife=dict(slump=.55),vo=[('v8',1.45)],hero=HU(face={'shock':seq([.4,.6],[.7,1.],[2.,.2])},blinks=[2.4]),anim=1,cam=dict(at=(1.55,-1.75,1.72),look=(-.22,.0,.92),lens=30,fstop=5.6,focus=(-.8,0,1.)),board=[.4,1.0,2.6])
SH('No evidence',6.5,'Medium','Behind her chair: two round burns in the wall, side by side, still smoking. He looks at them. He looks away. "No bullet. No powder. Just two burns in the wall. I never thought about them again."',set='home',world=dict(smoke=1),wife=dict(pile=True),vo=[('v9',.45)],hero=P((-1.92,.60),-118,look=looks((0,(-2.6,0,1.17)),(4.75,(-2.5,2.0,1.72))),lean=lambda t:(13-8*smooth((t-4.7)/.4),0),face={'frown':seq([0,.6],[4.6,.6],[4.9,0])},blinks=[1.6,4.75]),fill=[((-1.5,-1.1,2.1),(-2.3,.2,1.3),.6,20,(1,.80,.55))],cam=dict(at=(-1.12,-1.00,1.42),look=(-2.32,.27,1.40),lens=36,fstop=5.,focus=(-2.4,.1,1.2)),board=[2.4])
SH('What kind of monster',4.3,'Close-up','"What kind of monster... turns a person into spaghetti?"',set='home',wife=dict(pile=True),vo=[('s10',.45)],hero=P((.72,-.72),-52,look=looks((0,(-1.1,-.5,1.30)),(1.35,(-.3,-2.4,1.62))),face={'frown':seq([0,.3],[1.4,1.])},blinks=[1.35,4.0]),fill=[((-.5,-1.9,2.2),(.7,-.7,1.6),.6,22,(1,.80,.55))],cam=dict(at=(-.12,-1.55,1.60),look=(.66,-.78,1.625),lens=42,fstop=3.2,focus='s'),board=[2.6])
# ------------------------------------------------ the chief
EP=(0,1.50); CS=(.25,-.80); ef=V((0,1.36,1.72)); cf=V((.25,-.72,1.62))
desk=hands(L=H([.30,.34,-.41],(-.55,1,-.1),(0,0,-1),12,pole=(1,.1,-.3)),R=H([.30,.34,-.41],(-.55,1,-.1),(0,0,-1),12,pole=(1,.1,-.3)))
def EE(**k): d=P(EP,0,look=at_(*cf),lean=lambda t:(8+.6*sin(t*1.7),0),hands=desk); d.update(k); return d
def CH(**k): d=P(CS,180,look=at_(*ef)); d.update(k); return d
efill=[((.9,-.3,2.4),(0,1.4,1.7),.7,24,(1,.84,.62))]; ecu=dict(at=(.34,-.12,1.62),look=(0,1.36,1.64),lens=40,fstop=4,focus='e'); ccu=dict(at=(-.24,.46,1.64),look=(.24,-.74,1.655),lens=40,fstop=3.5,focus='s'); cfill=[((-.6,.6,2.3),(.25,-.75,1.6),.6,20,(1,.80,.55))]
SH('A short list',5.7,'Over the shoulder','Chief Eel has a theory. "Shrimp. Who do we know... that turns people into spaghetti?"',set='chief',world=dict(open=False),vo=[('e1',.4)],e=EE(blinks=[1.2,3.9],face={'frown':seq([1.4,0],[2.,.7])}),hero=CH(),fill=efill,cam=dict(at=(1.10,-1.95,1.74),look=(.02,1.1,1.40),lens=31,fstop=5,focus='e'),board=[2.4])
SH('Nobody',2.4,'Close-up','He thinks hard. "Nobody."',set='chief',world=dict(open=False),vo=[('s11',1.15)],hero=CH(look=looks((0,ef),(.3,(-.5,.6,2.2)),(1.,ef)),blinks=[.3,2.2]),fill=cfill,cam=ccu,board=[1.5])
SH('Exhibit A',3.1,'Close-up','"You turned ME into spaghetti."',set='chief',vo=[('e2',.35)],e=EE(face={'shock':seq([.8,0],[1.05,.8],[2.,.3])},blinks=[2.8]),fill=efill,cam=ecu,board=[1.3])
SH('Not about you',2.3,'Close-up','"This isn\'t about you, Chief."',set='chief',world=dict(open=False),vo=[('s12',.3)],hero=CH(face={'frown':[[0,.3]]},blinks=[2.05]),fill=cfill,cam=dict(ccu,lens=46),board=[1.])
# ------------------------------------------------ the interrogation
MB=(.02,.30,DT); mb=V((.02,.30,DT+.05)); LMP=dict(open=False,phone=0,fern=0,lampat=(-.40,.52),bright=.35); mfill=[((-.25,.38,DT+.62),(.02,.30,DT),.10,9,(1,.86,.62)),((-.9,-.4,2.3),(0,1.35,1.55),.6,12,(1,.80,.55))]
lean_on=hands(L=H([.34,.40,-.36],(-.55,1,-.1),(0,0,-1),12,pole=(1,.1,-.3)),R=H([.34,.40,-.36],(-.55,1,-.1),(0,0,-1),12,pole=(1,.1,-.3)))
def QU(**k): d=P((0,1.42),0,look=at_(*mb,w=1.),lean=lambda t:(17+.5*sin(t*1.7),0),hands=lean_on,face={'frown':[[0,.15]]}); d.update(k); return d
SH('One suspect',3.3,'Wide','His office, late. A desk lamp in the face of a single meatball. "I had one suspect."',set='office',world=LMP,vo=[('v13',.8)],ball=dict(at=MB),hero=QU(blinks=[1.9]),fill=mfill,cam=dict(at=[[0,(.62,-1.55,1.42)],[3.3,(.50,-1.25,1.36)]],look=(-.02,1.0,1.10),lens=31,fstop=5.,focus=(0,.6,1.1)),board=[1.8])
scu=dict(at=(.40,.06,1.18),look=(.02,1.12,1.46),lens=33,fstop=3.8,focus='s')
SH('On top of my wife',3.4,'Close-up','"You were found... on top of my wife."',set='office',world=LMP,vo=[('s14',.3)],ball=dict(at=MB),hero=QU(face={'frown':seq([0,.0],[1.5,.45])},blinks=[1.25]),fill=mfill,cam=scu,board=[2.2])
SH('He is sweating',2.0,'Extreme close-up','The meatball says nothing. A drop of sauce runs down its side.',set='office',world=LMP,ball=dict(at=MB,sweat=.35),fill=mfill+[((.35,-.3,1.2),(.02,.30,DT+.05),.2,2.2,(1,.85,.65))],cam=dict(at=(.09,-.12,DT+.115),look=(.02,.30,DT+.062),lens=48,fstop=5.6,focus=(.02,.25,DT+.06)),board=[1.1])
SH('Tough guy',1.6,'Close-up','"Tough guy."',set='office',world=LMP,vo=[('s15',.3)],ball=dict(at=MB),hero=QU(face={'frown':[[0,.35]]},blinks=[1.45]),fill=mfill,cam=dict(scu,look=(.02,1.12,1.485),lens=37),board=[.7])
def roll(t):
    u=max(0,t-1.55); y=.30-.32*u*u*.9-.05*u; yb=.115
    if y>yb: return (.02,y,DT)
    te=.715; f=max(0,u-te); return (.02,yb-.52*f,max(0,DT-4.9*f*f))
SH("Don't leave town",3.2,'Wide','He lets it go. "Don\'t leave town." It rolls off the desk.',set='office',world=LMP,vo=[('s16',.35)],board=[1.0,2.45],anim=1,ball=dict(at=roll,roll=lambda t:(max(0,.30-roll(t)[1])/.06,0,0)),hero=QU(lean=lambda t:(17-14*smooth((t-.1)/.5),0),hands=None,look=looks((0,mb),(1.9,(0,.0,.75)),(2.45,(.0,-.3,.1)),w=.9),face={},blinks=[1.3]),fill=mfill,cam=dict(at=(.85,-1.95,1.02),look=(-.02,.62,.98),lens=30,fstop=5.6,focus=(0,.4,1.)))
# ------------------------------------------------ the street again: witnesses
SP=(10.25,1.35); CP=(12.45,1.45); LPS=(13.35,.98); DP=(14.25,1.62); WP=(11.95,1.0); se=V((10.35,1.35,WK+1.62)); cy=V((12.45,1.45,WK+1.55)); wy=V((11.9,1.0,WK+1.62)); NH=dict(hydrant=False)
CK=dict(R=.52,H=.31,n=560); LK=dict(R=.46,H=.27,n=500); DK=dict(R=.48,H=.29,n=520)
PC=dict(at=CP,z=WK,k=CK,seed=3,keep='bag',dz=.02,rot=(.35,0,.4)); PL=dict(at=LPS,z=WK,k=LK,seed=3,keep='pearls',dz=-.035,ks=1.25,rot=(.16,0,.5)); PD=dict(at=DP,z=WK,k=DK,seed=3)
def ST(**k): d=P(SP,90,z=WK,look=at_(*cy)); d.update(k); return d
def cuf(x=0,y=0): return [((11.7+x,.1+y,2.3),(10.3+x,1.35+y,1.7),.6,16,(1,.80,.55))]
scl=dict(at=(11.42,.80,1.80),look=(10.32,1.34,1.79),lens=43,fstop=3.2,focus='s')
def wide(x): return dict(at=(11.35+x,-3.3,1.15),look=(11.35+x,1.4,1.30),lens=30,fstop=4,focus=(11.4+x,1.35,1.))
def snack(): return hands(L=H([.10,.30,-.08],(-.25,1,.15),(-1,.1,.1),38),R=H(lambda t:[.22,.40+.03*sin(t*19),.24+.05*sin(t*19)],(.1,.8,.8),(-.9,-.2,.1),12,pole=(.8,.0,-1)))
wfl=lambda x:[((x-1.2,-.1,2.4),(x,1.3,1.6),.7,24,(1,.84,.62))]
SH('There were witnesses',2.0,'Wide','Back on the street. "But there were witnesses."',set='street',world=NH,vo=[('v17',.35)],hero=ST(look=at_(12.4,1.4,1.7,w=.8)),c=P((13.3,1.45),-90,z=WK,hands=snack(),look=at_(*se),face={'shock':[[0,.6]]}),fill=cuf(),cam=dict(at=(9.05,.45,1.92),look=(12.2,1.42,1.35),lens=30,fstop=5.,focus=(12.6,1.4,1.5)),board=[1.])
SH('Witness number one',3.1,'Medium','The Cheeto Clown, at full volume. "DETECTIVE! I SAW WHO DID IT! IT WAS—"',set='street',world=NH,vo=[('c1',.2)],c=P(CP,-90,z=WK,hands=snack(),look=at_(*se),face={'shock':[[0,.7]]},blinks=[1.4]),fill=wfl(12.45),cam=dict(at=(10.95,.72,1.66),look=(12.35,1.46,1.53),lens=33,fstop=3.5,focus='c'),board=[1.2])
SH('Shouting',1.6,'Close-up','A detective knows a crime when he hears one. "Shouting."',set='street',world=NH,vo=[('s18',.3)],hero=ST(face={'frown':[[0,1.]]},blinks=[1.45]),fill=cuf(),cam=scl,board=[.7])
def pull(p,t=.55,**k): return ST(look=at_(*p),gun=dict(to=V(p)-V((0,0,.25)),up=.0,dur=.28,shots=[t],**k))
SH('Case number one',2.1,'Wide','Bang. The witness is spaghetti. His Cheetos land on top.',set='street',world=NH,hero=pull((12.4,1.42,WK+1.55)),c=P(CP,-90,z=WK,hands=snack(),look=at_(*se),face={'shock':[[0,1.]]}),hit=[dict(t=.55,what='c',at=CP,z=WK,k=CK,mid=1.1,puff=.65,keep='bag',h0=1.5,dz=.02,rot=(.35,0,.4))],cam=wide(0),board=[.4,1.0,1.9])
S2=(11.10,.98); s2=V((11.2,.98,WK+1.62)); ly=V((13.25,.98,WK+1.5))
def ST2(**k): d=P(S2,90,z=WK,look=at_(*ly)); d.update(k); return d
hush=hands(R=H([.13,.25,.10],(-.10,.1,1),(-.9,-.3,0),14,pole=(.8,.1,-1)),L=H([.10,.16,-.10],(-.6,.3,.3),(-.2,-1,.1),24))
SH('Witness number two',3.0,'Medium close','The client from the last case, very quietly. "I saw him, detective. It was—"',set='street',world=NH,vo=[('l1',.3)],l=P(LPS,-90,z=WK,hands=hush,look=looks((0,(13.0,-1.5,1.6)),(.45,s2)),face={'worry':[[0,.6]]},blinks=[1.5]),piles=[PC],fill=wfl(13.35),cam=dict(at=(12.05,.42,1.66),look=(13.28,.98,1.53),lens=38,fstop=3.5,focus='l'),board=[1.4])
SH('Whispering',1.4,'Close-up','"Whispering."',set='street',world=NH,vo=[('s19',.25)],hero=ST2(face={'frown':[[0,1.]]},blinks=[1.25]),fill=cuf(.85,-.37),cam=dict(at=(12.27,.43,1.80),look=(11.17,.97,1.79),lens=43,fstop=3.2,focus='s'),board=[.6])
SH('Case number two',2.0,'Wide','Bang. Two piles. The pearls land on top.',set='street',world=NH,hero=ST2(gun=dict(to=ly-V((0,0,.25)),up=.0,dur=.28,shots=[.5])),l=P(LPS,-90,z=WK,hands=hush,look=at_(*s2),face={'shock':[[0,1.]]}),piles=[PC],hit=[dict(t=.5,what='l',at=LPS,z=WK,k=LK,mid=1.05,puff=.6,keep='pearls',h0=1.45,dz=-.035,ks=1.25,rot=(.16,0,.5))],cam=wide(.85),board=[.35,.95,1.8])
S3=(12.10,2.32); s3=V((12.2,2.30,WK+1.62)); dy=V((14.15,1.62,WK+1.55))
def ST3(**k): d=P(S3,72,z=WK,look=at_(*dy)); d.update(k); return d
SH('Witness number three',4.4,'Medium','Dennis the moth, calm and polite. "Good evening. I saw him very clearly. It was—"',set='street',world=NH,vo=[('d1',.25)],d=P(DP,-90,z=WK,look=at_(*s3),blinks=[1.3,3.5]),piles=[PC,PL],fill=wfl(14.25),cam=dict(at=(12.75,.90,1.68),look=(14.17,1.62,1.52),lens=34,fstop=3.5,focus='d'),board=[1.6])
SH('Too normal',2.7,'Close-up','This one takes him a moment. "Too normal."',set='street',world=NH,vo=[('s20',1.4)],hero=ST3(face={'frown':seq([0,0],[.9,.2],[1.4,1.1])},look=looks((0,dy),(.45,(14.2,1.62,.9)),(1.1,dy)),blinks=[.45,2.5]),fill=cuf(1.85,.97),cam=dict(at=(13.10,1.55,1.80),look=(12.17,2.29,1.79),lens=43,fstop=3.2,focus='s'),board=[1.8])
SH('Case number three',2.0,'Wide','Bang. Three piles.',set='street',world=NH,hero=ST3(gun=dict(to=dy-V((0,0,.25)),up=.0,dur=.28,shots=[.5])),d=P(DP,-90,z=WK,look=at_(*s3),blinks=[]),piles=[PC,PL],hit=[dict(t=.5,what='d',at=DP,z=WK,k=DK,mid=1.05,puff=.6)],cam=wide(1.75),board=[.35,.95,1.8])
S4=(11.42,1.95)
SH('A pattern',6.4,'Wide','He stands among the evidence. "Three witnesses. Three piles of spaghetti. Somebody was silencing them."',set='street',world=NH,vo=[('v21',.55)],hero=P(S4,62,z=WK,look=looks((0,(12.4,1.4,.4)),(1.9,(13.3,1.0,.4)),(2.7,(14.2,1.6,.4)),(4.0,(12.6,-1.8,1.7))),gun=dict(),blinks=[1.9,4.0],face={'frown':seq([3.8,.2],[4.4,1.])}),piles=[PC,PL,PD],fill=[((11.6,-.4,2.5),(11.5,1.9,1.6),.8,30,(1,.80,.55))],cam=dict(at=[[0,(14.9,-1.75,1.02)],[6.4,(14.5,-1.45,1.05)]],look=(12.35,1.6,.88),lens=27,fstop=5.6,focus=(12.,1.7,1.2)),board=[4.6])
SH('Gun smoke',4.4,'Close-up','A curl of smoke drifts past his nose. "And he was close. I could smell the gun smoke." It is coming from his own revolver.',set='street',world=NH,vo=[('v22',.6)],hero=P(S4,62,z=WK,look=looks((0,(13.4,.4,1.75)),(1.5,(12.6,-1.5,1.8)),(2.9,(13.8,1.2,1.75))),gun=dict(blow=1,smoke=99,low=.10,side=-.13),blinks=[1.5,2.9],face={'frown':[[0,.7]],'oo':seq([2.0,0],[2.15,.5],[2.3,0],[2.45,.5],[2.6,0])}),fill=[((12.8,.5,2.3),(11.5,1.9,1.6),.6,20,(1,.80,.55))],cam=dict(at=(12.72,.98,1.76),look=(11.56,1.86,1.69),lens=37,fstop=3.8,focus='s'),board=[2.6])
S5=(10.35,1.15); s5=V((10.45,1.15,WK+1.62))
def ST5(**k): d=P(S5,90,z=WK,look=at_(*wy)); d.update(k); return d
def EW(**k): d=P(WP,-92,z=WK,look=at_(*s5),lean=lambda t:(1.5+.6*sin(t*2.1),0)); d.update(k); return d
ALL=[PC,PL,PD]
dart=lambda t:(16*sin(t*2.3)+5*sin(t*7.1),-4+3*sin(t*3.1))
SH('One more',2.9,'Wide','Past the piles, under the lamp, somebody is still standing. "Then I found one more."',set='street',world=NH,vo=[('v23',.6)],w=P((14.75,.95),-90,z=WK,look=at_(*s5),gaze=dart),piles=ALL,fill=[((13.6,-.6,2.5),(14.7,.95,1.6),.7,26,(1,.84,.62))],cam=dict(at=(9.0,.62,1.86),look=(13.0,1.22,1.12),lens=33,fstop=6.3,focus=(14.6,1.,1.5)),board=[1.6])
wcl=dict(at=(10.80,.74,1.72),look=(11.88,1.0,1.70),lens=35,fstop=3.8,focus='w'); wfi=[((10.9,-.2,2.4),(11.9,1.0,1.65),.7,20,(1,.84,.62))]
SH('Eye Witness',3.3,'Close-up','His whole head is one enormous eye. It opens. "I saw... everything."',set='street',world=NH,vo=[('w1',.95)],w=EW(face={'shut':seq([0,1],[.25,1],[.75,0]),'shock':seq([.7,0],[1.,.7],[2.6,.3])},gaze=lambda t:(0,-10*(1-smooth((t-.3)/.5))),pupil=lambda t:1.25-.45*smooth((t-1.6)/.5),blinks=[]),piles=ALL,fill=wfi,cam=wcl,board=[.35,1.8])
two=dict(at=(11.15,-1.65,1.56),look=(11.18,1.1,1.56),lens=34,fstop=4.5,focus=(11.1,1.05,1.6)); tf=[((11.1,-.8,2.5),(11.1,1.1,1.6),1.,34,(1,.84,.62))]
SH('For the record',6.0,'Two-shot','"Name." "Witness." "First name." "Eye."',set='street',world=NH,vo=[('s24',.5),('w2',1.45),('s25',2.9),('w3',4.45)],hero=ST5(blinks=[2.5,5.3],face={'frown':seq([2.4,.2],[2.9,.7],[5.1,.7],[5.4,.1])}),w=EW(look=at_(10.5,-.35,1.72),gaze=lambda t:(-24,1),blinks=[1.2,4.1]),piles=ALL,fill=tf,cam=two,board=[1.7])
SH('Staring',3.9,'Close-up','He takes aim. "Staring." Click. Click, click. He has run out of bullets.',set='street',world=NH,vo=[('s26',.75)],hero=ST5(gun=dict(to=wy-V((0,-.16,.02)),up=.15,dur=.5,dry=[2.0,2.75,3.05]),face={'frown':seq([0,.9],[2.2,1.],[2.5,.2],[2.7,.9],[3.2,0])},blinks=[2.35,3.5]),fill=[((11.6,-.1,2.3),(10.4,1.15,1.7),.6,18,(1,.80,.55))],piles=ALL,cam=dict(at=(11.62,.62,1.74),look=(10.45,1.13,1.67),lens=33,fstop=4.2,focus='s'),board=[1.6])
SH('Go on',3.0,'Close-up','He looks down the barrel to make sure. Then: "Go on."',set='street',world=NH,vo=[('s27',1.85)],hero=ST5(look=looks((0,(10.72,1.15,1.50)),(1.5,wy),w=1.),lean=lambda t:(9-7*smooth((t-1.45)/.35),0),gun=dict(blow=1,low=.11,smoke=-9),blinks=[1.5]),fill=[((11.6,-.1,2.3),(10.4,1.15,1.7),.6,18,(1,.80,.55))],piles=ALL,cam=dict(at=(11.58,.55,1.76),look=(10.47,1.13,1.63),lens=38,fstop=4.,focus='s'),board=[.8])
SH('It was a shrimp',3.3,'Close-up','The eye goes wide. "It was... a shrimp."',set='street',world=NH,vo=[('w4',.5)],w=EW(face={'frown':seq([0,.3],[1.2,.3],[1.5,0]),'shock':seq([1.3,0],[1.6,.9])},gaze=lambda t:(0,0) if t<.2 else (18*(1-smooth((t-1.15)/.3)),4*(1-smooth((t-1.15)/.3))),pupil=lambda t:1.2-.5*smooth((t-1.4)/.4),blinks=[1.12]),piles=ALL,fill=wfi,cam=wcl,board=[2.])
SH('In a trench coat',2.4,'Extreme close-up','Closer. "In a trench coat."',set='street',world=NH,vo=[('w5',.35)],w=EW(face={'shock':[[0,.8]]},gaze=lambda t:(0,0),pupil=lambda t:.72-.12*smooth(t/2),blinks=[]),piles=ALL,fill=wfi,cam=dict(at=[[0,(11.20,.70,1.75)],[2.4,(11.32,.755,1.75)]],look=(11.88,1.0,1.735),lens=42,fstop=5.6,focus='w'),board=[1.1])
SH('The ultimate hint',4.0,'Full figure','Detective Shrimp, a shrimp, in a trench coat, thinks about it. "A shrimp. In a trench coat."',set='street',world=NH,vo=[('s28',.75)],hero=P(S5,78,z=WK,look=looks((0,wy),(2.9,(12.2,-.6,2.1))),gun=dict(),blinks=[.5,2.9],face={'frown':seq([.4,.2],[1.6,.9])}),piles=ALL,fill=[((11.8,-.6,2.6),(10.4,1.15,1.1),.9,42,(1,.80,.55))],cam=dict(at=(12.75,-.55,1.02),look=(10.40,1.17,1.10),lens=28,fstop=5.6,focus='s'),board=[1.6])
def scan(t): u=smooth((t-.5)/.75)-smooth((t-1.65)/.6); return (0,2-34*u)
SH('He looks him over',2.6,'Close-up','The pupil travels slowly down the hat, the coat, the shoes. And back up. He says nothing.',set='street',world=NH,w=EW(gaze=scan,look=at_(*s5),pupil=lambda t:.8+.45*smooth((t-2.1)/.25),face={'shock':seq([0,.2],[2.05,.2],[2.3,.9])},blinks=[]),piles=ALL,fill=wfi,cam=wcl,board=[1.4])
SH('Anybody',5.4,'Medium close','A long, hard think. "That could be anybody." Far behind him, by the lit window, stands somebody in a hat and a trench coat.',set='street',world=NH,vo=[('s29',2.75)],hero=P((10.12,1.35),28,z=WK,look=looks((0,(11.6,-.6,1.95)),(2.35,(11.0,-.9,1.72))),blinks=[.8,2.35,4.9],face={'frown':seq([0,.9],[2.3,.9],[2.7,.2])}),k=P((9.80,3.95),12,z=WK,blinks=[],look=at_(10.4,-.5,1.6)),fill=[((11.1,-.4,2.4),(10.2,1.35,1.6),.6,20,(1,.80,.55))],cam=dict(at=(10.62,-.12,1.70),look=(10.16,1.35,1.665),lens=34,fstop=11.,focus='s'),board=[3.2])
SH('The end',5.6,'Card','The title, written in spaghetti, with her hat and her pearls.',set='title',card=1,cam=dict(at=(0,-.62,1.95),look=(0,-.03,0),lens=44,fstop=11,focus=(0,0,0)),board=[3.])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__':
    print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
