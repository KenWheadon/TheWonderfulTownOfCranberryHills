"""LOOSE CHANGE. 24 pictures a second, metres and seconds. c = the Cyclops, d = Dot, n = Nelson, k = Kaylee, g = granny.
Hands are given from the middle of the chest: [out to that side, forward, up] in metres."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S):
    """R=..., L=...: each an H(), with values that may move in time"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); k=a.p.__dict__.get('TALL',1.); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*k),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':h['thumb']} if 'thumb' in h else {}))
        return o
    return go
BILL=H([.10,.40,.02],(0.1,1,.35),(-1,.1,0),42); CANE=H([.26,.22,-.36],(0,1,-.1),(-1,0,0),75); SACK=H([.24,.04,-.60],(0,.2,-1),(-1,0,0),80)
def C(**k):
    d=dict(clip='77_02',t0=.5,time=.4,at=(2.3,1.2),yaw=90,hands=hands(R=BILL,L=CANE),lean=lambda t:(3+1.2*sin(t*1.9),0),lid=32,face={}); d.update(k); return d
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+at[0]%2,time=.5,at=at,yaw=yaw,lean=lambda t:(1.5+1.*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
def recoil(t0,a=16,b=5): return lambda t:(2-(a*smooth((t-t0)/.10)-(a-b)*smooth((t-t0-.25)/.6)),0)
def blow(t0,d=.6,a=0,k=1): return lambda t:(3-7*k*smooth((t-t0+.55)/.4)+(15+a)*k*smooth((t-t0+.06)/.14)-9*k*smooth((t-t0-d)/.5)+1.2*k*sin(t*31)*(t0<t<t0+d),0)
def spit(t0,d=.6): return {'gape':seq([t0-.10,0],[t0+.03,1.],[t0+d,1.],[t0+d+.25,.12]),'puff':seq([t0-.6,0],[t0-.25,1.],[t0-.08,1.],[t0,0]),'brow_up':seq([t0-.4,.2],[t0,1.],[t0+d,1.],[t0+d+.4,.3])}
def lidspit(t0,d=.6,rest=32): return seq([t0-.6,rest],[t0-.2,24],[t0,46],[t0+d,46],[t0+d+.4,rest])
WHAM=lambda t0:{'wince':seq([t0-.04,0],[t0+.04,1.],[t0+.55,1.],[t0+.95,.0]),'disgust':seq([t0+.5,0],[t0+1.,.8]),'shock':seq([t0-.35,0],[t0-.1,.7],[t0,0])}
SPLAT=dict(d=[(-.022,.098,.15,.012),(.062,.012,1.35,.030)],n=[(.012,.088,.25,.008),(-.060,.000,1.75,.030)],k=[(.028,.096,-.25,.012),(-.058,.010,1.45,.030)]); SEED=dict(d=3,n=5,k=7)
G_AT=(1.55,.9); LOAF=V((1.02,.9,1.27))    # where the bread is held open
def loaf(t,o=.105,at=LOAF,shut=None,tilt=-.42):
    """middle, gap and tilt of the two slices of bread"""
    u=smooth((t-shut)/.16) if shut else 0; return at,o*(1-u)+.056*u,tilt*(1-u)
def catch(L):
    """her hands follow the bread: right one under it, left one on top"""
    def go(t,a):
        at,o,ti=L(t); W=a.world(t).to_3x3(); fw=W@V((0,-1,0)); up=V((0,0,1)); n=(up*cos(ti)-fw*sin(ti)).normalized(); f=(fw*cos(ti)+up*sin(ti)).normalized(); sd=W@V((1,0,0)); w=smooth(t/.7) if L.__dict__.get('rise') else 1
        return {'Right':dict(at=at-n*(o/2+.032)-f*.10-sd*.02,dir=f+sd*.25,palm=n,pole=-sd-up*.8,grip=8,w=1),'Left':dict(at=at+n*(o/2+.032)-f*.10+sd*.02,dir=f-sd*.25,palm=-n,pole=sd+up*.05,grip=8,w=1)}
    return go
def ln(at,**k): return lambda t:loaf(t,at=at(t) if callable(at) else at,**k)
raise_=lambda t:LOAF+V((.18,0,-.42))*(1-smooth((t-.35)/.7))
LINE=dict(d=(1.52,.9),n=(2.10,.9),k=(2.66,.9)); hold=lambda w,z:V((LINE[w][0]-.44,.9,z))
TRIO=dict(n=(2.55,-.15),d=(2.55,.60),k=(2.55,1.35))
def roll(s):
    return lambda t:[.12+.46*smooth((t-2.7)/.35)+.0*s,.36-.20*smooth((t-2.7)/.35),.0] if t<2.7 else [.40+.16*cos((t-2.7)*9.5+(pi if s>0 else 0)),.30,.12+.36*sin((t-2.7)*9.5+(pi if s>0 else 0))]
def show(t):   # his right hand: holds the money up, then draws a little round coin in the air
    u=smooth((t-1.35)/.3); v=smooth((t-2.7)/.3); a=[.26,.42,.06]; b=[.20+.07*cos(t*8),.42,.04+.07*sin(t*8)]; r=[.40-.16*cos((t-2.7)*9.5),.30,.12-.36*sin((t-2.7)*9.5)]; return [(x*(1-u)+y*u)*(1-v)+z*v for x,y,z in zip(a,b,r)]
def point(t):  # the left one points at it
    v=smooth((t-2.7)/.3); a=[.06+.03*sin(t*14),.36,-.04]; r=[.40+.16*cos((t-2.7)*9.5),.30,.12+.36*sin((t-2.7)*9.5)]; return [x*(1-v)+z*v for x,z in zip(a,r)]
SLOT=V((-.94,2.50,1.075))
def feel(t): u=smooth((t-.15)/.45); q=smooth((t-1.0)/.3); return list((V((-.80,2.10,1.12)).lerp(V((-.80,2.36,1.03+.05*sin(t*7))),u)).lerp(SLOT+V((.015,-.125,.0)),q))
WHITES=[(-2.95,.12,1.165,.3),(-2.88,.20,1.172,1.6),(-1.75,.25,1.035,.8),(-2.3,.05,.905,2.),(-2.05,.30,.905,.1)]
L1=[(2.65,.75,.004,.4),(3.2,1.25,1.028,1.1),(2.5,1.7,.004,2.),(3.28,.95,1.028,2.6)]
SHOTS=[
 dict(id='S01',s=4.2,board=[2.3],name='Laundry night',size='Wide',what='Night. A laundromat. The bell rings and an enormous, blind Cyclops taps his way in with a cane and a sack of laundry.',
  c=C(clip='17_08',t0=8.35,time=.42,travel=(0,3.),at=(-4.55,-.75),yaw=90,hands=hands(L=H([.24,.42,-.22],(0,1,-.2),(-1,0,0),75),R=SACK),lean=lambda t:(1,0),face={'smile':[[0,.5]]}),tap=('Left',lambda t,a:V(a.point('Hips',a.head['Hips']+V((.12+.32*sin(t*4.2),-1.15,0)),t))),sack='Right',
  n=P((-2.35,.90),0,look=lambda t:(V((-2.5,.2,1.)).lerp(V((-3.6,-.6,1.9)),smooth((t-1.6)/.4)),.9),hands=hands(R=H([.06,.36,-.22],(-.3,1,-.3),(0,0,-1),10),L=H([.06,.36,-.20],(-.3,1,-.3),(0,0,-1),10))),k=P((-4.15,-2.25),70,look=lambda t:(V((-3.2,-2.,1.2)).lerp(V((-4.2,-.7,1.9)),smooth((t-1.1)/.3)),.9)),
  cam=dict(at=[[0,(.9,-3.4,1.60)],[4.2,(.45,-3.15,1.58)]],look=[[0,(-2.9,-.1,1.35)],[4.2,(-2.7,-.1,1.32)]],lens=24,fstop=8,focus='c')),
 dict(id='S02',s=3.6,board=[1.5],name='Evenin\'',size='Over his shoulder',vo=[('d1',.35)],what='Dot runs the place and nothing surprises her. "Evenin\', big fella. What can I do for ya?"',
  c=C(),d=P((3.92,1.0),-90,look=lambda t:((2.45,1.2,1.92),.9),face={'smile':seq([0,.3],[2.6,.75])},blinks=[.3,2.4]),
  cam=dict(at=[[0,(.95,.12,1.92)],[3.6,(1.12,.18,1.90)]],look=(3.45,1.05,1.50),lens=33,fstop=4,focus='d')),
 dict(id='S03',s=3.4,board=[1.1],name='The question',size='Close-up',sub=[('Excuse me, ma\'am. Could I get change for a five?',.35,2.95)],what='He holds out a five dollar bill. The change machine is glowing right behind him. He takes a breath to ask, politely.',
  c=C(look=lambda t:((3.8,1.30,1.72),.7),lean=lambda t:(4-5*smooth((t-2.3)/.5),0),hands=hands(R=H([.13,.40,.20],(-.1,.5,1),(-.2,1,0),42),L=CANE),face={'smile':seq([0,.6],[2.2,.7],[2.7,0]),'hope':seq([.2,.2],[1.2,.6],[2.4,0]),'puff':seq([2.6,0],[3.0,1.]),'brow_up':seq([0,.3],[3.,.8])},lid=seq([0,32],[2.4,32],[3.0,24]),blinks=[.8,1.9]),
  cam=dict(at=[[0,(3.92,1.52,1.72)],[3.4,(3.72,1.50,1.76)]],look=(2.2,1.36,1.83),lens=33,fstop=4,focus='c')),
 dict(id='S04',s=2.6,board=[1.25],name='Pastrami and nutmeg',size='Side on, slow motion',what='What comes out is pastrami. And nutmeg. In slow motion.',
  c=C(time=.12,lean=blow(.45,1.7),face=spit(.45,1.8),lid=lidspit(.45,1.8)),d=P((3.92,1.0),-90,time=.12,look=lambda t:((2.45,1.2,1.9),.9),lean=recoil(1.15,20,14),face={**WHAM(1.2),'smile':seq([0,.6],[.7,.3],[1.,0])}),
  blast=[dict(to='d',t0=.45,slow=.24,n=40,dust=600,haze=7,nuts=9,dur=.36,speed=6.)],
  cam=dict(at=[[0,(3.02,-1.35,1.70)],[2.6,(3.16,-1.18,1.68)]],look=[[0,(3.10,1.05,1.66)],[2.6,(3.22,1.05,1.62)]],lens=36,fstop=5.6,focus=(3.1,1.05,1.7))),
 dict(id='S05',s=4.0,board=[2.6],name='Is that nutmeg?',size='Close-up',vo=[('d2',1.15)],what='Dot stands there wearing it. She licks her lip. "Is that... nutmeg?"',worn='d',slip='d',litter=L1,
  d=P((3.92,1.0),-90,look=lambda t:((2.6,.95+.0*t,1.50+.4*smooth((t-1.)/.3)),.9),face={'wince':seq([0,1.],[.55,1.],[.9,0]),'disgust':seq([.7,0],[1.1,.55],[2.,.2],[3.3,.6])},blinks=[1.0,1.25,3.0]),drip=1,
  cam=dict(at=[[0,(2.98,.80,1.55)],[4,(3.08,.83,1.54)]],look=(3.86,1.0,1.485),lens=42,fstop=4,focus='d')),
 dict(id='S06',s=3.6,board=[.9,2.35],name='Try the next guy',size='Medium, from across the table',sub=[('Pardon me, sir...',.45,1.75)],what='He feels his way over to Nelson, who is folding his whites, and taps him on the shoulder. Same result.',
  c=C(at=(-1.28,1.0),yaw=-90,hands=hands(L=H(lambda t:[-2.10+.30*(1-smooth((t-.3)/.4))+.35*smooth((t-1.5)/.4),.86,1.56+.05*max(0,sin((t-.6)*13))*(.6<t<1.3)-.35*smooth((t-1.5)/.4)],(0,1,-.45),(0,-.3,-1),38,world=1),R=CANE),lean=blow(2.05,.5,4),face=spit(2.05,.5),lid=lidspit(2.05,.5)),bill='Left',
  n=P((-2.35,.90),0,look=lambda t:(V((-2.4,.1,.9)).lerp(V((-1.4,.95,1.9)),smooth((t-1.05)/.35)),1.),lean=recoil(2.25),face={**WHAM(2.25),'smile':seq([0,.2],[1.9,0])},hands=hands(R=H([.06,.36,-.24],(-.3,1,-.3),(0,0,-1),10,w=lambda t:1-smooth((t-2.2)/.2)),L=H([.06,.36,-.22],(-.3,1,-.3),(0,0,-1),10,w=lambda t:1-smooth((t-2.2)/.2)))),
  blast=[dict(to='n',t0=2.05,n=20),dict(to=(-2.8,.1,1.15),t0=2.10,n=9,seed=77,dust=120,haze=1,nuts=2)],
  cam=dict(at=[[0,(-1.70,-1.95,1.62)],[3.6,(-1.76,-1.75,1.60)]],look=(-1.86,.9,1.50),lens=33,fstop=5.6,focus='n',shake=[[2.05,0],[2.2,.02],[2.6,0]])),
 dict(id='S07',s=3.9,board=[1.4],name='My whites',size='Medium',vo=[('n1',.25)],what='"My whites! Those were my whites!" They were.',worn='n',slip='n',litter=WHITES,grime=[(-2.95,.15,1.158),(-1.75,.28,1.03)],
  n=P((-2.35,.90),0,lean=lambda t:(8+3*sin(t*5),4*sin(t*2)),look=lambda t:(V((-2.85,.1,1.1)).lerp(V((-1.6,-.6,1.6)),smooth((t-1.45)/.3)),1.),face={'shock':[[0,.7]],'wince':seq([0,.5],[.3,0])},blinks=[1.5,3.4],hands=hands(R=H([.20,.16,.36],(-.55,.1,1),(-1,.1,-.2),24,pole=(1,.2,-.4)),L=H([.20,.16,.36],(-.55,.1,1),(-1,.1,-.2),24,pole=(1,.2,-.4)))),
  cam=dict(at=[[0,(-1.95,-1.22,1.56)],[3.9,(-2.02,-1.0,1.54)]],look=(-2.36,.75,1.36),lens=34,fstop=5.6,focus='n')),
 dict(id='S08',s=3.2,board=[1.0,2.2],name='Nope',size='Medium',vo=[('k1',.10)],what='Kaylee has seen enough. "Nope. No, no, no, no, no." Splat.',
  c=C(at=(-2.55,-1.75),yaw=-90,lean=blow(1.95,.5),face=spit(1.95,.5),lid=lidspit(1.95,.5)),k=P((-4.0,-1.9),90,root=lambda t:(0,.22*smooth(t/1.8),0),look=lambda t:((-2.6,-1.75,1.9),.9),lean=recoil(2.18,18),face={**WHAM(2.18),'disgust':seq([0,.7],[1.9,.5],[2.7,.8])},hands=hands(R=H(lambda t:[.16+.05*sin(t*13),.36,.10],(0,.25,1),(0,1,0),6),L=H(lambda t:[.16-.05*sin(t*13),.36,.12],(0,.25,1),(0,1,0),6))),
  fill=[((-2.0,-4.2,2.6),(-3.2,-1.8,1.4),1.2,55,(1.,.93,.82))],blast=[dict(to='k',t0=1.95,n=24)],cam=dict(at=[[0,(-2.75,-4.05,1.62)],[3.2,(-2.9,-3.85,1.60)]],look=(-3.25,-1.85,1.52),lens=30,fstop=5.6,focus='k',shake=[[1.95,0],[2.1,.02],[2.5,0]])),
 dict(id='S09',s=5.0,board=[.7,3.6],name='Charades',size='Medium wide',vo=[('k2',.75)],what='New plan: charades. He points at the bill, draws a little round coin, then does the washing machine. Off screen: "Um... two words?" The change machine is right there.',
  c=C(at=(.1,.9),lean=lambda t:(3,6*sin((t-2.7)*4.75)*smooth((t-2.7)/.3)),hands=hands(R=H(show,lambda t:(-.1,.6,1) if t<2.7 else (0,1,.3),(-.4,1,0),42),L=H(point,(-1,.5,.4),(0,-.2,-1),lambda t:30)),face={'smile':seq([0,.6],[2.6,.7],[3.,1.]),'hope':[[0,.3]],'brow_up':seq([0,.6],[1.3,.2],[1.6,.8],[3.,1.])},blinks=[1.3,2.6]),cane_at=((-.35,.45,1.0),(-.55,.40,0)),
  cam=dict(at=[[0,(2.78,.28,1.56)],[5,(2.68,.30,1.55)]],look=(.35,1.17,1.45),lens=27,fstop=5.6,focus='c')),
 dict(id='S10',s=5.2,board=[1.2,4.0],name='The guesses',size='Three shot',vo=[('n2',.15),('d3',2.95)],what='"Helicopter! He\'s a helicopter!" "He wants to arm wrestle!" Nobody is close.',worn='dnk',
  d=P(TRIO['d'],-90,look=lambda t:(V((.2,.9,1.7)).lerp(V((1.55,-.15,1.6)),smooth((t-.6)/.3)-smooth((t-2.4)/.3)),.8),face={'frown':[[0,.3]],'smile':seq([2.8,0],[3.2,.5])},hands=hands(R=H([.20,.36,.12],(-.2,.4,1),(-1,.2,0),lambda t:55*smooth((t-3.)/.3)+15,w=lambda t:smooth((t-2.75)/.3))),blinks=[1.3]),
  n=P(TRIO['n'],-90,look=lambda t:((.2,.9,1.75),.9),face={'shock':seq([0,.5],[2.8,.4],[3.2,0]),'disgust':seq([3.1,0],[3.6,.4])},hands=hands(R=H([.20,.50,.06],(0,1,.35),(-1,0,0),lambda t:48,w=lambda t:1-smooth((t-2.9)/.4))),blinks=[2.9]),
  k=P(TRIO['k'],-90,look=lambda t:(V((.2,.9,1.7)).lerp(V((2.4,.6,1.5)),smooth((t-3.4)/.3)),.9),face={'disgust':seq([0,.3],[3.4,.4],[3.9,.8])},blinks=[.8,3.5]),
  cam=dict(at=[[0,(.32,.60,1.52)],[5.2,(.44,.60,1.52)]],look=(2.55,.60,1.40),lens=29,fstop=5.6,focus='d')),
 dict(id='S11',s=4.2,board=[3.0],name='Never mind',size='Close-up',sub=[('Never mind.',1.9,3.6)],what='He slumps. He sighs. One last slice flops out.',
  c=C(at=(.1,.9),lean=lambda t:(3+11*smooth((t-.2)/1.4),0),look=lambda t:(V((2.,.5,1.9-.75*smooth((t-.2)/1.4))),.75),hands=hands(R=H(lambda t:[.18,.30-.12*smooth(t/1.4),-.02-.30*smooth(t/1.4)],(-.1,1,-.5),(-1,0,0),42)),face={'glum':seq([0,.2],[1.2,1.]),'brow_sad':seq([0,.2],[1.2,1.]),'gape':seq([1.80,0],[2.05,.42],[2.4,.35],[2.9,0])},lid=seq([0,30],[1.4,12],[4.2,8]),blinks=[1.0]),cane_at=((-.35,.45,1.0),(-.55,.40,0)),
  blast=[dict(to=None,flop=1,t0=2.0,n=1,nuts=0,dust=26,haze=0,speed=.55,dur=.02)],cam=dict(at=[[0,(2.05,.30,1.42)],[4.2,(1.85,.36,1.38)]],look=[[0,(.2,1.02,1.82)],[1.6,(.28,1.02,1.66)],[4.2,(.30,1.02,1.64)]],lens=35,fstop=4,focus='c')),
 dict(id='S12',s=3.4,board=[2.3],name='Granny has bread',size='Side on',vo=[('g1',.95)],what='A little old lady steps up and lifts two slices of rye. "Say that again, sweetheart."',
  c=C(at=(0,.9),look=lambda t:(V((.75,.9,1.0)).lerp(V((1.5,.9,1.62)),smooth((t-1.3)/.9)),.85),lean=lambda t:(16-7*smooth((t-1.3)/.9),0),hands=hands(R=H([.18,.18,-.32],(-.1,1,-.5),(-1,0,0),42)),face={'glum':seq([1.4,1.],[2.1,0]),'brow_sad':seq([1.4,1.],[2.1,.2]),'brow_up':seq([1.6,0],[2.2,.9]),'hope':seq([1.8,0],[2.6,.8])},lid=seq([1.4,8],[2.0,38]),blinks=[2.6]),
  g=P(G_AT,-90,look=lambda t:((.2,.9,1.85),.9),face={'smile':[[0,.7]]},blinks=[.5,2.4],hands=catch(ln(raise_))),loaf=dict(who='g',at=ln(raise_)),
  cam=dict(at=[[0,(.72,-1.75,1.74)],[3.4,(.74,-1.45,1.72)]],look=(.78,.9,1.47),lens=32,fstop=5.6,focus='g')),
 dict(id='S13',s=3.0,board=[1.5,2.7],name='Order up',size='Close, slow motion',what='Slow motion again. Every slice lands between the bread, and she claps it shut.',
  c=C(at=(0,.9),time=.12,look=lambda t:((1.25,.9,1.45),.9),lean=blow(.4,1.5,2),hands=hands(R=H([.18,.18,-.32],(-.1,1,-.5),(-1,0,0),42)),face=spit(.4,1.5),lid=lidspit(.4,1.5)),g=P(G_AT,-90,time=.15,look=lambda t:(LOAF,.7),face={'smile':[[0,1.]],'shock':[[0,.2]]},hands=catch(ln(LOAF,shut=2.45))),loaf=dict(who='g',at=ln(LOAF,shut=2.45),fill=(.4,9)),
  blast=[dict(to='loaf',t0=.4,slow=.27,n=13,dust=420,haze=4,nuts=4,dur=.40,speed=5.,spread=.05)],
  cam=dict(at=[[0,(.60,-.72,1.82)],[1.6,(.66,-.66,1.80)],[3.0,(.86,-.28,1.66)]],look=[[0,(.62,.9,1.60)],[1.6,(.68,.9,1.55)],[3.0,(.98,.9,1.32)]],lens=33,fstop=5.6,focus=(.95,.9,1.35))),
 dict(id='S14',s=6.4,board=[.9,4.9],name='Keep the change',size='Medium',vo=[('g2',.45)],what='She takes a bite. "Mmm! Ooh, that\'s good nutmeg! Here, hon. Keep the change." Four quarters drop into his palm.',worn='dnk',
  c=C(at=(0,.9),yaw=90,lean=lambda t:(12,0),hands=hands(R=H(lambda t:[.02-.02*smooth((t-2.9)/.7),.50+.05*smooth((t-2.9)/.7),-.10-.17*smooth((t-2.9)/.7)],(0,1,0),(0,0,1),12),L=H([.22,.1,-.45],(0,.2,-1),(-1,0,0),20))),g=P((1.27,.9),-90,look=lambda t:((.2,.9,1.55+.3*smooth((t-2.8)/.4)),.8),lean=lambda t:(3+3*smooth((t-4.)/.4),0),face={'chew':seq([.4,0],[.5,1],[1.3,.6],[1.6,0]),'smile':seq([0,.3],[1.4,.9])},blinks=[.75,1.0,3.2]),munch=1,
  d=P((2.62,.45),-90,look=lambda t:((1.5,.9,1.45),.9),face={'shock':seq([1.,0],[1.6,.5])}),k=P((2.70,1.45),-90,look=lambda t:((1.5,.9,1.45),.9),face={'disgust':seq([0,.6],[2.,.1])},blinks=[2.]),
  cam=dict(at=[[0,(.30,-.42,1.60)],[2.9,(.38,-.32,1.56)],[3.8,(.22,-.55,1.52)]],look=[[0,(1.42,.86,1.42)],[2.9,(1.42,.86,1.40)],[3.8,(1.22,.86,1.30)]],lens=34,fstop=4.5,focus='g')),
 dict(id='S15',s=3.6,board=[1.0,2.3],name='Now serving',size='Wide, side on',what='Suddenly everyone gets it. They line up, each with two slices of bread.',worn='dnk',
  c=C(at=(0,.9),look=lambda t:((1.3,.9,1.55),.9),lean=blow(2.0,.5),hands=hands(R=H([.24,.12,-.42],(0,.4,-1),(-1,0,0),60),L=H([.24,.12,-.42],(0,.4,-1),(-1,0,0),30)),face={**spit(2.0,.5),'smile':seq([0,1.],[1.3,1.],[1.6,0],[2.9,0],[3.3,1.])},lid=lidspit(2.0,.5,34)),
  g=P((-.80,.45),12,look=lambda t:((.2,-2.,1.4),.4),face={'chew':[[0,.4],[.4,1.],[.8,.3],[1.2,1.],[1.6,.3],[2.,1.],[2.4,.3],[2.8,1.],[3.2,.3]],'smile':[[0,.8]]}),snack=1,
  d=P(LINE['d'],-90,look=lambda t:((.2,.9,1.9),.9),face={'smile':[[0,.9]]},hands=catch(ln(hold('d',1.33)))),n=P(LINE['n'],-90,look=lambda t:((.2,.9,1.9),.9),face={'smile':[[0,.8]]},hands=catch(ln(hold('n',1.40),tilt=-.1))),k=P(LINE['k'],-90,look=lambda t:((.2,.8,1.9),.9),face={'smile':[[0,.8]]},hands=catch(ln(hold('k',1.33),tilt=-.1))),
  loaf=[dict(who='d',at=ln(hold('d',1.33)),fill=(2.0,6)),dict(who='n',at=ln(hold('n',1.40),tilt=-.1)),dict(who='k',at=ln(hold('k',1.33),tilt=-.1))],blast=[dict(to='loaf',t0=2.0,n=9,dust=260,haze=3,nuts=3,spread=.05)],
  cam=dict(at=[[0,(.92,-3.0,1.62)],[3.6,(.90,-2.75,1.62)]],look=(.92,.9,1.30),lens=27,fstop=8,focus='d')),
 dict(id='S16',s=3.4,board=[1.6],name='Clean at last',size='Medium',what='He finds the coin slot by touch. Click. Cut to his face as the washer turns, and he smiles.',
  c=C(at=(-1.22,1.72),yaw=180,lean=lambda t:(7,0),look=lambda t:(V((-1.,2.9,1.25)).lerp(V((-.3,2.5,1.80)),smooth((t-1.85)/.45)),.8),hands=hands(R=H(feel,(0,1,-.05),(0,-.1,-1),35,world=1,pole=(1,.1,-.6)),L=H([.24,.24,-.36],(0,1,-.2),(0,0,-1),12)),face={'smile':seq([0,.1],[1.7,.2],[2.4,1.1]),'hope':seq([1.7,0],[2.4,.4]),'brow_up':seq([.8,.1],[2.,.7])},lid=seq([0,20],[1.6,22],[2.3,32]),blinks=[1.5]),coin=1.35,wash=1.75,
  cam=dict(at=[[0,(.22,1.50,1.74)],[1.755,(.18,1.55,1.73)],[1.785,(.12,2.46,1.82)],[3.4,(.02,2.42,1.82)]],look=[[0,(-1.10,1.98,1.52)],[1.755,(-1.10,1.98,1.52)],[1.785,(-1.12,1.98,1.74)],[3.4,(-1.10,1.98,1.76)]],lens=[[0,21],[1.755,21],[1.785,31],[3.4,31]],fstop=5.6,focus='c')),
 dict(id='S17',s=3.2,board=[1.5],name='By the way',size='Close-up',vo=[('d4',.30)],what='Dot, chewing: "Y\'know there\'s a change machine right behind ya?"',worn='d',litter=L1[1:2],
  d=P((3.92,1.0),-90,look=lambda t:((2.45,1.15,1.90),.9),lean=lambda t:(5,0),face={'smile':seq([0,.2],[2.4,.9]),'brow':[[0,0]]},blinks=[.2,2.2],hands=hands(R=H([.14,.40,.12],(0,1,.4),(-1,0,-.3),12,w=lambda t:smooth((t-1.3)/.3)))),
  cam=dict(at=[[0,(2.85,.76,1.57)],[3.2,(2.95,.80,1.56)]],look=(3.86,1.0,1.44),lens=38,fstop=4,focus='d')),
 dict(id='S18',s=4.0,board=[1.2,3.1],name='Thank you',size='Close-up',sub=[('...Thank you.',1.15,2.45)],what='A long pause. He is touched. He would like to say something. Not the lens!',
  c=C(look=lambda t:((3.8,1.42,1.80),.85),hands=hands(L=CANE,R=H([.24,.10,-.42],(0,.4,-1),(-1,0,0),30)),lean=lambda t:blow(2.75,1.5)(t),face={**spit(2.75,1.3),'smile':seq([0,0],[1.0,.2],[1.8,1.],[2.2,.4],[2.5,0]),'brow_sad':seq([.8,0],[1.5,.6],[2.3,0])},lid=[[0,30],[.35,30],[.42,46],[.95,46],[1.5,26],[2.2,26],[2.75,46]],blinks=[.35]),lens=2.75,
  cam=dict(at=[[0,(3.92,1.52,1.72)],[4.0,(3.66,1.46,1.80)]],look=(2.2,1.34,1.83),lens=33,fstop=14,focus='c')),
]
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
