"""FARTY BOYS, the promo. Ten seconds: come down to the Farty Boys. 24 pictures a second, metres and seconds.
n the noisy man, k j the cops, l the librarian, q the mime, s Shrimp Detective. 120 beats a minute, a beat is 12 pictures. The car and the tower: party.py. The words on the picture: sup."""
import math
from mathutils import Vector
from motion import curve, smooth
import moves as MV
import party as PY
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
F0=dict(world=dict(hydrant=0)); LOUD=lambda t:1.
def hops(*L):
    """[(start, length, height, nose), ...]: a parabola each, and springs that give way on the ground in between"""
    def go(t):
        for a,d,h,n in L:
            u=(t-a)/d
            if 0<=u<=1: return (h*4*u*(1-u),n*sin(pi*u)*(1 if u<1 else 0)+n*.25*cos(pi*u),0.,0.)
        q=min([abs(t-a) for a,d,h,n in L]+[abs(t-a-d) for a,d,h,n in L]); return (0,0,0,max(0,1-q/.05)*0+min(1,q/.045))
    return go
def tw(ph=0,k=1.): return lambda t:MV.twerk(t,2.,ph,k)
def sell(on,to,side='Right'):
    """twerks with one hand on his knee while the other one points at you. on(t) 0..1; to: car-frame point"""
    def go(t,a):
        o=MV.on_knees(t,a); u=on(t)
        if u>0:
            c,_=a.chest(t); R=a.world(t).to_3x3(); sx=-1 if side=='Right' else 1; w=dict(at=c+R@V((sx*.34,-.44,-.02+.04*sin(t*4*pi))),dir=R@V((-sx*.10,-1,.08)),palm=R@V((-sx*.3,0,-1)),grip=70,point=1,pole=R@V((sx*.9,.2,-.6))); x=o[side]; o[side]={**w,**{n:V(x[n]).lerp(V(w[n]),u) for n in('at','dir','palm','pole')},'grip':x['grip']*(1-u)+w['grip']*u}
        return o
    return go
def P(seat,dance=None,hands=MV.on_knees,**k): d=dict(clip='77_02',t0=2.2,time=.0,seat=seat,plant=True,dance=dance or tw(),hands=hands,face={},blinks=[]); d.update(k); return d
joy={'smile':[[0,.6]],'shock':[[0,.35]]}; stern={'frown':[[0,.75]],'smile':[[0,-.2]]}; FL,DK=PY.FLOOR,PY.DECK
SHOUT=lambda t0:{'smile':[[0,.5]],'shock':[[0,.2],[t0,.2],[t0+.08,.9],[t0+1.,.6]]}
def crew(a=62,eye=(3.,-6.,1.4),n=None,ph=0,**k):
    """five people in one car. a: which way they face, degrees from the front of the car"""
    e=dict(eye=eye,**k); m=lambda seat,ph,face,x={}:P(**{'seat':seat,'dance':tw(ph),'face':face,**e,**x}); e.pop('face',None) if n and 'face' in n else 0
    return dict(n=m((.30,-.72,FL,0),ph,joy,n or {}),k=m((-.38,-.12,FL,a),ph+.25,stern),j=m((.36,.52,FL,a),ph+.5,stern),l=m((-.36,1.14,FL,a),ph+.75,joy),q=m((.10,2.08,DK,a),ph,{'shock':[[0,.8]]}))
BAND=dict(set='street',**F0,band=LOUD,sign='FARTY BOYS',head='US')
KEY=[((-2.2,-7.0,3.4),(0,-2.2,1.2),1.2,230,(1,.88,.74)),((3.4,-6.2,2.8),(.2,-2.2,1.1),1.,130,(.66,.78,1.))]
# ------------------------------------------------ 1. come down
SH('Come down',2.0,'Wide','A pink car bounces outside the bank with five people twerking in it. "Come down to the Farty Boys!"',**BAND,exposure=.85,vo=[('n1',.12)],
 ride=dict(at=(.1,-2.3),yaw=58,path=hops((.04,.42,.35,5),(.54,.42,.55,-6),(1.04,.42,.95,7),(1.54,.60,1.25,8)),fill=KEY,toots=[(.04,.6,5),(1.04,.8,6)]),**crew(-10,(-.4,-7.6,1.9),dict(seat=(.30,-.72,FL,-42),hands=sell(lambda t:smooth((t-.7)/.2),0),dance=tw(0,.8)),eyeworld=1),
 cam=dict(at=[[0,(-.6,-8.4,1.75)],[2.,(-.3,-7.0,1.55)]],look=[[0,(-.1,-2.2,1.30)],[1.5,(-.1,-2.2,1.45)],[2.,(-.1,-2.2,2.0)]],lens=29,fstop=11,focus=(.1,-2.3,1.3),jit=.004),sup=[(.95,1.95,'COME ON DOWN!','one')],board=[.25,.75,1.3])
# ------------------------------------------------ 2. you
SH('You can become one',2.0,'Medium','He points at you while eight storeys go past behind him. "You can become a Farty Boy!"',set='street',**F0,tower=1,glow=lambda t:.6,blur=1,exposure=.85,vo=[('n2',.10)],
 ride=dict(at=(.6,-2.6),yaw=12,path=lambda t:(27.*4*(u:=min(1,max(0,(t+.10)/2.2)))*(1-u),6*sin(t*2*pi),3*sin(t*3),0.),fill=[((-1.2,-6.4,2.9),(.6,-2.8,1.3),.8,100,(1,.88,.74)),((3.2,-5.6,2.4),(.6,-2.4,1.2),.8,70,(.6,.75,1.))]),
 **crew(78,(-1.,-2.75,1.85),dict(seat=(.05,-.80,FL,-14),hands=sell(lambda t:smooth((t-.05)/.18),0),dance=tw(0,.8),face={'smile':[[0,.8]],'shock':[[0,.5]]})),
 cam=dict(ride=1,at=[[0,(.10,-5.75,1.95)],[2.,(.20,-5.15,1.85)]],look=(.62,-2.6,1.45),lens=23,fstop=8,focus='n',jit=.006),sup=[(.75,1.95,'BE A FARTY BOY!','top')],board=[.2,.9,1.6])
# ------------------------------------------------ 3. up
SH('Twenty storeys',1.5,'Low wide','From the gutter: the car farts, and goes up twenty storeys.',set='street',**F0,tower=1,glow=lambda t:.6,exposure=.95,vo=[('n3',.42),('k3',.44),('j3',.43)],
 ride=dict(at=(1.6,-1.6),yaw=70,path=lambda t:((0,0,0,min(1,t/.10)*(1-smooth((t-.24)/.06))) if t<.27 else (50.*(1-(1-min(1,(t-.27)/1.05))**2),14*smooth((t-.27)/.3)+6*sin(t*9),62*smooth((t-.35)/.7)+5*sin(t*5),0.)),fill=[((-1.5,-5.0,.5),(1.6,-1.6,1.0),1.,170,(1,.86,.72)),((1.6,-1.8,-2.4),(1.6,-1.6,1.),1.5,420,(1,.45,.8))],lights=2.5,toots=[(.26,2.6,12),(.32,1.6,8)],dust=[(.27,1.3,7)]),
 **crew(0,(-1.6,-7.9,.35),dict(face=SHOUT(.42)),eyeworld=1),
 cam=dict(at=(-1.6,-7.9,.35),look=[[0,(1.0,-1.6,1.9)],[.30,(1.0,-1.6,2.2)],[.62,(.4,3.,19.)],[1.15,(.6,7.,29.)],[1.5,(.6,7.,30.)]],lens=18,fstop=16,focus=(1.,-1.6,3.),jit=.012),board=[.2,.45,.7,1.2])
# ------------------------------------------------ 4. the man on the twentieth floor
APX=lambda t:60.0-9.5*max(0,(.50-t)/.50)**2*(t<.5)+.10*sin(t*4*pi)*(.5<=t<1.65)-(26*(t-1.65)**2 if t>1.65 else 0)
SH('Twentieth floor',2.5,'Two-shot','Shrimp Detective is getting some air on the roof. The car comes up behind him. "Farty Boys!" It goes down again. He says nothing. His tail does.',set='roof',exposure=.95,vo=[('n4',.56),('k4',.58),('j4',.57)],wag=lambda t:(.85*sin(t*2*pi)*smooth((t-.75)/.2),.5*abs(sin(t*2*pi))*smooth((t-.75)/.2)),
 hero=dict(clip='77_02',t0=2.2,time=.0,at=(-1.35,.62),yaw=118,z=59.0,plant=True,dance=MV.stand,look=lambda t:(V((-1.5,5.,60.9)).lerp(V((1.6,-3.2,60.6)),smooth((t-.45)/.22)*(1-smooth((t-2.05)/.2))),.85),face={'frown':[[0,.4]]},blinks=[.25,1.45]),
 ride=dict(at=(1.25,-2.7),yaw=112,path=lambda t:(APX(t),5*sin(t*2*pi),4*sin(t*3+.5),0.),fill=[((.2,4.4,3.2),(1.3,-3.4,1.0),1.4,200,(1,.86,.72)),((4.6,1.5,2.6),(1.3,-3.5,1.2),1.,200,(.62,.76,1.))]),
 **crew(20,(0,5.,61.2),dict(face=SHOUT(.56)),eyeworld=1),
 fill=[((-2.6,3.6,62.4),(-1.2,.6,60.2),.9,240,(1,.84,.66)),((-3.8,-1.2,61.6),(-1.3,.6,60.3),.7,150,(.5,.65,1.))],
 cam=dict(at=[[0,(-.05,4.95,60.75)],[2.5,(-.05,4.6,60.75)]],look=(.0,0,60.52),lens=26,fstop=9,focus='s'),board=[.3,1.2,2.2])
# ------------------------------------------------ 5. come down, again
def SLAM(t):
    if t<.25: return (70*(.25-t)**1.0*1.0,-7,0,0.)
    if t<.36: return (0,0,0,1.)
    return hops((.36,.42,1.0,6),(.80,.20,.12,0),(1.02,.44,.45,-5),(1.5,.44,.45,5))(t)
SH('Farty Boys',2.0,'Wide','It lands. Nobody has stopped twerking. "Farty Boys!"',**BAND,exposure=.85,vo=[('n5',.52),('k5',.54),('j5',.53)],
 ride=dict(at=(.1,-2.3),yaw=-58,path=SLAM,fill=KEY,toots=[(.27,1.3,8),(1.50,1.0,7)],dust=[(.25,1.1,6),(.25,1.1,6)]),**crew(10,(.0,-7.4,1.5),dict(face=SHOUT(.52),dance=MV.switch((0,tw(0)),(.5,MV.pump),d=.2),hands=MV.arms((0,MV.on_knees),(.5,MV.roof()),d=.2)),eyeworld=1),
 cam=dict(at=[[0,(.0,-7.4,1.35)],[2.,(.0,-6.7,1.35)]],look=(.0,-2.2,1.70),lens=25,fstop=11,focus=(0,-2.3,1.3),shock=(.25,.10)),sup=[(.52,2.0,'FARTY BOYS!','title')],board=[.2,.7,1.4])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
ID={x['name']:x['id'] for x in S_}
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],START[x['id']]) for x in S_]
