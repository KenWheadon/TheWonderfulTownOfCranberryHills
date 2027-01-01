"""revolver.py : Shrimp Detective's revolver, the one reference for the whole book (Ken, January 1 2027, round 3). Seven chambers, seven bullets.
The cylinder never leaves the gun: it turns out to his RIGHT, the side it has in the films (Ken, January 1), on a crane, a short arm hinged at the front of the frame under the barrel, and its axle stays joined to that arm at every angle.

    import revolver as RV
    g=RV.revolver(open=0)                     # shut. Same origin as shrimp.revolver(): palm at 0, barrel along -Y, sights up +Z, RV.MUZZLE is the end of the barrel
    g=RV.revolver(open=1,rounds=3)            # out as far as it goes, three bullets in it. open may be anything from 0 to 1
    g=RV.revolver(open=1,rounds=(0,1,4))      # which chambers are full, counted round the ring from the top
    g=RV.revolver(open=1,rounds=2,out={1:.02})      # the second bullet stands 2 cm out of its chamber: he is putting it in
    g.matrix_world=M                          # everything hangs on g
    RV.axis(M,open)                           # the cylinder's own frame in the world: origin in its middle, +Y out of its back, where the bullets go in
    RV.chamber(M,i,open)                      # the back of chamber i: origin in its middle, +Y out towards whoever loads it
    RV.cartridge(M,k)                         # one bullet on its own: its back at the origin, nose along -Y

Every open-gun or loading panel uses these, so the count and the hinge cannot go wrong. The sheet that shows them: revolver_sheet.py."""
import bpy,math
from mathutils import Vector as V,Matrix
from people import mat,prim
import base,props as K
pi=math.pi; Tr=Matrix.Translation
N=7                                # chambers
MUZZLE=V((0,-.292,.074))
AX=V((0,-.073,.0600))              # middle of the cylinder when the gun is shut
R,LEN=.0238,.052                   # the cylinder
RING,BORE=.0150,.0057              # where the chambers lie, and how wide they are
HINGE=V((-.0035,0,.0295))           # the crane turns round this line, along the barrel
SWING=-97.                         # degrees, all the way out. Minus: to his right
Y0,Y1=AX.y-LEN/2,AX.y+LEN/2        # its front and its back
def mats():
    """the names are what ink.py goes by: pale steel, a grey crane, the cylinder's two faces in darker dots, so that white bullets and black holes both stand out on them"""
    return dict(ni=mat('RvSteel',(.62,.60,.56),.35),cr=mat('RvCrane',(.45,.44,.42),.35),fc=mat('RvFace',(.40,.39,.37),.4),dk=mat('RvDark',(.03,.03,.033),.4),wd=mat('GripWood',(.23,.075,.025),.32,Coat_Weight=.5),bo=mat('Bore',(.002,.002,.002),.9),br=mat('RvBrass',(.90,.88,.82),.4))
def turn(open): return Tr(HINGE)@Matrix.Rotation(math.radians(SWING*open),4,'Y')@Tr(-HINGE)      # the crane
def spin(open): return turn(open)@Tr(AX)@Matrix.Rotation(-math.radians(SWING*open),4,'Y')@Tr(-AX)      # the cylinder on it: it stays upright on its axle, so chamber 0 is always at the top
def axis(M,open=1.): return M@spin(open)@Tr(AX)
def spot(i): a=pi/2-2*pi*i/N; return V((RING*math.cos(a),LEN/2,RING*math.sin(a)))      # from the cylinder's middle, seen from its back
def chamber(M,i,open=1.): return axis(M,open)@Tr(spot(i))
def join(L,n,g=None):
    bpy.context.view_layer.update(); o=K.join(L,n); o.data.set_sharp_from_angle(angle=.6)
    if g is not None: o.parent=g; o.matrix_parent_inverse=Matrix(); o.matrix_basis=Matrix()
    return o
def bar(a,b,r,m,n=20,name='rod'):      # a round bar from a to b
    a,b=V(a),V(b); d=(b-a).normalized(); x=d.cross(V((0,0,1))); x=x.normalized() if x.length>1e-3 else V((1,0,0)); y=d.cross(x); P=[c+(x*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n))*r for c in(a,b) for j in range(n)]
    o=base.mesh(name,P,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,False); return o
def drum(c,m,fc,bo):
    """the cylinder round its middle c: smooth at the back, seven long hollows in its side towards the front, seven holes right through"""
    n=N*24; P=[]; Y=(Y0+.0006,Y0+.0016,Y0+.018,Y0+.030,Y0+.036,Y1-.0012,Y1); W=(1,1,1,.85,0,0,0); D=(.0010,0,0,0,0,0,.0008)
    for y,w,d in zip(Y,W,D):
        for j in range(n):
            a=2*pi*j/n; u=((pi/2-a)/(2*pi/N)+.5)%1-.5; r=R-d-w*.0052*max(0,1-((1-2*abs(u))/.62)**2); P.append((c.x+r*math.cos(a),y,c.z+r*math.sin(a)))      # u=0 over a chamber, +-.5 between two
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(Y)-1) for j in range(n)]+[tuple(range(n)),tuple(range((len(Y)-1)*n,len(Y)*n))[::-1]]
    o=base.mesh('drum',P,F,m,True); o.data.materials.append(fc); cut=[]
    for f in o.data.polygons[-2:]: f.material_index=1
    for i in range(N): q=spot(i); cut.append(bar((c.x+q.x,Y0-.01,c.z+q.z),(c.x+q.x,Y1+.01,c.z+q.z),BORE,bo,28))
    k=join(cut,'cut'); b=o.modifiers.new('b','BOOLEAN'); b.object=k; b.operation='DIFFERENCE'; b.solver='EXACT'; b.material_mode='TRANSFER'; bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me; bpy.data.objects.remove(k); return o
def round_(M,name='rv',k=1.):
    """the parts of one cartridge: rim and primer at the origin of M, case and nose along -Y"""
    q=mats(); S=Matrix.Rotation(pi/2,4,'X'); o=[base.lathe([(0,.0003),(.0026,.0003),(.0027,0),(.0064,0),(.0066,.0004),(.0066,.0014),(.0055,.0018),(.0055,.0260),(0,.0260)],q['br'],32,name,None,False),base.lathe([(.0053,.0260),(.0052,.0300),(.0042,.0360),(.0022,.0395),(0,.0402)],q['dk'],32,name,None,False),base.lathe([(0,-.0006),(.0022,-.0006),(.0024,-.0002)],q['dk'],24,name,None,False)]
    for p in o: p.matrix_world=M@Matrix.Scale(k,4)@S
    return o
def cartridge(M,k=1.,name='revolver_round'): o=join(round_(Matrix(),name),name); o.matrix_world=M@Matrix.Scale(k,4); return o
def revolver(open=0.,rounds=N,out={},name='revolver'):
    q=mats(); ni,dk,wd,bo=q['ni'],q['dk'],q['wd'],q['bo']; from base import tube; L=[]; B=lambda at,s,m=ni,rot=(0,0,0),b=.002:L.append(prim('box',V(at),s,m,rot,b)); C=lambda at,d,l,m=ni,b=.001,s=24:L.append(prim('cyl',V(at),(d,d,l),m,(pi/2,0,0),b,s))
    # ---- the frame: a window with a bar above and one below. Nothing of it moves
    L.append(tube([(0,.030,-.062),(0,.020,-.040),(0,.006,-.012),(0,-.004,.014),(0,-.006,.036)],[.0205,.0195,.0165,.0155,.0150],wd,16)); L[-1].scale=(.80,1,1)
    B((0,-.018,.048),(.016,.046,.046),b=.005); C((0,-.0425,.0600),.046,.0070,b=.0012,s=40); B((0,-.076,.0265),(.0110,.082,.0095)); B((0,-.068,.0910),(.0125,.100,.0100),b=.003); B((0,-.0240,.0780),(.0125,.0200,.0300),b=.003); B((0,-.1190,.0590),(.0160,.0170,.0700),b=.004)
    C((0,-.0391,.0750),.0040,.0002,bo,0,12)      # the hole of the firing pin, behind the top chamber
    C((0,-.205,.0740),.0185,.172,b=.0015); C((0,-.2915,.0740),.0105,.0012,bo,0,16); B((0,-.200,.0862),(.0080,.168,.0110),b=.001); B((0,-.272,.0955),(.003,.022,.010),b=.001); C((0,-.2150,.0600),.0125,.0300,b=.0015); B((0,-.2150,.0665),(.0100,.0300,.0080),b=.001)
    B((0,.004,.078),(.008,.012,.030),dk,(-.5,0,0)); B((0,.015,.088),(.010,.016,.006),dk,(-.2,0,0)); C((0,-.1278,.0600),.0090,.0006,bo,0,16)
    L.append(tube([(0,-.022-.030*(1-math.cos(a)),.024-.026*math.sin(a)) for a in [pi*i/17 for i in range(18)]],.0026,ni,8)); L.append(tube([(0,-.040,.026),(0,-.046,.015),(0,-.043,.004)],.0026,dk,8))
    g=join(L,name)
    # ---- the crane: hinge, arm and axle in one piece, and the cylinder on it
    T=turn(open); T2=spin(open); h=HINGE; L=[bar((h.x,-.1265,h.z),(h.x,Y0-.0010,h.z),.0052,q['cr']),bar((AX.x,-.1700 if open else -.1265,AX.z),(AX.x,Y0+.002,AX.z),.0033,q['cr'])]
    if open: L.append(bar((AX.x,-.1700,AX.z),(AX.x,-.1630,AX.z),.0046,q['cr']))
    d=(AX-V((h.x,AX.y,h.z))).normalized(); s=V((d.z,0,-d.x)); w=.0066; A_=[]
    for y in(Y0-.0100,Y0-.0012):
        for a in range(13): t=pi*a/12; A_.append(V((AX.x,y,AX.z))+(s*math.cos(t)+d*math.sin(t))*w)
        for a in range(13): t=pi+pi*a/12; A_.append(V((h.x,y,h.z))+(s*math.cos(t)+d*math.sin(t))*w)
    n=26; L.append(base.mesh('arm',A_,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],q['cr'],False)); crane=join(L,name+'_crane',g); crane.matrix_basis=T
    star=[]
    for i in range(2*N): a=pi/2-pi*i/N; r=.0072 if i%2==0 else .0098; star.append((AX.x+r*math.cos(a),r*math.sin(a)+AX.z))      # the little star that lifts the empties
    st=base.mesh('star',[(x,y,z) for y in(Y1-.001,Y1+.0007) for x,z in star],[tuple(range(2*N,4*N))[::-1]]+[(j,(j+1)%(2*N),2*N+(j+1)%(2*N),2*N+j) for j in range(2*N)],q['fc'],False)
    cyl=join([drum(AX,ni,q['fc'],bo),st,bar((AX.x,Y1,AX.z),(AX.x,Y1+.0016,AX.z),.0022,q['fc'],16)],name+'_cyl',g); cyl.matrix_basis=T2
    full=set(range(rounds)) if isinstance(rounds,int) else set(rounds); full|=set(out)
    L=[]
    for i in range(N):
        q_=AX+spot(i); deep=bar((q_.x,Y0+.006,q_.z),(q_.x,Y0+.0068,q_.z),BORE*1.02,bo) if i in full and open else None
        if i in full: L+=round_(Tr(q_+V((0,.0016+out.get(i,0),0))))
        if deep: L.append(deep)
    if L: o=join(L,name+'_rounds',g); o.matrix_basis=T2
    if open:      # an empty chamber is a black hole, whatever stands behind it
        E=[i for i in range(N) if i not in full]
        if E: o=join([bar((AX.x+spot(i).x,Y0+.020,AX.z+spot(i).z),(AX.x+spot(i).x,Y1-.0016,AX.z+spot(i).z),BORE*1.02,bo,28) for i in E],name+'_holes',g); o.matrix_basis=T2
    return g
