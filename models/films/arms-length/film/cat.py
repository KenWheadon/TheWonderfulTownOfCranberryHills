"""BUSINESS MEH: a giant hairless cat on his back legs, in a suit that is too small.  meh() -> person
Head space: origin at the bottom of the neck, -Y forward, Z up. h.P_(p) puts a head-space point into the rig's rest space."""
import bpy, math, os, pickle, numpy as np
from mathutils import Vector, Matrix, noise
import folk as FO, crowd as CR, people as Q, character as C
from people import link, mat, prim, cloth
from cyclops import keyed
from eel import smin, ell, cone
from frogs import ball
V=Vector; pi=math.pi; T_=os.path.expanduser('~/w/t/')
HINGE=np.array((0,-.012,.112)); EC=(.0500,-.0870,.1780); ER=.0350; K=1.42
NOSTRIL=(.0085,-.1645,.1375); MOUTH=(0,-.150,.098)
sst=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def mline(x,y): ax=np.abs(x); return .1005-.0075*np.exp(-((ax-.014)/.010)**2)+.0045*np.exp(-(ax/.006)**2)+.010*np.clip((ax-.026)/.025,0,1)**1.5
def build():
    from skimage.measure import marching_cubes
    g=.0026; x=np.arange(-.135,.1351,g); y=np.arange(-.195,.145,g); z=np.arange(-.12,.30,g); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]; A=np.abs(X)
    d=cone(X,Y,Z,(0,.030,-.15),(0,.018,.07),.066,.068,1.05); d=smin(d,ell(X,Y,Z,(0,.010,.192),(.094,.106,.078)),.04)      # neck, skull
    d=smin(d,ell(A,Y,Z,(.056,-.048,.138),(.046,.050,.036)),.028)                                              # cheekbones
    d=smin(d,ell(X,Y,Z,(0,-.100,.118),(.044,.052,.034)),.024); d=smin(d,ell(A,Y,Z,(.0215,-.131,.1165),(.0265,.030,.0215)),.010)   # muzzle and whisker pads
    d=smin(d,ell(X,Y,Z,(0,-.110,.082),(.028,.036,.022)),.018); d=smin(d,ell(A,Y,Z,(.044,-.035,.080),(.030,.045,.026)),.03)   # chin, jowls
    d=smin(d,cone(X,Y,Z,(0,-.070,.212),(0,-.146,.146),.023,.0135),.016); d=smin(d,ell(X,Y,Z,(0,-.153,.141),(.0165,.0125,.0100)),.006)  # bridge, nose leather
    d=smin(d,cone(A,Y,Z,(.022,-.108,.212),(.078,-.070,.222),.0125,.0095),.012)                                 # heavy brow
    d=smin(d,cone(A,Y,Z,(.028,-.118,.146),(.078,-.076,.150),.0080,.0070),.008)                                 # a bag under the eye
    # wrinkles: folds over the brow, between the ears, round the neck and beside the mouth
    fh=np.clip((Z-.205)/.02,0,1)*np.clip((.03-Y)/.05,0,1); d=d-.0030*fh*np.sin((Z+.55*np.abs(Y+.04)*0+.42*A*np.sin(A*40)*.25-.30*A+.10*Y)*2*pi/.0150)*np.clip(1.15-A/.085,0,1)
    d=d-.0022*np.clip((Z-.235)/.02,0,1)*np.sin(X*2*pi/.017+np.sin(Y*30)); d=d-.0046*np.clip((.075-Z)/.03,0,1)*np.sin((Z+.35*Y+.02*np.sin(X*25))*2*pi/.027)
    ck=np.exp(-((A-.060)/.022)**2-((Z-.108)/.030)**2)*np.clip((-.015-Y)/.03,0,1); d=d-.0026*ck*np.sin((Y*.8+Z*.5+A*.3)*2*pi/.0145)
    for s in(-1,1): d=np.maximum(d,-(np.sqrt((X-s*(EC[0]+.003))**2+(Y-EC[1]+.020)**2+(Z-EC[2])**2)-ER*.93)); d=np.maximum(d,-ell(X,Y,Z,(s*NOSTRIL[0],NOSTRIL[1]+.002,NOSTRIL[2]),(.0042,.0075,.0032)))
    L=mline(X,Y); w=np.maximum(np.maximum(np.abs(Z-L)-.0022,Y+.062),A-.049); d=np.maximum(d,-w); d=np.maximum(d,-ell(X,Y,Z,(0,-.098,.100),(.034,.046,.0125))); d=np.maximum(d,-np.maximum(np.maximum(A-.0012,np.abs(Z-.119)-.0125),Y+.150))
    v,f,_,_=marching_cubes(d,0,spacing=(g,)*3); return v+np.array([x[0],y[0],z[0]]),f
def skin():
    m=bpy.data.materials.get('Sphynx')
    if m: return m
    m=mat('Sphynx',(.70,.45,.37),.48,Subsurface_Weight=.22,Subsurface_Scale=.012,Sheen_Weight=.25,Sheen_Roughness=.4); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'
    def tex(s,d=3,dist=0.): q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Distortion'].default_value=dist; L.new(a.outputs['Vector'],q.inputs[0]); return q.outputs[0]
    def rng(s,a0,a1,b0=0,b1=1): r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value,r.inputs[2].default_value,r.inputs[3].default_value,r.inputs[4].default_value=a0,a1,b0,b1; L.new(s,r.inputs[0]); return r.outputs[0]
    def mix(f,c0,c1):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0])
        for i,c in((6,c0),(7,c1)):
            if hasattr(c,'links'): L.new(c,x.inputs[i])
            else: x.inputs[i].default_value=(*c,1)
        return x.outputs[2]
    at=lambda n:(lambda o:(setattr(o,'attribute_name',n),o.outputs['Fac'])[1])(N.new('ShaderNodeAttribute'))
    c=mix(rng(tex(9,3),.38,.62),(.72,.47,.385),(.60,.345,.275)); c=mix(rng(tex(5.5,2,.6),.56,.62),c,(.27,.205,.195)); c=mix(rng(tex(60,2),.62,.75,0,.35),c,(.42,.20,.17)); c=mix(at('pink'),c,(.72,.24,.22)); c=mix(at('fold'),c,(.36,.13,.10)); c=mix(at('inside'),c,(.36,.055,.06)); L.new(c,p.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=95; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,.55,1.5); L.new(a.outputs['Vector'],mp.inputs[0]); L.new(mp.outputs[0],v.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.42; b.inputs['Distance'].default_value=.0022; L.new(rng(v.outputs['Distance'],0,.12),b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def eye_mat():
    m=mat('MehEye',(1,1,1),.04,Coat_Weight=1.); t=m.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeAttribute'); a.attribute_name='lo'; s=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],s.inputs[0])
    def el(rx,ry,e):
        c=N.new('ShaderNodeCombineXYZ')
        for i,r in((0,rx),(1,ry)): q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=r; L.new(s.outputs[i],q.inputs[0]); L.new(q.outputs[0],c.inputs[i])
        l=N.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(c.outputs[0],l.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=1-e; r.inputs[2].default_value=1+e; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L.new(l.outputs['Value'],r.inputs[0]); return r.outputs[0]
    def mx(f,a_,b_):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0])
        for i,c in((6,a_),(7,b_)):
            if hasattr(c,'links'): L.new(c,x.inputs[i])
            else: x.inputs[i].default_value=(*c,1)
        return x.outputs[2]
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=7; w.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],w.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(w.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.22,.40,.10,1); e[1].position=.62; e[1].color=(.80,.80,.16,1)
    # bloodshot whites
    vn=N.new('ShaderNodeTexVoronoi'); vn.feature='DISTANCE_TO_EDGE'; vn.inputs['Scale'].default_value=5; L.new(a.outputs['Vector'],vn.inputs['Vector']); vr=N.new('ShaderNodeMapRange'); vr.inputs[1].default_value=.0; vr.inputs[2].default_value=.045; vr.inputs[3].default_value=.75; vr.inputs[4].default_value=0; L.new(vn.outputs['Distance'],vr.inputs[0]); wh=mx(vr.outputs[0],(.86,.76,.68),(.70,.08,.06))
    c=mx(el(.80,.80,.03),wh,(.05,.06,.02)); c=mx(el(.74,.74,.05),c,r.outputs[0]); c=mx(el(.27,.52,.05),c,(.002,.002,.002)); L.new(c,N['Principled BSDF'].inputs['Base Color']); return m
def crust_mat(): 
    m=mat('Crust',(.40,.235,.055),.75); 
    if len(m.node_tree.nodes)>3: return m
    t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=130; n.inputs['Detail'].default_value=4; L.new(g.outputs['Object'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.17,.075,.012,1); e[1].position=.66; e[1].color=(.70,.52,.17,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.002; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
def crumb(r,seed=0,sq=.7):
    """a lump of what collects in the corner of his eye"""
    bpy.ops.mesh.primitive_ico_sphere_add(radius=1,subdivisions=3); o=bpy.context.object; o.name='crust'; me=o.data; P=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); q=np.array([1+.42*noise.noise(V(p)*1.4+V((seed*3.1,0,0)))+.24*noise.noise(V(p)*3.6+V((0,seed,0))) for p in P]); P=P*q[:,None]*r*[1,sq,1]; me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.shade_smooth(); me.materials.append(crust_mat()); return o
def ear(sx):
    """a satellite dish of an ear"""
    n,k=22,22; P=[]; H=.158
    b0=np.array([sx*.030,-.034,.246]); b1=np.array([sx*.099,.000,.176]); tip=np.array([sx*.128,-.010,.262+H*.62]); c0=(b0+b1)/2
    for i in range(k):
        u=i/(k-1); ctr=c0*(1-u)+tip*u+np.array([sx*.012,0,.0])*math.sin(u*pi); half=(b1-b0)/2*(1-u**1.55)**.85*(1+.30*math.sin(min(1,u*1.6)*pi)*(1-u)); up=tip-c0; up/=np.linalg.norm(up); nr=np.cross(half/ (np.linalg.norm(half)+1e-9),up); nr=nr if nr[1]>0 else -nr
        for j in range(n): a=2*j/(n-1)-1; deep=.050*math.sin(min(1,u*1.1+.18)*pi*.9)**.8*(1-u**3); P.append(ctr+half*a*(1+.0*a)+nr*deep*(1-a*a)-nr*.004*math.sin(a*9+u*8)*(1-u)*.5)
    F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)]; return np.array(P),F
def at_(ob,n,x):
    a=ob.data.attributes.get(n) or ob.data.attributes.new(n,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(x,np.float32))
def pinstripe(s,name,meta):
    m=cloth((.030,.036,.070),rough=.75,normal=1.2)(s,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='PINGPONG'; w.inputs[1].default_value=.0125; L.new(q.outputs[0],w.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=.0011; L.new(w.outputs[0],g.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=.75; L.new(g.outputs[0],k.inputs[0]); L.new(k.outputs[0],x.inputs[0]); L.new(p.inputs['Base Color'].links[0].from_socket,x.inputs[6]); x.inputs[7].default_value=(.62,.62,.70,1); L.new(x.outputs[2],p.inputs['Base Color']); return m
SUIT='outfit_toigo_male_double-breasted_suit'
def meh():
    sh={**Q.shape('caucasian',.35,'average','max',.2),'stomach/stomach-pregnant-incr':1.}
    def hide(s): B=C.to_blender(s.P)-[0,0,s.ground]; return ((B[:,2]>1.40)&(np.abs(B[:,0])<.14))|(B[:,2]<.20)
    h=FO.Folk(dict(shape=sh,skin='skin_middleage_caucasian_male.jpg',expression_set='caucasian',expressions=CR.EX,base={},hide=hide,dress=[(SUIT,pinstripe,None)]))
    b=h.rig.data.bones; nk=b['Neck'].head_local; O=np.array((0,nk.y-.012,nk.z-.012)); lay=lambda P:np.asarray(P,float)*K+O; sk=skin()
    f=T_+'cat.pkl'
    if not os.path.exists(f): pickle.dump(build(),open(f,'wb'))
    v,F=pickle.load(open(f,'rb')); lz=mline(v[:,0],v[:,1]); below=v[:,2]<lz; ax=np.abs(v[:,0])
    def jaw(P,w,deg): a=math.radians(deg)*w; y,z=P[:,1]-HINGE[1],P[:,2]-HINGE[2]; o=np.array(P,float); o[:,1]=HINGE[1]+y*np.cos(a)-z*np.sin(a); o[:,2]=HINGE[2]+y*np.sin(a)+z*np.cos(a); return o
    jw=np.where(below,1.,0)*sst(-.010,-.075,v[:,1])*sst(.020,.072,v[:,2])*np.clip(1.25-np.clip(ax-.040,0,1)/.03,0,1)
    front=sst(-.055,-.085,v[:,1]); up=np.where(~below,1.,0)*front*np.exp(-((v[:,2]-lz)/.014)**2); lo=np.where(below,1.,0)*front*np.exp(-((v[:,2]-lz)/.016)**2); cor=front*np.exp(-((ax-.046)/.016)**2-((v[:,2]-lz)/.020)**2)
    sg=np.sign(v[:,0]); D=dict(aa=22,ee=9,oo=13,mm=-1.5,ff=2,gape=40); S={}
    for k_,d in D.items(): S[k_]=jaw(v,jw,d)
    S['aa'][:,2]+=.004*up; S['gape'][:,2]+=.009*up; S['gape'][:,0]+=sg*.006*cor; S['ee'][:,0]+=sg*.005*cor; S['ee'][:,2]+=.004*up; S['oo'][:,0]-=v[:,0]*.30*(up+lo); S['oo'][:,1]-=.008*(up+lo)
    add=lambda *k:v+np.stack(k,1); z0=0*ax; S['smile']=add(sg*.004*cor,.002*cor,.013*cor); S['frown']=add(sg*.003*cor,z0,-.017*cor-.004*lo); S['pout']=add(z0,-.012*lo,.004*lo)
    br=np.exp(-((v[:,2]-.216)/.020)**2)*sst(-.02,-.06,v[:,1]); S['sad']=add(z0,z0,br*(.017*np.exp(-((ax-.018)/.020)**2)-.010*np.exp(-((ax-.080)/.022)**2))); S['shock']=add(z0,z0,.013*br); S['angry']=add(z0,z0,-.013*br*np.exp(-((ax-.025)/.03)**2)+.006*br*np.exp(-((ax-.08)/.02)**2))
    ck=np.exp(-((ax-.058)/.030)**2-((v[:,2]-.105)/.034)**2)*sst(.02,-.05,v[:,1]); S['full']=add(sg*.036*ck,-.012*ck,z0)
    tri=v[F]; nr=np.zeros_like(v); kk=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); [np.add.at(nr,F[:,i],kk) for i in range(3)]; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
    if (nr[:,2]*(v[:,2]-.12)).mean()<0: F=F[:,::-1]; nr=-nr
    ins=((np.abs(v[:,2]-lz)<.018)&(v[:,1]>-.150)&(v[:,1]<-.045)&(ax<.047)&((nr[:,2]*np.sign(lz-v[:,2]))>.35)).astype(float); nose=sst(.0195,.0145,np.linalg.norm((v-[0,-.158,.1415])*[1.,1.,1.35],axis=1)); lid_=sst(.0485,.040,np.linalg.norm(np.stack([ax,v[:,1],v[:,2]],1)-[EC[0],EC[1]-.010,EC[2]],axis=1))
    # the bottoms of the folds are darker: compare with a smoothed copy
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); cnt=np.maximum(np.bincount(E[:,0],minlength=len(v)),1); sm=v.copy()
    for _ in range(14): sm=np.stack([np.bincount(E[:,0],sm[E[:,1],i],minlength=len(v)) for i in range(3)],1)/cnt[:,None]
    fold=np.clip(((sm-v)*nr).sum(1)/.0024,0,1)*.62*(1-ins)*(1-nose)
    o=keyed(h,'cathead',lay(v),F.tolist(),{k_:lay(P) for k_,P in S.items()},sk); at_(o,'inside',ins); at_(o,'pink',np.maximum(nose*.95,lid_*.55)); at_(o,'fold',fold)
    g2=o.vertex_groups.new(name='Spine2'); g1=o.vertex_groups['Head']; bot=np.round(np.clip((.040-v[:,2])/.09,0,1),1)
    for q in np.unique(bot):
        if q>0: idx=np.nonzero(bot==q)[0].tolist(); g2.add(idx,float(q),'REPLACE'); g1.add(idx,float(1-q),'REPLACE')
    # ears that go up when there is food and down when it is far
    for sx in(-1,1):
        P,Fe=ear(sx); c=np.array([sx*.064,-.016,.215]); rt=lambda *R:c+(P-c)@np.array(Matrix.Rotation(math.radians(R[0]),3,'X')@Matrix.Rotation(math.radians(R[1]*sx),3,'Y')).T
        e=keyed(h,f'ear{sx}',lay(P),Fe,{'perk':lay(rt(10,-10)),'flat':lay(rt(-22,52))},sk); u=np.repeat(np.linspace(0,1,22),22); a=np.abs(np.tile(np.linspace(-1,1,22),22)); at_(e,'pink',np.clip(1-a*.75,0,1)*.62*(1-u*.4)); at_(e,'inside',np.zeros(len(P))); at_(e,'fold',np.zeros(len(P))); t=e.modifiers.new('t','SOLIDIFY'); t.thickness=.0055*K; t.offset=0; s=e.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
        for q in('t','s'): e.modifiers.move(e.modifiers.find(q),0 if q=='t' else 1)
    # wet, enormous, bloodshot eyes
    em=eye_mat(); h.eyeW=[]
    for s in(-1,1):
        nm='LR'[s<0]; c=np.array((s*EC[0],EC[1],EC[2])); d=V((s*.30,-.95,.02)).normalized(); side=V((0,0,1)).cross(d).normalized(); up_=d.cross(side); M=np.array(Matrix((side,up_,d)).transposed()); P,F_,U=ball(ER)
        rt=lambda ya,pi_:np.array(Matrix.Rotation(math.radians(ya),3,'Z')@Matrix.Rotation(math.radians(pi_),3,side)); pos=lambda R:lay((P@M.T)@R.T+c)
        keyed(h,'eye'+nm,pos(np.eye(3)),F_,{'eyes_left':pos(rt(24,0)),'eyes_right':pos(rt(-24,0)),'eyes_down':pos(rt(0,20)),'eyes_up':pos(rt(0,-20))},em,lo=U)
        P2,F2,_=ball(ER*1.06,True)
        def a(g,roll=0.,low=False): A=(-up_ if low else up_)*math.cos(math.radians(g))-d*math.sin(math.radians(g)); A=Matrix.Rotation(math.radians(roll*s),3,d)@A; return lay(P2@np.array(A.to_track_quat('Z','Y').to_matrix()).T+c)
        for lid,sh_ in(('lidU',dict(base=(12,8),blink=(-34,0),shock=(44,0),sad=(8,-24),angry=(2,26),slit=(-10,4))),('lidL',dict(base=(42,0),blink=(-22,0),shock=(58,0),sad=(30,0),slit=(20,0),smile=(30,0)))):
            lw=lid=='lidL'; l=keyed(h,lid+nm,a(*sh_['base'],lw),F2,{**{k_:a(*q,lw) for k_,q in sh_.items() if k_!='base'}},sk); n2=len(P2); at_(l,'inside',np.zeros(n2)); at_(l,'pink',np.full(n2,.35)); at_(l,'fold',np.zeros(n2))
    # teeth: small ones, and four that are not
    tm=mat('MehTooth',(.88,.80,.58),.22,Coat_Weight=.5); P=[];FF=[];tw=[]
    def tooth(x,up,Ln,r,yy):
        z=float(mline(np.array(x),0)); k_=len(P); s=-1 if up else 1; z+=(.006 if up else -.006)
        for u,rr in((0,1),(.45,.75),(.8,.35)): P.extend([(x+math.cos(6.2832*i/8)*r*rr,yy+math.sin(6.2832*i/8)*r*rr-.002*u,z+s*Ln*u) for i in range(8)])
        P.append((x,yy-.002,z+s*Ln)); FF.extend([(k_+j*8+i,k_+j*8+(i+1)%8,k_+j*8+8+(i+1)%8,k_+j*8+8+i) for j in(0,1) for i in range(8)]+[(k_+16+i,k_+16+(i+1)%8,k_+24) for i in range(8)]); tw.extend([0. if up else 1.]*25)
    for s in(-1,1):
        tooth(s*.0205,True,.021,.0042,-.137); tooth(s*.0175,False,.017,.0037,-.137)
        for i in range(3): tooth(s*(.003+.0052*i),True,.0065,.0022,-.146+.0012*i); tooth(s*(.0025+.0045*i),False,.0055,.0019,-.144+.001*i)
    tp=np.array(P); tw=np.array(tw); keyed(h,'teeth_',lay(tp),FF,{k_:lay(jaw(tp,tw,d)) for k_,d in D.items()},tm)
    n,k_=22,14; P=np.array([(.021*math.sin(pi*j/(k_-1)-pi/2)*(1-.35*(i/(n-1))**4)*1.,-.045-.098*i/(n-1),.0885+.004*math.cos(2*pi*j/(k_-1))) for i in range(n) for j in range(k_)]); FF=[(i*k_+j,i*k_+j+1,(i+1)*k_+j+1,(i+1)*k_+j) for i in range(n-1) for j in range(k_-1)]; w=np.ones(len(P)); t=keyed(h,'tongue_',lay(P),FF,{k_:lay(jaw(P,w,d)) for k_,d in D.items()},mat('MehTongue',(.70,.17,.18),.3,Coat_Weight=.6)); q=t.modifiers.new('t','SOLIDIFY'); q.thickness=.008; t.modifiers.move(len(t.modifiers)-1,0)
    # crust in the corners of the eyes, some whiskers (bent), and what lives under the nose
    from scipy.spatial import cKDTree
    KD=cKDTree(v); h.snap=lambda p,off=.0:(lambda i:v[i]+nr[i]*off)(KD.query(np.asarray(p,float))[1]); h.nrm=lambda p:nr[KD.query(np.asarray(p,float))[1]]
    L_=[]; r=np.random.default_rng(4)
    for s in(-1,1):
        for i,(x_,y_,z_,R) in enumerate(((.0205,-.121,.166,.0068),(.0225,-.122,.156,.0082),(.028,-.124,.148,.0066),(.0365,-.1215,.1455,.0052),(.0185,-.119,.177,.0042),(.047,-.119,.1435,.0046),(.060,-.112,.1445,.0038),(.030,-.126,.139,.0040))): o_=crumb(R*K,i+s*3); o_.location=lay(h.snap((s*x_,y_,z_),.0015)); o_.rotation_euler=r.uniform(-2,2,3); L_.append(o_)
    bpy.context.view_layer.update(); h.rigid('Head',L_,'crusts')
    from setpieces import curves
    W=[]
    for s in(-1,1):
        for i in range(7): p0=h.snap((s*(.026+.004*(i%3)),-.150,.108+.0045*i)); kink=r.uniform(-.02,.02); W.append(([tuple(lay(p0+np.array([s*q_*(.040+.012*(i%4)),.012*q_*q_,.010*math.sin(q_*7+i)*q_+kink*q_*q_-.008*q_]))) for q_ in np.linspace(0,1,9)],False))
    h.weld('whisk',curves(W,.0007*K,mat('Whisker',(.75,.70,.64),.4),'whisk',2),'Head')
    # hands and body in the same skin
    B=h.parts['body']; B.data.materials[0]=sk; vv=np.empty(len(B.data.vertices)*3,np.float32); (B.data.shape_keys.key_blocks[0].data if B.data.shape_keys else B.data.vertices).foreach_get('co',vv)
    if 'rest' not in B.data.attributes: B.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',vv)
    for q in('inside','pink','fold'): at_(B,q,np.zeros(len(vv)//3))
    claw=mat('Claw',(.80,.72,.58),.2,Coat_Weight=.6)
    for Sd in('Left','Right'):
        for fg in('Index','Middle','Ring','Pinky','Thumb'):
            bn=Sd+'Hand'+fg+'3'
            if bn not in b: continue
            h_,t_=b[bn].head_local,b[bn].tail_local; d=(t_-h_).normalized(); o_=prim('sph',t_-d*.006,(.021,.021,.026),sk,bevel=0,seg=14); c_=bpy.ops.mesh.primitive_cone_add(radius1=.0042,depth=.022,vertices=10); c_=bpy.context.object; c_.data.materials.append(claw); c_.matrix_world=Matrix.Translation(t_+d*.012)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); [at_(o_,q,np.full(len(o_.data.vertices),.3 if q=='pink' else 0)) for q in('inside','pink','fold')]; o_.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array([tuple(x.co) for x in o_.data.vertices],np.float32).ravel()); h.rigid(bn,[o_],'tip'+Sd+fg); h.rigid(bn,[c_],'claw'+Sd+fg)
        # big bare paws
        a_=b[Sd+'Foot'].head_local; g=h.ground; x0=a_.x; y0=b[Sd+'ToeBase'].head_local.y; Ps=[]
        fp=T_+f'paw4{Sd}.pkl'
        if not os.path.exists(fp):
            from skimage.measure import marching_cubes
            G=.0045; x=np.arange(-.10,.1001,G); y=np.arange(-.155,.20,G); z=np.arange(-.006,.17,G); X,Y,Z=[q.astype(np.float32) for q in np.meshgrid(x,y,z,indexing='ij')]; dy=a_.y-y0; d=ell(X,Y,Z,(0,-.020,.034),(.062,.085,.034)); d=smin(d,cone(X,Y,Z,(0,.0,.030),(0,dy-.002,.125),.036,.026),.035); d=smin(d,cone(X,Y,Z,(0,-.01,.036),(0,dy+.012,.040),.040,.037),.03); d=smin(d,cone(X,Y,Z,(0,dy+.004,.040),(0,dy-.004,.15),.036,.030),.03); d=smin(d,ell(X,Y,Z,(0,dy+.02,.030),(.038,.045,.030)),.03)
            for i in range(4): xx=(-.045,-.016,.016,.045)[i]; d=smin(d,ell(X,Y,Z,(xx,-.098+(.014 if i in(0,3) else 0),.024),(.0195,.038,.025)),.006)
            d=np.maximum(d,-Z+.001); d=d-.0025*np.sin(Z*2*pi/.022+Y*20)*np.clip((Z-.06)/.03,0,1); pv,pf,_,_=marching_cubes(d,0,spacing=(G,)*3); pickle.dump((pv+[x[0],y[0],z[0]],pf),open(fp,'wb'))
        pv,pf=pickle.load(open(fp,'rb')); W_=np.zeros((len(pv),len(h.bones)),np.float32); W_[:,h.bones.index(Sd+'Foot')]=1; tq=sst(-.03,-.07,pv[:,1]); W_[:,h.bones.index(Sd+'ToeBase')]=tq; W_[:,h.bones.index(Sd+'Foot')]=1-tq; o_=h.skinned('paw'+Sd,pv+[x0,y0,g],pf[:,::-1].tolist(),W_,sk,0,0); [at_(o_,q,np.zeros(len(pv))+(.35*(pv[:,1]<-.09) if q=='pink' else 0)) for q in('inside','pink','fold')]
    # shirt collar round the thick neck, and a small loud tie
    n=56; P=[]; prof=((-.050,.004),(.004,.009),(.030,.012),(.033,.017),(.008,.027),(-.022,.036))
    for z,e in prof:
        for j in range(n+1): u=.13+(2*pi-.26)*j/n; r_=.0705+e; dz=.028*math.exp(-min(u,2*pi-u)**2*2.2)*(z>-.04); P.append(lay((r_*math.sin(u)*1.04,.0215-r_*math.cos(u)*1.03,z-dz-.018)).tolist())
    F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new('collar'); me.from_pydata(P,[],F_); me.shade_smooth(); me.materials.append(mat('MehCollar',(.78,.77,.74),.8)); o_=link(bpy.data.objects.new('collar',me)); t=o_.modifiers.new('t','SOLIDIFY'); t.thickness=.003; bpy.context.view_layer.update(); h.rigid('Spine2',[o_],'collar')
    G=h.garments[SUIT][0]; tie=mat('MehTie',(.55,.018,.020),.38,Sheen_Weight=.4); fy=lambda z:float(G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0])<.05)][:,1].min()); top=lay((0,-.066,-.040)); P=[]; zz=[top[2]+.012,top[2]-.022,top[2]-.045,top[2]-.13,top[2]-.20,top[2]-.235]; ww=[.026,.020,.022,.036,.044,.002]; yy=[top[1]-.004,top[1]-.016]+[min(top[1]-.012,fy(z)-.012) for z in zz[2:]]
    for z,w,y in zip(zz,ww,yy): P+=[(-w,y+.004,z),(0,y-.004,z),(w,y+.004,z)]
    me=bpy.data.meshes.new('tie'); me.from_pydata(P,[],[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(5) for j in(0,1)]); me.materials.append(tie); o_=link(bpy.data.objects.new('tie',me)); t=o_.modifiers.new('t','SOLIDIFY'); t.thickness=.008; q=o_.modifiers.new('b','BEVEL'); q.width=.002; bpy.context.view_layer.update(); h.rigid('Spine2',[o_],'tie')
    h.P_=lambda x:V(lay(x).tolist()); h.K=K; h.sk_mouth=h.P_(MOUTH); h.TALL=1.; h.tailroot=(0,b['Hips'].head_local.y+.10,b['Hips'].head_local.z-.02); return h
