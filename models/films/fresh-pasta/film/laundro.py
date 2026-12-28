"""The laundromat: washers, dryers, folding table, counter, and the change machine nobody mentions."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim, fabric
import props as K, setpieces as S, gear as G, kitset as KS
V=Vector; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; pi=math.pi
X0,X1,Y0,Y1,H=-5.2,5.2,-4.6,3.3,3.05
PILLAR=(.55,1.75)          # the change machine hangs on its right-hand side
WX=[-3.55+.80*i for i in range(5)]; WY=2.95      # washers along the back wall
MINE=3                     # the washer he uses
def tiles():
    m=mat('Tiles',(.8,.8,.8),.22,Coat_Weight=.3,Coat_Roughness=.12); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/.42; c.inputs[1].default_value=(.74,.71,.62,1); c.inputs[2].default_value=(.10,.33,.32,1); mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(.01,.01,.011); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],c.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.70; r.inputs[4].default_value=1.05; L.new(n.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(c.outputs[0],x.inputs[6]); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],p.inputs['Base Color']); q=N.new('ShaderNodeMapRange'); q.inputs[3].default_value=.38; q.inputs[4].default_value=.16; L.new(n.outputs[0],q.inputs[0]); L.new(q.outputs[0],p.inputs['Roughness']); return m
def tumble(i,cols):
    """wet clothes behind a round glass door; the 'turn' value spins them"""
    m=bpy.data.materials.new(f'Tumble{i}'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; p.inputs['Roughness'].default_value=.6; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.03; c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.name='turn'; L.new(c.outputs['Object'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=6; n.inputs['Detail'].default_value=2; n.inputs['Distortion'].default_value=2.2; n.noise_dimensions='4D'; n.inputs['W'].default_value=i*3.1; L.new(mp.outputs[0],n.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'; L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    P=[.28,.42,.5,.58,.72]; e[0].position=P[0]; e[0].color=(.01,.01,.012,1); e[1].position=P[-1]; e[1].color=(*cols[-1],1)
    for q,k in zip(P[1:-1],cols): w=e.new(q); w.color=(*k,1)
    L.new(r.outputs[0],p.inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.03; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
CL=[[(.65,.08,.06),(.85,.80,.7),(.1,.2,.5)],[(.1,.35,.4),(.8,.75,.65),(.75,.5,.1)],[(.7,.7,.72),(.85,.85,.85),(.5,.55,.65)],[(.72,.68,.55),(.08,.18,.45),(.85,.8,.68)],[(.4,.1,.35),(.85,.6,.65),(.15,.15,.2)],[(.2,.4,.2),(.8,.7,.3),(.7,.7,.7)]]
SPIN={}
def machine(name,at,w,h,d,z,i,face,num=None,dark=False):
    """front loader; face: rotation about Z of its front (0 = facing -Y)"""
    wh=mat('Enamel',(.78,.79,.78),.28,Coat_Weight=.4); st=mat('Brushed',(.52,.53,.55),.32,.9); k=mat('BlackP',(.012,.012,.014),.35); ch=mat('Chrome2',(.75,.76,.78),.12,1.); R=Matrix.Translation(V((*at,z)))@Matrix.Rotation(face,4,'Z'); L=[]
    b=lambda c,s,m,bv=.004:L.append(prim('box',V(c),s,m,bevel=bv))
    b((0,d/2,h/2),(w-.012,d,h),st if dark else wh,.014); b((0,.0,h-.085),(w-.05,.02,.13),k,.004); r=w*.315; cz=h*.46
    t=bpy.data.curves.new('ringc','CURVE')
    def tor(R_,r_,y,m):
        bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,major_segments=48,minor_segments=10); o=bpy.context.object; o.data.materials.append(m); o.data.shade_smooth(); o.matrix_world=Matrix.Translation((0,y,cz))@Matrix.Rotation(pi/2,4,'X'); L.append(o)
    tor(r,.032,-.012,ch); tor(r-.034,.014,-.022,k); b((r+.012,-.035,cz),(.030,.035,.13),ch,.008)
    if num: b((w*.27,-.014,h-.085),(.115,.014,.10),ch,.003); b((w*.27,-.022,h-.072),(.007,.006,.045),k,0); L.append(prim('cyl',V((-w*.10,-.018,h-.085)),(.055,.055,.03),ch,(pi/2,0,0),.004))
    for x in(-.03,.0,.03): L.append(prim('cyl',V((-w*.30+x,-.014,h-.085)),(.014,.014,.012),mat('Led%d'%(x>0),(.1,.9,.25) if x<=0 else (.9,.25,.05),.3,emit=1.5),(pi/2,0,0),0))
    o=K.join(L,name); o.matrix_world=R@o.matrix_world
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20); g=bpy.context.object; g.name=f'{name}_glass'; g.data.materials.append(tumble(i,CL[i%6])); g.data.shade_smooth(); g.data.transform(Matrix.Diagonal((r-.035,r-.035,.045,1))); g.matrix_world=R@Matrix.Translation((0,-.012,cz))@Matrix.Rotation(pi/2,4,'X'); SPIN[name]=(g,i)
    if num: T=S.text(str(num),(0,0,0),.075,wh,(90,0,0),.0005); T.matrix_world=R@Matrix.Translation((w*.03,-.0115,h-.085))@Matrix.Rotation(pi/2,4,'X')
    return R,cz,h
def sign(txt,at,size,w,h,face,col=(1.,.16,.04),power=5.,back=(.02,.02,.025)):
    b=prim('box',V((0,0,0)),(w,.06,h),mat('SignBox',back,.4),bevel=.008); m=mat('Sign_'+txt[:6],col,.4,emit=power); t=S.text(txt,(0,0,0),size,m,(90,0,0),.001); R=Matrix.Translation(V(at))@Matrix.Rotation(face,4,'Z'); b.matrix_world=R; t.matrix_world=R@Matrix.Translation((0,-.034,-.004))@Matrix.Rotation(pi/2,4,'X'); return b
def change_machine():
    x,y=PILLAR; p=mat('PillarP',(.70,.30,.22),.7); prim('box',V((x,y,H/2)),(.46,.46,H),p,bevel=.01); st=mat('Brushed',(.52,.53,.55),.32,.9); k=mat('BlackP',(.012,.012,.014),.35); r=mat('ChangeRed',(.60,.02,.02),.35,Coat_Weight=.5); fx=x+.23
    prim('box',V((fx+.13,y,1.22)),(.26,.62,1.00),r,bevel=.02); prim('box',V((fx+.262,y,1.10)),(.012,.50,.62),st,bevel=.004); prim('box',V((fx+.270,y+.10,1.22)),(.012,.16,.05),k,bevel=.004); prim('box',V((fx+.272,y+.10,1.22)),(.012,.10,.008),mat('SlotGlow',(.1,1.,.3),.3,emit=4),bevel=0); prim('box',V((fx+.27,y-.05,.92)),(.02,.24,.11),k,bevel=.01)
    ink=mat('White',(.9,.9,.88),.4); t=S.text('CHANGE',(fx+.2645,y,1.60),.125,mat('ChText',(1.,.90,.70),.4,emit=2.6),(90,0,90),.001); S.text('$1  $5  $10',(fx+.2695,y,1.36),.050,k,(90,0,90),.0005)
    for f,(dx,dy) in((0,(0,-.27)),(pi/2,(.27,0)),(-pi/2,(-.27,0))): sign('CHANGE',(x+dx,y+dy,2.36),.155,.80,.24,f)
def quadwall(): 
    w=mat('WallP',(.70,.66,.55),.8); d=mat('WallT',(.08,.30,.30),.6); y=mat('WallY',(.80,.42,.10),.6)
    S.box((X0,Y1,0),(X1,Y1+.1,H),w); S.box((X1,Y0,0),(X1+.1,Y1,H),w); S.box((X0,Y0-.1,0),(X1,Y0,H),w)
    for a,b,m in((1.62,1.78,y),(1.82,1.98,d)): S.box((X0,Y1-.006,a),(X1,Y1,b),m); S.box((X1-.006,Y0,a),(X1,Y1,b),m)
    c=mat('CeilT',(.62,.62,.58),.9); S.box((X0,Y0,H),(X1,Y1,H+.05),c); gr=mat('CeilG',(.40,.40,.38),.6)
    S.boxes([((X0,Y0+.6*i,H-.008),(X1,Y0+.6*i+.018,H),0) for i in range(1,14)]+[((X0+.6*i,Y0,H-.008),(X0+.6*i+.018,Y1,H),0) for i in range(1,18)],'grid').data.materials.append(gr)
TUBES=[(-3.2,-.6),(-.6,-.6),(2.4,-.6),(-3.2,1.9),(-.9,2.1),(2.6,1.9)]
def shopfront():
    """left wall: glass door and window on a wet blue street at night"""
    f=mat('FrameA',(.10,.11,.12),.35,.7); w=mat('WallP',(.70,.66,.55),.8); S.box((X0-.1,Y0,0),(X0,Y1,.55),w); S.box((X0-.1,Y0,2.55),(X0,Y1,H),w)
    n=mat('Night',(.01,.01,.012),.5); t=n.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],x.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1.5; L.new(g.outputs['Position'],v.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.03; r.inputs[2].default_value=.17; r.inputs[3].default_value=.8; r.inputs[4].default_value=0; L.new(v.outputs['Distance'],r.inputs[0]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(r.outputs[0],m.inputs[0]); m.inputs[6].default_value=(.010,.020,.055,1); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=(1.,.55,.22,1); hs.inputs['Saturation'].default_value=1.0; L.new(hs.outputs[0],m.inputs[7]); sp=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.40; mr.inputs[4].default_value=.54; L.new(sp.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Hue']); L.new(m.outputs[2],N['Principled BSDF'].inputs['Emission Color']); N['Principled BSDF'].inputs['Emission Strength'].default_value=1.1
    S.box((X0-1.7,Y0-2,-.2),(X0-1.6,Y1+2,3.6),n); gl=mat('PaneG',(.02,.025,.03),.04,Alpha=.22)
    S.box((X0-.055,Y0,.55),(X0-.045,Y1,2.55),gl)
    for y in(Y0,-2.9,-1.35,-.35,1.15,2.2,Y1-.06): S.box((X0-.09,y,.0 if y in(-1.35,-.35) else .55),(X0+.02,y+.06,2.55),f)
    for z in(.55,2.5): S.box((X0-.09,Y0,z),(X0+.02,Y1,z+.05),f)
    S.box((X0-.06,-1.29,.0),(X0+.005,-.35,.55),mat('DoorP',(.55,.10,.08),.4)); S.box((X0,-1.2,1.02),(X0+.05,-.45,1.06),mat('Chrome2',(.75,.76,.78),.12,1.))
    t=S.text('OPEN',(X0+.03,1.70,2.16),.27,mat('NeonP',(1.,.12,.30),.4,emit=9),(90,0,90),.004)
    q=S.text('SUDS & DUDS',(X0-.02,-3.0,1.75),.26,mat('NeonB',(.10,.75,1.),.4,emit=5),(90,0,90),.004)
def table(at,w=1.9,d=.80,h=.90):
    x,y=at; t=mat('Formica',(.80,.76,.66),.3); st=mat('Chrome2',(.75,.76,.78),.12,1.); prim('box',V((x,y,h-.02)),(w,d,.04),t,bevel=.008); prim('box',V((x,y,h-.02)),(w+.01,d+.01,.022),st,bevel=.004)
    for sx in(-1,1):
        for sy in(-1,1): prim('cyl',V((x+sx*(w/2-.08),y+sy*(d/2-.08),h/2)),(.045,.045,h-.03),st,bevel=0)
def towels(at,n,cols,w=.34,d=.26,seed=0):
    r=random.Random(seed)
    for i in range(n): prim('box',V((at[0]+r.uniform(-.008,.008),at[1]+r.uniform(-.008,.008),at[2]+.022+.043*i)),(w,d,.041),fabric('Towel%d'%(i%len(cols)+10*seed),cols[i%len(cols)],.95,240,.7),(0,0,r.uniform(-.04,.04)),.017)
def basket(at,turn=0.,col=(.85,.84,.80),fill=((.8,.78,.7),(.05,.15,.4)),seed=1,name='basket'):
    m=mat('Basket%d'%seed,col,.4); L=[]; w,d,h=.56,.38,.27; r=random.Random(seed)
    for z,k in((.012,.84),(h*.36,.90),(h*.68,.95),(h,1.)): L+=[prim('box',V((0,sy*d/2*k,z)),(w*k,.012,.034 if z<h else .03),m,bevel=.004) for sy in(-1,1)]+[prim('box',V((sx*w/2*k,0,z)),(.012,d*k,.034),m,bevel=.004) for sx in(-1,1)]
    for i in range(12):
        for sy in(-1,1): L.append(prim('box',V((w*.9*((i+.5)/12-.5),sy*d*.465,h/2)),(.018,.008,h),m,(sy*.10,0,0),0))
    for i in range(7):
        for sx in(-1,1): L.append(prim('box',V((sx*w*.465,d*.86*((i+.5)/7-.5),h/2)),(.008,.018,h),m,(0,sx*-.10,0),0))
    L.append(prim('box',V((0,0,.01)),(w*.84,d*.84,.012),m)); o=K.join(L,name); L=[o]
    for i in range(9 if fill else 0):
        q=prim('sph',V((r.uniform(-.15,.15),r.uniform(-.08,.08),h-.05+r.uniform(-.03,.06))),(r.uniform(.2,.3),r.uniform(.16,.22),r.uniform(.10,.17)),fabric('Cl%d_%d'%(seed,i%len(fill)),fill[i%len(fill)],.9,300,.5),(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3)),0)
        from mathutils import noise as Nz
        for v in q.data.vertices: v.co+=v.co.normalized()*.035*Nz.noise(v.co*16+V((i*3,seed,0)))
        L.append(q)
    e=link(bpy.data.objects.new(name,None)); [setattr(q,'parent',e) for q in L]; e.location=at; e.rotation_euler=(0,0,turn); return e
def chair(at,turn,col):
    m=mat('Chair%.1f'%col[0],col,.35); st=mat('Chrome2',(.75,.76,.78),.12,1.); L=[prim('box',V((0,0,.44)),(.44,.42,.022),m,bevel=.010),prim('box',V((0,.215,.66)),(.43,.022,.36),m,(-.18,0,0),.010)]+[prim('cyl',V((sx*.18,sy*.16,.22)),(.022,.022,.44),st,bevel=0) for sx in(-1,1) for sy in(-1,1)]; o=K.join(L,'chair'); o.matrix_world=Matrix.Translation((*at,0))@Matrix.Rotation(turn,4,'Z')
def counter():
    a=mat('CountF',(.08,.30,.30),.5); t=mat('Formica',(.80,.76,.66),.3); k=mat('BlackP',(.012,.012,.014),.35); S.box((3.05,.10,0),(3.45,2.25,.98),a); prim('box',V((3.24,1.17,1.0)),(.52,2.25,.045),t,bevel=.01)
    prim('box',V((3.30,1.95,1.12)),(.28,.32,.20),mat('Till',(.55,.52,.45),.5),bevel=.02); prim('box',V((3.27,1.95,1.26)),(.03,.26,.12),k,(0,-.3,0),.006); prim('cyl',V((3.22,.38,1.08)),(.085,.085,.12),mat('Mug',(.75,.12,.06),.3)); towels((3.26,.72,1.022),3,((.80,.55,.2),(.75,.72,.66)),.22,.18,3)
    p=mat('PaperB',(.9,.88,.8),.7); q=prim('box',V((3.046,1.75,.62)),(.004,.62,.30),p,bevel=0); S.text('WASH $1.50',(3.041,1.75,.68),.075,k,(90,0,-90),.0003); S.text('QUARTERS ONLY',(3.041,1.75,.56),.055,mat('Red3',(.6,.02,.02),.5),(90,0,-90),.0003)
def soap():
    """boxes of powder on a shelf over the washers"""
    s=mat('ShelfM',(.45,.46,.47),.4,.5); S.box((-3.9,2.98,2.06),(-.0,3.28,2.085),s); r=random.Random(3); x=-3.8; C=((.85,.40,.05),(.05,.30,.65),(.80,.10,.12),(.10,.50,.25),(.85,.78,.15))
    while x<-.25: w=r.uniform(.13,.20); h=r.uniform(.22,.32); prim('box',V((x+w/2,3.13,2.087+h/2)),(w-.01,.10,h),mat('Soap%d'%(i:=r.randrange(5)),C[i],.45),(0,0,r.uniform(-.08,.08)),.004); prim('box',V((x+w/2,3.075,2.087+h*.6)),(w*.62,.008,h*.30),mat('SoapL',(.88,.88,.86),.5),bevel=0); x+=w+r.uniform(.0,.05)
def build(full=True):
    SPIN.clear(); S.box((X0,Y0,-.05),(X1,Y1,0),tiles()); quadwall(); shopfront(); change_machine(); counter()
    M={}
    for i,x in enumerate(WX): M[i]=machine(f'W{i}',(x,WY-.42),.78,1.16,.74,0,i,0,i+1)
    for i in range(4):
        for j in(0,1): machine(f'D{i}{j}',(X1-.55,-3.0+.86*i+.4),.82,.98,.55,.02+j*1.0,(i+j*2)%6,-pi/2,None,True)
    for i in range(2): machine(f'E{i}',(2.35+.86*i,WY-.32),.82,.98,.6,.02,(i+3)%6,0,None,True); machine(f'F{i}',(2.35+.86*i,WY-.32),.82,.98,.6,1.02,(i+1)%6,0,None,True)
    table((-2.35,.15)); towels((-2.95,.15,.90),6,((.83,.83,.80),(.86,.86,.85)),seed=1); towels((-1.75,.28,.90),3,((.86,.86,.85),(.82,.83,.84)),.30,.24,2); soap()
    for i in range(3): chair((-4.72,1.35+.52*i),pi/2*1,((.80,.36,.05),(.08,.35,.36))[i%2])
    basket((-1.62,1.55,0),.2,(.12,.40,.42),((.86,.85,.82),(.80,.80,.80)),2)
    e=mat('Tube',(1.,.97,.88),.4,emit=6.5)
    for x,y in TUBES: S.box((x-.62,y-.16,H-.05),(x+.62,y+.16,H-.012),e)
    return M
def spin(fr,T,rate=lambda n,t:1.):
    for n,(g,i) in SPIN.items():
        if n.startswith('W') and n!=f'W{MINE}' and i in(1,): continue
        s=1 if n[0]=='W' else -1
        for f in fr: q=g.data.materials[0].node_tree.nodes['turn'].inputs['Rotation']; q.default_value=(0,0,i+s*rate(n,T(f))); q.keyframe_insert('default_value',frame=f)
def light():
    for x,y in TUBES:
        l=bpy.data.lights.new('T','AREA'); l.shape='RECTANGLE'; l.size=1.3; l.size_y=.35; l.energy=52; l.color=(1.,.95,.84); o=link(bpy.data.objects.new('T',l)); o.location=(x,y,H-.07); o.visible_camera=False; o.visible_glossy=False
    G.area((X0+.25,1.7,2.1),(X0+3,1.4,1.2),.5,16,(1.,.15,.35)); G.area((PILLAR[0]+.75,PILLAR[1]-.6,2.3),(PILLAR[0]+2.2,PILLAR[1]-1.2,1.6),.5,14,(1.,.35,.18))
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.40,.50,.60,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16
