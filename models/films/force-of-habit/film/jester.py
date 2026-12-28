"""Anteater court jester. Faces -Y at yaw 0, about 1.75 m to the top of the cap. pose() once per frame."""
from sets import *
import sys
A=np.array
class Part:
    def __init__(s,n,F,m,uv=None,flat=False):s.n,s.F,s.m,s.uv,s.flat,s.o=n,F,m,uv,flat,None
    def set(s,V,col=None):
        if s.o is None:
            s.o=mesh(s.n,V,s.F,s.m,not s.flat,s.uv)
            if col is not None:a=s.o.data.attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[col,np.ones(len(V))].astype(np.float32).ravel())
        else:s.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel());s.o.data.update()
def tuv(n,k,su=1,sv=1):return sum([[(su*j/k,sv*i/(n-1)),(su*(j+1)/k,sv*i/(n-1)),(su*(j+1)/k,sv*(i+1)/(n-1)),(su*j/k,sv*(i+1)/(n-1))] for i in range(n-1) for j in range(k)],[])
from scipy.interpolate import PchipInterpolator as PI_
def curve(Q,n):
    Q=A(Q,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];q=np.linspace(0,d[-1],n);return PI_(d,Q)(q)
def interp(q,x,y):return PI_(x,y)(q)
def colmat(n,rough=.9,bump=.5,sc=110):
    m=P(n,(1,1,1),rough=rough);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';L(a.outputs['Color'],b.inputs['Base Color']);b.inputs['Sheen Weight'].default_value=.2;b.inputs['Specular IOR Level'].default_value=.2
    if bump:
        co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest';mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.25,1);x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=2;q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.006;L(co.outputs['Vector'],mp.inputs[0]);L(mp.outputs[0],x.inputs['Vector']);L(x.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal'])
    return m
def cloth(n,im,rough=.72):
    m=P(n,(1,1,1),rough=rough);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=img_from(n+'i',im.astype(np.float32));L(t.outputs[0],b.inputs['Base Color']);b.inputs['Sheen Weight'].default_value=.35
    co=nt.nodes.new('ShaderNodeAttribute');co.attribute_name='rest';x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=14;x.inputs['Detail'].default_value=4;q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.35;q.inputs['Distance'].default_value=.02;L(co.outputs['Vector'],x.inputs['Vector']);L(x.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal']);return m
RED,GLD,CRM,TEA=A([.52,.008,.016]),A([.74,.40,.025]),A([.85,.78,.62]),A([.02,.20,.20])
def harl(nu,nv,c1,c2,n=512):
    v,u=np.mgrid[0:n,0:n]/n;a=(u*nu+v*nv);b=(u*nu-v*nv);k=(np.floor(a)+np.floor(b))%2;e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)))<.035;c=np.where(k[...,None]>0,c1,c2);return np.where(e[...,None],CRM*.9,c)
class Locks:
    """many tapered fur locks in one mesh"""
    def __init__(s,n,N,m,R=4,seed=0):
        s.N,s.R=N,R;F=[]
        for i in range(N):
            b=i*(R*3+1)
            for a in range(R-1):
                for c in range(3):F.append((b+a*3+c,b+a*3+(c+1)%3,b+(a+1)*3+(c+1)%3,b+(a+1)*3+c))
            for c in range(3):F.append((b+(R-1)*3+c,b+(R-1)*3+(c+1)%3,b+R*3))
        s.p=Part(n,F,m)
    def verts(s,B,D,L,w,droop,curl=0):
        N,R=s.N,s.R;D=D/np.linalg.norm(D,axis=1)[:,None];q=np.linspace(0,1,R+1);C=B[:,None]+D[:,None]*(L[:,None]*q)[...,None]+droop[:,None]*(L[:,None]*q*q)[...,None]
        U=np.cross(D,[.31,.2,.93]);U/=np.linalg.norm(U,axis=1)[:,None];V=np.cross(D,U);prof=A([.75,1,.8,.45,.2][:R]);a=np.arange(3)*2*math.pi/3
        rg=C[:,:R,None]+(U[:,None,None]*np.cos(a)[None,None,:,None]+V[:,None,None]*np.sin(a)[None,None,:,None]*.6)*(w[:,None]*prof)[:,:,None,None];return np.concatenate([rg.reshape(N,R*3,3),C[:,R:]],1).reshape(-1,3)
    def cols(s,c):g=np.r_[np.repeat(np.linspace(.6,1,s.R),3),1.1];return np.clip(c[:,None]*g[None,:,None],0,1).reshape(-1,3)
def eyeball(c,r,fw,k=20,n=12):pass
def hemi(n=9,k=24):
    v=[(math.cos(b*math.pi/2/(n-1))*math.cos(a*2*math.pi/k),math.cos(b*math.pi/2/(n-1))*math.sin(a*2*math.pi/k),math.sin(b*math.pi/2/(n-1))) for b in range(n) for a in range(k)];return A(v)
HM=hemi();SPH=tube(np.c_[np.zeros(14),np.zeros(14),-np.cos(np.linspace(0,math.pi,14))],np.sin(np.linspace(0,math.pi,14))+1e-4,20,up=(0,1,0))
def basis(z,x):z=nrm(z);x=nrm(A(x,float)-z*(z@x));return np.stack([x,np.cross(z,x),z],1)      # columns
def ik(a,b,la,lb,pole):
    v=b-a;D=min(np.linalg.norm(v),(la+lb)*.995);v=nrm(v);c=np.clip((la*la+D*D-lb*lb)/(2*la*D),-1,1);p=A(pole,float);p=nrm(p-v*(p@v));return a+v*la*c+p*la*math.sqrt(1-c*c),a+v*D
KB,NB_=48,30
class Jester:
    LA,LB=.33,.31
    def __init__(s,name='J',seed=4):
        s.n=name;s.p=p={};n=name;r=np.random.default_rng(seed);fm=colmat(n+'fur');red=cloth(n+'red',np.tile(RED,(8,8,1)));gld=cloth(n+'gld',np.tile(GLD,(8,8,1)));s.gold=P(n+'bell',(.95,.62,.18),rough=.2,metal=1)
        tun=cloth(n+'tun',harl(5,4,RED,GLD));s.red,s.gld=red,gld
        p['tunic']=Part(n+'tu',tube_faces(NB_,KB,cap=False),tun,tuv(NB_,KB))
        p['tunl']=None;del p['tunl']
        p['belt']=Part(n+'bt',tube_faces(48,10,cap=False)+[(47*10+j,47*10+(j+1)%10,(j+1)%10,j) for j in range(10)],P(n+'blt',(.05,.022,.012),rough=.45))
        p['ruff']=Part(n+'rf',tube_faces(7,120,cap=False)+tube_faces(7,120,cap=False,b=840),P(n+'rfm',(.84,.80,.72),rough=.85))
        for k,(m1,m2) in dict(l=(red,gld),r=(gld,red)).items():
            p['slv'+k]=Part(n+'sl'+k,tube_faces(20,24),m1);p['cuf'+k]=Part(n+'cf'+k,tube_faces(5,24,cap=False),m2)
            p['leg'+k]=Part(n+'lg'+k,tube_faces(18,20),m2);p['sho'+k]=Part(n+'sh'+k,tube_faces(22,16),m1)
        p['paw']=Part(n+'pw',sum([tube_faces(12,16,b=i*192) for i in range(2)],[]),fm);p['claw']=Part(n+'cw',sum([tube_faces(9,10,b=i*90) for i in range(8)],[]),P(n+'cwm',(.42,.33,.22),rough=.3,coat=.4))
        s.HN,s.HK=44,32;p['head']=Part(n+'hd',tube_faces(44,32),fm);p['jaw']=Part(n+'jw',tube_faces(16,18),fm);p['mouth']=Part(n+'mo',tube_faces(12,14),P(n+'mom',(.16,.02,.025),rough=.4));p['tongue']=Part(n+'tg',tube_faces(24,10),P(n+'tgm',(.62,.14,.16),rough=.22,coat=.6))
        p['neck']=Part(n+'nk',tube_faces(10,24,cap=False),fm);p['nose']=Part(n+'ns',tube_faces(8,18),P(n+'nsm',(.012,.010,.010),rough=.28,coat=.5));p['ear']=Part(n+'er',sum([tube_faces(9,14,b=i*126) for i in range(2)],[]),fm)
        p['eye']=Part(n+'ey',sum([tube_faces(14,20,b=280*i) for i in range(2)],[]),P(n+'eym',(.72,.68,.62),rough=.06,coat=1));dk=lambda b:[(b+i*24+j,b+i*24+(j+1)%24,b+(i+1)*24+(j+1)%24,b+(i+1)*24+j) for i in range(3) for j in range(24)]
        p['iris']=Part(n+'ir',dk(0)+dk(96),P(n+'irm',(.23,.10,.025),rough=.08,coat=1));p['pup']=Part(n+'pu',dk(0)+dk(96),P(n+'pum',(.003,.003,.003),rough=.05,coat=1))
        lf=lambda b:[(b+i*24+j,b+i*24+(j+1)%24,b+(i+1)*24+(j+1)%24,b+(i+1)*24+j) for i in range(8) for j in range(24)]
        p['lid']=Part(n+'ld',sum([lf(i*216) for i in range(4)],[]),P(n+'ldm',(.13,.085,.06),rough=.75));p['brow']=Part(n+'bw',sum([tube_faces(9,8,b=i*72) for i in range(2)],[]),P(n+'bwm',(.03,.018,.012),rough=.95))
        p['band']=Part(n+'bd',tube_faces(6,40,cap=False),gld);p['cap']=Part(n+'cp',tube_faces(10,40),red)
        for i,m in enumerate((gld,red,gld)):p['h%d'%i]=Part(n+'h%d'%i,tube_faces(26,20),m)
        s.NBL=3+2+8;p['bell']=Part(n+'be',sum([tube_faces(14,20,b=280*i) for i in range(s.NBL)],[]),s.gold)
        s.tail=Locks(n+'tl',2600,colmat(n+'tlm',bump=0),seed=1);p['tailk']=s.tail.p;p['tailc']=Part(n+'tc',tube_faces(24,14),fm)
        s.tq=r.uniform(.04,1,2600)**.85;s.ta=r.uniform(0,2*math.pi,2600);s.tr=r.normal(0,1,(2600,3));s.tl=r.uniform(.7,1.25,2600);b=A([.14,.088,.055]);s.tc=np.clip(b*(1+.28*r.normal(0,1,2600).clip(-2,2))[:,None]+.02*r.random((2600,1)),.01,1)
        s.hl=Locks(n+'hk',900,colmat(n+'hkm',bump=0),R=3);p['headk']=s.hl.p;s.hu=r.uniform(.03,.52,900);s.ha=r.uniform(0,2*math.pi,900);s.hr=r.normal(0,1,(900,3));s.hlz=r.uniform(.7,1.3,900)
        s.W=np.eye(3);s.O=np.zeros(3);s.pose();s.objs=[q.o for q in p.values()]
    def show(s,on=True):
        for o in s.objs:o.hide_render=not on
    def put(s,k,V,col=None):
        p=s.p[k];new=p.o is None;w=V@s.W.T*s.s+s.O
        p.set(w,col)
        if new:a=p.o.data.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',V.astype(np.float32).ravel())
    def world(s,q):return s.W@A(q,float)*s.s+s.O
    def local(s,w):return s.W.T@(A(w,float)-s.O)/s.s
    def pose(s,x=0,y=0,z=0,yaw=0,s_=1.,t=0,dist=None,hl=(.19,-.50,.86),hr=(-.19,-.50,.86),nl=(0,0,1),nr=(0,0,1),fl=(0,-1,0),fr=(0,-1,0),lean=0,twist=0,sway=0,look=None,hy=0,hp=0,hroll=0,mouth=0,tongue=0,lid=.42,brow=0,gaze=(0,0),bnc=0,crouch=0,tailup=0,splay=0,ear=0,M=None,grip=0):
        """hl/hr palm centres, local; nl/nr palm normals; fl/fr finger directions. brow -1 worried .. 1 cross. lid 0 wide .. 1 shut. bnc -1..1 cap bounce"""
        s.s=s_;s.W,s.O=(rot('z',yaw),A([x,y,z],float)) if M is None else M
        st=.62;fe=[]
        for i,sd in enumerate((1,-1)):
            if dist is None:fe.append(A([sd*(.115+.10*splay),.0,0.]));continue
            ph=(dist/(st*2)+.5*i)%1
            if ph<.5:fe.append(A([sd*.095,-st/2+st*2*ph,0]))
            else:q=(ph-.5)*2;fe.append(A([sd*.095,st/2-st*float(ss(0,1,q)),.15*math.sin(q*math.pi)]))
        bob=(.022*math.cos(dist/st*2*math.pi) if dist is not None else .004*math.sin(t*2.2))-.16*crouch-.03*splay;s.bob=bob;brow=-brow
        pv=A([0,.02,.64+bob]);BW=rot('z',twist)@rot('y',sway)@rot('x',lean);bt=lambda q:(np.asarray(q,float)-[0,.02,.64])@BW.T+pv
        # tunic with a zigzag hem
        v=np.linspace(0,1,NB_);zc=interp(v,[0,.15,.5,.85,1],[.50,.60,.84,1.07,1.13]);yc=interp(v,[0,.4,1],[.03,-.01,.03]);R=interp(v,[0,.10,.26,.45,.7,.86,.95,1],[.285,.272,.222,.236,.215,.180,.125,.08]);T_=tube(np.c_[0*v,yc,zc],R,KB,up=(0,-1,0),R2=R*interp(v,[0,.3,.6,1],[.92,.95,1.05,.85]))
        a=np.arange(KB)*2*math.pi/KB;zg=np.abs((a/(2*math.pi)*8)%1-.5)*2;T_=T_.reshape(NB_,KB,3);fold=1+.05*np.sin(a*8)[None]*ss(.24,.0,v)[:,None] if False else 1+.05*np.sin(a*8)[None]*(1-ss(0,.26,v))[:,None];ce=np.c_[0*v,yc,zc][:,None];T_=ce+(T_-ce)*fold[...,None];wz=(1-ss(0,.16,v))[:,None];T_[...,2]-=(.085*zg[None]-.02)*wz
        T_[...,0]+=.010*np.sin(T_[...,2]*38+a[None]*2)*np.sin(v*math.pi)[:,None]
        hem=T_[0].copy();s.put('tunic',bt(T_.reshape(-1,3)))
        q=np.arange(48)*2*math.pi/48;BC=np.c_[.232*np.cos(q),-.012+.225*np.sin(q),.722+0*q];c_=np.cos(np.arange(10)*2*math.pi/10);s_1=np.sin(np.arange(10)*2*math.pi/10);rd=np.c_[np.cos(q),np.sin(q),0*q];s.put('belt',bt((BC[:,None]+rd[:,None]*(.012*c_)[None,:,None]+A([0,0,1])*(.028*s_1)[None,:,None]).reshape(-1,3)))
        # ruff
        aa=np.arange(120)*2*math.pi/120;rr=np.linspace(0,1,7);wv=np.sin(aa*20);RF=np.stack([np.c_[(.085+.155*u)*np.cos(aa),.02+(.085+.150*u)*np.sin(aa),1.125-.035*u*u+wv*.030*ss(0,.5,u)] for u in rr]);RF2=np.stack([np.c_[(.080+.120*u)*np.cos(aa),.02+(.080+.115*u)*np.sin(aa),1.150+.012*u-.02*u*u+np.sin(aa*17+1)*.026*ss(0,.5,u)] for u in rr]);s.put('ruff',bt(np.concatenate([RF.reshape(-1,3),RF2.reshape(-1,3)])))
        # legs and curled shoes
        BL=[]
        for i,k in enumerate('lr'):
            sd=(1,-1)[i];f=fe[i];H=pv+BW@A([sd*.10,.0,-.04]);an=f+A([0,.03,.11]);kn,an2=ik(H,an,.30,.27,(sd*.25,-1,0));C_=curve([H,H*.35+kn*.65,kn,kn*.4+an*.6,an],18);s.put('leg'+k,tube(C_,interp(np.linspace(0,1,18),[0,.4,.7,1],[.105,.075,.062,.046]),20,up=(0,-1,0)))
            u=np.linspace(0,1,22);tw=.25*math.sin(t*5+i)*.03;S_=curve([(0,.075,.045),(0,.03,.05),(0,-.05,.045),(0,-.13,.038),(0,-.21,.045),(0,-.265,.085),(tw,-.27,.145),(tw,-.225,.170)],22);s.put('sho'+k,rs:=(tube(S_,interp(u,[0,.06,.25,.45,.7,.9,1],[.012,.045,.054,.056,.034,.016,.006]),16,up=(0,0,1),R2=interp(u,[0,.06,.2,.45,.7,.9,1],[.012,.05,.062,.042,.028,.014,.006]))@rot('z',sd*(12+20*splay)).T)+f);BL.append((f+rot('z',sd*(12+20*splay))@A([tw,-.215,.180]),.020))
        # arms
        PW=[];CL=[]
        for i,k in enumerate('lr'):
            sd=(1,-1)[i];sh=bt(A([[sd*.165,.015,1.045]]))[0];c=A((hl,hr)[i],float);f=nrm((fl,fr)[i]);nn=A((nl,nr)[i],float);nn=nrm(nn-f*(nn@f));wr=c-f*.075-nn*.02;el,wr2=ik(sh,wr,s.LA,s.LB,(sd*1.0,.35,-.75));dv=wr2-wr;c=c+dv;wr=wr2;fa=nrm(wr-el);ce=wr-fa*.05
            C_=curve([sh-A([sd*.05,0,-.01]),sh*.8+el*.2,el*.75+sh*.25,el,el*.7+ce*.3,ce],20);u=np.linspace(0,1,20);a2=np.arange(24)*2*math.pi/24;V_=tube(C_,interp(u,[0,.12,.35,.6,.85,1],[.075,.092,.080,.066,.070,.058]),24);V_=V_.reshape(20,24,3);V_=C_[:,None]+(V_-C_[:,None])*(1+.05*np.sin(u*34+i)[:,None]+.02*np.sin(a2*3)[None])[...,None];s.put('slv'+k,V_.reshape(-1,3))
            u=np.linspace(0,1,5);Cc=ce+fa*(.045*u[:,None]-.01);V_=tube(Cc,.058+.045*u,24).reshape(5,24,3);zz=np.abs((a2/(2*math.pi)*6)%1-.5)*2;V_+=fa*(zz[None]*u[:,None]*.035)[...,None];s.put('cuf'+k,V_.reshape(-1,3))
            X=np.cross(f,nn);up=nn;u=np.linspace(0,1,12);g=grip if np.isscalar(grip) else grip[i];PC=wr[None]+fa*(-.05)*(1-u[:,None])**2+f*(.115*u[:,None])+nn*(.012*u*u)[:,None];PW.append(tube(PC,interp(u,[0,.2,.55,.85,1],[.036,.036,.052,.046,.008]),16,up=nn,R2=interp(u,[0,.2,.55,.85,1],[.034,.030,.030,.026,.006])))
            for j,(ox,ln) in enumerate(((-.030,.085),(0,.105),(.030,.090),(None,.055))):
                if ox is None:bs=wr+f*.045+X*(-sd*.045)*(1 if True else 0)+nn*.005;d0=nrm(f*.6-X*sd*.8);
                else:bs=wr+f*.100+X*ox+nn*.004;d0=nrm(f+X*ox*4)
                w=np.linspace(0,1,9);cu=.35+1.1*g;Q=bs+d0*(ln*np.sin(np.minimum(w*cu,1.5))/cu if cu>.01 else ln*w)[:,None]+nn*(ln*(1-np.cos(w*cu))/cu*1.0)[:,None];CL.append(tube(Q,interp(w,[0,.3,.8,1],[.0125,.0125,.007,.0015]),10,up=nn))
            if i==0:s.pl=c+nn*.03
            else:s.pr=c+nn*.03
        PW=np.concatenate(PW);s.put('paw',PW,np.tile([.52,.47,.40],(len(PW),1))*(.9+.1*np.sin(PW[:,1:2]*60)));s.put('claw',np.concatenate(CL))
        # head
        hc=bt(A([[0,.015,1.245]]))[0]
        if look is not None:
            v=s.local(look)-(hc+A([0,-.08,.10]));ay=math.degrees(math.atan2(v[0],-v[1]));ap=-math.degrees(math.atan2(v[2],math.hypot(v[0],v[1])));ty=np.clip(ay,-75,75);tp=np.clip(ap,-42,34);hy+=ty*.75;hp+=tp*.65;gaze=(gaze[0]+(ay-ty*.75)*.8,gaze[1]+(ap-tp*.65)*.8)
        H=rot('z',hy)@rot('x',hp)@rot('y',hroll);hd=lambda V:np.asarray(V)@H.T+hc;s.H,s.hc=H,hc
        NC=bez([bt(A([[0,.02,1.06]]))[0],bt(A([[0,.03,1.16]]))[0],hc+H@A([0,.05,.04])],10);NV=tube(NC,np.linspace(.085,.088,10),24,up=(0,-1,0));s.put('neck',NV,np.tile([.17,.115,.08],(240,1)))
        u=np.linspace(0,1,44);HC=curve([(0,.115,.03),(0,.06,.055),(0,-.03,.065),(0,-.13,.045),(0,-.25,.0),(0,-.40,-.075),(0,-.525,-.155)],44);Rw=interp(u,[0,.04,.14,.28,.42,.60,.80,.94,.985,1],[.012,.062,.100,.106,.074,.046,.036,.032,.022,.004]);Rh=interp(u,[0,.04,.14,.28,.42,.60,.80,.94,.985,1],[.012,.062,.104,.110,.078,.049,.036,.031,.021,.004]);Hd=tube(HC,Rw,32,up=(0,0,1),R2=Rh)
        mo=min(1.3,mouth);uu=np.repeat(u,32);th=np.tile(np.arange(32)*2*math.pi/32,44);up_=np.sin(th)
        cu=(1-ss(.18,.50,uu))[:,None];col=A([.36,.285,.21])*(1-cu)+A([.19,.125,.08])*cu;st_=np.exp(-((uu-.36+.05*up_)/.05)**2)[:,None]*(up_<.55)[:,None];col=col*(1-.0*st_);col=col*(1+.10*np.sin(uu*90+th*3))[:,None]
        s.put('head',hd(Hd),np.clip(col,0,1))
        # lower jaw hinged two thirds of the way down the snout
        jh=A([0,-.325,-.062]);JR=rot('x',2+36*mo);w=np.linspace(0,1,16);JC=curve([(0,.02,-.010),(0,-.07,-.040),(0,-.15,-.078),(0,-.185,-.098)],16);Jw=tube(JC,interp(w,[0,.15,.5,.88,.96,1],[.012,.034,.030,.026,.020,.004]),18,up=(0,0,1),R2=interp(w,[0,.15,.5,.88,.96,1],[.010,.022,.018,.015,.011,.003]));s.put('jaw',hd(Jw@JR.T+jh),np.tile([.34,.28,.22],(len(Jw),1)))
        JR2=rot('x',2+18*mo);w=np.linspace(0,1,12);MC=curve([(0,.03,-.005),(0,-.07,-.034),(0,-.165,-.080)],12);s.put('mouth',hd(tube(MC,interp(w,[0,.3,.9,1],[.012,.027,.022,.004]),14,up=(0,0,1),R2=.007+(.036*mo)*np.sin(np.clip(w*1.15,0,1)*math.pi*.62))@JR2.T+jh))
        w=np.linspace(0,1,24);tl=.10+.50*tongue;wg=tongue*.05*np.sin(w*7-t*38)*w;TC=np.c_[.3*wg,-tl*w,-.03-.38*tl*w-.05*tongue*w*w*1.5+wg];s.put('tongue',hd(tube(TC,interp(w,[0,.2,.85,1],[.013,.015,.010,.002]),10,up=(0,0,1),R2=interp(w,[0,.2,.85,1],[.006,.007,.006,.002]))@rot('x',2+20*mo).T+jh+A([0,.02,0])))
        w=np.linspace(0,1,8);s.put('nose',hd(tube(np.c_[0*w,-.508-.034*w,-.140-.018*w],A([.004,.022,.029,.031,.029,.024,.015,.003]),18,up=(0,0,1))))
        E=[]
        for sd in(1,-1):w=np.linspace(0,1,9);E.append(tube(curve([(sd*.085,.055,.075),(sd*(.130+.01*ear),.060,.090+.03*ear),(sd*(.165+.005*ear),.062,.100+.065*ear)],9),A([.018,.030,.038,.041,.040,.036,.028,.017,.003]),14,up=(0,-1,0),R2=np.linspace(.012,.004,9)))
        E=np.concatenate(E);s.put('ear',hd(E),np.tile([.24,.165,.115],(len(E),1)))
        # eyes
        r=.046;EY=[];IR=[];PU=[];LD=[];BR=[];s.eyes=[]
        for i,sd in enumerate((1,-1)):
            c=A([sd*.070,-.095,.125]);g=rot('z',np.clip(gaze[0]+sd*13,-38,38)+0*sd)@rot('x',np.clip(gaze[1],-30,32));EY.append(SPH*r+c);s.eyes.append(s.world(hd(c[None])[0]))
            fw=g@A([0,-1,0]);Bz=basis(fw,(1,0,0));dr=(1.0-.12*0);d=lambda R0,R1,h:np.concatenate([(np.c_[q_*np.cos(np.arange(24)*2*math.pi/24),q_*np.sin(np.arange(24)*2*math.pi/24),np.full(24,math.sqrt(max(0,(r*h)**2-q_*q_)))])@Bz.T+c for q_ in np.linspace(R0,R1,4)]);IR.append(d(.024,.0001,1.012));PU.append(d(.0125*(1-.35*ss(.05,-.1,lid)),.0001,1.028))
            l=min(1,lid);tiltz=-brow*20*sd
            for kind in(0,1):
                an=(-62+124*l*.72) if kind==0 else (-58+78*max(0,l-.25));an=min(an,30) if kind==0 else an
                pz=rot('z',sd*13)@rot('y',tiltz if kind==0 else tiltz*.2)@rot('x',(an if kind==0 else 180-an))@A([0,0,1]);LD.append(HM*r*(1.075 if kind==0 else 1.06)@basis(pz,(1,.01,.02)).T+c)
            w=np.linspace(0,1,9);lift=.020*ss(.30,.0,lid)+.0;bz=.062+lift-.030*max(0,l-.3);BC=np.c_[c[0]+(w-.5)*.092,c[1]-.034+.03*np.abs(w-.5)*2,c[2]+bz+.018*np.sin(w*math.pi)-(w-.5)*(-brow)*.055*(-sd)*1.0];BR.append(tube(BC,interp(w,[0,.2,.5,.8,1],[.003,.011,.014,.011,.003]),8,up=(0,-1,0)))
        s.put('eye',hd(np.concatenate(EY)));s.put('iris',hd(np.concatenate(IR)));s.put('pup',hd(np.concatenate(PU)));s.put('lid',hd(np.concatenate(LD)));s.put('brow',hd(np.concatenate(BR)))
        # cheek and nape fur
        i_=np.minimum((s.hu*43).astype(int),42);cen=interp(s.hu,u,HC);Nn=np.stack([np.cos(s.ha),0*s.ha+.25,np.sin(s.ha)],1);k_=(np.sin(s.ha)<.45)&~((s.hu>.24)&(np.sin(s.ha)>.05));L=.055*s.hlz*(1-ss(.36,.52,s.hu)*.55)*np.where(k_,1,.12);Bp=cen+np.stack([np.cos(s.ha)*interp(s.hu,u,Rw),0*s.ha,np.sin(s.ha)*interp(s.hu,u,Rh)],1)*.97;D=Nn*.45+A([0,.9,-.15])+.18*s.hr
        s.put('headk',hd(s.hl.verts(Bp,D,L,.0065*s.hlz,np.tile([0,.1,-.35],(900,1)))),s.hl.cols((A([.20,.135,.09])*(1-ss(.25,.5,s.hu))[:,None]+A([.38,.32,.25])*ss(.25,.5,s.hu)[:,None])*(1+.15*s.hr[:,:1])))
        # cap
        w=np.linspace(0,1,6);s.put('band',hd(tube(np.c_[0*w,.035-.02*w*0,.105+.05*w],.113-.006*w+.006*np.sin(w*math.pi),40,up=(0,-1,0),R2=.118-.006*w)@rot('x',-6).T))
        w=np.linspace(0,1,10);s.put('cap',hd(tube(np.c_[0*w,.035+.0*w,.145+.10*w],A([.107,.108,.104,.098,.088,.076,.060,.042,.022,.002]),40,up=(0,-1,0))@rot('x',-6).T))
        w=np.linspace(0,1,26);bb=bnc;lg=.02*math.sin(t*3.3);TIP=[]
        for i,Q in enumerate([[(.03,.03,.17),(.12,.03,.255),(.235,.02,.265+.02*bb),(.30+.01*bb,.01,.16+.09*bb+lg)],[(0,.04,.18),(0,.09,.30),(0,.19,.345+.03*bb),(lg,.285,.25+.10*bb)],[(-.03,.03,.17),(-.12,.03,.255),(-.235,.02,.265+.02*bb),(-.30-.01*bb,.01,.16+.09*bb-lg)]]):
            C_=curve(Q,26);s.put('h%d'%i,hd(tube(C_,interp(w,[0,.2,.5,.85,1],[.082,.080,.052,.022,.010]),20,up=(0,-1,.1))));e=C_[-1]+nrm(C_[-1]-C_[-2])*.022;TIP.append(e);BL.append((hd(e[None])[0],.027))
        for j in range(8):k=int(round((j+.0)*KB/8))%KB;BL.append((bt((hem[k]+A([0,0,-.012]))[None])[0],.014))
        s.tips=[s.world(hd(e[None])[0]) for e in TIP];s.put('bell',np.concatenate([SPH*r_+c for c,r_ in BL]))
        # tail
        w=np.linspace(0,1,24);sw=.05*math.sin(t*1.9)+(.05*math.sin(dist/st*math.pi) if dist is not None else 0);TC=curve([bt(A([[0,.16,.66]]))[0],(sw*.3,.40,.60+bob+.10*tailup),(sw*.8,.68,.66+bob+.30*tailup),(sw*1.3,.93,.86+bob*.6+.45*tailup),(sw*1.8,1.08,1.14+.50*tailup)],24);s.put('tailc',tube(TC,interp(w,[0,.3,.8,1],[.055,.075,.06,.01]),14),np.tile([.06,.035,.02],(24*14,1)))
        TT=np.gradient(TC,axis=0);TT/=np.linalg.norm(TT,axis=1)[:,None];B=interp(s.tq,w,TC);Tt=interp(s.tq,w,TT);X=np.tile([1.,0,0],(2600,1));U_=np.cross(X,Tt);rr=interp(s.tq,[0,.3,.8,1],[.05,.07,.055,.01]);n_=X*np.cos(s.ta)[:,None]+U_*np.sin(s.ta)[:,None];B=B+n_*rr[:,None];L=interp(s.tq,[0,.15,.5,.85,1],[.10,.20,.30,.27,.20])*s.tl*(1+.6*tailup*0);D=n_*(.55+.5*tailup)+Tt*.85+.14*s.tr
        s.put('tailk',s.tail.verts(B,D,L,.0085*s.tl*1.2,np.tile([0,0,-.55*(1-tailup)],(2600,1))+n_*.2),s.tail.cols(s.tc))
        s.snout=s.world(hd(A([[0,-.53,-.15]]))[0]);s.headw=s.world(hd(A([[0,-.12,.03]]))[0])
