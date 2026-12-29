"""Chapter 12 has no film. Every panel of panels.py brings its own scene and adds it to SHOTS; here are the people and how they stand. poses.py holds the hands and looks of Rug Court.
s Shrimp Detective, J Judge Berber, P the prosecutor, D Dennis, W Eye Witness, k j the officers, m Melikoi. Shrimp Detective is on the left of every encounter: the benches he shoots are on the window side, the judge is seen from the jury's side."""
from poses import H,hands,seq,looks,at_,mix,gav
import math
from mathutils import Vector as V
from motion import smooth
SHOTS=[]; sin,cos,pi=math.sin,math.cos,math.pi
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5,0),face={},blinks=[]); d.update(k); return d
f=lambda **k:{a.replace('_',''):[[0,b]] for a,b in k.items()}      # a face that stays: f(frown=.5,gape=.3)
JP=(0,4.35); JF=(0,4.2,2.0); HP=(.25,1.05)      # the judge, his face, where Shrimp Detective stands before him
PEW={1:(-2.05,-2.55),2:(-2.05,-3.45),3:(-2.05,-4.35),4:(2.05,-2.55),5:(2.05,-3.45)}
def S(at=HP,yaw=180,look=JF,**k): return P(at,yaw,**{**dict(look=at_(*look)),**k})
def aim(to,t=.6,**k): return dict(to=to,up=-1,shots=[t],down=9,**k)
def shoots(i,at=None,**k):
    x,y=PEW[i]; at=at or (.10,y+1.25); yaw=math.degrees(math.atan2(x-at[0],-(y-at[1]))); return S(at,yaw,(x,y,.7),**{'gun':aim((x+.55,y,.66)),**k})
def J(list=None,**k):
    h=dict(R=H([-.27,3.86,1.90],(.1,1,.5),(-1,0,0),40,world=1,pole=(1,0,-.6)),L=H([.27,3.86,1.90],(-.1,1,.5),(1,0,0),40,world=1,pole=(1,0,-.6)))
    d=dict(z=.42,hands=hands(R=H([-.40,4.0,1.525],(.12,1,.05),(-1,0,-.15),70,world=1,pole=(1,0,-.4)),L=H([.34,3.98,1.475],(-.4,1,-.05),(0,0,-1),10,world=1,pole=(1,0,-.4))),lean=lambda t:(9,0),look=at_(.2,0,1.5))
    if list=='up': d.update(hands=hands(**h),lean=lambda t:(2,0))
    else: d['gavel']=0.
    d.update(k); return P(JP,0,**d)
def JS(gavel=None,**k):
    """the judge without a bench"""
    d=dict(z=.42,sit=(84,86),floor=False,plant=False,root=lambda t:(0,0,-.40),lean=lambda t:(0,0),look=at_(.2,0,1.5),hands=hands(R=H([-.36,4.42,1.16],(.1,-1*-1,-.1),(0,0,-1),20,world=1,pole=(1,.2,-.3)),L=H([.36,4.42,1.16],(-.1,1,-.1),(0,0,-1),20,world=1,pole=(1,.2,-.3))))
    if gavel is not None: d['gavel']=gavel
    d.update(k); return P((0,4.74),0,**d)
def PR(at=(.45,1.55),yaw=14,**k): return P(at,yaw,**{**dict(look=at_(-.2,-1,1.5)),**k})
SLEEP=dict(asleep=1,floor=False,plant=False,root=lambda t:(0,0,-.36),lean=lambda t:(66,0),wing=lambda t:(1.,0),face={'gape':[[0,.25]],'smile':[[0,.3]],'perk':[[0,-.5]]},hands=hands(R=H([-1.18,-.52,.835],(.85,.5,0),(0,0,-1),8,world=1,pole=(1,.2,.1)),L=H([-1.82,-.52,.835],(.85,.5,0),(0,0,-1),8,world=1,pole=(1,.2,.1))))
def D(**k): d=dict(SLEEP); d.update(k); return P((-1.5,-1.22),180,**d)
def W(at=(.0,-4.85),yaw=180,**k): return P(at,yaw,**{**dict(look=at_(0,3,1.6),face=f(shock=.5)),**k})
STAND=(-2.55,3.30)
def WS(**k): return W(STAND,0,z=.22,**k)
def cop(at,yaw,look=JF,**k): return P(at,yaw,**{**dict(look=at_(*look)),**k})
key=lambda at,to,w=30,s=.8:(at,to,s,w,(1.,.93,.84))
