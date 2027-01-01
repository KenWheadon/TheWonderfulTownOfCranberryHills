"""bern.py : Chez Bernard for FLOPPY BUSINESS: the room, its price board, and the people who are not in chapter 15.
s Shrimp Detective, w the waiter (Duck Machine's), b Bernard (new), g Gold Suit Man (Business Is Good's), who loses parts. We look towards +Y. Shrimp Detective sits on the left, the staff stand on the right."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,subway as W,base,melt
from subway import Tr,Rx,Ry,Rz,box,quad,board,rods,ball
from scenes import *
import film as _F
pi=math.pi; TB=(-.35,0); H_=.76
# ------------------------------------------------------------------ people
def waiter():
    """Chez Bernard's waiter, from Duck Machine's resto.py"""
    import folk as FO,crowd as CR
    from people import shape,cloth,mat
    from setpieces import curves
    h=FO.Folk(dict(CR.base,shape={**shape('caucasian',.75,'average','average',.5),'head/head-oval':.6,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'neck/neck-scale-vert-incr':.4,'chin/chin-prominent-incr':.3},skin='skin_old_caucasian_male.jpg',eye_colour='eyes_ice.png',eyebrows='eyebrows_eyebrow008',hair='hair_short02',base={'eyebrows-left-up':.45,'eyebrows-right-up':.45,'eye-left-slit':.45,'eye-right-slit':.45,'mouth-depression':.35},dress=[('outfit_toigo_suit_with_jacket_and_bowtie',None,None),('shoes_shoes01',cloth((.015,.015,.017),rough=.35),None)])); CR.finish(h); FO.grey_hair(h,(.10,.10,.10),(.62,.61,.59))
    mc=h.sk_mouth; rng=random.Random(2); L=[]
    for i in range(260):
        sd=rng.choice((-1,1)); o=rng.random(); a=rng.uniform(-.004,.005); q=[]
        for u in np.linspace(0,1,9): q.append((sd*(.004+.046*u*(.45+.55*o)),mc.y-.010-.004*math.sin(u*pi)+.020*u*u,mc.z+.0155+a*(1-u*.9)-.007*math.sin(u*pi*.8)+.017*u**4*(.45+.55*o)))
        L.append((q,False))
    h.weld('tache',curves(L,.0011,mat('PkKtache',(.02,.02,.02),.5),'tache',1),'Head'); return h
def bernard():
    """the owner, who is never seen in Duck Machine: a big man in kitchen whites and a very tall hat"""
    import noise as NO
    h=NO.man('african',.6,'max','skin_middleage_african_male.jpg',None,'outfit_male_worksuit01',(.90,.90,.88),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-round':.6},shoes=(.02,.02,.02)); sk=h.sk; r=sk['w']+.012; z=sk['top']-.05; mt=PK.m('PkPaper')
    a=base.lathe([(r,0),(r+.004,.075),(r+.002,.08),(0,.08)],mt,36,'hatband',cap=False); b=base.lathe([(r-.002,.07),(r+.028,.13),(r+.042,.27),(r+.055,.33),(r+.02,.40),(0,.42)],mt,36,'hatpuff')
    for o in(a,b): o.location=(0,sk['y'],z)
    bpy.context.view_layer.update(); h.rigid('Head',[a,b],'hat'); return h
LOST=dict(gold=(),gold1=('armL',),gold2=('armL','armR'),gold3=('armL','armR','legL'),goldh=('armL','armR','legL','legR','body'))
_make=_F.Set.make
def make(s,who):
    if who=='waiter': return waiter()
    if who=='bernard': return bernard()
    if who in LOST:
        import man; return man.man(lost=LOST[who])
    if who=='goldloose': import man; h=man.man(lose='armL'); return h
    return _make(s,who)
_F.Set.make=make
# ------------------------------------------------------------------ the room
def price(lines,at=(.10,2.90,1.98),w=2.2,h=1.30,size=.41,**k): return board(lines,at,w,h,size,bg='PkK',ink='PkPaper',name='price',**k)
SP=['SPAGHETTI',('$4,000',1.45)]; FREE=['SPAGHETTI',('FREE',1.6)]; HAM=['HAM',('$12',1.6)]
def table(at,r=.46,name='tb'):
    x,y=at; L=[base.lathe([(0,H_),(r,H_),(r+.012,H_-.015),(r+.035,H_-.20),(r+.05,H_-.34)],PK.m('PkPaper'),48,name+'cloth',cap=False),base.lathe([(.30,0),(.30,.03),(.05,.05),(.045,H_-.02)],PK.m('PkK'),24,name+'leg',cap=False)]
    for o in L: o.location=(x,y,0)
    return L
def chair(at,yaw,name='ch'):
    g=PK.root(name,Tr((*at,0))@Rz(yaw)); c=PK.cube; c((0,0,.45),(.42,.42,.05),'SbDark',name+'s',g); c((0,.20,.74),(.40,.035,.42),'SbDark',name+'b',g)
    for a in(-1,1):
        for b in(-1,1): c((a*.18,b*.18,.22),(.035,.035,.45),'SbDark',name+'l',g)
    return g
def plate(at,k=1.,name='bagplate'): o=base.lathe([(0,.006),(.09*k,.006),(.145*k,.022),(.15*k,.024),(.145*k,.016),(.08*k,0),(0,0)],PK.m('SbEdge'),40,name,cap=False); o.location=at; return o
def noodle(P,rad=.008,n=40):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float); return melt.tubes([CubicSpline(np.linspace(0,1,len(P)),P)(np.linspace(0,1,n))],rad)
def room(lines=SP,extra=1,main=1,tables=((-3.0,1.7),(3.1,1.75)),chairs=1):
    quad([(-6,-9,0),(6,-9,0),(6,3,0),(-6,3,0)],'SbFloor','floor'); quad([(-6,3,0),(6,3,0),(6,3,4.6),(-6,3,4.6)],'SbHouse','wall'); box(-6,6,2.95,3,0,1.0,'SbSeat','wains'); box(-6,6,2.92,3,1.0,1.07,'SbEdge','dado')
    for sx in(-1,1): quad([(sx*6,-9,0),(sx*6,3,0),(sx*6,3,4.6),(sx*6,-9,4.6)],'SbHouse','wall')
    if lines: price(lines)
    if extra:
        board(['NO','OUTSIDE','FOOD'],(1.92,2.93,1.95),.72,.86,.20,name='rule'); box(-4.75,-3.65,2.90,3,0,2.25,'SbDark','door'); box(-4.83,-3.57,2.93,3,0,2.33,'SbEdge','doorf')
        for x in(2.45,3.35): box(x,x+.80,2.93,3,1.35,2.65,'SbWin','pane'); box(x-.05,x+.85,2.95,3,1.30,2.70,'SbEdge','panef')
    for t in tables:
        table(t,.42,'tbb')
        if chairs: chair((t[0]-.72,t[1]),90); chair((t[0]+.72,t[1]),-90)
    if main: table(TB); chair((TB[0]-.80,TB[1]+.02),90,'chs')
def place(lines=SP,x=(),**k):
    def fn(S):
        S.fires=[]; room(lines,**k)
        for g in x: g(S)
        S.lamp((-1.2,-4.2,3.0),(-.2,.2,1.1),130,2.0)
    return fn
# ------------------------------------------------------------------ who stands where
LT=H((.10,.36,-.20),(-.2,1,.0),(0,0,-1),16)
def det(look=(1.,0,1.6),f='calm',R=LT,L=LT,aim=None,k='s',at=None,tail=False):
    """at his table, on the left"""
    def g(S):
        x,y=at or (TB[0]-.74,TB[1]+.02); S.sit(k,'shrimp',Tr((x,y,0))@Rz(90),0,y=.0,z=.60,look=look,R=S.aim(aim,.50) if aim else R,L=L,face=E(f),feet=((.10,-.34,0),(.10,-.34,0)),tail=tail)
        if aim: S.shoot(k)
    return g
def wai(at=(.78,.12),yaw=-78,look=(-1.05,0,1.25),f='calm',R=REST,L=REST,**k): return walk('w','waiter',at,yaw,look,f,R=R,L=L,**k)
def ber(at=(1.45,.35),yaw=-60,look=(-.3,-1,1.4),f='calm',R=REST,L=REST,**k): return walk('b','bernard',at,yaw,look,f,R=R,L=L,**k)
def gold(who='gold',at=(-2.6,-.4),yaw=35,look=(0,-4,1.6),f='joy',R=REST,L=REST,z=0,**k): return walk('g',who,at,yaw,look,f,R=R,L=L,z=z,**k)
def heap(at=(-.35,0),R=.95,h=1.05,n=1500,seed=3,meat=9): return lambda S:PK.pile(at,R,h,n,.0135,meat,seed=seed)
def pt_(**k): return lambda S:S.PT.update(k)
def arm(M,hide=True): return limb('armL',M)
def limb(k,M,z=1.,on=None):
    """a part that came off (armL, armR, legL, legR): built with a man of its own, far away, then put at M: the ham end at the origin, the hand or the foot towards +X, the toes up. z: size. on: the height of what it lies on"""
    def g(S):
        import man,actor as X; h=man.man(lose=k); q_=H((.24,.03,-.52),(.0,.05,-1),(-1,.1,0),10); E_={'armR':(q_,None),'armL':(None,q_)}.get(k)
        a=X.Actor(h,'77_02',at=(40,0),yaw=0,t0=2.,time=0.,lean=lambda t:(0,0),plant=True,**(dict(hands=lambda t,a:S.arms(a,*E_)) if E_ else {})); a.bake([1]); man.gone(h,True); bpy.context.view_layer.update(); q=man.freeze(h,k,name='bag'+k)
        P=np.array([tuple(v.co) for v in q.data.vertices]); lo=P[:,2].min(); top=P[P[:,2]>P[:,2].max()-.03].mean(0); leg=k[:3]=='leg'; bot=P[(P[:,2]>lo+.11)&(P[:,2]<lo+.17)].mean(0) if leg else P[P[:,2]<lo+.03].mean(0); d=V(bot-top).normalized()
        if leg: f=V(P[P[:,2]<lo+.05].mean(0)-bot); f=(f-d*f.dot(d)).normalized(); Q=Matrix((d,f.cross(d),f))      # his toes are up
        else: Q=d.rotation_difference(V((1,0,0))).to_matrix()
        q.data.transform(Matrix.Scale(z,4)@Q.to_4x4()@Tr(-V(top))); q.matrix_world=M if on is None else Tr((0,0,on-min((M@v.co).z for v in q.data.vertices)))@M
        for o in h.parts.values(): o.hide_render=True
    return g
def platter(at,a=.36,b=.17,yaw=0):
    """a long black dish, so that a white sleeve shows on a white cloth"""
    def g(S): o=base.lathe([(0,.006),(.80,.006),(.96,.020),(1.,.024),(.96,.014),(.78,0),(0,0)],PK.m('PkK'),56,'bagdish',cap=False); o.matrix_world=Tr(at)@Rz(yaw)@Matrix.Diagonal((a,b,1,1))
    return g
def chart(at=(2.6,2.86,1.80),w=2.3,h=1.7):
    """the price of spaghetti: twelve, twelve, twelve, four thousand, free"""
    def g(S):
        x,y,z=at; box(x-w/2,x+w/2,y,y+.05,z-h/2,z+h/2,'PkPaper','chart'); box(x-w/2-.05,x+w/2+.05,y+.02,y+.06,z-h/2-.05,z+h/2+.05,'PkK','chartf')
        P=[(-1.02,-.52),(-.72,-.50),(-.45,-.54),(-.20,-.50),(.12,.66),(.40,-.74),(1.0,-.74)]; P=[V((x+a*w/2.3,y-.02,z+b*h/1.7)) for a,b in P]; rods([(a,b,.030) for a,b in zip(P,P[1:])],'PkR','bagline',10); [ball(p,.075,'PkR','bagline') for p in P]
        for i in range(1,5): rods([((x-w/2+.05,y-.004,z-h/2+i*h/5),(x+w/2-.05,y-.004,z-h/2+i*h/5),.004)],'SbGrout','cl')
        rods([((x-w/2+.10,y-.01,z-h/2+.08),(x-w/2+.10,y-.01,z+h/2-.08),.012),((x-w/2+.10,y-.01,z-h/2+.08),(x+w/2-.08,y-.01,z-h/2+.08),.012)],'PkK','ax')
    return g
