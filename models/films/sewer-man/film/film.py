import sys,json;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from shop import *
import soundfile as sf
FPS=24;LN=json.load(open('~/w/tts/lines.json'))
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
# ---- lip sync: phonemes spread over the recorded line, scaled by its loudness
VIS={'aa_02':'aɑæʌɐɒ','ow_08':'oɔʊə','w_uw_07':'uwʃʒɹɚɜ','ey_eh_uh_04':'eɛ','y_iy_ih_ix_06':'iɪjstzdnlɡkθð'}
def track(k):
    a,sr=sf.read(f'~/w/tts/{k}.wav');n=int(len(a)/sr*FPS)+2;env=np.array([np.sqrt((a[max(0,int((i-.5)/FPS*sr)):int((i+.5)/FPS*sr)+1]**2).mean()) if i/FPS*sr<len(a) else 0 for i in range(n)]);env=np.clip(env/(env.max()*.55),0,1)
    seq=[]
    for c in LN[k]['ph']:
        if c in 'ˈˌ':continue
        if c=='ː':
            if seq:seq[-1][1]+=.7
            continue
        w=2.6 if c in '.,!?' else .25 if c==' ' else 1.5 if c in 'aɑæʌɐɒoɔʊəuɚɜeɛiɪ' else .9
        seq.append([c,w])
    tot=sum(w for _,w in seq);o={v:np.zeros(n) for v in list(VIS)+['mbp']};x=0
    for c,w in seq:
        t0,t1=x/tot*n,(x+w)/tot*n;x+=w
        v='mbp' if c in 'mbpfv' else next((v for v in VIS if c in VIS[v]),None)
        if v:
            cen=(t0+t1)/2;wd=max((t1-t0)*.6,.9);o[v]+=np.exp(-((np.arange(n)-cen)/wd)**2)
    out=[]
    for i in range(n):
        d={v:float(min(1,o[v][i])*(.25+.75*env[i])*.9) for v in VIS};m=float(min(1,o['mbp'][i]))
        d={v:x*(1-.85*m) for v,x in d.items()};d['jawOpen']=.22*float(env[i])*(1-m);d['mouthPressLeft']=d['mouthPressRight']=.35*m;out.append(d)
    return out
TR={k:track(k) for k in LN}
def talk(k,t):
    i=t*FPS;tr=TR[k];return dict(tr[int(i)]) if 0<=i<len(tr)-1 else {}
def blink(t,seed=0,every=3.1):
    u=(t+seed)%every;return max(0,1-abs(u-.1)/.09) if u<.22 else 0
def mix(*ds):
    o={}
    for d in ds:
        for k,v in d.items():
            for q in([k+'Left',k+'Right'] if k in('browDown','eyeBlink','eyeSquint','eyeWide','mouthFrown','mouthPress','cheekSquint','mouthSmile','browOuterUp') else [k]):o[q]=o.get(q,0)+v
    return o
# ---- build
M=room();lights();SM=SewerMan();DB=cashier();NG=8;GN=[Gnome(i) for i in range(NG)]
BX=Box(M['cb'],M['lid']);PP=Pizza('pineapple');OK_=Pizza('pepperoni');EX=[]
SH=new('bigshoe',SM.shoe_co*1.15,SM.shoefaces[0],SM.shoemat_brown,True,SM.shoefaces[1]);GR=grate(SM.iron,r=.19,th=.03)
PEPS=[]
pm=Pizza.mats['pepperoni']
for k in range(7):
    a=k*.9;r_=0 if k==6 else .115;bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.026,depth=.004);o=bpy.context.object;o.data.materials.append(pm);PEPS.append((o,r_*math.cos(a*1.16),r_*math.sin(a*1.16)))
cm=noise_mat('crumb',(.5,.26,.1),(.3,.12,.04),40,.8);CR=[]
for k in range(26):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=R.uniform(.002,.006));o=bpy.context.object;o.data.materials.append(cm);CR.append((o,R.uniform(-.19,.19),R.uniform(-.19,.19)))
def content(kind=None,taken=()):
    """what is in the box; everything follows the box"""
    x,y,z=BX.root.location;z+=.005;rz=BX.root.rotation_euler.z;T_=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')
    for p,n in((PP,'pineapple'),(OK_,'pepperoni')):
        p.root.matrix_world=T_
        for i,s in enumerate(p.slices):s.hide_render=kind!=n or i in taken
    SH.hide_render=kind!='shoe';SH.matrix_world=T_@Matrix.Rotation(.9,4,'Z')@Matrix.Translation((0,.13,0));GR.hide_render=kind!='grate';GR.matrix_world=T_@Matrix.Translation((0,0,.016))
    for o,a,b in PEPS:o.hide_render=kind!='grate';o.matrix_world=T_@Matrix.Translation((a,b,.031))
    for o,a,b in CR:o.hide_render=kind!='crumbs';o.matrix_world=T_@Matrix.Translation((a,b,.004))
# ---- Sewer Man on his route
RT,RL=spline([(3.2,-13,0),(2.6,-10,0),(1.9,-7.6,0),(1.6,-6,0),(1.6,-4.9,0),(1.5,-4.1,0),(.6,-3.5,0),(-.7,-3.5,0),(-1.4,-2.9,0),(-1.0,-2.2,0),(.2,-2.2,0),(1.1,-1.9,0),(1.0,-1.35,0),(.35,-1.12,0),(0,-.85,0),(0,-.52,0)],1500)
def route(s):
    i=np.clip(s/RL,0,1)*(len(RT)-1);j=int(min(i,len(RT)-2));return RT[j]+(RT[j+1]-RT[j])*(i-j)
RD=np.linspace(0,RL,len(RT))
BL=8.2
def sewer(s=RL,t=0,z=1.0,face={},look=(0,0),lean=0,yaw=None,arms='side',wig=0,tap=0,spread=0,L=(None,None)):
    p=route(s);q=route(s-.25)
    if yaw is None:
        d=route(s)-route(s-.5);yaw=math.atan2(d[1],d[0])-math.pi/2;yaw*=1-ss(RL-1.2,RL,s)
    sw=.018*math.sin(t*1.7);sx=.05*wig*math.sin(s*3.1)
    fw=np.array([-math.sin(yaw),math.cos(yaw)]);sd=np.array([fw[1],-fw[0]])
    base=p[:2]+sd*(sw+sx)
    SM.reset();SM.arm.matrix_world=Matrix.Translation((*base,z))@Matrix.Rotation(yaw+math.pi,4,'Z')
    br=1.2*math.sin(t*1.5)
    SM.rot('spine_01',x=lean*.5,y=-3*math.sin(s*3.1)*wig);SM.rot('spine_02',x=lean*.3+br*.3);SM.rot('spine_03',x=lean*.2-br*.4)
    SM.rot('neck_01',x=look[1]*.4-lean*.4,z=look[0]*.4);SM.rot('head',x=look[1]*.6-lean*.5,z=look[0]*.6,y=1.5*math.sin(t*1.1))
    for k,g in(('l',1),('r',-1)):
        if arms=='counter':SM.reach(k,(.24*g,-.40,1.13-z),pole=(g,.6,-.3),hand=(-.25*g,-1,-.12));SM.curl(k,14)
        elif arms=='rage':
            u=spread;SM.reach(k,(.24*g+.30*g*u,-.40+.06*u,(1.13-z)*(1-u)+.50*u),pole=(g,.6,-.6),hand=(.2*g,-.3-.7*(1-u),u));SM.curl(k,14+24*u)
        elif arms=='plead':
            u=spread;SM.reach(k,((.24+.10*u)*g,-.40,(1.13-z)*(1-u)+.28*u),pole=(g,.5,-.8),hand=(.5*g*u,-1,.2*u));SM.curl(k,14)
        else:SM.reach(k,(.36*g,-.02+.04*math.sin(t*2+g),-.02),pole=(g,.8,0),hand=(.05*g,-.25,-1));SM.curl(k,22)
    f=mix(dict(eyeBlink=blink(t,.7),eyeSquint=.15,browDown=.12),face);SM.apply(f)
    bk=-fw
    h=z+.12
    pts=[(*(base+bk*.02+sd*.03*math.sin(t*1.3)),h*.62),(*(p[:2]+bk*.05),h*.30),(*(p[:2]*.45+q[:2]*.55+bk*.02),.17)]
    x=.62;k=0
    while x<BL-h:
        c=route(s-x);d=route(s-x+.1)-route(s-x-.1);d/=np.linalg.norm(d)+1e-9;am=.05*math.sin((s-x)*4.0)*min(1,x/1.5)
        pts.append((c[0]-d[1]*am,c[1]+d[0]*am,.138-.075*ss(BL-h-1.4,BL-h,x)));x+=.38
    # tail tip lifts for foot tapping
    a=np.array(pts[-1]);a[2]=.085+tap*.05;pts[-1]=tuple(a)
    SM.body(pts);SM.finish();
    if tap:SM.shoe.matrix_world=SM.shoe.matrix_world@Matrix.Rotation(-tap*.35,4,'X')
def deb(t=0,face={},look=(0,0),hands='rest',push=None,x=0,lean=0):
    DB.reset();DB.arm.matrix_world=Matrix.Translation((x,1.02,.90))
    DB.rot('spine_02',x=lean*.6+.6*math.sin(t*1.4));DB.rot('spine_01',x=lean*.4);DB.rot('neck_01',x=look[1]*.4,z=look[0]*.4);DB.rot('head',x=look[1]*.6,z=look[0]*.6,y=4)
    for k,g in(('l',1),('r',-1)):
        if push is not None:SM_=0;DB.reach(k,(push[0]-x+.20*g,push[1]-1.02+.24,push[2]-.90),pole=(g,.6,-.4),hand=(-.1*g,-1,-.1));DB.curl(k,20)
        else:DB.reach(k,(.17*g,-.33,.185),pole=(g,.6,-.3),hand=(-.5*g,-1,-.1));DB.curl(k,16)
    DB.apply(mix(dict(eyeBlink=blink(t,1.9,3.7),eyeSquint=.15,mouthFrown=.12),face))
    m=Matrix.Translation(DB.pos('spine_03'))@DB.glob('spine_03').to_4x4()@Matrix.Translation(-DB.head['spine_03']);DB.tag.matrix_world=DB.arm.matrix_world@m@DB.tag_rest
def nognomes(k=0):
    for g in GN[k:]:
        for o in g.all:o.hide_render=True
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt)
    loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
HEAD=(0,-.52,1.86);DH=(0,.98,1.62);BXY=(0,.20)
STERN=dict(browDown=.35,mouthFrown=.15)
# ---- shots:  name, seconds, function(t)
def A(t):
    s=RL-8.0+8.0*ss(-.6,5.2,t)
    sewer(s,t,wig=1);deb(t,look=(-25,0));BX.set(0,.2,show=False);content();nognomes()
    p=route(s);cam((-3.0+.1*t,-.35-.05*t,1.75),(p[0]*.55+.05,p[1]*.6-.55,1.12),22,focus=(p[0],p[1],1.6),fs=4)
def sm_med(line,off,face={},cl=0,kind=None,lid=100,x=.62,**kw):
    def f(t):
        T=talk(line,t-off) if line else {}
        nod=2.5*math.sin(t*5)*(sum(T.values())>.2);sewer(t=t,arms='counter',face=mix(T,STERN,face),look=(-6,4+nod),**kw)
        deb(t);BX.set(*BXY,lid=lid,show=kind is not None);content(kind);nognomes()
        cam((x-.06*t*.5,.95-.35*cl,1.74),(0,-.52,1.70+.09*cl),38+26*cl,focus=HEAD,fs=2.4,t=t)
    return f
def db_med(line,off,face={},cl=0,kind=None,x=-.62,push=False,look=(6,3)):
    def f(t):
        T=talk(line,t-off) if line else {}
        deb(t,face=mix(T,face),look=(look[0]*-1,look[1]+1.5*math.sin(t*4)*(sum(T.values())>.2)));sewer(t=t,arms='counter',face=STERN)
        BX.set(*BXY,lid=185,show=kind is not None);content(kind);nognomes()
        cam((x+.06*t*.5,-.62+.3*cl,1.72),(.02,1.0,1.50+.08*cl),50+18*cl,focus=DH,fs=2.4,t=t)
    return f
def insert(kind,thunk=False):
    def f(t):
        y=.42-.22*ss(0,.35,t);l=104*ss(.45,.95,t);sewer(t=t,arms='counter',face=STERN,look=(0,24));deb(t,push=(0,y,1.09) if t<.6 else None,look=(0,18))
        BX.set(0,y,lid=l);content(kind if l>30 else None);nognomes()
        cam((.42-.05*t,-.42+.05*t,1.66),(0,.17,1.08),38,focus=(0,.2,1.08),fs=4,t=t)
    return f
def tapshot(t):
    k=max(0,math.sin(t*2*math.pi*2.2));sewer(t=t,arms='counter',tap=k,face=STERN);deb(t);BX.set(*BXY,show=False);content();nognomes()
    c=Vector(SM.path[-1]);cam((c.x-.95+.05*t,c.y+.75,.30),(c.x+.05,c.y,.12),50,focus=c,fs=4,t=t)
def yell(t):
    u=ss(.75,1.25,t);T=talk('s6',t-1.0);y=ss(1.0,1.15,t)*(1-ss(2.15,2.6,t))
    T={k:min(1.2,v*1.5) for k,v in T.items()}
    sewer(t=t*.6,z=1.0+.62*u,arms='rage',spread=u,lean=-4+12*u,look=(0,2+8*u),face=mix(T,dict(browDown=.35+.8*u,mouthFrown=.3,jawOpen=.35*y,eyeWide=.5*u,cheekSquint=.4*y)))
    deb(t,look=(0,-16*u),face=dict(browInnerUp=.35*u));BX.set(*BXY,lid=104);content('grate');nognomes()
    cam((.95-.1*t,1.72,1.52),(0,-.45,1.74+.50*u),34,focus=(0,-.5,1.8+.6*u),fs=4,shake=y,t=t)
def final_box(t):
    T=talk('c6',t-.75);y=.42-.22*ss(.1,.5,t);u=1-ss(0,.9,t);l=104*ss(1.85,2.35,t)
    sewer(t=t,z=1.0+.45*u,arms='counter',face=STERN,look=(0,18));deb(t,face=T,push=(0,y,1.09) if t<1.9 else None,look=(-6,4));BX.set(0,y,lid=l);content('pepperoni');nognomes()
    cam((-1.05+.05*t,-.95,1.92),(.0,.55,1.33),33,focus=(0,.75,1.5),fs=5,shake=.35*ss(1.6,2.4,t),t=t)
def hears(t):
    u=ss(.35,.75,t);sewer(t=t+.9,arms='counter',look=(-6-50*u,8-10*u),face=dict(browInnerUp=.7*u,eyeWide=.35*u,browDown=.2*(1-u)));deb(t,look=(20*u,0));BX.set(*BXY,lid=104);content('pepperoni');nognomes()
    cam((.55,.75,1.72),(0,-.52,1.78),55,focus=HEAD,fs=2.8,shake=.4,t=t)
GP=[]
def grun(i,t,x0=0):
    """gnome i: from outside the door to the counter"""
    st=i*.23;s=(t-st)*3.3;a=GPATH[i%3];C,L=a;s0=max(0,min(L,s));j=int(s0/L*(len(C)-1));j2=min(j+4,len(C)-1);j1=max(0,j2-6);d=C[j2]-C[j1];return C[j],math.atan2(d[1],d[0])+math.pi/2,s,L
GPATH=[spline(p,300) for p in([(1.6,-6.5,0),(1.6,-4.6,0),(1.9,-3,0),(1.7,-1.3,0),(.9,-.35,0)],[(1.4,-6.5,0),(1.45,-4.6,0),(.4,-2.9,0),(-.7,-1.5,0),(-1.0,-.35,0)],[(1.8,-6.5,0),(1.75,-4.6,0),(2.4,-3,0),(2.1,-1.2,0),(1.6,-.35,0)])]
def hop(x,y):
    """height of the floor or of the snake body under a gnome"""
    d=np.min(np.hypot(SM.path[:,0]-x,SM.path[:,1]-y)[SM.path[:,2]<.3]);return .30*math.exp(-(d/.30)**2)
def gnomes_in(t):
    sewer(t=t,arms='counter',look=(-52,8),face=dict(browInnerUp=.8,eyeWide=.4),z=1.0);deb(t,look=(15,6));BX.set(*BXY,lid=104);content('pepperoni')
    for i,g in enumerate(GN):
        c,yaw,s,L=grun(i,t);b=g.run(s*7.5+i);g.put(c[0],c[1],hop(c[0],c[1])+b,yaw,show=s>0,jaw=.5+.3*math.sin(t*20+i))
    cam((-.55+.25*t,-1.45,.62),(1.45-.22*t,-4.6+.7*t,.55),26,focus=(1.4,-3.4+.5*t,.4),fs=5.6,shake=.5,t=t)
SL=[(.42,.04,-1.9),(-.30,.50,.35),(.02,.54,0),(.33,.50,-.35),(.50,.28,-1.4),(-.52,.32,1.1),(.78,.10,-1.6),(.72,.46,-1.0)]
def feast(t,t0=0,left=True):
    """gnomes on the counter; slices go from the box to the hands"""
    taken=[]
    for i,g in enumerate(GN):
        x,y,yaw=SL[i];grab=.25+i*.28;q=t+t0
        h,a=g.eat(q,i*1.7);yw=math.atan2(-(x-0),(y-.2))*0+yaw
        jump=max(0,1-(q/.35)) if i<0 else 0
        g.put(x,y,1.05+.02*abs(math.sin(q*8+i)),yw,jaw=.25+.55*a)
        if q>grab:
            taken.append(i);u=ss(grab,grab+.22,q);s=OK_.slices[i];eaten=min(1,(q-grab)/3.0)
            W_=g.arm.matrix_world@(h+Vector((0,-.10-.10*(1-a),-.07-.05*(1-a))));fw=Vector((math.sin(yw),-math.cos(yw),0))
            am=i*math.pi/4+math.pi/8;tip=math.atan2(-fw.y,-fw.x)
            sc_=max(.05,.85*(1-.75*eaten));D=Matrix.Translation(W_)@Matrix.Rotation(tip-am,4,'Z')@Matrix.Scale(sc_,4)@Matrix.Translation(Vector((math.cos(am),math.sin(am),0))*-.07)
            O=OK_.root.matrix_world.copy();l=O.lerp(D,u);l.translation.z+=.12*math.sin(math.pi*u);HOLD.append((s,l))
    return taken
HOLD=[]
def eatshot(t):
    HOLD.clear();sewer(t=t,arms='rage',spread=.45,z=1.08,look=(12*math.sin(t*2.6),20),face=dict(browInnerUp=.9,eyeWide=.6,jawOpen=.35));deb(t,look=(10*math.sin(t*1.5),16));BX.set(*BXY,lid=185);content('pepperoni');feast(t)
    for s,m in HOLD:s.matrix_world=m
    cam((-1.62+.08*t,-.98,1.78),(.10,.10,1.47),25,focus=(.1,.35,1.45),fs=5.6,t=t)
def empty(t):
    sewer(t=t,arms='counter',look=(0,24),face=STERN);deb(t);BX.set(*BXY,lid=185);content('crumbs');nognomes()
    g=GN[0];g.reset();u=ss(.35,.75,t)*(1-ss(1.15,1.5,t));g.rot('spine_01',x=38*u+8);g.reach('r',(-.05,-.75,.10),pole=(-1,.3,0)) if u>.01 else None;h=g.eat(t,0) if u<=.01 else None;g.put(-.47+.06*u,.22,1.05,math.pi/2,jaw=.2+.3*abs(math.sin(t*10)))
    cam((.30-.04*t,-.28,1.60),(-.10,.21,1.13),34,focus=(0,.2,1.08),fs=4,t=t)
def hatgnome(t):
    """one gnome has settled on the grate, still chewing"""
    nognomes();g=GN[2];g.reset();a=.5+.5*math.sin(t*8)
    for k,q in(('l',1),('r',-1)):g.rot('thigh_'+k,x=-88,y=-12*q);g.rot('calf_'+k,x=70)
    h=g.pos('head')+g.glob('head')@Vector((0,-.21,.085))
    for k,q in(('l',1),('r',-1)):g.reach(k,h+Vector((.06*q,-.07-.03*a,-.06-.03*a)),pole=(q,.3,-.8),hand=(-.6*q,-.3,.6));g.curl(k,35)
    c=SM.grate.matrix_world.translation;g.put(c.x,c.y,c.z-.83*g.k+.028,math.pi,jaw=.15+.45*a)
    s=OK_.slices[2];s.hide_render=False;am=2*math.pi/4+math.pi/8;s.matrix_world=Matrix.Translation(g.arm.matrix_world@(h+Vector((0,-.13-.03*a,-.06-.02*a))))@Matrix.Rotation(-math.pi/2-am,4,'Z')@Matrix.Scale(.5,4)@Matrix.Translation(Vector((math.cos(am),math.sin(am),0))*-.07)
def complain(line,off,wide,**k):
    def f(t):
        T=talk(line,t-off);n=2.5*math.sin(t*5)*(sum(T.values())>.2);u=ss(off,off+.4,t) if line=='s8' else 0
        sewer(t=t,arms='plead',spread=u,face=mix(T,dict(browInnerUp=.75,mouthFrown=.35)),look=(-6,2+n));deb(t);BX.set(*BXY,lid=185);content('crumbs');hatgnome(t)
        cam((.66-.05*t,1.02,1.80),(0,-.52,2.02 if wide else 2.0),29 if wide else 33,focus=HEAD,fs=3.2,t=t)
    return f
def stare(t):
    T=talk('s9',t-1.5);sewer(t=t+2,arms='counter',face=mix(T,dict(browDown=.55,eyeSquint=.3,mouthFrown=.25)),look=(-4,5));deb(t);BX.set(*BXY,lid=185);content('crumbs');hatgnome(t)
    cam((.34-.012*t,.62-.05*t,1.80),(0,-.52,1.80),46+1.2*t,focus=(0,-.63,1.85),fs=3.2,t=t)
def last(t):
    T=talk('c9',t-.55);deb(t,face=T,look=(-6,3));sewer(t=t,arms='counter',face=dict(browDown=.5),look=(0,5+22*ss(1.9,2.6,t)));BX.set(*BXY,lid=185);content('crumbs');hatgnome(t)
    cam((-2.35+.05*t,.08,1.62),(.0,.18,1.70),30,focus=(0,.9,1.6),fs=8,t=t)
d=lambda k:LN[k]['dur']
SHOTS=[('A',5.6,A),('s1',d('s1')+.5,sm_med('s1',.2)),('c1',d('c1')+.6,db_med('c1',.25)),
('i1',1.7,insert('pineapple')),('s2',d('s2')+.65,sm_med('s2',.3,cl=.6,kind='pineapple',look0=0) if 0 else sm_med('s2',.3,cl=.6,kind='pineapple')),('c2',d('c2')+.8,db_med('c2',.35,kind='pineapple',cl=.5)),('s3',d('s3')+.4,sm_med('s3',.2,cl=.6,kind='pineapple')),
('i2',1.6,insert('shoe')),('s4',d('s4')+.7,sm_med('s4',.35,cl=.6,kind='shoe',face=dict(browDown=.2))),('c4',d('c4')+.7,db_med('c4',.3,kind='shoe',cl=.5)),
('tap',1.5,tapshot),('i3',1.8,insert('grate')),('s5',d('s5')+.7,sm_med('s5',.4,cl=.8,kind='grate',face=dict(browDown=.35))),('c5',d('c5')+.8,db_med('c5',.3,kind='grate',cl=.8)),
('yell',3.0,yell),('final',2.9,final_box),('hears',1.2,hears),('run',3.0,gnomes_in),('eat',3.6,eatshot),('empty',1.7,empty),
('s7',d('s7')+.6,complain('s7',.35,True)),('s8',d('s8')+.5,complain('s8',.2,False)),('c8',d('c8')+.6,db_med('c8',.3,kind='crumbs',cl=.5)),('s9',d('s9')+2.2,stare),('last',3.4,last)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
def setup(w=1280,h=720,spp=20,threads=0):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=2;c.diffuse_bounces=2;c.glossy_bounces=1;c.transmission_bounces=1;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.2
    r.image_settings.file_format='JPEG';r.image_settings.quality=95
    if threads:r.threads_mode='FIXED';r.threads=threads
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    HOLD.clear();
    for s in OK_.slices:s.matrix_basis=Matrix.Identity(4)
    fn((f-a)/FPS);bpy.context.scene.render.filepath=out;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import time
    print('TOTAL',TOTAL,TOTAL/FPS,flush=True)
    json.dump([(n,a,k) for n,a,k,_ in ED],open('edit.json','w'))
    if sys.argv[1]=='test':
        setup(960,540,8,int(sys.argv[2]));want=sys.argv[3].split(',')
        for w in want:
            n,_,u=w.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];t0=time.time();f=a+int(float(u or .5)*(k-1));draw(f,f'~/w/t_{n}_{u or .5}.jpg');print(w,round(time.time()-t0,1),flush=True)
    else:
        part,parts,W_,spp,th=map(int,sys.argv[2:7]);setup(W_,W_*9//16,spp,th);import os
        for f in range(TOTAL):
            o=f'~/w/fr/{f:05d}.jpg'
            if (f//24)%parts!=part or os.path.exists(o):continue
            draw(f,o)
