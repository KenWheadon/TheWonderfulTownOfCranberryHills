"""TONY'S PIZZA, a commercial. A local TV ad for Tony's Pizza, and then Shrimp Detective. 24 pictures a second, metres and seconds.
c Tony's cook, hero Shrimp Detective. sup=[(t0,t1,words,style)] are the words on the picture; supers.py draws them."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
import pizza as PZ
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**k)); S_[-1].setdefault('board',[sec*.5])
Z=PZ.CT; DO=V((*PZ.DO,Z+.012)); CK=PZ.CK; ce=V((*CK,1.72)); K=dict(set='pizza')
def COOK(at=CK,yaw=0,**k): d=P(at,yaw,t0=1.0,time=.35,lean=lambda t:(3+1.*sin(t*1.5),0)); d.update(k); return d
hip=hands(R=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)),L=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)))
show=hands(R=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)),L=H(lambda t:mix([.24,.02,-.38],[.20,.46,-.22],smooth((t-.1)/.3)),(0,1,.1),(0,.1,1),8,pole=(.8,-.2,-.8)))   # an open hand over the pizza
PIE=dict(kind='pizza',at=tuple(DO))
# 1. a local TV commercial, sold by a man at the top of his voice
Q_=Quaternion; NQ=Q_(); sh=lambda t,a=1.:a*sin(t*61)+.6*a*sin(t*97+1)          # a man shaking with effort
def pulse(t,B,d=6.): return max([0]+[math.exp(-(t-b)*d)*min(1,(t-b)/.05) for b in B if t>=b])
def fling(z,**k): return lambda t:((k['x'](t) if 'x' in k else 0,k['y'](t) if 'y' in k else 0,z(t)),NQ)
YELL=lambda *k:dict(yell=seq(*k)); mad=dict(manic=seq([0,1.],[9,1.]))
up=lambda t:(.62,.10+.03*sin(t*30),.50+.03*sin(t*37))
# he comes up from under his own counter, arms out, and hits it with both hands
POP=lambda t:-1.15*(1-smooth((t-.10)/.22))+.16*sin(pi*min(1,max(0,(t-.30)/.24)))
SLAM=1.27; sl=lambda t:smooth((t-SLAM+.13)/.13)
SH("Tony's Pizza",1.9,'Wide, crash zoom',"Tony explodes up from under his own counter with his arms out, the camera flies at him, and he slams both hands down so hard that the pizza jumps.",**K,blur=.3,say="COOK: Tony's Pizza!",vo=[('c1',.24)],sup=[(.30,1.9,"TONY'S PIZZA",'title')],
   c=COOK(look=at_(-.05,-1.4,1.5),fling=fling(POP),lean=lambda t:(-8+34*sl(t)+sh(t,.7),0),hands=hands(**{n:H(lambda t:mix(up(t),[.40,.40,-.36],sl(t)),lambda t:mix([.5,.1,1],[.1,1,-.1],sl(t)),lambda t:mix([0,1,0],[0,0,-1],sl(t)),6,pole=(.9,.1,-.5)) for n in 'LR'}),face=mad,loud=1.,blinks=[]),
   dough=[dict(PIE,at=[[0,tuple(DO)],[SLAM,tuple(DO)],[SLAM+.12,tuple(DO+V((0,0,.13)))],[SLAM+.26,tuple(DO)]],tilt=lambda t:(.5*sin(pi*min(1,max(0,(t-SLAM)/.26))),0))],
   cam=dict(at=[[0,(-.55,-2.05,1.35)],[.12,(-.55,-2.05,1.35)],[.55,(-.12,-1.05,1.42)],[1.15,(-.06,-.95,1.42)],[1.42,(0,-.72,1.40)],[1.9,(.03,-.68,1.41)]],look=[[0,(-.05,.70,1.25)],[.45,(0,.75,1.62)],[1.15,(0,.75,1.62)],[1.42,(0,.70,1.42)],[1.9,(0,.70,1.42)]],lens=[[0,24],[.6,21],[1.9,21]],roll=seq([0,0],[.5,-7],[1.2,-5],[1.35,5],[1.9,3]),shake_at=[.36,SLAM],shake=.03,fstop=9,focus='c'),board=[.05,.62,1.45])
# the pizza, shoved at you
PU=lambda t:smooth((t-.02)/.25); PT=lambda t:smooth((t-.93)/.16); PZP=lambda t:V(mix(mix(DO,(0,.42,1.30),PU(t)),(.02,-.10,1.22),PT(t)))+V((0,0,.008*sh(t)))
ph=lambda sx:(lambda t:tuple(PZP(t)+V((sx*.215,.035,-.05))))
SH('Free spit',2.1,'Medium, whip around','The camera swings around him while he holds the pizza up. On "every order" he shoves it right at the lens.',**K,blur=.3,say='COOK: Free spit! With every order!',vo=[('c2',.10)],sup=[(.12,2.1,'FREE SPIT WITH EVERY ORDER','top')],
   c=COOK(look=lambda t:(V(curve([[0,(-1.0,-.4,1.5)],[.75,(.05,-.8,1.5)],[2,(.05,-.8,1.5)]],t)),.95),lean=lambda t:(-3+17*PT(t)+sh(t,.7),-8*(1-smooth(t/.6))),hands=hands(L=H(ph(1),(.0,1,.35),(-1,0,.15),24,world=1,pole=(.9,.1,-.7)),R=H(ph(-1),(.0,1,.35),(-1,0,.15),24,world=1,pole=(.9,.1,-.7))),face=mad,loud=1.,blinks=[]),
   dough=[dict(kind='pizza',at=[[i/24,tuple(PZP(i/24))] for i in range(54)],tilt=lambda t:(1.12*PU(t)+.10*PT(t),.05*sin(t*9)),mid=.012)],
   cam=dict(at=[[0,(-1.15,-.55,1.62)],[.75,(.12,-.98,1.50)],[.93,(.12,-.98,1.50)],[1.12,(.06,-.72,1.52)],[2.1,(.0,-.66,1.52)]],look=[[0,(0,.72,1.50)],[.93,(0,.70,1.53)],[2.1,(0,.60,1.53)]],lens=20,roll=seq([0,13],[.75,-6],[.95,-6],[1.15,5],[2.1,2]),shake_at=[1.08],shake=.022,fstop=11,focus=(0,.45,1.5)),board=[.15,.8,1.5])
# he winds up like a pitcher
PT0=.66; wu=lambda t:smooth(t/.40)*(1-smooth((t-PT0+.10)/.12)); la=lambda t:smooth((t-PT0+.10)/.12)
SH('Every order',1.5,'Low angle, from the pizza','Seen from beside the pizza. He rears all the way back, and then he spits like a fire hose.',**K,blur=.25,say='SOUND: a long snort, then PTOO.',sup=[],
   c=COOK(look=lambda t:(V(mix((.1,-.2,2.35),(.06,.02,1.05),la(t))),.95),lean=lambda t:(4-26*wu(t)+31*la(t)+sh(t,.6),0),hands=hands(**{n:H(lambda t:mix([.46,-.02+.04*sin(t*20),-.05],[.42,.36,-.36],la(t)),lambda t:mix([.3,.2,-1],[.1,1,-.1],la(t)),lambda t:mix([-1,0,0],[0,0,-1],la(t)),lambda t:75-65*la(t),pole=(.9,-.3,-.3)) for n in 'LR'}),face=dict(mm=seq([.1,0],[.25,1.],[.56,1.],[.62,0]),oo=seq([.56,0],[.63,1.3],[1.0,1.0],[1.15,.2]),manic=seq([0,1.2],[.5,1.2],[.62,1.6],[1.1,1.5],[1.25,1.])),blinks=[.70]),
   dough=[dict(PIE,show=(-9,PT0+.20)),dict(PIE,kind='pizzaspit',show=(PT0+.20,99))],
   spit=[dict(who='c',t=PT0,to=tuple(DO+V((.03,-.02,.04))),size=1.7,drops=4,d=.20)]+[dict(who='c',t=PT0+.01+.011*i,to=tuple(DO+V((.15*sin(i*2.4),.11*cos(i*2.4)-.02,.035))),size=.70+.16*(i%4),d=.19+.02*(i%3)) for i in range(26)],
   cam=dict(at=[[0,(.40,-.30,1.07)],[.5,(.37,-.33,1.05)],[.70,(.33,-.24,1.08)],[1.5,(.31,-.22,1.09)]],look=[[0,(.03,.72,1.60)],[.52,(.02,.74,1.62)],[.70,(.02,.50,1.33)],[1.5,(.02,.48,1.31)]],lens=19,roll=seq([0,-6],[.5,-10],[.68,4],[1.5,3]),shake_at=[PT0+.17],shake=.018,fstop=13,focus=(0,.45,1.3)),board=[.45,.76,1.2])
# he takes hold of the camera
LENS=(0,-.02,1.66); G0=lambda t:smooth((t-.02)/.16); SP4=1.20; bk=lambda t:smooth((t-1.02)/.14)*(1-smooth((t-SP4+.03)/.08)); jk=lambda t:.5*sin(t*23)*(t<1.0)+.5*sin(t*27)*(t>1.62)
CM4=lambda t:(.030*jk(t)*G0(t),-.32+.42*G0(t)-.05*smooth((t-1.6)/.5),1.64+.012*sin(t*31)*G0(t))
gr=lambda sx:(lambda t:tuple(V(mix((sx*.45,.55,1.45),V(CM4(t))+V((sx*.215,.20,-.075)),G0(t)))))
SH('Extra spit',2.6,'Extreme close-up',"He grabs the camera with both hands and shakes it. Extra spit? PTOO, right on the lens. It slides down the glass. Just ask.",**K,blur=.2,say='COOK: Extra spit?  SOUND: PTOO, on the lens.  COOK: Just ask!',vo=[('c3',.06)],sup=[(.08,1.18,'EXTRA SPIT?','sell'),(1.60,2.6,'JUST ASK.','sell')],glass=SP4+.10,
   c=COOK(at=(0,.70),look=lambda t:(V(CM4(t)),.97),lean=lambda t:(17-13*bk(t)+5*smooth((t-1.6)/.4)+sh(t,.7),0),hands=hands(L=H(gr(1),(-.1,1,.35),(-1,.1,0),34,world=1,pole=(1,.0,-.5)),R=H(gr(-1),(-.1,1,.35),(-1,.1,0),34,world=1,pole=(1,.0,-.5))),face=dict(manic=seq([0,1.],[1.0,1.],[1.10,1.5],[1.4,1.4],[1.6,1.],[2.3,1.],[2.5,.35]),mm=seq([1.02,0],[1.08,1.],[1.15,1.],[1.19,0]),oo=seq([1.14,0],[1.20,1.3],[1.34,1.],[1.45,0]),smile=seq([2.35,0],[2.5,1.])),loud=1.,blinks=[]),
   cam=dict(at=CM4,look=lambda t:(0,.62,1.60),lens=20,roll=lambda t:9*jk(t)*G0(t),fstop=9,focus='c',shake_at=[SP4+.10],shake=.012),board=[.5,1.14,1.42,2.1])
# floor pizza, seen from the floor
FP=(-.02,1.22); TC5=(.05,1.90); TH=.42; DV=1.00; UPZ=(.02,1.62,2.02); th=lambda t:smooth((t-TH+.10)/.12); dv=lambda t:min(1,max(0,(t-DV)/.30))**1.4; ld=DV+.30
PZ5=lambda t:V(mix(UPZ,(FP[0],FP[1]+.12,1.25),th(t))) if t<TH else V(mix((FP[0],FP[1]+.12,1.25),(*FP,.004),min(1,(t-TH)/.13)))+V((0,0,.05*sin(pi*min(1,max(0,(t-ld)/.18)))))
h5=lambda sx:(lambda t:tuple(V(mix(V(mix(UPZ,(FP[0],FP[1]+.16,1.28),th(t)))+V((sx*.20,.03,-.02)),(sx*.30,1.36+.0*t,.075+.05*max(0,sin(t*24+sx))*(t>ld+.2)),smooth(dv(t))))))
SH('Floor pizza',2.8,'From the floor','He throws a pizza at the floor like a football. SPLAT, right in front of the lens. Then he throws himself down next to it and sells it from there.',**K,nocan=True,blur=.3,say='SOUND: SPLAT.  COOK: Floor pizza! Half price!',vo=[('c4',.50)],sup=[(.55,1.62,'FLOOR|PIZZA','side'),(1.70,2.8,'HALF|PRICE','side')],
   c=COOK(at=TC5,look=lambda t:(V(mix((*FP,.3),(-.03,.60,.30),smooth((t-.60)/.2))),.97),lean=lambda t:(-10+34*th(t)-52*dv(t)+sh(t,.7),0),
      fling=lambda t:((-.05*dv(t),.17*dv(t),-.79*dv(t)+.22*sin(pi*dv(t))+.03*sin(pi*min(1,max(0,(t-ld)/.18)))),Q_((1,0,0),math.radians(80)*dv(t))),
      hands=hands(**{n:H(h5(sx),lambda t:mix([0,.6,.8],[-.75,.0,-.12],dv(t)) if t<ld else (-.95,.35,-.10),lambda t:mix([-1,.1,0],[0,0,-1],dv(t)),lambda t:20+50*dv(t),world=1,point=True,pole=(.9,.0,.3)) for n,sx in(('L',1),('R',-1))}),face=mad,loud=1.,blinks=[]),
   dough=[dict(kind='pizza',at=[[i/48,tuple(PZ5(i/48))] for i in range(136)],tilt=lambda t:(.9*(1-th(t)) if t<TH else .5*(1-min(1,(t-TH)/.13)),0),yaw=.5)],splash=(TH+.13,(*FP,.05),'sauce'),
   cam=dict(at=[[0,(-.16,.72,.40)],[.40,(-.16,.72,.38)],[.60,(-.08,.71,.26)],[ld,(-.08,.71,.25)],[2.8,(-.03,.75,.23)]],look=[[0,(0,1.75,1.70)],[.36,(0,1.72,1.55)],[.58,(0,1.40,.16)],[DV,(0,1.40,.17)],[ld,(0,1.40,.27)],[2.8,(0,1.40,.28)]],lens=[[0,17],[.6,18],[DV,17],[ld,15],[2.8,16.5]],roll=seq([0,-9],[.4,-6],[.6,6],[ld,5],[ld+.1,-5],[2.8,-3]),shake_at=[TH+.13,ld],shake=.028,fstop=11,focus=(0,1.35,.2)),board=[.22,.62,1.15,2.2])
# 2. the crime
CK2=(-.34,.86); SP=(1.16,1.20); AIM=(CK2[0],CK2[1],1.46); SY=-math.degrees(math.atan2(SP[0]-CK2[0],SP[1]-CK2[1])); C6=(.34,-1.52,1.60); PL=(-.30,.40)
def slide(t0,d,off):
    """he comes in from off (world) in d seconds"""
    r=Matrix.Rotation(math.radians(-SY),3,'Z'); return lambda t:tuple((r@V(off))*(1-smooth((t-t0)/d)))
def back(t0,t1):
    """a finger over his left shoulder, at the menu"""
    w=lambda t:smooth((t-t0)/.25)*(1-smooth((t-t1)/.3))
    return hands(R=H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4)),L=H(lambda t:mix([.24,.02,-.38],[.40,.10,.10],w(t)),lambda t:mix([0,0,-1],[.35,-.55,.75],w(t)),lambda t:mix([1,0,0],[-.5,.3,.45],w(t)),70,point=True,pole=(.9,.1,-.8)))
HIT=2.70; nn=lambda t:smooth(t/.12)*(1-smooth((t-.72)/.14)); bb=lambda t:smooth((t-.76)/.16)*(1-smooth((t-1.95)/.35))
SH('No substitutions',4.5,'Close-up to two-shot','He is in the camera with a finger going. "No!" The camera shoots backwards and he stabs at his menu. "Substitutions!" Then Shrimp Detective pokes in from the side with his gun out, and everything stops moving. The cook looks at him. BANG. The cook is spaghetti and meatballs on his own counter, and his hat lands on top.',**K,nocan=True,say='COOK: No! Substitutions!   SOUND: BANG.',vo=[('c5',.12)],sup=[(.14,.84,'NO','title'),(.84,2.1,'NO SUBSTITUTIONS','sell')],
   c=COOK(at=CK2,look=looks((0,(-.20,-.40,1.58)),(.80,C6),(2.22,(SP[0],SP[1]-.75,1.62))),yaw=8,lean=lambda t:(3+15*nn(t)-7*bb(t)+(sh(t,.7) if t<2.0 else 0),0),
      hands=hands(R=H(lambda t:mix([.24,.02,-.38],[.10+.09*sin(t*26),.40,.16],nn(t)),lambda t:mix([0,0,-1],[.35*sin(t*26),.35,1],nn(t)),lambda t:mix([1,0,0],[0,1,-.3],nn(t)),lambda t:60+12*nn(t),point=True,pole=(.9,.2,-.4)),
                  L=H(lambda t:mix([.24,.02,-.38],[.46+.03*sin(t*30),.02,.30+.04*sin(t*30)],bb(t)),lambda t:mix([0,0,-1],[.45,-.75,.65],bb(t)),lambda t:mix([1,0,0],[-.5,.3,.45],bb(t)),70,point=True,pole=(.9,.1,-.8))),
      face=dict(manic=seq([0,1.],[1.95,1.],[2.10,0]),shock=seq([0,0],[2.25,0],[2.40,1.4])),loud=1.,blinks=[2.13]),
   hero=P(SP,SY,look=at_(*AIM),root=slide(1.78,.34,(2.3,.1,0)),gun=dict(to=AIM,hold=1,shots=[HIT]),blinks=[]),
   hit=[dict(t=HIT,what='c',at=PL,z=Z+.012,k=dict(R=.40,H=.33,n=620,meat=9,spread=(.38,.62)),mid=.45,puff=.42,keep='cookhat',h0=1.95,dz=-.035,rot=(-.14,0,.4))],
   cam=dict(at=[[0,(-.16,-.10,1.56)],[.72,(-.18,-.02,1.57)],[1.05,C6],[4.5,C6]],look=[[0,(-.34,.60,1.55)],[.72,(-.34,.60,1.55)],[1.05,(.42,.90,1.38)],[4.5,(.42,.90,1.38)]],lens=[[0,20],[.72,20],[1.05,28]],roll=seq([0,8],[.70,-8],[1.05,0]),fstop=9,focus=[[0,(-.34,.62,1.5)],[.72,(-.34,.62,1.5)],[1.05,(.3,1.0,1.4)]]),board=[.35,1.35,2.45,2.80,4.3])
C7=(.42,-.12,1.62)
SH('One substitution',2.1,'Close-up','Shrimp Detective looks at the spaghetti, then into the camera, like he is the one selling it.',**K,nocan=True,say='SHRIMP DETECTIVE: One substitution.',vo=[('s1',.3)],sup=[],
   hero=P(SP,SY+32,look=looks((0,(*PL,1.2)),(.12,C7)),gun=dict(to=(-.2,.50,1.30),hold=1),blinks=[1.95]),cam=dict(at=C7,look=(1.02,1.12,1.585),lens=34,fstop=5,focus='s'),board=[.85])
# 3. the book
SH('The book',2.2,'Card','The book stands on the counter next to the cook.',set='book',say='MUSIC: one last sting.',sup=[(0,2.2,'Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.','credit')],
   piles=[dict(at=(.40,.02),z=0,k=dict(R=.34,H=.25,n=520,meat=9,spread=(.38,.62)))],cam=dict(at=(.02,-2.05,.60),look=(.03,.05,.375),lens=44,fstop=8,focus=(-.2,-.02,.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]
