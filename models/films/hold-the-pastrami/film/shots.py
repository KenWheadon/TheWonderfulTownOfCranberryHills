"""HOLD THE PASTRAMI. 24 pictures a second, metres and seconds. c = the Cyclops, s = Sushi Man, g = the man who drove here.
The door is at +Y, the counter runs along x at y=-2.7, its top at z=1.06. Sushi Man faces +Y, his guests face -Y."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from actor import blade_hand
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S):
    """R=..., L=...: each an H(), from the middle of the chest [out to that side, forward, up], or in the room with world=1; values may move in time"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); k=a.p.__dict__.get('TALL',1.); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*k),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']),**({'thumb':h['thumb']} if 'thumb' in h else {}))
        return o
    return go
# ------------------------------------------------ the Cyclops at the counter
FOLD=dict(R=H([.05,.37,-.26],(-.75,.75,-.1),(-.1,-.3,-1),18),L=H([.10,.36,-.29],(-.75,.75,-.1),(-.1,-.3,-1),16))
def C(**k):
    d=dict(clip='77_02',t0=.5,time=.4,at=(0,-1.93),yaw=0,hands=hands(**FOLD),lean=lambda t:(5+1.*sin(t*1.9),0),look=lambda t:((-.35,-3.42,1.62),.75),lid=32,face={}); d.update(k); return d
def blow(t0,d=.6,k=1,b=5): return lambda t:(b-7*k*smooth((t-t0+.55)/.4)+15*k*smooth((t-t0+.06)/.14)-9*k*smooth((t-t0-d)/.5)+1.2*k*sin(t*31)*(t0<t<t0+d),0)
def spit(t0,d=.6): return {'gape':seq([t0-.10,0],[t0+.03,1.],[t0+d,1.],[t0+d+.25,.12]),'puff':seq([t0-.6,0],[t0-.25,1.],[t0-.08,1.],[t0,0]),'brow_up':seq([t0-.4,.2],[t0,1.],[t0+d,1.],[t0+d+.4,.3])}
def lidspit(t0,d=.6,rest=32): return seq([t0-.6,rest],[t0-.2,24],[t0,46],[t0+d,46],[t0+d+.4,rest])
# ------------------------------------------------ Sushi Man
KN=dict(O=(.20,-3.06,1.155),B=(-.25,1,-.10),E=(0,-.1,-1)); FLAT=dict(at=(-.21,-3.15,1.10),dir=(.45,.85,-.12),palm=(0,-.1,-1),pole=(-.8,-.4,-.6),grip=22)
def knife(O=KN['O'],B=KN['B'],E=KN['E'],pole=(.8,-.35,-.6)): return blade_hand(V(O),V(B),V(E),pole=pole)
def rest(t,a): return {'Right':knife((KN['O'][0],KN['O'][1],KN['O'][2]+.002*sin(t*2))),'Left':FLAT}
PALM=V((-.17,-3.02,1.30)); CATCH=V((-.13,-2.96,1.12)); LOW=V((-.22,-2.98,1.17))
def held(at,**k): d=V(k.pop('dir',(.30,1,.04))).normalized(); return dict(at=V(at)-d*.09,dir=d,palm=(0,0,1),pole=(-.75,-.35,-.7),grip=6)
def lift(t0=0.,up=PALM,frm=(-.21,-3.05,1.14)):
    def go(t,a): u=smooth((t-t0)/.35); return {'Right':knife(),'Left':held(V(frm).lerp(V(up),u)+V((0,0,.004*sin(t*2.6))))}
    return go
def slash(t0,t1,rate=3.0):
    """the blade is everywhere at once, the other hand just waits"""
    def go(t,a):
        u=smooth((t-t0+.15)/.15)*(1-smooth((t-t1)/.2)); w=2*pi*rate*t; O=V((.16+.13*sin(w),-3.00,1.42+.12*sin(2*w))); B=V((-.65*cos(w),.75,.65*cos(2*w)+.2)); E=V((cos(w),.2,-.8*cos(2*w)))
        k0,k1=knife(),knife(O,B,E); return {'Right':{**k0,'at':V(k0['at']).lerp(V(k1['at']),u),'dir':V(k0['dir']).lerp(V(k1['dir']),u),'palm':V(k0['palm']).lerp(V(k1['palm']),u)},'Left':held(PALM)}
    return go
def chop(at,rate=9.,lift=.05):
    def h(t,a):
        z=lift*abs(sin(pi*t*rate))**.8; p=V(at); return {'Right':blade_hand(p+V((.075+.01*sin(t*2),-.165,.022+z)),(-.22,1,-.10+.16*.9*z/lift),(0,-.1,-1),pole=(.8,-.35,-.6)),'Left':dict(at=p+V((-.135,-.070,.075)),dir=(.62,.70,-.42),palm=(.2,-.15,-1),pole=(-.8,-.45,-.5),grip=42)}
    return h
def S(**k):
    d=dict(clip='80_02',t0=2.0,time=.4,at=(0,-3.42),yaw=180,hands=rest,look=lambda t:((0,-1.9,1.85),.9),lean=lambda t:(1+.6*sin(t*1.7),0),face={}); d.update(k); return d
def recoil(t0,a=9,b=0): return lambda t:(1-(a*smooth((t-t0)/.07)-(a-b)*smooth((t-t0-.18)/.5)),0)
# ------------------------------------------------ the man, later the goat
def G(**k): d=dict(clip='77_02',t0=2.6,time=.4,at=(1.30,-2.02),yaw=0,lean=lambda t:(4+sin(t*2),0),look=lambda t:((1.2,-2.7,1.1),.6),face={}); d.update(k); return d
TOP=1.06; TR=(0.,-2.60,TOP+.002)
LL=dict(turn=[[0,.2]]); DU=dict(turn=[[0,-.3]])
def pile(k):
    """what has been served by now"""
    P=[dict(k='tray',n=4,at=(-.52,-2.58,TOP),seed=1),dict(k='tray',n=4,at=(.55,-2.60,TOP),seed=2),dict(k='tray',n=4,at=(-.90,-2.70,TOP),seed=3),dict(k='pyr',n=4,at=(.95,-2.74,TOP)),dict(k='pyr',n=5,at=(-1.30,-2.72,TOP)),dict(k='boat',at=(.80,-2.62,TOP+.002),yaw=.06),dict(k='pyr',n=5,at=(-.60,-2.76,TOP)),dict(k='tray',n=4,at=(-.98,-2.52,TOP),seed=5),dict(k='pyr',n=4,at=(1.75,-2.72,TOP)),dict(k='pyr',n=3,at=(.02,-2.86,TOP))]
    return {1:P[:2],2:[P[0],P[1],P[2],P[3]],3:[P[0],P[2],P[3],P[4]],4:P[4:]+[P[0]]}[k]
BIG=.74
def turned(nose,up=(0,0,1)):
    """a fish pointing this way"""
    y=-V(nose).normalized(); z=V(up); z=(z-y*z.dot(y)).normalized(); x=y.cross(z); return Matrix((x,y,z)).transposed().to_4x4()
def at(M,p): M=M.copy(); M.translation=V(p); return M
def leaving(t0,slow,to):
    """out of the mouth, small and then not small at all"""
    def go(t,A,palm):
        u=(t-t0)*slow
        if u<0: return None
        x=-.16+4.2*u; te=t0+.56/4.2/slow; m=A['c'].mouth(min(t,te)); d=(V(to)-A['c'].mouth(te)).normalized(); w=smooth((x-.38)/.40); sz=BIG*(.30+.70*smooth((x+.16)/.42))      # his mouth holds the tail until it is out
        return at(turned(d+V((0,0,-.30*w))),m+V((0,0,-.012))+d*x+V((0,0,.03*w))),sz,dict(flap=.55*sin(u*24))
    return go
def caught(t1):
    """lands across the open hand"""
    def go(t,A,palm):
        p,n,m=palm(A['s'],'Left',t); q=p+V((0,.02,.075)); u=(t-t1)/.22
        if u<-1: return None
        w=max(0,-u); f=math.exp(-1.6*max(0,t-t1)); return at(turned((-1,.12,.0)).to_3x3().to_4x4()@Matrix.Rotation(-w*1.2,4,'Z'),q+V((.05,1.15,.28))*w),BIG,dict(flap=.75*f*sin((t-t1)*21) if u>0 else .5,droop=.75*smooth(u/1.2+.3))
    return go
def slapped(t1):
    """straight across the eyes, and it stays there"""
    def go(t,A,palm):
        s=A['s']; sk=s.p.sk; q=s.point('Head',V((-.02,sk['f']-.052,s.p.sk_mouth.z+.118)),t); u=(t-t1)/.13
        if u<-1: return None
        w=max(0,-u); a=max(0,t-t1); f=math.exp(-3.2*a); sag=.10*smooth((a-.3)/2.2); return at(Matrix(((0,1,0,0),(-1,0,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Rotation(sag+.10*f*sin(a*30)-1.1*w,4,'X'),q+V((.10,1.05,.12))*w+V((0,0,-.012*smooth(a/3)))),BIG*.86,dict(wrap=(1-w)*(.62+.30*f*sin(a*27)),droop=.35*smooth((a-.1)/.8)*0,flap=0)
    return go
FACE_S={'brow':[[0,0]]}
SHOTS=[
 dict(id='S01',s=4.4,board=[2.4],name='One salmon',size='Wide',vo=[('g1',1.25),('s10',2.95)],what='A quiet standing sushi bar, late. A businessman looks at his salmon. "Is it good?" "Yes." On the wall: PLEASE NOTE, CUSTOMERS MAY CHANGE.',
  u=S(look=lambda t:(V((0,-2.8,1.1)).lerp(V((1.3,-2.0,1.55)),smooth((t-2.0)/.35)),.9)),g=G(look=lambda t:(V((1.25,-2.62,1.1)).lerp(V((.1,-3.4,1.5)),smooth((t-.9)/.35)),.9),hands=hands(R=H([.10,.34,-.30],(-.5,.9,-.1),(0,-.2,-1),18),L=H([.10,.34,-.30],(-.5,.9,-.1),(0,-.2,-1),18)),blinks=[1.9]),
  food=[dict(k='tray',kind='salmon',n=1,at=(1.25,-2.60,TOP),w=.22)],keys=(.98,-2.58),llama=LL,duck=DU,
  cam=dict(at=[[0,(1.05,-.15,1.78)],[4.4,(.92,-.42,1.74)]],look=[[0,(.02,-3.2,1.74)],[4.4,(.10,-3.2,1.68)]],lens=25,fstop=8,focus='s')),
 dict(id='S02',gtalk=1,s=5.0,board=[.75,2.3,3.9],name='I drove here',size='Medium',vo=[('g2',3.25)],what='He eats it. Poof. He is a goat in a tie. "I drove here."',
  g=G(look=lambda t:(V((1.25,-2.7,1.15)).lerp(V((.5,-3.4,1.5)),smooth((t-1.0)/.3)),.85),hands=hands(R=H([[0,[1.20,-2.42,1.13]],[.25,[1.22,-2.47,1.12]],[.85,[1.26,-2.26,1.42]],[1.15,[1.27,-2.27,1.40]],[1.6,[1.20,-2.42,1.14]]],(0,.9,.15),(-.6,0,-.6),38,world=1),L=H([.12,.34,-.30],(-.5,.9,-.1),(0,-.2,-1),18)),face={'gape':seq([.55,0],[.8,.75],[.95,.0]),'chew':seq([.95,0],[1.1,1.],[1.3,.4],[1.5,1.],[1.7,.4]),'brow_up':seq([1.2,0],[1.5,.6])},blinks=[.3,1.35]),
  bite=[dict(who='g',kind='salmon',rest=(1.25,-2.60,TOP+.04),t0=.27,t1=.90,off=(0,-.008,-.018))],food=[dict(k='tray',kind='salmon',n=0,at=(1.25,-2.60,TOP),w=.22)],keys=(.98,-2.58),gone=1.80,poof=[dict(at=(1.38,-1.95,1.32),t=1.72,size=.92,seed=0,slow=1.25)],goat=[dict(grow=1.80,turn=[[2.6,.0],[3.0,.95],[4.8,1.0]],nod=[[3.2,0],[3.4,.35],[3.6,.0],[3.8,.4],[4.0,.0],[4.3,.25],[4.6,0]])],
  cam=dict(at=[[0,(.62,-3.42,1.58)],[5,(.70,-3.32,1.52)]],look=[[0,(1.28,-2.0,1.44)],[1.9,(1.28,-2.0,1.44)],[3.0,(1.28,-2.0,1.36)]],lens=34,fstop=4,focus=[[0,(1.28,-2.2,1.5)],[2.4,(1.15,-2.0,1.35)]]),fill=[((-.2,-3.3,2.4),(1.3,-2,1.4),.8,34,(1,.86,.68))]),
 dict(id='S03',s=4.4,board=[1.6,3.4],name='Table for one',size='Wide, over his shoulder',title=(1.0,4.4),vo=[('s1',3.1)],what='The blind Cyclops ducks in under the door, tapping his cane. "Welcome."',
  u=S(look=lambda t:(V((.3,-2.8,1.1)).lerp(V((0,3.,1.8)),smooth((t-1.6)/.4)),.9)),c=C(clip='17_08',t0=8.35,time=.46,travel=(0,3.),at=(.05,4.95),hands=hands(L=H([.24,.42,-.22],(0,1,-.2),(-1,0,0),75)),lean=lambda t:(5+15*smooth(t/.5)*(1-smooth((t-2.2)/.7)),0),look=lambda t:((0,-3,1.5),.5),face={'smile':[[2.,.1],[3.2,.8]]}),cane='tap',goat=[dict(turn=[[0,.3]],nod=[[0,-.5],[1.,-.8],[2.2,-.5],[3.4,-.9]])],keys=(.98,-2.58),llama=LL,duck=DU,
  cam=dict(at=[[0,(-.50,-4.22,1.60)],[4.4,(-.44,-4.14,1.62)]],look=[[0,(.06,2.5,1.36)],[4.4,(.06,2.0,1.42)]],lens=34,fstop=8,focus=(0,2.5,1.5)),fill=[((.4,2.2,2.8),(0,4.2,1.4),1.2,95,(1,.80,.58))]),
 dict(id='S04',s=4.8,board=[2.0,4.3],name='A simple order',size='Close-up',sub=[('One salmon, please. And hold the pastrami.',.45,4.0)],what='He knows exactly what he wants, and he asks nicely. Then he takes a breath.',
  c=C(face={'smile':seq([0,.7],[3.6,.8],[4.0,0]),'hope':seq([.2,.2],[1.4,.5],[3.7,0]),'puff':seq([4.0,0],[4.4,1.]),'brow_up':seq([0,.3],[4.4,.9])},lid=seq([0,32],[3.8,32],[4.4,24]),blinks=[1.2,2.9],lean=lambda t:(6-5*smooth((t-3.7)/.5),0)),goat=[dict(turn=[[0,.5],[2.,.5],[2.4,.1]],nod=[[0,-.9],[.5,-1.1],[1.,-.8],[1.5,-1.1],[2.2,-.7],[3.,-1.1],[3.6,-.8]])],keys=(1.10,-2.52),
  cam=dict(at=[[0,(-.84,-3.50,1.70)],[4.8,(-.70,-3.34,1.74)]],look=(.27,-1.98,1.80),lens=31,fstop=4,focus='c'),fill=[((-1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S05',s=3.0,board=[.9,1.9],name='He holds the pastrami',size='Side on, slow motion',what='Out comes pastrami. And nutmeg. Sushi Man holds it.',
  c=C(time=.1,lean=blow(.4,1.7),face=spit(.4,1.7),lid=lidspit(.4,1.7)),u=S(time=.1,hands=slash(.7,2.5,.9),look=lambda t:((0,-2.2,1.75),.9)),arcs=dict(t=(.75,2.6),span=.14,power=1.6),
  blast=[dict(to='palm',t0=.4,slow=.24,n=36,dust=600,haze=6,nuts=7,dur=.36,speed=5.,spread=.07)],stack=dict(add=[(1.0,2.6,18)]),llama=dict(at=(2.6,-1.3,0),yaw=-60),
  cam=dict(at=[[0,(-1.62,-2.66,1.70)],[3,(-1.50,-2.70,1.68)]],look=(0,-2.72,1.56),lens=25,fstop=6.3,focus=(0,-2.72,1.6)),fill=[((-1.2,-2.2,2.6),(0,-2.7,1.5),.8,34,(1,.86,.68))]),
 dict(id='S06',s=4.6,board=[1.3,3.3],name='With nutmeg',size='Medium',vo=[('s2',1.15),('s3',3.05)],what='He looks at it with respect. "Pastrami." A nutmeg bounces off his headband. "With nutmeg."',
  u=S(hands=lift(-1.,LOW),look=lambda t:(V((0,-1.9,1.8)).lerp(LOW+V((0,.06,.03)),.62*smooth((t-.35)/.35)-smooth((t-2.75)/.3)*.56),1.),blinks=[.4,2.36,2.8],face={'brow_up':seq([.4,0],[.9,.35],[2.3,.1],[2.9,.5])}),stack=dict(n0=20,tip=.35),nutdrop=2.3,
  cam=dict(at=[[0,(-.42,-1.72,1.74)],[4.6,(-.36,-1.95,1.72)]],look=(-.09,-3.3,1.37),lens=41,fstop=3.5,focus='s'),fill=[((.9,-2.0,2.3),(0,-3.4,1.5),.8,26,(1,.86,.68))]),
 dict(id='S07',s=1.6,board=[.8],name='The knife',size='Insert',what='The blade is a blur.',blur=True,
  u=S(time=1.,hands=chop((0,-2.80,1.10)),look=lambda t:((0,-2.6,1.0),.6)),chop=(0,-2.80,1.095),
  cam=dict(at=[[0,(-.58,-2.06,1.40)],[1.6,(-.48,-2.02,1.32)]],look=[[0,(.03,-2.84,1.17)],[1.6,(.05,-2.84,1.22)]],lens=38,fstop=5,focus=(0,-2.75,1.14)),fill=[((.6,-2.0,2.0),(0,-2.9,1.1),.5,14,(1,.88,.74))]),
 dict(id='S08',noboard=1,s=2.4,board=[1.0],name='Order up',size='Insert',vo=[('s6',.85)],what='Two perfect pieces of pastrami sushi. "Order up."',
  c=C(),food=[dict(k='tray',n=2,path=[[0,(0,-3.02,TOP+.002)],[.55,TR]])],
  cam=dict(at=[[0,(.40,-3.22,1.33)],[2.4,(.33,-3.12,1.30)]],look=(0,-2.58,1.095),lens=46,fstop=5,focus=(0,-2.62,1.10)),fill=[((.7,-3.2,2.1),(0,-2.6,1.1),.5,13,(1,.90,.78))]),
 dict(id='S09',s=4.4,board=[1.0,2.8],name='So sorry',size='Close-up',sub=[('So sorry. No pastrami, please.',1.55,3.65)],what='He sniffs. It is not salmon. He would hate to be any trouble.',
  c=C(lean=lambda t:(6+13*smooth((t-.15)/.5)-13*smooth((t-1.0)/.5)-5*smooth((t-3.5)/.4),0),look=lambda t:(V((0,-2.75,1.1)).lerp(V((0,-3.42,1.55)),smooth((t-1.05)/.4)),.7),face={'hope':seq([0,.6],[.7,.6],[1.0,0]),'glum':seq([.75,0],[1.1,.9],[1.6,.2]),'brow_sad':seq([.75,0],[1.1,.8],[3.3,.6]),'smile':seq([1.4,0],[1.9,.5],[3.4,.4],[3.7,0]),'puff':seq([3.6,0],[4.0,1.])},lid=seq([0,30],[.8,20],[1.5,30],[3.6,30],[4.1,24]),blinks=[1.3,2.7]),
  food=[dict(k='tray',n=2,at=TR)],goat=[dict(turn=[[0,.2]],nod=[[0,-1.],[.6,-.7],[1.3,-1.1],[2.,-.7],[3.,-1.]])],keys=(1.10,-2.52),
  cam=dict(at=[[0,(-.84,-3.50,1.66)],[4.4,(-.72,-3.36,1.72)]],look=[[0,(.22,-2.02,1.58)],[1.4,(.25,-1.98,1.78)]],lens=31,fstop=4,focus='c'),fill=[((-1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S10',s=3.4,board=[.55,2.4],name='More pastrami',size='Over his shoulder',vo=[('s4',1.95)],what='Twice as much. "More pastrami."',
  c=C(lean=blow(.35,.55),face=spit(.35,.55),lid=lidspit(.35,.55)),u=S(hands=slash(.4,1.1,2.6),look=lambda t:(V((0,-2.1,1.8)).lerp(PALM+V((0,0,.30)),smooth((t-1.35)/.3)),.95),blinks=[1.4],face={'brow_up':seq([1.5,0],[1.9,.4])}),arcs=dict(t=(.4,1.05),span=.09,power=3.),
  blast=[dict(to='palm',t0=.35,n=40,dust=300,haze=4,nuts=5,dur=.6,spread=.06)],stack=dict(add=[(.48,1.20,58)]),food=[dict(k='tray',n=2,at=TR)],blur=True,
  cam=dict(at=[[0,(.88,-1.30,1.98)],[3.4,(.78,-1.42,1.94)]],look=(-.10,-3.3,1.50),lens=33,fstop=5.6,focus='s',shake=[[.35,0],[.5,.012],[1.,0]]),fill=[((1.1,-2.0,2.5),(0,-3.4,1.5),.8,28,(1,.86,.68))]),
 dict(id='S11',s=2.7,board=[.7,1.85],name='Perhaps less',size='Side on',sub=[('Perhaps less pastrami?',.10,1.45)],what='"Perhaps less pastrami?" No.',blur=True,
  c=C(lean=blow(1.5,.6),face={**spit(1.5,.6),'smile':seq([0,.5],[1.1,.3],[1.4,0])},lid=lidspit(1.5,.6)),u=S(hands=slash(1.5,2.3,2.6),look=lambda t:((0,-2.1,1.8),.9)),arcs=dict(t=(1.5,2.4),span=.09,power=3.),
  blast=[dict(to='palm',t0=1.5,n=30,dust=260,haze=4,nuts=4,dur=.5,spread=.06)],stack=dict(add=[(1.65,2.3,26)]),food=pile(2),
  cam=dict(at=[[0,(1.62,-2.90,1.72)],[2.7,(1.50,-2.88,1.70)]],look=(0,-2.72,1.52),lens=26,fstop=6.3,focus=(0,-2.7,1.6)),fill=[((1.2,-2.2,2.6),(0,-2.7,1.5),.8,34,(1,.86,.68))]),
 dict(id='S12',s=2.5,board=[.5,1.6],name='Please',size='Wide',sub=[('Please.',.10,1.0)],what='"Please." The goat has got hold of his car keys.',blur=True,
  c=C(lean=blow(1.05,.6),face=spit(1.05,.6),lid=lidspit(1.05,.6)),u=S(hands=slash(1.05,1.9,2.6),look=lambda t:((0,-2.1,1.8),.9)),arcs=dict(t=(1.05,2.),span=.09,power=3.),
  blast=[dict(to='palm',t0=1.05,n=30,dust=260,haze=4,nuts=4,dur=.5,spread=.06)],stack=dict(add=[(1.2,1.85,26)]),food=pile(3)+[dict(k='boat',path=[[0,(1.75,-2.64,TOP+.002)],[1.6,(.80,-2.62,TOP+.002)]],yaw=.06)],goat=[dict(keys=True,turn=[[0,.2],[1.2,-.6]],nod=[[0,-.4],[.5,.5],[1.,.2],[1.5,.5]])],
  cam=dict(at=[[0,(-1.95,-1.10,2.02)],[2.5,(-1.80,-1.16,1.98)]],look=(.22,-2.78,1.36),lens=27,fstop=7,focus=(0,-2.6,1.5))),
 dict(id='S13',s=1.9,board=[1.0],name='A full counter',size='Wide',what='The counter is full. There is a boat.',
  c=C(lean=lambda t:(5+9*smooth(t/1.2),0),look=lambda t:((0,-2.8,1.0),.6),face={'glum':[[0,.8]],'brow_sad':[[0,.8]]},lid=18),u=S(look=lambda t:(V((-.6,-2.7,1.2)).lerp(V((.7,-2.7,1.2)),smooth(t/1.6)),.9)),food=pile(4)+[dict(k='tray',n=4,at=(.16,-2.56,TOP),seed=8),dict(k='tray',n=4,at=(-1.85,-2.66,TOP),seed=9)],
  cam=dict(at=[[0,(-1.95,-1.10,2.02)],[1.9,(-1.86,-1.12,2.00)]],look=(.18,-2.80,1.34),lens=27,fstop=8,focus=(0,-2.7,1.4))),
 dict(id='S13B',s=4.0,board=[.5,2.4],name='So much pastrami',size='Medium',vo=[('s5',1.15)],what='He puts the last piece on top. "So... much pastrami."',
  u=S(hands=lambda t,a:{'Right':knife(),'Left':dict(at=V((-.66,-2.96,1.42)).lerp(V((-.42,-3.22,1.22)),smooth((t-.70)/.45)),dir=(.10,.9,-.5),palm=(-.1,-.35,-1),pole=(-.7,-.4,-.6),grip=30-25*smooth((t-.6)/.2))},look=lambda t:(V((-.55,-2.76,1.35)).lerp(V((.55,-2.3,1.3)),smooth((t-.95)/.45)).lerp(V((-.35,-1.6,1.72)),smooth((t-1.55)/.45)),.95),blinks=[1.3,3.4],face={'brow_up':seq([1.2,0],[1.8,.45])}),
  food=pile(4)+[dict(k='piece',path=[[0,(-.64,-2.80,1.375)],[.55,(-.60,-2.76,1.312)],[.65,(-.60,-2.76,1.310)]],yaw=1.7)],
  cam=dict(at=[[0,(-.70,-1.42,1.80)],[4.0,(-.64,-1.58,1.76)]],look=[[0,(-.22,-3.2,1.37)],[4.0,(-.20,-3.2,1.38)]],lens=33,fstop=7,focus='s'),fill=[((-1.2,-2.0,2.5),(0,-3.4,1.5),.8,30,(1,.86,.68))]),
 dict(id='S14',s=5.0,board=[.6,2.4,3.4],name='To be polite',size='Close-up',what='He is a polite man. He eats one. Everybody watches. Poof.',
  c=C(lean=lambda t:(11+3*sin(t*1.2)*.3-5*smooth((t-1.6)/.7),0),look=lambda t:(V((-.1,-2.75,1.2)).lerp(V((0,-3.42,1.6)),smooth((t-2.7)/.4)),.7),hands=hands(R=H([[0,[-.26,-2.36,1.24]],[.7,[-.20,-2.46,1.20]],[1.3,[-.20,-2.46,1.19]],[2.3,[-.10,-2.40,1.665]],[2.75,[-.10,-2.42,1.62]],[3.3,[-.2,-2.38,1.24]]],[[0,[.05,.8,.1]],[1.5,[.05,.8,.1]],[2.3,[-.55,-.35,.75]]],[[0,[-.6,0,-.5]],[1.5,[-.6,0,-.5]],[2.3,[-.4,-.9,-.1]]],36,world=1),L=FOLD['L']),
     face={'glum':seq([0,1.],[1.2,.9],[1.9,0]),'brow_sad':seq([0,1.],[2.,.9],[3.,.5],[3.8,0]),'gape':seq([1.85,0],[2.25,.7],[2.5,0]),'puff':seq([2.6,0],[2.8,.55],[3.0,.25],[3.2,.55],[3.4,.25],[3.6,.5],[3.8,0]),'brow_up':seq([3.4,0],[3.9,.9])},lid=seq([0,12],[1.2,16],[2.5,8],[3.4,22],[3.9,40]),blinks=[1.0,3.0]),
  bite=[dict(who='c',kind='pastrami',rest=(-.20,-2.62,TOP+.045),t0=1.3,t1=2.42,off=(0,-.012,-.022),size=1.9)],food=[dict(k='tray',n=2,at=(-.13,-2.62,TOP))]+[dict(k='pyr',n=4,at=(.52,-2.62,TOP)),dict(k='pyr',n=5,at=(-.62,-2.66,TOP))],llama=dict(at=(-1.30,-1.55,0),yaw=30,turn=[[0,0],[1.6,0],[2.3,.8]]),poof=[dict(at=(0,-2.0,1.70),t=4.10,size=1.35,seed=2,slow=1.)],
  cam=dict(at=[[0,(.42,-3.55,1.58)],[5,(.30,-3.38,1.62)]],look=[[0,(-.06,-2.0,1.64)],[2.4,(-.06,-2.0,1.72)]],lens=31,fstop=4.5,focus='c'),fill=[((1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S15',s=4.4,board=[.4,2.2,3.7],name='Exactly the same',size='Medium',what='The smoke clears. He feels for horns. He feels for a beak. He is exactly the same.',
  c=C(look=lambda t:((0,-3.4,1.7+.1*sin(t*2)),.5),hands=hands(R=H([[0,[.05,.37,-.26]],[1.1,[.05,.37,-.26]],[1.55,[.17,.07,.36]],[1.9,[.13,.06,.42]],[2.2,[.18,.09,.35]],[2.6,[.07,.27,.19]],[3.1,[.06,.27,.17]],[3.6,[.08,.37,-.24]]],[[1.1,[-.75,.75,-.1]],[1.5,[-.5,.3,.9]],[2.2,[-.5,.3,.9]],[2.6,[-.6,-.2,.8]],[3.1,[-.6,-.2,.8]],[3.6,[-.75,.75,-.1]]],[[1.1,[-.1,-.3,-1]],[1.5,[-.9,-.2,-.4]],[2.2,[-.9,-.2,-.4]],[2.6,[0,-1,.1]],[3.1,[0,-1,.1]],[3.6,[-.1,-.3,-1]]],20),L=H([[0,[.10,.36,-.29]],[1.1,[.10,.36,-.29]],[1.55,[.17,.07,.36]],[1.9,[.13,.06,.42]],[2.2,[.18,.09,.35]],[2.7,[.10,.36,-.29]]],[[1.1,[-.75,.75,-.1]],[1.5,[-.5,.3,.9]],[2.2,[-.5,.3,.9]],[2.7,[-.75,.75,-.1]]],[[1.1,[-.1,-.3,-1]],[1.5,[-.9,-.2,-.4]],[2.2,[-.9,-.2,-.4]],[2.7,[-.1,-.3,-1]]],20)),
     face={'brow_up':seq([0,1.],[1.2,.9],[2.4,.5],[3.4,.2]),'smile':seq([3.3,0],[3.9,.5])},lid=seq([0,44],[1.2,42],[3.2,32]),blinks=[1.0,2.35,3.45]),
  poof=[dict(at=(0,-2.0,1.70),t=-.55,size=1.35,seed=2,slow=1.)],food=[dict(k='pyr',n=4,at=(.52,-2.62,TOP)),dict(k='pyr',n=5,at=(-.66,-2.66,TOP))],llama=dict(at=(-1.30,-1.55,0),yaw=30,turn=[[0,.8]],nod=[[0,0],[1.5,.5],[3.,-.2]]),
  cam=dict(at=[[0,(.40,-3.72,1.62)],[4.4,(.32,-3.55,1.64)]],look=(-.06,-2.0,1.78),lens=29,fstop=5.6,focus='c'),fill=[((1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S16',s=1.7,board=[.9],name='Hm',size='Medium close-up',what='Sushi Man and the duck look at him. This has never happened.',
  u=S(look=lambda t:((0,-1.9,1.85),1.),face={'brow_up':seq([.5,0],[.8,.9]),'frown':seq([.5,0],[.8,.25])},blinks=[.35]),duck=dict(at=(-.60,-3.0,TOP),yaw=165,size=.60,turn=[[0,.2]],nod=[[0,0],[.7,.5]]),
  cam=dict(at=[[0,(.10,-1.75,1.55)],[1.7,(.09,-1.85,1.55)]],look=(-.17,-3.4,1.40),lens=40,fstop=4,focus='s'),fill=[((.9,-2.0,2.3),(0,-3.4,1.5),.8,26,(1,.86,.68))]),
 dict(id='S17',s=3.3,board=[1.4,3.1],name='Thank you anyway',size='Close-up',sub=[('Oh well. Thank you anyway.',.35,2.55)],what='He is not one to complain.',
  c=C(face={'smile':seq([0,.5],[1.,.8],[2.3,.5],[2.6,0]),'brow_sad':[[0,.35]],'puff':seq([2.5,0],[2.85,1.],[3.05,1.],[3.12,0]),'gape':seq([3.05,0],[3.18,1.]),'brow_up':seq([2.4,.1],[3.1,1.])},lid=seq([0,32],[2.5,32],[3.0,24],[3.2,46]),blinks=[1.0,2.2],lean=lambda t:(6-6*smooth((t-2.4)/.5)+8*smooth((t-3.08)/.15),0)),llama=dict(at=(-1.30,-1.55,0),yaw=30,turn=[[0,.8]]),
  cam=dict(at=[[0,(.56,-3.40,1.63)],[3.3,(.46,-3.22,1.68)]],look=(-.10,-1.98,1.82),lens=34,fstop=4,focus='c'),fill=[((1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S18',s=2.6,board=[.7,1.6],name='Not pastrami',size='Side on, slow motion',what='What comes out is a salmon. A whole one. In slow motion.',
  c=C(time=.1,lean=blow(.15,1.9,b=5),face=spit(.15,1.9),lid=lidspit(.15,1.9)),u=S(time=.1,hands=lift(-1.),look=lambda t:((0,-2.2,1.75),.9),face={'brow_up':[[0,.2],[1.5,.8]]}),salmon=[dict(path=leaving(.15,.085,(-.12,-3.05,1.50)))],llama=dict(at=(2.6,-1.3,0),yaw=-60),
  cam=dict(at=[[0,(-1.62,-2.66,1.70)],[2.6,(-1.46,-2.70,1.68)]],look=(0,-2.72,1.58),lens=25,fstop=6.3,focus=(0,-2.72,1.7)),fill=[((-1.2,-2.2,2.6),(0,-2.7,1.5),.8,34,(1,.86,.68))]),
 dict(id='S19',s=3.1,board=[.6,2.2],name='Salmon',size='Medium',vo=[('s7',1.65)],what='It lands across his hand. He looks at it with respect. "Salmon."',
  u=S(hands=lambda t,a:{'Right':knife(),'Left':held(CATCH+V((0,0,-.05*math.exp(-6*max(0,t-.25))*cos(16*(t-.25))*(t>.25))))},look=lambda t:(V((0,-1.9,1.8)).lerp(CATCH+V((0,.02,.05)),.62*smooth((t-.55)/.3)),1.),blinks=[.27,2.7],face={'brow_up':seq([.6,.1],[1.2,.45])}),salmon=[dict(path=caught(.25))],
  cam=dict(at=[[0,(-.40,-1.66,1.68)],[3.1,(-.34,-1.84,1.66)]],look=(-.07,-3.3,1.36),lens=38,fstop=4.5,focus='s'),fill=[((.9,-2.0,2.3),(0,-3.4,1.5),.8,26,(1,.86,.68))]),
 dict(id='S20',noboard=1,s=1.7,board=[1.0],name='What he ordered',size='Insert',what='Two pieces of salmon sushi.',
  c=C(),food=[dict(k='tray',kind='salmon',n=2,path=[[0,(0,-3.02,TOP+.002)],[.55,TR]])],
  cam=dict(at=[[0,(.40,-3.22,1.33)],[1.7,(.35,-3.15,1.31)]],look=(0,-2.58,1.095),lens=46,fstop=5,focus=(0,-2.62,1.10)),fill=[((.7,-3.2,2.1),(0,-2.6,1.1),.5,13,(1,.90,.78))]),
 dict(id='S21',noboard=1,s=5.4,board=[.9,1.35,3.2,5.1],name='Just one thing',size='Close-up',sub=[('Perfect. Could I get some nutmeg?',2.0,4.75)],what='He smells salmon at last. Behind him a goat drives home. He has just one more question.',
  c=C(lean=lambda t:(6+12*smooth((t-.05)/.5)-12*smooth((t-1.3)/.6)-5*smooth((t-4.6)/.45),0),look=lambda t:(V((0,-2.75,1.1)).lerp(V((0,-3.42,1.6)),smooth((t-1.4)/.4)),.7),hands=hands(R=H([.03,.34,-.12],(-.35,.55,.8),(-1,.1,0),12),L=H([.03,.34,-.12],(-.35,.55,.8),(-1,.1,0),12)),face={'hope':seq([0,.4],[.8,1.],[4.4,.8],[4.8,0]),'smile':seq([.5,.2],[1.2,1.],[4.4,.9],[4.8,0]),'brow_up':seq([.3,.1],[1.2,.8],[2.2,.3],[5.,1.]),'puff':seq([4.75,0],[5.15,1.])},lid=seq([0,30],[.9,6],[1.7,34],[4.7,34],[5.2,24]),blinks=[2.4,3.9]),
  food=[dict(k='tray',kind='salmon',n=2,at=TR)],ride=[(0,-3.6,6.6,.0),(3.4,4.4,6.6,.0)],
  cam=dict(at=[[0,(-1.02,-3.40,1.56)],[5.4,(-.90,-3.26,1.60)]],look=[[0,(-.20,-1.9,1.62)],[2.0,(-.12,-1.9,1.76)],[5.4,(-.04,-1.9,1.78)]],lens=28,fstop=7,focus='c'),fill=[((-1.0,-3.3,2.5),(0,-2.,1.8),.9,30,(1,.86,.68))]),
 dict(id='S22',s=4.9,board=[.4,.95,3.4],name='No nutmeg',size='Medium close-up',vo=[('s8',2.75)],what='SLAP. A whole salmon, right across the face. He thinks about it. "Hm. No nutmeg."',blur=True,
  u=S(look=lambda t:((0,-1.9,1.70),1.),lean=recoil(.75),blinks=[.3],face={'chew':seq([1.7,0],[1.85,1.],[2.0,.3],[2.15,1.],[2.35,.2],[2.5,0]),'frown':seq([.7,0],[.8,.4],[1.3,0])}),salmon=[dict(path=slapped(.75))],
  cam=dict(at=[[0,(-.16,-1.78,1.55)],[.72,(-.16,-1.80,1.55)],[4.9,(-.13,-2.05,1.55)]],look=[[0,(0,-3.4,1.50)],[4.9,(0,-3.4,1.52)]],lens=45,fstop=5,focus='s',shake=[[.74,0],[.80,.014],[1.15,0]]),fill=[((.9,-2.0,2.3),(0,-3.4,1.5),.8,26,(1,.86,.68))]),
]
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
