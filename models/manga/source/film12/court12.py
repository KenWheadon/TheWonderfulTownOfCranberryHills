"""Pasta Court, chapter 12: Rug Court (court.py) with another sign, benches that are objects of their own, a jury of meatballs, the exhibits, a list of charges that hides the judge, and the judge without a bench.
Everything he shoots is in THING: pew1..pew5 (one object each) and jbench (a list)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import court as CO, setpieces as S, props as PR, food as FD, spag, noise as NO, mel as ME, gown, folk as FO, crowd as CR, people as Q, actor as X, base
from people import link, mat, prim, cloth, fabric
from motion import rot
V=Vector; pi=math.pi
PEW={1:(-2.05,-2.55),2:(-2.05,-3.45),3:(-2.05,-4.35),4:(2.05,-2.55),5:(2.05,-3.45)}; LONG=2.5      # 1 to 3 on the window side, in the order he shoots them
EX=dict(A=(.95,1.85),B=(1.55,1.85),C=(2.15,1.85),D=(2.75,1.85)); PED=.72
BZ,JZ=CO.BZ,CO.JZ
def pew(i,at=None,turn=0.):
    """a church bench, back towards -Y, somebody sits on it facing +Y"""
    w=mat('PewWood',(.42,.22,.09),.4) if not bpy.data.materials.get('PewWood') else bpy.data.materials['PewWood']; k=mat('PewEnd',(.24,.10,.04),.4) if not bpy.data.materials.get('PewEnd') else bpy.data.materials['PewEnd']; L=[]; h=LONG/2
    b=lambda lo,hi,m,e=.008:L.append(S.box(lo,hi,m,bevel=e))
    b((-h,-.20,.41),(h,.24,.46),w,.012); b((-h,-.25,.50),(h,-.20,.96),w,.01); b((-h-.0,-.275,.96),(h+.0,-.165,1.02),k,.015); b((-h,.17,.33),(h,.20,.41),k)
    for j in range(5): x=-h+.12+(LONG-.24)/5*j; b((x+.03,-.202,.56),(x+(LONG-.24)/5-.03,-.188,.90),k,.004)
    P=[(-.29,0),(.27,0),(.27,.10),(.22,.16),(.22,.44),(.27,.52),(.24,.62),(.10,.66),(-.06,.72),(-.14,.90),(-.14,1.04),(-.20,1.12),(-.29,1.10)]      # the carved ends
    for s in(-1,1):
        x0,x1=sorted((s*h,s*(h+.06))); n=len(P); me=bpy.data.meshes.new('end'); me.from_pydata([(x0,*p) for p in P]+[(x1,*p) for p in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]); me.materials.append(k); L.append(link(bpy.data.objects.new('end',me)))
    bpy.context.view_layer.update(); o=PR.join(L,f'pew{i}'); o.name=f'pew{i}'; 
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data)      # short boards, so that half of one can turn
    for j in range(1,32): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(-h+LONG/32*j,0,0),plane_no=(1,0,0))
    bm.to_mesh(o.data); bm.free(); at=at or PEW[i]; o.matrix_world=Matrix.Translation((*at,at[2]) if len(at)==2 and 0 else (at[0],at[1],at[2] if len(at)>2 else 0))@Matrix.Rotation(turn,4,'Z'); return o
def heap(at,k=1.,seed=3,R=.62,H=.36,floor=0.,**q): return spag.Spag(None,at,-9,R=R*k,H=H*k,floor=floor,still=True,seed=seed,**q)
def pewheap(i): x,y=PEW[i]; return [heap((x-.62,y),1.,i+3),heap((x+.62,y+.05),.92,i+13)]
def exhibit(c,at,face=0.,z=PED):
    """a pile on a stand, its card, and what the person had on. face: which way the card looks, 0 is -Y"""
    M=Matrix.Translation((*at,0))@Matrix.Rotation(face,4,'Z'); w=bpy.data.materials.get('PedW') or mat('PedW',(.80,.78,.72),.6); d=bpy.data.materials.get('Card') or mat('Card',(.9,.88,.80),.6); k=bpy.data.materials.get('InkB') or mat('InkB',(.02,.02,.025),.6); L=[]
    def put(o): o.matrix_world=M@o.matrix_world; o.name='exh'+c; L.append(o)
    bpy.context.view_layer.update()
    for o in(prim('cyl',V((0,0,z/2)),(.40,.40,z),w,bevel=.006,seg=40),prim('cyl',V((0,0,z-.02)),(.56,.56,.04),w,bevel=.008,seg=40),prim('box',V((0,-.295,z-.16)),(.44,.012,.20),d,bevel=.004)): bpy.context.view_layer.update(); put(o)
    for s,zz,sz in(('EXHIBIT',z-.105,.070),(c,z-.185,.125)): o=S.text(s,(0,-.303,zz),sz,k,(90,0,0),.0008); bpy.context.view_layer.update(); put(o)
    sp=spag.Spag(None,at,-9,R=.27,H=.17,n=330,k=34,rad=.0050,floor=z,still=True,seed=ord(c),meat=3); top=sp.top()
    kp=dict(A='beret',B='specs',C='baguette').get(c); o=ME.hat() if c=='D' else NO.keepers(kp); r,s_,dz=dict(A=((.12,.10,0),1.25,.02),B=((.30,0,.2),1.7,.05),C=((0,0,1.35),1.05,.02),D=((.10,.06,-.15),1.15,-.02))[c]
    if c=='C': o.matrix_world=M@Matrix.Translation((0,0,top+.02))@Matrix.Rotation(1.25,4,'Z')@Matrix.Rotation(.10,4,'Y')@Matrix.Rotation(pi/2*0,4,'X')
    else: o.matrix_world=M@Matrix.Translation((0,-.02,top+dz))@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Y')@Matrix.Scale(s_,4)
    return sp
def jurors():
    r=random.Random(5); O=[]; n=0
    for row in(0,1):
        for i,y in enumerate(CO.JY):
            n+=1; q=.27*r.uniform(.92,1.12); o=link(bpy.data.objects.new(f'juror{n}',FD.blob(n+2,q,FD.BEEF(),squash=.95,sub=4,amp=.14))); o.location=(CO.JX[row]-.02,y,.30*row+.46+q*.93); O.append(o)
            me=o.data; me.materials.append(spag.SAUCE())
            for f in me.polygons:
                c=f.center; f.material_index=int(c.z>q*(.42+.22*math.sin(3*math.atan2(c.y,c.x)+n)+.10*math.sin(7*math.atan2(c.y,c.x)+n*2)))
    return O
def charges(up=1.,on=True):
    """the list. up: 1 hides his face, 0 lies over the bench"""
    zt=1.60+.72*up; path=[(3.80,zt),(3.80,1.50),(3.70,1.445),(3.30,1.436),(3.085,1.42),(3.065,1.30),(3.06,.60),(3.05,.10),(2.96,.02),(2.4,.014),(2.0,.014),(1.86,.05),(1.88,.12),(1.98,.13),(2.03,.08),(1.98,.05)]
    if up<.5: path=[(3.62,1.60),(3.60,1.47),*path[2:]]
    p=np.array(path); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.linspace(0,d[-1],110); y,z=np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1]); xs=np.linspace(-.29,.29,7); m=mat('ListPaper',(.92,.91,.86),.8); o=CO.sheet(np.stack([np.tile(xs,(110,1)),np.repeat(y[:,None],7,1)+.012*np.sin(xs*9+u[:,None]*5),np.repeat(z[:,None],7,1)],-1),m,'charges',.003); k=bpy.data.materials.get('InkB') or mat('InkB',(.02,.02,.025),.6)
    if up>.5: t=S.text('CHARGES',(0,3.775,zt-.20),.105,k,(90,0,0),.0005); t.name='chargest'; t=S.text('1 OF 1',(0,3.775,zt-.34),.062,k,(90,0,0),.0005); t.name='chargest'
    r=random.Random(4); I=[]
    for i in range(20):      # what hangs down in front is written full
        zz=1.24-.055*i; I.append(((-.23,3.040,zz),(-.23+.46*r.uniform(.55,1.),3.046,zz+.016),0))
    q=S.boxes(I,'chargesl'); q.data.materials.append(k); q.name='chargesl'; return o
def room(W):
    T={}; tx,hr=S.text,CO.hangrug; S.text=lambda s,*a,**k:tx({'PARKING COURT':'PASTA COURT','WE DO NOT VALIDATE':'NO OUTSIDE SAUCE'}.get(s,s),(a[0][0],a[0][1]-(.05 if s in('PARKING COURT','WE DO NOT VALIDATE') else 0),a[0][2]),*a[1:],**k); CO.hangrug=lambda *a,**k:[]
    try: CO.room()
    finally: S.text,CO.hangrug=tx,hr
    g=set(W.get('gone',())); T['piles']=[]; b0=set(bpy.data.objects); CO.bench(); new=[o for o in bpy.data.objects if o not in b0]; bpy.context.view_layer.update(); J=[]
    for o in new:
        B=[o.matrix_world@V(c) for c in o.bound_box]; y0,y1=min(c.y for c in B),max(c.y for c in B)
        if o.type=='FONT' or y0<4.0 and y1<4.2: o.name='jbench'+o.name; J.append(o)
    T['jbench']=J
    ox=mat('Oxblood2',(.115,.012,.012),.35); wd=mat('Mahog2',(.235,.08,.03),.3); S.box((-.36,4.42,JZ+.36),(.36,4.95,JZ+.44),ox,bevel=.03); [S.box((s*.36-.035,4.45,JZ+.36),(s*.36+.035,4.95,JZ+.66),wd,bevel=.02) for s in(-1,1)]; [S.box((s*.32-.03,4.46,JZ),(s*.32+.03,4.52,JZ+.36),wd) for s in(-1,1)]
    if 'j' in g:
        for o in J: o.hide_render=True
        T['piles']+=[heap((x,3.55+dy+W.get('pdy',0)),1.,s,R=.72,H=h) for x,dy,s,h in((-1.0,.05,21,.40),(0,-.10,22,.46),(1.0,.05,23,.40))]
        if 'xpile' in W: T['piles'].append(heap(W['xpile'],1.,24,R=.36,H=.32,floor=.42))
    elif 'list' in W: charges(W['list'])
    if W.get('tables',1):
        n0=set(bpy.data.objects); CO.tables()
    for i in PEW:
        if i in g: T['piles']+=pewheap(i)
        elif W.get('pews',1): T[f'pew{i}']=[pew(i)]
    CO.carpet()
    if W.get('stand',1): CO.stand(False)
    if W.get('jury',1): CO.jury(False); T['jury']=jurors()
    ex=W.get('ex','ABCD')
    for c in ex if isinstance(ex,str) else []: T['ex'+c]=exhibit(c,EX[c])
    if isinstance(ex,dict):
        for c,(at,face) in ex.items(): T['ex'+c]=exhibit(c,at,face)
    CO.light(); return T
class Actor(X.Actor):
    """can also sit: sit=(thigh, shin) in degrees"""
    def solve(s,t):
        q=round(t*2400); new=q not in s._memo; G,P=super().solve(t)
        if new and 'sit' in s.k:
            a,b=s.k['sit']; H=s.k.pop('hands_',None); x=G['Hips']@V((1,0,0)); up=P['Hips'].copy()
            for S_ in('Left','Right'):
                sd=1 if S_=='Left' else -1; s._turn(G,P,S_+'UpLeg',Matrix.Rotation(math.radians(sd*10),3,'Z')@Matrix.Rotation(math.radians(-a),3,x)); s._turn(G,P,S_+'Leg',Matrix.Rotation(math.radians(b),3,x))
        return G,P
def judge(sit=False):
    """as in court.gown; without his bench his robe ends above the knee, and he has socks"""
    if not sit: return gown.judge()
    c='outfit_male_casualsuit01'; F0=gown.Folk
    def make(cfg):
        k=cloth((.012,.012,.014)); w=cloth((.85,.85,.82)); cfg['dress']=[(gown.ROBE,cfg['dress'][1][1],lambda B,m:B[:,2]>.60),(c,w,lambda B,m:(B[:,2]>.10)&(B[:,2]<.36)),('shoes_shoes01',cloth((.02,.02,.02),rough=.3),None)]; return F0(cfg)
    gown.Folk=make
    try: h=gown.judge()
    finally: gown.Folk=F0
    return h
def warrant(k,A,fr,T,key):
    """the paper. k: a place (at, turn about Z, tilt), or (who, hand) that holds it up towards `face`"""
    def dr(im,d,f):
        q=(28,28,34); r=(176,22,22); d.rectangle((40,40,1160,1510),outline=q,width=6); d.rectangle((62,62,1138,1488),outline=q,width=2); d.text((600,190),'PASTA COURT',font=f(74,'Bold'),fill=q,anchor='mm'); d.line((140,270,1060,270),fill=q,width=5)
        d.text((600,470),'BENCH',font=f(250,'ExtraBold'),fill=q,anchor='mm'); d.text((600,710),'WARRANT',font=f(200,'ExtraBold'),fill=q,anchor='mm'); d.line((140,860,1060,860),fill=q,width=5); d.text((600,980),'by order of',font=f(70,'MediumItalic'),fill=q,anchor='mm'); d.text((600,1080),'JUDGE BERBER',font=f(96,'ExtraBold'),fill=q,anchor='mm'); d.text((600,1200),'Bring it in.',font=f(76,'MediumItalic'),fill=q,anchor='mm')
        d.ellipse((490,1270,710,1490),fill=r); d.text((600,1380),'PC',font=f(110,'ExtraBold'),fill=(240,234,216),anchor='mm')
    o=NO.sheetobj(NO.page('warrant',1200,1550,dr),*k.get('size',(.21,.271))); o.name='warrant'
    if 'who' not in k: o.matrix_world=Matrix.Translation(k['at'])@Matrix.Rotation(k.get('turn',0),4,'Z')@Matrix.Rotation(k.get('tilt',0),4,'X'); return
    a=A[k['who']]
    for f in fr: p=a.grip(k.get('hand','Right'),T(f)).translation; key(o,Matrix.Translation(p+V(k.get('off',(0,0,.10))))@Matrix.Rotation(k.get('turn',0),4,'Z')@Matrix.Rotation(k.get('tilt',0),4,'X'),f)
