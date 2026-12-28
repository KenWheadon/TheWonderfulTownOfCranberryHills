"""A deadpan Canada goose. g=Goose(); g.pose(x,y,yaw,...) per frame. Faces -Y at yaw 0, about 1.15*s tall."""
from sets import *
def feathers(n=768,rows=26,cols=22,top=(.20,.15,.11),bot=(.52,.45,.37),seed=1):
    """scalloped feather rows; v runs tail->chest, u goes round (bottom at .75)"""
    y,x=np.mgrid[0:n,0:n].astype(np.float32)/n;r=np.random.default_rng(seed);x2=x+.004*np.sin(y*60);best=np.zeros((n,n),np.float32);v=y*rows;i=np.floor(v)
    f=v-i;u=x2*cols+.5*(i%2);cu=np.abs((u%1)-.5)*2;edge=f-.55*cu**2;d=(edge%1)              # position within the scallop
    base=.55+.45*d;rim=ss(.0,.16,d)*(1-0)+0;und=ss(.10,.45,np.abs(((x-.75+.5)%1)-.5))      # 0 below, 1 above
    c=np.array(bot)*(1-und[...,None])+np.array(top)*und[...,None];c=c*(base[...,None]*1.15);tip=(1-ss(.05,.20,d))[...,None];c=c*(1-.55*tip)+np.array((.62,.55,.46))*.55*tip
    c*=(.92+.16*r.random((rows+2,cols+2)))[(i-np.floor(.55*cu**2+1-f)).clip(0,rows).astype(int),np.floor(u).astype(int)%cols][...,None];return c
def fmat(n,img):
    m=P(n,(1,1,1),rough=.72);nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=img_from(n,img);nt.links.new(t.outputs[0],b.inputs['Base Color']);q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.35;q.inputs['Distance'].default_value=.012;nt.links.new(t.outputs[0],q.inputs['Height']);nt.links.new(q.outputs[0],b.inputs['Normal']);b.inputs['Sheen Weight'].default_value=.3;return m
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
NB,KB,NN,KN,NH=44,56,34,28,20
class Goose:
    def __init__(s):
        fb=fmat('gbody',feathers());fw=fmat('gwing',feathers(rows=17,cols=11,top=(.17,.125,.09),bot=(.17,.125,.09),seed=3));blk=colmat('gneck');s.beakm=P('gbeak',(.022,.021,.022),rough=.32,coat=.5);leg=P('gleg',(.045,.042,.04),rough=.45)
        s.p=dict(body=Part('gb',tube_faces(NB,KB,cap=False),fb,tuv(NB,KB)),neck=Part('gn',tube_faces(NN,KN),blk),head=Part('gh',tube_faces(NH,KN),blk),wing=Part('gw',tube_faces(24,28,cap=False)+tube_faces(24,28,cap=False,b=24*28),fw,tuv(24,28)*2),up=Part('gu',tube_faces(12,16),s.beakm),lo=Part('gl',tube_faces(12,16),s.beakm),leg=Part('glg',sum([tube_faces(8,10,b=80*i) for i in range(2)],[]),leg),foot=Part('gf',sum([[tuple(b+q for q in f) for f in((0,1,2),(0,2,3),(0,3,4),(5,7,6),(5,8,7),(5,9,8),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0))] for b in(0,10)],[]),leg,flat=True),
          eye=Part('ge',sum([tube_faces(12,18,b=216*i) for i in range(2)],[]),P('gew',(.74,.72,.66),rough=.1,coat=1)),iris=Part('gi',sum([tube_faces(4,18,b=72*i) for i in range(2)],[]),P('gir',(.16,.075,.025),rough=.12,coat=1)),pup=Part('gp',sum([tube_faces(4,18,b=72*i) for i in range(2)],[]),P('gpu',(.004,.004,.004),rough=.06,coat=1)),
          lid=Part('gld',sum([[(b+i*14+j,b+i*14+j+1,b+(i+1)*14+j+1,b+(i+1)*14+j) for i in range(9) for j in range(13)] for b in(0,140,280,420)],[]),P('glm',(.05,.045,.045),rough=.6)),teeth=Part('gt',sum([[tuple(b+q for q in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))] for b in range(0,8*28,8)],[]),P('gto',(.93,.94,.92),rough=.10,coat=1)),tongue=Part('gtg',tube_faces(8,10),P('gtm',(.55,.18,.17),rough=.35)))
        w=s.p['teeth'].o;s.first=True;s.pose(0,0);s.objs=[p.o for p in s.p.values()]
    def show(s,on=True,teeth=False):
        for o in s.objs:o.hide_render=not on
        s.p['teeth'].o.hide_render=not(on and teeth)
    def pose(self,x,y,yaw=0,s=1.,neck=0,hy=0,hp=0,hr=0,beak=0,bulge=None,amp=1.,puff=0,wob=0,lid=.42,gaze=(0,0),cheek=0,flap=0,t=0,stretch=0,z=0,roll=0):
        """neck: +leans the neck forward; hy,hp,hr turn the head (deg, hp>0 looks down); beak 0..1; bulge 0..1 is where the lump sits in the neck"""
        G=self;W=rot('z',yaw)@rot('y',roll);O=A([x,y,z],float);tow=lambda V:(V@W.T)*s+O;br=1+.012*math.sin(t*2.3)+.16*puff
        # body, tail to chest
        u=np.linspace(0,1,NB);py=.60-.98*u;pz=.545+.05*np.cos(u*math.pi)*(u<.5)+.03*np.sin(u*2.6)*u-.02*math.sin(t*2.3)*.2
        rx=np.interp(u,[0,.05,.14,.3,.55,.78,.92,.98,1],[.035,.06,.095,.185,.235,.215,.14,.07,.004])*br;rz=np.interp(u,[0,.05,.14,.3,.55,.78,.92,.98,1],[.010,.022,.055,.145,.205,.20,.135,.068,.004])*br
        k=np.ones(5)/5;e=lambda q:np.r_[q[:2],np.convolve(q,k,'valid'),q[-2:]];B=tube(np.c_[0*u,py,pz],e(rx),KB,R2=e(rz));B[:,0]+=.022*wob*np.sin(B[:,1]*16+t*38)*(1-np.abs(B[:,1])/.8);B[:,2]+=.016*wob*np.sin(B[:,1]*19-t*33)
        # neck
        nl=1+.16*stretch;b0=A([0,-.20,.60]);b3=A([0,-.40-.30*neck,(1.075-.20*max(0,neck)**1.4)*nl]);Pn=bez([b0,A([0,-.52-.05*neck,.66]),A([0,-.24-.10*neck,.86*nl]),b3],NN);q=np.linspace(0,1,NN);rn=np.interp(q,[0,.15,.3,.45,.75,1],[.150,.128,.090,.064,.052,.056])
        if bulge is not None:rn=rn+.062*amp*np.exp(-((q-bulge)/.085)**2)
        N=tube(Pn,rn,KN,up=(0,0,1));sway=.02*wob*np.sin(q*9-t*30);N[:,0]+=sway.repeat(KN)
        kn=np.exp(-((np.arange(KN)*2*math.pi/KN-math.pi/2)/.5)**2);c=ss(.17,.21,q+.012*np.sin(np.arange(NN)*0)).repeat(KN)[:,None];cn=A([.60,.53,.44])*(1-c)+A([.011,.010,.010])*c
        # head frame
        H=rot('z',hy)@rot('y',hr)@rot('x',hp);hc=Pn[-1]+A([sway[-1],0,0]);hd=lambda V:V@H.T+hc
        v=np.linspace(0,1,NH);a=v*math.pi;hyy=.075-.225*(1-np.cos(a))/2;hrx=.004+.066*np.sin(a)**.72*(1+.0*v);hrz=.004+.072*np.sin(a)**.75;Hd=tube(np.c_[0*v,hyy,.012+.006*np.sin(a)],hrx,KN,R2=hrz)
        side=np.abs(Hd[:,0])/.066;ck=np.exp(-((Hd[:,1]+.035)/.075)**2)*ss(.2,.8,-(Hd[:,2]-.012)/.05+side*.55)*(1-ss(.7,.95,v).repeat(KN));Hd[:,0]*=1+.75*cheek*np.exp(-((Hd[:,1]+.06)/.06)**2)*(1-ss(.0,.05,Hd[:,2]));wm=ss(.40,.52,np.exp(-((Hd[:,1]-.0)/.055)**2)*ss(-.055,-.015,-Hd[:,2]+.0)*(side>.0));chc=A([.011,.010,.010])*(1-wm[:,None])+A([.72,.70,.65])*wm[:,None]
        # beak, hinge at the front of the head
        v=np.linspace(0,1,12);L=.125;hg=A([0,-.110,-.004]);bw_=np.interp(v,[0,.2,.7,.92,1],[.043,.040,.031,.022,.003]);bh=np.interp(v,[0,.2,.6,.92,1],[.034,.026,.015,.011,.002]);U=tube(np.c_[0*v,-L*v,.014-.012*v-.005*v**3],bw_,16,R2=bh);U[:,2]=np.maximum(U[:,2],-.004);Lw=tube(np.c_[0*v,-L*.95*v,-.012+.004*v],bw_*.92,16,R2=bh*.62);Lw[:,2]=np.minimum(Lw[:,2],-.005)
        up_=rot('x',-14*beak);lo_=rot('x',34*beak);G._bk=(hd,hg,up_,lo_);U=U@up_.T+hg;Lw=Lw@lo_.T+hg;tq=np.linspace(0,1,8);Tg=tube(np.c_[0*tq,-.01-.085*tq,-.004+.008*np.sin(tq*3)],np.interp(tq,[0,.6,1],[.018,.016,.003]),10,R2=np.interp(tq,[0,.6,1],[.006,.005,.001]))@lo_.T+hg
        T=[]
        for top in(1,0):
            for i in range(14):
                f=(i-6.5)/6.5;aa=f*1.42;px=.036*math.sin(aa)*(1.0 if abs(f)<.5 else 1.02);py_=-.030-.088*math.cos(aa)**.8;hh=.019 if top else .016;ax=A([math.cos(aa),math.sin(aa)*.9,0]);ax=nrm(ax);nn=nrm(A([math.sin(aa),-math.cos(aa),0]));w=.0068;sg=-1 if top else 1;o_=A([px,py_,-.001 if top else -.006]);q8=[o_+ax*w*g1+A([0,0,sg*hh*z_])+nn*d_ for d_ in(.004,-.004) for z_ in(0,1) for g1 in(-1,1)];T+=[p@(up_ if top else lo_).T+hg for p in q8]
        # eyes
        E=[];I=[];Pp=[];Ld=[];r_=.0265
        for g in(1,-1):
            c_=A([g*.050,-.062,.044]);d=nrm(A([g*.80,-.75,.05]));d=nrm(rot('z',gaze[0])@rot('x',gaze[1])@d);u_=nrm(A([0,0,1.])-d*d[2]);an=np.linspace(.06,math.pi-.06,12);E.append(tube(c_+d*(np.cos(an)*r_)[:,None],np.sin(an)*r_,18,up=u_));f=lambda R,off:tube(np.stack([c_+d*(math.sqrt(r_**2-(R*v_)**2)+off) for v_ in(1,.8,.45,.02)]),A([1,.8,.45,.02])*R,18,up=u_);I.append(f(.0165,.0005));Pp.append(f(.0095,.0011))
            F_=nrm(A([g*.80,-.75,.05]));up=nrm(A([0,0,1.])-F_*F_[2]);sx=np.cross(F_,up)
            for tp in(1,-1):
                lo=(92-104*lid) if tp>0 else -(62-34*max(0,lid-.5)*1.6);A_=np.radians(np.linspace(lo,178 if tp>0 else -178,10));az=np.linspace(-math.pi*.55,math.pi*.55,14);R_=r_*(1.13 if tp>0 else 1.11);Ld.append(A([c_+R_*(sx*math.sin(b_)+math.cos(b_)*(F_*math.cos(a_)+up*math.sin(a_))) for a_ in A_ for b_ in az]))
        # wings, feet
        Wg=[];lg=[];ft=[]
        for g in(1,-1):
            v=np.linspace(0,1,24);wx=np.interp(v,[0,.1,.35,.7,.92,1],[.004,.020,.045,.055,.040,.004]);wz=np.interp(v,[0,.1,.35,.7,.92,1],[.006,.035,.095,.135,.100,.006]);V=tube(np.c_[g*(.075+.150*np.sin(np.clip(v*1.15,0,1)*math.pi/2))*br,.56-.80*v,.615-.02*np.cos(v*3)],wx,28,R2=wz)
            if flap:fa=math.radians(g*-70*flap);pv=A([g*.16,0,.70]);V=(V-pv)@A([[math.cos(fa),0,math.sin(fa)],[0,1,0],[-math.sin(fa),0,math.cos(fa)]]).T+pv
            V[:,0]+=.012*wob*np.sin(V[:,1]*14+t*36);Wg.append(V);hx=g*.095;lg.append(tube(np.stack([A([hx,.03,.42]),A([hx,.045,.32]),A([hx,.05,.22]),A([hx,.045,.18]),A([hx,.03,.12]),A([hx,.015,.06]),A([hx,.0,.03]),A([hx,-.02,.015])]),[.06,.045,.022,.024,.017,.017,.018,.012],10,up=(0,-1,0)))
            q=A([[hx,.03,.03],[hx-.075,-.12,.004],[hx-.0,-.150,.006],[hx+.075,-.12,.004],[hx+.02,.05,.004]]);ft.append(np.r_[q,q-A([0,0,.012])*A([[1],[1],[1],[1],[0]])])
        q=G.p;q['body'].set(tow(B));q['neck'].set(tow(N),cn);q['head'].set(tow(hd(Hd)),chc);q['wing'].set(tow(np.concatenate(Wg)));q['up'].set(tow(hd(U)));q['lo'].set(tow(hd(Lw)));q['tongue'].set(tow(hd(Tg)));q['teeth'].set(tow(hd(A(T))));q['leg'].set(tow(np.concatenate(lg)));q['foot'].set(tow(np.concatenate(ft)));q['eye'].set(tow(hd(np.concatenate(E))));q['iris'].set(tow(hd(np.concatenate(I))));q['pup'].set(tow(hd(np.concatenate(Pp))));q['lid'].set(tow(hd(np.concatenate(Ld))))
        G.mouth=tow(hd((A([[0,-.085,-.006]])@rot('x',10*beak).T)+hg))[0];G.mdir=nrm(tow(hd(A([[0,-1.,-.12],[0,0,0]])@rot('x',10*beak).T))@A([[1.],[-1.]]).ravel()) if False else nrm((W@H@rot('x',10*beak)@A([0,-1.,-.10])));G.head=tow(hc[None]-A([0,0,-.01]))[0];G.eyes=tow(hd(A([[0,-.06,.03]])))[0]
