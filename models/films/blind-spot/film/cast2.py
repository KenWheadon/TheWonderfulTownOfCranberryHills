"""Final Form: Sewer Man, Clerk, gnomes, Notary, anchor. Rebuilt on cast.py's Actor. Works next to `from cast import *`:

    import cast2 as c2              # or: from cast2 import *   (only the classes below)
    s=c2.SewerMan(); ...            # nothing is built before you instantiate

Every person is an Actor: put(x,y,yaw,z=,lean=,twist=,look=(yaw,pitch)), then hand(k,p,...), hold(k,p,...), reach, curl, fold, rot, and at the end
    c.apply(face)                   # face = mix(...)/talkface(line,t,off,seed,...); this also moves hats, tails, cans, props
    c.say('s3_02',t,off,seed=1,browDown=.3)   # the same with lip sync of a line, blinking and extra face values
yaw 0 faces -Y, degrees. k is 'l' or 'r'. Extra for all: gaze(x,y) turns the eyes, look_at(p) turns the head to a world point,
show(False) hides the person with everything he wears.

SEWER MAN   S=SewerMan(length=8.2)
    S.walk(route,at=None,length=8.2,end_yaw=180,arms='counter',top=1.10,t=t)   route = world floor points in walking order, ending where he stands.
        The body lies behind him on the route. Slide him by animating `at` (metres along it). length=40 or length=None (all the way back) for the long one.
        Put (x,y,z) points along the step edges for stairs. R=S.route(points) once and pass R if you call it every frame.
    S.stand(0,7.75,yaw=180,tail=[(0,6.5),(-2,4),...],length=30,arms='counter')     the same with the tail listed from him outwards
    S.walk/stand first, then hand()/hold()/rot(), then apply()/say().  arms: 'side','counter','rage','plead' with u=0..1.  tap=0..1 taps the shoe.
    S.path(points) for a free body in the air. S.tip = world point of the tail end, S.grate, S.shoe are objects. sewer_shoe() = a loose copy of the shoe.

CLERK   C=Clerk()          blouse, lanyard, badge, bob.   Clerk(shower=True) = yellow shower cap and robe (for the bathroom).  Clerk(can=False) = no can at all
    C.put(x,y,yaw,z=floor,lean=,look=)  z is the height the CAN STANDS ON. She is 1.50 m tall in it; at Window One use z=0.2 so the 1.10 m counter ends at her ribs.
    C.counter(1.10) both hands on a counter in front (put her about 0.45-0.6 m behind its near edge). C.sides() = hands on the rim (default after put).
    C.hop([(x,y),...],t,yaw=None)  hops along points, one every 0.458 s, landings at t=0.458*(n+1); returns (hop number, phase). z per point allowed (steps).
    C.put(x,y,yaw,z=step,sit=True,lean=8,look=(..)) = at rest on a step.   C.simmer(t,k) k 0..1 bubbling beans, call every frame.
    C.ribs(True) hides the can and 330 beans for counter shots; ribs(False) brings them back.   bean_can() = just the can; .e.matrix_world places it.

GNOMES  G=Gnomes(40): cheap crowd, shared meshes.  every frame: G.clear(); then G.set(i,x,y,yaw,z=0,pose='run'|'carry'|'chew'|'stand',ph=,sheet=0..1)
    run/carry: ph=metres*7.5; chew: ph=t*9+i; stand: ph=t. sheet = A4 paper in his hands, shrinking while eaten. G.grip(i), G.mouth(i) world points.
    G.stream([route,route],t,gap=.23,ground=f) runs them along paths.  Gnomes are 60-70 cm tall with the hat, running speed about 3.3 m/s.
    g=Gnome(2): one full gnome that can talk: g.put(x,y,yaw,z=); then g.run(ph) / g.carry(ph) / g.chew(t) / g.sit() or hand()/look_at(); then g.say(line,t,off) or apply().

NOTARY  N=Notary(); T=Stamp()
    N.put(...), N.hand/hold..., N.noodle(k,'r',t=t,floor=0.75), then N.apply()/N.say().  k: 0 real fingers; 0.05-0.35 the index goes; 1 all five are spaghetti.
    noodle() stays set until you change it. floor = table height for the strands to pile up on. swing=(x,y,z) pushes them. full=True: whole hand gone, sauce at the wrist.
    N.grab('r',T,(x,y,z)) stamp with its rubber face at that point, his hand round the handle (within about 0.5 m of him).   N.bite(T) holds it in his teeth, N.bite(None) stops.
    For the stamp sliding down the noodles: after apply(), T.put(N.strand('r',u),axis) with u 0..1, then let it fall. Headbutt: N.bite(T); p=N.butt(x,y,yaw,table_z,k) with k 0..1.

ANCHOR  A=Anchor()       African-American man of the Channel 8 desk, dark grey suit, microphone in his right hand
    A.put(x,y,yaw), A.report() lifts the microphone to his mouth, or A.sides(); A.lie(x,y,yaw,z=floor) face down on the floor, propped on his elbows, head up, mic at his mouth; yaw is where the head points
    (0 = towards -Y). A.brush(t) brushes off his suit. A.mic is a Mic: A.mic.put(p,axis) lays it down after A.holds(None); A.holds('r') takes it again.
"""
from cast import *
from mathutils.bvhtree import BVHTree
import os,io,human as _hu
__all__=['SewerMan','sewer_shoe','Clerk','bean_can','Gnome','Gnomes','Notary','Stamp','Anchor','Mic']
# ---------------------------------------------------------------- helpers
_dg=math.degrees
def _tex(name,fn):
    """path of a texture. Written only if it is missing; with NOTEX=1 a missing one is made in memory and nothing is written"""
    p=TX+'c2_'+name
    if p in _hu._img or os.path.exists(p):return p
    im=fn()
    if os.environ.get('NOTEX'):
        a=np.asarray(im.convert('RGBA'),np.float32)[::-1]/255;b=bpy.data.images.new('c2_'+name,a.shape[1],a.shape[0]);b.pixels.foreach_set(a.ravel());b.update();b.pack();_hu._img[p]=b
    else:
        os.makedirs(TX,exist_ok=True);q=f'{p}.{os.getpid()}.png';im.save(q);os.replace(q,p)
    return p
def _hsv(m,sat=1,val=1):
    """saturation and value between a material's texture and its base colour"""
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];l=b.inputs['Base Color'].links[0];o=l.from_socket;h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val
    nt.links.new(o,h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color']);return m
def _smoo(a,b,x):u=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return u*u*(3-2*u)
def _spl(P,ds):
    """Catmull-Rom through P (first three columns are x y z, more may follow), resampled evenly about every ds metres"""
    P=np.asarray(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);t=np.linspace(0,1,16,endpoint=False)[None,:,None];a,b,c,d=[Q[i:len(Q)-3+i][:,None] for i in range(4)]
    o=(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)).reshape(-1,P.shape[1]);o=np.vstack([o,P[-1:]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o[:,:3],axis=0),axis=1))]
    s=np.linspace(0,L[-1],max(4,int(round(L[-1]/ds))+1));return np.stack([np.interp(s,L,o[:,k]) for k in range(P.shape[1])],1),L[-1]
class Cast(Actor):
    """Actor with attached props. After put/hand/hold/reach call apply(face), which also moves everything the character wears"""
    vis=True
    def show(s,on=True):s.vis=on;super().show(on)
    worn=()                         # (object with vertices in rest armature space, bone[, extra matrix])
    def fix(s):pass
    def apply(s,face={},scale={}):
        Human.apply(s,face,scale)
        for o,b,*m in s.worn:o.matrix_world=s.bmat(b)@m[0] if m else s.bmat(b)
        s.fix()
    def wear(s,o,bone,*m):s.worn=[*s.worn,(o,bone,*m)];s.xt=[*getattr(s,'xt',[]),o];return o
    def say(s,line,t,off=0,seed=0,**f):
        """apply() with lip sync of a recorded line that starts at second off, blinking, and extra face values"""
        s.apply(talkface(line,t,off,seed,**f))
    def bmat(s,bone):return s.arm.matrix_world@Matrix.Translation(s.pos(bone))@s.glob(bone).to_4x4()@Matrix.Translation(-s.head[bone])
    def gaze(s,x=0,y=0):
        """turn the eyes, degrees; x>0 his own left, y>0 down"""
        for e in('eye_l','eye_r'):
            if e in s.par:s.rot(e,x=y,z=x)
    def look_at(s,p,k=1):
        """turn neck and head to world point p, at most about 75 degrees to the side; k 0..1 how far"""
        q=s.pos('head')+Vector((0,-.05,.08));d=s.glob('spine_03').inverted()@(s.arm.matrix_world.inverted()@Vector(p)-q);y=max(-75,min(75,_dg(math.atan2(d.x,-d.y))))*k;x=max(-45,min(50,_dg(math.atan2(-d.z,math.hypot(d.x,d.y)))))*k
        s.rot('neck_01',x=x*.4,z=y*.4);s.rot('head',x=x*.6,z=y*.6);return y,x
_dz={}
class _keep:
    """while a person is built: garments in z hide only the skin below that rest height, so an open neck shows skin"""
    def __init__(s,**z):s.z={k.replace('__','-'):v for k,v in z.items()}
    def __enter__(s):
        s.o=_hu.Bin;R_=cv(B['positions'].reshape(-1,3))
        def f(p,l):
            b=s.o(p,l);z=s.z.get(p.split('/')[-1][:-4])
            if z is not None:d=b['delete'];b['delete']=d[(R_[d,2]<z)&(abs(R_[d,0])<.24)]
            return b
        _hu.Bin=f
    def __exit__(s,*a):_hu.Bin=s.o
def _lathe(name,pr,m,n=48,par=None,ax='z'):
    """pr = (height, radius)"""
    vs=[];k=len(pr)
    for h,r in pr:
        for i in range(n):a=2*math.pi*i/n;vs.append((r*math.cos(a),r*math.sin(a),h) if ax=='z' else (r*math.cos(a),h,r*math.sin(a)) if ax=='y' else (h,r*math.cos(a),r*math.sin(a)))
    o=new(name,vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)],m,True);o.data.set_sharp_from_angle(angle=.7);o.parent=par;return o
def _tubeo(name,pts,r,m,n=8,par=None):
    P=np.asarray(pts,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;u=np.cross(T,[.31,.52,.79]);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u);a=np.arange(n)*2*math.pi/n;r=np.broadcast_to(r,len(P))[:,None,None]
    co=(P[:,None]+r*(u[:,None]*np.cos(a)[None,:,None]+w[:,None]*np.sin(a)[None,:,None])).reshape(-1,3);k=len(P);o=new(name,co,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))],m,True);o.parent=par;return o
def _bev(o,w,seg=2):b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=seg;return o
def _emp(name,par=None):e=bpy.data.objects.new(name,None);sc().objects.link(e);e.parent=par;return e
def _delv(o,k):
    """delete vertices where k is true"""
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);b.verts.ensure_lookup_table();bmesh.ops.delete(b,geom=[v for v,q in zip(b.verts,k) if q],context='VERTS');b.to_mesh(o.data);b.free()
# ---------------------------------------------------------------- Sewer Man
_TEAL=np.array([10,124,126.])
def _suit():
    im=np.asarray(Image.open(A+'textures/male_elegantsuit01.jpg').convert('RGB').resize((2048,2048))).astype(np.float32);g=im.mean(2);k=np.clip((95-g)/40,0,1);H=2048;yy,xx=np.mgrid[0:H,0:H]/H
    tie=(xx>.33)&(xx<.49)&(yy<.19);sat=np.asarray(Image.fromarray(np.clip((im[...,2]-im[...,0])*8,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)));k[tie&(sat>38)]=0
    rng=np.random.default_rng(1);w=1+.06*rng.standard_normal((H,H))+.05*np.sin(xx*H*.9)*np.sin(yy*H*.9);sh=np.clip(g/36,.25,1.7)*w;return Image.fromarray(np.clip(im*(1-k[...,None])+(_TEAL*sh[...,None])*k[...,None],0,255).astype(np.uint8))
def _tubetex():
    H=1024;yy,xx=np.mgrid[0:H,0:H]/H;rng=np.random.default_rng(2);w=1+.06*rng.standard_normal((H,H))+.05*np.sin(xx*H*.9)*np.sin(yy*H*.9);d=abs(xx-.5);w*=1-.5*np.exp(-((d-.035)/.0022)**2);w*=1-.25*np.exp(-((d-.031)/.0015)**2)*(np.sin(yy*400)>0)
    w*=1-.35*np.exp(-(np.minimum(xx,1-xx)/.003)**2);return Image.fromarray(np.clip(_TEAL*w[...,None],0,255).astype(np.uint8))
def _grate(m_iron,r=.138,th=.022):
    vs=[];fs=[]
    def ring(r0,r1,z0,z1,n=56):
        b=len(vs)
        for i in range(n):
            c,s=math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n)
            for r_,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1)):vs.append((r_*c,r_*s,z))
        for i in range(n):
            j=(i+1)%n
            for k in range(4):fs.append((b+i*4+k,b+j*4+k,b+j*4+(k+1)%4,b+i*4+(k+1)%4))
    def bar(x0,x1,y0,y1,z0,z1):
        b=len(vs);vs.extend([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]);fs.extend([(b,b+3,b+2,b+1),(b+4,b+5,b+6,b+7)]+[(b+k,b+(k+1)%4,b+4+(k+1)%4,b+4+k) for k in range(4)])
    ring(r*.86,r,-th/2,th/2);ring(r*.87,r*.95,th/2,th/2+.004);q=r*.87
    for i in range(-4,5):x=i*r*.185;h=math.sqrt(max(0,q*q-x*x));bar(x-r*.045,x+r*.045,-h,h,-th*.42,th*.42)
    for y in(-r*.42,0,r*.42):h=math.sqrt(q*q-y*y);bar(-h,h,y-r*.05,y+r*.05,-th*.46,th*.36)
    o=new('grate',vs,fs,m_iron);b=o.modifiers.new('b','BEVEL');b.width=.0022;b.segments=2;return o
def _iron():
    m=mat('iron',color=(.09,.085,.08),rough=.55,metal=.75,bump=.6,bumpscale=120);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.45;e[0].color=(.10,.098,.095,1);e[1].position=.68;e[1].color=(.20,.09,.04,1)
    nt.links.new(n.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color']);return m
def _stache(h):
    """pinstripe moustache, hairs glued to the skin so it follows the lip"""
    R=random.Random(4);src=B['source'].astype(int);tri=src[B['indices'].reshape(-1,3).astype(int)];V=h.V;bvh=BVHTree.FromPolygons(V.tolist(),tri.tolist());hz=h.head['head'].z;ray=lambda x,z:bvh.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))
    zs=np.linspace(hz-.05,hz+.12,300);ys=np.array([(ray(.0005,z)[0] or Vector((0,9,0))).y for z in zs]);nose=zs[np.argmin(ys)];refs=[];ws=[];off=[];fs=[]
    def vert(x,z,lift):
        p,n,i,_=ray(x,z);t=tri[i];a,b,c=[Vector(V[k]) for k in t];M=np.array([b-a,c-a]).T;uv=np.linalg.lstsq(M,np.array(p-a),rcond=None)[0];o=n*(-1 if n.y>0 else 1)*lift*10
        refs.append(t);ws.append((1-uv.sum(),uv[0],uv[1]));off.append((o.x,o.z,-o.y));return len(refs)-1
    top=nose-.0195
    for sg in(-1,1):
        for k in range(230):
            u=R.random();x=.0012+u*.027;line=top-.0005-.0052*(u**1.6);z=line+R.gauss(0,.00055)*(1-.6*u);L=.0042*(.8+.4*R.random());a=.28+.35*u+R.gauss(0,.10);dx,dz=L*math.cos(a),-L*math.sin(a);wd=.00042
            i=vert(sg*x,z+wd,.0004);j=vert(sg*x,z-wd,.0004);l=vert(sg*(x+dx),z+dz,.0008);fs.append((i,j,l) if sg<0 else(j,i,l))
    return('stache',np.array(refs),np.array(ws),np.array(off),np.array(fs),None,mat('stache',color=(.012,.009,.008),rough=.45))
def _shoedata(P):
    inf=J('items/shoes01.json');b=Bin('items/shoes01.bin',inf['layout']);r=b['refs'].reshape(-1,3).astype(int);co=cv((P[r]*b['weights'].reshape(-1,3)[...,None]).sum(1)+b['offsets'].reshape(-1,3));t=b['indices'].reshape(-1,3).astype(int)
    f=b['source'].astype(int)[t];u=b['uv'].reshape(-1,2)[t];k=(co[f][:,:,0]>0).all(1)&~((u[:,:,0].mean(1)>.82)&(u[:,:,1].mean(1)>.72));f=f[k];u=u[k];us=np.unique(f);rm=np.zeros(len(co),int);rm[us]=range(len(us));c=co[us]
    return c-[c[:,0].mean(),c[:,1].max()-.045,c[:,2].min()],rm[f],u
_sh={}
def sewer_shoe(scale=1.0):
    """a loose brown leather lace-up, the same shoe as on his tail. Origin at the heel on the sole, toe along -Y, about 28 cm long. Returns the object"""
    if 'me' not in _sh:
        co,f,u=_shoedata(morph(_SB,_SF));o=new('shoe2',co,f,mat('shoe2',A+'textures/shoes01.jpg',rough=.36,coat=.25,tint=_SHT),True,u);_sh['me']=o.data
    else:o=bpy.data.objects.new('shoe2',_sh['me']);sc().objects.link(o)
    o.scale=(scale,)*3;return o
_SHT=(.55,.46,.42)
_SB=dict(gender=1,age=.70,muscle=.5,weight=.42,race=dict(caucasian=1,african=0,asian=0));_SF=dict(noseLength=.35,noseHump=.4,headLength=.35,cheekbones=.5,chinWidth=-.4,noseDepth=.3)
class SewerMan(Cast):
    """Teal suit, sewer grate on his head, and instead of legs one suit-coloured tube with a shoe at the end"""
    NS=28;DS=.0343
    def __init__(s,length=8.2):
        """length: longest body you will use, in metres (it grows by itself, this only saves a rebuild)"""
        super().__init__('sewer',_SB,face=_SF,
          items={'male_elegantsuit01':dict(tex=_tex('suit.png',_suit),rough=.75,sheen=.25,cut=lambda co,uv:(uv[:,:,1].mean(1)>.545)|(co[:,:,2].mean(1)>.3)|(abs(co[:,:,0]).mean(1)>.21+np.maximum(0,.32-co[:,:,2].mean(1))*.6)),
                 'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow001':dict(tint=(.25,.2,.18)),'short04':dict(tint=(.35,.3,.28),rough=.5,spec=.3),'teeth_front':dict(rough=.25),'tongue01':dict(rough=.4)},
          eyes='grey',bodycut=lambda v:v[:,2]>-.2,extra=lambda h:[_stache(h)])
        s.init();s.grate=_grate(_iron());hz=s.head['head'].z;v=s.V[np.unique(B['source'])];s.top=v[(abs(v[:,0])<.04)&(v[:,2]>hz)][:,2].max()
        s.grate_rest=Matrix.Translation((0,s.head['head'].y-.012,s.top+.004))@Matrix.Rotation(D2(13),4,'X')@Matrix.Rotation(D2(24),4,'Z')
        s.tm=mat('tube',_tex('tube.png',_tubetex),rough=.75,sheen=.25,bump=.35,bumpscale=14);s.bm=mat('button',color=(.02,.05,.05),rough=.25,coat=.5);s.nr=0
        co,f,u=_shoedata(s.P);s.shoe=new('tailshoe',co,f,mat('shoe',A+'textures/shoes01.jpg',rough=.32,coat=.35,tint=_SHT),True,u);s.xt=[s.grate,s.shoe];s._alloc(length);s._tail=None
    def _alloc(s,length):
        nr=int(length/s.DS)+12
        if nr<=s.nr:return
        for o in(getattr(s,'tube',None),getattr(s,'btn',None)):
            if o:s.xt.remove(o);me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
        s.nr=nr;ns=s.NS;i,j=np.mgrid[0:nr-1,0:ns];i=i.ravel();j=j.ravel();k=(j+1)%ns;fs=np.stack([i*ns+j,(i+1)*ns+j,(i+1)*ns+k,i*ns+k],1);u0,u1=j/ns,(j+1)/ns;v0,v1=i*.12,(i+1)*.12
        s.tube=new('tube',np.zeros((nr*ns,3)),fs,s.tm,True,np.stack([u0,v0,u0,v1,u1,v1,u1,v0],1).reshape(-1,2))
        s.nb=int(length/.17)+2;n=16;pr=[(.0125,-.003),(.0125,.0018),(.0112,.003),(.006,.0026)];a=np.arange(n)*2*math.pi/n;s.b0=np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in a]);F_=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(range(3*n,4*n))]
        s.btn=new('btns',np.zeros((s.nb*4*n,3)),[tuple(b*4*n+x for x in f) for b in range(s.nb) for f in F_],s.bm,True);s.xt+=[s.tube,s.btn]
    # --- placing him
    def route(s,pts):
        """walking path as an even polyline; keep the result if you call walk() with it often"""
        P=[(*p,0) if len(p)==2 else tuple(p) for p in pts];return _spl(P,.02)
    def walk(s,route,at=None,length=8.2,yaw=None,end_yaw=None,z=1.0,t=0,wig=0,tap=0,arms='side',u=0,top=1.10,**kw):
        """Stand or slide along a path with the body lying behind him on that path.
        route: world floor points (x,y) or (x,y,z) in walking order, ending where he stands; the start is where the tail comes from. z follows stairs (give points along the step edges).
        at: metres travelled along the route (default: its end). length: metres of body; None = all the way back to the start of the route.
        yaw: 0 faces -Y (degrees); default the walking direction, turning to end_yaw over the last 1.2 m. z: waist height above the floor (1.0 normal, 1.6 rears up).
        wig 0..1 wriggle while he moves, tap 0..1 lifts the shoe, arms/u/top see arms(). kw: lean, twist, look as in Actor.put"""
        C,L=s.route(route) if not(isinstance(route,tuple) and isinstance(route[0],np.ndarray)) else route
        at=L if at is None else at;length=max(2.2,at+z) if length is None else length;at_=lambda q:_along(C,L,q)
        p=at_(np.array([at]))[0];d=p-at_(np.array([at-.5]))[0]
        if yaw is None:
            yaw=_dg(math.atan2(d[0],-d[1]))
            if end_yaw is not None:yaw+=((end_yaw-yaw+180)%360-180)*ss(L-1.2,L,at)
        q=D2(yaw);fw=np.array([math.sin(q),-math.cos(q)]);sd=np.array([-fw[1],fw[0]]);b=p[:2]+sd*(.018*math.sin(t*1.7)+.05*wig*math.sin(at*3.1))
        s.put(b[0],b[1],yaw,z=p[2]+z,**kw);br=1.2*math.sin(t*1.5);r=s.R['spine_01'].copy();s.rot('spine_01',y=3*math.sin(at*3.1)*wig,x=br*.3);s.R['spine_01']=r@s.R['spine_01']
        s.arms(arms,u,top,t);s._tail=(b,fw,sd,p,z,at,at_,length,t,tap,wig);return s
    def stand(s,x,y,yaw=0,tail=((0,1),(0,4)),length=8.2,**kw):
        """Stand at (x,y) with the tail through world floor points `tail`, listed from him outwards"""
        z0=kw.pop('floor',0);pts=[tuple(p) if len(p)==3 else(*p,z0) for p in tail];return s.walk(pts[::-1]+[(x,y,z0)],length=length,yaw=yaw,**kw)
    def path(s,pts,shoe=True):
        """free body: world centre-line points from the waist to the tail tip (after put()); for coils, hanging, being pulled"""
        s._tail=np.asarray(pts,float);s._shoe=shoe
    def arms(s,mode='side',u=0,top=1.10,t=0):
        """'side', 'counter' (hands on a counter of world height top in front of him), 'rage' and 'plead' (u 0..1 from the counter up). Or use hand()/hold() afterwards"""
        h=top+.08-s.arm.matrix_world.translation.z
        for k,g in(('l',1),('r',-1)):
            if mode=='counter':s.reach(k,(.24*g,-.40,h),pole=(g,.6,-.3),hand=(-.25*g,-1,-.12));s.curl(k,14)
            elif mode=='rage':s.reach(k,(.24*g+.30*g*u,-.40+.06*u,h*(1-u)+.50*u),pole=(g,.6,-.6),hand=(.2*g,-.3-.7*(1-u),u));s.curl(k,14+24*u)
            elif mode=='plead':s.reach(k,((.24+.10*u)*g,-.40,h*(1-u)+.28*u),pole=(g,.5,-.8),hand=(.5*g*u,-1,.2*u));s.curl(k,14)
            else:s.reach(k,(.36*g,-.02+.04*math.sin(t*2+g),-.02),pole=(g,.8,0),hand=(.05*g,-.25,-1));s.curl(k,22)
    def fix(s):
        s.grate.matrix_world=s.bmat('head')@s.grate_rest
        if s._tail is None:return
        if isinstance(s._tail,np.ndarray):s._tube(np.c_[s._tail,np.full(len(s._tail),-99.)],s._shoe);return
        b,fw,sd,p,z,at,at_,BL,t,tap,wig=s._tail;h=z+.12;f0=p[2];q=at_(np.array([at-.25]))[0];bk=-fw
        P=[(*(b+bk*.02+sd*.03*math.sin(t*1.3)),f0+h*.62,f0),(*(p[:2]+bk*.05),f0+h*.30,f0),(*(p[:2]*.45+q[:2]*.55+bk*.02),f0+.17,f0)]
        e=BL-h;x=np.arange(.62,max(e,.9),.26);c=at_(at-x);d=at_(at-x+.1)-at_(at-x-.1);n=np.linalg.norm(d[:,:2],axis=1)+1e-9;sl=d[:,2]/n;d=d[:,:2]/n[:,None];am=.05*np.sin((at-x)*4.)*np.minimum(1,x/1.5)*max(wig,.6)
        zc=(.138-.075*_smoo(e-1.4,e,x))*np.sqrt(1+np.minimum(1.5,abs(sl))**2);T=np.stack([c[:,0]-d[:,1]*am,c[:,1]+d[:,0]*am,c[:,2]+zc,c[:,2]],1);T[-1,2]=T[-1,3]+.085+tap*.05
        s._tube(np.vstack([P,T]),True,tap)
    def _tube(s,path,shoe=True,tap=0,twist=2.6):
        mw=s.arm.matrix_world;a=mw@s.pos('spine_02');p=mw@s.pos('pelvis');d=(p-a).normalized();fl=path[0,3];C,L=_spl(np.vstack([(*(a+(p-a)*.25),fl),(*(p+d*.02),fl),path]),s.DS);n=len(C);s._alloc(L);nr,ns=s.nr,s.NS;fz=C[:,3];C=C[:,:3]
        T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;f=np.array(mw.to_3x3()@(s.glob('pelvis')@Vector((0,-1,0))));F_=np.zeros_like(C)
        for i in range(n):f=f-T[i]*f.dot(T[i]);f/=np.linalg.norm(f);F_[i]=f
        D=np.linspace(0,L,n);S=np.cross(T,F_)
        # buttons turn from his front to the top of the lying body and stay there, however long and winding it is
        U=np.array([0,0,1.])-T*T[:,2:3];ok=(np.linalg.norm(U,axis=1)>.6)&(D>.8);tw=np.zeros(n)
        if ok.any():ph=np.unwrap(np.arctan2((S*U).sum(1)[ok],(F_*U).sum(1)[ok])%(2*math.pi));ph+=twist-math.pi;ph-=2*math.pi*round((np.median(ph[:12])-twist)/(2*math.pi));tw=np.interp(D,D[ok],ph)*_smoo(.9,2.1,D)
        F2=F_*np.cos(tw)[:,None]+S*np.sin(tw)[:,None];S2=np.cross(T,F2)
        r=.150-.012*np.clip(D,0,1);r*=.36+.64*np.clip((L-D)/1.6,0,1)**.7;r*=.70+.30*_smoo(.30,.65,D);r*=1+.012*np.sin(D*31)+.010*np.sin(D*47+1.3);j=np.arange(ns)/ns*2*math.pi+math.pi;c=np.cos(j);q=np.sin(j)
        co=C[:,None]+r[:,None,None]*(F2[:,None]*c[None,:,None]*.94+S2[:,None]*q[None,:,None]);K=np.gradient(T,axis=0)/(L/n);dt=np.einsum('ik,ijk->ij',K,(co-C[:,None])/r[:,None,None]);co+=(co-C[:,None])*(np.clip(dt,0,3)*.018*np.sin(D*95)[:,None])[...,None]
        co[...,2]=np.maximum(co[...,2],fz[:,None]+.004);A_=np.empty((nr,ns,3),np.float32);A_[:n]=co;A_[n:]=C[-1]
        s.tube.data.vertices.foreach_set('co',A_.ravel());s.tube.data.update();s.C=C;s.L=L
        x=.42+.17*np.arange(s.nb);k=x<L-.5;i=np.minimum(np.searchsorted(D,x),n-1);nn=F2[i];tt=T[i];xx=np.cross(nn,tt);o=C[i]+nn*(r[i]*.94+.001)[:,None];b=s.b0;Bv=o[:,None]+xx[:,None]*b[None,:,:1]+tt[:,None]*b[None,:,1:2]+nn[:,None]*b[None,:,2:3];Bv[~k]=C[n//2]
        s.btn.data.vertices.foreach_set('co',Bv.astype(np.float32).ravel());s.btn.data.update()
        s.tip=Vector(C[-1])
        if shoe:t=T[-1];h=math.atan2(t[1],t[0]);z=max(fz[-1]+.003,C[-1][2]-.057) if fz[-1]>-50 else C[-1][2]-.057;s.shoe.matrix_world=Matrix.Translation((C[-1][0]-t[0]*.045,C[-1][1]-t[1]*.045,z))@Matrix.Rotation(h+math.pi/2,4,'Z')@Matrix.Rotation(-tap*.35,4,'X')
        else:s.shoe.matrix_world=Matrix.Translation((0,0,-50))
def _along(C,L,q):
    """points at arc lengths q on an even polyline, straight on beyond its start"""
    q=np.asarray(q,float);x=np.clip(q/L,0,1)*(len(C)-1);o=np.stack([np.interp(x,np.arange(len(C)),C[:,k]) for k in range(3)],1);d=C[0]-C[min(20,len(C)-1)];d=d/(np.linalg.norm(d)+1e-9);d[2]=0;return o+d*np.maximum(0,-q)[:,None]

# ---------------------------------------------------------------- the can of beans
_RC=.235;_HC=.80
def _ifont(n,sz):
    try:return ImageFont.truetype(n,sz)
    except OSError:return font(sz)
_FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';_FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def _label():
    W,H=2800,1100;im=Image.new('RGB',(W,H),(246,178,20));d=ImageDraw.Draw(im);r=np.random.default_rng(2)
    def bean(x,y,s,a,c):
        p=[]
        for i in range(40):t=2*math.pi*i/40;u=math.cos(t);w=.52*math.sin(t)+.28*u*u;p.append((x+s*(u*math.cos(a)-w*math.sin(a)),y+s*(u*math.sin(a)+w*math.cos(a))))
        d.polygon(p,fill=c)
    d.rectangle((0,0,W,70),fill=(120,30,16));d.rectangle((0,H-70,W,H),fill=(120,30,16));d.rectangle((0,84,W,96),fill=(255,240,205));d.rectangle((0,H-96,W,H-84),fill=(255,240,205));f=_ifont(_FB,235);g=_ifont(_FS,62);g2=_ifont(_FS,46)
    for k in range(3):
        cx=W*(k+.5)/3;d.text((cx,235),'PLAIN & HONEST',font=g,fill=(110,28,14),anchor='mm');d.text((cx,430),'BEANS',font=f,fill=(110,28,14),anchor='mm');d.ellipse((cx-330,590,cx+330,900),fill=(255,240,205));d.ellipse((cx-300,612,cx+300,878),fill=(176,52,16))
        for _ in range(90):a=r.uniform(0,6.28);q=r.uniform(0,1)**.5;bean(cx+q*255*math.cos(a),745+q*100*math.sin(a),32,r.uniform(0,6.28),tuple(int(v*r.uniform(.8,1.1)) for v in(214,122,52)))
        d.text((cx,955),'IN TOMATO SAUCE',font=g2,fill=(110,28,14),anchor='mm')
    return im
_bm={}
def _beans():
    """four shared bean meshes and the sauce material"""
    if _bm:return _bm['b'],_bm['s']
    import bmesh
    L=[]
    for i,c in enumerate([(.36,.095,.022),(.44,.14,.035),(.29,.066,.016),(.48,.18,.05)]):
        m=mat('bean%d'%i,color=c,rough=.24,coat=.7);b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=3,radius=1)
        for v in b.verts:x,y,z=v.co;f=1-.16*math.exp(-(x*x)/.12)*(y<0)*abs(y);v.co=(.0185*x,.0108*(y*f)-.0052*(x*x-.4),.0100*z)
        me=bpy.data.meshes.new('bean%d'%i);b.to_mesh(me);b.free();me.shade_smooth();me.materials.append(m);L.append(me)
    _bm['b']=L;_bm['s']=mat('beansauce',color=(.30,.034,.007),rough=.13,coat=.8,bump=.25,bumpscale=70);return L,_bm['s']
class bean_can:
    """The open can, base at the origin, 0.80 m high, radius 0.235, lid hinged at the back (+y). .e is the root empty, simmer(t,k) moves the beans, show(on)"""
    def __init__(s,lid=True):
        bm,sm=_beans();e=s.e=_emp('can');n0=set(sc().objects);tin=mat('tin',color=(.66,.66,.67),rough=.2,metal=1,bump=.05,bumpscale=30);r0=_RC
        ribs=lambda z0,z1,n,a:[(z0+(z1-z0)*i/(n*8),r0-a*(.5-.5*math.cos(2*math.pi*i/8))) for i in range(n*8+1)]
        _lathe('canb',[(.012,0),(.012,r0-.02),(0,r0-.012),(0,r0+.006),(.016,r0+.007),(.022,r0-.001)]+ribs(.03,.10,2,.005)+[(.105,r0-.002),(.695,r0-.002)]+ribs(.70,.77,2,.005)+[(.778,r0-.001),(.784,r0+.007),(.80,r0+.006),(.803,r0),(.80,r0-.007),(.78,r0-.009),(.5,r0-.009)],tin,96,e)
        n=128;zs=np.linspace(.112,.688,12);m=len(zs);vs=[(r0*1.004*math.sin(2*math.pi*i/n),-r0*1.004*math.cos(2*math.pi*i/n),z) for i in range(n+1) for z in zs];fs=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)]
        o=new('label',vs,fs,mat('label',_tex('label.png',_label),rough=.38,coat=.25),True,[(q//m/n+1/6,(q%m)/(m-1)) for f in fs for q in f]);o.parent=e
        s.sauce=_lathe('sauce',[(.755,0),(.757,.15),(.752,r0-.008)],sm,64,e);r=np.random.default_rng(1);s.pack=[]
        for i in range(330):
            a=r.uniform(0,6.283);q=r.uniform(.10,r0-.022);o=bpy.data.objects.new('pb',bm[i%4]);sc().objects.link(o);o.parent=e;p=(q*math.cos(a),q*math.sin(a),.762+.026*r.uniform(0,1)+.020*(1-((q-.10)/.12)));o.location=p;ro=tuple(r.uniform(-.7,.7,2))+(r.uniform(0,6.28),);o.rotation_euler=ro;s.pack.append((o,p,ro,r.uniform(0,6.28),r.uniform(5,11),r.uniform()))
        for i,(a,L) in enumerate([(-1.35,.17),(-1.75,.09),(-.5,.12),(.3,.07),(2.2,.13),(3.0,.21),(-2.55,.11),(1.3,.10)]):
            pr=np.array([(r0-.012,.772),(r0,.806),(r0+.010,.80),(r0+.0085,.775),(r0+.004,.74),(r0+.004,.80-L)]);w=.007+.002*(i%3);c,_=_spl([(q*math.cos(a+.02*j),q*math.sin(a+.02*j),z) for j,(q,z) in enumerate(pr)],.006);_tubeo('drip',c,w,sm,10,e)
            _lathe('dripend',[(-.016,0),(-.011,.009),(0,.012),(.012,.008),(.02,0)],sm,14,e).location=((r0+.003)*math.cos(a+.1),(r0+.003)*math.sin(a+.1),.80-L)
        if lid:
            l=_emp('lid',e);l.location=(0,r0-.002,.803);l.rotation_euler=(D2(68),0,0);rr=np.random.default_rng(3);nn=72;vs=[(0,r0*.98,0)]
            for j,q in enumerate((.35,.55,.6,.8,.85,.985)):
                for i in range(nn):a=2*math.pi*i/nn;R_=q*r0*(1+(rr.uniform(-.018,.012) if j==5 else 0));vs.append((R_*math.cos(a),r0*.98+R_*math.sin(a),(.004 if j in(2,3) else 0)))
            o=new('lid',vs,[(0,1+i,1+(i+1)%nn) for i in range(nn)]+[(1+j*nn+i,1+(j+1)*nn+i,1+(j+1)*nn+(i+1)%nn,1+j*nn+(i+1)%nn) for j in range(5) for i in range(nn)],tin,True);o.parent=l;o.modifiers.new('s','SOLIDIFY').thickness=.002
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1);o=bpy.context.object;bme=o.data;bme.shade_smooth();bme.materials.append(mat('beanbub',color=(.33,.040,.008),rough=.10,coat=.9));bpy.data.objects.remove(o);s.bub=[]
        for i in range(34):o=bpy.data.objects.new('bub',bme);sc().objects.link(o);o.parent=e;o.hide_render=True;s.bub.append((o,r.uniform(0,1),r.uniform(1.0,1.9),r.uniform(.008,.019)))
        s.all=[o for o in sc().objects if o not in n0 and o.type=='MESH' and o not in[b[0] for b in s.bub]];s.on=True;s.k=0
    def show(s,on=True):
        s.on=on
        for o in s.all:o.hide_render=not on
        if not on:
            for b in s.bub:b[0].hide_render=True
    def simmer(s,t,k=1):
        """k 0 still, .3 a first small bubble, 1 a proper simmer. Depends only on t, so any frame can be rendered alone"""
        if k<=0 and s.k<=0:return
        s.k=k;s.sauce.location.z=.026*k;kk=k**.7
        for o,p,ro,ph,w,u in s.pack:
            j=math.sin(t*w+ph)*math.sin(t*w*.37+ph*2);hop=max(0,math.sin(t*(2.1+u)+ph*3)-.93)/.07*(u>.6);g=1+.03*k
            o.location=(p[0]*g+.0022*kk*math.sin(t*w*.8+ph),p[1]*g+.0022*kk*math.cos(t*w*.7+ph),p[2]+.017*k+.0045*kk*j+.016*k*hop);o.rotation_euler=(ro[0]+.22*kk*j,ro[1]+.22*kk*math.sin(t*w*.6+ph),ro[2]+.1*kk*j)
        for i,(o,ph,f,r) in enumerate(s.bub):
            x=t*f*(.6+.4*k)+ph;n=int(x);v=x-n;h=lambda q:(math.sin((i+1)*12.9898+n*78.233+q*37.7)*43758.5453)%1;on=s.on and i<len(s.bub)*min(1,k*1.1) and h(5)<.35+.65*k;o.hide_render=not on
            if on:a=6.283*h(1);q=.14+.07*h(2);z=r*(.55+.45*k)*(ss(0,.75,v)*(1+.25*ss(.85,1,v)));o.location=(q*math.cos(a),q*math.sin(a),.781+.017*k+.012*(1-(q-.1)/.12)+z*.15);o.scale=(z+1e-4,z+1e-4,z*(.75-.45*ss(.88,1,v))+1e-4)
# ---------------------------------------------------------------- Clerk, the Bean Can Woman
_CB=dict(gender=0,age=.62,muscle=.45,weight=.55,race=dict(caucasian=1,african=0,asian=0));_CF=dict(noseSize=-.25,noseWidth=-.2,chinWidth=-.35,cheekbones=.4,lips=.55,eyeSize=.35,headWidth=-.1)
_BL=np.array([139,152,138.])
def _blouse():
    a=np.asarray(Image.open(A+'textures/male_casualsuit01.jpg').convert('RGB')).astype(np.float32);g=a.max(2);H,W=g.shape;m=np.median(g[int(H*.4):int(H*.6),:int(W*.2)]);k=np.clip(g/m,.3,1.5)**1.5;hi=np.clip((g/m-1.6)/.4,0,1)[...,None];return Image.fromarray(np.clip(_BL*k[...,None]*(1-hi)+np.array([205,203,190.])*hi,0,255).astype(np.uint8))
def _badge():
    im=Image.new('RGB',(480,720),(228,226,216));d=ImageDraw.Draw(im);d.rectangle((0,0,480,130),fill=(36,58,72));d.text((240,66),'STAFF',font=font(84),fill=(228,226,216),anchor='mm');d.rectangle((110,170,370,480),fill=(150,164,168));d.ellipse((175,205,305,370),fill=(196,150,122));d.pieslice((160,180,320,400),170,370,fill=(150,74,40));d.ellipse((190,240,290,370),fill=(204,160,132));d.pieslice((130,375,350,600),180,360,fill=(139,152,138));d.rectangle((110,480,370,620),fill=(228,226,216))
    d.text((240,545),'WINDOW ONE',font=font(52),fill=(36,46,52),anchor='mm');d.line((70,610,410,610),fill=(120,120,115),width=6);d.line((70,650,300,650),fill=(160,160,155),width=6);return im
def _lanyard(h,cloth):
    """ribbon over the collar down to a staff badge, laid on the cloth in the rest pose"""
    o=h.objs[cloth];bv=BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons]);zn=h.head['neck_01'].z;yn=h.head['neck_01'].y;zb=zn-.265
    fr=lambda x,z:bv.ray_cast(Vector((x,-1,z)),Vector((0,1,0)));dn=lambda x,y:bv.ray_cast(Vector((x,y,zn+.5)),Vector((0,0,-1)));vs=[];fs=[];uv=[]
    for g in(1,-1):
        P=[];N_=[]
        for a in np.linspace(180,62,12):
            x=.083*math.sin(D2(a))*g;y=yn-.004-.078*math.cos(D2(a));p,n,_,_=dn(x,y)
            if p:P.append(p);N_.append(n if n.z>0 else -n)
        z0=P[-1].z;x0=P[-1].x
        for u in np.linspace(.12,1,26):
            p,n,_,_=fr(x0*(1-u)+.006*g*u,z0+(zb-z0)*u)
            if p and p.y<P[-1].y+.05:P.append(p);N_.append(n if n.y<0 else -n)
        P=np.array(P);N_=np.array(N_)
        for _ in range(3):P[1:-1]=P[1:-1]*.5+(P[:-2]+P[2:])*.25;N_[1:-1]=N_[1:-1]*.5+(N_[:-2]+N_[2:])*.25
        N_/=np.linalg.norm(N_,axis=1)[:,None];T=np.gradient(P,axis=0);S=np.cross(T,N_);S/=np.linalg.norm(S,axis=1)[:,None];b=len(vs)
        for p,n,q in zip(P,N_,S):vs+=[p+n*.0045-q*.0065,p+n*.0045+q*.0065]
        fs+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2) for i in range(len(P)-1)]
    r=new('lanyard',vs,fs,mat('lany',color=(.035,.085,.11),rough=.6),True);r.modifiers.new('s','SOLIDIFY').thickness=.0014;h.wear(r,'spine_03')
    a=fr(0,zb)[0];b=fr(0,zb-.115)[0] or a+Vector((0,0,-.115));a=a+Vector((0,-.007,0));b=Vector((0,min(b.y,a.y+.03)-.009,b.z));z=(a-b).normalized();M_=Matrix.Translation(a)@Matrix((Vector((1,0,0)),z.cross(Vector((1,0,0))),z)).transposed().to_4x4()
    c=box('badge',-.031,.031,.0,.0022,-.105,-.012,mat('bdg',color=(.75,.75,.72),rough=.3,coat=.5));h.wear(c,'spine_03',M_);q=quad('bface',[(-.031,-.0006,-.105),(.031,-.0006,-.105),(.031,-.0006,-.012),(-.031,-.0006,-.012)],mat('bdgf',_tex('badge.png',_badge),rough=.25,coat=.6));h.wear(q,'spine_03',M_)
    k=box('bclip',-.006,.006,-.002,.003,-.016,.012,mat('bclipm',color=(.6,.6,.6),rough=.25,metal=1),.001);h.wear(k,'spine_03',M_)
def _cap(p):
    """yellow shower cap; squeezes the hair under it"""
    P=cv(p.P[:13380]);top=P[:,2].max();hd=P[P[:,2]>top-.13];cy=(hd[:,1].min()+hd[:,1].max())/2;ry=(hd[:,1].max()-hd[:,1].min())/2;rx=hd[:,0].max();E=Matrix.Translation((0,cy+.012,top-.075))@Matrix.Rotation(D2(-23),4,'X');Mi=E.inverted()
    o=p.objs['toigo_blunt_bob'];o.shape_key_clear() if o.data.shape_keys else None;L=[Mi@v.co for v in o.data.vertices]
    for v,q in zip(o.data.vertices,L):
        if q.z>-.05:k=min(1,(q.z+.05)/.05);R_=((q.x/(rx-.002))**2+(q.y/ry)**2)**.5;f=1+(min(1,1/max(R_,1e-3))-1)*k;v.co=E@Vector((q.x*f,q.y*f,q.z))
    _delv(o,[q.z>-.004 or (q.y<-.35*ry and abs(q.x)<.80*rx) for q in L]);n=160;m=40;vs=[]
    for i in range(n):
        a=2*math.pi*i/n;pu=.5+.5*math.cos(34*a+2*math.sin(3*a))
        for t in np.linspace(-.42,math.pi/2,m):
            if t<-.12:q=1.0+.09*(-.12-t)/.3*(1+.6*pu);z=-.012-(-.12-t)*.10
            else:u=(t+.12)/(math.pi/2+.12);q=1.0*max(0,math.cos(u*math.pi/2))**.8+.30*max(0,math.sin(min(math.pi,u*math.pi*1.15)))**.8*(1-.5*u);q-=.03*pu*max(0,1-u*2.2)*min(1,u*8);z=-.012+.105*math.sin(u*math.pi/2)**1.1+.004*math.sin(5*a+9*u)*math.sin(u*3.1)
            vs.append((q*(rx+.006)*math.sin(a),q*(ry+.008)*math.cos(a),z))
    o=new('showercap',vs,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)],mat('capyel',color=(.80,.44,.02),rough=.28,coat=.35,bump=.35,bumpscale=45),True);p.wear(o,'head',E)
class Clerk(Cast):
    """A woman to the hips, an open can of beans below. shower=True: yellow shower cap and robe instead of blouse and lanyard"""
    def __init__(s,shower=False,can=True):
        zc=-.03;eyes={'low-poly':dict(rough=.08,coat=.6),'eyelashes01':{},'eyebrow001':{},'teeth_front':dict(rough=.2),'tongue01':dict(rough=.35),'toigo_blunt_bob':dict(rough=.5)};kw=dict(face=_CF,skin='skin_middleage_caucasian_female.jpg',eyes='green',bodycut=lambda v:v[:,2]>zc);low=lambda c:(c[:,:,2]>zc).all(1)
        if shower:
            with _keep(mindfront_kimono=.552,**{'toigo_basic_tucked_t__shirt':.552}):
                super().__init__('clerkB',_CB,items={**eyes,'toigo_basic_tucked_t-shirt':dict(rough=.85,cut=lambda c,u:low(c)&(abs(c[:,:,0])<.085).all(1)&(c[:,:,1]<0).all(1)&(c[:,:,2]>.10).all(1)),'mindfront_kimono':dict(rough=.95,sheen=.35,bump=1,bumpscale=901,cut=lambda c,u:low(c))},**kw)
            _hsv(s.objs['mindfront_kimono'].data.materials[0],.35);b=s.objs['mindfront_kimono'].data.materials[0];_hsv(s.objs['toigo_basic_tucked_t-shirt'].data.materials[0],0,.8)
            o=s.objs['toigo_basic_tucked_t-shirt'];o.shape_key_clear() if o.data.shape_keys else None;me=o.data;zt=max(v.co.z for v in me.vertices)-.012;nr=[v.normal.copy() for v in me.vertices]
            for v,n in zip(me.vertices,nr):v.co-=n*(.012*max(0,min(1,(zt-v.co.z)/.05))-.004*max(0,1-(zt-v.co.z)/.03))
        else:super().__init__('clerk',_CB,items={**eyes,'male_casualsuit01':dict(tex=_tex('blouse.png',_blouse),rough=.85,sheen=.15,cut=lambda c,u:low(c)&((u[:,:,0].mean(1)<.355)|(u[:,:,0].mean(1)>.715)))},**kw)
        _hsv(s.objs['toigo_blunt_bob'].data.materials[0],1,.9);s.init();s.xt=[]
        if shower:_cap(s)
        else:_lanyard(s,'male_casualsuit01')
        s.can=bean_can() if can else None;s._sim=(0,0)
    def put(s,x,y,yaw=0,z=0,sit=False,tilt=(0,0),side=0,lean=0,twist=0,look=(0,0),dz=0):
        """z = height of what the can stands on (floor, step). tilt=(forward,sideways) rocks the whole can on its base; lean, side, twist bend her above it. sit=True: at rest on a step, hands on the rim"""
        s.reset();s.M=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(tilt[1]),4,'Y')@Matrix.Rotation(D2(tilt[0]),4,'X');p=s.head['pelvis'];s.arm.matrix_world=s.M@Matrix.Translation((-p.x,-p.y,.735+dz-p.z))
        s.rot('spine_01',x=lean*.4,y=side*.4,z=twist*.3);s.rot('spine_02',x=lean*.35,y=side*.35,z=twist*.35);s.rot('spine_03',x=lean*.25,y=side*.25,z=twist*.35);s.rot('neck_01',x=look[1]*.4-lean*.35,z=look[0]*.4);s.rot('head',x=look[1]*.6-lean*.45,z=look[0]*.6)
        s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3()
        if s.can:s.can.e.matrix_world=s.M
        s.sides();return s
    def at(s,x,y,z):"""world point of a point in the can's own frame (base at 0, facing -y)""";return s.M@Vector((x,y,z))
    def sides(s,j=0):
        """hands on the rim of the can"""
        for k,g in(('l',1),('r',-1)):s.reach(k,s.inv@s.at(.285*g,-.10+.01*j*g,.80+.01*j*g),pole=(.8*g,.7,-.6));s.curl(k,18)
    def counter(s,top=1.10,dy=-.40,w=.17,j=0):
        """both hands on a counter of world height top in front of her"""
        a=D2(_dg(math.atan2(s.M[1][0],s.M[0][0])));f=Vector((math.sin(a),-math.cos(a),-.10))
        for k,g in(('l',1),('r',-1)):p=s.at(w*g,dy+.01*j*g,0);p.z=top+.035;s.hand(k,p,d=f+Vector((-math.cos(a),-math.sin(a),0))*.35*g,pole=(.55*g,.35,-1),curl=14)
    def hop(s,pts,t,yaw=None,per=.458,lean=3,arms=True,**kw):
        """hop along the world points pts, one hop every per seconds from t=0, then stand and settle. returns (hop number, 0..1 within it); landings are at t=per*(n+1)"""
        P=[(*p,0) if len(p)==2 else tuple(p) for p in pts];q=max(0,t/per);k=int(q);u=q-k;n=len(P)-1;f=per*24
        if k>=n:v=(q-n)*f;x,y,z=P[-1];tl=1.6*math.exp(-v/5)*math.sin(v*1.1);k=n;u=-v;up=math.exp(-v/6)*math.sin(v)
        else:w=0 if u<.26 else(u-.26)/.74;a,b=P[k],P[k+1];x,y,z=[a[i]+(b[i]-a[i])*w for i in range(3)];z=max(z,0)+.105*4*w*(1-w);tl=(-5+11*w)*math.sin(math.pi*w)**.5 if w>0 else 0;up=math.sin(2*math.pi*u)
        if yaw is None:a,b=(P[k],P[k+1]) if k<n else(P[-2],P[-1]);yaw=_dg(math.atan2(b[0]-a[0],-(b[1]-a[1])))
        s.put(x,y,yaw,z=z,tilt=(-tl,0),lean=lean+4*up,dz=-.008*up,side=1.5*math.sin(k*2.4),**kw)
        if arms:
            j=.05*max(0,math.sin(math.pi*u)) if u>0 else 0
            for h,g in(('l',1),('r',-1)):s.reach(h,s.inv@s.at(.33*g,-.12,.80+j*1.6),pole=(.8*g,.7,-.6));s.curl(h,14)
        return k,max(0,u)
    def simmer(s,t,k=1):
        if s.can:s.can.simmer(t,k)
    def ribs(s,on=True):
        """on: hide the can and its beans, for shots where a counter covers her from the ribs down (330 objects less)"""
        if s.can:s.can.show(not on)
    def show(s,on=True):
        super().show(on)
        if s.can:s.can.show(on)

# ---------------------------------------------------------------- gnomes
_GT=[((.55,.30,.10),(.40,.045,.03)),((.25,.32,.14),(.42,.16,.04)),((.45,.16,.12),(.13,.20,.08)),((.30,.27,.38),(.38,.05,.04)),((.50,.42,.25),(.30,.10,.05)),((.22,.28,.30),(.45,.20,.05)),((.45,.22,.10),(.36,.045,.035))]
class Gnome(Cast):
    """One full gnome, about 65 cm with his hat, with face, fingers and lip sync. Same calls as the others (world units; he is a scaled person). Poses after put(): run(ph), carry(ph), chew(t), sit()"""
    def __init__(s,i=0):
        r=random.Random(i*7+2);a,b=_GT[i%len(_GT)];s.k=r.uniform(.33,.39);s.hs=1.55;s.i=i;bt=[(1,1,1),(.8,.62,.45),(1,.95,.88),(.55,.5,.48)][i%4]
        super().__init__(f'gn{i}',dict(gender=1,age=r.uniform(.78,.95),muscle=.6,weight=r.uniform(.75,1),race=dict(caucasian=1,african=0,asian=0)),face=dict(noseSize=1,noseWidth=.9,earSize=.8,cheekbones=.6),
          items={'elvs_crude_t-shirt_male':dict(tint=a,rough=.9),'rehmanpolanski_viking_pants':dict(tint=(.7,.6,.5),rough=.9),'rehmanpolanski_viking_boots':dict(rough=.7),'low-poly':dict(rough=.1),'eyebrow001':dict(tint=(2.5,2.4,2.2)),
           'rehmanpolanski_beard_viking':dict(tint=tuple(5.0*x for x in bt)),'rehmanpolanski_moustache_viking':dict(tint=tuple(5.0*x for x in bt)),'teeth_front':{}},skin='skin_old_caucasian_male.jpg',eyes='blue')
        s.init();v=s.V[np.unique(B['source'])];z0=s.head['head'].z;top=v[(abs(v[:,0])<.04)&(v[:,2]>z0)][:,2].max();n=28;m_=12;vs=[];fs=[];hw=v[(v[:,2]>top-.10)&(v[:,2]<top-.05)];rx=(hw[:,0].max()-hw[:,0].min())/2+.008;ry=(hw[:,1].max()-hw[:,1].min())/2+.008;cy=(hw[:,1].max()+hw[:,1].min())/2;bend=r.uniform(-.09,.09)
        for j in range(m_+1):
            t=j/m_;q=(1-t)**.85*(1.05 if j else 1.16)+.03;z=top-.085+t*.40
            for c in range(n):an=2*math.pi*c/n;vs.append((rx*q*math.cos(an)*(1+.02*math.sin(5*an+j))+bend*t*t,cy+ry*q*math.sin(an)+.10*t*t,z))
        rf=lambda m,n:[(j*n+c,j*n+(c+1)%n,(j+1)*n+(c+1)%n,(j+1)*n+c) for j in range(m) for c in range(n)]
        s.hat=new('hat',vs,rf(m_,n)+[tuple(range(m_*n,m_*n+n))],mat(f'felt{i}',color=b,rough=.95,sheen=.4,bump=.5,bumpscale=70),True)
        sk=v[(abs(v[:,2]-.12)<.03)&(abs(v[:,0])<.3)];ax=sk[:,0].max()+.02;y0,y1=sk[:,1].min()-.02,sk[:,1].max()+.02
        def ring(prof,f=0):
            vs=[]
            for z,q in prof:
                for c in range(n):an=2*math.pi*c/n;w=1+f*math.sin(an*7)*max(0,(.1-z)*4);vs.append((ax*q*w*math.cos(an),(y0+y1)/2+(y1-y0)/2*q*w*math.sin(an),z))
            return vs,rf(len(prof)-1,n)
        s.skirt=new('skirt',*ring([(.27,.93),(.20,1.0),(.10,1.06),(0,1.14),(-.12,1.27),(-.12,1.23)],.05),s.objs['elvs_crude_t-shirt_male'].data.materials[0],True);s.belt=new('belt',*ring([(.20,1.0),(.20,1.05),(.12,1.09),(.12,1.0)]),mat('belt',color=(.035,.02,.012),rough=.45),True)
        s.xt=[];s.wear(s.skirt,'spine_01');s.wear(s.belt,'spine_01');s.xt.append(s.hat)
    def put(s,x,y,yaw=0,z=0,pitch=0,lean=0,twist=0,look=(0,0),size=1):
        """z = height of what he stands on"""
        s.reset();s.arm.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Scale(s.k*size,4)@Matrix.Translation((0,0,.835));s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3()
        for n,f,g in(('spine_01',.4,.4),('spine_02',.35,.35),('spine_03',.25,.25)):s.rot(n,x=lean*f,z=twist*g)
        s.rot('neck_01',x=look[1]*.4-lean*.35,z=look[0]*.4);s.rot('head',x=look[1]*.6-lean*.45,z=look[0]*.6);s.sides();return s
    def _up(s,h):s.arm.matrix_world=Matrix.Translation((0,0,h*s.arm.matrix_world.to_scale().x/.36))@s.arm.matrix_world;s.inv=s.arm.matrix_world.inverted()
    def sides(s):
        for k,g in(('l',1),('r',-1)):s.reach(k,(.40*g,-.06,-.02),pole=(g,.9,0),hand=(.05*g,-.2,-1));s.curl(k,25)
    def run(s,ph,arms=True):
        """ph in radians; at speed v m/s use ph=v*t*7.5"""
        a=math.sin(ph);b=math.cos(ph)
        for k,q in(('l',1),('r',-1)):
            s.rot('thigh_'+k,x=-12-42*a*q);s.rot('calf_'+k,x=22+38*max(0,b*q)*1.4)
            if arms:u=-(35*a*q);s.aim('upperarm_'+k,(.35*q,math.sin(math.radians(u))*-1,-.8));s.aim('lowerarm_'+k,(.05*q,-.9,-.05+.4*math.sin(math.radians(-u))));s.R.pop('hand_'+k,None);s.curl(k,45)
        s.rot('spine_01',x=14,z=6*a);s.rot('head',x=-8);s._up(abs(b)*.035)
    def carry(s,ph=None):
        """arms hold something in front of the belly; running when ph is given"""
        if ph is not None:s.run(ph,False)
        s.rot('spine_01',x=2);s.rot('spine_02',x=-6)
        for k,q in(('l',1),('r',-1)):s.reach(k,Vector((.20*q,-.52,.20)),pole=(q,.3,-.8),hand=(-.25*q,-.9,.3));s.curl(k,30)
    def chew(s,t,seed=0):
        """both hands at the mouth, nibbling. returns 0..1, the bite: use face jawOpen=.25+.55*it"""
        a=.5+.5*math.sin(t*9+seed);s.rot('spine_02',x=6+5*a);s.rot('neck_01',x=8*a);h=s.pos('head')+s.glob('head')@Vector((0,-.21,.055*s.hs))
        for k,q in(('l',1),('r',-1)):s.reach(k,h+Vector((.07*q,-.06-.05*(1-a),-.05-.05*(1-a))),pole=(q,.3,-.8),hand=(-.6*q,-.3,.6));s.curl(k,35)
        return a
    def sit(s):
        for k,q in(('l',1),('r',-1)):s.rot('thigh_'+k,x=-88,y=-12*q);s.rot('calf_'+k,x=70)
        s._up(-.29)
    def mouth(s):return s.arm.matrix_world@(s.pos('head')+s.glob('head')@Vector((0,-.21,.055*s.hs)))
    def apply(s,face={},scale={}):
        f=dict(cheekSquintLeft=.4,cheekSquintRight=.4,browInnerUp=.3);f.update(face);super().apply(f,{'head':s.hs,**scale})
    def fix(s):s.hat.matrix_world=s.arm.matrix_world@s._hm()
    def _hm(s):return Matrix.Translation(s.pos('head'))@s.glob('head').to_4x4()@Matrix.Scale(s.hs,4)@Matrix.Translation(-s.head['head'])
class Gnomes:
    """Cheap crowd: n objects sharing simplified meshes that are posed once per pose and phase. A few bodies, seven hat and shirt colours, random sizes.
    set(i,x,y,yaw,z=0,pose='run',ph=0,sheet=0): pose 'run' and 'carry' take ph=metres*7.5 (radians), 'chew' takes ph=t*9+i, 'stand' ph=t (looks around).
    sheet 0..1 puts an A4 sheet in his hands (carry, chew), smaller as it is eaten. clear() first in every frame, then set() the ones you need.
    grip(i), mouth(i): world points to hang other things on"""
    N=dict(run=10,carry=10,chew=8,stand=6)
    def __init__(s,n=40,bodies=3,seed=5):
        s.n=n;s.src=[];s.cache={};r=random.Random(seed)
        for b in range(bodies):
            g=Gnome(b);s.src.append((g,s._flat(g)))
        sm=[];hm=[]
        for j,(a,b) in enumerate(_GT):
            m=s.src[0][0].skirt.data.materials[0].copy();x=[q for q in m.node_tree.nodes if q.type=='MIX'][0];x.inputs[7].default_value=(*a,1);sm.append(m);hm.append(mat('feltc%d'%j,color=b,rough=.95,sheen=.4,bump=.5,bumpscale=70))
        me=bpy.data.meshes.new('a4');me.from_pydata([((i/6-.5)*.21,0,(j/6-1)*.297) for j in range(7) for i in range(7)],[],[(j*7+i,j*7+i+1,j*7+i+8,j*7+i+7) for j in range(6) for i in range(6)]);co=np.array([v.co for v in me.vertices]);co[:,1]=.018*np.sin(co[:,0]*30)*(-co[:,2]/.3)+.35*co[:,2]**2;me.vertices.foreach_set('co',co.astype(np.float32).ravel());me.shade_smooth();me.materials.append(mat('a4',color=(.74,.73,.69),rough=.8));s.ob=[];s.pp=[];s.info=[]
        for i in range(n):
            b=r.randrange(bodies);f=s.src[b][1];o=bpy.data.objects.new('gnome',s._mesh(b,'stand',0)[0]);sc().objects.link(o);k=r.randrange(len(_GT))
            for q in f['shirt']:o.material_slots[q].link='OBJECT';o.material_slots[q].material=sm[k]
            for q in f['hat']:o.material_slots[q].link='OBJECT';o.material_slots[q].material=hm[(k+r.randrange(3))%len(hm)]
            s.ob.append(o);s.info.append((b,r.uniform(.92,1.08),r.random()));p=bpy.data.objects.new('gsheet',me);sc().objects.link(p);s.pp.append(p)
        for g,f in s.src:g.show(False);g.arm.hide_render=True
        s.at=[None]*n;s.clear()
    @staticmethod
    def _flat(g):
        """one simplified mesh of everything the gnome is made of: points with bone weights, faces, uv, material numbers"""
        V=[];W_=[];F_=[];U=[];M=[];D=[];mats=[];b0=0;zn=g.head['neck_01'].z;NBn=len(g.order);shirt=[];hat=[]
        for nm,o in [*g.objs.items(),('hat',g.hat),('skirt',g.skirt),('belt',g.belt)]:
            me=o.data;nv=len(me.vertices);co=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);rigid=nm in('hat','skirt','belt')
            if rigid or nm in('low-poly','eyebrow001','teeth_front'):lab=np.arange(nv)
            else:
                hz=(co[:,2]>zn-.02)|(abs(co[:,0])>abs(g.head['hand_l'].x)-.01);sz=np.where(hz,.0095,.019);key=np.c_[np.floor(co/sz[:,None]),hz];_,lab=np.unique(key,axis=0,return_inverse=True);lab=lab.ravel()
            k=lab.max()+1;cn=np.bincount(lab,minlength=k);C=np.stack([np.bincount(lab,co[:,a],k)/cn for a in range(3)],1);me.calc_loop_triangles();T=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',T);Lp=np.empty(len(T),int);me.loop_triangles.foreach_get('loops',Lp);T=lab[T].reshape(-1,3);ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])
            uv=np.zeros((len(me.loops),2),np.float32)
            if me.uv_layers:u=np.empty(len(me.loops)*2,np.float32);me.uv_layers[0].data.foreach_get('uv',u);uv=u.reshape(-1,2)
            w=np.zeros((nv,NBn),np.float32)
            if rigid:w[:,g.order.index('head' if nm=='hat' else 'spine_01')]=1
            else:
                ix=[g.order.index(q.name) for q in o.vertex_groups]
                for v in me.vertices:
                    for e in v.groups:w[v.index,ix[e.group]]+=e.weight
            w=np.stack([np.bincount(lab,w[:,a],k) if w[:,a].any() else np.zeros(k) for a in range(NBn)],1);w/=w.sum(1)[:,None]+1e-9
            d={}
            if me.shape_keys:
                for q in('jawOpen','browInnerUp','cheekSquintLeft','cheekSquintRight'):
                    kb=me.shape_keys.key_blocks.get(q)
                    if kb:x=np.empty(nv*3,np.float32);kb.data.foreach_get('co',x);x=x.reshape(-1,3)-co;d[q]=np.stack([np.bincount(lab,x[:,a],k)/cn for a in range(3)],1)
            i=len(mats);mats.append(me.materials[0]);shirt+=[i] if nm in('skirt','elvs_crude_t-shirt_male') else [];hat+=[i] if nm=='hat' else []
            V.append(C);W_.append(w);F_.append(T[ok]+b0);U.append(uv[Lp].reshape(-1,3,2)[ok]);M+=[i]*int(ok.sum());D.append(d);b0+=k
        n=b0;dd={}
        for q in('jawOpen','browInnerUp','cheekSquintLeft','cheekSquintRight'):dd[q]=np.vstack([d.get(q,np.zeros((len(v),3))) for d,v in zip(D,V)])
        me=bpy.data.meshes.new('gnomec');me.from_pydata(np.vstack(V).tolist(),[],np.vstack(F_).tolist());me.shade_smooth();me.uv_layers.new().data.foreach_set('uv',np.vstack(U).astype(np.float32).ravel());me.polygons.foreach_set('material_index',M)
        for m in mats:me.materials.append(m)
        W_=np.vstack(W_);use=np.where(W_.max(0)>1e-4)[0];return dict(V=np.vstack(V),W=W_[:,use],use=use,D=dd,me=me,shirt=shirt,hat=hat,tris=len(M))
    def _mesh(s,b,pose,i):
        """(mesh, grip, mouth) of body b in a pose, feet at the origin, facing -Y"""
        q=(b,pose,i)
        if q in s.cache:return s.cache[q]
        g,f=s.src[b];n=s.N[pose];ph=2*math.pi*i/n;g.put(0,0);jaw=.12;tn=i%2
        if pose=='run':g.run(ph);jaw=.5+.3*math.sin(ph*2)
        elif pose=='carry':g.carry(ph);jaw=.25
        elif pose=='chew':jaw=.2+.55*g.chew(ph/9)
        else:g.rot('neck_01',z=14*math.sin(ph),x=3);g.rot('head',z=16*math.sin(ph),x=5*math.cos(ph));g.rot('spine_02',x=1.5*math.sin(ph))
        V=f['V']+f['D']['jawOpen']*jaw+f['D']['browInnerUp']*.3+(f['D']['cheekSquintLeft']+f['D']['cheekSquintRight'])*.4;P=np.zeros_like(V);A_=np.array(g.arm.matrix_world);kids=set()
        for a in g.order:
            if a=='head' or g.par[a] in kids:kids.add(a)
        H=g._hm();hp=g.pos('head')
        for w,a in zip(f['W'].T,f['use']):
            nm=g.order[a];m=Matrix.Translation(g.pos(nm))@g.glob(nm).to_4x4()@Matrix.Translation(-g.head[nm])
            if nm in kids:m=Matrix.Translation(hp)@Matrix.Scale(g.hs,4)@Matrix.Translation(-hp)@m
            m=np.array(m);k=w>1e-5;P[k]+=w[k,None]*(V[k]@m[:3,:3].T+m[:3,3])
        P=P@A_[:3,:3].T+A_[:3,3];me=f['me'].copy();me.vertices.foreach_set('co',P.astype(np.float32).ravel());me.update();s.cache[q]=(me,(g.grip('l')+g.grip('r'))/2,g.mouth());return s.cache[q]
    def clear(s):
        for o in s.ob+s.pp:o.hide_render=True
        s.at=[None]*s.n
    def set(s,i,x,y,yaw=0,z=0,pose='run',ph=0,sheet=0,size=1,tilt=0):
        b,k,u=s.info[i];n=s.N[pose];me,g,m=s._mesh(b,pose,int(round((ph+(u*6.283 if pose=='stand' else 0))/(2*math.pi)*n))%n);o=s.ob[i]
        if o.data is not me:o.data=me
        o.hide_render=False;o.matrix_world=M_=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(tilt),4,'X')@Matrix.Scale(k*size,4);s.at[i]=(M_,g,m);p=s.pp[i];p.hide_render=sheet<=.02
        if sheet>.02:q=M_@(g if pose!='chew' else (g+m)/2);p.matrix_world=Matrix.Translation(q)@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(-.35 if pose=='carry' else -1.38,4,'X')@Matrix.Rotation(.25*math.sin(i*5+ph*.3),4,'Y')@Matrix.Diagonal((.35+.65*sheet,1,sheet,1))@Matrix.Translation((0,0,.03) if pose=='chew' else (0,-.045,.13))
        return o
    def grip(s,i):M_,g,m=s.at[i];return M_@g
    def mouth(s,i):M_,g,m=s.at[i];return M_@m
    def stream(s,routes,t,speed=3.3,gap=.23,first=0,count=None,pose='run',sheet=0,ground=None,width=.35):
        """run in a stream along routes (lists of floor points, dealt out in turn), one starting every gap seconds from t=0; they stand still nowhere: hidden before the start and after the end.
        ground(x,y) may return the height to run over (someone's tail, steps). returns [(i, metres run, route length)] of those visible"""
        o=[];s._r=getattr(s,'_r',{})
        for j,i in enumerate(range(first,min(s.n,first+(count or s.n)))):
            r=routes[j%len(routes)];key=tuple(map(tuple,r))
            if key not in s._r:s._r[key]=_spl([(*p,0) if len(p)==2 else p for p in r],.02)
            C,L=s._r[key];b,k,u=s.info[i];d=(t-j*gap)*speed*(.92+.16*u)
            if not 0<d<L:continue
            q=_along(C,L,np.array([d,d-.06,min(L,d+.06)]));f=q[2]-q[1];n=math.hypot(f[0],f[1])+1e-9;w=(u*7%1-.5)*2*width;x=q[0][0]-f[1]/n*w;y=q[0][1]+f[0]/n*w;z=q[0][2]+(ground(x,y) if ground else 0)
            s.set(i,x,y,_dg(math.atan2(f[0],-f[1])),z,pose,d*7.5+i,sheet);o.append((i,d,L))
        return o

# ---------------------------------------------------------------- the Notary, Spaghetti Hands
def _pastam():
    m=mat('pasta',color=(.8,.5,.17),rough=.32,coat=.5);nt=m.node_tree;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='sauce';r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.80,.50,.17,1);e[0].position=.45;e[1].color=(.42,.035,.008,1);e[1].position=.62;nt.links.new(a.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);return m
class _Pasta:
    """strands of one hand: five fingers of nf strands. Shape is computed from the pose and t alone, no simulation"""
    FI=('index','middle','ring','pinky','thumb');K=30;SD=7
    def __init__(s,m,seed,nf=8):
        s.nf=nf;s.n=n=5*nf;K,S=s.K,s.SD;r=s.r=np.random.default_rng(seed);j=np.arange(S);f=[]
        for q in range(n):
            b=q*K*S;f+=[(b+i*S+a,b+i*S+(a+1)%S,b+(i+1)*S+(a+1)%S,b+(i+1)*S+a) for i in range(K-1) for a in range(S)]+[tuple(b+(K-1)*S+a for a in range(S))]
        s.o=new('pasta',np.zeros((n*K*S,3)),f,m,True);at=s.o.data.attributes.new('sauce','FLOAT','POINT');u=np.linspace(0,1,K);ph=r.uniform(0,6.28,(n,3));v=np.stack([.5+.30*np.sin(u*9+ph[i,0])*np.sin(u*4+ph[i,1])+(.22 if r.random()<.22 else -.12)+.30*np.exp(-u*11) for i in range(n)]);at.data.foreach_set('value',np.repeat(v.ravel(),S).astype(np.float32))
        s.L=r.uniform(.23,.37,n);a=r.uniform(0,6.28,n);q=np.sqrt(r.uniform(0,1,n));s.off=np.c_[np.cos(a)*q,np.sin(a)*q];s.sp=r.normal(0,1,(n,3));s.ph=ph;s.lay=r.integers(0,3,n);s.P=None
    def set(s,J,kf,g,t,floor,swing,full,wr):
        """J (5,4,3) world joints of the fingers, kf softness per finger, g wrist frame"""
        nf=s.nf;n=s.n;K=s.K;F_=np.repeat(np.arange(5),nf);k=kf[F_];s.o.hide_render=not(k>.18).any()
        if s.o.hide_render:return
        sm=_smoo;m=sm(.40,1,k)[:,None];J=J.copy();C=J[F_];seg=np.linalg.norm(np.diff(C,axis=1),axis=2);cum=np.c_[np.zeros(n),np.cumsum(seg,1)];fl=cum[:,-1];L=fl*(1-m[:,0])*1.02+s.L*m[:,0];u=np.linspace(0,1,K);w0,wx,wy,wd=wr
        d0=C[:,1]-C[:,0];d0/=np.linalg.norm(d0,axis=1)[:,None];sd=np.cross(d0,wy);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;up=np.cross(sd,d0)
        rad=.0045+.0045*m[:,0];O=sd*(s.off[:,:1]*rad[:,None])+up*(s.off[:,1:]*rad[:,None]);base=C[:,0]+O-d0*.006
        if full>0:b2=w0+wx*s.off[:,:1]*.027+wy*s.off[:,1:]*.019-wd*.03;base=base*(1-full)+b2*full;d0=d0*(1-full)+wd*full
        # along the finger bones
        A_=np.zeros((n,K,3))
        for i in range(n):
            x=u*L[i];q=np.stack([np.interp(x,cum[i],C[i,:,a]) for a in range(3)],1);ex=np.maximum(0,x-fl[i]);e=C[i,3]-C[i,2];A_[i]=q+O[i]*(1-.45*np.minimum(1,x/fl[i]))[:,None]+ex[:,None]*e/(np.linalg.norm(e)+1e-9)
        # hanging
        H=np.zeros((n,K,3));p=base.copy();d=d0+s.sp*.16;d/=np.linalg.norm(d,axis=1)[:,None];st=L/(K-1);gz=np.array([0,0,-1.])+np.asarray(swing,float)
        for i in range(K):
            H[:,i]=p;f=i/K;gg=gz+np.c_[np.sin(t*2.3+s.ph[:,0]+f*3),np.cos(t*1.9+s.ph[:,1]+f*3),np.zeros(n)]*.10*f+s.sp*[.10,.10,0]+np.c_[np.sin(f*13+s.ph[:,1]),np.sin(f*11+s.ph[:,2]),np.zeros(n)]*.38;d=d*.80+gg*.26;d/=np.linalg.norm(d,axis=1)[:,None]
            if floor is not None:
                zf=floor+.0033*(1+1.7*s.lay);lo=(p[:,2]+d[:,2]*st<zf)
                if lo.any():
                    a=(.35*np.sin(s.ph[:,2])+.25)*np.sign(s.sp[:,0]);dx=d[:,0]+s.sp[:,0]*.05;dy=d[:,1]+s.sp[:,1]*.05;x_=dx*np.cos(a)-dy*np.sin(a);y_=dx*np.sin(a)+dy*np.cos(a);nn=np.hypot(x_,y_)+1e-9;d[lo]=np.c_[x_/nn,y_/nn,np.zeros(n)][lo];p[lo,2]+=(zf-p[:,2])[lo]*.7
            p=p+d*st[:,None]
        P=A_*(1-m[:,:,None])+H*m[:,:,None];s.P=P;R_=.0031*sm(.18,.42,k)*(1+.12*m[:,0]);T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9;x=np.cross(T,[.31,.52,.79]);x/=np.linalg.norm(x,axis=2,keepdims=True)+1e-9;y=np.cross(T,x);a=np.arange(s.SD)*2*np.pi/s.SD;rr=np.repeat(R_[:,None],K,1);rr[:,-1]*=.45
        co=P[:,:,None]+(x[:,:,None]*np.cos(a)[None,None,:,None]+y[:,:,None]*np.sin(a)[None,None,:,None])*rr[:,:,None,None];s.o.data.vertices.foreach_set('co',co.astype(np.float32).ravel());s.o.data.update()
class Stamp:
    """Rubber stamp, about 11 cm. Origin in the middle of the rubber face, handle along +z. put(p,axis,roll) or matrix(M)"""
    def __init__(s):
        s.e=_emp('stamp');w=noise_mat('stwood',(.30,.13,.05),(.20,.075,.028),30,.32,.05,coat=.5);k=mat('stblk',color=(.02,.02,.022),rough=.4);b=_bev(box('stb',-.034,.034,-.020,.020,.004,.022,w),.003);u=box('str',-.031,.031,-.017,.017,0,.004,mat('strub',color=(.36,.03,.03),rough=.7));f=_lathe('stf',[(.022,.0),(.022,.014),(.026,.015),(.029,.011)],mat('stbr',color=(.72,.48,.18),rough=.25,metal=1),32)
        h=_lathe('sth',[(.028,.0),(.028,.0095),(.040,.0075),(.058,.0080),(.070,.0125),(.084,.0170),(.096,.0165),(.104,.0115),(.108,.0045),(.1085,0)],w,32);s.ob=[b,u,f,h]
        for o in s.ob:o.parent=s.e
    def matrix(s,M):s.e.matrix_world=M
    def put(s,p,axis=(0,0,1),roll=0):s.e.matrix_world=Matrix.Translation(Vector(p))@Vector(axis).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(D2(roll),4,'Z')
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
class Notary(Cast):
    """Grey-blue polo shirt, wool trousers, real hands whose fingers can go soft into spaghetti: noodle(k)"""
    FO=dict(index=0,middle=1,ring=2,pinky=3,thumb=4)
    def __init__(s,more={}):
        super().__init__('notary',dict(gender=1,age=.62,muscle=.5,weight=.6,race=dict(caucasian=1,african=0,asian=0)),face=dict(noseSize=.3,noseLength=.3,chinWidth=.2,headWidth=.15),
          items={'namuhekam_male_polo_shirt':dict(tint=(.62,.68,.74),rough=.85,sheen=.15,bump=.3,bumpscale=901),'toigo_wool_pants':dict(tint=(1,.86,.66),gain=2,rough=.9,bump=.3,bumpscale=901),'low-poly':dict(rough=.08,coat=.6),'eyelashes01':{},'eyebrow009':{},'short02':dict(tint=(.8,.8,.8),rough=.5),'teeth_front':dict(rough=.2),'tongue01':dict(rough=.35),'shoes01':dict(rough=.5),**more})
        s.init();m=_pastam();s.pa={'l':_Pasta(m,1),'r':_Pasta(m,2)};s.xt=[p.o for p in s.pa.values()];s.nk={'l':0,'r':0};s.nkw=dict(t=0,floor=None,swing=(0,0,0),full=False);s.bl={};s.teeth=None
        v=np.array([v.co for v in s.objs['teeth_front'].data.vertices]);s.mo=Vector((0,v[:,1].min(),(v[:,2].max()+v[:,2].min())/2))
    def noodle(s,k=0,side='lr',t=0,floor=None,swing=(0,0,0),full=False):
        """how far the fingers have gone, 0 real .. 1 all spaghetti; stays until changed. The index goes first (k about 0.05-0.35), the thumb last. Different values per hand: noodle(.3,'r').
        t makes them sway, floor = world height they pile up on, swing = world vector that pushes them (use minus the hand's acceleration / 10). full=True: the whole hand is gone, sauce at the wrist, as in his own film"""
        for q in side:s.nk[q]=k
        s.nkw=dict(t=t,floor=floor,swing=swing,full=full);return s
    def strand(s,k,u,j=None):
        """world point at fraction u (0 finger .. 1 end) down the middle of a hand's noodles, after apply(); j 0..4 for one finger"""
        P=s.pa[k].P;nf=s.pa[k].nf;P=P if j is None else P[j*nf:(j+1)*nf];x=u*(P.shape[1]-1);i=min(int(x),P.shape[1]-2);q=P.mean(0);return Vector(q[i]*(1-x+i)+q[i+1]*(x-i))
    def bite(s,stamp=None,out=.0):
        """hold a Stamp in his teeth from now on (None lets go), rubber face forward. stamp.e.matrix_world.translation is the middle of the rubber face"""
        s.teeth=stamp;s.out=out
    def grab(s,k,stamp,p,axis=(0,0,1),roll=0,d=None,**kw):
        """put the stamp with its rubber face at world point p and hold it by the handle with hand k"""
        a=Vector(axis).normalized();stamp.put(p,a,roll);w=s.arm.matrix_world.to_3x3()@Vector((0,-1,0))
        return s.hold(k,Vector(p)+a*.080+w*-.004,d=d or tuple(w*.4-a),**{**dict(curl=40,thumb=20,tw=60 if k=='l' else -60),**kw})
    def apply(s,face={},scale={}):
        keep=dict(s.R);sc_=dict(scale);g=s.ri@Vector((0,0,-1));KF={}
        for k in 'lr':
            K=s.nk[k];kf=np.array([max(0,min(1,(K-.15*s.FO[f])/.40)) for f in _Pasta.FI]);KF[k]=kf
            for f,q in zip(_Pasta.FI,kf):
                if q<=0:continue
                e=float(_smoo(0,.7,q))
                for j,w in((1,.30),(2,.55),(3,.75)):
                    b=f'{f}_0{j}_{k}';G=s.glob(b);d=(G@(s.tail[b]-s.head[b])).normalized();n=(d*(1-w*e)+g*(w*e)).normalized();s.R[b]=s.glob(s.par[b]).inverted()@d.rotation_difference(n).to_matrix()@G
                sc_[f'{f}_01_{k}']=1-.97*float(_smoo(.38,.78,q))
            if s.nkw['full'] and K>0:sc_['hand_'+k]=1-.98*float(_smoo(.3,.9,K))
        f=dict(face)
        if s.teeth:f['jawOpen']=max(.30,f.get('jawOpen',0));f['mouthPressLeft']=f['mouthPressRight']=0
        super().apply(f,sc_);M_=s.arm.matrix_world
        for k in 'lr':
            J_=np.array([[M_@s.pos(f'{f}_01_{k}'),M_@s.pos(f'{f}_02_{k}'),M_@s.pos(f'{f}_03_{k}'),M_@s.pos(f'{f}_03_{k}',True)] for f in _Pasta.FI]);w=M_@s.pos('hand_'+k);wd=(w-M_@s.pos('lowerarm_'+k)).normalized();wy=(M_.to_3x3()@s.glob('hand_'+k)@Vector((0,1,0)));wx=wd.cross(wy).normalized();wy=wx.cross(wd);fu=float(_smoo(.2,.9,s.nk[k])) if s.nkw['full'] else 0
            s.pa[k].set(J_,KF[k],None,s.nkw['t'],s.nkw['floor'],s.nkw['swing'],fu,[np.array(q) for q in(w,wx,wy,wd)])
            if fu>0 or k in s.bl:
                if k not in s.bl:s.bl[k]=s._blob();s.xt.append(s.bl[k])
                s.bl[k].hide_render=fu<=0 or not s.vis;s.bl[k].matrix_world=Matrix.Translation(w-wd*.004)@wd.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(max(.01,fu),4)
        if not s.vis:
            for p in s.pa.values():p.o.hide_render=True
        if s.teeth:s.teeth.matrix(s.bmat('head')@Matrix.Translation(s.mo+Vector((0,-.064-s.out,-.0075)))@Matrix.Rotation(D2(-90),4,'X')@Matrix.Translation((0,0,0)))
        s.R=keep
    def butt(s,x,y,yaw,z,k=1):
        """headbutt with the stamp in his teeth: k=0 upright .. 1 rubber flat on a table of height z. Replaces put(); call bite() before, apply() after. Returns the world point the stamp hits: lay the form there"""
        key=round(z,3);s._bt=getattr(s,'_bt',{});T=s.mo+Vector((0,-.064-s.out,-.0075))
        def pose(L,u):s.put(x,y,yaw,lean=L*u,look=(0,min(75,90-.2*L)*u));return s.bmat('head')@T
        if key not in s._bt:
            a,b=20,125
            for _ in range(18):m=(a+b)/2;a,b=(m,b) if pose(m,1).z>z else (a,m)
            s._bt[key]=(a+b)/2
        h=pose(s._bt[key],1).copy()
        if k!=1:pose(s._bt[key],k)
        for q,g in(('l',1),('r',-1)):s.reach(q,(.30*g,.05,s.pz+.02),pole=(g,.9,.2));s.curl(q,30)
        h.z=z;return h
    def _blob(s):
        import bmesh
        b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=4,radius=1);ph=np.random.default_rng(3).uniform(0,6,(5,4))
        for v in b.verts:c=v.co;n=1+sum(.07*math.sin(6*(c.x*math.cos(a)+c.y*math.sin(a))+q)*math.sin(5*c.z+d) for a,q,d,_ in ph);v.co=(c.x*.024*n,c.y*.030*n,c.z*.036*n)
        me=bpy.data.meshes.new('blob');b.to_mesh(me);b.free();me.shade_smooth();me.materials.append(mat('wsauce',color=(.36,.022,.006),rough=.22,coat=.8,bump=.5,bumpscale=160));o=bpy.data.objects.new('blob',me);sc().objects.link(o);return o
    def show(s,on=True):
        super().show(on)
        if s.teeth:s.teeth.show(on)

# ---------------------------------------------------------------- the news anchor
def _flag():
    im=Image.new('RGB',(256,256),(20,32,58));d=ImageDraw.Draw(im);d.rectangle((0,206,256,226),fill=(176,34,28));d.text((128,104),'8',font=_ifont(_FB,190),fill=(236,236,232),anchor='mm');return im
class Mic:
    """hand microphone with a Channel 8 cube. Origin where the hand holds it, head along +z"""
    def __init__(s):
        s.e=_emp('mic');k=mat('micblk',color=(.018,.018,.02),rough=.4);a=_lathe('micb',[(-.105,0),(-.105,.010),(-.10,.0115),(.045,.0145),(.062,.0165),(.066,.0165),(.066,.012)],k,28);b=_lathe('mich',[(.066,.0155),(.074,.021),(.092,.0245),(.108,.022),(.120,.013),(.124,0)],mat('micf',color=(.03,.03,.033),rough=.95,bump=.8,bumpscale=350),28);f=mat('mflag',_tex('flag.png',_flag),rough=.35,coat=.3);h=.023;z0,z1=.021,.065;vs=[];fs=[];uv=[]
        for i in range(4):
            c=[(-h,-h),(h,-h),(h,h),(-h,h)];p,q=c[i],c[(i+1)%4];n=len(vs);vs+=[(*p,z0),(*q,z0),(*q,z1),(*p,z1)];fs.append((n,n+1,n+2,n+3));uv+=[(0,0),(1,0),(1,1),(0,1)]
        c=new('micc',vs,fs,f,uv=uv);t=box('mict',-h*.97,h*.97,-h*.97,h*.97,z0+.0005,z1-.0005,mat('mnavy',color=(.007,.014,.04),rough=.4));s.ob=[a,b,c,t]
        for o in s.ob:o.parent=s.e
    def matrix(s,M):s.e.matrix_world=M
    def put(s,p,axis=(0,0,1),roll=0):s.e.matrix_world=Matrix.Translation(Vector(p))@Vector(axis).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(D2(roll),4,'Z')
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
class Anchor(Cast):
    """News anchor in his grey suit with a hand microphone"""
    def __init__(s):
        super().__init__('anchor',dict(gender=1,age=.68,muscle=.5,weight=.55,race=dict(caucasian=0,african=1,asian=0)),face=dict(chinWidth=.4,headWidth=.1),
          items={'male_elegantsuit01':dict(rough=.8,gain=1.15,bump=.2,bumpscale=901),'low-poly':dict(rough=.08,coat=.6),'eyelashes01':{},'eyebrow009':dict(tint=(.5,.5,.5)),'short02':dict(rough=.45),'teeth_front':dict(rough=.2),'tongue01':dict(rough=.35),'shoes01':dict(rough=.3,tint=(.3,.25,.22))},skin='skin_middleage_african_male.jpg',eyes='brown')
        _hsv(s.objs['short02'].data.materials[0],.2,.55);s.init();s.mic=Mic();s.hk='r';s.xt=[];v=np.array([v.co for v in s.objs['teeth_front'].data.vertices]);s.mo=Vector((0,v[:,1].min()-.012,(v[:,2].max()+v[:,2].min())/2));s.lying=False
    TH=-15
    def holds(s,k='r'):s.hk=k
    def put(s,*a,**kw):s.lying=False;super().put(*a,**kw);return s
    def mouth(s):return s.bmat('head')@s.mo
    def report(s,k='r',gap=.06,up=0):
        """microphone at the mouth, the other arm at his side. up lowers (-) or lifts it, metres"""
        s.hk=k;g=1 if k=='l' else -1;o='l' if k=='r' else 'r';s.reach(o,(-.31*g,-.05,s.pz-.02),pole=(-g,.9,0),hand=(-.05*g,-.2,-1));s.curl(o,22);s._to(k,s.mouth()+s.arm.matrix_world.to_3x3()@Vector((.02*g,-gap,-.02+up)),g);return s
    def _to(s,k,tip,g):
        """fist so that the head of the mic arrives at tip"""
        R_=s.arm.matrix_world.to_3x3();ax=(R_@Vector((-.12*g,.42,.88))).normalized();s.maxis=ax;p=tip-ax*.118;d=R_@Vector((-.62*g,-.42,.38));q=p.copy()
        for _ in range(5):s.hand(k,q,d=d,tw=0,pole=(g*.5,.2,-1),curl=62,thumb=s.TH);c=s._palm(k);q=q+(p-c)
    def _palm(s,k):
        M_=s.arm.matrix_world;f=[s.pos(f'{n}_02_{k}',True) for n in('index','middle','ring')];a=s.pos('middle_01_'+k);return M_@((f[0]+f[1]+f[2])/3*.55+a*.45)
    def lie(s,x,y,yaw=0,z=0,look=(0,0),k='r',up=0,t=0):
        """face down on the floor on his elbows, head up, microphone in hand k. (x,y) = under his chest"""
        s.reset();R_=Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(90),4,'X');s.lying=True;ch=s.head['spine_03'];b=1.0*math.sin(t*1.5)
        front=s.V[(abs(s.V[:,2]-s.head['pelvis'].z)<.10)&(abs(s.V[:,0])<.15)][:,1].min()-.02;c=Vector((0,front,ch.z));s.arm.matrix_world=Matrix.Translation((x,y,z))@R_@Matrix.Translation(-c);s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3()
        s.rot('spine_01',x=-9);s.rot('spine_02',x=-13+b);s.rot('spine_03',x=-13);s.rot('neck_01',x=-24+look[1]*.4,y=-look[0]*.35,z=look[0]*.15);s.rot('head',x=-30+look[1]*.6,y=-look[0]*.35,z=look[0]*.25)
        for q,g in(('l',1),('r',-1)):s.rot('thigh_'+q,x=-7,y=-4*g);s.rot('calf_'+q,x=1);s.rot('foot_'+q,x=48,z=-12*g)
        F_=lambda a,b_,c_:Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Vector((a,b_,c_));s.hk=k
        for q,g in(('l',1),('r',-1)):
            if q!=k:s.hand(q,F_(.13*g,-.42,.045),d=Matrix.Rotation(D2(yaw),3,'Z')@Vector((-.75*g,-.65,-.05)),pole=s.ri@(Matrix.Rotation(D2(yaw),3,'Z')@Vector((g*.8,.1,-1))),curl=14)
        g=1 if k=='l' else -1;W3=Matrix.Rotation(D2(yaw),3,'Z');tip=s.mouth()+W3@Vector((.01*g,-.055,-.035+up));ax=(W3@Vector((-.10*g,.35,.93))).normalized();s.maxis=ax;p=tip-ax*.118;p.z=max(p.z,z+.075);q=p.copy();d=W3@Vector((-.70*g,-.60,.25))
        for _ in range(5):s.hand(k,q,d=d,pole=s.ri@(W3@Vector((g*.25,-.15,-1))),curl=62,thumb=s.TH);q=q+(p-s._palm(k))
        return s
    def brush(s,t,k='l'):
        """brush off the jacket with hand k (the other one lets the microphone hang)"""
        g=1 if k=='l' else -1;a=(t*1.6)%1;u=ss(0,.6,a)-ss(.6,1,a);s.sides();p=s.arm.matrix_world@Vector((.02*g-.05*g*u,-.215-.05*(1-u)*(a>.6)-.01*u,s.head['spine_03'].z+.12-.26*u));s.hand(k,p-s.arm.matrix_world.to_3x3()@Vector((-.09*g,0,.02)),d=s.arm.matrix_world.to_3x3()@Vector((-1*g,.05,-.25)),pole=(g,.1,-.5),curl=10);s.hk='r' if k=='l' else 'l';s.maxis=None;return s
    def fix(s):
        if not s.hk:return
        k=s.hk;M_=s.arm.matrix_world;ax=getattr(s,'maxis',None);G=M_.to_3x3()@s.glob('hand_'+k)
        i,p=s.head['index_01_'+k],s.head['pinky_01_'+k];ax=(G@(i-p)).normalized() if ax is None else ax;s.mic.put(s._palm(k),ax,roll=20)
    def show(s,on=True):super().show(on);s.mic.show(on)
