"""The snail burglar: striped jersey, eye mask on his stalks, and somebody else's property where his shell should be.
s=Snail(spec); s.bake(frames,T,vo)      local axes: the head points to -Y, the floor is z=0; about 1.9 m long, eyes 1.12 m up"""
import bpy, math, os, pickle, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, lips
from base import mat, link, mesh, Skinned, empty, tube
from eel import smin, ell, cone
from motion import curve, smooth
V=Vector; pi=math.pi; HEAD=V((0,-.80,.68)); NP=V((0,-.40,.26)); HP=V((0,-.70,.60)); EP=V((0,-.80,.78)); EY=[V((s*.100,-.835,1.115)) for s in(-1,1)]; ER=.064; BACK=V((0,.20,.345)); LIPZ=.627
def field():
    from skimage.measure import marching_cubes
    h=.0075; x=np.arange(-.33,.3301,h); y=np.arange(-1.03,1.05,h); z=np.arange(-.03,.87,h); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]
    u=np.clip((Y+.62)/1.60,0,1); hw=.265*np.sqrt(np.clip(1-(2*np.clip((Y+.16)/1.62+.02,-.5,.5))**2,0,1))   # the foot, a long leaf shape
    d=ell(X,Y,Z,(0,.10,.030),(.262,.84,.075)); d=smin(d,ell(X,Y,Z,(0,.12,.13),(.200,.66,.190)),.07); d=smin(d,ell(X,Y,Z,(0,.20,.20),(.205,.36,.165)),.06)    # foot, body, the hump that carries things
    d=smin(d,cone(X,Y,Z,(0,-.12,.17),(0,-.50,.30),.170,.150),.10); d=smin(d,cone(X,Y,Z,(0,-.50,.30),(0,-.735,.62),.148,.118),.09); d=smin(d,ell(X,Y,Z,HEAD,(.142,.170,.126)),.05); d=smin(d,ell(X,Y,Z,(0,-.885,.622),(.122,.100,.075)),.05)
    for s in(-1,1): d=smin(d,cone(X,Y,Z,(s*.070,-.835,.755),(s*.080,-.840,.830),.036,.027),.03); d=smin(d,cone(X,Y,Z,(s*.088,-.930,.590),(s*.130,-.995,.535),.021,.016),.02)      # roots of the stalks, small feelers
    rr=np.sqrt(((X)/.215)**2+((Y-.20)/.33)**2); d=smin(d,np.sqrt(((rr-1)*.25)**2+(Z-.335)**2)-.030,.035)      # the collar round the load
    line=LIPZ+1.5*np.clip(np.abs(X)-.02,0,1)**2; w=np.maximum(np.abs(Z-line)-.0065,(Y+.868)); w=np.maximum(w,np.abs(X)-.112); d=np.maximum(d,-w); d=np.maximum(d,-ell(X,Y,Z,(0,-.875,.628),(.092,.078,.022)))
    d=np.maximum(d,-Z)
    v,f,_,_=marching_cubes(d,0,spacing=(h,)*3); v+=np.array([x[0],y[0],z[0]]); return v,f
def skin():
    m=mat('SnailSkin',(.4,.3,.2),.30,Coat_Weight=.55,Coat_Roughness=.12,Subsurface_Weight=.12,Subsurface_Scale=.02); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; A=lambda n:(lambda q:(setattr(q,'attribute_name',n),q)[1])(N.new('ShaderNodeAttribute'))
    a=A('rest'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.62,1); L.new(a.outputs['Vector'],mp.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=62; L.new(mp.outputs[0],v.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); L.new(v.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.175,.115,.062,1); e[1].position=.30; e[1].color=(.40,.285,.155,1)
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],n.inputs[0]); k=N.new('ShaderNodeMapRange'); k.inputs[1].default_value=.3; k.inputs[2].default_value=.7; k.inputs[3].default_value=.65; k.inputs[4].default_value=1.2; L.new(n.outputs[0],k.inputs[0])
    def mix(f,x,y,mode='MIX'):
        q=N.new('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type=mode
        for i,s in((0,f),(6,x),(7,y)):
            if hasattr(s,'links'): L.new(s,q.inputs[i])
            else: q.inputs[i].default_value=s
        return q.outputs[2]
    c=mix(1.,r.outputs[0],k.outputs[0],'MULTIPLY'); c=mix(A('inside').outputs['Fac'],c,(.33,.045,.045,1))
    def M(op,x,y=0.):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,s in enumerate((x,y)):
            if hasattr(s,'links'): L.new(s,q.inputs[i])
            else: q.inputs[i].default_value=s
        return q.outputs[0]
    u=A('sh').outputs['Fac']; on=M('GREATER_THAN',A('shm').outputs['Fac'],.5); st=M('GREATER_THAN',M('FRACT',M('MULTIPLY',u,1/.092)),.5); knit=mix(st,(.80,.77,.70,1),(.012,.012,.016,1)); c=mix(on,c,knit); L.new(c,p.inputs['Base Color'])
    q=N.new('ShaderNodeMix'); q.data_type='FLOAT'; L.new(on,q.inputs[0]); q.inputs[2].default_value=.28; q.inputs[3].default_value=.92; L.new(q.outputs[0],p.inputs['Roughness']); L.new(M('MULTIPLY',M('SUBTRACT',1.,on),.55),p.inputs['Coat Weight'])
    w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=55; w.bands_direction='X'; L.new(a.outputs['Vector'],w.inputs[0]); hh=mix(on,v.outputs[0],w.outputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.010; L.new(hh,b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def path_s(P):
    """how far along the jersey a point is, from the hump to the chin"""
    A=[np.array(q) for q in((0,.10,.18),(0,-.40,.24),(0,-.74,.63))]; best=np.full(len(P),9.); S=np.zeros(len(P)); a0=0
    for a,b in zip(A,A[1:]):
        d=b-a; l=np.linalg.norm(d); u=np.clip(((P-a)@d)/l**2,0,1.15 if b is A[-1] else 1); q=np.linalg.norm(P-a-u[:,None]*d,axis=1); k=q<best; best[k]=q[k]; S[k]=a0+u[k]*l; a0+=l
    return S
def ball(r,n=30,k=18,half=False):
    P=[(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in [pi*i/k*(.5 if half else 1) for i in range(k+1)] for b in [2*pi*j/n for j in range(n)]]; F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]; return np.array(P)*r,F,n
class Snail:
    letter='s'; TALL=1.
    def __init__(s,d):
        s.d=d; f=os.path.expanduser('~/w/t/snail.pkl')
        if not os.path.exists(f): pickle.dump(field(),open(f,'wb'))
        v,F=pickle.load(open(f,'rb')); F=F.tolist(); n0=len(v); sst=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); S=path_s(v); shm=sst(.10,.11,S)*(1-sst(.905,.915,S))*sst(.075,.085,v[:,2]); S=S+.0
        # bone weights: 0 body, 1 neck, 2 head, 3 eyes
        w1=sst(-.18,-.50,v[:,1])*sst(.08,.22,v[:,2]); a=(v-np.array(NP))@np.array((HP-NP).normalized())/(HP-NP).length; w2=sst(.55,1.05,a)*(v[:,1]<-.45); W=np.zeros((n0,4)); W[:,2]=w2; W[:,1]=w1*(1-w2); W[:,0]=1-W[:,1]-W[:,2]; B=np.tile(np.arange(4),(n0,1)); Vs=[v]; Fs=list(F); mi=[0]*len(F); Bs=[B]; Ws=[W]; rest=[v]; 
        def add(P,FF,bones,w,m): k=sum(map(len,Vs)); Vs.append(np.array(P)); Fs.extend([tuple(k+q for q in t) for t in FF]); mi.extend(m if isinstance(m,list) else [m]*len(FF)); Bs.append(np.tile(bones,(len(P),1))); Ws.append(np.array(w)); rest.append(np.array(P))
        for i,s_ in enumerate((-1,1)):      # stalks
            a,b=V((s_*.074,-.838,.79)),EY[i]; P=[];w=[]; n=14; K=14
            for j in range(K+1):
                u=j/K; c=a.lerp(b,u)+V((-s_*.012*math.sin(pi*u),0,0)); r=.032-.010*math.sin(pi*min(1,u*1.05))+.012*u**4; P+=[tuple(c+V((r*math.cos(2*pi*q/n),r*math.sin(2*pi*q/n),0))) for q in range(n)]; z=u*u*(3-2*u); w+=[(1-z,z)]*n
            pad=lambda w:[(p,q,0,0) for p,q in w]; add(P,[(j*n+q,j*n+(q+1)%n,(j+1)*n+(q+1)%n,(j+1)*n+q) for j in range(K) for q in range(n)],(2,3,0,0),pad(w),0)
        for i in(0,1):                       # eyes look along -Y at rest; bones 4,5. lids 6,7 above, 8,9 below
            P,FF,n=ball(ER); Q=np.stack([P[:,0],-P[:,2],P[:,1]],1); a=np.arccos(np.clip(P[:,2]/ER,-1,1)); add(Q+np.array(EY[i]),FF,(4+i,0,0,0),[(1,0,0,0)]*len(P),[2 if a[t[2]]<.40 else 3 if a[t[2]]<.74 else 1 for t in FF])
            P,FF,n=ball(ER*1.07,half=True); add(P+np.array(EY[i]),FF,(6+i,0,0,0),[(1,0,0,0)]*len(P),0); add(P*np.array([1,1,-1])+np.array(EY[i]),FF,(8+i,0,0,0),[(1,0,0,0)]*len(P),0)
        VV=np.concatenate(Vs); w_=mat('SnEyeW',(.90,.87,.80),.12,Coat_Weight=1.); pu=mat('SnPupil',(.004,.004,.005),.05,Coat_Weight=1.); ir=mat('SnIris',(.30,.13,.02),.1,Coat_Weight=1.); s.sk=Skinned('snail',VV,Fs,np.concatenate(Bs),np.concatenate(Ws),10,None,[skin(),w_,pu,ir],mi); me=s.sk.ob.data; N=len(VV); s.rig=s.sk.rig; s.ob=s.sk.ob; z=lambda a:np.concatenate([a,np.zeros(N-n0)]).astype(np.float32)
        me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.concatenate(rest).astype(np.float32).ravel()); me.attributes.new('sh','FLOAT','POINT').data.foreach_set('value',z(S)); me.attributes.new('shm','FLOAT','POINT').data.foreach_set('value',z(shm))
        line=LIPZ+1.5*np.clip(np.abs(v[:,0])-.02,0,1)**2; ins=((np.abs(v[:,0])<.108)&(np.abs(v[:,2]-line)<.030)&(v[:,1]>-.955)&(v[:,1]<-.780)&(v[:,2]>.55)).astype(float); tri=v[np.array(F)]; k=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nr=np.zeros_like(v); [np.add.at(nr,np.array(F)[:,i],k) for i in range(3)]; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9; C=v-np.array([0,-.80,.66]); C/=np.linalg.norm(C,axis=1,keepdims=True)+1e-9; out=(nr*C).sum(1); s.flip=np.median(out)<0; out=-out if s.flip else out; ins*=(out<.45); me.attributes.new('inside','FLOAT','POINT').data.foreach_set('value',z(ins))
        # shapes
        jw=sst(-.80,-.875,v[:,1])*(v[:,2]<line)*sst(.50,.575,v[:,2]); hy,hz=-.80,.645
        def jaw(deg,nx=1.,fwd=0.):
            a=math.radians(deg)*jw; y,zz=v[:,1]-hy,v[:,2]-hz; o=v.copy(); o[:,1]=hy+y*np.cos(a)-zz*np.sin(a); o[:,2]=hz+y*np.sin(a)+zz*np.cos(a)
            lipw=np.exp(-((v[:,2]-LIPZ)/.055)**2)*sst(-.84,-.93,v[:,1]); o[:,0]*=1-(1-nx)*lipw; o[:,1]-=fwd*lipw; return o
        cor=np.exp(-((np.abs(v[:,0])-.105)/.045)**2-((v[:,2]-.64)/.05)**2)*sst(-.78,-.86,v[:,1]); sm=v.copy(); sm[:,2]+=.034*cor; sm[:,0]+=np.sign(v[:,0])*.012*cor; fr=v.copy(); fr[:,2]-=.034*cor
        hwid=.262*np.sqrt(np.clip(1-((v[:,1]-.10)/.84)**2,.02,1)); ed=np.clip(np.abs(v[:,0])/hwid,0,1)**2*(1-sst(.03,.11,v[:,2])); 
        def wave(ph): o=v.copy(); q=np.sin(v[:,1]*2*pi/.23+ph); o[:,2]+=.013*(q+.6)*ed*(v[:,2]>.004); o[:,0]*=1+.045*q*ed; return o
        s.ob.shape_key_add(name='Basis')
        for nm,P in dict(aa=jaw(27),ee=jaw(11,1.08),oo=jaw(17,.62,.018),mm=jaw(-3),ff=jaw(4),smile=sm,frown=fr,w1=wave(0),w2=wave(pi/2)).items():
            k=s.ob.shape_key_add(name=nm); q=VV.copy(); q[:n0]=P; k.data.foreach_set('co',q.astype(np.float32).ravel()); k.slider_min=-1; k.slider_max=2; k.value=0
        s.extras(); s.parts={'body':s.ob}; s.at=V((*d['at'],d.get('z',0))); s.yaw=math.radians(d.get('yaw',0)); s.v=d.get('v',.03); s.blk=d.get('blinks',[])
    def stick(s,o,bone):
        """a stiff thing carried by one bone"""
        o.parent=s.rig; o.parent_type='OBJECT'; g=o.vertex_groups.new(name=f'b{bone}'); g.add(range(len(o.data.vertices)),1,'REPLACE'); m=o.modifiers.new('Rig','ARMATURE'); m.object=s.rig; return o
    def extras(s):
        k=mat('MaskCloth',(.010,.010,.013),.75,Sheen_Weight=.3); P=[];F=[]; nt=56; nr=5
        for i,sg in enumerate((-1,1)):
            c=EY[i]
            for a in range(nt):
                th=2*pi*a/nt; dx,dz=math.cos(th),math.sin(th); o=.2   # outline: a pointed oval round this eye, joined to its twin at the nose
                for R in np.linspace(.066,.25,60):
                    x=dx*R; z=dz*R; X=sg*x+c.x*sg; X=abs(c.x)+x*1. ; H=.090 if X<.11 else .090*max(0,1-((X-.11)/.135)**2)**.5
                    H=min(H,.046+X*.75); 
                    if abs(z-(X-.1)*.12)>H or X<0: break
                    o=R
                for j in range(nr): R=.066+(max(o,.070)-.066)*j/(nr-1); X=abs(c.x)+dx*R; P.append((sg*X,c.y-.010+.9*max(0,X-.10)**1.6,c.z+dz*R))
            q=i*nt*nr; F+=[(q+a*nr+j,q+a*nr+j+1,q+((a+1)%nt)*nr+j+1,q+((a+1)%nt)*nr+j) for a in range(nt) for j in range(nr-1)]
        o=mesh('mask',P,F,k); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.007; m.offset=0; s.stick(o,3)
        for sg in(-1,1):      # ties: round the back to a knot, and two tails
            pts=[(sg*.215,-.812,1.128),(sg*.200,-.740,1.126),(sg*.110,-.685,1.120),(0,-.672,1.115),(sg*.030,-.650,1.075),(sg*.055,-.620,1.005),(sg*.050,-.600,.945)]; Q=[]; 
            for a,b in zip(pts,pts[1:]): Q+=[tuple(V(a).lerp(V(b),u/4)) for u in range(4)]
            Q.append(pts[-1]); PP=[]; [PP.extend([(x,y,z-.012),(x,y,z+.012)]) for x,y,z in Q]; o=mesh('tie',PP,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1)],k); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.004; s.stick(o,3)
        wool=mat('Beanie',(.010,.010,.012),.98); t=wool.node_tree; w=t.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=30; g=t.nodes.new('ShaderNodeAttribute'); g.attribute_name='ang'; P=[];F=[];ang=[]; n=72; prof=[(1.03,-.012),(1.06,.0),(1.06,.030),(1.0,.036),(.97,.05),(.88,.085),(.70,.115),(.42,.135),(.02,.142)]
        for r,z in prof:
            for j in range(n): a=2*pi*j/n; rb=1+.012*math.cos(a*36); q=Matrix.Rotation(.30,3,'X')@V((.122*r*rb*math.cos(a),.112*r*rb*math.sin(a),z*1.15)); P.append(tuple(V((0,-.735,.762))+q))
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; o=mesh('beanie',P,F,wool); s.stick(o,2)
        gold=mat('GoldTooth',(.95,.62,.16),.18,1.); o=base.box((.030,-.952,.612),(.050,-.944,.634),gold,'tooth',.003); s.stick(o,2)
        if s.d.get('cig') is not None:
            o=tube([(.070,-.935,.640),(.092,-.985,.640),(.118,-1.045,.644)],[.0072]*3,mat('CigW',(.86,.84,.78),.7),12); s.stick(o,2); o=tube([(.070,-.935,.640),(.084,-.966,.640)],[.0076]*2,mat('CigF',(.75,.42,.14),.7),12); s.stick(o,2); o=tube([(.118,-1.045,.644),(.123,-1.056,.645)],[.0074,.006],mat('Ember',(1,.16,.01),.6,emit=9),12); s.stick(o,2)
    # ---- where things are
    def pos(s,t): return s.at+Matrix.Rotation(s.yaw,3,'Z')@V((0,-s.v*t-(s.d['go'](t) if 'go' in s.d else 0),0))
    def world(s,t): M=Matrix.Rotation(s.yaw,4,'Z'); M.translation=s.pos(t); return M
    def pose(s,t):
        d=s.d; W=s.world(t); L=W.inverted(); nod=2.5*math.sin(t*1.7)*(.5+min(1,s.v*20)); yw=pt=0
        if 'look' in d:
            q=d['look'](t); p,w=q; e=L@V(p)-V((0,-.80,1.0)); yw=max(-115,min(115,math.degrees(math.atan2(e.x,-e.y))))*w; pt=max(-45,min(45,math.degrees(math.atan2(e.z,math.hypot(e.x,e.y)))))*w
        e=curve(d['face']['tilt'],t) if 'tilt' in d.get('face',{}) else 0; R=lambda y,p,r=0:(Matrix.Rotation(math.radians(y),4,'Z')@Matrix.Rotation(math.radians(-p),4,'X')@Matrix.Rotation(math.radians(r),4,'Y'))
        about=lambda c,M:Matrix.Translation(c)@M@Matrix.Translation(-c); N=about(NP,R(yw*.38,pt*.10+nod*.6,e*.4)); H=N@about(HP,R(yw*.38,pt*.40-nod*.4,e*.6)); st=curve(d['face']['stretch'],t) if 'stretch' in d.get('face',{}) else 0
        E=H@about(EP,Matrix.Translation((0,0,.11*st))@R(yw*.06,pt*.10,2.2*math.sin(t*1.3+1))); return W,N,H,E,(yw*.18,pt*.40)
    def mouth(s,t): W,N,H,E,_=s.pose(t); return W@H@V((0,-.93,.74))
    def eyes(s,t): W,N,H,E,_=s.pose(t); return W@E@V((0,-.85,1.1))
    def bake(s,fr,T,vo):
        d=s.d; fc=d.get('face',{}); g=lambda k,t,z=0.:curve(fc[k],t) if k in fc else z; KB=s.ob.data.shape_keys.key_blocks
        for f in fr:
            t=T(f); W,N,H,E,(gy,gp)=s.pose(t); I=Matrix.Identity(4); s.rig.location=W.translation; s.rig.rotation_euler=(0,0,s.yaw); s.rig.keyframe_insert('location',frame=f); s.rig.keyframe_insert('rotation_euler',frame=f)
            bl=min(1,max([0]+[1-abs(t-b)/.11 for b in s.blk])*1.4); lid=g('lid',t,.30); up=lid+(1-lid)*bl; sh=g('shock',t); M=[I,N,H,E]; dx,dz=g('gx',t),g('gz',t)
            for i in(0,1): M.append(E@Matrix.Translation(EY[i])@Matrix.Rotation(math.radians(gy+dx),4,'Z')@Matrix.Rotation(math.radians(-gp-dz),4,'X')@Matrix.Translation(-EY[i]))
            for sg in(1,-1):
                for i in(0,1):      # upper lid: 0 leaves the eye open, 1 shuts it
                    a=(-62+122*up-18*sh)*(1 if sg>0 else 0)+(0 if sg>0 else (-30+14*sh-14*bl)*-1); tl=(8 if i else -8)*g('angry',t) if sg>0 else 0; M.append(E@Matrix.Translation(EY[i])@Matrix.Rotation(math.radians(tl),4,'Y')@Matrix.Rotation(math.radians(a),4,'X')@Matrix.Translation(-EY[i]))
            s.sk.key(f,M); m,loud=lips.mouth(vo,t,'s'); cl=max(m['mm'],m['ff']); m={k:x*1.05 for k,x in m.items()}; m['aa']=max(m['aa'],.55*loud*(1-cl)*(1-.7*m['oo'])); m['smile']=g('smile',t,.35); m['frown']=g('frown',t); m['aa']+=g('gape',t); ph=(s.v*t+(d['go'](t) if 'go' in d else 0))*2*pi/.23*1.6 if s.v or 'go' in d else 0; m['w1']=math.cos(ph)*.9; m['w2']=math.sin(ph)*.9
            for k,x in m.items(): KB[k].value=x; KB[k].keyframe_insert('value',frame=f)
def slime(sn,length,T,fr):
    """the wet track behind him"""
    m=bpy.data.materials.new('Slime'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.10; g.inputs['Color'].default_value=(.75,.85,.80,1); tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.86,.92,.88,1); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.30; L.new(tr.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); b=N.new('ShaderNodeBump'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=26; q=N.new('ShaderNodeNewGeometry'); L.new(q.outputs['Position'],n.inputs[0]); L.new(n.outputs[0],b.inputs['Height']); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.02; L.new(b.outputs[0],g.inputs['Normal']); L.new(x.outputs[0],N['Material Output'].inputs[0])
    r=random.Random(3); n=max(6,int(length/.07)); P=[]
    for i in range(n+1): y=-.3+(length+.3)*i/n; w=.235*(1+.10*math.sin(i*.9)+.07*r.uniform(-1,1))*min(1,(n-i)/5+.05); P+=[(-w,y,.0035),(-w*.5,y,.006),(w*.5,y,.006),(w,y,.0035)]
    o=mesh('slime',P,[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for i in range(n) for j in range(3)],m); o.parent=empty('sl',sn.at,math.degrees(sn.yaw)); o.visible_shadow=False; return o
