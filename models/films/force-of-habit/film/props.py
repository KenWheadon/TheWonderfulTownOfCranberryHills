from jester import *
from skimage.measure import marching_cubes
from human import Human
# ------------------------------------------------------------ rigid props: each is a list of objects moved by one matrix
class Prop:
    def __init__(s,objs):s.o=objs;s.on=True;s.base=[o.matrix_world.copy() if o.matrix_world!=Matrix.Identity(4) else Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4()@Matrix.Diagonal((*o.scale,1)) for o in objs]
    def show(s,on=True):
        for o in s.o:o.hide_render=not on
    def at(s,M):
        s.show(True)
        for o,b in zip(s.o,s.base):o.matrix_world=M@b
def MM(p,W=None,sc=1.):M=Matrix.Translation([float(q) for q in p]);return M@(Matrix([[float(x) for x in r] for r in W]).to_4x4() if W is not None else Matrix.Identity(4))@Matrix.Scale(sc,4)
def jball(i):
    m1=P('jbr',RED.tolist(),rough=.42,coat=.25);m2=P('jbg',(.86,.80,.66),rough=.5,coat=.2);o=ball('jb%d'%i,m1,.058,k=32);o.data.materials.append(m2)
    for f in o.data.polygons:
        c=f.center;f.material_index=int((math.atan2(c.y,c.x)/(2*math.pi)*6)%2>=1)
    return Prop([o])
def pie():
    cr=noisy('crust',(.42,.19,.055),(.66,.36,.12),14,.55,bump=.5);fil=P('fil',(.40,.17,.035),rough=.15,coat=.8);tin=P('tin',(.42,.40,.38),rough=.35,metal=1);L=[]
    L.append(lathe('tin',[(.001,0),(.092,0),(.122,.042),(.130,.044)],tin,k=40));L.append(lathe('fill',[(.122,.040),(.10,.050),(.05,.056),(.001,.058)],fil,k=32))
    a=np.arange(96)*2*math.pi/96;C=np.c_[.122*np.cos(a),.122*np.sin(a),.048+.004*np.sin(a*24)];rg=np.arange(10)*2*math.pi/10;rd=np.c_[np.cos(a),np.sin(a),0*a];V=(C[:,None]+rd[:,None]*(.014*np.cos(rg))[None,:,None]*(1+.25*np.sin(a*24))[:,None,None]+A([0,0,1])*(.012*np.sin(rg))[None,:,None]).reshape(-1,3);L.append(mesh('rim',V,tube_faces(96,10,cap=False)+[(950+j,950+(j+1)%10,(j+1)%10,j) for j in range(10)],cr,True))
    for d in(0,1):
        for k in range(-2,3):
            c=k*.045;h=math.sqrt(.118**2-c*c);u=np.linspace(-h,h,30);z=.062+.012*(1-(u*u+c*c)/.0144)+.004*np.sin((u/.045+k+d)*math.pi);T_=np.c_[u,0*u+c,z] if d else np.c_[0*u+c,u,z];L.append(mesh('lat',tube(T_,.0155+0*u,8,up=(0,0,1),R2=.005+0*u),tube_faces(30,8),cr,True))
    return Prop(L)
def hat():
    f=noisy('felt',(.05,.10,.055),(.07,.14,.075),30,.9,bump=.3);b=P('hb',(.35,.20,.05),rough=.5);o=lathe('hat',[(.001,.150),(.05,.150),(.085,.140),(.098,.10),(.105,.03),(.108,.0),(.135,-.008),(.185,.006),(.187,.012),(.135,-.001)],f,k=40);o2=lathe('hatb',[(.1065,.008),(.110,.010),(.109,.036),(.1055,.038)],b,k=40);u=np.linspace(0,1,14)
    q=mesh('plume',tube(np.c_[.108+.05*u,.02+.16*u,.03+.16*u-.10*u*u],.022*np.sin(u*math.pi)**.6+.002,8,up=(1,0,0),R2=.004+0*u),tube_faces(14,8),P('pl',(.62,.10,.03),rough=.8),True);return Prop([o,o2,q])
def crown():
    g=P('crg',(.95,.60,.16),rough=.18,metal=1);n=60;a=np.arange(n)*2*math.pi/n;pk=(np.abs((a/(2*math.pi)*6)%1-.5)*2)**1.4;V=[];
    for h,r in((0,.092),(.045,.096),(1,.104)):
        z=np.full(n,h) if h<1 else .055+.065*pk
        V.append(np.c_[r*np.cos(a),r*np.sin(a),z])
    V=np.concatenate(V);o=mesh('crown',V,tube_faces(3,n,cap=False),g,True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.006;L=[o]
    for i in range(6):t=(i+0.)/6*2*math.pi;L.append(ball('cj',P('cj%d'%(i%2),((.55,.01,.03),(.02,.10,.42))[i%2],rough=.08,coat=1),.012,(.100*math.cos(t+.52),.100*math.sin(t+.52),.028),14));L.append(ball('ct',g,.011,(.105*math.cos(t),.105*math.sin(t),.124),12))
    L.append(lathe('erm',[(.090,-.012),(.106,-.010),(.110,.004),(.104,.014),(.092,.012)],P('ermc',(.82,.78,.72),rough=.95),k=40));return Prop(L)
def sceptre():
    g=bpy.data.materials['crg'];L=[lathe('sc',[(.001,-.24),(.018,-.23),(.012,-.20),(.010,.12),(.020,.14),(.012,.16),(.030,.18),(.001,.20)],g,k=16),ball('sg',P('sgm',(.55,.01,.03),rough=.06,coat=1),.036,(0,0,.215),20)];return Prop(L)
def chicken():
    r=np.random.default_rng(2);w=colmat('chk',bump=.2);rd=P('comb',(.60,.02,.015),rough=.5);yl=P('beak',(.75,.38,.05),rough=.4);bk=P('cey',(.004,.004,.004),rough=.05,coat=1);L=[]
    C_=curve([(0,.17,.10),(0,.10,.06),(0,0,.0),(0,-.09,.03),(0,-.13,.12),(0,-.145,.19),(0,-.15,.225)],30);u=np.linspace(0,1,30);B=tube(C_,interp(u,[0,.1,.35,.6,.78,.9,1],[.01,.07,.115,.098,.052,.040,.004]),24,up=(0,0,1));
    def col(o,c):a=o.data.attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[np.tile(c,(len(o.data.vertices),1))*(1+.12*r.normal(0,1,(len(o.data.vertices),1))),np.ones(len(o.data.vertices))].astype(np.float32).ravel());return o
    wh=[.62,.36,.17];L.append(col(mesh('cb',B,tube_faces(30,24),w,True),wh))
    N=420;lk=Locks('cf',N,w,R=3);i=r.integers(2*24,27*24,N);bp=B[i];ce=C_[i//24];d=bp-ce;d/=np.linalg.norm(d,axis=1)[:,None];lk.p.set(lk.verts(bp-d*.01,d*.35+A([0,1,.1])+.1*r.normal(0,1,(N,3)),r.uniform(.05,.09,N),np.full(N,.016),np.tile([0,0,-.2],(N,1))),lk.cols(np.tile(wh,(N,1))*(1+.22*r.normal(0,1,(N,1)))));L.append(lk.p.o)
    tl=Locks('ct',16,w,R=4);a=np.linspace(-.6,.6,16);tl.p.set(tl.verts(np.tile([0,.14,.09],(16,1)),np.c_[np.sin(a)*.5,.5+0*a,.8+.1*np.cos(a*5)],np.full(16,.17),np.full(16,.022),np.tile([0,.3,-.3],(16,1))),tl.cols(np.tile([.10,.05,.03],(16,1))));L.append(tl.p.o)
    for k in range(4):L.append(ball('cm',rd,.018,(0,-.165+.022*k,.245-.004*(k-1)**2),12))
    L.append(ball('wat',rd,.014,(0,-.185,.165),12));q=np.linspace(0,1,6);L.append(mesh('bk',tube(np.c_[0*q,-.175-.05*q,.200-.012*q],.016*(1-q)+.001,8),tube_faces(6,8),yl,True))
    for s in(-1,1):L.append(ball('ce',bk,.0085,(s*.033,-.172,.212),12));L.append(mesh('cl',tube([(s*.04,0,-.09),(s*.045,.01,-.15),(s*.045,-.0,-.20)],[.012,.009,.007],8),tube_faces(3,8),yl,True))
    for s in(-1,1):
        for k in(-1,0,1):L.append(mesh('ct',tube([(s*.045,0,-.20),(s*.045+.03*k,-.05,-.205)],[.006,.003],6),tube_faces(2,6),yl,True))
    return Prop(L)
# ------------------------------------------------------------ fish
class Fish:
    F0=tube_faces(22,16);
    def __init__(s,i,pal):
        s.L=.44*(1+.25*((i*7)%5-2)/2);n=22;u=np.linspace(0,1,n);y=-.5+u*.86;h=interp(u,[0,.05,.22,.45,.75,.92,1],[.008,.050,.105,.118,.062,.026,.022]);w=interp(u,[0,.05,.22,.45,.75,.92,1],[.006,.034,.060,.060,.030,.012,.008]);B=tube(np.c_[0*u,y,0*u],w,16,up=(0,0,1),R2=h);F=list(s.F0);V=[B];b=len(B)
        th=np.tile(np.arange(16)*2*math.pi/16,n);up_=np.sin(th);yy=np.repeat(y,16);k=ss(.1,.6,up_)[:,None];bl=ss(-.3,-.8,up_)[:,None] if False else (1-ss(-.85,-.35,up_))[:,None];bk,sd,be=[A(c) for c in pal];c=(sd*(1-k)+bk*k)*(1-bl)+be*bl;st=(np.sin(yy*60+np.sin(up_*4)*1.5)>.35)&(up_>.1);c=np.where(st[:,None],c*.45,c);g=np.exp(-((yy+.27+.03*up_**2)/.012)**2)[:,None];c=c*(1-.55*g);C=[c]
        def fin(P_,cc,ctr):
            nonlocal b
            m=len(P_);V.append(A(P_,float));F.append(tuple(range(b,b+m)));C.append(np.tile(cc,(m,1)));b+=m
        fc=bk*.8+.05
        fin([(0,.34,0),(0,.40,.05),(0,.54,.15),(0,.50,.05),(0,.47,0),(0,.50,-.05),(0,.54,-.15),(0,.40,-.05)],fc,0);fin([(0,-.12,.10),(0,-.04,.19),(0,.06,.17),(0,.16,.11),(0,.20,.06)],fc,0);fin([(0,.05,-.10),(0,.12,-.16),(0,.20,-.055)],fc,0)
        for q in(-1,1):fin([(q*.052,-.20,-.03),(q*.10,-.09,-.055),(q*.095,-.07,-.10),(q*.05,-.17,-.05)],fc,0)
        s.V=np.concatenate(V)*s.L;s.m=colmat('fish%d'%i,.22,bump=0);bs=s.m.node_tree.nodes['Principled BSDF'];bs.inputs['Metallic'].default_value=.35;bs.inputs['Coat Weight'].default_value=.6;bs.inputs['Specular IOR Level'].default_value=.6;s.o=mesh('fish',s.V,F,s.m,True);a=s.o.data.attributes.new('Col','FLOAT_COLOR','POINT');C=np.clip(np.concatenate(C),0,1);a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
        s.E=np.concatenate([SPH*.021*s.L+A([q*.042,-.395,.022])*s.L for q in(-1,1)]);s.Q=np.concatenate([SPH*.0125*s.L+A([q*.053,-.398,.022])*s.L for q in(-1,1)]);f2=tube_faces(14,20)+tube_faces(14,20,b=280);s.e=mesh('fe',s.E,f2,P('fey',(.80,.76,.66),rough=.08,coat=1),True);s.q=mesh('fq',s.Q,f2,P('fpu',(.004,.004,.004),rough=.05,coat=1),True);s.objs=[s.o,s.e,s.q]
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on
    def pose(s,p,W=np.eye(3),bend=0.,sc=1.):
        """bend: radians nose to tail, sideways"""
        s.show(True)
        for o,V in((s.o,s.V),(s.e,s.E),(s.q,s.Q)):
            y=V[:,1];a=bend*y/s.L*1.4;Vb=np.c_[V[:,0]*np.cos(a)+bend*.7*y*y/s.L,y,V[:,2]] if abs(bend)>1e-4 else V;o.data.vertices.foreach_set('co',(Vb*sc@W.T+A(p,float)).astype(np.float32).ravel());o.data.update()
PAL=[((.03,.12,.17),(.42,.50,.52),(.80,.80,.76)),((.60,.12,.02),(.85,.30,.04),(.90,.66,.40)),((.05,.14,.08),(.40,.46,.34),(.82,.80,.70)),((.50,.06,.07),(.75,.26,.24),(.88,.74,.66))]
# ------------------------------------------------------------ whipped cream
CRMAT=P('cream',(.80,.755,.67),rough=.42);_b=CRMAT.node_tree.nodes['Principled BSDF'];_b.inputs['Subsurface Weight'].default_value=.0;_b.inputs['Coat Weight'].default_value=.12;_b.inputs['Sheen Weight'].default_value=.15
class Cream:
    def __init__(s,n='cream'):s.o=mesh(n,[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],CRMAT);s.o.hide_render=True;s.n=n;s.key=None
    def show(s,on=True):s.o.hide_render=not on
    def set(s,C,r,h=.026,key=None,floor=None):
        """metaball surface of centres C, radii r. floor: clip below this z"""
        s.show(True)
        if key is not None and key==s.key:return
        s.key=key;C=np.asarray(C,float);r=np.asarray(r,float);R=r*1.75;lo=(C-R[:,None]).min(0)-2*h;hi=(C+R[:,None]).max(0)+2*h
        if floor is not None:lo[2]=max(lo[2],floor-2*h)
        n=np.ceil((hi-lo)/h).astype(int)+1
        if n.prod()>9e6:h=h*(n.prod()/9e6)**(1/3);n=np.ceil((hi-lo)/h).astype(int)+1
        G=np.zeros(n,np.float32)
        for c,q in zip(C,R):
            a=np.maximum(0,np.floor((c-q-lo)/h).astype(int));b=np.minimum(n,np.ceil((c+q-lo)/h).astype(int)+1)
            if (b<=a).any():continue
            x,y,z=[(lo[k]+h*np.arange(a[k],b[k])-c[k])**2 for k in range(3)];d=(x[:,None,None]+y[None,:,None]+z[None,None,:])/(q*q);G[a[0]:b[0],a[1]:b[1],a[2]:b[2]]+=np.where(d<1,(1-d)**2,0).astype(np.float32)
        G[0]=G[-1]=0;G[:,0]=G[:,-1]=0;G[:,:,0]=G[:,:,-1]=0;V,F,_,_=marching_cubes(G,.44,spacing=(h,)*3);V=V+lo
        V=V+(.012*np.sin(V[:,2:]*52+3*np.arctan2(V[:,1:2]-C[0,1],V[:,:1]-C[0,0]))*ss(0,.12,V[:,2:]-(floor or 0)))*A([1,1,0])*nrm3(V-C[0])
        me=bpy.data.meshes.new(s.n);me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(len(F)*3);me.loops.foreach_set('vertex_index',F[:,::-1].astype(np.int32).ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F),3,np.int32));me.update();me.shade_smooth();me.materials.append(CRMAT);old=s.o.data;s.o.data=me;bpy.data.meshes.remove(old)
def nrm3(v):return v/(np.linalg.norm(v,axis=1)[:,None]+1e-9)
def dollop(n,seed=0,k=14):
    """a splat of cream to sit on hats, shoulders and heads; radius about 1"""
    r=np.random.default_rng(seed);C=[(0,0,.15)]+[(r.normal(0,.40),r.normal(0,.40),r.uniform(-.05,.2)) for _ in range(k)]+[(0,0,.5),(.03,.02,.78),(.07,.03,.95)];R_=[.55]+list(r.uniform(.18,.38,k))+[.36,.22,.12];c=Cream(n);c.set(C,R_,h=.07);return Prop([c.o])
G_=9.81
class Blast:
    """cream and fish bursting from a point on the ground. t since the hit"""
    def __init__(s,fish,seed=0,ng=130,wall=None,scale=1.,name='bl'):
        s.f=fish;s.c=Cream(name);s.r=r=np.random.default_rng(seed);s.wall=wall;s.k=scale;a=r.uniform(0,2*math.pi,ng);e=r.uniform(.35,1.45,ng);v=r.uniform(1.6,5.4,ng)*math.sqrt(scale);s.v=np.c_[v*np.cos(e)*np.cos(a),v*np.cos(e)*np.sin(a),v*np.sin(e)];s.q=r.uniform(.030,.085,ng)*scale
        m=34;a=r.uniform(0,2*math.pi,m);d=np.sqrt(r.random(m));s.mp=np.c_[d*np.cos(a)*.50,d*np.sin(a)*.50,(1-d**1.6)*.40*r.uniform(.5,1.1,m)+.04]*scale;s.mr=(r.uniform(.10,.17,m)*(1.1-.35*d))*scale
        pk=[(0,0,.50,.11),(.015,.0,.60,.075),(.035,.01,.68,.045)];s.mp=np.r_[s.mp,A([p[:3] for p in pk])*scale];s.mr=np.r_[s.mr,A([p[3] for p in pk])*scale]
        s.mp=np.r_[s.mp,A([(0,0,.12),(.2,0,.1),(-.2,.05,.1),(0,.22,.1),(.05,-.22,.1),(0,0,.32)])*scale];s.mr=np.r_[s.mr,A([.2,.17,.17,.17,.17,.16])*scale];n=len(fish);a=np.linspace(0,2*math.pi,n,endpoint=False)+r.normal(0,.25,n);e=r.uniform(.9,1.35,n);v=r.uniform(3.6,6.2,n)*math.sqrt(scale);s.fv=np.c_[v*np.cos(e)*np.cos(a),v*np.cos(e)*np.sin(a),v*np.sin(e)];s.fr=r.uniform(-9,9,(n,3));s.fa=r.uniform(0,6.28,n)
    def go(s,O,t,h=.026,skip=(),settle=True,mound=1.):
        if t<0:s.c.show(False);[f.show(False) for f in s.f];return
        O=A(O,float);u=t;C=O+s.v*u-A([0,0,.5*G_*u*u]);C[:,2]+=.15;tl=(s.v[:,2]+np.sqrt(s.v[:,2]**2+2*G_*.15))/G_;R_=s.q*(.5+.5*ss(0,.12,u));land=u>tl;C[land]=(O+s.v*np.minimum(tl,u)[:,None])[land];C[land,2]=O[2]+R_[land]*.25;R_[land]*=1.25
        if s.wall is not None:
            tw=np.where(s.v[:,1]>.01,(s.wall-O[1])/np.maximum(s.v[:,1],.01),9e9);hit=(u>tw)&(tw<tl);C[hit]=(O+s.v*tw[:,None]-np.c_[0*tw,0*tw,.5*G_*tw**2])[hit];C[hit,1]=s.wall;C[hit,2]+=.15-.05*np.minimum(1.5,(u-tw)[hit])*(s.q[hit]/.06);R_[hit]*=1.25
        g=float(1-math.exp(-u/.045)*math.cos(u*16)) if u<1 else 1.;g=g*(1+.05*math.sin(u*13)*math.exp(-u*3.5));sq=1-.25*math.exp(-u*3)*math.sin(u*14);Mc=O+s.mp*[g/max(.7,sq)**.5,g/max(.7,sq)**.5,g*sq]*mound;fl=~land;vv=s.v-np.c_[0*s.v[:,:2],np.full(len(s.v),G_*u)];T1=(C-vv*.016)[fl];T2=(C-vv*.030)[fl];s.c.set(np.r_[Mc,C,T1,T2],np.r_[s.mr*(.4+.6*g)*mound,R_,R_[fl]*.72,R_[fl]*.45],h=h,floor=O[2]-.02)
        for i,f in enumerate(s.f):
            if i in skip:f.show(False);continue
            v=s.fv[i];z0=.25;tl=(v[2]+math.sqrt(v[2]**2+2*G_*(z0-.03)))/G_;w=min(u,tl);p=O+v*w+A([0,0,z0-.5*G_*w*w])
            if s.wall is not None and p[1]>s.wall-.15:p[1]=s.wall-.15-.35*(p[1]-s.wall+.15)
            W=rot('z',math.degrees(s.fa[i]+s.fr[i,2]*w))@rot('x',math.degrees(s.fr[i,0]*w))@rot('y',math.degrees(s.fr[i,1]*w));b=.5*math.sin(u*30+i)
            if u>tl:
                k=ss(0,.12,u-tl);lay=rot('z',math.degrees(s.fa[i]+s.fr[i,2]*tl))@rot('y',88 if i%2 else -88);W=lay if k>.99 else lay;q=u-tl;hp=abs(math.sin(q*9+i))*math.exp(-q*1.1)*.10;p[2]=O[2]+.035+hp;b=.55*math.sin(q*24+i)*math.exp(-q*.7)
                rad=np.hypot(p[0]-O[0],p[1]-O[1])
                if rad<.55*s.k:p[2]+=.42*s.k*(1-(rad/(.55*s.k))**1.6)
            f.pose(p,W,b)
def fishset(n):return [Fish(i,PAL[i%4]) for i in range(n)]
