exec(open('~/w/g5/base5.py').read());SCN='s9'
import bear,bureau;from bureau import *
fried(True);BC=bear.BearCrab();MO=bear.Mould();FN.show(False);use_basement();X=60.
def V(x,y,z=0):return Vector((X+x,y,z))
# the basement after hours: ceiling tubes nearly out, the sun lower, one hard light behind the mould
BL={o.name.split('.')[0]:o for o in bureau.SETS['basement'] if o.type=='LIGHT'};E0={k:o.data.energy for k,o in BL.items()}
BK_=light('g5back','AREA',(X+.25,3.85,2.05),(-.05,-1,-.30),420,(1,.72,.46),size=1.5);BK_.visible_glossy=False
KEY=light('g5key','AREA',(X-2.2,-2.6,2.3),(.6,1,-.35),60,(1,.88,.76),size=1.6);KEY.visible_glossy=False
def reset(back=1.,key=1.,amb=.35,bp=None,bd=(-.05,-1,-.30)):
    use_basement();hatch(0,0);hatch(1,0);soon(True,0);clock(16,38);paper(False);EE.show(False);BC.show(False);MO.show(False)
    for k,o in BL.items():o.data.energy=E0[k]*(amb if k!='bsun' else .8)
    BK_.data.energy=420*back;KEY.data.energy=60*key;BK_.location=bp or V(.25,3.85,2.05);BK_.rotation_euler=Vector(bd).to_track_quat('-Z','Y').to_euler()
def bearc(t,x,y,yaw,**k):BC.show(True);k.setdefault('lid',max(.42,blink(t,.7)));BC.pose(X+x,y,yaw,t=t,**k)
MX,MY=0.,1.75
def face(o=0):return Vector(BC.eyec.mean(0).tolist())*.6+Vector(list(map(float,BC.mouthc)))*.4
@shot('seam',8.0)
def s_seam(t):
    op=ss(2.6,4.6,t)**1.2+.004*math.sin(t*40)*ss(2.2,2.5,t)*(1-ss(2.6,2.8,t));reset(back=.35+.75*ss(2,4,t),key=.15+.65*ss(3,5,t),amb=.16+.2*ss(2.5,5,t));MO.show(True);MO.at(X+MX,MY,0,0);MO.open(max(0,op));MO.fill(0)
    w_=ss(5.3,7.5,t);d=1.15*w_
    if t>2.3:
        q=MO.bear();q['y']-=d;q['z']*=1-ss(.05,.35,w_);BC.show(True);BC.pose(**q,t=t,dist=d+.001,walk=ss(5.3,5.7,t)*(1-ss(7.1,7.5,t)),lid=1-.56*ss(4.4,5.2,t),l=BC.arm('mould','side',ss(5.2,6.2,t)),r=BC.arm('mould','side',ss(5.2,6.2,t)),jig=.5*ss(7.3,7.5,t)*(1-ss(7.5,8,t)))
    for i,p in enumerate(((-.45,.0,.25),(.42,-.1,.3),(0,-.1,1.7))):fx('haze',V(MX+p[0],MY+p[1],p[2]),.8*ss(2.4,3.2,t)*(1-.6*ss(5,8,t)),((i-1)*.3+.1,0,1))
    z=ss(.6,3.4,t);cam(lerp(V(-.10,.55,1.28),V(-.62,-2.55,1.18),z),lerp(V(-.02,MY-.4,1.30),V(.12,1.1,1.02),z),30-4*z,focus=lerp(V(0,MY-.42,1.3),V(0,MY-.5-d,1.2),z),fs=4,t=t)
PX,PY=0.,.45
@shot('paws',5.5)
def s_paws(t):
    reset(back=1.1,bp=V(.5,2.9,2.1));MO.show(True);MO.at(X+MX,MY+.4,0,0);MO.open(1);a=ss(.3,1.1,t);b=ss(1.3,1.9,t);tw=25*math.sin(max(0,t-1.0)*1.6)*b
    lk=lerp(V(PX-.30,PY-.60,1.05),V(PX+.30,PY-.60,1.05),ss(1.4,1.8,t));lk=lerp(lk,V(-.2,-2.4,1.5),ss(2.4,2.7,t))
    bearc(t,PX,PY,-6,r=dict(a='side',b=dict(k='up',add=(.02,-.03,.02)),mix=a),l=dict(a='side',b=dict(k='up',add=(.02,-.03,.02)),mix=b),head=((-14+28*ss(1.4,1.8,t))*(1-ss(2.4,2.7,t))*a,12*a*(1-ss(2.4,2.7,t)),0),look=tuple(lk),say='s9_01',off=2.95,brow=.35*ss(2.4,2.8,t),jig=.25*ss(3,3.3,t)*(1-ss(4,4.6,t)))
    c=V(PX,PY,1.28);cam(V(-.34+.02*t,-1.70,1.36),c,37,focus=V(PX,PY-.3,1.4),fs=3.5,t=t)
@shot('mine',10.0)
def s_mine(t):
    reset(back=1.1,bp=V(.5,2.9,2.1));MO.show(True);MO.at(X+MX,MY+.4,0,0);MO.open(1);th=ss(.4,.8,t)*(1-ss(2.6,2.9,t))+ss(5.2,5.5,t)*(1-ss(7.0,7.2,t))
    lk=lerp(V(-.2,-2.4,1.5),V(1.6,-1.2,2.5),th);bearc(t,PX,PY,-6,r=BC.arm(dict(k='up',add=(.02,-.03,-.08)),'chest',ss(4.5,5.0,t)),l=BC.arm(dict(k='up',add=(.02,-.03,-.08)),'side',ss(.6,1.4,t)),head=(10*th,-9*th,3*th),look=tuple(lk),say='s9_02',off=2.65,brow=.5*th-.1,lid=max(.42-.12*ss(8.2,8.6,t),blink(t,1.9)))
    cam(V(.40-.012*t,-1.22+.028*t,1.50),V(PX+.03,PY-.1,1.33),34,focus=V(PX,PY-.3,1.45),fs=3.2,t=t)
@shot('bite',5.5)
def s_bite(t):
    reset(back=1.1,bp=V(.5,2.9,2.1));MO.show(True);MO.at(X+MX,MY+.4,0,0);MO.open(1);k=ss(.35,.95,t)*(1-ss(1.35,1.8,t));op=.8*ss(.45,.85,t)*(1-ss(1.05,1.15,t));ch=(.16+.14*math.sin(t*14))*(1.3<t<2.2);bt=1. if t>1.10 else 0.
    pa=V(PX-.28,PY-.55,1.2);lk=lerp(V(-.2,-2.4,1.5),pa,max(ss(.1,.35,t)*(1-ss(1.9,2.2,t)),ss(3.6,3.9,t)*(1-ss(4.9,5.2,t))))
    ls=('s9_03',2.35) if t<3.7 else ('s9_04',4.35);bearc(t,PX,PY,8,r=BC.arm('up','mouth',k),l='side',mouth=max(op,ch),bite=bt,say=ls[0],off=ls[1],look=tuple(lk),head=(-10*ss(3.6,3.9,t),8*ss(3.6,3.9,t),0),brow=.1+.5*ss(4.2,4.4,t),jig=.8*ss(1.08,1.15,t)*(1-ss(1.2,2,t)),lid=max(.42+.3*ss(1.3,1.5,t)*(1-ss(2,2.2,t)),blink(t,.1)))
    cam(V(-.42+.015*t,-1.45,1.42),V(PX-.03,PY-.1,1.33),38,focus=V(PX-.1,PY-.35,1.4),fs=3.4,t=t)
CX,CY=2.98,2.92
@shot('corner',4.5)
def s_corner(t):
    reset(back=.75,amb=.5,bp=V(1.2,3.7,2.3),bd=(.7,-.5,-.5));u=ss(0,2.6,t);p=lerp(V(1.6,1.2),V(CX,CY),u);d=(p-V(1.6,1.2)).length;g=ss(.4,1.2,t);sh=math.sin(t*2.6)*ss(2.4,2.9,t)
    bearc(t,p.x-X,p.y,-42,dist=-d-.001,walk=1-ss(2.3,2.7,t),l=dict(a='side',b=dict(k='chest',add=(0,-.02,.04)),mix=g),r=dict(a='side',b=dict(k='wide',add=(-.10,-.18,.04)),mix=g),bite=1,look=tuple(lerp(BC_P(p,-.3),BC_P(p,.4),.5+.5*sh)),head=(16*sh,4,0),lid=.34,brow=.6,crouch=.5*g,jig=.5*ss(2.5,2.6,t)*(1-ss(2.7,3.3,t)))
    cam(V(-.15+.04*t,-1.15,1.35),V(2.35,2.55,1.0),30,focus=V(CX,CY,1.3),fs=4,t=t)
def BC_P(p,a):return p+Vector((-.9+a,-1.0-a,.7))
@shot('notice',6.6)
def s_notice(t):
    reset(back=.6,amb=.42,key=.35,bp=V(-3.3,.3,2.3),bd=(1,-.3,-.35));eel(t,X-1.55,-1.9,140,lid=.44+.56*blink(t,1.0)-.16*ss(1.0,2.2,t),open=.10*ss(.5,1.4,t)+.05*math.sin(t*7)*ss(.6,1.2,t)*(1-ss(1.7,2.1,t)),pitch=3*math.sin(t*.8),gaze=(0,1.5*math.sin(t)),swallow=None if not 1.9<t<3.0 else 1-(t-1.9)/1.1)
    H=EE.fh.H.translation;cam(H+V(.92-.05*t-X,1.20-.05*t,-.10),H+V(.10-X,.10,-.10),46,focus=H+V(.09-X,.12,0),fs=2.8,t=t)
@shot('vision',4.2)
def s_vision(t):
    reset(back=.16,amb=.30,key=.3,bp=V(3.6,3.6,2.2),bd=(-.7,-.8,-.35));bearc(t,CX-.25,CY-.35,-42,l='chest',r='mould',bite=1,look=tuple(V(-1.5,-1.9,1.8)),lid=.30-.04*ss(1,2,t),brow=.8,crouch=.35,head=(0,-3,0),jig=.10)
    f=V(CX-.35,CY-.5,1.28);cam(lerp(V(.75,.45,1.52),V(1.10,.80,1.50),ss(0,4.2,t)),f,40,focus=f,fs=3,t=t*.5)
@shot('chase',5.7)
def s_chase(t):
    reset(back=.8,amb=.55,key=1.2,bp=V(-1.0,3.7,2.4),bd=(.5,-1,-.4));P=[V(2.6,2.4),V(2.1,-.6),V(3.35,-2.1),V(5.6,-2.2)];L=[(b-a).length for a,b in zip(P,P[1:])];s=max(0,2.75*max(0,t-.35));s=min(s,sum(L)-.01);q=s;i=0
    while i<2 and q>L[i]:q-=L[i];i+=1
    p=lerp(P[i],P[i+1],min(1,q/L[i]));y0=[-9,48,86];yw=y0[i]
    if i<2:yw=y0[i]*(1-ss(.65,1,q/L[i])*.5)+y0[i+1]*ss(.65,1,q/L[i])*.5
    if i>0:yw=yw if q/L[i]>.35 else (y0[i-1]+y0[i])/2*(1-q/L[i]/.35)+y0[i]*(q/L[i]/.35)
    if s<sum(L)-.1:bearc(t,p.x-X,p.y,yw,z=max(0,(p.x-X-4.05)*.6),dist=s+.001,run=1,l='side',r='side',bite=1,look=tuple(p+Vector((.5,-2,1.4))),lid=.3,brow=.8,jig=.4)
    u=max(0,t-2.4);a,b=V(-1.55,-1.2),V(2.6,-2.05);sp=.92*u;x,y=(lerp(a,b,min(1,sp/(b-a).length))[:2]);m=ss(2.4,2.8,t);sn=math.sin(u*5.0);yaw=140-62*ss(1.8,2.7,t)
    eel(t,x,y,yaw,z=.010*abs(sn)*m,legs=(15*sn*m,8*m),arms=lambda:(EE.sides(),stride(EE,sn*m,15)),lid=.44+.56*blink(t,.8),hy=-14*ss(.3,1.0,t)*(1-ss(2.0,2.7,t)))
    cam(V(-2.9+.03*t,1.75,1.45),V(1.35,-1.35,1.0),24,focus=V(1.6,-1.2,1.2),fs=6,t=t)
finish()
