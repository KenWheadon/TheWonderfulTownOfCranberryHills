"""cook29.py : the sets and papers of COOKING THE BOOKS, for ink. Metres, Z up, people face -Y, we look towards +Y.
kitchen29() the basement where the books are cooked, panbook() a book in a pan, soup() the letters, wetpage() what was in them, frogdoor() the one honest door, office29() the frogs' office, paper() a form, receipt(), survey(), invoice(), slip()."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,biz28 as BZ,grill22 as GR
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
from biz28 import squig,BY
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
def openbook(M,k=1.,pages=5,seed=1):
    """a ledger, open, lying on its back in the plane XY"""
    g=root('obk',M@S(k)); n=14
    for s in(-1,1):
        P=[];F=[]
        for i in range(n+1): u=i/n; x=s*.30*u; z=.050*math.sin(pi*min(1,u*1.05))**.7+.012; P+=[(x,-.20,z),(x,.20,z)]
        F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; o=base.mesh('obp',P,F,m('PkPaper'),True,g); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.010
        q=random.Random(seed+s); rods([((s*(.05),-.14+.045*j,.066),(s*(.05+.18*q.uniform(.5,1)),-.14+.045*j,.066),.0035) for j in range(7)],'PkInk','obl',4,g)
    cube((0,0,.004),(.64,.43,.012),'PkK','obc',g,bevel=.004); return g
def pan(M,k=1.):
    g=root('pan',M@S(k)); base.lathe([(0,0),(.34,0),(.40,.10),(.415,.10),(.35,-.015),(0,-.015)],m('PkK'),40,'panb').parent=g; rods([((.36,-.10,.07),(.72,-.40,.12),.028)],'PkK','panh',10,g); return g
def panbook(x,y,z,k=1.,yaw=0,sm=1):
    M=Tr((x,y,z))@Rz(yaw); pan(M,k); openbook(M@Tr((0,0,.03*k))@Rz(-yaw*.5),k*.98,seed=int(x*10)+3); sm and GR.smoke([(x-.10*k,y,z+.30*k,.05*k),(x+.04*k,y+.03,z+.44*k,.075*k),(x-.02,y+.05,z+.64*k,.10*k)])
def pot(x,y,z,r=.26,h=.34,lid=0): o=base.lathe([(0,0),(r,0),(r,h),(r*1.06,h),(r*1.06,h-.02),(r*1.0,h-.02)],m('PkS'),44,'pot'); o.location=(x,y,z); rods([((x+s*r,y,z+h*.75),(x+s*(r+.09),y,z+h*.75),.022) for s in(-1,1)],'PkK','poth',8); rods([((x,y,z+h-.05),(x,y,z+h-.045),r*.97)],'PkR','sou',40)
def drypages(y,z,x0=-3.5,x1=3.5,d=.36,seed=1):
    """pages on a line, like sheets of pasta"""
    rods([((x0,y,z),(x1,y,z),.012)],'PkK','dln',6); q=random.Random(seed)
    for x in np.arange(x0+.1,x1,d):
        g=root('dpg',Tr((x,y,z))@Ry(q.uniform(-5,5))); cube((0,-.01,-.21),(.28,.008,.42),'PkPaper','dpp',g,bevel=0); rods([((-.10,-.018,-.08-.05*j),(-.10+.20*q.uniform(.5,1),-.018,-.08-.05*j),.004) for j in range(6)]+[((a*.14,-.016,b),(c*.14,-.016,e),.004) for a,b,c,e in((-1,-.42,1,-.42),(-1,0,-1,-.42),(1,0,1,-.42))],'PkInk','dpl',4,g); cube((0,-.02,.01),(.025,.03,.08),'PkWood','dpc',g,bevel=0)
SZ=.92
def kitchen29(pans=1,line=1,soup_=1):
    """under the building: a long stove, and every pan has a book in it"""
    BZ.room28('HsPapB'); rods([((-6,BY-.2,z),(6,BY-.2,z),r) for z,r in((2.85,.11),(3.15,.07))],'PkS','pip',16)
    cube((0,1.25,SZ/2),(4.6,.80,SZ),'PkS','stv',bevel=.01); cube((0,1.25,SZ-.01),(4.7,.86,.05),'PkK','stv',bevel=.01); [cube((x,.84,.42),(.80,.03,.56),'PkPaper','ovd',bevel=.01) for x in(-1.8,-.9,0,.9,1.8)]; [cube((x,.82,.42),(.56,.03,.30),'PkK','ovw',bevel=.01) for x in(-1.8,-.9,0,.9,1.8)]; [rods([((x+.18*i,.84,.80),(x+.18*i,.80,.80),.035)],'PkPaper','kno',16) for x in(-1.8,-.9,0,.9,1.8) for i in(-1,1)]
    line and (drypages(1.85,2.62),drypages(1.55,2.95,seed=4))
    if pans: [panbook(x,1.22,SZ+.03,.95,yw) for x,yw in((-1.72,10),(-.62,-14))]; soup_ and pot(1.45,1.28,SZ+.02,.30,.42); soup_ and GR.smoke([(1.38,1.3,1.62,.08),(1.52,1.32,1.80,.11),(1.42,1.35,2.02,.14)])
def ladle(a,b): a,b=V(a),V(b); rods([(tuple(a),tuple(b),.013)],'PkK','ldl',8); ball(tuple(b),(.12,.12,.075),'PkK','ldb'); ball(tuple(b+V((0,-.005,.018))),(.10,.10,.055),'PkR','lds')
def soupface(R=1.,n=34,seed=5,z=0,lay=0):
    """a pot of soup from above, in the plane XZ, its front to -Y: letters, and everything is in there but one"""
    rods([((0,.06,0),(0,.10,0),R*1.16)],'PkS','spo',60); rods([((0,.03,0),(0,.06,0),R*1.10)],'PkK','spr',60); rods([((0,.0,0),(0,.04,0),R)],'PkR','sou',60)
    q=random.Random(seed); P=[]; T='ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIKLMOPRSTUVWY'
    for c in T:
        for _ in range(200):
            a=q.uniform(0,2*pi); r=R*.88*math.sqrt(q.random()); x,y=r*math.cos(a),r*math.sin(a)
            if all((x-u)**2+(y-v)**2>.215**2*R*R for u,v in P): P.append((x,y)); g=root('let',Tr((x,-.012,y))@Ry(q.uniform(-50,50))); words(c,(0,0,0),.20*R,'PkPaper',parent=g); break
def hand_(g,x,z,k,mt='PkR',y=-.014):
    """a webbed hand, four fingers with round tips"""
    P=[]; T=[(-62,.95),(-22,1.15),(18,1.15),(60,.92)]
    for i,(a,l) in enumerate(T):
        a=math.radians(a); P.append((x+k*l*math.sin(a),y,z+k*l*math.cos(a)))
        if i<3: b=math.radians((T[i][0]+T[i+1][0])/2); P.append((x+k*.62*math.sin(b),y,z+k*.62*math.cos(b)))
    base.mesh('wbh',[(x-.18*k,y,z-.28*k),(x+.18*k,y,z-.28*k)][::-1]+P,[tuple(range(9))],m(mt),False,g); [rods([((x+k*l*math.sin(math.radians(a)),y-.003,z+k*l*math.cos(math.radians(a))),(x+k*l*math.sin(math.radians(a)),y+.003,z+k*l*math.cos(math.radians(a))),.15*k)],mt,'wbt',20,g) for a,l in T]
# ------------------------------------------------------------------ papers, in the plane XZ, their front to -Y
def paper(M,w,h,title,rows,size=.10,foot=None,hand=0,wet=0,name='ppr',lh=None,mt='PkPaper'):
    """rows: (left, right) in letters to read, or None for a line of scribble"""
    g=root(name,M); r=random.Random(len(title)); n=40
    if wet: # soaked, and torn along one side
        E=[-w/2+.05*math.sin(i*.9)+r.uniform(-.03,.03) for i in range(n+1)]; P=[(E[i],0,-h/2+h*i/n) for i in range(n+1)]+[(w/2,0,-h/2+h*i/n) for i in range(n+1)]; base.mesh(name,[(a-.03,b+.004,c) if k<=n else (a,b+.004,c) for k,(a,b,c) in enumerate(P)],[(i,i+1,n+2+i,n+1+i) for i in range(n)],m('PkK'),False,g); base.mesh(name,P,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m(mt),False,g)
    else: cube((0,.006,0),(w,.012,h),mt,name,g,bevel=0)
    rods([((a*w/2,-.004,b*h/2),(c*w/2,-.004,d*h/2),.006) for a,b,c,d in(((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)) if not wet else ((1,-1,1,1),))],'PkK','ppe',5,g); z=h/2-size*1.35
    words(title,(0,-.010,z),size*1.25,'PkInk',parent=g); rods([((-w*.42,-.006,z-size*.85),(w*.42,-.006,z-size*.85),.005)],'PkInk','ppl',5,g); lh=lh or size*1.55; z-=size*2.1
    for i,q in enumerate(rows):
        if q is None: squig(-w*.08,w*.62,z+size*.1,-.010,1,'PkInk',i+7,g,.005)
        else: words(q[0],(-w*.42,-.010,z),size,'PkInk',parent=g,align='LEFT'); len(q)>1 and words(q[1],(w*.42,-.010,z),size,'PkInk',parent=g,align='RIGHT')
        z-=lh
    if foot: words(foot,(0,-.010,-h/2+size*.9),size*.9,'PkInk',parent=g)
    hand and hand_(g,w*.22,-h*.26,.17*w); return g
def wetpage(M): 
    g=paper(M,1.6,2.05,'N',[('NONE OF YOURS',),('CLOSED',),('PAID IN FULL',),None,None],.155,hand=0,wet=1); hand_(g,.34,-.66,.30); return g
def receipt(M): return paper(M,1.35,1.9,'RECEIPT',[('1 RANSOM','$100'),('1 BAG','NO CHARGE'),('TAX','$8'),None],.115,'THANK YOU')
def invoice(M): return paper(M,1.5,2.0,'INVOICE',[('1 ROOM','SPAGHETTI'),('4 SUITS','SPAGHETTI'),None,('NEVER PAID',)],.115)
def address(M): return paper(M,2.0,1.1,'SEND TO',[('A SHRIMP',),('14 BRINE STREET',)],.20)
def face_(g,x,z,r,c): rods([((x,-.008,z),(x,.0,z),r)],'PkPaper','smf',30,g); rods([((x+r*math.cos(a),-.010,z+r*math.sin(a)),(x+r*math.cos(b),-.010,z+r*math.sin(b)),.009) for a,b in zip(np.linspace(0,2*pi,31),np.linspace(0,2*pi,31)[1:])],'PkInk','smf',5,g); [rods([((x+s*r*.36,-.014,z+r*.25),(x+s*r*.36,-.006,z+r*.25),r*.13)],'PkInk','sme',12,g) for s in(-1,1)]; U=np.linspace(-.55,.55,9); rods([((x+r*a,-.012,z-r*.35+c*r*(a*a)*1.1),(x+r*b,-.012,z-r*.35+c*r*(b*b)*1.1),.010) for a,b in zip(U,U[1:])],'PkInk','smm',5,g)
def survey(M,tick=0):
    g=root('svy',M); cube((0,.006,0),(2.0,.012,1.7),'PkPaper','svy',g,bevel=0); rods([((a,-.004,b*.85),(c,-.004,d*.85),.006) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK','ppe',5,g); words('HOW DID WE DO?',(0,-.010,.60),.20,'PkInk',parent=g)
    for i,c in enumerate((-1.,-.5,0,.5,1.)): x=-.76+.38*i; face_(g,x,.18,.145,c); rods([((x+a*.06,-.010,-.12+b*.06),(x+e*.06,-.010,-.12+d*.06),.007) for a,b,e,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkInk','svb',5,g)
    words('WOULD YOU ROB WITH US AGAIN?' if 0 else 'WOULD YOU COME BACK?',(0,-.010,-.45),.14,'PkInk',parent=g); words('YES        NO',(0,-.010,-.68),.13,'PkInk',parent=g)
    if tick: x=-.76+.38*3; rods([((x-.05,-.02,-.12),(x-.01,-.02,-.17),.014),((x-.01,-.02,-.17),(x+.09,-.02,-.03),.014)],'PkR','svt',6,g)
    return g
# ------------------------------------------------------------------ the one honest door
def plant(x,y,k=1.,seed=1):
    r=random.Random(seed); base.lathe([(0,0),(.13*k,0),(.17*k,.28*k),(.15*k,.28*k),(0,.25*k)],m('PkPaper'),24,'plp').location=(x,y,0)
    for i in range(15): a=r.uniform(0,2*pi); l=r.uniform(.4,.72)*k; d=V((math.cos(a)*.45,math.sin(a)*.3,1)).normalized(); p=V((x,y,.26*k)); q=p+d*l; s_=d.cross(V((0,1,0))).normalized()*.05*k; base.mesh('plf',[tuple(p),tuple(p.lerp(q,.5)+s_),tuple(q),tuple(p.lerp(q,.5)-s_)],[(0,1,2,3)],m('PkK'),False)
def frogdoor(open_=0): 
    BZ.doorwall(('YAKUZA FROGS','OPEN 9 TO 5'),0,open_,sw=1.75,mt='HsPapA',size=.165); plant(-1.05,1.85,1.15,1); plant(1.05,1.85,1.15,2); cube((0,1.55,.012),(1.05,.50,.024),'PkK','mat',bevel=0); words('WELCOME',(0,1.50,.028),.20,'LtW',rot=(0,0,0))
def cabinet(x,y=1.90,n=4,w=.62):
    h=.36*n; cube((x,y,h/2),(w,.55,h),'PkS','cab',bevel=.01); [cube((x,y-.285,.20+.36*i),(w-.06,.03,.31),'PkPaper','cad',bevel=.005) for i in range(n)]; [cube((x,y-.31,.24+.36*i),(.20,.03,.03),'PkK','cah',bevel=0) for i in range(n)]; [cube((x,y-.303,.31+.36*i),(.16,.01,.06),'PkS','cal',bevel=0) for i in range(n)]
def papers(x,y,z=.745,n=12,w=.24): r=random.Random(int(x*50)); [cube((x+r.uniform(-.008,.008),y+r.uniform(-.008,.008),z+.006+.011*i),(w,w*1.3,.009),'PkPaper','pps',bevel=0) for i in range(n)]
def frame29(x,z,kind=0):
    cube((x,BY-.03,z),(.62,.05,.46),'PkK','frm',bevel=0); cube((x,BY-.06,z),(.52,.03,.36),'PkPaper','frm',bevel=0)
    words('PERMIT' if kind==0 else 'LICENSE',(x,BY-.085,z+.06),.10,'PkInk'); squig(x,.36,z-.06,BY-.085,1,'PkInk',3,None,.005)
def office29(back=1,desks=((-1.25,.95),(.0,1.05),(1.25,.95)),clockx=None):
    BZ.room28('HsPapA')
    if back: [cabinet(x) for x in(-2.6,-1.94,1.94,2.6)]; BZ.blinds(-.0,1.5,2.05,1.1); frame29(-1.25,2.1,0); frame29(1.25,2.1,1); plant(-.98,2.0,1.1,3); plant(1.0,2.0,1.1,4)
    for x,y in desks: BZ.desk28(x,y); papers(x-.40,y+.05,n=14); papers(x+.40,y+.06,n=6)
def adding(x,y,z=.745):
    """an adding machine, and what comes out of it"""
    cube((x,y,z+.06),(.24,.26,.12),'PkK','adm',bevel=.02); cube((x,y-.05,z+.125),(.17,.12,.01),'PkPaper','adk',bevel=0); P=[(x,y+.10,z+.13),(x,y+.06,z+.24),(x,y-.06,z+.22),(x,y-.20,z+.05),(x,y-.30,z+.012),(x,y-.34,z-.20),(x+.02,y-.36,.10),(x+.05,y-.55,.012),(x+.10,y-1.3,.010)]
    w=.05; Q=[]; 
    for i in range(len(P)-1):
        for t in np.linspace(0,1,6)[:-1]: q=V(P[i]).lerp(V(P[i+1]),t); Q.append(q)
    V_=[p for q in Q for p in((q.x-w,q.y,q.z),(q.x+w,q.y,q.z))]; o=base.mesh('adt',V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1)],m('PkPaper'),True); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.004
# ------------------------------------------------------------------ the Boss remembers
def den29(heaps=0,light=0):
    """a back room, years ago, and it is dark"""
    LO.flat(-9,-9,9,4,0,'PkK','dnf'); D=.55
    for x0,x1,z0,z1 in((-9,-D,0,5),(D,9,0,5),(-D,D,2.25,5)): cube(((x0+x1)/2,3.1,(z0+z1)/2),(x1-x0,.2,z1-z0),'PkK','dnw',bevel=0)
    cube((0,4.6,1.5),(7,.1,5),'PkPaper','dnl',bevel=0); LO.flat(-D,3.0,D,4.6,.004,'PkPaper','dnf2')
    base.mesh('dnb',[(-D,2.99,.006),(D,2.99,.006),(D*2.5,-2.,.006),(-D*2.5,-2.,.006)],[(0,1,2,3)],m('PkPaper'),False)
