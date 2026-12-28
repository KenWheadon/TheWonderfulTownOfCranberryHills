"""RETURN WINDOW. 24 pictures a second, metres and seconds. w = Nana Suplex, t = Todd, b = the blender, c = the Cyclops from "Loose Change".
Customers stand at y<0 and look along +y (yaw 180); Todd stands behind the desk and looks along -y (yaw 0). The ring is the open floor round (0,-1.9)."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from haunt import upright, BIG
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def seq(*k): return [list(x) for x in k]
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,list) and isinstance(v[0],(list,tuple)) else v
def sst(a,b,t): return smooth((t-a)/(b-a))
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**S):
    """R=..., L=...: each an H(); at = [out to that side, forward, up] from the middle of the chest, or a world point with world=1"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); k=a.p.__dict__.get('TALL',1.); o={}
        for n,h in S.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*k),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(ev(h['pole'],t)),grip=ev(h['grip'],t),w=ev(h['w'],t),**({'thumb':h['thumb']} if 'thumb' in h else {}))
        return o
    return go
def hold(M,z=.085,r=.090,w=1.,reach=.055,up=.0):
    """both hands on the blender's foot, one on each side as she sees it; M(t,a) is where the blender is"""
    def go(t,a):
        m=M(t,a); W=a.world(t).to_3x3(); c=m@V((0,0,z*BIG)); ax=(m.to_3x3()@V((0,0,1))).normalized(); fw=W@V((0,-1,0)); fw=(fw-ax*fw.dot(ax)); fw=fw.normalized() if fw.length>.1 else W@V((0,0,1)); sd=ax.cross(fw).normalized(); left=W@V((1,0,0)); sd=sd if sd.dot(left)>0 else -sd; o={}
        for n,s in(('Left',1),('Right',-1)): o[n]=dict(at=c+sd*s*(r*BIG+.018)-fw*reach,dir=fw+ax*up,palm=-sd*s,pole=sd*s*.8-ax*.6-fw*.2,grip=22,w=ev(w,t))
        return o
    return go
def mix_hands(*F):
    def go(t,a):
        o={}
        for f in F: o.update(f(t,a))
        return o
    return go
HIPS=dict(R=H([.215,.02,-.33],(-.55,.75,-.35),(-1,0,-.1),18,pole=(1,-.45,.1)),L=H([.215,.02,-.33],(-.55,.75,-.35),(-1,0,-.1),18,pole=(1,-.45,.1)))
FIST=lambda **k:dict(R=H([.20,.30,.02],(0,.35,1),(-1,.1,0),78,**k),L=H([.20,.30,.02],(0,.35,1),(-1,.1,0),78,**k))
N0=(-.12,-.34); DESK=V((.30,.26,.90)); RING=(0,-1.9); C0=(.80,-1.10)
def W(at=N0,yaw=180,**k): d=dict(clip='77_02',t0=.6,time=.4,at=at,yaw=yaw,lean=lambda t:(2+1.*sin(t*2.0),0),hands=hands(**HIPS),face={}); d.update(k); return d
def TO(**k): d=dict(clip='77_02',t0=3.,time=.35,at=(0,1.13),yaw=0,lean=lambda t:(5+.6*sin(t*1.7),0),face={'bored':[[0,.8]]},hands=hands(R=H([.24,.34,-.36],(-.5,1,-.12),(0,0,-1),8),L=H([.24,.34,-.36],(-.5,1,-.12),(0,0,-1),8))); d.update(k); return d
def CY(**k): d=dict(clip='77_02',t0=.5,time=.4,at=C0,yaw=180,lean=lambda t:(2+1.2*sin(t*1.5),0),lid=32,face={'smile':[[0,.3]]},hands=hands(R=H([.24,.06,-.52],(0,.2,-1),(-1,0,0),22),L=H([.24,.06,-.52],(0,.2,-1),(-1,0,0),22))); d.update(k); return d
ASLEEP=dict(power=.10,shut=1.,spin=0.,cord='floor')
def carry(t,a):
    """tucked under her left arm, facing the way she goes"""
    c,_=a.chest(t); w=a.world(t).to_3x3(); return Matrix.Translation(c+w@V((.185,-.045,-.335)))@Matrix.Rotation(a.yaw,4,'Z')@Matrix.Rotation(.12,4,'Y')
CARRY=dict(L=H([.30,.16,-.17],(-.6,.9,-.25),(-1,-.1,0),30,pole=(1,-.7,-.1)))
def bump(t,t0,a,f=26.,k=7.): return a*math.exp(-k*(t-t0))*sin(f*(t-t0)) if t>t0 else 0.
def heave(t,a=None):
    u=sst(0.,.36,t); v=sst(.30,.52,t); p=V((-.02,-.02,.50)).lerp(V((.16,.02,1.16)),u).lerp(DESK,v); return upright(p,180,-12*(u-v)+bump(t,.52,5),bump(t,.52,4,31))
def desk(yaw=180): return lambda t,a=None:upright(DESK,yaw)
def rise(t,a=None):
    u=sst(.15,1.6,t); y=180-200*sst(1.55,2.7,t); return upright(DESK+V((.40*u,-.0,.50*u+.03*sin(t*3)*u)),y,8*sin(t*2.3)*u-10*sst(3.7,4.0,t),7*sin(t*1.9+1)*u)
# ---- the fight
def about(p,q,c): return Matrix.Translation(V(p)+V(c))@q.to_matrix().to_4x4()@Matrix.Translation(-V(c))
OVER=lambda:upright((0,RING[1]+.03,1.30),0,0)       # over her head
def dive(t,a=None):
    if t<1.0: u=(max(0,t)/1.0); u=u*u*(.6+.4*u); p=V((.1,.25,1.75)).lerp(V((0,-1.60,.90)),u); return upright(p,-70+600*(1-u),-78*sst(0,.35,t)*(1-sst(.86,1.0,t)),0)
    s=.34*sst(1.0,1.5,t); g=sst(1.85,2.45,t); p=V((0,-1.60-s,.72+.18)).lerp(V((0,RING[1]-.34+.05,1.27)),g); return upright(p,-70+bump(t,1.0,10,40,5),-14*g*(1-g)*4,bump(t,1.0,8,33,5)+3*sin(t*40)*(1-g))
SLIDE=lambda t:(0,.34/1.*sst(1.0,1.5,t),0)         # rig space: +y is backwards
def supa(t): return math.radians(-9*sst(0,.45,t)+103*sst(.40,1.25,t)**1.35)
def suplex(t):
    q=Quaternion((1,0,0),min(math.radians(92),supa(t))); p0=V((0,0,-.95)); u=sst(.4,1.25,t); return (p0-q@p0+V((0,0,.11*u+.10*4*u*(1-u))),q)
def flM(f,at): return lambda t:(lambda oq:Matrix.Translation(V(oq[0])+V((*at,.95)))@oq[1].to_matrix().to_4x4()@Matrix.Translation(-V((*at,.95))))(f(t))
SUP=(0,-1.0)
def supblend(t,a=None):
    M=flM(suplex,SUP)(min(t,1.22))@upright((0,SUP[1]+.02,1.27),-70,0,3*sin(t*37)*(t<1.2))
    if t<=1.22: return M
    u=t-1.22; l,r,_=M.decompose(); return Matrix.Translation(l+V((0,-.30*min(1,u*1.2),max(0,1.0*u-3.0*u*u)*1.+0)))@Matrix.Rotation(-.0*u,4,'X')@r.to_matrix().to_4x4()
LIE=V((0,-1.62,.118))
def lying(yaw=0,roll=0):  # on its back, face to the ceiling, lid towards the camera end
    return Matrix.Translation(LIE)@Matrix.Rotation(math.radians(yaw-14),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Translation((0,0,-.22*BIG))
def drop(t):
    u=max(0,min(1,(t-.75)/1.0)); q=Quaternion((1,0,0),math.radians(86)*sst(.70,1.55,t)); a=V((0,0,.90)); b=V((.10,-1.25,-.655)); p=a.lerp(b,u); p.z+=1.35*u*(1-u)*1.55-.10*sst(.35,.62,t)*(1-sst(.62,.80,t)); 
    if t>1.75: p.z+=max(0,.9*(t-1.75)-3.2*(t-1.75)**2)*.55
    return (p,q)
def squash(t,a=None): return lying()@Matrix.Translation((0,.0,0)) if t<1.72 else lying(bump(t,1.72,9,28,5))
PINQ=Quaternion((0,1,0),math.radians(72)); PIN=(-.52,-1.75)
def pinned(t): return (V((.72,0,-.76+.012*sin(t*3)+.03*max(0,sin(t*7))*(t<4.2))),PINQ)
def under(t,a=None): return Matrix.Translation((.30,-1.80,.115))@Matrix.Rotation(math.radians(-14+5*sin(t*9)*(t<4.)),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(0),4,'Z')@Matrix.Translation((0,0,-.22*BIG))
def lock(t,a):
    c,_=a.chest(t); w=a.world(t).to_3x3(); j=.010*sin(t*19)*(t<4.2); return Matrix.Translation(c+w@V((-.17+j,-.170,-.40)))@Matrix.Rotation(a.yaw,4,'Z')@Matrix.Rotation(math.radians(9),4,'X')@Matrix.Rotation(math.radians(-13+2.5*sin(t*13)*(t<4.2)),4,'Y')
def headlock(t,a):
    m=lock(t,a); w=a.world(t).to_3x3(); f=w@V((0,-1,0)); r=w@V((-1,0,0)); up=V((0,0,1)); n=1-sst(4.1,4.4,t); k=m@V((.01+.035*sin(t*21)*n,.02,.455*BIG+.10*(1-n)))
    return dict(Right=dict(at=m@V((-.085,-.085,.20*BIG)),dir=-r*1.+f*.25,palm=-f,pole=r-up*.35,grip=26,w=1),Left=dict(at=k-r*.045+up*.045,dir=r*.55-up*.85,palm=r*.0-up*.4-r*.6,pole=-r+up*.5,grip=80,w=1))
def pair(t,a=None):
    y=180+62*sst(.55,1.35,t)-62*sst(4.45,4.95,t); return upright(V((.20,.20,.90)),y+3*sin(t*2),-5*sst(4.9,5.3,t),0)
def lunge(t,a=None): u=max(0,t-.18); u=u*u*1.35; p=V((.20,.20,.90)).lerp(V((.02,1.20,.93)),min(1.12,u)); return upright(p,180,-16*sst(.1,.4,t),10*sin(t*30)*min(1,u))
def champ(t,a):
    G,P=a.solve(t); w=a.world(t); l=w@P['LeftHand']; r=w@P['RightHand']; return Matrix.Identity(4)
def above(t,a): c,_=a.chest(t); return Matrix.Translation(V((c.x,c.y-.03,c.z+.50+.02*sin(t*9))))@Matrix.Rotation(a.yaw+.12*sin(t*3),4,'Z')@Matrix.Rotation(.05*sin(t*4.4),4,'Y')
FLK=lambda t:1-.45*max(0,sin(t*31))*max(0,sin(t*7.3+1))   # tubes that flicker
SHOTS=[
 dict(id='S01',s=4.0,board=[2.2],name='She has a return',size='Low tracking shot',what='A big store at closing time. A very small grandma in full wrestling gear marches to the returns desk with a blender under her arm, its cord dragging behind.',
  w=W(clip='17_08',t0=.8,time=.95,travel=(0,3.),at=(0,-5.3),yaw=180,hands=hands(**CARRY),lean=lambda t:(0,0),face={'fierce':[[0,.45]]},blinks=[1.4]),b=dict(at=carry,**ASLEEP),purse=lambda t:0,near=0,
  cam=dict(at=lambda t,A:V((.42,A['w'].chest(t)[0].y+1.75,.62+.05*t)),look=lambda t,A:A['w'].chest(t)[0]+V((-.05,0,.02)),lens=31,fstop=5.6,focus='w')),
 dict(id='S02',s=6.0,board=[4.9],name='Down here, sugar',size='From behind her, over the desk',vo=[('t1',.35),('w1',3.75)],what='Todd works returns. "Welcome to Mega Mart returns. Next." He sees nobody. "Down here, sugar."',
  w=W(hands=hands(**CARRY),look=lambda t:((0,1.1,1.55),.8)),b=dict(at=carry,**ASLEEP),t=TO(look=lambda t:(V((0,-3,1.62)).lerp(V((-1.6,-2.5,1.6)),sst(2.7,3.0,t)-sst(3.3,3.6,t)).lerp(V((-.1,-.3,1.02)),sst(4.6,5.0,t)),1.),lean=lambda t:(5+12*sst(4.6,5.2,t),0),blinks=[1.9,4.55]),far=0,
  cam=dict(at=[[0,(.62,-1.62,1.40)],[6,(.55,-1.52,1.38)]],look=(-.06,1.1,1.27),lens=31,fstop=5.6,focus='t')),
 dict(id='S03',s=4.8,board=[3.3],name='It\'s haunted',size='Medium, from behind the desk',vo=[('w2',1.15)],what='THUMP. "I wanna return this blender. It\'s haunted."',near=1,
  w=W(at=(-.02,-.31),hands=mix_hands(hold(heave,w=lambda t:1-sst(.75,1.05,t)),lambda t,a:{} if t<.75 else {k:dict(v,w=sst(.8,1.15,t)) for k,v in hands(R=H([.17,.33,-.02],(-.3,1,-.1),(0,0,-1),12),L=H([.17,.33,-.02],(-.3,1,-.1),(0,0,-1),12))(t,a).items()}),look=lambda t:((0,1.1,1.60),.85),face={'fierce':seq([0,.7],[.9,.2])},blinks=[1.0,3.0]),b=dict(at=heave,**{**ASLEEP,'cord':'floor','floor':.915}),slam=.52,
  cam=dict(at=[[0,(-.30,1.42,1.30)],[4.8,(-.24,1.32,1.27)]],look=(.09,-.12,1.03),lens=33,fstop=5.6,focus='w',shake=[[.5,0],[.54,.012],[.85,0]])),
 dict(id='S04',s=4.5,board=[2.4,3.9],name='It really is haunted',size='Close-up',vo=[('b1',.85)],what='The jar lights up green. Two eyes open. "I will puree... your SOULS!" Nana has heard this before.',
  w=W(at=(-.16,-.34),look=lambda t:(V((.3,.26,1.15)).lerp(V((.4,1.2,1.3)),sst(3.6,3.9,t)),.9),face={'bored':[[0,.5]]},blinks=[2.0,3.5]),b=dict(at=lambda t,a=None:upright(DESK+V((0,0,.012*max(0,sin(t*40))*sst(.5,1.,t)*(t<4.3))),180+bump(t,.4,6,20,3),0,2.5*sin(t*33)*sst(.8,1.2,t)*(t<4.3)),power=seq([0,.10],[.35,.10],[.75,1.]),shut=seq([0,1.],[.45,1.],[.70,0]),spin=lambda t:14*max(0,t-.6)**1.6,cord=lambda t:[DESK+V((.16+.10*u,-.20-.0*u,.05+.62*u*sst(.6,1.3,t)+.03*sin(t*6+u*5))) if u>0 else DESK for u in(.2,.4,.6,.8,1.)]),
  dark=lambda t:1-.62*sst(.3,.8,t)*FLK(t),cam=dict(at=[[0,(.50,1.30,1.17)],[4.5,(.42,1.08,1.14)]],look=[[0,(.17,.10,1.16)],[4.5,(.18,.10,1.18)]],lens=30,fstop=5.6,focus=(.3,.2,1.2),shake=[[3.0,0],[3.3,.006],[4.2,.006],[4.4,0]])),
 dict(id='S05',s=2.9,board=[1.3],name='Company policy',size='Close-up',vo=[('t2',.65)],what='Todd, lit green, does not blink. "Do you have a receipt?"',far=0,
  t=TO(lean=lambda t:(2,0),look=lambda t:(V((.3,.2,1.3)).lerp(V((-.1,-.5,1.40)),sst(.3,.6,t)),.9),blinks=[2.5]),glow=((.32,.30,1.15),9.),dark=lambda t:.45,
  cam=dict(at=[[0,(.10,-.18,1.42)],[2.9,(.08,-.10,1.43)]],look=(0,1.05,1.50),lens=36,fstop=4,focus='t')),
 dict(id='S06',s=5.8,board=[1.3,4.9],name='Only smoothie',size='Wide, low',vo=[('b2',.35)],what='The blender rises. The shelves rattle. "There IS no receipt! There is only... SMOOTHIE!"',far=0,
  w=W(look=lambda t:((.2,.26,1.3+.3*sst(.2,1.6,t)),.9),blinks=[2.1,4.4]),t=TO(look=lambda t:((.2,.26,1.2+.45*sst(.2,1.6,t)),.8),blinks=[3.4]),b=dict(at=rise,power=1.25,spin=22.),rattle=1,papers=22,dark=lambda t:1-.6*FLK(t),
  cam=dict(at=[[0,(.95,-2.35,.98)],[5.8,(.70,-1.95,1.02)]],look=[[0,(.05,.4,1.32)],[5.8,(.08,.4,1.42)]],lens=27,fstop=8,focus=(.2,.26,1.5),shake=[[3.9,0],[4.2,.010],[5.4,.010],[5.7,0]])),
 dict(id='S07',s=4.2,board=[2.2],name='Store credit',size='Close-up',vo=[('t3',.45)],what='Paper flies everywhere. Todd: "Without a receipt, I can only do store credit."',far=0,papers=16,
  t=TO(lean=lambda t:(2,0),look=lambda t:((-.1,-.5,1.40),.9),blinks=[.3,3.9]),glow=((.22,.24,1.55),9.),dark=lambda t:1-.6*FLK(t),
  cam=dict(at=[[0,(-.12,-.16,1.44)],[4.2,(-.08,-.04,1.45)]],look=(0,1.05,1.50),lens=36,fstop=4,focus='t')),
 dict(id='S08',s=5.2,board=[1.0,4.3],name='Hold my purse',size='Two shot',vo=[('w3',.40)],what='"Store credit? Hold my purse." She hands it to the next customer, the blind Cyclops.',near=1,
  w=W(look=lambda t:((-.05,1.1,1.62),.9),lean=lambda t:(2+4*sst(.3,.8,t)*(1-sst(2.0,2.4,t)),0),face={'fierce':seq([0,.1],[.6,.2],[1.9,.8]),'shock':seq([.3,0],[.6,.5],[1.8,0])},blinks=[2.0,4.6],hands=hands(L=HIPS['L'],R=H(lambda t:[.27+.27*sst(2.1,2.8,t)-.30*sst(3.9,4.4,t),.06+.10*sst(3.9,4.4,t),-.32+.40*sst(2.1,2.8,t)-.30*sst(3.9,4.4,t)],lambda t:(.35*sst(2.1,2.8,t),.3,-1+.95*sst(2.1,2.8,t)),lambda t:(-1+1.*sst(2.1,2.8,t),0,-sst(2.1,2.8,t)),lambda t:72-40*sst(3.35,3.6,t),pole=(1,-.4,-.4)))),
  c=CY(look=lambda t:((-.2,1.5,1.9),.4),hands=hands(R=H([.24,.06,-.52],(0,.2,-1),(-1,0,0),22),L=H(lambda t:[.17-.02*sst(2.6,3.2,t),.10+.34*sst(2.5,3.2,t),-.50+.20*sst(2.5,3.2,t)],lambda t:(-.2,.25+.8*sst(2.5,3.2,t),-1+.9*sst(2.5,3.2,t)),(-.4,0,-1) and (-1,0,-.2),lambda t:18+56*sst(3.2,3.5,t))),lid=seq([0,30],[3.3,30],[3.6,44]),face={'smile':seq([0,.2],[3.5,.2],[4.,.8]),'brow_up':seq([3.2,0],[3.6,.9])}),purse=lambda t:sst(3.25,3.6,t),dark=lambda t:1-.35*FLK(t),
  cam=dict(at=[[0,(-.42,1.62,1.42)],[5.2,(-.36,1.50,1.42)]],look=(.30,-.6,1.27),lens=25,fstop=8,focus='w')),
 dict(id='S09',s=3.1,board=[1.35,2.8],name='Bingo night\'s cancelled',size='Side on',vo=[('w5',.95)],what='The blender dives. She catches it. "Bingo night\'s CANCELLED!"',
  w=W(at=(0,-1.93),pin=1,time=.1,root=SLIDE,look=lambda t:(dive(t).translation+V((0,0,.3)),.8),lean=lambda t:(10*sst(.5,.9,t)-6*sst(1.8,2.4,t),0),face={'fierce':[[0,.9]]},hands=hold(dive,w=lambda t:sst(.35,.85,t))),b=dict(at=dive,power=1.2,spin=22.,wide=seq([.95,0],[1.1,1.])),c=CY(at=(1.75,-.75),yaw=215),holds=1,dark=lambda t:.72,rings=[dict(at=(0,-1.6,1.0),t=1.0,size=.7,dir=(0,1,0),life=.3)],
  cam=dict(at=[[0,(-3.05,-1.75,.85)],[3.1,(-2.85,-1.85,.85)]],look=[[0,(0,-1.0,1.08)],[1.0,(0,-1.5,.98)],[3.1,(0,-1.85,1.05)]],lens=27,fstop=8,focus='w',shake=[[.97,0],[1.02,.03],[1.5,0]])),
 dict(id='S10',s=2.8,board=[.85,1.35],name='The suplex',size='Low side, slow motion',what='A textbook suplex, all the way over, onto aisle four.',
  w=W(at=SUP,pin=1,time=.1,fling=suplex,floor=False,look=lambda t:(supblend(t).translation,.5),face={'fierce':[[0,1.]],'gape':[[0,.35]]},hands=hold(supblend,w=lambda t:1-sst(1.3,1.5,t))),b=dict(at=supblend,power=seq([0,1.1],[1.22,1.2],[1.3,.3],[1.7,.7]),wide=[[0,1.]],open=[[0,.8]],spin=10.),dark=lambda t:.72,rings=[dict(at=(0,-2.45,.03),t=1.22,size=1.7,life=.55),dict(at=(0,-2.45,.05),t=1.30,size=1.1,life=.45)],
  cam=dict(at=[[0,(-2.75,-1.75,.48)],[2.8,(-2.65,-1.9,.46)]],look=[[0,(0,-1.72,.80)],[1.2,(0,-1.72,.66)]],lens=24,fstop=8,focus=(0,-1.8,.8),shake=[[1.2,0],[1.25,.055],[1.9,0]])),
 dict(id='S11',s=2.9,board=[1.35],name='Off the top desk',size='Very low, looking up',what='She climbs the returns desk. The blender looks up. Flying elbow.',far=0,
  w=W(at=(0,.26),yaw=0,pin=1,time=.1,fling=drop,floor=False,look=lambda t:(LIE,.6),face={'fierce':[[0,.8]],'gape':seq([.6,0],[.8,1.],[1.7,1.],[1.9,.2])},hands=hands(R=H(lambda t:[.30-.12*sst(.6,1.,t),.02+.10*sst(.6,1.,t),.42-.36*sst(.6,1.,t)],lambda t:(.2-.9*sst(.6,1.,t),.1,1-.5*sst(.6,1.,t)),(-1,.1,0),76,pole=lambda t:(1-.7*sst(.6,1.,t),.1+1.*sst(.6,1.,t),-.2)),L=H([.34,.0,.40],(.3,.1,1),(-1,.1,0),76,pole=(1,.1,-.2)))),t=TO(at=(-.75,1.2),look=lambda t:(V((0,.3,1.9)).lerp(V((0,-1.5,.3)),sst(.8,1.6,t)),.9)),b=dict(at=squash,power=.9,wide=seq([0,0],[.4,1.]),sad=seq([.4,0],[.7,1.]),open=seq([.9,0],[1.2,1.]),spin=3.,cord='floor'),dark=lambda t:.72,rings=[dict(at=(0,-1.62,.04),t=1.74,size=1.7,life=.55)],
  cam=dict(at=[[0,(-.50,-3.55,.34)],[2.9,(-.44,-3.40,.34)]],look=[[0,(0,-.4,1.02)],[.8,(0,-.5,1.02)],[1.75,(0,-1.0,.66)]],lens=22,fstop=8,focus=(0,-1.2,.8),shake=[[1.72,0],[1.77,.055],[2.4,0]])),
 dict(id='S12',s=5.5,board=[2.2,4.0],name='One. Two. Three.',size='Floor level',vo=[('t4',.40)],what='She goes for the pin. Todd leans over and slaps the desk. "One. Two. Three." He rings the bell.',far=0,
  w=W(at=PIN,yaw=90,pin=1,time=.1,fling=pinned,floor=False,look=lambda t:((.4,-3.6,.5),.95),lean=lambda t:(-10,0),face={'fierce':seq([0,.9],[3.9,.6],[4.6,0]),'smile':seq([4.2,0],[4.8,1.])},blinks=[1.5,3.],hands=hands(R=H([.20,.20,.16],(-.2,.6,.7),(0,1,-.2),40,pole=(1,.3,0)),L=H([.20,.22,.12],(-.2,.6,.7),(0,1,-.2),40,pole=(1,.3,0)))),
  b=dict(at=under,power=seq([0,.9],[4.,.8],[4.6,.5]),sad=[[0,1.]],wide=seq([0,.4],[4.,0]),open=lambda t:.35+.3*sin(t*12)*(t<4),spin=0.,cord='floor',blinks=[.9,2.0,3.2]),bell=4.80,
  t=TO(at=(.05,1.02),lean=lambda t:(24,0),look=lambda t:(V((.3,-1.8,.2)).lerp(V((.6,.16,.95)),sst(4.2,4.5,t)),.9),hands=hands(R=H([.22,.33,-.36],(-.4,1,-.12),(0,0,-1),8),L=H(lambda t:(lambda h,u:[(.10+.02*u,.22,1.03+.34*h)[0]*(1-u)+.62*u,.22*(1-u)+.28*u,(1.0+.34*h)*(1-u)+(1.055+.07*(1-sst(4.68,4.8,t)))*u])(max([0]+[sin(pi*(t-a)/.5) for a in(.36,1.70,3.22) if 0<t-a<.5]),sst(4.0,4.6,t)),(0,1,-.12),(0,0,-1),8,world=1,pole=(.8,-.4,.5)))),
  cam=dict(at=[[0,(.10,-3.95,.36)],[5.5,(.12,-3.70,.38)]],look=(.14,-1.2,.60),lens=29,fstop=8,focus=(.3,-1.8,.3),shake=[[.80,0],[.84,.008],[1.05,0],[2.1,0],[2.18,.008],[2.4,0],[3.62,0],[3.7,.012],[4.,0]])),
 dict(id='S13',s=5.6,board=[1.6,5.1],name='Under the lid',size='Medium',vo=[('b3',.30)],what='A headlock and a noogie do it. "Okay! Okay! It\'s under the lid! The receipt is under the lid!"',
  w=W(at=(0,-1.55),yaw=0,look=lambda t:(V((-.05,-2.1,1.0)).lerp(V((.05,-2.0,1.35)),sst(4.6,4.9,t)),.75),lean=lambda t:(7,2*sin(t*3)),face={'fierce':seq([0,.9],[4.6,.3]),'smile':seq([4.7,0],[5.1,.8])},blinks=[2.4,4.7],hands=headlock),b=dict(at=lock,power=seq([0,1.],[4.6,.8]),sad=[[0,1.]],wide=lambda t:.35*max(0,sin(t*3)),spin=0.,lid=lambda t:((.15*sst(4.65,4.80,t)+.01*sin(t*30)*(t>4.65)) if t>4.6 else .003*max(0,sin(t*50))*(t<4.),.5*sst(4.65,4.8,t)),cord='floor'),slip=4.65,near=1,far=0,
  cam=dict(at=[[0,(-.30,-2.98,1.02)],[5.6,(-.24,-2.72,1.04)]],look=(-.07,-1.55,.90),lens=30,fstop=5.6,focus=(0,-1.8,1.))),
 dict(id='S14',s=5.0,board=[2.6],name='Thirty-one days',size='Medium close-up',vo=[('t5',.55)],what='It is a very long receipt. "This was thirty-one days ago. Return window\'s thirty."',far=0,receipt=1,
  t=TO(lean=lambda t:(3,0),look=lambda t:(V((-.05,.72,1.28)).lerp(V((-.1,-.5,1.33)),sst(2.65,2.95,t)),.8),blinks=[2.6,4.7],hands=hands(R=H([.10,.35,-.07],(-.45,.6,.75),(-.2,.7,-.5),44),L=H([.06,.33,-.24],(-.5,.75,.35),(-.2,.5,-.7),44))),
  cam=dict(at=[[0,(-.36,-.52,1.36)],[5,(-.30,-.40,1.38)]],look=(-.02,1.0,1.36),lens=36,fstop=5.6,focus='t')),
 dict(id='S15',s=5.7,board=[2.4,5.3],name='A new understanding',size='Two shot',vo=[('b4',1.55),('w4',3.05)],what='Nana looks at the blender. The blender looks at Nana. "...Puree him?" "Puree him."',near=1,
  w=W(at=(-.20,-.30),look=lambda t:(V((-.02,1.3,1.45)).lerp(V((.22,.12,1.18)),sst(.35,1.1,t)-sst(4.3,4.8,t)),.95),lean=lambda t:(3+3*sst(4.3,4.9,t),0),face={'fierce':seq([0,.5],[1.,0],[4.3,0],[4.9,.6]),'smile':seq([4.4,0],[5.1,.9])},blinks=[.4,2.7]),b=dict(at=pair,power=seq([0,.7],[4.4,.7],[5.1,1.5]),sad=seq([0,.6],[1.2,.8],[3.9,.6],[4.5,0]),spin=lambda t:3*t+18*max(0,t-4.6)**2,blinks=[.9,2.95,3.1],cord=lambda t:[DESK+V((-.06+.16*u,-.12,.05+.55*u+.05*sin(t*5+u*4))) for u in(.2,.4,.6,.8,1.)]),
  dark=lambda t:1-.5*sst(4.5,5.1,t)*FLK(t),cam=dict(at=[[0,(-.02,1.50,1.24)],[4.3,(-.01,1.36,1.22)],[5.7,(0,1.16,1.20)]],look=(.0,-.05,1.12),lens=29,fstop=5.6,focus='w')),
 dict(id='S16',s=1.25,board=[.75],name='VRRRRR',size='Todd\'s point of view',what='The blender comes over the desk with its mouth open.',near=1,
  w=W(at=(-.20,-.30),look=lambda t:((0,1.3,1.4),.9),face={'smile':[[0,1.]],'fierce':[[0,.6]]}),b=dict(at=lunge,power=1.6,open=seq([0,.2],[.3,1.15]),spin=30.),dark=lambda t:.5*FLK(t)+.1,cam=dict(at=(0,1.42,1.20),look=(.04,0,1.12),lens=27,fstop=8,focus=(0,.4,1.1),shake=[[0,.004],[.5,.02],[1.25,.04]])),
 dict(id='S17',s=4.8,board=[2.4],name='Have a nice day',size='Medium close-up',vo=[('t6',2.10)],what='A pause. Todd is mostly smoothie now. "Have a nice day." Ding.',far=0,slimed=1,bell=4.25,
  t=TO(look=lambda t:((0,-1.2,1.45),.7),face={'bored':[[0,1.]],'blink':seq([0,1.],[.9,1.],[1.25,0])},blinks=[1.7],lean=lambda t:(4+3*sst(3.6,4.2,t),0),hands=hands(R=H([.24,.34,-.36],(-.5,1,-.12),(0,0,-1),8),L=H(lambda t:V((.24,.74,.955)).lerp(V((.60,.30,1.06-.055*sst(4.12,4.25,t))),sst(3.5,4.1,t)),(.1,-1 and 1,-.15),(0,0,-1),10,world=1,pole=(.9,-.3,.3)))),
  cam=dict(at=[[0,(.12,-.70,1.38)],[4.8,(.12,-.52,1.38)]],look=(.08,1.05,1.33),lens=34,fstop=5.6,focus='t')),
 dict(id='S18',s=5.8,board=[5.2],name='Tag team champions',size='Low, walking out',what='The crowd goes wild. Nana leaves with her new partner and two belts. The Cyclops still has her purse.',confetti=1,champs=1,
  w=W(clip='17_08',t0=.6,time=.72,travel=(0,3.),at=(0,-1.6),yaw=0,lean=lambda t:(-3,0),face={'smile':[[0,1.]]},blinks=[1.6,3.8],look=lambda t:((.2,-9,1.3),.5),hands=hold(above,z=.07)),b=dict(at=above,power=1.,spin=6.,blinks=[1.2,3.9],open=lambda t:.45+.4*sin(t*8)),c=CY(clip='17_08',t0=1.2,time=.68,travel=(0,3.),at=(.92,-.15),yaw=0,lean=lambda t:(1,0),face={'smile':[[0,1.]]},look=lambda t:((.4,-9,1.9),.5),lid=40),holds='Right',t=TO(look=lambda t:((0,-3,1.2),.6)),toddslime=1,
  cam=dict(at=lambda t,A:V((-.42,A['w'].chest(t)[0].y-1.95,.52)),look=lambda t,A:A['w'].chest(t)[0]+V((.16,0,.36)),lens=25,fstop=8,focus='w')),
]
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
