"""Detective Shrimp: a cooked-pink shrimp's head and tail on a man in a belted trench coat and a fedora. Also his old nickel revolver.
s=shrimp() -> a Folk (rig faces -Y, feet at s.ground, about 1.80 m to the crown of the hat). Shape keys on all head parts: aa ee oo mm ff gape (mouth), blink, frown (lids half down), shock (lids up), smile.
g=revolver() -> mesh: origin in the palm, barrel along -Y, sights up +Z. MUZZLE is the end of the barrel. gun_matrix(actor,t) puts it in the right hand."""
import bpy, math, random, os, pickle, numpy as np
from mathutils import Vector, Matrix, noise
import folk as FO, crowd as CR, people as Q, character as C
from people import link, mat, prim, fabric, cloth
from cyclops import keyed
from eel import smin, ell, cone
V=Vector; pi=math.pi
HG=np.array([0,-.040,.185])      # jaw hinge, head space: origin at the collar, -Y forward, Z up
MOUTHZ=.1745
BLUE=[False]      # True while Melikoi, the raw blue one, is being built
def build():
    from skimage.measure import marching_cubes
    h=.0032; x=np.arange(-.13,.1301,h); y=np.arange(-.34,.17,h); z=np.arange(-.12,.40,h); X,Y,Z=[a.astype(np.float32) for a in np.meshgrid(x,y,z,indexing='ij')]
    d=cone(X,Y,Z,(0,.018,-.14),(0,.020,.12),.066,.074,.95)
    for k in range(4):                                             # the neck is made of overlapping shell rings
        zc=-.02+.036*k; d=np.minimum(d,np.maximum(cone(X,Y,Z,(0,.018,zc-.02),(0,.018,zc+.03),.083-.002*k,.070,.95),np.abs(Z-zc)-.019))
    cap=ell(X,Y,Z,(0,.010,.232),(.088,.118,.098)); cap=smin(cap,cone(X,Y,Z,(0,-.05,.232),(0,-.190,.205),.076,.024,.90),.05)      # carapace, narrowing to the snout
    cap=np.minimum(cap,np.maximum(ell(X,Y,Z,(0,.014,.226),(.094,.124,.106)),-(Y-.055)))                                            # raised rear edge of the shell
    lo=cone(X,Y,Z,(0,-.030,.150),(0,-.158,.160),.050,.020,1.05); d=smin(d,smin(cap,lo,.012),.018)
    # the horn: a thin saw-toothed blade, rising forward
    ridge=.303+.012*np.clip((-Y-.02)/.28,0,1); u=np.clip((-Y-.0)/.310,0,1); hh=.024*(1-u)**.8+.0015; teeth=.006*np.abs(((-Y*42)%1)-.5)*2*(1-u*.6); hz=ridge-.018-.0+.0*Y; horn=np.maximum(np.maximum(np.abs(X)-(.0075*(1-u)+.0016),np.abs(Z-hz)-(hh+np.where(Z>hz,teeth,0))),np.maximum(-Y-.310,Y-.06)); d=smin(d,horn,.010)
    for s in(-1,1):
        d=smin(d,cone(X,Y,Z,(s*.045,-.095,.243),(s*.066,-.128,.258),.018,.017),.012)          # eye stalks
        d=smin(d,ell(X,Y,Z,(s*.050,-.085,.200),(.026,.055,.022)),.016)                         # cheeks
    line=MOUTHZ-.006*np.sin(np.clip((-Y-.05)/.13,0,1)*pi); half=.0022+.0025*np.clip((-Y-.06)/.1,0,1); w=np.maximum(np.abs(Z-line)-half,Y+.070); inn=ell(X,Y,Z,(0,-.110,MOUTHZ),(.034,.052,.013)); d=np.maximum(np.maximum(d,-w),-inn)
    v,f,_,_=marching_cubes(d,0,spacing=(h,)*3); return v+np.array([x[0],y[0],z[0]]),f
def shell():
    nm_='ShrimpShellB' if BLUE[0] else 'ShrimpShell'; m=bpy.data.materials.get(nm_)
    if m: return m
    m=mat(nm_,(.9,.35,.2),.24,Coat_Weight=.6,Coat_Roughness=.10,Subsurface_Weight=.30,Subsurface_Scale=.012); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.2,.45,1.) if BLUE[0] else (1.,.35,.2); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'
    b=N.new('ShaderNodeAttribute'); b.attribute_name='band'; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=24; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(n.outputs[0],s.inputs[0]); s.inputs[1].default_value=.55; L.new(b.outputs['Fac'],s.inputs[2])
    r=N.new('ShaderNodeValToRGB'); L.new(s.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.22; e[0].color=(.92,.52,.36,1); e[1].position=.98; e[1].color=(.55,.040,.012,1); q=e.new(.55); q.color=(.86,.20,.075,1)
    if BLUE[0]: e[0].color=(.30,.62,.86,1); e[2].color=(.006,.022,.16,1); e[1].color=(.022,.17,.62,1)
    i=N.new('ShaderNodeAttribute'); i.attribute_name='inside'; y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(i.outputs['Fac'],y.inputs[0]); L.new(r.outputs[0],y.inputs[6]); y.inputs[7].default_value=(.10,.012,.06,1) if BLUE[0] else (.20,.012,.012,1); L.new(y.outputs[2],p.inputs['Base Color'])
    u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.30; u.inputs['Distance'].default_value=.0012; k=N.new('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=170; L.new(a.outputs['Vector'],k.inputs[0]); L.new(k.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal']); return m
def tubes(paths,radii,sides=8):
    """many tapering tubes in one mesh: paths (n,k,3), radii (n,k) -> verts, faces"""
    A=np.asarray(paths,float); n,k,_=A.shape; R=np.asarray(radii,float); T=np.gradient(A,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; ref=np.where(np.abs(T[...,2:3])<.8,[[[0,0,1.]]],[[[1.,0,0]]]); a=np.cross(T,ref); a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-9; b=np.cross(T,a); th=2*pi*np.arange(sides)/sides
    P=A[:,:,None]+R[:,:,None,None]*(a[:,:,None]*np.cos(th)[None,None,:,None]+b[:,:,None]*np.sin(th)[None,None,:,None]); i=np.arange(n*k*sides).reshape(n,k,sides); j=np.roll(i,-1,2); F=np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4); return P.reshape(-1,3),F
def spline(pts,k=26):
    p=np.array(pts,float); t=np.linspace(0,1,len(p)); from scipy.interpolate import CubicSpline; return CubicSpline(t,p)(np.linspace(0,1,k))
def shrimp(hat=True,wet=0,lady=False,shape=None,dress=None,neck=False,plain=False,drop=0.):
    suit=dict(shape=Q.shape('caucasian',.35,'average','average',.6),skin='skin_middleage_caucasian_male.jpg',expression_set='caucasian',expressions=CR.EX,base={})
    def hide(s): B=C.to_blender(s.P)-[0,0,s.ground]; return (B[:,2]>1.40)&(np.abs(B[:,0])<.14)
    if lady:      # Salandra: the same head on a woman in a red halter dress
        def hide(s): B=C.to_blender(s.P); z=s.rig.data.bones['Neck'].head_local.z; return (B[:,2]>z+.005)&(np.abs(B[:,0])<.13)
        suit.update(shape=FO.fem('caucasian',.12),skin='skin_young_caucasian_female.jpg')
    if neck and not lady:     # cut the body at its own neck, for people who are not 1.4 m tall at the collar
        def hide(s): B=C.to_blender(s.P); z=s.rig.data.bones['Neck'].head_local.z; return (B[:,2]>z+.005)&(np.abs(B[:,0])<.13)
    if shape: suit.update(shape=shape)
    h=FO.Folk(dict(suit,hide=hide,dress=dress if dress else [('outfit_toigo_halter_dress_midi',cloth((.42,.012,.022),rough=.45),None),('shoes_shoes04',None,None)] if lady else [('outfit_toigo_male_double-breasted_suit',cloth((.40,.27,.145),normal=.7),None),('shoes_shoes01',Q.cloth((.035,.016,.008),rough=.25),None)])); B=h.rig.data.bones; nk=B['Neck'].head_local; O=V((0,nk.y+.006,nk.z+.012-drop)); h.eo=O; oo=np.array(O); sk=shell()
    f=os.path.expanduser('/home/claude/w/i-saw-that/t/shrimp.pkl'); os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f): pickle.dump(build(),open(f,'wb'))
    v,F=pickle.load(open(f,'rb')); lay=lambda P:P+oo
    line=MOUTHZ-.006*np.sin(np.clip((-v[:,1]-.05)/.13,0,1)*pi); fwd=np.clip((-v[:,1]-.045)/.03,0,1); jw=np.where(v[:,2]<line,1.,0)*fwd*np.clip((v[:,2]-.09)/.05,0,1)
    def jaw(P,w,deg): a=math.radians(deg)*w; y,z=P[:,1]-HG[1],P[:,2]-HG[2]; o=P.copy(); o[:,1]=HG[1]+y*np.cos(a)-z*np.sin(a); o[:,2]=HG[2]+y*np.sin(a)+z*np.cos(a); return o
    D=dict(aa=24,ee=10,oo=15,mm=-2.,ff=0.,gape=34); shapes=lambda P,w:{k:lay(jaw(P,w,d)) for k,d in D.items()}
    ins=((np.abs(v[:,0])<.045)&(np.abs(v[:,2]-line)<.016)&(v[:,1]<-.055)).astype(float)
    tri=v[F]; k=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nr=np.zeros_like(v); [np.add.at(nr,F[:,i],k) for i in range(3)]; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9; ins*=(nr[:,2]*np.sign(line-v[:,2]))>.35
    band=.30+.28*np.clip((v[:,2]-.20)/.12,0,1)+.30*np.exp(-((v[:,1]-.062)/.012)**2)*(v[:,2]>.13)-.25*np.clip((.16-v[:,2])/.05,0,1); nek=v[:,2]<.125; band=np.where(nek,.18+.42*(((v[:,2]+.055)/.036)%1)**3,band); band=np.where((np.abs(v[:,0])<.012)&(v[:,2]>.30),.75,band)
    o=keyed(h,'head',lay(v),F.tolist(),shapes(v,jw),sk)
    for nme,x in(('inside',ins),('band',band)): a=o.data.attributes.new(nme,'FLOAT','POINT'); a.data.foreach_set('value',x.astype(np.float32))
    vg=o.vertex_groups; bot=np.clip((.09-v[:,2])/.10,0,1); g2=vg.new(name='Spine2'); g1=vg['Head']
    for q in np.unique(np.round(bot,1)):
        if q>0: idx=np.nonzero(np.round(bot,1)==q)[0].tolist(); g2.add(idx,float(q),'REPLACE'); g1.add(idx,float(1-q),'REPLACE')
    # little legs round the mouth, like a moustache that works for a living
    P=[];R=[];jj=[]; rn=random.Random(3)
    for s in(-1,1):
        for i,(y,z,L,sp) in enumerate(((-.150,.176,.066,.35),(-.140,.170,.080,.75),(-.122,.162,.086,1.15),(-.100,.154,.078,1.5))):
            r0=V((s*(.018+.012*i),y,z)); dx=s*math.sin(sp)*L; a=[r0,r0+V((dx*.55,-.034+.010*i,.004)),r0+V((dx*.95,-.044+.012*i,-L*.45)),r0+V((dx*.75,-.036+.010*i,-L*1.0))]; P.append(spline(a,16)); u=np.linspace(0,1,16); R.append(.0062*(1-u*.72)*(1+.18*np.cos(u*pi*6))); jj.append(i)
    p,f_=tubes(P,R,8); idx=np.repeat(np.arange(len(P)),16*8); al=np.tile(np.repeat(np.linspace(0,1,16),8),len(P)); sd=np.where(idx<4,-1,1)
    def wag(P_,a,b): o=P_.copy(); k=al**1.3; o[:,0]+=sd*k*a*(1-.5*((idx%4)%2)); o[:,2]+=k*b*(1+.5*((idx%4)%2)); o[:,1]-=k*abs(b)*.4; return lay(o)
    keyed(h,'legs',lay(p),f_.tolist(),dict(aa=wag(p,.020,-.012),ee=wag(p,.026,.012),oo=wag(p,-.012,.004),mm=wag(p,-.006,.008),gape=wag(p,.034,.022),ff=wag(p,.0,.016),smile=wag(p,.022,.020)),sk)
    a=h.parts['legs'].data.attributes.new('band','FLOAT','POINT'); a.data.foreach_set('value',(.25+.45*al).astype(np.float32))
    # feelers: two very long, four short
    P=[];R=[];K=44; u=np.linspace(0,1,K)
    for s in(-1,1):
        P.append(spline([(s*.020,-.172,.212),(s*.075,-.250,.235),(s*.190,-.285,.300),(s*.330,-.190,.330),(s*.430,-.010,.250),(s*.480,.140,.120)],K)); R.append(.0040*(1-u*.80))
        P.append(spline([(s*.012,-.188,.216),(s*.030,-.225,.262),(s*.060,-.275,.330),(s*.105,-.300,.395)],K)); R.append(.0028*(1-u*.8)); P.append(spline([(s*.014,-.186,.210),(s*.045,-.235,.236),(s*.095,-.290,.270),(s*.150,-.315,.325)],K)); R.append(.0026*(1-u*.8))
    p,f_=tubes(P,R,7); al=np.tile(np.repeat(u,7),len(P)); sd=np.sign(p[:,0]); up=p.copy(); up[:,2]+=.09*al**1.5; up[:,0]-=sd*.05*al; dn=p.copy(); dn[:,2]-=.13*al**1.4; dn[:,0]+=sd*.02*al; sw=p.copy(); sw[:,2]+=.030*al**2*sd; sw[:,1]+=.03*al**2
    keyed(h,'feelers',lay(p),f_.tolist(),dict(shock=lay(up),frown=lay(dn),sway=lay(sw)),sk); a=h.parts['feelers'].data.attributes.new('band','FLOAT','POINT'); a.data.foreach_set('value',(.45+.35*(np.sin(al*60)>0)).astype(np.float32))
    # black bead eyes, with heavy shell lids that do the acting
    R_=.0265; blk=mat('BeadEyeB' if BLUE[0] else 'BeadEye',(.006,.005,.006),.035,Coat_Weight=1.)
    def ball(r,half):
        n,k=32,18; P=np.array([(math.sin(pi*i/k*(.5 if half else 1))*math.cos(2*pi*j/n),math.sin(pi*i/k*(.5 if half else 1))*math.sin(2*pi*j/n),math.cos(pi*i/k*(.5 if half else 1))) for i in range(k+1) for j in range(n)])*r; return P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]
    ecs=[]
    for s in(-1,1):
        c=np.array([s*.069,-.133,.261]); d=V((s*.45,-.88,.06)).normalized(); ecs.append(c); P,F_=ball(R_,0); keyed(h,f'eye{s}',lay(P+c),F_,{},blk)
        for nm,ang in(('lidU',dict(rest=-24,blink=36,frown=3,shock=-46,smile=-10)),('lidL',dict(rest=-148,blink=-188,frown=-158,shock=-138,smile=-172))):
            P,F_=ball(R_*1.10,1); side=V((0,0,1)).cross(d).normalized(); up=d.cross(side)*1.
            def turned(deg,tilt=0): q=Matrix.Rotation(math.radians(deg),3,side); A=(Matrix.Rotation(math.radians(tilt*s),3,d)@(q@up)); return P@np.array(A.to_track_quat('Z','Y').to_matrix()).T+c
            if lady and nm=='lidU':
                def lash(deg):
                    q=Matrix.Rotation(math.radians(deg),3,side); pole=q@up; ps=[]
                    for j in range(9): f_=math.radians(-62+15.5*j); u_=q@(d*math.cos(f_)+side*math.sin(f_)); b_=u_*R_*1.10; ps.append([tuple(b_+(u_*w*.95-pole*(.45*w-1.05*w*w))*.030*(1+.25*(j*s>0))) for w in np.linspace(0,1,7)])
                    P2,F2=tubes(ps,[[.0017*(1-.75*w) for w in np.linspace(0,1,7)]]*9,6); return lay(P2+c),F2.tolist()
                keyed(h,f'lash{s}',lash(ang['rest'])[0],lash(0)[1],{k:lash(x)[0] for k,x in ang.items() if k!='rest'},blk)
            sh={k:lay(turned(x,(-16 if k=='frown' and nm=='lidU' else 0))) for k,x in ang.items() if k!='rest'}; o=keyed(h,f'{nm}{s}',lay(turned(ang['rest'])),F_,sh,sk); a=o.data.attributes.new('band','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(P),.52,np.float32)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.0022; o.modifiers.move(len(o.modifiers)-1,0)
    h.sk_mouth=O+V((0,-.180,MOUTHZ)); h.eye=O+V((0,-.133,.261)); h.crown=O+V((0,.058,.311)); h.TALL=1.
    # pink hands
    hm=h.parts['body'].data.materials[0]; t=hm.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(bw.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.05; e[0].color=(.42,.07,.03,1); e[1].position=.55; e[1].color=(.92,.42,.27,1)
    if BLUE[0]: e[0].color=(.010,.055,.24,1); e[1].color=(.20,.50,.82,1)
    L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Coat Weight'].default_value=.4; p.inputs['Roughness'].default_value=.32
    if lady: return h
    if plain: tail(h,sk); return h      # no trench coat: a shrimp in his own clothes
    coat(h); tail(h,sk)
    if hat: h.weld('fedora',fedora(h.crown),'Head')
    return h
def trouser(m,z):
    """everything below z on the suit is dark trousers"""
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; s=p.inputs['Base Color'].links[0].from_socket; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='LESS_THAN'; L.new(q.outputs[2],g.inputs[0]); g.inputs[1].default_value=z; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); L.new(s,x.inputs[6]); x.inputs[7].default_value=(.030,.028,.030,1); L.new(x.outputs[2],p.inputs['Base Color'])
def coat(h,g_='outfit_toigo_male_double-breasted_suit',white=None,low=.40):
    """the long skirt of the trench coat, belt, buckle, epaulettes and a turned-up collar"""
    V_,F_,W_=h.garments[g_]; b=h.rig.data.bones; g=h.ground; hz=b['LeftUpLeg'].head_local.z; wz=hz+.115; m=fabric('Trench' if not white else 'LabCoat',white or (.40,.27,.145),.82,420,.35); dk=fabric('TrenchBelt',(.27,.17,.085),.7,420,.35); br=mat('BeltBrass',(.75,.55,.25),.3,1.); trouser(h.parts[g_].data.materials[0],hz-.04)
    arm=[h.bones.index(x) for x in h.bones if 'Arm' in x or 'Hand' in x or 'Shoulder' in x]; T=V_[W_[:,arm].sum(1)<.25]
    def girth(z):
        q=T[np.abs(T[:,2]-z)<.025]; return float(np.percentile(np.abs(q[:,0]),97)),float(q[:,1].min()),float(q[:,1].max())
    ww,wf,wb=girth(wz); hw,hf,hb=girth(hz); n,k=72,22; zb=g+low; P=[];U=[]
    for i in range(k+1):
        u=i/k; z=wz+.012-(wz+.012-zb)*u; s=min(1,u*3.2); s=s*s*(3-2*s); rx=(ww+.012)*(1-s)+(hw+.032)*s+.055*u; f=(wf-.014)*(1-s)+(hf-.045)*s-.075*u; ba=(wb+.014)*(1-s)+(hb+.028)*s+.060*u; cy=(f+ba)/2; ry=(ba-f)/2
        if white: rx+=.006-.034*u; ry+=.006-.045*u
        for j in range(n):       # starts at the front, one side laps over the other
            a=-pi/2+.10+(2*pi+.16)*(j/(n-1)); lap=.010*(j/(n-1)-.5); fold=u*(.011*math.sin(a*9+1)+.007*math.sin(a*5)); r_=1+lap/.15; P.append((rx*r_*math.cos(a)+fold*math.cos(a),cy+ry*r_*math.sin(a)+fold*math.sin(a),z+.012*u*math.sin(a*2)))
    P=np.array(P); F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k) for j in range(n-1)]; W=np.zeros((len(P),len(h.bones)),np.float32); d=np.clip((hz+.02-P[:,2])/.34,0,1)**.8*.74; lf=np.clip(.5+P[:,0]/.14,0,1); I=h.bones.index; W[:,I('LeftUpLeg')]=d*lf; W[:,I('RightUpLeg')]=d*(1-lf); sp=np.clip((P[:,2]-hz)/.12,0,1)*.6; W[:,I('Hips')]=1-d-sp; W[:,I('Spine')]=sp
    h.skinned('skirt',P,F,W,m,.005,1)
    if white: return
    # belt
    P=[];n=56
    for z in(-.026,.026):
        for j in range(n): a=2*pi*j/n; P.append(((ww+.022)*math.cos(a),(wf+wb)/2+((wb-wf)/2+.024)*math.sin(a),wz+.012+z))
    F=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]; W=np.zeros((2*n,len(h.bones)),np.float32); W[:,I('Spine')]=.6; W[:,I('Hips')]=.4; h.skinned('belt',np.array(P),F,W,dk,.006,1)
    y=(wf+wb)/2-((wb-wf)/2+.034); L=[prim('box',V((0,y,wz+.012+q)),(.066,.008,.008),br,bevel=.002) for q in(-.030,.030)]+[prim('box',V((q,y,wz+.012)),(.008,.008,.066),br,bevel=.002) for q in(-.030,0,.030)]+[prim('box',V((.075,y+.006,wz-.012)),(.10,.008,.045),dk,(0,.35,0),.003)]; h.rigid('Spine',L,'buckle')
    for S,s in(('Left',1),('Right',-1)): a=b[S+'Arm'].head_local; q=T[(np.abs(T[:,0]-s*.115)<.02)]; zt=float(q[:,2].max()); o=prim('box',V((s*.118,a.y+.005,zt+.006)),(.105,.040,.007),dk,(0,s*.30,0),.003); h.rigid(S+'Shoulder',[o,prim('sph',V((s*.082,a.y+.005,zt+.020)),(.014,.014,.010),br,bevel=0)],'epaulette'+S)
    # collar: open at the throat, high at the back, folded out at the rim
    O=h.eo; n,k=48,9; P=[]
    for i in range(k):
        u=i/(k-1)
        for j in range(n): a=-pi/2+.42+(2*pi-.84)*j/(n-1); fr=max(0,-math.sin(a)); r=.104-.012*math.sin(u*pi)+.020*u**1.4+.020*fr*u+.022*max(0,math.sin(a))*(1-u)**2; hgt=.105-.030*fr; P.append((r*1.02*math.cos(a),O.y+.012+r*1.02*math.sin(a)-.020*fr,O.z-.055+(hgt+.02)*u-.030*fr-.080*max(0,math.sin(a))*(1-u)))
    F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)]; W=np.zeros((len(P),len(h.bones)),np.float32); W[:,I('Spine2')]=1; h.skinned('collar',np.array(P),F,W,m,.006,1)
def tail(h,sk):
    """a curled, ringed tail with a fan, coming out under the back of the coat"""
    b=h.rig.data.bones; hz=b['LeftUpLeg'].head_local.z; g=h.ground; path=spline([(0,.10,hz-.05),(0,.20,hz-.20),(0,.255,g+.50),(0,.285,g+.33),(0,.34,g+.215),(0,.45,g+.19)],90); u=np.linspace(0,1,90); saw=((u*7)%1); R=(.066-.038*u)*(1+.13*saw); p,f=tubes([path],[R],28); bd=.12+.55*np.repeat(saw,28)**3
    F=f.tolist(); P=p.tolist(); base=path[-1]
    for i,a in enumerate((-1.0,-.5,0,.5,1.0)):      # the fan
        n,k=10,14; c=len(P); L=.155-.018*abs(i-2)
        for r in range(k):
            t=r/(k-1); w=.036*math.sin(pi*min(1,.12+.80*t))**.7
            for j in range(n): q=2*j/(n-1)-1; x,y=q*w,t*L; P.append((math.sin(a)*y+math.cos(a)*x,base[1]-.02+math.cos(a)*y-math.sin(a)*x,base[2]+.012+.05*t*t+.007*(1-q*q)+.004*(i%2))); bd=np.append(bd,.25+.55*t)
        F+=[(c+r*n+j,c+r*n+j+1,c+(r+1)*n+j+1,c+(r+1)*n+j) for r in range(k-1) for j in range(n-1)]
    W=np.zeros((len(P),len(h.bones)),np.float32); W[:,h.bones.index('Hips')]=1; o=h.skinned('tail',np.array(P),F,W,sk,.004,1); a=o.data.attributes.new('band','FLOAT','POINT'); a.data.foreach_set('value',bd.astype(np.float32))
def fedora(at,scale=1.):
    """brim at `at`, facing -Y"""
    felt=fabric('Felt',(.085,.050,.030),.92,600,.4); rib=mat('HatBand',(.018,.012,.010),.5,Sheen_Weight=.3); n,k=72,26; P=[]
    prof=[(.176,.004),(.174,.000),(.150,-.004),(.120,-.002),(.104,.002),(.100,.010),(.099,.035),(.096,.075),(.090,.108),(.080,.122),(.060,.124),(.035,.118),(.010,.113),(.0,.112)]
    for r,z in prof:
        for j in range(n):
            a=2*pi*j/n; c,s=math.cos(a),math.sin(a); x,y,zz=r*c*.90,r*s*1.10,z
            if r>.11: zz+=(r-.11)/.066*(.020*c*c-.020*max(0,-s)+.012*max(0,s))      # brim down in front, up at the sides and back
            if z>.05: q=(z-.05)/.07; pin=math.exp(-((y+.085)/.040)**2); x*=1-.38*q*pin; zz-=.026*q*math.exp(-(x/.022)**2)*(1 if r<.095 else 0); zz+=.010*q*(-s)
            P.append((x*scale,y*scale,zz*scale))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new('fedora'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(felt); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); o=link(bpy.data.objects.new('fedora',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.003; t.offset=0; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
    P=[(.1015*c*.9*scale,.1015*s*1.10*scale,(z+0)*scale) for z in(.006,.034) for c,s in((math.cos(2*pi*j/n),math.sin(2*pi*j/n)) for j in range(n))]; me=bpy.data.meshes.new('hatband'); me.from_pydata(P,[],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]); me.shade_smooth(); me.materials.append(rib); q=link(bpy.data.objects.new('hatband',me)); t=q.modifiers.new('t','SOLIDIFY'); t.thickness=.003; t.offset=1
    import props as K; bpy.context.view_layer.update(); o=K.join([o,q],'fedora'); o.data.transform(Matrix.Translation(at)@Matrix.Rotation(-.15,4,'X')@Matrix.Scale(1.10,4)); return o
# ------------------------------------------------------------------ the revolver
MUZZLE=V((0,-.292,.074))
def revolver(open_=False):
    """open_=True gives (gun without its cylinder, cylinder about its own middle), for loading"""
    ni=mat('Nickel',(.62,.60,.56),.20,1.); dk=mat('GunDark',(.05,.05,.055),.35,1.); wd=mat('GripWood',(.23,.075,.025),.32,Coat_Weight=.5); L=[]
    from base import tube
    y0=-.030
    L.append(tube([(0,.030,-.062),(0,.020,-.040),(0,.006,-.012),(0,-.004,.014),(0,-.006,.036)],[.0205,.0195,.0165,.0155,.0150],wd,16)); L[-1].scale=(.80,1,1)
    L+=[prim('box',V((0,-.018,.050)),(.017,.050,.040),ni,bevel=.005),prim('box',V((0,-.068,.040)),(.014,.070,.012),ni,bevel=.003),prim('box',V((0,-.070,.0935)),(.012,.076,.009),ni,bevel=.003),prim('box',V((0,-.112,.068)),(.017,.018,.056),ni,bevel=.004)]
    i0=len(L); L.append(prim('cyl',V((0,-.073,.068)),(.044,.044,.052),ni,(pi/2,0,0),.003,36))
    for i in range(6): a=pi/3*i+pi/6; L.append(prim('cyl',V((.0205*math.cos(a),-.079,.068+.0205*math.sin(a))),(.0085,.0085,.046),dk,(pi/2,0,0),0,12)); a+=pi/6; L.append(prim('cyl',V((.0115*math.cos(a),-.0995,.068+.0115*math.sin(a))),(.009,.009,.002),dk,(pi/2,0,0),0,12))
    i1=len(L); L+=[prim('cyl',V((0,-.205,.074)),(.0185,.0185,.172),ni,(pi/2,0,0),.0015,24),prim('cyl',V((0,-.2915,.074)),(.0105,.0105,.0012),mat('Bore',(.002,.002,.002),.9),(pi/2,0,0),0,16),prim('cyl',V((0,-.180,.0575)),(.008,.008,.118),ni,(pi/2,0,0),.001,12),prim('box',V((0,-.272,.0875)),(.003,.022,.012),ni,bevel=.001),prim('box',V((0,.004,.078)),(.008,.012,.030),dk,(-.5,0,0),.002),prim('box',V((0,.015,.088)),(.010,.016,.006),dk,(-.2,0,0),.002)]
    L.append(tube([(0,-.022+.0-.030*(1-math.cos(q)),.033-.026*math.sin(q)) for q in np.linspace(0,pi,18)],.0026,ni,8)); L.append(tube([(0,-.040,.034),(0,-.046,.024),(0,-.043,.013)],.0026,dk,8))
    import props as K; bpy.context.view_layer.update()
    if open_:
        C_=L[i0:i1]; L=L[:i0]+L[i1:]; c=K.join(C_,'cylinder'); c.data.transform(Matrix.Translation((0,.073,-.068))); c.data.set_sharp_from_angle(angle=.6); o=K.join(L,'revolver'); o.data.set_sharp_from_angle(angle=.6); return o,c
    o=K.join(L,'revolver'); o.data.set_sharp_from_angle(angle=.6); return o
def gun_matrix(a,t):
    M=a.grip('Right',t).to_3x3(); return Matrix.Translation(a.grip('Right',t).translation)@M.to_4x4()
def aim_hand(sh,target,ext=.56,**k):
    """right hand that points the revolver from about shoulder point sh at a target"""
    from actor import blade_hand
    d=(V(target)-V(sh)).normalized(); O=V(sh)+d*ext-V((0,0,.05)); d=(V(target)-O-V((0,0,.074))).normalized(); up=(V((0,0,1))-d*d.z).normalized(); return blade_hand(O,up,d,grip=62,pole=k.pop('pole',(0,0,-1)),**k)
