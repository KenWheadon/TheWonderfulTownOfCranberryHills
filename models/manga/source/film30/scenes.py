"""scenes.py : what stands where in OLD NEWS. s Shrimp Detective, w Salandra, x Melikoi, m his mother, r the masked shrimp, and people in the photographs.
In her room Shrimp Detective and Salandra are on the left, Melikoi and his mother on the right. She sits behind the table."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes29b import *
import news30 as NW,mel as ML,family24 as FY
from news30 import BY as YB
TT=.74
def MO(s,at,yaw,look=None,face='calm',low=0,gl=1,**q): o=who(s,'m','mom',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**q}); gl and NW.wears(s.A['m'],low); return o
def msit(s,face='calm',look=None,x=.55,y=.52,R=None,L=None,gl=1,low=0): BZ.chair28(Tr((x,y+.12,0))); s.sit('m','mom',Tr((x,y+.12,0)),0.,y=.04,z=.55,feet=((.12,-.34,0),(.12,-.34,0)),look=look or (x,-5,1.3),face=E(face),R=R or W((x-.17,.05,TT+.05),(.2,-1,0),(0,0,-1),14),L=L or W((x+.17,.05,TT+.05),(-.2,-1,0),(0,0,-1),14)); gl and NW.wears(s.A['m'],low)
def beams(s,to,k='m'): a=s.A[k]; Q_=ML.eyes(a,0); b=ML.Beams(lambda t:[[tuple(e),tuple(to)] for e in Q_],0.,2.,speed=30.,light=20); b.tick(1.); s.PT['hit']=tuple(to); rods([(tuple(e),tuple(to),.013) for e in Q_],'PkR','bmr',8); t=V(to); rods([(tuple(t),tuple(t+V((math.cos(a)*r,-.03,math.sin(a)*r))),.008) for a,r in zip(np.linspace(.2,2*math.pi,11),(.16,.10)*6)],'PkR','bms',6)
# ------------------------------------------------------------------ the door
def door30(s): FY.corridor(0); S_(s,(.46,-1.20),172,(0,1,1.55),'stern',R=GUNUP); gunhand(s); W_(s,(-.52,-1.1),170,(0,1,1.55))
def opened30(sf='calm',xf='talk',w=1):
    def f(s): FY.corridor(1); X_(s,(.10,1.02),-10,(-.35,-.3,1.5),xf,R=CLASP['R'],L=CLASP['L']); S_(s,(-.55,-.10),150,(.1,1.0,1.5),sf); w and W_(s,(.95,-.15),-150,(.1,1,1.5))
    return f
def callsmom(s): FY.corridor(1); X_(s,(.10,1.02),70,(1.6,1.5,1.9),'yell',R=CLASP['R'],L=CLASP['L'])
# ------------------------------------------------------------------ upstairs
def intro(s): NW.room30(); NW.table30(.25); FY.cup(Tr((.20,-.20,TT)),1.5); NW.toaster(.95,-.10); msit(s,x=.35); S_(s,(-.72,-.9),156,(.35,.5,1.3)); X_(s,(1.35,.85),-28,(-.6,-.8,1.5),'calm',R=HIP)
def attable(mf='calm',sf='calm',ml=None,sl=None,gl=1,low=0,bill=1,toast=1,hot=None,sR=None,mR=None,mL=None,x_=0,w=0,xf='calm',xl=None,extra=None,stand=0,cup=0):
    """he stands on the left, she sits on the right behind the table"""
    def f(s):
        NW.room30(); NW.table30(.35); toast==1 and NW.toaster(1.00,-.12); toast==2 and PK.pile((1.0,-.15,TT),.20,.18,260,.010,2,4,TT); cup and FY.cup(Tr((.10,-.22,TT)),1.6)
        bill and CK.invoice(Tr((.38,-.25,TT+.012))@Rz(8)@Rx(-88)@Matrix.Scale(.15,4))
        msit(s,mf,ml or (-.7,.1,1.5),R=mR,L=mL,gl=gl,low=low); S_(s,(-.72,.10),54,sl or (.5,.5,1.3),sf,R=sR or REST)
        x_ and X_(s,(1.42,.55),-44,xl or (.4,.4,1.3),xf); w and W_(s,(-1.42,.62),52,(.5,.5,1.3)); hot and beams(s,hot); extra and extra(s)
    return f
def toastzap(s): attable('calm','wide',ml=(1.0,-.1,.9),sl=(1.,-.1,1.),gl=0,hot=(.98,-.14,TT+.14),mR=W((.20,.05,TT+.10),(.2,-1,0),(0,0,-1),40),extra=lambda s:NW.glasses(Tr((.10,-.02,TT+.05))@Rz(20)@Rx(-50),.9))(s)
def toastclose(s): cube((0,3,2),(18,.1,8),'HsPapB','bk',bevel=0); LO.flat(-3,-3,3,2,0,'PkWood','tp'); PK.pile((0,0,0),.24,.20,420,.0095,0,4,0.); cube((.14,-.06,.15),(.11,.016,.10),'PkS','tsb',bevel=.006); cube((-.06,.02,.24),(.11,.016,.10),'PkS','tsb',bevel=.006); s.PT['c']=(0,0,.12)
# ------------------------------------------------------------------ the toy
def brings(s): attable('talk','calm',bill=0,toast=2,ml=(-.6,.1,1.4),mR=H((.06,.44,.04),(0,1,.3),(1,0,0),40),extra=lambda s:NW.toygun(Tr(s.A['m'].grip('Right',0).translation+V((-.06,-.05,.06)))@Rz(0),1.25))(s)
def evidence(s): attable('calm','stern',bill=0,toast=2,sl=(-.25,-.4,1.25),sR=H((.06,.40,-.02),(0,.5,1),(0,-1,0),40),extra=lambda s:NW.toygun(Tr(s.A['s'].grip('Right',0).translation+V((.02,-.05,.05)))@Rz(20),1.15))(s)
def standback(flag=0,w=1):
    """he aims it at the wall, and everybody waits"""
    def f(s):
        NW.room30(win=1,pics=0); t=(-2.2,.1,1.45); S_(s,(.05,.0),-84,t,'stern',R=s.aim(t,.52)); g=s.A['s'].grip('Right',0).translation; NW.toygun(Tr(g+V((-.04,-.02,.06)))@Ry(0),1.35,flag); w and W_(s,(.78,.55),-60,(-.7,.1,1.45)); X_(s,(1.30,.25),-66,(-.7,.1,1.45),'calm'); MO(s,(1.75,.75),-60,(-.7,.1,1.45))
    return f
def flagbig(s): NW.room30(win=0,pics=0); t=(-2.2,.1,1.48); S_(s,(.50,.12),-78,(-.7,-.2,1.45),'calm',R=s.aim(t,.52)); g=s.A['s'].grip('Right',0).translation; NW.toygun(Tr(g+V((-.04,-.03,.06))),1.55,1); s.PT['c']=(-.15,.0,1.45)
def holdtoy(sf='calm',wf='talk'):
    def f(s): NW.room30(win=0); S_(s,(.50,.05),-44,(.15,-.4,1.3),sf,R=H((.06,.40,-.02),(0,.5,1),(0,-1,0),40)); NW.toygun(Tr(s.A['s'].grip('Right',0).translation+V((-.04,-.05,.05)))@Rz(-8),1.1,1); W_(s,(-.95,.10),52,(.4,-.1,1.4),wf)
    return f
CUP3=(-.10,-.24,TT)
def lookscup(hot=0,toast=2):
    def f(s): c=V(CUP3)+V((0,0,.09)); attable('calm','wide' if hot else 'calm',ml=tuple(c),sl=tuple(c),low=1,bill=0,toast=toast,cup=0,x_=1,xl=tuple(c),xf='wide' if hot else 'calm',w=1,extra=lambda s:(FY.cup(Tr(CUP3),1.7),hot and beams(s,tuple(c))))(s)
    return f
def cupdone(s): cube((0,3,2),(18,.1,8),'HsPapB','bk',bevel=0); LO.flat(-3,-3,3,2,0,'PkWood','tp'); FY.cup(Tr((0,0,0)),2.6); PK.pile((.0,0,.19),.13,.13,260,.0075,0,4,.19); PK.pile((.24,-.10,0),.10,.03,70,.0075,2,2,0.)
def allwatch(s): c=V(CUP3)+V((0,0,.09)); lookscup(1)(s)
def proud(xf='talk',mf='calm'):
    def f(s): NW.room30(win=0); NW.table30(-.1,-.25,2.2); PK.pile((-.55,-.30,TT),.10,.09,110,.008,0,4,TT); X_(s,(.72,.35),-52,(-.3,.4,1.3),xf); msit(s,mf,(.6,.3,1.5),x=-.30,y=.50)
    return f
# ------------------------------------------------------------------ old news
def boxon(mf='talk',sf='calm',n=0,**k): return attable(mf,sf,bill=0,toast=0,ml=(-.5,.1,1.45) if mf=='talk' else (-.10,-.1,1.),sl=(-.05,-.1,1.) if n else None,extra=lambda s:NW.box30(.02,-.15,TT,.95),**k)
def holdspaper(s): attable('talk','calm',bill=0,toast=0,sl=(.2,.2,1.15),ml=(-.6,.1,1.5),mR=H((.16,.42,.08),(-.1,.5,1),(-.2,-1,0),40),mL=H((.16,.42,.08),(-.1,.5,1),(.2,-1,0),40),extra=lambda s:(NW.box30(-.05,-.15,TT,.9),NW.smallpaper(Tr(mid(s,'m')+V((0,-.05,-.02)))@Rz(-14)@Rx(-6),.60)))(s)
def RB(s,at,yaw,look=None,face='stern',**q): return who(s,'r','robin',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**q})
def news(n):
    def f(s):
        cube((0,3.6,1.6),(8,.1,6),'PkS','phb',bevel=0); LO.flat(-6,-.5,6,3.6,.0,'PkPaper','phf')
        if n==0: # a safe with its door open
            cube((-.15,1.6,1.1),(1.7,.9,2.1),'PkG','saf',bevel=.02); cube((-.15,1.13,1.1),(1.40,.05,1.8),'PkK','saf',bevel=0); d=root_('sfd',Tr((-1.0,1.12,1.1))@Rz(62)); cube((-.75,0,0),(1.5,.16,1.9),'PkG','sfd',d,bevel=.02); rods([((-.75,-.20,0),(-.75,-.1,0),.20)],'PkPaper','sfk',24,d); X28(s,'q','wheelman',(.72,.55),-28,(-.1,.9,1.3),'shock',R=CHEER,L=CHEER); NW.sheet30('RICH MAN ROBBED','HE HAD IT COMING',size=.27)
        if n==1: # a line of people with plates
            for i,(k,nm,x,y) in enumerate((('g','granny',-.85,.55),('e','chips',-.22,.85),('q','bongoman',.40,.60),('h_','librarian',.95,.95))): X28(s,k,nm,(x,y),[10,4,-4,-12][i],(x*.6,-4,1.4),'happy',R=H((.08,.42,-.06),(-.1,1,.1),(0,0,1),14),L=REST); g=s.A[k].grip('Right',0).translation; HO.plate(Tr(g+V((0,-.06,.03)))) if 0 else rods([(tuple(g+V((0,-.08,.02))),tuple(g+V((0,-.08,.035))),.14)],'PkPaper','plt',28); PK.pile(tuple(g+V((0,-.08,.035))),.11,.11,130,.009,1,i+2,float(g.z+.035))
            NW.sheet30('POOR FED','SECONDS FOR EVERYBODY',size=.36)
        if n==2: PK.pile((0,.9,0),.95,1.05,900,.020,0,6,0.); HO_hat(Tr((.02,.85,1.02))@Ry(8)); NW.sheet30('BANKER IS LINGUINE','WITH CLAMS',size=.255)
    return f
def HO_hat(M): g=root_('tph',M); rods([((0,0,0),(0,0,.025),.34),((0,0,.02),(0,0,.46),.21)],'PkK','tph',36,g); rods([((0,0,.05),(0,0,.12),.216)],'PkPaper','tpb',36,g)
def takes(s): NW.roofs(); RB(s,(-.25,.35),28,(3,-3,1.6),R=H((.36,.42,.0),(.3,1,.0),(-1,0,0),60),L=H((.24,.06,.10),(-.2,-.3,1),(0,1,0),50)); s.shoot('r'); c=V(s.A['r'].grip('Left',0).translation); ball(tuple(c+V((.10,.20,-.22))),(.46,.38,.54),'PkWood','sck'); rods([(tuple(c),tuple(c+V((.07,.13,-.02))),.05)],'PkWood','sck2',12)
def gives(s):
    NW.alley(); RB(s,(-.72,.55),48,(.3,.2,1.3),'calm',R=H((.10,.46,-.08),(0,1,.1),(0,0,1),14)); g=s.A['r'].grip('Right',0).translation; rods([(tuple(g+V((.05,-.04,.02))),tuple(g+V((.05,-.04,.035))),.16)],'PkPaper','plt',28); PK.pile(tuple(g+V((.05,-.04,.035))),.14,.14,170,.010,2,3,float(g.z+.035))
    for i,(k,nm,x,y) in enumerate((('g','granny',.28,.50),('e','bongoman',.78,.95),('q','chips',1.22,1.35),('h_','librarian',1.62,1.75))): X28(s,k,nm,(x,y),-56,(-.6,.5,1.4),'happy',R=H((.10,.38,-.06),(-.1,1,.1),(0,0,1),14),L=REST)
# ------------------------------------------------------------------ the picture
def gundown(mf='calm',sf='talk',mlow=0,ml=None,tk=1):
    def ex(s): import revolver as RV; g=RV.revolver(0); g.matrix_world=Tr((.05,-.22,TT+.085))@Rz(90)@Matrix.Scale(1.2,4)
    return attable(mf,sf,bill=0,toast=0,ml=ml or ((.05,-.2,.85) if mf!='talk' else None),sl=None,extra=ex,x_=tk)
def bothlook(up=0):
    """he and Melikoi, and the page between them"""
    def f(s):
        NW.room30(win=0); z=(.0,-.45,1.12); S_(s,(-.36,.10),12 if not up else 34,z if not up else (.4,.05,1.5),'calm',R=H((.02,.40,-.06),(.2,.5,1),(0,-1,0),50),L=H((.14,.40,-.06),(.2,.5,1),(0,-1,0),50) if 0 else REST); X_(s,(.36,.10),-12 if not up else -34,z if not up else (-.4,.05,1.5),'calm',L=H((.02,.40,-.06),(.2,.5,1),(0,-1,0),50),R=REST)
        a=s.A['s'].grip('Right',0).translation; b=s.A['x'].grip('Left',0).translation; c=(a+b)/2; NW.smallpaper(Tr(c+V((0,-.05,-.10)))@Rx(-16),.72,back=1)
    return f
def mothers(s): NW.room30(win=0); msit(s,'calm',(-1.2,-1.2,1.5),x=.42,y=.5); W_(s,(-.40,.55),-8,(-1.0,-1.5,1.5))
def lends(mf='talk',sf='calm'):
    return attable(mf,sf,bill=0,toast=0,sR=H((.06,.38,-.06),(0,.5,1),(0,-1,0),50),extra=lambda s:NW.smallpaper(Tr(s.A['s'].grip('Right',0).translation+V((.03,-.05,.0)))@Rz(20)@Rx(-8),.46))
def suspect(sf='talk',xf='calm'):
    def f(s): FY.corridor(1); X_(s,(.10,1.02),-14,(-.5,-.2,1.5),xf,R=CLASP['R'],L=CLASP['L']); S_(s,(-.60,-.15),150,(.1,1.,1.5),sf); g=s.A['s'].grip('Right',0).translation; NW.smallpaper(Tr(g+V((-.02,-.03,-.16)))@Rz(150),.40,back=1)
    return f
def home30(wf='talk',sf='calm',near=0):
    def f(s): FM.brine(3.0); W_(s,(-.52,-1.3),16,(.4,-3,1.5) if not near else (.5,-1.4,1.45),wf); S_(s,(.45,-1.35),-8,(0,-5,1.4),sf,R=H((.06,.34,-.16),(0,.5,1),(0,-1,0),50)); g=s.A['s'].grip('Right',0).translation; NW.smallpaper(Tr(g+V((.03,-.05,-.02)))@Rx(-10),.46,back=1)
    return f
def allnight(s):
    home24(1,lid=0)(s); couchsit(s,'s','shrimp',.05,'calm',(.0,-1.2,.95),R=H((.10,.42,-.10),(0,.5,1),(0,-1,0),50),L=H((.10,.42,-.10),(0,.5,1),(0,-1,0),50),at=HC); bigshoes(s); c=mid(s,'s'); NW.smallpaper(Tr(c+V((0,-.05,.02)))@Rx(-14),.62,back=1)
def frontpage(s): cube((0,3.6,1.6),(8,.1,6),'PkS','phb',bevel=0); LO.flat(-6,-.5,6,3.6,.0,'PkPaper','phf'); RB(s,(-.02,.45),-4,(0,-5,1.58),'stern',R=H((.34,.30,.10),(-.1,.2,1),(-1,0,0),60),L=HIP); s.shoot('r'); NW.sheet30('WHO IS HE?',None,hole=(-1.36,1.36,-.62,2.46),size=.40,small=(.34,1.44))
# ------------------------------------------------------------------ the cover
def cover(s): NW.room30(win=0,pics=0); MO(s,(.0,.35),0,(0,-5,1.45),'calm',R=H((.16,.36,-.12),(-.2,.3,1),(0,-1,0),50),L=HIP); g=s.A['m'].grip('Right',0).translation; NW.toygun(Tr(g+V((-.02,-.05,.07)))@Ry(8),1.25,0); S_(s,(-.66,1.0),8,(0,-5,1.5),'stern',**FOLD); X_(s,(.62,1.0),-8,(0,-5,1.5),'calm',**FOLD)
