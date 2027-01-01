"""subway.py : the subway of chapter 15. Metres, Z up. The train runs along X, we look towards +Y. Its floor is z=0, and so is the platform's.
entrance() the stairs in the street, gates() the way in, platform() with the tunnel mouth at the right, car() the inside and outside of the train, tunnel() what it drives through, linemap() the map.
The signs are the ones of the film In My Way. Names of materials decide how ink.py prints them: Sb... are flat tones, PkR is red, and red means Shrimp Detective or a crime."""
import bpy,math,random,os,json,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; AV=os.path.expanduser('~/w/av13/')
PK.COL.update(SbTile=(.80,.80,.79),SbBand=(.10,.10,.11),SbGrout=(.35,.35,.35),SbFloor=(.45,.45,.45),SbDark=(.004,.004,.004),SbCar=(.70,.70,.70),SbStripe=(.08,.08,.09),SbIn=(.82,.82,.80),SbSeat=(.20,.20,.21),SbFl=(.30,.30,.30),SbCeil=(.75,.75,.75),SbLamp=(.95,.95,.95),SbWall=(.10,.10,.10),SbEdge=(.88,.88,.86),SbRail=(.6,.6,.6),SbStreet=(.4,.4,.4),SbHouse=(.7,.7,.7),SbWin=(.05,.05,.05),PkBul=(.75,.72,.62),FlR=(.75,.06,.01),FlW=(.95,.85,.55),SbGlassK=(.004,.004,.004),SbMapW=(.92,.92,.90),PkMeat=(.75,.25,.22),PkFat=(.9,.8,.75))
def quad(P,mt,name='q'): return base.mesh(name,[tuple(p) for p in P],[(0,1,2,3)],m(mt),False)
def box(x0,x1,y0,y1,z0,z1,mt,name='b',bevel=0,parent=None): return cube(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),mt,name,parent,bevel=bevel)
def board(lines,at,w,h,size,yaw=0,bg='PkPaper',ink='PkInk',frame=1,name='bd',gap=1.12,tilt=0):
    """a sign on a wall. lines: words, or (words, share of the size). at: its middle, faces -Y at yaw 0"""
    g=root(name,Tr(at)@Rz(yaw)@Rx(tilt))
    if frame: cube((0,.02,0),(w+.07,.04,h+.07),'PkK',name+'f',g,bevel=.005)
    cube((0,0,0),(w,.05,h),bg,name+'p',g,bevel=.004); L=[(l,1.) if isinstance(l,str) else l for l in lines]; H=sum(k for _,k in L)*size*gap; z=H/2
    for l,k in L:
        if l[0]=='~': squig((0,-.032,z-k*size*gap/2),w*.74*len(l)/4,size*k*.55,ink,g); z-=k*size*gap; continue
        words(l,(0,-.032,z-k*size*gap/2),size*k,ink,parent=g); z-=k*size*gap
    return g
RULES=['~~~~','~~~','~~~~']; WALK=['~~',('~~~~',.8)]; SMOKE=['~~~~',('~~~',.75)]; FISH=[('~~~',1.2),('~~~~',.8)]      # no words on a sign that the reader is not meant to read (Ken)
def squig(at,w,h,mt='PkInk',parent=None):
    x,y,z=at; n=max(8,int(w/h*7)); P=[(x-w/2+w*i/n,y,z+h*.42*math.sin(i*2.1)*(.55+.45*math.sin(i*.83))) for i in range(n+1)]; return rods([(P[i],P[i+1],h*.085) for i in range(n)],mt,'squig',5,parent)
def tiles(x0,x1,y,z0,z1,band=(1.0,1.25),step=.62,k=.012,name='tile'):
    """a tiled wall that faces -Y, with a dark band. The lines between the tiles are thin boxes"""
    box(x0,x1,y,y+.1,z0,z1,'SbTile',name); box(x0,x1,y-.012,y,z0+band[0],z0+band[1],'SbBand',name+'band'); G=[]; z=z0; r=0
    while z<z1:
        if not(band[0]-.01<z-z0<band[1]+.01): G.append(((x0,y-.003,z),(x1,y-.003,z),k/2))
        for i in range(int((x1-x0)/step)+1):
            x=x0+(i+.5*(r%2))*step
            if x<x1 and not(band[0]-.32<z-z0<band[1]): G.append(((x,y-.003,z),(x,y-.003,min(z1,z+.31)),k/2))
        z+=.31; r+=1
    rods(G,'SbGrout',name+'grout',4)
# ------------------------------------------------------------------ the street, and the stairs down
def entrance(night=0):
    """a hole in the pavement with stairs, a rail round it and a sign over it. The stairs go away from us, down and to +Y"""
    S=60; W=1.5; L=5.2; N=17; D=3.9
    for a in((-S,-W,-S,S),(W,S,-S,S),(-W,W,-S,0),(-W,W,L,S)): quad([(a[0],a[2],0),(a[1],a[2],0),(a[1],a[3],0),(a[0],a[3],0)],'SbStreet','ground')
    for i in range(N): y=i*L/N; z=-(i+1)*D/N; box(-W,W,y,y+L/N+.02,z-.25,z,'SbDark' if i>8 else 'SbFl' if i>4 else 'SbTile','step'); box(-W,W,y,y+.05,z-.002,z+.004,'SbEdge' if i<9 else 'SbDark','nose')
    for sx in(-1,1): quad([(sx*W,0,0),(sx*W,L,0),(sx*W,L,-6),(sx*W,0,-6)],'SbDark','swall')
    quad([(-W,L,0),(W,L,0),(W,L,-6),(-W,L,-6)],'SbDark','swall')
    for sx in(-1,1): box(sx*W-.09,sx*W+.09,-.1,L+.1,0,.95,'SbTile','para',.02); box(sx*W-.13,sx*W+.13,-.14,L+.14,.95,1.05,'SbEdge','cope',.02)
    box(-W,W,L-.05,L+.13,0,.95,'SbTile','para',.02); rods([((sx*W,-.05,0),(sx*W,-.05,3.0),.06) for sx in(-1,1)],'PkK','post',12); g=board([('SUBWAY',1.)],(0,-.05,2.72),3.3,.74,.62,name='sub',bg='PkK',ink='PkPaper',frame=0)
    for sx in(-1,1): ball((sx*W,-.05,3.18),.36,'SbLamp','globe')
    rg=random.Random(3); x=-24
    while x<24:
        w=rg.uniform(3.6,5.4); h=rg.uniform(6,11); box(x,x+w-.05,11,14,0,h,'SbHouse','house'); n=max(2,round(w/1.4))
        for k in range(int((h-3.4)/1.9)): [box(x+w*(i+.5)/n-.33,x+w*(i+.5)/n+.33,10.94,11,3.2+k*1.9,4.4+k*1.9,'SbWin','hw') for i in range(n)]
        box(x+.3,x+w-.35,10.93,11,.4,2.3,'SbWin','hw'); x+=w
# ------------------------------------------------------------------ the gate
GX=0.
def gate(x=0.,y=0.,bar=1):
    """one lane of the turnstiles: two cabinets along X and an arm between them. People walk to +X"""
    for sy in(-1,1): box(x-.55,x+.55,y+sy*.52-.13,y+sy*.52+.13,0,1.0,'SbCar','cab',.03); box(x-.57,x+.57,y+sy*.52-.15,y+sy*.52+.15,1.0,1.05,'PkK','cabt',.01); box(x-.42,x-.30,y+sy*.52-.05,y+sy*.52+.05,1.05,1.056,'PkPaper','slot')
    if bar: rods([((x,y-.39,.92),(x,y+.36,.92),.042),((x,y-.39,.92),(x+.28,y+.12,.55),.036),((x,y-.39,.92),(x-.28,y+.12,.55),.036)],'PkK','arm',12); ball((x,y-.39,.90),.15,'PkK','hubb')
LX=-5.0      # the ladder down from the street
def gates(signs=(None,None)):
    """the hall under the manhole: a ladder at the left, the pay booth, one lane to go through, and two signs as large as a door. signs: the words of each, or None for squiggles"""
    quad([(-30,-12,0),(30,-12,0),(30,3.2,0),(-30,3.2,0)],'SbFloor','ground'); tiles(-14,14,3.2,0,4.4); box(-30,30,-12,3.4,4.4,4.5,'SbCeil','ceil')
    gate(0,0); gate(0,1.04,1); box(-.55,.55,1.96,3.2,0,1.0,'SbCar','cab',.03)
    [board(t or ['~~~~','~~~'],(x,3.08,2.95),w,1.5,.48,name='pay') for t,x,w in zip(signs,(.15,6.9),(3.9,3.7))]
    box(-2.95,-1.25,1.75,3.1,0,1.02,'SbCar','booth',.02); box(-3.0,-1.2,1.70,3.1,2.05,2.32,'PkK','booth',.02); [box(x-.05,x+.05,1.75,1.85,1.02,2.05,'SbCar','booth',0) for x in(-2.90,-1.30)]; box(-3.0,-1.2,1.62,1.9,1.0,1.06,'PkK','booth',.01); squig((-2.1,1.69,2.18),1.1,.16,'PkPaper')
    n=40; base.mesh('manh',[(LX+.62*math.cos(2*pi*i/n),1.9+.62*math.sin(2*pi*i/n),4.39) for i in range(n)],[tuple(range(n))],m('SbDark'),False)
    rods([((LX+q*.27,2.45,0),(LX+q*.27,2.45,4.5),.035) for q in(-1,1)]+[((LX-.27,2.45,.3+.31*i),(LX+.27,2.45,.3+.31*i),.022) for i in range(14)],'SbSeat','ladder',10)
# ------------------------------------------------------------------ the platform
PF=-1.62      # its edge
MOUTH=9.
def platform(mouth=1,track=1,sign_='PLATFORM 2',x0=-22,ads=1,stop=None):
    """the platform is between us and the train. The tunnel starts at x=MOUTH, to the right"""
    x1=MOUTH if mouth else 22; quad([(x0,-12,0),(x1,-12,0),(x1,PF,0),(x0,PF,0)],'SbFloor','ground'); box(x0,x1,PF-.34,PF,-.02,.006,'SbEdge','edge'); quad([(x0,PF,0),(x1,PF,0),(x1,PF,-1.1),(x0,PF,-1.1)],'SbDark','pit'); quad([(x0,PF,-1.1),(40,PF,-1.1),(40,2.2,-1.1),(x0,2.2,-1.1)],'SbDark','pit')
    rods([((x0,y,-.98),(40,y,-.98),.05) for y in(-.75,.75)],'SbRail','rail',8); tiles(x0,x1,2.2,-1.1,3.7,band=(2.1,2.35)); box(x0,x1,-12,2.3,3.7,3.8,'SbCeil','ceil')
    for i in range(int((x1-x0)/4)+1): box(x0+i*4-.75,x0+i*4+.75,-4.6,-4.42,3.6,3.7,'SbLamp','lamp')
    if ads:
        for i,(L,x) in enumerate(((WALK,-11.6),(SMOKE,-7.4),(FISH,-2.8),(RULES,1.6),(SMOKE,5.8))): board(L,(x,2.15,1.95),1.9 if i!=3 else 2.3,1.0,.24 if i!=3 else .22,name='ad')
    if sign_: board([sign_],(-1.6,-4.0,3.1),3.0,.52,.36,name='psign',bg='PkK',ink='PkPaper',frame=0); rods([((x,-4.0,3.3),(x,-4.0,3.75),.03) for x in(-2.8,-.4)],'PkK','hang',8)
    if mouth: mouthwall()
def mouthwall(x=MOUTH):
    """the wall across the end, with the round black hole of the tunnel"""
    n=40; R=1.95; cy=.0; cz=1.0; P=[]; A=[]
    for i in range(n+1): a=-.30+(pi+.60)*i/n; A.append((cy+R*math.cos(a),cz+R*math.sin(a)))
    A=[(A[0][0],-1.1)]+A+[(A[-1][0],-1.1)]
    out=[]
    for y,z in A: # push to the frame of the wall
        d=V((y-cy,z-cz)); k=9./max(abs(d.x),abs(d.y),1e-6); q=V((cy,cz))+d*k; out.append((q.x,max(-1.1,q.y)))
    k=len(A); base.mesh('mwall',[(x,y,z) for y,z in A]+[(x,y,z) for y,z in out],[(i,i+1,k+i+1,k+i) for i in range(k-1)],m('SbTile'),False)
    rods([((x-.02,*A[i]),(x-.02,*A[i+1]),.11) for i in range(k-1)],'SbStripe','mring',10)
    base.mesh('mblack',[(x+.6,-9,-1.2),(x+.6,9,-1.2),(x+.6,9,8),(x+.6,-9,8)],[(0,1,2,3)],m('SbDark'),False)
# ------------------------------------------------------------------ the train
CH=2.35; HW=1.4; DOORS=(-6.6,-2.2,2.2,6.6); WZ=(.92,1.86)
def car(x0=-9,x1=9,near=0,far=1,poles=(-3.4,-1.0,1.0,3.4),seats=1,glass='black',rail=1,ads=1,open_=(),strip=1,ndoors=None,hole=None,ends=1,lamp=1,off=(),seatsn=0,opensky=0):
    """near: the wall on our side, seen from outside. far: the wall behind them. glass 'black' in the far windows. open_: doors on our side that stand open. hole: number of the far window whose glass is gone. off: things that somebody has carried away: 'seat1', 'pole2'"""
    quad([(x0,-HW,0),(x1,-HW,0),(x1,HW,0),(x0,HW,0)],'SbFl','cfloor')
    if not opensky: quad([(x0,-HW,CH),(x1,-HW,CH),(x1,HW,CH),(x0,HW,CH)],'SbCeil','cceil')
    if lamp and not opensky:
        for i in range(int((x1-x0)/2.2)): box(x0+.5+i*2.2,x0+2.0+i*2.2,-.10,.10,CH-.05,CH-.01,'SbLamp','clamp')
    if ends:
        for x in(x0,x1): quad([(x,-HW,0),(x,HW,0),(x,HW,CH),(x,-HW,CH)],'SbIn','cend')
    def wall(y,s,out):
        """s: 1 far, -1 near. Between two doors there are two windows"""
        D=[d for d in DOORS if x0<d<x1]; E=[x0]+[v for d in D for v in(d-.72,d+.72)]+[x1]; a,b=(y,y+.09) if s>0 else (y-.09,y); mt='SbCar' if out else 'SbIn'; n=0
        for i in range(0,len(E),2):
            p,q=E[i],E[i+1]
            if q-p<.3: continue
            w=(q-p)/2; box(p,q,a,b,-.35 if out else 0,WZ[0],mt,'cw'); box(p,q,a,b,WZ[1],CH+(.45 if out else 0),mt,'cw')
            for j in(0,1):
                l,r=p+j*w,p+(j+1)*w; box(l,l+.10,a,b,WZ[0],WZ[1],mt,'cw'); box(r-.10,r,a,b,WZ[0],WZ[1],mt,'cw'); wx=(l+r)/2
                if glass=='black' and s>0 and n!=hole: quad([(l+.1,y+.05,WZ[0]),(r-.1,y+.05,WZ[0]),(r-.1,y+.05,WZ[1]),(l+.1,y+.05,WZ[1])],'SbGlassK','pane')
                rods([((l+.1,y-.012*s,z),(r-.1,y-.012*s,z),.018) for z in WZ]+[((xx,y-.012*s,WZ[0]),(xx,y-.012*s,WZ[1]),.018) for xx in(l+.1,r-.1)],'SbSeat','wfr',6); n+=1
            if out: box(p,q,a-.012,a,.35,.62,'SbStripe','cstr')
        for d in D:
            op=(d in open_) and s<0
            for k in(-1,1):
                l,r=(d+k*.36-.36+k*(.66 if op else 0),d+k*.36+.36+k*(.66 if op else 0)); aa,bb=(a+.02,b-.02) if not op else (a-.05,a-.01)
                box(l,r,aa,bb,0,.80,mt,'cd'); box(l,r,aa,bb,WZ[1],2.06,mt,'cd'); box(l,l+.13,aa,bb,.80,WZ[1],mt,'cd'); box(r-.13,r,aa,bb,.80,WZ[1],mt,'cd')
                if s>0: quad([(l+.13,bb,.80),(r-.13,bb,.80),(r-.13,bb,WZ[1]),(l+.13,bb,WZ[1])],'SbGlassK','pane')
            box(d-.72,d+.72,a,b,2.06,CH+(.45 if out else 0),mt,'cd')
            if not op: rods([((d,a if s<0 else y-.005,0),(d,a if s<0 else y-.005,2.06),.012)],'SbSeat','cdl',6)
    if far: wall(HW,1,0)
    if near: wall(-HW,-1,1)
    D=[d for d in DOORS if x0<d<x1]; E=[x0]+[v for d in D for v in(d-.72,d+.72)]+[x1]
    if seats:
        k=0
        for i in range(0,len(E),2):
            p,q=E[i]+.12,E[i+1]-.12
            if f'seat{k}' not in off: box(p,q,HW-.52,HW-.02,.38,.47,'SbSeat','seat',.03); box(p,q,HW-.10,HW-.02,.47,.90,'SbSeat','seat',.02); box(p+.1,q-.1,HW-.42,HW-.04,0,.38,'SbIn','seatb')
            k+=1
    for i,x in enumerate(poles):
        if f'pole{i}' not in off: rods([((x,-.15,0),(x,-.15,CH),.021)],'SbRail','pole',14)
    if rail: rods([((x0,y,1.98),(x1,y,1.98),.016) for y in((.72,) if near==0 else (-.72,.72))],'SbRail','hrail',10)
    if ads and far:
        for i,x in enumerate((-7.7,-5.5,-3.3,-1.1,1.1,3.3,5.5,7.7)):
            if x0<x<x1: board(['~~~' if i%2 else '~~~~'],(x,HW-.03,2.09),1.5,.30,.17,name='cad',frame=0)
BZ=HW-.27
def seat(x): return dict(M=Tr((x,BZ+.02,0)))
# ------------------------------------------------------------------ the tunnel on our side of the train
def tunnel(lamps=(0,),y=-6.):
    """a floor of dark gravel, a rail, and the pillars that rush past"""
    quad([(-40,-14,-.62),(40,-14,-.62),(40,-HW-.12,-.62),(-40,-HW-.12,-.62)],'SbWall','gravel'); box(-40,40,-2.05,-1.75,-.62,-.12,'SbDark','ledge'); box(-9.5,9.5,-1.45,1.45,-.8,-.35,'SbDark','under')
    quad([(-90,1.6,-1),(90,1.6,-1),(90,1.6,60),(-90,1.6,60)],'SbDark','tback'); rods([((-40,y,TZ+.09),(40,y,TZ+.09),.045) for y in(-2.45,-3.85)],'SbRail','trail',8); [box(-7+i*.8,-6.72+i*.8,-4.25,-2.1,TZ,TZ+.05,'SbDark','sleeper') for i in range(18)]; streaks()
def streaks(n=26,seed=4):
    """the train goes by: thin black strokes along its side, above and below the windows"""
    r=random.Random(seed); P=[];F=[]
    for i in range(n):
        x=r.uniform(-7,6); l=r.uniform(.8,3.2); z=r.uniform(-.25,.84) if i%5<3 else r.uniform(1.96,2.72); w=r.uniform(.008,.022); y=-HW-.13; j=len(P); P+=[(x,y,z),(x+l*.75,y,z-w),(x+l,y,z),(x+l*.75,y,z+w)]; F.append((j,j+1,j+2,j+3))
    base.mesh('streaks',P,F,m('SbDark'),False)
TZ=-.62      # where people in the tunnel stand
# ------------------------------------------------------------------ the map
STOPS=('FIRST STREET','SECOND STREET','THIRD STREET','LAST STREET')
def linemap(at=(0,1.30,1.45),w=2.6,h=.95):
    """the map over the seats: four stops, and a line that goes on past the last one, off the edge"""
    g=root('map',Tr(at)); cube((0,.02,0),(w+.06,.04,h+.06),'PkK','mapf',g,bevel=.004); cube((0,0,0),(w,.05,h),'SbMapW','mapp',g,bevel=.003); X=[-w*.40,-w*.17,w*.06,w*.27]; Z=[h*.20,h*.08,-h*.04,-h*.16]
    P=[(x,-.034,z) for x,z in zip(X,Z)]+[(w*.5,-.034,-h*.46)]; rods([(P[i],P[i+1],.022) for i in range(4)],'PkInk','mapl',8,g)
    for (x,y,z),s in zip(P,STOPS): ball((x,y,z),(.095,.03,.095),'PkInk','mapd',g); ball((x,y-.012,z),(.058,.03,.058),'PkPaper','mapd',g); a,b=s.split(' '); words(a,(x+.02,-.03,z+.155),.088,parent=g); words(b,(x+.02,-.03,z+.075),.060,parent=g)
    return g
# ------------------------------------------------------------------ people
def _f(mod,fn): return lambda:getattr(__import__(mod),fn)()
def inspector():
    """the ticket inspector: new in this chapter"""
    import uniform as U,folk as FO
    CS1='outfit_male_casualsuit01'; h=U.man('caucasian',.8,'min','skin_old_caucasian_male.jpg','hair_short02',CS1,(.020,.020,.024),'eyes_grey.png','eyebrows_eyebrow008',{'head/head-rectangular':.6,'nose/nose-scale-depth-incr':.6},{'mouth-corner-puller':-.15}); FO.grey_hair(h,(.10,.09,.085),(.50,.48,.45),.6); U.cap(h,(.020,.020,.024)); U.dress(h,CS1,'TICKETS',(.95,.95,.95),size=.034); return h
PEOPLE=dict(clown=_f('oldcast','clown'),cyclops=_f('cyclops','cyclops'),librarian=_f('noise','librarian'),chips=_f('noise','chips'),elbows=_f('noise','elbows'),bread=_f('noise','bread'),mime=_f('noise','mime'),pig=_f('folk','pig'),granny=_f('folk','granny'),cop=_f('uniform','cop'),inspector=inspector,office=_f('uniform','office'),burglar0=lambda:__import__('hunt').burglar(0),burglar1=lambda:__import__('hunt').burglar(1),burglar2=lambda:__import__('hunt').burglar(2))
# ------------------------------------------------------------------ Mr. Finley, from chapter 13's avatars
class Doll:
    def __init__(s,objs,mouth,yaw=0,at=(0,0),M=None): s.M=M or Matrix(); s._m=V(mouth); s.d=dict(yaw=yaw,at=at); s.p=type('P',(),{})(); s.p.parts={o.name:o for o in objs}; s.meta={}
    def mouth(s,t=0): return s._m
    def world(s,t=0): return s.M
def load(f,prefix,M):
    with bpy.data.libraries.load(AV+f+'.blend') as (a,b): b.objects=[n for n in a.objects if n.startswith(prefix+'~')]
    for o in b.objects: bpy.context.scene.collection.objects.link(o); o.matrix_world=M@o.matrix_world
    return list(b.objects)
def finley(M,pose='fall'):
    J=json.load(open(AV+'fin.json'))[pose]; O=load('fin','fin_'+pose,M)+load('fin','kart_'+pose,M); d=Doll(O,M@V(J['lip']),0,tuple(M.translation)[:2],M); d.meta=J; return d
def tongue_(o,d,p,L,w,k,ph=0,n=22):
    """one lick of fire in the plane: from o along d, p is across. Fat near its foot, a long thin tip that curls to the side k"""
    A=[];B=[]
    for i in range(n+1):
        t=i/n; c=o+d*L*t+p*k*L*(.20*t**2.2-.10*math.sin(pi*t)); q=w*math.sin(pi*min(1.,.36+t*.64))**1.25; A.append(c+p*q); B.append(c-p*q)
    return A+B[::-1]
def flames(R,at,size,wind=(0,0,0),seed=1,front=1,n=9):
    """fire round a head: one clear shape. Red with a black line round it, a white core behind the head so that the head stands out, a few sparks. It always faces the camera. n<8: a small lick without a core"""
    cam=R.sc.camera; q=cam.matrix_world.to_quaternion(); X,Y,Z=q@V((1,0,0)),q@V((0,1,0)),q@V((0,0,1)); C=V(at); w=V(wind); r=random.Random(seed); d=V((0,0,1))+w; d=(X*d.dot(X)+Y*d.dot(Y)); g=max(.7,d.length); d=d.normalized() if d.length>.05 else Y; p=Z.cross(d).normalized()
    if n<8: T_=((0,1.9,.30),(-.42,1.2,.24),(.42,1.35,.24))
    else: T_=((.02,2.55,.36),(-.44,2.05,.33),(.47,2.15,.33),(-.86,1.35,.27),(.88,1.45,.27))      # where it stands across, how long, how wide
    def layer(mt,k,dep):
        P=[];F=[]; o0=C-Z*dep; m_=36
        for i in range(m_): a=2*pi*i/m_; P.append(o0+(p*math.cos(a)*.98+d*(math.sin(a)*.80-.06))*size*k)
        F.append(tuple(range(m_)))
        for i,(u,L,wd) in enumerate(T_):
            s=1 if u>0 else -1; e=1+.10*math.sin(seed*2.1+i*1.7); o=o0+p*u*size*k*.80-d*size*k*.30*abs(u); T=tongue_(o,(d+p*u*.26).normalized(),p,L*size*k*g**.4*e,wd*size*k*1.28,s*(1 if i else (-1)**seed)); j=len(P); P+=T; n_=len(T)//2; F+=[(j+a,j+a+1,j+2*n_-2-a,j+2*n_-1-a) for a in range(n_-1)]
        base.mesh('fire_'+mt,[tuple(v) for v in P],F,m(mt),False)
    layer('FlR',1.,size*1.05)
    if n<8: return
    layer('FlW',.66,size*.95)
    P=[];F=[]; o0=C-Z*size*1.05      # sparks
    for u,h,z in((-.62,2.15,.16),(.30,2.95,.13),(.86,2.0,.12)): T=tongue_(o0+p*u*size+d*h*size*g**.4,d,p,size*z*2.4,size*z,1 if u>0 else -1); j=len(P); P+=T; n_=len(T)//2; F+=[(j+a,j+a+1,j+2*n_-2-a,j+2*n_-1-a) for a in range(n_-1)]
    base.mesh('fire_spark',[tuple(v) for v in P],F,m('FlR'),False)
# ------------------------------------------------------------------ things
def loot_(name,M,k=1.):
    import loot as LO
    t=LO.MAKE[name](); t.root.matrix_world=M@Matrix.Scale(k,4); return t
def sack(M,k=1.,words=('LOTS OF','CRIMES')):
    import hunt as H; o=H.sack(words,1.12); o.matrix_world=M@Matrix.Scale(k,4); return o
def bread_(M,k=1.):
    import goods as G; o=G.bread(); o.matrix_world=M@Matrix.Scale(k,4); return o
def cane(M):
    import deli as D; o=D.cane(); o.matrix_world=M; return o
def pastrami(M,k=1.,seed=1):
    import deli as D; o=D.slice_obj(seed); o.matrix_world=M@Matrix.Scale(k,4); o.name='pastrami'; return o
def cuffs(A,B,da,db):
    """handcuffs round two wrists. da, db: the way the forearms run"""
    L=[]; E=[]
    for c,d,o in((V(A),V(da),V(B)),(V(B),V(db),V(A))):
        d.normalize(); n=24; x=(o-c); x=(x-d*x.dot(d)).normalized(); y=d.cross(x); P=[c+(x*math.cos(2*pi*i/n)+y*math.sin(2*pi*i/n))*.050 for i in range(n)]; L+=[(P[i],P[(i+1)%n],.0125) for i in range(n)]; E.append(c+x*.06)
    a,b=E; Q=[a.lerp(b,i/6)-V((0,0,.035*math.sin(pi*i/6))) for i in range(7)]; L+=[(Q[i],Q[i+1],.010) for i in range(6)]; return rods(L,'SbRail','badgecuffs',10)
def bullet(at,d,k=1.):
    d=V(d).normalized(); o=base.lathe([(0,-.55),(.24,-.55),(.24,.12),(.21,.32),(.13,.50),(0,.58)],m('PkBul'),32,'bullet',None); o.matrix_world=Tr(at)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4); return o
def tongue(P,r=.017):
    """a frog's tongue along a line of points"""
    from people import mat
    mt=mat('Tongue',(.80,.10,.10),.3); rods([(P[i],P[i+1],r*(1.+.25*math.sin(i*2.))) for i in range(len(P)-1)],'PkR','bagtongue',12); ball(P[-1],r*3.4,'PkR','bagtongue')
def curtain(x0,x1,y=HW+.02,z=WZ[1],L=.95,n=90,seed=2,wind=-.35,cut=None):
    """a window that is spaghetti: noodles that hang from the frame and blow"""
    import melt; r=random.Random(seed); A=[]
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n+r.uniform(-.01,.01); l=L*r.uniform(.7,1.25); ph=r.uniform(0,6); P=[]
        for j in range(26): u=j/25; P.append((x+wind*u**1.6*.5+.022*math.sin(u*9+ph),y-.10*u-.26*u*u*r.uniform(.9,1.1)+.012*math.cos(u*8+ph),z-l*u*(1-.10*u)))
        A.append(np.array(P))
    return melt.tubes(A,.0098)

def hit(x=-.74,z=1.40,r=.40,y=HW+.02,n=84,seed=5,out=-1,crack='PkPaper',short=1.):
    """the one window he shot: a round hole whose rim is spaghetti, and cracks. The same hole in every panel. out: the side the noodles hang to, -1 towards us. short: how far the ones along the top hang into the hole, less when he has his head in it. crack: black where the pane is seen against the light inside"""
    import melt; g=random.Random(seed); C=[]; A=[]
    for i in range(13):
        a=2*pi*i/13+g.uniform(-.12,.12); p=V((x+r*math.cos(a),y,z+r*math.sin(a))); l=g.uniform(.10,.30); q=p+V((math.cos(a+.25)*l,0,math.sin(a+.25)*l*.8)); q.z=min(WZ[1]-.04,max(WZ[0]+.04,q.z)); w=q+V((math.cos(a-.2)*l,0,math.sin(a-.2)*l*.7)); w.z=min(WZ[1]-.03,max(WZ[0]+.03,w.z)); C+=[(p,q,.006),(q,w,.0035)]
    rods(C,crack,'crack',6)
    for i in range(n):
        a=2*pi*i/n; q=r*g.uniform(.92,1.10); o=V((x+q*math.cos(a),y,z+q*math.sin(a))); l=g.uniform(.16,.42)*(short if math.sin(a)>.15 else 1.); ph=g.uniform(0,6); A.append(np.array([(o.x+.02*math.sin(u*8+ph)-.10*u*u,y+out*(.03+.09*u),o.z-l*u*u) for u in[k/18 for k in range(19)]]))
    for t in range(5): A.append(np.array([(x+(r+.012*math.sin(3*a+t))*math.cos(a),y+out*(.02+.01*t),z+(r+.012*math.cos(4*a+t))*math.sin(a)) for a in[1.6*pi*k/18+t for k in range(19)]]))
    return melt.tubes(A,.0098)
# ------------------------------------------------------------------ December 31: the rewrite
def tracks(P,name='track'):
    """burning tyres leave marks along a line of points (chapter 13's)"""
    P=[V((*q,0)) for q in P]
    for o in(-.40,.40):
        L=[];F=[]
        for i,q in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); u=V((-d.y,d.x,0)); L+=[q+u*(o-.075)+V((0,0,.012)),q+u*(o+.075)+V((0,0,.012))]
            if i: j=2*i; F.append((j-2,j-1,j+1,j))
        base.mesh(name,L,F,m('PkK'),False)
def lane(lines=None,at=(0,5.6,3.4),w=8.,h=3.,size=.9,dash=1):
    """the go-kart lane beside the train, seen from the train. lines: a sign as large as a house, with its own lamps"""
    quad([(-60,7.,-1),(60,7.,-1),(60,7.,40),(-60,7.,40)],'SbDark','lwall'); quad([(-60,-9,0),(60,-9,0),(60,7.,0),(-60,7.,0)],'SbDark','ground'); quad([(-60,-1.5,.01),(60,-1.5,.01),(60,2.1,.01),(-60,2.1,.01)],'SbWall','laner')
    for y in(-1.5,2.1): quad([(-60,y-.07,.02),(60,y-.07,.02),(60,y+.07,.02),(-60,y+.07,.02)],'PkPaper','lline')
    if lines:
        x,y,z=at; box(x-w/2-.28,x+w/2+.28,y,y+.1,z-h/2-.28,z+h/2+.28,'PkR','lfr'); box(x-w/2-.12,x+w/2+.12,y-.03,y,z-h/2-.12,z+h/2+.12,'PkK','lfr2'); board(lines,(x,y-.06,z),w,h,size,name='lsign',frame=0)
        for s_ in(-1,1): rods([((x+s_*w*.32,y,z+h/2),(x+s_*w*.32,y,z+h/2+9),.05)],'SbRail','lhang',8)
        for i in range(5): q=x+w*(i-2)*.21; rods([((q,y,z+h/2+.2),(q,y-.8,z+h/2+.75),.03)],'SbRail','larm',8); box(q-.32,q+.32,y-1.0,y-.62,z+h/2+.62,z+h/2+.86,'SbLamp','llamp',.03)
def passing(name='THIRD STREET',y=HW+1.5):
    """another station goes by outside the black windows"""
    tiles(-9,9,y,-.5,3.2,band=(2.3,2.5)); board(name.split(' '),(1.18,y-.05,1.52),1.55,.86,.36,name='pst'); r=random.Random(3); P=[];F=[]
    for i in range(24): x=r.uniform(-4,3); l=r.uniform(.8,2.6); z=r.uniform(.8,1.95); w=r.uniform(.006,.016); j=len(P); P+=[(x,y-.3,z),(x+l*.75,y-.3,z-w),(x+l,y-.3,z),(x+l*.75,y-.3,z+w)]; F.append((j,j+1,j+2,j+3))
    base.mesh('streaks',P,F,m('SbDark'),False)
def wallet(M,k=1.,open_=0):
    """a red wallet, far too large, with money looking out of it"""
    g=root('bagwallet',M@Matrix.Scale(k,4)); cube((0,0,0),(.30,.06,.20),'PkR','bagwalletb',g,bevel=.015); cube((.01,-.012,.10),(.26,.015,.07),'PkPaper','bagwalletm',g,bevel=.002); cube((-.02,.010,.115),(.24,.012,.07),'PkPaper','bagwalletm',g,bevel=.002); cube((.12,-.034,0),(.07,.012,.055),'PkK','bagwalletc',g,bevel=.004); return g
def shells(at,k=1.,top=1.02,w=.78):
    """the shell game: a box on its end and three cups"""
    x,y=at; box(x-w/2,x+w/2,y-.22,y+.22,0,top-.03,'PkS','crate',.01); box(x-w/2-.04,x+w/2+.04,y-.26,y+.26,top-.04,top,'PkK','crate',.01)
    for i in(-1,0,1): o=base.lathe([(.0,.19),(.062,.19),(.070,.17),(.098,.0),(.088,.0),(.05,.10)],m('PkR' if 0 else 'PkPaper'),36,'bagcup',None,False); o.location=(x+i*.25,y-.04+.03*(i%2),top); o.scale=(k,)*3
    for i in(-1,0,1): rods([((x+i*.25-.0,y-.04+.03*(i%2),top+.045),(x+i*.25,y-.04+.03*(i%2),top+.075),.093*k)],'PkK','bagcupb',30)
def cap(at,tilt=(0,0,0),k=1.):
    """the inspector's cap without the inspector"""
    from base import lathe
    L=[lathe([(.0,.085),(.09,.083),(.128,.070),(.132,.058),(.108,.034),(.100,.030)],m('PkK'),40,'badgecap',None,False),lathe([(.100,.030),(.099,0),(.094,0)],m('PkS'),40,'badgecap',None,False),cube((0,-.115,-.004),(.15,.075,.006),'PkK','badgecap',None,(20,0,0),.002),cube((0,-.118,.050),(.045,.010,.038),'PkPaper','badgecap',None,(-14,0,0),.002)]; M=Tr(at)@Rz(tilt[2])@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); bpy.context.view_layer.update()
    for o in L: o.matrix_world=M@o.matrix_world

def halfdeck(at,gap=.10,k=2.4):
    """a deck of cards that has just been cut in half"""
    import den as D; D.art()
    for s_ in(-1,1): o=D.half(s_); o.name='bagdeck'; o.matrix_world=Tr((at[0]+s_*gap/2,at[1],at[2]))@Rz(-90-s_*7)@Matrix.Scale(k,4)
def katana(G,to,k=1.5):
    """the frogs' sword: held at G, its blade through the place to"""
    import den as D
    z=(V(to)-V(G)).normalized(); x=z.cross(V((0,0,1))).normalized(); y=z.cross(x); o=D.katana(); o.name='bagkatana'; M=Matrix((x,y,z)).transposed().to_4x4(); o.matrix_world=Tr(G)@M@Matrix.Scale(k,4); return o
def table(at,w=1.0,top=1.0):
    x,y=at; box(x-w/2,x+w/2,y-.24,y+.24,top-.07,top,'PkK','ctable',.01); [box(x+a*(w/2-.07)-.03,x+a*(w/2-.07)+.03,y+b*.18-.03,y+b*.18+.03,0,top-.06,'PkS','ctable',0) for a in(-1,1) for b in(-1,1)]
