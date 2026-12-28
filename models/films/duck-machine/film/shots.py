"""DUCK MACHINE. 24 pictures a second, metres and seconds. g = Gary, d = Denise, w = the waiter, ducks = everyone else.
Every number that moves is a function of the shot's own time t."""
import math, random
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi,rad=math.sin,math.cos,math.pi,math.radians
def seq(*k): k=[list(x) for x in k]; return lambda t:curve(k,t)
def c(x): return lambda t:x
def put(x,y,yaw,z=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(rad(yaw),4,'Z')
GP,DPOS=(-1.0,0,60),(.88,0,-58); GM,DM=put(*GP),put(*DPOS); gl=lambda x,y,z:GM@V((x,y,z)); dl=lambda x,y,z:DM@V((x,y,z)); MOUTH=gl(0,-.30,1.12)      # where a duck's feet are as it comes out
def ev(v,t): return v(t) if callable(v) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8)): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole)
def hands(**S):
    """hands given from the middle of the chest: [out to that side, forward, up]"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; ch=a.head['Spine2']+V((P0.x,P0.y,0)); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); o['Left' if n=='L' else 'Right']=dict(at=W@(ch+f(ev(h['at'],t))),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
BACK=dict(L=H([.10,-.17,-.34],(-1,-.1,-.5),(0,-1,0),30,pole=(1,-.6,.0)))
def look(x,z=-.25): return lambda t:(x+.04*sin(t*2.3),z+.03*sin(t*1.7))
def blink(*T,base=.12): return lambda t:base+(1-base)*max([0]+[max(0,1-abs(t-b)/.09) for b in T])
def idle(t): return (.5*sin(t*1.9),.7*sin(t*1.3))
def G(**k): return dict(dict(m=GM,tilt=idle,look=look(.75),lid=blink(1.7),brow=c(.25)),**k)
def Dn(**k): return dict(dict(m=DM,turn=lambda t:-.62+.05*sin(t*1.7),nod=lambda t:-.10+.04*sin(t*2.3),bob=lambda t:.006*sin(t*3.1),arms=lambda t:(.05*sin(t*1.3),.05*sin(t*1.7+1))),**k)
# ---------------------------------------------------------------- ducks on the move
def stand(p,yaw,t=0.,ph=0.): return Matrix.Translation(p)@Matrix.Rotation(rad(yaw)+.10*sin(t*1.1+ph),4,'Z')
def pop(t0,to,yaw,kind='white',dur=.55,rise=.10,scale=.85,src=MOUTH,quack=(),turn=None,nod=None,**k):
    """out of Gary's mouth, over the candle, and down on its feet"""
    to=V(to); yw=math.degrees(math.atan2(to.x-src.x,-(to.y-src.y)))
    def m(t):
        u=max(0,min(1,(t-t0)/dur)); p=src.lerp(to,u)+V((0,0,rise*4*u*(1-u))); b=max(0,t-t0-dur); y=yw+(yaw-yw)*smooth(b/.35+.0)
        return Matrix.Translation(p)@Matrix.Rotation(rad(y),4,'Z')@Matrix.Rotation(.5*cos(pi*u)*-1*(u<1),4,'X')
    def sc(t):
        u=max(0,(t-t0)/dur); b=max(0,t-t0-dur); q=1+.0*b if b<=0 else 1-.22*math.exp(-b*9)*cos(b*30); g=.50+.50*smooth((u-.12)/.40); return (g/math.sqrt(q),g/math.sqrt(q),g*q)
    return dict(kind=kind,scale=scale,m=m,sc=sc,on=lambda t:t>=t0,fly=lambda t:(t-t0)*42 if t0<=t<t0+dur+.12 else None,quack=quack,turn=turn or c(0),nod=nod or c(0),own=True,**k)
TAB=(-.03,-.14,.76)
TD=dict(kind='white',scale=.85,own=True)      # the first duck, once it is standing on the table
def tabduck(yaw=35,quack=(),turn=None,nod=None): return dict(TD,m=lambda t:stand(TAB,yaw,t),quack=quack,turn=turn or (lambda t:.5*sin(t*1.3)),nod=nod or c(0))
SECOND=(.20,-.22,.76)
def burst(t0,n=46,slow=.42,seed=5,span=2.2):
    """the lot, in slow motion"""
    r=random.Random(seed); L=[]; K=['white','mallard','hen','yellow','black']; f=GM.to_3x3()@V((0,-1,0)); s=GM.to_3x3()@V((1,0,0))
    for i in range(n):
        a=t0+span*(i/n)**1.15; d=(f*1.+s*r.gauss(.05,.42)+V((0,0,r.uniform(.0,.62)))).normalized(); v=r.uniform(2.4,5.0); w=r.uniform(9,14); ph=r.uniform(0,6); rl=r.uniform(-.5,.5); spin=r.uniform(-1.6,1.6)
        def m(t,a=a,d=d,v=v,rl=rl,spin=spin):
            u=max(0,t-a)*slow; p=MOUTH+d*v*u+V((0,0,.9*max(0,u-.10)-2.1*u*u)); p.z=max(p.z,.0); p.y=min(p.y,2.9); p.x=min(p.x,4.6); h=d*v+V((0,0,-4.2*u)); yaw=math.atan2(h.x,-h.y)+spin*u; pit=-math.atan2(h.z,math.hypot(h.x,h.y))*.6
            return Matrix.Translation(p)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(pit,4,'X')@Matrix.Rotation(rl,4,'Y')
        L.append(dict(kind=K[i%5],tag=f'b{i%2}',scale=r.uniform(.80,1.),m=m,on=lambda t,a=a:t>=a,fly=lambda t,w=w,ph=ph:t*w+ph,sc=lambda t,a=a:.45+.55*smooth(((t-a)*slow-.05)/.10),shared=1))
    return L
SPOTS=[(-.03,-.14,.76,35,'white'),(.20,-.22,.76,-30,'mallard'),(-.24,.02,.76,120,'yellow'),(.16,.06,.76,-120,'hen'),(-.62,-1.05,0,20,'hen'),(-.18,-.92,0,-40,'white'),(.38,-1.10,0,70,'mallard'),(.95,-.85,0,10,'yellow'),(1.45,-.55,0,-60,'black'),(-1.65,-.95,0,50,'black'),(-1.95,.10,0,100,'white'),(1.75,.35,0,-100,'white'),(1.35,.95,0,-30,'hen'),(-.45,1.55,0,15,'yellow'),(.85,1.55,0,-15,'black'),(-1.55,1.35,0,40,'mallard'),(2.35,-.95,0,-80,'mallard'),(-2.45,-.75,0,60,'yellow'),(2.75,.55,0,-50,'hen'),(-2.6,.75,0,90,'hen'),(1.9,1.55,0,10,'white'),(-2.1,2.2,0,-20,'black'),(.35,2.55,0,0,'white'),(1.35,2.45,0,25,'mallard'),(-3.2,1.62,.76,30,'white'),(-3.42,1.90,.76,-20,'mallard'),(3.0,1.70,.76,-30,'yellow'),(2.84,1.98,.76,40,'hen'),(3.3,.85,0,-70,'white'),(-1.05,2.2,.76,10,'hen'),(-1.32,2.42,.76,50,'yellow'),(3.55,-.35,0,-110,'black'),(-.95,-1.75,0,10,'mallard'),(.75,-1.85,0,-150,'white')]
def settled(skip=(),shuffle=0):
    L=[]
    for i,(x,y,z,yw,k) in enumerate(SPOTS):
        if i in skip: continue
        L.append(dict(kind=k,tag=f'b{i%2}',scale=.85+.13*((i*7)%5)/5,m=lambda t,x=x,y=y,z=z,yw=yw,i=i:Matrix.Translation((x,y,z+.012*abs(sin(t*4+i))*(i%3==0)))@Matrix.Rotation(rad(yw)+.35*sin(t*.9+i*1.7),4,'Z')@Matrix.Rotation(.06*sin(t*4+i)*(i%3==0),4,'Y'),shared=1))
    return L
RIDERS=[dict(kind='mallard',tag='b0',scale=.9,on_=('g',(-.20,.05,2.055,25))),dict(kind='yellow',tag='b1',scale=.75,on_=('g',(.24,.02,2.055,-30)))]
HAT=dict(kind='hen',tag='b1',scale=.42,on_=('hat',(0,-.035,.205,30)))
W=dict(at=(.08,.98),yaw=0,clip='77_02',t0=2.2,time=.4)
def Wt(**k): return dict(dict(W,hands=hands(**BACK),look=lambda t:((-.2,-.4,1.2),.7),face={'smile':[[0,0]]},blinks=[.9,3.1]),**k)
shiver=lambda t:.25+.75*smooth(t/3.2)
KISS=dict(gt=15.,r=1.73,lean=.42); GF=GM.to_3x3()@V((0,-1,0)); GS=GM.to_3x3()@V((1,0,0)); KM=GM.translation+GF*.80
def kiss_pos(t): u=smooth((t-.05)/1.05); p=DM.translation.lerp(GM.translation+GF*(KISS['r']+.12*smooth((t-2.35)/.45)),u); return put(p.x,p.y,-58-62*u)
SHOTS=[
 dict(id='S01',s=6.0,board=[4.6],name='First date',size='Wide',vo=[('g1',1.25)],what='A candle-lit restaurant. Gary, a vending machine in a bow tie, waits for his date. "Okay. Be cool, Gary. Nobody has to know about the ducks."',
  g=G(look=seq([0,(1.,0.)],[1.0,(1.,0)],[1.5,(-.2,.0)],[3.0,(-.3,-.1)],[3.5,(.5,-.2)],[4.6,(.9,.05)]),lid=blink(.8,2.4,4.2),brow=c(.6),tilt=lambda t:(0,1.6*sin(t*2.1)*(1-smooth((t-1)/.5)))),
  cam=dict(at=seq([0,(.55,-3.9,1.42)],[6,(.10,-2.75,1.42)]),look=seq([0,(.0,0,1.18)],[6,(-.42,0,1.30)]),lens=30,fstop=5.6,focus=(-.75,-.25,1.5))),
 dict(id='S02',s=3.3,board=[.75],name='Not tonight',size='Close-up',vo=[('g2',1.35)],what='A duck pokes its head out of his mouth. "Shh! Not tonight!" It goes back in.',
  g=G(look=seq([0,(.8,0)],[.42,(.8,0)],[.55,(0,-1.)],[2.2,(0,-1.)],[2.6,(-.9,0)],[3.0,(.9,0)]),lid=blink(3.05,base=.02),brow=seq([0,.2],[.5,.9]),by=seq([.4,0],[.55,1.],[3,.4]),flap=seq([0,0],[.25,.05],[.40,1.10],[1.24,1.10],[1.36,.0]),talk=.8,tilt=seq([0,(0,0)],[.4,(1.5,0)],[1.2,(1.5,0)],[1.35,(-2.,0)],[2.,(0,0)])),
  ducks=[dict(kind='white',scale=.95,own=True,tuck=1.,m=lambda t:GM@Matrix.Translation((0,-.10-.175*smooth((t-.32)/.14)+.30*smooth((t-1.18)/.14)+.20*(1-smooth((t-.2)/.2)),1.005)),on=lambda t:t<1.36,quack=(.62,.95),turn=seq([.45,0],[.6,.8],[.85,.8],[1.0,-.8]))],
  cam=dict(at=gl(.42,-1.95,1.60),look=gl(.03,-.4,1.565),lens=41,fstop=5.6,focus=gl(0,-.45,1.5))),
 dict(id='S03',s=5.6,board=[4.3],name='A regular human lady',size='Medium wide',vo=[('d1',1.35)],what='Denise arrives: trench coat, big hat, sunglasses, orange feet. "Gary? Hi! I\'m Denise. A regular human lady."',
  g=G(m=put(-1.0,0,72),look=look(.4),tilt=seq([0,(0,0)],[1.6,(0,0)],[2.0,(-2.5,0)],[2.6,(0,0)])),
  d=Dn(m=lambda t:put(.92+2.5*(1-min(1,t/2.3))**1.15,-.10*(1-min(1,t/2.3)),-90+32*smooth((t-2.0)/.6)),sway=lambda t:.085*sin(t*11)*(1-smooth((t-2.1)/.4)),step=lambda t:1-smooth((t-2.1)/.3),ph=lambda t:t*11,bob=lambda t:.02*abs(sin(t*11))*(1-smooth((t-2.1)/.4)),turn=seq([0,0],[2.0,0],[2.6,-.55]),nod=seq([0,0],[2.6,-.15],[3.6,.1],[4.4,-.15]),arms=seq([0,(0,0)],[2.7,(0,0)],[3.0,(1.0,0)],[3.25,(.75,0)],[3.5,(1.0,0)],[4.0,(0,0)])),
  cam=dict(at=seq([0,(-.62,-2.35,1.38)],[5.6,(-.30,-2.20,1.38)]),look=seq([0,(1.05,.1,.86)],[2.6,(.55,.1,.92)],[5.6,(.52,.1,.96)]),lens=26,fstop=5.6,focus='d')),
 dict(id='S04',s=4.9,board=[.9],name='Smitten',size='Close-up',vo=[('g3',.25)],what='"Wow. And I\'m... a regular vending machine." Six ducks look out of his window.',
  g=G(look=seq([0,(.8,-.2)],[1.3,(.8,-.2)],[1.7,(-.7,.4)],[2.7,(-.7,.4)],[3.0,(.8,-.2)]),lid=blink(1.25,1.45,4.4,base=.0),low=c(.1),brow=seq([0,.7],[1.4,.2],[2.,.9]),by=c(.7),tilt=seq([0,(2,0)],[1.,(2,0)],[2.,(0,-1.5)],[3.,(0,1)]),talk=.8),
  cam=dict(at=[[0,gl(.62,-2.62,1.52)],[4.9,gl(.56,-2.42,1.52)]],look=gl(.0,-.4,1.36),lens=38,fstop=5.6,focus=gl(0,-.4,1.6))),
 dict(id='S05',s=3.5,board=[1.2],name='So, what do you sell?',size='Close-up',vo=[('d2',.25)],what='"So, Gary. What do you sell?"',
  d=Dn(lean=lambda t:.05*smooth(t/1.5),nod=seq([0,-.1],[2.,-.2],[2.4,.1])),cam=dict(at=dl(.22,-1.72,1.50),look=dl(-.02,0,1.40),lens=47,fstop=4,focus='d')),
 dict(id='S06',s=5.0,board=[2.6],name='Normal things',size='Two shot',vo=[('g4',.15)],what='"Oh, you know. Chips. Gum. Normal things." The specials board behind them is not helping.',
  g=G(look=seq([0,(.9,-.2)],[1.4,(.9,-.2)],[1.7,(-.6,.6)],[3.0,(-.6,.6)],[3.3,(.9,-.2)]),lid=blink(1.5,3.2),brow=c(.6),tilt=lambda t:(0,1.2*sin(t*2.6))),d=Dn(),
  cam=dict(at=seq([0,(.02,-2.75,1.46)],[5,(.02,-2.55,1.46)]),look=(.02,0,1.30),lens=33,fstop=5.6,focus=(-.6,-.2,1.5))),
 dict(id='S07',s=3.3,board=[1.3],name='I love chips',size='Medium close',vo=[('d3',.10)],what='"Ooh! I would love some chips!" She claps her wings. That is not good news.',
  d=Dn(arms=lambda t:(.75+.25*sin(t*21),.75+.25*sin(t*21)) if .1<t<2.6 else (.1,.1),bob=lambda t:.025*abs(sin(t*10.5))*(t<2.6)),cam=dict(at=dl(.30,-1.95,1.42),look=dl(0,0,1.30),lens=44,fstop=4,focus='d')),
 dict(id='S08',s=3.4,board=[1.7],name='B4',size='Close on the glass',what='Coin. Button. A coil turns, and a duck slides forward. The label says CHIPS.',
  g=G(vend=(.95,2.4),disp=[(0,'HELLO'),(.35,'B4'),(1.0,'CHIPS')],wild=c(.0),tilt=c((0,0)),brow=c(.9)),cam=dict(at=[[0,gl(.12,-1.50,1.02)],[3.4,gl(.06,-1.32,1.02)]],look=gl(-.03,-.3,.965),lens=42,fstop=5.6,focus=gl(-.1,-.32,.95))),
 dict(id='S09',s=5.5,board=[.72,3.2],name='That\'s chips',size='Side on',vo=[('g5',2.55)],what='It is a duck. It lands on the table and quacks. Nobody moves. "That\'s... chips."',
  g=G(flap=seq([0,0],[.15,.12],[.25,.05],[.38,1.],[.70,1.],[.95,0]),look=seq([0,(.8,0)],[.9,(.4,-.9)],[1.7,(.4,-.9)],[2.3,(.9,-.2)],[4.8,(.9,-.2)],[5.0,(-.7,.3)]),lid=blink(2.2,4.7,base=.04),brow=seq([0,.4],[1.,1.]),tilt=seq([0,(0,0)],[.3,(-4,0)],[.42,(5,0)],[.9,(0,0)])),
  d=Dn(turn=seq([0,-.62],[.7,-.62],[1.0,-.45],[2.2,-.45],[2.5,-.65]),nod=seq([0,-.1],[.8,-.1],[1.1,.55],[2.2,.55],[2.5,-.1])),ducks=[pop(.36,TAB,35,quack=(1.45,1.80),turn=seq([1.,0],[1.3,.7],[2.0,.7],[2.4,-.8],[3.4,-.8],[3.8,.5]))],
  cam=dict(at=(.0,-2.55,1.36),look=(0,0,1.20),lens=34,fstop=5.6,focus=(-.03,-.14,1.0))),
 dict(id='S10',s=3.6,board=[2.0],name='My stomach',size='Medium close',vo=[('d4',1.35)],what='Her coat answers: QUACK. She looks down at it. "That was my stomach!"',
  d=Dn(kick=seq([.28,0],[.36,1.],[.55,0],[.66,0],[.74,1.],[.95,0]),turn=seq([0,-.6],[.5,-.6],[.8,0],[1.2,0],[1.45,-.6]),nod=seq([0,-.1],[.5,-.1],[.75,.9],[1.2,.9],[1.45,-.15]),arms=seq([.8,(0,0)],[1.3,(.45,.45)],[3.,(.45,.45)])),cam=dict(at=dl(.30,-2.05,1.40),look=dl(0,0,1.22),lens=42,fstop=4,focus='d')),
 dict(id='S11',s=5.2,board=[3.0],name='Is the duck dining with you?',size='Medium',vo=[('w1',.45)],what='The waiter. "Sir. Is the duck... dining with you?"',
  w=Wt(look=lambda t:(V((-1.0,-.3,1.62)).lerp(V((0,-.12,.98)),smooth((t-1.7)/.35)-smooth((t-3.5)/.3)),.85),hands=hands(L=BACK['L'],R=H(lambda t:[.17,.30+.08*smooth((t-1.7)/.4),-.20],(.1,1,-.15),(-.2,.1,1),12,w=lambda t:smooth((t-1.5)/.4)-smooth((t-4.3)/.5)))),
  ducks=[tabduck(150,turn=seq([0,.2],[1.8,.2],[2.2,-.5],[3.4,-.5],[3.7,.6]),nod=c(-.6))],cam=dict(at=(-.02,-1.78,1.36),look=(.06,.95,1.27),lens=34,fstop=5.6,focus='w')),
 dict(id='S12',s=3.8,board=[.65,2.6],name='What duck?',size='Wide two shot',vo=[('g6',.15),('d5',.22)],what='Both, at once: "What duck?" Another duck comes out.',
  g=G(look=seq([0,(.9,.1)],[1.5,(.9,.1)],[1.7,(.3,-1)],[2.6,(.3,-1)],[2.9,(-.8,0)]),lid=blink(1.45,base=.0),brow=c(1.),flap=seq([1.55,0],[1.70,1.],[2.0,1.],[2.2,0]),tilt=seq([0,(0,0)],[1.5,(-3,0)],[1.72,(5,0)],[2.2,(0,0)])),d=Dn(turn=seq([0,.1],[1.7,.1],[2.0,-.5]),nod=seq([0,-.1],[2.1,.5])),w=Wt(look=lambda t:(V((-.8,-.3,1.5)).lerp(V((.15,-.2,1.)),smooth((t-2.2)/.3)),.85),blinks=[1.2,3.2]),
  ducks=[tabduck(20),pop(1.68,SECOND,-30,'mallard',quack=(2.65,3.0))],cam=dict(at=(.0,-2.75,1.44),look=(0,.2,1.28),lens=33,fstop=8,focus=(-.3,0,1.4))),
 dict(id='S13',s=4.7,board=[3.2],name='I can\'t hold it',size='Close-up',vo=[('g7',.15)],what='He starts to rattle. "Denise... I can\'t hold it! I can\'t hold it!"',alarm=1,
  g=G(shake=shiver,look=lambda t:(.7+.2*sin(t*19),-.2+.2*sin(t*23)),lid=seq([0,.12],[1.4,.0],[2.8,.0],[3.0,.45],[4.7,.55]),low=seq([0,.1],[2.8,.1],[3.0,.55]),brow=seq([0,.9],[2.8,1.],[3.0,-.7]),squash=lambda t:1+.035*sin(t*13)*shiver(t)-.03*smooth((t-3.6)/1.),wild=lambda t:.3+.7*smooth(t/3),talk=.75,win=lambda t:1+.6*sin(t*31)*smooth(t/2.5),disp=[(0,'ERR'),(1.0,'DUCK'),(1.6,'ERR'),(2.2,'DUCK'),(2.7,'ERR'),(3.1,'DUCK'),(3.5,'DUCK!')]),
  cam=dict(at=[[0,gl(.48,-2.85,1.50)],[4.7,gl(.30,-2.10,1.52)]],look=[[0,gl(0,-.4,1.34)],[4.7,gl(0,-.4,1.45)]],lens=38,fstop=5.6,focus=gl(0,-.45,1.5),shake=[[0,.0],[3,.006],[4.7,.014]])),
 dict(id='S14',s=5.0,board=[1.5,3.6],name='All of them',size='Wide, slow motion',what='Slow motion. Every duck he has ever had.',blur=1,
  g=G(flap=seq([.10,0],[.20,1.12],[4.,1.12],[4.6,.9]),shake=seq([0,.6],[.3,.35],[4,.12]),look=c((.1,.2)),lid=c(.0),low=c(.0),brow=c(1.),by=c(1.),tilt=seq([0,(-5,0)],[.35,(-7,0)],[4.8,(-3,0)]),wild=c(.4)),
  d=Dn(turn=c(-.6),nod=seq([0,-.1],[1.,-.7]),lean=seq([.4,0],[1.3,-.16]),arms=seq([.4,(0,0)],[1.4,(1.1,1.2)]),quack2=seq([.6,0],[1.2,.8],[4,.8])),w=Wt(time=.1,look=lambda t:((-.7,-.2,1.6),.9),face={'gape':[[.5,0],[1.4,.7]],'shock':[[.4,0],[1.,1.]]},blinks=[],lean=seq([.5,(0,0)],[1.8,(-9,0)])),
  ducks=burst(.18)+[tabduck(20,nod=c(-.5)),dict(TD,kind='mallard',m=lambda t:stand(SECOND,-30,t),quack=(),turn=c(.4),nod=c(-.6))],feathers=(60,.3),cam=dict(at=seq([0,(.62,-3.55,1.30)],[5,(.35,-3.95,1.42)]),look=seq([0,(-.1,0,1.25)],[5,(.15,0,1.32)]),lens=28,fstop=8,focus=(-.2,-.3,1.4))),
 dict(id='S15',s=4.7,board=[1.6],name='It\'s always been ducks',size='Medium wide',vo=[('g8',.55)],what='Silence. Ducks on everything. "It\'s ducks. It\'s always been ducks."',
  g=G(look=seq([0,(0,-.8)],[2.4,(0,-.9)],[3.0,(.8,-.5)]),lid=seq([0,.38],[2.,.45],[3.,.35]),low=c(.15),brow=c(1.),tilt=seq([0,(3,0)],[1.4,(4.5,0)],[2.2,(5.5,0)]),talk=.55,squash=seq([0,1.],[1.6,.985]),win=c(.45),d_out=1),d=Dn(turn=c(-.6),nod=c(.0)),
  ducks=settled()+RIDERS+[HAT],feathers=(34,-3.),cam=dict(at=[[0,(.62,-3.05,1.52)],[4.7,(.42,-2.75,1.52)]],look=(-.30,0,1.10),lens=30,fstop=8,focus=(-.7,-.2,1.5))),
 dict(id='S16',s=3.8,board=[2.3],name='Me too',size='Close-up',vo=[('d6',.15)],what='She lowers her sunglasses. "Gary... I have something to tell you, too."',
  d=Dn(glasses=seq([.7,0],[1.25,.62]),nod=seq([0,.1],[.7,.35],[1.4,.10],[3.4,.0]),turn=c(-.55)),ducks=settled()+[HAT],feathers=(20,-4.),cam=dict(at=[[0,dl(.26,-1.72,1.55)],[3.8,dl(.22,-1.55,1.53)]],look=dl(-.02,0,1.45),lens=47,fstop=4,focus='d')),
 dict(id='S17',s=3.6,board=[2.5],name='The truth',size='Full length',what='She opens the coat. It is ducks all the way down.',
  d=Dn(glasses=c(.62),open=seq([.45,0],[.95,1.08],[1.15,1.]),arms=seq([.2,(0,0)],[.5,(.5,.5)],[1.,(.25,.25)]),turn=c(-.3),nod=c(.0),stackf=lambda i,t:dict(quack=max([0]+[sin(pi*(t-a)/.26) for a in(1.55+.17*i,2.75) if a<t<a+.26]),turn=.35*sin(t*1.6+i*2.2),nod=0),qq=(2.75,)),
  ducks=settled(skip=(0,1,2,3,5,6,7,33,4,32))+[HAT],cam=dict(at=[[0,dl(1.15,-3.55,1.20)],[3.6,dl(1.05,-3.30,1.16)]],look=dl(0,0,.93),lens=39,fstop=5.6,focus=dl(0,-.2,1.0))),
 dict(id='S18',s=3.1,board=[1.0],name='Which one is Denise?',size='Close-up',vo=[('g9',.2)],what='"Which one of you... is Denise?"',
  g=G(look=seq([0,(.8,.2)],[.8,(.8,-.9)],[1.5,(.8,-.2)]),lid=blink(.4,.6,2.8,base=.05),low=c(.1),brow=seq([0,.3],[1.4,.9]),by=c(.8),tilt=seq([0,(0,0)],[1.4,(0,3.5)]),talk=.7,win=c(.5)),ducks=settled()+RIDERS,cam=dict(at=gl(.46,-2.25,1.60),look=gl(0,-.4,1.68),lens=37,fstop=5.6,focus=gl(0,-.45,1.6))),
 dict(id='S19',s=4.0,board=[.9,2.6],name='We take turns',size='Medium, tilting down',vo=[('b1',1.9)],what='The ducks look at each other. The bottom one, in a voice like gravel: "We take turns."',
  d=Dn(glasses=c(.62),open=c(1.),arms=c((.25,.25)),turn=seq([0,-.3],[.4,0]),nod=seq([.3,0],[.6,.9],[3,.7]),stackf=lambda i,t:dict(turn=curve([[.25,0],[.55,(.9,-.9,.9,-.9)[i]],[1.05,(.9,-.9,.9,-.9)[i]],[1.35,(-.9,.9,-.9,-.35)[i] if i else -.35],[4,(-.6,.6,-.6)[i-1] if i else -.35]],t),nod=(0 if i==0 else curve([[1.3,0],[1.8,.8]],t)),quack='b' if i==0 else 0)),
  ducks=settled(skip=(0,1,2,3,5,6,7,33,4,32)),cam=dict(at=seq([0,dl(.95,-2.45,1.15)],[1.2,dl(.95,-2.45,1.15)],[2.0,dl(.75,-1.70,.52)]),look=seq([0,dl(0,0,1.0)],[1.2,dl(0,0,1.0)],[2.0,dl(0,-.1,.42)]),lens=40,fstop=5.6,focus=dl(0,-.25,.8))),
 dict(id='S20',s=5.6,board=[1.75,4.0],name='The kiss',size='Side on',what='They lean in. Bill meets flap. Something in Gary goes clunk, and out drops... a bag.',
  g=G(look=seq([0,(.1,-.3)],[1.4,(0,-.3)],[2.3,(0,-.3)],[2.6,(0,.2)],[4.1,(0,-1.)]),lid=seq([0,.15],[1.3,1.],[2.2,1.],[2.45,.0],[5,.0]),low=c(.1),brow=seq([0,.5],[2.4,.5],[2.6,1.]),by=seq([2.3,0],[2.6,1.]),tilt=seq([.2,(0,0)],[1.45,(KISS['gt'],0)],[2.2,(KISS['gt'],0)],[2.8,(0,0)]),shake=seq([2.5,0],[2.8,.45],[3.5,.6],[3.62,0]),flap=seq([1.0,0],[1.45,.36],[2.15,.36],[2.35,0],[3.55,0],[3.68,1.],[4.1,1.],[4.4,.0]),wild=seq([2.4,0],[3.,.5],[3.7,0]),win=seq([2.4,.5],[3.5,1.6],[4,1.])),
  d=Dn(m=kiss_pos,step=lambda t:1-smooth((t-1.0)/.2),ph=lambda t:t*13,open=seq([0,.8],[.45,.0]),glasses=c(.62),lean=seq([.3,0],[1.45,KISS['lean']],[2.2,KISS['lean']],[2.7,0]),turn=seq([0,-.4],[.9,0]),nod=seq([.5,0],[1.4,-.6],[2.2,-.6],[2.7,0],[4.0,0],[4.3,.8]),arms=seq([0,(.2,.2)],[1.2,(.5,.5)],[2.3,(.5,.5)],[2.8,(0,0)])),
  chips=dict(t0=3.68,src=GM.translation+GF*.46+V((0,0,1.33)),to=V((-.17,-.13,.80))),ducks=settled(skip=(0,1,2,3,4,5,6,7,8,32,33))+RIDERS+[HAT],hearts=1.5,cam=dict(at=seq([0,KM-GS*2.75+GF*.75+V((0,0,1.40))],[1.5,KM-GS*2.15+GF*.60+V((0,0,1.40))],[2.4,KM-GS*2.15+GF*.60+V((0,0,1.40))],[3.3,KM-GS*3.0+GF*.75+V((0,0,1.25))]),look=seq([0,KM+V((0,0,1.25))],[1.5,KM+V((0,0,1.33))],[2.4,KM+V((0,0,1.33))],[3.3,KM+V((0,0,1.08))]),lens=36,fstop=5.6,focus=KM+V((0,0,1.3)))),
 dict(id='S21',s=4.0,board=[1.0],name='Chips!',size='Close-up',vo=[('g10',.2)],what='"Chips?! ...That\'s never happened before."',
  g=G(look=seq([0,(.35,-1.)],[1.2,(.35,-1.)],[1.7,(.85,-.2)]),lid=blink(1.4,1.6,3.6,base=.0),low=seq([1.4,.0],[2.,.45]),brow=c(.8),by=c(1.),tilt=seq([0,(4,0)],[1.3,(4,0)],[1.8,(0,0)],[3,(0,3)]),talk=.8),
  ducks=settled(skip=(0,1,2,3))+RIDERS,cam=dict(at=gl(.50,-2.55,1.46),look=gl(.08,-.4,1.40),lens=36,fstop=8,focus=gl(0,-.45,1.5))),
 dict(id='S22',s=4.9,board=[2.1],name='No outside food',size='Medium',vo=[('w2',.85)],what='The waiter, duck on his head, picks up the bag. "Sir. No outside food."',end=1,
  w=Wt(look=lambda t:((-1.0,-.4,1.60),.8),hands=hands(L=BACK['L'],R=H([.21,.33,.08],(-.25,.45,.85),(-.5,.75,0),46)),blinks=[.5,3.0]),bag=1,ducks=settled(skip=(0,1,2,3,14,22))+[dict(kind='white',own=True,scale=.80,on_=('w',(0,.0,.0,0)),quack=(3.35,3.70),turn=seq([0,.6],[1.8,.6],[2.4,0],[3.1,0]),nod=c(.1))],feathers=(16,-3.),
  cam=dict(at=[[0,(-.10,-1.36,1.50)],[4.9,(-.08,-1.16,1.52)]],look=(.04,.95,1.52),lens=36,fstop=5.6,focus='w')),
]
START={};x=0.
for s in SHOTS: START[s['id']]=x; x+=s['s']
TOTAL=x
