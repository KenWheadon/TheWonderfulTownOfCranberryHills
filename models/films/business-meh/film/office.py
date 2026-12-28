"""Business Meh's corner office, the boardroom, and all the food."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
from base import box, boxes, lathe, mesh, tube, put, empty
import base, setpieces as S, gear as G, diner as D, food as FD, pancakeman as PM
V=Vector; pi=math.pi; TZ=.76; W_=(-4.2,4.2,-4.2,3.0,3.0)
LIB=os.path.dirname(os.path.abspath(__file__))+'/library/'
def noisemat(name,c0,c1,sc,rough=.5,stretch=(1,1,1),bump=0,**k):
    m=mat(name,c0,rough,**k); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=.6; L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(*c0,1); e[1].position=.68; e[1].color=(*c1,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    if bump: b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.004; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
    return m
def pal(): return dict(wood=noisemat('Walnut',(.075,.030,.014),(.19,.085,.036),3.2,.34,(1,1,7),Coat_Weight=.25),top=noisemat('DeskTop',(.085,.030,.014),(.21,.085,.034),3.5,.16,(1.2,7,7),Coat_Weight=.7),carpet=noisemat('Carpet',(.050,.075,.100),(.085,.115,.145),90,.95,bump=.4),wall=mat('WallO',(.52,.49,.43),.8),brass=mat('Brass',(.83,.58,.24),.22,1.),black=mat('OffBlack',(.014,.014,.016),.35),white=mat('Paper',(.82,.81,.77),.7),red=mat('InkRed',(.75,.02,.02),.5),steel=mat('SteelO',(.52,.53,.55),.28,1.))
def world(rot=0,s=1.):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links; e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(LIB+'city.exr'); mp=N.new('ShaderNodeMapping'); c=N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2]=math.radians(rot); L.new(c.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); b=N['Background']; L.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=s; k=N.new('ShaderNodeBackground'); k.inputs[0].default_value=(1.,.93,.84,1); k.inputs[1].default_value=.32; lp=N.new('ShaderNodeLightPath'); m=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Diffuse Ray'],m.inputs[0]); L.new(b.outputs[0],m.inputs[1]); L.new(k.outputs[0],m.inputs[2]); L.new(m.outputs[0],N['World Output'].inputs[0]); w.cycles.sampling_method='NONE'
def chart(M,at,yaw,w=1.1,h=.75,word='MEH',line='flat',title='PROFITS'):
    """a graph in a frame"""
    L=[box((-w/2-.03,.0,-h/2-.03),(w/2+.03,.03,h/2+.03),M['black'],'fr',.004),box((-w/2,-.006,-h/2),(w/2,.002,h/2),M['white'],'pp')]; e=empty('chart',at,yaw)
    for i in range(1,6): L.append(box((-w*.42,-.008,-h*.36+i*h*.115),(w*.44,-.007,-h*.36+i*h*.115+.003),M['steel'],'gl'))
    y=lambda u:{'flat':-h*.10+.004*math.sin(u*40),'up':-h*.28+h*.5*u**1.6+.03*math.sin(u*17)}[line]; L+=[tube([(-w*.42+w*.84*u,-.012,y(u)) for u in np.linspace(0,1,30)],.008,M['red'],8,'ln'),box((-w*.43,-.010,-h*.37),(-w*.42,-.006,h*.24),M['black'],'ax'),box((-w*.43,-.010,-h*.37),(w*.44,-.006,-h*.36),M['black'],'ax'),S.text(title,(0,-.010,h*.37),h*.13,M['black'],(90,0,0),.001)]
    if word: L.append(S.text(word,(w*.18,-.012,-h*.10+h*.14),h*.17,M['red'],(90,0,0),.001))
    for o in L: o.parent=e
    return e
def shell(M,win=True):
    x0,x1,y0,y1,H=W_; w=[box((x0,y0,-.05),(x1,y1,0),M['carpet'],'floor'),box((x0-.1,y0,0),(x0,y1,H),M['wood'],'wl'),box((x1,y0,0),(x1+.1,y1,H),M['wood'],'wr'),box((x0,y0-.1,0),(x1,y0,H),M['wall'],'wf'),box((x0,y0,H),(x1,y1,H+.05),mat('CeilO',(.70,.69,.66),.9),'ceil'),box((x0,y1,0),(x1,y1+.1,.40),M['wood'],'sill'),box((x0,y1,2.75),(x1,y1+.1,H),M['wood'],'head')]
    for i in range(7): x=x0+(x1-x0)*i/6; box((x-.03,y1-.02,.40),(x+.03,y1+.08,2.75),M['black'],'mu',.004)
    for y in(-3,-1.8,-.6,.6,1.8): box((x0,y-.01,0),(x0+.02,y+.01,H),M['black'],'pn'); box((x1-.02,y-.01,0),(x1,y+.01,H),M['black'],'pn')
    for o in w: o.visible_diffuse=False; o.visible_shadow=False
    w[0].visible_diffuse=True; chart(M,(x1-.05,.45,1.72),-90); chart(M,(x0+.05,.45,1.72),90,title='VIBES',word='ALSO MEH'); S.text('IT IS WHAT IT IS',(x1-.03,-1.6,1.75),.17,M['brass'],(90,0,-90),.004); S.text('IT IS WHAT IT IS',(x0+.03,-1.6,1.75),.17,M['brass'],(90,0,90),.004)
    put('potted_plant_04',(x0+.55,y1-.5,0),20,1.5); put('potted_plant_01',(x1-.6,y1-.55,0),120,1.1)
def lights():
    A=G.area; A((0,-1.8,2.85),(0,0,.8),2.4,105,(1.,.94,.86)); A((-2.6,2.7,2.3),(0,0,1.),1.6,70,(.82,.92,1.)); A((2.6,2.7,2.3),(0,0,1.),1.6,60,(.82,.92,1.))
def plate_name(M,at,yaw=0): e=empty('np',at,yaw); L=[box((-.185,-.022,0),(.185,.022,.012),M['black'],'nb',.002),box((-.18,-.010,.010),(.18,.006,.074),M['black'],'nf',.003),S.text('BUSINESS MEH',(0,-.0115,.042),.041,M['brass'],(90,0,0),.0012)]; [setattr(o,'parent',e) for o in L]; return e
def desk(M,x=1.05,y0=-.62,y1=.22,name=True):
    box((-x,y0,TZ-.05),(x,y1,TZ),M['top'],'desk',.008); box((-x+.05,y0+.05,0),(x-.05,y0+.09,TZ-.05),M['wood'],'df'); [box((s*x-s*.05-.02,y0+.05,0),(s*x-s*.05+.02,y1-.05,TZ-.05),M['wood'],'ds') for s in(-1,1)]
    if name: plate_name(M,(.36,-.50,TZ),0)
def chair(M,at,yaw=0,k=1.):
    L=mat('ChairL',(.055,.020,.014),.32,Coat_Weight=.4) if 'ChairL' not in bpy.data.materials else bpy.data.materials['ChairL']; e=empty('chair',at,yaw); P=[box((-.33,.0,.55),(.33,.14,1.42),L,'cb',.05,e),box((-.32,-.50,.38),(.32,.06,.52),L,'cs',.04,e)]
    for z in(.72,.95,1.18):
        for x in(-.17,0,.17): o=prim('sph',V((x,-.004,z)),(.022,.012,.022),M['brass'],bevel=0,seg=10); o.parent=e
    for s in(-1,1): box((s*.36-.035,-.42,.62),(s*.36+.035,.04,.68),L,'ca',.02,e)
    prim('cyl',V((0,-.2,.2)),(.06,.06,.4),M['steel'],bevel=0).parent=e; return e
def table(M,x0=-2.6,x1=2.6,y0=-.62,y1=.62): box((x0,y0,TZ-.06),(x1,y1,TZ),M['top'],'table',.012); [box((x-.10,-.3,0),(x+.10,.3,TZ-.06),M['wood'],'tl',.01) for x in(x0+.7,x1-.7)]
# ------------------------------------------------------------ food
def root(n): e=link(bpy.data.objects.new(n,None)); e.rotation_mode='QUATERNION'; return e
def into(e,L): [setattr(o,'parent',e) for o in L]; return e
def sandwich():
    """two triangles of tuna on white, on a plate; the long edges face -Y"""
    br=noisemat('Bread',(.80,.68,.46),(.90,.82,.64),70,.9,bump=.5); cr=noisemat('CrustB',(.42,.20,.07),(.55,.29,.11),30,.8); tu=noisemat('Tuna',(.62,.42,.30),(.84,.68,.52),120,.55,bump=.9); le=mat('Lettuce',(.18,.42,.05),.45); L=[D.plate(.15)]
    def tri(z0,z1,k,m,n,wob=0,seed=0):
        r=random.Random(seed); P=[(-.10,-.045),(.10,-.045),(0,.062)]; Q=[]
        for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
            for j in range(9): u=j/9; Q.append(((ax+(bx-ax)*u)*k+r.uniform(-wob,wob),(ay+(by-ay)*u)*k+r.uniform(-wob,wob)))
        n_=len(Q); o=mesh(n,[(x,y,z0+r.uniform(-wob,wob)*.6) for x,y in Q]+[(x,y,z1+r.uniform(-wob,wob)*.6) for x,y in Q],[tuple(range(n_))[::-1],tuple(range(n_,2*n_))]+[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)],m,False); b=o.modifiers.new('b','BEVEL'); b.width=.004; b.segments=2; return o
    for i,(z) in enumerate((.010,.066)):
        L+=[tri(z,z+.016,1.,br,'br'),tri(z+.001,z+.0145,1.022,cr,'cr'),tri(z+.016,z+.021,1.08,le,'le',.006,i),tri(z+.020,z+.038,1.0,tu,'tu',.005,i+4),tri(z+.038,z+.054,1.,br,'br'),tri(z+.0395,z+.0525,1.022,cr,'cr')]
    L+=[tube([(0,-.012,.06),(0,-.012,.175)],.0016,mat('Pick',(.72,.52,.26),.6),6,'pk'),prim('sph',V((0,-.012,.150)),(.024,.024,.028),mat('Olive',(.22,.27,.03),.2,Coat_Weight=.6),bevel=0,seg=16),prim('sph',V((0,-.0235,.150)),(.009,.006,.009),mat('Pimento',(.7,.03,.01),.3),bevel=0,seg=10)]
    return into(root('sandwich'),L)
def bitten():
    e=root('bit'); return e
def fishplate(): e=root('fishplate'); L=[D.plate(.16)]; f=PM.mackerel(3); f.parent=e; f.matrix_basis=Matrix.Translation((0,0,.045))@Matrix.Rotation(pi/2,4,'X')@Matrix.Scale(.85,4); lm=mat('Lemon',(.90,.72,.06),.35); [L.append(prim('cyl',V((.07-.02*i,-.075+.006*i,.022+.004*i)),(.045,.045,.006),lm,(.25,0,0),.001)) for i in range(3)]; return into(e,L)
def ham(plat=True):
    """the ham, bone along +X, about a foot long"""
    m=mat('Ham',(.45,.13,.055),.22,Coat_Weight=.8); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,pi/4); mp.inputs['Scale'].default_value=(24,24,24); L.new(c.outputs['Object'],mp.inputs[0]); s=N.new('ShaderNodeSeparateXYZ'); L.new(mp.outputs[0],s.inputs[0]); q=[]
    for i in(0,1): a=N.new('ShaderNodeMath'); a.operation='PINGPONG'; a.inputs[1].default_value=.5; L.new(s.outputs[i],a.inputs[0]); q.append(a.outputs[0])
    mn=N.new('ShaderNodeMath'); mn.operation='MINIMUM'; L.new(q[0],mn.inputs[0]); L.new(q[1],mn.inputs[1]); r=N.new('ShaderNodeValToRGB'); e_=r.color_ramp.elements; e_[0].position=.02; e_[0].color=(.12,.022,.008,1); e_[1].position=.14; e_[1].color=(.62,.20,.075,1); L.new(mn.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.008; L.new(r.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    prof=[(.0,-.155),(.055,-.152),(.092,-.135),(.118,-.09),(.126,-.03),(.118,.03),(.094,.085),(.062,.125),(.040,.150),(.030,.165),(.022,.172),(0,.173)]; o=lathe(prof,m,56,'hamb',None,False); o.data.transform(Matrix.Rotation(pi/2,4,'Y')); o.data.transform(Matrix.Diagonal((1,1,.92,1)))
    cut=lathe([(0,0),(.086,0),(.090,.004),(.080,.010),(0,.010)],noisemat('HamCut',(.72,.26,.22),(.86,.44,.38),40,.35),40,'cut',None,False); cut.data.transform(Matrix.Rotation(-pi/2,4,'Y')); cut.location=(-.149,0,0); bn=mat('Bone',(.82,.76,.62),.45); K=[o,cut,tube([(.15,0,0),(.23,0,0)],.016,bn,14,'bone'),prim('sph',V((.236,.011,0)),(.040,.034,.036),bn,bevel=0,seg=16),prim('sph',V((.236,-.011,0)),(.040,.034,.036),bn,bevel=0,seg=16)]
    pi_=mat('Pine',(.93,.66,.10),.3,Coat_Weight=.5); ch=mat('Cherry',(.60,.008,.015),.08,Coat_Weight=1.)
    for x,a in((-.07,-.5),(-.07,.55),(.025,0.05),(-.07,-1.5),(.03,1.05),(.03,-1.),(-.07,1.55)):
        R=np.interp(x,[z for _,z in prof],[r_ for r_,_ in prof]); w=lathe([(.012,-.004),(.030,-.004),(.033,0),(.030,.005),(.012,.005),(.010,0),(.012,-.004)],pi_,26,'pn',None,False); g=link(bpy.data.objects.new('pa',None)); g.matrix_basis=Matrix.Translation((x,0,0))@Matrix.Rotation(a,4,'X')@Matrix.Translation((0,0,R*.93+.004)); w.parent=g; k=prim('sph',V((0,0,.006)),(.022,.022,.020),ch,bevel=0,seg=14); k.parent=g; K.append(g)
    e=root('ham'); into(e,K); return e
def platter(): m=mat('Silver',(.80,.80,.82),.12,1.); return into(root('platter'),[lathe([(0,.004),(.17,.004),(.18,.012),(.235,.018),(.24,.022),(.235,.024),(.18,.018),(.17,.010),(0,.010)],m,64,'pl',None,False)])
def wallet(): l=mat('WalletL',(.16,.07,.03),.45); g=mat('Cash',(.30,.42,.22),.8); return into(root('wallet'),[prim('box',V((0,0,.010)),(.115,.090,.020),l,bevel=.006),prim('box',V((0,.012,.012)),(.105,.092,.010),g,bevel=0)])
def asset_(n,k): 
    def f(): e=root(n); q=put(n,(0,0,.018),0,k); q.parent=e; p=D.plate(.15); p.parent=e; return e
    return f
def burger(): e=root('burgerp'); D.plate(.13).parent=e; b=FD.burger(False); o=link(bpy.data.objects.new('bg',b)) if isinstance(b,bpy.types.Mesh) else b; o.parent=e; o.location=(0,0,.02); return e
PROPS=dict(sandwich=sandwich,fish=fishplate,ham=ham,platter=platter,wallet=wallet,mug=lambda:PM.mug(),cake=asset_('carrot_cake',.8),scake=asset_('strawberry_chocolate_cake',.8),burger=burger,sign=lambda:into(root('sign'),[put('WetFloorSign_01',(0,0,0),0,1.)]),fork=lambda:D.fork())
