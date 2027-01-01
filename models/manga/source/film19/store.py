"""store.py : A Reasonable Amount of Furniture, for ink: the building, the one-way floor, the show rooms, the warehouse, and the furniture. Metres, Z up, people face -Y, we look towards +Y.
building() the outside, hall() the floor inside, arrow() and trail() the way through, showroom() three walls and no fourth, books() forty copies, bed(), stand() and alarm() the clock, warehouse() the racks, flatpack() the table that somebody took apart,
couch() the one they love, oldcouch() their own, trolley(n) what they have chosen so far, till() the cash desk, card() the credit card, board() a sign that is meant to be read. home(), front() and emptyroom() are their house with nothing in it."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,shop as SH,lot as LO,house as HO,home18 as HM,corner as CO,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
# ------------------------------------------------------------------ their house
def front(ajar=1):
    """their house from the street. The door is not quite shut"""
    LO.flat(-30,-20,30,30,-.01,'HsGrass','grass'); LO.flat(-.8,-14,.8,5,.0,'HsPath','path'); [LO.flat(-.8,-9+1.*i,.8,-8.96+1.*i,.004,'HsPapB','slab') for i in range(14)]
    Y=5.; cube((0,Y+2,1.75),(7.6,4,3.5),'HsTrim','wall',bevel=0); [cube((0,Y-.01,z),(7.6,.02,.025),'PkG','board',bevel=0) for z in np.arange(.25,3.4,.27)]
    o=base.mesh('roof',[(-4.3,Y-.45,3.35),(4.3,Y-.45,3.35),(3.0,Y+2,5.3),(-3.0,Y+2,5.3)],[(0,1,2,3)],m('HsCab'),False); cube((0,Y-.45,3.36),(8.6,.10,.16),'HsTrim','gutter',bevel=0); cube((2.0,Y+1.,5.2),(.55,.55,1.3),'HsCab','chim',bevel=0)
    for x in(-2.45,2.45): cube((x,Y-.03,1.75),(1.5,.10,1.35),'HsTrim','wf',bevel=0); cube((x,Y-.07,1.75),(1.3,.08,1.15),'PkK','win',bevel=0); cube((x,Y-.12,1.75),(.06,.04,1.15),'HsTrim','wb',bevel=0); cube((x,Y-.14,1.03),(1.7,.22,.10),'HsTrim','ws',bevel=0)
    cube((0,Y-.03,1.08),(1.20,.10,2.26),'HsTrim','df',bevel=0); cube((0,Y-.07,1.05),(.98,.08,2.1),'PkK','gap',bevel=0); g=root('door',Tr((.49,Y-.13,0))@Rz(38 if ajar else 0)); cube((-.48,0,1.05),(.96,.05,2.08),'HsDoor','leaf',g,bevel=0); ball((-.86,-.05,1.0),.08,'HsSteel','knob',g); cube((0,Y-.5,.06),(1.6,.9,.12),'HsPath','step',bevel=.01)
    HO.picket(-9,9,-1.6,gap=(-1.1,1.1)); HO.tree((-5.8,3.2),1.1); HO.tree((6.2,7.5),1.5); rods([((1.45,-2.0,0),(1.45,-2.0,1.05),.04)],'HsWood','lpost',8); cube((1.45,-2.0,1.15),(.30,.44,.26),'PkR','lbox',bevel=.05)
def bulb(at=(-.10,.15,2.02)):
    x,y,z=at; rods([((x,y,HO.CH),(x,y,z+.13),.008)],'PkK','cord',6); rods([((x,y,z+.05),(x,y,z+.15),.030)],'PkK','socket',14); ball((x,y,z),(.11,.11,.135),'PkPaper','bulb')
def emptyroom(s,night=0,door_=0.,rug=1,marks=0,sides='lr',out=1):
    """the robbers were thorough. marks: where things stood"""
    HO.shellroom(sides,1); HM.wall(); HM.door(door_)
    if out: HM.street(night)
    bulb(); k=.5 if night else 1.; s.lamp((-1.5,-3.2,2.6),(-.5,1,.8),70*k,2.); s.lamp((2.5,-2.5,2.6),(1,1,.8),45*k,2.)
    if rug: HO.rug(at=(-.45,-.15))
    if marks: [LO.flat(x-.06,y-.06,x+.06,y+.06,.004,'HsWood','dentm') for x,y in((1.0,.9),(2.5,.9),(1.0,1.6),(2.5,1.6))]
# ------------------------------------------------------------------ outside
def building():
    LO.flat(-200,-60,200,26,0,'TnRoad','ground'); cube((0,60,.05),(400,68,.14),'TnWalk','walk',bevel=0); Y=30.
    cube((0,Y+20,13),(96,40,26),'TnWall','wall',bevel=0); [cube((x,Y-.1,13),(.16,.2,26),'TnTrim','seam',bevel=0) for x in range(-48,49,6)]; cube((0,Y,26.2),(97,1.2,.7),'PkK','cap',bevel=0)
    cube((0,Y-.5,17.4),(44,.8,13.4),'PkK','board',bevel=.1)
    for t,z,k in(('A REASONABLE',21.0,5.0),('AMOUNT OF',17.0,3.2),('FURNITURE',13.1,6.0)): words(t,(0,Y-1.,z),k,'LtW')
    for x in(-5,0,5): cube((x,Y-.05,1.7),(3.4,.3,3.4),'TnTrim','dfr',bevel=0); cube((x,Y-.2,1.6),(3.0,.2,3.0),'PkK','door',bevel=0)
    cube((0,Y-1.4,3.9),(19,2.8,.35),'PkR','canopy',bevel=.02)
    for i,x in enumerate((-40,-34,-28,28,34,40)): rods([((x,Y-6,0),(x,Y-6,13),.12)],'PkS','pole',8); base.mesh('flag',[(x+.1,Y-6,12.9),(x+4.4,Y-6,12.5),(x+4.4,Y-6,10.1),(x+.1,Y-6,10.3)],[(0,1,2,3)],m('PkR' if i%2 else 'PkPaper'),False)
    r=random.Random(3)
    for j,y in enumerate((8,17)):
        for i in range(-13,14):
            if r.random()<.62 and abs(i)>1: LO.car((i*3.1,y),180*(i%2),r.randrange(3))
# ------------------------------------------------------------------ inside
def hall(x=16,y=24,back=1):
    LO.flat(-x,-12,x,y,0,'ShTile','ground'); [LO.flat(i-.012,-12,i+.012,y,.002,'ShBoard','grout') for i in range(-x,x+1,2)]; [LO.flat(-x,j-.012,x,j+.012,.002,'ShBoard','grout') for j in range(-12,y+1,2)]
    if back: cube((0,y,3),(2*x,.2,6),'PkPaper','farwall',bevel=0)
def arrow(at,yaw=180,k=1.,mt='PkR'):
    """on the floor. yaw as for people: the way it points"""
    M=Tr((*at,.008))@Rz(yaw)@S(k); P=[(-.16,.62),(.16,.62),(.16,-.02),(.42,-.02),(0,-.62),(-.42,-.02),(-.16,-.02)]; return base.mesh('arrow',[tuple(M@V((a,b,0))) for a,b in P],[tuple(range(7))],m(mt),False)
def trail(n=8,x=0.,y=-1.,d=1.9,yaw=180,k=1.): [arrow((x,y+i*d),yaw,k) for i in range(n)]
def board(at,lines,yaw=0,w=None,mt='PkK',ink='LtW',size=.24,k=1.,legs=1):
    """a sign on two legs. lines: words, or (words, size)"""
    L=[(l,size) if isinstance(l,str) else l for l in lines]; h=sum(z*1.38 for _,z in L)+.16; w=w or max(len(t)*z*.64 for t,z in L)+.26; z0=at[2] if len(at)>2 else 1.25; g=root('bd',Tr((at[0],at[1],0))@Rz(yaw)@S(k)); cube((0,0,z0+h/2),(w,.05,h),mt,'bdb',g,bevel=.01); z=z0+h-.08
    for t,q in L: z-=q*1.38/2; words(t,(0,-.03,z),q,ink,parent=g); z-=q*1.38/2
    if legs: rods([((x,.04,0),(x,.04,z0+.1),.03) for x in(-w*.38,w*.38)],'PkS','bdl',8,g)
    return g
def ptag(at,t,k=1.,yaw=0):
    g=root('ptag',Tr(at)@Rz(yaw)@Ry(-6)@S(k)); cube((0,0,-.12),(.30,.008,.17),'PkPaper','ptagc',g,bevel=.003); rods([((0,0,-.04),(0,.0,.10),.004)],'PkK','ptags',5,g); words(t,(0,-.007,-.12),.095,'PkInkR',parent=g,depth=.0004); return g
# ------------------------------------------------------------------ furniture
def soft(at,size,mt,g,b=.08,name='cs'): return cube(at,size,mt,name,g,bevel=b)
def couch(M):
    """the one they love: big, white, buttoned, on small black feet. The seat is .50 high"""
    g=root('newcouch',M); soft((0,.02,.27),(2.15,.90,.24),'PkW',g,.06); soft((0,.40,.66),(2.15,.26,.66),'PkW',g,.12)
    for x in(-1.06,1.06): soft((x,-.02,.42),(.26,.94,.50),'PkW',g,.12)
    for x in(-.47,.47): soft((x,-.06,.44),(.92,.76,.17),'PkW',g,.07)
    for x in np.linspace(-.8,.8,5): ball((x,.262,.76),.045,'PkK','btn',g,12)
    for x in(-.95,.95): [ball((x,y,.07),(.10,.10,.15),'PkK','foot',g,14) for y in(-.34,.36)]
    return g
def oldcouch(M):
    """their own: chapter 18's couch, seen close. Big flowers, a patch, a fringe, and a book where one foot was"""
    import scenes18 as Q
    g=Q.couch(M); r=random.Random(4)
    def flower(x,z,y,q):
        for j in range(5): a=2*pi*j/5+x; ball((x+q*.75*math.cos(a),y,z+q*.75*math.sin(a)),(q,.016,q),'PkPaper','fl',g,12)
        ball((x,y-.006,z),(q*.8,.02,q*.8),'PkK','fl',g,12)
    for x,z,q in((-.62,.74,.085),(-.20,.66,.07),(.22,.77,.085),(.60,.66,.07),(-.55,.27,.07),(.05,.25,.08),(.58,.28,.07)): flower(x,z,.235 if z>.5 else -.385,q)
    cube((.86,-.395,.44),(.13,.012,.15),'PkPaper','patch',g,rot=(0,.25,0),bevel=0); rods([((.80+.03*i,-.404,.50-.02*(i%2)),(.80+.03*i,-.404,.535-.02*(i%2)),.004) for i in range(5)],'PkK','stitch',5,g)
    rods([((x,-.37,.14),(x+r.uniform(-.01,.01),-.38,.02),.006) for x in np.linspace(-.9,.9,64)],'PkPaper','fringe',5,g); cube((-.80,-.30,.04),(.22,.16,.08),'PkR','bookfoot',g,bevel=.005); return g
def lamp(M,k=1.,on=0):
    g=root('flamp',M@S(k)); base.lathe([(0,0),(.17,0),(.17,.03),(.02,.05)],m('PkK'),30,'lfoot',g); rods([((0,0,.03),(0,0,1.45),.014)],'PkK','lpole',10,g); PK.shell([(.24,.24,1.32,0),(.13,.13,1.66,0)],'PkPaper','lshade',g,30,2.); return g
def chair(M,mt='PkWood'):
    g=root('nchair',M); cube((0,0,.45),(.42,.42,.045),mt,'ncs',g,bevel=.01); rods([((x*.18,y*.18,0),(x*.17,y*.17,.44),.02) for x in(-1,1) for y in(-1,1)]+[((x*.18,.19,.44),(x*.19,.24,.95),.018) for x in(-1,1)],mt,'ncl',8,g); [cube((0,.225+.01*i,.66+.12*i),(.40,.02,.07),mt,'ncb',g,bevel=.005) for i in range(3)]; return g
def table(M,mt='PkWood'): g=root('ntable',M); cube((0,0,.74),(1.3,.80,.045),mt,'ntt',g,bevel=.01); rods([((x*.58,y*.33,0),(x*.56,y*.32,.72),.028) for x in(-1,1) for y in(-1,1)],mt,'ntl',10,g); return g
def bed(M,pillow=1):
    """along X, its head at -X. Top of the mattress: .56"""
    g=root('bed',M); cube((0,0,.24),(2.12,1.42,.20),'PkWood','bfr',g,bevel=.02); cube((-1.08,0,.62),(.08,1.46,1.0),'PkWood','bhd',g,bevel=.03); cube((.02,0,.45),(2.02,1.36,.24),'PkW','matt',g,bevel=.07); [cube((x,y,.07),(.09,.09,.14),'PkWood','bleg',g,bevel=0) for x in(-1,1) for y in(-.62,.62)]
    if pillow: cube((-.78,-.10,.62),(.44,.72,.15),'PkPaper','pill',g,bevel=.07)
    return g
def blanket(M,body=1):
    nx,ny=44,40; P=[]
    for i in range(nx+1):
        for j in range(ny+1):
            x=-.42+1.48*i/nx; v=j/ny*2-1; y=.80*v; z=.60
            if body: z+=(.24+.05*math.cos(x*5))*math.exp(-((y+.10)/.27)**2)*(1-.25*max(0,x))+(.10 if x>.82 else 0)*math.exp(-((y+.10)/.2)**2)
            z+=.012*math.sin(x*16+y*7)
            if abs(y)>.70: z-=(abs(y)-.70)*3.6; y=math.copysign(.70+.02*math.sin(x*18),y)
            P.append(tuple(M@V((x,y,z))))
    o=base.mesh('blanket',P,[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)],m('PkG')); return o
def nightstand(M): g=root('nst',M); cube((0,0,.27),(.50,.42,.54),'PkWood','nsb',g,bevel=.01); [(cube((0,-.215,z),(.42,.015,.18),'PkPaper','nsd',g,bevel=.005),ball((0,-.235,z),.035,'PkK','nsk',g,12)) for z in(.16,.38)]; return g
def alarm(M,k=1.,tilt=0):
    """an alarm clock with two bells"""
    g=root('alarm',M@S(k)@Ry(tilt)); rods([((0,-.045,.13),(0,.045,.13),.105)],'PkR','alb',40,g); rods([((0,-.050,.13),(0,-.046,.13),.088)],'PkPaper','alf',40,g); rods([((0,-.054,.13),(.0,-.054,.19),.006),((0,-.054,.13),(.040,-.054,.115),.007)],'PkK','alh',6,g); rods([((.078*math.cos(a),-.052,.13+.078*math.sin(a)),(.066*math.cos(a),-.052,.13+.066*math.sin(a)),.004) for a in(pi*i/6 for i in range(12))],'PkK','alt',5,g)
    for x in(-1,1): ball((x*.062,0,.245),(.088,.07,.062),'PkS','bell',g,20); rods([((x*.055,0,.05),(x*.085,0,0),.011),((x*.05,0,.22),(x*.055,0,.235),.008)],'PkK','all',8,g)
    rods([((0,0,.235),(0,0,.285),.006)],'PkK','ham',6,g); ball((0,0,.290),.026,'PkK','ham',g,12); return g
def bookcase(M,rows=4,n=10,tilted=()):
    """forty copies of the same book"""
    W=1.25; g=root('bcase',M); H=.20+.40*rows; cube((0,.13,H/2+.05),(W+.10,.02,H),'PkWood','bcb',g,bevel=0); [cube((x*(W/2+.03),0,H/2+.05),(.04,.28,H),'PkWood','bcs',g,bevel=0) for x in(-1,1)]; [cube((0,0,.14+.40*i),(W+.06,.28,.035),'PkWood','bcs',g,bevel=0) for i in range(rows+1)]
    for i in range(rows):
        for j in range(n): x=(j-(n-1)/2)*W/n; z=.16+.40*i; cube((x,-.02,z+.155),(W/n*.84,.20,.30),'PkK','bk',g,bevel=.004); cube((x,-.122,z+.20),(W/n*.56,.006,.11),'PkPaper','bkl',g,bevel=0); cube((x,-.122,z+.05),(W/n*.84,.005,.025),'PkR','bkr',g,bevel=0)
    return g
def openbook(M,k=1.):
    """blank"""
    g=root('obook',M@S(k)); cube((0,0,-.008),(.40,.28,.012),'PkK','obc',g,bevel=.002)
    for s in(-1,1): n=12; P=[]; [P.extend([(s*.19*i/n,y,.030*math.sin(pi*min(1,i/n*1.1+.06))*(1-.55*i/n)) for y in(-.13,.13)]) for i in range(n+1)]; base.mesh('obp',P,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m('PkPaper'),True,g)
    return g
def plant(M,k=1.):
    g=root('plant',M@S(k)); base.lathe([(0,0),(.12,0),(.17,.28),(.15,.28),(0,.24)],m('PkPaper'),30,'pot',g); r=random.Random(3)
    for i in range(11): a=2*pi*i/11; t=r.uniform(.25,.75); d=V((math.cos(a)*math.sin(t),math.sin(a)*math.sin(t),math.cos(t))); o=ball((0,0,0),(.13,.03,.62),'HsLeaf','leafp',g,14); o.matrix_local=Tr(V((0,0,.26))+d*.32)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((.13,.03,.62,1))
    return g
def showroom(kind='living',x0=-2.6,x1=2.6,y=2.2,h=2.5,props=1):
    """three walls, and the store goes on over the top of them"""
    HO.stripes((x0,y),(x1,y),0,h,'srb',w=.21); [HO.quad([(x,y-3.1,0),(x,y,0),(x,y,h),(x,y-3.1,h)],'HsPapA','srs') for x in(x0,x1)]; cube(((x0+x1)/2,y+.05,h+.03),(x1-x0+.3,.14,.08),'PkK','srt',bevel=0); [cube((x,y-1.55,h+.03),(.14,3.2,.08),'PkK','srt',bevel=0) for x in(x0,x1)]; [cube((x,y-3.1,h/2),(.14,.10,h),'PkK','srt',bevel=0) for x in(x0,x1)]
    for i in range(-3,4): rods([((i*4.,y+1,5.2),(i*4.,y+20,5.2),.08)],'PkS','truss',6)
# ------------------------------------------------------------------ the warehouse
def rack(x,side,y0=-3,y1=34,seed=1,levels=5,dz=1.45,gap=()):
    """side: 1 stands at the right of the aisle. gap: (y from, y to) on the lowest level stay empty"""
    r=random.Random(seed); D=1.3; X=(x,x+side*D); it=[]; B=lambda a,b,c,d,e,f,k:it.append(((min(a,b),c,e),(max(a,b),d,f),k))
    for i in range(levels): z=.12+i*dz; B(*X,y0,y1,z-.10,z,'ShG')
    y=y0
    while y<=y1: B(x-side*.03,x+side*.06,y-.06,y+.06,0,levels*dz+.3,'PkR'); y+=3.1
    SH.boxes(it,'rack'); it=[]
    for i in range(levels):
        z=.12+i*dz; y=y0+.15
        while y<y1-.8:
            w=r.uniform(.5,1.25)
            if int((y+w-y0)/3.1)!=int((y-y0)/3.1): y=y0+3.1*(int((y-y0)/3.1)+1)+.12; continue
            if i==0 and gap and y+w>gap[0] and y<gap[1]: y=gap[1]+.05; continue
            hh=0; t=r.uniform(.10,.20); k=r.choice(('PkWood','ShW','ShL','PkWood')); top=dz*r.uniform(.45,.86)
            while hh+t<top: B(x+side*r.uniform(.05,.12),x+side*D*.95,y,y+w-.05,z+hh,z+hh+t-.012,k); hh+=t
            y+=w
    SH.boxes(it,'stack')
def warehouse(gap=()):
    LO.flat(-14,-12,14,40,0,'ShTile','ground'); rack(2.3,1,seed=2,gap=gap); rack(-2.3,-1,seed=5); cube((0,36,4),(20,.2,9),'PkPaper','farwall',bevel=0); [rods([((-8,y,7.9),(8,y,7.9),.07)],'PkS','truss',6) for y in range(0,36,4)]
    for y in range(2,34,5): rods([((0,y,8),(0,y,6.6),.02)],'PkK','wl',5); PK.shell([(.45,.45,6.2,0),(.10,.10,6.6,0)],'PkG','wls',None,24,2.)
def cartonflat(M,w=1.35,d=.85,h=.14,mt='PkWood',open_=0):
    g=root('carton',M)
    if not open_: cube((0,0,h/2),(w,d,h),mt,'cart_b',g,bevel=.004); cube((0,0,h+.001),(w,.07,.003),'PkPaper','cart_t',g,bevel=0); cube((w*.28,-d/2-.002,h/2),(w*.22,.004,h*.6),'PkPaper','cart_l',g,bevel=0); return g
    cube((0,0,.01),(w,d,.02),mt,'cart_b',g,bevel=0); [cube((x*w/2,0,h/2),(.02,d,h),mt,'cart_s',g,bevel=0) for x in(-1,1)]; [cube((0,y*d/2,h/2),(w,.02,h),mt,'cart_s',g,bevel=0) for y in(-1,1)]
    for s in(-1,1): base.mesh('flap',[(-w/2,s*d/2,h),(w/2,s*d/2,h),(w/2,s*(d/2+.30),h-.02),(-w/2,s*(d/2+.30),h-.06)],[(0,1,2,3)],m(mt),False,g)
    return g
def flatpack(M,top=1):
    """the table, in pieces, in its box"""
    g=cartonflat(M,open_=1); cube((0,.16,.07),(1.22,.44,.05),'PkPaper','fp_top',g,bevel=.004)
    for i in range(4): rods([((-.56,-.12-.075*i,.065),(.10,-.12-.075*i,.065),.026)],'PkPaper','fp_leg',12,g)
    b=ball((.36,-.22,.07),(.24,.18,.07),'PkS','fp_bag',g,20); [ball((.30+.05*i,-.24+.04*(i%2),.105),.022,'PkK','fp_scr',g,8) for i in range(4)]; return g
def allen(M,k=1.,mt='PkK'):
    """the little key that comes with it, or the weapon. Its long arm runs along +Z, the short one to -Y"""
    g=root('allen',M@S(k)); rods([((0,0,0),(0,0,.20),.0085),((0,.004,.0),(0,-.075,.0),.0085)],mt,'alk',6,g); return g
# ------------------------------------------------------------------ the trolley
def trolley(M,n=0,clock=1):
    """a flat cart, its handle at -X. n: 1 the lamp, 2 the bed, 3 the table, 4 the chairs, 5 a plant and a clock, 6 the couch on top of it all"""
    g=root('trol',M); cube((0,0,.24),(1.9,.95,.06),'PkG','tr_b',g,bevel=.01); [(rods([((x,y-.03,.10),(x,y+.03,.10),.10)],'PkK','tr_w',18,g)) for x in(-.75,.75) for y in(-.38,.38)]; rods([((-.95,-.42,.26),(-.95,-.42,1.05),.022),((-.95,.42,.26),(-.95,.42,1.05),.022),((-.95,-.42,1.05),(-.95,.42,1.05),.024)],'PkR','tr_h',10,g); z=.27; O=[]
    def add(f,N): O.append(f(M@N))
    if n>=2: add(lambda q:cartonflat(q,1.75,.90,.20,'PkWood'),Tr((.02,0,z))); add(lambda q:cartonflat(q,1.6,.86,.16,'ShW'),Tr((.05,0,z+.20))); z+=.36
    if n>=3: add(lambda q:cartonflat(q,1.45,.84,.15,'PkWood'),Tr((.0,.02,z))@Rz(4)); z+=.15
    if n>=4: [add(lambda q:chair(q,'PkPaper'),Tr((x,.05,z+a))@Rz(r_)@Rx(t)) for x,a,r_,t in((-.30,0,70,0),(.42,0,-80,0),(.05,.95,10,180))]
    if n>=6: add(couch,Tr((.05,.0,z+.98))@Ry(-5)@S(.92))
    if n>=5: add(lambda q:plant(q,.9),Tr((-.02,-.18,z+.0))); 
    if n>=5 and clock: add(lambda q:alarm(q,1.3),Tr((.78,-.30,z))@Rz(-20))
    if n>=1: add(lambda q:lamp(q,1.),Tr((.78 if n<5 else .80,.22,z if n<4 else z))@Ry(4 if n<4 else 9))
    return g
# ------------------------------------------------------------------ the till
def till(back=1,open_=0):
    hall(back=0); CO.thinshelves(3.4) if 0 else None
    cube((CO.CX,CO.CY,CO.CT/2),(.80,2.6,CO.CT-.05),'ShL','counter',bevel=.02); cube((CO.CX,CO.CY,CO.CT-.02),(.90,2.7,.05),'ShK','ctop',bevel=.01); CO.till(Tr((CO.CX+.10,CO.CY+.55,CO.CT)),open_)
    if back: cube((0,4.6,2.6),(20,.2,5.2),'PkPaper','farwall',bevel=0); [cube((x,4.45,1.1),(1.9,.2,2.2),'ShL','pal',bevel=.01) for x in(-5,-1.6,1.8,5.2)]
    reader()
RD=(1.16,-.18,CO.CT)
def reader():
    """the thing that says no"""
    g=root('reader',Tr(RD)@Rz(-90)@Rx(-28)@S(1.5)); cube((0,0,.05),(.12,.22,.05),'PkK','rd_b',g,bevel=.01); cube((0,.055,.078),(.095,.075,.006),'PkPaper','rd_s',g,bevel=0); [ball((-.03+.03*i,-.02-.028*j,.078),(.018,.018,.010),'PkPaper','rd_k',g,8) for i in range(3) for j in range(3)]; return g
def card(M,k=1.):
    """the credit card. Its face is towards -Y"""
    g=root('ccard',M@S(k)); cube((0,0,0),(.30,.006,.19),'PkK','cc_b',g,bevel=.003); cube((-.085,-.004,.015),(.05,.003,.042),'PkPaper','cc_c',g,bevel=0); [cube((-.10+.068*i,-.004,-.030),(.050,.003,.016),'PkPaper','cc_n',g,bevel=0) for i in range(4)]; cube((-.06,-.004,-.066),(.13,.003,.012),'PkPaper','cc_n',g,bevel=0); return g
