"""I SAW THAT: Eye Witness orders a pizza at Tony's, where the kitchen is open and he can see everything.
MAKE[letter](d) builds a person: e Eye Witness, c the pizza cook, p Pig Man. pizza() builds the shop; title() the pizza box card.
The things that move (the dough, the trash-can lid, the raccoon, spit, mud) are set per shot and played by extras()."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, noir as N, people as Q, opinion as O, noise as NO, food as FD, ew, folk as FO
from base import box, boxes, mesh, tube, lathe
from people import mat
from setpieces import text
from motion import curve, smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__))
M_=O.M_; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
# ------------------------------------------------------------------ where things are
CT=.95                 # counter top
CY=(0.,.62)            # counter front and back
DO=(0.,.30)            # where the dough sits on the counter
CK=(0.,.86)            # the cook
EW=(0.,-.44)           # Eye Witness at the counter
PG=(.95,-1.40)         # Pig Man, next in line
TC=(1.12,1.10); TR=.23; TH=.74     # the trash can, its radius and height
PD=(2.05,2.02)         # the mud puddle, just inside the back door
DOOR=(1.60,2.50)       # the back door, x from and to
Y1=2.4; YF=-2.30       # back wall, front wall (the window)
WIN=(-1.75,1.45,.55,2.35)
# ------------------------------------------------------------------ people
def witness(d): return ew.witness()
def cook(d):
    """Tony's cook: a big man in kitchen whites and a tall paper hat, with a mustache"""
    NO.CR.base['expressions']={**NO.CR.base['expressions'],'manic':{'eye-left-opened-up':1.6,'eye-right-opened-up':1.6,'nose-compression':.7,'eyebrows-left-extern-up':.6,'eyebrows-right-extern-up':.6}}
    h=NO.man('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02','outfit_male_worksuit01',(.88,.87,.84),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-round':.6},{'eyebrows-left-down':.2,'eyebrows-right-down':.2},shoes=(.02,.02,.02))
    w=M_('PaperHat',(.93,.92,.89),.8); sk=h.sk; r=sk['w']+.012; z=sk['top']-.05
    band=lathe([(r,0),(r+.004,.055),(r+.002,.06),(0,.06)],w,36,'hatband',cap=False)
    puff=lathe([(r-.002,.05),(r+.03,.09),(r+.045,.15),(r+.03,.20),(r-.03,.215),(0,.22)],w,36,'hatpuff')
    for o in(band,puff): o.location=(0,sk['y'],z)
    m=M_('Stache',(.06,.035,.02),.7,Sheen_Weight=.6); mo=h.sk_mouth if getattr(h,'sk_mouth',None) is not None else V((0,sk['f']+.01,sk['top']-.165))
    L=[]
    for sx in(-1,1): L.append(tube([(0,mo.y-.006,mo.z+.022),(sx*.022,mo.y-.004,mo.z+.020),(sx*.045,mo.y+.006,mo.z+.006),(sx*.058,mo.y+.016,mo.z-.012)],[.011,.012,.009,.004],m,10,'stache'))
    bpy.context.view_layer.update(); h.rigid('Head',[band,puff]+L,'hat'); brows(h,m); return h
def brows(h,m):
    """two brows like small mustaches. manic: down in the middle; yell: they jump; shock: up in the middle"""
    e=h.mk['eye'] if hasattr(h,'mk') else __import__('cast').K.landmarks(h)['eye']; H=h.sk['H']; L=[]
    def front(x,z): q=H[(np.abs(H[:,0]-x)<.010)&(np.abs(H[:,2]-z)<.008)]; return float(q[:,1].min()) if len(q) else e[1]-.02
    for sx in(-1,1):
        P=[(x,z) for x,z in((e[0]-.022,e[2]+.022),(e[0]-.006,e[2]+.027),(e[0]+.012,e[2]+.031),(e[0]+.026,e[2]+.030))]; L.append(tube([(sx*x,front(x,z)-.001,z) for x,z in P],[.0055,.0075,.0068,.0025],m,10,'brow'))
    bpy.context.view_layer.update(); ob=h.rigid('Head',L,'brows'); v=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); u=np.clip((np.abs(v[:,0])-(e[0]-.024))/.052,0,1)
    if not ob.data.shape_keys: ob.shape_key_add(name='Basis')
    for n,f in dict(manic=-.014+.026*u,yell=.010+.012*u,shock=.017-.012*u).items(): x=v.copy(); x[:,2]+=f; k=ob.shape_key_add(name=n); k.data.foreach_set('co',x.ravel()); k.value=0
    for n in('eyebrows','brow'):
        if n in h.parts: h.parts[n].hide_render=True
def pig(d): h=FO.pig(light=True); h.sk_mouth=h.mouth; return h
def shrimp_(d): import shrimp as S; return S.shrimp()
MAKE=dict(e=witness,c=cook,p=pig,s=shrimp_)
def paper_hat():
    """the cook's tall paper hat on its own, sitting on z=0"""
    w=M_('PaperHat',(.93,.92,.89),.8); r=.105
    a=lathe([(r,0),(r+.004,.055),(r+.002,.06),(0,.06)],w,36,'hatband2',cap=False); b=lathe([(r-.002,.05),(r+.03,.09),(r+.045,.15),(r+.03,.20),(r-.03,.215),(0,.22)],w,36,'hatpuff2'); b.parent=a; return a
PEP=lambda:FD.noisy('Pepperoni',[(.3,(.42,.035,.018)),(.6,(.56,.055,.025)),(.78,(.70,.16,.08))],70,.34,.35,.0015,Coat_Weight=.35)
def baked(o,r=.172):
    """sauce, cheese and pepperoni on a crust"""
    rn=random.Random(4); ch=FD.noisy('Mozz',[(.30,(.80,.30,.06)),(.48,(.93,.66,.24)),(.70,(.96,.80,.42))],14,.34,.5,.003,Coat_Weight=.45,Coat_Roughness=.15,Subsurface_Weight=.2,Subsurface_Scale=.004)
    n=60; sa=[(0,0,.0275)]+[((r*.90+.004*sin(9*a)+.003*sin(5*a+1))*cos(a),(r*.90+.004*sin(9*a)+.003*sin(5*a+1))*sin(a),.0262) for a in np.linspace(0,2*pi,n,False)]
    q=mesh('psauce',sa,[(0,i+1,(i+1)%n+1) for i in range(n)],M_('PSauce',(.50,.035,.010),.25,Coat_Weight=.5)); q.parent=o
    P=[(0,0,.034)]; F=[]
    for k,(u,z) in enumerate(((.45,.034),(.80,.0325),(.92,.027))):
        for i in range(n): a=2*pi*i/n; w=1+(.035*sin(7*a+2)+.025*sin(13*a))*u; P.append((r*.90*u*w*cos(a),r*.90*u*w*sin(a),z+.0012*sin(5*a+k)))
    F=[(0,i+1,(i+1)%n+1) for i in range(n)]+[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for k in(0,1) for i in range(n)]
    q=mesh('pcheese',P,F,ch); FD.own(q.data); q.parent=o
    for x,y in [(0,.01)]+[(.075*cos(a),.075*sin(a)) for a in np.arange(.3,6.2,1.25)]+[(.128*cos(a),.128*sin(a)) for a in np.arange(.0,6.2,.785)]:
        g=lathe([(0,.0015),(.017,.0012),(.0205,.0035),(.021,.002),(.0195,0)],PEP(),22,'pep'); FD.own(g.data); g.location=(x+rn.uniform(-.006,.006),y+rn.uniform(-.006,.006),.0335 if x*x+y*y<.012 else .032); g.rotation_euler=(rn.uniform(-.06,.06),rn.uniform(-.06,.06),0); g.parent=o
# ------------------------------------------------------------------ materials
def checker(name,a,b,size=.30):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; g=n.new('ShaderNodeNewGeometry'); c=n.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/size; c.inputs['Color1'].default_value=(*a,1); c.inputs['Color2'].default_value=(*b,1)
    s=n.new('ShaderNodeVectorMath'); s.operation='MULTIPLY'; s.inputs[1].default_value=(1,1,0); L.new(g.outputs['Position'],s.inputs[0]); L.new(s.outputs[0],c.inputs['Vector'])
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; L.new(g.outputs['Position'],nz.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.25; L.new(c.outputs['Color'],mx.inputs[6]); L.new(nz.outputs['Color'],mx.inputs[7]); L.new(mx.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.32; return m
def steel(): return M_('Steel',(.62,.62,.60),.28,1.)
def dough_mat(kind):
    if kind=='plain': return M_('Dough',(.86,.74,.52),.6,Subsurface_Weight=.15,Subsurface_Scale=.01)
    m=M_('Dough_'+kind,(.86,.74,.52),.6); t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']
    if len(n)>2: return m
    g=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9 if kind=='mud' else 5; nz.inputs['Detail'].default_value=6; L.new(g.outputs['Object'],nz.inputs[0])
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; L.new(nz.outputs[0],r.inputs[0])
    if kind=='mud': e[0].position=.40; e[0].color=(.86,.74,.52,1); e[1].position=.46; e[1].color=(.13,.08,.035,1)
    else: e[0].position=.52; e[0].color=(.80,.70,.48,1); e[1].position=.70; e[1].color=(.25,.22,.10,1)   # trash: grey-green smears
    L.new(r.outputs[0],p.inputs['Base Color']); rr=n.new('ShaderNodeMapRange'); L.new(r.outputs[0],rr.inputs[0]); rr.inputs[3].default_value=.55; rr.inputs[4].default_value=.15 if kind=='mud' else .5; L.new(rr.outputs[0],p.inputs['Roughness']); return m
# ------------------------------------------------------------------ props
CRUST=lambda:FD.noisy('Crust',[(.30,(.36,.14,.035)),(.52,(.66,.36,.12)),(.75,(.82,.56,.26))],16,.55,.5,.003)
def dough(kind='plain'):
    """a flattened pizza dough, faces up, centred on its middle bottom. kind: plain, mud (and spit on top), trash (mud, spit, a banana peel)"""
    o=lathe([(0,0),(.16,0),(.172,.006),(.175,.016),(.165,.024),(.13,.026),(0,.022)],CRUST() if kind[:5]=='pizza' else dough_mat(kind),40,'dough'); o['dough']=kind
    if kind[:5]=='pizza': FD.own(o.data); baked(o)
    if kind in('spit','mud','trash','pizzaspit'):     # the spit stays on it
        g=lathe([(0,0),(.018,0),(.020,.003),(.012,.007),(0,.008)],M_('Spit',(.90,.94,.93),.04,Transmission_Weight=.25,Subsurface_Weight=.4,Subsurface_Scale=.01,Coat_Weight=1.),18,'spit'); g.location=(.03,-.02,.036 if kind=='pizzaspit' else .023); g.scale=(1.9,1.5,1.3) if kind=='pizzaspit' else (1.2,.9,1); g.parent=o
    if kind=='trash':
        y=M_('Peel',(.80,.62,.10),.5); b=M_('PeelB',(.25,.16,.04),.6)
        for i,a in enumerate((0,2.2,4.1)): q=tube([(-.06,.04,.03),(-.06+.05*cos(a),.04+.05*sin(a),.035),(-.06+.09*cos(a+.3),.04+.09*sin(a+.3),.026)],[.013,.012,.006],y,8,'peel'); q.parent=o
        tube([(-.06,.04,.03),(-.06,.045,.06)],.006,b,6,'stem').parent=o
        for i in range(4): c=Q.prim('box',V((.05-.03*i,.07+.02*i,.028)),(.03,.02,.002),M_('Wrapper',(.70,.08,.05),.4),rot=(0,0,i),bevel=0); c.parent=o
    return o
def can():
    """a dented steel trash can with a hinged lid. Returns (body objects, lid)"""
    s=M_('CanSteel',(.42,.42,.40),.42,1.); r,h=TR,TH; L=[]
    b=lathe([(r*.86,0),(r*.88,.01),(r,h*.96),(r*1.02,h),(r*.98,h),(r*.84,.02),(0,.02)],s,40,'can'); b.location=(*TC,0); L.append(b)
    for z in(.18,.40,.58): q=lathe([(r*(.88+.12*z/h)+.004,z-.012),(r*(.88+.12*z/h)+.008,z),(r*(.88+.12*z/h)+.004,z+.012)],s,40,'rib',cap=False); q.location=(*TC,0); L.append(q)
    inside=lathe([(0,.05),(r*.95,.05)],M_('CanDark',(.02,.02,.015),.9),30,'murk'); inside.location=(*TC,h*.80); L.append(inside)
    lid=lathe([(r*1.06,0),(r*1.06,.02),(r*.85,.05),(r*.3,.07),(0,.075)],s,40,'lid'); hdl=tube([(-.06,0,.075),(-.06,0,.10),(.06,0,.10),(.06,0,.075)],.008,s,8,'handle'); hdl.parent=lid
    return L,lid
def lid_matrix(a):
    """the lid, opened by a radians about a hinge at the back of the can"""
    return Tr((TC[0],TC[1]+TR,TH))@R_(-a,'X')@Tr((0,-TR,0))
def tipm(tp,t):
    """the can lifted over the counter and tipped out towards the customers: tp=(t0,seconds)"""
    if not tp: return Matrix.Identity(4)
    u=smooth((t-tp[0])/tp[1]); c=V((*TC,TH/2)); to=V((DO[0]+.15,.80,CT+.55)); return Tr(c.lerp(to,u))@R_(2.1*u,'X')@Tr(-c)
def raccoon(size=.62):
    d=np.load(HERE+'/animals_data/raccoon.npz'); me=bpy.data.meshes.new('raccoon'); Vt=d['V']*(size/.85); me.from_pydata(Vt.tolist(),[],d['F'].tolist()); me.shade_smooth(); c=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); c.data.foreach_set('color',d['K'].ravel())
    m=bpy.data.materials.new('Coat_raccoon'); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; a=n.new('ShaderNodeAttribute'); a.attribute_name='Color'; L.new(a.outputs['Color'],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; p.inputs['Sheen Weight'].default_value=.3; me.materials.append(m)
    o=base.link(bpy.data.objects.new('raccoon',me)); return o
def pizza_box(open_=0.,words=True):
    """a pizza box; the lid is hinged at the back (+Y) and, closed, covers the base. The words are on top of the lid."""
    k=M_('Card',(.70,.52,.32),.85); x=.22; L=[box((-x,-x,0),(x,x,.045),k,'boxbase',.002)]
    lid=box((-x,-2*x,0),(x,0,.006),k,'boxlid',.002); lid.location=(0,x,.045); lid.rotation_euler=((pi/2+.25)*open_,0,0)
    if words:
        r=M_('BoxInk',(.62,.05,.04),.6); t=text('I SAW THAT',(0,-x-.12,.0065),.058,r,(0,0,0),.0005); t.parent=lid; e=text("TONY'S PIZZA",(0,-x+.15,.0065),.026,r,(0,0,0),.0005); e.parent=lid
        ey=lathe([(.075,0),(.075,.0003)],M_('BoxEyeW',(.92,.90,.84),.6),32,'boxeye'); ey.location=(0,-x+.04,.0067); ey.scale=(1,.55,1); ey.parent=lid
        ir=lathe([(.034,0),(.034,.0003)],M_('BoxIris',(.15,.45,.25),.6),24,'boxiris'); ir.location=(0,-x+.04,.0071); ir.parent=lid
        pu=lathe([(.016,0),(.016,.0003)],M_('BoxPupil',(.02,.02,.02),.6),24,'boxpupil'); pu.location=(0,-x+.04,.0075); pu.parent=lid
    L.append(lid); return L
def menu():
    bd=M_('MenuBoard',(.03,.03,.035),.6); box((-.20,Y1-.03,1.62),(1.40,Y1,2.62),bd,'menu'); w=M_('Chalk',(.92,.90,.82),.8,emit=.4); y_=M_('ChalkY',(.95,.75,.20),.8,emit=.5)
    text("TONY'S PIZZA",(.60,Y1-.032,2.46),.17,y_,(90,0,0),.001)
    for i,(a,b) in enumerate((('PLAIN','10.99'),('PEPPERONI','12.99'),('EVERYTHING','14.99'),('NO SUBSTITUTIONS',''))):
        text(a,(-.05,Y1-.032,2.24-i*.16),.085,w,(90,0,0),.0005,align='LEFT'); b and text(b,(1.25,Y1-.032,2.24-i*.16),.085,w,(90,0,0),.0005,align='RIGHT')
def oven():
    br=base.texmat('OvenBrick','red_brick',.9,(.95,.70,.60)); x0,x1=-1.55,-.35; boxes([((x0,1.85,0),(x1,Y1,.55),0),((x0,1.85,1.30),(x1,Y1,1.95),0),((x0,1.85,.55),(x0+.30,Y1,1.30),0),((x1-.30,1.85,.55),(x1,Y1,1.30),0)],[br],'oven')
    box((x0+.30,2.05,.55),(x1-.30,Y1,1.30),M_('OvenFire',(1.,.27,.03),.9,emit=.75),'fire'); box((x0-.02,1.83,.52),(x1+.02,1.86,.58),M_('OvenLip',(.08,.07,.07),.4,.6),'lip')
    box((x0+.15,1.85,1.95),(x1-.15,Y1,2.95),M_('Flue',(.30,.30,.30),.4,.8),'flue')
    N.point(((x0+x1)/2,1.75,.90),45,(1,.45,.15),.25)
def door():
    """the back door, open onto a rainy night: a dark yard, a wet step"""
    x0,x1=DOOR; fr=M_('DoorFrame',(.20,.32,.22),.5); box((x0-.08,Y1-.06,0),(x0,Y1+.02,2.18),fr,'jamb'); box((x1,Y1-.06,0),(x1+.08,Y1+.02,2.18),fr,'jamb'); box((x0-.08,Y1-.06,2.10),(x1+.08,Y1+.02,2.18),fr,'head')
    lf=box((0,0,0),(x1-x0-.02,.045,2.08),M_('DoorLeaf',(.24,.40,.28),.45),'leaf',.006); lf.matrix_world=Tr((x1,Y1-.02,0))@R_(pi*.62,'Z')
    box((x0-1,Y1+.9,0),(x1+1,Y1+.95,3),M_('Yard',(.02,.03,.05),.9,emit=.25),'yard'); box((x0-.3,Y1,-.02),(x1+.3,Y1+.9,0),M_('WetStep',(.04,.04,.05),.08),'step')
    G.area(((x0+x1)/2,Y1+.6,2.0),((x0+x1)/2,1.4,0),.8,25,(.45,.55,.9))
def puddle():
    r=random.Random(5); P=[]; n=40
    for i in range(n): a=2*pi*i/n; k=.30+.05*sin(3*a+1)+.03*sin(7*a)+r.uniform(-.01,.01); P.append((PD[0]+k*cos(a)*1.25,PD[1]+k*sin(a)*.8,.003))
    mesh('puddle',[(PD[0],PD[1],.004)]+P,[(0,i+1,(i+1)%n+1) for i in range(n)],M_('Mud',(.10,.06,.03),.06,Coat_Weight=1.,Coat_Roughness=.02))
    for i in range(7): a=r.uniform(0,6.28); d=r.uniform(.45,.7); o=Q.prim('cyl',V((PD[0]+d*cos(a),PD[1]+d*sin(a)*.7,.002)),(.09,.07,.003),M_('Mud',(.10,.06,.03),.06),bevel=0); o.scale.x*=r.uniform(.4,1.2)
    for i in range(4): box((PD[0]-.35+i*.32,PD[1]-.25-i*.42,0),(PD[0]-.27+i*.32,PD[1]-.08-i*.42,.003),M_('MudPrint',(.13,.08,.04),.4),'print')
def front():
    """the front wall with its big window and the night street outside"""
    w=M_('PzWall',(.80,.70,.52),.8); x0,x1,z0,z1=WIN; Y=YF
    boxes([((-2.8,Y-.1,0),(x0,Y,3),0),((x1,Y-.1,0),(2.8,Y,3),0),((x0,Y-.1,0),(x1,Y,z0),0),((x0,Y-.1,z1),(x1,Y,3),0)],[w],'frontwall')
    gl=mat('PzGlass',(.9,.95,.95),.0,Transmission_Weight=1.,IOR=1.5); box((x0,Y-.06,z0),(x1,Y-.05,z1),gl,'window')
    fr=M_('WinRed',(.55,.06,.05),.4); boxes([((x0-.04,Y-.12,z0-.04),(x1+.04,Y+.02,z0),0),((x0-.04,Y-.12,z1),(x1+.04,Y+.02,z1+.04),0),((x0-.04,Y-.12,z0),(x0,Y+.02,z1),0),((x1,Y-.12,z0),(x1+.04,Y+.02,z1),0)],[fr],'winframe')
    gold=M_('Gilt',(.95,.68,.20),.25,1.); t=text("TONY'S",(-.15,Y-.045,1.95),.30,gold,(90,0,0),.002); s=text('PIZZA',(-.15,Y-.045,1.67),.18,gold,(90,0,0),.002)
    st=M_('StreetNight',(.02,.03,.07),.9,emit=.35); box((-6,Y-3.0,0),(6,Y-2.9,4),st,'street'); box((-6,Y-3,-.02),(6,Y-.1,0),M_('Sidewalk',(.05,.05,.06),.3),'walk')
    N.point((2.2,Y-1.6,2.6),40,(1,.75,.45),.1); box((2.15,Y-1.65,0),(2.22,Y-1.58,2.6),M_('PoleN',(.05,.05,.05),.4,.6),'pole')
def counter():
    rd=M_('CounterRed',(.50,.05,.04),.4,Coat_Weight=.5); x0,x1=-1.75,1.75; y0,y1=CY
    box((x0,y0+.03,0),(x1,y1,CT-.03),rd,'counter',.01); box((x0-.02,y0,CT-.03),(x1+.02,y1+.02,CT),steel(),'ctop',.004)
    boxes([((x0,y0+.02,z),(x1,y0+.03,z+.02),0) for z in(.25,.55)],[M_('Chrome',(.75,.75,.74),.15,1.)],'trim')
    # on it: the register, shakers, a stack of boxes; under the cook's hands a floured board
    reg=box((-1.45,.12,CT),(-1.05,.50,CT+.18),M_('Register',(.10,.10,.11),.4,.3),'register',.01); box((-1.40,.14,CT+.18),(-1.10,.30,CT+.26),M_('RegScreen',(.10,.30,.12),.3,emit=1.2),'screen')
    for i,(x,c) in enumerate(((-.78,(.85,.84,.80)),(-.70,(.62,.10,.05)))): g=lathe([(.025,0),(.025,.11),(.018,.14),(0,.145)],mat('Shaker%d'%i,c,.3,Transmission_Weight=.2),16,'shaker'); g.location=(x,.15,CT)
    for i in range(5): box((.95,.15-i*.002,CT+i*.05),(1.40,.55,CT+i*.05+.045),M_('Card',(.70,.52,.32),.85),'pbox',.002)
    box((-.42,.08,CT),(.42,.56,CT+.012),M_('Board',(.62,.44,.26),.6),'board',.004)
    for i in range(60): r=random.Random(i); Q.prim('sph',V((r.uniform(-.38,.38),r.uniform(.10,.54),CT+.013)),(.02,.02,.002),M_('Flour',(.95,.94,.90),.9),bevel=0,seg=6)
    # the line on the floor where you wait
    box((-1.2,-1.0,0),(1.6,-.97,.002),M_('Tape',(.85,.65,.10),.5),'tape')
def shop():
    """Tony's Pizza at night. Counter across the room, the open kitchen behind it, the window behind the customers"""
    base.stage((768,432),6); N.night((.02,.025,.04),.5)
    flo=checker('PzFloor',(.80,.78,.72),(.45,.05,.04)); box((-2.8,-4.5,-.05),(2.8,Y1,0),flo,'floor')
    tl=O.tiles('PzTile',(.88,.86,.78),(.82,.80,.70),8,8); wl=M_('PzWall',(.80,.70,.52),.8); x0,x1=DOOR
    boxes([((-2.8,Y1,0),(x0-.08,Y1+.1,3),0),((x1+.08,Y1,0),(2.8,Y1+.1,3),0),((x0-.08,Y1,2.18),(x1+.08,Y1+.1,3),0)],[tl],'backwall')
    box((-2.9,-4.5,0),(-2.8,Y1,3),wl,'lwall'); box((2.8,-4.5,0),(2.9,Y1,3),wl,'rwall'); box((-2.8,-4.5,3),(2.8,Y1,3.05),M_('CeilW',(.6,.6,.58),.9),'ceil')
    counter(); oven(); menu(); door(); puddle(); front()
    # shelves of tins behind the cook
    sh=M_('ShelfW',(.35,.22,.12),.5); box((.20,2.20,1.25),(1.50,Y1,1.29),sh,'shelf')
    for i in range(7): c=lathe([(.05,0),(.05,.13),(0,.13)],M_('Tin%d'%(i%3),[(.70,.12,.08),(.80,.70,.15),(.15,.40,.15)][i%3],.35,.4),16,'tin'); c.location=(.30+i*.18,2.30,1.29)
    # lamps over the counter, and light
    for x in(-.85,.85):
        tube([(x,.35,3.0),(x,.35,2.42)],.006,M_('Cord',(.02,.02,.02),.5),6,'cord'); s=lathe([(.03,.0),(.16,-.16),(.15,-.17),(.02,-.01)],M_('Shade',(.55,.06,.05),.35,Coat_Weight=.6),24,'shade'); s.location=(x,.35,2.42)
        lathe([(.05,-.10),(.05,-.13),(0,-.15)],M_('Bulb',(1,.85,.6),.3,emit=8.),16,'bulb').location=(x,.35,2.42); N.point((x,.35,2.25),70,(1,.78,.52),.12)
    G.area((0,-2.0,2.6),(0,.6,1.2),2.0,110,(1,.88,.72)); G.area((-2.2,.2,2.4),(0,.6,1.0),1.4,45,(.75,.80,1.)); G.area((1.6,1.6,2.7),(1.2,.8,.6),1.0,35,(1,.85,.65))
def book(res,spp):
    """the end card: the book standing on Tony's counter, next to Tony's cook"""
    base.stage(res,spp); N.night((.02,.02,.03),.4); box((-3,-2,-.02),(3,.42,0),steel(),'top'); tl=O.tiles('PzTile',(.88,.86,.78),(.82,.80,.70),8,8); box((-3,1.1,-1),(3,1.2,3),tl,'back')
    m=bpy.data.materials.new('Cover'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/cover-front.png'); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; p.inputs['Coat Weight'].default_value=.25; p.inputs['Coat Roughness'].default_value=.25
    w,h,d=.56,.80,.047; b=box((-w/2,0.001,0),(w/2,d,h),M_('Pages',(.90,.88,.82),.8),'book',.002)
    me=bpy.data.meshes.new('cover'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); c=base.link(bpy.data.objects.new('cover',me))
    bk=box((-w/2,d,0),(w/2,d+.002,h),M_('CoverBack',(.75,.05,.03),.45),'bookback'); M=Tr((-.34,-.02,0))@R_(.16,'Z')@R_(-.06,'X')
    for o in(b,c,bk): o.matrix_world=M
    a=paper_hat(); a.matrix_world=Tr((.40,.02,.262))@R_(.35,'Z')@R_(-.16,'X')
    G.area((-.9,-1.5,1.6),(-.2,0,.35),1.0,34,(1,.93,.82)); G.area((1.2,-1.0,1.3),(.3,0,.2),.7,16,(1,.80,.55)); G.area((0,.8,1.8),(0,1.1,.6),1.2,14,(.8,.85,1.))
def title(res,spp):
    """the card: a closed pizza box on the steel counter, the lid says I SAW THAT"""
    base.stage(res,spp); N.night((.02,.02,.03),.4); box((-1,-1,-.02),(1,1,0),steel(),'top'); L=pizza_box(0.)
    G.area((0,-.4,1.4),(0,.1,0),.8,30,(1,.9,.75)); G.area((.8,.6,1.0),(0,0,.1),.6,10,(.7,.8,1.))
# ------------------------------------------------------------------ what moves
def _hand(A,hd,t): g=A[hd[0]].grip(hd[1],t); return g.translation+V(hd[4] if len(hd)>4 else (0,0,-.03))
def _M(at,spin=0.,tilt=(0,0)): return Tr(V(at))@R_(tilt[0],'X')@R_(tilt[1],'Y')@R_(spin,'Z')
def extras(shot,A,fr,T,key,hide,THING):
    """dough=[dict(kind, at=point or [[t,point]..], spin=rad/s, tilt, show=(t0,t1), hold=(who,hand,t0,t1,off))], lid=[[t,rad]..] or rad,
    coon=dict(at, yaw, z=[[t,z]..], rock, nod, show), spit=dict(who,t,to), splash=(t,point), heap=t (a pile of trash out of the can)"""
    for k in shot.get('dough',[]):
        o=dough(k.get('kind','plain')); kids=list(o.children); sh=k.get('show',(-9,99)); hd=k.get('hold')
        for f in fr:
            t=T(f); a=k.get('at',(*DO,CT)); p=V(curve(a,t)) if isinstance(a,list) and isinstance(a[0],list) else V(a); tl=k.get('tilt',(0,0)); tl=tl(t) if callable(tl) else tl
            M=_M(p,k.get('spin',0)*t+k.get('yaw',0),tl); M=M@Tr((0,0,-k.get('mid',0)))
            if hd and hd[2]<=t<hd[3]: M=Tr(_hand(A,hd,t))@R_(k.get('spin',0)*t,'Z')
            fl=k.get('fly')
            if fl and t>=fl[0]:    # thrown from wherever it is at fl[0]: fly=(t0,seconds,to,height,turns)
                p0=_hand(A,hd,fl[0]) if hd and hd[2]<=fl[0]<=hd[3]+1e-6 else p; u=min(1,(t-fl[0])/fl[1]); q=V(p0).lerp(V(fl[2]),u)+V((0,0,fl[3]*4*u*(1-u))); M=Tr(q)@R_((fl[4] if len(fl)>4 else 1)*2*pi*u,'Y' if len(fl)>5 else 'Z')
            sc=1.
            key(o,M,f,sc); on=sh[0]<=t<sh[1]
            for q in [o]+kids: hide(q,on,f)
    if 'lid' in shot or shot['set']=='pizza' and not shot.get('nocan'):
        if 'can' not in THING: L,lid=can(); THING['can']=L+[lid]
        else: lid=THING['can'][-1]
        lk=shot.get('lid',0.); tp=shot.get('tip'); body=THING['can'][:-1]; M0=[o.matrix_world.copy() for o in body]
        for f in fr:
            t=T(f); a=curve(lk,t) if isinstance(lk,list) else lk; W=tipm(tp,t); key(lid,W@lid_matrix(a),f)
            if tp: [key(o,W@m,f) for o,m in zip(body,M0)]
    if 'coon' in shot:
        k=shot['coon']; o=raccoon(k.get('size',.62)); sh=k.get('show',(-9,99))
        for f in fr:
            t=T(f); z=curve(k['z'],t) if isinstance(k.get('z'),list) else k.get('z',0); r=k.get('rock',lambda t:0)(t); nd=k.get('nod',lambda t:0)(t)
            key(o,Tr(V((*k['at'][:2],k['at'][2]+z)))@R_(math.radians(k.get('yaw',0))+r,'Z')@R_(math.radians(k.get('up',0))+nd,'X'),f); hide(o,sh[0]<=t<sh[1],f)
    for k in shot.get('spit',[]) if isinstance(shot.get('spit'),list) else [shot['spit']] if 'spit' in shot else []:
        a=A[k['who']]; z=k.get('size',1.); d=k.get('d',.30)
        for j in range(k.get('drops',1)):   # drops after the first trail it, smaller
            q=z*(1-.25*j); dr=Q.prim('sph',V((0,0,0)),(.022*q,.022*q,.028*q),M_('Spit',(.90,.94,.93),.04,Transmission_Weight=.25,Subsurface_Weight=.4,Subsurface_Scale=.01,Coat_Weight=1.),bevel=0,seg=16); t0=k['t']+.05*j
            for f in fr:
                t=T(f); u=(t-t0)/d; m=a.mouth(k['t'])
                if u<0: key(dr,Tr(m),f,.001); continue
                u=min(1,u); p=m.lerp(V(k['to']),u)+V((0,0,.10*sin(pi*u))); key(dr,Tr(p),f,1. if u<1 else .001)
    if 'splash' in shot:
        t0,p=shot['splash'][:2]; sauce=len(shot['splash'])>2; sauce or FD.puff(fr,T,t0,V(p),.22,9,7,(.16,.10,.05),life=.7)
        r=random.Random(8)
        for i in range(10):
            b=Q.prim('sph',V((0,0,0)),(.016,.016,.016) if sauce else (.025,.025,.025),M_('SauceDrop',(.50,.035,.010),.15,Coat_Weight=.6) if sauce else M_('Mud',(.10,.06,.03),.06),bevel=0,seg=10); v=V((r.uniform(-1.2,1.2),r.uniform(-1.2,.6),r.uniform(1.5,3.0)))
            for f in fr:
                t=T(f)-t0
                if t<0: key(b,Tr(V(p)),f,.001); continue
                q=V(p)+v*t+V((0,0,-4.9*t*t)); q.z=max(q.z,.004); key(b,Tr(q),f,1. if q.z>.005 else .5)
    if 'heap' in shot:        # the whole can tipped out across the counter: peels, cans, wrappers, mud
        t0=shot['heap']; r=random.Random(11); L=[]
        cols=[(.80,.62,.10),(.62,.62,.60),(.70,.08,.05),(.10,.06,.03),(.85,.85,.82),(.15,.30,.12)]
        for i in range(46):
            c=cols[i%6]; m=M_('Junk%d'%(i%6),c,.4,.6 if i%6==1 else 0)
            o=Q.prim(['box','cyl','sph'][i%3],V((0,0,0)),(r.uniform(.03,.09),r.uniform(.03,.07),r.uniform(.01,.05)),m,rot=(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),bevel=.003,seg=10)
            end=V((DO[0]+r.gauss(0,.12),DO[1]+r.gauss(0,.08),CT+.03+r.uniform(0,.08)*(1-abs(r.gauss(0,.5))))); st=V((TC[0]-.1,TC[1]-.25,CT+.55))+V((r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(0,.1))); dl=r.uniform(0,.25)
            for f in fr:
                u=smooth((T(f)-t0-dl)/.45); p=st.lerp(end,u)+V((0,0,.25*sin(pi*u))); key(o,Tr(p),f,1. if T(f)>=t0+dl else .001)
