"""ONE BOMB. 24 pictures a second, metres and seconds. 144 beats a minute: a beat is 10 pictures, a bar 40.
m the man with one bomb, t Todd, n Nana, k the baker, o the office man, c Chief, b Brenda, r Kevin, e the Moray Eel, f the talking building (only a voice here).
The street runs along X, shop fronts at y=3, pavement 0..3, road below 0. yaw 0 faces the road (-Y), 90 faces +X, 180 the shops, -90 faces -X."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to the chest: x outwards, y forwards, z up"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); G,P=a.solve(t); c=P['Spine2']; o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=W@(c+f(at)*q),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
def P(x,y,yaw=0,p=0.,lean=2.,**k):
    d=dict(clip='77_02',t0=1.+p*2,time=.30,at=(x,y),yaw=yaw,lean=(lean if callable(lean) else (lambda t:(lean+.8*sin(t*1.6+p),.8*sin(t*1.1+p)))),pin=True,face={}); d.update(k); return d
def at(p,w=.95): return lambda t:(V(ev(p,t)),w)
def looks(*K):
    """[(t,point),...] : the head goes from one to the next in a quarter of a second"""
    def f(t):
        p=V(K[0][1])
        for t0,q in K[1:]: p=p.lerp(V(q),S(min(1,max(0,(t-t0)/.28))))
        return p,.95
    return f
def C(at,look,lens,focus,fstop=8.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def up(*K): return [list(k) for k in K]
def ramp(a,b): return lambda t:min(1,max(0,(t-a)/(b-a)))
def on(t0,t1,i=.18,o=.25): return lambda t:min(1,max(0,(t-t0)/i))*min(1,max(0,(t1-t)/o))
one=lambda t:1.
flail=hands(L=H(lambda t:(.40+.10*sin(t*17),.10+.14*sin(t*13),.42+.12*sin(t*19)),(.2,.1,1),(-1,.3,0),4),R=H(lambda t:(.40+.10*sin(t*16+2),.10+.14*sin(t*14+1),.42+.12*sin(t*18+2)),(.2,.1,1),(-1,.3,0),4))
clasp=hands(L=H((.05,.30,.02),(-.5,.5,.6),(-.5,-.5,0),30),R=H((.03,.33,.0),(-.5,.5,.6),(-.5,-.5,0),30))
wide=hands(L=H((.46,.24,.10),(.5,.6,.45),(0,.2,1),8),R=H((.46,.24,.10),(.5,.6,.45),(0,.2,1),8))
def yell(t0): return hands(L=H(lambda t:(.34,.34,.16+.05*sin(t*9)),(.2,.7,.7),(-.2,.0,1),12,w=[[t0-.2,0],[t0+.15,1]]),R=H(lambda t:(.34,.34,.16+.05*sin(t*9+1)),(.2,.7,.7),(-.2,0,1),12,w=[[t0-.2,0],[t0+.15,1]]))
carry=hands(L=H((.13,.36,-.20),(-.45,.8,.0),(0,0,1),18,pole=(.6,-.5,-.8)),R=H((.13,.36,-.20),(-.45,.8,.0),(0,0,1),18,pole=(.6,-.5,-.8)))
BAK,EXT,ICE,FWK,HAY=(-2.0,4.2),(-8.4,-2.0),(4.2,9.6),(9.6,15.4),(-14.4,-8.4); CND=(-22,-14.4); CUR=(15.4,22)
crew=dict; proud=[[0,.35]]
def gone(z,k=1.): return (*z,lambda t:k)

BR=5/3.                                                     # one bar
def bmb(up=1.12,fwd=.05,rot=0,sway=2.,**k):
    """the bomb over his head"""
    def m(t,A,w='m'):
        a=A[w]; W=a.world(t); c=a.chest(t)[0]; q=c+W.to_3x3()@V((0,-ev(fwd,t),ev(up,t))); r=math.radians; return Matrix.Translation(q)@Matrix.Rotation(r(ev(rot,t)),4,'Z')@Matrix.Rotation(r(sway*sin(t*7.54)),4,'Y')@Matrix.Rotation(r(sway*.7*sin(t*5+1)),4,'X')
    return dict(m=m,**k)
over=hands(L=H((.40,.06,.70),(.62,.1,.78),(-.7,0,.7),14,pole=(1,.1,-.4)),R=H((.40,.06,.70),(.62,.1,.78),(-.7,0,.7),14,pole=(1,.1,-.4)))
hug=hands(L=H((.44,.52,-.10),(-.45,.9,.1),(-.9,-.4,0),16,pole=(1,-.2,-.5)),R=H((.44,.52,-.16),(-.45,.9,.1),(-.9,-.4,0),16,pole=(1,-.2,-.5)))
# ---- how they move. Every shot of the song starts on a beat, so second 0 is a beat
BT=60/144.
pul=lambda t,ph=0:.5+.5*cos(2*pi*(t/BT+ph))                  # 1 on the beat
def pumpz(t): return .70-.06+.10*pul(t,-.1)
over_b=hands(L=H(lambda t:(.40,.06,pumpz(t)),(.62,.1,.78),(-.7,0,.7),14,pole=(1,.1,-.4)),R=H(lambda t:(.40,.06,pumpz(t)),(.62,.1,.78),(-.7,0,.7),14,pole=(1,.1,-.4)))
UPB=lambda t:pumpz(t)+.42
def stepd(k=1.,ph=0):
    """side to side, a step every beat, a deep knee on the beat"""
    def go(t):
        b=t/BT+ph; c=b%2; s=1 if c<1 else -1; u=S((c%1)*2.2); x=.17*k*s*(2*u-1); lift=.13*k*sin(pi*min(1,(c%1)*1.8))
        return dict(hip=(x,0,-.05-.07*k*pul(t,ph)),pelvis=(4,-9*k*sin(pi*b),8*k*sin(pi*b)),chest=(3,6*k*sin(pi*b),-6*k*sin(pi*b)),knee=.5,feet=dict(Left=(.05+max(0,x),0,lift if s<0 else 0,14),Right=(.05+max(0,-x),0,lift if s>0 else 0,14)))
    return go
def stomp(k=1.,ph=0,rate=1.):
    """high knees on the spot, in panic"""
    def go(t):
        b=t/BT*rate+ph; l,q=max(0,sin(pi*b)),max(0,-sin(pi*b)); return dict(hip=(.05*k*sin(pi*b),0,-.05-.03*pul(t*rate,ph)),pelvis=(6,-6*k*sin(pi*b),0),chest=(6,5*k*sin(pi*b),10*k*sin(pi*b)),knee=.25,feet=dict(Left=(.04,.10*l,.30*k*l,8),Right=(.04,.10*q,.30*k*q,8)))
    return go
def jump(z=.22,ph=0,d=2):
    """up and down with both feet, d beats each"""
    def go(t):
        u=(t/BT/d+ph)%1; a=max(0,sin(pi*(u-.30)/.60)) if .3<u<.9 else 0; c=sin(pi*u/.30)**2 if u<.3 else .6*sin(pi*(u-.9)/.1) if u>.9 else 0; return dict(hip=(0,0,-.02-.20*c),chest=(16*c,0,0),knee=.35,up=z*a)
    return go
def swayd(k=1.):
    def go(t): w=sin(2*pi*t/(4*BT)); return dict(hip=(.10*k*w,0,-.06-.03*pul(t)),pelvis=(2,-7*k*w,0),chest=(3,7*k*w,0),knee=.4,feet=dict(Left=(.12,0,0,14),Right=(.12,0,0,14)))
    return go
def nodd(k=1.,ph=0): return lambda t:dict(hip=(0,0,-.012-.03*k*pul(t,ph)),chest=(2+3*k*pul(t,ph),0,0),knee=.3)
def turn(x,y,t0,y0=180,y1=0,d=.35): return lambda t:(x,y,y0+(y1-y0)*S((t-t0)/d))
def turnstep(t0,d=.35,ex=None):
    """small steps while he turns, then whatever ex does"""
    def go(t):
        u=(t-t0)/d
        if 0<u<1: b=u*3; l,q=max(0,sin(pi*b)),max(0,-sin(pi*b)); return dict(hip=(0,0,-.03),knee=.3,feet=dict(Left=(0,0,.10*l,5),Right=(0,0,.10*q,5)))
        return ex(t-t0-d) if ex and u>=1 else dict(hip=(0,0,-.006),knee=.3)
    return go
def fro(x0,y,a,T=8*BT,ph=0.):
    """running to and fro in front of something, turning towards us at each end"""
    def go(t): w=2*pi*(t/T+ph); return x0+a*sin(w),y-.25*abs(sin(w)),90*math.tanh(3*cos(w))
    return go
def walkin(d,cx,cy,T=3.33,far=2.9):
    """walks up to (cx,cy) from further away"""
    x,y=d['at']; return dict(d,clip='16_15',t0=.35,time=1.,travel=(0,2.),pin=True,path=lambda t:(cx+(x-cx)*(far-(far-1)*min(1,t/T)),cy+(y-cy)*(far-(far-1)*min(1,t/T)),d['yaw']))
RUN=dict(clip='104_56',t0=.15,time=1.,travel=(.1,1.6),lean=lambda t:(5,0))
def blown(t0,vx,vy,vz,spin):
    """the blast takes somebody away; they land and lie there"""
    from mathutils import Quaternion
    def go(t):
        u=max(0,t-t0); z=vz*u-6.*u*u
        if z<-.72 and u>.1: q=(vz+math.sqrt(vz*vz+4*6*.72))/12; u2=q+.0*(u-q); return V((vx*u2,vy*u2,-.72)),Quaternion((1,0,0),(-pi/2 if spin<0 else pi/2))
        return V((vx*u,vy*u,z)),Quaternion(V((1,.25,0)).normalized(),spin*u)
    return go
HUG=dict(up=-.16,fwd=.68)
offer=hands(L=H((.40,.62,-.05),(-.2,.9,.3),(-.8,.0,.6),14,pole=(1,-.2,-.6)),R=H((.40,.62,-.05),(-.2,.9,.3),(-.8,0,.6),14,pole=(1,-.2,-.6)))
CNT=V((6.12,2.0,1.60))
def low(t,a):
    k=S((t-1.75)/1.); f=lambda s:H((.40-.02*k-.28*k*s,.06+.62*k,.70-.28*k),(.62-.4*k,.1+.6*k,.78),(-.7,0,.7),14,pole=(1,.1,-.4)); return hands(L=f(-1),R=f(1))(t,a) if 0 else hands(L=f(0),R=f(0))(t,a)
def give(p=0.,z=.05): return hands(L=H(lambda t:(.26,.52+.03*sin(t*5+p),z+.03*sin(t*6+p)),(-.1,.9,.45),(-.2,-.2,1),8),R=H(lambda t:(.26,.52+.03*sin(t*5+p+1),z+.03*sin(t*6+p+1)),(-.1,.9,.45),(-.2,-.2,1),8))
def wave(p=0.): return hands(L=H(lambda t:(.38+.08*sin(t*11+p),.18,.52+.05*sin(t*9+p)),(.1,.2,1),(-.2,1,0),4),R=H(lambda t:(.38+.08*sin(t*11+p+2),.18,.52+.05*sin(t*9+p+1)),(.1,.2,1),(-.2,1,0),4))
def man(x,y,yaw=0,**k): return P(x,y,yaw,0,**{**dict(hands=over,face=dict(panic=[[0,.55]])),**k})
def runs(x0,y,v,yaw=90,p=0.,**k): return P(0,0,0,**{**dict(clip='104_56',t0=.15,time=1.,travel=(.1,1.6),path=lambda t:(x0+v*t,y+.06*sin(t*5+p),yaw),lean=lambda t:(5,0)),**k})
todd=lambda **k: P(6.9,2.62,0,.7,**{**dict(look=at((6.9,-6,1.6)),face={}),**k})
ALL=[(z,one) for z in(HAY,BAK,FWK)]; FIRE=dict(burning=ALL,roof=True,smoke=[((-12,3.6,8.),.8),((13,3.6,8.),.8)])
CH_=[(*z,lambda t:.55) for z in(HAY,BAK,FWK)]
def ring(cx,cy,z=.10,**x):
    """everybody round him with their arms out"""
    L=dict(k=(-1.75,-.15),n=(-1.25,-1.0),o=(1.25,.95),c=(-1.35,1.0),b=(1.75,-.10),r=(.15,1.45),e=(1.45,-1.05)); d={}
    for i,(w,(a,b)) in enumerate(L.items()): d[w]=P(cx+a*1.05,cy+b,math.degrees(math.atan2(-a*1.05,b)),i*1.3,look=at((cx,cy,2.25)),hands=give(i*1.7,z+(.12 if w=='n' else 0)),face=dict(smile=[[0,.5]] if w in 'krb' else [[0,.2]]))
    for w,q in x.items(): d[w]=q if q else d.pop(w) and None
    return {k:v for k,v in d.items() if v}
SOOT=lambda t:.8
SHOTS=[
 dict(id='S01',s=4.0,board=[.8,1.9,3.2],name='One bomb left',size='Wide',vo=[('m1',.9)],what='Main Street is on fire. A demolition man holds a giant bomb over his head. It says LAST ONE. "I have one bomb left."',
  who=dict(m=man(1.0,-1.2,look=at((1.0,-7,2.0)),dance=stepd(.35)),t=todd(),c=P(-2.6,.3,40,1.,look=at((1,-1.2,2.2)),hands=clasp),r=P(-3.6,-.2,55,2.,look=at((1,-1.2,2.2)))),bomb=bmb(sway=3.),cam=C([[0,(1.6,-8.6,1.5)],[4,(1.5,-7.6,1.55)]],(1.7,0,2.35),31,'m',9.),**FIRE),
 dict(id='S02',s=2.6,board=[.4,1.5],name='Blow up my bakery',size='Medium wide',vo=[('k1',.75)],what='The whole street turns round. The baker, from his burning bakery: "Blow up my bakery!"',
  who=dict(k=P(.9,.55,0,0,path=turn(0.9,0.55,0.35,180+0,0),dance=turnstep(0.35),look=looks((0,(0.9,9,2.)),(0.47,(1.2,-6,2.0))),hands=wide,face=dict(smile=[[0,.7]])),n=P(-.35,.1,8,1.,path=turn(-0.35,0.1,0.15,180+8,8),dance=turnstep(0.15),look=looks((0,(-0.35,9,2.)),(0.27,(1.2,-6,2.0)))),o=P(2.15,.2,-8,2.,path=turn(2.15,0.2,0.28,-180+-8,-8),dance=turnstep(0.28),look=looks((0,(2.15,9,2.)),(0.40,(1.2,-6,2.0))),burn=lambda t:.7,bsize=.8),c=P(3.2,.7,-15,.4,path=turn(3.2,0.7,0.05,-180+-15,-15),dance=turnstep(0.05),look=looks((0,(3.2,9,2.)),(0.17,(1.2,-6,2.0)))),b=P(-1.4,.7,14,1.7,path=turn(-1.4,0.7,0.45,180+14,14),dance=turnstep(0.45),look=looks((0,(-1.4,9,2.)),(0.57,(1.2,-6,2.0))))),cam=C((.9,-3.9,1.55),(.9,.4,1.62),33,'k',7.),**FIRE),
 dict(id='S03',s=3.6,board=[.9,2.8],name='I want it finished',size='Two shot',vo=[('m2',.35),('k2',2.15)],what='"It\'s already on fire." The baker looks at it. "I want it finished."',
  who=dict(m=man(1.80,-.8,-22,look=at((.5,-1.2,1.62)),dance=stepd(.3),face=dict(panic=[[0,.3]])),k=P(.25,.15,62,0,look=looks((0,(1.7,-.7,1.7)),(1.65,(1.0,3,3.6)),(2.1,(1.7,-.7,1.75))),hands=clasp,face=dict(smile=[[0,.4]]))),bomb=bmb(),cam=C((.95,-4.3,1.65),(1.0,0,1.85),34,'k',7.),**FIRE),
 dict(id='S04',s=2.5,board=[.5,1.5],name='Everybody wants it',size='Medium wide',vo=[('o1',.1)],what='Now everybody wants it. An office man, on fire: "Pick me! I have a meeting at three!"',
  who=dict(o=P(1.0,-.9,0,2.,dance=jump(.20,.0),look=at((1.0,-6,2.0)),hands=wave(),burn=one,face=dict(smile=[[0,.6]])),k=P(-.15,-.35,8,0,dance=jump(.13,.35),look=at((1.0,-6,2.0)),hands=wave(1),face=dict(shock=[[0,.5]])),n=P(2.05,-.5,-8,1.,dance=jump(.34,.6),look=at((1,-6,2.0)),hands=wave(2)),r=P(3.0,.2,-14,.4,dance=jump(.28,.2),look=at((1,-6,2.0)),hands=wave(3),face=dict(smile=[[0,.9]])),b=P(-1.2,.2,14,1.7,dance=nodd(1.),look=at((1,-6,2.0)))),cam=C((1.0,-4.2,1.5),(1.0,-.4,1.62),33,'o',7.,shake=.006),**FIRE),
 # ---------------- the song. Verse
 dict(id='S05',s=2*BR,board=[1.1],name='I just have a single bomb',size='Wide, moving',vo=[('k3',1.95)],what='He runs along the burning street, singing. "I just have a single bomb..." The baker runs after him. "Pick my bakery!"',
  who=dict(m=runs(-4.6,-1.6,2.5,hands=over,face=dict(panic=[[0,.8]]),look=lambda t:((0+2.5*t,-7,1.8),.6)),k=runs(-7.2,-.9,2.6,p=2,hands=give(0,.2),face=dict(smile=[[0,.6]])),t=todd()),bomb=bmb(rot=lambda t:12*sin(t*3),sway=6.),cam=C(lambda t:(-3.6+2.5*t,-7.0,1.35),lambda t:(-4.3+2.5*t,0,1.75),33,'m',8.),**FIRE),
 dict(id='S06',s=2*BR,board=[.9,2.5],name="I don't know what to do",size='Medium',vo=[('n1',2.02)],what='"...and I don\'t know what to do." An old lady slaps her hip. "Do my hip!"',
  who=dict(m=man(.55,-1.0,18,hands=over_b,dance=stepd(1.),look=looks((0,(.6,-6,1.9)),(2.0,(1.75,-1.2,1.3))),face=dict(panic=[[0,.7]])),n=P(1.75,-1.1,-38,1.,dance=lambda t:dict(nodd(1.)(t),pelvis=(0,(16*max(0,sin((t-2.0)*13)) if t>2 else 0),0)),look=looks((0,(.5,-1,1.8)),(3.,(.5,-1,1.8))),hands=hands(L=H((.30,.02,-.36),(-.2,.3,-.9),(-1,0,0),10),R=H(lambda t:(.40+.10*max(0,sin((t-2.0)*13))*(t>1.9),.10,-.28),(-.2,.3,-.9),(-1,0,0),6)))),bomb=bmb(rot=10,up=UPB,sway=4.),cam=C((1.05,-4.5,1.30),(1.15,-.9,1.52),30,'m',7.),**FIRE),
 dict(id='S07',s=2*BR,board=[1.6],name='So many things to blow up',size='Wide, turning',vo=[],what='"There\'s so many things to blow up!" He turns round and round. A burning man runs past, pointing at himself.',
  who=dict(m=man(.6,-1.4,0,hands=over_b,dance=stomp(1.),path=lambda t:(.6+.35*sin(t*1.9),-1.4,-20+95*sin(t*1.9)),look=lambda t:((.6+6*sin(t*1.9),-7,3.),.7),face=dict(panic=[[0,.8]])),o=runs(-6.2,.1,3.4,hands=hands(L=H((.10,.26,.10),(-.8,-.2,.3),(0,-1,0),50),R=H((.10,.26,.0),(-.8,-.2,.3),(0,-1,0),50)),look=lambda t:((.6,-1.4,1.8),.8),burn=one,face=dict(smile=[[0,.8]])),n=P(3.0,-.5,-50,1.,dance=jump(.34,.5),look=at((.6,-1.4,2.)),hands=wave()),c=P(-2.2,.3,50,1.,dance=nodd(1.),look=at((.6,-1.4,2.)),hands=wave(2))),bomb=bmb(rot=lambda t:-10+40*sin(t*1.9),sway=5.,up=UPB),cam=C([[0,(-.8,-7.2,1.4)],[3.4,(1.6,-7.2,1.7)]],(.6,0,2.2),30,'m',8.),**FIRE),
 dict(id='S08',s=2*BR,board=[.6,2.7],name="I can't do it",size='Close, then the building',vo=[('f1',2.36)],what='Close on his sweating face: "I can\'t do it! I can\'t do it!" Behind him the burning building opens its eyes. "COWARD!"',
  who=dict(m=man(-4.3,-2.2,0,dance=lambda t:stepd(.45)(t) if t<2.3 else stepd(.45)(2.3),look=looks((0,(-4.2,-6,1.75)),(2.45,(-5.2,3,5))),face=dict(panic=[[0,1.],[2.4,1.],[2.6,.6]],shock=[[2.4,0],[2.6,.9]]),wet=lambda t:.7)),bomb=bmb(rot=8),bface=dict(brow=.9),cam=C([[0,(-4.5,-3.75,1.62)],[1.9,(-4.5,-3.9,1.62)],[2.5,(-3.9,-7.6,1.35)],[3.4,(-3.9,-7.8,1.35)]],[[0,(-4.4,0,1.90)],[1.9,(-4.4,0,1.95)],[2.5,(-4.9,0,2.9)],[3.4,(-4.9,0,2.9)]],[[0,38],[1.9,38],[2.5,27],[3.4,27]],'m',6.),**FIRE),
 # ---------------- chorus
 dict(id='S09',s=2*BR,board=[1.4,3.1],name='Ooh, what should I do?',size='Wide, low',vo=[('f2',2.95)],what='"Ooh, what should I do? What should I do?" The building glares down at him. "I\'m very flammable!"',
  who=dict(m=man(-3.7,-1.9,0,**RUN,path=fro(-4.6,-1.9,2.1),look=lambda t:((-3.7+3*sin(t*1.9),-7,3.2),.7),face=dict(panic=[[0,.8]]))),bomb=bmb(rot=lambda t:14*cos(2*pi*t/(8*BT)),sway=7.),bface=dict(brow=.2),cam=C((-4.3,-8.4,1.0),(-4.6,0,3.0),27,'m',9.),**FIRE),
 dict(id='S10',s=2*BR,board=[1.0,2.4],name="We're open",size='Wide, moving',vo=[('t1',2.05)],what='He runs right past a shop called BOMBS with piles of bombs outside. Todd, at the counter: "We\'re open." He does not hear.',
  who=dict(m=runs(3.2,-1.3,2.0,hands=over,look=lambda t:((4+2*t,-7,2),.6),face=dict(panic=[[0,.8]])),n=runs(.7,-.7,2.1,p=1,hands=give(1,.2),look=lambda t:((3+2*t,-1.2,2.2),.7)),t=todd(look=lambda t:((3.2+2*t,-1.3,1.7),.9))),bomb=bmb(rot=lambda t:12*sin(t*3),sway=6.),cam=C(lambda t:(5.0+.75*t,-6.2,1.5),lambda t:(5.0+.75*t,0,1.95),30,(6.9,.5,1.5),11.),**FIRE),
 dict(id='S11',s=2*BR,board=[1.3],name='A single bomb',size='Medium',vo=[],what='He hugs it and rocks it like a baby. "I just have a single bomb..."',
  who=dict(m=man(.45,-1.5,58,hands=hug,dance=swayd(1.),look=lambda t:((1.5,-2.6,1.75+.1*sin(t*3.77)),.8),face=dict(panic=[[0,.35]],smile=[[0,.3]]))),bomb=bmb(rot=lambda t:14*sin(t*3.77),sway=9.,**HUG),cam=C([[0,(.85,-5.4,1.5)],[3.4,(.85,-4.9,1.5)]],(.85,-1.2,1.42),42,'m',6.),**FIRE),
 dict(id='S12',s=2*BR,board=[.7,2.5],name='What should I DO',size='High and wide',vo=[],what='"I can\'t do it! What should I DOOO..." From above, they all close in on him with their arms out.',
  who=dict(m=man(1.0,-2.2,0,hands=over_b,dance=stomp(.8),look=lambda t:((1.0,-6.5,5.0),.9),face=dict(panic=[[0,1.]])),**{w:walkin(d,1.0,-2.2) for w,d in ring(1.0,-2.2,e=0).items()}),bomb=bmb(rot=0,sway=5.,up=UPB),cam=C([[0,(1.1,-8.4,3.4)],[3.4,(1.1,-9.6,4.6)]],(1.1,-1.2,1.75),31,'m',9.),**FIRE),
 # ---------------- the band waits
 dict(id='S13',s=2*BR,board=[.9,2.6],name='A satisfied customer',size='Medium',vo=[('e1',.10),('e2',2.15)],what='The band drops to a tiptoe. The Moray Eel, very dry: "I exploded in the spring. Highly recommend."',
  who=dict(e=P(1.4,-1.1,-4,1.,dance=nodd(.8),look=at((1.2,-6,1.9)),hands=clasp)),cam=C((1.2,-4.5,1.6),(1.35,0,1.72),44,'e',5.),**FIRE),
 dict(id='S14',s=3*BR,board=[1.2,3.8],name='How fire works',size='Two shot',vo=[('r1',.02),('c1',2.46)],what='Kevin: "Chief! He could blow up the fire!" The Chief: "That\'s not how fire works, Kevin."',
  who=dict(r=P(1.45,-1.0,-38,2.,dance=lambda t:nodd(2.2*(1-S((t-2.3)/.3)))(t),look=looks((0,(.4,-1,1.8)),(4.4,(1.3,-6,1.4))),hands=hands(R=H(lambda t:(.22,.42,.16+.04*sin(t*9)),(-.1,.9,.5),(-.6,0,.4),[[0,30],[4,60]])),face=dict(smile=[[0,.9],[4.2,.8],[4.8,.0]])),c=P(.35,-1.0,38,.5,look=looks((0,(1.4,-1,1.75)),(2.3,(1.2,-6,1.6)),(3.6,(1.4,-1,1.75))),hands=clasp)),cam=C((.9,-4.3,1.6),(.9,-.8,1.60),43,'c',6.),**FIRE),
 dict(id='S15',s=BR,board=[.4,1.35],name='One small ember',size='Insert',vo=[],what='One small ember floats down, takes its time, and lands on the fuse.',
  who=dict(m=man(6.4,-1.2,0,look=at((6.4,-6,1.7)))),bomb=bmb(sway=.5,lit=1.05),ember=lambda t:V((7.16-.53*S(t/1.05)+.09*sin(t*8)*(1-t/1.05),-1.25,3.70-.40*(t/1.05))) if t<1.05 else V((0,0,-20)),cam=C((6.55,-3.7,2.95),(6.60,-1.2,3.10),48,(6.6,-1.25,3.2),5.),**FIRE),
 dict(id='S16',s=BR,board=[1.1],name='He hears it',size='Extreme close-up',vo=[],what='He hears it fizz. His eyes go up.',
  who=dict(m=man(1.0,-1.2,0,look=looks((0,(1.0,-6,1.7)),(.55,(1.0,-2.0,2.6))),face=dict(panic=[[0,.5],[.5,.5],[.8,.8]],shock=[[.5,0],[.8,1.2]]),wet=lambda t:.8)),bomb=bmb(sway=.5,lit=0),cam=C((1.0,-2.25,1.68),(1.0,-1.2,1.72),55,'m',4.),**FIRE),
 dict(id='S17',s=BR,board=[.7],name="It's lit",size='Medium',vo=[('b1',.28)],what='Brenda: "Well. It\'s lit."',
  who=dict(b=P(2.4,-.6,-14,1.7,look=at((1.0,-3,2.8))),c=P(1.55,.0,0,.5,look=at((1.0,-3,2.8))),r=P(3.2,.0,-20,2.,look=at((1.0,-3,2.8)),face=dict(shock=[[0,.8]]))),cam=C((2.0,-3.1,1.55),(2.35,-.4,1.58),42,'b',5.),**FIRE),
 # ---------------- the last chorus, a tone higher, everybody
 dict(id='S18',s=2*BR,board=[1.2,2.6],name='What should he do?',size='Wide, moving',vo=[],what='A tone higher, fuse fizzing. "Ooh, what should I do?" They all chase him and sing it back: "What should he do?"',
  who=dict(m=runs(-1.2,-2.2,2.3,hands=over,look=lambda t:((0+2.3*t,-7,2),.6),face=dict(panic=[[0,1.]])),k=runs(-2.7,-1.7,2.3,p=1,hands=give(0,.25),face=dict(smile=[[0,.5]])),n=runs(-3.5,-2.4,2.3,p=2,hands=give(1,.3)),r=runs(-4.3,-1.6,2.3,p=3,hands=give(2,.25),face=dict(smile=[[0,.8]])),b=runs(-5.0,-2.4,2.3,p=4,hands=give(3,.25)),o=runs(-5.9,-1.6,2.3,p=5,hands=give(4,.25),burn=one,face=dict(smile=[[0,.6]]))),bomb=bmb(lit=0,rot=lambda t:14*sin(t*3),sway=7.),cam=C(lambda t:(-1.6+2.3*t,-8.6,1.4),lambda t:(-3.3+2.3*t,0,1.75),32,'m',9.),**FIRE),
 dict(id='S19',s=2*BR,board=[.7,2.2],name='Over here!',size='Wide, low',vo=[('f3',.06)],what='The building: "Over here!" Its shutter opens wide and the tongue rolls out like a red carpet.',
  who=dict(m=man(-3.2,-2.4,0,**RUN,path=lambda t:(lambda p:(p[0],p[1]-.5*S(t/2),p[2]))(fro(-3.1,-2.3,1.3,ph=.5)(t)),look=lambda t:((-3.,-7,2.6),.5),face=dict(panic=[[0,1.]])),r=P(-6.4,-1.3,40,2.,dance=jump(.28,.1),look=at((-3.2,-2.4,2.3)),hands=wave(),face=dict(smile=[[0,.8]])),k=P(-7.4,-1.8,55,1.,dance=jump(.14,.6),look=at((-3.2,-2.4,2.3)),hands=wave(2),face=dict(smile=[[0,.5]]))),bomb=bmb(lit=0,rot=lambda t:12*sin(t*3.77),sway=7.),bface=dict(open=[[0,.2],[.3,.9],[1.2,.9],[1.5,.7],[3.4,1.]],brow=-.3),cam=C((-4.7,-8.6,1.1),(-4.9,0,2.9),28,'m',9.),**FIRE),
 dict(id='S20',s=2*BR,board=[1.1,2.9],name="We're still open",size='Wide',vo=[('t2',2.42)],what='He stops right in front of the BOMBS shop with his back to it. "I just have a single bomb!" Todd: "We\'re open."',
  who=dict(m=man(5.2,-1.3,0,**RUN,path=lambda t:(5.2-2.7*(1-S(t/1.2))**1.3,-1.3,90*(1-S((t-.75)/.5))),look=lambda t:((5.2+2*sin(t*1.9),-7,2.6),.8),face=dict(panic=[[0,1.]])),t=todd(look=at((5.4,-1.2,1.9)))),bomb=bmb(lit=0,rot=6,sway=6.),cam=C((6.9,-6.0,1.5),(6.8,0,2.05),31,(6.6,0,1.6),12.),**FIRE),
 dict(id='S21',s=2*BR,board=[1.5,3.0],name='DOOOO',size='Close',vo=[],what='"I can\'t do it! What should I DOOOO..." The highest note of his life. Then the music stops dead.',
  who=dict(m=man(5.2,-1.5,0,dance=lambda t:dict(hip=(0,0,-.05-.09*S(t/1.3)*(1-S((t-1.75)/.35))-.02*pul(t)*(t<1.7)),knee=.5,feet=dict(Left=(.06,0,0,16),Right=(.06,0,0,16))),look=lambda t:((5.2,-4.5,2.9+.6*S((t-1.6)/.8)),.95),lean=lambda t:(-3-6*S((t-1.6)/.8),0),face=dict(panic=[[0,.9]]),wet=lambda t:.8),**{w:q for w,q in ring(5.2,-1.5).items() if w in 'cro'}),bomb=bmb(lit=0,sway=4.),cam=C([[0,(5.2,-4.2,1.5)],[3.2,(5.2,-3.3,1.55)]],[[0,(5.2,-1,2.0)],[3.2,(5.2,-1,1.95)]],36,'m',6.),**FIRE),
 # ---------------- no music
 dict(id='S22',s=4.4,board=[.8,3.2],name='Sir?',size='Wide, still',vo=[('t3',2.0)],what='Silence. Only the fuse. Everybody stands with their arms out. Todd: "Sir? We sell bombs."',
  who=dict(m=man(3.3,-1.5,0,look=looks((0,(3.3,-7,2.)),(2.5,(4.3,-7,1.8))),face=dict(panic=[[0,.6]])),t=todd(look=at((3.5,-1.5,1.8)),hands=hands(R=H((.18,.40,.10),(-.2,.7,.6),(-.5,.5,0),40))),**ring(3.3,-1.5)),bomb=bmb(lit=0,sway=.4),cam=C((5.3,-7.9,1.6),(5.2,0,1.95),28,(5.6,0,1.6),14.),**FIRE),
 dict(id='S23',s=3.4,board=[.5,2.3],name='More bombs?',size='Close-up',vo=[('m3',.95)],what='He turns round. The happiest face in the history of Main Street. "You have... more bombs?"',
  who=dict(m=man(6.6,-1.0,162,path=turn(6.6,-1.0,.12,-20,162,.55),dance=turnstep(.12,.55,lambda t:nodd(.3+.9*S((t-1.0)/.4))(t)),look=looks((0,(6.4,-7,1.7)),(.14,(3.5,0,1.7)),(.34,(6.9,2.6,1.7))),face=dict(shock=[[0,.5],[.9,.6],[2.3,.2]],smile=[[.6,0],[1.5,1.35]]))),bomb=bmb(lit=0,sway=.6,rot=lambda t:180*S((t-.12)/.55)),cam=C((7.05,.95,1.60),(6.62,-1.2,1.78),46,'m',5.),noemb=True,glow=(6.9,.8,2.,60),**FIRE),
 dict(id='S24',s=4.4,board=[.9,3.9],name='One bomb, please',size='Two shot, from the side',vo=[('m4',.5)],what='"One bomb, please!" To get his wallet out he hands Todd the lit one. "Hold this."',
  who=dict(m=P(6.9,.62,180,0,look=at((6.9,2.6,1.65)),face=dict(smile=[[0,1.]]),hands=lambda t,a:(low if t<2.85 else hands(L=H((.24,.10+.02*sin(t*14),-.40),(0,.2,-1),(-1,0,0),20,w=[[2.85,.1],[3.3,1]]),R=H((.24,.10+.02*sin(t*13),-.36),(0,.2,-1),(-1,0,0),20,w=[[2.85,.1],[3.3,1]])))(t,a)),t=todd(look=looks((0,(6.9,.6,1.7)),(2.5,(6.9,1.6,1.3)),(3.3,(6.9,.6,1.7))),hands=hands(R=H((.50,.34,.42),(.5,.6,.2),(-.4,.0,-.9),10,w=[[2.1,0],[2.7,1]])))),
  bomb=dict(lit=0,m=lambda t,A:Matrix.Translation(V((6.9,.60,2.42)).lerp(CNT,S((t-1.75)/1.))+V((0,0,.25*sin(pi*S((t-1.75)/1.)))))@Matrix.Rotation(math.radians(80),4,'Z')),cam=C((11.0,.55,1.75),(6.9,1.6,1.55),37,(6.9,1.5,1.6),9.),**FIRE),
 dict(id='S25',s=3.2,board=[.35,1.6],name='Would you like a bag?',size='Medium',vo=[('t4',1.05)],what='Todd holds the lit bomb. He looks at the fuse. He looks up. "Would you like a bag?"',
  who=dict(t=todd(look=looks((0,(7.1,1.6,2.0)),(.75,(6.9,-3,1.75))),hands=hands(R=H((.50,.34,.42),(.5,.6,.2),(-.4,.0,-.9),10),L=H((.24,.36,.10),(-.1,.8,.5),(-.8,.2,0),52,w=[[.5,0],[.95,1]])))),bag=True,bomb=dict(lit=0,m=lambda t,A:Matrix.Translation(CNT)),cam=C((6.72,-1.9,1.70),(6.68,2.6,1.62),44,'t',7.),**FIRE),
 dict(id='S26',s=2.4,board=[.2,.6,.8,1.1,1.6,2.2],name='BOOM',size='Very wide',vo=[],what='The whole shop goes up. All sizes. Plenty.',
  who=dict(m=P(6.9,.62,180,0,fling=blown(.56,-1.2,-2.,13.,5.),hands=hands(L=H((.24,.10,-.40),(0,.2,-1),(-1,0,0),20))),k=P(3.2,-1.5,60,1.,fling=blown(.66,-3.6,-1.5,3.6,-5.)),n=P(3.9,-2.2,50,2.,fling=blown(.64,-3.0,-1.2,7.5,7.)),c=P(4.9,-2.4,20,.4,fling=blown(.62,-2.2,-2.0,4.6,-6.))),boom=.5,bomb=dict(lit=0,end=.5,m=lambda t,A:Matrix.Translation(CNT)),cam=C((5.9,-10.4,1.7),(6.1,0,3.7),21,(6.5,0,2.),16.,shake=[[0,0],[.49,0],[.52,.16],[1.6,.03],[3,.0]]),**FIRE),
 dict(id='S27',s=5.8,board=[1.6,3.4,5.0],name='That is how fire works',size='Medium wide',vo=[('r2',.85),('n2',3.65)],what='Every fire on Main Street is out. Everybody is black with soot. Kevin: "That is how fire works, Chief." Nana\'s hip clicks. "Ooh. That got it."',
  who=dict(c=P(1.0,-1.2,0,.5,look=looks((0,(1.,-7,2.)),(3.1,(2.1,-1.2,1.8))),soot=SOOT),r=P(2.05,-1.15,-12,2.,look=looks((0,(1.0,-1.2,1.8)),(3.6,(3.2,-1.3,1.3))),face=dict(smile=[[0,.8]]),soot=SOOT),n=P(3.15,-1.35,-6,1.,look=looks((0,(3.1,-7,1.6)),(3.5,(3.3,-2.2,.9)),(4.6,(3.,-7,1.7))),lean=lambda t:(2,16*S((t-3.4)/.15)-10*S((t-3.9)/.4)),face=dict(smile=[[3.8,0],[4.6,.9]]),soot=SOOT),k=P(-.1,-.9,8,0,look=at((0,-7,1.9)),face=dict(smile=[[0,.7]]),soot=SOOT),b=P(-1.1,-1.2,12,1.7,look=at((-.6,-7,1.6)),soot=SOOT)),
  ruin=True,char=[(-30,30,one)],smoke=[((x,2.9,z),1.) for x,z in((-6.5,3.),(-3.5,6.5),(.5,1.),(3.,1.),(6.,1.),(10.,1.))],cam=C((1.15,-6.2,1.5),(1.1,0,1.62),30,'c',9.)),
 dict(id='S28',s=4.4,board=[.4,2.6],name='Zero bombs',size='Medium, alone',vo=[('m5',.35)],what='The man, black from head to foot, arms still up, holding nothing. Very small voice, no band: "I just have zero bombs."',
  who=dict(m=P(5.4,-1.2,0,0,hands=over,look=looks((0,(5.4,-1.6,3.0)),(1.2,(5.4,-7,1.6))),face=dict(panic=[[0,.35]]),soot=lambda t:.95)),ruin='bare',char=[(-30,30,one)],smoke=[((x,2.9,z),1.) for x,z in((2.,1.),(6.,1.),(10.,1.))],cam=C([[0,(5.4,-5.4,1.6)],[4.4,(5.4,-4.8,1.6)]],(5.4,-1.,1.78),38,'m',7.)),
 dict(id='S29',s=3.6,board=[.5,1.3,2.6],name="We're closed",size='Medium wide',vo=[('t5',2.05)],what='Of the shop only the door frame is left. Todd stands in it. He turns the sign round. "We\'re closed." END.',
  who=dict(t=P(6.9,2.35,0,.7,look=looks((0,(6.9,-7,1.7)),(.7,(7.2,1.6,1.35)),(1.75,(6.9,-7,1.7))),hands=hands(L=H((.20,.42,.12),(-.3,.8,.5),(-.6,.3,0),40,w=[[.6,0],[1.,1],[1.6,1],[2.,0]])),soot=lambda t:.9)),ruin=True,flip=((6.9,1.72,1.30),1.1),char=[(-30,30,one)],smoke=[((x,3.4,z),1.) for x,z in((4.,.5),(9.,.5),(12.,1.))],cam=C((6.9,-2.6,1.5),(6.9,2.,1.58),42,'t',8.)),
]
for s_ in SHOTS:                                             # storyboard pictures: one every two beats while he sings
    if 'S05'<=s_['id']<='S21' and s_['id'] not in('S15','S13','S14'): k_=4 if s_['s']>3 else 2; s_['board']=[round(s_['s']*(i+.4)/k_,2) for i in range(k_)]
START={}; _t=0
for s_ in SHOTS: START[s_['id']]=_t; _t+=round(s_['s']*24)/24
TOTAL=_t
for s_ in SHOTS:                                             # the song for the lips
    if 'S05'<=s_['id']<='S21': s_['vo']=s_['vo']+[(w+'_song',START['S05']-START[s_['id']]) for w in 'mknbr' if w in s_['who']]
if __name__=='__main__': print(len(SHOTS),TOTAL)
