"""Ducks in five colours that quack, look about, nod and fly, and Denise: a trench coat full of them. All face -Y."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from people import link, mat, prim, fabric
import props as K
V=Vector; pi=math.pi; _d={}
def inv_first(P,F):
    """corners that sit on the same spot share one vertex, so the shading has no seams or dark dots"""
    _,first,inv=np.unique(P.round(5),axis=0,return_index=True,return_inverse=True); return first[inv.ravel()][F]
def cap(P,F):
    """the model has a small round hole in its chest: a fan of faces closes it"""
    e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); b=np.unique(u[c==1]); q=P[b]; b=b[(q[:,1]<-.12)&(q[:,2]>.18)&(q[:,2]<.25)]; q=P[b]; a=np.argsort(np.arctan2(q[:,2]-q[:,2].mean(),q[:,0]-q[:,0].mean())); b=b[a]
    return np.array([(b[0],b[i],b[i+1]) for i in range(1,len(b)-1)])
def data():
    """splits the duck (animaJS, MIT) into body, folded wings and spread wings"""
    if _d: return _d
    d=np.load(os.path.expanduser('~/w/animals/duck.npz')); P,F,C=d['V'].astype(float),d['F'],d['K'][:,:3].astype(float)
    u,inv=np.unique(P.round(5),axis=0,return_inverse=True); inv=inv.ravel(); E=inv[np.concatenate([F[:,[0,1]],F[:,[1,2]]])]; k,l=connected_components(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(len(u),)*2)); L=l[inv]; n=np.bincount(L)
    cl=np.zeros(len(P),int)    # 0 body 1 folded wing 2 spread right (x<0) 3 spread left 4 lower bill 5 upper bill/nostril 6 feet 7 eyes
    for i in range(k):
        q=L==i; c=P[q].mean(0); lo,hi=P[q].min(0),P[q].max(0)
        if n[i] in(588,30,40): cl[q]=2 if c[0]<0 else 3
        elif n[i] in(561,54): cl[q]=1
        elif n[i]==408: cl[q]=4 if c[2]<.342 else 5
        elif n[i]==75: cl[q]=5 if c[1]<-.2 else 7
        elif n[i]==243: cl[q]=7
        elif hi[2]<.13: cl[q]=6
        elif n[i]<20: cl[q]=-1
    ar=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1); F=F[ar>1e-9]; F=np.concatenate([inv_first(P,F),cap(P,inv_first(P,F))]); _d.update(P=P,F=F,C=C,cl=cl); return _d
sst=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
KINDS=['white','mallard','hen','yellow','black']
def paint(kind,P,C,cl):
    C=C.copy(); fe=(cl<=3); x,y,z=P.T; lum=C.mean(1)/.85; neck=sst(-.075,-.115,y)*sst(.235,.275,z); head=sst(.285,.315,z)*(y<-.05)
    def put(m,c): m=np.asarray(m,float)[:,None]*fe[:,None]; C[:]=C*(1-m)+np.array(c)*lum[:,None]*m
    if kind=='mallard':
        put(np.ones(len(P)),(.40,.36,.31)); put(sst(-.03,-.09,y)*sst(.28,.24,z),(.13,.045,.022)); put(np.maximum(neck,head),(.004,.075,.030)); put(np.exp(-((z-.283)/.009)**2)*(y<-.06),(.8,.8,.76)); put(sst(.20,.25,y),(.03,.03,.03)); put((cl==1)|(cl>=2),(.20,.16,.12)); C[(cl==4)|(cl==5)]*=(1.0,1.25,1.2)
    elif kind=='hen': n=.75+.35*np.sin(y*210+np.sin(x*160)*1.5)*np.sin(z*190); put(np.ones(len(P)),(.30,.17,.085)); C[fe]*=n[fe,None]; put(head*.5,(.36,.24,.14))
    elif kind=='yellow': put(np.ones(len(P)),(.86,.55,.07))
    elif kind=='black': put(np.ones(len(P)),(.018,.020,.024)); put(sst(-.03,-.09,y)*sst(.28,.24,z),(.6,.6,.57)); C[(cl==4)|(cl==5)]*=(1.1,.7,.6)
    return np.clip(C,0,1)
def coat():
    m=bpy.data.materials.get('Feathers')
    if m: return m
    m=bpy.data.materials.new('Feathers'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='Color'; L.new(a.outputs['Color'],p.inputs['Base Color']); g=N.new('ShaderNodeAttribute'); g.attribute_name='gloss'; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.72; r.inputs[4].default_value=.18; L.new(g.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Roughness']); p.inputs['Sheen Weight'].default_value=.25
    b=N.new('ShaderNodeAttribute'); b.attribute_name='rest'; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.42,1); L.new(b.outputs['Vector'],mp.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=85; L.new(mp.outputs[0],v.inputs['Vector']); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=300; L.new(mp.outputs[0],w.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(w.outputs[0],s.inputs[0]); s.inputs[1].default_value=.5; L.new(v.outputs['Distance'],s.inputs[2]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; u.inputs['Distance'].default_value=.0022; L.new(s.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
HP=np.array([0,-.115,.285])      # the head turns about this point
def meshes(kind,tag=''):
    """body mesh with shape keys (quack, turn, nod, fly, shut), and the two spread wings"""
    key=f'duck_{kind}{tag}'
    if key in bpy.data.meshes: return [bpy.data.meshes[key+s] for s in('','_R','_L')]
    d=data(); P,F,cl=d['P'],d['F'],d['cl']; C=paint(kind,P,d['C'],cl); out=[]
    for s,q in(('',(cl!=2)&(cl!=3)&(cl>=0)),('_R',cl==2),('_L',cl==3)):
        mp=np.full(len(P),-1); mp[q]=np.arange(q.sum()); f=mp[F]; f=f[(f>=0).all(1)]; o=np.array([0,0,0]) if not s else np.array([-.060 if s=='_R' else .060,.0,.262]); X=P[q]-o
        me=bpy.data.meshes.new(key+s); me.from_pydata(X.tolist(),[],f.tolist()); me.shade_smooth(); me.color_attributes.new('Color','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([C[q],np.ones((q.sum(),1))],1).astype(np.float32).ravel()); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',P[q].astype(np.float32).ravel()); me.attributes.new('gloss','FLOAT','POINT').data.foreach_set('value',np.select([cl[q]==7,(cl[q]>=4)&(cl[q]<=5)],[1.,.75],0).astype(np.float32)); me.materials.append(coat()); out.append(me)
        if s: continue
        ob=link(bpy.data.objects.new('tmp',me)); ob.shape_key_add(name='Basis'); c=cl[q]
        def add(n,Y,mx=1.): k=ob.shape_key_add(name=n); k.slider_min=-1.5; k.slider_max=1.5; k.data.foreach_set('co',Y.astype(np.float32).ravel()); k.value=0
        a=math.radians(27); h=np.array([0,-.200,.342]); Y=X.copy(); m=c==4; Q=X[m]-h; Y[m]=np.stack([Q[:,0],math.cos(a)*Q[:,1]-math.sin(a)*Q[:,2],math.sin(a)*Q[:,1]+math.cos(a)*Q[:,2]],1)+h
        m=(c==5); b=-math.radians(7); Q=X[m]-h; Y[m]=np.stack([Q[:,0],math.cos(b)*Q[:,1]-math.sin(b)*Q[:,2],math.sin(b)*Q[:,1]+math.cos(b)*Q[:,2]],1)+h; add('quack',Y)
        w=np.where((c==0)|(c==4)|(c==5)|(c==7),sst(.262,.318,X[:,2])*sst(-.045,-.10,X[:,1]),0); w[(c==4)|(c==5)|(c==7)]=1; Q=X-HP
        an=math.radians(45)*w; Y=Q.copy(); Y[:,0]=np.cos(an)*Q[:,0]-np.sin(an)*Q[:,1]; Y[:,1]=np.sin(an)*Q[:,0]+np.cos(an)*Q[:,1]; add('turn',Y+HP)
        an=math.radians(25)*w; Y=Q.copy(); Y[:,1]=np.cos(an)*Q[:,1]-np.sin(an)*Q[:,2]; Y[:,2]=np.sin(an)*Q[:,1]+np.cos(an)*Q[:,2]; add('nod',Y+HP)      # + looks down
        Y=X.copy(); m=c==1; Y[m]=X[m]*[.35,.8,.75]+[0,.0,.05]; f6=c==6; Y[f6]=X[f6]+np.array([0,.16,.05])*sst(.12,.0,X[f6][:,2])[:,None]; add('fly',Y)
        Y=X.copy(); m=(c<=1)|(c==6); u=(1-w)*m; Y[:,0]=X[:,0]*(1-.55*u); Y[:,1]=X[:,1]*(1-u)+u*(-.105+(X[:,1]+.105)*.22); Y[:,2]=X[:,2]-u*.03; add('tuck',Y)
        bpy.data.objects.remove(ob)
    return out
class Duck:
    """one duck. own=True gives it its own face; otherwise ducks with the same kind and tag quack together"""
    n=0
    def __init__(s,kind='white',scale=1.,own=False,tag='',wings=False):
        Duck.n+=1; s.tag=f'#{Duck.n}' if own else tag; me,r,l=meshes(kind,s.tag); s.o=link(bpy.data.objects.new('duck',me)); s.o.rotation_mode='QUATERNION'; s.k=me.shape_keys.key_blocks; s.scale=scale; s.lq=None; s.w=[]
        if wings:
            for m,sd in((r,-1),(l,1)): w=link(bpy.data.objects.new('wing',m)); w.parent=s.o; w.location=(sd*.060,0,.262); s.w.append((w,sd))
    def pose(s,f,M,fly=None,on=True,sc=1.):
        """M: where it stands, facing -Y. fly: wing beat phase in radians, or None when the wings are folded"""
        l,r,_=M.decompose()
        if s.lq and s.lq.dot(r)<0: r.negate()
        s.lq=r.copy(); s.o.location=l; s.o.rotation_quaternion=r; s.o.scale=((s.scale*sc,)*3 if not isinstance(sc,tuple) else tuple(s.scale*x for x in sc)); s.o.hide_render=not on
        for p in('location','rotation_quaternion','scale','hide_render'): s.o.keyframe_insert(p,frame=f)
        for w,sd in s.w: w.rotation_euler=(.12*math.cos(fly) if fly is not None else 0,-sd*(.12+.80*math.sin(fly)) if fly is not None else 0,0); w.hide_render=not on or fly is None; w.keyframe_insert('rotation_euler',frame=f); w.keyframe_insert('hide_render',frame=f)
    def face(s,f,**k):
        for n,v in k.items(): s.k[n].value=v; s.k[n].keyframe_insert('value',frame=f)
def quacks(times,d=.24): return lambda t:max([0]+[math.sin(pi*(t-a)/d)**.6 for a in times if a<t<a+d])
def talk(vo,who,gain=1.):
    """bill or flap opening from the loudness of a line"""
    import lips
    def go(t):
        L=0
        for n,s,*_ in vo:
            if n[0] in who:
                W,e=trk(n); i=int(round((t-s)*120+3)); 
                if 0<=i<len(e): L=max(L,e[i])
        return min(1,L*gain)
    return go
_t={}
def trk(n):
    import lips
    if n not in _t:
        a=lips.wav(n); dt=1/120; N=int(len(a)/lips.SR/dt)+1; e=np.array([np.sqrt(np.mean(a[max(0,int((i*dt-.02)*lips.SR)):int((i*dt+.02)*lips.SR)+1]**2)) for i in range(N)]); e/=np.percentile(e,96)+1e-6; e=np.clip((e-.10)/.9,0,1.1)**.8; k=np.hanning(9); _t[n]=(None,np.convolve(e,k/k.sum(),'same'))
    return _t[n]
# ------------------------------------------------------------------ Denise
DS=1.22; NECK=1.085      # size of her ducks; where the top one stands
def coat_mesh():
    m=fabric('Trench',(.50,.36,.20),.8,420,.35); me_d=fabric('TrenchD',(.33,.22,.12),.8,420,.35)
    prof=[(.10,.33,.30),(.30,.31,.285),(.55,.275,.255),(.78,.235,.215),(.86,.222,.205),(.94,.232,.212),(1.10,.262,.222),(1.24,.272,.212),(1.31,.245,.190),(1.355,.170,.150),(1.385,.120,.125),(1.40,.112,.120)]
    zs=np.array([p[0] for p in prof]); na=72; nz=46; Z=np.linspace(.125,1.40,nz)
    from scipy.interpolate import PchipInterpolator as I; rx,ry=I(zs,[p[1] for p in prof])(Z),I(zs,[p[2] for p in prof])(Z)
    def build(op):
        P=[]
        for i,z in enumerate(Z):
            hang=max(0,(.86-z)/.76); up=max(0,(z-.86)/.5); g=op*(1.15*min(1,(1.42-z)/.25))*(1 if z<1.3 else max(0,(1.40-z)/.10))
            for j in range(na+1):
                u=j/na; a=-pi/2+(-.09+g)+u*(2*pi+.18-2*g); fold=1+hang*(.035*math.sin(a*9+1)+.02*math.sin(a*17))+.008*math.sin(a*13+z*20); lap=.012*(u-.5); r=fold+lap/.25+op*.22*math.exp(-min(u,1-u)*9)*min(1,(1.42-z)/.2)
                P.append((rx[i]*r*math.cos(a),ry[i]*r*math.sin(a),z+op*.02*math.exp(-min(u,1-u)*8)))
        return P
    F=[(i*(na+1)+j,i*(na+1)+j+1,(i+1)*(na+1)+j+1,(i+1)*(na+1)+j) for i in range(nz-1) for j in range(na)]; P0=build(0); me=bpy.data.meshes.new('coat'); me.from_pydata(P0,[],F); me.shade_smooth(); me.materials.append(m); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P0,np.float32).ravel())
    o=link(bpy.data.objects.new('coat',me)); o.shape_key_add(name='Basis'); k=o.shape_key_add(name='open'); k.data.foreach_set('co',np.array(build(1),np.float32).ravel()); k.value=0; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.010; s.offset=1; return o,m,me_d
def tube(pts,rad,m,name,n=20):
    P=[];F=[]; pts=[V(p) for p in pts]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); a=d.cross(V((0,0,1))); a=a.normalized() if a.length>.05 else V((1,0,0)); b=d.cross(a)
        for j in range(n): t=2*pi*j/n; r=rad[i]*(1+.05*math.sin(3*t+i*1.7)+.04*math.sin(i*2.6+t)); P.append(p+(a*math.cos(t)+b*math.sin(t))*r)
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pts)-1) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array([tuple(p) for p in P],np.float32).ravel()); o=link(bpy.data.objects.new(name,me)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=1; return o
class Denise:
    """trench coat, hat, wig, sunglasses, five ducks"""
    STACK=[('mallard',0,.0),('hen',.285,.18),('yellow',.565,-.16),('black',.835,.14)]
    def __init__(s,glasses=True):
        s.e=link(bpy.data.objects.new('Denise',None)); s.e.rotation_mode='QUATERNION'; s.lq=None; s.coat,m,md=coat_mesh(); s.coat.parent=s.e
        belt=K.join([prim('box',V((0,-.222,.86)),(.075,.014,.060),mat('Buckle',(.10,.055,.03),.35),bevel=.006),prim('box',V((0,-.228,.86)),(.045,.012,.034),md,bevel=.004)],'buckle'); s.belt=[belt]
        P=[];F=[]; n=60
        for z in(.838,.882):
            for j in range(n): a=2*pi*j/n; P.append((.236*math.cos(a),.218*math.sin(a),z))
        me=bpy.data.meshes.new('belt'); me.from_pydata(P,[],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]); me.materials.append(md); me.shade_smooth(); b=link(bpy.data.objects.new('belt',me)); q=b.modifiers.new('s','SOLIDIFY'); q.thickness=.008; q.offset=1; s.belt.append(b)
        cv=np.empty(len(s.coat.data.vertices)*3); s.coat.data.vertices.foreach_get('co',cv); cv=cv.reshape(-1,3); cv=cv[cv[:,1]<0]
        for x in(-.066,.066):
            for z in(.96,1.05,1.14): i=np.argmin((cv[:,0]-x)**2+(cv[:,2]-z)**2); s.belt.append(prim('cyl',V((x,cv[i,1]-.012,z)),(.028,.028,.010),mat('Buckle',(.10,.055,.03),.35),(pi/2,0,x*1.5),.002))
        for o in s.belt: o.parent=s.e
        # collar: two pointed flaps standing round the neck
        P=[];F=[]; n=40
        for j in range(n+1):
            a=-pi/2+.16+(2*pi-.32)*j/n; w=min(j,n-j)/n; k=.030+.075*math.exp(-w*16)+.045
            for r,z in((1.02,1.392),(1.10,1.425),(1.36+.35*math.exp(-w*14),1.425-k)): P.append((.118*r*math.cos(a),.126*r*math.sin(a),z))
        F=[(3*j+i,3*j+3+i,3*j+4+i,3*j+1+i) for j in range(n) for i in(0,1)]; me=bpy.data.meshes.new('collar'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); c=link(bpy.data.objects.new('collar',me)); q=c.modifiers.new('s','SOLIDIFY'); q.thickness=.007; q=c.modifiers.new('u','SUBSURF'); q.levels=q.render_levels=1; c.parent=s.e
        # sleeves, with a wing tip for a hand
        s.arm=[]
        for sd in(-1,1):
            a=link(bpy.data.objects.new('arm',None)); a.parent=s.e; a.location=(sd*.232,.0,1.235); a.rotation_mode='XYZ'
            t=tube([(0,0,.035),(sd*.030,-.005,-.02),(sd*.062,-.01,-.11),(sd*.072,-.03,-.21),(sd*.062,-.075,-.285),(sd*.035,-.15,-.310),(sd*.005,-.235,-.300),(-sd*.015,-.29,-.292)],[.050,.074,.070,.063,.062,.060,.060,.064],m,'sleeve'); t.parent=a
            w=link(bpy.data.objects.new('hand',meshes('white')[1 if sd<0 else 2])); w.parent=a; w.location=(-sd*.005,-.23,-.285); w.scale=(.46,.70,1.); w.rotation_euler=(-1.15,0,sd*(-1.52)); s.arm.append((a,w,sd))
        s.top=Duck('white',DS,own=True); s.top.k['tuck'].value=1; s.top.o.parent=s.e; s.stack=[Duck(k,DS,own=True) for k,_,_ in s.STACK]
        for d in s.stack: d.o.parent=s.e
        d=data(); s.feet=[]      # two big webbed feet under the hem
        for sd in(-1,1):
            q=(d['cl']==6)&(d['P'][:,0]*sd>0); mp=np.full(len(q),-1); mp[q]=np.arange(q.sum()); f=mp[d['F']]; f=f[(f>=0).all(1)]; X=(d['P'][q]-[sd*.044,.062,0])*[1.7,1.7,1.5]; me=bpy.data.meshes.new('foot'); me.from_pydata(X.tolist(),[],f.tolist()); me.shade_smooth(); me.materials.append(mat('Web',(.80,.24,.02),.4)); o=link(bpy.data.objects.new('foot',me)); o.parent=s.e; s.feet.append((o,sd))
        # what she wears on her head, in the top duck's own space, carried by an empty that turns with the head
        s.h=link(bpy.data.objects.new('hatpivot',None)); s.h.parent=s.top.o; s.h.location=HP.tolist(); s.h.rotation_mode='XYZ'
        def on(o): o.data.transform(Matrix.Translation(-V(HP.tolist()))@o.matrix_world); o.matrix_world=Matrix(); o.parent=s.h; return o
        red=fabric('HatF',(.42,.02,.045),.9,300,.5); band=mat('HatB',(.03,.012,.015),.6); hz=.424
        P=[];F=[]; n=56; R=[(.0,.075),(.030,.074),(.052,.066),(.0605,.045),(.0625,.0),(.075,-.003),(.115,-.006),(.150,-.014),(.172,-.026)]
        for r,z in R:
            for j in range(n): a=2*pi*j/n; P.append((r*math.cos(a),-.155+r*1.05*math.sin(a),hz+z+(.010*math.sin(2*a+.6) if r>.1 else 0)))
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(n)]; me=bpy.data.meshes.new('hat'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(red); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); me.transform(Matrix.Translation((0,-.155,hz))@Matrix.Rotation(-.24,4,'X')@Matrix.Translation((0,.155,-hz))); h=link(bpy.data.objects.new('hat',me)); q=h.modifiers.new('s','SOLIDIFY'); q.thickness=.004; q=h.modifiers.new('u','SUBSURF'); q.levels=q.render_levels=1; on(h)
        o=prim('cyl',V((0,-.153,hz+.012)),(.131,.137,.022),band,(-.24,0,0),.002,48); on(K.join([o],'band')); 
        # hair: a glossy auburn bob made of strands
        from setpieces import curves
        r=random.Random(4); L=[]
        for i in range(420):
            a=r.uniform(-.62,pi+.62); a=a if r.random()<.97 else a; cx,cy=math.cos(a),math.sin(a); k=r.uniform(.92,1.06); z1=.282+.010*r.random(); q=[]
            for u in np.linspace(0,1,8): rr=.050+.016*math.sin(min(1,u*1.3)*pi*.55)+.012*u**3; q.append((cx*rr*k,-.152+cy*rr*1.05*k,hz-.006-(hz-.012-z1)*u)); 
            q[-1]=(q[-1][0]*.86,-.152+(q[-1][1]+.152)*.86,q[-1][2]+.004); L.append((q,False))
        hm=mat('Wig',(.30,.055,.018),.32,Coat_Weight=.4); hr=link(bpy.data.objects.new('wig',curves(L,.0036,hm,'wig',2))); on(hr)
        s.gl=None
        if glasses:
            k=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); G=[]
            def bar(a,b,r=.0045): a,b=V(a),V(b); d=b-a; o=prim('cyl',(a+b)/2,(r,r,d.length),k,bevel=0,seg=10); o.matrix_world=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); return o
            for sd in(-1,1): G+=[prim('cyl',V((sd*.056,-.203,.381)),(.060,.052,.006),k,(pi/2,0,sd*.92),.002,40),bar((sd*.039,-.226,.386),(0,-.246,.391)),bar((sd*.073,-.180,.386),(sd*.060,-.110,.388))]
            s.gl=on(K.join(G,'shades')); s.gl.rotation_mode='XYZ'
        pe=mat('Pearl',(.85,.82,.76),.12,Coat_Weight=1.); on(K.join([prim('sph',V((.060*math.cos(a),-.118+.058*math.sin(a),.268+.010*math.sin(a))),(.013,.013,.013),pe,seg=16) for a in np.linspace(-pi,pi,28,endpoint=False)],'pearls')).parent=s.top.o; bpy.data.objects['pearls'].location=HP.tolist()
        # lipstick
        c=s.top.o.data.color_attributes['Color']; q=np.empty(len(c.data)*4,np.float32); c.data.foreach_get('color',q); q=q.reshape(-1,4); d=data(); cl=d['cl'][(d['cl']!=2)&(d['cl']!=3)&(d['cl']>=0)]; p=d['P'][(d['cl']!=2)&(d['cl']!=3)&(d['cl']>=0)]; m=((cl==4)|(cl==5))&(p[:,1]<-.262); q[m,:3]=(.62,.015,.05); c.data.foreach_set('color',q.ravel())
    def pose(s,f,M,open=0.,turn=0.,nod=0.,quack=0.,bob=0.,arms=(0,0),glasses=0.,sway=0.,stack=None,lean=0.,step=0.,ph=0.):
        l,r,_=(M@Matrix.Rotation(sway,4,'Y')@Matrix.Rotation(lean,4,'X')).decompose()
        if s.lq and s.lq.dot(r)<0: r.negate()
        s.lq=r.copy(); s.e.location=l; s.e.rotation_quaternion=r; s.e.keyframe_insert('location',frame=f); s.e.keyframe_insert('rotation_quaternion',frame=f)
        for o,sd in s.feet: st=step*max(0,sd*math.sin(ph)); o.location=(sd*.105,-.235-.05*st,.045*st); o.rotation_euler=(-.35*st,0,sd*.22); o.hide_render=open>.02; [o.keyframe_insert(p,frame=f) for p in('location','rotation_euler','hide_render')]
        k=s.coat.data.shape_keys.key_blocks['open']; k.value=open; k.keyframe_insert('value',frame=f)
        for b in s.belt: b.hide_render=open>.02; b.keyframe_insert('hide_render',frame=f)
        s.top.pose(f,Matrix.Translation((0,.11,NECK+bob))); s.top.face(f,quack=quack,turn=turn,nod=nod); s.h.rotation_euler=(nod*math.radians(25),0,turn*math.radians(45)); s.h.keyframe_insert('rotation_euler',frame=f)
        if s.gl: s.gl.location=(0,-.026-.024*glasses,-.008-.026*glasses); s.gl.rotation_euler=(.35*glasses,0,0); s.gl.keyframe_insert('location',frame=f); s.gl.keyframe_insert('rotation_euler',frame=f)
        for (a,w,sd),x in zip(s.arm,arms): a.rotation_euler=(-1.0*x,0,sd*(.5*open)); a.keyframe_insert('rotation_euler',frame=f)
        for i,(d,(kn,z,yw)) in enumerate(zip(s.stack,s.STACK)):
            st=(stack or {}).get(i,{}); y=.10*(1-open)+.045; feet=False
            d.pose(f,Matrix.Translation((0,y,z))@Matrix.Rotation(yw*open,4,'Z'),on=open>.03 or feet,sc=1. if open>.03 else (.75,.55,.9)); d.face(f,quack=st.get('quack',0),turn=st.get('turn',0),nod=st.get('nod',0))
    def bill(s): return s.e.matrix_world@V((0,.11-.30*DS,NECK+.35*DS))
