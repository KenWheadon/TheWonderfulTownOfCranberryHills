from office import *
D2=math.radians
def nk():
    e=[b for b in rig['bones'] if b['name']=='neck_01'][0]['head'];P=morph(FB,{});V_=cv(P);return V_[rig['cubes'][e['cube']] if 'cube' in e else e['mean']].mean(0)[2]
FB=dict(gender=1,age=.6,muscle=.5,weight=.5,race=dict(caucasian=1,african=0,asian=0))
class Actor(Human):
    def init(s):
        s.floor=min(v.co.z for o in s.objs.values() for v in o.data.vertices);s.pz=s.head['pelvis'].z;s.reset();return s
    def show(s,on=True):
        for o in list(s.objs.values())+getattr(s,'xt',[]):o.hide_render=not on
    def put(s,x,y,yaw=0,sit=False,z=None,pitch=0,lean=0,twist=0,look=(0,0),legs=None,spread=8):
        s.reset();z=((.575-s.pz) if sit else -s.floor) if z is None else z
        s.arm.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')
        s.rot('spine_01',x=lean*.4,z=twist*.4);s.rot('spine_02',x=lean*.35,z=twist*.35);s.rot('spine_03',x=lean*.25,z=twist*.25)
        s.rot('neck_01',x=look[1]*.4-lean*.35,z=look[0]*.4);s.rot('head',x=look[1]*.6-lean*.45,z=look[0]*.6)
        a,b=(-84,82) if sit else legs or (0,0)
        for k,g in(('l',1),('r',-1)):s.rot('thigh_'+k,x=a,y=-spread*g*(1 if sit else .15));s.rot('calf_'+k,x=b)
        s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3()
    def hand(s,k,p,d=(0,-1,0),tw=0,pole=None,curl=18,thumb=0):
        """wrist to world point p, fingers along world direction d"""
        g=1 if k=='l' else -1;s.reach(k,s.inv@Vector(p),pole=pole or(g,.6,-.6),hand=s.ri@Vector(d),twist=tw);s.curl(k,curl)
        if thumb:
            n=(s.head['pinky_01_'+k]-s.head['index_01_'+k]).normalized()
            s.R['thumb_02_'+k]=Matrix.Rotation(D2(thumb)*(1 if k=='l' else -1),3,n);s.R['thumb_01_'+k]=Matrix.Rotation(D2(thumb*.5)*(1 if k=='l' else -1),3,n)
    def grip(s,k):
        return s.arm.matrix_world@((s.pos('thumb_03_'+k,True)+s.pos('index_03_'+k,True))/2)
    def hold(s,k,p,**kw):
        """like hand(), but puts the pinch point of thumb and index at p"""
        q=Vector(p)
        for _ in range(4):s.hand(k,q,**kw);q=q+(Vector(p)-s.grip(k))
        s.hand(k,q,**kw);return s.grip(k)
    def fold(s,z=.76,y=-.42,w=.17,j=0):
        """hands folded on the desk in front, world axes for yaw 0"""
        M_=s.arm.matrix_world
        for k,g in(('l',1),('r',-1)):
            p=Vector((M_.translation.x+w*g,M_.translation.y+y+.01*j*g,z+.045));s.hand(k,p,d=(-.55*g,-1,-.12),curl=14)
    def sides(s):
        for k,g in(('l',1),('r',-1)):s.reach(k,(.31*g,-.03,s.pz-.04),pole=(g,.9,0),hand=(.05*g,-.2,-1));s.curl(k,22)
class Fin(Actor):
    def __init__(s):
        z=nk();super().__init__('fin',FB,items={'male_elegantsuit01':dict(rough=.8,sheen=.2,tint=(.56,.58,.64),gain=1.75),'shoes01':dict(rough=.3,tint=(.3,.25,.22))},bodycut=lambda v:v[:,2]<z-.035)
        s.init();s.fh=FishHead(s);s.xt=s.fh.all
    def done(s,t=0,say=None,off=0,open=0,gaze=(0,0),flare=0,puff=0):
        e=0
        if say:
            T=TR[say];i=(t-off)*FPS
            if 0<=i<len(T)-1:e=T[int(i)]['jawOpen']/.22*.72+.35*T[int(i)].get('aa_02',0)+.25*T[int(i)].get('ow_08',0)
        idle=.05+.05*math.sin(t*2.4);s.apply();o=min(1,max(open,e,idle));s.fh.pose(open=o,gaze=gaze,flare=flare+.12*e,t=t,puff=puff+.3+.3*math.sin(t*2.4+1))
    def lip(s):return s.fh.H@Vector((0,-.262,.152))
def grayt(n,c):
    a=np.asarray(Image.open(A+'textures/'+n).convert('RGB')).astype(float);g=a.max(2,keepdims=True)*.75+20;Image.fromarray(np.clip((g*.93+a*.07)*np.array(c),0,255).astype(np.uint8)).save(TX+n+'.png');return TX+n+'.png'
def people():
    f=Fin()
    b=Actor('boss',dict(gender=0,age=.66,muscle=.5,weight=.45,race=dict(caucasian=.2,african=.8,asian=0)),face=dict(cheekbones=.4,lips=.3),items={'female_elegantsuit01':dict(rough=.8,tint=(.75,.72,.68)),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'ponytail01':dict(tint=(.22,.18,.16),rough=.45),'shoes02':dict(rough=.3)},skin='skin_middleage_african_female.jpg').init()
    d=Actor('dave',dict(gender=1,age=.56,muscle=.4,weight=.68,race=dict(caucasian=.3,african=0,asian=.7)),face=dict(headWidth=.2),items={'male_casualsuit02':dict(rough=.85,tex=grayt('male_casualsuit02.jpg',(1.02,.97,.88))),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow001':dict(tint=(.4,.35,.3)),'teeth_front':{},'tongue01':{},'short02':dict(tint=(.35,.3,.28),rough=.5),'shoes01':dict(rough=.4)},skin='skin_young_asian_male.jpg').init()
    return f,b,d
def talkface(line,t,off,seed=0,**f):
    T=talk(line,t-off) if line else {};return mix(T,dict(eyeBlink=blink(t,seed)),f)
class Pen:
    N=16
    def __init__(s,col,metal=0,ink=(.01,.02,.16),gold=False):
        m=mat('pen',color=col,rough=.22,coat=.6,metal=metal);st=mat('pst',color=(.7,.7,.7) if not gold else (.9,.62,.2),rough=.2,metal=1);r=.0052;n=20;s.B=.072
        def lathe(nm,pr,mats,mi):
            vs=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for q,z in pr for i in range(n)];o=new(nm,vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],None,True)
            for q in mats:o.data.materials.append(q)
            o.data.polygons.foreach_set('material_index',[mi[k] for k in range(len(pr)-1) for i in range(n)]);o.data.set_sharp_from_angle(angle=.6);return o
        s.lo=lathe('plo',[(.0004,0),(.0012,.003),(.0042,.017),(r,.0175),(r*1.05,.05),(r,s.B),(.0008,s.B-.002)],[m,st],[1,1,1,0,0,0]);s.hi=lathe('phi',[(.0008,s.B-.002),(r,s.B),(r*1.06,s.B+.001),(r*1.06,s.B+.005),(r,s.B+.006),(r*.95,.132),(r*.7,.137),(.0005,.139)],[m,st],[0,1,1,1,0,0,1])
        rr=random.Random(5)
        for o,z0 in((s.lo,s.B),(s.hi,s.B)):
            for v in o.data.vertices:
                if abs(v.co.z-z0)<.0005 and v.co.x**2+v.co.y**2>1e-5:v.co.z+=rr.uniform(-.004,.004)
        c=box('clip',r*.9,r*1.5,-.0014,.0014,.092,.134,st);c.parent=s.hi
        s.ob=[s.lo,s.hi,c];im=mat('ink',color=ink,rough=.12,coat=.8);s.dr=[]
        for i in range(s.N):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);o=bpy.context.object;o.data.materials.append(im);bpy.ops.object.shade_smooth();o.hide_render=True;s.dr.append((o,rr.uniform(-.5,.5),rr.uniform(-.5,.5),rr.uniform(.2,1.3),rr.uniform(.0016,.0050)))
        s.off()
    def off(s):
        for o in s.ob+[d[0] for d in s.dr]:o.hide_render=True
    def at(s,tip,axis,snap=None,keep='lo',floor=.7535,roll=0,slow=1,ink=True):
        """tip point and direction from tip to end. snap = seconds since it broke"""
        a=Vector(axis).normalized();M_=Matrix.Translation(Vector(tip))@a.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
        for o in s.ob:o.hide_render=False
        for o,*_ in s.dr:o.hide_render=True
        s.lo.matrix_world=s.hi.matrix_world=M_
        if snap is None or snap<0:return
        t=snap;bp_=M_@Vector((0,0,s.B));g=9.8*slow;fly=s.hi if keep=='lo' else s.lo;c=M_@Vector((0,0,.105 if keep=='lo' else .035))
        v=(Vector((a.x*.9+.35,a.y*.9-.25,1.5)) if keep=='lo' else Vector((.10,-.15,.25)))*slow**.5;p=c+v*t;p.z-=.5*g*t*t;sp=14*slow
        if p.z<floor+.006:
            ti=(v.z+math.sqrt(max(0,v.z**2+2*g*(c.z-floor-.006))))/g;p=c+v*ti;p.z=floor+.006;e=1-math.exp(-(t-ti)*6);p.x+=.05*e;R_=Matrix.Rotation(1.57,4,'X')@Matrix.Identity(4);R_=Matrix.Rotation(.7+e,4,'Z')@R_
        else:R_=Matrix.Rotation(sp*t,4,Vector((.7,.6,.2)).normalized())@M_.to_3x3().to_4x4()
        fly.matrix_world=Matrix.Translation(p)@R_@Matrix.Translation((0,0,-.105 if keep=='lo' else -.035))
        if ink:
            for o,x,y,z,r in s.dr:
                q=bp_+Vector((x,y,z))*t;q.z-=4.9*t*t;f=1
                if q.z<floor:q=bp_+Vector((x,y,z))*((z+math.sqrt(z*z+19.6*max(0,bp_.z-floor)))/9.8);q.z=floor;f=0
                o.hide_render=False;o.matrix_world=Matrix.Translation(q)@Matrix.Diagonal((r*(1.9-.9*f),r*(1.9-.9*f),r*(.12+.88*f),1))
def blob(name,m,seed,r=.02):
    q=random.Random(seed);vs=[(0,0,.0009)];n=64;ph=[q.uniform(0,6.28) for _ in range(4)]
    for i in range(n):
        a=2*math.pi*i/n;w=r*(1+.22*math.sin(3*a+ph[0])+.16*math.sin(7*a+ph[1])+.14*max(0,math.sin(11*a+ph[2]))**3*2.4);vs.append((w*math.cos(a),w*math.sin(a),.0002))
    fs=[(0,i+1,(i+1)%n+1) for i in range(n)]
    for k in range(9):
        a=q.uniform(0,6.28);d=r*q.uniform(1.4,2.8);e=r*q.uniform(.05,.16);b=len(vs)
        for i in range(10):c=2*math.pi*i/10;vs.append((d*math.cos(a)+e*math.cos(c),d*math.sin(a)+e*math.sin(c),.0004))
        fs.append(tuple(range(b,b+10)))
    return new(name,vs,fs,m,True)
