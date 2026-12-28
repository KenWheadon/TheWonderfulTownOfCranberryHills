"""DUTY FREE. 24 pictures a second, metres and seconds. Who: b boss, k small frog, d dealer, g big frog; o border officer, c cop, l mall cop, s guard (u), n Nana.
'scam' puts the card game in the background: who loses the wallet, where, and 'tau', how far into the trick it is when the shot starts
(0 the deck, 5.0 the sword, 7.3 the tongue, 8.4 the victim starts looking for the wallet)."""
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
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']))
        return o
    return go
sway=lambda a,p=0.:(lambda t:(1.5+a*sin(t*1.7+p),a*1.2*sin(t*1.1+p)))
SIDE=lambda k=0.:hands(R=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26),L=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26))
FOLD=hands(R=H([-.02,.26,-.27],(-.95,.25,-.05),(.0,-1,.1),16),L=H([-.05,.30,-.22],(-.95,.2,-.08),(0,-1,.1),16))
CARRY=hands(R=H([.17,.33,-.31],(-.05,1,.02),(0,0,1),8),L=H([.17,.33,-.31],(-.05,1,.02),(0,0,1),8))          # palms up under a case
BOX=lambda z=-.30,f=.36:hands(R=H([.25,f,z],(-.10,1,.0),(-1,0,.1),14),L=H([.25,f,z],(-.10,1,.0),(-1,0,.1),14))  # a box between the hands
BELT=hands(R=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45),L=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45))  # thumbs in the belt
PAT=lambda f=9.,p=0.:hands(R=H(lambda t:[.25,.05+.03*abs(sin(t*f+p)),-.40+.05*sin(t*1.9+p)],(-.2,.25,-1),(-.8,-.5,0),14),L=H(lambda t:[.12+.12*S((sin(t*1.6+p)+.4)/.8),.17-.10*S((sin(t*1.6+p)+.4)/.8)+.035*abs(cos(t*f+p)),-.06-.30*S((sin(t*1.6+p)+.4)/.8)],(-.8,.1,-.2),(0,-1,0),14))
def P(at_,yaw_,p,**k): d=dict(clip='77_02',t0=1.+p*2,time=.32,at=at_,yaw=yaw_,lean=sway(.8,p),hands=SIDE(),face={},pin=True); d.update(k); return d
def W(at_,yaw_,t0,**k): d=dict(clip='17_08',t0=t0,time=.80,travel=(0,3.4),at=at_,yaw=yaw_,face={}); d.update(k); return d
def eye(p,w=.8): return lambda t:(p(t) if callable(p) else p,w)
def to(p,q,t0,d=.3,w=.85): return lambda t:(V(p).lerp(V(q),S((t-t0)/d)),w)
def Cam(at,look,lens,focus,fstop=7.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
SW=dict(hip=((.27,.12,1.02),(.25,-.85,-.45),(0,-.4,1)),rest=((.27,.30,1.02),(.06,.16,-1),(0,1,.1)),high=((.10,.26,1.86),(-.22,-.50,.85),(0,1,.4)),low=((-.06,.36,.972),(-.03,1,-.035),(0,0,-1)))
# ---------------------------------------------------------------- 1 the hideout
bE,kE,dE,gE=V((0,-1.2,1.66)),V((.84,-1.2,1.60)),V((-.84,-1.2,1.62)),V((-1.55,-1.0,1.7)); CAS=V((0,-.42,1.0)); PILE=V((-.36,-.36,1.0))
dB=lambda **k:P((0,-1.30),180,0.,**k)
dK=lambda **k:P((.84,-1.32),188,3.,**{'hands':FOLD,**k})
dD=lambda **k:P((-.84,-1.32),172,1.,**{'hands':FOLD,**k})
dG=lambda **k:P((-1.62,-1.12),155,2.,**{'hands':FOLD,**k})
# ---------------------------------------------------------------- 2 the border: they look towards +Y, the officer towards -Y
B2,K2,O2=V((-.25,-.95,1.66)),V((.52,-1.0,1.60)),V((.10,.45,1.62)); S2=lambda tau,**k:dict(at=(-2.75,-4.7),yaw=90,who='m',tau=tau,**k)
bB=lambda **k:P((-.25,-1.05),180,0.,**k); bK=lambda **k:P((.55,-1.12),188,3.,**{'hands':FOLD,**k}); bO=lambda **k:P((.10,.60),0,1.4,**{'hands':BELT,**k})
CA=Cam((.12,.72,1.60),(-.40,-1.5,1.40),29,'b'); CO=Cam((-.42,-1.32,1.62),(.12,.6,1.52),36,'o',5.)
CASE=lambda o:dict(who='b',at=(0,.50,-.285),open=o)
# ---------------------------------------------------------------- 3 the street: they look towards -X, the cop towards +X
B3,K3,C3=V((.42,1.0,1.66)),V((.80,1.72,1.60)),V((-1.05,1.30,1.55)); S3=lambda tau,**k:dict(at=(4.9,1.25),yaw=0,who='v',tau=tau,**k)
sB=lambda **k:P((.50,1.0),-94,0.,**k); sK=lambda **k:P((.88,1.72),-98,3.,**{'hands':FOLD,**k}); sC=lambda **k:P((-1.18,1.32),88,1.4,**{'hands':BELT,**k})
CS=Cam((-1.15,-.42,1.58),(1.25,1.05,1.36),30,'b'); CC=Cam((.22,.18,1.56),(-1.2,1.34,1.47),36,'c',5.)
PH=hands(R=H([.235,.13,.30],(-.25,.10,1),(-1,.15,0),52),L=H([.24,.02,-.52],(0,.12,-1),(-1,.1,0),26))
# ---------------------------------------------------------------- 4 the mall: they look towards -X
B4,K4,L4=V((.52,.10,1.66)),V((.75,.95,1.60)),V((-1.55,.35,1.85)); S4=lambda tau,who='x',**k:dict(at=(5.6,-.65),yaw=0,who=who,tau=tau,**k)
mB=lambda **k:P((.72,-.12),-90,0.,**k); mK=lambda **k:P((.62,.80),-92,3.,**{'hands':hands(R=H([.18,.30,-.24],(-.1,1,-.1),(0,0,-1),45),L=H([.18,.30,-.24],(-.1,1,-.1),(0,0,-1),45)),**k})
PRAM=dict(at=(-.18,.80),yaw=-90); GN=V((-.35,.80,.92))
RIDE=hands(R=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58),L=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58))
mL=lambda **k:P((-1.75,.45),88,1.4,**{'hands':RIDE,'z':.22,**k})
CM=Cam((-1.85,-1.75,1.58),(1.2,.05,1.30),29,'b'); CL=Cam((-.10,-.55,1.66),(-1.75,.45,1.62),35,'l',5.)
# ---------------------------------------------------------------- 5 Nana
B5,K5,N5=V((.42,1.0,1.6)),V((.80,1.72,1.5)),V((-.85,1.3,1.05)); nS=lambda tau,**k:dict(at=(4.9,1.25),yaw=0,who='m',tau=tau,**k)
CATCH=V((-.50,1.22,1.02)); nBx=dict(at=(0,.43,-.52))
nN=lambda **k:P((-.92,1.30),88,1.4,**{'hands':hands(R=H([.28,.05,-.30],(.1,.3,-1),(-1,0,0),40),L=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45)),**k})
CNb=Cam((-1.15,-.42,1.46),(1.25,1.05,1.26),30,'b'); CN=Cam((.05,.42,1.22),(-.95,1.32,1.08),36,'n',5.)
BOW=lambda t0:(lambda t:(2+50*S((t-t0)/.55),0))
SHOTS=[
 dict(id='S01',set='den',s=4.8,board=[3.],name='A business meeting',size='Wide, creeping in',vo=[('b1',1.0)],time='5:00 AM',title=1,what='The hideout, before dawn. The boss, very grave: "Gentlemen. Today... we smuggle."',
  b=dB(look=eye(V((0,2,1.5)))),k=dK(look=eye(bE)),d=dD(look=eye(bE)),g=dG(look=eye(bE)),case=dict(pos=(0,-.42,.905),rot=0),cam=Cam([[0,(-1.55,3.1,1.75)],[4.8,(-1.2,2.0,1.62)]],[[0,(.05,-1,1.35)],[4.8,(.05,-1,1.32)]],29,(0,-1.1,1.5),5.6)),
 dict(id='S02',set='den',s=2.9,board=[2.2],name='The goods',size='Medium',vo=[('b2',1.75)],what='He opens a steel briefcase. It is lined with foam. "Bread."',
  b=dB(look=to(CAS,(0,1,1.6),1.45),lean=lambda t:(12-7*S((t-1.4)/.5),0),hands=hands(R=H([.19,.52,-.36],(-.2,1,-.2),(0,0,-1),16),L=H([.19,.52,-.36],(-.2,1,-.2),(0,0,-1),16))),case=dict(pos=(0,-.42,.905),rot=0,open=[[.35,0],[1.15,105]]),cam=Cam((.50,1.05,1.98),(.02,-.64,1.21),30,'b',7.)),
 dict(id='S03',set='den',s=3.4,board=[1.6],name='A question',size='Close-up',vo=[('k1',.3)],what='The small one, carefully: "Boss? Is bread illegal?"',k=dK(look=eye(bE)),b=dB(look=eye(CAS)),cam=Cam((.38,.05,1.60),(.80,-1.32,1.53),40,'k',4.)),
 dict(id='S04',set='den',s=4.5,board=[2.9],name='Never suspect us',size='Medium',vo=[('b3',.4)],what='"No. That is why they will never suspect us."',b=dB(look=eye(kE),blinks=[1.3,4.1]),d=dD(look=eye(bE)),k=dK(look=eye(bE)),case=dict(pos=(0,-.42,.905),rot=0,open=[[0,105]],hingefar=1),cam=Cam((-.18,.35,1.62),(.03,-1.3,1.46),33,'b',5.)),
 # ---- 7 AM
 dict(id='S05',set='border',s=3.6,board=[2.],name='The border',size='Wide',time='7:00 AM',place='THE BORDER',what='They walk up to the checkpoint with the briefcase. Behind them the other two have set up a card table.',
  b=W((-.35,-4.3),180,.3,look=eye(V((.1,3,1.5)),.5),hands=hands(R=H([.24,.04,-.50],(.0,.15,-1),(-1,0,0),62)),),k=W((.55,-4.6),180,.85,look=lambda t:(V((2.5*sin(t*2.2),2,1.5)),.6)),case=dict(hang='b'),scam=S2(.2),cam=Cam([[0,(1.05,1.0,1.25)],[3.6,(.95,1.0,1.28)]],(-.65,-3.2,1.12),29,'b')),
 dict(id='S06',set='border',s=2.3,board=[1.1],name='Anything to declare?',size='Medium',vo=[('o1',.3)],what='A tired border officer. "Anything to declare?"',o=bO(look=eye(B2)),cam=CO),
 dict(id='S07',set='border',s=2.7,board=[1.0],name='No',size='Two-shot',vo=[('b4',.75)],what='The boss: "No." The small one starts to swell. Behind them, the deck and the sword come out.',b=bB(look=eye(O2),hands=CARRY),k=bK(look=eye(O2),face={'croak':[[.7,0],[2.4,1.]],'shock':[[.6,0],[1.6,1.]]},blinks=[]),case=CASE([[0,0]]),scam=S2(2.6),cam=CA),
 dict(id='S08',set='border',s=3.4,board=[2.05],name='It is bread',size='Close-up',vo=[('k2',.15)],what='"It\'s bread! It\'s bread, it\'s all bread!" Behind him, a tongue leaves with a man\'s wallet.',
  k=bK(look=eye(O2),lean=lambda t:(5+3*sin(t*13),4*sin(t*6)),face={'shock':[[0,1.1]],'croak':[[0,.9],[.15,0]]},blinks=[3.1],hands=hands(R=H([.24,.30,.02],(.2,.4,1),(0,1,0),4),L=H([.24,.30,.02],(.2,.4,1),(0,1,0),4))),b=bB(look=lambda t:(O2.lerp(K2,S((t-.5)/.3)),.8),hands=CARRY),case=CASE([[0,0]]),scam=S2(5.3),cam=Cam((.70,.32,1.60),(-.10,-1.45,1.46),32,'k',6.)),
 dict(id='S09',set='border',s=3.2,board=[1.9],name='Just bread',size='Over the shoulder',vo=[('o2',.9)],what='The officer looks into the briefcase for some time. "This is... just bread."',o=bO(look=to((-.2,-.5,1.05),B2,2.1),lean=lambda t:(9-6*S((t-2.)/.4),0)),b=bB(look=eye(O2),hands=CARRY),case=CASE([[0,80],[.35,100]]),cam=Cam((-1.10,-.95,1.72),(.05,-.10,1.24),27,'o',6.)),
 dict(id='S10',set='border',s=2.6,board=[1.6],name='We will go quietly',size='Two-shot',vo=[('b5',.4)],what='"We will go quietly." Both hold out their wrists.',b=bB(look=eye(O2),blinks=[2.1],hands=hands(R=H([[.3,[.17,.33,-.31]],[1.0,[.05,.44,-.13]]],(-.1,1,.1),(0,0,1),18),L=H([[.3,[.17,.33,-.31]],[1.0,[.05,.44,-.13]]],(-.1,1,.1),(0,0,1),18))),k=bK(look=eye(O2),hands=hands(R=H([[.7,[.17,.25,-.3]],[1.3,[.05,.44,-.10]]],(-.1,1,.1),(0,0,1),18),L=H([[.7,[.17,.25,-.3]],[1.3,[.05,.44,-.10]]],(-.1,1,.1),(0,0,1),18)),face={'frown':[[0,.8]]}),scam=S2(8.5),cam=CA),
 dict(id='S11',set='border',s=2.4,board=[1.2],name='Bread is legal',size='Medium',vo=[('o3',.25)],what='"Bread\'s legal. Go ahead."',o=bO(look=eye(B2),blinks=[1.0]),cam=CO),
 dict(id='S12',set='border',s=1.9,board=[1.0],name='To prison?',size='Close-up',vo=[('b6',.6)],what='A long pause. "To prison?"',b=bB(look=eye(O2),blinks=[.35]),k=bK(look=eye(B2),face={'frown':[[0,.7]]}),scam=S2(10.4),cam=Cam((.10,.28,1.62),(-.42,-1.3,1.50),34,'b',6.)),
 dict(id='S13',set='border',s=1.5,board=[.7],name='To the city',size='Medium',vo=[('o4',.3)],what='"To the city."',o=bO(look=eye(B2),blinks=[1.2]),cam=CO),
 dict(id='S14',set='border',s=2.9,board=[1.7],name='Very polite',size='Two-shot',price=('ONE LOAF OF BREAD','$3','$900',.5),what='They bow. Store price 3 dollars, smuggled price 900. The victim checks every pocket.',b=bB(look=lambda t:(O2.lerp(V((-.2,-.2,.3)),S((t-.3)/.5)),.6),lean=BOW(.3),hands=SIDE()),k=bK(look=lambda t:(O2.lerp(V((.5,-.2,.3)),S((t-.5)/.5)),.6),lean=BOW(.5),hands=SIDE()),scam=S2(11.4),cam=CA),
 # ---- 10 AM
 dict(id='S15',set='banana',s=3.0,board=[1.8],name='The street',size='Wide',time='10:00 AM',place='DOWNTOWN',what='Two frogs stand very casually outside a fruit shop. Bananas: 25 cents. A police officer is looking at them.',b=sB(look=eye(V((-.6,-1.5,2.4))),hands=PH,stuffed=1),k=sK(at=(1.75,1.30),look=lambda t:(V((-1,-2+3*sin(t*1.5),1.9)),.7),stuffed=2),phone='b',c=sC(look=eye(B3)),scam=S3(1.2),cam=Cam((-1.35,-3.0,1.62),(1.35,1.4,1.42),28,'b',8.)),
 dict(id='S16',set='banana',s=2.3,board=[1.2],name='Is that a banana?',size='Medium',vo=[('c1',.25)],what='"Sir? Is that a banana?"',c=sC(look=eye(B3)),cam=CC),
 dict(id='S17',set='banana',s=2.5,board=[1.1],name='On the phone',size='Two-shot',vo=[('b7',.75)],what='He is holding it to his ear. "I am on the phone." The sword comes down behind him.',b=sB(look=lambda t:(V((-1,-1.2,2.3)).lerp(C3,S((t-.35)/.25)),.8),hands=PH,stuffed=1,blinks=[2.2]),k=sK(look=eye(C3),stuffed=2),phone='b',scam=S3(3.9),cam=CS),
 dict(id='S18',set='banana',s=2.6,board=[1.2],name='Fourteen more',size='Medium',vo=[('c2',.2)],what='"You got fourteen more in your jacket."',c=sC(look=to(B3,(.45,1.0,1.3),.5)),cam=CC),
 dict(id='S19',set='banana',s=2.8,board=[1.55],name='Also phones',size='Close-up',vo=[('k3',.6)],what='The small one, stuffed with bananas: "Those are also phones." Another wallet goes.',k=sK(at=(.36,1.66),look=eye(C3),stuffed=2,face={'shock':[[0,.5]]},blinks=[.4,2.5]),b=sB(look=eye(K3),hands=PH,stuffed=1),phone='b',scam=S3(5.9),cam=Cam((-.62,.30,1.62),(1.35,1.62,1.45),30,'k',6.)),
 dict(id='S20',set='banana',s=2.5,board=[1.3],name='Bananas are legal',size='Medium',vo=[('c3',.2)],what='"Baby, bananas are legal."',c=sC(look=eye(B3),face={'smile':[[0,0],[1.4,.6]]},lean=lambda t:(3,0)),cam=CC),
 dict(id='S21',set='banana',s=2.9,board=[1.6],name='For your silence',size='Two-shot',vo=[('b8',.25)],what='He offers a fat envelope. "Please. For your silence."',b=sB(look=eye(C3),stuffed=1,hands=hands(R=H([[.2,[.20,.20,-.35]],[.9,[.06,.50,-.10]]],(-.1,1,.05),(-1,0,.2),30),L=H([.24,.02,-.52],(0,.12,-1),(-1,.1,0),26))),k=sK(look=eye(C3),stuffed=2),env='b',scam=S3(8.3),cam=CS),
 dict(id='S22',set='banana',s=2.9,board=[1.5],name='You do not have to pay me',size='Medium',vo=[('c4',.2)],what='"Sir, you do not have to pay me."',c=sC(look=to((.1,1.1,1.3),B3,.6),hands=hands(R=H([[.2,[.2,.10,-.36]],[.7,[.17,.34,-.04]]],(.1,.3,1),(0,1,0),4),L=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45))),cam=CC),
 dict(id='S23',set='banana',s=2.9,board=[1.6],name='It is in the budget',size='Two-shot',vo=[('b9',.35)],price=('FIFTEEN BANANAS','$3.75','$2,400',1.1),what='"It is in the budget." Fruit shop price $3.75, smuggled price $2,400.',b=sB(look=eye(C3),stuffed=1,blinks=[1.7],hands=hands(R=H([.06,.50,-.10],(-.1,1,.05),(-1,0,.2),30),L=H([.24,.02,-.52],(0,.12,-1),(-1,.1,0),26))),k=sK(look=to(B3,C3,1.5),stuffed=2),env='b',scam=S3(11.),cam=CS),
 # ---- 11:30
 dict(id='S24',set='lamp',s=2.7,board=[1.6],name='The guard',size='Wide',vo=[('u1',1.0)],time='11:30 AM',place='THE MALL',what='Two frogs and a floor lamp in a hat and tie. "Is that a lamp?"',b=P((.35,-.45),-90,0.,look=eye(V((-1.6,.2,1.65)))),k=P((.45,1.0),-90,3.,look=eye(V((-1.6,.2,1.65))),hands=FOLD),cousin=dict(at=(.35,.25)),u=P((-1.75,.25),90,1.4,look=eye(V((.3,.25,1.4))),hands=BELT),scam=S4(4.3,'w'),cam=Cam((-2.6,-1.55,1.62),(1.4,.05,1.22),27,'b',8.)),
 dict(id='S25',set='lamp',s=2.7,board=[2.2],name='Our cousin',size='Group',vo=[('b10',.35)],what='"This is our cousin." The lamp switches itself on.',b=P((.35,-.45),-90,0.,look=lambda t:(V((-1.6,.2,1.65)).lerp(V((.3,.25,1.5)),S((t-2.)/.2)),.8),hands=hands(R=H([.24,.02,-.52],(0,.12,-1),(-1,.1,0),26),L=H([[.2,[.24,.02,-.52]],[.8,[.40,.16,-.06]]],(1,.15,.1),(0,.2,1),6))),k=P((.45,1.0),-90,3.,look=lambda t:(V((-1.6,.2,1.65)).lerp(V((.3,.25,1.5)),S((t-2.05)/.2)),.8),hands=FOLD),cousin=dict(at=(.35,.25),on=1.85),scam=S4(6.4,'w'),cam=Cam((-1.75,-.95,1.60),(1.2,.18,1.36),29,'b',7.)),
 dict(id='S26',set='lamp',s=2.6,board=[1.7],name='Okay',size='Medium',vo=[('u2',.9)],price=('ONE LAMP','$12','$1,800',.3),what='The guard thinks about it. "Okay." Lamp shop price 12 dollars, smuggled price 1,800.',u=P((-1.75,.25),90,1.4,look=eye(V((.35,.1,1.5))),hands=BELT,blinks=[.6,2.3]),cam=Cam((-.35,-.75,1.60),(-1.75,.27,1.52),36,'u',5.)),
 # ---- 1 PM
 dict(id='S27',set='gnome',s=3.5,board=[2.2],name='Halt!',size='Wide',vo=[('l1',1.1)],time='1:00 PM',place='STILL THE MALL',what='A pram. A mall cop rolls in on his scooter. "Halt! What\'s in the stroller?"',b=mB(look=to((-3,.4,1.6),L4,.5)),k=mK(look=to((-.3,.8,1.),L4,.8)),pram=PRAM,l=mL(look=eye(B4),ride=[[0,-3.2],[1.25,0.]]),scooter='l',scam=S4(1.6),cam=Cam((-3.0,-2.75,1.60),(.55,.35,1.12),27,'b',8.)),
 dict(id='S28',set='gnome',s=1.9,board=[1.2],name='A baby',size='Two-shot',vo=[('b11',.7)],what='A pause. "A baby."',b=mB(look=eye(L4),blinks=[.35]),k=mK(look=eye(L4)),pram=PRAM,scam=S4(4.1),cam=CM),
 dict(id='S29',set='gnome',s=1.9,board=[1.],name='The baby',size='Insert',what='It is a garden gnome, tucked in.',pram=PRAM,k=mK(look=eye(GN)),cam=Cam([[0,(-1.32,.62,1.28)],[1.9,(-1.22,.64,1.25)]],(-.25,.80,.90),36,(-.35,.8,.9),5.)),
 dict(id='S30',set='gnome',s=2.8,board=[1.5],name='That is a garden gnome',size='Medium',vo=[('l2',.45)],what='"That is a garden gnome."',l=mL(look=to(GN,B4,1.6),lean=lambda t:(8-6*S((t-1.5)/.4),0),blinks=[.4,2.5]),scooter='l',cam=CL),
 dict(id='S31',set='gnome',s=2.5,board=[1.3],name='Big for his age',size='Close-up',vo=[('k4',.5)],what='"He\'s big for his age." A tongue crosses the food court.',k=mK(look=eye(L4),face={'smile':[[0,.7]],'shock':[[0,.5]]},blinks=[2.2]),b=mB(look=eye(K4)),pram=PRAM,scam=S4(6.2),cam=Cam((-1.30,-.60,1.58),(1.5,.55,1.40),30,'k',6.)),
 dict(id='S32',set='gnome',s=2.7,board=[1.2],name='Right there',size='Medium',vo=[('l3',.25)],what='"We sell those right there. Four dollars."',l=mL(look=to(B4,(1.5,3.5,1.5),.35),hands=hands(R=H([.24,.33,-.24],(-.1,1,-.1),(0,0,-1),58),L=H([[.2,[.24,.33,-.24]],[.7,[.42,.36,.10]]],(.75,.65,.05),(0,0,-1),4))),scooter='l',cam=CL),
 dict(id='S33',set='gnome',s=1.7,board=[.8],name='Garden World',size='Insert',what='A wall of identical gnomes. 4 dollars.',cam=Cam((1.55,.55,1.62),(2.35,3.7,1.62),30,(2.4,3.6,1.5),8.)),
 dict(id='S34',set='gnome',s=3.4,board=[2.2],name='Six hundred',size='Two-shot',vo=[('b12',1.0)],what='He looks at the shop for a long time. "We paid six hundred."',b=mB(look=to((2.2,3.5,1.5),L4,.85),blinks=[.6,3.],face={'frown':[[.5,0],[1.2,.9]]}),k=mK(look=eye(V((2.2,3.5,1.5))),face={'frown':[[0,.8]]}),pram=PRAM,scam=S4(8.4),cam=CM),
 dict(id='S35',set='gnome',s=2.4,board=[1.1],name='Ouch',size='Medium',vo=[('l4',.4)],price=('ONE GARDEN GNOME','$4','$600',.6),what='"Ouch."',l=mL(look=eye(B4),face={'wince':[[.4,0],[.8,.7],[2.2,.5]]}),scooter='l',cam=CL),
 # ---- 4 PM
 dict(id='S36',set='milk',s=3.2,board=[1.9],name='Grandma',size='Wide',vo=[('n1',1.2)],time='4:00 PM',place='DOWNTOWN, AGAIN',what='A very small grandma is standing in their way. "What\'s in the box?"',b=sB(look=eye(N5),hands=BOX(-.42,.38)),k=sK(at=(1.55,1.75),look=eye(N5)),cooler=dict(who='b',**nBx),n=nN(look=eye(B5),face={'fierce':[[0,.4]]}),purse=1,scam=nS(.6),cam=Cam((-1.35,-2.9,1.45),(1.25,1.4,1.22),28,'b',8.)),
 dict(id='S37',set='milk',s=2.2,board=[1.1],name='Nothing',size='Two-shot',vo=[('b13',.6)],what='The box says DO NOT OPEN. "Nothing, ma\'am."',b=sB(look=eye(N5),hands=BOX(-.42,.38)),k=sK(look=eye(N5),face={'croak':[[.5,0],[1.8,.8]]}),cooler=dict(who='b',**nBx),scam=nS(4.0),cam=CNb),
 dict(id='S38',set='milk',s=1.6,board=[.7],name='Open it',size='Close-up',vo=[('n2',.4)],what='"Open it."',n=nN(look=eye(B5),face={'fierce':[[0,.6]]},blinks=[1.4]),purse=1,cam=CN),
 dict(id='S39',set='milk',s=2.7,board=[1.7],name='That is milk',size='Insert',vo=[('n3',1.1)],what='The lid opens. One carton of milk. "That\'s milk."',b=sB(look=eye(V((-.1,1.1,.9))),hands=BOX(-.42,.38)),n=nN(look=to((.0,1.05,.95),B5,1.1)),cooler=dict(who='b',open=[[.1,0],[.7,100]],**nBx),purse=1,cam=Cam((-.62,.25,1.62),(-.12,1.12,.98),30,(-.05,1.05,.95),7.)),
 dict(id='S40',set='milk',s=1.9,board=[1.],name='Yes ma\'am',size='Close-up',vo=[('k5',.35)],what='"Yes, ma\'am." In the background, the same man falls for it again.',k=sK(at=(.36,1.66),look=lambda t:(N5.lerp(V((0,1.4,.5)),S((t-.2)/.4)),.8),face={'frown':[[0,1.]]}),b=sB(look=eye(N5),hands=BOX(-.42,.38)),cooler=dict(who='b',open=[[0,100]],**nBx),scam=nS(6.4),cam=Cam((-.62,.30,1.50),(1.35,1.62,1.36),30,'k',6.)),
 dict(id='S41',set='milk',s=2.1,board=[1.],name='It is warm',size='Close-up',vo=[('n4',.45)],what='She holds the carton. "It\'s warm."',n=nN(look=to((-.6,1.25,.95),B5,.9),face={'disgust':[[0,.3],[.9,.7]]},hands=hands(R=H([.10,.36,-.06],(-.35,1,.1),(-1,0,0),42),L=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45))),milkhand=1,cam=CN),
 dict(id='S42',set='milk',s=4.3,board=[1.7,3.35],name='The apology',size='Wide, from the side',vo=[('b14',.25)],what='"We are very ashamed, ma\'am." They bow. A tongue flies over them towards her purse. She catches it.',
  b=sB(at=(.42,1.05),yaw=-90,look=lambda t:(N5.lerp(V((-.4,1,.1)),S((t-1.0)/.5)),.6),lean=BOW(1.0)),k=sK(at=(1.15,1.45),yaw=-90,look=lambda t:(N5.lerp(V((.3,1.4,.1)),S((t-1.15)/.5)),.6),lean=BOW(1.15),hands=SIDE()),d=P((2.55,1.25),-90,1.,look=lambda t:(V((-.8,1.25,1.0)),.8),lean=lambda t:(4+10*S((t-2.4)/.3),0),hands=FOLD,face={'gape':[[2.45,0],[2.6,.55]]}),
  n=nN(at=(-1.02,1.25),look=eye(B5),face={'fierce':[[0,.4]]},hands=hands(R=H([[2.72,(-.92,1.02,.62)],[2.86,tuple(CATCH+V((-.05,0,-.02)))]],(.2,1,.2),(-1,.1,0),[[2.8,10],[2.9,62]],world=True),L=H([.24,.05,-.30],(.1,.3,-1),(-1,0,0),40))),purse='L',cooler=dict(pos=(-.32,.62,0),rot=-90),tongue=dict(t=[2.55,2.90,99,99]),cam=Cam((.62,-3.15,1.32),(.72,1.3,1.05),30,(.4,1.2,1.2),8.)),
 dict(id='S43',set='milk',s=2.2,board=[1.1],name='Young man',size='Close-up',vo=[('n5',.45)],what='She does not even look at it. "Young man."',n=nN(at=(-1.02,1.25),look=eye(V((1.6,1.2,1.7))),face={'fierce':[[0,1.]]},hands=hands(R=H(tuple(CATCH+V((-.05,0,-.02))),(.2,1,.2),(-1,.1,0),62,world=True),L=H([.24,.05,-.30],(.1,.3,-1),(-1,0,0),40))),purse='L',tongue=dict(t=[-9,-8,99,99],src=(2.3,1.25,1.62)),cam=Cam((.10,.42,1.20),(-.90,1.25,1.08),34,'n',5.)),
 dict(id='S44',set='milk',s=2.5,board=[1.1],name='Thorry',size='Close-up',vo=[('d6',.45)],what='The dealer, at the other end of it: "Thorry, ma\'am."',d=P((2.55,1.25),-90,1.,look=eye(V((-.8,1.25,1.1))),hands=FOLD,face={'shock':[[0,.7]],'frown':[[0,.8]],'gape':[[0,.25]]},blinks=[2.]),tongue=dict(t=[-9,-8,99,99],end=tuple(CATCH)),cam=Cam((1.15,.30,1.62),(2.5,1.22,1.55),38,'d',5.)),
 dict(id='S45',set='milk',s=1.9,board=[1.3],name='She lets go',size='Close-up',price=('ONE CARTON OF MILK','$3','$3,300',.35),what='Snap. Corner store price 3 dollars, smuggled price 3,300.',d=P((2.55,1.25),-90,1.,look=eye(V((-.8,1.25,1.1))),lean=lambda t:(3-13*S((t-.42)/.10)*(1-S((t-.6)/.7)),0),hands=FOLD,face={'shock':[[0,.7],[.45,1.1],[1.2,.1]],'gape':[[0,.25],[.45,.3],[.52,0]]},blinks=[.62]),tongue=dict(t=[-9,-8,.30,.46],end=tuple(CATCH)),cam=Cam((1.15,.30,1.62),(2.5,1.22,1.55),38,'d',5.)),
 # ---- 9 PM
 dict(id='S46',set='den',s=3.6,board=[2.],name='The books',size='Wide',vo=[('b15',.2)],time='9:00 PM',goods=1,what='Home. Bread, bananas, a gnome and warm milk on the table. "Today, we made two dollars."',b=dB(look=lambda t:(V((.1,-.3,1.)).lerp(V((0,1.6,1.5)),S((t-1.1)/.4)),.8)),k=dK(look=eye(bE)),d=dD(look=eye(bE)),g=dG(look=eye(bE)),cam=Cam((-.55,1.75,1.66),(-.06,-1.1,1.24),30,'b',7.)),
 dict(id='S47',set='den',s=3.4,board=[2.],name='Nine thousand',size='Close-up',vo=[('b16',.35)],goods=1,what='"And we spent... nine thousand."',b=dB(look=lambda t:(V((.1,-.3,1.)).lerp(kE,S((t-1.4)/.4)),.8),face={'frown':[[0,.5]]},blinks=[1.1,3.1]),cam=Cam((.16,.10,1.60),(0,-1.3,1.50),36,'b',4.5)),
 dict(id='S48',set='den',s=2.6,board=[1.3],name='What about these?',size='Medium',vo=[('d7',.25)],goods=1,what='The dealer raises a hand. "Boss? What about these?"',d=dD(look=eye(bE),hands=hands(R=H([-.05,.30,-.22],(-.95,.2,-.08),(0,-1,.1),16),L=H([[.0,[.1,.25,-.25]],[.45,[.17,.30,.06]]],(-.05,.2,1),(0,1,0),6))),b=dB(look=eye(dE)),g=dG(look=eye(dE)),cam=Cam((-.42,.22,1.62),(-.70,-1.35,1.48),32,'d',5.)),
 dict(id='S49',set='den',s=3.6,board=[.9,2.6],name='These',size='Medium wide',goods=1,pour=.55,what='He opens his mouth. Every wallet in the city falls out.',d=dD(look=eye(PILE+V((0,.1,0))),lean=lambda t:(5+15*S(t/.4),0),face={'gape':[[.2,0],[.5,1.],[2.9,1.],[3.2,.0]],'croak':[[0,1.],[.5,1.],[2.8,0]]},blinks=[.35,3.1]),b=dB(look=eye(PILE)),g=dG(look=eye(PILE)),cam=Cam((-.05,1.05,1.55),(-.55,-1.0,1.24),30,'d',7.)),
 dict(id='S50',set='den',s=2.6,board=[1.2],name='Silence',size='Group',goods=1,pour=-9,what='Nobody says anything. The small one blinks. Left. Then right.',b=dB(look=eye(PILE),blinks=[]),k=dK(look=eye(PILE),blinks=[],face={'blinkL':[[1.0,0],[1.1,1],[1.24,0]],'blinkR':[[1.4,0],[1.5,1],[1.64,0]]}),d=dD(look=eye(bE)),g=dG(look=eye(PILE)),cam=Cam((-.55,1.75,1.66),(-.06,-1.1,1.24),30,'b',7.)),
 dict(id='S51',set='den',s=3.3,board=[1.8],name='That is illegal',size='Close-up',vo=[('b17',.45)],goods=1,pour=-9,what='The boss is appalled. "Put those away. That is illegal."',b=dB(look=to(PILE,dE,.45),face={'frown':[[0,.9]],'slit':[[.4,0],[.7,.5]]},blinks=[3.]),cam=Cam((-.22,.12,1.60),(-.02,-1.3,1.48),35,'b',4.5)),
 dict(id='S52',set='den',s=1.8,board=[.95],name='Ribbit',size='Extreme close-up',vo=[('g2',.6)],what='The big one agrees. "Ribbit."',g=dG(look=eye(bE),face={'croak':[[.3,0],[.58,.8],[1.3,0]]}),cam=Cam((-1.05,-.02,1.60),(-1.62,-1.12,1.57),46,'g',4.)),
 dict(id='S53',set='milk',s=4.4,board=[2.2],name='Lost property',size='Group',vo=[('o5',1.0)],time='MEANWHILE',what='The border officer, the cop, the guard and the mall cop, all patting their pockets. "Anybody seen my wallet?"',
  o=P((-1.20,1.2),0,0.,look=lambda t:(V((-.5,.2,.7)).lerp(V((0,1.1,1.6)),S((t-.9)/.3)),.7),hands=PAT(9,0)),c=P((-.40,1.32),2,1.,look=lambda t:(V((-.6,.2,.8)).lerp(V((-1.2,1.1,1.6)),S((t-2.4)/.3)),.7),hands=PAT(8,1.3)),u=P((.40,1.25),-2,2.,look=lambda t:(V((.5,.2,.7)),.7),hands=PAT(7,2.2),blinks=[1.4]),l=P((1.22,1.2),-4,3.,look=lambda t:(V((1.1,.2,.7)).lerp(V((.4,1.1,1.6)),S((t-2.7)/.3)),.7),hands=PAT(10,3.1)),cam=Cam((0,-2.35,1.50),(.02,1.2,1.26),31,'c',8.)),
]
for x in SHOTS: x.pop('sK',None)
START={}; _t=0
for x in SHOTS: START[x['id']]=_t; _t+=round(x['s']*24)/24     # whole pictures, so sound and picture stay together
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL,sum(round(x['s']*24) for x in SHOTS))
