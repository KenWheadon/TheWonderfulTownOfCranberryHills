"""ARM'S LENGTH. 24 pictures a second, metres and seconds. m Business Meh, t Todd, b the man with the coffee, k the trucker, f a shopper. The store: the counter faces -Y."""
import math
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
def halt(t1,t2,line=None):
    """walks, then stops: the foot that is down at t1 stays where it is, the legs come to a stand by t2"""
    I=Matrix.Identity(3)
    def post(t,s,G,P):
        if t<=t1: return
        G1,P1=s.solve(t1); foot=min(('LeftFoot','RightFoot'),key=lambda b:P1[b].z); w=(t-t1)/(t2-t1); w=max(0,min(1,w)); w=w*w*(3-2*w)
        for S_ in('Left','Right'):
            for b in('UpLeg','Leg','Foot','ToeBase'):
                b=S_+b; G[b]=G[b].to_quaternion().slerp(I.to_quaternion(),w).to_matrix(); p=s.parent[b]; P[b]=P[p]+G[p]@(s.head[b]-s.head[p])
        d=P1[foot]-P[foot]; d.z=min(d.z*(1-w)+w*(s.head[foot].z-P[foot].z),9)
        for b in P: P[b]=P[b]+d
    return post
def at(p,w=.95): return lambda t:(V(ev(p,t)),ev(w,t))
def C(at,look,lens,focus,fstop=5.6,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def TR(x,y,z,yaw=0,p=0,r=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(p),4,'X')@Matrix.Rotation(math.radians(r),4,'Y')
still=lambda *a:(lambda t,R,M=TR(*a):M)
def sob(t0,t1,a=6.,b=4.2,base=2.):
    """shoulders going"""
    return lambda t:(ev(base,t)+(a*abs(sin(t*b*pi/2)) if t0<t<t1 else 0),1.5*sin(t*3.1))
SAD=dict(sad=1.,frown=1.,flat=1.); SMUG=dict(sad=.12,perk=.7,smile=.15,angry=.25)
DESK=dict(L=H((.20,.30,-.30),grip=10),R=H((.20,.30,-.30),grip=10))
R_={}
def flood(level):
    def h(X,Y,t):
        from slime import lumps
        return ev(level,t)*(1+.05*lumps(X,Y,t*1.6,.16))+.012*lumps(X,Y,t*3,.5)
    return h
def creep(y0,v,x0=.35,vx=.55,top=.05):
    """slime that runs along the floor from under him to the counter"""
    import numpy as np
    from slime import lumps
    def h(X,Y,t):
        n=sum((.5/k)*np.sin(X*(5+4*k)+k*1.9) for k in(1,2,3)); f=y0+v*max(0,t); d=np.minimum(f-Y+.16*n,(x0+vx*max(0,t)+.10*np.sin(Y*7+t))-np.abs(X-.04*np.sin(Y*5))); d=np.minimum(d,Y+2.9+vx*t); return np.where(d>0,(top*.45+top*np.exp(-((f-Y)/.25)**2))*np.sqrt(np.clip(d/.07,0,1))*(1+.3*lumps(X,Y,t*3,.5)),0)
    return h
# ---- where things are. The counter's front is y=0 and Todd is behind it at y 1.15. The yellow line is six feet away, y -1.83.
TY=1.15; MY=-2.02; CT=.90; FL=.46; UP=.10; DY=-1.60; OY=-2.62
FULL=[(-5.2,5.2,-7.,2.98)]
pond=lambda level=FL,b=FULL[0],res=.05:dict(b=b,z=0.,res=res,h=flood(level))
REST=dict(L=H((.24,.34,-.36),(-.5,1,-.12),(0,0,-1),8),R=H((.24,.34,-.36),(-.5,1,-.12),(0,0,-1),8))
def T_(y=TY,z=0,**k):
    d=P(0,y,0,.3,lean=lambda t:(5+.5*sin(t*1.7),0),z=z,blinks=[],face=dict(bored=.3),hands=hands(**REST)); d.update(k); return d
LIMP=dict(R=H((.20,.10,-.44),(.05,.55,-1.),(-1,0,0),62),L=H((.22,.06,-.46),(0,.3,-1),(-1,0,0),22))
def M_(y=MY,yaw=180,**k): d=P(0,y,yaw,.2,face=dict(SMUG),hands=hands(**LIMP)); d.update(k); return d
def held(w='m',S_='Right',roll=0,flip=0):
    """the grabber in somebody's fist"""
    return lambda t,R:R.A[w].grip(S_,t)@Matrix.Rotation(pi+math.radians(flip),4,'Z')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Translation((0,0,.035))
GR=('grabber',held(),{})
def Q_(b=(.10,-3.05),k=(-.05,-3.95),f=(.15,-4.85),**kw):
    """the queue: the man with the coffee, the trucker, a shopper"""
    o=dict(b=P(*b,180,.5,face=dict(bored=.4),hold=dict(Right='mug'),hands=hands(R=H((.12,.30,-.16),(-.35,1,.15),(-1,0,0),62),L=H((.22,.05,-.46),(0,.3,-1),(-1,0,0),22)),look=lambda t:(R_['A']['m'].mouth(t) if 'm' in R_['A'] else V((0,0,1.4)),.6)),
     k=P(*k,180,1.1,face=dict(bored=.5),hands=hands(L=H((.22,.05,-.46),(0,.3,-1),(-1,0,0),22),R=H((.22,.05,-.46),(0,.3,-1),(-1,0,0),22))))
    if f: o['f']=P(*f,180,1.7,face=dict(bored=.5))
    o.update(kw); return o
def COVER(q):
    lo=(.22,.05,-.46); up=(.018,.445,-.055); q['b']['hands']=hands(R=H((.12,.30,-.16),(-.35,1,.15),(-1,0,0),62),L=H([(0,lo),(.5,lo),(1.05,(.02,.41,.02)),(1.25,up),(9,up)],[(0,(0,.3,-1)),(.5,(0,.3,-1)),(1.05,(-.9,.4,0)),(9,(-.95,.30,-.06))],[(0,(-1,0,0)),(.5,(-1,0,0)),(1.05,(0,0,-1)),(9,(0,0,-1))],16)); return q
WET=lambda x=.75,y=-1.05,yaw=-14:('wet',still(x,y,0,yaw),{})
def bob(x,y,z,yaw,p=0.,vx=0.,vy=0.,tip=9):
    return lambda t,R:TR(x+vx*t,y+vy*t,z+.025*sin(t*2.2+p),yaw+10*sin(t*.9+p),tip*sin(t*1.7+p),tip*.7*sin(t*1.3+p+1))
MID=lambda w,dz=0,dx=0:(lambda t:R_['A'][w].mouth(t)+V((dx,0,dz)))
AF=dict(set='store')        # after the counter has come to him
NEAR=dict(set='store',float=lambda t:(DY,UP+.006*sin(t*2.),.5*sin(t*1.4)))
TN=lambda **k:T_(TY+DY,UP,**k)
from reach import aim, LEN
CTN=CT+UP; TIP=.936; _pk=[0]
def POCK(t):
    if _pk[0]: return V((-.10,-1.80,1.37))   # asked for while Meh is still being posed
    _pk[0]=1
    try: return R_['A']['m'].point('Spine2',R_['A']['m'].p.pock,t)
    finally: _pk[0]=0
RST=aim((.02,-1.20,CTN+.028),(-.90,-1.33,CTN+.028),90)
def blend(A,B,u):
    p,q,_=A.decompose(); r,w,_=B.decompose(); return Matrix.Translation(p.lerp(r,u))@q.slerp(w,u).to_matrix().to_4x4()
def LAY(t,R,t0):
    M=held()(min(t,t0),R); u=min(1,max(0,(t-t0)/.24)); B=blend(M,RST,u*u*(1.6-.6*u)); w=t-t0-.24; B.translation.z+=.022*abs(sin(w*16))*math.exp(-w*9) if w>0 else 0; return B
def PICK(t,R): return blend(RST,held('t')(t,R),S((t-1.38)/.30))
def REACH(fn,back=False):
    """Todd's right hand on the handle, along the tube"""
    def d(t): p,q=fn(t); v=(V(q)-V(p)).normalized(); return v if back else V((-v.x,-v.y,v.z))
    return H(lambda t:V(fn(t)[0])-(V(fn(t)[1])-V(fn(t)[0])).normalized()*.085,lambda t:d(t),(-1,0,0),64,pole=(.8,-.2,-.8),world=True)
def AIM(fn): return lambda t,R:aim(R.A['t'].grip('Right',t).translation+V((0,0,.012)),V(fn(t)[1])+V((0,0,-.024)))
def back(q,d=(.12,.985,.06)): return V(q)+V(d).normalized()*TIP      # where the hand is for a tip at q
def CLAW25(t):
    w=1-S((t-.1)/2.5); q=POCK(t)+V((.05*w,.36*w,.15*w+.022))+V((.004*sin(t*21),0,.004*sin(t*17)))*(1-w*.5); return back(q),q
def CLAW27(t):
    u=S((t-.45)/.9); q=POCK(t)+V((.05*u,.05*u+.16*S((t-1.2)/1.1),.022+.150*u+.03*S((t-1.2)/1.1))); return back(q),q
def SCAN_H(t0,k=1.):
    """the scanner comes up from under the counter and points at his own name tag"""
    u=lambda t:S((t-t0+.55)/.6) if t0>0 else 1.
    return H(lambda t:V((.30,.26,-.52)).lerp(V((.13,.37,.05)),u(t)),lambda t:V((0,1,-.1)).lerp(V((-.62,-.66,.12)),u(t)),lambda t:V((-1,0,0)).lerp(V((.70,-.70,0)),u(t)),62,pole=(1.,-.1,-.5))
def SCAN(t,R): return held('t')(t,R)
STOP=V((0,-.30,1.07))
def LUNCH(t): return STOP+V((0,-1.15,.04))*(1-S((t-.25)/2.0))+V((0,0,.006*sin(t*5)))*(t<3)
HAND0=V((.20,STOP.y-3*TIP+.004,1.24))
def CHP(i): return HAND0.lerp(STOP+V((0,-.02,0)),i/3)
def CHAIN(t,i): o=LUNCH(t)-STOP; return aim(CHP(i)+o,CHP(i+1)+o)
SHOTS=[
 dict(id='S01',s=3.8,name='NEXT IN LINE',size='wide',board=[2.6],set='store',tail=True,what='Mega Mart, the returns desk. Past the queue struts Business Meh, a giant hairless cat in a pinstripe suit, dangling a grabber. A WET FLOOR sign stands on a floor that is perfectly dry.',title=(.7,3.3),
  who=dict(m=dict(clip='07_01',t0=.05,time=.80,at=(-.55,-5.6),yaw=180,t_face=1.2,lean=lambda t:(-7,8*sin(t*4.6)),look=at((0,1.2,1.55),.7),face=dict(SMUG)),t=T_(),**Q_(b=(.55,-3.3),k=(.60,-4.3),f=(.50,-5.2))),props=[GR,WET(yaw=166)],
  cam=C([(0,(-.95,2.45,2.0)),(3.8,(-.75,2.25,1.90))],[(0,(.12,-2.2,1.0)),(3.8,(.12,-2.0,1.03))],25,'m',5.6)),
 dict(id='S02',s=1.7,name='TODD',size='medium close-up',board=[.7],set='store',far=False,what='Todd, the returns clerk. Todd: "Next."',vo=[('t1',.35)],who=dict(t=T_(look=at((0,-2,1.5),.6))),
  cam=C((.18,-.62,1.50),(.02,1.1,1.47),50,'t',4.)),
 dict(id='S03',s=1.9,name='THE LINE',size='low close-up',board=[1.2],set='store',what='Two bare paws walk up and stop exactly at the yellow line. It says WAIT HERE.',who=dict(m=dict(clip='07_01',t0=.05,time=[(0,.05),(1.05,1.35),(1.25,1.42),(1.9,1.44)],at=(.20,-3.88),yaw=180,t_face=1.2,lean=3,face={},plant=True,post=halt(.9,1.45)),**Q_()),tail=True,
  cam=C((.95,-.62,.19),(.0,-2.02,.19),44,(0,-2.0,.05),4.)),
 dict(id='S04',s=3.3,name='BUSINESS',size='medium shot',board=[.75,2.2],set='store',what='Meh: "Business. I\'m returning this." The thing hangs from his paw.',vo=[('m1',.25),('m2',1.45)],who=dict(m=M_(look=at((0,1.1,1.55),.8)),**Q_()),props=[GR],
  cam=C((.50,.45,1.50),(.02,-2.0,1.34),36,'m',4.)),
 dict(id='S05',s=2.1,name='THE REACHER',size='close-up',board=[1.],set='store',far=False,what='It is a grabber, for reaching things that are out of reach. The tag: THE REACHER. NEVER REACH AGAIN. $9.99.',props=[('grabber',lambda t,R:Matrix.Translation((0,-1.7,1.05))@Matrix.Rotation(math.radians(-90+3*sin(t*2.6)),4,'Z')@Matrix.Rotation(math.radians(-8+2*sin(t*2.1)),4,'X'),{'jaw':lambda t:.5+.0*t})],
  cam=C([(0,(.46,-2.72,.97)),(2.1,(.46,-2.66,.965))],(.46,-1.7,.985),46,(.30,-1.7,.97),6.3)),
 dict(id='S06',s=2.2,name='REASON FOR RETURN',size='medium close-up',board=[1.],set='store',far=False,what='Todd: "Reason for return?"',vo=[('t2',.10)],who=dict(t=T_(look=at((0,-2,1.62),.7))),
  cam=C((-.22,-.45,1.49),(.0,1.1,1.50),53,'t',4.)),
 dict(id='S07',s=2.2,name='YOU HAVE TO HOLD IT',size='close-up',board=[.9],set='store',what='Meh is appalled: "You have to HOLD it!"',vo=[('m3',.25)],who=dict(m=M_(look=at((0,1.1,1.5),.8),lean=[(0,(2,0)),(.3,(-3,0)),(.55,(9,0)),(1.7,(9,0)),(2.2,(4,0))],face=dict(sad=.5,angry=.5,shock=[(0,0),(.3,.6),(2.2,.4)],perk=[(0,.7),(.4,0)],flat=[(0,0),(.4,.6)])),**Q_()),props=[GR],
  cam=C((.22,-.70,1.58),(.0,-2.0,1.54),50,'m',3.5)),
 dict(id='S08',s=2.2,name='ON THE COUNTER',size='medium shot',board=[1.],set='store',far=False,what='Todd: "On the counter, please."',vo=[('t3',.10)],who=dict(t=T_(look=at([(0,(0,-2,1.45)),(.4,(0,-2,1.45)),(.7,(.1,.3,.9)),(1.4,(.1,.3,.9)),(1.8,(0,-2,1.45))],.8))),
  cam=C((.0,-1.35,1.36),(.0,1.1,1.25),42,'t',4.5)),
 dict(id='S09',s=2.8,name='SIX FEET',size='his point of view',board=[2.3],set='store',far=False,what='What Meh sees. The counter slides away down a tunnel. A caption measures it: DISTANCE TO COUNTER, 6 FEET.',who=dict(t=T_(look=at((0,-2,1.62),.7))),props=[WET()],cap=[('DISTANCE TO COUNTER: 6 FEET',.9,2.75,'c')],
  cam=C(lambda t:V((0,-1.95-1.0*S((t-.3)/1.9)*0-1.1*S((t-.3)/1.9),1.62)),(0,.3,1.18),lambda t:38*((1.95+0+1.1*0)/1.95)*(1-.42*S((t-.3)/1.9)),(0,.3,1.1),8.)),
 dict(id='S10',s=4.6,name='SO FAR',size='side view, locked',board=[1.6,3.4],set='store',what='He lifts his arm. It goes up an inch. It shakes. It gives up. "It\'s so FAR!"',vo=[('m4',2.75)],cap=[('6 FEET',.2,4.4,'side')],
  who=dict(m=M_(look=at((0,.3,1.1),.8),lean=[(0,(2,0)),(1.0,(2,0)),(1.6,(7,0)),(2.3,(7,0)),(2.6,(-2,0)),(4.6,(3,0))],hands=hands(L=LIMP['L'],R=H(lambda t:V((.20,.10,-.44)).lerp(V((.20,.18,-.41)),S((t-.9)/.6)*(1-S((t-2.3)/.2)))+V((0,0,.006*sin(t*60)*(1.5<t<2.3))),(.05,.55,-1.),(-1,0,0),62)),face=dict(sad=[(0,.2),(2.3,.4),(2.8,1)],angry=[(0,.2),(1.4,.9),(2.3,.9),(2.7,0)],frown=[(2.4,0),(2.9,1)],perk=[(0,.7),(2.3,.7),(2.6,0)],flat=[(2.3,0),(2.7,1)])),t=T_(look=at((0,-2,1.62),.7)),b=Q_()['b']),props=[GR,WET(yaw=-60)],
  cam=C((-4.75,-.62,1.18),(0,-.62,1.10),29,(0,-1.2,1.2),8.)),
 dict(id='S11',s=2.5,name='COMPANY POLICY',size='medium close-up',board=[1.2],set='store',far=False,what='Todd: "I can\'t come around the counter."',vo=[('t4',.12)],who=dict(t=T_(look=at((0,-2,1.62),.7))),
  cam=C((.18,-.62,1.50),(.02,1.1,1.47),50,'t',4.)),
 dict(id='S12',s=1.9,name='THE MAN WITH THE COFFEE',size='medium close-up',board=[1.4],set='store',what='Behind Meh, a man who has met him before quietly puts a hand over his coffee.',
  who={k:v for k,v in COVER(Q_(b=(.10,-3.05),k=(-.35,-3.9),f=(.55,-4.7))).items()},cam=C((-.25,-1.62,1.46),(.08,-3.05,1.24),42,'b',3.5)),
 dict(id='S13',s=2.0,name='HERE IT COMES',size='extreme close-up',board=[1.4],set='store',what='One enormous eye fills up. The lip goes.',who=dict(m=M_(look=at((0,1.1,1.5),.8),face=dict(sad=1,frown=[(0,.3),(1.2,1)],pout=[(.4,0),(1.2,.8)],flat=1.))),weep=dict(cry=[(0,.0),(2.,.9)],snot_=[(.6,0),(2.,.35)],hang=.03),
  cam=C([(0,(.16,-1.00,1.68)),(2.,(.14,-1.10,1.67))],MID('m',.07,.03),75,'m',4.)),
 dict(id='S14',s=4.2,name='BUSINESS IS BAD',size='close-up',board=[1.4,3.0],set='store',what='He cries. A very great deal comes out. A bubble the size of a melon goes up and pops.',sobs=(.2,4.2),who=dict(m=M_(look=at((0,.6,2.3),.7),lean=sob(.2,4.2,7.,4.2,-4.),face=dict(SAD,gape=[(0,.2),(.3,1.),(1.2,.8),(1.5,1.05),(2.4,.7),(2.7,1.05),(4.2,.9)],blink=[(0,0),(.3,.9)])),b=Q_()['b'],k=Q_()['k']),
  weep=dict(cry=1.4,snot_=1.,hang=[(0,.10),(4.,.55)],bubble=[dict(r=[(.4,.004),(1.6,.05),(2.5,.13)],pop=2.6,side=1)],jet=[(2.5,0),(2.7,1),(4.2,1)],jetv=(2.2,.8)),cam=C([(0,(.34,-.66,1.60)),(4.2,(.28,-.90,1.58))],MID('m',-.03),42,'m',4.5)),
 dict(id='S15',s=2.4,name='WET FLOOR',size='low shot',board=[1.3],set='store',far=False,what='It crosses the yellow line and runs down the store to the counter. The WET FLOOR sign is now correct.',props=[('wet',lambda t,R:TR(.75,-1.05,.0+.03*S((t-1.5)/.6),-14+3*sin(t*3)*S((t-1.2)/.4),2.5*sin(t*4)*S((t-1.2)/.4)),{})],sheets=[dict(b=(-2.4,2.4,-3.,.04),z=0.,res=.03,h=creep(-1.9,.95,.45,.62))],
  cam=C((-.05,-2.85,.44),(.42,-.6,.36),30,(.7,-1.1,.35),5.6)),
 dict(id='S16',s=2.3,name='NO WHINING',size='medium shot',board=[1.4],set='store',far=False,what='The level climbs the front of the counter, up to the words NO WHINING. Todd does not look down.',who=dict(t=T_(look=at((0,-2,1.62),.7))),sheets=[pond([(0,.18),(2.3,.50)],(-4.,4.,-2.4,2.9))],
  cam=C((.55,-1.95,1.02),(.40,.6,.86),31,(.6,.1,.7),6.3)),
 dict(id='S17',s=5.0,name='THE COUNTER COMES TO HIM',size='side view, locked',board=[.8,2.4,4.6],set='store',what='The counter floats. It drifts six feet across the store with Todd behind it, and docks against Meh. Ding. The queue floats out the other way.',
  float=lambda t:(DY*S((t-.5)/3.6)-.03*math.exp(-max(0,t-4.05)*5)*sin(max(0,t-4.05)*22)*(t>4.05),UP+.02*sin(t*2.4)*S(t),1.6*sin(t*1.9)*S(t)*(1-.6*S((t-4)/.6))),
  who=dict(m=M_(look=at((0,.6,1.4),.7),lean=sob(0,2.6,5.,4.2,3.),face=dict(sad=[(0,1.),(2.6,1),(4.3,.3)],flat=[(0,1),(2.8,1),(3.6,0)],perk=[(2.8,0),(3.8,1)],gape=[(0,.9),(1.3,.7),(2.2,.8),(2.8,0)],blink=[(0,.8),(2.4,.8),(2.8,0)])),
   t=T_(TY,UP,path=lambda t:(0,TY+DY*S((t-.5)/3.6),2*sin(t*1.9)),look=at((0,-6,1.5),.5)),b=dict(Q_()['b'],z=.06,path=lambda t:(.10+.1*t,-3.05-.75*max(0,t-.2),180+14*sin(t*.8)+12*t))),props=[('grabber',held(),{}),('wet',bob(.95,-1.05,.20,-60,0,.12,-.12),{})],
  weep=dict(cry=[(0,1.3),(3,.8)],snot_=[(0,1.),(3,.7)],hang=[(0,.4),(3,.12)],floor=FL),sheets=[pond(FL,(-4.7,5.2,-7.,2.98))],cam=C((-4.75,-.75,1.25),(0,-.75,1.12),29,(0,-1.2,1.2),8.)),
 dict(id='S18',s=1.8,name='NEXT',size='close two-shot',board=[.9],what='Todd and Meh, one foot apart. Todd: "Next."',vo=[('t5',.45)],who=dict(m=M_(look=at((0,-.5,1.6),.8),face=dict(sad=.3,perk=.9,smile=.2)),t=TN(look=at((0,-2,1.72),.7))),weep=dict(cry=.8,snot_=.6,hang=.05,floor=FL),sheets=[pond()],
  cam=C((1.85,-1.26,1.66),(0,-1.26,1.52),33,(0,-1.1,1.45),6.3),**NEAR),
 dict(id='S19',s=2.6,name='HE PUTS IT DOWN',size='medium shot',board=[.7,2.0],what='Meh, at once a professional again: "Business." He lets go of the grabber. It falls onto the counter.',vo=[('m5',.3)],who=dict(m=M_(look=at([(0,(0,-.5,1.6)),(1.3,(0,-.5,1.6)),(1.6,(.1,-1.4,1.)),(2.6,(0,-.5,1.6))],.8),face=dict(SMUG),hands=hands(L=LIMP['L'],R=H([(0,(.18,.30,-.10)),(1.3,(.18,.34,-.08)),(2.6,(.18,.30,-.12))],(.0,1,.40),(-1,0,0),[(0,62),(1.35,62),(1.55,10)])))),weep=dict(cry=.8,snot_=.6,hang=.05,floor=FL),sheets=[pond()],
  props=[('grabber',lambda t,R:LAY(t,R,1.45),{})],cam=C((.85,-.25,1.68),(-.05,-1.75,1.30),33,'m',5.),**NEAR),
 dict(id='S20',s=2.0,name='DO YOU HAVE A RECEIPT',size='medium close-up',board=[.9],far=False,what='Todd: "Do you have a receipt?"',vo=[('t6',.15)],who=dict(t=TN(look=at((0,-2,1.5),.8))),sheets=[pond()],cam=C((-.20,-2.15,1.60),(0,-.45,1.57),52,'t',4.),**NEAR),
 dict(id='S21',s=2.1,name='IN MY POCKET',size='close-up',board=[1.1],what='Meh: "It\'s in my pocket."',vo=[('m6',.2)],who=dict(m=M_(look=at([(0,(0,-.5,1.6)),(.8,(0,-.5,1.6)),(1.2,(.12,-1.5,1.1)),(2.1,(.12,-1.5,1.1))],.8),face=dict(sad=[(0,.1),(1,.5),(2,.9)],perk=[(0,.7),(1,.4),(1.8,0)],flat=[(1,0),(2,.7)]))),weep=dict(cry=.7,snot_=.5,hang=.04,floor=FL),sheets=[pond()],
  cam=C((.20,-.72,1.58),(-.0,-2.0,1.47),44,'m',3.5),**NEAR),
 dict(id='S22',s=2.3,name='FIVE INCHES',size='close-up',board=[1.4],what='His breast pocket. A corner of the receipt. His paw hangs just below. DISTANCE TO POCKET, 5 INCHES.',who=dict(m=M_(look=at((.12,-1.5,1.),.6),hands=hands(L=H((.10,.24,-.16),(-.9,.25,.35),(0,-1,0),25),R=LIMP['R']))),cap=[('DISTANCE TO POCKET: 5 INCHES',.4,2.25,'c')],sheets=[pond()],
  cam=C((-.05,-.95,1.42),(-.10,-1.9,1.31),58,(-.1,-1.82,1.36),5.),**NEAR),
 dict(id='S23',s=2.4,name='SO FAR AGAIN',size='extreme close-up',board=[1.6],what='Meh\'s eyes fill: "So... far."',vo=[('m7',.35)],who=dict(m=M_(look=at((0,-.4,1.9),.7),face=dict(sad=1,flat=1,frown=[(0,.4),(2,1)]))),weep=dict(cry=[(0,.5),(2.4,1.3)],snot_=.7,hang=[(0,.03),(2.4,.10)],floor=FL),sheets=[pond()],
  cam=C((.10,-1.10,1.62),MID('m',.04),58,'m',4.),**NEAR),
 dict(id='S24',s=2.8,name='CLICK CLICK',size='medium shot',board=[1.0,2.3],far=False,what='Todd looks at the level. Todd looks at the grabber. Todd picks it up. Click click.',who=dict(t=TN(look=at([(0,(1.2,-1.6,.5)),(.55,(1.2,-1.6,.5)),(.8,(.1,-1.3,1.)),(1.3,(.1,-1.3,1.)),(1.7,(-.2,-1.5,1.65)),(2.8,(-.2,-1.5,1.65))],.9),hands=hands(L=REST['L'],R=H([(0,(.24,.34,-.36)),(.8,(.24,.34,-.36)),(1.2,(.10,.44,-.34)),(1.35,(.10,.44,-.34)),(1.8,(.16,.32,-.18)),(2.8,(.16,.32,-.18))],[(0,(-.5,1,-.12)),(.8,(-.5,1,-.12)),(1.2,(0,1,-.1)),(1.4,(0,1,-.1)),(1.8,(.42,.32,.85)),(9,(.42,.32,.85))],[(0,(0,0,-1)),(.8,(0,0,-1)),(1.8,(-1,.1,0)),(9,(-1,.1,0))],[(0,8),(1.15,8),(1.3,64),(9,64)])))),
  props=[('grabber',lambda t,R:PICK(t,R),{'jaw':[(0,0),(1.95,0),(2.05,1),(2.18,0),(2.32,1),(2.45,0)]})],sheets=[pond()],cam=C((-.35,-2.35,1.50),(-.14,-.5,1.53),32,'t',5.),**NEAR),
 dict(id='S25',s=3.2,name='STEADY',size='close-up',board=[2.2],what='The claw crosses the last foot as if the pocket might go off.',who=dict(m=M_(look=at((-.35,-.7,1.98),.75),lean=-3,face=dict(eyes_down=.8,sad=.2,shock=.7,perk=.5)),t=TN(look=at((-.1,-1.8,1.25),.9),hands=hands(L=REST['L'],R=REACH(lambda t:CLAW25(t))))),props=[('grabber',AIM(lambda t:CLAW25(t)),{'jaw':[(0,.9),(2.7,.9),(3.1,.1)]})],sheets=[pond()],
  cam=C([(0,(.50,-1.06,1.44)),(3.2,(.42,-1.12,1.43))],(-.04,-1.72,1.40),42,(-.09,-1.78,1.38),5.),**NEAR),
 dict(id='S26',s=1.6,name='DO NOT BREATHE',size='extreme close-up',board=[.9],what='Meh holds his breath. His eyes cross.',who=dict(m=M_(look=at((0,-1.4,1.42),.5),lean=0,face=dict(full=[(0,.5),(1.6,1.)],shock=.8,perk=1.,eyes_down=.6,mm=.8),blinks=[])),sheets=[pond()],cam=C((.04,-1.04,1.64),MID('m',.05),62,'m',4.),**NEAR),
 dict(id='S27',s=2.4,name='EXTRACTION',size='close-up',board=[1.3],what='Out comes the receipt.',who=dict(m=M_(look=at((-.35,-.7,1.98),.75),lean=-3,face=dict(eyes_down=.8,full=[(0,1.),(1.2,1.),(1.5,0)],shock=.6,perk=.8)),t=TN(look=at((-.1,-1.7,1.25),.9),hands=hands(L=REST['L'],R=REACH(lambda t:CLAW27(t))))),props=[('grabber',AIM(lambda t:CLAW27(t)),{'jaw':.05}),('receipt',lambda t,R:Matrix.Translation(V(CLAW27(t)[1])+V((0,-.004,.012)))@Matrix.Rotation(pi+.10*sin(t*5)*S(t-.6),4,'Z'),{})],pocket=False,sheets=[pond()],
  cam=C((.42,-1.08,1.46),(-.03,-1.70,1.42),42,(-.09,-1.74,1.42),5.),**NEAR),
 dict(id='S28',s=3.0,name='IT WORKS',size='medium close-up',board=[.6,2.2],far=False,what='Todd reads the receipt. Todd looks at the grabber. Todd: "It works."',vo=[('t7',1.75)],who=dict(t=TN(look=at([(0,(.02,-1.0,1.42)),(.8,(.02,-1.0,1.42)),(1.1,(-.25,-.85,1.55)),(1.5,(-.25,-.85,1.55)),(1.8,(0,-2.,1.5)),(3,(0,-2.,1.5))],.95),hands=hands(L=H((.03,.42,-.06),(-.35,.9,.5),(-1,0,0),38),R=H((.24,.30,-.05),(0,.35,1),(-1,.1,0),64)))),
  props=[('grabber',held('t'),{'jaw':.0}),('receipt',lambda t,R:Matrix.Translation(R.A['t'].grip('Left',t).translation+V((0,-.02,.150)))@Matrix.Rotation(math.radians(8),4,'Z')@Matrix.Rotation(math.radians(14),4,'X'),{})],sheets=[pond()],cam=C((-.12,-1.85,1.58),(0,-.5,1.54),43,'t',4.),**NEAR),
 dict(id='S29',s=1.5,name='WORKS',size='insert',board=[1.2],far=False,what='Under REASON it says DOES NOT WORK. Todd stamps it: WORKS.',props=[('form',lambda t,R:Matrix.Translation((.05,DY+.30,CT+UP+.001)),{}),('ink',lambda t,R:Matrix.Translation((.05,DY+.29,CT+UP+.001))@Matrix.Rotation(.12,4,'Z'),{'on':.55}),('stamp',lambda t,R:Matrix.Translation((.05+.30*S((t-.75)/.3),DY+.29+.12*S((t-.75)/.3),CT+UP+.003+.30*(1-S(t/.45)**2)*(t<.45)+.26*S((t-.66)/.25)))@Matrix.Rotation(.12,4,'Z'),{})],set='store',float=lambda t:(DY,UP,0),
  cam=C((.05,DY+.02,1.52),(.05,DY+.31,1.0),50,(.05,DY+.30,1.),8.)),
 dict(id='S30',s=2.1,name='THAT ONE',size='close-up',board=[1.2],what='Meh\'s ears go up. "I want THAT one."',vo=[('m8',.4)],who=dict(m=M_(look=at((.1,-.6,1.55),.8),lean=[(0,(0,0)),(.4,(7,0)),(9,(7,0))],face=dict(perk=[(0,.2),(.3,1.)],shock=.35,smile=.3))),sheets=[pond()],cam=C((.18,-.72,1.60),(0,-2.0,1.56),50,'m',3.5),**NEAR),
 dict(id='S31',s=1.8,name='THE SAME ONE',size='medium close-up',board=[.8],far=False,what='Todd: "It\'s the same one."',vo=[('t8',.12)],who=dict(t=TN(look=at((0,-2,1.5),.8),hands=hands(L=REST['L'],R=H((.24,.30,-.05),(0,.35,1),(-1,.1,0),64)))),props=[('grabber',held('t'),{'jaw':.0})],sheets=[pond()],cam=C((-.20,-2.05,1.58),(0,-.45,1.54),50,'t',4.),**NEAR),
 dict(id='S32',s=2.3,name='COMES WITH A TODD',size='close-up',board=[1.2],what='Meh: "Yours comes with a TODD."',vo=[('m9',.15)],who=dict(m=M_(look=at((.0,-.5,1.55),.8),lean=[(0,(5,0)),(1.3,(5,0)),(1.6,(12,0)),(9,(12,0))],face=dict(perk=1.,smile=[(0,.2),(1.6,.8)],shock=.15))),sheets=[pond()],cam=C([(0,(.14,-.94,1.62)),(2.3,(.12,-1.08,1.60))],MID('m',.03),50,'m',3.5),**NEAR),
 dict(id='S33',s=2.4,name='TODD THINKS ABOUT IT',size='medium close-up',board=[1.3],far=False,what='Todd looks at his own name tag. He takes the scanner. Nobody has ever checked.',who=dict(t=TN(look=at([(0,(0,-2,1.5)),(.6,(0,-2,1.5)),(1.0,(.12,-1.0,1.40)),(2.4,(.12,-1.0,1.40))],[(0,.8),(.6,.8),(1.,.75),(9,.75)]),lean=[(0,(5,0)),(.6,(5,0)),(1.,(9,0)),(9,(9,0))],hands=hands(L=REST['L'],R=SCAN_H(1.4)))),props=[('scanner',lambda t,R:SCAN(t,R),{})],sheets=[pond()],cam=C((.06,-1.85,1.55),(.0,-.5,1.46),46,'t',4.),**NEAR),
 dict(id='S34',s=3.6,name='FLOOR MODEL',size='close-up',board=[.35,2.4],far=False,what='BEEP. Todd: "Floor model. No returns."',vo=[('t9',.60)],who=dict(t=TN(look=at([(0,(.12,-1.0,1.40)),(.45,(.12,-1.0,1.40)),(.7,(0,-2.,1.72)),(9,(0,-2.,1.72))],.75),hands=hands(L=REST['L'],R=SCAN_H(-1,.9)))),beep=.25,props=[('scanner',lambda t,R:SCAN(t,R),{})],sheets=[pond()],cam=C((.08,-1.92,1.62),(.02,-.5,1.55),46,'t',4.),**NEAR),
 dict(id='S35',s=1.7,name='SOLD',size='extreme close-up',board=[.8],what='Meh, with deep satisfaction: "Business."',vo=[('m10',.35)],who=dict(m=M_(look=at((.0,-.5,1.55),.8),face=dict(perk=.9,smile=.7,slit=.5,blink=.25),blinks=[])),sheets=[pond()],cam=C((.10,-1.08,1.62),MID('m',.03),60,'m',3.5),**NEAR),
 dict(id='S36',s=4.0,name='LUNCH',size='side view, locked',board=[1.0,3.2],set='office',what='His office. A tuna sandwich glides in on the end of a claw. His ears go up. His mouth opens. The sandwich stops. DISTANCE TO FOOD, 1 FOOT.',cap=[('DISTANCE TO FOOD: 1 FOOT',2.2,3.95,'food')],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=[(0,(3,0)),(.9,(3,0)),(1.6,(12,0)),(9,(12,0))],look=lambda t:(LUNCH(t),.9),hands=hands(**DESK),face=dict(perk=[(0,.1),(.8,.2),(1.1,1.)],sad=[(0,.4),(1,0)],gape=[(1.4,0),(2.0,.95),(9,.95)],shock=[(1.,0),(1.4,.4)]))),props=[('grabber',lambda t,R:CHAIN(t,2),{'jaw':.42}),('sandwich',lambda t,R:Matrix.Translation(LUNCH(t)+V((0,0,-.045))),{})],
  cam=C((-1.72,-.18,1.10),(0,-.18,1.06),38,(0,-.1,1.1),8.)),
 dict(id='S37',s=4.6,name='DELIVERED',size='wide',board=[.6,3.4],set='office',todds_counter=True,what='The whole room. A yellow line on the carpet. Six feet away, behind his counter, stands Todd, holding a grabber that holds a grabber that holds a grabber. Todd: "Next." Meh\'s ears go down.',vo=[('t10',1.7)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=[(0,(12,0)),(2.6,(12,0)),(3.3,(1,0)),(9,(1,0))],look=lambda t:(LUNCH(9),.8),hands=hands(**DESK),face=dict(perk=[(0,1.),(2.6,1.),(3.0,0)],flat=[(2.6,0),(3.1,1)],gape=[(0,.95),(2.5,.95),(2.9,0)],sad=[(2.6,0),(3.2,1)],frown=[(2.8,0),(3.3,1)])),t=T_(OY-TY,0,yaw=180,look=at((0,.3,1.2),.7),hands=hands(L=REST['L'],R=REACH(lambda t:(CHP(0),CHP(1)),True)))),
  props=[('grabber',lambda t,R:CHAIN(9,0),{'jaw':.12}),('grabber',lambda t,R:CHAIN(9,1),{'jaw':.12}),('grabber',lambda t,R:CHAIN(9,2),{'jaw':.42}),('sandwich',lambda t,R:Matrix.Translation(LUNCH(9)+V((0,0,-.045))),{}),('wet',still(-1.35,-1.35,0,-60),{})],
  cam=C([(0,(3.55,-1.55,1.75)),(4.6,(3.75,-1.55,1.78))],(0,-1.45,1.00),24.5,(0,-1.3,1.),8.)),
]
START={}; TOTAL=0.
for s_ in SHOTS: START[s_['id']]=TOTAL; TOTAL+=round(s_['s']*24)/24
