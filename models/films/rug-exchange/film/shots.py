"""RUG EXCHANGE, a commercial. A local TV ad for the Rug Exchange, and then Shrimp Detective. 24 pictures a second, metres and seconds.
r the salesman, p Pig Man, g Granny, b the gym guy, hero Shrimp Detective. sup=[(t0,t1,words,style)] are the words on the picture; supers.py draws them."""
import math
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
from shots_court import H, hands, seq, looks, at_, mix
import rugs as RG
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; Q_=Quaternion; NQ=Q_()
def P(at,yaw,**k): d=dict(clip='77_02',t0=2.0+abs(at[0]*1.7)%2,time=.45,at=at,yaw=yaw,plant=True,lean=lambda t:(1.5+.8*sin(t*2.1+at[1]),0),face={}); d.update(k); return d
S_=[]; F=lambda x=-1.2,w=40:[((x,-1.6,2.2),(0,.9,1.5),1.6,w,(1,.95,.88))]
def SH(name,sec,size,what,**k): S_.append(dict(id=f'S{len(S_)+1:02d}',name=name,s=sec,size=size,what=what,**dict(dict(set='rug',fill=F()),**k))); S_[-1].setdefault('board',[sec*.5])
sh=lambda t,a=1.:a*sin(t*61)+.6*a*sin(t*97+1); ramp=lambda t,a,d:smooth((t-a)/d)
mad=dict(pitch=seq([0,1.],[9,1.]),aa=seq([0,.16],[9,.16])); sell=mad
def MAN(at,yaw=0,**k): d=P(at,yaw,t0=1.0,time=.35,lean=lambda t:(3+sin(t*1.5),0),loud=1.,blinks=[]); d.update(k); return d
# ---- falling over: everything a rug can do to a person
def flail(ph=0,t0=0.,t1=99.):
    """arms going like windmills from t0; at t1 he hits the ground and they are thrown out past his head"""
    def h(t,sd):
        g=ramp(t,t0,.16); d=ramp(t,t1-.03,.10); a=[.50,.12+.14*sin(t*(19 if sd else 18)+ph+2*(1-sd)),(.42 if sd else .36)+.12*cos(t*(17 if sd else 20)+ph)]; return mix(mix([.27,.12,-.36],a,g),[.24,.10 if sd else .16,.60],d)
    return hands(**{n:H(lambda t,k=k:h(t,k),lambda t:mix([.1,.1,-1],[.6,.2,.8],ramp(t,t0,.16)),(0,1,.1),4,pole=(.8,.2,-.6)) for n,k in(('L',1),('R',0))})
SQT=lambda t0,to=.52:(lambda t:{n:tuple(x*(1-(1-to)*ramp(t,t0-.04,.2)) for x in k) for n,k in(('Left',(88,20,112,-24)),('Right',(70,26,100,-30)))})
GRAV=9.8
def flop(t0,up,turn,axis=(0,1,0),off=(0,0),d=.30,land=99.,flat=.21):
    """the feet go, the body follows: up metres of lift, turn degrees about axis, a moment of nothing, then down: he is on the ground at `land`"""
    dn=math.sqrt(2*(up+.95-flat)/GRAV); t1=land-dn; e=lambda t:smooth((t-t0)/d)
    def z(t):
        if t<t1: return up*sin(pi*.5*min(1,max(0,(t-t0)/d)))+.03*sin((t-t0-d)*7)*ramp(t,t0+d,.2)*(1-ramp(t,t1-.15,.15))
        if t<land: return up-.5*GRAV*(t-t1)**2
        u=t-land; return flat-.95+max(0,.62*u-4.9*u*u)
    def turned(t): f=ramp(t,t0+d*.8,max(.1,land-t0-d*.8)); return turn*e(t)+((-90 if turn<0 else 90)-turn)*f
    return lambda t:((off[0]*e(t),off[1]*e(t),z(t)),Q_(axis,math.radians(turned(t)))) if t>=t0 else ((0,0,0),Q_())
def kick(t0,L,R,t1=99.): return lambda t:{n:tuple(x*smooth((t-t0)/.22)*(1-ramp(t,t1-.02,.12))+y*ramp(t,t1-.02,.12)+5*sin(t*13+(n=='Left')*2)*ramp(t,t0+.2,.2)*(1-ramp(t,t1-.1,.1)) for x,y in zip(k,q)) for n,k,q in(('Left',L,(14,4,20)),('Right',R,(30,6,52)))}
YK=lambda t0,far=1.5,v=.22:(lambda t:far*max(0,min(1,(t-t0)/v))**1.6)
hip=lambda S:H([.24,.02,-.38],(0,0,-1),(1,0,0),60,pole=(.9,.2,-.4))
# 1. a local TV commercial, sold by a man in a rug
A0=(-.10,.75); arms=lambda t:smooth((t-.05)/.28)
SH('Rug Exchange',1.9,'Low angle, crash zoom','The camera flies at the salesman as he throws his arms wide in front of his shop.',blur=.3,say='SALESMAN: Rug Exchange!',vo=[('r1',.42)],sup=[(.42,1.9,'RUG EXCHANGE','title')],
   r=MAN(A0,-3,look=at_(-.3,-1.6,.9),lean=lambda t:(-9+sh(t,.7),0),hands=hands(**{n:H(lambda t:mix([.30,.30,-.05],[.60,.20,.36+.02*sin(t*30)+.09*sin(max(0,t-.45)*9.5)*ramp(t,.45,.1)*(1-ramp(t,1.3,.4))],arms(t)),(.75,.25,.6),(0,1,.35),4,pole=(.4,-.1,-.9)) for n in 'LR'}),face=mad),
   rugs=[dict(at=(-.10,.70),W=2.6,D=1.5,yaw=4)],
   cam=dict(at=[[0,(-.9,-3.4,.40)],[.45,(-.62,-1.45,.62)],[1.9,(-.52,-1.25,.60)]],look=[[0,(-.1,2.,2.4)],[.45,(-.06,1.2,1.92)],[1.9,(-.06,1.2,1.95)]],lens=[[0,24],[.45,17],[1.9,16.5]],roll=seq([0,9],[.45,-9],[1.9,-6]),shake_at=[.45],shake=.02,fstop=11,focus='r'),board=[1.0])
# 2. the hands
gb=lambda t:smooth((t-1.15)/.12)
SH('Pulled by hand',2.3,'Extreme wide close-up','He shoves both open hands right at the lens, then grabs the air and yanks it back to his chest like it is the end of a rug.',blur=.25,say='SALESMAN: Every rug pulled by hand!',vo=[('r2',.10)],sup=[(.15,2.3,'EVERY RUG|PULLED BY HAND','sell')],
   r=MAN((0,.75),0,look=at_(0,-1.,1.5),lean=lambda t:(15*ramp(t,.0,.15)-27*gb(t)+6*max(0,sin((t-1.27)*15))*gb(t)*(1-ramp(t,1.95,.2))+sh(t,.8),0),hands=hands(**{n:H(lambda t:mix([.33+.02*sin(t*31),.58+.03*sin(t*17),.20+.02*sin(t*27)],[.27,.36+.07*max(0,sin((t-1.27)*15))*(1-ramp(t,1.95,.2)),.24-.03*max(0,sin((t-1.27)*15))],gb(t)),lambda t:mix([.12,.10,1],[-.45,.25,.9],gb(t)),lambda t:mix([0,1,.05],[0,-1,.2],gb(t)),lambda t:-2+82*gb(t),pole=(.9,-.1,-.6)) for n in 'LR'}),face=mad),
   cam=dict(at=[[0,(.05,-.50,1.62)],[.18,(.0,-.22,1.54)],[1.15,(0,-.26,1.54)],[1.3,(.10,-.36,1.36)],[2.3,(.04,-.22,1.40)]],look=[[0,(0,.8,1.60)],[1.15,(0,.8,1.60)],[1.3,(.02,.8,1.63)],[2.3,(.02,.8,1.63)]],lens=[[0,20],[.18,15],[1.15,15],[1.3,22],[2.3,23]],roll=seq([0,-8],[.18,7],[1.15,3],[1.3,-8],[2.3,-5]),shake_at=[.18,1.27],shake=.02,fstop=13,focus='r'),board=[.6,1.6])
# 3. from straight above
R3=dict(at=(.35,.95),W=2.3,D=1.55,yaw=0,kind='persian',lift=lambda t:.36+.03*sin(t*21)+.05*ramp(t,1.0,.2)*sin(t*33)); SQ={'Left':(92,16,128,-36),'Right':(80,22,122,-42)}
e3=lambda b:RG.held(R3,b)
SH('Stand in the middle',1.8,'Straight down','Pig Man stands in the middle of the rug. The salesman is already holding the end of it.',say='SALESMAN: Stand in the middle!',vo=[('r3',.10)],sup=[(.12,1.8,'STAND IN|THE MIDDLE','right')],
   p=P((.30,.95),0,look=looks((0,(.7,-.35,3.6)),(1.12,(1.75,.75,1.0))),hands=hands(L=H([.17,.30,-.16],(-.6,.6,.1),(-.6,-.5,0),25),R=H([.17,.30,-.16],(-.6,.6,.1),(-.6,-.5,0),25)),face=dict(oo=seq([0,.35],[9,.35])),blinks=[]),
   r=MAN((1.92,.95),-76,look=at_(.9,-.1,3.5),lean=lambda t:(20+sh(t,.5),0),legs=lambda t:SQ,hands=hands(L=H(e3(-.42),(-1,0,-.2),(0,0,-1),70,world=1,pole=(.8,0,.1)),R=H(e3(.42),(-1,0,-.2),(0,0,-1),70,world=1,pole=(.8,0,.1))),face=sell),
   rugs=[R3],cam=dict(at=[[0,(.75,.90,5.0)],[.5,(.98,-.25,3.25)],[1.8,(.98,-.05,2.72)]],look=[[0,(.75,.95,0)],[.5,(.98,.90,.58)],[1.8,(.98,.90,.58)]],lens=22,roll=seq([0,20],[.5,7],[1.8,4]),fstop=11,focus=(.4,.95,1.2)),board=[1.0])
# 4. YANK
Y4=.42; R4=dict(at=(-.15,.85),W=2.3,D=1.45,yaw=0,kind='persian',pull=YK(Y4,1.45),lift=lambda t:.34+.46*ramp(t,Y4,.12)); e4=lambda b:RG.held(R4,b)
L4=1.72
SH('We do the rest',2.1,'From the road, wide','YANK. The rug shoots out sideways and Pig Man goes straight up, feet first, in front of the shop sign.',blur=.3,say='SALESMAN: We do the rest!   SOUND: a whip crack.',vo=[('r4',.60),('p1',Y4+.06)],sup=[(.62,1.62,'WE DO|THE REST','left')],
   p=P((-.30,.85),6,plant=False,floor=False,look=lambda t:(V((-.3,-2.5,1.4)),.8),fling=flop(Y4,1.0,-78,off=(.10,0),land=L4),legs=kick(Y4,(48,20,40),(14,28,75),L4),hands=flail(0,Y4,L4),face=dict(shock=seq([0,0],[Y4,0],[Y4+.12,1.3]),aa=seq([0,0],[Y4,0],[Y4+.15,.8],[L4,.8],[L4+.12,.1]))),
   r=MAN((1.60,.85),-76,root=lambda t:(0,.70*ramp(t,Y4-.03,.22)-.03*max(0,sin((t-Y4-.3)*9))*ramp(t,Y4+.3,.1),0),look=lambda t:(V((-.2,-.2,1.5)),.9),legs=SQT(Y4),lean=lambda t:(34-46*ramp(t,Y4-.05,.18)+sh(t,.7),0),hands=hands(L=H(e4(-.35),(-1,0,-.1),(0,0,-1),75,world=1,pole=(.8,0,-.4)),R=H(e4(.35),(-1,0,-.1),(0,0,-1),75,world=1,pole=(.8,0,-.4))),face=mad),
   rugs=[R4],cam=dict(at=[[0,(.20,-1.75,.16)],[Y4,(.22,-1.75,.16)],[Y4+.2,(.48,-1.72,.17)],[2.1,(.50,-1.62,.20)]],look=[[0,(.45,1.2,1.15)],[Y4,(.45,1.2,1.15)],[Y4+.2,(.80,1.2,1.52)],[L4-.42,(.80,1.2,1.50)],[L4,(.74,1.2,.80)],[2.1,(.74,1.2,.80)]],lens=17,roll=seq([0,-3],[Y4,-3],[Y4+.15,8],[L4-.4,6],[L4,-3],[2.1,-2]),shake_at=[Y4,L4],shake=.03,fstop=11,focus=(0,.85,1.3)),board=[.30,.80])
# 5. three at once
Y5=1.0; R5=dict(at=(-.55,1.1),W=5.0,D=1.35,yaw=0,kind='teal',rep=2,pull=YK(Y5,1.45),lift=lambda t:.34+.46*ramp(t,Y5,.12)); e5=lambda b:RG.held(R5,b)
L5=(2.32,2.16,2.0)
def F5(x,yaw,up,turn,i,L,R,**k):
    d=Y5+.05*(2-i); l=L5[i]; return P((x,1.1),yaw,plant=False,floor=False,look=lambda t:(V((x*.6,-2.5,1.5)),.8),fling=flop(d,up,turn,off=(.10,0),land=l),legs=kick(d,L,R,l),hands=flail(i*2,d,l),face=dict(shock=seq([0,0],[d,0],[d+.12,1.3]),aa=seq([0,0],[d,0],[d+.15,.8],[l,.8],[l+.12,.1])),**k)
SH('Group rates',2.8,'Wide, whip pan','One long rug, three customers in a line. He pulls it and all three go up at once: Granny, the gym guy and Pig Man.',blur=.3,say='SALESMAN: Group rates!   SOUND: three screams, one after another.',vo=[('r5',.08),('p2',Y5+.02),('b2',Y5+.07),('g2',Y5+.12)],sup=[(.12,1.3,'GROUP RATES','sell')],
   g=F5(-2.25,8,.95,-74,0,(55,14,30),(20,24,70)),b=F5(-.75,0,1.15,-96,1,(20,30,60),(62,22,20)),p=F5(.70,-8,.85,-66,2,(40,24,50),(10,30,80)),
   r=MAN((2.52,1.1),-76,root=lambda t:(0,.70*ramp(t,Y5-.03,.22)-.03*max(0,sin((t-Y5-.3)*9))*ramp(t,Y5+.3,.1),0),look=lambda t:(V((.8,-1.5,1.4)),.9),legs=SQT(Y5),lean=lambda t:(34-46*ramp(t,Y5-.05,.18)+sh(t,.7),0),hands=hands(L=H(e5(-.33),(-1,0,-.1),(0,0,-1),75,world=1,pole=(.8,0,-.4)),R=H(e5(.33),(-1,0,-.1),(0,0,-1),75,world=1,pole=(.8,0,-.4))),face=mad),
   rugs=[R5],cam=dict(at=[[0,(-.35,-2.35,.42)],[Y5,(.45,-2.6,.28)],[2.8,(.32,-2.5,.26)]],look=[[0,(-.2,1.2,1.2)],[Y5-.1,(.55,1.2,1.2)],[Y5,(.55,1.2,1.2)],[Y5+.22,(.34,1.2,1.62)],[L5[2]-.4,(.34,1.2,1.62)],[L5[2],(.34,1.2,1.10)],[2.8,(.34,1.2,1.06)]],lens=[[0,18],[Y5-.1,16],[2.8,15.5]],roll=seq([0,-5],[Y5,4],[Y5+.2,-6],[L5[2]-.4,-5],[L5[2],2],[2.8,1]),shake_at=[Y5,*L5],shake=.03,fstop=11,focus=(0,1.1,1.3)),board=[.35,1.5])
# 6. the crime
T6=(-.55,.80); SP=(1.02,1.02); AIM=(T6[0],T6[1],1.40); SY=-math.degrees(math.atan2(SP[0]-T6[0],SP[1]-T6[1])); C6=(.25,-2.05,1.25); HIT=2.55
def slide(t0,d,off): r=Matrix.Rotation(math.radians(-SY),3,'Z'); return lambda t:tuple((r@V(off))*(1-smooth((t-t0)/d)))
fin=lambda t:smooth(t/.14)*(1-smooth((t-1.45)/.3))
SH('All sales final',4.4,'Medium to two-shot','The salesman stands in the middle of his own rug, finger in the air. Shrimp Detective pokes in with his gun out, and everything stops. BANG. Spaghetti and meatballs, on a Persian, and his own rug lands on top.',say='SALESMAN: All sales final!   SOUND: BANG.',vo=[('r6',.10)],sup=[(.14,1.5,'ALL SALES FINAL','title')],
   r=MAN(T6,4,look=looks((0,(.1,-2.2,1.4)),(2.0,(SP[0]-.1,SP[1]-.55,1.62))),lean=lambda t:(-3+(sh(t,.7) if t<1.5 else 0),0),hands=hands(R=H(lambda t:mix([.24,.02,-.38],[.22+.02*sin(t*26),.22,.52],fin(t)),lambda t:mix([0,0,-1],[0,.1,1],fin(t)),lambda t:mix([1,0,0],[-.3,1,0],fin(t)),65,point=True,pole=(.9,.2,-.4)),L=hip('L')),face=dict(pitch=seq([0,1.],[1.5,1.],[1.8,0]),aa=seq([0,.16],[1.4,.16],[1.6,0],[2.05,.0],[2.2,.5]),shock=seq([0,0],[2.05,0],[2.2,1.4])),blinks=[1.85]),
   hero=P(SP,SY,look=at_(*AIM),root=slide(1.55,.34,(2.3,.1,0)),gun=dict(to=AIM,hold=1,shots=[HIT]),blinks=[]),
   rugs=[dict(at=(T6[0],T6[1]-.05),W=2.1,D=1.4,yaw=-4,kind='persian')],
   hit=[dict(t=HIT,what='r',at=T6,z=.02,k=dict(R=.44,H=.40,n=700,meat=10,spread=(.40,.66)),mid=1.0,keep='toupee',ks=1.45,h0=1.75,dz=-.02,rot=(.12,0,.3))],
   cam=dict(at=[[0,(-.30,-1.10,1.20)],[1.45,(-.28,-1.0,1.2)],[1.72,C6],[3.05,C6],[3.6,(.02,-1.60,.72)],[4.4,(.02,-1.52,.70)]],look=[[0,(-.45,.8,1.58)],[1.45,(-.45,.8,1.58)],[1.72,(.22,.95,1.22)],[3.05,(.22,.95,1.22)],[3.6,(.16,.95,.93)],[4.4,(.16,.95,.92)]],lens=[[0,20],[1.45,20],[1.72,25],[3.05,25],[3.6,21],[4.4,21]],roll=seq([0,-8],[1.45,6],[1.72,0]),fstop=9,focus=[[0,(-.5,.75,1.5)],[1.45,(-.5,.75,1.5)],[1.72,(.2,.9,1.4)]]),board=[.7,2.4,2.62,4.2])
# 7. the line
C7=(.22,-.42,1.25)
SH('A crime',2.3,'Low close-up','Shrimp Detective looks at the spaghetti, then into the camera, and says what this was.',say='SHRIMP DETECTIVE: Rug pulls are a crime.',vo=[('s1',.35)],sup=[],
   hero=P(SP,SY+34,look=looks((0,(*T6,.4)),(.15,C7)),gun=dict(to=(-.3,.35,1.15),hold=1),blinks=[2.12]),
   cam=dict(at=C7,look=(.93,.95,1.63),lens=[[0,30],[.35,30],[2.3,33]],roll=seq([0,3],[2.3,1]),fstop=6,focus='s'),board=[.95])
# 8. the book
SH('The book',2.2,'Card','The book stands on a rug outside the shop, next to what is left of the salesman.',set='rugbook',say='MUSIC: one last sting.',sup=[(0,2.2,'Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.','credit')],
   piles=[dict(at=(.40,.02),z=.02,k=dict(R=.34,H=.25,n=520,meat=9,spread=(.38,.62)),keep='toupee',ks=1.25,dz=-.03,rot=(.10,0,.35))],cam=dict(at=(.02,-2.05,.60),look=(.03,.05,.405),lens=[[0,43],[2.2,46]],fstop=8,focus=(-.2,-.02,.4)),board=[1.2])
SHOTS=S_
START={}; TOTAL=0.
for x in S_: START[x['id']]=TOTAL; TOTAL+=round(x['s']*24)/24
if __name__=='__main__': print(len(S_),TOTAL); [print(x['id'],x['name'],x['s'],x['set']) for x in S_]

