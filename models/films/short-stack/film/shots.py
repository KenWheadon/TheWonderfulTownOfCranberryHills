"""SHORT STACK, version 2. 24 pictures a second, metres and seconds.
p the pancake man; b businessman, f foodie, t trucker, n Nana, others from uniform.py.
view 'W' looks from behind the counter to the windows (right = +X), 'K' towards the kitchen (right = -X). yaw 0 faces the kitchen, 180 the windows, 90 faces +X.
Pancakes are counted from the bottom, 0 to 9; his face is on 6 to 9. Angles on him: 0 front, 90 his left."""
import math
from mathutils import Vector, Matrix
from motion import curve, smooth
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=smooth; Z0=1.05
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """places relative to his chest: x outwards, y forwards, z up"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); G,P=a.solve(t); c=P['Spine2']; o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=M@f(ev(h['dir'],t)),palm=M@f(ev(h['palm'],t)),pole=M@f(h['pole']),grip=ev(h['grip'],t),w=ev(h['w'],t))
        return o
    return go
def P(x,y,yaw=0,p=0.,lean=4.,**k):
    d=dict(clip='77_02',t0=1.+p*2,time=.30,at=(x,y),yaw=yaw,lean=(lean if callable(lean) else (lambda t:(lean+.8*sin(t*1.6+p),.8*sin(t*1.1+p)))),pin=True,face={}); d.update(k); return d
def at(p,w=.95): return lambda t:(V(ev(p,t)),w)
def C(at,look,lens,focus,fstop=9.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
def quake(a,t0=0,t1=99,f=9): return lambda t:(a*sin(t*2*pi*f),a*.6*sin(t*2*pi*f*.83+1),0) if t0<t<t1 else (0,0,0)
def loop(a,b,sp=1.,o=0.): return lambda t:a+((t+o)*sp)%(b-a)
def oval(rx,ry,cx,cy,T,off,dirn=1):
    def f(t): a=dirn*2*pi*(t/T+off); dx,dy=-rx*sin(a)*dirn,ry*cos(a)*dirn; return cx+rx*cos(a),cy+ry*sin(a),math.degrees(math.atan2(dy,dx))+90
    return f
front=lambda L:[(t,k,a*.62) for t,k,a in L]
def bite(k,a,dp=.11,r=.085,t=-1): return dict(k=k,a=a,dp=dp,r=r,t=t)
rub=lambda f=5.,a=.05:(lambda t:0)
flail=hands(L=H(lambda t:(.36+.10*sin(t*17),.10+.12*sin(t*13),.42+.10*sin(t*19)),(.2,.1,1),(-1,.3,0),6),R=H(lambda t:(.36+.10*sin(t*16+2),.10+.12*sin(t*14+1),.42+.10*sin(t*18+2)),(.2,.1,1),(-1,.3,0),6))
begging=hands(L=H(lambda t:(.03,.42,-.02+.02*sin(t*9)),(-.05,.35,1),(-1,0,0),4),R=H(lambda t:(.03,.42,-.02+.02*sin(t*9)),(-.05,.35,1),(-1,0,0),4))
out=lambda x,y,z,**k:H((x,y,z),(.2,.6,.6),(-1,0,0),14,**k)
YEL,RED,GRY=(.90,.50,.016),(.50,.010,.005),(.20,.20,.19)
mus=lambda k:dict(col=YEL,rough=.22,keys=k,seed=0.); ket=lambda k:dict(col=RED,rough=.18,keys=k,seed=5.3); cem=lambda k:dict(col=GRY,rough=.75,keys=k,seed=9.1,scale=7.)
FL=(0,2.05)      # his place on the open floor
B1=[bite(3,-62),bite(4,-46,.08,.07),bite(3,-84,.09,.07)]
B2=B1+[bite(1,-70,.12,.09),bite(2,64,.13,.09),bite(4,60,.09,.07)]
B3=B2+[bite(1,55,.12,.08),bite(3,60,.13,.09),bite(8,120,.10,.08)]
B4=B3+[bite(7,88,.12,.08),bite(5,80,.12,.09)]
B5=B4+[bite(0,-60),bite(0,64),bite(6,-86,.12,.09),bite(9,-120,.11,.09)]
B6=B5+[bite(8,-95,.12,.09),bite(7,-80,.10,.08),bite(9,95,.12,.08),bite(3,40,.08,.07)]
crowd=lambda *L:{w:P(x,y,yw,i*1.3,fork=fk,**k) for i,(w,x,y,yw,fk,k) in enumerate(L)}
fishy=lambda t=-9:[dict(w='mackerel',on=3,m=Matrix.Translation((.10,-.285,.02))@Matrix.Rotation(.5,4,'Y'),t=t),dict(w='mackerel',on=8,m=Matrix.Translation((-.245,-.12,.03))@Matrix.Rotation(-1.05,4,'Z')@Matrix.Rotation(1.2,4,'Y'),t=t)]
def pick(w,t): return [dict(x,**({'t':q} if q else {})) for x,q in zip(w,t)]
mad={'mad':[[0,.9]]}; pan={'panic':[[0,1.]]}
def ringfork(a,e,i,k):
    a,e=math.radians(a),math.radians(e); d=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
    def f(t,R):
        c=R.A['p'].mouth(0)+V((0,0,.08)); tip=c+d*(k(t)+.02*sin(t*2+i*2)); q=(-d).to_track_quat('Z','Y'); return Matrix.Translation(tip+d*.141*1.9)@q.to_matrix().to_4x4()@Matrix.Rotation(i,4,'Z')
    return f
def shov(t):
    """Nana's shovel: in under him, then up and over the shoulder"""
    u=S((t-1.55)/.47); q=S((t-2.30)/.40); tip=V((-.62+.80*u-.75*q,2.05,1.04+.62*q)); d=V((1,0,-.02+.9*q)).normalized(); return Matrix.Translation(tip-d*.92)@(-d).to_track_quat('Z','Y').to_matrix().to_4x4()
def nozzle(R,S_,t,o): p=R.A['p'].grip(S_,t).translation; m=R.A['p'].mouth(t)+V(o); return p+(m-p).normalized()*.165
SHOTS=[
 dict(id='S01',s=5.0,board=[1.0,3.9],name='Just a guy',size='Close-up',view='W',cond=False,vo=[('p1',1.75)],what='A man has his morning coffee. He is also a stack of pancakes. Loud chewing. "Excuse me? Are you... EATING me?"',bites=B1,
  hero=P(0,.95,0,hands=hands(R=H([[0,(.20,.50,.06)],[.9,(.20,.50,.02)]],(-.6,.6,.1),(0,.3,1),50)),hold=dict(Right='mug'),turn=dict(Right=Matrix.Translation((0,-.03,0))),look=at([[0,(0,-1,1.6)],[1.35,(0,-1,1.6)],[1.75,(-.9,-.3,1.5)]],[[0,.4]] and .6),face={'shock':[[1.2,0],[1.5,.5],[2.9,.5],[3.1,1.2]],'smile':[[0,.6],[1.0,.6],[1.3,0]],'eyes_right':[[1.15,0],[1.3,1.1]],'eyes_down':[[1.15,0],[1.3,.5]]},blinks=[.7,2.1]),cam=C((.03,-.62,1.66),(.0,.9,1.60),44,'p',7.)),
 dict(id='S02',s=6.2,board=[1.0,3.6,5.6],name='Needs something',size='Two-shot',view='W',cond=False,vo=[('b1',.5),('p2',2.75),('p14',5.2)],what='"Mm. Needs something." "I\'m a PERSON! I have a MORTGAGE!" A second fork arrives.',bites=B1,
  hero=P(0,.95,0,look=lambda t:(V(ev([[0,(-.8,.3,1.5)],[2.4,(-.8,.3,1.5)],[2.75,(-.3,-1,1.6)],[4.8,(-.3,-1,1.6)],[5.15,(.9,.4,1.4)]],t)),.8),root=quake(.010,2.7,9,8),hands=hands(L=out(lambda t:0,0,0) if 0 else H(lambda t:(.42,.30,.10+.06*sin(t*15)),(.4,.5,.8),(0,0,1),8,w=[[2.5,0],[2.8,1]]),R=H(lambda t:(.42,.30,.10+.06*sin(t*15+1)),(.4,.5,.8),(0,0,1),8,w=[[2.5,0],[2.8,1]])),face=pan),
  who=dict(b=P(-.93,1.0,66,stab=[(2.45,1,-70)],chew=[(0,.55),(3.1,6.2)],face={'smile':.1}),f=P(.98,1.02,-68,1.,stab=[(5.05,2,64)],face={'smile':.8})),cam=C((.0,-1.22,1.52),(.0,.9,1.42),34,'p')),
 dict(id='S03',s=5.2,full=1,board=[1.2,3.4],name='The chase',size='Wide',view='K',stools=1,vo=[('p3',.15)],swing=.35,what='"I need a topping! Something SO DISGUSTING nobody will EVER EAT ME!" The customers follow, forks out.',bites=B2,
  hero=P(0,0,clip='09_01',time=loop(.467,1.217,1.),lean=8.,path=oval(1.30,.55,0,2.95,3.1,.20),hands=flail,face=pan),
  who={w:P(0,0,p=i,clip='104_41',time=.9,t0=1.+i*2.1,lean=5.,path=oval(1.55,.36,0,1.75,14.,o),fork='out',face=fc) for i,(w,o,fc) in enumerate((('b',.02,{}),('f',.40,{'smile':.9}),('t',.70,{}),('c',.20,{})))},cam=C((.25,5.0,1.62),(0,1.9,1.02),25,(0,2.3,1.2),14.)),
 dict(id='S04',s=3.6,board=[.9,2.6],name='Mustard',size='Medium',view='W',cond=False,vo=[('p4',.15)],what='"MUSTARD! HA HA HA! Who wants it NOW?!"',bites=B2,goo=[mus([[.5,-.1],[2.6,.60]]),ket([[1.1,-.1],[3.0,.45]])],
  hero=P(0,.95,0,hands=hands(L=H(lambda t:(.36+.05*sin(t*14),.46,.36+.04*sin(t*11)),(-.5,.6,.5),(-.8,-.5,0),55),R=H(lambda t:(.36+.05*sin(t*14+2),.46,.36+.04*sin(t*12)),(-.5,.6,.5),(-.8,-.5,0),55)),hold=dict(Right='mustard',Left='ketchup'),aim=dict(Right=lambda t,R:R.A['p'].mouth(t)+V((-.06,.02,.22+.08*sin(t*7))),Left=lambda t,R:R.A['p'].mouth(t)+V((.06,.02,.22+.08*sin(t*6)))),root=quake(.008,0,9,6),face={'mad':1.1}),
  stream=[(.45,2.7,YEL,lambda t,R:nozzle(R,'Right',t,(-.06,.02,.22+.08*sin(t*7))),lambda t,R:R.A['p'].mouth(t)+V((-.06,.02,.22+.08*sin(t*7)))),(1.05,3.1,RED,lambda t,R:nozzle(R,'Left',t,(.06,.02,.22+.08*sin(t*6))),lambda t,R:R.A['p'].mouth(t)+V((.06,.02,.22+.08*sin(t*6))))],cam=C((.06,-.95,1.66),(.0,.9,1.62),31,'p')),
 dict(id='S05',s=2.3,board=[.8],name='Ooh',size='Close-up',view='W',cond=False,vo=[('b2',.45)],what='A pause. "Ooh. Mustard."',bites=B2,goo=[mus(.60),ket(.45)],hero=P(.22,1.0,0,look=at((-.6,.5,1.6)),face={'panic':.8,'eyes_right':.9},blinks=[]),
  who=dict(b=P(-.50,.92,20,fork=True,look=at((-.1,.2,1.55)),face={'shock':[[.2,0],[.45,.6]],'smile':[[.9,.1],[1.4,.8]]},blinks=[.25])),cam=C((-.38,-.32,1.60),(-.30,.9,1.56),40,'b',7.)),
 dict(id='S06',s=4.2,board=[.62,2.3],name='That was my spine',size='Medium',view='W',cond=False,vo=[('p14',.45),('p9',1.95)],what='Forks from everywhere. One of them slides out an entire pancake. "THAT WAS MY SPINE!" He is now shorter.',bites=B2,goo=[mus(.60),ket(.45)],gone={2:(1.42,'f')},
  hero=P(0,.95,0,look=lambda t:(V((.7*S((t-1.6)/.2),-.8,1.5)),.7),root=quake(.012,.4,9,9),hands=flail,face=pan),
  who=dict(b=P(-.93,1.0,66,stab=[(.50,3,-95),(2.7,4,-70)],face={'smile':.5},chew=[(1.1,2.2),(3.2,4.2)]),f=P(.98,1.02,-68,1.,stab=[(1.40,2,86)],hold_out=1,face={'smile':.9}),t=P(.42,1.62,-20,2.,stab=[(.62,8,120)],chew=[(1.2,4.2)])),cam=C((.0,-1.22,1.52),(.0,.9,1.40),33,'p')),
 dict(id='S07',s=6.2,full=1,board=[1.5,5.2],name='Fish',size='Full figure',view='K',stools=1,vo=[('p5',.15),('f1',3.35)],what='"FISH! I\'m covered in FISH!" "Oh my God. Surf and turf!"',bites=B3,goo=[mus(.42),ket(.35)],gone={2:(-1,'f')},
  wear=pick([dict(x,src=s) for x,s in zip(fishy(),((-.5,.6,.3),(.7,.5,.4)))],(.35,1.0)),
  hero=P(*FL,180,hands=hands(L=H(lambda t:(.30,.34+.10*sin(t*12),.05+.14*sin(t*12)),(-.6,.6,.2),(-.6,-.6,0),12),R=H(lambda t:(.30,.34+.10*sin(t*12+3),.05+.14*sin(t*12+3)),(-.6,.6,.2),(-.6,-.6,0),12)),root=quake(.012,0,3,7),face={'mad':[[0,1.1],[3.2,1.1],[3.5,0]],'panic':[[3.2,0],[3.5,1]]}),
  who=dict(f=P(-.86,2.20,118-20,1.,stab=[(2.75,7,86)],face={'smile':1.},look=at((0,2.1,1.4))),b=P(.95,2.0,-95,fork=True,chew=[(0,6.2)])),cam=C((-.05,4.75,1.40),(0,2.0,1.16),29,'p')),
 dict(id='S08',s=5.6,full=1,board=[1.2,4.4],name='Plunger',size='Full figure',view='K',stools=1,vo=[('p6',.15),('t1',3.5)],what='"PLUNGER! It\'s from the MEN\'S ROOM!" The trucker tastes it. "Mmm. Rustic."',bites=B4,goo=[mus(.36),ket(.3)],gone={2:(-1,'f'),1:(2.92,'t')},
  wear=fishy()+[dict(w='plunger',on='top',m=Matrix.Translation((0,-.09,.115))@Matrix.Rotation(.10,4,'X'),t=.55,src=(0,.1,.7))],
  hero=P(*FL,180,hands=hands(R=H([[0,(.10,.12,1.05)],[.35,(.10,.12,1.05)],[.55,(.12,.12,.74)],[.9,(.12,.12,.74)],[1.2,(.42,.2,.30)]],(0,.2,1),(-1,0,0),60),L=H(lambda t:(.44,.26,.22+.05*sin(t*11)),(.5,.4,.6),(0,0,1),8)),root=quake(.010,0,9,7),face={'mad':[[0,1.2],[2.9,1.2],[3.05,0]],'panic':[[2.9,0],[3.05,1.1]]}),
  who=dict(t=P(-.92,2.15,97,2.,stab=[(2.90,1,88)],hold_out=1,face={'smirk':[[4.3,0],[4.6,.9]]},chew=[(2.0,3.4)]),b=P(1.0,2.3,-105,fork=True,chew=[(0,2.)])),cam=C((-.05,4.75,1.42),(-.05,2.0,1.27),27,'p')),
 dict(id='S09',s=5.4,full=1,board=[1.6,4.3],name='Cement',size='Full figure',view='K',stools=1,vo=[('p7',.2),('b3',4.05)],what='"WET CEMENT! EAT THAT!" They eat that. "Mm. Crunchy."',bites=B4,goo=[mus(.36),ket(.3),cem([[1.0,-.1],[1.9,.72]])],gone={2:(-1,'f'),1:(-1,'t')},wear=fishy(),
  tools=dict(bk=('bucket',lambda t:Matrix.Translation((.05,2.20,2.02))@Matrix.Rotation(-(.15+1.9*S((t-.75)/.4)),4,'X')@Matrix.Translation((0,0,-.13)))),
  lumps=[dict(t=.95+.13*i,d=.16,col=GRY,rough=.7,a=V((.05+.06*sin(i*2),2.20,1.92)),b=V((.10*sin(i*3),2.14,1.66)),s=1.1) for i in range(7)],
  hero=P(*FL,180,hands=hands(L=H((.16,.14,.62),(-.2,.2,1),(-1,0,0),40,w=[[2.3,1],[2.6,0]]),R=H((.16,.14,.62),(-.2,.2,1),(-1,0,0),40,w=[[2.3,1],[2.6,0]])),root=quake(.008,0,3,7),face={'mad':[[0,1.2],[3.2,1.2],[3.4,0]],'panic':[[3.2,0],[3.4,1]]}),
  who=dict(b=P(-.86,2.20,98,stab=[(3.15,5,88)],face={'smirk':[[4.6,0],[4.9,1]]},chew=[(3.75,4.1),(4.75,5.4)]),f=P(.98,2.25,-103,1.,fork=True,face={'smile':.6})),cam=C((-.05,4.75,1.45),(-.05,2.0,1.24),26,'p')),
 dict(id='S10',s=5.4,full=1,board=[1.2,4.6],name='Bees',size='Full figure',view='K',stools=1,vo=[('p8',.1),('f2',2.35)],bees=(0.,70),what='A tyre. A traffic cone. A beehive. "BEES! THEY\'RE BEES!" "Ooh! Honey!"',bites=B5,goo=[mus(.36),cem(.52)],gone={2:(-1,'f'),1:(-1,'t'),5:(4.42,'t')},
  wear=fishy()+[dict(w='tyre',on=4,m=Matrix.Translation((0,0,.04))@Matrix.Rotation(.10,4,'X')),dict(w='hive',on='top',m=Matrix.Translation((0,-.05,-.02))@Matrix.Rotation(-.10,4,'X')),dict(w='cone',on='top',m=Matrix.Translation((0,-.06,.40))@Matrix.Rotation(.14,4,'Y')@Matrix.Scale(.8,4))],
  hero=P(*FL,180,clip='16_35',time=loop(0,.775,1.1),hands=flail,face={'panic':1.2}),
  who=dict(f=P(-.95,2.15,97,1.,stab=[(4.25,6,80)],face={'smile':1.}),b=P(.95,2.15,-97,stab=[(4.30,7,-80)],face={'shock':.4,'smile':.4}),t=P(.66,1.32,-150,2.,stab=[(4.40,5,-130)],hold_out=1,face={'smile':.5})),cam=C((-.02,4.75,1.50),(0,2.0,1.34),24,'p')),
 dict(id='S11',s=4.2,full=1,board=[1.0,3.3],name='Nana',size='Full figure',view='K',stools=1,vo=[('n1',.25),('n2',2.0),('p14',2.15)],what='"Scuse me, sweetie." Nana has brought a snow shovel. "Hup!"',bites=B5,goo=[cem(.52)],gone={2:(-1,'f'),1:(-1,'t'),5:(-1,'t'),0:(2.0,'sh'),3:(2.0,'sh'),4:(2.03,'sh')},tools=dict(sh=('shovel',shov)),
  wear=[dict(w='hive',on='top',m=Matrix.Translation((0,-.05,-.02))@Matrix.Rotation(-.10,4,'X'),off=2.1,v=(-.9,1.2,2.2))],
  hero=P(*FL,180,look=lambda t:(V((-1.3,4.2,1.75)),.9),root=quake(.012,2.0,9,9),hands=flail,face=pan),
  who=dict(n=P(0,0,90,1.,path=lambda t:(-1.98+.78*S((t-1.5)/.5)-.35*S((t-2.3)/.4),2.08,90),lean=lambda t:(8+16*S((t-1.5)/.4)-22*S((t-2.4)/.4),0),face={'smile':[[0,.9],[1.6,.9],[1.8,0]],'fierce':[[1.6,0],[1.8,1.]]},hands=lambda t,a:{S_:dict(at=(shov(t)@Matrix.Translation((0,0,z))).translation-V((0,0,.02)),dir=V((0,1 if S_=='Left' else -1,.1)),palm=V((0,0,-1)) if S_=='Right' else V((0,0,1)),grip=75,pole=V((-.3,0,-1))) for S_,z in(('Right',.40),('Left',.06))})),cam=C((-.45,4.75,1.30),(-.45,2.0,1.15),27,'p')),
 dict(id='S12',s=4.0,board=[1.8],name='Just a face',size='Medium',view='K',vo=[('p10',.45)],what='Forks close in. "Please. I\'m just a face."',bites=B6,goo=[cem(.42)],gone={k:(-1,'f') for k in(0,1,2,3,4,5)},forks=[ringfork(a,e,i,lambda t,i=i:.56-.24*S(t/3.4)+.03*(i%3)) for i,(a,e) in enumerate(((165,12),(15,18),(140,45),(38,48),(172,-22),(6,-20),(95,68),(118,-38),(62,-40)))],
  hero=P(*FL,180,hands=begging,root=quake(.004,0,9,11),look=at((-.1,4.6,1.4),.8),face={'sad':1.2,'shock':.5,'eyes_up':.3}),who=crowd(('b',.62,1.25,195,True,{}),('t',-.62,1.25,165,True,{})),cam=C((.0,3.75,1.18),(0,2.0,1.12),36,'p',7.)),
 dict(id='S13',s=6.6,full=1,board=[1.3,5.2],name='Oh no',size='Extreme close-up',view='K',cond=False,vo=[('p11',1.35),('p12',3.75)],what='A drop of his own syrup reaches his lip. "Mm. ...Oh no." "I\'m... DELICIOUS."',bites=B6,goo=[cem(.30)],gone={k:(-1,'f') for k in(0,1,2,3,4,5)},
  drip=lambda t,R:Matrix.Translation(R.A['p'].mouth(t)+V((-.098+.050*S(t/1.3),-.022+.012*S(t/1.3),.17-.165*S((t-.1)/1.15))))@Matrix.Scale(1.25*(1-.97*S((t-1.25)/.15)),4),
  hero=P(*FL,180,look=at((0,4.6,1.2),.9),face={'sad':[[0,1.],[1.3,1.],[1.7,0]],'shock':[[1.7,.2],[2.4,1.2],[3.6,.4],[4.7,1.3]],'eyes_down':[[0,0],[.3,.8],[1.3,.8],[1.8,0]],'smile':[[4.6,0],[5.4,1.2]],'smirk':[[3.0,0],[3.6,.4]]},blinks=[1.6,3.3]),cam=C([[0,(.03,3.25,1.12)],[6.4,(.01,3.05,1.10)]],[[0,(0,2.05,1.055)],[6.4,(0,2.05,1.04)]],40,'p',9.)),
 dict(id='S14',s=5.7,full=1,board=[1.8,4.4],name='So fluffy',size='Medium',view='K',vo=[('p13',.0)],swing=.2,what='He eats himself. "Oh my GOD! So FLUFFY!"',bites=B6+[bite(6,60,.13,.10,.9),bite(7,-60,.12,.09,1.5),bite(9,70,.14,.10,2.3),bite(8,-62,.13,.09,3.0),bite(6,-50,.14,.10,3.8),bite(9,-60,.15,.10,4.5)],goo=[cem(.26)],gone={k:(-1,'f') for k in(0,1,2,3,4,5)},
  hero=P(*FL,180,hands=hands(L=H(lambda t:(.26-.20*max(0,sin(t*8.5)),.36+.10*max(0,sin(t*8.5)),.24+.12*max(0,sin(t*8.5))),(-.7,.3,.6),(-.5,-.8,0),45),R=H(lambda t:(.26-.20*max(0,-sin(t*8.5)),.36+.10*max(0,-sin(t*8.5)),.24+.12*max(0,-sin(t*8.5))),(-.7,.3,.6),(-.5,-.8,0),45)),hold=dict(Left='bit',Right='bit'),turn=dict(Left=Matrix.Translation((0,-.05,.0)),Right=Matrix.Translation((0,-.05,0))),root=quake(.014,0,9,6),lean=lambda t:(4+6*sin(t*17),5*sin(t*8.5)),chew=[(0,1.3),(4.9,5.7)],face={'mad':1.3}),cam=C((.0,3.95,1.22),(0,2.0,1.10),35,'p')),
 dict(id='S15',s=3.0,board=[1.2],name='Ew',size='Three-shot',view='K',vo=[('f3',.45)],what='The people who have been eating him are appalled. "Ew. That\'s disgusting."',
  who=dict(f=P(0,1.75,180,1.,fork=True,look=at((0,4.2,1.35),.8),face={'disgust':1.1}),b=P(.52,1.62,187,fork=True,look=at((0,4.2,1.35),.8),face={'disgust':.6,'shock':.3},chew=[(0,.9)]),t=P(-.54,1.6,173,2.,fork=True,look=at((0,4.2,1.35),.8),face={'disgust':1.})),cam=C((.0,3.75,1.62),(0,1.7,1.52),36,'f')),
 dict(id='S16',s=7.6,full=1,board=[.62,3.0,6.6],name='Needed syrup',size='Wide',view='K',stools=1,vo=[('p14',-.10),('b4',5.0)],implode=.62,what='He swallows his own face. Fwip. Only the legs are left. A small burp. "Needed syrup." The end.',bites=B6+[bite(6,60,.13,.10),bite(7,-60,.12,.09),bite(9,70,.14,.10),bite(8,-62,.13,.09)],goo=[cem(.26)],gone={k:(-1,'f') for k in(0,1,2,3,4,5)},
  hero=P(*FL,180,hands=hands(L=H((.05,.42,.30),(-.7,.2,.4),(-.3,-.9,0),50,w=[[.5,1],[.66,0]]),R=H((.05,.42,.28),(-.7,.2,.4),(-.3,-.9,0),50,w=[[.5,1],[.66,0]])),root=quake(.016,0,.62,8),face={'mad':1.3,'gape':[[0,.3],[.6,1.1]]}),
  who=dict(b=P(-.95,1.75,135,fork=True,look=at((0,2.05,.95),.8),chew=[(1.6,4.95),(6.5,7.6)],face={'shock':[[.5,0],[.7,.8],[1.6,.1]]}),f=P(.92,1.70,-140+0,1.,fork=True,look=at((0,2.05,.95),.8),face={'shock':[[.5,0],[.7,1.],[2.2,.4]]}),t=P(-.40,1.12,170,2.,fork=True,look=at((0,2.05,.95),.8),face={'shock':[[.5,0],[.7,.8]]})),cam=C((-.05,4.75,1.30),(-.03,1.9,1.02),31,(0,2.05,1.))),
]
CUT=[s for s in SHOTS if s['id']=='S16']; SHOTS=[s for s in SHOTS if s['id']!='S16']   # end on "Ew. That's disgusting."
START={}; _t=0.
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t; START['S16']=_t
