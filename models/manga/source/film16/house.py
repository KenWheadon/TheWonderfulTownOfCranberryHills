"""house.py : the home of Shrimp Detective and Salandra, for ink. Metres, Z up, people face -Y, we look towards +Y. Plain shapes and plain colours, see the BOOK=='16' lines in ../film/ink.py.
living() the living and dining room of Angel Hair by day: striped paper, dark wainscot, front door in the back wall, rug, cabinet, round table. kitchen() a stove we look across, a counter, an open window. yard() what lies behind that window. drive() the front path.
Things: rug(), vase(), vacuum(), stand() with his hat and his good coat, cans(), ball_(), roast(), pan(), plate(), fork(), duster(), broom(), ketchup(), tie(). apron(h) dresses a person. kid() is Mr. Finley's son, made by avatars/bake_kid.py."""
import bpy,math,random,os,json,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; AV=os.path.expanduser('~/w/av16/')
PK.COL.update(HsPapA=(.80,.80,.80),HsPapB=(.60,.60,.60),HsWood=(.10,.09,.08),HsFloor=(.55,.55,.55),HsTrim=(.85,.85,.85),HsCeil=(.80,.80,.80),HsDoor=(.12,.11,.10),HsCloth=(.86,.86,.86),HsRugA=(.20,.20,.20),HsRugB=(.80,.80,.80),HsRugC=(.45,.45,.45),HsCab=(.25,.25,.25),HsGrass=(.5,.5,.5),HsPath=(.8,.8,.8),HsSide=(.80,.80,.80),HsLeaf=(.3,.3,.3),HsSteel=(.7,.7,.7),HsVase=(.86,.86,.86),HsMeat=(.35,.25,.20),HsChar=(.01,.01,.01),HsChina=(.88,.88,.88),PkTear=(.85,.90,.95))
X0,X1,Y0,Y1,CH=-3.7,3.5,-3.6,2.2,2.75
DX=(.10,1.02); DH=2.10                 # the front door
RUG=(-1.25,.10); RW,RD=2.7,1.9         # the rug
CAB=(-1.55,1.93); CZ=.96               # the cabinet; its top
VASE=(-1.20,1.88,CZ); STAND=(1.62,1.66); TAB=(1.95,-.55); TZ=.76
def quad(P,mt,name): return base.mesh(name,[tuple(p) for p in P],[(0,1,2,3)],m(mt),False)
def flat(x0,y0,x1,y1,z,mt,name): return quad([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],mt,name)
def stripes(a,b,z0,z1,name,skip=None,w=.17):
    """striped paper on an upright wall from a to b (x,y); skip: (from, to, height) along the wall that stays open"""
    a,b=V((*a,0)),V((*b,0)); L=(b-a).length; d=(b-a)/L; Q={0:([],[]),1:([],[])}; n=int(L/w)+1
    cuts=sorted(set([i*w for i in range(n)]+[L]+([skip[0],skip[1]] if skip else [])))
    for u,v in zip(cuts,cuts[1:]):
        k=int((u+v)/2/w)%2; lo=skip[2] if skip and skip[0]<(u+v)/2<skip[1] else z0; P,F=Q[k]; i=len(P); p,q=a+d*u,a+d*v; P+=[(p.x,p.y,lo),(q.x,q.y,lo),(q.x,q.y,z1),(p.x,p.y,z1)]; F.append((i,i+1,i+2,i+3))
    for k,(P,F) in Q.items(): base.mesh(name+'ab'[k],P,F,m('HsPapA' if k else 'HsPapB'),False)
def shellroom(sides='blr',ceil=1,door=0.,outside=1):
    flat(X0,Y0,X1,Y1,0,'HsFloor','floor')
    for i in range(1,12): flat(X0,Y0+.5*i,X1,Y0+.5*i+.012,.001,'HsWood','plank')
    if ceil: flat(X0,Y0,X1,Y1,CH,'HsCeil','ceil')
    if 'b' in sides:
        stripes((X0,Y1),(X1,Y1),.9,CH,'pap',(DX[0]-X0,DX[1]-X0,DH))
        for a,b in((X0,DX[0]-.08),(DX[1]+.08,X1)): cube(((a+b)/2,Y1-.01,.42),(b-a,.03,.84),'HsWood','wain',bevel=0); cube(((a+b)/2,Y1-.03,.88),(b-a,.06,.07),'HsTrim','rail',bevel=0); cube(((a+b)/2,Y1-.03,.07),(b-a,.05,.14),'HsTrim','skirtb',bevel=0)
        for x in(DX[0]-.04,DX[1]+.04): cube((x,Y1-.02,DH/2+.03),(.09,.10,DH+.06),'HsTrim','frame',bevel=0)
        cube(((DX[0]+DX[1])/2,Y1-.02,DH+.05),(DX[1]-DX[0]+.18,.10,.10),'HsTrim','frame',bevel=0)
        w=DX[1]-DX[0]; g=root('door',Tr((DX[1],Y1+.02,0))@Rz(door)); cube((-w/2,0,DH/2),(w,.045,DH),'HsDoor','leaf',g,bevel=.0)
        for z,h in((.55,.72),(1.45,.86)): cube((-w/2,-.026,z),(w*.68,.012,h),'HsWood','panel',g,bevel=.008)
        ball((-w+.08,-.06,1.0),.07,'HsSteel','knob',g)
    for s,x in(('l',X0),('r',X1)):
        if s not in sides: continue
        stripes((x,Y0),(x,Y1),.9,CH,'pap'+s); k=1 if s=='l' else -1; cube((x+k*.01,(Y0+Y1)/2,.42),(.03,Y1-Y0,.84),'HsWood','wain',bevel=0); cube((x+k*.03,(Y0+Y1)/2,.88),(.06,Y1-Y0,.07),'HsTrim','rail',bevel=0)
def clock(x=-.36,z=2.02,h=5,mi=0):
    o=ball((x,Y1-.03,z),(.44,.06,.44),'HsWood','clockb'); ball((x,Y1-.055,z),(.38,.04,.38),'HsTrim','clockf')
    for a,l,r in((h*30+mi*.5,.10,.011),(mi*6,.145,.008)): a=math.radians(a); rods([((x,Y1-.085,z),(x+l*math.sin(a),Y1-.085,z+l*math.cos(a)),r)],'PkK','hand',6)
def picture(x,z,w,h,kind=0):
    cube((x,Y1-.03,z),(w,.04,h),'HsWood','picb',bevel=.01); cube((x,Y1-.05,z),(w-.09,.03,h-.09),'HsTrim','picf',bevel=0)
    if kind==0: ball((x,Y1-.07,z-.02),(w*.42,.01,h*.42),'HsRugC','pici'); rods([((x-w*.36,Y1-.07,z-h*.24),(x+w*.36,Y1-.07,z-h*.24),.006)],'PkK','pici',6)
def cabinet():
    x,y=CAB; cube((x,y,CZ/2+.03),(1.5,.46,CZ-.10),'HsCab','cab',bevel=.01); cube((x,y-.02,CZ-.02),(1.6,.52,.04),'HsWood','cabt',bevel=.008)
    for s in(-1,1): cube((x+s*.37,y-.235,CZ/2+.02),(.64,.02,.66),'HsRugC','cabd',bevel=.01); ball((x+s*.09,y-.26,CZ/2+.05),.04,'HsTrim','cabk')
def rug(bump=0.,at=RUG,seed=1,ends=0,flip=0.,bx=0.):
    """bump: how high the thing under it is. flip: how far its left end is rolled up. ends: noodles that look out from under the edge"""
    nx,ny=54,38; r=random.Random(seed); W,D=RW,RD; ph=[r.uniform(0,6) for _ in range(6)]; P=[]
    for i in range(ny+1):
        for j in range(nx+1):
            u=j/nx*2-1; v=i/ny*2-1; x,y=u*W/2,v*D/2; q=math.hypot((x-bx)/(W*.40),y/(D*.43)); z=.012+(bump*max(0,1-q**2.0)**.75*(1+.10*math.sin(x*7+ph[0])*math.sin(y*8+ph[1])+.06*math.sin(x*13+ph[2])) if bump else 0)
            if flip:
                e=-W/2+flip
                if x<e: s=e-x; R=.13; a=min(s/R,pi); x=e-R*math.sin(a)+max(0,s-pi*R); z+=R*(1-math.cos(a))
            P.append((at[0]+x,at[1]+y,z))
    F=[];M_=[]
    for i in range(ny):
        for j in range(nx):
            F.append((i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j)); e=min(i,j,ny-1-i,nx-1-j); M_.append(0 if e<2 else 1 if e<4 else 0 if e<5 else (2 if ((i-5)//4+(j-5)//4)%2 else 1))
    o=base.mesh('rug',P,F,m('HsRugA'),False); [o.data.materials.append(m(k)) for k in('HsRugB','HsRugC')]; o.data.polygons.foreach_set('material_index',M_); o.data.polygons.foreach_set('use_smooth',[True]*len(F)); o.modifiers.new('t','SOLIDIFY').thickness=.014
    L=[]
    for i in range(0,ny+1):
        for s in((-1,1) if not flip else (1,)): x=at[0]+s*W/2; y=at[1]+(i/ny*2-1)*D/2; L.append(((x,y,.012),(x+s*.09,y+r.uniform(-.015,.015),.006),.006))
    rods(L,'HsRugB','fringe',5)
    if ends:
        import melt; A=[]
        for i in range(ends):
            a=r.uniform(pi*1.08,pi*1.92); x=at[0]+W/2*.86*math.cos(a)*1.0; y=at[1]-D/2+.05; l=r.uniform(.10,.30); w=r.uniform(4,9); A.append([(x+.05*math.sin(w*t+i)*t,y-l*t,.020+.012*(i%2)) for t in np.linspace(0,1,24)])
        melt.tubes([np.array(a) for a in A],.0125)
    return o
def vase(M=None,k=1.,flowers=1):
    """Salandra's mother's vase. Returns its parts"""
    M=(M if M is not None else Tr(VASE))@Matrix.Scale(k,4); n=set(bpy.data.objects); o=base.lathe([(0,0),(.055,0),(.062,.012),(.095,.09),(.105,.16),(.085,.23),(.045,.285),(.040,.32),(.060,.35),(.050,.35),(.032,.32),(.03,.28)],m('HsVase'),40,'vase')
    for z,r in((.115,.1005),(.205,.0965)): base.lathe([(r,z-.012),(r+.003,z),(r,z+.012)],m('PkR'),40,'vaseband',None,False)
    if flowers:
        for i,(a,l,t) in enumerate(((0,.30,.14),(2.2,.25,.42),(4.1,.24,.40),(5.4,.33,.30))):
            d=V((math.cos(a)*math.sin(t),math.sin(a)*math.sin(t),math.cos(t))); b=V((0,0,.33)); e=b+d*l; rods([(b,e,.006)],'HsLeaf','stem',6); u=d.orthogonal().normalized(); v=d.cross(u); ball(e,.055,'HsCab','bloom')
            for j in range(7): q=2*pi*j/7; ball(e+(u*math.cos(q)+v*math.sin(q))*.052,.056,'HsTrim','petal',seg=14)
    N=[o for o in bpy.data.objects if o not in n]; bpy.context.view_layer.update()
    for o in N: o.matrix_world=M@o.matrix_world
    bpy.context.view_layer.update(); return N
def flowers_on(at,k=1.):
    """what is left of the bunch, on a heap"""
    for i,(x,y,a) in enumerate(((-.09,-.04,2.6),(.07,-.06,.5),(.0,.05,1.4))):
        e=V(at)+V((x,y,.03))*k
        for j in range(7): q=2*pi*j/7+i; ball(e+V((math.cos(q)*.052,math.sin(q)*.030,math.cos(q)*.0+.02+.03*math.sin(q)))*k,.056*k,'HsTrim','petal',seg=14)
        ball(e+V((0,-.02,.03))*k,.05*k,'HsCab','bloom')
def vacuum(M,k=1.,hose=None):
    """a vacuum cleaner on wheels, its front to -Y: two dials and a slot, which look like a face. hose: the points it runs through"""
    n=set(bpy.data.objects); g=root('vac',M@Matrix.Scale(k,4)); PK.shell([(.17,.27,.07,0),(.20,.30,.13,0),(.20,.30,.24,0),(.17,.26,.33,.01),(.09,.17,.37,.02)],'HsSteel','vacb',g,e=3.,thick=.0); base.lathe([(0,.372),(.10,.366)],m('HsSteel'),30,'vact',g,False).location=(0,.02,0)
    cube((0,0,.185),(.415,.62,.035),'PkR','vacs',g,bevel=.01)
    for s in(-1,1): ball((s*.20,.13,.10),(.07,.24,.24),'PkK','vacw',g); ball((s*.085,-.275,.265),(.125,.07,.125),'HsTrim','vace',g); ball((s*.085,-.305,.262),(.050,.04,.050),'PkK','vacp',g)
    rods([((0,-.05,.37),(0,-.02,.46),.013),((0,-.02,.46),(0,.16,.46),.013),((0,.16,.46),(0,.17,.35),.013)],'PkK','vach',8,g); ball((0,-.31,.13),(.09,.06,.09),'PkK','vacm',g)
    bpy.context.view_layer.update()
    if hose:
        P=[g.matrix_world@V((0,-.33,.13))]+[V(p) for p in hose]; from shrimp import spline; Q=spline([tuple(p) for p in P],70); base.tube([tuple(q) for q in Q],[.026+.004*(i%2) for i in range(70)],m('PkG'),12,'vachose')
    return [o for o in bpy.data.objects if o not in n and o.type!='EMPTY']
def wand(a,b): rods([(a,b,.018)],'HsSteel','wand',10); d=(V(b)-V(a)).normalized(); cube(V(b)+V((0,0,.0)),(.34,.12,.06),'PkK','wandf',bevel=.015)
def stand(at=STAND,yaw=0,s=None,coat=1,hat=1,look=0):
    """a coat stand with his fedora and his good coat on it: from the front it looks like him. The coat is his own, with nobody in it"""
    n=set(bpy.data.objects); M=Tr((*at,0))@Rz(yaw); g=root('stand',M); rods([((0,.02,0),(0,.02,1.72),.026)]+[((0,.02,.16),(.27*math.cos(a),.02+.27*math.sin(a),.02),.018) for a in(.5,2.6,4.7)]+[((0,.02,1.62),(sx*.16,.02,1.74),.013) for sx in(-1,1)],'HsWood','standp',10,g); O=[]
    if coat:
        import shrimp as S,actor as X,bmesh
        h=S.shrimp(); a=X.Actor(h,'77_02',at=at,yaw=yaw,t0=2.4,time=0.,plant=True,look=lambda t:(M@V((0,-4,1.6)),1.)); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.d=dict(yaw=yaw,at=at); a.bake([1]); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); zc=h.ground
        for k,o in list(h.parts.items()):
            keep=k.startswith(('outfit','skirt','belt','buckle','collar','epaulette')) or (hat and k=='fedora')
            if keep:
                me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); me.transform(o.matrix_world)
                if k.startswith('outfit'): b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[f for f in b.faces if f.calc_center_median().z<.93 and abs((M.inverted()@f.calc_center_median()).x)<.22],context='FACES'); b.to_mesh(me); b.free()
                q=bpy.data.objects.new('coat_'+k,me); bpy.context.scene.collection.objects.link(q)
                if k=='fedora': q.location=M.to_3x3()@V((0,.02,-.045))
            o.hide_render=True
        if hat: s and s.PT.update(hat=tuple(M@V((0,0,1.80))))
    return [o for o in bpy.data.objects if o not in n and o.type!='EMPTY' and not o.hide_render]
def fedora(at,tilt=(0,0,0),k=1.):
    import shrimp as S; o=S.fedora((0,0,0)); o.name='badgehat'; o.matrix_world=Tr(at)@Rz(tilt[2])@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); return o
def cap(M,k=1.):
    """the ticket inspector's cap"""
    n=set(bpy.data.objects); base.lathe([(.098,0),(.102,.045),(.150,.085),(.146,.105),(0,.118)],m('PkK'),40,'icap'); base.lathe([(.104,.004),(.108,.040)],m('HsTrim'),40,'icapb',None,False)
    P=[]; F=[]; q=16
    for i in range(q+1): a=pi*(1.08+.84*i/q); P+=[(.098*math.cos(a),.098*math.sin(a),.008),(.125*math.cos(a),.098*math.sin(a)-.085*math.sin(pi*i/q),-.020)]
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(q)]; base.mesh('icapv',P,F,m('PkK'),False); cube((0,-.146,.075),(.075,.012,.040),'PkPaper','icapt',bevel=0)
    N=set(bpy.data.objects)-n; bpy.context.view_layer.update()
    for o in N: o.matrix_world=M@Matrix.Scale(k,4)@o.matrix_world
def drops(M,k=1.):
    """Dry Eye Eel's eye drops: a white bottle with an eye on it"""
    n=set(bpy.data.objects); base.lathe([(0,0),(.075,0),(.080,.01),(.080,.15),(.050,.185),(.030,.19),(.030,.21)],m('HsChina'),36,'dbot'); base.lathe([(.040,.20),(.040,.245),(.012,.33),(0,.332)],m('PkR'),30,'dcap')
    ball((0,-.078,.085),(.115,.012,.066),'PkK','deye'); ball((0,-.084,.085),(.095,.012,.048),'PkPaper','deye'); ball((0,-.090,.085),(.040,.012,.040),'PkK','deye')
    N=set(bpy.data.objects)-n; bpy.context.view_layer.update()
    for o in N: o.matrix_world=M@Matrix.Scale(k,4)@o.matrix_world
def cookie(M,r=.05,seed=1,parent=None):
    g=root('cookie',M); g.parent=parent; q=random.Random(seed); base.lathe([(0,0),(r*.96,0),(r,.007),(r*.92,.014),(0,.019)],m('HsMeat'),30,'ckie',g,False)
    for i in range(7): a,k=q.uniform(0,6.28),q.uniform(0,.75)*r; ball((k*math.cos(a),k*math.sin(a),.018),(r*.28,r*.28,r*.16),'PkK','ckchip',g,10)
def jar(M,gun=0,k=1.):
    """the cookie jar of chapter 18, open. gun: his revolver stands in it, grip up"""
    g=root('jar',M@Matrix.Scale(k,4)); base.lathe([(0,.0),(.105,.0),(.125,.02),(.135,.10),(.135,.20),(.118,.245),(.118,.262),(.110,.262),(.110,.240),(.125,.19),(.122,.03),(0,.02)],m('HsChina'),48,'jarpot',g,False); base.lathe([(.137,.205),(.140,.205),(.140,.216),(.137,.216)],m('PkR'),48,'jarband',g,False); words('COOKIES',(0,-.142,.115),.062,parent=g); q=random.Random(4)
    for i in range(9): a=2*pi*i/9; cookie(Tr((.066*math.cos(a),.066*math.sin(a),.205+.004*(i%3)))@Rz(math.degrees(a))@Ry(q.uniform(-28,-8)),.05,i,g)
    if gun: import revolver as RV; r=RV.revolver(0); r.name='jargun'; r.parent=g; r.matrix_local=Tr((.03,-.01,.425))@Rz(-66)@Rx(86) if gun==1 else Tr((-.03,-.01,.425))@Rz(66)@Rx(86)      # the shared seven-shot revolver; 2: its grip to the left, as he puts it back
def shards(at,k=1.,n=11,seed=5,spread=.42,z=0.):
    """what is left of the vase on the floor: curved pieces, a neck, the flowers. Returns its parts"""
    o0=set(bpy.data.objects); q=random.Random(seed); prof=[(.062,.0),(.095,.09),(.105,.16),(.085,.23),(.045,.285)]
    for i in range(n):
        a0=q.uniform(0,6.28); w=q.uniform(.7,1.25); j=q.randrange(3); P=[]; e=7
        for r,h in prof[j:j+3]:
            for u in range(e): a=a0+w*(u/(e-1)-.5)*(1+.25*math.sin(u*2.6+h*30)); P.append((r*math.cos(a)-.09*math.cos(a0),r*math.sin(a)-.09*math.sin(a0),h-prof[j+1][1]))
        F=[(s*e+u,s*e+u+1,(s+1)*e+u+1,(s+1)*e+u) for s in range(2) for u in range(e-1)]; o=base.mesh('shard',P,F,m('PkR' if i%4==1 else 'HsVase'),True); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.010; A=2*pi*i/n+q.uniform(-.3,.3); d=spread*q.uniform(.35,1.); o.matrix_world=Tr((at[0]+d*math.cos(A),at[1]+d*.55*math.sin(A),z+.035*k))@Rz(q.uniform(0,360))@Rx(q.uniform(50,120))@Matrix.Scale(k,4)
    for i,(x,y,t) in enumerate(((-.20,-.12,70),(.12,-.16,-75),(.05,.10,82),(.30,.02,-68))):
        M=Tr((at[0]+x*k,at[1]+y*k,z+.05))@Rz(40*i)@Ry(t); b=M@V((0,0,.26)); rods([(M@V((0,0,-.05)),b,.007)],'HsLeaf','stem',6); ball(b,.06,'HsCab','bloom')
        for j in range(7): c=2*pi*j/7; ball(b+V((math.cos(c)*.055,-.02,.02+math.sin(c)*.045)),.058,'HsTrim','petal',seg=14)
    bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in o0]
def fly(M,k=1.):
    """a fly, its head to +Z, its feet to +Y"""
    g=root('fly',M@Matrix.Scale(k,4)); ball((0,0,-.035),(.040,.036,.062),'PkK','flyb',g); ball((0,-.003,.010),(.036,.034,.036),'PkK','flyb',g); ball((0,-.004,.034),(.026,.024,.022),'PkK','flyb',g)
    for s in(-1,1):
        ball((s*.013,-.010,.040),(.019,.017,.020),'PkR','flye',g); a=base.mesh('flyw',[(s*x,-.022-.004*i,z) for i,(x,z) in enumerate(((.004,.008),(.030,-.004),(.050,-.040),(.046,-.072),(.028,-.082),(.012,-.050)))],[tuple(range(6))],m('PkPaper'),False); a.parent=g
        rods([((s*.012,.0,z),(s*.040,.004,z+d),.0026) for z,d in((.018,.020),(.005,.0),(-.012,-.022))]+[((s*.040,.004,z),(s*.052,.022,z+d),.0026) for z,d in((.038,.012),(.005,-.004),(-.034,-.016))],'PkK','flyl',6,g)
def card(M,lines,w=.62,h=.44):
    """a recipe card. lines: (words, size, red)"""
    g=root('card',M); cube((0,0,h/2),(w,.012,h),'PkPaper','card',g,bevel=.004); cube((0,-.008,h-.118),(w-.05,.004,.006),'PkR','cardl',g,bevel=0); z=h-.064
    for i,(t,q,r) in enumerate(lines): words(t,(0,-.0095,z),q,'PkInkR' if r else 'PkInk',parent=g); z-=q*1.35+(.052 if i==0 else 0)
def dent(at,hit,yaw=0,tilt=14,r=.17):
    """a trash can with a ball in its side"""
    n=set(bpy.data.objects); can(at,0,0,0); N=[o for o in bpy.data.objects if o not in n]; H_=V(hit); c=V((*at,H_.z)); d=(c-H_).normalized(); bpy.context.view_layer.update()
    for o in N:
        if o.type!='MESH': continue
        if o.modifiers: o.modifiers.clear()
        import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=3,use_grid_fill=True); b.to_mesh(o.data); b.free(); W=o.matrix_world; I=W.inverted()
        for v in o.data.vertices:
            p=W@v.co; f=(p-(H_)).length; k=math.exp(-(f/(r*1.35))**2); p=p+d*.20*k; p.z-=.05*k; v.co=I@p
    A=Tr((*at,0))@Matrix.Rotation(math.radians(tilt),4,V((-d.y,d.x,0)))@Tr((-at[0],-at[1],0)); bpy.context.view_layer.update()
    for o in N: o.matrix_world=A@o.matrix_world
    return A
def pane(x0,x1,z0,z1,y):
    """a window frame that stands between us and the room"""
    for q,s in((((x0+x1)/2,y,z0-.05),(x1-x0+.3,.10,.10)),(((x0+x1)/2,y,z1+.05),(x1-x0+.3,.10,.10)),((x0-.05,y,(z0+z1)/2),(.10,.10,z1-z0+.2)),((x1+.05,y,(z0+z1)/2),(.10,.10,z1-z0+.2))): cube(q,s,'HsTrim','winf',bevel=0)
# ------------------------------------------------------------------ the table
def chair(at,yaw):
    g=root('chair',Tr((*at,0))@Rz(yaw)); cube((0,0,.45),(.44,.44,.05),'HsCab','seat',g,bevel=.012); L=[((sx*.18,sy*.18,0),(sx*.18,sy*.18,.45),.020) for sx in(-1,1) for sy in(-1,1)]+[((sx*.19,.20,.45),(sx*.20,.25,1.02),.018) for sx in(-1,1)]; rods(L,'HsWood','legsc',8,g); cube((0,.245,.95),(.44,.03,.15),'HsWood','cback',g,bevel=.01); [rods([((x,.21,.47),(x,.245,.92),.011)],'HsWood','cbar',6,g) for x in(-.09,0,.09)]
R_T=.66
def table(at=TAB,r=R_T):
    n_,k_=120,12; P=[]
    for i in range(k_+1):
        for j in range(n_):
            a=2*pi*j/n_
            if i<4: q=r*i/3*.99; z=TZ
            else: u=(i-3)/(k_-3); q=r+u*(.03+.024*math.sin(a*13)+.010*math.sin(a*7+1)); z=TZ-.004-.46*u
            P.append((at[0]+q*math.cos(a),at[1]+q*math.sin(a),z))
    base.mesh('cloth',P,[(i*n_+j,(i+1)*n_+j,(i+1)*n_+(j+1)%n_,i*n_+(j+1)%n_) for i in range(k_) for j in range(n_)],m('HsCloth')); rods([((*at,0),(*at,TZ-.02),.05)],'HsWood','tleg',12)
def plate(at,food=1,k=1.,seed=3,h=.10,big=0,n=150):
    o=base.lathe([(0,.004),(.09,.004),(.105,.012),(.150,.024),(.153,.021),(.105,.004),(.08,0),(0,0)],m('HsChina'),48,'plate'); o.location=at; o.scale=(k,)*3
    if food: PK.pile((at[0],at[1]),.125*k,h*k,n,.0068*(k if n==150 else 1.25),3 if n==150 else 6,seed=seed,floor=at[2]+.012)
def fork(M,k=1.,noodles=0,seed=1):
    """tines up +Z, held at the origin. noodles: a twirl round it"""
    n=set(bpy.data.objects); s=m('HsSteel'); L=[base.tube([(0,0,-.09),(0,0,.05)],[.0052,.004],s,8,'fork'),base.tube([(0,0,.05),(0,-.002,.065)],[.004,.009],s,8,'fork')]
    for x in(-.0105,-.0035,.0035,.0105): L.append(base.tube([(x*.5,-.002,.062),(x,-.004,.078),(x,-.002,.115)],[.0024,.0025,.0015],s,6,'fork'))
    for o in L: o.matrix_world=M@Matrix.Scale(k,4)
    if noodles:
        import melt; r=random.Random(seed); A=[]
        for i in range(noodles):
            p=r.uniform(0,6); A.append(np.array([tuple(M@(V(((.018+.010*math.sin(t*5+p))*math.cos(t*15+p),(.018+.010*math.sin(t*5+p))*math.sin(t*15+p),.095-.03*math.cos(t*6+p)))*k)) for t in np.linspace(0,1,40)]))
        for i in range(max(2,noodles//2)): x=r.uniform(-.02,.02)*k; b=M@V((x,-.01,.085*k)); l=r.uniform(.08,.16)*k; A.append(np.array([(b.x+.012*k*math.sin(t*5+i),b.y+.008*k*math.cos(t*4+i),b.z-l*t) for t in np.linspace(0,1,40)]))
        melt.tubes(A,.0050*k)
def ketchup(M,k=1.):
    n=set(bpy.data.objects); base.lathe([(0,0),(.034,0),(.036,.008),(.036,.10),(.030,.13),(.015,.175),(.014,.20),(0,.20)],m('PkR'),28,'ketchup'); base.lathe([(.0365,.03),(.0365,.085)],m('HsTrim'),28,'ketchup',None,False); base.lathe([(.018,.20),(.018,.225),(0,.225)],m('HsTrim'),24,'ketchup')
    for o in set(bpy.data.objects)-n: o.matrix_world=M@Matrix.Scale(k,4)
def glass(at):
    base.lathe([(0,0),(.030,0),(.036,.11),(.034,.11),(.028,.006)],m('HsTrim'),28,'glassw').location=at
def tie(M,k=1.,bend=0.):
    """the red tie of a small businessman, hanging down from its knot"""
    P=[(-.016,0,0),(.016,0,0),(.020,0,.022),(-.020,0,.022)]; F=[(0,1,2,3)]; n=8
    for i in range(n+1): t=i/n; w=.011+.017*t; P+=[(-w+bend*t*t*.1,-.012*math.sin(t*3),-.17*t),(w+bend*t*t*.1,-.012*math.sin(t*3),-.17*t)]
    F+=[(4+2*i,5+2*i,7+2*i,6+2*i) for i in range(n)]; P.append((bend*.1,-.012*math.sin(3),-.205)); F.append((4+2*n,5+2*n,len(P)-1)); o=base.mesh('badgetie',P,F,m('PkR'),False); o.modifiers.new('t','SOLIDIFY').thickness=.006; o.matrix_world=M@Matrix.Scale(k,4); return o
# ------------------------------------------------------------------ house work
def duster(M,k=1.):
    rods([(M@V((0,0,-.10)),M@V((0,0,.18*k)),.011)],'HsWood','duster',10); r=random.Random(4)
    for i in range(34): a=r.uniform(0,2*pi); z=.18+.20*r.random(); t=r.uniform(.5,1.1); d=V((math.cos(a)*math.sin(t),math.sin(a)*math.sin(t),math.cos(t)*.8)); o=ball((0,0,0),(.075,.075,.24),'HsTrim' if i%3 else 'HsRugC','feather',seg=12); o.matrix_world=M@Tr(V((0,0,z*k))+d*.06*k)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k*1.05,4)
def broom(a,b):
    a,b=V(a),V(b); d=(b-a).normalized(); rods([(a,b,.014)],'HsWood','broom',10); r=random.Random(2); u=d.orthogonal().normalized(); u=V((1,0,0)); rods([(b+u*x*.11,b+d*.24+u*x*.19+V((0,r.uniform(-.03,.03),0)),.010) for x in np.linspace(-1,1,16)],'HsRugB','bristle',6); cube(b,(.26,.07,.06),'PkR','broomh',bevel=.01)
def apron(h,mt='PkR'):
    """a plain red apron over whatever this person wears: every point of it lies just in front of the clothes and moves with them"""
    from scipy.spatial import cKDTree
    PTS=[];WW=[]
    for k,o in h.parts.items():
        if not k.startswith(('outfit','skirt')): continue
        me=o.data; vg={g.index:g.name for g in o.vertex_groups}; P=np.array([v.co for v in me.vertices]); W=np.zeros((len(P),len(h.bones)),np.float32)
        for v in me.vertices:
            for g in v.groups:
                if vg[g.group] in h.bones: W[v.index,h.bones.index(vg[g.group])]=g.weight
        PTS.append(P); WW.append(W)
    P=np.concatenate(PTS); W=np.concatenate(WW); arm=[i for i,b in enumerate(h.bones) if 'Arm' in b or 'Hand' in b]; ok=(W[:,arm].sum(1)<.3); P,W=P[ok],W[ok]; b=h.rig.data.bones; hz=b['LeftUpLeg'].head_local.z; top=b['Spine2'].head_local.z+.17; g=h.ground; Z=np.linspace(top,g+.52,30); nx=20; T=cKDTree(P[:,[0,2]]); Q=[];w=[]
    for z in Z:
        u=np.clip((hz+.16-z)/.10,0,1); u=u*u*(3-2*u); hw=.125+(.245-.125)*u+.03*np.clip((hz-z)/.4,0,1)
        for x in np.linspace(-hw,hw,nx):
            i=T.query_ball_point((x,z),.045); i=[j for j in i]; 
            if not i: i=[int(T.query((x,z))[1])]
            y=min(P[j,1] for j in i); j=min(i,key=lambda j:P[j,1]); Q.append([x,y-.022,z]); w.append(W[j])
    Q=np.array(Q).reshape(len(Z),nx,3); w=np.array(w).reshape(len(Z),nx,-1)
    for _ in range(3): Q[1:-1,1:-1,1]=np.minimum(Q[1:-1,1:-1,1],(Q[:-2,1:-1,1]+Q[2:,1:-1,1]+Q[1:-1,:-2,1]+Q[1:-1,2:,1])/4)
    for _ in range(4): w[1:-1]=(w[:-2]+w[1:-1]*2+w[2:])/4; w[:,1:-1]=(w[:,:-2]+w[:,1:-1]*2+w[:,2:])/4
    w/=w.sum(2,keepdims=True)+1e-9; F=[(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j) for i in range(len(Z)-1) for j in range(nx-1)]; h.skinned('apron',Q.reshape(-1,3),F,w.reshape(-1,w.shape[2]).astype(np.float32),m(mt),.006,1)
    for k in('buckle',):
        if k in h.parts: h.parts[k].hide_render=True
    return h
# ------------------------------------------------------------------ the kitchen, and what is behind its window
WX=(-1.80,-.50); WZ=(1.04,2.06); KY=2.05; KW=(-3.0,2.4)
def wallhole(y,x0,x1,h,mt,name,hole=(*WX,*WZ),d=.0):
    a,b,c,e=hole; P=[];F=[]
    for q in((x0,a,0,h),(b,x1,0,h),(a,b,0,c),(a,b,e,h)): i=len(P); P+=[(q[0],y,q[2]),(q[1],y,q[2]),(q[1],y,q[3]),(q[0],y,q[3])]; F.append((i,i+1,i+2,i+3))
    return base.mesh(name,P,F,m(mt),False)
def window():
    a,b=WX; c,e=WZ; y=KY+.09
    for q,s in((((a+b)/2,y,c-.03),(b-a+.20,.30,.07)),(((a+b)/2,y,e+.04),(b-a+.20,.24,.09)),((a-.04,y,(c+e)/2),(.09,.24,e-c+.1)),((b+.04,y,(c+e)/2),(.09,.24,e-c+.1))): cube(q,s,'HsTrim','winf',bevel=0)
    for s,x in((-1,a),(1,b)):      # curtains, tied back
        P=[];n=14;k=12
        for i in range(k+1):
            t=i/k; w=.34-.20*math.sin(pi*min(1,t*1.25))**1.5
            for j in range(n+1): u=j/n; P.append((x-s*w*u,KY-.07-.02*math.sin(u*22),e+.10-(e-c+.05)*t))
        base.mesh('curtain',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)],m('HsRugB'))
    rods([((a-.2,KY-.07,e+.12),(b+.2,KY-.07,e+.12),.014)],'HsWood','curtrod',8)
SX=0.; SZ=.92                        # the stove: its middle, its top
def stove(pan_=1,knobs=1):
    cube((SX,0,SZ/2),(1.35,.70,SZ-.02),'HsTrim','stove',bevel=.012); cube((SX,0,SZ-.01),(1.40,.74,.04),'HsWood','hob',bevel=.008); cube((SX,-.36,.42),(.98,.02,.50),'HsWood','oven',bevel=.01); rods([((SX-.42,-.40,.72),(SX+.42,-.40,.72),.016)],'HsSteel','ovenh',10)
    for i in range(5): ball((SX-.44+.22*i,-.365,.82),(.075,.05,.075),'PkK','knobs')
def pan(at=(0,-.05),M=None,k=1.,meat=1,burnt=0,name='pan'):
    n=set(bpy.data.objects); base.lathe([(0,.0),(.15,.0),(.185,.055),(.180,.055),(.148,.008),(0,.008)],m('PkK'),48,name); base.lathe([(.1845,.050),(.190,.058),(.180,.058)],m('HsSteel'),48,name+'rim',None,False); rods([((.17,0,.045),(.42,0,.085),.016)],'PkK',name+'h',10)
    if meat: roast((0,0,.012),burnt)
    N=set(bpy.data.objects)-n; M=(M if M is not None else Tr((at[0],at[1],SZ+.012)))@Matrix.Scale(k,4); bpy.context.view_layer.update()
    for o in N: o.matrix_world=M@o.matrix_world
def roast(at,burnt=0):
    """a rolled roast with string round it; burnt: a black lump"""
    r=random.Random(5); a=V(at); mt='HsChar' if burnt else 'HsMeat'; L,R=(.105,.052) if burnt else (.13,.066); P=[];n,k=28,24
    for i in range(k+1):
        t=i/k*2-1; q=R*max(0,1-abs(t)**4)**.5*(1+(0 if burnt else .07*math.cos(i*1.57)))
        for j in range(n): b=2*pi*j/n; w=1+(.16*math.sin(b*3+i*.9)*math.sin(i*.8+b) if burnt else 0); P.append((a.x+t*L,a.y+q*w*math.cos(b),a.z+R+q*w*math.sin(b)))
    base.mesh('roast',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)],m(mt))
    if not burnt:
        for x in(-.075,-.025,.025,.075): o=base.lathe([(R*1.0,-.004),(R*1.06,0),(R*1.0,.004)],m('HsTrim'),30,'string',None,False); o.matrix_world=Tr(a+V((x,0,R)))@Ry(90)
def kitchen(back=1,cook=1,yd=1,ceil=0):
    a,b=KW; flat(a,-4,b,KY,0,'HsRugB','floor')
    P=[[],[]]
    for i in range(int((b-a)/.45)+1):
        for j in range(14):
            if (i+j)%2: flat(a+.45*i,-4+.45*j,min(b,a+.45*(i+1)),min(KY,-4+.45*(j+1)),.002,'HsRugC','tile')
    if back:
        wallhole(KY,a,b,2.8,'HsPapA','kwall'); window()
        for x0,x1 in((a,b),): cube(((x0+x1)/2,KY-.30,.44),(x1-x0,.58,.86),'HsTrim','unit',bevel=0); cube(((x0+x1)/2,KY-.31,.90),(x1-x0,.64,.05),'HsWood','worktop',bevel=0)
        for i in range(9): cube((a+.3+.6*i,KY-.595,.45),(.54,.02,.72),'HsPapA','unitd',bevel=.008); ball((a+.5+.6*i,KY-.62,.70),.035,'PkK','unitk')
        for x in(.75,1.75): cube((x,KY-.17,1.95),(.94,.34,.80),'HsTrim','cup',bevel=.008); [cube((x+s*.23,KY-.35,1.95),(.43,.02,.72),'HsPapA','cupd',bevel=.008) for s in(-1,1)]; [ball((x+s*.05,KY-.375,1.70),.035,'PkK','unitk') for s in(-1,1)]
        for x,h_,r in((.35,.20,.06),(.55,.16,.05),(.72,.24,.055)): o=base.lathe([(0,0),(r,0),(r,h_),(r*.6,h_+.03),(0,h_+.03)],m('HsPapB'),24,'jar'); o.location=(x,KY-.2,.925)
    for x in(a,b): quad([(x,-4,0),(x,KY,0),(x,KY,2.8),(x,-4,2.8)],'HsPapA','kside')
    if cook: stove()
    if yd: yard(house=0)
KID=(-2.65,6.1); CAN=(-3.75,6.75)
def picket(x0,x1,y,axis='x',gap=None,h=.95):
    n=int(abs(x1-x0)/.17)
    for i in range(n+1):
        t=x0+(x1-x0)*i/n
        if gap and gap[0]<t<gap[1]: continue
        p=(t,y) if axis=='x' else (y,t); s=(.095,.025) if axis=='x' else (.025,.095); cube((*p,h/2),(*s,h),'HsTrim','picket',bevel=0); o=cube((*p,h),(s[0]*.70 if axis=='x' else s[0],s[1]*.70 if axis=='y' else s[1],.067),'HsTrim','picket',rot=(0,pi/4,0) if axis=='x' else (pi/4,0,0),bevel=0)
    for z in(.28,.70):
        for a,b in(((x0,gap[0]),(gap[1],x1)) if gap else ((x0,x1),)): cube((((a+b)/2,y+.03,z) if axis=='x' else (y+.03,(a+b)/2,z)),((b-a),.03,.06) if axis=='x' else (.03,b-a,.06),'HsTrim','prail',bevel=0)
def tree(at,k=1.):
    x,y=at; rods([((x,y,0),(x,y,2.0*k),.13*k)],'HsWood','trunk',12); r=random.Random(int(x*10)); [ball((x+r.uniform(-.7,.7)*k,y+r.uniform(-.4,.4)*k,(2.4+r.uniform(-.3,.9))*k),(1.5*k,1.2*k,1.2*k),'HsLeaf','leaf') for _ in range(7)]
def can(at,tilt=0,yaw=0,lid=1,k=1.):
    M=Tr((*at,0))@Rz(yaw)@((Tr((0,0,.27))@Rx(tilt)) if tilt else Matrix())@Matrix.Scale(k,4); n=set(bpy.data.objects); o=base.lathe([(0,0),(.24,0),(.28,.72),(.29,.72),(.29,.75),(.265,.75),(.225,.02)],m('HsSteel'),40,'can')
    for z in(.18,.36,.54): base.lathe([(.245+.055*z,z-.012),(.262+.055*z,z),(.245+.055*z,z+.012)],m('HsSteel'),40,'canr',None,False)
    if lid==1: clid(Tr((0,0,.75)))
    N=set(bpy.data.objects)-n; bpy.context.view_layer.update()
    for o in N: o.matrix_world=M@o.matrix_world
def clid(M):
    a=base.lathe([(.31,-.03),(.315,.0),(.28,.03),(.12,.075),(0,.08)],m('HsSteel'),40,'canlid'); a.matrix_world=M; b=base.tube([(-.07,0,.07),(-.05,0,.125),(.05,0,.125),(.07,0,.07)],[.012]*4,m('PkK'),8,'canlidh'); b.matrix_world=M
def toyball(at,r=.13,rot=(20,15,0)):
    o=ball(at,2*r,'PkR','badgeball'); a=base.lathe([(r*1.004*math.cos(t),r*1.004*math.sin(t)) for t in np.linspace(-.22,.22,7)],m('HsTrim'),40,'badgeballs',None,False); a.matrix_world=Tr(at)@Rx(rot[0])@Ry(rot[1]); a.data.transform(Matrix.Scale(1.004,4))
def yard(house=1,cans='up',litter=1,dy=0):
    """behind the house. The wall with the kitchen window stands at y=KY"""
    y=KY+.18; flat(-14,y,14,14,-.01,'HsGrass','grass'); r=random.Random(3)
    rods([((x,q,0),(x+r.uniform(-.05,.05),q,r.uniform(.07,.14)),.008) for x,q in((r.uniform(-8,6),r.uniform(2.6,11.5)) for _ in range(110))],'HsLeaf','blades',4)
    picket(-10,9,12.0); tree((-6.4,10.6),1.25); tree((3.8,10.2),1.0)
    if house:
        wallhole(y,-6.5,4.5,3.0,'HsSide','siding')
        for i in range(1,18):
            z=i*.17
            for a,b in(((-6.5,WX[0]),(WX[1],4.5)) if WZ[0]<z<WZ[1] else ((-6.5,4.5),)): cube(((a+b)/2,y+.012,z),(b-a,.024,.014),'HsPapB','board',bevel=0)
        cube((-1,y+.16,3.06),(11.4,.60,.14),'HsWood','eaves',bevel=0); o=quad([(-6.7,y+.45,3.10),(4.7,y+.45,3.10),(4.7,y-3,5.0),(-6.7,y-3,5.0)],'HsCab','roof'); window()
    if cans=='up': can(CAN); can((CAN[0]-.72,CAN[1]+.25))
    if cans=='hit': can((CAN[0]-.1,CAN[1]),68,-60,0); clid(Tr((CAN[0]+.55,CAN[1]-.35,.62))@Rx(50)@Ry(35)); can((CAN[0]-.95,CAN[1]+.45))
    if cans=='down': can((CAN[0]-.1,CAN[1]),86,-60,0); clid(Tr((CAN[0]+.75,CAN[1]-.55,.035))); can((CAN[0]-.95,CAN[1]+.45))
def drive():
    """the front path, seen from the house: gate, letter box, the street"""
    flat(-14,-2,14,14,-.01,'HsGrass','grass'); r=random.Random(5); flat(-.85,-2,.85,8.0,.0,'HsPath','path'); [flat(-.85,-1.4+.95*i,.85,-1.36+.95*i,.003,'HsPapB','slab') for i in range(10)]
    rods([((x,q,0),(x+r.uniform(-.05,.05),q,r.uniform(.07,.14)),.008) for x,q in((r.choice((-1,1))*r.uniform(1.0,7),r.uniform(-1,7.5)) for _ in range(110))],'HsLeaf','blades',4)
    picket(-9,9,8.0,gap=(-.92,.92)); flat(-20,8.2,20,14,.0,'HsPath','walk'); tree((-3.6,6.4),1.0); tree((4.6,9.8),1.3)
    rods([((1.35,7.3,0),(1.35,7.3,1.05),.04)],'HsWood','lpost',8); cube((1.35,7.3,1.15),(.42,.26,.26),'PkR','lbox',bevel=.05); words('SHRIMP',(1.35,7.16,1.15),.095,'PkPaper')
# ------------------------------------------------------------------ people from the avatar films
class Doll:
    """something posed that comic.py can treat as a person"""
    def __init__(s,objs,mouth,yaw=0,at=(0,0),M=None):
        s.M=M or Matrix(); s._m=V(mouth); s.d=dict(yaw=yaw,at=at); s.p=type('P',(),{})(); s.p.parts={o.name:o for o in objs}; s.meta={}
    def mouth(s,t=0): return s._m
    def world(s,t=0): return s.M
def kid(pose='stand',at=KID,yaw=0,z=0,k=1.,tie_=1):
    M=Tr((*at,z))@Rz(yaw)@Matrix.Scale(k,4); J=json.load(open(AV+'kid.json'))[pose]
    with bpy.data.libraries.load(AV+'kid.blend') as (a,b): b.objects=[n for n in a.objects if n.startswith(f'kid_{pose}~')]
    for o in b.objects: bpy.context.scene.collection.objects.link(o); o.matrix_world=M@o.matrix_world
    O=list(b.objects); c=V(J['chest'])
    if tie_: O.append(tie(M@Tr((0,c.y-.108,c.z+.115))@Rx(-7),1.05))
    d=Doll(O,M@V(J['lip']),yaw,at,M); d.meta=J; return d
