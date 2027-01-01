"""open26.py : the house of the crab family, inside and open, for OPEN HOUSE, in ink. Metres, Z up, people face -Y, we look towards +Y.
room() a wall with striped paper and a floor, torn() paper that is off the wall, band() a strip of it, cupboard() and drawers(), post() the door frame with the pencil marks, burst26() a shot that went into a wall, opened() the house without its front, envelope() one letter, stack() all of them."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,house as HO,store as F,arrest as A,sale25 as SL
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4); BY=2.2
# ------------------------------------------------------------------ inside
def floor(y1=BY): LO.flat(-9,-9,9,y1,0,'HsFloor','fl26'); [LO.flat(-9,-9+.45*i-.005,9,-9+.45*i+.005,.002,'PkG','fb26') for i in range(int((y1+9)/.45))]
def wall(x0=-6,x1=6,y=BY,h=6.,gap=None):
    """striped paper, a white rail at the floor. gap: (from, to, height) of an opening, in x"""
    HO.stripes((x0,y),(x1,y),.16,h,'pap26',(gap[0]-x0,gap[1]-x0,gap[2]) if gap else None,.20)
    for a,b in(((x0,gap[0]),(gap[1],x1)) if gap else ((x0,x1),)): cube(((a+b)/2,y-.02,.08),(b-a,.05,.16),'HsTrim','skt26',bevel=0)
def doorway(x=-2.7,y=BY,w=.95,h=2.05,ajar=0):
    a,b=x-w/2,x+w/2; cube((x,y+.5,1.1),(w+.4,.05,2.3),'PkK','ddk',bevel=0)
    for q in(a-.06,b+.06): cube((q,y-.03,h/2+.05),(.12,.12,h+.1),'HsTrim','dfr26',bevel=0)
    cube((x,y-.03,h+.06),(w+.24,.12,.12),'HsTrim','dfr26',bevel=0)
def window(x=1.9,y=BY,z=1.65,w=1.15,h=1.15):
    cube((x,y-.01,z),(w,.03,h),'PkPaper','wgl',bevel=0); [cube((x+q*w/2,y-.04,z),(.08,.08,h+.08),'HsTrim','wfr',bevel=0) for q in(-1,0,1)]; [cube((x,y-.04,z+q*h/2),(w+.08,.08,.08),'HsTrim','wfr',bevel=0) for q in(-1,0,1)]; cube((x,y-.10,z-h/2-.05),(w+.3,.2,.05),'HsTrim','wfr',bevel=0)
def room(door=-2.7,win=1.9,stuff=1,couch=0):
    floor(); wall(gap=(door-.47,door+.47,2.05) if door is not None else None)
    if door is not None: doorway(door)
    if win is not None: window(win)
    if stuff: frame(.25,2.0); rods([((.9,BY-.25,0),(.9,BY-.25,1.35),.02)],'PkK','stl',8) if 0 else None
def frame(x,z,w=.62,h=.48,y=BY): cube((x,y-.03,z),(w,.05,h),'PkK','pf26',bevel=0); cube((x,y-.06,z),(w-.12,.03,h-.12),'PkPaper','pf26',bevel=0); ball((x,y-.08,z-.03),(w*.45,.01,h*.34),'PkS','pf26'); [ball((x+q*w*.10,y-.08,z+h*.20),(.05,.01,.09),'PkS','pf26') for q in(-1,1)]
def blob(c,rx,rz,y,mt,name,seed=1,n=44,rough=.10):
    """a ragged patch, upright"""
    r=random.Random(seed); P=[(c[0]+rx*q*math.cos(a),y,max(.0,c[1]+rz*q*math.sin(a))) for a,q in((2*pi*i/n,1+rough*math.sin(3*2*pi*i/n+seed)+rough*.6*math.sin(7*2*pi*i/n+2*seed)+r.uniform(-.05,.05)) for i in range(n))]; base.mesh(name,P,[tuple(range(n))],m(mt),False); rods([(P[i],P[(i+1)%n],.006) for i in range(n)],'PkK',name+'e',5); return P
def band(P,w,mt='HsPapB',name='band',across=(1,0,0)):
    """a strip of paper along the points P"""
    a=V(across).normalized()*w/2; Q=[]; [Q.extend((tuple(V(p)-a),tuple(V(p)+a))) for p in P]; n=len(P); base.mesh(name,Q,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m(mt),True); rods([(Q[2*i+k],Q[2*i+2+k],.005) for i in range(n-1) for k in(0,1)]+[(Q[0],Q[1],.005),(Q[-2],Q[-1],.005)],'PkK',name+'e',5)
def curl(at,l=.5,w=.20,r=.07,mt='HsPapB'):
    """a strip that hangs from the top of a tear and rolls up at its end"""
    x,y,z=at; P=[(x,y-.02-.10*(t/8)**2,z-l*t/8) for t in range(9)]; yy,zz=P[-1][1],P[-1][2]; P+=[(x,yy-r+r*math.cos(a),zz-r*math.sin(a)) for a in np.linspace(.3,5.2,14)]; band(P,w,mt,'curl')
def torn(layers=3,c=(0,1.45),rx=.95,rz=.85,y=BY,seed=2):
    """paper under paper: stripes, dots, flowers, and at last the plaster"""
    r=random.Random(seed); inside=lambda x,z,k:((x-c[0])/(rx*k))**2+((z-c[1])/(rz*k))**2<1
    if layers>0:
        blob(c,rx,rz,y-.006,'PkPaper','tn1',seed); k1,k0=(.66 if layers>1 else 0),.86
        for i in range(-9,10):
            for j in range(-9,10):
                x,z=c[0]+.17*i+(.085 if j%2 else 0),c[1]+.15*j
                if inside(x,z,k0): ball((x,y-.010,z),(.075,.004,.075),'PkR','tnd',None,12)
    if layers>1:
        blob((c[0]+.02,c[1]-.02),rx*.74,rz*.74,y-.016,'PkS','tn2',seed+3)
        for i in range(-5,6):
            for j in range(-5,6):
                x,z=c[0]+.23*i+(.115 if j%2 else 0),c[1]+.20*j
                if inside(x,z,.62): [ball((x+.035*math.cos(a),y-.020,z+.035*math.sin(a)),(.045,.004,.045),'PkPaper','tnf',None,10) for a in(2*pi*k/5 for k in range(5))]; ball((x,y-.024,z),(.03,.004,.03),'PkK','tnf',None,10)
    if layers>2: blob((c[0]+.01,c[1]),rx*.50,rz*.50,y-.030,'PkPaper','tn3',seed+5)
    [curl((c[0]+rx*q*.8,y-.03,c[1]+rz*math.sqrt(1-min(.99,(q*.8)**2))*.9),r.uniform(.25,.5),.18) for q in(-.95,-.35,.45,1.0)]
def scraps(at,n=14,seed=3,R=.9):
    r=random.Random(seed)
    for i in range(n): a,q=r.uniform(0,2*pi),R*math.sqrt(r.random()); M=Tr((at[0]+q*math.cos(a),at[1]+q*math.sin(a)*.6,.02+.012*i))@Rz(r.uniform(0,360)); w,l=r.uniform(.10,.2),r.uniform(.2,.5); band([M@V((0,l*(t/8-.5),.05*(2*t/8-1)**2)) for t in range(9)],w,('HsPapB','PkPaper','PkS')[i%3],'scr',(M.to_3x3()@V((1,0,0))))
def cupboard(at=(1.15,.9),open_=1,yaw=-35):
    g=root('cup26',Tr((*at,0))@Rz(yaw)); w,d,h=1.1,.5,1.75
    for c,s in(((0,d/2,h/2),(w,.03,h)),((-w/2,0,h/2),(.04,d,h)),((w/2,0,h/2),(.04,d,h)),((0,0,h),(w+.1,d+.08,.06)),((0,0,.10),(w,d,.2))): cube(c,s,'PkWood','cb26',g,bevel=0)
    cube((0,d/2-.03,h/2),(w-.06,.02,h-.1),'PkK','cbk26',g,bevel=0); [cube((0,0,z),(w-.06,d-.04,.03),'PkWood','cb26',g,bevel=0) for z in(.62,1.05,1.42)]
    for s in(-1,1): k=root('cd',Tr((s*w/2,-d/2,0))@Rz(s*(105 if open_ else 0)),g) if 0 else root('cd',Tr((*at,0))@Rz(yaw)@Tr((s*w/2,-d/2,0))@Rz(s*(105 if open_ else 0))); cube((-s*w/4,-.02,.97),(w/2-.02,.04,1.5),'PkWood','cdd',k,bevel=0); cube((-s*w/4,-.045,.97),(w/2-.16,.02,1.3),'PkG','cdd',k,bevel=0); ball((-s*(w/2-.07),-.07,.97),.05,'PkK','cdk',k)
def drawers(at=(1.05,.5),pull=(0,.34,0),yaw=-30):
    g=root('dr26',Tr((*at,0))@Rz(yaw)); w,d,h=1.05,.5,1.02; cube((0,0,h/2),(w,d,h),'PkWood','drb',g,bevel=.01); cube((0,0,h+.02),(w+.08,d+.06,.05),'PkWood','drb',g,bevel=.01)
    for i,p in enumerate(pull): z=.20+.31*i; cube((0,-d/2-p-.01,z),(w-.08,.04,.27),'PkWood','drf',g,bevel=.005); rods([((-.09,-d/2-p-.06,z),(.09,-d/2-p-.06,z),.014)],'PkK','drh',8,g); p and (cube((0,-d/2-p/2,z+.02),(w-.14,p,.02),'PkK','dri',g,bevel=0),[cube((q*(w/2-.07),-d/2-p/2,z+.02),(.02,p,.2),'PkWood','dri',g,bevel=0) for q in(-1,1)])
def hole_(x0,y0,x1,y1): cube(((x0+x1)/2,(y0+y1)/2,.008),(x1-x0,y1-y0,.016),'PkK','fh26',bevel=0)
def post(top=1.50,x=0.,y=BY-.10,n=9,low=.44,k=1.,seg=None):
    """the frame of a door, and somebody who got taller. Two feelers on every mark"""
    cube((x,y,1.3),(.34,.12,2.6),'HsTrim','post',bevel=0); r=random.Random(4); yy=y-.066; L=[]
    Z=[low+(top-low)*(1-(1-i/(n-1))**1.5) for i in range(n)]
    for i,z in enumerate(Z):
        q=r.uniform(-.006,.006); L+=[((x-.13,yy,z+q),(x+.13,yy,z-q),.0038*k)]; c=x-.02+r.uniform(-.02,.02); f=.050+.030*i/(n-1)
        for s in(-1,1): P=[(c+s*(.018+f*.85*t**1.5),yy,z+.008+f*1.15*math.sin(t*2.2)) for t in np.linspace(0,1,8)]; L+=[(a,b,.0030*k) for a,b in zip(P,P[1:])]
    rods(L,'PkK','pencil',6); return Z
# ------------------------------------------------------------------ shots
def burst26(y,c,rx,rz,seed=2,n=46,inside=1,drip=(.10,.55)):
    """where a shot went in: dark, ragged, and spaghetti round the edge. It faces -Y"""
    import melt; r=random.Random(seed); rg=np.random.default_rng(seed); P=[]
    for i in range(n): a=2*pi*i/n; q=1+.10*math.sin(5*a+seed)+.06*math.sin(9*a+2*seed); P.append((c[0]+rx*q*math.cos(a),y-.02,max(.02,c[1]+rz*q*math.sin(a))))
    base.mesh('hl26',P,[tuple(range(n))],m('PkK'),False); L=[]
    for i in range(70):
        x,_,z=P[rg.integers(0,n)]; l=rg.uniform(*drip)*(1 if z>.5 else .4); sw=rg.uniform(-.1,.1); L.append(np.array([(x+sw*t+.02*math.sin(7*t+i),y-.05-.06*math.sin(pi*t)*rg.uniform(.5,1),max(.012,z+.03-l*t)) for t in np.linspace(0,1,24)]))
    melt.tubes(L,.014)
HY=SL.HY
def opened(eat=0,y=HY,w=7.2,h=3.2,rise=2.4):
    """the house on the last page of chapter 25, and the front of it is spaghetti: open like a doll's house"""
    import melt; SL.grass(); HO.tree((-7.2,10.),1.5); HO.tree((7.4,11.),1.3); e=.5
    LO.flat(-w/2,y,w/2,y+4,.03,'HsFloor','ofl'); HO.stripes((-w/2,y+3.0),(w/2,y+3.0),.05,h,'opap',None,.30); [cube((x,y+1.5,h/2),(.14,3.0,h),'HsTrim','osd',bevel=0) for x in(-w/2,w/2)]; cube((.35,y+1.7,h/2),(.10,2.6,h),'HsTrim','opt',bevel=0)
    base.mesh('hroof',[(-w/2-e,y-.4,h-.1),(w/2+e,y-.4,h-.1),(w/2+e,y+4.4,h-.1),(-w/2-e,y+4.4,h-.1),(-w/2-e,y+2,h+rise),(w/2+e,y+2,h+rise)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],m('HsCab'),False); cube((0,y-.42,h-.1),(w+2*e+.04,.08,.15),'HsTrim','hgut',bevel=0)
    # what is in it: on the left where they sit, on the right where they cook
    F.oldcouch(Tr((-2.3,y+2.35,.03))); frame(-2.3,1.9,.9,.6,y+3.0); frame(-.55,1.75,.5,.7,y+3.0); SL.smalllamp(Tr((-.75,y+2.4,.75)),1.2); cube((-.75,y+2.4,.4),(.5,.4,.7),'PkWood','ost',bevel=0)
    A.fridge(Tr((3.0,y+2.5,.03))); cube((1.5,y+2.65,.48),(1.9,.55,.92),'PkWood','okc',bevel=0); cube((1.5,y+2.62,.96),(2.0,.62,.05),'PkPaper','okc',bevel=0); cube((1.5,y+2.9,2.1),(1.9,.3,.6),'PkWood','okc',bevel=0)
    rg=np.random.default_rng(6); L=[]
    for i in range(330):
        x=rg.uniform(-w/2-.1,w/2+.1); u=x/(w/2); l=rg.uniform(.12,.45)+.95*max(0,abs(u)-.72)*rg.uniform(.6,2.6); L.append(np.array([(x+.03*math.sin(6*t+i),y-.10-.05*math.sin(pi*t),h-.16-l*t) for t in np.linspace(0,1,20)]))
    melt.tubes(L,.016); LA=[]
    for i,(x,R,H) in enumerate(((-2.9,.75,.34),(-1.5,.8,.26),(-.2,.7,.22),(1.2,.85,.28),(2.7,.8,.36))[eat:]): PK.pile((x,y-.45),R,H,420,.017,3,i+2,0.)
# ------------------------------------------------------------------ letters
def envelope(M,k=1.,lines=1,name='env'):
    """a letter, .24 x .15, its front to -Y"""
    g=root(name,M@S(k)); w,h=.24,.15; cube((0,0,0),(w,.006,h),'PkPaper',name+'p',g,bevel=0); rods([((a*w/2,-.004,b*h/2),(c*w/2,-.004,d*h/2),.0016) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],'PkK',name+'e',5,g)
    cube((.092,-.005,.048),(.032,.003,.036),'PkR',name+'s',g,bevel=0)
    if lines: [cube((-.02+dx,-.005,z),(q,.002,.007),'PkK',name+'l',g,bevel=0) for dx,z,q in((0,.008,.10),(-.005,-.012,.09),(.0,-.032,.10))]
    return g
def stack(M,n=26,k=1.):
    """they still get her mail"""
    r=random.Random(3); g=root('stk',M@S(k)); [cube((r.uniform(-.015,.015),r.uniform(-.015,.015),.010*i),(.24,.15,.008),('PkPaper','PkPaper','PkS')[i%3],'stkp',g,rot=(0,0,r.uniform(-.14,.14)),bevel=0) for i in range(n)]; rods([((-.125,0,-.01),(-.125,0,.010*n),.004),((.125,0,-.01),(.125,0,.010*n),.004),((-.125,0,.010*n),(.125,0,.010*n),.004)],'PkK','stks',5,g); return g
