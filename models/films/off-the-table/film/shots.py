"""OFF THE TABLE. 24 pictures a second, metres and seconds.
m Business Meh, at the left end of the table and looking along +X; p Gold Suit Man, the Zebra's negotiator, at the right end; a the assistant, behind the table with the lamp; z the Zebra.
yaw 0 faces -Y, 90 faces +X.  He waves his arms about whenever he talks, and never reaches for anything.  What is offered is washed off the front edge (-Y) by what comes out of his face."""
import math, numpy as np
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; TZ=.76; Z0=1.05; SEAT=-.42
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.1),palm=(0,0,-1),grip=18,w=1.,pole=(.8,-.3,-.7),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to the chest: x outwards, y forwards, z up; world=True: a place in the world"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); G,P=a.solve(t); c=P['Spine2']; o={}
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
def P(x,y,yaw=0,p=0.,lean=2.,**k):
    d=dict(clip='77_02',t0=1.+p*2,time=.30,at=(x,y),yaw=yaw,lean=(lean if callable(lean) or isinstance(lean,list) else (lambda t:(lean+.8*sin(t*1.6+p),.8*sin(t*1.1+p)))),pin=True,face={}); d.update(k); return d
def sit(t,s,G,P):
    """thighs forward, shins down"""
    for S_ in('Left','Right'): r=Matrix.Rotation(math.radians(-82),3,'X'); s._turn(G,P,S_+'UpLeg',r); s._turn(G,P,S_+'Leg',r.inverted())
def at(p,w=.95): return lambda t:(V(ev(p,t)),ev(w,t))
def C(at,look,lens,focus,fstop=5.6,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def TR(x,y,z,yaw=0,p=0,r=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(p),4,'X')@Matrix.Rotation(math.radians(r),4,'Y')
still=lambda *a:(lambda t,R,M=TR(*a):M)

def sob(t0,t1,a=6.,b=4.2,base=2.):
    """shoulders going"""
    return lambda t:(ev(base,t)+(a*abs(sin(t*b*pi/2)) if t0<t<t1 else 0),1.5*sin(t*3.1))
FLAIL=lambda p=0:dict(L=H(lambda t:(.34+.08*sin(t*9+p),.20+.12*sin(t*11+p),.22+.12*sin(t*13+p)),dir=(.3,.2,1),palm=(0,1,0),grip=5),R=H(lambda t:(.34+.08*sin(t*10+p+1),.20+.12*sin(t*12+p+2),.22+.12*sin(t*9+p+1)),dir=(.3,.2,1),palm=(0,1,0),grip=5))
def wave(X,Y,t,t0=.0,z=.0):
    import numpy as np
    from slime import lumps
    f=(-2.6+3.6*max(0,t-t0)); d=f-X+.25*np.sin(Y*4+t*2); return np.where(d>0,(.018+.085*np.exp(-(d/.35)**2))*np.sqrt(np.clip(d/.08,0,1))*(1+.3*lumps(X,Y,t*3,.5)),0)
def flood(level):
    def h(X,Y,t):
        from slime import lumps
        return ev(level,t)*(1+.10*lumps(X,Y,t*1.6,.16))+.010*lumps(X,Y,t*3,.5)
    return h
def pool_(*cs,**k):
    def h(X,Y,t):
        import slime
        if not hasattr(h,'f'): h.f=slime.pool(cs,**k)
        return h.f(X,Y,t)
    return h

from deal import TX0,TX1,TY
RX=lambda d:Matrix.Rotation(math.radians(d),4,'X'); RY=lambda d:Matrix.Rotation(math.radians(d),4,'Y'); RZ=lambda d:Matrix.Rotation(math.radians(d),4,'Z'); TT=lambda *p:Matrix.Translation(p[0] if len(p)==1 else p)
BM=(-2.84,0); BP=(-.24,0); BA=(-1.60,.90); BZ=(.16,.70); G=9.8
EYEM=V((-2.72,0,1.24)); EYEP=V((-.36,0,1.27)); EYEZ=V((.04,.70,1.86)); LAMP=(-1.27,.34,TZ)
DESK=dict(L=H((.20,.30,-.27),grip=10),R=H((.20,.30,-.27),grip=10)); SMUG=dict(sad=.12,perk=.7,angry=.25); SAD=dict(sad=1.,frown=1.,flat=1.); GRIN=dict(grin=.95)
R_={}
win=lambda t,a,b,i=.25,o=.3:S((t-a)/i)*(1-S((t-b)/o))
def wavy(*ws,big=1.,sp=1.,base=(.20,.30,-.27),p=0.):
    """he talks with his hands: up and all over the place during the windows ws=[(from,to)], and back on the table"""
    def one(q,sg):
        k=lambda t:max([0.]+[win(t,a,b) for a,b in ws])
        at_=lambda t:V(base).lerp(V((.34+.09*big*sin(t*7.3*sp+q),.27+.05*sin(t*5.1*sp+q),.07+.13*big*sin(t*9.2*sp+q*1.3))),k(t))
        return H(at_,dir=lambda t:V((0,1,.1)).lerp(V((.35+.35*sin(t*7.3*sp+q),.45,1.+.3*sin(t*6*sp+q))),k(t)),palm=lambda t:V((0,0,-1)).lerp(V((-.2,.9,.2)),k(t)),grip=lambda t:10+8*sin(t*8+q)*k(t))
    return hands(L=one(.3+p,1),R=one(1.9+p,-1))
def M(**k):
    d=P(*BM,90,.2,z=SEAT,look=at(EYEP,.92),hands=hands(**DESK),face=dict(SMUG)); d.update(k); return d
def B(**k):
    d=P(*BP,-90,.9,z=SEAT,look=at(EYEM,.9),hands=hands(**DESK),face=dict(GRIN),blinks=[]); d.update(k); return d
HOLD=lambda f=.44,z=-.16:hands(L=H((.225,.45,-.13),dir=(.15,1,.15),palm=(1,.1,-.1),grip=26),R=H((.16,.32,-.27),dir=(-.5,1,.1),grip=10))
UP=lambda:hands(L=H((.075,.20,.47),dir=(-.25,.15,1),palm=(-1,0,0),grip=26,pole=(.9,.2,-.4)),R=H((.075,.20,.47),dir=(-.25,.15,1),palm=(-1,0,0),grip=26,pole=(.9,.2,-.4)))
def A(**k):
    d=P(*BA,0,.4,z=SEAT,look=at((-1.6,-1.6,1.24),.85),hands=HOLD(),lean=3.,face=dict(smile=.12)); d.update(k); return d
def Z(**k):
    d=P(*BZ,-90,.6,look=at(EYEM,.7),hands=hands(L=H((.20,.10,-.42),dir=(0,.2,-1),palm=(-1,0,0),grip=20),R=H((.20,.10,-.42),dir=(0,.2,-1),palm=(-1,0,0),grip=20)),face={}); d.update(k); return d
LMP=('lamp',still(*LAMP),{})
def aloft(t,R):
    """the lamp between her hands, above her head"""
    a=R.A['a']; p=(a.grip('Left',t).translation+a.grip('Right',t).translation)/2; return TT(p+V((0,0,-.12)))@RZ(math.degrees(a.world(t).to_euler().z))
LUP=('lamp',aloft,{})
# ---------------------------------------------------------------- the offers
OX=-2.17; OFF_=(OX,0,TZ); OYAW=-52
CX=-1.98; HX=-1.70
slide=lambda x0,x1,t0,d:(lambda t:x0+(x1-x0)*(1-(1-min(1,max(0,(t-t0)/d)))**2.4))
def wash(x,y,t0,tf,yaw=0,turn=40,dx=0,lift=.012,vy=-.55,spin=150,z=0,bob=.004):
    """picked up by the slime at t0, over the front edge at tf, and down"""
    def f(t,R=None):
        u=min(1,max(0,(t-t0)/(tf-t0))); k=u*u*(3-2*u)*.4+u*u*.6; Y=y+(-TY-.02-y)*k; w=max(0,t-tf); q=S((t-t0)/.4)
        return TT(x+dx*k,Y+vy*w,TZ+z+lift*q+bob*q*sin(t*7+x*9)*(w==0)-.5*G*w*w*.8)@RX(min(170,8*q*u+30*S((u-.8)/.2)*0+spin*w*1.6))@RZ(yaw+turn*k)@RX(3*sin(t*5)*q)
    return f
def drop_(x,y,yaw,t0,h=.5,z=0):
    """falls on the table and bounces once"""
    def f(t,R=None):
        u=max(0,t-t0); T0=math.sqrt(2*h/G); q=h-.5*G*u*u if u<T0 else .10*h*4*((u-T0)/.16)*(1-(u-T0)/.16)*.5 if u-T0<.16 else 0; return TT(x,y,TZ+z+q)@RZ(yaw)
    return f
def adrift(x,y,z,yaw=0,p=0.,dx=0,dy=0,k=1.,turn=0):
    return lambda t,R=None:TT(x+dx*t,y+dy*t,z+.012*k*sin(t*2.1+p))@RZ(yaw+turn*t+3*sin(t*1.3+p))@RX(4*k*sin(t*1.7+p))@RY(4*k*sin(t*1.9+p+1))
def sail(a,b,t0,t1,yaw0,yaw1,p=0.,k=1.):
    """floats from a to b"""
    def f(t,R=None): u=S((t-t0)/(t1-t0)); q=V(a).lerp(V(b),u); return TT(q+V((0,0,.012*k*sin(t*2.1+p))))@RZ(yaw0+(yaw1-yaw0)*u)@RX(4*k*sin(t*1.7+p))@RY(4*k*sin(t*1.9+p+1))
    return f
# ---------------------------------------------------------------- the slime
TB=(TX0+.02,TX1-.02,-TY,TY); ROOM=(-4.1,2.9,-4.1,2.9)
top=lambda *c,**k:dict(b=TB,z=TZ,res=.016,h=pool_(*c,**k))
LEFT1=top((-2.52,0,.20),(-2.38,-.16,.17),th=.010)                       # what is left of the first time
LEFT2=top((-2.48,0,.40),(-2.15,-.20,.40),(-2.2,.18,.30),(-1.85,-.2,.33),th=.011)
bump=lambda x0,w,t0,t1,k=1.:(lambda X,t:k*np.exp(-((X-x0)/w)**2)*S((t-t0)/(t1-t0)))
LEVEL=TZ+.045
deep=lambda l=LEVEL:dict(b=ROOM,z=0,res=.07,h=(lambda X,Y,t:l+.012*lumps(X,Y,t*2.2,.35)+.004*lumps(X,Y,t*3,1.3)))
def lumps(*a):
    from slime import lumps as L; return L(*a)
WET=dict(cry=.7,snot_=.75,hang=.05)
# ---------------------------------------------------------------- where the camera stands
WIDE=lambda s,k=.12,x=-1.45:C([(0,(x,-3.25,1.42)),(s,(x,-3.25+k,1.42))],(x,.3,1.13),29,(x,.2,1.1),9.)
SIDE=lambda x=-1.48:C((x,-3.05,1.30),(x,.1,1.20),29,(x,0,1.),9.)
MCU=lambda:C((-1.45,-.72,1.27),(-2.72,.0,1.19),40,'m',5.)
MAN=lambda:C((-1.75,-.45,1.33),(-.30,.0,1.20),36,'p',7.)
DUO=lambda:C((-2.15,-.72,1.46),(-.07,.28,1.35),33,'p',8.)
ZEB=lambda:C((-1.45,-.02,1.72),(.10,.70,1.69),40,'z',5.6)
ASS=lambda:C((-1.42,-.72,1.28),(-1.48,.85,1.10),34,'a',6.)
OVER=lambda:C((-2.60,-.34,1.14),(-1.55,.06,.90),29,OFF_,7.)          # along the table, from beside him
FRONT=lambda x=-2.05:C((x+.12,-1.42,1.10),(x,0,.90),31,(x,-.1,.9),8.)
SHOTS=[
 dict(id='S01',s=4.2,name='GOOD MORNING',size='wide shot',board=[1.,3.3],what='A boardroom. Business Meh, a giant hairless cat in a suit, is explaining something to nobody in particular, with his arms. His assistant has a lamp. "Good morning, Business Meh." "Business."',vo=[('a0',.45),('m1',2.65)],
  who=dict(m=M(hands=wavy((-1,1.9),(2.5,4.0)),look=at([(0,(-1.2,-.8,1.3)),(1.7,(-1.2,-.8,1.3)),(2.2,(-1.6,.8,1.25)),(4.5,(-1.6,.8,1.25))],.8)),a=A(look=at((-2.7,0,1.25),.8))),props=[LMP],cam=C([(0,(-1.60,-3.05,1.40)),(4.5,(-1.68,-2.75,1.38))],[(0,(-1.60,.3,1.12)),(4.5,(-1.70,.3,1.12))],30,(-1.6,.2,1.1),9.)),
 dict(id='S02',key=2.6,s=1.7,name='FOR SALE',size='insert',board=[1.],what='The lamp on the table. It has a price tag: FOR SALE.',who=dict(a=A()),props=[LMP],cam=C([(0,(-1.19,-.44,1.04)),(2.,(-1.20,-.34,1.03))],(-1.30,.34,1.00),36,(-1.27,.28,.98),5.6)),
 dict(id='S03',s=2.9,name='ANYBODY WITH A LAMP',size='medium shot',board=[1.8],what='The Zebra, in from the street. "You see anybody with a lamp?"',vo=[('z21',.95)],
  who=dict(z=Z(clip='07_01',time=lambda t:.05+min(t,.9),path=lambda t:(.95-.79*S(t/.95) if 0 else .16+.95*(1-min(1,t/.9))**1.6,.70,-90),look=at([(0,(-1.5,-1.2,1.5)),(1.2,(-2.,-.9,1.4)),(2.0,(-1.9,1.3,1.5)),(2.9,(-1.9,1.3,1.5))],.85),hands=hands(**{k:H([(0,(.20,.10,-.40)),(.8,(.20,.10,-.40)),(1.15,(.28,.30,-.10)),(2.5,(.29,.31,-.08))],dir=[(0,(0,.2,-1)),(.8,(0,.2,-1)),(1.15,(.5,1,.2)),(9,(.5,1,.2))],palm=[(0,(-1,0,0)),(.8,(-1,0,0)),(1.15,(-.2,0,1)),(9,(-.2,0,1))],grip=16) for k in 'LR'}))),chairs='mp',cam=ZEB()),
 dict(id='S04',key=2.6,s=2.95,name='IT IS FOR SALE',size='two-shot',board=[1.6],what='The lamp could not be easier to see. Nobody moves. "It\'s for sale."',vo=[('a1',1.15)],
  who=dict(m=M(look=at([(0,tuple(EYEZ)),(.5,tuple(EYEZ)),(.8,(-1.4,.36,1.05)),(1.9,(-1.4,.36,1.05)),(2.2,tuple(EYEZ)),(3.3,tuple(EYEZ))],.9),hands=wavy((2.0,2.9))),a=A(look=at(EYEZ,.75))),props=[LMP],cam=C((-1.42,-1.62,1.28),(-2.03,.42,1.10),31,'a',7.)),
 dict(id='S05',s=2.1,name='THAT IS MY LAMP',size='medium close-up',board=[1.],what='"That\'s my lamp."',vo=[('zl',.35)],
  who=dict(z=Z(look=at((-1.6,.36,1.15),.9),hands=hands(L=H((.20,.10,-.42),dir=(0,.2,-1),palm=(-1,0,0),grip=20),R=H([(0,(.20,.10,-.40)),(.35,(.10,.42,-.12)),(2.1,(.10,.42,-.13))],dir=[(0,(0,.2,-1)),(.35,(.05,1,-.25)),(9,(.05,1,-.25))],palm=(-1,0,0),grip=[(0,20),(.35,58)])))),cam=ZEB()),
 dict(id='S06',key=2.6,s=2.3,name='THEN MAKE AN OFFER',size='medium close-up',board=[1.2],what='"Then make an offer."',vo=[('a2',.35)],who=dict(a=A(look=at(EYEZ,.75))),props=[LMP],cam=ASS()),
 dict(id='S07',s=3.1,name='BUSINESS IS GOOD',size='medium shot',board=[.4,1.6],what='The Zebra steps aside, and Gold Suit Man rolls in on the best chair. "BUSINESS IS GOOD!"',vo=[('p1',1.0)],chairs='m',
  who=dict(p=B(own=1,path=lambda t:(-.24+2.2*(1-S(t/.85)),.0,-90-25*(1-S(t/1.0))),hands=wavy((.75,2.5),big=.8,p=.6)),z=Z(at=(.30,.80),look=at((-.2,.0,1.3),.8))),cam=C((-2.05,-.60,1.45),(-.10,.28,1.38),31,'p',8.)),
 dict(id='S08',s=2.9,name='THE NEGOTIATOR',size='insert',board=[1.5],what='He puts down a name plate: NEGOTIATOR, for the Zebra. "The Zebra has a negotiator."',vo=[('a3',.55)],
  who=dict(p=B(hands=hands(L=H((.20,.30,-.27),grip=10),R=H([(0,(.02,.44,-.06)),(.22,(.02,.44,-.19)),(.55,(.02,.44,-.19)),(.95,(.20,.30,-.27))],dir=[(0,(-.2,1,-.4)),(.55,(-.2,1,-.4)),(.95,(0,1,.1))],grip=30)))),props=[('negotiator',lambda t,R:TT(-.80,.0,TZ+.12*(1-min(1,max(0,t/.22)))**1.5)@RZ(-90),{})],cam=C([(0,(-1.42,-.10,.98)),(2.9,(-1.34,-.09,.97))],(-.72,0,.87),40,(-.82,0,.84),6.3)),
 dict(id='S09',s=3.4,name='THE TWO SIDES',size='side view',board=[.8,2.6],what='The two sides open. "Business." "Business is good."',vo=[('m6',.3),('p3',1.75)],
  who=dict(m=M(hands=wavy((.15,1.3))),p=B(hands=wavy((1.6,3.1),p=.6)),a=A(look=lambda t:(EYEM if t<1.5 else EYEP,.8)),z=Z()),props=[LMP,('negotiator',still(-.80,0,TZ,-90),{})],cam=SIDE()),
 dict(id='S10',s=3.4,name='AN OFFER ON THE TABLE',size='along the table',board=[.4,2.0],what='An offer slides down the table and stops one foot in front of him: $20. "There is an offer on the table."',vo=[('a4',1.15)],
  who=dict(z=Z(),p=B(lean=[(0,(16,0)),(.7,(16,0)),(1.3,(2,0)),(9,(2,0))],hands=hands(L=DESK['L'],R=H([(0,(.05,.50,-.20)),(.3,(.05,.54,-.20)),(1.,(.20,.30,-.27))],grip=14)))),props=[('offer',(lambda q:lambda t,R:TT(q(t),0,TZ)@RZ(-86))(slide(-.95,OX+.12,.05,1.0)),{}),('negotiator',still(-.80,.20,TZ,-90),{})],cam=OVER()),
 dict(id='S11',s=2.0,name='OOH',size='medium close-up',board=[1.],what='He is delighted. "Ooh!" His arms go up.',vo=[('m2o',.45)],
  who=dict(m=M(look=at((OX,0,.85),.9),lean=[(0,(3,0)),(.35,(3,0)),(.7,(10,0)),(9,(11,0))],hands=wavy((.3,1.7),big=.5,sp=1.3),face=dict(perk=[(0,.5),(.3,.5),(.5,1.3)],shock=[(.3,0),(.5,.9),(2,.7)],smile=[(.4,0),(.9,.8)]))),props=[('offer',still(*OFF_,-40),{})],cam=MCU()),
 dict(id='S12',s=4.2,name='ONE FOOT',size='side view',board=[1.7,3.0],what='DISTANCE TO OFFER: 1 FOOT. One arm comes up by about an inch, hangs there and gives up. "Aaah... it\'s so FAR!"',vo=[('m3',1.55)],
  who=dict(m=M(look=at((OX,0,.86)),lean=[(0,(8,0)),(.9,(8,0)),(1.6,(13,0)),(2.6,(15,0)),(3.9,(4,0))],hands=hands(L=DESK['L'],R=H([(0,(.20,.27,-.27)),(.8,(.20,.27,-.27)),(1.5,(.15,.23,.05)),(2.8,(.15,.24,.03)),(3.4,(.18,.30,-.28)),(5.2,(.18,.30,-.28))],dir=[(0,(0,1,.1)),(.8,(0,1,.1)),(1.5,(0,1,-.35)),(2.8,(0,1,-.55)),(3.4,(0,1,0))],grip=[(0,12),(1.5,2),(2.8,2),(3.4,16)],pole=(.5,-.3,-.9))),face=dict(perk=[(0,1),(1.,1),(1.7,0)],flat=[(1.,0),(1.7,.45)],sad=[(1.1,0),(1.7,1)],frown=[(1.3,0),(2.,1)],eyes_down=.4)))
  ,props=[('offer',still(*OFF_,OYAW),{})],weep=dict(cry=[(2.8,.12),(4.7,.4)]),cam=C((-2.24,-1.62,1.12),(-2.36,0,1.03),37,(-2.3,-.1,1.),9.)),
 dict(id='S13',s=2.6,name='HIS EYES',size='extreme close-up',board=[2.],what='His enormous crusty eyes fill up. His lip goes.',
  who=dict(m=M(lean=4.,look=at((-1.7,-.05,1.20),.9),blinks=[.8],face=dict(sad=1.,flat=1.,frown=[(0,.6),(1.5,1.1)],eyes_down=[(0,.5),(.7,.5),(1.1,0)],shock=[(1.,0),(1.6,.25)],mm=[(0,0),(2.6,0)]))),weep=dict(cry=[(0,.2),(.5,.3),(2.5,1.15)],snot_=[(1.0,0),(2.5,.9)],hang=[(1.1,.02),(2.6,.06)]),cam=C([(0,(-1.88,-.10,1.24)),(2.6,(-2.02,-.05,1.255))],[(0,(-2.63,0,1.235)),(2.6,(-2.63,0,1.225))],[(0,62),(2.6,64)],'m',8.)),
 dict(id='S14',s=5.3,name='HE CRIES',size='medium close-up',board=[2.,4.6],what='He sobs. Snot reaches the table in strings, a booger bubble grows as big as his head and bursts, and the slime starts to spread, past the offer.',vo=[('m5a',.05)],
  who=dict(m=M(lean=sob(.2,5.6,5.,3.6,[(0,(4)),(2.,8),(4,15),(5.6,20)]) if 0 else (lambda t:(4+3*t+5*abs(sin(t*3.6*pi/2)),1.5*sin(t*3.1))),look=at([(0,(-1.5,0,1.35)),(3.4,(-1.4,0,1.25)),(5.6,(-1.8,0,1.0))],.8),hands=wavy((.0,2.3),(4.3,4.9),big=.7,sp=1.1),blinks=[],face=dict(SAD,blink=[(0,.6),(2.6,.7),(3.1,0),(3.9,0),(4.2,.8)],shock=[(2.9,0),(3.3,.9),(3.8,.9),(4.1,0)],gape=[(0,.25),(.5,.40),(2.5,.40),(3.0,0),(4.0,0),(4.3,.5)])))
  ,props=[('offer',still(*OFF_,OYAW),{})],sheets=[top((-2.55,0,[(.3,0),(5.6,.40)]),(-2.48,-.10,[(1.,0),(5.6,.38)]),(-2.44,.12,[(1.6,0),(5.6,.36)]),(-2.25,-.05,[(3.6,0),(5.6,.30)]),th=.013)],cam=C([(0,(-1.05,-.62,1.20)),(5.6,(-1.16,-.58,1.16))],[(0,(-2.52,.0,1.07)),(5.6,(-2.46,.0,1.02))],35,'m',7.),weep=dict(cry=1.25,snot_=[(0,.9),(.8,1.)],hang=[(0,.06),(1.2,.22),(5.6,.34)],bubble=[dict(r=[(1.7,0),(2.2,.03),(2.7,.07),(3.1,.10),(3.6,.155),(3.9,.165)],pop=3.9,side=1)])),
 dict(id='S15',s=4.8,name='OFF THE TABLE',size='table level',board=[1.2,2.5,3.4],what='The slime picks up the offer, carries it to the edge and pours it over. "The offer is off the table."',vo=[('a5',2.75)],
  who=dict(m=M(lean=lambda t:(20+5*abs(sin(t*3.6*pi/2)),1.5*sin(t*3)),look=at((-2.0,0,.95),.8),blinks=[],face=dict(SAD,gape=.45,blink=.6))),props=[('offer',wash(OX,0,.45,2.25,OYAW,46,.10),{})],sheets=[top((-2.50,0,.42),(-2.44,-.10,.40),(-2.20,-.05,[(-2,.10),(0,.30),(2,.42),(5,.44)]),(-2.12,-.32,[(.5,0),(1.8,.34),(5,.38)]),th=.015)],curtain=[bump(-2.10,.20,1.35,2.3)],weep=dict(cry=1.25,snot_=1.,hang=.32),cam=C([(0,(-1.84,-1.62,1.10)),(5,(-1.86,-1.72,1.06))],[(0,(-2.18,-.05,.99)),(1.4,(-2.18,-.05,.99)),(2.5,(-2.16,-.10,.88)),(5,(-2.16,-.10,.88))],30,(-2.12,-.25,.85),9.)),
 dict(id='S16',s=3.3,name='A HARD BARGAINER',size='two-shot',board=[.9,2.4],what='The other side has never seen anyone bargain this hard. They look at each other. "Business... is good."',vo=[('p4',.95)],
  who=dict(p=B(look=lambda t:(EYEM.lerp(EYEZ+V((-.1,-.1,0)),win(t,.45,1.1,.3,.35)),.85),face=dict(grin=[(0,.95),(.3,.4),(.9,.4),(1.3,.95)]),hands=hands(L=DESK['L'],R=H([(0,(.20,.30,-.27)),(2.1,(.20,.30,-.27)),(2.6,(.10,.18,-.34)),(3.3,(.10,.18,-.36))],grip=20))),z=Z(look=lambda t:(EYEM.lerp(EYEP,win(t,.6,2.6)),.85),lean=[(0,(2,0)),(.6,(2,0)),(1.2,(14,8)),(2.3,(14,8)),(2.9,(3,0))])),props=[('negotiator',still(-.80,0,TZ,-90),{})],cam=DUO()),
 dict(id='S17',s=3.05,name='MONEY ON THE TABLE',size='front view',board=[.3,1.8],what='A gold case full of money slides in and stops in the same place. "There is money on the table."',vo=[('a6',1.0)],
  who=dict(m=M(look=at((CX,0,.9),.85),face=dict(perk=[(0,.2),(.6,1.2)],shock=[(.5,0),(.7,.7)],sad=[(0,.7),(.7,.1)])),a=A(look=at((CX,0,.9),.7))),props=[LMP,('case',(lambda q:lambda t,R:TT(q(t),0,TZ+.004))(slide(-.2,CX,.0,.75)),{})],sheets=[LEFT1],curtain=[lambda X,t:.5*np.exp(-((X+2.10)/.16)**2)],weep=WET,cam=C((-2.0,-1.62,1.28),(-1.99,.18,.98),32,(CX,0,.9),8.)),
 dict(id='S18',s=3.75,name='ARMS',size='medium close-up',board=[1.2,3.0],what='His arms go everywhere except towards the money. "And I have ARMS... but I don\'t WANNA!"',vo=[('m9',.35)],
  who=dict(m=M(look=at([(0,(-1.3,-.6,1.3)),(2.2,(-1.3,-.6,1.3)),(2.7,(CX,0,.9)),(4,(CX,0,.9))],.85),lean=[(0,(3,0)),(1,(0,6)),(1.7,(0,-6)),(2.4,(8,0)),(4,(12,0))],hands=hands(**{k:(lambda q:H(lambda t,q=q:V((.20,.30,-.27)).lerp(V((.36+.08*sin(t*8+q),.24+.06*sin(t*6+q),.14+.16*sin(t*10+q))),win(t,.3,2.0,.25,.5)),dir=lambda t,q=q:V((0,1,.1)).lerp(V((.4+.4*sin(t*8+q),.3,1.)),win(t,.3,2.0,.25,.5)),palm=lambda t:V((0,0,-1)).lerp(V((0,1,.1)),win(t,.3,2.,.25,.5)),grip=8))(0 if k=='L' else 2.2) for k in 'LR'}),face=dict(sad=[(0,.4),(1.9,.4),(2.4,1.)],flat=[(1.9,0),(2.4,1)],frown=[(1.9,0),(2.5,1.)],shock=[(0,.3),(2,.3),(2.4,0)]))),props=[('case',still(CX,0,TZ+.004),{})],sheets=[LEFT1],weep=dict(cry=[(0,.7),(2,.8),(3.4,1.25)],snot_=1.,hang=[(0,.05),(4,.16)]),cam=C((-1.62,-1.02,1.32),(-2.70,.0,1.17),40,'m',6.)),
 dict(id='S19',s=4.8,name='THE MONEY GOES',size='front view',board=[1.2,2.8,4.],what='More comes out than last time. It runs over the edge like a waterfall and takes the money with it, case and all.',vo=[('m5b',.0)],
  who=dict(m=M(lean=lambda t:(12+7*abs(sin(t*4.2*pi/2)),2*sin(t*3)),look=at((-1.9,-.1,1.25),.8),blinks=[],hands=wavy((-1,9),big=.9,sp=1.15),face=dict(SAD,gape=.75,blink=.55)),a=A(look=at((-2.0,-.2,.8),.8),lean=[(0,(3,0)),(.8,(3,0)),(1.4,(-8,0))],hands=hands(**{k:H([(0,(.225,.45,-.13) if k=='L' else (-.10,.42,-.13)),(.9,(.225,.45,-.13) if k=='L' else (-.10,.42,-.13)),(1.6,(.075,.20,.47))],dir=[(0,(-.1,1,.15)),(.9,(-.1,1,.15)),(1.6,(-.25,.15,1))],palm=(-1,-.1,0),grip=26,pole=(.9,.2,-.4)) for k in 'LR'}),face=dict(shock=.7,gape=.2)))
  ,props=[('lamp',lambda t,R:TT(LAMP).lerp(aloft(t,R),S((t-.95)/.25)),{}),('case',wash(CX,0,.9,3.0,0,-20,.02,vy=-.5,spin=60),{}),*[('wad',wash(CX+x,y,a,b,w,120,x*.3,lift=.02,vy=-.6,spin=320,z=.0),dict(on=a)) for x,y,a,b,w in((-.10,-.22,.7,1.5,20),(.06,-.24,.8,1.75,70),(.16,-.20,1.0,2.0,130),(-.16,-.10,1.1,2.25,10),(.22,-.05,1.3,2.5,50),(-.04,-.20,1.7,2.75,95),(.12,-.22,2.0,3.2,40),(-.12,-.18,2.4,3.6,15))]]
  ,sheets=[top((-2.48,0,.46),(-2.2,-.15,[(-1,.30),(2,.48)]),(-1.9,-.25,[(0,0),(1.8,.44)]),(-1.95,.15,[(.3,0),(2.5,.44)]),(-1.5,-.2,[(1.,0),(3,.36)]),th=.018)],curtain=[lambda X,t:np.exp(-((X+2.0)/(.24+.22*S((t-1)/2)))**4)*S((t-.35)/.9)],weep=dict(cry=1.25,snot_=1.,hang=.32,jet=[(1.0,0),(1.5,.35),(4.8,.45)],jetv=(1.7,.5)),cam=C([(0,(-1.86,-1.92,1.12)),(4.8,(-1.86,-2.02,1.08))],[(0,(-2.02,0,1.00)),(4.8,(-2.0,0,.93))],30,(-2.05,-.3,1.),9.)),
 dict(id='S20',key=4.,s=2.7,name='THE MONEY IS OFF',size='medium close-up',board=[1.2],what='His assistant is wearing some of it. The lamp is fine. "The money is off the table."',vo=[('a7',.5)],
  who=dict(a=A(hands=UP(),look=at((-1.6,-1.6,1.24),.9),face=dict(smile=.05),blinks=[.25,2.3])),goo=dict(a=.42),gobs=dict(a=[((.040,.004,.098),.022,1),((-.045,.012,.035),.017,2),((-.03,.03,.165),.045,4)]),props=[LUP],sheets=[LEFT2],cam=C((-1.46,-.62,1.27),(-1.60,.85,1.30),34,'a',6.)),
 dict(id='S21',s=2.2,name='ONE THING LEFT',size='two-shot',board=[1.3],what='Gold Suit Man looks at the Zebra. The Zebra knows what this means.',
  who=dict(p=B(look=lambda t:(EYEM.lerp(EYEZ,S((t-.35)/.3)),.9),face=dict(grin=[(0,.3),(.8,.3),(1.2,.95)]),lean=2.),z=Z(look=lambda t:(EYEM.lerp(EYEP,S((t-.7)/.3)).lerp(V((-.2,.3,.6)),S((t-1.5)/.4)),.85),blinks=[1.0,1.35],face=dict(sad=[(1.2,0),(1.8,.9)],lid=[(1.2,0),(1.8,.4)]))),props=[('negotiator',still(-.80,0,TZ,-90),{})],cam=DUO()),
 dict(id='S22',s=3.6,name='A HOUSE ON THE TABLE',size='front view',board=[.3,2.0],what='The Zebra\'s house lands on the table, lights on. "There is a house on the table."',vo=[('a9',1.05)],
  who=dict(m=M(look=at((HX,0,1.0),.85),face=dict(perk=[(0,.2),(.5,1.3)],shock=[(.4,0),(.6,1.)],sad=[(0,.7),(.6,.1)]),lean=[(0,(4,0)),(.4,(4,0)),(.55,(-3,0)),(1.2,(3,0))]),a=A(hands=UP(),look=at((HX,0,1.0),.6))),goo=dict(a=.42),props=[LUP,('house',drop_(HX,-.06,0,.0,.75,.006),{})],sheets=[LEFT2],weep=WET,cam=C((-1.62,-2.15,1.32),(-1.98,.1,1.10),31,(HX,-.2,1.),9.,shake=[(0,0),(.38,0),(.42,.016),(.75,0)])),
 dict(id='S23',s=2.1,name='THAT IS MY HOUSE',size='medium close-up',board=[1.],what='"That\'s my house."',vo=[('z4',.4)],who=dict(z=Z(look=at((HX,0,1.0),.9),face=dict(sad=.9,lid=.2))),cam=ZEB()),
 dict(id='S24',s=2.8,name='ANOTHER ZIP CODE',size='crash zoom',board=[.4,1.6],what='DISTANCE TO HOUSE: 1 FOOT, 4 INCHES. "It\'s in another ZIP CODE!"',vo=[('m12',.62)],
  who=dict(m=M(look=at((HX,0,1.05),.85),lean=[(0,(4,0)),(.5,(4,0)),(.7,(-4,0))],hands=wavy((.6,2.6),big=1.1,sp=1.3),blinks=[],face=dict(shock=[(0,.4),(.4,.5),(.6,1.4)],flat=[(.4,0),(.6,1)],sad=[(1.4,0),(2.,1)],frown=[(1.5,0),(2.1,1)]))),props=[('house',still(HX,-.06,TZ+.006),{})],sheets=[LEFT2],weep=dict(cry=[(0,.7),(1.4,.9),(2.8,1.25)],snot_=1.,hang=.05),cam=C((-1.25,-1.30,1.36),[(0,(-2.25,.0,1.06)),(.38,(-2.25,0,1.06)),(.64,(-2.70,0,1.22)),(2.8,(-2.70,0,1.22))],[(0,29),(.38,29),(.64,58),(2.8,62)],'m',8.)),
 dict(id='S25',s=2.8,name='EVERYTHING COMES OUT',size='medium shot',board=[.9,2.4],what='Then it all comes out at once, from both eyes and both nostrils.',vo=[('m5a',.1)],
  who=dict(m=M(look=lambda t:(V((-1.4,0,1.2+.35*S((t-.3)/.5))),.8),lean=[(0,(8,0)),(.3,(10,0)),(.7,(-12,0)),(3.2,(-8,0))],hands=hands(**{k:H([(0,(.30,.26,.0)),(.3,(.30,.26,.0)),(.7,(.36,.22,.16)),(3.2,(.38,.2,.18))],dir=(.5,.3,1),palm=(0,.8,-.5),grip=6) for k in 'LR'}),blinks=[],face=dict(SAD,gape=[(0,.3),(.3,.3),(.7,1.1)],blink=[(0,0),(.4,.3)],shock=[(.2,0),(.6,.7)]))),props=[('house',wash(HX,-.06,1.3,4.6,0,14,.10,lift=.03,z=.006),{})],sheets=[top((-2.4,0,.55),(-1.9,.25,[(.6,0),(3.2,.75)]),(-1.8,-.25,[(.6,0),(3.2,.75)]),(-1.3,.05,[(.9,0),(3.2,.9)]),th=.022)],curtain=[lambda X,t:np.exp(-((X+1.9)/(.4+.5*S((t-.5)/2)))**4)*S((t-.6)/.8)],cam=C([(0,(-1.10,-1.30,1.36)),(.4,(-1.10,-1.30,1.36)),(.9,(-.85,-1.72,1.42)),(3.2,(-.80,-1.80,1.42))],[(0,(-2.5,.02,1.18)),(.4,(-2.5,.02,1.18)),(.9,(-2.15,.05,1.16)),(3.2,(-2.1,.05,1.14))],31,'m',8.,shake=[(.3,0),(.7,.008),(3.2,.012)]),weep=dict(cry=1.2,snot_=1.,hang=.15,jet=[(.35,0),(.7,1.)],jetv=(3.4,1.))),
 dict(id='S26',s=3.6,name='THE FLOOD',size='wide shot',board=[1.2,2.6,3.4],what='The slime takes the room. Everybody slides away in their chairs, and the house goes over the edge. "Business is good!"',vo=[('p2',1.75)],chairs='m',
  who=dict(m=M(look=at((-1.4,0,1.5),.8),lean=lambda t:(-8+4*abs(sin(t*4*pi/2)),1.5*sin(t*3)),hands=hands(**{k:H((.38,.2,.18),dir=(.5,.3,1),palm=(0,.8,-.5),grip=6) for k in 'LR'}),blinks=[],face=dict(SAD,gape=1.05,blink=.3,shock=.6)),
   p=B(own=1,path=lambda t:(-.24+.62*max(0,t-1.1)**1.2,-.22*max(0,t-1.1),-90+62*max(0,t-1.1)),hands=wavy((.8,9),big=1.2,sp=1.3),float=lambda t:(0,0,.10*S((t-.8)/2)+.02*sin(t*4))),
   a=A(own=1,path=lambda t:(-1.60+.52*max(0,t-.8)**1.2,.95+.05*t,-28*max(0,t-.8)),hands=UP(),face=dict(gape=.6,shock=1.),float=lambda t:(0,0,.10*S((t-.5)/2)+.02*sin(t*4+1))),
   z=Z(path=lambda t:(.16+.50*max(0,t-1.4)**1.2,.85+.1*t,-90-40*max(0,t-1.4)),hands=hands(**FLAIL(2)),face=dict(shock=1.,gape=.8))),goo=dict(a=.45,p=[(.8,0),(2.,.40)],z=[(1.2,0),(2.4,.20)]),props=[LUP,('house',wash(HX+.02,-.18,-1.,1.55,8,30,.0,lift=.03,vy=-.45,spin=30,z=.006),{})]
  ,sheets=[dict(b=TB,z=TZ,res=.026,h=lambda X,Y,t:.022*(1+.35*lumps(X,Y,t*3,.5))),dict(b=ROOM,z=0,res=.07,h=flood([(0,.04),(4.6,.42)]))],curtain=[lambda X,t:np.ones_like(X)*.95],cam=C([(0,(-1.15,-3.4,1.5)),(4.4,(-.75,-3.4,1.5))],[(0,(-1.15,.3,1.10)),(4.4,(-.75,.3,1.10))],25,(-1.,.2,1.1),9.),weep=dict(cry=1.2,snot_=1.,hang=.2,jet=1.,jetv=(3.4,1.),floor=.2)),
 dict(id='S27',s=3.6,name='BACK ON THE TABLE',size='at the surface',board=[.8,2.8],what='Silence. The slime is up to the table now. And here comes the offer. "The offer is back on the table."',vo=[('a8',1.35)],
  who=dict(m=M(look=lambda t:(sail((-1.45,-1.35,LEVEL),(-2.30,-.05,LEVEL),.0,3.6,-10,22)(t).translation,.85),lean=[(0,(2,0)),(9,(2,0))],blinks=[.5,2.2],face=dict(SAD,sad=[(0,1),(2.,1),(2.8,.4)],perk=[(1.6,0),(2.4,1.)],gape=.12))),props=[('offer',sail((-1.45,-1.35,LEVEL-.02),(-2.30,-.05,LEVEL-.02),.0,3.7,-14,24),{}),('negotiator',adrift(-.95,-.35,LEVEL-.015,-30,1.,.06,.02,turn=9),{})],sheets=[deep()],weep=dict(cry=.9,snot_=.9,hang=.05),cam=C([(0,(-1.50,-2.25,1.12)),(3.9,(-1.68,-2.02,1.10))],[(0,(-1.65,-.4,.96)),(3.9,(-2.15,-.2,1.00))],33,[(0,(-1.45,-1.3,.9)),(3.7,(-2.3,-.1,.95))],8.)),
 dict(id='S28',s=3.6,name='LIKE A SHIP',size='at the surface',board=[1.,3.],what='Then the money. Then the house, like a ship coming in.',
  who=dict(m=M(look=lambda t:(V((-1.7+.0*t,-.6+.12*t,.98)),.85),hands=hands(L=H((.20,.32,-.13),grip=10),R=H((.20,.32,-.13),grip=10)),face=dict(perk=1.2,shock=[(0,.3),(1.2,1.)],sad=.3)),p=B(own=1,path=lambda t:(.35+.10*t,1.25,-70+14*t),float=lambda t:(0,0,.36+.02*sin(t*2)),hands=hands(**DESK),face=dict(grin=.5),look=at((-1.5,-.3,1.1),.6))),goo=dict(p=.42),props=[('offer',adrift(-2.33,-.02,LEVEL-.02,22,.3),{}),('house',sail((-.75,-1.15,LEVEL-.07),(-1.72,-.18,LEVEL-.07),-.4,4.3,34,6,.5,.6),{}),('raft',sail((-1.55,-1.0,LEVEL-.012),(-2.18,.24,LEVEL-.012),-.8,3.3,0,70,1.),{}),('raft2',sail((-1.95,-1.25,LEVEL-.012),(-2.20,-.26,LEVEL-.012),-.6,3.,30,90,2.),{})],sheets=[deep()],weep=dict(cry=.6,snot_=.8,hang=.04),cam=C([(0,(-1.25,-2.55,1.18)),(4,(-1.55,-2.35,1.16))],[(0,(-1.35,-.3,1.02)),(4,(-1.85,-.1,1.05))],32,[(0,(-.9,-1.1,1.)),(4,(-1.75,-.25,1.))],9.)),
 dict(id='S29',s=3.0,name='DIRECTLY IN HIS HANDS',size='medium close-up',board=[.4,2.],what='It all bumps into his paws. The crying stops, as if switched off. "Business."',vo=[('m1',1.35)],
  who=dict(m=M(look=at([(0,(-2.0,-.05,1.)),(.9,(-2.0,-.05,1.)),(1.3,(-1.2,-.5,1.3)),(3,(-1.2,-.5,1.3))],.9),lean=[(0,(9,0)),(.55,(9,0)),(.9,(-1,0))],hands=hands(L=H([(0,(.24,.30,-.12)),(.5,(.24,.30,-.12)),(.8,(.13,.40,-.09)),(3,(.13,.40,-.09))],dir=(-.4,1,.1),palm=(-1,0,-.3),grip=14),R=H([(0,(.24,.30,-.12)),(.5,(.24,.30,-.12)),(.8,(.16,.38,-.09)),(3,(.16,.38,-.09))],dir=(-.4,1,.1),palm=(-1,0,-.3),grip=14)),blinks=[.62,2.6],face=dict(sad=[(0,.6),(.5,.6),(.7,.05)],perk=[(0,.8),(.8,.8)],angry=[(.6,0),(.9,.3)],smile=[(2.0,0),(2.5,.6)],gape=[(0,.3),(.5,.3),(.62,0)]))),props=[('offer',adrift(-2.30,-.34,LEVEL-.02,42,.3),{}),('house',lambda t,R:TT(-1.76-.10*S(t/.5)+.012*sin(t*9)*math.exp(-t*2)*(t>.5),.08,LEVEL-.07+.006*sin(t*2))@RZ(-28+2*sin(t*1.2)),{}),('raft',adrift(-2.10,-.42,LEVEL-.012,70,1.),{})],sheets=[deep()],weep=dict(cry=[(0,.8),(.6,.4)],snot_=[(0,.9),(.6,.9),(1.,.5)],hang=[(0,.06),(.9,.02)]),cam=C((-1.42,-1.42,1.34),(-2.42,-.02,1.12),36,'m',8.)),
 dict(id='S30',s=3.1,name='THANK GOODNESS',size='two-shot',board=[1.6],what='The deal is done. The assistant floats over with the lamp. "Oh, thank goodness."',vo=[('z14',1.05)],chairs='',
  who=dict(z=P(-.10,.40,-62,.6,z=.0,look=lambda t:(V((-.55,.10,1.22)),.8),hands=hands(**{k:H([(0,(.20,.30,-.20)),(.3,(.20,.30,-.20)),(.8,(0.1, 0.42, -0.32)),(1.1,(0.085, 0.38, -0.34)),(1.6,(0.085, 0.29, -0.35))],dir=(-.3,1,.2),palm=(-1,0,0),grip=26) for k in 'LR'}),face=dict(smile=[(.8,0),(1.3,.9)],sad=[(0,.5),(1.,0)])),a=A(own=1,path=lambda t:(-1.05-.10*max(0,t-1.),-.10,62-12*max(0,t-1)),float=lambda t:(0,0,.36+.015*sin(t*2)),look=lambda t:(V((-.2,.35,1.55)),.7),hands=hands(**{k:H([(0,(.075,.36,.05)),(.5,(.075,.44,.04)),(.9,(.075,.44,.04)),(1.4,(.20,.30,-.10))],dir=(-.3,1,.2),palm=(-1,0,0),grip=26) for k in 'LR'}))),goo=dict(a=.45,z=.20),props=[('sold',lambda t,R:(lambda p,q:TT(p.lerp(q,S((t-.85)/.2))+V((0,0,-.12)))@RZ(-30))((R.A['a'].grip('Left',t).translation+R.A['a'].grip('Right',t).translation)/2,(R.A['z'].grip('Left',t).translation+R.A['z'].grip('Right',t).translation)/2),{})],sheets=[deep()],cam=C((-1.02,-2.0,1.55),(-.55,.15,1.44),33,'z',7.)),
 dict(id='S31',s=3.7,name='NEGOTIATING',size='medium shot',board=[1.6,3.4],what='He explains it to everybody, with his arms. "And THAT... is called negotiating."',vo=[('m10',.45)],
  who=dict(m=M(look=at((-1.2,-1.1,1.32),.92),lean=[(0,(-2,-20)),(4,(0,-22))],hands=wavy((.35,3.0),big=1.0,sp=.85,base=(.22,.32,-.10)),blinks=[.2,3.3],face=dict(perk=.9,angry=.3,smile=[(3.0,0),(3.5,.8)]))),props=[('offer',adrift(-2.30,-.36,LEVEL-.02,42,.3),{}),('house',adrift(-1.98,.22,LEVEL-.07,-24,.5,k=.4),{}),('raft',adrift(-2.05,-.40,LEVEL-.012,70,1.),{}),('raft2',adrift(-2.62,-.46,LEVEL-.012,20,2.),{})],sheets=[deep()],weep=dict(cry=.3,snot_=.45,hang=.02),cam=C([(0,(-1.40,-1.50,1.34)),(4,(-1.52,-1.36,1.34))],(-2.50,.0,1.14),34,'m',8.)),
 dict(id='S32',plot=False,s=4.3,name='HOME',size='medium shot',board=[1.6,3.8],set='lot',what='The Zebra comes home with his lamp. He is very happy. He puts out a hand for the front door.',
  who=dict(z=P(0,0,0,.6,clip='07_01',time=lambda t:.05+min(t,2.75),path=lambda t:(0,-.75+3.05*(min(t,2.75)/2.75) if t<2.75 else 2.30,180),look=lambda t:(V((-.05,4.6,1.5)),.7),lean=[(0,(1,0)),(9,(1,0))],hands=hands(L=H((.10,.27,-.12),dir=(-.8,.5,.1),palm=(-.2,-1,0),grip=40),R=H([(0,(.20,.10,-.40)),(2.7,(.20,.10,-.40)),(3.15,(.16,.54,-.05)),(3.45,(.16,.56,-.05)),(3.62,(.16,.52,-.11)),(3.80,(.12,.57,-.01)),(3.98,(.20,.55,-.09)),(4.3,(.16,.56,-.05))],dir=[(0,(0,.2,-1)),(2.7,(0,.2,-1)),(3.2,(0,1,0)),(9,(0,1,0))],palm=(-1,0,-.2),grip=[(0,20),(3.2,20),(3.5,58)])),face=dict(smile=[(0,.8),(3.6,.8),(4.0,0)]))),props=[('sold',lambda t,R:(lambda a:TT(a.chest(t)[0]+V((.02,.30,-.30)))@RZ(180-20))(R.A['z']),{})],keyat=(0,1.5,1.5),cam=C([(0,(1.35,3.6,1.50)),(2.75,(2.02,3.02,1.66)),(4.3,(2.02,2.92,1.66))],[(0,(0,-.2,1.32)),(2.75,(-.02,2.50,1.52)),(4.3,(-.02,2.55,1.53))],31,'z',6.3)),
 dict(id='S33',s=2.5,name='A BARE RECTANGLE',size='wide shot',board=[1.6],set='lot',what='The path, the letter box, the front steps, the doormat, and a bare rectangle.',
  who=dict(z=P(0,2.30,180,.6,look=at([(0,(0,5,1.3)),(.7,(0,5,1.3)),(1.1,(2.5,5,1.2)),(1.5,(2.5,5,1.2)),(2.0,(-2.5,5,1.2))],.8),hands=hands(L=H((.10,.27,-.12),dir=(-.8,.5,.1),palm=(-.2,-1,0),grip=40),R=H([(0,(.14,.48,-.16)),(.5,(.14,.48,-.16)),(1.,(.20,.10,-.40)),(9,(.20,.10,-.40))],dir=[(0,(0,1,0)),(.5,(0,1,0)),(1.,(0,.2,-1))],palm=(-1,0,-.2),grip=20)))),props=[('sold',lambda t,R:(lambda a:TT(a.chest(t)[0]+V((.02,.30,-.30)))@RZ(160))(R.A['z']),{})],keyat=(0,2.3,1.3),key=.5,cam=C([(0,(1.9,-4.3,2.35)),(2.5,(1.8,-4.0,2.3))],(.15,3.6,1.0),29,(0,2.3,1.),11.)),
 dict(id='S34',s=3.3,name='WHERE IS MY HOUSE',size='medium shot',board=[1.2],set='lot',what='He turns to us, with his lamp. "Where\'s my house?"',vo=[('zh',1.05)],
  who=dict(z=P(-.25,2.45,8,.6,path=lambda t:(-.25,2.45,8+70*(1-S((t+.1)/.7))),look=at([(0,(2.5,5,1.4)),(.3,(.2,-1.2,1.8))],.85),hands=hands(L=H((.10,.27,-.25),dir=(-.8,.5,.1),palm=(-.2,-1,0),grip=40),R=H((.10,.29,-.35),dir=(-.8,.5,.1),palm=(-.2,-.4,1),grip=30)))),props=[('sold',lambda t,R:(lambda a:TT(a.chest(t)[0]+(a.world(t).to_3x3()@V((0,-.30,-.43))))@RZ(math.degrees(a.world(t).to_euler().z)))(R.A['z']),{})],keyat=(0,2.4,1.5),key=.7,cam=C([(0,(.42,.05,1.86)),(3.6,(.40,.20,1.85))],(.16,3.0,1.52),30,'z',9.)),
]
for _s in SHOTS: _s.setdefault('vo',[])
START={};_t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=_s['s']
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
