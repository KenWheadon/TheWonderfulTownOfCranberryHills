"""BEAR TRAP: the Gummy Bear Emporium at night, a cage, one gummy bear, and Dry Eye Eel. Two sets: 'trap' (the shop of gum.py with the trap in it) and 'think' (what they see when they close their eyes).
Everything that is not the guy moves in Live.tick, as a number or f(t):
  world: poster angle flap=f(t);  cage=height of the cage above the floor;  door=degrees open;  lock=1 on the door, 0 gone, or the second it falls off;  bait=second it is eaten (None: no bait, -1: eaten);
         jar=dict(at=, level=0..1, key=(x,y,z,turn) inside it) or None;  key=f(t,A,E) -> Matrix of the key, or None;  rope=1;  stool=1;  cushion bear colour
  shot eel=f(t,E,X) -> arguments of E.done(), after it has put his body somewhere (here: stand, dive, walk, neck)"""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, noir as N, v3 as V3, gum as GU, opinion as O, lips, dryeel
from base import box, lathe, mesh, tube, empty
from people import mat, prim, link
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); D2=math.radians; M_=O.M_; under,view=V3.under,V3.view
CX,CY=-1.35,-.75; CW=.60; CH=2.05; CEIL=5.0; HC=GU.HC; YB=GU.YB; CT=.98; JR,JH=.165,.36; BAIT=V((CX,-1.06,.72)); LOCK=V((CX+CW+.022,-1.285,1.06))
ev=lambda v,t,*a:v(t,*a) if callable(v) else v
ss=lambda a,b,x:smooth((x-a)/(b-a))
mixv=lambda a,b,u:V(a).lerp(V(b),u)
def pathv(k,t):
    """[(time, (x,y,z)),...] with soft stops"""
    if t<=k[0][0]: return V(k[0][1])
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<b: return V(p).lerp(V(q),smooth((t-a)/(b-a)))
    return V(k[-1][1])
# ------------------------------------------------------------------ things
def brass(): return M_('BrassC',(.80,.52,.14),.28,1.)
def cage():
    """a bird cage for somebody tall. Origin in the middle of its floor; the door is a second object, hinged at its back edge"""
    b=brass(); e=empty('cage'); d=empty('cdoor'); w=CW; r=.0125; n=5; hy=CY+w-.48-CY       # the door is the front three gaps of the +X side
    hy=.12
    for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)): under(tube([(sx*w,sy*w,0),(sx*w,sy*w,CH)],.019,b,12,'cb'),e)
    for i in range(1,n): u=-w+2*w*i/n; [under(tube(p,r,b,10,'cb'),e) for p in([(u,-w,0),(u,-w,CH)],[(u,w,0),(u,w,CH)],[(-w,u,0),(-w,u,CH)])]
    under(tube([(w,hy,0),(w,hy,CH)],.016,b,10,'cb'),e); under(tube([(w,hy+.24,0),(w,hy+.24,CH)],r,b,10,'cb'),e)
    for z in(.02,CH):
        q=[(w,-w),(w,w),(-w,w),(-w,-w),(w,-w)]; [under(box((min(a[0],c[0])-.018,min(a[1],c[1])-.018,z-.02),(max(a[0],c[0])+.018,max(a[1],c[1])+.018,z+.02),b,'cf',.004),e) for a,c in zip(q,q[1:])]
    for z in(.62,1.95): [under(box(lo,hi,b,'cf',.003),e) for lo,hi in(((-w,w-.010,z-.014),(w,w+.010,z+.014)),((-w-.010,-w,z-.014),(-w+.010,w,z+.014)),((w-.010,hy,z-.014),(w+.010,w,z+.014)),((-w,-w-.010,z-.014),(w,-w+.010,z+.014)))]
    for sx in(-1,1):
        for sy in(-1,1): under(tube([(sx*w*(1-u)**1.0,sy*w*(1-u)**1.0,CH+.42*sin(u*pi/2)) for u in np.linspace(0,1,9)],.013,b,10,'cd'),e)
    for i in range(1,n):
        u=-w+2*w*i/n
        for P in([(u*(1-k),-w*(1-k)) for k in np.linspace(0,1,9)],[(u*(1-k),w*(1-k)) for k in np.linspace(0,1,9)],[(w*(1-k),u*(1-k)) for k in np.linspace(0,1,9)],[(-w*(1-k),u*(1-k)) for k in np.linspace(0,1,9)]): under(tube([(x,y,CH+.42*sin(k*pi/2)) for (x,y),k in zip(P,np.linspace(0,1,9))],.009,b,8,'cd'),e)
    under(tube([(.055*sin(a),0,CH+.47-.055*cos(a)) for a in np.linspace(0,2*pi,25)],.010,b,8,'cr'),e)
    L=hy+w        # the door: from y=-w to y=hy
    for i in range(0,4): y=-i*L/3*.985-.012*(i==0)*0; under(tube([(0,y-.0,.05),(0,y,CH-.03)],.016 if i in(0,3) else r,b,10,'do'),d)
    for z in(.06,.62,1.06,CH-.05): under(box((-.009,-L*.985,z-.014),(.009,0,z+.014),b,'df',.003),d)
    under(d,e); d.location=(w,hy,0); d.rotation_mode='XYZ'; return e,d
def padlock():
    """hangs on the door; the keyhole looks at +X. Origin in the middle of its body"""
    e=empty('lock'); e.rotation_mode='QUATERNION'; b=M_('LockB',(.86,.58,.10),.25,1.); s=M_('LockS',(.72,.74,.78),.2,1.); k=M_('LockK',(.02,.015,.01),.6); under(box((-.020,-.052,-.060),(.022,.052,.045),b,'lb',.010),e)
    sh=under(tube([(0,-.034,.03),(0,-.034,.075)]+[(0,-.034*cos(a),.085+.034*sin(a)) for a in np.linspace(0,pi,11)]+[(0,.034,.075),(0,.034,.03)],.0085,s,10,'shackle'),e)
    o=prim('cyl',V((.022,0,-.002)),(.019,.019,.004),k,(0,pi/2,0)); under(o,e); under(box((.021,-.004,-.028),(.0245,.004,-.002),k,'kh'),e); return e,sh
def bigkey(s=1.):
    """points at -Y: the bow is at the origin, the bit 12 cm in front"""
    e=empty('key'); e.rotation_mode='QUATERNION'; b=M_('KeyB',(.93,.66,.16),.22,1.); under(tube([(.026*s*cos(a),.0+.026*s*sin(a),0) for a in np.linspace(0,2*pi,25)],.0068*s,b,10,'kb'),e); under(tube([(0,-.026*s,0),(0,-.135*s,0)],.0064*s,b,10,'ks'),e)
    for y,l in((-.128,.034),(-.110,.026)): under(box((-.003*s,(y-.006)*s,0),(.003*s,(y+.006)*s,l*s),b,'kt',.001),e)
    return e
_lv={}
def fill(level):
    k=round(level*8)
    if k not in _lv:
        r=random.Random(5); P=[]; z=.030
        while z<JH*.86*k/8:
            for ring,n in((.0,1),(.062,6),(.122,12)):
                for i in range(n): a=2*pi*i/n+z*37; P.append((ring*cos(a)+r.uniform(-.008,.008),ring*sin(a)+r.uniform(-.008,.008),z+r.uniform(-.008,.008)))
            z+=.040
        _lv[k]=GU.heap(None,P,.062,7) if P else None
    return _lv[k]
def bigjar():
    """the last jar: wide, open at the top"""
    e=empty('bigjar'); e.rotation_mode='QUATERNION'; under(lathe([(0,.0),(JR*.92,.0),(JR,.014),(JR*1.01,JH*.5),(JR,JH*.93),(JR*.97,JH)],GU.glass(),44,'jg',None,False),e); pk=mat('LidP',(.90,.20,.38),.35,Coat_Weight=.5); under(tube([(JR*.975*cos(a),JR*.975*sin(a),JH) for a in np.linspace(0,2*pi,49)],.0085,pk,10,'jr'),e)
    L=[]
    for k in range(9):
        me=fill(k/8)
        if me: o=under(link(bpy.data.objects.new('lvl%d'%k,me)),e); o['lvl']=k; L.append(o)
    return e,L
def pedestal(col):
    pk=mat('PedP',(.86,.25,.42),.4,Coat_Weight=.4); wh=mat('WhiteS',(.88,.84,.80),.4); x,y,_=BAIT; o=lathe([(0,0),(.155,0),(.155,.03),(.120,.05),(.108,.07),(.108,.56),(.125,.58),(.145,.60),(.145,.625),(0,.625)],pk,36,'ped',None,False); o.location=(x,y,0)
    c=prim('box',V((x,y,.665)),(.22,.22,.085),M_('CushR',(.55,.008,.02),.55,Sheen_Weight=.5),bevel=.035)
    for sx in(-1,1):
        for sy in(-1,1): prim('sph',V((x+sx*.108,y+sy*.108,.650)),(.026,.026,.026),brass())
    b=GU.onebear(col,.085); b.location=(x,y,.708); return b
def stoolo(at):
    st=M_('StoolM',(.60,.60,.62),.3,1.); pk=mat('PedP',(.86,.25,.42),.4,Coat_Weight=.4); x,y=at; o=lathe([(0,.60),(.17,.60),(.185,.615),(.185,.645),(.165,.665),(0,.668)],pk,36,'stool',None,False); o.location=(x,y,0)
    for i in range(4): a=pi/4+i*pi/2; tube([(x+.12*cos(a),y+.12*sin(a),.60),(x+.20*cos(a),y+.20*sin(a),0)],.012,st,10,'sl')
    tube([(x+.172*cos(a),y+.172*sin(a),.24) for a in np.linspace(0,2*pi,33)],.009,st,8,'sr')
STOOL=(.10,-1.62); SEAT=.668
# ------------------------------------------------------------------ the eel
LAY=lambda p,yaw=0,pitch=0,f=.33:V(p)-(Matrix.Rotation(D2(yaw),3,'Z')@Matrix.Rotation(D2(pitch),3,'X')@V((0,-f,0)))      # where his skull has to be for his nose to be at p
def eyaw(a,b): d=V(b)-V(a); return math.degrees(math.atan2(d.x,-d.y))
def stand(E,x=CX,y=-.60,yaw=0,lean=0,z=0.): E.put(x,y,yaw,z=z-E.floor,lean=lean); E.sides()
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=V(ank)-a;D=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=V(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.62,lift=.08,drop=.035,lean=4,amp=1,twist=5):
    """his walk from Blind Spot, on a flat floor: body at (x,y) after distance d along yaw"""
    ph=sin(2*pi*(d/(2*L)+.25));bz=-drop-.012*amp*cos(4*pi*d/(2*L));s.put(x,y,yaw,z=-s.floor+bz,lean=lean,twist=twist*ph*amp)
    for k,off,g in(('l',0,1),('r',.5,-1)):
        c=d/(2*L)+off;n=math.floor(c);u=c-n;D=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D+=2*L*q*q*(3-2*q);up=sin(pi*q);pt=32*sin(pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;D*=amp;up*=amp;an=s.head['foot_'+k];leg(s,k,(an.x,an.y-D,an.z+drop+lift*up+.05*max(0,pt)/26*amp),pt)
    for k,g in(('l',1),('r',-1)): q=ph*g*amp;s.reach(k,(.31*g,-.05-.17*q,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
def dive(E,u):
    """through the hole, feet last, and up on his feet. u 0..1; lands at y=1.55"""
    a=ss(0,.60,u) if u<.6 else 1.; b=ss(.56,1,u); y=mixv((0,4.45,0),(0,2.62,0),a).y-1.07*b; z=(1.45-.02)*(1-b)**1.0; p=90*(1-b); E.put(HC.x,y,0,z=z-E.floor*cos(D2(p)),pitch=p); 
    for k,g in(('l',1),('r',-1)): E.reach(k,(.20*g,-.16-.10*b,E.pz+.62-.62*b) if u<.62 else (.33*g,-.16,E.pz+.10*(1-b)),pole=(g,.9,0),hand=(.1*g,-.3,1-2*b)); E.curl(k,20)
def talk(shot,who='e'):
    vo=[k for k in shot.get('vo',[]) if k[0] in lips.TEXT and k[0][0]==who]
    def aa(t): v,l=lips.mouth(vo,t,who); return min(1,(v['aa']+.55*v['ee']+.5*v['oo'])*(.55+.6*l))*(1-.8*max(v['mm'],v['ff']))
    return aa
def blink(t,at): return max([0]+[max(0,1-abs(t-b)/.11) for b in at])
# ------------------------------------------------------------------ one tick a picture
class Cyl:
    def __init__(s,m,r=.011): s.o=prim('cyl',V((0,0,0)),(2*r,2*r,1),m); s.o.rotation_mode='QUATERNION'
    def put(s,a,b): a,b=V(a),V(b); d=b-a; s.o.matrix_world=Tr((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((*[s.o.get('r0',1.)]*2,d.length,1))
def show(e,on): [setattr(x,'hide_render',not on) for x in [e]+list(e.children_recursive)]
class Live:
    def __init__(s,shot,A):
        W=s.W=shot.get('world',{}); s.sh=shot; s.A=A; s.E=None; s.aa=talk(shot); s.cage,s.door=cage(); s.lock,s.sk=padlock(); s.key=bigkey(W.get('keysize',1.)); s.bait=pedestal(W.get('bait_col','yellow')); s.jar,s.lv=bigjar(); s.ropes=[]
        if W.get('rope',1): m=M_('Rope',(.62,.46,.26),.9); s.ropes=[Cyl(m) for _ in range(3)]; [s.wheel(p) for p in((CX,CY),(1.62,-.18))]
        if shot.get('eel'): s.E=dryeel.make(W.get('neck',1.)); 
    def wheel(s,p): prim('cyl',V((*p,CEIL-.25)),(.16,.16,.04),brass(),(pi/2,0,0)); tube([(*p,CEIL),(*p,CEIL-.25)],.02,M_('IronC',(.10,.10,.11),.5,1.),8,'pw')
    def tick(s,t):
        W=s.W; z=ev(W.get('cage',0.),t); s.cage.matrix_world=Tr((CX,CY,z))@R_(ev(W.get('swing',0.),t),'Y'); s.door.rotation_euler=(0,0,D2(ev(W.get('door',0.),t))); view(); E=s.E; d=None
        if E:
            d=s.sh['eel'](t,E,s); show_=d is not None
            for o in dryeel.parts(E): o.hide_render=not show_
            if show_: E.done(t,**{**dict(lid=.42),**d}); view()
        lk=W.get('lock',0); on=lk is not None and lk is not False and lk!=0
        if on and lk!=1 and t>lk:       # unlocked: the shackle jumps, then it drops
            u=t-lk; f=max(0,u-.22); q=max(.06,LOCK.z-4.9*f*f); s.lock.matrix_world=Tr((LOCK.x+.05*min(1,f*3),LOCK.y,z+q))@R_(-1.3*min(1,f*3),'Y'); s.sk.location.z=.020*ss(0,.06,u)
        else: s.lock.matrix_world=Tr(LOCK+V((0,0,z)))@R_(ev(W.get('lockturn',0.),t),'X'); s.sk.location.z=.020 if W.get('lockopen') else 0
        show(s.lock,bool(on)); b=W.get('bait',None); show(s.bait,b is not None and t<b)
        j=W.get('jar'); js=j is not None
        if js: j=ev(j,t); s.jar.matrix_world=Tr(j['at']) if not isinstance(j['at'],Matrix) and not callable(j['at']) else j['at'](t,s) if callable(j['at']) else j['at']; l=round(ev(j.get('level',1.),t)*8)
        show(s.jar,js)
        for o in s.lv: o.hide_render=not(js and o['lvl']==l)
        k=ev(W['key'],t,s) if W.get('key') is not None else None
        if k is not None: s.key.matrix_world=k
        show(s.key,k is not None)
        if s.ropes:
            a=V(ev(W['fist'],t,s)) if W.get('fist') else s.A['y'].grip('Right',t).translation if 'y' in s.A and W.get('hold') else V((1.62,-.18,.9)); p,q=V((1.62,-.18,CEIL-.18)),V((CX,CY,CEIL-.18))
            if W.get('slack') is not None and t>W['slack']: a=V((1.62,-.18,min(CEIL-.3,a.z+6*(t-W['slack']))))
            s.ropes[0].put(a,p); s.ropes[1].put(p,q); s.ropes[2].put(q,V((CX,CY,z+CH+.50)))
            if W.get('rope',1)=='cage': [setattr(r.o,'hide_render',True) for r in s.ropes[:1]]
        view()
    # where things are
    def mouthkey(s,turn=0.,out=.30): return s.E.fh.H@Tr((0,-out/1.26,-.012))@R_(turn,'Z')@Matrix.Scale(1/1.26,4)
# ------------------------------------------------------------------ the shop at night
def nightshop(W):
    _lv.clear(); GU.shop({**W,'counter':0}); k=W.get('lights',.55)
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']:
        o.data.energy*=k; c=o.data.color; o.data.color=(c[0]*.80,c[1]*.92,min(1,c[2]*1.12))
    for o in [o for o in bpy.data.objects if o.name.startswith('ceil')]: bpy.data.objects.remove(o)
    wl=mat('MintW',(.34,.66,.56),.85); wh=mat('WhiteS',(.88,.84,.80),.4); box((-4,YB,3.39),(4,YB+.05,CEIL),wl,'hi'); [box((sx*3.05-.05,-5,3.39),(sx*3.05+.05,YB,CEIL),wl,'hi') for sx in(-1,1)]; box((-4,-5,CEIL),(4,YB,CEIL+.05),wh,'ceil2')
    # his till: a short counter, right of the middle
    pk=mat('PinkC',(.84,.22,.38),.4,Coat_Weight=.4); st=mat('MintS',(.55,.80,.71),.85); box((.80,-.95,0),(2.30,-.50,CT-.05),mat('MintC',(.42,.74,.64),.5),'cb',.01); box((.75,-.99,CT-.05),(2.35,-.46,CT),pk,'ct',.012); [box((.86+i*.35,-.956,.10),(1.12+i*.35,-.95,CT-.14),st,'cp',.004) for i in range(4)]
    if W.get('stool'): stoolo(STOOL)
    if W.get('spot',1): N.spot((CX+.25,-2.0,4.4),(CX,-1.0,.7),W.get('spotw',170),24,(1,.86,.60),.05,.5)
def think(W):
    """black, and a perfect gummy bear. cols=[(colour, x, second it lands or None)]"""
    from gummy import Gummies
    base.stage((768,432),8); N.night((0,0,0),0); g=Gummies(vox=.024); O_=[]; C=dict(red=((.70,.008,.006),(1,.45,.35)),green=((.06,.52,.012),(.75,1,.35)),orange=((.85,.17,.004),(1,.65,.30)),yellow=((.85,.50,.01),(1,.9,.4)))
    for col,x,t0 in W['cols']:
        o=g.bear(col,1.); m=o.material_slots[0].material; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value=.45; p.inputs['Subsurface Scale'].default_value=.2; p.inputs['Base Color'].default_value=(*C[col][0],1); p.inputs['Emission Strength'].default_value=.03; p.inputs['Subsurface Weight'].default_value=.35; O_.append((o,x,t0)); G.area((x+1.3,3.2,1.9),(x,0,.5),1.2,520/len(W['cols'])**.5,C[col][1])
    k=C[W['cols'][0][0]][0]; box((-9,5,-6),(9,5.1,6),mat('Back',tuple(.02*x+.003 for x in k),1.),'back'); G.area((-2.4,-3.4,2.9),(0,0,.5),1.4,150,(1,.95,.85)); G.area((2.5,-4,-.2),(0,0,.5),2,25,(1,.95,.85))
    class Drop:
        def tick(s,t):
            for o,x,t0 in O_:
                z=0; sq=1.
                if t0 is not None: u=t-t0; z=max(0,-u)*9 if u<0 else .10*abs(sin(u*10))*math.exp(-u*5); sq=1-.16*math.exp(-u*9)*cos(u*24) if u>0 else 1
                o.rotation_mode='XYZ'; o.location=(x,0,z); o.rotation_euler=(0,0,D2(W.get('turn',18))*sin(t*.9+x)); o.scale=(1/sq**.5,1/sq**.5,sq); 
    return Drop()
# ------------------------------------------------------------------ plugging in
_place,_extras=V3.place,V3.extras
def place(shot,fr,T,key,hide,THING,TICK):
    if shot['set']=='think': shot['anim']=1; TICK.append(think(shot['world'])); return
    if shot['set']!='trap': return _place(shot,fr,T,key,hide,THING,TICK)
    W=shot.get('world',{}); nightshop(W); p=GU.poster(); fl=W.get('flap'); view()
    for f in fr: key(p,Tr((HC.x,YB-.012,HC.z+.49))@R_(-(1.9*fl(T(f)) if fl else 0),'X'),f)
def extras(shot,A,fr,T,key,hide,THING,TICK):
    if shot['set']=='think': return
    if shot['set']!='trap': return _extras(shot,A,fr,T,key,hide,THING,TICK)
    shot['anim']=1; os.environ.setdefault('AVATAR_WS',os.path.abspath(os.path.expanduser('~/w/../blind-spot'))); TICK.append(Live(shot,A))
def guy(d):
    """the man in the loud shirt; he can also close one eye at a time ('wink')"""
    h=GU.guy(d)
    for o in h.parts.values():
        sk=o.data.shape_keys
        if sk and 'blink' in sk.key_blocks:
            n=len(o.data.vertices); a=np.empty(n*3,np.float32); b=a.copy(); sk.key_blocks['blink'].data.foreach_get('co',a); sk.reference_key.data.foreach_get('co',b); q=b.reshape(-1,3); m=(q[:,0]<0)[:,None]; w=o.shape_key_add(name='wink',from_mix=False); w.data.foreach_set('co',np.where(m,a.reshape(-1,3),q-.45*(a.reshape(-1,3)-q)).ravel())
    return h
V3.place,V3.extras=place,extras; V3.SETS=(*V3.SETS,'trap','think'); V3.MAKE['y']=guy
# ------------------------------------------------------------------ where a long neck goes
class Path:
    """a smooth line through points, by metres. head(s): the skull s metres along it, looking along it, and the neck behind it on the same line"""
    def __init__(s,pts,soft=.10):
        P=np.array([tuple(p) for p in pts],float); d=np.linalg.norm(np.diff(P,axis=0),axis=1); a=np.r_[0,np.cumsum(d)]; n=int(a[-1]/.01)+2; u=np.linspace(0,a[-1],n); Q=np.stack([np.interp(u,a,P[:,k]) for k in range(3)],1); w=max(1,int(soft/.01)); k=np.exp(-np.linspace(-2.2,2.2,4*w+1)**2); k/=k.sum(); m=len(k)//2
        E=np.vstack([2*Q[0]-Q[m:0:-1],Q,2*Q[-1]-Q[-2:-m-2:-1]]); Q=np.stack([np.convolve(E[:,j],k,'valid') for j in range(3)],1); s.Q=Q; s.a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; s.len=float(s.a[-1])
    def at(s,x): return V([float(np.interp(x,s.a,s.Q[:,j])) for j in range(3)])
    def dir(s,x,h=.08): return (s.at(min(s.len,x+h))-s.at(max(0,x-h))).normalized()
    def via(s,x,step=.28,start=.0,keep=.30): n=int(max(0,x-keep-start)/step); return [s.at(start+(i+.5)*(x-keep-start)/max(1,n)) for i in range(n)]
    def head(s,x,ahead=.12,**k):
        d=s.dir(x+ahead); yaw=math.degrees(math.atan2(d.x,-d.y)); pitch=-math.degrees(math.asin(max(-1,min(1,d.z)))); return {**dict(at=s.at(x),yaw=yaw,pitch=pitch,via=s.via(x)),**k}
