"""DENNIS, ATTORNEY AT LAW, a commercial. A local TV ad for a lawyer who eats the evidence, and then Shrimp Detective. 24 pictures a second, metres and seconds.
d Dennis the moth, hero Shrimp Detective. sup=[(t0,t1,words,style)] are the words on the picture; supers.py draws them."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; Q_=Quaternion; NQ=Q_()
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]; F=lambda x=-1.2,w=40:[((x,-1.6,2.6),(0,.9,1.5),1.6,w,(1,.95,.88))]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**dict(dict(set='law',fill=F()),**k))); S_[-1].setdefault('board',[sec*.5])
sh=lambda t,a=1.:a*sin(t*61)+.6*a*sin(t*97+1); ramp=lambda t,a,d:smooth((t-a)/d); cut=lambda t0,a,b:(lambda t:a if t<t0 else b)
step=lambda t0,a,b:seq([0,a],[t0-.021,a],[t0-.02,b],[9,b])
def D(at,yaw=0,**k): d=P(at,yaw,t0=1.0,time=.35,lean=lambda t:(3+sin(t*1.5),0),blinks=[]); d.update(k); return d
flapping=lambda t:18*sin(t*22)
hip=lambda S:H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4))
wide=lambda **k:dict(aa=seq([0,.8],[9,.8]),**k)
# 1. a lawyer, on local TV
A0=(0,.9); arr=lambda t:smooth((t-.05)/.28)
SH('Attorney at law',1.75,'Low angle, crash zoom','The camera flies at Dennis as his wings snap open in front of the judge\'s bench. He points straight at you.',blur=.3,say='DENNIS: Did you do it?',vo=[('d1',.30)],sup=[(.08,1.8,'DENNIS|ATTORNEY AT LAW','sell')],
   d=D(A0,-2,look=at_(-.3,-1.6,.9),lean=lambda t:(-4+sh(t,.5),0),wing=lambda t:(1-arr(t),10*arr(t)+6*sin(t*20)),hands=hands(R=H(lambda t:mix([.27,.12,-.36],[.20,.60,-.20],arr(t)),lambda t:mix([.1,.1,-1],[-.28,1,.0],arr(t)),(0,-.2,-1),66,point=True,pole=(.9,-.1,-.6)),L=hip('L')),face=wide(perk=seq([0,1.],[9,1.]),smile=seq([0,.4],[9,.4]))),
   cam=dict(at=[[0,(-.9,-3.6,.40)],[.45,(-.30,-.40,.85)],[2.,(-.27,-.30,.85)]],look=[[0,(0,2.,2.4)],[.45,(.02,1.2,1.42)],[2.,(.02,1.2,1.43)]],lens=[[0,24],[.45,15.5],[2.,15.5]],roll=seq([0,9],[.45,-9],[2.,-6]),shake_at=[.45],shake=.02,fstop=11,focus='d'),board=[1.0])
# 2. the whisper
SH('Can they prove it?',1.6,'Extreme wide close-up','He shoves his whole face at the lens and whispers behind his hand. His antennae stand up.',blur=.25,say='DENNIS: Can they prove it?',vo=[('d2',.15)],sup=[(.15,1.6,'CAN THEY|PROVE IT?','sell')],
   d=D((0,.75),0,look=at_(0,-1.,1.5),lean=lambda t:(17*ramp(t,.0,.15)+sh(t,.4),0),wing=lambda t:(.45,6),hands=hands(R=H([.20,.34,.10],(-.10,.25,1),(-1,.35,.1),6,pole=(.9,-.1,-.6))),face=dict(aa=seq([0,.45],[9,.45]),smile=seq([0,.5],[9,.5]),perk=seq([0,0],[.2,1.2],[9,1.2]))),
   cam=dict(at=[[0,(.05,-.60,1.62)],[.18,(.05,-.16,1.50)],[1.7,(.05,-.12,1.50)]],look=[[0,(0,.8,1.60)],[.18,(0,.8,1.71)],[1.7,(-.01,.8,1.75)]],lens=[[0,20],[.18,17],[1.7,16]],roll=seq([0,-8],[.18,8],[1.7,4]),shake_at=[.18],shake=.015,fstop=13,focus='d'),board=[.8])
# 3. before and after
C3=.95; MK=(-.42,.55); MZ=1.06+.201*1.25
SH('Exhibit A',1.9,'Close, straight on','A ski mask on a dummy, and Dennis standing politely beside it. Then the same picture again, a second later.',vo=[],say='SOUND: chomp.',sup=[(.0,C3,'BEFORE','title'),(C3,1.9,'AFTER','title')],
   world=dict(mask=dict(at=MK,stand=(-1.04,.80),s=1.25,t0=C3,bites=[(MK[0]+.10,.42,MZ+.06,.17),(MK[0]-.09,.42,MZ+.06,.15),(MK[0],.45,MZ+.20,.20),(MK[0]+.07,.66,MZ+.06,.18),(MK[0]-.07,.66,MZ+.08,.18),(MK[0]+.02,.43,MZ-.05,.09),(MK[0]-.12,.55,MZ-.03,.08),(MK[0]+.13,.55,MZ-.06,.09)])),
   d=D((.20,.80),0,look=lambda t:(V((-.42,.55,1.45)) if t<C3 else V((-.1,-1.6,1.45)),.55),wing=lambda t:(.80,4),hands=hands(L=H([.12,.24,-.28],(-1,.2,-.1),(0,-.2,-1),18),R=H([.10,.26,-.26],(-1,.2,-.1),(0,-.2,-1),18)),face=dict(smile=step(C3,.35,.5),puff=step(C3,0,.75),chewL=[[0,0],[C3-.02,0]]+[[C3+.14*i,(1.,0)[i%2]] for i in range(9)],belly=step(C3,0,.35),eyes_right=step(C3,.9,0),perk=step(C3,1.,.2),shock=step(C3,.5,0))),
   cam=dict(at=(-.10,-1.05,1.46),look=(-.10,.7,1.42),lens=25,fstop=8,focus=(-.3,.5,1.4)),board=[.5,1.5])
# 4. faster
C4=.62
SH('Exhibit B',1.3,'Close-up from below, tilted','A crowbar, held like corn on the cob. Then most of a crowbar is gone.',vo=[],say='SOUND: crunch.',sup=[(.0,C4,'BEFORE','title'),(C4,1.3,'AFTER','title')],
   world=dict(bar=dict(t0=C4)),
   d=D((0,.75),0,look=lambda t:(V((.1,-.8,1.2)),.7),lean=lambda t:(6,0),wing=lambda t:(.35,8),hands=hands(L=H([.20,.30,.13],(-.15,.3,1),(-.1,-1,.2),62,pole=(.9,-.1,-.7)),R=H([.20,.30,.13],(-.15,.3,1),(-.1,-1,.2),62,pole=(.9,-.1,-.7))),face=dict(gape=step(C4,1.,0),aa=step(C4,.4,0),puff=step(C4,0,.9),smile=step(C4,0,.3),belly=step(C4,.35,.7),perk=step(C4,1.2,.5),shock=step(C4,.6,0))),
   cam=dict(at=[[0,(.24,-.36,1.24)],[C4-.021,(.24,-.34,1.24)],[C4-.02,(.24,-.36,1.24)],[1.3,(.24,-.34,1.24)]],look=(.0,.8,1.60),lens=20,roll=seq([0,11],[9,11]),fstop=11,focus='d'),board=[.3,1.0])
# 5. the getaway car
C5=.95; CA=(0,1.15); far=lambda t:(V((0,0,0)),NQ) if t<C5 else (V((-1.05,1.0,.34)),NQ)
SH('Exhibit C',3.0,'Wide, then low and rushing in','The getaway car, parked in court. Then what is left of the getaway car, with Dennis on top, wings out and a good deal rounder.',blur=.25,say='DENNIS: No evidence? I ate it!',vo=[('d3',C5+.27)],sup=[(.0,C5,'BEFORE','title'),(C5+.30,3.1,'NO EVIDENCE?|I ATE IT!','sell')],
   world=dict(car=dict(at=CA,turn=90,t0=C5,stand=(-1.38,-.15),bites=[(-.15,1.15,1.25,.80),(-.55,.35,1.05,.45),(.30,.35,1.05,.42),(1.55,.45,.85,.50),(1.80,.95,.95,.45),(-1.75,.50,.90,.52),(-1.6,1.3,1.1,.55),(.95,.25,.98,.22)])),
   d=D((.90,-.05),0,floor=False,plant=False,fling=lambda t:far(t),look=lambda t:(V((-.3,-3,1.5)),.6),lean=lambda t:(0 if t<C5 else -6+sh(t,.5),0),wing=lambda t:(.8,4) if t<C5 else (0,8+8*sin(t*18)),hands=lambda t,a:(H5a if t<C5 else H5b)(t,a),face=dict(aa=step(C5,0,.9),smile=step(C5,.4,.5),belly=step(C5,.7,1.35),perk=step(C5,.4,1.2))),
   cam=dict(at=[[0,(0,-3.3,1.25)],[C5-.021,(0,-3.3,1.25)],[C5-.02,(.9,-3.0,.45)],[C5+.4,(.46,-1.35,.62)],[3.4,(.40,-1.22,.62)]],look=[[0,(0,1.,1.05)],[C5-.021,(0,1.,1.05)],[C5-.02,(0,1.,1.2)],[C5+.4,(-.14,1.,1.33)],[3.4,(-.14,1.,1.35)]],lens=[[0,24],[C5-.021,24],[C5-.02,22],[C5+.4,17],[3.4,17]],roll=seq([0,0],[C5-.021,0],[C5-.02,-4],[C5+.4,8],[3.4,5]),shake_at=[C5+.4],shake=.025,fstop=11,focus=(0,.6,1.3)),board=[.5,2.2])
H5a=hands(L=hip('L'),R=hip('R')); H5b=hands(**{n:H([.52,.12,.46],(.75,.15,.7),(0,1,.35),4,pole=(.4,-.1,-.9)) for n in 'LR'})
# 6. a man walks past
WK=lambda at,yaw,t0,**k:dict(dict(clip='16_15',t0=t0,time=1.,at=at,yaw=yaw,travel=(0,2.),face={},blinks=[]),**k)
SH('Nosy detective',1.6,'Medium','Dennis is still selling. Behind him a man in a trench coat is just walking past, minding his own business.',say='DENNIS: Nosy detective?',vo=[('d5',.20)],sup=[(.15,1.6,'NOSY|DETECTIVE?','sell')],
   world=dict(empty=dict(at=(-1.55,1.55),T=1.66)),
   d=D((-.42,.80),4,look=at_(.1,-2.2,1.4),lean=lambda t:(-2+sh(t,.4),0),wing=lambda t:(.80,4),hands=hands(R=hip('R'),L=H(lambda t:mix([.24,.02,-.38],[.34,.14,.10],smooth((t-.10)/.2)),lambda t:mix([0,0,-1],[.5,-.75,.45],smooth((t-.10)/.2)),(-.2,.3,1),66,pole=(.6,.2,-1))),face=dict(aa=seq([0,.6],[9,.6]),smile=seq([0,.6],[9,.6]),belly=seq([0,1.35],[9,1.35]),perk=seq([0,.9],[9,.9]),eyes_right=seq([0,0],[9,0]))),
   hero=WK((-.05,2.35),90,.2),
   cam=dict(at=[[0,(-.02,-1.25,1.35)],[1.6,(.06,-1.15,1.35)]],look=[[0,(.10,1.2,1.42)],[1.6,(.16,1.2,1.42)]],lens=22,roll=seq([0,-5],[1.6,-3]),fstop=11,focus=(.1,1.6,1.4)),board=[.75])
# 7. the bite
C7=.80
tug=lambda t:0. if t<.15 else min(1.,(t-.15)/.05)*(.5+.5*max(0.,sin((t-.20)*pi/.20))) if t<.60 else .5+.5*smooth((t-.60)/.17)      # clamp, two tugs, and the long pull
SH('He bites it',1.3,'Side on, low','Dennis clamps his teeth on the coat tail and the man stops dead. Then he pulls.',say='SOUND: chomp.',vo=[],sup=[],
   world=dict(coat=dict(t0=C7,pull=.17,tug=tug)),
   d=D((-.33,1.07),90,look=at_(2,1.05,.35),legs=lambda t:dict(Right=(4,8,92,40),Left=(84,8,88)),lean=lambda t:(34+24*smooth(t/.15)-13*max(0,tug(t)-.5) if t<C7 else 51.5-46*smooth((t-C7)/.12)+5*math.exp(-(t-C7)*6)*sin((t-C7)*16),0),wing=lambda t:(.95,3+(14*sin(t*40)*math.exp(-(t-C7)*4) if t>C7 else 0)),hands=hands(L=H([.20,.52,-.70],(0,1,0),(-1,0,0),50,pole=(.6,-.2,-1)),R=H([.20,.52,-.70],(0,1,0),(-1,0,0),50,pole=(.6,-.2,-1))),face=dict(gape=[[0,1.3],[.13,1.3],[.18,.9],[C7-.01,.9],[C7,0]],puff=step(C7,0,.9),belly=seq([0,1.35],[9,1.35]),perk=seq([0,1.2],[9,1.2]))),
   hero=P((.45,1.2),90,look=at_(4,1.2,1.6),lean=lambda t:(1.5-7*max(0,tug(t)-.5) if t<C7 else 1.5+9*sin(min(1,(t-C7)/.5)*pi)*math.exp(-(t-C7)*2),0)),
   cam=dict(at=[[0,(.15,-1.0,.80)],[1.3,(.15,-.90,.80)]],look=(.10,1.2,.98),lens=23,roll=seq([0,6],[9,6]),shake_at=[C7],shake=.02,fstop=11,focus=(0,1.1,1.)),board=[.45])
# 8. the line
SH('Thread count',3.2,'Two-shot','Shrimp Detective looks at the hole, then at us. Dennis goes on chewing.',say="SHRIMP DETECTIVE: Ruining a thread count this high? That's a crime.",vo=[('s1',.32)],sup=[],
   world=dict(coat=dict(t0=-1)),
   d=D((-.55,1.25),16,look=lambda t:(V((.5,1.2,1.55)),.45),lean=lambda t:(1,0),wing=lambda t:(.85,4),hands=hands(L=H([.12,.24,-.28],(-1,.2,-.1),(0,-.2,-1),18),R=H([.10,.26,-.26],(-1,.2,-.1),(0,-.2,-1),18)),face=dict(puff=seq([0,.95],[9,.95]),chewL=[[.16*i,(1.,0)[i%2]] for i in range(22)],belly=seq([0,1.35],[9,1.35]),perk=seq([0,.3],[9,.3]))),
   hero=P((.40,1.10),60,look=looks((0,(-.05,.55,.55)),(.28,(.12,-1.1,1.45)),w=1.),blinks=[2.18],hands=hands(L=H([.24,.02,-.38],(0,0,-1),(-1,0,0),25),R=H([.10,.27,-.16],(-1,.1,-.1),(0,-1,0),30,pole=(.9,.1,-.8)))),
   cam=dict(at=(.10,-1.12,1.23),look=(.03,1.2,1.15),lens=25,fstop=9,focus=(.2,1.1,1.4)),board=[.25,1.5])
# 9. the crime
T6=(-.55,.80); SP=(1.02,1.02); AIM=(T6[0],T6[1],1.40); SY=-math.degrees(math.atan2(SP[0]-T6[0],SP[1]-T6[1])); C9=(.25,-2.05,1.25); HIT=.50
SH('Exhibit D',2.3,'Wide two-shot','BANG.',say='SOUND: BANG.',vo=[],sup=[],
   world=dict(coat=dict(t0=-1,t1=HIT),empty=dict(at=(-1.22,1.25),T=1.66,t0=HIT-.12,to=T6,top=.55,lean=(-.42,.14))),
   d=D(T6,14,look=at_(SP[0]-.1,SP[1]-.55,1.62),wing=lambda t:(.85,6),hands=hands(L=H([.12,.24,-.28],(-1,.2,-.1),(0,-.2,-1),18),R=H([.10,.26,-.26],(-1,.2,-.1),(0,-.2,-1),18)),face=dict(puff=seq([0,.95],[9,.95]),belly=seq([0,1.35],[9,1.35]),perk=seq([0,1.3],[9,1.3]),shock=seq([0,1.4],[9,1.4]))),
   hero=P(SP,SY,look=at_(*AIM),gun=dict(to=AIM,up=-.06,dur=.32,shots=[HIT]),blinks=[]),
   hit=[dict(t=HIT,what='d',at=T6,k=dict(R=.46,H=.42,n=720,meat=10,spread=(.40,.66)),mid=1.0)],
   cam=dict(at=[[0,C9],[.95,C9],[1.4,(.02,-1.60,.72)],[2.3,(.02,-1.52,.70)]],look=[[0,(.12,.95,1.25)],[.95,(.12,.95,1.25)],[1.4,(.12,.95,.90)],[2.3,(.12,.95,.89)]],lens=[[0,23],[.95,23],[1.4,21],[2.3,21]],fstop=9,focus=(.2,.9,1.4)),board=[.3,.57,2.15])
# 10. the book
SH('The book',2.0,'Card','The book stands on the courtroom floor beside what is left of the lawyer. He is Exhibit D now.',set='lawbook',say='MUSIC: one last sting.',sup=[(0,2.1,'Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.','credit')],
   cardat=((.44,.12,.37),(-.12,.10,-.06)),piles=[dict(at=(.42,.02),z=.006,k=dict(R=.34,H=.25,n=520,meat=9,spread=(.38,.62)))],cam=dict(at=[[0,(.02,-2.16,.60)],[2.0,(.02,-2.05,.60)]],look=(.03,.05,.405),lens=44,fstop=8,focus=(-.2,-.02,.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
