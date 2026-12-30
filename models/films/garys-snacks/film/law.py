"""Dennis's commercial: the courtroom, three exhibits that can be eaten, an empty stand, and the book."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat, prim
import setpieces as S, court as CO, moth, base, gear as G, props as PR
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
MAKE=dict(d=lambda d:moth.dennis(True),s=lambda d:__import__('shrimp').shrimp())
def view(): bpy.context.view_layer.update()
def join(L,name): view(); return PR.join(L,name)
def court(far=False):
    t0=S.text
    def text(s,*a,**k): return t0({'PARKING COURT':'CRANBERRY HILLS COURT','WE DO NOT VALIDATE':'THE TRUTH, IF ANY'}.get(s,s),*a,**k)
    S.text=text
    try: CO.room(); CO.bench()
    finally: S.text=t0
    CO.gallery(); CO.carpet(-5.1,3.1); CO.light()
# ---- being eaten: everything inside the bites goes see-through at t0
def eat(objs,bites,t0,fr,T,rag=.03,rest=False):
    """bites: [(x,y,z,r)] in the world. objs must not move"""
    done={}
    for o in objs:
        if o.type!='MESH': continue
        for i,s in enumerate(o.material_slots):
            m=s.material
            if not m: continue
            if m.name not in done:
                c=m.copy(); c.name=('BitR_' if rest else 'Bit_')+m.name; done[m.name]=c; t=c.node_tree; N,L=t.nodes,t.links; out=next(n for n in N if n.type=='OUTPUT_MATERIAL' and n.is_active_output); src=out.inputs['Surface'].links[0].from_socket
                g=N.new('ShaderNodeAttribute') if rest else N.new('ShaderNodeNewGeometry'); g_=g.outputs['Vector' if rest else 'Position']
                if rest: g.attribute_name='rest'
                n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.1/max(rag,.004); L.new(g_,n.inputs[0]); last=None
                for x,y,z,r in bites:
                    d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; L.new(g_,d.inputs[0]); d.inputs[1].default_value=(x,y,z); a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; L.new(d.outputs['Value'],a.inputs[0]); a.inputs[1].default_value=r
                    if last is None: last=a.outputs[0]
                    else: q=N.new('ShaderNodeMath'); q.operation='MINIMUM'; L.new(last,q.inputs[0]); L.new(a.outputs[0],q.inputs[1]); last=q.outputs[0]
                w=N.new('ShaderNodeMath'); w.operation='MULTIPLY_ADD'; L.new(n.outputs[0],w.inputs[0]); w.inputs[1].default_value=rag*2; w.inputs[2].default_value=-rag; e=N.new('ShaderNodeMath'); e.operation='ADD'; L.new(last,e.inputs[0]); L.new(w.outputs[0],e.inputs[1]); k=N.new('ShaderNodeMath'); k.operation='LESS_THAN'; L.new(e.outputs[0],k.inputs[0]); k.inputs[1].default_value=0
                v=N.new('ShaderNodeValue'); p=N.new('ShaderNodeMath'); p.operation='MULTIPLY'; L.new(k.outputs[0],p.inputs[0]); L.new(v.outputs[0],p.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(p.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs['Surface'])
                for f in fr: v.outputs[0].default_value=float(T(f)>=t0); v.outputs[0].keyframe_insert('default_value',frame=f)
            s.link='OBJECT'; s.material=done[m.name]
def card(txt,w=.62,h=.20,s=.105):
    """an exhibit card, facing -Y, on its own origin"""
    c=mat('Card',(.88,.85,.76),.6); a=prim('box',V((0,0,0)),(w,.014,h),c,bevel=.004); b=prim('box',V((0,.0005,0)),(w+.03,.012,h+.03),mat('CardEdge',(.50,.03,.02),.5),bevel=.004); t=S.text(txt,(0,-.0085,0),s,mat('InkB',(.02,.02,.025),.6),(90,0,0),.0008); e=link(bpy.data.objects.new('exhibit',None)); view()
    for o in(a,b,t): o.parent=e
    return e
def stand(x,y,T=1.72,letter=None):
    """a brass post with a clip on top"""
    g=CO.BR(); prim('cyl',V((x,y,T/2)),(.036,.036,T),g,bevel=0); prim('cyl',V((x,y,.02)),(.40,.40,.04),g,bevel=.01); prim('box',V((x,y+.012,T)),(.16,.016,.05),g,bevel=.004)
    if letter: c=card('EXHIBIT '+letter); c.location=(x,y-.02,T+.10); return c
def plinth(x,y,h=1.06,w=.52):
    o,m=CO.O(),CO.W(); CO.bx((x-w/2,y-w/2,0),(x+w/2,y+w/2,h-.05),m); CO.bx((x-w/2-.04,y-w/2-.04,h-.05),(x+w/2+.04,y+w/2+.04,h),o,.012); CO.bx((x-w/2-.03,y-w/2-.03,0),(x+w/2+.03,y+w/2+.03,.10),o)
# ---- exhibit A: the ski mask, on a dummy's head
def knit(name,col):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,.95,Sheen_Weight=.5); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.bands_direction='Z'; w.inputs['Scale'].default_value=34; w.inputs['Distortion'].default_value=1.2; w.inputs['Detail Scale'].default_value=9; L.new(c.outputs['Object'],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.004; L.new(w.outputs['Fac'],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
def skimask(at,s=1.):
    nu,nv=96,64; HR=np.array([.105,.125,.150]); k=knit('Knit',(.018,.022,.050)); rd=knit('KnitR',(.62,.03,.02)); du=mat('Dummy',(.78,.62,.48),.45)
    u=np.arange(nu)*2*pi/nu; v=np.linspace(0,1,nv); U,W=np.meshgrid(u,v,indexing='ij'); th=np.minimum(W*pi*.98,pi*.70); neck=np.clip((W-.72)/.28,0,1); r=np.sin(th)*(1-.22*np.sin(np.clip(neck*1.6,0,1)*pi/2)+.16*np.clip((neck-.6)/.4,0,1)); x=HR[0]*r*np.sin(U); y=-HR[1]*r*np.cos(U); z=HR[2]*np.cos(th)-.10*neck
    def shell(gr,m,name,cut=False):
        P=np.stack([x*gr,y*gr,z+(gr-1)*.12*(z>0)],-1).reshape(-1,3); F=[]
        for i in range(nu):
            for j in range(nv-1):
                if cut:
                    a=(U[i,j]+pi)%(2*pi)-pi; zz=z[i,j]; xx=HR[0]*r[i,j]*math.sin(a)
                    if abs(a)<1.5 and(((abs(xx)-.041)/.026)**2+((zz-.022)/.017)**2<1 or (xx/.038)**2+((zz+.062)/.014)**2<1): continue
                F.append((i*nv+j,i*nv+j+1,((i+1)%nu)*nv+j+1,((i+1)%nu)*nv+j))
        me=bpy.data.meshes.new(name); me.from_pydata(P.tolist(),[],F); me.materials.append(m); me.shade_smooth(); return link(bpy.data.objects.new(name,me))
    L=[shell(1.,du,'dummy')]; q=shell(1.05,k,'mask',True); d=q.modifiers.new('t','SOLIDIFY'); d.thickness=.006; d.offset=1; L.append(q)
    def ring(cx,cz,a,b):
        pts=[]
        for i in range(28):
            t=2*pi*i/28; X=cx+a*math.cos(t); Z=cz+b*math.sin(t); Y=-HR[1]*1.085*math.sqrt(max(.02,1-(X/(HR[0]*1.06))**2-(Z/(HR[2]*1.04))**2)); pts.append((X,Y,Z))
        return link(bpy.data.objects.new('ring',S.curves([(pts,True)],.0062,rd,'ring',3)))
    L+=[ring(sx*.041,.022,.028,.019) for sx in(-1,1)]+[ring(0,-.062,.040,.016)]
    L.append(prim('sph',V((0,0,.175)),(.075,.075,.07),rd,bevel=0)); L.append(prim('cyl',V((0,0,-.19)),(.22,.22,.022),CO.BR(),bevel=.004)); M=Tr(at)@Matrix.Scale(s,4); view()
    for o in L: o.matrix_world=M@o.matrix_world
    view(); return L[0],L[1:-2],L[-2]
# ---- exhibit B: the crowbar
def crowbar(length=.62,bitten=False):
    """lies along X, middle at the origin; bitten: only the hook end is left"""
    m=mat('BarBlue',(.02,.09,.26),.35,.35,Coat_Weight=.6); st=mat('BarSteel',(.62,.62,.64),.25,1.); L=[]; h=length/2; a=[]
    for i in range(13): t=pi*.86*i/12; a.append((-h-.045*math.sin(t),0,.045-.045*math.cos(t)))
    end=(-h+.19 if bitten else h); p=[*a[::-1],(-h+.06,0,0),(end,0,0)]
    if not bitten: p+=[(h+.05,0,.022)]
    L.append(link(bpy.data.objects.new('bar',S.curves([(p,False)],.0135,m,'bar',4)))); c=a[-1]; L.append(prim('box',V(c)+V((.012,0,-.002)),(.055,.036,.010),st,(0,.35,0),.003))
    if not bitten: L.append(prim('box',V((h+.075,0,.030)),(.060,.036,.010),st,(0,-.40,0),.003))
    else:
        rg=random.Random(2)
        for i in range(7): q=2*pi*i/7; L.append(prim('sph',V((end-.002+rg.uniform(-.004,.004),.0085*math.cos(q),.0085*math.sin(q))),(.013,.010,.010),st,bevel=0,seg=8))
    return join(L,'crowbar')
# ---- exhibit C: the getaway car
def car(at,turn=90,s=.93):
    e,n=S.imported(S.DL+'car.glb',(*at,.115),turn,s)
    red=mat('Getaway',(.50,.012,.012),.22,.2,Coat_Weight=1.,Coat_Roughness=.04)
    for o in n:
        if o.type=='MESH':
            for sl in o.material_slots:
                if sl.material and sl.material.name in S.PAINT: sl.link='OBJECT'; sl.material=red
    view(); return n
# ---- a mouthful of trench coat
COATBITE=[(.22,.10,.68,.13),(.28,.02,.62,.08),(.27,.05,.78,.07),(-.22,.10,.70,.16),(-.05,.20,.67,.17),(.10,.20,.65,.13),(-.28,.0,.68,.10),(-.28,-.05,.76,.06),(-.29,-.07,.66,.06),(-.28,-.02,.56,.07),(-.24,.03,.84,.07),(-.15,.14,.87,.075),(-.03,.20,.86,.08),(.09,.20,.80,.08),(.18,.15,.72,.08),(.19,.15,.60,.08),(.08,.24,.53,.09),(-.06,.25,.51,.09),(-.18,.17,.53,.085)]      # from the floor up, in the coat's own rest space
def scrap(w=.17,h=.15):
    n=14; P=[]; rg=random.Random(8); rag=[rg.uniform(.72,1.) for _ in range(n)]
    for j in range(n):
        for i in range(n):
            u,v=i/(n-1)-.5,j/(n-1); P.append((u*w*(.55+.6*v),-.020-.035*math.sin(v*2.2)+.012*math.sin(u*14+v*4),-h*v*rag[i]+.012))
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; me=bpy.data.meshes.new('scrap'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(bpy.data.materials['Trench']); me.attributes.new('rest','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(P,np.float32).ravel()); o=link(bpy.data.objects.new('scrap',me)); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.004; return o
# ---- the book
def book(piles=None):
    court(); c=card('EXHIBIT D')
    m=bpy.data.materials.new('Cover'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+'/cover-front.png'); t.links.new(i.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.45; p.inputs['Coat Weight'].default_value=.2; p.inputs['Coat Roughness'].default_value=.3
    w,h,d=.56,.80,.047; b=S.box((-w/2,0.001,0),(w/2,d,h),mat('Pages',(.90,.88,.82),.8),'book',.002); me=bpy.data.meshes.new('cover'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); k=link(bpy.data.objects.new('cover',me)); bk=S.box((-w/2,d,0),(w/2,d+.002,h),mat('CoverBack',(.75,.05,.03),.45),'bookback'); M=Tr((-.36,-.02,.010))@R_(.16,'Z')@R_(-.06,'X')
    for o in(b,k,bk): o.matrix_world=M
    return c
def extras(shot,A,fr,T,key,hide,THING):
    W=shot.get('world',{})
    if 'mask' in W:
        k=W['mask']; x,y=k['at']; plinth(x,y); zc=1.06+.201*k.get('s',1.); du,L,pom=skimask(V((x,y,zc)),k.get('s',1.)); eat(L,k['bites'],k['t0'],fr,T,.012); prim('cyl',V((x,y,1.20)),(.022,.022,.28),CO.BR(),bevel=0); prim('sph',V((x,y,1.345)),(.05,.05,.05),CO.BR(),bevel=0); M0=pom.matrix_world.copy()
        for f in fr: hide(du,T(f)<k['t0'],f); key(pom,M0 if T(f)<k['t0'] else Tr((0,0,1.40-M0.translation.z))@M0,f)
        stand(*k['stand'],T=1.66,letter='A')
    if 'bar' in W:
        k=W['bar']; a=A['d']; c=card('EXHIBIT B',.30,.10,.050)
        for o,on in((crowbar(),lambda t:t<k['t0']),(crowbar(bitten=True),lambda t:t>=k['t0'])):
            for f in fr:
                t=T(f); l=a.grip('Left',t).translation; r=a.grip('Right',t).translation; X=(l-r).normalized(); Z=V((0,0,1)); Z=(Z-X*Z.dot(X)).normalized(); Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=(l+r)/2 if on(0) else r+X*.20; key(o,M,f); hide(o,on(t),f)
                if on(0): key(c,M@Tr((-.02 if t<k['t0'] else -.02,-.022,-.105)),f); [hide(q,on(t),f) for q in c.children]
    if 'car' in W:
        k=W['car']; n=car(k['at'],k.get('turn',90)); eat(n,k['bites'],k['t0'],fr,T,.05); c=stand(*k['stand'],letter='C')
        if 'yaw' in k: c.rotation_euler=(0,0,k['yaw'])
    if 'coat' in W:        # what is missing from the trench coat, and what is in Dennis's mouth
        k=W['coat']; h=A['s'].p; sk=h.parts['skirt']; eat([sk],[(x,y,z+h.ground,r) for x,y,z,r in COATBITE],k['t0'],fr,T,.010,rest=True)
        if k.get('pull'):      # the cloth stretches to where the teeth have it
            n=len(sk.data.vertices); v=np.empty(n*3); sk.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); c=np.array([-.12,.20,.80+h.ground]); q=np.exp(-((v-c)**2/np.array([.10,.16,.12])**2).sum(1)); w=v.copy(); w[:,1]+=k['pull']*q; w[:,2]+=.04*q
            if not sk.data.shape_keys: sk.shape_key_add(name='Basis')
            kb=sk.shape_key_add(name='pull'); kb.data.foreach_set('co',w.astype(np.float32).ravel())
            for f in fr: kb.value=float(T(f)<k['t0'])*(k['tug'](T(f)) if 'tug' in k else 1.); kb.keyframe_insert('value',frame=f)
        if 'd' in A:
            a=A['d']; o=scrap()
            for f in fr:
                t=T(f); G,_=a.solve(t); fw=(a.world(t).to_3x3()@G['Head'])@V((0,-1,0)); q=math.atan2(fw.x,-fw.y); key(o,Tr(a.mouth(t))@R_(q,'Z')@R_(.12*math.sin(t*19),'X'),f); hide(o,k['t0']<=t<k.get('t1',99),f)
    if 'empty' in W:       # the empty stand; its card jumps off when he goes
        k=W['empty']; x,y=k['at']; c=stand(x,y,k.get('T',1.62),'D'); t0=k.get('t0',99); p0=V((x,y-.02,k.get('T',1.62)+.10)); px,py=k.get('to',(0,0)); p1=V((px,py+.10,k.get('top',.5))); d=.62; ts=t0+.36
        for f in fr:
            t=T(f); u=min(1,max(0,(t-ts)/d)); p=p0.lerp(p1,u)+V((0,0,.55*4*u*(1-u))); b=max(0,t-ts-d); key(c,Tr(p+V((0,0,.05*abs(math.sin(b*13))*math.exp(-b*7))))@R_(k.get('lean',(-.35,.10))[1]*u,'Y')@R_(k.get('lean',(-.35,.10))[0]*u-2*pi*u*(u<1),'X'),f)
