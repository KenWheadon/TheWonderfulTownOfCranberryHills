"""LUNCH ENDS AT TWO. 24 pictures a second, metres and seconds.
n Mr. Noon, d Doreen, p the man with the pie, e the Moray Eel, g Pig Man on his tandem (outside). yaw 0 faces -Y (customers), 180 faces +Y (Doreen), 90 faces +X.
Clock times are minutes since noon: 119 is 1:59, 120 is 2:00, 121 is 2:01. 'warp' turns film time into the time of the action, so a shot can run backwards or stand still; whoever is in 'free' ignores it."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; Z0=1.05; ST=-.075
XE,XP=-.9,.9                       # where the eel and the pie man sit
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.1),palm=(0,0,-1),grip=18,w=1.,pole=(.8,-.3,-.7),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to the chest: x outwards, y forwards, z up. A hand may also be a function (t, actor) -> target in the world"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); G,P=a.solve(t); c=P['Spine2']; o={}
        for n,h in Q.items():
            if callable(h): o['Left' if n=='L' else 'Right']=h(t,a); continue
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=W@(c+f(at)),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
def mix(h0,h1,u):
    """between two world targets"""
    if u<=0: return h0
    if u>=1: return h1
    L=lambda a,b:V(a).lerp(V(b),u); return dict(at=L(h0['at'],h1['at']),dir=L(h0['dir'],h1['dir']),palm=L(h0['palm'],h1['palm']),pole=L(h0['pole'],h1['pole']),grip=h0['grip']+(h1['grip']-h0['grip'])*u,w=1.)
def P(x,y,yaw=0,p=0.,lean=2.,**k):
    d=dict(clip='77_02',t0=1.+p*2,time=.30,at=(x,y),yaw=yaw,lean=(lean if callable(lean) or isinstance(lean,list) else (lambda t:(lean+.8*sin(t*1.6+p),.8*sin(t*1.1+p)))),pin=True,face={}); d.update(k); return d
def sit(t,s,G,P):
    """thighs forward, shins down"""
    for S_ in('Left','Right'): r=Matrix.Rotation(math.radians(-82),3,'X'); s._turn(G,P,S_+'UpLeg',r); s._turn(G,P,S_+'Leg',r.inverted())
def at(p,w=.95): return lambda t:(V(ev(p,t)),ev(w,t))
def C(at,look,lens,focus,fstop=5.6,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def TR(x,y,z,yaw=0,p=0,r=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(p),4,'X')@Matrix.Rotation(math.radians(r),4,'Y')
still=lambda *a:(lambda t,R,M=TR(*a):M)
def cp(a,v,t): W=a.world(t); G,P_=a.solve(t); return W@(P_['Spine2']+V((v[0],-v[1],v[2])))
REST=dict(L=H((.17,.40,-.235),dir=(-.35,1,0),grip=16),R=H((.17,.40,-.235),dir=(-.35,1,0),grip=16))
# ---- the hands on his face
def dial(a,t,deg,r,y=-.072):
    M=a.headm(t); q=math.radians(deg); return M@(a.noon.c+V((r*sin(q),y,r*cos(q)))),M.to_3x3()
def onminute(m,r=.112,off=(0,0,0),pz=.35):
    """his right fist round the minute hand; m = minutes since noon"""
    def go(t,a):
        d_=(ev(m,t)%60)*6; d_=d_-360 if d_>180 else d_; o,R=dial(a,t,d_,r); q=math.radians(d_); dr=R@V((cos(q),-.10,-sin(q))); n=R@V((0,1,0)); f=V(ev(off,t)); return dict(at=o-dr*.083-n*.030+R@f,dir=dr,palm=n,pole=R@V((-1.,-.10,pz)),grip=64,w=1.)
    return go
def onhour(m,r=.078,off=(0,0,0),pz=.35):
    def go(t,a):
        d_=ev(m,t)/60*30; o,R=dial(a,t,d_,r,-.064); q=math.radians(d_); dr=R@V((-cos(q),-.10,sin(q))); n=R@V((0,1,0)); f=V(ev(off,t)); return dict(at=o-dr*.083-n*.030+R@f,dir=dr,palm=n,pole=R@V((1.,-.10,pz)),grip=64,w=1.)
    return go
HOLDM=onminute(120.,.138,pz=1.2); HOLDH=onhour(120.,.096,pz=1.2)     # both hands, held at two o'clock
def reach(h,g,k):
    """from an ordinary place h (as for hands) to a grip g, by the keys k"""
    def go(t,a,side): return mix(hands(**{side:h})(t,a)['Left' if side=='L' else 'Right'],g(t,a),ev(k,t))
    return go
def RH(h,g,k): f=reach(h,g,k); return lambda t,a:f(t,a,'R')
def LH(h,g,k): f=reach(h,g,k); return lambda t,a:f(t,a,'L')
# ---- the people at the counter
def noon(x,**k):
    d=P(x,.84,0,.2,sit=True,z=ST,hands=hands(**REST),look=at((x,-1.0,1.52),.9),lean=[(0,(3,0)),(9,(4,0))],mins=121.,eyes=(0,0),lid=.34,low=.30,brow=-.25); d.update(k); return d
def pieman(gone=0.,eat=None,x=XP,**k):
    """one mouthful every second; eat = seconds at which the fork is in the mouth"""
    from actor import blade_hand
    def up(t):
        if not eat: return 0.
        return max(0,max(1-abs(t-b)/.42 for b in eat))
    U=lambda t:S(min(1,1.35*up(t)))
    def rh(t,a):
        u=U(t); m=a.mouth(t); tip=V((x-.02,.20,Z0+.035)).lerp(m+V((-.012,-.020,-.004)),u); tip.y-=.10*sin(pi*u); B=V((.12,-.62,-.78)).lerp(V((.42,.86,.22)),u).normalized(); return dict(blade_hand(tip-B*.160,B,V((1,-.2,.1)),grip=60),pole=V((-.75,.25,-.55)),w=1.)
    d=P(x,.86,0,.4,sit=True,z=ST,look=lambda t:(V((x,.12,1.05)) if up(t)<.7 else V((x,-1.0,1.42)),.75),lean=lambda t:(9-3*U(t),0),hands=hands(L=H((.20,.36,-.23),dir=(-.3,1,0),grip=18),R=rh),hold=dict(Right='fork'),chew=[(b+.12,b+.80) for b in eat or []],pie=gone,face={}); d.update(k); return d
def bottleM(t,shake=1.):
    b=shake*.02*abs(sin(t*2*pi*1.1))-(0 if shake else .17); return Matrix.Translation((XE+.02,.37,1.275-b))@Matrix.Rotation(math.radians(140),4,'X')@Matrix.Translation((0,0,-.085))
def eel(slap=True,**k):
    def rh(t,a): M=bottleM(t,1. if slap else 0.); o=M@V((0,0,.060)); dr=V((1,-.15,.0)).normalized(); n=V((0,-.85,-.5)).normalized(); return dict(at=o-dr*.083-n*.030,dir=dr,palm=n,pole=V((-.8,.3,-.6)),grip=58,w=1.)
    def lh(t,a):
        u=abs(sin(t*2*pi*.55)) if slap else .06; b=bottleM(t,1. if slap else 0.)@V((0,0,-.012)); q=b+V((.03,.06,.03+.13*u)); return dict(at=q+V((.02,.075,.03)),dir=V((-.25,-1,-.25)),palm=V((0,-.35,-1)),pole=V((.9,.3,-.3)),grip=6,w=1.)
    d=P(XE,.86,0,.7,sit=True,z=ST,look=at((XE,.10,1.10),.55),lean=4.,hands=hands(L=lh,R=rh),bottle=slap); d.update(k); return d
def pig(x0,v,**k): d=dict(x0=x0,v=v,y=7.3); d.update(k); return d
# ---- Doreen
CARRY=dict(L=H((.140,.265,-.135),dir=(-.12,1,-.02),palm=(-1,-.1,.15),grip=12),R=H((.140,.265,-.135),dir=(-.12,1,-.02),palm=(-1,-.1,.15),grip=12))
def bowlin(t,R): return Matrix.Translation(cp(R.A['d'],(0,.375,-.175),t))
def dor(x,y=-.78,yaw=180,**k): d=P(x,y,yaw,.6,lean=2.,hands=hands(**{q:H((.21,.36,-.215),dir=(-.45,1,-.1),grip=14) for q in 'LR'}),look=at((x,1.,1.52),.85),face=dict(bored=.35)); d.update(k); return d
def walk(x0,v=.72,x1=9.,y=-.80): return lambda t:(min(x1,x0+v*t) if v>0 else max(x1,x0+v*t),y,90 if v>0 else -90)
GAIT=dict(clip='07_01',t0=.1,time=.62,pin=True,lean=lambda t:(0,0))
rev=lambda T0,k=1.:(lambda t:max(0,T0-k*t))      # the action runs backwards from T0
def slide_(a,b,t0,d): return lambda t,R:Matrix.Translation(V(a).lerp(V(b),S((t-t0)/d)))
def quiver(t0,a=1.): return lambda t:(3+a*.9*sin(t*47)*(t>t0),a*.7*sin(t*53+1)*(t>t0))
EYES_U=lambda **k:k
LAY=(2.93,.17,Z0+.004)
def drawspoon(x,t0,t1):
    """out of the holster, a turn in the air, down on the counter"""
    return RH(H((.19,.02,-.42),dir=(0,.2,-1),palm=(-1,0,0),grip=62),lambda t,a:dict(at=V((x+.10,.30,Z0+.105)) ,dir=V((.35,-.9,-.42)),palm=V((.3,-.1,-1)),pole=V((-.8,.3,-.5)),grip=50,w=1.),[(0,0),(t0,0),(t1,1),(9,1)])
def spoonM(x,t0,t1,lay=True):
    def f(t,R):
        a=R.A['n']
        if t<t1+.06: return a.grip('Right',t)@Matrix.Rotation(math.radians(180),4,'Y')@Matrix.Rotation(-2*pi*S((t-t0)/(t1-t0)),4,'X')
        return TR(x+.20,.14,Z0+.006,-8,-90)
    return f
layspoon=lambda x:still(x+.20,.14,Z0+.006,-8,-90)
def spoonhand(t,a):
    """spoon out over the counter, waiting; at the clack it comes down on nothing"""
    from actor import blade_hand
    B=V((.30,-.72,-.36-.30*S((t-1.0)/.6))).normalized(); tip=V((-.045,.20-.02*S((t-1.0)/.6),1.235-.030*S((t-1.0)/.6)-.135*S((t-2.95)/.13))); return dict(blade_hand(tip-B*.112,B,V((1,.1,.1)),grip=62),pole=V((-.8,.3,-.5)),w=1.)
SHOTS=[
 dict(id='S01',s=3.5,name='ONE MINUTE PAST',size='insert',board=[1.0],view='K',what='The wall of a diner. Two signs: LUNCH ENDS AT 2:00. SOUP READY AT 2:00. Between them a flip clock. It says 2:00. Clack. 2:01.',
  flip=[(0,'200'),(1.9,'201')],cam=C([(0,(0,1.9,2.05)),(3.5,(0,1.6,2.08))],(0,-2.1,2.36),36,(0,-2.1,2.4),8.)),
 dict(id='S02',s=3.2,name='A STRANGER',size='low shot',board=[1.6],view='W',what='The door swings open on a white hot street. Boots. A gun belt. We do not see his face.',door=lambda t:S((t+.10)/.45)*(1-.75*S((t-1.9)/1.5)),
  who=dict(n=dict(clip='07_01',t0=.15,time=.74,at=(-4.20,5.10),yaw=17,t_face=1.2,lean=lambda t:(5,0),look=lambda t:(V((-3.0,1.4,.9)),.7),hands=hands(L=H((.24,.06,-.46),dir=(0,.25,-1),palm=(-1,0,0),grip=26),R=H((.25,.05,-.44),dir=(0,.25,-1),palm=(-1,0,0),grip=20)),mins=121.,eyes=(0,-.4),lid=.5,low=.3,brow=-.3,hat=(16,0)),p=pieman(1.,x=XP,hold={},look=at((-3.6,3.,1.4),.9)),e=eel())
  ,cam=C([(0,(-3.08,1.05,.36)),(3.2,(-3.06,1.10,.38))],[(0,(-3.62,4.4,.50)),(3.2,(-3.35,4.0,.66))],42,(-3.4,3.4,.5),7.),exposure=.05),
 dict(id='S03',s=3.4,name='MR. NOON',size='medium close-up',board=[2.6],view='W',what='The hat comes up. Under it is a clock. 2:01. Title.',
  who=dict(n=P(-1.9,2.3,0,.3,lean=[(0,(12,0)),(.7,(12,0)),(1.5,(1,0)),(3.4,(0,0))],look=at([(0,(-1.9,1.6,.9)),(.7,(-1.9,1.6,.9)),(1.5,(-1.9,-1.,1.72)),(3.4,(-1.9,-1.,1.72))],1.),hands=hands(L=H((.24,.06,-.46),dir=(0,.25,-1),palm=(-1,0,0),grip=26),R=H((.25,.05,-.44),dir=(0,.25,-1),palm=(-1,0,0),grip=20)),mins=121.,eyes=[(0,(0,-.6)),(1.4,(0,-.6)),(1.7,(0,0)),(2.4,(0,0)),(2.55,(.5,.05)),(3.4,(.5,.05))],lid=[(0,.6),(1.4,.6),(1.75,.36)],low=.30,brow=-.35,hat=[(0,(18,0)),(.8,(18,0)),(1.6,(0,0))],blinks=[2.35]))
  ,cam=C([(0,(-1.80,.92,1.62)),(3.4,(-1.83,1.06,1.64))],[(0,(-1.9,2.3,1.72)),(3.4,(-1.9,2.3,1.74))],32,'n',4.5),key=.9),
 dict(id='S04',s=3.5,name='SOUP',size='medium shot',board=[.55,2.4],view='W',what='At the counter he draws a soup spoon from the holster, spins it, and lays it down. "Soup. Please." Outside, Pig Man goes by on his tandem.',vo=[('n1',1.5)],
  who=dict(n=noon(2.7,hands=hands(L=REST['L'],R=drawspoon(2.7,.15,.75)),lid=[(0,.42),(1.2,.42),(1.5,.34)],eyes=[(0,(0,-.6)),(.95,(0,-.6)),(1.25,(-.15,.02))]),p=pieman(1.,hold={}),g=pig(-1.2,2.6))
  ,props=[('spoon',spoonM(2.7,.1,.75),{})],cam=C([(0,(2.42,-1.02,1.66)),(3.5,(2.45,-.94,1.66))],(2.64,.8,1.415),28,'n',5.6)),
 dict(id='S05',s=2.7,name='LUNCH ENDS AT TWO',size='medium shot, over his shoulder',board=[1.2],view='K',what='Doreen has worked here a long time. Her hair is a beehive. "Lunch ends at two." The clock behind her says 2:01.',vo=[('d1',.7)],flip=[(0,'201')],
  who=dict(d=dor(2.2,look=at((2.65,.8,1.62),.9)),n=noon(2.7))
  ,cam=C((2.0,2.02,1.60),(1.72,-1.1,1.74),28,'d',5.6)),
 dict(id='S06',s=2.9,name='NEVER LATE',size='close-up',board=[1.4],view='W',what='"I\'m never late." His hand comes up to his own minute hand.',vo=[('n2',.5)],
  who=dict(n=noon(2.7,hands=hands(L=REST['L'],R=RH(REST['R'],onminute(121.),[(0,0),(1.65,0),(2.45,1),(9,1)])),brow=[(0,-.25),(1.6,-.25),(2.2,-.6)],eyes=[(0,(-.1,0)),(1.7,(-.1,0)),(2.3,(-.1,.5))])),cam=C([(0,(2.62,-.40,1.60)),(2.9,(2.64,-.32,1.62))],(2.68,.8,1.63),40,'n',5.)),
 dict(id='S07',s=2.0,name='HE WINDS IT BACK',size='extreme close-up',board=[1.4],view='W',what='The fist closes. Rust. He drags the minute hand back from 2:01 to 1:59.',
  who=dict(n=noon(2.7,mins=[(0,121.),(.35,121.),(1.45,119.),(9,119.)],hands=hands(L=REST['L'],R=onminute([(0,121.),(.35,121.),(1.45,119.),(9,119.)])),shake=[(0,0),(.35,1),(1.45,1),(1.6,0)],eyes=(-.05,.55),lid=.36,low=.36,brow=-.8,face=dict(grit=1.)))
  ,cam=C((2.64,.06,1.70),(2.70,.8,1.705),47,'n',5.)),
 dict(id='S08',s=1.7,name='THE PIE COMES BACK',size='close-up, running backwards',board=[.5,1.4],view='W',what='The man next door un-eats his pie, forkful by forkful.',warp=rev(3.6,2.1),
  who=dict(p=pieman(lambda t:(0,.25,.5,.75)[min(3,int(max(0,(t+.45)/.9)))],eat=[.45,1.35,2.25,3.15],look=at((.84,-.9,1.52),.9),lean=[(0,(3,0)),(9,(3,0))]),e=eel(),g=pig(2.0,-1.4*-1)),cam=C((.80,-.86,1.42),(.88,.8,1.32),31,'p',5.)),
 dict(id='S09',s=1.5,name='EVERYTHING COMES BACK',size='wide shot, running backwards',board=[.8],view='W',what='The fan, the ketchup and Pig Man all go backwards.',warp=rev(3.2,2.1),fan=7.,
  who=dict(p=pieman(.5,eat=[.9,2.2]),e=eel(),g=pig(-3.6,2.6),n=noon(2.7,mins=119.)),cam=C((.55,-1.62,1.62),(.35,1.6,1.40),23,(0,.8,1.4),8.)),
 dict(id='S10',s=1.3,name='ONE FIFTY-NINE',size='insert, running backwards',board=[1.1],view='K',what='The wall clock follows him down to 1:59.',warp=rev(1.3,1.),flip=[(0,'159'),(.55,'200'),(1.0,'201')],cam=C((0,.35,2.28),(0,-2.1,2.40),46,(0,-2.1,2.4),8.)),
 dict(id='S11',s=2.7,name='IT\'S ONE FIFTY-NINE',size='close-up',board=[1.2],view='W',what='"It\'s one fifty-nine." And on his face it is.',vo=[('n3',.7)],
  who=dict(n=noon(2.7,mins=119.,hands=hands(L=REST['L'],R=RH(REST['R'],onminute(119.),[(0,1),(.1,1),(.75,0),(9,0)])),lid=.38)),cam=C([(0,(2.62,-.34,1.62)),(2.7,(2.63,-.28,1.62))],(2.68,.8,1.63),40,'n',5.)),
 dict(id='S12',s=3.4,name='SO IT IS',size='medium shot, over his shoulder',board=[1.3,2.7],view='K',what='Doreen turns, looks at the wall, turns back. "So it is."',vo=[('d2',2.2)],flip=[(0,'159')],
  who=dict(d=dor(2.2,look=lambda t:(V((2.65,.8,1.62)).lerp(V((.2,-2.1,2.42)),S((t-.3)/.4)*(1-S((t-1.45)/.4))),1.),lean=lambda t:(2,34*S((t-.25)/.45)*(1-S((t-1.4)/.45)))),n=noon(2.7,mins=119.))
  ,cam=C((2.0,2.02,1.60),(1.72,-1.1,1.74),28,'d',5.6)),
 dict(id='S13',s=2.3,name='THEN I\'LL HAVE THE SOUP',size='medium shot',board=[1.],view='W',what='"Then I\'ll have the soup."',vo=[('n4',.4)],
  who=dict(n=noon(2.7,mins=119.,by=[(0,0),(.5,.8),(1.6,.8),(2.,0)],eyes=(-.15,.02)),p=pieman(0.,look=at((XP,.2,1.0),.8)),g=pig(-3.4,2.6)),props=[('spoon',layspoon(2.7),{})],cam=C([(0,(2.45,-.90,1.52)),(2.3,(2.46,-.84,1.52))],(2.62,.8,1.48),28,'n',5.6)),
 dict(id='S14',s=2.3,name='SOUP\'S READY AT TWO',size='close-up',board=[1.],view='K',what='"Soup\'s ready at two." So says the wall.',vo=[('d3',.45)],flip=[(0,'159')],
  who=dict(d=dor(2.45,look=at((2.7,.8,1.62),.9))),cam=C((2.98,.56,1.60),(1.98,-1.2,1.69),32,'d',5.)),
 dict(id='S15',s=2.9,name='THE WAIT',size='long shot down the counter',board=[1.5],view='A',flip=[(0,'159'),(3.0,'200')],what='They look at each other. The fan turns. Down the counter the Moray Eel hits a ketchup bottle. Nothing comes out.',
  who=dict(n=noon(2.7,mins=[(0,119.2),(3.0,120.),(9,120.)],door=[(0,0),(2.85,0),(3.05,1),(4.6,1),(4.8,0)],bird=[(0,0),(2.95,0),(3.12,1),(3.45,.8),(3.6,1),(4.5,1),(4.72,0)],beak=lambda t:max(0,sin((t-3.22)*2*pi*1.7))*(3.2<t<4.4),lid=.36,blinks=[2.2]),d=dor(2.70,look=at((2.7,.8,1.66),.9),blinks=[1.3,4.7]),p=pieman(.25,eat=[1.0,2.9,4.7]),e=eel())
  ,props=[('spoon',layspoon(2.7),{})],cam=C([(0,(4.62,.10,1.62)),(5.6,(4.40,.09,1.62))],(0,.02,1.42),34,(2.7,.4,1.5),7.)),
 dict(id='S40',s=2.5,name='CUCKOO',size='close-up',board=[.85],view='W',what='It is two o\'clock. A little door opens in the hat. The cuckoo whistles twice. His eyes go up to look.',vo=[('c1',.45)],
  who=dict(n=noon(2.7,mins=120.,door=[(0,0),(.12,0),(.30,1),(1.85,1),(2.05,0)],bird=[(0,0),(.22,0),(.38,1),(.70,.8),(.85,1),(1.75,1),(1.95,0)],beak=lambda t:max(0,sin((t-.47)*2*pi*1.7))*(.45<t<1.65),lid=[(0,.36),(.4,.36),(.6,.15),(2.0,.15),(2.2,.36)],eyes=[(0,(0,0)),(.45,(0,0)),(.6,(0,.95)),(1.95,(0,.95)),(2.1,(0,0))],blinks=[]),p=pieman(.25,eat=[1.6]),g=pig(3.6,-2.4*-1)),cam=C([(0,(2.36,-.40,1.84)),(2.5,(2.38,-.34,1.84))],(2.70,.8,1.80),45,'n',5.6)),
 dict(id='S16',s=2.3,name='ORDER UP',size='insert',board=[1.5],view='K',what='The hatch. A bowl of soup slides in under the lamps. Ding.',steam=True,flip=[(0,'200')],props=[('bowl',slide_((1.10,-2.17,1.215),(.36,-2.17,1.215),.22,.80),{})],ding=1.15,cam=C([(0,(.66,-1.02,1.50)),(2.3,(.62,-1.12,1.47))],(.42,-2.2,1.27),44,(.36,-2.17,1.26),5.)),
 dict(id='S17',s=4.0,name='SHE DOES NOT HURRY',size='tracking shot',board=[1.,3.],view='K',what='Doreen carries the bowl the whole length of the counter. She has never hurried in her life.',steam=True,flip=[(0,'200')],
  who=dict(d=dict(dor(0,**GAIT),path=walk(-.25,.56),hands=hands(**CARRY),look=lambda t:(V((-.25+.56*t+2.2,-.7,1.50)),.8)),p=pieman(.5,eat=[.8,2.6],look=at((XP,-1.,1.3),.5)),n=noon(2.7,mins=120.))
  ,props=[('bowl',bowlin,{})],cam=C(lambda t:(.35+.56*t,1.45,1.58),lambda t:(-.02+.56*t,-.8,1.55),29,'d',5.6)),
 dict(id='S18',s=1.0,name='CLACK',size='insert',board=[.7],view='K',what='2:01.',flip=[(0,'200'),(.3,'201')],cam=C((0,.10,2.33),(0,-2.1,2.40),50,(0,-2.1,2.4),8.)),
 dict(id='S19',s=4.6,name='LUNCH IS OVER',size='medium shot, over his shoulder',board=[1.6,4.],view='K',what='One foot from the counter, she stops. "Lunch ends at two." The soup goes back.',vo=[('d4',1.1)],flip=[(0,'201')],steam=True,
  who=dict(d=dict(dor(2.2,-.80),path=lambda t:(2.2-.42*max(0,t-3.1),-.80,180+90*S((t-2.65)/.7)),look=lambda t:(V((2.7,.8,1.62)) if t<2.5 else V((-1.,-.8,1.5)),.9),hands=hands(**CARRY)),n=noon(2.7,mins=121.,lean=[(0,(12,0)),(1.0,(12,0)),(2.4,(5,0))]))
  ,props=[('bowl',bowlin,{})],cam=C((2.0,2.02,1.60),(1.72,-1.1,1.74),28,'d',5.6)),
 dict(id='S20',s=1.4,name='HIS EYES',size='extreme close-up',board=[.8],view='W',what='His eyes.',who=dict(n=noon(2.7,mins=121.,lid=[(0,.26),(.7,.42),(9,.42)],low=[(0,.2),(.7,.40)],brow=[(0,-.3),(.7,-.9)],eyes=(-.12,0),blinks=[])),cam=C([(0,(2.66,-.02,1.60)),(1.4,(2.665,.04,1.60))],(2.69,.8,1.605),68,'n',5.6)),
 dict(id='S21',s=1.4,name='HER EYES',size='extreme close-up',board=[.8],view='K',what='Her eyes. A bee.',flip=[(0,'201')],who=dict(d=dor(2.45,look=at((2.55,.8,1.55),.95),blinks=[],face=dict(bored=.6))),cam=C([(0,(2.52,.16,1.585)),(1.4,(2.515,.10,1.585))],(2.46,-.8,1.575),72,'d',5.6)),
 dict(id='S22',s=1.7,name='THE DRAW',size='extreme close-up',board=[.6,1.5],view='W',what='His fingers twitch beside his face. He draws.',
  who=dict(n=noon(2.7,mins=[(0,121.),(1.12,121.),(1.5,119.),(9,119.)],hands=hands(L=REST['L'],R=lambda t,a:dict(onminute([(0,121.),(1.12,121.),(1.5,119.),(9,119.)],off=[(0,(-.10,-.05,.0)),(.85,(-.10,-.05,.0)),(1.0,(0,0,0))])(t,a),grip=(26+22*sin(t*19)*(t<.85) if t<.9 else 64))),eyes=(-.12,0),lid=.40,low=.38,brow=-.9,face=dict(grit=[(0,0),(1.0,0),(1.2,1)]),blinks=[]))
  ,cam=C((2.60,.0,1.68),(2.65,.8,1.69),46,'n',5.)),
 dict(id='S23',s=1.7,name='SHE GOES BACK',size='tracking shot, running backwards',board=[.8],view='K',what='Doreen walks backwards, with the soup, exactly as slowly.',warp=rev(4.2,2.2),steam=True,flip=[(0,'200')],
  who=dict(d=dict(dor(0,**GAIT),path=walk(-.25,.56),hands=hands(**CARRY),look=lambda t:(V((-.25+.56*t+2.2,-.7,1.50)),.8)),p=pieman(.25,eat=[.8,2.2,3.6]),n=noon(2.7,mins=120.))
  ,props=[('bowl',bowlin,{})],cam=C((1.15,1.75,1.60),(1.0,-.8,1.52),25,'d',5.6)),
 dict(id='S24',s=5.0,name='ONE STOOL CLOSER',size='medium wide shot',board=[1.4,3.4],view='K',what='He has moved one stool closer. The cuckoo whistles, tired. She stops to fill the pie man\'s coffee. Clack. She looks at the soup. She takes it away.',vo=[('c2',.25)],steam=True,flip=[(0,'159'),(.2,'200'),(3.05,'201')],
  who=dict(d=dict(dor(0,-.80),path=lambda t:(lerpk(t,[(0,.05),(1.2,.80),(3.6,.80),(5.,.10)]),-.80,lerpk(t,[(0,110),(.9,125),(1.3,180),(3.5,180),(4.1,270),(5,270)])),look=lambda t:(V((.85,.25,1.1)) if t<3.0 else V((.95,-.3,1.2)) if t<3.7 else V((-1.5,-.8,1.5)),.9),hands=hands(L=CARRY['L'],R=H([(0,(.24,.26,-.10)),(1.2,(.24,.26,-.10)),(1.7,(.10,.52,.03)),(2.9,(.10,.52,.03)),(3.3,(.24,.26,-.1))],dir=[(0,(-.3,1,0)),(1.7,(-.5,1,.1)),(9,(-.5,1,.1))],palm=(-1,0,0),grip=62))),n=noon(1.8,mins=[(0,119.8),(.2,120.),(3.0,120.),(3.05,121.)],door=[(0,1),(1.9,1),(2.1,0)],bird=[(0,.6),(.15,1),(1.8,1),(2.05,0)],beak=lambda t:max(0,sin((t-.3)*2*pi*1.13))*(.3<t<1.95)),p=pieman(.75,eat=[4.2],look=at((XP,-.4,1.2),.7)))
  ,props=[('bowl',lambda t,R:Matrix.Translation(cp(R.A['d'],(.10,.375,-.175),t)),{}),('pot',lambda t,R:potM(t,R),{}),('cup',still(XP+.12,.05,Z0),{}),('pour',lambda t,R:Matrix.Translation((XP+.12,.05,Z0+.09)),dict(on=1.75,off=2.85))],cam=C((1.78,2.35,1.66),(1.02,-.7,1.64),32,'d',5.6)),
 dict(id='S25',s=1.5,name='AGAIN',size='close-up, running backwards',board=[.7],view='W',what='Back it all goes. The pie man has begun to notice.',warp=rev(3.6,2.4),
  who=dict(p=pieman(lambda t:(0,.25,.5,.75)[min(3,int(max(0,(t+.45)/.9)))],eat=[.45,1.35,2.25,3.15],look=at((.70,-.9,1.56),.95),lean=[(0,(3,0)),(9,(3,0))],face={'eyebrows-left-inner-up':.9,'eyebrows-right-inner-up':.9,'shock':.5}),g=pig(3.4,1.6)),cam=C((.84,-.52,1.46),(.90,.8,1.42),36,'p',5.)),
 dict(id='S26',s=4.4,name='ONE INCH',size='close side view',board=[1.6,2.6],view='W',what='Now he sits right opposite the hatch, spoon out. The little door opens. One whistle. The bowl comes down. It is one inch from the counter. Clack. It goes back up. The spoon hits the counter.',vo=[('c3',.35)],steam=True,
  who=dict(n=noon(0,mins=[(0,120.),(2.2,120.),(2.25,121.)],door=[(0,1),(1.25,1),(1.45,0)],bird=[(0,.75),(1.2,.75),(1.4,0)],beak=lambda t:.8*(.38<t<.8),bturn=-.5,look=at([(0,(0,-.9,1.45)),(.6,(0,-.9,1.45)),(1.2,(0,-.2,1.15)),(2.6,(0,-.2,1.15)),(3.2,(0,-.9,1.5))],.8),lean=[(0,(6,0)),(1.4,(14,0)),(3.,(14,0)),(3.8,(7,0))],eyes=[(0,(0,.0)),(1.2,(0,-.5)),(2.6,(0,-.3)),(3.0,(0,.2))],lid=[(0,.3),(1.2,.12),(2.4,.05),(3.2,.45)],hands=hands(L=REST['L'],R=spoonhand)),e=eel())
  ,props=[('spoon',lambda t,R:R.A['n'].grip('Right',t),{}),('bowl',lambda t,R:BM(t),{})],dh=True
  ,cam=C([(0,(1.16,-.66,1.46)),(4.4,(1.08,-.64,1.44))],[(0,(-.02,.32,1.42)),(4.4,(-.02,.32,1.41))],29,'n',6.3)),
 dict(id='S27',s=3.6,name='FOUR TIMES',size='medium close-up',board=[1.6],view='W',what='The man puts down his fork. "I have eaten this pie four times."',vo=[('p1',.75)],
  who=dict(p=pieman(1.,look=lambda t:(V((XP,.1,1.05)) if t<.45 else V((.55,-.8,1.55)),.95),lean=[(0,(8,0)),(.6,(3,0))],hands=hands(L=H((.20,.36,-.23),dir=(-.3,1,0),grip=18),R=H([(0,(.12,.36,-.10)),(.5,(.17,.38,-.225)),(9,(.17,.38,-.225))],dir=(-.3,1,0),grip=[(0,60),(.6,20)])),hold={},face={'eyebrows-left-inner-up':.9,'eyebrows-right-inner-up':.9,'smile':-.2}),n=noon(0,mins=121.,look=at((.2,-.9,1.5),.6),lid=.45)),props=[('fork',still(XP-.17,.10,Z0+.008,10,-90),{})]
  ,cam=C([(0,(.62,-.72,1.50)),(3.6,(.63,-.66,1.50))],(.84,.8,1.43),35,'p',5.)),
 dict(id='S28',s=2.9,name='FOUR PIES',size='medium close-up',board=[1.4],view='K',what='Doreen writes it down. "That\'s four pies."',vo=[('d6',1.15)],flip=[(0,'201')],
  who=dict(d=dor(.35,look=lambda t:(V((.30,-.35,1.22)) if t<1.0 else V((.9,.8,1.5)),.9),hands=hands(L=H((.05,.30,-.06),dir=(-.55,.7,.45),palm=(-.2,-.5,.9),grip=34),R=H(lambda t:(.055+.010*sin(t*17)*(t<1.1),.30,.035+.007*sin(t*23)*(t<1.1)),dir=(-.45,.75,-.30),palm=(-.6,-.2,-.8),grip=52)),face=dict(bored=.5)))
  ,props=[('pad',lambda t,R:R.A['d'].grip('Left',t)@Matrix.Translation((0,-.045,.03))@Matrix.Rotation(.5,4,'X'),{}),('pencil',lambda t,R:R.A['d'].grip('Right',t)@Matrix.Rotation(math.radians(200),4,'X'),{})],cam=C([(0,(.62,.50,1.60)),(2.9,(.60,.44,1.60))],(.32,-.8,1.53),33,'d',5.)),
 dict(id='S29',s=3.4,name='NOBODY MOVE',size='medium close-up',board=[.6,2.9],view='W',what='A spring has come out of his head. His hat is on crooked. He takes hold of himself with both hands. "Nobody move."',vo=[('n5',1.55)],
  who=dict(n=noon(0,mins=121.,spring=[(0,.0),(.18,0),(.30,1.25),(.45,.85),(.6,1.15)],hat=[(0,(-4,7)),(9,(-4,7))],lid=[(0,.3),(.35,.05),(.8,.4),(3.4,.3)],low=.35,brow=[(0,-.2),(.9,-.9)],shake=[(0,0),(2.4,0),(3.,.5)],eyes=[(0,(.0,.0)),(.3,(.6,.6)),(.7,(.6,.6)),(1.,(0,0))],hands=hands(R=RH(REST['R'],onminute(121.),[(0,0),(.9,0),(1.7,1),(9,1)]),L=LH(REST['L'],onhour(121.),[(0,0),(1.2,0),(2.0,1),(9,1)]))),p=pieman(1.,hold={},look=at((.1,.6,1.6),.8)),e=eel(look=at((-.1,.6,1.6),.8)))
  ,props=[('spoon',layspoon(0),{})],cam=C([(0,(-.10,-.72,1.60)),(3.4,(-.08,-.58,1.61))],(0,.8,1.57),32,'n',5.)),
 dict(id='S30',s=2.6,name='TWO O\'CLOCK EXACTLY',size='extreme close-up',board=[2.],view='W',what='2:01. 2:00 and a bit. 2:00 exactly. He holds it there. The ticking stops.',
  who=dict(n=noon(0,mins=[(0,121.),(.3,121.),(1.6,120.),(9,120.)],spring=1.15,hat=(-4,7),lid=.45,low=.55,brow=-1.,shake=[(0,0),(.3,1),(1.6,1.),(2.0,.5)],eyes=(-.05,.5),face=dict(grit=1.2),blinks=[],hands=hands(R=onminute([(0,121.),(.3,121.),(1.6,120.),(9,120.)]),L=onhour([(0,121.),(.3,121.),(1.6,120.),(9,120.)]))))
  ,cam=C([(0,(-.05,.0,1.68)),(2.6,(-.045,.06,1.68))],(0,.8,1.66),42,'n',5.)),
 dict(id='S31',s=3.2,name='NOBODY MOVES',size='wide shot',board=[1.,2.8],view='W',what='Everything stops. The fan. The fork. Pig Man, outside, halfway through falling off. The ketchup has finally left the bottle and hangs in the air. Then, footsteps.',warp=lambda t:1.0,free='dn',steam=False,fan=2.,
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),lid=.35,low=.4,brow=-.9,shake=.5,eyes=[(0,(0,.4)),(1.4,(0,.3)),(1.9,(.8,0)),(4.4,(.3,0)),(6.4,(0,0))],face=dict(grit=1.),hands=hands(R=HOLDM,L=HOLDH)),p=pieman(0.,eat=[1.16],look=at((XP,-1.,1.45),.9),face=dict(gape=.9)),e=eel(False,look=at((XE,.25,1.15),.7)),g=pig(1.15,0,y=6.9,tip=.42),
   d=dict(dor(0,**dict(GAIT,time=.55)),path=lambda t:(lerpk(t,[(0,-3.6),(1.3,-3.0),(3.0,-1.55),(3.3,-1.35),(4.0,-1.30),(5.2,-.62),(6.4,-.46)]),-.70,lerpk(t,[(0,90),(3.0,90),(3.4,55),(4.0,55),(4.5,90),(5.6,150),(6.4,180)])),look=lambda t:(V((XE,.1,1.1)) if 2.7<t<4.2 else V((.2,.5,1.5)),.8),hands=hands(L=H([(0,CARRY['L']['at']),(3.0,CARRY['L']['at']),(3.4,(.02,.62,-.22)),(4.0,(-.02,.80,-.22)),(4.5,CARRY['L']['at'])],dir=(-.12,1,-.02),palm=[(0,(-1,-.1,.15)),(3.0,(-1,-.1,.15)),(3.4,(0,0,-1)),(4.0,(0,0,-1)),(4.5,(-1,-.1,.15))],grip=12),R=CARRY['R'])))
  ,props=[('bowl',bowlin,dict(raw=1)),('spoon',layspoon(0),{}),('glob',(lambda t,R:TR(XE+.02,.25,1.205,0,8)@Matrix.Scale(.78,4)),{}),('eplate',lambda t,R:Matrix.Translation(V((XE+.02,-.04,Z0)).lerp(V((XE+.02,.21,Z0)),S((t-3.4)/.6))),{'raw':1}),('crumbs',still(XP-.05,.42,1.30),{})],noplate=True
  ,cam=C([(0,(.0,-3.10,1.60)),(3.2,(.0,-2.98,1.60))],[(0,(0,.8,1.50)),(3.2,(0,.8,1.50))],37,(0,.8,1.5),9.)),
 dict(id='S38',s=2.7,name='THE KETCHUP',size='insert',board=[.5,1.9],view='W',what='The Moray Eel has waited all film for this ketchup. It hangs in the air. Doreen slides his plate under it on her way past.',warp=lambda t:1.0,free='d',steam=False,fan=2.,
  who=dict(e=eel(False,look=at((XE,.25,1.15),.7)),d=dict(dor(-1.34,-.60,yaw=165),look=at((XE,.2,1.12),.9),hands=hands(L=CARRY['L'],R=lambda t,a:dict(at=V((XE-.115+.0,-.115+.25*S((t-.95)/.75)-.30*(1-S((t-.1)/.7))-.35*S((t-2.0)/.6),Z0+.055)),dir=V((.25,1,-.25)),palm=V((.5,0,-1)),pole=V((-.7,-.2,-.2)),grip=14,w=1.))))
  ,props=[('glob',(lambda t,R:TR(XE+.02,.25,1.205,0,8)@Matrix.Scale(.78,4)),{}),('eplate',lambda t,R:Matrix.Translation(V((XE+.02,-.02,Z0)).lerp(V((XE+.02,.23,Z0)),S((t-.95)/.75))),{'raw':1})],noplate=True,cam=C([(0,(-.70,-.70,1.40)),(2.7,(-.72,-.65,1.39))],(-.93,.24,1.245),31,(-.88,.24,1.16),7.)),
 dict(id='S39',s=2.6,name='EXCEPT ONE',size='wide shot',board=[1.8],view='W',what='She walks on, in no hurry, and stops in front of Mr. Noon.',warp=lambda t:1.0,free='dn',steam=False,fan=2.,
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),lid=.35,low=.4,brow=-.9,shake=.5,eyes=[(0,(0,.4)),(.1,(.75,0)),(1.2,(.3,0)),(2.2,(0,0))],face=dict(grit=1.),hands=hands(R=HOLDM,L=HOLDH)),p=pieman(0.,eat=[1.16],look=at((XP,-1.,1.45),.9),face=dict(gape=.9)),e=eel(False,look=at((XE,.25,1.15),.7)),g=pig(1.15,0,y=6.9,tip=.42),
   d=dict(dor(0,**dict(GAIT,time=.55)),path=lambda t:(lerpk(t+3.9,[(0,-3.6),(1.3,-3.0),(3.0,-1.55),(3.3,-1.35),(4.0,-1.30),(5.2,-.62),(6.4,-.46)]),-.70,lerpk(t+3.9,[(0,90),(3.0,90),(3.4,55),(4.0,55),(4.5,90),(5.6,150),(6.4,180)])),look=lambda t:(V((XE,.1,1.1)).lerp(V((.1,.7,1.55)),S((t-.2)/.6)),.8),hands=hands(L=H(CARRY['L']['at'],dir=(-.12,1,-.02),palm=(-1,-.1,.15),grip=12),R=CARRY['R'])))
  ,props=[('bowl',bowlin,dict(raw=1)),('spoon',layspoon(0),{}),('glob',(lambda t,R:TR(XE+.02,.25,1.205,0,8)@Matrix.Scale(.78,4)),{}),('eplate',lambda t,R:Matrix.Translation(V((XE+.02,-.04,Z0)).lerp(V((XE+.02,.21,Z0)),1.)),{'raw':1}),('crumbs',still(XP-.05,.42,1.30),{})],noplate=True
  ,cam=C([(0,(.0,-2.96,1.60)),(2.6,(.0,-2.84,1.60))],[(0,(0,.8,1.50)),(2.6,(0,.8,1.50))],37,(0,.8,1.5),9.)),
 dict(id='S32',s=3.0,name='I SAID',size='close-up',board=[1.6],view='W',what='He can only move his eyes. "I said... nobody move."',vo=[('n6',.7)],
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),lid=[(0,.35),(.4,.12),(3,.25)],low=.35,brow=-.9,shake=.45,eyes=[(0,(-.7,0)),(.5,(-.2,.05)),(9,(-.1,.05))],face=dict(grit=.45),hands=hands(R=HOLDM,L=HOLDH))),cam=C([(0,(-.06,-.36,1.62)),(3.,(-.055,-.30,1.62))],(0,.8,1.635),40,'n',5.)),
 dict(id='S33',s=2.5,name='TILL SIX',size='medium close-up',board=[1.],view='K',what='"I\'m on till six." The bees are on till six too.',vo=[('d7',.55)],flip=[(0,'200')],
  who=dict(d=dor(.10,look=at((.0,.8,1.62),.9),hands=hands(**CARRY))),steam=True,props=[('bowl',bowlin,{})],cam=C((.50,.62,1.60),(-.02,-1.,1.72),32,'d',5.)),
 dict(id='S34',s=2.6,name='SOUP',size='insert',board=[1.6],view='W',what='Doreen puts the bowl down. It touches the counter. Next to it lies the spoon.',steam=True,who=dict(d=dict(dor(-.44,-.50,yaw=165),look=at((-.02,.10,1.12),.9),hands=hands(L=CARRY['L'],R=lambda t,a:dict(at=BSET(t)+V((-.075,-.012,.052))+V((-.42,-.38,.10))*S((t-.62)/.75),dir=V((.80,.55,-.15)),palm=V((.55,-.75,-.25)),pole=V((-.6,-.3,-.5)),grip=22,w=1.))),n=noon(0,mins=120.,spring=1.15,hat=(-4,7),shake=.4,look=at((0,-.05,1.2),.5),eyes=(0,-.7),lid=.2,hands=hands(R=HOLDM,L=HOLDH))),
  props=[('bowl',lambda t,R:Matrix.Translation(BSET(t)),{}),('spoon',layspoon(0),{})],cam=C([(0,(.30,-.62,1.50)),(2.6,(.28,-.58,1.47))],(.04,.22,1.12),36,(0,.1,1.08),6.3)),
 dict(id='S35',s=1.5,name='A BOWL OF SOUP',size='medium close-up',board=[.7],view='W',what='Soup, at last. He looks at it. He looks at the spoon.',steam=True,
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),low=.2,lid=[(0,.2),(2.6,.1),(3.2,.3)],brow=[(0,-.3),(1.2,.6),(3.,.6)],shake=[(0,.35),(4.4,.5)],eyes=[(0,(0,-.9)),(.7,(0,-.9)),(.9,(.6,-.9)),(1.45,(.6,-.9)),(1.65,(.9,.35)),(2.15,(.9,.35)),(2.35,(-.7,.7)),(2.85,(-.7,.7)),(3.1,(0,-.9)),(9,(0,-.9))],lean=[(0,(5,0)),(3.0,(5,0)),(4.2,(20,0))],look=at((0,-.35,1.32),.7),face=dict(oo=[(0,0),(3.1,0),(3.8,1.)],small=[(0,.6),(3.,.6),(3.4,0)]),hands=hands(R=HOLDM,L=HOLDH)))
  ,props=[('bowl',still(-.02,.10,Z0+.001),{}),('spoon',layspoon(0),{})],cam=C([(0,(-.06,-.98,1.46)),(4.4,(-.05,-.90,1.44))],(.02,.7,1.40),31,'n',5.6)),
 dict(id='S41',s=3.3,name='NO HANDS',size='close-up',board=[.95],view='W',what='He looks at the spoon. He looks at his left hand. He looks at his right hand. He leans in and puts his lips out.',steam=True,
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),low=.2,lid=[(0,.16),(2.0,.12),(2.5,.3)],brow=[(0,.3),(.5,.7),(3.,.7)],shake=[(0,.35),(3.3,.5)],eyes=[(0,(.55,-.95)),(.45,(.55,-.95)),(.62,(.95,.75)),(1.15,(.95,.75)),(1.35,(-.85,.85)),(1.9,(-.85,.85)),(2.12,(0,-.95)),(9,(0,-.95))],lean=[(0,(5,0)),(2.0,(5,0)),(3.0,(15,0))],look=at((0,-.35,1.42),.7),face=dict(oo=[(0,0),(2.1,0),(2.7,1.15)],small=[(0,.6),(2.,.6),(2.3,0)]),blinks=[1.25],hands=hands(R=HOLDM,L=HOLDH)))
  ,props=[('bowl',still(-.02,.10,Z0+.001),{}),('spoon',layspoon(0),{})],cam=C([(0,(-.05,-.30,1.56)),(3.3,(-.045,-.24,1.55))],(0,.8,1.615),40,'n',5.)),
 dict(id='S36',s=5.6,name='GIVE IT A MINUTE',size='close-up',board=[1.4,4.3],view='K',what='"Careful. It\'s hot." She thinks about it. "Give it a minute."',vo=[('d8',.5),('d9',3.75)],flip=[(0,'200')],
  who=dict(d=dor(.10,look=lambda t:(V((.0,.7,1.55)).lerp(V((0,.10,1.1)),S((t-2.5)/.25)*(1-S((t-3.3)/.25))),.95),blinks=[2.75,5.0],face=dict(bored=.35))),cam=C([(0,(.36,.36,1.60)),(5.6,(.34,.28,1.60))],[(0,(-.02,-1.,1.625)),(5.6,(-.0,-1.,1.615))],38,'d',5.)),
 dict(id='S37',s=2.7,name='TWO O\'CLOCK',size='close-up',board=[2.6],view='W',what='He looks at the soup. He looks at her. Both hands stay where they are. It is two o\'clock. It is going to be two o\'clock for some time.',steam=True,
  who=dict(n=noon(0,mins=120.,spring=1.15,hat=(-4,7),low=.25,lid=[(0,.05),(1.2,.05),(2.6,.22)],brow=[(0,.7),(9,.8)],shake=[(0,.3),(3.6,.6)],eyes=[(0,(0,-.9)),(.9,(0,-.9)),(1.15,(-.05,.05)),(9,(-.05,.05))],lean=[(0,(16,0)),(9,(16,0))],look=at((0,-.6,1.45),.8),face=dict(small=[(0,.5)],oo=[(0,.8),(.8,.8),(1.3,0)]),blinks=[2.2],hands=hands(R=HOLDM,L=HOLDH)))
  ,props=[('bowl',still(-.02,.10,Z0+.001),{}),('spoon',layspoon(0),{})],cam=C([(0,(-.05,-1.02,1.46)),(3.6,(-.04,-.86,1.47))],(.0,.7,1.385),30,'n',5.6)),
]
def lerpk(t,k):
    v=curve(k,t); return V(v) if isinstance(v,(list,tuple)) else v
def potM(t,R):
    a=R.A['d']; g=a.grip('Right',t).translation; q=S((t-1.5)/.35)*(1-S((t-2.8)/.35)); return Matrix.Translation(g)@Matrix.Rotation(math.radians(-20),4,'Z')@Matrix.Rotation(math.radians(58)*q,4,'Y')@Matrix.Translation((.105,0,-.07))
BM=lambda t:Matrix.Translation(lerpk(t,[(0,(0,-.36,1.19)),(.7,(0,-.28,1.19)),(1.5,(0,.08,1.15)),(2.1,(0,.09,Z0+.026)),(2.6,(0,.09,Z0+.026)),(3.3,(0,-.12,1.18)),(4.1,(0,-.36,1.19))]))     # one inch from the counter
BSET=lambda t:V((-.02,.10,Z0+.001+.075*(1-S((t+.05)/.42))))      # the bowl, put down at last
START={};_t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
