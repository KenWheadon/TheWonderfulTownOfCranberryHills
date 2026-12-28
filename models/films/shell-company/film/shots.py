"""SHELL COMPANY. 24 pictures a second, metres and seconds. g = the skater, t = the teller, e = the Moray Eel.
clk: what the big ticker's own clock says when the shot starts (see bank.py). Hands are given from the middle of the chest: [out to that side, forward, up]."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S):
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':h['thumb']} if 'thumb' in h else {}))
        return o
    return go
WALK=.125; GP=(0,-.66); TP=(0,.80); GE=V((0,-.70,1.66)); TE=V((0,.74,1.52))
COUNTER=lambda x,y:(x,y,1.075)
def Gu(**k): d=dict(clip='77_02',t0=1.,time=.45,at=GP,yaw=180,lean=lambda t:(2+1.2*sin(t*1.9),1.5*sin(t*1.3)),face={}); d.update(k); return d
def Te(**k): d=dict(clip='77_02',t0=4.,time=.3,at=TP,yaw=0,lean=lambda t:(6+.6*sin(t*1.4),0),face={},hands=hands(R=H([.17,.42,-.19],(-.5,1,-.1),(0,0,-1),8),L=H([.17,.42,-.19],(-.5,1,-.1),(0,0,-1),8))); d.update(k); return d
def Ee(**k): d=dict(clip='70_05',t0=.3,time=.8,at=(-4.6,0),yaw=90,lean=lambda t:(0,0),face={}); d.update(k); return d
# the burger in his hand: held from below, in front of his face
def hold(t): u=smooth((t-2.0)/.35); return [.19+.02*u,.36+.04*u,.03+.04*sin(t*1.6)*(1-u)+.03*u]
def skate(clip,t0,at,yaw=90,time=1.,**k): d=dict(clip=clip,t0=t0,time=time,at=at,yaw=yaw,travel=(0,1.6),floor=False,face={'smile':[[0,.6]]}); d.update(k); return d
TREM=lambda t0,t1,a:(lambda t:a*smooth((t-t0)/(t1-t0)))
SHOTS=[
 dict(id='S01',s=3.0,board=[1.5],set='street',name='Tacos on the move',size='Close-up, rolling',what='A skateboard rolls down the pavement. The shoes pushing it along are two loaded tacos. Crunch. Title.',
  g=skate('134_12',.0,(-31.5,1.35),time=1.0),cam=dict(follow='board',at=[[0,(.62,-1.10,.17)],[3,(.42,-1.02,.20)]],look=[[0,(.02,0,.17)],[3,(.0,0,.19)]],lens=28,fstop=5.6,focus='board')),
 dict(id='S02',s=2.6,board=[1.6],set='street',name='Just a guy in taco shoes',size='Tracking',what='He cruises past the shops, pleased with life and with his footwear, shedding a little lettuce.',shed=1,
  g=skate('134_06',.0,(-21.5,1.5),time=.86,blinks=[1.7]),cam=dict(follow='board',at=[[0,(3.1,-1.35,.62)],[2.9,(2.65,-1.55,.80)]],look=[[0,(.0,.05,.86)],[2.9,(.0,.05,.92)]],lens=30,fstop=6.3,focus='g')),
 dict(id='S03',s=2.9,board=[1.75],set='street',name='No skateboarding',size='Wide, low',what='He ollies clean over the bank\'s NO SKATEBOARDING sign and lands with a crunch.',
  g=skate('134_05',.8,(-3.0,2.0),time=.93,hop=1),sign=(.16,2.0,42),cam=dict(at=[[0,(2.7,-1.9,.62)],[2.9,(3.1,-1.7,.66)]],look=[[0,(-1.2,2.4,2.75)],[1.05,(-.75,2.4,1.35)],[1.7,(-.1,2.4,1.5)],[2.9,(.75,2.4,1.25)]],lens=27,fstop=11,focus=(0,2,1))),
 dict(id='S04',s=2.1,board=[1.2],clk=-19,name='Crunch, crunch, crunch',size='Floor level',what='Inside the bank. Taco shoes cross the polished marble, leaving a trail of crumbs.',crumbs=1,
  g=dict(clip='17_08',t0=8.35,time=.82,travel=(0,2.4),at=(-3.15,-2.15),yaw=122,face={}),cam=dict(at=[[0,(-.75,-2.50,.15)],[2.4,(-.55,-2.35,.17)]],look=[[0,(-2.9,-1.95,.42)],[2.4,(-1.7,-1.25,.44)]],lens=24,fstop=5.6,focus='foot')),
 dict(id='S05',s=3.2,board=[1.5],clk=-16,name='Forty bucks',size='Medium',vo=[('g1',.20)],what='At the window. "Hey! Can I take out... forty bucks?"',
  g=Gu(face={'smile':seq([0,.35],[.3,.15],[2.4,.15],[3.0,.9]),'shock':seq([0,.0],[.2,.35],[.7,0],[1.9,0],[2.1,.3],[2.8,0])},blinks=[1.0,2.95],look=lambda t:(TE,.8),hands=hands(R=H([.15,.34,-.13],(-.3,1,.05),(0,0,-1),14),L=H([.15,.34,-.13],(-.3,1,.05),(0,0,-1),14))),
  cam=dict(at=[[0,(.36,.40,1.56)],[3.2,(.31,.33,1.56)]],look=(.0,-.66,1.50),lens=27,fstop=4,focus='g')),
 dict(id='S06',s=3.2,board=[.9],clk=-13,name='Sure thing, hon',size='Medium',vo=[('t1',.25)],what='The teller has seen everything. "Mm-hm. Sure thing, hon." The drawer goes ka-ching.',
  t=Te(blinks=[.35,1.9],look=lambda t:(GE.lerp(V((.3,.45,.9)),smooth((t-2.25)/.35)),.8),lean=lambda t:(6+9*smooth((t-2.3)/.5),0),face={'frown':[[0,.25]]}),g=Gu(look=lambda t:(TE,.8)),
  cam=dict(at=[[0,(-.50,-.98,1.62)],[3.2,(-.46,-.90,1.60)]],look=(.10,.80,1.42),lens=32,fstop=4,focus='t')),
 dict(id='S07',s=2.5,board=[1.7],clk=-10,name='The withdrawal',size='Insert',what='Forty dollars slides across the marble: four cheeseburgers, each in a ten dollar money band.',stack=(.15,1.15),
  t=Te(look=lambda t:(V((0,0,1.1)),.6),lean=lambda t:(8+8*smooth((t-.15)/1.),0)),g=Gu(look=lambda t:(V((0,-.1,1.1)),.7)),
  cam=dict(at=[[0,(.40,-.60,1.52)],[2.7,(.34,-.52,1.47)]],look=(0,.02,1.13),lens=30,fstop=5.6,focus=(0,-.08,1.12))),
 dict(id='S08',s=3.9,board=[2.9],clk=-7,name='What happened to my money?',size='Close-up',vo=[('g2',.15)],what='"Whoa. Whoa! What happened to my money?"',held=1,stack=(-9,-8),
  g=Gu(face={'smile':seq([0,.1],[.4,-.35],[3.9,-.45]),'gape':seq([.1,0],[.3,.15],[3.4,.10],[3.6,.3]),'shock':seq([0,.2],[.45,1.1],[1.0,.9],[1.25,1.5],[3.9,1.3])},blinks=[.9,1.95],look=lambda t:(V((.20,-.30,1.42)).lerp(TE,smooth((t-1.95)/.25)),.9),hands=hands(R=H(hold,(-.25,.55,.8),(-.2,.1,1),26),L=H([.16,.34,-.10],(-.2,1,.1),(0,0,-1),14))),
  cam=dict(at=[[0,(-.14,.40,1.57)],[3.9,(-.10,.26,1.57)]],look=(.07,-.66,1.50),lens=30,fstop=4,focus='g')),
 dict(id='S09',s=3.2,board=[1.9],clk=-3.2,name='We just do cheeseburgers now',size='Close-up',vo=[('t2',-.35)],what='"Sorry. We just do cheeseburgers now."',
  t=Te(blinks=[.25,1.75,2.85],look=lambda t:(GE,.85),lean=lambda t:(5,4*sin(t*1.1)),face={'frown':[[0,.2]]}),cam=dict(at=[[0,(-.34,-.36,1.55)],[3.2,(-.28,-.24,1.54)]],look=(.04,.80,1.475),lens=33,fstop=4,focus='t')),
 dict(id='S10',s=2.9,board=[2.2],clk=0,name='Enter the Moray Eel',size='Low and wide',what='The doors swing open under a giant burger price ticker. In walks a moray eel in a pinstripe suit.',door=[[0,0],[.7,1.],[3.2,1.]],
  e=Ee(clip='70_01',t0=2.35,time=.98,travel=(.3,3.),at=(-8.25,.05),yaw=90),case=1,cam=dict(at=[[0,(-3.5,-.55,.72)],[3.2,(-3.2,-.50,.78)]],look=[[0,(-8.4,.05,2.45)],[3.2,(-7.6,.05,2.2)]],lens=18,fstop=8,focus='e')),
 dict(id='S11',s=3.5,board=[2.1],clk=3.2,name='All in',size='Medium',vo=[('e1',.45)],what='Completely flat: "I\'m all in on burgers." Behind him, burgers keep climbing.',
  e=Ee(blinks=[.3,3.15],face={}),case=1,cam=dict(at=[[0,(-3.02,-.40,1.24)],[3.5,(-3.14,-.38,1.26)]],look=[[0,(-4.75,-.13,1.95)],[3.5,(-4.75,-.10,1.95)]],lens=20,fstop=8,focus='e')),
 dict(id='S12',s=2.9,board=[.2,2.5],clk=6.45,name='The crash',size='Wide',what='The line stops climbing. Then it drops off a cliff. Alarms. $0.00.',alarm=.3,
  e=Ee(at=(-5.0,-1.12),yaw=-90,look=lambda t:(V((-8.4,.0,4.4)),.8)),case=1,cam=dict(at=[[0,(-2.75,-.95,1.72)],[2.9,(-3.10,-.95,1.75)]],look=[[0,(-8.4,-.12,3.5)],[2.9,(-8.4,-.12,3.58)]],lens=22,fstop=8,focus=(-8.4,0,4.))),
 dict(id='S13',s=2.9,board=[1.9],clk=9.4,name='Not ideal',size='Close-up',vo=[('e2',-.05)],what='He turns back. "Well. That\'s not ideal." Then he starts to swell.',alarm=-9,
  e=Ee(blinks=[.95],face={'swell':seq([2.15,0],[2.45,.18],[2.6,.10],[2.9,.45]),'shock':seq([2.2,0],[2.5,1.])}),case=1,cam=dict(at=[[0,(-3.22,-.62,1.52)],[2.9,(-3.36,-.56,1.54)]],look=(-4.55,-.20,1.78),lens=27,fstop=5.6,focus='e',shake=[[2.2,0],[2.9,.012]])),
 dict(id='S14',s=2.4,board=[.62,1.05],clk=12.3,name='Boom',size='Wide',what='The Moray Eel explodes. Seawater, scraps of pinstripe, and every burger in his briefcase.',alarm=-9,boom=.70,
  e=Ee(face={'swell':seq([0,.45],[.35,.75],[.45,.62],[.70,1.35]),'shock':[[0,1.]]}),case=1,cam=dict(at=[[0,(-1.35,-1.75,1.12)],[2.6,(-1.15,-1.85,1.12)]],look=(-4.7,.1,1.75),lens=24,fstop=8,focus=(-4.6,0,1.5),shake=[[.69,0],[.74,.05],[1.3,0]])),
 dict(id='S15',s=2.4,board=[1.35],clk=14.9,name='Whoa',size='Close-up',vo=[('g3',.20)],what='"Whoooa." A single lettuce leaf lands on him.',splash=1,
  g=Gu(yaw=-90,face={'smile':[[0,-.45]],'shock':seq([0,1.5],[2.4,1.4]),'gape':seq([0,.25],[1.9,.2],[2.1,.35])},blinks=[.12,2.0],look=lambda t:(V((-4.,-.3,1.6)),.7),lean=lambda t:(-6*math.exp(-t*3)+1,0)),
  cam=dict(at=[[0,(-1.20,-1.08,1.55)],[2.4,(-1.06,-1.02,1.56)]],look=(.0,-.62,1.56),lens=31,fstop=4,focus='g')),
 dict(id='S16',s=2.5,board=[.75,1.55],clk=17,name='Not the tacos',size='Close-up',what='The tacos start to tremble. Then they go too.',tboom=1.15,
  g=Gu(yaw=-90),cam=dict(at=[[0,(-1.02,-1.12,.24)],[2.5,(-.92,-1.06,.24)]],look=(-.06,-.66,.13),lens=30,fstop=5.6,focus=(-.1,-.62,.1),shake=[[.5,0],[1.1,.004],[1.2,.03],[1.6,0]])),
 dict(id='S17',s=3.8,board=[2.1],clk=14.85,name='Next',size='Wide',vo=[('t3',1.95)],what='Barefoot, broke, up to his ankles in lunch. The ticker adds: ALSO TACOS. Teller: "Next."',after=1,
  g=Gu(at=(.05,-.95),yaw=38,bare=1,face={'smile':[[0,-.4]],'shock':seq([0,1.2],[1.4,.6],[3.3,.8]),'frown':seq([1.2,0],[1.6,.4])},blinks=[1.25,2.7],look=lambda t:(V((.5,-1.4,.0)).lerp(V((2.4,-2.6,1.45)),smooth((t-1.2)/.35)),.85),lean=lambda t:(12-9*smooth((t-1.2)/.4),0)),t=Te(blinks=[1.5],look=lambda t:(V((2.4,-2.2,1.5)),.4)),
  cam=dict(at=[[0,(2.25,-3.15,1.02)],[3.3,(2.40,-3.32,1.05)]],look=(-1.15,-.15,1.52),lens=20,fstop=9,focus='g')),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
