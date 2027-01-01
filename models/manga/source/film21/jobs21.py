"""jobs21.py : what the five jobs of ODD JOBS need, for ink. Metres, Z up, people face -Y, we look towards +Y.
tower() his pay, jobboard() the wall with the cards, stopsign(), burntsign(), zebra() the crossing, chains() round the cart return, museum() with what stands in it, snail() the Snail with somebody else's vase, slimeway() the trail, clip() the clipboard, rolled() the rug on a shoulder."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,house as HO,base,bank20 as BK
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
def squig(at,w,h,mt='PkInk',parent=None):
    """words that nobody is meant to read"""
    x,y,z=at; n=max(6,int(w/h*6)); P=[(x-w/2+w*i/n,y,z+h*.42*math.sin(i*2.1)*(.55+.45*math.sin(i*.83))) for i in range(n+1)]; return rods([(P[i],P[i+1],h*.10) for i in range(n)],mt,'squig',5,parent)
# ------------------------------------------------------------------ the pay
def tower(M,n=10,k=1.25,tray=1,seed=2):
    """ten to a pile. M: where its foot stands, its front to -Y"""
    r=random.Random(seed); c=math.ceil(n/10); dx=.17*k/1.25; X=[((i-(c-1)/2)*dx,0) for i in range(c)] if c<4 else [((i%3-1)*dx+(.5*dx if i>2 else 0),-.5*dx if i>2 else .5*dx) for i in range(c)]; P=[]
    for i in range(n): x,y=X[i//10]; z=(i%10)*.101*k; P.append((tuple(M@V((x+r.uniform(-.008,.008)*(1+i%10*.25),y+r.uniform(-.006,.006),z+.012))),M.to_3x3().to_4x4()@Rz(r.uniform(-25,25)+90)))
    BK.burgers(P,k)
    if tray: o=cube((0,0,0),(max(.34,c*dx+.12) if c<4 else .62,.30 if c<4 else .42,.018),'PkK','tray',bevel=.005); o.matrix_world=M
# ------------------------------------------------------------------ the board
def jobboard():
    LO.flat(-30,-20,30,0,0,'TnWalk','walk'); cube((0,.2,4),(60,.3,8),'TnWall','bwallb',bevel=0); cube((0,-.02,3.0),(6.2,.10,4.1),'PkWood','jb',bevel=.02); cube((0,-.06,3.0),(5.8,.06,3.7),'PkG','jbf',bevel=0); cube((0,-.12,5.4),(6.2,.10,.86),'PkK','jbh',bevel=.02); words('HELP WANTED',(0,-.19,5.4),.66,'LtW')
    r=random.Random(5)
    for j in range(5):
        for i in range(8):
            x=-2.52+i*.72+r.uniform(-.05,.05); z=1.55+j*.72+r.uniform(-.05,.05); g=root('jcard',Tr((x,-.11-.004*(i%3),z))@Ry(r.uniform(-7,7))); w,h=r.uniform(.46,.60),r.uniform(.44,.58); cube((0,0,0),(w,.006,h),'PkPaper','jc',g,bevel=0); ball((0,-.01,h/2-.05),.045,'PkR','jpin',g,10); squig((0,-.008,h/2-.15),w*.66,.07,parent=g); [rods([((-w*.36,-.006,h/2-.24-.07*q),(w*(.36-.12*(q==2)),-.006,h/2-.24-.07*q),.006)],'PkK','jl',5,g) for q in range(3)]
# ------------------------------------------------------------------ carts
def chains(n=14,first=1.23):
    """round and round the cart return, with a lock on it"""
    x=LO.CX; L=[]; ya,yb=LO.Y0-.05,LO.Y1+.05; w=.68
    for k,z in enumerate((.55,.80,1.05)):
        for (a,b),(c,d) in(((x-w,ya),(x+w,ya)),((x-w,yb),(x-w,ya)),((x+w,ya),(x+w,yb))):
            D=math.hypot(c-a,d-b); q=int(D/.085)
            for i in range(q):
                t=(i+.5)/q; u=V(((c-a)/D,(d-b)/D,0)); p=V((a+(c-a)*t,b+(d-b)*t,z-.10*math.sin(pi*t)+.05*math.sin(t*7+k))); v=V((0,0,1)) if i%2 else V((-u.y,u.x,0)); link_(p,u,v)
    lock((x+.05,ya-.10,.62))
def link_(p,u,v,k=.062,r=.011):
    Q=[p+u*(k*math.cos(a))+v*(k*.55*math.sin(a)) for a in np.linspace(0,2*pi,9)]; rods([(tuple(a),tuple(b),r) for a,b in zip(Q,Q[1:])],'PkK','chain',5)
def lock(at,k=1.6):
    g=root('lock',Tr(at)@S(k)); cube((0,0,0),(.20,.07,.16),'PkR','lockb',g,bevel=.015); Q=[(.065*math.cos(a),0,.08+.085*math.sin(a)) for a in np.linspace(0,pi,10)]; rods([(a,b,.014) for a,b in zip(Q,Q[1:])],'PkS','lockh',8,g); ball((0,-.04,0),.03,'PkK','lockk',g,10)
# ------------------------------------------------------------------ the crossing
def stopsign(M,k=1.,burnt=0):
    g=root('stopsign',M@S(k)); rods([((0,0,-.25),(0,0,1.0),.016)],'PkWood','stp',10,g)
    if burnt:
        P=[(.22*math.cos(a)*q,-.01,1.10+.25*math.sin(a)*q) for a,q in zip(np.linspace(0,2*pi,23)[:-1],(1,.8,.95,.5,.75,.35,.6,.28,.55,.4,.7,.5,.9,.7,1,.85,1,.9,1,.8,1,.9))]; base.mesh('stb',P,[tuple(range(len(P)))],m('PkK'),False,g); return g
    for r,mt,y in((.30,'PkPaper',0),(.275,'PkR',-.004)): P=[(r*math.cos(pi/8+i*pi/4),y-.01,1.25+r*math.sin(pi/8+i*pi/4)) for i in range(8)]; base.mesh('sto',P,[tuple(range(8))],m(mt),False,g)
    words('STOP',(0,-.020,1.25),.185,'LtW',parent=g); return g
def zebra(x0=-1.5,x1=1.5,n=6):
    y0,y1=T.ROAD; 
    for i in range(n): w=(y1-y0)/n; LO.flat(x0,y0+w*i+.12,x1,y0+w*i+.12+w*.55,.006,'PkPaper','zeb')
# ------------------------------------------------------------------ the museum
MY=4.0; PL=dict(vase=(-3.0,2.6),gnome=(-1.2,2.9),statue=(.55,2.5),jar=(2.3,2.9),lamp=(4.0,2.6))
def plinth(at,h=1.,w=.62): x,y=at; cube((x,y,h/2),(w,w,h),'PkPaper','plin',bevel=.01); cube((x,y,.06),(w+.12,w+.12,.12),'PkPaper','plin',bevel=.01); cube((x,y,h+.02),(w+.08,w+.08,.05),'PkPaper','plin',bevel=.01); cube((x,y-w/2-.01,h-.22),(.30,.015,.14),'PkK','plab',bevel=0)
def painting(x,z,w,h,kind):
    cube((x,MY-.04,z),(w+.24,.07,h+.24),'PkK','pfr',bevel=.02); cube((x,MY-.08,z),(w,.03,h),'PkPaper','pcv',bevel=0); y=MY-.11
    if kind==0: ball((x,y,z-.06),(w*.42,.02,h*.62),'PkG','pp'); ball((x,y-.01,z+.14),(w*.26,.02,h*.34),'PkPaper','pp'); [ball((x+s*w*.06,y-.03,z+.16),.03,'PkK','pp',None,8) for s in(-1,1)]; rods([((x-w*.05,y-.03,z+.06),(x+w*.06,y-.03,z+.07),.008)],'PkK','pp',5)      # a portrait
    if kind==1: cube((x,y,z-h*.28),(w,.01,h*.44),'PkG','pp',bevel=0); ball((x+w*.24,y,z+h*.22),(.24,.01,.24),'PkR','pp'); rods([((x-w*.5+w*i/12,y-.01,z-h*.15-.05*(j)),(x-w*.5+w*(i+.7)/12,y-.01,z-h*.15-.05*j),.005) for j in range(4) for i in range(j%2,12,2)],'PkPaper','pp',5)      # the sea
    if kind==2: [cube((x-w*.3+w*.3*i,y,z+h*.08*(i-1)),(w*.24,.01,h*(.3+.14*i)),('PkK','PkR','PkG')[i],'pp',bevel=0) for i in range(3)]      # modern
def museum(have=('vase','gnome','jar','lamp'),pics=1,hour=None,statue=1,day=0):
    LO.flat(-14,-9,14,MY,0,'PkPaper','mfloor')
    for i in range(-14,15): LO.flat(i-.008,-9,i+.008,MY,.003,'PkG','mline'); 
    for j in range(-9,4): LO.flat(-14,j-.008,14,j+.008,.003,'PkG','mline')
    cube((0,MY+.1,2.8),(30,.2,5.6),'HsPapB','mwall',bevel=0); cube((0,MY-.03,.16),(30,.08,.32),'PkK','mskirt',bevel=0); cube((0,MY-.05,4.55),(30,.14,.16),'PkPaper','mcorn',bevel=.01)
    for x in(-5.2,5.9): BK.fluted((x,MY-.35,.2),(x,MY-.35,5.3),.30,.25,None,'mcol',28); BK.slab((x,MY-.35,.1),(.82,.72,.2),None)
    for i,(x,z,w,h) in enumerate(((-3.1,2.75,1.0,1.35),(.55,3.35,1.9,1.15),(3.2,2.75,1.05,1.3))):
        if pics: painting(x,z,w,h,i)
        else: cube((x,MY-.005,z),(w+.24,.01,h+.24),'PkPaper','pgone',bevel=0); rods([((x,MY-.06,z+h/2+.1),(x,MY,z+h/2+.1),.02)],'PkK','nail',8)
    for k,at in PL.items():
        if k!='statue': plinth(at)
    x,y=PL['statue']; cube((x,y,.25),(1.0,.9,.50),'PkPaper','plin',bevel=.01); cube((x,y-.46,.28),(.44,.015,.16),'PkK','plab',bevel=0)
    for k in have: thing(k,Tr((*PL[k],1.045)))
    if hour is not None: clock_((1.95,MY-.02,3.9) if 0 else (-1.25,MY-.03,3.75),hour)
def thing(k,M,s=1.):
    M=M@S(s)
    if k=='vase': import stolen; t=stolen.vase(); t.root.matrix_world=M; return t
    if k=='lamp': import store; return store.lamp(M,.42) if 0 else crown(M)
    g=root('mus_'+k,M)
    if k=='gnome': base.lathe([(0,0),(.15,0),(.17,.10),(.13,.30),(.09,.34),(0,.36)],m('PkG'),24,'gn',g); ball((0,-.01,.40),(.17,.16,.17),'PkPaper','gn',g); base.lathe([(.11,.44),(.09,.52),(.03,.72),(0,.76)],m('PkR'),24,'gn',g); base.lathe([(0,.20),(.05,.24),(.085,.36),(.07,.40),(0,.40)],m('PkPaper'),20,'gnb',g); g.children[-1].location=(0,-.06,0); [ball((sx*.03,-.095,.43),.016,'PkK','gn',g,8) for sx in(-1,1)]
    if k=='jar': base.lathe([(0,0),(.12,0),(.20,.16),(.19,.30),(.10,.42),(.10,.50),(.14,.53),(0,.53)],m('PkPaper'),36,'mj',g); [base.lathe([(r,z),(r+.004,z+.03),(r,z+.06)],m('PkK'),36,'mjb',g,False) for r,z in((.198,.18),(.150,.35))]; [rods([((sx*.11,0,.47),(sx*.23,0,.42),.016),((sx*.23,0,.42),(sx*.20,0,.28),.016)],'PkPaper','mjh',8,g) for sx in(-1,1)]
    return g
def crown(M):
    g=root('mus_crown',M); ball((0,0,.07),(.40,.40,.14),'PkR','cush',g); base.lathe([(.145,.13),(.15,.14),(.15,.20),(.145,.21)],m('PkPaper'),36,'cr',g,False)
    for i in range(7): a=2*pi*i/7; p=V((.15*math.cos(a),.15*math.sin(a),.20)); rods([(tuple(p+V((0,0,-.02))),tuple(p*1.12+V((0,0,.14))),.022)],'PkPaper','cr',6,g); ball(tuple(p*1.13+V((0,0,.155))),.045,'PkK','cr',g,12)
    return g
def clock_(at,h,r=.34):
    x,y,z=at; rods([((x,y-.06,z),(x,y,z),r)],'PkK','mck',40); rods([((x,y-.07,z),(x,y-.05,z),r*.88)],'PkPaper','mck',40); a=pi/2-2*pi*(h%12)/12; rods([((x,y-.085,z),(x+r*.50*math.cos(a),y-.085,z+r*.50*math.sin(a)),.022),((x,y-.085,z),(x,y-.085,z+r*.74),.015)],'PkK','mck',8); rods([((x+r*.72*math.cos(q),y-.08,z+r*.72*math.sin(q)),(x+r*.82*math.cos(q),y-.08,z+r*.82*math.sin(q)),.010) for q in np.linspace(0,2*pi,13)[:-1]],'PkK','mck',5)
def marble(s,k):
    """somebody made of stone"""
    for n,o in s.A[k].p.parts.items():
        for i in range(len(o.data.materials)): o.data.materials[i]=m('PkPaper')
def snail(s,at,yaw=90,load='vase',k='z',look=None,lid=.35,smile=.5,aa=0):
    """the Snail, and what he carries. He is never in a hurry"""
    import snail as SN; f=dict(lid=[(0,lid)],smile=[(0,smile)]); 
    if aa: f['aa']=[(0,aa)]
    d=dict(at=at,yaw=yaw,v=0.,blinks=[],face=f)
    if look: d['look']=lambda t:(V(look),1.)
    q=SN.Snail(d); q.bake([1],lambda f:0.,{}); bpy.context.view_layer.update(); O=[q.ob]+[o for o in bpy.data.objects if o.name.startswith(('mask','tie','beanie','tooth'))]
    for o in O: o.name='bagsn_'+o.name
    D=T.Doll(O,q.mouth(0),yaw,at,q.world(0)); D.p.parts={o.name:o for o in O}; s.A[k]=D
    for i,l in enumerate([load] if isinstance(load,str) else load): thing(l,q.world(0)@Tr(SN.BACK+V((.0,.22*i-.05*(i>0),-.03)))@Rx(4),.95)
    return D
def slimeway(x0,x1,y,w=.20,seed=3):
    r=random.Random(seed); n=int(abs(x1-x0)/.08)+2; P=[]; 
    for i in range(n+1): x=x0+(x1-x0)*i/n; q=w*(1+.14*math.sin(i*.9)+.10*r.uniform(-1,1)); P+=[(x,y-q,.006),(x,y+q,.006)]
    base.mesh('slimek',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m('PkK'),False); P=[(x,yy+(.03 if yy<y else -.03),.009) for x,yy,_ in P]; base.mesh('slimew',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m('HsPapA'),False)
    for i in range(max(3,int(abs(x1-x0)*3))): x=min(x0,x1)+abs(x1-x0)*r.random(); a=w*.5*r.uniform(-1,1); rods([((x,y+a,.012),(x+r.uniform(.10,.30),y+a+r.uniform(-.02,.02),.012),.006)],'PkK','slimel',5)
def torch(M): g=root('torch',M); rods([((0,.10,0),(0,-.10,0),.022)],'PkK','tor',14,g); rods([((0,-.10,0),(0,-.16,0),.034)],'PkK','tor',16,g); rods([((0,-.160,0),(0,-.163,0),.030)],'PkPaper','tor',16,g); return g
# ------------------------------------------------------------------ the last one
def clip(M,k=1.,lines=3,t=None):
    g=root('clip',M@S(k)); cube((0,0,0),(.30,.012,.40),'PkWood','clb',g,bevel=.004); cube((0,-.009,-.015),(.26,.004,.34),'PkPaper','clp',g,bevel=0); cube((0,-.014,.185),(.12,.02,.04),'PkS','clc',g,bevel=.004)
    if t: words(t,(0,-.013,-.02),.050,'PkInkR',parent=g,depth=.0004); squig((0,-.012,.095),.19,.032,parent=g); squig((0,-.012,-.11),.16,.022,parent=g)
    else: [squig((0,-.012,.10-.07*i),.19,.030,parent=g) for i in range(lines+1)]
    return g
def rolled(a,b,r=.13):
    """the rug, rolled up, from a to b"""
    a,b=V(a),V(b); d=(b-a).normalized(); rods([(tuple(a),tuple(b),r)],'HsRugA','roll',36)
    for q,w in((a,1),(b,-1)): [rods([(tuple(q+d*w*t),tuple(q+d*w*(t+.05)),r*1.012)],mt,'rollb',36) for t,mt in((.10,'HsRugB'),(.20,'HsRugC'))]; u=d.orthogonal().normalized(); v=d.cross(u); Q=[q-d*w*.006+(u*math.cos(s)+v*math.sin(s))*r*s/(6*pi) for s in np.linspace(.6,6*pi,60)]; rods([(tuple(x),tuple(y),.009) for x,y in zip(Q,Q[1:])],'HsRugB','rolls',6)
    for t in(.35,.65): c=a.lerp(b,t); rods([(tuple(c-d*.02),tuple(c+d*.02),r*1.03)],'PkR','tieb',36)
