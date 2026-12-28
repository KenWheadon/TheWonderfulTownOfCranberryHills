"""Shot list for "Mane Street": what happens, when, and where the camera is. Distances in metres, times in seconds."""
import math
from mathutils import Vector, Matrix
import unicorn as U
from motion import curve
CARX,CORX=-8.4,5.4
M=(3.2,-4.5)                 # where the man meets the unicorn
SOFT={'soften':[[0,.4]],'smile':[[0,.2]]}
UX,UY=3.2,-2.45              # where the unicorn stops
def run(x,y0,v,speed=1.,phase=0.):
    def fn(t):
        t=t*speed; return U.gallop(phase+t/U.PERIOD),(x,y0-v*t,0),0,v
    return fn
STOP=1.55
def arrive(t):
    """gallops in from the store and pulls up in front of him"""
    v0=7.5; T0,T1=.35,STOP; dt=T1-T0
    if t<=T0: d=v0*(t-T0); w=0; ph=t
    else: u=min(1,(t-T0)/dt); d=v0*dt*(u-u*u/2); w=u; ph=T0+(t-T0)*(1-.35*u)
    y=UY+v0*dt/2-d; a=U.gallop(.15+ph/U.PERIOD)
    st=present(max(0,t-STOP))
    if w<=0: p=a
    else: p=U.blend(a,st,U.sm(w)); g=U.grounded(p); p=(p[0],p[1]*(1-w)+g[1]*w)
    return p,(UX,y,0),0,v0*(1-w)
def present(t,neck=None,head=0,yaw=0,lift=0):
    b=math.sin(t*1.7)*.8; n=curve([[0,16],[1.1,-10]],t) if neck is None else neck
    return U.grounded(U.stand(neck=n+b,head=4+head,yaw=yaw,lift=lift))
def give(t): return present(9,neck=curve([[0,-10],[1.5,-10],[2.3,-2]],t),head=curve([[1.5,0],[2.3,4]],t)),(UX,UY,0),0,.3
def toss(t):
    n=12+curve([[.8,0],[1.05,14],[1.4,-9],[1.75,12],[2.1,-6],[2.6,2]],t); return present(t,neck=n,head=3,yaw=curve([[2.8,0],[3.4,-10]],t),lift=curve([[2.5,0],[2.8,.8],[3.1,.8],[3.4,0]],t)),(UX,UY,0),0,.3
def axes(X,Y,at):
    X=Vector(X).normalized(); Z=X.cross(Vector(Y)).normalized(); Y=Z.cross(X); m=Matrix((X,Y,Z)).transposed().to_4x4(); m.translation=Vector(at); return m
def in_mouth(t,c): 
    m=Vector(c['mouth_at'](t)); return axes((-.12,-1,-.10+.04*math.sin(t*9)),(-.15,0,1),m+Vector((-.035,.02,-.005)))
TAKE=1.25
def grab(t,c):               # wrist path of the right hand in S13
    m=Vector(c['mouth_at'](min(t,TAKE))); at=m+Vector((-.03,-.345,-.055)); rest=Vector((M[0]-.10,M[1]+.36,1.30))
    if t<TAKE: return at
    u=U.sm((t-TAKE)/.9); return at.lerp(rest,u)
def hands_grab(t,c): return {'Left':dict(at=(0,0,0),w=0),'Right':dict(at=grab(t,c),w=curve([[.2,0],[1.1,1]],t),dir=(.05,-1,.10),palm=(1,0,-.15),grip=.42,pole=(-.55,.2,-.8))}
def bill_grab(t,c):
    if t<TAKE: return in_mouth(t,c)
    A=in_mouth(TAKE,c); off=A.translation-grab(TAKE,c); u=U.sm((t-TAKE)/.9); m=A.copy(); m.translation=grab(t,c)+off; return m
HOLD=Vector((M[0]-.16,M[1]+.40,1.34))
def hold(t): return HOLD+Vector((0,0,curve([[0,0],[.7,.05],[2.2,.05],[2.8,-.10]],t)))
def hands_hold(t,c): return {'Left':dict(at=(0,0,0),w=0),'Right':dict(at=hold(t),w=1,dir=(.35,-.7,.62),palm=(1,.1,-.1),grip=.42,pole=(-.55,.2,-.8))}
def bill_hold(t,c): X=Vector((.12,-.95,-.28)).normalized(); return axes(X,(-.1,-.2,1),hold(t)+Vector((-.060,.115,.10))-X*.20)

CHEST=Vector((M[0]-.17,M[1]+.27,1.20))
def hands_chest(t,c): return {'Left':dict(at=(0,0,0),w=0),'Right':dict(at=CHEST,w=1,dir=(.35,-.45,.82),palm=(1,.1,-.3),grip=.42,pole=(-.6,.4,-.7))}
def bill_chest(t,c):
    X=Vector((.12,-.95,-.20)).normalized(); return axes(X,(-.1,-.2,1),CHEST+Vector((-.055,.075,.135))-X*.17)

SHOTS=[
 dict(id='S01',s=4.5,board=[1.5],name='The empty cart',size='Wide',what='He has loaded his car. The cart is empty, and the lot is quiet.',
  man={'type':'stand','from':(CARX+.1,-3.7),'heading':90,'cart':{},'look_yaw':[[0,30],[1.6,30],[2.4,0]],'look_pitch':[[0,8],[2.4,4]],'blinks':[1.8],'face':SOFT},
  cam=dict(at=[[0,(-4.6,-13.6,1.55)],[4.5,(-4.9,-12.0,1.5)]],look=[[0,(-2.9,2,2.35)],[4.5,(-3.4,2,2.2)]],lens=26,fstop=8,focus=11.)),
 dict(id='S02',fill=(1.6,-1.3,.5,1.4,49),s=3.5,board=[.6],name='He looks around',size='Medium',what='Hands on the cart. He looks for the cart return.',
  man={'type':'stand','from':(CARX+.1,-3.7),'heading':90,'cart':{},'look_yaw':[[0,24],[.7,24],[1.5,-26],[2.3,-26],[3.0,6]],'look_pitch':[[0,2]],'blinks':[1.1,2.7],'face':SOFT},
  cam=dict(at=[[0,(-5.9,-5.5,1.45)],[3.5,(-6.05,-5.35,1.45)]],look=(-7.95,-3.6,1.22),lens=45,fstop=2.8)),
 dict(id='S03',s=3.0,board=[2.6],name='So far away',size='His view',what='The cart return. The lens stretches the lot until it looks a mile off.',
  cam=dict(at=[[0,(-1.9,-4.4,1.62)],[.5,(-1.9,-4.4,1.62)],[2.8,(-7.4,-4.4,1.62)]],look=(CORX,-2.0,1.35),lens=[[0,62],[.5,62],[2.8,40]],fstop=8,focus=(CORX,-2.3,1.5),hand=.7)),
 dict(id='S04',s=2.8,board=[1.4],name='The easy way out',size='His view',what='Right beside his car: a cart somebody else just left there.',carts=[((-5.35,-1.5),38)],
  cam=dict(at=[[0,(-7.3,-4.3,1.55)],[2.8,(-7.0,-3.9,1.45)]],look=(-5.25,-1.0,.62),lens=36,fstop=4,focus=(-5.3,-1.3,.8),hand=.8)),
 dict(id='S05',fill=(1.5,-.9,.35,1.3,42),s=4.0,board=[1.2,3.5],name='The choice',size='Close-up',what='His eyes go to the stray cart, then to the return. He makes up his mind.',
  man={'type':'stand','from':(CARX+.1,-3.7),'heading':90,'cart':{},'look_yaw':[[0,14],[.9,14],[1.5,-8],[3.6,-3]],'look_pitch':[[0,5],[1.5,2],[2.5,2],[2.75,9],[3.05,0]],'blinks':[1.2,2.55],
   'face':{'think':[[0,.4],[.6,1],[2.3,1],[2.9,.15]],'soften':[[2.3,0],[3.0,.7]],'eyes_left':[[0,0],[.3,.9],[1.0,.9],[1.3,0]],'eyes_right':[[1.3,0],[1.6,.8],[2.3,.8],[2.6,0]],'smile':[[2.8,0],[3.4,.35]]}},
  cam=dict(at=[[0,(-6.75,-4.75,1.62)],[4,(-6.88,-4.62,1.63)]],look=(-8.24,-3.68,1.60),lens=66,fstop=2.4)),
 dict(id='S06',fill=(1.8,-2.4,.8,2,79),s=4.5,board=[2.2],name='The long walk',size='Tracking',what='He pushes the cart all the way across the lot, past the store.',
  man={'type':'walk','from':(-5.6,-4.4),'heading':90,'speed':1.45,'step_time':.52,'cart':{},'blinks':[1.5,3.4],'face':{'soften':[[0,.6]],'smile':[[0,.15]]}},
  cam=dict(at=lambda t,c:c['man_at'](t)+Vector((.9-.2*t,-5.4,1.15)),look=lambda t,c:c['man_at'](t)+Vector((.55,0,1.12)),lens=36,fstop=4,hand=.8)),
 dict(id='S07',s=3.4,board=[2.4],name='Cart return',size='High insert',what='One shove. It rolls home into the row with a clank.',
  man={'type':'walk','from':(CORX,-4.1),'heading':180,'speed':1.25,'step_time':.54,'stop_at':1.9,'cart':{'roll':[1.35,2.25,4.1],'hold':[[1.35,1],[1.8,0]]},'face':SOFT},
  cam=dict(at=[[0,(3.0,-3.3,1.92)],[3.4,(3.15,-2.9,1.9)]],look=[[0,(5.2,-2.1,.85)],[2.2,(5.2,-.95,.70)]],lens=28,fstop=4,focus=(CORX-.2,-1.0,.9),shake=[[2.15,0],[2.25,.012],[2.6,0]])),
 dict(id='S08',fill=(.9,1.6,.3,1.4,56),s=3.6,board=[1.0,3.3],name='Good man',size='Medium',what='A small proud smile. Then something rumbles inside the store.',
  man={'type':'stand','from':(CORX,-1.95),'heading':180,'look_yaw':[[0,0],[2.3,0],[2.6,20]],'look_pitch':[[0,12],[.9,12],[1.4,2]],'blinks':[.9,2.3],'face':{'grin':[[.4,.15],[1.0,.9],[2.2,.9],[2.5,0]],'shock':[[2.4,0],[2.7,.35]],'eyes_left':[[2.2,0],[2.35,.8],[2.8,.1]]}},
  cam=dict(at=[[0,(5.95,.85,1.66)],[3.6,(5.9,.65,1.66)]],look=(5.42,-1.95,1.42),lens=62,fstop=2.8,shake=[[2.2,0],[2.6,.003],[3.6,.007]])),
 dict(id='S09',s=3.0,board=[1.75,2.2],name='The doors open',size='Low wide',what='The doors slide back and a unicorn comes out at full gallop.',doors=[[.25,0],[.8,1]],
  unicorn=run(0,26.5,8.6,phase=.2),cam=dict(at=[[0,(1.35,3.6,.62)],[3.6,(1.35,3.3,.62)]],look=[[0,(0,14,2.0)],[1.9,(0,14,1.9)],[2.7,(-.1,7,1.6)]],lens=27,fstop=5.6,focus=lambda t,c:Vector(c['mouth_at'](t)) if t<2.35 else (0,5.5,1.5),shake=[[.6,0],[2.4,.012],[3.2,.004]])),
 dict(id='S10',fill=(-1.2,1.5,.3,1.3,49),s=2.0,board=[1.2],name='He sees it',size='Close-up',what='He does not have a plan for this.',
  man={'type':'stand','from':M,'heading':180,'look_yaw':[[0,12],[2,2]],'look_pitch':[[0,0],[.8,-3]],'blinks':[.35],'face':{'shock':[[.3,.2],[.7,1.15]]}},
  cam=dict(at=[[0,(2.45,-2.75,1.62)],[2,(2.55,-3.0,1.62)]],look=(3.2,-4.6,1.58),lens=52,fstop=2.4,shake=[[0,.003],[2,.006]])),
 dict(id='S11',s=3.0,board=[1.1],name='Full gallop',size='Tracking, slow motion',what='Mane flying, gold hooves, a $100 bill in its teeth.',
  unicorn=run(0,11.5,8.6,speed=.42,phase=.0),bill=in_mouth,cam=dict(at=lambda t,c:(-5.2,11.5-8.6*.42*t-.9+.25*t,1.15),look=lambda t,c:(0,11.5-8.6*.42*t-.28,1.22),lens=36,fstop=3.2,focus=(0,0,0),hand=1)),
 dict(id='S12',fill=(-1.9,1.2,.7,1.8,62),s=3.8,board=[.8,3.2],name='Face to face',size='Two-shot',what='It pulls up right in front of him and offers the bill.',unicorn=arrive,bill=in_mouth,
  man={'type':'stand','from':M,'heading':180,'look_yaw':[[0,0]],'look_pitch':[[0,-4],[1.6,-4],[2.8,4]],'blinks':[1.7,3.1],'face':{'shock':[[0,1.1],[2.0,1.1],[3.2,.5]]}},
  cam=dict(at=[[0,(-2.0,-4.3,1.35)],[4,(-1.3,-4.3,1.4)]],look=[[0,(3.2,-3.3,1.22)],[4,(3.2,-3.6,1.26)]],lens=36,fstop=4)),
 dict(id='S13',fill=(-1.9,.6,.6,1.5,42),s=3.2,board=[1.1,2.6],name='Paid in full',size='Insert',what='He reaches out and takes it. One hundred dollars.',unicorn=give,bill=bill_grab,
  man={'type':'stand','from':M,'heading':180,'look_pitch':[[0,8]],'blinks':[2.2],'hands':hands_grab,'face':{'shock':[[0,.45],[2,.2]]}},
  cam=dict(at=[[0,(1.55,-4.25,1.52)],[3.2,(1.65,-4.3,1.5)]],look=(3.15,-3.93,1.45),lens=38,fstop=3.5,focus=(3.1,-3.95,1.5))),
 dict(id='S14',fill=(-1.0,1.7,.35,1.4,60),s=3.0,board=[.4,2.4],name='He can keep it',size='Close-up',what='He looks at the bill. He looks up. The smile arrives.',bill=bill_hold,
  man={'type':'stand','from':M,'heading':180,'look_pitch':[[0,15],[.9,15],[1.5,-5]],'look_yaw':[[0,8],[.9,8],[1.5,0]],'blinks':[1.2,2.7],'hands':hands_hold,'face':{'shock':[[0,.3],[1.0,.2],[1.5,0]],'grin':[[1.3,0],[1.95,1.0]]}},
  cam=dict(at=[[0,(1.75,-2.75,1.58)],[3,(1.85,-2.9,1.58)]],look=(3.13,-4.36,1.46),lens=50,fstop=2.8)),
 dict(id='S15',fill=(-1.9,1.2,.6,1.7,60),s=4.5,board=[1.4,3.1],name='Always return your cart',size='Two-shot',what='The unicorn tosses its head and stamps a hoof. The end.',unicorn=toss,bill=bill_chest,
  man={'type':'stand','from':M,'heading':180,'look_pitch':[[0,-4]],'blinks':[.9,2.6],'hands':hands_chest,'face':{'grin':[[0,1.0]]}},
  cam=dict(at=[[0,(-.4,-4.6,1.5)],[4.5,(-1.3,-4.7,1.5)]],look=[[0,(3.2,-3.95,1.42)],[4.5,(3.2,-3.75,1.36)]],lens=38,fstop=4)),
]
