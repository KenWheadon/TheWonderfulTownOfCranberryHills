"""The set of AN ARM AND A LEG: Pancake Man's little blue house (it moves), the lawn, the hole and its water, the rate board, Nelson's table, the giant spatula, and the kitchen seen from inside (it turns).
Metres; +X right, +Y away from the camera, Z up. The house stands at (0,4.8,0) with its front door at y=3, facing -Y."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, lrset as LR
from base import mat, link, box, boxes, lathe, tube, mesh, empty
from setpieces import text
V=Vector; pi=math.pi; T=Matrix.Translation; RO=Matrix.Rotation
HOME=V((0,4.8,0)); W2,D2,WH=2.3,1.8,2.8; RIDGE=4.35; EAVE=.35; HOLE=(2.95,2.45)      # half width, half depth, wall height, ridge; half size of the hole
DOORW,DOORH=.56,2.32
FLIPPED=T(HOME+V((0,0,WH)))@RO(pi,4,'Y')      # upside down, the roof in the hole like a cork
def pick(o,p): o.parent=p; return o
def jug(M=None):
    s=mat('JugSyr',(.165,.040,.004),.05,Coat_Weight=1.,Specular_IOR_Level=.8); g=mat('JugLid',(.70,.70,.72),.25,1.); L=[lathe([(0,0),(.050,0),(.058,.02),(.056,.11),(.036,.155),(.030,.17)],s,28,'jug'),lathe([(.033,.168),(.035,.20),(.012,.212),(0,.213)],g,28,'juglid'),tube([(.052,0,.05),(.095,0,.07),(.095,0,.13),(.048,0,.145)],.008,g,8)]; return base.joined(L,'jug')
def candle():
    w=mat('Wax',(.90,.86,.76),.4,Subsurface_Weight=.3); g=mat('Brass',(.85,.62,.22),.25,1.); f=mat('Flame',(1.,.62,.15),.5,emit=9.); return base.joined([lathe([(0,0),(.055,0),(.055,.012),(.018,.02),(.016,.10),(.022,.11),(0,.11)],g,24,'stick'),lathe([(0,.10),(.012,.10),(.012,.30),(0,.305)],w,16,'wax'),lathe([(0,.31),(.009,.325),(.007,.345),(0,.375)],f,12,'flame')],'candle')
def glass():
    g=mat('Wine',(.35,.01,.03),.05,Coat_Weight=1.); c=mat('Gls',(.80,.86,.90),.05,Coat_Weight=1.); return base.joined([lathe([(0,0),(.036,0),(.004,.010),(.004,.09),(.034,.12),(.040,.16)],c,24,'gl',cap=False),lathe([(.0345,.121),(.0405,.150),(0,.150)],g,24,'wn',cap=False)],'glass')
def rose():
    g=mat('Stem',(.06,.20,.05),.6); r=mat('RoseP',(.62,.02,.04),.55); c=mat('Vase',(.80,.82,.86),.12,Coat_Weight=.8); L=[lathe([(0,0),(.028,0),(.032,.05),(.014,.12),(.018,.14)],c,20,'vase',cap=False),tube([(0,0,.06),(.006,0,.22),(0,.004,.30)],.004,g,6)]
    for i in range(3): L.append(lathe([(0,.292),(.016+.007*i,.300),(.024+.008*i,.325+.004*i),(.020+.008*i,.343-.006*i)],r,14,'petal',cap=False))
    return base.joined(L,'rose')
def fork_big(): import diner as D; return D.fork()
TX,TY,TH=4.02,1.35,.74      # Nelson's table
def table(level=0,wet=False):
    """Nelson's garden table. It gets a little nicer every time we look: 0 plate, 1 syrup, 2 candle, 3 wine, 4 rose"""
    e=empty('table',(TX,TY,0)); w=mat('TblW',(.86,.85,.80),.45); cl=mat('Cloth',(.80,.10,.09),.8); wh=mat('ClothW',(.90,.89,.85),.8)
    box((-.36,-.44,TH-.03),(.36,.44,TH),w,'top',.01,e); boxes([((x-.02,y-.02,0),(x+.02,y+.02,TH-.03)) for x in(-.31,.31) for y in(-.38,.38)],w,'legs',.004,e)
    n=9; q=.72/n; boxes([((-.37+i*.74/n,-.45+j*.10,TH),(-.37+(i+1)*.74/n,-.45+(j+1)*.10,TH+.004),(i+j)%2) for i in range(n) for j in range(9)]+[((-.374,-.45+j*.10,TH-.16),(-.37,-.45+(j+1)*.10,TH+.004),j%2) for j in range(9)]+[((-.37+i*.74/n,-.454,TH-.16),(-.37+(i+1)*.74/n,-.45,TH+.004),i%2) for i in range(n)],[cl,wh],'cloth',0,e)
    import diner as D; p=D.plate(.150); p.parent=e; p.location=(.10,0,TH+.006); k=D.knife(); k.parent=e; k.location=(.10,-.19,TH+.012); k.rotation_euler=(pi/2,0,-pi/2)
    for l,(mk,at,s) in enumerate(((jug,(.20,-.37,TH+.004),1.25),(candle,(-.22,-.08,TH+.004),1.15),(glass,(-.14,.26,TH+.004),1.25),(rose,(-.24,.12,TH+.004),1.15))):
        if level>l: o=mk(); o.parent=e; o.location=at; o.scale=(s,)*3
    c=mat('ChairW',(.86,.85,.80),.45); q=empty('chair',(TX+.62,TY,0)); boxes([((-.21,-.21,.45),(.21,.21,.49)),((.17,-.21,.45),(.21,-.17,.98)),((.17,.17,.45),(.21,.21,.98))]+[((.175,-.206,z),(.204,.206,z+.07)) for z in(.62,.75,.89)]+[((x-.02,y-.02,0),(x+.02,y+.02,.46)) for x in(-.18,.18) for y in(-.18,.18)],c,'chairb',.006,q); return e
def fence():
    w=mat('Fence',(.90,.90,.86),.6); I=[]; r=random.Random(2); P=[];F=[]
    def pk(x,y,h,al):
        k=len(P); a=.040; th=.012
        for s in(-1,1):
            for u,z in((-a,0),(a,0),(a,h-.05),(0,h),(-a,h-.05)): P.append((x+(s*th if al=='y' else u),y+(u if al=='y' else s*th),z))
        F.extend([(k,k+1,k+2,k+3,k+4),(k+9,k+8,k+7,k+6,k+5)]+[(k+i,k+5+i,k+5+(i+1)%5,k+(i+1)%5) for i in range(5)])
    for y in np.arange(-3.0,10.8,.135): pk(3.12,y,.80+r.uniform(-.01,.01),'y')
    for x in np.arange(-9.5,13,.135): pk(x,10.9,.95,'x')
    boxes([((3.13,-3.05,z),(3.17,10.8,z+.06)) for z in(.20,.56)]+[((-9.5,10.91,z),(13,10.95,z+.06)) for z in(.22,.66)],w,'rails'); return mesh('pickets',P,F,w,False)
def patch(x0,x1,y0,y1,z,m,name='g'): return box((x0,y0,z-.06),(x1,y1,z),m,name)
def ground(state):
    """state: 'house' = the house stands there, 'dirt' = it has just left, 'hole' = water where it was"""
    g=LR.base.texmat('Lawn','sparse_grass',3.2,(1.7,2.2,.75),bump=.4); hx,hy=HOLE; x,y=HOME.x,HOME.y
    for a in((-30,x-hx,-4.2,30),(x+hx,30,-4.2,30),(x-hx,x+hx,-4.2,y-hy),(x-hx,x+hx,y+hy,30)): patch(*a,0,g)
    d=mat('Dirt',(.115,.065,.035),.95)
    if state!='hole': patch(x-hx,x+hx,y-hy,y+hy,0,g); box((x-W2,y-D2,-.02),(x+W2,y+D2,.006),d,'dirt') if state=='dirt' else None
    else: boxes([((x-hx-.02,y-hy-.02,-6),(x-hx,y+hy,-.012)),((x+hx,y-hy,-6),(x+hx+.02,y+hy,-.012)),((x-hx,y+hy,-6),(x+hx,y+hy+.02,-.012)),((x-hx,y-hy-.02,-6),(x+hx,y-hy,-.012)),((x-hx,y-hy,-6),(x+hx,y+hy,-5.9))],d,'pit')
    p=mat('Path',(.62,.58,.52),.85); r=random.Random(3)
    for i in range(9): w=r.uniform(.40,.48); yy=2.35-.74*i; o=box((-w+r.uniform(-.05,.05),yy-.31,-.03),(w,yy+.31,.014),p,'slab',.02)
    a=mat('Road',(.16,.16,.17),.9); box((-30,-12,-.14),(30,-4.35,-.10),a,'road'); box((-30,-4.35,-.2),(30,-4.2,.02),mat('Kerb',(.60,.58,.54),.8),'kerb')
    T_=LR.asset('grass'); rg=random.Random(7); n=0
    while n<760:
        gx,gy=rg.uniform(-9,10),rg.uniform(-4.1,10.8)
        if abs(gx)<.62 and gy<3.0 and gy>-4.2: continue
        if abs(gx-x)<hx+.05 and abs(gy-y)<hy+.05: continue
        if rg.random()>.35 and not(abs(gx-3.12)<.22 or abs(abs(gx-x)-hx)<.3 or abs(abs(gy-y)-hy)<.3): n+=.25; continue
        o=link(bpy.data.objects.new('tuft',rg.choice(T_).data)); o.location=(gx,gy,-.01); o.rotation_euler=(0,0,rg.uniform(0,6.28)); s=rg.uniform(.35,.75); o.scale=(s,s,s*.85); n+=1
    for (tx,ty,s,k) in((-8.2,8.2,1.0,0),(8.9,8.4,1.05,1),(6.6,13.6,1.2,0),(-4.4,14.5,1.3,1),(12.5,3,1.1,0),(-12.,1.5,1.2,0)):
        o=link(bpy.data.objects.new('tr',LR.asset('tree_small_02' if k==0 else 'island_tree_02')[0].data)); o.location=(tx,ty,0); o.scale=(s,)*3; o.rotation_euler=(0,0,tx)
    S=LR.asset('shrub')
    for (sx,sy,s) in((-6.,10.2,1.6),(-5.0,10.3,1.3),(5.2,10.2,1.5),(6.5,10.3,1.2),(9.,10.1,1.7),(-8.8,10.2,1.5),(7.6,4.4,1.2),(-9.,5,1.4)): o=link(bpy.data.objects.new('sh',S[int(s*10)%4].data)); o.location=(sx,sy,0); o.scale=(s,)*3
    # the houses over the road and behind
    ro=mat('NbR',(.22,.12,.09),.8); wd=mat('NbW',(.16,.22,.30),.2); 
    for i,(cx,cy,c) in enumerate(((-9.5,19,(.80,.62,.42)),(1.8,20,(.72,.44,.36)),(12.,19,(.56,.66,.52)),(-20,20,(.62,.52,.66)),(22,19.5,(.82,.76,.58)))):
        m=mat('Nb%d'%i,c,.85); box((cx-3,cy-2.4,0),(cx+3,cy+2.4,3),m,'nb'); mesh('nbr',[(cx-3.4,cy-2.9,2.9),(cx+3.4,cy-2.9,2.9),(cx+3.4,cy+2.9,2.9),(cx-3.4,cy+2.9,2.9),(cx-3.4,cy,4.9),(cx+3.4,cy,4.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],ro,False); boxes([((cx+q-.5,cy-2.44,1.),(cx+q+.5,cy-2.40,2.2)) for q in(-1.8,1.8)]+[((cx-.45,cy-2.44,0),(cx+.45,cy-2.40,2.1))],wd,'nbw')
def house():
    """everything hangs on one empty, so key the empty. its child 'leaf' is the door (turn it round Z), KNOB its handle in house coordinates"""
    h=empty('house'); h.rotation_mode='QUATERNION'; wl=mat('HsWall',(.32,.58,.74),.7); tr=mat('HsTrim',(.93,.92,.87),.5); rf=mat('HsRoof',(.50,.085,.055),.7); rf2=mat('HsRoof2',(.40,.065,.045),.75); gl=mat('HsGlass',(.10,.17,.23),.06,Coat_Weight=1.); cu=mat('HsCurt',(.92,.78,.42),.85); br=mat('Brick',(.42,.15,.10),.85); hl=mat('Hall',(.55,.36,.20),.8); fl=mat('HallF',(.24,.12,.06),.5); dk=mat('HsBase',(.40,.38,.36),.9)
    w,d,H=W2,D2,WH; a=DOORW; e_=.004; I=[((-w+e_,-d,0),(-a,-d+.10,H)),((a,-d,0),(w-e_,-d+.10,H)),((-a,-d,DOORH),(a,-d+.10,H)),((-w+e_,d-.10,0),(w-e_,d,H)),((-w,-d+e_,0),(-w+.10,d-e_,H)),((w-.10,-d+e_,0),(w,d-e_,H))]
    boxes(I,wl,'walls',0,h); boxes([((-w,-d-.018,.18+.20*i),(-a-.09,-d,.19+.20*i)) for i in range(13)]+[((a+.09,-d-.018,.18+.20*i),(w,-d,.19+.20*i)) for i in range(13)]+[((s*w-.018 if s<0 else w,-d,.18+.20*i),(s*w if s<0 else w+.018,d,.19+.20*i)) for s in(-1,1) for i in range(13)],wl,'boards',0,h)
    for y in(-d,d-.10): mesh('gable',[(-w,y,H),(w,y,H),(0,y,RIDGE),(-w,y+.10,H),(w,y+.10,H),(0,y+.10,RIDGE)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],wl,False,h)
    boxes([((-w-.02,-d-.03,0),(w+.02,d+.03,.14)),((-w,-d,-.10),(w,d,0))],dk,'base',.01,h); boxes([((s*w-.05,-d-.03,.14),(s*w+.05,-d+.05,H)) for s in(-1,1)]+[((-a-.10,-d-.035,.0),(-a,-d+.02,DOORH+.10)),((a,-d-.035,0),(a+.10,-d+.02,DOORH+.10)),((-a,-d-.035,DOORH),(a,-d+.02,DOORH+.10))],tr,'trim',.006,h)
    # roof: rows of shingles on two slopes
    L=math.hypot(w+EAVE,(RIDGE-H)*(w+EAVE)/w); an=math.atan2(RIDGE-H,w)
    for s in(-1,1):
        R=T((0,0,RIDGE+.03))@RO(s*an,4,'Y'); I=[]; n=11; r=random.Random(s+5)
        for i in range(n):
            u0,u1=L*i/n,L*(i+1)/n+.03; y=-d-EAVE; j=0
            while y<d+EAVE-.02: k=min(d+EAVE,y+r.uniform(.24,.40)); I.append(((s*u0,y+.004,.00+.0*i),(s*u1,k-.004,.055+.018*((i+j)%2)+.02),(j*7+i*3)%5==0)); y=k; j+=1
        o=boxes(I,[rf,rf2],'roof',0,h); o.matrix_local=R; o=boxes([((0,-d-EAVE,-.05),(s*L,d+EAVE,.0))],tr,'soffit',0,h); o.matrix_local=R
    boxes([((.95,.30,3.0),(1.45,.80,4.95))],br,'chim',.01,h); boxes([((.90,.25,4.86),(1.50,.85,4.98)),((1.05,.40,4.98),(1.35,.70,5.12))],dk,'chimt',.01,h); boxes([((.944,.296,3.0+.16*i),(1.456,.804,3.012+.16*i)) for i in range(12)],mat('Mortar',(.62,.58,.52),.9),'mort',0,h)
    # windows: frame, glass, curtains, a flower box
    for cx in(-1.42,1.42):
        boxes([((cx-.503,-d-.053,z),(cx+.503,-d-.004,z+.083)) for z in(.919,2.018)]+[((cx+q-.04,-d-.05,.92),(cx+q+.04,-d-.005,2.10)) for q in(-.46,.46)]+[((cx-.02,-d-.045,1.0),(cx+.02,-d-.01,2.02)),((cx-.42,-d-.042,1.50),(cx+.42,-d-.008,1.535))],tr,'win',.004,h); boxes([((cx-.42,-d-.022,1.0),(cx+.42,-d-.012,2.02))],gl,'glass',0,h); boxes([((cx+s*.42-.20*(s>0),-d-.028,1.0),(cx+s*.42+.20*(s<0),-d-.023,2.02)) for s in(-1,1)],cu,'curt',0,h)
        boxes([((cx-.50,-d-.24,.74),(cx+.50,-d-.05,.92))],mat('BoxW%d'%(cx>0),(.50,.085,.055),.6),'fbox',.008,h); r=np.random.default_rng(int(cx*10)%7); p=r.uniform((cx-.46,-d-.23,.92),(cx+.46,-d-.07,1.06),(160,3)); o=LR.leaves(p,.045,LR.leafmat('LeafA',(.030,.070,.012),(.115,.165,.030)),4,'lv'); o.parent=h; p=r.uniform((cx-.46,-d-.24,1.0),(cx+.46,-d-.08,1.12),(38,3)); o=LR.leaves(p,.035,mat('Pet%d'%(cx>0),(.95,.70,.12),.6),5,'fl'); o.parent=h
    # the hall behind the door
    boxes([((-a-.35,-d+.10,-.0),(a+.35,-.2,.02),1),((-a-.40,-d+.10,0),(-a-.35,-.2,H-.05),0),((a+.35,-d+.10,0),(a+.40,-.2,H-.05),0),((-a-.4,-.22,0),(a+.4,-.18,H-.05),0),((-a-.4,-d+.1,H-.06),(a+.4,-.2,H-.02),0)],[hl,fl],'hall',0,h); boxes([((-.28,-.25,1.35),(.28,-.22,1.85))],tr,'pic',.01,h); boxes([((-.22,-.262,1.41),(.22,-.25,1.79))],mat('PicIn',(.86,.60,.20),.6),'pic2',0,h)
    boxes([((-.62,-d-.42,-.0),(.62,-d-.03,.10))],dk,'step',.012,h)
    lf=empty('leaf'); lf.parent=h; lf.location=(-a,-d+.03,0); lf.rotation_mode='XYZ'; rd=mat('Door',(.62,.055,.045),.32,Coat_Weight=.5); bs=mat('Knob',(.95,.70,.25),.18,1.); boxes([((.005,-.035,.02),(2*a-.005,.015,DOORH-.01))],rd,'door',.004,lf); boxes([((.12,-.050,z0),(2*a-.12,-.034,z1)) for z0,z1 in((.18,.95),(1.18,2.12))],mat('Door2',(.50,.04,.035),.35,Coat_Weight=.5),'pan',.012,lf); k=lathe([(0,0),(.030,0),(.030,.008),(.012,.012),(.012,.045),(.034,.062),(.040,.085),(.030,.108),(0,.116)],bs,24,'knob',lf); k.location=(2*a-.12,-.035,1.05); k.rotation_euler=(pi/2,0,0)
    # what a house has underneath
    cp=mat('Copper',(.70,.32,.16),.35,1.); gy=mat('Pipe',(.35,.36,.38),.5,.5)
    for q,(x,y,m,r) in enumerate(((-1.2,.4,cp,.035),(.3,-.6,gy,.07),(1.5,.7,cp,.03))): o=tube([(x,y,-.05),(x+.02,y,-.35),(x+.10,y+.04,-.55),(x+.22,y+.02,-.62)],r,m,12,'pipe',h)
    return h
KNOB=V((DOORW-.12,-D2-.10,1.05))
def board(at=(-3.75,-.55,0),turn=18):
    """the rate board: three numbers on cards that spin round a rod, like at a petrol station. b.card(t0,a,b) -> object to key about X"""
    e=empty('board',at,turn); r=mat('BdR',(.05,.18,.12),.4,Coat_Weight=.4); w=mat('BdW',(.93,.90,.80),.5); g=mat('BdG',(.95,.66,.20),.22,1.); k=mat('BdK',(.02,.02,.02),.5)
    boxes([((x-.05,-.03,0),(x+.05,.07,2.5)) for x in(-.72,.72)],g,'posts',.008,e); boxes([((-.68,0,1.72),(.68,.05,2.45)),((-.68,0,.62),(.68,.05,.78))],r,'bd',.01,e); boxes([((-.74,-.02,2.45),(.74,.07,2.52)),((-.70,-.01,1.70),(.70,.055,1.725)),((-.70,-.01,.775),(.70,.055,.80))],g,'bdt',.006,e)
    for s,z,sz in(("TODAY'S",2.28,.17),("RATE",1.98,.30)): t=text(s,(0,-.012,z),sz,w); t.parent=e
    t=text('MORTGAGES',(0,-.012,.70),.115,w); t.parent=e; return e
def card(b,front,back,ax=1.25):
    """a big number card on the board's rod; front shows at angle 0, back at 180 degrees"""
    c=empty('card'); c.parent=b; c.location=(0,.02,ax); c.rotation_mode='XYZ'; w=mat('CdW',(.95,.93,.86),.5); k=mat('CdK',(.55,.03,.02),.5); boxes([((-.60,-.012,-.40),(.60,.012,.40))],w,'cd',.004,c)
    t=text(front,(0,-.016,0),.66,k); t.parent=c; t=text(back,(0,.016,0),.66,k); t.parent=c; t.rotation_euler=(-pi/2,0,0); return c
def spatula():
    """a spatula for turning houses. Origin where the blade meets the handle, blade along +X, handle along -X and up"""
    e=empty('spatula'); e.rotation_mode='QUATERNION'; s=mat('Steel',(.62,.63,.66),.22,1.); k=mat('Grip',(.02,.02,.022),.45); L,hw=4.9,1.75; I=[((0,-hw,-.03),(.55,hw,.03)),((L-.5,-hw,-.03),(L,hw,.03))]+[((.5,y-.20,-.03),(L-.45,y+.20,.03)) for y in np.linspace(-hw+.2,hw-.2,5)]
    boxes(I,s,'blade',.02,e); tube([(.10,0,.0),(-.5,0,.05),(-1.0,0,.20),(-2.4,0,.55)],.055,s,14,'neck',e); tube([(-2.2,0,.50),(-2.35,0,.54),(-4.3,0,1.02),(-4.42,0,1.05)],[.05,.095,.105,.06],k,18,'handle',e); return e
class Water:
    """the pond in the hole; amp(t) how rough"""
    def __init__(s,amp=lambda t:.03,z=-.10,off=None):
        hx,hy=HOLE; n,m=70,58; x=np.linspace(HOME.x-hx,HOME.x+hx,n); y=np.linspace(HOME.y-hy,HOME.y+hy,m); s.X,s.Y=np.meshgrid(x,y,indexing='ij'); s.amp=amp; s.z=z; s.off=off or (lambda t:0.)
        w=mat('Pond',(.035,.20,.26),.04,Coat_Weight=1.,Specular_IOR_Level=.8); s.o=mesh('pond',np.stack([s.X,s.Y,0*s.X+z],-1).reshape(-1,3),[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n-1) for j in range(m-1)],w)
    def set(s,t):
        a=s.amp(t); X,Y=s.X,s.Y; d=np.hypot(X-HOME.x,Y-HOME.y); z=s.z+s.off(t)+a*(np.sin(d*5.2-t*8)*.8+.5*np.sin(X*3.1+Y*2.2+t*4.3)+.35*np.sin(X*6.3-Y*4.4-t*6)); s.o.data.vertices.foreach_set('co',np.stack([X,Y,z],-1).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
_ico=None
def ico():
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); q=bpy.context.object; v=np.array([p.co for p in q.data.vertices]); f=[tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q); return v,f
def drops_mat(): return mat('Drop',(.45,.66,.78),.05,Coat_Weight=1.,emit=.06)
class Spray:
    """drops thrown from src(k) at times t0(k); all numpy. p0,v0: (n,3), t0: (n,), size (n,)"""
    def __init__(s,p0,v0,t0,size,m=None,g=9.8,floor=None,life=9.,drag=0.,stretch=.0,name='spray'):
        s.v,s.f=ico(); s.p,s.u,s.t0,s.sz=np.asarray(p0,float),np.asarray(v0,float),np.asarray(t0,float),np.asarray(size,float); s.g,s.fl,s.life=g,floor,life; K=len(s.v); n=len(s.p); s.o=mesh(name,np.zeros((n*K,3))-50,[tuple(i*K+j for j in t) for i in range(n) for t in s.f],m or drops_mat())
    def set(s,t):
        u=np.maximum(0,t-s.t0)[:,None]; P=s.p+s.u*u; P[:,2]-=.5*s.g*u[:,0]**2; on=(t>=s.t0)&(u[:,0]<s.life)
        if s.fl is not None: on&=(P[:,2]>s.fl)|(u[:,0]<.05)
        z=np.where(on,s.sz,0); vz=np.stack([s.u[:,0],s.u[:,1],s.u[:,2]-s.g*u[:,0]],1); sp=np.linalg.norm(vz,axis=1,keepdims=True)+1e-6; d=vz/sp; st=1+np.minimum(1.6,sp[:,0]*.16); B=s.v[None]*z[:,None,None]; al=(B*d[:,None]).sum(-1,keepdims=True); B=B+al*d[:,None]*(st-1)[:,None,None]; s.o.data.vertices.foreach_set('co',(B+P[:,None]).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
class Crown:
    """the sheet of water that stands up round a big splash"""
    def __init__(s,at,t0,r0=2.6,v=2.2,h=2.6,dur=1.1,sy=.85):
        s.at,s.t0,s.r0,s.v,s.h,s.dur,s.sy=V(at),t0,r0,v,h,dur,sy; n,m=s.n,s.m=260,14; s.a=np.linspace(0,2*pi,n,endpoint=False); w=mat('Crown',(.62,.84,.92),.05,Coat_Weight=1.,Transmission_Weight=.55,IOR=1.2); s.o=mesh('crown',np.zeros((n*m,3))-50,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)],w); r=np.random.default_rng(3); s.k=sum(np.sin(s.a*q+r.uniform(0,6))*w_ for q,w_ in((5,.30),(9,.22),(17,.20),(31,.16)))
    def set(s,t):
        u=(t-s.t0)/s.dur; on=0<u<1; s.o.hide_render=not on
        if not on: return
        H=s.h*4*u*(1-u)*(1+s.k*.55); j=np.linspace(0,1,s.m)[None]; R=s.r0+s.v*u*s.dur*(.35+.9*j**1.6); z=np.maximum(-.1,H[:,None]*j**.8); a=s.a[:,None]; P=np.stack([s.at.x+R*np.cos(a),s.at.y+R*np.sin(a)*s.sy,s.at.z+z],-1); s.o.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
def dust(at,t0,n=260,R=3.2,seed=1,col=(.62,.50,.36),vz=2.2):
    r=np.random.default_rng(seed); a=r.uniform(0,2*pi,n); c,s=np.cos(a),np.sin(a); p=np.stack([at[0]+c*2.5*r.uniform(.9,1.1,n),at[1]+s*2.0*r.uniform(.9,1.1,n),0*a+.05],1); v=np.stack([c*r.uniform(.8,R,n),s*r.uniform(.8,R,n),r.uniform(.5,vz,n)],1); return Spray(p,v,np.full(n,t0)+r.uniform(0,.08,n),r.uniform(.03,.12,n)**1.0*.9,mat('Dirtb',col,.95),floor=-.05,name='clods')
def sign(lines=('FOR SALE','AN ARM','AND A LEG')):
    e=empty('sign'); e.rotation_mode='QUATERNION'; wd=mat('SgP',(.30,.19,.10),.8); w=mat('SgW',(.94,.91,.82),.6); k=mat('SgK',(.55,.03,.02),.55); k2=mat('SgK2',(.03,.03,.03),.55); box((-.045,.0,0),(.045,.05,1.75),wd,'pst',.006,e); box((-.62,-.03,.86),(.62,.0,1.76),w,'bd',.008,e)
    for s,z,sz,m in((lines[0],1.60,.17,k),(lines[1],1.34,.25,k2),(lines[2],1.06,.215,k2)): t=text(s,(0,-.036,z),sz,m); t.parent=e
    return e
def out(q,state='house',H=None,level=0,rate=('4%','9%'),spp=3,brd=True,res=(960,540)):
    LR.clear(); sc=LR.sky(res,spp,V((-.45,-.72,.62)).normalized(),4.2,.52,.95); ground(state); fence(); h=house(); h.matrix_world=T(HOME); table(level); b=c=None
    if brd: b=board(); c=card(b,*rate)
    return h,b,c
# ------------------------------------------------------------------ inside
RW,RH,RD=1.75,1.40,1.7      # half width, half height, half depth of the kitchen; its middle is the origin
def fish_scatter(n,seed=2,box_=((-1.6,-1.2,-1.1),(1.6,1.5,1.2)),mk=None):
    import pancakeman as PM; r=random.Random(seed); L=[]
    for i in range(n): o=PM.mackerel(i); L.append((o,V([r.uniform(a,b) for a,b in zip(*box_)]),r.uniform(.25,.6)*r.choice((-1,1)),r.uniform(0,6.28)))
    return L
def kitchen(wet=True):
    """one room on one empty, which can be turned. Open towards the camera. The window is in the back wall"""
    e=empty('room'); e.rotation_mode='QUATERNION'; w,h,d=RW,RH,RD; wl=mat('KWall',(.90,.72,.40),.8); wl2=mat('KDado',(.36,.55,.60),.6); fl=mat('KF1',(.80,.77,.70),.4); f2=mat('KF2',(.28,.13,.10),.4); tr=mat('KTrim',(.92,.90,.84),.5); cl=mat('KCeil',(.88,.86,.80),.9)
    wx,wz0,wz1=.62,-.15,.85      # window
    boxes([((-w,d,-h),(-wx,d+.08,h)),((wx,d,-h),(w,d+.08,h)),((-wx,d,-h),(wx,d+.08,wz0)),((-wx,d,wz1),(wx,d+.08,h)),((-w-.08,-d-1.6,-h),(-w,d+.08,h)),((w,-d-1.6,-h),(w+.08,d+.08,h))],wl,'kw',0,e); boxes([((-w,d-.015,-h),(w,d,-.35)),((-w,-d-1.6,-h),(-w+.015,d,-.35)),((w-.015,-d-1.6,-h),(w,d,-.35))],wl2,'kd',0,e); boxes([((-w,d-.03,-.37),(w,d,-.32)),((-w,-d-1.6,-.37),(-w+.03,d,-.32)),((w-.03,-d-1.6,-.37),(w,d,-.32)),((-w,d-.03,-h),(w,d,-h+.10))],tr,'kt',.004,e)
    n=10; q=2*w/n; boxes([((-w+i*q,-d-1.6+j*q,-h-.05),(-w+(i+1)*q,-d-1.6+(j+1)*q,-h),(i+j)%2) for i in range(n) for j in range(14)],[fl,f2],'kfl',0,e); boxes([((-w,-d-1.6,h),(w,d+.08,h+.06))],cl,'kcl',0,e)
    boxes([((-wx-.07,d-.05,wz0-.07),(wx+.07,d+.03,wz0)),((-wx-.07,d-.05,wz1),(wx+.07,d+.03,wz1+.07)),((-wx-.07,d-.05,wz0),(-wx,d+.03,wz1)),((wx,d-.05,wz0),(wx+.07,d+.03,wz1)),((-.02,d-.02,wz0),(.02,d+.02,wz1)),((-wx,d-.02,.33),(wx,d+.02,.36))],tr,'kwin',.005,e); cu=mat('KCur',(.80,.16,.12),.85); boxes([((s*wx-.05-.16*(s>0),d-.07,wz0-.05),(s*wx+.05+.16*(s<0),d-.055,wz1+.05)) for s in(-1,1)]+[((-wx-.10,d-.075,wz1-.10),(wx+.10,d-.052,wz1+.10))],cu,'kcur',0,e)
    # table and chair are screwed to the floor; so are the cupboards
    wd=mat('KWood',(.34,.17,.08),.4,Coat_Weight=.4); boxes([((-.55,-.35,-h+.70),(.55,.25,-h+.74))]+[((x-.025,y-.025,-h),(x+.025,y+.025,-h+.70)) for x in(-.5,.5) for y in(-.30,.20)],wd,'ktb',.008,e)
    gr=mat('KCup',(.86,.88,.84),.35,Coat_Weight=.4); boxes([((-w,d-.55,-h),(-.85,d-.02,-h+.90)),((.90,d-.62,-h),(w,d-.02,-h+1.75))],gr,'kcup',.015,e); boxes([((-w,d-.57,-h+.90),(-.83,d-.02,-h+.94))],wd,'ktop',.006,e); bs=mat('KBr',(.80,.80,.82),.2,1.); boxes([((.96,d-.65,-h+.75),(.99,d-.62,-h+1.45)),((-1.45,d-.57,-h+.62),(-1.15,d-.555,-h+.645))],bs,'kh',.004,e); boxes([((.90,d-.625,-h+.62),(w,d-.62,-h+.63))],mat('KSm',(.3,.3,.3),.6),'kln',0,e)
    boxes([((-w,d-.26,.45),(-.95,d-.02,.49))],wd,'ksh',.005,e)
    for i,c in enumerate(((.80,.18,.12),(.95,.80,.30),(.25,.45,.55))): o=lathe([(.045,0),(.052,.05),(.052,.13),(.04,.15),(0,.155)],mat('KJar%d'%i,c,.3,Coat_Weight=.5),18,'jar',e); o.location=(-1.55+.22*i,d-.14,.49)
    return e
def lamp():
    """hangs from (0,0,0)"""
    e=empty('lamp'); e.rotation_mode='QUATERNION'; k=mat('LpK',(.02,.02,.02),.5); r=mat('LpR',(.85,.32,.10),.4,Coat_Weight=.4); em=mat('LpE',(1.,.85,.60),.5,emit=14.); tube([(0,0,0),(0,0,-.42)],.006,k,6,'cord',e); lathe([(.03,-.40),(.05,-.43),(.17,-.56),(.175,-.565)],r,30,'shade',e,cap=False); lathe([(0,-.60),(.035,-.575),(.03,-.52),(0,-.50)],em,14,'bulb',e); return e
def inside(q,spp=3,res=(960,540),wet=True):
    LR.clear(); sc=bpy.context.scene; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.20,.55,.70,1) if wet else (.75,.80,.88,1); b.inputs[1].default_value=.55; return kitchen(wet)
