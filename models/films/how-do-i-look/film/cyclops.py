"""The Cyclops: one big clouded eye in the middle of the face, real lids that slide over it, a single brow, curls, a Greek tunic. 2.2 m tall."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform as BT
import character as C, oldcast as K, people as PE, folk as FO
from people import mat, link, cloth, fabric, skull
from character import to_blender
from folk import Folk, neighbours, relax, sst, b2mh
HERE=os.path.dirname(os.path.abspath(__file__)); V=Vector
TALL=1.24; R=.0355          # body scale; eyeball radius before scaling
HOLE=.93                    # opening in the skin, in lid radii
OPEN,SHUT,LOW=46,-30,-31    # lid angles in degrees above/below straight ahead
STEP=[70,46,30,12,-6,-20,-31]   # upper lid positions with a shape each
EXPR={k:v for k,v in {**K.EXPR,'gape':{'mouth-open':1.12,'mouth-pursing':.30,'mouth-part-later':.2},'puff':{'mouth-compression':.7,'mouth-pursing':.3},'hope':{'mouth-corner-puller':.75,'mouth-part-later':.25},'glum':{'mouth-depression':1.1,'mouth-corner-puller':-.25}}.items()}
def sculpt(s):
    B=to_blender(s.P).astype(float); n=13380; F=s.base['faceVerts'].reshape(-1,4).astype(int); F=F[(F<n).all(1)]; E=neighbours(F,len(B)); body=np.arange(len(B))<n
    d=np.linalg.norm(C.read_target(f'{s.mp}/targets/expression/units/caucasian/eye-left-closure.target.gz',s.n)[:n],axis=1); k=d>d.max()*.45; e=B[:n][k]; e=(e.max(0)+e.min(0))/2; e[0]=abs(e[0])
    # the two human eyes melt away
    dd=np.sqrt(((np.abs(B[:,0])-e[0])/1.25)**2+(B[:,2]-e[2])**2); m=np.where(body&(B[:,1]<e[1]+.045),sst(.026,.017,dd),0); B=relax(B,E,m,420)
    dd=np.sqrt(((np.abs(B[:,0])-e[0])/1.3)**2+(B[:,2]-e[2])**2); m=np.where(body&(B[:,1]<e[1]+.045),sst(.040,.014,dd),0)*.8; B=relax(B,E,m,60)
    E2=np.sort(E[:len(E)//2],1); uq,ct=np.unique(E2,axis=0,return_counts=True); bd=np.unique(uq[ct==1])   # open edges left where the sockets were
    for sx in(-1,1):
        q=bd[(np.abs(B[bd,0]-sx*e[0])<.024)&(np.abs(B[bd,2]-e[2])<.02)]; print('socket edge',len(q))
        if len(q): B[q]=B[q].mean(0)
    # one big eye, a little above where they were
    zc=e[2]+.015; mid=body&(np.abs(B[:,0])<.006)&(np.abs(B[:,2]-zc)<.006); yf=B[mid,1].min(); c=np.array([0,yf+R*.62,zc]); RL=R*1.07; s.eye0=(c.copy(),e.copy())
    front=body&(B[:,1]<c[1]+.030); dx=B[:,0]; dz=B[:,2]-zc; r=np.hypot(dx,dz); th=np.arctan2(dz,dx)
    RM=RL+.0022; y_s=np.where(r<RM*.995,c[1]-np.sqrt(np.maximum(RM**2-r**2,0)),c[1]+(r-RM)*2.4); kk=.010; h=np.clip(.5+.5*(B[:,1]-y_s)/kk,0,1); y_n=B[:,1]*(1-h)+y_s*h-kk*h*(1-h); B[:,1]=np.where(front&(r<.075),y_n,B[:,1])
    # brow: a heavy shelf over the eye
    q=np.exp(-((dx/.050)**2+((dz-RM*1.06)/.010)**2)); B[:,1]-=np.where(front,.0085*q,0); B[:,2]-=np.where(front,.0035*q,0)
    # a clean round edge to the opening, and the rest tucked in behind the eyeball
    rh=RL*HOLE*np.where(dz>0,.93,.93); near=front&(np.abs(r-rh)<-1); k=np.where(near,rh/np.maximum(r,1e-6),1); B[:,0]=np.where(near,dx*k,B[:,0]); B[:,2]=np.where(near,zc+dz*k,B[:,2]); ye=c[1]-np.sqrt(np.maximum(RL**2-rh**2,0)); B[near,1]=(ye-.0009)[near]
    s.inside=front&(r<rh+.0025)
    # nose: short and broad, starting under the eye
    out=B.copy(); P=b2mh(out)
    # everything grows
    P=P*TALL; hz=(e[2]-.115)*TALL; A=to_blender(P).astype(float); g=1+.07*sst(hz-.05,hz+.05,A[:,2]); g[np.abs(A[:,0])>.24]=1; cc=np.array([0,.0,hz]); A=cc+(A-cc)*g[:,None]; f=lambda v:cc+(np.array(v)*TALL-cc)*1.07; s.ec=V(f(c)); s.er=R*TALL*1.07; s.old=V(f(e)); s.expr={k:v*TALL*1.07 for k,v in s.expr.items()}; return b2mh(A)
class Cyc(Folk):
    def _rig(s):
        s.P=s.sculpt(s).astype(np.float32); s.ground=s.P[:13380,1].min()*C.SCALE; s.sculpt_=s.sculpt; s.sculpt=None; super()._rig()
def eye_mat():
    m=mat('CycEye',(.8,.8,.78),.12,Coat_Weight=1.,Coat_Roughness=.03,Subsurface_Weight=.12,Subsurface_Scale=.004); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='dir'; x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0])   # x: angle from the pupil 0..1 (90 deg), y,z: direction round it
    cv=N.new('ShaderNodeCombineXYZ'); L.new(x.outputs[1],cv.inputs[0]); L.new(x.outputs[2],cv.inputs[1]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.9; L.new(x.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],cv.inputs[2])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=5; L.new(cv.outputs[0],n.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='MULTIPLY_ADD'; L.new(n.outputs[0],w.inputs[0]); w.inputs[1].default_value=.035; L.new(x.outputs[0],w.inputs[2]); off=N.new('ShaderNodeMath'); off.operation='SUBTRACT'; L.new(w.outputs[0],off.inputs[0]); off.inputs[1].default_value=.0175
    r=N.new('ShaderNodeValToRGB'); L.new(off.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.50,.58,.62,1); e[1].position=1; e[1].color=(.70,.62,.55,1)
    for pos,c in((.105,(.42,.50,.55)),(.13,(.26,.40,.47)),(.21,(.36,.55,.62)),(.285,(.30,.47,.55)),(.315,(.10,.17,.21)),(.345,(.55,.56,.55)),(.38,(.78,.76,.71)),(.6,(.76,.70,.64))): k=e.new(pos); k.color=(*c,1)
    st=N.new('ShaderNodeTexNoise'); st.inputs['Scale'].default_value=26; st.inputs['Detail'].default_value=2; c2=N.new('ShaderNodeCombineXYZ'); L.new(x.outputs[1],c2.inputs[0]); L.new(x.outputs[2],c2.inputs[1]); L.new(c2.outputs[0],st.inputs[0]); ir=N.new('ShaderNodeMapRange'); ir.inputs[1].default_value=.35; ir.inputs[2].default_value=.65; ir.inputs[3].default_value=.72; ir.inputs[4].default_value=1.25; L.new(st.outputs[0],ir.inputs[0])
    lt=N.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.31; L.new(off.outputs[0],lt.inputs[0]); mm=N.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; L.new(lt.outputs[0],mm.inputs[0]); L.new(r.outputs[0],mm.inputs[6]); L.new(ir.outputs[0],mm.inputs[7])
    # veins creep in from the rim
    vn=N.new('ShaderNodeTexNoise'); vn.inputs['Scale'].default_value=9; vn.inputs['Detail'].default_value=4; vn.inputs['Distortion'].default_value=1.2; g=N.new('ShaderNodeAttribute'); g.attribute_name='rest'; L.new(g.outputs['Vector'],vn.inputs[0]); vn.inputs['Scale'].default_value=60
    ab=N.new('ShaderNodeMath'); ab.operation='SUBTRACT'; L.new(vn.outputs[0],ab.inputs[0]); ab.inputs[1].default_value=.5; a2=N.new('ShaderNodeMath'); a2.operation='ABSOLUTE'; L.new(ab.outputs[0],a2.inputs[0]); th=N.new('ShaderNodeMapRange'); th.inputs[1].default_value=0; th.inputs[2].default_value=.022; th.inputs[3].default_value=.75; th.inputs[4].default_value=0; L.new(a2.outputs[0],th.inputs[0]); rg=N.new('ShaderNodeMapRange'); rg.inputs[1].default_value=.38; rg.inputs[2].default_value=.75; L.new(x.outputs[0],rg.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(th.outputs[0],q.inputs[0]); L.new(rg.outputs[0],q.inputs[1])
    v=N.new('ShaderNodeMix'); v.data_type='RGBA'; L.new(q.outputs[0],v.inputs[0]); L.new(mm.outputs[2],v.inputs[6]); v.inputs[7].default_value=(.55,.10,.07,1); L.new(v.outputs[2],p.inputs['Base Color']); return m
def keyed(h,name,P0,F,shapes,m,uvs=None,**at):
    """a mesh with shapes, fixed to the head"""
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P0],[],F); me.shade_smooth(); me.materials.append(m)
    if uvs is not None:
        u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.array([uvs[v] for f in F for v in f],np.float32).ravel())
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(P0,np.float32).ravel())
    for k,x in at.items(): a=me.attributes.new(k,'FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(x,np.float32).ravel())
    o=h.weld(name,me,'Head')
    if shapes:
        o.shape_key_add(name='Basis')
        for k,x in shapes.items(): q=o.shape_key_add(name=k); q.value=0; q.slider_min=-2; q.slider_max=2; q.data.foreach_set('co',np.asarray(x,np.float32).ravel())
    return o
def eyeball(h):
    n,k=48,28; P=[];D=[]
    for i in range(k+1):
        a=math.pi*i/k
        for j in range(n): b=2*math.pi*j/n; P.append((math.sin(a)*math.cos(b),-math.cos(a),math.sin(a)*math.sin(b))); D.append((a/(math.pi/2),math.cos(b),math.sin(b)))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]; P=np.array(P); bulge=1+.035*np.clip(1-np.array(D)[:,0]/.33,0,1)**.7
    def rot(yaw,pitch): M=np.array(Matrix.Rotation(math.radians(yaw),3,'Z')@Matrix.Rotation(math.radians(pitch),3,'X')); return (P*bulge[:,None])@M.T*h.er+np.array(h.ec)
    return keyed(h,'bigeye',rot(0,0),F,{'gaze_x':rot(16,0),'gaze_z':rot(0,-16)},eye_mat(),dir=D)
def lids(h,skin):
    c=np.array(h.ec); RL=h.er*1.065; nb,ng=30,16; bt=np.radians(np.linspace(-86,86,nb))
    # colour of the lids: borrowed from the forehead
    me=h.parts['body'].data; v=np.empty(len(me.vertices)*3); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3); bvh=BVHTree.FromPolygons(v.tolist(),[p.vertices[:] for p in me.polygons]); uvl=me.uv_layers[0].data
    def uv(x,z):
        p,_,i,_=bvh.ray_cast(V((x,c[1]-.3,z)),V((0,1,0))); pl=me.polygons[i]; q=[V(v[k]) for k in pl.vertices]; w=[V((*uvl[l].uv,0)) for l in pl.loop_indices]; return BT(p,q[0],q[1],q[2],w[0],w[1],w[2])[:2]
    def patch(e0,sg,span=74):
        """edge angle -> points; sg +1 upper, -1 lower; the first rows are the thick wet rim"""
        P=[]
        for b in bt:
            u=abs(b)/math.radians(66); w=math.cos(min(1,u)*math.pi/2)**.62; m0=2 if sg>0 else 6; edge=m0+(e0-m0)*w
            for j in range(ng):
                if j==0: g,rr=edge+sg*2.5,RL*.965
                elif j==1: g,rr=edge+sg*.3,RL*.985
                elif j==2: g,rr=edge,RL*1.004
                elif j==3: g,rr=edge+sg*1.6,RL*1.016
                elif j==4: g,rr=edge+sg*4,RL*1.012
                else: g,rr=edge+sg*(4+(span-4)*((j-4)/(ng-5))),RL*(1.012-.012*(j-4)/(ng-5))
                g=math.radians(g); rr*=1-.012*(abs(b)/1.5)**4; P.append(c+rr*np.array([math.sin(b),-math.cos(b)*math.cos(g),math.cos(b)*math.sin(g)]))
        return np.array(P)
    F=[(i*ng+j,(i+1)*ng+j,(i+1)*ng+j+1,i*ng+j+1) for i in range(nb-1) for j in range(ng-1)]
    out=[]
    for name,sg,E0,steps in(('lidU',1,OPEN,STEP),('lidL',-1,LOW,[-46,-31,-20,-10])):
        ff=F if sg>0 else [f[::-1] for f in F]; P0=patch(E0,sg); U=[uv(float(c[0]+math.sin(b)*RL*.75),float(c[2]+h.er*1.62+.022*(j/ng))) for b in bt for j in range(ng)]
        o=keyed(h,name,P0,ff,{f'{name}{i}':patch(a,sg) for i,a in enumerate(steps) if a!=E0},skin,U); s=o.modifiers.new('s','SUBSURF'); s.levels=0; s.render_levels=1; out.append(o)
    return out
def fold(h,m):
    """a soft roll of skin round the opening, hides where the face ends"""
    c=np.array(h.ec); k=TALL*1.07; RL=h.er*1.07; rh=RL*HOLE*.93; me=h.parts['body'].data; v=np.empty(len(me.vertices)*3); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); v=v.reshape(-1,3); bv=BVHTree.FromPolygons(v.tolist(),[p.vertices[:] for p in me.polygons]); uvl=me.uv_layers[0].data; n=72; P=[];U=[]; rows=[(.0150,.0010),(.0118,.0001),(.0070,-.0010),(.0036,-.0018)]; tail=[(.0012,-.0021),(-.0010,-.0010),(-.0022,.0012),(-.0026,.0045),(-.0026,.012)]
    def hit(a,r):
        p,_,i,_=bv.ray_cast(V((c[0]+math.cos(a)*r,c[1]-.3,c[2]+math.sin(a)*r)),V((0,1,0))); pl=me.polygons[i]; q=[V(v[j]) for j in pl.vertices]; w=[V((*uvl[l].uv,0)) for l in pl.loop_indices]; t=BT(p,q[0],q[1],q[2],w[0],w[1],w[2]); return p.y,t[:2]
    H=np.array([[hit(2*math.pi*i/n,rh+d*k)[0] for d,_ in rows[:2]] for i in range(n)]); RM=RL+.0022*k; ys=lambda q:c[1]-math.sqrt(RM*RM-q*q); H=np.concatenate([H]+[H[:,1:2]+.75*(ys(rh+d*k)-ys(min(RM*.999,rh+rows[1][0]*k))) for d,_ in rows[2:]],1)
    
    for _ in range(4): H=(np.roll(H,1,0)+H*2+np.roll(H,-1,0))/4
    y0=c[1]-math.sqrt(RL**2-rh**2)
    for i in range(n):
        a=2*math.pi*i/n; uv=[hit(a,rh+(.0128+.003*j)*k)[1] for j in range(4)]
        for j,(d,o) in enumerate(rows): r_=rh+d*k; P.append((c[0]+math.cos(a)*r_,H[i,j]+o*k,c[2]+math.sin(a)*r_)); U.append(hit(a,r_+.004*k)[1] if j<2 else uv[0])
        for d,o in tail: r_=rh+d*k; P.append((c[0]+math.cos(a)*r_,.5*(H[i,3]+y0)+o*k,c[2]+math.sin(a)*r_)); U.append(uv[0])
    q=len(rows)+len(tail); F=[(i*q+j,i*q+j+1,((i+1)%n)*q+j+1,((i+1)%n)*q+j) for i in range(n) for j in range(q-1)]
    o=keyed(h,'fold',P,F,None,m,U); x=o.modifiers.new('s','SUBSURF'); x.levels=0; x.render_levels=1
LASH=[]
def lash_and_brow(h):
    c=np.array(h.ec); RL=h.er*1.08; r=random.Random(5); g0=math.radians; roots={}; base=[]
    def lash(edge):
        rr=random.Random(7); L=[]
        for i in range(90):
            bd=-60+120*i/89+rr.uniform(-.6,.6); b=g0(bd); w=math.cos(abs(bd)/66*math.pi/2)**.62; g=g0(2+(edge-2)*w+rr.uniform(-1,1)); p=c+RL*.985*np.array([math.sin(b),-math.cos(b)*math.cos(g),math.cos(b)*math.sin(g)]); d=V((math.sin(b)*.9,-math.cos(b)*math.cos(g),math.cos(b)*math.sin(g)+.10)); L.append((p,d,rr.uniform(.010,.015),(0,-.05,.45)))
        return L
    def verts(L,w): me=K.strands(L,'tmp','L' if 0 else (.02,.014,.010),w); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); F=[p.vertices[:] for p in me.polygons]; bpy.data.meshes.remove(me); return v.reshape(-1,3),F
    hm=mat('Lash',(.018,.012,.009),.6); P0,F=verts(lash(OPEN),.0009); keyed(h,'lashU',P0,F,{f'lidU{i}':verts(lash(a),.0009)[0] for i,a in enumerate(STEP) if a!=OPEN},hm)
    # one brow, thick in the middle
    b=h.parts['body'].data; v=np.empty(len(b.vertices)*3); (b.shape_keys.key_blocks[0].data if b.shape_keys else b.vertices).foreach_get('co',v); v=v.reshape(-1,3); bvh=BVHTree.FromPolygons(v.tolist(),[p.vertices[:] for p in b.polygons]); ro=[];xs=[]
    for i in range(3600):
        u=r.uniform(-1,1); x=u*.076; w=.0085*(1-.45*abs(u)**2.5); z=c[2]+h.er*1.36-.022*u*u-.010*abs(u)**5+r.gauss(0,.42)*w; p,nr,_,_=bvh.ray_cast(V((x,c[1]-.3,z)),V((0,1,0)))
        if p is None: continue
        sg=1 if u>0 else -1; k=min(1,abs(u)*4); ro.append((p+V((0,.0012,0)),V((sg*(.25+.9*k)+r.gauss(0,.16),-.42,.75-.75*k+r.gauss(0,.16)-.35*abs(u)*k)),r.uniform(.011,.019),(sg*.15,.32,-.30))); xs.append(u)
    P0,F=verts(ro,.00050); u=np.repeat(np.array(xs),21); up=np.stack([0*u,0*u-.002,.0130*(1-.55*u*u)],1); sad=np.stack([0*u,0*u-.001,.0125*(1-2.3*np.abs(u)**1.4)],1); dn=np.stack([0*u,0*u-.003,-.0080*(1-.8*u*u)],1)
    keyed(h,'brow',P0,F,{'brow_up':P0+up,'brow_sad':P0+sad,'brow_down':P0+dn},mat('Brow',(.030,.018,.011),.65,Specular_IOR_Level=.15))
def skin(h):
    """paints the old eyes out of the skin picture"""
    path=K.GEN+'cyclops_skin.png'
    if not os.path.exists(path):
        from PIL import Image
        from scipy.ndimage import gaussian_filter as G
        S=2048; sk=np.asarray(Image.open(os.path.join(h.tex,h.cfg['skin'])).convert('RGB').resize((S,S),Image.LANCZOS),np.float32)/255; pos=K.uv_positions(h,S); x,y,z=pos[...,0],pos[...,1],pos[...,2]; ok=np.isfinite(x); o=h.old; k=TALL*1.07
        zz=z-o.z; d=np.sqrt(((np.abs(x)-o.x)/1.55)**2+np.where(zz>0,zz/1.75,zz)**2)/k; f=np.where(ok&(y<o.y+.06),np.clip((.0315-d)/.007,0,1),0); f=np.nan_to_num(f); f=np.maximum(f,G((f>0).astype(np.float32),5)*0+f)
        dc=np.hypot(x-h.ec.x,z-h.ec.z)/h.er; f2=np.nan_to_num(np.where(ok&(y<o.y+.06),np.clip((1.25-dc)/.15,0,1),0)); f=np.maximum(f,f2)
        w=(ok&(f<=0)).astype(np.float32); num=np.zeros_like(sk); den=np.zeros((S,S),np.float32)
        for sg,wt in((10,1.),(30,1e-2),(90,1e-4)): g=G(w,sg); den+=wt*g; num+=wt*np.stack([G(sk[...,i]*w,sg) for i in range(3)],-1)
        fill=num/np.maximum(den,1e-9)[...,None]; rng=np.random.default_rng(2); nz=G(rng.standard_normal((S,S)),1.3); nz/=nz.std(); n2=G(rng.standard_normal((S,S)),7); n2/=n2.std(); fill*=(1+.018*nz+.022*n2)[...,None]; out=sk*(1-f[...,None])+fill*f[...,None]
        # stubble
        mc=K.landmarks_z(h); 
        Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(path)
    m=h.parts['body'].data.materials[0]; t=m.node_tree; [n for n in t.nodes if n.type=='TEX_IMAGE'][0].image=C.img(path); p=t.nodes['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(.86,.80,.66,1); t.links.new(src,mx.inputs[6]); t.links.new(mx.outputs[2],p.inputs['Base Color']); return m
def curls(h):
    sk=h.sk; P=to_blender(h.P)[:13380]; c=V((0,sk['y']+.006,sk['top']-.085)); hl=h.ec.z+h.er*1.95
    def keep(d):
        p=V((d.x*.125,d.y*.135,d.z*.125))+c; return p.z>h.ec.z-.045 and not(d.y<-.10 and p.z<hl) and not (d.y<.05 and p.z<h.ec.z+.01)
    me=K.curls(c,(sk['w']+.034,(sk['b']-sk['f'])/2+.026,.108),2300,keep,8,(.030,.016,.010),'curls',T=44,size=.72); h.weld('curls',me,'Head'); p=me.materials[0].node_tree.nodes['Principled BSDF']; p.inputs['Sheen Weight'].default_value=0; p.inputs['Specular IOR Level'].default_value=.3; p.inputs['Roughness'].default_value=.5
def tunic(s,name,meta):
    """cream wool with a blue Greek key band at the hem"""
    m=cloth((.74,.70,.58),rough=.9,normal=1.2)(s,name,meta); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; src=p.inputs['Base Color'].links[0].from_socket; a=PE.attr(t); x=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],x.inputs[0]); z0=s.hem
    def M(op,a,b=0.,c=0.):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b,c)): L.new(v,q.inputs[i]) if hasattr(v,'links') else setattr(q.inputs[i],'default_value',v)
        return q.outputs[0]
    im=N.new('ShaderNodeTexImage'); im.image=key_image(); im.interpolation='Closest'; ang=M('ARCTAN2',x.outputs[0],M('SUBTRACT',0.,x.outputs[1])); u=M('MULTIPLY',ang,26/(2*math.pi)); v=M('DIVIDE',M('SUBTRACT',x.outputs[2],z0+.030),.072); cv=N.new('ShaderNodeCombineXYZ'); L.new(u,cv.inputs[0]); L.new(v,cv.inputs[1]); L.new(cv.outputs[0],im.inputs[0]); on=M('MULTIPLY',M('GREATER_THAN',v,0.),M('LESS_THAN',v,1.)); bw=M('MULTIPLY',on,M('GREATER_THAN',im.outputs[0],.5))
    for lo,hi in((z0+.014,z0+.022),(z0+.110,z0+.118)): bw=M('MAXIMUM',bw,M('MULTIPLY',M('GREATER_THAN',x.outputs[2],lo),M('LESS_THAN',x.outputs[2],hi)))
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(bw,mx.inputs[0]); L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(.030,.085,.26,1); L.new(mx.outputs[2],p.inputs['Base Color']); return m
def key_image():
    i=bpy.data.images.get('greekkey')
    if i: return i
    G=["1111111.","1.....1.","1.111.1.","1.1.1.1.","1.1...1.","1.11111.","1.......","11111111"]; G=["11111111","1.......","1.11111.","1.1...1.","1.1.1.1.","1.111.1.","1.....1.","1111111."][::-1]
    i=bpy.data.images.new('greekkey',8,8); i.pixels=[c for r in G for q in r for c in((1,1,1,1) if q=='1' else (0,0,0,1))]; i.pack(); return i
def cyclops(dress=None,puff=None,shoes=False):
    FO.EXPR=EXPR; S=PE.shape('caucasian',.35,'maxmuscle'.replace('muscle',''),'average',0.); 
    sh={'macrodetails/caucasian-male-young':.65,'macrodetails/caucasian-male-old':.35,'macrodetails/universal-male-young-maxmuscle-maxweight':.75,'macrodetails/universal-male-young-averagemuscle-maxweight':.25,'stomach/stomach-pregnant-incr':.45,'head/head-square':.5,'nose/nose-scale-horiz-incr':1.,'nose/nose-scale-vert-decr':.6,'nose/nose-volume-incr':.5,'nose/nose-trans-down':.5,'mouth/mouth-scale-horiz-incr':.3,'neck/neck-scale-horiz-incr':.7,'chin/chin-prominent-incr':.4,'ears/l-ear-scale-incr':.6,'ears/r-ear-scale-incr':.6,**K.SIDES('volume-incr',.3)}
    def hide(s): return s.inside|np.r_[(to_blender(s.P)[:,2]*0)>1]
    h=Cyc.__new__(Cyc)
    def tun(s,n,meta): return tunic(s,n,meta)
    h.hem=None
    class H(Cyc):
        def garment(s,name,mk,keep,meta,a):
            if 'tunic' in name: B=to_blender(s._fit(meta,a,s.P)); s.hem=float(B[:,2].min())
            return super().garment(name,mk,keep,meta,a)
    h=H(dict(shape=sh,sculpt=sculpt,expressions=EXPR,expression_set='caucasian',skin='skin_middleage_caucasian_male_bare.jpg',eye_colour='eyes_ice.png',eyes='eyes_high-poly',teeth='teeth_teeth_base',tongue='tongue_tongue01',hide=hide,
       puff=puff if puff is not None else {'outfit_wdg_mycenaean_tunic':lambda B:np.full(len(B),.003)},dress=dress if dress is not None else [('outfit_wdg_mycenaean_tunic',tun,None)]))
    e=h.parts.pop('eyes'); bpy.data.objects.remove(e); h.sk=skull(h); m=skin(h); eyeball(h); lids(h,m); fold(h,m); lash_and_brow(h); curls(h)
    mc=V(corner(h)); h.sk_mouth=V((0,mouth_y(h,mc.z),mc.z)); h.TALL=TALL
    if not shoes: sandals(h)
    for k in('teeth','tongue'):
        o=h.parts[k]; kb=o.data.shape_keys.key_blocks; b=np.empty(len(o.data.vertices)*3,np.float32); g=b.copy(); kb[0].data.foreach_get('co',b); b0=b.reshape(-1,3); b0[:,1]+=.010
        for q in kb[1:]: q.data.foreach_get('co',g); g3=g.reshape(-1,3); g3[:,1]+=.010; g3[:]=b0+(g3-b0)*(.80 if q.name=='gape' else 1); q.data.foreach_set('co',g3.ravel())
        kb[0].data.foreach_set('co',b0.ravel())
    return h
def corner(h):
    P=to_blender(h.P); d=np.linalg.norm(C.read_target(f'{h.mp}/targets/expression/units/caucasian/mouth-corner-puller.target.gz',h.n)[:13380],axis=1); return P[int(np.argmax(np.where(P[:13380,0]>.01,d,0)))]
def mouth_y(h,z): P=to_blender(h.P)[:13380]; k=(np.abs(P[:,0])<.008)&(np.abs(P[:,2]-z)<.012); return float(P[k,1].min())+.01
def sandals(h):
    """flip-flops: it is laundry day"""
    b=h.rig.data.bones; P=to_blender(h.P)[:13380]; g=h.ground; rub=mat('FlipSole',(.03,.10,.30),.6); st=mat('FlipStrap',(.75,.30,.04),.45)
    from setpieces import curves
    for S,sx in(('Left',1),('Right',-1)):
        f=P[(P[:,0]*sx>0)&(P[:,2]<g+.045)]; x0,y0,y1=f[:,0].mean(),f[:,1].min(),f[:,1].max(); n=36; V_=[]
        for z in(g-.018,g+.002):
            for i in range(n): a=2*math.pi*i/n; u=(1-math.cos(a))/2; s=f[np.abs(f[:,1]-(y0-.012+(y1-y0+.024)*u))<.022]; lo,hi=(s[:,0].min(),s[:,0].max()) if len(s) else (x0,x0); k=max(0,1-abs(2*u-1)**5); V_.append(((lo+hi)/2+((hi-lo)/2+.008)*k*(1 if a<math.pi else -1),y0-.014+(y1-y0+.028)*u,z))
        F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new('flip'); me.from_pydata(V_,[],F); me.materials.append(rub); h.weld('flip'+S,me,S+'Foot')
        bv=BVHTree.FromPolygons(to_blender(h.P)[:13380].tolist(),[list(map(int,q)) for q in h.base['faceVerts'].reshape(-1,4) if (q<13380).all()]); paths=[]
        tx=x0-sx*.018; ty=y0+.045
        for ex in(f[:,0].min()-.002,f[:,0].max()+.002):
            pts=[]
            for i in range(9):
                u=i/8; x=tx+(ex-tx)*u; y=ty+.10*u; p,_,_,_=bv.ray_cast(V((x,y,g+.16)),V((0,0,-1))); pts.append((x,y,(p.z+.004 if p else g+.004) if u<.95 else g))
            paths.append((pts,False))
        h.weld('strap'+S,curves(paths,.0062,st,'strap'),S+'Foot')
def lid_weights(kind,a):
    st=STEP if kind=='lidU' else [-46,-31,-20,-10]; o={}
    a=max(min(a,max(st)),min(st))
    for i in range(len(st)-1):
        x,y=st[i],st[i+1]
        if min(x,y)<=a<=max(x,y): u=(a-x)/(y-x); o[f'{kind}{i}']=1-u; o[f'{kind}{i+1}']=u; break
    return o
