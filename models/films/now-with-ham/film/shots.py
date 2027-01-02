"""NOW WITH HAM as data: a musical ad for Chez Bernard and for Volume 3. 24 pictures a second, metres. b Bernard, s Shrimp Detective;
Gold Suit Man loses parts: g whole, k without his left arm, l the same while the left leg goes, j without both. Shots 1 to 7 are beats of the song (beats.py), so every cut sits on the beat. The song stops for good in the middle of shot 7.
say: what is heard, for the storyboard. sup: the yellow words (from, to, words, style)."""
import math
from mathutils import Vector, Matrix
from beats import *
from acting import *
import place as PL
Tr=Matrix.Translation; RO=PL.R_; S_=[]; _b=[0]
def SH(name,size,what,say='',sec=None,beats=None,**k):
    d=dict(id=f'S{len(S_)+1:02d}',name=name,size=size,what=what,say=say,**k); d.setdefault('sup',[])
    if beats: d['beat']=_b[0]; d['s']=beats*BT; _b[0]+=beats
    else: d['s']=sec
    d.setdefault('board',[d['s']*.5]); S_.append(d)
CAM=at_(0,-4.5,1.6); GR={'grin':1.,'smile':.3}; TX,TY=PL.T2; DISH=V((TX+.02,TY-.08,PL.TH+.022))
bob=lambda t,b0=0,k=1.:(lambda b:dict(hip=(.05*k*sin(b*pi),0,-.03-.05*k*math.exp(-(b%1)*3)),pelvis=(0,-5*k*sin(b*pi),0),chest=(-2+3*k*math.exp(-(b%1)*3),4*k*sin(b*pi),0),knee=.4))(b0+t/BT)
B=lambda x,y,yaw=0,**k:P(x,y,yaw,**{**dict(look=CAM,face={'frown':.25},dance=lambda t:bob(t)),**k})
G=lambda x,y,yaw=0,**k:P(x,y,yaw,**{**dict(look=CAM,face=GR,dance=lambda t:bob(t,.5)),**k})
GUEST=lambda **k:P(*PL.SEAT,0,**{**dict(look=at_(PL.T2[0],PL.T2[1]-.05,.72),dance=seat(.56,.93,y=.06,chest=lambda t:(9,0,0)),plant=False,floor=False,hands=KH((0,TABLE))),**k})
ARM=lambda R,wob=None:PL.put(R,PL.part('armL',PL.JAZZ,'arm'),lambda t:Tr((*PL.T1,PL.TH))@RO(.35,'Z')@(RO(wob(t),'Y') if wob else Matrix())@PL.UPRIGHT)
SPOT=lambda to,w=1700,size=17,**k:(lambda R:PL.follow(R,to,w,size,**k))
WIDE=H(.62,.20,.16,(1,.3,.45),(-.1,.9,.5),2,(.5,-.5,-.9)); HIGH=H(.44,.12,.50,(.45,.1,1),(0,1,.1),0,(1,-.05,-.3)); HIPS=H(.20,.06,-.34,(-.6,.5,-.5),(-.3,-.6,-.6),20,(1,-.4,.0)); STUMP=H(.46,.50,.06,(.5,1,0),(0,0,-1),10,(.6,-.1,-.5)); JZ=H(.36,.20,.34,(.25,.1,1),(-.1,1,.1),-4,(1,-.05,-.4)); WAVE=lambda b=2.:(lambda t:dict(JZ,at=(.36+.09*sin(t/BT*pi*b),.20,.34),dir=(.25+.55*sin(t/BT*pi*b),.1,1)))
SHOW=H(.46,.34,.04,(.75,.7,.25),(-.1,.3,1),4,(.5,-.5,-.9))
# ------------------------------------------------------------------ the song
SH('Chez Bernard!','Wide, crash zoom','Dark. A spotlight hits Bernard, who owns the place and takes it very seriously. On the next beat Gold Suit Man pops out from behind him.','BERNARD, singing: Chez Bernard! Now with HAM!',beats=4,
   sup=[(0.05,at(1.9),'CHEZ BERNARD','sell'),(at(2),at(4),'NOW WITH HAM!','sell')],who=dict(b=B(-.20,.25,lips=1.7,face={'aa':.08,'frown':.45},hands=KH((0,HIGH),(at(1.9),WIDE)),look=at_(0,-4,1.5)),g=G(.10,.95,look=CAM,lips=0,move=lambda t:(.78*smooth((t-at(1.9))/.22),.45*smooth((t-at(1.9))/.22),0),hands=KH((0,HANG),(at(2),JZ))),s=GUEST(hands=KH((0,TABLE)))),
   do=[SPOT((-.05,.2,1.25),[[0,0],[.04,2100]],24)],cam=dict(at=[[0,(.0,-4.4,1.5)],[.30,(-.05,-2.45,1.50)],[at(4),(.02,-2.25,1.48)]],look=[[0,(-.1,.2,1.45)],[at(4),(.06,.2,1.46)]],lens=24,focus=(0,.2,1.5)),board=[at(1.),at(3.2)])
def droop(hand):
    """a noodle that stands up for half a beat, and gives up"""
    def fn(t):
        h=V(hand(t)); u=smooth((t-.33)/.32); L=.60; n=22; P=[]; p=h.copy(); a=pi/2
        for i in range(n+1):
            q=i/n; P.append(tuple(p)); a=pi/2-u*min(1,q*3.)*pi*.99+.05*sin(t*30)*q*(1-u)+u*max(0,q-.38)*2.1*sin(q*15+t*5); p=p+V((cos(a),-.25*cos(a),sin(a)))*(L/n)
        return P
    return fn
SH('Noodles flop!','Close-up','One noodle, straight up. It gives up, all by itself. He has lost a lot of money on these.','BERNARD, singing: Noodles flop! SOUND: a sad trombone.',beats=2,
   sup=[(0,at(2),'NOODLES FLOP!','topright')],who=dict(b=B(-.22,.2,lips=1.6,face={'frown':1.,'disgust':.55},look=at_(.35,-.55,1.50),hands=KH((0,dict(L=H(.40,.34,.02,(-.1,.4,1),(-.6,-.4,.2),62,(.8,-.1,-.7)),R=HANG))))),
   do=[SPOT((-.1,.2,1.4),1700,24),lambda R:PL.Noodle(R,droop(lambda t:R.A['b'].grip('Left',t).translation+V((0,-.01,.05))),rad=.0095)],cam=dict(at=[[0,(.10,-1.42,1.62)],[at(2),(.10,-1.30,1.60)]],look=(.12,.1,1.50),lens=27,focus=(-.1,-.15,1.5)),board=[at(1.55)])
SH('Ham does not!','Low, on the table','KLONK. Gold Suit Man takes off his own arm and plants it on the table. It stands. He is made of ham.','BERNARD, singing: Ham does not! SOUND: KLONK.',beats=2,
   sup=[(at(.5),at(2),'HAM DOES NOT!','top')],who=dict(k=G(2.02,.78,-34,look=at_(1.42,-1.0,1.25),hands=KH((0,dict(R=HIPS,L=STUMP)))),b=B(.55,.62,18,lips=1.6,face={'aa':.08,'frown':.3,'brow_up':.3},look=at_(1.42,.1,1.15),hands=KH((0,dict(L=H(.34,.40,.02,(.75,.6,.25),(-.1,.3,1),4,(.5,-.5,-.9)),R=HIPS))))),
   do=[SPOT((1.35,.35,1.15),1800,30),lambda R:PL.put(R,PL.part('armL',PL.JAZZ,'arm'),lambda t:Tr((*PL.T1,PL.TH+.5*(1-smooth(t/.14))))@RO(.35,'Z')@PL.UPRIGHT)],thud=[.14],cam=dict(at=[[0,(1.05,-1.25,.98)],[at(2),(1.08,-1.12,.98)]],look=(1.28,.4,1.26),lens=21,focus=(1.42,.1,1.)),board=[at(1.2)])
SH('Business is good!','Medium','He has one arm left and could not be happier. He waves with it. So does the other one, on the table. His teeth go TING.','GOLD SUIT MAN: Business is good! SOUND: ting.',beats=4,
   sup=[(at(.3),at(4),'BUSINESS IS GOOD!','sell')],who=dict(k=G(.62,.05,-34,lips=1.3,face={'grin':1.2},hands=KH((0,dict(R=WAVE(),L=STUMP))),look=at_(.9,-3,1.5),dance=lambda t:bob(t,0,1.1)),s=GUEST()),
   do=[SPOT((1.0,.1,1.2),1700,24),lambda R:ARM(R,lambda t:.24*sin(t/BT*pi*2))],cam=dict(at=[[0,(1.0,-2.0,1.26)],[at(4),(.98,-1.72,1.26)]],look=(.95,.1,1.28),lens=27,focus=(.8,.05,1.3)),board=[at(2.4)])
KIC=lambda c,d=.42:(lambda t:sin(pi*min(1,max(0,(t-c+d/2)/d))))
def can(b0,S,ks,**f0):
    """the can-can: kicks of leg S at the beats ks"""
    def go(t):
        q=max(KIC(at(k-b0))(t) for k in ks); d=bob(t,b0,.5); d['feet']={S:(.30*q,.62*q,1.12*q,0,50*q)}; d['hip']=(d['hip'][0],-.05*q,d['hip'][2]); d['chest']=(-9*q,0,0); return d
    return go
ARMOVER=H(.50,.06,.14,(1,.1,.0),(0,-.2,-1),16,(.2,-.4,-1))
LEGM=lambda t:Tr(V((.55,-.55,1.15)).lerp(V((.86,-1.50,1.58)),smooth((t-at(2.2))/at(1.2))))@RO(.5,'Z')@RO(-.9+3.2*(t-at(2.2)),'Y')
SH('Arm or leg! Cold or hot!','Full','The big dance number. They kick. On the second kick his leg comes off and flies at the camera. He does not mind.','BERNARD, singing: Arm or leg! Cold or hot!',beats=4,
   sup=[(0,at(2),'ARM OR LEG!','top'),(at(2),at(4),'COLD OR HOT!','sell')],who=dict(b=B(-.42,.25,0,lips=1.6,face={'aa':.08,'frown':.4},dance=can(12,'Right',(13,15)),hands=KH((0,dict(L=ARMOVER,R=WIDE)))),l=G(.48,.25,-12,dance=can(12,'Left',(13,14.3)),hands=KH((0,dict(R=ARMOVER,L=STUMP)))),s=GUEST()),
   do=[SPOT((0,.2,1.1),1700,30),ARM,lambda R:lose(R,'l',at(2.25)),lambda R:PL.put(R,PL.part('legL',name='leg'),LEGM,lambda t:t>=at(2.25))],cam=dict(at=[[0,(.05,-3.1,.92)],[at(4),(.05,-2.9,.95)]],look=(.03,.2,1.20),lens=24,focus=(0,.2,1.2),fstop=11),board=[at(1.),at(3.1)])
def lose(R,w,t0):
    import man as MN; h=R.A[w].p
    for f in R.fr:
        for o in h.parts.values(): o.hide_render=False
        MN.gone(h,R.T(f)>=t0)
        for o in h.parts.values(): o.keyframe_insert('hide_render',frame=f)
def held(R,w,bot,d,up=(0,0,1)):
    """a leg held with its ham end at bot (a function of the time), pointing along d(t)"""
    o=PL.part('legL',name='leg')
    def M(t): x=V(d(t)).normalized(); z=V(up(t) if callable(up) else up); z=(z-x*z.dot(x)).normalized(); return Tr(V(bot(t)))@Matrix((x,z.cross(x),z)).transposed().to_4x4()
    return PL.put(R,o,M)
SPIN=lambda t:360*smooth(t/at(3.4))-18
def W(a,p): return lambda t:(lambda c:V((c[0],c[1],0))+RO(math.radians(a['yaw'](t)),'Z')@V(p))(a['at'](t))
SWAY=lambda t:.11*sin(t/BT*pi/1.)*(1 if t<9 else 0)
SH('Never, never','Medium, spinning','Bernard waltzes off with the leg, cheek to ham. Behind them, what is left of Gold Suit Man hops along.','BERNARD, singing: Ham will never, never...',beats=4,
   sup=[(0,at(4),'NEVER, NEVER','top')],who=dict(b=B(-.25,.35,-16,lips=1.5,face={'aa':.05,'smile':.9,'blink':[[0,1.],[9,1.]],'brow_up':.8},look=at_(.25,-1.1,1.9),hands=KH((0,dict(L=H(-.16,.43,.10,(-.9,.2,.3),(0,-1,0),34,(1,-.1,-.5)),R=H(.30,.42,-.16,(-.5,.7,.2),(-.8,-.3,0),40,(.8,-.3,-.6))))),lean=lambda t:(0,0),move=lambda t:(SWAY(t),0,0)),j=G(.80,.95,-30,hands=KH((0,dict(R=WAVE(1.),L=STUMP))),move=lambda t:(.11*t/BT-.05,0,.16*abs(sin((t/BT)*pi))),plant=False,floor=False),s=GUEST()),
   do=[SPOT((.25,.4,1.2),1900,31),ARM,lambda R:held(R,'b',lambda t:V((-.56+SWAY(t),-.16,1.50)),lambda t:(.02-.9*SWAY(t),.42,-1),up=(-.2,-1,-.3))],cam=dict(at=[[0,(-.62,-2.10,1.74)],[at(4),(.42,-2.05,1.80)]],look=(.12,.3,1.36),lens=26,focus=(-.1,.1,1.5)),board=[at(2.)])
LAND=lambda t:smooth((t-.05)/.30)
DIPB=lambda t:V((-.62,1.05,1.28)).lerp(V((TX+.90,TY-.48,PL.TH+.40)),LAND(t)); DIPD=lambda t:V((-.5,.05,.9)).lerp(V((-.66,.44,-.31)),LAND(t))
BOWS=lambda **k:B(-.24,1.32,-62,**{**dict(look=looks((0,(-.9,-1.6,2.2)),(at(1.9),(TX,TY+.5,1.3))),hands=lambda t,a:(lambda M:{'Left':dict(at=V(M(t))+V((-.16,.10,-.05)),dir=V((-.3,-.9,.2)),palm=V((0,.1,1)),grip=28,pole=V((.5,.6,-.7))),'Right':dict(at=V(M(t))+V((.03,.02,-.07)),dir=V((-.9,-.3,.1)),palm=V((0,.1,1)),grip=28,pole=V((.6,-.5,-.6)))})(DIPB),dance=lambda t:dict(hip=(0,0,-.05),chest=(22*LAND(t),0,0),knee=.4)),**k})
LAMP=[[0,(-.28,1.4,1.32)],[at(1.35),(-.28,1.4,1.25)],[at(1.75),(TX-.02,TY+.5,1.12)]]
SH('FLOP!','Wide','He dips the leg across the nearest table for the big last note. The spotlight follows the shoe... and finds the only guest. The music stops.','BERNARD, singing: FLOOOP! Then no sound at all.',beats=4,
   sup=[(0,at(1.45),'FLOP!','sell')],who=dict(b=BOWS(lips=1.6,face={'aa':[[0,0],[.10,.5],[at(1.4),.5],[at(1.7),0]],'frown':[[0,.5],[at(1.5),.5],[at(2),0]],'shock':[[0,0],[at(1.8),0],[at(2.1),.5]]}),s=GUEST(look=looks((0,(TX+.1,TY-.1,.95)),(at(2.6),(-.5,1.2,1.5))),face={'frown':.5})),
   do=[PL.bib,SPOT(LAMP,1700,[[0,19],[at(1.35),17],[at(1.75),18]]),lambda R:PL.plate(DISH-V((0,0,.02)),.24),lambda R:held(R,'b',DIPB,DIPD)],cam=dict(at=[[0,(-.95,-1.55,1.50)],[at(4),(-.97,-1.42,1.50)]],look=(-.95,1.5,1.16),lens=29,focus=(-1.3,1.6,1.2)),board=[at(1.),at(2.5)])
# ------------------------------------------------------------------ the crime
LEG0=lambda R:held(R,'b',lambda t:DIPB(9),lambda t:DIPD(9))
GUN=lambda to:(lambda t,a:(lambda c:{'Right':__import__('shrimp').aim_hand(V((TX-.02,TY+.18,1.045)),to,ext=.06,pole=(-1,.1,-.7)),'Left':dict(at=V((TX+.20,TY+.26,PL.TH+.05)),dir=V((-.3,-1,0)),palm=V((0,0,-1)),grip=20,pole=V((.8,.3,-.4)))})(a.chest(t)[0]))
def DRAW(t,a):
    """the right hand goes under the table, and comes back with a gun that points at the leg and never at himself"""
    T0=KH((0,TABLE))(t,a); G1=GUN(HEARTL)(t,a); L=dict(at=V((TX-.10,TY+.50,.66)),dir=V((.55,-.8,.05)),palm=V((-.1,.0,-1)),grip=60,pole=V((-1,.1,-.5))); u=smooth((t-.98)/.26); v=smooth((t-1.34)/.30); o={}
    for S_n,mid in(('Right',L),('Left',None)):
        p,q=T0[S_n],G1[S_n]; mx=lambda x,y,w:{k:(x[k]+(y[k]-x[k])*w if k=='grip' else V(x[k]).lerp(V(y[k]),w)) for k in('at','dir','palm','pole','grip')}; o[S_n]=mx(mx(p,mid,u),q,v) if mid else mx(p,q,v)
    return o if v<1 else G1
HEARTL=V((TX+.66,TY-.20,PL.TH+.36))
def gun(R,shots=(),frm=-9,till=99):
    import shrimp as S, noir as N, food as FD; a=R.A['s']; g=S.revolver(); st=N.star()
    for f in R.fr:
        t=R.T(f); M=S.gun_matrix(a,t); R.key(g,M,f); on=[b for b in shots if 0<=t-b<.085]; R.key(st,M@Tr(S.MUZZLE)@RO(f*1.3,'Y'),f,1. if on else .6); R.hide(st,bool(on),f); R.hide(g,frm<=t<till,f)
    for i,b in enumerate(shots): M=S.gun_matrix(a,b); mz=M@S.MUZZLE; d=M.to_3x3()@V((0,-1,0)); FD.flash(R.fr,R.T,b,mz+d*.10,160); FD.puff(R.fr,R.T,b+.03,mz+d*.08,.17,6,3+i,(.75,.75,.78),life=1.1)
SH('No spaghetti','Close-up','Shrimp Detective, with a napkin in his collar and a shoe on his plate. The camera stands still for the first time. The gun comes up. Click.',"SHRIMP DETECTIVE: No spaghetti. That's a crime.",sec=2.5,
   who=dict(s=GUEST(look=looks((0,(TX+.0,TY-.1,.9)),(1.0,(TX+.2,-1.5,1.35))),face={'frown':.75,'aa':0},hands=DRAW,dance=seat(.56,.93,y=.06,chest=lambda t:(6,0,38*smooth((t-1.30)/.34))))),
   do=[PL.bib,SPOT((TX,TY+.6,1.2),1500,18),lambda R:PL.plate(DISH-V((0,0,.02)),.24),LEG0,lambda R:gun(R,frm=1.34)],cam=dict(at=(TX+.06,TY-1.42,1.28),look=(TX+.06,TY+.6,1.20),lens=32,focus=(TX,TY+.5,1.3),hand=0.),board=[.5,2.2])
def melt(R,t0,hide=True):
    """the leg turns to spaghetti over Bernard's arms and on the plate"""
    import spag, food as FD
    s=spag.Spag(None,(DISH.x,DISH.y),t0,R=.215,H=.155,n=330,k=34,floor=DISH.z,seed=5,meat=4,still=True,rad=.0062)
    for o in [s.o,s.core,s.cap,s.leaf]+[m[0] for m in s.meat]:
        for f in R.fr: R.hide(o,R.T(f)>=t0,f)
    tk=s.tick; PL.drape(R,'b',t0,n=300)
    return s
def shoe(R,M,on=lambda t:True):
    import bpy, numpy as np; o=PL.part('legL',name='shoe'); me=o.data; ms=[i for i,m in enumerate(me.materials) if m and 'shoes' in m.name.lower()]; import bmesh; b=bmesh.new(); b.from_mesh(me); q_=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(.60,0,0),plane_no=(1,0,0),clear_inner=True); bmesh.ops.holes_fill(b,edges=[e for e in q_['geom_cut'] if isinstance(e,bmesh.types.BMEdge)],sides=0); b.to_mesh(me); b.free(); XX=np.array([tuple(v.co) for v in me.vertices]); print('shoe box',XX.min(0),XX.max(0)); c=(XX.min(0)+XX.max(0))/2; me.transform(Tr(-V(c))); return PL.put(R,o,M,on)
SHM=lambda t:Tr(DISH+V((.115,-.01,.195)))@RO(-.25,'Z')@RO(.42,'Y')@RO(pi/2,'Y')
HOLD=lambda up=0.:(lambda t,a:frame_hands(a,t,dict(Left=H(.16,.42,-.12+up,(-.2,1,.15),(0,-.1,1),14,(.9,-.3,-.7)),Right=H(.16,.42,-.12+up,(-.2,1,.15),(0,-.1,1),14,(.9,-.3,-.7)))))
SH('Now it flops','Two-shot','BANG. He shoots the ham, not the man. The leg turns back into spaghetti in the owner\'s arms.','SOUND: BANG. A long, wet flop.',sec=1.5,
   who=dict(b=BOWS(hands=None,face={'shock':[[0,.5],[.3,.5],[.5,1.]]},look=looks((0,(TX,TY+.6,1.4)),(.45,(-1.0,.2,1.25)))),s=GUEST(look=at_(TX+.5,TY-.1,1.0),face={'frown':.7},hands=lambda t,a:GUN(HEARTL)(t,a) if t<.85 else KH((0,TABLE))(t,a),dance=seat(.56,.93,y=.06,chest=lambda t:(6,0,38)))),
   do=[PL.bib,SPOT((TX+.45,TY+.3,1.1),1700,24),lambda R:PL.plate(DISH-V((0,0,.02)),.24),lambda R:held2(R,.36),lambda R:gun(R,[.30],till=1.05),lambda R:melt(R,.36),lambda R:shoe(R,SHM,lambda t:t>=.36)],thud=[.30],cam=dict(at=(-.93,-.95,1.42),look=(-.91,1.5,1.14),lens=25,focus=(-1.1,1.5,1.1),hand=0.),board=[.335,1.42])
S_[-1]['who']['b']['hands']=lambda t,a:(BOWS()['hands'](t,a))
def held2(R,t1):
    import bpy; o=held(R,'b',lambda t:DIPB(9),lambda t:DIPD(9))
    for f in R.fr: R.hide(o,R.T(f)<t1,f)
SH('NOOOOO!','Extreme close-up','The band comes back for one huge last chord. Bernard sings it.','BERNARD, singing, very high: NOOOOOO!',sec=1.7,
   sup=[],who=dict(b=B(-.42,1.60,-12,look=at_(-.5,-.6,2.15),lips=0.,jaw=0.,face={'oo':[[0,.1],[.12,.55],[1.38,.55],[1.6,.3]],'aa':[[0,.1],[.12,1.05],[1.38,1.05],[1.6,.2]],'shock':.6,'wince':0,'brow_up':1.,'frown':0},hands=HOLD(.10),dance=lambda t:dict(hip=(0,0,-.03),chest=(-9,0,0),knee=.4))),
   do=[SPOT((-.42,1.5,1.5),1900,24),lambda R:PL.drape(R,'b',n=340)],cam=dict(at=[[0,(-.50,-.35,1.34)],[.35,(-.50,.46,1.40)],[1.7,(-.50,.56,1.41)]],look=(-.44,1.5,1.50),lens=22,focus='b',fstop=8),board=[.9])
SH('Now with spaghetti','Medium close-up','He twirls a forkful off his plate. Dinner.','SHRIMP DETECTIVE: Now with spaghetti.',sec=1.6,
   who=dict(s=GUEST(look=at_(TX+.06,-1.6,1.3),face={'smile':.6,'frown':.25},hands=lambda t,a:frame_hands(a,t,dict(Right=H(.25+.012*sin(t*8.5),.30,.12+.012*cos(t*8.5),(-.3,.5,.7),(-.6,-.6,0),52,(.9,-.2,-.6)),Left=TABLE)))),
   do=[PL.bib,SPOT((TX,TY+.5,1.15),1500,20),lambda R:PL.plate(DISH-V((0,0,.02)),.24),lambda R:melt0(R),lambda R:shoe(R,SHM),lambda R:forkful(R)],cam=dict(at=(TX+.06,TY-1.42,1.28),look=(TX+.06,TY+.6,1.20),lens=32,focus=(TX,TY+.5,1.3),hand=0.),board=[.8])
def melt0(R):
    import spag; return spag.Spag(None,(DISH.x,DISH.y),-9,R=.215,H=.155,n=330,k=34,floor=DISH.z,seed=5,meat=4,still=True,rad=.0062)
def forkful(R):
    import numpy as np, shrimp as S; from base import mesh; fk=PL.fork(); a=R.A['s']; r=np.random.default_rng(4); L=[]
    for i in range(9): th=np.linspace(0,2*pi*2.2,30)+r.uniform(0,6); q=.017+.007*r.random(); L.append(np.c_[q*np.cos(th),q*np.sin(th),.080+.024*np.linspace(-1,1,30)*(1 if i%2 else -1)])
    for i in range(6): x,y=r.normal(0,.010,2); ln=r.uniform(.10,.20); v=np.linspace(0,1,30); L.append(np.c_[x+.010*np.sin(v*6+i),y+.008*np.sin(v*5),.070-ln*v*0+0*v]); L[-1]=np.c_[L[-1][:,:2],np.full(30,.07)]; L[-1]=L[-1]+np.c_[0*v,0*v,0*v]
    P,F=S.tubes(L[:9],np.full((9,30),.0055),7); o=mesh('twirl',P,F.tolist(),PL.noodle_mat()); o.parent=fk
    for f in R.fr: t=R.T(f); M=a.grip('Right',t); R.key(fk,Tr(M.translation)@RO(-.15,'X')@RO(.35,'Y')@RO(-t*8.5,'Z'),f,1.7)
# ------------------------------------------------------------------ the book
SH('The book','Insert','Volume 3, next to the spaghetti. Gold Suit Man hops up, sees what became of his leg, and grins at us. TING.','MUSIC: one last sting. Then a ting.',sec=2.2,
   sup=[(0,2.2,'Motion data: mocap.cs.cmu.edu|NSF EIA-0196217','creditleft')],who=dict(j=G(-.55,2.15,-10,look=looks((0,(TX+.3,TY-.3,.95)),(.95,(TX+.4,-3.,1.45))),hands=KH((0,dict(R=WAVE(1.),L=STUMP))),plant=False,floor=False,move=lambda t:(.95*(1-smooth(t/.52)),0,.17*abs(sin(min(t,.92)/.46*pi))+.05*abs(sin(t/BT*pi/2))*smooth((t-.9)/.2))),),
   do=[SPOT((TX+.35,TY+.1,1.15),1700,24),lambda R:PL.plate(DISH-V((-.26,.06,.02)),.24),lambda R:melt1(R),lambda R:shoe(R,lambda t:Tr(V((.26,-.06,0)))@SHM(t)),lambda R:PL.book((TX-.19,TY+.02,PL.TH+.004),.10,-.07,.76)],cam=dict(at=[[0,(TX+.20,TY-1.50,1.18)],[2.2,(TX+.20,TY-1.40,1.16)]],look=(TX+.20,TY+.1,1.10),lens=28,focus=(TX,TY,1.),fstop=11),board=[1.65])
def melt1(R):
    import spag; return spag.Spag(None,(DISH.x+.26,DISH.y-.06),-9,R=.215,H=.155,n=330,k=34,floor=DISH.z,seed=5,meat=4,still=True,rad=.0062)
VO={'Business is good!':[('k_business',.02)],'No spaghetti':[('s_nospag',.06),('s_crime',1.28)],'NOOOOO!':[('b_no',0.)],'Now with spaghetti':[('s_nowspag',.22)]}
for x in S_[:6]: x['set']=dict(light=.02)
SHOTS=S_; START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*FPS)/FPS
for x in S_:
    if x['name'] in VO: x['vo']=VO[x['name']]
    elif 'beat' in x: x['vo']=[('b_song',-START[x['id']])]
if __name__=='__main__':
    print(len(S_),round(TOTAL,2)); [print(x['id'],x['name'],round(x['s'],2),round(START[x['id']],2)) for x in S_]
