"""bank20.py : First National Bank, for ink, and it can walk. Metres, Z up, people face -Y.
bank(M, pose) the building: pose None it stands as it always did, its columns in front; 'up' it has stood up on them; 'run', 'limp', 'kneel'. legs(pose) says where its feet are.
hall() the inside: the counter runs along Y, customers on the left, the teller on the right. ticker() the board, in() the rope, wall400() four hundred burgers, vault(), desk things: stamp(), paper().
burgers() many of them from one mesh. country() where the town stops."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,house as HO,base,store as F
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4)
# ------------------------------------------------------------------ the building
BW,BD,BH=10.4,8.6,5.3      # width, depth, height of the walls
def fluted(a,b,r0,r1,g,name='col',n=40):
    """a fluted column from a (its foot) to b"""
    a,b=V(a),V(b); d=b-a; q=d.to_track_quat('Z','Y').to_matrix(); P=[]; K=8
    for i in range(K+1):
        u=i/K; r=(r0+(r1-r0)*u)*(1+.05*math.sin(pi*u))
        for j in range(n): t=2*pi*j/n; f=1-.13*(j%4 in(1,2)); P.append(tuple(a+q@V((r*f*math.cos(t),r*f*math.sin(t),d.length*u))))
    return base.mesh(name,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K) for j in range(n)]+[tuple(range(K*n,K*n+n))],m('PkPaper'),False,g)
def slab(at,size,g,mt='PkPaper',name='plinth',q=None):
    o=cube((0,0,0),size,mt,name,g,bevel=.03); o.matrix_local=Tr(at)@(q.to_4x4() if q else Matrix()); return o
def leg(hip,foot,g,bend=(0,-1,0),pitch=0,L=(2.7,2.7),only=None):
    """a column with a knee. only='thigh' stops at the knee. Returns the knee"""
    h,f=V(hip),V(foot); d=f-h; D=min(d.length,sum(L)*.999); u=d.normalized(); a=(L[0]**2-L[1]**2+D*D)/(2*D); k=math.sqrt(max(0,L[0]**2-a*a)); b=V(bend); b=(b-u*b.dot(u)).normalized(); K=h+u*a+b*k; f=h+u*D
    slab(h+V((0,0,.02)),(1.15,1.15,.26),g); fluted(K,h,.42,.50,g)
    if only!='thigh': ball(tuple(K),(1.0,1.0,1.0),'PkPaper','knee',g); fluted(f+V((0,0,.24)),K,.48,.42,g); M=Tr(f+V((0,0,.12)))@Rx(pitch); [slab(M@V(c),s,g,q=M.to_3x3()) for c,s in(((0,-.12,-.02),(1.10,1.34,.22)),((0,0,.16),(.94,.94,.15)))]
    return K,f
HIPS=[(-4.1,-3.2),(4.1,-3.2),(-4.1,3.0),(4.1,3.0)]      # front left, front right, back left, back right
POSES=dict(      # lift of the floor, tilt (forward, sideways), then for each leg: the foot from its hip (y, z above the ground), pitch of the foot
 up=(5.0,(0,0),[(0,0,0)]*4), run=(4.35,(8,0),[(-3.3,.75,-28),(2.5,1.6,50),(2.2,1.3,46),(-2.7,.35,-14)]), run2=(4.5,(5,2),[(2.1,1.4,48),(-3.1,.2,-20),(-2.4,.7,-20),(2.7,1.25,48)]),
 rise=(1.9,(-7,0),[(-.5,0,0),(-.5,0,0),(.2,0,0),(.2,0,0)]), limp=(3.7,(3,-9),[(-1.7,0,0),(1.7,.5,30),(1.5,.4,24),(-1.4,0,0)]), kneel=(2.1,(7,-3),[(-1.3,0,0),(1.,.0,20),(.6,0,0),(.6,0,0)]),
 sat=(.34,(-2,0),[(-4.1,0,0),(-4.1,0,0)]))      # it sits, its two front legs straight out on both sides of the door
def bank(M=None,pose=None,noodle=None,door=0,sign=1,only=None):
    """the front faces -Y. noodle: the number of the leg that is spaghetti from the knee down. Returns root, and the places: knees, feet, window (the one on its left side that he leans out of), door"""
    R=root('bankroot',M or Matrix()); PL=dict(knee=[],foot=[]); z0=.18; B=Matrix()
    if pose:
        z0,(tf,ts),LG=POSES[pose]; B=Tr((0,0,z0))@Rx(tf)@Ry(ts)
    else: B=Tr((0,0,z0))
    g=root('bankbody'); g.parent=R; g.matrix_local=B; W,D,H=BW,BD,BH
    cube((0,0,-.10),(W+1.,D+1.6,.24),'PkPaper','floorb',g,bevel=.02); cube((0,.3,H/2),(W,D-.6,H),'TnWall','wallb',g,bevel=.02)
    for i in range(1,8): [cube((x,.3,H*i/8),(.03,D-.56,.03),'PkG','course',g,bevel=0) for x in(-W/2-.01,W/2+.01)]
    cube((0,-.15,H+.45),(W+.8,D+1.2,.90),'PkPaper','frieze',g,bevel=.02); cube((0,-.15,H+.98),(W+1.2,D+1.6,.18),'PkPaper','cornice',g,bevel=.02); y0,y1=-D/2-.95,D/2+.6; z=H+1.07
    P=[(-W/2-.6,y0,z),(W/2+.6,y0,z),(0,y0,z+2.0),(-W/2-.6,y1,z),(W/2+.6,y1,z),(0,y1,z+2.0)]; base.mesh('pediment',P,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],m('PkPaper'),False,g); P=[(-W/2+.6,y0-.02,z+.22),(W/2-.6,y0-.02,z+.22),(0,y0-.02,z+1.72)]; base.mesh('pediment2',P,[(0,1,2)],m('TnWall'),False,g)
    o=rods([((0,y0-.10,z+.78),(0,y0-.02,z+.78),.50)],'PkK','coin',40,g); words('$',(0,y0-.12,z+.77),.78,'LtW',parent=g); sign and words('FIRST NATIONAL BANK',(0,-D/2-.78,H+.45),.76,'PkInk',parent=g)
    # the front: door and windows
    f=-D/2+.58; cube((0,f,1.75),(2.5,.14,3.5),'PkPaper','dfr',g,bevel=.02); cube((0,f-.05,1.65),(2.0,.10,3.2),'PkK','dhole',g,bevel=0)
    if not door: [cube((x,f-.12,1.62),(.93,.08,3.1),'PkWood','leafd',g,bevel=.02) for x in(-.49,.49)]; [ball((x,f-.20,1.55),.11,'PkS','knob',g,12) for x in(-.13,.13)]
    else: [cube((x,f-.55,1.62),(.08,.93,3.1),'PkWood','leafd',g,bevel=.02) for x in(-1.0,1.0)]
    def win(c,ax,key=None):
        x,y=c; s=(1.5,.16,2.3) if ax=='y' else (.16,1.5,2.3); t=tuple(a*.84 if a>1 else a for a in s); d=V((0,-.06,0)) if ax=='y' else V((math.copysign(.06,x),0,0)); cube((x,y,2.3),s,'PkPaper','wfr',g,bevel=.02); cube(tuple(V((x,y,2.3))+d),t,'PkK','pane',g,bevel=0)
        if key is None: cube(tuple(V((x,y,2.3))+d*1.8),(.07,.16,1.95) if ax=='y' else (.16,.07,1.95),'PkPaper','wbar',g,bevel=0); cube(tuple(V((x,y,2.3))+d*1.8),(1.26,.16,.07) if ax=='y' else (.16,1.26,.07),'PkPaper','wbar',g,bevel=0)
        cube((x,y,1.10) if ax=='y' else (x,y,1.10),(1.8,.5,.13) if ax=='y' else (.5,1.8,.13),'PkPaper','wsill',g,bevel=.01)
    for x in(-3.3,3.3): win((x,f),'y')
    for y in(-2.3,.3,2.9): win((-W/2,y),'x',1 if y==.3 else None); win((W/2,y),'x')
    PL['window']=tuple(R.matrix_world@B@V((-W/2-.1,.3,2.0))); PL['door']=tuple(R.matrix_world@B@V((0,f-.2,1.4)))
    if not pose:
        for x in(-4.4,-1.75,1.75,4.4): y=-D/2-.35; slab((x,y,.10),(1.05,1.05,.20),g); fluted((x,y,.20),(x,y,H-.16),.44,.36,g); slab((x,y,H-.08),(1.0,1.0,.16),g)
        return R,PL
    for i,((hx,hy),(fy,fz,pit)) in enumerate(zip(HIPS,LG)):
        h=(B@V((hx,hy,-.22))); K,f_=leg(tuple(h) if pose!='sat' else (h.x,h.y-.9,.45),(h.x*1.02,h.y-.9*(pose=='sat')+fy,fz),R,(0,0,1) if pose=='sat' else (0,-1,.1),pit,only='thigh' if noodle==i or only==i else None); PL['knee'].append(tuple(R.matrix_world@K)); PL['foot'].append(tuple(R.matrix_world@f_))
    return R,PL
def noodleleg(PL,i,n=46,floor=.02,seed=2,rad=.036):
    """from the knee down it is spaghetti, and it drags"""
    k=V(PL['knee'][i]); f=V(PL['foot'][i]); PK.drape(tuple(k+V((0,0,-.05))),tuple((k+f)/2+V((0,0,.1))),(f.x,f.y,floor+.05),n,rad,.20,seed,arc=.05); ball(tuple(k),(.8,.8,.5),'PkPaper','knee')
# ------------------------------------------------------------------ inside
CT=1.08; CX=1.35; BX=(-3.2,4.35,3.35)      # height and place of the counter; the board
def hall(price='$10.00',down=0,wall=1,empty=0,rope=1,vault_=1,big=1.):
    x0,x1,y0,y1=-9,8.4,-9,4.6; LO.flat(-16,-12,14,y1,0,'PkPaper','ground')
    for i in range(-14,13):
        for j in range(-10,5):
            if (i+j)%2==0: LO.flat(i,j,i+1,min(j+1,y1),.002,'TnWall','chequer')
    if wall:
        cube((-1,y1+.1,3.2),(30,.2,6.4),'HsPapA','bwall',bevel=0); cube((-1,y1-.03,.55),(30,.1,1.1),'PkK','dado',bevel=0); cube((-1,y1-.05,1.12),(30,.14,.08),'PkPaper','rail',bevel=0); cube((-1,y1-.2,5.5),(30,.5,.35),'PkPaper','corn',bevel=.02)
        for x in(-9.6,-6.4,.1,6.6): fluted((x,y1-.25,.2),(x,y1-.25,5.3),.24,.20,None,'pilaster',24); slab((x,y1-.25,.10),(.66,.5,.2),None); slab((x,y1-.25,5.25),(.62,.5,.16),None)
        ticker(price,down)
        if vault_: vault((4.0,y1-.1,2.0))
    counter(); rope and ropes()
def counter():
    cube((CX,.2,CT/2-.03),(.72,5.6,CT-.06),'PkWood','counter',bevel=.02); cube((CX,.2,CT-.02),(.90,5.8,.07),'PkK','ctop',bevel=.01); [cube((CX-.37,y,.52),(.03,.72,.68),'PkPaper','cpan',bevel=.01) for y in(-2.1,-1.18,1.58,2.5,.2)]
    for y in(-.62,.98,1.75,2.95): rods([((CX+.06,y,CT),(CX+.06,y,2.35),.028)],'PkS','post',10)
    cube((CX+.06,1.17,2.40),(.14,3.66,.10),'PkWood','cbeam',bevel=.01)
    for a,b in((.98,1.75),(1.75,2.95)): rods([((CX+.06,a+(b-a)*i/6,CT),(CX+.06,a+(b-a)*i/6,2.35),.009) for i in range(1,6)],'PkS','grille',6)
def ropes(x=-.9,y=-1.1,n=3,d=1.45):
    P=[(x-i*d,y) for i in range(n)]
    for a,b in P: rods([((a,b,0),(a,b,.95),.025),((a,b,0),(a,b,.03),.16)],'PkS','rpost',14); ball((a,b,.98),.085,'PkS','rpost',seg=14)
    for (a,b),(c,d_) in zip(P,P[1:]): Q=[V((a+(c-a)*t,b,.90-.24*(1-(2*t-1)**2))) for t in np.linspace(0,1,14)]; rods([(tuple(p),tuple(q),.024) for p,q in zip(Q,Q[1:])],'PkR','velvet',10)
def ticker(price,down=0,at=BX,k=1.,name='BURGERS',sub=None,M=None):
    """the board: what one burger is worth"""
    g=root('tick',(M or Tr(at))@S(k)); cube((0,0,1.05),(4.9,.14,2.3),'PkK','tkb',g,bevel=.03); cube((0,-.06,2.28),(5.1,.12,.10),'PkS','tkf',g,bevel=0); cube((0,-.06,-.14),(5.1,.12,.10),'PkS','tkf',g,bevel=0)
    words(name,(-2.25 if down else 0,-.08,1.78),.50,'LtW',parent=g,align='LEFT' if down else 'CENTER'); words(price,(0,-.08,.72),1.16 if len(price)<7 else 1.02,'LtW',parent=g)
    if down: base.mesh('tarrow',[(x+1.72,-.08,z+1.78) for x,z in((-.10,.26),(.10,.26),(.10,-.02),(.30,-.02),(0,-.30),(-.30,-.02),(-.10,-.02))],[tuple(range(7))],m('PkR'),False,g)
    return g
def vault(at,open_=0,r=1.45):
    g=root('vault',Tr(at)); ring=lambda R_,y,t,mt,n='vring':rods([((0,y,0),(0,y+t,0),R_)],mt,n,64,g)
    ring(r+.22,-.06,.14,'PkS'); ring(r,-.10,.10,'PkK'); 
    if not open_:
        ring(r-.07,-.26,.18,'PkS','vdoor'); ring(r-.34,-.32,.08,'PkPaper','vdoor'); [ball(((r-.20)*math.cos(a),-.30,(r-.20)*math.sin(a)),(.13,.10,.13),'PkK','vbolt',g,14) for a in np.linspace(0,2*pi,13)[:-1]]
        rods([((.50*math.cos(a),-.48,.50*math.sin(a)),(-.50*math.cos(a),-.48,-.50*math.sin(a)),.03) for a in(.3,.3+pi/3,.3+2*pi/3)]+[((0,-.50,0),(0,-.30,0),.10)],'PkK','vwheel',12,g); [ball((.52*math.cos(a+.3),-.48,.52*math.sin(a+.3)),.11,'PkK','vknob',g,12) for a in np.linspace(0,2*pi,7)[:-1]]
    return g
_B=[None]
def burgers(P,k=1.9,seed=1,parent=None,spin=1):
    """P: places, or (place, rotation). One mesh for all of them"""
    import food as FD
    r=random.Random(seed); O=[]
    for p in P:
        q=Rz(r.uniform(0,360) if spin else 90)
        if len(p)==2: p,q=p[0],p[1]
        o=FD.burger(True) if not O else bpy.data.objects.new('burgerN',O[0].data)
        if O: bpy.context.scene.collection.objects.link(o)
        o.matrix_world=Tr(p)@q@S(k); O.append(o)
        if parent: o.parent=parent
    return O
def wall400(x0=-2.1,y=0.,z=0.,nx=20,nz=20,k=1.9,dx=.222,dz=.187):
    """exactly four hundred"""
    return burgers([((x0+i*dx,y,z+j*dz),Rz(90)) for j in range(nz) for i in range(nx)],k)
def cashtray(at): cube((at[0],at[1],at[2]),(.34,.46,.02),'PkS','tray',bevel=.005)
def stamp(M,k=1.): g=root('stamp',M@S(k)); cube((0,0,.02),(.12,.07,.04),'PkK','stb',g,bevel=.005); rods([((0,0,.04),(0,0,.12),.016)],'PkWood','stn',14,g); ball((0,0,.135),.055,'PkWood','stk',g,16); return g
def slip(M,t='-$4,000',k=1.):
    g=root('slip',M@S(k)); cube((0,0,0),(.42,.005,.28),'PkPaper','slipp',g,bevel=0); words(t,(0,-.005,-.02),.088,'PkInkR',parent=g,depth=.0004); rods([((-.15,-.004,.085),(.15,-.004,.085),.004),((-.15,-.004,-.095),(.08,-.004,-.095),.003)],'PkK','slipl',5,g); return g
# ------------------------------------------------------------------ out of town
def country(road=1,hills=1,trees=1,grass='HsGrass'):
    LO.flat(-200,-80,200,160,-.02,grass,'grass'); road and LO.flat(-200,-1.8,200,1.6,0,'HsPath','road')
    if hills:
        for i,(x,y,w,h) in enumerate(((-46,95,60,9),(20,110,80,13),(75,92,50,8),(-95,105,60,12))): ball((x,y,-1),(w*1.3,30,h*2),grass,'hill',seg=48)
    if trees: [HO.tree(a,k) for a,k in(((-13,13),1.5),((-17,17),1.9),((15,18),1.7),((21,14),1.4),((9,26),1.6))]
    for i in range(-8,9): rods([((i*4.,4.2,0),(i*4.,4.2,1.1),.06)],'HsWood','fpost',8)
    rods([((-34,4.2,z),(34,4.2,z),.025) for z in(.5,.95)],'HsWood','frail',6)
