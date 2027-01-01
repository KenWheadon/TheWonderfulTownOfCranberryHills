"""void.py : Vice Principal Void, a person-shaped hole with a bun, half-moon glasses and a very long finger. Behind the outline there is nothing, and in the nothing there are stars.
v=Void(R, at=(x,y), yaw=0, rise=1, head=(forward,side,down), look=place, ...) : every argument a number, a list of [second, value] or a function of the time. The whole body is computed for each picture (R.TICK), nothing is keyed.
hole(R,at,open) is the way to the shadow dimension; fall() and lift() take somebody down and up again; hollow() is what comes back."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from motion import smooth
from acting import ev
import setpieces as SP
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
def dark(name='Void',rim=1.,sun=False,stars=1.):
    """black, with stars that do not move when it does: a window, not a surface. sun: what is behind it after a holiday"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); L.new(e.outputs[0],o.inputs[0]); c=N.new('ShaderNodeTexCoord')
    def op(k,a,b=None,cl=False):
        x=N.new('ShaderNodeMath'); x.operation=k; x.use_clamp=cl
        for i,y in enumerate((a,b)):
            if y is None: continue
            if hasattr(y,'links'): L.new(y,x.inputs[i])
            else: x.inputs[i].default_value=y
        return x.outputs[0]
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(16/9,1,1); L.new(c.outputs['Window'],mp.inputs[0]); tot=0
    for sc,th,k,of in((17,.050,1.,0),(38,.055,.55,3.3)):
        v=N.new('ShaderNodeTexVoronoi'); v.voronoi_dimensions='2D'; v.inputs['Scale'].default_value=sc; a=N.new('ShaderNodeVectorMath'); a.inputs[1].default_value=(of,of*.7,0); L.new(mp.outputs[0],a.inputs[0]); L.new(a.outputs[0],v.inputs['Vector']); s=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],s.inputs[0]); d=op('MULTIPLY',op('SUBTRACT',1.,op('DIVIDE',v.outputs['Distance'],op('MULTIPLY',th*2.,s.outputs[0])),True),k*1.5*stars); tot=d if tot==0 else op('ADD',tot,d)
    lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.30; f=op('MULTIPLY',op('POWER',lw.outputs['Facing'],2.6),.55*rim)
    def mix(kind,fac,a,b):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=kind
        for i,y in((0,fac),(6,a),(7,b)):
            if hasattr(y,'links'): L.new(y,x.inputs[i])
            else: x.inputs[i].default_value=y
        return x.outputs[2]
    base=(.0012,.0008,.0030,1)
    if sun:
        sp=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Window'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(sp.outputs['Y'],r.inputs[0]); E=r.color_ramp.elements; E[0].position=.05; E[0].color=(.02,.10,.22,1); E[1].position=1.; E[1].color=(.03,.008,.10,1)
        for p,q in((.30,(.03,.16,.28,1)),(.315,(1.,.42,.06,1)),(.50,(.75,.10,.16,1)),(.72,(.22,.02,.22,1))): x=E.new(p); x.color=q
        base=r.outputs[0]
    cc=N.new('ShaderNodeCombineColor'); [L.new(tot,cc.inputs[i]) for i in range(3)]; col=mix('ADD',1. if not sun else .4,base,cc.outputs[0]); col=mix('ADD',1.,col,mix('MULTIPLY',1.,(.30,.12,.85,1) if not sun else (1.,.5,.2,1),(lambda g:([L.new(f,g.inputs[i]) for i in range(3)],g.outputs[0])[1])(N.new('ShaderNodeCombineColor')))); L.new(col,e.inputs[0]); return m
PROF=[(0,.36),(.012,.33),(.04,.23),(.10,.165),(.22,.135),(.45,.120),(.75,.130),(1.0,.150),(1.22,.182),(1.36,.205),(1.44,.198),(1.50,.140),(1.55,.085),(1.60,.062),(1.66,.060),(1.70,.080),(1.76,.122),(1.84,.150),(1.92,.158),(2.0,.146),(2.07,.108),(2.105,.066),(2.12,.056),(2.14,.068),(2.18,.088),(2.225,.088),(2.265,.062),(2.285,.030),(2.30,.012),(2.34,.004),(2.38,.0008)]
NZ=1.60; NA=44
def ring_z():
    Z=[p[0] for p in PROF]; o=[]
    for a,b in zip(Z,Z[1:]): n=max(1,int((b-a)/.035)); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o+[Z[-1]])
ZS=ring_z(); RS=np.interp(ZS,[p[0] for p in PROF],[p[1] for p in PROF])
def tubev(P,R,n,ref=(0,0,1)):
    """rings of a tube through points"""
    P=np.asarray(P,float); R=np.asarray(R,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; u=np.array(ref,float)
    if abs(T[0]@u)>.92: u=np.array([1.,0,0])
    O=[]; a=np.arange(n)*2*pi/n
    for p,d,r in zip(P,T,R): x=np.cross(d,u); x/=np.linalg.norm(x)+1e-9; y=np.cross(x,d); u=y; O.append(p+r*(np.outer(np.cos(a),x)+np.outer(np.sin(a),y)))
    return np.concatenate(O)
def tubef(m,n,b): return [(b+i*n+j,b+i*n+(j+1)%n,b+(i+1)*n+(j+1)%n,b+(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(b+j for j in range(n))[::-1],tuple(b+(m-1)*n+j for j in range(n))]
bez=lambda a,b,c,n:np.array([(1-u)**2*np.array(a)+2*u*(1-u)*np.array(b)+u*u*np.array(c) for u in np.linspace(0,1,n)])
FN=9; ARM=16; TEN=9
REST=dict(L=dict(at=(.10,.24,-.34),dir=(-.8,.35,-.4),palm=(0,-1,-.3),curl=.5),R=dict(at=(.06,.27,-.30),dir=(-.8,.25,-.4),palm=(0,-1,-.3),curl=.5))      # hands folded
class Void:
    def __init__(s,R,at=(0,0),yaw=0.,z=0.,rise=1.,head=(0,0,0),look=None,lid=.42,low=.12,brow=.55,eyes=1.,gaze=(0,0),hands=None,mouth='v',frown=.5,roll=0.,sun=False,size=1.,wide=0.,letter='v',lips=1.):
        s.R=R; s.a=dict(at=at,yaw=yaw,z=z,rise=rise,head=head,look=look,lid=lid,low=low,brow=brow,eyes=eyes,gaze=gaze,frown=frown,roll=roll,wide=wide); s.hands=hands or (lambda t:REST); s.sun=sun; s.size=size; s.letter=letter; s.lips=lips
        s.m=dark('Void',1.,sun); s.body=mesh('void',s.verts(0),s.faces(),s.m); s.body.visible_glossy=True
        g=mat('VGold',(.85,.60,.20),.22,1.); w=mat('VStarch',(.88,.87,.84),.55); k=mat('VRib',(.50,.02,.05),.5); sv=mat('VWhis',(.75,.76,.78),.15,1.); wh=mat('VEye',(.92,.90,1.),.4,emit=2.4 if not sun else 1.8); s.wh=wh
        # what hangs on the head
        s.H=empty('vh'); s.H.rotation_mode='QUATERNION'; s.C=empty('vc'); s.C.rotation_mode='QUATERNION'; s.W=[]
        q=prim('cyl',V((.02,.0,2.205)),(.017,.017,.44),mat('VPencil',(.95,.55,.03),.45),(0,1.05,.35),0,seg=8); q.parent=s.H; d=V((sin(1.05)*cos(.35),sin(1.05)*sin(.35),cos(1.05))); q=lathe([(.017,0),(.004,.042),(0,.044)],mat('VTip',(.80,.62,.42),.6),8,'tip',s.H,False); q.matrix_basis=Matrix.Translation(V((.02,0,2.205))+d*.219)@Matrix.Rotation(.35,4,'Z')@Matrix.Rotation(1.05,4,'Y'); q=prim('cyl',V((.02,0,2.205))-d*.232,(.019,.019,.034),mat('VRub',(.85,.32,.34),.7),(0,1.05,.35),0,seg=10); q.parent=s.H
        if not sun:
            for sd in(-1,1):         # half-moon glasses, far down
                P=[(sd*.068+.050*cos(a),-.176,1.853+.042*sin(a)*(1 if sin(a)<0 else .12)) for a in np.linspace(0,2*pi,33)]; tube(P,.0046,g,8,'vg',s.H); tube([(sd*.117,-.174,1.856),(sd*.150,-.10,1.872),(sd*.162,.0,1.885)],.0042,g,8,'vg',s.H)
                tube([(sd*.158,-.03,1.88),(sd*.185,.0,1.76),(sd*.150,.05,1.62),(sd*.07,.10,1.58)],.0034,g,6,'vch',s.H)
            tube([(-.019,-.178,1.858),(0,-.181,1.868),(.019,-.178,1.858)],.0044,g,8,'vg',s.H)
        else:
            k2=mat('VShade',(.010,.010,.012),.06,Coat_Weight=1.)
            for sd in(-1,1): o=prim('sph',V((sd*.066,-.160,1.897)),(.122,.040,.092),k2,seg=24); o.parent=s.H; tube([(sd*.120,-.150,1.905),(sd*.158,-.05,1.90),(sd*.160,.02,1.89)],.006,k2,8,'vg',s.H)
            box((-.012,-.182,1.898),(.012,-.172,1.912),k2,'br',.003,s.H); st=mat('VStraw',(.80,.60,.26),.8); lathe([(.155,2.030),(.165,2.045),(.36,2.035),(.40,2.055),(.36,2.052),(.17,2.062),(.155,2.14),(.13,2.165),(0,2.17)],st,40,'hat',s.H,False); lathe([(.172,2.062),(.168,2.095)],mat('VBand',(.85,.12,.30),.6),40,'hb',s.H,False)
        lathe([(.070,1.545),(.098,1.520),(.112,1.555),(.080,1.612),(.071,1.618),(.066,1.60)],w,36,'coll',s.C,False)
        for sd in(-1,1): o=mesh('cp',[(0,-.108,1.565),(sd*.075,-.100,1.55),(sd*.052,-.142,1.470),(sd*.012,-.128,1.525)],[(0,1,2,3)],w,False,s.C); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
        if not sun:
            for sd in(-1,1): tube([(sd*.075,-.06,1.54),(sd*.085,-.165,1.42),(sd*.045,-.200,1.28),(0,-.196,1.17)],.0065,k,8,'lan',s.C)
            c=box((-.070,-.205,1.045),(.070,-.199,1.155),w,'badge',.002,s.C); [setattr(SP.text(x,(0,-.2065,z),sz,mat('VInk',(.02,.02,.05),.5),(90,0,0)),'parent',s.C) for x,z,sz in(('VICE',1.123,.040),('PRINCIPAL',1.082,.0225))]
            o=prim('cyl',V((.055,-.215,1.21)),(.036,.036,.022),sv,(0,pi/2,0),.004,seg=20); o.parent=s.C; box((.047,-.250,1.214),(.063,-.215,1.228),sv,'wh',.002,s.C)
        else:
            r=random.Random(2); cs=[mat('Fl%d'%i,q,.6) for i,q in enumerate(((.95,.12,.40),(1.,.55,.05),(.95,.90,.80),(.60,.10,.75)))]; yl=mat('FlY',(1.,.75,.05),.5)
            for i in range(17):
                a=2*pi*i/17; p=V((.175*sin(a),-.150*cos(a)-.02,1.475-.105*max(0,cos(a))**1.5)); 
                for j in range(5): b=2*pi*j/5+i; o=prim('sph',p+V((.028*cos(b),-.016*max(0,cos(a)),.028*sin(b))),(.044,.030,.044),cs[i%4],seg=10); o.parent=s.C
                o=prim('sph',p+V((0,-.022*cos(a),0)),(.022,.022,.022),yl,seg=8); o.parent=s.C
        for i in range(2): e=empty('vcf'); e.rotation_mode='QUATERNION'; lathe([(.034,-.030),(.046,-.034),(.050,.028),(.044,.036),(.034,.034)],w,26,'cf',e,False); s.W.append(e)
        # the face is drawn: two eyes and a mouth, flat light on nothing
        s.eye=[mesh('ve',[(0,0,0)]*(1+28),[(0,1+i,1+(i+1)%28) for i in range(28)],wh,False) for _ in(0,1)]; pk=mat('VPup',(.002,.001,.006),.5); s.pup=[mesh('vp',[(0,0,0)]*(1+20),[(0,1+i,1+(i+1)%20) for i in range(20)],pk,False) for _ in(0,1)]; s.mo=mesh('vm',[(0,0,0)]*(1+36),[(0,1+i,1+(i+1)%36) for i in range(36)],wh,False)
        for o in s.eye+s.pup+[s.mo]: o.visible_shadow=False
        if sun: [setattr(o,'hide_render',True) for o in s.eye+s.pup]
        R.TICK.append(s.upd); s.upd(0)
    def g(s,k,t): return ev(s.a[k],t)
    def frame(s,t):
        """spine, frames of head and chest, in the room"""
        x,y=s.g('at',t)[:2]; yw=math.radians(s.g('yaw',t)); r=max(.004,s.g('rise',t)); f,sd,dn=s.g('head',t); Z=Matrix.Rotation(yw,3,'Z'); sway=V((.012*sin(t*1.1),.010*sin(t*.8+1),0)); top=V((sd,-f,(NZ-dn)))+sway; top.z*=r; c=V((sd*.10,-f*.02,NZ*.62*r)); B=lambda u:c*(2*u*(1-u))+top*u*u; dB=lambda u:(c*(2*(1-2*u))+top*2*u).normalized()
        nk=B(1.); tn=dB(1.); up=V((0,0,1)); ax=tn.lerp(up,.72).normalized(); L=s.g('look',t); O=V((x,y,s.g('z',t)))
        fw=V((0,-1,0))
        if L is not None: q=Z.transposed()@(V(L)-O)-(nk+V((0,0,.30*r))); fw=q.normalized()
        fz=fw-ax*fw.dot(ax)*.35; fz.normalize(); xa=(-fz).cross(up).normalized()*-1; xa=fz.cross(up).normalized()*-1; ya=-fz; za=xa.cross(ya).normalized(); xa=ya.cross(za).normalized(); Hd=Matrix((xa,ya,za)).transposed()@Matrix.Rotation(math.radians(s.g('roll',t)),3,'Y')
        ct=dB(.86); cz=ct.lerp(up,.3).normalized(); cx=V((1,0,0)); cy=cz.cross(cx).normalized(); cx=cy.cross(cz).normalized(); Ch=Matrix((cx,cy,cz)).transposed(); cu=B(.90)
        return O,Z,r,B,nk,Hd,cu,Ch
    def world(s,t):
        O,Z,r,B,nk,Hd,cu,Ch=s.frame(t); k=min(1.,r**.5); T=Matrix.Translation; S=Matrix.Scale(k,4); return T(O)@(Z@Hd).to_4x4().copy() if 0 else (T(O+Z@nk)@(Z@Hd).to_4x4()@S@T((0,0,-NZ)), T(O+Z@cu)@(Z@Ch).to_4x4()@S@T((0,0,-NZ*.90)))
    def mouth(s,t): return s.world(t)[0]@V((0,-.16,1.79))
    def hand(s,t,i):
        """wrist, direction of the fingers, palm, in the room. at: out, forward, up from the chest; or room=place"""
        O,Z,r,B,nk,Hd,cu,Ch=s.frame(t); h=s.hands(t)['LR'[i]]; sx=1 if i==0 else -1; f=lambda v:Z@V((sx*v[0],-v[1],v[2])); c=O+Z@cu
        if 'room' in h: return V(h['room']),V(h['dir']).normalized(),V(h['palm']).normalized(),h.get('curl',.3),h.get('point',0)
        return c+f(h['at']),f(h['dir']).normalized(),f(h['palm']).normalized(),h.get('curl',.3),h.get('point',0)
    def verts(s,t):
        O,Z,r,B,nk,Hd,cu,Ch=s.frame(t); kr=min(1.,.35+.65*r) if r>.05 else .35+13*r*0; kr=min(1.,.45+.55*min(1,r*1.3)); a=np.arange(NA)*2*pi/NA; Zn=np.array(Z); Hn=np.array(Hd); Cn=np.array(Ch); nkn=np.array(nk); hs=min(1.,r**.5); out=[]
        for z,rr in zip(ZS,RS):
            sh=smooth((z-1.0)/.3)*(1-smooth((z-1.50)/.08)); ex,ey=1+.30*sh,1-.22*sh; w=1+.05*np.sin(3*a+2.1*t+z*5)*max(0,1-z/1.0)+.16*np.sin(7*a-1.4*t)*max(0,1-z/.05); low=max(.2,1-z*3)
            x,y=rr*kr*ex*np.cos(a)*w,rr*kr*ey*np.sin(a)*w; u=min(1,z/NZ); p=np.array(B(u)); bd=np.stack([p[0]+x,p[1]+y,np.full(NA,p[2])],1)
            if z>1.0: v=smooth((z-1.)/.35); q=p+(Cn@np.stack([x,y,0*x])).T; bd=bd*(1-v)+q*v
            if z>1.52: v=smooth((z-1.52)/.12); q=nkn+(Hn@np.stack([x*hs/kr,y*hs/kr,np.full(NA,(z-NZ)*hs)])).T; bd=bd*(1-v)+q*v
            out.append(bd)
        for i in range(TEN):           # it is not quite in one piece where it touches the floor
            b=2*pi*i/TEN+.4*sin(i*7.); l=(.20+.14*abs(sin(i*2.3)))*(.75+.25*sin(t*1.3+i))*min(1,.3+r*2); P=[]; 
            for u in np.linspace(0,1,8): q=.24+l*u; c=b+.55*u*sin(t*1.1+i*1.9); P.append((q*kr*cos(c),q*kr*sin(c),.010+.012*(1-u)))
            out.append(tubev(P,np.array([.055,.052,.045,.037,.028,.020,.011,.001])*kr,8))
        o=np.concatenate(out)@Zn.T+np.array(O); L=[o]
        for i in(0,1): L+=s.armv(t,i,r,O,Z,cu,Ch)
        return np.concatenate(L)
    def armv(s,t,i,r,O,Z,cu,Ch):
        sx=1 if i==0 else -1; k=min(1,r*1.2)**1.; w,d,p,cl,pt=s.hand(t,i); sh=O+Z@(cu+Ch@V((sx*.200*k,.0,-.03*k))); w=sh.lerp(w,k); el=(sh+w)/2+Z@V((sx*.17,.10,-.16))*k*max(.25,1-(w-sh).length*.55); A=bez(sh,el,w,ARM); o=[tubev(A,np.linspace(.058,.027,ARM)*k,12)]
        q=d.cross(p).normalized(); p=q.cross(d).normalized(); c=.5*k*1.0; F=lambda u,v,h:w+(d*u+q*v+p*h)*k
        o.append(tubev([F(-.01,0,0),F(.03,0,0),F(.065,0,0),F(.095,0,0),F(.108,0,0)],np.array([.026,.036,.041,.034,.018])*k,12))
        for j,(v,l) in enumerate(((.030,.125),(.010,.135),(-.010,.125),(-.028,.10))):        # j=0 is the finger
            g=cl; 
            if pt: g=-.05 if j==0 else .92; l=.27 if j==0 else l
            P=[];x,h,an=.085,0.,0.
            for m in range(FN): P.append(F(x,v*(1+.35*(m/FN)*(1-g)),h)); an=2.9*g*min(1,(m+1)/5.); x+=l/(FN-1)*cos(an); h+=l/(FN-1)*sin(an)
            o.append(tubev(P,np.linspace(.0145,.0058,FN)*k*(1.15 if pt and j==0 else 1),8))
        P=[F(.02+.075*u*(1 if not pt else .9),.034+.050*sin(u*1.4)*(1 if not pt else .3),.018*u*(1+2*cl)) for u in np.linspace(0,1,FN)]; o.append(tubev(P,np.linspace(.017,.007,FN)*k,8)); return o
    def faces(s):
        m=len(ZS); F=tubef(m,NA,0); b=m*NA
        for i in range(TEN): F+=tubef(8,8,b); b+=64
        for i in(0,1):
            F+=tubef(ARM,12,b); b+=ARM*12; F+=tubef(5,12,b); b+=60
            for j in range(5): F+=tubef(FN,8,b); b+=FN*8
        return F
    def upd(s,t):
        import lips
        def put(o,P): o.data.vertices.foreach_set('co',np.asarray(P,np.float32).ravel()); o.data.update()
        put(s.body,s.verts(t)); H,C=s.world(t); on=s.g('rise',t)>.02; s.body.hide_render=not on
        for o in list(s.H.children)+list(s.C.children)+[c for e in s.W for c in e.children]+[s.mo]+([] if s.sun else s.eye+s.pup): o.hide_render=not on
        if not on: return
        for e,M in((s.H,H),(s.C,C)): l,q,k=M.decompose(); e.location=l; e.rotation_quaternion=q; e.scale=k
        kk=min(1,s.g('rise',t)*1.2)
        for i in(0,1):
            w,d,p,_,_=s.hand(t,i); O,Z,r,B,nk,Hd,cu,Ch=s.frame(t); sx=1 if i==0 else -1; sh=O+Z@(cu+Ch@V((sx*.200*kk,0,-.03*kk))); w=sh.lerp(w,kk); el=(sh+w)/2+Z@V((sx*.17,.10,-.16))*kk*max(.25,1-(w-sh).length*.55); a=(w-el).normalized(); s.W[i].location=w-a*.012; s.W[i].rotation_quaternion=a.to_track_quat('Z','Y'); s.W[i].scale=(kk,)*3
        surf=lambda x,z:-(.158*math.sqrt(max(.05,1-(x/.175)**2-((z-1.90)/.22)**2)))-.012
        E=s.g('eyes',t); lid,low,br=s.g('lid',t),s.g('low',t),s.g('brow',t); gx,gz=s.g('gaze',t); wd=s.g('wide',t); bl=1 if (t*0.37+.31)%1<.045 else 0; lid=max(lid,bl*.93)
        for i,sd in enumerate((-1,1)):
            X=[];cx,cz=sd*.068,1.905; rx,rz=.047*(1+.25*wd)*E,.044*(1+.45*wd)*E
            for a in np.linspace(0,2*pi,28,endpoint=False): x=rx*cos(a); z=rz*sin(a); hi=rz*(1-2*lid)+x*sd*br*.55; z=max(min(z,hi),-rz*(1-2*low)); X.append((cx+x,z))
            mz=sum(q[1] for q in X)/28; P=[(cx,surf(cx,cz+mz),cz+mz)]+[(x,surf(x,cz+z),cz+z) for x,z in X]; put(s.eye[i],[H@V(q) for q in P])
            pr=.0135*(1-.45*wd); px=cx+gx*.026; pz=cz-.004+gz*.020; P=[]
            for a in np.linspace(0,2*pi,20,endpoint=False): x=px+pr*cos(a); z=pz-cz+pr*sin(a); hi=rz*(1-2*lid)+(x-cx)*sd*br*.55; z=max(min(z,hi),-rz*(1-2*low)); P.append((x,z))
            mz=sum(q[1] for q in P)/20; put(s.pup[i],[H@V((x,surf(x,cz+z)-.004,cz+z)) for x,z in [(px,mz)]+P])
        v,loud=lips.mouth(s.R.vo,t,s.letter); v={k:x*s.lips for k,x in v.items()}; op_=.003+.030*max(v['aa'],.45*loud*(1-v['mm']))+.016*v['ee']+.020*v['oo']; op_*=1-.92*max(v['mm'],.6*v['ff']); w=.046+.010*v['ee']-.020*v['oo']-.004*v['aa']; op_=max(.0032,op_); fr=s.g('frown',t); P=[]
        for a in np.linspace(0,2*pi,36,endpoint=False): x=w*cos(a); z=op_*sin(a)*(1 if sin(a)<0 else .55)-fr*.016*(x/w)**2; P.append((x,1.795+z))
        put(s.mo,[H@V((x,surf(x,z)-.004,z)) for x,z in [(0,1.795)]+P])
# ---- the way there and back
def hole(R,at,open_,r=.52,z=.006,sun=False):
    """open_: 0..1 over the time"""
    n=64; e=empty('hole',(at[0],at[1],z)); m=dark('Hole',0.,sun); o=mesh('hd',[(0,0,0)]+[(cos(2*pi*i/n),sin(2*pi*i/n),0) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],m,False,e); g=mat('HoleRim',(.35,.12,1.),.5,emit=5 if not sun else 0); 
    if sun: g=mat('HoleRimS',(1.,.45,.10),.5,emit=6)
    q=mesh('hr',[(c*cos(2*pi*i/n),c*sin(2*pi*i/n),h) for c,h in((.965,.001),(1.03,.004)) for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],g,False,e); l=bpy.data.lights.new('hl','POINT'); l.color=(.45,.25,1.) if not sun else (1.,.55,.2); l.shadow_soft_size=.3; lo=link(bpy.data.objects.new('hl',l)); lo.location=(at[0],at[1],z+.30); lo.visible_camera=False
    for x in(o,q): x.visible_shadow=False
    for f in R.fr:
        t=R.T(f); u=max(0.,ev(open_,t)); s=max(.0001,r*u*(1+.02*sin(t*9))); e.scale=(s,s,1); e.keyframe_insert('scale',frame=f); l.energy=14*u; l.keyframe_insert('energy',frame=f); R.hide(e,u>.01,f)
    return e
opened=lambda t0,t1,d=.16:[[t0-.001,0.],[t0+d,1.],[t1-d,1.],[t1,0.]]
def fall(t0,then=None,depth=2.6):
    """down the hole at t0: a short look at the camera, then gravity. then=(t1, seconds): and up again, like a lift"""
    def f(t):
        u=t-t0; z=0. if u<0 else -min(depth,4.9*u*u*1.5)
        if then and t>=then[0]: z=-depth*(1-smooth((t-then[0])/then[1]))
        return V((0,0,z)),Quaternion()
    return f
def lift(t1,d=1.0,depth=2.6): return lambda t:(V((0,0,-depth*(1-smooth((t-t1)/d)))),Quaternion())
def hollow(R,objs,k,eyes=()):
    """k: 0 as before .. 1 grey, with the dark behind the eyes. objs: everything that belongs to the person"""
    M=set(); st=dark('Stare',0.,stars=1.6); E=set()
    for o in objs:
        if getattr(o,'data',None) is None or not hasattr(o.data,'materials'): continue
        for m in o.data.materials:
            if m: (E if any(q in (o.name+m.name).lower() for q in eyes) else M).add(m)
    M-=E; vals=[]
    for m in M|E:
        if not m.use_nodes: continue
        t=m.node_tree; N,L=t.nodes,t.links; val=N.new('ShaderNodeValue'); val.label='hollow'; vals.append((m,val))
        if m in E:
            out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket; em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.002,.001,.006,1); mx=N.new('ShaderNodeMixShader'); L.new(val.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); continue
        for p in [n for n in N if n.type in('BSDF_PRINCIPLED','BSDF_HAIR_PRINCIPLED','BSDF_DIFFUSE')]:
            i=p.inputs[0]; bw=N.new('ShaderNodeRGBToBW'); g=N.new('ShaderNodeMath'); g.operation='MULTIPLY_ADD'; g.inputs[1].default_value=.62; g.inputs[2].default_value=.022; c=N.new('ShaderNodeCombineColor'); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(val.outputs[0],x.inputs[0])
            if i.links: s=i.links[0].from_socket; L.new(s,bw.inputs[0]); L.new(s,x.inputs[6])
            else: bw.inputs[0].default_value=i.default_value; x.inputs[6].default_value=i.default_value
            L.new(bw.outputs[0],g.inputs[0]); [L.new(g.outputs[0],c.inputs[j]) for j in range(3)]; c.mode='RGB'; L.new(c.outputs[0],x.inputs[7]); L.new(x.outputs[2],i)
    for m,v in vals:
        for f in R.fr: v.outputs[0].default_value=ev(k,R.T(f)); v.outputs[0].keyframe_insert('default_value',frame=f)
