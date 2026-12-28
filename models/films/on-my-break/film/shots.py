"""ON MY BREAK: a snail who is a burglar. 24 pictures a second, metres and seconds.
Who: s snail, u museum guard, n Nana, l mall cop, c cop. The snail always heads towards -X; whoever stops him stands in front of him, looking towards +X.
In 'snail': loot = what is on his back, v = speed in metres a second, lid = how heavy his eyelids are, stretch = how far his stalks shoot up."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=(V(ev(h['dir'],t)) if h.get('world') else M@f(ev(h['dir'],t))),palm=(V(ev(h['palm'],t)) if h.get('world') else M@f(ev(h['palm'],t))),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']))
        return o
    return go
sway=lambda a,p=0.:(lambda t:(1.5+a*sin(t*1.7+p),a*1.2*sin(t*1.1+p)))
DOWN=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26)
SIDE=hands(R=DOWN,L=DOWN)
FOLD=hands(R=H([-.02,.26,-.27],(-.95,.25,-.05),(.0,-1,.1),16),L=H([-.05,.30,-.22],(-.95,.2,-.08),(0,-1,.1),16))
BELT_=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45); BELT=hands(R=BELT_,L=BELT_)
HIPS=hands(R=H([.27,.03,-.30],(-.65,.55,-.45),(-.4,-.2,-.6),38),L=H([.27,.03,-.30],(-.65,.55,-.45),(-.4,-.2,-.6),38))
TORCH=hands(R=H([.12,.34,.06],(-.15,1,-.05),(-.2,0,-1),62),L=DOWN)
RIDE=hands(R=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58),L=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58))
def P(at_,yaw_,p,**k): d=dict(clip='77_02',t0=1.+p*2,time=.32,at=at_,yaw=yaw_,lean=sway(.8,p),hands=SIDE,face={},pin=True); d.update(k); return d
def eye(p,w=.85): return lambda t:(p(t) if callable(p) else p,w)
def to(p,q,t0,d=.3,w=.85): return lambda t:(V(p).lerp(V(q),S((t-t0)/d)),w)
def Cam(at,look,lens,focus,fstop=6.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def Sn(loot,**k): d=dict(at=(.30,0),yaw=-90,v=0.,loot=loot,face={},trail=1.2); d.update(k); return d
AHEAD=V((-7,0,1.1)); SE=V((-.55,0,1.10))      # what he looks at; where his eyes are
# ---------------------------------------------------------------- places to stand and look from
UE=V((-1.75,-.05,1.62)); uu=lambda **k:P((-1.85,-.05),90,1.4,**{'hands':TORCH,'look':eye(SE),**k})
CS=Cam((-2.00,-.95,1.42),(.10,.05,.84),33,'s'); CSc=Cam((-1.80,-.66,1.22),(-.38,.02,.855),35,'s',5.)          # on the snail; closer
CU=Cam((-.35,-.62,1.42),(-1.85,-.03,1.50),36,'u',5.)
NE=V((-1.42,-.05,1.10)); nn=lambda **k:P((-1.50,-.05),90,1.4,**{'hands':HIPS,'look':eye(SE),**k}); CN=Cam((-.30,-.62,1.16),(-1.50,-.03,.98),38,'n',5.)
LE=V((-1.75,.35,1.85)); ll=lambda **k:P((-1.95,.35),90,1.4,**{'hands':RIDE,'z':.22,'look':eye(SE),**k}); CL=Cam((-.42,-.72,1.52),(-1.95,.33,1.60),36,'l',5.)
Y=1.05; SEy=V((-.55,Y,1.10)); CE=V((-1.70,Y,1.56)); cc=lambda **k:P((-1.80,Y),90,1.4,**{'hands':BELT,'look':eye(SEy),**k}); CC=Cam((-.42,.32,1.44),(-1.80,Y+.02,1.45),36,'c',5.); CSy=Cam((-2.05,.10,1.46),(.10,Y+.05,.92),32,'s'); CSyc=Cam((-1.80,.38,1.22),(-.38,Y+.02,.855),35,'s',5.)
AT=lambda **k:Sn('atm',at=(.30,Y),**k)
# the four of them, near the empty pedestal
g4=lambda **k:dict(u=P((-1.05,-.62),62,0.,hands=BELT,**k.get('u',{})),n=P((-.42,-.52),22,1.,hands=HIPS,**k.get('n',{})),l=P((.28,-.50),-22,2.,hands=BELT,**k.get('l',{})),c=P((.92,-.62),-62,3.,hands=BELT,**k.get('c',{})))
MID=V((-.05,-1.2,1.5)); TG=V((-.75,1.3,1.05)); G1,G2,G3,G4=V((-1.0,-.70,1.6)),V((-.40,-.6,1.08)),V((.28,-.6,1.62)),V((.86,-.7,1.56))
r4=lambda t0=None,sn=SE,**k:dict(u=P((-1.95,.72),88,0.,hands=BELT,look=eye(sn),**k.get('u',{})),n=P((-1.62,.22),90,1.,hands=HIPS,look=eye(sn),**k.get('n',{})),c=P((-1.90,-.28),92,3.,hands=k.get('chand',BELT),look=eye(sn),**k.get('c',{})),l=P((-2.02,-.86),86,2.,hands=BELT,look=eye(sn),**k.get('l',{})))
C4=Cam((.55,-.62,1.46),(-1.95,-.02,1.28),30,'c',8.)
SHOTS=[
 dict(id='S01',set='night',s=4.8,board=[3.2],name='The getaway',size='Wide',title=1,time='2:00 AM',alarm=99,what='A museum at night. The alarm is going. A very large snail in a burglar mask is leaving with the vase. He has been leaving for some time.',
  snail=Sn('vase',at=(.55,0),v=.045,look=eye(AHEAD,.7)),cam=Cam((-.75,-4.1,1.30),(.05,.6,1.02),29,'s',9.)),
 dict(id='S02',set='night',s=3.0,board=[1.4],name='Go go go',size='Close-up',vo=[('s1',.45)],alarm=99,what='He is giving it everything. "Go, go, go, go, go!"',snail=Sn('vase',v=.05,look=lambda t:(V((-4,1.2*sin(t*3.1),1.15)),.8),face={'lid':[[0,.05]],'shock':[[0,.4]],'smile':[[0,-.2]],'frown':[[0,.4]]}),cam=CSc),
 dict(id='S03',set='night',s=1.9,board=[1.0],name='Freeze!',size='Medium',vo=[('u1',.5)],alarm=99,torch=(-.5,0,.9),what='A guard with a torch. "Freeze!"',u=uu(lean=lambda t:(10-6*S(t/.4),0)),cam=CU),
 dict(id='S04',set='night',s=3.6,board=[2.6],name='Morning',size='Medium',vo=[('s2',2.35)],alarm=.7,what='He freezes. It is hard to tell. The alarm stops. "...Morning."',snail=Sn('vase',v=0,go=lambda t:.05*min(t,.55),look=lambda t:(V((-4,0,1.1)).lerp(UE,S((t-1.5)/.5)),.8),face={'lid':[[.4,.0],[1.3,.0],[1.9,.34]],'stretch':[[.45,0],[.62,1],[1.2,1],[1.7,0]],'shock':[[.4,.3],[.6,1],[1.3,1],[1.8,0]],'smile':[[1.9,0],[2.3,.9]]},blinks=[2.05]),cam=CS),
 dict(id='S05',set='late',s=2.3,board=[1.1],name='Where is it?',size='Medium',vo=[('u2',.35)],torch=lambda t:tuple(V((-.5,0,.9)).lerp(V((2.0,0,1.3)),S((t-.3)/.4)-S((t-1.6)/.4))),what='"Where\'s the vase?"',u=uu(look=to(V((2.3,.2,1.1)),SE,1.5)),cam=CU),
 dict(id='S06',set='late',s=2.4,board=[1.3],name='The vase',size='Medium',vo=[('s3',.7)],what='"I\'m the vase."',snail=Sn('vase',look=eye(UE),face={'smile':[[0,.5]]},blinks=[.35]),cam=CS),
 dict(id='S07',set='late',s=3.4,board=[1.9],name='Vases',size='Medium',vo=[('u3',1.35)],torch=(-.3,0,1.),what='The guard looks at him for a while. "Vases don\'t have eyes."',u=uu(look=lambda t:(V((.5,0,1.0)).lerp(SE,S((t-.7)/.3)),.85),lean=lambda t:(3+5*S(t/.6)-4*S((t-1.)/.4),0),blinks=[.55]),cam=CU),
 dict(id='S08',set='late',s=2.1,board=[1.0],name='Not the cheap ones',size='Close-up',vo=[('s4',.4)],what='"Not the cheap ones."',snail=Sn('vase',look=eye(UE),face={'smile':[[0,.5]],'lid':[[0,.42]]},blinks=[1.75]),cam=CSc),
 dict(id='S09',set='late',s=1.9,board=[.9],name='Where to?',size='Medium',vo=[('u4',.3)],torch=(-.3,0,1.),what='"So where are you going?"',u=uu(),cam=CU),
 dict(id='S10',set='late',s=2.8,board=[1.4],name='Smoke break',size='Medium',vo=[('s5',.75)],what='He has a cigarette going. The smoke comes out of the top of the vase. "Smoke break."',snail=Sn('vase',cig=1,smoke=1,look=eye(UE),face={'lid':[[0,.42]]},blinks=[.4]),cam=Cam((-2.05,-1.05,1.48),(.12,.08,.98),29,'s')),
 dict(id='S11',set='late',s=2.5,board=[1.2],name='Not in here',size='Medium',vo=[('u5',.35)],torch=(-.3,0,1.),what='"You can\'t smoke in a museum."',u=uu(blinks=[2.2]),cam=CU),
 dict(id='S12',set='late',s=2.8,board=[1.4],name='Going outside',size='Close-up',vo=[('s6',.35)],what='"That\'s why I\'m going outside."',snail=Sn('vase',cig=1,look=eye(UE),face={'lid':[[0,.40]],'smile':[[0,.3],[2.2,.8]]}),cam=CSc),
 dict(id='S13',set='late',s=3.8,board=[2.4],name='He thinks',size='Medium',vo=[('u6',1.55)],torch=(-.3,0,.6),what='The guard thinks about this. There is nothing wrong with it. "...Okay. Ten minutes."',u=uu(look=lambda t:(SE.lerp(V((-1.2,-1.4,2.5)),S((t-.3)/.4)-S((t-1.3)/.35)),.8),blinks=[.8,3.2]),cam=CU),
 dict(id='S14',set='late',s=4.6,board=[2.6],name='Better make it forty',size='Wide',vo=[('s7',.8)],card=('DISTANCE FROM SCENE OF CRIME','3 FEET',2.1),what='The door is a long way off. "Better make it forty."',snail=Sn('vase',at=(.40,0),v=.045,cig=1,smoke=1,look=eye(AHEAD,.7)),u=P((-1.55,1.75),18,1.4,hands=BELT,look=lambda t:(V((-.55-.04*t,0,1.1)),.8)),cam=Cam((2.75,-2.15,1.55),(-2.2,.25,1.05),27,'s',9.)),
 # ---- Nana
 dict(id='S15',set='nana',s=4.4,board=[3.3],name='The lamp',size='Wide',vo=[('n1',2.65)],time='4:00 AM',place="NANA'S HOUSE",what='Nana\'s front room, in the dark. A lamp is crossing the carpet. "Who are you?"',snail=Sn('lamp',v=0,go=lambda t:.045*min(t,2.4),look=lambda t:(AHEAD.lerp(NE,S((t-2.8)/.4)),.8),face={'stretch':[[2.7,0],[2.85,.6],[3.6,.0]],'shock':[[2.7,0],[2.85,1],[3.8,.2]]}),n=nn(),cam=Cam((-.55,-3.25,1.30),(-.30,.4,.92),27,'s',9.)),
 dict(id='S16',set='nana',s=2.2,board=[1.2],name='Your lamp',size='Medium',vo=[('s8',.7)],what='"I\'m your lamp."',snail=Sn('lamp',look=eye(NE),face={'smile':[[0,.2],[.6,.9]]},blinks=[.3]),cam=CS),
 dict(id='S17',set='nana',s=2.6,board=[1.3],name='It does not walk',size='Close-up',vo=[('n2',.35)],what='"My lamp doesn\'t walk."',n=nn(face={'fierce':[[0,.4]]}),cam=CN),
 dict(id='S18',set='nana',s=3.1,board=[1.3],name='Morning stroll',size='Close-up',vo=[('s9',.35)],what='"Morning stroll. Doctor\'s orders."',snail=Sn('lamp',look=eye(NE),face={'smile':[[0,.4]]},blinks=[1.6]),cam=CSc),
 dict(id='S19',set='nana',s=2.4,board=[1.1],name='Four in the morning',size='Close-up',vo=[('n3',.35)],what='"It\'s four in the morning."',n=nn(face={'fierce':[[0,.5]]},blinks=[2.1]),cam=CN),
 dict(id='S20',set='nana',s=3.0,board=[1.6],name='I work nights',size='Medium',vo=[('s10',.45)],what='"I\'m a lamp. I work nights."',snail=Sn('lamp',look=eye(NE),face={'lid':[[0,.40]]},blinks=[.25,2.7]),cam=CS),
 dict(id='S21',set='nana',s=3.8,board=[1.2,2.7],name='The test',size='Medium wide',whole=1,what='She walks round to the side and pulls the chain. The lamp comes on. So do his eyes.',snail=Sn('lamp',look=lambda t:(V((.30,-.62,1.05)).lerp(V((-2.2,-1.5,1.3)),S((t-1.95)/.2)),.62),pull=lambda t:S((t-1.35)/.25)-S((t-1.75)/.12),on=lambda t:1. if t>1.68 else 0.,face={'lid':[[1.6,.25],[1.72,0]],'shock':[[1.65,0],[1.75,1],[3.2,.7]],'stretch':[[1.65,0],[1.75,.9],[2.6,.5]],'smile':[[2.4,.0],[2.9,1.]],'frown':[[0,.3],[2.4,.2],[2.8,0]]},blinks=[]),
  n=P((.42,-.62),176,1.4,look=lambda t:(V((.37,0,.75)).lerp(V((.33,.0,1.05)),S((t-1.9)/.3)),.85),hands=hands(R=H([[.3,(.62,-.45,.55)],[1.1,(.40,-.10,.70)],[1.35,(.40,-.10,.70)],[1.6,(.40,-.10,.65)],[1.9,(.41,-.16,.68)],[2.6,(.60,-.42,.58)]],(-.1,1,.1),(0,0,-1),[[.8,10],[1.1,50],[1.8,50],[2.0,15]],world=True),L=H([.27,.03,-.30],(-.65,.55,-.45),(-.4,-.2,-.6),38))),cam=Cam((-1.95,-1.35,1.34),(.18,-.18,.90),30,'s',7.)),
 dict(id='S22',set='nana',s=3.2,board=[1.7],name='Before dark',size='Close-up',vo=[('n4',.45)],what='There is no arguing with it. "Hmph. Be back before dark."',snail=Sn('lamp',on=lambda t:1.,look=eye(NE)),n=nn(face={'fierce':[[0,.2]]}),cam=CN),
 dict(id='S23',set='nana',s=2.6,board=[1.0],name='When I start',size='Medium',vo=[('s11',.45)],what='"That\'s when I start."',snail=Sn('lamp',on=lambda t:1.,look=eye(NE),face={'smile':[[0,.5]],'lid':[[0,.40]]},blinks=[2.0]),cam=CS),
 # ---- the mall
 dict(id='S24',set='mall',s=5.4,board=[3.3],name='The chase',size='Wide',vo=[('l1',2.9)],time='1:00 PM',place='THE MALL',card=('SPEED OF PURSUIT','0.03 MPH',1.0),scooter=1,what='A pursuit. The mall cop is flat out beside a snail with a toilet on his back. "Pull over!"',snail=Sn('toilet',at=(.75,-.15),v=.06,look=lambda t:(AHEAD.lerp(V((-.3,1.,1.8)),S((t-3.3)/.4)-S((t-4.4)/.4)),.75),face={'shock':[[0,.3]]}),l=P((.30,1.05),-90,1.4,z=.22,hands=RIDE,ride=lambda t:.06*t,look=lambda t:(V((-6,1,1.7)).lerp(V((-.3,0,1.1)),S((t-1.6)/.4)),.85),lean=lambda t:(12,0)),cam=Cam((-1.55,-3.0,1.45),(.10,.35,1.08),27,'s',9.)),
 dict(id='S25',set='mall',s=2.4,board=[1.3],name='Problem, officer?',size='Medium',vo=[('s12',.65)],what='"Problem, officer?"',snail=Sn('toilet',look=eye(LE),face={'smile':[[0,.7]]},blinks=[.3]),cam=CS),
 dict(id='S26',set='mall',s=2.4,board=[1.1],name='Our toilet',size='Medium',vo=[('l2',.4)],scooter=2,what='"That\'s our toilet."',l=ll(),cam=CL),
 dict(id='S27',set='mall',s=2.0,board=[1.0],name='The toilet',size='Close-up',vo=[('s13',.45)],what='"I\'m the toilet."',snail=Sn('toilet',look=eye(LE)),cam=CSc),
 dict(id='S28',set='mall',s=1.7,board=[.8],name='Where ya headed?',size='Medium',vo=[('l3',.35)],scooter=2,what='"Where ya headed?"',l=ll(lean=lambda t:(5,0)),cam=CL),
 dict(id='S29',set='mall',s=2.2,board=[1.0],name='Bathroom break',size='Medium',vo=[('s14',.6)],what='"Bathroom break."',snail=Sn('toilet',look=eye(LE),blinks=[.35]),cam=CS),
 dict(id='S30',set='mall',s=3.6,board=[2.0],name='A problem',size='Medium',vo=[('l4',1.3)],scooter=2,what='This takes him a moment. "But... you\'re a toilet."',l=ll(look=lambda t:(V((.4,0,.8)).lerp(SE,S((t-1.1)/.3)),.85),blinks=[.5,.8]),cam=CL),
 dict(id='S31',set='mall',s=2.9,board=[1.5],name='Principles',size='Close-up',vo=[('s15',.6)],what='With great dignity: "I don\'t go where I work."',snail=Sn('toilet',look=eye(LE),face={'smile':[[0,.0]],'lid':[[0,.45]],'tilt':[[0,0],[.6,3]]},blinks=[2.5]),cam=CSc),
 dict(id='S32',set='mall',s=2.6,board=[1.6],name='Respect',size='Medium',vo=[('l5',1.15)],scooter=2,what='A hand on his heart. "Respect."',l=ll(hands=hands(R=H([[.3,[.24,.33,-.24]],[.95,[.00,.33,-.04]]],[[.3,[-.1,1,-.1]],[.95,[-.9,.2,.25]]],[[.3,[0,0,-1]],[.95,[0,-1,0]]],[[.3,55],[.9,6]]),L=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58)),lean=lambda t:(3+7*S((t-1.)/.5),0)),cam=CL),
 dict(id='S33',set='mall',s=3.2,board=[1.8],name='Excuse me',size='Medium',what='The toilet flushes by itself. Nobody mentions it.',snail=Sn('toilet',lturn=0,look=lambda t:(LE.lerp(V((3,-2.,1.0)),S((t-.75)/.25)-S((t-1.7)/.35)),.8),lever=lambda t:S((t-.45)/.12)-S((t-.8)/.5),face={'shock':[[.5,0],[.7,.9],[1.7,.6],[2.2,0]],'smile':[[1.9,.0],[2.4,1.]],'lid':[[.5,.3],[.65,.0],[1.9,.1],[2.3,.35]]},blinks=[1.9,2.2]),cam=Cam((-1.35,-2.05,1.45),(.12,.08,.80),30,'s')),
 # ---- the street
 dict(id='S34',set='street',s=3.8,board=[2.6],name='Hold it',size='Wide',vo=[('c1',2.0)],time='4:00 PM',place='DOWNTOWN',what='A cash machine is going past the shops. "Hold it."',snail=AT(v=0,go=lambda t:.045*min(t,2.2),look=lambda t:(V((-7,Y,1.1)).lerp(CE,S((t-2.3)/.4)),.8)),c=cc(hands=hands(R=H([[1.6,[.20,.10,-.36]],[2.1,[.10,.46,.05]]],[[1.6,[-.7,.5,-.5]],[2.1,[0,.15,1]]],[[1.6,[-.3,-.6,-.3]],[2.1,[0,1,0]]],[[1.6,45],[2.1,2]]),L=BELT_)),cam=Cam((-.85,-2.55,1.45),(-.45,1.3,1.02),27,'s',9.)),
 dict(id='S35',set='street',s=2.5,board=[1.2],name='They do not walk',size='Medium',vo=[('c2',.4)],what='"ATMs don\'t walk."',c=cc(),cam=CC),
 dict(id='S36',set='street',s=3.0,board=[1.5],name='When you need one',size='Medium',vo=[('s16',.5)],what='"Ever try to find one when you need one?"',snail=AT(look=eye(CE),blinks=[.3,2.75]),cam=CSy),
 dict(id='S37',set='street',s=2.8,board=[1.7],name='That is true',size='Medium',vo=[('c3',1.15)],what='She has. "...That\'s true."',c=cc(look=lambda t:(SEy.lerp(V((-.8,-.6,2.4)),S((t-.25)/.35)-S((t-1.0)/.3)),.8)),cam=CC),
 dict(id='S38',set='street',s=3.5,board=[1.8],name='Forty dollars',size='Medium',vo=[('c4',.4)],what='"Okay. Then give me forty dollars."',c=cc(lean=lambda t:(2+5*S((t-1.)/.5),0),face={'smile':[[2.6,0],[3.1,.6]]}),cam=CC),
 dict(id='S39',set='street',s=2.8,board=[1.6],name='Please wait',size='Close-up',what='He did not think it would come to this.',snail=AT(page=lambda t:1,look=eye(CE),face={'gx':[[.5,0],[.7,-26],[1.2,-26],[1.4,26],[1.9,26],[2.1,0]],'shock':[[0,.6]],'lid':[[0,.08]],'smile':[[0,-.1]],'frown':[[0,.6]]},blinks=[.35,2.3]),cam=CSyc),
 dict(id='S40',set='street',s=4.0,board=[2.6],name='The fee',size='Insert',vo=[('s17',2.2)],what='Two twenties come out. It is his own money. "There\'s a three dollar fee."',snail=AT(page=lambda t:1 if t<1.0 else 2,cash=lambda t:S((t-1.0)/1.0),look=eye(CE)),cam=Cam((-.62,.42,1.36),(.24,Y+.02,.99),36,(.12,Y,.98),7.)),
 dict(id='S41',set='street',s=3.2,board=[1.6],name='Robbery',size='Medium',vo=[('c5',.45)],billhand=1,what='"Three dollars? That\'s robbery."',c=cc(look=lambda t:(V((-1.55,Y-.1,1.2)).lerp(SEy,S((t-.4)/.3)),.85),hands=hands(R=H([.10,.34,.02],(-.15,.7,.55),(-1,0,.1),48),L=BELT_)),cam=CC),
 dict(id='S42',set='street',s=3.4,board=[1.6],name='That word',size='Close-up',vo=[('s18',.75)],what='"Let\'s not use that word."',snail=AT(look=lambda t:(CE.lerp(V((-3.,-.8,1.3)),S((t-.3)/.2)-S((t-.7)/.2)),.8),face={'lid':[[.1,.3],[.25,0],[1.,.1],[2.6,.3]],'shock':[[.1,0],[.25,1],[1.2,.5],[2.6,0]],'stretch':[[.1,0],[.25,.7],[1.,.0]],'smile':[[1.2,0],[2.9,.8]]},blinks=[2.9]),cam=CSyc),
 # ---- the museum again: they compare notes
 dict(id='S43',set='late',s=4.9,board=[1.1],name='They compare notes',size='Group',vo=[('u7',.5),('n5',2.65)],time='9:00 PM',place='THE MUSEUM, AGAIN',what='Everybody who was burgled today. "The vase was on a smoke break." "My lamp went for a stroll."',**g4(u=dict(look=eye(G4)),n=dict(look=lambda t:(G1.lerp(G4,S((t-2.4)/.4)),.8)),l=dict(look=lambda t:(G1.lerp(G2,S((t-2.8)/.4)),.8)),c=dict(look=lambda t:(G1.lerp(G2,S((t-2.8)/.4)),.8))),cam=Cam((-.05,-3.45,1.52),(-.05,.2,1.28),29,'n',9.)),
 dict(id='S44',set='late',s=2.6,board=[1.2],name='Had to go',size='Two-shot',vo=[('l6',.45)],what='"My toilet had to go."',**{k:v for k,v in g4(l=dict(look=eye(G4),blinks=[2.2]),c=dict(look=eye(G3))).items() if k in'lc'},cam=Cam((.42,-2.05,1.55),(.58,-.3,1.46),32,'l',6.)),
 dict(id='S45',set='late',s=3.2,board=[2.0],name='Wait a minute',size='Close-up',vo=[('c6',1.55)],what='The cop has forty dollars and a bad feeling. "Wait a minute."',**{k:v for k,v in g4(c=dict(look=lambda t:(G3.lerp(V((-.3,-2.2,1.7)),S((t-.4)/.5)),.8),blinks=[1.1]),l=dict(look=eye(G4))).items() if k in'lc'},cam=Cam((.10,-1.75,1.55),(.86,-.55,1.50),38,'c',5.)),
 dict(id='S46',set='late',s=4.6,board=[1.6,4.0],name='Behind them',size='Group',vo=[('s1',.5)],what='"Go, go, go, go, go." Behind them, something is making a run for it. One by one, they turn round.',snail=Sn('shell',at=(.35,1.35),v=.09,trail=2.5,look=lambda t:(V((-7,1.35,1.1)).lerp(V((-.05,-1.5,1.5)),S((t-3.7)/.3)),.8),face={'lid':[[0,.1],[3.6,.1],[3.75,0]],'shock':[[0,.4],[3.6,.4],[3.8,1]],'stretch':[[3.6,0],[3.8,.8]]}),
  **g4(u=dict(look=lambda t:(G4.lerp(TG,S((t-3.0)/.3)),.9),turn=lambda t:103*S((t-3.05)/.5)),n=dict(look=lambda t:(MID.lerp(TG,S((t-2.4)/.3)),.9),turn=lambda t:161*S((t-2.45)/.55)),l=dict(look=lambda t:(G4.lerp(TG,S((t-3.3)/.3)),.9),turn=lambda t:-134*S((t-3.35)/.55)),c=dict(look=lambda t:(G3.lerp(TG,S((t-2.7)/.3)),.9),turn=lambda t:-82*S((t-2.75)/.5))),cam=Cam((-.05,-3.45,1.62),(-.05,.2,1.22),29,'n',11.)),
 dict(id='S47',set='late',s=2.7,board=[1.3],name='And you?',size='Group',vo=[('c7',.55)],ped=False,what='"And what are you supposed to be?"',**r4(),cam=C4),
 dict(id='S48',set='late',s=5.0,board=[1.2,3.4],name='Nothing on his back',size='Medium',vo=[('s19',2.6)],ped=False,what='He looks at his back. It is just his shell. For the first time today he has no story. "I\'m... a snail."',snail=Sn('shell',look=lambda t:(CE.lerp(V((1.6,-1.0,.7)),S((t-.4)/.45)-S((t-1.6)/.45))-V((0,Y*(1-S((t-.4)/.45)+S((t-1.6)/.45)),0)),.9),face={'lid':[[0,.1]],'shock':[[0,.5]],'smile':[[0,0]],'frown':[[0,.4]]},blinks=[1.2,2.3]),cam=Cam((-1.65,-1.80,1.38),(.12,.05,.74),31,'s')),
 dict(id='S49',set='late',s=2.3,board=[1.2],name='Nobody believes it',size='Group',ped=False,what='Silence. They have heard better.',**r4(u=dict(blinks=[1.1]),n=dict(blinks=[1.5],face={'fierce':[[0,.5]]}),c=dict(blinks=[.8]),l=dict(blinks=[1.3])),cam=C4),
 dict(id='S50',set='late',s=2.0,board=[1.0],name='Nice try',size='Close-up',vo=[('n6',.4)],ped=False,what='"Nice try."',n=nn(face={'fierce':[[0,.4]]}),cam=CN),
 dict(id='S51',set='late',s=2.9,board=[1.7],name='No, really',size='Close-up',vo=[('s20',.35)],ped=False,what='"No, really. I\'m a snail."',snail=Sn('shell',look=lambda t:(V((-1.6,.25*sin(t*3),1.4)),.85),face={'lid':[[0,.0]],'shock':[[0,.7]],'smile':[[0,0]],'frown':[[0,.7]],'stretch':[[0,.2]]}),cam=CSc),
 dict(id='S52',set='late',s=3.3,board=[2.3],name='This big',size='Medium',vo=[('c8',.35)],ped=False,what='"Baby, snails are this big."',c=P((-1.85,-.05),90,1.4,look=lambda t:(SE.lerp(V((-1.45,-.16,1.45)),S((t-1.3)/.25)-S((t-2.4)/.3)),.85),hands=hands(R=H([[.9,[.20,.10,-.36]],[1.5,[.09,.40,.05]]],[[.9,[-.7,.5,-.5]],[1.5,[-.35,.5,.75]]],[[.9,[-.3,-.6,-.3]],[1.5,[-1,0,.2]]],[[.9,45],[1.5,42]]),L=BELT_)),cam=Cam((-.35,-.62,1.42),(-1.85,-.03,1.47),36,'c',5.)),
 dict(id='S53',set='plinth',s=3.8,board=[2.0],name='Put back',size='Wide',vo=[('u8',1.3)],what='He is on a plinth, behind a rope, with a brass plate. "Break\'s over."',snail=Sn('shell',at=(.18,.55),z=.42,trail=0,look=lambda t:(V((-1.7,-.6,1.65)),.8),face={'smile':[[0,0]],'frown':[[0,.8]],'lid':[[0,.40]]},blinks=[.9,2.7]),u=P((-1.75,-.45),128,1.4,hands=BELT,look=lambda t:(V((-.55,.5,1.5)),.85)),cam=Cam((.05,-3.55,1.40),(-.20,.4,.98),27,'s',9.)),
 dict(id='S54',set='dark',s=4.8,board=[1.4,3.4],name='Closing time',size='Medium wide',vo=[('s1',2.6)],what='The lights go out. He looks left. He looks right. "Go, go, go, go, go."',snail=Sn('shell',at=(.18,.55),z=.42,trail=0,v=0,go=lambda t:.05*max(0,t-2.6),look=lambda t:(V((-3,-1.6+5.*(S((t-1.4)/.35)),1.6)).lerp(AHEAD,S((t-2.2)/.3)),.85),face={'smile':[[0,0],[2.2,0],[2.6,.8]],'lid':[[0,.35],[.6,.1]]},blinks=[.5,1.3]),cam=Cam((-1.55,-2.35,1.45),(-.05,.45,1.02),29,'s',7.)),
 dict(id='S55',set='morning',s=6.6,board=[4.2],name='Fair enough',size='Wide',vo=[('u9',2.9)],ped=False,time='9:00 AM',card=('DISTANCE FROM SCENE OF CRIME','3 FEET',4.4),coffee=1,note=(1.35,.60,.66,0),what='The next morning. A card on the plinth: SMOKE BREAK, BACK IN 10. "Fair enough." He is three feet away. He has the vase again.',
  snail=Sn('vase',at=(-.95,.55),trail=1.6,cig=1,smoke=1,v=0,go=lambda t:.05*max(0,t-4.4),look=lambda t:(AHEAD.lerp(V((1.,-1.6,1.5)),.0+S((t-.9)/.3)*0),.7),face={'gx':[[1.,0],[1.3,34],[3.9,34],[4.3,0]],'shock':[[0,.4],[3.9,.4],[4.5,0]],'lid':[[0,.12],[3.9,.12],[4.6,.36]],'smile':[[3.9,0],[4.6,1.]]},blinks=[4.2]),u=P((2.45,-.10),-104,1.4,look=lambda t:(V((1.45,.45,.75)).lerp(V((-.7,.4,1.2)),S((t-1.9)/.3)).lerp(V((3.5,-3.5,1.6)),S((t-3.9)/.4)),.85),turn=lambda t:-115*S((t-3.95)/.7),hands=hands(R=DOWN,L=H([.10,.32,-.10],(-.2,1,.1),(-1,0,0),42))),cam=Cam((-.15,-4.0,1.45),(-.10,.5,.98),25,'s',9.)),
]
START={}; _t=0
for x in SHOTS:
    if x['cam']['focus']=='c': x.setdefault('fill',1.9)
for x in SHOTS: START[x['id']]=_t; _t+=round(x['s']*24)/24     # whole pictures, so sound and picture stay together
TOTAL=_t
END_AT='S42'     # last shot in the finished film (stop after the cash machine); 'S55' gives the long version
if __name__=='__main__': print(len(SHOTS),TOTAL,sum(round(x['s']*24) for x in SHOTS))
