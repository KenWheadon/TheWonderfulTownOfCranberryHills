"""BUSINESS IS GOOD. 24 pictures a second, metres and seconds. The street runs along X: shop fronts at y=3 look to -Y, pavement y 0..3, road below 0 (z -.14).
p the man; b boss frog, k small frog, d dealer, g big frog, n Nana, h Detective Shrimp, s the snail, m the manhole man.
Every shot has its own stage directions in acts.py (function with the shot's name)."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to the chest: x outwards, y forwards, z up"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':g(h['thumb'])} if 'thumb' in h else {}))
        return o
    return go
sway=lambda a,p=0.:(lambda t:(1.5+a*sin(t*1.7+p),a*1.2*sin(t*1.1+p)))
SIDE=lambda k=0.:hands(R=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26),L=H([.24,.02,-.52],(.0,.12,-1),(-1,.1,0),26))
FOLD=hands(R=H([-.02,.26,-.27],(-.95,.25,-.05),(.0,-1,.1),16),L=H([-.05,.30,-.22],(-.95,.2,-.08),(0,-1,.1),16))
def P(at_,yaw_,p,**k): d=dict(clip='77_02',t0=1.+p*2,time=.32,at=at_,yaw=yaw_,lean=sway(.8,p),hands=SIDE(),face={},pin=True); d.update(k); return d
def Cam(at,look,lens,focus,fstop=8.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
SW=dict(hip=((.27,.12,1.02),(.25,-.85,-.45),(0,-.4,1)),rest=((.27,.30,1.02),(.06,.16,-1),(0,1,.1)),high=((.10,.26,1.86),(-.22,-.50,.85),(0,1,.4)),low=((-.06,.36,.972),(-.03,1,-.035),(0,0,-1)))
SHOTS=[
 dict(id='S01',s=4.4,board=[.7,3.0],name='Business is good',vo=[('p1',.75),('p2',2.65)],what='A man in a gold suit, disco glasses and pointed teeth runs down the street. "BUSINESS IS GOOD!" The Yakuza Frogs and the snail burglar go about their day behind him.'),
 dict(id='S02',s=4.6,board=[1.3,2.75,4.2],name='The lamp post',vo=[('p3',.7),('p2',3.1)],what='He waves at everybody and runs into a lamp post. His arm stays behind, still waving. Coins fly out. He keeps running.'),
 dict(id='S03',s=2.9,board=[.5,2.0],name='He noticed',vo=[('p4',.55)],what='He looks at where the arm was. A very big, very pointed smile. "Business... is good."'),
 dict(id='S04',s=4.0,board=[1.0,1.62,2.9],name='Cut the deck',vo=[('d2',.1),('p5',1.75)],what='The frogs are running their card scam. "Now we cut the deck." He says hello at exactly the wrong moment.'),
 dict(id='S05',s=2.3,board=[.3,1.7],name='Thumbs up',vo=[('p3',1.0)],what='The arm lands among the cards and gives a thumbs up. The frogs look at it.'),
 dict(id='S06',s=4.2,board=[1.0,1.9,3.6],name='Watch your step',vo=[('p6',.0),('p7',2.35)],what='No arms, full speed, open manhole. He comes out hopping, one leg short. He is made of ham.'),
 dict(id='S07',s=2.5,board=[1.7],name='Lost property',vo=[],what='The manhole man comes up with the leg and has no questions.'),
 dict(id='S08',s=3.9,board=[.8,3.4],name='Something overhead',vo=[('p8',.1)],what='Hopping past Detective Shrimp: "Business! Is! Good!" A shadow grows around him.'),
 dict(id='S09',s=4.1,board=[.62,1.2,2.6],name='The safe',vo=[('p9',2.05)],what='A safe lands on him. The door swings open and what is left of him bounces out with the money. "Business is GOOD!"'),
 dict(id='S10',s=3.2,board=[1.2,2.6],name='Overtaken',vo=[('pa',.25)],what='He bounces along on nothing. The snail overtakes him.'),
 dict(id='S11',s=3.6,board=[.45,1.9],name='The car',vo=[('pb',1.0)],what='A car takes the rest. His head hangs in the air, very pleased. "Business is good."'),
 dict(id='S12',s=5.4,board=[1.0,3.2],name='Rolling',vo=[('pc',.05)],what='The head rolls down the pavement past everybody, and the voice goes round with it.'),
 dict(id='S13',s=3.6,board=[.5,3.1],name='Down the hole',vo=[],what='It drops into the manhole. Silence. Out pop the pointed teeth, wearing the disco glasses.'),
 dict(id='S14',s=5.3,board=[1.0,3.9],name='Small talk',vo=[('s1',1.75),('pd',3.65)],what='The teeth clatter up to the snail, who has helped himself to the arm and the leg. "How\'s business?" "Business is good." End.'),
]
START={}; _t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
