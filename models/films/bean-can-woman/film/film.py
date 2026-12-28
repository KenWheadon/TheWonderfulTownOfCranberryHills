"""Bean can woman: 18 shots. usage: film.py test SHOT f1,f2 | film.py SHOT a:b"""
from cast import *
import bisect
FL=.0085; RR=np.random.default_rng
def fw(yaw): return V((math.sin(math.radians(yaw)),-math.cos(math.radians(yaw)),0))
# ---- falling beans: closed form flight, one bounce, rest
class Fall:
    def __init__(s,t0,p0,v0,r,floor=FL,scale=1):
        s.t0=t0; s.p=np.array(p0,float); s.v=np.array(v0,float); g=9.8; vz=s.v[2]; h=s.p[2]-floor; s.t1=(vz+math.sqrt(max(0,vz*vz+2*g*h)))/g; imp=g*s.t1-vz; s.b=min(1.2,imp*.24); s.t2=2*s.b/g; s.f=floor; s.sc=scale
        s.hit=s.p+s.v*s.t1; s.hit[2]=floor; k=.35; s.end=s.hit+s.v*np.array([k,k,0])*(s.t2+.10); s.end[2]=floor; s.ax=V(r.normal(size=3)).normalized(); s.w=r.uniform(6,16); s.q1=Quaternion((0,0,1),r.uniform(0,6.28))@Quaternion((1,0,0),r.uniform(-.25,.25)); s.i=int(r.integers(0,4)); s.k=k
    def at(s,t):
        u=(t-s.t0)/24
        if u<0: return None
        if u<s.t1: p=s.p+s.v*u; p[2]-=4.9*u*u; return p,s.q1@Quaternion(s.ax,s.w*(s.t1-u)+.6)
        u-=s.t1
        if u<s.t2: p=s.hit+s.v*np.array([s.k,s.k,0])*u; p[2]=s.f+s.b*u-4.9*u*u; return p,s.q1@Quaternion(s.ax,.6*(1-u/s.t2)+2*math.sin(u/s.t2*3.14)*.2)
        u=min(1,(u-s.t2)/.12); a=s.hit+s.v*np.array([s.k,s.k,0])*s.t2; e=1-(1-u)**2; return a+(s.end-a)*e,s.q1
class Beans:
    def __init__(s,falls,bm): 
        s.F=falls; s.o=[]
        for f in falls: o=bpy.data.objects.new('fb',bm[f.i]); COL.objects.link(o); o.rotation_mode='QUATERNION'; o.scale=(f.sc,)*3; s.o.append(o)
    def set(s,t):
        for f,o in zip(s.F,s.o):
            a=f.at(t); o.hide_render=a is None
            if a: o.location=a[0]; o.rotation_quaternion=a[1]
def puddles(spots,times=None):
    sm=bath.saucem(); ms=[bath.blobmesh('pud%d'%i,i,sm,.07) for i in range(5)]; r=RR(4); out=[]
    for i,(x,y,s) in enumerate(spots):
        o=bpy.data.objects.new('pud',ms[i%5]); COL.objects.link(o); o.location=(x,y,.0004+.0001*(i%5)); o.rotation_euler=(0,0,r.uniform(0,6.28)); o.scale=(s,s*r.uniform(.6,.95),s*.55); out.append((o,s,times[i] if times else -99))
    return out
def setpud(P_,t):
    for o,s,t0 in P_:
        u=max(0,min(1,(t-t0)/9)); o.hide_render=u<=0; u=1-(1-u)**2; o.scale=(max(.001,s*u),max(.001,s*.8*u),s*.55)
# ---- hopping
PER=11
def hopper(pts,t0=0):
    "pts: standing points. returns f(t)->(x,y,z,tilt,k,u)"
    def f(t):
        q=(t-t0)/PER; k=int(math.floor(q)); u=q-k
        if k<0: return (*pts[0],0,0,0,0)
        if k>=len(pts)-1: 
            v=(q-(len(pts)-1))*PER; return (*pts[-1],0,1.6*math.exp(-v/5)*math.sin(v*1.1),len(pts)-1,-v)
        g=.26; w=0 if u<g else (u-g)/(1-g); a,b=pts[k],pts[k+1]; return (a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w,.105*4*w*(1-w),(-5+11*w)*math.sin(math.pi*w)**.5 if w>0 else 0,k,u)
    return f
def hopbody(w,h,t,yaw,lean=3,arms=True):
    x,y,z,tl,k,u=h; w.at(x,y,yaw,z,tx=-tl); up=math.sin(2*math.pi*u) if u>=0 else math.exp(u/6)*math.sin(-u*1.0); w.body(lean+4*up,dz=-.008*up,side=1.5*math.sin(k*2.4)); 
    if arms: j=.05*max(0,math.sin(math.pi*max(0,u))) if u>0 else 0; w.reach('l',(.33,-.12,.80+j*1.6),(.8,.7,-.6),True); w.reach('r',(-.33,-.12,.80+j*1.6),(-.8,.7,-.6),True); fingers(w.p,14)
A0=[(4.92-.38*i,1.80+.05*math.sin(i*1.9)) for i in range(10)]   # door -> x=1.5
PILE=(1.90,1.52); LONE=(2.44,1.50)
def trailA():
    r=RR(11); F=[]; P_=[]; T=[]
    for k in range(1,len(A0)):
        x,y=A0[k]; t=k*PER
        if x>4.35: continue
        for _ in range(r.integers(9,14)):
            a=r.uniform(-.2,2*math.pi-.2); a=r.uniform(-1.5,1.5); px=x+.22*math.cos(a); py=y+.23*math.sin(a) ; F.append(Fall(t+r.uniform(-1,3),(px,py,.83),(math.cos(a)*r.uniform(.15,.5)+.1,math.sin(a)*r.uniform(.15,.55),r.uniform(.2,1.2)),r))
        P_.append((x+.10,y+r.uniform(-.1,.1),r.uniform(.05,.09))); T.append(t+8)
        for _ in range(4): P_.append((x+r.uniform(-.1,.4),y+r.uniform(-.32,.32),r.uniform(.012,.035))); T.append(t+8+r.uniform(0,4))
    F=[f for f in F if f.end[0]>2.62 or r.random()<.35]
    for i in range(46):   # the pile she leaves at the last stop
        a=r.uniform(0,6.28); q=.13*r.uniform(0,1)**.5; e=(PILE[0]+q*math.cos(a),PILE[1]+q*math.sin(a),FL+max(0,(.10-q))*r.uniform(0,.35)); F.append(Fall(-99,(e[0],e[1],e[2]+.001),(0,0,0),r,floor=e[2]))
    P_.append((*PILE,.17)); T.append(-99); return F,P_,T
def inrug(x,y): return 2.70<x<4.19 and 1.50<y<2.32
def world(w,rug=None,dogat=None,lone=True,trail=True,pile=True,deskx=None,clip=None,t_live=False,extra=()):
    "static dressing for shots after the first ones"
    F,P_,T=trailA(); r=RR(2); keep=[]
    for f in F:
        ispile=f.t0==-99
        if ispile and not pile: continue
        if not ispile and (not trail or (rug and not (2.77<f.end[0]<4.12 and 1.57<f.end[1]<2.25))): continue
        if not t_live: f.t0=-99
        keep.append(f)
    if lone: f=Fall(-99,(*LONE,FL+.001),(0,0,0),r); f.q1=Quaternion((0,0,1),.5); keep.append(f)
    keep+=list(extra); b=Beans(keep,w.bm)
    pp=[(p,t) for p,t in zip(P_,T) if (p[:2]==PILE and pile) or (p[:2]!=PILE and trail and (not rug or inrug(*p[:2])))]
    pu=puddles([p for p,_ in pp],[t if t_live else -99 for _,t in pp]) if pp else []
    b.set(0); setpud(pu,0); D={'beans':b,'pud':pu}
    if rug: D['rug']=bath.rugobj(COL); D['lumps']=[f.end[:2] for f in keep if inrug(*f.end[:2])]; bath.set_rug(D['rug'],1,D['lumps'])
    if dogat: d,h,l,tg=dog.build(COL); d.location=(*dogat,0); tg.hide_render=True; D.update(dog=d,head=h,lids=l,tongue=tg)
    if clip: c=bath.clippers(COL); c.location=(*clip,.016); D['clip']=c
    if deskx is not None: mkdesk(D,deskx)
    return D
DESK=(3.2,2.58)
def mkdesk(D,x):
    e,sh=bath.desk(COL); e.location=(x,DESK[1],0); a=make_anchor(); a.arm.parent=e; D.update(desk=e,anchor=a,paper=sh); fill((x+.3,.6,1.9),(x,2.8,1.1),32,.7,(1,.9,.8)); anchor(D,0)
def anchor(D,t,yaw=0,pitch=4,eyes=(0,0),lift=0,f=None,lean=4):
    a=D['anchor']; place(a,(0,.31,.55),rot()); turn(a,'spine_02',x=lean); a.solve(); s=.004*wob(t,2)
    a.arm_ik('l',V((.17,-.01,.785+lift+s)),(1,.3,-.6)); a.arm_ik('r',V((-.17,-.01,.785+lift+s)),(-1,.3,-.6)); fingers(a,24); look(a,yaw=yaw+wob(t,3),pitch=pitch+.7*wob(t,5),eyes=eyes); a.f=dict(browInnerUp=.12,eyeBlinkLeft=0); a.f.update(f or {}); apply(a)
def blinkf(t,*at): b=blink(t,*at); return dict(eyeBlinkLeft=b,eyeBlinkRight=b)
def doghead(D,yaw=0,pitch=0,roll=0,lid=0):
    D['head'].rotation_euler=rot(x=pitch,y=roll,z=yaw).to_euler()
    for l in D['lids']: l.rotation_euler=(-1.9+1.95*lid,0,0)
def talkw(f,t,env,vis):
    "jaw from the recorded loudness, visemes cycling"
    if 0<=t<len(env): f['jawOpen']=f.get('jawOpen',0)+min(.34,env[int(t)]*1.6); n=vis[int(t/4)%len(vis)]; f[n]=f.get(n,0)+min(.5,env[int(t)]*3)
import soundfile as _sf
def envl(n):
    a,sr=_sf.read(os.path.expanduser(f'~/w/snd/{n}.wav')); k=sr//24; e=np.array([np.sqrt(np.mean(a[i:i+k]**2)) for i in range(0,len(a)-k,k)]); return np.convolve(e,[.25,.5,.25],'same')
VS=['aa_02','ey_eh_uh_04','y_iy_ih_ix_06','ow_08','ey_eh_uh_04','w_uw_07']
SHOTS={}
def sh(n):
    def d(f): SHOTS[f.__name__]=(n,f); return f
    return d
@sh(72)
def b01(w):
    D=world(w,lone=False,pile=False,t_live=True); h=hopper(A0)
    def up(t): t=t+2; hopbody(w,h(t),t,-78); look(w.p,yaw=-6,pitch=4+2*wob(t)); w.p.f=dict(mouthSmileLeft=.25,mouthSmileRight=.25,browInnerUp=.2,**blinkf(t,30,58)); D['beans'].set(t); setpud(D['pud'],t)
    return up,lambda t:cam((K(t,(0,2.35),(72,2.05)),-2.35,1.25),(K(t,(0,2.75),(72,2.35)),2,.98),29,4,foc=(3,1.8,1))
@sh(44)
def b02(w):
    D=world(w,lone=False,pile=False,t_live=True); h=hopper(A0)
    def up(t): t=t+56; hopbody(w,h(t),t,-78); D['beans'].set(t); setpud(D['pud'],t)
    return up,lambda t:cam((K(t,(0,1.75),(44,1.55)),.62,.17),(K(t,(0,2.6),(44,2.1)),1.8,.22),34,3.2,foc=(K(t,(0,2.6),(44,2.0)),1.62,.2))
@sh(104)
def b03(w):
    world(w); fill((1.3,.5,1.8),(.95,2,1.35),9,.7,(1,.9,.78)); E=envl('w1'); c=B['curtain']; p=w.p
    def up(t):
        a=K(t,(34,0),(56,1)); w.at(.98,2.02,-40,tx=.3*wob(t)); w.body(4,twist=-14+26*a); g=K(t,(0,(.62,2.24,1.18)),(14,(.47,2.36,1.22)),(34,(.50,2.36,1.22)),(104,(.50,2.36,1.22))); w.reach('r',g,(-.8,.6,-1)); w.reach('l',(.285,-.10,.81),(.8,.7,-.6),True); fingers(p,K(t,(0,20),(14,50),(104,50)))
        look(p,yaw=K(t,(0,-14),(36,-14),(56,46),(104,46)),pitch=K(t,(0,0),(56,3)),eyes=(K(t,(26,0),(31,14),(44,14),(58,4)),0)); s=1-K(t,(24,0),(34,1)); p.f=dict(mouthSmileLeft=.8*s,mouthSmileRight=.8*s,cheekSquintLeft=.4*s,cheekSquintRight=.4*s,browInnerUp=.3+.3*a,eyeWideLeft=.5*(1-s)*(1-a*.6),eyeWideRight=.5*(1-s)*(1-a*.6),mouthPressLeft=.3*a,mouthPressRight=.3*a,**blinkf(t,16,48,92)); talkw(p.f,t-68,E,['ow_08']); bath.set_curtain(c,.03,.46+.02*K(t,(8,0),(20,1)))
    return up,lambda t:cam((K(t,(0,1.62),(104,1.52)),.62,1.40),(.93,2.0,1.33),46,2.6,foc=tuple(w.can.matrix_basis@V(p.pos('head'))))
@sh(44)
def b04(w):
    world(w)
    def up(t): w.at(-3,0,0); w.body(); w.rest()
    return up,lambda t:cam((K(t,(0,1.12),(44,1.22)),1.42,K(t,(0,.62),(44,.56))),(3.0,1.85,.05),30,3.2,foc=(2.1,1.6,.02))
@sh(98)
def b05(w):
    D=world(w,rug=True); E=envl('w2'); p=w.p; F,P_,T=trailA(); 
    def up(t):
        u=K(t,(10,0),(44,1)); d=K(t,(44,0),(58,1)); w.at(3.35,2.72,0,tx=0); x=4.05-1.45*u; w.body(K(t,(0,40),(44,46),(58,3)),twist=K(t,(0,24),(10,24),(44,-26),(58,0))); w.reach('r',(x*(1-d)+3.06*d,2.05*(1-d)+2.62*d,.46+.36*d),(-.7,.6,-.5)); w.reach('l',(x+.2 if d<.01 else (x+.2)*(1-d)+3.64*d,2.12*(1-d)+2.62*d,.50+.32*d),(.7,.6,-.5)); fingers(p,14)
        look(p,yaw=(1-d)*(20-40*u),pitch=K(t,(0,10),(44,10),(58,2)),eyes=(0,K(t,(44,6),(58,0)))); p.f=dict(browInnerUp=.25*d,mouthPressLeft=.3*(1-d),mouthPressRight=.3*(1-d),**blinkf(t,50,90)); talkw(p.f,t-60,E,VS); bath.set_rug(D['rug'],u,D['lumps'])
    return up,lambda t:cam((K(t,(0,2.75),(98,2.95)),-.95,1.32),(3.32,2.2,K(t,(0,.72),(44,.72),(62,.80))),33,3.2,foc=(3.35,K(t,(0,1.9),(44,1.9),(58,2.6)),K(t,(44,.5),(58,1.3))))
@sh(56)
def b06(w):
    r=RR(9); f=Fall(20,(LONE[0]+.13,LONE[1]+.20,.84),(-.12,-.18,.35),r); f.end[:2]=LONE; f.q1=Quaternion((0,0,1),.5); d=f.end[:2]-f.hit[:2]; f.p[:2]+=d*0
    D=world(w,rug=True,lone=False,pile=False,extra=[f]); pts=[(2.95-.38*i,1.98) for i in range(6)]; h=hopper(pts,-4); sp=puddles([(LONE[0]+.012,LONE[1]-.01,.026)],[31]); 
    def up(t): hopbody(w,h(t),t,-80); D['beans'].set(t); setpud(sp,t)
    return up,lambda t:cam((2.30+.0006*t,.98,.13),(LONE[0]+.02,LONE[1],K(t,(0,.13),(24,.06),(56,.045))),44,3.2,foc=(*LONE,.02))
CLP=lambda t:(LONE[0]+.005-K(t,(54,0),(100,.21))+.0016*math.sin(t*2.9)*(54<t<100),LONE[1]-.004-K(t,(58,0),(100,.10))+.0016*math.cos(t*3.7)*(54<t<100))
@sh(110)
def b07(w):
    D=world(w,rug=True,pile=False,clip=LONE); sp=puddles([(LONE[0]+.012,LONE[1]-.01,.026)])
    def up(t):
        w.at(2.40,2.12,0); w.body(12); w.rest(); x,y=CLP(t); u=max(0,(t-14)/24); z=.62-4.9*u*u; land=14+24*math.sqrt(.604/4.9); s=t-land
        if t<14: z=.62
        elif s>0: z=.018+.028*abs(math.sin(s*.75))*math.exp(-s/3.2)
        c=D['clip']; c.location=(x,y,max(.018,z)); bz=54<t<100; c.rotation_euler=((.08*math.sin(s*.9)*math.exp(-s/4) if s>0 else .15),(.12*math.sin(s*.7)*math.exp(-s/4) if s>0 else -.1)+.012*math.sin(t*2.6)*bz,.25+K(t,(54,0),(100,.85))+.03*math.sin(t*2.2)*bz); D['beans'].set(0)
        c.hide_render=False
        for o in c.children: o.hide_render=t<14
    return up,lambda t:cam((2.33,.92,.27),(K(t,(0,2.44),(54,2.44),(100,2.38)),1.47,K(t,(0,.05),(110,.03))),47,3.5,foc=(*LONE,.02))
@sh(56)
def b08(w):
    world(w,rug=True); p=w.p
    def up(t):
        w.at(2.40,2.12,0,tx=.4*wob(t)); w.body(9); w.rest(); a=K(t,(30,0),(42,1)); look(p,yaw=-10*K(t,(0,0),(26,1))-32*a,pitch=26-12*a,eyes=(-14*K(t,(26,0),(32,1)),K(t,(0,14),(26,14),(34,4)))); p.f=dict(mouthPressLeft=.55,mouthPressRight=.55,mouthFrownLeft=.25,mouthFrownRight=.25,browInnerUp=.35*(1-a),browOuterUpLeft=.7*a,**blinkf(t,20,26))
    return up,lambda t:cam((K(t,(0,2.18),(56,2.23)),1.12,1.24),(2.38,2.05,1.36),50,2.6,foc=tuple(w.can.matrix_basis@V(p.pos('head'))))
DG=(1.90,1.64)
@sh(100)
def b09(w):
    D=world(w,rug=True,dogat=DG,clip=CLP(110)); D['clip'].rotation_euler=(0,0,1.1); p=w.p; ks=((0,.62),(4,.62),(15,.98),(22,.98),(33,1.36),(40,1.36),(52,1.68),(58,1.68),(68,1.90),(100,1.90))
    def up(t):
        x=K(t,*ks); v=K(t+1,*ks)-K(t-1,*ks); D['dog'].location=(x,DG[1],0); D['dog'].rotation_euler=(0,math.radians(-v*50),0); doghead(D,yaw=v*60,roll=v*120+1.2*wob(t),pitch=1,lid=blink(t,26,80)); d=K(t,(72,0),(84,1)); cx=min(x,1.90)-.60-.05*d; w.at(cx,DG[1]+.16,62-20*d,z=.03*math.sin(math.pi*min(1,v*30)) if v>0 else 0,tx=5*min(1,v*30)); w.body(34-30*d)
        w.reach('l',(x-.02-.35*d,DG[1]+.30-.1*d,.60+.18*d),(.4,.9,-.4)); w.reach('r',(x-.16-.35*d,DG[1]+.06,.47+.32*d),(-.7,.3,-.6)); fingers(p,12); look(p,yaw=-10-12*d,pitch=K(t,(0,14),(72,14),(84,8)),eyes=(0,4)); p.f=dict(mouthPressLeft=.6*(1-d),mouthPressRight=.6*(1-d),browDownLeft=.35*(1-d),browDownRight=.35*(1-d),mouthSmileLeft=.35*d,mouthSmileRight=.35*d,**blinkf(t,30,86))
    return up,lambda t:cam((K(t,(0,1.35),(100,1.62)),-.85,.86),(K(t,(0,1.25),(100,1.58)),1.6,.70),34,3.2,foc=(1.6,1.6,.6))
@sh(68)
def b10(w):
    r=RR(5); ex=[]
    for x,y in((1.99,1.33),(1.80,1.30),(2.08,1.38)): f=Fall(-99,(x,y,FL+.001),(0,0,0),r); ex.append(f)
    D=world(w,rug=True,dogat=DG,extra=ex); tg=D['tongue']
    def up(t):
        w.at(1.25,1.80,42); w.body(4); w.rest(); g=K(t,(10,0),(20,1),(32,1),(42,0)); doghead(D,yaw=8*g,pitch=30*g+wob(t),roll=K(t,(44,0),(52,9),(68,9)),lid=blink(t,7,38)); l=52<t<62; tg.hide_render=not l; q=math.sin((t-52)/10*math.pi) if l else 0; tg.scale=(1.1,1+.12*q,1); tg.location=(0,.05*(1-q),.012*q)
    return up,lambda t:cam((K(t,(0,1.72),(68,1.78)),.36,.43),(1.90,1.52,.44),40,2.8,foc=(1.9,1.38,.52))
HEAP=(3.22,2.34)
def heap(live):
    r=RR(21); F=[]; 
    for i in range(130):
        a=r.uniform(0,6.28); q=.22*r.uniform(0,1)**.6; e=np.array((HEAP[0]+q*math.cos(a)*1.25,HEAP[1]+q*math.sin(a)*.75,FL+max(0,.17-q)*r.uniform(0,.42))); t0=r.uniform(76,90)
        if not live: F.append(Fall(-99,(*e[:2],e[2]+.001),(0,0,0),r,floor=e[2])); continue
        p=np.array((3.25+r.uniform(-.13,.13),2.37+r.uniform(-.03,.03),.83)); vz=r.uniform(.1,.7); f=Fall(t0,p,(0,0,vz),r,floor=e[2]); T_=f.t1+.35*(f.t2+.10); f=Fall(t0,p,((e[0]-p[0])/T_,(e[1]-p[1])/T_,vz),r,floor=e[2]); F.append(f)
    return F
@sh(110)
def b11(w):
    D=world(w,rug=True,dogat=DG,clip=CLP(110),extra=heap(True)); D['clip'].rotation_euler=(0,0,1.1); E=envl('w3'); p=w.p; pu=puddles([(*HEAP,.24)],[84])
    def up(t):
        k=K(t,(68,0),(76,1),(88,1),(98,0)); w.at(3.25,2.62,0,z=.0,tx=11*k+.4*wob(t)); w.body(4-7*k); w.rest(); a=K(t,(8,0),(18,1),(70,1),(78,0)); look(p,yaw=48*a,pitch=2+K(t,(90,0),(102,22)),eyes=(8*a*K(t,(4,0),(8,1)),0)); p.f=dict(browInnerUp=.3+.4*k,mouthPressLeft=.35,mouthPressRight=.35,eyeWideLeft=.6*k,eyeWideRight=.6*k,**blinkf(t,14,66,104)); talkw(p.f,t-42,E,VS); D['beans'].set(t); setpud(pu,t); doghead(D,yaw=K(t,(74,0),(86,40),(110,40)),lid=blink(t,30))
    return up,lambda t:cam((K(t,(0,2.65),(110,2.78)),-.75,1.12),(3.02,2.4,.80),32,3.2,foc=(3.25,2.5,1.1))
def dressed(w,**k): D=world(w,rug=True,dogat=DG,clip=CLP(110),**k); D['clip'].rotation_euler=(0,0,1.1); return D
@sh(88)
def b12(w):
    D=dressed(w,deskx=2.35,extra=heap(False)); puddles([(*HEAP,.24)]); p=w.p; ks=((0,2.36),(3,2.36),(16,2.62),(23,2.62),(37,2.90),(44,2.90),(60,3.20),(88,3.20))
    def up(t):
        x=K(t,*ks); v=K(t+1,*ks)-K(t-1,*ks); D['desk'].location=(x,DESK[1],0); d=K(t,(64,0),(74,1)); anchor(D,t,pitch=3-90*v*.6,yaw=-120*v,f=blinkf(t,34,72)); w.at(x-1.20,2.13,112-85*d,z=.03*math.sin(math.pi*min(1,v*30)) if v>0 else 0,tx=6*min(1,v*30)); w.body(28-24*d); xx=x-.80-.10*d
        w.reach('l',(xx,DESK[1]+.12,.80),(.7,.5,-.7)); w.reach('r',(xx-.02-.1*d,DESK[1]-.03-.1*d,.80),(-.7,.5,-.7)); fingers(p,12); look(p,yaw=-10*d,pitch=8*(1-d),eyes=(0,0)); p.f=dict(mouthPressLeft=.6*(1-d),mouthPressRight=.6*(1-d),browDownLeft=.4*(1-d),browDownRight=.4*(1-d),mouthSmileLeft=.3*d,mouthSmileRight=.3*d,**blinkf(t,20,78)); doghead(D,yaw=K(t,(0,20),(60,45)),lid=blink(t,50))
    return up,lambda t:cam((K(t,(0,2.3),(88,2.55)),-1.5,1.22),(K(t,(0,2.35),(88,2.75)),2.4,.82),32,3.6,foc=(2.8,2.5,1.1))
@sh(104)
def b13(w):
    D=dressed(w,deskx=DESK[0],extra=heap(False)); E=envl('a1'); p=w.p
    def up(t):
        f=dict(browInnerUp=.1,browOuterUpLeft=.35*K(t,(36,0),(44,1),(60,0)),browOuterUpRight=.35*K(t,(36,0),(44,1),(60,0)),**blinkf(t,8,38,94)); talkw(f,t-14,E,VS); s=K(t,(14,0),(22,1),(34,0),(46,1),(70,0),(82,1),(90,0)); anchor(D,t,pitch=2+4*s,yaw=2*math.sin(t*.11),f=f,lift=.004*s); w.at(1.98,2.62,38); w.body(3); w.rest(); n=K(t,(86,0),(91,1),(97,0)); look(p,yaw=-6,pitch=2+12*n); p.f=dict(mouthPressLeft=.4,mouthPressRight=.4,**blinkf(t,30,70))
    return up,lambda t:cam((K(t,(0,2.98),(104,3.04)),K(t,(0,.72),(104,.90)),1.24),(3.02,2.7,1.06),37,2.6,foc=(3.2,2.72,1.25))
def water(n,seed,box,mat=None):
    m=pm('waterst',(.85,.9,.95),.05,0,0); bsdf(m).inputs['Alpha'].default_value=.42; bsdf(m).inputs['Emission Color'].default_value=(.8,.88,.95,1); bsdf(m).inputs['Emission Strength'].default_value=.18; r=RR(seed); me=bpy.data.meshes.new('drop'); vs=[];fc=[]
    for z,q in((-.055,0),(-.03,.0011),(0,.0013),(.03,.0009),(.055,0)):
        for i in range(5): vs.append((q*math.cos(i*1.257),q*math.sin(i*1.257),z))
    for j in range(4):
        for i in range(5): fc.append((j*5+i,j*5+(i+1)%5,j*5+5+(i+1)%5,j*5+5+i))
    me.from_pydata(vs,[],fc); me.materials.append(m); o=[]
    for i in range(n):
        q=bpy.data.objects.new('wd',me); COL.objects.link(q); a=r.uniform(0,6.28); s=r.uniform(0,1)**.5; o.append((q,.065*s*math.cos(a),.065*s*math.sin(a),2.4*s*math.cos(a),2.4*s*math.sin(a),r.uniform(0,1)))
    def up(t,on=1,blockz=None):
        T_=.34
        for q,x,y,vx,vy,ph in o:
            u=((t/24/T_)*1.0+ph)%1*T_; X=.62+x+vx*.12*u*2; Y=3.12+y+vy*.12*u*2-.25*u; Z=1.94-3.6*u-4.9*u*u; q.location=(X,Y,Z); c=blockz(X,Y) if blockz else 0; q.hide_render=(not on) or Z<c+.03; q.rotation_euler=(-.05+vy*.03,vx*.05,0)
    return up
SHP=(.63,2.93)
def blockz(X,Y): d=math.hypot(X-SHP[0],Y-SHP[1]+.03); return 1.60 if d<.13 else 1.36 if d<.24 else 0
def rinse(w,fall=0):
    pass
@sh(92)
def b14(w):
    D=dressed(w,trail=False); W=water(420,3,None); E=envl('w4'); p=w.p; c=B['curtain']; fill((1.0,1.2,1.7),(.62,2.9,1.3),14,.7,(1,.9,.8))
    def up(t):
        w.at(*SHP,0,ty=.5*wob(t,0,.4)); w.body(2-3*K(t,(0,0),(20,1)),side=2*wob(t,1,.35)); q=K(t,(0,0),(24,1)); w.reach('l',(.17,-.13,1.0+.02*wob(t)),(1,.3,-.7),True); w.reach('r',(-.17,-.13,1.0+.02*wob(t)),(-1,.3,-.7),True); fingers(p,30); look(p,yaw=5*wob(t,0,.3),pitch=6-20*q); e=K(t,(8,0),(16,1),(80,1)); p.f=dict(eyeBlinkLeft=e,eyeBlinkRight=e,mouthSmileLeft=.75*q,mouthSmileRight=.75*q,browInnerUp=.45*q,cheekSquintLeft=.3*q,cheekSquintRight=.3*q); talkw(p.f,t-34,E,['aa_02','y_iy_ih_ix_06','ey_eh_uh_04']); W(t,1,blockz); bath.set_curtain(c,.03,K(t,(0,.42),(66,.42),(91,1.20)),t=t)
    return up,lambda t:cam((K(t,(0,.98),(92,.90)),1.32,1.42),(.66,2.9,1.30),46,2.8,foc=(.63,2.8,1.45))
@sh(60)
def b15(w):
    r=RR(31); F=[]
    for i in range(230):
        a=r.uniform(-math.pi,0) if i%4 else r.uniform(0,3.14); t0=6+54*r.uniform(0,1)**.7; F.append(Fall(t0,(SHP[0]+.232*math.cos(a),SHP[1]+.232*math.sin(a),.825),(math.cos(a)*r.uniform(.12,.45),math.sin(a)*r.uniform(.12,.45),r.uniform(0,.5)),r,floor=.02))
    D=dressed(w,trail=False,extra=F); W=water(420,3,None); ps=[tuple(o.location) for o in w.pack]; fill((1.1,1.5,1.4),(.62,2.8,.8),8,.6,(1,.9,.8))
    sa=next(o for o in w.can.children if o.name.startswith('sauce'))
    def up(t):
        w.at(*SHP,0,ty=.3*wob(t)); w.body(1); w.reach('l',(.17,-.13,1.12),(1,.3,-.7),True); w.reach('r',(-.17,-.13,1.12),(-1,.3,-.7),True); fingers(w.p,30); u=K(t,(0,0),(40,1)); sa.location.z=.030*u
        for i,(o,q) in enumerate(zip(w.pack,ps)): o.location=(q[0]*(1+.05*u),q[1]*(1+.05*u),q[2]+.030*u+.006*u*math.sin(t*.7+i))
        D['beans'].set(t); W(t,1,lambda x,y:.80 if math.hypot(x-SHP[0],y-SHP[1])<.22 else 0)
    return up,lambda t:cam((K(t,(0,.86),(60,.82)),1.95,1.16),(.64,2.76,.76),46,3.2,foc=(.64,2.72,.80))
_FL={}
class Flood:
    def __init__(s,w,off):
        s.H=np.load(os.path.expanduser('~/w/flood.npy'),mmap_mode='r'); s.off=off; n=s.H.shape[1]; r=RR(6); s.o=[]; s.e=[]
        for i in range(n): o=bpy.data.objects.new('fl',w.bm[i%4]); COL.objects.link(o); o.scale=(1.42,)*3; s.o.append(o); s.e.append((r.uniform(-.35,.35),r.uniform(-.35,.35),r.uniform(0,6.28)))
        sm=bath.saucem(); s.pu=[]
        for i,(x,y,a,b,t0,t1) in enumerate([(.72,2.0,.8,.6,10,90),(1.0,1.5,1.2,.95,50,170),(2.0,1.2,1.5,1.0,90,260),(3.0,1.5,1.1,.8,130,320)]):
            o=bpy.data.objects.new('fp',bath.blobmesh('fp%d'%i,40+i,sm,.012)); COL.objects.link(o); o.location=(x,y,.0006+.0003*i); s.pu.append((o,a,b,t0,t1))
    def set(s,t):
        f=min(len(s.H)-1,int(t+s.off)); P_=s.H[f]; Q=s.H[max(0,f-6)]
        for i,o in enumerate(s.o):
            p=P_[i]; h=p[2]<-1; o.hide_render=bool(h)
            if not h:
                e=s.e[i]; o.location=p; k=min(1,max(0,(p[2]-.03)/.05)); mv=0 if Q[i,2]<-1 else (p[0]-Q[i,0]+p[1]-Q[i,1]); o.rotation_euler=(e[0]*(1+2*k)-mv*1.2,e[1]*(1+2*k),e[2])
        for o,a,b,t0,t1 in s.pu: u=max(0,min(1,(f-t0)/(t1-t0))); u=1-(1-u)**2; o.hide_render=u<=0; o.scale=(max(.001,a*u),max(.001,b*u),1)
def closed(t,b=0): bath.set_curtain(B['curtain'],.03,1.42,bulge=(.7,.35,.10*b),t=t)
@sh(120)
def b16(w):
    D=dressed(w,deskx=DESK[0],trail=False,pile=False,lone=False); bath.set_rug(D['rug'],1,D['lumps']); fl=Flood(w,0)
    def up(t):
        w.at(*SHP,0); w.body(); w.rest(); closed(t,K(t,(0,0),(20,1),(120,1))+.1*wob(t,0,2)); fl.set(t); a=K(t,(30,0),(42,1)); doghead(D,yaw=-38*a+K(t,(80,0),(92,38)),pitch=14*a,lid=blink(t,24,70)); anchor(D,t,yaw=-34*K(t,(50,0),(62,1),(96,1),(108,0)),pitch=3+6*K(t,(50,0),(62,1),(96,1),(108,0)),f=blinkf(t,20,58,100))
    return up,lambda t:cam((K(t,(0,1.55),(120,1.95)),K(t,(0,-1.95),(120,-2.3)),1.18),(K(t,(0,1.5),(120,1.95)),2.2,.72),29,4.5,foc=(1.4,1.9,.4))
@sh(100)
def b17(w):
    D=dressed(w,deskx=DESK[0],trail=False,pile=False,lone=False); fl=Flood(w,196); E=envl('a2'); E2=envl('a3')
    def up(t):
        w.at(*SHP,0); w.body(); w.rest(); closed(t,1); fl.set(t); l=K(t,(40,0),(48,1),(58,1),(65,0)); f=dict(browInnerUp=.15+.2*l,**blinkf(t,42,66,94)); talkw(f,t-4,E,VS); talkw(f,t-68,E2,['y_iy_ih_ix_06','ey_eh_uh_04']); anchor(D,t,pitch=3+26*l,yaw=-16*l,eyes=(0,8*l),f=f)
    return up,lambda t:cam((K(t,(0,2.95),(100,3.0)),K(t,(0,.15),(100,.38)),1.22),(3.0,2.6,.68),27,3,foc=(3.2,2.72,1.2))
@sh(124)
def b18(w):
    D=dressed(w,deskx=DESK[0],trail=False,pile=False,lone=False); fl=Flood(w,230); E=envl('w5'); p=w.p; c=B['curtain']; fill((.5,.6,1.5),(.35,2.4,1.3),10,.6,(1,.9,.8))
    def up(t):
        o=K(t,(28,0),(40,1)); w.at(.40,2.93,0); w.body(4+40*o,side=-4*o); w.reach('l',(.62,2.40,1.02) if o>.5 else (.17+.4,-.13+2.9,1.0),(1,.3,-.7)); w.reach('r',(-.2,-.12,.92),(-1,.3,-.7),True); fingers(p,45); look(p,yaw=34*K(t,(42,0),(52,1)),pitch=-34*o,eyes=(6*o,0)); p.f=dict(browInnerUp=.55,mouthPressLeft=.3,mouthPressRight=.3,**blinkf(t,46,88,110)); talkw(p.f,t-58,E,VS); bath.set_curtain(c,.03+.56*o,1.42,bulge=(.9,.35,.06),t=t); fl.set(t)
        g=K(t,(84,0),(94,1),(106,1),(114,0)); doghead(D,pitch=34*g+4*math.sin(t*1.3)*g*(t>94),yaw=-6*g+18*K(t,(20,0),(30,1),(84,1),(92,0)),lid=blink(t,40,116)); anchor(D,t,pitch=3,yaw=0,f=blinkf(t,30,74,112))
    return up,lambda t:cam((K(t,(0,1.45),(124,1.60)),K(t,(0,-1.25),(124,-1.6)),1.24),(K(t,(0,1.45),(124,1.62)),2.2,.86),30,4.5,foc=(1.2,2.1,.9))
B=None
def main(name,frames=None,res=(1024,576),spp=7,out=os.path.expanduser('~/w/fr')):
    global B; import time; n,fn=SHOTS[name]; bath.textures(); B=bath.room(COL); w=W3(); up,cm=fn(w); render_setup(spp,res,int(os.environ.get('NT','4'))); os.makedirs(out,exist_ok=True)
    if name in('b01','b02','b14','b15','b06'): S.render.use_motion_blur=False
    for f in(frames if frames is not None else range(n)):
        q=f'{out}/{name}_{f:04d}.jpg'
        if os.path.exists(q) and 'test' not in out: continue
        t=time.time(); S.frame_set(f); up(f); apply(w.p); bpy.context.view_layer.update(); cm(f); S.cycles.seed=f; S.render.filepath=q; bpy.ops.render.render(write_still=True); print('DONE',name,f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='test': main(sys.argv[2],[int(x) for x in sys.argv[3].split(',')],(512,288),5,'/tmp/test')
    elif sys.argv[1]=='prev': main(sys.argv[2],range(0,SHOTS[sys.argv[2]][0],4),(256,144),3,'/tmp/prev')
    elif sys.argv[1]=='len': print(sum(v[0] for v in SHOTS.values()),{k:v[0] for k,v in SHOTS.items()})
    else: main(sys.argv[1],range(*map(int,sys.argv[2].split(':'))) if len(sys.argv)>2 else None)
