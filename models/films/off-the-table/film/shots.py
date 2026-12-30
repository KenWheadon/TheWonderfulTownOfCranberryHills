"""OFF THE TABLE. 24 pictures a second, metres and seconds.
m Business Meh, at the left end of the table and looking along +X; p Gold Suit Man, at the right end; a the assistant, behind the table; z the zebra, who is next.
yaw 0 faces -Y, 90 faces +X. Things are pushed off the front edge, towards the camera (-Y)."""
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

from deal import TX0,TX1,TY
import re
RX=lambda d:Matrix.Rotation(math.radians(d),4,'X'); RY=lambda d:Matrix.Rotation(math.radians(d),4,'Y'); RZ=lambda d:Matrix.Rotation(math.radians(d),4,'Z'); TT=lambda *p:Matrix.Translation(p[0] if len(p)==1 else p)
BM=(-2.84,0); BP=(-.24,0); BA=(-1.58,1.00); BZ_=(2.15,-.78)
EYEM=V((-2.72,0,1.24)); EYEP=V((-.36,0,1.27)); G=9.8
DESK=dict(L=H((.20,.30,-.27),grip=10),R=H((.20,.30,-.27),grip=10))
SMUG=dict(sad=.12,perk=.7,angry=.25)
R_={}
# ---------------------------------------------------------------- how things leave the table
def off(x,keys,tf,vy=-.6,z=0.,rot=None,spin=220.,g=G):
    """pushed along Y by keys until second tf, then over the front edge and down"""
    def f(t,R=None):
        y=ev(keys,min(t,tf)); u=max(0,t-tf); M=TT(x,y+vy*u,TZ+z-.5*g*u*u)@RX(spin*u); return M@rot if rot is not None else M
    return f
def paw(x,keys,tf,r=.03,up=.075,lift=(.22,.45),away=(.35,.6),h0=(.20,.30,-.27),gap=.045,reach=.165,side='L'):
    """Business Meh's paw: rises, comes down behind the thing, follows it to the edge, and goes home.  lift: seconds it goes up and lands; away: after tf"""
    s=1 if side=='L' else -1; home=V((BM[0]+.33,s*.19,TZ+.05)); t0,t1=lift; Y0=ev(keys,0)
    def at_(t):
        q=V((x-reach,ev(keys,min(t,tf))+r+gap,TZ+up)); a0,a1=tf+away[0],tf+away[1]
        if t<t0: return home
        if t<t1: u=(t-t0)/(t1-t0); p=home.lerp(V((x-reach,Y0+r+gap+.02,TZ+up)),S(u)); p.z+=.17*math.sin(pi*min(1,u*1.0))*(1-.2*u); return p
        if t<a0: return q
        u=min(1,(t-a0)/(a1-a0)); p=V((x-reach,ev(keys,tf)+r+gap,TZ+up)).lerp(home,S(u)); p.z+=.10*math.sin(pi*u); return p
    k=lambda t:S((t-t0)/(t1-t0))*(1-S((t-tf-away[0])/(away[1]-away[0])))
    d0,d1=V((0,1,.1)),V((-.28,1,-.16)); p0,p1=V((0,0,-1)),V((-1,-.25,-.15))
    hand=dict(L=H(at_,dir=lambda t:d0.lerp(d1,k(t)),palm=lambda t:p0.lerp(p1,k(t)),grip=lambda t:10+6*k(t),pole=(.7,-.4,-.5),world=True),R=DESK['R'])
    def lean(t):
        y=at_(t).y; return (4+10*k(t),-46*k(t)*S((.30-y)/.75))
    return hands(**hand),lean
def M(**k):
    """Business Meh in his chair, looking at the man at the other end"""
    d=P(*BM,90,.2,z=SEAT,look=at(EYEP,.92),hands=hands(**DESK),face=dict(SMUG)); d.update(k); return d
GRIN=dict(grin=.95)
def B(**k):
    d=P(*BP,-90,.9,z=SEAT,look=at(EYEM,.9),hands=hands(**DESK),face=dict(GRIN),blinks=[]); d.update(k); return d
WRITE=lambda t0=0,t1=99:hands(L=H((.13,.27,-.21),dir=(-.55,.75,.25),palm=(-.2,.1,1),grip=28),R=H(lambda t:((.045+.02*sin(t*3.1),.275+.01*sin(t*23)*(t0<t<t1),-.115+.012*sin(t*17)*(t0<t<t1)) if t0-.25<t<t1 else (.13,.25,-.05)),dir=(-.45,.75,-.35),palm=(-.5,-.1,-.8),grip=48))
def A(**k):
    d=P(*BA,0,.4,z=SEAT,look=at((-1.55,-1.2,1.22),.85),hands=WRITE(),hold=dict(Right='biro'),lean=5.,face=dict(smile=.1)); d.update(k); return d
def Z(**k):
    d=P(*BZ_,-90,.6,z=SEAT,look=at(EYEP,.7),hands=hands(L=H((.10,.24,-.10),dir=(-.5,.5,.6),palm=(-.3,-1,.1),grip=50),R=H((.17,.30,-.28),grip=20)),face=dict(lid=.35)); d.update(k); return d
def board(t,R):
    a=R.A['a']; c=a.chest(t)[0]; return TT(c+V((0,-.31,-.17)))@RX(-38)@RZ(180)
def tick2(t,R):
    a=R.A['z']; g=a.grip('Left',t); return TT(g.translation+V((-.01,0,.045)))@RZ(-90)@RX(-8)
CLIP=('clipboard',board,{}); TICK=('ticket',tick2,{}); SX,SY=-1.92,.365; SIGN=('sign',still(SX,SY,TZ),{})
CASE=lambda x,y=0.:('case',still(x,y,TZ),{})
# ---------------------------------------------------------------- where the camera stands
WIDE=lambda s,k=.10:C([(0,(-1.55,-3.10,1.40)),(s,(-1.55,-3.10+k,1.40))],(-1.55,.3,1.30),34,(-1.55,0,1.1),9.)
FACE=lambda s=0:C((-1.10,-.70,1.27),(-2.55,-.06,1.045),33,'m',6.)          # Business Meh, over the things in front of him
MCU=lambda:C((-1.72,-.34,1.24),(-2.75,.02,1.19),37,'m',4.5)
MAN=lambda:C((-1.62,-.50,1.32),(-.34,-.13,1.16),32,'p',8.)
ASS=lambda:C((-1.44,-.62,1.33),(-1.60,.95,1.03),32,'a',5.)
SIDE=lambda:C((-1.55,-2.42,1.16),(-1.55,.1,1.05),28,(-1.5,0,1.),9.)
# ---------------------------------------------------------------- the arm, the legs and the rest
FL=(0,0,-1)
def drum(t,r=2.6): return [(18+16*max(0,sin(t*r*2*pi-i*.75)),24,12) for i in range(4)]
def flat_arm(x,y0,keys,t0,drop=.18,ang=90,tf=9,curl=None):
    """an arm lying across the table, palm down, fingers towards the back"""
    def f(t):
        d=V((math.cos(math.radians(ang)),math.sin(math.radians(ang)),0)); y=ev(keys,min(t,tf)) if keys else y0; u=max(0,t-t0); b=max(0,drop*(1-u/.12)) if u<.12 else .035*abs(sin((u-.12)*16))*math.exp(-(u-.12)*9)
        return dict(w=V((x,y,TZ+.052+b)),d1=d+V((0,0,.02)),d2=d+V((0,0,.05)),hd=d+V((0,0,-.10)),pn=FL,curl=(curl or drum)(t),thumb=14)
    return f
def swat(kind,t0,t1,x=-2.10,ang=90,v=3.4):
    """thrown on the table at t0, hit by a paw at t1"""
    def f(t):
        u=(t-t0)/.24; k=min(1,max(0,u)); w=max(0,t-t1); a=math.radians(ang+560*w*(1 if kind[-1]=='L' else -1)*.8); d=V((math.cos(a),math.sin(a),0)); y=.17-v*w; z=TZ+.06+(1-k)*.25+.9*(1-k)*k*0-(.5*G*max(0,w-.17)**2); p=V((x+(1-k)*1.6,y,z+.55*4*k*(1-k)*.25))
        if kind[:3]=='arm': return dict(w=p,d1=d,d2=d,hd=d+V((0,0,-.05)),pn=FL,curl=[(20,20,10)]*4,thumb=16)
        return dict(w=p+V((0,0,.02)),d1=d,d2=d,hd=V((-d.y*.25,d.x*.25,1)) if 0 else d*.25+V((0,0,1)),pn=-d,pa=V((0,0,1)))
    return f
def bat(hits,s=1):
    """quick slaps: hits=[(second, side)]"""
    def go(sd):
        sg=1 if sd=='L' else -1; home=V((BM[0]+.33,sg*.19,TZ+.05))
        def f(t):
            p=home.copy()
            for h,k in hits:
                if k!=sd: continue
                u=t-h
                if -.26<u<=-.06: q=S((u+.26)/.20); p=home.lerp(V((-2.28,.34,TZ+.24)),q)
                elif -.06<u<=.10: q=S((u+.06)/.16); p=V((-2.28,.34,TZ+.24)).lerp(V((-2.24,-.30,TZ+.08)),q)
                elif .10<u<.34: q=S((u-.10)/.24); p=V((-2.24,-.30,TZ+.08)).lerp(home,q)
            return p
        return f
    act=lambda t,sd:max([0]+[S((t-h+.30)/.14)*(1-S((t-h-.12)/.2)) for h,k in hits if k==sd])
    hh={sd:H(go(sd),dir=lambda t,sd=sd:V((0,1,.1)).lerp(V((-.3 if sd=='L' else .3,1,-.1)),act(t,sd)),palm=lambda t,sd=sd:V((0,0,-1)).lerp(V((-1,-.2,-.1)) if sd=='L' else V((1,-.2,-.1)),act(t,sd)),grip=12,pole=(.7,-.4,-.5),world=True) for sd in 'LR'}
    lean=lambda t:(6,-34*max([0]+[S((t-h+.05)/.14)*(1-S((t-h-.12)/.22)) for h,k in hits])+12*max([0]+[S((t-h+.28)/.12)*(1-S((t-h+.05)/.10)) for h,k in hits]))
    return hands(**hh),lean
# ---------------------------------------------------------------- the pushes
PEN_K=[(1.55,-.02),(2.35,-.09),(2.75,-.10),(3.45,-.30),(3.75,-.31),(4.55,-.485)]; PEN_T=4.50
CASE_X=-2.03; CASE_K=[(.55,-.02),(.80,-.07),(1.15,-.50)]; CASE_T=1.08
ARM_K=[(1.45,.30),(2.2,.06)]
def hang(t,x=-2.10):
    """the arm hangs outside the table by its fingers"""
    t0=.0; W=V((x,-TY-.030,TZ-.082)); up=[S((t-q)/.10) for q in LIFT]; fall=max(0,t-LIFT[3]-.42); sw=.10*sin(t*2.6)*(fall==0)
    c=[]
    for i in range(4): a=up[i]; w=8*sin(t*21+i)*(1-a)*(t>.5)*.35; c.append((82*(1-a)-14*a+w,22*(1-a),14*(1-a)))
    d=V((sw,-.05,-1)); W=W-V((0,.10*fall,.5*G*fall*fall))
    if fall>0: c=[(75,70,50)]*4
    return dict(w=W,d1=-d,d2=-d,hd=V((0,0,1)) if fall==0 else V((0,-.3*min(1,fall*4),1)),pn=(0,1,0),curl=c,thumb=24 if fall==0 else -10)
LIFT=(1.05,1.75,2.45,3.25)
def picker(t):
    """one claw, going from finger to finger"""
    xs=[-2.10+.030-.021*i for i in range(4)]; p=V((-2.42,.02,TZ+.22)); base=p.copy()
    for i,q in enumerate(LIFT):
        a=S((t-q+.40)/.26); p=p.lerp(V((xs[i]-.13,-TY+.20,TZ+.135)),a); d=max(0,1-abs(t-q+.02)/.13); p=p+V((.012,-.035,-.052))*S(d)
    return p.lerp(base,S((t-LIFT[3]-.25)/.4))
HEAD_Z=.117
HK=[(0,0),(1.05,0),(2.6,-.27),(2.8,-.275),(3.7,-.418)]; HT=6.22
def headM(t):
    """his head on the table, facing Business Meh; pushed to the edge, where it stops, and then it does not"""
    y=ev(HK,t); tip=0
    if 3.7<=t<HT: tip=9*math.exp(-(t-3.7)*1.2)*abs(sin((t-3.7)*5.5))+3
    u=max(0,t-HT); q=S(u/.16)*.045; y=y-q; r=tip+S(u/.30)*60+max(0,u-.2)*260; f=max(0,u-.17); z=TZ+HEAD_Z-.5*G*f*f; sq=2.5*sin(t*31)*(1.05<t<2.6 or 2.8<t<3.7)
    return TT(-2.10,y-.25*f,z)@RX(r)@RZ(ev([(0,-62),(1.05,-62),(2.6,-8),(2.8,-8),(3.7,24)],t)+sq*.5)
def headpaw(t):
    r=.105; a=S((t-.35)/.5); home=V((-2.42,.30,TZ+.30)); y=ev(HK,min(t,3.7)); q=V((-2.27,y+r+.05,TZ+.13)); p=home.lerp(q,a)
    b=S((t-4.05)/.5); p=p.lerp(V((-2.38,.10,TZ+.30)),b)                     # he takes his paw away
    c=S((t-6.00)/.20); p=p.lerp(V((-2.27,-.418+r+.05,TZ+.13)),c); p=p+V((0,-.05,0))*S((t-HT)/.12); return p.lerp(V((-2.40,.12,TZ+.24)),S((t-6.65)/.4))
SIGN_K=[(1.35,.365),(2.75,-.485)]; SIGN_T=2.65
ALL=('armL','armR','legL','legR')
def pull(t0):
    """the tablecloth trick: the body goes, the head has not noticed yet"""
    def body(t): u=max(0,t-t0); y=-3.6*u; f=max(0,u-.12); return TT(-2.05,y,TZ+.01-.5*G*f*f)@RX(-200*f)@RZ(-90)
    def head(t):
        u=max(0,t-t0-.60); h=.690; f=math.sqrt(2*h/G); z=max(0,h-.5*G*u*u) if u<f else .055*abs(sin((u-f)*13))*math.exp(-(u-f)*7); w=max(0,u-f); return TT(-2.13,0,TZ+HEAD_Z+z)@RZ(-90+16*math.exp(-w*3.2)*sin(w*15)*(w>0))@RY(7*math.exp(-w*2.6)*sin(w*17)*(w>0))
    return body,head
BODY_T=.95; PB,PH=pull(BODY_T)
def bust(t,x=-2.05,t0=.42):
    u=(t-t0); z=max(0,1.1-.5*G*max(0,t-.0)**2*1.25) if u<0 else .05*abs(sin(u*15))*math.exp(-u*8); return TT(x,0,TZ+.01+z)@RZ(-90)@RY(3*sin(u*14)*math.exp(-u*5)*(u>0))
# ---------------------------------------------------------------- the floor, at the end
FX,FY=-2.45,-1.66
def curl(t,s,Gm,Pm):
    """a cat asleep: knees up, back round, chin down"""
    br=1.6*sin(t*2*pi/2.6); X_=lambda b,a:s._turn(Gm,Pm,b,(Gm[b]@Matrix.Rotation(math.radians(a),3,'X')@Gm[b].inverted()))
    X_('Spine',16+br); X_('Spine1',12); X_('Spine2',10); X_('Neck',10); X_('Head',8)
    for b,a in(('Neck',22),('Head',38)): ax=(Gm[b]@V((0,0,1))).normalized(); s._turn(Gm,Pm,b,Matrix.Rotation(math.radians(a),3,ax))
    for S_,a,b,c in(('Left',-104,112,24),('Right',-92,120,20)): X_(S_+'UpLeg',a); X_(S_+'Leg',b); X_(S_+'Foot',c)
SHOTS=[
 dict(id='S01',s=3.0,name='FOR SALE',size='wide shot',board=[2.0],title=1,what='The boardroom. Business Meh, a giant hairless cat, at one end of a small table. Gold Suit Man at the other. The assistant takes the minutes. "Good morning."',vo=[('a0',1.55)],
  who=dict(m=M(),p=B(),a=A(look=lambda t:((-1.55,-1.3,1.3),.85),hands=WRITE(9,10))),props=[SIGN,CLIP],cam=WIDE(3.)),
 dict(id='S02',s=2.5,name='THE SIGN',size='insert',board=[1.2],what='THIS TABLE FOR SALE. "This table is for sale."',vo=[('a1',.30)],who=dict(a=A(hands=WRITE(9,10))),props=[SIGN,CLIP],cam=C([(0,(SX-.05,-.40,.98)),(2.5,(SX-.04,-.32,.965))],(SX+.03,SY,.885),44,(SX,SY,.87),5.)),
 dict(id='S03',s=2.5,name='BUSINESS IS GOOD',size='medium shot',board=[1.2],what='The customer: a gold suit, disco glasses, pointed teeth. "Business is good!" Behind him, the Zebra is next.',vo=[('p1',.40)],who=dict(p=B(lean=[(0,(2,0)),(.4,(2,0)),(.7,(9,0)),(2.5,(7,0))]),z=Z()),props=[TICK],cam=MAN()),
 dict(id='S04',key=4.5,s=2.1,name='IN OTHER WORDS',size='medium shot',board=[1.],what='The assistant translates. "He would like to buy it."',vo=[('a2',.30)],who=dict(a=A(look=lambda t:(V(EYEP).lerp(V(EYEM),S((t-.15)/.35)),.8),hands=WRITE(9,10))),props=[CLIP,SIGN],cam=ASS()),
 dict(id='S05',s=2.4,name='BUSINESS',size='close-up',board=[1.2],what='Business Meh considers it. "Business."',vo=[('m1',.75)],who=dict(m=M(blinks=[.45],lean=[(0,(2,0)),(2.4,(5,0))])),cam=MCU()),
 dict(id='S06',key=4.5,s=2.9,name='THE FLOOR',size='medium shot',board=[1.4],what='It goes into the minutes. "Mister Meh has the floor."',vo=[('a3',.50)],who=dict(a=A(look=lambda t:(V((-1.55,.60,1.0)).lerp(V((-2.3,-.4,1.25)),S((t-.25)/.3)-S((t-2.2)/.3)),.8),hands=WRITE(2.2,9))),props=[CLIP,SIGN],cam=ASS()),
 dict(id='S07',s=3.1,name='AN OFFER',size='side view',board=[1.7],what='He slides a gold pen across. "There is an offer on the table."',vo=[('a4',.75)],
  who=dict(m=M(look=lambda t:(V(EYEP).lerp(V((-2.15,0,TZ)),S((t-.9)/.3)),.9)),p=B(lean=[(0,(6,0)),(.35,(20,0)),(.8,(20,0)),(1.5,(4,0))],hands=hands(L=H((.20,.30,-.27),grip=10),R=H([(0,(.14,.32,-.26)),(.25,(.13,.34,-.26)),(.55,(.08,.56,-.24)),(1.0,(.10,.50,-.22)),(1.6,(.20,.30,-.27))],dir=(.05,1,-.05),grip=14))),a=A(look=lambda t:(V((-.9,0,TZ)).lerp(V((-2.1,0,TZ)),S((t-.5)/.4)).lerp(V((-1.5,-1.4,1.2)),S((t-1.3)/.4)),.8),hands=WRITE(9,10))),
  props=[('pen',lambda t,R:TT(-.86-1.29*(1-(1-min(1,max(0,(t-.38)/.95)))**2.4),-.02,TZ+.020)@RZ(8*sin(min(t,1.33)*9)*max(0,1.33-t)),{}),SIGN,CLIP],cam=SIDE()),
 dict(id='S08',s=5.9,name='THE PEN',size='medium close-up, one shot',board=[1.0,3.6],what='He looks at the pen. He looks at the man. One paw comes up. He pushes it, slowly, to the edge, and never looks away. Tink.',vo=[],
  who=dict(m=(lambda q:M(hands=q[0],lean=q[1],look=lambda t:(V((-2.15,0,TZ)).lerp(EYEP,S((t-.55)/.25)),.93),blinks=[.62],face=dict(SMUG,eyes_down=[(0,.5),(.5,.5),(.8,0)])))(paw(-2.15,PEN_K,PEN_T,r=.020,up=.06,lift=(.95,1.5),gap=.050))),
  props=[('pen',off(-2.15,PEN_K,PEN_T,vy=-.25,z=.020,spin=60),{})],cam=C([(0,(-1.24,-.80,1.17)),(5.9,(-1.32,-.78,1.18))],(-2.44,-.12,.955),31,'m',7.)),
 dict(id='S09',key=4.5,s=2.4,name='OFF',size='medium shot',board=[1.2],what='That is clear enough. She writes it down. "The offer is off the table."',vo=[('a5',.35)],who=dict(a=A(look=lambda t:(V((-2.0,-.9,.5)).lerp(V((-1.5,-1.4,1.25)),S((t-.25)/.3)),.8),hands=WRITE(9,10))),props=[CLIP,SIGN],cam=ASS()),
 dict(id='S10',s=2.2,name='STILL GOOD',size='medium shot',board=[1.2],what='The smile holds. "Business is good."',vo=[('p3',.45)],who=dict(p=B(look=lambda t:(V((-2.1,-.9,.3)).lerp(EYEM,S((t-.2)/.2)),.9),face=dict(grin=[(0,.35),(.25,.35),(.5,.95)])),z=Z(look=lambda t:(V((-2.0,-.9,.6)).lerp(EYEP,S((t-.8)/.3)),.7))),props=[TICK],cam=MAN()),
 dict(id='S11',s=2.7,name='MONEY',size='side view',board=[1.7],what='THUMP. A gold case full of money, open, at his end. "There is money on the table."',vo=[('a6',.60)],
  who=dict(m=M(face=dict(SMUG,perk=[(0,.7),(.3,.7),(.45,1.2)],shock=[(.28,0),(.4,.5),(1.4,.1)])),p=B(hands=hands(**{k:H([(0,(.27,.42,-.02)),(.28,(.27,.42,-.20)),(.7,(.27,.42,-.20)),(1.2,(.24,.30,-.26))],dir=(-.1,1,.05),palm=(-1,0,-.2),grip=16) for k in 'LR'}),lean=[(0,(8,0)),(.7,(12,0)),(1.3,(3,0))]),a=A(look=lambda t:(V((-1.0,0,.9)).lerp(V((-1.5,-1.4,1.2)),S((t-.5)/.3)),.8),hands=WRITE(9,10))),
  props=[('case',lambda t,R:TT(-.98,0,TZ+(max(0,.22-.5*G*t*t*.62) if t<.27 else .008*abs(sin((t-.27)*24))*math.exp(-(t-.27)*10))),{}),SIGN,CLIP],cam=SIDE()),
 dict(id='S12',s=4.2,name='SO FAR',size='side view, one shot',board=[1.7],what='Business Meh wants to push it. It is three feet away. He holds out one limp arm for about an inch, and gives up. "Meh."',vo=[('m13',3.05)],
  who=dict(m=M(look=lambda t:(V((-1.05,0,.95)).lerp(EYEP,S((t-2.6)/.3)),.9),lean=[(0,(3,0)),(.8,(3,0)),(1.5,(14,-6)),(2.2,(15,-6)),(2.8,(-3,0))],hands=hands(R=DESK['R'],L=H([(0,(.20,.30,-.27)),(.7,(.20,.30,-.27)),(1.35,(.12,.36,.02)),(2.1,(.12,.37,.0)),(2.5,(.17,.32,-.26))],dir=[(0,(0,1,.1)),(.7,(0,1,.1)),(1.35,(0,1,-.45)),(2.1,(0,1,-.6)),(2.5,(0,1,.1))],grip=[(0,10),(1.3,2),(2.1,2),(2.6,12)],pole=(.5,-.3,-.9))),face=dict(sad=[(0,.12),(1.6,.12),(2.1,.8),(3.2,.3)],perk=[(0,1),(1.7,1),(2.2,.1)],flat=[(1.8,0),(2.3,.4),(3.3,.1)])),p=B(look=lambda t:(EYEM.lerp(V((-2.3,0,.9)),S((t-1.2)/.3)-S((t-2.6)/.3)),.9),lean=3.),a=A(look=lambda t:(V((-2.2,0,1.0)),.8),hands=WRITE(9,10))),
  props=[CASE(-.98),SIGN,CLIP],cam=SIDE()),
 dict(id='S13',s=2.7,name='SO HELPFUL',size='side view',board=[1.3],what='He is a helpful man. He slides the money the whole way over. "Business is good!"',vo=[('p2',.95)],
  who=dict(m=M(look=lambda t:(V((-.98-1.05*S((t-.35)/.75),0,.92)).lerp(EYEP,S((t-1.5)/.3)),.9),face=dict(SMUG,perk=[(0,.1),(.5,.1),(.9,1)])),p=B(root=lambda t:V((0,-.46*(S((t-.25)/.7)-S((t-1.35)/.6)),.30*(S((t-.1)/.4)-S((t-1.45)/.6)))),lean=[(0,(8,0)),(.35,(26,0)),(1.0,(44,0)),(1.35,(40,0)),(2.0,(4,0))],hands=hands(**{k:H(lambda t,s_=s_:(min(-.98-1.05*S((t-.35)/.75)+.36,-.62) if t<1.15 else -1.67+(1.1)*S((t-1.15)/.6),s_*.17,TZ+.12),dir=(-.05,1,.0),palm=(-.1,.2,-1),grip=8,world=True,w=[(0,1),(1.3,1),(1.6,0)]) for k,s_ in(('L',-1),('R',1))})),a=A(look=lambda t:(V((-.98-1.05*S((t-.35)/.75),0,.9)),.8),hands=WRITE(9,10))),
  props=[('case',lambda t,R:TT(-.98-1.05*S((t-.35)/.75),0,TZ),{}),SIGN,CLIP],cam=SIDE()),
 dict(id='S14',s=2.3,name='THE MONEY',size='medium close-up',board=[.95,1.6],what='One push. CRASH. He never looks away.',vo=[],who=dict(m=(lambda q:M(hands=q[0],lean=q[1]))(paw(CASE_X,CASE_K,CASE_T,r=.27,up=.10,lift=(.02,.42),away=(.25,.5),reach=.20,gap=.03))),
  props=[('case',off(CASE_X,CASE_K,CASE_T,vy=-1.3,spin=75),{})],bills=[(CASE_T+.26,(-2.0,-.80,.35),40,(3.4,6.2),2.6)],cam=FACE()),
 dict(id='S15',key=4.5,s=2.6,name='OFF AGAIN',size='medium shot',board=[1.2],what='Money comes down like snow. "The money is off the table."',vo=[('a7',.45)],who=dict(a=A(look=lambda t:(V((-1.5,-1.4,1.25)),.8),hands=WRITE(9,10))),props=[CLIP,SIGN],bills=[(-.5+.42*i,(-1.55,.95,2.25),9,(.2,.9),.5,.5) for i in range(7)],cam=ASS()),
 dict(id='S16',s=1.9,name='MEH',size='close-up',board=[1.],what='"Meh."',vo=[('m13',.55)],who=dict(m=M(blinks=[.3])),cam=MCU()),
 dict(id='S17',key=4.5,s=2.4,name='THE PRICE',size='medium shot',board=[1.2],what='She translates again. "That will cost you an arm."',vo=[('a8',.35)],who=dict(a=A(look=lambda t:(V(EYEM).lerp(EYEP,S((t-.1)/.3)),.75),hands=WRITE(9,10))),props=[CLIP,SIGN],cam=ASS()),
 dict(id='S18',s=2.9,name='AN ARM',size='medium shot',board=[1.0,2.5],what='He looks at his arm. He looks at the cat. Pop. Behind him, the Zebra looks at his own.',vo=[],
  who=dict(p=B(lose='armR',tl=1.72,look=lambda t:(EYEM.lerp(V((-.55,.32,1.0)),S((t-.25)/.2)-S((t-1.15)/.2)),.95),face=dict(grin=[(0,.9),(.3,.2),(1.2,.2),(1.45,1.15)]),hands=hands(R=H([(0,(.20,.30,-.27)),(.35,(.22,.34,-.10)),(1.0,(.22,.36,-.04)),(9,(.22,.36,-.04))],dir=[(0,(0,1,.1)),(.4,(0,.7,.8)),(9,(0,.7,.8))],palm=(-1,-.2,0),grip=[(0,10),(.6,6),(.85,30),(1.1,8)]),L=H([(0,(.20,.30,-.27)),(1.2,(.20,.30,-.27)),(1.55,(-.19,.26,-.06)),(1.72,(-.19,.26,-.06)),(2.1,(-.10,.50,.02)),(2.5,(-.04,.62,-.10))],dir=[(0,(0,1,.1)),(1.2,(0,1,.1)),(1.55,(-1,.3,.1)),(9,(-1,.5,.1))],palm=[(0,(0,0,-1)),(1.2,(0,0,-1)),(1.55,(0,-1,0)),(9,(0,-1,0))],grip=[(0,10),(1.3,8),(1.6,55)]))),z=Z(look=lambda t:(V(EYEP).lerp(V((1.86,-.36,.85)),S((t-2.05)/.25)),.85),hands=hands(L=H((.10,.24,-.10),dir=(-.5,.5,.6),palm=(-.3,-1,.1),grip=50),R=H([(0,(.17,.30,-.28)),(1.95,(.17,.30,-.28)),(2.4,(.16,.32,-.10))],dir=[(0,(0,1,.1)),(2.,(0,1,.1)),(2.4,(0,.6,.8))],palm=(-1,-.2,0),grip=12)))),
  props=[TICK],carry=('armR',1.72),cam=MAN()),
 dict(id='S19',s=2.7,name='ON THE TABLE',size='medium close-up',board=[1.0,2.3],what='The arm lands on the table and drums its fingers. Business Meh looks at it. Here comes the paw.',vo=[],
  who=dict(m=(lambda q:M(hands=q[0],lean=q[1],look=lambda t:(EYEP.lerp(V((-2.1,.1,.85)),S((t-.35)/.2)-S((t-1.0)/.25)),.93),blinks=[1.05]))(paw(-2.10,[(1.75,.42),(2.7,.02)],9,r=.012,up=.06,lift=(1.2,1.62),gap=.03))),
  limbs=[('armR',flat_arm(-2.10,.30,[(1.75,.30),(2.7,-.10)],.30))],cam=FACE()),
 dict(id='S20',s=4.6,name='HOLDING ON',size='close-up, one shot',board=[.7,2.2,3.5],what='It will not let go of the edge. He lifts the fingers with one claw. One. Two. Three. Four.',vo=[],
  who=dict(m=M(at=(-2.80,.02),lean=(lambda t:(22,-20)),look=lambda t:(V((-2.10,-TY,TZ)).lerp(EYEP,S((t-4.0)/.25)),.95),hands=hands(R=H((.24,.20,-.24),grip=12),L=H(picker,dir=(-.42,1,-.62),palm=(-.35,-.3,-1),grip=lambda t:16,pole=(.7,-.2,-.2),world=True)))),limbs=[('armR',hang)],cam=C([(0,(-1.74,-1.08,.99)),(4.6,(-1.79,-1.03,.985))],(-2.29,-.25,.945),28,(-2.12,-.44,.80),7.)),
 dict(id='S21',key=4.5,s=1.7,name='AND A LEG',size='medium shot',board=[.8],what='"And a leg."',vo=[('a9',.30)],who=dict(a=A(look=lambda t:(EYEP,.75),hands=WRITE(9,10))),props=[CLIP,SIGN],cam=ASS()),
 dict(id='S22',full=1,s=3.0,name='PAYMENT',size='medium close-up',board=[.45,1.35,2.2],what='A leg. Swat. The other leg. Swat. The other arm. Swat. He is not even looking.',vo=[],
  who=dict(m=(lambda q:M(hands=q[0],lean=q[1],blinks=[]))(bat([(.62,'L'),(1.40,'R'),(2.18,'L')]))),limbs=[('legR',swat('legR',.02,.62,ang=84)),('legL',swat('legL',.82,1.40,ang=100)),('armL',swat('armL',1.60,2.18,ang=80))],show={'legR':(0,.62+1.0),'legL':(.80,9),'armL':(1.58,9)},cam=FACE()),
 dict(id='S23',s=3.0,name='EVERYTHING',size='side view',board=[1.5],what='THUMP. What is left of him lands on the table, very pleased. The chair is empty. "Everything is on the table."',vo=[('a10',.85)],
  who=dict(m=M(look=lambda t:(V((-2.05,0,1.2)),.9),face=dict(SMUG,shock=[(.40,0),(.5,.5),(1.4,.1)])),a=A(look=lambda t:(V((-2.0,0,1.2)).lerp(V((-1.5,-1.4,1.2)),S((t-.7)/.3)),.8),hands=WRITE(9,10))),bust=dict(M=bust,lost=ALL,face=dict(GRIN)),chairs=['p'],props=[SIGN,CLIP],cam=SIDE()),
 dict(id='S24',s=2.8,name='THE TABLECLOTH TRICK',size='medium close-up',board=[.6,1.3,2.4],what='One quick pull. The body goes. The head has not noticed yet. Then it drops.',vo=[],
  who=dict(m=M(look=lambda t:(V((-2.05,0,1.42)).lerp(V((-2.05,0,.90)),S((t-1.62)/.3)),.92),lean=lambda t:(12,-30*(S((t-.85)/.16)-S((t-1.5)/.4))+8*(S((t-.5)/.25)-S((t-.85)/.1))),hands=hands(L=H([(0,(-2.51,.19,TZ+.05)),(.45,(-2.48,.22,TZ+.18)),(.72,(-2.30,.19,TZ+.22)),(.92,(-2.30,.18,TZ+.22)),(1.10,(-2.26,-.40,TZ+.16)),(1.5,(-2.26,-.38,TZ+.14)),(2.0,(-2.51,.19,TZ+.05))],dir=(-.25,1,-.05),palm=(-1,-.2,0),grip=22,world=True),R=DESK['R']))),bodyonly=PB,head=dict(M=PH,face=dict(grin=[(0,.95),(1.4,.95),(1.55,.4)],shock=[(1.35,0),(1.5,.9)])),cam=C((-.86,-1.52,1.40),(-2.30,-.04,1.17),32,'m',9.)),
 dict(id='S25',s=3.4,name='ALL HE HAS LEFT',size='close-up',board=[1.4,2.9],what='A head on a table. "Business... is good." Behind him, the Zebra, still in his chair, rolls quietly out of the building.',vo=[('p4',.65)],
  who=dict(z=Z(path=lambda t:(2.15+.04*S(t/.9),-.78-1.5*(max(0,t-.85)/2.2)**1.5,-90),look=lambda t:((-3,-.4,1.35),.9),hands=hands(**{k:H((.20,.30,-.26),grip=20) for k in 'LR'}),face=dict(lid=.0,flat=.8))),head=dict(M=lambda t:TT(-1.80,.02,TZ+HEAD_Z)@RZ(-90),sweat=1,face=dict(grin=[(0,.4),(.5,.8),(2.6,.8),(3.1,.25)],shock=[(2.5,0),(3.,.5)])),chairs=['p'],cam=C([(0,(-2.42,-.20,1.03)),(3.4,(-2.34,-.18,1.02))],(-1.70,-.055,.925),31,'p',11.)),
 dict(id='S26',s=2.0,name='THE EYES',size='extreme close-up',board=[.4,1.6],what='His pupils open, all the way.',vo=[],who=dict(m=M(look=lambda t:(V((-1.7,-.02,1.0)),.93),blinks=[],face=dict(SMUG,shock=[(.6,0),(1.2,.35)],perk=[(.6,.7),(1.1,1.2)]))),pupil=[(0,(.27,.52)),(.55,(.27,.52)),(1.35,(.66,.70)),(2,(.68,.71))],cam=C([(0,(-2.12,-.13,1.19)),(2.0,(-2.22,-.11,1.20))],(-2.75,.0,1.235),52,'m',8.)),
 dict(id='S27',s=7.6,name='THE EDGE',size='medium close-up, one shot',board=[2.4,4.6,6.32],what='He pushes the head, very slowly, to the edge. It stops. He takes his paw away. Nobody breathes. "Business is..." Tap. From the floor: "...good."',vo=[('pe',5.25),('pg',7.0)],
  who=dict(m=M(look=lambda t:(V((-2.10,ev(HK,t),.92)).lerp(V((-1.3,-.6,1.2)),S((t-4.1)/.3)-S((t-5.45)/.12)).lerp(V((-2.1,-.8,.3)),S((t-6.5)/.2)),.93),lean=lambda t:(12,-30*S((.28-headpaw(t).y)/.55)),blinks=[4.75],hands=hands(L=H(headpaw,dir=(-.28,1,-.1),palm=(-1,-.2,-.1),grip=14,pole=(.7,-.4,-.5),world=True),R=DESK['R']))),head=dict(M=headM,face=dict(grin=[(0,.6),(1.1,.6),(1.6,.1),(4.1,.1),(5.0,.95)],shock=[(1.,0),(1.4,.8),(4.2,.8),(4.8,0)]),sweat=1),cam=C([(0,(-1.22,-1.02,1.17)),(4.,(-1.30,-1.12,1.15)),(7.6,(-1.30,-1.12,1.15))],[(0,(-2.35,-.05,1.0)),(4.,(-2.32,-.20,.99)),(7.6,(-2.32,-.20,.99))],33,(-2.15,-.15,1.0),8.)),
 dict(id='S28',s=5.6,name='THE TABLE',size='wide shot',board=[2.0,4.2],what='One thing is left: the sign. Off it goes. "The table... is off the table."',vo=[('a11',3.10)],
  who=dict(m=(lambda q:M(at=(-2.68,0),hands=q[0],lean=lambda t:(q[1](t)[0]+16*(S(t/.8)-S((t-2.95)/.7)),q[1](t)[1]),look=lambda t:(V((-1.9,-.8,.4)).lerp(V((-1.95,0,.9)),S((t-.2)/.3)).lerp(V((-1.3,-2.6,1.35)),S((t-1.0)/.3)),.9)))(paw(-1.92,SIGN_K,SIGN_T,r=.03,up=.075,lift=(.55,1.25),away=(.3,.6),gap=.115)),a=A(look=lambda t:(V((-1.95,-.2,.9)).lerp(V((-1.95,-.9,.4)),S((t-2.4)/.25)).lerp(V((-1.5,-2.4,1.3)),S((t-2.95)/.3)),.8),hands=WRITE(9,10))),chairs=['p'],props=[('sign',lambda t,R:off(-1.92,SIGN_K,SIGN_T,vy=-.5,spin=150)(t)@RX(-10*(1.3<t<2.65)),{}),CLIP],cam=WIDE(5.6,.2)),
 dict(id='S29',key=4.5,s=2.4,name='WHERE DID HE GO?',size='medium shot',board=[1.4],what='He is gone. Something heavy lies down on something expensive. The assistant looks over the edge.',vo=[],who=dict(a=A(at=(-1.58,.72),lean=[(0,(5,0)),(.5,(5,0)),(1.3,(30,0))],look=lambda t:(V((-1.5,-1.4,1.2)).lerp(V((-1.7,-1.7,.1)),S((t-.45)/.35)),.9),hands=WRITE(9,10))),props=[CLIP],chairs=['m'],cam=C((-1.35,-1.35,1.22),(-1.72,.8,1.08),33,'a',7.)),
 dict(id='S30',s=6.0,name='THE FLOOR',size='top shot',board=[2.5],what='From above: the pen, the money, two arms, two legs, a gold suit. On top of all of it, curled up around the head, Business Meh is asleep, purring. "Mister Meh has the floor."',vo=[('a12',1.35)],heap=1,rimk=0.,
  cam=C([(0,(FX-.03,FY-.02,2.30)),(6.0,(FX-.03,FY-.02,2.86))],(FX-.03,FY,0),30,(FX,FY,.35),9.,roll=180)),
]
START={};_t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
if __name__=='__main__': print(len(SHOTS),TOTAL)
