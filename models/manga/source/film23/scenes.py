"""scenes.py : what stands where in A FORM OF SHRIMP. s Shrimp Detective, f Mr. Finley, w Salandra, n Nana Suplex, t the man in the taco shoes, x Melikoi.
In the office Mr. Finley sits behind the desk and faces us. Shrimp Detective sits at the left end of it, and when he questions himself also at the right end. At home and on the telephone Salandra is on the left and he is on the right."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes22b import *
import form23 as FM
from form23 import DZ
# ------------------------------------------------------------------ on the way in
def firm(s):
    T.street((0,0),lid=0,hole_=0,signs=(),dash=1,houses=0); T.office(-3.4,3.4,10.5); Y=T.FACE
    for a,b,h,k,i in((-14.5,-9.1,9.2,1,1),(-9.0,-3.5,8.2,0,2),(3.5,9.0,8.8,1,3),(9.1,14.5,10.,0,4)): T.house(a,b,h,k,'h%d_'%i,i,'')
    s.fires=[((1.3,Y-1.0,11.1),1.0,(.5,0,1.1),9,2),((-.6,Y-1.0,10.9),.5,(.3,0,1.),5,4),((2.9,Y-1.0,10.9),.4,(.3,0,1.),5,6)]; S_(s,(-.5,-1.9),178,(.8,5,7.6),'squint')
# ------------------------------------------------------------------ the office
FP=(.30,.62)
def FIN3(s,pose='drive',at=FP,yaw=0,size=.42,wind=(0,0,1.1),seed=1,z=.30,k=1.28,n=9):
    M=Tr((*at,z))@Rz(yaw)@Matrix.Scale(k,4); a=T.guest('fin',pose,M); s.A['f']=a; a.d['yaw']=yaw+dict(glance=55,glancer=-55,left=24,right=-24).get(pose,0)*.8; lip=T.w_(a,'lip'); hd=T.w_(a,'head'); s.PT.update(head=tuple(hd),lip=tuple(lip)); T.cig(lip,M.to_3x3()@V(a.meta['lipd']),k=1.7*k); s.fires=getattr(s,'fires',[])+[(hd+V((0,0,.02)),size*k,wind,n,seed)]; FM.seat(Tr((at[0],at[1]+.25,0))@Rz(180)) if 0 else None; return a
def onform(s,top=4.4,at=(-.45,-.16),yaw=0,k=.135,seed=1): M=Tr((at[0],at[1]-.28,DZ+.006))@Rz(yaw)@Rx(-90)@Matrix.Scale(k,4); FM.form(M,top,seed,s,flame=.55,nf=3); s.PT['fm']=(at[0],at[1],DZ+.02)
SL=(-1.72,-.02); SR_=(1.72,-.02)
def seated(s,side=-1,face='calm',look=None,R=None,L=None,spine=6,who_='shrimp',head=(0,0,0)):
    """at the left end of the desk (-1) or at the right end (1)"""
    x,y=SL if side<0 else SR_; M=Tr((x,y,0))@Rz(90 if side<0 else -90); FM.seat(M@Rz(0)); s.sit('s',who_,M,0.,y=.06,z=.56,feet=((.13,-.34,0),(.13,-.34,0)),look=look or (FP[0],FP[1],1.5),face=E(face),R=R or H((.12,.34,-.10),(-.1,1,-.1),(0,0,-1),14),L=L or H((.16,.34,-.10),(-.1,1,-.1),(0,0,-1),14),spine=spine,head=head)
def talk23(pose='talk',sf='calm',side=-1,top=4.4,sl=None,t=(4,20),form=1,lamp=0,extra=None,sk={},fy=0,ash=0):
    def f(s):
        FM.office(t); FIN3(s,pose,yaw=fy); form and onform(s,top); seated(s,side,sf,sl,**sk)
        if ash: FM.ashes((-.45,-.10,DZ),.20,4)
        if lamp:
            x=.55 if side<0 else -.95; h,d=FM.lampbent((x,-.20,DZ),(SL[0] if side<0 else SR_[0],0,1.45),1.15); s.PT['lamp']=tuple(h)
        if extra: extra(s)
    return f
def firstlook(s):
    """everything he ever had on paper is a heap of ash"""
    FM.office((4,10)); FIN3(s,'talk'); FM.ashes((-.75,-.05,DZ),.30,2); FM.ashes((1.05,-.05,DZ),.20,6); FM.ashes((-2.3,1.9,0),.55,7); S_(s,(-1.75,-.55),62,(.2,.6,1.45),'calm')
def heap(s): FM.office((4,10)); FM.ashes((-.55,-.05,DZ),.34,2); S_(s,(-1.35,-.25),70,(-.55,-.05,DZ),'squint',lean=(14,0))
def formup(top=4.4,near=None,pen=None,seed=1,fl=.34,by=None,nf=6):
    """the form lies on the desk, and we look straight down at it. near: the box we look at"""
    def f(s):
        cube((0,2.2,2.2),(30,.1,30),'PkWood','dwood',bevel=0); FM.form(Matrix(),top,seed,s,flame=fl,nf=nf); s.PT['c']=(0,0,2.2 if not near else FM.boxz(near)+.25); s.PT['f']=(1.3,-.1,7.); s.PT['s']=(-3.2,-.1,1.)
        if pen is not None: z=FM.boxz(near)+.13; FM.pencil((pen,-.06,z),(pen+.62,-.5,z+.85),.05)
    return f
def lit(s):
    """he turns the lamp round"""
    FM.office((4,30)); FIN3(s,'left',at=(.95,.62)); onform(s,3.0,at=(.15,-.16)); seated(s,-1,'stern',look=(-.5,-.35,1.3),R=W((-.86,-.20,1.28),(1,-.2,0),(0,0,-1),40),L=H((.16,.34,-.10),(-.1,1,-.1),(0,0,-1),14)); h,d=FM.lampbent((-.55,-.22,DZ),(SL[0],0,1.45),1.35)
EAR=H((.155,.14,.34),(-.1,.25,1),(1,.1,0),50)
def hold_phone(s,k,S='Right',d=(0,0,0),tilt=12):
    """the receiver against the side of the head"""
    a=s.A[k]; g=a.grip(S,0).translation; y=math.radians(a.d['yaw']); FM.receiver(Tr(g+V(d))@Rz(a.d['yaw'])@Rx(-tilt)@Matrix.Scale(1.25,4)); return g+V(d)
def calling(sf='talk',top=2.1,look=(2.2,-.9,1.35)): 
    def f(s): FM.office((4,38)); FIN3(s,'glancer'); onform(s,top,at=(-.10,-.16)); seated(s,-1,sf,look=look,L=EAR); FM.phone((-.95,.15,DZ),60); g=hold_phone(s,'s','Left'); FM.cord((-.95,.15,DZ+.08),tuple(g+V((0,0,-.10))),.18)
    return f
def herphone(wf='talk',look=(1.,-3,1.3),far=0):
    """at home, on the bare floor"""
    def f(s):
        F.emptyroom(s,rug=0); M=Tr((-.35,.15,0))@Rz(10); s.sit('w','salandra',M,0.,y=.05,z=.13,pelvis=(-14,0,0),spine=14,feet=((.06,-.84,.05),(.06,-.84,.05)),knee=.0,look=look,face=E(wf),R=H((.06,.20,-.40),(-.5,.5,-.6),(0,0,-1),20),L=EAR); ball((0,-.38,.10),(.42,.84,.26),'PkR','lap',PK.root('lapr',M)); FM.phone((.42,-.25,0),-15); g=hold_phone(s,'w','Left'); FM.cord((.42,-.20,.08),tuple(g+V((0,0,-.10))),.10)
    return f
# ------------------------------------------------------------------ five o'clock
def ablaze(s):
    FM.office((4,58)); FIN3(s,'shout',size=.55); onform(s,1.2,at=(-.45,-.16)); seated(s,-1,'shock',look=(-.5,-.2,1.4),R=H((.30,.30,.25),(.3,.4,1),(0,1,.1),8),L=H((.30,.30,.25),(.3,.4,1),(0,1,.1),8)); r=random.Random(3); s.fires+=[(V((-1.1+.24*i,-.25+.1*(i%3),DZ+.08+.03*(i%2))),.22+.16*((i*7)%5)/4,(.1,0,1.2),9 if i%3==1 else 5,20+i) for i in range(9)]
HATK=1.45
def smash(s):
    """his hat, on top of it"""
    FM.office((4,59)); FIN3(s,'down'); seated(s,-1,'yell',look=(-.6,-.1,.9),R=W((-.86,-.24,DZ+.20),(1,.1,-.3),(0,0,-1),10),L=W((-.80,.22,DZ+.20),(1,-.1,-.3),(0,0,-1),10),spine=22,who_='bare'); A.hat(Tr((-.52,-.03,DZ+.02)),1.3); GR.smoke([(-.25,-.2,DZ+.12,.06),(-.85,-.34,DZ+.10,.05),(-.10,.05,DZ+.20,.07)],3); s.PT['c']=(-.52,-.03,DZ+.1)
def lifted(s):
    """ash, and something that is not ash"""
    FM.office((5,0)); FIN3(s,'down'); seated(s,-1,'wide',look=(-.55,-.1,DZ),R=W((-.92,-.10,1.28),(1,.1,.2),(0,0,-1),40),who_='bare'); A.hat(Tr((-.72,-.10,1.28))@Ry(-24),1.3); FM.ashes((-.42,-.10,DZ),.26,4); FM.strip(Tr((-.42,-.34,DZ+.14))@Rx(-58),.17); GR.smoke([(-.40,.1,DZ+.34,.06),(-.28,.15,DZ+.55,.09)],3); s.PT['c']=(-.42,-.2,DZ+.15)
def onestrip(s):
    cube((0,2.2,2.2),(30,.1,30),'PkWood','dwood',bevel=0); r=random.Random(5); n=60; P=[(2.15*(1+.10*math.sin(3*a)+.06*math.sin(9*a)+r.uniform(-.03,.03))*math.cos(a),.12,.34+2.1*(1+.10*math.sin(4*a+1)+.06*math.sin(11*a)+r.uniform(-.03,.03))*math.sin(a)) for a in np.linspace(0,2*pi,n+1)[:-1]]; PK.base.mesh('ashbig',P,[tuple(range(n))],PK.m('PkG'),False)
    for i in range(70): a=r.uniform(0,2*pi); w=r.uniform(.3,2.5); k=r.uniform(.03,.10); x,z=w*math.cos(a),.34+w*math.sin(a); PK.base.mesh('ashk',[(x+k*r.uniform(.5,1.2)*math.cos(b),.08,z+k*r.uniform(.5,1.2)*math.sin(b)) for b in np.linspace(0,2*pi,8)[:-1]],[tuple(range(7))],PK.m('PkK'),False)
    FM.form(Matrix(),.80,4,s,flame=.0,low=.07); s.fires=[]; s.PT['c']=(0,0,.35)
def after(pose='talk',sf='calm',sl=None,**k): return talk23(pose,sf,form=0,t=(5,4),sl=sl,ash=1,**k)
def keeps(s):
    after('talk','stern',sl=(.2,.5,1.5),sk=dict(R=H((.10,.34,.20),(.1,.4,1),(0,-1,0),50)))(s); g=s.A['s'].grip('Right',0).translation; FM.strip(Tr(g+V((.06,-.05,-.02)))@Rz(30),.10)
# ------------------------------------------------------------------ outside, and at home
def asked(who_,sf='calm',of='talk',sl=None):
    def f(s): street21(); who(s,'n',who_,(-.55,-3.35),62,look=(.5,-3.2,1.5),face=of,R=REST,L=REST); S_(s,(.52,-3.1),-62,sl or (-.5,-3.4,1.2),sf,R=H((.10,.36,.02),(0,.6,.8),(-1,0,0),30),L=REST); g=s.A['s'].grip('Right',0).translation; FM.strip(Tr(g+V((-.05,-.04,.0)))@Rz(-30),.10)
    return f
def home23(sf='calm',wf='talk',have='strip',sl=None,wl=None):
    """both on the bare floor"""
    def f(s):
        F.emptyroom(s,rug=0,night=1)
        for k,n,x,yw in(('w','salandra',-.62,24),('s','shrimp',.62,-24)):
            M=Tr((x,.05,0))@Rz(yw); lady=k=='w'; kw=dict(R=H((.06,.20,-.40),(-.5,.5,-.6),(0,0,-1),20),L=H((.06,.20,-.40),(-.5,.5,-.6),(0,0,-1),20)) if lady else dict(R=H((.02,.40,-.10),(-.3,.8,.5),(0,-1,0),40),L=H((.16,.26,-.34),(-.3,.9,0),(0,0,-1),20))
            s.sit(k,n,M,0.,y=.05,z=.13,pelvis=(-10,0,0),spine=14,feet=((.06,-.84,.05),(.06,-.84,.05)) if lady else ((.13,-.52,.03),(.13,-.52,.03)),knee=.0 if lady else .5,look=(wl or (.5,-.3,1.0)) if lady else (sl or (-.5,-.2,1.0)),face=E(wf if lady else sf),**kw)
            if lady: ball((0,-.38,.10),(.42,.84,.26),'PkR','lap',PK.root('lapr',M))
        g=s.A['s'].grip('Right',0).translation
        if have=='strip': FM.strip(Tr(g+V((-.05,-.05,-.01)))@Rz(-10)@Rx(-12),.11)
        if have=='card': FM.callcard(Tr(g+V((-.04,-.05,.03)))@Rz(-10)@Rx(-12),2.2)
        if have=='pockets':
            LO.flat(-.30,-.75,.45,-.35,.004,'PkPaper','cl') if 0 else None; import revolver as RV; [T.bullet((-.16+.11*i,-.62+.05*(i%2),.03),V((1,.3,0)),.055) for i in range(3)]; PK.pile((.22,-.60),.12,.07,70,.008,2,floor=.004); FM.callcard(Tr((-.02,-.86,.02))@Rx(-84),2.)
    return f
def cardclose(s): LO.flat(-9,-9,9,9,0,'HsFloor','fl'); [LO.flat(-9,-.9+.3*i-.004,9,-.9+.3*i+.004,.001,'PkG','bd') for i in range(8)]; cube((0,.02,0),(.26,.01,.156),'PkPaper','ccb',bevel=0) if 0 else None; FM.callcard(Tr((0,0,.05))@Rz(-4)@Rx(-82),3.); T.bullet((-.24,.10,.03),V((1,.4,0)),.075); PK.pile((.27,.12),.09,.05,50,.007,2,floor=.004); s.PT['c']=(0,0,.05)
def brinest(s):
    """somebody stands at the window, in a hat like his"""
    FM.brine(); FM.litwindow(); who(s,'x','mel',(-1.3,2.62),0,look=(.3,-2.2,1.4),face='calm',z=3.42,tail=False,R=REST,L=REST); S_(s,(.45,-.9),176,(-1.3,2.9,5.2),'calm')
# ------------------------------------------------------------------ the cover
def cover(s):
    up=(0,-3,1.5); S_(s,(0,0),0,(.1,-8,1.5),'stern',R=H((.16,.44,.12),(-.2,.3,1),(0,-1,0),50),L=H((.14,.42,.12),(-.2,.3,1),(0,-1,0),50)); c=mid(s,'s'); M=Tr(c+V((0,-.06,-.62)))@Matrix.Scale(.165,4); FM.form(M,2.9,3,s,flame=.62,nf=4)
