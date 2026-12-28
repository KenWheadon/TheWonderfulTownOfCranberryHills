"""Firefighters, clipboard, notice paper, hose and fire engine for "Final Form". Needs cast.py (Actor) and props.py.

    from crew import *
    CR=crew()                     # dict: 'old' (chief, white helmet, moustache), 'young' (hopeful, yellow helmet), 'third' (yellow helmet)
    F=CR['old'];F.show(True);F.put(x,y,yaw,look=(yaw,pitch),lean=..);F.sides() or F.hold('r',point,d=...) ...
    F.done(t,'c0_01',offset, seed=1, face=dict(browDown=.3))   # last call each frame: pose, lip sync, helmet
    F.done(..., helmet=False) hides the helmet (scene 12, he takes it off): then HEL=F.helmet ; F.helmet_at(Matrix)
    clip=Clipboard(); F.clip(clip, up=0..1)     # chief holds it in his left hand against the forearm; up=1 reading height
    hose=Hose(); hose.path([points...], a=0, b=1)  # points from the engine to the nozzle; a..b is the part that still exists ; hose.nozzle(point, dir)
    F2.aimhose(hose, point, dir, tail=[points...])  # both hands on the nozzle
    EN=Engine(); EN.at(x,y,yaw,z=0); EN.lights(t,on=True)   # 7.6 m long along its x axis, cab at +x, 2.4 wide, 3.0 high, origin on the road under its middle
Everything starts hidden. pass_index stays 0.
"""
from props import *
import numpy as np
BUFF=(.34,.235,.115);SILV=(.62,.63,.60);LIME=(.52,.68,.06)
def _wire(nt):return nt.links.new
def turnmat(name,c,bands,arm=None,ab=(),front=None,knee=None):
    """turnout cloth. bands: heights of reflective strips in rest metres; arm=(ax,az) direction of the sleeve with strips at ab"""
    m=noise_mat(name,tuple(x*.80 for x in c),c,9,.88,.35);nt=m.node_tree;L=_wire(nt);b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='rest';sp=nt.nodes.new('ShaderNodeSeparateXYZ');L(at.outputs['Vector'],sp.inputs[0])
    def M(op,a,b_=None,c_=None):
        n=nt.nodes.new('ShaderNodeMath');n.operation=op
        for i,v in enumerate((a,b_,c_)):
            if v is None:continue
            if not hasattr(v,"links"):n.inputs[i].default_value=float(v)
            else:L(v,n.inputs[i])
        return n.outputs[0]
    ax=M('ABSOLUTE',sp.outputs['X']);z=sp.outputs['Z'];tot=None;inn=None
    if arm:s=M('ADD',M('MULTIPLY',ax,arm[0]),M('MULTIPLY',z,arm[1]));isarm=M('GREATER_THAN',ax,arm[2])
    def band(v,z0,w):return M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',v,z0)),w)
    for z0 in bands:
        for w in(.036,.017):
            q=band(z,z0,w)
            if arm:q=M('MULTIPLY',q,M('SUBTRACT',1.,isarm))
            if w>.03:tot=q if tot is None else M('MAXIMUM',tot,q)
            else:inn=q if inn is None else M('MAXIMUM',inn,q)
    for z0 in ab:
        for w in(.030,.014):
            q=M('MULTIPLY',band(s,z0,w),isarm)
            if w>.02:tot=M('MAXIMUM',tot,q)
            else:inn=M('MAXIMUM',inn,q)
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';L(tot,x.inputs[0]);L(src,x.inputs[6]);x.inputs[7].default_value=(*[v*.62 for v in LIME],1)
    y=nt.nodes.new('ShaderNodeMix');y.data_type='RGBA';L(inn,y.inputs[0]);L(x.outputs[2],y.inputs[6]);y.inputs[7].default_value=(*SILV,1);out=y.outputs[2]
    # folds
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.4;L(at.outputs['Vector'],n.inputs['Vector']);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.035;L(n.outputs['Fac'],u.inputs['Height']);old=b.inputs['Normal'].links[0].from_socket;L(old,u.inputs['Normal']);L(u.outputs[0],b.inputs['Normal'])
    def over(mask,c,k=1.):
        nonlocal out
        x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';L(M('MULTIPLY',mask,k),x.inputs[0]);L(out,x.inputs[6]);x.inputs[7].default_value=(*c,1);out=x.outputs[2]
    if front:
        yc,z0,z1,cuff=front;X_=sp.outputs['X'];fr=M('LESS_THAN',sp.outputs['Y'],yc);al=lambda *q:__import__('functools').reduce(lambda a,b_:M('MULTIPLY',a,b_),q);bx=lambda v,c,w:M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',v,c)),w);body=M('LESS_THAN',ax,.20);dk=(.035,.026,.016);blk=(.022,.022,.024)
        over(al(fr,bx(X_,.034,.0022)),dk,.85);over(al(fr,bx(X_,-.034,.0016)),dk,.6)
        for i in range(4):zc=z0+.17+i*(z1-z0-.24)/3.6;over(al(fr,bx(X_,.0,.030),bx(z,zc,.0095)),blk);over(al(fr,bx(X_,.022,.012),bx(z,zc,.0135)),(.30,.29,.27))
        zp=z0+.215;o_=al(fr,bx(ax,.118,.064),bx(z,zp,.088));i_=al(fr,bx(ax,.118,.0615),bx(z,zp,.0855));over(M('SUBTRACT',o_,i_),dk,.85);over(al(fr,bx(ax,.118,.064),bx(z,zp+.040,.0020)),dk,.85)
        over(M('MULTIPLY',M('GREATER_THAN',z,z1+.055),body),blk);over(M('MULTIPLY',M('GREATER_THAN',s,cuff),isarm),blk)
    elif arm is None and knee:over(M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',z,knee[0])),.10),M('LESS_THAN',sp.outputs['Y'],knee[1])),(.06,.045,.03),.8)
    L(out,b.inputs['Base Color']);return m
class Fire(Actor):
    def __init__(s,name,body,face,items,skin,hel,eyes='brown'):
        s.zz={}
        P=morph(body,face);V=cv(P);jt=lambda n:V[rig['cubes'][[b for b in rig['bones'] if b['name']==n][0]['head']['cube']]].mean(0) if 'cube' in [b for b in rig['bones'] if b['name']==n][0]['head'] else V[[b for b in rig['bones'] if b['name']==n][0]['head']['mean']].mean(0)
        nk_=jt('neck_01');sh=jt('upperarm_l');wr=jt('hand_l');pv=jt('pelvis');th=jt('thigh_l');an=jt('foot_l');ad=(wr-sh)/np.linalg.norm(wr-sh);wp=float(wr@ad);s.J=dict(nk=nk_,sh=sh,wr=wr,pv=pv,an=an)
        def arms(v):return abs(v[:,0])*ad[0]+(v[:,1])*ad[1]+v[:,2]*ad[2]
        cutb=lambda v:(v[:,2]>nk_[2]-.01)&(abs(v[:,0])<.13)|((arms(v)>wp-.035)&(abs(v[:,0])>.3))
        def cloth(h):
            src=B['source'].astype(int);T=src[B['indices'].reshape(-1,3).astype(int)];V=h.V;out=[]
            N_=np.zeros_like(V);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
            for k in range(3):np.add.at(N_,T[:,k],fn)
            N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-12
            def shell(nm,keep,clamp,off,it,m):
                tr=T[keep[T].any(1)];u=np.unique(tr);rm=np.full(len(V),-1);rm[u]=range(len(u));f=rm[tr];p=V[u].copy();n=N_[u]
                e=np.unique(np.sort(np.vstack([f[:,:2],f[:,1:],f[:,[0,2]]]),1),axis=0);dg=np.zeros(len(u));np.add.at(dg,e.ravel(),1);q=p+n*off(p)[:,None]
                for _ in range(it):
                    a=np.zeros_like(q);np.add.at(a,e[:,0],q[e[:,1]]);np.add.at(a,e[:,1],q[e[:,0]]);q=q*.45+a/dg[:,None]*.55
                q=q+n*.004;q=clamp(q);d=q-V[u];o=np.stack([d[:,0],d[:,2],-d[:,1]],1)*10
                s.zz[nm]=q;return(nm,np.stack([u]*3,1),np.tile([1.,0,0],(len(u),1)),o,f,None,m)
            hem=pv[2]-.12;isa=lambda p:sm(.0,.10,arms(p)-float(sh@ad)-.02)*(abs(p[:,0])>.16)
            jm=turnmat(name+'coat',BUFF,(hem+.075,nk_[2]-.20),(ad[0],ad[2],float(sh[0])+.075),(wp-ad[1]*wr[1]-.085,),front=(pv[1]-.03,hem,nk_[2]-.05,wp-ad[1]*wr[1]-.032))
            kj=((V[:,2]>hem)&(V[:,2]<nk_[2]+.035)&(abs(V[:,0])<sh[0]+.03))|((abs(V[:,0])>sh[0]-.02)&(V[:,2]>hem-.3)&(arms(V)<wp-.012)&(arms(V)>float(sh@ad)-.12))
            def cj(p):
                a=arms(p);w=(a>wp-.012)&(abs(p[:,0])>.3);d=np.where(w,a-(wp-.012),0);p=p.copy();p[:,0]-=np.sign(p[:,0])*ad[0]*d;p[:,1]-=ad[1]*d;p[:,2]-=ad[2]*d;t_=abs(p[:,0])<sh[0]+.03;p[:,2]=np.where(t_&(p[:,2]<hem),hem,p[:,2]);p[:,2]=np.minimum(p[:,2],nk_[2]+.040);k=t_*sm(pv[2]+.12,hem,p[:,2]);k=np.nan_to_num(k);p[:,0]*=1+.05*k;p[:,1]=pv[1]+(p[:,1]-pv[1])*(1+.08*k);return p
            def oj(p):a=isa(p);nkk=sm(nk_[2]-.06,nk_[2]+.03,p[:,2])*(abs(p[:,0])<.12);return (.030*(1-a)+.021*a)*(1-nkk)+.020*nkk
            out.append(shell('coat',kj,cj,oj,7,jm))
            tm=turnmat(name+'trou',BUFF,(an[2]+.17,),knee=((pv[2]+an[2])/2+.0,an[1]-.02));kt=(V[:,2]<pv[2]+.02)&(V[:,2]>an[2]-.01)&(abs(V[:,0])<.30)
            hand=(arms(V)>float(sh@ad)+.1)&(abs(V[:,0])>sh[0]+.05);kt&=~hand
            def ct(p):p=p.copy();p[:,2]=np.clip(p[:,2],an[2]-.01,pv[2]+.03);k=1-sm(an[2],an[2]+.30,p[:,2]);cx=np.sign(p[:,0])*an[0];p[:,0]=cx+(p[:,0]-cx)*(1+.30*k);p[:,1]=an[1]+(p[:,1]-an[1])*(1+.25*k);return p
            out.append(shell('trou',kt,ct,lambda p:np.full(len(p),.016),6,tm));return out
        super().__init__(name,body,face,{'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'teeth_front':{},'tongue01':{},'toigo_ankle_boots_male':dict(tint=(.10,.10,.105),rough=.35,coat=.2),**items},skin=skin,eyes=eyes,bodycut=cutb,extra=cloth);s.init()
        for nm,q in s.zz.items():
            me=s.objs[nm].data;a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',q.astype(np.float32).ravel());d=s.objs[nm].modifiers.new('s','SOLIDIFY');d.thickness=.006;d.offset=-1
        # coat front: storm flap and clasps, stuck to the chest bone
        s.xt=[];s.rg=[];q=s.zz['coat'];mid=abs(q[:,0])<.03;dk=mat(name+'clasp',color=(.05,.05,.05),rough=.4,metal=.6);z0,z1=pv[2]-.10,nk_[2]-.06
        zs=np.linspace(z0,z1,16);yf=np.array([min([1]+[p[1] for p in q[mid] if abs(p[2]-z)<.035]) for z in zs]);
        for i in range(16):
            if yf[i]>.9:yf[i]=yf[i-1] if i else -.13
        # radio mic and name tape
        s.helmet=helmet(hel);top=V[np.unique(B['source'])];top=top[(abs(top[:,0])<.04)&(top[:,2]>nk_[2]+.1)];hz=top[:,2].max();hy=(top[top[:,2]>hz-.10][:,1].min()+top[top[:,2]>hz-.10][:,1].max())/2
        s.hrest=Matrix.Translation((0,hy+.012,hz-.064))@Matrix.Rotation(math.radians(-7),4,'X')@Matrix.Diagonal((.93,.93,.90,1));s.htop=hz;s.show(False)
    def show(s,on=True):
        super().show(on)
        for o in s.helmet:o.hide_render=not on
    def helmet_at(s,M):
        for o in s.helmet:o.matrix_world=M;o.hide_render=False
    def done(s,t=0,say=None,off=0,seed=0,face={},helmet=True):
        s.apply(talkface(say,t,off,seed,**face))
        if helmet:s.helmet_at(s.arm.matrix_world@Matrix.Translation(s.pos('head'))@s.glob('head').to_4x4()@Matrix.Translation(-s.head['head'])@s.hrest)
        else:
            for o in s.helmet:o.hide_render=True
    def loc(s,x,y,z):
        """a point in his own frame (x to his left, y backwards, z up from the floor) as world"""
        return s.arm.matrix_world@Vector((x,y,z+s.floor))
    def clip(s,c,up=0.,k='l',tilt=0):
        """clipboard on the left forearm; call after put()"""
        p=s.loc(.10,-.33-.03*up,1.10+.16*up);R_=s.arm.matrix_world.to_3x3();n=(R_@Vector((-.10,.62-.1*up,.78))).normalized();M=frame(p,n)
        M=M@Matrix.Rotation(math.radians(180+tilt),4,'Z') if 0 else M@Matrix.Rotation(math.radians(tilt),4,'Z');c.at(M);e=M@Vector((.085,-.135,-.008));s.hand(k,e+R_@Vector((.055,.075,-.035)),d=R_@Vector((-.60,-.62,.22)),tw=-150,curl=26,thumb=20,pole=(.75,.5,-.8));return M
    def aimhose(s,h,p,d,tail,a=0,b=1):
        """nozzle at world p pointing along d, both hands on it, hose running back through the tail points (engine end first)"""
        p=Vector(p);d=Vector(d).normalized();h.nozzle(p,d);h.path(list(tail)+[p-d*.75,p-d*.42,p-d*.20,p-d*.10],a,b)
        s.hold('r',p-d*.16,d=(d+Vector((0,0,-.3))),curl=55,thumb=30,pole=(-1,.6,-.7));s.hold('l',p-d*.42+Vector((0,0,.0)),d=(d+Vector((0,0,-.3))),curl=55,thumb=30,pole=(1,.6,-.7))
_hm={}
def helmet(col):
    """traditional fire helmet, origin at the middle of its rim, faces -y"""
    if not _hm:_hm['brass']=mat('hbrass',color=(.75,.50,.16),rough=.3,metal=1);_hm['dark']=mat('hdark',color=(.03,.03,.03),rough=.6)
    im=Image.new('RGB',(256,320),(26,22,20));d=ImageDraw.Draw(im);d.text((128,70),'BUREAU',font=font(46),fill=(228,205,150),anchor='mm');d.text((128,170),'9',font=font(150),fill=(240,228,200),anchor='mm');d.text((128,276),'FIRE',font=font(56),fill=(228,205,150),anchor='mm');im.save(TX+'hshield.png') if not os.environ.get('NOTEX') or not os.path.exists(TX+'hshield.png') else None
    m=mat('hel'+str(col),color=col,rough=.34,coat=.5,bump=.15,bumpscale=60);n=64;A_,B_=.114,.138;vs=[];pr=[(1.0,.0),(1.0,.020),(.985,.045),(.93,.078),(.80,.108),(.58,.128),(.30,.138),(.02,.141)]
    for r,z in pr:
        for i in range(n):
            a=2*math.pi*i/n;rib=1+.020*max(0,math.cos(a*8))**6*(z>.01)*(r>.1);vs.append((A_*r*math.cos(a)*rib,B_*r*math.sin(a)*rib,z*(1+.03*max(0,math.cos(a*8))**6)))
    dome=new('helm',vs,[f for f in gridf(len(pr),n,True)]+[tuple((len(pr)-1)*n+i for i in range(n))],m,True)
    vs=[];nr=7
    for k in range(nr):
        q=k/(nr-1)
        for i in range(n):
            a=2*math.pi*i/n;bk=max(0,math.sin(a));fr=max(0,-math.sin(a));w=.026+.075*bk**1.6+.020*fr;r=1+0*q;x=A_*math.cos(a);y=B_*math.sin(a);nx,ny=math.cos(a),math.sin(a);vs.append((x+nx*w*q,y+ny*w*q,.012-.018*q*q-.030*q*q*bk**1.5+.004*math.sin(q*math.pi)))
    brim=new('hbrim',vs,gridf(nr,n,True),m,True);brim.modifiers.new('s','SOLIDIFY').thickness=.005
    vs=[(sx*.0045*(1-.3*abs(q)),-B_*.98*math.cos(math.radians(a))*1.0,(.141*math.sin(math.radians(a))**.75 if a<=90 else .141*math.sin(math.radians(180-a))**.75)+h) for a in np.linspace(12,168,27) for q in(0,) for sx,h in((-1,-.004),(-1,.009),(1,.009),(1,-.004))]
    comb=new('hcomb',vs,gridf(27,4,True),m)
    band=new('hband',[(A_*1.012*math.cos(2*math.pi*i/n),B_*1.012*math.sin(2*math.pi*i/n),z) for z in(.016,.030) for i in range(n)],gridf(2,n,True),_hm['dark'],True)
    sm_=mat('hsh',TX+'hshield.png',rough=.5);w=.041;sh=[(-w,0),(w,0),(w*1.12,.06),(w*.86,.098),(0,.108),(-w*.86,.098),(-w*1.12,.06)];y=lambda z:-B_-.007+.10*z*z*3
    f=new('hshield',[(x,y(z)-.004,z+.012) for x,z in sh],[tuple(range(7))],sm_,uv=[(.5+x/(2.3*w),.02+z/.112) for x,z in sh]);f.modifiers.new('s','SOLIDIFY').thickness=.004
    return [dome,brim,comb,band,f]
class Clipboard:
    """0.23 x 0.32, local z is the face normal, local y its top"""
    def __init__(s):
        if not (os.environ.get('NOTEX') and os.path.exists(TX+'notice.png')):noticetex()
        br=noise_mat('cbrown',(.20,.10,.045),(.27,.145,.07),30,.55,.1);s.b=box('cbd',-.115,.115,-.16,.16,-.005,0,br,.002);st=mat('cbst',color=(.6,.6,.62),rough=.25,metal=1)
        c=box('cbc',-.055,.055,.128,.158,.001,.010,st,.003);c2=box('cbk',-.030,.030,.150,.172,.001,.016,st,.004);p=quad('cbp',[(-.105,-.150,.0012),(.105,-.150,.0012),(.105,.147,.0012),(-.105,.147,.0012)],mat('notice',TX+'notice.png',rough=.85))
        s.ob=[s.b,c,c2,p]
        for o in s.ob[1:]:o.parent=s.b
        s.show(False)
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
    def at(s,M):s.show(True);s.b.matrix_world=M
def noticetex():
    im=Image.new('RGB',(700,990),(238,234,222));d=ImageDraw.Draw(im);d.rectangle((40,40,660,170),fill=(28,28,30));d.text((350,105),'FINAL NOTICE',font=font(74),fill=(240,236,226),anchor='mm');d.text((350,225),'BUREAU OF FORMS / FIRE DEPT.',font=font(30),fill=(40,40,42),anchor='mm');q=random.Random(8)
    d.text((350,320),'YOU ARE REQUIRED TO FILE',font=font(36),fill=(30,30,30),anchor='mm');d.text((350,400),'FORM 9',font=font(92),fill=(160,30,20),anchor='mm');d.text((350,475),'THE FINAL FORM',font=font(40),fill=(30,30,30),anchor='mm');d.text((350,560),'BY 5:00 PM TODAY',font=font(50),fill=(30,30,30),anchor='mm')
    for i in range(8):
        y=640+i*34;x=70
        while x<600:w=q.randint(20,90);d.rectangle((x,y,min(630,x+w),y+9),fill=(130,130,132));x+=w+13
    d.text((350,945),'OR ELSE',font=font(34),fill=(30,30,30),anchor='mm');im.save(TX+'notice.png')
class Hose:
    K=14;NP=140
    def __init__(s,r=.030):
        cv_=noise_mat('hosec',(.62,.55,.40),(.72,.66,.50),60,.9,.8);br=mat('hosebr',color=(.75,.50,.16),rough=.28,metal=1);bk=mat('hosebk',color=(.025,.025,.028),rough=.5);s.r=r
        s.o=newm('hose',np.zeros((s.NP*s.K,3)),gridf(s.NP,s.K,True)+[tuple(range(s.K))[::-1],tuple((s.NP-1)*s.K+i for i in range(s.K))],cv_)
        b=MB();b.lathe([(0,-.24),(.036,-.24),(.036,-.16),(.028,-.155)],0);b.lathe([(.028,-.155),(.030,-.05),(.024,-.03)],1);b.lathe([(.024,-.03),(.040,-.02),(.040,.03),(.030,.035),(.026,.005),(0,.005)],0);s.n=inst(b.mesh('nozzle',[br,bk]));s.n.data.set_sharp_from_angle(angle=.6)
        s.g=box('nzh',-.012,.012,-.10,-.03,-.13,-.02,bk,.006);s.g.parent=s.n;s.ob=[s.o,s.n,s.g];s.show(False)
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
    def nozzle(s,p,d):
        d=Vector(d).normalized();s.n.hide_render=s.g.hide_render=False;s.n.matrix_world=Matrix.Translation(Vector(p))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
    def path(s,pts,a=0,b=1):
        P=np.array([tuple(p) for p in pts],float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[];t=np.linspace(0,1,24,endpoint=False)[:,None]
        for i in range(len(P)-1):
            A_,B_,C_,D_=Q[i:i+4];o.append(.5*(2*B_+(C_-A_)*t+(2*A_-5*B_+4*C_-D_)*t*t+(3*B_-A_-3*C_+D_)*t**3))
        o=np.vstack(o+[P[-1:]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];q=np.linspace(a*L[-1],max(b,a+1e-4)*L[-1],s.NP);C=np.stack([np.interp(q,L,o[:,k]) for k in range(3)],1)
        T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S=np.cross(T,[0,0,1.]);S/=np.linalg.norm(S,axis=1)[:,None]+1e-6;U=np.cross(S,T);an=np.arange(s.K)*2*math.pi/s.K
        v=C[:,None]+s.r*(S[:,None]*np.cos(an)[None,:,None]+U[:,None]*np.sin(an)[None,:,None]);s.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());s.o.data.update();s.o.hide_render=False;s.length=L[-1];return C
class Engine:
    def __init__(s):
        def tx(fn,sz,bg,txt,fs,fg):
            if os.environ.get('NOTEX') and os.path.exists(TX+fn):return TX+fn
            im=Image.new('RGB',sz,bg);d=ImageDraw.Draw(im);d.text((sz[0]/2,sz[1]/2),txt,font=font(fs),fill=fg,anchor='mm');im.save(TX+fn);return TX+fn
        red=mat('enred',color=(.42,.018,.012),rough=.22,coat=.7);wh=mat('enwh',color=(.74,.73,.69),rough=.3,coat=.4);st=mat('enst',color=(.55,.55,.56),rough=.32,metal=1);dk=mat('endk',color=(.022,.022,.025),rough=.5);gl=mat('engl',color=(.025,.035,.04),rough=.05,coat=1,spec=.8);ru=mat('enru',color=(.03,.03,.03),rough=.85);gd=mat('engd',color=(.72,.48,.15),rough=.4,metal=.6);wd=mat('enwd',color=(.45,.30,.13),rough=.6)
        s.e=bpy.data.objects.new('engine',None);sc().objects.link(s.e);O=s.ob=[];X=lambda *a,**k:O.append(box('en',*a,**k)) or O[-1]
        W=1.20
        X(-3.8,1.55,-W,W,.62,2.45,red,.03);X(1.60,3.75,-W,W,.55,2.62,red,.07);X(1.52,1.63,-W+.06,W-.06,.7,2.3,dk);X(-3.7,3.6,-W+.15,W-.15,.42,.66,dk)   # body, cab, gap, frame
        X(1.72,3.65,-W+.05,W-.05,2.60,2.74,wh,.04);X(-3.84,3.80,-W-.012,W+.012,1.12,1.30,wh,.004);X(3.74,3.98,-W-.02,W+.02,.42,.72,st,.03);X(-3.95,-3.78,-W-.02,W+.02,.42,.60,st,.02)
        X(3.73,3.775,-1.04,1.04,1.62,2.42,gl,.02);X(3.74,3.79,-.62,.62,.80,1.10,st,.01)
        for i in range(6):X(3.785,3.80,-.58,.58,.83+i*.043,.85+i*.043,dk)
        hl=emis(mat('enhl',color=(.9,.88,.8),rough=.1,coat=1),(1,.90,.70),2.2);am=mat('enam',color=(.7,.25,.02),rough=.2,coat=1)
        for g in(1,-1):
            o=cyl('en',.10,0,.03,0,0,hl,24);o.rotation_euler=(0,math.pi/2,0);o.location=(3.775,.86*g,.95);O.append(o);X(3.775,3.80,.98*g-.05,.98*g+.05,.70+.4,.76+.4,am)
            y=W*g;q=lambda x0,x1,z0,z1,m,d=.012,b=.004:X(x0,x1,min(y,y+d*g),max(y,y+d*g),z0,z1,m,bev=b)
            q(2.82,3.60,1.62,2.38,gl);q(1.75,2.55,1.62,2.38,gl);q(2.68,2.70,.66,2.55,dk,.004,0);q(1.66,1.68,.66,2.55,dk,.004,0);q(2.76,2.90,1.42,1.47,st,.03);q(1.75,1.89,1.42,1.47,st,.03)
            for x0,x1 in((-3.70,-2.75),(-1.30,-.45),(-.38,.42)):      # roller shutters
                q(x0,x1,1.34,2.30,st,.010)
                for i in range(14):q(x0+.02,x1-.02,1.37+i*.066,1.378+i*.066,dk,.013,0)
            q(-2.68,-1.36,1.34,2.30,st,.010);q(-3.72,-2.95,.68,1.08,st,.010);q(-1.15,.42,.68,1.08,red,.010)
            q(.50,1.48,.70,2.30,st,.016)                             # pump panel
            for i in range(3):
                for j in range(2):o=cyl('en',.07,0,.02,0,0,wh,20);o.rotation_euler=(math.pi/2*(1 if g<0 else -1),0,0);o.location=(.68+.28*i,y+.016*g,1.95+.20*j);O.append(o)
            for i in range(3):o=cyl('en',.075,0,.12,0,0,gd,18);o.rotation_euler=(math.pi/2*(1 if g<0 else -1),0,0);o.location=(.68+.28*i,y+.01*g,1.0+.0*i);O.append(o)
            u=[(0,0),(1,0),(1,1),(0,1)] if g<0 else [(1,0),(0,0),(0,1),(1,1)]
            for nm,x0,x1,z0,z1,m in(('FIRE',-1.10,.40,.74,1.04,mat('enfire',tx('enfire.png',(900,196),(108,10,8),'FIRE DEPT.',150,(232,196,110)),rough=.3,coat=.5)),('no',-2.62,-1.42,1.44,2.20,mat('enno',tx('enno.png',(760,480),(108,10,8),'9',440,(232,196,110)),rough=.3,coat=.5))):
                O.append(new('en',[(x0,y+.020*g,z0),(x1,y+.020*g,z0),(x1,y+.020*g,z1),(x0,y+.020*g,z1)],[(0,1,2,3)],m,uv=u))
            for x in(-2.02,2.18):                                    # wheels and arches
                o=cyl('en',.62,0,.02,0,0,dk,40);o.rotation_euler=(math.pi/2,0,0);o.location=(x,y+(.012 if g>0 else .008)+.004*g,.60);O.append(o)
                for r,d,m in((.50,.075,ru),(.31,.085,st),(.12,.12,st)):o=cyl('en',r,-.14,d,0,0,m,40);o.rotation_euler=(math.pi/2*(1 if g<0 else -1),0,0);o.location=(x,y-.02*g,.50);O.append(o)
            for k in(0,.30):O.append(box('en',-3.5,1.2,g*.72+k*g-.02-.15*g,g*.72+k*g+.02-.15*g,2.62,2.70,st,.005))
            for i in range(14):O.append(box('en',-3.35+i*.33,-3.31+i*.33,min(.57*g,.87*g),max(.57*g,.87*g),2.64,2.68,st))
            m_=box('en',3.55,3.62,y+.02 if g>0 else y-.26,y+.26 if g>0 else y-.02,1.75,2.15,dk,.02);O.append(m_)
        for i in range(9):X(-3.4+i*.02,1.2,-.42+i*.094,-.35+i*.094,2.45,2.56+.02*math.sin(i*2),noise_mat('enhose%d'%i,(.60,.53,.38),(.70,.64,.48),50,.9,.6),.02)
        s.le=[]
        for g in(1,-1):
            m=emis(mat('enl%d'%g,color=(.25,.01,.01) if g>0 else (.01,.03,.25),rough=.1,coat=1),(1,.03,.02) if g>0 else (.04,.16,1),1);X(2.70,2.98,.10 if g>0 else -.95,.95 if g>0 else -.10,2.75,2.90,m,.02);l=bpy.data.objects.new('enlamp',bpy.data.lights.new('enlamp','POINT'));sc().objects.link(l);l.data.color=(1,.05,.03) if g>0 else(.08,.2,1);l.data.shadow_soft_size=.2;l.location=(2.95,.55*g,3.12);l.visible_camera=False;O.append(l);s.le.append((m,l))
        X(2.74,2.94,-.10,.10,2.74,2.86,st,.01)
        for o in O:o.parent=s.e
        s.show(False)
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
        if not on:
            for _,l in s.le:l.data.energy=0
    def at(s,x,y,yaw=0,z=0):s.show(True);s.e.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')
    def lights(s,t,on=True,k=1):
        for i,(m,l) in enumerate(s.le):v=max(0,math.sin(t*2*math.pi*1.6+i*math.pi))**3*on;m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.15+7*v;l.data.energy=220*v*k
    def outlet(s,g=-1):
        """world point of the middle hose outlet on side g (-1 is its right side, local -y)"""
        return s.e.matrix_world@Vector((.96,1.33*g,1.0))
def stache(h,col=(.42,.40,.38)):
    """walrus moustache as a skinned patch of hairs"""
    from mathutils.bvhtree import BVHTree
    src=B['source'].astype(int);tri=src[B['indices'].reshape(-1,3).astype(int)];V=h.V;bv=BVHTree.FromPolygons(V.tolist(),tri.tolist());hz=h.head['head'].z;ray=lambda x,z:bv.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))
    zs=np.linspace(hz-.05,hz+.12,300);ys=np.array([(ray(.0005,z)[0] or Vector((0,9,0))).y for z in zs]);nose=zs[np.argmin(ys)];refs,ws,off,fs=[],[],[],[];q=random.Random(4)
    def vert(x,z,l):
        p,n,i,_=ray(x,z);t=tri[i];a,b,c=[Vector(V[k]) for k in t];uv=np.linalg.lstsq(np.array([b-a,c-a]).T,np.array(p-a),rcond=None)[0];o=n*(-1 if n.y>0 else 1)*l*10;refs.append(t);ws.append((1-uv.sum(),uv[0],uv[1]));off.append((o.x,o.z,-o.y));return len(refs)-1
    for g in(-1,1):
        for k in range(620):
            u=q.random();x=.0008+u*.033;z=nose-.0165-.010*u**1.7+q.gauss(0,.0013);L=(.0125-.004*u)*(.8+.4*q.random());a=1.25-.55*u+q.gauss(0,.12);w=.00055;i=vert(g*x,z+w*.3,.0016+.0022*q.random());j=vert(g*(x+w*2),z-w*.3,.0016);l=vert(g*(x+L*math.cos(a)),max(z-L*math.sin(a),nose-.0262-.010*u),.0046*(1-.5*u));fs.append((i,j,l) if g<0 else(j,i,l))
    return('stache',np.array(refs),np.array(ws),np.array(off),np.array(fs),None,mat('ostache',color=col,rough=.6))
def crew(who=('old','young','third')):
    o={};R1=dict(caucasian=1,african=0,asian=0)
    if 'old' in who:
        o['old']=f=Fire('fold',dict(gender=1,age=.80,muscle=.55,weight=.62,race=R1),dict(headWidth=.2,noseLength=.2,cheekbones=.2),{'eyebrow001':dict(tint=(.85,.82,.78),gain=3),'short04':dict(tint=(1,.97,.93),gain=7,rough=.6)},'skin_old_caucasian_male.jpg',(.72,.70,.64),'grey');M=f.objs;f.add(*stache(f),True)
    if 'young' in who:o['young']=Fire('fyoung',dict(gender=1,age=.42,muscle=.42,weight=.36,race=dict(caucasian=.15,african=0,asian=.85)),dict(headWidth=-.1),{'eyebrow001':dict(tint=(.35,.3,.28)),'short02':dict(tint=(.2,.17,.15),rough=.5)},'skin_young_asian_male.jpg',(.62,.42,.03))
    if 'third' in who:o['third']=Fire('fthird',dict(gender=0,age=.6,muscle=.6,weight=.5,race=dict(caucasian=.1,african=.9,asian=0)),dict(cheekbones=.3),{'eyebrow006':{},'ponytail01':dict(tint=(.2,.16,.14),rough=.5)},'skin_middleage_african_female.jpg',(.62,.42,.03))
    for f in o.values():f.show(False)
    return o
