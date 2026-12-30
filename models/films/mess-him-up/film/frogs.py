"""The Yakuza Frogs: suits, wide wet heads that talk, croaking throats, gold eyes that blink one at a time.  frog('boss'|'deal'|'big'|'small')"""
import bpy, math, os, pickle, numpy as np
from mathutils import Vector, Matrix
import folk as FO, crowd as CR, people as Q, character as C
from people import link, mat, prim, cloth
from cyclops import keyed
from eel import smin, ell, cone
V=Vector; pi=math.pi
HINGE=np.array((0,.035,.112)); EC=(.082,-.052,.222); ER=.042
def mline(y): return .116+.020*np.clip((y+.10)/.14,0,1)**2-.004*np.clip((-y-.10)/.09,0,1)     # the long flat smile
def build():
    from skimage.measure import marching_cubes
    h=.0034; x=np.arange(-.19,.1901,h); y=np.arange(-.235,.16,h); z=np.arange(-.09,.30,h); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]
    d=cone(X,Y,Z,(0,.018,-.13),(0,.012,.06),.080,.108,1.05); d=smin(d,ell(X,Y,Z,(0,-.012,.142),(.150,.150,.078)),.05)
    d=smin(d,ell(X,Y,Z,(0,-.100,.132),(.118,.102,.050)),.04); d=smin(d,ell(X,Y,Z,(0,-.045,.078),(.138,.140,.055)),.04)
    for s in(-1,1):
        d=smin(d,np.sqrt((X-s*EC[0])**2+(Y-EC[1]-.006)**2+(Z-EC[2]+.004)**2)-(ER+.005),.030); d=smin(d,ell(X,Y,Z,(s*.026,-.186,.158),(.010,.010,.007)),.012)
        d=smin(d,cone(X,Y,Z,(s*.118,-.01,.175),(s*.118,.10,.115),.014,.010),.030)      # the fold behind the eye
    # sockets for the eyes, so the skin never covers them
    for s in(-1,1): d=np.maximum(d,-(np.sqrt((X-s*(EC[0]+.012))**2+(Y-EC[1]+.026)**2+(Z-EC[2]-.004)**2)-ER*.90))
    L=mline(Y); w=np.maximum(np.abs(Z-L)-.0032,Y-.018); d=np.maximum(d,-w); d=np.maximum(d,-ell(X,Y,Z,(0,-.070,.118),(.108,.112,.016)))
    v,f,_,_=marching_cubes(d,0,spacing=(h,)*3); return v+np.array([x[0],y[0],z[0]]),f
KIND=dict(
 boss=dict(a=(.045,.060,.018),b=(.20,.20,.050),belly=(.62,.55,.26),spot=(.020,.024,.008),wart=1.,k=1.16,iris=(.85,.50,.06),suit='white',shape=dict(old=.6,weight='max',belly=.7)),
 deal=dict(a=(.040,.33,.018),b=(.13,.62,.030),belly=(.85,.82,.55),spot=(.03,.25,.01),wart=.0,k=.94,iris=(.80,.030,.010),suit='plum',shape=dict(old=.0,weight='average',belly=0)),
 big=dict(a=(.13,.070,.025),b=(.34,.20,.070),belly=(.70,.58,.36),spot=(.050,.022,.010),wart=1.5,k=1.22,iris=(.75,.62,.20),suit='black',shape=dict(old=.2,weight='max',belly=1.,muscle='max')),
 small=dict(a=(.012,.10,.55),b=(.03,.28,.85),belly=(.10,.40,.85),spot=(.004,.006,.016),wart=0,k=1.0,iris=(.10,.06,.03),suit='grey',shape=dict(old=.0,weight='min',belly=0)))
def skin(kind):
    n='Frog_'+kind; m=bpy.data.materials.get(n)
    if m: return m
    K=KIND[kind]; m=mat(n,K['a'],.26,Coat_Weight=.55,Coat_Roughness=.12,Subsurface_Weight=.12,Subsurface_Scale=.008); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'
    def noise(s,d=3,off=0):
        q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; o=N.new('ShaderNodeMapping'); o.inputs[1].default_value=(off,off*.7,0); L.new(a.outputs['Vector'],o.inputs[0]); L.new(o.outputs[0],q.inputs[0]); return q.outputs[0]
    def rng(s,a0,a1,b0=0,b1=1): r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value,r.inputs[2].default_value,r.inputs[3].default_value,r.inputs[4].default_value=a0,a1,b0,b1; L.new(s,r.inputs[0]); return r.outputs[0]
    def mix(f,c0,c1):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0])
        for i,c in((6,c0),(7,c1)):
            if hasattr(c,'links'): L.new(c,x.inputs[i])
            else: x.inputs[i].default_value=(*c,1)
        return x.outputs[2]
    c=mix(rng(noise(14,4),.35,.65),K['a'],K['b']); s0,s1={'small':(.545,.555),'deal':(.70,.74)}.get(kind,(.56,.60)); c=mix(rng(noise(24 if kind!='small' else 17,2,5.),s0,s1),c,K['spot'])
    i=N.new('ShaderNodeAttribute'); i.attribute_name='belly'; c=mix(i.outputs['Fac'],c,K['belly']); j=N.new('ShaderNodeAttribute'); j.attribute_name='inside'; c=mix(j.outputs['Fac'],c,(.30,.07,.07)); L.new(c,p.inputs['Base Color'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25+.35*min(1,K['wart']); b.inputs['Distance'].default_value=.0015+.0028*K['wart']; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=62 if K['wart'] else 230; L.new(a.outputs['Vector'],vo.inputs[0]); L.new(rng(vo.outputs['Distance'],0,.55,1,0),b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def eye_mat(kind):
    n='FrogEye_'+kind; m=bpy.data.materials.get(n)
    if m: return m
    m=mat(n,(1,1,1),.05,Coat_Weight=1.); t=m.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeAttribute'); a.attribute_name='lo'; s=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],s.inputs[0])
    def el(rx,ry,e): 
        c=N.new('ShaderNodeCombineXYZ')
        for i,r in((0,rx),(1,ry)): q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=r; L.new(s.outputs[i],q.inputs[0]); L.new(q.outputs[0],c.inputs[i])
        l=N.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(c.outputs[0],l.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=1-e; r.inputs[2].default_value=1+e; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L.new(l.outputs['Value'],r.inputs[0]); return r.outputs[0]
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=9; w.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],w.inputs[0]); I=KIND[kind]['iris']; r=N.new('ShaderNodeValToRGB'); L.new(w.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.38; e[0].color=(I[0]*.45,I[1]*.35,I[2]*.3,1); e[1].position=.58; e[1].color=(*I,1)
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(el(.80,.80,.03),x.inputs[0]); x.inputs[6].default_value=(.05,.035,.01,1); L.new(r.outputs[0],x.inputs[7]); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(el(.50,.235,.05),y.inputs[0]); L.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.002,.002,.002,1); L.new(y.outputs[2],N['Principled BSDF'].inputs['Base Color']); return m
SUIT=dict(white=(.80,.76,.68),plum=(.20,.018,.055),black=(.022,.022,.026),grey=(.30,.31,.34))
def ball(r,half=False,n=36,k=22):
    P=[]
    for i in range(k+1):
        a=pi*i/k*(.5 if half else 1)
        for j in range(n): b=2*pi*j/n; P.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    P=np.array(P); return P*r,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)],P
def frog(kind):
    K=KIND[kind]; S=K['shape']; sh={**Q.shape('asian',S['old'],S.get('muscle','average'),S['weight'],.4)}
    if S['belly']: sh['stomach/stomach-pregnant-incr']=S['belly']
    def hide(s): B=C.to_blender(s.P)-[0,0,s.ground]; return (B[:,2]>1.42)&(np.abs(B[:,0])<.14)
    h=FO.Folk(dict(shape=sh,skin='skin_middleage_caucasian_male.jpg',expression_set='caucasian',expressions=CR.EX,base={},hide=hide,dress=[('outfit_toigo_male_double-breasted_suit',cloth(SUIT[K['suit']],rough=.7),None),('shoes_shoes01',Q.cloth((.02,.015,.013),rough=.25),None)]))
    b=h.rig.data.bones; nk=b['Neck'].head_local; O=np.array((0,nk.y-.006,nk.z+.020)); k_=K['k']; h.kind=kind; lay=lambda P:np.asarray(P)*k_+O; sk=skin(kind)
    f=os.path.expanduser('~/w/t/frog.pkl')
    if not os.path.exists(f): pickle.dump(build(),open(f,'wb'))
    v,F=pickle.load(open(f,'rb')); lz=mline(v[:,1]); below=v[:,2]<lz
    jw=np.where(below,1.,0)*np.clip((.030-v[:,1])/.05,0,1)*np.clip((v[:,2]-.005)/.055,0,1)
    def jaw(P,w,deg): a=math.radians(deg)*w; y,z=P[:,1]-HINGE[1],P[:,2]-HINGE[2]; o=P.copy(); o[:,1]=HINGE[1]+y*np.cos(a)-z*np.sin(a); o[:,2]=HINGE[2]+y*np.sin(a)+z*np.cos(a); return o
    def sac(P):       # the throat blows up like a balloon, hanging under the chin
        c=np.array([0,-.105,.035]); q=P-c; n=q/(np.linalg.norm(q,axis=1,keepdims=True)+1e-9); w=np.clip((lz_of(P)-.014-P[:,2])/.030,0,1)*np.clip((.02-P[:,1])/.07,0,1)*np.clip((P[:,2]+.07)/.05,0,1); w=w*w*(3-2*w); return P*(1-w)[:,None]+(c+n*np.array([.150,.125,.098]))*w[:,None]
    lz_of=lambda P:mline(P[:,1]); D=dict(aa=17,ee=7,oo=10,mm=-1.2,ff=-.6,gape=30)
    def shapes(P,w): return {**{k:lay(jaw(P,w,d)) for k,d in D.items()},'croak':lay(sac(P))}
    frown=v.copy(); fr=np.clip((np.abs(v[:,0])-.06)/.07,0,1)*np.exp(-((v[:,2]-lz)/.03)**2)*np.clip((.03-v[:,1])/.04,0,1); frown[:,2]-=.016*fr; smile=v.copy(); smile[:,2]+=.012*fr
    tri=v[F]; nr=np.zeros_like(v); kk=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); [np.add.at(nr,F[:,i],kk) for i in range(3)]; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
    if (nr[:,2]*(v[:,2]-.1)).mean()<0: F=F[:,::-1]; nr=-nr
    ins=((np.abs(v[:,2]-lz)<.020)&(v[:,1]<.02)&((nr[:,2]*np.sign(lz-v[:,2]))>.25)).astype(np.float32); bel=np.clip((lz-.004-v[:,2])/.018,0,1)*np.clip((.05-v[:,1])/.08,0,1)*(1-ins)
    o=keyed(h,'froghead',lay(v),F.tolist(),{**shapes(v,jw),'frown':lay(frown),'smile':lay(smile)},sk)
    def at(ob,n,x): ob.data.attributes.new(n,'FLOAT','POINT').data.foreach_set('value',np.asarray(x,np.float32))
    at(o,'inside',ins); at(o,'belly',bel); r_=(v if kind!='x' else v).astype(np.float32); o.data.attributes['rest'].data.foreach_set('vector',r_.ravel())
    g2=o.vertex_groups.new(name='Spine2'); g1=o.vertex_groups['Head']; bot=np.round(np.clip((.045-v[:,2])/.10,0,1),1)
    for q in np.unique(bot):
        if q>0: idx=np.nonzero(bot==q)[0].tolist(); g2.add(idx,float(q),'REPLACE'); g1.add(idx,float(1-q),'REPLACE')
    # eyes
    em=eye_mat(kind)
    for s in(-1,1):
        nm='LR'[s<0]; c=np.array((s*EC[0],EC[1],EC[2])); d=V((s*.50,-.86,.06)).normalized(); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side); M=np.array(Matrix((side,up,d)).transposed()); P,F_,U=ball(ER)
        rt=lambda ya,pi_:np.array(Matrix.Rotation(math.radians(ya),3,'Z')@Matrix.Rotation(math.radians(pi_),3,side)); pos=lambda R:lay((P@M.T)@R.T+c)
        e=keyed(h,'eye'+nm,pos(np.eye(3)),F_,{'eyes_left':pos(rt(24,0)),'eyes_right':pos(rt(-24,0)),'eyes_down':pos(rt(0,18)),'eyes_up':pos(rt(0,-18))},em,lo=U)
        for lid,open_,shut,wide,mean in(('lidU',38,-14,58,16),('lidL',-152,-168+22,-160,-146)):
            P2,F2,_=ball(ER*(1.075 if lid=='lidU' else 1.055),True); tr=lambda g:(lambda A:lay(P2@np.array(V(A).to_track_quat('Z','Y').to_matrix()).T+c))(tuple((d*math.cos(math.radians(90+0*g))+0*d)) if 0 else tuple(Matrix.Rotation(-math.radians(g),3,side)@up if lid=='lidU' else Matrix.Rotation(-math.radians(g+90+0),3,side)@d))
            # upper: the half shell's pole is straight up, tipped back by open_; to close, it tips forward over the eye
            if lid=='lidU': a=lambda g:(lambda A:lay(P2@np.array(A.to_track_quat('Z','Y').to_matrix()).T+c))(up*math.cos(math.radians(g))-d*math.sin(math.radians(g)))
            else: a=lambda g:(lambda A:lay(P2@np.array(A.to_track_quat('Z','Y').to_matrix()).T+c))(-up*math.cos(math.radians(g))-d*math.sin(math.radians(g)))
            G=dict(lidU=(24,-28,48,2),lidL=(40,-30,52,26))[lid]
            # every pose is the open lid turned about the eye's own axis, so a half closed lid lies on the eye and does not shrink into it; 'mid...' is the correction for half way
            Z=lambda g:((up if lid=='lidU' else -up)*math.cos(math.radians(g))-d*math.sin(math.radians(g))).normalized(); Q0=Z(G[0]).to_track_quat('Z','Y'); a=lambda g:lay(P2@np.array((Z(G[0]).rotation_difference(Z(g))@Q0).to_matrix()).T+c); mid=a(G[0])+a((G[0]+G[1])/2)-(a(G[0])+a(G[1]))/2
            l=keyed(h,lid+nm,a(G[0]),F2,{'blink':a(G[1]),'blink'+nm:a(G[1]),'shock':a(G[2]),'slit':a(G[3]),'midblink':mid,'midblink'+nm:mid},sk); at(l,'inside',np.zeros(len(P2))); at(l,'belly',np.zeros(len(P2)))
    # ear drums
    for s in(-1,1):
        dr=V((s*.96,.25,.12)).normalized(); o_=prim('sph',V((0,0,0)),(.040*k_,.040*k_,.010*k_),mat('Drum_'+kind,tuple(x*.55 for x in K['b']),.35),bevel=0); o_.matrix_world=Matrix.Translation(V(lay((s*.128,.045,.150)).tolist()))@dr.to_track_quat('Z','Y').to_matrix().to_4x4(); h.rigid('Head',[o_],f'drum{s}')
    # hands: skin, and round pads on the finger tips
    B=h.parts['body']; B.data.materials[0]=sk; vv=np.empty(len(B.data.vertices)*3,np.float32); (B.data.shape_keys.key_blocks[0].data if B.data.shape_keys else B.data.vertices).foreach_get('co',vv)
    if 'rest' not in B.data.attributes: B.data.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',vv)
    at(B,'inside',np.zeros(len(vv)//3)); bv=vv.reshape(-1,3); at(B,'belly',((bv[:,2]-h.rig.data.bones['Hips'].head_local.z>.22)&(np.abs(bv[:,0])<.15)).astype(np.float32)); pm=sk if kind!='deal' else mat('Pad',(.95,.30,.03),.3,Coat_Weight=.5)
    for Sd in('Left','Right'):
        for fg in('Thumb','Index','Middle','Ring','Pinky'):
            bn=Sd+'Hand'+fg+'3'
            if bn in b: h.rigid(bn,[prim('sph',b[bn].tail_local-(b[bn].tail_local-b[bn].head_local)*.25,(.025,.025,.021),pm,bevel=0,seg=14)],'pad'+Sd+fg)
    h.O=V(O.tolist()); h.k=k_; h.sk_mouth=V(lay((0,-.17,.114)).tolist()); h.parts['drum1']; P_=lambda x:V(lay(x).tolist()); h.P_=P_
    # a shirt collar, so the wide neck leaves the suit cleanly
    n=64; P=[];F_=[]; prof=((-.115,.004),(-.060,.010),(-.022,.014),(-.018,.018),(-.040,.026),(-.082,.034))
    for z,e in prof:
        for j in range(n+1):
            u=.16+(2*pi-.32)*j/n; r=.080+.028*(z+.13)/.19+e; dz=.030*math.exp(-min(u,2*pi-u)**2*2.2)*(z>-.10); P.append(lay((r*math.sin(u),.015-r*math.cos(u)*1.04,z-dz)).tolist())
    F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new('collar'); me.from_pydata(P,[],F_); me.shade_smooth(); me.materials.append(cloth({'boss':(.03,.03,.035),'deal':(.75,.72,.66),'big':(.75,.72,.66),'small':(.70,.70,.72)}[kind],normal=0) if 0 else mat('Collar_'+kind,{'boss':(.03,.03,.035)}.get(kind,(.72,.70,.65)),.8)); o_=link(bpy.data.objects.new('collar',me)); t=o_.modifiers.new('t','SOLIDIFY'); t.thickness=.003; h.rigid('Spine2',[o_],'collar')
    if kind in('big',):      # dark glasses, balanced on the bulges
        blk=mat('Shades',(.004,.004,.005),.06,Coat_Weight=1.); L=[]
        for s in(-1,1):
            L.append(prim('cyl',P_((s*(EC[0]+.020),EC[1]-ER-.006,EC[2]-.002)),(.082*k_,.066*k_,.006),blk,(pi/2,0,s*.42),.002,32)); L.append(prim('box',P_((s*(EC[0]+.056),EC[1]+.018,EC[2]-.030)),(.005,.13*k_,.008),blk,(-.42,0,s*.05),.001))
        L.append(prim('cyl',P_((0,EC[1]-ER-.012,EC[2]+.006)),(.007,.007,.115*k_),blk,(0,pi/2,0),.001)); h.rigid('Head',L,'shades')
    if kind=='boss':         # a gold tooth and a cigar's worth of attitude: gold chain
        gold=mat('Gold',(.9,.58,.16),.2,1.); h.rigid('Head',[prim('box',P_((.030,-.186,.117)),(.014,.008,.016),gold,bevel=.003)],'tooth')
    h.TALL=1.; return h
