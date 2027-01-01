"""TRACKSUIT SUITS, a commercial for Volume 3. The crab sells, Dry Eye Eel eats, and the mannequin in the middle is Shrimp Detective. The shop's back wall is at +Y; people face the camera at -Y (yaw 0)."""
from shotkit import *
from trk import POD,PY,PZ,JH
import math
S=Film('track'); MAN=(POD[1],PY)
STILL=lambda t:dict(at=MAN,yaw=6,z=PZ,turn=0,nod=0)                       # a mannequin does not move
osc=lambda t,f,a=1.,p=0.:a*sin(t*f+p)
def claw(q,d=(0,-1,.2),open=.1,**k): return dict(q=q,d=d,open=open,**k)
def jarhands(x,y,z,yaw=0):
    """both of the eel's hands on the sides of a jar that stands at x,y,z"""
    def f(E):
        for k,g in(('l',1),('r',-1)): c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); o=V((c*g*.155,s*g*.155,.13)); E.hand(k,V((x,y,z))+o+V((s*.03,.05*c,-.01)),d=(-c*.25*g+s*.8,-s*.25*g-c*.9,.12),curl=14,pole=(g,.6,-.7))
    return f
# 1
def c1(t): u=ramp(t,.02,.26); return dict(x=0,y=.35-.55*u,yaw=osc(t,7,2),s=1.5,crouch=.9*(1-u)+.05*abs(sin(t*9)),pitch=-4*u+osc(t,11,1.5),l=claw((.62,-.45,.55+.42*u+.03*sin(t*13)),(.35,-.35,1),.9*u),r=claw((-.62,-.45,.55+.42*u+.03*sin(t*12+1)),(-.35,-.35,1),.9*u),mouth=.75*u*(t<.30)+.5*ramp(t,1.48,.1),lid=.05,brow=.3,gaze=(0,4))
S('Tracksuit Suits',1.9,'Low, wide lens, crash zoom','A full rail of tracksuits bursts open. Behind it is the Tracksuit Crab, arms up.',say='CRAB: Tracksuit Suits!',vo=[('c1',.28)],sup=[(.28,1.9,'TRACKSUIT|SUITS','sell')],
  crab=c1,shr=STILL,burst=9,cam=dict(at=[[0,(0,-3.3,1.05)],[.45,(.05,-2.45,1.00)],[1.9,(.05,-2.25,1.00)]],look=(0,.0,1.13),lens=21,roll=seq([0,5],[.5,-5],[1.9,-3]),shake_at=[.08],shake=.02,fstop=8,focus=(0,-.5,1.1)),board=[.14,1.1])
# 2
def c2(t): h=ramp(t,.05,.2); return dict(x=-.55,y=.35,yaw=8,s=1.5,crouch=.10*abs(sin(t*10))*(t<1.5),pitch=-3,l=claw((.50,-.42,.62+.02*sin(t*14)),(-.4,-.5,.8),.25),r=claw((-.45,-.55,.60+.02*sin(t*15)),(.5,-.4,.8),.25),mouth=0,lid=.15 if t<1.5 else .5,brow=.0,gaze=(0,0) if t<1.5 else (34,-4))
def e2(t,E): return dict(put=(.98,.42,-30),lid=.44,yaw=osc(t,1.2,3))
S('We love tracksuits',3.1,'Two of them, medium','The crab hugs himself. Dry Eye Eel, next to him, does not move at all.',say='CRAB: We LOVE tracksuits! EEL: Dry clean only.',vo=[('c2',.05),('e1',1.48)],sup=[(.05,1.48,'WE LOVE|TRACKSUITS','sell')],
  crab=c2,eel=e2,shr=STILL,cam=dict(at=[[0,(-.15,-2.0,1.45)],[.35,(.05,-2.45,1.40)],[1.4,(.05,-2.45,1.40)],[1.75,(.60,-1.55,1.62)],[3.1,(.62,-1.48,1.62)]],look=[[0,(-.3,.3,1.2)],[.35,(.12,.3,1.12)],[1.4,(.12,.3,1.12)],[1.75,(.78,.3,1.50)],[3.1,(.78,.3,1.50)]],lens=24,roll=seq([0,7],[.35,4],[1.4,4],[1.75,0],[9,0]),fstop=7,focus=[[0,(-.5,-.2,1.2)],[1.4,(-.5,-.2,1.2)],[1.75,(.98,.2,1.6)],[9,(.98,.2,1.6)]]),board=[.8,2.5])
# 3
Z3=((0,-1.75,1.36),(0,0,1.22))
def c3(t): p=ramp(t,.35,.15); z=ramp(t,1.60,.50); return dict(x=0,y=.05,yaw=0,s=1.5,pitch=5+osc(t,13,1),crouch=.04,r=claw((-.16,-.52-.22*p,.70+.08*p),(.10,-1,.04),.05) if t<1.5 else claw((-.04,-.84,.22+.60*z),(.1,-.6,.9),.1),l=claw((.55,-.5,.62+.02*sin(t*12)),(.1,-.7,.8),.5),mouth=0,lid=.10,brow=.5,look=(0,-1.75,1.36))
S('You need one',2.45,'He dresses the camera','A claw points at us. Then it takes the zip and closes the tracksuit over the lens.',say='CRAB: And YOU need a tracksuit! SOUND: zzzip.',vo=[('c3',.05)],sup=[(.05,1.6,'YOU NEED|A TRACKSUIT','sell')],
  crab=c3,shr=STILL,zip=(Z3[0],Z3[1],1.58,2.14),cam=dict(at=Z3[0],look=Z3[1],lens=24,fstop=11,focus=(0,-.5,1.2)),board=[.7,1.9])
# 4
JP=(1.18,.28,1.02)
def e4(t,E): w=.03*sin(t*17); return dict(put=(1.18,.72,0),body=dict(lean=6),hands=jarhands(*JP),open=.95+.10*sin(t*23),pitch=62,head=(.42,.24+.02*sin(t*9),w),lid=.30,swallow=1-((t*1.9)%1))
ej=lambda full:(lambda t,E=None:(1.,.65,.35) if t is None else (full,Tr(V(JP)+V((.004*sin(t*41),0,.004*sin(t*37))))))
def c4(t): a=osc(t,10,.02); eat=ramp(t,2.55,.2); return dict(x=-.55,y=-.10,yaw=10,s=1.5,pitch=-2+osc(t,8,1.2),crouch=.05*abs(sin(t*8)),l=claw((.24,-.80,.58+a),(-.10,-.25,1),.22),r=claw((-.55,-.5,.62-a),(-.2,-.6,.8),.5),mouth=0,lid=.18,brow=-.2,look=(-.1,-2.3,1.4) if t<2.75 else (1.1,-1.0,1.4))
S('A free gummy bear',4.45,'Crab in front, eel behind','He holds up one gummy bear for us. Behind him Dry Eye Eel has his whole head over a jar, and it is going down fast.',say="CRAB: Come in today, and you might get a gummy bear! If we don't eat them first!",vo=[('c4',.05),('c5',2.72)],sup=[(.05,1.75,'FREE|GUMMY BEAR','sell left'),(1.75,2.7,'*MAYBE','sell left')],
  crab=c4,eel=e4,eeljar=lambda t,E=None:ej(0)(None) if t is None else (1. if t<1.3 else .65 if t<3. else .35,ej(0)(t)[1]),stream=dict(rate=1.9,t0=-3,t1=99),gbear=(lambda t,C,E:Tr(V(C.grip('l').tolist())+V((0,-.05,.15)))@R_(.12*sin(t*6),'Y'),.23),shr=STILL,
  cam=dict(at=[[0,(-.10,-2.35,1.40)],[2.55,(-.05,-2.15,1.38)],[2.95,(.25,-1.95,1.42)],[4.5,(.32,-1.80,1.42)]],look=[[0,(.10,.2,1.16)],[2.55,(.12,.2,1.16)],[2.95,(.42,.2,1.20)],[4.5,(.50,.2,1.20)]],lens=23,roll=seq([0,-5],[2.6,-5],[3.,3],[9,3]),fstop=8,focus=(-.3,-.9,1.2)),board=[1.0,3.6])
# 5
S('Hoovering',1.9,'Extreme close, low','No words. A rope of gummy bears goes from the jar into Dry Eye Eel. The label says whose they are.',say='SOUND: a vacuum cleaner. Rattling.',vo=[],
  eel=e4,eeljar=lambda t,E=None:(1.,.65,.35) if t is None else (1. if t<.6 else .65 if t<1.3 else .35,ej(0)(t)[1]),stream=dict(rate=2.3,t0=-3,t1=99),cam=dict(at=[[0,(.70,-.85,1.12)],[1.9,(.76,-.70,1.14)]],look=(1.18,.28,1.40),lens=25,roll=con(5),fstop=7,focus=(1.18,.15,1.25)),board=[.9])
# 6
def e6(t,E): d=ramp(t,.75,.35); s=ramp(t,1.15,.3); up=ramp(t,.35,.3); return dict(put=(1.18,.72,-32),body=dict(lean=2),hands=jarhands(.98,.40,.93,-32),pitch=40*(1-ramp(t,1.0,.45))+6*s,head=(.16-.14*s,.27,0),yaw=osc(t,1.1,2),lid=.40+.60*ramp(t,1.35,.35),open=.25*0)
S('Empty',3.0,'Close on Dry Eye Eel, still','The music stops. The jar is empty. He looks at it. He closes his eyes.',say='EEL: Gummy bear.',vo=[('e2',1.62)],
  eel=e6,eeljar=lambda t,E=None:(0.,) if t is None else (0.,Tr((.98,.40,.93))@R_(-.56,'Z')),cam=dict(at=(1.02,-1.02,1.60),look=(1.14,.4,1.60),lens=32,fstop=3.2,focus=(1.18,.45,1.65)),board=[.5,2.3])
# 7
S('He imagines it',1.7,'In the dark','One perfect lime gummy bear, turning slowly.',say='EEL: Lime.',vo=[('e3',.25)],world=dict(dream=1),cam=dict(at=[[0,(.05,-3.25,.12)],[1.7,(.05,-3.0,.12)]],look=(0,0,-.02),lens=54,fstop=2.,focus=(0,-.25,.1)),board=[.8],exposure=.45)
# 8
CP=(-.12,.50); HIT=1.75; EY=(1.36,.36); HEAP=dict(R=.72,H=.58,n=980,meat=12,spread=(.35,.62))
def bite(t,t0=.2,t1=3.9): return ramp(t,t0,t1-t0)
def e8(t,E,T0=0.):
    u=bite(t+T0); c=.27; return dict(put=(*EY,-82),body=dict(lean=4+60*u),pitch=-8+58*u,head=(.03+.40*u,.27-.44*u,0),lid=1.,low=.3,open=.95*ramp(t+T0,1.0,2.2))
def c8(t): return dict(x=CP[0],y=CP[1],yaw=10*ramp(t,.3,.4),s=1.5,lid=.45-.3*ramp(t,1.25,.15),look=(1.3,-.75,1.45) if t<1.15 else (0,-2.75,1.3),mouth=.0+.12*ramp(t,1.3,.1),brow=-.3)
def s8(t): k=max(0,math.exp(-(t-HIT)*7)) if t>=HIT else 0.; return dict(at=MAN,yaw=6+34*ramp(t,.95,.35),z=PZ,turn=10*ramp(t,.80,.25),gun=ramp(t,1.10,.35),to=(CP[0],CP[1],1.38),kick=k,star=0<=t-HIT<.06)
S('The mannequin',4.1,'Wide, straight, still. No music','Eyes shut, Dry Eye Eel leans in, very slowly, to bite a gummy bear that is not there. Behind the crab the middle mannequin turns its head. BANG. The crab is spaghetti. Dry Eye Eel is still leaning.',say='SOUND: nothing. A click. BANG. A wet slump.',vo=[],
  crab=c8,eel=e8,shr=s8,boom=dict(t=HIT,at=CP,mz=(-1.15,1.05,1.5),k=HEAP,dz=.0),cam=dict(at=(0,-2.75,1.30),look=(0,1.0,1.02),lens=23,fstop=9,focus=(0,.6,1.1),shake_at=[HIT],shake=.012),board=[.7,1.6,2.9,4.0])
# 9
S('Grand theft gummy',2.4,'Shrimp Detective, medium','He is wearing a tracksuit. He puts the gun down and tells us what this was.',say='SHRIMP DETECTIVE: Grand theft gummy.',vo=[('s1',.30)],
  shr=lambda t:dict(at=MAN,yaw=14,z=PZ,turn=8-16*ramp(t,.05,.25),gun=1-ramp(t,1.75,.4),to=(-.5,-.3,.55),face=dict(blink=max(0,1-abs(t-1.9)/.09))),piles=[dict(at=CP,k=HEAP)],cam=dict(at=(-1.42,-.35,1.55),look=(-1.52,1.6,1.56),lens=30,fstop=5,focus=(-1.6,1.4,1.6)),board=[.9])
# 10
def e10(t,E): r=ramp(t,.25,.55); ch=.16*(.5-.5*cos((t-.9)*13))*(.9<t<1.75); return dict(put=(*EY,-62),body=dict(lean=30*(1-r)+3),pitch=46*(1-r)-4*r,head=(.34*(1-r)+.02,-.04*(1-r)+.27*r,0),lid=1.,low=.3,open=max(.75*(1-ramp(t,.05,.2)),ch,.10*(t<1.1)),swallow=None if t<2.9 else 1-(t-2.9)*1.8)
S('Crab',3.1,'Close on Dry Eye Eel','Eyes still shut, he comes up with a mouthful, slurps it in, and chews.',say='EEL: Crab.',vo=[('e4',1.95)],
  eel=e10,noodles=dict(t0=.75,t1=1.35),piles=[dict(at=CP,k=HEAP)],cam=dict(at=[[0,(.42,-1.15,1.20)],[.3,(.42,-1.15,1.20)],[.8,(.58,-.95,1.58)],[9,(.58,-.95,1.58)]],look=[[0,(.75,.35,1.12)],[.3,(.75,.35,1.12)],[.8,(1.28,.35,1.56)],[9,(1.28,.35,1.56)]],lens=30,fstop=4.5,focus=(1.1,.30,1.5)),board=[.5,2.3])
# 11
def e11(t,E): u=ramp(t,.1,2.); return dict(put=(.95,.30,-58),body=dict(lean=44+6*u),pitch=40,head=(.30+.10*u,-.16-.03*u,0),lid=1.,low=.3,open=.15+.6*u)
S('The book',2.1,'Card','Volume 3 stands in front of the spaghetti. Dry Eye Eel, eyes shut, is about to bite it.',say='MUSIC: one last sting.',vo=[],sup=[],
  world=dict(book=((.02,-.62,0.),-.10,-.06,1.)),eel=e11,piles=[dict(at=(-.42,.10),k=HEAP,flip=True)],cam=dict(at=[[0,(0,-2.55,.62)],[2.1,(0,-2.45,.62)]],look=(.12,-.3,.50),lens=29,fstop=9,focus=(.02,-.6,.4)),board=[1.2])
SHOTS=S.L
