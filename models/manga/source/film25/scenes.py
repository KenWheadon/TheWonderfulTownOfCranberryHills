"""scenes.py : what stands where in EVERYTHING MUST GO. s Shrimp Detective, w Salandra, g Granny, b the man who sells garages, q and r the robbers, n the man whose table it is, c Chief Eel.
At home Salandra is on the left and he is on the right. At every sale they come from the left and whoever sells is on the right. From the pole on they walk to the right, as the arrow says."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes24b import *
import sale25 as SL,family24 as FY,revolver as RV
def N_(s,k,w,at,yaw,look=None,face='calm',**q):
    a=who(s,k,w,at,yaw,look=look or front_(at,yaw),face=face,**{**dict(R=REST,L=REST,tail=False),**q})
    if w=='barker':      # a plain grey suit, so that nobody takes him for a robber: they have the stripes
        for n,o in a.p.parts.items():
            if n.startswith('outfit'): o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(PK.m('PkS'))
    return a
GUNUP=H((.14,.42,.10),(0,.25,1),(-1,0,0),60)
GUNLOW=H((.14,.42,-.04),(0,.25,1),(-1,0,0),60)
def tagged(s,k=.30,d=(.05,-.06,-.02),tilt=0):
    """the tag hangs on the gun in his right hand"""
    g=s.A['s'].grip('Right',0).translation; c=g+V(d); FY.guntag(Tr(c+V((.0,-.05,-.10)))@Ry(70+tilt)@Matrix.Scale(k,4)); s.PT['tag']=tuple(c+V((0,-.05,-.10)))
def gunhand(s): s.shoot('s')
def socks(s,*K_):
    """their shoes are off: what is left is white"""
    for k in K_:
        for n,o in s.A[k].p.parts.items():
            if n.startswith('shoes'): o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(PK.m('PkPaper'))
def pair(at,yaw=0,k=1.,mt='PkK'):
    """a pair of shoes that nobody is in, soles down"""
    g=PK.root('pair',Tr(at)@Rz(yaw)@Matrix.Scale(k,4)); [(ball((x,-.05,.045),(.095,.20,.085),mt,'psh',g,18),ball((x,.055,.05),(.085,.13,.10),mt,'psh',g,18)) for x in(-.055,.055)]; return g
# ------------------------------------------------------------------ what Salandra has bought so far
WL=dict(R=H((.20,.34,-.06),(-.2,1,.2),(0,0,1),14),L=H((.20,.34,-.06),(-.2,1,.2),(0,0,1),14))
def load25(s,n=1):
    """1 a lamp, 2 and a vase, 3 and the table they stand on"""
    c=mid(s,'w'); y=s.A['w'].d['yaw']; B=Tr(c)@Rz(y)
    if n<3: SL.smalllamp(B@Tr((-.09 if n>1 else 0,-.02,.02)),1.05); n>1 and SL.vase_(B@Tr((.14,-.02,.02)),.95)
    else:
        M=B@Tr((0,-.16,.04)); g=PK.root('ctab',M); cube((0,0,.02),(1.10,.50,.04),'PkWood','ctt',g,bevel=.01); rods([((x*.50,y_*.20,.0),(x*.50,y_*.20,-.50),.022) for x in(-1,1) for y_ in(-1,1)],'PkWood','ctl',10,g); SL.smalllamp(M@Tr((-.34,0,.045)),1.); SL.vase_(M@Tr((.34,0,.045)),1.)
# ------------------------------------------------------------------ night
def awake(s): home24(1)(s); couchsit(s,'s','shrimp',.30,dict(blink=.12),(.2,-.6,1.15),R=TAGH,L=LAPH,at=HC); g=s.A['s'].grip('Right',0).translation; FY.guntag(Tr(g+V((-.02,-.05,.05)))@Rz(-10)@Matrix.Scale(.24,4))
def whatdo(wf='talk',sf='calm',wl=None,sl=None,tag=1):
    def f(s):
        home24(1)(s); couchsit(s,'w','salandra',-.40,wf,wl or (.5,-.1,1.25),at=HC); couchsit(s,'s','shrimp',.40,sf,sl or (-.5,-.3,1.25),R=TAGH if tag else None,at=HC)
        if tag: g=s.A['s'].grip('Right',0).translation; FY.guntag(Tr(g+V((-.02,-.05,.05)))@Rz(-10)@Matrix.Scale(.24,4))
    return f
def table_(s): FY.lawn(s)
# ------------------------------------------------------------------ eight o'clock
def saturday(s):
    SL.street_(s); [PK.sign((x,3.6,0),['GARAGE','SALE'],1.5,.85,.75,'PkPaper','PkInk',0,y,.34) for x,y in((-7.2,8),(1.7,0),(10.4,-8))]; W_(s,(-.72,-2.9),178,(0,8,2.0)); S_(s,(.30,-2.9),182,(0,8,2.0))
def bend(s):
    SL.grass(); SL.home(1.5,6.5,w=6.2); HO.tree((-4.6,8.5),1.2); S_(s,(.45,0),-58,(-.35,-.35,.05),'stern',lean=(42,0),R=H((.16,.30,-.36),(0,.6,-.8),(0,0,-1),30),L=HIP); W_(s,(-1.35,.35),55,(.1,-.1,.7),'calm')
def ants(s): LO.flat(-9,-9,9,30,0,'HsGrass','lawn'); SL.blades(plastic=1)
def plastic(s):
    SL.grass(); SL.home(1.5,6.5,w=6.2); HO.tree((-4.6,8.5),1.2); W_(s,(-.50,0),40,(.5,-.2,1.1),'talk'); S_(s,(.55,-.05),-45,(-.4,-.1,1.55),'squint',lean=(16,0))
# ------------------------------------------------------------------ the first sale: Granny
STUFF=('lamp','books','bear','toaster','clock')
def ground25(x=2.2,Y=7.,**k): SL.grass(); SL.home(x,Y,w=6.4,**k); HO.tree((x-5.6,Y+3),1.3); HO.tree((x+5.4,Y+3.5),1.2)
def sale1(lamp=1,sign=0): ground25(1.4); SL.saletable((.85,.35),STUFF if lamp else (None,)+STUFF[1:],2.2); sign and PK.sign((-2.0,4.4,0),['GARAGE','SALE'],1.9,1.05,2.35,'PkPaper','PkInk',0,6,.42)
def first(s): sale1(sign=1); N_(s,'g','granny',(1.05,1.15),-18,(-.5,-1.2,1.4),'smile'); W_(s,(-1.15,-1.15),140,(.6,.6,1.1)); S_(s,(-.25,-1.25),158,(1.0,1.1,1.3))
def deal(sf='calm',gf='calm',R=None,gun=1,sl=None,gl=None,w=1,lamp=1,wf='calm',kind='granny',base_=sale1,gy=-62,**k):
    """he is on the left of the table, whoever sells is on the right"""
    def f(s):
        base_(lamp) if base_ is sale1 else base_(s); S_(s,(-.62,-.25),68,sl or (.65,-.1,1.35),sf,R=R or (GUNUP if gun else REST)); N_(s,'g',kind,(.72,-.28),gy,gl or ((-.25,-.35,1.25) if gun else (-.6,-.25,1.5)),gf,**k.get('gk',{}))
        if gun: gunhand(s); tagged(s)
        if w: W_(s,(-1.55,.30),70,(.5,0,1.1),wf,**(WL if k.get('load') else {})); k.get('load') and load25(s,k['load'])
    return f
def tagnear(s): cube((0,1.2,0),(9,.1,9),'PkS','dk',bevel=0); g=RV.revolver(0); g.matrix_world=Tr((-.20,.10,.16))@Rz(90)@Matrix.Scale(4.6,4); FY.guntag(Tr((.42,-.16,-.36))@Ry(-6)@Matrix.Scale(1.15,4)); rods([((.10,.0,.10),(.86,-.18,-.38),.010)],'PkK','gts',6); s.PT['c']=(.05,0,-.12)
def walkoff(n=1,sf='calm',wf='talk',wl=None,sl=None,x=2.2,**k):
    """on the way to the next one"""
    def f(s): ground25(x,8.,**k); W_(s,(-.55,0),k.get('wy',34),wl or (.5,-.3,1.5),wf,**WL); load25(s,n); S_(s,(.55,-.05),-36,sl or (-.45,-.2,1.3),sf)
    return f
# ------------------------------------------------------------------ the second: garages
def lot25(near=0):
    SL.grass(); [SL.garage(Tr((x,y,0))@Rz(r),c,1.,p,d) for x,y,r,c,p,d in((-4.4,8.2,10,1,'$90','PkPaper'),(.3,9.4,0,2,'$150','PkR'),(6.1,8.6,-10,1,'$85','PkPaper'),(-9.2,15,8,3,'$210','PkPaper'),(8.9,16,-8,2,'$140','PkPaper'),(-.6,18,0,1,'$95','PkPaper'))]
def second(s): lot25(); W_(s,(-1.35,-.6),176,(0,9,1.9)); S_(s,(-.40,-.6),182,(0,9,1.9)); N_(s,'g','barker',(1.45,1.1),-25,(-.4,-1.5,1.5),'talk',R=H((.42,.16,.10),(1,.2,.3),(0,-1,0),6)); PK.sign((2.9,3.9,0),['GARAGE','SALE'],1.7,.95,1.1,'PkPaper','PkInk',0,-8,.38)
def twocar(s): lot25(); N_(s,'g','barker',(.55,-.2),-45,(-.6,-.5,1.45),'talk',R=H((.40,.10,.30),(.9,-.3,.4),(0,-1,0),6)); S_(s,(-.60,-.35),125,(.3,8,1.9),'calm')
def smaller(s): lot25(); S_(s,(-.55,-.1),60,(.6,-.2,1.5),'talk'); N_(s,'g','barker',(.65,-.1),-60,(-.5,-.2,1.5),'calm'); W_(s,(-1.5,.5),60,(.5,0,1.3))
def onebike(s): lot25(); SL.garage(Tr((.12,-.35,0)),1,.33,'$9'); S_(s,(-.85,.05),42,(.1,-.3,.6),'squint',lean=(14,0)); N_(s,'g','barker',(1.05,.05),-42,(-.7,0,1.5),'happy',R=H((.10,.40,-.20),(-.2,.8,-.3),(0,0,1),10))
def lots(s): lot25()
def threecar(s): lot25(); W_(s,(-.45,0),30,(.55,-.3,1.4),'talk',**WL); load25(s,2); S_(s,(.62,-.02),-40,(-.3,-.3,1.25),'squint')
# ------------------------------------------------------------------ the third: the robbers
def sale3(s=None,sign=0):
    ground25(1.9,6.5,ajar=1,mt='HsPapB',boards=0,roof='PkK',dmt='PkPaper'); sign and F.board((-2.35,4.8,2.5),[('EVERYTHING',.34),('MUST GO',.34)],6,mt='PkPaper',ink='PkInkR'); SL.couchoff((3.7,2.3),-12); F.bookcase(Tr((-4.2,4.6,0))@Rz(8),4,8)
def third(s): sale3(sign=1); SL.saletable((.95,.9),('frame','toaster','box','clock'),2.0,mt='PkWood',tags=1); N_(s,'q','burglar0',(1.15,1.62),-20,(-.4,-1.,1.4),'calm'); rob(s,'r',1,(2.55,4.6),-20); cube((2.38,4.12,1.18),(.60,.40,.44),'PkS','tv',bevel=.03); cube((2.34,3.91,1.18),(.48,.02,.32),'PkK','tv',bevel=.01); W_(s,(-1.20,-1.15),142,(.6,.6,1.1),**WL); load25(s,2); S_(s,(-.25,-1.2),160,(1.1,1.5,1.4))
def whose(sf='calm',qf='calm',gun=0,sl=None,ql=None,w=1):
    def f(s):
        sale3(); S_(s,(-.60,-.2),64,sl or (.65,-.2,1.5),sf,R=GUNUP if gun else REST); N_(s,'q','burglar0',(.68,-.22),-62,ql or ((-.25,-.35,1.25) if gun else (-.6,-.2,1.5)),qf); gun and (gunhand(s),tagged(s))
        if w: W_(s,(-1.55,.4),70,(.5,0,1.3),**WL); load25(s,2)
    return f
def mytable(s): sale3(); N_(s,'n','loudlook',(1.90,5.25),-8,(-.6,-1,1.3),'yell',R=H((.14,.50,.16),(0,1,.1),(0,0,-1),50,point=1)); W_(s,(-.75,-.2),150,(1.8,5,1.5),'calm',**WL); load25(s,3)
def receipt(s):
    sale3(); W_(s,(-.10,0),12,(.5,-4,1.5),'talk',R=H((.15,.36,.03),(-.1,.5,1),(0,-1,0),50),L=WL['L']); g=s.A['w'].grip('Right',0).translation; cube(tuple(g+V((0,-.03,.13))),(.11,.004,.27),'PkPaper','rcp',bevel=0); [cube(tuple(g+V((0,-.034,.22-.03*i))),(.07,.003,.008),'PkK','rcp',bevel=0) for i in range(6)]
# ------------------------------------------------------------------ the pole
def town25(x=0): SL.grass(); LO.flat(-60,-30,60,1.3,.003,'HsPath','walk25'); [LO.flat(i*1.6-.01,-30,i*1.6+.01,1.3,.006,'PkG','wslab') for i in range(-12,13)]; SL.home(-7.4+x,10.,w=6.2); SL.home(4.6+x,11.5,w=6.6,mt='HsPapB',boards=0,roof='PkK',dmt='PkPaper'); HO.tree((-1.75+x,14),2.15)
def thepole(s): town25(); SL.pole(1.,(.35,.9),rows=17,z1=4.4); W_(s,(-1.25,-.75),150,(.35,.9,2.6),**WL); load25(s,3); S_(s,(-.02,-.95),176,(.35,.9,3.0))
def peel(full,h,face='stern',seed=3,hand=.30,up=1.62):
    """one sheet less"""
    def f(s):
        town25(); SL.pole(full,(.10,.45),rows=12,z1=3.3,seed=seed); q=SL.PR+.25*full; S_(s,(.10+q+.58,.30),-78,(.10+q*.5,.2,up),face,R=W((.10+q+.10,.10,up-.10),(-1,.1,.3),(0,1,0),40),L=H((.34,.30,.16),(.5,.6,.6),(0,0,1),14)); SL.loose((.10+q+.02,.02,up+.02),.36,(0,18,-8),seed); W_(s,(-1.05,.15),62,(.5,.3,1.4),'calm')
        r=random.Random(seed); [SL.loose((.9+r.uniform(-.7,1.1),-.3+r.uniform(-.5,.4),r.uniform(.25,2.2)),r.uniform(.24,.34),(r.uniform(-50,50),r.uniform(-60,60),r.uniform(-40,40)),seed*10+i) for i in range(3+4*h)]; SL.heap((.95,-.25),.34+.20*h,.10+.13*h,30+28*h,seed)
    return f
def sheet_(kind):
    T_=dict(sale=[('FOR SALE',.185,.47,1),('ONE CAT',.150,-.43,0),('HARDLY USED',.085,-.57,0)],found=[('FOUND',.245,.45,1),('ONE CAT',.150,-.50,0)],lost=[('LOST',.27,.45,1),('ONE CAT',.150,-.50,0)])[kind]
    def f(s): cube((0,.5,0),(9,.1,9),'PkG','dk',bevel=0); r=random.Random(len(kind)); SL.sheets([(SL.lay((sx*r.uniform(.95,1.55),.10+.05*i,r.uniform(-.7,.7)),(0,r.uniform(-16,16),0)),.62,i+50) for i in range(4) for sx in(-1,1)]); SL.poster(Ry(dict(sale=3,found=-4,lost=2)[kind]),T_,pic=-.02); s.PT['c']=(0,0,0)
    return f
def confess(k,sf='stern',wf='calm'):
    def f(s): town25(); SL.pole(.35,(1.75,1.2),rows=12,z1=3.3); S_(s,(.52,0),-30,(-.1,-.9,1.25) if k=='s' else (-.5,-.1,1.5),sf,**SHEETH); held_sheet(s,'s',big=.44); W_(s,(-.55,.05),38,(.4,-.3,1.4),wf); SL.heap((1.5,.5),.8,.42,90)
    return f
def thinner(s): town25(); SL.pole(.0,(.25,.9),z1=4.2); SL.heap((.35,.55),1.75,1.02,420,8); S_(s,(.95,-.05),200,(.25,.9,1.7),'tired',R=REST,L=REST,z=.25); W_(s,(-1.55,-.95),140,(.3,.8,1.6),**WL); load25(s,3)
LAST=[('YARD SALE',.150,.50,0),('LAMP',.100,.30,0),('VASE',.100,.16,0),('SPAGHETTI GUN',.100,.00,0),('HALF OFF',.150,-.19,1)]
def lastsheet(s): rods([((0,.52,-4),(0,.52,4),.50)],'PkWood','pole',60); r=random.Random(3); rods([((.50*math.cos(a),.52+.50*math.sin(a),z),(.515*math.cos(a),.52+.515*math.sin(a),z),.008) for a,z in((r.uniform(pi+.15,2*pi-.15),r.uniform(-1.6,1.6)) for _ in range(90)) if abs(math.cos(a))>.0],'PkK','pstap',5) if 1 else 0; SL.poster(Tr((0,-.03,0))@Ry(2),LAST,1.05,1.40,None,1); s.PT['c']=(0,0,0); cube((0,9,0),(60,.1,60),'PkPaper','sky',bevel=0)
def atlast(w_=0,sf='talk',wf='calm'):
    def f(s):
        town25(); SL.pole(0,(.0,.55)); SL.poster(Tr((.0,.34,1.58))@Matrix.Scale(.40,4),LAST,1.05,1.40,None,1); W_(s,(-.72,.0),40,(0,.3,1.55) if not w_ else (.6,-.1,1.5),wf); S_(s,(.72,.0),-40,(0,.3,1.55),sf,R=H((.05,.46,.06),(.1,1,.1),(0,0,-1),50,point=1) if not w_ else REST)
    return f
pi=math.pi
# ------------------------------------------------------------------ an arrow is a straight line
def setoff(s): town25(3.2); SL.pole(0,(-1.55,.75)); SL.poster(Tr((-1.55,.54,1.75))@Matrix.Scale(.46,4),LAST,1.05,1.40,None,1); S_(s,(.55,.1),90,(6,.1,1.5),'stern',clip='37_01',t0=.62); W_(s,(-.72,.25),88,(6,.2,1.5),clip='37_01',t0=.9,**WL); load25(s,3); HO.picket(-.05,6,1.95)
def fence(s): SL.grass(); SL.home(-1.5,7.5,w=6.4); HO.tree((4.4,9),1.3); HO.picket(-4,4,.25); S_(s,(.85,.55),92,(6,.5,1.5),'stern',z=.42,lean=(6,0)); W_(s,(-.60,.55),88,(6,.5,1.5),'calm',z=.12,**WL); load25(s,3)
def paddling(s): SL.grass(); SL.home(1.5,7.5,w=6.4,mt='HsPapB',boards=0,roof='PkK',dmt='PkPaper'); SL.pool((.35,.3),1.35); S_(s,(.85,.25),90,(6,.3,1.5),'stern',clip='37_01',t0=.62); W_(s,(-.25,.35),88,(6,.3,1.5),'calm',clip='37_01',t0=.9,**WL); load25(s,3); SL.splash_((.85,.15,.2),30,4); SL.splash_((-.25,.2,.2),20,7)
WX_=1.35
def wallhouse(hole=0,chimney=1):
    """the side of a house, across their way: we look along the street, so the wall is seen at a slant"""
    SL.grass(); HO.tree((-4.8,8),1.3)
def atwall(s,face='squint',gun=0):
    """the wall stands on the right, square to the way they walk"""
    wallhouse(); cube((WX_+2.,1.4,1.6),(4.,8.,3.2),'HsTrim','wl',bevel=0); [cube((WX_-.01,1.4,z),(.02,8.,.022),'PkG','wlb',bevel=0) for z in np.arange(.3,3.1,.30)]; cube((WX_+1.6,1.4,3.22),(4.9,8.7,.16),'HsCab','wlr',bevel=0); cube((WX_-.05,3.6,1.7),(.08,1.2,1.2),'PkK','wlw',bevel=0); cube((WX_-.04,3.6,1.7),(.06,1.42,1.42),'HsTrim','wlw',bevel=0)
def nostop(s): atwall(s); S_(s,(.35,.1),90,(3,.1,1.5),'squint'); W_(s,(-.85,.2),88,(3,.1,1.5),**WL); load25(s,3)
def wallbang(s): atwall(s); t=(WX_,.10,1.28); S_(s,(-.02,.18),90,t,'yell',R=s.aim(t,.52)); gunhand(s); s.PT['hit']=t; W_(s,(-1.25,.55),88,(3,.1,1.5),**WL); load25(s,3)
# ------------------------------------------------------------------ the Chief's dinner
DT=(.55,.25)
def dining(hole=1):
    """his dining room. The hole is in the left part of the back wall"""
    LO.flat(-9,-9,9,2.7,0,'HsFloor','dfl'); [LO.flat(-9,-9+.45*i-.005,9,-9+.45*i+.005,.002,'PkG','dbd') for i in range(26)]
    if hole: LO.flat(-60,2.75,60,60,-.02,'HsGrass','lawn'); SL.holed(2.7,-4.5,4.5,5.,(-1.25,1.0),.82,1.02,'HsPapB'); HO.tree((-3.2,10.),1.3); HO.picket(-6,3,6.)
    else: cube((0,2.8,2.5),(9,.2,5.),'HsPapB','dwl',bevel=0)
    cube((0,2.68,.06),(.01,.01,.01),'HsTrim','dtr',bevel=0); HO.picture(1.35,1.9,.9,.66) if 0 else cube((1.35,2.66,1.85),(.92,.05,.68),'PkK','dpf',bevel=0); cube((1.35,2.63,1.85),(.78,.05,.54),'PkPaper','dpp',bevel=0); ball((1.35,2.60,1.83),(.40,.02,.20),'PkS','dpe'); ball((1.50,2.59,1.86),(.03,.02,.03),'PkK','dpe')
def supper(s,cf='calm',cl=None):
    HO.table(DT); HO.plate((DT[0],DT[1]-.02,HO.TZ+.004),1,1.); HM.chairsit(s,'c','chief',(DT[0]+.02,DT[1]+.86),0,look=cl or (DT[0]-1.5,0,1.4),face=E(cf),R=H((.16,.36,-.16),(-.1,1,-.1),(0,0,-1),30),L=H((.16,.36,-.16),(-.1,1,-.1),(0,0,-1),30)); ball((DT[0]+.02,DT[1]+.60,.98),(.20,.05,.30),'PkPaper','nap')
def evening(s): dining(); supper(s,'calm',(-1.2,1.9,1.5)); S_(s,(-1.02,1.85),30,(.4,.9,1.3),'calm'); W_(s,(-1.72,3.35),14,(.4,.9,1.3),**WL); load25(s,3)
def shoes_(s): dining(); supper(s,'talk',(-1.,.6,1.5)); S_(s,(-.95,.55),62,(.5,1.,1.2),'calm')
def inhand(s):
    """he is a guest"""
    dining(); supper(s,'calm',(-.6,.0,1.4)); S_(s,(-.85,-.10),78,(3,-.1,1.5),'calm',R=H((.10,.42,-.02),(0,1,.1),(0,0,1),40),L=REST); g=s.A['s'].grip('Right',0).translation; pair(tuple(g+V((0,-.03,-.13))),72,1.15); socks(s,'s'); W_(s,(-1.95,.35),80,(3,0,1.4),**WL); load25(s,3); socks(s,'w')
def overthere(s): dining(); supper(s,'talk',(-.9,-.6,1.4)); 
def arrowisnt(s): dining(hole=0); S_(s,(0,0),38,(3,-.6,1.5),'stern')
def outagain(s):
    """from the other side: another wall, another hole"""
    SL.grass(); SL.holed(2.4,-3.4,3.4,3.1,(-.2,1.02),.86,1.04,'HsTrim',lines=1); cube((0,2.3,3.18),(7.4,.9,.16),'HsCab','orf',bevel=0); cube((0,5,1.5),(7,.1,3.2),'PkK','odk',bevel=0); SL.bites(2.2,(-.2,1.1),.8,1.,110); s.PT['hole']=(-.2,2.3,1.1)
# ------------------------------------------------------------------ the last lawn
def onlawn(s,face='squint',look=(.2,-.6,.0)): SL.grass(); HO.tree((-3.6,9.),1.3); HO.picket(-9,9,7.); S_(s,(.35,0),-20,look,face); socks(s,'s'); W_(s,(-.75,.35),30,(.3,-.1,1.4),**WL); load25(s,3)
def feet(s): SL.grass(); S_(s,(0,0),0,(0,-3,1.4)); socks(s,'s'); r=random.Random(3); SL.blades(900,0,1.1,4,(.05,.13),.9); [setattr(o,'location',(0,-.35,0)) for o in bpy.data.objects if o.name.startswith('blade')]; s.PT['c']=(0,-.02,.10)
def putting(n):
    """table, lamp, vase: each where he remembers it"""
    def f(s):
        SL.lawnday(1,n>0,n>1,0,house=0); HO.picket(-9,9,7.); HO.tree((-3.6,9.),1.3); y=SL.TY+.72
        if n==0: W_(s,(-1.55,SL.TY),90,(0,SL.TY,.8),'calm',lean=(16,0),R=W((-1.24,SL.TY-.2,.80),(1,0,0),(0,0,1),20),L=W((-1.24,SL.TY+.2,.80),(1,0,0),(0,0,1),20)); S_(s,(1.55,SL.TY),-90,(0,SL.TY,.8),'calm',lean=(16,0),R=W((1.24,SL.TY+.2,.80),(-1,0,0),(0,0,1),20),L=W((1.24,SL.TY-.2,.80),(-1,0,0),(0,0,1),20)); s.PT['c']=(0,SL.TY,.85)
        if n==1: a=SL.LAMPAT; W_(s,(a[0]-.15,y+.05),10,(a[0],a[1],1.1),'calm',R=W((a[0]-.04,a[1]+.06,1.02),(0,-1,0),(1,0,0),50),L=REST); s.PT['c']=(a[0],a[1],1.05)
        if n==2: a=SL.VASEAT; S_(s,(a[0]+.12,y+.05),-10,(a[0],a[1],.95),'calm',R=W((a[0]-.06,a[1]+.08,.98),(.2,-1,0),(1,0,0),44),L=REST); s.PT['c']=(a[0],a[1],.95)
    return f
def onemore(s): SL.lawnday(house=0); s.PT['c']=(0,1.,.92); HO.picket(-9,9,12.)
ST_=(1.22,-.45)
def steps(s): SL.lawnday(); S_(s,(1.05,-1.35),172,(.1,1.2,1.0),'squint',clip='37_01',t0=.62); socks(s,'s'); W_(s,(-1.75,1.7),60,(1.,-1.2,1.4))
def looksup(s): SL.grass(); HO.picket(-9,9,7.); HO.tree((-3.6,9.),1.3); S_(s,(0,0),0,(.1,-5,2.1),'wide')
def thishouse(s): SL.lawnday(); S_(s,ST_,196,(.2,7,2.4),'calm'); socks(s,'s')
# ------------------------------------------------------------------ the cover
def cover(s):
    SL.saletable((.0,.30),('lamp','toaster','bear','clock','vase'),2.5,.7,.80,tags=1); W_(s,(-.62,.95),8,(-.3,-8,1.5),'calm',R=H((.24,.32,.12),(0,.5,1),(-1,0,0),40),L=HIP); SL.smalllamp(Tr(s.A['w'].grip('Right',0).translation+V((0,-.05,-.05))),1.1); S_(s,(.52,.95),-8,(.2,-8,1.5),'stern',R=GUNUP); gunhand(s); tagged(s,.36)
