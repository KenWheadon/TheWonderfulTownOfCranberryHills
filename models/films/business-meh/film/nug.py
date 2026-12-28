"""Nug the nugget and Fry the french fry: one skin with a mouth cut into it (shape keys), ball eyes with lids, crumb brows, rubber-hose limbs. Fronts face -Y, origin at the bottom of the body."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from people import link, mat
V=Vector; pi=math.pi; ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
KEYS=dict(aa=dict(hu=.30,hl=.80,w=.92),ee=dict(hu=.24,hl=.26,w=1.12,sm=.10),oo=dict(hu=.36,hl=.42,w=.50,pk=.16),mm=dict(pk=-.05),ff=dict(hu=.10,hl=.02,w=.95),smile=dict(sm=.30,w=1.18,hu=.03,hl=.05),frown=dict(sm=-.24,w=.95),big=dict(hu=.42,hl=1.05,w=1.12))   # all as parts of the half width of the mouth
def crust(name,cols,crumb=1.):
    """fried coating: dark in the dips, pale on the crumbs, a little oil"""
    m=mat(name,cols[1],.62,Coat_Weight=.12,Coat_Roughness=.35); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; b=N.new('ShaderNodeAttribute'); b.attribute_name='hgt'
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=95; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=1.1; q.inputs[2].default_value=-.55; L.new(n.outputs[0],q.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='ADD'; L.new(q.outputs[0],s.inputs[0]); L.new(b.outputs['Fac'],s.inputs[1])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.12; e[0].color=(*cols[0],1); e[1].position=.95; e[1].color=(*cols[3],1); k=e.new(.42); k.color=(*cols[1],1); k=e.new(.68); k.color=(*cols[2],1); L.new(s.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=620; L.new(a.outputs['Vector'],v.inputs['Vector']); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=900; w.inputs['Detail'].default_value=3; L.new(a.outputs['Vector'],w.inputs[0]); x=N.new('ShaderNodeMath'); x.operation='MULTIPLY_ADD'; x.inputs[1].default_value=-.9; L.new(v.outputs[0],x.inputs[0]); L.new(w.outputs[0],x.inputs[2]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.6*crumb; u.inputs['Distance'].default_value=.0007; L.new(x.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
def nugskin(): return crust('NugCrust',((.24,.075,.012),(.56,.225,.036),(.72,.36,.075),(.84,.54,.17)))
def fryskin():
    m=mat('FrySkin',(.80,.52,.13),.48,Coat_Weight=.18,Coat_Roughness=.3); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; b=N.new('ShaderNodeAttribute'); b.attribute_name='hgt'
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=70; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.8; q.inputs[2].default_value=-.40; L.new(n.outputs[0],q.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='ADD'; L.new(q.outputs[0],s.inputs[0]); L.new(b.outputs['Fac'],s.inputs[1])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.15; e[0].color=(.82,.56,.16,1); e[1].position=.95; e[1].color=(.13,.040,.010,1); k=e.new(.45); k.color=(.74,.42,.085,1); k=e.new(.68); k.color=(.46,.19,.030,1); L.new(s.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color'])
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=420; w.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],w.inputs[0]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.45; u.inputs['Distance'].default_value=.0005; L.new(w.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
def sup(th,a,b,n): c,s=np.abs(np.cos(th)),np.abs(np.sin(th)); return 1/((s/a)**n+(c/b)**n)**(1/n)
class NugS:
    H=.058; zm=.0225; mw=.0112; Wh,Hh=.0185,.0135; eye=.0080; sx=.0098; ze=.0405; dep=.012; lump=1.; bot=0.
    def xyz(s,th,z):
        u=np.clip(z/s.H,0,1); prof=(1-np.abs(2*u-1)**2.7*.999)**(1/2.5); w=1+.055*np.sin(u*5.2+.6)-.10*u; r=sup(th,.0258*w*prof+1e-5,.0168*prof+1e-5,2.35); return np.stack([r*np.sin(th)+.0018*np.sin(u*3.1)*u,-r*np.cos(th),z],-1)
    def noise(s,p):
        a=noise.noise(V(p)*62); b=noise.noise(V(p)*170+V((3,1,7))); c=noise.noise(V(p)*430+V((9,4,2))); d=max(0,noise.noise(V(p)*300+V((1,8,5)))-.12); return .0020*a+.0011*b+.00050*c+.0024*d, .47+.28*b+.36*c+.55*d-.25*max(0,-a)
class FryS:
    H=.122; zm=.0765; mw=.0076; Wh,Hh=.0112,.0090; eye=.0056; sx=.0062; ze=.0935; dep=.008; lump=.4; bot=.0
    def xyz(s,th,z):
        u=np.clip(z/s.H,0,1); prof=(1-np.abs(2*u-1)**26*.999)**(1/7); w=1+.05*np.sin(u*7+1)-.05*u; r=sup(th,.0128*w*prof+1e-5,.0118*w*prof+1e-5,6.5); b=np.maximum(0,u-.35); return np.stack([r*np.sin(th)+.012*b*b+.0016*np.sin(u*5),-r*np.cos(th)+.022*b*b,z],-1)
    def noise(s,p):
        a=noise.noise(V(p)*55); b=noise.noise(V(p)*190+V((3,1,7))); u=p[2]/s.H; return .0007*a+.00035*b, .30+.16*b+.10*a+max(0,(u-.90)/.10)*.55+max(0,(.05-u)/.05)*.4
def hose(who):
    m=mat('Hose_'+who,(.50,.235,.055) if who=='n' else (.70,.44,.10),.6); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=16; w.inputs['Detail'].default_value=5; L.new(g.outputs['Generated'],w.inputs[0]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.7; u.inputs['Distance'].default_value=.0009; L.new(w.outputs[0],u.inputs['Height']); L.new(u.outputs[0],N['Principled BSDF'].inputs['Normal']); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; c=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value; e[0].position=.32; e[0].color=(c[0]*.6,c[1]*.5,c[2]*.4,1); e[1].position=.66; e[1].color=(c[0]*1.35,c[1]*1.5,c[2]*1.7,1); L.new(w.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); return m
class Critter:
    def __init__(s,S,skin,limb,who):
        s.S=S; s.who=who; H,mw=S.H,S.mw; Rf=float(np.linalg.norm(S.xyz(np.array(0.),np.array(S.zm))[:2])); rx=.0258 if who=='n' else .0128
        # columns: x across the front, then round the back
        def th_of(x): return np.arctan2(x,Rf)      # param on the front: straight ahead
        nf,nh,nb=30,22,(70 if who=='n' else 60); xf=np.linspace(-S.Wh,S.Wh,nf+1); a0=float(th_of(S.Wh)); thb=a0+(2*pi-2*a0)*np.linspace(0,1,nb+1)[1:-1]; TH=np.concatenate([th_of(xf),thb]); nc=len(TH)
        z0,z1=S.zm-S.Hh,S.zm+S.Hh; dz=2*S.Hh/nh; lo=np.linspace(0,1,max(6,int(z0/dz))+1)[:-1]*z0; hi=z1+np.linspace(0,1,max(6,int((H-z1)/dz))+1)[1:]*(H-z1); e=.0006; Z=np.concatenate([np.maximum(lo,e*.2),np.linspace(z0,z1,nh+1),np.minimum(hi,H-e*.2)]); j0=len(lo); nr=len(Z)
        T=[];ZZ=[];part=[];F=[];M=[]; idx=np.full((nr,nc),-1)
        def add(t,z,p): T.append(t); ZZ.append(z); part.append(p); return len(T)-1
        for j in range(nr):
            for i in range(nc):
                if j0<j<j0+nh and 0<i<nf: continue
                idx[j,i]=add(TH[i],Z[j],(0,0,0))
        for j in range(nr-1):
            for i in range(nc):
                if j0<=j<j0+nh and i<nf: continue
                k=(i+1)%nc; F.append((idx[j,i],idx[j,k],idx[j+1,k],idx[j+1,i])); M.append(0)
        F.append(tuple(idx[0][::-1])); M.append(0); F.append(tuple(idx[-1])); M.append(0)
        loop=[idx[j0,i] for i in range(nf+1)]+[idx[j,nf] for j in range(j0+1,j0+nh)]+[idx[j0+nh,i] for i in range(nf,-1,-1)]+[idx[j,0] for j in range(j0+nh-1,j0,-1)]; m=len(loop); bx=np.array([Rf*math.tan(T[k]) for k in loop]); bz=np.array([ZZ[k]-S.zm for k in loop]); ph=np.arctan2(bz/S.Hh,bx/S.Wh)
        # spread the lip points evenly round the mouth
        K=13; s.K=K; rings=[np.array(loop)]
        for k in range(1,K+1): rings.append(np.array([add(k,q,(1,k/K,q)) for q in range(m)]))
        CK=6
        for k in range(1,CK+1): rings.append(np.array([add(k,q,(2,k/CK,q)) for q in range(m)]))
        for q,(A,B) in enumerate(zip(rings,rings[1:])):
            for i in range(m): F.append((A[i],A[(i+1)%m],B[(i+1)%m],B[i])); M.append(0 if q<K-1 else 1 if q>=K else 0)
        F.append(tuple(rings[-1])); M.append(1); n=len(T); s.n=n; s.Rf=Rf
        P0=np.zeros((n,3)); body=np.array([p[0]==0 for p in part]); t_,z_=np.array(T,float),np.array(ZZ,float); P0[body]=S.xyz(t_[body],z_[body]); s.rings,s.bx,s.bz,s.ph,s.m,s.CK=rings,bx,bz,ph,m,CK
        def front(x,z): return S.xyz(np.arctan2(x,Rf),z+S.zm)
        def shape(hu=0,hl=0,w=1.,sm=0,pk=0):
            hu,hl=hu*mw+.00022,hl*mw+.00022; P=P0.copy(); c,sn=np.cos(ph),np.sin(ph); lx=mw*w*np.sign(c)*np.abs(c)**.85; arc=lambda x:sm*mw*((np.abs(x)/mw)**1.8-.30); lz=np.where(sn>0,hu,hl)*np.sign(sn)*np.abs(sn)**.9+arc(lx)
            rx=mw*np.sign(c)*np.abs(c)**.85; rz=.00022*sn          # the lips at rest
            for k in range(1,K+1):
                u=k/K; g=u**1.25; x=bx*(1-g)+rx*g; z=bz*(1-g)+rz*g; f=ss(0,1,u)**.9; X=x+(lx-rx)*f; Z_=z+(lz-rz)*f; Q=front(X,Z_); d=np.stack([Q[:,0],Q[:,1],0*Q[:,0]],1); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
                puff=mw*(.055*math.exp(-((u-.86)/.09)**2)-.10*max(0,(u-.93)/.07)**2)+pk*mw*f; P[rings[k]]=Q+d*puff
            L=P[rings[K]]; cz=(L[:,2].max()+L[:,2].min())/2; open_=min(1,(hu+hl)/(.5*mw))
            for k in range(1,CK+1):
                u=k/CK; y=S.dep*(1-(1-u)**2)*(.35+.65*open_); sc=1+.10*math.sin(u*pi)*open_-(.55*max(0,u-.45)/.55); Q=L.copy(); Q[:,0]*=sc; Q[:,2]=cz+(Q[:,2]-cz)*sc; Q[:,1]+=y+.0002; P[rings[K+k]]=Q
            return P
        base=shape(); D=np.zeros(n); Hg=np.zeros(n); lipd=np.zeros(n)
        for i in range(n):
            p=part[i]; 
            if p[0]==2: Hg[i]=.4; continue
            d,h=S.noise(base[i]); k=1-(.80*max(0,(p[1]-.72)/.28) if p[0]==1 else 0); D[i]=d*k; Hg[i]=h-(.22*max(0,(p[1]-.80)/.20) if p[0]==1 else 0)
        cen=np.stack([0*base[:,0],0*base[:,1],np.clip(base[:,2],.35*H*0+.012,H-.012)],1); dr=base-cen; dr/=np.linalg.norm(dr,axis=1,keepdims=True)+1e-9
        me=bpy.data.meshes.new('body_'+who); B=base+dr*D[:,None]; me.from_pydata(B.tolist(),[],[tuple(int(x) for x in f) for f in F]); me.polygons.foreach_set('material_index',M); me.shade_smooth()
        for x in(skin,mat('NugMouth',(.16,.018,.014),.45,Coat_Weight=.3)): me.materials.append(x)
        me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',(base+[0,0,0 if who=='n' else .5]).astype(np.float32).ravel()); me.attributes.new('hgt','FLOAT','POINT').data.foreach_set('value',Hg.astype(np.float32))
        s.root=link(bpy.data.objects.new('root_'+who,None)); s.root.rotation_mode='QUATERNION'; o=s.o=link(bpy.data.objects.new('body_'+who,me)); o.parent=s.root; o.shape_key_add(name='Basis'); s.kb={}
        for k,v in KEYS.items(): b=o.shape_key_add(name=k); b.data.foreach_set('co',(shape(**v)+dr*D[:,None]).astype(np.float32).ravel()); b.slider_max=2; b.slider_min=-1; b.value=0; s.kb[k]=b
        s.front=front; s.teeth(front); s.eyes(who,skin,front)
        if who=='f': s.salt(S)
        s.limbm=limb; s.L={}; s.hosem=hose(who)
        s.last={}
    def teeth(s,front):
        """two buck teeth under the upper lip and a tongue that goes down with the jaw"""
        mw=s.S.mw; tm=mat('NugTeeth',(.93,.90,.80),.22,Coat_Weight=.6); tg=mat('NugTongue',(.62,.10,.09),.35,Coat_Weight=.5); yl=float(front(np.array(0.),np.array(0.))[1])
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=28,ring_count=16); t=bpy.context.object; t.name='tongue'; t.data.shade_smooth(); t.data.materials.append(tg); t.scale=(mw*.58,mw*.55,mw*.24); t.parent=s.root; s.tongue=t; t.location=(0,yl+mw*.72,s.S.zm-mw*.25); s.t0=t.location.copy(); s.T=[]
        for x in((-.21,.21) if s.who=='n' else (-.44,-.15,.15,.44)):
            w=.38 if s.who=='n' else .27; bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.data.transform(Matrix.Diagonal((mw*w,mw*.15,mw*(.46 if s.who=='n' else .36),1))); q.data.materials.append(tm); b=q.modifiers.new('b','BEVEL'); b.width=mw*.07; b.segments=4; q.data.shade_smooth(); q.parent=s.root; q.location=(x*mw,yl+mw*.24+abs(x)*mw*.12,s.S.zm+mw*(.02 if s.who=='n' else .0)); q.rotation_euler=(0,0,x*.5); s.T.append((q,q.location.copy()))
    def salt(s,S):
        r=random.Random(4); m=mat('Salt',(.95,.94,.90),.15,Coat_Weight=1.); P=[];F=[]
        for i in range(90):
            th=r.uniform(-1.6,1.6); z=r.uniform(.02,S.H-.004); 
            if abs(th)<.9 and S.zm-.012<z<S.ze+.009: continue
            p=S.xyz(np.array(th),np.array(z)); q=Quaternion((r.random(),r.random(),r.random(),r.random())).normalized().to_matrix(); a=r.uniform(.0003,.00055); k=len(P); P+=[tuple(V(p)+q@V((x*a,y*a,w*a))) for x in(-1,1) for y in(-1,1) for w in(-1,1)]; F+=[tuple(k+j for j in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
        me=bpy.data.meshes.new('salt'); me.from_pydata(P,[],F); me.materials.append(m); link(bpy.data.objects.new('salt',me)).parent=s.root
    def eyes(s,who,skin,front):
        S=s.S; r=S.eye; w=mat('EyeW',(.90,.88,.83),.10,Coat_Weight=1.); ir=mat('Iris_'+who,(.20,.075,.018) if who=='n' else (.10,.16,.20),.2,Coat_Weight=1.); pu=mat('Pupil',(.004,.004,.005),.06,Coat_Weight=1.)
        def ball(rad,rings,seg,cut):
            P=[(0,-rad,0)];F=[];M=[]
            for i in range(1,rings+1): a=cut*i/rings; P+=[(rad*math.sin(a)*math.cos(2*pi*j/seg),-rad*math.cos(a),rad*math.sin(a)*math.sin(2*pi*j/seg)) for j in range(seg)]
            for j in range(seg): F.append((0,1+j,1+(j+1)%seg)); M.append(0)
            for i in range(rings-1):
                for j in range(seg): F.append((1+i*seg+j,1+(i+1)*seg+j,1+(i+1)*seg+(j+1)%seg,1+i*seg+(j+1)%seg)); M.append(i+1)
            return P,F,M
        P,F,M=ball(r,30,36,pi*.75); me=bpy.data.meshes.new('eye'); me.from_pydata(P,[],F); [me.materials.append(x) for x in(w,ir,pu)]; me.polygons.foreach_set('material_index',[2 if i<=3 else 1 if i<=7 else 0 for i in M]); me.shade_smooth()
        P,F,M=ball(r*1.09,14,36,pi/2); lid=bpy.data.meshes.new('lid'); lid.from_pydata(P,[],F); lid.materials.append(skin); lid.shade_smooth(); lid.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); lid.attributes.new('hgt','FLOAT','POINT').data.foreach_set('value',np.full(len(P),.42 if who=='n' else .52,np.float32)); s.E=[]
        for sx in(-1,1):
            q=front(np.array(sx*S.sx),np.array(S.ze-S.zm)); at=V(q)+V((0,r*.36,0)); yw=sx*(.16 if who=='n' else .10); e=link(bpy.data.objects.new('eyebase',None)); e.parent=s.root; e.location=at; e.rotation_euler=(0,0,yw); b=link(bpy.data.objects.new('eye',me)); b.parent=e; b.rotation_mode='XYZ'; U=link(bpy.data.objects.new('lidU',lid)); D=link(bpy.data.objects.new('lidD',lid))
            for o in(U,D): o.parent=e; o.rotation_mode='QUATERNION'; k=o.modifiers.new('s','SOLIDIFY'); k.thickness=r*.13; k.offset=1
            D.scale=(.985,)*3; br=s.blob('brow',(r*.92,r*.24,r*.21),skin,sx*3+7,.62 if who=='n' else .95); br.parent=e; br.rotation_mode='XYZ'; s.E.append((sx,e,b,U,D,yw,br,at))
    def blob(s,name,R,m,seed=1,hg=.5,k=1.):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=18); o=bpy.context.object; o.name=name; P=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); h=[]; Q=[]
        for p in P: q=V(p*np.array(R)); a=noise.noise(q*300+V((seed,0,0))); b=noise.noise(q*700+V((0,seed,0))); Q.append(q+V(p)*(.0006*a+.0004*b)*k*min(1,max(R)/.004)); h.append(hg+.25*a+.35*b)
        o.data.vertices.foreach_set('co',np.array([tuple(q) for q in Q],np.float32).ravel()); o.data.shade_smooth(); o.data.materials.append(m); o.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',(np.array([tuple(q) for q in Q])+[seed,0,0]).astype(np.float32).ravel()); o.data.attributes.new('hgt','FLOAT','POINT').data.foreach_set('value',np.array(h,np.float32)); return o
    def limb(s,n,r,kind):
        """a hose through four moving points with a mitten or a foot on the end"""
        if n in s.L: return s.L[n]
        cu=bpy.data.curves.new('hose_'+n,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.use_fill_caps=True; sp=cu.splines.new('NURBS'); sp.points.add(3); sp.use_endpoint_u=True; sp.order_u=3; sp.resolution_u=10; cu.materials.append(s.hosem); o=link(bpy.data.objects.new('hose_'+n,cu)); e=link(bpy.data.objects.new('end_'+n,None)); e.rotation_mode='QUATERNION'; sd=1 if n[-1]=='L' else -1
        if kind=='hand':
            L=[s.blob('palm',(r*1.55,r*1.0,r*1.75),s.limbm,3)]; L[0].location=(0,0,r*1.1)
            for x,a in((-1.05,-.30),(0,0),(1.05,.30)): q=s.blob('fin',(r*.56,r*.56,r*1.35),s.limbm,x+9); q.location=(x*r*1.0,0,r*3.2); q.rotation_euler=(0,a,0); L.append(q)
            q=s.blob('thumb',(r*.60,r*.60,r*1.2),s.limbm,13); q.location=(-sd*r*1.9,0,r*1.5); q.rotation_euler=(0,-sd*1.0,0); L.append(q)
        else: q=s.blob('foot',(r*1.9,r*3.2,r*1.35),s.limbm,5); q.location=(0,-r*1.6,r*1.0); L=[q]
        for q in L: q.parent=e
        s.L[n]=(o,sp,e); return s.L[n]
    def reach(s,f,n,A,B,Ln,pole,r,kind,R=None):
        o,sp,e=s.limb(n,r,kind); d=B-A; D=d.length
        if D>Ln: B=A+d*(Ln/D); d=B-A; D=Ln
        dn=d.normalized() if D>1e-6 else V((0,0,-1)); pl=(pole-dn*pole.dot(dn)); pl=pl.normalized() if pl.length>1e-6 else V((0,-1,0)); h=.62*math.sqrt(max(0,Ln*Ln-D*D)); pts=(A,A+d*.33+pl*h,A+d*.67+pl*h,B)
        for p,q in zip(sp.points,pts): p.co=(*q,1); p.keyframe_insert('co',frame=f)
        if R is None: ax=(B-pts[2]).normalized(); R=ax.to_track_quat('Z','Y').to_matrix() if ax.length>.1 else Matrix.Identity(3)
        q=R.to_quaternion() if hasattr(R,'to_quaternion') else R; 
        if n in s.last and s.last[n].dot(q)<0: q.negate()
        s.last[n]=q; e.location=B; e.rotation_quaternion=q; e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f); return B
    def pose(s,f,M,val,look=(0,0),lid=0.,low=0.,brow=(0,0),wide=0.,wink=0.):
        """brow=(up, slant: + worried, - cross). look=(to his left +x, up)"""
        l,q,sc=M.decompose(); o=s.root
        if 'root' in s.last and s.last['root'].dot(q)<0: q.negate()
        s.last['root']=q; o.location,o.rotation_quaternion,o.scale=l,q,sc; [o.keyframe_insert(p,frame=f) for p in('location','rotation_quaternion','scale')]
        for k,b in s.kb.items(): b.value=val.get(k,0); b.keyframe_insert('value',frame=f)
        mw=s.S.mw; dn=sum(v*KEYS[k].get('hl',0) for k,v in val.items() if k in KEYS)*mw; up=sum(v*KEYS[k].get('hu',0) for k,v in val.items() if k in KEYS)*mw; nw=1-.45*max(0,val.get('oo',0)); s.tongue.location=s.t0+V((0,0,-dn*.72)); s.tongue.scale=(mw*.58*nw,mw*.55,mw*(.10+.18*min(1,(up+dn)/(.5*mw)))); s.tongue.keyframe_insert('location',frame=f); s.tongue.keyframe_insert('scale',frame=f); op=min(1,(up+dn)/(.40*mw))
        for t,p in s.T: t.location=V((p.x*nw,p.y+mw*.10*(1-op),p.z+up*.95)); t.scale=(nw,1,.25+.75*op); t.keyframe_insert('location',frame=f); t.keyframe_insert('scale',frame=f)
        r=s.S.eye
        for sx,e,b,U,D,yw,br,at in s.E:
            ld=min(1,max(lid,wink if sx>0 else 0)); e.scale=(1+wide*.14,)*3; e.keyframe_insert('scale',frame=f); b.rotation_euler=(math.radians(-24*look[1]),0,math.radians(30*look[0])-yw*.8); b.keyframe_insert('rotation_euler',frame=f)
            sl=brow[1]; a=math.radians(90+62*(1-ld)-60*ld-14*0); d=math.radians(90+58*(1-low)-32*ld); ro=Quaternion((0,1,0),sx*math.radians(16)*sl*(1-ld*.6)); U.rotation_quaternion=ro@Quaternion((1,0,0),-a); D.rotation_quaternion=Quaternion((1,0,0),d); U.keyframe_insert('rotation_quaternion',frame=f); D.keyframe_insert('rotation_quaternion',frame=f)
            br.location=(sx*r*.10,-r*(.55-.22*max(0,brow[0])),r*(1.22+.26*brow[0]+.14*wide-.18*ld)); br.rotation_euler=(-.35,sx*(.12+.50*sl),0); br.keyframe_insert('location',frame=f); br.keyframe_insert('rotation_euler',frame=f)
class Nug(Critter):
    ARM=.036; LEG=.024; HIP=.019
    def __init__(s): sk=nugskin(); super().__init__(NugS(),sk,crust('NugLimb',((.30,.10,.016),(.58,.25,.045),(.72,.37,.08),(.84,.54,.17)),.8),'n')
    def limbs(s,f,M,hands,feet,poles=None):
        """hands: L,R points in body space (x to his own left); feet: L,R world matrices (sole, toes to -Y)"""
        R=M.to_3x3()
        for n,sx in(('L',1),('R',-1)):
            h=hands[0 if n=='L' else 1]; A=M@V((sx*.0235,-.002,.030)); B=M@V(h); s.reach(f,'arm'+n,A,B,s.ARM,R@(poles[0 if n=='L' else 1] if poles else V((sx*.6,.5,-.7))),.0024,'hand')
            F=feet[0 if n=='L' else 1]; A=M@V((sx*.0105,0,.004)); s.reach(f,'leg'+n,A,F@V((0,.001,.004)),s.LEG,R@V((sx*.25,-1,.1)),.0029,'foot',F.to_3x3().normalized())
class Fry(Critter):
    ARM=.050
    def __init__(s): sk=fryskin(); super().__init__(FryS(),sk,sk,'f')
    def arms(s,f,M,hands,poles):
        R=M.to_3x3()
        for i,(n,sx) in enumerate((('L',1),('R',-1))): s.reach(f,'farm'+n,M@V((sx*.0120,-.001,.060)),M@V(hands[i]),s.ARM,R@V(poles[i]),.0021,'hand')
def plain(seed,m=None):
    """a nugget that is only a nugget"""
    m=m or nugskin(); r=random.Random(seed); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=72,ring_count=44); o=bpy.context.object; o.name='plain'; n=len(o.data.vertices); P=np.empty(n*3); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); S=NugS(); R=np.array([.0255,.0265,.0145])*[r.uniform(.9,1.08),r.uniform(.9,1.08),1.]; Q=[];h=[]; off=V((seed*1.7,seed*.9,0))
    for p in P:
        e=np.sign(p)*np.abs(p)**.82; q=e*R*(1+.10*noise.noise(V(p)*1.3+off)); d,g=S.noise(tuple(V(q)+off)); Q.append(q+p*d*1.1); h.append(g)
    Q=np.array(Q); o.data.vertices.foreach_set('co',Q.astype(np.float32).ravel()); o.data.shade_smooth(); o.data.materials.append(m); o.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',(Q+np.array(off)).astype(np.float32).ravel()); o.data.attributes.new('hgt','FLOAT','POINT').data.foreach_set('value',np.array(h,np.float32)); return o
