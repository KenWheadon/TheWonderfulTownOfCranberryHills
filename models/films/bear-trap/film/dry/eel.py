"""Dry Eye Eel: a dry moray head and neck on a human body in a red tracksuit.
Head-local space: metres, forward = -Y, up = +Z, origin at the back of the skull."""
from cast import *
from scipy.spatial import cKDTree
LONG=float(__import__("os").environ.get("EEL_LONG","0"))      # metres of neck this shot may need; 0 = the usual neck
NN,NH,NP=(230 if LONG else 64),96,49           # neck rings, head rings, points per half ring
LNK=.46                     # texture length of the neck
S_=np.array([0,.035,.07,.105,.14,.175,.21,.24,.262,.270])
TOP=np.array([.092,.099,.099,.091,.077,.061,.046,.034,.021,.000])
BOT=np.array([-.080,-.080,-.075,-.067,-.059,-.051,-.042,-.033,-.020,-.003])
WD=np.array([.064,.070,.071,.066,.057,.048,.039,.030,.018,.001])
MC=.088;HZ=-.020            # mouth corner (distance forward, height)
f1=lambda tab,s:np.interp(s,np.linspace(0,.270,200),cr(tab,np.interp(np.linspace(0,.270,200),S_,np.linspace(0,1,len(S_))))[:,0])
mz=lambda s:np.where(s<MC,HZ,HZ+.018*sm(MC,.27,s)+.004*np.sin((np.clip(s,MC,.27)-MC)*34))
EYE=(.156,.040);K=1.26
def neckprof(q):
    """q 0 collar .. 1 skull: top, bottom, half width"""
    P=lambda *v:cr(np.array(v),q)[:,0]*(1.12+(K-1.12)*q);return P(.058,.064,.070,.080,.092),P(-.058,-.062,-.067,-.075,-.080),P(.056,.059,.061,.063,.064)
def _save(im,p):
    """whole or not at all: several shots paint this at the same moment"""
    import os; p=os.path.expanduser(p); q=f'{p}.{os.getpid()}.png'; im.save(q); os.replace(q,p)
def paint_eel():
    H=2048;rng=np.random.default_rng(11);v,h=np.mgrid[0:H,0:H]/H;X=h*.46;Y=v*(LNK+.27)
    def nz(k,s=0):return np.asarray(Image.fromarray(np.random.default_rng(k+s).standard_normal((k,k)).astype(np.float32)).resize((H,H),Image.BICUBIC))
    n1,n2,n3,n4=nz(8),nz(26),nz(90),nz(400);up=np.where(h<.5,np.sin(h*2*np.pi),-np.sin((h-.5)*2*np.pi))
    c=np.array([112,104,66.])*(1+.10*n1)[...,None]
    be=sm(-.35,-.9,up+.12*n2)[...,None];c=c*(1-be)+np.array([176,164,124.])*be
    sp=sm(.35,.95,n2*.75+n3*.5)[...,None];c=c*(1-.62*sp)+np.array([58,48,27.])*.62*sp            # dark mottling
    sp=sm(.75,1.2,n3*.9+n2*.25+.2*n1)[...,None];c=c*(1-.6*sp)+np.array([186,168,96.])*.6*sp       # pale spots
    q=np.c_[(X+.0016*n3).ravel(),(Y+.0016*nz(90,7)).ravel()].astype(np.float32)
    def cells(n):
        p=np.c_[rng.uniform(0,.46,n),rng.uniform(0,LNK+.27,n)];p=np.vstack([p,p-[.46,0],p+[.46,0]]);d,i=cKDTree(p).query(q,k=2,workers=4);r=(d[:,1]-d[:,0]).reshape(H,H);return r,(i[:,0]%n).reshape(H,H)
    a,ia=cells(3400);b,_=cells(12000);t=np.random.default_rng(3).uniform(-1,1,3400)[ia]
    dry=sm(-.7,.7,n1*.8+n2*.6)                                             # how badly each patch has dried out
    ck=np.exp(-(a/.0008)**2)*(.22+.78*dry);ck2=np.exp(-(b/.0005)**2)*.55*dry
    c=c*(1+.07*t)[...,None];g=c.mean(2,keepdims=True);c=c*.80+g*.20
    rim=np.exp(-((a-.0024)/.0013)**2)*(.12+.88*dry);c=c+(np.array([214,205,180.])-c)*(.62*rim)[...,None]     # pale lifted edges
    fl=sm(.9,1.5,n3+.7*n2+.4*n4*dry)[...,None];c=c+(np.array([216,208,188.])-c)*.5*fl
    c=c*(1-.80*np.maximum(ck,ck2))[...,None]+np.array([48,24,16.])*(.7*np.maximum(ck,ck2))[...,None]
    s=Y-LNK;gh=np.exp(-((np.hypot((s+.075)/1.5,(np.minimum(abs(h-.985),abs(h-.515))*.46)))/.0085)**4)[...,None];c=c*(1-.93*gh)     # gill holes
    _save(Image.fromarray(np.clip(c,0,255).astype(np.uint8)),TX+'eel.png')
    hh=.62*(1-(1-np.clip(a/.004,0,1))*(.3+.7*dry))+.25*rim-.9*gh[...,0]-.35*ck2+.05*n4+.06*n3;hh=(hh-hh.min())/(hh.max()-hh.min());_save(Image.fromarray((hh*255).astype(np.uint8)),TX+'eelb.png')
def skinmat():
    m=mat('eelskin',TX+'eel.png',rough=.88,spec=.25,sss=.03);nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=img(TX+'eelb.png',True);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.9;u.inputs['Distance'].default_value=.0026;nt.links.new(t.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal']);return m
def crumb(rr,r,sub=1):
    bm=bpy.data.meshes.new('q');import bmesh;x=bmesh.new();bmesh.ops.create_icosphere(x,subdivisions=sub,radius=1);v=np.array([p.co[:] for p in x.verts]);f=[[q.index for q in p.verts] for p in x.faces];x.free();v=v*np.array([rr.uniform(.6,1.3) for _ in v])[:,None]*r*np.array([rr.uniform(.7,1.3) for _ in range(3)]);return v,f
def lumps(name,L,m):
    V=[];F=[]
    for v,f,p in L:b=len(V);V+=[tuple(q) for q in v+np.array(p)];F+=[[i+b for i in q] for q in f]
    o=newm(name,V,F,m);return o
def along(P,n,m=26):
    """a smooth line through the points, as n rings at even distances (the last one a step before the end): places, directions, length"""
    d=np.maximum(np.linalg.norm(np.diff(P,axis=0),axis=1),1e-5)**.5;T=np.r_[0,np.cumsum(d)];O=[]
    for i in range(1,len(P)-2):
        t0,t1,t2,t3=T[i-1:i+3];t=np.linspace(t1,t2,m,endpoint=i==len(P)-3)[:,None];p0,p1,p2,p3=P[i-1:i+3]
        A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3;B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3;O.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    C=np.vstack(O);a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];w=np.linspace(0,a[-1],n+1);C=np.stack([np.interp(w,a,C[:,k]) for k in range(3)],1)
    for _ in range(3):C[1:-1]=.25*C[:-2]+.5*C[1:-1]+.25*C[2:]
    t=np.gradient(C,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];return C[:n],t[:n],a[-1]
def frames(t,x0,x1,q):
    """the side direction of every ring: carried along without twist, then turned a little everywhere so that it ends up as the head's"""
    X=np.zeros_like(t);x=x0-t[0]*(x0@t[0]);x/=np.linalg.norm(x);X[0]=x
    for i in range(1,len(t)):x=x-t[i]*(x@t[i]);x/=np.linalg.norm(x);X[i]=x
    e=t[-1];y=np.cross(e,X[-1]);g=x1-e*(x1@e);a=np.arctan2(g@y,g@X[-1]);A=(a*q**1.0)[:,None];Y=np.cross(t,X);return X*np.cos(A)+Y*np.sin(A)
class EelHead:
    R0=.0245
    def __init__(s,hum):
        s.h=hum;paint_eel() if not __import__('os').environ.get('NOTEX') else None;s.n0=np.array(hum.head['neck_01']);rr=random.Random(6)
        sk=s.skin=skinmat();s.ins=mat('gum',color=(.36,.13,.115),rough=.75,sss=.1);thr=mat('throat',color=(.05,.012,.012),rough=.9)
        ph=np.linspace(0,np.pi,NP);s.ph=ph;hs=np.concatenate([np.linspace(0,.262,NH-6),.262+.008*np.sin(np.linspace(0,np.pi/2,7)[1:])]);s.hs=hs;q=np.linspace(0,1,NN+1)[:-1];s.q=q
        nr=NN+NH;s.nr=nr
        # vertex ids: upper sheet, then lower sheet (edges shared behind the mouth corner)
        U=np.arange(nr*NP).reshape(nr,NP);Lw=nr*NP+np.arange(nr*NP).reshape(nr,NP);shared=np.r_[np.ones(NN,bool),hs<=MC];Lw[shared,0]=U[shared,0];Lw[shared,-1]=U[shared,-1];s.shared=shared
        vv=np.r_[q*LNK,LNK+hs]/(LNK+.27);uv=[];fs=[];mi=[]
        for i in range(nr-1):
            for j in range(NP-1):
                a,b=j/(NP-1)*.5,(j+1)/(NP-1)*.5
                fs.append((U[i,j],U[i,j+1],U[i+1,j+1],U[i+1,j]));uv+=[(a,1-vv[i]),(b,1-vv[i]),(b,1-vv[i+1]),(a,1-vv[i+1])];mi.append(0)
                fs.append((Lw[i,j+1],Lw[i,j],Lw[i+1,j],Lw[i+1,j+1]));uv+=[(1-b,1-vv[i]),(1-a,1-vv[i]),(1-a,1-vv[i+1]),(1-b,1-vv[i+1])];mi.append(0)
        # mouth lining: palate and floor grids joined to the lip edges
        s.K=15;hi=np.where(~shared)[0];s.hi=hi;n0=2*nr*NP;s.pal=n0+np.arange(len(hi)*s.K).reshape(len(hi),s.K);s.flo=s.pal+len(hi)*s.K;s.NV=n0+2*len(hi)*s.K
        for G,E,fl in((s.pal,U,1),(s.flo,Lw,0)):
            for a in range(len(hi)-1):
                A=[E[hi[a],0]]+list(G[a])+[E[hi[a],-1]];B_=[E[hi[a+1],0]]+list(G[a+1])+[E[hi[a+1],-1]]
                for j in range(len(A)-1):
                    f=(A[j],B_[j],B_[j+1],A[j+1]);fs.append(f if fl else f[::-1]);uv+=[(0,0)]*4;mi.append(1)
        s.back=[]
        s.ob=newm('eel',np.zeros((s.NV,3)),fs,[sk,s.ins],uv);s.ob.data.polygons.foreach_set('material_index',mi)
        s.thr=quad('throat',[(0,0,0)]*4,thr)
        s.build_head();s.fin(sk);s.eyes_(rr);s.teeth(rr);s.flakes(rr)
        s.all=[s.ob,s.thr,s.dors,s.fl]+s.teethob+s.nos+[o for e in s.eyes for o in e['obs']]
    def section(s,top,bot,w,m,ph):
        c,q=np.cos(ph),np.sin(ph);z=lambda e:np.sign(q)*abs(q)**e;return w*np.sign(c)*abs(c)**.9,m+(top-m)*z(.95),m-(m-bot)*z(.95)
    def build_head(s):
        T_,B_,W_=f1(TOP,s.hs),f1(BOT,s.hs),f1(WD,s.hs);m=mz(s.hs);s.up=np.zeros((NH,NP,3));s.lo=s.up.copy()
        for i,h in enumerate(s.hs):
            x,a,b=s.section(T_[i],B_[i],W_[i],m[i],s.ph);bz=.0045*math.exp(-((h-EYE[0]+.012)/.030)**2);k=np.exp(-((a-EYE[1]-.022)/.016)**2);x=x+np.sign(x)*bz*k*1.2     # brow
            jw=.0035*math.exp(-((h-MC-.01)/.03)**2);s.up[i]=np.stack([x,np.full(NP,-h),a],1);s.lo[i]=np.stack([x*(1-.10*sm(MC,.2,h)*np.sin(s.ph)**.5)+np.sign(x)*jw*np.sin(s.ph),np.full(NP,-h+.010*sm(.2,.27,h)*1),b],1)
        s.Bh=B_
    def surfp(s,h,z):
        """x of the head's left side at (forward,height)"""
        i=np.argmin(abs(s.hs-h));P=s.up[i];j=np.argmin(abs(P[:NP//2,2]-z));return P[j]
    def jaw(s,p,a,w=1.):
        """open the jaw by a radians about the mouth corner"""
        a=a*np.asarray(w);y,z=p[...,1]+MC,p[...,2]-HZ;c,q=np.cos(a),np.sin(a);o=p.copy();o[...,1]=-MC+y*c-z*q*-1*-1;o[...,2]=HZ+y*q+z*c;return o
    def fin(s,sk):
        s.na=NN+58;m=finmat_dry();s.nb=6;s.dors=newm('eelfin',np.zeros((s.na*s.nb,3)),gridf(s.nb,s.na),m,[(k%s.na/(s.na-1)*3.2*(1+LONG*2),1-k//s.na/(s.nb-1)) for f in gridf(s.nb,s.na) for k in f]);s.dors.modifiers.new('s','SOLIDIFY').thickness=.002
    def eyes_(s,rr):
        R=s.R0;em=mat('eeleye',color=(1,1,1),rough=.30,spec=.4);nt=em.node_tree;b=nt.nodes['Principled BSDF'];N=nt.nodes.new;L=nt.links.new;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sp.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=-R;mr.inputs[2].default_value=R;L(sp.outputs['Z'],mr.inputs[0]);r=N('ShaderNodeValToRGB');L(mr.outputs[0],r.inputs[0])
        z=lambda d:(math.cos(math.radians(d))+1)/2;e=r.color_ramp.elements;e[0].position=0;e[0].color=(.45,.10,.07,1);e[1].position=1;e[1].color=(.004,.004,.004,1)
        for d,c in((75,(.62,.30,.20)),(50,(.74,.62,.44)),(34,(.70,.58,.40)),(32,(.10,.075,.03)),(29,(.42,.34,.10)),(16,(.55,.44,.12)),(14,(.006,.006,.006))):x=e.new(z(d));x.color=(*c,1)
        v=N('ShaderNodeTexNoise');v.inputs['Scale'].default_value=110;v.inputs['Detail'].default_value=3;L(tc.outputs['Object'],v.inputs['Vector']);vr=N('ShaderNodeValToRGB');q=vr.color_ramp.elements;q[0].position=.47;q[1].position=.53;q[0].color=(1,1,1,1);q[1].color=(1,1,1,1);w=q.new(.50);w.color=(.85,.25,.2,1);L(v.outputs[0],vr.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.55;L(r.outputs[0],mx.inputs[6]);L(vr.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
        lid=noise_mat('lid',(.20,.165,.095),(.36,.31,.20),130,.9,.9);cm=s.crust=noise_mat('crust',(.60,.36,.08),(.80,.62,.27),260,.75,.8,sss=.25);s.eyes=[]
        for g in(1,-1):
            p=s.surfp(*EYE)*[g,1,1]-np.array([.0085*g,0,0]);bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=28,radius=R);o=bpy.context.object;o.data.materials.append(em);bpy.ops.object.shade_smooth();obs=[o];lids=[]
            for up in(1,-1):          # half shells; local z = gaze, y = up, x = side
                n,k=36,12;V=[];r_=R*1.075
                for i in range(k+1):
                    a=i/k*math.pi*.62
                    for j in range(n+1):t=j/n*math.pi;V.append((r_*math.cos(t),r_*math.sin(t)*math.sin(a)*up,r_*math.sin(t)*math.cos(a)))
                l=newm('lid',V,gridf(k+1,n+1),lid);l.modifiers.new('s','SOLIDIFY').thickness=.0022;L_=[]
                for c in range(46 if up<0 else 34):
                    t=rr.uniform(.10,.95)*math.pi if rr.random()<.6 else rr.choice([rr.uniform(.05,.3),rr.uniform(.72,.97)])*math.pi;rd=rr.uniform(.0014,.0036)*(1.3 if up<0 else 1);a=rr.gauss(.02,.05);vv,ff=crumb(rr,rd);L_.append((vv,ff,(r_*1.02*math.cos(t),r_*1.02*math.sin(t)*math.sin(a)*up,r_*1.02*math.sin(t)*math.cos(a))))
                cr_=lumps('crust',L_,cm);cr_.parent=l;lids.append(l);obs+=[l,cr_]
            vv,ff=crumb(rr,.0062,2);big=lumps('bigcrust',[(vv,ff,(0,0,0))],cm);obs.append(big)
            bpy.ops.mesh.primitive_torus_add(major_segments=40,minor_segments=10,major_radius=R*1.06,minor_radius=.0048);k_=bpy.context.object;k_.data.materials.append(lid);bpy.ops.object.shade_smooth();obs.append(k_)
            s.eyes.append(dict(p=p,g=g,o=o,lids=lids,big=big,ring=k_,obs=obs))
        s.nos=[]
        for g in(1,-1):               # tube nostrils at the tip of the snout
            pr=[(.0062,0),(.0050,.006),(.0048,.013),(.0058,.018),(.0046,.0182),(.0034,.012),(.003,.002)];n=16;o=newm('nostril',[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z_) for r,z_ in pr for i in range(n)],gridf(len(pr),n,True),lid);s.nos.append(o)
    def teeth(s,rr):
        m=mat('tooth',color=(.78,.70,.50),rough=.45,sss=.1);s.teethob=[];s.td=[]
        for sheet,sg in((s.up,-1),(s.lo,1)):
            L=[]
            for g in(0,-1):
                h=MC+.022
                while h<.262:
                    i=np.argmin(abs(s.hs-h));p=sheet[i,g].copy();p[0]*=.86;ln=rr.uniform(.007,.012)*(1.25 if h>.22 else 1);w=ln*.20;n=7;d=np.array([rr.uniform(-.15,.15),rr.uniform(.1,.45),sg]);d/=np.linalg.norm(d)
                    V=[(w*math.cos(2*math.pi*k/n),w*math.sin(2*math.pi*k/n),-.003*sg) for k in range(n)]+[tuple(d*ln)];F=[(k,(k+1)%n,n) for k in range(n)];L.append((np.array(V),F,p));h+=rr.uniform(.011,.018)
            o=lumps('teeth',L,m);s.teethob.append(o);s.td.append(np.array([v.co[:] for v in o.data.vertices]))
    def flakes(s,rr):
        """little peeling scraps of skin stuck on the head and neck"""
        m=noise_mat('flake',(.52,.47,.36),(.74,.70,.58),200,.95,.5);r=np.random.default_rng(8);n=300+int(330*LONG);s.fr=r.integers(3,NN+NH-14,n) if not LONG else np.r_[r.integers(NN,NN+NH-14,170),r.integers(3,NN,n-170)];s.fj=r.integers(4,NP-4,n);s.fu=r.random(n)<.72;s.fa=r.uniform(0,6.28,n);s.fs=r.uniform(.0018,.0052,n);s.fk=r.uniform(.3,1.1,n);s.fsh=r.uniform(.6,1.2,(n,5));s.fl=newm('flakes',np.zeros((n*5,3)),[tuple(range(5*i,5*i+5)) for i in range(n)],m);s.fl.data.shade_flat();s.fm=m
        i=s.fr-NN;h=np.where(i>=0,s.hs[np.clip(i,0,NH-1)],-1);s.fs[(abs(h-EYE[0])<.03)&s.fu]*=.4
    def pose(s,head=(.0,.27,0),yaw=0,pitch=0,roll=0,open=0,gaze=(0,0),lid=.42,low=.18,sniff=0,t=0,big=(1,1),stretch=1.,swallow=None,lids=None,at=None,via=None,gulps=()):
        """head: forward, up, left offset of the skull from the collar, in body space; angles in degrees (pitch>0 looks down)"""
        h=s.h;A_=h.arm.matrix_world;Mb=Matrix.Translation(h.pos('spine_03'))@h.glob('spine_03').to_4x4()@Matrix.Translation(-h.head['spine_03']);C=np.array(Mb);R=lambda v:C[:3,:3]@np.array(v,float)
        P0=C[:3,:3]@(s.n0+[0,.012,-.055])+C[:3,3];HM=Matrix.Translation(Vector((C[:3,:3]@s.n0+C[:3,3]).tolist())+Vector((head[2],-head[0],head[1])))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y');Hn=np.array(HM);s.H=A_@HM@Matrix.Scale(K,4);hr=Hn[:3,:3];P1=Hn[:3,3]
        d=np.linalg.norm(P1-P0);T0=R((0,-.10,1))*d*1.15*stretch;T1=hr@np.array([0,-1,0.])*d*1.05*stretch;q=s.q[:,None]
        if at is not None:       # a neck that goes anywhere: the skull is at a world point, and the neck runs through the world points in via
            Ai=np.array(A_.inverted());HW_=Matrix.Translation(at)@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y');HM=A_.inverted()@HW_;Hn=np.array(HM);s.H=HW_@Matrix.Scale(K,4);hr=Hn[:3,:3];P1=Hn[:3,3]
            w2l=lambda v:Ai[:3,:3]@np.array(v,float)+Ai[:3,3];up0=R((0,-.06,1));up0/=np.linalg.norm(up0);bk=hr@np.array([0,1,0.]);far=np.linalg.norm(P1-P0);e=min(.16,.3*far)
            PT=[P0-up0*.05,P0,P0+up0*e*.8]+[w2l(v) for v in (via or [])]+[P1+bk*e,P1,P1-bk*.05];c,t_,s.len=along(np.array(PT),NN)
        else:
         c=(2*q**3-3*q**2+1)*P0+(q**3-2*q**2+q)*T0+(-2*q**3+3*q**2)*P1+(q**3-q**2)*T1;t_=(6*q**2-6*q)*P0+(3*q**2-4*q+1)*T0+(6*q-6*q**2)*P1+(3*q**2-2*q)*T1;t_/=np.linalg.norm(t_,axis=1)[:,None]
        if at is None:x=R((1,0,0))*(1-q)+hr[:,0]*q;x-=t_*(x*t_).sum(1)[:,None];x/=np.linalg.norm(x,axis=1)[:,None]
        else:x=frames(t_,R((1,0,0)),hr[:,0],s.q)
        z=np.cross(t_,x);a,b,w=neckprof(s.q);gu=1+.05*np.sin(s.q*30)*0
        if swallow is not None:k=1+.30*min(1,max(0,(swallow-.02)/.25))*np.exp(-((s.q-swallow)/.10)**2);a,b,w=a*k,b*k,w*k
        if at is not None:
            back=(1-s.q)*s.len
            for g_ in gulps:k=1+g_[1]*np.exp(-((back-g_[0])/(g_[2] if len(g_)>2 else .05))**2);a,b,w=a*k,b*k,w*k      # lumps on their way down: (metres behind the skull, how big, how long)
            y=back%(2*.30);y=np.where(y>.30,.60-y,y);s.skin_(np.where(back<.30,LNK-back,LNK-.02-y))
        ph=s.ph;NK=np.zeros((2,NN,NP,3))
        for i in range(NN):
            X,Z1,Z2=s.section(a[i],b[i],w[i],HZ*s.q[i],ph);NK[0,i]=c[i]+X[:,None]*x[i]+Z1[:,None]*z[i];NK[1,i]=c[i]+X[:,None]*x[i]+Z2[:,None]*z[i]
        an=-math.radians(38)*open*-1;w_=np.zeros((NH,NP));beh=s.hs<=MC;dep=np.sin(ph)[None,:]**1.0
        w_[:]=np.where(beh[:,None],np.clip(1-(MC-s.hs[:,None])/.075,0,1)**1.5*dep,1.);lo=s.jaw(s.lo,an,w_);up=s.up.copy();up_a=-math.radians(7)*open;f=sm(MC-.06,MC+.03,s.hs)[:,None]*1.;up=s.jaw(up,up_a,f*np.ones((1,NP)))
        if sniff:up[...,2]+=(.0035*sniff*sm(.20,.265,s.hs))[:,None]
        HW=lambda p:(p*K)@hr.T+P1
        V=np.zeros((s.NV,3));V[:s.nr*NP]=np.concatenate([NK[0].reshape(-1,3),HW(up).reshape(-1,3)]);V[s.nr*NP:2*s.nr*NP]=np.concatenate([NK[1].reshape(-1,3),HW(lo).reshape(-1,3)])
        hi=s.hi-NN;u=np.linspace(0,1,s.K+2)[1:-1];arch=np.sin(u*np.pi)**.5
        for G,E,sg,D in((s.pal,up,1,.55*(f1(TOP,s.hs)-mz(s.hs))),(s.flo,lo,-1,.45*(mz(s.hs)-f1(BOT,s.hs)))):
            e0,e1=E[hi,0],E[hi,-1];p=e0[:,None]*(1-u)[None,:,None]+e1[:,None]*u[None,:,None];p[...,2]+=sg*D[hi][:,None]*arch*sm(-.002,.02,s.hs[hi]-MC)[:,None]+sg*.0015;p[...,1]+=.006*arch*sm(.2,.27,s.hs[hi])[:,None];V[G.ravel()]=HW(p).reshape(-1,3)
        def put(o,co):o.data.vertices.foreach_set('co',np.asarray(co,np.float32).ravel());o.data.update();o.matrix_world=A_
        s.V=V;put(s.ob,V)
        q0=HW(np.array([[.05,-MC-.004,.02],[-.05,-MC-.004,.02],[-.05,-MC-.004,-.06],[.05,-MC-.004,-.06]]));put(s.thr,q0)
        put(s.teethob[0],HW(s.jaw(s.td[0],up_a)));put(s.teethob[1],HW(s.jaw(s.td[1],an)))
        # fin along the back of the neck, running onto the skull
        mid=NP//2;ridge=np.vstack([NK[0,:,mid],HW(up[:58,mid])]);nz=np.vstack([z,np.tile(hr[:,2],(58,1))]);tt=np.vstack([t_,np.tile(-hr[:,1],(58,1))]);k=np.linspace(0,1,s.na)
        if at is not None:AL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ridge,axis=0),axis=1))];k0=k;k=AL/.55
        ht=.047*(sm(0,.12,k)*(1-sm(.70,1,k)) if at is None else sm(0,.12,k)*(1-sm(-.17,0,(AL-AL[-1]))))*(.86+.14*np.sin(k*95)*np.sin(k*37));co=[];sd=np.vstack([x,np.tile(hr[:,0],(58,1))])
        for j in range(s.nb):e=j/(s.nb-1);co.append(ridge+nz*(ht*e-.003)[:,None]-tt*(.014*e*sm(0,.2,k))[:,None]+sd*(.004*np.sin(k*60)*e)[:,None])
        put(s.dors,np.vstack(co))
        # flakes
        P=V[:2*s.nr*NP].reshape(2,s.nr,NP,3);sh=np.where(s.fu,0,1);p=P[sh,s.fr,s.fj];pu=P[sh,s.fr+1,s.fj]-p;pv=P[sh,s.fr,s.fj+1]-p;nn=np.cross(pu,pv);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12;nn*=np.where(s.fu,1,-1)[:,None]
        ce=np.concatenate([c,HW(np.stack([0*s.hs,-s.hs,mz(s.hs)],1))])[s.fr];nn*=np.sign((nn*(p-ce)).sum(1))[:,None]
        e1=pu/(np.linalg.norm(pu,axis=1)[:,None]+1e-12);e2=np.cross(nn,e1);Q=[]
        for j in range(5):
            a_=s.fa+j*2*np.pi/5;r=s.fs*s.fsh[:,j];lift=(r*s.fk*np.clip(np.cos(a_-s.fa),0,1))*.9+.0007;Q.append(p+e1*(r*np.cos(a_))[:,None]+e2*(r*np.sin(a_))[:,None]+nn*lift[:,None])
        put(s.fl,np.stack(Q,1).reshape(-1,3))
        # eyes
        for i,e in enumerate(s.eyes):
            g=e['g'];n=Vector((g,-.52,.10)).normalized();xs=Vector((0,0,1)).cross(n).normalized();yu=n.cross(xs);F=Matrix((xs,yu,n)).transposed().to_4x4();B0=s.H@Matrix.Translation(e['p'].tolist())@F
            e['o'].matrix_world=B0@Matrix.Rotation(D2(gaze[0]),4,'Y')@Matrix.Rotation(D2(-gaze[1]),4,'X');L=lid if lids is None else lids[i]
            e['lids'][0].matrix_world=B0@Matrix.Rotation(D2(-72+100*L),4,'X')@Matrix.Rotation(D2(0),4,'X');e['lids'][1].matrix_world=B0@Matrix.Rotation(D2(62-50*low-22*max(0,L-.6)),4,'X')
            e['ring'].matrix_world=B0@Matrix.Translation((0,0,.0035));e['big'].hide_render=not big[i];e['big'].matrix_world=B0@Matrix.Translation((-s.R0*.72*g,-s.R0*.62,s.R0*.55))
            e['F']=B0
        for o,g in zip(s.nos,(1,-1)):
            d=Vector((.45*g,-.62,.62)).normalized();o.matrix_world=s.H@Matrix.Translation((.0125*g,-.250,.024+.0035*sniff))@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1+.45*sniff,1+.45*sniff,1+.12*sniff,1))
    def skin_(s,y):
        """where on the painted skin every neck ring sits: the neck is longer than the paint, so the paint goes back and forth"""
        u=s.ob.data.uv_layers[0].data;n=len(u)*2
        if not hasattr(s,'uv0'):
            s.uv0=np.zeros(n,np.float32);u.foreach_get('uv',s.uv0);L=np.zeros(len(u),np.int32);s.ob.data.loops.foreach_get('vertex_index',L);rg=np.where(L<2*s.nr*NP,(L%(s.nr*NP))//NP,-1);s.ul=np.where((rg>=0)&(rg<NN))[0];s.ur=rg[s.ul]
        v=s.uv0.copy();v[s.ul*2+1]=1-(np.asarray(y)/(LNK+.27))[s.ur];u.foreach_set('uv',v)
    def tip(s,z=0):return s.H@Vector((0,-.262,z))
def finmat_dry():
    m=noise_mat('dryfin',(.13,.10,.05),(.34,.28,.17),60,.95,.7);return m
# ---- tracksuit
RED=(.30,.004,.007)
def suitmat(name):
    m=mat(name,color=RED,rough=.66,sheen=.12,spec=.3);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF']
    a=N('ShaderNodeAttribute');a.attribute_name='trim';sp=N('ShaderNodeSeparateXYZ');L(a.outputs['Vector'],sp.inputs[0])
    def rng(x,lo,hi):
        p=N('ShaderNodeMath');p.operation='GREATER_THAN';L(x,p.inputs[0]);p.inputs[1].default_value=lo;q=N('ShaderNodeMath');q.operation='LESS_THAN';L(x,q.inputs[0]);q.inputs[1].default_value=hi;r=N('ShaderNodeMath');r.operation='MULTIPLY';L(p.outputs[0],r.inputs[0]);L(q.outputs[0],r.inputs[1]);return r.outputs[0]
    ab=N('ShaderNodeMath');ab.operation='ABSOLUTE';L(sp.outputs[0],ab.inputs[0]);W0=rng(ab.outputs[0],.0045,.0150);wm=N('ShaderNodeMath');wm.operation='MULTIPLY';L(W0,wm.inputs[0]);L(rng(sp.outputs[2],-.5,9),wm.inputs[1]);W_=wm.outputs[0];Z=rng(sp.outputs[1],-.0045,.0045);C=rng(sp.outputs[2],.5,2)
    prev=None
    for f,c in((C,(.17,.003,.005)),(W_,(.80,.78,.73)),(Z,(.62,.60,.56))):
        x=N('ShaderNodeMix');x.data_type='RGBA';L(f,x.inputs[0]);x.inputs[7].default_value=(*c,1)
        if prev:L(prev,x.inputs[6])
        else:x.inputs[6].default_value=(*RED,1)
        prev=x.outputs[2]
    L(prev,b.inputs['Base Color']);L(Z,b.inputs['Metallic'])
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=2;n.inputs['Distortion'].default_value=1.2;tc=N('ShaderNodeTexCoord');L(tc.outputs['Object'],n.inputs['Vector']);u=N('ShaderNodeBump');u.inputs['Strength'].default_value=.4;u.inputs['Distance'].default_value=.022;L(n.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);return m
class Eel(Actor):
    def __init__(s):
        super().__init__('eel',dict(gender=1,age=.6,muscle=.42,weight=.46,race=dict(caucasian=1,african=0,asian=0)),items={'toigo_fisherman_sweater':{},'toigo_harem_pants':{},'shoes05':dict(rough=.5)},skintint=(.60,.60,.40),shapes=False,bodycut=lambda v:abs(v[:,0])>.50)
        s.init();jm=suitmat('suit');H=s.head
        for nm in('toigo_fisherman_sweater','toigo_harem_pants'):
            o=s.objs[nm];me=o.data;n=len(me.vertices);co=np.zeros(n*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);no=np.zeros(n*3);me.vertices.foreach_get('normal',no);no=no.reshape(-1,3);T=np.ones((n,3))*[1,1,0];jk=nm.startswith('toigo_f')
            if jk:
                zl=co[:,2].min();tr=abs(co[:,0])<.24;co+=no*(.007+.012*tr*(1-sm(zl,zl+.25,co[:,2])))[:,None]
                for k,g in(('l',1),('r',-1)):
                    A0,E0,W0=[np.array(H[b+k]) for b in('upperarm_','lowerarm_','hand_')];m=co[:,0]*g>.02;x=co[:,0]*g;xs=[0,A0[0]*g,E0[0]*g,W0[0]*g];ay=np.interp(x,xs,[A0[1]+.0,A0[1],E0[1],W0[1]]);az=np.interp(x,xs,[A0[2]+.02,A0[2],E0[2],W0[2]])
                    up=co[:,2]>az+.004;T[m,0]=(co[:,1]-ay-.004)[m];T[m&~up,2]=-1;cu=W0[0]*g-.060;T[m&(x>cu),2]=1
                fr=(co[:,1]<H['spine_02'].y)&(abs(co[:,0])<.12);T[fr,1]=abs(co[fr,0]);T[tr&(co[:,2]<zl+.045),2]=1;s.zl=zl
            else:
                co+=no*.004
                for k,g in(('l',1),('r',-1)):
                    A0,E0,W0=[np.array(H[b+k]) for b in('thigh_','calf_','foot_')];zs=[W0[2],E0[2],A0[2]];ay=np.interp(co[:,2],zs,[W0[1],E0[1],A0[1]]);ax=np.interp(co[:,2],zs,[W0[0],E0[0],A0[0]]);m=co[:,0]*g>0;T[m,0]=(co[:,1]-ay)[m];T[m&((co[:,0]-ax)*g<=.004),2]=-1
            me.vertices.foreach_set('co',co.astype(np.float32).ravel());at=me.attributes.new('trim','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',T.astype(np.float32).ravel());me.materials.clear();me.materials.append(jm);me.update()
            if jk:s.collar(o,co,jm)
        s.fh=EelHead(s);s.xt=s.fh.all+[s.col];s.gz=s.floor
    def collar(s,o,co,m):
        from collections import Counter
        E=Counter();[E.update([tuple(sorted(e)) for e in p.edge_keys]) for p in o.data.polygons];bd=[e for e,c in E.items() if c==1];v=np.unique([i for e in bd for i in e]);nk=np.array(s.head['neck_01']);v=v[(abs(co[v,0])<.13)&(co[v,2]>nk[2]-.16)];P=co[v];c=P.mean(0);a=np.arctan2(P[:,0]-c[0],-(P[:,1]-c[1]));k=np.argsort(a);a,P=a[k],P[k]
        n=72;t=np.linspace(-np.pi,np.pi,n,endpoint=False);Q=np.stack([np.interp(t,a,P[:,i],period=2*np.pi) for i in range(3)],1);V=[];T=[]
        print('collar',c,P.min(0),P.max(0),len(P))
        hs=[-.012,0,.012,.026,.040,.052,.056,.052,.036,.015]
        for j,h in enumerate(hs):
            inn=j>=7;top=np.array([nk[0],nk[1]+.004,0]);f=np.clip(h/.055,0,1);rad=np.stack([.082*np.sin(t),-.082*np.cos(t)],1)*(1-.05*inn);X=Q.copy();X[:,:2]=Q[:,:2]*(1-f)+(top[:2]+rad)*f
            if inn:X[:,:2]-=(X[:,:2]-top[:2])*.05
            zt=nk[2]+.012-.016*np.cos(t);X[:,2]=Q[:,2]*(1-f)+zt*f if h>=0 else Q[:,2]+h
            V.append(X);T.append(np.stack([np.full(n,.010 if j in(5,6) else 1.),np.where(abs(t)<1,abs(X[:,0]),1),np.zeros(n)],1))
        o2=s.col=newm('collar',np.vstack(V),gridf(len(hs),n,True),m);o2.parent=s.arm;at=o2.data.attributes.new('trim','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',np.vstack(T).astype(np.float32).ravel());g=o2.vertex_groups.new(name='spine_03');g.add(list(range(len(V)*n)),1,'REPLACE');o2.modifiers.new('a','ARMATURE').object=s.arm
    def done(s,t=0,say=None,off=0,open=0,lid=None,blinkseed=0,**k):
        """apply the pose; the mouth follows the recorded line"""
        e=0
        if say:
            T=TR[say];i=(t-off)*FPS
            if 0<=i<len(T)-1:e=T[int(i)]['jawOpen']/.22*.42+.18*T[int(i)].get('aa_02',0)+.12*T[int(i)].get('ow_08',0)
        s.apply();b=blink(t*.55,blinkseed) if lid is None else 0;s.fh.pose(open=min(1.3,max(open,e)),lid=(.44+(1.0-.44)*b) if lid is None else lid,t=t,**k)
