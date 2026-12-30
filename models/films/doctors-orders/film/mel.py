"""Melikoi, the raw blue shrimp who is jealous of Shrimp, and what he brings: spaghetti eye beams, his shrine office, a business card, sunglasses, a ball of noodles in mid-air."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import shrimp as S, spag, noir as N, setpieces as SP, people as Q, base
from people import mat, prim, link
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__))
def tag():
    """the shop's price tag, still on its string. Origin where the string is tied, hangs down -Z, faces -Y"""
    import props as K
    w=mat('TagCard',(.93,.90,.80),.6); r=mat('TagRed',(.75,.02,.02),.5); k=mat('TagInk',(.03,.03,.03),.5); L=[base.tube([(0,0,0),(.006,-.004,-.022),(0,-.004,-.046)],.0011,w,6),prim('box',V((0,-.004,-.084)),(.058,.0022,.078),w,bevel=.003),SP.text('$9.99',(0,-.0058,-.076),.0215,r,(90,0,0),.0006),SP.text('SALE',(0,-.0058,-.101),.0155,k,(90,0,0),.0006)]
    bpy.context.view_layer.update(); return K.join(L,'tag')
def hat(at=(0,0,0)):
    """his fedora, tag and all"""
    import props as K
    f=S.fedora(at); t=tag(); t.matrix_world=Matrix.Translation(V(at)+V((-.150,-.135,-.012)))@Matrix.Rotation(-.5,4,'Z'); bpy.context.view_layer.update(); return K.join([f,t],'melhat')
def melikoi():
    S.BLUE[0]=True
    try: h=S.shrimp(hat=False)
    finally: S.BLUE[0]=False
    h.weld('fedora',hat(h.crown),'Head'); return h
def glow(m,k,col=(1.,.20,.008)): p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=k
def emit(name,col,k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); return m
def eyes(a,t): return [a.point('Head',a.p.eye+V((s*.069,-.026,0)),t) for s in(-1,1)]
def lerp(k,t): return float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def hot():
    m=bpy.data.materials.get('BeamNoodle')
    if m: return m
    m=mat('BeamNoodle',(.92,.50,.12),.35,Coat_Weight=.4); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(1.,.22,.012,1); p.inputs['Emission Strength'].default_value=.55; return m
class Skin:
    """moving noodles: fn(t) gives an (n,k,3) array, or None when there is nothing to see"""
    def __init__(s,shape,rad,m,sides=6,sauce=-.1):
        s.g=object.__new__(spag.Spag); s.g.sides=sides; s.g.rad=rad; P=np.random.default_rng(0).random((*shape,3)); v,F=s.g.skin(P); me=bpy.data.meshes.new('runner_skin'); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(m); a=me.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(v),sauce,np.float32)); s.o=link(bpy.data.objects.new('runner_skin',me))
    def put(s,P):
        s.o.hide_render=P is None
        if P is not None: s.o.data.vertices.foreach_set('co',s.g.skin(np.asarray(P,float))[0].astype(np.float32).ravel()); s.o.data.update()
class Beams:
    """two eye beams: a white-hot core each, with glowing noodles twisting round it. path(t) -> two lists of points. grow: seconds from first light to arrival, tail: seconds to fade out at t1"""
    K=150
    def __init__(s,path,t0,t1,speed=16.,light=60):
        s.path,s.t0,s.t1,s.speed=path,t0,t1,speed; s.core=Skin((2,s.K),.0050,emit('BeamCore',(1.,.40,.05),4.)); s.nood=Skin((6,s.K),.0075,hot()); L=bpy.data.lights.new('Beam','POINT'); L.color=(1.,.52,.16); L.shadow_soft_size=.08; s.l=link(bpy.data.objects.new('Beam',L)); s.watts=light; L=bpy.data.lights.new('BeamE','POINT'); L.color=(1.,.52,.16); L.shadow_soft_size=.05; s.e=link(bpy.data.objects.new('BeamE',L))
    def tick(s,t):
        if not s.t0<=t<s.t1: s.core.put(None); s.nood.put(None); s.l.data.energy=0; s.e.data.energy=0; return
        C=[];W=[]
        for i,pts in enumerate(s.path(t)):
            P=np.array([tuple(p) for p in pts]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=min(d[-1],max(.02,(t-s.t0)*s.speed if not isinstance(s.speed,list) else lerp(s.speed,t))); u=np.linspace(0,L,s.K); c=np.stack([np.interp(u,d,P[:,j]) for j in range(3)],1); tg=np.gradient(c,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True)+1e-9; a=np.cross(tg,[0,0,1.]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(tg,a); C.append(c); env=np.clip(u/.10,0,1)*(1+.25*np.sin(u*9-t*22))
            for q in range(3): th=u*26-t*30+q*2*pi/3+i; W.append(c+(a*np.cos(th)[:,None]+b*np.sin(th)[:,None])*(.026*env)[:,None])
        s.core.put(C); s.nood.put(W); fl=.85+.15*math.sin(t*61)*math.sin(t*37); m=(V(C[0][-1])+V(C[1][-1]))/2; s.l.location=m-(m-V(C[0][0])).normalized()*.10; s.l.data.energy=s.watts*fl; s.e.location=(V(C[0][2])+V(C[1][2]))/2+(V(C[0][8])-V(C[0][0])).normalized()*.06; s.e.data.energy=s.watts*.16*fl
class Ball:
    """noodles winding themselves into a ball in mid-air. R(t) the radius, until t1 when it lets go"""
    def __init__(s,c,R,t0,t1,n=300,k=44,seed=2):
        g=np.random.default_rng(seed); s.c,s.R,s.t0,s.t1=np.array(c,float),R,t0,t1; a=g.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(a,g.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1,keepdims=True); c_=np.cross(a,b); th=np.linspace(0,1,k)[None]*g.uniform(1.6,4.4,(n,1))+g.uniform(0,6.28,(n,1)); h=g.uniform(-.55,.55,(n,1,1)); r=g.uniform(.86,1.03,(n,1,1))+.03*np.sin(th*7)[...,None]; s.U=((a[:,None]*h+(b[:,None]*np.cos(th)[...,None]+c_[:,None]*np.sin(th)[...,None])*np.sqrt(1-h*h)))*r; s.sk=Skin((n,k),.0060,spag.pasta(),6,.10)
        s.core=link(bpy.data.objects.new('runner_ballcore',spag.FD.blob(3,1.,spag.SAUCE(),squash=1.,sub=4,amp=.06))); s.tails=Skin((26,18),.0058,spag.pasta(),6,.0); s.tu=g.normal(size=(26,3)); s.tu[:,2]=-abs(s.tu[:,2]); s.tu/=np.linalg.norm(s.tu,axis=1,keepdims=True); s.tl=g.uniform(.2,.9,26)
    def at(s,t):
        R=max(.02,s.R(t)); w=t*2.4; M=np.array(Matrix.Rotation(w,3,'X')@Matrix.Rotation(w*.7,3,'Z')); wob=1+.05*np.sin(t*23)*np.array([1,-1,.6]); return (s.U@M.T)*R*wob+s.c+np.array([.006*math.sin(t*51),0,.006*math.sin(t*43)]),R
    def tick(s,t):
        if not s.t0<=t<s.t1: s.sk.put(None); s.tails.put(None); s.core.hide_render=True; return
        P,R=s.at(t); s.sk.put(P); s.core.hide_render=False; s.core.location=s.c; s.core.scale=(R*.87,)*3; j=np.linspace(0,1,18)[None,:,None]; T=s.c+s.tu[:,None]*R*.95+np.array([0,0,-1.])*(j*(s.tl*R*1.3)[:,None,None])+.02*np.sin(j*8+t*9+s.tl[:,None,None]*30)*np.array([1,1,0.]); s.tails.put(T)
    def points(s,t): return s.at(t)[0].reshape(-1,3)
def shades():
    """sunglasses in head space, origin at the collar like his head"""
    import props as K
    g=mat('ShadeLens',(.004,.004,.006),.03,Coat_Weight=1.); f=mat('ShadeFrame',(.010,.009,.009),.16,Coat_Weight=.8); L=[]
    for s in(-1,1):
        d=V((s*.45,-.88,.06)).normalized(); c=V((s*.069,-.133,.261))+d*.036; R=d.to_track_quat('-Y','Z').to_matrix().to_4x4(); n=40; P=[]
        for rr,y in((0,-.006),(.55,-.005),(.96,0),(1.,.004)):
            for j in range(n): a=2*pi*j/n; x=.043*math.copysign(abs(math.cos(a))**.72,math.cos(a)); z=.034*math.copysign(abs(math.sin(a))**.72,math.sin(a))*(1+.10*(math.sin(a)>0)); P.append((x*rr,y,z*rr))
        o=N.mesh('lens',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)],g); o.matrix_world=Matrix.Translation(c)@R; L.append(o)
        rim=base.tube([tuple(Matrix.Translation(c)@R@V((.044*math.copysign(abs(math.cos(a))**.72,math.cos(a)),.003,.035*math.copysign(abs(math.sin(a))**.72,math.sin(a))*(1+.10*(math.sin(a)>0))))) for a in np.linspace(0,2*pi,41)],.0046,f,8); L.append(rim); L.append(base.tube([tuple(c+V((s*.036,.012,.012))),(s*.118,-.05,.268),(s*.112,.045,.262),(s*.100,.075,.235)],.0036,f,8))
    L.append(base.tube([(-.036,-.176,.272),(-.018,-.184,.300),(0,-.186,.332),(.018,-.184,.300),(.036,-.176,.272)],.0044,f,8)); bpy.context.view_layer.update(); return K.join(L,'shades')
def headm(a,t):
    O=a.p.eo; o=a.point('Head',O,t); x=a.point('Head',O+V((1,0,0)),t)-o; y=a.point('Head',O+V((0,1,0)),t)-o; z=a.point('Head',O+V((0,0,1)),t)-o; M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
def shade_off(t,g):
    """how far the sunglasses still are from his face, in head space"""
    from motion import smooth
    u=smooth((t-g['t0'])/g.get('dur',.55)); return V((.07,-.20,-.50)).lerp(V((0,-.055*math.sin(pi*u),0)),u),u
def shade_hand(g):
    from motion import smooth
    def go(t,a):
        M=headm(a,t); R=M.to_3x3(); o,u=shade_off(t,g); w=smooth((t-g['t0']+.45)/.4)*(1-smooth((t-g['t0']-g.get('dur',.55)-.10)/.45)); return {'Left':dict(at=M@(V((.128,-.115,.180))+o),dir=R@V((-.12,-.55,.85)),palm=R@V((-1,.1,0)),pole=R@V((.8,.1,-1)),grip=42,w=w)}
    return go
def card():
    """his business card. Lies in XZ, faces -Y"""
    import props as K
    w=mat('CardStock',(.90,.88,.82),.55); b=mat('CardBlue',(.02,.12,.50),.45); k=mat('CardInk',(.03,.03,.04),.5); L=[prim('box',V((0,0,0)),(.092,.0012,.054),w,bevel=.0015),SP.text('MELIKOI',(0,-.0008,.0115),.0165,b,(90,0,0),.0002),SP.text('I DID IT',(0,-.0008,-.0045),.0095,k,(90,0,0),.0002,'Bold'),SP.text('14 Brine Street, 2nd floor',(0,-.0008,-.0175),.0058,k,(90,0,0),.0002,'Medium')]
    bpy.context.view_layer.update(); return K.join(L,'card')
def picture(f,at,w,h,face='-Y',crop=(0,0,1,1),tilt=0.):
    """a framed photograph. crop: x0,y0,x1,y1 of the picture, y up"""
    fr=mat('PicFrame',(.55,.36,.12),.3,.8) if w>.5 else mat('PicFrameB',(.05,.03,.02),.35); m=bpy.data.materials.new('Pic'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/gen/'+f+'.png',check_existing=True); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.35; t.links.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.55
    me=bpy.data.meshes.new('pic'); me.from_pydata([(-w/2,-.022,-h/2),(w/2,-.022,-h/2),(w/2,-.022,h/2),(-w/2,-.022,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); x0,y0,x1,y1=crop
    for l,c in enumerate(((x0,y0),(x1,y0),(x1,y1),(x0,y1))): uv.data[l].uv=c
    me.materials.append(m); b=.030 if w>.5 else .018; e=base.empty('picture',at,{'-Y':0,'+X':90,'-X':-90}[face]); e.rotation_euler=(0,tilt,math.radians({'-Y':0,'+X':90,'-X':-90}[face])); o=link(bpy.data.objects.new('pic',me)); o.parent=e
    base.boxes([((-w/2-b,-.035,-h/2-b),(w/2+b,0,-h/2),0),((-w/2-b,-.035,h/2),(w/2+b,0,h/2+b),0),((-w/2-b,-.035,-h/2),(-w/2,0,h/2),0),((w/2,-.035,-h/2),(w/2+b,0,h/2),0)],[fr],'frame',.004,e)
WALLB=[('p12',(.0,2.02),1.02,1.02,(.27,.0,.83,1.)),('p2',(-.98,2.28),.52,.52,(.25,0,.81,1)),('p21',(-.98,1.62),.52,.52,(.2,0,.76,1)),('p5',(-1.62,2.05),.46,.60,(.10,0,.53,1)),('p24',(.98,2.28),.52,.52,(.30,0,.86,1)),('p7',(.98,1.62),.52,.52,(.22,0,.78,1)),('p14',(1.62,2.05),.46,.60,(.38,0,.81,1)),('p29',(-2.15,2.32),.38,.38,(.1,0,.66,1)),('p30',(-2.15,1.72),.38,.38,(.2,0,.76,1)),('p31',(2.15,2.32),.38,.38,(.25,0,.81,1)),('p9',(2.15,1.70),.38,.48,(.22,.1,.62,1)),('p1',(-1.62,1.38),.40,.30,(.3,.1,.9,.9)),('p28',(1.62,1.38),.40,.30,(.0,.1,.7,1))]
def lair(door=None,open_=True):
    N.SIGN[0]=(('MELIKOI',1.60,.115),('ALSO A DETECTIVE',1.43,.058))
    try: d=N.office(False,open_,door=door or 0.,bright=1.)
    finally: N.SIGN[0]=None
    import gear as G
    for i,(f,(x,z),w,h,c) in enumerate(WALLB): picture(f,(x,N.Y1-.004,z),w,h,'-Y',c,(0,.03,-.04,.02,-.03)[i%5] if i else 0)
    for i,(f,y,z,w) in enumerate((('p24',2.25,1.9,.46),('p12',-1.0,2.0,.5),('p2',-1.0,1.36,.46),('p5',-1.72,1.95,.46),('p30',-1.72,1.35,.42))): picture(f,(N.X0+.004,y,z),w,w,'+X',(.22,0,.78,1),(.02,-.03)[i%2])
    for i,(f,x,z,w) in enumerate((('p7',-.35,1.95,.5),('p14',-1.05,1.95,.5),('p21',-1.75,1.9,.46),('p2',-.35,1.30,.42),('p9',-1.05,1.32,.42),('p31',2.05,1.8,.5))):   # by the door, seen from the desk
        picture(f,(x,N.Y0+.004,z),w,w,'-Y',(.22,0,.78,1)); e=bpy.data.objects[-1] if 0 else None
    for o in list(bpy.data.objects):
        if o.name.startswith('picture') and abs(o.location.y-N.Y0)<.02: o.rotation_euler[2]=pi
    G.area((0,.9,2.8),(0,2.7,1.8),1.2,26,(1,.86,.66)); G.area((-2.2,-1.6,2.6),(.3,-1.2,1.4),.8,26,(.40,.62,1.)); return d
