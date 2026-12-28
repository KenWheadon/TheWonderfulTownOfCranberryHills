"""Final Form kit: Tracksuit Crab in all his gummy shapes, and the steel that goes with him. Metres, z up, everything faces -Y at yaw 0.

    from cast import *
    from bear import *
    b=Bucket(); g=Tongs(); c=BearCrab(); m=Mould(); l=Lint()      # each is built only when made
Every class has .objs (all objects, for pass_index or show loops) and show(on). Pose once per frame; nothing depends on the frame number.

BUCKET  34 cm high, 36 cm across. Call order each frame: at() or hang(), lid(), gum(), pour().
    b.at(x,y,z,yaw=0,pitch=0,roll=0,handle=78)    stands on x,y,z; pitch>0 tips it toward its front; handle 0 upright, 90 down at the back
    b.hang(p, yaw, swing, side)                   hangs from a hand at p;  b.grip() is the wooden grip, use it with actor.hold(k,b.grip())
    b.lid(k)                                      0 shut, .1 a crack, 1 open behind, None gone;  b.lid(0,M=matrix) free lid;  b.lidgrip()
    b.gum(t, level=.7, say='s5_02', off=1.2, look=(x,y,z), lid=.5, brow=0, rise=0, face=1, wob=0, boil=0)
          rise 1 lifts the face out so that a low camera sees him over the rim; face 0..1 lets eyes and mouth sink or surface; wob for the subway and running
    b.pour(target, k0, k1, r=.016, t=t)           stream from the rim to a point; k1 0..1 starts it, k0 0..1 ends it. Tip with at(pitch=100..120) and lower the level
TONGS   66 cm. g.at(grip point, toward, side, open=0..1) or g.follow(actor,'r',toward,side,open) after actor.hold(). g.tip()
    sheet.matrix_world=g.paper(up=(0,0,1))        matrix with its origin in the middle of the gripped edge, +Y up the sheet, +Z its face
BEARCRAB  1.83 m, faces -Y. One call per frame: c.pose(x,y,yaw,z, t=t, ...); t drives the jelly wobble. About 6 s at 1280x720 x3 samples on 2 threads. Put a window or a lamp behind him.
    dist=metres walked (you move x,y yourself), run=0..1; walk=0..1 fades the step in and out; lean, twist, roll, crouch, head=(yaw,pitch,roll) with pitch>0 down, yaw>0 to his left
    l= / r=  arms: 'mould' (on the belly, default) 'side' 'up' (paw held up to be looked at) 'mouth' 'chest' 'wide' 'reach' 'table'
             or dict(k='up',add=(dx,dy,dz)) in body heights, or dict(p=world point of the paw, d=world direction, pole=, twist=)
             blend between two poses with c.arm('mould','mouth',k)
    say='s9_01', off=1.0  lip sync, or mouth=0..1; look=(x,y,z) eyes; lid .5 deadpan, 1 shut; brow -1..1
    bite=0|1              the bite is gone from his right paw afterwards. The gag: r=c.arm('up','mouth',k), mouth=.8 then 0, bite=1 from the snap on
    ear='on' | 'l'/'r' (left ear broken off and held in that paw) | 'off' | matrix, for example c.earmat((x,y,z),yaw,flat=True) on a table
    fall=0..1, on='front'|'back'   tips him flat about his feet; c.trip(t) gives (fall,squash,jig) for a fall that starts at t=0; jig=0..1 extra wobble
    c.glow(k) lights him from inside where nothing bright stands behind him (inside the mould .4)
    c.paw('r') world point of a paw, c.mouthc, c.eyec, c.y0
MOULD  two steel halves on a floor frame, 2 m tall with the funnel, front half hinged on his left. m.at(x,y,z,yaw); m.open(0..1); m.fill(0..1,t) shows in the brass sight glass
    outside and in the hollow; m.hole() pour target; m.cut(True) hides the front half, to watch the level climb; c.pose(**m.bear(),t=t) stands him in the hollow
LINT  l.at(p,yaw,pitch,roll) 2 cm bear with fluff, on its feet at p; pitch -90 on its back
EEL  fried(eel,True) batter, each frame or once.  ej=EelJaws(eel): after eel.put() and arms, ej.pose(t,wide=0..1,inner=0..1,bite=0..1,yaw=,pitch=,head=,say=,off=) replaces eel.done()
    then p=ej.tear(k,target,eye=0|1): k 0-.34 wells up, .34-.72 runs down the cheek, .72-1 falls to target
First run works out the shapes (15 s) and keeps them in tex/bear_*.npz.
Helpers: mouth_of(say,t,off) 0..1 mouth amount; gel(name,colour) backlit gummy material; steel_(name); Eyes (the half-lidded eyes for any face)
"""
from cast import *
import crab as _cr, os as _os
from crab import tube as _tube, tube_faces as _tf, bez as _bez, nrm as _nrm, rot as _rot, ss as _sv
__all__=['Bucket','Tongs','BearCrab','Mould','Lint','EelJaws','fried','Eyes','mouth_of','gel','steel_']
_a=np.array
BR_=(.62,.17,.045)                 # the crab's own shell colour, kept for his moustache
def _mw(v):return Vector([float(q) for q in v])
def _np(M):return _a([list(r) for r in M],float)
def _M(a):return Matrix([[float(q) for q in r] for r in a])
def _ap(M,V):M=_np(M);return np.asarray(V,float)@M[:3,:3].T+M[:3,3]
def _frame(o,x,y,z):
    m=np.eye(4);m[:3,0],m[:3,1],m[:3,2],m[:3,3]=x,y,z,o;return _M(m)
class _Geo:
    """a mesh whose points are rewritten every frame (world space)"""
    def __init__(s,name,nv,fs,m,uv=None,at=None):
        s.ob=new(name,np.zeros((nv,3)),fs,m,True,uv)
        for k,v in (at or {}).items():
            v=np.asarray(v,np.float32);t='FLOAT' if v.ndim==1 else 'FLOAT_VECTOR';a=s.ob.data.attributes.new(k,t,'POINT');a.data.foreach_set('value' if v.ndim==1 else 'vector',v.ravel())
    def set(s,V):
        me=s.ob.data;me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel());me.update()
def mouth_of(say,t,off=0,base=0.):
    """0..1 mouth amount of recorded line `say`, started at second `off`"""
    if not say:return base
    T=TR[say];i=(t-off)*FPS
    if not 0<=i<len(T)-1:return base
    f=T[int(i)];g=T[min(len(T)-1,int(i)+1)];u=i-int(i);v=lambda f:f['jawOpen']/.22*.55+.35*f.get('aa_02',0)+.22*f.get('ow_08',0)
    return float(min(1,max(base,v(f)*(1-u)+v(g)*u)))
def _set(m,**k):
    b=m.node_tree.nodes['Principled BSDF']
    for n,v in k.items():b.inputs[n.replace('_',' ')].default_value=v
    return m
def gel(name,c=(.62,.006,.006),glow=.10,rough=.14,thin=None,trans=.45,shadow=(.72,.05,.03)):
    """fake translucent gummy: coated solid + translucent lobe. Shadow rays pass through it tinted red, so light from behind makes it glow"""
    m=mat(name,color=c,rough=rough,coat=.7);_set(m,Coat_Roughness=.05,IOR=1.38,Emission_Color=(*c,1),Emission_Strength=glow);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF'];o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
    if not trans:return m
    q=N('ShaderNodeBsdfTranslucent');q.inputs[0].default_value=(1,.05,.02,1);x=N('ShaderNodeMixShader');x.inputs[0].default_value=trans;L(b.outputs[0],x.inputs[1]);L(q.outputs[0],x.inputs[2])
    p=N('ShaderNodeLightPath');tr=N('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*shadow,1);y=N('ShaderNodeMixShader');L(p.outputs['Is Shadow Ray'],y.inputs[0]);L(x.outputs[0],y.inputs[1]);L(tr.outputs[0],y.inputs[2]);L(y.outputs[0],o.inputs[0]);m['mix']=x.name;return m
def steel_(name,c=(.50,.50,.49),rough=.32,scale=9,streak=(1,1,.12)):
    """worn steel with uneven polish"""
    m=mat(name,color=c,rough=rough,metal=1);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=streak;n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=5;L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n.inputs[0])
    r=N('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=rough*.75;r.inputs[4].default_value=rough*1.5;L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
    q=N('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].position=.3;e[1].position=.68;e[0].color=(*[v*.76 for v in c],1);e[1].color=(*[min(1,v*1.12) for v in c],1);L(n.outputs[0],q.inputs[0]);L(q.outputs[0],b.inputs['Base Color']);return m
def _lathe(name,pr,m,n=48):
    vs=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)];o=new(name,vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],m,True);return o
def _tubeob(name,P,R,m,k=12,up=(0,0,1),R2=None):
    V=_tube(P,np.broadcast_to(R,(len(P),)),k,up,None if R2 is None else np.broadcast_to(R2,(len(P),)));return new(name,V,_tf(len(P),k),m,True)
class Eyes:
    """the crab's two half-lidded eyes, for any face. pose(centres, r, dirs, front, up, lid, brow)"""
    def __init__(s,name,lidmat,iris=(.62,.36,.05)):
        s.w=_cr.mat_plain(name+'w',(.80,.77,.70),.12,1);s.i=_cr.mat_plain(name+'i',iris,.15,1);s.p=_cr.mat_plain(name+'p',(.004,.004,.005),.08,1)
        s.e=_Geo(name+'eye',2*14*24,_tf(14,24)+_tf(14,24,b=336),s.w);s.ir=_Geo(name+'iris',160,_tf(4,20)+_tf(4,20,b=80),s.i);s.pu=_Geo(name+'pupil',160,_tf(4,20)+_tf(4,20,b=80),s.p)
        F=[(b+i*20+j,b+i*20+j+1,b+(i+1)*20+j+1,b+(i+1)*20+j) for b in range(0,1040,260) for i in range(12) for j in range(19)];s.ld=_Geo(name+'lid',1040,F,lidmat);s.ld.ob.modifiers.new('s','SOLIDIFY').thickness=.004;s.objs=[s.e.ob,s.ir.ob,s.pu.ob,s.ld.ob]
    def pose(s,C,r,D,front,up,lid=.5,brow=0,low=1.,top=1.):
        EY,IR,PU,LD=[],[],[],[];s.ld.ob.modifiers['s'].thickness=r*.05
        lids=lid if hasattr(lid,'__len__') else (lid,lid)
        for tp,d,F_,g,lid in zip(C,D,front if np.ndim(front)==2 else (front,front),(1,-1),lids):
            tp,d,F_=np.asarray(tp,float),_nrm(d),_nrm(F_);u=np.asarray(up,float);u_=_nrm(u-d*(u@d));an=np.linspace(.05,math.pi-.05,14);EY.append(_tube(tp+d*(np.cos(an)*r)[:,None],np.sin(an)*r,24,up=u_));q=_a([1,.8,.45,.02])
            f=lambda R,off,sq=1:_tube(np.stack([tp+d*(math.sqrt(max(0,r*r-(R*v)**2))+off) for v in q]),q*R,20,up=u_,R2=q*R*sq)
            IR.append(f(.49*r,.016*r));PU.append(f(.29*r,.040*r,.62));F_=_nrm(F_*.55+d*.45);U=_nrm(u-F_*(u@F_));sx=np.cross(F_,U);tl=math.radians(-g*brow*20);ct,st=math.cos(tl),math.sin(tl);U2,sx2=U*ct+sx*st,sx*ct-U*st
            for tp_ in(1,-1):
                lo=(82-132*lid) if tp_>0 else -(66-40*max(0,lid-.5)*1.5)*low;A_=np.radians(np.linspace(lo,175 if tp_>0 else -175,13));R_=r*(1.10 if tp_>0 else 1.09);az=np.linspace(-math.pi*.53,math.pi*.53,20)
                LD.append(_a([tp+R_*(sx2*math.sin(b)+math.cos(b)*(F_*math.cos(a)+U2*math.sin(a))) for a in A_ for b in az]))
        s.e.set(np.concatenate(EY));s.ir.set(np.concatenate(IR));s.pu.set(np.concatenate(PU));s.ld.set(np.concatenate(LD))
def _gaze(C,look,front,t=0,mx=58):
    """unit gaze directions from eye centres to a world point, kept within mx degrees of the front"""
    f=_nrm(front);D=[]
    for c in C:
        d=f if look is None else _nrm(np.asarray(look,float)-c);a=math.degrees(math.acos(np.clip(d@f,-1,1)))
        if a>mx:d=_nrm(f*math.sin(math.radians(a-mx))+d*math.sin(math.radians(mx)))
        D.append(_nrm(d+_a([.012*math.sin(t*1.1),0,.012*math.sin(t*.8+1)])))
    return D
# ===================================================================== bucket
class Bucket:
    H,R0,R1,T=.34,.125,.172,.004        # height, inner radius at the bottom and at the rim
    def __init__(s,stache=True):
        st=s.st=steel_('bucketst',(.56,.57,.57),.34,14);wd=mat('buckgrip',color=(.30,.17,.08),rough=.5);H,a,b,T=s.H,s.R0,s.R1,s.T;r=lambda z:a+(b-a)*z/H
        pr=[(0,.012),(a,.012),(a+T,0),(a+T+.004,.006)]+[(r(z)+T+q,z) for z,q in((.02,0),(.085,0),(.09,.004),(.097,.004),(.102,0),(.225,0),(.23,.004),(.237,.004),(.242,0),(H-.012,0))]+[(b+T+.007,H-.010),(b+T+.009,H-.004),(b+T+.007,H+.002),(b+T,H+.004),(b,H),(b-.001,H-.012),(r(.18),.18),(a,.016),(0,.014)]
        s.body=_lathe('bucket',pr,st,56);s.body.data.set_sharp_from_angle(angle=1.1);s.parts=[s.body]
        for g in(1,-1):
            e=box('bear_',-.018,.018,-.002,.006,-.022,.022,st,.003);e.matrix_basis=Matrix.Translation((g*(b+T+.004),0,H-.045))@Matrix.Rotation(-g*math.pi/2,4,'Z');s.parts.append(e)
        Rh=b+T+.012;q=np.linspace(0,math.pi,40);s.bail=_tubeob('bail',np.c_[Rh*np.cos(q),0*q,Rh*1.02*np.sin(q)],.0034,st,8,up=(0,1,0));x=np.linspace(-1,1,14);s.grp=_tubeob('bailgrip',np.c_[x*.055,0*x,Rh*1.02*np.sqrt(np.clip(1-(x*.055/Rh)**2,0,1))],.0125*(1-.25*np.abs(x)**6),wd,14,up=(0,1,0));s.Rh=Rh
        R=b+T+.012;s.ld=_lathe('blid',[(0,.026),(.03,.025),(R*.55,.020),(R*.80,.012),(R*.86,.013),(R*.90,.010),(R,.006),(R,-.014),(R-.004,-.014),(R-.004,.003),(0,.018)],st,56);s.ld.data.set_sharp_from_angle(angle=.9);k=_tubeob('blidk',_bez([(-.036,0,.022),(-.034,0,.066),(.034,0,.066),(.036,0,.022)],14),.005,st,10,up=(0,1,0));k.parent=s.ld;s.lids=[s.ld,k]
        # contents
        s.nr,s.na=34,96;n=s.nr*s.na;s.gm=gel('bucketgum',(.60,.008,.006),.13,.10,trans=0);s.lm=gel('bucketlip',(.74,.05,.035),.14,.12,trans=0);s.lidm=_cr.mat_plain('bucketlid',(.50,.035,.022),.22,.8);s.mm=_cr.mat_plain('bucketmo',(.10,.004,.004),.4,.3);s.sm=_cr.mat_plain('buckst',tuple(.75*c for c in BR_),.3,.5);s.tm=_cr.mat_plain('buckte',(.72,.62,.44),.35,.3)
        s.su=_Geo('bgum',n,[f[::-1] for f in _tf(s.nr,s.na,cap=False)],s.gm);s.lip=_Geo('blip',48*12,[(i*12+j,((i+1)%48)*12+j,((i+1)%48)*12+(j+1)%12,i*12+(j+1)%12) for i in range(48) for j in range(12)],s.lm);s.ho=_Geo('bhole',49,[(48,i,(i+1)%48) for i in range(48)],s.mm);s.te=[box('btee',-.5,.5,-.5,.5,-.5,.5,s.tm,.08) for _ in range(6)];s.ey=Eyes('buck',s.lidm)
        s.mo=_Geo('bmous',4*12*8,sum([_tf(12,8,b=96*i) for i in range(4)],[]),s.sm) if stache else None
        s.str_=_Geo('bstream',40*14,_tf(40,14),s.gm);s.face=[s.lip.ob,s.ho.ob]+s.ey.objs+([s.mo.ob] if s.mo else []);s.objs=s.parts+[s.bail,s.grp]+s.lids+[s.su.ob,s.str_.ob]+s.face+s.te;s.ob=s.objs;s.on=True;s.lv=.7;s.Lk=0.;s.at(0,0,0);s.gum(0,mouth=0)
    def show(s,on=True):
        s.on=on
        for o in s.objs:o.hide_render=not on
        if on:s.str_.ob.hide_render=True;s.lid(s.Lk)
    def at(s,x,y=0,z=0,yaw=0,pitch=0,roll=0,handle=78,M=None):
        """stand it at x,y,z (middle of the bottom); pitch>0 tips it toward its front (-Y at yaw 0). Or give M, or hang(point). handle: 0 upright, 90 lying at the back, -90 at the front"""
        s.M=(M if M is not None else Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y')).copy()
        for o in s.parts:
            if not hasattr(s,'_b0'):s._b0={}
            s._b0.setdefault(o.name,o.matrix_basis.copy());o.matrix_basis=s.M@s._b0[o.name]
        s.hm=s.M@Matrix.Translation((0,0,s.H-.045))@Matrix.Rotation(D2(-handle),4,'X');s.bail.matrix_basis=s.grp.matrix_basis=s.hm;s.lid(s.Lk);return s.M
    def hang(s,p,yaw=0,swing=0,side=0):
        """hang from a hand at world point p (the wooden grip); swing/side degrees"""
        R_=Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(swing),4,'X')@Matrix.Rotation(D2(side),4,'Y');return s.at(0,handle=0,M=Matrix.Translation(Vector(p))@R_@Matrix.Translation((0,0,-(s.H-.045)-s.Rh*1.02)))
    def grip(s):return s.hm@Vector((0,0,s.Rh*1.02))
    def lid(s,k,M=None):
        """0 shut, .1 a crack, 1 swung open behind; None takes it away; or its own world matrix M (rests on z=0 of it)"""
        s.Lk=k
        for o in s.lids:o.hide_render=k is None or not s.on
        if M is not None:s.ld.matrix_basis=M;return
        if k is not None:
            q=s.R1+.014;s.ld.matrix_basis=s.M@Matrix.Translation((0,q,s.H+.004))@Matrix.Rotation(-D2(112*k),4,'X')@Matrix.Translation((0,-q,0))
    def lidgrip(s):return s.ld.matrix_basis@Vector((0,0,.056))
    def gum(s,t=0,level=.7,mouth=0,say=None,off=0,look=None,lid=.5,brow=0,rise=0.,face=1.,wob=0.,boil=0.,eye=1.):
        """the talking puddle. level 0..1; say/off lip sync; look world point; rise 0..1 pushes the face up out of the bucket (1: eyes above the rim); face 0..1 surfacing of eyes and mouth; wob slosh; boil bubbling"""
        o=mouth_of(say,t,off,mouth);s.lv=level;H,r0,b=s.H,s.R0,s.R1;sl=(b-r0)/H;lz=.02+level*(H-.045);Mi=_np(s.M);u=Mi[:3,:3].T@_a([0,0,1.]);on=s.on and level>.01
        for q in[s.su.ob]+s.face+s.te:q.hide_render=not on
        s.str_.ob.hide_render=True
        if not on:return
        th=np.arange(s.na)*2*math.pi/s.na;c,q_=np.cos(th),np.sin(th)
        if u[2]>.05:q=u[0]*c+u[1]*q_;z=(u[2]*lz-r0*q)/np.maximum(.03,u[2]+sl*q)
        else:z=np.where(u[0]*c+u[1]*q_>0,.012,H)
        z=np.clip(z,.013,H-.001);rr=r0+sl*z;ed=np.c_[rr*c,rr*q_,z];ce=ed.mean(0);tilt=max(0,1-u[2])
        fr=face*(1-min(1,tilt*3));rise=rise*fr;W=1/max(.6,b/.172)
        def h(X,Y):
            rad=np.hypot(X,(Y-.004));dome=rise*(.150+.6*max(0,(H-.034)-lz)*1)*np.clip(1-(rad/.156)**2.6,0,1)**.8;rip=(.0016+.004*wob)*np.sin(X*60+t*4)*np.sin(Y*52-t*3.3)+.006*o*fr*np.sin(np.hypot(X,(Y+.07)*1.3)*120-t*17)*np.exp(-np.hypot(X,Y+.07)*16)
            dip=-.045*o*fr*np.clip(1-(X/.070)**2-((Y+.050+.030*rise)/(.004+.040*o))**2,0,1)**.5;bo=boil*.010*np.maximum(0,np.sin(X*70+t*9)*np.sin(Y*64-t*7)*np.sin(X*31-Y*37+t*5));return dome+rip+bo+dip
        self_=s;prr=np.linspace(0,1,s.nr)**.8;P=ce+(ed-ce)*prr[:,None,None];X,Y=P[...,0],P[...,1];men=.004*np.exp(-(1-prr)/.03)[:,None];slosh=wob*.02*math.sin(t*7)*X/b;P[...,2]+=(h(X,Y)+slosh)*(1-prr[:,None]**14)+men;s.su.set(_ap(s.M,P.reshape(-1,3)))
        hh=lambda x,y:float(h(_a(x),_a(y)))+ce[2]+(0 if tilt<.001 else -(u[0]*(x-ce[0])+u[1]*(y-ce[1]))/max(.2,u[2]))
        if fr<.04:
            for q in s.face+s.te:q.hide_render=True
            return
        # mouth ring riding on the surface
        my=-.050-.030*rise;w,hy=.074-.012*o,.0035+.040*o;a=np.arange(48)*2*math.pi/48;lx=w*np.cos(a);ly=my+hy*np.sin(a)-.010*np.cos(a)**2*(1-o);L=_a([[x,y,hh(x,y)+.0035] for x,y in zip(lx,ly)]);T=np.roll(L,-1,0)-np.roll(L,1,0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        cn=L.mean(0);nn=np.cross(L-cn,T);nn=_nrm(nn.sum(0));nn=nn*np.sign(nn[2]);S=np.cross(T,nn);k=np.arange(12)*2*math.pi/12;rad=.0085*fr*(1+.12*np.sin(a*3+t))[:,None,None]
        s.lip.set(_ap(s.M,(L[:,None]+S[:,None]*np.cos(k)[None,:,None]*rad+nn*np.sin(k)[None,:,None]*rad*.85).reshape(-1,3)));s.ho.set(_ap(s.M,np.r_[L,cn[None]-nn*.018*o]+nn*.0005))
        e2=_nrm(np.cross(nn,[1,0,0]));
        for i,q in enumerate(s.te):
            q.hide_render=not on or o<.10;x=(i-2.5)/2.5*w*.60;y=my+hy*math.sqrt(max(0,1-(x/w)**2));e3=e2*(1 if e2[1]>0 else -1);ht=.016*min(1,max(.3,o/.4));p=_a([x,y,hh(x,y)+.002])-e3*(ht*.5+.004)+nn*.001;q.matrix_basis=s.M@_frame(p,(1,0,0),e2,nn)@Matrix.Diagonal((.0135,ht,.007,1))
        # moustache
        if s.mo:
            Q=[]
            for g in(1,-1):
                for i in range(2):
                    pt=[(g*(.006+.018*i),my+.022+hy*.55+.004*i),(g*(.022+.018*i),my+.040+hy*.5),(g*(.055+.010*i),my+.030+hy*.4),(g*(.088-.012*i),my-.004-.012*(1-i)+.004*math.sin(t*2.2+i+g))];B=_bez(_a([[x,y,0] for x,y in pt]),12)
                    for p in B:p[2]=hh(p[0],p[1])+.0065
                    Q.append(_tube(B,np.interp(np.linspace(0,1,12),[0,.3,.7,1],[.0055,.0082,.0062,.0012])*fr,8))
            s.mo.set(_ap(s.M,np.concatenate(Q)))
        # eyes
        r=.036*eye*(.4+.6*fr);C=[]
        for g in(1,-1):x,y=g*.056,.052-.022*rise;C.append([x,y,hh(x,y)+r*(.42-1.5*(1-fr))+.002*math.sin(t*1.6+g)])
        C=_ap(s.M,C);fw=Mi[:3,:3]@_nrm([0,-1,.55]);up=Mi[:3,:3]@_nrm([0,.55,1.]);s.eyec=C;s.ey.pose(C,r,_gaze(C,look,fw,t),fw,up,lid,brow);s.mouthc=_ap(s.M,cn)
        for q in s.face:q.hide_render=not on
    def pour(s,target,k0=0.,k1=1.,r=.016,t=0,land=0):
        """a stream of red liquid from the lowest point of the rim to world point target; it fills the way k0..k1 (grow k1 from 0 to start, then k0 to 1 to stop). Call after at() and gum()"""
        if k1-k0<.01 or not s.on:s.str_.ob.hide_render=True;return
        M=_np(s.M);u=M[:3,:3].T@_a([0,0,1.]);d=_nrm(-u*[1,1,0]) if abs(u[2])<.9999 else _a([0,-1,0]);p0=_ap(s.M,(d*(s.R1-.004)+[0,0,s.H+.002])[None])[0];T=np.asarray(target,float);q=np.linspace(max(0,k0),min(1,k1),40);dz=p0[2]-T[2]
        P=np.stack([p0[0]+(T[0]-p0[0])*(1-(1-q)**1.35),p0[1]+(T[1]-p0[1])*(1-(1-q)**1.35),p0[2]-dz*(.10*q+.90*q**1.9)+.006*np.sin(np.pi*np.clip(q*5,0,1))],1);sd=_nrm(np.cross(T-p0,[0,0,1])+1e-6)
        P+=sd*(.004*np.sin(q*22-t*21)*q)[:,None];R=r*(1.35-.65*q**.6)*(1+.10*np.sin(q*37-t*30));wd=1+1.6*np.exp(-q/.06);en=np.clip(_a([np.minimum(q-q[0],q[-1]-q)/.04]),0,1)[0]**.5 if k1<1 or k0>0 else 1;R=np.maximum(R*en,.0006);s.str_.set(_tube(P,R*wd,14,up=(0,0,1) if abs(_nrm(P[1]-P[0])[2])<.95 else (1,0,0),R2=R*(.75+.25*q)));s.str_.ob.hide_render=False;s.lip0=p0
# ===================================================================== tongs
class Tongs:
    """long steel fryer tongs. at(grip, toward, side): grip is where the hand squeezes them, toward points to the jaws, side is the direction the two arms open in"""
    L0,L1=-.20,.46                       # hinge and jaw tips, measured from the grip point
    def __init__(s):
        st=s.st=steel_('tongst',(.60,.60,.59),.24,30,(1,.1,1));n=40;y=np.linspace(s.L0,s.L1,n);u=(y-s.L0)/(s.L1-s.L0);s.gap=lambda y:np.interp(y,[-.20,-.19,-.17,-.10,0,.20,.36,.40,.43,.455,.46],[.0005,.006,.011,.0150,.0165,.0165,.0145,.010,.0055,.0006,.0006])
        w=np.interp(u,[0,.06,.86,.92,.97,1],[.010,.0125,.0125,.021,.024,.016]);z=s.gap(y);cup=np.interp(u,[0,.85,.92,1],[.0035,.0035,.008,.004]);V=[];K=9
        for i in range(n):
            for j in range(K):
                a=(j-(K-1)/2)/((K-1)/2);sc=.0035*abs(math.sin(y[i]*330))*(u[i]>.90)*abs(a)**8;V.append((a*w[i]*(1+sc*18),y[i],z[i]-cup[i]*(a*a)*(1 if u[i]<.9 else .0)+(.006*(1-a*a)*max(0,1-abs(u[i]-.955)/.05))))
        F=[(i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j) for i in range(n-1) for j in range(K-1)];s.arms=[]
        for g in(1,-1):
            o=new('tongarm',[(x,y_,z_*g) for x,y_,z_ in V],[f if g>0 else f[::-1] for f in F],st,True);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.0014;m.offset=1;s.arms.append(o)
        q=np.linspace(-math.pi*.5,math.pi*.5,12);s.sp=_tubeob('tongspring',np.c_[0*q,s.L0+.004-.010*np.cos(q),.0085*np.sin(q)],.0105,st,10,up=(1,0,0),R2=.0011);s.ring=_tubeob('tongring',np.c_[.0095*np.cos(np.linspace(0,2*math.pi,24)),s.L0-.016+.0095*np.sin(np.linspace(0,2*math.pi,24)),0*np.arange(24)],.0016,st,8,up=(0,0,1));s.objs=s.ob=s.arms+[s.sp,s.ring];s.at((0,0,1),(0,-1,0))
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on
    def at(s,grip,toward=(0,-1,0),side=(1,0,0),open=0.):
        """open 0..1 (0: jaws shut on a sheet of paper)"""
        y=_nrm(toward);z=np.asarray(side,float);z=_nrm(z-y*(z@y));x=np.cross(y,z);s.M=_frame(np.asarray(grip,float),x,y,z);s.o=open
        for o,g in zip(s.arms,(1,-1)):o.matrix_basis=s.M@Matrix.Translation((0,s.L0,0))@Matrix.Rotation(D2(g*9*open),4,'X')@Matrix.Translation((0,-s.L0,0))
        s.sp.matrix_basis=s.ring.matrix_basis=s.M;return s.M
    def follow(s,actor,k='r',toward=(0,-1,0),side=(1,0,0),open=0.):
        """put them in the hand of an Actor (after actor.hold(...)); fingers land on the arms"""
        return s.at(actor.grip(k),toward,side,open)
    def tip(s):return s.M@Vector((0,s.L1-.014,0))
    def paper(s,up=(0,0,1),depth=.018):
        """matrix for a sheet held in the jaws: origin the middle of the gripped edge, local +Y runs up the sheet (direction up, made square to the jaws' side axis), local +Z is its face normal"""
        n=_np(s.M)[:3,2];u=np.asarray(up,float);u=_nrm(u-n*(u@n));return _frame(_a(s.tip())-u*depth,np.cross(u,n),u,n)
# ===================================================================== the bear's shape (height 1, on z=0, facing -Y)
_ARM=[(.150,-.03,.535),(.225,-.075,.475),(.255,-.165,.445),(.190,-.262,.475)]          # bezier shoulder .. paw centre
_AR=(.078,.068,.062,.068)
_ML=(.0,.0,.668)                                                                      # height of the mouth line
def _ell(p,c,r):
    r=_a(r,float);q=(p-_a(c,float))/r;k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/r,axis=-1);return k0*(k0-1)/(k1+1e-9)
def _smin(ds,k):ds=np.stack(ds);m=ds.min(0);return m-k*np.log(np.exp(-(ds-m)/k).sum(0))
def _chain(p,P,R):
    out=[]
    for i in range(len(P)-1):a,b=P[i],P[i+1];ab=b-a;u=np.clip(((p-a)@ab)/(ab@ab),0,1);out.append(np.linalg.norm(p-a-u[...,None]*ab,axis=-1)-(R[i]+(R[i+1]-R[i])*u))
    return np.min(np.stack(out),0)
def _parts(p):
    """signed distances of the parts: torso, head without ears, ears, arms, legs"""
    d={};d['T']=_smin([_ell(p,(0,.02,.335),(.205,.158,.25)),_ell(p,(0,-.035,.345),(.170,.160,.17))],.02)
    d['H']=_smin([_ell(p,(0,-.010,.752),(.198,.168,.180)),_ell(p,(0,-.140,.690),(.122,.098,.082)),_ell(p,(0,-.232,.728),(.036,.030,.026))],.012)
    for n,g in(('l',1),('r',-1)):
        e=_ell(p,(g*.152,.0,.915),(.075,.052,.074));b=_ell(p,(g*.156,-.058,.922),(.046,.034,.044));d['E'+n]=-_smin([-e,b],.010)
        P=_bez(_a(_ARM)*[g,1,1],14);R=np.interp(np.linspace(0,1,14),[0,.4,.75,1],_AR);d['A'+n]=_chain(p,P,R)
        d['L'+n]=_smin([_chain(p,_a([(g*.102,.012,.22),(g*.112,.0,.10)]),(.095,.088)),_ell(p,(g*.116,-.060,.062),(.086,.128,.062))],.016)
    return d
def _bear(p,skip=()):
    d=_parts(p);return _smin([v for k,v in d.items() if k not in skip],.011)
def _nets(f,lo,hi,h):
    """naive surface nets: smooth quad mesh of f=0"""
    ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)];n=[len(a) for a in ax];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);D=np.concatenate([f(G[i]) [None] for i in range(n[0])]);I=D<0
    c=[D[i:n[0]-1+i,j:n[1]-1+j,k:n[2]-1+k] for i in(0,1) for j in(0,1) for k in(0,1)];co=[(i,j,k) for i in(0,1) for j in(0,1) for k in(0,1)];s=sum((q<0).astype(int) for q in c);act=(s>0)&(s<8);idx=np.full(act.shape,-1);idx[act]=np.arange(act.sum());V=np.zeros((act.sum(),3));W_=np.zeros(act.sum())
    for a in range(8):
        for b in range(a+1,8):
            if sum(x!=y for x,y in zip(co[a],co[b]))!=1:continue
            da,db=c[a][act],c[b][act];m=(da<0)!=(db<0);t=np.where(m,da/np.where(m,da-db,1),0)[:,None];V+=np.where(m[:,None],_a(co[a])+t*(_a(co[b])-_a(co[a])),0);W_+=m
    V=V/W_[:,None];V=(np.argwhere(act)+V)*h+_a(lo);F=[]
    for x in range(3):
        y,z=(x+1)%3,(x+2)%3;A_=np.moveaxis(I,(x,y,z),(0,1,2));B_=np.moveaxis(idx,(x,y,z),(0,1,2));e=A_[:-1,1:-1,1:-1]!=A_[1:,1:-1,1:-1];i,j,k=np.nonzero(e);q=np.stack([B_[i,j,k],B_[i,j+1,k],B_[i,j+1,k+1],B_[i,j,k+1]],1);fl=A_[i,j+1,k+1];q[~fl]=q[~fl][:,::-1];F.append(q)
    return V,np.concatenate(F)
def _grad(f,p,e=.002):return np.stack([f(p+_a(d)*e)-f(p-_a(d)*e) for d in np.eye(3)],-1)/(2*e)
def _march(f,p,d,step=.002,n=90):
    """move points along d until f>=0 there... used to carve: points with f(p)<0 stop at the far wall"""
    p=p.copy();go=f(p)<0
    for _ in range(n):
        if not go.any():break
        p[go]+=d[go]*step;go[go]=f(p[go])<0
    return p
_SH={}
def _cache(key,f):
    """geometry that takes seconds to work out is kept in tex/ (always safe to delete)"""
    p=TX+'bear_'+key+'.npz'
    try:
        with np.load(p) as z:return {k:z[k] for k in z.files}
    except Exception:pass
    d=f()
    try:q=p+'.%d.npz'%_os.getpid();np.savez(q,**d);_os.replace(q,p)
    except Exception:pass
    return d
def _shape():
    if not _SH:_SH.update(_cache('shape1',_mkshape))
    return _SH
def _mkshape():
    V,F=_nets(_bear,(-.34,-.36,-.02),(.34,.22,1.02),.0068)
    for _ in range(3):g=_grad(_bear,V);V=V-g*(_bear(V)/np.maximum(.3,(g*g).sum(1)))[:,None]
    g=_grad(_bear,V);N_=g/(np.linalg.norm(g,axis=1)[:,None]+1e-9);th=np.full(len(V),.30);go=np.ones(len(V),bool)
    for s in np.linspace(.02,.30,15):
        o=go&(_bear(V-N_*s)>0);th[o]=s;go&=~o
    return dict(V=V,F=F,N=N_,th=th)
def _gum_mat(name,deep=(.42,.003,.005),lit=(.86,.022,.010),see=float(_os.environ.get('SEE','.6'))):
    """gel() with thickness: thin places and edges glow brighter, 'cut' faces are pale and matt, 'dark' is the inside of the mouth"""
    m=gel(name,(.6,.006,.006),.10,.13,trans=.58);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF'];q=[n for n in nt.nodes if n.type=='BSDF_TRANSLUCENT'][0]
    at=N('ShaderNodeAttribute');at.attribute_name='gum';sp=N('ShaderNodeSeparateXYZ');L(at.outputs['Vector'],sp.inputs[0]);lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.32;ma=N('ShaderNodeMath');ma.operation='MAXIMUM';L(sp.outputs[0],ma.inputs[0]);p=N('ShaderNodeMath');p.operation='POWER';L(lw.outputs['Facing'],p.inputs[0]);p.inputs[1].default_value=1.6;L(p.outputs[0],ma.inputs[1])
    def mix(f,a,c):
        x=N('ShaderNodeMix');x.data_type='RGBA';L(f,x.inputs[0])
        for i,v in((6,a),(7,c)):
            if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
            else:L(v,x.inputs[i])
        return x.outputs[2]
    c=mix(ma.outputs[0],deep,lit);c=mix(sp.outputs[1],c,(.80,.10,.055));c=mix(sp.outputs[2],c,(.05,.002,.003));L(c,b.inputs['Base Color']);L(c,b.inputs['Emission Color']);e=N('ShaderNodeMath');e.operation='MULTIPLY_ADD';L(ma.outputs[0],e.inputs[0]);e.name='glow';e.inputs[1].default_value=.20;e.inputs[2].default_value=.07;L(e.outputs[0],b.inputs['Emission Strength'])
    c=mix(ma.outputs[0],(.36,.002,.003),(1,.15,.045));c=mix(sp.outputs[2],c,(.05,.0,.0));L(c,q.inputs[0]);r=N('ShaderNodeMath');r.operation='MULTIPLY_ADD';L(sp.outputs[1],r.inputs[0]);r.inputs[1].default_value=.30;r.inputs[2].default_value=.13;L(r.outputs[0],b.inputs['Roughness'])
    if see:      # a little real refraction, so windows and lamps behind him swim through his body
        x0=[n for n in nt.nodes if n.name==m['mix']][0];to=x0.outputs[0].links[0].to_socket;g=N('ShaderNodeBsdfRefraction');g.inputs['IOR'].default_value=1.22;g.inputs['Roughness'].default_value=.10;L(mix(ma.outputs[0],(.62,.02,.015),(1,.20,.08)),g.inputs[0]);z=N('ShaderNodeMixShader');k=N('ShaderNodeMath');k.operation='SUBTRACT';k.inputs[0].default_value=1;k.use_clamp=True;ad=N('ShaderNodeMath');ad.operation='ADD';L(sp.outputs[1],ad.inputs[0]);L(sp.outputs[2],ad.inputs[1]);L(ad.outputs[0],k.inputs[1]);f=N('ShaderNodeMath');f.operation='MULTIPLY';L(k.outputs[0],f.inputs[0]);f.inputs[1].default_value=see;L(f.outputs[0],z.inputs[0]);L(x0.outputs[0],z.inputs[1]);L(g.outputs[0],z.inputs[2]);L(z.outputs[0],to)
    return m
class _Curve:
    """points carried by a bent arm: u along the curve, offsets in a frame that slides along it"""
    def __init__(s,P,ref):s.C,s.T,s.A,s.B,s.L=s.fr(P,ref)
    @staticmethod
    def fr(P,ref,n=40):
        C=_bez(P,120);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];q=np.linspace(0,l[-1],n);C=np.stack([np.interp(q,l,C[:,i]) for i in range(3)],1);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=_a(ref,float);A_=[]
        for t in T:u=_nrm(u-t*(u@t));A_.append(u)
        A_=_a(A_);return C,T,A_,np.cross(T,A_),l[-1]
    def bind(s,V):
        d=((V[:,None]-s.C[None])**2).sum(2);i=d.argmin(1);o=V-s.C[i];tt=(o*s.T[i]).sum(1);k=len(s.C)-1;f=np.clip(i+tt/(s.L/k),0,k);s.f=f;c,t,a,b=[s.at(X,f) for X in(s.C,s.T,s.A,s.B)];o=V-c;s.o=np.stack([(o*t).sum(1),(o*a).sum(1),(o*b).sum(1)],1);return s
    def bind2(s,V):
        c,t,a,b=[s.at(X,s.f) for X in(s.C,s.T,s.A,s.B)];o=V-c;s.o=np.stack([(o*t).sum(1),(o*a).sum(1),(o*b).sum(1)],1)
    @staticmethod
    def at(X,f):i=np.minimum(f.astype(int),len(X)-2);w=(f-i)[:,None];return X[i]*(1-w)+X[i+1]*w
    def go(s,P,ref,twist=0):
        C,T,A_,B_,L_=s.fr(P,ref);k=np.clip((s.L/L_)**.5,.72,1.25);a=np.radians(twist)*s.f/(len(C)-1);ca,sa=np.cos(a)[:,None],np.sin(a)[:,None];t,a0,b0=[s.at(X,s.f) for X in(T,A_,B_)];a1=a0*ca+b0*sa;b1=b0*ca-a0*sa;return s.at(C,s.f)+t*s.o[:,:1]+a1*s.o[:,1:2]*k+b1*s.o[:,2:3]*k
class BearCrab:
    HT=1.83
    def __init__(s,ear='l',bite='r'):
        S=_shape();V=s.V=S['V'];N_=S['N'];s.n=len(V);d=_parts(V);s.d=d;s.side=ear;s.bs=bite
        g=['T','H','Al','Ar','Ll','Lr'];D=np.stack([d['T'],np.minimum(d['H'],np.minimum(d['El'],d['Er'])),d['Al'],d['Ar'],d['Ll'],d['Lr']]);W_=np.exp(-(D-D.min(0))/.016);s.W=dict(zip(g,W_/W_.sum(0)))
        s.thin=np.exp(-np.maximum(0,S['th']-.05)/.085);s.cv={}
        for n,q in(('l',1),('r',-1)):
            s.cv[n]=_Curve(_a(_ARM)*[q,1,1],(0,0,1.));m=s.W['A'+n]>.004;s.cv[n].m=m;s.cv[n].bind(V[m])
        # broken ear: the points of the ear drop to a rough stump
        e='E'+ear;q=1 if ear=='l' else -1;f=lambda p:_bear(p,(e,))-.004-.004*np.sin(p[...,0]*130)*np.sin(p[...,1]*150+1);m=(f(V)>.001)&(d[e]<.004);s.stump=V.copy();c=_a([q*.10,0,.80]);o=c-V[m];o/=np.linalg.norm(o,axis=1)[:,None];s.stump[m]=_march(lambda p:-f(p),V[m],o,.0015,120);s.sm_=m.astype(float)
        # bite mark at the paw: a big scallop with tooth marks round its edge
        q=1 if bite=='l' else -1;cv=s.cv[bite];ax=_nrm(cv.T[-1]*.75-q*cv.B[-1]*.8);tip=cv.C[-1]+cv.T[-1]*.012+ax*.066;x=_nrm(np.cross(ax,[0,0,1.]));y=np.cross(ax,x);sc=[tip-ax*.018+(x*math.cos(a)+y*math.sin(a))*.048 for a in np.arange(9)*2*math.pi/9]
        f=lambda p:np.minimum(np.linalg.norm(p-tip,axis=-1)-.054,np.min([np.linalg.norm(p-c,axis=-1)-.018 for c in sc],0));m=(f(V)<0)&(s.W['A'+bite]>.5);s.bit=V.copy();s.bit[m]=_march(f,V[m],np.tile(-ax,(m.sum(),1)),.0012,140);s.bm=m.astype(float);s.cb=_Curve(_a(_ARM)*[q,1,1],(0,0,1.));s.cb.m=cv.m;s.cb.bind(V[cv.m]);s.cb.bind2(s.bit[cv.m])
        s.gm=_gum_mat('beargum');s.g=_Geo('bear',s.n,S['F'],s.gm,at={'gum':np.zeros((s.n,3))})
        # the ear as its own piece
        q=1 if ear=='l' else -1;s.eo=_a([q*.140,0,.880]);f=lambda p:-_smin([-_parts(p)[e],_ell(p,(0,-.010,.752),(.198,.168,.180))-.002-.004*np.sin(p[...,0]*130)*np.sin(p[...,1]*150+1)],.003);Ev,Ef=_nets(f,(min(q*.04,q*.26),-.09,.80),(max(q*.04,q*.26),.09,1.01),.005);cu=(_ell(Ev,(0,-.010,.752),(.198,.168,.180))<.010).astype(float)
        s.ear=new('bearear',Ev-s.eo,Ef,s.gm,True);a=s.ear.data.attributes.new('gum','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.c_[np.full(len(Ev),.75),cu,0*cu].astype(np.float32).ravel())
        lm=s.lm=_gum_mat('bearlid',(.30,.004,.006),(.62,.02,.012));s.ey=Eyes('bear',lm);s.lipm=gel('bearlip',(.62,.018,.014),.14,.12,trans=0);K=56;s.K=K;s.lip=_Geo('bearlip',K*12,[(i*12+j,((i+1)%K)*12+j,((i+1)%K)*12+(j+1)%12,i*12+(j+1)%12) for i in range(K) for j in range(12)],s.lipm)
        s.ho=_Geo('bearmouth',K*6+1,[f for f in _tf(6,K,cap=False)]+[(5*K+i,5*K+(i+1)%K,6*K) for i in range(K)],_set(_cr.mat_plain('bearmo',(.20,.008,.010),.35,.4),Emission_Color=(.5,.01,.01,1),Emission_Strength=.06));s.tn=_Geo('beartng',9*12,_tf(9,12),_cr.mat_plain('beartg',(.42,.05,.045),.3,.5));s.te=_Geo('bearteeth',8*8,sum([[(b+0,b+1,b+2,b+3),(b+4,b+5,b+1,b+0),(b+5,b+6,b+2,b+1),(b+6,b+7,b+3,b+2),(b+7,b+4,b+0,b+3)] for b in range(0,64,8)],[]),_cr.mat_plain('bearte',(.72,.62,.44),.35,.3));s.te.ob.data.shade_flat()
        s.mo=_Geo('bearmous',4*14*10,sum([_tf(14,10,b=140*i) for i in range(4)],[]),_cr.mat_plain('bearms',tuple(.80*c for c in BR_),.34,.4));s.objs=[s.g.ob,s.ear,s.lip.ob,s.ho.ob,s.tn.ob,s.te.ob,s.mo.ob]+s.ey.objs;s.ob=s.objs;s.on=True;s.xs=np.linspace(-.16,.16,41);s.pose()
    def show(s,on=True):
        s.on=on
        for o in s.objs:o.hide_render=not on
        if on:s.ear.hide_render=not s.eh
    def glow(s,k):
        """extra inner light, for shots with nothing bright behind him: 0 none .. 1 lit like a lamp shade"""
        s.gm.node_tree.nodes['glow'].inputs[2].default_value=.07+.95*k
    # ---- face
    @staticmethod
    def jaw(p,o):
        """the chin drops as the mouth opens"""
        p=p.copy();w=np.exp(-np.maximum(0,np.abs(p[:,0])-.05)**2/.0035)*_sv(-.03,-.15,p[:,1])*_sv(_ML[2]+.004,_ML[2]-.030,p[:,2])*np.exp(-np.maximum(0,.61-p[:,2])**2/.002);p[:,2]-=.040*o*w;p[:,1]+=.012*o*w;return p
    def front(s,x,z):
        """y of the face at x,z"""
        x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float));y=np.full(x.shape,-.30);f=lambda y:np.minimum(_parts(np.stack([x,y,z],-1))['H'],9)
        for _ in range(14):y=y+np.clip(f(y),-.02,.05)*.95
        return y
    def pose(s,x=0,y=0,yaw=0,z=0,t=0,dist=0,run=0,l='mould',r='mould',head=(0,0,0),twist=0,lean=0,roll=0,mouth=0,say=None,off=0,look=None,lid=.5,brow=0,jig=0,squash=0,fall=0,on='front',ear='on',bite=0,wob=1.,walk=None,crouch=0):
        o=mouth_of(say,t,off,mouth);H=s.HT;V=s.V.copy()
        if ear!='on':m=s.sm_>0;V[m]=s.stump[m]
        if bite:m=s.bm>0;V[m]=V[m]*(1-bite)+s.bit[m]*bite
        # mouth: the skin inside the ring is pushed in
        zc=_ML[2]-.020*o;w,hy=.082-.012*o,.0035+.034*o
        q=(V[:,0]/w)**2+((V[:,2]-zc)/hy)**2;ins=(V[:,1]<-.12)&(q<1);dk=np.zeros(s.n)
        if o>.03:V[ins,1]+=(.105*min(1,o*3)*np.clip(1-q,0,1)**.35)[ins];dk[ins]=1
        V=s.jaw(V,o)
        # ---- walking: the feet shear forward and lift, the body tips from leg to leg
        st=(.30+.34*run);ph=dist/(st*2)*1.;mv=(1. if dist else 0) if walk is None else walk;F={}
        for n,g in(('l',0.),('r',.5)):
            p=(ph+g)%1;duty=.60-.12*run
            if p<duty:dy=-st*(.5-p/duty);lf=0
            else:u=(p-duty)/(1-duty);dy=-st*(-.5+_sv(0,1,u));lf=(.055+.06*run)*math.sin(u*math.pi)
            F[n]=(dy*mv/H,lf*mv)
        rl=roll+mv*(6.5-3*run)*math.sin(ph*2*math.pi+.9);bob=mv*(.012+.02*run)*abs(math.sin(ph*2*math.pi+.9));tw=twist+mv*7*math.sin(ph*2*math.pi);ln=lean+13*run*mv
        B=_rot('z',tw)@_rot('y',rl)@_rot('x',ln);pv=_a([0,.0,.16]);up=_a([0,0,bob-.09*crouch]);bd=lambda P:(P-pv)@B.T+pv+up
        hB=B@_rot('z',head[0])@_rot('y',head[2])@_rot('x',head[1]-.8*ln-(48*min(1,max(0,fall)) if on=='front' else -14*min(1,max(0,fall))));hp=_a([0,.01,.590]);hd=lambda P:(P-hp)@hB.T+bd(hp[None])[0]
        # ---- arms
        out=bd(V)*s.W['T'][:,None]+hd(V)*s.W['H'][:,None];s.tipw={};R_=s.world(x,y,z,yaw,0,on);inv=np.linalg.inv(R_[:3,:3]*H)
        s._st=(bd,hd,hB,B)
        for n,g,c in(('l',1,l),('r',-1,r)):
            P=_a(_ARM)*[g,1,1];rest=P.copy();c=dict(k=c) if isinstance(c,str) else dict(c or dict(k='mould'));sw=mv*math.sin(ph*2*math.pi+(0 if g<0 else math.pi))
            S0=bd(P[:1])[0]
            def res(c):
                c=dict(k=c) if isinstance(c,str) else c;k=c.get('k','mould')
                if 'p' in c:return inv@(_a(c['p'],float)-R_[:3,3]),inv@_nrm(c.get('d',(0,-1,0)))
                if k=='mouth':d=_nrm([-g*.60,.62,.50]);return s._mc_local(o,hd)-d*.050,d
                Q,d=dict(mould=((.145,-.250,.470),(-.55,-.80,.20)),side=((.285,-.060,.360),(.10,-.25,-1.)),up=((.200,-.300,.640),(-.10,-.25,1.)),chest=((.10,-.245,.52),(-.9,-.3,.3)),wide=((.42,-.06,.56),(1,-.1,.25)),reach=((.17,-.40,.56),(-.1,-1,.15)),table=((.17,-.36,.40),(-.1,-1,-.35)))[k]
                Q=_a(Q)*[g,1,1];d=_a(d)*[g,1,1]
                if k in('mould','side'):Q=Q+_a([0,-.055*sw*(1+run),.03*run*mv+.02*run*sw])
                if 'q' in c:Q=_a(c['q'],float)
                if 'd' in c:d=_a(c['d'],float)
                return bd((Q+_a(c.get('add',(0,0,0)),float)*[g,1,1])[None])[0],B@_nrm(d)
            if 'mix' in c:
                (E0,d0),(E1,d1)=res(c['a']),res(c['b']);k=c['mix'];E_=E0*(1-k)+E1*k+B@_a([g*.05,-.09,0])*4*k*(1-k);d=_nrm(d0)*(1-k)+_nrm(d1)*k
            else:E_,d=res(c)
            d=_nrm(d);L_=np.linalg.norm(E_-S0);a=B@_nrm(c.get('pole',(g*.80,-.30,-.55)));P=_a([S0,S0+a*max(.075,L_*.33),E_-d*max(.085,L_*.33),E_])
            m=s.cv[n].m;cv=s.cb if bite>=.5 and n==s.bs else s.cv[n];out[m]+=cv.go(P,B@_a([0,0,1.]),c.get('twist',0))*s.W['A'+n][m][:,None];s.tipw[n]=(E_,d)
        for n in'lr':
            dy,lf=F[n];h=_sv(.27,.085,V[:,2]);T=bd(V)*(1-h)[:,None]+(V+[0,dy,0])*h[:,None];lft=lf*h;T[:,2]+=lft;T[:,1]-=0
            if lf:k=_sv(.13,.0,V[:,2]);T[:,2]+=lf*.6*np.clip((V[:,1]+.02)/.1,-1,1)*k                        # heel comes up
            out+=T*s.W['L'+n][:,None]
        # ---- jelly
        J=.0016*wob+.012*jig+.004*mv*(1+run)
        def jel(P):
            P=P.copy();hz=np.clip(P[:,2],0,1.1);P[:,0]+=J*np.sin(t*12.5-hz*5)*hz**1.3*1.6+J*.45*np.sin(P[:,2]*21-t*15)*np.sign(P[:,0]+1e-6)*np.clip(np.abs(P[:,0])*8,0,1)*_sv(.05,.2,P[:,2]);P[:,1]+=J*.9*np.sin(t*10.3+1-hz*4)*hz**1.3+J*.45*np.sin(P[:,2]*17-t*14+2)*_sv(.05,.2,P[:,2])
            q=squash+J*.8*np.sin(t*13.7);P[:,2]*=1-q;P[:,:2]*=1+q*.55;return P
        s._jel=jel;lie=min(1,max(0,fall));Mw=s.world(x,y,z,yaw,lie,on);wo=lambda P:(jel(np.atleast_2d(P))*H)@Mw[:3,:3].T+Mw[:3,3];W_=wo(out);dz=0
        if lie>0:
            bo=(s.W['Al']+s.W['Ar'])<.3;dz=z-(W_[bo,2].min()*lie+W_[:,2].min()*(1-lie))-.030*lie;sh=_a([0,0,dz]);f0=wo
            def wo(P):q=f0(P)+sh;h=q[:,2]-z;k=.035;q[:,2]=z+np.where(h<k,k*np.exp((np.minimum(h,k)-k)/k)*1.,h)-0*k;q[:,2]-=k*math.exp(-1-.030/k*0)*lie*np.exp(-np.maximum(0,q[:,2]-z)/.05)*.9;return q
            W_=wo(out);ax=_nrm(Mw[:3,:3]@_a([0,0,1.])*[1,1,0]);q=(W_@ax);bo=(s.W['Al']+s.W['Ar'])<.3;q0,q1=q.min(),q.max();nb=26;ib=np.clip(((q-q0)/(q1-q0+1e-9)*nb).astype(int),0,nb-1);lo_=np.full(nb,np.nan)
            for i in range(nb):
                w_=bo&(ib==i)
                if w_.any():lo_[i]=W_[w_,2].min()-z
            ok=~np.isnan(lo_);xb=q0+(np.arange(nb)+.5)*(q1-q0)/nb;lo_=np.interp(xb,xb[ok],lo_[ok]);lo_[:2]=lo_[2];lo_[-2:]=lo_[-3]
            for _ in range(3):lo_=np.convolve(np.pad(lo_,2,'edge'),[.1,.2,.4,.2,.1],'valid')
            f1=wo;kk=_sv(.75,1,lie)*.92
            def wo(P):q=f1(P);q[:,2]-=np.interp(q@ax,xb,lo_)*kk*np.exp(-np.maximum(0,q[:,2]-z)/.8);q[:,2]=np.maximum(q[:,2],z+.002);return q
            W_=wo(out)
        s._wo=wo;s._Mw=Mw;s.g.set(W_);cut=np.maximum(s.sm_*(ear!='on')*(s.stump!=s.V).any(1),s.bm*bite);at=s.g.ob.data.attributes['gum'];at.data.foreach_set('vector',np.c_[np.maximum(s.thin,.6*cut),cut,dk].astype(np.float32).ravel());s.g.ob.data.update()
        # ---- face parts, laid on the resting skin and then carried like the head
        fa=lambda P:wo(hd(P));K=s.K;a=np.arange(K)*2*math.pi/K;lx=w*np.cos(a);lz=zc+hy*np.sin(a)-.016*np.cos(a)**2*(1-o);L0=np.stack([lx,s.front(lx,lz)-.002,lz],1);L1=s.jaw(L0,o)
        nn=np.stack([lx*2.2,0*lx-1,0*lx],1);nn/=np.linalg.norm(nn,axis=1)[:,None];T=np.roll(L1,-1,0)-np.roll(L1,1,0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S_=np.cross(T,nn);b=np.arange(12)*2*math.pi/12;rad=.0098*(1-.25*np.abs(np.cos(a))**3)[:,None,None]
        s.lip.set(fa((L1[:,None]+S_[:,None]*np.cos(b)[None,:,None]*rad+nn[:,None]*np.sin(b)[None,:,None]*rad).reshape(-1,3)));cn=L1.mean(0);dp=.100*min(1,o*3)+.001;Rg=[(L1-cn)*_a([k,1-dq*.0,k])+cn+_a([0,dq*dp,0])+_a([0,.030*(1-k),0]) for dq,k in((0,1),(.12,1.06),(.35,1.12),(.6,1.05),(.85,.75),(1,.35))];s.ho.set(fa(np.r_[np.concatenate(Rg),(cn+[0,dp+.02,0])[None]]))
        Te=[]
        for i in range(8):
            X=(i-3.5)*.0148;zz=zc+hy*math.sqrt(max(0,1-(X/w)**2))-.016*(X/w)**2*(1-o);yy=float(s.front(X,zz));wd,h=.0066,(.0165-.001*abs(i-3.5)+.0015*((i*7)%3))*_sv(.02,.14,o);p=_a([X,yy+.007,zz+.002]);Te+=[p+_a(v) for v in((-wd,-.002,0),(wd,-.002,0),(wd-.001,-.001,-h),(-wd+.001,-.001,-h),(-wd,.007,0),(wd,.007,0),(wd-.001,.005,-h),(-wd+.001,.005,-h))]
        s.te.set(fa(_a(Te)));s.te.ob.hide_render=not s.on or o<.05;u=np.linspace(0,1,9);bz=zc-hy*.86;p=s.jaw(_a([[0,float(s.front(0,bz)),bz]]),o)[0];s.tn.set(fa(_tube(np.c_[0*u,p[1]+.014+.075*u,p[2]+.004+.012*np.sin(u*3)],.045*np.sin(np.clip(u*.9+.1,0,1)*math.pi)**.5+.001,12,R2=.011*np.sin(np.clip(u*.9+.1,0,1)*math.pi)**.5+.001)));s.tn.ob.hide_render=not s.on or o<.05
        Q=[]
        for g in(1,-1):
            for i in range(2):
                wg=.004*math.sin(t*9+i*2+g)*min(1,o*3)+.0015*math.sin(t*2.2+i);x0=g*(.012+.026*i);z0=_ML[2]+.032-.002*i;y0=float(s.front(x0,z0));ln=1 if i else .82;p=_a([x0,y0,z0]);Q.append(_tube(_bez([p+_a([0,.008,0]),p+_a([g*.026*ln,-.028,.012+wg]),p+_a([g*.080*ln,-.020,-.004+wg]),p+_a([g*(.120-.016*i)*ln,.018,-.062*ln+wg*2])],14),np.interp(np.linspace(0,1,14),[0,.3,.45,.7,1],[.0095,.0125,.0105,.0095,.0015]),10))
        s.mo.set(fa(np.concatenate(Q)));C=fa(_a([[g*.080,-.148,.806] for g in(1,-1)]));f3=lambda v:Mw[:3,:3]@hB@_nrm(v);fw=_a([f3((g*.10,-1,.0)) for g in(1,-1)]);uu=f3((0,.05,1));mid=(fw[0]+fw[1])/2;s.ey.pose(C,.041*H,_gaze(C,look,mid,t,52),fw,uu,lid,brow);s.eyec=C
        s.mouthc=fa(cn[None])[0];s.eh=ear not in('on','off');s.ear.hide_render=not(s.on and s.eh)
        if s.eh:
            if isinstance(ear,str):
                p,d=s.tipw[ear];d_=Mw[:3,:3]@d;p=wo(p[None])[0]+d_*.085*H*.92;up_=_nrm(d_*.8+_a([0,0,.6]));fy=-(Mw[:3,:3]@_a([0,-1.,0]));fy=_nrm(fy-up_*(fy@up_));s.ear.matrix_basis=_frame(p,np.cross(fy,up_),fy,up_)@Matrix.Scale(H,4)
            else:s.ear.matrix_basis=Matrix(ear)@Matrix.Scale(H,4)
        s.y0=float(W_[:,2].min())
    @staticmethod
    def arm(a,b,k):return dict(a=a,b=b,mix=float(k))
    @staticmethod
    def trip(t,dur=.62):
        """(fall, squash, jig): slow tip, slap, two bounces of jelly"""
        if t<=0:return 0.,0.,0.
        if t<dur:return (t/dur)**2.4,0.,.3*t/dur
        q=t-dur;e=math.exp(-q*5.5);return 1.-.07*abs(math.sin(q*9))*e,.16*e*math.cos(q*21),2.2*math.exp(-q*2.6)
    def _mc_local(s,o,hd):zz=_ML[2]-.020*o;return hd(_a([[0,float(s.front(0,zz))-.004,zz]]))[0]
    def world(s,x,y,z,yaw,fall,on):
        a=(90 if on=='front' else -90)*fall;py=(-.10 if on=='front' else .10)*s.HT;R_=_rot('z',yaw)@_rot('x',a);M=np.eye(4);M[:3,:3]=R_;M[:3,3]=_a([x,y,z],float)+_rot('z',yaw)@_a([0,py,0])-R_@_a([0,py,0]);return M
    def paw(s,k='r',out=0):
        """world point of a paw; out moves it past the tip, in metres"""
        p,d=s.tipw[k];q=s._wo(p[None])[0];return _mw(q+s._Mw[:3,:3]@d*(out))
    def earmat(s,p,yaw=0,flat=False):
        """matrix for the loose ear lying (flat) or standing at world point p"""
        M=Matrix.Translation(Vector(p))@Matrix.Rotation(D2(yaw),4,'Z');return M@(Matrix.Translation((0,0,.052*s.HT*.9))@Matrix.Rotation(D2(-90),4,'X')@Matrix.Translation((0,0,-.02)) if flat else Matrix.Translation((0,0,.02*s.HT)))
# ===================================================================== the mould
def _cast(lev,x,z,y0,sg):
    """how far the bear (grown by lev) reaches from the parting plane y0 toward sg*y, over a grid"""
    y=np.full(x.shape,y0+sg*.46);dn=np.zeros(x.shape,bool)
    for _ in range(46):
        d=_bear(np.stack([x,y,z],-1))-lev;dn|=(y-y0)*sg<=0;y=np.where(dn,y0,y-sg*np.maximum(d,.0006)*(d>.0008))
        if (dn|(d<=.0008)).all():break
    return np.maximum(0,(y-y0)*sg)
def _blur(a,n=1):
    for _ in range(n):p=np.pad(a,1,'edge');a=(p[1:-1,1:-1]*4+p[:-2,1:-1]*2+p[2:,1:-1]*2+p[1:-1,:-2]*2+p[1:-1,2:]*2+p[:-2,:-2]+p[2:,2:]+p[:-2,2:]+p[2:,:-2])/16
    return a
class Mould:
    XW,Z0,Z1,Y0=.335,-.030,1.050,-.01
    def __init__(s):
        H=BearCrab.HT;st=s.st=steel_('mouldst',(.44,.45,.46),.36,7,(1,1,.35));inn=s.inn=steel_('mouldin',(.60,.59,.57),.22,5,(1,1,1));dk=steel_('moulddk',(.20,.20,.21),.45,9);nx,nz=100,158;gx=np.linspace(-s.XW,s.XW,nx);gz=np.linspace(s.Z0,s.Z1,nz);X,Z=np.meshgrid(gx,gz);s.half=[];K_=_cache('mould1',lambda:{'%s%d'%(n,g):_cast(l,X,Z,s.Y0,g) for n,l in(('a',.004),('b',.030)) for g in(-1,1)})
        for sg in(-1,1):
            a=_blur(K_['a%d'%sg]);hole=np.sqrt(np.clip(.034**2-X**2,0,1))*(Z>.90);a=np.maximum(a,hole);b=K_['b%d'%sg];b=np.maximum(b,np.sqrt(np.clip(.058**2-X**2,0,1))*(Z>.90));b=np.maximum(_blur(np.maximum(b,.030),3),_blur(a)+.016)
            ed=(np.abs(X)>s.XW-.016)|(Z<s.Z0+.016)|(Z>s.Z1-.016);b=np.where(ed&(b<.05),.040,b)
            V=np.concatenate([np.stack([X,s.Y0+sg*(a+.0008),Z],-1).reshape(-1,3),np.stack([X,s.Y0+sg*b,Z],-1).reshape(-1,3)]);n=nx*nz;F=[];mi=[]
            for i in range(nz-1):
                for j in range(nx-1):q=(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j);F.append(q if sg<0 else q[::-1]);mi.append(1);q=tuple(k+n for k in q);F.append(q[::-1] if sg<0 else q);mi.append(0)
            rim=[(0*nx+j) for j in range(nx)]+[i*nx+nx-1 for i in range(1,nz)]+[(nz-1)*nx+j for j in range(nx-2,-1,-1)]+[i*nx for i in range(nz-2,0,-1)]
            for p,q in zip(rim,rim[1:]+rim[:1]):f=(p,q,q+n,p+n);F.append(f[::-1] if sg<0 else f);mi.append(0)
            V=V*H;o=new('mould',V,F,st,True);o.data.materials.append(inn);o.data.polygons.foreach_set('material_index',mi);o.data.set_sharp_from_angle(angle=1.0);s.half.append(o)
        s.front,s.back=s.half;s.fx=[];s.bx=[];W_=s.XW*H;y0=s.Y0*H
        def par(o,p,l):o.parent=p;l.append(o)
        for z in(.12,.52,.92):                      # hinges on his left (+x), toggle clamps on the other side
            zz=z*H;par(cyl('hinge',.017,zz-.075,zz-.003,W_+.018,y0,dk,18),s.back,s.bx);par(cyl('hinge',.017,zz+.003,zz+.075,W_+.018,y0,dk,18),s.front,s.fx)
            par(box('hlf',W_-.05,W_+.012,y0+.050,y0+.080,zz-.07,zz-.008,dk,.004),s.back,s.bx);par(box('hlf',W_-.05,W_+.012,y0-.080,y0-.050,zz+.008,zz+.07,dk,.004),s.front,s.fx)
            zz=(z+.05)*H;par(box('cl',-W_-.022,-W_+.05,y0+.05,y0+.085,zz-.03,zz+.03,dk,.005),s.back,s.bx);par(box('cl',-W_-.022,-W_+.05,y0-.10,y0-.05,zz-.03,zz+.03,dk,.005),s.front,s.fx);k=_tubeob('clh',_a([(-W_-.030,y0+.07,zz),(-W_-.045,y0+.0,zz),(-W_-.040,y0-.09,zz),(-W_-.02,y0-.13,zz-.05),(-W_-.02,y0-.135,zz-.14)]),.009,st,10,up=(0,0,1));par(k,s.front,s.fx)
        for x in(-.27,.27):
            for z in(.02,.33,.72,1.005):
                if abs(z-.72)<.01 or abs(z-.33)<.01:x_=x*1.13
                else:x_=x
                for sg,h,l in((-1,s.front,s.fx),(1,s.back,s.bx)):
                    o=cyl('bolt',.014,0,.016,0,0,dk,6,smooth=False);o.matrix_basis=Matrix.Translation((x_*H,y0+sg*.052,z*H))@Matrix.Rotation(-sg*math.pi/2,4,'X');par(o,h,l)
        for x in(-.22,.22):par(box('mft',x*H-.05,x*H+.05,-.42,.42,s.Z0*H-.045,s.Z0*H,dk,.008),s.back,s.bx)
        f=_lathe('funnel',[(.060,0),(.062,.02),(.15,.13),(.156,.135),(.150,.138),(.055,.022),(.054,-.02)],st,40);f.matrix_basis=Matrix.Translation((0,y0,s.Z1*H));par(f,s.back,s.bx);s.fz=s.Z1*H
        # sight glass on the front half: a brass-capped tube that shows the level
        gx_=-.245*H;br=mat('mbrass',color=(.55,.36,.12),rough=.3,metal=1);yg=y0-.085;s.gz=(.06*H,.90*H);gl=glassy('mglass',(.93,.96,.95),.10)
        for z in s.gz:par(box('gcap',gx_-.022,gx_+.022,yg-.024,y0-.03,z-.022,z+.022,br,.005),s.front,s.fx)
        par(cyl('gtube',.0145,s.gz[0]+.02,s.gz[1]-.02,gx_,yg,gl,20),s.front,s.fx);s.gm=gel('mouldgum',(.62,.008,.006),.20,.10,trans=0);s.col=cyl('gcol',.0115,0,1,0,0,s.gm,16);s.col.matrix_basis=Matrix.Translation((gx_,yg,s.gz[0]));par(s.col,s.front,s.fx);s.gx=(gx_,yg)
        # the liquid inside: the bear's own skin, everything above the level pressed flat
        S=_cache('coarse1',lambda:dict(zip('VF',_nets(_bear,(-.34,-.36,-.02),(.34,.22,1.02),.013))));s.V=S['V'];s.liq=new('mouldliq',s.V*H,S['F'],s.gm,True);n=48;s.pool=new('mpool',[(0,0,0)]+[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n),0) for i in range(n)],[(0,i+1,(i+1)%n+1) for i in range(n)],s.gm,True)
        s.objs=s.half+s.fx+s.bx+[s.liq,s.pool];s.ob=s.objs;s.on=True;s.k=0.;s.cutx=False;s.at(0,0,0);s.open(0);s.fill(0)
    def show(s,on=True):
        s.on=on
        for o in s.objs:o.hide_render=not on
        s._vis()
    def _vis(s):
        for o in [s.front]+s.fx:o.hide_render=not s.on or s.cutx
        s.liq.hide_render=not(s.on and s.k>.004);s.pool.hide_render=not(s.on and s.k>.96);s.col.hide_render=not(s.on and s.k>.004 and not s.cutx)
    def cut(s,on=True):
        """take the front half away, to watch the liquid climb in the bear-shaped hollow"""
        s.cutx=on;s._vis()
    def at(s,x=0,y=0,z=0,yaw=0,M=None):
        """stand it on the floor at x,y,z, or give the matrix M (origin under the middle, on the floor)"""
        s.M=(M or Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')).copy();s.R_=s.M@Matrix.Translation((0,0,.045-s.Z0*BearCrab.HT));s.back.matrix_basis=s.liq.matrix_basis=s.R_;s.p=(x,y,z,yaw);s.open(getattr(s,'o',0));s.fill(s.k)
    def bear(s):
        """keyword arguments for BearCrab.pose that stand him in the hollow: c.pose(**m.bear(), t=t)"""
        x,y,z,w=s.p;return dict(x=x,y=y,z=z+.045-s.Z0*BearCrab.HT,yaw=w)
    def open(s,k,deg=128):
        """0 shut .. 1 the front half swung wide on its hinges (his left side)"""
        s.o=k;W_=s.XW*BearCrab.HT+.018;y0=s.Y0*BearCrab.HT;s.front.matrix_basis=s.R_@Matrix.Translation((W_,y0,0))@Matrix.Rotation(D2(deg*k),4,'Z')@Matrix.Translation((-W_,-y0,0))
    def fill(s,k,t=0):
        """red liquid 0..1: rises in the sight glass and in the hollow, and stands in the funnel above .96"""
        H=BearCrab.HT;s.k=k;lv=.985*min(1,k/.97);V=s.V.copy();a=V[:,2]>lv;q=np.stack([V[a,0],V[a,1],np.full(a.sum(),lv)],1);w=np.ones(len(q))
        for _ in range(22):
            i=np.nonzero(_bear(q)>-.002)[0] if _==0 else i[_bear(q[i])>-.002]
            if not len(i):break
            w[i]*=.90;q[i,0]=V[a][i,0]*w[i];q[i,1]=(V[a][i,1]-.0)*w[i]
        V[a,:2]=q[:,:2];V[a,2]=lv+.0016*np.sin(V[a,0]*60+t*5)*np.sin(V[a,1]*50-t*4);V=V*H;s.liq.data.vertices.foreach_set('co',V.astype(np.float32).ravel());s.liq.data.update();h=max(.002,(s.gz[1]-s.gz[0]-.02)*min(1,k/.97));s.col.matrix_basis=Matrix.Translation((*s.gx,s.gz[0]))@Matrix.Diagonal((1,1,h,1));q=min(1,max(0,(k-.96)/.04));r=.055+.075*q;s.pool.matrix_basis=s.R_@Matrix.Translation((0,s.Y0*H,s.fz+.022+.09*q))@Matrix.Diagonal((r,r,1,1));s._vis()
    def hole(s):
        """world point to pour at"""
        return s.R_@Vector((0,s.Y0*BearCrab.HT,s.fz+.06))
# ===================================================================== the lint
class Lint:
    """a real red gummy bear, 2 cm high, with pocket fluff on it"""
    def __init__(s,size=.02,fluff=True):
        V,F=_nets(_bear,(-.34,-.36,-.02),(.34,.22,1.02),.016);d=_parts(V);th=np.where(np.minimum(np.minimum(d['El'],d['Er']),np.minimum(d['Al'],d['Ar']))<.01,.8,.30);s.size=size;s.o=new('lint',V,F,_gum_mat('lintgum',(.42,.002,.003),(.90,.03,.012)),True);a=s.o.data.attributes.new('gum','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.c_[th,0*th,0*th].astype(np.float32).ravel());s.objs=[s.o];r=random.Random(3)
        if fluff:
            G=[];f=[]
            for i in range(11):
                p=_a([r.uniform(-.2,.2),r.uniform(-.22,.1),r.uniform(.1,.9)]);g=_grad(_bear,p[None])[0];p=p-g*_bear(p[None])[0]/max(.3,g@g);q=[p]+[p+_nrm(g)*r.uniform(.01,.10)+_a([r.gauss(0,.12) for _ in range(3)])*(k+1)*.6 for k in range(3)];G.append(_tube(_bez(q,9),np.full(9,.0045),4));f+=_tf(9,4,b=i*36)
            o=new('fluff',np.concatenate(G),f,mat('fluff',color=(.42,.43,.47),rough=1),True);o.parent=s.o;s.objs.append(o)
        s.ob=s.objs;s.at((0,0,0))
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on
    def at(s,p,yaw=0,pitch=0,roll=0,M=None):
        """stand it on point p; pitch -90 lays it on its back (then p is under it). Or M @ (unit bear, z up)"""
        q=Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y');dz=.17*abs(math.sin(D2(pitch)))+.24*abs(math.sin(D2(roll)));s.o.matrix_basis=(M if M is not None else Matrix.Translation(Vector(p))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Translation((0,0,dz*s.size))@q)@Matrix.Scale(s.size,4)
# ===================================================================== Dry Eye Eel: batter, jaws, tear
def fried(eel,on=True,bubbles=True):
    """golden batter on or off for an Eel. Call once per frame at most; cheap"""
    if not hasattr(eel,'_fry'):
        B=noise_mat('batter',(.20,.062,.010),(.56,.25,.045),17,.5,1.0,.34,.62,coat=.22,sss=0);nt=B.node_tree;u=[n for n in nt.nodes if n.type=='BUMP'][0];u.inputs['Distance'].default_value=.012
        for n in nt.nodes:
            if n.type=='TEX_NOISE' and n.outputs[0].links[0].to_node==u:n.inputs['Scale'].default_value=75;n.inputs['Detail'].default_value=6
        tx=bpy.data.textures.new('crunch','CLOUDS');tx.noise_scale=.028;tx.noise_depth=2;L=[];fh=eel.fh;sk=[x for q in fh.eyes for x in q['obs']]+fh.teethob+[fh.thr]+fh.nos
        for o in list(eel.objs.values())+eel.xt:
            if any(o is q for q in sk) or not len(o.data.materials):continue
            L.append((o,o.data.materials[0]))
            if o not in(fh.fl,fh.dors):d=o.modifiers.new('crunch','DISPLACE');d.texture=tx;d.strength=.030;d.mid_level=.42;d.texture_coords='LOCAL';d.show_render=d.show_viewport=False
        eel._fry=(B,L)
    B,L=eel._fry
    for o,m in L:
        q=B if on else m
        if o.data.materials[0]!=q:o.data.materials[0]=q
        if 'crunch' in o.modifiers:o.modifiers['crunch'].show_render=o.modifiers['crunch'].show_viewport=on
    eel.fh.fl.hide_render=on or eel.fh.ob.hide_render
class EelJaws:
    """moray jaws for an Eel: ej=EelJaws(eel) once; each frame, after eel.put()/arms, call ej.pose(...) in place of eel.done()"""
    def __init__(s,eel):
        s.e=eel;fl=s.fl=noise_mat('phar',(.40,.055,.055),(.62,.16,.13),60,.22,.5,coat=.9);gm=_cr.mat_plain('pharin',(.16,.012,.016),.25,.8);tm=_cr.mat_plain('phart',(.86,.80,.64),.22,.6);s.neck=_Geo('phneck',22*20,_tf(22,20),fl);n,k=16,17;s.n,s.k=n,k;F=[]
        for g in(0,1):
            b=g*n*k;f=[(b+i*k+j,b+i*k+j+1,b+(i+1)*k+j+1,b+(i+1)*k+j) for i in range(n-1) for j in range(k-1)];F+=f if g==0 else [q[::-1] for q in f]
        s.jw=_Geo('phjaw',2*n*k,F,fl);m=s.jw.ob.modifiers.new('s','SOLIDIFY');m.thickness=.006;m.offset=-1;s.rnd=random.Random(4);s.T=[]
        for g in(1,-1):
            for sd in(1,-1):
                for i in range(6):u=.22+.76*i/5.;s.T.append((g,sd,u,s.rnd.uniform(.8,1.2)*(1.35 if i>3 else 1)))
        s.te=_Geo('phteeth',len(s.T)*6*6,sum([_tf(6,6,b=36*i) for i in range(len(s.T))],[]),tm);s.gul=_Geo('phgul',14*13,[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(13) for j in range(12)],gm);s.obs=[s.neck.ob,s.jw.ob,s.te.ob,s.gul.ob]
        # tear
        w=s.wat=mat('tear',color=(.92,.96,1),rough=.02,coat=1);_set(w,Transmission_Weight=.80,IOR=1.33,Emission_Color=(.8,.9,1,1),Emission_Strength=.10);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=14,radius=1);s.drop=bpy.context.object;s.drop.name='tear';s.drop.data.materials.append(w);bpy.ops.object.shade_smooth()
        for v in s.drop.data.vertices:
            if v.co.z>0:v.co.x*=1-.55*v.co.z**2;v.co.y*=1-.55*v.co.z**2;v.co.z*=1.45
        s.trail=_Geo('teartrail',30*8,_tf(30,8),w);s.objs=s.obs+[s.drop,s.trail.ob];s.ob=s.objs
        for o in s.objs:o.hide_render=True
    def show(s,on=True):
        for o in s.objs:o.hide_render=True
    def pose(s,t=0,wide=0.,inner=0.,bite=.6,say=None,off=0,apply=True,**k):
        """wide 0..1 outer jaws from shut to unhinged; inner 0..1 the second jaws slide out of the throat; bite 0..1 how far those open. Other arguments go to the head (yaw, pitch, head, lid, gaze...); say works as in eel.done"""
        fh=s.e.fh;on=not fh.ob.hide_render
        if apply:s.e.done(t,say,off,open=0,**k)
        if wide>0:kw={a:b for a,b in k.items() if a!='blinkseed'};kw.setdefault('lid',.44);fh.pose(open=1.75*wide,t=t,**kw)
        s.drop.hide_render=s.trail.ob.hide_render=True
        for o in s.obs:o.hide_render=not(on and inner>.01)
        if on and inner>.01:
            HW=lambda P:_ap(fh.H,P);a=math.radians(30)*wide;f=_a([0,-math.cos(a),-math.sin(a)]);u=_a([0,-math.sin(a),math.cos(a)]);x=_a([1.,0,0]);wg=.004*math.sin(t*9)*inner;p0=_a([0,-.045,-.022]);L=.055+.150*inner;c=p0+f*L+x*wg;q=np.linspace(0,1,22);P=p0+(c-p0)*q[:,None]+u*(.010*np.sin(q*math.pi))[:,None];R=np.interp(q,[0,.35,.7,.9,1],[.024,.021,.0195,.025,.022])*(1+.05*np.sin(q*60)*(q>.1));s.neck.set(HW(_tube(P,R,20,up=u,R2=R*.92)))
            V=[];n,k_=s.n,s.k;JL=.064;top={}
            for g in(1,-1):
                an=math.radians(6+36*bite)*g;fd=f*math.cos(an)+u*math.sin(an);ud=u*math.cos(an)-f*math.sin(an)
                w=lambda v:.0235*np.sqrt(np.clip(1-(np.maximum(0,v-.25)/.76)**2.2,0,1))+.0006;hh=lambda v:.0215*np.sqrt(np.clip(1-(np.maximum(0,v-.10)/.91)**2,0,1))+.0006
                for i in range(n):
                    v=i/(n-1.);cc=c-f*.010+fd*JL*v
                    for j in range(k_):th=j/(k_-1)*math.pi;V.append(cc+x*w(v)*math.cos(th)+ud*g*hh(v)*math.sin(th))
                top[g]=(fd,ud,w)
            s.jw.set(HW(_a(V)));G=[]
            for g,sd,v,z in s.T:fd,ud,w=top[g];b=c-f*.010+fd*JL*v+x*sd*(float(w(_a(v)))-.0025);l=.0135*z;q=np.linspace(0,1,6)[:,None];Pt=b+ud*g*.002-ud*g*l*q-fd*l*.55*q**2;G.append(_tube(Pt,np.linspace(.0026,.0002,6),6,up=x))
            s.te.set(HW(np.concatenate(G)));Q=[]
            for i in range(14):
                an=(i/13.-.5)*2*math.radians(6+36*bite)
                for j in range(13):y=(j/12.-.5)*2;Q.append(c-f*.002+x*y*.021+(f*math.cos(an)+u*math.sin(an))*.020*(.3+.7*(1-y*y)**.5)*(.25+.75*abs(an)/math.radians(6+36*bite)))
            s.gul.set(HW(_a(Q)));s.innerc=_mw(HW(c[None])[0])
    def _skin(s,P,cen):
        """put the tear's path on the real surface, bumps of the batter included"""
        ob=s.e.fh.ob;e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());I=_np(ob.matrix_world.inverted());Q=P.copy()
        for i in range(1,len(P)):
            o=_nrm((P[i]-cen)*[1,1,.35]);a=_ap(_M(I),(P[i]+o*.05)[None])[0];h,q,_,_=e.ray_cast(_mw(a),_mw(I[:3,:3]@-o),distance=.09)
            if h:Q[i]=_a(ob.matrix_world@q)
        Q[2:-1]=(Q[1:-2]+Q[2:-1]*2+Q[3:])/4+0;return Q
    def tear(s,k,target,eye=0,r=.0085,well=.34,run=.72):
        """k 0..1: wells up on the lower lid (to `well`), runs down the cheek (to `run`), falls to world point target (1). Call last. Returns the drop's world position, or None"""
        fh=s.e.fh
        for o in(s.drop,s.trail.ob):o.hide_render=True
        if k<=0 or k>=1:return None
        g=fh.eyes[eye]['g'];F_=_np(fh.eyes[eye]['F']);R0=fh.R0;lo=(F_@_a([0,-R0*.66,R0*1.02,1]))[:3];i0=int(np.argmin(abs(fh.hs-(EYE_[0]+.010))));j=lambda a:a if g>0 else NP_-1-a;jj=[a for a in range(NP_//2,-1,-1) if fh.up[i0,j(a),2]<EYE_[1]-R0*1.12];P=[fh.up[i0,j(a)] for a in jj]+[fh.lo[i0,j(a)] for a in range(0,NP_//2,2)]
        P=_ap(fh.H,_a(P));P=np.r_[lo[None],P];cen=_ap(fh.H,_a([[0,-fh.hs[i0],0]]))[0];P=s._skin(P,cen);m=max(2,int(np.argmin(P[:,2]))+1);P=P[:m];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];at=lambda u:_a([np.interp(u*l[-1],l,P[:,c]) for c in range(3)]);T=np.asarray(target,float);sx=sy=sz=1.;grow=float(_sv(0,1,k/well)) if k<well else 1.
        if k<well:p=at(0)+_a([0,0,-.0015])*grow;rr=r*(.25+.75*grow);sz=.8
        elif k<run:u=(k-well)/(run-well);u=u*u*(3-2*u);p=at(u);rr=r*(1-.1*u);sz=1.05
        else:u=(k-run)/(1-run);p=at(1);p=p+(T-p)*_a([u,u,u*u]);rr=r*.95;sz=1.1-.2*math.exp(-u*5)
        if k<run:o_=_nrm(p-cen);p=p+o_*rr*.35
        s.drop.hide_render=fh.ob.hide_render;s.drop.matrix_basis=Matrix.Translation(_mw(p))@Matrix.Diagonal((rr*sx,rr*sy,rr*sz,1))
        if k>=well:
            e=min(1,(k-well)/(run-well));e=e*e*(3-2*e);q=np.linspace(0,max(.02,e),30);C=_a([at(v) for v in q]);C=C+_a([_nrm(v-cen) for v in C])*.0007;s.trail.set(_tube(C,.0034+.0008*np.sin(q*40),8,up=_nrm(C[0]-cen),R2=np.full(30,.0016)));s.trail.ob.hide_render=fh.ob.hide_render
        return _mw(p)
EYE_=(.156,.040);NP_=49             # from eel.py
