"""A scruffy sitting terrier: smooth SDF body, hair curves for the coat."""
import bpy, numpy as np, math
from mathutils import Vector as V
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from car import pm, Kit
def cap(p,a,b,r1,r2):
    a,b=np.array(a,float),np.array(b,float); d=b-a; t=np.clip(((p-a)@d)/(d@d),0,1); return np.linalg.norm(p-a-t[:,None]*d,axis=1)-(r1+(r2-r1)*t)
def ell(p,c,r):
    q=(p-np.array(c))/np.array(r); k=np.linalg.norm(q,axis=1); return (k-1)*min(r)
def smin(ds,k):
    d=ds[0]
    for e in ds[1:]: h=np.clip(.5+.5*(e-d)/k,0,1); d=e*(1-h)+d*h-k*h*(1-h)
    return d
def body(p):
    c=[ell(p,(0,.15,.16),(.135,.15,.15)),cap(p,(0,.13,.20),(0,-.055,.37),.125,.112),ell(p,(0,-.10,.33),(.095,.085,.12)),cap(p,(0,-.06,.40),(0,-.115,.545),.085,.07)]
    for s in(-1,1):
        c+=[cap(p,(s*.075,-.115,.33),(s*.075,-.125,.18),.045,.035),cap(p,(s*.075,-.125,.18),(s*.078,-.135,.045),.033,.028),ell(p,(s*.078,-.165,.027),(.036,.055,.028)),ell(p,(s*.125,.09,.13),(.062,.125,.11)),cap(p,(s*.145,.14,.045),(s*.155,-.02,.032),.036,.032),ell(p,(s*.158,-.06,.026),(.036,.056,.027))]
    c.append(cap(p,(0,.27,.06),(.13,.36,.035),.034,.024)); c.append(cap(p,(.13,.36,.035),(.24,.33,.035),.024,.012)); return smin(c,.035)
def headf(p):
    c=[ell(p,(0,-.02,.055),(.080,.088,.075)),cap(p,(0,-.07,.030),(0,-.165,.012),.045,.036),ell(p,(0,-.12,-.012),(.030,.055,.020)),cap(p,(0,.02,.01),(0,.03,-.05),.068,.068)]
    d=smin(c,.03)
    for s in(-1,1): d=np.minimum(d,smin([d,ell((p-np.array((s*.034,-.088,.066)))+np.array((s*.034,-.088,.066)),(s*.034,-.092,.066),(.012,.01,.012))],.01)*1+0)
    e=[]
    for s in(-1,1): e.append(smin([ell(p,(s*.082,-.002,.088),(.026,.036,.026)),ell(p,(s*.100,-.018,.040),(.014,.036,.055))],.02))
    return smin([d]+e,.014)
def mesh(f,lo,hi,h=.0065):
    g=[np.arange(a,b,h) for a,b in zip(lo,hi)]; G=np.stack(np.meshgrid(*g,indexing='ij'),-1); d=f(G.reshape(-1,3)).reshape(G.shape[:3]); v,t,n,_=marching_cubes(d,0,spacing=(h,)*3); return v+np.array(lo),t[:,::-1]
def furmat(name,a,b):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    h=N('ShaderNodeHairInfo'); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].color=(*b,1); mx=N('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.55; k=N('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=.45
    L(h.outputs['Intercept'],k.inputs[0]); L(h.outputs['Random'],mx.inputs[0]); L(k.outputs[0],mx.inputs[2]); L(mx.outputs[0],r.inputs[0]); L(r.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.55; bs.inputs['Specular IOR Level'].default_value=.35; return m
def fur(name,f,v,t,n,length,flow,mat,seed,skip=None,rad=.00055,parent=None,coll=None):
    r=np.random.default_rng(seed); A=v[t]; cr=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]); ar=np.linalg.norm(cr,axis=1); w=r.choice(len(t),n,p=ar/ar.sum()); a,b=r.random((2,n)); s=a+b>1; a[s],b[s]=1-a[s],1-b[s]; p=A[w,0]+a[:,None]*(A[w,1]-A[w,0])+b[:,None]*(A[w,2]-A[w,0])
    e=1e-3; N=np.stack([f(p+np.eye(3)[i]*e)-f(p-np.eye(3)[i]*e) for i in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if skip is not None: k=~skip(p); p,N=p[k],N[k]; n=len(p)
    L=length(p)*r.uniform(.65,1.2,n); D=flow(p); D=D-N*(D*N).sum(1)[:,None]*.9; D/=np.linalg.norm(D,axis=1)[:,None]+1e-6
    ci=r.choice(n,n//14,replace=False); _,cl=cKDTree(p[ci]).query(p); jit=r.normal(0,.22,(len(ci),3))[cl]; own=r.normal(0,.13,(n,3)); K=5; pts=np.zeros((n,K,3)); q=p.copy(); d=N*.75+D*.7+jit+own; d/=np.linalg.norm(d,axis=1)[:,None]; tipc=(p[ci]+(N[ci]*.45+D[ci]*.75)*L[ci][:,None])[cl]
    for j in range(K):
        pts[:,j]=q; q=q+d*(L/(K-1))[:,None]; d=d+D*.38+np.array([0,0,-.16]); d/=np.linalg.norm(d,axis=1)[:,None]
    for j in range(1,K): pts[:,j]+=(tipc-pts[:,j])*(.34*(j/(K-1))**1.5)
    c=bpy.data.hair_curves.new(name); c.add_curves([K]*n); c.position_data.foreach_set('vector',pts.astype('f').ravel()); at=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); at.data.foreach_set('value',(np.tile(np.array([1,1,.9,.65,.15]),n)*rad).astype('f'))
    c.materials.append(mat); o=bpy.data.objects.new(name,c); coll.objects.link(o); o.parent=parent; return o
def obj(name,v,t,m,parent,coll):
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],t.tolist()); me.shade_smooth(); me.materials.append(m); o=bpy.data.objects.new(name,me); coll.objects.link(o); o.parent=parent; return o
HP=(0,-.105,.555)
def build(coll):
    e=bpy.data.objects.new('dog',None); coll.objects.link(e); h=bpy.data.objects.new('doghead',None); coll.objects.link(h); h.parent=e; h.location=HP
    skin=pm('dogskin',(.30,.20,.12),.9); tan=furmat('furtan',(.20,.105,.045),(.58,.37,.19)); cream=furmat('furcream',(.42,.31,.20),(.80,.70,.55)); dark=furmat('furdark',(.05,.03,.018),(.22,.12,.06))
    bv,bt=mesh(body,(-.26,-.28,-.01),(.30,.42,.66)); hv,ht=mesh(headf,(-.15,-.24,-.14),(.15,.14,.16),.005); obj('dogb',bv,bt,skin,e,coll); obj('dogh',hv,ht,skin,h,coll)
    bl=lambda p:np.where(p[:,2]<.07,.012,np.where((p[:,2]<.27)&(p[:,1]<-.09),.028,.052)); bf=lambda p:np.stack([p[:,0]*1.5,np.where(p[:,2]>.3,.25,.45),np.full(len(p),-1.)],1)
    chest=lambda p:((abs(p[:,0])<.085)&(p[:,1]<-.08)&(p[:,2]>.20))|(p[:,2]<.10)
    fur('fb',body,bv,bt,42000,bl,bf,tan,1,skip=lambda p:chest(p)|(p[:,2]<.004),parent=e,coll=coll); fur('fc',body,bv,bt,42000,bl,bf,cream,2,skip=lambda p:~chest(p)|(p[:,2]<.004),parent=e,coll=coll)
    eye=lambda p:np.minimum(np.linalg.norm(p-np.array((.036,-.092,.066)),axis=1),np.linalg.norm(p-np.array((-.036,-.092,.066)),axis=1)); nose=lambda p:np.linalg.norm((p-np.array((0,-.200,.026)))/np.array((1,1,1)),axis=1)
    ear=lambda p:abs(p[:,0])>.074; muz=lambda p:(p[:,1]<-.095)&(p[:,2]<.056)
    def hl(p):
        L=np.full(len(p),.034); L=np.where(ear(p),.030,L); L=np.where(muz(p),.026,L); L=np.where(muz(p)&(p[:,2]>.032),.012,L); L=np.where(muz(p)&(p[:,2]<.0),.040,L); L=np.where((p[:,2]>.080)&(p[:,1]<-.055),.030,L); return np.where(eye(p)<.040,.007,L)
    def hf(p):
        o=np.stack([p[:,0]*7,np.full(len(p),.5),np.full(len(p),-.35)],1); m=muz(p); o[m]=np.stack([p[m,0]*14,np.full(m.sum(),.15),np.full(m.sum(),-1.)],1); q=ear(p); o[q]=(0,-.1,-1); b=(p[:,2]>.080)&(p[:,1]<-.055); o[b]=np.stack([np.sign(p[b,0])*1.1,np.full(b.sum(),-.5),np.full(b.sum(),.25)],1); return o
    sk=lambda p:(eye(p)<.021)|(nose(p)<.024)
    fur('ht',headf,hv,ht,38000,hl,hf,tan,3,skip=lambda p:sk(p)|muz(p)|ear(p),parent=h,coll=coll); fur('he',headf,hv,ht,38000,hl,hf,dark,4,skip=lambda p:~ear(p),parent=h,coll=coll); fur('hm',headf,hv,ht,60000,hl,hf,cream,5,skip=lambda p:sk(p)|~muz(p),parent=h,coll=coll)
    k=Kit(coll,h); ew=pm('dogeye',(.018,.008,.004),.03,0,1); lids=[]
    for s in(-1,1):
        o=k.lathe('eye',[(-.0165*math.cos(a),.0165*math.sin(a)) for a in np.linspace(0,math.pi,14)],ew,24,'z'); o.location=(s*.036,-.0975,.066)
        ld=k.lathe('lid',[(-.0180*math.cos(a),.0180*math.sin(a)) for a in np.linspace(0,math.pi/2,10)],skin,24,'y'); ld.location=(s*.036,-.0975,.066); ld.rotation_euler=(-1.9,0,0); lids.append(ld)
    nm=pm('dognose',(.012,.010,.010),.28,0,.4,noise=.4,nscale=500); o=k.lathe('nose',[(-.012*math.cos(a),.0175*math.sin(a)) for a in np.linspace(0,math.pi,14)],nm,24,'y'); o.location=(0,-.200,.027); o.scale=(1.05,1,.8)
    tg=k.grid('tongue',lambda u,w:((w-.5)*.034*(1-.35*u*u),-.165-.052*u,-.016-.045*u*u+.004*abs(w-.5)),np.linspace(0,1,10),np.linspace(0,1,7),pm('dogtongue',(.55,.16,.15),.3),solid=.004)
    return e,h,lids,tg
