"""The clown and the manhole man. Both start from the same CC0 human data as the first film."""
import bpy, bmesh, math, os, random, json
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
import character as C
from character import Human, to_blender, read_target, img
from setpieces import mat, link, box
HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'; os.makedirs(GEN,exist_ok=True)
EXPR={
 'blink':{'eye-left-closure':1,'eye-right-closure':1},
 'smile':{'mouth-corner-puller':.9,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-part-later':.2},
 'shock':{'eyebrows-left-up':1,'eyebrows-right-up':1,'eyebrows-left-inner-up':.7,'eyebrows-right-inner-up':.7,'eye-left-opened-up':1,'eye-right-opened-up':1},
 'sad':{'eyebrows-left-inner-up':1.2,'eyebrows-right-inner-up':1.2,'mouth-depression':.8,'eye-left-slit':.3,'eye-right-slit':.3},
 'frown':{'eyebrows-left-down':.9,'eyebrows-right-down':.9,'eye-left-slit':.4,'eye-right-slit':.4},
 'smirk':{'mouth-corner-puller':.5,'eyebrows-right-extern-up':.8,'eyebrows-right-up':.5,'eyebrows-left-down':.4},
 'aa':{'mouth-open':.95},
 'ee':{'mouth-open':.28,'mouth-retraction':.7},
 'oo':{'mouth-open':.38,'mouth-protusion':.8,'mouth-pursing':.55},
 'mm':{'mouth-compression':.6},
 'ff':{'mouth-open':.12,'mouth-upward-retraction':.35},
}
SIDES=lambda n,w:{f'cheek/{s}-cheek-{n}':w for s in 'lr'}
CLOWN=dict(shape={'macrodetails/caucasian-male-young':.45,'macrodetails/caucasian-male-old':.55,'macrodetails/universal-male-young-averagemuscle-averageweight':.3,'macrodetails/universal-male-old-averagemuscle-averageweight':.3,'macrodetails/universal-male-old-averagemuscle-maxweight':.4,
  'head/head-round':.6,'head/head-fat-incr':.35,**SIDES('volume-incr',.7),'mouth/mouth-scale-horiz-incr':.6,'stomach/stomach-pregnant-incr':.35,'chin/chin-prominent-decr':.3},
 expression_set='caucasian',expressions=EXPR,skin='skin_middleage_caucasian_male.jpg',eye_colour='eyes_lightblue.png',outfit='outfit_male_casualsuit02',eyes='eyes_high-poly',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01')
SNAKE=dict(shape={'macrodetails/caucasian-male-young':.35,'macrodetails/caucasian-male-old':.65,'macrodetails/universal-male-young-averagemuscle-averageweight':.45,'macrodetails/universal-male-old-averagemuscle-averageweight':.55,
  'head/head-rectangular':.4,'nose/nose-scale-vert-incr':.5,'nose/nose-hump-incr':.7,'nose/nose-scale-depth-incr':.6,'chin/chin-jaw-drop-incr':.4,**SIDES('volume-decr',.6),**SIDES('bones-incr',.5),'mouth/mouth-scale-horiz-incr':.35,'ears/l-ear-wing-incr':.7,'ears/r-ear-wing-incr':.7},
 expression_set='caucasian',expressions=EXPR,skin='skin_old_caucasian_male.jpg',eye_colour='eyes_brown.png',outfit='outfit_male_casualsuit03',eyes='eyes_high-poly',eyebrows='eyebrows_eyebrow011',eyelashes='eyelashes_eyelashes01',teeth='teeth_teeth_base',tongue='tongue_tongue01',hair='hair_short02')

class Actor(Human):
    """Human whose teeth and tongue follow the jaw, with a rest-position attribute for procedural cloth"""
    def __init__(s,cfg): super().__init__(cfg,HERE+'/human',HERE+'/mpfb'); s._mouth()
    def _mouth(s):
        if s.cfg.get('tongue'): s._proxy('tongue',s.cfg['tongue'])
    def _proxy(s,kind,name):
        if kind not in('teeth','tongue'): return super()._proxy(kind,name)
        meta,a=C.read_pack(os.path.join(s.data,'proxies',name+'.pack')); V=s._fit(meta,a,s.P); W=np.zeros((len(V),len(s.bones)),np.float32); W[:,s.bones.index('Head')]=1
        faces,uvi,c=[],[],0
        for k in a['faceSizes'].tolist(): faces.append(a['faceVerts'][c:c+k].tolist()); uvi.append(a['faceUVs'][c:c+k].tolist()); c+=int(k)
        # the lower teeth ride on the jaw: they take the movement of the chin, not of the lips
        chin=s.chin(); shapes={}; low=np.ones(len(V),bool)
        if kind=='teeth':   # upper and lower rows are separate islands; tell them apart by where each one sits
            par=list(range(len(V)))
            def find(a):
                while par[a]!=a: par[a]=par[par[a]]; a=par[a]
                return a
            for f in faces:
                for q in f[1:]: par[find(q)]=find(f[0])
            rt=np.array([find(i) for i in range(len(V))]); mz={r:V[rt==r][:,1].mean() for r in set(rt.tolist())}; print('teeth islands',len(mz)); cen=(max(mz.values())+min(mz.values()))/2; low=np.array([mz[r]<cen for r in rt.tolist()])
        for k,d in s.expr.items(): 
            m=np.zeros_like(V); m[low]=d[chin]*np.array([0,.92,.6]); shapes[k]=V+m
        ob=s._mesh(kind,V,faces,uvi,a['uvs'].reshape(-1,2),W,shapes,1); ob.data.materials.append(s.surface(kind,name,meta)); return a
    def chin(s):
        d=s.expr['aa']; return int(np.argmin(d[:13380,1]))
    def weld(s,name,me_or_ob,bone):
        """fix an object, modelled in rest space, to one bone"""
        ob=me_or_ob if isinstance(me_or_ob,bpy.types.Object) else link(bpy.data.objects.new(name,me_or_ob)); ob.parent=s.rig; g=ob.vertex_groups.new(name=bone); g.add(range(len(ob.data.vertices)),1,'REPLACE'); m=ob.modifiers.new('Rig','ARMATURE'); m.object=s.rig; s.parts[name]=ob; return ob
def rest_attr(ob):
    me=ob.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v); return v.reshape(-1,3)

# ---------- greasepaint
def uv_positions(h,size):
    """world position of every texel of the face, by rasterising the head's triangles in UV space"""
    b=h.base; F=b['faceVerts'].reshape(-1,4); U=b['faceUVs'].reshape(-1,4); uv=b['uvs'].reshape(-1,2); P=to_blender(h.P); zc=P[h.chin(),2]-.12
    k=(F<13380).all(1)&(P[F][:,:,2].min(1)>zc); F,U=F[k],U[k]; pos=np.full((size,size,3),np.nan,np.float32)
    for f,u in zip(F,U):
        for t in((0,1,2),(0,2,3)):
            a=uv[u[list(t)]]*[size,-size]+[0,size]; p=P[f[list(t)]]; lo=np.floor(a.min(0)).astype(int)-1; hi=np.ceil(a.max(0)).astype(int)+2; lo=np.clip(lo,0,size); hi=np.clip(hi,0,size)
            if (hi<=lo).any(): continue
            X,Y=np.meshgrid(np.arange(lo[0],hi[0])+.5,np.arange(lo[1],hi[1])+.5); d=(a[1,1]-a[2,1])*(a[0,0]-a[2,0])+(a[2,0]-a[1,0])*(a[0,1]-a[2,1])
            if abs(d)<1e-9: continue
            w0=((a[1,1]-a[2,1])*(X-a[2,0])+(a[2,0]-a[1,0])*(Y-a[2,1]))/d; w1=((a[2,1]-a[0,1])*(X-a[2,0])+(a[0,0]-a[2,0])*(Y-a[2,1]))/d; w2=1-w0-w1; e=-.25
            m=(w0>=e)&(w1>=e)&(w2>=e); q=w0[...,None]*p[0]+w1[...,None]*p[1]+w2[...,None]*p[2]; s=pos[lo[1]:hi[1],lo[0]:hi[0]]; s[m]=q[m]
    return pos
def landmarks(h):
    P=to_blender(h.P); d=lambda n:np.linalg.norm(read_target(os.path.join(h.mp,'targets/expression/units/caucasian',n+'.target.gz'),h.n)[:13380],axis=1)
    c=d('mouth-corner-puller'); L=P[:13380,0]>0.01; mc=P[int(np.argmax(np.where(L,c,0)))]
    ey=np.empty(len(h.parts['eyes'].data.vertices)*3); h.parts['eyes'].data.vertices.foreach_get('co',ey); ey=ey.reshape(-1,3); e=ey[ey[:,0]>0]; e=(e.max(0)+e.min(0))/2
    mid=P[:13380][np.abs(P[:13380,0])<.004]; f=mid[(mid[:,2]>mc[2]+.01)&(mid[:,2]<e[2])]; nose=f[np.argmin(f[:,1])]
    return dict(corner=mc,eye=e,nose=nose,chin=P[h.chin()],top=P[:13380,2].max())
def greasepaint(h):
    path=GEN+'clown_skin.png'; K=landmarks(h)
    if not os.path.exists(path):
        from PIL import Image
        S=2048; sk=np.asarray(Image.open(os.path.join(h.tex,h.cfg['skin'])).convert('RGB').resize((S,S),Image.LANCZOS),np.float32)/255; pos=uv_positions(h,S); x,y,z=pos[...,0],pos[...,1],pos[...,2]; ok=np.isfinite(x)
        st=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1)); rng=np.random.default_rng(3); from scipy.ndimage import gaussian_filter as G
        n=G(rng.standard_normal((S,S)),6); n/=n.std(); fine=G(rng.standard_normal((S,S)),1.2); fine/=fine.std(); wob=.0016*n
        e,mc,no,ch=K['eye'],K['corner'],K['nose'],K['chin']; cz=(e[2]+mc[2])/2+.012; ax=np.abs(x); out=sk.copy(); lum=sk.mean(-1,keepdims=True); lum=lum/np.nanmedian(lum[ok])
        def lay(m,col,op=.94,tex=.55):
            m=np.nan_to_num(m*ok)[...,None]*op; out[:]=out*(1-m)+np.clip(np.array(col)*(1-tex+tex*np.clip(lum,.3,1.25)),0,1)*m
        front=st(.035,-.015,y-(e[1]+.045))   # fades out before the ears
        face=st(1.03,.96,np.sqrt((ax/.076)**2+((z-cz)/.112)**2)+wob*8)*front
        lay(face*(.90+.10*np.tanh(fine+1)),(.93,.92,.89))
        for s,off,hh in((1,.026,.034),(-1,-.028,.026)):   # tall diamonds over and under each eye
            r=ax/1.0-e[0]; zz=z-e[2]; lim=np.where(zz>0,hh,.030); q=np.abs(r)/.0135+np.abs(zz)/lim
            if s>0: lay(st(1.08,.94,q+wob*20)*front,(.05,.20,.52))
        br=np.abs(z-(e[2]+.049+.006*np.cos((ax-e[0])/.02*1.5)))/.0042+np.maximum(0,np.abs(ax-e[0])-.012)/.006; lay(st(1.15,.85,br+wob*30)*front,(.03,.03,.04),.95,.2)
        lay(st(1.05,.75,np.sqrt(((ax-.047)/.017)**2+((z-(no[2]-.004))/.017)**2))*front,(.86,.16,.14),.75)
        w=mc[0]; m0=mc[2]; t=np.clip(ax/(w*1.95),0,1); up=m0+.013+.030*t**2.2; dn=m0-.024+.052*t**2.0   # painted grin, well past the real corners
        g=np.minimum(st(-.0015,.0015,up-z+wob),st(-.0015,.0015,z-dn+wob))*st(1.0,.97,ax/(w*1.95))*front; lay(g,(.72,.03,.035),.95)
        edge=np.exp(-((np.minimum(np.abs(up-z),np.abs(z-dn)))/.0014)**2)*st(1.02,.98,ax/(w*1.95))*front*(z<up+.004)*(z>dn-.004); lay(edge,(.03,.02,.03),.8,.2)
        du=np.exp(-((ax/(w*1.5))**2+((z-m0+.004)/.030)**2))*front; sp=(fine+.8*n>.55).astype(np.float32); lay(np.clip(du*(.38+.62*G(sp,.7))*1.05,0,1),(.93,.36,.02),.9,.3)   # cheese dust
        Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(path)
    m=h.parts['body'].data.materials[0]; t=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'][0]; t.image=img(path); return K

def curls(center,rad,n,keep,seed,col,name,T=22,size=1.):
    """a wig: hundreds of little corkscrew curls on a shell"""
    r=random.Random(seed); V=[];F=[]; SD=5
    for i in range(n):
        z=1-2*(i+.5)/n; a=i*2.39996; d=Vector((math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z))
        if not keep(d): continue
        sh=r.uniform(.62,1.0); p=Vector((d.x*rad[0],d.y*rad[1],d.z*rad[2]))*sh+center; ax=(d+Vector((r.gauss(0,.55),r.gauss(0,.55),r.gauss(-.25,.45)))).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); L=r.uniform(.035,.055); R=r.uniform(.009,.014)*size; ph=r.uniform(0,6.28); tw=r.uniform(2.2,3.1); th=r.uniform(.0030,.0042)*size; b=len(V)
        pts=[p+ax*(L*(k/(T-1)-.5))+(u*math.cos(ph+tw*6.283*k/(T-1))+v*math.sin(ph+tw*6.283*k/(T-1)))*R*(.7+.5*math.sin(3.14*k/(T-1))) for k in range(T)]
        for k,q in enumerate(pts):
            tg=(pts[min(k+1,T-1)]-pts[max(k-1,0)]).normalized(); e=tg.orthogonal().normalized() if k==0 else (e-tg*e.dot(tg)).normalized(); f=tg.cross(e); w=th*(.35+.65*math.sin(3.14*(k+.6)/(T+.2)))
            V+=[tuple(q+(e*math.cos(6.283*j/SD)+f*math.sin(6.283*j/SD))*w) for j in range(SD)]
        F+=[(b+k*SD+j,b+k*SD+(j+1)%SD,b+(k+1)*SD+(j+1)%SD,b+(k+1)*SD+j) for k in range(T-1) for j in range(SD)]
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.shade_smooth(); m=mat(name,col,.42,Sheen_Weight=.4); me.materials.append(m); return me
def sphere(at,r,m,name,seg=24,scale=(1,1,1),noise=0,seed=0):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); rr=random.Random(seed); 
    from mathutils import noise as N
    for v in bm.verts:
        k=1+(noise*N.noise(v.co*7+Vector((seed,0,0)))+noise*.8*N.noise(v.co*17) if noise else 0); v.co=Vector([v.co[i]*scale[i]*r*k for i in range(3)])+Vector(at)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); return me
def suit_material():
    """two-tone polka-dot clown suit, coloured by position on the body so the dots stay put"""
    m=mat('ClownSuit',(1,1,1),.75,Sheen_Weight=.08); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; sx=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],sx.inputs[0])
    def rgb(c): n=N.new('ShaderNodeRGB'); n.outputs[0].default_value=(*c,1); return n.outputs[0]
    def mix(f,A,B): n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L.new(f,n.inputs[0]); L.new(A,n.inputs[6]); L.new(B,n.inputs[7]); return n.outputs[2]
    gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; L.new(sx.outputs[0],gt.inputs[0]); gt.inputs[1].default_value=0
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=9.5; v.inputs['Randomness'].default_value=.45; L.new(a.outputs['Vector'],v.inputs['Vector']); dot=N.new('ShaderNodeMath'); dot.operation='LESS_THAN'; dot.inputs[1].default_value=.30; L.new(v.outputs['Distance'],dot.inputs[0])
    base=mix(gt.outputs[0],rgb((.80,.47,.02)),rgb((.50,.018,.03))); dots=mix(gt.outputs[0],rgb((.55,.05,.06)),rgb((.85,.66,.16))); L.new(mix(dot.outputs[0],base,dots),p.inputs['Base Color'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; n.inputs['Detail'].default_value=3; L.new(a.outputs['Vector'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.02; L.new(n.outputs[0],b.inputs['Height'])
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=420; L.new(a.outputs['Vector'],w.inputs[0]); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.25; b2.inputs['Distance'].default_value=.001; L.new(w.outputs[0],b2.inputs['Height']); L.new(b.outputs[0],b2.inputs['Normal']); L.new(b2.outputs[0],p.inputs['Normal']); return m
def ruff(center,r0,r1,m,name,waves=17,layers=3):
    V=[];F=[];n=waves*12
    for l in range(layers):
        b=len(V)
        for i in range(n):
            a=6.2832*i/n
            for k in range(6):
                u=k/5; r=r0+(r1-r0)*u*(1-.10*l); w=math.sin(a*waves+l*2.1)*.017*u**.8; V.append((center[0]+r*math.cos(a),center[1]+r*.92*math.sin(a),center[2]+w+.016*(1-l)-.045*u**2))
        F+=[(b+i*6+k,b+((i+1)%n)*6+k,b+((i+1)%n)*6+k+1,b+i*6+k+1) for i in range(n) for k in range(5)]
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.materials.append(m); me.shade_smooth(); return me
def shoe(h,side,m,sole):
    """an enormous round-toed clown shoe"""
    P=h.rig.data.bones; a=P[side+'Foot'].head_local; sx=1 if side=='Left' else -1; g=h.ground; bm=bmesh.new(); R=28; K=26; rows=[]
    for k in range(K):
        u=k/(K-1); y=a.y+.075-.47*u; w=.052+.050*math.sin(min(1,u*1.05)*1.75)**2+.022*math.exp(-((u-.78)/.16)**2); hh=.10*math.exp(-(u/.33)**2)+.050+.050*math.exp(-((u-.80)/.17)**2); e=math.sqrt(max(0,1-max(0,(u-.86)/.14)**2))*math.sqrt(max(0,1-max(0,(.06-u)/.06)**2)); w*=max(e,.03); hh*=max(e,.03)
        rows.append([bm.verts.new((a.x+sx*.02*u+w*math.cos(6.2832*j/R),y,g+.022+max(0,hh*(.5+.5*math.sin(6.2832*j/R))) if 1 else 0)) for j in range(R)])
    for k in range(K-1):
        for j in range(R): bm.faces.new((rows[k][j],rows[k][(j+1)%R],rows[k+1][(j+1)%R],rows[k+1][j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); me=bpy.data.meshes.new('shoe'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); h.weld('shoe'+side,me,side+'Foot')
    bm=bmesh.new(); top=[];bot=[]
    for j in range(40):
        t=6.2832*j/40; u=.5-.5*math.cos(t); yy=a.y+.085-.49*u; w=(.056+.050*math.sin(min(1,u*1.05)*1.75)**2+.024*math.exp(-((u-.78)/.16)**2))*(abs(math.sin(t))**.55)*(1 if math.sin(t)>0 else -1); top.append(bm.verts.new((a.x+sx*.02*u+w,yy,g+.030))); bot.append(bm.verts.new((a.x+sx*.02*u+w,yy,g+.001)))
    bm.faces.new(top); bm.faces.new(bot[::-1])
    for j in range(40): bm.faces.new((top[j],top[(j+1)%40],bot[(j+1)%40],bot[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('sole'); bm.to_mesh(me); bm.free(); me.materials.append(sole); h.weld('sole'+side,me,side+'Foot')

def clown(light=False):
    h=Actor(CLOWN); K=greasepaint(h); h.K=K
    o=h.parts['outfit']; v=rest_attr(o); me=o.data; n=np.empty(len(v)*3,np.float32); me.vertices.foreach_get('normal',n); n=n.reshape(-1,3)
    from mathutils import noise as N
    puff=np.array([.016+.014*N.noise(Vector(p)*6) for p in v.tolist()]); hz=v[:,2]; top=hz.max(); puff*=np.clip((top-hz)/.10,0,1); puff+=.018*np.clip(1-np.abs(hz-(h.ground+.45))/.40,0,1); arm=np.abs(v[:,0])>.24; puff[arm]+=.012
    me.vertices.foreach_set('co',(v+n*puff[:,None]).astype(np.float32).ravel()); me.materials.clear(); me.materials.append(suit_material())
    no=K['nose']; h.weld('nose',sphere((0,no[1]-.012,no[2]+.004),.0225,mat('Nose',(.75,.015,.02),.28,Coat_Weight=.6,Subsurface_Weight=.2),'nose'),'Head')
    P=to_blender(h.P)[:13380]; hd=P[P[:,2]>K['chin'][2]+.02]; c=Vector((0,(hd[:,1].max()+hd[:,1].min())/2+.012,K['eye'][2]+.045)); hl=K['eye'][2]+.062
    def keep(d): # leave the face free
        p=Vector((d.x*.15,d.y*.16,d.z*.15))+c
        return p.z>K['chin'][2]+.030 and not(d.y<-.18 and p.z<hl+.02+.0*abs(d.x) and abs(d.x)<.80) and not(d.y<-.55 and p.z<hl+.02)
    h.weld('wig',curls(c,(.170,.170,.165),700 if light else 1500,keep,5,(.02,.36,.42),'wig'),'Head')
    nk=h.rig.data.bones['Neck'].head_local; h.weld('ruff',ruff((0,nk.y-.012,nk.z+.000),.066,.170,mat('Ruff',(.88,.87,.83),.8,Sheen_Weight=.3),'ruff'),'Spine2')
    pm=mat('Pom',(.03,.30,.36),.85,Sheen_Weight=.8); vv=v+n*puff[:,None]
    for k,z in enumerate((nk.z-.12,nk.z-.25,nk.z-.38)):
        s=vv[(np.abs(vv[:,0])<.05)&(np.abs(vv[:,2]-z)<.04)]; y=s[:,1].min(); h.weld(f'pom{k}',sphere((0,y-.012,z),.030,pm,'pom',noise=.55,seed=k),('Spine2','Spine1','Spine')[k])
    sm=mat('ShoeRed',(.60,.02,.02),.22,Coat_Weight=.7); so=mat('Sole',(.85,.82,.74),.6)
    for s in('Left','Right'): shoe(h,s,sm,so)
    # cheese dust on the fingers
    b=h.parts['body']; bm_=b.data; co=np.empty(len(bm_.vertices)*3); bm_.vertices.foreach_get('co',co); co=co.reshape(-1,3); at=bm_.attributes.new('dust','FLOAT','POINT'); W=np.zeros(len(co))
    for s in('Left','Right'):
        for f in('Index','Middle','Thumb','Ring'):
            tp=np.array(h.rig.data.bones[f'{s}Hand{f}3'].tail_local); W=np.maximum(W,np.clip(1.5-np.linalg.norm(co-tp,axis=1)/.030,0,1))
    at.data.foreach_set('value',W.astype(np.float32)); m=b.data.materials[0]; t=m.node_tree; NN,L=t.nodes,t.links; p=NN['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; a=NN.new('ShaderNodeAttribute'); a.attribute_name='dust'; mx=NN.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(.85,.24,.01,1); L.new(a.outputs['Fac'],mx.inputs[0]); L.new(src,mx.inputs[6]); L.new(mx.outputs[2],p.inputs['Base Color'])
    return h

# ---------- the manhole man
J=44; DS=.03; RINGS=230
def strands(roots,name,col,w=.0007):
    V=[];F=[];T=7
    for p,dr,L,cv in roots:
        b=len(V); p,dr,cv=Vector(p),Vector(dr).normalized(),Vector(cv); e=dr.orthogonal().normalized(); f=dr.cross(e)
        for k in range(T):
            u=k/(T-1); q=p+dr*L*u+cv*L*u*u; V+=[tuple(q+(e*math.cos(2.0944*j)+f*math.sin(2.0944*j))*w*(1.05-u)) for j in range(3)]
        F+=[(b+k*3+j,b+k*3+(j+1)%3,b+k*3+3+(j+1)%3,b+k*3+3+j) for k in range(T-1) for j in range(3)]
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.shade_smooth(); me.materials.append(mat(name,col,.85,Specular_IOR_Level=.12)); return me
class Snake(Actor):
    def __init__(s): super().__init__(SNAKE); s._stretch(); s._lid(); s._tache()
    def _stretch(s):
        o=s.parts['outfit']; b=s.rig.data.bones; me=o.data; s.zc=zc=b['Spine1'].head_local.z+.035; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)
        bvh=BVHTree.FromPolygons(v.tolist(),[p.vertices[:] for p in me.polygons]); uvl=me.uv_layers[0].data; tris={}
        lo,hi=zc-.115,zc-.002; s.lo,s.hi=lo,hi; sec=v[np.abs(v[:,2]-zc)<.03]; sec=sec[np.abs(sec[:,0])<.24]; s.c0=c0=Vector((0,(sec[:,1].max()+sec[:,1].min())/2,zc))
        def hit(ang,z):
            d=Vector((math.sin(ang),-math.cos(ang),0)); p,n,i,_=bvh.ray_cast(Vector((0,c0.y,z)),d); 
            if p is None: return None
            pl=me.polygons[i]; best=None; vs=pl.vertices; ls=list(pl.loop_indices)   # barycentric UV inside the quad
            from mathutils.geometry import barycentric_transform as BT
            q=[Vector(v[k]) for k in vs]; w=[Vector((*uvl[l].uv,0)) for l in ls]
            from mathutils.geometry import intersect_point_tri
            t=(0,1,2) if len(q)==3 or intersect_point_tri(p,q[0],q[1],q[2]) else (0,2,3); return p,BT(p,*[q[k] for k in t],*[w[k] for k in t])
        def pong(a): # arc length from the cut -> height on the real shirt, bouncing between lo and hi
            h=hi-lo; a=a%(2*h); return hi-a if a<h else lo+a-h
        s.prof=np.zeros((RINGS,J,2)); cache={}
        for i in range(RINGS):
            z=pong(i*DS)
            for j in range(J):
                p,_=hit(2*math.pi*j/J,z); s.prof[i,j]=(p.x,p.y-c0.y)
        for i in range(RINGS):   # settle into an even body thickness further down, slightly slimmer
            k=min(1,i*DS/.5); s.prof[i]=s.prof[i]*(1-.55*k)+s.prof[0]*.55*k; s.prof[i]*=1-.10*k
        F=[(i*J+j,(i+1)*J+j,(i+1)*J+(j+1)%J,i*J+(j+1)%J) for i in range(RINGS-1) for j in range(J)]; tm=bpy.data.meshes.new('longbody'); tm.from_pydata(np.zeros((RINGS*J,3)).tolist(),[],F); ul=tm.uv_layers.new(name='UV'); U=[]
        for i in range(RINGS-1):
            za,zb=pong(i*DS+.002),pong((i+1)*DS-.002)
            for j in range(J):
                a0=2*math.pi*(j+.03)/J; a1=2*math.pi*(j+.97)/J
                for a,z in((a0,za),(a0,zb),(a1,zb),(a1,za)):
                    key=(round(a,4),round(z,4)); 
                    if key not in cache: cache[key]=hit(a,z)[1]
                    U+=cache[key][:2]
        ul.data.foreach_set('uv',U); tm.shade_smooth(); tm.materials.append(me.materials[0]); s.tube=link(bpy.data.objects.new('longbody',tm)); sm=s.tube.modifiers.new('s','SUBSURF'); sm.levels=0; sm.render_levels=1
        # cut the real shirt off at the same height; drop the legs
        vg={g.index:g.name for g in o.vertex_groups}; arm=np.array([sum(g.weight for g in q.groups if 'Arm' in vg[g.group] or 'Hand' in vg[g.group])>.5 for q in me.vertices]); bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); keep={bm.verts[i] for i in np.nonzero(arm)[0]}
        fs=[f for f in bm.faces if not any(q in keep for q in f.verts)]; es={e for f in fs for e in f.edges}; vs={q for f in fs for q in f.verts}; r=bmesh.ops.bisect_plane(bm,geom=list(vs)+list(es)+fs,plane_co=(0,0,zc),plane_no=(0,0,1),clear_inner=True); bm.to_mesh(me); bm.free()
        bo=s.parts['body']; vg={g.index:g.name for g in bo.vertex_groups}; leg=[any(vg[g.group] in('Hips','LeftUpLeg','RightUpLeg','LeftLeg','RightLeg','LeftFoot','RightFoot','LeftToeBase','RightToeBase','Spine') and g.weight>.4 for g in q.groups) for q in bo.data.vertices]; bm=bmesh.new(); bm.from_mesh(bo.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i,l in enumerate(leg) if l],context='VERTS'); bm.to_mesh(bo.data); bm.free()
    def _lid(s):
        import setpieces as S
        e,new=S.imported(S.DL+'water_manhole_cover/water_manhole_cover.gltf',(0,0,0)); ms=[o for o in new if o.type=='MESH']; bpy.context.view_layer.update(); s.lidmesh=ms; pts=np.array([o.matrix_world@Vector(c) for o in ms for c in o.bound_box]); s.lidbox=(pts.min(0),pts.max(0))
        for q in ms:
            q.data=q.data.copy(); q.data.transform(q.matrix_world)
        lid,fr=[q for q in ms if 'frame' not in q.name][0],[q for q in ms if 'frame' in q.name][0]
        for q in(lid,fr): q.parent=None; q.matrix_world=Matrix()
        top=to_blender(s.P)[:13380,2].max(); hd=s.rig.data.bones['Head'].head_local; lz=min(v.co.z for v in lid.data.vertices); s.lid_h=top-.012-lz; lid.data.transform(Matrix.Translation((0,hd.y-.02,s.lid_h))); s.weld('lid',lid,'Head'); s.frame=fr; s.lid_top=max(v.co.z for v in lid.data.vertices); print('REST',s.zc-s.lid_top,'frame top',max(v.co.z for v in fr.data.vertices))

    def _tache(s):
        K=landmarks(s); P=to_blender(s.P)[:13380]; m=K['corner']; r=random.Random(2); ro=[]; bvh=BVHTree.FromPolygons(P.tolist(),[list(map(int,f)) for f in s.base['faceVerts'].reshape(-1,4) if (f<13380).all()]); zt=K['nose'][2]-.018
        for i in range(1500):
            x=r.uniform(-1,1)*(m[0]+.004); z=m[2]+.0125+r.random()*(zt-m[2]-.0125)*(1-.55*abs(x)/m[0]); p,_,_,_=bvh.ray_cast(Vector((x,-.6,z)),Vector((0,1,0)))
            if p is None: continue
            sg=1 if x>0 else -1; ro.append((p+Vector((0,.001,0)),(sg*(.25+abs(x)*22)+r.gauss(0,.12),-.55,-.75),r.uniform(.008,.0125),(sg*.12,.30,-.12)))
        me=strands(ro,'tache',(.050,.036,.028)); s.weld('tache',me,'Head'); s._follow('tache',ro,K)
    def _follow(s,name,ro,K):   # the moustache rides with the upper lip
        ob=s.parts[name]; v=np.empty(len(ob.data.vertices)*3,np.float32); ob.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); P=to_blender(s.P)[:13380]; band=np.nonzero((P[:,1]<K['corner'][1]+.03)&(np.abs(P[:,2]-K['corner'][2]-.012)<.012)&(np.abs(P[:,0])<.04))[0]; roots=v.reshape(-1,21,3)[:,0]; near=band[np.argmin(((roots[:,None]-P[band][None])**2).sum(-1),1)]; ob.shape_key_add(name='Basis')
        for k,d in s.expr.items():
            D=to_blender(d[near]); q=ob.shape_key_add(name=k); q.value=0; q.data.foreach_set('co',(v.reshape(-1,21,3)+D[:,None]).ravel())
    # body pose: a spline from the hole to the chest
    def sweep(s,ctrl,facing,roll0=0):
        """ctrl: world points from deep in the hole up to the cut; facing: horizontal direction of the chest. returns tube vertices and the chest matrix"""
        P=np.array([tuple(c) for c in ctrl],float); T=len(P); pts=[]
        ext=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
        for i in range(T-1):
            p0,p1,p2,p3=ext[i:i+4]; d=[max(np.linalg.norm(b-a)**.5,1e-4) for a,b in((p0,p1),(p1,p2),(p2,p3))]; m1=(p2-p1)+d[1]*((p1-p0)/d[0]-(p2-p0)/(d[0]+d[1])); m2=(p2-p1)+d[1]*((p3-p2)/d[2]-(p3-p1)/(d[1]+d[2]))   # centripetal Catmull-Rom
            u=np.linspace(0,1,40,endpoint=i==T-2)[:,None]; pts.append((2*u**3-3*u**2+1)*p1+(u**3-2*u**2+u)*m1+(-2*u**3+3*u**2)*p2+(u**3-u**2)*m2)
        Q=np.vstack(pts)[::-1]; seg=np.linalg.norm(np.diff(Q,axis=0),axis=1); a=np.r_[0,np.cumsum(seg)]; s.length=a[-1]; g=np.arange(RINGS)*DS; C_=np.stack([np.interp(g,a,Q[:,k]) for k in range(3)],1); over=g>a[-1]; end=(Q[-1]-Q[-2]); end/=np.linalg.norm(end); C_[over]=Q[-1]+(g[over]-a[-1])[:,None]*end
        t=np.gradient(C_,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)   # points down the body
        up=-t[0]; f=np.array(facing,float); f-=up*f.dot(up); f/=np.linalg.norm(f); fr=[f]
        for i in range(1,RINGS): q=fr[-1]-t[i]*fr[-1].dot(t[i]); fr.append(q/np.linalg.norm(q))
        fr=np.array(fr); side=np.cross(fr,-t)   # +x of the body when -y faces forward: x = f x up
        side=-np.cross(-t,fr)*-1.0
        V=C_[:,None,:]+s.prof[:,:,0:1]*side[:,None,:]-s.prof[:,:,1:2]*fr[:,None,:]
        M=Matrix((side[0],-fr[0],up)).transposed().to_4x4(); M.translation=Vector(C_[0])-M.to_3x3()@s.c0; return V,M
def landmarks_z(h): return None
