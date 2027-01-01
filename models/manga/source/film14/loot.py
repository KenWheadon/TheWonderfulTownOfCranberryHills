"""loot.py : the things in SHELL GAME: the red bullets, the frogs' own gun, their permit, the button, the chip, forks and napkins, the bread, the naan, the shop's box of bullets, the wall calendar."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
from people import mat,prim,link
import base,props as K
from base import lathe,tube
pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(math.radians(a),4,x)
def join(L,n): bpy.context.view_layer.update(); return K.join(L,n)
def bullet(k=1.,at=(0,0,0),M=None,shop=0):
    """stands on z=0, nose up, 6 cm at k=1: large, so that it reads. Red ones are the "magic" seven, white ones (shop=1) came from a shop this morning"""
    br=mat('ShopBrass',(.86,.84,.78),.4) if shop else mat('RedBrass',(.60,.03,.02),.3); ld=mat('ShopLead',(.80,.78,.74),.45) if shop else mat('RedLead',(.80,.10,.06),.35)
    o=join([lathe([(0,0),(.0125,0),(.0125,.003),(.0108,.0045),(.0108,.006),(.0120,.0075),(.0120,.036),(0,.036)],br,40),lathe([(.0112,.036),(.0110,.042),(.0092,.051),(.0055,.057),(0,.0595)],ld,40,cap=False)],'bagbullet'); o.matrix_world=(M or Tr(at))@Matrix.Scale(k,4); return o
def blackgun():
    """their revolver, and nobody may take it for his. His is a long, slim, silver one with a wooden grip. Theirs is a black snub nose: one square slab of a barrel with three slots in it, a fat drum with seven chambers, a hooded hammer and a white grip that curls into a hook. Held like his: the origin is in the palm, the barrel goes along -Y, and the bore is as high"""
    b=mat('FrogGun',(.012,.012,.014),.25,Coat_Weight=.6); e=mat('FrogGripEdge',(.86,.86,.88),.4); w=mat('FrogGrip',(.70,.68,.62),.4); k=mat('Bore',(.002,.002,.002),.9); L=[]
    L.append(tube([(0,-.008,.034),(0,.004,.008),(0,.016,-.018),(0,.030,-.044),(0,.034,-.062),(0,.024,-.078),(0,.006,-.082)],[.0165,.0185,.0190,.0205,.0200,.0165,.0110],w,18)); L[-1].scale=(.86,1,1)
    L+=[prim('box',V((0,-.014,.056)),(.026,.050,.060),b,bevel=.008),prim('box',V((0,-.068,.030)),(.024,.090,.014),b,bevel=.004),prim('box',V((0,-.068,.106)),(.022,.096,.012),b,bevel=.003)]
    L.append(prim('cyl',V((0,-.068,.068)),(.064,.064,.062),b,(pi/2,0,0),.004,40))
    for i in range(7): a=2*pi/7*i+pi/2; L.append(prim('cyl',V((.0330*math.cos(a),-.082,.068+.0330*math.sin(a))),(.0100,.0100,.040),e,(pi/2,0,0),0,16)); L.append(prim('cyl',V((.0205*math.cos(a+pi/7),-.0995,.068+.0205*math.sin(a+pi/7))),(.011,.011,.002),k,(pi/2,0,0),0,14))
    L+=[prim('box',V((0,-.150,.076)),(.034,.100,.062),b,bevel=.004),prim('box',V((0,-.199,.076)),(.0352,.006,.0632),e,bevel=.001),prim('cyl',V((0,-.2026,.074)),(.0200,.0200,.002),k,(pi/2,0,0),0,24),prim('box',V((0,-.190,.112)),(.005,.012,.012),e,bevel=.001)]
    for y in(-.128,-.150,-.172):
        for x in(-1,1): L.append(prim('box',V((x*.0172,y,.088)),(.0012,.012,.020),e,(.35,0,0),.0004))
    L+=[prim('box',V((0,.014,.092)),(.016,.026,.030),b,(-.45,0,0),.006)]
    L.append(tube([(0,-.022-.036*(1-math.cos(q)),.026-.032*math.sin(q)) for q in np.linspace(0,pi,18)],.0036,b,8)); L.append(tube([(0,-.046,.026),(0,-.053,.014),(0,-.049,.002)],.0034,e,8))
    g=join(L,'gunblack'); g.data.set_sharp_from_angle(angle=.6); return g
BLACKMUZZLE=V((0,-.204,.074))
def button(M,k=1.):
    bl=mat('CoatButton',(.09,.045,.02),.3,Coat_Weight=.6); bk=mat('BtnHole',(.01,.008,.006),.8)
    o=join([lathe([(.0,.0025),(.009,.0025),(.0105,.0045),(.0135,.0045),(.0145,.002),(.0135,0),(0,0)],bl,32)]+[prim('cyl',V((x*.0032,y*.0032,.0027)),(.0026,.0026,.0008),bk,bevel=0,seg=12) for x in(-1,1) for y in(-1,1)],'badgebutton'); o.matrix_world=M@Matrix.Scale(k,4); return o
def chip(M,k=1.):
    r=mat('ChipRed',(.55,.02,.02),.4); w=mat('ChipWhite',(.85,.83,.78),.5); L=[prim('cyl',V((0,0,0)),(.045,.045,.0075),r,bevel=.0015,seg=36),prim('cyl',V((0,0,0)),(.026,.026,.0082),w,bevel=.0008,seg=30)]
    for i in range(6): a=pi/3*i; L.append(prim('box',V((.0195*math.cos(a),.0195*math.sin(a),0)),(.0075,.008,.0080),w,(0,0,a),.0005))
    o=join(L,'badgechip'); o.matrix_world=M@Matrix.Scale(k,4); return o
def fork(M,k=1.):
    """tines up +Z, held at the origin"""
    s=mat('SteelFork',(.8,.8,.8),.3,.6); L=[tube([(0,0,-.09),(0,0,.05)],[.0042,.003],s,8),tube([(0,0,.05),(0,-.002,.065)],[.003,.007],s,8)]
    for x in(-.0105,-.0035,.0035,.0105): L.append(tube([(x*.5,-.002,.062),(x,-.004,.078),(x,-.002,.115)],[.002,.0021,.0012],s,6))
    o=join(L,'forkprop'); o.matrix_world=M@Matrix.Scale(k,4); return o
def napkin(h):
    """a white cloth tucked into the collar"""
    w=mat('Napkin',(.90,.89,.86),.9); b=h.rig.data.bones['Spine2'].head_local; P=[];F=[];n=14
    for i in range(n+1):
        for j in range(n+1):
            u=j/n*2-1; v=i/n; x=u*(.075+.15*v); z=b.z+.205-.36*v+.03*abs(u)*(1-v); P.append((x,b.y-.205-.055*math.sin(min(1,v*1.4)*pi/2)+.10*u*u+.006*math.sin(u*13)*v,z))
    F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)]; me=bpy.data.meshes.new('napkin'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('napkin',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.005; h.rigid('Spine2',[o],'napkin')
def slice_(M,k=1.,crust=0):
    """a slice of bread standing on its edge, or only the end crust of it"""
    c=mat('CrustS',(.42,.20,.06),.7); w=mat('Crumb',(.92,.86,.72),.9); P=[]
    for i in range(40): a=2*pi*i/40; r=1/(abs(math.cos(a))**4+abs(math.sin(a))**4)**.25; P.append((.052*r*math.cos(a)*(1.1 if math.sin(a)>.2 else 1),.055*r*math.sin(a)))
    def sl(s,d,m): me=bpy.data.meshes.new('s'); n=len(P); me.from_pydata([(x*s,y0,z*s) for y0 in(-d,d) for x,z in P],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(m); return link(bpy.data.objects.new('s',me))
    o=join([sl(1.,.007,c)]+([] if crust else [sl(.90,.0076,w)]),'badgeslice'); o.matrix_world=M@Matrix.Scale(k,4); return o
def permit(M,w=.24):
    """PERMIT TO CARRY one (1) gun"""
    import noise as NO
    def dr(im,d,f):
        q=(28,28,34); r=(176,22,22); t=lambda y,s,z,c=q,wt='ExtraBold':d.text((800,y),s,font=f(z,wt),fill=c,anchor='mm')
        d.rectangle((36,36,1564,1064),outline=q,width=12); d.rectangle((66,66,1534,1034),outline=q,width=4); t(190,'GUN PERMIT',190); d.line((140,320,1460,320),fill=q,width=7); t(420,'This lets the',72,q,'MediumItalic'); t(535,'YAKUZA FROGS',130); t(660,'carry one (1) gun.',84,q,'MediumItalic'); d.line((140,745,1460,745),fill=q,width=7)
        t(830,'VALID UNTIL',72,q,'Bold'); t(950,'TUESDAY',150,r)
    m=NO.page('permit',1600,1100,dr); o=NO.sheetobj(m,w,w*1100/1600); o.name='badgepermit'; o.matrix_world=M; return o
def roll(M,L=.10,r=.012):
    """the permit, rolled up"""
    w=mat('Napkin',(.90,.89,.86),.9); P=[];F=[];n=60
    for i in range(n+1): a=i/n*4.6*pi; q=r*(.35+.65*i/n); P+=[(q*math.cos(a),0,q*math.sin(a)),(q*math.cos(a),L,q*math.sin(a))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; me=bpy.data.meshes.new('roll'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); o=link(bpy.data.objects.new('badgeroll',me)); o.modifiers.new('t','SOLIDIFY').thickness=.0008; o.matrix_world=M; return o
def pile(at,R=.44,H=.34,n=520,meat=5,seed=3,floor=0.,rad=.0058): import spag; return spag.Spag(None,at,-9,R=R,H=H,n=n,rad=rad,meat=meat,seed=seed,still=True,floor=floor)
def cap(at,tilt=(0,0,0),col=(.016,.026,.075),k=1.):
    """a policeman's cap without its policeman"""
    c=mat('CapLoose',col,.7); b=mat('CapBandL',(.02,.02,.025),.3); g=mat('BadgeGold',(.95,.66,.20),.22,1.)
    o=join([lathe([(.0,.085),(.09,.083),(.128,.070),(.132,.058),(.108,.034),(.100,.030)],c,40,cap=False),lathe([(.100,.030),(.099,0),(.094,0)],b,40,cap=False),prim('box',V((0,-.115,-.004)),(.15,.075,.005),b,(.35,0,0),.002),prim('cyl',V((0,-.122,.052)),(.036,.042,.008),g,(pi/2-.25,0,0),.002,8)],'badgecap')
    o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o
def hat(at,tilt=(0,0,0),k=1.):
    """his fedora, on its own"""
    import shrimp as S; o=S.fedora((0,0,0)); o.name='badgehat'; o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o
def shades(at,tilt=(0,0,0),k=1.):
    blk=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); L=[prim('cyl',V((x*.095,0,0)),(.095,.078,.007),blk,(pi/2,0,x*.25),.002,32) for x in(-1,1)]+[prim('box',V((0,0,.012)),(.12,.008,.010),blk,bevel=.002)]+[prim('box',V((x*.145,.075,.0)),(.006,.15,.009),blk,(0,0,x*.05),.001) for x in(-1,1)]
    o=join(L,'badgeshades'); o.matrix_world=Tr(at)@R_(tilt[2],'Z')@R_(tilt[0],'X')@R_(tilt[1],'Y')@Matrix.Scale(k,4); return o

def bigfork(M,L=2.2):
    """a fork as tall as the frog who holds it, or nobody sees that it is one: tines up +Z, held at the origin"""
    s=mat('SteelFork',(.8,.8,.8),.3,.6); a=L*.42; L_=[tube([(0,0,-a),(0,0,a*.30)],[.040,.026],s,12),tube([(0,0,a*.30),(0,0,a*.42),(0,0,a*.60)],[.026,.05,.12],s,12)]; L_[1].scale=(1.5,.35,1)
    L_.append(prim('box',V((0,0,a*.66)),(.44,.045,.10),s,bevel=.02))
    for i in range(4): x=-.18+.12*i; L_.append(tube([(x,0,a*.66),(x,-.01,a*1.0),(x*1.04,0,a*1.36)],[.030,.027,.010],s,10))
    o=join(L_,'forkbig'); o.matrix_world=M; return o
def naan(M,k=1.):
    """a naan: flat, a teardrop, blistered brown. It stands in the XZ plane, 34 cm high at k=1"""
    c=mat('NaanDough',(.93,.86,.70),.85); b=mat('NaanChar',(.20,.08,.03),.9); r=random.Random(5); n=56; P=[(0,-.012,0)];F=[]; ed=[]
    for i in range(n): a=2*pi*i/n; w=.125*(1+.05*math.sin(a*5+1)+.03*math.sin(a*9)); x=w*math.cos(a)*(1-.42*max(0,math.sin(a))**1.3); z=.17*math.sin(a)*(1+.10*max(0,math.sin(a))); ed.append((x,z))
    for q,y in((.55,-.017),(.86,-.013),(1.,0),(.86,.013),(0,.012)): P+=[(x*q,y,z*q) for x,z in ed]
    F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+k_*n+i,1+k_*n+(i+1)%n,1+(k_+1)*n+(i+1)%n,1+(k_+1)*n+i) for k_ in range(4) for i in range(n)]; me=bpy.data.meshes.new('naan'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(c); L=[link(bpy.data.objects.new('naan',me))]
    for x,z,s in((-.045,.06,.020),(.03,.095,.014),(.05,.02,.024),(-.02,-.02,.015),(-.07,-.05,.019),(.02,-.085,.022),(.075,-.05,.013),(-.03,-.125,.014),(.0,.135,.010),(-.085,.01,.011)): L.append(prim('cyl',V((x,-.0175,z)),(s*2,s*1.5,.004),b,(pi/2,0,r.uniform(-1,1)),.001,20))
    o=join(L,'bagnaan'); o.matrix_world=M@Matrix.Scale(k,4); return o
def sheet(name,W,H,dr,M,w,ob):
    import noise as NO; o=NO.sheetobj(NO.page(name,W,H,dr),w,w*H/W); o.name=ob; o.matrix_world=M; return o
def ammobox(M,k=1.,noses=1):
    """a new box of bullets, the shop's price still on it. Its front is -Y, 16 cm wide at k=1, the lid is off and the noses look out"""
    def dr(im,d,f):
        q=(28,28,34); r=(176,22,22); t=lambda x,y,s,z,c=q,wt='ExtraBold':d.text((x,y),s,font=f(z,wt),fill=c,anchor='mm')
        d.rectangle((24,24,1176,776),outline=q,width=20); d.rectangle((24,24,1176,150),fill=r); t(600,90,'BRAND NEW',92,(240,234,216)); t(600,300,'BULLETS',236); t(600,480,'REGULAR',120,q,'Bold'); t(330,650,'50 COUNT',84,q,'Bold')
        d.rounded_rectangle((640,560,1130,740),26,outline=q,width=12,fill=(240,234,216)); t(885,652,'$4.99',150,r)
    c=mat('Napkin',(.90,.89,.86),.9); L=[prim('box',V((0,.045,.0)),(.158,.084,.104),c,bevel=.002)]
    o=join(L,'badgeammo'); o.matrix_world=M@Matrix.Scale(k,4); sheet('permitammo',1200,800,dr,M@Matrix.Scale(k,4)@Tr((0,.001,0)),.16,'badgeammolabel')
    if noses:
        for i in range(5):
            for j in range(3): bullet(.62*k,M=M@Matrix.Scale(k,4)@Tr((-.060+.030*i,.018+.027*j,.030))@Matrix.Scale(1/k,4),shop=1)
    return o
def calendar(M,w=.5):
    """this week, on the wall. Everything that is over is crossed out, and today has a ring round it"""
    def dr(im,d,f):
        q=(28,28,34); r=(176,22,22); d.rectangle((20,20,1180,1480),outline=q,width=18); d.rectangle((20,20,1180,260),fill=q); d.text((600,142),'THIS WEEK',font=f(170,'ExtraBold'),fill=(240,234,216),anchor='mm'); y0=280; h=236
        for i,n in enumerate(('MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY')):
            y=y0+h*i; m=y+h/2
            if i: d.line((60,y,1140,y),fill=q,width=8)
            d.text((600,m),n,font=f(128,'ExtraBold'),fill=q,anchor='mm')
            if i<2: d.line((190,m+58,1010,m-58),fill=q,width=22); d.line((190,m-58,1010,m+58),fill=q,width=22)
        m=y0+h*2.5
        for j in range(3): d.ellipse((92-6*j,m-128+5*j,1108+7*j,m+128-4*j),outline=r,width=17)
    return sheet('permitcal',1200,1500,dr,M,w,'badgecalendar')
def sticker(M,w=.3):
    """what it says on the gun's tag, from the yard sale"""
    def dr(im,d,f):
        r=(176,22,22); q=(28,28,34); d.rectangle((14,14,1186,686),outline=q,width=24); d.text((600,225),'HALF OFF',font=f(225,'ExtraBold'),fill=r,anchor='mm'); d.text((600,490),'SPAGHETTI GUN',font=f(132,'ExtraBold'),fill=q,anchor='mm')
    return sheet('permitsticker',1200,700,dr,M,w,'badgesticker')

def glory(c,front=1,seed=4,cam=(.03,-1.62,1.40)):
    """the Boss goes last, and biggest: a wheel of long noodles that comes out of his middle in every direction and rolls up at the ends, with meatballs in the air. The upper half opens behind his head like a peacock's tail, the lower half comes at the reader. c: his middle, front: which way along Y the reader is"""
    import melt; rg=np.random.default_rng(seed); k=120; u=np.linspace(0,1,k); c=np.array(c,float); G={}; N=150; q0=np.array(cam)
    for i in range(N):
        a=2*pi*(i+rg.uniform(-.35,.35))/N; up_=math.sin(a)>.12; far=rg.uniform(.80,1.20) if up_ else rg.uniform(.50,1.10); s=1 if i%2 else -1; e=np.array((math.cos(a),0,math.sin(a))); q=np.array((-math.sin(a),0,math.cos(a)))
        w=rg.uniform(.03,.10); f=rg.uniform(.8,1.4); P=c+e*(.06+far*u**.9)[:,None]+q*(s*w*np.sin(2*pi*f*u)*u**.5)[:,None]; P[:,1]+=-front*(.16+rg.uniform(0,.22))*np.minimum(1,u*4) if up_ else front*(rg.uniform(.05,.62)*np.sin(pi*u*.8)+.05*(1-u))
        t=np.clip((u-.78)/.22,0,1); R=rg.uniform(.035,.07); ang=t*2*pi*1.35; j=int(.78*k); d=P[j]-P[j-1]; d/=np.linalg.norm(d); n=np.cross(d,(0,1,0)); n/=np.linalg.norm(n)+1e-9      # the end rolls up into a snail
        for m in range(j+1,k): rr=R*(1-.6*t[m]); P[m]=P[j]+d*rr*math.sin(ang[m])+n*s*(R-rr*math.cos(ang[m]))
        if not up_:
            l=(c[1]-q0[1])/(P[:,1]-q0[1]); X=q0[0]+(P[:,0]-q0[0])*l; Z=q0[2]+(P[:,2]-q0[2])*l
            if ((np.abs(X)<.30)&(Z>c[2]+.22)).any(): continue      # his face stays clear
        G.setdefault(int(rg.integers(0,3)),[]).append(P)
    for g,A in G.items(): melt.tubes(A,(.0085,.0115,.015)[g])
    for i in range(15):
        a=math.radians(200+140*i/10+rg.uniform(-6,6)) if i<11 else math.radians((32,148,14,166)[i-11]); r=rg.uniform(.45,.85); melt.meatball((c[0]+r*math.cos(a),c[1]+front*rg.uniform(.10,.45),c[2]+r*math.sin(a)),rg.uniform(.040,.070),i+2)
