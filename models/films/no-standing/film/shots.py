"""NO STANDING. 24 pictures a second, metres and seconds. A plot, the courthouse: q = the pig man on his tandem, d = Dennis the moth, j = Judge Berber, p = the prosecutor.
B plot, the bank: c = the Cheeto Clown, e = the Moray Eel, t = Brenda the teller. One red carpet joins the two."""
import bpy, math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H,hands,seq,ev,at_,looks,snack,gav,slide,fall,NO,mix
import run as RU
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0])%2,time=.45,at=at,yaw=yaw,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]; 
def shot(name,s,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=s,size=size,what=what,**k)); S_[-1].setdefault('board',[s*.5])
FL=lambda x,y,z,to,s,w:((x,y,z),to,s,w,(1.,.90,.76))
sm=lambda t,a,d:smooth((t-a)/d)
# ------------------------------------------------ the courtroom
JUDGE=(0,4.0,1.95); PM=V((0,-.85,1.60)); DP=(-1.12,-1.05); DM=(-1.12,-1.0,1.55); PP=(1.45,-1.05); QP=(0,-1.1)
def JU(bangs=(),slip=None,**k):
    g=gav(bangs)
    def hd(t,a):
        o=g(t,a)
        if slip:
            for h in o.values(): h['at']=V(h['at'])+V(slip(t))
        return o
    hd.lift=g.lift; d=P((0,4.35),0,z=.42,hands=hd,lean=lambda t:(9+.8*sin(t*1.7),0),look=at_(*PM)); 
    if slip: d['fling']=slide(slip)
    d.update(k); return d
def QU(**k): d=dict(at=QP,yaw=180,look=at_(*JUDGE),face={}); d.update(k); return d
def DE(**k): d=P(DP,180,look=at_(*JUDGE),face={'perk':[[0,.4]]},belly=.15); d.update(k); return d
def PR(**k): d=P(PP,180,look=at_(*JUDGE),face={'frown':[[0,.3]]}); d.update(k); return d
JF=[FL(-1.0,2.3,2.6,(0,4.35,1.95),.8,26)]; TF=[FL(-.4,1.0,2.4,(-.6,-1.05,1.5),1.0,34)]; RF=[FL(.6,.6,2.5,(1.45,-1.05,1.4),1.,30)]
jc=dict(at=(-.38,1.85,1.54),look=(-.03,4.3,1.93),lens=44,fstop=4,focus='j'); jl=dict(at=(.40,1.75,1.52),look=(.03,4.3,1.90),lens=40,fstop=4,focus='j')
qc=dict(at=(.22,1.02,1.60),look=(0,-.85,1.545),lens=50,fstop=4,focus='q'); dc=dict(at=(-1.38,.72,1.50),look=(-1.13,-1.05,1.47),lens=37,fstop=5,focus='d'); pc=dict(at=(1.22,.85,1.50),look=(1.43,-1.05,1.45),lens=38,fstop=4,focus='p')
wide=dict(at=(.92,2.25,1.62),look=(-.02,-1.15,1.02),lens=23,fstop=10,focus='q')
two=dict(at=(-.62,1.55,1.50),look=(-.52,-1.05,1.20),lens=30,fstop=7,focus='d')
CO=lambda **k:dict(set='court',**k)
ALL=lambda **k:dict(q=QU(card=1),d=DE(),p=PR())
# ------------------------------------------------ the bank
CP=(0,-.66); EP=(0,.80); TP=(1.30,.84); CM=V((0,-.70,1.62)); EM=V((0,.45,1.76)); BM=V((1.30,.75,1.52)); JB=(1.23,-.72); JM=V((1.23,-.75,1.66)); QB=(-1.75,-1.50); QM=V((-1.50,-1.5,1.60)); CB=(-.38,-.72); PB=(-1.75,-2.28)
def CL(te=(),at=CP,yaw=180,**k): d=P(at,yaw,hands=snack(te),te=list(te),look=at_(*EM)); d.update(k); return d
desk=lambda out=.17:hands(R=H([out,.40,-.17],(-.5,1,-.1),(0,0,-1),8),L=H([out,.40,-.17],(-.5,1,-.1),(0,0,-1),8))
def EE(**k): d=dict(clip='70_05',t0=.3,time=.6,at=EP,yaw=0,lean=lambda t:(4,0),face={},look=at_(*CM,w=.55),hands=desk()); d.update(k); return d
def TE(**k): d=dict(clip='77_02',t0=4.,time=.3,at=TP,yaw=0,lean=lambda t:(5+.6*sin(t*1.4),0),face={'frown':[[0,.2]]},look=at_(*CM),hands=desk()); d.update(k); return d
ec=dict(at=(-.36,-.62,1.60),look=(.03,.80,1.70),lens=29,fstop=4.5,focus='e'); cc=dict(at=(.34,.42,1.60),look=(0,-.66,1.50),lens=27,fstop=4,focus='c'); tc=dict(at=(1.02,-.98,1.60),look=(1.32,.84,1.46),lens=40,fstop=5,focus='t')
otc=dict(at=(1.05,-2.15,1.72),look=(-.10,.15,1.42),lens=32,fstop=7,focus='e')
CF=[FL(-.5,.55,2.2,(0,-.66,1.6),.8,26)]; EF=[FL(-1.3,-1.1,2.2,(0,.6,1.7),.8,34)]; BF=[FL(.6,-1.2,2.2,(1.3,.7,1.5),.8,30)]
BA=lambda **k:dict(set='bank',**k)
corner=hands(L=H(lambda t:[.34,.30,.02+.02*sin(t*2)],(.2,.9,.45),(-.5,.2,.6),58,pole=(.8,.1,-.7)),R=H([.12,.30,-.16],(-.3,1,-.1),(0,0,-1),20))
def tug(keys):
    """the clown hauls on the carpet. keys: (start, seconds, metres). returns hands, metres so far, how hard, lean"""
    def reach(t): return max([0]+[sm(t,a,d)-sm(t,a+d+.25,.35) for a,d,_ in keys])
    def met(t): return sum(m*sm(t,a,d) for a,d,m in keys)
    def rip(t): return max([0]+[sm(t,a,.10)*(1-sm(t,a+d,.5)) for a,d,_ in keys])
    f=lambda t:.50-.32*reach(t); h=hands(L=H(lambda t:[.30,f(t),-.10+.05*reach(t)],(-.2,1,-.1),(0,0,-1),64,pole=(.8,.2,-.5)),R=H(lambda t:[.30,f(t),-.10+.05*reach(t)],(-.2,1,-.1),(0,0,-1),64,pole=(.8,.2,-.5)))
    return dict(hands=h,met=met,rip=rip,lean=lambda t:(12-22*reach(t),0))
PC=(-.35,-1.10)       # where the clown stands to pull, facing the doors
def PULL(keys,**k): g=tug(keys); d=P(PC,-90,hands=g['hands'],lean=g['lean'],look=at_(-3.5,-1.1,.8),te=[]); d.update(k); return dict(c=d,pull=g,nobag=1)
pc_=dict(at=(-2.55,-2.55,1.35),look=(-.75,-1.05,1.02),lens=30,fstop=6,focus='c')
# ================================================ A1. the charge
shot('All rise',6.2,'Wide','A grand courtroom devoted entirely to parking. The jury is twelve traffic cones. "All rise! Parking Court is now in session."',**CO(vo=[('b1',.9)],j=JU([.25,.55],look=at_(0,-1,1.4),lean=lambda t:(4,0)),cam=dict(at=(-1.75,-.55,1.42),look=(1.35,3.7,1.62),lens=18,fstop=11,focus=(1,3,1.5)),board=[2.5]))
shot('A No Standing zone',6.1,'Judge, low','Judge Berber reads the charge. "Mister Pig. You left a tandem bicycle... in a No Standing zone."',**CO(vo=[('j1',.35)],j=JU(face={'frown':seq([0,.3],[3.4,.6])},blinks=[1.6,3.8]),fill=JF,cam=jl,board=[1.0]))
shot('I was sitting',3.7,'Close-up','"I wasn\'t standing. I was sitting."',**CO(vo=[('q1',.55)],q=QU(face={'worry':seq([0,.4]),'smile':seq([2.2,0],[2.9,.6])},blinks=[.35,1.95]),fill=TF,cam=qc,board=[1.1]))
shot('On which seat?',2.2,'Judge','"On which seat?"',**CO(vo=[('j2',.45)],j=JU(face={'frown':[[0,.4]]},blinks=[.3]),fill=JF,cam=jc,board=[.9]))
shot('Both',3.6,'Close-up','He thinks about it for a while. "...Both."',**CO(vo=[('q2',1.0)],q=QU(look=looks((0,JUDGE),(.5,(.5,2.,1.2)),(1.55,JUDGE)),face={'worry':seq([0,.3],[.8,1.])},blinks=[.5,1.5,2.9]),fill=TF,cam=qc,board=[2.2]))
shot('Four legs',7.3,'Medium','The prosecutor has had enough. "Your Honor. One vehicle. Two seats. Four legs. The People are exhausted."',**CO(vo=[('p1',.25)],p=PR(look=looks((0,JUDGE),(2.3,(0,-.9,1.4)),(4.4,JUDGE)),hands=hands(L=H([.42,.28,.0],(.9,.6,.1),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:sm(t,1.2,.3)-sm(t,4.6,.5))),face={'frown':seq([0,.4],[4.5,.7],[5.2,.1]),'sad':seq([4.8,0],[5.4,.8])},blinks=[1.15,2.3,4.5,6.8]),fill=RF,cam=pc,board=[1.9]))
shot('Objection',2.4,'Medium','His lawyer, Dennis, is a moth. "Objection!"',**CO(vo=[('d1',.35)],d=DE(face={'perk':seq([0,.0],[.4,1.4],[1.8,.6])},hands=hands(R=H([.14,.42,.26],(.0,.35,1),(0,1,0),lambda t:34,w=lambda t:sm(t,.2,.2)-sm(t,1.8,.4))),blinks=[1.55]),fill=TF,cam=dc,board=[.85]))
shot('To what?',1.7,'Judge','"To what?"',**CO(vo=[('j3',.45)],j=JU(look=at_(*DM),face={'frown':[[0,.3]]},blinks=[.25]),fill=JF,cam=jc,board=[.8]))
shot('One in early',3.8,'Medium','"Nothing yet. I like to get one in early."',**CO(vo=[('d2',.4)],d=DE(look=looks((0,JUDGE),(2.3,(-.4,.5,1.4))),face={'perk':seq([0,.2],[1.5,.7]),'smile':seq([1.8,0],[2.8,.9])},blinks=[1.35,3.3]),fill=TF,cam=dc,board=[2.4]))
# ================================================ B1. the loan
shot('Meanwhile',2.7,'Wide, low','First National Bank. A red carpet runs up the street and in through the front door. Nobody has asked why.',set='street',street=dict(scroll=lambda t:0,rip=None),cam=dict(at=(4.4,-6.6,2.7),look=(-1.75,3.0,2.25),lens=25,fstop=11,focus=(0,3,1)),board=[1.3])
shot('The loan officer',7.4,'Medium','The Moray Eel is back. "Welcome to First National. I\'m the loan officer. I exploded in the spring... but I\'m back."',**BA(vo=[('e1',.6)],e=EE(blinks=[.35,2.1,3.2,5.9]),fill=EF,cam=ec,board=[3.0]))
shot('Ten dollars',3.0,'Medium','The Cheeto Clown needs money. "I need a loan! Ten dollars!"',**BA(vo=[('c1',.4)],c=CL([2.85],face={'smile':seq([0,.5],[2.4,1.]),'shock':seq([.3,0],[.5,.5])},blinks=[1.6]),fill=CF,cam=cc,board=[1.2]))
shot('What is it for?',2.1,'Medium','"And what is it for?"',**BA(vo=[('e2',.3)],e=EE(blinks=[1.8]),fill=EF,cam=ec,board=[.9]))
shot('Snacks',3.0,'Medium','Crunch. "Snacks."',**BA(vo=[('c2',1.45)],c=CL([.6],face={'mm':seq([.62,0],[.7,.8],[.8,.1],[.92,.7],[1.04,.1],[1.16,.7],[1.35,0]),'smile':seq([1.4,0],[2.4,.5])},blinks=[.4,2.6]),fill=CF,cam=cc,board=[1.8]))
shot('A business plan',4.6,'Medium','"Finally. A business plan." He writes nothing down. "Occupation?"',**BA(vo=[('e3',.0),('e4',3.1)],e=EE(blinks=[.4,2.7],look=looks((0,CM),(2.45,(.1,.3,1.0)),(3.0,CM),w=.55)),fill=EF,cam=ec,board=[1.4]))
shot('I pull rugs',2.2,'Medium','"I pull rugs!"',**BA(vo=[('c3',.35)],c=CL([],face={'smile':seq([0,.3],[1.4,1.1])},blinks=[1.85]),fill=CF,cam=cc,board=[.9]))
shot('Commercial or residential?',2.6,'Medium','"Commercial... or residential?"',**BA(vo=[('e5',.1)],e=EE(blinks=[.4]),fill=EF,cam=ec,board=[1.5]))
shot('Also both',3.0,'Medium','The clown thinks about it for exactly as long as the pig did. "...Both."',**BA(vo=[('c4',.9)],c=CL([],look=looks((0,EM),(.4,(.6,.3,1.1)),(1.35,EM)),face={'worry':seq([0,0],[.7,1.]),'sad':seq([.3,0],[.8,.5],[1.4,.0])},blinks=[.4,1.4,2.5]),fill=CF,cam=cc,board=[1.7]))
# ================================================ A2. the evidence
shot('Exhibit A',5.2,'Wide','"Exhibit A! The vehicle." The accused has been sitting on it the whole time. Ding.',**CO(vo=[('p2',.2)],q=QU(card=1,look=looks((0,JUDGE),(2.8,(1.45,-1.,1.5)),(4.0,JUDGE))),d=DE(look=looks((0,(1.4,-1,1.5)),(2.6,(0,-1.,1.1)))),p=PR(yaw=205,look=looks((0,JUDGE),(1.4,(0,-1.1,1.1))),hands=hands(L=H([.50,.22,-.02],(1,.45,.0),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:sm(t,.3,.3)))),fill=[FL(.4,1.6,2.8,(0,-1,1.2),1.4,60)],cam=wide,board=[2.4]))
shot('Inside my courtroom',2.8,'Judge','"Why is it inside my courtroom?"',**CO(vo=[('j4',.4)],j=JU(look=at_(0,-1.1,1.1),face={'frown':[[0,.6]]},blinks=[.35]),fill=JF,cam=jl,board=[1.3]))
shot('Nowhere to park',3.0,'Medium wide','"There was nowhere to park."',**CO(vo=[('q3',.6)],q=QU(card=1,face={'worry':[[0,.6]],'smile':seq([2.0,0],[2.6,.5])},blinks=[.4,2.4]),fill=TF,cam=dict(at=(.42,1.55,1.40),look=(0,-1.0,1.22),lens=36,fstop=6,focus='q'),board=[1.3]))
shot('How much is the fine?',3.2,'Judge','"Remind me. How much is the fine?"',**CO(vo=[('j5',.35)],j=JU(look=at_(1.45,-1.05,1.5),face={'frown':[[0,.2]],'sad':[[0,.3]]},blinks=[1.2,2.95]),fill=JF,cam=jc,board=[1.9]))
shot('Ten dollars, again',1.8,'Medium','"Ten dollars."',**CO(vo=[('p3',.35)],p=PR(blinks=[1.5]),fill=RF,cam=pc,board=[.8]))
shot('How long?',3.0,'Judge','"And how long has this trial been going?"',**CO(vo=[('j6',.35)],j=JU(look=at_(1.45,-1.05,1.5),face={'frown':[[0,.1]],'sad':[[0,.5]]},blinks=[.4]),fill=JF,cam=jc,board=[1.4]))
shot('Eleven months',3.0,'Medium','"Eleven months."',**CO(vo=[('p4',.7)],p=PR(look=looks((0,JUDGE),(2.2,(3.6,.9,1.1))),face={'frown':[[0,0]],'sad':[[0,.9]]},blinks=[.5,2.2]),fill=RF,cam=pc,board=[1.2]))
shot('The jury',2.2,'Jury box','The jury is unmoved.',**CO(fill=[FL(1.6,.6,2.6,(3.9,1.2,1.),1.,38)],cam=dict(at=(1.75,-.15,1.72),look=(4.05,1.25,.92),lens=25,fstop=9,focus=(3.7,1.,1.)),board=[1.]))
# ================================================ B2. the collateral
shot('Collateral',2.0,'Medium','"Do you have any collateral?"',**BA(vo=[('e6',.35)],e=EE(blinks=[1.7]),fill=EF,cam=ec,board=[.9]))
shot('One rug',2.2,'Medium','The clown holds up the end of the carpet. "One rug!"',**BA(vo=[('c5',.55)],nobag=1,corner=1,c=CL([],hands=corner,face={'smile':seq([0,.3],[1.2,1.1])},blinks=[.45,1.9]),fill=CF,cam=cc,board=[1.3]))
shot('This is a corner',2.5,'Medium','"This is a corner."',**BA(vo=[('e7',.6)],e=EE(look=looks((0,(-.45,-.4,1.2)),(1.9,CM),w=.6),blinks=[.4]),fill=EF,cam=ec,board=[1.2]))
shot('Attached to the rest',2.2,'Medium','"It\'s attached to the rest!"',**BA(vo=[('c6',.3)],nobag=1,corner=1,c=CL([],hands=corner,face={'smile':[[0,.6]]},look=looks((0,EM),(1.0,(-.5,-.4,1.1)),(1.6,EM)),blinks=[1.0]),fill=CF,cam=cc,board=[.9]))
shot('Where is the rest?',2.2,'Medium','"And where is the rest?"',**BA(vo=[('e8',.1)],e=EE(blinks=[1.75]),fill=EF,cam=ec,board=[1.]))
shot('The other end',4.6,'Wide','They both look at the doors. The carpet goes out of them. "I\'ve never met the other end."',**BA(vo=[('c7',1.5)],nobag=1,corner=1,c=CL([],hands=corner,look=at_(-8.,-.5,.8)),e=EE(look=at_(-8.,-.5,1.2,w=.8)),t=TE(look=at_(-8.,-.5,1.2,w=.6)),cam=dict(at=(2.9,-3.6,1.75),look=(-3.2,-.35,1.32),lens=22,fstop=9,focus='c'),clk=-10,board=[2.2]))
# ================================================ A3. the star witness
shot('The defense calls',3.6,'Medium','"The defense calls... the back seat."',**CO(vo=[('d3',.35)],d=DE(look=looks((0,JUDGE),(1.8,(-2.55,3.3,1.2))),face={'perk':seq([0,.3],[2.,1.2])},hands=hands(L=H([.36,.38,.12],(.6,.9,.2),(0,.5,1),8,pole=(.3,-.6,-.8),w=lambda t:sm(t,1.6,.3))),blinks=[1.6]),fill=TF,cam=dc,board=[2.4]))
wc=dict(at=(-2.36,1.45,1.52),look=(-2.52,3.35,1.18),lens=36,fstop=8,focus=(-2.55,3.4,1.25)); WF=[FL(-1.6,1.3,2.5,(-2.4,3.3,1.2),1.,30)]
shot('The back seat',2.4,'Close-up','It takes the stand.',**CO(witness=1,fill=WF,cam=wc,board=[1.2]))
DW=lambda **k:DE(**{**dict(at=(-1.72,2.62),yaw=-130,look=at_(-2.5,3.4,1.25)),**k})
shot('What did you see?',5.0,'Medium','"Back seat. On the day in question... what did you see?"',**CO(vo=[('d4',.4)],witness=1,d=DW(yaw=-84,look=at_(-2.75,2.75,1.35,w=.8),lean=lambda t:(5+7*sm(t,2.4,.8),0),face={'perk':seq([0,.2],[2.8,1.])},blinks=[1.5,4.5]),fill=WF,cam=dict(at=(-2.42,1.05,1.50),look=(-2.12,3.0,1.30),lens=32,fstop=8,focus='d'),board=[2.8]))
shot('The testimony',4.3,'Slow push','The back seat says nothing. It is very moving.',**CO(witness=1,fill=WF,cam=dict(at=[[0,(-2.36,1.45,1.52)],[4.3,(-2.44,2.05,1.45)]],look=(-2.54,3.35,1.20),lens=38,fstop=6,focus=(-2.55,3.4,1.25)),board=[3.4]))
shot('No further questions',2.4,'Medium','"No further questions."',**CO(vo=[('d5',.55)],witness=1,d=DW(yaw=-78,look=looks((0,(-2.7,2.7,1.3)),(.45,(-2.5,1.3,1.5))),face={'perk':[[0,-.4]],'worry':[[0,.8]],'sad':[[0,.7]]},blinks=[.45,1.9]),fill=WF,cam=dict(at=(-2.42,1.05,1.50),look=(-2.12,3.0,1.30),lens=32,fstop=8,focus='d'),board=[1.2]))
shot('No idea',3.6,'Close-up','"I had no idea it felt that way."',**CO(vo=[('q4',.55)],q=QU(look=at_(-2.5,3.4,1.2),face={'worry':[[0,1.]],'sad':seq([0,.6],[2.6,1.])},blinks=[.4,1.3,2.9]),fill=TF,cam=qc,board=[1.8]))
shot('Very powerful',3.0,'Medium','Even the prosecutor needs a moment. "That was very powerful."',**CO(vo=[('p5',.6)],p=PR(look=looks((0,(-2.5,3.4,1.2)),(2.3,(1.,.5,.9))),face={'frown':[[0,0]],'sad':[[0,1.]]},blinks=[.5,1.6,2.4]),fill=RF,cam=pc,board=[1.3]))
# ================================================ B3 and A4. the demonstration
shot('Needs to perform',4.7,'Over the shoulder','"The bank needs to see the rug perform." "You want me to pull it?"',**BA(vo=[('e9',.35),('c8',3.1)],nobag=1,corner=1,c=CL([],hands=corner,yaw=172,look=looks((0,EM),(2.85,(-.6,-.3,.9)),(3.3,EM)),blinks=[]),e=EE(blinks=[.3,3.0]),t=TE(look=at_(0,-1,1.4,w=.4)),fill=EF,cam=otc,board=[1.6]))
shot('Gently',2.8,'Medium','"Gently. This is a bank."',**BA(vo=[('e10',.3)],e=EE(blinks=[1.05]),fill=EF,cam=ec,board=[.8]))
shot('A terrible idea',3.2,'Medium','Brenda, next window. "Hon, that is a terrible idea."',**BA(vo=[('t1',.3)],t=TE(look=looks((0,CM),(2.6,(.2,.7,1.8))),blinks=[.25,1.7]),fill=BF,cam=tc,board=[1.3]))
shot('Thank you, Brenda',1.8,'Medium','"Thank you, Brenda."',**BA(vo=[('e11',.4)],e=EE(t0=.95,time=.45,look=at_(*BM,w=.75),blinks=[1.5]),fill=EF,cam=ec,board=[.8]))
shot('First pull',2.2,'Medium','A small, professional tug.',**BA(**PULL([(.7,.35,.45)],face={'smile':[[0,.3]],'mm':seq([.6,0],[.75,.9],[1.3,.0])},blinks=[.4,1.8]),cam=pc_,board=[1.05]))
sl=lambda t:(-.62*sm(t,.35,.75)**.8,0,0)
shot('Across town',5.0,'Judge','The judge glides a couple of feet to the left. He considers this. "Did the courthouse... just move?"',**CO(vo=[('j7',1.7)],j=JU(slip=sl,look=looks((0,(0,-1,1.5)),(1.2,(-1.6,2.,1.0)),(1.75,(.3,-1.,1.5)),w=.85),face={'shock':seq([.4,0],[.9,.5],[3.0,.7]),'frown':seq([0,.2],[1.6,.5])},blinks=[1.15,1.75,4.7]),fill=JF,cam=dict(jc,at=(-.50,1.60,1.54),look=(-.20,4.3,1.90),lens=36),board=[2.4]))
shot('Is this carpet wool?',3.4,'Two shot','Dennis has noticed something more important. "Your Honor... is this carpet wool?"',**CO(vo=[('d6',.6)],q=QU(card=1,look=looks((0,JUDGE),(1.4,(-.9,-.9,1.5)))),d=DE(look=looks((0,(-.3,-.4,.0)),(.75,JUDGE),(2.6,(-.3,-.4,.0))),lean=lambda t:(12-6*sm(t,.6,.4),0),face={'perk':[[0,1.4]],'shock':[[0,.6]],'smile':seq([2.2,0],[2.9,.8])},blinks=[.7]),fill=TF,cam=two,board=[1.8]))
shot('Do not eat the courtroom',2.9,'Judge','"Do not eat the courtroom."',**CO(vo=[('j8',.2)],j=JU(slip=lambda t:(-.62,0,0),look=at_(*DM),face={'frown':[[0,.9]]},blinks=[.4,2.6]),fill=JF,cam=dict(jc,at=(-.50,1.60,1.54),look=(-.20,4.3,1.90),lens=36),board=[1.2]))
shot('Good liquidity',2.3,'Medium','"Good liquidity. Again."',**BA(vo=[('e12',.35)],e=EE(look=at_(-.4,-1.1,1.4,w=.6),blinks=[1.2]),fill=EF,cam=ec,board=[.9]))
shot('Second pull',1.9,'Medium','A more confident tug.',**BA(**PULL([(.45,.40,1.0)],face={'smile':[[0,.7]],'mm':seq([.3,0],[.5,.9],[1.1,.0])},blinks=[1.5]),cam=pc_,board=[.85]))
gl=lambda t:(0,-1.0*sm(t,.25,.95),0)
shot('Nobody touch anything',4.6,'Wide','Everyone slides backwards in perfect silence. "Nobody touch anything."',**CO(vo=[('j9',2.0)],q=QU(card=1,slip=gl,blinks=[1.6]),d=DE(fling=slide(gl),look=looks((0,JUDGE),(1.5,(-.2,-.9,.0)),(2.3,JUDGE)),blinks=[1.5]),p=PR(fling=slide(gl),look=looks((0,JUDGE),(1.4,(0,-1.,1.)),(2.2,JUDGE)),blinks=[1.45]),carpet=dict(scroll=lambda t:sm(t,.25,.95),rip=lambda t:sm(t,.2,.1)*(1-sm(t,.9,.5))),fill=[FL(.4,1.6,2.8,(0,-1,1.2),1.4,60)],cam=dict(wide,focus=(0,-1.4,1.3)),board=[1.4]))
shot('All of it',2.7,'Medium','"I\'m satisfied. Pull all of it."',**BA(vo=[('e13',.3)],e=EE(look=at_(-.4,-1.1,1.4,w=.6),blinks=[1.15]),fill=EF,cam=ec,board=[1.6]))
shot('ALL of it?!',3.7,'Medium','The clown has waited an entire career for this. "All of it?!"',**BA(vo=[('c9',.0)],**PULL([(2.75,.45,6.)],look=looks((0,(-2.6,-2.9,1.45)),(1.75,(-3.5,-1.1,.8))),face={'shock':seq([.2,0],[.7,1.2],[2.,.4]),'smile':seq([.5,.2],[1.4,1.2]),'mm':seq([2.5,0],[2.7,.9],[3.5,.9])},blinks=[.35,1.9]),cam=pc_,board=[1.2]))
Y=lambda t:max(0,(t-.45)/.62)
def tip(t): u=min(1,max(0,(t-.62)/.55)); return u*u*1.32-.10*sin(min(1,max(0,(t-1.17)/.35))*pi)
yk=lambda t:(0,-1.0-.95*min(1,Y(t))**1.4,0)
def pfall(t): o,q=fall(.45)(t); return o+V((0,-1.0-.3*min(1,Y(t)),0)),q
flap=lambda t:(0,-6+34*sin(t*44))
shot('All of it',2.9,'Wide, from the back','Across town, the carpet leaves. So does everybody\'s balance. Dennis, being a moth, goes up.',**CO(q=QU(slip=yk,tip=tip,look=at_(0,3.,1.6,w=.4),face={}),d=DE(fling=lambda t:(V((.15*sm(t,.5,.8),-1.0+.3*sm(t,.4,1.),1.05*sm(t,.40,.9)+.05*sin(t*9)*sm(t,.8,.4))),NO),wing=lambda t:(1-sm(t,.35,.2),0) if t<.4 else flap(t),look=at_(0,3,1.5)),p=PR(fling=pfall,hands=hands(**{s:H([.45,.30,.30],(.3,.6,1),(0,.3,-1),8,w=lambda t:sm(t,.42,.12)) for s in 'LR'})),j=JU(slip=lambda t:(-.62,.0,-1.35*sm(t,.62,.38)**1.5)),carpet=dict(scroll=lambda t:5.5*min(1,Y(t))**1.5+3.*max(0,t-1.07),rip=lambda t:sm(t,.40,.1)),cam=dict(at=(.25,-4.95,2.15),look=(-.05,.6,1.15),lens=20,fstop=11,focus=(0,-1.5,1.3),shake=[[.4,0],[.5,.03],[1.15,.05],[1.7,0]]),blur=1,board=[1.0]))
shot('It crosses the city',2.4,'Wide, low','The carpet whips up the street and into the bank, taking a juror with it.',set='street',street=dict(scroll=lambda t:7*t,rip=lambda t:1.),cam=dict(at=(4.4,-6.6,2.7),look=(-1.75,3.0,2.25),lens=25,fstop=11,focus=(0,3,1),shake=[[0,.01]]),blur=1,board=[.95])
shot('No standing',5.6,'Floor level','Everyone is flat on the floor except Dennis. "Your Honor. It appears the court... has no standing."',**CO(vo=[('d7',.75)],q=QU(slip=lambda t:(0,-.95,0),tip=lambda t:1.32,look=at_(0,2,1.,w=.3),face={'worry':[[0,.6]]},blinks=[2.,4.6],spin=1),d=DE(at=(-.42,-.62),fling=lambda t:(V((.05*sin(t*1.3),.0,.50+.05*sin(t*5))),NO),wing=flap,look=looks((0,(.2,-1.4,.2)),(.65,(0,3.6,1.7))),face={'perk':seq([0,.6],[3.6,1.2]),'smile':seq([4.3,0],[5.,1.])},blinks=[.6,3.0],hands=hands(R=H([.06,.24,.0],(-.7,.4,.2),(0,-1,0),14),L=H([.06,.24,.03],(-.7,.4,.2),(0,-1,0),14))),p=PR(fling=lambda t:pfall(9),look=lambda t:(V((0,3,1)),0)),carpet=0,fill=[FL(.4,1.6,2.8,(0,-1,1.2),1.4,60)],cam=dict(at=(.55,2.05,.66),look=(-.10,-.95,1.42),lens=20,fstop=9,focus='d'),board=[4.2]))
shot('Case dismissed',3.3,'The bench','There is a pause. A gavel rises from behind the bench. "Case dismissed."',**CO(vo=[('j10',.95)],j=JU([2.65],hidden=1,look=at_(0,0,3.)),carpet=0,fill=JF,cam=dict(jc,at=(-.42,1.70,1.62),look=(-.20,4.2,1.76),lens=38,focus=(0,3.9,1.6)),board=[2.4]))
# ================================================ both plots in one bank
def ride(s0,v,stop): return lambda t:min(stop,s0+v*t) if s0+v*t<stop-.5 else stop-.5+.5*(1-math.exp(-(t-(stop-.5-s0)/v)*v/.5))
keep=[(.25+.62*i,.36,1.0) for i in range(9)]
shot('The rest of it',6.8,'Wide','The clown finally meets the other end. It comes with a judge, a pig, a prosecutor and a moth.',**BA(**PULL(keep,look=at_(-5,-.8,1.5),face={'smile':[[0,.6]]}),j=dict(P((0,0),90,hands=hands(R=H([.10,.34,-.12],(-.1,1,.3),(-1,0,0),66),L=H([.05,.16,-.24],(-.2,.5,-1),(-1,0,0),14)),look=at_(1.2,-.7,1.6)),along=ride(-1.0,1.45,5.5)),q=dict(QU(yaw=90,look=at_(1.,-.7,1.6)),along=ride(-3.0,1.45,3.75)),p=dict(P((0,0),90,look=at_(1.,-.7,1.5),face={'frown':[[0,.4]]}),along=ride(-5.0,1.45,1.75)),d=dict(DE(at=(-6.3,.15),yaw=90,look=at_(0,-.7,1.6),wing=flap),fling=lambda t:(V((-4.2+4.6*sm(t,1.6,4.6),0,.75+.10*sin(t*4))),NO)),heap=1.,clk=-5,door=1,cam=dict(at=(1.55,-2.75,1.92),look=(-4.6,-.55,1.22),lens=23,fstop=9,focus='c'),board=[5.2]))
JK=lambda yaw=170,**k:P(JB,yaw,**{**dict(look=at_(*BM),hands=hands(R=H([.24,.34,-.05],(-.1,1,.5),(-1,0,0),66),L=H([.17,.40,-.19],(-.5,1,-.1),(0,0,-1),8))),**k})
def og(t): return max(0,sm(t,.1,.2)-sm(t,.40,.08))+max(0,sm(t,.62,.15)-sm(t,.85,.08))
shot('Order!',5.6,'Two shot','The judge has slid all the way to Brenda\'s window. "Order!" "Cheeseburger, hon?" "...With pickles."',**BA(vo=[('j11',.35),('t2',1.75),('j12',3.7)],j=JK(yaw=165,hands=hands(R=H(lambda t:[.26,.34,-.05+.42*og(t)],lambda t:(-.1,1,.3+1.2*og(t)),(-1,0,0),66),L=H([.17,.40,-.19],(-.5,1,-.1),(0,0,-1),8)),face={'frown':seq([0,.9],[1.6,.8],[3.0,.1]),'shock':seq([2.6,0],[3.1,.5])},blinks=[1.6,3.2,5.1]),t=TE(look=at_(*JM),blinks=[1.55,3.2]),fill=[FL(2.0,-1.9,2.3,(1.25,-.6,1.6),.8,36)],cam=dict(at=(3.25,-.10,1.62),look=(1.25,.06,1.47),lens=30,fstop=7,focus='j'),board=[2.2]))
FIN=lambda **k:dict(c=CL([],at=CB,yaw=170,**k.get('c',{})),nobag=1,q=QU(at=QB,yaw=90,**{**dict(look=at_(*EM)),**k.get('q',{})}),heap=(-.1,-2.75,.7))
shot('The collateral',5.0,'Over the shoulder','"Your collateral appears to include a judge." "They came with the rug!"',**BA(vo=[('e14',.35),('c10',3.0)],nobag=1,c=CL([],yaw=172,hands=hands(R=H([.16,.34,-.13],(-.3,1,.05),(0,0,-1),14),L=H([.16,.34,-.13],(-.3,1,.05),(0,0,-1),14)),look=looks((0,EM),(1.9,(1.2,-.6,1.6)),(3.0,EM)),face={'smile':[[0,.7]]}),e=EE(look=looks((0,CM),(1.5,(1.2,-.6,1.7)),(2.6,CM),w=.6),blinks=[.3,2.6]),j=JK(look=at_(1.3,.7,1.5)),fill=EF,cam=dict(otc,at=(-1.25,-2.25,1.74),look=(.42,.02,1.45),lens=27,fstop=8),board=[2.3]))
shot('Approved',2.4,'Insert','"Approved." Ten dollars slides across the counter. It is a cheeseburger.',**BA(vo=[('e15',.2)],stack=(.75,1.55),e=EE(look=at_(0,-.2,1.1,w=.7)),cam=dict(at=(.36,-.62,1.50),look=(0,.06,1.13),lens=33,fstop=5.6,focus=(0,-.05,1.12)),board=[1.6]))
hold=lambda out=.19,f=.36,z=.05:H([out,f,z],(-.25,.55,.8),(-.2,.1,1),26)
def give(t): u=sm(t,3.0,.5); return [.19+.20*u,.36+.10*u,.05-.05*u]
shot('Not a Cheeto',5.0,'Medium','"Aw. This isn\'t a Cheeto." The clown gives it to the pig. "Here. You have it."',**BA(vo=[('c11',.3),('c12',3.05)],nobag=1,held='c',c=CL([],at=CB,yaw=178,hands=hands(L=H(give,(-.25,.55,.8),(-.2,.1,1),26),R=H([.16,.34,-.13],(-.3,1,.05),(0,0,-1),14)),look=looks((0,(-.70,.05,1.36)),(2.85,(-1.6,-.6,1.55)),w=.6),face={'sad':seq([0,.0],[.5,.9],[2.8,.7],[3.2,0]),'worry':[[.2,0],[.6,.6]],'smile':seq([3.0,0],[3.6,1.])},blinks=[.45,2.8,4.6]),fill=[FL(-.9,.55,2.2,(-.38,-.72,1.6),.8,26)],heldside='Left',cam=dict(at=(-.12,.40,1.60),look=(-.42,-.72,1.48),lens=27,fstop=4,focus='c'),board=[1.6]))
qbc=dict(at=(.42,-1.22,1.62),look=(-1.42,-1.48,1.50),lens=43,fstop=4,focus='q'); QF=[FL(-.2,-.75,2.4,(-1.5,-1.5,1.5),.8,28)]
shot('Ten dollars, finally',2.9,'Medium','Eleven months later: "Your Honor. Ten dollars."',**BA(vo=[('q5',.4)],held='q',q=QU(at=QB,yaw=90,look=at_(*JM),face={'smile':seq([0,.3],[2.0,.9])},blinks=[1.3]),fill=QF,cam=qbc,board=[1.4]))
jbc=dict(at=(-.42,-1.42,1.64),look=(1.20,-.74,1.62),lens=40,fstop=4,focus='j'); JBF=[FL(-.1,-1.6,2.4,(1.2,-.7,1.6),.8,28)]
munch=[[.08+.16*i,(.1,.8)[i%2]] for i in range(9)]
shot('Paid',2.8,'Medium','The judge eats the fine. "Paid."',**BA(vo=[('j13',1.65)],held='j',j=P(JB,-72,look=at_(*QM),hands=hands(R=H([.05,.31,.06],(-.35,.45,.8),(-.2,.0,1),26),L=H([.10,.18,-.22],(-.2,.6,-1),(-1,0,0),14)),face={'mm':munch+[[1.5,0]],'smile':seq([1.9,0],[2.4,.5])},blinks=[.7,2.3]),fill=JBF,cam=jbc,board=[2.0]))
shot('How an economy works',3.3,'Medium','"And that... is how an economy works."',**BA(vo=[('e16',.35)],e=EE(look=looks((0,JM),(1.4,CM),w=.6),blinks=[1.35]),fill=EF,cam=ec,board=[1.8]))
shot('The market reacts',2.7,'Low angle','Somebody has just eaten the entire money supply. Burgers fall to $0.00.',**BA(clk=5.9,alarm=.85,cam=dict(at=(-3.3,-.55,1.55),look=(-8.4,-.05,3.75),lens=21,fstop=9,focus=(-8.4,0,4.)),board=[2.4]))
shot('Not again',3.3,'Medium','"Oh. Not again." He begins to swell.',**BA(vo=[('e17',.3)],alarm=-9,clk=8.6,e=EE(look=looks((0,(-8.4,0,4.4)),(.95,CM),w=.55),blinks=[1.0],face={'swell':seq([2.0,0],[2.35,.18],[2.55,.10],[3.0,.38],[3.3,.45]),'shock':seq([2.1,0],[2.5,1.])}),fill=EF,cam=dict(ec,look=(.03,.80,1.68)),board=[2.6]))
fin=dict(at=(2.55,-3.75,1.70),look=(-.62,-.35,1.22),lens=23,fstop=10,focus=(-.4,-.7,1.4))
FC=dict(c=CL([],at=CB,yaw=200,hands=hands(**{s:H([.16,.30,-.16],(-.2,1,-.1),(0,0,-1),16) for s in 'LR'})),nobag=1,heap=(-1.2,-3.6,.6))
shot('Boom',2.5,'Wide','The loan officer explodes. It is mostly cheeseburgers.',**BA(alarm=-9,clk=11.9,boom=.55,**{**FC,'c':dict(FC['c'],look=at_(*EM),lean=lambda t:(1-9*sm(t,.55,.12),0))},e=EE(look=at_(*CM,w=.5),face={'swell':seq([0,.45],[.25,.75],[.35,.62],[.55,1.35]),'shock':[[0,1.]]}),t=TE(look=at_(0,.8,1.7,w=.7)),j=JK(yaw=130,look=at_(*EM),lean=lambda t:(1-9*sm(t,.55,.12),0)),q=QU(at=QB,yaw=90,look=at_(*EM)),cam=dict(fin,shake=[[.54,0],[.6,.05],[1.2,0]]),board=[.95]))
shot('Next',3.6,'Wide','Silence. Lunch settles. Brenda has seen this before. "Next."',**BA(vo=[('t3',1.2)],after=1,clk=14.5,**{**FC,'c':dict(FC['c'],look=at_(0,.6,1.2))},t=TE(look=looks((0,(0,.8,1.4)),(1.6,(1.6,-3.,1.5))),blinks=[1.5]),j=JK(yaw=130,look=at_(0,.6,1.3)),q=QU(at=QB,yaw=90,look=at_(0,.6,1.3)),hats=['q','j'],cam=fin,board=[2.1]))
pq=dict(at=(1.15,-2.05,1.60),look=(-1.55,-1.72,1.26),lens=31,fstop=7,focus='q')
shot("You can't park that in here",5.0,'Two shot','The prosecutor gets up, walks over to the tandem, and starts a new form. "Sir. You can\'t park that in here." "I\'m sitting."',**BA(still=20,vo=[('p6',.0),('q6',3.4)],after=1,hats=['q'],q=QU(at=QB,yaw=90,look=looks((0,EM),(.7,(-1.7,-2.3,1.55)),w=.85),face={'worry':[[0,.4]]},blinks=[.65,3.0]),p=P(PB,38,look=at_(-1.5,-1.5,1.55),face={'frown':[[0,.6]]},hands=hands(R=H([.10,.34,.02],(-.2,1,.2),(0,0,-1),40)),blinks=[2.6]),ticket='p',fill=[FL(.2,-2.6,2.4,(-1.5,-1.8,1.5),.9,34)],cam=pq,board=[1.5]))
shot('On which seat, again',1.8,'Medium','"On which seat?"',**BA(still=20,vo=[('j14',.4)],after=1,hats=['j'],j=P(JB,-72,look=at_(*QM),hands=hands(**{s:H([.12,.30,-.16],(-.2,1,-.1),(0,0,-1),16) for s in 'LR'}),face={'frown':[[0,.4]]},blinks=[.3]),fill=JBF,cam=jbc,board=[.8]))
shot('Both, again',3.3,'Medium','"...Both."',**BA(still=20,vo=[('q7',.7)],after=1,hats=['q'],q=QU(at=QB,yaw=90,look=looks((0,JM),(.4,(-.4,-1.2,1.2)),(1.3,JM)),face={'worry':seq([0,.3],[.7,1.])},blinks=[.4,1.3,2.5]),fill=QF,cam=qbc,board=[1.9]))
shot('No Standing',6.6,'End card','A No Standing sign. In the dark: "Objection!" "To what?" "...Lamp." Bonk.',set='card',vo=[('d8',.7),('j15',2.0),('d9',2.7)],board=[3.])
SHOTS=S_
for x in SHOTS:      # the eel's motion clip starts to walk after about three seconds of it
    if 'e' in x and x['s']>4.4: x['e']['time']=2.7/x['s']
START={}; _t=0
for _s in SHOTS: _s['s']=round(_s['s']*24)/24; START[_s['id']]=_t; _t+=_s['s']
TOTAL=_t
if __name__=='__main__':
    import json; W=json.load(open(__file__.rsplit('/',1)[0]+'/words.json')); print(len(SHOTS),round(TOTAL,1)); used=[v[0] for s in SHOTS for v in s.get('vo',[])]; print('unused',set(W)-set(used),'twice',[u for u in used if used.count(u)>1])
    for s in SHOTS:
        for n,t in s.get('vo',[]):
            e=t+W[n][-1][1]; 
            if e>s['s']-.25: print('tight',s['id'],n,round(e,2),s['s'])
