"""The contraband: bread, bananas, a lamp in a tie, a gnome in a pram, one carton of milk. And the mall cop's scooter, the folding table."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import people as Q, base, food as FD, den as D
from people import mat, prim, link, fabric
from setpieces import text, curves, rnd
from props import join
V=Vector; pi=math.pi; HP=pi/2
def grp(L,name='grp'):
    """parent a list of objects to one empty"""
    e=link(bpy.data.objects.new(name,None)); bpy.context.view_layer.update()
    for o in L:
        if o.parent is None: M=o.matrix_world.copy(); o.parent=e; o.matrix_parent_inverse=Matrix(); o.matrix_basis=M
    return e
def flat(s,at,size,col,rot=(90,0,0),emit=0):
    k='Tx%.2f%.2f%.2f%d'%(*col,emit); t=text(s,at,size,mat(k,col,.5,emit=emit),rot,.0006); return t
def sign(L,at,w,h,bg,rot=0,emit=0,th=.03,name='sign'):
    """a board facing -Y (before rot degrees about Z). L=[(text,size,z,colour)]"""
    O=[prim('box',V((0,0,0)),(w,th,h),mat('Bd%.2f%.2f%.2f%d'%(*bg,emit),bg,.45,emit=emit),bevel=.006)]+[flat(s,(0,-th/2-.004,z),sz,c,emit=(2 if emit and sum(c)>1.2 else 0)) for s,sz,z,c in L]; e=grp(O,name); e.location=at; e.rotation_euler=(0,0,math.radians(rot)); return e
# ------------------------------------------------------------ bread in a steel briefcase
def bread():
    """a tin loaf, scored on top: 28 cm long, sits on z=0"""
    nx,nt=70,44; P=[];F=[]
    for i in range(nx+1):
        u=i/nx*2-1; e=(1-abs(u)**7)**.5 if abs(u)<1 else 0
        for j in range(nt):
            a=2*pi*j/nt; c,s=math.cos(a),math.sin(a); r=1/(abs(c)**4+abs(s)**4)**.25; y=.060*r*c*(.35+.65*e)*(1.08 if s>0 else .95); z=.062+.060*r*s*(.4+.6*e)
            if s>0: z+=.016*s*(1-c*c)*e; z-=.010*sum(math.exp(-((u-k-.25*c)/.035)**2) for k in(-.6,-.2,.2,.6))*s*e
            n=noise.noise(V((u*4,y*22,z*22))); P.append((u*.145,y+.003*n,z+.002*n))
    F=[(i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j) for i in range(nx) for j in range(nt)]+[tuple(range(nt))[::-1],tuple(nx*nt+j for j in range(nt))]
    me=bpy.data.meshes.new('bread'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(FD.noisy('Crust',[(.30,(.30,.10,.018)),(.50,(.56,.25,.055)),(.72,(.80,.50,.18))],14,.62,.5,.002)); return link(bpy.data.objects.new('bread',me))
class Case:
    """steel briefcase lying flat, hinge at the back (+Y); origin at the middle of the bottom. open(f,deg)"""
    W,DP,H=.46,.33,.055
    def __init__(s,loaf=True):
        W,Dp,H=s.W,s.DP,s.H; al=mat('CaseAl',(.62,.64,.67),.28,1.); edge=mat('CaseEdge',(.20,.21,.23),.35,1.); foam=fabric('Foam',(.030,.030,.034),.95,220,.8)
        def shell(z,sg): L=[prim('box',V((0,0,z)),(W,Dp,.006),al,bevel=.002)]+[prim('box',V((x*(W/2-.004),0,z+sg*H/2)),(.008,Dp,H),al,bevel=.002) for x in(-1,1)]+[prim('box',V((0,y*(Dp/2-.004),z+sg*H/2)),(W,.008,H),al,bevel=.002) for y in(-1,1)]+[prim('box',V((x*(W/2-.012),y*(Dp/2-.012),z+sg*H/2)),(.030,.030,H*1.02),edge,bevel=.004) for x in(-1,1) for y in(-1,1)]; return L
        bot=shell(.003,1)+[prim('box',V((0,0,H*.45)),(W-.02,Dp-.02,H*.7),foam,bevel=.004)]; s.root=grp(bot,'case')
        bot2=[prim('box',V((x*.13,-Dp/2-.004,H-.004)),(.045,.012,.034),edge,bevel=.003) for x in(-1,1)]+[link(bpy.data.objects.new('hnd',curves([(rnd([(-.065,-Dp/2,H-.01),(-.06,-Dp/2-.045,H-.01),(.06,-Dp/2-.045,H-.01),(.065,-Dp/2,H-.01)],.02,6),False)],.009,edge,'hnd',3)))]
        for o in bot2: bpy.context.view_layer.update(); M=o.matrix_world.copy(); o.parent=s.root; o.matrix_basis=M
        lid=shell(H-.003,-1)+[prim('box',V((0,0,H*.62)),(W-.02,Dp-.02,.012),foam,bevel=.003)]; s.lid=link(bpy.data.objects.new('lid',None)); bpy.context.view_layer.update()
        for o in lid: M=o.matrix_world.copy(); o.parent=s.lid; o.matrix_basis=Matrix.Translation((0,-Dp/2,-H))@M@Matrix.Identity(4) if 0 else Matrix.Translation((0,-Dp/2,0))@M
        s.lid.parent=s.root; s.lid.location=(0,Dp/2,H)
        s.loaf=None
        if loaf: b=bread(); b.parent=s.root; b.location=(0,0,.030); b.scale=(1.1,1.1,1.); s.loaf=b
    def open(s,f,deg): s.lid.rotation_euler=(math.radians(deg),0,0); s.lid.keyframe_insert('rotation_euler',frame=f)
# ------------------------------------------------------------ bananas
def banana_mat():
    m=bpy.data.materials.get('BananaSkin')
    return m or FD.noisy('BananaSkin',[(.30,(.62,.36,.02)),(.42,(.88,.62,.03)),(.70,(.95,.74,.06))],9,.45,.15,.001)
def banana(L=.20,R=.0185):
    """one banana along Z, centred, bowed towards -Y at the ends"""
    n,k=34,14; P=[];F=[]; tip=mat('BananaTip',(.045,.028,.012),.8)
    for i in range(n+1):
        u=i/n*2-1; a=u*1.05; rad=L/2.1; c=V((0,-rad*(1-math.cos(a)),rad*math.sin(a))); d=V((0,-math.sin(a),math.cos(a))); q=V((0,math.cos(a),math.sin(a))); r=R*(max(0,1-abs(u)**5))**.6*(1 if u<.80 else 1) ; r=max(r,.0055 if u>.8 else .004) if u<.999 else .0055
        for j in range(k): b=2*pi*j/k; rr=r*(1+.05*math.cos(5*b)); P.append(tuple(c+V((1,0,0))*rr*math.cos(b)+q*rr*math.sin(b)))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)]+[tuple(range(k))[::-1],tuple(n*k+j for j in range(k))]; me=bpy.data.meshes.new('banana'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(banana_mat()); me.materials.append(tip); me.polygons.foreach_set('material_index',[1 if (i//k in(0,n-1,n-2) or i>=n*k) else 0 for i in range(len(F))]); return link(bpy.data.objects.new('banana',me))
def stuffed(h,seed=1,n=9):
    """bananas down the collar, out of the pockets and up the sleeves"""
    B=h.rig.data.bones; g=list(h.garments)[0]; G=h.garments[g][0]; r=random.Random(seed)
    def front(x,z): q=G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-x)<.035)]; return float(q[:,1].min()) if len(q) else -.13
    def one(p,rot,s=1.): o=banana(); o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')@Matrix.Scale(s,4); return o
    z=B['Spine2'].head_local.z; L=[]
    for x,dz,a in((.095,.10,.25),(.120,.095,-.15),(.070,.105,.5),(-.095,.10,-.2),(-.125,.09,.2),(.02,.02,.1),(-.035,.03,-.3))[:n]: L.append(one(V((x,front(x,z+dz)-.012,z+dz)),(.10,a,r.uniform(-.4,.4))))
    h.rigid('Spine2',L,'bananas1'); hz=B['Hips'].head_local.z+.04; L=[one(V((x,front(x,hz)-.008,hz+.02)),(.15,a,r.uniform(-.5,.5))) for x,a in((.13,.35),(.10,.0),(-.13,-.35),(-.095,.1))]; h.rigid('Hips',L,'bananas2')
    for S,sx in(('Left',1),('Right',-1)):
        a,b=B[S+'ForeArm'].head_local,B[S+'Hand'].head_local; d=(b-a).normalized(); q=d.to_track_quat('Z','X').to_matrix().to_4x4(); L=[]
        for e in(.6,2.4): o=banana(.17); o.matrix_world=Matrix.Translation(b-d*.005+q.to_3x3()@V((math.cos(e)*.036,math.sin(e)*.036,0)))@q@Matrix.Rotation(e+HP,4,'Z'); L.append(o)
        h.rigid(S+'ForeArm',L,'sleeve'+S)
def envelope():
    """fat with money; origin in the middle, faces -Y"""
    w=mat('Envelope',(.80,.72,.55),.8); g=mat('Note',(.30,.45,.28),.8); L=[prim('box',V((0,0,0)),(.20,.030,.105),w,bevel=.010)]+[prim('box',V((-.02+.012*i,-.009+.0055*i,.050+.004*i)),(.155,.0035,.055),g,(0,.05*(i-1.5),0),0) for i in range(4)]; return join(L,'envelope')
# ------------------------------------------------------------ our cousin
class Cousin:
    """a floor lamp in a hat and tie"""
    def __init__(s,at):
        br=mat('LampBrass',(.72,.50,.18),.25,1.); s.sh=mat('LampShade',(.86,.76,.56),.8,emit=0); p=s.sh.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(1,.72,.38,1); s.e=p.inputs['Emission Strength']; blk=fabric('HatFelt',(.022,.020,.022),.9,300,.4); red=mat('Tie',(.55,.02,.03),.6); x,y=at; L=[]
        base.lathe([(.001,0),(.150,0),(.150,.018),(.06,.032),(.016,.05),(.0125,.06),(.0125,1.33)],br,40).location=(x,y,0); o=base.lathe([(.225,1.26),(.135,1.60)],s.sh,48,cap=False); o.location=(x,y,0); o.modifiers.new('t','SOLIDIFY').thickness=.003
        o=base.lathe([(.225,1.585),(.230,1.590),(.225,1.597),(.125,1.602),(.122,1.605),(.112,1.70),(.085,1.722),(.03,1.715),(.001,1.715)],blk,48); o.location=(x,y,0); b=base.lathe([(.1245,1.604),(.121,1.632)],red,48,cap=False); b.location=(x,y,0)
        for z,w,h in((1.215,.045,.05),(1.08,.055,.24)): prim('box',V((x-.018,y,z)),(.012,w,h),red,bevel=.006)
        prim('box',V((x-.018,y,.945)),(.0118,.040,.040),red,(HP/2,0,0),.004)
        link(bpy.data.objects.new('cord',curves([([(x+.10,y+.06,1.27),(x+.10,y+.06,1.06)],False)],.0018,br,'cord',2))); prim('sph',V((x+.10,y+.06,1.05)),(.016,.016,.022),br,bevel=0)
        l=bpy.data.lights.new('Bulb','POINT'); l.color=(1,.70,.38); l.shadow_soft_size=.05; s.l=l; q=link(bpy.data.objects.new('Bulb',l)); q.location=(x,y,1.42)
    def on(s,f,u): s.e.default_value=.02+2.6*u; s.e.keyframe_insert('default_value',frame=f); s.l.energy=26*u; s.l.keyframe_insert('energy',frame=f)
# ------------------------------------------------------------ the pram
def pram():
    """faces -Y (the baby looks at -Y); handle at +Y, 1.02 high. Returns the root"""
    ch=mat('Chrome',(.62,.63,.65),.22,1.); cl=fabric('PramBlue',(.10,.20,.42),.8,260,.35); inn=fabric('PramIn',(.80,.72,.62),.9,300,.4); rub=mat('Rubber',(.03,.03,.032),.6); L=[]
    n,k=30,9; P=[];F=[]    # the tub
    for i in range(k):
        u=i/(k-1); w,l=.17+.06*u**.6,.33+.08*u**.6; z=.52+.26*u
        for j in range(n): a=2*pi*j/n; P.append((w*math.copysign(abs(math.cos(a))**.7,math.cos(a)),l*math.copysign(abs(math.sin(a))**.7,math.sin(a)),z))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1]]; o=base.mesh('tub',P,F,cl); o.modifiers.new('t','SOLIDIFY').thickness=.018; L.append(o)
    P=[];F=[]; m=9; q=22          # the hood: a quarter bellows over the back half
    for i in range(m):
        a=math.radians(8+100*i/(m-1)); pl=1+.03*(i%2)
        for j in range(q+1): b=pi*j/q; x=.236*pl*math.cos(b); r=.40*pl*math.sin(b)**.8 if 0<j<q else 0; P.append((x,.03+r*math.cos(a),.78+r*math.sin(a)*1.0))
    F=[(i*(q+1)+j,i*(q+1)+j+1,(i+1)*(q+1)+j+1,(i+1)*(q+1)+j) for i in range(m-1) for j in range(q)]; o=base.mesh('hood',P,F,cl); o.modifiers.new('t','SOLIDIFY').thickness=.010; L.append(o)
    L.append(prim('box',V((0,.0,.66)),(.36,.62,.10),inn,bevel=.04)); L.append(prim('box',V((0,-.17,.745)),(.40,.40,.09),fabric('Blanket',(.92,.62,.62),.95,200,.5),bevel=.035)); 
    for sx in(-1,1):
        L.append(link(bpy.data.objects.new('fr',curves([(rnd([(sx*.21,.52,1.02),(sx*.21,.36,.78),(sx*.20,-.30,.17)],.10),False),(rnd([(sx*.21,-.36,.70),(sx*.20,.32,.17)],.1),False)],.0095,ch,'fr',3))))
        for y in(-.30,.32):
            w=base.lathe([(.118,-.012),(.135,-.012),(.140,0),(.135,.012),(.118,.012)],rub,40,cap=False); w.matrix_world=Matrix.Translation((sx*.225,y,.14))@Matrix.Rotation(HP,4,'Y'); L.append(w); L.append(link(bpy.data.objects.new('sp',curves([([(sx*.225,y+.12*math.cos(a),.14+.12*math.sin(a)),(sx*.225,y-.12*math.cos(a),.14-.12*math.sin(a))],False) for a in(0,pi/4,pi/2,3*pi/4)],.0025,ch,'sp',1))))
    L.append(link(bpy.data.objects.new('hb',curves([([(-.21,.52,1.02),(.21,.52,1.02)],False)],.014,rub,'hb',3))))
    g=base.put('garden_gnome',(0,.0,0)); return grp(L,'pram'),g
def bonnet():
    """a frilly baby bonnet, about the size of a gnome's head (radius 6 cm), opening towards -Y"""
    w=fabric('Bonnet',(.94,.90,.92),.9,260,.4); n,k=28,8; P=[]
    for i in range(k):
        a=math.radians(-20+110*i/(k-1)); R=.066
        for j in range(n): b=2*pi*j/n; r=R*math.cos(math.radians(110*i/(k-1)-20)*.0+a)*(1.25+.06*(j%2) if i==0 else 1); P.append((r*math.cos(b),R*math.sin(a)*1.0,r*math.sin(b)))
    o=base.mesh('bonnet',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],w); o.modifiers.new('t','SOLIDIFY').thickness=.003; return o
# ------------------------------------------------------------ the cool box
class Cooler:
    """red and white, DO NOT OPEN on the side facing -Y; lid hinged at the back. Origin: middle of the bottom"""
    W,DP,H=.44,.30,.27
    def __init__(s):
        W,Dp,H=s.W,s.DP,s.H; red=mat('CoolRed',(.62,.02,.02),.35,Coat_Weight=.3); wh=mat('CoolWhite',(.86,.86,.84),.4); L=[prim('box',V((0,y*(Dp/2-.012),H/2)),(W,.024,H),red,bevel=.006) for y in(-1,1)]+[prim('box',V((x*(W/2-.012),0,H/2)),(.024,Dp,H),red,bevel=.006) for x in(-1,1)]+[prim('box',V((0,0,.015)),(W,Dp,.03),red,bevel=.004),prim('box',V((0,0,.055)),(W-.05,Dp-.05,.05),wh,bevel=.002),prim('box',V((0,-Dp/2-.002,H*.52)),(W*.80,.004,H*.52),wh,bevel=.001),flat('DO NOT OPEN',(0,-Dp/2-.006,H*.60),.043,(.55,.01,.01)),flat('VERY SECRET',(0,-Dp/2-.006,H*.42),.028,(.02,.02,.02))]
        r=random.Random(3)
        for i in range(34): L.append(prim('box',V((r.uniform(-.17,.17),r.uniform(-.10,.10),.085+r.uniform(0,.02))),(.035,.035,.03),mat('Ice',(.80,.90,.96),.08,Alpha=.55,Coat_Weight=1.),(r.random()*3,r.random()*3,0),.005))
        s.root=grp(L,'cooler'); s.lid=link(bpy.data.objects.new('lid',None)); bpy.context.view_layer.update(); o=prim('box',V((0,-Dp/2,.022)),(W+.014,Dp+.014,.044),wh,bevel=.010); bpy.context.view_layer.update(); M=o.matrix_world.copy(); o.parent=s.lid; o.matrix_basis=M; s.lid.parent=s.root; s.lid.location=(0,Dp/2,H); s.milk=milk(); s.milk.parent=s.root; s.milk.location=(0,0,.085)
    def open(s,f,deg): s.lid.rotation_euler=(math.radians(deg),0,0); s.lid.keyframe_insert('rotation_euler',frame=f)
def milk():
    w=mat('Carton',(.90,.90,.88),.35); b=mat('CartonB',(.05,.20,.58),.35); a,h=.046,.170; P=[(x*a,y*a,z) for z in(0,h) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]+[(-a,0,h+.052),(a,0,h+.052),(-a,0,h+.074),(a,0,h+.074)]
    F=[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(6,7,8,9),(5,6,9),(7,4,8),(8,9,11,10)]; o=base.mesh('milk',P,F,w,False); L=[o,prim('box',V((0,0,.030)),(a*2+.002,a*2+.002,.045),b,bevel=0),flat('MILK',(0,-a-.002,.115),.036,(.05,.20,.58)),flat('$3',(0,-a-.0025,.031),.026,(.95,.95,.9))]
    t=flat('MILK',(0,a+.002,.115),.036,(.05,.20,.58),(90,0,180)); L.append(t); return grp(L,'milk')
# ------------------------------------------------------------ mall cop's scooter, the scam's table
def scooter():
    """two wheels, one platform (22 cm high), a stalk. Faces -Y"""
    b=mat('ScBody',(.05,.05,.055),.4); r=mat('Rubber',(.03,.03,.032),.6); w=mat('ScWhite',(.80,.81,.83),.25,Coat_Weight=.6); L=[prim('box',V((0,0,.195)),(.44,.42,.05),b,bevel=.02),prim('box',V((0,-.18,.33)),(.10,.07,.30),w,(.05,0,0),.02)]
    for sx in(-1,1):
        o=base.lathe([(.14,-.045),(.205,-.045),(.215,-.02),(.215,.02),(.205,.045),(.14,.045)],r,44); o.matrix_world=Matrix.Translation((sx*.285,0,.215))@Matrix.Rotation(HP,4,'Y'); L.append(o); o=base.lathe([(.001,-.048),(.13,-.048),(.13,.048),(.001,.048)],w,36); o.matrix_world=Matrix.Translation((sx*.285,0,.215))@Matrix.Rotation(HP,4,'Y'); L.append(o); L.append(prim('box',V((sx*.285,0,.445)),(.12,.36,.02),w,bevel=.01))
    L.append(link(bpy.data.objects.new('st',curves([(rnd([(0,-.19,.40),(0,-.27,1.12),(0,-.27,1.24)],.05),False),([(-.24,-.26,1.24),(.24,-.26,1.24)],False)],.017,b,'st',3)))); L.append(sign([('MALL COP',.050,0,(1,.8,.1))],(0,-.255,.95),.30,.10,(.03,.05,.16)))
    for sx in(-1,1): L.append(prim('cyl',V((sx*.24,-.26,1.24)),(.040,.040,.11),r,(0,HP,0),.006))
    L.append(prim('sph',V((0,-.27,1.32)),(.07,.07,.09),mat('Beacon',(1.,.35,.02),.2,emit=1.5),bevel=0)); L=[o for o in L]; return grp(L,'scooter')
def card_table():
    felt=mat('TableFelt',(.012,.115,.050),.95,Sheen_Weight=.1); leg=mat('Chrome',(.62,.63,.65),.22,1.); red=mat('RedLac',(.22,.012,.010),.25,Coat_Weight=.5); L=[prim('box',V((0,0,.880)),(1.25,.66,.034),red,bevel=.008),prim('box',V((0,0,.894)),(1.19,.60,.012),felt,bevel=.002)]
    L.append(link(bpy.data.objects.new('legs',curves([([(sx*.54,a*.29,.87),(sx*.54,-a*.29,.01)],False) for sx in(-1,1) for a in(-1,1)],.012,leg,'legs',3)))); return grp(L,'cardtable')
