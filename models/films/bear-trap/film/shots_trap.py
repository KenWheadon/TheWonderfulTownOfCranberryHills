"""BEAR TRAP. Dry Eye Eel breaks into the Gummy Bear Emporium, and the guy has set a trap. y the guy (loud shirt); e Dry Eye Eel. The wall with the hole is at +Y, the camera is mostly at -Y; the cage is on the left (-X), the counter on the right (+X)."""
from shotkit import *
import trap as TP
from trap import Path,LAY,stand,walk,dive,blink,ss,mixv,CX,CY,HC,CT,BAIT,LOCK,STOOL,SEAT,JH
TITLE='BEAR TRAP'; JAR=V((1.25,-.72,CT)); UP=2.35; REST=V((CX,-.66,1.76)); AWAY=V((0,0,-9))
S=Film('trap')
GY=lambda at,yaw=0,**k:P(at,yaw,**{**dict(look=at_(at[0]*.3,-3.,1.6,w=.8),lean=lambda t:(3+1.2*sin(t*3),0)),**k})
KEY=lambda x,y=0.,z=1.4,k=1.:[((x-1.0,y-2.0,2.5),(x,y,z),.9,30*k,(1,.92,.84)),((x+1.3,y-1.5,1.9),(x,y,z),.6,9*k,(.70,.82,1))]
RED_='red'; W=lambda **k:{**dict(gone=1.,cage=UP,lock=0,rope=1,neck=1.),**k}
LOW=dict(floor=False,plant=False)
SIT=lambda yaw=-72,**k:GY(STOOL,yaw,**{**dict(z=SEAT-.90,post=TP.V3.sit,plant=False,floor=False,look=at_(CX,-.7,1.65,w=1.),hands=hands(**{q:H([.17,.36,-.30],(-.2,1,-.3),(0,-.3,-1),30,pole=(.8,.2,-.6)) for q in 'LR'})),**k})
# the key: in the lock, in the jar
INLOCK=lambda out=0.,turn=0.:Tr(LOCK+V((.022+.128+out,0,-.004)))@R_(-pi/2,'Z')@R_(turn,'Y')
INJAR=Tr(JAR+V((.035,-.095,.155)))@R_(.35,'Z')@R_(1.38,'X')
FULL=dict(at=JAR,level=1.)
# the ways his neck goes
IN=Path([(1.0,2.55,1.45),(1.0,2.2,1.46),(1.02,1.5,1.55),(1.30,.55,1.66),(1.50,-.25,1.62),(1.15,-.95,1.50),(.40,-1.22,1.35),(-.35,-1.16,1.10),(-.62,-1.10,.96)],.16)
IN0=Path([(1.0,3.0,1.45),(1.0,2.2,1.46),(1.02,1.5,1.55),(1.30,.55,1.66),(1.50,-.25,1.62)],.16)      # the same way in, from further back behind the poster
GAP=[(CX,-.60,1.70),(-1.12,-.53,1.74),(-.75,-.51,1.66)]
OUT=Path(GAP+[(-.30,-.52,1.62),(.30,-.62,1.60),(.95,-.70,1.62)],.12)
TOJAR=Path(GAP+[(-.30,-.50,1.66),(.30,-.55,1.74),(.80,-.62,1.98),(1.10,-.69,2.04),(1.25,-.72,1.86),(1.25,-.72,1.60),(1.25,-.72,1.28)],.10)
EAR=Path(GAP+[(-.20,-.42,1.66),(.35,-.48,1.68),(.80,-.80,1.64),(.94,-1.25,1.54),(.76,-1.62,1.46),(.52,-1.70,1.44)],.12)
LOOP=Path(GAP+[(-.25,-.44,1.60),(.10,-.56,1.46),(.27,-.90,1.30),(.16,-1.19,1.14),(-.06,-1.283,1.07),(-.30,-1.285,1.064)],.10)
HOMEP=Path([(1.0,2.55,1.45),(1.0,2.2,1.46),(1.05,1.3,1.58),(1.16,.2,1.62),(1.14,-.70,1.58),(.98,-1.30,1.50),(.74,-1.63,1.46),(.52,-1.70,1.44)],.14)
BEHIND=lambda E:stand(E,HC.x,2.98,0,z=-.10)
def clear(cam,hx=CX,hy=-.86):
    """where he has to stand so that no bar of the front side is on his face, seen from cam"""
    f=(CY-.60-cam[1])/(hy-cam[1]); at=lambda x:cam[0]+(x-cam[0])*f; c=min((-1.35+.24*k for k in(-1,0,1)),key=lambda g:abs(g-at(hx))); return cam[0]+(c-cam[0])/f
def still(cam=None,**k):
    """he stands in the cage and looks ahead"""
    x0=clear(cam) if cam else CX
    def go(t,E,X): stand(E,x0); return dict(open=.55*X.aa(t),head=(0,.27+.004*sin(t*1.9),0),**{n:(v(t) if callable(v) else v) for n,v in k.items()})
    return go
# 1
S('The last jar',3.0,'Wide, a slow push in','Night at the Gummy Bear Emporium. The shelves have been cleared out again. The guy has one jar left, and he holds it like a baby.',say='GUY: Last jar.',vo=[('y1',1.2)],
  y=GY((.30,.10),4,look=looks((0,(.45,-.5,1.2)),(.75,(.1,-3.,1.55)),w=1.),hands=hands(**{q:H([.13,.50,-.12],(-.75,.55,.10),(-.6,-.8,0),14,pole=(.9,-.1,-.5)) for q in 'LR'}),face=dict(frown=con(.35))),
  world=W(rope=0,jar=dict(at=lambda t,s:Tr(s.A['y'].world(t)@V((0,-.33,.055+.006*sin(t*2))))),spot=0),fill=KEY(.3),
  cam=dict(at=[[0,(.25,-3.15,1.46)],[3.,(.25,-2.75,1.44)]],look=(.28,1.,1.42),lens=36,fstop=9,focus='y'),board=[1.7])
# 2
S('Come and get it',3.0,'Close on the cushion, then tilt up','He puts one yellow gummy bear on a velvet cushion. The camera tilts up. There is a cage hanging over it.',say='GUY: Come and get it.',vo=[('y2',.55)],
  y=GY((-.80,-1.02),-88,root=lambda t:(0,0,-.34*(1-ss(1.2,1.8,t))),look=looks((0,(CX,-1.06,.8)),(1.5,(CX,-.8,2.6)),w=1.),**LOW,lean=lambda t:(12*(1-ss(1.1,1.5,t)),0),hands=hands(R=H(lambda t:mixv(BAIT+V((.03,-.005,.125)),(-.75,-1.35,1.15),ss(.50,1.0,t)),(-1,0,-.75),(-.5,0,-1),42,world=True,pole=(.7,.1,-.8)),L=hip),face=dict(smile=con(.8))),
  world=W(bait=99),fill=KEY(CX,-1.,.9,.8),
  cam=dict(at=(-1.45,-3.05,1.16),look=lambda t:mixv((-1.10,-1.05,1.02),(-1.12,-.80,1.95),ss(1.35,2.05,t)),lens=32,fstop=7,focus=(CX,-1.0,1.2)),board=[.3,2.6])
# 3
S('He hides',2.0,'Level with the counter','He hides behind the counter, very badly, with the rope in his fist.',
  y=GY((1.62,-.16),-18,root=lambda t:(0,0,-.36-.10*ss(.9,1.2,t)*(1-ss(1.5,1.7,t))),look=looks((0,(CX,-1.,1.0)),(1.0,(HC.x,2.3,1.5)),w=.9),hands=hands(R=H([.27,.24,.06],(0,.2,1),(-.3,1,0),80,pole=(.8,-.1,-.6)),L=H([.15,.34,-.16],(0,1,.1),(0,0,-1),14)),face=dict(smile=con(.9)),**LOW),
  world=W(bait=99,hold=1),fill=KEY(1.5,-.2,1.2),
  cam=dict(at=(1.15,-2.75,1.22),look=(1.45,-.3,1.16),lens=36,fstop=8,focus=(1.6,-.3,1.1)),board=[1.3])
# 4
S('Somebody is next door',3.0,'Straight at the poster','The poster lifts. Dry Eye Eel looks in, and smells something.',say='DRY EYE EEL: Gummy bear.',vo=[('e1',1.35)],
  eel=lambda t,E,X:(BEHIND(E),IN0.head(.02+1.38*ss(.05,1.1,t),yaw=12*ss(.9,1.2,t),pitch=-4+4*sin(t*9)*(.8<t<1.35),open=.55*X.aa(t),sniff=abs(sin(t*11))*(.8<t<1.35),gaze=(-10*ss(.9,1.2,t),0),lid=.42))[1],
  world=W(flap=lambda t:ss(.0,.5,t),rope=0,spot=0),fill=[((.2,.2,2.3),(1,2.1,1.5),.6,16,(1,.92,.84))],
  cam=dict(at=(.72,-.25,1.55),look=(.98,2.3,1.50),lens=42,fstop=7,focus=(1.,1.3,1.5)),board=[1.9])
# 5
S('The long way in',4.2,'Wide, still','His neck comes out of the wall. And out. It goes right over the hiding guy and across the whole shop, and stops a little short.',say='SOUND: a long, dry slither.',
  eel=lambda t,E,X:(BEHIND(E),IN.head(.55+(IN.len-.62)*ss(.05,3.05,t)+.05*abs(sin((t-3.2)*8))*(t>3.2),pitch=6 if t>2.9 else 0,open=.30*abs(sin((t-3.2)*8))*(t>3.2),sniff=abs(sin(t*9))*.7))[1],
  y=GY((1.62,-.16),-30,root=lambda t:(0,0,-.52-.10*ss(.75,1.0,t)),look=looks((0,(1.1,1.6,1.5)),(1.0,(1.5,-.3,1.9)),(1.9,(-.3,-1.1,1.3)),w=.9),hands=hands(R=H([.27,.26,.06],(0,.2,1),(-.3,1,0),80,pole=(.8,-.1,-.6)),L=H([.16,.30,-.06],(0,1,0),(0,0,-1),10)),face=dict(shock=seq([0,0],[.8,0],[1.,.7])),**LOW),
  world=W(bait=99,hold=1,flap=lambda t:1.,neck=5.6),fill=KEY(0,-.6,1.2,1.2),
  cam=dict(at=(.05,-4.35,1.62),look=(.10,.2,1.30),lens=23,fstop=16,focus=(0,-.8,1.3)),board=[1.5,3.5])
# 6
HOLD=IN.len-.07
def s6(t,E,X):
    u=t/1.05
    if u<1: dive(E,u); b=None
    else:
        d=2.95*ss(0,1,(t-1.05)/1.75)*1.0; a=V((HC.x,1.55,0)); z=V((CX,-.60,0)); L=(z-a).length; f=min(1,d/2.95); p=a.lerp(z,f); yw=TP.eyaw(a,z); yw=yw*ss(0,.15,f)*(1-ss(.90,1,f)) ; walk(E,p.x,p.y,yw,f*L*1.0,amp=ss(0,.1,f)*(1-ss(.93,1,f)))
    h=IN.at(HOLD); h=V(h); col=E.arm.matrix_world@E.pos('neck_01'); w=ss(.15,1.5,t); far=(h-col).length; n=6; vi=[]
    for i in range(n): f=(i+.7)/(n+.5); A_=IN.at(.55+(HOLD-.95)*f); B=col.lerp(h+V((.72,-.02,.16)),f)+V((0,0,.06+.24*min(1,far/2)*sin(pi*f))); vi.append(A_.lerp(B,w))
    k=3 if far<1.2 else 6; vi=vi if k==6 else [vi[1],vi[4]] if far>.75 else [vi[2]]; tail=h+V((.34,-.01,.035)); vi=[p for p in vi if (p-h).length>.62]+([tail] if (tail-col).length>.25 else [])
    return dict(at=h+V((0,0,.008*sin(t*3))),yaw=-82,pitch=6,via=vi,lid=.42+.5*blink(t,[1.3]),sniff=.3)
S('The rest of him',3.1,'Past his head, at the hole','The head waits where it is. Behind it the rest of him dives through the hole, and walks up under it.',say='SOUND: a thump, and sneakers.',eel=s6,
  world=W(bait=99,rope='cage',flap=lambda t:1.,neck=4.6),fill=KEY(-.4,-.8,1.1)+[((.2,-.2,2.8),(1,1.6,1.),.8,26,(1,.95,.9))],
  cam=dict(at=(-2.15,-2.75,1.28),look=(.02,.15,1.06),lens=25,fstop=13,focus=(-.5,-.8,1.1)),board=[.45,1.9])
# 7
DOWN=Path([(CX,-.60,1.52),(CX,-.63,1.74),(CX,-.80,1.86),(CX,-.99,1.74),(CX,-1.06,1.45),(CX,-1.065,1.10),(CX,-1.06,.30)],.09)      # up out of the collar, over, and straight down in front of him
def s7(t,E,X):
    stand(E); x=DOWN.len-.88+.27*ss(.12,.50,t)-.03*ss(.60,.75,t); w=ss(.75,1.45,t); x=x+(.30-x)*w; v=ss(.55,1.,w); ch=.16*abs(sin(t*8))*(.9<t<1.5); h=DOWN.head(x)
    return dict(at=h['at'].lerp(REST,v),yaw=38*v,pitch=h['pitch']*(1-v),via=[p for p in h['via']] if x>.75 else [],open=max(.85*ss(.10,.4,t)*(1-ss(.55,.68,t)),ch,.55*X.aa(t)),lid=.42+.5*v*blink(t,[1.5]))
S('He eats it',2.9,'From the side, the whole arc of his neck','He eats it. He thinks about it.',say='DRY EYE EEL: Lemon.',vo=[('e2',1.65)],eel=s7,world=W(bait=.62,rope='cage'),fill=KEY(CX,-.8,1.2),
  cam=dict(at=(.25,-2.75,1.36),look=lambda t:mixv((-1.28,-.9,1.25),(-1.25,-.8,1.50),ss(.85,1.45,t)),lens=[[0,34],[.85,34],[1.45,40],[3,40]],fstop=8,focus=(CX,-.95,1.3)),board=[.45,2.0])
# 8
FALL=.35; HITT=FALL+(UP/9.)**.5
S('Clang',1.5,'Wide, low','The cage comes down around him. He is still chewing.',say='SOUND: CLANG.',eel=still(open=None) if 0 else (lambda t,E,X:(stand(E,clear((-.95,-3.7))),dict(head=(0,.27,0),open=.13*abs(sin(t*8)),lid=.42+.5*blink(t,[1.1])))[1]),
  world=W(bait=-1,rope='cage',cage=lambda t:UP if t<FALL else max(0,UP-9*(t-FALL)**2) if t<HITT else .035*abs(sin((t-HITT)*20))*math.exp(-(t-HITT)*7)),fill=KEY(CX,-.8,1.2),
  cam=dict(at=(-.95,-3.7,1.15),look=(-1.25,-.7,1.33),lens=31,fstop=10,focus=(CX,-1.0,1.3),shake_at=[HITT],shake=.03),board=[1.0])
# 9
S('I got you',3.2,'Two-shot','The guy jumps up behind the counter. They have both had a good night.',say='GUY: I got you! DRY EYE EEL: I got lemon.',vo=[('y3',.15),('e3',1.65)],
  y=GY((1.45,-.16),-35,root=lambda t:(0,0,-.62*(1-ss(.0,.22,t))),look=at_(CX,-.9,1.5,w=1.),lean=lambda t:(3,0),hands=hands(**{q:H(lambda t:[.34,.20,-.1+.42*ss(.02,.25,t)+.02*sin(t*16)*(t<1.3)-.25*ss(1.9,2.4,t)],(.25,.25,1),(0,1,.1),70,pole=(.9,-.1,-.4)) for q in 'LR'}),face=dict(glee=seq([0,1],[1.6,1],[2.4,.1]),smile=seq([0,.8],[1.7,.8],[2.5,0])),floor=False,plant=False),
  eel=still((.02,-3.6),yaw=lambda t:28*ss(.3,.6,t),gaze=lambda t:(12*ss(.3,.6,t),0)),world=W(cage=0,bait=-1),fill=KEY(CX,-.8,1.4)+KEY(1.45,-.2,1.5),
  cam=dict(at=(.02,-3.6,1.52),look=(.04,-.5,1.46),lens=31,fstop=14,focus=(0,-.8,1.4)),board=[.8,2.4])
# 10
def lockhand(t): o=.24*ss(.95,1.35,t); return V((.022+.128+o,-.06*ss(1.1,1.5,t),.02*ss(1.1,1.5,t)))
S('Locked',1.8,'Close on the padlock','He locks the cage and takes out the key.',say='SOUND: click.',
  y=GY((-.20,-.96),-58,look=at_(*LOCK,w=1.),lean=lambda t:(12,0),hands=hands(R=H(lambda t:LOCK+lockhand(t)+V((-.055,-.030,-.010)),(-1,-.15,.05),(0,.15,1),58,world=True,pole=(.6,-.2,-1)),L=hip),face=dict(smile=con(.9))),
  eel=lambda t,E,X:(stand(E),dict(at=V((CX+.03,-.84,1.60)),yaw=46,pitch=20,lid=.42+.5*blink(t,[1.2])))[1],
  world=W(cage=0,bait=-1,lock=1,rope='cage',key=lambda t,s:Tr(LOCK+lockhand(t)+V((0,0,-.004)))@R_(-pi/2,'Z')@R_(pi/2*ss(.25,.55,t)-pi/2*ss(.7,.9,t),'Y')),fill=KEY(-.6,-1.,1.2),
  cam=dict(at=(-.28,-2.55,1.34),look=(-.60,-1.0,1.33),lens=34,fstop=9,focus=(LOCK.x,LOCK.y,1.1)),board=[.6])
# 11
def keydown(t): u=ss(.15,.45,t); w=ss(.45,1.0,t); return mixv(mixv((1.31,-.70,1.62),(1.27,-.76,1.50),u),(1.27,-.77,1.17),w)
S('The safest place',2.6,'Over the jar','He pushes the key down into his last jar of gummy bears, as deep as his arm goes.',say='GUY: Nobody gets these.',vo=[('y4',1.1)],
  y=GY((1.42,-.20),-8,root=lambda t:(0,0,.20),**LOW,look=looks((0,(1.27,-.75,1.2)),(1.15,(CX,-.9,1.6)),w=1.),lean=lambda t:(13,0),hands=hands(R=H(lambda t:keydown(t)+V((0,.005,.035+.10*ss(1.3,1.9,t)*0)),(.05,-.15,-1),(0,-1,0),50,world=True,pole=(.9,.3,.6)),L=H(lambda t:JAR+V((.175,.02,.16)),(.1,-.5,.9),(-1,0,0),12,world=True)),face=dict(smile=con(.9))),
  world=W(cage=0,bait=-1,lock=1,rope=0,jar=FULL,key=lambda t,s:Tr(keydown(t))@R_(pi/2,'X')),fill=KEY(1.35,-.5,1.3),
  cam=dict(at=(1.00,-2.55,1.50),look=(1.30,-.5,1.43),lens=36,fstop=9,focus=(1.27,-.6,1.3)),board=[.3,1.6])
# 12
S('He has noticed',2.7,'Close, between the bars','Dry Eye Eel looks at where the key went.',say='DRY EYE EEL: Those are gummy bears.',vo=[('e4',.45)],
  eel=still((-1.065,-2.35),yaw=34,gaze=(8,0),lid=lambda t:.42-.12*ss(.1,.3,t)+.5*blink(t,[2.5])),world=W(cage=0,bait=-1,lock=1,rope=0),fill=KEY(CX,-.9,1.6),
  cam=dict(at=[[0,(-1.05,-2.45,1.66)],[2.7,(-1.08,-2.25,1.66)]],look=(-1.27,-.7,1.66),lens=46,fstop=6,focus=(-1.25,-.9,1.7)),board=[1.2])
# 13
def s13(t,E,X):
    stand(E,clear((-.10,-4.))); g=ss(1.15,2.55,t)-ss(3.05,3.65,t); x=.10+(OUT.len-.55)*g
    return OUT.head(x,lid=.42,yaw=None if 0 else None) if 0 else {**OUT.head(x),**(dict(yaw=10,pitch=0) if g<.01 else {})}
S("I'm watching you",4.2,'Across the shop','The guy sits down to keep an eye on him. He keeps both eyes on the eel. The head slides out past him, toward the jar. Then back.',say="GUY: I'm watching you. Hey!",vo=[('y5',.2),('y6',2.72)],
  y=SIT(look=looks((0,(CX,-.7,1.6)),(2.55,(.7,-.7,1.65)),(3.6,(CX,-.7,1.65)),w=1.),face=dict(frown=con(.6),shock=seq([0,0],[2.5,0],[2.65,.8],[3.3,0]))),
  eel=s13,world=W(cage=0,bait=-1,lock=1,rope=0,jar=FULL,stool=1,key=lambda t,s:INJAR,neck=2.6),fill=KEY(CX,-.8,1.5)+KEY(.1,-1.6,1.3),
  cam=dict(at=(-.10,-4.0,1.52),look=(-.13,-.6,1.33),lens=31,fstop=14,focus=(0,-1.2,1.4)),board=[.7,2.75])
# 14
S('Thinking of one',3.3,'Two-shot, closer','So he does it the other way. He shuts his eyes.',say='GUY: What are you doing? DRY EYE EEL: Thinking of one.',vo=[('y7',.35),('e5',1.55)],
  y=SIT(lean=lambda t:(8,0),face=dict(frown=con(.5))),eel=still((-.55,-3.3),yaw=8,lid=lambda t:.42+.58*ss(.1,.5,t)),world=W(cage=0,bait=-1,lock=1,rope=0,stool=1),fill=KEY(CX,-.8,1.5)+KEY(.1,-1.6,1.3),
  cam=dict(at=(-.55,-3.3,1.50),look=(-.56,-.9,1.46),lens=34,fstop=12,focus=(-.8,-1.1,1.5)),board=[2.2])
# 15
think=lambda *cols,**k:dict(set='think',world=dict(cols=cols,**k))
TC=dict(at=[[0,(0,-5.2,.78)],[3.,(0,-4.7,.78)]],look=(0,0,.52),lens=50,fstop=16,focus=(0,-.2,.5))
S('What he sees',2.6,'Black, and one gummy bear','Inside his head there is a perfect red gummy bear.',say='DRY EYE EEL: Cherry.',vo=[('e6',1.1)],**think(('red',0,None)),cam=TC,board=[1.0])
# 16
S('Swallow',3.9,'Close on the eel','Back in the cage he chews, and swallows. A lump goes all the way down his neck.',say="GUY: There's nothing there. DRY EYE EEL: Not anymore.",vo=[('y8',1.0),('e7',2.25)],
  y=SIT(lean=lambda t:(14,0),face=dict(shock=con(.3),frown=con(.3))),eel=still(yaw=10,open=None) if 0 else (lambda t,E,X:(stand(E,clear((-.80,-3.0))),dict(head=(0,.33,0),yaw=10,lid=1-.58*ss(1.9,2.1,t),open=max(.2*abs(sin(t*9))*(t<.7),.55*X.aa(t)),swallow=1.05-1.15*(t-.75)/.7 if .75<t<1.38 else None))[1]),
  world=W(cage=0,bait=-1,lock=1,rope=0,stool=1),fill=KEY(CX,-.8,1.5)+KEY(.1,-1.6,1.3),
  cam=dict(at=(-.80,-3.0,1.54),look=(-.66,-.9,1.52),lens=35,fstop=12,focus=(-.9,-1.0,1.5)),board=[1.1])
# 17
S('Show me',3.3,'The guy, close','He is interested now.',say='GUY: Show me. DRY EYE EEL: Close your eyes.',vo=[('y9',.35),('e8',1.45)],
  y=SIT(-52,look=at_(CX,-.75,1.65,w=1.),lean=lambda t:(7+7*ss(.2,.6,t),0),face=dict(smile=seq([0,0],[.3,.2],[3,.5]))),eel=still((-.70,-3.0),yaw=40),world=W(cage=0,bait=-1,lock=1,rope=0,stool=1),fill=KEY(CX,-.8,1.5)+KEY(.1,-1.7,1.3),
  cam=dict(at=(-.95,-3.15,1.46),look=(-.30,-1.2,1.46),lens=34,fstop=11,focus='y'),board=[1.9])
# 18
S('Both',2.3,'Very close','He closes one.',say='DRY EYE EEL: Both.',vo=[('e9',.85)],
  y=SIT(-50,look=at_(-.62,-2.42,1.40,w=1.),face=dict(wink=seq([0,0],[.15,0],[.30,1.15],[1.72,1.15],[1.80,0],[9,0]),smile=con(.25)),shut=1.70),world=W(cage=0,bait=-1,lock=1,rope=0,stool=1),fill=KEY(0,-1.8,1.4),
  cam=dict(at=(-.62,-2.42,1.38),look=(-.02,-1.70,1.375),lens=62,fstop=8,focus='y'),board=[1.0])
# 19
S('I see one',3.3,'Black, and one gummy bear','Now the guy sees one too. It is green.',say='GUY: I see one! DRY EYE EEL: What flavor?',vo=[('y10',.45),('e10',1.75)],**think(('green',0,None)),cam=TC,board=[1.0])
# 20
S('Not a flavor',4.0,'The guy in front, the neck behind him','He sits there, happy, with his eyes shut. Behind him a very long neck goes by, on its way to the jar.',say='GUY: Green. DRY EYE EEL: Not a flavor.',vo=[('y11',.5),('e11',1.75)],
  y=SIT(-38,look=at_(-.3,-3.2,1.5,w=.9),face=dict(smile=con(.9),glee=con(.25)),shut=-1),
  eel=lambda t,E,X:(stand(E),{**TOJAR.head(.35+1.75*ss(.1,1.5,t)+.62*ss(2.9,3.9,t)),**dict(open=.55*X.aa(t),gaze=(-14*ss(1.4,1.7,t)*(1-ss(2.7,2.9,t)),0)),'yaw':TOJAR.head(.35+1.75*ss(.1,1.5,t)+.62*ss(2.9,3.9,t))['yaw']-38*ss(1.4,1.7,t)*(1-ss(2.8,3.1,t))})[1],
  world=W(cage=0,bait=-1,lock=1,rope=0,jar=FULL,stool=1,key=lambda t,s:INJAR,neck=3.4),fill=KEY(.1,-1.8,1.4)+KEY(0,-.5,1.6,.7),
  cam=dict(at=(-.05,-3.55,1.46),look=(.16,-1.0,1.48),lens=33,fstop=13,focus=(.1,-1.6,1.4)),board=[.9,2.2])
# 21
GT=(.55,1.05,1.55,2.05,2.55,3.05)
LVL=lambda t:1-sum(.145*ss(a-.22,a-.02,t) for a in GT)
def s21(t,E,X):
    stand(E); d=.10*ss(.0,.35,t); lv=LVL(t); z=CT+.33+.36*max(.12,lv)*.80-.02+.035*abs(sin((t-.3)*pi*2)); h=V((1.25,-.72,z)); x=TOJAR.len-.05
    g=[((t-a)*.85+.02,.42,.055) for a in GT if t>a]
    return dict(at=h,yaw=-20,pitch=88,via=[p for p in TOJAR.via(x-.25)][:-1],open=.45+.35*sin((t-.3)*pi*4),lid=1.,gulps=g)
S('Lime',4.0,'At the jar','His head is in the jar. One after another, lumps of gummy bear go along his neck.',say='GUY: Lime! DRY EYE EEL: Mm hmm.',vo=[('y12',.45),('e12',1.75)],eel=s21,
  world=W(cage=0,bait=-1,lock=1,rope=0,jar=dict(at=JAR,level=LVL),key=lambda t,s:INJAR,neck=3.6),fill=KEY(1.2,-.7,1.4)+KEY(.2,-.6,1.8,.6),
  cam=dict(at=(.72,-3.05,1.60),look=(.78,-.7,1.55),lens=31,fstop=13,focus=(1.2,-.85,1.3)),board=[1.3,3.2])
# 22
def s22(t,E,X):
    stand(E); z=CT+.33+.02+.10*(1-ss(.1,.6,t))+.55*ss(.95,1.7,t); h=V((1.25+.02,-.76,z)); return dict(at=h,yaw=-12,pitch=88,via=TOJAR.via(TOJAR.len-.30)[:-1],open=.5*(1-ss(.55,.72,t))+.10,lid=.42)
S('The key',1.9,'Through the glass','The jar is empty. At the bottom is the key.',say='SOUND: a small clink.',eel=s22,
  world=W(cage=0,bait=-1,lock=1,rope=0,jar=dict(at=JAR,level=0.),key=lambda t,s:Tr(JAR+V((.02,-.05,.030)))@R_(1.9,'Z') if t<.70 else s.mouthkey(),neck=3.6),fill=KEY(1.25,-.7,1.1),
  cam=dict(at=(1.0,-1.95,1.20),look=(1.25,-.72,1.155),lens=35,fstop=9,focus=(1.25,-.80,1.1)),board=[.35,1.0])
# 23
S('There is another one',3.3,'Two heads','His eyes are still shut. Dry Eye Eel comes round beside his ear, with the key in his teeth.',say="GUY: Can I look now? DRY EYE EEL: There's another one.",vo=[('y13',.25),('e13',1.55)],
  y=SIT(-38,look=at_(-.3,-3.2,1.5,w=.9),face=dict(smile=con(.8)),shut=-1),eel=lambda t,E,X:(stand(E),{**EAR.head(EAR.len-.70+.45*ss(.3,1.3,t)),**dict(open=.10+.35*X.aa(t),lid=.42+.5*blink(t,[1.4]))})[1],
  world=W(cage=0,bait=-1,lock=1,rope=0,stool=1,jar=dict(at=JAR,level=0.),key=lambda t,s:s.mouthkey(),neck=3.9),fill=KEY(.3,-1.8,1.4),
  cam=dict(at=(.10,-3.30,1.46),look=(.33,-1.5,1.43),lens=38,fstop=12,focus=(.25,-1.75,1.4)),board=[2.2])
# 24
S('There is',2.3,'Black, and two gummy bears','He is right. An orange one drops in beside the green one.',say='GUY: There is!',vo=[('y14',1.05)],**think(('green',-.62,None),('orange',.62,.55)),cam=dict(TC,at=[[0,(0,-5.9,.85)],[2.3,(0,-5.6,.85)]]),board=[1.3])
# 25
KIN=1.0
def s25(t,E,X):
    stand(E); b=.40*ss(1.8,2.2,t); x=LOOP.len-.02-.34*(1-ss(.25,KIN,t))-b; h=LOOP.head(x); return {**h,**dict(yaw=-90 if t>.7 else h['yaw'],roll=70*ss(KIN+.1,KIN+.4,t)*(1-ss(1.7,1.9,t)),open=.10,lid=.42)}
S('Click',3.0,'The cage door','His neck comes round in a loop, back to the front of his own cage. The key goes in. The door swings open.',say='SOUND: click. Squeak.',eel=s25,
  world=W(cage=0,bait=-1,lock=1.55,rope='cage',door=lambda t:78*ss(2.0,2.95,t),key=lambda t,s:s.mouthkey(),neck=3.0),fill=KEY(-.5,-1.1,1.3),
  cam=dict(at=(-.02,-3.15,1.55),look=(-.58,-.95,1.28),lens=34,fstop=11,focus=(-.5,-1.2,1.2)),board=[1.3,2.9])
# 26
S('Pineapple',4.3,'Wide, still','The guy is still tasting. The cage is open, and there is nobody in it. The rest of Dry Eye Eel has already gone home. Then the head goes too, like a tape measure.',say='GUY: Pineapple. Grape.',vo=[('y15',.25)],
  y=SIT(-52,look=at_(-1.2,-3.,1.5,w=.9),face=dict(smile=con(.9)),shut=-1),
  eel=lambda t,E,X:(BEHIND(E),HOMEP.head(max(.05,HOMEP.len-.25-(HOMEP.len-.25)*ss(1.75,3.9,t)**1.3),lid=.42,ahead=.12))[1],
  world=W(cage=0,bait=-1,lock=0,door=78,rope='cage',flap=lambda t:1.,jar=dict(at=JAR,level=0.),stool=1,neck=5.2),fill=KEY(CX,-.8,1.3,.7)+KEY(.1,-1.7,1.3),
  cam=dict(at=(-.15,-4.30,1.62),look=(-.12,.0,1.27),lens=26,fstop=16,focus=(.3,-1.3,1.3)),board=[1.0,2.9])
# 27
S('Nobody here',3.0,'The guy, the hole behind him','The poster drops back, perfectly straight. He opens his eyes.',say='SOUND: a very neat flap.',
  y=SIT(-40,look=looks((0,(-.5,-3.,1.5)),(1.45,(CX,-.75,1.5)),w=1.),face=dict(smile=seq([0,.9],[1.3,.9],[1.9,0]),shock=seq([0,0],[1.6,0],[2.0,.5])),shut=-1,open=1.15),
  world=W(cage=0,bait=-1,lock=0,door=78,rope=0,flap=lambda t:1-ss(.25,.45,t),jar=dict(at=JAR,level=0.),stool=1),fill=KEY(.1,-1.7,1.4)+[((.6,.4,2.6),(1,2.2,1.5),.8,22,(.9,.95,1))],
  cam=dict(at=(-.25,-3.5,1.45),look=(.42,.2,1.46),lens=33,fstop=16,focus=(.15,-1.0,1.4)),board=[.15,2.3])
# 28
S('The empty cage',1.9,'Over his shoulder','The cage is open, and there is nobody in it.',
  y=SIT(-85,look=at_(CX,-.7,1.3,w=1.),face=dict(shock=con(.4))),world=W(cage=0,bait=-1,lock=0,door=lambda t:78+2.5*sin(t*3),rope='cage',stool=1),fill=KEY(CX,-.8,1.2)+KEY(.1,-1.7,1.3,.5),
  cam=dict(at=(.32,-3.05,1.66),look=(-.72,-.9,1.14),lens=29,fstop=14,focus=(-.8,-1.0,1.2)),board=[.9])
# 29
S('Cherry',4.0,'Through the jar','He looks into the jar for a while. Then he shuts his eyes, and starts to smile.',say='GUY: Cherry.',vo=[('y16',2.55)],
  y=GY((1.30,-.10),-4,look=looks((0,(1.25,-.74,1.0)),(1.9,(1.1,-2.5,1.36)),w=1.),lean=lambda t:(14-5*ss(1.9,2.3,t),0),hands=hands(**{q:H(lambda t,x=x:JAR+V((x*.178,.0,.15)),(.0,-.6,.8),(-x,0,0),12,world=True,pole=(.9,-.1,-.5)) for q,x in(('L',1),('R',-1))}),face=dict(frown=seq([0,.7],[1.9,.5],[2.2,0]),smile=seq([0,0],[2.0,0],[2.6,.5],[3.5,1.35])),shut=1.95),
  world=W(cage=0,bait=-1,lock=0,door=78,rope=0,jar=dict(at=JAR,level=0.)),fill=KEY(1.3,-.3,1.4),
  cam=dict(at=[[0,(1.12,-2.60,1.36)],[4.,(1.14,-2.35,1.36)]],look=(1.28,-.4,1.34),lens=37,fstop=9,focus='y'),board=[.8,3.3])
# 30
S('This one is safe',4.0,'Black, and one gummy bear','A perfect red gummy bear.',say='GUY: Nobody can steal this one.',vo=[('y17',.9)],**think(('red',0,None)),cam=TC,board=[1.5])
# 31
S('Title',4.0,'The same bear','The title.',say='MUSIC: one last note.',sup=[(.1,9,'BEAR TRAP','titletop'),(.1,9,CREDIT,'creditlow')],**think(('red',0,None)),cam=dict(TC,at=(0,-6.4,.70),look=(0,0,.66)),board=[2.0])
SHOTS=S.L
