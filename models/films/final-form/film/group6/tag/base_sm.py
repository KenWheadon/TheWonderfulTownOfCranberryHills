import sys,json;sys.path.insert(0,'~/w/sm')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from shop import *
import soundfile as sf
FPS=24;LN=json.load(open('~/w/sm/tts/lines.json'))
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
# ---- lip sync: phonemes spread over the recorded line, scaled by its loudness
VIS={'aa_02':'aɑæʌɐɒ','ow_08':'oɔʊə','w_uw_07':'uwʃʒɹɚɜ','ey_eh_uh_04':'eɛ','y_iy_ih_ix_06':'iɪjstzdnlɡkθð'}
def track(k):
    a,sr=sf.read(f'~/w/sm/tts/{k}.wav');n=int(len(a)/sr*FPS)+2;env=np.array([np.sqrt((a[max(0,int((i-.5)/FPS*sr)):int((i+.5)/FPS*sr)+1]**2).mean()) if i/FPS*sr<len(a) else 0 for i in range(n)]);env=np.clip(env/(env.max()*.55),0,1)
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
