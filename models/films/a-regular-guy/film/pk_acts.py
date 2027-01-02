"""A REGULAR GUY: the staging, one function per shot. Each builds who and what is in the shot and returns the camera."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, mortgage as PL, pk, reg, lrset as LR, deli as DE, actor as X
from shots import ev
from motion import curve, smooth as S
from film import key, hide
from mortgage_acts import actor, finish, hands, both, H, SIDE, STAND, WALK, Cam, LK, door, lean, held, nelson, RZ
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; T=Matrix.Translation; RO=Matrix.Rotation
ROAD=-.10; HOLE=V((-.62,-6.3,ROAD))
OPEN=dict(R=H([.62,.16,.16],(.75,.15,.65),(0,1,.2),4,pole=(.4,-.3,-1)),L=H([.62,.16,.16],(.75,.15,.65),(0,1,.2),4,pole=(.4,-.3,-1)))
TALK={'smile':.5}
def guy(R,**k):
    h=reg.man(); k.setdefault('hands',SIDE); k.setdefault('lean',lean(1)); a=actor(R,'r',h,**k); a.hipz=h.at('Hips').z-h.ground; finish(R,'r',a); return a
def outside(R,spp=3):
    """Nelson's house is the same house in yellow, with a green door"""
    LR.clear(); LR.sky((960,540),spp,V((-.45,-.72,.62)).normalized(),4.2,.52,.95); PL.ground('house'); PL.fence(); h=PL.house(); h.matrix_world=T(PL.HOME)
    for n,c in(('HsWall',(.84,.60,.22)),('Door',(.06,.20,.09)),('Door2',(.045,.15,.065)),('HsRoof',(.20,.16,.15)),('HsRoof2',(.15,.12,.115)),('BoxW0',(.88,.87,.82)),('BoxW1',(.88,.87,.82)),('HsCurt',(.62,.07,.05))):
        for m in bpy.data.materials:
            if m.name==n: m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1)
    return h
def carry(R,a,o,off=(0,-.34,1.0),rot=Matrix()):
    for f in R.fr: t=R.T(f); key(o,a.world(t)@T((0,0,a.ground))@T(V(off)+V((0,0,.01*sin(t*9))))@rot,f)
HUG=hands(L=H([.09,.40,-.34],(-.8,.5,.1),(-.4,-.8,.2),30,pole=(.8,-.2,-.7)),R=H([.09,.40,-.34],(-.8,.5,.1),(-.4,-.8,.2),30,pole=(.8,-.2,-.7)))
# ------------------------------------------------------------------ the street
def up(t,t0=.10,d=.32): return -1.95+1.05*(1.06*S((t-t0)/d)-.06*S((t-t0-d)/.25))
def S01(R):
    h=outside(R); door(R,h,12); pk.manhole(HOLE); c=pk.cover()
    for f in R.fr:
        t=R.T(f); u=max(0,t-.10); z=5.2*u-4.9*u*u*1.0; land=1.06; key(c,T(HOLE+V((-1.35*min(u,land)/land,.35*min(u,land)/land,max(0,z) if u<land else 0)))@RO(-2*pi*min(1,u/land),4,'Y'),f)
    guy(R,at=lambda t:(HOLE.x,HOLE.y,ROAD+up(t)+.30*S((t-1.42)/.30)),yaw=lambda t:4*sin(t*1.3),floor=False,hands=hands(R=H([[0,(.20,.15,.60)],[.38,(.20,.15,.60)],[.62,(.60,.20,.20)],[1.2,(.60,.20,.20)],[1.45,(.14,.22,-.10)],[2.8,(.14,.22,-.10)]],[[0,(0,0,1)],[.4,(0,0,1)],[.62,(.7,.2,.7)],[1.2,(.7,.2,.7)],[1.45,(-.9,.1,.2)]],[[0,(0,1,0)],[1.2,(0,1,.2)],[1.45,(0,-1,0)]],8,pole=(.5,-.3,-1)),L=H([[0,(.20,.15,.60)],[.38,(.20,.15,.60)],[.62,(.60,.20,.20)],[2.8,(.56,.20,.16)]],[[0,(0,0,1)],[.4,(0,0,1)],[.62,(.7,.2,.7)]],(0,1,.2),8,pole=(.5,-.3,-1))),look=LK((-.15,-9.,.75),.9),face={**TALK,'smile':.9})
    n=nelson(R,seat=False,fork=False,at=lambda t:(3.25-.95*t,-3.3),mo=WALK,yaw=-84,hands=HUG,look=LK((-4,-3.9,1.4),.5)); b=pk.bag(); carry(R,n,b,(.0,-.33,.92)); n.bag=b
    return Cam([[0,(-.25,-9.6,.62)],[.38,(-.16,-7.85,.78)],[1.45,(-.17,-7.78,.79)],[1.75,(-.24,-7.42,.84)],[3.0,(-.25,-7.34,.85)]],[[0,(-.35,-5,.60)],[.4,(-.10,-5,.72)],[1.45,(-.10,-5,.73)],[1.75,(-.16,-5,.80)],[3.0,(-.16,-5,.80)]],25,'r',9.,fill=.5)
def S02(R):
    h=outside(R); door(R,h,12); pk.manhole(HOLE); c=pk.cover(); c.location=HOLE+V((-1.35,.35,0))
    guy(R,at=(HOLE.x+.06,HOLE.y-.05,ROAD-.62),yaw=8,floor=False,lean=lean([[0,6],[.3,24],[2.7,27]]),hands=hands(R=H([.30,.62,-.02],(-.1,1,.3),(0,.2,1),[[0,10],[.3,74]],thumb=10,pole=(.7,-.3,-.7)),L=H([[0,(.34,.10,-.1)],[1.2,(.34,.10,-.1)],[1.45,(.50,-.22,.20)]],[[0,(0,.3,1)],[1.2,(0,.3,1)],[1.45,(.5,-.8,.2)]],(-.6,0,.4),20,pole=(.7,-.3,-.7))),look=LK((-.34,-8.4,.80),1.),face={**TALK,'shock':.25})
    n=nelson(R,seat=False,fork=False,at=(.62,-2.6),yaw=-14,hands=HUG,look=LK((-.5,-6.5,.9),1.),face={'shock':.7}); carry(R,n,pk.bag(),(0,-.33,.92))
    return Cam([[0,(-.34,-7.50,.84)],[2.7,(-.35,-7.38,.84)]],[[0,(-.22,-5.,.84)],[2.7,(-.22,-5,.84)]],23,'r',7.,fill=.5)
def S03(R):
    h=outside(R); ang=lambda t:104-104*S((t-2.55)/.42)**1.15; door(R,h,ang)
    guy(R,at=(-1.22,1.90),yaw=18,lean=lean(2,-4),hands=hands(R=H([.30,.02,-.50],(0,.12,-1),(-1,.1,0),26),L=H([[0,(.52,.12,-.04)],[2.5,(.52,.12,-.04)],[2.75,(.36,.20,.06)]],(.9,-.1,.35),(.2,1,.5),8,pole=(.3,-.4,-1))),look=lambda t:(V((.5,-3.5,1.5)).lerp(V((0,2.6,1.5)),S((t-2.6)/.2)*.8),.9),face=TALK)
    yy=lambda t:3.42-.90*S((t-2.05)/.40)+1.12*S((t-2.56)/.42); edge=lambda t:(lambda a:V((-PL.DOORW+.98*cos(a),2.97-.98*sin(a)+.05,1.18)))(math.radians(ang(t)))
    n=nelson(R,seat=False,fork=False,at=lambda t:(.10-.12*S((t-2.05)/.4)+.16*S((t-2.56)/.42),yy(t)),yaw=lambda t:-14-16*S((t-2.05)/.3),mo=dict(clip='17_08',ct=lambda t:.4+.8*(S((t-2.05)/.40)-S((t-2.56)/.42))),hands=lambda t,a:{**HUG(t,a),**({'Right':dict(at=edge(t),dir=V((-.6,-.7,.1)),palm=V((.3,-.6,-.6)),pole=V((-.4,.2,-.9)),grip=40,w=S((t-2.2)/.25))} if t>2.2 else {})},look=LK((-1.1,1.9,1.55),1.),face={'sad':.6,'shock':.25}); carry(R,n,pk.bag(),(.0,-.33,.92))
    return Cam([[0,(.55,-1.55,1.50)],[3.5,(.45,-1.15,1.50)]],(-.42,3.0,1.30),33,'r',8.,fill=.3)
# ------------------------------------------------------------------ the kitchen
MAN=(-.86,-.02); NEL=(1.28,.06); SPOT=pk.TB+V((-.28,.02,.002))
def inside(R,**k): K=pk.kitchen(); pk.light(); K.sand=sandwich(); return K
def sandwich():
    import diner as D; p=D.plate(.15); p.location=pk.TB+V((.34,.0,.004)); L=[]; b=base.mat('Brd',(.72,.50,.26),.9); c=base.mat('BrC',(.36,.17,.06),.8); hm=base.mat('HamS',(.80,.36,.32),.5); gr=base.mat('Let',(.20,.42,.07),.6); ch=base.mat('Chs',(.92,.62,.10),.5); o=pk.TB+V((.34,0,.022))
    for (dx,dy,z,r) in((0,0,0,.2),(.02,.015,.082,.5)): x=base.boxes([((-.085,-.078,0),(.085,.078,.026),1),((-.078,-.071,.0005),(.078,.071,.0268),0)],[b,c],'brd',.010); x.location=o+V((dx,dy,z)); x.rotation_euler=(0,0,r*.4)
    for i,(m,z,s) in enumerate(((gr,.030,.094),(hm,.042,.088),(ch,.054,.084),(hm,.064,.088),(gr,.074,.092))):
        r=random.Random(i); n=30; P=[(0,0,z)]+[(s*(1+.10*sin(j*5*2*pi/n+i))*cos(2*pi*j/n),s*.92*(1+.10*sin(j*4*2*pi/n))*sin(2*pi*j/n),z+.005*sin(j*1.7+i)) for j in range(n)]; x=base.mesh('fil',P,[(0,1+j,1+(j+1)%n) for j in range(n)],m); x.location=o; x.modifiers.new('s','SOLIDIFY').thickness=.006
    return o
def setj(R,j,M): [key(j,M(R.T(f)),f) for f in R.fr]
def S04(R):
    K=inside(R); ts=[.18,.40,.62,.84,1.06]; y=pk.D
    for q,tt in zip(K.rods,ts):
        for f in R.fr: q.location=(.115*(1-S((R.T(f)-tt+.05)/.07)),0,0); q.keyframe_insert('location',frame=f)
    def hd(t,a):
        i=max(0,min(4,sum(t>x+.10 for x in ts))); z0=pk.BOLTS[i]; z1=pk.BOLTS[max(0,i-1)]; z=z1+(z0-z1)*S((t-(ts[i-1]+.10 if i else 0))/.15); k=1-S((t-1.35)/.3); dx=.10*(1-S((t-ts[i]+.05)/.07)); return {'Left':dict(at=V((pk.DOOR[0]+.10+dx+.05,y-.20,z-.02)),dir=V((-.35,.9,.1)),palm=V((-.5,-.1,-.8)),pole=V((-.5,-.6,-.6)),grip=52,w=max(.0,k)),'Right':dict(at=V((pk.DOOR[1]-.16,y-.06,1.35)),dir=V((0,.25,1)),palm=V((0,1,0)),pole=V((.6,-.5,-.6)),grip=6,w=1.)}
    nelson(R,seat=False,fork=False,at=(1.40,1.34),yaw=lambda t:180+75*S((t-1.95)/.3),hands=hd,look=lambda t:(V((1.25,2.,1.4)).lerp(V((pk.SINK.x,1.5,1.5)),S((t-1.9)/.2)),.9),face={'shock':[[0,.2],[1.95,.2],[2.15,.9]]})
    t0=1.45; rise=lambda t:-1.9+1.80*S((t-t0)/.55); guy(R,at=lambda t:(pk.SINK.x,pk.SINK.y,rise(t)),yaw=10,floor=False,hands=lambda t,a:{n:dict(at=V((pk.SINK.x+s*.12,1.48,rise(t)+2.15)).lerp(V((pk.SINK.x+s*.40,1.345,.975)),S((t-1.92)/.25)),dir=V((s*.1,.2,1)).lerp(V((s*.15,-1,-.12)),S((t-1.92)/.2)),palm=V((0,-1,0)).lerp(V((0,-.1,-1)),S((t-1.92)/.2)),pole=V((s,.2,-.1)),grip=8,w=1.) for n,s in(('Right',-1),('Left',1))},look=LK((.1,-3.,1.5),.9),face={'smile':.8})
    r=np.random.default_rng(3); n=150; an=r.uniform(0,2*pi,n); sp=r.uniform(.4,1.5,n); R.tick.append(PL.Spray(np.stack([pk.SINK.x+.2*np.cos(an),pk.SINK.y+.15*np.sin(an),0*an+.9],1),np.stack([np.cos(an)*sp*.6,np.sin(an)*sp*.5,r.uniform(1.,3.1,n)],1),t0+r.uniform(-.1,.6,n),r.uniform(.006,.018,n),floor=.02).set)
    j=pk.jar(); j.location=SPOT
    return Cam([[0,(.55,-2.75,1.52)],[1.5,(.55,-2.70,1.52)],[2.0,(.12,-1.55,1.50)],[3.3,(.10,-1.35,1.50)]],[[0,(.42,1.5,1.20)],[1.5,(.42,1.5,1.20)],[2.0,(.16,1.5,1.30)],[3.3,(.15,1.5,1.31)]],30,(.4,1.5,1.3),8.,fill=.12)
FX=(pk.FR[0]+pk.FR[1])/2
def S05(R):
    K=inside(R); guy(R,at=lambda t:(.56-.16*S(t/.5),.74),yaw=-38,lean=lambda t:(3+7*S((t-.9)/.4),0),hands=hands(L=H([.27,.02,-.50],(0,.12,-1),(-1,.1,0),26),R=H(lambda t:(.34+.10*sin(t*11)*S(t/.2)*(1-S((t-1.6)/.3)),.34,.02),lambda t:(.1+.5*sin(t*11+.5)*S(t/.2)*(1-S((t-1.6)/.3)),.45,1),(0,1,-.2),6,pole=(.7,-.3,-.7))),look=lambda t:(V((.1,-2.6,1.55)).lerp(V((FX,.9,1.6)),S((t-1.15)/.2)*(1-S((t-1.75)/.2))),.9),face=TALK); 
    nelson(R,seat=False,fork=False,at=(FX+.02,.92),yaw=14,lean=lean(-4),hands=hands(L=H([.52,-.12,-.16],(.55,-.3,-.8),(0,-1,0),6,pole=(.5,-.3,-.8)),R=H([.52,-.12,-.16],(.55,-.3,-.8),(0,-1,0),6,pole=(.5,-.3,-.8))),look=lambda t:(V((FX+.3+1.5*sin(t*12.5)*S((t-.35)/.25),-.9,1.5)),1.),face={'shock':.55,'smile':.25})
    return Cam([[0,(-.55,-2.60,1.50)],[2.4,(-.55,-2.20,1.50)]],(-.62,1.2,1.24),29,'r',8.,fill=.12)
def S06(R):
    K=inside(R); guy(R,at=(.52,.72),yaw=-20,lean=lambda t:(-2-7*S((t-1.3)/.4),0),look=lambda t:(V((.25,-2.2,1.55+.35*S((t-1.3)/.4))),.95),face={'smile':.3,'sniff':[[0,0],[1.25,0],[1.4,1.]],'blink':[[0,0],[1.1,0],[1.3,1]]})
    return Cam([[0,(.30,-.22,1.50)],[1.5,(.33,-.06,1.47)]],[[0,(.49,.62,1.615)],[1.5,(.49,.62,1.625)]],56,'r',5.,fill=.5)
def S07(R):
    K=inside(R); k=lambda t:S((t-.14)/.24)*(1-S((t-1.72)/.17)); G=V((.52,.55,1.62)); wob=lambda t,p:.06*sin(t*31+p)*k(t)
    for i,c in enumerate(K.curt):
        for f in R.fr: t=R.T(f); c.rotation_euler=(-1.28*k(t)+wob(t,i),0,(.32 if i==0 else -.05)*k(t)); c.keyframe_insert('rotation_euler',frame=f)
    for f in R.fr: t=R.T(f); K.lamp.rotation_mode='XYZ'; K.lamp.rotation_euler=(1.05*k(t)*1+wob(t,2),-.55*k(t),0); K.lamp.keyframe_insert('rotation_euler',frame=f); K.leaf.rotation_euler=(0,0,1.95*S((t-.20)/.30)+wob(t,4)*.5); K.leaf.keyframe_insert('rotation_euler',frame=f)
    a=guy(R,at=(.52,.72),yaw=-52,lean=lambda t:(-5*k(t),0),hands=hands(L=H([.27,.02,-.50],(0,.12,-1),(-1,.1,0),26),R=H([[0,(.28,.10,-.40)],[.9,(.28,.10,-.40)],[1.2,(.26,.46,-.02)]],[[0,(0,.2,-1)],[.9,(0,.2,-1)],[1.2,(.2,1,.2)]],(-.9,0,.1),[[0,24],[1.45,14],[1.6,40]],pole=(.7,-.3,-.8))),look=lambda t:(V((-1.7,.2,1.62)),.95),face={'blink':[[0,1],[1.7,1],[1.85,0]],'smile':.4})
    j=pk.jar(); A=K.shelf; tc=1.50
    def JM(t):
        g=a.grip('Right',t).translation+V((-.07,-.05,-.12)); u=S((t-.42)/(tc-.42)); p=A.lerp(g,u)+V((0,-.75*sin(pi*u),.02*sin(pi*u)+.03*sin(t*9)*(0<u<1))); return T(p)@RO(-.45*sin(pi*u),4,'Y')@RZ(25*sin(pi*u))
    setj(R,j,JM)
    # Nelson holds on to the fridge door and leaves the ground, feet first
    def world(t,W,x):
        q=k(t); c=V((FX+.20,.70,.95)).lerp(V((FR(t)[0]+.90,FR(t)[1]+.14,1.72)),q); return T(c)@RO(-1.42*q+wob(t,7),4,'Y')@RZ(24*(1-q)+20*q)@T((0,0,-.95-x.ground))
    nelson(R,seat=False,fork=False,at=(0,0),yaw=0,world=world,floor=False,hands=lambda t,x:{s:dict(at=V((FR(t)[0]+.05,FR(t)[1]+.02+.10*i,1.62+.04*i)),dir=V((-.9,.3,.2)),palm=V((.1,-.3,-.9)),pole=V((.2,-.6,-.6)),grip=52,w=S((t-.02)/.1)) for i,s in enumerate(('Right','Left'))},look=LK((.2,-2.5,1.5),.9),face={'shock':1.,'aa':.35})
    return Cam([[0,(-.42,-2.65,1.46)],[2.2,(-.40,-2.45,1.46)]],(-.50,1.0,1.36),25,(-.3,.8,1.4),9.,fill=.10,shake=lambda t:.010*k(t))
def FR(t): a=1.95*S((t-.20)/.30); w=pk.FR[1]-pk.FR[0]-.07; c=V((pk.FR[1],pk.FR[2]+.045)); return (c.x-w*cos(a)+.09*sin(a)*0,c.y-w*sin(a)-.06)
def S08(R):
    K=inside(R); cad=.29; n=6; t0=.10
    a=guy(R,at=(.52,.72),yaw=-16,lean=lean(-6),hands=lambda t,x:{'Right':dict(at=x.p_m(t)+V((-.345,-.13,.010)),dir=V((.92,-.35,.15)),palm=V((.0,.05,1.)),pole=V((-.6,.1,-.9)),grip=20,w=1.),**hands(L=H([.28,.05,-.48],(0,.2,-1),(-1,0,0),22))(t,x)},look=LK((.15,-1.9,1.95),.95),face={'aa':lambda t:1.05*(1-S((t-2.02)/.08))+.34*abs(sin((t-2.1)*15))*(t>2.12),'shock':.25,'smile':.2,'eyes_down':.2})
    j=pk.jar(n=4,brine=.55,lid=False); setj(R,j,lambda t:T(a.mouth(t)+V((-.120,-.165,.060+.008*sin(t*25))))@RO(1.82+.05*sin(t*21),4,'Y')@RZ(75)@T((0,0,-pk.JH)))
    inj=[x for x in j.children if x.name.startswith('gherkin')]
    for i,x in enumerate(inj):
        for f in R.fr: x.hide_render=R.T(f)>t0+cad*(i+1.5); x.keyframe_insert('hide_render',frame=f)
    for i in range(n):
        q=pk.gherkin(20+i,.13,.0205); q.rotation_mode='QUATERNION'
        for f in R.fr:
            t=R.T(f); u=(t-t0-cad*i)/.46; hide(q,-.02<u<1,f); u=min(1,max(0,u)); A=a.mouth(t)+V((-.150,-.180,.070)); B=a.mouth(t)+V((.0,.050,-.012)); C_=A.lerp(B,.55)+V((.02,-.035,.030)); p=A*(1-u)**2+C_*2*u*(1-u)+B*u*u; d=((C_-A)*(1-u)+(B-C_)*u).normalized(); key(q,T(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),f)
    r=np.random.default_rng(2); m=60; B=np.array(a.mouth(1.)); R.tick.append(PL.Spray(np.tile(B+[0,-.05,0],(m,1)),np.stack([r.normal(0,.7,m),-r.uniform(.1,.9,m),r.uniform(-.2,1.,m)],1),r.uniform(.4,2.5,m),r.uniform(.002,.0055,m),base.mat('BrD',(.55,.66,.20),.1,Coat_Weight=1.),life=.5).set)
    return Cam([[0,(.14,-.56,1.58)],[2.4,(.17,-.46,1.58)]],[[0,(.36,.62,1.66)],[2.4,(.37,.62,1.66)]],36,'r',5.6,fill=.5)
def S09(R):
    K=inside(R); j=pk.jar(n=0,brine=0,lid=False); P=pk.TB+V((.06,-.12,.001)); setj(R,j,lambda t:T(P+V((0,0,.10*(1-S((t-.05)/.12))))))
    guy(R,at=(.80,.55),yaw=-24,lean=lean(16),hands=lambda t,a:{'Right':dict(at=V((.50,.18,.79)),dir=V((-.3,-.9,-.05)),palm=V((0,0,-1)),pole=V((-.5,.6,-.2)),grip=8,w=1.),**hands(L=H(lambda t:V((.30,.10,-.42)).lerp(V((.50,.20,.06)),S((t-.55)/.18)*(1-.55*S((t-1.45)/.25))+.55*S((t-2.45)/.15)),lambda t:V((0,.5,-1)).lerp(V((.6,.3,.8)),S((t-.55)/.18)),(0,.6,.8),lambda t:30-26*S((t-.6)/.15),pole=(.5,-.4,-.8)))(t,a)},look=LK((.1,-3.,1.35),.92),face=TALK)
    nelson(R,seat=False,fork=False,at=(-.24,.55),yaw=20,lean=lean([[0,10],[1,24],[2.9,26]]),hands=lambda t,a:{'Left':dict(at=V((.0,.17,.79)),dir=V((.1,-1,-.05)),palm=V((0,0,-1)),pole=V((.2,.6,-.2)),grip=8,w=1.),'Right':dict(at=V((-.33,.17,.79)),dir=V((.2,-1,-.05)),palm=V((0,0,-1)),pole=V((-.6,.5,-.2)),grip=8,w=1.)},look=lambda t:((P+V((0,0,.12))).lerp(V((.8,.4,1.62)),S((t-1.35)/.2)*(1-S((t-2.35)/.25))),1.),face={'sad':.9,'shock':.2})
    return Cam([[0,(.14,-2.35,1.34)],[2.9,(.14,-2.12,1.32)]],(.22,.5,1.03),36,'r',8.,fill=.2,fillt=1.65)
def S10(R):
    K=inside(R); guy(R,at=(.30,.62),yaw=-4,lean=lean(-3),hands=hands(R=H(lambda t:V((.42,.24,-.30)).lerp(V((.09,.235+.03*abs(sin((t-1.25)*9))*(1.25<t<1.95),-.04)),S(t/.28)),lambda t:V((-.1,.6,.6)).lerp(V((-.95,-.05,.30)),S(t/.26)),(0,-1,0),3,pole=(.7,-.2,-.7)),L=H([.28,.04,-.49],(0,.12,-1),(-1,.1,0),26)),look=LK((.20,-2.2,1.80),.95),face={**TALK,'smile':.85})
    return Cam([[0,(.14,-1.0,1.50)],[1.10,(.15,-.90,1.50)],[1.35,(.19,-.55,1.54)],[2.4,(.20,-.50,1.54)]],[[0,(.28,.62,1.42)],[1.1,(.28,.62,1.42)],[1.35,(.28,.62,1.51)]],38,'r',5.6,fill=.35)
def S11(R):
    K=inside(R); j=pk.jar(n=0,brine=0,lid=False); J0=V((.14,-.02,1.08)); JP=lambda t:J0+V((.26,.10,-.10))*(1-S(t/.26))+V((-.03,-.02,.02))*sin(pi*min(1,t/.5))+V((0,0,.01*sin(t*3)-.03*math.exp(-max(0,t-2.15)*9)*(t>2.15))); J=J0; setj(R,j,lambda t:T(JP(t))@RO(-.10,4,'X'))
    guy(R,at=(.72,.36),yaw=-40,lean=lean(6),hands=lambda t,a:{'Right':dict(at=JP(t)+V((.085,.055,-.036)),dir=V((-.82,-.55,.0)),palm=V((0,0,1)),pole=V((-.3,.3,-.9)),grip=6,w=1.),**hands(L=H([[0,(.32,.10,-.40)],[1.15,(.32,.10,-.40)],[1.32,(.40,.28,.0)],[1.75,(.40,.28,.0)],[1.95,(.14,.30,.12)],[2.85,(.14,.30,.12)]],[[0,(0,.3,-1)],[1.15,(0,.3,-1)],[1.32,(.4,.6,.6)],[1.75,(.4,.6,.6)],[1.95,(-.5,-.3,.8)]],(-.1,.3,1),12,pole=(.7,-.3,-.7)))(t,a)},look=lambda t:(V((-.75,.2,1.55)).lerp(V((.2,-3,1.5)),S((t-.0)/.2)*(1-S((t-1.3)/.2))),.9),face=TALK)
    drop=1.95; bl=pk.money(); bl.rotation_mode='QUATERNION'; hp=lambda t:J+V((-.10-.25*(1-S((t-1.15)/.5)),-.02,.36))
    n=nelson(R,seat=False,fork=False,at=(-.66,.34),yaw=38,lean=lean(6),hands=lambda t,a:{'Left':dict(at=hp(t)+V((-.02,0,.02)),dir=V((.75,-.1,-.65)),palm=V((-.3,.9,-.3)),pole=V((-.2,-.6,-.8)),grip=[40,12][t>drop],w=S((t-.55)/.35))},look=lambda t:(J+V((0,0,.2)),1.),face={'sad':.5})
    for f in R.fr: t=R.T(f); p=n.grip('Left',min(t,drop)).translation+V((.085,0,-.075)); u=max(0,t-drop); key(bl,T(p+V((.03*u,0,0)) if u==0 else V((p.x+(J.x-p.x)*min(1,u*5),p.y+(J.y-p.y)*min(1,u*5),max(J.z+.05,p.z-4.9*u*u*.6))))@RO(1.3+.3*sin(u*9),4,'Y'),f)
    return Cam([[0,(-.02,-1.62,1.45)],[2.8,(.0,-1.40,1.43)]],(-.02,.35,1.26),33,'r',8.,fill=.2)
def S12(R):
    K=inside(R); c=1.50; sh=lambda t:S((t-.95)/.1)*(1-S((t-1.75)/.1)); J=lambda t:V((.29,.15,1.19+.09*sin(t*34)*sh(t))); G0=lambda t:RO(.42*sin(t*34+1)*sh(t),4,'Y'); tip=lambda t:S((t-2.5)/.35); MO=V((.27,.44,1.62))
    def M(t):
        q=tip(t); A=T(J(t))@G0(t)@RZ(180); B=T(MO+V((-.115,-.175,.075)))@RO(1.85,4,'Y')@RZ(180)@T((0,0,-pk.JH)); return T(A.translation.lerp(B.translation,q))@A.to_quaternion().slerp(B.to_quaternion(),q).to_matrix().to_4x4()
    j1=pk.jar(n=0,brine=0,lid=True,bill=True); j2=pk.jar(n=0,brine=0,lid=True); [setj(R,j,M) for j in(j1,j2)]
    for f in R.fr: t=R.T(f); hide(j1,t<c,f); hide(j2,t>=c,f)
    HB=(T(MO+V((-.115,-.175,.075)))@RO(1.85,4,'Y')@RZ(180)@T((0,0,-pk.JH))).inverted()@(MO+V((-.345,-.13,.02)))
    ld=[x for x in j2.children if x.name.startswith('lid')][0]; off=lambda t:S((t-2.15)/.3)
    a=guy(R,at=(.30,.60),yaw=-2,lean=lambda t:(3-7*tip(t),0),hands=lambda t,a:{'Right':dict(at=M(t)@RZ(180)@V((-.145,.035,.05)).lerp(V((.02,.115,.05)),0) if tip(t)<.02 else M(t)@(RZ(180)@V((-.145,.035,.05))).lerp(HB,tip(t)),dir=V((.55,-.8,.15)).lerp(V((.92,-.35,.15)),tip(t)),palm=V((.85,.5,0)).lerp(V((0,.05,1)),tip(t)),pole=V((-.9,.1,-.6)),grip=30,w=1.),'Left':dict(at=LH(t),dir=V((-.8,-.55,-.15)),palm=V((0,0,-1)),pole=V((.9,.1,.1)).lerp(V((.7,.2,-.7)),off(t)),grip=26,w=1.)},look=lambda t:(V((.24,-2.,1.55)).lerp(J(t)+V((0,0,.1)),.45*S((t-1.75)/.2)*(1-S((t-2.5)/.25))).lerp(V((.15,-1.9,1.85)),tip(t)),.9),face={'smile':[[0,.5],[2.2,1.]],'aa':lambda t:1.05*S((t-2.72)/.12)*(1-S((t-3.12)/.07))+.30*abs(sin((t-3.2)*15))*(t>3.2),'eyes_down':.0})
    LM=lambda t:T(LH(t)+V((-.10,-.06,-.055)))@RO(.5*off(t),4,'Y')
    for f in R.fr: t=R.T(f); key(ld,M(t).inverted()@LM(t) if t>2.15 else T((0,0,pk.JH)),f)
    q=pk.gherkin(5,.17,.030); q.rotation_mode='QUATERNION'; inj=lambda t:M(t)@T((.0,.0,.095))@RO(.16,4,'Y'); fl=2.86
    for f in R.fr:
        t=R.T(f); u=(t-fl)/.24; hide(q,c<=t and u<1,f)
        if u<=0: key(q,inj(t),f)
        else: m=a.mouth(t); A=inj(fl).translation; B=m+V((.01,.06,-.01)); d=(m+V((0,0,0))-A).normalized(); key(q,T(A.lerp(B,min(1,u)))@inj(fl).to_quaternion().slerp(d.to_track_quat('Z','Y'),min(1,u*2)).to_matrix().to_4x4(),f)
    return Cam([[0,(.20,-1.02,1.50)],[2.4,(.22,-.90,1.50)],[3.0,(.20,-.80,1.56)],[3.9,(.21,-.74,1.57)]],[[0,(.29,.5,1.44)],[2.4,(.29,.5,1.44)],[3.,(.26,.5,1.56)]],35,'r',7.,fill=.35)
def LH(t):
    """his left hand: on the lid, then away with it"""
    sh=S((t-.95)/.1)*(1-S((t-1.75)/.1)); p=V((.29+.10,.15+.06,1.19+.09*sin(t*34)*sh+pk.JH+.055)); k=S((t-2.15)/.35); return p.lerp(V((.78,.12,1.22)),k)+V((0,0,.05*sin(pi*k)))
def S13(R):
    K=inside(R); z=lambda t:-.06-.08*t-.13*max(0,t-.8)**2-1.9*S((t-2.28)/.42); spin=lambda t:-16+200*max(0,t-.25)**1.6; C=pk.SINK
    guy(R,at=lambda t:(C.x,C.y-.02,z(t)),yaw=lambda t:-10+14*sin(t*3.0) if t<.9 else -4+270*(t-.9)**1.7,floor=False,lean=lean(4),hands=hands(R=H(lambda t:V((.40,.20,.30)).lerp(V((.07,.06,.62)),S((t-1.0)/.55)),lambda t:V((.15+.35*sin(t*13)*(t<1.1),.1,1)),(0,1,0),4,pole=(.5,-.3,-.6)),L=H(lambda t:V((.28,.16,-.10)).lerp(V((.07,.06,.60)),S((t-1.0)/.55)),lambda t:V((-.3,.5,.5)).lerp(V((0,0,1)),S((t-1.0)/.4)),(0,1,0),8,pole=(.7,-.3,-.5))),look=lambda t:(V((.0,-3.,1.5)),.8 if t<1.5 else 0),face={**TALK,'smile':.7})
    nelson(R,seat=False,fork=False,at=(1.18,.92),yaw=-62,hands=SIDE,look=lambda t:(V((C.x,C.y,1.45-.3*S((t-2.1)/.3))),.95),face={'sad':.4})
    w=pk.clear_mix('Swirl',(.66,.86,.92),.30); o=base.mesh('sw',[(pk.BX*.96*x/12,pk.BY*.96*y/12,0) for x in range(-12,13) for y in range(-12,13)],[(i*25+j,(i+1)*25+j,(i+1)*25+j+1,i*25+j+1) for i in range(24) for j in range(24)],w); o.location=(C.x,C.y,C.z-.06)
    def sw(t):
        P=np.array([(pk.BX*.96*x/12,pk.BY*.96*y/12) for x in range(-12,13) for y in range(-12,13)]); r=np.hypot(P[:,0]/pk.BX,P[:,1]/pk.BY); a=np.arctan2(P[:,1],P[:,0]); dn=.20*S((t-2.3)/.75); zz=.012*np.sin(a*2+r*9-t*12)-.05*np.exp(-(r*3)**2)-dn; o.data.vertices.foreach_set('co',np.stack([P[:,0],P[:,1],zz],1).astype(np.float32).ravel()); o.data.update()
    R.tick.append(sw); pl=plug(); up_=lambda t:S((t-3.10)/.22)*(1-S((t-3.74)/.2)); hp=lambda t:V((C.x,C.y-.02,C.z-.55+.72*up_(t)))
    arm=armonly(R,hp); hold=lambda t:arm.grip('Right',t).translation+V((-.005,-.010,.070))
    for f in R.fr: t=R.T(f); key(pl,T(hold(t) if t<3.85 else V((C.x,C.y,C.z-.205)))@RO(.30*(t<3.85),4,'X'),f)
    return Cam([[0,(.18,-1.75,1.55)],[2.2,(.14,-1.55,1.55)],[2.85,(-.16,.42,1.66)],[4.4,(-.18,.50,1.63)]],[[0,(.14,1.5,1.32)],[2.2,(.10,1.5,1.30)],[2.85,(-.33,1.5,.93)],[4.4,(-.34,1.5,.92)]],36,(C.x,C.y,1.3),8.,fill=.15)
def plug():
    e=base.empty('plug'); e.rotation_mode='QUATERNION'; k=base.mat('Plug',(.03,.03,.032),.45,Coat_Weight=.4); base.lathe([(0,0),(.050,0),(.064,.030),(0,.030)],k,28,'pg',e,cap=False); base.tube([(.0,0,.03),(.022,0,.045),(.022,0,.065),(0,0,.080),(-.022,0,.065),(-.022,0,.045),(0,0,.03)],.0055,base.mat('PlR',(.8,.8,.82),.2,1.),8,'pr',e); return e
def armonly(R,hp):
    """his arm on its own, up out of the drain"""
    h=reg.man(); a=X.Actor(h,STAND['clip'],at=(0,0),yaw=0,pin=True,floor=False,scb=lambda t:{'Head':.01},hands=lambda t,a:{'Right':dict(at=hp(t),dir=V((.05,-.25,.97)),palm=V((0,-.95,-.25)),pole=V((-.3,.3,-1)),grip=38,w=1.)}); a.ct=STAND['ct']; a.turn=0
    a.world=lambda t=None:Matrix(); sh=a.solve(0)[1]['RightArm'].copy(); a._memo.clear(); a.world=lambda t=None:T(hp(a.tw if t is None else t)+V((0,0,-.53))-V((sh.x,sh.y,sh.z)))
    a.bake(R.fr); drop=[n for n in h.parts if n.startswith(('eyes','eyebrows','eyelashes','teeth','tongue','hair'))]
    import man as MN
    for n,o in h.parts.items():
        if n in drop: o.hide_render=True
    for f in R.fr: 
        for n,o in h.parts.items(): o.hide_render=(n in drop) or not 3.06<R.T(f)<4.0; o.keyframe_insert('hide_render',frame=f)
    return a
