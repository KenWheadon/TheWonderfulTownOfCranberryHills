"""DUTY FREE. 24 pictures a second, metres and seconds. Who: b boss, k small frog, d dealer, g big frog; o border officer, c cop, l mall cop, s guard (u), n Nana.
'scam' puts the card game in the background: who loses the wallet, where, and 'tau', how far into the trick it is when the shot starts
(0 the deck, 5.0 the sword, 7.3 the tongue, 8.4 the victim starts looking for the wallet)."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']))
        return o
    return go
sway=lambda a,p=0.:(lambda t:(1.5+a*sin(t*1.7+p),a*1.2*sin(t*1.1+p)))
SIDE=lambda k=0.:hands(R=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26),L=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26))
FOLD=hands(R=H([-.02,.26,-.27],(-.95,.25,-.05),(.0,-1,.1),16),L=H([-.05,.30,-.22],(-.95,.2,-.08),(0,-1,.1),16))
CARRY=hands(R=H([.17,.33,-.31],(-.05,1,.02),(0,0,1),8),L=H([.17,.33,-.31],(-.05,1,.02),(0,0,1),8))          # palms up under a case
BOX=lambda z=-.30,f=.36:hands(R=H([.25,f,z],(-.10,1,.0),(-1,0,.1),14),L=H([.25,f,z],(-.10,1,.0),(-1,0,.1),14))  # a box between the hands
BELT=hands(R=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45),L=H([.20,.10,-.36],(-.7,.5,-.5),(-.3,-.6,-.3),45))  # thumbs in the belt
PAT=lambda f=9.,p=0.:hands(R=H(lambda t:[.25,.05+.03*abs(sin(t*f+p)),-.40+.05*sin(t*1.9+p)],(-.2,.25,-1),(-.8,-.5,0),14),L=H(lambda t:[.12+.12*S((sin(t*1.6+p)+.4)/.8),.17-.10*S((sin(t*1.6+p)+.4)/.8)+.035*abs(cos(t*f+p)),-.06-.30*S((sin(t*1.6+p)+.4)/.8)],(-.8,.1,-.2),(0,-1,0),14))
def P(at_,yaw_,p,**k): d=dict(clip='77_02',t0=1.+p*2,time=.32,at=at_,yaw=yaw_,lean=sway(.8,p),hands=SIDE(),face={},pin=True); d.update(k); return d
def W(at_,yaw_,t0,**k): d=dict(clip='17_08',t0=t0,time=.80,travel=(0,3.4),at=at_,yaw=yaw_,face={}); d.update(k); return d
def eye(p,w=.8): return lambda t:(p(t) if callable(p) else p,w)
def to(p,q,t0,d=.3,w=.85): return lambda t:(V(p).lerp(V(q),S((t-t0)/d)),w)
def Cam(at,look,lens,focus,fstop=7.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
FISTS=hands(R=H([.20,.30,-.20],(-.15,1,.0),(-1,0,.0),70),L=H([.20,.30,-.20],(-.15,1,.0),(-1,0,.0),70))
