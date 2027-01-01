"""scenes.py : what stands where in BANK RUN. s Shrimp Detective, w Salandra, b Brenda the teller, t the man in the taco shoes, n Nana, and the people in the line.
In the bank they are on the left and the teller is on the right. The bank runs to the right."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix,Quaternion
from scenes19b import *
import bank20 as BK,food as FD
from bank20 import CX,CT
import nest as NE
CARD=H((.06,.44,.02),(0,1,.1),(0,0,1),10)
BP=(2.28,.18); ON=W((CX+.52,.42,CT+.02),(-1,0,-.1),(0,0,-1),8); ON2=W((CX+.52,-.05,CT+.02),(-1,0,-.1),(0,0,-1),8)
def brenda(s,face='calm',look=None,R=None,L=None,at=BP,yaw=-90,**k): return who(s,'b','brenda',at,yaw,look=look or (.2,.0,1.6),face=face,R=R or ON,L=L or ON2,**k)
def teller(bf='calm',sf='calm',wf='calm',sR=None,sL=None,bR=None,bL=None,sl=None,wl=None,bl=None,sat=(.32,-.02),wat=(-.42,.55),price='$10.00',down=0,extra=None,line=0,sk={},bk={},wk={},hall={}):
    def f(s):
        BK.hall(price,down,**hall); brenda(s,bf,bl,bR,bL,**bk); sat and S_(s,sat,88,sl or (2.3,.15,1.55),sf,**{**dict(R=sR or REST,L=sL or REST),**sk}); wat and W_(s,wat,82,wl or (2.3,.15,1.5),wf,**wk); queue(s,line)
        if extra: extra(s)
    return f
LINE=[('t','taco'),('n','nana'),('m1','librarian'),('m2','vendor'),('m3','elbows'),('m4','cyclops'),('m5','chips')]
def queue(s,n,x=-1.55,y=-.35,d=.92,yaw=88,look=None,first=0,face='calm'):
    for i,(k,w) in enumerate(LINE[first:first+n]): who(s,k,w,(x-i*d,y+.10*(i%2)),yaw+(i%3-1)*6,look=look or (2,y,1.5),face=face,R=REST,L=REST)
# ------------------------------------------------------------------ the bank
def town(gap=6.6,bank=1,y=None,**k):
    T.street((0,0),lid=0,hole_=0,signs=(),dash=1,houses=0); Y=T.FACE
    W=(5.2,4.4,6.0,4.8,5.6); H_=(9.,11.4,8.8,13.6,9.2)
    for sx in(-1,1):
        x=gap
        for i,(w,h) in enumerate(zip(W,H_)): a,b=sorted((sx*x,sx*(x+w-.04))); T.house(a,b,h,(i+(sx>0))%2,'h%d%d_'%(sx>0,i),i+3*(sx>0),(('WIGS','LARGE SHOES','BURGERS','TOOTHPASTE & GEESE','WIGS'),('RUG EXCHANGE','BUREAU OF FORMS','LARGE SHOES','WIGS','BURGERS'))[sx>0][i]); x+=w
    LO.flat(-gap,Y-.05,gap,Y+14,.13,'TnWalk','lotb'); cube((0,Y+14,5),(3*gap,.3,10),'TnTrim','backhouse',bevel=0)
    if bank: return BK.bank(Tr((0,Y+BK.BD/2+1.5,.0)),**k)
def outside20(s): town(); W_(s,(-.75,-3.6),178,(0,12,6)); S_(s,(.35,-3.7),182,(0,12,6))
def inline(s):
    BK.hall('$10.00'); brenda(s); queue(s,4,x=.35,y=-.35,d=.95); W_(s,(-3.55,-.30),88,(0,0,1.5)); S_(s,(-4.55,-.42),88,(0,0,1.5))
def backline(sf='calm',wf='calm'):
    def f(s): BK.hall('$10.00'); queue(s,3,x=1.5,y=1.9,d=.95); W_(s,(-.48,-.1),55,(.5,-.2,1.5),wf); S_(s,(.52,-.15),-52,(-.5,-.2,1.5),sf)
    return f
def noodles(s):
    """what is left of the card, on the counter"""
    BK.hall(); PK.pile((CX-.08,.12),.19,.13,170,.0085,2,floor=CT+.02); S_(s,(.38,-.02),88,(CX,.1,1.1),'sad',R=W((CX-.42,-.12,CT+.14),(1,.2,-.1),(0,0,-1),10),L=REST); brenda(s,look=(CX,.1,1.1)); s.PT['card']=(CX-.08,.12,CT+.1)
# ------------------------------------------------------------------ four hundred burgers
def four00(s):
    s.lamp((0,-3,4.5),(0,0,2),120,2.)
    cube((0,1.2,3.6),(40,.1,7.2),'PkK','dark',bevel=0); LO.flat(-20,-9,20,1.2,.004,'PkPaper','gr')
    BK.wall400(-2.1,.4,.02); W_(s,(-1.15,-1.3),176,(0,.4,2.6)); S_(s,(-.15,-1.35),182,(0,.4,2.8)); who(s,'b','brenda',(1.35,-1.1),-24,look=(.2,-1.8,1.7),face='calm',R=H((.46,.20,.16),(.9,.4,.3),(0,0,1),6),L=REST)
def lunch(s):
    """the burger in his hand has one bite out of it"""
    teller('calm','wide','half',sR=H((.10,.40,.10),(0,1,.2),(0,0,1),30),sl=(1.2,-.9,1.35))(s); G=s.A['s'].grip('Right',0).translation; BK.burgers([(tuple(G+V((.02,0,.03))),Rx(0))],1.7)
def pair(sf='calm',wf='calm',sl=None,wl=None,price='$10.00',down=0,gap=.52,y=-.1,sk={},wk={},extra=None,line=0,tilt_=0,hall={}):
    """the two of them beside the line"""
    def f(s):
        BK.hall(price,down,**hall); W_(s,(-gap,y),58,wl or (gap,y-.1,1.55),wf,**wk); S_(s,(gap,y),-56,sl or (-gap,y-.1,1.5),sf,**sk)
        if line: queue(s,line,x=3.6,y=2.1,d=1.1)
        if extra: extra(s)
    return f
def boardonly(price,down=1,name='BURGERS'):
    def f(s): cube((0,1,1),(40,.2,30),'HsPapA','bwall',bevel=0); BK.ticker(price,down,M=Matrix(),name=name); s.PT['c']=(0,0,1)
    return f
def lookup(s):
    """everybody looks at the board"""
    BK.hall(wall=1); up=(0,-4,4.2); W_(s,(-.52,-.2),4,up,'wide'); S_(s,(.42,-.25),-4,up,'wide'); [who(s,k,w,at,0,look=up,face='shock',R=REST,L=REST) for k,w,at in(('t','taco',(-1.45,.55)),('m1','librarian',(1.35,.5)),('m2','vendor',(2.2,.1)),('m3','elbows',(-2.2,.1)))]
def zero(s):
    BK.hall('$0.00',1,rope=0); up=(BK.BX[0],4.3,4.4); x=BK.BX[0]; W_(s,(x-.50,-.6),178,up); S_(s,(x+.45,-.65),182,up)
    [who(s,k,w,at,180,look=up,R=REST,L=REST) for k,w,at in(('t','taco',(x-1.9,.9)),('m1','librarian',(x+1.9,.8)),('m2','vendor',(x-1.0,1.5)),('m3','elbows',(x+1.0,1.45)),('n','nana',(x-1.55,-.4)),('m4','cyclops',(x+1.75,-.7)))]
def breathe(s):
    BK.hall(rope=0); d=(0,-5,1.0); W_(s,(-.50,-.35),8,d,dict(blink=1.,oo=.9)); S_(s,(.42,-.4),-6,d,dict(blink=1.,oo=.9)); [who(s,k,w,at,y,look=d,face=dict(blink=1.,oo=.9),R=REST,L=REST) for k,w,at,y in(('t','taco',(-1.38,.15),10),('m1','librarian',(1.32,.1),-8),('m2','vendor',(-2.2,.5),14),('m3','elbows',(2.15,.45),-12))]
def below(s):
    """under nothing"""
    cube((0,1,0),(40,.2,40),'PkK','dark',bevel=0); BK.ticker('-$10.00',1,M=Matrix()); s.PT['c']=(0,0,1)
def withburger(sf='squint',wf='calm',put=0):
    def f(s):
        kw=dict(sR=W((CX-.28,-.05,CT+.14),(1,0,-.05),(0,0,-1),26)) if put else dict(sR=H((.20,.36,.06),(0,.9,.4),(0,0,1),30)); teller('calm',sf,wf,price='-$10.00',down=1,sl=(CX+.1,-.1,1.25) if put else (.9,-.2,1.5),**kw)(s); G=s.A['s'].grip('Right',0).translation; BK.burgers([((CX-.18,-.05,CT+.02),Rz(90)) if put else (tuple(G+V((.05,0,.03))),Rz(90))],1.7); s.PT['bun']=tuple(G)
    return f
def tacoguy(s): BK.hall('-$10.00',1); who(s,'t','taco',(-.15,-.1),22,look=(.9,-2,1.5),face='talk2',R=H((.34,.28,.02),(.6,.8,.2),(0,0,1),6),L=REST); who(s,'m1','librarian',(-1.35,.6),40,look=(0,-.2,1.5),R=REST,L=REST); who(s,'m2','vendor',(1.15,.9),-20,look=(0,-.2,1.5),R=REST,L=REST)
def nanasays(s): BK.hall('-$10.00',1); who(s,'n','nana',(0,-.3),6,look=(.2,-4,1.5),face='yell',R=CHEER,L=CHEER); who(s,'m1','librarian',(-1.1,.5),30,look=(0,-.3,1.0),face='shock',R=REST,L=REST); who(s,'t','taco',(1.1,.45),-30,look=(0,-.3,1.0),face='shock',R=REST,L=REST); who(s,'m3','elbows',(2.0,.8),-35,look=(0,-.3,1.0),face='shock',R=REST,L=REST)
REACH=H((.20,.62,.30),(0,1,.3),(0,0,-1),4)
def rush(s):
    """everybody wants to be first"""
    BK.hall('-$10.00',1,rope=0); brenda(s,look=(0,-.2,1.5)); E_=('yell','shock','yell','yell','shock','yell')
    for i,((k,w),at) in enumerate(zip(LINE,((.55,.15),(.35,-.65),(-.35,.75),(-.45,-.15),(-1.15,.45),(-1.35,-.55)))): who(s,k,w,at,90+(i%3-1)*9,look=(2.3,.2,1.6),face=E_[i],R=REACH,L=REACH,clip='09_01',t0=.62+.11*i)
# ------------------------------------------------------------------ and then the bank runs
def foottwitch(s):
    """the foot of a column. It has moved"""
    LO.flat(-20,-20,20,9,0,'TnWalk','walk'); cube((1.5,3.2,3),(14,.3,6),'TnWall','wallb',bevel=0); g=None
    for x,rx,z in((-.1,-16,.0),(3.2,0,0),(-3.5,0,0)): M=Tr((x,0,z))@Rx(rx); BK.slab(M@V((0,-.14 if rx else 0,.11)),(1.15,1.4 if rx else 1.15,.22),None,q=M.to_3x3()); BK.slab(M@V((0,0,.28)),(.98,.98,.14),None,q=M.to_3x3()); BK.fluted(M@V((0,0,.34)),M@V((0,0,5)),.44,.38,None)
    for i,(x,y) in enumerate(((-1.2,-.5),(-.9,-.9),(.9,-.7),(1.2,-.3))): cube((x,y,.03),(.13,.09,.06),'PkPaper','crumb',rot=(.2*i,.3,i),bevel=.01)
    s.PT['f']=(-.1,-.6,.2)
def slide(s):
    """inside, when it gets up"""
    BK.hall('-$10.00',1); BK.burgers([((CX-.1,.55,CT+.02),Rz(40)),((CX-.55,.35,.80),Ry(-60))],1.7); brenda(s,look=(.1,-.3,1.5)); W_(s,(-.42,.15),62,(.45,-.3,1.5),'wide',lean=(4,0)); S_(s,(.45,-.10),-40,(-.3,-.8,.1),'wide',lean=(0,-8),L=W((CX-.42,-.35,CT+.02),(1,0,0),(0,0,-1),14))
def standup(s): R,PL=town(6.9,1,pose='up'); who(s,'m1','librarian',(-3.3,-2.2),168,look=(0,8,7),face='shock',R=CHEER,L=CHEER); who(s,'m2','vendor',(3.4,-2.6),190,look=(0,8,7),R=REST,L=REST)
RUNM=Tr((0,-3.0,0))@Rz(82)
def runs(s): town(5.6,0); R,PL=BK.bank(RUNM,'run'); s.PT.update({'f%d'%i:p for i,p in enumerate(PL['foot'])})
def chase(s):
    """the whole town, and the gap behind them where the bank was"""
    town(5.6,0); r=random.Random(3)
    for i,((k,w),(x,y,t)) in enumerate(zip([('n','nana'),('t','taco')]+LINE[2:7],((-.1,-4.2,.62),(-1.5,-3.3,.80),(1.35,-3.1,.95),(-2.6,-1.6,.70),(.25,-1.9,.88),(2.7,-1.3,.62),(-1.2,-.4,.95)))): who(s,k,w,(x,y),r.uniform(-8,8),look=(x*.5,-12,1.5),face=('yell','shock')[i%2],R=CHEER if i%3==0 else None,L=None,clip='09_01',t0=t)
HOLD=W((-.95,-.92,.92),(1,0,0),(0,0,-1),60)
def slant(s):
    """business goes on"""
    BK.hall('-$10.00',1); brenda(s,look=(-.4,-.1,1.5)); W_(s,(-.95,-.62),80,(2.3,.1,1.5),'calm',R=W((-1.25,-1.02,.78),(1,0,0),(0,0,-1),55),L=REST); S_(s,(.28,-.05),88,(2.3,.1,1.55),'squint',L=W((CX-.43,.25,CT+.02),(1,0,0),(0,0,-1),30),R=W((CX-.43,-.30,CT+.02),(1,0,0),(0,0,-1),30)); who(s,'t','taco',(-2.4,-.72),80,look=(2,0,1.4),face='shock',R=W((-2.3,-1.08,.72),(1,0,0),(0,0,-1),55),L=REST)
def nextone(s): BK.hall('-$10.00',1); brenda(s,look=(.2,-.6,1.5)); BK.burgers([((CX-.1,.55,CT+.02),Rz(40))],1.7)
def window(sf='calm',wf='calm',sl=None,wl=None,gun=0,gap=.42,sk={},**k):
    """from outside, while the town goes past: the wall, the window and the two of them in it"""
    def f(s):
        y=0; w,z0,z1=1.05,1.02,2.55
        for c,q in(((-w-3,.25,2),(6,.5,8)),((w+3,.25,2),(6,.5,8)),((0,.25,(z0-2)/2),(2*w,.5,z0+2)),((0,.25,z1+2),(2*w,.5,4))): cube(c,q,'TnWall','wallb',bevel=0)
        for i in range(-2,9): [cube((sx*(w+3.1),-.005,i*.66),(6,.02,.03),'PkG','course',bevel=0) for sx in(-1,1)]
        [cube(c,q,'PkPaper','wfr',bevel=.02) for c,q in(((-w-.08,-.05,(z0+z1)/2),(.16,.16,z1-z0+.3)),((w+.08,-.05,(z0+z1)/2),(.16,.16,z1-z0+.3)),((0,-.05,z1+.08),(2*w+.32,.18,.16)),((0,-.12,z0-.05),(2*w+.5,.5,.12)))]; cube((0,2.2,1.5),(6,.1,5),'PkK','dark',bevel=0); s.lamp((0,-2.2,2.4),(0,.5,1.6),35,1.)
        W_(s,(-gap,.62),35,wl or (.4,-.6,1.5),wf,lean=(6,0)); S_(s,(gap,.55),-20,sl or (1.5,-4,1.0),sf,lean=(10,0),**sk)
    return f
def leanout(s):
    """he leans out of the window and takes aim at a leg"""
    LO.flat(-60,-60,60,60,0,'HsGrass','grass'); LO.flat(-60,-9,60,3,.004,'HsPath','road'); R,PL=BK.bank(Tr((0,-3.0,0))@Rz(90),'run2'); w=V(PL['window']); k=V(PL['knee'][0]); f=V(PL['foot'][0]); hit=k.lerp(f,.35)+V((0,-.40,0)); s.PT['hit']=tuple(hit); s.PT['win']=tuple(w)
    S_(s,(w.x-.1,w.y-.30),38,tuple(hit),'yell',lean=(34,0),z=w.z-1.62,R=s.aim(hit,.50),L=REST); s.shoot('s')
def legonly(s):
    """in between: the column is half a noodle"""
    LO.flat(-30,-20,30,40,0,'HsPath','road'); g=root_('lg'); P,Q=V((0,0,.3)),V((0,0,4.2)); BK.fluted(P,Q,.44,.38,g,n=40); o=g.children[0]; import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.subdivide_edges(b,edges=[e for e in b.edges if abs((e.verts[0].co-e.verts[1].co).normalized().z)>.8],cuts=6); b.to_mesh(o.data); b.free(); BK.slab((0,-.05,.12),(1.15,1.3,.24),g); import melt
    s.half=lambda R:melt.melt(R,[o],lambda p:1.9-p[...,2]+.16*melt.wave(p,.4),(-.42,-.1,1.9),(1,0,.1),n=300,fly=50,fl=(.5,1.3),rad=.026,floor=.02,fringe=60,step=.07); s.PT['hit']=(-.42,-.2,1.9); T.bullet((-1.5,-.2,1.92),V((1,0,0)),1.0,1)
root_=PK.root
def limps(s): BK.country(); R,PL=BK.bank(Tr((0,1.,0))@Rz(74),'limp',noodle=0); BK.noodleleg(PL,0); s.PT.update(a=PL['foot'][0],b=PL['foot'][1])
def slower(s): BK.country(); R,PL=BK.bank(Tr((1.5,3.,0))@Rz(60),'kneel',noodle=0); BK.noodleleg(PL,0); s.PT['b']=PL['foot'][1]
SAT=Tr((0,9,0))@Rz(-14)
def satdown(s,door=0,heap=0,M=SAT,trees=1):
    BK.country(trees=trees); R,PL=BK.bank(M,'sat',noodle=0,door=door); k=V(PL['knee'][0]); f=V(PL['foot'][0]); PK.drape(tuple(k),tuple((k+f)/2+V((0,-.2,.0))),(f.x-.2,f.y-.3,.1),44,.036,.20,2,arc=.05); ball(tuple(k),(.8,.8,.5),'PkPaper','knee'); s.PT['door']=PL['door']; return PL
def arrive(s):
    """and then everybody else gets there"""
    satdown(s); C=H((.14,.20,-.42),(0,.2,-1),(-1,0,0),20)
    for i,((k,w),(x,y)) in enumerate(zip([('n','nana'),('t','taco')]+LINE[2:6],((-.1,-4.6),(-1.25,-4.1),(1.1,-4.0),(-2.3,-3.3),(2.2,-3.2),(.35,-3.2)))): who(s,k,w,(x,y),180+(i%3-1)*8,look=(0,6,2.),face='yell',R=CHEER if i%2==0 else C,L=C if i%2==0 else CHEER)
def vaultopen(s):
    BK.hall('-$10.00',1,vault_=0,rope=0); BK.vault((4.0,4.5,2.0),1); cube((4.0,4.38,2.0),(.1,.1,.1),'PkK','x'); r=random.Random(2); BK.burgers([(4.0+r.uniform(-1.15,1.15),4.1-r.random()*.25,1.0+r.random()*1.9) for _ in range(90)],3.2)
    g=Tr((2.2,3.5,2.0))@Rz(70); v=root_('vd',g); rods([((0,-.1,0),(0,.1,0),1.4)],'PkS','vdoor',64,v); rods([((0,-.16,0),(0,-.1,0),1.1)],'PkPaper','vdoor',64,v); brenda(s,look=(3.2,3,1.8),yaw=-170,at=(2.5,.2),R=REST,L=REST); s.PT['v']=(4.,4.,3.)
def heappts(c,d,n,seed=3,R=5.,H_=2.6,k=.42):
    """a slope of burgers that came out of a door at c, along d"""
    r=random.Random(seed); P=[]; side_=V((-d.y,d.x,0))
    for i in range(n):
        u=r.random()**.7; v=r.gauss(0,.33+.55*u); p=c+d*(u*R)+side_*v*1.6; z=max(0,H_*(1-u)**1.25*math.exp(-(v/(.55+.4*u))**2)); P.append((p.x,p.y,max(.0,z*r.uniform(.72,1.)-.05)))
    return P
def avalanche(s):
    PL=satdown(s,door=1); d=V((math.sin(math.radians(-14)),-math.cos(math.radians(-14)),0)); c=V(PL['door']); BK.burgers(heappts(V((c.x,c.y+.4,0)),d,1000,R=13.5,H_=3.3),4.3); r=random.Random(5); BK.burgers([(c.x+d.x*t+r.uniform(-1.9,1.9),c.y+d.y*t,1.4+r.uniform(0,2.6)) for t in[r.uniform(.3,5) for _ in range(34)]],4.3)
def heaplook(s):
    """they came all this way for it"""
    BK.country(trees=0,hills=1); BK.burgers([(x*1.0,-1.9+abs(r.gauss(0,.35)),.0+max(0,r.gauss(.12,.12))) for r in[random.Random(4)] for x in[r.uniform(-3.4,3.4) for _ in range(150)]],2.6)
    for i,((k,w),(x,y)) in enumerate(zip([('n','nana'),('t','taco')]+LINE[2:6],((.05,-.2),(-1.05,.2),(1.1,.15),(-2.0,.6),(2.05,.55),(.45,.95)))): who(s,k,w,(x,y),(i%3-1)*6,look=(x*.6,-2.4,.2),face='calm',R=REST,L=REST)
def nobody(s):
    """and then they had not come"""
    BK.country(trees=0); r=random.Random(4); BK.burgers([(r.uniform(-3.4,3.4),-1.9+abs(r.gauss(0,.35)),max(0,r.gauss(.12,.12))) for _ in range(150)],2.6)
    for i,((k,w),x) in enumerate(zip(LINE,(-2.6,-1.2,.1,1.3,2.6,3.6))): who(s,k,w,(x*1.9,17+i%3),180+(i%3-1)*9,look=(x*2,40,1.5),clip='09_01',t0=.62+.09*i)
def stamping(s):
    BK.hall('-$10.00',1); up=W((CX+.06,.12,CT+.17),(0,0,-1),(-1,0,0),50); brenda(s,look=(CX,.1,1.1),R=up); G=s.A['b'].grip('Right',0).translation; BK.slip(Tr((CX-.06,.10,CT+.025))@Rz(-62)@Rx(-90),k=1.15); BK.stamp(Tr(G+V((-.03,0,-.13)))); S_(s,(.30,-.05),88,(CX,.1,1.1),'calm'); s.PT['st']=(CX,.1,CT+.05)
def holdslip(sf='calm'):
    def f(s): BK.hall('-$10.00',1); S_(s,(.25,0),28,(.6,-.8,1.2),sf,R=H((.10,.40,-.26),(0,.5,1),(-1,0,0),40),L=REST); G=s.A['s'].grip('Right',0).translation; BK.slip(Tr(G+V((.02,-.05,.12)))@Rz(22)@Rx(-8),k=1.25); W_(s,(-.68,.25),60,(.5,-.6,1.2),'half')
    return f
ROADW=1.9
def roadhome(far=1):
    """the long way back"""
    BK.country(road=0,trees=0); base_=LO.flat(-ROADW,-80,ROADW,160,0,'HsPath','road'); HO.tree((-8,6),1.5); HO.tree((9,12),1.8); HO.tree((-12,20),1.7)
def walking(sf='calm',wf='calm',sl=None,wl=None):
    def f(s): roadhome(); W_(s,(-.50,0),4,wl or (.5,-1.6,1.5),wf,clip='37_01',t0=.62,L=REST,R=W((-.02,.05,.90),(.2,-.2,-1),(1,0,0),30)); S_(s,(.45,0),-4,sl or (-.5,-1.8,1.5),sf,clip='37_01',t0=.62,R=REST,L=W((.02,.05,.90),(-.2,-.2,-1),(-1,0,0),30))
    return f
def lastpage20(s):
    roadhome(); R,PL=BK.bank(Tr((-5.4,30,0))@Rz(-8),'sat',noodle=0,door=1); BK.burgers(heappts(V((-5.2,25.5,0)),V((.1,-1,0)),260,R=6,H_=2.6),4.6); W_(s,(-.50,0),4,(-.5,-9,1.3),'tired',clip='37_01',t0=.62,L=REST,R=W((-.02,.05,.90),(.2,-.2,-1),(1,0,0),30)); S_(s,(.45,0),-4,(.4,-9,1.2),'sad',clip='37_01',t0=.62,R=REST,L=W((.02,.05,.90),(-.2,-.2,-1),(-1,0,0),30))
# ------------------------------------------------------------------ the cover
def cover(s):
    R,PL=BK.bank(Tr((.5,7.6,-.2))@Rz(9),'run'); S_(s,(.50,-3.6),6,(-.2,-8,1.5),'yell',clip='09_01',t0=.62,L=H((.20,.40,.30),(0,.6,.9),(-1,0,0),40)); W_(s,(-.66,-3.3),4,(.2,-8,1.5),'happy',clip='09_01',t0=.95,R=None,L=None); G=s.A['s'].grip('Left',0).translation; BK.burgers([(tuple(G+V((0,-.03,.05))),Rz(90)@Rx(10))],2.2)
