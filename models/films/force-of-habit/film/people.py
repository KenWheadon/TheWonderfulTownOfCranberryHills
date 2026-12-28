from cast import *
W_=dict(caucasian=1,african=0,asian=0)
BAK=who('bak',dict(gender=.05,age=.68,muscle=.45,weight=.78,race=dict(caucasian=.8,african=.1,asian=.1)),{'donitz_monk_robe':dict(tint=(.75,.85,1.),gain=2.6,rough=.9,sheen=.3),'eyebrow006':{}},'skin_middleage_caucasian_female.jpg',(.95,.80,.72),'grey',dict(noseSize=.3,cheekbones=.4,chinWidth=.4))
MAN=who('man',dict(gender=1,age=.62,muscle=.4,weight=.62,race=dict(caucasian=.6,african=.4,asian=0)),{'rehmanpolanski_viking_tunic':dict(gain=2.0,tint=(.9,.85,.7)),'rehmanpolanski_viking_pants':{},'rehmanpolanski_viking_boots':{},'eyebrow010':{},'rehmanpolanski_moustache_viking':dict(gain=.8)},'skin_middleage_caucasian_male.jpg',(.92,.76,.66),'brown',dict(earSize=.8,earWing=.8,noseSize=.5,headLength=.4))
MOM=who('mom',dict(gender=.0,age=.42,muscle=.45,weight=.45,race=dict(caucasian=.4,african=.6,asian=0)),{'donitz_monk_robe':dict(tint=(.62,.95,.62),gain=1.8,rough=.9,sheen=.3),'eyebrow006':{},'braid01':dict(gain=.8)},'skin_young_african_female.jpg',(.95,.86,.80),'brown',dict(eyeSize=.2,lips=.3))
KIN=who('kin',dict(gender=1,age=.92,muscle=.4,weight=.86,race=W_),{'donitz_monk_robe':dict(tint=(1.,.10,.12),gain=2.6,rough=.8,sheen=.5),'eyebrow010':dict(gain=2.8),'rehmanpolanski_beard_viking':dict(gain=2.3,tint=(1,.98,.95)),'rehmanpolanski_moustache_viking':dict(gain=2.4),'rehmanpolanski_viking_boots':{},'short02':dict(gain=2.8)},'skin_old_caucasian_male.jpg',(.97,.84,.78),'lightblue',dict(noseSize=.6,noseWidth=.4,earSize=.5))
def hz(h):return h.head['neck_01'].z,h.head['head'].z
# baker's cap
c,rx,ry=crownpt(BAK);lin=P('linen',(.80,.76,.68),rough=.95);a=np.arange(60)*2*math.pi/60
def capmesh(n,c,rx,ry):
    pr=[(1.16,-.085),(1.05,-.075),(1.10,-.055),(1.30,-.01),(1.28,.045),(1.0,.085),(.5,.105),(.01,.11)];V=np.concatenate([np.c_[rx*q*(1+.035*np.sin(a*15)*(k<5))*np.cos(a),ry*q*(1+.035*np.sin(a*15)*(k<5))*np.sin(a),np.full(60,z)+(.006*np.sin(a*15) if k<2 else 0)] for k,(q,z) in enumerate(pr)]);return mesh(n,V,tube_faces(8,60,cap=False),lin,True)
CAPB=Prop([capmesh('capb',c,rx,ry)]);wear(BAK,CAPB,'head',MM(c+A([0,.014,-.008]),rot('x',-10)))
APR=None
# hat for the man, sized to his head
c2,rx2,ry2=crownpt(MAN);HAT=hat();HATM=MM(c2+A([0,.005,-.075]),rot('x',-4),max(rx2,ry2)*1.06/.103)
# king's crown and ermine collar
c3,rx3,ry3=crownpt(KIN);CRN=crown();CRM_=MM(c3+A([0,.0,-.045]),rot('x',-6),max(rx3,ry3)*1.02/.092);nk=KIN.head['neck_01']
er=noisy('erm2',(.80,.76,.70),(.88,.85,.80),40,.95,bump=.6);u=np.linspace(0,1,9);k_=np.arange(48)*2*math.pi/48;EV=np.concatenate([np.c_[(.095+.175*q)*np.cos(k_),nk.y+.012+(.085+.105*q)*np.sin(k_),np.full(48,nk.z+.035-.085*q-.07*q*q)+.0] for q in u]+[np.c_[.255*np.cos(k_),nk.y+.012+.175*np.sin(k_),np.full(48,nk.z-.140)]]);EO=mesh('ermine',EV,tube_faces(10,48,cap=False),er,True);dots=[]
for i in range(26):
    t=i/26*2*math.pi+.1;q=.45+.35*(i%2);x_,y_,z_=(.095+.175*q)*math.cos(t),nk.y+.012+(.085+.105*q)*math.sin(t),nk.z+.035-.085*q-.07*q*q;d=ball('dt',P('dtm',(.01,.01,.01),rough=.9) if 'dtm' not in bpy.data.materials else bpy.data.materials['dtm'],1,(x_*1.015,nk.y+.012+(y_-nk.y-.012)*1.02,z_+.002),10);d.scale=(.007,.007,.016);dots.append(d)
bpy.context.view_layer.update();ERM=Prop([EO]+dots);wear(KIN,ERM,'spine_03',Matrix.Identity(4))
# ---- the baby: a swaddled bundle with a round head, faces -Y
def _skin():
    m=colmat('bskin',.45,bump=0);b_=m.node_tree.nodes['Principled BSDF'];b_.inputs['Subsurface Weight'].default_value=.15;b_.inputs['Subsurface Radius'].default_value=(1,.35,.2);b_.inputs['Subsurface Scale'].default_value=.008;b_.inputs['Sheen Weight'].default_value=.1;b_.inputs['Specular IOR Level'].default_value=.4;return m
class Baby:
    def __init__(s):
        s.p=p={};C=A([(0,.012,.030),(0,.0,.012),(.045,-.030,-.032),(-.045,-.030,-.032),(0,-.030,-.052),(0,-.078,-.040),(0,-.098,-.012),(.105,.012,-.004),(-.105,.012,-.004),(.108,.018,-.018),(-.108,.018,-.018)]);R_=A([.084,.080,.046,.046,.040,.030,.0105,.016,.016,.012,.012])
        c=Cream('bhead');c.set(C,R_,h=.0055);o=c.o;o.data.materials.clear();o.data.materials.append(_skin());V=A([v.co[:] for v in o.data.vertices]);g=lambda x,z,w:np.exp(-(((np.abs(V[:,0])-x)**2+(V[:,2]-z)**2)/w**2))*(V[:,1]<-.02)
        k=np.clip(g(.058,-.030,.030)*.75+np.exp(-((V[:,0]**2+(V[:,2]+.012)**2)/.013**2))*(V[:,1]<-.08)*.45,0,1)[:,None];col=A([.72,.43,.31])*(1-k)+A([.72,.24,.17])*k;a=o.data.attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[col,np.ones(len(V))].astype(np.float32).ravel());s.V=V
        o.modifiers.new('sm','SMOOTH').iterations=3
        cap=o.copy();cap.data=o.data.copy();link(cap)       # bonnet follows the skull
        el=np.linspace(-90,28,16);na=40;q=[]
        for i_ in el:
            for j_ in range(na):t=j_/na*2*math.pi;e=math.radians(i_);d=A([math.cos(e)*math.cos(t),-math.sin(e),math.cos(e)*math.sin(t)]);q.append(A([0,.004,.012])+d*A([.122,.118,.118]))
        bpy.data.objects.remove(cap);BO=mesh('bonnet',q,tube_faces(16,na,cap=False),lin,True);rim=A(q[-na:]);rc=A([0,rim[0,1],.012]);jj=np.arange(na);fr=[]
        for g_ in np.linspace(0,2*math.pi,8,endpoint=False):rad=(rim-rc);rad/=np.linalg.norm(rad,axis=1)[:,None];fr.append(rim+rad*(.004+.014*math.cos(g_)+.003*np.sin(jj*math.pi))[:,None]*1.0+A([0,-1,0])*(.008*math.sin(g_)))
        RM=mesh('bonr',np.concatenate(fr),[(i*na+j,i*na+(j+1)%na,((i+1)%8)*na+(j+1)%na,((i+1)%8)*na+j) for i in range(8) for j in range(na)],lin,True)
        curl=mesh('curl',tube(curve([(0,-.070,.098),(.004,-.090,.086),(.012,-.099,.070),(.004,-.103,.058),(-.006,-.102,.066)],16),np.linspace(.006,.001,16),8),tube_faces(16,8),P('bhair',(.09,.045,.02),rough=.6),True)
        s.head=Prop([o,BO,RM,curl]);sw=noisy('swad',(.36,.50,.52),(.44,.58,.58),18,.95,bump=.35);u=np.linspace(0,1,30);n=40;ka=np.arange(n)*2*math.pi/n;SR=interp(u,[0,.10,.28,.55,.85,.97,1],[.055,.102,.122,.108,.070,.040,.004]);wr=(ka/(2*math.pi)*1.0+u[:,None]*2.6)%1
        V=np.concatenate([np.c_[SR[i]*np.cos(ka)*(1+.09*wr[i]**2),SR[i]*.92*np.sin(ka)*(1+.09*wr[i]**2),np.full(n,.20-.42*u[i])] for i in range(30)]);SW=mesh('swad',V,tube_faces(30,n),sw,True);bow=[]
        rb=P('ribm',(.50,.03,.04),rough=.6)
        for q_ in(-1,1):bow.append(mesh('bw',tube(curve([(0,-.112,.150),(q_*.03,-.122,.168),(q_*.055,-.120,.152),(q_*.03,-.120,.140),(0,-.112,.148)],16),.004+0*np.arange(16.),8,R2=.010+0*np.arange(16.)),tube_faces(16,8),rb,True))
        bow.append(ball('bk',rb,.011,(0,-.118,.149),12));s.body=Prop([SW]+bow)
        lf=lambda b:[(b+i*24+j,b+i*24+(j+1)%24,b+(i+1)*24+(j+1)%24,b+(i+1)*24+j) for i in range(8) for j in range(24)];dk=lambda b:[(b+i*24+j,b+i*24+(j+1)%24,b+(i+1)*24+(j+1)%24,b+(i+1)*24+j) for i in range(3) for j in range(24)]
        p['eye']=Part('bey',tube_faces(14,20)+tube_faces(14,20,b=280),P('beym',(.80,.77,.72),rough=.06,coat=1));p['iris']=Part('bir',dk(0)+dk(96),P('birm',(.10,.045,.016),rough=.08,coat=1));p['pup']=Part('bpu',dk(0)+dk(96),P('bpum',(.003,.003,.003),rough=.05,coat=1));p['lid']=Part('bld',sum([lf(i*216) for i in range(4)],[]),P('bldm',(.66,.38,.27),rough=.5))
        p['brow']=Part('bbr',tube_faces(7,8)+tube_faces(7,8,b=56),P('bbrm',(.20,.11,.06),rough=.9));p['mo']=Part('bmo',tube_faces(14,20),P('bmom',(.13,.015,.018),rough=.4));p['lip']=Part('blp',tube_faces(40,8,cap=False)+[(312+j,312+(j+1)%8,(j+1)%8,j) for j in range(8)],P('blpm',(.62,.23,.19),rough=.35));p['tg']=Part('btg',tube_faces(14,20),P('btgm',(.62,.20,.20),rough=.3));p['th']=Part('bth',tube_faces(14,20),P('bthm',(.85,.82,.74),rough=.2))
        s.W=np.eye(3);s.O=np.zeros(3);s.pose();s.show(False)
    def show(s,on=True):s.head.show(on);s.body.show(on);[setattr(q.o,'hide_render',not on) for q in s.p.values() if q.o]
    def pose(s,p=(0,0,0),W=np.eye(3),mouth=0,smile=.5,lid=.2,gaze=(0,0),look=(0,0),brow=0,roll=0,sc=1.):
        """p centre of the bundle; look (yaw,pitch) of the head, pitch>0 down"""
        W=np.asarray(W,float);p=A(p,float);s.show(True);s.body.at(MM(p,W,sc));H=rot('z',look[0])@rot('x',look[1])@rot('y',roll);hc=A([0,-.012,.262]);WH=W@H;s.eyes=p+W@hc*sc;s.head.at(MM(p+W@hc*sc,WH,sc));put=lambda k,V:s.p[k].set((V@WH.T)*sc+s.eyes)
        r=.0225;EY=[];IR=[];PU=[];LD=[];BR=[]
        for i,sd in enumerate((1,-1)):
            c=A([sd*.040,-.079,.010]);EY.append(SPH*r+c);g=rot('z',np.clip(gaze[0]+sd*5,-32,32))@rot('x',np.clip(gaze[1],-28,28));Bz=basis(g@A([0,-1,0]),(1,0,0));a=np.arange(24)*2*math.pi/24;d=lambda R0,h:np.concatenate([np.c_[q_*np.cos(a),q_*np.sin(a),np.full(24,math.sqrt(max(0,(r*h)**2-q_*q_)))]@Bz.T+c for q_ in np.linspace(R0,.0001,4)]);IR.append(d(.0150,1.02));PU.append(d(.0088,1.04))
            l=min(1,lid)
            for k in(0,1):an=min(30,-58+118*l*.72) if k==0 else -46+66*max(0,l-.25)+10*smile;pz=rot('z',sd*8)@rot('y',-brow*14*sd)@rot('x',an if k==0 else 180-an)@A([0,0,1]);LD.append(HM*r*1.075@basis(pz,(1,.01,.02)).T+c)
            w=np.linspace(0,1,7);BR.append(tube(np.c_[c[0]+(w-.5)*.034,-.100+.012*np.abs(w-.5)*2,.052-.012*max(0,l-.2)+.008*np.sin(w*math.pi)+(w-.5)*brow*.018*sd],[.001,.003,.0036,.004,.0036,.003,.001],8,up=(0,-1,0)))
        for k,v in(('eye',EY),('iris',IR),('pup',PU),('lid',LD),('brow',BR)):put(k,np.concatenate(v))
        w_=.020+.008*smile+.004*mouth;h=.0012+.021*mouth;mz=-.046-.006*mouth;cu=lambda x:.010*smile*(x/w_)**2;fy=lambda x,z:-.1085+3.2*x*x+.9*(z-mz)**2*6;a=np.arange(40)*2*math.pi/40;X=w_*np.cos(a);Z=h*np.sin(a);put('lip',tube(np.c_[X,fy(X,mz+Z)-.0035,mz+Z+cu(X)],np.full(40,.0040),8,up=(0,-1,0)))
        E=SPH*[w_,.007,h+.0015];put('mo',np.c_[E[:,0],E[:,1]+fy(E[:,0],mz+E[:,2])+.0035,mz+E[:,2]+cu(E[:,0])]);k=max(.02,min(1,mouth*1.6));E=SPH*[w_*.62*k,.007*k,h*.5];put('tg',np.c_[E[:,0],E[:,1]+fy(E[:,0],mz)+.0005+.004*(1-k),mz-h*.52+E[:,2]+cu(E[:,0])]);k=1. if mouth>.12 else .01;E=SPH*A([.0036,.003,.0046])*k;put('th',np.c_[E[:,0]+.004,E[:,1]+fy(0,mz)+.001,mz+h*.86+E[:,2]])
BABY=Baby()
def baby(p,W=np.eye(3),show=True,**k):
    if show:BABY.pose(p,W,**k)
    else:BABY.show(False)
# cradle basket
wk=noisy('wick',(.20,.115,.05),(.34,.21,.10),20,.85,(1,1,5),.8);CR=[]
n=40;a=np.arange(n)*2*math.pi/n;pr=[(.80,0),(.92,.10),(1.0,.22),(1.04,.24),(1.0,.25),(.93,.22),(.84,.05),(.01,.04)];CV=np.concatenate([np.c_[.40*q*np.cos(a),.21*q*np.sin(a),np.full(n,z)+.0] for q,z in pr]);CR.append(mesh('crb',CV,tube_faces(8,n,cap=False),wk,True));CR.append(box('crs',-.42,.42,-.02,.02,-.5,-.46,wood2));bl_=P('blk',(.62,.58,.50),rough=.95)
CR.append(mesh('blkt',np.concatenate([np.c_[.36*q*np.cos(a),.175*q*np.sin(a),np.full(n,.10+.06*(1-q*q))+.012*np.sin(a*5+q*9)] for q in(1,.75,.5,.25,.01)]),tube_faces(5,n,cap=False),bl_,True))
for x_ in(-.3,.3):
    for y_ in(-1,1):o=box('crl',x_-.022,x_+.022,-.022,.022,-.62,.03,wood2);o.location=(0,.17*y_,0);o.rotation_euler=(math.radians(9*y_),0,0);CR.append(o)
bpy.context.view_layer.update();CRAD=Prop(CR)
