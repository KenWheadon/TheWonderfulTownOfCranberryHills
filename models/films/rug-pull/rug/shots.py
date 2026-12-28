"""Shot list for "Rug Pull": what is said, what happens, where the camera is. Metres and seconds."""
import math
from mathutils import Vector, Matrix, Euler
from motion import curve, smooth
HX,HY=-1.0,0.0; CX,CY=.70,.02
E=lambda x,y,z:Euler([math.radians(a) for a in(x,y,z)]).to_matrix().to_4x4()
def place(w,x,y,z,rx=0,ry=0,rz=0): 
    """a prop placed in the performer's own space"""
    M=w.cur@Matrix.Translation((x,y,z+w.ground))@E(rx,ry,rz); return M
# ---- clown: heights in their own body space, metres above the ground
MOUTH=(0,-.135,1.535)          # corrected at start-up by calibrate()
BAGP=(.075,-.33,1.14)          # where the bag is held
def eat(t,period=1.5,phase=0.):
    """0 = hand in the bag, 1 = at the mouth"""
    u=((t+phase)/period)%1; return smooth((u-.22)/.22) if u<.62 else 1-smooth((u-.62)/.26)
def bagL(bob=0,p=BAGP): return dict(at=None,w=1,dir=(-.75,-.45,.42),palm=(-.55,.25,-.5),grip=.45,p=(p[0]+.125,p[1]+.075,p[2]-.055+bob),pole=(.6,.35,-.7))
def eatR(e,bag=BAGP):
    a=Vector((bag[0]-.045,bag[1]+.045,bag[2]+.225)); m=Vector((MOUTH[0]-.085,MOUTH[1]-.125,MOUTH[2]-.095)); mid=a.lerp(m,.5)+Vector((-.03,-.07,.02)); p=a*(1-e)**2+mid*2*e*(1-e)+m*e*e
    d=Vector((.15,-.25,-.95)).lerp(Vector((.50,.52,.62)),e); return dict(at=None,w=1,dir=tuple(d),palm=tuple(Vector((.2,.95,-.2)).lerp(Vector((.45,.45,-.75)),e)),grip=.42,p=tuple(p),pole=(-.65,.25,-.7))
def world(d,w): d=dict(d); d['at']=w.L(*d.pop('p')); return d
def blend(a,b,u):
    """mix two hand targets"""
    if u<=0: return a
    if u>=1: return b
    m=lambda x,y:tuple(Vector(x).lerp(Vector(y),u)); return dict(at=None,w=1,p=m(a['p'],b['p']),dir=m(a['dir'],b['dir']),palm=m(a['palm'],b['palm']),pole=m(a['pole'],b['pole']),grip=a['grip']*(1-u)+b['grip']*u)
def tip(d,k=.155,side=0): return Vector(d['p'])+Vector(d['dir']).normalized()*k+Vector(d['palm']).normalized()*.03
def snackfn(ef,on=lambda t:True,bag=BAGP):
    """the Cheeto between their fingers, only on the way up"""
    def f(t,c):
        if not on(t): return None
        e0,e1=ef(t),ef(t+.02)
        if e0<.12 or e0>.985 or e1<e0-1e-6: return None
        w=c['at'](c['c'],t); p=tip(eatR(e0,bag)); return place(w,*p,20,-50,30),1.
    return f
def bagfn(p=BAGP,rx=-14,rz=8,on=lambda t:True,sz=1.,bob=lambda t:0):
    def f(t,c):
        if not on(t): return None
        w=c['at'](c['c'],t); return place(w,p[0],p[1],p[2]+bob(t),rx,0,rz),sz
    return f
def eating(ef,extra=None):
    def f(t,w):
        l,r=bagL(),eatR(ef(t))
        if extra: l,r=extra(t,l,r)
        return {'Left':world(l,w),'Right':world(r,w)}
    return f
def shock_hands(t,l,r): return l,r
UPR=dict(at=None,w=1,p=(-.27,-.16,1.60),dir=(.15,-.1,1),palm=(.9,-.3,0),grip=.18,pole=(-.8,.2,-.6))
UPL=dict(at=None,w=1,p=(.27,-.16,1.60),dir=(-.15,-.1,1),palm=(-.9,-.3,0),grip=.18,pole=(.8,.2,-.6))
HEADR=dict(at=None,w=1,p=(-.20,-.075,1.60),dir=(.45,.1,.9),palm=(.9,.2,-.3),grip=.25,pole=(-.9,.1,-.4)); HEADL=dict(at=None,w=1,p=(.20,-.075,1.60),dir=(-.45,.1,.9),palm=(-.9,.2,-.3),grip=.25,pole=(.9,.1,-.4))
HANGL=dict(at=None,w=1,p=(.30,-.06,.86),dir=(.05,-.1,-1),palm=(-1,0,0),grip=.3,pole=(.3,.8,-.4)); HANGR=dict(at=None,w=1,p=(-.30,-.06,.86),dir=(-.05,-.1,-1),palm=(1,0,0),grip=.3,pole=(-.3,.8,-.4))
# ---- the pull: a hand dives into some hiding place and comes back with a full bag
def pullout(t0,t1,t2,spot,ddir,palm=(.4,.5,-.6),pole=(-.8,.1,.2)):
    """right hand: reach spot at t0..t1, bring the bag to the holding place by t2"""
    s=dict(at=None,w=1,p=spot,dir=ddir,palm=palm,grip=.35,pole=pole); h=dict(at=None,w=1,p=(BAGP[0]-.06,BAGP[1]+.05,BAGP[2]+.25),dir=(.35,-.45,-.75),palm=(.2,.9,-.1),grip=.5,pole=(-.7,.2,-.6))
    def hand(t,base): 
        if t<t1: return blend(base,s,smooth((t-t0)/(t1-t0-.12)))
        if t<t2: u=smooth((t-t1)/(t2-t1)); m=blend(s,h,u); m['p']=tuple(Vector(m['p'])+Vector((-.05,-.20,.03))*math.sin(math.pi*u)); return m
        return blend(h,base,smooth((t-t2)/.35))
    def bag(t,c):
        if t<t1-.02: return None
        w=c['at'](c['c'],t); u=smooth((t-t1)/(t2-t1)); m=hand(t,h); a=tip(m,.14); p=Vector(a)+Vector((0,0,-.14)); q=p.lerp(Vector(BAGP),smooth((t-t2+.25)/.25)); wob=18*math.sin((t-t1)*13)*math.exp(-(t-t1)*3); return place(w,*q,-14+wob*.6,wob,8),.55+.45*smooth((t-t1)/.22)
    return hand,bag
# ---- the manhole man: control points of his spine, from deep in the hole up to the chest
CHEST_TO_EYES=.50
def up(z,x=0,y=0,lean=(0,0)):
    """standing straight out of the hole; z = height of the point where his chest starts"""
    p=[(HX,HY,min(-3.2,z-3.6)),(HX,HY,min(-2.2,z-2.4)),(HX,HY,min(-1.0,z-1.2)),(HX+x*.15,HY+y*.15,z*.45-.35 if z>0 else z-.55),(HX+x*.7,HY+y*.7,z-.22),(HX+x,HY+y,z)]; return p
def sway(t,a=.03,f=1.3): return a*math.sin(t*f),a*.7*math.sin(t*f*1.4+1)
def snake_up(zf,face=(.62,-1,0),x=0,y=0,amp=.03):
    def f(t):
        sx,sy=sway(t,amp); z=curve(zf,t) if isinstance(zf,list) else zf; return up(z,x+sx,y+sy),face
    return f
def rattle(path):
    """the cover jumps and clatters before it lifts"""
    def f(t):
        P,F=path(t); P=[Vector(p) for p in P]; k=max(0,1-max(0,t-.6)/.25); P[-1]=P[-1]+Vector((.004*math.sin(t*41),.004*math.sin(t*53+1),.014*abs(math.sin(t*23))*(math.sin(t*6.5)>-.3)))*k; return P,F
    return f
def loop_path(t):
    """S09: pours out of the hole, runs behind the clown, comes round the far side and rises by their other ear"""
    u=[0,1.5,3.3,5.1]
    A=[(HX,HY,-3.2),(HX,HY,-1.9),(HX,HY,-.7),(HX,HY+.02,.10),(HX,HY+.04,.35),(HX+.01,HY+.04,.52),(HX+.02,HY+.03,.68),(HX+.02,HY+.02,.82),(HX+.03,HY+.02,.95)]
    B=[(HX,HY,-3.2),(HX,HY,-1.6),(HX,HY,-.4),(HX+.02,HY+.10,.32),(HX+.12,HY+.42,.55),(HX+.32,HY+.62,.56),(HX+.62,HY+.70,.70),(HX+.76,HY+.66,.92),(HX+.80,HY+.62,1.12)]
    C=[(HX,HY,-3.2),(HX,HY,-1.3),(HX,HY,-.3),(HX+.05,HY+.30,.34),(HX+.55,HY+.80,.36),(CX-.05,CY+.88,.38),(CX+.44,CY+.78,.52),(CX+.60,CY+.62,.80),(CX+.62,CY+.56,1.12)]
    D=[(HX,HY,-3.2),(HX,HY,-1.3),(HX,HY,-.3),(HX+.05,HY+.32,.28),(HX+.55,HY+.88,.24),(CX+.10,CY+.95,.24),(CX+.76,CY+.60,.30),(CX+.82,CY+.13,.74),(CX+.78,CY+.04,1.20)]
    P=[Vector(curve([[a,p] for a,p in zip(u,q)],t)) for q in zip(A,B,C,D)]
    for i in(4,5,6): P[i]+=Vector((.05*math.sin(t*3-i),.05*math.cos(t*3-i),.05*math.sin(t*2.4+i)))
    f=curve([[0,(.62,-1,0)],[1.5,(.5,-1,0)],[3.3,(-.25,-1,0)],[5.1,(-.75,-.62,0)]],t); return P,f
def coiled(t):
    P,f=loop_path(9+0*t); s=sway(t,.02); P[-1]=P[-1]+Vector((*s,0)); return P,f
def descend(t):
    """sinks slowly, weaving: a wave runs down the part of him that is above the road and dies out at road level"""
    z=curve([[0,.92],[1.75,.90],[2.0,.96],[3.45,-.535]],t); sx,sy=sway(t,.03); k=smooth((t-1.8)/.35); P=[Vector(p) for p in up(z,sx*(1-k),sy*(1-k))]
    for p in P[2:]:
        h=smooth(p.z/.55); w=.17*k*h*math.sin((t-1.8)*8.5-p.z*4.2); p.x+=w; p.y-=.25*w
    return P,(.62,-1,0)
REST=-.535    # chest height with the cover lying level in its frame
PEEK=-.27     # chest height with only his eyes over the rim
def peek(t):
    z=curve([[0,-.535],[.9,-.535],[1.9,PEEK],[3.55,PEEK],[3.75,PEEK-.12],[4.4,PEEK-.7]],t); q=smooth((t-.9)/1.); return up(z,.06*q,-.02*q),(1,-.75,0)
YANK=3.62
def falling(t):
    """feet go left with the rug, the rest goes down"""
    u=max(0,t-YANK); a=min(1,(u/.52))**1.9; dx=-.75*smooth(u/.42); hop=.13*math.sin(math.pi*min(1,u/.5)); M=Matrix.Translation((dx,0,hop*(1-a)+.10*a))@Matrix.Rotation(math.radians(87*a-3*math.exp(-max(0,u-.52)*7)*math.sin(max(0,u-.52)*24)*(u>.52)),4,'Y'); return M
def snake_yank(t,w):
    """one hand sneaks over the rim, takes the corner of the rug, and pulls"""
    a=Vector((HX+.12,HY-.14,-.10)); g=Vector((HX+.62,HY-.20,.085)); u=smooth((t-2.0)/.8); p=a.lerp(g,u)+Vector((0,0,.12*math.sin(math.pi*u))); 
    if t>YANK-.12: p=p+Vector((-.42,.12,-.35))*smooth((t-YANK+.12)/.32)
    return {'Left':dict(at=(0,0,0),w=0),'Right':dict(at=p,w=1 if t>1.6 else 0,dir=(.05,-1,-.25),palm=(0,.25,-1),grip=curve([[2.7,.1],[3.0,.75]],t),pole=(-.6,.5,.2))}
PULL14=[[0,0],[YANK-.08,0],[YANK+.45,.85],[5.2,1.05]]
def scatter(x,y,z,vx,vy,vz,t0,seed):
    def f(t,c):
        u=t-t0
        if u<0: return None
        q=lambda u:(x+vx*u,y+vy*u,z+vz*u-4.9*u*u); land=(vz+math.sqrt(vz*vz+19.6*max(z-.01,.01)))/9.8; k=min(u,land); p=q(k); return Matrix.Translation((p[0],p[1],max(p[2],.01)))@E(k*400+seed*50,k*300,seed*77),1.
    return f
def burst(x,y,z,t0,n,sx=1.,sy=1.,vz=2.4): return [('puff',scatter(x,y,z,sx*math.sin(i*2.4)*(.4+.09*i%1),sy*math.cos(i*2.4)*(.3+.13*i%1)-.15,vz+.7*math.sin(i*5.1),t0+.012*i,i)) for i in range(n)]
CL=dict(at=(CX,CY),heading=-52)
def clown(**k): return {**CL,**k}
def P(w,x,y,z): return w.L(x,y,z)
wig_h,wig_b=pullout(1.35,2.0,2.75,(-.20,-.03,1.86),(.75,.05,-.55))
neck_h,neck_b=pullout(.95,1.35,2.0,(-.10,-.26,1.49),(.45,.55,-.70))
E9=lambda t:eat(t,1.55,.25)
def s02(t,l,r): 
    if t<1.35: return l if t<1.0 else blend(l,HANGL,smooth((t-1.0)/.3)),eatR(eat(t,1.5,.62)) if t<.95 else blend(eatR(eat(.95,1.5,.62)),wig_h(1.36,HANGR),smooth((t-.95)/.4))
    return blend(HANGL,bagL(),smooth((t-2.2)/.5)),wig_h(t,HANGR) if t<2.75 else eatR(0)
def s06(t,l,r): u=smooth((t-.02)/.16)*(1-smooth((t-1.0)/.45)); return blend(l,UPL,0),blend(eatR(0),UPR,u) if t<1.45 else blend(eatR(0),HEADR,smooth((t-1.45)/.4))
def s08(t,l,r):
    if t<.9: return blend(bagL(),HANGL,smooth(t/.4)),blend(HEADR,HANGR,smooth(t/.5))
    return blend(HANGL,bagL(),smooth((t-1.5)/.4)),neck_h(t,HANGR) if t<2.0 else neck_h(2.0,HANGR)
def s10(t,l,r): u=smooth((t-1.4)/.5)*(1-smooth((t-4.4)/.4)); return blend(HANGL,HEADL,u),blend(HANGR,HEADR,u)
# S12: the next bag has been under his hat the whole time
def lidspot(c,t): m=c['at'](c['m'],t); return m.cur@Vector((.17,-.13,c['mh'].lid_h-.02))
def s12_hand(t,w):
    m=CTX.get('m'); base=world(HANGL,w); r=world(HANGR,w)
    if not m: return {'Left':base,'Right':r}
    m.cur=m.root(t); tgt=m.cur@Vector((-.20,-.20,CTX['mh'].lid_h-.075)); a=dict(at=tgt,w=1,dir=(.15,-.75,.62),palm=(-.1,.5,.8),grip=.3,pole=(.7,.3,-.6)); b=world(dict(at=None,w=1,p=(.13,-.36,1.32),dir=(-.15,-.85,-.1),palm=(-.3,.2,-.9),grip=.5,pole=(.7,.2,-.6)),w)
    def mx(p,q,u): return dict(at=Vector(p['at']).lerp(Vector(q['at']),u),w=1,dir=tuple(Vector(p['dir']).lerp(Vector(q['dir']),u)),palm=tuple(Vector(p['palm']).lerp(Vector(q['palm']),u)),grip=.4,pole=q['pole'])
    return {'Left':mx(base,a,smooth((t-.1)/.6)) if t<.9 else mx(a,b,smooth((t-.95)/.75)),'Right':r}
CTX={}
def s12_bag(t,c):
    if t<.85: return None
    w=c['at'](c['c'],t); r=s12_hand(t,w)['Left']; p=Vector(w.cur.inverted()@r['at'])-Vector((0,0,w.ground)); p=p+Vector(r['dir']).normalized()*.13+Vector((0,-.02,-.11)); return place(w,*p,-8+12*math.sin(t*12)*math.exp(-(t-.85)*2.5),0,-20),.5+.5*smooth((t-.85)/.25)
def arms_fall(t,w):
    u=smooth((t-YANK)/.18); v=smooth((t-YANK-.5)/.3); A=blend(blend(HANGL,UPL,u),dict(UPL,p=(.62,.02,1.40),dir=(1,0,.1),palm=(0,-1,0)),v); B=blend(blend(eatR(0),UPR,u),dict(UPR,p=(-.62,.02,1.40),dir=(-1,0,.1),palm=(0,-1,0)),v)
    if t<YANK: A=bagL()
    else: A=blend(bagL(),A,u)
    return {'Left':world(A,w),'Right':world(B,w)}
def flybag(t,c):
    w=c['at'](c['c'],min(t,YANK+.05)); M=place(w,*BAGP,-14,0,8)
    if t<YANK+.05: return M,1.
    u=t-YANK-.05; T=Matrix.Translation((.25*u,-.35*u,3.1*u-4.9*u*u)); N=T@M@E(260*u,120*u,0); 
    if N.translation.z<.05: N.translation.z=.05
    return N,1.
SITH=1.0
def seated(t): return Matrix.Translation((0,0,-CTX.get('hip',.93)+.13))
SBAG=(.05,-.36,1.10)
def s15_hands(t,w): 
    e=curve([[0,0],[2.1,0],[2.75,1],[3.3,1],[3.8,.3]],t); return {'Left':world(bagL(p=SBAG),w),'Right':world(eatR(e,SBAG),w)}
E15=lambda t:curve([[0,0],[2.1,0],[2.75,1],[3.3,1],[3.8,.3]],t)
def lid15(t):
    """drops into its frame, rings, settles"""
    u=t-1.15; 
    if t<.75: a=0
    z=curve([[0,.13],[1.0,.13],[1.18,.0]],t); r=.10*math.exp(-max(0,u)*5)*math.sin(max(0,u)*38) if u>0 else 0; j=.02*math.sin(t*31)*(t<1.0); return (0,0,z+max(0,abs(r)*.12)),(r*.5+j,(-.16 if t<1.0 else -.16*max(0,1-(t-1.0)/.18))+r*.4,.2)
PULL15=[[0,1.05],[1.0,2.62],[1.2,3.0]]

FC=(-.35,-1.7,2.0); 
SHOTS=[
 dict(id='S01',s=3.2,board=[1.6],name='The Rug Exchange',size='Wide',what='A clown stands on a Persian rug outside a rug shop, eating Cheetos. The stock ticker scrolls bad news.',litter=4,
  clown=clown(heading=-20,chew=[[0,1]],look_yaw=[[0,6]],look_pitch=[[0,5]],blinks=[1.2],hands=eating(lambda t:eat(t,1.6,.1))),props=[('bag',bagfn()),('puff',snackfn(lambda t:eat(t,1.6,.1)))],
  cam=dict(at=[[0,(-1.5,-8.2,1.35)],[3.2,(-1.2,-6.9,1.35)]],look=[[0,(.1,3,2.55)],[3.2,(.15,3,2.25)]],lens=30,fstop=6,focus='c')),
 dict(id='S02',s=3.6,board=[.45,2.35],closeup=1,name='One more bag',size='Close-up',what='They finish the bag, toss it, and pull a fresh one out of their wig.',litter=5,
  clown=clown(heading=-25,chew=[[0,1],[1.0,1],[1.3,.3],[2.6,.3]],look_yaw=[[0,0],[2.7,0],[3.1,-14]],look_pitch=[[0,8],[1.3,-2],[2.6,4]],blinks=[.9,2.9],face={'smile':[[1.6,.1],[2.3,.9],[3.6,.7]],'eyes_right':[[1.2,0],[1.5,.8],[2.0,.8],[2.3,0]],'eyes_up':[[1.2,0],[1.5,.6],[2.0,.6],[2.3,0]]},hands=eating(None and 0 or (lambda t:0),s02)),
  props=[('flat',lambda t,c:(bagfn()(t,c) if t<1.0 else (lambda M,u:(Matrix.Translation((.5*u,-.3*u,1.9*u-4.9*u*u))@M@E(200*u,0,90*u),1.))(bagfn()(1.0,c)[0],t-1.0))),('bag',wig_b),('puff',snackfn(lambda t:eat(t,1.5,.62),lambda t:t<.95))],
  fill=[(-.6,-2.2,1.9,CX,CY,1.55,1.2,30)],cam=dict(at=[[0,(.12,-1.62,1.62)],[3.6,(.17,-1.50,1.62)]],look=(CX-.02,CY-.05,1.56),lens=44,fstop=2.8)),
 dict(id='S03',s=4.4,board=[2.3],name='Psst',size='Low insert',what='The manhole cover rattles and rises. There is a man under it, wearing it like a hat.',litter=5,vo=[('m1',1.25)],
  snake=dict(path=rattle(snake_up([[0,-.535],[.75,-.535],[1.45,-.36],[2.9,-.30],[3.6,.02]],amp=.004)),look_yaw=[[0,0],[1.3,0],[1.6,-16],[2.0,14],[2.6,6]],look_pitch=[[0,0],[1.5,-3]],blinks=[1.75,3.4],face={'eyes_right':[[1.1,0],[1.3,.9],[1.7,.9],[1.9,0]],'eyes_left':[[1.9,0],[2.1,.9],[2.6,.5]],'smirk':[[2.4,0],[3.0,.7]],'eyes_up':[[2.2,0],[2.6,.5]]}),
  fill=[(-.5,-1.5,.35,HX,HY,.2,.9,30)],cam=dict(at=[[0,(-.62,-1.45,.34)],[4.4,(-.66,-1.32,.36)]],look=[[0,(HX,HY,.10)],[1.4,(HX,HY,.17)],[4.4,(HX,HY,.36)]],lens=40,fstop=3.5,focus=(HX+.05,-.12,.2),shake=[[0,.004],[.4,.006],[1.2,0]])),
 dict(id='S04',s=2.6,board=[1.1],name="Don't say it",size='Two-shot',what='The clown freezes, mid Cheeto. They know this man, and they know what he is about to say.',litter=5,vo=[('c1',.05)],
  clown=clown(look_yaw=[[0,-22]],look_pitch=[[0,14]],blinks=[.35,1.9],face={'shock':[[0,.4],[.3,.9]],'sad':[[0,.3]]},hands=eating(lambda t:.72)),props=[('bag',bagfn()),('puff',lambda t,c:(place(c['at'](c['c'],t),*tip(eatR(.72)),20,-50,30),1.))],
  snake=dict(path=snake_up([[0,.05],[2.6,.12]]),look_yaw=[[0,34]],look_pitch=[[0,-14]],blinks=[1.2],face={'smirk':[[0,.4]]}),
  fill=[(-.5,-3.2,1.9,.0,0,1.2,1.8,55)],cam=dict(at=[[0,(-.10,-3.75,1.30)],[2.6,(-.08,-3.6,1.30)]],look=(-.10,0,.98),lens=36,fstop=4)),
 dict(id='S05',s=3.0,board=[2.1],closeup=1,name='Down forty',size='Close-up',what='He says it anyway.',litter=5,vo=[('m2',.05)],
  snake=dict(path=snake_up(.45),look_yaw=[[0,8],[1.2,8],[1.5,2]],look_pitch=[[0,-6],[1.3,-6],[1.5,0],[2.4,-4]],blinks=[1.15,2.8],face={'frown':[[0,.4],[1.4,.7]],'sad':[[2.4,0],[2.9,.6]]}),
  fill=[(.35,-1.7,1.0,HX,HY,1.0,1.1,30)],cam=dict(at=[[0,(-.20,-1.28,.98)],[3,(-.27,-1.17,.98)]],look=(HX+.03,HY,.98),lens=50,fstop=2.6,focus='m')),
 dict(id='S06',s=3.3,board=[.42,2.4],closeup=1,name='FORTY?!',size='Close-up',what='Cheetos everywhere. Their whole retirement is in Persian.',litter=6,vo=[('c2',.05)],
  clown=clown(look_yaw=[[0,-14],[1.0,-14],[1.4,-4],[2.4,-10]],look_pitch=[[0,4],[.15,-7],[1.0,-2],[2.2,4]],blinks=[1.0,2.6],face={'shock':[[0,.6],[.15,1.1],[1.2,.6]],'sad':[[1.0,0],[1.6,1]]},hands=eating(None or (lambda t:0),s06)),props=[('bag',bagfn(bob=lambda t:.05*math.exp(-t*3)*math.sin(t*20)))]+burst(CX-.10,CY-.35,1.32,.10,16,.9,.6,2.6),
  fill=[(-.7,-2.0,1.9,CX,CY,1.55,1.2,32)],cam=dict(at=[[0,(-.28,-1.50,1.60)],[.12,(-.28,-1.50,1.60)],[.4,(-.16,-1.32,1.60)],[3.3,(-.13,-1.28,1.60)]],look=(CX-.03,CY-.06,1.52),lens=43,fstop=2.8,shake=[[0,0],[.1,.012],[.8,0]])),
 dict(id='S07',s=3.4,board=[1.9],closeup=1,name='And shag?',size='Close-up',what='Shag got pulled at nine a.m.',litter=6,vo=[('m3',-.10)],
  snake=dict(path=snake_up([[0,.50],[3.4,.60]]),look_yaw=[[0,4],[1.2,-12],[1.7,6]],look_pitch=[[0,-4],[1.2,3],[2.6,3],[3.2,7]],blinks=[1.1,3.0],face={'sad':[[0,.2],[1.6,.9]],'eyes_down':[[2.9,0],[3.2,.6]]}),
  fill=[(.35,-1.7,1.15,HX,HY,1.1,1.1,30)],cam=dict(at=[[0,(-.38,-1.22,.98)],[3.4,(-.42,-1.10,1.10)]],look=[[0,(HX+.03,HY,1.02)],[3.4,(HX+.03,HY,1.12)]],lens=50,fstop=2.6,focus='m')),
 dict(id='S08',s=2.4,board=[1.2,1.75],closeup=1,name='Not the shag',size='Close-up',what='Emergency Cheetos, from inside the collar.',litter=7,vo=[('c3',-.05)],
  clown=clown(look_yaw=[[0,-14]],look_pitch=[[0,-3],[1.0,2]],blinks=[2.1],face={'shock':[[0,1.0],[1.6,.7]],'sad':[[.6,0],[1.3,.7]]},hands=eating(lambda t:0,s08)),props=[('bag',neck_b)],
  fill=[(-.7,-2.0,1.9,CX,CY,1.55,1.2,32)],cam=dict(at=[[0,(-.14,-1.42,1.56)],[2.4,(-.10,-1.36,1.56)]],look=(CX-.03,CY-.06,1.48),lens=42,fstop=2.8)),
 dict(id='S09',s=7.4,board=[1.4,3.2,6.6],name='There is more of him',size='Wide',what='Bath mat, doormat, welcome mat: all pulled. He keeps coming out of the hole, and winds right around the clown.',litter=8,vo=[('m4',.10)],
  clown=clown(heading=-14,chew=[[0,.8],[1.2,.8],[1.5,0],[5.4,0],[5.8,.6]],look_yaw=[[0,-30],[1.5,-24],[2.3,0],[3.2,30],[5.1,42]],look_pitch=[[0,6],[2,0]],blinks=[.9,2.2,4.3,6.2],face={'shock':[[.8,.2],[2.0,.8],[7,.6]],'sad':[[3,0],[5,.6]]},hands=eating(lambda t:eat(t,1.7,.3) if t<1.4 else 0)),props=[('bag',bagfn())],
  snake=dict(path=loop_path,look_yaw=[[0,10],[1.5,14],[3.3,10],[5.1,2]],look_pitch=[[0,-6],[5,-2]],blinks=[1.0,2.9,4.9,6.3],face={'frown':[[0,.4]],'smirk':[[4.4,0],[5.2,.8]]}),
  fill=[(-.2,-4.0,2.4,.3,0,1.1,2.4,90)],cam=dict(at=[[0,(-.55,-4.7,1.45)],[5.5,(.55,-4.35,1.40)]],look=[[0,(-.15,0,1.02)],[5.5,(.55,0,1.02)]],lens=36,fstop=5)),
 dict(id='S10',s=4.9,board=[3.4],closeup=1,name='These rugs',size='Close two-shot',what='The clown finally loses it.',litter=8,vo=[('c4',-.15)],
  clown=clown(heading=-8,look_yaw=[[0,8],[1.6,-4],[3.0,2]],look_pitch=[[0,-12],[1.4,-8],[1.9,4],[2.7,2],[3.4,-8],[4.5,2]],blinks=[1.5,2.6,4.7],face={'sad':[[0,1],[4.9,1.2]],'shock':[[2.6,0],[3.4,.6],[4.4,.2]]},hands=eating(lambda t:0,s10)),
  snake=dict(path=coiled,look_yaw=[[0,-14]],look_pitch=[[0,-8],[2.6,-8],[2.9,-3],[3.2,-9],[3.5,-3],[3.8,-8]],blinks=[1.0,3.2],face={'sad':[[0,.6],[2,1]]}),
  fill=[(.75,-2.6,1.9,1.0,0,1.5,1.5,44)],cam=dict(at=[[0,(.62,-2.25,1.58)],[4.9,(.72,-1.85,1.58)]],look=[[0,(1.04,0,1.46)],[4.9,(1.04,0,1.48)]],lens=40,fstop=4)),
 dict(id='S11',s=3.3,board=[1.7],closeup=1,name='They just keep getting pulled',size='Close-up',what='A moment of silence for the rugs.',litter=8,vo=[('m5',-.45)],
  snake=dict(path=coiled,look_yaw=[[0,2],[2.6,2],[3.0,-8]],look_pitch=[[0,-6],[.6,-9],[2.4,-7],[3.0,-3]],blinks=[.5,2.3],face={'sad':[[0,1.2]],'eyes_down':[[2.3,0],[2.7,.6]]}),
  clown=clown(heading=-8,look_yaw=[[0,16]],look_pitch=[[0,12]],blinks=[1.4],face={'sad':[[0,1.2]]},hands=eating(lambda t:0,lambda t,l,r:(HANGL,HANGR))),
  fill=[(.6,-1.8,1.9,1.4,0,1.5,1.2,34)],cam=dict(at=[[0,(.90,-1.55,1.58)],[3.3,(.94,-1.42,1.58)]],look=(CX+.64,CY+.05,1.62),lens=46,fstop=2.8,focus='m')),
 dict(id='S12',s=5.5,board=[.8,1.95,4.6],name='Watching his waist',size='Medium two-shot',what='The next bag was under his hat. Cheeto? He can\'t. He is watching his waist, and there is a lot of it.',litter=9,vo=[('c5',-.15),('m6',1.62)],
  clown=clown(heading=22,look_yaw=[[0,14]],look_pitch=[[0,-6],[1.2,2]],blinks=[.6,2.4,4.2],face={'sad':[[0,.9],[1.5,.5]],'smile':[[1.0,0],[1.6,.4],[3,.1]]},hands=s12_hand),props=[('bag',s12_bag)],
  snake=dict(path=coiled,look_yaw=[[0,4],[2.0,4],[2.3,-12],[3.2,-12],[3.7,4]],look_pitch=[[0,0],[2.3,0],[2.6,9],[3.6,9],[4.1,-6]],blinks=[.95,2.2,4.0],face={'eyes_up':[[.3,0],[.6,.9],[1.1,.9],[1.4,0]],'shock':[[.4,0],[.7,.5],[1.3,0]],'eyes_down':[[2.4,0],[2.7,.8],[3.6,.8],[4.0,0]],'smirk':[[4.4,0],[4.9,.7]]}),
  fill=[(.75,-3.0,2.0,1.0,0,1.3,1.7,58)],cam=dict(at=[[0,(.78,-3.05,1.42)],[5.5,(.84,-3.25,1.30)]],look=[[0,(1.05,0,1.46)],[5.5,(1.02,0,1.20)]],lens=40,fstop=4)),
 dict(id='S13',s=3.8,board=[1.5,2.75],name='Buy the dip',size='Medium',what='He gives his professional advice and slithers back down.',litter=9,vo=[('m7',0.0)],
  snake=dict(path=descend,look_yaw=[[0,8],[1.4,2],[2.4,2],[3.25,0]],look_pitch=[[0,-8],[1.4,-4],[1.6,2],[2.2,-6],[3.25,0]],blinks=[1.0,2.2],face={'smirk':[[0,.3],[1.4,1]]}),
  fill=[(.1,-2.6,1.4,HX,HY,1.0,1.4,40)],cam=dict(at=[[0,(-.30,-2.75,.95)],[3.8,(-.34,-2.6,.85)]],look=[[0,(HX+.05,HY,1.02)],[2.0,(HX+.05,HY,1.02)],[3.4,(HX+.05,HY,.35)]],lens=36,fstop=3.5,focus='m')),
 dict(id='S14',s=4.9,board=[1.2,3.2,3.95],name='At least I have this one',size='Low wide',what='The clown still has the rug they are standing on. Behind them, a hand comes out of the hole.',litter=9,vo=[('c6',-.30),('c7',3.68)],pull=PULL14,
  clown=clown(heading=-14,move=falling,look_yaw=[[0,8],[1.8,4]],look_pitch=[[0,0],[1.5,0],[2.3,20],[3.6,18],[3.8,-10]],blinks=[.7,2.1],face={'sad':[[0,.8],[1.6,.2]],'smile':[[1.6,0],[2.4,.9],[3.5,.9],[3.7,0]],'shock':[[3.6,0],[3.72,1.3]]},hands=arms_fall),
  props=[('bag',flybag)]+burst(CX-.05,CY-.33,1.30,YANK+.10,18,.8,.6,3.0),
  snake=dict(path=peek,look_yaw=[[0,0]],look_pitch=[[0,0],[1.0,0],[1.8,-6]],blinks=[2.6],face={'smirk':[[0,1]],'eyes_up':[[0,.3]]},hands=snake_yank),
  fill=[(-.2,-3.6,1.5,.2,0,.9,2.0,60)],cam=dict(at=[[0,(-1.55,-3.0,.58)],[4.9,(-1.45,-2.85,.56)]],look=(-.10,0,.82),lens=29,fstop=6,shake=[[3.6,0],[4.14,0],[4.18,.016],[4.6,0]])),
 dict(id='S15',s=4.3,board=[.45,3.1],name='Pulled',size='Low insert',what='The rug goes down the hole and the cover clangs shut. "Pulled." The clown eats another Cheeto.',litter=10,vo=[('m8',1.55)],pull=PULL15,lid=lid15,
  clown=clown(at=(.98,.35),heading=-38,move=seated,body='sit',chew=[[2.7,0],[3.0,1]],look_yaw=[[0,-22],[2.0,-22],[2.4,-4]],look_pitch=[[0,14],[2.0,14],[2.5,4],[3.3,4]],blinks=[.6,1.5,3.5],face={'sad':[[0,1.1]],'shock':[[0,.5],[1.4,.2]]},hands=s15_hands),props=[('bag',bagfn(SBAG)),('puff',snackfn(E15,bag=SBAG))],
  fill=[(-.2,-2.6,1.4,.6,.2,.6,1.6,44)],cam=dict(at=[[0,(-1.45,-2.35,.55)],[4.3,(-1.30,-2.2,.58)]],look=[[0,(-.15,.1,.40)],[4.3,(.05,.1,.46)]],lens=36,fstop=4,shake=[[1.1,0],[1.18,.012],[1.5,0]])),
]
START={}; _t=0
for s in SHOTS: START[s['id']]=_t; _t+=s['s']
TOTAL=_t
