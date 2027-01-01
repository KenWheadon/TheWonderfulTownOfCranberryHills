"""scenes.py : what stands where in ODD JOBS. s Shrimp Detective, w Salandra, t Todd, n Nana Suplex, f Mr. Finley, k the shop's man (one of the seven robbers), g the statue, z the Snail.
Salandra is on the left and he is on the right. In the parking lot he is on the left and the carts are on the right, as in chapter 17. Mr. Finley comes from the right."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes20b import *
import jobs21 as J,bank20 as BK,nest as NE
CX_=LO.CX; HY=HO.Y1; HX=sum(HO.DX)/2
CARRYT=dict(R=H((.16,.40,-.24),(-.2,1,.05),(0,0,1),8),L=H((.16,.40,-.24),(-.2,1,.05),(0,0,1),8))
CARRYS=dict(R=H((-.07,.40,-.26),(.1,1,.05),(0,0,1),8),L=H((.37,.36,-.26),(-.2,1,.05),(0,0,1),8))      # beside his face, for when we see him from the front
def paid(s,k='s',n=10,size=1.25,dx=0):
    """his pay, in front of him in both hands"""
    c=mid(s,k); J.tower(Tr(c+V((dx,0,.045)))@Rz(s.A[k].d['yaw']),n,size)
# ------------------------------------------------------------------ help wanted
def board21(s): J.jobboard(); W_(s,(-.62,-2.2),176,(0,0,3.4)); S_(s,(.42,-2.3),184,(0,0,3.6))
def atboard(sf='calm',wf='calm',sl=None,wl=None):
    def f(s): J.jobboard(); W_(s,(-.52,-1.1),60,wl or (.52,-1.2,1.55),wf); S_(s,(.52,-1.1),-58,sl or (-.52,-1.2,1.5),sf,R=H((.10,.36,.02),(0,.6,.8),(-1,0,0),30)); g=s.A['s'].grip('Right',0).translation; q=PK.root('tear',Tr(g+V((0,-.02,.10)))@Rz(-40)@Rx(-8)); cube((0,0,0),(.22,.005,.20),'PkPaper','tearp',q,bevel=0); J.squig((0,-.006,.045),.15,.03,parent=q)
    return f
# ------------------------------------------------------------------ one: the carts
LOT=dict(pk={},sunon=1,amb=.8,sun=(-.75,-.45,.7),sune=2.6); LINE=LO.Y0-.028
def lot21(n=14,out=0.,front=1,cars=1,doors=0,chain=0):
    LO.lot(); front and LO.front(doors); LO.corral(out,n=n,first=1.23); LO.flat(CX_-.95,LINE-.013,CX_+.95,LINE+.013,.007,'LtRed','inline'); cars and LO.parked(row2=0); chain and J.chains()
def C_(s,at,yaw,look=None,face='calm',**k): return who(s,'s','clerk',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(tail=False,R=REST,L=REST),**k})
def TD(s,at,yaw,look=None,face='calm',**k): return who(s,'t','todd',at,yaw,look=look or front_(at,yaw),face=face,**{**dict(R=REST,L=REST),**k})
def firstjob(s): lot21(); C_(s,(CX_-1.35,-2.7),-8,(CX_-1.2,-9,1.5),'stern',R=HIP,L=HIP)
TX=CX_-2.1
def withtodd(sf='calm',tf='talk',n=0,sl=None,tl=None,chain=0,crowd=0,tp=None,sp=None):
    def f(s):
        lot21(n=14,chain=chain,cars=not crowd); C_(s,(TX-.52,-2.8),58,sl or (TX+.5,-2.9,1.55),sf,**(CARRYT if n else {})); TD(s,(TX+.52,-2.75),-60,tl or (TX-.5,-2.9,1.55),tf,R=tp or H((.28,.30,-.06),(.5,.7,.2),(0,0,1),8)); n and paid(s,n=n)
        if crowd:
            for i,(w,x,y,t) in enumerate((('elbows',-1.9,-.5,35),('librarian',-.85,.0,10),('cyclops',.25,-.1,-10))): who(s,'m%d'%i,w,(TX+x+.3,y),t,look=(TX,-3,1.5),face='sad',**CARRY); groceries(s,'m%d'%i,i)
    return f
def groceries(s,k,sd):
    c=mid(s,k); r=random.Random(sd); g=PK.root('groc',Tr(c+V((0,0,.05)))@Rz(s.A[k].d['yaw']))
    for i in range(9): a=(r.uniform(-.17,.17),r.uniform(-.07,.07),.07+.115*(i//3)); (SH.can((a[0],a[1],a[2]-.06),r.choice(('ShR','ShK','ShG')),.9).__setattr__('parent',g) if i%3==0 else ball(a,(.12,.12,.12),r.choice(('PkR','PkPaper','PkG')),'fruit',g,14) if i%3==1 else cube(a,(.12,.09,.16),r.choice(('PkPaper','PkK')),'box',g,bevel=.005))
def inch(s):
    """the last cart, one inch over the line"""
    lot21(out=.11,front=0,cars=0); s.PT['wh']=(CX_,LINE-.03,.07)
def warn(s): lot21(out=.11,cars=0); y=LINE; C_(s,(CX_-1.15,y-.75),105,(CX_,y+.2,.85),'stern',R=W((CX_-.42,y-.30,1.30),(1,.5,-.2),(0,0,-1),50,point=1)); s.PT['c']=(CX_-.4,y,1.)
ROLL=(CX_+.3,-7.2)
def rolloff(s): lot21(n=13); LO.cart(ROLL,200); C_(s,(CX_-1.7,-3.3),20,(ROLL[0],ROLL[1],.9),'wide'); s.PT.update(c=(ROLL[0],ROLL[1],.5))
def freeze(s): lot21(n=13,cars=0); t=(CX_+.9,-9,.8); C_(s,(CX_-1.5,-3.6),18,t,'yell',R=s.aim(t,.50)); s.shoot('s')
def shootcart(s):
    R2=(CX_-.1,-5.2); lot21(n=13); LO.cart(R2,215); hit=(R2[0]-.10,R2[1]-.15,.78); C_(s,(CX_-1.9,-3.4),30,hit,'yell',R=s.aim(hit,.52)); s.shoot('s'); s.PT['hit']=hit
def halfcart(s):
    LO.lot(); g=LO.cart((0,0),118); bpy.context.view_layer.update(); O=list(g.children_recursive); import melt
    for o in O:
        if o.type=='CURVE': bpy.context.view_layer.objects.active=o; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); n=bpy.data.objects.new('cartpart',me); bpy.context.scene.collection.objects.link(n); n.matrix_world=o.matrix_world.copy(); o.hide_render=True; o.name='zz'
    N=[o for o in bpy.data.objects if o.name.startswith('cartpart') and o.type=='MESH' and not o.hide_render]
    s.half=lambda R:melt.melt(R,N,lambda p:(p[...,0]+.34)*1.+.05*melt.wave(p,.8),(-.34,-.1,.7),(1,-.2,.2),n=260,fly=46,fl=(.2,.6),rad=.012,floor=.01,fringe=30,step=.02); s.PT['c']=(-.3,.1,.5)
def nobodymove(s): lot21(n=13,cars=0); C_(s,(CX_-.25,-3.9),180-8,(CX_,-1,.9),'stern',R=H((.24,.10,-.44),(.05,.30,-1),(-1,.15,0),62)); s.shoot('s')
def custody(s): lot21(n=14,chain=1); C_(s,(CX_+1.25,-2.9),-10,(CX_+1.,-9,1.5),'stern',R=HIP,L=HIP)
def payday1(s): lot21(chain=1); C_(s,(1.2,-4.5),12,(1.4,-9,1.5),'half',**CARRYS); paid(s,n=10)
# ------------------------------------------------------------------ two: the crossing
def street21(**k): T.street((0,0),lid=0,hole_=0,signs=(),dash=0,**k); J.zebra(); s_=None
def signhand(s,k='s',burnt=0,S='Right',up=0): g=s.A[k].grip(S,0).translation; J.stopsign(Tr(g+V((0,-.02,up)))@Rz(s.A[k].d['yaw']),1.,burnt)
HOLDS=H((.20,.40,.10),(0,.2,1),(-1,0,0),62)
SIGNUP=H((.16,.42,.34),(0,.2,1),(-1,0,0),62)
def secondjob(s): street21(); S_(s,(.35,-.3),0,(0,-9,1.6),'stern',R=HOLDS,L=H((.30,.42,.20),(.1,.2,1),(0,1,0),4)); signhand(s); who(s,'n','nana',(-1.15,-3.9),172,look=(.2,0,1.6),R=REST,L=REST)
def cancross(sf='calm',nf='talk',sl=None,nl=None):
    def f(s): street21(); who(s,'n','nana',(-.55,-3.35),62,look=nl or (.5,-3.2,1.5),face=nf,R=REST,L=REST); S_(s,(.52,-3.1),-62,sl or (-.5,-3.4,1.1),sf,R=HOLDS); signhand(s)
    return f
def fin(s,pose='drive',at=(1.9,0),yaw=-90,wind=(1.2,0,.5),size=.34,k=1.,cig=1,seed=1,n=9):
    M=Tr((*at,0))@Rz(yaw)@Matrix.Scale(k,4); a=T.guest('fin',pose,M); s.A['f']=a; a.d['yaw']=yaw+dict(glance=55,glancer=-55,left=24,right=-24).get(pose,0)*.8; a.kart=T.load('fin','kart_'+pose,M); lip=T.w_(a,'lip'); hd=T.w_(a,'head'); s.PT.update(head=tuple(hd),lip=tuple(lip)); cig and T.cig(lip,M.to_3x3()@V(a.meta['lipd']),k=1.7*k); s.fires=getattr(s,'fires',[])+[(hd+V((0,0,.02)),size*k,wind,n,seed)]; return a
def hecomes(s): street21(); fin(s,'drive',(-.15,-2.6),0,wind=(0,.0,1.2),k=1.15); s.PT['k']=(0,-2.4,.4)
def standoff(s): street21(); S_(s,(-1.05,.35),88,(1.6,.3,1.1),'stern',R=SIGNUP,L=REST); signhand(s,up=-.62); fin(s,'drive',(1.5,.3),-90)
def face2(pose='talk',sf='talk'):
    def f(s): street21(); S_(s,(-.78,.35),80,(.9,.3,1.05),sf,R=HOLDS,L=REST); signhand(s,up=-.45); fin(s,pose,(.95,.3),-90,wind=(.1,0,.9))
    return f
def byebye(s):
    """he does not stop. The sign does"""
    street21(); S_(s,(.75,1.15),-60,(-2.5,.2,1.0),'shock',R=H((.34,.16,.34),(.1,.2,1),(0,1,.1),62),L=UPH,lean=(-10,-12)); signhand(s,burnt=1); fin(s,'drive',(-1.45,-.35),-90,wind=(2.2,0,.5),size=.40); [s.fires.append((V((-.35+.62*i,-.42+.1*(i%2),.14+.03*i)),.17-.02*i,(.8,0,.8),5,11+i)) for i in range(4)]; s.fires.append((V(s.A['s'].grip('Right',0).translation)+V((0,-.03,1.08)),.13,(.5,0,.9),5,30))
UPH=H((.34,.16,.30),(.1,.2,1),(0,1,.1),2,(1,-.2,-.6))
def across(s): street21(); who(s,'n','nana',(-.75,4.1),0,look=(.6,-2,1.6),face='happy',R=CHEER,L=REST); S_(s,(.85,-2.3),-172,(-.7,4,1.0),'half',R=HOLDS); signhand(s,burnt=1)
def payday2(s): street21(); S_(s,(.1,-3.5),-8,(0,-9,1.5),'half',**CARRYS); paid(s,n=20,dx=.20)
# ------------------------------------------------------------------ three: lying down
BX_=(.15,1.15); LYQ=Matrix(((0,0,-1),(1,0,0),(0,-1,0))).to_quaternion()
def blanket2(M,Y=(-.34,.30)):
    nx,ny=44,56; P=[]
    for i in range(nx+1):
        for j in range(ny+1):
            x=-.34+1.40*i/nx; v=j/ny*2-1; y=.84*v; z=.60+sum((.37+.03*math.cos(x*5))*math.exp(-((y-q)/.24)**2)*(1-.25*max(0,x))+(.10 if x>.82 else 0)*math.exp(-((y-q)/.18)**2) for q in Y)+.012*math.sin(x*16+y*7)
            if abs(y)>.72: z-=(abs(y)-.72)*3.6; y=math.copysign(.72+.02*math.sin(x*18),y)
            P.append(tuple(M@V((x,y,z))))
    PK.base.mesh('blanket',P,[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)],PK.m('PkG'))
def bedshow(s,who_='s',sf='calm',wf='shut',look=None,pay=0,cust=0,wake=1):
    """a show room with a bed in it, and somebody in the bed"""
    F.hall(); F.showroom('bed',-2.9,2.9,2.4); M=Tr((*BX_,0)); F.bed(M,0); F.ptag((BX_[0]+1.02,BX_[1]-.75,.70),'$349',1.5); two_='w' in who_; Y=(.30,-.34) if two_ else (-.05,)
    for y in(Y if two_ else (-.05,)): cube((BX_[0]-.80,BX_[1]+y,.62),(.42,.56,.14),'PkPaper','pill',bevel=.06)
    who(s,'s','shrimp',(BX_[0]-.02,BX_[1]+Y[0]),0,look=look,face=sf,R=REST,L=REST,tail=False,fling=(V((.10,0,-.25)),LYQ))
    if two_: who(s,'w','salandra',(BX_[0]-.02,BX_[1]+Y[1]),0,look=None,face=wf,R=REST,L=REST,fling=(V((.10,0,-.25)),LYQ))
    blanket2(M,Y); N=(BX_[0]-1.52,BX_[1]+.05); F.nightstand(Tr((*N,0))); pay and J.tower(Tr((N[0],N[1],.56)),pay,1.0); s.PT['zz']=(BX_[0]-.7,BX_[1]-.2,1.25); s.PT['bed']=(BX_[0]-.6,BX_[1],.8)
    if cust: [who(s,'m%d'%i,w,(x,y),t,look=(BX_[0],BX_[1],.7),R=REST,L=REST) for i,(w,x,y,t) in enumerate((('elbows',-2.15,-.9,140),('librarian',-1.30,-1.35,160),('cyclops',1.7,-1.2,205)))]
def thirdjob(s): bedshow(s,sf='calm',cust=1)
def clerk3(f_='talk',sf='calm',at=(.95,-.1),yaw=-142): 
    def f(s): bedshow(s,sf=sf,look=(.9,-.2,1.5),wake=1); rob(s,'k',3,at,yaw,1,R=H((.05,.34,.02),(-.3,.8,.3),(0,0,1),14),L=REST,face=f_); s.A['k'] and None
    return f
def snooze(s): bedshow(s,sf='shut')
def pillow(s): bedshow(s,sf='shut'); W_(s,(.05,-.35),-75,(-.6,1.1,.8),'talk',R=H((.05,.30,-.12),(-.9,.3,.1),(0,-1,0),20),L=H((.05,.30,-.12),(-.9,.3,.1),(0,-1,0),20)); c=mid(s,'w'); o=cube((0,0,0),(.58,.16,.40),'PkPaper','pillw',bevel=.07); o.matrix_world=Tr(c+V((-.05,0,.02)))@Rz(-75)
def asleep(s): bedshow(s,'sw',sf='shut',wf='shut',pay=10)
def closing(s): bedshow(s,'sw',sf='half',wf='shut',look=(1.3,-.3,1.5),pay=10); rob(s,'k',3,(1.30,-.30),-150,1,R=H((.28,.30,-.06),(.5,.7,.2),(0,0,1),8),L=REST,face='talk',)
def payday3(s): F.hall(); F.trail(6,0.,1.,1.9); W_(s,(-.52,-.1),10,(-.2,-5,1.5),'happy',R=H((.05,.30,-.16),(-.9,.3,.1),(0,-1,0),20),L=H((.05,.30,-.16),(-.9,.3,.1),(0,-1,0),20)); c=mid(s,'w'); o=cube((0,0,0),(.58,.16,.40),'PkPaper','pillw',bevel=.07); o.matrix_world=Tr(c+V((0,.0,.05)))@Rz(10); S_(s,(.50,-.1),-10,(.2,-5,1.5),'half',**CARRYS); paid(s,n=30,size=1.15,dx=.20)
# ------------------------------------------------------------------ four: nothing
ALL=('vase','gnome','jar','lamp')
def stat(s,pose=1):
    x,y=J.PL['statue']; who(s,'g','librarian',(x,y),-12,look=(x-.4,-4,2.0),z=.5,R=H((.10,.30,.50),(0,.1,1),(0,-1,0),4),L=H((.30,.10,-.40),(-.7,.3,-.3),(0,0,1),20)); J.marble(s,'g')
def TOR(s): g=s.A['s'].grip('Right',0); q=s.A['s'].d['yaw']; J.torch(Tr(g.translation)@Rz(q)); return g
TL=H((.18,.40,-.02),(0,1,0),(0,0,-1),60)
def fourthjob(s): J.museum(ALL); stat(s); S_(s,(-.55,.6),0,(-.4,-9,1.5),'stern',R=TL); TOR(s)
def missing(s): J.museum(ALL[1:]); x,y=J.PL['vase']; S_(s,(x+.85,y-.75),-95,(x,y-.2,1.2),'wide',R=W((x+.45,y-.66,1.28),(-.8,.5,-.1),(0,0,-1),60)); TOR(s); s.PT['e']=(x,y,1.05)
def trailfloor(s): J.museum(ALL[1:]); J.slimeway(-3.4,3.5,1.35); S_(s,(-2.35,.55),60,(-1.2,1.3,0),'squint',lean=(22,0),R=W((-1.9,.75,.75),(.7,.5,-.6),(0,0,-1),60)); TOR(s)
def grill(sf='stern',sl=None): 
    def f(s): J.museum(ALL[1:]); stat(s); x,y=J.PL['statue']; S_(s,(x-.95,y-1.15),140,sl or (x,y-.1,2.0),sf,lean=(6,0),R=W((x-.62,y-.95,1.62),(.6,.6,.5),(0,0,-1),60)); TOR(s)
    return f
def stoneface(s): J.museum(ALL[1:]); stat(s)
def hours(h,x,have,load='vase'):
    """the same view three times that night"""
    def f(s): J.museum(have,hour=h); stat(s); a,b=J.PL['statue']; S_(s,(a-.95,b-1.05),140,(a,b-.1,2.0),'stern',lean=(4,0),R=HIP if h==1 else W((a-.62,b-.90,1.62),(.6,.6,.5),(0,0,-1),60),L=HIP if h==1 else REST); h!=1 and TOR(s); J.snail(s,(x,-.55),90,load); J.slimeway(x-9,x-.3,-.55)
    return f
def exitdoor(s): x=5.0; cube((x+2.5,1.2,1.5),(.3,1.7,3.0),'PkK','exd',bevel=.02); cube((x+2.38,1.2,1.4),(.1,1.35,2.7),'PkPaper','exo',bevel=0)
def caught(sf='stern',sl=None,sx=.55,**k):
    def f(s): J.museum(('gnome',),statue=1); J.snail(s,(1.25,-.1),-78,('vase','jar'),look=(-.6,-.5,1.5),aa=.5,lid=.25); S_(s,(-.72,-.15),82,sl or (.8,-.2,1.1),sf,R=TL if sf!='half' else H((.26,.30,.30),(.3,.3,1),(0,-1,0),6)); sf!='half' and TOR(s)
    return f
def enjoy(s): J.museum(('gnome',)); J.snail(s,(2.1,-.35),90,('vase','jar')); J.slimeway(-6,1.9,-.35); S_(s,(-.15,-.05),70,(2.2,-.4,1.1),'half',R=H((.12,.30,.44),(0,.2,1),(0,-1,0),10))
def gone21(s): J.museum((),pics=0); S_(s,(.1,.1),0,(0,-9,1.5),'calm',**CARRYS); paid(s,n=40,size=1.15)
# ------------------------------------------------------------------ five: an address
def order(s): LO.flat(-20,-20,20,20,0,'HsPath','road'); cube((0,6,2),(30,.2,6),'HsPapA','bk',bevel=0); S_(s,(.0,0),0,(0,-1,1.1),R=H((.05,.42,-.08),(-.3,.5,.8),(0,-1,0),30),L=H((.12,.40,-.14),(-.3,.8,.3),(0,0,1),10)); c=mid(s,'s'); J.clip(Tr(c+V((0,-.03,.12)))@Rx(-24),1.45,t='REPOSSESS'); s.PT['cl']=tuple(c)
def address(s): F.front(0); S_(s,(.25,-2.9),182,(0,5,1.4),clip='37_01',t0=.62,R=H((.20,.05,-.38),(0,.5,-1),(-1,0,0),40),L=REST); g=s.A['s'].grip('Right',0).translation; J.clip(Tr(g+V((0,0,-.10)))@Rz(95),1.1)
def frontopen():
    """their house with the door wide open, to the inside"""
    F.front(1); bpy.context.view_layer.update(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(('leaf','knob')) and o.parent and o.parent.name.startswith('door')]
def knock(s): F.front(0); S_(s,(-.35,4.02),165,(0,5,1.4),'calm',R=W((-.02,4.62,1.52),(.2,1,.1),(0,0,-1),66),L=H((.16,.28,-.14),(-.5,.7,.2),(0,0,1),30)); g=s.A['s'].grip('Left',0).translation; J.clip(Tr(g+V((-.05,.06,.04)))@Rz(165)@Rx(-30),1.1); s.PT['kn']=(-.02,4.7,1.55)
def atdoor(sf='talk',wf='calm',sl=None,wl=None,cl=1):
    """she in the door of their own house on the left, he on the step on the right"""
    def f(s):
        frontopen(); LO.flat(-3,2.,3,4.9,.002,'HsPath','p2'); W_(s,(-.20,4.52),38,wl or (.6,3.7,1.55),wf); S_(s,(.72,3.72),-142,sl or (-.2,4.5,1.5),sf,R=REST,L=H((.10,.34,-.06),(-.4,.7,.5),(0,-1,.3),30)); g=s.A['s'].grip('Left',0).translation; cl and J.clip(Tr(g+V((-.03,.02,.08)))@Rz(-142)@Rx(-25),1.1)
    return f
def rugseen(s): F.emptyroom(s,door_=-105); W_(s,(-.25,1.55),-30,(.4,2.0,1.5),'calm'); S_(s,(.66,2.12),-20,(-.6,.0,.1),'wide',R=REST,L=H((.16,.22,-.36),(-.4,.7,-.2),(0,-1,.3),30)); g=s.A['s'].grip('Left',0).translation; J.clip(Tr(g+V((-.03,-.04,.0)))@Rz(-20)@Rx(-25),1.1)
def itsays(s): F.emptyroom(s); W_(s,(-.62,-.1),60,(.5,-.2,1.5),'sad'); S_(s,(.50,-.1),-35,(.2,-.6,1.2),'sad',R=H((.10,.34,-.26),(-.3,.7,.5),(0,-1,0),30),L=REST); g=s.A['s'].grip('Right',0).translation; J.clip(Tr(g+V((.0,-.02,.10)))@Rz(-35)@Rx(-25),1.2)
def rolling(s):
    F.emptyroom(s,rug=0); HO.rug(at=(-.45,-.15),flip=1.15); W_(s,(1.75,.95),-50,(-.6,-.2,.2),'sad'); S_(s,(-1.42,-.25),92,(.3,-.4,.1),'sad',lean=(62,0),R=W((-.74,-.52,.36),(1,.1,-.4),(0,0,-1),20),L=W((-.74,.06,.36),(1,-.1,-.4),(0,0,-1),20))
def under(s):
    """what he swept under it in chapter 16"""
    F.emptyroom(s,rug=0); rolledfloor(); PK.pile((.15,.05),.62,.13,620,.0085,5,seed=8,floor=.004); W_(s,(-1.35,1.05),30,(.2,0,.1),'half'); S_(s,(1.25,.95),-40,(.2,0,.1),'half')
def rolledfloor(): J.rolled((-1.75,-.75,.135),(-1.75,.95,.135))
def onshoulder(s,k='s',d=(0,0,0),yaw=None,L=1.9,fr=.48):
    a=s.A[k]; y=math.radians(a.d['yaw'] if yaw is None else yaw); f=V((math.sin(y),-math.cos(y),0)); r=V((-math.cos(y),-math.sin(y),0)) ; c=V(a.mouth(0))+V((0,0,-.16))-f*.18+r*.27+V(d); J.rolled(tuple(c-f*L*(1-fr)+V((0,0,-.12))),tuple(c+f*L*fr+V((0,0,.16))))
SHO=H((.16,.30,.20),(-.1,-.1,1),(0,-1,.2),40)
def leaving(s): frontopen(); W_(s,(-.55,4.35),40,(.6,3.2,1.5),'talk'); S_(s,(.45,2.9),0,(.3,-2,1.4),'sad',clip='37_01',t0=.62,R=SHO,L=REST); onshoulder(s)
def leaveclose(s): frontopen(); S_(s,(.45,1.2),0,(.3,-4,1.1),'sad',R=SHO,L=REST); onshoulder(s,fr=.16)
def bare21(s):
    """where the rug was"""
    F.emptyroom(s,rug=0,night=1); LO.flat(-.45-1.35,-.15-.95,-.45+1.35,-.15+.95,.004,'HsPapA','rugmark'); W=Tr((-.35,-.05,0))@Rz(8); s.sit('w','salandra',W,0.,y=.05,z=.13,pelvis=(-14,0,0),spine=14,feet=((.06,-.84,.05),(.06,-.84,.05)),knee=.0,look=(-.2,-3,.9),face=E('sad'),R=H((.06,.20,-.40),(-.5,.5,-.6),(0,0,-1),20),L=H((.06,.20,-.40),(-.5,.5,-.6),(0,0,-1),20)); ball((0,-.38,.10),(.42,.84,.26),'PkR','lap',PK.root('lapr',W)); J.tower(Tr((1.45,.95,.01)),50,1.15,tray=0)
# ------------------------------------------------------------------ the cover
def cover(s):
    C_(s,(0,0),0,(0,-8,1.5),'stern',R=HOLDS,L=H((.18,.40,-.22),(-.2,1,.05),(0,0,1),8)); signhand(s); g=s.A['s'].grip('Left',0).translation; J.tower(Tr(g+V((.10,-.05,.05))),10,1.05)
