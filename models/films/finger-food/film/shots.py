"""FINGER FOOD. 24 pictures a second, metres and seconds. s = Shrimp Detective, h = Spaghetti Hands, v = Shrimp's narration.
Street: Shrimp stands at SP facing +X, Spaghetti Hands at HP facing him, the camera is mostly on the road side (-Y)."""
import math, numpy as np
from mathutils import Vector, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
V=Vector; sin,pi=math.sin,math.pi; WK=.125; A=np.array
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
def WLK(at,yaw,t0,**k): d=dict(clip='16_15',t0=t0,time=1.,at=at,yaw=yaw,travel=(0,2.),face={}); d.update(k); return d
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
SP=(10.25,1.35); HP=(12.45,1.45); sf=V((10.38,1.35,WK+1.62)); hf=V((12.33,1.44,WK+1.66)); hc=V((12.4,1.44,WK+1.30))
def ST(**k): d=P(SP,90,z=WK,look=at_(*hf)); d.update(k); return d
def HA(**k): d=P(HP,-90,z=WK,look=at_(*sf)); d.update(k); return d
HYD=(13.75,1.50); TR=(14.9,3.3); BX=(16.3,3.6); CAR=(15.7,-1.75)
HK=dict(R=.42,H=.24,n=400); CK=dict(R=1.75,H=.95,n=1300,k=46,rad=.0125,meat=9)
sfl=[((11.7,.1,2.3),(10.3,1.35,1.7),.6,16,(1,.80,.55))]; hfl=[((11.2,.0,2.5),(12.4,1.45,1.6),.7,26,(1,.84,.62)),((13.6,2.9,2.6),(12.5,1.5,1.6),.5,30,(.55,.68,1.))]
scu=dict(at=(11.42,.80,1.80),look=(10.32,1.34,1.79),lens=43,fstop=3.2,focus='s'); hcu=dict(at=(11.22,.86,1.74),look=(12.40,1.42,1.66),lens=48,fstop=3.5,focus='h')
G0=dict(hydrant=0,trash=0,box=0,car=0)
# ------------------------------------------------ the clue
SH('A damp city',5.2,'Wide','Night, rain. "Somebody was robbing this city. And leaving it... damp."',set='street',vo=[('v1',.35)],hero=WLK((7.45,1.45),90,.05,clip='37_01',time=.75,z=WK,look=at_(20,.6,1.5,w=.5)),fill=[((8.2,-1.6,3.2),(8.6,1.4,1.1),1.2,120,(1.,.76,.5)),((8.0,3.6,3.2),(8.9,1.4,1.4),.8,70,(.5,.66,1.))],cam=dict(at=(12.3,-1.7,.60),look=(9.3,1.5,1.42),lens=26,fstop=5.6,focus=(9.4,1.4,1.4)),board=[4.])
WP=(11.38,3.80); PR=(10.60,4.575,1.60)
wfl=[((10.0,2.4,2.7),(11.0,4.3,1.5),.6,48,(1,.80,.55))]
SH('A handprint',4.4,'Over the shoulder','A sauce handprint on the wall. "A handprint. Long fingers. No bones."',set='street',world=dict(print=1),vo=[('s2',.15)],hero=P(WP,205,z=WK,look=at_(10.62,4.5,1.70),blinks=[2.4]),fill=wfl,cam=dict(at=(10.62,2.05,1.70),look=(10.92,4.5,1.62),lens=36,fstop=6.3,focus=(10.62,4.5,1.7)),board=[1.5])
tst=lambda t:smooth((t-.15)/.45)*(1-smooth((t-1.15)/.5))
SH('Marinara',5.0,'Close-up','He tastes it. "Marinara. That\'s blood... for pasta."',set='street',world=dict(print=1),vo=[('s3',1.2)],hero=P(WP,195,z=WK,look=looks((0,(10.70,4.5,1.70)),(1.3,(10.5,4.3,1.62))),hands=hands(R=H(lambda t:mix([.16,.36,.16],[.055,.275,.185],tst(t)),lambda t:mix((-.1,1,.5),(-.75,.35,.45),tst(t)),lambda t:mix((-.2,0,-1),(-.3,-.9,.1),tst(t)),lambda t:40+20*smooth((t-1.2)/.4),w=lambda t:1-smooth((t-1.45)/.6),pole=(.9,.1,-.7))),face={'oo':seq([.45,0],[.6,1.],[.95,1.],[1.1,0]),'frown':seq([1.9,0],[2.3,.9])},blinks=[1.0,2.7]),dip=1,fill=wfl,cam=dict(at=(10.44,4.22,1.74),look=(11.32,3.88,1.74),lens=40,fstop=3.5,focus='s'),board=[.8])
RP=(14.35,1.35)
SH('Good evening',3.6,'Wide','A figure under the street lamp, in tails. Something is dripping from the sleeves. "Good evening, detective."',set='street',world=dict(G0),vo=[('h1',.75)],hero=ST(at=(10.5,2.22),look=at_(14.3,1.35,1.7)),h=HA(at=RP,look=at_(10.6,1.9,1.7)),paws=dict(wind=.5),fill=[((15.9,.7,2.6),(14.3,1.35,1.3),.5,120,(1.,.72,.40)),((12.6,-.3,2.6),(14.3,1.3,1.4),.8,34,(.6,.72,1.))],cam=dict(at=(8.55,1.62,1.50),look=(13.6,1.50,1.36),lens=40,fstop=5.6,focus='h'),board=[1.8])
SH('Those are his hands',2.2,'Insert','Two white cuffs. Two limp handfuls of spaghetti. A meatball drops.',set='street',world=dict(G0),h=HA(),paws=dict(wind=1.6),drop=(.75,'Left'),fill=hfl,cam=dict(at=(11.62,-.05,1.02),look=(12.42,1.18,.80),lens=44,fstop=5,focus=(12.45,1.25,.9)),board=[.6])
SH("You don't remember me",2.3,'Close-up','Spaghetti Hands, once a concert pianist. "You don\'t remember me."',set='street',world=dict(G0),vo=[('h2',.4)],h=HA(face={'worry':[[0,.5]]},blinks=[.3,2.1]),paws=dict(),fill=hfl,cam=hcu,board=[1.2])
# ------------------------------------------------ hands up
SH('Hands up',1.7,'Close-up','The revolver comes up. "Hands up."',set='street',vo=[('s4',.6)],hero=ST(gun=dict(to=hc,up=.10,dur=.38),face={'frown':[[0,.9]]},blinks=[.1]),fill=sfl,cam=dict(at=(11.60,.62,1.62),look=(10.45,1.30,1.66),lens=35,fstop=4,focus='s'),board=[1.1])
def up(t0,d=.42,hi=0.,w0=0.):
    f=lambda t:max(w0,smooth((t-t0)/d)); s=lambda sx:H([.25,.06,.50+hi],(.18,.42,1),(0,1,0),8,w=f,pole=(1,.05,-.4)); return hands(L=s(1),R=s(-1))
SH("They're up",3.2,'Medium','He raises his arms. The noodles flop straight back down. "They\'re up."',set='street',world=dict(G0),vo=[('h3',1.85)],h=HA(hands=up(.15),face={'worry':seq([1.3,0],[1.7,.7])},blinks=[1.55]),paws=dict(L=.50),fill=hfl,cam=dict(at=(10.72,.95,1.60),look=(12.42,1.45,1.55),lens=33,fstop=5,focus='h'),board=[2.3])
SH('Higher',1.3,'Close-up','"Higher."',set='street',vo=[('s5',.35)],hero=ST(gun=dict(to=hc,hold=1),face={'frown':[[0,.9]]}),fill=sfl,cam=scu,board=[.6])
SH('As high as they go',3.1,'Medium close','He stretches. It makes no difference. "This is as high as they go."',set='street',world=dict(G0),vo=[('h4',.8)],h=HA(hands=up(-1,.4,.0),plant=False,fling=lambda t:(V((0,0,.055*smooth((t-.05)/.35)+.004*sin(t*21))),Quaternion()),face={'strain':seq([0,0],[.3,.6],[2.4,.6],[2.8,0]),'worry':seq([2.3,0],[2.8,.8])},blinks=[2.75]),paws=dict(L=.54,wind=1.),fill=hfl,cam=dict(at=(11.02,1.02,1.72),look=(12.42,1.45,1.76),lens=36,fstop=5,focus='h'),board=[1.6])
SH('Resisting',1.6,'Close-up','"Resisting."',set='street',vo=[('s6',.3)],hero=ST(gun=dict(to=hc,hold=1),face={'frown':seq([0,.6],[.5,1.2])}),fill=sfl,cam=dict(scu,lens=50),board=[.8])
side=dict(at=(12.05,-3.9,1.25),look=(12.0,1.4,1.12),lens=30,fstop=5,focus=(12.3,1.35,1.2)); hy=V((*HYD,WK+.45))
SH('Straight through',2.6,'Wide','Bang. The bullet goes straight through his noodles. The fire hydrant behind him becomes spaghetti.',set='street',world=dict(trash=0,box=0,car=0),hero=ST(gun=dict(to=hc,hold=1,shots=[.45]),face={'frown':[[0,1.]]}),h=HA(hands=up(-1),face={'shock':seq([.45,0],[.55,1])},look=looks((0,sf),(1.15,(13.6,1.4,.6)))),paws=dict(L=.50,kick=.47),hit=[dict(t=.52,what='hydrant',at=HYD,z=WK,k=HK,mid=.45,puff=.42)],cam=side,board=[.8,2.2])
# ------------------------------------------------ feeding time
SH('Thank you',3.9,'Medium','The new spaghetti slithers up into his sleeve. His hand doubles. "Oh. Thank you."',set='street',world=dict(G0),vo=[('h5',1.85)],h=HA(at=(12.45,1.45),hands=hands(L=H([.34,.22,-.02],(.35,1,.35),(-.3,.2,1),8,pole=(.8,-.2,-.8))),look=looks((0,(12.5,.2,1.1)),(1.1,(12.0,.75,1.25)),(2.6,sf),w=.75),face={'shock':seq([0,.6],[1.4,.8],[1.9,0]),'glee':seq([2.4,0],[2.9,.7])},blinks=[1.2]),paws=dict(m=34,Left=dict(grow=lambda t:1+.95*smooth((t-.75)/1.0)),Right=dict(m=17)),piles=[dict(at=(13.55,1.35),z=WK,k=HK,seed=3,slurp=dict(t=.35,dur=1.1,to='Left'))],fill=hfl,cam=dict(at=(10.85,-.10,1.45),look=(12.70,1.38,1.12),lens=28,fstop=5.6,focus='h'),board=[.9,2.6])
def pull(to,d=.7): return dict(t=.30,dur=d,to=to)
SH('Second try',1.1,'Insert','Bang. A trash can.',set='street',world=dict(hydrant=0,box=0,car=0),hit=[dict(t=.15,what='trash',at=TR,z=WK,k=dict(R=.42,H=.26,n=420,meat=0),mid=.45,puff=.35,slurp=pull((12.4,1.2,1.7)))],gunfx=[(.15,(13.2,1.6,1.4))],fill=[((13.6,1.6,2.6),(14.9,3.3,.6),.5,40,(1,.8,.55))],cam=dict(at=(13.55,1.2,.95),look=(14.85,3.3,.62),lens=30,fstop=4.5,focus=(14.9,3.3,.6)),board=[.42])
SH('Third try',1.0,'Insert','Bang. A junction box.',set='street',world=dict(hydrant=0,trash=0,car=0),hit=[dict(t=.12,what='box',at=BX,z=WK,k=dict(R=.46,H=.30,n=460,meat=0),mid=.6,puff=.4,slurp=pull((13.4,1.0,1.6),.6))],gunfx=[(.12,(14.6,1.7,1.4))],fill=[((15.,1.7,2.6),(16.3,3.6,.6),.5,46,(1,.8,.55))],cam=dict(at=(15.0,1.35,1.05),look=(16.25,3.6,.70),lens=30,fstop=4.5,focus=(16.3,3.6,.7)),board=[.40])
SH('A whole car',3.0,'Wide','Bang. A whole car. All of it goes up his sleeves.',set='street',world=dict(hydrant=0,trash=0,box=0),hero=ST(gun=dict(to=V((15.2,-1.2,.9)),hold=1,shots=[.40]),look=at_(15.4,-1.5,.9),face={'frown':[[0,1.]]}),h=HA(hands=hands(L=H([.44,.10,.02],(1,.35,.25),(-.2,.6,.8),8,pole=(.5,-.6,-.8)),R=H([.40,.16,-.08],(.8,.7,.1),(-.2,.4,.9),8,pole=(.5,-.6,-.8))),look=looks((0,sf),(.6,(15.,-1.4,.9))),face={'glee':seq([.8,0],[1.3,1.])}),paws=dict(m=50,L=.52,Left=dict(grow=lambda t:1.95+1.0*smooth((t-1.35)/1.3)),Right=dict(grow=lambda t:1.5+1.0*smooth((t-1.35)/1.3))),hit=[dict(t=.47,what='car',at=CAR,z=0,k=CK,mid=.8,puff=1.5,slurp=dict(t=.55,dur=1.7,to='Left'))],shake=.03,fill=[((13.6,-4.6,3.6),(15.6,-1.6,.6),1.2,190,(1.,.78,.5)),((12.6,-2.2,3.),(12.4,1.4,1.2),.8,50,(1,.82,.6))],cam=dict(at=(10.0,-4.6,1.5),look=(13.75,-.15,.95),lens=25,fstop=6.3,focus=(12.6,.6,1.2)),board=[.75,1.7])
# the giant: hand size BS, wrists above him
BS=1.25; RP_=12
def giant(side,rise=lambda t:1.,curl=.18):
    import paws as PW
    def go(t,p):
        O,d,n,x=p.base(t); u=rise(t); s=-1 if side=='Left' else 1; W=A([12.75,1.45+s*(1.0+.35*u),.75+1.55*u])+A([.05*sin(t*1.7+s),.05*sin(t*1.3),.04*sin(t*2.1+s)]); return PW.big_hand(O,d,W,(-.22,s*.16,1),(-1,-s*.15,-.1),BS*(.35+.65*u),curl+.10*np.sin(t*2.+A([0,.6,1.2,1.8,2.4])),RP_,.012,left=s)
    return go
gr=lambda rise:lambda t:__import__('paws').big_r(BS*(.35+.65*rise(t)),RP_)
GP=lambda rise=lambda t:1.:dict(m=95,w=lambda t:1.,nr=lambda t:.0125,rr=gr(rise),Left=dict(pose=giant('Left',rise)),Right=dict(pose=giant('Right',rise)))
wide_arms=hands(L=H([.42,.16,-.02],(1,.5,.1),(0,1,.3),8,pole=(.5,-.6,-.8)),R=H([.42,.16,-.02],(1,.5,.1),(0,1,.3),8,pole=(.5,-.6,-.8)))
r17=lambda t:smooth((t-.15)/1.7)
SH('In hindsight',4.3,'Low angle','Two spaghetti hands the size of trucks rise over the street. "In hindsight... I was feeding him."',set='street',world=dict(G0),vo=[('v7',1.35)],hero=ST(gun=dict(to=V((12.4,1.4,1.4)),hold=1),look=lambda t:(V((12.6,1.45,1.5+1.6*r17(t))),.95)),h=HA(hands=wide_arms,look=at_(10.1,1.3,1.6),face={'glee':[[0,1.]]},lean=lambda t:(-6,0)),paws=GP(r17),fill=[((11.0,-1.6,1.0),(12.8,1.5,3.0),1.0,150,(1.,.80,.52)),((14.6,3.2,4.4),(12.7,1.4,2.8),1.,170,(.5,.66,1.))],cam=dict(at=(8.95,-1.75,.42),look=(12.05,1.35,2.05),lens=20,fstop=6.3,focus=(12.,1.4,1.8)),board=[.3,3.2])
LIFT=.62
def lifted(t0=None,t1=.5):
    def go(t): u=1. if t0 is None else smooth((t-t0)/t1); return V((.10*u,0,LIFT*u+.02*sin(t*1.6)*u)),Quaternion((0,1,0),(.05*sin(t*1.9))*u)
    return go
wc=lambda t:(SP[0]+.10,SP[1])
def grab(t0=None,z0=None):
    import paws as PW
    def go(t,p):
        O,d,n,x=p.base(t); lift=(1. if t0 is None else smooth((t-t0-.42)/.5)); X=PW.wrap(O,d,(SP[0]+.10*lift,SP[1]),WK+1.27+(LIFT+.02*sin(t*1.6))*lift,.285,-.35,1.1,.112,RP_)
        if t0 is None: return X
        u=smooth((t-t0)/.42); G=giant('Left')(t,p); return G*(1-u)+X*u+A([0,0,.5])*sin(pi*u)*np.linspace(0,1,X.shape[1])[None,:,None]
    return go
def grab_r(t0=None):
    def go(t):
        import paws as PW
        r=np.full((5,26),.060); r[:,:RP_]=np.linspace(.055,.075,RP_)
        if t0 is None: return r
        u=smooth((t-t0)/.42); return PW.big_r(BS,RP_)*(1-u)+r*u
    return go
hold=lambda t0=None,**r:dict(m=70,w=lambda t:1.,nr=lambda t:.0108,Left=dict(pose=grab(t0),rr=grab_r(t0)),Right=r or dict(m=95,nr=lambda t:.0125,pose=giant('Right'),rr=gr(lambda t:1.)))
point=hands(L=H([.30,.42,.05],(.1,1,.15),(-1,0,0),8,pole=(.7,-.2,-.8)),R=H([.42,.16,-.02],(1,.5,.1),(0,1,.3),8,pole=(.5,-.6,-.8)))
GW=[((11.0,-2.6,2.2),(11.3,1.4,1.5),1.0,110,(1.,.80,.52)),((13.6,3.2,4.),(11.8,1.4,2.),1.,110,(.5,.66,1.))]
SH('Caught',1.9,'Wide','One of them grabs him and lifts him off his feet.',set='street',world=dict(G0),hero=ST(plant=False,floor=False,fling=lifted(.62),look=at_(12.4,1.4,1.9),face={'shock':seq([.2,0],[.45,1.])}),h=HA(hands=point,face={'glee':[[0,.6]],'strain':[[0,.3]]}),paws=hold(.2),shake=.03,fill=GW,cam=dict(at=(11.5,-4.7,1.35),look=(11.5,1.4,1.62),lens=25,fstop=6.3,focus=(11.2,1.2,1.5)),board=[.35,1.6])
SH('Ten years ago',4.9,'Close-up','"Ten years ago, you shot my hands! I was a concert pianist!"',set='street',world=dict(G0),vo=[('h6',.25)],h=HA(hands=point,look=at_(10.4,1.35,2.35),face={'strain':seq([0,.3],[2.4,.35],[3.2,.0]),'worry':seq([2.6,0],[3.2,.8])},blinks=[2.75]),paws=hold(),fill=hfl,cam=dict(at=(11.02,.72,1.92),look=(12.42,1.52,1.72),lens=38,fstop=4,focus='h'),board=[1.6])
sw=dict(at=(11.78,.52,2.35),look=(10.38,1.35,2.28),lens=36,fstop=4,focus='s')
swf=[((11.9,.0,3.0),(10.4,1.35,2.2),.6,26,(1,.80,.55))]
def HU(**k): d=ST(plant=False,floor=False,fling=lifted(),look=at_(12.35,1.44,1.80)); d.update(k); return d
hup=lambda **k:dict(set='street',world=dict(G0),**k)
SH('The charge',1.7,'Medium','Hanging there, professionally curious. "What was the charge?"',hero=HU(face={'frown':[[0,.1]]},blinks=[1.45]),h=HA(hands=point),paws=hold(),vo=[('s8',.35)],fill=swf,cam=sw,board=[.8],set='street',world=dict(G0))
SH('Waving',2.1,'Close-up','A long pause. "Waving."',set='street',world=dict(G0),vo=[('h7',.75)],h=HA(hands=point,look=looks((0,(10.4,1.35,2.35)),(.35,(11.4,.7,1.1))),face={'worry':[[0,1.]]},blinks=[.45,1.8]),paws=hold(),fill=hfl,cam=dict(at=(11.22,.86,1.82),look=(12.42,1.47,1.74),lens=46,fstop=3.5,focus='h'),board=[1.1])
# ------------------------------------------------ ten years ago
def wave(t0=.1,stop=9.,amp=1.): 
    f=lambda t:smooth((t-t0)/.3); return hands(L=H([.27,.14,.32],lambda t:(.10+.38*amp*sin(t*13)*(t<stop),.05,1),(0,1,0),4,w=f,pole=(1,.05,-.5)))
SH('Hello',1.9,'Medium','Ten years ago. Sunshine, two perfectly good hands. "Hello!"',set='past',vo=[('h8',.45)],hx=HA(hands=wave(),face={'glee':[[0,.8]]},blinks=[1.6]),cam=dict(at=(10.75,.75,1.55),look=(12.42,1.45,1.52),lens=33,fstop=6.3,focus='hx'),board=[.9])
SH('The first arrest',2.7,'Wide','Bang. He shoots the hands.',set='past',hero=ST(gun=dict(to=V((12.3,1.2,1.75)),up=.02,dur=.22,shots=[.55]),face={'frown':[[0,1.]]}),hx=HA(hands=wave(-1,.55),face={'glee':[[0,1.]]},until=.55),h=HA(hands=hands(L=H([.27,.14,.32],(.10,.05,1),(0,1,0),4,w=lambda t:1-.9*smooth((t-1.7)/.6),pole=(1,.05,-.5))),face={'glee':seq([.6,1.],[1.2,0]),'worry':seq([1.2,0],[1.6,1.])},look=looks((0,sf),(1.0,(12.0,1.1,1.6))),since=.55),paws=dict(L=.48),puffs=[(.55,(12.30,1.15,1.80),.42),(.55,(12.4,1.7,.95),.30)],cam=dict(at=(11.35,-3.3,1.45),look=(11.4,1.4,1.38),lens=32,fstop=8,focus=(11.4,1.35,1.4)),board=[.35,1.5])
beat=[.35,.95,1.45,1.95,2.25,2.55,2.85]
def slam(o): 
    def lift(t):
        b=beat[o::2] if o<2 else beat; q=[(t-x) for x in b]; return max([0]+[smooth((v+.50)/.32)*(1-smooth((v+.10)/.10)) for v in q if v<0 or v<.02])
    return lift
def play(t,a):
    r={}
    for S,s,o in(('Left',1,0),('Right',-1,1)):
        u=slam(o)(t); x=s*(.27+.05*sin(t*2.3+o)); r[S]=dict(at=V((x,.20-.02*u,.95+.34*u)),dir=V((0,-1,-.10+.9*u)),palm=V((0,-.25,-1)),pole=V((s,.5,-.5)),grip=8,w=1.)
    return r
SH('The comeback concert',5.0,'Medium','He still gave the concert. Wet slaps. A meatball rolls down the keyboard and plays the only good notes.',set='concert',h=P((0,.60),0,z=-.40,plant=False,floor=False,hands=play,look=lambda t:(V((-.1,-.8,1.15+.5*smooth((t-3.1)/.4)*(t<9))) if t<3.2 else V((.5-1.2*smooth((t-3.4)/1.2),-.2,.75)),.8),lean=lambda t:(7+4*sin(t*5.2)*(t<3.1),4*sin(t*2.6)),face={'strain':seq([0,.5],[3.0,.5],[3.4,0]),'worry':seq([3.2,0],[3.7,1.])}),paws=dict(L=.50,m=20,floor=-1.,solids=[((-.78,-.185,0),(.78,.05,.74)),((-.78,-2.4,0),(.78,-.185,1.0))]),keyball=(3.25,4.75),cam=dict(at=(-1.36,-.40,1.55),look=(.06,.16,1.03),lens=30,fstop=5.6,focus=(0,.05,1.0)),board=[1.0,4.0])
SH('A big wave',1.9,'Close-up','"It was a big wave."',vo=[('s9',.3)],hero=HU(face={'frown':[[0,.5]]},blinks=[1.6]),h=HA(hands=point),paws=hold(),fill=swf,cam=dict(sw,lens=44,look=(10.38,1.35,2.36)),board=[.8],set='street',world=dict(G0))
# ------------------------------------------------ his turn
from mathutils import Matrix
def gm(O,aim):
    """revolver standing at O (palm), barrel towards aim"""
    d=(V(aim)-V(O)).normalized(); up_=(V((0,0,1))-d*d.z).normalized(); x=(-d).cross(up_); M=Matrix((x,-d,up_)).transposed().to_4x4(); M.translation=O; return M
HO=V((11.62,.80,2.08)); sf2=V((10.42,1.35,2.30))
def gunpath(t):
    a=gm(V((10.95,.62,1.80)),V((9.9,-3,1.2))); b=gm(HO,sf2); u=smooth((t-.15)/.7); M=a.to_quaternion().slerp(b.to_quaternion(),u).to_matrix().to_4x4(); M.translation=a.translation.lerp(b.translation,u)+V((0,0,.16*sin(pi*u))); return M
def coil(gun,flop=None):
    """three fingers round the grip, one on the trigger, one along the frame"""
    def go(t,p):
        import paws as PW
        O,d,n,x=p.base(t); M=gun(t); X=np.empty((5,26,3)); m=26-RP_
        for i in range(5):
            if i==1:
                f=flop(t) if flop else 0.; a=[M@V(q) for q in((.022,.060,.052),(.024,.025,.048),(.025,-.010,.042),(.024,-.034,.036-.004*f),(.019+.010*f,-.052,.028-.012*f),(.009+.020*f,-.059+.004*f,.022-.034*f),(-.002+.028*f,-.057+.008*f,.019-.056*f),(-.012+.036*f,-.054+.010*f,.016-.076*f))]; q=A([list(z) for z in a]); s=np.linspace(0,len(q)-1,m); j=np.minimum(s.astype(int),len(q)-2); q=q[j]+(q[j+1]-q[j])*(s-j)[:,None]
            else:
                th=np.linspace(0,2*pi*1.35,m)+i*.5; z=.004-.016*i; r=.026+.003*(i%2); q=A([list(M@V((r*math.cos(b),.012+.022*(-z+.03)/.09+r*math.sin(b),z-.010*b/6))) for b in th])
            D=np.linalg.norm(q[0]-O); back=A(list(M.to_3x3()@V((0,1,-.25)))); X[i]=np.concatenate([PW.bez(O,O+d*D*.4,q[0]+back*D*.35,q[0],RP_+1)[:-1],q])
        return X
    return go
def coil_r(t): r=np.full((5,26),.0082); r[:,:RP_]=np.linspace(.030,.010,RP_); return r
holdg=lambda gun,flop=None:hold(None,m=20,nr=lambda t:.0034,pose=coil(gun,flop),rr=coil_r)
point2=hands(L=H([.30,.42,.05],(.1,1,.15),(-1,0,0),8,pole=(.7,-.2,-.8)),R=H([.12,.44,.20],(.1,1,.3),(1,0,-.2),8,pole=(.8,-.2,-.7)))
SH('Your turn',3.6,'Medium wide','A noodle takes the revolver and points it back. "And now, detective, it\'s your turn!"',set='street',world=dict(G0),vo=[('h9',.5)],hero=HU(face={'shock':seq([.8,0],[1.1,.8],[2.4,.3])}),h=HA(hands=point2,face={'glee':[[0,.7]]}),paws=holdg(gunpath),gunat=gunpath,fill=GW+swf,cam=dict(at=(11.45,-2.55,1.95),look=(11.42,1.4,1.92),lens=29,fstop=5.6,focus=(11.4,1.3,1.9)),board=[2.4])
still=lambda t:gm(HO+V((.004*sin(t*23),0,.004*sin(t*19))),sf2)
FL=[.35,.95,1.5,1.95]
def flop(t): return max([0]+[smooth((t-b)/.10)*(1-smooth((t-b-.18)/.22)) for b in FL])
SH('Trigger',2.5,'Insert','A finger of spaghetti pulls the trigger. It bends. It tries again. It bends.',set='street',world=dict(G0),hero=HU(),h=HA(hands=point2),paws=holdg(still,flop),gunat=still,fill=[((11.2,.0,2.7),(11.6,.8,2.05),.4,14,(1,.82,.6)),((12.3,.0,1.8),(11.6,.8,2.05),.3,7,(.6,.72,1.))],cam=dict(at=(11.70,.26,2.17),look=(11.565,.80,2.085),lens=50,fstop=8,focus=(11.57,.78,2.1)),board=[.2,.5])
SH('Come on',2.7,'Medium','"Come on. Come on!"',set='street',world=dict(G0),vo=[('h10',.2)],h=HA(hands=point2,look=at_(11.6,1.0,1.95),face={'strain':seq([0,.8],[1.0,1.1],[2.3,1.1],[2.6,.2])},blinks=[2.55]),paws=holdg(still,flop),gunat=still,fill=hfl,cam=dict(at=(12.08,-.55,1.88),look=(12.03,1.3,1.88),lens=35,fstop=4.5,focus='h'),board=[1.2])
SH('Take your time',1.7,'Close-up','"Take your time."',vo=[('s10',.35)],hero=HU(face={'frown':[[0,.05]],'smile':[[0,.1]]},blinks=[.2,1.45]),h=HA(hands=point),paws=hold(),fill=swf,cam=dict(sw,lens=44,look=(10.38,1.35,2.36)),board=[.8],set='street',world=dict(G0))
def offer(t):
    b=still(t); c=gm(V((11.58,.95,1.84)),V((12.6,1.05,1.80))); u=smooth((t-1.05)/.6); M=b.to_quaternion().slerp(c.to_quaternion(),u).to_matrix().to_4x4(); M.translation=b.translation.lerp(c.translation,u); return M
SH('Could you',2.6,'Medium','He gives up. He turns the revolver around and holds it out. "Could you..."',set='street',world=dict(G0),vo=[('h11',.75)],h=HA(hands=point2,look=looks((0,(11.6,1.,1.7)),(.4,(10.4,1.35,2.3))),face={'worry':[[0,1.2]]},blinks=[.45,2.2]),paws=holdg(offer),gunat=offer,fill=hfl,cam=dict(at=(11.95,-.55,1.90),look=(12.02,1.3,1.80),lens=37,fstop=5,focus='h'),board=[2.0])
def low(t,p):          # the same grip, but round his waist, so the gun arm is free
    X=grab()(t,p).copy(); X[:,:,2]-=.30*np.clip((12.1-X[:,:,0])/1.1,0,1); return X
def drop(t0):
    def go(t): f=max(0,t-t0); z=max(0,LIFT-4.9*f*f); return V((.10,0,z)),Quaternion()
    return go
SH('Like this',3.4,'Wide','Shrimp shows him how. "Like this." Bang. All of him turns to spaghetti.',set='street',world=dict(G0),vo=[('s11',.25)],hero=HU(gun=dict(to=V((12.4,1.10,2.20)),up=.15,dur=.45,shots=[1.15]),fling=drop(1.55),face={'frown':[[0,.4]]}),h=HA(hands=point,face={'worry':seq([0,.8],[.6,0]),'glee':seq([.5,0],[.9,.5])},look=at_(10.7,1.2,1.9)),paws=dict(hold(None,L=.50,m=26,w=lambda t:0.),Left=dict(pose=low,rr=grab_r())),hit=[dict(t=1.20,what='h',at=HP,z=WK,k=dict(R=.50,H=.30,n=600),mid=1.1,puff=.7),dict(t=1.20,what='paws',at=(11.0,.95),z=WK,k=dict(R=.72,H=.26,n=560,rad=.0085,meat=3),mid=1.3,puff=0)],shake=.03,fill=GW,cam=dict(at=(11.5,-3.9,1.35),look=(11.45,1.4,1.38),lens=30,fstop=6.3,focus=(11.4,1.3,1.4)),board=[.8,1.6,3.1])
# ------------------------------------------------ hands
PK=dict(R=.50,H=.30,n=600); HPL=dict(at=HP,z=WK,k=PK,seed=3)
rise=lambda t:smooth((t-.75)/.55)
def reach(t,a):
    r={}
    for S,s,o in(('Left',-1,0),('Right',1,1.3)):
        u=rise(t-.12*o); f=.5+.5*sin(t*7+o); r[S]=dict(at=V((12.36,1.45+s*.19,WK+.02+.42*u)),dir=V((-.12,s*.18+.10*sin(t*3+o),1)),palm=V((-1,s*.25*sin(t*2.6+o),.1)),pole=V((.3,s,-.6)),grip=4+46*f*(1-smooth((t-2.2)/.4)),w=1.,twist=1.)
    return r
arms=dict(at=(12.42,1.45),yaw=-90,z=WK-1.36,plant=True,clip='77_02',t0=2.,time=.2,face={})
pf=[((11.2,.2,1.9),(12.4,1.45,.5),.6,22,(1,.82,.58)),((13.7,2.8,2.2),(12.5,1.5,.5),.5,40,(.55,.68,1.)),((13.4,.2,1.5),(12.45,1.4,.6),.4,16,(1,.6,.35))]
pcam=dict(at=(10.95,1.02,1.02),look=(12.42,1.45,.56),lens=45,fstop=5,focus=(12.35,1.45,.6))
SH('I have hands',4.4,'Medium close','The pile stirs. Two perfect human hands come out of it. "Hands! I have hands!"',set='street',world=dict(G0),vo=[('h12',1.55)],arms=dict(arms,hands=reach),piles=[HPL],fill=pf,cam=pcam,board=[.4,2.8])
def hello(t,a):
    r={}
    for S,s,o in(('Left',-1,0),('Right',1,.5)): r[S]=dict(at=V((12.36,1.45+s*.19,WK+.44)),dir=V((-.10,s*.10+.42*sin(t*13+o),1)),palm=V((-1,0,.1)),pole=V((.3,s,-.6)),grip=3,w=1.,twist=1.)
    return r
SH('Hello again',1.7,'Close-up','They wave. "Hello!"',set='street',world=dict(G0),vo=[('h13',.3)],arms=dict(arms,hands=hello),piles=[HPL],fill=pf,cam=dict(pcam,at=(11.25,1.12,.86),look=(12.42,1.45,.60)),board=[.8])
SH('Waving',3.3,'Close-up','Shrimp\'s eyes narrow. "Waving." Bang.',set='street',world=dict(G0),vo=[('s12',.9)],hero=ST(look=looks((0,(12.3,1.45,.7)),(.55,(11.62,.72,1.60))),gun=dict(to=V((11.62,.72,1.60)),up=1.65,dur=.45,shots=[2.75],watts=600),face={'frown':seq([.2,.1],[.9,1.2])},blinks=[.45]),fill=sfl,cam=dict(at=(11.62,.72,1.60),look=(10.36,1.34,1.70),lens=33,fstop=4.5,focus='s'),board=[1.3,2.5])
SH('Finger Food',5.6,'Card','The title, written in spaghetti.',set='title',card=1,cam=dict(at=(0,-.62,1.95),look=(0,-.075,0),lens=50,fstop=11,focus=(0,0,0)),board=[3.])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
