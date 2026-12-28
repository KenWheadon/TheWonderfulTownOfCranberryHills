"""Ghost Toasters: nice shoes, toaster packs, whisk wands, beams, ghosts, toast, and the crew's trailer."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, noise
from base import mat, link, tube, lathe, mesh, empty, boxes, box, HERE
from people import prim
import people as PE, cast as K, folk as FK, sushi as SU, street as ST, bike as BK
from motion import curve, smooth
V=Vector; GEN=HERE+'/gen/'
RED=(.42,.006,.012); COG=(.36,.10,.02); GRN=(.01,.22,.09); BLU=(.02,.06,.42)
def nice(col):
    """polished leather, white socks"""
    def make(s,name,meta):
        m=s.surface(name,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tx=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(tx,bw.inputs[0])
        r=N.new('ShaderNodeValToRGB'); L.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*(c*.45 for c in col),1); e[1].position=.05; e[1].color=(*col,1); a=e.new(.16); a.color=(*col,1); b=e.new(.24); b.color=(.86,.85,.82,1)
        L.new(r.outputs[0],p.inputs['Base Color']); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.16; q.inputs[2].default_value=.24; q.inputs[3].default_value=.13; q.inputs[4].default_value=.9; L.new(bw.outputs[0],q.inputs[0])
        for l in list(p.inputs['Roughness'].links): L.remove(l)
        L.new(q.outputs[0],p.inputs['Roughness']); c=N.new('ShaderNodeMapRange'); c.inputs[1].default_value=.16; c.inputs[2].default_value=.24; c.inputs[3].default_value=1.; c.inputs[4].default_value=0.; L.new(bw.outputs[0],c.inputs[0]); L.new(c.outputs[0],p.inputs['Coat Weight']); p.inputs['Coat Roughness'].default_value=.05; return m
    return make
SH='shoes_shoes04'
def pig(light=False): return FK.pig([('outfit_male_worksuit01',FK.overalls,None),(SH,nice(RED),None)],light)
def pig_legs():
    F,T=FK.Folk,FK.trotter; FK.Folk=lambda c:F(dict(c,dress=[(SH,nice(RED),None)])); FK.trotter=lambda *a:None
    try: return FK.pig_legs()
    finally: FK.Folk,FK.trotter=F,T
def chef():
    asian=os.path.join(HERE,'mpfb/targets/expression/units/asian'); EX={k:{a:b for a,b in v.items() if os.path.exists(f'{asian}/{a}.target.gz')} for k,v in {**K.EXPR,'talk':{'mouth-open':.45,'mouth-part-later':.2}}.items()}; f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; cfg['dress'][2]=(SH,nice(COG),None); f(s,cfg)
    PE.Person.__init__=init
    try: return PE.chef()
    finally: PE.Person.__init__=f
def clown():
    h=K.clown(True)
    for n,o in h.parts.items():
        if n.startswith('shoe'):
            for m in o.data.materials: p=m.node_tree.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.12; p.inputs['Coat Weight'].default_value=1.; p.inputs['Coat Roughness'].default_value=.04
    return h
def one_shoe(col=GRN):
    """a single left shoe, heel at the origin, toe along -Y, sole on z=0 (cached geometry)"""
    f=GEN+'shoe.npz'
    if not os.path.exists(f):
        h=FK.Folk(dict({k:v for k,v in FK.PIG.items() if k not in('eyes','eyelashes','teeth','tongue')},dress=[(SH,None,None)])); me=h.parts[SH].data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); zt=v[:,2].min()+.115; ok=(v[:,0]>0)&(v[:,2]<zt+.012); mp=np.cumsum(ok)-1; F=[[int(mp[i]) for i in p.vertices] for p in me.polygons if all(ok[i] for i in p.vertices)]; q=v[ok]; q-=[q[:,0].mean(),q[:,1].max()-.05,q[:,2].min()]
        for ob in list(h.parts.values())+[h.rig]: bpy.data.objects.remove(ob)
        np.savez(f,v=q,f=np.array([(x+[x[-1]])[:4] for x in F]))
    d=np.load(f); F=[tuple(dict.fromkeys(map(int,x))) for x in d['f']]; m=mat('TailShoe',col,.13,Coat_Weight=1.); o=mesh('tailshoe',d['v'],F,m); sock=mat('Sock',(.86,.85,.82),.9); o.data.materials.append(sock)
    for p in o.data.polygons: p.material_index=int(p.center.z>.088)
    s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; o.rotation_mode='QUATERNION'; return o
# ---------------------------------------------------------------- logo: a ghost popping out of a toaster
def logo_png():
    p=GEN+'logo.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw
    S=1024; im=Image.new('RGB',(S,S),(24,20,40)); d=ImageDraw.Draw(im); d.ellipse((20,20,S-20,S-20),fill=(250,196,40)); d.ellipse((60,60,S-60,S-60),fill=(38,30,66))
    g=(235,248,255); d.ellipse((330,130,694,494),fill=g); d.rectangle((330,310,694,640),fill=g); d.ellipse((250,420,370,500),fill=g); d.ellipse((654,420,774,500),fill=g)
    d.ellipse((420,240,485,340),fill=(20,16,34)); d.ellipse((539,240,604,340),fill=(20,16,34)); d.ellipse((460,380,564,470),fill=(20,16,34))
    d.rounded_rectangle((210,570,814,850),80,fill=(214,44,34)); d.rounded_rectangle((280,556,744,600),20,fill=(60,14,14)); d.rectangle((330,540,694,578),fill=g); d.rounded_rectangle((814,640,870,690),14,fill=(250,196,40)); d.rounded_rectangle((250,620,774,650),14,fill=(240,96,74))
    for x in(270,680): d.rectangle((x,846,x+74,884),fill=(60,14,14))
    im.save(p); return p
def imgmat(name,path,rough=.45,emit=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(1,1,1),rough); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path,check_existing=True); p=t.nodes['Principled BSDF']; t.links.new(i.outputs[0],p.inputs['Base Color'])
    if emit: t.links.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit; m.cycles.emission_sampling='NONE'
    return m
def disc(r,m,n=40,name='disc'):
    """picture disc in the XZ plane, facing -Y"""
    o=mesh(name,[(r*math.cos(6.28318*k/n),0,r*math.sin(6.28318*k/n)) for k in range(n)],[tuple(range(n))],m,False); u=o.data.uv_layers.new()
    for l in u.data: pass
    for lp,l in zip(o.data.loops,u.data): v=o.data.vertices[lp.vertex_index].co; l.uv=(.5+v.x/r*.5,.5+v.z/r*.5)
    return o
def glow(name,col,e): 
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,.5,emit=e); m.cycles.emission_sampling='NONE'; return m
# ---------------------------------------------------------------- pack and wand
BEAM=dict(s=(1.,.16,.34),c=(1.,.42,.02),m=(.10,1.,.22))
def pack(h,who):
    """a chrome toaster worn on the back, with a coil, two slices and a badge"""
    b=h.rig.data.bones['Spine2'].head_local; y=b.y+dict(s=.225,c=.225,m=.20)[who]; z=b.z+.02; ch=mat('PackChrome',(.78,.78,.80),.16,1.); dk=mat('PackDark',(.03,.03,.035),.5); ye=mat('PackYellow',(.90,.55,.02),.4); g=glow('Coil'+who,BEAM[who],7)
    L=[prim('box',V((0,y,z)),(.33,.15,.34),ch,bevel=.05),prim('box',V((0,y,z-.19)),(.35,.17,.06),dk,bevel=.012),prim('box',V((0,y-.09,z)),(.27,.05,.36),dk,bevel=.01)]
    for s in(-1,1): L+=[prim('box',V((0,y+s*.034,z+.165)),(.25,.020,.018),g,bevel=0),prim('box',V((s*.03,y+s*.034,z+.205)),(.19,.016,.12),mat('Toast',(.55,.28,.09),.85),bevel=.006),prim('cyl',V((s*.185,y,z+.02)),(.045,.045,.28),ye,bevel=.006),prim('cyl',V((s*.185,y,z+.18)),(.03,.03,.05),g,bevel=0)]
    for sx in(-1,1):   # straps over the shoulders, close to the chest
        L.append(tube([(sx*.105,y-.05,z+.12),(sx*.115,b.y+.05,z+.215),(sx*.115,b.y-.05,z+.21),(sx*.12,b.y-.11,z+.12)],.013,dk,8,'strap'))
    o=SU.join(L,'pack'); K.Actor.weld(h,'pack',o,'Spine2'); d=disc(.105,imgmat('Logo',logo_png())); d.data.transform(Matrix.Translation((0,y+.078,z+.0))@Matrix.Rotation(math.pi,4,'Z')); K.Actor.weld(h,'badge',d,'Spine2'); return V((-.12,y,z-.19))
def wand(who):
    """barrel along -Y, pistol grip at the origin, a glowing whisk at the end"""
    ch=mat('PackChrome2',(.75,.75,.78),.2,1.); dk=mat('PackDark2',(.03,.03,.035),.5); ye=mat('PackYellow2',(.90,.55,.02),.4); g=glow('Wire'+who,BEAM[who],3.)
    L=[prim('cyl',V((0,.0,-.0)),(.034,.044,.13),dk,bevel=.006),prim('cyl',V((0,-.13,.075)),(.075,.075,.40),ye,(math.pi/2,0,0),.012),prim('cyl',V((0,-.36,.075)),(.045,.045,.12),ch,(math.pi/2,0,0),.004),prim('box',V((0,-.05,.125)),(.03,.12,.03),dk,bevel=.006),prim('cyl',V((0,-.22,.02)),(.03,.03,.10),dk,bevel=.004)]
    for k in range(4):
        a=math.pi*k/4; P=[(.058*math.sin(math.pi*u)**.8*math.cos(a)*(1 if s>0 else -1),-.41-.19*w,.075+.058*math.sin(math.pi*u)**.8*math.sin(a)*(1 if s>0 else -1)) for s in(1,-1) for u,w in ([(q/10,q/10) for q in range(11)] if s>0 else [(q/10,q/10) for q in range(9,-1,-1)])]; L.append(tube(P,.0035,g,6,'wire'))
    o=SU.join(L,'wand'); o.rotation_mode='QUATERNION'; return o
TIP=V((0,-.62,.075)); REAR=V((0,.08,.06))
def aimed(p,d,up=(0,0,1)):
    """matrix with -Y along d"""
    y=-V(d).normalized(); x=y.cross(V(up)).normalized(); z=x.cross(y); m=Matrix((x,y,z)).transposed().to_4x4(); m.translation=p; return m
def wand_hands(W):
    """two hands on a wand whose matrix is W"""
    R=W.to_3x3(); f=-R.col[1]; r=R.col[0]; u=R.col[2]; o=W.translation; l=W@V((0,-.15,.03))
    # the wearer's right is -x when the wand points away from them: find which side is which from f and u
    right=f.cross(u); d=(f*.9+u*.1).normalized(); n=-right; n=(n-d*n.dot(d)).normalized(); dl=(f*.55+right*.75).normalized(); nl=(u-dl*u.dot(dl)).normalized()
    return {'Right':dict(at=o-d*.083-n*.034,dir=d,palm=n,grip=66,pole=right*.7-u*.8+f*-.2),'Left':dict(at=l-dl*.085-nl*.045,dir=dl,palm=nl,grip=48,pole=-right*.7-u*.8)}
def bez(a,b,c,d,n=18): return np.array([tuple(a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3) for t in (i/(n-1) for i in range(n))])
def ring_verts(P,r,n=8):
    P=np.asarray(P,float); r=np.broadcast_to(np.asarray(r,float),(len(P),)); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; ref=np.array([.13,.21,.97]); ref/=np.linalg.norm(ref); a=np.cross(t,ref); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(t,a); k=np.arange(n)*2*math.pi/n
    return (P[:,None]+r[:,None,None]*(a[:,None]*np.cos(k)[None,:,None]+b[:,None]*np.sin(k)[None,:,None])).reshape(-1,3)
def live_tube(fn,fr,fps,m,n=8,name='live'):
    """a tube whose centre line and radius are recomputed every frame: fn(t)->(points, radius)"""
    P,r=fn((fr[0]-1)/fps); v=ring_verts(P,r,n); k=len(P); o=mesh(name,v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],m); ST.baked(o,fr,lambda f:ring_verts(*fn((f-1)/fps),n)); return o
def hose(a,b,fr,fps):
    def fn(t): p,q=a(t),b(t); return bez(p,p+V((0,0,-.28)),q+V((0,0,-.30)),q),.014
    return live_tube(fn,fr,fps,mat('Hose',(.02,.02,.022),.45),8,'hose')
def beam(a,b,on,who,fr,fps,seed=0,r=1.):
    """a wobbling stream with two sparks coiling round it; on(t) 0..1 is how far it reaches"""
    c=BEAM[who]; core=glow('Core'+who,tuple(.10+.90*x for x in c),4.5); arc=glow('Arc'+who,c,3.5); n=56; u=np.linspace(0,1,n)
    def line(t,k):
        p,q=np.array(a(t)),np.array(b(t)); e=on(t); q=p+(q-p)*max(e,.001); d=q-p; L=np.linalg.norm(d)+1e-6; d/=L; s=np.cross(d,[0,0,1.]); s/=np.linalg.norm(s)+1e-9; w=np.cross(s,d); env=np.sin(np.pi*np.clip(u*1.05,0,1))**.6; T=t*24+seed*9
        if k==0: x=.035*np.sin(u*L*5-T*.9)*env+.018*np.sin(u*L*13+T*1.7)*env; y=.035*np.sin(u*L*4.3-T*.8+2)*env+.018*np.sin(u*L*11+T*1.3)*env; rr=(.016+.004*np.sin(T*2.3))*r
        else: ph=k*3.14+u*L*7-T*1.1; amp=(.05+.03*np.sin(u*L*3+T*.7+k))*env; jit=.02*np.sin(u*n*2.1+T*3.1*k)*env; x=amp*np.cos(ph)+jit; y=amp*np.sin(ph)-jit; rr=.0055*r
        return p+d*(u*L)[:,None]+s*x[:,None]+w*y[:,None],np.full(n,rr if e>.02 else 1e-5)
    for k in range(3): o=live_tube(lambda t,k=k:line(t,k),fr,fps,core if k==0 else arc,6,'beam'); o.visible_shadow=False
    l=bpy.data.lights.new('Hit','POINT'); l.color=c; l.shadow_soft_size=.15; o=link(bpy.data.objects.new('Hit',l))
    for f in fr:
        t=(f-1)/fps; p,q=V(a(t)),V(b(t)); e=on(t); o.location=p.lerp(q,.93); l.energy=36*max(0,e-.7)/.3*(.75+.25*math.sin(t*61+seed)); o.keyframe_insert('location',frame=f); l.keyframe_insert('energy',frame=f)
# ---------------------------------------------------------------- ghosts
def ghost_mat(col=(.25,.85,1.),e=1.6):
    m=bpy.data.materials.new('Ghost'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.45; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.22; r.inputs[4].default_value=.98; L.new(lw.outputs['Facing'],r.inputs[0]); x=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(em.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'; return m
class Ghost:
    """path(t)->head centre, look(t)->unit facing direction, size(t); the body trails along where the head has been"""
    NU,NA=26,28
    def __init__(s,path,size,face,fr,fps,tail=(0,0,-1),lag=.42,col=(.25,.85,1.),mouth=lambda t:.5,light=22,arms=True):
        s.path,s.size,s.face,s.tail,s.lag=path,size,face,V(tail),lag; na=s.NA; F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(s.NU-1) for j in range(na)]; m=ghost_mat(col); vis=[f for f in fr if size((f-1)/fps)>.01]; o=mesh('ghost',s.body((fr[0]-1)/fps),F,m); ST.baked(o,fr,lambda f:s.body((f-1)/fps)); o.visible_shadow=False; dark=mat('GhostDark',(.004,.010,.02),.6); s.obs=[o]
        parts=[(K.sphere((sx*.155,-.0,.06),.075,dark,'ge',scale=(.75,.45,1.15)),0) for sx in(-1,1)]+[(K.sphere((0,0,0),.085,dark,'gm',scale=(1,.45,1.)),1)]
        l=bpy.data.lights.new('GhostL','POINT'); l.color=col; l.shadow_soft_size=.3; lo=link(bpy.data.objects.new('GhostL',l)); q=[]
        for me,k in parts: x=link(bpy.data.objects.new('gf',me)); x.rotation_mode='QUATERNION'; x.visible_shadow=False; q.append((x,k))
        for f in fr:
            t=(f-1)/fps; z=max(size(t),1e-4); c=V(path(t)); M=aimed(c,face(t))
            for x,k in q:
                y=-.40
                P=M@Matrix.Scale(z,4)@Matrix.Translation((0,y,0 if k==0 else -.15)); x.location=P.translation; x.rotation_quaternion=M.to_quaternion(); mo=mouth(t); x.scale=(z,)*3 if k==0 else (z*(1.1-.2*mo),z,z*(.25+1.3*mo))
                for p in('location','rotation_quaternion','scale'): x.keyframe_insert(p,frame=f)
            lo.location=c+V(face(t))*.6*z; lo.keyframe_insert('location',frame=f); l.energy=light*z if size(t)>.01 else 0; l.keyframe_insert('energy',frame=f)
    def body(s,t):
        out=[]; z=max(s.size(t),1e-4); f=V(s.face(t)).normalized(); rgt=f.cross(V((0,0,1))).normalized()
        for i in range(s.NU):
            u=i/(s.NU-1); c0=V(s.path(t)); dv=V(s.path(t-s.lag*u**1.2))-c0; mx=.95*u*z; c=c0+dv*(mx/(dv.length+mx+1e-6) if dv.length>1e-6 else 0); vis=1.; c=c+s.tail*(1.25*u-.42*(1-min(1,u/.30))**1.0)*z
            if u<.30: r=.42*math.sqrt(max(0,1-(1-u/.30)**2))
            else: w=(u-.30)/.70; r=.42*(1-.62*w**1.3)
            c=c+rgt*(.10*u*math.sin(t*5-u*5)*z); ax=(-s.tail).normalized(); e1=rgt; e2=ax.cross(e1).normalized()
            for j in range(s.NA):
                a=6.28318*j/s.NA; k=1+(.13*max(0,u-.45)/.55)*math.sin(a*7+t*6); out.append(c+(e1*math.cos(a)+e2*math.sin(a))*(r*k*z)+s.tail*(.10*max(0,u-.8)/.2*math.sin(a*7+t*6)*z))
        return out
# ---------------------------------------------------------------- toast
def toast_mesh():
    me=bpy.data.meshes.get('toast')
    if me: return me
    out=[]; n=40
    for k in range(n):
        a=6.28318*k/n; x,z=math.cos(a),math.sin(a); s=lambda q:abs(q)**.45*(1 if q>0 else -1); out.append((.055*s(x)*(1.10 if z>.45 else 1),.058*s(z)))
    Y=.0075; V_=[(x*k,y,z*k) for y,k in((-Y,.90),(-Y*.7,1.),(Y*.7,1.),(Y,.90)) for x,z in out]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]+[tuple(range(n))[::-1],tuple(3*n+j for j in range(n))]
    cr=mat('Crumb',(.62,.36,.13),.9); t=cr.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=60; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.20,.075,.02,1); r.color_ramp.elements[1].color=(.72,.45,.18,1); c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],nz.inputs[0]); t.links.new(nz.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    me=bpy.data.meshes.new('toast'); me.from_pydata(V_,[],F); me.materials.append(mat('Crust',(.17,.06,.015),.8)); me.materials.append(cr)
    for p in me.polygons: p.material_index=int(len(p.vertices)>4)
    return me
def toast(): o=link(bpy.data.objects.new('toast',toast_mesh())); o.rotation_mode='QUATERNION'; return o
# ---------------------------------------------------------------- what the bike carries
def bike_gear(bk,fr,fps,power=lambda t:0.):
    """siren in the basket, generator behind the rear saddle"""
    r=bk.root; ch=mat('GenChrome',(.75,.75,.78),.2,1.); ye=mat('GenYellow',(.90,.55,.02),.35,Coat_Weight=.6); dk=mat('GenDark',(.03,.03,.035),.5)
    boxes([((-.14,.80,.745),(.14,1.12,.765))],dk,'rack',.004,r); boxes([((-.13,.82,.77),(.13,1.10,.99))],ye,'gen',.03,r); o=lathe([(.0,0),(.07,0),(.07,.05),(.03,.06),(.03,.09),(.0,.09)],ch,24,'cap',r); o.location=(0,.96,.985)
    m=mat('GenCoil',(.35,.9,1.),.4,emit=1.); m.cycles.emission_sampling='NONE'; e=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for k in range(4): q=tube([(.145*math.cos(a),.96+.155*math.sin(a),.80+.05*k) for a in np.linspace(0,6.283,33)],.008,m,8,'coil',r)
    for sx in(-1,1): d=disc(.085,imgmat('Logo',logo_png())); d.parent=r; d.location=(sx*.150,.96,.885); d.rotation_euler=(0,0,sx*math.pi/2)
    o=lathe([(.0,0),(.05,0),(.05,.02),(.0,.02)],ch,24,'sirenbase',r); o.location=(0,-.95,1.06); red=mat('Siren',(1.,.02,.02),.2,emit=1.); red.cycles.emission_sampling='NONE'; s=lathe([(.042,0),(.044,.05),(.03,.085),(.0,.095)],red,24,'siren',r); s.location=(0,-.95,1.08); es=red.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; l=bpy.data.lights.new('SirenL','SPOT'); l.color=(1,.05,.03); l.spot_size=1.5; l.shadow_soft_size=.05; lo=link(bpy.data.objects.new('SirenL',l)); lo.parent=r; lo.location=(0,-.95,1.14)
    for f in fr:
        t=(f-1)/fps; e.default_value=.4+11*power(t); e.keyframe_insert('default_value',frame=f); es.default_value=2+7*max(0,math.sin(t*12)); es.keyframe_insert('default_value',frame=f); lo.rotation_euler=(math.radians(82),0,t*12); lo.keyframe_insert('rotation_euler',frame=f); l.energy=150
def trailer():
    """a two-wheeled wooden cart; front towards -Y, floor at z=.42, the hitch at y=-1.05"""
    from setpieces import text
    e=empty('trailer'); e.rotation_mode='QUATERNION'; w=mat('CartRed',(.42,.015,.02),.35,Coat_Weight=.5); wd=mat('CartWood',(.30,.15,.06),.6); ch=mat('CartChrome',(.7,.7,.72),.25,1.); ty=mat('CartTyre',(.02,.02,.02),.7); go=mat('CartGold',(1.,.70,.10),.35,emit=.7); go.cycles.emission_sampling='NONE'
    boxes([((-.44,-.62,.38),(.44,.72,.42),1),((-.46,-.64,.40),(-.42,.74,.80),0),((.42,-.64,.40),(.46,.74,.80),0),((-.46,-.64,.40),(.46,-.60,.80),0),((-.46,.70,.40),(.46,.74,.62),0)],[w,wd],'cart',.008,e)
    tube([(0,-1.12,.62),(0,-.95,.50),(0,-.6,.37)],.02,ch,10,'bar',e); W=[]
    for sx in(-1,1):
        q=empty('cw',(sx*.52,.08,.30)); q.parent=e; W.append(q); tube([(.028*0,.27*math.cos(a),.27*math.sin(a)) for a in np.linspace(0,6.283,41)],.028,ty,10,'tyre',q); tube([(0,.235*math.cos(a),.235*math.sin(a)) for a in np.linspace(0,6.283,41)],.012,ch,8,'rim',q)
        for k in range(6): a=1.047*k; tube([(0,0,0),(0,.235*math.cos(a),.235*math.sin(a))],.007,ch,6,'sp',q)
    for sx in(-1,1):
        t=text('GHOST TOASTERS',(sx*.464,.05,.655),.128,go,rot=(90,0,90*sx)); t.parent=e
        d=disc(.12,imgmat('Logo',logo_png())); d.parent=e; d.location=(sx*.53,.62,.62); d.rotation_euler=(0,0,sx*math.pi/2)
    return e,W
