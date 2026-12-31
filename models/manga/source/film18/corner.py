"""corner.py : the corner store of HOUSE ARREST, and his car. Metres, Z up.
outside() the front in the street, inside() the shop: shelves with gaps along y=SY as in chapter 17's shop.py, the counter with its till at the right. deb() is Deb, the cashier of Gummy Money, in the newer body system.
milk(), notes(), till(), bag() what is bought and paid with. ride() his car from outside, seats() the inside of it seen through the windscreen, gunseat() the passenger seat through the side window."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,shop as SH,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; CX,CY=1.35,.25; CT=.97      # the counter: its middle, its top
def deb():
    """Deb: a ponytail, a pale shirt, a name tag, and a grey apron so that red stays his"""
    import uniform as U,house as HO,folk as FO,setpieces as SP
    h=U.man('asian',.55,'average','skin_young_asian_female.jpg','hair_ponytail01','outfit_female_casualsuit01',(.62,.56,.47),brow='eyebrows_eyebrow006',base={'eye-left-closure':.12,'eye-right-closure':.12},fem=True); HO.apron(h,'PkG')
    z=h.rig.data.bones['Spine2'].head_local.z+.10; G=h.garments['outfit_female_casualsuit01'][0]; q=G[(abs(G[:,2]-z)<.03)&(abs(G[:,0]-.07)<.03)]; y=float(q[:,1].min()) if len(q) else -.12
    b=cube((.075,y-.034,z),(.085,.006,.034),'PkPaper','debtag',bevel=.002); t=words('DEB',(.075,y-.038,z),.028,'PkInk'); h.rigid('Spine2',[b],'debtag'); t.hide_render=True; return h
# ------------------------------------------------------------------ the front
def outside(car=1):
    T.street((0,0),lid=0,hole_=0,signs=(),dash=1,houses=0); Y=T.FACE; cube((0,Y+2.2,2.0),(8.6,4,4.0),'TnWall','wall',bevel=0); cube((0,Y+.1,4.06),(8.9,.5,.26),'TnTrim','cap',bevel=.02)
    for x,w,h in((-9.6,9.6,9.2),(10.2,10.6,10.4)): T.house(x-w/2,x+w/2,h,1,'nb%d'%int(x),int(abs(x)),None)
    cube((0,Y-.12,3.36),(7.6,.20,.92),'PkK','board',bevel=.03); s='CORNER STORE'; x=-3.05
    for i,c in enumerate(s):
        if c!=' ':
            w=words(c,(x,Y-.24,3.36),.70,'LtW')
            if i==5: w.location=(x-.02,Y-.26,2.96); w.rotation_euler=(pi/2,math.radians(38),0)      # the R hangs by one screw
        x+=.555
    cube((-2.35,Y-.05,1.62),(2.9,.14,1.9),'TnGlass','glass',bevel=0); [cube((-2.35+q,Y-.13,1.62),(.10,.10,2.0),'TnTrim','mull',bevel=0) for q in(-1.5,0,1.5)]; [cube((-2.35,Y-.13,z),(3.1,.10,.10),'TnTrim','mull',bevel=0) for z in(.62,2.62)]
    for z,a in((1.15,7),(1.75,-9),(2.2,5)): cube((-3.1,Y-.22,z),(1.7,.05,.24),'PkW','plank',rot=(0,math.radians(a),0),bevel=.01)
    r=random.Random(2); c=(-1.55,Y-.135,1.55); rods([(c,(c[0]+.55*math.cos(a)*r.uniform(.6,1),c[1],c[2]+.55*math.sin(a)*r.uniform(.6,1)),.010) for a in np.linspace(0,2*pi,9)[:-1]],'PkK','crack',6)
    cube((.75,Y-.02,1.25),(1.15,.12,2.5),'TnTrim','doorf',bevel=0); cube((.75,Y-.08,1.22),(.95,.08,2.3),'TnWin','door',bevel=0); cube((.80,Y-.15,1.60),(.52,.02,.26),'PkPaper','open',rot=(0,math.radians(9),0),bevel=0); words('OPEN',(.80,Y-.17,1.60),.17,'PkInkR',(90,-9,0))
    cube((2.75,Y-.05,1.5),(2.0,.10,1.5),'PkPaper','poster',bevel=0); words('MILK. EGGS.',(2.75,Y-.12,1.80),.26,'PkInk'); words('OTHER.',(2.75,Y-.12,1.32),.34,'PkInkR')
    k=13
    for i in range(k):
        a,b=-3.9+i*7.8/k,-3.9+(i+1)*7.8/k; d=0 if i not in(4,9) else .22; base.mesh('awn',[(a,Y,2.86),(b,Y,2.86),(b,Y-.9,2.56-d),(a,Y-.9,2.56),(a,Y-.9,2.40),(b,Y-.9,2.40-d)],[(0,1,2,3),(3,2,5,4)],m('LtRed' if i%2 else 'PkPaper'),False)
    import house as HO; HO.can((4.75,Y-.55),0,0,0); HO.can((5.35,Y-.75),82,60,0); cube((4.3,Y-.7,.24),(.42,.38,.40),'PkW','crate',bevel=.02)
    if car: ride(Tr((3.4,1.15,0))@Rz(90))
def ride(M):
    """his car, from outside"""
    c=LO.car((0,0),0,0); c.matrix_world=M; return c
# ------------------------------------------------------------------ the shop
GAPS=tuple((x,x+w,r) for r,L in enumerate((((-5,1.),(-2.6,1.4),(.6,1.2),(3.4,1.5)),((-4.4,1.6),(-1.2,.8),(1.7,1.8)),((-5.4,1.2),(-2.7,2.),(-.35,.9),(1.6,2.2)),((-4,1.8),(-1.,1.2),(2.4,1.5)))) for x,w in L)
def inside(gaps=(),counter=1,open_=0,back=1):
    SH.floor(); SH.shelves(-6,6,9,gaps=(*GAPS,*gaps),y=2.1 if back else SH.SY)
    if back:
        r=random.Random(1); rods([((-1.9,1.99,2.9),(-1.9,1.99,2.45),.01),((1.6,1.99,2.9),(1.6,1.99,2.6),.01)],'PkS','wire'); cube((-.15,1.98,2.55),(3.6,.05,.40),'PkPaper','aisle',rot=(0,math.radians(-3),0),bevel=.01); words('NO REFUNDS',(-.15,1.945,2.55),.27,'PkInk',(90,3,0))
    if counter:
        cube((CX,CY,CT/2),(.80,2.2,CT-.05),'ShL','counter',bevel=.02); cube((CX,CY,CT-.02),(.90,2.3,.05),'ShK','ctop',bevel=.01); till(Tr((CX+.10,CY+.42,CT)),open_); SH.can((CX-.18,CY+.95,CT),'ShG',1.); 
def till(M,open_=0):
    """an old till with keys, a bell and a drawer. Its keys face +X, its flag both ways"""
    g=root('till',M@Rz(90)); cube((0,0,.10),(.46,.44,.20),'ShG','tl_b',g,bevel=.02); cube((0,.09,.30),(.42,.24,.24),'ShG','tl_t',g,bevel=.04); cube((0,.09,.49),(.30,.05,.16),'PkPaper','tl_f',g,bevel=.01)
    for s,r_ in((-1,(90,0,0)),(1,(90,0,180))): words('SALE',(0,.09+s*.028,.49),.095,'PkInkR',r_,g)
    [ball((-.14+.07*i,-.10-.05*j,.215+.02*(1-j)),(.045,.045,.03),'PkPaper','tl_k',g,12) for i in range(5) for j in range(2)]
    d=.30*open_; cube((0,-.20-d/2,.055),(.42,.10+d,.09),'PkPaper' if open_ else 'PkS','tl_d',g,bevel=.005)
    if open_: [cube((-.14+.094*i,-.24-d/2,.104),(.075,d*.7,.012),'PkW','tl_n',g,bevel=0) for i in range(4)]
    return g
def milk(at,k=1.):
    g=root('milk',Tr(at)@Matrix.Scale(k,4)); cube((0,0,.11),(.13,.13,.22),'ShW','milk_b',g,bevel=.004); base.mesh('milk_r',[(-.065,-.065,.22),(.065,-.065,.22),(.065,.065,.22),(-.065,.065,.22),(-.065,0,.285),(.065,0,.285)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],m('ShW'),False,g); cube((0,0,.30),(.13,.012,.035),'ShW','milk_t',g,bevel=0); cube((0,-.066,.055),(.128,.003,.05),'LtRed','milk_s',g,bevel=0); words('MILK',(0,-.069,.145),.052,'PkInk',parent=g,depth=.0004); return g
def note(M,w=.30):
    g=root('note',M); h=w*.43; cube((0,0,0),(w,.002,h),'PkPaper','note_p',g,bevel=0); L=[]
    for q in(.94,.84): L+=[((a*w/2*q,-.002,b*h/2*(q-.04)),(c*w/2*q,-.002,d*h/2*(q-.04)),.0016) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
    rods(L,'PkInk','note_l',5,g); ball((0,-.002,0),(h*.62,.002,h*.72),'PkS','note_o',g); words('20',(0,-.004,0),h*.42,'PkInk',parent=g,depth=.0003); [words('20',(a*w*.37,-.003,b*h*.24),h*.24,'PkInk',parent=g,depth=.0003) for a,b in((-1,1),(1,-1))]; return g
def bag(M,k=1.):
    """a brown bag with the three things from the list"""
    g=root('gbag',M@Matrix.Scale(k,4)); cube((0,0,.17),(.30,.20,.34),'PkW','gbag_b',g,bevel=.006); a=milk((0,0,0),.95); a.parent=g; a.matrix_local=Tr((-.07,.0,.17)); b=SH.ketchup((0,0,0),.75); b.parent=g; b.matrix_local=Tr((.08,-.01,.15)); return g
# ------------------------------------------------------------------ his car from inside
def seats(front=1):
    """seen from the bonnet: a wheel, the frame of the windscreen, two seats, the town behind"""
    T.sheet(-60,-60,60,60,-.6,'TnRoad','ground'); [T.house(x,x+5.4,h,i%2,'cs%d'%i,i) for i,(x,h) in enumerate(((-17,9.),(-11.4,11.),(-5.8,8.8),(-.2,12.),(5.4,9.4),(11.,10.)))]
    for sx in(-.40,.40): cube((sx,.30,.62),(.52,.16,.72),'PkG','seat',bevel=.06); cube((sx,.27,1.08),(.28,.12,.20),'PkG','headr',bevel=.05); cube((sx,.02,.24),(.52,.56,.18),'PkG','seat',bevel=.05)
    cube((0,-.92,.60),(1.72,.36,.20),'PkK','dash',bevel=.06); rods([((-.86,-1.02,.66),(-.70,-.45,1.42),.045),((.86,-1.02,.66),(.70,-.45,1.42),.045),((-.70,-.45,1.42),(.70,-.45,1.42),.055),((-.70,-.45,1.42),(-.72,.55,1.42),.04),((.70,-.45,1.42),(.72,.55,1.42),.04),((-.72,.55,1.42),(-.80,.95,.75),.05),((.72,.55,1.42),(.80,.95,.75),.05)],'LtCar0','frame',12); cube((0,-.47,1.33),(.26,.03,.08),'PkK','mirrorc',bevel=.01)
    for sx in(-1,1): cube((sx*.86,.05,.45),(.08,1.9,.44),'LtCar0','cdoor',bevel=.03)
    P=[(.40+.19*math.cos(a),-.60+.07*math.sin(a),.78+.18*math.sin(a)) for a in np.linspace(0,2*pi,40)]; base.tube(P,.016,m('PkK'),10).name='wheel'; rods([((.21,-.60,.78),(.59,-.60,.78),.014)],'PkK','wheel',8)
def gunseat(gun=1):
    """the car's side with its window down, and what lies on the seat. We look towards +Y"""
    T.sheet(-60,-60,60,60,0,'TnRoad','ground'); X=1.05
    cube((0,.0,.48),(4.4,.10,.60),'LtCar0','side',bevel=.03); rods([((-X,0,.78),(-X+.36,.0,1.44),.05),((X,0,.78),(X-.05,.0,1.44),.05),((-X+.36,0,1.44),(X-.05,0,1.44),.05)],'LtCar0','wframe',12); cube((X-.28,-.07,.62),(.20,.04,.05),'PkS','chandle',bevel=.01)
    cube((.10,.42,.66),(1.05,.62,.18),'PkG','seat',bevel=.06); cube((.64,.42,1.05),(.18,.60,.80),'PkG','seat',rot=(0,math.radians(12),0),bevel=.06); cube((0,1.35,.80),(2.6,.06,.9),'LtCarW','far',bevel=0); rods([((-X+.3,1.32,1.2),(-X+.5,1.32,1.5),.04)],'LtCar0','wframe',8)
    if gun:
        import shrimp as S; g=S.revolver(); g.name='seatgun'; g.matrix_world=Tr((.05,.30,.80))@Rz(-62)@Ry(80)@Matrix.Scale(1.7,4); return g
