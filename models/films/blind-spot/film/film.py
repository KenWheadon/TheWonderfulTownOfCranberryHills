"""Blind Spot. The shots are the s_ functions; SHOTS is the list with their seconds.
film.py test WIDTH SAMPLES name@seconds,...   film.py render WIDTH SAMPLES THREADS name name ...   film.py list"""
import sys;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
import os,time
from PIL import Image
if os.environ.get('NOTEX'):Image.Image.save=lambda *a,**k:None   # parallel renders share the finished textures
W_='~/w/'
from sets import *
import clinic as cl,cast2 as c2
from clinic import P,CX,DX,CH
OUT0=set(bpy.data.objects);G=build();lights()
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in('bin','binl','h1','h2','h3','fill'):bpy.data.objects.remove(o)
for o in G.nsign:bpy.data.objects.remove(o)
for i,o in enumerate(G.cars+[G.truck]):
    P_=[(6.15,7.5),(6.15,-7.2),(6.15,-13.4),(6.15,14.5)]
    if i<4:o.location=(*P_[i],0);o.rotation_euler=(0,0,math.pi)
    else:
        for c in o.children:c.hide_render=True
        o.hide_render=True
openbin(-2.6,-2.9);bench(-2.0,3.2)
def _s1(d,w,h):d.text((w/2,h*.5),'EYE DOCTOR',font=font(int(h*.72)),fill=(246,240,214),anchor='mm')
def _s2(d,w,h):d.rectangle((12,12,w-13,h-13),outline=(24,60,110),width=14);d.text((w/2,h*.32),'WALK-INS',font=font(150),fill=(24,60,110),anchor='mm');d.text((w/2,h*.70),'WELCOME',font=font(150),fill=(200,40,30),anchor='mm')
sign('s_eye',3.3,.62,_s1,(20,86,104),1600);sign('s_walk',.62,.36,_s2,(248,246,238),900)
box('sbx',XN,XN+.16,-1.7,1.7,2.84,3.50,M.frame);wallsign('sg1',XN+.165,-1.65,1.65,2.86,3.48,1,mat('s_eye',TX+'s_eye.png',rough=.45));WI=wallsign('sg2',XN+.052,-.40,.40,1.98,2.44,1,mat('s_walk',TX+'s_walk.png',rough=.6))
STREET=[o for o in bpy.data.objects if o not in OUT0 and not o.hide_render]
BACK=W_+'tex/back.png';C=cl.clinic(BACK if os.path.exists(BACK) else None);RUG=cl.Rug();RUG2=cl.Rug(4.9,1.15);PU=cl.Puddle(26,3,.17);PU2=cl.Puddle(44,11,.26);BT=cl.Bottle(1.15)
E=Eel();CK=c2.Clerk();DR=c2.Notary({'spamrakuen_sagerfrogs_glasses_01':dict(rough=.2)});GN=c2.Gnomes(2,2)
_o=DR.objs['toigo_wool_pants'];_o.data.shape_keys and _o.shape_key_clear();_pz=DR.head['pelvis'].z           # tuck the trousers in under the shirt
for _q in _o.data.vertices:
    _k=max(0,min(1,(_q.co.z-_pz+.16)/.06));_q.co.x*=1-.10*_k;_q.co.y=DR.head['pelvis'].y+(_q.co.y-DR.head['pelvis'].y)*(1-.22*_k)
hm=mat('hmir',color=(.86,.87,.88),rough=.08,metal=1);hb=mat('hband',color=(.03,.03,.035),rough=.5);_v=DR.V[np.unique(B['source'])];_z=DR.head['head'].z;_h=_v[_v[:,2]>_z+.02];_ztop=_h[:,2].max();_b=_h[abs(_h[:,2]-(_ztop-.055))<.02];_y0=_b[:,1].min();_rx=(_b[:,0].max()-_b[:,0].min())/2+.012;_ry=(_b[:,1].max()-_b[:,1].min())/2+.012;_cy=(_b[:,1].max()+_b[:,1].min())/2
DR.wear(new('hband',[(_rx*math.cos(a),_cy+_ry*math.sin(a),_ztop-.055+q+.012*math.sin(a)*-1) for a in np.linspace(0,2*math.pi,48,endpoint=False) for q in(-.011,.011)],[(2*i,2*((i+1)%48),2*((i+1)%48)+1,2*i+1) for i in range(48)],hb,True),'head')
_m=c2._lathe('hmirror',[(-.004,0),(-.003,.012),(.004,.030),(.010,.043),(.006,.045),(-.006,.030)],hm,40,None,'y');_m.data.transform(Matrix.Translation((0,_y0-.030,_ztop-.030))@Matrix.Rotation(D2(-14),4,'X')@Matrix.Rotation(math.pi,4,'Z'));DR.wear(_m,'head')
FA=Fall(E.fh.fm,E.fh.crust);GU=Gummies(.02);BG=GU.bear('green',.05)
def _bite(me):
    m=me.copy();c=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',c);c=c.reshape(-1,3);r=np.random.default_rng(1)
    for x,y,z,q in((-.20,0,.95,.205),(-.27,-.06,.72,.13),(-.05,.02,1.04,.12)):d=c-[x,y,z];l=np.linalg.norm(d,axis=1);k=l<q;ce=np.array([0,0,.70]);v=ce-c[k];v/=np.linalg.norm(v,axis=1)[:,None];b=(v*d[k]).sum(1);c[k]+=v*(-b+np.sqrt(np.maximum(0,b*b-(l[k]**2-q*q))))[:,None]
    m.vertices.foreach_set('co',c.ravel());m.update();return m
BG2=bpy.data.objects.new('gumb',_bite(GU.me['bear']));sc().objects.link(BG2);BG2.material_slots[0].link='OBJECT';BG2.material_slots[0].material=GU.mats['green']
CRM=[bpy.data.objects.new('gcr',GU.me['bear']) for _ in range(5)]
for o in CRM:sc().objects.link(o);o.material_slots[0].link='OBJECT';o.material_slots[0].material=GU.mats['green']
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1);EAR=bpy.context.object;EAR.data=_bite(EAR.data) if 0 else EAR.data;bpy.ops.object.shade_smooth();EAR.data.materials.append(GU.mats['green'])
BALL=[]
for i in range(2):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=E.fh.R0);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(E.fh.eyes[0]['o'].data.materials[0]);BALL.append(o)
RB=E.fh.R0*1.95                                                   # radius of a loose eye
STOOL=[box('stool',-.24,.24,-.20,.20,.29,.33,bpy.data.materials['cseat'],.01)]+[box('stl',a-.015,a+.015,b-.015,b+.015,0,.29,bpy.data.materials['csteel']) for a in(-.2,.2) for b in(-.16,.16)];FOG=glassy('fog',(.80,.83,.84),.03,.6);FOGO=cyl('fogo',.5,0,.002,0,0,FOG,28);_dm=mat('dropm',color=(.72,.86,.92),rough=.03,coat=1);_dm.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.7;_n=16;_V=[]
for j in range(11):a=math.pi*j/10;r=.0056*math.sin(a)*(1 if j>4 else .5+.12*j);z=.0075*math.cos(a)*(1.7 if j<5 else 1);_V+=[(r*math.cos(2*math.pi*i/_n),r*math.sin(2*math.pi*i/_n),z) for i in range(_n)]
DP=new('drop',_V,gridf(11,_n,True),_dm,True)
SKY=bpy.context.scene.world.node_tree.nodes['Background'];SUN_=bpy.data.objects['sun'];SD0=SUN_.rotation_euler.copy()
Z0=.145
gz=lambda x:Z0 if x<0 else 0.
gs=gz
def leg(s,k,ank,pitch=0,pole=(0,-1,.1)):
    u,l,h='thigh_'+k,'calf_'+k,'foot_'+k;a=s.pos(u);La=(s.head[l]-s.head[u]).length;Lb=(s.head[h]-s.head[l]).length;v=Vector(ank)-a;D=min(v.length,(La+Lb)*.999);v.normalize();ca=max(-1,min(1,(La*La+D*D-Lb*Lb)/(2*La*D)));p=Vector(pole);p=(p-v*p.dot(v)).normalized();e=a+v*La*ca+p*La*(1-ca*ca)**.5
    s.aim(u,e-a);s.aim(l,(a+v*D)-e);s.R[h]=s.glob(s.par[h]).inverted()@Matrix.Rotation(D2(pitch),3,'X')
def walk(s,x,y,yaw,d,L=.6,lift=.08,drop=.035,lean=2,look=(0,0),amp=1,arms=1,twist=5,run=0):
    """body at (x,y) moving along yaw after distance d; feet stay planted"""
    dx,dy=math.sin(D2(yaw)),-math.cos(D2(yaw));ph=math.sin(2*math.pi*(d/(2*L)+.25));bz=gs(x)-drop-.012*amp*math.cos(4*math.pi*d/(2*L))+run*.05*abs(math.sin(2*math.pi*d/(2*L)))
    s.put(x,y,yaw,z=-s.floor+bz,lean=lean,look=look,twist=twist*ph*amp)
    for k,off,g in(('l',0,1),('r',.5,-1)):
        c=d/(2*L)+off;n=math.floor(c);u=c-n;D=(n-off)*2*L+L/2-d;up=0;pt=0
        if u>.5:q=(u-.5)*2;D+=2*L*q*q*(3-2*q);up=math.sin(math.pi*q);pt=32*math.sin(math.pi*min(1,q*1.6))*(q<.625)-14*ss(.6,.95,q)
        elif u>.36:pt=26*ss(.36,.5,u)
        else:pt=-14*(1-ss(0,.08,u))
        pt*=amp;D*=amp;up*=amp;wx=x+dx*D;an=s.head['foot_'+k];leg(s,k,(an.x,an.y-D,an.z+drop+gz(wx)-gs(x)+lift*up+.05*max(0,pt)/26*amp),pt)
    if arms:
        for k,g in(('l',1),('r',-1)):
            q=ph*g*amp
            if run:s.reach(k,(.27*g,-.05-.26*q,s.pz+.18+.10*q),pole=(g*.6,1,-.2),hand=(-.1*g,-.8,.35));s.curl(k,48)
            else:s.reach(k,(.31*g,-.05-.17*q*arms,s.pz-.03+.02*abs(q)),pole=(g,.9,0),hand=(.05*g,-.25,-1));s.curl(k,24)
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0,roll=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.004+Vector((math.sin(t*47),math.sin(t*39),math.cos(t*53)))*.014*shake
    CAM.location=loc;CAM.rotation_euler=((tgt-loc).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(D2(roll),3,'Z')).to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.clip_end=400;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def base(where='street',eel=True,clerk=False,doc=False,bear=True,bottle=False):
    st=where=='street'
    for o in STREET:o.hide_render=not st
    for o in C.ob:o.hide_render=st
    c=bpy.context.scene.cycles;c.use_fast_gi=st;c.fast_gi_method='REPLACE';c.ao_bounces_render=1
    SUN_.hide_render=False;SUN_.data.energy=4.4 if st else 3.2;SUN_.rotation_euler=SD0 if st else Vector((-.18,-.80,.50)).normalized().to_track_quat('Z','Y').to_euler();SKY.inputs[1].default_value=.15 if st else .05
    C.door.rotation_euler=(0,0,0);C.door.location=P(DX[1],cl.Y0-.06);BG.hide_render=not(eel and bear);BG2.hide_render=True;E.show(eel);CK.show(clerk);DR.show(doc);BT.show(bottle);DP.hide_render=FOGO.hide_render=True
    for o in STOOL:o.hide_render=True
    RUG.show(False);RUG2.show(False);PU.show(False);PU2.show(False);GN.clear();FA.at(0,[])
    for o in BALL+CRM+[EAR]:o.hide_render=True
def gone(*i):
    """the eyes that are no longer in his head"""
    for k in i:
        e=E.fh.eyes[k];e['o'].hide_render=True;e['big'].hide_render=True
def stand(x,y,yaw,lean=0,z=0,arms=True,twist=0):
    E.put(x,y,yaw,z=-E.floor+z,lean=lean,twist=twist)
    if arms:E.sides()
sn=lambda t,a,b,f=5.2:(max(0,math.sin((t-a)*math.pi*f))**.7 if a<t<b else 0)
chew=lambda t,a,b,f=2.1:(.16*(.5-.5*math.cos((t-a)*2*math.pi*f)) if a<t<b else 0)
br=lambda t:.004*math.sin(t*1.9)
eyew=lambda i=0,k=1.:E.fh.H@Vector(((E.fh.eyes[i]['p'])*[k,1,1]).tolist())
BS=.40;BKY=.155
def bk():
    """gummy bear stuck between the shoulder blades"""
    m=E.arm.matrix_world@(Matrix.Translation(E.pos('spine_03'))@E.glob('spine_03').to_4x4()@Matrix.Translation(-E.head['spine_03']));p=E.head['spine_03']+Vector((.0,BKY,-.10));return m@Matrix.Translation(p)@Matrix.Scale(BS,4)@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(D2(-6),4,'X')@Matrix.Rotation(D2(12),4,'Y')
def bear():BG.matrix_world=bk();return BG.matrix_world
def ball(i,p,d=(0,1,0),roll=0,ax=(1,0,0),k=1.95):
    """loose eye i with its centre at p, pupil along d"""
    BALL[i].hide_render=False;BALL[i].matrix_world=Matrix.Translation(Vector(p))@Matrix.Rotation(roll,4,Vector(ax))@Vector(d).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4)
def doc(x,y,yaw,t,line=None,off=0,look=(0,3),lean=0,rh=None,lh=None,swing=(0,0,0),floor=None,twist=0,up=0,**f):
    """the doctor; rh, lh are world points for his wrists, the hands are all spaghetti"""
    DR.put(x,y,yaw,z=-DR.floor+up,lean=lean,look=look,twist=twist);DR.sides()
    for o in STOOL:o.hide_render=up<=0;o.location=(x,y,0)
    for k,p in(('r',rh),('l',lh)):
        if p is not None:v=(Vector(p[0]) if isinstance(p[0],(tuple,Vector)) else Vector(p));d=p[1] if isinstance(p[0],(tuple,Vector)) else (0,0,-1);DR.hand(k,v,d=d,curl=10)
    DR.noodle(1,'lr',t=t,full=True,swing=swing,floor=floor);DR.say(line,t,off,seed=.8,**f) if line else DR.apply(talkface(None,t,0,.8,**f))
def clerk(x,y,yaw,t,line=None,off=0,sim=1.,**k):
    fc={q:k.pop(q) for q in list(k) if q in('browDown','browInnerUp','mouthFrown','browOuterUp','jawOpen')};CK.put(x,y,yaw,**k);CK.simmer(t,sim);CK.say(line,t,off,seed=1.7,**fc) if line else CK.apply(talkface(None,t,0,1.7,**fc))
sway=lambda t,a=1:(a*(.35*math.sin(t*2.9)+.2*math.sin(t*4.7+1)),a*(.3*math.cos(t*2.3)),0)
_tk=talk
def _loud(k,t):
    """people speak with a mouth you can see on a phone"""
    d=_tk(k,t)
    if 'jawOpen' in d:d['jawOpen']*=1.9
    for v in VIS:
        if v in d:d[v]*=1.25
    return d
import cast as _c;_c.talk=_loud
# ------------------------------------------------------------------ places
EX=-1.7;SX,SY=.25,1.0            # pavement line; where he stands for the test
RX,RY,RYAW=-.75,-2.05,-128        # at reception
KX,KY,KYAW=-1.75,-1.15,48        # Bean Can Woman
exec(open(W_+'shots.py').read())
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
EXPO={'street':.45}
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter=os.environ.get('PF','FAST');c.denoising_quality=os.environ.get('DQ','HIGH')
    c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.use_motion_blur=False;r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.45;r.image_settings.file_format='JPEG';r.image_settings.quality=95;r.threads_mode='FIXED';r.threads=threads
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();fn((f-a)/FPS);sc_=bpy.context.scene;sc_.frame_set(10);t1=time.time();sc_.cycles.seed=f;sc_.render.filepath=out+'.part.jpg';bpy.ops.render.render(write_still=True);os.replace(out+'.part.jpg',out);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t1,2),flush=True)
if __name__=='__main__':
    json.dump(dict(ed=[(n,a,k) for n,a,k,_ in ED]),open(W_+'edit.json','w'));A_=sys.argv
    if A_[1]=='test':
        w=int(A_[2]);setup(w,w*9//16,int(A_[3]),4)
        for q in A_[4].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0]
            try:draw(a+min(k-1,int(float(u or 1)*FPS)),W_+f't/{n}_{u or 1}.jpg')
            except Exception as e:import traceback;traceback.print_exc()
    elif A_[1]=='render':
        w=int(A_[2]);setup(w,w*9//16,int(A_[3]),int(A_[4]))
        for m in A_[5:]:
            a,k=[(a,k) for n,a,k,_ in ED if n==m][0];os.makedirs(W_+f'out/{m}',exist_ok=True)
            for f in range(k):
                o=W_+f'out/{m}/{f:04d}.jpg'
                if not os.path.exists(o):draw(a+f,o)
            print('DONE',m,flush=True)
    elif A_[1]=='strip':      # strip K/N : every 4th picture, tiny, to judge the movement
        setup(320,180,2,int(A_[3]));i,n_=map(int,A_[2].split('/'));only=A_[4].split(',') if len(A_)>4 else None
        for j,(n,a,k,_) in enumerate(ED):
            if only and n not in only or (not only and j%n_!=i) or (only and only.index(n)%n_!=i):continue
            os.makedirs(W_+'st/'+n,exist_ok=True)
            for f in range(0,k,4):draw(a+f,W_+f'st/{n}/{f:04d}.jpg')
    else:
        for n,a,k,_ in ED:print(n,round(a/FPS,2),k)
        print(TOTAL,TOTAL/FPS)
