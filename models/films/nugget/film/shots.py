"""THE NUGGET WHO KNEW TOO MUCH (script and shot list by the creator). 24 pictures a second, metres and seconds.
n Nug, f Fry, g the gull, d Dylan, b Brenda, c and s customers. The counter runs along X, its top at Z0; the customers' side, the lobby and the car park are towards -Y. yaw 0 faces -Y, 90 faces +X."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; Z0=.95; BOX=(0,.24,Z0); G0=-.02
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def line(k):
    """straight, unsmoothed movement through [time, value] keys"""
    def f(t):
        if t<=k[0][0]: return k[0][1]
        for (a,x),(b,y) in zip(k,k[1:]):
            if t<=b: u=(t-a)/(b-a); return tuple(p+(q-p)*u for p,q in zip(x,y)) if isinstance(x,(tuple,list)) else x+(y-x)*u
        return k[-1][1]
    return f
def hop(base,*J):
    """adds jumps (start, length, height) to a path"""
    def f(t):
        p=list(ev(base,t))
        for a,d,h in J:
            u=(t-a)/d
            if 0<u<1: p[2]+=4*h*u*(1-u)
        return tuple(p)
    return f
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to the chest: x outwards, y forwards, z up"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); G,P=a.solve(t); c=P['Spine2']; o={}
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
def P(x,y,yaw=0,p=0.,lean=2.,**k):
    d=dict(clip='77_02',t0=1.+p*2,time=.30,at=(x,y),yaw=yaw,lean=(lean if callable(lean) else (lambda t:(lean+.8*sin(t*1.6+p),.8*sin(t*1.1+p)))),pin=True,face={}); d.update(k); return d
def at(p,w=.95): return lambda t:(V(ev(p,t)),ev(w,t))
def C(at,look,lens,focus,fstop=9.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
wob=lambda t,a,f,o=0.:a*sin(t*f+o)
HANDS=dict(
 idle=lambda t:((.036,-.008+wob(t,.002,2.1),.012+wob(t,.002,2.7)),(-.036,-.008+wob(t,.002,2.3,1),.012+wob(t,.002,2.5,2))),
 run=lambda ph:((.036,-.020*sin(ph)-.004,.030+.010*sin(ph)),(-.036,.020*sin(ph)-.004,.030-.010*sin(ph))),
 cheer=lambda t:((.044,-.010,.064+.006*sin(t*13)),(-.044,-.010,.064+.006*sin(t*13+1))),
 clasp=lambda t:((.006,-.030,.022+.002*sin(t*8)),(-.006,-.030,.022+.002*sin(t*8))),
 cheeks=lambda t:((.031,-.018,.030+.001*sin(t*30)),(-.031,-.018,.030+.001*sin(t*31))),
 flail=lambda t:((.046+.006*sin(t*17),-.012,.056+.014*sin(t*21)),(-.046-.006*sin(t*19),-.012,.056+.014*sin(t*23+1))),
 wide=lambda t:((.056,-.008,.044+.002*sin(t*3)),(-.056,-.008,.044+.002*sin(t*3))),
 shrug=lambda t:((.048,-.020,.034),(-.048,-.020,.034)),
 fry=lambda t:((.020,-.022,.026+.001*sin(t*1.3)),(-.024,-.018,.022)),
 fryx=lambda t:((-.006,-.017,.052),(.006,-.0175,.046)))
def mixh(*K):
    """gestures one after another: (time, gesture)"""
    def f(t):
        i=max(j for j in range(len(K)) if K[j][0]<=t or j==0); a=HANDS[K[i][1]](t)
        if i and t<K[i][0]+.25: u=S((t-K[i][0])/.25); b=HANDS[K[i-1][1]](t); a=tuple(tuple(p+(q-p)*u for p,q in zip(x,y)) for x,y in zip(b,a))
        return a
    return f
NB=(BOX[0]-.030,BOX[1]-.022,Z0+.0285); FB=(BOX[0]+.040,BOX[1]+.030,Z0+.002)      # where they stand in the box
def rel(p,dx=0,dy=0,dz=0): return (p[0]+dx,p[1]+dy,p[2]+dz)
fry=lambda **k:dict(dict(at=FB,yaw=-14,roll=5,lean=-3,hands=HANDS['fry']),**k)
# ---- the dive
DD=V((-.86,-.51,0)).normalized(); 
def fling(t):
    """Brenda leaves the floor, lands on her front and keeps going"""
    a=S((t-.30)/.62)*math.radians(86); u=min(1,max(0,(t-.15)/1.05)); q=V((0,0,1)).cross(DD).normalized(); dist=2.05*u; 
    if t>1.2: x=min(1,(t-1.2)/2.95); dist=2.05+.85*(1-(1-x)**1.35)
    z=1.0+.50*4*u*(1-u)*(u<1)*(.75) -(.95-.06)*S((t-.55)/.65)*1.0; z=max(.155,z)+(.05*abs(sin((t-1.2)*13))*math.exp(-(t-1.2)*5) if t>1.2 else 0); o=DD*dist; from mathutils import Quaternion; return V((o.x,o.y,z-.95)),Quaternion(q,a)
RUN6=line([[0,(NB[0],NB[1],Z0)],[.55,(NB[0],NB[1],Z0)],[1.0,(.17,.13,Z0)],[1.62,(.42,.12,Z0)],[2.0,(.56,.13,Z0)],[2.9,(.92,.10,Z0)],[3.3,(1.06,.055,Z0)],[3.7,(1.22,.09,Z0)],[5.6,(1.92,.10,Z0)],[6,(2.1,.10,Z0)]])
def at6(t):
    p=list(RUN6(t)); p[2]=Z0+(.0285*(1-S((t-.6)/.35)))
    for a,d,h in((.55,.45,.070),(1.30,.32,.055),(1.62,.38,.050)):
        u=(t-a)/d
        if 0<u<1: p[2]+=4*h*u*(1-u)
    if 1.56<t<1.70: p[2]=max(p[2],Z0+.046)
    return tuple(p)
def at8(t): y=-.95-.42*t; return (.20*sin(t*1.75+.4),y,0 if not 4.02<t<4.50 else 4*.10*((t-4.02)/.48)*(1-(t-4.02)/.48))
def yaw8(t): return .55*math.degrees(math.atan2(at8(t+.05)[0]-at8(t-.05)[0],.042))
lerp=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b)); crane=lambda t:max(0,(t-1.3)/5.7)**2.3
RUN9=line([[0,(-.80,-3.95,0)],[1.2,(-.98,-4.33,0)],[2.2,(-1.12,-4.66,0)],[3.0,(-1.22,-4.97,0)],[3.5,(-1.27,-5.22,0)],[4.2,(-1.32,-5.70,0)],[6.,(-1.36,-6.60,0)]])
def yaw9(t): a,b=RUN9(t-.05),RUN9(t+.05); return math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1])))
def mop8(t):
    a=[[0,1.25],[3.45,1.25],[4.30,.05],[4.75,-.55],[5.6,1.25]]; q=curve(a,t); x=.05+1.25*sin(q); z=.02+.75*(1-cos(q)); y=-2.50; return Matrix.Translation((x,y,z))@Matrix.Rotation(-q*.8,4,'Y')@Matrix.Rotation(.12,4,'X')@Matrix.Rotation(pi/2-.35,4,'Z')
# ---- customers' hands
from eaten import pinch, frame
PLN=[(-.070,.024,.0155),(-.026,-.012,.0150),(.024,.020,.0155),(.075,-.028,.0152),(-.075,-.036,.0150)]
def take(i,t0,out,d=(-.15,.45,-.9),n=(-.35,-.8,-.5),far=(.10,-.10,.28),up=.55,side='Right',off=(0,0,0)):
    """the right hand comes in from out of sight, closes on nugget i at t0 and leaves with it"""
    c=V(BOX)+V(PLN[i])+V((0,0,.010))+V(off); K=[[t0-1.0,tuple(c+V(far))],[t0-.30,tuple(c+V((0,-.004,.022)))],[t0-.05,tuple(c)],[t0+.12,tuple(c)],[t0+up+.35,tuple(c+V(out))]]; G_=[[t0-.4,6],[t0-.03,34]]
    return lambda t,a:{side:pinch(curve(K,t),d,n,ev(G_,t),pole=(.8 if side=='Right' else -.8,-.4,-.3))}
TUB=(-.185,.095,Z0,1.7,(.74,.47,.0),True); up_=V((0,0,1))
def at14(t):
    p=curve([[3.2,(-.215,-.06,1.32)],[3.95,(-.180,.095,1.112)],[6.72,(-.180,.095,1.112)],[7.0,(-.185,.095,1.024)],[7.35,(-.185,.095,1.024)],[7.75,(-.180,.095,1.112)],[8.6,(-.180,.095,1.116)]],t); w=.10*sin(t*7)*(1 if 3.9<t<6.7 else .3); return frame(p,(w,0,-1),(.25+.2*sin(t*3),-1,0))
M15=V((-.403,-.325,1.403))
def at15(t):
    m=M15; k=S((t-.45)/.6)-S((t-1.32)/.55)+S((t-4.62)/.40); far=V((-.255,-.13,1.352)); u0=V((.0,-.12,1.)).lerp(V((.42,.36,1.)),S((t-1.4)/.5)).normalized(); f0=V((.75,.70,.1)); u1=(m-V((-.30,-.14,1.375))).normalized(); near=m-u1*(.043 if t<3 else .012); p=far.lerp(near,k)+V((0,0,.004*sin(t*3))); u=u0.lerp(u1,k).normalized(); return frame(p if t<5.06 else V((0,0,-30)),u,f0)
def hand14(t,a): M=at14(t); u=M.to_3x3()@up_; return {'Right':pinch(M.translation-u*.012,u,(-.75,-.55,0),30,pole=(.8,-.5,.1))}
def hand15(t,a): M=at15(min(t,5.0)); u=M.to_3x3()@up_; h=pinch(M.translation-u*.012,u,(.75,.35,-.2),30,pole=(-.9,.2,-.6)); h['at']=h['at']+V((-.05,.22,-.45))*S((t-5.1)/.6); return {'Left':h}
L0=(-.865,-9.14,G0); L1=(-.690,-9.27,G0); GP=(-.50,-9.62,G0)
land=lambda t:(GP[0]+1.15*(1-S(t/1.15)),GP[1]-.75*(1-S(t/1.15)),G0+.85*(1-S(t/1.10))**1.3)
SHOTS=[
 dict(id='S01',s=5.0,board=[2.4],name='The pass',size='Wide',set='pass',box=True,vo=[('d1',1.55)],what='Heat lamps, a six-piece box. "Order forty-seven! Six-piece nugget."',
  n=dict(at=NB,yaw=0,face={'smile':.8},hands=mixh((0,'idle'),(1.7,'cheer')),look=[[0,(0,.2)],[1.5,(0,.2)],[1.8,(.6,.6)]]),f=fry(look=(-.5,-.2)),cam=C([[0,(.34,-2.05,1.50)],[5,(.13,-1.12,1.26)]],[[0,(.0,.5,1.30)],[5,(.0,.35,1.12)]],34,(0,.24,1.0),7.),key=.30),
 dict(id='S02',s=7.0,board=[2.8],name='Adopted',size='Two-shot',set='pass',box=True,grab=[('s','Left',3,2.75)],who=dict(s=P(.29,-.17,180,.3,lean=lambda t:(12,0),hands=take(3,2.75,(.10,-.05,.30),(.05,.45,-.9),(.55,-.7,-.4),far=(.08,-.08,.28),side='Left',up=.95))),vo=[('n1',.55),('f1',4.55)],what='"We\'re getting adopted!" Behind him a customer helps herself to a nugget. "Yep. Sure."',
  n=dict(at=hop(NB,(2.75,.30,.022),(3.10,.30,.026),(3.45,.30,.018)),ground=NB[2],yaw=[[0,8],[.4,38],[4,38]],roll=[[0,0],[1.4,-6],[2.6,5],[4,-3]],lean=[[0,0],[.6,-9],[4.5,-9]],face={'smile':[[0,.9],[6.4,1.]]},hands=mixh((0,'clasp'),(1.35,'wide'),(2.6,'cheer'),(4.2,'clasp')),look=[[0,(.1,0)],[.5,(.55,.7)],[7,(.55,.7)]],brow=(.8,.35),wide=[[0,.4],[2.7,1.],[7,.6]],sq=[[2.6,1],[2.74,.88],[2.9,1.08],[3.05,.92],[3.25,1.06],[3.4,.93],[3.6,1.05],[3.8,1]]),
  f=fry(look=[[0,(0,-.1)],[1.4,(0,-.1)],[1.8,(-.8,-.5)],[4.2,(-.8,-.5)],[4.5,(-.5,-.3)],[5.7,(-.5,-.3)],[6.0,(.4,.1)]],lid=[[0,.45],[4.3,.45],[4.5,.40],[5.9,.5]],face={'frown':.25}),cam=C((-.030,-.155,1.058),(.006,.25,1.040),54,(-.01,.215,1.02),10.),key=.5),
 dict(id='S03',s=8.0,plains=[0,1,2,4],grab=[('c','Right',2,5.65)],who=dict(c=P(-.17,-.20,180,.3,lean=lambda t:(14,0),hands=take(2,5.65,(-.055,.0,.30),(.0,.12,-1.),(0,-1.,-.2),far=(-.045,.012,.26),up=.75,off=(-.040,.013,0)))),board=[1.4,5.7],name='The truth',size='Close-up',set='pass',box=True,vo=[('f2',.40),('n2',4.05),('f3',6.35)],what='"Kid. Nobody adopts a six-piece." "...Then what do they do?" "They dip you."',
  n=dict(at=NB,yaw=62,lean=-8,face={'smile':[[0,.9],[3.0,.9],[3.6,0]],'frown':[[3.2,0],[3.8,.7]]},hands=mixh((0,'clasp'),(3.4,'idle')),look=(.6,.7),brow=[[0,(.7,.3)],[3.2,(.7,.3)],[3.7,(.5,1.)]],wide=.5),
  f=fry(yaw=[[0,-14],[.3,-26],[4,-26],[5.6,-8],[8,-6]],look=[[0,(-.5,-.4)],[3.6,(-.6,-.5)],[5.1,(-.6,-.5)],[5.5,(.1,0)],[8,(.1,0)]],lid=[[0,.40],[5,.40],[5.6,.30],[8,.28]],lean=[[0,-3],[5.4,-3],[7.8,2]],face={'frown':.35},blinks=[]),cam=C([[0,(.020,-.030,1.050)],[8,(.034,.075,1.040)]],[[0,(.024,.27,1.030)],[8,(.040,.27,1.039)]],51,'f',8.),key=.45),
 dict(id='S04',s=5.0,board=[.9,3.3],name='The hand',plains=[0,1,4],size='Low angle, tilt up',set='pass',lamps=(-.5,.5),box=True,vo=[('n3',.25),('f4',3.15)],what='Dylan looms, hand coming down. "Dip me in WHAT?" "Honey mustard."',
  n=dict(at=NB,yaw=[[0,55],[1.7,55],[2.1,140]],lean=-10,face={},hands=mixh((0,'cheeks'),(1.0,'flail'),(1.7,'cheeks')),look=(.3,.9),brow=(1.,1.),wide=1.),f=fry(yaw=-30,look=(-.4,-.2),lean=-6),
  who=dict(d=P(.02,1.08,0,.4,lean=lambda t:(3+11*S((t-1.0)/2.6),0),look=at((.0,.25,1.0)),face={'bored':.6},hands=hands(L=H((.22,.12,-.34),(.1,.6,-.8),(-1,0,0),20),R=H([[0,(.10,.40,-.05)],[1.4,(.08,.52,.10)],[3.2,(.04,.72,-.12)],[5,(-.02,.74,-.33)]],[[0,(-.05,.9,.1)],[2.4,(-.05,.95,-.2)],[5,(0,.65,-.75)]],[[0,(0,-.2,-1)],[5,(0,-.75,-.65)]],[[0,14],[3,8],[5,26]])))),
  cam=C((-.040,-.12,1.004),[[0,(.0,.25,1.034)],[1.45,(.0,.25,1.034)],[2.6,(.0,.62,1.315)],[5,(.0,.62,1.300)]],[[0,56],[1.45,56],[2.6,29]],lambda t:(0,.22,1.03) if t<1.9 else (0,.85,1.55),9.),key=.45,keyat=(0,.24,1.05)),
 dict(id='S14',s=8.5,board=[2.6,5.0,7.6],name='Chosen',size='Two-shot, low',set='pass',box=True,plains=[1,4],tubs=[TUB],vo=[('n12',.30),('h1',4.05)],what='"Oh! So... dipped in honey mustard?" A nugget goes in head first: "Woohoo! I was chosen!"',
  n=dict(at=NB,yaw=[[0,15],[.3,15],[.8,-42],[8,-42]],lean=[[0,0],[1,-4],[4,-12],[8,-12]],face={'smile':[[0,0],[1.2,.6],[4.2,1.],[8,1.]]},hands=mixh((0,'idle'),(1.2,'clasp'),(4.6,'cheer'),(7.0,'clasp')),look=[[0,(.6,.4)],[.4,(0,-.2)],[1.1,(-.1,-.5)],[3.4,(-.1,-.4)],[3.9,(0,.7)],[6.8,(0,.7)],[7.1,(0,-.2)],[7.7,(0,.7)]],brow=(.9,.4),wide=.6),
  f=fry(look=[[0,(-.7,-.4)],[3.4,(-.7,-.4)],[3.9,(-.8,.3)],[8.0,(-.8,.2)],[8.3,(.1,0)]]),
  h=dict(at=at14,face={'smile':1.,'big':[[4.0,0],[4.1,.5],[6.6,.5],[6.9,0]]},hands=lambda t:((.046+.004*sin(t*15),-.012,.056+.012*sin(t*19)),(-.046-.004*sin(t*16),-.012,.056+.012*sin(t*18+1))),brow=(1.,.3),wide=1.,lid=[[6.85,0],[7.0,1.],[7.7,1.],[7.85,0]],coat=7.12),
  who=dict(c=P(-.40,-.30,180,.4,lean=lambda t:(10,0),hands=hand14)),
  cam=C([[0,(-.080,-.38,1.125)],[8.5,(-.085,-.35,1.120)]],[[0,(-.080,.2,1.048)],[8.5,(-.090,.2,1.048)]],39,(-.10,.17,1.03),9.),key=.45),
 dict(id='S15',s=6.4,board=[.3,3.2],name='Eaten',size='Close-up',set='pass',tubs=[TUB],vo=[('h2',2.25)],what='The customer bites. The rest of the nugget: "Aah! I was eaten!" Then the rest goes too.',
  h=dict(at=at15,face={'smile':[[0,1],[1.05,1.],[1.4,0]],'frown':[[1.6,0],[2.1,.6]]},hands=lambda t:HANDS['cheer'](t) if t<1.3 else tuple(tuple(p+(q-p)*S((t-1.3)/.4) for p,q in zip(x,y)) for x,y in zip(HANDS['cheer'](t),HANDS['cheeks'](t) if t<2.2 else HANDS['flail'](t))),look=[[0,(0,.2)],[1.6,(0,.1)],[1.85,(0,1.)],[2.2,(0,1.)],[2.35,(0,.1)]],brow=[[0,(1.,.3)],[1.1,(1.,.3)],[1.3,(.2,1.)]],wide=1.,coat=-1,bite=1.17),
  who=dict(c=P(-.45,-.50,180,.4,look=at([[0,(-.2,.3,1.42)],[5.2,(-.2,.3,1.42)],[5.8,(.1,.4,1.50)]],.6),face={'gape':[[.45,0],[.95,1.25],[1.10,1.25],[1.20,.0],[4.55,0],[4.90,1.3],[5.02,1.3],[5.16,0]],'chew':1.,'smile':[[5.3,.1],[5.9,.8]]},hands=hand15)),
  cam=C((.16,.24,1.42),(-.345,-.24,1.400),64,(-.30,-.17,1.4),9.),key=.7,exposure=.3),
 dict(id='S16',s=1.9,board=[1.2],name='Oh',size='Two-shot, locked off',set='pass',box=True,plains=[1,4],tubs=[TUB],what='Nug has seen enough. Fry has seen it every day.',
  n=dict(at=NB,yaw=-20,lean=-6,face={'frown':.7},hands=HANDS['cheeks'],look=(-.2,.7),brow=(1.,1.),wide=1.,blinks=[]),f=fry(look=[[0,(-.5,.3)],[.9,(-.5,.3)],[1.2,(-.8,-.5)]],face={'frown':.3},blinks=[]),
  cam=C((-.030,-.155,1.058),(.006,.25,1.040),54,(-.01,.215,1.02),10.),key=.5),
 dict(id='S05',s=4.0,board=[2.9],name='The decision',plains=[1,4],size='Extreme close-up',set='pass',box=True,vo=[('n4',1.95)],what='Crash zoom. "I have to leave."',
  n=dict(at=NB,yaw=[[0,20],[.55,20],[.75,0]],face={'frown':[[0,.6],[1.2,.3]],'mm':[[1.2,0],[1.5,.7],[1.85,.7],[1.95,0]]},hands=HANDS['idle'],look=[[0,(.5,.6)],[.5,(-.5,.5)],[.8,(0,0)]],brow=[[0,(1,1)],[1.15,(1,1)],[1.5,(-.35,-.95)],[4,(-.4,-1.)]],lid=[[0,0],[1.15,0],[1.5,.24],[4,.26]],low=[[1.15,0],[1.5,.45]],wide=[[0,.9],[1.15,.9],[1.5,0]],blinks=[.62]),
  cam=C([[0,(-.030,-.02,1.035)],[.85,(-.030,-.02,1.035)],[1.12,(-.030,.045,1.034)]],[[0,(-.030,.21,1.030)],[.85,(-.030,.21,1.030)],[1.12,(-.030,.21,1.032)]],[[0,34],[.85,34],[1.12,72],[4,78]],'n',11.),key=.45),
 dict(id='S06',s=6.0,board=[1.75,3.4],name='The food is leaving',plains=[1,4],size='Tracking right',set='pass',box=True,tubs=[(1.04,.16,Z0),TUB],fries=[(.30,.30,Z0,.4),(1.45,.24,Z0,1.2)],vo=[('d2',2.0)],what='Nug vaults out, rings the bell, shuns the honey mustard. "Uh... the food is leaving."',
  n=dict(at=at6,ground=lambda t:Z0+(.0285 if t<.55 else .046 if 1.56<t<1.70 else 0),yaw=[[0,20],[.5,85],[3.0,80],[3.3,70],[3.7,95],[6,90]],run=[[.95,0],[1.05,1]],face={'ee':.4,'big':[[2.75,0],[2.95,.8],[3.5,.8],[3.7,0]]},look=[[0,(0,.1)],[2.6,(0,.1)],[2.85,(.9,0)],[3.5,(.9,0)],[3.7,(0,.1)]],brow=[[0,(-.3,-.9)],[2.7,(-.2,-.7)],[2.9,(1,1)],[3.6,(1,1)],[3.9,(-.2,-.6)]],wide=[[2.7,.2],[2.9,1],[3.6,1],[3.8,.3]],hands=HANDS['flail']),
  f=fry(look=[[0,(-.6,0)],[.6,(-.6,0)],[1.0,(.9,0)]],yaw=[[.6,-14],[1.1,30]]),who=dict(d=P(1.25,1.0,0,.9,lean=lambda t:(5,0),look=at(lambda t:at6(t)),face={'puzzled':[[1.2,0],[1.6,1.]],'bored':[[0,.8],[1.4,.3]]},hands=hands(L=H((.20,.18,-.32),(0,.8,-.5),(-1,0,0),18),R=H([[0,(.20,.18,-.32)],[1.8,(.20,.18,-.32)],[2.3,(.18,.40,-.05)],[4.6,(.10,.42,-.05)],[5.2,(.10,.42,-.05)]],[[0,(0,.8,-.5)],[2.3,(-.1,1,-.1)]],(-.4,0,-1),[[0,18],[2.3,40]])))),
  cam=C(line([[0,(.10,-.56,1.07)],[.8,(.14,-.56,1.07)],[1.6,(.46,-.56,1.07)],[3.3,(1.02,-.56,1.07)],[5.0,(1.48,-.56,1.07)],[6,(1.70,-.56,1.07)]]),line([[0,(.10,.30,1.130)],[.8,(.14,.30,1.130)],[1.6,(.46,.30,1.130)],[3.3,(1.02,.30,1.130)],[5.0,(1.48,.30,1.130)],[6,(1.70,.30,1.130)]]),33,'n',11.),key=.6),
 dict(id='S07',s=7.0,board=[1.0,5.3],name='The receipt',size='Two-shot, locked off',set='pass',vo=[('b1',.95),('d3',2.9),('b2',4.85)],what='"Is it on the receipt?" "...Yeah." "Then catch it."',
  who=dict(b=P(1.60,1.02,-14,.2,look=at([[0,(1.2,-1.,1.22)],[.5,(1.2,-1.,1.22)],[.9,(1.1,.9,1.62)],[2.6,(1.1,.9,1.62)],[3.0,(1.62,-1.5,1.55)],[4.4,(1.62,-1.5,1.55)],[4.8,(1.1,.9,1.62)]],[[0,.8],[2,.75]]),face={'bored':.55,'eyes_right':[[.5,0],[.9,.5],[2.7,.5],[3.0,0],[4.5,0],[4.8,.6]]},blinks=[2.75,6.3],hands=hands(L=H((.25,-.02,-.30),(-.5,.75,-.35),(-.75,-.5,0),30,pole=(1,-.45,-.1)),R=H((.25,-.02,-.30),(-.5,.75,-.35),(-.75,-.5,0),30,pole=(1,-.45,-.1)))),
   d=P(1.04,1.02,14,1.3,look=at([[0,(1.9,-.2,1.0)],[.8,(1.9,-.2,1.0)],[1.2,(1.6,.9,1.55)],[5.9,(1.6,.9,1.55)],[6.2,(1.9,-.6,.9)]],.9),face={'puzzled':[[0,.8],[2.2,.8],[2.8,.4],[5,.6]],'eyes_left':[[1,0],[1.3,.4]]},hands=hands(L=H((.20,.20,-.32),(0,.8,-.5),(-1,0,0),18),R=H((.21,.16,-.33),(0,.8,-.5),(-1,0,0),18)))),
  cam=C((1.31,-.62,1.28),(1.31,1.0,1.485),41,(1.32,.92,1.55),5.),key=.8),
 dict(id='S08',s=7.0,board=[1.5,4.25],name='A whole life',size='Floor level, handheld',set='floor',tables=[0,1,2],vo=[('n5',.55)],what='Giant shoes, a mop. "Not today! I have a whole life! Probably!"',door=0.,
  n=dict(at=at8,ground=0.,yaw=yaw8,run=1.,face={'ee':.25,'big':[[3.8,0],[4.0,1.],[4.5,1.],[4.7,0]]},look=[[0,(0,.1)],[1.0,(-.8,.6)],[1.6,(.8,.7)],[2.4,(0,.2)],[3.6,(.9,.2)],[4.4,(0,.1)]],brow=(.8,.8),wide=.8,hands=HANDS['flail'],poles=None),
  who=dict(b=dict(clip='07_01',t0=.3,time=.42,at=(.42,-.30),yaw=0,face={}),d=dict(clip='07_01',t0=.75,time=.42,at=(-.42,-.62),yaw=0,face={}),c=P(-.50,-2.75,120,.5),s=P(.62,-3.75,200,1.5)),mop=mop8,
  cam=C(lambda t:(.35*at8(t-.15)[0]+.03,at8(t)[1]-.40,.080),lambda t:(.75*at8(t-.08)[0],at8(t)[1],.105),25,'n',9.,shake=.006,roll=lambda t:2.2*sin(t*2.3)),key=1.5,exposure=.3),
 dict(id='S09',s=6.0,board=[1.0,3.6],name='Not even paid for',size='Low wide, whip pan',set='floor',tables=[0,1],vo=[('b3',.45)],what='Brenda dives. The door closes. Nug fits.',door=[[0,-1.30],[1.2,-1.20],[3.80,-.03],[3.95,0],[4.16,0],[4.22,-.10],[4.34,.0],[4.42,-.04],[4.55,0]],
  n=dict(at=RUN9,ground=0.,yaw=yaw9,run=1.,face={'ee':.5},brow=(.8,.8),wide=1.,hands=HANDS['flail']),
  who=dict(b=P(2.08,-3.10,math.degrees(math.atan2(DD.x,-DD.y)),.2,lean=0.,fling=fling,look=at(lambda t:RUN9(t),.8),face={'fierce':1.},hands=hands(L=H(lambda t:(.16+.03*sin(t*9),.12,.50),(.0,.1,1),(0,1,0),6,pole=(1,0,0)),R=H(lambda t:(.12+.03*sin(t*9+2),.12,.54),(.0,.1,1),(0,1,0),6,pole=(1,0,0))))),
  cam=C((-1.38,-3.35,.17),[[0,(.35,-5.2,.42)],[1.2,(.10,-5.2,.36)],[2.30,(-.05,-5.2,.32)],[2.62,(-1.40,-5.2,.24)],[3.0,(-1.29,-5.2,.13)],[6,(-1.29,-5.2,.13)]],[[0,25],[2.55,25],[3.0,60],[6,64]],'n',9.,shake=[[0,.002],[1.15,.002],[1.2,.018],[1.5,.002],[2.6,.0008],[4.1,.0008],[4.17,.010],[4.6,.0005]]),key=.35,exposure=.3),
 dict(id='S10',s=7.0,board=[.9,6.4],name='Freedom',size='Wide, crane up and back',set='lot',facade=True,vo=[('n6',.15),('n7',3.0)],what='Sunset. Parking lot. "Freedom." "It smells like... parking."',
  n=dict(at=(-1.30,-9.2,G0),yaw=[[0,0],[2.4,0],[2.9,14],[3.6,-12],[4.3,0]],lean=[[0,-4],[1.0,-14],[2.2,-10],[3.0,0]],face={'smile':[[0,.7],[2.3,.9],[2.9,0]]},hands=mixh((0,'wide'),(2.7,'idle'),(4.6,'shrug')),lid=[[0,.1],[.5,.95],[1.15,.95],[1.4,.1],[3.0,.35],[3.6,0]],look=[[0,(0,.4)],[2.6,(0,.3)],[3.2,(-.7,0)],[3.9,(.7,0)],[4.5,(0,.2)]],brow=(.7,.4),wide=.4,sq=[[0,1],[.9,1.12],[1.3,1.0]]),
  cam=C(lambda t:lerp((-1.34,-9.62,.055),(-1.0,-14.6,2.4),crane(t)),lambda t:lerp((-1.30,-9.2,.052),(-.65,-5.2,1.30),crane(t)**1.5),lambda t:38-10*crane(t),'n',9.),key=.12,rimk=.1,exposure=.1),
 dict(id='S11',s=8.0,board=[2.3,6.0],name='Cousin',size='Two-shot, low',set='lot',vo=[('n8',1.35),('g1',3.80),('n9',4.75)],what='"A bird! I\'m a bird!" "Cousin!" "COUSIN!"',
  n=dict(at=hop([[0,L0],[5.55,L0],[6.1,L1],[8,L1]],(1.5,.28,.03),(2.6,.30,.04),(5.55,.55,.06)),ground=G0,yaw=[[0,120],[.4,120],[.9,82],[5.6,82],[6.1,60],[8,60]],lean=[[0,0],[.9,-14],[5.4,-14],[6.1,4]],face={'smile':[[1.0,0],[1.3,1.]],'big':[[.3,0],[.6,.6],[1.2,0]]},hands=mixh((0,'idle'),(.5,'cheeks'),(1.4,'cheer'),(2.5,'wide'),(4.0,'clasp'),(4.8,'cheer'),(6.0,'wide')),look=(.1,.8),brow=(1.,.5),wide=1.),
  g=dict(at=land,yaw=[[0,-60],[1.1,-112]],fly=lambda t:t*2*pi*3.6 if t<1.32 else None,pitch=[[0,-.45],[1.0,-.25],[1.5,0],[2.2,.10],[8,.12]],nod=[[1.3,0],[1.9,.9],[3.5,.9],[3.8,.3],[4.9,.5],[8,.95]],tilt=[[1.6,0],[2.0,.5],[2.7,.5],[2.9,-.4],[3.6,0],[5.6,0],[6.2,.35]],turn=0.,sq=[[1.05,1],[1.18,.90],[1.4,1.03],[1.6,1]]),
  cam=C([[0,(-.76,-8.52,.10)],[8,(-.72,-8.62,.10)]],[[0,(-.68,-9.6,.158)],[8,(-.65,-9.6,.148)]],40,(-.80,-9.36,.1),13.),key=1.3,rimk=1.4),
 dict(id='S12',s=8.0,board=[2.2,6.9],name='One question',size='Over the shoulder',set='lot',vo=[('g2',.12),('n10',3.78),('g3',6.35)],what='"How much of you is actually chicken?" "Like... forty percent?" "Eh. Good enough."',
  n=dict(at=(-.93,-9.50,G0),yaw=[[0,96],[3.6,96],[4.0,128],[6.2,128],[6.6,104]],lean=-12,face={'smile':[[0,.6],[5.6,.6],[6.3,.1]]},hands=mixh((0,'clasp'),(4.4,'shrug'),(6.0,'idle')),look=[[0,(0,.7)],[3.9,(-.2,.8)],[4.6,(.3,.9)],[5.6,(-.2,.7)]],brow=(.8,.6),wide=.5),
  g=dict(at=rel(GP,.05,.03,0),yaw=-92,pitch=[[0,.42],[1.0,.50],[3.4,.68],[6,.74],[8,.88]],nod=[[0,.1],[1.2,-.1],[3.4,-.55],[8,-.75]],tilt=[[0,0],[.9,0],[1.3,.45],[3.3,.45],[4.2,-.35],[6.2,-.35],[6.45,.25],[8,0]],turn=[[0,.10],[4,.22],[6.2,.22],[6.6,.0]],lid=[[0,.12],[3.6,.12],[4,.30],[6.2,.30],[6.6,.42],[7.7,.10]],quack=[[7.72,0],[7.98,1.25]]),
  cam=C([[0,(-1.21,-9.54,.045)],[8,(-1.17,-9.54,.045)]],[[0,(-.68,-9.60,.165)],[8,(-.69,-9.60,.120)]],33,lambda t:(-.74,-9.59,.19),8.),key=.6,rimk=1.),
 dict(id='S13',s=5.0,board=[2.9],name='Roomier',size='Wide, locked off',set='lot',vo=[('n11',1.72)],what='The gull, rounder. From inside: "Okay. Roomier than the box."',
  g=dict(at=lambda t:(-.62,-9.6,G0-.105-.034*(1-S((t-.45)/.35))),sit=1.,yaw=-128,fat=lambda t:.42+.52*S((t-.45)/.35)+(.13*sin(t*24)*(1 if 1.75<t<2.2 or 2.6<t<4.0 else 0))+.10*sin(t*20)*math.exp(-max(0,t-.8)*4)*(t>.8),gulp=line([[0,0.],[.10,.0],[.62,1.],[.63,1.4],[5,1.4]]),nod=[[0,-.7],[.55,-.5],[.9,.1],[1.7,.1],[1.95,.75],[3.7,.75],[4.1,0]],turn=[[0,0],[1.8,0],[2.1,-.35],[3.8,-.35],[4.15,-1.6]],tilt=[[1.8,0],[2.1,.3],[3.8,.3],[4.1,0]],quack=[[1.02,0],[1.10,.8],[1.36,.55],[1.48,0]],lid=[[0,.7],[.6,.6],[.9,.12],[4.2,.12]],sq=[[.98,1],[1.08,1.05],[1.4,1]],blinks=[2.4,4.45]),
  cam=C((-.60,-8.15,.27),(-.60,-9.6,.20),46,(-.62,-9.72,.3),8.),key=.65,rimk=1.,sky=.85),
]
START={};_t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=_s['s']
TOTAL=_t
