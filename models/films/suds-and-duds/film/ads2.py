"""The three Volume 2 commercials: Gary's break room, Dot's laundromat, Brenda's bank counter, their props, and the book in each of them."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from people import link, mat, prim, fabric
from motion import curve, smooth
from base import tube
import setpieces as S, props as K, gear as G, food as FD
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__)); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); ev=lambda v,t:v(t) if callable(v) else curve(v,t) if isinstance(v,list) else v
ADS=('snack','suds','bank'); EXPO=dict(snack=-.45,snackbook=-.35,suds=-.15,sudsbook=-.10,bank=-.20,bankbook=-.15); KEEP=('bowtie','sock','redspecs')
def view(): bpy.context.view_layer.update()
def join(L,n): view(); return K.join(L,n)
def group(L,n):
    e=link(bpy.data.objects.new(n,None)); view()
    for o in L: o.parent=e
    return e
def shrimp(d): import shrimp as X; return X.shrimp()
def dot(d): import crowd as C; return C.dot()
def brenda(d): import troupe as T; return T.teller()
MAKE=dict(q=dot,b=brenda,s=shrimp)
def kids(e): return [x for c in e.children for x in [c]+kids(c)]
# ---------------------------------------------------------------- the book
def book(M):
    m=bpy.data.materials.new('Cover'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/cover-front.png'); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; p.inputs['Coat Weight'].default_value=.2; p.inputs['Coat Roughness'].default_value=.3
    w,h,d=.56,.80,.047; b=S.box((-w/2,0.001,0),(w/2,d,h),mat('Pages',(.90,.88,.82),.8),'book',.002); me=bpy.data.meshes.new('cover'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); k=link(bpy.data.objects.new('cover',me)); bk=S.box((-w/2,d,0),(w/2,d+.002,h),mat('CoverBack',(.02,.02,.022),.45),'bookback')
    for o in(b,k,bk): o.matrix_world=M
# ---------------------------------------------------------------- what lands on the spaghetti
def bowtie():
    bt=mat('BowTie',(.012,.012,.016),.38,Sheen_Weight=.5); L=[]; n=18
    for sd in(-1,1):
        P=[]
        for i in range(n+1):
            u=i/n; h=.022+.050*sin(min(1,u*1.15)*pi/2)**1.5; d=.020+.020*sin(u*pi)
            for j in range(16): a=2*pi*j/16; P.append((sd*(.012+.125*u),-d*cos(a)*(1+.25*sin(2*a)),h*sin(a)*(1+.03*sin(u*9))))
        me=bpy.data.meshes.new('bow'); me.from_pydata(P,[],[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(n) for j in range(16)]+[tuple(range(16)),tuple(range(n*16,n*16+16))]); me.materials.append(bt); me.shade_smooth(); L.append(link(bpy.data.objects.new('bow',me)))
    L.append(prim('box',V((0,-.012,0)),(.040,.050,.050),bt,bevel=.012)); return join(L,'bowtie')
def sock():
    """a striped sock, 30 cm, hanging from the origin, toe to -Y"""
    P=[V((0,0,-.0095*i)) for i in range(17)]+[V((0,-.012-.040*sin(a),-.160-.034*(1-cos(a))+.0)) for a in np.linspace(.2,1.4,5)]+[V((0,-.055-.011*i,-.192-.0*i)) for i in range(1,10)]; L=[]; c=[mat('SockW',(.86,.84,.78),.95,Sheen_Weight=.5),mat('SockR',(.80,.05,.04),.95,Sheen_Weight=.5)]; n=len(P); r=lambda i:(.036+.004*(i<2)+.004*sin(max(0,i-14)/8*pi)*(i<23))*(1 if i<n-4 else (1-((i-n+4)/4)**2)**.5*.95+.05)
    for k,i in enumerate(range(0,n-1,2)): j=min(n,i+3); L.append(tube([tuple(p) for p in P[i:j]],[r(x) for x in range(i,j)],c[k%2],16))
    o=join(L,'sock'); o.data.transform(Matrix.Diagonal((.55,1,1,1))); return o
def redspecs():
    m=mat('SpecRed',(.45,.02,.03),.25); f=lambda a:(1 if a>0 else -1)*abs(a)**.65; return join([tube([(sx*.052+.040*f(cos(a)),0,.036*f(sin(a))) for a in np.linspace(0,2*pi,40)],.0042,m,6) for sx in(-1,1)]+[tube([(-.012,0,.006),(.012,0,.006)],.0042,m,6)]+[tube([(sx*.092,0,.006),(sx*.098,.16,-.004)],.0040,m,6) for sx in(-1,1)],'redspecs')
def keeper(n): return dict(bowtie=bowtie,sock=sock,redspecs=redspecs)[n]()
# ---------------------------------------------------------------- 1. Gary's break room
def snack(cozy=True):
    import opinion as O, laundro as LD
    X0,X1,Y0,Y1,H=-3.4,3.4,-4.2,.62,2.75; wl=mat('BreakW',(.60,.62,.50),.8); lo=mat('BreakL',(.12,.24,.23),.6); tr=mat('BreakT',(.75,.72,.62),.5)
    f=mat('BreakF',(.7,.7,.7),.28,Coat_Weight=.3); t=f.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/.40; c.inputs[1].default_value=(.62,.58,.48,1); c.inputs[2].default_value=(.36,.13,.09,1); mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(.013,.017,.011); L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],c.inputs[0]); L.new(c.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    S.box((X0,Y0,-.05),(X1,Y1,0),f)
    for a,b in(((X0,Y1),(X1,Y1+.1)),((X0-.1,Y0),(X0,Y1)),((X1,Y0),(X1+.1,Y1)),((X0,Y0-.1),(X1,Y0))): S.box((*a,0),(*b,H),wl)
    S.box((X0,Y1-.012,.10),(X1,Y1,1.12),lo); S.box((X0,Y1-.03,1.12),(X1,Y1,1.17),tr); S.box((X0,Y1-.03,0),(X1,Y1,.10),tr); S.box((X0,Y0,.10),(X0+.012,Y1,1.12),lo); S.box((X1-.012,Y0,.10),(X1,Y1,1.12),lo)
    S.box((X0,Y0,H),(X1,Y1,H+.05),mat('BreakC',(.66,.66,.62),.9)); e=mat('Tube',(1.,.97,.88),.4,emit=6.5)
    for x,y in((-1.7,-1.0),(1.7,-1.0),(0,-2.9)): S.box((x-.6,y-.14,H-.05),(x+.6,y+.14,H-.01),e); l=G.area((x,y,H-.08),(x,y,0),1.2,46,(1.,.93,.80))
    G.area((-1.9,-2.8,2.3),(0,-.3,1.2),1.0,72,(1.,.88,.74)); G.area((2.6,-.9,1.7),(.2,-.2,1.2),.8,34,(1.,.55,.32)); G.area((-2.7,.1,2.0),(-.4,-.3,1.3),.7,26,(.45,.75,1.))
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.50,.55,.55,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16
    # a notice board, a clock, a sign, a cooler, a bin
    k=mat('CorkB',(.45,.27,.13),.9); wd=mat('CorkF',(.25,.12,.05),.5); S.box((-2.25,Y1-.03,1.35),(-1.05,Y1-.012,2.15),wd); S.box((-2.20,Y1-.036,1.40),(-1.10,Y1-.03,2.10),k); ink=mat('NoteInk',(.05,.05,.06),.7); r=random.Random(4)
    for x,z,wd_,h,col,tx in((-1.92,1.86,.40,.30,(.92,.90,.82),'QUIET|PLEASE'),(-1.42,1.88,.34,.26,(.95,.80,.25),'LOST:|DUCK'),(-1.88,1.53,.34,.20,(.55,.78,.85),'FOUND:|DUCK'),(-1.40,1.56,.38,.22,(.92,.62,.60),'DO NOT|TAP GLASS')):
        S.box((x-wd_/2,Y1-.040,z-h/2),(x+wd_/2,Y1-.036,z+h/2),mat('Nt%.1f%.1f'%(x,z),col,.8))
        for i,q in enumerate(tx.split('|')): S.text(q,(x,Y1-.0415,z+(.25-.5*i)*h*.8),h*.30,ink,(90,0,0),.0003)
    prim('cyl',V((1.75,Y1-.03,2.12)),(.42,.42,.05),mat('ClkR',(.05,.05,.055),.3),(pi/2,0,0),.01,40); prim('cyl',V((1.75,Y1-.058,2.12)),(.37,.37,.006),mat('ClkF',(.88,.87,.80),.4),(pi/2,0,0),0,40)
    for a,l in((.9,.10),(-1.6,.15)): prim('box',V((1.75+.5*l*sin(a),Y1-.064,2.12+.5*l*cos(a))),(.014,.004,l),ink,(0,a,0),0)
    if cozy:
        b=mat('CoolB',(.72,.76,.78),.35); prim('box',V((1.55,.30,.52)),(.34,.34,1.04),b,bevel=.02); wt=mat('CoolW',(.22,.55,.80),.05,Alpha=.55,Coat_Weight=1.); prim('cyl',V((1.55,.30,1.27)),(.29,.29,.40),wt,bevel=.05,seg=40); prim('box',V((1.55,.12,.80)),(.20,.02,.14),mat('GBlack',(.012,.012,.014),.4)); LD.chair((-2.45,-.10),.5,(.80,.36,.05)); LD.chair((2.55,-.35),-.9,(.08,.35,.36))
def coatpanel():
    """the front of a trench coat, standing where nobody should be: behind the ducks"""
    m=fabric('Trench2',(.42,.235,.085),.8,420,.35); n=40; P=[]; Z=np.linspace(.44,1.20,20)
    for z in Z:
        for j in range(n+1): a=pi+pi*j/n; r=1+.02*sin(a*11+z*6); P.append((.165*r*cos(a),.12*r*sin(a),z))
    me=bpy.data.meshes.new('panel'); me.from_pydata(P,[],[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(19) for j in range(n)]); me.shade_smooth(); me.materials.append(m); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); L=[link(bpy.data.objects.new('panel',me))]; d=mat('Trench2D',(.09,.05,.025),.7); bu=mat('Buckle2',(.10,.055,.03),.35)
    L+=[prim('box',V((0,-.118,.975)),(.27,.022,.042),d,bevel=.006),prim('box',V((.0,-.134,.975)),(.060,.012,.054),bu,bevel=.006)]+[prim('cyl',V((sx*.06,-.120,z)),(.030,.030,.012),bu,(pi/2,0,0),.002) for sx in(-1,1) for z in(.66,.86,1.045,1.105)]
    return L
def gary(shot,A,fr,T,key,hide,THING):
    import ducks as D, gary as GA
    t0=S.text; sw=dict(CHIPS='HOT',CANDY='COLD',WATER='DIET',GUM='LARGE',NUTS='USED',MINTS='DUCK'); S.text=lambda s,*a,**k:t0(sw.get(s,s),*a,**k)
    try: g=GA.Gary()
    finally: S.text=t0
    k=shot['g']; vo=shot.get('vo',[]); tk=D.talk(vo,'v',k.get('talk',.8)); P=coatpanel(); view(); bpy.data.materials['GGlass'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.02
    for o in P: o.location=o.location+V((-.03,-GA.DP/2+.44,0)); o.parent=g.b
    names=('tilt','look','lid','low','brow','by','shake','squash','wild','win','yaw')
    for f in fr: t=T(f); g.pose(f,ev(k.get('m',Matrix()),t),flap=max(ev(k.get('flap',0),t),.95*tk(t)),t=t,**({} if 'win' in k else dict(win=.4)),**{n:(k[n](t) if callable(k[n]) else k[n]) for n in names if n in k})
    mq=next(o for o in kids(g.e) if o.type=='FONT' and o.data.body=='SNACKS'); disp=k.get('disp',[(0,'SNACKS')]); L=[(a,x) for a,x in disp]; objs=[]
    for i,(a,x) in enumerate(L):
        o=mq if i==0 else mq.copy()
        if i: o.animation_data_clear(); o.data=mq.data.copy(); link(o)
        o.data.body=x; o.data.size=.105 if len(x)<8 else .082; b=L[i+1][0] if i+1<len(L) else 99; objs.append((o,a,b,i))
        for f in fr: hide(o,(a<=T(f)<b or (i==0 and T(f)<a)) and T(f)<k.get('gone',99),f)
    own=[q.o for q,_,_ in g.d]; al=[o for o in kids(g.e) if o.type in('MESH','CURVE','FONT') and o not in own and o not in ([x[0] for x in objs] if len(objs)>1 else [])]; THING['gary']=al
    if 'gone' in k:
        for o in own:
            for f in fr: hide(o,T(f)<k['gone'] and (o in own or not o.hide_render),f)
    if 'vend' in k:
        a,b,i=k['vend']; q,p,_=g.d[i]
        for f in fr: u=max(0,min(1,(T(f)-a)/(b-a))); g.spin(i,f,-u*4*pi); q.pose(f,Tr(p+V((0,-.14*u,0)))@R_(.1*sin(u*12),'Z')); q.face(f,quack=.9*(sin(u*14)>0),turn=.5*sin(T(f)*6),nod=0)
    if k.get('light2'):      # hot on the left, cold in the middle
        for x,c,(a,b) in k['light2']:
            l=bpy.data.lights.new('hc','AREA'); l.size=.16; l.color=c; o=link(bpy.data.objects.new('hc',l)); o.location=(x,-.36,1.10); o.visible_camera=False
            for f in fr: l.energy=2.2*(a<=T(f)<b); l.keyframe_insert('energy',frame=f)
def ducks(shot,A,fr,T,hide):
    import ducks as D
    for n,x in enumerate(shot.get('ducks',[])):
        q=D.Duck(x['kind'],x.get('scale',1.),own=True,wings='fly' in x); qq=D.quacks(x.get('qq',()),x.get('qd',.24))
        for f in fr:
            t=T(f); M=x['m'](t) if callable(x['m']) else x['m']
            if x.get('hat'): a=A['s']; p=a.mouth(t); q0=a.point('Head',a.p.sk_mouth+V((0,1,0)),t)-p; M=Tr(p+V(x['hat']))@R_(math.atan2(-q0.x,q0.y),'Z')@M
            q.pose(f,M,fly=x['fly'](t) if 'fly' in x else None,on=x.get('t0',-9)<=t<x.get('t1',99),sc=x['sc'](t) if callable(x.get('sc')) else x.get('sc',1.)); q.face(f,quack=qq(t)*x.get('loud',1.),turn=ev(x.get('turn',0),t),nod=ev(x.get('nod',0),t))
def snackbook():
    import ducks as D
    snack(False); book(Tr((-.36,-.62,.0))@R_(.16,'Z')@R_(-.06,'X'))
    q=D.Duck('yellow',.80,own=True); q.pose(1,Tr((.98,-1.02,0))@R_(-.75,'Z')); q.face(1,quack=.9,turn=-.2); q=D.Duck('mallard',.80,own=True); q.pose(1,Tr((.14,.05,0))@R_(-.2,'Z')); q.face(1,turn=.2); q=D.Duck('white',.80,own=True); q.pose(1,Tr((-.98,-.50,0))@R_(.7,'Z')); q.face(1,quack=.3)
# ---------------------------------------------------------------- 2. Dot's laundromat
RAIL=(-2.62,-1.02,1.72,1.80)     # x0,x1,y,z
def suds():
    import laundro as L
    L.build(); L.light(); G.area((-1.5,-1.9,2.3),(-.7,1.,1.3),1.2,46,(1.,.92,.80))
    for o in [x for x in bpy.data.objects if x.name.startswith('basket') and x.parent is None and x.location.x<0]: [bpy.data.objects.remove(q) for q in kids(o)+[o]]
    view()
    for o in [x for x in bpy.data.objects if x.type=='MESH' and (lambda c:-3.45<c.x<-1.25 and -.4<c.y<.65 and .01<c.z<1.3)(x.matrix_world@(sum((V(b) for b in x.bound_box),V())/8))]: bpy.data.objects.remove(o)      # the folding table is in the way
def hung(x,y,z,col,name,turn=0):
    """a trench coat on a hanger"""
    import ducks as D
    o,m,md=D.coat_mesh(); c=m.copy(); c.name=name; c.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*col,1)
    for l in list(c.node_tree.links):
        if l.to_socket.name=='Base Color': c.node_tree.links.remove(l)
    o.data.materials.clear(); o.data.materials.append(c); L=[o]
    for sd in(-1,1): L.append(D.tube([(sd*.20,0,1.30),(sd*.265,0,1.22),(sd*.300,0,1.05),(sd*.315,-.01,.85),(sd*.315,-.02,.66)],[.050,.070,.066,.060,.064],c,'slv'))
    k=mat('Chrome2',(.75,.76,.78),.12,1.); L.append(tube([(0,0,1.36),(0,0,1.50),(.0,.0,1.52)]+[(0+.022*sin(a),0,1.535+.022*(1-cos(a))-.02) for a in np.linspace(0,4.2,10)],.004,k,6)); e=group(L,name); e.matrix_world=Tr((x,y,z))@R_(turn,'Z')@Matrix.Diagonal((.95,.80,1,1)); return e
def rail(gap=None):
    x0,x1,y,z=RAIL; k=mat('Chrome2',(.75,.76,.78),.12,1.); tube([(x0,y,z),(x1,y,z)],.014,k,12)
    for x in(x0,x1): tube([(x,y,.06),(x,y,z)],.014,k,12); tube([(x,y-.24,.06),(x,y+.24,.06)],.014,k,12)
    for i,(x,c) in enumerate(((-2.48,(.10,.14,.26)),(-2.22,(.45,.06,.06)),(-1.32,(.10,.24,.18)),(-1.12,(.62,.56,.42)))): hung(x,y,z-1.535,c,f'Coat{i}',1.15 if i%2 else 1.4)
def shirt():
    """a white T-shirt held up by the shoulders, with a lot of pastrami on it. origin: middle of the collar, front to -Y"""
    import deli
    w=fabric('ShirtW',(.86,.85,.80),.9,420,.3); n=150; P=[];F=[]; ix={}
    def inside(x,z): return (abs(x)<.235 and -.62<z<=0 and not(x*x/.0081+z*z/.0064<1)) or (abs(x)<.37 and -.20-(abs(x)-.23)*.25<z<-.0-(abs(x)-.23)*.45 and abs(x)>=.23)
    for i in range(n+1):
        for j in range(n+1): x=-.37+.74*i/n; z=-.62*j/n; ix[i,j]=len(P); P.append((x,.016*sin(x*19+1)*(-z*1.6)+.010*sin(x*31+z*9),z))
    for i in range(n):
        for j in range(n):
            x=-.37+.74*(i+.5)/n; z=-.62*(j+.5)/n
            if inside(x,z): F.append((ix[i,j],ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
    me=bpy.data.meshes.new('shirt'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(w); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); o=link(bpy.data.objects.new('shirt',me)); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.004; L=[o]; r=random.Random(5)
    for i in range(17):
        s=deli.slice_obj(i); s.scale=(1.15,)*3; s.location=(r.uniform(-.17,.17),-.022-.0035*i%.02,-.13-.44*r.random()); s.rotation_euler=(pi/2+r.uniform(-.2,.2),0,0); s.rotation_euler=(pi/2+r.uniform(-.15,.15),r.uniform(0,6.28),0); L.append(s)
    return group(L,'shirtg')
def fluffy(i):
    """a ten dollar note that came out of the dryer"""
    r=random.Random(i); n=30; P=[];F=[]; m=mat('FluffN',(.36,.60,.32),.95,Sheen_Weight=1.); m2=mat('FluffE',(.80,.90,.70),.95,Sheen_Weight=1.)
    for s in(-1,1):
        for a in range(n+1):
            for b in range(17):
                u,v=a/n*2-1,b/16*2-1; e=(max(0,1-abs(u)**4)*max(0,1-abs(v)**4))**.5; P.append((u*.082,v*.040,s*(.020*e*(1+.35*sin(a*2.1+i)*sin(b*1.9))+.0008)+.012*sin(u*2+i)))
    q=lambda s,a,b:s*(n+1)*17+a*17+b; F=[(q(1,a,b),q(1,a+1,b),q(1,a+1,b+1),q(1,a,b+1)) for a in range(n) for b in range(16)]+[(q(0,a,b+1),q(0,a+1,b+1),q(0,a+1,b),q(0,a,b)) for a in range(n) for b in range(16)]
    me=bpy.data.meshes.new('fl'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); L=[link(bpy.data.objects.new('fl',me))]
    f=[]
    for k in range(260):    # the fluff
        s=r.choice((0,1)); a=r.randrange(1,n); b=r.randrange(1,16); p=V(P[q(s,a,b)]); d=V((p.x*2,p.y*4,(1 if s else -1)*.05)).normalized(); f.append(([tuple(p),tuple(p+d*.012+V((r.uniform(-.006,.006),r.uniform(-.006,.006),0)))],False))
    L.append(link(bpy.data.objects.new('fz',S.curves(f,.0011,m2,'fz',1))))
    for s in(1,-1): t=S.text('$10',(0,0,s*.022),.042,mat('FluffT',(.03,.16,.05),.9),(0 if s>0 else 180,0,0),.003); L.append(t)
    return join(L,'fluffy')
def opendryer(name='F0'):
    """one dryer stands open"""
    R=Tr((2.35,2.63,1.02)); cz=.98*.46; r=.258; bpy.data.objects.remove(bpy.data.objects[f'{name}_glass']); import laundro as L; L.SPIN.pop(name); k=mat('DrumIn',(.05,.05,.055),.5,.6); ch=mat('Chrome2',(.75,.76,.78),.12,1.)
    prim('cyl',V((2.35,2.60,1.02+cz)),(.46,.46,.02),k,(pi/2,0,0),0,40); c=V((2.35+.27,2.60,1.02+cz)); tube([tuple(c+V((.02+.0*a,-.26-.24*cos(a),.24*sin(a)))) for a in np.linspace(0,2*pi,40)],.026,ch,10); g=prim('sph',c+V((.03,-.26,0)),(.05,.42,.42),mat('DrG',(.5,.6,.6),.05,Alpha=.35,Coat_Weight=1.),seg=32)
def sudsextras(shot,A,fr,T,key,hide,THING):
    import deli
    W=shot.get('world',{}); q=A.get('q'); rail()
    if q and W.get('sock',1):          # static: it has been on her head since before the ad began
        o=sock(); h=q.p; w=h.sk['w']; p0=V((w*.86,h.sk['y']-.01,h.sk['top']-.050)); G0=W.get('sockoff',99)
        for f in fr:
            t=T(f); O=q.point('Head',p0,t); x=(q.point('Head',p0+V((1,0,0)),t)-O); z=(q.point('Head',p0+V((0,0,1)),t)-O); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=O
            key(o,M@R_(-1.95+.10*sin(t*9)+.05*sin(t*23),'Y')@R_(.35,'Z')@Tr((0,0,.015)),f); hide(o,t<G0,f)
    if 'shirt' in W:
        k=W['shirt']; e=shirt(); e.rotation_mode='QUATERNION'
        for f in fr: t=T(f); l=q.grip('Left',t).translation; r=q.grip('Right',t).translation; X=(l-r).normalized(); Z=V((0,0,1)); Z=(Z-X*Z.dot(X)).normalized(); Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=(l+r)/2+V((0,-.03,.025)); key(e,M@R_(k(t),'X'),f)
    if 'lens' in W:         # pastrami on the camera, and a rag. places in camera space: x right, y up, 0.30 m ahead
        k=W['lens']; C=V(shot['cam']['at']); D=(V(shot['cam']['look'])-C).normalized(); Rr=D.cross(V((0,0,1))).normalized(); U=Rr.cross(D); d=.30; at=lambda x,y,dd=0:C+D*(d+dd)+Rr*x+U*y; Qm=Matrix((Rr,U,-D)).transposed().to_4x4()
        for i,(t0,x,y,a) in enumerate(k['hits']):
            o=deli.slice_obj(i+2)
            for f in fr:
                t=T(f); s=min(1,max(0,(t-t0)/.10)); wx=k['wipe'](t); sl=.030*max(0,t-t0)**1.5; xx=max(x,wx) if t>k['tw'] else x; p=V((-.75,.95,1.25)).lerp(at(x,y),s) if s<1 else at(xx,y-sl,-.012*i); sq=1+.5*math.exp(-max(0,t-t0-.1)*14)*(s>=1); key(o,Tr(p)@Qm@R_(a,'Z')@Matrix.Diagonal((sq,sq,.3,1)),f,.95); hide(o,t>=t0 and xx<.36,f)
        m=fabric('Rag',(.30,.55,.62),.95,300,.6); n=16; r=random.Random(2); P=[((i/n-.5)*.17+.006*sin(j*1.7),(j/n-.5)*.15+.006*sin(i*1.9),.010*sin(i*1.3)*cos(j*1.1)) for i in range(n+1) for j in range(n+1)]; me=bpy.data.meshes.new('rag'); me.from_pydata(P,[],[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)]); me.shade_smooth(); me.materials.append(m); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); o=link(bpy.data.objects.new('rag',me))
        for f in fr: t=T(f); key(o,Tr(at(k['wipe'](t)-.045,-.01+.035*sin(t*16),.012))@Qm@R_(.2*sin(t*14),'Z'),f); hide(o,t>k['tw']-.1 and k['wipe'](t)<.42,f)
    if 'note' in W:
        m=mat('Dirty',(.17,.19,.09),.95); b=[]; e=link(bpy.data.objects.new('dirty',FD.bill_mesh())); e.data.materials.clear(); e.data.materials.append(m); t_=S.text('$100',(0,0,.0012),.040,mat('DirtyI',(.60,.62,.42),.9),(0,0,0),0); br=mat('Mud',(.06,.035,.015),.6); rr=random.Random(3); L=[t_]+[prim('sph',V((rr.uniform(-.065,.065),rr.uniform(-.025,.025),.001)),(rr.uniform(.008,.024),rr.uniform(.006,.016),.004),br,seg=10) for _ in range(9)]; g=group([e]+L,'dirtynote')
        for f in fr: t=T(f); G_=q.grip(W['note'],t); p=G_.translation; c=V(ev(shot['cam']['at'],t)); fw=(c-p).normalized(); X=V((0,0,1)).cross(fw).normalized(); Y=fw.cross(X); M=Matrix((X,Y,fw)).transposed().to_4x4(); M.translation=p+V((0,0,.055))+fw*.03; key(g,M@R_(.12*sin(t*3),'Z'),f,1.35)
    if 'blow' in W:
        opendryer(); 
        for i in range(6): o=fluffy(i); FD._c[('bill',i)]=o.data; bpy.data.objects.remove(o)
        for i,(t0,n) in enumerate(W['blow']): FD.debris(fr,T,t0,(2.35,2.45,1.47),dict(bill=n),seed=5+i,speed=(3.5,10.),up=.25,cone=((-.18,-1,.12),2.6),spread=.09,big=1.25)
        for i in range(W.get('pile',26)): r=random.Random(i+40); o=link(bpy.data.objects.new('fl0',FD._c[('bill',i%6)])); o.location=(r.uniform(1.6,3.0),r.uniform(1.3,2.4),.02+.03*r.random()); o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6)); 
def sudsbook(fr=None):
    import laundro as L
    suds(); rail(); book(Tr((-1.30,.20,0))@R_(.16,'Z')@R_(-.06,'X'))
# ---------------------------------------------------------------- 3. Brenda's counter
CT=1.06; C2=(-.43,-.02)      # the second dish, there from the first picture
def bank():
    import bank as BK
    BK.hall(); BK.hall_light(); G.area((-.9,-1.9,2.3),(0,.5,1.4),.9,44,(1.,.90,.76)); G.area((1.6,-1.2,1.5),(0,.4,1.3),.6,14,(.75,.88,1.))
def silver(): return mat('Cloche',(.78,.78,.80),.10,1.)
def cloche(r=.215,h=.36):
    m=silver(); br=mat('BrassB',(.85,.58,.22),.22,1.); P=[(r+.012,0),(r+.014,.010),(r,.012)]+[(r*cos(a)**.55,.05+(h-.05)*sin(a)) for a in np.linspace(0,1.52,16)]; o=FD.lathe(P,m,64,'cloche'); k=[prim('cyl',V((0,0,h+.012)),(.022,.022,.03),br,bevel=0),prim('sph',V((0,0,h+.042)),(.052,.052,.042),br)]; return join([o]+k,'cloche')
def platter(at,r=.255): o=FD.lathe([(r*.7,.002),(r,.012),(r+.008,.016),(r,.018),(r*.86,.010),(0.001,.009)],silver(),64,'platter'); o.location=(*at,CT); return o
def garnish(at,r=.22,seed=1):
    rr=random.Random(seed)
    for i in range(26): a=2*pi*i/26; o=FD.obj(FD.leaf(i%5+1,.13,.075,.016)); o.location=(at[0]+r*cos(a),at[1]+r*sin(a),CT+.026+.010*rr.random()); o.rotation_euler=(rr.uniform(-.3,.3),rr.uniform(-.3,.3),a+pi/2)
def place_burger(at,sc=1.,turn=0): o=FD.burger(True); o.location=at; o.scale=(sc,)*3; o.rotation_euler=(0,0,turn); return o
def pyramid(at,sc=1.05):
    d=.128*sc; z=CT+.010; L=[]
    for k,n in enumerate((3,2,1)):
        for i in range(n):
            for j in range(n): L.append(place_burger((at[0]+(i-(n-1)/2)*d,at[1]+(j-(n-1)/2)*d,z+.094*sc*k),sc,.1*(i-j)))
    return L
def stamp():
    w=mat('Mahog',(.20,.055,.022),.28,Coat_Weight=.4); br=mat('BrassB',(.85,.58,.22),.22,1.); r=mat('StampR',(.55,.02,.02),.6); return join([prim('cyl',V((0,0,.015)),(.19,.19,.03),r,bevel=.004,seg=48),prim('cyl',V((0,0,.045)),(.20,.20,.03),br,bevel=.006,seg=48),FD.lathe([(.05,.06),(.028,.08),(.020,.12),(.024,.17),(.040,.20),(.038,.235),(.012,.250)],w,32,'hd')],'stamp')
def pickle(seed=0):
    g=mat('PickleR',(.035,.085,.010),.25,Coat_Weight=.6); f=mat('PickleF',(.26,.34,.055),.20,Coat_Weight=1.,Subsurface_Weight=.3,Subsurface_Scale=.01); s=mat('PickleS',(.50,.55,.20),.3); R=.052; L=[FD.lathe([(R*.97,-.004),(R,0),(R*.97,.004)],g,48,'pk',.06,seed),FD.lathe([(R*.93,-.0046),(R*.93,.0046)],f,48,'pk',.06,seed)]+[prim('sph',V((.026*cos(a),.026*sin(a),.0046)),(.013,.006,.003),s,(0,0,a),0,10) for a in np.linspace(0,2*pi,10)[:-1]]; return join(L,'pickle')
def ledger():
    """an open account book, 46 cm across, covers down"""
    c=mat('LedC',(.05,.16,.10),.6); p=mat('LedP',(.88,.84,.70),.8); k=mat('LedI',(.05,.05,.07),.7); r=mat('LedR',(.65,.03,.03),.7); L=[prim('box',V((0,0,.006)),(.48,.32,.010),c,bevel=.004)]
    for sx in(-1,1):
        L.append(prim('box',V((sx*.114,0,.026)),(.222,.298,.030),p,(0,sx*.05,0),.010))
        for i in range(8): L.append(prim('box',V((sx*.114,.105-.030*i,.0425+.0)),(.17,.003,.0012),k if i%3 else r,(0,sx*.05,0),0))
        L.append(S.text('$$$',(sx*.114,.128,.0428),.030,r,(0,0,0),.0004))
    L+=[prim('box',V((x,.0,.0435)),(.030,.30,.0014),mat('Grill',(.05,.025,.01),.6),(0,0,0),0) for x in()]; return join(L,'ledger')
def grill(at,w=.62,d=.40):
    x,y=at; k=mat('GrillK',(.018,.018,.020),.45,.5); hot=mat('Coal',(1.,.20,.03),.6,emit=7.); st=mat('GrillS',(.35,.35,.36),.35,1.); prim('box',V((x,y,CT+.055)),(w,d,.11),k,bevel=.012); prim('box',V((x,y,CT+.112)),(w-.06,d-.06,.004),hot,bevel=0)
    for i in range(12): xx=x-w/2+.05+(w-.10)*i/11; tube([(xx,y-d/2+.01,CT+.135),(xx,y+d/2-.01,CT+.135)],.0062,st,8)
    for yy in(y-d/2+.01,y+d/2-.01): tube([(x-w/2+.02,yy,CT+.135),(x+w/2-.02,yy,CT+.135)],.008,st,8)
    return hot
def flames(at,fr,T,w=.54,d=.32,n=26,big=1.):
    rr=random.Random(3); col=[(1.,.22,.02),(1.,.45,.05),(1.,.75,.22)]
    for i in range(n):
        m=mat(f'Fl{i%3}',col[i%3],.5,emit=1.1+.5*(i%3)); r=rr.uniform(.020,.040); h=rr.uniform(.12,.26)*big; o=FD.lathe([(.001,0),(r*.8,h*.10),(r,h*.25),(r*.62,h*.55),(r*.25,h*.82),(.001,h)],m,14,'flame'); o.visible_shadow=False; x,y=at[0]+rr.uniform(-w/2,w/2),at[1]+rr.uniform(-d/2,d/2); p=rr.uniform(0,6)
        for f in fr: t=T(f); s=.65+.35*sin(t*(17+i%5)+p)+.25*sin(t*31+p*2); s=max(.2,s); key_=o; o.location=(x+.008*sin(t*13+p),y,CT+.10); o.scale=(.85+.2*sin(t*19+p),.85+.2*sin(t*19+p),s); o.rotation_euler=(.18*sin(t*11+p),.22*sin(t*9+p),0); [o.keyframe_insert(q,frame=f) for q in('location','scale','rotation_euler')]
    l=bpy.data.lights.new('Fire','POINT'); l.color=(1.,.45,.12); l.shadow_soft_size=.15; o=link(bpy.data.objects.new('Fire',l)); o.location=(at[0],at[1]-.05,CT+.42); o.visible_glossy=False
    for f in fr: t=T(f); l.energy=11*big*(1+.25*sin(t*23)+.15*sin(t*41)); l.keyframe_insert('energy',frame=f)
def bankextras(shot,A,fr,T,key,hide,THING):
    W=shot.get('world',{}); b=A.get('b')
    if W.get('dish2',1):        # the dish nobody mentions
        platter(C2); garnish(C2); c=cloche(.225,.50); l=W.get('lift2')
        for f in fr:
            t=T(f); o,tl=l(t) if l else (V((0,0,.0)),0.); key(c,Tr(V((*C2,CT+.030))+V(o))@R_(tl,'Y')@R_(W.get('rock',lambda t:0)(t),'X'),f)
        THING['dish']=c
        if W.get('peek',1):    # two feelers that do not fit under the lid
            m=mat('FeelP',(.80,.22,.12),.35)
            for sx in(-1,1): o_=tube([(C2[0]+.20*sx*.5,C2[1]-.20,CT+.034),(C2[0]+sx*.16,C2[1]-.27,CT+.040),(C2[0]+sx*.24,C2[1]-.32,CT+.030),(C2[0]+sx*.30,C2[1]-.335,CT-.02),(C2[0]+sx*.32,C2[1]-.345,CT-.10)],[.006,.0055,.005,.004,.0025],m,8); [hide(o_,W.get('peekt',(-9,99))[0]<=T(f)<W.get('peekt',(-9,99))[1],f) for f in fr]
    if 'dish1' in W:
        k=W['dish1']; at=k['at']; platter(at); pyramid(at); c=cloche(.225,.42)
        for f in fr: t=T(f); o,tl=k['lift'](t); key(c,Tr(V((*at,CT+.018))+V(o))@R_(tl,'Y'),f)
    for i,(x,y,z,s) in enumerate(W.get('burgers',[])): place_burger((x,y,CT+z),s,.4*i)
    if 'slam' in W:
        for f in fr: pass
        k=W['slam']
        for i,(x,y) in enumerate(k['at']):
            o=place_burger((x,y,CT),1.35,.3*i)
            for f in fr: u=max(0,k['t']-T(f)); v=max(0,T(f)-k['t']); q=1-.35*math.exp(-v*9)*cos(v*28)*(v>0); key(o,Tr((x,y+.12*min(1,u*6),CT+min(.55,u*4.0)))@R_(.3*i,'Z')@Matrix.Diagonal((1/q**.5,1/q**.5,q,1)),f,1.35)
    if 'stamp' in W:
        k=W['stamp']; o=stamp(); x,y=k['at']; bg=place_burger((x,y,CT),1.7)
        for f in fr:
            t=T(f); z=k['z'](t); key(o,Tr((x,y+.10*max(0,z-.2),CT+z)),f); q=.12+.0*t if t>=k['t'] else 1.; key(bg,Tr((x,y,CT))@Matrix.Diagonal((1.42 if q<1 else 1,1.42 if q<1 else 1,q,1)),f,1.7)
        ink=mat('StampI',(.62,.01,.01),.6); t_=S.text('APPROVED',(x,y,CT+.0232),.052,ink,(0,0,12),.0006); [hide(t_,T(f)>=k['t'],f) for f in fr]
        FD.debris(fr,T,k['t'],(x,y,CT+.05),dict(leaf=10,shred=10,tomato=9,beef=16,cheese=2,drop=8),seed=4,speed=(1.5,4.),up=.35,floor=CT,spread=.05,big=1.5)
    if 'pickles' in W:
        k=W['pickles']; cm=shot['cam']
        for i,(t0,x,y,a) in enumerate(k['hits']):
            o=pickle(i)
            for f in fr:
                t=T(f); C=V(ev(cm['at'],t)) if not isinstance(cm['at'],tuple) else V(cm['at']); D=(V(ev(cm['look'],t)) if not isinstance(cm['look'],tuple) else V(cm['look']))-C; D=D.normalized(); Rr=D.cross(V((0,0,1))).normalized(); U=Rr.cross(D); Qm=Matrix((Rr,U,-D)).transposed().to_4x4(); s=min(1,max(0,(t-t0)/.12)); p=(b.grip('Right',t).translation if b else V((.2,.4,1.4))).lerp(C+D*.30+Rr*x+U*(y-.022*max(0,t-t0)**1.4),s); sq=1+.35*math.exp(-max(0,t-t0-.12)*16)*(s>=1); key(o,Tr(p)@Qm@R_(a+(1-s)*7,'X' if s<1 else 'Z')@Matrix.Diagonal((sq,sq,.8,1)),f); hide(o,t>=t0,f)
    if 'jar' in W:
        g=mat('JarG',(.85,.95,.85),.03,Alpha=.18,Coat_Weight=1.); j=[FD.lathe([(.05,.0),(.058,.004),(.060,.02),(.060,.13),(.050,.15),(.050,.165)],g,40,'jar'),FD.lathe([(.053,.006),(.055,.02),(.055,.10),(.001,.10)],mat('Brine',(.45,.60,.15),.05,Alpha=.45),40,'brine')]; r=random.Random(2)
        for i in range(9): p=pickle(i); p.scale=(.62,)*3; p.matrix_world=Tr((r.uniform(-.02,.02),r.uniform(-.02,.02),.018+.010*i))@R_(r.uniform(-.5,.5),'X')@R_(r.uniform(-.5,.5),'Y')@Matrix.Scale(.62,4); j.append(p)
        e=group(j,'jarg')
        for f in fr: G_=b.grip('Left',T(f)); key(e,Tr(G_.translation+V((0,-.0,-.075))),f,1.05)
    if 'cook' in W:
        k=W['cook']; at=k['at']; grill(at); flames(at,fr,T,big=k.get('big',1.)); o=ledger()
        for f in fr: t=T(f); z,a=k['flip'](t); key(o,Tr((at[0],at[1],CT+.143+z))@R_(a,'X')@Tr((0,0,-.02*(z>0))),f)
        if b:
            sp=mat('GrillS',(.35,.35,.36),.35,1.); s=join([prim('box',V((0,0,.0)),(.13,.15,.004),sp,bevel=.001),tube([(0,.07,.0),(0,.12,.04),(0,.34,.10)],.007,sp,8),prim('cyl',V((0,.40,.122)),(.030,.030,.14),mat('Mahog',(.20,.055,.022),.28),(pi/2-.30,0,0),.004)],'spatula')
            for f in fr:
                t=T(f); g=b.grip('Right',t).translation; q=V((at[0]+.10,at[1]+.0,CT+.150+.6*min(.12,k['flip'](t)[0]))); d=(q-g); yaw=math.atan2(-d.x,d.y)+pi; L_=d.length; key(s,Tr(g)@d.to_track_quat('-Y','Z').to_matrix().to_4x4()@Tr((0,-.40,-.122)),f)
def bankbook(fr,T):
    bank(); at=(-.30,.02); book(Tr((-.30,-.12,CT+.0))@R_(.13,'Z')@R_(-.05,'X')); place_burger((-.78,-.10,CT),1.15,1.); place_burger((-.74,.10,CT),1.15,2.); grill((.95,.05),.52,.36); flames((.95,.05),fr,T,.42,.26,16,.8); o=ledger(); o.matrix_world=Tr((.95,.05,CT+.143))@R_(.12,'Z')
def scene(set_,shot,fr,T):
    if set_=='snack': snack()
    elif set_=='snackbook': snackbook()
    elif set_=='suds': suds()
    elif set_=='sudsbook': sudsbook()
    elif set_=='bank': bank()
    elif set_=='bankbook': bankbook(fr,T)
def extras(set_,shot,A,fr,T,key,hide,THING):
    if set_=='snack':
        if 'g' in shot: gary(shot,A,fr,T,key,hide,THING)
        if shot.get('world',{}).get('table'): import laundro as L; L.table(shot['world']['table'],.62,.55,.92)
        ducks(shot,A,fr,T,hide)
    if set_=='suds':
        sudsextras(shot,A,fr,T,key,hide,THING)
    if set_ in('suds','sudsbook'): import laundro as L; L.spin(fr,T,lambda n,t:t*5)
    if set_=='bank': bankextras(shot,A,fr,T,key,hide,THING)
def late(shot,A,fr,T,hide,gun):
    """a detective nobody can see until t"""
    if shot.get("hero",{}).get("notail"): A["s"].p.parts["tail"].hide_render=True
    if gun and 'draws' in shot['hero']: [hide(gun,T(f)>=shot['hero']['draws'],f) for f in fr]
    t0=shot['hero'].get('seen',-9) if 'hero' in shot else None; t1=shot.get('hero',{}).get('gone',99)
    if t0 is None or (t0<0 and t1>90): return
    for o in list(A['s'].p.parts.values())+([gun] if gun and 'draws' not in shot['hero'] else []):
        for f in fr: hide(o,t0<=T(f)<t1,f)
