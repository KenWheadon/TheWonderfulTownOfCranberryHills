"""PORTABLE. 24 pictures a second, metres and seconds. The gamer stands at the middle of the rug facing the camera side (-Y).
con = how the console hangs from him: [second, [forward, up, tilt, roll]] measured from the top of his chest."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
V=Vector; HANG=[-.345,-.23,46,0]
def con(a,t): y,z,ti,ro=curve(a.d['con'],t) if a.d.get('con') else HANG; return y,z,ti,ro
def cM(a,t):
    """where the console is"""
    G,P=a.solve(t) if a.busy is None else a.busy; W=a.world(t); R=W.to_3x3(); y,z,ti,ro=con(a,t); c=W@P['Spine2']; ti=math.radians(ti); wob=a.d.get('wob',lambda t:(0,0))(t)
    B=Matrix(((-1,0,0),(0,-math.cos(ti),math.sin(ti)),(0,math.sin(ti),math.cos(ti)))).transposed()   # columns: width, up the screen, out of the screen
    M=(R@Matrix.Rotation(math.radians(ro+wob[0]),3,'Y')@B).to_4x4(); M.translation=c+R@V((0,-y*-1,z+wob[1])); return M
def grips(t,a):
    w=a.d.get('hold',lambda t:1.)(t); M=cM(a,t); R=M.to_3x3(); W=a.world(t).to_3x3(); o={}; free=a.d.get('free')
    for S,sx in(('Right',1),('Left',-1)):
        p=.006*math.sin(t*19+sx); o[S]=dict(at=M@V((sx*.618,-.235+p*.3,-.018)),w=w,dir=R@V((-sx*.16,1,.03+p*4)),palm=R@V((-sx*1,-.12,.18)),pole=W@V((-sx*.85,.35,-.7)),grip=48+260*p)
    if free: o.update(free(t,a))
    return o
def man(**k): d=dict(clip='77_02',t0=.5,time=.5,at=(0,0),yaw=0,hands=grips,lean=lambda t:(-7+1.2*math.sin(t*2.1),0),look=lambda t:((0,-.62,1.0),.9)); d.update(k); return d
def shiver(k=1.): return lambda t:(k*(1.3*math.sin(t*23)+.9*math.sin(t*31)),k*.004*math.sin(t*27))
def seq(*k): return [list(x) for x in k]
OOH=(.05,.75,1.51,2.31)
def hop(t): return sum(.075*math.sin(math.pi*(t-.2-o)/.30) for o in OOH if 0<t-.2-o<.30)
def fall(t):
    """after the kick he tips over backwards, stiff as a plank, and stays down"""
    u=max(0,min(1,(t-.05)/.62)); a=(u**1.8)*math.pi/2; b=.05*math.exp(-9*max(0,t-.67))*abs(math.sin(16*max(0,t-.67))); return V((0,.35*math.sin(a),(.95*math.cos(a)-.95)+.150*math.sin(a)+b)),Quaternion((1,0,0),-a)
def hit(t):
    """slow motion: head snaps back, then the body follows"""
    u=max(0,t-1.02); a=.75*(1-math.exp(-1.6*u)); return V((0,.35*u*u+.20*u,.06*smooth(u/.8))),Quaternion((1,0,0),-a)
LYING=(V((0,.35,-.80)),Quaternion((1,0,0),-math.pi/2))
def lerp3(a,b,u): return V(a).lerp(V(b),u)
def pocket(t,a):
    """his right hand goes into the jacket and comes out with a console of ordinary size"""
    W=a.world(t); R=W.to_3x3(); h=a.head['Spine2'].z; u=smooth((t-1.35)/.35); v=smooth((t-1.95)/.42); p=V((-.20,-.06,h-.42)).lerp(V((.03,-.17,h-.03)),u).lerp(V((-.16,-.42,h+.11)),v); d=V((.1,-.2,-1)).lerp(V((.9,.3,.1)),u).lerp(V((.30,-.25,1)),v); n=V((1,0,0)).lerp(V((0,1,0)),u).lerp(V((.35,.9,.1)),v)
    return {'Right':dict(at=W@p,w=max(.0,u),dir=R@d,palm=R@n,pole=R@V((-.8,.2,-.8)),grip=20+22*v)}
def thumb(t,a):
    """one arm comes out from under the console, thumb up"""
    u=smooth((t-.45)/.6); q=.012*math.sin(t*9); return {'Left':dict(at=V((.66,.98,.08)).lerp(V((.50,.92,.42+q)),u),w=1,dir=V((-1,.05,.1)),palm=V((0,.1,-1)),pole=(.9,-.4,.0),grip=80,thumb=-1),'Right':dict(at=V((-.66,1.02,.08)),w=1,dir=V((-1,.25,.0)),palm=V((0,0,1)),pole=(-.3,-.2,-1),grip=22)}
def drop(t,a):
    """he lets go on the way down and the arms land wide"""
    u=smooth((t-.42)/.28); g=grips(t,a); T=thumb(0,a); o={}
    for S in g:
        A,B=g[S],T[S]; o[S]=dict(at=A['at'].lerp(V(B['at']),u),dir=V(A['dir']).lerp(V(B['dir']) if S=='Right' else V((1,.25,0)),u),palm=V(A['palm']).lerp(V((0,0,1)),u),pole=V(A['pole']).lerp(V((0,-.4,-1)),u),grip=48-26*u)
    return o
SHOTS=[
 dict(id='S01',s=4.9,board=[1.3],name='The new one',size='Close-up',vo=[('p1',.20)],what='A happy face, lit by a screen we cannot see yet. "Ohhh, yes! The new one! Finally!"',
  man=man(face={'smile':seq([0,.45],[1.0,.8],[3.0,.55],[4.0,.9]),'shock':seq([.9,0],[1.2,.45],[2.9,.1]),'eyes_down':seq([0,.7],[1.0,.7],[1.15,.1],[1.9,.1],[2.05,.7])},blinks=[.7,3.5],look=lambda t:(V((0,-.70,1.12)).lerp(V((.2,-1.6,1.62)),smooth((t-.95)/.2)-smooth((t-1.95)/.25)),.8)),
  cam=dict(at=[[0,(.34,-1.55,1.70)],[4.9,(.26,-1.28,1.68)]],look=(0,-.06,1.555),lens=62,fstop=2.8,focus='man'),glow=.38),
 dict(id='S02',s=2.7,board=[1.9],name='The screen',size='Over his shoulder, pulling back',what='Pull back over his shoulder. The "portable" is as big as a television, slung round his neck on slingshot rubber.',
  man=man(wob=shiver(.6)),cam=dict(at=[[0,(-.10,-.02,1.78)],[.3,(-.10,.02,1.80)],[2.3,(-.72,1.35,2.22)]],look=[[0,(0,-.50,1.10)],[2.3,(0,-.42,1.14)]],lens=26,fstop=5.6,focus='con',hand=.6)),
 dict(id='S03',s=4.6,board=[2.0,3.7],name='So portable',size='Wide',vo=[('p2',.30)],what='Straining, knees shaking, he beams. "Ohh... it\'s so... portable!"',
  man=man(wob=shiver(1.3),lean=lambda t:(-9+3.5*math.sin(t*1.9)-5*smooth((t-2.8)/.3)+5*smooth((t-3.3)/.4),2.5*math.sin(t*1.4)),con=seq([0,[-.345,-.24,46,0]],[2.7,[-.345,-.28,42,3]],[3.1,[-.345,-.17,52,-2]],[4.6,[-.345,-.23,46,0]]),look=lambda t:(V((0,-.70,1.12)).lerp(V((1.0,-2.8,1.6)),smooth((t-1.2)/.3)),.9),face={'smile':seq([0,.3],[3.2,.5],[3.8,1.1]),'pain':seq([.2,.1],[2.4,.45],[3.0,.7],[3.4,.0])},blinks=[1.0,2.7]),
  cam=dict(at=[[0,(.95,-3.15,1.35)],[4.6,(.70,-2.55,1.36)]],look=(0,-.10,.97),lens=29,fstop=5.6,focus='man')),
 dict(id='S04',s=2.0,board=[1.1],name='One small step',size='Low, at his feet',what='He moves. A tiny bit. The rubber creaks.',
  man=man(clip='17_08',t0=8.35,time=.42,travel=(0,1.6),pin_y=1,wob=shiver(1.6),lean=lambda t:(-4+10*smooth((t-.7)/1.),0),face={'pain':[[0,.4]]}),
  cam=dict(at=[[0,(.85,-1.75,.16)],[2.0,(.72,-1.62,.20)]],look=[[0,(0,-.15,.34)],[2.0,(0,-.2,.62)]],lens=24,fstop=4,focus=(0,-.2,.2),shake=[[1.0,0],[1.08,.006],[1.4,0]])),
 dict(id='S05',s=2.0,board=[.5,1.55],name='Crack',size='X-ray, from the side',what='X-ray. The bones pop one after another, bottom to top, and then the big one goes.',xray=1.30,
  man=man(lean=lambda t:(-4+6*smooth(t/1.2)+34*smooth((t-1.28)/.13)-6*smooth((t-1.45)/.3),0),con=seq([0,[-.345,-.23,46,0]],[1.2,[-.345,-.28,42,0]],[1.45,[-.34,-.44,14,6]]),hands=grips,look=lambda t:((-.3,-2,1.3),.6),face={'gape':seq([1.28,0],[1.40,1.]),'shock':seq([1.2,0],[1.35,1])}),
  cam=dict(at=[[0,(-1.55,.75,1.42)],[1.25,(-1.25,.62,1.36)],[2.0,(-1.2,.6,1.32)]],look=(0,-.08,1.20),lens=32,fstop=16,focus='man',shake=[[1.28,0],[1.32,.035],[1.8,0]])),
 dict(id='S06',s=4.0,board=[.95,2.9],name='My spine',size='Close-up',vo=[('p3',.05)],what='Bent double. "My spine! Nooo!"',
  man=man(lean=lambda t:(24+13*smooth(t/1.6)+1.5*math.sin(t*17)*math.exp(-t),4*math.sin(t*1.5)),con=seq([0,[-.34,-.44,6,4]],[2.0,[-.32,-.48,2,-4]],[4,[-.32,-.48,2,3]]),wob=shiver(1.2),look=lambda t:(V((.12,-2.,1.30)).lerp(V((.3,-1.6,2.6)),smooth((t-2.2)/.5)),1.),face={'shock':seq([0,1.],[1.9,1.],[2.4,.2]),'pain':seq([.9,0],[1.2,.5],[2.2,.7],[2.6,1.1]),'eyes_up':seq([2.2,0],[2.7,.5])},blinks=[2.15]),
  cam=dict(at=[[0,(.42,-1.62,1.40)],[4.0,(.30,-1.42,1.36)]],look=[[0,(0,-.30,1.45)],[4.,(0,-.30,1.42)]],lens=42,fstop=3.2,focus='man',shake=[[0,.012],[.4,0]])),
 dict(id='S07',s=3.45,board=[.42,2.65],name='Ooh, ooh, ooh, ooh',size='Wide',vo=[('p4',.20)],what='He hops about in agony with the whole thing swinging. "Ooh! Ooh! Ooh! Ooh!"',
  man=man(clip='77_19',t0=5.2,time=.35,floor=False,pin=1,root=lambda t:(0,0,hop(t)),turnkeys=seq([0,-14],[.3,-14],[.6,20],[1.05,20],[1.35,-24],[1.75,-24],[2.05,16],[2.5,16],[2.85,-6]),lean=lambda t:(16+180*hop(t)*.12,0),con=seq([0,[-.34,-.44,4,9]],[.45,[-.34,-.42,6,-10]],[1.1,[-.34,-.44,4,10]],[1.8,[-.34,-.42,6,-11]],[2.6,[-.34,-.44,4,8]],[3.4,[-.34,-.44,4,0]]),look=lambda t:((.4,-2.8,1.5),1.),face={'pain':[[0,.9]],'shock':[[0,.4]]}),
  cam=dict(at=[[0,(-.75,-3.35,1.45)],[3.45,(-.6,-3.1,1.40)]],look=(0,-.12,.88),lens=30,fstop=5.6,focus='man',hand=1.2)),
 dict(id='S08',s=2.0,board=[.72,1.12],name='The kick',size='Side on, slow motion',what='A stranger in a dark suit sails in, foot first, and gets him square in the face.',hit=1.02,
  man=man(clip='77_19',t0=6.4,time=.06,pin=1,lean=lambda t:(3,0),con=seq([0,[-.34,-.46,4,0]],[1.12,[-.34,-.46,4,0]],[2.0,[-.38,-.40,14,4]]),fling=hit,floor=False,look=lambda t:((0,-3,1.5+.9*smooth((t-1.02)/.25)),1.),face={'pain':seq([0,.7],[.7,.3],[1.0,0]),'shock':seq([.6,.2],[.95,1.2]),'gape':seq([.6,.2],[.98,.7],[1.1,1.1]),'oo':seq([1.02,0],[1.10,.9],[1.7,.3])}),
  kick=dict(clip='90_07',time=seq([0,5.36],[.55,5.53],[1.02,5.66],[1.3,5.69],[1.9,5.85],[2.6,6.1]),aim=1.02,pin=1,fly=seq([0,2.1],[.55,1.0],[1.02,0],[1.5,-.12],[2.6,-.2]),floor=False,yaw=180,look=lambda t:((0,-.3,1.2),1.-smooth((t-1.3)/.4)),face={'frown':[[0,.7]]}),
  rings=[dict(t=1.02,size=.75,life=.45,dir=(0,1,.1)),dict(t=1.08,size=.42,life=.40,dir=(0,1,.1),col=(.6,.85,1.))],
  cam=dict(at=[[0,(-3.45,-1.35,1.15)],[2.6,(-3.1,-.75,1.15)]],look=[[0,(0,-1.05,1.28)],[1.0,(0,-.85,1.30)],[2.6,(0,-.35,1.20)]],lens=29,fstop=5.6,focus=(0,-.4,1.2),shake=[[1.0,0],[1.04,.045],[1.5,0]])),
 dict(id='S09',s=2.3,board=[.42,1.25],name='Timber',size='Low, from the floor',what='He goes over like a plank and the console lands on top of him.',
  man=man(fling=fall,floor=False,lean=lambda t:(-4,0),con=seq([0,[-.36,-.24,40,0]],[.50,[-.34,-.30,60,3]],[.80,[-.225,-.36,90,4]]),hands=drop,look=lambda t:((0,-3,2.2),.5),face={'gape':[[0,1.]],'shock':[[0,1.]]}),dust=.70,
  cam=dict(at=[[0,(2.55,-1.75,.60)],[2.3,(2.2,-1.45,.62)]],look=[[0,(0,.0,1.05)],[.62,(0,.25,.50)],[2.3,(0,.30,.32)]],lens=30,fstop=5.6,focus=(0,.3,.5),shake=[[.66,0],[.70,.05],[1.2,0]])),
 dict(id='S10',s=4.6,board=[.8,3.4],name='Portability',size='Low angle',vo=[('k1',.15)],what='The stranger straightens his jacket. "Nintendo, man." He takes a console of normal size out of his pocket. "Portability."',
  kick=dict(clip='77_02',t0=1.5,time=.55,at=(0,-.95),yaw=0,hands=pocket,look=lambda t:(V((.35,-3.1,.95)).lerp(V((-.12,-1.4,1.50)),(smooth((t-2.0)/.3)-smooth((t-2.75)/.25))),1.),face={'smirk':seq([2.3,0],[2.8,.6],[3.9,.6],[4.2,1.]),'frown':[[0,.35]]}),small=1.62,
  cam=dict(at=[[0,(.42,-2.75,.98)],[4.6,(.30,-2.42,1.10)]],look=[[0,(0,-.95,1.42)],[4.6,(-.03,-.95,1.45)]],lens=38,fstop=3.2,focus='kick')),
 dict(id='S11',s=3.3,board=[1.8],name='Full battery',size='From above',vo=[('p5',.55)],what='Flat out under 98 pounds of console. One thumb comes up. "Ooh... still got full battery."',
  man=man(fling=lambda t:LYING,floor=False,lean=lambda t:(-2,0),con=[[0,[-.225,-.36,90,4]]],hands=thumb,look=lambda t:((.1,.2,2.6),.8),face={'smile':seq([.4,0],[1.6,.8]),'pain':seq([0,.6],[1.5,.25])},blinks=[.35,1.9]),
  cam=dict(at=[[0,(.10,.10,2.55)],[3.3,(.06,.25,2.10)]],look=[[0,(.0,.50,.1)],[3.3,(.0,.66,.1)]],lens=27,fstop=5.6,focus=(0,.9,.2),hand=.5)),
]
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
