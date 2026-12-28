"""Llamas in sequin tracksuits (and a giraffe). Faces -Y at yaw 0, back about .98*s high."""
from sets import *
def colmat(n,rough=.6):
    m=P(n,(1,1,1),rough=rough);nt=m.node_tree;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';nt.links.new(a.outputs['Color'],nt.nodes['Principled BSDF'].inputs['Base Color']);m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.06;return m
def tuv(n,k):return sum([[(j/k,i/(n-1)),((j+1)/k,i/(n-1)),((j+1)/k,(i+1)/(n-1)),(j/k,(i+1)/(n-1))] for i in range(n-1) for j in range(k)],[])
class Part:
    def __init__(s,n,F,m,uv=None,flat=False):s.n,s.F,s.m,s.uv,s.flat,s.o=n,F,m,uv,flat,None
    def set(s,V,col=None):
        if s.o is None:
            s.o=mesh(s.n,V,s.F,s.m,not s.flat,s.uv)
            if col is not None:a=s.o.data.attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[col,np.ones(len(V))].astype(np.float32).ravel())
        else:s.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel());s.o.data.update()
from scipy.interpolate import PchipInterpolator as PI_
def curve(P,n):
    P=A(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,d[-1],n);return PI_(d,P)(q)
def interp(q,x,y):return PI_(x,y)(q)
# ---------------------------------------------------------------- sequins: a tile of overlapping discs, each tilted its own way
def seq_tile(n=1024,k=18,seed=2):
    r=np.random.default_rng(seed);y,x=np.mgrid[0:n,0:n].astype(np.float32)/n*k;best=np.full((n,n),-1.);ID=np.zeros((n,n),int);DX_=np.zeros((n,n));DY_=np.zeros((n,n))
    rows=k*2//2*1
    for j in range(-1,rows+2):
        for off in(0,1):
            jj=j+.5*off;cx=np.floor(x-.5*off+.5)+.5*off;dx=x-cx;dy=y-jj;in_=(dx*dx+dy*dy<.60**2)
            pr=1000-jj;m=in_&(pr>best)            # lower rows overlap the upper ones
            best[m]=pr;ID[m]=(((np.round(cx*2).astype(int)%(2*k))*977+int(round(jj*2))%(2*k)*131)[m])%4096;DX_[m]=dx[m];DY_[m]=dy[m]
    t=r.normal(0,.20,(4096,2));N_=np.stack([t[ID][...,0]+DX_*.35,t[ID][...,1]+DY_*.35,np.ones((n,n))],-1);N_/=np.linalg.norm(N_,axis=-1,keepdims=True)
    rr=np.sqrt(DX_**2+DY_**2);b=r.uniform(.45,1.0,4096);b[r.random(4096)<.09]=1.7;c=b[ID]*(1-.65*ss(.44,.60,rr));c*=1-.8*(rr<.07);w=(r.random(4096)<.05)[ID]
    return c.astype(np.float32),(N_*.5+.5).astype(np.float32),w
_sq=None
def seqmat(n,suit,stripe,stimg):
    """stimg: boolean array along u, True where a stripe runs"""
    global _sq
    if _sq is None:
        c,N_,w=seq_tile();a=np.repeat(np.clip(c,0,1)[...,None],3,2);_sq=(img_from('sq_c',np.clip(c[...,None]*.58,0,1).repeat(3,2)),img_from('sq_n',N_));_sq[1].colorspace_settings.name='Non-Color';_sq[0].colorspace_settings.name='Non-Color'
    m=P(n,(1,1,1),rough=.24,metal=.72);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF']
    def tex(im,uv):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=im;u=nt.nodes.new('ShaderNodeUVMap');u.uv_map=uv;L(u.outputs[0],t.inputs[0]);return t
    a=np.where(stimg[None,:,None],A(stripe,np.float32),A(suit,np.float32)).astype(np.float32).repeat(4,0);si=img_from(n+'st',a);si.colorspace_settings.name='Non-Color'
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.clamp_result=False;x.inputs[0].default_value=1;L(tex(_sq[0],'seq').outputs[0],x.inputs[6]);L(tex(si,'st').outputs[0],x.inputs[7])
    g=nt.nodes.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='MULTIPLY';g.inputs[0].default_value=1;g.inputs[7].default_value=(1.7,1.7,1.7,1);g.clamp_result=False;L(x.outputs[2],g.inputs[6]);L(g.outputs[2],b.inputs['Base Color'])
    q=nt.nodes.new('ShaderNodeNormalMap');q.uv_map='seq';q.inputs['Strength'].default_value=1.;L(tex(_sq[1],'seq').outputs[0],q.inputs['Color']);L(q.outputs[0],b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value=.3;b.inputs['Coat Roughness'].default_value=.1;return m
def seqpart(n,F,m,NK,wh):
    """several tubes in one mesh. NK: [(rings,k)], wh: [(length m, girth m)]; adds the 'seq' (metric) and 'st' (0..1) uv maps"""
    p=Part(n,F,m)
    def uvs(o):
        U=np.concatenate([np.stack([np.tile(np.arange(k),r)/k,np.repeat(np.arange(r),k)/(r-1)],1) for r,k in NK]);S_=np.concatenate([np.tile([[round(g/.23),l/.23]],(r*k,1)) for (r,k),(l,g) in zip(NK,wh)])
        fi=np.array(F).ravel();U=U[fi].copy();q=U.reshape(-1,4,2);q[(q[...,0].max(1)-q[...,0].min(1))>.5]+=0
        for f in range(4):
            bad=(q[...,0].max(1)-q[f*0:,...,0].min(1))>.5
        lo=q[...,0]<.5;q[...,0]=np.where(bad[:,None]&lo,q[...,0]+1,q[...,0])
        for nm,sc in(('seq',S_[fi]),('st',1.)):o.data.uv_layers.new(name=nm).data.foreach_set('uv',(U*sc).astype(np.float32).ravel())
    p.uvs=uvs;return p
def ribmat(n,c):
    a=np.where((np.arange(256)%8<5)[None,:,None],A(c)*.75,A(c)*.32).astype(np.float32).repeat(4,0);m=P(n,(1,1,1),rough=.75);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=img_from(n+'i',a);nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.3;return m
def woolm(n):m=colmat(n,.95);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Sheen Weight'].default_value=.25;b.inputs['Specular IOR Level'].default_value=.2;return m
def furm(n):
    m=woolm(n);nt=m.node_tree;co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest';x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=95;x.inputs['Detail'].default_value=2;q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.45;q.inputs['Distance'].default_value=.006;nt.links.new(co.outputs['Vector'],x.inputs['Vector']);nt.links.new(x.outputs[0],q.inputs['Height']);nt.links.new(q.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']);return m
NT,KT,NL,KL_,NK_,KK,NHd,KH=52,48,34,20,40,28,36,32
FE=[(1,0),(-1,0),(1,1),(-1,1)]        # (side, hind?)
def back(y):   # torso profile at y (tail +, chest -): centre z, half width, half height
    q=A([-.52,-.50,-.42,-.25,0,.25,.40,.48,.52]);return interp(y,q,[.90,.90,.895,.88,.87,.885,.88,.87,.87]),interp(y,q,[.01,.085,.165,.215,.225,.215,.185,.11,.01]),interp(y,q,[.01,.10,.185,.225,.225,.215,.185,.11,.01])
def backz(x,y):c,w,h=back(np.asarray(y,float));return c+h*np.sqrt(np.clip(1-(x/np.maximum(w,.02))**2,0,1))
class Llama:
    def __init__(s,name,wool=(.80,.72,.60),face=None,suit=(.75,.03,.25),stripe=(.95,.93,.9),seed=1,iris=(.16,.07,.025),chain=False,giraffe=False,band=None,necks=1.,legs=1.,glasses=False):
        s.n=name;s.g=giraffe;s.nl=necks;s.lg=legs;r=s.r=np.random.default_rng(seed);w=s.w=A(wool,float);face=A(face if face is not None else w*.9,float);s.face=face;wm=woolm(name+'w');fm=furm(name+'f');hoof=P(name+'hf',(.035,.028,.024),rough=.45);s.p={};p=s.p
        if giraffe:
            fm=gm=s.girmat(name)
            p['body']=Part(name+'b',tube_faces(NT,KT,cap=False),gm);p['sl']=Part(name+'l',sum([tube_faces(NL,KL_,b=i*NL*KL_,cap=False) for i in range(4)],[]),gm)
        else:
            u=(np.arange(512)+.5)/512;st=np.zeros(512,bool);sl=np.zeros(512,bool)
            for c in(-.052,0,.052):sl|=np.abs((u-0-c+.5)%1-.5)<.0135;                       # outer side of the leg (u=0 is +side)
            for c in(-.034,0,.034):
                for b_ in(.09,.41):st|=np.abs(u-b_-c)<.008
            mb=seqmat(name+'sb',suit,stripe,st);ml=seqmat(name+'sl',suit,stripe,sl);rb=ribmat(name+'rb',A(suit)*.8+.02)
            p['body']=seqpart(name+'b',tube_faces(NT,KT,cap=False),mb,[(NT,KT)],[(1.15,1.38)])
            p['sl']=seqpart(name+'l',sum([tube_faces(NL,KL_,b=i*NL*KL_,cap=False) for i in range(4)],[]),ml,[(NL,KL_)]*4,[(.78,.46)]*4)
            p['cuff']=Part(name+'c',sum([tube_faces(8,40,b=i*320,cap=False) for i in range(6)],[]),rb,tuv(8,40)*6)
            p['zip']=Part(name+'z',tube_faces(20,6),P(name+'zp',(.75,.72,.65),rough=.25,metal=1))
        p['shin']=Part(name+'s',sum([tube_faces(10,14,b=i*140) for i in range(4)],[]),fm);p['toe']=Part(name+'t',sum([tube_faces(9,12,b=i*108) for i in range(8)],[]),hoof)
        p['neck']=Part(name+'n',tube_faces(NK_,KK,cap=False),fm);p['head']=Part(name+'h',tube_faces(NHd,KH),fm);p['jaw']=Part(name+'j',tube_faces(16,20),fm)
        p['ear']=Part(name+'e',sum([tube_faces(14,14,b=i*196) for i in range(2)],[]),fm);p['mouth']=Part(name+'m',tube_faces(10,14),P(name+'mm',(.20,.035,.035),rough=.4));p['tongue']=Part(name+'tg',tube_faces(8,12),P(name+'tm',(.50,.17,.17),rough=.35))
        p['nos']=Part(name+'o',sum([tube_faces(8,12,b=96*i) for i in range(2)],[]),P(name+'nm',(.02,.012,.012),rough=.5));p['teeth']=Part(name+'tt',sum([tube_faces(5,8,b=40*i) for i in range(4)],[]),P(name+'th',(.80,.74,.58),rough=.25,coat=.4))
        p['eye']=Part(name+'y',sum([tube_faces(12,20,b=240*i) for i in range(2)],[]),P(name+'ew',(.66,.60,.52),rough=.08,coat=1));p['iris']=Part(name+'i',sum([tube_faces(4,20,b=80*i) for i in range(2)],[]),P(name+'ir',iris,rough=.1,coat=1));p['pup']=Part(name+'q',sum([tube_faces(4,20,b=80*i) for i in range(2)],[]),P(name+'pu',(.003,.003,.003),rough=.05,coat=1))
        nl=10;ml_=16;p['lid']=Part(name+'d',sum([[(b+i*ml_+j,b+i*ml_+j+1,b+(i+1)*ml_+j+1,b+(i+1)*ml_+j) for i in range(nl-1) for j in range(ml_-1)] for b in range(0,4*nl*ml_,nl*ml_)],[]),P(name+'ld',tuple(face*(.62 if not giraffe else .5)),rough=.8))
        p['lash']=Part(name+'a',[(3*i,3*i+1,3*i+2) for i in range(2*13)],P(name+'la',(.012,.009,.008),rough=.8),flat=True)
        # wool locks
        if giraffe:nn,nt_,nb=0,26,40
        else:nn,nt_,nb=3000,340,260
        s.nn,s.nt,s.nb=nn,nt_,nb;M_=nn+nt_+nb;s.M_=M_;R5=5
        s.lq=r.uniform(.19,.985,nn);s.la=r.uniform(0,2*math.pi,nn);s.lr=r.normal(0,1,(M_,6));s.ls=r.uniform(.7,1.3,M_);F=[]
        for i in range(M_):
            b=i*(R5*3+1)
            for a_ in range(R5-1):
                for c in range(3):F.append((b+a_*3+c,b+a_*3+(c+1)%3,b+(a_+1)*3+(c+1)%3,b+(a_+1)*3+c))
            for c in range(3):F.append((b+(R5-1)*3+c,b+(R5-1)*3+(c+1)%3,b+R5*3))
        p['lock']=Part(name+'k',F,wm);tone=(1+.16*r.normal(0,1,M_)).clip(.62,1.35)[:,None];g_=np.r_[np.repeat(np.linspace(.62,1.0,R5),3),1.06];lc=(w if not giraffe else A([.16,.07,.03]))
        s.lcol=np.clip((lc[None]*tone)[:,None]*g_[None,:,None],0,1).reshape(-1,3)
        # headgear
        if band is not None:p['band']=Part(name+'hb',tube_faces(48,10,cap=False)+[(47*10+j,47*10+(j+1)%10,(j+1)%10,j) for j in range(10)],P(name+'bm',band,rough=.95));p['band'].m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.6
        s.band=band is not None;s.chain=chain
        if chain:gd=P(name+'gd',(.95,.62,.18),rough=.18,metal=1);p['chain']=Part(name+'ch',sum([tube_faces(12,6,b=72*i,cap=False)+[(72*i+66+j,72*i+66+(j+1)%6,72*i+(j+1)%6,72*i+j) for j in range(6)] for i in range(34)],[]),gd);p['med']=Part(name+'md',tube_faces(6,32),gd)
        if giraffe:p['oss']=Part(name+'os',sum([tube_faces(10,12,b=120*i) for i in range(2)],[]),fm)
        s.sf=r.integers(0,NT*KT,700);s.sfl=r.integers(0,4*NL*KL_,500);s.fn=r.normal(0,.26,(1200,3));s.fph=r.uniform(0,6.28,1200)
        s.first=True;s.pose();s.objs=[q.o for q in p.values()]
    def girmat(s,n):
        m=P(n+'gm',(1,1,1),rough=.8);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest';v=nt.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=7.;L(co.outputs['Vector'],v.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.07;e[1].position=.11;e[0].color=(.80,.62,.38,1);e[1].color=(.30,.13,.045,1);L(v.outputs[0],r.inputs[0])
        a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.78,.58,.35,1);L(a.outputs['Fac'],x.inputs[0]);L(r.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color']);b.inputs['Sheen Weight'].default_value=.1;return m
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on
        s.on=on
    def put(s,k,V,col=None):
        p=s.p[k];new=p.o is None;L_=V;V=V@s.W.T*s.s+s.O
        if new:
            p.set(V,col);a=p.o.data.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',L_.astype(np.float32).ravel())
            if hasattr(p,'uvs'):p.uvs(p.o)
        else:p.set(V)
        s.wv[k]=V
    def pose(s,x=0,y=0,z=0,yaw=0,pitch=0,roll=0,M=None,s_=1.,t=0,feet=None,neck=0,side=0,nz=0,hy=0,hp=0,hr=0,mouth=0,chew=None,lid=.38,brow=0,gaze=(0,0),ear=(0,0),look=None,sag=0,grit=0,sway=0,upright=0,tight=0):
        """feet: 4 offsets (dx,dy,dz) for front l, front r, hind l, hind r. neck + leans forward, side + leans to its left. sag lowers the back between fixed feet.
        look: world point, turns head and eyes. ear=(back deg, droop deg). M=(3x3,origin) overrides x,y,z,yaw. tight 0..1 pulls the neck back and up"""
        s.s=s_;s.wv={}
        if M is None:s.W=rot('z',yaw)@rot('x',pitch)@rot('y',roll);s.O=A([x,y,z],float)
        else:s.W,s.O=M
        lz=.80*(s.lg-1);sg=sag;feet=feet if feet is not None else [(0,0,0)]*4;g=s.g;br=1+.010*math.sin(t*2.1+s.r.bit_generator.state['state']['inc']%7*0)
        # torso
        yy=np.sort(np.r_[np.linspace(.518,-.518,NT-8),[.51,.50,.49,.47,-.47,-.49,-.50,-.51]])[::-1];cz,rw,rh=back(yy);B=tube(np.c_[0*yy,yy,cz+lz-sg-.025*sg*0],rw*br*(.95 if g else 1),KT,R2=rh*br)
        if not g:   # cloth folds gather at the waist and shoulders
            a=np.arctan2(B[:,2]-(.88+lz-sg),B[:,0]);B+=((.006*np.sin(B[:,1]*46+2*np.sin(a*2)+a)*np.exp(-((B[:,1]-.12)/.16)**2)+.005*np.sin(B[:,1]*31+a*3)*np.exp(-((B[:,1]+.32)/.13)**2)))[:,None]*np.c_[np.cos(a),0*a,np.sin(a)]
        col=lambda V,k:np.tile(A(k,float),(len(V),1))
        s.put('body',B,col(B,(1,1,1)))
        # legs
        SL=[];SH=[];TO=[];CF=[]
        for i,(sd,h) in enumerate(FE):
            f=A(feet[i],float);b=A([sd*.115,(.36 if h else -.34),0])+f;H=A([sd*(.125),(.33 if h else -.33),.84+lz-sg]);d=b-A([sd*.115,(.36 if h else -.34),0]);k=lambda y_,z_,w:A([sd*.128+d[0]*(1-w),y_+d[1]*(1-w)*1.0,(z_*s.lg-sg*w)+d[2]*(1-w)*.9])
            if h:Pt=[H,k(.285,.66,.85),k(.335,.50,.62),k(.425,.375,.42),k(.40,.20,.15),b+A([0,0,.055])]
            else:Pt=[H,k(-.345,.62,.8),k(-.355,.45,.55),k(-.345,.40,.48),k(-.335,.20,.15),b+A([0,0,.055])]
            C_=curve(Pt,60);nn=int(60*(.80 if not g else 1.));q=np.linspace(0,1,NL);S_=curve(C_[:nn],NL)
            r0=interp(q,[0,.18,.38,.62,.85,1],[.125,.128,.098,.074,.072,.064] if h else [.118,.112,.085,.076,.072,.062])*(.62 if g else 1);T_=tube(S_,r0,KL_,up=(0,-1,0))
            if not g:
                a=np.tile(np.arange(KL_)*2*math.pi/KL_,NL);V_=np.repeat(q,KL_);ce=np.repeat(S_,KL_,0);T_=ce+(T_-ce)*(1+.055*np.sin(V_*30+1.6*np.sin(a+i)+i)*ss(.25,.6,V_))[:,None];CF.append(tube(curve(C_[nn-5:nn+3],8),A([.063,.066,.067,.067,.067,.066,.062,.05]),40,up=(0,-1,0)))
            if sd<0:T_=T_.reshape(NL,KL_,3)[:,(KL_//2-np.arange(KL_))%KL_].reshape(-1,3) if False else T_
            SL.append(T_);SH.append(tube(curve(C_[max(0,nn-9):] if not g else C_[45:],10),np.linspace(.040,.044,10)*(1 if not g else .85),14,up=(0,-1,0)))
            for e in(-1,1):v=np.linspace(0,1,9);TO.append(tube(np.c_[b[0]+e*.021+0*v,b[1]+.028-.105*v,b[2]+.030-.012*v],A([.006,.022,.026,.027,.026,.024,.020,.013,.003]),12,R2=A([.010,.028,.036,.036,.032,.026,.020,.012,.003])))
        s.put('sl',np.concatenate(SL),col(np.concatenate(SL),(1,1,1)));q=np.concatenate(SH);s.put('shin',q,col(q,s.face*.9 if not g else (0,0,0)));TO=np.concatenate(TO);s.put('toe',TO)
        # neck
        nl=s.nl;hb=A([.30*side,-.60-.24*neck+.10*tight,(1.42+nz-.10*max(neck,0)**1.5)+(nl-1)*.75+lz-sg]);bs=A([0,-.33,.90+lz-sg]);sw=.012*math.sin(t*1.7)
        Pn=bez([bs,A([0,-.56-.05*neck,.99+lz-sg]),A([hb[0]*.9+sw,-.46-.20*neck-.05*(1-tight),hb[2]-.20*nl]),hb],NK_);q=np.linspace(0,1,NK_);rn=interp(q,[0,.15,.35,.7,.9,1],[.150,.140,.108,.083,.080,.074])*(1 if not g else 1.05);N_=tube(Pn,rn,KK,up=(0,-1,.3))
        nc=np.tile(s.w*.55,(len(N_),1)) if not g else col(N_,(1,1,1));s.put('neck',N_,nc)
        # head turned by look
        W=s.W;hc=Pn[-1]+A([0,-.012,.012])
        if look is not None:
            v=W.T@(A(look,float)-s.O)/s_-(hc+A([0,-.06,.05]));ay=math.degrees(math.atan2(v[0],-v[1]));ap=-math.degrees(math.atan2(v[2],math.hypot(v[0],v[1])));ty=np.clip(ay,-72,72);tp=np.clip(ap,-40,38);hy=hy+ty*.72;hp=hp+tp*.70;gaze=(gaze[0]+(ay-ty*.72)*.8,gaze[1]+(ap-tp*.70)*.8)
        H=rot('z',hy)@rot('x',hp)@rot('y',hr);hd=lambda V:V@H.T+hc
        v=np.linspace(0,1,NHd);y_=.100-.362*v;zc=interp(v,[0,.25,.45,.7,1],[.030,.034,.018,-.004,-.018]);wx=interp(v,[0,.03,.12,.28,.42,.58,.75,.88,.96,1],[.004,.030,.066,.084,.080,.058,.049,.050,.036,.004]);wz=interp(v,[0,.03,.12,.28,.42,.58,.75,.88,.96,1],[.004,.030,.064,.080,.074,.052,.041,.038,.028,.004]);Hd=tube(np.c_[0*v,y_,zc],wx,KH,R2=wz)
        fl=-.034;lowv=Hd[:,1]<-.03;Hd[:,2]=np.where(lowv,np.maximum(Hd[:,2],fl+.004*np.abs(Hd[:,0])/.05),Hd[:,2])
        tip=ss(-.195,-.250,Hd[:,1]) if False else ss(.195,.255,-Hd[:,1]);Hd[:,2]-=.016*tip*np.exp(-((np.abs(Hd[:,0])-.022)/.014)**2)*(Hd[:,2]<-.005);Hd[:,1]+=.020*tip*np.exp(-(Hd[:,0]/.007)**2)        # split upper lip
        if grit:Hd[:,2]+=.010*grit*tip*(Hd[:,2]<0)
        fk=ss(.09,.16,-Hd[:,1])[:,None];up_=ss(.0,.05,Hd[:,2])[:,None];hc_=s.face*(1-fk)+np.clip(s.face*(.72 if s.face.mean()>.3 else 2.0),0,1)*fk;nose=(ss(.225,.25,-Hd[:,1])*(np.abs(Hd[:,0])<.034))[:,None];hc_=hc_*(1-.6*nose);s.put('head',hd(Hd),hc_ if not g else col(Hd,(.0,.0,.0)))
        op=mouth;cx=0
        if chew is not None:op=max(op,.16*(.5-.5*math.cos(chew)));cx=.016*math.sin(chew)
        J_=rot('x',31*op);jh=A([0,-.015,-.040]);v=np.linspace(0,1,16);jw=tube(np.c_[cx*v,-.222*v,-.012-.004*v+.006*v**4],interp(v,[0,.1,.5,.8,.94,1],[.006,.046,.043,.038,.028,.004]),20,R2=interp(v,[0,.1,.5,.8,.94,1],[.006,.036,.026,.022,.018,.004]));jw[:,2]=np.minimum(jw[:,2],.004);jd=lambda V:hd(V@J_.T+jh)
        s.put('jaw',jd(jw),col(jw,np.clip(s.face*(.75 if s.face.mean()>.3 else 1.7),0,1)) if not g else col(jw,(0,0,0)))
        v=np.linspace(0,1,10);mo=tube(np.c_[0*v,-.05-.165*v,-.030-0*v],A([.01,.036,.038,.036,.035,.034,.033,.030,.022,.004]),14,R2=A([.002]+[.009]*8+[.002]));s.put('mouth',hd(mo));v=np.linspace(0,1,8);tg=tube(np.c_[cx*v,-.03-.165*v,.004+.008*np.sin(v*3)*op],A([.01,.024,.026,.026,.024,.020,.013,.003]),12,R2=A([.003]+[.007]*6+[.002]));s.put('tongue',jd(tg))
        tt=[]
        for i,xx in enumerate((-.021,-.007,.007,.021)):v=np.linspace(0,1,5);tt.append(tube(np.c_[xx+cx+0*v,-.203+.5*xx*xx/.02-.010*v,-.002+.021*v],A([.0055,.0068,.007,.0065,.003]),8,up=(0,-1,0),R2=A([.004,.004,.004,.003,.0015])))
        s.put('teeth',jd(np.concatenate(tt)))
        no=[]
        for e in(1,-1):v=np.linspace(-1,1,8);r_=np.sqrt(np.clip(1-v*v,.02,1));c=A([e*.020,-.243,.004]);ax=nrm(A([e*.8,.35,.55]));no.append(tube(c+ax*(v*.013)[:,None],r_*.0065,12,R2=r_*.0065))
        s.put('nos',hd(np.concatenate(no)))
        # ears: banana shaped
        E=[];Ec=[];eb,ed=ear
        for e in(1,-1):
            v=np.linspace(0,1,14);out=ed*.9+(4 if not g else 60);L_=(.165 if not g else .13);p_=np.c_[e*(.012*v+.050*np.sin(v*math.pi*.95)*.8-.010*v*v),.0*v,L_*v];R1=interp(v,[0,.15,.45,.75,.95,1],[.018,.026,.032,.024,.008,.002]);tb=tube(p_,R1,14,up=(0,-1,0),R2=R1*.42+.002);cup=np.exp(-((tb[:,0]-np.repeat(p_[:,0],14))/.016)**2)*(tb[:,1]<0);tb[:,1]+=.012*cup;R_=rot('y',e*out)@rot('x',-eb-8);tb=tb@R_.T@rot('z',e*18).T+A([e*.047,.028,.088]);E.append(tb);c_=np.tile(s.face*.95,(len(tb),1));c_[cup>.35]=s.face*.45+A([.30,.14,.12]);Ec.append(c_)
        E=np.concatenate(E);s.put('ear',hd(E),np.concatenate(Ec) if not g else col(E,(0,0,0)))
        # eyes
        er=.031;Y=[];I=[];Q=[];Ld=[];La=[];gx,gy=np.clip(gaze[0],-34,34),np.clip(gaze[1],-20,20)
        for e in(1,-1):
            c_=A([e*.0605,-.062,.050]);d0=nrm(A([e*.78,-.80,.04]));d=nrm(rot('z',gx)@rot('x',gy)@d0);u_=nrm(A([0,0,1.])-d*d[2]);an=np.linspace(.06,math.pi-.06,12);Y.append(tube(c_+d*(np.cos(an)*er)[:,None],np.sin(an)*er,20,up=u_));f=lambda R,off,R2=1.:tube(np.stack([c_+d*(math.sqrt(er**2-(R*v_)**2)+off) for v_ in(1,.8,.45,.02)]),A([1,.8,.45,.02])*R,20,up=u_,R2=A([1,.8,.45,.02])*R*R2);I.append(f(.0205,.0006));Q.append(f(.0125,.0013,.62))
            F_=d0;up=nrm(A([0,0,1.])-F_*F_[2]);sx=np.cross(F_,up);tl=-e*brow*24      # brow + angry
            c1,s1=math.cos(math.radians(tl)),math.sin(math.radians(tl));up,sx=up*c1+sx*s1,sx*c1-up*s1
            for tp in(1,-1):
                lo=(78-92*lid) if tp>0 else -(58-26*max(0,lid-.5)*2);A_=np.radians(np.linspace(lo,172 if tp>0 else -172,10));az=np.linspace(-math.pi*.56,math.pi*.56,16);R_=er*(1.15 if tp>0 else 1.13);ring=[[c_+R_*(sx*math.sin(b_)+math.cos(b_)*(F_*math.cos(a_)+up*math.sin(a_))) for b_ in az] for a_ in A_];Ld.append(A(ring).reshape(-1,3))
                if tp>0:
                    for j in range(13):
                        b_=az[1]+(az[-2]-az[1])*j/12;p0=c_+R_*(sx*math.sin(b_)+math.cos(b_)*(F_*math.cos(A_[0])+up*math.sin(A_[0])));dn=nrm(p0-c_+up*.012-A([0,0,.004]));w_=nrm(np.cross(dn,up))*.0016;La+=[p0-w_,p0+w_,p0+dn*.024+up*.004+w_*(j-6)*1.2]
        for k,V in(('eye',Y),('iris',I),('pup',Q),('lid',Ld)):s.put(k,hd(np.concatenate(V)))
        s.put('lash',hd(A(La)))
        s.locks(N_,Pn,hd,t,lz-sg)
        ex_=[]
        if not g:
            CF.append(tube(np.c_[0*np.zeros(8),np.linspace(.085,.175,8),back(np.linspace(.085,.175,8))[0]+lz-sg],back(np.linspace(.085,.175,8))[1]*br+A([-.004,.007,.011,.012,.012,.011,.007,-.004]),40,R2=back(np.linspace(.085,.175,8))[2]*br+A([-.004,.007,.011,.012,.012,.011,.007,-.004])))
            i0=5;Tn=nrm(Pn[i0+3]-Pn[i0]);cc=Pn[i0]+Tn*np.linspace(-.03,.085,8)[:,None];CF.append(tube(cc,interp(np.linspace(0,1,8),[0,.4,.85,1],[.160,.158,.163,.150]),40,up=(0,-1,.3)));s.put('cuff',np.concatenate(CF))
            zz=np.linspace(0,1,20);f_=cc[-1]+(cc[0]-cc[-1])*np.minimum(zz/.45,1)[:,None];fr_=nrm(A([0,-1.,-.5])-Tn*(A([0,-1.,-.5])@Tn));Pz=f_+fr_*.166;b_=zz>.45;yb=-.5+.03*(zz[b_]-.45);Pz[b_]=np.c_[0*yb,Pz[8][1]+(-.507-Pz[8][1])*np.minimum((zz[b_]-.45)/.2,1),Pz[8][2]+(.84+lz-sg-Pz[8][2])*(zz[b_]-.45)/.55];s.put('zip',tube(Pz,np.full(20,.007),6))
            if s.chain:
                ch=[];i1=9
                for i in range(34):
                    a=i/34*2*math.pi+math.pi/34;fr=.5+.5*math.cos(a);ce=Pn[i1]+Tn*(.055-.20*fr**1.6);R_=.135+.045*fr;S_=nrm(np.cross(Tn,fr_));P0=ce+S_*math.sin(a)*(.150+.03*fr)+fr_*math.cos(a)*(R_+.030)+fr_*.035*fr;tn=nrm(S_*math.cos(a)-fr_*math.sin(a)-Tn*.4*math.sin(a)*-1);n2=nrm(P0-ce);k_=n2 if i%2 else np.cross(tn,n2);b=np.arange(12)*2*math.pi/12;ring=P0+tn*(np.cos(b)*.015)[:,None]+k_*(np.sin(b)*.0095)[:,None];nx=np.cross(tn,k_);rd=nrm(ring-P0) if False else (ring-P0)/np.linalg.norm(ring-P0,axis=1)[:,None];c=np.arange(6)*2*math.pi/6;ch.append((ring[:,None]+rd[:,None]*(np.cos(c)*.0042)[None,:,None]+nx*(np.sin(c)*.0042)[None,:,None]).reshape(-1,3))
                    if i==0:mp=P0;mn=fr_
                s.put('chain',np.concatenate(ch));c=mp+A([0,-.022,-.050]);v=A([-.006,-.006,-.003,.003,.006,.006]);s.put('med',tube(c+A([0,-1.,0])*v[:,None],A([.002,.036,.042,.042,.036,.002]),32,up=(0,0,1)))
            if s.band:
                a=np.arange(48)*2*math.pi/48;ce=A([0,-.018,.076]);ax=nrm(A([0,-.30,1.]));f1=nrm(A([0,-1,0])-ax*ax[1]*-1);f1=nrm(A([0,-1.,0])-ax*(-ax[1]));ring=ce+A([1.,0,0])*(np.cos(a)*.0775)[:,None]+f1*(np.sin(a)*.084)[:,None];c=np.arange(10)*2*math.pi/10;o=(ring-ce)/np.linalg.norm(ring-ce,axis=1)[:,None];s.put('band',hd((ring[:,None]+o[:,None]*(np.cos(c)*.007)[None,:,None]+ax*(np.sin(c)*.017)[None,:,None]).reshape(-1,3)))
        else:
            os_=[]
            for e in(1,-1):v=np.linspace(0,1,10);os_.append(tube(np.c_[e*(.030+.012*v),.030+.02*v,.085+.095*v],A([.017,.014,.012,.011,.011,.013,.019,.021,.017,.003]),12))
            q=np.concatenate(os_);s.put('oss',hd(q),col(q,(0,0,0)))
        s.H=H;s.hc=hc;w_=lambda V:(A([V],float)@W.T*s_+s.O)[0];s.eyes=w_(hd(A([[0,-.09,.05]]))[0]);s.mouthw=w_(hd(A([[0,-.23,-.03]]))[0]);s.headw=w_(hd(A([[0,-.06,.01]]))[0]);s.fwd=W@H@A([0,-1.,0])
    def world(s,p):return A(p,float)@s.W.T*s.s+s.O
    def backpt(s,x,y,sag=0):return s.world(A([x,y,float(backz(x,y))+.80*(s.lg-1)-sag]))
    def locks(s,N_,Pn,hd,t,dz):
        P0=[];D0=[];N0=[];Ln=[];Wd=[]
        G=N_.reshape(NK_,KK,3)
        if s.nn:
            fi=s.lq*(NK_-1.001);i=fi.astype(int);f=(fi-i)[:,None];aj=s.la/(2*math.pi)*KK;j=aj.astype(int)%KK;g=(aj-j)[:,None];j2=(j+1)%KK;p=(G[i,j]*(1-g)+G[i,j2]*g)*(1-f)+(G[i+1,j]*(1-g)+G[i+1,j2]*g)*f;ce=Pn[i]*(1-f)+Pn[i+1]*f;n=p-ce;n/=np.linalg.norm(n,axis=1)[:,None];d=Pn[i]-Pn[i+1];d/=np.linalg.norm(d,axis=1)[:,None]
            P0.append(p);N0.append(n);D0.append(d);Ln.append(.070*s.ls[:s.nn]*(1-.45*ss(.8,1.,s.lq)));Wd.append(np.full(s.nn,.0078))
        k=slice(s.nn,s.nn+s.nt);r=s.lr[k]
        if s.g:   # short mane down the back of the neck
            q=np.linspace(.08,.98,s.nt)*(NK_-1);i=q.astype(int);p=G[i].mean(1)*0+Pn[i]+A([0,.075,0]);n=np.tile(A([0,1.,.2]),(s.nt,1));d=np.tile(A([0,.3,-1]),(s.nt,1));P0.append(p);N0.append(n);D0.append(d);Ln.append(np.full(s.nt,.07));Wd.append(np.full(s.nt,.02))
        else:     # topknot, falls over the forehead
            a=(s.ls[k]-.7)/.6*2*math.pi;q=np.abs(np.modf(r[:,0]*7.3)[0])**.5;px=.056*q*np.cos(a);py=.012+.058*q*np.sin(a);pz=.034+.080*np.sqrt(np.clip(1-(px/.088)**2-((py-.02)/.115)**2,.05,1));p=np.c_[px,py,pz];n=nrm_(np.c_[px*5,(py-.0)*3-.15,0*px+.8]);d=nrm_(np.c_[px*9+.25*r[:,1],-.75+py*4+.25*r[:,2],-.35+0*px]);z0=hd(np.zeros((1,3)));P0.append(hd(p));N0.append(hd(n)-z0);D0.append(hd(d)-z0);Ln.append(.082*(.8+.4*np.abs(np.modf(r[:,3]*3.1)[0])));Wd.append(np.full(s.nt,.0085))
        k=slice(s.nn+s.nt,s.M_);r=s.lr[k];q=np.linspace(0,1,s.nb);wag=.05*math.sin(t*2.7);b=A([0,.505,.93+dz]);p=b+np.c_[wag*q,.10*np.sin(q*2.4),-.02+.07*np.sin(q*3)-.16*q]*(1 if not s.g else 1.7);n=nrm_(np.c_[r[:,0],.4+.6*np.abs(r[:,1]),.3*r[:,2]]);d=np.tile(nrm(A([0,.15,-1.])),(s.nb,1));P0.append(p+n*.028*(1 if not s.g else .3));N0.append(n);D0.append(d);Ln.append(.09*s.ls[k]);Wd.append(np.full(s.nb,.010))
        p,n,d=map(np.concatenate,(P0,N0,D0));L=np.concatenate(Ln)[:,None];w=np.concatenate(Wd)[:,None];r=s.lr;sd=np.cross(n,d);d=nrm_(d+sd*(.28*r[:,3:4])+n*0);sd=nrm_(np.cross(n,d));out=[]
        for i,(a,h,wd) in enumerate(((0,-.10,.75),(.22,.17,1.1),(.48,.25,1.05),(.74,.22,.75),(.92,.13,.4))):
            c=p+d*L*a+n*L*h*(1+.35*r[:,4:5])+sd*L*(.10*np.sin(a*5+r[:,5:6]*3));out+=[c+sd*w*wd,c+n*w*wd*.8,c-sd*w*wd]
        out.append(p+d*L*1.04+n*L*.06);s.put('lock',np.stack(out,1).reshape(-1,3),s.lcol)
def nrm_(v):return v/(np.linalg.norm(v,axis=1)[:,None]+1e-9)
# ---------------------------------------------------------------- glints: small camera facing stars where a sequin happens to catch a light
class Glints:
    def __init__(s,n=90):
        s.n=n;F=[tuple([8*0+i*9+8,i*9+j,i*9+(j+1)%8]) for i in range(n) for j in range(8)];m=emis('glint',(1,.95,.86),9.);s.p=Part('glint',F,m,flat=True);s.p.set(np.zeros((n*9,3)));o=s.p.o;o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
    def go(s,Ls,cam,t,lights,k=1.):
        C=A(cam.location[:]);R=A(cam.matrix_world.to_3x3()) if False else A([list(r) for r in cam.rotation_euler.to_matrix()]);out=[]
        for L in Ls:
            if L.g or not getattr(L,'on',True):continue
            for key,idx,o0 in(('body',L.sf,0),('sl',L.sfl,700)):
                V=L.wv[key];K=KT if key=='body' else KL_;nv=len(V);i=idx;q=V.reshape(-1,K,3) if key=='body' else V.reshape(4*NL,KL_,3);r_=i//K;c_=i%K;ce=q[r_].mean(1);p=V[i];n=nrm_(p-ce);v=nrm_(C-p);ok=(n*v).sum(1)>.15;fn=nrm_(n+(L.fn[o0:o0+len(i)])@L.W.T+.02*np.sin(t*1.3+L.fph[o0:o0+len(i)])[:,None]);b=np.zeros(len(i))
                for l in lights:h=nrm_(nrm_(A(l)-p)+v);b=np.maximum(b,np.clip(((h*fn).sum(1)-.990)/.010,0,1))
                b=b*ok
                for j in np.where(b>.30)[0]:out.append((b[j],p[j]+n[j]*.012,np.linalg.norm(C-p[j]),L.fph[o0+j]))
        out.sort(key=lambda q:-q[0]);V=np.zeros((s.n,9,3))+A([0,0,-50.])
        for i,(b,p,d,ph) in enumerate(out[:s.n]):
            z=.0068*d*(26/ cam.data.lens)*(.35+.65*b)*k*(.6+.4*math.sin(ph*5));a=np.arange(8)*math.pi/4+.2;r=np.where(np.arange(8)%2==0,z,z*.13);V[i,:8]=p+(np.cos(a)*r)[:,None]*R[:,0]+(np.sin(a)*r)[:,None]*R[:,1];V[i,8]=p
        s.p.set(V.reshape(-1,3))
