"""THE VOLUME 3 COMMERCIALS: Melikoi's office with a statue in it, Doreen's Diner, and Sole Mates Shoes, a shop that sells single shoes.
MAKE[letter](d) builds a person: s Shrimp Detective, m Melikoi (cook=1: in a paper hat), c the client with the pearls, h her husband, d Doreen, t the trucker, g Granny, p Pig Man, v the shoe salesman.
place(shot,...) builds a set, extras(shot,...) plays the props."""
import bpy, math, random, os, pickle, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, people as Q, opinion as O, noise as NO, folk as FO, crowd as CR, setpieces as SP, noir as N, shrimp as S, mel as ME, pizza as PZ, food as FD, spag
import noon as NN, room as RM, diner as DI, slime as SL
from base import box, boxes, lathe, mesh, tube, empty
from people import mat, cloth, prim, link, fabric
from motion import curve, smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__)); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); M_=O.M_
INTER='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FAT=HERE+'/LuckiestGuy-Regular.ttf'; DT=N.DT; Z0=1.05
def view(): bpy.context.view_layer.update()
def words(s,at,size,m,rot=(90,0,0),font=FAT,depth=.0): return NN.txt(s,at,size,m,rot,depth,font)
def under(o,e): o.parent=e; return o
def heart(w,d,m,name='heart'):
    P=[]
    for i in range(44): a=2*pi*i/44; P.append((w/2*sin(a)**3,w/2*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/16))
    return NN.flat(name,P[::-1],d,m)
# ------------------------------------------------------------------ one red shoe
def shoe_mat(side):
    """red glitter on one foot, a white sock on the other"""
    m=bpy.data.materials.new('OneShoe'); m.use_nodes=True; t=m.node_tree; N_,L=t.nodes,t.links; p=N_['Principled BSDF']; a=N_.new('ShaderNodeAttribute'); a.attribute_name='rest'; s=N_.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],s.inputs[0]); g=N_.new('ShaderNodeMath'); g.operation='GREATER_THAN' if side=='Left' else 'LESS_THAN'; L.new(s.outputs[0],g.inputs[0]); g.inputs[1].default_value=0
    v=N_.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=420; L.new(a.outputs['Vector'],v.inputs['Vector']); r=N_.new('ShaderNodeValToRGB'); L.new(v.outputs['Color'],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.42,.002,.012,1); e[1].color=(1.,.10,.12,1); e[1].position=.8
    x=N_.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); x.inputs[6].default_value=(.86,.85,.82,1); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],p.inputs['Base Color'])
    q=N_.new('ShaderNodeMapRange'); L.new(g.outputs[0],q.inputs[0]); q.inputs[3].default_value=.9; q.inputs[4].default_value=.22; L.new(q.outputs[0],p.inputs['Roughness']); q=N_.new('ShaderNodeMapRange'); L.new(g.outputs[0],q.inputs[0]); q.inputs[3].default_value=0; q.inputs[4].default_value=.55; L.new(q.outputs[0],p.inputs['Metallic']); p.inputs['Coat Weight'].default_value=.3; return m
def _shoes(h):
    k=[n for n in h.garments if n.startswith('shoes_')][0]; return k,np.asarray(h.garments[k][0],float)
def buckle(w=.050): return heart(w,.012,M_('GoldH',(1.,.66,.16),.16,1.))
def one_shoe(h,side='Right'):
    k,v=_shoes(h); h.parts[k].data.materials[0]=shoe_mat(side); sx=1 if side=='Left' else -1; q=v[v[:,0]*sx>0]; y0,y1=q[:,1].min(),q[:,1].max(); w=q[np.abs(q[:,1]-(y0+.36*(y1-y0)))<.012]; o=buckle(); z=w[:,2].max(); o.matrix_world=Tr((float((w[:,0].min()+w[:,0].max())/2),float(y0+.34*(y1-y0)),float(z)+.012))@R_(-.95,'X'); view(); h.rigid(side+'Foot',[o],'buckle'); return h
def shoe(h=None):
    """the red shoe on its own: heel at the origin, toe towards -Y, sole on z=0"""
    f=os.path.expanduser('~/w/t/shoe.pkl')
    if not os.path.exists(f):
        h=h or O.second(); k,v=_shoes(h); F=[tuple(p.vertices) for p in h.parts[k].data.polygons]; vv=np.empty(len(h.parts[k].data.vertices)*3); h.parts[k].data.vertices.foreach_get('co',vv); vv=vv.reshape(-1,3); ok=vv[:,0]>.0; F=[p for p in F if all(ok[i] for i in p)]; ix=sorted({i for p in F for i in p}); mp={i:j for j,i in enumerate(ix)}; w=vv[ix]; w=w-[w[:,0].mean(),w[:,1].max(),w[:,2].min()]; pickle.dump((w,[tuple(mp[i] for i in p) for p in F]),open(f,'wb'))
    w,F=pickle.load(open(f,'rb')); e=empty('shoe'); e.rotation_mode='QUATERNION'; o=mesh('shoeb',w.tolist(),F,None); o.data.materials.append(shoe_mat('Left')); a=o.data.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(w+[1,0,0]).astype(np.float32).ravel()); o.data.shade_smooth(); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.003; o.parent=e
    y0,y1=w[:,1].min(),w[:,1].max(); q=w[np.abs(w[:,1]-(y0+.36*(y1-y0)))<.012]; b=buckle(); b.location=(0,float(y0+.34*(y1-y0)),float(q[:,2].max())+.012); b.rotation_euler=(-.95,0,0); b.parent=e; e['L']=float(y1-y0); return e
# ------------------------------------------------------------------ people
CR.EX['weep']={'eyebrows-left-inner-up':1.5,'eyebrows-right-inner-up':1.5,'eyebrows-left-up':.5,'eyebrows-right-up':.5,'mouth-corner-puller':.9,'mouth-upward-retraction':.4,'mouth-open':.18,'eye-left-closure':.12,'eye-right-closure':.12}
CR.EX['glee']={'eyebrows-left-up':1.,'eyebrows-right-up':1.,'eye-left-opened-up':1.1,'eye-right-opened-up':1.1,'mouth-corner-puller':1.2,'mouth-open':.3}
def melikoi(d):
    if not d.get('cook'): h=ME.melikoi()
    else:
        S.BLUE[0]=True
        try: h=S.shrimp(hat=False)
        finally: S.BLUE[0]=False
        a=PZ.paper_hat(); a.matrix_world=Tr(h.crown+V((0,.012,.004)))@R_(-.20,'X'); t=ME.tag(); t.matrix_world=Tr(h.crown+V((-.128,-.075,.055)))@R_(-.5,'Z'); view(); L=[a]+list(a.children)
        for o in a.children: M=o.matrix_world.copy(); o.parent=None; o.matrix_world=M
        view(); import props as K; h.weld('fedora',K.join(L+[t],'cookhat'),'Head')
    return one_shoe(h,d['shoe']) if d.get('shoe') else h
def hero(d):
    h=S.shrimp()
    if d.get('post'):          # sitting down the coat rides up: his trousers match it
        m=h.parts['outfit_toigo_male_double-breasted_suit'].data.materials[0]
        for n in m.node_tree.nodes:
            if n.type=='MIX' and tuple(round(v,3) for v in n.inputs[7].default_value[:3])==(.030,.028,.030): n.inputs[7].default_value=(.40,.27,.145,1)
    return one_shoe(h,d['shoe']) if d.get('shoe') else h
def husband(d):
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_male.jpg','hair_short04','outfit_male_elegantsuit01',(.16,.17,.20),'eyes_brown.png','eyebrows_eyebrow003',{'head/head-round':.4},{},shoes=(.03,.02,.02)); return h
def skirt(h):
    """a long tweed skirt, closed underneath, that hangs from her hips"""
    k=max((n for n in h.garments if not n.startswith('shoes_')),key=lambda n:float(np.ptp(np.asarray(h.garments[n][0])[:,2]))); g=np.asarray(h.garments[k][0],float); g=g[np.abs(g[:,0])<.30]; z0=h.rig.data.bones['LeftLeg'].head_local.z-.13; zt=h.rig.data.bones['Hips'].head_local.z+.10; m=fabric('Tweed3',(.16,.10,.22),.95,700,.4); K=12; n=72; P=[]
    zt-=.02; K=18; hx=hy=0; cy=0
    for i in range(K+1):
        u=i/K; z=zt+(z0-zt)*u; q=g[np.abs(g[:,2]-z)<.022]
        if len(q)>40 and z>h.rig.data.bones['LeftUpLeg'].head_local.z-.10: y0,y1=q[:,1].min(),q[:,1].max(); hx=max(hx,(q[:,0].max()-q[:,0].min())/2+.014); hy=max(hy,(y1-y0)/2+.016); cy=(y0+y1)/2
        else: hx+=.0075; hy+=.0075
        for j in range(n): a=2*pi*j/n; f=1+.030*sin(a*13)*max(0,u-.25); c_,s_=cos(a),sin(a); P.append((hx*f*math.copysign(abs(c_)**.86,c_),cy+hy*f*math.copysign(abs(s_)**.86,s_),z))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(K) for j in range(n)]; b=(K-1)*n; F.append(tuple(b+j for j in range(n)))
    T0=P[:n]; c=(sum(p[0] for p in T0)/n,sum(p[1] for p in T0)/n)   # the waistband: the top is gathered in to her, so it never gapes when she leans
    for k_,(q_,dz) in enumerate(((.985,.010),(.93,.020),(.80,.028),(.60,.032))):
        b0=0 if k_==0 else len(P)-n; b1=len(P); P+=[(c[0]+(p[0]-c[0])*q_,c[1]+(p[1]-c[1])*q_,p[2]+dz) for p in T0]; F+=[(b1+j,b0+j,b0+(j+1)%n,b1+(j+1)%n) for j in range(n)]
    o=mesh('skirt',P,F,m); view(); h.rigid('Hips',[o],'skirt'); return h
def granny(d): h=skirt(CR.granny()); return one_shoe(h,d['shoe']) if d.get('shoe') else h
def pig(d): h=PZ.pig(d); return one_shoe(h,d['shoe']) if d.get('shoe') else h
def trucker(d): import cust; return cust.MAKE['t']()
def client(d): return N.client()
def seller(d):
    """he believes in love. Pink suit, heart in the buttonhole, and he has been crying since 1994"""
    h=NO.man('caucasian',.40,'average','skin_middleage_caucasian_male.jpg','hair_short02','outfit_toigo_male_double-breasted_suit',(.80,.13,.30),'eyes_blue.png','eyebrows_eyebrow006',{'head/head-oval':.5,'mouth/mouth-scale-horiz-incr':.9,'eyes/l-eye-scale-incr':.8,'eyes/r-eye-scale-incr':.8},{},shoes=(.80,.78,.74))
    B=h.rig.data.bones; g=h.garments['outfit_toigo_male_double-breasted_suit'][0]; z=B['Spine2'].head_local.z+.075
    y=float(g[(np.abs(g[:,2]-z)<.02)&(np.abs(g[:,0]-.085)<.02)][:,1].min()); o=heart(.062,.010,M_('HeartR',(.75,.01,.03),.2,Coat_Weight=1.)); o.matrix_world=Tr((.085,y-.010,z)); view()
    sh=fabric('ShirtV',(.90,.86,.84),.9,500,.2); nk=B['Neck'].head_local; bow=M_('BowR',(.62,.01,.03),.4); L=[o]+[prim('sph',V((0,nk.y+.006,nk.z-.050)),(.140,.105,.150),sh,seg=28)]
    yb=nk.y-.062
    for sx in(-1,1): q=heart(.070,.026,bow); q.matrix_world=Tr((sx*.034,yb,nk.z-.012))@R_(sx*pi/2,'Y'); L.append(q)
    L.append(prim('sph',V((0,yb-.008,nk.z-.012)),(.022,.022,.024),bow)); view(); h.rigid('Spine2',L,'pin')
    m=M_('Stache2',(.07,.03,.015),.5); mo=h.sk_mouth; L=[tube([(sx*.004,mo.y-.007,mo.z+.018),(sx*.020,mo.y-.006,mo.z+.022),(sx*.038,mo.y+.002,mo.z+.016),(sx*.050,mo.y+.010,mo.z+.024)],[.0030,.0042,.0034,.0010],m,8,'st') for sx in(-1,1)]; view(); h.rigid('Head',L,'tache')
    w=M_('Tear',(.62,.82,.98),.03,Coat_Weight=1.,Specular_IOR_Level=.9); e=h.eye; H=h.sk['H']; L=[]
    front=lambda x,z:float(np.min(H[(np.abs(H[:,0]-x)<.012)&(np.abs(H[:,2]-z)<.012)][:,1])) if len(H[(np.abs(H[:,0]-x)<.012)&(np.abs(H[:,2]-z)<.012)]) else h.eyef
    for sx in(-1,1):
        P=[(sx*(e.x+.004+.006*u),front(sx*(e.x+.004),e.z-.016-.060*u)-.001,e.z-.016-.060*u) for u in np.linspace(0,1,8)]; L.append(tube(P,[.0030,.0038,.0040,.0044,.0050,.0062,.0078,.0040],w,10,'tear'))
    view(); h.rigid('Head',L,'tears'); return h
def doreen(d): return NN.doreen()
MAKE=dict(s=hero,m=melikoi,c=client,h=husband,d=doreen,t=trucker,g=granny,p=pig,v=seller)
def sit(t,s,G_,P):
    for S_ in('Left','Right'): r=Matrix.Rotation(math.radians(-82),3,'X'); s._turn(G_,P,S_+'UpLeg',r); s._turn(G_,P,S_+'Leg',r.inverted())
# ------------------------------------------------------------------ the book
def book(at,yaw=.16,back=-.06,s=1.):
    """Volume 3. The cover is not settled: film/cover-3.png is the draft title page of the rough book"""
    m=bpy.data.materials.new('Cover'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/cover-3.png'); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; p.inputs['Coat Weight'].default_value=.2; p.inputs['Coat Roughness'].default_value=.3
    w,h,d=.556,.80,.047; b=box((-w/2,0.001,0),(w/2,d,h),M_('Pages',(.90,.88,.82),.8),'book',.002); me=bpy.data.meshes.new('cover'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); c=link(bpy.data.objects.new('cover',me)); bk=box((-w/2,d,0),(w/2,d+.002,h),M_('CoverBack',(.02,.02,.02),.45),'bookback'); M=Tr(at)@R_(yaw,'Z')@R_(back,'X')@Matrix.Scale(s,4)
    for o in(b,c,bk): o.matrix_world=M
# ------------------------------------------------------------------ 1. Melikoi's office
PL=(1.22,1.62); PH=.24
def lair(W):
    ME.lair(None,W.get('open',False)); wd=mat('DarkWood2',(.085,.040,.020),.32,Coat_Weight=.3); z=DT
    if W.get('desk',1): box((-.98,.18,z-.05),(.98,.98,z),wd,'desk',.006); box((-.92,.24,0),(-.44,.92,z-.05),wd,'ped',.004); box((.44,.24,0),(.92,.92,z-.05),wd,'ped',.004); box((-.44,.26,.12),(.44,.29,z-.05),wd,'mod')
    if W.get('statue',1):
        x,y=PL; w=M_('Marble',(.80,.78,.73),.22,Coat_Weight=.4); g=M_('Brass3',(.85,.58,.20),.22,1.); box((x-.40,y-.36,0),(x+.40,y+.44,.05),w,'pl',.008); box((x-.35,y-.31,.05),(x+.35,y+.39,PH),w,'pl',.006); box((x-.17,y-.322,.075),(x+.17,y-.308,.215),M_('PlaqueB',(1.,.72,.28),.35,.35,emit=.18),'plaque',.003); words('HIM',(x,y-.324,.145),.115,M_('Ink3',(.03,.02,.01),.5),font=INTER)
        r=M_('Rope3',(.45,.01,.03),.6,Sheen_Weight=.5)
        for sx in(-1,1): lathe([(.0,.0),(.10,0),(.10,.015),(.016,.03),(.014,.80),(.03,.82),(.034,.85),(.0,.88)],g,24,'post',empty('post',(x+sx*.52,y-.62,0)),False)
        tube([(x-.52+1.04*u,y-.62,.80-.20*sin(pi*u)) for u in np.linspace(0,1,15)],.018,r,10,'rope')
        G.area((x-.5,y-1.6,2.7),(x,y,1.5),.7,22,(1,.86,.62))
def handbag():
    """red, with a gold clasp. Stands on z=0"""
    m=M_('BagRed',(.55,.015,.03),.28,Coat_Weight=.6); g=M_('GoldH',(1.,.66,.16),.16,1.); n=14; P=[]
    for k in range(9):
        u=k/8; w=.145-.035*u; d=.060-.030*u
        for j in range(24): a=2*pi*j/24; c,s=cos(a),sin(a); P.append((w*abs(c)**.45*math.copysign(1,c),d*abs(s)**.6*math.copysign(1,s),.19*u))
    o=mesh('bag',P,[(i*24+j,i*24+(j+1)%24,(i+1)*24+(j+1)%24,(i+1)*24+j) for i in range(8) for j in range(24)]+[tuple(range(192,216))],m); L=[o,box((-.112,-.034,.185),(.112,.034,.200),g,'cl',.004),prim('sph',V((-.008,0,.208)),(.020,.020,.020),g),prim('sph',V((.010,0,.210)),(.020,.020,.020),g),tube([(-.085,0,.19),(-.095,0,.27),(-.05,0,.335),(0,0,.35),(.05,0,.335),(.095,0,.27),(.085,0,.19)],.0075,m,10,'handle')]; view(); return NO.joined(L,'handbag')
def magnifier(big=.060):
    """held at his eye: a rim, a handle, and the enormous eye behind the glass. Origin in the middle of the glass, faces -Y, handle down -Z"""
    e=empty('mag'); e.rotation_mode='QUATERNION'; g=M_('Brass3',(.85,.58,.20),.22,1.); R=.098; under(tube([(R*cos(a),0,R*sin(a)) for a in np.linspace(0,2*pi,49)],.009,g,12,'rim'),e); under(tube([(0,0,-R),(0,0,-R-.05)],.008,g,10,'neck'),e); under(tube([(0,0,-R-.05),(0,0,-R-.10),(0,0,-R-.19)],[.013,.016,.014],M_('Handle3',(.10,.035,.012),.3,Coat_Weight=.7),14,'handle'),e)
    sk=S.shell(); w=under(lathe([(0,.0),(R*.97,.0)],M_('GlassB',(.09,.32,.62),.10,Coat_Weight=1.),48,'glass',None,False),e); w.rotation_euler=(pi/2,0,0); w.location=(0,.004,0)
    q=under(prim('sph',V((0,-.004,0)),(R*1.50,.050,R*1.50),M_('BeadBig',(.006,.005,.006),.03,Coat_Weight=1.),seg=48),e); 
    for x,z,r in((.026,.034,.017),(-.020,-.020,.008)): under(prim('sph',V((x,-.027,z)),(r*2,.004,r*2),M_('GlintB',(1,1,1),.2,emit=3.)),e)
    return e
# ------------------------------------------------------------------ 2. the diner
def sign(M,x0,x1,z0,z1,L):
    y=DI.YK+.06; w=M_('SignW',(.86,.80,.66),.5); r=M_('SignR',(.52,.018,.020),.5); k=M_('SignK',(.02,.018,.018),.5); box((x0-.02,y-.02,z0-.02),(x1+.02,y+.01,z1+.02),M['chrome'],'sf',.006); box((x0,y,z0),(x1,y+.018,z1),w,'sb')
    for s,z,sz,m in L: words(s,((x0+x1)/2,y+.020,z),sz,r if m else k,(90,0,180),INTER)
def diner(view_):
    DI.HT=2.02; keep=NN.signs; NN.signs=lambda M:None
    try: R=RM.build(view_)
    finally: NN.signs=keep
    if view_!='W':
        sign(R.M,-3.50,-1.62,2.32,2.86,[("FRESH HONEY",2.70,.20,1),('STRAIGHT FROM THE WAITRESS',2.46,.098,0)]); sign(R.M,1.62,3.50,2.32,2.86,[('SLOW FOOD',2.70,.22,1),('SLOWER SERVICE',2.46,.145,0)])
        st=R.M['steel']; box((-1.6,DI.YK-1.6,1.86),(1.6,DI.YK-1.32,1.89),st,'kshelf',.004); r=random.Random(6)
        for i,x in enumerate((-1.25,-.82,-.40,.42,.86,1.28)): h_=r.uniform(.13,.24); q=r.uniform(.10,.15); lathe([(0,0),(q,0),(q,h_),(q-.01,h_),(q-.01,.01)],st if i%2 else M_('Copper3',(.72,.28,.12),.25,1.),28,'kpot',empty('kp',(x,DI.YK-1.46,1.89)),False)
        box((-1.6,DI.YK-1.6,1.0),(1.6,DI.YK-1.1,1.04),st,'ktop',.004); box((-.2,DI.YK-1.6,1.04),(.55,DI.YK-1.30,1.40),R.M['black'],'oven',.01); box((-.12,DI.YK-1.305,1.10),(.47,DI.YK-1.295,1.32),M_('OvenG',(1.,.42,.10),.4,emit=2.2),'oveng')
    return R
def pancakes(n=5,honey=1.):
    """a stack on a plate, origin under the plate"""
    e=empty('stack'); e.rotation_mode='QUATERNION'; DI.plate(.150).parent=e; c=FD.noisy('Pancake',[(.30,(.62,.36,.12)),(.55,(.42,.17,.035)),(.8,(.30,.10,.02))],16,.6,.3,.002); s=M_('PanSide',(.80,.60,.30),.7); r=random.Random(3); z=.012
    for i in range(n):
        x,y=r.uniform(-.006,.006),r.uniform(-.006,.006); a=.098-.003*i; o=lathe([(0,.0),(a*.94,.0),(a,.004),(a+.001,.009),(a,.014),(a*.94,.018),(0,.0185)],c,40,'pan',None,False); o.data.materials.append(s); [setattr(p,'material_index',1) for p in o.data.polygons if abs(p.normal.z)<.6]; o.location=(x,y,z); o.parent=e; z+=.0175
    b=prim('box',V((.012,.004,z+.010)),(.040,.036,.016),M_('Butter',(.95,.78,.30),.35,Subsurface_Weight=.3,Subsurface_Scale=.01),(0,0,.5),.004); b.parent=e; e['top']=z
    if honey: under(pool(z,.085*honey),e)
    return e
def hon(): return M_('Honey',(.80,.27,.008),.05,Coat_Weight=1.,Subsurface_Weight=.25,Subsurface_Scale=.012,Transmission_Weight=.25,Emission_Color=(1.,.30,.0,1.),Emission_Strength=.05)
def pool(z,R,seed=2,drip=1):
    """honey lying on top of a stack and running down the side"""
    r=random.Random(seed); L=[]; n=48; ph=[r.uniform(0,6) for _ in range(3)]; P=[(0,0,z+.0085)]
    for q in(.5,.85,1.): P+=[(R*q*(1+.12*sin(3*a+ph[0])+.08*sin(5*a+ph[1]))*cos(a),R*q*(1+.12*sin(3*a+ph[0])+.08*sin(5*a+ph[1]))*sin(a),z+(.0085,.0075,.0005)[(q>.6)+(q>.9)]) for a in(2*pi*j/n for j in range(n))]
    F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(2) for j in range(n)]; L.append(mesh('pool',P,F,hon()))
    if drip:
        for a,l in((-1.45,.060),(-.75,.040),(-2.2,.075),(.3,.05),(2.4,.06)): c,s=cos(a),sin(a); L.append(tube([(.075*c,.075*s,z+.004),(.094*c,.094*s,z+.002),(.103*c,.103*s,z-.012),(.104*c,.104*s,z-l*.6),(.104*c,.104*s,z-l)],[.008,.009,.0085,.0075,.0105],hon(),10,'drip')); L.append(prim('sph',V((.104*c,.104*s,z-l)),(.022,.020,.024),hon()))
    view(); return NO.joined(L,'pool')
def web(a,b,c,n=8,k=9,r=.0010):
    """a cobweb in the corner a, stretched between a-b and a-c"""
    a,b,c=V(a),V(b),V(c); m=M_('Web',(.90,.90,.92),.6,Emission_Color=(1,1,1,1.),Emission_Strength=.12); L=[]; ray=[a.lerp(b.lerp(c,i/(n-1)),1.-.10*sin(pi*i/(n-1))) for i in range(n)]
    for q in ray: L.append(tube([a,a.lerp(q,.5)+V((0,0,-.004)),q],r*1.2,m,5,'w'))
    for j in range(1,k): u=(j/k)**.85; pts=[]; [pts.extend([a.lerp(ray[i],u),a.lerp(ray[i].lerp(ray[i+1],.5),u*.93)+V((0,0,-.006*u))]) for i in range(n-1)]; pts.append(a.lerp(ray[-1],u)); L.append(tube(pts,r,m,4,'w'))
    return L
def menu():
    """a big menu that opens like a book. Origin at the bottom of the fold, faces -Y"""
    e=empty('menu'); e.rotation_mode='QUATERNION'; c=M_('MenuC',(.42,.012,.016),.35,Coat_Weight=.4); p=M_('MenuP',(.88,.83,.70),.7)
    for sx in(-1,1): h=empty('leaf'); h.parent=e; h.rotation_euler=(0,0,sx*.22); lo,hi=sorted((0,sx*.255)); under(box((lo,-.003,0),(hi,0,.40),c,'mc',.002),h); under(box((lo+.006,0,.006),(hi-.006,.0015,.394),p,'mp'),h); sx>0 or under(words("DOREEN'S",(-.128,-.0036,.27),.050,M_('MenuG',(.95,.72,.30),.3,.6),font=FAT),h); sx<0 or under(words("DINER",(.128,-.0036,.27),.050,M_('MenuG',(.95,.72,.30),.3,.6),font=FAT),h)
    return e
# ------------------------------------------------------------------ 3. the shoe shop
BX=(-1.05,1.05); BW=.52; YB=2.3; YF=YB-.52
def shoebox(cols=0,lid=True,label='SINGLE',open_=False):
    """origin in the middle of the bottom, label towards -Y"""
    e=empty('sbox'); e.rotation_mode='QUATERNION'; P=[((.86,.30,.42),(.60,.03,.10)),((.90,.82,.74),(.62,.02,.06)),((.55,.03,.08),(.90,.80,.74)),((.93,.62,.66),(.66,.04,.12))][cols%4]; a=M_('BoxA%d'%(cols%4),P[0],.6); b=M_('BoxB%d'%(cols%4),P[1],.55); w,d,h=.10,.17,.115
    under(boxes([((-w,-d,0),(w,d,.004)),((-w,-d,0),(w,-d+.004,h)),((-w,d-.004,0),(w,d,h)),((-w,-d,0),(-w+.004,d,h)),((w-.004,-d,0),(w,d,h))] if open_ else [((-w,-d,0),(w,d,h))],a,'sb',.002),e)
    if lid: under(box((-w-.004,-d-.004,h-.030),(w+.004,d+.004,h+.006),b,'sl',.003),e)
    H=under(heart(.052,.003,b),e); H.location=(-.055,-d-.0035 if not lid else -d-.003,.045); t=under(words(label,(.024,-d-.002,.044),.030,b,font=INTER),e); return e
def shop(W):
    base.stage((768,432),6); N.night((.03,.02,.025),.5); wl=mat('PinkW',(.60,.15,.23),.85); st=mat('PinkS',(.80,.36,.42),.85); wh=mat('WhiteS',(.86,.80,.76),.4); g=M_('GoldH',(1.,.66,.16),.16,1.); fl=O.tiles('Heartfl',(.84,.74,.70),(.62,.16,.22),2.5,2.5) if 0 else mat('FloorS',(.62,.40,.38),.25,Coat_Weight=.4)
    box((-4,-5,-.05),(4,3,0),fl,'floor'); box((-4,YB+.55,0),(4,YB+.65,3.4),wl,'wall'); box((-4,-5,3.3),(4,3,3.35),wh,'ceil')
    for i in range(20): x=-3.9+i*.41; box((x,YB+.545,0),(x+.20,YB+.551,3.4),st,'str')
    for sx in(-1,1): box((sx*3.0-.05,-5,0),(sx*3.0+.05,3,3.4),wl,'side')
    if W.get('shelves',1):          # single shoes, each on its own little shelf, waiting
        r=random.Random(5); xs=[-2.55,-2.05,2.05,2.55] if W.get('booths') else [-2.5,-2.0,-1.5,-1.0,-.5,0,.5,1.0,1.5,2.0,2.5]
        for z in(.62,1.08,1.54,2.0):
            a=[(-2.85,-1.75),(1.75,2.85)] if W.get('booths') else [(-2.85,2.85)]
            for x0,x1 in a: box((x0,YB+.20,z),(x1,YB+.55,z+.028),wh,'shelf',.004)
            for x in xs:
                q=r.random()
                if q<.62: s=shoe(); s.location=(x+r.uniform(-.03,.03),YB+.36,z+.029); s.rotation_quaternion=Quaternion((0,0,1),r.choice((1.2,-1.2,.9,-.8))+.0); s.location.x+=.10*(1 if s.rotation_quaternion.z<0 else -1)
                else: b=shoebox(r.randrange(4)); b.location=(x,YB+.39,z+.029)
                if q<.40: t=words('SINGLE',(x,YB+.196,z+.014),.026,M_('InkS',(.62,.02,.06),.5),font=INTER)
    n=mat('NeonS',(1.,.03,.12),.4,emit=2.6); words('SOLE MATES',(0,YB+.44,2.76),.46,n,(90,0,0),FAT,.012)
    for sx in(-1,1): h=heart(.40,.03,n); h.location=(sx*1.62,YB+.45,2.78)
    if W.get('booths'):
        vel=mat('Velvet3',(.42,.006,.030),.7,Sheen_Weight=.9)
        for k,x in enumerate(BX):
            L=[((x-BW-.09,YF,0),(x-BW,YB+.12,2.42),0),((x+BW,YF,0),(x+BW+.09,YB+.12,2.42),0),((x-BW-.09,YF,2.32),(x+BW+.09,YB+.12,2.46),0)]; boxes(L,[g],'fr',.01); box((x-BW,YB+.10,0),(x+BW,YB+.12,2.35),mat('Dark3',(.10,.012,.02),.8),'bk'); h=heart(.34,.05,n); h.location=(x,YF-.01,2.42); words(str(k+1),(x,YF-.04,2.42),.15,wh,font=FAT)
        for k,x in enumerate(BX):
            op=W.get('open',(0,0))[k]; op=op if callable(op) else (lambda t,o=op:o); W.setdefault('_c',[]).append((x,vel,op))
    G.area((0,-2.4,3.1),(0,1.6,1.2),2.6,95,(1,.90,.84)); G.area((-2.4,-1.,2.9),(.4,1.5,1.1),1.4,48,(1,.78,.74)); G.area((2.5,.2,2.6),(0,1.6,1.2),1.0,30,(.95,.80,1.)); G.area((0,1.4,3.1),(0,2.6,1.6),1.8,26,(1,.80,.70))
def curtain(m,x0,x1,z1,y,n=60,fold=.028,k=7.):
    P=[];K=10
    for i in range(K+1):
        for j in range(n+1): u=j/n; P.append((x0+(x1-x0)*u,y+fold*sin(u*2*pi*k)*(.7+.3*i/K),z1*(1-i/K)+.02))
    o=mesh('curtain',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(K) for j in range(n)],m); o.modifiers.new('s','SOLIDIFY').thickness=.006; return o
def spotl(at,to,w,deg=34,col=(1,.93,.84)): return N.spot(at,to,w,deg,col,.06,.5)
# ------------------------------------------------------------------
SETS=('lair','diner','shop'); EXPO=dict(lair=.55,diner=.15,shop=.02)
def heart_tag(txt='SINGLE'):
    """a paper heart on a string"""
    e=empty('htag'); e.rotation_mode='QUATERNION'; h=under(heart(.135,.003,M_('PaperP',(.95,.60,.66),.7)),e); h.location=(0,0,-.10); q=under(words(txt,(0,-.0022,-.098),.030,M_('InkS',(.62,.02,.06),.5),font=INTER),e); under(tube([(0,0,0),(.004,0,-.02),(0,0,-.045)],.0014,M_('PaperP',(.95,.60,.66),.7),6,'str'),e); return e
def rose():
    e=empty('rose'); e.rotation_mode='QUATERNION'; m=M_('RoseR',(.55,.005,.02),.5,Sheen_Weight=.5); [under(prim('sph',V((.012*cos(a*2.4),.012*sin(a*2.4),.004*a)),(.036-.002*a,.030-.002*a,.030),m,(.3*cos(a),.3*sin(a),a)),e) for a in range(6)]; return e
def KEEP_heart(): h=heart(.17,.030,M_('HeartR',(.75,.01,.03),.2,Coat_Weight=1.)); view(); h.data.transform(R_(-1.15,'X')); return h
KEEP=dict(heart=KEEP_heart)
def place(shot,fr,T,key,hide,THING,TICK):
    s=shot['set']; W=shot.get('world',{})
    if s=='lair': lair(W)
    elif s=='diner': THING['room']=diner(shot.get('view','K'))
    elif s=='shop': shop(W)
    if s=='shop':
        for x,m,op in W.pop('_c',[]):
            for sd in(-1,1):
                o=curtain(m,0,BW+.01,2.34,YF+.07); 
                for f in fr: u=op(T(f)); w=1-.80*u; M=Tr((x+(0 if 0 else -BW if sd<0 else BW),0,0))@Matrix.Diagonal((w if sd<0 else -w,1,1,1)); o.matrix_world=M; o.location=M.translation; o.rotation_euler=(0,0,0); o.scale=(w*(1 if sd<0 else -1),1,1); o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
    if W.get('book'): book(*W['book'])
def headm(a,t): return SL.headm(a,t)
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) and v and isinstance(v[0],(list,tuple)) else v
def facing(at,yaw=0,p=0,r=0,s=1.): return Tr(V(at))@R_(math.radians(yaw),'Z')@R_(math.radians(p),'X')@R_(math.radians(r),'Y')@Matrix.Scale(s,4)
def extras(shot,A,fr,T,key,hide,THING,TICK):
    W=shot.get('world',{})
    def hold(o,k):
        """k: who, hand, off (4x4 in the fist) or at (4x4 or f(t)), t0, t1"""
        for f in fr:
            t=T(f)
            if 'who' in k: M=A[k['who']].grip(k['hand'],t)@k.get('off',Matrix.Identity(4))
            else: M=ev(k['at'],t) if callable(k['at']) else k['at']
            key(o,M,f)
            if 't0' in k or 't1' in k: [hide(x,k.get('t0',-9)<=t<k.get('t1',99),f) for x in [o]+list(o.children_recursive) if x.type!='EMPTY']
        return o
    MKO=dict(bag=handbag,mag=magnifier,pancakes=pancakes,menu=menu,shoe=shoe,tag=heart_tag,rose=rose,solved=solved,cup=cup,pad=pad,pot=pot,plate=lambda:_e(DI.plate(.150)),box=shoebox,fork=lambda:DI.fork(),bell=lambda:None,ketchup=lambda:_e(DI.bottle((0,0,0),(.55,.015,.01),'ketchup3')))
    for k in W.get('things',[]):
        o=MKO[k['thing']](**k.get('k',{})); hold(o,k)
        if k.get('name'): THING[k['name']]=[o]+[c for c in o.children_recursive if c.type!='EMPTY'] if o.type!='EMPTY' else [c for c in o.children_recursive if c.type!='EMPTY']
    if 'web' in W:
        for a,b,c in W['web'](A,THING) if callable(W['web']) else W['web']: L=web(a,b,c); W.get('web_t1') and [hide(o,T(f)<W['web_t1'],f) for o in L for f in fr]
    if 'd' in A:
        B=[NN.Bee(i) for i in range(W.get('bees',7))]; a=A['d']
        for f in fr: c=headm(a,T(f))@a.p.hivec; [b.key(f,c,T(f)*W.get('beespeed',1.4)+3) for b in B]
    if 'beeson' in W:         # bees that have moved in on somebody else
        a=A[W['beeson']]; n=W.get('nbees',16); r=random.Random(4); H=[]; hd=a.p.sk['H']; y0=hd[:,1].min()
        for i in range(n):
            b=NN.Bee(40+i)
            if i<n*.62: H.append((b,None)); 
            else:
                while 1:
                    p=hd[r.randrange(len(hd))]
                    if p[1]<y0+.09 and a.p.eye.z-.09<p[2]<a.p.eye.z+.05 and not(abs(abs(p[0])-a.p.eye.x)<.02 and abs(p[2]-a.p.eye.z)<.018): break
                H.append((b,(V(p),r.uniform(0,6))))
        for f in fr:
            t=T(f); M=headm(a,t)
            for i,(b,p) in enumerate(H):
                if p is None: b.key(f,a.point('Head',a.p.eye+V((0,.05,.03)),t),t*1.5+i)
                else: q=a.point('Head',p[0]+V((.004*sin(t*3+i),-.006,.004*cos(t*2+i))),t); b.key(f,q,t); b.e.location=q; b.e.rotation_quaternion=(M.to_quaternion()@Quaternion((1,0,0),1.45)@Quaternion((0,0,1),p[1]+.5*sin(t*2+i))); b.e.keyframe_insert('location',frame=f); b.e.keyframe_insert('rotation_quaternion',frame=f)
    if 'pour' in W:           # honey out of the front door of the hive, onto what is under it
        k=W['pour']; a=A['d']; hv=a.p.hivey,a.p.hivez; to=V(k['to']); LL=[]
        for f in fr:
            t=T(f); p=a.point('Head',V((0,hv[0]-.030,hv[1]-.018)),t); u=smooth((t-k['t0'])/k.get('dur',.35)); LL.append((f,p,u))
        P0=LL[len(LL)//2][1]
        class Pour:
            def __init__(s): s.o=None
            def tick(s,t):
                if s.o: me=s.o.data; bpy.data.objects.remove(s.o); bpy.data.meshes.remove(me); s.o=None
                u=smooth((t-k['t0'])/k.get('dur',.35)) if 't1' not in k or t<k['t1'] else 0
                if u<=.02: return
                p=a.point('Head',V((0,hv[0]-.030,hv[1]-.018)),t); n=26; pts=[]; rr=[]; e=p.lerp(to,u); e.z=p.z+(to.z-p.z)*u; X=(to.xy-p.xy)
                for i in range(n):
                    q=i/(n-1); z=p.z+(e.z-p.z)*q; h=min(1,q*5); g=(1-(1-q)**3); pts.append((p.x+X.x*g+.004*sin(z*30+t*4)*q,p.y+X.y*g+.004*cos(z*26+t*3)*q,z)); rr.append(.018*(1-q)**2+.0080+.004*(q>.96)+.0015*sin(q*20-t*8))
                s.o=tube(pts,rr,hon(),14,'runner_honey')
        TICK.append(Pour())
        if k.get('grow'):
            o=pool(to.z-.006,.085,5,0); o.name='runner_pool'
            o.location=(to.x,to.y,0)
            for f in fr: s=max(.05,smooth((T(f)-k['t0']-.3)/.9)); o.scale=(s*1.05,s*1.05,1); o.keyframe_insert('scale',frame=f)
    if 'hop' in W: pass
    if 'laces' in W:          # two shoes and one bow, which goes where the shoes go
        a,b=W['laces'](A,0.); L0=(b-a).length; h=L0/2; a,b=V((-h,0,0)),V((h,0,0)); m=M_('Lace',(.92,.88,.82),.7); c=V((0,0,0)); e=empty('lace'); e.rotation_mode='QUATERNION'; L=[tube([a,a.lerp(c,.5)+V((0,0,-.02)),c+V((0,0,-.010)),b.lerp(c,.5)+V((0,0,-.02)),b],.0055,m,8,'lace')]
        loop=lambda sx:[c+V((sx*.105*sin(q/2),-.022-.035*sin(q/2),.034*sin(q)+.012*sin(q/2)-.004)) for q in np.linspace(0,2*pi,17)]
        for sx in(-1,1): L+=[tube(loop(sx),.0058,m,10,'bow'),tube([c+V((0,-.02,-.004)),c+V((sx*.035,-.07,-.02)),c+V((sx*.06,-.10,-.045))],.0052,m,8,'end')]
        for o in L: o.parent=e
        for f in fr:
            a,b=W['laces'](A,T(f)); d=b-a; key(e,Tr(a.lerp(b,.5))@V((1,0,0)).rotation_difference(d).to_matrix().to_4x4()@Matrix.Diagonal((d.length/L0,1,1,1)),f)
    for who,t0 in W.get('unseen',{}).items():
        for o in [A[who].p.rig]+list(A[who].p.rig.children_recursive)+list(A[who].p.parts.values()):
            if o.type!='EMPTY' and o.type!='ARMATURE': [hide(o,T(f)>=t0,f) for f in fr]
    if 'boxes' in W:          # shoeboxes, lying about or in the air
        for i,(p,q,s) in enumerate(W['boxes']):
            o=shoebox(i,lid=s!=2,open_=s==2); 
            for f in fr: key(o,W['boxfly'](i,T(f),p,q) if 'boxfly' in W else facing(p,*q),f)
    if 'drops' in W:          # tears that leave him sideways
        a=A['v']; w=M_('Tear',(.62,.82,.98),.03,Coat_Weight=1.); r=random.Random(2)
        for i in range(W['drops']):
            sx=(-1,1)[i%2]; o=prim('sph',V((0,0,0)),(.017,.017,.022),w); per=.8; ph=r.uniform(0,per); vx,vy,vz=sx*r.uniform(.5,1.1),r.uniform(-1.2,-.4),r.uniform(.6,1.4)
            for f in fr:
                t=T(f); u=(t+ph)%per; b=t-u; p=a.point('Head',a.p.eye+V((sx*a.p.eye.x*0+ (sx*.030),-.03,-.01)),max(0,b)); R=a.world(t).to_3x3(); o.location=p+R@V((vx*u,vy*u,vz*u-4.9*u*u)); o.keyframe_insert('location',frame=f)
    if 'confetti' in W:
        r=random.Random(9); m=[M_('Conf%d'%i,c,.5) for i,c in enumerate(((.8,.02,.08),(.95,.55,.62),(.95,.85,.80)))]; x,y,z,s=W['confetti']
        for i in range(70):
            o=heart(.040,.002,m[i%3],'conf'); p=V((x+r.gauss(0,s),y+r.gauss(0,s*.6),z+r.uniform(-.6,.9))); w=r.uniform(-4,4); ph=r.uniform(0,6)
            for f in fr: t=T(f); key(o,Tr(p+V((.05*sin(t*3+ph),0,-.55*t)))@R_(w*t+ph,'Z')@R_(ph+t*2,'X'),f)
def _e(o): e=empty('e'); e.rotation_mode='QUATERNION'; o.parent=e; return e
def solved():
    """a case file, stamped"""
    e=empty('file'); e.rotation_mode='QUATERNION'; under(box((-.16,-.004,-.11),(.16,.004,.11),M_('Folder3',(.78,.58,.28),.7),'fo',.002),e); under(box((-.16,-.004,.11),(-.04,.004,.135),M_('Folder3',(.78,.58,.28),.7),'tab',.002),e); r=M_('Stamp3',(.70,.012,.02),.6); t=under(words('SOLVED',(0,-.0055,0),.078,r,(90,0,0),INTER),e); t.rotation_euler=(pi/2,.18,0)
    L=[(-.145,.045),(.145,.045),(.145,-.05),(-.145,-.05),(-.145,.045)]; q=under(tube([(x,0,z) for x,z in L],.0035,r,6,'fr'),e); q.location=(0,-.0055,0); q.rotation_euler=(0,.18,0); return e
def cup():
    e=empty('cup'); e.rotation_mode='QUATERNION'; w=M_('WhiteC',(.80,.79,.76),.2,Coat_Weight=.6); lathe([(0,0),(.034,0),(.040,.006),(.043,.088),(.039,.088),(.036,.012),(0,.010)],w,28,'cup',e,False); lathe([(0,.070),(.0378,.070)],M_('CoffeeS',(.035,.012,.005),.05,Coat_Weight=1.),28,'cf',e,False); under(tube([(.040,0,.072),(.062,0,.066),(.066,0,.045),(.056,0,.026),(.038,0,.022)],.0055,w,8,'hd'),e); return e
def pad():
    e=empty('pad'); e.rotation_mode='QUATERNION'; under(box((-.045,-.004,-.065),(.045,.004,.065),M_('Pad3',(.86,.88,.74),.8),'pad',.001),e); under(box((-.046,-.006,.052),(.046,.006,.067),M_('PadT',(.10,.25,.16),.6),'padt',.001),e); return e
def pot():
    e=empty('pot'); e.rotation_mode='QUATERNION'; lathe([(0,0),(.070,0),(.084,.03),(.082,.075),(.052,.125),(.055,.14),(0,.14)],M_('CoffeeG',(.05,.018,.008),.03,Coat_Weight=1.),32,'pot',e,False); lathe([(.053,.128),(.060,.142),(.050,.150),(0,.152)],M_('PotH',(.75,.18,.02),.4),32,'lid',e,False); under(tube([(-.050,0,.135),(-.105,0,.125),(-.112,0,.07),(-.080,0,.03)],.009,M_('PotH',(.75,.18,.02),.4),10,'h'),e); return e
