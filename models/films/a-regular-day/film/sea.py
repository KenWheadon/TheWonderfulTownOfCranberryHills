"""Koi and octopus, both modelled and moved from scratch."""
from base import *
from ox import T, Rx, Ry, Rz
def rotm(axis,a,p=(0,0,0)):
    m=np.array(Matrix.Rotation(a,4,Vector(axis))); return T(p)@m@T(-np.asarray(p,float))
# ---------------------------------------------------------------- koi: nose at -Y, length 1 (scale it)
KB=9
def koi_mesh():
    ys=np.linspace(0,1,30); hh=np.interp(ys,[0,.02,.06,.14,.26,.40,.55,.70,.82,.90],[.004,.030,.052,.088,.118,.125,.105,.070,.042,.036]); ww=np.interp(ys,[0,.02,.06,.14,.26,.40,.55,.70,.82,.90],[.004,.034,.055,.080,.092,.088,.068,.042,.021,.011]); ys=ys*.86
    V=[];F=[];M=[];n=26
    for y,h,w in zip(ys,hh,ww):
        for j in range(n): a=2*math.pi*j/n; V.append((w*math.sin(a),y,h*math.cos(a)*(1.0 if math.cos(a)>0 else .92)+.004))
    for i in range(len(ys)-1):
        for j in range(n): F.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n)); M.append(0)
    F.append(tuple(range(n))); M.append(0); F.append(tuple((len(ys)-1)*n+j for j in range(n))[::-1]); M.append(0)
    def fin(rows,mi=1):
        k=len(V); r=len(rows); c=len(rows[0]); V.extend(p for q in rows for p in q)
        for i in range(r-1):
            for j in range(c-1): F.append((k+i*c+j,k+(i+1)*c+j,k+(i+1)*c+j+1,k+i*c+j+1)); M.append(mi)
    L=8
    def tail(u,v): e=abs(v)**1.3; ln=.10+.17*e; return (.006*math.sin(v*9+u*6)*u,.83+u*ln,.004+v*(.030+.13*u**.8*(.55+.45*abs(v))))
    fin([[tail(i/L,-1+2*j/16) for j in range(17)] for i in range(L+1)])
    fin([[(.004*math.sin(j*2)*i/5,.27+.33*j/14+.05*i/5,.118-.05*max(0,(j/14-.45))+(.085*(1-j/14)**.8+.018)*math.sin(min(1,(j+1)/2.2)*1.57)*i/5) for j in range(15)] for i in range(6)])
    for sx in(-1,1):
        fin([[(sx*(.060+.125*i/6),.165+.06*j/8*(1-.2*i/6)+.075*i/6+.02*abs(j/8-.5),-.055-.045*i/6+.012*math.sin(j)*i/6) for j in range(9)] for i in range(7)])
        fin([[(sx*(.040+.060*i/5),.44+.05*j/6+.05*i/5,-.095-.035*i/5) for j in range(7)] for i in range(6)])
    fin([[(0,.64+.05*j/6+.05*i/5,-.066-.065*i/5) for j in range(7)] for i in range(6)])
    for sx in(-1,1):   # eyes, barbels
        k=len(V); r=.0115; c=(sx*.050,.066,.016); q=10
        for i in range(q+1):
            for j in range(q): a,b=math.pi*i/q,2*math.pi*j/q; V.append((c[0]+r*math.sin(a)*math.cos(b),c[1]+r*math.sin(a)*math.sin(b),c[2]+r*math.cos(a)))
        for i in range(q):
            for j in range(q): F.append((k+i*q+j,k+(i+1)*q+j,k+(i+1)*q+(j+1)%q,k+i*q+(j+1)%q)); M.append(2)
        k=len(V)
        for i in range(7):
            u=i/6; p=(sx*(.022+.03*u),.012+.02*u,-.02-.045*u); r=.0035*(1-.7*u)
            for j in range(5): a=2*math.pi*j/5; V.append((p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]))
        for i in range(6):
            for j in range(5): F.append((k+i*5+j,k+i*5+(j+1)%5,k+(i+1)*5+(j+1)%5,k+(i+1)*5+j)); M.append(3)
    return np.array(V),F,M
KOI=dict(kohaku=((.82,.78,.70),(.78,.13,.02),None),showa=((.80,.76,.68),(.72,.10,.02),(.012,.012,.014)),ogon=((.86,.50,.08),(.92,.42,.03),None),shiro=((.80,.78,.72),(.80,.78,.72),(.015,.015,.017)))
def koi_mats(kind,seed):
    a,b,c=KOI[kind]; m=mat('Koi'+kind,a,.22,Coat_Weight=.6,Subsurface_Weight=.12,Subsurface_Scale=.01); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; co=N.new('ShaderNodeTexCoord')
    def blot(scale,lo,hi,s):
        mp=N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed*3.7+s,seed*1.3,s*5.); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=2; n.inputs['Distortion'].default_value=.3; L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; L.new(n.outputs[0],r.inputs[0]); return r.outputs[0]
    def mix(f,x,y):
        q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(f,q.inputs[0]); 
        if hasattr(x,'links'): L.new(x,q.inputs[6])
        else: q.inputs[6].default_value=(*x,1)
        q.inputs[7].default_value=(*y,1); return q.outputs[2]
    out=mix(blot(5.5,.47,.51,0),a,b)
    if c: out=mix(blot(7,.56,.59,2),out,c)
    sp=N.new('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],sp.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.03; r.inputs[2].default_value=-.09; L.new(sp.outputs[2],r.inputs[0]); out=mix(r.outputs[0],out,tuple(min(1,x*1.05) for x in a))
    L.new(out,p.inputs['Base Color'])
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(44,30,44); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1; v.inputs['Randomness'].default_value=.25; L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],v.inputs[0]); b_=N.new('ShaderNodeBump'); b_.inputs['Strength'].default_value=.35; b_.inputs['Distance'].default_value=.004; L.new(v.outputs[0],b_.inputs['Height']); L.new(b_.outputs[0],p.inputs['Normal'])
    f=mat('KoiFin',tuple(.75*x+.25*y for x,y in zip(a,b)),.35,Alpha=.62,Subsurface_Weight=.2,Subsurface_Scale=.01); t=f.node_tree; w=t.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=22; w.bands_direction='Z'; cc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(cc.outputs['Object'],w.inputs[0]); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value=.45; r.inputs[4].default_value=.85; t.links.new(w.outputs[1],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha'])
    return [m,f,mat('KoiEye',(.01,.008,.006),.05,Coat_Weight=1.),mat('Barbel',(.75,.55,.40),.4)]
class Koi(Skinned):
    def __init__(s,kind='kohaku',seed=0):
        V,F,M=koi_mesh(); x=np.clip(V[:,1]/1.0,0,1)*(KB-1); i=np.minimum(x.astype(int),KB-2); u=x-i; u=u*u*(3-2*u); B=np.stack([i,i+1],1); W=np.stack([1-u,u],1)
        super().__init__('Koi',V,F,B,W,KB,None,koi_mats(kind,seed),M); m=s.ob.modifiers.new('s','SUBSURF'); m.levels=0; m.render_levels=1; s.ph=seed*1.7
    def swim(s,f,t,amp=1.,rate=1.5,bend=0.,flap=0.,axis='z'):
        """travelling wave down the spine; bend = turn, in degrees"""
        M=[];Q=np.eye(4); w=2*math.pi*rate
        for j in range(KB):
            u=j/(KB-1); a=math.radians(amp*(1.5+11*u*u)*math.sin(w*t+s.ph-u*4.6)+bend/KB+(amp*-2.5*math.sin(w*t+s.ph+.8) if j==0 else 0)); p=(0,u,0); Q=Q@rotm((0,0,1) if axis=='z' else (1,0,0),a,p); M.append(Q.copy())
        s.key(f,M)
# ---------------------------------------------------------------- octopus
AL,AN,AR=1.15,12,.085   # arm length, bones, root radius
HZ=.30
def octo_mesh():
    """rest: arms straight out, slightly below the head"""
    parts=[]
    def ell(c,r,tilt=0,n=28):
        v=[];f=[]
        for i in range(n+1):
            for j in range(n):
                a,b=math.pi*i/n,2*math.pi*j/n; p=np.array([r[0]*math.sin(a)*math.cos(b),r[1]*math.sin(a)*math.sin(b),r[2]*math.cos(a)]); c_,s_=math.cos(tilt),math.sin(tilt); v.append((p[0]+c[0],c_*p[1]-s_*p[2]+c[1],s_*p[1]+c_*p[2]+c[2]))
        for i in range(n):
            for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        parts.append((v,f))
    ell((0,0,HZ+.01),(.20,.19,.10)); ell((0,-.02,HZ+.14),(.150,.150,.16)); ell((0,.17,HZ+.44),(.215,.205,.32),-.50); ell((0,.07,HZ+.25),(.15,.16,.17),-.3)
    for sx in(-1,1): ell((sx*.105,-.075,HZ+.225),(.062,.066,.066))
    for k in range(8):
        an=math.radians(22.5+45*k); d=np.array([math.sin(an),-math.cos(an),0]); q=np.array([math.cos(an),math.sin(an),0]); v=[];f=[];n=14;S=44
        for i in range(S+1):
            u=i/S; r=AR*(1-u)**.85*(1-.12*u)+.006
            for j in range(n): b=2*math.pi*j/n; v.append(tuple(d*(.06+u*AL)+q*r*math.cos(b)+np.array([0,0,HZ+r*math.sin(b)])))
        for i in range(S):
            for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        f+=[tuple(range(n)),tuple(S*n+j for j in range(n))[::-1]]; parts.append((v,f))
    V=[];F=[]
    for v,f in parts: k=len(V); V+=v; F+=[tuple(i+k for i in q) for q in f]
    o=mesh('octo',V,F); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.009; m2=o.modifiers.new('s','SMOOTH'); m2.iterations=14; m2.factor=.5; m3=o.modifiers.new('d','DECIMATE'); m3.ratio=.35
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V=np.empty(len(e.vertices)*3); e.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=[tuple(p.vertices) for p in e.polygons]; bpy.data.objects.remove(o); return V,F
def octo_weights(V):
    """bone 0 body, 1 mantle, then 12 to an arm"""
    n=len(V); B=np.zeros((n,3),int); W=np.zeros((n,3)); r=np.hypot(V[:,0],V[:,1]); an=np.degrees(np.arctan2(V[:,0],-V[:,1]))%360; k=(an//45).astype(int)%8; arm=np.clip((r-.10)/.10,0,1)*(V[:,2]<HZ+.12); x=np.clip((r-.06)/AL,0,.9999)*AN; i=np.minimum(x.astype(int),AN-1); u=x-i
    j=np.where(u<.5,np.maximum(i-1,0),np.minimum(i+1,AN-1)); w=np.where(u<.5,.5-u,u-.5); up=np.clip((V[:,2]-HZ-.22)/.2,0,1)*np.clip((V[:,1]+.02)/.1,0,1)
    B[:,0]=2+k*AN+i; W[:,0]=arm*(1-w); B[:,1]=2+k*AN+j; W[:,1]=arm*w; B[:,2]=np.where(up>.5,1,0); W[:,2]=1-arm
    return B,W
class Octopus(Skinned):
    def __init__(s,col=(.52,.10,.05)):
        cache=HERE+'/octo.npz'
        if os.path.exists(cache): z=np.load(cache,allow_pickle=True); V=z['V']; F=[tuple(f) for f in z['F']]
        else:
            V,F=octo_mesh(); T_=[]
            for f in F: T_+= [f] if len(f)==3 else [(f[0],f[1],f[2]),(f[0],f[2],f[3])]
            F=T_; np.savez(cache,V=V,F=np.array(F))
        B,W=octo_weights(V); mi=[0]*len(F); V=V.tolist(); B=B.tolist(); W=W.tolist(); F=list(F)
        for k in range(8):   # suckers, two rows under each arm
            an=math.radians(22.5+45*k); d=np.array([math.sin(an),-math.cos(an),0]); q=np.array([math.cos(an),math.sin(an),0])
            for i in range(25):
                u=.12+.84*(i/24)**.9; r=AR*(1-u)**.85*(1-.12*u)+.006
                for sd in(-1,1):
                    c=d*(.06+(u+(.012 if sd>0 else 0))*AL)+q*sd*r*.45+np.array([0,0,HZ-r*.86]); R=r*.36; b=2+k*AN+min(AN-1,int(u*AN)); n0=len(V)
                    for (rr,zz) in((.55,-.02),(1.,-.05),(1.,-.40),(.62,-.46),(.45,-.15)):
                        for j in range(10): a=2*math.pi*j/10; V.append((c+d*R*rr*math.cos(a)+q*R*rr*math.sin(a)+np.array([0,0,zz*R])).tolist()); B.append([b,0,0]); W.append([1,0,0])
                    for t in range(4):
                        for j in range(10): F.append((n0+t*10+j,n0+t*10+(j+1)%10,n0+(t+1)*10+(j+1)%10,n0+(t+1)*10+j)); mi.append(1)
        for sx in(-1,1):   # eyes with slit pupils
            c=np.array([sx*.118,-.108,HZ+.238]); r=.046; n0=len(V); q=36; ax=np.array([sx*.62,-.78,.05]); ax/=np.linalg.norm(ax); e1=np.cross(ax,[0,0,1]); e1/=np.linalg.norm(e1); e2=np.cross(e1,ax)
            for i in range(q+1):
                for j in range(q): a,b=math.pi*i/q,2*math.pi*j/q; p=ax*math.cos(a)+e1*math.sin(a)*math.cos(b)+e2*math.sin(a)*math.sin(b); V.append((c+r*p).tolist()); B.append([0,0,0]); W.append([1,0,0])
            for i in range(q):
                for j in range(q):
                    a=math.pi*(i+.5)/q; b=2*math.pi*(j+.5)/q; px,pz=math.sin(a)*math.cos(b),math.sin(a)*math.sin(b); F.append((n0+i*q+j,n0+(i+1)*q+j,n0+(i+1)*q+(j+1)%q,n0+i*q+(j+1)%q)); mi.append(3 if a<.75 and abs(pz)<.20 and abs(px)<.55 else 2)
        sk=mat('Octo',col,.30,Coat_Weight=.5,Coat_Roughness=.12,Subsurface_Weight=.15,Subsurface_Scale=.03); t=sk.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; co=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=9; L.new(co.outputs['Object'],n.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=55; L.new(co.outputs['Object'],v.inputs[0])
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.33; r.color_ramp.elements[0].color=(.13,.018,.012,1); r.color_ramp.elements[1].position=.66; r.color_ramp.elements[1].color=(.72,.22,.10,1); L.new(n.outputs[0],r.inputs[0]); g=N.new('ShaderNodeSeparateXYZ'); no=N.new('ShaderNodeNewGeometry'); L.new(co.outputs['Normal'],g.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.35; mr.inputs[2].default_value=-.9; L.new(g.outputs[2],mr.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.78,.55,.44,1); L.new(mx.outputs[2],p.inputs['Base Color'])
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.004; L.new(v.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
        super().__init__('Octopus',V,F,B,W,2+8*AN,None,[sk,mat('Sucker',(.80,.58,.48),.35,Subsurface_Weight=.2,Subsurface_Scale=.01),mat('OctoEye',(.80,.55,.12),.06,Coat_Weight=1.),mat('Pupil',(.005,.005,.005),.05,Coat_Weight=1.)],mi)
    def pose(s,f,t,raise_=None,lift=0.,look=0.,squash=1.):
        """raise_={arm: 0..1} lifts arms off the ground; the rest lie and curl"""
        raise_=raise_ or {}; br=1+.03*math.sin(t*2.2); body=T((0,0,lift+.012*math.sin(t*1.7)))@rotm((0,0,1),math.radians(look))@np.diag([1/math.sqrt(squash),1/math.sqrt(squash),squash,1]); M={0:body}
        M[1]=body@rotm((1,0,0),math.radians(3*math.sin(t*1.3)),(0,.05,HZ+.2))@T((0,.05,HZ+.2))@np.diag([br,br,1/br,1])@T((0,-.05,-HZ-.2))
        for k in range(8):
            an=math.radians(22.5+45*k); d=np.array([math.sin(an),-math.cos(an),0]); q=np.cross(d,[0,0,1]); u=raise_.get(k,0); Q=body.copy(); h=HZ+lift; pit=0.
            for j in range(AN):
                x=j/AN; p=d*(.06+x*AL)+np.array([0,0,HZ]); wv=math.sin(t*1.9+k*1.7-x*4)
                # lying: dive to the ground, run along it, curl the tip up
                down=[-.42,-.38,-.12,.10,.32,.32,.16,.12,.30,.42,.52,.60][j]*(HZ/.30)+.05*wv; up=[.55,.42,.22,.05,-.12,-.05,.12,.25,.35,.45,.5,.55][j]+.16*wv
                sidew=.17*math.sin(t*1.2+k*2.3-x*3.2)*(1+.6*u); pit=down*(1-u)+up*u; Q=Q@rotm(q,pit,p)@rotm((0,0,1),sidew,p); M[2+k*AN+j]=Q.copy()
        s.key(f,M); return body
