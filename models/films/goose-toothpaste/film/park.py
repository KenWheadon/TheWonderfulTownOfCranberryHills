"""Golden-hour park pond, action around the origin, water behind at y>2.6"""
from goose import *
PI=set(bpy.data.objects);rp=np.random.default_rng(12)
def gh(x,y):
    w=ss(2.2,4.2,y+.5*np.sin(x*.6)+.25*np.sin(x*1.7+1))*(1-ss(21,24,y+np.sin(x*.3)));return .035*np.sin(x*.9+y*.6)*ss(2.0,5,np.hypot(x,y))-.55*w+1.6*ss(24,45,y)+.9*ss(14,40,np.abs(x))
gx=np.r_[np.linspace(-60,-12,40),np.linspace(-11.7,11.7,90),np.linspace(12,60,40)];gy=np.r_[np.linspace(-14,-5,12),np.linspace(-4.7,6,60),np.linspace(6.5,60,60)];GX,GY=np.meshgrid(gx,gy);nx,ny=len(gx),len(gy)
grass=noisy('grass',(.075,.115,.022),(.17,.20,.045),1.3,.95,bump=.5);mesh('ground',np.c_[GX.ravel(),GY.ravel(),gh(GX,GY).ravel()],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],grass,True)
wat=noisy('water',(.05,.085,.085),(.06,.10,.095),1.6,.06,(.5,1.6,1),.16);mesh('water',[(-50,2,-.16),(50,2,-.16),(50,27,-.16),(-50,27,-.16)],[(0,1,2,3)],wat)
bl_=[P('bl%d'%i,c,rough=.7) for i,c in enumerate(((.12,.19,.035),(.20,.25,.06),(.09,.14,.03)))]
def tuft(m,n=26,h=.13,r=.13,w=.008):
    v=[];f=[]
    for _ in range(n):
        a,q=rp.uniform(0,6.28),r*math.sqrt(rp.random());p=A([q*math.cos(a),q*math.sin(a),-.01]);d=A([math.cos(a),math.sin(a),0])*rp.uniform(.1,.8);H_=h*rp.uniform(.5,1.1);s_=A([-math.sin(a+1),math.cos(a+1),0])*w;b=len(v);v+=[p-s_,p+s_,p+d*H_*.35-s_*.8+[0,0,H_*.6],p+d*H_*.35+s_*.8+[0,0,H_*.6],p+d*H_+[0,0,H_]];f+=[(b,b+1,b+3,b+2),(b+2,b+3,b+4)]
    return mesh('tuft',v,f,m).data
tm=[tuft(bl_[i%3]) for i in range(5)];reed=[tuft(bl_[i],18,1.0,.22,.012) for i in(0,2)]
for o in[o for o in bpy.data.objects if o.name.startswith('tuft')]:bpy.data.objects.remove(o)
def inst(me,x,y,z,s_,a):o=bpy.data.objects.new('i',me);link(o);o.location=(x,y,z);o.rotation_euler=(0,0,a);o.scale=(s_,)*3;return o
n=0
while n<2600:
    x,y=rp.uniform(-6.5,6.5),rp.uniform(-4.0,3.0)
    if rp.random()>.35+.65*ss(.2,.9,.5+.5*math.sin(x*1.9+1)*math.sin(y*2.3)):continue
    inst(tm[n%5],x,y,float(gh(x,y)),rp.uniform(.45,1.05),rp.uniform(0,6.28));n+=1
cat_=P('cat',(.13,.06,.025),rough=.9);cm_=lathe('cat',[(0,0),(.006,0),(.006,.85),(.022,.87),(.024,1.03),(.018,1.06),(.004,1.07),(.003,1.18)],cat_,k=8);cme=cm_.data;bpy.data.objects.remove(cm_)
for k in range(95):
    x=rp.uniform(-9,9);y=3.1+rp.uniform(0,.9)-.5*math.sin(x*.6)
    if abs(x-.2)<2.0:continue
    inst(reed[k%2],x,y,-.2,rp.uniform(.7,1.15),rp.uniform(0,6))
    if k%2:inst(cme,x+.1,y,-.2,rp.uniform(.8,1.15),0)
lf=[noisy('lf%d'%i,c,tuple(q*1.9 for q in c),2.2,.9,bump=.9) for i,c in enumerate(((.045,.075,.018),(.10,.085,.016),(.13,.055,.014)))];tr=[]
for m in lf:
    v=[];f=[]
    for _ in range(26):
        a=rp.uniform(0,6.28);q=rp.uniform(0,1.5);z=rp.uniform(2.0,4.7);q*=math.sqrt(max(.1,1-((z-3.0)/2.1)**2));o=ball('b',m,1,k=26);w=A([p.co[:] for p in o.data.vertices]);w=w*(rp.uniform(.55,.95)*(1+.13*np.sin(w[:,:1]*7+w[:,1:2]*6)*np.cos(w[:,2:]*8)+.10*np.sin(w[:,:1]*17+w[:,2:]*13)*np.cos(w[:,1:2]*15)+rp.uniform(-.09,.09,(len(w),1))))+A([q*math.cos(a),q*math.sin(a),z]);b=len(v);v+=w.tolist();f+=[tuple(b+i for i in p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o)
    tr.append(mesh('tree',v,f,m,True).data);bpy.data.objects.remove(bpy.data.objects[tr[-1].name] if tr[-1].name in bpy.data.objects else [o for o in bpy.data.objects if o.data==tr[-1]][0])
tk=lathe('trk',[(.22,-.3),(.15,.6),(.12,2.6),(.05,3.4)],P('bark',(.09,.06,.04),rough=.9),k=8);tkm=tk.data;bpy.data.objects.remove(tk)
for k in range(85):
    a=rp.uniform(-1.9,1.9);r=rp.uniform(26,42);x,y=r*math.sin(a),4+r*math.cos(a)*.85
    if y<4 and abs(x)<14:continue
    s_=rp.uniform(.9,1.6);z=float(gh(x,y));inst(tr[k%3],x,y,z,s_,rp.uniform(0,6));inst(tkm,x,y,z,s_,0)
# sky dome, painted
def sky(n=512):
    y,x=np.mgrid[0:n,0:2*n].astype(np.float32);e=(y/n)[...,None];x=x/(2*n)*2*math.pi;c=A([1.0,.62,.34])*(1-ss(0,.25,e))+A([.80,.66,.58])*ss(0,.25,e)*(1-ss(.2,.75,e))+A([.30,.46,.72])*ss(.2,.75,e);f=0
    for k in range(1,7):q=1.75**k;p=rp.uniform(0,6.28,4);f=f+np.sin(np.round(q)*x+p[0]+1.4*np.sin(y/n*q*3+p[1]))*np.sin(y/n*q*7+p[2]+.8*np.sin(np.round(q)*x+p[3]))/q**.75
    m=ss(.12,.8,f)[...,None]*ss(.03,.15,e)*(1-ss(.7,1,e))*.7;return np.clip(c*(1-m)+A([1.0,.80,.62])*m,0,1)
sk=emis('dome',(1,1,1),1.0);nt=sk.node_tree;t_=nt.nodes.new('ShaderNodeTexImage');t_.image=img_from('skyt',sky().astype(np.float32));nt.links.new(t_.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']);nt.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.0
nu,nv=48,14;v=[(95*math.cos(j/nv*1.5)*math.cos(i/nu*2*math.pi),95*math.cos(j/nv*1.5)*math.sin(i/nu*2*math.pi),95*math.sin(j/nv*1.5)-1) for j in range(nv+1) for i in range(nu+1)];fc=[(j*(nu+1)+i,(j+1)*(nu+1)+i,(j+1)*(nu+1)+i+1,j*(nu+1)+i+1) for j in range(nv) for i in range(nu)];DOM=mesh('dome',v,fc,sk,True,uv=sum([[((i%(nu+1))/nu,(i//(nu+1))/nv) for i in f] for f in fc],[]));DOM.visible_shadow=False;DOM.visible_diffuse=False
# sign
post=noisy('post',(.16,.10,.06),(.24,.16,.10),4,.8,(6,6,1),.1);box('sp',1.93,2.01,2.04,2.10,-.3,1.72,post);sign('psign',pic('psg','PLEASE DO NOT\nSQUEEZE\nTHE GEESE',620,460,(240,236,220),(28,74,52),size=.68),1.97,1.52,.92,.68,2.0,white)
PSUN=lamp((0,0,9),(0,0,0),5.2,0,(1,.70,.42),'SUN');PSUN.data.angle=.05;PSUN.rotation_euler=Vector((.80,.62,-.42)).to_track_quat('-Z','Y').to_euler()
PL_=[lamp((-3.2,-4.6,3.2),(0,0,.8),230,3.0,(1,.90,.80)),lamp((4.5,3.2,2.8),(0,0,.8),190,1.6,(1,.72,.45))]
# three more on the pond, frozen copies of the goose
GO=Goose()
def frozen(x,y,yaw,s_,**k):
    GO.pose(x,y,yaw,s_,z=-.16-.33*s_,**k)
    for n_,p in GO.p.items():
        if n_ in('teeth','leg','foot'):continue
        o=p.o.copy();o.data=p.o.data.copy();link(o)
frozen(-3.1,6.6,70,1.05,hy=-50);frozen(-1.75,8.2,95,1.0,neck=.2,hy=-70);frozen(4.4,7.6,-80,1.05,hy=60)
PS=[o for o in bpy.data.objects if o not in PI and o not in GO.objs]
def scene_on(k):
    for o in KS:o.hide_render=k!='k'
    for o in PS:o.hide_render=k!='p'
    WB.inputs[0].default_value=(.55,.55,.62,1) if k=='k' else (.62,.60,.66,1);WB.inputs[1].default_value=.30 if k=='k' else .55
