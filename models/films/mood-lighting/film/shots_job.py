"""JOB SECURITY. 24 pictures a second, metres and seconds.
c Chief Dale, b Brenda, r Kevin; k the baker, o the office man, i the ice shop owner, n Nana, d the dispatcher (only heard).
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
NP=V((1.55,.55,.92))   # Nana's cake, about
SHOTS=[
 dict(id='S01',s=5.6,board=[1.3,4.9],name='Grand opening',size='Wide',vo=[('k1',.35),('c1',2.05)],opening=True,
  what='A baker opens his bakery. "Congratulations," says the Chief, looks him in the eye, and sets it on fire. The baker keeps smiling.',
  who=dict(k=P(1.95,1.05,-62,0,face=dict(smile=[[0,.8]]),look=at((.7,.5,1.68)),hands=clasp),
   c=P(.62,.65,60,.5,face=dict(smile=[[0,.25],[2,.5],[4,.5]]),look=at((1.95,.9,1.66)),fire=dict(aim=(2.7,3.,2.1),up=up([0,0],[3.05,0],[3.5,1])),water=dict()),
   b=P(-.55,1.05,38,1.1,look=at((1.9,1.,1.6)),fire=dict(),water=dict()),r=P(-1.55,.75,42,2.,face=dict(smile=[[0,.7]]),look=at((1.9,1.,1.6)),fire=dict(),water=dict())),
  jets=[('c','fire',[(3.55,4.75)],2.7)],burning=[(BAK,ramp(3.75,5.0))],whoomp=[((2.4,2.8,2.0),3.8,2.6),((.6,2.7,2.6),4.05,2.6)],char=[(*BAK,ramp(3.9,6.))],balloons=3.95,
  cam=C((.75,-4.9,1.45),(.75,1.2,1.62),37,(1.2,.9,1.5))),
 dict(id='S02',s=5.0,board=[.9,3.1],name='Oh my God',size='Medium',vo=[('c2',.25),('r1',3.10),('b1',4.15)],
  what='The Chief turns round, sees the fire he has just set, and is shocked. "Oh my God... FIRE!" Kevin: "FIRE!" Brenda: "Fire."',
  who=dict(c=P(.55,.35,180,0,face=dict(shock=[[0,0],[.3,.8],[4.9,.6]]),look=looks((0,(.6,3,1.7)),(1.3,(1.2,3,3.6)),(2.45,(.4,3,2.2))),lean=lambda t:(2+6*S((t-2.4)/.2),0),fire=dict(),water=dict()),
   r=P(1.32,.02,174,1.,face=dict(shock=[[2.9,0],[3.1,.6]],smile=[[0,.8]]),look=at((.9,3,2.4)),fire=dict(),water=dict()),b=P(-.22,-.05,186,2.,look=looks((0,(.4,3,1.8)),(3.9,(.2,3,1.55))),fire=dict(),water=dict())),
  glow=(1.0,3.2,2.2,260),key=3.2,truck=(-1.0,-3.4,0),cam=C((.50,2.72,1.62),(.55,0,1.60),42,'c',3.5)),
 dict(id='S03',s=3.9,board=[.7,2.9],name='Professionals',size='Medium wide',vo=[('c3',.2)],
  what='"Stand back! We\'re PROFESSIONALS!" Three hoses. The baker is in the way.',
  who=dict(k=P(1.55,1.45,0,0,face=dict(shock=[[0,.7],[1.6,.9]],panic=[[1.7,0],[1.85,.6]]),look=at((1.6,-.9,1.7)),lean=lambda t:(2-16*S((t-1.72)/.2)+2*sin(t*23)*(t>1.8),0),hands=hands(L=H(lambda t:(.40,.22+.1*(t>1.7),.20),(.3,.7,.7),(0,.2,1),8),R=H(lambda t:(.40,.22+.1*(t>1.7),.20),(.3,.7,.7),(0,.2,1),8)),wet=ramp(1.75,2.6),soot=one),
   c=P(1.45,-.55,180,.4,face=dict(mad=[[0,.6]]),look=at((1.6,1.35,1.7)),fire=dict(),water=dict(aim=(1.55,1.35,1.60),up=up([0,.0],[.9,0],[1.4,1]),kick=[(1.55,9)])),
   b=P(.35,-.95,176,1.2,look=at((.4,3,2.)),fire=dict(),water=dict(aim=(.4,2.8,2.4),up=up([0,0],[1.1,0],[1.5,1]),kick=[(1.6,9)])),r=P(-.75,-.55,172,2.,face=dict(smile=[[0,.9]],gape=[[1.5,0],[1.8,.5]]),look=at((-.6,3,2.5)),fire=dict(),water=dict(aim=(-.6,2.8,2.8),up=up([0,0],[.95,0],[1.4,1]),kick=[(1.58,9)]))),
  jets=[('c','water',[(1.55,9)],1.45),('b','water',[(1.62,9)],3.3),('r','water',[(1.60,9)],3.2)],splash=[((1.55,1.25,1.60),[(1.75,9)],40,1.),((.4,2.6,2.4),[(1.95,9)],20,1.5),((-.6,2.6,2.8),[(1.95,9)],20,1.5)],
  burning=[(BAK,lambda t:1-.65*ramp(2.0,3.9)(t))],char=[(*BAK,one)],steam=[((.6,2.4,2.),ramp(2.,2.6),2.2)],truck=(-7.5,-2.2,0),cam=C((5.9,-.55,1.42),(1.3,.42,1.50),39,(1.5,.4,1.5))),
 dict(id='S04',s=8.3,board=[1.2,5.8],name='A job well done',size='Medium wide',vo=[('k2',.35),('c4',2.95),('b2',4.85)],
  what='"You BURNED DOWN my BAKERY!" "And who put it OUT?" Brenda: "Well. At least we\'re doing a job." Title.',
  who=dict(k=P(1.75,.95,-68,0,face=dict(mad=[[0,1.1]]),look=at((.55,.5,1.72)),hands=yell(.4),wet=one,soot=one),c=P(.55,.55,66,.6,face=dict(smile=[[2.8,0],[3.1,.7]]),look=at((1.75,.95,1.66)),fire=dict(),water=dict()),
   b=P(-.45,.85,40,1.4,look=looks((0,(1.7,.9,1.7)),(4.6,(.3,-4,1.55))),fire=dict(),water=dict()),r=P(-1.40,1.15,50,2.2,face=dict(smile=[[0,.8]]),look=at((1.7,.9,1.7)),fire=dict(),water=dict())),
  char=[gone(BAK)],smoke=[((-.8,2.9,4.5),1.),((1.2,2.8,2.6),.9),((3.,2.9,4.6),1.)],drips=True,cam=C((.25,-3.55,1.52),(.25,1.,1.50),41,(.6,.8,1.6))),
 dict(id='S05',s=8.5,board=[1.2,7.3],name='Check again',size='Medium',vo=[('c5',.4),('d1',3.05),('c6',7.25)],
  what='"Dispatch, we\'ve got a fire on Main Street." "There\'s no fire on Main Street." Without looking, he fixes that. "Check again."',
  who=dict(c=P(-4.9,.75,6,0,look=looks((0,(-4.2,-4,1.7)),(5.0,(-4.9,-4,1.62))),face=dict(smile=[[5,0],[5.4,.35]]),fire=dict(aim=(-7.0,3.0,1.9),up=up([0,0],[5.15,0],[5.6,1]),kick=[(5.65,6.95)]),water=dict(),free=('Left',),hands=hands(L=H((.17,.27,.13),(-.55,.35,.75),(-.6,-.6,.1),62,pole=(.8,-.2,-.6))),radio=True)),
  jets=[('c','fire',[(5.65,6.95)],2.8)],whoomp=[((-6.4,2.8,2.0),5.95,2.6),((-4.6,2.7,2.4),6.2,2.6)],burning=[(EXT,ramp(5.85,6.9))],char=[(*EXT,ramp(6.,8.5)),gone(BAK)],smoke=[((.5,2.9,3.6),.9)],truck=(5.8,-1.75,0),cam=C((-5.0,-2.75,1.58),(-5.2,1.,1.62),50,'c',5.)),
 dict(id='S06',s=9.9,board=[1.2,3.1,6.9],name='You got a light?',size='Medium wide',vo=[('o1',.3),('c7',3.95),('o2',6.25)],
  what='A man asks for a light. The Chief gives him one. "SIR! You are on FIRE!" "YOU SET me on FIRE!" He gets put out.',
  who=dict(o=P(7.55,.55,-72,0,face=dict(smile=[[0,.5],[2.4,.4],[2.6,0]],panic=[[2.6,0],[2.9,.8],[8.4,.8],[9.2,.2]],mad=[[6.1,0],[6.3,.7]]),look=at((6.2,.35,1.72)),hands=lambda t,a:(flail(t,a) if t>3.0 else cig(t,a)),lean=lambda t:(2+5*sin(t*15)*on(2.9,8.4)(t)-10*S((t-8.5)/.15),3*sin(t*11)*on(2.9,8.4)(t)),burn=on(2.65,8.75,.35,.35),soot=ramp(2.8,5.),wet=ramp(8.6,9.4),cig=2.7),
   c=P(6.1,.35,72,.5,face=dict(smile=[[0,.2],[2,.6],[3.4,.3],[3.8,0]],shock=[[3.6,0],[3.85,1.],[6.3,.8],[8,.2]]),look=at((7.55,.55,1.68)),fire=dict(aim=(7.5,.55,1.45),up=up([0,0],[1.95,0],[2.35,1],[3.3,1],[3.7,0]),kick=[(2.45,3.2)]),water=dict(aim=(7.5,.55,1.5),up=up([0,0],[7.8,0],[8.2,1]),kick=[(8.4,99)]))),
  jets=[('c','fire',[(2.45,3.2)],1.0),('c','water',[(8.4,99)],1.0)],splash=[((7.38,.5,1.5),[(8.5,99)],34,.9)],whoomp=[((7.5,.5,1.2),2.65,1.5)],steam=[((7.5,.6,1.3),on(8.6,99),1.)],char=[gone(BAK),gone(EXT)],cam=C((6.85,-3.05,1.50),(6.85,.8,1.47),45,(6.9,.4,1.5))),
 dict(id='S07',s=8.5,board=[.55,1.6,7.0],name='Fire! Water!',size='Medium',vo=[('r2',.25),('o3',5.45)],
  what='Kevin helps. "Fire! Water! Fire! Water! FIRE! WATER!" "STOP! HELPING! ME!" Kevin helps once more.',
  who=dict(o=P(8.05,.70,-50,0,face=dict(panic=[[0,.6],[5.3,.6]],mad=[[5.3,0],[5.5,1.]]),look=looks((0,(6.7,.2,1.7)),(5.3,(6.7,.2,1.72))),hands=flail,lean=lambda t:(3+6*sin(t*17)*(t<5.3),4*sin(t*13)*(t<5.3)),burn=lambda t:max(on(.35,1.25,.15,.2)(t),on(2.2,2.95,.15,.2)(t),on(3.95,4.8,.15,.2)(t),on(8.0,99,.15)(t)),soot=one,wet=one),
   r=P(6.65,.30,74,.5,face=dict(smile=[[0,1.],[5.4,1.],[5.7,.3],[7.6,.3],[7.9,1.]],shock=[[5.5,0],[5.7,.3]]),look=at((8.05,.7,1.6)),lean=lambda t:(4+3*sin(t*4.),0),fire=dict(aim=(7.95,.68,1.4),up=lambda t:max(on(-1,1.05,.2,.15)(t),on(1.9,2.85,.2,.15)(t),on(3.6,4.7,.2,.15)(t),on(7.55,99,.2)(t)),kick=[(0,99)]),water=dict(aim=(7.95,.68,1.5),up=lambda t:max(on(.85,2.1,.2,.15)(t),on(2.6,3.8,.2,.15)(t),on(4.4,5.7,.2,.2)(t)),kick=[(0,99)]))),
  jets=[('r','fire',[(.3,.85),(2.12,2.65),(3.87,4.5),(7.9,99)],1.05),('r','water',[(1.17,1.8),(2.87,3.5),(4.72,5.4)],1.05)],splash=[((7.88,.65,1.5),[(1.25,1.85),(2.95,3.55),(4.8,5.45)],36,.9)],steam=[((8.0,.7,1.3),lambda t:max(on(1.3,2.)(t),on(3.,3.8)(t),on(4.8,7.,.2,1.4)(t)),1.)],char=[gone(BAK),gone(EXT)],cam=C((7.30,-2.55,1.50),(7.38,.8,1.48),43,(7.6,.5,1.5))),
 dict(id='S08',s=7.0,board=[1.7,5.4],name='The ice shop',size='Wide',vo=[('i1',.3),('c8',4.15),('o4',4.75)],
  what='The ice is on fire. "How is the ICE on FIRE?!" The Chief, proud: "Thirty years\' experience." The man runs past, burning again.',
  who=dict(i=P(7.75,.70,-64,0,face=dict(panic=[[0,.7],[3.8,.7]],shock=[[0,.5]]),look=looks((0,(6.9,3,1.4)),(.75,(6.35,.4,1.72))),hands=wide),c=P(6.30,.45,48,.5,face=dict(smile=[[3.8,0],[4.2,.7]]),look=looks((0,(7.7,.7,1.7)),(3.9,(6.9,-6,3.1))),fire=dict(),water=dict()),
   o=dict(P(0,0,0),clip='104_56',t0=.15,time=1.,travel=(.1,1.6),path=lambda t:(12.6-4.1*(t-4.4),-1.25+.10*sin(t*5),-90),hands=flail,lean=lambda t:(6,0),face=dict(panic=[[0,1.]]),burn=one,soot=one)),
  burning=[(ICE,one),(FWK,lambda t:.0)],icefire=True,glow=(6.9,2.4,1.8,200),char=[(*ICE,lambda t:.8),gone(BAK),gone(EXT)],cam=C((6.90,-4.4,1.42),(6.95,1.2,1.55),36,(7.,.6,1.5))),
 dict(id='S09',s=8.5,board=[1.4,4.2,6.8],name='It\'s my birthday',size='Medium wide',vo=[('n1',.4),('c9',3.05),('r3',5.55)],
  what='Nana comes with a birthday cake. One candle. The crew goes quiet. "Nobody... move." Kevin: "Chief... that\'s not one of ours."',
  who=dict(n=P(11.75,.55,-70,0,face=dict(smile=[[0,1.],[2.9,1.],[3.6,.2]]),look=at((10.2,.3,1.6)),hands=carry),c=P(10.35,.25,74,.5,face=dict(shock=[[2.1,0],[2.35,1.],[8.5,.7]]),look=looks((0,(11.7,.5,1.2)),(2.1,(11.40,.48,.98))),lean=lambda t:(3+9*S((t-2.2)/.5),0),fire=dict(),water=dict(up=up([0,0],[2.4,0],[3.4,.35]),aim=(11.4,.48,1.0))),
   b=P(9.65,.85,66,1.3,face=dict(shock=[[2.2,0],[2.5,.6]]),look=looks((0,(11.7,.5,1.2)),(2.2,(11.40,.48,.98))),lean=lambda t:(3+7*S((t-2.3)/.5),0),fire=dict(),water=dict()),r=P(9.55,-.15,78,2.1,face=dict(smile=[[0,.7],[2.1,.6],[2.4,0]],shock=[[2.2,0],[2.45,1.]]),look=looks((0,(11.7,.5,1.2)),(2.15,(11.40,.48,.98)),(5.3,(10.35,.25,1.7)),(7.0,(11.4,.48,.98))),lean=lambda t:(3+6*S((t-2.3)/.5)+4*S((t-5.2)/.4),0),fire=dict(),water=dict())),
  cake='lit',char=[gone(ICE),gone(BAK)],smoke=[((7.5,2.9,4.),.9)],cam=C((10.75,-3.0,1.32),(10.72,.6,1.32),42,(11.,.4,1.2))),
 dict(id='S10',s=3.1,board=[1.7],name='Hit it!',size='Wide',vo=[('c10',.1)],
  what='"HIT IT!" Three hoses. One candle.',
  who=dict(n=P(11.75,.55,-70,0,face=dict(shock=[[.5,0],[.8,.9]]),look=at((10.2,.3,1.4)),hands=carry,wet=ramp(.95,1.6),lean=lambda t:(2-13*S((t-.95)/.15)+2.5*sin(t*27)*(t>1.),0)),c=P(10.0,.10,76,.5,face=dict(mad=[[0,.9]]),look=at((11.6,.5,1.1)),fire=dict(),water=dict(aim=(11.6,.5,.86),up=up([0,.35],[.5,.5],[.75,1]),kick=[(.8,99)])),b=P(9.45,.95,72,1.3,look=at((11.6,.5,1.1)),fire=dict(),water=dict(aim=(11.6,.55,.95),up=up([0,0],[.45,0],[.8,1]),kick=[(.85,99)])),r=P(9.55,-.75,82,2.1,face=dict(smile=[[0,1.]],gape=[[.7,0],[.9,.6]]),look=at((11.6,.5,1.1)),fire=dict(),water=dict(aim=(11.6,.45,.80),up=up([0,0],[.4,0],[.75,1]),kick=[(.82,99)]))),
  jets=[('c','water',[(.80,99)],1.15),('b','water',[(.85,99)],1.65),('r','water',[(.82,99)],1.85)],splash=[((11.5,.45,1.0),[(.92,99)],40,1.1)],cake='lit',douse=.95,char=[gone(ICE),gone(BAK)],smoke=[((7.5,2.9,4.),.9)],cam=C((10.75,-3.3,1.15),(10.70,.6,1.20),37,(11.,.4,1.2),shake=[[0,0],[.8,0],[.95,.012],[3.1,.010]])),
 dict(id='S11',s=7.4,board=[1.5,5.0],name='Make a wish',size='Medium',vo=[('n2',.75),('c11',4.25),('n3',5.65)],
  what='"I was gonna blow that out." The Chief fixes it with the other hose. "Make a wish!" "Ooooh!"',
  who=dict(n=P(11.75,.55,-44,0,face=dict(mad=[[0,.5],[2.9,.4],[3.3,0]],shock=[[3.2,0],[3.4,.7],[5,.3]],smile=[[4.6,0],[5.3,1.1]]),look=looks((0,(10.9,-.6,1.5)),(3.3,(11.45,.2,1.5)),(5.2,(11.40,.2,1.35))),hands=carry,wet=one,soot=ramp(3.3,3.9)),c=P(10.50,.30,76,.5,face=dict(smile=[[0,0],[3.6,0],[4.,1.]]),look=at((11.7,.5,1.15)),fire=dict(aim=(11.44,.36,.98),up=up([0,0],[2.5,0],[2.95,1],[3.8,1],[4.3,.2]),kick=[(3.05,3.75)]),water=dict())),
  jets=[('c','fire',[(3.05,3.75)],.62)],cake='soggy',pillar=on(3.2,99,.3),whoomp=[((11.44,.36,1.1),3.2,1.)],drips=True,char=[gone(ICE),gone(BAK)],smoke=[((7.5,2.9,4.),.9)],cam=C((11.30,-2.45,1.30),(11.18,.6,1.30),43,(11.4,.4,1.2))),
 dict(id='S12',s=6.5,board=[2.6],name='Nothing left',size='Very wide',vo=[('r4',1.3),('c12',4.45)],
  what='The whole street is black and smoking. "Chief? There\'s nothing left to burn." "Then we\'re out of a job."',
  who=dict(c=P(.6,-1.55,0,.5,look=looks((0,(3,-9,2.2)),(4.1,(1.,-9,1.2))),fire=dict(),water=dict()),b=P(-.45,-1.35,8,1.3,look=at((-1,-9,1.4)),fire=dict(),water=dict()),r=P(1.65,-1.35,-8,2.1,look=looks((0,(1,-9,2.4)),(1.1,(.6,-1.6,1.7))),face=dict(shock=[[0,.4]]),fire=dict(),water=dict())),
  char=[gone(z) for z in(CND,HAY,EXT,BAK,ICE,FWK,CUR)],smoke=[((x,2.9,z),1.) for x,z in((-12,5),(-6.5,3.),(-3.5,6.5),(-.5,4.4),(3.,3.),(6.,6.),(8.6,3.),(12.,4.6),(14.5,3.))],truck=(-6.2,-1.75,0),bits=True,cam=C([[0,(.6,-8.2,1.30)],[6.5,(.6,-7.7,1.30)]],(.6,0,2.75),24,(.6,-1.5,1.4),14.)),
 dict(id='S13',s=1.5,board=[.9],name='The Chief thinks',size='Extreme close-up',vo=[],what='A thought. The Chief looks at Kevin.',
  who=dict(c=P(0,-1.9,0,.5,look=looks((0,(0,-9,1.7)),(.55,(3.5,-6.0,1.62))),face=dict(blink=[[0,0]]),fire=dict(),water=dict())),char=[gone(z) for z in(HAY,EXT,BAK,ICE,FWK)],smoke=[((1.6,2.9,2.),1.)],cam=C((.02,-3.1,1.62),(.0,-1.9,1.60),88,'c',4.)),
 dict(id='S14',s=1.4,board=[.9],name='Kevin thinks',size='Extreme close-up',vo=[],what='Kevin looks at Brenda.',
  who=dict(r=P(0,-1.9,0,2.1,look=looks((0,(0,-9,1.7)),(.45,(-3.5,-6.0,1.62))),face=dict(smile=[[.6,0],[1.1,.4]]),fire=dict(),water=dict())),char=[gone(z) for z in(HAY,EXT,BAK,ICE,FWK)],smoke=[((-1.6,2.9,2.),1.)],cam=C((.0,-3.1,1.68),(.0,-1.9,1.665),88,'r',4.)),
 dict(id='S15',s=1.4,board=[.9],name='Brenda sighs',size='Extreme close-up',vo=[],what='Brenda looks at both of them. She already knows.',
  who=dict(b=P(0,-1.9,0,1.3,look=looks((0,(3.0,-6,1.6)),(.45,(-3.,-6.0,1.58)),(.95,(0,-9,1.6))),fire=dict(),water=dict())),char=[gone(z) for z in(HAY,EXT,BAK,ICE,FWK)],smoke=[((1.2,2.9,2.),1.)],cam=C((.0,-3.1,1.56),(.0,-1.9,1.53),88,'b',4.)),
 dict(id='S16',s=3.0,board=[1.3,2.5],name='The solution',size='Wide',vo=[],
  what='Three flame nozzles come up. FWOOSH.',
  who=dict(c=P(.6,-.75,0,.5,look=looks((0,(1.9,-1.9,1.7)),),fire=dict(aim=(1.75,-1.65,1.4),up=up([0,0],[.35,0],[1.1,1]),kick=[(1.75,99)]),water=dict(),burn=on(2.0,99,.35)),b=P(-.75,-1.85,112,1.3,look=at((.6,-.8,1.7)),fire=dict(aim=(.55,-.85,1.4),up=up([0,0],[.55,0],[1.3,1]),kick=[(1.78,99)]),water=dict(),burn=on(2.1,99,.35)),r=P(1.95,-1.75,-112,2.1,face=dict(smile=[[0,.4],[1.,1.]]),look=at((-.7,-1.8,1.6)),fire=dict(aim=(-.65,-1.8,1.35),up=up([0,0],[.2,0],[.95,1]),kick=[(1.72,99)]),water=dict(),burn=on(1.95,99,.35))),
  jets=[('c','fire',[(1.75,2.5)],1.25),('b','fire',[(1.78,2.5)],1.3),('r','fire',[(1.72,2.5)],2.1)],whoomp=[((.6,-.9,1.2),2.,1.5),((1.8,-1.8,1.2),1.95,1.5),((-.6,-1.8,1.2),2.1,1.5)],char=[gone(z) for z in(CND,HAY,EXT,BAK,ICE,FWK,CUR)],smoke=[((x,2.9,z),1.) for x,z in((-6.5,3.),(-3.5,6.5),(-.5,4.4),(3.,3.),(6.,6.))],bits=True,cam=C((.6,-6.6,1.35),(.6,-1.,1.42),33,(.6,-1.4,1.4),14.)),
 dict(id='S17',s=8.6,board=[1.6,6.9],name='Back in business',size='Medium wide',vo=[('r5',.5),('c13',3.05),('b3',5.85)],
  what='All three stand there burning, perfectly calm. "Chief! You\'re on FIRE!" "Thank you, Kevin. So are you." Brenda: "Well... at least we\'re doing a job." END.',
  who=dict(c=P(.6,-1.35,0,.5,face=dict(smile=[[0,.2],[2.9,.7]]),look=looks((0,(.8,-9,1.9)),(2.8,(1.6,-1.4,1.7)),(5.4,(.6,-9,1.8))),fire=dict(),water=dict(),burn=one,bsize=.8,soot=lambda t:.55),b=P(-.45,-1.25,6,1.3,look=looks((0,(-.3,-9,1.5)),(5.6,(.2,-6.0,1.5))),fire=dict(),water=dict(),burn=one,bsize=.8,soot=lambda t:.55),r=P(1.62,-1.25,-10,2.1,face=dict(smile=[[0,.9]],shock=[[.4,0],[.6,.4],[2.7,.2]]),look=looks((0,(.6,-1.35,1.75)),(5.5,(1.4,-9,1.7))),fire=dict(),water=dict(),burn=one,bsize=.8,soot=lambda t:.55)),
  char=[gone(z) for z in(CND,HAY,EXT,BAK,ICE,FWK,CUR)],smoke=[((x,2.9,z),1.) for x,z in((-3.5,5.),(-1.5,2.6),(3.,3.),(5.,5.))],bits=True,cam=C((.58,-4.85,1.50),(.58,-1.,1.55),43,(.6,-1.35,1.6),10.)),
]
def cig(t,a): return hands(R=H(lambda t:(.12,.34,.18),(-.2,.6,.75),(-1,.1,0),38),L=H((.24,.06,-.42),(0,.3,-1),(-1,0,0),14))(t,a)
START={}; _t=0
for s_ in SHOTS: START[s_['id']]=_t; _t+=round(s_['s']*24)/24
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
