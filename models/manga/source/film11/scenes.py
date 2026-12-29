"""scenes.py : what stands where in the panels of JOY RIDE. Each function returns a scene, which film.py fills in. s: Shrimp Detective, w: Salandra, o: whoever runs the ride.
The wheel and the booth face us (-Y). The coaster runs to the right (+X). Salandra left, Shrimp in the middle, whoever gets shot on the right."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import park as PK
from park import Tr,Rx,Ry,Rz
pi=math.pi
UP_=lambda **k:dict(at=(.16,.05,.60),dir=(.05,0,1),palm=(0,1,0),grip=4,pole=(1,0,-.2),**k)
LAP=lambda **k:dict(at=(.10,.30,-.16),dir=(-.3,1,-.2),palm=(0,0,-1),grip=22,pole=(.9,-.4,-.6),**k)
BAR=lambda **k:dict(at=(.16,.44,-.02),dir=(-.1,.8,-.5),palm=(0,-.4,-1),grip=60,pole=(.9,-.3,-.7),**k)
CLASP=dict(R=dict(at=(.05,.24,-.02),dir=(-.5,.3,.9),palm=(-1,0,0),grip=30,pole=(.9,-.2,-.8)),L=dict(at=(.05,.24,.0),dir=(-.5,.3,.9),palm=(-1,0,0),grip=30,pole=(.9,-.2,-.8)))
HIP=dict(at=(.24,.02,-.38),dir=(-.8,.4,-.6),palm=(-.5,-.2,1),grip=30,pole=(1,-.3,0))
THROW=dict(at=(.40,.10,.52),dir=(.4,.1,1),palm=(0,1,0),grip=0,pole=(1,0,.5))      # hands in the air, elbows high
CHEER=dict(shock=.7,smile=.9,gape=.7)
EXPR=dict(calm={},frown=dict(frown=.7),happy=dict(smile=1.,aa=.25),talk=dict(aa=.45),tired=dict(blink=.45),shut=dict(blink=1.),shock=dict(shock=1.,gape=.5),stern=dict(frown=1.),squint=dict(frown=.9,blink=.30),sly=dict(smile=.6,frown=.3))
def E(n): return EXPR[n] if isinstance(n,str) else n
# ------------------------------------------------------------------ the park behind people
def backdrop(s,wheel=(-9,26,0),coaster=(-14,34),stalls=1,moon=None,strings=1,arch=0,x0=0.):
    PK.ground()
    if wheel: PK.wheel(Tr((wheel[0],wheel[1],PK.HUB)),wheel[2]); g=PK.stand(); g.location=(wheel[0],wheel[1],0)
    if coaster: g=PK.track(PK.Line(),lit=True); g.location=(coaster[0],coaster[1],0)
    if stalls:
        for i,(x,y,w) in enumerate(((-8.5,9.,2.4),(-4.6,11.,2.1),(5.2,10.5,2.2),(9.4,9.,2.5),(0.6,13.,2.))): PK.stall((x+x0,y,0),w,8*(i-2),f'stall{i}')
    if strings:
        for a,b in(((-11,7.,4.6),(-3.6,8.,4.4)),((-3.6,8.,4.4),(4.,8.,4.5)),((4.,8.,4.5),(12,7.,4.6))): PK.lights((a[0]+x0,a[1],a[2]),(b[0]+x0,b[1],b[2]),22,.7); PK.rods([((b[0]+x0,b[1],0),(b[0]+x0,b[1],b[2]),.05)],'PkS','pole')
    if moon: PK.moon(*moon)
def gate(tiny=0):
    def f(s):
        PK.ground(); PK.arch((0,0,0)); PK.wheel(Tr((-3.8,7,PK.HUB)),12); g=PK.stand(); g.location=(-3.8,7,0); g=PK.track(PK.Line()); g.location=(-9,20,0); g.scale=(1.25,1,1.35); PK.moon((13.,60,32),5.)
        for i,(x,y,w) in enumerate(((3.6,8,2.4),(7.5,10,2.4),(-1.2,24,2.2))): PK.stall((x,y,0),w,-10*i,f'stall{i}')
        for x in(-1,1): PK.lights((x*3.4,0,4.6),(x*11,-1,5.4),26,.9); PK.sign((-5.4,-1.2,0),['TICKETS'],1.7,.6,1.7,size=.32) if x<0 else None
        s.stand('w','salandra',(-.50,-4.2),172,look=(-.3,8,4)); s.stand('s','shrimp',(.42,-4.1),-172,look=(.4,8,4))
    return f
def bowl(s):      # a memory: she was spaghetti
    import opinion as O,melt,sys,os,people as Q
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from nest import nest
    O.bowl(noodles=False); melt.tubes(list(nest()),.0062); import home as HM,noir as N
    h=HM.ladyhat(); h.matrix_world=Tr((.004,.0,.185))@Rx(-9)@Matrix.Scale(.92,4); q=N.beads((.128,.126),44,.0078); q.location=(0,0,.150); melt.meatball((.085,-.085,.172),.030,3); PK.cube((0,0,-.02),(3,3,.04),'PkBack','table')
def walk(sf='calm',wf='happy',slook=None,wlook=None,sR=None,wR=None,wL=None,gap=.46,back=1,yaw=(8,-8),x=0.,aim=None,sL=None):
    """the two of them, standing and talking"""
    def f(s):
        if back: backdrop(s)
        a=s.stand('w','salandra',(x-gap,0),yaw[0]+20,look=wlook or (x+gap,-.2,1.62),R=wR,L=wL,face=E(wf)); b=s.stand('s','shrimp',(x+gap,0),yaw[1]-20,look=slook or (x-gap,-.2,1.6),R=s.aim(aim) if aim else sR,L=sL,face=E(sf))
        if aim: s.shoot('s')
    return f
# ------------------------------------------------------------------ 1. the wheel
OPW=(3.75,-1.95); LEV=(2.95,-2.2)
def leverman(s,k='o',who='wheelman',at=OPW,lev=LEV,pos='SLOW',yaw=-30,face={},hand=1,look=(-1.,-6,1.4),lyaw=0):
    g=PK.lever((*lev,0),pos,lyaw); import bpy; bpy.context.view_layer.update(); a=math.radians(PK.LV.get(pos,pos)); q=Tr((*lev,0))@Rz(lyaw)@V((.21*math.sin(a),-.25,.93+.21*math.cos(a)))
    return s.stand(k,who,at,yaw,look=look,face=face,R=dict(at=q+V((.05,.06,-.05)),world=1,dir=(-.6,.6,.3),palm=(-.3,-.2,-1),grip=45,pole=(1,-.2,-.6)) if hand else None)
def wheelshot(phase=6,pos='SLOW',man=1,cars=1,couple=None,**k):
    def f(s):
        PK.ground(); G=PK.wheel(None,phase); PK.stand(); 
        for i,(x,y,w) in enumerate(((-9.5,6,2.4),(9.5,7,2.4),(13,9,2.4),(-13,8,2.2))): PK.stall((x,y,0),w,0,f'stall{i}')
        PK.moon((-9,60,34),4.2) if k.get('moon',1) else None
        if man: leverman(s,pos=pos,face=EXPR['tired'])
        if couple is not None: seated(s,G[couple]@Tr((0,0,-PK.DROP)))
    return f
def seated(s,M,wf='happy',sf='calm',slook=None,wlook=None,aim=None,wR=None,wL=None,sL=None,sR=None,twist=0,tw=0,ext=.46,extra=None):
    """the couple in a car of the wheel. Looks are places in the car's own space"""
    s.F=M; W=lambda p:M@V(p) if p is not None else None
    s.sit('w','salandra',M,-.42,look=W(wlook or (-.6,-3.,1.1)),R=wR or LAP(),L=wL or LAP(),face=E(wf),twist=tw); s.sit('s','shrimp',M,.42,look=W(slook or (.9,-3.,1.0)),R=s.aim(M@V(aim),ext) if aim else sR or LAP(),L=sL or LAP(),face=E(sf),twist=twist)
    if aim: s.shoot('s')
def ride(i=2,phase=0,back=1,op=0,opface={},pos='SLOW',tilt=0,swing=0.,skip=(),**k):
    """up in car i of the wheel"""
    def f(s):
        PK.ground(); G=PK.wheel(None,phase,swing=swing,skip=skip,front=bool(op)); s.G=G; M=G[i]@Ry(tilt)@Tr((0,0,-PK.DROP))
        if back:
            for j,(x,y,w) in enumerate(((-9.5,6,2.4),(8.5,7,2.4),(13,9,2.4),(4,14,2.2))): PK.stall((x,y,0),w,0,f'stall{j}')
        if op: leverman(s,pos=pos,face=opface,look=op if isinstance(op,tuple) else M@V((.4,0,1.2)))
        k2=dict(k)
        if k2.get('aim')=='op': k2['aim']=M.inverted()@V((*OPW,1.25))
        seated(s,M,**k2)
    return f
def fnwheelman(cut=1.16,pos='SLOW'):      # half operator, half spaghetti
    def f(s):
        import melt; PK.ground(); PK.lever((*LEV,0),pos); [PK.stall((x,y,0),2.4,0,f'stall{x}') for x,y in((8.5,7),(1.,9))]
        a=s.stand('o','wheelman',OPW,-30,look=(1.4,-4.5,3.2),face=dict(shock=1.,gape=.8,aa=.7),R=THROW,L=THROW)
        import bpy; bpy.context.view_layer.update(); s.half=lambda R:melt.melt(R,list(a.p.parts.values()),melt.below(cut),(OPW[0]-.02,OPW[1]-.14,cut+.02),(.6,.25,.1),n=420,fly=80,fl=(.35,.95))
        s.PT['hit']=(OPW[0]-.05,OPW[1]-.14,cut)
    return f
def levershot(pos,noodles=0,man=0):
    def f(s):
        PK.ground(); PK.lever((*LEV,0),pos); PK.stall((8.5,7,0),2.4)
        if noodles:
            a=math.radians(PK.LV.get(pos,pos)); g=(LEV[0]+.21*math.sin(a),LEV[1]-.25,.93+.21*math.cos(a)); PK.pile((OPW[0]+.1,OPW[1]),.62,.42); PK.drape((OPW[0]+.05,OPW[1]-.1,.50),g,(g[0]-.06,g[1]-.03,.55),16,.0125,.035,arc=.0)
            PK.boater((OPW[0]+.12,OPW[1]-.02,.52),(8,-10,0))
        if man: leverman(s,pos=pos)
    return f
def spin(phase=20,**k):
    def f(s): PK.ground(); PK.wheel(None,phase,swing=.75); PK.stand(); [PK.stall((x,y,0),2.4,0,f'stall{x}') for x,y in((-10.5,6),(10.5,7))]; PK.lever((*LEV,0),'DONT'); PK.pile((OPW[0]+.1,OPW[1]),.62,.42); PK.moon((-9,60,34),4.2)
    return f
def hub(out=0,crack=0):      # the bolt, and the axle that leaves its stand
    def f(s):
        import bpy
        PK.wheel(Tr((.0 if not crack else 1.1,0,PK.HUB+(.25 if crack else 0))),14,swing=.5); g=PK.stand(bolt=not out)
        if crack: [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('shaft')]; PK.rods([((1.1,-1.95,PK.HUB+.25),(1.1,1.9,PK.HUB+.25),.16)],'PkS','axis',14)
        if out:
            b=PK.base.lathe([(0,0),(.26,0),(.26,.13),(0,.13)],PK.m('PkS'),6,'boltbig'); b.matrix_world=Tr((1.25,-3.1,PK.HUB+.55))@Rx(60)@Ry(35); c=PK.base.lathe([(0,-.5),(.10,-.5),(.10,0),(0,0)],PK.m('PkS'),16,'boltrod'); c.matrix_world=b.matrix_world
            bpy.context.view_layer.update(); s.PT.update(m0=tuple(b.matrix_world.translation),u0=(.1,-1.8,PK.HUB+.05),r0=tuple(b.matrix_world.translation+V((0,0,.24))))
    return f
def roll(x=6.,phase=100,people=1):      # the wheel on its own, through the park
    def f(s):
        PK.ground(); s.G=PK.wheel(Tr((x,0,8.0))@Rx(4),phase,swing=1.,skip=[i for i in range(PK.WN) if math.cos(math.radians(phase)+2*pi*i/PK.WN)>.75],lit=1); g=PK.stand(); g.location=(x-17,1,0)
        for i,(a,y,w,t) in enumerate(((x-11.5,-2.2,2.6,0),(x-7.2,2.6,2.4,14),(x+10,3.5,2.6,0),(x+13.5,5.,2.4,0),(x-3.5,7,2.4,0))): PK.stall((a,y,0),w,t,f'stall{i}')
        g=PK.track(PK.Line()); g.location=(x-10,24,0); PK.moon((x-14,60,36),4.4)
        if people:
            i=next(i for i in range(PK.WN) if math.cos(math.radians(phase)+2*pi*i/PK.WN)<-.75); seated(s,s.G[i]@Tr((0,0,-PK.DROP)),wR=UP_(),wL=UP_(),sf='frown'); s.F=Matrix.Identity(4)
    return f
def crunch(s):      # it takes a piece out of the coaster's track
    PK.ground(); L=PK.Line(); a=L.sx(37.); b=L.sx(41.); PK.track(L,gap=(a,b)); PK.wheel(Tr((33.4,1.6,14.2)),30,swing=1.); rg=random.Random(5)
    for i in range(16):
        c=V((39.+rg.uniform(-2.,3.4),1.2+rg.uniform(-2.2,.8),7.6+rg.uniform(-2.8,2.6))); d=V((rg.uniform(-1,1),rg.uniform(-1,1),rg.uniform(-1,1))).normalized()*rg.uniform(.35,.95); PK.rods([(c-d,c+d,.09 if i%3 else .13)],'PkR' if i%2 else 'PkW','bits')
def upsidedown(s):
    G=PK.wheel(Tr((0,0,9)),0,swing=1.,skip=(5,)); M=G[5]@Tr((0,0,-PK.DROP)); PK.car(G[5],5); seated(s,M,wR=dict(at=(.40,.46,.18),dir=(.4,1,.1),palm=(0,0,-1),grip=50,point=1,pole=(1,-.3,-.3)),wL=BAR(),sR=BAR(),sL=BAR(),wf='happy',sf='frown',wlook=(-1.6,-3,1.1),slook=(-1.2,-3,1.2))
def wreck(smoke=1,couple=0,coaster=1,openbar=0):
    def f(s):
        PK.ground(); PK.wheel(Tr((0,4.6,3.9))@Rx(-52)@Ry(9),18,swing=1.,skip=(0,1,3,4,6,9),broken=1,lit=0); rg=random.Random(8)
        for i in range(34): c=V((rg.uniform(-6.5,6.5),rg.uniform(-2.2,3.6),rg.uniform(.1,1.0))); d=V((rg.uniform(-1,1),rg.uniform(-1,1),rg.uniform(-.35,.6))).normalized()*rg.uniform(.4,1.6); PK.rods([(c-d,c+d,rg.uniform(.05,.10))],('PkS','PkR','PkW')[i%3],'bits')
        for i,(x,y,a,b) in enumerate(((-4.6,.2,70,20),(4.4,1.0,-100,30))): PK.car(Tr((x,y,1.0))@Ry(a)@Rx(b)@Tr((0,0,1.0)),i+3)
        M=Tr((0,-1.9,.62)); PK.car(M@Tr((0,0,PK.DROP)),5,bar=not openbar); PK.rods([((x,-1.9+y,.0),(x*1.1,-1.9+y,.66),.09) for x in(-.7,.7) for y in(-.4,.4)]+[((-1.6,-1.3,.2),(1.5,-1.5,.5),.09)],'PkR','heapbits')
        PK.sign((1.95,-2.3,0),['EXIT'],1.35,.62,1.75,arrow=1,size=.34)
        if couple: seated(s,M,wR=CLASP['R'],wL=CLASP['L'],**(couple if isinstance(couple,dict) else {}))
        s.F=Matrix.Identity(4)
    return f
# ------------------------------------------------------------------ 2. the coaster
LN=[None]
def line():
    if LN[0] is None: LN[0]=PK.Line()
    return LN[0]
def train(s,M,n=1,crowd=0,wf='happy',sf='calm',slook=None,wlook=None,aim=None,wR=None,wL=None,sR=None,sL=None,twist=0,tw=0,back=None,ext=.46,crew=CHEER,bar=1):
    """the couple in the first car, at M; back: where the other cars are"""
    s.F=M; PK.cart(M,0,bar=bar); W=lambda p:M@V(p); s.sit('w','salandra',M,-.36,z=.56,look=W(wlook or (-.3,-4.,1.2)),R=wR or BAR(),L=wL or BAR(),face=E(wf),twist=tw); s.sit('s','shrimp',M,.36,z=.56,look=W(slook or (.4,-4.,1.2)),R=s.aim(W(aim),ext) if aim else sR or BAR(),L=sL or BAR(),face=E(sf),twist=twist)
    if aim: s.shoot('s')
    for i,B in enumerate(back or []):
        PK.cart(B,i+1,nose=False)
        for j,(k,who) in enumerate((('g','granny'),('c','cyclops'),('l','librarian'),('b','bongoman'))[i*2:i*2+2]):
            if crowd>i*2+j: s.sit(k,who,B,(-.36,.36)[j],z=.54,look=B@V(((-.3,.4)[j],-5,1.4)),R=UP_() if crew is CHEER else BAR(),L=UP_() if crew is CHEER else BAR(),face=crew)
def coastershot(s0=None,**k):
    def f(s):
        L=line(); PK.ground(); PK.track(L); PK.platform(-6.5,2.6); PK.moon((8,70,38),4.6)
        x=L.sx(k.get('x',0)); [PK.cart(L.frame(x-2.15*i),i,nose=i==0) for i in range(3)]; [PK.stall((a,b,0),2.4,0,f'stall{a}') for a,b in((6,9),(16,12),(38,9))]
    return f
OPC=(1.65,1.95); LEVC=(2.45,1.75)
def boxman(s,face,box=1,look=None,up=0,hold=(.98,1.62,2.17)):
    z=1.02
    if up: R,L=UP_(),UP_()
    else: R=dict(at=(OPC[0]-.27+.0,OPC[1]-.42,z+1.02),world=1,dir=(.4,1,.1),palm=(-1,0,.2),grip=20,pole=(1,-.4,-.6)); L=dict(at=(OPC[0]+.27,OPC[1]-.42,z+1.02),world=1,dir=(.4,1,.1),palm=(-1,0,.2),grip=20,pole=(1,-.4,-.6))
    a=s.stand('o','coasterman',OPC,0,look=look or (.5,-3.,2.4),R=R,L=L,face=face,z=z)
    if box and not up: PK.valuables(Tr((OPC[0],OPC[1]-.52,z+1.0))@Matrix.Scale(1.15,4))
    if box and up: PK.valuables(Tr((OPC[0]-.75,OPC[1]-.55,z+.12))@Matrix.Scale(1.3,4))
    return a
def station(up=0,crowd=4,opface=None,man=1,couple=1,**k):
    """the train at its platform, seen from the track in front of it"""
    def f(s):
        L=line(); PK.ground(); PK.track(L,0,L.sx(5)); PK.platform(-6.5,3.4); PK.lever((LEVC[0]+.3,LEVC[1],1.02),'FAST',0)
        x=L.sx(.4); fr=[L.frame(x-2.15*i) for i in range(3)]
        if couple: train(s,fr[0],crowd=crowd,back=fr[1:],**k)
        s.F=Matrix.Identity(4)
        if man: boxman(s,opface or dict(smile=1.,aa=.5,shock=.3),up=up)
    return f
def boxshot(s): PK.cube((0,.2,-.03),(6,3,.02),'PkG','deck'); PK.valuables(Tr((0,0,0))@Matrix.Scale(3,4))
def climb(x=10.6,crowd=2,full=1,ends=None,gap=None,s0=0,s1=None,crew=CHEER,moon=None,stalls=1,opn=0,**k):
    """somewhere on the track"""
    def f(s):
        L=line(); PK.ground(); PK.track(L,s0,s1,gap=gap); u=L.sx(x); train(s,L.frame(u),crowd=crowd,back=[L.frame(u-2.15*(i+1)) for i in range(2 if crowd>2 else 1 if crowd else 0)],crew=crew,**k)
        if moon: PK.moon(*moon)
        if stalls: [PK.stall((a,b,0),2.4,0,f'stall{a}') for a,b in((6,9),(16,12),(26,9),(38,9))]
        if opn: PK.lever((LEVC[0]+.3,LEVC[1],1.02),'FAST'); PK.platform(-6.5,3.4)
    return f
def coasterhalf(cut=2.22):
    def f(s):
        import melt; PK.ground(); PK.platform(-6.5,3.4); PK.lever((LEVC[0]+.3,LEVC[1],1.02),'FAST'); a=boxman(s,dict(shock=1.,gape=.9,aa=.6),box=1,up=1,look=(-3,-3,5)); import bpy; bpy.context.view_layer.update(); s.PT['hit']=(OPC[0],OPC[1]-.14,cut)
        s.half=lambda R:melt.melt(R,list(a.p.parts.values()),melt.below(cut),(OPC[0]-.02,OPC[1]-.14,cut+.02),(-.7,.3,.1),n=420,fly=80,fl=(.35,.95),floor=1.02)
    return f
def coasterlever(pos='DONT'):
    def f(s): PK.ground(); PK.platform(-6.5,3.4); l=(LEVC[0]+.3,LEVC[1]); PK.lever((*l,1.02),pos); a=math.radians(PK.LV[pos]); g=(l[0]+.21*math.sin(a),l[1]-.25,1.02+.93+.21*math.cos(a)); PK.pile((OPC[0],OPC[1]),.62,.42,floor=1.02); PK.drape((OPC[0]+.05,OPC[1]-.35,1.55),(g[0]-.0,g[1],g[2]),(g[0]+.05,g[1]-.03,1.55),16,.0125,.035,arc=.0); PK.boater((OPC[0]-.05,OPC[1]-.05,1.56),(6,12,0))
    return f
GAP=lambda:(line().sx(37.),line().sx(41.))
def fly(s):      # across the moon
    PK.ground(); M=Tr((0,0,17.))@Rz(90)@Rx(-14); PK.moon((-6.5,70,41.),20.); train(s,M,crowd=4,back=[M@Tr((0,2.3+2.2*i,-.25*(i+1)))@Rx(-7*(i+1)) for i in range(2)],wR=UP_(),wL=UP_(),wf='happy',sf='frown',sR=LAP(),sL=LAP()); s.F=Matrix.Identity(4)
    g=PK.track(PK.Line()); g.location=(-22,20,0); PK.wheel(Tr((13,30,3.2))@Rx(-55),18,broken=1,lit=0); [PK.stall((a,b,0),2.6,0,f'stall{a}') for a,b in((-8,8),(-2,11),(5,9),(11,13))]
def fall(s):
    PK.ground(); M=Tr((0,0,3.6))@Rz(90)@Rx(38); train(s,M,crowd=0,wR=UP_(),wL=UP_(),sf='frown',sR=BAR(),sL=BAR()); s.F=Matrix.Identity(4); PK.pile((3.4,0),1.5,.8,520,.011,7); PK.boater((3.5,-.3,.98),(8,-10,0)); PK.stall((-5,8,0),2.6); PK.stall((7,9,0),2.6); PK.lever((1.9,.9,0),'DONT'); s.PT.update(m0=(.8,0,3.),u0=(-2.4,0,6.2),r0=(.8,0,3.7))
def landed(splat=1,**k):
    def f(s):
        PK.ground(); PK.pile((0,0),2.0,.72,620,.012,9); M=Tr((0,0,.62))@Rz(28)@Rx(-4)@Ry(5); PK.lever((3.0,1.2,0),'DONT'); PK.stall((-6,8,0),2.6); PK.stall((6,9,0),2.6); PK.sign((-2.9,1.4,0),['EXIT'],1.35,.62,1.75,arrow=1,size=.34)
        if splat: PK.splash((0,0,.6),190,(.9,2.4),(.25,1.),4,.016)
        else: PK.drape((-.9,-1.1,.8),(-.60,-1.0,1.25),(-.6,-1.2,.7),16,.014,.10)
        train(s,M,crowd=0,**{**dict(wR=UP_(),wL=UP_(),sf='calm'),**k}); s.F=Matrix.Identity(4)
    return f
# ------------------------------------------------------------------ 3. the booth
BOPER=(.35,.95); BIG=Tr((1.62,1.15,.62)); WX,SX,CY=-3.35,-2.55,-1.35
def booth(couple=1,man=1,bg=1,mface=None,mR=None,mL=None,mlook=None,big=1,hold=None,wf='happy',sf='calm',wlook=None,slook=None,wR=None,wL=None,sR=None,sL=None,aim=None,wy=72,sy=78,bottles=True,flash=0,**k):
    def f(s):
        PK.ground(); PK.booth(bottles=bottles)
        if big: PK.bear(BIG,.86,'big')
        if bg: PK.stall((-7.,6,0),2.4); PK.stall((7.5,7,0),2.4); PK.lights((-9,3,4.4),(-2.8,2.,4.6),20,.7); PK.lights((2.8,2.,4.6),(10,3,4.4),20,.7)
        if man: s.stand('o','barker',BOPER,-20,look=mlook or (SX,CY,1.62),face=mface or dict(smile=1.,aa=.4,shock=.3),R=mR or HIP,L=mL or dict(at=(.42,.10,.40),dir=(.7,.2,.8),palm=(-.2,1,0),grip=8,pole=(1,-.2,-.6)))
        if couple: s.stand('w','salandra',(WX,CY+.1),wy,look=wlook or (0,.6,1.9),R=wR,L=wL,face=E(wf)); s.stand('s','shrimp',(SX,CY),sy,look=slook or (0.35,.9,1.65),R=s.aim(aim) if aim else sR,L=sL,face=E(sf))
        if aim: s.shoot('s')
    return f
def shelves(hit=1):      # bottles that are not bottles any more
    def f(s):
        import melt; PK.booth(little=False); rg=np.random.default_rng(4); A=[]
        for z in(1.20,1.77,2.34):
            for cx in((-1.72,-.62,.48) if hit>1 else (-1.72,-.62)): A+=list(melt.burst(np.array((cx,1.88,z+.12))+rg.normal(0,.07,(60,3)),(lambda d:d/np.linalg.norm(d,axis=1,keepdims=True))(rg.normal(0,1,(60,3))*[1,.5,.8]+[.35,-.35,.35]),34,rg.uniform(.2,.85,60),rg,.05,.8,z-.6))
        melt.tubes(A,.011); s.PT['hit']=(-1.72,1.7,1.9)
        for i,(x,z,t) in enumerate(((-1.1,2.05,40),(-.2,1.5,-60),(-1.5,1.35,110),(.55,2.55,75))): e=PK.root(f'loose{i}',Tr((x,1.45,z))@Ry(t)); PK.bottle((0,0,0),e,.95)
    return f
def boothhalf(cut=1.22):
    def f(s):
        booth(couple=0,mface=dict(shock=1.,gape=.9,aa=.6),mR=THROW,mL=THROW,bottles=False)(s); import melt,bpy; bpy.context.view_layer.update(); a=s.A['o']; s.PT['hit']=(BOPER[0]-.1,BOPER[1]-.16,cut)
        s.half=lambda R:melt.melt(R,list(a.p.parts.values()),melt.below(cut),(BOPER[0]-.05,BOPER[1]-.16,cut+.02),(.6,-.2,.1),n=420,fly=90,fl=(.35,1.0))
    return f
def allspag(s):      # everything
    import bpy
    PK.ground(); PK.pile((0,.9),2.6,2.1,900,.016,12,seed=5); PK.pile((-2.2,.2),1.0,.55,420,.013,5,seed=6); PK.pile((2.3,.3),1.0,.55,420,.013,5,seed=7); PK.boothsign(up=.75); PK.splash((0,.9,1.7),120,(.7,2.0),(.2,.9),9,.015)
    PK.bear(Tr((.45,.45,1.98))@Rz(-6)@Ry(5),.98,'big'); PK.boater((-1.15,-.05,1.72),(14,-12,0)); [PK.bear(Tr((x,y,z))@Rz(a),.20,f'little{i}',tied=1) for i,(x,y,z,a) in enumerate(((-1.9,-.5,.62,20),(2.0,-.55,.60,-24)))]
    PK.stall((-7.5,7,0),2.4); PK.stall((7.5,8,0),2.4)
# ------------------------------------------------------------------ 4. the plush
BX=1.05
def prize(k='stand',wf='happy',sf='calm',gun=None,tag=1,wlook=None,slook=None,wR=None,wL=None,sR=None,sL=None,big=1,heap=1,wy=62,sy=70,bearat=None,wx=-.35,sx=-1.35,back=1):
    """he is left, she is in the middle, the plush is right"""
    def f(s):
        PK.ground()
        if back: PK.stall((-7.5,8,0),2.4); PK.stall((8.,8,0),2.4); PK.lights((-9,5,4.6),(0,6,4.4),22,.7); PK.lights((0,6,4.4),(9,5,4.6),22,.7)
        if heap: PK.pile((1.2,4.6),2.4,1.1,560,.015,8,seed=5); PK.boothsign((1.2,4.6,0))
        if big: PK.bear(bearat if bearat is not None else Tr((BX,.15,0))@Rz(-24),.92,'big',tag=tag)
        a=s.stand('w','salandra',(wx,0),wy,look=wlook or (BX,-.1,1.5),R=s.aim(gun) if gun else wR,L=wL,face=E(wf)); s.stand('s','shrimp',(sx,-.05),sy,look=slook or (BX,-.1,1.4),face=E(sf),R=sR,L=sL)
        if gun: s.shoot('w')
    return f
def drop(s):
    prize(big=0,wR=dict(at=(.22,.34,.36),dir=(.2,.7,.8),palm=(0,-.6,1),grip=4),wL=dict(at=(.22,.34,.36),dir=(.2,.7,.8),palm=(0,-.6,1),grip=4),wlook=(BX,-.1,3.4),slook=(BX,-.1,3.2),wx=-.1)(s); PK.bear(Tr((BX+.15,-.1,2.35))@Rz(-10)@Ry(12),.92,'big'); s.PT.update(m0=(BX+.15,-.1,3.2),u0=(BX+.15,-.1,5.6),r0=(BX+.15,-.1,4.0))
def caught(s): prize(big=1,bearat=Tr((.30,-.52,.78))@Rz(8),wx=.25,sx=-1.25,wy=0,sy=60,wlook=(.3,-3,2.1),slook=(.4,-.3,1.9),wR=dict(at=(.42,.52,.10),dir=(-.3,1,.2),palm=(-1,0,0),grip=10),wL=dict(at=(.42,.52,.10),dir=(-.3,1,.2),palm=(-1,0,0),grip=10))(s)
def tagshot(s): PK.bear(Tr((.20,1.1,-1.55)),1.3,'big'); PK.label(Tr((0,0,.40))@Ry(4)@Matrix.Scale(1.45,4)); 
def bearhalf(cut=1.15):
    def f(s):
        prize(gun=(BX,-.1,1.25),wf='stern',sf='shock')(s); import bpy,melt; bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o.type=='MESH' and _root(o).name=='big']; s.PT['hit']=(BX-.45,-.35,cut+.05)
        s.half=lambda R:melt.melt(R,O,melt.below(cut,.10),(BX-.42,-.30,cut+.05),(.7,-.1,.25),n=620,rad=.017,fly=130,fl=(.5,1.5),fringe=150,step=.040,lid=.35)
    return f
def _root(o): return o if o.parent is None else _root(o.parent)
def last(s):      # a mountain with two button eyes
    PK.ground(); PK.pile((.75,2.3),2.3,4.1,1150,.018,12,seed=9)
    for x,y,zz,r in((.12,.80,3.16,6),(1.30,.78,3.14,-8)): PK.button(Tr((x,y,zz))@Rz(r)@Rx(-30),.30)
    PK.bowtie(Tr((.72,.45,2.55))@Rx(-26),1.7); PK.stall((-7.5,8,0),2.4); PK.stall((8.,8,0),2.4); PK.lights((-9,5,4.6),(0,6,4.8),22,.7); PK.lights((0,6,4.8),(9,5,4.6),22,.7); PK.moon((-14,60,37),5.)
    a=s.stand('w','salandra',(.45,-.75),48,look=(2.6,-2.6,1.66),face=dict(oo=1.,blink=.35),R=blow(s),L=HIP); s.stand('s','shrimp',(-.55,-.60),66,look=(.55,-.75,1.62),face=dict(shock=.6,smile=.8)); s.shoot('w')
def blow(s):
    def fn(a):      # barrel up in front of her mouth
        import actor as X; M=a.world(0).to_3x3(); fw=M@V((0,-1,0)); m=a.mouth(0); d=(V((0,0,1))-fw*.10).normalized(); up=(-fw-d*(-fw).dot(d)).normalized(); O=V(m)+fw*.17-V((0,0,.03))-d*.292-up*.074; return X.blade_hand(O,up,d,grip=62,pole=tuple(M@V((-.6,.2,-1))))
    return fn
def cover(s): PK.track(line(),line().sx(12.6),line().sx(24)); u=line().sx(17.5); train(s,line().frame(u),wR=UP_(),wL=UP_(),wf=dict(smile=1.,gape=.6,shock=.5),sf='stern',aim=(1.5,-3.2,1.1),twist=10); 
