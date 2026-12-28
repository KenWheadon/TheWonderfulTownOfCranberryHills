from common import *
from bear import *
import crew as CW
from fam import Family
from eel import Eel
sys.path.append('~/w/share/src/group7')
from plinth import plinth
C=c2.Clerk();TG=Tongs();ST=strip();O=OFF['steps'];CR=CW.crew();HO=CW.Hose();HO2=CW.Hose();EN=CW.Engine();CB=CW.Clipboard()
PL_=plinth();FM=Family();EE=Eel();EJ=EelJaws(EE);fried(EE,True)
#_s=open('~/w/film.py').read();exec(_s[_s.index('# ---- crispy batter'):_s.index('# ---- mop bucket')]);fried(True);EE.fh.fl.hide_render=True;J2=Jaws2(EE)
for o in list(EE.objs.values())+EE.xt:o.pass_index=2
try:from bear import BearCrab;BC=BearCrab()
except ImportError:BC=None
W=lambda x,y,z:Vector((x,y,z))+O
FX,FY=-.36,-.12;CX,CY,CZ=.45,-.70,.45
def clear(h=4,m=40,door=0):
    CF.hide_render=True;[l.__setattr__('hide_render',False) for l in FL_]
    use_steps();[o.__setattr__('hide_render',False) for o in PL_];sclock(h,m);doors(door);C.show(False);TG.show(False);ST.show(False);EE.show(False);[o.__setattr__('hide_render',True) for o in EJ.objs];FM.show(False);HO.show(False);HO2.show(False);EN.show(False);CB.show(False);FN.show(True)
    for f in CR.values():f.show(False)
    for c in CG:c.off()
    if BC:BC.show(False)
def fin(t,look=(0,12),say=None,off=0,g=.8,vis=True,cig=True,drag=0,smk=.45):
    FN.put(O.x+FX,O.y+FY,0,z=O.z+.87-FN.pz,legs=(-80,42),lean=16,look=(look[0]+1.2*math.sin(t*.9),look[1]+1.0*math.sin(t*1.3)),spread=45)
    for k in 'lr':FN.rot('foot_'+k,x=32)
    p=W(FX-.13,FY-.50,1.16+.004*math.sin(t*1.7));gp=FN.hold('r',p,d=(.35,-.85,-.25),curl=48,thumb=24,pole=(-1,.4,-.7))
    FN.hand('l',W(FX+.21,FY-.43,1.02),d=(-.35,-.8,-.45),curl=24,pole=(1,.4,-.6))
    FN.done(t,say,off);TG.show(True);gp=FN.grip('r');TG.at(gp,(.72,-.66,.16),(-.05,-.62,.78));ST.show(True);M_=TG.paper(up=(-.25,.70,.62),depth=.018);u=.006*math.sin(t*2.1);ST.place(M_@Matrix.Translation((0,.0255,0))@Matrix.Rotation(u,4,'Y'));burning(t,1,g)
    fx('smoke',M_@Vector((.06,.055,0)),smk*.6)
    if cig:mcig(0,L=.07-.0*t,ash=.7,off=(.012,0),sp=.25,smoke=1.1)
    if not vis:
        FN.show(False);TG.show(False);ST.show(False);[c.off() for c in CG];FXL.clear()
def clerk(t,look=(0,4),say=None,off=0,sim=0,lean=5,seed=1,face={},side=0,vis=True):
    C.show(True);C.put(O.x+CX,O.y+CY,0,z=O.z+CZ,sit=True,lean=lean+.5*math.sin(t*1.3),look=look,side=side);C.simmer(t,sim) if sim else C.simmer(t,0)
    if say:C.say(say,t,off,seed=seed,**face)
    else:C.apply(mix(dict(eyeBlink=blink(t,seed,3.7)),face))
    if not vis:C.show(False)
def est(t):
    clear(door=.9*ss(2.9,3.8,t));fin(t,look=(0,16));cam((3.0-.10*t,-8.2+.22*t,1.35),(.1-.0*t,1,2.55),25,fs=8,t=t)
HP=[(.55,4.75,1.2),(.55,4.15,1.2),(.60,3.45,1.2),(.68,2.75,1.2),(.74,2.05,1.2),(.74,1.35,1.2),(.62,.80,1.05),(.45,.42,.9),(.45,.05,.75),(.45,-.32,.6),(CX,CY,CZ)]
def out(t):
    clear(door=.92);l=-34*ss(2.2,3.0,t)*0;fin(t,look=(38*ss(4.65,5.0,t),14-6*ss(4.65,5,t)));C.show(True);C.simmer(t,0)
    C.hop([tuple(W(*p)) for p in HP],t+.12,yaw=0,look=(0,8));C.apply(dict(eyeBlink=blink(t,1)))
    cam((-1.05+.05*t,-3.75,1.02),(.18,.6,1.62-.03*t),31,focus=(.2,0,1.6),fs=5.6,t=t)
def two(t):
    clear(door=.92);fin(t,look=(18*ss(.2,.8,t)*(1-ss(3.2,3.8,t))+14*ss(4.4,4.9,t),10));clerk(t,look=(-3-10*ss(.3,.6,t)*(1-ss(1.0,1.3,t)),4),say='s10_01',off=1.15,face=dict(browInnerUp=.12));cam((.12-.02*t,-3.55+.05*t,1.55),(.06,-.2,1.42),38,focus=(.1,-.55,1.8),fs=4,t=t)
def fcu(line,off,look,lk2=None,z=0):
    def f(t):
        l=look if lk2 is None else (look[0]+(lk2[0]-look[0])*ss(lk2[2],lk2[2]+.45,t),look[1]+(lk2[1]-look[1])*ss(lk2[2],lk2[2]+.45,t));clear(door=.92);clerk(t,vis=False);fin(t,look=l,say=line,off=off);cam((.28-.03*t,-1.62+z,1.86),(FX+.09,FY-.22,1.60),42,focus=(FX+.08,FY-.35,1.76),fs=3.2,t=t)
    return f
def ccu(line,off,look,lk2=None,face={},z=0,seed=2):
    def f(t):
        l=look if lk2 is None else (look[0]+(lk2[0]-look[0])*ss(lk2[2],lk2[2]+.45,t),look[1]+(lk2[1]-look[1])*ss(lk2[2],lk2[2]+.45,t));clear(door=.92);fin(t,vis=False);firelight(t,1,.8);clerk(t,look=l,say=line,off=off,face=face,seed=seed);cam((.02+.02*t,-1.98+z,1.88),(CX-.02,CY,1.78),50,focus=(CX,CY-.08,1.82),fs=3.2,t=t)
    return f
def beans(t):
    clear(door=.92);fin(t);k=ss(.5,2.3,t);clerk(t,sim=.02+.85*k);fx('haze',W(CX,CY-.05,1.34),.45*k,(.05,0,1));cam((CX+.30-.04*t,CY-.62,1.72),(CX-.03,CY-.10,1.25),42,focus=(CX,CY-.14,1.25),fs=4,t=t)
def nice(t):
    clear(door=.92);fin(t,vis=False);firelight(t,1,.8);d=ss(.35,.8,t)*(1-ss(1.45,2.0,t));clerk(t,look=(-4+4*d,3+30*d),say='s10_08',off=2.25,sim=.85,seed=.4,face=dict(browInnerUp=.35*ss(.5,1.,t),mouthSmile=.30*ss(1.9,2.8,t),cheekSquint=.12*ss(2,3,t),eyeSquint=.08));fx('haze',W(CX,CY-.05,1.36),.40,(-.05,0,1));cam((.10+.02*t,-1.98+.02*t,1.80),(CX-.02,CY,1.73),46,focus=(CX,CY-.08,1.82),fs=3.0,t=t)
EX=.4
def love(t):
    clear(4,45,.92);fin(t,look=(12*ss(.5,1.6,t)*(1-ss(4.2,4.6,t)),9));clerk(t,look=(-12*ss(1.0,2.2,t)*(1-ss(4.3,4.7,t)),4),sim=.85,side=-5*ss(.8,2.6,t));fx('haze',W(CX,CY-.05,1.36),.5,(-.12,0,1))
    if t>2.9:u=min(1,(t-2.9)/2.2);x=-19+(19+EX)*(1-(1-u)**2.0);EN.at(O.x+x,O.y-5.5,0,z=.012*math.sin(t*20)*(1-u));EN.lights(t);
    cam((.10,1.10-.03*t,2.22),(.04,-3.0,1.36),24,focus=(.05,-.4,1.7),fs=4,t=t)
def clk(t):clear(4,45,.92);fin(t,vis=False);cam((.9,-3.5,2.6),(0,3.98,5.60-.02*t),62,focus=(0,3.98,5.7),fs=5,t=t)
def engine(t):EN.at(O.x+EX,O.y-5.5,0);EN.lights(t)
def five(t):
    clear(4,45,.92);clerk(t,vis=False);fin(t,look=(-4,2),say='s10_09',off=.4);engine(t);cam((-.05-.02*t,-1.72,1.70),(FX+.05,FY-.22,1.59),42,focus=(FX+.03,FY-.35,1.76),fs=3.2,t=t)
CF=light('crewfill','AREA',W(-.6,1.6,3.4),(.12,-1,-.42),0,(1,.88,.72),size=2.2)
def crewset(t,aim=0,say=None,off=0,clip=0):
    CF.data.energy=170;CF.hide_render=False
    a,b,c=CR['old'],CR['young'],CR['third']
    a.show(True);a.put(O.x-.55,O.y-2.35,180,look=(-8,-6-2*math.sin(t)),lean=1);CB.show(True);a.sides();a.clip(CB,clip);a.done(t,say,off,seed=1,face=dict(browDown=.18))
    outl=EN.outlet(1);tl=lambda x:[outl,outl+Vector((0,.5,-.35)),W(x*1.3,-3.75,.06),W(x*1.25+.35,-3.35,.05)]
    for f,x,y,h,s in((b,.55,-2.45,HO,0),(c,1.55,-2.55,HO2,2)):
        f.show(True);f.put(O.x+x,O.y+y,180,look=(-6 if x<1 else -14,-6),lean=6*aim+1,legs=(-12*aim,8*aim));h.show(True);tgt=W(FX,FY-.2,1.7);p=W(x-.12,y+.42,.98+.22*aim+.01*math.sin(t*3+s));d=(tgt-p).normalized()*aim+Vector((-.1,.6,-.75))*(1-aim)+Vector((0,0,.10*aim));f.aimhose(h,p,d,tl(x));f.done(t,seed=s+2,face=dict(browInnerUp=.5*aim if f is b else 0,mouthSmile=.45*aim if f is b else 0))
def chief(t):
    clear(4,45,.92);fin(t,vis=False);engine(t);crewset(t,0,'s10_10',.4,clip=.6);cam((-.30+.03*t,-.62,1.78),(-.50,-2.4,1.56),40,focus=(-.55,-2.3,1.62),fs=3.6,t=t)
def hoses(t):
    clear(4,45,.92);clerk(t,vis=False);fin(t,vis=False);engine(t);crewset(t,ss(.25,.85,t));cam((-.10,-.35,1.62),(.52,-2.5,1.24),30,focus=(.5,-2.2,1.3),fs=4,t=t,shake=.25*ss(.5,.9,t)*(1-ss(.9,1.4,t)))
L_=OFF['lobby'];LW=lambda x,y,z:Vector((x,y,z))+L_
def lob(t):
    clear(4,45,1);use_lobby();clock(4,46);serving(4);paper(False);shutter(0);doors(1);ropes(True);shafts(False);roof(True);fin(t,vis=False);[l.__setattr__('hide_render',True) for l in FL_]
def fam(t,m=0,look=(.6,-6.1,.9)):
    L=[float(v) for v in LW(*look)]
    FM.pose(FM.KID,L_.x-2.10,L_.y-5.35,.62,yaw=80,mouth=m,look=L,lid=max(.40,blink(t,2.6,2.7)),brow=-.8,t=t+4);FM.pose(FM.MUM,L_.x-2.95,L_.y-4.80,1.05,yaw=78,look=L,lid=max(.5,blink(t,.4)),brow=-.5,t=t,l=dict(q=(.36,-.60,.57),d=(-.7,-.6,-.1)),r=dict(q=(-.36,-.60,.57),d=(.7,-.6,-.1)));FM.pose(FM.TEEN,L_.x-2.95,L_.y-5.98,.88,yaw=90,look=L,lid=max(.55,blink(t,1.7)),brow=-.1,t=t+2)
def fall(t):
    lob(t);u=max(0,t-.85);y=-2.05-2.70*min(1,t/.95);k=BC.trip(u) if t>.85 else (0,0,0);BC.show(True);BC.pose(L_.x+.10,L_.y+y,0,0,t=t,dist=min(t,.95)*2.8,run=1,walk=1-ss(.85,1.0,t),l='wide',r='wide',mouth=.55*ss(.75,.9,t)*(1-ss(1.7,2.1,t)),fall=k[0],on='front',jig=k[2],lid=.25,look=tuple(LW(0,-9,.6)))
    cam((-1.00+.03*t,-9.0,.62),(.10,-5.1,.98-.40*ss(.85,1.5,t)),30,focus=(.1,-5.9,.5),fs=5.6,t=t,shake=.5*max(0,1-abs(t-1.45)/.25),off='lobby')
def eelpose(t,wide,inner,bite,lean=16,pitch=16,yaw=0,dx=0):
    EE.show(True);EE.put(L_.x+.98+dx,L_.y-6.02,-104,z=-EE.floor,lean=lean);EE.sides();EJ.pose(t,wide=wide,inner=inner,bite=bite,yaw=yaw,pitch=pitch);fried(EE,True)
def down(t,**k):BC.show(True);BC.pose(L_.x+.10,L_.y-4.75,180,0,t=t,l='wide',r='chest',fall=1,on='back',lid=.15,look=tuple(LW(.6,-6.0,1.7)),brow=-.8,**k)
def eelw(t):
    lob(t);down(t,mouth=.12);u=ss(.0,1.2,t);eelpose(t,.45*ss(1.0,1.9,t),0,0,lean=4+12*u,pitch=2+14*u);cam((-1.05,-8.72+.05*t,.55),(.30,-5.7,1.02),27,focus=(.7,-6.0,1.5),fs=5.6,t=t,off='lobby')
def eelc(t):
    lob(t);eelpose(t+2,.45+.45*ss(0,.4,t),ss(.55,1.15,t),0);p=EE.fh.H.translation-L_;cam((p.x-1.00+.04*t,p.y-.98+.04*t,p.z-.26),(p.x-.17,p.y+.03,p.z-.14),45,focus=(p.x-.14,p.y-.02,p.z-.08),fs=4,t=t,off='lobby')
def dad(t):
    lob(t);fam(t,mouth_of('s10_11',t,.95)*.42);cam((-.42-.05*t,-5.62,.66),(-2.35,-5.22,.58),32,focus=(-1.85,-5.35,.55),fs=3.6,t=t,off='lobby')
SHOTS=[('est',3.8,est),('out',5.2,out),('two',5.5,two),('finB',2.9,fcu('s10_02',.4,(34,2))),('clkA',3.5,ccu('s10_03',.45,(-26,2),(-4,2,2.2))),('finC',2.4,fcu('s10_04',.75,(4,10),(30,3,.45))),('clkB',1.7,ccu('s10_05',.30,(-28,2),seed=1)),('finD',1.9,fcu('s10_06',.40,(33,2))),('clkC',2.1,ccu('s10_07',.35,(-28,2),(-5,4,1.7),seed=.6)),('beans',2.7,beans),('nice',4.4,nice),('love',6.0,love),('clk',1.0,clk),('five',1.8,five),('chief',3.3,chief),('hoses',2.2,hoses),('fall',2.5,fall),('eelw',2.0,eelw),('eelc',2.6,eelc),('dad',2.4,dad)]
EXPO=dict(fall=.8,eelw=.8,eelc=.42,dad=.7,chief=0,hoses=0,love=-.1)
if __name__=='__main__':finish(SHOTS)
