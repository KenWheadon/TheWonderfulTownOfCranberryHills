"""arrest.py : the things chapter 18 adds to the house of chapter 16 and the parking lot of chapter 17. Metres, Z up, things face -Y.
jar() the cookie jar, bill() the fake hundred, fridge(), peg() with his hat, window things: loot carried by burglars, rope() round somebody on a chair, cuffs(), ruler(), board() ironing board and iron(), plate(), leaves() and papers() in the wind, gust() the wind when it is spaghetti, tears() and puddle() of the unicorn."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import base,park as PK
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi
PK.COL.update(LtGhost=(.35,.35,.36),Beef=(.30,.12,.05),ArRed=(.60,.02,.02),ArWhite=(.90,.89,.86),ArGrey=(.22,.22,.23),ArPale=(.62,.63,.64),ArBlack=(.010,.010,.012),ArCookie=(.55,.36,.18),ArChip=(.05,.025,.012),ArRope=(.70,.58,.36),ArWater=(.88,.93,.97),ArLeaf=(.45,.45,.45),ArGlass=(.80,.84,.86))
def lathe(P,mt,name,parent=None,n=48,M=None,cap=False):
    o=base.lathe(P,m(mt),n,name,parent,cap)
    if M is not None: o.matrix_world=M
    return o
def cookie(M,r=.055,parent=None,seed=1,bite=0,name='cookie'):
    g=root(name,M); rg=random.Random(seed); g.parent=parent; n=40; P=[]
    for z,q in((0,.90),(.006,1.),(.012,.96),(.017,.70),(.019,0.)):
        for j in range(n):
            a=2*pi*j/n; k=r*q*(1+.03*math.sin(a*5+seed)+.02*math.sin(a*9)); x,y=k*math.cos(a),k*math.sin(a)
            if bite: d=math.hypot(x-r*.95,y); 
            if bite and d<r*.62: f=r*.62/max(d,1e-4); x,y=r*.95+(x-r*.95)*f,y*f
            P.append((x,y,z))
    base.mesh(name,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)]+[tuple(range(n))[::-1]],m('ArCookie'),True,g)
    for i in range(9):
        a,q=rg.uniform(0,6.28),rg.uniform(0,.75)*r; x,y=q*math.cos(a),q*math.sin(a)
        if bite and math.hypot(x-r*.95,y)<r*.72: continue
        ball((x,y,.0185),(r*.24,r*.24,r*.14),'ArChip',name+'_chip',g,12)
    return g
def jar(M,lid=1,gun=0,name='jar',label=1,n=9):
    """a big white cookie jar, open or shut. 34 cm high"""
    g=root(name,M); lathe([(0,.0),(.105,.0),(.125,.02),(.135,.10),(.135,.20),(.118,.245),(.118,.262),(.110,.262),(.110,.240),(.125,.19),(.122,.03),(0,.02)],'ArWhite',name+'_pot',g); lathe([(.137,.205),(.140,.205),(.140,.216),(.137,.216)],'ArRed',name+'_band',g)
    if label: words('COOKIES',(0,-.142,.145),.052,parent=g); words('AFTER DINNER',(0,-.142,.088),.030,'PkInkR',parent=g)
    if lid: jarlid(None,g)
    rg=random.Random(4)
    for i in range(n): a=2*pi*i/n; cookie(Tr((.066*math.cos(a),.066*math.sin(a),.195+.004*(i%3)))@Rz(math.degrees(a))@Ry(rg.uniform(-28,-8)),.050,g,i,name=name+'_cookie')
    if gun:
        import revolver as RV; r=RV.revolver(0); r.name='jargun'; r.parent=g; r.matrix_local=Tr((.012,.02,.215))@Rz(28)@Rx(96)@Ry(8)@Tr((0,.09,-.05)) if isinstance(gun,int) else gun
    return g
STICK=Tr((.03,-.01,.425))@Rz(-66)@Rx(86)      # for jar(gun=STICK): the grip looks out, so that everybody can see it
def grocerylist(M,w=.24):
    """what she wrote down. The same list as in chapter 17"""
    import shop as SH; return SH.grocerylist(M,w)
def jarlid(M=None,parent=None):
    g=root('jarlid',M); g.parent=parent; z=.262 if parent else 0; lathe([(0,z+.035),(.05,z+.033),(.10,z+.020),(.124,z+.006),(.124,z),(0,z)],'ArWhite','jarlid_a',g); ball((0,0,z+.050),.040,'ArRed','jarlid_k',g); return g
def bill(M,k=1.,name='fakebill'):
    """a hundred, drawn by hand in crayon: a shrimp in the middle, and the word spelled as it sounds"""
    g=root(name,M@Matrix.Scale(k,4)); w,h=.30,.135; cube((0,0,0),(w,.0014,h),'ArWhite',name+'_p',g,bevel=0); y=-.0022
    L=[]; rg=random.Random(3)
    for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
        P=[V((a[0]+(b[0]-a[0])*t,0,a[1]+(b[1]-a[1])*t)) for t in np.linspace(0,1,9)]; P=[V((p.x*(w/2-.012)+rg.uniform(-.0016,.0016),y,p.z*(h/2-.011)+rg.uniform(-.0016,.0016))) for p in P]; L+=[(c,d,.0014) for c,d in zip(P,P[1:])]
    # the shrimp: a curl with a hat
    C=[V((.034*math.cos(t)*(1-.10*t),y,-.004+.030*math.sin(t)*(1-.08*t))) for t in np.linspace(.9,5.0,22)]; L+=[(a,b,.0030-.0012*i/22) for i,(a,b) in enumerate(zip(C,C[1:]))]; L+=[(c,c+(c-V((0,y,-.004))).normalized()*-.010,.0010) for c in C[4:18:3]]
    L+=[(V((-.002,y,.030)),V((.044,y,.036)),.0018),(V((.008,y,.032)),V((.012,y,.048)),.0016),(V((.012,y,.048)),V((.030,y,.050)),.0016),(V((.030,y,.050)),V((.034,y,.035)),.0016)]; rods(L,'PkInkR',name+'_l',6,g); ball((.020,y,.021),(.005,.002,.005),'PkInk',name+'_e',g,10)
    for x in(-.108,.108): words('100',(x,y,.030 if x<0 else -.030),.030,'PkInk',(90,random.Random(x).uniform(-9,9),0),g)
    words('ONE HUNDRED DOLARS',(0,y,-.050),.0175,'PkInk',(90,-1.5,0),g); return g
def fridge(M,name='fridge',open_=0):
    g=root(name,M); cube((0,0,.90),(.78,.68,1.74),'ArWhite',name+'_b',g,bevel=.05); cube((0,-.345,.58),(.76,.05,1.02),'ArWhite',name+'_d1',g,bevel=.025); cube((0,-.345,1.44),(.76,.05,.62),'ArWhite',name+'_d2',g,bevel=.025)
    rods([((-.30,-.41,.72),(-.30,-.41,1.02),.014),((-.30,-.41,1.20),(-.30,-.41,1.46),.014)],'ArPale',name+'_h',10,g); [cube((x,-.2,.02),(.08,.08,.05),'ArBlack',name+'_f',g) for x in(-.3,.3)]; return g
def magnet(at,r=.016): return ball(at,(r*2,r,r*2),'ArRed','magnet')
def hook(at,hat=1,yaw=0,k=1.):
    """a wooden peg in the wall behind it (+Y), with his fedora on it"""
    g=root('peg',Tr(at)@Rz(yaw)); cube((0,.0,0),(.30,.03,.11),'ArGrey','peg_b',g,bevel=.012); rods([((0,0,0),(0,-.13,.035),.013)],'ArPale','peg_r',12,g); ball((0,-.13,.036),.034,'ArPale','peg_k',g)
    if hat: import shrimp as S; h=S.fedora(V((0,0,0)),k); h.name='loosehat'; h.parent=g; h.matrix_local=Tr((0,-.095,-.035))@Rx(62)
    return g
def hat(M,k=1.):
    import shrimp as S; h=S.fedora(V((0,0,0)),k); h.name='loosehat'; h.matrix_world=M; bpy.context.view_layer.update(); return h
def rope(c,rx,ry,z0,z1,n=5,r=.013,yaw=0,name='rope'):
    """turns of rope round somebody and the back of the chair"""
    P=[]
    for i in range(n*36+1): a=2*pi*i/36; u=i/(n*36); P.append(V((rx*math.copysign(abs(math.cos(a))**.7,math.cos(a)),ry*math.copysign(abs(math.sin(a))**.7,math.sin(a)),z0+(z1-z0)*u+.008*math.sin(a*2))))
    M=Tr(c)@Rz(yaw); P=[M@p for p in P]; o=base.tube([tuple(p) for p in P],r,m('ArRope'),8); o.name=name
    k=M@V((rx*.3,-ry*1.02,(z0+z1)/2)); ball(k,(.05,.04,.05),'ArRope',name+'_k'); [setattr(base.tube([tuple(k),tuple(k+M.to_3x3()@V((sx*.05,-.03,-.03))),tuple(k+M.to_3x3()@V((sx*.07,-.03,-.12)))],r*.8,m('ArRope'),8),'name',name+'_e') for sx in(-1,1)]; return o
def cuffs(a,b,Da,Db,r=.040):
    """handcuffs round two wrists. a, b: places, Da, Db: the way each forearm points"""
    for i,(c,d) in enumerate(((a,Da),(b,Db))):
        c,d=V(c),V(d).normalized(); x=d.orthogonal().normalized(); y=d.cross(x); P=[tuple(c+(x*math.cos(t)+y*math.sin(t))*r) for t in np.linspace(0,2*pi,33)]; o=base.tube(P,.0125,m('ArPale'),10); o.name='cuff%d'%i
    A,B=V(a),V(b); d=(B-A).normalized(); A,B=A+d*r,B-d*r; n=7
    for i in range(n): t=(i+.5)/n; c=A.lerp(B,t)-V((0,0,.05*math.sin(pi*t))); P=[]; u=d; v=V((0,0,1)) if i%2 else d.cross(V((0,0,1))).normalized(); o=base.tube([tuple(c+u*.014*math.cos(q)+v*.008*math.sin(q)) for q in np.linspace(0,2*pi,17)],.0050,m('ArPale'),6); o.name='cuffchain'
def ruler(a,b,w=.05):
    a,b=V(a),V(b); d=b-a; L=d.length; g=root('ruler',Matrix.Translation(a)@Rz(math.degrees(math.atan2(d.y,d.x)))); cube((L/2,0,.004),(L,w,.006),'ArWhite','ruler_b',g,bevel=0); n=12
    for i in range(n+1): h=w*(.62 if i%2==0 else .36); cube((L*i/n*.96+L*.02,w/2-h/2,.0085),(.0035,h,.002),'PkInk','ruler_t',g,bevel=0)
    return g
def ironboard(M):
    g=root('iboard',M); P=[]; n=40
    for z in(.86,.89):
        for j in range(n):
            a=2*pi*j/n; x=.66*math.cos(a); y=.19*math.copysign(abs(math.sin(a))**.6,math.sin(a))*(1 if x<.1 else 1-.75*((x-.1)/.56)**1.6); P.append((x,y,z))
    base.mesh('iboard_t',P,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m('ArWhite'),False,g); rods([((-.42,-.16,0),(.36,-.10,.86),.013),((-.42,.16,0),(.36,.10,.86),.013),((.42,-.16,0),(-.36,-.10,.86),.013),((.42,.16,0),(-.36,.10,.86),.013),((-.42,-.2,.013),(-.42,.2,.013),.013),((.42,-.2,.013),(.42,.2,.013),.013)],'ArPale','iboard_l',10,g); return g
def iron(M,k=1.):
    g=root('iron',M@Matrix.Scale(k,4)); n=30; prof=((0,1.),(.02,1.),(.05,.86),(.075,.60)); P=[]
    for z,q in prof:
        for j in range(n): a=2*pi*j/n; x=.12*math.cos(a); y=.055*math.sin(a)*(1 if x<0 else max(.02,1-(x/.12)**1.5)); P.append((x*q,y*q,z))
    base.mesh('iron_b',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(3*n,4*n))],m('ArRed'),True,g); rods([((-.06,0,.07),(-.06,0,.13),.012),((.045,0,.07),(.05,0,.13),.012),((-.075,0,.13),(.065,0,.13),.015)],'ArBlack','iron_h',12,g); return g
def shirt(M):
    """a white shirt, laid flat"""
    g=root('shirt',M); O=[(-.10,.20),(-.05,.17),(.05,.17),(.10,.20),(.34,.10),(.29,.0),(.17,.05),(.17,-.30),(-.17,-.30),(-.17,.05),(-.29,.0),(-.34,.10)]; n=len(O); base.mesh('shirt_b',[(x,y,0) for x,y in O]+[(x,y,.012) for x,y in O],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n,2*n))],m('ArWhite'),False,g); [ball((0,.12-.08*i,.013),(.014,.014,.006),'ArGrey','shirt_k',g,12) for i in range(5)]; return g
def plate(at,food='roast',r=.14):
    lathe([(0,.004),(r*.6,.004),(r*.72,.012),(r,.022),(r*1.01,.018),(r*.7,.004),(r*.55,0),(0,0)],'ArWhite','plate').location=at; x,y,z=at
    if food=='roast':
        ball((x-.02,y,z+.035),(.13,.10,.07),'ArCookie','roast'); [ball((x+.06,y-.04+.03*i,z+.018),(.026,.026,.026),'ArPale','pea',seg=12) for i in range(4)]
def bowtray(at): pass
def duster(M):
    g=root('duster',M); rods([((0,0,-.12),(0,0,.16),.011)],'ArBlack','duster_h',12,g); rg=random.Random(2); L=[]
    for i in range(70): a=rg.uniform(0,6.28); u=rg.uniform(0,1); z=.14+.16*u; l=rg.uniform(.07,.11)*(1-.45*abs(u-.4)); d=V((math.cos(a),math.sin(a),rg.uniform(.0,.7))).normalized(); L.append((V((0,0,z)),V((0,0,z))+d*l,.012))
    rods(L,'ArRed','duster_f',6,g); return g
# ------------------------------------------------------------------ wind
def leaves(P,seed=2,r=.05,name='leaf'):
    """P: places. Flat leaves and scraps, each turned its own way"""
    rg=random.Random(seed); v=[];f=[]
    for p in P:
        M=Tr(p)@Rz(rg.uniform(0,360))@Rx(rg.uniform(0,360)); k=r*rg.uniform(.7,1.4); i=len(v); v+=[M@V(q) for q in((-k,0,0),(-k*.3,k*.45,.1*k),(k*.5,k*.35,0),(k*1.2,0,-.15*k),(k*.5,-k*.35,0),(-k*.3,-k*.45,.1*k))]; f.append(tuple(range(i,i+6)))
    return base.mesh(name,v,f,m('ArLeaf'),False)
def paper(M,w=.42,h=.55,bend=.10,head='NOBODY SAW ANYTHING',name='newspaper'):
    g=root(name,M); n=14; S=lambda u:bend*math.sin(u*pi*1.6+.4); P=[]
    for k in range(2):
        for i in range(n+1): u=i/n; P.append(((u-.5)*w,S(u),(-.5+k)*h))
    base.mesh(name+'_p',P,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m('ArWhite'),True,g); L=[]
    for r_ in range(9):
        z=h*(.18-.075*r_)
        for a,b in((.06,.47),(.53,.94)):
            U=np.linspace(a,b,6); q=[V(((u-.5)*w,S(u)-.004,z)) for u in U]; L+=[(c,d,.0035) for c,d in zip(q,q[1:])]
    U=np.linspace(.08,.92,10); 
    for z,t in((h*.40,.016),(h*.31,.012)): q=[V(((u-.5)*w,S(u)-.006,z)) for u in U]; L+=[(c,d,t) for c,d in zip(q,q[1:])]
    rods(L,'PkInk',name+'_l',5,g); return g
def swirl(M,L=6.,R=1.,turns=1.6,k=150,flip=1,wave=.35):
    """the sign for wind: a long line that curls up at its end. In X and Z, starting at the origin"""
    A=[]; n1=int(k*.55)
    for i in range(n1): u=i/(n1-1); A.append((L*u,0,wave*math.sin(u*pi*1.5)*(1-u)))
    n2=k-n1
    for i in range(1,n2+1): u=i/n2; t=u*2*pi*turns; r=R*(1-.80*u); A.append((L+r*math.sin(t)+ (0),.0,flip*(R-r*math.cos(t)-(R-r)*.0)))
    P=np.array(A); return np.array([tuple(M@V(p)) for p in P])
def gust(C,n=46,rad=.030,spread=.34,seed=3,fray=.9):
    """C: centre lines (k,3). Every one becomes a rope of combed noodles, loose at the start and the end"""
    import melt; rg=np.random.default_rng(seed); A=[]
    for c in C:
        k=len(c); u=np.linspace(0,1,k)[:,None]; t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; y=np.tile([0,1.,0],(k,1)); s=np.cross(t,y)
        for i in range(n):
            a,r=rg.uniform(0,6.28),spread*math.sqrt(rg.random()); tw=rg.uniform(1.,2.5); i0=int(rg.uniform(0,.16)*k); i1=int(k*(1-rg.uniform(0,.05))); w=(.55+.45*np.sin(u*pi))*r*(1+fray*np.clip(.18-u,0,1)*5); ph=a+tw*u*6.28*.5; p=c+s*np.cos(ph)*w+y*np.sin(ph)*w*.7+s*(.05*np.sin(u*30+a*7)); A.append(p[i0:i1])
    k=min(len(a) for a in A); return melt.tubes([a[np.linspace(0,len(a)-1,k).round().astype(int)] for a in A],rad)
def drop(at,r=.05):
    o=base.lathe([(0,-1.),(.62,-.80),(.98,-.25),(.95,.18),(.62,.75),(.25,1.35),(0,1.9)],m('ArWater'),28,'teardrop',None); o.location=at; o.scale=(r,)*3; return o
def puddle(at,R=1.,seed=1,k=.6):
    rg=random.Random(seed); n=70; q=[rg.uniform(0,6.28) for _ in range(4)]; P=[(at[0]+R*(1+.12*math.sin(3*a+q[0])+.08*math.sin(5*a+q[1]))*math.cos(a),at[1]+k*R*(1+.12*math.sin(2*a+q[2])+.07*math.sin(6*a+q[3]))*math.sin(a),at[2]+.006) for a in np.linspace(0,2*pi,n,endpoint=False)]; return base.mesh('puddle',P,[tuple(range(n))],m('ArWater'),False)
def tape(a,b,t='CRIME SCENE  ',z=1.0,h=.13,sag=.08):
    a,b=V((*a,z)),V((*b,z)); d=b-a; L=d.length; g=root('tape',Tr(a)@Rz(math.degrees(math.atan2(d.y,d.x)))); n=24; Z=lambda u:-sag*4*u*(1-u); base.mesh('tape_b',[(L*i/n,0,Z(i/n)+s*h/2) for s in(-1,1) for i in range(n+1)],[(i,i+1,n+2+i,n+1+i) for i in range(n)],m('ArWhite'),True,g); k=max(1,int(L/1.35)); [words('CRIME SCENE',(L*(i+.5)/k,-.004,Z((i+.5)/k)),.105,'PkInkR',parent=g) for i in range(k)]; [rods([((x,0,-z),(x,0,.12),.022)],'ArGrey','tapepost',10,g) for x in(0,L)]; return g
def courses(at):
    """a three-course dinner on a laid table: soup, a roast on its platter, and a cake. at: the middle of the table top"""
    x,y,z=at
    def lat(P,mt,n,c,k=1.): o=lathe([(a*k,b*k) for a,b in P],mt,n); o.location=c; return o
    lat([(0,.012),(.16,.012),(.215,.022),(.22,.030),(.16,.018),(0,.018)],'ArWhite','platter',(x+.02,y+.02,z)).scale=(1.15,.85,1)
    ball((x+.02,y+.02,z+.095),(.150,.105,.085),'ArCookie','roastb'); [ball((x+.02+sx*.125,y-.055,z+.075),(.055,.05,.045),'ArCookie','leg') for sx in(-1,1)]; rods([((x+.02+sx*.15,y-.075,z+.085),(x+.02+sx*.215,y-.115,z+.125),.013) for sx in(-1,1)],'ArWhite','bone',10); [ball((x+.02+sx*.222,y-.120,z+.130),.021,'ArWhite','bonek') for sx in(-1,1)]
    for i in range(12): a=2*pi*i/12; ball((x+.02+.205*math.cos(a),y+.02+.148*math.sin(a),z+.035),.021,'ArRed' if i%3==0 else 'ArPale','garnish',seg=12)
    lat([(0,0),(.07,0),(.07,.008),(.015,.016),(.015,.075),(.13,.085),(.13,.095),(0,.095)],'ArWhite','stand',(x+.05,y+.40,z)); lat([(0,0),(.108,0),(.112,.05),(.108,.10),(0,.104)],'ArCookie','cake',(x+.05,y+.40,z+.095)); lat([(0,.0),(.114,.0),(.118,.018),(.110,.030),(0,.034)],'ArWhite','icing',(x+.05,y+.40,z+.180)); [ball((x+.05+.082*math.cos(a),y+.40+.082*math.sin(a),z+.222),.017,'ArRed','cherry',seg=12) for a in np.linspace(0,2*pi,9)[:-1]]
    for sx in(-1,1):      # each place: a bowl of soup on its plate, a spoon, a glass
        c=(x+sx*.43,y-.03); plate((*c,z),None,.125); lat([(0,.014),(.045,.014),(.085,.055),(.095,.062),(.090,.064),(.078,.050),(0,.048)],'ArWhite','bowl',(*c,z)); lat([(0,.0),(.076,.0)],'ArRed','soup',(*c,z+.052)); rods([((c[0]-.03,c[1]-.165,z+.008),(c[0]+.09,c[1]-.165,z+.008),.006)],'ArPale','spoon',8); ball((c[0]-.045,c[1]-.165,z+.008),(.026,.017,.007),'ArPale','spoonb')
        lat([(0,0),(.035,0),(.035,.005),(.006,.010),(.006,.085),(.030,.105),(.040,.150),(.034,.190),(.031,.190),(.036,.150),(.026,.108),(0,.098)],'ArGlass','glass',(x+sx*.27,y+.26,z))
    for sx in(-1,1): lat([(0,0),(.045,0),(.045,.010),(.012,.018),(.012,.10),(.022,.108),(0,.110)],'ArBlack','cstick',(x+.05+sx*.20,y+.44,z)); rods([((x+.05+sx*.20,y+.44,z+.11),(x+.05+sx*.20,y+.44,z+.26),.012)],'ArWhite','candle',12); ball((x+.05+sx*.20,y+.44,z+.285),(.011,.011,.022),'ArRed','flame',seg=12)
