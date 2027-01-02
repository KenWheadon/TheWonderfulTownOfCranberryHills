"""DRY CLEAN ONLY. Pig Man tries to buy one tracksuit at Tracksuit Suits. The shop's back wall is at +Y; people face the camera at -Y (yaw 0). Seconds, metres, degrees."""
from shotkit import *
import dco, trk
from dco import heldsuit,twenty,snackbag,cheeto,drop,puddle
S=Film('track'); D2=math.radians
osc=lambda t,f,a=1.,p=0.:a*sin(t*f+p)
def claw(q,d=(0,-1,.2),open=.1,**k): return dict(q=q,d=d,open=open,**k)
def X(M,p): return M@V(p)
# ---- where everybody stands
CX,EX,PX,GX=(-.95,.50),(.22,1.05),(1.22,.05),(1.02,1.76)
def crab(t,**k): return {**dict(x=CX[0],y=CX[1],yaw=42,s=1.5,crouch=.05*abs(sin(t*6)),pitch=-3,lid=.15,brow=.3,look=(1.2,0,1.5),l=claw((.55,-.5,.60+.03*sin(t*6)),(.0,-.5,.9),.3),r=claw((-.55,-.5,.60+.03*sin(t*6+1)),(0,-.5,.9),.3)),**k}
def eel(t,E,**k): return {**dict(put=(*EX,20),lid=.44,yaw=16+osc(t,1.2,2)),**k}
def PIG(at=PX,yaw=-50,**k): return P(at,yaw,**{**dict(wear='overalls',mud=1,look=at_(-.6,.6,1.45,w=.6)),**k})
def WET(at=PX,yaw=-50,**k): return PIG(at,yaw,**{**dict(wear='trunks',mud=0,hands=hands(L=H([.27,.12,-.42],(.2,.2,-1),(-1,0,0),8),R=H([.27,.12,-.42],(.2,.2,-1),(-1,0,0),8))),**k})
def CLOWN(at,yaw,**k): return P(at,yaw,**{**dict(dust=0.,hands=hands(L=BAGH,R=H([.20,.22,-.30],(0,1,-.3),(-1,0,0),25)),face=dict(smile=con(.25))),**k})
def GRAN(at=GX,yaw=168,**k): return P(at,yaw,**k)
BAGH=H([.10,.27,-.16],(-.2,1,.1),(-.3,0,1),40)
def bagprop(who='k'): return dict(make=snackbag,M=lambda t,A,C,E:(lambda g:Tr(g.translation+V((0,0,-.02)))@R_(A[who].yaw,'Z')@Matrix.Scale(.62,4))(A[who].grip('Left',t)))
def eats(t0,*wipes):
    """hand from the bag to the mouth, and then down the front"""
    k=[(0,(.10,.27,-.05)),(t0-.25,(.10,.27,-.05)),(t0,(.015,.235,.245)),(t0+.28,(.015,.235,.245))]
    for a in wipes: k+=[(a,(.06,.20,-.02)),(a+.28,(.07,.20,-.24)),(a+.50,(.16,.19,-.06)),(a+.78,(.15,.19,-.26))]
    def f(t):
        for (a,p),(b,q) in zip(k,k[1:]):
            if a<=t<b: u=smooth((t-a)/(b-a)); return [x+(y-x)*u for x,y in zip(p,q)]
        return list(k[-1][1]) if t>=k[-1][0] else list(k[0][1])
    up=lambda t:f(t)[2]>.05
    return hands(L=BAGH,R=H(f,lambda t:(-.5,.1,.9) if up(t) else (-.35,.25,-.85) if t>t0+.4 else (-.2,.5,-.7),lambda t:(-.2,-1,-.1) if up(t) else (0,-1,0),lambda t:34 if t<t0+.4 else 8))
stiff=dict(plant=False,floor=False,curl=(14,14),legs=lambda t:{s:(2+osc(t,1.9,1.5,i),3,6,42) for i,s in enumerate(('Left','Right'))},hands=hands(L=H([.37,.02,-.52],(.12,0,-1),(-1,0,0),14),R=H([.37,.02,-.52],(.12,0,-1),(-1,0,0),14)),lean=lambda t:(0,0))
def HANG(path,**k): return P((0,0),0,**{**stiff,**dict(wear='overalls',path=path,z=.26,flat=.66,wide=1.04,hook=.90,bag=dict(H=1.62)),**k})
RAIL=(.64,2.10); SLOT=[(.33,.95)]
def RAILED(**k): return P(RAIL,0,**{**stiff,**dict(wear='track',z=.24,flat=.80,hook=.080,hookk=dict(at=(-.15,.15),r=.042,w=.0085,turn=.7),look=at_(.9,-1.5,1.45,w=.35)),**k})
TAG=dict(off=(.10,-.165,-.15)); IN=dict(slot=SLOT)
# ---------------------------------------------------------------- the errand
W1=lambda t:(1.95-.62*min(t,1.55)/1.55,-1.30+1.22*min(t,1.55)/1.55,-28)
S('One customer',2.7,'Wide, straight','Pig Man walks in, in muddy boots. Granny is feeling a sleeve. Cheeto Clown is trying on a white tracksuit.',say='SOUND: a shop bell. Boots.',
  crab=lambda t:crab(t,look=(1.7,-.8,1.4)),eel=eel,p=PIG((1.66,-2.12),-169,clip='07_01',t0=.10,time=[[0,.05],[1.45,1.45],[2.1,1.72],[9,1.95]],travel=(.2,1.2),plant=False,lean=lambda t:(0,0),look=lambda t:(V((-.6,.8,1.5)),.7*ramp(t,1.2,.5)),feet=(.42,.01)),k=CLOWN((-2.0,.55),28,dust=.08),g=GRAN(hands=hands(R=H([.20,.42,.02],(0,1,0),(-1,0,0),35))),props=[bagprop()],prints=[(1.70,-1.75,-168),(1.47,-1.40,-168),(1.52,-.75,-168),(1.29,-.45,-168)],
  cam=dict(at=[[0,(.25,-3.15,1.42)],[2.7,(.20,-2.95,1.42)]],look=(.0,.6,1.12),lens=22,fstop=9,focus=(.4,.4,1.2)),board=[2.2])
S('One tracksuit',1.9,'Close on Pig Man','He knows exactly what he wants.',say='PIG MAN: One tracksuit, please.',vo=[('p1',.12)],
  p=PIG(face=dict(smile=con(.45)),look=at_(-.4,-.2,1.5,w=.8)),cam=dict(at=(.42,-1.15,1.52),look=(1.17,.02,1.52),lens=34,fstop=3.5,focus=(1.15,-.02,1.5)),board=[.8])
def c3(t): u=ramp(t,.05,.3); return crab(t,yaw=18,x=-.60,y=.25,crouch=.10*abs(sin(t*9)),pitch=-4+osc(t,10,1.5),l=claw((.44,-.62,.66+.30*u+.02*sin(t*12)),(.1,-.4,1),.12),r=claw((-.58,-.46,.62+.25*u+.03*sin(t*11)),(-.35,-.35,1),.7),lid=.05,brow=.4,look=(.3,-2.4,1.4))
S('We love tracksuits',2.0,'Low, on the Crab','The Tracksuit Crab throws up a claw with one blue tracksuit in it.',say='TRACKSUIT CRAB: We LOVE tracksuits!',vo=[('c1',.15)],
  crab=c3,props=[dict(make=lambda:heldsuit('blue'),M=lambda t,A,C,E:Tr(V(C.grip('l').tolist())+V((.02,-.06,.02)))@R_(.35+.10*sin(t*7),'Z')@R_(.09*sin(t*9),'Y'))],cam=dict(at=[[0,(-.10,-2.1,1.0)],[2,(-.08,-1.95,1.0)]],look=(-.20,.2,1.12),lens=23,roll=con(-3),fstop=7,focus=(-.4,-.4,1.1)),board=[1.])
# ---------------------------------------------------------------- the rule
def c4(t): return crab(t,x=-1.05,y=.30,yaw=58,l=claw((.34,-.74,.74),(.1,-.5,1),.12),look=(1.2,0,1.5))
def e4(t,E): u=ramp(t,.55,.55); return dict(put=(.16,.92,38),body=dict(lean=8*u),lid=.44,head=(.04+.68*u,.27-.10*u,-.02*u),pitch=4*u,yaw=(1-u)*10+18*u)
S('Dry clean only',3.0,'The three of them, medium','Pig Man reaches for the tracksuit. Dry Eye Eel puts his head in between, on all of his neck.',say='DRY EYE EEL: Dry clean only.',vo=[('e1',1.10)],
  crab=c4,eel=e4,p=PIG(hands=hands(R=H(lambda t:[.10,.24+.24*ramp(t,.1,.4)-.16*ramp(t,.75,.3),-.02+.05*ramp(t,.1,.4)],(0,1,.1),(1,0,0),10))),
  props=[dict(make=lambda:heldsuit('blue'),M=lambda t,A,C,E:Tr(V(C.grip('l').tolist())+V((.02,-.05,.02)))@R_(.9,'Z')@R_(.05*sin(t*4),'Y'))],cam=dict(at=(.32,-2.20,1.46),look=(.34,.5,1.28),lens=26,fstop=7,focus=(.6,.2,1.4)),board=[1.9])
S("I won't wash it",1.9,'Close on Pig Man','He has thought of everything.',say="PIG MAN: Fine. I won't wash it.",vo=[('p2',.1)],
  p=PIG(look=at_(.55,-.1,1.62,w=.9),face=dict(smile=con(.3))),cam=dict(at=(.38,-1.10,1.55),look=(1.16,.02,1.48),lens=36,fstop=3.5,focus=(1.15,-.02,1.5)),board=[.9])
S('You',2.3,'Close on Dry Eye Eel','He does not blink.',say='DRY EYE EEL: Not it. You.',vo=[('e2',.15)],
  eel=lambda t,E:dict(put=(.62,1.02,-8),body=dict(lean=8),lid=.44+.10*ramp(t,1.1,.2),head=(.72,.14+.02*ramp(t,1.1,.3),-.10),pitch=6,yaw=34+20*ramp(t,1.0,.3)+osc(t,1.1,1.5)),cam=dict(at=(1.10,-1.05,1.66),look=(.62,.30,1.60),lens=36,fstop=3.5,focus=(.62,.15,1.6)),board=[1.4])
S('The sign',1.6,'Insert, flat','It has been on the wall the whole time.',say='SOUND: one small bell.',
  cam=dict(at=[[0,(2.42,.85,1.86)],[1.6,(2.42,1.05,1.85)]],look=(2.42,2.5,1.85),lens=40,fstop=8,focus=(2.42,2.5,1.85)),board=[.8])
# ---------------------------------------------------------------- the inspection
def e8(t,E): return dict(put=(.50,.62,18),body=dict(lean=14),lid=.44,head=(.34+.03*sin(t*2),.10-.12*ramp(t,.9,.8),.0),pitch=20+22*ramp(t,.9,.7),yaw=10+osc(t,2.2,5))
S('Dry',1.9,'Two-shot, tight','Border control. His head goes over Pig Man from the collar down.',say='DRY EYE EEL: Dry.',vo=[('e3',.45)],
  eel=e8,p=PIG(look=lambda t:(V((.75,-.1,1.5-.5*ramp(t,.9,.8))),.9),hands=hands(L=H([.42,.05,-.02],(1,0,.1),(0,0,-1),4),R=H([.42,.05,-.02],(1,0,.1),(0,0,-1),4))),cam=dict(at=(.62,-1.95,1.42),look=(.92,.2,1.36),lens=32,fstop=5,focus=(.95,0,1.4)),board=[.8])
def e9(t,E): u=ramp(t,0,.5); return dict(put=(.50,.62,24),body=dict(lean=34),lid=.44,head=(.52+.02*sin(t*2),-.45-.42*u,-.04),pitch=12-8*ramp(t,.75,.35),yaw=14+osc(t,1.6,4))
S('Not clean',2.0,'On the floor','Boots. Mud. A long look.',say='DRY EYE EEL: Not clean.',vo=[('e4',.5)],
  eel=e9,p=PIG(),prints=[(1.80,-1.05,-28),(1.62,-.72,-28),(1.66,-.42,-28)],cam=dict(at=(.78,-1.75,.30),look=(.84,.1,.50),lens=30,fstop=6,focus=(.95,-.05,.4)),board=[1.])
S('The other customer',3.0,'Medium, on Cheeto Clown','Pig Man marches out. Cheeto Clown eats one Cheeto, wipes his hand on the white tracksuit, and the white tracksuit starts to go orange.',say='SOUND: crunch. Outside, a car wash starts.',
  k=CLOWN((-.42,.05),8,dust=seq([0,.05],[1.15,.06],[1.5,.17],[2.05,.19],[2.4,.34],[3,.36]),hands=eats(.45,1.15,2.05),face=dict(smile=con(.2),aa=seq([0,0],[.32,.8],[.45,.8],[.55,0],[.8,.35],[1.,0],[1.2,.3],[1.4,0],[1.6,.3],[1.8,0],[9,0]))),p=PIG((.78,.95),24,clip='07_01',t0=.15,time=1.,travel=(.2,1.2),plant=False,lean=lambda t:(0,0),look=at_(3,-4,1.3,w=.4)),props=[bagprop(),dict(make=lambda:cheeto(2),M=lambda t,A,C,E:A['k'].grip('Right',t)@Tr((0,-.03,.02))@R_(.5,'X'),t1=.52)],prints=[(1.80,-1.05,-28),(1.62,-.72,-28)],
  cam=dict(at=[[0,(-.20,-1.75,1.40)],[3,(-.25,-1.55,1.38)]],look=(-.22,.1,1.33),lens=27,fstop=4.5,focus=(-.35,-.05,1.35)),board=[1.9])
# ---------------------------------------------------------------- he comes back clean
def e11(t,E): return dict(put=(.42,.66,10),body=dict(lean=10),lid=.44,head=(.40,.22-.10*ramp(t,1.35,.35)+.08*ramp(t,2.02,.2),.02),pitch=4+38*ramp(t,1.35,.4)-32*ramp(t,2.02,.2),yaw=14+osc(t,1.1,2))
DR=(.985,-.205,1.43)
S('Not dry',3.5,'Two-shot, medium','Pig Man is back, in a shower cap, spotless, and dripping. One drop leaves his nose. Dry Eye Eel watches it all the way down.',say='DRY EYE EEL: Clean. SOUND: plink. DRY EYE EEL: Not dry.',vo=[('e5',.25),('e6',2.10)],
  eel=e11,p=WET(look=at_(.45,-.1,1.62,w=.8),face=dict(smile=seq([0,.5],[2.3,.5],[2.6,0],[9,0]),sad=seq([0,0],[2.4,0],[2.8,.6],[9,.6]))),props=[dict(make=lambda:drop(.030),M=lambda t,A,C,E:Tr((lambda n:V((n.x,n.y,max(.01,n.z-4.9*max(0,t-1.35)**2*.62))))(X(Tr((0,0,0)),A['p'].mouth(1.35)+V((-.035,-.045,.018))))),t0=1.30,t1=1.98),dict(make=lambda:puddle(.42,3),M=lambda t,A,C,E:Tr((1.20,-.02,0))@Matrix.Scale(.8+.06*t,4))],
  cam=dict(at=(.66,-2.75,1.20),look=(.80,.2,.94),lens=27,fstop=5.5,focus=(1.0,0,1.4)),board=[.8,2.6])
def e12(t,E): return dict(put=(.80,.40,-60),body=dict(lean=8),lid=.44,head=(.34,.16-.14*ramp(t,.5,.5)+.14*ramp(t,1.2,.4),-.05),pitch=22+20*ramp(t,.5,.5)-20*ramp(t,1.2,.4),yaw=-20+osc(t,1.3,3))
CK=dict(at=(-.05,.15),yaw=28)
def ORANGE(**k): return CLOWN(CK['at'],CK['yaw'],**{**dict(dust=1.,look=at_(.5,-.2,1.6,w=.6)),**k})
CHEW=seq([0,0],[.2,.35],[.4,0],[.6,.35],[.8,0],[1.,.35],[1.2,0],[1.4,.35],[1.6,0],[1.8,.3],[2.,0],[9,0])
S('Dry. Clean.',2.7,'Medium, three of them','Cheeto Clown comes up to pay. The white tracksuit is orange from top to bottom, and so is everything else. Dry Eye Eel looks him over.',say='DRY EYE EEL: Dry. Clean.',vo=[('e7',.25)],
  eel=e12,k=ORANGE(face=dict(smile=con(.4),aa=CHEW)),p=WET((1.35,.15),-60,look=at_(-.05,.1,1.3,w=.9),face=dict(shock=con(.8))),props=[bagprop()],cam=dict(at=(.45,-2.35,1.42),look=(.48,.3,1.25),lens=26,fstop=6,focus=(.3,.1,1.35)),board=[1.2])
S('Covered in cheese',1.7,'Close on Pig Man','Water runs off his shower cap.',say="PIG MAN: He's covered in cheese!",vo=[('p3',.05)],
  p=WET((1.35,.15),-60,look=at_(-.05,.1,1.45,w=.8),face=dict(shock=con(.9)),hands=hands(R=H(lambda t:[.10,.36+.07*ramp(t,.55,.12)-.05*ramp(t,.95,.2)+.06*ramp(t,1.02,.12),.02+.05*ramp(t,.55,.12)-.05*ramp(t,.95,.2)+.06*ramp(t,1.02,.12)],(-.1,1,.05),(0,0,-1),10)),drips=(.10,1.0)),cam=dict(at=(.55,-1.02,1.50),look=(1.28,.10,1.49),lens=31,fstop=3.5,focus=(1.25,.08,1.5)),board=[.7])
def e14(t,E): return dict(put=(.80,.40,-60),body=dict(lean=8),lid=.44,head=(.34-.14*ramp(t,.55,.3),.10+.06*ramp(t,.55,.3),-.02),pitch=26-22*ramp(t,.55,.3),yaw=-30+62*ramp(t,.55,.35))
S('Where?',2.1,'Medium on the two of them','Dry Eye Eel looks for the cheese. All he can see is orange. Crunch.',say='DRY EYE EEL: Where? SOUND: crunch.',vo=[('e8',.85)],
  eel=e14,k=ORANGE(hands=eats(1.55),face=dict(smile=con(.5),aa=seq([0,0],[1.35,0],[1.5,.8],[1.58,.8],[1.68,0],[1.85,.3],[2.,0],[9,0]))),props=[bagprop(),dict(make=lambda:cheeto(4),M=lambda t,A,C,E:A['k'].grip('Right',t)@Tr((0,-.03,.02))@R_(.5,'X'),t1=1.60)],cam=dict(at=(.20,-1.75,1.48),look=(.24,.3,1.40),lens=30,fstop=5,focus=(.15,.1,1.45)),board=[1.1])
S('A fair question',2.6,'Close on Pig Man','He works it out, and it does not work out.',say='PIG MAN: How do I get clean without getting wet?',vo=[('p4',.1)],
  p=WET((1.35,.15),-60,look=at_(.2,-.6,1.5,w=.8),hands=hands(L=H(lambda t:[.30,.16+.06*ramp(t,.9,.3),-.36+.26*ramp(t,.9,.3)],lambda t:(.5*ramp(t,.9,.3),.6,-1+1.2*ramp(t,.9,.3)),(0,0,1),10),R=H(lambda t:[.30,.16+.06*ramp(t,.9,.3),-.36+.26*ramp(t,.9,.3)],lambda t:(.5*ramp(t,.9,.3),.6,-1+1.2*ramp(t,.9,.3)),(0,0,1),10)),drips=(.20,1.05,1.95),face=dict(sad=con(.5))),cam=dict(at=[[0,(.62,-.98,1.50)],[2.6,(.72,-.84,1.50)]],look=(1.28,.10,1.50),lens=32,fstop=3.5,focus=(1.25,.08,1.5)),board=[1.2])
def c16(t): u=ramp(t,1.05,.22); return crab(t,x=-.30,y=.45,yaw=14-22*u,crouch=.09*abs(sin(t*9)),r=claw((-.55-.28*u,-.46+.16*u,.64+.20*u),(-.5-.5*u,-.5,.8-.6*u),.6-.5*u),l=claw((.52,-.52,.72+.03*sin(t*10)),(.2,-.4,1),.7),lid=.05,brow=.5,look=(1.3,-1.0,1.5) if t<1.0 else (-1.9,-2.,1.35))
S('Next door',2.3,'On the Crab','He is thrilled. He points at the two flaps in the wall.',say="TRACKSUIT CRAB: Dry cleaner's! Next door!",vo=[('c2',.1)],
  crab=c16,cam=dict(at=(-.55,-2.25,1.12),look=(-.72,.5,1.20),lens=23,roll=con(3),fstop=8,focus=(-.3,0,1.1)),board=[1.6])
# ---------------------------------------------------------------- pressed
PF=lambda t0,y,z,sz,sd:dict(a=(t0,V((-2.98,y,z)),sz*.62,11,sd,(.95,.96,.97)),k=dict(life=1.15))
S('Dry cleaning',2.5,'The flaps','Steam comes out round the edges. Something heavy comes down, twice. Cheeto Clown strolls out with his tracksuit.',say='SOUND: hiss. Thump. Thump.',
  k=CLOWN((-1.72,.55),43,clip='37_01',t0=.3,time=.80,travel=(.3,2.0),plant=False,lean=lambda t:(0,0),look=at_(1.5,-3,1.4,w=.5),dust=1.,face=dict(smile=con(.7),aa=CHEW)),props=[bagprop()],puffs=[PF(.25,.60,.9,1.0,1),PF(.32,1.25,1.2,.9,2),PF(1.15,.60,1.7,1.0,3),PF(1.22,1.28,1.0,1.1,4)],world=dict(flap=lambda t:.16*math.exp(-max(0,t-.25)*4)*(t>.25)*cos(18*(t-.25))+.2*math.exp(-max(0,t-1.15)*4)*(t>1.15)*cos(18*(t-1.15))),
  cam=dict(at=(-.55,-1.75,1.45),look=(-2.45,.7,1.38),lens=25,fstop=7,focus=(-2.4,.6,1.4)),board=[1.35])
STOP=-.05
def slide(t): u=min(1,max(0,(t-.15)/2.0)); s=1-(1-u)**2.2; return -3.5+(STOP+3.5)*s
def P18(t): x=slide(t); return (x,.95,8*sin(3.2*max(0,t-1.6))*math.exp(-max(0,t-1.6)*1.1)*(t>1.6))
S('Delivery',3.5,'Wide, straight','Pig Man comes back into the shop along the ceiling rail, on a hanger, in a plastic bag, pressed flat. He squeaks to a stop.',say='SOUND: squeak, squeak, squeak. Clunk.',
  crab=lambda t:crab(t,x=1.72,y=.95,yaw=-36,look=(slide(t),.2,1.7)),eel=lambda t,E:dict(put=(.72,.45,-30),lid=.44,yaw=-50+10*ramp(t,.6,1.4)),p=HANG(P18),cam=dict(at=(-.10,-3.05,1.55),look=(-.12,.9,1.42),lens=24,fstop=9,focus=(-.1,.9,1.4)),board=[1.0,3.0])
S('Again',2.0,'Close, through plastic','Nothing about him has changed. The plastic goes in and out when he talks.',say='PIG MAN: One tracksuit, please.',vo=[('p5',.2)],
  p=HANG(lambda t:(STOP,.95,-6+2*sin(t*1.5)),look=at_(-.5,-1.5,1.75,w=.8),face=dict(smile=con(.45))),cam=dict(at=(-.38,-.55,1.80),look=(-.06,.9,1.82),lens=36,fstop=4,focus=(-.06,.78,1.76)),board=[1.])
def e20(t,E): return dict(put=(.72,.55,-62),body=dict(lean=8),lid=.44,head=(.26+.02*sin(t*2),.34-.16*ramp(t,.9,.3)+.10*ramp(t,1.5,.3),0),pitch=-4+16*ramp(t,.9,.3)-12*ramp(t,1.5,.3),yaw=osc(t,1.6,5))
S('Dry and clean',2.8,'Two-shot, tight','Border control again. He goes round the bag once. He is, for him, delighted.',say='DRY EYE EEL: Dry. Clean.',vo=[('e9',.25)],
  eel=e20,p=HANG(lambda t:(STOP,.95,6),look=at_(.6,.2,1.9,w=.8)),cam=dict(at=(.30,-1.55,1.62),look=(.22,.7,1.66),lens=30,fstop=6,focus=(.2,.7,1.7)),board=[1.3])
Z3=((-.25,-1.75,1.36),(-.25,0,1.22))
def c21(t): p=ramp(t,.35,.15); z=ramp(t,1.72,.45); return dict(x=-.25,y=.05,yaw=0,s=1.5,pitch=5+osc(t,13,1),crouch=.04,r=claw((-.42+.06*p,-.52-.20*p,.66+.04*p),(.22,-1,.12),.05) if t<1.6 else claw((-.04,-.84,.22+.60*z),(.1,-.6,.9),.1),l=claw((.50,-.55,.74+.03*sin(t*12)),(.1,-.4,1.),.12),mouth=0,lid=.05,brow=.5,look=(-.25,-1.75,1.36))
S('Now you need one',2.5,'What Pig Man sees','The Crab points at us. Then he takes the zip and does us up.',say='TRACKSUIT CRAB: NOW you need a tracksuit! SOUND: zzzip.',vo=[('c3',.05)],
  crab=c21,props=[dict(make=lambda:heldsuit('blue'),M=lambda t,A,C,E:Tr(V(C.grip('l').tolist())+V((.02,-.05,.02)))@R_(.2,'Z')@R_(.08*sin(t*9),'Y'))],zip=(Z3[0],Z3[1],1.72,2.28),cam=dict(at=Z3[0],look=Z3[1],lens=24,fstop=11,focus=(-.25,-.5,1.2)),board=[.9,2.05])
# ---------------------------------------------------------------- stock
def e22(t,E): return dict(put=(1.42,1.30,-46),lid=.44,head=(.10,.27,0),yaw=osc(t,1.1,2)-6)
def c22(t): u=ramp(t,.35,.5); return crab(t,x=-.38,y=1.02,yaw=128-30*u,l=claw((.46-.1*u,-.60+.10*u,1.02-.30*u),(.1,-.5,1),.1+.5*u),r=claw((-.5,-.5,.62),(0,-.5,.9),.3),look=(.64,2.0,1.6))
S("You're on a hanger",3.6,'Medium, the back rail','Pig Man has his tracksuit. He is wearing it, on his hanger, on the rail, between a red one and a green one.',say="PIG MAN: I'm a customer. DRY EYE EEL: You're on a hanger.",vo=[('p6',.35),('e10',1.80)],world=IN,
  eel=e22,p=RAILED(look=at_(1.5,.9,1.65,w=.7)),cam=dict(at=(.72,-.95,1.50),look=(.86,2.0,1.40),lens=25,fstop=6,focus=(.8,1.9,1.5)),board=[1.0,2.6])
def c23(t): u=ramp(t,.05,.34); v=ramp(t,.80,.35); return dict(x=2.02,y=2.16,yaw=-90,s=1.5,l=claw((.30,-.50-.28*u+.34*v,.88),(-.05,-1,.02),.5*(1-u)+.45*v),r=claw((-.5,-.4,.5),(0,-.5,.9),.3),lid=.2,look=(.64,2,1.5))
S('Nineteen dollars',1.7,'Insert','A claw snaps a price tag on him.',say='SOUND: click.',world=IN,
  crab=c23,p=RAILED(tag=dict(**TAG,t0=.42,sw=lambda t:.9*math.exp(-max(0,t-.42)*3.5)*cos(13*(t-.42)))),cam=dict(at=(.72,1.02,1.50),look=(.70,2.0,1.41),lens=34,fstop=5,focus=(.72,1.88,1.38)),board=[.6])
GW=lambda t:(1.62-.52*smooth(t/1.5),1.62-.02*smooth(t/1.5),152)
S("This one's warm",3.5,'Medium, along the rail','Granny works her way along the sleeves. Green. Red. The next sleeve has an arm in it.',say="GRANNY: Ooh. This one's warm.",vo=[('g1',1.20)],world=IN,
  p=RAILED(tag=TAG,look=at_(1.15,1.55,1.35,w=.9),face=dict(shock=seq([0,0],[1.0,0],[1.2,.9],[9,.9]))),g=P((1.40,1.64),-112,look=lambda t:(V((.95,2.1,1.15)) if t<1.5 else V((.8,1.9,1.35)),.8),hands=hands(R=H(lambda t:(1.45-.585*ramp(t,.15,.8),1.94,1.13+.05*sin(t*5)*(t>.9)),(-1,.3,0),(1,0,0),42,pole=(.5,-.3,-1),world=True),L=H([.10,.25,-.28],(-.3,1,.1),(0,0,1),40)),face=dict(smile=seq([0,.1],[1.2,.1],[1.5,.6],[9,.6]))),
  cam=dict(at=(.94,-.25,1.50),look=(.98,1.9,1.38),lens=29,fstop=5,focus=(.9,1.8,1.4)),board=[2.])
def e25(t,E): return dict(put=(-.16,1.20,62),lid=.44,head=(.20,.20,0),pitch=12,yaw=osc(t,1.1,2))
S('How much?',3.3,'Three-shot','They talk across him. Her purse opens.',say='GRANNY: How much? DRY EYE EEL: Nineteen dollars. SOUND: a purse clicks open.',vo=[('g2',.15),('e11',1.35)],world=IN,
  eel=e25,p=RAILED(tag=TAG,look=lambda t:(V((1.35,1.3,1.35)) if t<1.3 else V((0,1.1,1.75)),.9),face=dict(shock=con(.6),sad=con(.5))),g=P((1.34,1.48),-80,look=lambda t:(V((-.1,1.0,1.72)),.8),hands=hands(L=H([.16,.30,-.10],(-.3,1,.3),(0,0,1),40),R=H([.10,.30,-.02],(-.5,1,0),(0,0,-1),30))),props=[dict(make=dco.v3.handbag,M=lambda t,A,C,E:Tr(A['g'].grip('Left',t).translation+V((0,-.01,-.02)))@R_(A['g'].yaw,'Z'))],
  cam=dict(at=(.60,-.80,1.50),look=(.60,1.8,1.42),lens=26,fstop=6,focus=(.8,1.7,1.5)),board=[.7,2.4])
S("I'll take me",2.9,'Close on Pig Man','He looks at the purse. He looks at the tag. A hand comes up out of the sleeve with a twenty in it.',say="PIG MAN: I'll take me.",vo=[('p7',1.45)],world=IN,
  p=RAILED(tag=TAG,look=lambda t:(V((.25,1.3,1.1)) if t<.55 else V((.66,1.5,1.2)) if t<1.05 else V((.9,.3,1.62)),.9),hands=hands(L=H([.37,.02,-.52],(.12,0,-1),(-1,0,0),14),R=H(lambda t:[.37-.15*ramp(t,.75,.45),.02+.24*ramp(t,.75,.45),-.52+.58*ramp(t,.75,.45)],lambda t:(-.05,.25-.1*ramp(t,.75,.45),-1+2*ramp(t,.75,.45)),lambda t:(-1,0,0) if t<.9 else (0,1,0),lambda t:14+36*ramp(t,.6,.3))),face=dict(smile=seq([0,0],[1.3,0],[1.6,.8],[9,.8]),shock=seq([0,.7],[1.,.7],[1.3,0],[9,0]))),
  props=[dict(make=twenty,M=lambda t,A,C,E:Tr(A['p'].grip('Right',t).translation+V((-.01,-.030,.040)))@R_(.06*sin(t*4),'Y')@Matrix.Scale(1.15,4),t0=.80)],cam=dict(at=(.66,.50,1.62),look=(.62,2.0,1.60),lens=31,fstop=5,focus=(.64,1.85,1.55)),board=[2.])
def c28(t): u=ramp(t,.02,.2); return crab(t,x=.15,y=.30,yaw=6,crouch=.12*abs(sin(t*10)),pitch=-6+osc(t,12,2),l=claw((.60,-.45,.58+.44*u+.03*sin(t*13)),(.35,-.35,1),.9),r=claw((-.60,-.45,.58+.44*u+.03*sin(t*12)),(-.35,-.35,1),.9),lid=.0,brow=.5,look=(.15,-2.5,1.5))
S('Sold',1.3,'Low, wide lens','The happiest crab in the world.',say='TRACKSUIT CRAB: SOLD!',vo=[('c4',.08)],
  crab=c28,cam=dict(at=[[0,(.10,-2.5,.98)],[.3,(.12,-2.1,1.0)],[2,(.12,-2.05,1.0)]],look=(.15,.1,1.16),lens=22,roll=con(-5),fstop=8,focus=(.15,-.4,1.1),shake_at=[.1],shake=.012),board=[.5])
def carry(t,a):
    N=dco.neck(a,t); M=a.world(t).to_3x3(); return {'Right':dict(at=N@V((-.10,.03,.36)),dir=M@V((.45,-.25,1)),palm=M@V((1,.1,-.3)),grip=62,w=1.,pole=M@V((-1,.1,.1)))}
OUT=lambda t:(.30+.10*t,.35-.30*0*t,8)
S('One tracksuit, one customer',4.2,'Wide, straight, slow','Pig Man walks out of the shop in his new tracksuit. He is carrying himself, by the hook.',say='SOUND: boots that do not squelch. The bell.',
  crab=lambda t:crab(t,x=-1.25,y=.75,yaw=30,look=(.4,-.6,1.5),mouth=.42*(1-ramp(t,.55,.6))+.03,l=claw((.55,-.45,.85+.10*sin(t*9)),(.2,-.3,1),.6)),eel=lambda t,E:dict(put=(1.55,1.10,-28),lid=.44,yaw=-10+osc(t,1.1,2)),g=GRAN((.55,1.72),172,hands=hands(R=H([.20,.42,.02],(0,1,0),(-1,0,0),35))),world=dict(slot=[]),
  p=P((.05,1.15),3,wear='track',clip='37_01',t0=.1,time=.84,travel=(.2,2.2),plant=False,lean=lambda t:(0,0),hook=.42,tag=TAG,face=dict(smile=con(.8)),look=at_(.2,-6,1.5,w=.7),hands=carry),
  cam=dict(at=[[0,(.18,-3.2,1.42)],[4.2,(.18,-3.3,1.55)]],look=[[0,(.15,.6,1.25)],[4.2,(.15,.6,1.52)]],lens=25,fstop=8,focus=[[0,(.2,.6,1.3)],[4.2,(.2,-1.2,1.3)]]),board=[1.2,3.2])
S('The end',2.6,'Title card','Dry Clean Only. Starring Pig Man.',say='SOUND: one last bell.',card=1,board=[1.])
SHOTS=S.L
if __name__=='__main__':
    print(len(SHOTS),sum(s['s'] for s in SHOTS)); [print(s['id'],s['s'],s['name'],s['say']) for s in SHOTS]
