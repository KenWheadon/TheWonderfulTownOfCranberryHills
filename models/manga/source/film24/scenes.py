"""scenes.py : what stands where in FAMILY STYLE. s Shrimp Detective, x Melikoi, w Salandra, and the people in the photographs.
Melikoi is on the left and he is on the right. At home Salandra is on the left."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes23b import *
import family24 as FY,scenes18 as Q18,scenes19b as S19
from family24 import CO,BY
def X_(s,at,yaw,look=None,face='calm',**k): return who(s,'x','mel',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
# ------------------------------------------------------------------ the door
def atdoor(s): FY.corridor(0); S_(s,(.30,-1.35),172,(0,1,1.55),'calm')
def opened(sf='calm',xf='talk',sl=None):
    def f(s): FY.corridor(1); X_(s,(-.12,1.02),22,(.55,-.3,1.5),xf,R=CLASP['R'],L=CLASP['L']); S_(s,(.62,-.15),-148,sl or (-.1,1.0,1.5),sf)
    return f
# ------------------------------------------------------------------ on the couch
LAPH=H((.14,.30,-.34),(-.1,1,-.3),(0,0,-1),10)
def couchsit(s,k,who_,x,face='calm',look=None,R=None,L=None,at=CO,**q): M=Tr((*at,0)); return s.sit(k,who_,M,x,y=.02,z=.64,feet=((.12,-.52,0),(.12,-.52,0)),look=look or (x,-5,1.2),face=E(face),R=R or LAPH,L=L or LAPH,**q)
def inside(s):
    """it looks like his own, but there is more of him in it"""
    FY.lair(); X_(s,(-1.35,-.45),30,(.3,-1.,1.5),'half',R=H((.34,.26,.0),(.7,.7,.2),(0,0,1),6),L=REST); S_(s,(.95,-1.7),170,(0,2.7,2.0),'calm')
def sitdown(s): FY.lair(); X_(s,(-1.30,-.25),50,(.4,-.3,1.5),'talk',R=H((.10,.48,-.06),(.1,1,-.1),(0,0,1),8),L=REST); S_(s,(.62,-.35),-55,(-1.2,-.2,1.5),'calm')
def two_(xf='calm',sf='calm',xl=None,sl=None,**k):
    """both on the couch"""
    def f(s):
        FY.lair(**k.get('room',{})); couchsit(s,'x','mel',-.40,xf,xl,k.get('xR'),k.get('xL')); couchsit(s,'s','shrimp',.40,sf,sl,k.get('sR'),k.get('sL')); k.get('extra') and k['extra'](s)
    return f
AT_S=(.45,-.1,1.25); AT_X=(-.45,-.1,1.25)
UPO=H((.34,.44,.16),(.2,.5,1),(0,-1,0),50)
UPR=H((.06,.38,.06),(-.1,.4,1),(0,-1,0),50)
def showstrip(s): g=s.A['s'].grip('Right',0).translation; FM.strip(Tr(g+V((.0,-.06,.0)))@Rz(-6),.10)
def stripclose(s): cube((0,2.2,2.2),(30,.1,30),'PkG','dwood',bevel=0); FM.form(Matrix(),.80,4,s,flame=.0,low=.07); s.fires=[]; s.PT.update(c=(0,0,.35),s=(3.,-.1,-3.))
BKH=dict(R=H((.20,.34,-.22),(.1,1,.2),(0,0,1),20),L=H((.20,.34,-.22),(.1,1,.2),(0,0,1),20))
def withalbum(s): c=mid(s,'x'); FY.album(Tr(c+V((0,-.03,.10)))@Rx(-58),1.)
def holdwallet(s): g=s.A['s'].grip('Right',0).translation; FY.wallet(g+V((0,-.06,.02))); s.PT['c']=(g.x,g.y-.06,.7)
# ------------------------------------------------------------------ the photographs. off: where the one who talks is, outside the picture
def off(s,x=None,y=None): x and s.PT.__setitem__('x',x); y and s.PT.__setitem__('s',y)
def studio(mt='PkS'): LO.flat(-9,-9,9,3,0,'PkPaper','sfl'); cube((0,3,3),(18,.1,8),mt,'sbk',bevel=0)
def P_(s,k,w,at,yaw=0,face='calm',look=None,**q): return who(s,k,w,at,yaw,look=look or (at[0]*.6,-6,1.5),face=face,**{**dict(R=REST,L=REST,tail=False),**q})
def ph_mom(s): studio('PkG'); P_(s,'a','mom',(.20,.1),-6,'half',R=H((.05,.24,-.16),(-.5,.3,-.2),(-1,0,0),20),L=H((.26,.22,-.10),(.1,.6,-.5),(0,0,-1),12)); P_(s,'k','kid',(-.42,-.05),10,'calm',look=(-.3,-6,1.1)); off(s,(-2.2,-.6,-.4))
def ph_uncle(s): studio(); P_(s,'a','uncle',(0,0),4,dict(smile=.3),R=HIP,L=REST); off(s,(-2.2,-.3,.3))
def ph_aunts(s): studio('PkG'); P_(s,'a','aunt1',(-.34,0),8); P_(s,'b','aunt2',(.36,.05),-8); off(s,(-2.4,-.3,.4))
def ph_lake(s):
    LO.flat(-60,-20,60,4,0,'HsPath','shore'); LO.flat(-60,4,60,60,.01,'PkS','lake'); [LO.flat(x,y,x+w,y+.10,.02,'PkPaper','wave') for x,y,w in((-4,7,2),(1,9,3),(-2,12,4),(3,6,1.5),(-7,10,3),(5,13,4))]; base=[HO.tree((x,42.),2.6) for x in(-17,-11,10,16)]
    for i,x in enumerate((-.72,.10,.85)): P_(s,'abk'[i],'cousin%d'%(i+1),(x,.12*(i%2)),-6*x,R=CHEER if i==1 else REST,L=REST)
    off(s,(-3.,-.4,.3))
def ph_gran(s):
    """the picture ends below her head"""
    studio('PkG'); P_(s,'a','gran',(.25,.14),-4,z=.30,R=H((.05,.26,-.10),(-.5,.3,-.2),(-1,0,0),20),L=H((.05,.26,-.12),(-.5,.3,-.2),(-1,0,0),20)); who(s,'y','shrimp',(-.20,-.05),8,z=-.30,look=(-.2,-6,1.1),face='calm',tail=False,R=REST,L=REST); off(s,None,(2.2,.0,1.45)); FY.base.lathe([(.36,.0),(.33,.45),(.25,.95),(.17,1.24)],FY.m('PkK'),48,'skirt').location=(.25,.14,0)
def ph_wife(s): studio(); W_(s,(-.34,0),10,(-.2,-6,1.45),'half'); who(s,'y','shrimp',(.36,0),-10,look=(.2,-6,1.45),face='calm',tail=False,R=REST,L=REST); off(s,(-2.4,-.4,.0),(2.6,-.4,.0))
def ph_dadm(s):
    """Melikoi aged seven, beside a big chair with nobody in it"""
    studio('PkG'); M=Tr((.34,.15,0)); g=FY.root('dadc',M); [cube(p,z,'PkK','dch',g,bevel=.05) for p,z in(((0,0,.30),(.80,.72,.26)),((0,.32,.72),(.80,.20,.90)),((-.40,-.02,.42),(.16,.74,.50)),((.40,-.02,.42),(.16,.74,.50)))]; cube((0,-.06,.48),(.60,.60,.12),'PkS','dcu',g,bevel=.04); P_(s,'k','kid',(-.48,-.05),6,'calm',look=(-.3,-6,1.1)); off(s,(-2.4,-.4,1.45),(2.6,-.4,.6))
def ph_dads(s):
    """he sits at the low end of a seesaw. There is nobody at the high end"""
    LO.flat(-60,-30,60,60,0,'HsGrass','lawn'); [HO.tree((x,24.),1.9) for x in(-9,-4.5,8)]; FY.seesaw(13); M=Tr((1.22,0,0))@Rz(-90); s.sit('y','shrimp',M,0.,y=0,z=.34,feet=((.24,-.34,0),(.24,-.34,0)),look=(-3,-2.2,1.3),face=E('calm'),R=H((.06,.36,-.22),(0,1,0),(0,0,-1),50),L=H((.06,.36,-.22),(0,1,0),(0,0,-1),50)); off(s,(-2.6,-.4,.2),(3.2,-.4,1.95))
# ------------------------------------------------------------------ one case
def onecase(s): FY.board(); X_(s,(-.55,.95),176,(-.4,2.7,2.1)); S_(s,(.55,.95),184,(.4,2.7,2.1))
def atboard(xf='calm',sf='calm',xl=None,sl=None,**k):
    def f(s): FY.board(); X_(s,(-.50,1.1),k.get('xy',50),xl or (.5,.9,1.5),xf); S_(s,(.50,1.1),k.get('sy',-50),sl or (-.5,.9,1.5),sf,**k.get('sk',{}))
    return f
def boardsmall(s): FY.board(); X_(s,(-.45,-.6),178,(-.1,2.7,2.3)); S_(s,(.45,-.6),182,(.1,2.7,2.3))
# ------------------------------------------------------------------ what they have in common
TC=(.0,-.15); TH=.74
def cups(gun=0): FY.walls(1,0); FY.table(TC,TH,1.5,.7)
CUP=(.42,-.15,TH)
def looks(hot=0):
    def f(s):
        cups(); FY.cup(Tr(CUP),1.7); c=V(CUP)+V((0,0,.10)); X_(s,(-.95,.10),80,tuple(c),'stern' if hot else 'talk',lean=(8,0)); s.PT['cup']=tuple(c)
        if hot:
            import mel; a=s.A['x']; E_=mel.eyes(a,0); b=mel.Beams(lambda t:[[tuple(e),tuple(c)] for e in E_],0.,2.,speed=30.,light=20); b.tick(1.); s.PT['hit']=tuple(c)
    return f
def cupshot(s): cups(); q=(-.42,-.15,TH); FY.cup(Tr(q),1.7); c=V(q)+V((.03,-.02,.09)); S_(s,(1.18,.10),-82,tuple(c),'yell',R=s.aim(tuple(c),.52)); s.shoot('s'); s.PT['hit']=tuple(c)
def halfcup(d=1):
    """half of it is still a cup"""
    def f(s):
        import melt; cube((0,2.,1),(20,.1,10),'PkS','farwall',bevel=0); LO.flat(-9,-9,9,1.9,0,'PkWood','ttop'); g=FY.cup(Matrix(),3.,1); bpy.context.view_layer.update(); O=list(g.children_recursive)
        for o in O: o.modifiers.clear()
        s.half=lambda R:melt.melt(R,O,lambda p:-d*(p[...,0]+.0)-(p[...,2]-.15)*.35+.03*melt.wave(p,1.),(-d*.11,-.05,.17),(-d,-.3,.3),n=110,fly=30,fl=(.15,.40),rad=.0085,floor=.0,fringe=18,step=.02); s.PT['c']=(0,0,.15)
    return f
def taste(who_,face):
    """a fork each"""
    EAT=H((.03,.27,.13),(-.3,-.5,.9),(0,0,-1),50)
    def ex(s):
        for k in who_: g=s.A[k].grip('Right',0).translation; mo=V(s.A[k].mouth(0)); t=mo+V((0,-.055,-.01)); FY.fork(tuple(t),t-g,1.15); PK.drape(tuple(t+V((-.02,0,.004))),tuple(t),tuple(t+V((.0,-.01,-.13))),9,.006,.02,arc=.02)
    return two_(face if 'x' in who_ else 'calm',face if 's' in who_ else 'calm',None,None,xR=EAT if 'x' in who_ else None,sR=EAT if 's' in who_ else None,extra=ex)
# ------------------------------------------------------------------ the couch
def leaving(s): FY.lair(tag=1); couchsit(s,'x','mel',-.40,'calm',(.6,-.5,1.4)); S_(s,(1.62,.30),-82,(.98,.5,.60),'squint',lean=(14,0))
def tagclose(s): F.hall() if 0 else None; LO.flat(-9,-9,9,9,0,'HsFloor','fl'); F.oldcouch(Tr((0,0,0))@Matrix.Scale(1,4)); FY.pricetag((.60,-.62,.62),'AS IS $15',1.25); s.PT['c']=(.60,-.62,.47)
def thats(what):
    def f(s):
        FY.lair(tag=0); at,l=dict(lamp=((-2.05,.85),(FY.LAMP[0],FY.LAMP[1],1.15)),rug=((.75,-.55),(-.1,-.5,.0)),jar=((1.22,.90),(FY.JAR[0],FY.JAR[1],.95)))[what]; d=V((l[0]-at[0],l[1]-at[1])); yaw=math.degrees(math.atan2(d.x,-d.y)); S_(s,at,yaw if what!='rug' else -40,l,'squint',R=s.aim(l,.5) if 0 else H((.10,.50,(-.05 if what!='rug' else -.30)),(0,1,(.0 if what!='rug' else -.6)),(0,0,-1),50,point=1),lean=(6,0))
        s.PT['c']=l
    return f
def offer24(xf='half',sf='calm',**k):
    def f(s): FY.lair(tag=1); X_(s,(-.55,-.45),58,(.5,-.5,1.5),xf,**k); S_(s,(.60,-.50),-58,(-.5,-.45,1.5),sf)
    return f
def moving(s):
    """the same walk as the two robbers on the first page of this volume, the other way"""
    F.front(); y=-1.9; F.oldcouch(Tr((.15,y,.80))); X_(s,(-1.18,y),88,(3,y,1.45),'calm',**CARRY); S_(s,(1.48,y),88,(5,y,1.45),'calm',**CARRY); Q18.lamp_(Tr((-.35,y,1.95))@Ry(6)); M=Tr((.45,y-.05,1.50)); rods([((-.10,y-.55,1.46),(-.10,y+.55,1.46),.13)],'HsRugA','roll',24); rods([((-.10,y-.555,1.46),(-.10,y-.56,1.46),q) for q in(.11,)],'HsRugB','roll',24); A.jar(Tr((.55,y-.02,1.36))@Matrix.Scale(1.15,4))
# ------------------------------------------------------------------ home
HC=(-.25,.95)
def home24(night=0,lid=0,jar=1,**k): 
    def f(s):
        F.emptyroom(s,night); F.oldcouch(Tr((*HC,0))); Q18.lamp_(Tr((HC[0]-1.28,HC[1]+.25,.70))); cube((HC[0]-1.28,HC[1]+.25,.02),(.30,.30,.04),'PkS','lft'); F.nightstand(Tr((HC[0]+1.40,HC[1]+.15,0))); jar and A.jar(Tr((HC[0]+1.40,HC[1]+.12,.54))@Matrix.Scale(1.2,4),lid=lid,gun=k.get('gun',0))
    return f
def allback(s): home24()(s); W_(s,(-.95,-1.35),168,(HC[0],HC[1],.6)); S_(s,(.75,-1.30),190,(HC[0],HC[1],.6))
def neverliked(s): home24()(s); W_(s,(-.55,-.55),40,(-.2,.6,.6),'talk'); S_(s,(.62,-.50),-50,(-.5,-.5,1.5),'calm')
def onhome(wf='calm',sf='calm',wl=None,sl=None,night=0):
    def f(s): home24(night)(s); S19.seated(s,Tr((*HC,0)),sf,wf,sl or (.1,-4,1.1),wl or (-.5,-4,1.1),.40)
    return f
NX=HC[0]+1.40; NY=HC[1]+.12
def putback(s):
    """he puts it back where it lives"""
    home24(1,gun=A.STICK)(s); S_(s,(NX-.55,NY-.42),118,(NX,NY,.95),'calm',lean=(14,0),R=W((NX-.05,NY-.10,1.10),(.3,.3,-1),(0,0,-1),40),L=REST); s.PT['c']=(NX,NY,.95)
def tagbig(back=0):
    def f(s): cube((0,1.2,0),(9,.1,9),'PkG','dk',bevel=0); FY.guntag(Ry(-5),back); rods([((.40,-.02,.0),(1.3,.05,.34),.008),((.40,-.02,.0),(1.3,.05,.30),.008)],'PkK','gts',6); s.PT['c']=(0,0,0)
    return f
TAGH=H((.10,.40,.04),(-.1,.5,1),(0,-1,0),50)
def asks(wf='talk',sf='calm',wl=None,sl=None):
    def f(s):
        home24(1)(s); W_(s,(-.50,-.45),55,wl or (.5,-.5,1.45),wf); S_(s,(.52,-.45),-30,sl or (.35,-1.0,1.25),sf,R=TAGH); g=s.A['s'].grip('Right',0).translation; FY.guntag(Tr(g+V((-.02,-.05,.05)))@Rz(-20)@Matrix.Scale(.24,4))
    return f
def memory(s): FY.lawn(s); S_(s,(1.22,-.45),196,(.2,1.2,1.0),'calm')
# ------------------------------------------------------------------ the cover
def cover(s):
    """a family portrait"""
    F.oldcouch(Tr((0,.25,0))); pl=H((.10,.34,-.18),(-.3,1,.1),(0,0,1),14); couchsit(s,'x','mel',-.40,'stern',(-.2,-8,1.35),at=(0,.25),R=pl,L=pl); couchsit(s,'s','shrimp',.40,'stern',(.2,-8,1.35),at=(0,.25),R=pl,L=pl)
    for k in 'xs': c=mid(s,k); base_=c+V((0,-.06,.05)); rods([(tuple(base_),tuple(base_+V((0,0,.02))),.17)],'PkPaper','pl',40); PK.pile((base_.x,base_.y),.13,.11,150,.0085,3,floor=base_.z+.02)
