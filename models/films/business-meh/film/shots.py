"""BUSINESS MEH. 24 pictures a second, metres and seconds.
m Business Meh, a his assistant, w and y executives, e the Moray Eel, b the man with the fish, t the trucker. yaw 0 faces -Y, 90 faces +X."""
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
def at(p,w=.95): return lambda t:(V(ev(p,t)),ev(w,t))
def C(at,look,lens,focus,fstop=5.6,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def TR(x,y,z,yaw=0,p=0,r=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(p),4,'X')@Matrix.Rotation(math.radians(r),4,'Y')
still=lambda *a:(lambda t,R,M=TR(*a):M)
def sob(t0,t1,a=6.,b=4.2,base=2.):
    """shoulders going"""
    return lambda t:(ev(base,t)+(a*abs(sin(t*b*pi/2)) if t0<t<t1 else 0),1.5*sin(t*3.1))
DESK=dict(L=H((.20,.30,-.30),grip=10),R=H((.20,.30,-.30),grip=10))
SAD=dict(sad=1.,frown=1.,flat=1.); SMUG=dict(sad=.12,perk=.7,smile=.15,angry=.25)
SW=(0,-.20,TZ)          # the sandwich, one foot away
def glide(t):           # slime does the walking
    u=S((t-.6)/1.6); return V(SW).lerp(V((0,.05,TZ+.012)),u)
def bite(t,R):
    p=glide(t); return TR(p.x,p.y,p.z,10*sin(t*5)*(0<t-.6<1.6))
def ham1(t,R,m=None):
    # pushed along the table by the wave, off the ramp, up, round and down into his mouth (slow motion)
    m=m or R.A['m'].mouth(min(t,3.45) if t<3.45 else t); a=1.05; tu=t-a
    if t<a: u=max(0,t/a); return TR(-.55-1.30*u**1.4,0,TZ+.135,180+20*sin(t*6))
    b=3.35; u=min(1,tu/(b-a)); p0=V((-1.85,0,TZ+.16)); p1=m+V((.10,0,.035)); p=p0.lerp(p1,u); p.z+=1.0*4*u*(1-u)*.62; k=S(u); q=min(1,max(0,(t-b)/.16)); g=1-.60*q; return Matrix.Translation(p+V((-.10*q,0,-.035*q)))@Matrix.Scale(g,4)@Matrix.Rotation(-(k*pi*4),4,'Y')@Matrix.Rotation(k*pi*2+pi*0,4,'X')
def off(x0,y0,yaw,t0,v,spin=0,ax=2.4,drift=0):
    """carried off by the slime, chair and all"""
    def f(t): u=max(0,t-t0); return (x0+v*u+ax*u*u*.5,y0+drift*u,yaw+spin*u)
    return f
FLAIL=lambda p=0:dict(L=H(lambda t:(.34+.08*sin(t*9+p),.20+.12*sin(t*11+p),.22+.12*sin(t*13+p)),dir=(.3,.2,1),palm=(0,1,0),grip=5),R=H(lambda t:(.34+.08*sin(t*10+p+1),.20+.12*sin(t*12+p+2),.22+.12*sin(t*9+p+1)),dir=(.3,.2,1),palm=(0,1,0),grip=5))
def fly(t0,d,a,b,arc=.25,yaw=0,spin=0,**k):
    """a plate slid along the counter: from a to b"""
    def f(t,R): u=min(1,max(0,(t-t0)/d)); q=1-(1-u)**2.2; p=V(a).lerp(V(b),q); p.z+=arc*4*u*(1-u); return TR(*p,yaw+spin*(1-q))
    return f
def legs(x,y,yaw,p):
    c=V((x,y,.95)); return lambda t:(V((x+.02*sin(t*2+p),y,.52+.03*sin(t*1.7+p)))-c+V((0,0,0)),Quaternion((0,0,1),math.radians(yaw))@Quaternion((1,0,0),pi+.12*sin(t*2.3+p)))
BM=(-2.86,0); HAM0=(-1.72,0,TZ+.135)
board=lambda **k:dict({'e':P(1.28,1.02,-16,.7,z=0,hands=hands(R=H(lambda t:(.22+.03*sin(t*2),.36,-.02),dir=(.2,1,.15),palm=(0,0,1),grip=8),L=H((.16,.24,-.24),dir=(-.5,.6,0),grip=30)))},**k)
def wave(X,Y,t,t0=.0,z=.0):
    import numpy as np
    from slime import lumps
    f=(-2.6+3.6*max(0,t-t0)); d=f-X+.25*np.sin(Y*4+t*2); return np.where(d>0,(.018+.085*np.exp(-(d/.35)**2))*np.sqrt(np.clip(d/.08,0,1))*(1+.3*lumps(X,Y,t*3,.5)),0)
def flood(level):
    def h(X,Y,t):
        from slime import lumps
        return ev(level,t)*(1+.10*lumps(X,Y,t*1.6,.16))+.010*lumps(X,Y,t*3,.5)
    return h
def pool_(*cs,**k):
    def h(X,Y,t):
        import slime
        if not hasattr(h,'f'): h.f=slime.pool(cs,**k)
        return h.f(X,Y,t)
    return h
SHOTS=[
 dict(id='S01',s=4.4,name='GOOD MORNING',size='full shot',board=[1.6,3.0],set='office',desk=False,tail=True,what='A giant hairless cat in a pinstripe suit struts through his corner office on his back legs. Assistant: "Good morning, Business Meh." Meh: "Business."',vo=[('a1',.45),('m1',2.55)],
  who=dict(m=dict(clip='07_01',t0=.05,time=.78,at=(-.15,2.25),yaw=0,t_face=1.2,lean=lambda t:(-7,9*sin(t*4.6)),look=at((0,-3,1.5),.7),face=dict(SMUG)),a=P(.85,-.55,-50,.4,look=lambda t:(R_['A']['m'].mouth(t),.9),hands=hands(L=H((.05,.27,-.10),dir=(-.8,.5,0),palm=(-.3,-1,0),grip=40),R=H((.02,.30,-.16),dir=(-.8,.4,0),palm=(0,0,1),grip=30)),face=dict(smile=.4)))
  ,cam=C([(0,(-.35,-3.6,1.15)),(4.4,(-.25,-3.75,1.35))],[(0,(.1,.4,1.05)),(4.4,(.10,-.8,1.50))],[(0,33),(2,33),(4.4,29)],'m',5.6),weep=dict(cry=.12,snot_=0.,hang=.02)),
 dict(id='S02',s=3.6,name='TUNA',size='medium shot',board=[2.0],set='office',what='At his desk, behind his nameplate, he sees a sandwich. His ears go up. "Ooh... Tuna!"',vo=[('m2',.75)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=[(0,(0,0)),(.7,(-2,0)),(1.5,(12,0)),(3.6,(14,0))],look=at([(0,(1.2,-3,1.3)),(.5,(1.2,-3,1.3)),(.85,(0,-.2,.85)),(3.6,(0,-.2,.85))]),hands=hands(L=H([(0,(.20,.30,-.30)),(1.0,(.20,.30,-.30)),(1.6,(.10,.26,-.06)),(3.6,(.09,.26,-.05))],dir=[(0,(0,1,.1)),(1.,(0,1,.1)),(1.6,(-.3,.7,.6)),(9,(-.3,.7,.6))],grip=30),R=H([(0,(.20,.30,-.30)),(1.0,(.20,.30,-.30)),(1.6,(.10,.26,-.06)),(3.6,(.09,.26,-.05))],dir=[(0,(0,1,.1)),(1.,(0,1,.1)),(1.6,(-.3,.7,.6)),(9,(-.3,.7,.6))],grip=30)),face=dict(perk=[(0,0),(.7,0),(.95,1)],shock=[(0,0),(.7,0),(.9,1.),(3.6,.8)],smile=[(1.6,0),(2.2,.8)],eyes_down=[(.7,0),(1.0,.7)])))
  ,props=[('sandwich',still(*SW,0),{})],cam=C([(0,(.12,-1.95,1.14)),(3.6,(.09,-1.66,1.12))],[(0,(.08,.1,1.06)),(3.6,(.06,.1,1.05))],36,'m',4.),weep=dict(cry=.12,snot_=0.,hang=.02)),
 dict(id='S03',s=5.2,name='ONE FOOT',size='locked side view',board=[3.4],set='office',what='DISTANCE TO FOOD: 1 FOOT. He holds out one limp arm for about an inch and gives up. "Aaah... it\'s so FAR!"',vo=[('m3',2.1)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=[(0,(8,0)),(1.4,(8,0)),(2.2,(14,0)),(3.2,(16,0)),(4.4,(4,0))],look=at((0,-.20,.88)),hands=hands(L=H((.20,.26,-.31),grip=10),R=H([(0,(.20,.24,-.30)),(1.3,(.20,.24,-.30)),(2.1,(.15,.21,.05)),(3.4,(.15,.22,.03)),(4.0,(.18,.30,-.31)),(5.2,(.18,.30,-.31))],dir=[(0,(0,1,.1)),(1.3,(0,1,.1)),(2.1,(0,1,-.35)),(3.4,(0,1,-.55)),(4.,(0,1,0))],grip=[(0,12),(2.1,2),(3.4,2),(4,16)],pole=(.5,-.3,-.9))),face=dict(perk=[(0,1),(1.6,1),(2.4,0)],flat=[(1.6,0),(2.4,.45)],sad=[(1.7,0),(2.4,1)],frown=[(1.9,0),(2.6,1)],eyes_down=.4)))
  ,props=[('sandwich',still(*SW,0),{})],cam=C((-1.72,-.02,1.07),(0,-.02,1.05),38,'m',8.),weep=dict(cry=[(3.4,.12),(5.2,.4)],snot_=0.,hang=.02)),
 dict(id='S04',s=3.3,name='CRUSTY EYES',size='extreme close-up',board=[2.4],set='office',what='His enormous crusty eyes fill up and start to drip. "It\'s like... a whole FOOT away!"',vo=[('m4',.4)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=4.,look=at((0,-.35,1.02),.9),hands=hands(**DESK),blinks=[1.0,2.75],face=dict(sad=1.,flat=1.,frown=.8,eyes_down=[(0,.5),(1.3,.5),(1.7,0),(3.3,.1)],shock=[(1.2,0),(2.,.25)])))
  ,cam=C([(0,(-.10,-.60,1.24)),(3.3,(-.05,-.46,1.255))],[(0,(0,.15,1.235)),(3.3,(.0,.15,1.23))],[(0,62),(3.3,66)],'m',8.),weep=dict(cry=[(0,.12),(.4,.2),(3.0,1.1)],snot_=[(1.4,0),(3.2,.9)],hang=[(1.5,.02),(3.3,.05)],floor=TZ)),
 dict(id='S05',s=7.4,name='THE BOOGERS',size='medium close-up',board=[3.6,6.4],set='office',what='Full sobbing. Snot strings reach the desk. A booger bubble swells to the size of his head and bursts. Slime spreads over the desk, towards the sandwich.',vo=[('m5',0.)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,lean=sob(1.,7.4,5.,3.6,[(0,6),(2.5,10),(5,18),(7.4,26)]),look=at([(0,(0,-1.2,1.15)),(3,(0,-1.2,1.3)),(5.2,(0,-1,1.2)),(6.6,(0,-.2,.85))],.8),hands=hands(**DESK),blinks=[],face=dict(SAD,blink=[(.8,0),(1.2,.8),(4.,.7),(4.5,0),(5.2,0),(5.5,.8)],shock=[(4.2,0),(4.6,.9),(5.1,.9),(5.4,0)],gape=[(.9,0),(1.3,.35),(3.8,.35),(4.3,0),(5.3,0),(5.7,.45)])))
  ,props=[('sandwich',still(*SW,0),{})],sheets=[dict(b=(-1.,1.,-.61,.21),z=TZ,res=.016,h=pool_((.02,.10,[(1.2,0),(7.4,.42)]),(-.10,.02,[(2.2,0),(7.4,.36)]),(.12,-.02,[(3.,0),(7.4,.34)]),(0,-.24,[(5.2,0),(7.4,.32)]),th=.013))]
  ,cam=C([(0,(.34,-1.30,1.16)),(7.4,(.30,-1.16,1.10))],[(0,(.02,.1,1.10)),(7.4,(.0,.05,1.02))],37,'m',5.),weep=dict(cry=[(0,1.),(2,1.25)],snot_=[(0,.9),(1,1.)],hang=[(0,.05),(1.5,.22),(7.4,.34)],floor=TZ,bubble=[dict(r=[(3.1,0),(3.6,.03),(4.0,.06),(4.35,.09),(4.9,.155),(5.2,.165)],pop=5.2,side=1)])),
 dict(id='S06',s=5.0,name='LUBRICATION',size='locked side view',board=[1.6,4.2],set='office',what='The same side view. The sandwich slides along the slime, all by itself, into his open mouth. The crying stops at once. Chomp. "Business."',vo=[('m6',3.95)],
  who=dict(m=P(0,.36,0,.2,z=SEAT,root=lambda t:V((0,.27*(1-S((t-2.5)/1.)),0)),lean=[(0,(50,0)),(2.1,(50,0)),(2.3,(57,0)),(2.7,(40,0)),(3.6,(2,0)),(5,(0,0))],look=at([(0,(0,-1.0,.92)),(2.4,(0,-1.0,.92)),(3.3,(0,-3,1.25)),(5,(0,-3,1.25))]),hands=hands(L=H((.26,.10,-.10),dir=(-.3,1,-.2),grip=14),R=H([(0,(.30,.12,-.12)),(2.2,(.30,.12,-.12)),(3.4,(.20,.27,-.30))],dir=(0,1,-.1),grip=14)),chew=[(2.45,3.75)],face=dict(sad=[(0,1),(2.3,1),(2.5,.1)],blink=[(0,.7),(1.1,.7),(1.3,0)],flat=[(0,.45),(2.3,.45),(2.5,0)],perk=[(2.4,0),(2.6,.8)],gape=[(0,.5),(1.6,.75),(2.2,1.),(2.34,0)],full=[(2.3,0),(2.4,1.),(3.4,.9),(3.8,0)],frown=[(0,1),(2.2,0)],angry=[(2.6,0),(3.,.25)])))
  ,props=[('sandwich',bite,dict(off=2.28)),],sheets=[dict(b=(-1.,1.,-.61,.21),z=TZ,res=.016,h=pool_((.02,.12,.40),(-.10,.06,.38),(.12,.02,.36),(0,-.22,.30),th=.015))]
  ,cam=C((-1.72,-.02,1.07),(0,-.02,1.05),38,'m',8.),weep=dict(cry=1.2,snot_=[(0,1.),(2.5,1.),(3.1,.55)],hang=[(0,.12),(2.3,.10),(2.7,.04)],floor=TZ)),
 dict(id='S07',s=6.2,name='TWO FEET',size='two-shot',board=[1.0,4.6],set='diner',what='Lunch. The man next to him has a whole fish. DISTANCE TO FOOD: 2 FEET. "That your fish?" "...Yeah?" "It\'s TWO feet away. From ME."',vo=[('m7',.4),('b1',1.75),('m8',3.1)],
  who=dict(m=P(-.36,.74,0,.3,look=lambda t:(V((.45,.55,1.5)) if t<2.9 else V((.24,.08,1.05)) if t<5. else V((.45,.55,1.5)),.95),lean=[(0,(3,12)),(6,(6,14))],hands=hands(**{k:H((.20,.34,-.27),grip=12) for k in 'LR'}),face=dict(shock=.35,angry=[(0,.2),(2.6,.2),(3.2,0)],sad=[(2.8,0),(3.4,.9)],flat=[(2.8,0),(3.4,1)],frown=[(4.6,0),(5.4,.9)])),b=P(.42,.80,0,.9,look=lambda t:(R_['A']['m'].mouth(t) if t>.9 else V((.25,.1,1.05)),.85),hands=hands(L=H((.20,.32,-.18),dir=(-.3,1,0),grip=40),R=H((.18,.34,-.18),dir=(.1,1,0),grip=60)),hold=dict(Right='fork'),face={'eyebrows-left-up':[(1.2,0),(1.6,.8)],'eyebrows-right-up':[(1.2,0),(1.6,.3)]}))
  ,props=[('fish',still(.25,.14,Z0,8),{}),('mug',still(.04,.10,Z0+.05,20),{})],cam=C([(0,(.03,-1.12,1.52)),(6.2,(.03,-1.02,1.52))],(.03,.6,1.43),32,'m',5.6),weep=dict(cry=[(3.2,.14),(6.2,.7)],snot_=[(4.6,0),(6.2,.7)],hang=.03)),
 dict(id='S08',s=5.0,name='ARMS',size='close-up',board=[1.8,4.4],set='diner',what='"And I have ARMS... but I don\'t WANNA!" Tears, strings, and one large crust falls into the man\'s coffee. Plop.',vo=[('m9',.25)],
  who=dict(m=P(-.36,.74,0,.3,look=lambda t:(V((.10,-1.2,1.42)) if t<3.3 else V((.03,.0,1.12)),.9),lean=[(0,(5,6)),(1,(2,6)),(1.6,(2,6)),(3.3,(6,10)),(4,(16,16)),(5,(18,16))],hands=hands(**{k:H([(0,(.22,.30,-.27)),(.5,(.22,.30,-.27)),(.85,(.30,.34,.10)),(1.6,(.30,.34,.10)),(2.0,(.24,.32,-.12)),(2.5,(.22,.30,-.27))],dir=[(0,(0,1,.1)),(.5,(0,1,.1)),(.85,(.25,.3,1)),(1.6,(.25,.3,1)),(2.,(.2,1,-.8)),(2.5,(0,1,0))],palm=(0,.6,-.8),grip=[(0,12),(.85,4),(1.6,4),(2.,30)]) for k in 'LR'}),face=dict(SAD,gape=[(3.4,0),(3.8,.3)],blink=[(3.5,0),(3.9,.65)])))
  ,sheets=[dict(b=(-1.0,.8,-.33,.38),z=Z0,res=.016,h=pool_((-.36,.30,[(1.,0),(5,.22)]),(-.15,.22,[(2.8,0),(5,.18)]),th=.010))],props=[('mug',still(.03,.12,Z0+.05,20),{}),('crust',lambda t,R:drop(t,R,3.85,(.03,.12,Z0+.095)),dict(on=3.1,off=4.30)),('ring',still(.03,.12,Z0+.093),dict(on=4.27,off=4.27))],cam=C([(0,(-.02,-.72,1.50)),(3.0,(-.05,-.62,1.50)),(3.7,(.08,-.82,1.50)),(5,(.08,-.80,1.49))],[(0,(-.28,.6,1.50)),(3.0,(-.28,.6,1.50)),(3.7,(-.16,.4,1.35)),(5,(-.15,.4,1.34))],[(0,34),(3.0,34),(3.7,28),(5,28)],'m',6.3),weep=dict(cry=[(0,.7),(2.,1.25)],snot_=1.,hang=[(0,.04),(1.8,.10),(3.6,.20)],floor=Z0),splash=(4.28,(.03,.12,Z0+.10))),
 dict(id='S09',s=6.6,name='IT\'S IN MY COFFEE',size='medium close-up',board=[2.2,5.0],set='diner',what='The man looks into his coffee. "Oh God. It\'s in my COFFEE." He gags and shoves the whole plate over. "Just TAKE it! TAKE the FISH!"',vo=[('b2',.2),('b3',4.15)],
  who=dict(b=P(.42,.80,0,.9,look=lambda t:(V((.06,.10,1.1)) if t<4.0 else V((-.5,.4,1.5)),.95),lean=[(0,(16,0)),(.9,(20,0)),(1.3,(4,0)),(3.6,(10,0)),(4.1,(-3,0)),(4.8,(10,-6)),(6.6,(-4,-6))],hands=hands(L=H([(0,(.20,.32,-.20)),(.7,(.20,.32,-.20)),(1.2,(.07,.30,.10)),(3.7,(.07,.30,.10)),(4.2,(.15,.38,-.22)),(4.7,(.02,.44,-.24)),(5.3,(.16,.32,.1)),(6.6,(.16,.32,.12))],dir=[(0,(-.3,1,0)),(.7,(-.3,1,0)),(1.2,(-1,.1,.4)),(3.7,(-1,.1,.4)),(4.2,(-.4,1,0)),(5.,(-.4,1,0)),(5.4,(0,.3,1))],palm=[(0,(0,0,-1)),(.7,(0,0,-1)),(1.2,(0,-1,0)),(3.7,(0,-1,0)),(4.2,(-1,0,-.2)),(5.,(-1,0,-.2)),(5.4,(0,1,0))],grip=14),R=H([(0,(.20,.32,-.20)),(1.4,(.20,.32,-.20)),(5.0,(.20,.32,-.20)),(5.5,(.22,.32,.08))],dir=[(0,(.1,1,0)),(5,(.1,1,0)),(5.5,(0,.3,1))],palm=[(0,(0,0,-1)),(5,(0,0,-1)),(5.5,(0,1,0))],grip=12)),face={'disgust':[(0,0),(.4,.9),(6.6,1.)],'wince':[(.8,0),(1.1,.6),(1.6,.1),(3.7,.1),(4.0,.7),(4.4,0)],'eyebrows-left-up':[(2,0),(2.4,.9)],'eyebrows-right-up':[(2,0),(2.4,.9)]}))
  ,props=[('mug',still(.10,.12,Z0+.05,20),{}),('crust',still(.10,.115,Z0+.095,30),{}),('fish',lambda t,R:TR(.36-1.25*S((t-4.45)/.75),.16-.03*S((t-4.45)/.75),Z0,8-40*S((t-4.45)/.75)),{})],cam=C([(0,(.20,-.92,1.60)),(6.6,(.20,-.80,1.60))],(.24,.55,1.27),34,'b',5.6),cond=False),
 dict(id='S10',s=4.0,name='TAKE MY WALLET',size='wide shot',board=[2.0,3.6],set='diner',what='The whole diner gives up. "Take my WALLET!" Plates of food slide in from both sides and stop in front of the weeping cat.',vo=[('t1',.0)],
  who=dict(m=P(-.10,.74,0,.3,look=at((-.1,-1.4,1.3),.8),lean=sob(0,4,6.,3.8,8.),hands=hands(**{k:H((.24,.30,-.27),grip=12) for k in 'LR'}),blinks=[],face=dict(SAD,gape=.45,blink=.6)),t=P(-1.02,.80,0,.4,look=lambda t:(R_['A']['m'].mouth(t),.7),lean=[(0,(8,0)),(1.3,(14,0)),(1.7,(0,0)),(4,(-4,-8))],hands=hands(L=H([(0,(.07,.31,.10)),(1.35,(.07,.31,.10)),(1.7,(.25,.30,.05)),(2.0,(.10,.52,-.10)),(4,(.2,.36,.0))],dir=[(0,(-1,.2,.4)),(1.35,(-1,.2,.4)),(1.8,(0,1,.2)),(9,(0,1,.4))],palm=[(0,(0,-1,0)),(1.35,(0,-1,0)),(1.8,(0,0,-1)),(9,(0,0,-1))]),R=H((.22,.30,-.24),grip=12)),face={'disgust':1.,'wince':[(0,.6),(1.3,.6),(1.6,0)]}),b=P(.86,.80,0,.9,look=at((.86,-1,1.5),.4),lean=(lambda t:(5+3*sin(t*7),16)),hands=hands(L=H((.07,.30,.10),dir=(-1,.1,.4),palm=(0,-1,0),grip=14),R=H((.22,.30,-.24),grip=12)),face={'disgust':1.,'wince':.6}))
  ,sheets=[dict(b=(-1.0,.8,-.33,.38),z=Z0,res=.016,h=pool_((-.36,.30,[(0,.3),(4,.42)]),(-.15,.22,[(0,.25),(4,.42)]),th=.010))],props=[('fish',fly(-.1,.8,(1.0,.14,Z0),(-.08,.14,Z0),0,8,60),{}),('burger',fly(.7,.8,(-2.4,.12,Z0),(-.36,.10,Z0),0),{}),('cake',fly(1.2,.8,(2.4,.10,Z0),(.24,.10,Z0),0,20,120),{}),('wallet',fly(1.9,.55,(-.90,.34,Z0+.25),(-.16,-.06,Z0+.01),.18,20,300),dict(on=1.86)),('scake',fly(2.2,.8,(2.4,.02,Z0),(.52,.06,Z0),0,0,90),{}),('sandwich',fly(2.6,.7,(-2.4,.1,Z0),(-.64,.08,Z0),0,0,90),{}),('burger',fly(3.0,.7,(2.4,-.12,Z0),(.14,-.16,Z0),0),{})],cam=C((-.05,-1.60,1.66),(-.05,.5,1.36),30,'m',7.),weep=dict(cry=1.25,snot_=1.,hang=.22,floor=Z0),cond=False),
 dict(id='S11',s=4.3,name='NEGOTIATING',size='medium shot',board=[2.6],set='diner',what='Behind a mountain of free food the crying stops, as if switched off. "And THAT... is called negotiating."',vo=[('m10',.95)],
  who=dict(m=P(-.10,.74,0,.3,look=lambda t:(V((-.1+.0,-1.4,1.44)),.9),lean=[(0,(9,0)),(.5,(9,0)),(.9,(-2,0)),(4.3,(-1,0))],hands=hands(L=H([(0,(.22,.30,-.20)),(.6,(.22,.30,-.20)),(1.2,(.03,.17,-.14)),(3.0,(.035,.17,-.13)),(3.6,(.22,.30,-.2))],dir=[(0,(0,1,0)),(.6,(0,1,0)),(1.2,(-.8,.2,.5)),(3.,(-.8,.2,.5)),(3.6,(0,1,0))],palm=[(0,(0,0,-1)),(.6,(0,0,-1)),(1.2,(0,-1,0)),(3.,(0,-1,0)),(3.6,(0,0,-1))],grip=40),R=H((.24,.30,-.18),grip=12)),blinks=[.62,2.9],face=dict(sad=[(0,1),(.5,1),(.7,.1)],flat=[(0,1),(.5,1),(.75,0)],perk=[(.55,0),(.8,.8)],angry=[(.6,0),(.9,.3)],smile=[(3.4,0),(3.9,.7)],gape=[(0,.4),(.5,.4),(.62,0)])))
  ,sheets=[dict(b=(-1.0,.8,-.33,.38),z=Z0,res=.016,h=pool_((-.36,.30,.42),(-.15,.22,.42),th=.010))],props=[('fish',still(-.10,.10,Z0,8),{}),('burger',still(-.42,.10,Z0),{}),('cake',still(.24,.12,Z0,20),{}),('wallet',still(-.18,-.12,Z0+.01,20),{}),('scake',still(.56,.04,Z0,0),{}),('sandwich',still(-.74,.10,Z0),{}),('burger',still(.10,-.16,Z0),{}),('burger',still(-.42,.12,Z0+.13,10),{}),('scake',still(-.62,-.16,Z0,60),{}),('sandwich',still(.44,-.20,Z0,30),{}),('cake',still(-.36,-.20,Z0,0),{})],cam=C([(0,(-.09,-1.18,1.40)),(4.3,(-.09,-1.02,1.42))],(-.09,.5,1.38),32,'m',6.3),weep=dict(cry=1.2,snot_=[(0,1),(.6,1.),(1.1,.6)],hang=[(0,.12),(.6,.12),(1.,.03)],floor=Z0),cond=False),
 dict(id='S12',s=3.7,name='THE HAM',size='wide shot',board=[2.6],set='board',what='The boardroom. The Moray Eel, back from the burger bank, presents. "Profits are up. So we got a ham."',vo=[('e1',.35)],
  who=board(m=P(*BM,90,.2,z=SEAT,look=lambda t:(R_['A']['e'].mouth(t) if t<2.4 else V(HAM0),.9),hands=hands(**DESK),face=dict(angry=.3,perk=[(2.3,0),(2.5,1)],shock=[(2.4,0),(2.6,.8)])),a=P(-1.35,1.05,0,.4,z=SEAT,look=lambda t:(R_['A']['e'].mouth(t),.8),hands=hands(**DESK),face=dict(smile=.3)),w=P(-.52,1.05,0,1.4,z=SEAT,look=lambda t:(R_['A']['e'].mouth(t),.8),hands=hands(**DESK)),y=P(.31,1.05,0,2.4,z=SEAT,look=lambda t:(R_['A']['e'].mouth(t),.8),hands=hands(**DESK)))
  ,props=[('platter',still(-1.72,0,TZ),{}),('ham',still(*HAM0,180),{})],cam=C([(0,(-.85,-3.95,1.52)),(3.7,(-.90,-3.80,1.50))],(-.85,.3,1.02),25,'a',8.),weep=dict(cry=.3,snot_=0.,hang=.02)),
 dict(id='S13',s=2.6,name='THREE FEET',size='crash zoom',board=[1.6],set='board',what='DISTANCE TO FOOD: 3 FEET. "THREE feet?!"',vo=[('m11',.85)],
  who=dict(m=P(*BM,90,.2,z=SEAT,look=at((-1.6,0,1.12),.8),lean=[(0,(4,0)),(.7,(4,0)),(.9,(-4,0))],hands=hands(**DESK),blinks=[],face=dict(shock=[(0,.5),(.6,.6),(.8,1.4)],flat=[(.6,0),(.8,1)],sad=[(1.8,0),(2.4,1)],frown=[(1.9,0),(2.4,1)])))
  ,props=[('platter',still(-1.72,0,TZ),{}),('ham',still(*HAM0,180),{})],cam=C((-.62,-.42,1.26),[(0,(-2.4,.05,1.08)),(.55,(-2.4,.05,1.08)),(.85,(-2.62,.0,1.24)),(2.6,(-2.62,0,1.24))],[(0,28),(.55,28),(.85,66),(2.6,72)],'m',8.),weep=dict(cry=[(0,.3),(1.8,.4),(2.6,1.)],snot_=[(1.8,0),(2.6,.8)],hang=.03)),
 dict(id='S14',s=5.4,name='ANOTHER ZIP CODE',size='medium shot',board=[1.2,4.0],set='board',what='"It\'s in another ZIP CODE!" Then everything comes out at once: jets from both eyes and both nostrils.',vo=[('m12',.15)],
  who=dict(m=P(*BM,90,.2,z=SEAT,look=lambda t:(V((-1.4,0,1.15+.35*S((t-2)/.6))),.8),lean=[(0,(8,0)),(1.9,(10,0)),(2.4,(-12,0)),(5.4,(-8,0))],hands=hands(**{k:H([(0,(.22,.30,-.27)),(2.0,(.22,.30,-.27)),(2.5,(.36,.22,.16)),(5.4,(.38,.2,.18))],dir=[(0,(0,1,.1)),(2.,(0,1,.1)),(2.5,(.5,.3,1)),(9,(.5,.3,1))],palm=(0,.8,-.5),grip=6) for k in 'LR'}),blinks=[],face=dict(SAD,gape=[(2.0,0),(2.5,1.1),(5.4,1.)],blink=[(1.8,0),(2.2,.25),(5.4,.35)],shock=[(2,0),(2.4,.7)]))),shakecam=1
  ,props=[('platter',still(-1.72,0,TZ),{}),('ham',still(*HAM0,180),{})],sheets=[dict(b=(-2.58,-.2,-.60,.60),z=TZ,res=.022,h=pool_((-2.4,0,[(.5,0),(5.4,.55)]),(-1.9,.25,[(2.6,0),(5.4,.75)]),(-1.8,-.25,[(2.6,0),(5.4,.75)]),(-1.4,.05,[(3.,0),(5.4,.9)]),th=.020))],cam=C([(0,(-1.02,-.98,1.30)),(2.0,(-1.02,-.98,1.30)),(2.6,(-.62,-1.42,1.36)),(5.4,(-.55,-1.50,1.36))],[(0,(-2.5,.02,1.18)),(2.,(-2.5,.02,1.18)),(2.6,(-2.2,.05,1.20)),(5.4,(-2.15,.05,1.20))],33,'m',7.,shake=[(2.,0),(2.5,.008),(5.4,.012)]),weep=dict(cry=1.2,snot_=1.,hang=[(0,.10),(2,.2)],floor=TZ,jet=[(2.1,0),(2.5,1.),(5.4,1.)],jetv=(3.4,1.))),
 dict(id='S15',s=4.3,name='I APPEAR TO BE LEAVING',size='wide shot',board=[1.7,3.6],set='board',what='The slime takes the room. The whole board slides away in its chairs, screaming. The eel goes last and stays calm. "I appear to be leaving."',vo=[('e2',2.0)],
  who=dict(m=P(*BM,90,.2,z=SEAT,look=at((-1.4,0,1.5),.8),lean=sob(0,9,4,4.,-10.),hands=hands(**{k:H((.38,.2,.18),dir=(.5,.3,1),palm=(0,.8,-.5),grip=6) for k in 'LR'}),blinks=[],face=dict(SAD,gape=1.05,blink=.3,shock=.6)),e=P(1.28,1.02,-16,.7,path=off(1.28,1.02,-16,2.0,.10,spin=-6,ax=.55),hands=hands(R=H((.16,.24,-.20),dir=(-.5,.6,0),grip=30),L=H((.16,.24,-.24),dir=(-.5,.6,0),grip=30)),look=at((1.0,-3,1.5),.7)),a=P(-1.35,1.05,0,.4,z=SEAT,path=off(-1.35,1.05,0,.55,.4,-70,2.4,-.05),hands=hands(**FLAIL(0)),look=at((-1,-3,1.6),.3),face=dict(gape=.9,shock=1.)),w=P(-.52,1.05,0,1.4,z=SEAT,path=off(-.52,1.05,0,.65,.4,60,2.5,.02),hands=hands(**FLAIL(2)),face=dict(gape=.9,shock=1.)),y=P(.31,1.05,0,2.4,z=SEAT,path=off(.31,1.05,0,.80,.4,-80,2.6,-.02),hands=hands(**FLAIL(4)),face=dict(gape=.9,shock=1.)))
  ,goo=dict(a=[(.3,0),(1.2,.45)],w=[(.4,0),(1.4,.45)],y=[(.6,0),(1.5,.45)],e=[(1.,0),(2.6,.35)]),props=[('platter',still(-1.72,0,TZ+.01),{}),('ham',lambda t,R:TR(-1.72+.75*S((t-.5)/2.5),0,TZ+.135+.01*sin(t*6),180+14*sin(t*2)),{}),('sign',lambda t,R:TR(-4.4+1.55*t,-1.35+.1*sin(t*2),.16+.02*sin(t*5),40+50*t,8*sin(t*3)),{})],sheets=[dict(b=(-2.58,1.68,-.60,.60),z=TZ,res=.030,h=wave),dict(b=(-4.1,4.1,-4.1,2.9),z=0,res=.075,h=flood([(0,.03),(4.6,.24)]))]
  ,cam=C((-.85,-3.85,1.52),(-.85,.3,1.02),25,(0,.6,1.1),8.),weep=dict(cry=1.2,snot_=1.,hang=.2,floor=.1,jet=1.,jetv=(3.6,1.))),
 dict(id='S16',s=2.9,name='IT\'S IN MY MOUTH',size='medium close-up',board=[1.6],set='board',what='His assistant sails past, spinning in her chair. "It\'s in my MOUTH!"',vo=[('a2',.2)],
  who=dict(a=P(0,-1.4,0,.4,z=SEAT+.14,path=lambda t:(-1.0+.75*t,-1.5,-50+38*t+8*sin(t*2)),hands=hands(**FLAIL(0)),look=lambda t:(V((-.35+.75*t,-3.6,1.35)),.8),face={'shock':.8,'disgust':.7,'gape':[(0,.8),(.8,.5),(2.2,.3),(2.7,.8)]}),w=P(1.2,.9,0,1.4,path=lambda t:(1.6-.9*t,.75,90*t),z=SEAT+.14,hands=hands(**FLAIL(2)),face=dict(gape=.9)))
  ,goo=dict(a=.52,w=.5),key=1.9,gobs=dict(a=[((.040,.004,.098),.026,1),((-.045,.012,.035),.020,2),((.012,-.002,-.022),.017,3),((-.03,.03,.165),.05,4)]),sheets=[dict(b=(-4.1,4.1,-4.1,2.9),z=0,res=.06,h=flood(.30))]
  ,cam=C(lambda t:(-.72+.75*t,-2.85,1.32),lambda t:(-.98+.75*t,-1.5,1.24),34,'a',5.),table=True),
 dict(id='S17',s=5.0,name='THE HAM TAKES OFF',size='slow motion',board=[1.9,3.0],set='board',what='A wave carries the ham down the table. It hits the wet floor sign, takes off, turns twice in slow motion, and lands in his open mouth.',vo=[],
  who=dict(m=P(*BM,90,.2,z=SEAT,look=lambda t:(ham1(min(t,3.3),None,V((-2.62,0,1.25))).translation if .4<t<3.36 else V((-1,0,1.2)),ev([(3.3,.9),(3.6,.6)],t)),lean=[(0,(-8,0)),(1.2,(-14,0)),(3.3,(-10,0)),(3.45,(-20,0)),(3.9,(0,0)),(5,(0,0))],hands=hands(**{k:H([(0,(.34,.24,.05)),(3.3,(.34,.24,.05)),(4.,(.24,.30,-.24))],dir=[(0,(.4,.6,.8)),(3.3,(.4,.6,.8)),(4.,(0,1,0))],palm=(0,.4,-.8),grip=8) for k in 'LR'}),blinks=[4.4],face=dict(sad=[(0,1),(3.3,.8),(3.6,0)],shock=[(.8,.3),(1.3,1.2),(3.3,1.2),(4.0,.2)],flat=[(0,1),(.9,1),(1.3,0)],perk=[(.9,0),(1.3,1)],gape=[(0,.5),(1.,.6),(2.6,1.15),(3.35,1.2),(3.45,.85)],full=[(3.33,0),(3.42,1.3),(3.8,1.)],eyes_up=[(1.,0),(1.8,.5),(3.2,.2)])))
  ,props=[('ham',ham1,{}),('sign',still(-2.02,0,TZ+.035,90,-76),{})],gobham=True,sheets=[dict(b=(-2.58,1.68,-.60,.60),z=TZ,res=.030,h=lambda X,Y,t:back(X,Y,t)),dict(b=(-4.1,4.1,-4.1,2.9),z=0,res=.08,h=flood(.30))]
  ,cam=C([(0,(-1.75,-1.75,1.30)),(1.0,(-1.85,-1.72,1.32)),(2.2,(-2.05,-1.62,1.42)),(3.2,(-2.2,-1.35,1.34)),(5,(-2.2,-1.25,1.32))],[(0,(-1.75,0,1.05)),(1.0,(-1.95,0,1.14)),(2.1,(-2.15,0,1.50)),(3.2,(-2.50,0,1.28)),(5,(-2.55,0,1.24))],32,'m',8.),weep=dict(cry=1.2,snot_=1.,hang=[(0,.2),(3.3,.14)],floor=TZ)),
 dict(id='S18',s=6.3,name='MEH',size='locked close shot',board=[1.6,5.6],set='board',what='Silence. Everything drips. Behind him, two pairs of legs stick out of the slime. He chews. He swallows. He thinks about it. "Meh." Cut to black.',vo=[('m13',5.10)],
  who=dict(m=P(*BM,90,.2,z=SEAT,look=lambda t:(V((-.6,.02,1.24)) if t>3.0 else V((-1.2,.5,1.1)) if t<1.8 else V((-1.2,-.4,1.32)),.9),lean=[(0,(0,0)),(6,(1,0))],hands=hands(**DESK),chew=[(.2,3.1)],blinks=[2.0,3.95,4.4],face=dict(full=[(0,1.),(2.9,.9),(3.3,0)],sad=[(3.6,0),(4.6,.25)],eyes_left=[(1.,0),(1.4,.7),(2.2,.7),(2.6,0)],eyes_up=[(3.5,0),(3.8,.7),(4.6,.7),(4.9,0)],flat=[(4.6,0),(5.,.4)],angry=.15)),w=P(-3.62,.62,0,1.4,fling=legs(-3.62,.66,40,0),floor=False,hands=None),y=P(-3.70,-.66,0,2.4,fling=legs(-3.70,-.72,-30,2),floor=False,hands=None))
  ,goo=dict(w=.35,y=.35),props=[('bone',lambda t,R:bone(t,R),dict(off=3.15)),('platter',still(-1.75,.18,TZ+.03,0,14),{})],sheets=[dict(b=(-2.58,1.68,-.60,.60),z=TZ,res=.030,h=flood(.024)),dict(b=(-4.1,4.1,-4.1,2.9),z=0,res=.08,h=flood(.32))]
  ,cam=C((-1.32,0.,1.24),(-2.6,0,1.21),33,'m',7.),weep=dict(cry=1.2,snot_=.9,hang=[(0,.07),(6,.05)],floor=TZ),gobs=dict(m=[((.05,.10,.20),.040,1),((-.075,.12,.16),.032,2)])),
]
def bone(t,R):
    a=R.A['m']; import slime; M=slime.headm(a,t); p=M@a.p.P_((0.,-.175,.100)); f=(M.to_3x3()@V((0,-1,-.1))).normalized(); return Matrix.Translation(p+f*(.0+.02*sin(t*9)*(t<3)-.13*S((t-2.7)/.4)))@f.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Rotation(.25*sin(t*4.5)*(t<3),4,'X')@Matrix.Scale(.40,4)
def back(X,Y,t):
    """the wave comes back along the table, from the far end towards him"""
    import numpy as np
    from slime import lumps
    f=.05-1.95*min(1.3,t/1.05)**1.4; d=X-f; return .020*(1+.3*lumps(X,Y,t*2,.5))+.13*np.exp(-((d-.12)/.20)**2)*np.clip(1.5-t,0,1)*(1+.2*lumps(X,Y,t*3,.6))
def drop(t,R,t0,to):
    """a crust lets go of his eye"""
    a=R.A['m']; import slime; q=min(t,t0); p=slime.headm(a,q)@a.p.P_((.036,-.131,.146)); u=max(0,(t-t0)/.43); z=p.z+(to[2]-p.z)*min(1,u*u); k=min(1,u); return TR(p.x+(to[0]-p.x)*k,p.y+(to[1]-p.y)*k,z,0,200*u,100*u)
R_={}
START={};_t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=_s['s']
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
