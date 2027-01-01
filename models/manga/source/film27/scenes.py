"""scenes.py : what stands where in MOTHER SAUCE. s Shrimp Detective, w Salandra, o his mom, y himself at seven.
Salandra is on the left, he is in the middle, his mom is on the right. On the black pages the boy is on the left. He is in his socks until page 31."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes26b import *
import mother27 as M7
from mother27 import T_ as TP,TH
S26=S_
def O_(s,at,yaw,look=None,face='calm',**k): return who(s,'o','ma',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
def Y_(s,at,yaw,look=None,face='calm',**k): return who(s,'y','boy',at,yaw,look=look or front_(at,yaw,1.1),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
def sits(s,face='calm',look=None,R=None,L=None,x=0,y=.66,k='s',name='shrimp'):
    HM.chairsit(s,k,name,(x,y),0,look=look or (x,-5,1.2),face=E(face),R=R or W((x-.24,.14,TH+.05),(.2,-1,0),(0,0,-1),16),L=L or W((x+.24,.14,TH+.05),(-.2,-1,0),(0,0,-1),16)); k=='s' and socks(s,'s')
FOLD=dict(R=H((.16,.26,.02),(-1,.2,.1),(0,1,0),24),L=H((.16,.28,-.04),(-1,.2,.1),(0,1,0),24))
HIPS=dict(R=HIP,L=HIP)
def gunontable(x=.0,y=-.20,tag=1,k=1.): import revolver as RV; g=RV.revolver(0); g.matrix_world=Tr((x,y,TH+.085))@Rz(90)@Matrix.Scale(1.25*k,4); tag and FY.guntag(Tr((x+.30,y-.12,TH+.02))@Rz(-14)@Rx(-80)@Matrix.Scale(.24,4)); s=None
def bigshoes(s,k='s',size=1.5):
    """his father's shoes, on his own feet"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); a=s.A[k]; yaw=a.d['yaw']; I=(Rz(-yaw)); Q=[]
    for n,o in a.p.parts.items():
        if n.startswith('shoes'): e=o.evaluated_get(dg); Q+=[I@(o.matrix_world@v.co) for v in e.data.vertices]
    c=sum(q.x for q in Q)/len(Q)
    for g in([q for q in Q if q.x<c],[q for q in Q if q.x>=c]):
        x=(min(q.x for q in g)+max(q.x for q in g))/2; y=(min(q.y for q in g)+max(q.y for q in g))/2; z=min(q.z for q in g); G=PK.root('big',Rz(yaw)@Tr((x,y,z))@Matrix.Scale(size,4)); ball((0,-.05,.048),(.125,.235,.105),'PkK','bsh',G,20); ball((0,.07,.06),(.105,.16,.13),'PkK','bsh',G,20); rods([((-.05,-.03+.03*i,.105+.004*i),(.05,-.03+.03*i,.105+.004*i),.006) for i in(-1,0,1)],'PkPaper','bsl',6,G)
# ------------------------------------------------------------------ 22 Tide Street
def street27(s): M7.tide(0,6.); W_(s,(-.72,-1.2),176,(0,6,1.8)); S_(s,(.28,-1.25),182,(0,6,1.8),R=GUNUP); gunhand(s)
def knock(s): M7.tide(.35,1.5); S_(s,(-.25,.1),160,(.35,1.5,1.5),'stern',R=GUNUP); gunhand(s); W_(s,(-1.15,-.1),150,(.35,1.5,1.5))
def ajar27(s): M7.tide(0,.75,ajar=1); O_(s,(.0,.78),-4,(-.25,-3,1.5),'stern',**HIPS); [setattr(o,'hide_render',True) for o in bpy.data.objects if 'apron' in o.name]
def feet27(s): SL.grass(); cube((0,.9,1),(6,.1,2.2),'HsTrim','dw',bevel=0); M7.mat((0,.05)); S_(s,(0,.10),0,(0,-.4,.0)); s.PT['c']=(0,-.02,.10)
def shoesq(of='calm',sf='calm'):
    def f(s): M7.tide(.7,.75,ajar=1); O_(s,(.66,.58),-48,(-.5,0,.6) if of=='talk' else (-.5,0,1.5),of,**HIPS); S_(s,(-.52,-.05),58,(.6,.4,1.4),sf)
    return f
def mom27(s): M7.kitchen(); O_(s,(.10,.0),0,(-.1,-5,1.5),'calm',R=H((.20,.34,.06),(.1,.5,1),(-1,0,0),40),L=HIP); g=s.A['o'].grip('Right',0).translation; rods([(tuple(g+V((0,-.02,-.16))),tuple(g+V((.02,-.05,.26))),.014)],'PkWood','spn',8); ball(tuple(g+V((.022,-.055,.30))),(.085,.05,.12),'PkWood','spn')
# ------------------------------------------------------------------ he questions her
def ask(sf='talk',of='calm',w=1,sl=None,ol=None,R=None,wf='calm',**k):
    def f(s): M7.kitchen(); S_(s,(-.50,0),54,sl or (.6,-.1,1.5),sf,R=R or REST); O_(s,(.62,.02),-50,ol or (-.5,-.1,1.5),of,**k.get('ok',HIPS)); w and W_(s,(-1.42,.55),54,(.4,0,1.45),wf)
    return f
def marking(s):
    """black page: she draws the line"""
    O6.floor(); O6.wall(-6,-.17); O6.wall(1.25,6); cube((.7,BY+.4,1.3),(1.4,.05,2.6),'PkK','ddk',bevel=0); O6.post(1.02,n=5); Y_(s,(0,1.86),0,(.1,-4,1.2),'calm'); O_(s,(.66,1.62),-118,(0,1.9,1.1),'calm',lean=(10,0),R=W((.14,1.80,1.38),(-1,.3,0),(0,0,-1),30),L=REST)
def women(wf='talk',of='calm',wl=None,ol=None):
    def f(s): M7.kitchen(win=0); W_(s,(-.58,0),44,wl or (.5,-.1,1.5),wf); O_(s,(.60,0),-44,ol or (-.5,-.1,1.5),of,**FOLD)
    return f
def couldve(s): M7.kitchen(stove=0,win=0); W_(s,(-.60,0),44,(.5,-.1,1.5),'talk'); S_(s,(.60,0),-44,(-.5,-.1,1.45),'calm')
def lampat27(x=-.52,to=(0,.6,1.35)): return FM.lampbent((x,-.12,TH),to,1.0)
def questions(s): M7.kitchen(stove=0); M7.table27(); lampat27(.05,(.85,.2,1.5)); S_(s,(-.52,.62),40,(.8,.3,1.5),'stern',R=W((-.05,.10,1.12),(.6,-.6,.2),(0,0,-1),40)); O_(s,(1.02,.55),-44,(-.4,.3,1.5),'calm',**FOLD)
def sitdown27(s): M7.kitchen(stove=0); O_(s,(.05,0),-14,(-1,-2,1.4),'stern',R=H((.06,.42,-.10),(0,1,-.5),(0,0,-1),50,point=1),L=HIP)
def seated27(food=0,lamp=1,sf='calm',of='calm',gun=0,sl=None,ol=None,w=1,o=1,wf='calm',oR=None,big=1.,sR=None,sL=None,win=1,stove=1):
    def f(s):
        M7.kitchen(stove=stove,win=win); M7.table27(); sits(s,sf,sl,sR,sL); lamp and lampat27(); gun and gunontable()
        food and M7.dish((.12 if lamp else 0,-.12),big)
        if o: O_(s,(1.02,.48),-46,ol or (0,.5,1.3),of,**({'R':oR,'L':HIP} if oR else HIPS))
        if w: W_(s,(-1.05,.50),46,(0,.5,1.3),wf)
    return f
def lands(s): M7.kitchen(win=0); M7.table27(); sits(s,'wide',(.1,-.2,.9)); lampat27(); M7.dish((.12,-.12),1.35,1,420); O_(s,(.88,.34),-58,(.1,-.1,1.),'calm',lean=(16,0),R=W((.50,-.10,.84),(-1,-.1,0),(0,0,-1),20),L=HIP)
def under(s): M7.kitchen(); M7.table27(); sits(s,'shock',(0,-5,1.3)); lampat27(); M7.dish((.10,-.14),1.7,1,700); O_(s,(.72,1.10),-24,(0,.6,1.35),'stern',**FOLD); W_(s,(-.78,1.12),26,(0,.6,1.35),'calm')
def gunshow(s): seated27(gun=1,sf='talk',ol=(0,-.2,.8),sl=(.9,.3,1.4))(s)
def taghand(s): M7.kitchen(stove=0,win=0); O_(s,(0,0),-10,(-.05,-.5,1.05),'talk',R=H((.10,.40,-.17),(-.1,.5,1),(0,-1,0),50),L=REST); g=s.A['o'].grip('Right',0).translation; FY.guntag(Tr(g+V((-.02,-.05,.05)))@Rz(-8)@Matrix.Scale(.24,4))
# ------------------------------------------------------------------ black pages
def asremembered(s): FY.lawn(s); S_(s,(1.02,-.25),200,(.1,1.2,1.0),'calm')
def asitwas(s): FY.lawn(s); O_(s,(-.25,2.05),4,(.3,.3,1.2),'calm',**HIPS); Y_(s,(.35,.18),186,(.0,1.2,1.0))
def sells(n):
    def f(s):
        FY.lawn(s); O_(s,(.42,2.02),-16,(-.3,.5,1.1),'talk' if n==1 else 'calm',**FOLD); Y_(s,(-.55,.42),150,(.4,2.,1.5),'talk' if n!=1 else 'calm',R=H((.10,.34,.20),(0,1,.6),(0,0,1),8) if n==2 else REST)
        if n==2: g=s.A['y'].grip('Right',0).translation; GR.ten(Tr(g+V((0,.02,.04)))@Rz(150)@Rx(70),.30)
    return f
def writes(s): FY.lawn(s); O_(s,(.10,2.02),0,(.05,1.3,.95),'calm',lean=(16,0),R=W((.16,1.52,.96),(-.3,-1,-.4),(0,0,-1),40),L=W((-.12,1.50,.88),(.3,-1,-.2),(0,0,-1),20)); Y_(s,(-.85,.75),118,(.1,1.5,.9)); cube((.02,1.42,.80),(.30,.18,.006),'PkPaper','wtg',bevel=0); rods([((.14,1.47,.83),(.20,1.55,1.02),.008)],'PkR','pen',6)
def hasit(s):
    """it is his"""
    a,b=RV.revolver,FY.guntag; RV.revolver=lambda *q:PK.root('nogun'); FY.guntag=lambda *q:None; FY.lawn(s); RV.revolver,FY.guntag=a,b; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('gst')]; O_(s,(-.55,2.05),6,(.25,.2,1.2),'calm',**HIPS); Y_(s,(.10,.10),-8,(.05,-4,1.3),'smile',R=H((.14,.36,.06),(0,.25,1),(-1,0,0),60)); s.shoot('y'); g=s.A['y'].grip('Right',0).translation; FY.guntag(Tr(g+V((.03,-.10,-.14)))@Ry(70)@Matrix.Scale(.30,4))
def tagbig27(s): cube((0,.6,0),(9,.1,9),'PkG','dk',bevel=0); FY.guntag(Ry(-5)@Matrix.Scale(1.9,4)); s.PT['c']=(0,0,0)
def crayon27(s): crayon(s)
# ------------------------------------------------------------------ it was your father's
def paid(sf='talk',of='calm',**k): return seated27(food=0,lamp=0,gun=1,sf=sf,of=of,w=0,ol=(0,.4,1.35),sl=(.9,.2,1.4),**k)
def window27(s): M7.kitchen(stove=1); O_(s,(1.20,1.32),182,(1.35,3,1.9),'calm',**REST2); sits(s,'calm',(1.0,1.2,1.4),x=-.30); M7.table27(); gunontable(-.30)
REST2=dict(R=REST,L=REST)
def gunalone(s): M7.table27(4,3); gunontable(0,-.1,1,1.); s.PT['c']=(.10,-.12,TH+.02); cube((0,3,1),(12,.1,6),'HsTrim','bk',bevel=0)
# ------------------------------------------------------------------ the album
def albumin(s): seated27(lamp=0,sf='calm',of='calm',ol=(0,-.2,.8),sl=(0,-.2,.8),w=1,oR=W((.52,-.06,.86),(-1,0,0),(0,0,-1),12),stove=0)(s); FY.album(Tr((.0,-.14,TH+.03))@Rx(-82),1.35,(2,3,5,1))
def photo(n):
    def f(s):
        if n==0: SL.grass(); HO.picket(-6,6,2.5); HO.tree((2.2,6),1.3); Y_(s,(0,0),4,(.0,-5,1.2),'calm'); O_(s,(.62,.1),-6,(.3,-5,1.5),'calm')
        if n==1: SL.grass(); SL.pool((0,.2),1.1); HO.picket(-6,6,2.9); Y_(s,(0,.15),-4,(0,-5,1.2),'wide',R=CHEER,L=CHEER); SL.splash_((0,.1,.2),30,4)
        if n==2: SL.dayhouse(); SL.grass(); HO.tree((-7.2,10.),1.5); Y_(s,(-.05,.3),6,(.2,-5,1.2),'calm',R=HIP)
        if n==3: SL.grass(); HO.picket(-6,6,2.5); HO.tree((-2.2,6),1.3); Y_(s,(-.35,0),4,(.2,-5,1.2),'calm'); M7.feeler([(1.10-.62*t,-.55,1.52+.30*math.sin(2.2*t)-.50*t*t) for t in np.linspace(0,1,20)],.011); M7.feeler([(1.10-.30*t,-.58,1.40-.30*t*t+.1*t) for t in np.linspace(0,1,14)],.008)
    return f
def whereis(sf='talk',of='calm',wf='calm'): return seated27(lamp=0,sf=sf,of=of,wf=wf,ol=(0,.5,1.35),sl=(.9,.3,1.5))
def thephoto(s): SL.grass(); SL.dayhouse(); HO.tree((-7.2,10.),1.5); HO.tree((7.4,11.),1.3); Y_(s,(.05,1.55),-2,(0,-5,1.9),'calm',R=CHEER,L=REST); M7.shadow((-.05,-1.45),1.10,3)
# ------------------------------------------------------------------ business
def writesdown(s): seated27(lamp=0,w=0,o=0,sf='talk',sl=(.0,-.15,.85),sR=W((.06,-.10,.90),(-.2,-1,-.3),(0,0,-1),40),win=0)(s); M7.pad(Tr((.0,-.20,TH+.03))@Rx(-84)@Matrix.Scale(.26,4)); rods([((.06,-.17,.80),(.10,-.06,1.0),.008)],'PkK','pen',6)
def padbig(s): cube((0,.6,0),(9,.1,9),'PkWood','dk',bevel=0); M7.pad(Ry(-5),('NONE','OF YOURS'),.145); s.PT['c']=(0,0,0)
def box27(s): M7.kitchen(stove=0); O_(s,(.55,0),-46,(-.5,-.1,1.4),'talk',R=H((.14,.38,-.10),(-.1,1,.1),(0,0,1),14),L=H((.14,.38,-.10),(-.1,1,.1),(0,0,1),14)); c=mid(s,'o'); pair(tuple(c+V((0,-.02,.03))),-46,1.45); S_(s,(-.58,0),46,tuple(c),'calm')
def inshoes(sf='calm',feet=0):
    def f(s): M7.kitchen(stove=0,win=0); S_(s,(-.55,0),40,(-.4,-.5,.1) if not feet else (0,-3,.5),sf); bigshoes(s); O_(s,(.62,.05),-46,(-.5,0,.5),'calm',**FOLD)
    return f
def shoesclose(s): LO.flat(-9,-9,9,2,0,'PkPaper','fl'); cube((0,1.2,1),(9,.1,3),'PkS','bk',bevel=0); S_(s,(0,0),14,(0,-3,1.4)); bigshoes(s); s.PT['c']=(0,-.05,.10)
def goodbye(sf='calm',of='talk'):
    def f(s): M7.tide(.95,1.2,ajar=1); O_(s,(.92,.98),-40,(-.3,0,1.5),of,**HIPS); S_(s,(-.18,.0),56 if sf=='talk' else 50,(.9,.9,1.5),sf); bigshoes(s); W_(s,(-.95,.15),50,(.9,.9,1.5))
    return f
def hellcall(s): M7.tide(.95,1.2,ajar=1); W_(s,(0,0),40,(.9,.9,1.5),'talk')
def lastwalk(s): SL.grass(); LO.flat(-60,-30,60,1.6,.003,'HsPath','walk25'); cube((0,40,1.0),(140,.1,1.1),'PkG','sea',bevel=0); M7.tide(2.6,7.5); W_(s,(-.72,-.35),-22,(-1.4,-4,1.5)); S_(s,(.25,-.45),-14,(-.4,-4,1.4),'stern',R=H((.22,.38,-.04),(-.1,.6,1),(0,-1,0),50)); bigshoes(s); g=s.A['s'].grip('Right',0).translation; M7.pad(Tr(g+V((-.05,-.05,.02)))@Rz(-14)@Matrix.Scale(.20,4),('NONE','OF YOURS'),.145); O_(s,(2.55,6.2),-20,(0,0,1.5),R=CHEER)
# ------------------------------------------------------------------ the cover
def cover(s):
    M7.kitchen(win=0); M7.table27(1.5); sits(s,'sad',(0,-5,1.35)); M7.dish((0,-.14),1.55,1,700); O_(s,(.58,1.12),-12,(0,-5,1.5),'stern',R=H((.22,.30,.14),(.1,.4,1),(-1,0,0),40),L=HIP); g=s.A['o'].grip('Right',0).translation; rods([(tuple(g+V((0,-.02,-.16))),tuple(g+V((.0,-.05,.26))),.014)],'PkWood','spn',8); ball(tuple(g+V((.0,-.055,.30))),(.085,.05,.12),'PkWood','spn'); W_(s,(-.66,1.12),14,(0,-5,1.5))
