"""The Moray Eel, businessman: a pinstripe suit, and out of its collar the neck and head of a laced moray."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix, noise
import folk as FO, crowd as CR, people as Q, character as C
from people import link, mat, prim
from cyclops import keyed
V=Vector; pi=math.pi
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ell(X,Y,Z,c,r): x,y,z=(X-c[0])/r[0],(Y-c[1])/r[1],(Z-c[2])/r[2]; k0=np.sqrt(x*x+y*y+z*z); k1=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2); return k0*(k0-1)/np.maximum(k1,1e-6)
def cone(X,Y,Z,a,b,ra,rb,sx=1.):
    a,b=np.array(a,float),np.array(b,float); d=b-a; u=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1); return np.sqrt(((X-a[0]-u*d[0])/sx)**2+(Y-a[1]-u*d[1])**2+(Z-a[2]-u*d[2])**2)-(ra+(rb-ra)*u)
# head space: origin where the neck leaves the collar, -Y forward, Z up
HG=V((0,-.045,.262))      # jaw hinge
def build():
    from skimage.measure import marching_cubes
    h=.0032; x=np.arange(-.12,.1201,h); y=np.arange(-.36,.17,h); z=np.arange(-.10,.47,h); X,Y,Z=np.meshgrid(x,y,z,indexing='ij'); X,Y,Z=[a.astype(np.float32) for a in(X,Y,Z)]
    # neck: tall and flattened from side to side, swelling into the muscular back of the head
    d=cone(X,Y,Z,(0,.012,-.14),(0,.030,.10),.074,.078,.94); d=smin(d,cone(X,Y,Z,(0,.030,.10),(0,.012,.245),.078,.096,.78),.05); d=smin(d,ell(X,Y,Z,(0,.010,.300),(.066,.104,.096)),.05)
    up=cone(X,Y,Z,(0,-.045,.318),(0,-.262,.286),.050,.0215,1.0); up=smin(up,ell(X,Y,Z,(0,-.13,.312),(.045,.115,.036)),.03)      # skull and long upper jaw
    lo=cone(X,Y,Z,(0,-.020,.232),(0,-.246,.232),.044,.0205,1.0); lo=smin(lo,ell(X,Y,Z,(0,-.06,.222),(.048,.075,.040)),.03)      # lower jaw
    d=smin(d,smin(up,lo,.004),.028)
    # brow ridges, nose tubes, gill
    for s in(-1,1): d=smin(d,ell(X,Y,Z,(s*.030,-.150,.333),(.016,.026,.011)),.012); d=smin(d,cone(X,Y,Z,(s*.0165,-.262,.288),(s*.026,-.280,.294),.0042,.0036),.002)
    # the mouth: a long wedge, open a crack, that runs back past the eyes
    line=.2585+.012*np.sin(np.clip((-Y-.05)/.21,0,1)*pi)*-1; half=.0030+.0030*np.clip((-Y-.06)/.2,0,1); w=np.maximum(np.abs(Z-line)-half,-(-Y-.062)); inn=np.maximum(ell(X,Y,Z,(0,-.150,.258),(.032,.100,.019)),0-Y*0-9); d=np.maximum(d,-w); d=np.maximum(d,-inn)
    v,f,_,_=marching_cubes(d,0,spacing=(h,)*3); v+=np.array([x[0],y[0],z[0]]); f=f[:,::-1] if False else f; return v,f
def skin():
    m=bpy.data.materials.get('Moray')
    if m: return m
    m=mat('Moray',(.6,.5,.2),.34,Coat_Weight=.35,Coat_Roughness=.18,Subsurface_Weight=.10,Subsurface_Scale=.006); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'
    n0=N.new('ShaderNodeTexNoise'); n0.inputs['Scale'].default_value=16; n0.inputs['Detail'].default_value=2; L.new(a.outputs['Vector'],n0.inputs[0]); w=N.new('ShaderNodeVectorMath'); w.operation='MULTIPLY_ADD'; L.new(n0.outputs['Color'],w.inputs[0]); w.inputs[1].default_value=(.030,)*3; L.new(a.outputs['Vector'],w.inputs[2])
    v=N.new('ShaderNodeTexNoise'); v.inputs['Scale'].default_value=52; v.inputs['Detail'].default_value=6; v.inputs['Roughness'].default_value=.62; L.new(w.outputs[0],v.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); L.new(v.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.33; e[0].color=(.020,.026,.008,1); e[1].position=.70; e[1].color=(.44,.40,.10,1)
    for q,c in((.45,(.075,.10,.022)),(.56,(.19,.21,.045))): z_=e.new(q); z_.color=(*c,1)
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],n.inputs[0]); k=N.new('ShaderNodeMapRange'); k.inputs[3].default_value=.65; k.inputs[4].default_value=1.25; L.new(n.outputs[0],k.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(r.outputs[0],x.inputs[6]); L.new(k.outputs[0],x.inputs[7])
    i=N.new('ShaderNodeAttribute'); i.attribute_name='inside'; y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(i.outputs['Fac'],y.inputs[0]); L.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.50,.14,.12,1); L.new(y.outputs[2],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.0015; q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=230; L.new(a.outputs['Vector'],q.inputs[0]); L.new(q.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
_cache={}
def eel():
    import os,pickle
    suit=dict(shape=Q.shape('caucasian',.4,'average','average',.6),skin='skin_middleage_caucasian_male.jpg',expression_set='caucasian',expressions=CR.EX,base={})
    def hide(s): B=C.to_blender(s.P)-[0,0,s.ground]; return (B[:,2]>1.40)&(np.abs(B[:,0])<.14)
    h=FO.Folk(dict(suit,hide=hide,dress=[('outfit_toigo_male_double-breasted_suit',None,None),('shoes_shoes01',Q.cloth((.02,.015,.013),rough=.3),None)])); b=h.rig.data.bones; nk=b['Neck'].head_local; O=V((0,nk.y+.004,nk.z+.005)); h.eo=O
    f=os.path.expanduser('/home/claude/w/i-saw-that/t/eel.pkl')
    if not os.path.exists(f): pickle.dump(build(),open(f,'wb'))
    v,F=pickle.load(open(f,'rb')); hinge=np.array(HG)
    lowz=.2585-.012*np.sin(np.clip((-v[:,1]-.05)/.21,0,1)*pi); fwd=np.clip((-v[:,1]-.035)/.045,0,1); jw=np.where(v[:,2]<lowz,1,0)*fwd*np.clip((v[:,2]-.10)/.09,0,1)      # what belongs to the lower jaw
    def jaw(P,w,deg): a=math.radians(deg)*w; y,z=P[:,1]-hinge[1],P[:,2]-hinge[2]; o=P.copy(); o[:,1]=hinge[1]+y*np.cos(a)-z*np.sin(a); o[:,2]=hinge[2]+y*np.sin(a)+z*np.cos(a); return o
    D=dict(aa=21,ee=9,oo=13,mm=-3.0,ff=-1.5,gape=30); lay=lambda P:(P+np.array(O)); sm=np.ones(len(v))
    inside=((np.abs(v[:,0])<.036)&(np.abs(v[:,2]-lowz)<.020)&(v[:,1]<-.055)&(v[:,1]>-.262)).astype(float); nrm=np.zeros_like(v); tri=v[F]; k=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); [np.add.at(nrm,F[:,i],k) for i in range(3)]; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-9
    C0=np.array([0,-.03,.2]); inside*=1.; inside*=(nrm*np.stack([v[:,0]*0,v[:,1]*0,np.sign(lowz-v[:,2])],1)).sum(1)>-.2
    def swell(P): q=(P-C0); return C0+q*np.array([1.9,1.30,1.35])
    def shapes(P,w): return {**{k:lay(jaw(P,w,d)) for k,d in D.items()},'swell':lay(swell(P))}
    o=keyed(h,'eelhead',lay(v),F.tolist(),shapes(v,jw),skin()); a=o.data.attributes.new('inside','FLOAT','POINT'); a.data.foreach_set('value',inside.astype(np.float32))
    # the bottom of the neck follows the chest, the rest the head
    vg=o.vertex_groups; bot=np.clip((.10-v[:,2])/.12,0,1); g2=vg.new(name='Spine2'); g1=vg['Head']
    for q in np.unique(np.round(bot,1)):
        if q>0: idx=np.nonzero(np.round(bot,1)==q)[0].tolist(); g2.add(idx,float(q),'REPLACE'); g1.add(idx,float(1-q),'REPLACE')
    # teeth
    tm=mat('Fang',(.93,.90,.80),.2,Subsurface_Weight=.2); P=[];FF=[];tw=[]
    def tooth(p,d,L,r,w):
        k=len(P); d=V(d).normalized(); a=d.orthogonal().normalized(); b_=d.cross(a)
        for u,rr in((0,1),(.5,.62)): P.extend([tuple(V(p)+d*L*u+(a*math.cos(6.2832*i/7)+b_*math.sin(6.2832*i/7))*r*rr) for i in range(7)])
        P.append(tuple(V(p)+d*L)); FF.extend([(k+i,k+(i+1)%7,k+7+(i+1)%7,k+7+i) for i in range(7)]+[(k+7+i,k+7+(i+1)%7,k+14) for i in range(7)]); tw.extend([w]*15)
    for i in range(11):
        y=-.090-.0155*i; hw=.0300-.0125*((i/10)**1.6)
        for s in(-1,1):
            z=.2585-.012*math.sin(min(1,max(0,(-y-.05)/.21))*pi); big=1.5 if i in(7,9) else 1; tooth((s*hw,y,z+.010),(s*.10,.10,-1),.0135*big,.0025,0); tooth((s*(hw-.0035),y+.007,z-.010),(s*.05,.12,1),.0115*big,.0023,1)
    tp=np.array(P); w_=np.array(tw,float); keyed(h,'fangs',lay(tp),FF,shapes(tp,w_),tm)
    # the fin that runs down his back
    n,kk=60,5; path=[]
    for i in range(n):
        u=i/(n-1); y,z=np.interp(u,[0,.18,.40,.62,.82,1],[-.085,-.02,.066,.118,.116,.100]),np.interp(u,[0,.18,.40,.62,.82,1],[.345,.388,.372,.27,.13,-.02]); path.append((y,z))
    P=[];FF=[]
    for i,(y,z) in enumerate(path):
        a,b_=path[max(0,i-1)],path[min(n-1,i+1)]; t=np.array([b_[0]-a[0],b_[1]-a[1]]); t/=np.linalg.norm(t)+1e-9; nn=np.array([-t[1],t[0]]); nn=nn if nn[1]+nn[0]>0 else -nn; H=.045*min(1,i/9)*(1+.04*math.sin(i*1.9))
        for j in range(kk): q=j/(kk-1); P.append((.004*math.sin(i*.9)*q,y+nn[0]*(H*q-.012),z+nn[1]*(H*q-.012)))
    FF=[(i*kk+j,i*kk+j+1,(i+1)*kk+j+1,(i+1)*kk+j) for i in range(n-1) for j in range(kk-1)]; tp=np.array(P); fo=keyed(h,'fin',lay(tp),FF,{'swell':lay(swell(tp))},skin()); s=fo.modifiers.new('t','SOLIDIFY'); s.thickness=.004; s.offset=0; fo.modifiers.move(len(fo.modifiers)-1,0)
    # small round eyes with heavy, unimpressed lids
    ec=[V((s*.0385,-.165,.317)) for s in(-1,1)]; R=.0175
    def ball(c,s,r,lid=None):
        n,k=28,16; P=[];D=[]
        for i in range(k+1):
            a=pi*i/k*(1 if lid is None else .5)
            for j in range(n): b=6.2832*j/n; P.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))); D.append(a)
        P=np.array(P)*r; F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]; return P,F,np.array(D)
    ax=[V((s*.86,-.50,.08)).normalized() for s in(-1,1)]
    white=mat('EelEye',(.90,.82,.55),.10,Coat_Weight=1.); pup=mat('EelPupil',(.004,.004,.005),.05,Coat_Weight=1.)
    for s,c,d in zip((-1,1),ec,ax):
        P,F_,A=ball(c,s,R); M=np.array(d.to_track_quat('Z','Y').to_matrix()); P=P@M.T+np.array(c); o=keyed(h,f'eye{s}',lay(P),F_,{'swell':lay(swell(P)+np.array(d)*.018)},white); o.data.materials.append(pup); o.data.polygons.foreach_set('material_index',[1 if A[f[0]]<.50 else 0 for f in F_])
        for nm,rest,shut in(('lidU',-38,18),('lidL',142,172)):    # half shells turned about the side-to-side axis
            P,F_,A=ball(c,s,R*1.13,1); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side)
            def turned(deg): q=Matrix.Rotation(math.radians(deg),3,side); ax_=q@up if nm=='lidU' else q@up; M=np.array(ax_.to_track_quat('Z','Y').to_matrix()); return P@M.T+np.array(c)
            # upper lid: its pole looks up and forward; the rim cuts the eye across the top of the pupil
            a0,a1=((14,62) if nm=='lidU' else (-152,-140)); P0,P1=turned(a0),turned(a1); wide=turned(-8 if nm=='lidU' else -164); keyed(h,f'{nm}{s}',lay(P0),F_,{'blink':lay(P1),'shock':lay(wide),'swell':lay(swell(P0)+np.array(d)*.018)},skin())
    h.sk_mouth=O+V((0,-.27,.256)); h.TALL=1.; h.parts['body'].data.materials[0]=skin(); B=h.parts['body']; 
    if 'rest' not in B.data.attributes: v_=np.empty(len(B.data.vertices)*3,np.float32); (B.data.shape_keys.key_blocks[0].data if B.data.shape_keys else B.data.vertices).foreach_get('co',v_); B.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',v_)
    # the suit can swell too
    for nm,ob in h.parts.items():
        if 'suit' in nm:
            me=ob.data; n_=len(me.vertices); v_=np.empty(n_*3); me.vertices.foreach_get('co',v_); v_=v_.reshape(-1,3); nn=np.empty(n_*3); me.vertices.foreach_get('normal',nn); nn=nn.reshape(-1,3); cz=O.z-.30; w=np.exp(-((v_[:,2]-cz)/.30)**2)*np.clip((.42-np.abs(v_[:,0]))/.2,0,1)
            if not me.shape_keys: ob.shape_key_add(name='Basis')
            k=ob.shape_key_add(name='swell'); k.data.foreach_set('co',(v_+nn*(.16*w)[:,None]).astype(np.float32).ravel()); k.value=0
    return h
def briefcase():
    """handle at the origin, hanging down -Z, long along Y"""
    l=mat('Leather',(.10,.035,.014),.38,Coat_Weight=.3); b=mat('Brass2',(.80,.55,.20),.25,1.); L=[prim('box',V((0,0,-.195)),(.105,.43,.30),l,bevel=.014),prim('box',V((0,0,-.135)),(.109,.434,.006),b,bevel=.001),prim('cyl',V((0,0,0)),(.026,.026,.12),l,(pi/2,0,0),.005)]
    for y in(-.062,.062): L.append(prim('box',V((0,y,-.022)),(.016,.012,.055),b,bevel=.003))
    for y in(-.14,.14): L.append(prim('box',V((-.054,y,-.150)),(.008,.045,.035),b,bevel=.003)); L.append(prim('box',V((.054,y,-.150)),(.008,.045,.035),b,bevel=.003))
    import props as K; return K.join(L,'briefcase')
