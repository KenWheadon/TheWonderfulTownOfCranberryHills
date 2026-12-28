"""The shot list of "THE BOWL". Seconds from the start of each shot. A unit's own space: front -Y, up +Z (away from the wall), +X down the wall."""
import math, random
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p); S2=(('Left',1),('Right',-1))
def W(*a,**k): import units as U; return U.wall(*a,**k)
at=lambda *p:(lambda t:(V(p),.6))
def to(fn,w=.7): return lambda t:(V(fn(t)),w)
# ---------- riders who do something special
def bag_up(t,s):
    """both hands hold the giant bag over the head"""
    k=smooth((t-.05)/.4); y=.12+.03*osc(t,3); return {S:dict(at=V((sx*(.30+.12*k),y,1.02+.62*k)),dir=(sx*.15,-.1,1),palm=(-sx,0,.1),grip=26,pole=(sx,.35,-.3)) for S,sx in S2}
BAGC=lambda t:V((0,.16,2.42+.03*osc(t,4)))
def grab(t,s,d):
    h=dict(d['hands']); h['Left']=dict(at=(.50,-.62,1.22+.02*osc(t,6)),dir=(-.75,-.35,.0),palm=(0,-.9,-.35),grip=58,pole=(.8,.3,-.5)); return dict(hands=h,twist=8,spine=20)
HAND=V((.44,-.70,1.19))
def caught(gap,x=0.):
    """the tail, held in agent 1's fist"""
    def tail(t,s):
        import units as U; M=U.behind(s.path,t,gap,x); h=M@HAND; q=lambda d,z:(lambda B_:B_.translation+B_.to_3x3()@V((.42*osc(t,1.7,d*1.3),0,z+.22*osc(t,1.3,d))))(U.behind(s.path,t,d,x))
        a=V((0,.75,.86)); L=[q(gap+6.6,1.1),q(gap+5,1.0),q(gap+3.4,1.0),M@V((.50+.1*osc(t,1.7),1.75,.95+.1*osc(t,1.4))),h+M.to_3x3()@V((.10,.60,-.16)),h]
        for u in(.25,.5,.75): p=h.lerp(a,u); p+=V((.10*osc(t,2.6,u*9),0,.10*osc(t,2.2,u*7)+.10*math.sin(math.pi*u))); L.append(p)
        return L+[a,V((0,.34,.88)),V((0,.17,1.02)),V((0,.10,1.22))]
    return tail
def megaphone(t,s,d):
    M=d['M']; h=dict(d['hands']); q=M@V((-.13,-.30,1.50+.01*osc(t,3))); h['Right']=dict(at=q,dir=(-.1,-.55,.8),palm=(.55,-.8,0),grip=56,pole=(-1,.2,-.5)); return dict(hands=h,head=(0,-2+3*osc(t,1.6),0))
def mega_at(t,s,G): return Matrix.Translation(G.translation+V((.045,-.02,.045)))@Matrix.Rotation(math.radians(-3),4,'X')
def shield(t,s,d):
    k=smooth((t-.45)/.2); h=dict(d['hands']); M=d['M']; h['Left']=dict(at=(.16+.05*osc(t,4),-.38,1.52+.05*osc(t,5)),dir=(-.8,-.1,.5),palm=(0,-1,0),grip=6,pole=(.9,-.2,-.5),w=k); return dict(hands=h,head=(14*osc(t,2.1),10,8*osc(t,1.7)))
def throw(t,s):
    M=Matrix.Translation((0,.22,.83)); hz=1.0
    a=curve([[0,0],[.55,0],[.95,1],[1.45,1],[1.62,2],[2.6,2]],t); fold=V((.10,-.18,1.33)); back=V((-.52,.16,1.38)); out=V((-.34,-.62,1.48)); p=fold.lerp(back,min(1,a)).lerp(out,max(0,a-1)); q=min(1,a)
    return dict(hands={'Left':dict(at=M@V((-.10,-.22,1.30)),dir=(-.9,.15,.15),palm=(0,1,0),grip=18,pole=(1,.1,-.6)),'Right':dict(at=M@p,dir=V((.9,0,.12)).lerp(V((-.35,-.6,.7)),q),palm=V((0,1,0)).lerp(V((.3,-.9,-.2)),q),grip=18+20*(1-max(0,a-1))*q,pole=(-1,.2,-.6))},spine=4*(a>1))
def flap(t,s):
    u=osc(t,1.9); M=Matrix.Translation((0,.22,.83)); k=smooth(t/.25)
    return dict(spine=4,feet={S:((sx*.09,.02+.10*smooth((t-.7)/.5),-.02),10+45*smooth((t-.7)/.4),14) for S,sx in S2},knee=.3,hands={S:dict(at=M@V((sx*(.66-.10*abs(u)),.02,1.38+.50*u)),dir=(sx*1.,0,.55*osc(t,1.9,-.9)),palm=(0,0,-1),grip=4,pole=(sx*.3,.8,-.5),w=k) for S,sx in S2})
def lotus(t,s): return dict(M=Matrix.Translation((0,0,.03+.03*osc(t,.8))),spine=0,head=(0,0,2*osc(t,.4)))
def rug_path(t): a=.55*(t-2.1); return Matrix.Translation((27*math.sin(a)*1.,-6-27*math.cos(a)*.35,19+1.2*t+.35*osc(t,.45)))@Matrix.Rotation(math.pi/2+a*.55,4,'Z')@Matrix.Rotation(math.radians(8*osc(t,.33)),4,'Y')@Matrix.Rotation(math.radians(-5),4,'X')
def lift_path(t):
    import bowl as B, units as U
    A=U.wall(.4,1.45,9.6)(min(t,.75)+.0); u=smooth((t-.7)/2.6); a=A.translation; e=a.lerp(V((.6,.4,11.6)),u); q=A.to_quaternion(); f=(V((-2.2,-3.4,8.))-a); yaw=math.atan2(f.x,-f.y); q=q.slerp((Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(math.radians(18*math.sin(math.pi*u)),4,'X')).to_quaternion(),smooth((t-.6)/1.0)); M=q.to_matrix().to_4x4(); M.translation=e+V((0,0,.10*osc(t,1.9,.8)*smooth((t-.7)/.4))); return M
def fbi_in(t0,y,v=9.): 
    def P(t): x=16.-v*max(-9,t-t0); return Matrix.Translation((x,y,.02))@Matrix.Rotation(-math.pi/2+math.radians(1.5*osc(t,1.3)),4,'Z')
    P.th=lambda t:0; P.s=lambda t:3; return P
def sink(t0): return lambda t:9.2-2.6*smooth((t-t0)/2.2)
def swim(k,x,y,yaw,dz,ph):
    def pose(t,hp,hz):
        return dict(M=Matrix.Translation((x,y,3.05-hz-.32+dz(t)+.05*osc(t,.8,ph)))@Matrix.Rotation(math.radians(yaw+6*osc(t,.6,ph)),4,'Z')@Matrix.Rotation(math.radians(5*osc(t,.7,ph)),4,'Y'),hips=(0,hp.y,hz),spine=4,head=(8*osc(t,.7,ph),-8,8*osc(t,.9,ph)))
    return pose
ALL=dict(clown=('Clown',lambda:W(-.45,1.3,8.5),{}),pig=('Pig',lambda:W(-1.05,1.3,9.9,ph=1),{}),gamer=('Gamer',lambda:W(-1.45,1.3,8.3,ph=2),{}),uni=('Uni',lambda:W(-1.95,1.3,9.7,ph=3),dict(dens=.35)),chef=('Chef',lambda:W(-2.60,1.3,8.6,ph=5),{}),snake=('Snake',lambda:W(-2.95,1.3,9.9,ph=4),{}))
def some(*n,dth=0.,**o): return {k:(ALL[k][0],(lambda P=ALL[k][1]:P()),dict(ALL[k][2],**o.get(k,{}))) for k in n}
FB=dict(riga=('Rig',lambda:W(-1.0,1.5,9.4,ph=1.5),dict(agents=(1,2),beasts=('llama','duck'))),rigb=('Rig',lambda:W(-1.75,1.5,8.9,ph=2.5),dict(agents=(3,4),beasts=('ox','tortoise'))),fed=('Fed',lambda:W(-2.55,1.5,9.6,ph=.5),dict(beasts='bear',horn=False)))
LV=1.1
SHOTS=[
 dict(id='S01',s=4.6,title='The Bowl',size='Wide, crane down',text='Night at the fair. A wooden bowl, a roaring crowd, and every character from the earlier films riding round the walls.',vo=[('n1',.1,'off')],board=[2.6],units=some('clown','pig','gamer','uni','chef','snake'),
  cam=dict(at=[[0,(3.0,-10.2,12.4)],[4.6,(.6,-3.6,6.6)]],look=[[0,(-.2,1.5,2.4)],[4.6,(0,4.5,3.4)]],lens=22,focus=11.,fstop=11)),
 dict(id='S02',s=2.7,title='No hands',size='Medium',text='The Cheeto Clown, in the smallest car on the wall.',vo=[('c1',.25)],board=[1.1],units=dict(clown=('Clown',lambda:W(1.,1.5,9.2),dict(mode='nohands',light=False,look=at(1.4,-3.2,1.5)))),face=dict(c=dict(smile=[[0,.9]],shock=[[0,.3]])),
  cam=dict(on='clown',at=[[0,(1.75,-2.65,1.45)],[2.7,(1.45,-2.3,1.5)]],look=(0,.18,1.0),lens=34,focus='c',fstop=4,up=.72)),
 dict(id='S03',s=2.7,title='Zero brakes',size='Medium wide',text='The pig man, on the tandem, with all four of his legs.',vo=[('p1',-1.15)],board=[1.3],units=dict(pig=('Pig',lambda:W(2.6,1.55,9.5),dict(light=False,look=at(2.6,-2.4,1.4)))),face=dict(p=dict(smile=[[0,.9]],shock=[[0,.5]])),
  cam=dict(on='pig',at=[[0,(2.7,-2.3,1.2)],[2.7,(2.5,-1.6,1.35)]],look=[[0,(0,-.12,.98)],[2.7,(0,0,.98)]],lens=31,focus='p',fstop=4,up=.7)),
 dict(id='S04',s=3.5,title='So portable',size='Medium',text='The gamer, still wearing the giant "portable" console. He is not looking where he is going.',vo=[('g1',.1)],board=[1.5],units=dict(gamer=('Gamer',lambda:W(4.,1.5,9.0),dict(look=lambda t:(V((.0,-.6,1.3)).lerp(V((2.2,-.6,1.9)),smooth((t-.3)/.4)),.8)))),face=dict(g=dict(smile=[[0,.8]],shock=[[0,.3]])),
  cam=dict(on='gamer',at=[[0,(2.15,-.45,1.95)],[3.5,(1.85,-.25,2.0)]],look=(0,-.12,1.30),lens=28,focus='g',fstop=4,up=.7)),
 dict(id='S05',s=2.8,title='Cart and unicorn',size='Tracking',text='The unicorn, towing the cart man in his shopping cart.',board=[1.3],units=dict(uni=('Uni',lambda:W(5.6,1.6,9.3),dict(dens=1.,look=at(3.2,-1.5,1.7)))),face=dict(n=dict(grin=[[0,1.]],aa=[[0,.35]])),
  cam=dict(on='uni',at=[[0,(2.5,-3.4,2.9)],[2.8,(2.7,-1.6,2.9)]],look=[[0,(0,.6,1.0)],[2.8,(0,1.2,1.0)]],lens=23,focus=4.4,fstop=5,up=.7)),
 dict(id='S06',s=3.5,title='Everything is up',size='Medium',text='The manhole man, with seven metres of himself flapping behind.',vo=[('m1',.05)],board=[1.6],units=dict(snake=('Snake',lambda:W(1.4,1.5,9.2),dict(look=at(1.6,-3.,1.6)))),face=dict(m=dict(smile=[[0,.8]],shock=[[0,.3]])),
  cam=dict(on='snake',at=[[0,(1.75,-2.75,1.75)],[3.5,(1.5,-2.3,1.7)]],look=[[0,(.0,.3,1.18)],[3.5,(0,.15,1.25)]],lens=30,focus='m',fstop=5,up=.72)),
 dict(id='S07',s=2.5,title='Perfectly calm',size='Full',text='Sushi Man. Standing on the saddle. Arms folded.',board=[1.2],units=dict(chef=('Chef',lambda:W(3.4,1.5,9.4),{})),
  cam=dict(on='chef',at=[[0,(2.5,-3.3,1.35)],[2.5,(2.1,-2.8,1.45)]],look=(0,.05,1.38),lens=27,focus='s',fstop=5,up=1.)),
 dict(id='S08',s=3.0,title='F.B.I.!',size='Low wide',text='The wall explodes. An FBI car and two motorcycles with sidecars come through it.',vo=[('f1',.45)],board=[.75,1.35],hole='patch',burst=.29,units=dict(fed=('Fed',lambda:fbi_in(-.58,0.),dict(horn=False)),riga=('Rig',lambda:fbi_in(.10,.75),dict(agents=(1,2))),rigb=('Rig',lambda:fbi_in(.62,-.35),dict(agents=(3,4)))),
  cam=dict(at=[[0,(-3.0,-2.1,1.25)],[3.2,(-3.2,-2.2,1.35)]],look=[[0,(5.5,.2,1.5)],[3.2,(4.8,.0,1.4)]],lens=23,focus=6.,fstop=7,shake=[[.4,0],[.47,.05],[1.6,.012],[3.2,.006]])),
 dict(id='S09',s=3.6,title='Pull over!',size='Medium',text='The agent in charge has found his man. It is the one with the manhole on his head.',vo=[('f2',.12)],board=[1.5],hole=1,units=dict(fed=('Fed',lambda:W(1.,1.4,9.),dict(pb=megaphone,mega=mega_at,look=at(1.0,-6,1.9)))),face=dict(f=dict(frown=[[0,.9]])),
  cam=dict(on='fed',at=[[0,(1.05,-3.4,1.75)],[3.6,(.85,-2.9,1.85)]],look=(-.12,.1,1.42),lens=33,focus='a6',fstop=5,up=.75)),
 dict(id='S10',s=2.0,title='What manhole?',size='Close-up',text='He has no idea what they mean.',vo=[('m2',.35)],board=[1.2],hole=1,units=dict(snake=('Snake',lambda:W(2.4,1.5,9.2),dict(look=lambda t:(V((1.2,1.6,1.9)).lerp(V((1.1,-2.4,1.7)),smooth((t-.05)/.3)),.85)))),face=dict(m=dict(shock=[[0,.2],[.4,.9]],smile=[[1.4,0],[1.7,.6]])),
  cam=dict(on='snake',at=[[0,(.85,-1.75,1.72)],[2.,(.75,-1.6,1.74)]],look=(0,.0,1.62),lens=36,focus='m',fstop=4,up=.8)),
 dict(id='S11',s=4.5,title='How much of him is there?',size='Tracking',text='Agent One gets hold of the tail. There is a lot more tail after that.',vo=[('a1',.1)],board=[2.6],hole=1,units=dict(snake=('Snake',lambda:W(1.,1.45,9.3),dict(rings=400,tail=caught(4.4))),riga=('Rig',lambda:W(1.-4.4/7.86,1.45,9.3),dict(agents=(1,2),pa=grab,look=lambda t:(V((.2,-4,1.6)).lerp(V((1.4,3.,1.6)),smooth((t-2.4)/.4)),.75)))),face=dict(a=dict(smile=[[0,.8],[2.3,.8],[2.6,0]],shock=[[2.3,0],[2.7,1]])),
  cam=dict(on='riga',at=[[0,(1.9,-3.3,2.5)],[4.5,(2.1,-2.2,2.4)]],look=[[0,(.1,-.4,1.1)],[2.3,(.1,-.2,1.1)],[4.5,(.2,.35,1.1)]],lens=27,focus='a1',fstop=6,up=.7)),
 dict(id='S12',s=3.1,title='Clown!',size='Medium close-up',text='The manhole man calls for help.',vo=[('m3',.05)],board=[.9],hole=1,units=dict(snake=('Snake',lambda:W(3.,1.45,9.3),dict(rings=400,tail=caught(4.4),look=lambda t:(V((2.4,-1.8,1.9)).lerp(V((3.2,.3,1.75)),smooth((t-.7)/.25)*(1-smooth((t-1.75)/.25))),.75))),riga=('Rig',lambda:W(3.-4.4/7.86,1.45,9.3),dict(agents=(1,2),pa=grab))),face=dict(m=dict(shock=[[0,1]],sad=[[0,.4]])),
  cam=dict(on='snake',at=[[0,(1.15,-1.75,1.85)],[3.1,(1.0,-1.6,1.85)]],look=(.0,.35,1.42),lens=27,focus='m',fstop=7,up=.75)),
 dict(id='S13',s=3.1,title="Who's hungry?",size='Medium wide, low',text='The clown has been saving this one. The biggest bag ever made. Rrrip.',vo=[('c2',.1)],board=[.9,2.4],hole=1,units=dict(clown=('Clown',lambda:W(.4,1.45,9.0),dict(mode='bag',nobag=1,light=False,hands=bag_up,look=lambda t:(V((1.6,-3,1.6)),.7)))),bigbag=1.35,jet=dict(on='clown',t0=1.45,t1=3.2,n=1500,at=(0,.2,3.05),v=(0,7.5,3.0),speed=11.),face=dict(c=dict(smile=[[0,1]],shock=[[0,.4],[1.4,.4],[1.5,1]])),
  cam=dict(on='clown',at=[[0,(1.2,-3.5,1.75)],[3.1,(1.3,-3.9,1.85)]],look=[[0,(0,.1,1.55)],[3.1,(0,.2,1.85)]],lens=25,focus='c',fstop=5,up=.72,shake=[[1.4,0],[1.5,.03],[3,.012]])),
 dict(id='S14',shutter=.12,s=2.7,title='Not the face',size='Medium',text='Chips. At speed. In the face.',vo=[('a2',.2)],board=[1.5],hole=1,units=dict(riga=('Rig',lambda:W(2.,1.45,9.3),dict(agents=(1,2),pa=shield,look=at(.6,-4,1.5)))),stuck=1,jet=dict(on='riga',t0=.05,t1=2.7,n=2600,at=(-.95,-4.6,1.6),v=(.4,13.5,.9),speed=11.4,spread=.8,box=(.55,.4,.42)),face=dict(a=dict(frown=[[0,.6]],shock=[[0,.6]])),
  cam=dict(on='riga',at=[[0,(1.35,-2.9,1.55)],[2.7,(1.15,-2.6,1.55)]],look=(-.22,.0,1.12),lens=30,focus='a1',fstop=6,up=.75,shake=[[0,.004],[.5,.016],[2.7,.016]])),
 dict(id='S15',s=4.1,title='Too many chips',size='Wide',text='It does not stop. The bowl starts to fill up, and the FBI slide down into it.',board=[1.2,3.4],hole=1,units={**some('clown',clown=dict(mode='bag',nobag=1,hands=bag_up)),'riga':('Rig',lambda:W(-.15,.85,sink(.9)),dict(agents=(1,2),pa=shield)),'rigb':('Rig',lambda:W(-.70,.85,sink(1.4)),dict(agents=(3,4))),'fed':('Fed',lambda:W(-1.30,.85,sink(1.9)),dict(horn=False))},bigbag=-1,jet=dict(on='clown',t0=-1.6,t1=4.1,n=9000,at=(0,.2,3.05),v=(0,8.,1.5),speed=11.,spread=2.2),level=lambda t:-.3+3.2*smooth((t+.4)/4.6),
  cam=dict(at=[[0,(-1.0,-5.6,7.6)],[4.1,(.8,-5.6,7.4)]],look=[[0,(1.6,2.6,2.4)],[4.1,(-1.6,2.6,2.6)]],lens=22,focus=10.,fstop=11)),
 dict(id='S16',noblur=1,s=5.8,title='Drowning',size='Medium, at chip level',text='Six agents, up to their chests in chips. This is how it ends. Then one of them tastes it.',vo=[('f3',-.65)],board=[1.2,4.6],hole=1,level=lambda t:3.05,swim=1,cam=dict(at=[[0,(.40,-2.7,4.05)],[5.8,(.18,-1.75,3.95)]],look=[[0,(0,.5,3.52)],[5.8,(-.02,.2,3.55)]],lens=30,focus='a6',fstop=4.5)),
 dict(id='S17',s=2.0,title='They are not done',size='Low wide',text='Engines. The FBI erupt out of the chips and go straight back up the wall.',board=[1.0],hole=1,level=lambda t:2.4-.4*t,erupt=1,units=dict(riga=('Rig',lambda:W(1.05,1.5,lambda t:6.2+3.4*smooth((t-.05)/1.2)),dict(agents=(1,2))),rigb=('Rig',lambda:W(.35,1.5,lambda t:6.0+3.2*smooth((t-.4)/1.2)),dict(agents=(3,4))),fed=('Fed',lambda:W(-.5,1.5,lambda t:5.9+3.4*smooth((t-.65)/1.2)),dict(horn=False))),
  cam=dict(at=[[0,(-2.4,-2.2,3.5)],[2.,(-2.4,-2.2,3.7)]],look=lambda t:(5.5*math.cos(.95+1.1*t),5.5*math.sin(.95+1.1*t),3.3),lens=23,focus=6.5,fstop=8,shake=[[0,.01],[.3,.03],[2,.006]])),
 dict(id='S18',s=2.8,title='Order up',size='Medium',text='Sushi Man reaches into his sleeve.',vo=[('s1',.1)],board=[1.25,1.75],hole=0,level=lambda t:LV,units=dict(chef=('Chef',lambda:W(4.4,1.5,9.8),dict(pose=throw,look=lambda t:(V((-1.6,-3.6,2.0)),.7*smooth((t-.3)/.3))))),toss=1.60,
  cam=dict(on='chef',at=[[0,(-1.15,-2.95,2.05)],[2.8,(-1.0,-2.7,2.05)]],look=(-.10,.05,2.02),lens=30,focus='s',fstop=5,up=.8)),
 dict(id='S19',s=3.6,title='Poof, poof, poof',size='Wide, panning',text='Three pieces of magic sushi. The motorcycles, the sidecars and the car turn into a llama, a duck, an ox, a tortoise and a bear.',board=[.5,1.35,2.9],hole=0,level=lambda t:LV,units=dict(riga=('Rig',lambda:W(1.05,1.0,9.2),dict(agents=(1,2),beasts=('llama','duck'),swap=.80)),rigb=('Rig',lambda:W(.42,1.0,9.0,ph=2),dict(agents=(3,4),beasts=('ox','tortoise'),swap=1.30)),fed=('Fed',lambda:W(-.35,1.0,9.2,ph=3),dict(beasts='bear',swap=1.80,horn=False))),poof=dict(riga=.8,rigb=1.3,fed=1.8),
  cam=dict(at=[[0,(-1.6,-1.2,3.3)],[3.6,(-1.4,-1.0,3.4)]],look=lambda t:(6.2*math.cos(.42+1.0*t),6.2*math.sin(.42+1.0*t),3.1),lens=27,focus=7.,fstop=9,up=.45,upon='rigb')),
 dict(id='S20',s=4.6,title='Keep driving',size='Medium',text='Agent One reports a problem. It is not considered a problem.',vo=[('a3',.15),('f4',3.05)],board=[1.8,3.7],hole=0,level=lambda t:LV,units=dict(riga=('Rig',lambda:W(2.4,1.35,10.0),dict(agents=(1,2),beasts=('llama','duck'),look=lambda t:(V((.5,-3.4,2.7)).lerp(V((1.9,2.4,2.4)),smooth((t-.15)/.25)*(1-smooth((t-3.9)/.3))),.8))),fed=('Fed',lambda:W(2.4-3.3/7.9,1.35,9.1,ph=1),dict(beasts='bear',horn=False,look=lambda t:(V((-.6,-4.,2.2)),.6)))),face=dict(a=dict(shock=[[0,.7]]),f=dict(frown=[[0,.5]])),
  cam=dict(on='riga',at=[[0,(1.75,-2.9,3.1)],[2.9,(1.8,-2.5,3.1)],[3.4,(1.9,-1.2,3.1)],[4.6,(1.9,-1.1,3.1)]],look=[[0,(.0,.2,1.75)],[2.9,(.05,.3,1.75)],[3.4,(.6,2.6,1.85)],[4.6,(.6,2.6,1.85)]],lens=27,focus='a1',fstop=8,up=.7)),
 dict(id='S21',s=2.8,title='Nothing has changed',size='Wide',text='The chase goes on exactly as before.',board=[1.4],hole=0,level=lambda t:LV,units={**some('snake','clown','pig'),**FB},cam=dict(at=[[0,(-2.6,-7.4,8.4)],[2.8,(-1.8,-6.9,8.1)]],look=(.2,1.4,2.5),lens=22,focus=10.,fstop=11)),
 dict(id='S22',s=4.0,title='Just a day in the life',size='Medium',text='Sushi Man considers all of this.',vo=[('s2',.25)],board=[2.6],hole=0,level=lambda t:LV,units=dict(chef=('Chef',lambda:W(5.,1.45,9.9),dict(look=lambda t:(V((-3.0,1.4,1.8)).lerp(V((.9,-3.4,2.3)),smooth((t-1.0)/.5)),.75))),riga=('Rig',lambda:W(5.-4.2/7.9,1.45,8.9,ph=2),dict(agents=(1,2),beasts=('llama','duck')))),
  cam=dict(on='chef',at=[[0,(.95,-2.6,2.2)],[4.,(.75,-2.15,2.25)]],look=(.05,.1,2.08),lens=31,focus='s',fstop=5,up=.8)),
 dict(id='S23',s=3.5,title='He just flaps',size='Wide, looking up',text='He flaps his arms. It works.',board=[.5,2.2],hole=0,level=lambda t:LV,units=dict(chef=('Chef',lambda:lift_path,dict(nobike=1,pose=flap,look=None)),bike=('Bike',lambda:W(.4,1.45,9.6),{})),
  cam=dict(at=[[0,(-.6,-2.2,3.9)],[3.5,(-1.0,-2.6,4.0)]],look=lambda t:(lambda p:(p.x,p.y,p.z+.9))(lift_path(max(0,t-.06)).translation+lift_path(t).to_3x3().col[2]*.5),lens=37,focus='s',fstop=8)),
 dict(id='S24',s=4.4,title='That is my rug',size='Wide, in the sky',text='And there he goes, on the rug from Rug Pull. A voice from below wants it back.',vo=[('c3',1.7,'off')],board=[1.6],hole=1,moon=1,level=lambda t:LV,units=dict(chef=('Chef',lambda:rug_path,dict(nobike=1,pose=lotus,look=lambda t:(V((-2.,-3.,.4)),.5*smooth((t-2.1)/.4)*(1-smooth((t-3.4)/.4))))),),rug=1,
  cam=dict(on='chef',at=[[0,(-3.0,-3.0,.95)],[4.4,(-3.3,-2.2,1.0)]],look=[[0,(0,.1,.95)],[4.4,(.1,.1,.95)]],lens=24,focus='s',fstop=9,up=.25)),
 dict(id='S25',s=3.9,title='Needs salsa',size='Medium close-up',text='The clown tries one.',vo=[('c4',.0)],board=[.6,2.9],hole=0,level=lambda t:LV,units=dict(clown=('Clown',lambda:W(1.8,1.3,9.0),dict(mode='chip',light=False,look=lambda t:(V((1.0,-3.0,1.5)),.7*smooth((t-1.7)/.5))))),face=dict(c=dict(smile=[[0,.4],[2.2,.3],[3.4,.9]],shock=[[0,.2]])),chew=[[0,0],[.45,0],[.6,1],[2.2,1],[2.4,0]],
  cam=dict(on='clown',at=[[0,(.85,-1.75,1.5)],[3.9,(.7,-1.5,1.5)]],look=(.0,.22,1.05),lens=40,focus='c',fstop=4,up=.75)),
 dict(id='S26',noblur=1,s=3.2,title='Chip bowl',size='From directly above',text='From up here, it is just a bowl of chips.',board=[2.0],hole=0,level=lambda t:2.3,units={**some('clown','pig','gamer','snake'),'riga':FB['riga']},cam=dict(at=[[0,(.0,-.6,15.5)],[3.2,(.0,-.6,24.5)]],look=(0,0,2.),lens=24,focus='look',fstop=16)),
]
START={};TOTAL=0.
for s in SHOTS: START[s['id']]=TOTAL; TOTAL+=s['s']
