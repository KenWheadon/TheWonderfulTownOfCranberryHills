"""mother27.py : his mom, himself at seven, her kitchen, and the shadow in the photograph, for MOTHER SAUCE. Metres, Z up, people face -Y, we look towards +Y.
MAKE the two new people, kitchen(), supper27() the table, tide() the house at 22 Tide Street, shadow() somebody who holds a camera, pad() his notepad."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,lot as LO,base,house as HO,family24 as FY,sale25 as SL,open26 as O6
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S_=lambda k:Matrix.Scale(k,4)
# ------------------------------------------------------------------ people
KID7={'macrodetails/caucasian-male-child':1.,'macrodetails/universal-male-child-averagemuscle-averageweight':1.,'macrodetails/proportions/male-child-averagemuscle-averageweight-idealproportions':.5}
def dye(h,mt):
    """one plain tone, so that ink can tell his mom from her apron and the boy from the grown-ups"""
    for n,o in h.parts.items():
        if n.startswith('outfit'): o.data.materials.clear(); o.data.materials.append(m(mt))
def ma():
    """a red shrimp like him, with a grey bun, round glasses and an apron with dots"""
    import pasta as PA,shrimp_fp as S
    h=S.shrimp(hat=False,lady=True,dress=[('outfit_female_elegantsuit01',PA.cloth((.42,.42,.44),normal=.8),None),('shoes_shoes04',None,None)])
    c=h.crown; n=set(bpy.data.objects)
    ball(tuple(c+V((0,.035,-.012))),(.150,.150,.085),'PkS','bun'); ball(tuple(c+V((0,.045,.055))),(.095,.095,.085),'PkS','bun'); rods([(tuple(c+V((-.085,.045,.075))),tuple(c+V((.085,.045,.040))),.0055)],'PkK','bun',6)
    O=[o for o in bpy.data.objects if o not in n]; bpy.context.view_layer.update(); h.rigid('Head',O,'bun')
    HO.apron(h,'PkPaper'); dye(h,'PkK'); return h
def boy():
    """he is seven, and the hat is not"""
    import pasta as PA,shrimp_fp as S
    h=S.shrimp(hat=False,shape=KID7,dress=[('outfit_male_casualsuit03',PA.cloth((.60,.60,.58),normal=.7),None),('shoes_shoes01',PA.Q.cloth((.035,.016,.008),rough=.25),None)],neck=True,plain=True,drop=.07)
    c=h.crown; o=HO.fedora(tuple(c+V((0,-.005,-.045))),(-6,0,0),1.42); bpy.context.view_layer.update(); h.rigid('Head',[o],'bighat'); dye(h,'PkS'); return h
MAKE=dict(ma=ma,boy=boy)
# ------------------------------------------------------------------ her house
KY=2.1
def kitchen(stove=1,win=1,x0=-4,x1=4):
    """white tiles, and a pot that is always on"""
    LO.flat(-9,-9,9,KY,0,'PkPaper','kfl'); P=[];F=[]
    for i in range(-16,17):
        for j in range(-16,6):
            if (i+j)%2: k=len(P); a,b=.42*i,.42*j; P+=[(a,b,.004),(a+.42,b,.004),(a+.42,min(KY,b+.42),.004),(a,min(KY,b+.42),.004)]; F.append((k,k+1,k+2,k+3))
    base.mesh('ktile',P,F,m('PkS'),False); cube((0,KY+.05,3),(18,.1,6),'HsTrim','kwl',bevel=0)
    rods([((x0-5,KY-.005,z),(x1+5,KY-.005,z),.004) for z in(1.0,1.18,1.36,1.54)]+[((.18*i,KY-.005,.95),(.18*i,KY-.005,1.54),.004) for i in range(-40,41)],'PkG','ktl',4)
    for a,b in(((x0,-1.95),(-.95,x1)) if stove else ((x0,x1),)):
        cube(((a+b)/2,KY-.28,.44),(b-a,.56,.86),'PkS','kun',bevel=0); cube(((a+b)/2,KY-.29,.90),(b-a+.02,.62,.05),'PkPaper','kun',bevel=0); n=int((b-a)/.55)
        for i in range(n): x=a+(i+.5)*(b-a)/n; cube((x,KY-.575,.45),((b-a)/n-.06,.02,.72),'PkPaper','kud',bevel=.005); ball((x+.16,KY-.60,.70),.04,'PkK','kuk')
    if stove: stove27()
    if win: O6.window(1.35,KY,1.95,1.15,.95); [O6.band([(1.35+s*(.60-.20*t**2),KY-.12,2.46-.95*t) for t in np.linspace(0,1,8)],.20,'PkR','cur') for s in(-1,1)]
def stove27(x=-1.45):
    cube((x,KY-.32,.45),(.94,.62,.90),'PkK','stv',bevel=.01); cube((x,KY-.645,.42),(.66,.02,.42),'PkG','stv',bevel=.005); rods([((x-.32,KY-.68,.70),(x+.32,KY-.68,.70),.014)],'PkPaper','stv',8); [ball((x-.33+.165*i,KY-.65,.81),(.06,.04,.06),'PkPaper','stv') for i in range(5)]
    pot((x,KY-.34,.90))
def pot(at,k=1.,steam=1):
    x,y,z=at; base.lathe([(0,0),(.24*k,0),(.25*k,.02*k),(.25*k,.33*k),(.265*k,.34*k),(.24*k,.34*k),(.235*k,.28*k),(0,.28*k)],m('PkS'),48,'pot').location=at; [cube((x+s*.285*k,y,z+.24*k),(.07*k,.10*k,.03*k),'PkK','poth',bevel=.005) for s in(-1,1)]; PK.pile((x,y,z+.27*k),.20*k,.10*k,160,.010*k,3,4,z+.27*k)
    if steam:
        for i in(-1,0,1): rods([((x+.10*i*k+.03*k*math.sin(6*t),y-.02,z+(.46+.5*t)*k),(x+.10*i*k+.03*k*math.sin(6*(t+.06)),y-.02,z+(.46+.5*(t+.06))*k),.008*k) for t in np.arange(0,1,.06)],'PkG','stm',5)
T_=(0,-.02); TH=.74
def table27(w=1.7,d=.78): FY.table(T_,TH,w,d,'PkWood'); cube((T_[0],T_[1],TH+.002),(w-.3,d+.02,.008),'PkPaper','tcl',bevel=0)
def dish(at,big=1.,food=1,n=260): HO.plate((at[0],at[1],TH+.008),0,1.35*big); food and PK.pile((at[0],at[1],TH+.03),.17*big,.20*big,n,.010,4,3,TH+.03)
def tide(x=0,Y=5.2,ajar=0):
    """22 Tide Street: a narrow house with the sea behind it"""
    SL.grass(); cube((0,40,1.0),(140,.1,1.1),'PkG','sea',bevel=0); SL.home(x,Y,w=5.4,h=3.3,mt='HsTrim',roof='PkK',rise=2.7,boards=0,door=0,ajar=ajar,win=(-.32,.32),dmt='PkR',path=1); HO.picket(x-7,x+7,Y-3.0,gap=(x-.8,x+.8)) if Y>4 else None
    cube((x+.92,Y-.07,1.62),(.34,.03,.24),'PkPaper','num',bevel=0); words('22',(x+.92,Y-.095,1.545),.19)
    for i in(-2.1,2.1): [ball((x+i+.22*j,Y-.25,.16+.05*(j%2)),(.24,.22,.34),'HsLeaf','bsh') for j in range(-2,3)]
def mat(at): cube((at[0],at[1],.012),(1.0,.52,.022),'PkS','dmat',bevel=0); words('WIPE',(at[0],at[1]-.08,.026),.20,rot=(0,0,0))
# ------------------------------------------------------------------ whoever held the camera
def shadow(at=(0,0),k=1.,yaw=0):
    """a long shadow on the grass, its feet towards us: a coat, a hat, two feelers, and both hands at a camera"""
    M=Tr((*at,.012))@Rz(yaw)@S_(k); H=[(-.20,-.9),(-.05,-.9),(-.04,.0),(.04,.0),(.05,-.9),(.20,-.9),(.30,.15),(.24,.80),(.30,1.10),(.52,1.22),(.50,1.36),(.24,1.52),(.20,1.60),(.17,1.72),(.40,1.74),(.40,1.80),(.20,1.82),(.16,2.06),(-.16,2.06),(-.20,1.82),(-.40,1.80),(-.40,1.74),(-.17,1.72),(-.20,1.60),(-.24,1.52),(-.50,1.36),(-.52,1.22),(-.30,1.10),(-.24,.80),(-.30,.15)]
    base.mesh('shd',[tuple(M@V((x,y,0))) for x,y in H],[tuple(range(len(H)))],m('PkK'),False)
    for s in(-1,1): P=[(s*(.14+.75*t),1.70+.62*math.sin(2.4*t),.0) for t in np.linspace(0,1,22)]; rods([(tuple(M@V(a)),tuple(M@V(b)),.016*k) for a,b in zip(P,P[1:])],'PkK','shd',6)
def feeler(P,r=.012): rods([(a,b,r) for a,b in zip(P,P[1:])],'PkR','flr',8)
def pad(M,lines=('NONE OF YOURS',),z=.13):
    g=root('pad',M); cube((0,0,0),(1.,.03,1.35),'PkPaper','pad',g,bevel=.006); rods([((-.42,-.02,.42-.16*i),(.42,-.02,.42-.16*i),.003) for i in range(7)],'PkG','pad',4,g); cube((0,-.005,.64),(1.02,.05,.10),'PkK','pad',g,bevel=0); rods([((-.42+.07*i,-.03,.60),(-.42+.07*i,-.03,.74),.010) for i in range(13)],'PkPaper','pad',6,g); [words(t,(0,-.022,.30-.16*i),z,parent=g) for i,t in enumerate(lines)]; return g
