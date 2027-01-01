"""scenes.py : what stands where in OPEN HOUSE. s Shrimp Detective, w Salandra, and the crab family: dad, mum, teen, kid.
Salandra is on the left, he is in the middle, the family is on the right. He has been in his socks since Chief Eel's dinner (chapter 25, page 30), and he stays in them."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes25b import *
import open26 as O6,sale25 as SL,form23 as FM,town as T
from open26 import BY
_S=S_
def S_(s,*a,**k): o=_S(s,*a,**k); socks(s,'s'); return o
def C_(s,q,at,yaw,look=None,mouth=0,lid=.45,l=None,r=None,f=.74,z=0,key=None,**k):
    s.A[key or q]=a=crab22(q,at,yaw,f=f,z=z,look=look or front_(at,yaw,1.3),mouth=mouth,lid=lid,l=l,r=r,**k); return a
UPC=dict(l=dict(q=(.62,-.25,1.05),d=(.3,-.2,1),open=.8),r=dict(q=(-.62,-.25,1.05),d=(-.3,-.2,1),open=.8))      # both claws up
HOLDC=dict(l=dict(q=(.20,-.62,.30),d=(-.3,-1,.2),open=.3),r=dict(q=(-.20,-.62,.30),d=(.3,-1,.2),open=.3))      # holds something in front
FAM={'dad':((1.15,.15),-30),'mum':((2.0,1.0),-25),'teen':((1.7,-.45),-45),'kid':((.55,.95),-10)}
def fam(s,only=('dad','mum','teen','kid'),look=(-.3,0,1.3),face={},**k): [C_(s,q,*FAM[q],look=look,**{**k,**face.get(q,{})}) for q in only]
STAND_=H((.14,.30,.06),(-.1,1,.2),(0,0,-1),30)
# ------------------------------------------------------------------ outside
def sign26(s): SL.lawnday(1,1,1,0); PK.sign((-2.35,1.9,0),['OPEN','HOUSE'],1.5,1.05,1.0,'PkPaper','PkInk',0,8,.42); S_(s,(.85,-1.0),168,(0,7,1.5)); W_(s,(-.35,-1.15),176,(0,7,1.5))
def atdoor26(s,lid=.45,mouth=.25):
    SL.grass(); SL.home(.55,1.6,w=7.2,h=3.2,rise=2.4,ajar=1,shut=1,path=0); C_(s,'dad',(.62,.62),-22,(-.6,-.5,1.5),mouth,lid); S_(s,(-.55,-.35),52,(.6,.5,1.3)); W_(s,(-1.35,.25),60,(.6,.5,1.3))
def notyet(s): atdoor26(s,mouth=0)
# ------------------------------------------------------------------ inside
def whobefore(sf='talk',dm=0,lid=.45,w=1,stuff=1):
    def f(s): O6.room(); S_(s,(-.55,-.1),55,(.7,-.1,1.25),sf); C_(s,'dad',(.68,.0),-38,(-.5,-.1,1.5),dm,lid); w and W_(s,(-1.45,.55),50,(.3,0,1.4))
    return f
def allin(s): O6.room(door=None,win=-2.3,stuff=0); O6.frame(1.9,2.05); O6.frame(1.15,1.85,.42,.5); F.oldcouch(Tr((1.75,1.55,0))); W_(s,(-1.35,.35),25,(.3,.2,1.5)); S_(s,(-.35,-.15),10,(.3,-5,2.1),'stern',R=HIP,L=REST); C_(s,'dad',(.78,.25),-14,(-.3,-.1,1.5)); C_(s,'mum',(1.75,.55),-20,(-.3,-.1,1.5)); C_(s,'teen',(1.35,-.55),-24,(-.3,-.1,1.5)); C_(s,'kid',(.42,-.75),-20,(-.3,-.1,1.5))
def search(n):
    def f(s):
        O6.room(door=None,win=None,stuff=n!=1)
        if n==0: O6.cupboard(); S_(s,(-.02,.25),75,(1.,.7,1.0),'squint',lean=(16,0),R=W((.55,.35,.95),(1,.3,0),(0,0,1),20))
        if n==1: O6.drawers(); S_(s,(-.02,.0),78,(.9,.2,.5),'squint',lean=(24,0),R=W((.66,-.02,.62),(1,.2,-.2),(0,0,1),20))
        if n==2: S_(s,(-.05,0),18,(.15,-.5,1.0),'calm',R=H((.16,.34,-.14),(-.2,1,.2),(0,0,1),14),L=H((.16,.34,-.14),(-.2,1,.2),(0,0,1),14)); c=mid(s,'s'); A.jar(Tr(c+V((0,-.06,-.12)))@Matrix.Scale(1.15,4),lid=0); C_(s,'kid',(.85,.1),-50,(.1,-.2,1.1),0,.1,f=.95)
    return f
def board26(n):
    def f(s):
        O6.room(win=None); O6.hole_(-1.5,.50,1.7,.80); O6.scraps((3,1.6),6)
        if n==0: S_(s,(-.25,.1),35,(.35,-.6,.1),'stern',lean=(30,0),R=W((.10,-.42,.52),(.3,-.6,-.3),(1,0,0),30),L=W((.42,-.30,.60),(.3,-.6,-.3),(1,0,0),30)); c=mid(s,'s'); g=PK.root('brd',Tr((c.x+.25,c.y-.04,c.z))@Ry(-24)); cube((0,0,0),(1.6,.22,.04),'PkWood','brd',g,bevel=0); [cube((.8+.02*i,-.07+.05*i,0),(.10+.05*(i%2),.045,.03),'PkWood','brd',g,bevel=0) for i in range(4)]
        else: S_(s,(-.62,.1),40,(.3,-.45,.0),'squint',lean=(14,0),R=H((.20,.20,-.10),(.3,1,0),(0,0,1),30)); C_(s,'dad',(.85,.20),-35,(.2,-.5,.0),.25,.5)
    return f
def paper26(n):
    def f(s):
        O6.room(door=None,win=None,stuff=0); O6.torn(n+1,(.10,1.50),.62+.16*n,.58+.10*n,seed=2+n); O6.scraps((.5,1.1),5+7*n,n+3); x=.10-.40-.16*n
        S_(s,(x-.42,1.35),110,(.1,2.2,1.6),'stern',R=W((x-.04,1.72,1.62-.1*n),(.3,1,.2),(0,0,-1),40),L=REST); g=s.A['s'].grip('Right',0).translation; O6.band([(x+.04+.10*t,BY-.03-.44*math.sin(t*1.57),1.95-.10*t-.34*math.sin(t*1.57)) for t in np.linspace(0,1,10)],.17,'HsPapB','pull',(1,0,.3))
        C_(s,'dad',(1.35,.75),-50 if n==2 else -160,(.1,2.2,1.5),.25 if n==2 else 0); n and C_(s,'kid',(.62,.95),170,(.1,2.2,1.4),0,.2,**UPC)
    return f
# ------------------------------------------------------------------ somebody who got taller
TOPM=1.56
def marks26(s): O6.floor(); O6.wall(-6,-.17); O6.wall(1.25,6); cube((.7,BY+.4,1.3),(1.4,.05,2.6),'PkK','ddk',bevel=0); O6.post(TOPM); C_(s,'kid',(.52,1.72),-62,(0,BY-.1,.9),0,.15,f=.80)
def small26(s): marks26(s); S_(s,(-.72,1.55),95,(0,BY-.1,.52),'squint',z=-.50,lean=(30,0),R=W((-.20,1.98,.60),(1,.3,0),(0,0,-1),50,point=1))
def same26(s): O6.floor(); O6.wall(-6,-.17); O6.wall(1.25,6); cube((.7,BY+.4,1.3),(1.4,.05,2.6),'PkK','ddk',bevel=0); O6.post(TOPM); S_(s,(0,1.86),0,(0,-4,1.5),'calm'); W_(s,(-.52,1.45),118,(0,1.9,1.5),'calm',R=W((-.10,1.74,1.66),(1,.3,0),(0,0,-1),10),L=REST)
def remind(wf='talk',sf='calm',wl=None,sl=None):
    def f(s): O6.floor(); O6.wall(-6,-.17); O6.wall(1.25,6); cube((.7,BY+.4,1.3),(1.4,.05,2.6),'PkK','ddk',bevel=0); O6.post(TOPM); W_(s,(-.62,.6),42,wl or (.5,.3,1.5),wf); S_(s,(.62,.55),-42,sl or (-.5,.3,1.4),sf)
    return f
def crayon(s):
    O6.floor(); O6.wall(-6,6); O6.torn(2,(0,1.5),1.25,1.20,seed=4); O6.blob((0,1.48),.86,.92,BY-.05,'PkPaper','tn9',9,rough=.05)
    for i,(x,z) in enumerate(((-.78,2.22),(.78,2.22),(.78,.70),(-.78,.70))): s.PT['q%d'%i]=(x,BY-.06,z)
    s.PT['c']=(0,BY,1.48)
def twoofthem(n):
    def f(s):
        O6.room(door=None,win=None,stuff=0); O6.torn(2,(0,1.55),.85,.80,seed=4); O6.blob((0,1.55),.56,.60,BY-.05,'PkPaper','tn9',9,rough=.05)
        for i,(x,z) in enumerate(((-.50,2.02),(.50,2.02),(.50,1.05),(-.50,1.05))): s.PT['q%d'%i]=(x,BY-.06,z)
        if n==0: W_(s,(-.95,1.1),150,(0,2.2,1.5)); S_(s,(.95,1.1),-150,(0,2.2,1.5),'talk',R=H((.05,.42,.10),(.1,1,.1),(0,0,-1),50,point=1))
        else: W_(s,(-.72,.7),40,(.6,.5,1.5),'talk'); S_(s,(.72,.7),-40,(-.5,.5,1.4),'calm')
    return f
# ------------------------------------------------------------------ good instincts
def darkness(s):
    """eyes, and nothing else"""
    cube((0,1,1.5),(30,.1,30),'PkK','blk',bevel=0)
    for k,x,z,w,h,d in(('w',-.95,1.52,.10,.13,.10),('s',-.10,1.46,.10,.13,.10),('dad',.78,1.22,.13,.13,.17),('kid',.42,.62,.09,.09,.11)):
        for q in(-1,1): ball((x+q*d,.2,z),(w,.03,h),'PkPaper','eye26'); ball((x+q*d+.012,.17,z),(w*.42,.02,h*.42),'PkK','eye26')
        s.PT[k]=(x,.15,z-.22)
def click(s): O6.room(door=-1.9,win=None); cube((-.62,BY-.02,1.32),(.13,.03,.19),'PkPaper','sw',bevel=.004); cube((-.62,BY-.04,1.33),(.035,.03,.06),'PkK','sw',bevel=0); S_(s,(-.30,1.45),-30,(.6,.2,1.3),'talk',L=None,R=W((-.60,BY-.10,1.34),(0,1,.05),(0,0,-1),50,point=1)); C_(s,'dad',(.78,1.0),-50,(-.4,1.4,1.5),.25,.1); C_(s,'kid',(.50,.30),-60,(-.4,1.4,1.5),0,.1)
def hall26(): O6.room(win=None); cube((0,-.33,.006),(18,.40,.012),'PkG','odd',bevel=0)
def skips(s): hall26(); S_(s,(-.15,-.33),90,(4,-.3,1.5),'calm',clip='37_01',t0=.62,z=.10) ; C_(s,'dad',(-1.15,.25),60,(.2,-.3,.3),0,.4); W_(s,(1.0,.55),100,(4,0,1.5))
def creak(s): hall26(); C_(s,'dad',(-.42,-.33),48,(-.3,-.5,.0),0,.1,l=UPC['l'],r=UPC['r']); S_(s,(.72,.05),-55,(-.4,-.3,1.3),'talk')
# ------------------------------------------------------------------ the wall
def hiding(s): O6.room(door=None,win=None); S_(s,(-.55,.7),60,(1.,2.2,1.5),'squint',R=H((.05,.30,.34),(.1,1,.1),(0,0,-1),50,point=1)); C_(s,'dad',(.72,.55),-40,(-.5,.5,1.5),.25)
def shootwall(s):
    O6.room(door=None,win=None,stuff=0); O6.frame(-1.9,1.9); t=(.95,BY-.05,1.45); S_(s,(-.55,-.15),150,t,'yell',R=s.aim(t,.52)); gunhand(s); s.PT['hit']=t; O6.burst26(BY,(t[0],t[2]),.34,.34,5); SL.bites(BY-.1,(t[0],t[2]),.3,.3,70); C_(s,'dad',(2.0,.55),165,t,0,.05,**UPC); C_(s,'kid',(.30,1.05),170,t,.5,.05,**UPC); W_(s,(-1.32,.45),120,t)
def bigger(mode):
    def f(s):
        O6.room(door=None,win=None,stuff=0); O6.burst26(BY,(-.10,1.35),.85,.95,7); PK.pile((-.1,BY-.35),.7,.24,300,.015,2,3,0.)
        if mode==0: C_(s,'teen',(-.62,1.35),14,(.9,.2,1.5),.9,.1,f=1.,**UPC); C_(s,'kid',(.38,1.15),-4,(.9,.2,1.5),.9,.1,f=1.05,**UPC)
        else: cube((0,BY-.10,3.02),(9,.3,.34),'PkWood','beam',bevel=0,rot=(0,.07,0)); S_(s,(-.62,.45),48,(.6,.4,1.3)); C_(s,'dad',(.72,.50),-34,(.2,1.2,3.),.25)
    return f
# ------------------------------------------------------------------ he questions the house
def lampat(at=(.42,.95)): FY.table((at[0]+.02,at[1]),.74,.9,.5); return FM.lampbent((at[0],at[1],.74),(.25,BY,1.5),1.25)
def question(s):
    O6.room(door=None,win=None,stuff=0); O6.window(1.95); O6.burst26(BY,(-1.9,1.2),.55,.65,7); lampat(); ball((.15,BY-.012,1.62),(1.15,.006,1.15),'PkPaper','lit'); S_(s,(-.40,1.25),142,(.2,2.2,1.65),'stern',lean=(12,0),R=W((-.02,BY-.06,1.45),(.2,1,.2),(0,0,1),8),L=HIP); W_(s,(-1.12,.30),150,(.2,2.2,1.5)); C_(s,'dad',(1.35,.15),-165,(.2,2.2,1.5)); C_(s,'kid',(.62,-.15),175,(.2,2.2,1.5))
def listens(n):
    def f(s):
        O6.room(door=None,win=None,stuff=0); ball((.05,BY-.012,1.50),(1.1,.006,1.1),'PkPaper','lit')
        if n==0: S_(s,(-.30,1.75),120,(.5,2.2,2.2),'squint',lean=(8,0),R=W((.15,BY-.06,1.55),(.3,1,.2),(0,0,1),8))
        if n==1: S_(s,(-.55,1.0),60,(.6,.9,1.3),'calm'); C_(s,'dad',(.70,.85),-40,(-.4,.9,1.5),.25)
        if n==2: S_(s,(-.25,1.55),115,(.4,2.2,1.6),'stern',R=H((.05,.42,.10),(.1,1,.1),(0,0,-1),50,point=1))
    return f
# ------------------------------------------------------------------ the front
def aimsatus(s): SL.grass(); HO.tree((-3.4,9.),1.4); HO.tree((3.8,10.),1.3); HO.picket(-9,9,6.); S_(s,(.15,0),0,(0,-5,1.5),'stern',R=GUNUP); gunhand(s); W_(s,(-.80,.45),14,(0,-5,1.5))
def notfront(s): SL.grass(); SL.home(0,1.3,w=7.2,h=3.2,rise=2.4,shut=1,path=0); C_(s,'dad',(.05,.35),-6,(0,-5,1.4),.3,.15,l=dict(q=(.85,-.2,.75),d=(1,-.1,.4),open=.8),r=dict(q=(-.85,-.2,.75),d=(-1,-.1,.4),open=.8))
def sevens(s):
    SL.lawnday(1,1,1,0,house=0); SL.dayhouse(); HO.tree((-7.2,10.),1.5); HO.tree((7.4,11.),1.3)
    for i,(x,z,r) in enumerate(((-2.3,1.8,.62),(-.95,2.55,.46),(.15,1.35,.72),(1.35,2.45,.48),(2.45,1.55,.66),(-1.25,.85,.45),(1.35,.75,.42))): O6.burst26(6.80,(x,z),r,r,i+3); SL.bites(6.5,(x,z),r,r,26,i+2,.02); s.PT['h%d'%i]=(x,6.7,z)
    t=(.15,6.8,1.6); S_(s,(-.15,-1.15),170,t,'yell',R=s.aim(t,.52)); gunhand(s); C_(s,'dad',(1.15,-.55),172,t,0,.1,**UPC); W_(s,(-1.45,-.75),170,t)
def doll(s):
    O6.opened(); y=O6.HY; C_(s,'dad',(-.55,y+1.1),-10,(0,-5,1.5),0,.35,f=.9); C_(s,'mum',(2.0,y+1.6),10,(0,-5,1.5),0,.35,f=.9,**HOLDC); C_(s,'teen',(-2.3,y+1.9),0,(0,-5,1.5),0,.35,f=.9,z=.45); C_(s,'kid',(-1.45,y+1.0),-5,(0,-5,1.5),0,.1,f=.95,**UPC)
    S_(s,(.75,-.55),172,(0,8,1.6),R=REST); W_(s,(-.65,-.6),178,(0,8,1.6))
# ------------------------------------------------------------------ on the lawn
def lawn26(eat=0): O6.opened(eat)
def good26(n):
    def f(s):
        lawn26()
        if n==0: S_(s,(-.60,-.05),50,(1.5,4,1.6)); C_(s,'dad',(.68,.0),-40,(.3,6,1.6),.25,.5)
        else: S_(s,(-.05,0),16,(.5,-4,1.5),'talk'); W_(s,(-.95,.5),30,(0,0,1.5))
    return f
def mailm(s,n=16): a=s.A['mum']; g=(V(a.crab.grip('l'))+V(a.crab.grip('r')))/2; s.PT['stk']=tuple(g+V((0,0,.12))); O6.stack(Tr(g+V((0,-.03,-.03)))@Rz(a.d['yaw']),n,1.25)
def lady(n):
    def f(s):
        lawn26(); S_(s,(-.55,-.05),54,(.6,-.1,1.2) if n!=3 else (.55,-.2,1.0),'calm' if n!=2 else 'talk'); C_(s,'mum',(.66,-.05),-36,(-.5,-.1,1.5),.25 if n!=2 else 0,.4,f=.84,**HOLDC); mailm(s); n==0 and W_(s,(-1.45,.55),58,(.5,0,1.3))
    return f
READ=dict(R=H((.10,.34,-.10),(-.2,1,.5),(0,0,1),30),L=H((.14,.34,-.12),(-.2,1,.5),(0,0,1),20))
def letterin(s,k=1.15,tilt=-28): c=mid(s,'w'); y=s.A['w'].d['yaw']; O6.envelope(Tr(c+V((0,0,.05)))@Rz(y+180)@Rx(tilt),k); s.PT['env']=tuple(c+V((0,0,.05)))
def reads(n):
    def f(s):
        lawn26()
        if n==0: W_(s,(-.50,0),30,(-.3,-.45,1.15),'calm',**READ); letterin(s); S_(s,(.62,.15),-10,(3,-3,1.4),'calm')
        if n==1: W_(s,(0,0),10,(.05,-.5,1.1),'wide',**READ); letterin(s)
        if n==2: W_(s,(-.50,0),60,(.6,.1,1.55),'calm',**READ); letterin(s); S_(s,(.62,.10),-14,(1.5,-4,1.5),'calm')
    return f
def saying(wf='calm',sf='talk',wl=None,sl=None): 
    def f(s): lawn26(); W_(s,(-.60,0),38,wl or (.5,-.1,1.5),wf,**READ); letterin(s); S_(s,(.62,-.02),-42,sl or (-.5,-.1,1.4),sf)
    return f
def noodlein(s,q,side='r',n=18,l=.42):
    """a claw full of the front of the house"""
    import melt; g=V(s.A[q].crab.grip(side)); rg=np.random.default_rng(len(q)); melt.tubes([np.array([(g.x+a+.075*math.tanh(2.5*t)+.012*math.sin(5*t+i),g.y-.03+b,g.z+.05-e*abs(t)**1.6) for t in np.linspace(-1,1,30)]) for i,(a,b,e) in enumerate((rg.uniform(-.03,.03),rg.uniform(-.05,.05),l*rg.uniform(.5,1.)) for _ in range(n))],.013)
EATR=dict(r=dict(q=(-.45,-.50,1.0),d=(.1,-.3,1),open=.2))
def isthat(s): lawn26(); PK.pile((.05,-.15),.42,.22,300,.013,2,4,0.); C_(s,'kid',(-.52,.10),38,(.4,-.1,1.),.3,.15,f=1.0,r=dict(q=(-.1,-.6,.45),d=(.3,-1,-.3),open=.5)); C_(s,'mum',(.68,.25),-34,(-.5,0,.8),.25,.4,f=.84)
def eats(s):
    O6.opened(1); PK.pile((0,.25),1.10,.42,1100,.0145,9,5,0.); L=(0,-.2,.8)
    for q,at,yaw in(('dad',(.55,1.25),-12),('mum',(-.72,1.25),14),('teen',(1.42,.35),-42),('kid',(-1.25,.20),36)): C_(s,q,at,yaw,(at[0]*.3,-4,1.5) if q=='dad' else L,.9 if q!='dad' else .3,.2,f=.86,**EATR); noodlein(s,q)
def pays(n):
    def f(s): lawn26(); S_(s,(-.58,-.05),52,(.6,0,1.3),'talk' if n==0 else 'calm'); C_(s,'dad',(.68,.0),-38,(-.5,-.1,1.5),.3 if n else 0,.45,**EATR); noodlein(s,'dad')
    return f
def street26(x=0): SL.grass(); LO.flat(-60,-30,60,1.3,.003,'HsPath','walk25'); [LO.flat(i*1.6-.01,-30,i*1.6+.01,1.3,.006,'PkG','wslab') for i in range(-12,13)]; SL.home(-5.2+x,10.,w=6.2); SL.home(4.6+x,11.5,w=6.6,mt='HsPapB',boards=0,roof='PkK',dmt='PkPaper'); HO.tree((-.6+x,13),1.9); HO.picket(-12,12,3.2)
def away(s): street26(); W_(s,(-.48,0),66,(5,-1,1.5),'talk',clip='37_01',t0=.9,**READ); letterin(s); S_(s,(.52,-.1),70,(5,-1,1.5),'talk',clip='37_01',t0=.62)
def thumb(sf='talk',wf='calm',wl=None,sl=None):
    def f(s): street26(1.5); W_(s,(-.55,0),30,wl or (.5,-.3,1.5),wf,**READ); letterin(s); S_(s,(.55,-.02),-40,sl or (-.35,-.4,1.1),sf)
    return f
def address(s):
    """her thumb is on the name"""
    cube((0,1.,0),(60,.1,60),'PkS','dk',bevel=0); O6.envelope(Ry(-3)@Matrix.Scale(9,4),1.,0); g=PK.root('fwd',Ry(-3)); cube((.10,-.06,-.14),(1.62,.01,.74),'PkPaper','fwp',g,bevel=0); rods([((.10+a*.81,-.07,-.14+b*.37),(.10+c*.81,-.07,-.14+d*.37),.010) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','fwe',5,g)
    words('FORWARD TO',(-.02,-.085,.38),.15,'PkInkR',parent=g); words('22 TIDE STREET',(.10,-.075,-.25),.20,'PkInk',parent=g); words('CRANBERRY HILLS',(.10,-.075,-.43),.10,'PkInk',parent=g); cube((.1,-.075,.06),(1.1,.006,.10),'PkK','nm',g,bevel=0); ball((-1.05,-.20,.06),(3.2,.30,.37),'PkPaper','thumb',None,48,rot=(0,-.05,0)); ball((.34,-.31,.125),(.24,.04,.16),'PkPaper','nail',None,30,rot=(0,-.05,0)); s.PT['c']=(0,0,0)
# ------------------------------------------------------------------ the cover
def cover(s):
    SL.holed(0,-4,4,6,(0,1.10),1.02,1.02,'HsPapB',seed=5); cube((0,3,2),(12,.1,8),'PkK','cbk',bevel=0); S_(s,(-.02,.62),0,(0,-6,1.5),'stern',R=GUNUP); gunhand(s); W_(s,(-.66,.95),8,(0,-6,1.5)); C_(s,'dad',(.68,.95),-8,(0,-6,1.5),0,.4); C_(s,'kid',(.42,.35),-6,(0,-6,1.3),0,.1,f=.62)
