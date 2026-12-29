"""FRESH PASTA: young Melikoi, his mom, the school photographer and the janitor; the kitchen, picture day, the fridge photo.
MAKE[letter](d) builds a person; m Melikoi aged seven (or Mom, with who='mom', when she is the one whose eyes glow), o Mom, p the photographer, j the janitor."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, noir as N, people as Q, shrimp as S, opinion as O, noise as NO, setpieces as SP, mel as ME
from base import box, boxes, mesh, tube, lathe
from people import mat, cloth
from setpieces import text
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__))
M_=O.M_; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
def joined(L,name): import props as K; bpy.context.view_layer.update(); return K.join(L,name)
# ------------------------------------------------------------------ people
KID={'macrodetails/caucasian-male-child':.85,'macrodetails/universal-male-child-averagemuscle-averageweight':.85,'macrodetails/caucasian-male-young':.15,'macrodetails/universal-male-young-averagemuscle-averageweight':.15,'macrodetails/proportions/male-child-averagemuscle-averageweight-idealproportions':.5}
def kid(own_eyes=False):
    """Melikoi at seven: the raw blue shrimp head on a small boy in his picture-day suit and bow tie"""
    dress=[('outfit_toigo_suit_with_jacket_and_bowtie',cloth((.10,.14,.30),normal=.7),None),('shoes_shoes01',Q.cloth((.035,.016,.008),rough=.25),None)]
    S.BLUE[0]=True
    try: h=S.shrimp(hat=False,shape=KID,dress=dress,neck=True,plain=True,drop=.07)
    finally: S.BLUE[0]=False
    dressed(h)
    if own_eyes: own(h,'BeadEyeKid')
    return h
def dressed(h):
    """a white shirt and a bow tie of their own material, so that ink can tell them from the jacket"""
    o=[o for n,o in h.parts.items() if 'suit' in n][0]; me=o.data; a=list(range(len(me.vertices)))
    def f(i):
        while a[i]!=i: a[i]=a[a[i]]; i=a[i]
        return i
    for e in me.edges: x,y=map(f,e.vertices); a[x]=y
    G={}
    for v in me.vertices: G.setdefault(f(v.index),[]).append(v.co)
    k={}
    for i,q in G.items():
        x=[c.x for c in q]; z=[c.z for c in q]; k[i]=2 if len(q)>300 and min(z)>.32 and max(z)<.39 and max(c.y for c in q)<-.05 else 1 if max(x)<.09 and min(x)>-.09 and min(z)>.10 else 0
    for m in(M_('KidShirt',(.9,.9,.9),.7),M_('KidBow',(.7,.05,.04),.5)): me.materials.append(m)
    for q in me.polygons: q.material_index=k[f(q.vertices[0])]
def own(h,name):
    """eyes with a material of their own, so they do not glow with somebody else's"""
    b=bpy.data.materials.get('BeadEyeB'); m=b.copy(); m.name=name
    for o in h.parts.values():
        for s in o.material_slots:
            if s.material==b: s.material=m
def mom(own_eyes=True):
    """his mom: a raw blue shrimp too, in a yellow cardigan suit. own_eyes: her eyes get their own material, so they do not glow with his"""
    from folk import fem
    dress=[('outfit_female_elegantsuit01',cloth((.66,.50,.14),normal=.8),None),('shoes_shoes04',None,None)]
    S.BLUE[0]=True
    try: h=S.shrimp(hat=False,lady=True,dress=dress)
    finally: S.BLUE[0]=False
    if own_eyes:
        b=bpy.data.materials.get('BeadEyeB'); m=b.copy(); m.name='BeadEyeMom'
        for o in h.parts.values():
            for s in o.material_slots:
                if s.material==b: s.material=m
    return h
def photographer():
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg','hair_short02','outfit_male_casualsuit03',(.22,.05,.06),'eyes_brown.png','eyebrows_eyebrow004',{'head/head-oval':.5},{'eyebrows-left-inner-up':.3,'eyebrows-right-inner-up':.3})
    b=NO.beret(); b.matrix_world=Tr((.018,h.sk['y']+.012,h.sk['top']-.012))@R_(-.12,'X')@R_(.22,'Y'); bpy.context.view_layer.update(); h.rigid('Head',[b],'beret'); return h
def janitor():
    return NO.man('african',.65,'average','skin_middleage_african_male.jpg','hair_short04','outfit_male_worksuit01',(.20,.28,.24),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-square':.4},{})
def make_m(d): return mom(False) if d.get('who')=='mom' else kid()
MAKE=dict(m=make_m,o=lambda d:kid(True) if d.get('who')=='kid' else mom(),p=lambda d:photographer(),j=lambda d:janitor())
# ------------------------------------------------------------------ the kitchen
TH=.64          # the kitchen table top
TBL=(0.,.55)    # its middle
BOWL=(.10,.80)  # the cereal bowl on it
FR=(-2.30,1.72) # the fridge door, front face
PHOTO=(FR[0]+.14,FR[1],1.30)
def window(x0,x1,z0,z1,y,sky,night=False):
    fr=M_('WinFrame',(.85,.84,.80),.4); gl=mat('Sky',sky,.2,emit=3.5 if not night else .6)
    box((x0,y-.01,z0),(x1,y,z1),gl,'sky'); t=.05
    boxes([((x0-t,y-.06,z0-t),(x1+t,y,z0),0),((x0-t,y-.06,z1),(x1+t,y,z1+t),0),((x0-t,y-.06,z0),(x0,y,z1),0),((x1,y-.06,z0),(x1+t,y,z1),0),(((x0+x1)/2-.02,y-.05,z0),((x0+x1)/2+.02,y,z1),0),((x0,y-.05,(z0+z1)/2-.02),(x1,y,(z0+z1)/2+.02),0)],[fr],'frame',.006)
    box((x0-.10,y-.20,z0-.07),(x1+.10,y,z0-.03),fr,'sill',.008)
def cereal(at,z):
    """a bowl of little cereal rings. Returns (bowl, rings)"""
    bw=lathe([(.0,0),(.04,0),(.045,.004),(.075,.035),(.085,.062),(.081,.064),(.071,.036),(.038,.010),(0,.010)],M_('Bowl',(.80,.20,.12),.25,Coat_Weight=.6),36,'bowl'); bw.location=(*at,z)
    r=random.Random(3); rg=M_('Cereal',(.80,.52,.18),.6); L=[]
    ms=bpy.data.meshes.new('ring'); import bmesh; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=.007,radius2=.007,depth=.004); bm.to_mesh(ms); bm.free()
    milk=lathe([(0,0),(.066,0),(0,.0)],M_('Milk',(.92,.90,.84),.25),30,'milk'); milk.location=(*at,z+.048)
    for i in range(70):
        a=r.uniform(0,6.28); d=math.sqrt(r.random())*.062; o=base.link(bpy.data.objects.new('ring',ms)); o.data.materials.append(rg) if not o.data.materials else None; o.location=(at[0]+d*cos(a),at[1]+d*sin(a),z+.049+r.uniform(0,.006)); o.rotation_euler=(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,6)); L.append(o)
    rings=joined(L,'cereal'); sp=tube([(at[0]+.03,at[1]-.02,z+.05),(at[0]+.10,at[1]-.07,z+.10),(at[0]+.13,at[1]-.10,z+.12)],.004,M_('Silver',(.80,.79,.76),.16,1.),8,'spoon')
    return bw,[rings,milk,sp]
def nest(at,z):
    """the bowl, full of spaghetti that ink can draw noodle by noodle: chapter 6's nest, made to fit"""
    import sys; sys.path.append(os.path.join(HERE,'..','film6')); import turns, melt
    P=turns.nest(n=60,loose=18,over=10)*.49+np.array([*at,z]); melt.tubes(list(P),.0036); return melt.meatball((at[0],at[1],z+.105),.026,3)
def lunchbox(at,z,yaw=0.):
    r=M_('LunchRed',(.55,.05,.04),.35,Coat_Weight=.5); s=M_('Silver',(.80,.79,.76),.16,1.)
    a=box((-.11,-.045,0),(.11,.045,.14),r,'lbox',.012); h=tube([(-.04,0,.14),(-.04,0,.17),(.04,0,.17),(.04,0,.14)],.005,s,8,'lhandle'); l=box((-.111,-.046,.095),(.111,.046,.100),s,'lline')
    g=joined([a,h,l],'lunchbox'); g.matrix_world=Tr((*at,z))@R_(yaw,'Z'); return g
def fridge(photo=None):
    w=M_('FridgeW',(.82,.82,.78),.22,Coat_Weight=.4); x0,y0=FR[0]-.36,FR[1]; box((x0,y0,0),(x0+.72,2.40,1.86),w,'fridge',.03); box((x0+.01,y0-.012,1.20),(x0+.71,y0,1.205),M_('Seam',(.2,.2,.2),.5),'seam'); s=M_('Chrome',(.75,.75,.74),.15,1.)
    tube([(x0+.64,y0-.04,1.30),(x0+.64,y0-.04,1.70)],.012,s,10,'h1'); tube([(x0+.64,y0-.04,.70),(x0+.64,y0-.04,1.12)],.012,s,10,'h2')
    for i,(x,z,c) in enumerate(((x0+.12,1.62,(.9,.1,.1)),(x0+.55,.88,(.1,.3,.9)),(x0+.20,.70,(.95,.75,.1)))): o=lathe([(.016,0),(.016,.010),(0,.012)],M_('Mag%d'%i,c,.3),16,'magnet'); o.location=(x,y0-.001,z); o.rotation_euler=(pi/2,0,0)
    if photo: return ME.picture(photo,PHOTO,.20,.26)
def kitchen(evening=False):
    wl=M_('KitW',(.78,.66,.42),.8) if not evening else M_('KitWe',(.55,.40,.24),.8); O.shell(wl,base.texmat('KitF','wood_floor',2.0,(.70,.52,.36)),y1=2.4,low=M_('KitLow',(.85,.84,.80),.5))
    N.night((.30,.34,.40) if not evening else (.012,.014,.03),.6 if not evening else 1.)
    window(-1.45,-.35,1.05,1.95,2.39,(1.,.95,.82) if not evening else (.04,.06,.16),evening)
    cw=M_('Cabinet',(.32,.48,.40),.45); ct=M_('Counter',(.86,.84,.78),.3)
    box((.25,1.80,0),(2.8,2.40,.86),cw,'counter',.01); box((.22,1.76,.86),(2.8,2.40,.90),ct,'ctop',.006); box((.25,2.08,1.45),(2.8,2.40,2.10),cw,'upper',.01)
    for x in np.arange(.30,2.8,.55): box((x+.05,1.795,.12),(x+.48,1.80,.78),M_('CabDoor',(.36,.53,.44),.4),'door'); box((x+.22,1.78,.64),(x+.31,1.795,.66),M_('Chrome',(.75,.75,.74),.15,1.),'knob')
    # the table
    tw=M_('TableW',(.55,.33,.16),.4,Coat_Weight=.3); x,y=TBL; box((x-.55,y-.38,TH-.035),(x+.55,y+.38,TH),tw,'table',.01)
    for sx in(-1,1):
        for sy in(-1,1): box((x+sx*.49-.025,y+sy*.32-.025,0),(x+sx*.49+.025,y+sy*.32+.025,TH-.035),tw,'leg')
    box((x-.42,y-.30,TH),(x+.42,y+.30,TH+.002),M_('Cloth',(.85,.82,.72),.9),'mat') if 0 else None
    fridge('kidphoto' if evening else None)
    # a clock, a calendar that says PICTURE DAY
    ck=lathe([(0,0),(.16,0),(.165,.03),(0,.03)],M_('ClockW',(.92,.90,.84),.4),36,'clock'); ck.location=(.95,2.39,2.25); ck.rotation_euler=(pi/2,0,0)
    box((-2.0,2.385,1.20),(-1.70,2.39,1.62),M_('Paper',(.92,.90,.84),.7),'cal'); text('PICTURE',(-1.85,2.383,1.50),.040,M_('InkR',(.6,.04,.04),.5),(90,0,0)); text('DAY',(-1.85,2.383,1.44),.050,M_('InkR',(.6,.04,.04),.5),(90,0,0))
    if not evening:
        s=bpy.data.lights.new('Sun','SUN'); s.energy=5.; s.color=(1,.90,.72); s.angle=math.radians(2); o=base.link(bpy.data.objects.new('Sun',s)); o.rotation_euler=V((.55,1.4,1.1)).to_track_quat('Z','Y').to_euler()
        G.area((-.9,1.9,1.6),(0,.4,1.0),1.0,90,(1,.92,.78)); G.area((1.4,-2.2,2.4),(0,.6,1.0),1.6,120,(.85,.90,1.)); G.area((-1.6,-1.6,2.6),(-.8,1.2,1.0),1.4,60,(1,.92,.80))
    else:
        N.point((0,.5,2.55),60,(1,.70,.40),.15); G.area((-1.4,-1.4,2.4),(-2.2,1.6,1.2),1.0,45,(1,.72,.45)); G.area((1.4,-1.8,2.4),(0,1.,1.),1.2,25,(.55,.62,1.))
# ------------------------------------------------------------------ picture day, in the school gym
STEP=(0.,1.30); SZ=.18     # the kid stands on a box this high
TRI=(0.,.20); TH_=1.40     # the tripod, and how high its camera sits
PH=(0.,-.22)               # the photographer, behind it
JN=(1.75,.55)              # the janitor
BKT=(1.45,.30)             # his bucket
def tripod(at,h=1.0):
    k=M_('TriBlack',(.02,.02,.022),.35,.4); L=[]
    for a in(0,2.09,4.19): L.append(tube([(at[0],at[1],h-.06),(at[0]+.30*sin(a),at[1]+.30*cos(a),0)],.010,k,8,'cam_leg'))
    L.append(tube([(at[0],at[1],h-.10),(at[0],at[1],h-.02)],.016,k,8,'cam_col'))
    b=box((at[0]-.09,at[1]-.07,h-.02),(at[0]+.09,at[1]+.06,h+.10),k,'cam_body',.01); L.append(b)
    ln=lathe([(.040,0),(.040,.08),(.036,.085),(0,.085)],k,24,'cam_lens'); ln.location=(at[0],at[1]+.06,h+.04); ln.rotation_euler=(-pi/2,0,0); L.append(ln)
    gl=lathe([(.030,0),(0,.001)],M_('LensGlass',(.05,.08,.12),.05,Coat_Weight=1.),24,'cam_glass'); gl.location=(at[0],at[1]+.146,h+.04); gl.rotation_euler=(-pi/2,0,0); L.append(gl)
    f=box((at[0]-.05,at[1]-.02,h+.10),(at[0]+.05,at[1]+.02,h+.14),M_('Flashbox',(.9,.9,.88),.3),'cam_flashgun',.005); L.append(f)
    bl=lathe([(.0,-.03),(.020,-.02),(.024,0),(.018,.02),(.006,.03),(0,.03)],M_('Bulb',(.03,.03,.03),.6),14,'cam_bulb'); bl.location=(at[0]+.20,at[1]-.10,h-.40); L.append(bl)
    L.append(tube([(at[0]+.06,at[1]-.05,h+.02),(at[0]+.14,at[1]-.10,h-.15),(at[0]+.20,at[1]-.10,h-.37)],.0025,k,6,'cam_cable'))
    return L
def birdie():
    """a rubber birdie on a stick, the kind photographers squeak"""
    y=M_('Rubber',(.92,.70,.05),.35); o=M_('Beak',(.95,.35,.02),.4); L=[]
    b=lathe([(0,-.035),(.030,-.030),(.040,-.010),(.036,.012),(.020,.028),(0,.032)],y,20,'body'); L.append(b)
    hd=lathe([(0,-.020),(.020,-.015),(.024,0),(.018,.015),(0,.022)],y,18,'head'); hd.location=(0,-.018,.050); L.append(hd)
    bk=lathe([(.010,0),(0,.020)],o,10,'beak'); bk.location=(0,-.040,.050); bk.rotation_euler=(pi/2,0,0); L.append(bk)
    for s_ in(-1,1): e=lathe([(0,-.004),(.004,0),(0,.004)],M_('Ink',(.01,.01,.01),.3),8,'eye'); e.location=(s_*.014,-.034,.058); L.append(e)
    L.append(tube([(0,0,-.03),(0,0,-.20)],.005,M_('Stick',(.80,.58,.32),.4),8,'stick'))
    return joined(L,'birdie')
def mop():
    w=M_('MopWood',(.70,.52,.30),.5); s=M_('MopString',(.86,.84,.76),.95); L=[tube([(0,0,0),(0,0,1.30)],.012,w,8,'shaft')]; r=random.Random(2)
    for i in range(40): a=r.uniform(0,6.28); d=r.uniform(.01,.05); L.append(tube([(d*.3*cos(a),d*.3*sin(a),.02),(d*cos(a),d*sin(a),-.06),(d*1.4*cos(a)+r.uniform(-.02,.02),d*1.4*sin(a),-.12)],.006,s,6,'str'))
    return joined(L,'mop')
def bucket(at):
    g=M_('BucketY',(.85,.62,.05),.4); o=lathe([(.14,0),(.17,.30),(.165,.30),(.135,.01),(0,.01),(0,0)],g,36,'bucket',cap=False); o.location=(*at,0)
    w=lathe([(.10,.0),(.10,.10),(.13,.12)],M_('BucketB',(.08,.08,.09),.4),24,'wringer') if 0 else None
    tube([(at[0]-.16,at[1],.29),(at[0],at[1],.40),(at[0]+.16,at[1],.29)],.004,M_('Chrome',(.75,.75,.74),.15,1.),8,'bail'); return o
def gym():
    wl=M_('GymW',(.55,.62,.68),.85); O.shell(wl,base.texmat('GymF','wood_floor',1.6,(.95,.72,.45)),y1=2.4,low=M_('GymLow',(.15,.22,.38),.5))
    N.night((.30,.32,.36),.6)
    # cinder block lines
    k=M_('Mortar',(.45,.51,.56),.9); boxes([((-2.8,2.395,z),(5.8,2.40,z+.012)) for z in np.arange(.30,3.0,.20)],[k],'blocks')
    # the backdrop: a mottled blue cloth on a frame, and the box he stands on
    bd=mat('Backdrop',(.10,.20,.42),.9); t=bd.node_tree; n=t.nodes; L_=t.links; p=n['Principled BSDF']; nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=4; r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.05,.10,.26,1); r.color_ramp.elements[1].color=(.20,.36,.62,1); L_.new(nz.outputs[0],r.inputs[0]); L_.new(r.outputs[0],p.inputs['Base Color'])
    v=[]; f=[]; nx,nz_=16,12
    for i in range(nz_+1):
        for j in range(nx+1):
            u=j/nx; w=i/nz_; z=2.3*w; x=-1.0+2.0*u; y=1.95 if z>.3 else 1.95-(.3-z)*1.6; v.append((x,y+.03*sin(u*19),max(z,0)))
    for i in range(nz_):
        for j in range(nx): f.append((i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j))
    mesh('backdrop',v,f,bd); tube([(-1.1,1.98,2.35),(1.1,1.98,2.35)],.015,M_('TriBlack',(.02,.02,.022),.35,.4),8,'bar')
    box((STEP[0]-.25,STEP[1]-.20,0),(STEP[0]+.25,STEP[1]+.20,SZ),M_('StepW',(.60,.42,.24),.5),'step',.01)
    # the banner
    bn=M_('Banner',(.95,.93,.86),.8); box((-1.3,2.37,2.45),(1.3,2.385,2.85),bn,'banner'); text('PICTURE DAY',(0,2.365,2.64),.24,M_('BannerInk',(.70,.06,.05),.5),(90,0,0),.002)
    for x in(-1.3,1.3): tube([(x,2.38,2.85),(x,2.39,2.95)],.004,M_('Ink',(.01,.01,.01),.3),6,'string')
    # a soft box on a stand
    s=M_('TriBlack',(.02,.02,.022),.35,.4); a=(1.05,.95); tube([(a[0],a[1],0),(a[0],a[1],1.55)],.012,s,8,'stand')
    for q in(0,2.09,4.19): tube([(a[0],a[1],.30),(a[0]+.25*sin(q),a[1]+.25*cos(q),0)],.008,s,6,'sleg')
    sb=box((-.25,-.05,-.25),(.25,.05,.25),M_('SoftBox',(.95,.95,.92),.6,emit=2.),'softbox',.01); sb.matrix_world=Tr((a[0],a[1],1.70))@R_(2.2,'Z')@R_(.12,'X')
    G.area((a[0]-.12,a[1]-.10,1.70),(0,1.3,1.4),.6,45,(1,.97,.92))
    # a basketball hoop, a bench, for the gym
    box((2.0,2.30,2.55),(2.9,2.38,3.0),M_('Board',(.92,.92,.90),.5),'board'); tube([(2.45+.18*cos(a),2.10+.18*sin(a),2.55) for a in np.linspace(0,6.29,30)],.008,M_('Rim',(.85,.25,.05),.35,.6),6,'rim')
    box((-2.7,1.9,0),(-1.4,2.3,.42),M_('Bench',(.55,.38,.20),.5),'bench',.01)
    G.area((0,-1.6,2.8),(0,1.1,1.2),2.2,115,(1,.96,.90)); G.area((2.4,-.8,2.6),(.5,1.2,1.0),1.4,70,(.85,.90,1.)); G.area((-2.2,-1.,2.6),(0,1.2,1.0),1.2,50,(1,.92,.80))
# ------------------------------------------------------------------ the end card
def card(res,spp):
    N.TITLE[:]=['FRESH PASTA',.165]; N.card(res,spp)
    for o in list(bpy.data.objects):
        if o.name.startswith(('revolver','gun','cyl','barrel','grip')) or (o.parent and o.parent.name.startswith('revolver')): bpy.data.objects.remove(o)
    lb=lunchbox((-.02,-.27),0.,.15)
