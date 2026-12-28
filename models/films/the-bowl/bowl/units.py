"""Every rider with their ride. A Unit hangs under one empty that follows the wall; inside it the rider's front is -Y and up is +Z."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, bowl as B, veh as VE, bike as BK, rider as RD, folk as FK, cast as K, crew as CR, people as PE, street as ST, animals as AN, lips, props as PR
from motion import curve, smooth
V=Vector; FPS=24; S2=('Left','Right'); I4=Matrix(); osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def put(o,f,M,s=1.,scale=True):
    l,q,_=M.decompose(); o.rotation_mode='QUATERNION'; k=o.get('_q'); 
    if k is not None and sum(a*b for a,b in zip(k,q))<0: q.negate()
    o['_q']=list(q); o.location=l; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    if scale: o.scale=(s,)*3; o.keyframe_insert('scale',frame=f)
def show(o,f,on): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
def fist(p,sx,d=(-.75,-.55,-.35),n=(-.25,-.15,-1),grip=62,pole=(.55,.35,-.75),M=I4,**k):
    """a hand closed round something at p"""
    R=M.to_3x3(); d=V((sx*d[0],d[1],d[2])).normalized(); n=V((sx*n[0],n[1],n[2])); n=(n-d*n.dot(d)).normalized(); return dict(at=M@V(p)-R@(d*.080+n*.032),dir=R@d,palm=R@n,grip=grip,pole=R@V((sx*pole[0],pole[1],pole[2])),**k)
def moto_pose(person,lean=16,hands=(1,1),**k):
    """riding an old motorcycle"""
    m=VE.Moto; y,z=m.SEAT; d=dict(M=I4,hips=(0,y+.03,z+.075),pelvis=(lean*.45,0,0),spine=lean,feet={S:((sx*.265,m.PEG[1]+.02,m.PEG[2]+.0),6,8) for S,sx in(('Left',1),('Right',-1))},knee=.45,hands={S:fist((sx*m.GX,*m.GRIP),sx) for (S,sx),w in zip((('Left',1),('Right',-1)),hands) if w}); d.update(k); return d
def tub_pose(x=0,y=.30,z=.36,lean=-4,**k):
    """sitting low with the legs out in front"""
    d=dict(M=I4,hips=(x,y,z+.085),pelvis=(-14,0,0),spine=lean+8,feet={S:((x+sx*.11,y-.78,z-.02),-62,6) for S,sx in(('Left',1),('Right',-1))},knee=.18,pole=(0,-.3,1)); d.update(k); return d
class Unit:
    LIFT=.03
    def __init__(s,path,fr,**k):
        """path(t) -> world matrix"""
        L=Matrix.Translation((0,0,s.LIFT)); p0=path; q=lambda t:p0(t)@L
        for a in('th','s'):
            if hasattr(path,a): setattr(q,a,getattr(path,a))
        s.path=q; path=q; s.fr=fr; s.k=k; s.root=base.empty('unit'); s.who={}; s.make()
        for f in fr: put(s.root,f,path((f-1)/FPS),scale=False)
    def add(s,key,person,pose,rides=True):
        r=RD.Rider(person,pose); r.bake(s.fr); person.rig.parent=s.root; s.who[key]=r; return r
    def own(s,*obs):
        for o in obs:
            if o.parent is None: o.parent=s.root
    def veh(s,v,speed=13.):
        v.root.parent=s.root
        for f in s.fr: v.roll(f,speed*(f-1)/FPS)
        return v
    def pt(s,key,rest,t): return s.path(t)@s.who[key].point('Head',s.who[key].head['Head']+V(rest),t)
    def look(s,t): return s.k.get('look') and s.k['look'](t)
def wall(th0,w,s,h=.0,bob=.012,ph=0.,yaw=None,roll=1.5):
    """path round the bowl: start angle, radians per second, metres up the surface"""
    sf=s if callable(s) else (lambda t:s)
    def P(t):
        a=sf(t); ds=(sf(t+.02)-sf(t-.02))/.04; v=max(.5,abs(w)*B.prof(a)[0]); return B.surf(th0+w*t,a,h+bob*osc(t,5.3,ph)*osc(t,1.1,ph),yaw=(-math.atan2(ds,v) if yaw is None else yaw(t)))@Matrix.Rotation(math.radians(roll*osc(t,.9,ph)),4,'Y')
    P.th=lambda t:th0+w*t; P.s=sf; return P
def behind(path,t,d,x=0.,h=0.):
    """matrix, in the unit's own space, of a place d metres further back along the wall"""
    s=path.s(t); r=B.prof(s)[0]; return path(t).inverted()@B.surf(path.th(t)-d/r,s-x,h)
class Clown(Unit):
    def make(s):
        fr,k=s.fr,s.k; car=s.veh(VE.Car('clown')); h=K.clown(k.get('light',True)); s.h=h; mouth=V((0,float(h.K['nose'][1])+.02,float(h.K['corner'][2]))); mode=k.get('mode','eat'); s.mw={}
        for f in fr: car.key.rotation_euler=(0,1.2*f*.4,0); car.key.keyframe_insert('rotation_euler',frame=f)
        hz=.42; y=.34
        def eat(t):
            if mode=='nohands': return smooth((t-1.9)/.5)
            if mode=='chip': return smooth((t-.05)/.4)*(1-smooth((t-1.0)/.5))
            if mode!='eat': return 0
            u=(t/1.45+.1)%1; return smooth(u/.30)*(1-smooth((u-.50)/.26))
        def pose(t):
            d=dict(M=I4,hips=(0,y,hz+.02+.006*osc(t,5)),pelvis=(-8,0,0),spine=2+2*osc(t,1.7),feet={S:((sx*.17,y-.72,.52),-70,14) for S,sx in(('Left',1),('Right',-1))},knee=.35,pole=(0,-.2,1),head=(-4*osc(t,.5),2,5*osc(t,.8)),look=s.look(t)); w=eat(t); c=V((0,y-.24,hz+.36)); bagp=c+V((.13,0,0)); s.bagp=bagp
            mo=s.mw.get(round(t*2400),V((0,y-.2,hz+.62))); up=V((.55,.35,.75)); near=c+V((-.05,0,.17)); tgt=near.lerp(mo-up.normalized()*.165,w); dr=V((.35,-.15,-.9)).lerp(up,w); pl=V((.2,.95,-.1)).lerp(V((.3,.9,-.5)),w)
            H={'Left':dict(at=bagp+V((.085,.02,-.03)),dir=V((-.75,-.45,.1)),palm=V((-.45,-.75,0)),grip=30,pole=V((.6,.3,-.8))),'Right':dict(at=tgt,dir=dr,palm=pl,grip=38,pole=V((-.75,.2,-.6)))}
            if mode=='nohands':
                q=1-smooth((t-1.75)/.4)
                for S,sx in(('Left',1),('Right',-1)):
                    a=V((sx*(.40+.05*osc(t,2.2,sx)),y-.06,hz+1.02+.03*osc(t,3.1,sx))); H[S]['at']=V(H[S]['at']).lerp(a,q); H[S]['dir']=V(H[S]['dir']).lerp(V((sx*.3,0,1)),q); H[S]['palm']=V(H[S]['palm']).lerp(V((0,-1,0)),q); H[S]['grip']=H[S]['grip']*(1-q)+4*q; H[S]['pole']=V(H[S]['pole']).lerp(V((sx,.3,-.2)),q)
            if k.get('hands'): H=k['hands'](t,s)
            if mode=='nohands': s.bagp=V(H['Left']['at'])+(V(H['Left']['dir']).normalized()*.10)+V((0,-.03,.10*q))
            d['hands']=H
            if k.get('pose'): d.update(k['pose'](t,s))
            return d
        r=RD.Rider(h,pose); s.who['c']=r
        for f in fr: t=(f-1)/FPS; s.mw[round(t*2400)]=r.point('Head',mouth,t)
        r._memo.clear(); r.bake(fr); h.rig.parent=s.root
        if not k.get('nobag'):
            bag=base.link(bpy.data.objects.new('bag',ST.bag_mesh())); s.own(bag); s.bag=bag
            for f in fr: t=(f-1)/FPS; pose(t); put(bag,f,Matrix.Translation(s.bagp)@Matrix.Rotation(math.radians(-12),4,'X'))
        if mode=='chip':
            import chips as CH; o=base.link(bpy.data.objects.new('achip',CH.chip_mesh(1,.12))); s.own(o)
            for f in fr: t=(f-1)/FPS; G=r.grip('Right',t); put(o,f,Matrix.Translation(G.translation+(-G.to_3x3().col[1])*.07)@G.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Y')); show(o,f,t<.62)
        if mode in('eat','nohands'):
            puff=base.link(bpy.data.objects.new('puff',ST.puff_mesh(1))); s.own(puff)
            for f in fr: t=(f-1)/FPS; G=r.grip('Right',t); u=(t/1.45+.1)%1; put(puff,f,Matrix.Translation(G.translation+(-G.to_3x3().col[1])*.055)@G.to_3x3().to_4x4()@Matrix.Rotation(1.57,4,'Z')); show(puff,f,(.04<u<.48) if mode=='eat' else t>2.)
class Pig(Unit):
    LIFT=.06
    def make(s):
        fr=s.fr; bk=BK.Tandem(); bk.root.parent=s.root; h=FK.pig(light=s.k.get('light',True)); s.h=h; A=lambda t:9.5*t
        for f in fr: t=(f-1)/FPS; bk.key(f,I4,13*t,A(t))
        s.add('p',h,lambda t:RD.seat_pose(I4,0,A(t),h,lean=18,bounce=.008*math.sin(2*A(t)),head=(3*osc(t,.7),-4,4*osc(t,1.1)),look=s.look(t),hands=(1,1))|(s.k['pose'](t,s) if s.k.get('pose') else {}))
        l=FK.pig_legs(); 
        def legs(t):
            a=A(t); y,z=BK.SAD[0]; f={}
            for S in S2: sd=1 if S=='Left' else -1; b=a+(math.pi if sd>0 else 0); f[S]=(BK.pedal(1,sd,a)+V((-sd*.015,-.01,.012)),46+10*math.sin(b+.6),3)
            return dict(M=I4,hips=(0,y+.10,z+.045),pelvis=(0,0,2.2*math.sin(a)),feet=f,knee=.34,pole=(0,-1,.5))
        s.add('legs',l,legs)
class Gamer(Unit):
    def make(s):
        import pcast, gear as G; fr=s.fr; s.veh(VE.Moto((.03,.30,.06),'green')); h=pcast.gamer(); s.h=h; y,z=VE.Moto.SEAT; C=lambda t:Matrix.Translation((0,y-.52,z+.50+.012*osc(t,1.8)))@Matrix.Rotation(math.radians(5*osc(t,.7)),4,'Y')@Matrix.Rotation(math.radians(180),4,'Z')@Matrix.Rotation(math.radians(62),4,'X')
        # console axes: X width, Y up the screen, Z out of the screen (towards the player)
        def pose(t):
            c=C(t); H={S:dict(at=c@V((-sx*.60,-.08,-.085)),dir=(c.to_3x3()@V((sx*.35,.55,.55))),palm=c.to_3x3()@V((sx*.65,0,.75)),grip=34,pole=(sx*.9,.4,-.5)) for S,sx in(('Left',1),('Right',-1))}
            return moto_pose(h,lean=4,hands=(0,0),head=(0,6,3*osc(t,.8)),look=s.look(t))|dict(hands=H)
        r=s.add('g',h,pose); c=G.console(); s.own(c); st=G.Strap(); st_o=[o for o in bpy.data.objects if o.name.startswith('strap')][0]; s.own(st_o); H=h.rig.data.bones; nk=H['Neck'].head_local
        for f in fr:
            t=(f-1)/FPS; M=C(t); put(c,f,M); q=lambda b,p:r.point(b,V(p),t); a=[M@V((sx*.455,.16,.06)) for sx in(1,-1)]   # his left is the console's -X
            L=[a[1],q('Spine2',(.115,nk.y-.125,nk.z-.06)),q('Neck',(.090,nk.y-.005,nk.z+.018)),q('Neck',(0,nk.y+.085,nk.z+.045)),q('Neck',(-.090,nk.y-.005,nk.z+.018)),q('Spine2',(-.115,nk.y-.125,nk.z-.06)),a[0]]; st.key(L,f)
class Uni(Unit):
    def make(s):
        import unicorn as U, setpieces as SP, json; fr=s.fr; per=.46
        fn=lambda t:(U.gallop(t/per),(0,0,0),0,1.6); s.u=U.Unicorn(fn,FPS,fr,s.k.get('dens',.6)); s.own(*s.u.objs.values()); s.nose=[V(m) for m in s.u.mouth]
        ck=SP.CartKit(); e,wh=ck.make(); s.own(e); cf=lambda t:behind(s.path,t,2.85,.10*osc(t,1.3),.03+.03*abs(osc(t,2.9)))@Matrix.Rotation(math.radians(4*osc(t,2.1)),4,'X')@Matrix.Rotation(math.pi,4,'Z')@Matrix.Translation((0,-.92,0)); s.cf=cf
        for f in fr:
            t=(f-1)/FPS; put(e,f,cf(t))
            for w in wh: w.rotation_euler=(-13*t/.062*.13,0,0); w.keyframe_insert('rotation_euler',frame=f)
        c=json.load(open(FK.HERE+'/man.json')); ex=dict(c['expressions']); ex.update({k:v for k,v in CR.expr('african').items() if k in('smile','shock','aa')}); h=FK.Folk(dict(shape=c['shape'],expression_set='african',expressions=ex,skin=c['skin'],eye_colour=c['eye_colour'],eyes=c['eyes'],eyebrows=c['eyebrows'],eyelashes=c['eyelashes'],teeth=c['teeth'],tongue='tongue_tongue01',dress=[(c['outfit'],None,None),(c['shoes'],None,None)])); s.h=h; PE.skull(h)
        # he stands in the basket, one hand on the reins, one in the air. cart space: +Y is forward, basket floor z .52
        def pose(t):
            M=cf(t)@Matrix.Translation((0,.42,.56))@Matrix.Rotation(math.pi,4,'Z'); q=lambda x:M@V(x); D=M.to_3x3(); hp=h.rig.data.bones['Hips'].head_local.z-h.ground
            d=dict(M=M,hips=(0,.10,hp-.20+.02*osc(t,2.2)),pelvis=(10,0,0),spine=10,feet={S:((sx*.12,-.06,0),4,8) for S,sx in(('Left',1),('Right',-1))},knee=.35,head=(0,-4,4*osc(t,1.)),look=s.look(t)); w=q((-.42+.06*osc(t,1.6),.02,1.80+.04*osc(t,2.4)))
            d['hands']={'Left':dict(at=q((.10,-.46,1.02)),dir=D@V((-.3,-.9,.1)),palm=D@V((-.3,0,-1)),grip=66,pole=D@V((.8,.2,-.6))),'Right':dict(at=w,dir=D@V((-.2,0,1)),palm=D@V((0,-1,0)),grip=6,pole=D@V((-1,.2,-.2)))}; return d
        r=s.add('n',h,pose)
        for j,sx in enumerate((-1,1)):   # reins, from his fist to the unicorn's collar
            cu=bpy.data.curves.new('rein','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.009; cu.materials.append(base.mat('Rein',(.55,.03,.05),.5)); sp=cu.splines.new('POLY'); sp.points.add(15); o=base.link(bpy.data.objects.new('rein',cu)); s.own(o)
            for f in fr:
                t=(f-1)/FPS; a=r.grip('Left',t).translation; b=V((sx*.24,-.28,1.02))
                for i,p in enumerate(sp.points): u=i/15; q=a.lerp(b,u); q.z-=.10*4*u*(1-u)*(1+.3*osc(t,3,u*3)); p.co=(*q,1); p.keyframe_insert('co',frame=f)
        col=[(.245*math.cos(a),-.26+.05*math.sin(a),1.02+.36*math.sin(a)) for a in np.linspace(0,2*math.pi,30)]
class Snake(Unit):
    """the manhole man. k: tail(t,s) -> list of control points from the tail's tip to his waist, in unit space"""
    def make(s):
        fr,k=s.fr,s.k; K.RINGS=k.get('rings',230); s.veh(VE.Moto((.62,.30,.02),'amber')) if not k.get('nobike') else None; h=K.Snake(); s.h=h; h.frame.hide_render=True; c={}; y,z=VE.Moto.SEAT
        def ctrl(t):
            if k.get('tail'): return k['tail'](t,s)
            P=[]
            for i in range(9): d=6.4-.62*i; P.append(behind(s.path,t,d).to_translation()+behind(s.path,t,d).to_3x3()@V((.30*osc(t,1.5,d*1.5)*(d/6.4),0,.42+.16*osc(t,1.1,d*1.1)*(d/6.4))))
            return P+[V((0,.72,.84)),V((0,.34,.86)),V((0,.17,1.02)),V((0,.10,1.22+.01*osc(t,2.7)))]
        def sweep(t):
            q=round(t*1000)
            if q not in c: c[q]=h.sweep(ctrl(t),k.get('facing',lambda t:(.10*osc(t,.6),-1,.12))(t) )
            return c[q]
        s.sweep=sweep; z1=h.rig.data.bones['Spine1'].head_local.z
        def pose(t):
            M=sweep(t)[1]@Matrix.Translation((0,0,h.ground)); hp=h.rig.data.bones['Hips'].head_local; d=dict(M=M,hips=(hp.x,hp.y,hp.z-h.ground),pelvis=(0,0,0),spine=0,feet={},head=(0,-4,5*osc(t,.9)),look=s.look(t),hands={S:fist((sx*VE.Moto.GX,*VE.Moto.GRIP),sx) for S,sx in(('Left',1),('Right',-1))})
            if k.get('pose'): d.update(k['pose'](t,s))
            return d
        s.add('m',h,pose); ST.baked(h.tube,fr,lambda f:sweep((f-1)/FPS)[0]); s.own(h.tube)
    def tail_at(s,t,d): V_=s.sweep(t)[0]; J=K.J; i=min(K.RINGS-1,int(d/K.DS)); return V(V_[i*J:(i+1)*J].mean(0) if V_.ndim==2 else V_[i].mean(0))
def make_chef():
    EX=CR.expr('asian'); EX['talk']={'mouth-open':.45,'mouth-part-later':.2}; EX['gape']={'mouth-open':1.2}; f=PE.Person.__init__
    def init(s,cfg): cfg['expressions']=EX; f(s,cfg)
    PE.Person.__init__=init
    try: return PE.chef()
    finally: PE.Person.__init__=f
class Chef(Unit):
    """stands on the saddle with folded arms, as if it were a garden"""
    def make(s):
        k=s.k; 
        if not k.get('nobike'): s.veh(VE.Moto((.80,.76,.68),'white'))
        h=make_chef(); s.h=h; hp=h.rig.data.bones['Hips'].head_local; b=h.rig.data.bones['LeftToeBase'].head_local; z=VE.Moto.SEAT[1]+.03
        def pose(t):
            M=Matrix.Translation((0,.22,z)); e=k['pose'](t,s) if k.get('pose') else {}; M=e.get('M',M); y0=hp.y; d=dict(M=M,hips=(0,y0,hp.z-h.ground-.03+.006*osc(t,1.7)),pelvis=(0,0,1.5*osc(t,.6)),spine=0,feet={S:((sx*.075,b.y+(.10 if sx<0 else -.16),.0),0,12) for S,sx in(('Left',1),('Right',-1))},knee=.16,head=(2*osc(t,.3),2,0),look=s.look(t)); c=V((0,y0-.20,hp.z-h.ground+.33)); 
            d['hands']={'Left':dict(at=M@(c+V((-.10,-.035,.03))),dir=(-.9,.15,.15),palm=(0,1,0),grip=18,pole=(1,.1,-.6)),'Right':dict(at=M@(c+V((.10,.03,-.02))),dir=(.9,.0,.12),palm=(0,1,0),grip=18,pole=(-1,.1,-.6))}
            d.update(e); return d
        s.add('s',h,pose)
class Bike(Unit):
    def make(s): s.veh(VE.Moto((.80,.76,.68),'white'))
ANIMAL=dict(llama=(1.45,0.,.0),duck=(3.7,0,0),tortoise=(1.75,0,0),bear=(1.55,0,0),pig=(2.2,0,0),goat=(1.5,0,0))
def beast(n,parent,fr,scale=None,hop=.10,rate=2.6,ph=0.,at=(0,0,0)):
    """a trotting animal: hops and pitches, with its head bobbing. returns (object, top(y) height of its back)"""
    o=AN.soldier(n,False); k=scale or ANIMAL[n][0]; o.scale=(k,)*3; o.parent=parent; me=o.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)*k
    def top(y): q=v[(np.abs(v[:,0])<.10)&(np.abs(v[:,1]-y)<.08)]; return float(q[:,2].max()) if len(q) else float(v[:,2].max())
    def width(z,y): q=v[(np.abs(v[:,2]-z)<.10)&(np.abs(v[:,1]-y)<.15)]; return float(np.abs(q[:,0]).max()) if len(q) else .3
    def M(t): u=t*rate+ph; return Matrix.Translation(V(at)+V((0,0,hop*abs(math.sin(math.pi*u)))))@Matrix.Rotation(math.radians(6*math.cos(math.pi*u)*(1 if int(u)%2 else -1)),4,'X')
    for f in fr:
        t=(f-1)/FPS; put(o,f,M(t),k,scale=False)
        for nm,vv in(('nod',(1.05+.2*osc(t,rate/2,ph)) if n=='bear' else .45*osc(t,rate/2,ph)),('turn',.25*osc(t,.5,ph))): kb=o.data.shape_keys.key_blocks[nm]; kb.value=vv; kb.keyframe_insert('value',frame=f)
    o.scale=(k,)*3; return o,top,width,M
class Rig(Unit):
    """FBI motorcycle and sidecar, or the animals they turn into. k: agents=(driver, passenger), beasts=None | ('llama','duck'), grab"""
    def make(s):
        k=s.k; fr=s.fr; a,b=k['agents']; X=VE.Sidecar.X; bs=k.get('beasts'); navy=(.008,.012,.032); A=[]; Bb=[]; t0=k.get('swap')   # seconds at which vehicles become beasts
        if not bs or t0 is not None: m=s.veh(VE.Moto(navy,'navy','FBI')); c=s.veh(VE.Sidecar(navy,'navy','FBI')); A=m.objs()+c.objs()
        base_a=lambda t:moto_pose(None,lean=14,look=s.look(t)); base_b=lambda t:tub_pose(X,.30,.36,look=s.look(t))
        if bs:
            o1,top,wid,M1=beast(bs[0],s.root,fr,ph=.3) if bs[0]!='ox' else ox(s.root,fr); o2,top2,wid2,M2=beast(bs[1],s.root,fr,ph=.8,rate=3.1 if bs[1]=='duck' else 2.2,hop=.08 if bs[1]=='duck' else .03,at=(X-.18,.1,0)); Bb=[o1,o2] if not isinstance(o1,list) else o1+[o2]
            y1={'llama':.16,'ox':.05}.get(bs[0],.1); y2={'duck':.10,'tortoise':.10}.get(bs[1],.1); z1=top(y1); z2=top2(y2); w1=wid(z1-.35,y1); w2=wid2(z2-.25,y2); print('beasts',bs,'tops',z1,z2,'widths',w1,w2)
            def ride(M,y,z,w,low,t): return dict(M=M(t),hips=(0,y+.02,z+.07),pelvis=(4,0,0),spine=8,feet={S:((sx*(w+.10),y-.12,z-low),14,16) for S,sx in(('Left',1),('Right',-1))},knee=.6,head=(0,-2,3*osc(t,1.3)),look=s.look(t),hands={S:fist((sx*.13,y-.42,z+.22),sx,(-.35,-.85,-.25),M=M(t)) for S,sx in(('Left',1),('Right',-1))})
            anim_a=lambda t:ride(M1,y1,z1,w1,.62,t); anim_b=lambda t:ride(M2,y2,z2,min(w2,.42),.50,t)
        def pa(t): d=anim_a(t) if bs and (t0 is None or t>=t0) else base_a(t); return d|(k['pa'](t,s,d) if k.get('pa') else {})
        def pb(t): d=anim_b(t) if bs and (t0 is None or t>=t0) else base_b(t); return d|(k['pb'](t,s,d) if k.get('pb') else {})
        s.add(f'a{a}',CR.agent(a),pa); s.add(f'a{b}',CR.agent(b),pb)
        if t0 is not None:
            for f in fr:
                on=(f-1)/FPS<t0; [show(o,f,on) for o in A]; [show(o,f,not on) for o in Bb]
def ox(parent,fr):
    import ox as O; x=O.Ox(); x.rig.parent=parent; x.rig.scale=(1.0,)*3; v=np.empty(len(x.ob.data.vertices)*3); x.ob.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    for f in fr: t=(f-1)/FPS; x.go(f,ph=t*2.3,walk=1.,neck=-6,head=0,tail=20,t=t)
    def top(y): q=v[(np.abs(v[:,0])<.10)&(np.abs(v[:,1]-y)<.08)]; return float(q[:,2].max())
    def width(z,y): q=v[(np.abs(v[:,2]-z)<.10)&(np.abs(v[:,1]-y)<.15)]; return float(np.abs(q[:,0]).max())
    return [x.ob],top,width,lambda t:Matrix.Translation((0,0,.03*osc(t,4.6)))
class Fed(Unit):
    LIFT=.09
    """the FBI car with agents 5 (driver) and 6 (in charge, standing), or the bear it turns into"""
    def make(s):
        k=s.k; fr=s.fr; bs=k.get('beasts'); t0=k.get('swap'); A=[]; Bb=[]
        if not bs or t0 is not None: c=s.veh(VE.Car('fbi')); VE.flash(c,fr); A=c.objs()
        wx,wy,wz,wr=.33,-.12,.92,.17; h6=CR.agent(6); hp=h6.rig.data.bones['Hips'].head_local; hz=hp.z-h6.ground
        def da(t): return tub_pose(.33,.42,.50,look=s.look(t),hands={S:fist((wx+sx*wr*.9,wy+.02,wz+.03),sx,(-.4,-.8,.2),(-.6,-.2,-.6)) for S,sx in(('Left',1),('Right',-1))})|dict(feet={S:((.33+sx*.13,-.36,.36),-30,6) for S,sx in(('Left',1),('Right',-1))})
        def db(t): return dict(M=Matrix.Translation((-.33,.18,.34)),hips=(0,hp.y,hz-.03+.008*osc(t,3)),pelvis=(4,0,0),spine=6,feet={S:((sx*.13,-.03,0),0,9) for S,sx in(('Left',1),('Right',-1))},knee=.15,look=s.look(t),head=(0,0,2*osc(t,1.1)),hands={'Left':fist((.16,-.46,.90),1,(-.2,-.9,-.3),M=Matrix.Translation((-.33,.18,.34)))})
        if bs:
            o,top,wid,M=beast(bs,s.root,fr,hop=.07,rate=2.0); Bb=[o]; ya,yb=-.02,.62; za,zb=top(ya),top(yb); w=wid(za-.3,ya); print('bear',za,zb,w)
            def ride(y,z,t): return dict(M=M(t),hips=(0,y+.02,z+.07),pelvis=(4,0,0),spine=8,feet={S:((sx*(w+.08),y-.12,z-.58),14,16) for S,sx in(('Left',1),('Right',-1))},knee=.6,look=s.look(t),head=(0,-2,2*osc(t,1.)),hands={S:fist((sx*.14,y-.40,z+.24),sx,(-.35,-.85,-.25),M=M(t)) for S,sx in(('Left',1),('Right',-1))})
        def pa(t): d=ride(ya,za,t) if bs and (t0 is None or t>=t0) else da(t); return d|(k['pa'](t,s,d) if k.get('pa') else {})
        def pb(t): d=ride(yb,zb,t) if bs and (t0 is None or t>=t0) else db(t); return d|(k['pb'](t,s,d) if k.get('pb') else {})
        s.add('a5',CR.agent(5),pa); r=s.add('a6',h6,pb)
        if k.get('horn',True):
            o=megaphone(); s.own(o)
            for f in fr: t=(f-1)/FPS; G=r.grip('Right',t); put(o,f,k['mega'](t,s,G) if k.get('mega') else G@Matrix.Rotation(math.radians(0),4,'X'))
        if t0 is not None:
            for f in fr: on=(f-1)/FPS<t0; [show(o,f,on) for o in A]; [show(o,f,not on) for o in Bb]
def megaphone():
    """bell towards -Y, handle down through the origin"""
    w=base.mat('MegaW',(.85,.85,.82),.35); r=base.mat('MegaR',(.62,.02,.02),.35); e=base.empty('mega'); a=base.lathe([(.022,0),(.030,.03),(.034,.10),(.050,.17),(.082,.235),(.112,.27),(.116,.272),(.108,.262),(.045,.16),(.02,.10)],w,28,'bell',e,False); a.rotation_euler=(math.pi/2,0,0); a.location=(0,.10,.075); b=base.lathe([(.040,-.02),(.044,-.015),(.040,.03),(.02,.031)],r,24,'back',e); b.rotation_euler=(math.pi/2,0,0); b.location=(0,.10,.075); base.boxes([((-.012,-.02,-.06),(.012,.018,.05))],base.mat('MegaB',(.02,.02,.02),.5),'handle',.006,e); return e
