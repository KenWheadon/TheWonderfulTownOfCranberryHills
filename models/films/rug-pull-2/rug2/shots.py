"""Shot list for "Rug Pull 2: The Dip". Metres and seconds. Uses the hand and body helpers of part 1 (p1.py)."""
import math, numpy as np
from mathutils import Vector, Matrix
from motion import curve, smooth
import p1
from p1 import eat,bagL,eatR,world,blend,tip,snackfn,bagfn,eating,place,burst,up,sway,snake_up,E,HX,HY,BAGP,SBAG,HANGL,HANGR,HEADL,HEADR,UPL,UPR,CTX,scatter
from extra import RL,RW
V=Vector
SX,SY=.10,0.; HS=8                     # the sushi master on his mat
CX2,CY2=1.66,.04                       # the clown on their feet
SITC=(1.50,.10)                        # the clown on the ground
ZM=.028                                # top of the mat
def seated(t): return Matrix.Translation((0,0,-CTX.get('hip',.93)+.13))
def sit(**k): return dict(at=SITC,heading=-30,move=seated,body='sit',**k)
def clown(**k): return {**dict(at=(CX2,CY2),heading=-20),**k}
def chef(**k): return {**dict(at=(SX,SY),heading=HS,z=ZM),**k}
sit_eat=lambda ef:(lambda t,w:{'Left':world(bagL(p=SBAG),w),'Right':world(eatR(ef(t),SBAG),w)})
# ---- the chef walks in from the pavement with a roll under his arm
W0=(-1.45,2.5); WH=math.degrees(math.atan2(SX-W0[0],W0[1]-SY)); WS=1.15; WL=math.hypot(SX-W0[0],SY-W0[1])
ROLLP=(.275,-.07,1.02)
def carry(t,w): return {'Left':world(dict(at=None,w=1,p=(.33,-.20,.915),dir=(-.35,-.9,.15),palm=(-.1,.1,1),grip=.5,pole=(.6,.7,-.4)),w)}
def rollat(t,c): w=c['at'](c['s'],t); return place(w,*ROLLP,4,0,0),1.
# ---- the snake-bodied man
def loop2(t,face=None):
    C=(SX,SY); u=[0,1.1,2.4,3.9]
    A=[(HX,HY,-3.2),(HX,HY,-1.9),(HX,HY,-.7),(HX,HY+.02,.10),(HX,HY+.04,.35),(HX+.01,HY+.04,.52),(HX+.02,HY+.03,.68),(HX+.02,HY+.02,.82),(HX+.03,HY+.02,.95)]
    B=[(HX,HY,-3.2),(HX,HY,-1.6),(HX,HY,-.4),(HX+.02,HY+.10,.32),(HX+.10,HY+.36,.55),(HX+.26,HY+.55,.56),(HX+.50,HY+.62,.72),(HX+.62,HY+.60,.94),(HX+.66,HY+.56,1.14)]
    G=[(HX,HY,-3.2),(HX,HY,-1.3),(HX,HY,-.3),(HX+.05,HY+.30,.34),(HX+.45,HY+.80,.36),(C[0]-.05,C[1]+.88,.38),(C[0]+.44,C[1]+.78,.52),(C[0]+.60,C[1]+.60,.82),(C[0]+.64,C[1]+.52,1.14)]
    D=[(HX,HY,-3.2),(HX,HY,-1.3),(HX,HY,-.3),(HX+.05,HY+.32,.28),(HX+.45,HY+.84,.24),(C[0]+.06,C[1]+.95,.24),(C[0]+.76,C[1]+.62,.30),(C[0]+.84,C[1]+.13,.74),(C[0]+.78,C[1]+.02,1.16)]
    P=[V(curve([[a,p] for a,p in zip(u,q)],t)) for q in zip(A,B,G,D)]
    for i in(4,5,6): P[i]+=V((.05*math.sin(t*3-i),.05*math.cos(t*3-i),.05*math.sin(t*2.4+i)))
    f=curve([[0,(.62,-1,0)],[1.1,(.6,-1,0)],[2.4,(-.25,-1,0)],[3.9,(-.70,-.68,0)]],t); return P,f
def coil(face=(-.70,-.68,0),lean=0.):
    def f(t):
        P,F=loop2(9); s=sway(t,.02); P[-1]=P[-1]+V((s[0]+lean,s[1],0)); F=curve(face,t) if isinstance(face,list) else face; return P,F
    return f
SLIP=3.55
def heave(t): return max(0,math.sin((t-.95)*math.pi/.42))*smooth((t-.9)/.2)*(1-smooth((t-SLIP+.2)/.1))   # one tug after another
def tug_path(t):
    z=curve([[0,-.02],[.5,.06],[.9,.03]],t); x=.24-.16*heave(t); zz=z
    if t>SLIP: u=t-SLIP; k=smooth(u/.22); x=x*(1-k)-.05*math.sin(math.pi*min(1,u/.25)); zz=z+(.18*math.sin(math.pi*min(1,u/.30)))-(.60+z)*smooth((u-.12)/.22); zz=max(zz,-.535)
    P=up(zz,x,-.12*(1-smooth((t-SLIP)/.2))); return P,(1,-.55+.25*smooth((t-SLIP)/.2),0)
def tug_hands(t,w):
    r=smooth((t-.15)/.5)*(1-smooth((t-SLIP)/.12)); j=.012*math.sin(t*60)*heave(t); a=lambda y:V((-.365+j,y,.05))
    q=lambda y:dict(at=a(y),w=r,dir=(.10,-1,-.42),palm=(0,.35,-1),grip=.75*smooth((t-.6)/.2),pole=(0,.5,.3)); return {'Left':q(-.12),'Right':q(-.44)}
# ---- sushi: into the soy sauce, across the street, into a mouth
DSH=(.055,-.385,1.165)
def dipp(t):
    e=curve([[0,0],[1.35,0],[1.75,1],[2.15,1],[2.6,0]],t); u=smooth((t-.05)/.55); return V((DSH[0]-.02-.05*(1-e),DSH[1]+.005,DSH[2]+.105-.070*e-.25*(1-u)))
def dip_hands(t,w):
    u=smooth((t-.05)/.55); L=dict(at=None,w=u,p=(DSH[0]+.125,DSH[1]+.045,DSH[2]-.078),dir=(-.95,-.30,.02),palm=(0,.05,1),grip=.10,pole=(.7,.3,-.7))
    d=V((.50,-.20,-.84)).normalized(); n=V((-.80,-.05,-.55)); n=(n-d*n.dot(d)).normalized(); p=dipp(t)+V((-.012,.004,.022))-d*.150-n*.034; R=dict(at=None,w=u,p=tuple(p),dir=tuple(d),palm=tuple(n),grip=.40,pole=(-.55,.45,-.95)); return {'Left':world(L,w),'Right':world(R,w)}
def dipsushi(t,c): return place(c['at'](c['s'],t),*dipp(t),0,8,12),1.35
def dipdish(t,c): return place(c['at'](c['s'],t),DSH[0],DSH[1],DSH[2]-.25*(1-smooth((t-.05)/.55)),0,0,0),1.45
def snakemouth(t,c): m=c['at'](c['m'],t); return m.cur@V((0,c['mmouth'][1]-.004,c['mmouth'][2]))
CATCH=.62
def flysushi(t,c):
    if t>CATCH+.05: return None
    q=snakemouth(CATCH,c); p=V((.62,-.62,1.18)); u=min(1,t/CATCH); x=p.lerp(q,u)+V((0,0,.13*4*u*(1-u)*.8)); return Matrix.Translation(x)@E(-500*(1-u),0,20),1.5
POOF1=4.72
# ---- the long rug
RY,RX0=-1.36,2.92
def flat(t,S): S=np.asarray(S); return np.stack([RX0-S,RY+.035*np.sin(S*1.7+.6),.006+0*S],1)
YANK2=4.55
def pulled(t,S):
    S=np.asarray(S); d=max(0,t-YANK2); k=10*d**1.7; w=min(1,d/.12)*math.exp(-d*1.2); x=RX0-S+k; return np.stack([x,RY+.035*np.sin((S+k)*1.7+.6),.006+w*.055*np.maximum(0,np.sin(S*9+t*20))],1)
def falling2(t):
    u=max(0,t-YANK2); a=min(1,(u/.52))**1.9; M=Matrix.Translation((.80*smooth(u/.42),0,.13*math.sin(math.pi*min(1,u/.5))*(1-a)+.10*a))@Matrix.Rotation(-math.radians(87*a-3*math.exp(-max(0,u-.52)*7)*math.sin(max(0,u-.52)*24)*(u>.52)),4,'Y'); return M
def joy(t,w):
    u=smooth((t-.35)/.4); b=.05*math.sin(t*9)*(t<YANK2); A=dict(at=None,w=1,p=(.52,-.12,1.50+b),dir=(.75,-.15,.65),palm=(-.2,-1,.2),grip=.15,pole=(.5,.5,-.7)); B=dict(at=None,w=1,p=(-.52,-.12,1.50-b),dir=(-.75,-.15,.65),palm=(.2,-1,.2),grip=.15,pole=(-.5,.5,-.7)); return {'Left':world(blend(HANGL,A,u),w),'Right':world(blend(HANGR,B,u),w)}
# ---- walking off with it
D0=V((2.0,-1.45,0)); DH=66.; DV=.80; DD=V((math.sin(math.radians(DH)),-math.cos(math.radians(DH)),0)); DN=V((-DD.y,DD.x,0))
def drag(t,S):
    """over his shoulder, down his back, then flat along the road behind him"""
    p=D0+DD*(DV*t)-DN*.17; S=np.asarray(S); K=np.array([[0,.17,1.20],[.10,.10,1.36],[.22,-.03,1.42],[.36,-.15,1.36],[.70,-.27,1.04],[1.10,-.40,.66],[1.55,-.60,.25],[1.85,-.84,.05],[2.05,-1.03,.012],[RL,-1.03-(RL-2.05),.008]]); a=np.interp(S,K[:,0],K[:,1]); z=np.interp(S,K[:,0],K[:,2]); k=np.ones(9)/9; pad=lambda v:np.convolve(np.r_[2*v[0]-v[4:0:-1],v,2*v[-1]-v[-2:-6:-1]],k,'valid'); a,z=pad(a),pad(z); z=z+.006*np.maximum(0,np.sin(S*8+t*9))*(z<.03); sw=.03*np.sin(t*3.1-S*2)*np.clip(S-1.6,0,1)
    return np.array([[*(p+DD*x+DN*y).xy,h] for x,y,h in zip(a,sw,z)])
def drag_hands(t,w): return {'Right':world(dict(at=None,w=1,p=(-.165,-.25,1.20),dir=(.10,-.10,1),palm=(0,1,.1),grip=.8,pole=(-.6,.1,-.9)),w)}
def dp(s): return D0+DD*s
COVR=.335
def lid_flat(t): return (RX0-RL-COVR+.03-HX,RY+.03,.004),(0,0,.4)
def lid_fall(t):
    """the cover rings like a coin and settles above his forehead"""
    u=t; a=.42*math.exp(-u*2.6)*(u<2.2); w=9+16*u; p,r=lid_flat(t); return (p[0],p[1],p[2]+abs(a)*.28),(a*math.cos(w*u),a*math.sin(w*u),.4)
def lid_drag(t): q=dp(DV*t-1.03-(RL-2.05)-COVR+.03)-DN*.17; b=.006*abs(math.sin(t*17)); return (q.x-HX,q.y,.006+b),(.02*math.sin(t*23),.015*math.sin(t*19),.4)
# ---- the last snack
EATS=4.25
def e18(t): return curve([[0,0],[2.65,0],[3.15,.52],[3.95,.52],[EATS,1],[EATS+.35,1],[EATS+.75,.0]],t)
def last(t,c):
    if t<2.75 or t>EATS+.04: return None
    w=c['at'](c['c'],t); p=tip(eatR(e18(t),SBAG),.132); return place(w,p[0],p[1],p[2]-.01,0,-20,75),1.45
POOF2=6.62; TIP=1.75
def tipping(t):
    a=.05*math.sin(t*7)*min(1,t/.3)*(t<TIP); u=t-TIP; g=0
    if u>0: g=min(1,(u/.62))**2.2; g=g-.035*math.exp(-max(0,u-.62)*6)*abs(math.sin(max(0,u-.62)*16))*(u>.62)
    p=V((SITC[0]-.15,SITC[1]-.25,0)); q=V((-.19,0,0)); return Matrix.Translation(p+q)@Matrix.Rotation(a*.5-math.radians(83)*g,4,'Y')@Matrix.Translation(-q)@Matrix.Translation((0,0,.03*g))@Matrix.Rotation(math.radians(-14),4,'Z'),1.
SUIT='sad'
SHOTS=[
 dict(id='S01',s=3.6,board=[1.8],name='After the pull',size='Wide',what='Same street, same afternoon. Every rug on the ticker is pulled. The clown sits on bare road.',litter=6,tick='a',tick0=1.5,
  clown=sit(chew=[[0,1]],look_pitch=[[0,12]],look_yaw=[[0,-6]],blinks=[1.4],face={'sad':[[0,1]]},hands=sit_eat(lambda t:eat(t,1.7,.2))),props=[('bag',bagfn(SBAG)),('puff',snackfn(lambda t:eat(t,1.7,.2),bag=SBAG))],
  cam=dict(at=[[0,(-1.3,-8.0,1.5)],[3.6,(-1.0,-6.9,1.35)]],look=[[0,(.35,3,2.45)],[3.6,(.4,3,2.05)]],lens=30,fstop=6,focus='c')),
 dict(id='S02',s=6.1,board=[3.0],closeup=1,name='Just me and my Cheetos',size='Close-up',what='No rug, no savings. At least there are Cheetos.',litter=6,tick='a',vo=[('c11',0.)],
  clown=sit(look_yaw=[[0,-14],[2.0,-14],[2.6,8],[3.6,8],[4.2,0]],look_pitch=[[0,2],[2.2,-3],[3.8,4],[4.8,15],[5.8,13]],blinks=[.5,2.1,3.6,5.6],face={'sad':[[0,1.1],[4.6,1.0],[5.6,.7]],'eyes_up':[[1.9,0],[2.4,.4],[3.4,.4],[3.8,0]]},hands=sit_eat(lambda t:0)),props=[('bag',bagfn(SBAG))],
  fill=[(.4,-1.9,1.3,SITC[0],SITC[1],.75,1.1,28)],cam=dict(at=[[0,(.72,-1.58,.86)],[6.1,(.86,-1.40,.80)]],look=(SITC[0]-.02,SITC[1]-.10,.675),lens=39,fstop=2.8)),
 dict(id='S03',s=3.9,board=[2.6],name='A man with a roll',size='Wide',what='A calm stranger strolls down from the pavement with something rolled up under his arm. It is Sushi Man.',litter=6,tick='a',tick0=3,
  clown=sit(look_yaw=[[0,-20],[1.0,-20],[1.7,-52]],look_pitch=[[0,8],[1.6,-10]],blinks=[1.2,3.1],face={'sad':[[0,.8],[2,.3]],'shock':[[1.6,0],[2.2,.5]]},hands=sit_eat(lambda t:0)),props=[('bag',bagfn(SBAG)),('roll',rollat)],
  chef=dict(walk=(W0,WS,WL/WS+.5),heading=WH,z=0,look_yaw=[[0,0],[2.6,0],[3.3,20]],look_pitch=[[0,0],[2.6,2],[3.3,10]],blinks=[1.5,3.4],hands=carry),
  fill=[(.2,-3.8,2.2,.3,.4,1.,2.2,60)],cam=dict(at=[[0,(-.45,-4.9,1.15)],[3.9,(-.15,-4.4,1.12)]],look=[[0,(-.05,1.,1.05)],[3.9,(.45,.3,.92)]],lens=33,fstop=4.5,focus='s')),
 dict(id='S04',s=2.4,board=[.55,1.5],name='Fwump',size='Low insert',what='It unrolls at his feet, straight at the camera.',litter=6,tick='b',mat=[[0,.56],[.22,.56],[.95,1.34]],
  chef=chef(look_pitch=[[0,18]]),
  fill=[(.6,-2.6,1.1,.1,-.3,.1,1.2,26)],cam=dict(at=[[0,(.52,-2.02,.30)],[2.4,(.46,-1.92,.34)]],look=(.10,-.1,.16),lens=33,fstop=4.5,focus=(.1,-.45,.05),shake=[[.88,0],[.95,.008],[1.2,0]])),
 dict(id='S05',s=3.2,board=[2.3],closeup=1,name='Is that a RUG?',size='Close-up',what='The clown has not seen a rug in minutes.',litter=6,tick='b',mat=1,vo=[('c12',0.)],
  clown=sit(look_yaw=[[0,-26]],look_pitch=[[0,10],[1.7,8],[2.0,0]],blinks=[1.2],face={'shock':[[0,.4],[.3,.7],[1.8,.7],[2.1,1.1]],'smile':[[2.7,0],[3.1,.6]]},hands=sit_eat(lambda t:.45)),props=[('bag',bagfn(SBAG)),('puff',lambda t,c:(place(c['at'](c['c'],t),*tip(eatR(.45,SBAG)),20,-50,30),1.))],
  fill=[(.4,-1.9,1.3,SITC[0],SITC[1],.75,1.1,28)],cam=dict(at=[[0,(.62,-1.36,.86)],[1.7,(.68,-1.28,.86)],[2.1,(.78,-1.08,.84)],[3.2,(.79,-1.06,.84)]],look=(SITC[0]-.04,SITC[1]-.06,.78),lens=43,fstop=2.8)),
 dict(id='S06',s=2.2,board=[1.0],closeup=1,name='Tatami',size='Close-up',what='It is not a rug.',litter=6,tick='b',mat=1,vo=[('s11',.65)],
  chef=chef(look_yaw=[[0,22]],look_pitch=[[0,12],[.5,6]],blinks=[.45,1.65]),
  fill=[(.9,-1.9,1.9,SX,SY,1.5,1.0,26)],cam=dict(at=[[0,(.50,-1.42,1.52)],[2.2,(.46,-1.30,1.52)]],look=(SX+.02,SY,1.49),lens=48,fstop=2.8,focus='s')),
 dict(id='S07',s=3.7,board=[.75,2.6],name='TATAMI?!',size='Low wide',what='The manhole cover shoots up. The man under it has been listening. Above them the ticker agrees: tatami, up four hundred percent.',litter=6,tick='b',tick0=-6.4,mat=1,vo=[('m11',.28)],
  chef=chef(look_yaw=[[0,10],[.7,10],[1.0,-34]],look_pitch=[[0,4],[1.0,16]],blinks=[.95,2.8]),
  snake=dict(path=snake_up([[0,-.535],[.10,-.535],[.34,.42],[.55,.30],[1.3,.34],[3.7,.42]],face=(.8,-1,0),amp=.025),look_yaw=[[0,20],[1.4,30],[1.9,4],[3.2,20]],look_pitch=[[0,-6],[1.3,-6],[1.7,-22],[2.8,-16],[3.3,-4]],blinks=[1.35,3.3],face={'shock':[[.2,1.2],[1.4,.8],[2.2,.5]]}),
  fill=[(-.6,-3.4,1.6,-.4,0,1.0,2.0,60)],cam=dict(at=[[0,(-1.75,-3.05,.55)],[3.7,(-1.65,-2.8,.53)]],look=(-.22,0,1.12),lens=27,fstop=6,focus='m',shake=[[.12,0],[.20,.014],[.6,0]])),
 dict(id='S08',s=6.0,board=[1.3,5.0],name='What is your secret?',size='Wide',what='He pours out of the hole, winds right around Sushi Man and gets in his ear. The clown leans in from the other side.',litter=6,tick='b',mat=1,vo=[('m12',.30)],
  chef=chef(look_yaw=[[0,-14],[1.4,-14],[2.6,0],[4.6,0],[5.2,12]],look_pitch=[[0,6],[2,0]],blinks=[1.0,2.9,5.0]),
  clown=clown(heading=-34,look_yaw=[[0,-24]],look_pitch=[[0,2],[3,4]],blinks=[.9,2.6,4.7],face={'shock':[[0,.6],[2.5,.35]],'smile':[[2.5,0],[3.5,.5]]},hands=eating(lambda t:0)),props=[('bag',bagfn())],
  snake=dict(path=loop2,look_yaw=[[0,10],[1.1,14],[2.4,8],[3.9,2]],look_pitch=[[0,-4],[4,-2],[4.6,4]],blinks=[1.0,2.6,4.2,5.5],face={'frown':[[0,.6],[4,.4]],'smirk':[[4.2,0],[4.8,.7]]}),
  fill=[(.2,-4.0,2.4,.4,0,1.1,2.4,90)],cam=dict(at=[[0,(-.35,-4.6,1.42)],[4.6,(.70,-4.0,1.40)]],look=[[0,(-.05,0,1.02)],[4.6,(.75,0,1.10)]],lens=36,fstop=5,focus='s')),
 dict(id='S09',s=2.6,board=[1.0],closeup=1,name='I stand on it',size='Close-up',what='The entire investment strategy.',litter=6,tick='b',mat=1,vo=[('s12',.2)],
  chef=chef(look_yaw=[[0,16],[1.2,2]],look_pitch=[[0,2],[1.2,-2],[1.5,9],[2.0,0]],blinks=[.3,2.25]),
  snake=dict(path=coil(),look_yaw=[[0,0]],look_pitch=[[0,-2]],blinks=[1.1],face={'frown':[[0,.4]],'shock':[[1.9,0],[2.3,.8]]}),
  fill=[(-.6,-1.9,1.9,SX,SY,1.5,1.0,28)],cam=dict(at=[[0,(.02,-1.62,1.50)],[2.6,(.06,-1.48,1.50)]],look=(SX+.13,SY,1.50),lens=42,fstop=2.8,focus='s')),
 dict(id='S10',s=2.8,board=[1.6],closeup=1,name="He's a genius",size='Close two-shot',what='The two worst investors on the street look at each other.',litter=6,tick='b',mat=1,vo=[('c13',.12)],
  clown=clown(heading=-10,look_yaw=[[0,-40],[.5,-40],[.9,-30]],look_pitch=[[0,0]],blinks=[.7,2.3],face={'shock':[[0,.8]],'smile':[[1.0,0],[1.6,.5]]},hands=eating(lambda t:0,lambda t,l,r:(HANGL,HANGR))),
  snake=dict(path=coil((-.05,-1,0)),look_yaw=[[0,-24],[.45,-24],[.85,40]],look_pitch=[[0,-4],[1.9,-4],[2.15,6],[2.4,-3]],blinks=[.65,2.1],face={'shock':[[0,.8],[2,.3]],'sad':[[1.4,0],[2.2,.6]]}),
  fill=[(1.2,-2.4,1.9,1.25,0,1.5,1.4,40)],cam=dict(at=[[0,(1.22,-2.25,1.58)],[2.8,(1.25,-2.0,1.58)]],look=(1.28,0,1.51),lens=40,fstop=4,focus='c')),
 dict(id='S11',s=4.5,board=[1.2,3.75],name="It won't pull",size='Low wide',what='He tries to pull it anyway. Again. And again. Sushi Man is standing on it. The mat wins.',litter=6,tick='b',tick0=3.6,mat=1,vo=[('m13',.62)],
  chef=chef(look_yaw=[[0,-8],[1.0,-8],[1.6,-36]],look_pitch=[[0,0],[1.6,20]],blinks=[1.5,2.6,4.1]),
  snake=dict(path=tug_path,look_yaw=[[0,0]],look_pitch=[[0,8],[1,4],[3.5,-14]],blinks=[.5,2.05],face={'frown':[[0,.4],[.9,1.2],[3.5,1.2],[3.6,0]],'ee':[[.9,0],[1.0,.6],[3.4,.6],[3.55,0]],'shock':[[3.5,0],[3.6,1.3]]},hands=tug_hands),
  fill=[(-.9,-3.0,1.3,-.5,0,.5,1.8,46)],cam=dict(at=[[0,(-1.30,-2.75,.62)],[4.5,(-1.18,-2.55,.60)]],look=(-.32,0,.78),lens=29,fstop=5.6,focus='s',shake=[[3.86,0],[3.90,.014],[4.2,0]])),
 dict(id='S12',s=3.2,board=[1.9],closeup=1,name='Do we buy the dip?',size='Close-up',what='The clown begs for one tip.',litter=6,tick='b',mat=1,vo=[('c14',.12)],
  clown=clown(heading=-38,look_yaw=[[0,-8]],look_pitch=[[0,-4],[1.5,2],[2.6,-6]],blinks=[.7,1.65],face={'sad':[[0,1.2]],'shock':[[1.5,0],[2.4,.5]]},hands=lambda t,w:{'Left':world(dict(at=None,w=1,p=(.055,-.33+.0*t,1.17+.025*math.sin(t*15)),dir=(-.10,-.25,1),palm=(-1,0,0),grip=.10,pole=(.7,.1,-.8)),w),'Right':world(dict(at=None,w=1,p=(-.055,-.33,1.17+.025*math.sin(t*15)),dir=(.10,-.25,1),palm=(1,0,0),grip=.10,pole=(-.7,.1,-.8)),w)}),
  fill=[(.6,-2.0,1.9,CX2,CY2,1.5,1.2,32)],cam=dict(at=[[0,(.72,-1.45,1.60)],[3.2,(.82,-1.28,1.58)]],look=(CX2-.04,CY2-.05,1.50),lens=41,fstop=3.2)),
 dict(id='S13',s=3.9,board=[1.95],closeup=1,name='This is the dip',size='Medium close-up',what='He produces a small dish of soy sauce, and dips a piece of salmon in it.',litter=6,tick='b',mat=1,vo=[('s13',.35)],
  chef=chef(look_yaw=[[0,18],[.9,18],[1.35,-2],[2.5,-2],[2.95,-30]],look_pitch=[[0,2],[.9,4],[1.35,20],[2.4,20],[2.95,4]],blinks=[1.1,2.7],hands=dip_hands),props=[('dish',dipdish),('nigiri',dipsushi)],
  fill=[(-.7,-1.9,1.8,SX,SY,1.4,1.0,28)],cam=dict(at=[[0,(.06,-1.60,1.74)],[3.9,(.10,-1.42,1.72)]],look=[[0,(SX+.02,SY-.08,1.40)],[3.9,(SX+.02,SY-.10,1.38)]],lens=42,fstop=4,focus='s')),
 dict(id='S14',s=5.4,board=[.35,2.9,5.05],closeup=1,name='Free sample',size='Close-up',what='It sails straight into the open mouth in the manhole. He chews. It is pretty good. Uh oh. Poof.',litter=6,tick='b',vo=[('m14',.72)],mat=1,
  snake=dict(path=snake_up([[0,.46],[5.4,.50]],face=(.75,-1,0),amp=.02),until=POOF1+.10,chew=[[.75,0],[.9,1],[2.1,1],[2.3,.0],[3.9,0]],look_yaw=[[0,12],[.7,10],[2.2,4],[3.4,4],[4.2,-4]],look_pitch=[[0,-8],[.62,-12],[.8,2],[3.7,-2],[4.3,6]],blinks=[.75,2.0,3.5,4.2],face={'aa':[[0,.75],[.55,.8],[.72,0]],'shock':[[0,.4],[.6,.8],[.9,0],[3.9,0],[4.3,1.2]],'smirk':[[1.8,0],[2.8,.9],[3.8,.6],[4.1,0]],'eyes_down':[[4.0,0],[4.2,.7],[4.6,.7]]}),
  props=[('nigiri',flysushi)],poofs=[dict(at=(HX+.02,HY-.05,.85),t=POOF1,size=.85,seed=0)],
  fill=[(.2,-1.8,1.2,HX,HY,1.0,1.1,32)],cam=dict(at=[[0,(-.22,-1.42,1.04)],[4.6,(-.34,-1.26,1.04)],[4.9,(-.24,-1.50,1.06)]],look=(HX+.05,HY,1.00),lens=42,fstop=3.2,focus='m',shake=[[4.7,0],[4.76,.02],[5.3,0]])),
 dict(id='S15',s=4.6,board=[2.6],name='Am I up?',size='High insert',what='The smoke clears. He is a rug: three metres of pinstripe Persian with his own face woven in, and the cover still on his head.',litter=6,tick='b',vo=[('m15',.25)],mat=1,runner=dict(path=flat),lid=lid_fall,
  chef=chef(look_yaw=[[0,-20]],look_pitch=[[0,24]],blinks=[1.]),poofs=[dict(at=(-.55,RY,.35),t=-.42,size=.95,seed=1)],
  fill=[(.6,-2.6,1.6,-.1,RY,0,1.2,26)],cam=dict(at=[[0,(1.35,-1.62,1.42)],[4.6,(1.05,-1.55,1.28)]],look=[[0,(-.22,RY,.02)],[4.6,(-.20,RY,.02)]],lens=36,fstop=5.6,focus=(.05,RY,0))),
 dict(id='S16',s=6.2,board=[2.2,4.85],name='My very own rug',size='Low wide',what='A new rug! And nobody can ever pull it. Somebody pulls it.',litter=6,tick='b',tick0=5,vo=[('c15',-.02),('c7',YANK2+.03)],runner=dict(path=pulled),lid=lambda t:((lid_flat(t)[0][0]+max(0,t-YANK2)**1.7*10,lid_flat(t)[0][1],.004+.03*abs(math.sin(t*31))*(t>YANK2)),(0,0,.4)),
  clown=clown(at=(1.42,RY),heading=4,move=falling2,look_yaw=[[0,0],[1.,-10],[2.2,10],[3.2,0]],look_pitch=[[0,20],[.7,14],[1.2,-4],[2.8,-8],[4.5,-10]],blinks=[.6,2.6],face={'smile':[[0,.5],[.5,1],[4.5,1],[4.62,0]],'shock':[[4.5,0],[4.65,1.3]]},hands=lambda t,w:joy(t,w)),
  fill=[(1.0,-4.2,1.6,1.4,RY,1.0,1.8,60)],cam=dict(at=[[0,(.25,-4.7,.62)],[6.2,(.40,-4.5,.60)]],look=(.98,RY,.88),lens=31,fstop=6,shake=[[YANK2+.45,0],[YANK2+.52,.016],[YANK2+.95,0]])),
 dict(id='S17',s=6.6,board=[2.0,5.6],name='A regular day',size='Tracking, wide to low',what='Sushi Man strolls off with his new rug over his shoulder. "Pulled," says the rug.',litter=6,tick='b',tick0=8,vo=[('s14',.35),('m8',4.95)],runner=dict(path=drag),lid=lid_drag,
  chef=dict(walk=((D0.x,D0.y),DV,None),heading=DH,z=0,look_yaw=[[0,0]],look_pitch=[[0,0]],blinks=[1.2,3.2,4.6],face={'smile':[[.2,0],[1.0,.45]]},hands=drag_hands),
  clown=dict(at=(.75,-.55),heading=20,move=seated,body='sit',look_yaw=[[0,24]],look_pitch=[[0,4]],blinks=[1.,3.],face={'sad':[[0,1.2]]},hands=lambda t,w:{'Left':world(bagL(p=SBAG),w),'Right':world(eatR(0,SBAG),w)}),props=[('bag',bagfn(SBAG))],
  fill=[(5.3,-5.0,2.0,4.2,-2.6,1.0,1.8,60)],cam=dict(at=[[0,tuple(dp(5.1)-DN*1.25+V((0,0,1.35)))],[4.2,tuple(dp(4.9)-DN*1.25+V((0,0,1.30)))],[5.2,tuple(dp(4.3)-DN*1.15+V((0,0,1.15)))]],look=[[0,tuple(dp(.2)+V((0,0,1.15)))],[3.9,tuple(dp(3.0)+V((0,0,1.30)))],[5.0,tuple(dp(1.25)+V((0,0,.22)))],[6.6,tuple(dp(2.15)+V((0,0,.30)))]],lens=31,fstop=5.6,focus='look')),
 dict(id='S18',s=7.1,board=[3.6,6.0],closeup=1,name="That's not a Cheeto",size='Close-up',what='The clown goes back to the bag for comfort. There is a piece of sushi in it. They eat it.',litter=6,tick='c',vo=[('c17',-.05),('c18',3.15)],poofs=[dict(at=(SITC[0]-.02,SITC[1]-.15,.62),t=POOF2,size=.95,seed=2)],
  clown=sit(until=POOF2+.10,chew=[[EATS+.1,0],[EATS+.25,1],[EATS+.75,1],[EATS+.95,0]],look_yaw=[[0,-6],[2.6,-6],[3.0,-12],[4.0,-12],[4.4,0]],look_pitch=[[0,12],[1.2,4],[2.6,16],[3.2,12],[4.0,10],[4.4,-2],[6.2,-4]],blinks=[.6,2.5,3.6,5.0,6.3],face={'sad':[[0,1.2],[2.8,.9],[3.3,.1],[6.0,0]],'aa':[[3.95,0],[4.2,.9],[4.35,0]],'shock':[[3.2,0],[3.5,.5],[4.1,.1],[5.9,.2],[6.4,1.2]]},hands=sit_eat(e18)),props=[('bag',bagfn(SBAG)),('nigiri',last)],
  fill=[(.4,-1.9,1.3,SITC[0],SITC[1],.75,1.1,28)],cam=dict(at=[[0,(.68,-1.56,.88)],[6.4,(.80,-1.36,.82)],[6.75,(.68,-1.62,.86)]],look=(SITC[0]-.03,SITC[1]-.10,.68),lens=39,fstop=3.2,focus='c',shake=[[POOF2,0],[POOF2+.05,.02],[7.1,0]])),
 dict(id='S19',s=4.0,board=[1.2,2.9],name='All in',size='Low wide',what='The smoke clears on one enormous Cheeto in a wig. It wobbles. It falls over. Cheetos are up nine hundred and ninety nine percent.',litter=7,tick='c',tick0=-2,poofs=[dict(at=(SITC[0]-.1,SITC[1]-.25,.75),t=-.40,size=1.0,seed=3)],props=[('giant',lambda t,c:tipping(t))],
  fill=[(.2,-3.4,1.6,1.3,0,.9,1.8,60)],cam=dict(at=[[0,(-.35,-3.55,.50)],[4,(-.25,-3.35,.50)]],look=(1.05,0,1.08),lens=27,fstop=6,focus=(1.35,-.25,.8),shake=[[TIP+.58,0],[TIP+.64,.022],[TIP+1.1,0]])),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
