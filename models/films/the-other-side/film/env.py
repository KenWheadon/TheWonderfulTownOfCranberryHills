import bpy, numpy as np, math, random
from mathutils import Vector
from car import Kit, pm, glass
def nmat(name,c1,c2,scale=30,rough=.9,bump=.3,dist=.004):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    c=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
    u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=dist
    L(c.outputs['Object'],n.inputs[0]); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); L(n.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=rough; return m
def leafmesh(name,centres,n,size,mats,rng):
    me=bpy.data.meshes.new(name); C=np.array([c[:3] for c in centres]); R=np.array([c[3] for c in centres]); w=rng.integers(0,len(C),n)
    d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=C[w]+d*(R[w]*rng.uniform(.55,1.05,n))[:,None]*[1,1,.8]
    a=rng.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,rng.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s=size*rng.uniform(.6,1.3,n)[:,None]
    V=np.stack([p-a*s,p-b*s*.45,p+a*s,p+b*s*.45],1).reshape(-1,3); me.from_pydata(V.tolist(),[],np.arange(4*n).reshape(-1,4).tolist())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',rng.integers(0,len(mats),n)); return me
def leafmat(name,c):
    m=pm(name,c,.6); b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); nt=m.node_tree
    t=nt.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(c[0]*1.5,c[1]*1.5,c[2],1); x=nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.35; o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(t.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); return m
def build(coll,sun_dir=(.72,-.62,.36)):
    rng=np.random.default_rng(4); random.seed(4); root=bpy.data.objects.new('env',None); coll.objects.link(root); k=Kit(coll,root); L=130
    asph=nmat('asphalt',(.055,.054,.055),(.10,.098,.095),90,.88,.5); conc=nmat('concrete',(.32,.30,.27),(.42,.39,.35),12,.9,.2); grassm=nmat('lawn',(.07,.085,.03),(.13,.13,.055),6,1,.6,.02)
    def slab(n,x0,x1,z0,z1,m): return k.box(n,((x0+x1)/2,0,(z0+z1)/2),(x1-x0,2*L,z1-z0),m,.0)
    slab('road',-1.35,7.4,-.2,0,asph)
    for s,a in((-1,-1.35),(1,7.4)):
        f=lambda d:(min(a,a+s*d),max(a,a+s*d))
        slab('curb',a if s>0 else a-.18,a+.18 if s>0 else a,-.2,.13,conc)
        b=a+s*.18; slab('verge',min(b,b+s*1.3),max(b,b+s*1.3),-.2,.12,grassm); b+=s*1.3
        slab('walk',min(b,b+s*1.5),max(b,b+s*1.5),-.2,.135,conc)
        for y in np.arange(-60,60,1.5): k.box('joint',(b+s*.75,y,.1352),(1.5,.012,.002),pm('jt',(.12,.11,.1),1),0)
        b+=s*1.5; slab('lawn',min(b,b+s*60),max(b,b+s*60),-.2,.12,grassm)
    yel=nmat('yel',(.35,.25,.06),(.5,.36,.09),40)
    for d in(-.08,.08): k.box('line',(3.0+d,0,.002),(.09,2*L,.003),yel,0)
    # grass tufts
    n=1500; p=np.c_[rng.uniform(-1,1,n),rng.uniform(-1,1,n),np.zeros(n)]; a=rng.uniform(0,6.28,n); h=rng.uniform(.03,.075,n); d=np.c_[np.cos(a),np.sin(a),0*a]; ln=rng.normal(0,.02,(n,2))
    V=np.stack([p-d*.004,p+d*.004,p+np.c_[ln,h]],1).reshape(-1,3); gm=bpy.data.meshes.new('tuft'); gm.from_pydata(V.tolist(),[],np.arange(3*n).reshape(-1,3).tolist()); gm.materials.append(leafmat('blade',(.12,.14,.045)))
    for x0,wd in((-2.18,1.3),(8.23,1.3),(-5.4,2)):
        for y in np.arange(-24,24,2): o=bpy.data.objects.new('g',gm); coll.objects.link(o); o.parent=root; o.location=(x0,y,.12); o.scale=(wd/2,1,1)
    for y in np.arange(-24,24,2): o=bpy.data.objects.new('g',gm); coll.objects.link(o); o.parent=root; o.location=(-7.4,y,.12)
    # trees
    bark=nmat('bark',(.09,.07,.05),(.17,.13,.10),14,1,.8,.02); lm=[leafmat('lf%d'%i,c) for i,c in enumerate([(.10,.12,.04),(.14,.14,.05),(.20,.15,.05),(.08,.10,.045)])]
    trees=[]
    for t in range(4):
        H=rng.uniform(2.3,3.0); cs=[(rng.normal(0,.95),rng.normal(0,.95),H+rng.uniform(.2,2.9),rng.uniform(.6,1.15)) for _ in range(22)]
        lme=leafmesh('leaves%d'%t,cs,15000,.075,lm,rng); tv=[];tf=[]
        def limb(a,b,r0,r1):
            a,b=np.array(a,float),np.array(b,float); ax=b-a; ax/=np.linalg.norm(ax); u=np.cross(ax,[.3,.9,.1]); u/=np.linalg.norm(u); w=np.cross(ax,u); B=len(tv)
            for q,r in((a,r0),((a+b)/2+rng.normal(0,.04,3),(r0+r1)/2),(b,r1)):
                for i in range(9): tv.append(q+(u*math.cos(i*.698)+w*math.sin(i*.698))*r)
            for j in(0,9):
                for i in range(9): tf.append((B+j+i,B+j+(i+1)%9,B+j+9+(i+1)%9,B+j+9+i))
        limb((0,0,-.1),(.05,.05,H),.17,.11)
        for c in cs[:12]: limb((.05,.05,H-.4+rng.uniform(0,.5)),c[:3],.07,.015)
        tm=bpy.data.meshes.new('trunk%d'%t); tm.from_pydata([tuple(map(float,v)) for v in tv],[],tf); tm.shade_smooth(); tm.materials.append(bark); trees.append((tm,lme))
    def tree(x,y,s):
        for me in trees[random.randrange(4)]: o=bpy.data.objects.new('tr',me); coll.objects.link(o); o.parent=root; o.location=(x,y,.1); o.rotation_euler=(0,0,random.uniform(0,6)*0+ (x*7+y*3)%6); o.scale=(s,)*3
    st=random.getstate()
    for y in range(-116,120,11):
        for x in(-2.15,8.25):
            random.seed(y*3+int(x)); s=random.uniform(.85,1.2); r=random.randrange(4); yy=y+random.uniform(-1.5,1.5)
            if abs(yy)<4.5 and x<0: yy=5.5 if yy>0 else -5.5
            if x>0 and abs(yy)<9: continue
            for me in trees[r]: o=bpy.data.objects.new('tr',me); coll.objects.link(o); o.parent=root; o.location=(x,yy,.1); o.rotation_euler=(0,0,y*1.7); o.scale=(s,s,s)
    # hedges & houses
    hm=leafmesh('hedge',[(x,0,z,.42) for x in np.linspace(-2.2,2.2,10) for z in(.35,.75)],9000,.05,lm[:2]+lm[3:],rng)
    walls=[(.55,.50,.42),(.42,.44,.43),(.60,.55,.48),(.36,.38,.36),(.50,.42,.35)]
    for i,y in enumerate(range(-112,120,16)):
        for sx in(-1,1):
            x=-15.5 if sx<0 else 21.5; w=nmat(f'wall{i}{sx}',tuple(.92*c for c in walls[(i+(sx>0)*2)%5]),walls[(i+(sx>0)*2)%5],3,.9,.1); hx,hy,hz=8,10.5,3.1; yy=y+(3 if sx>0 else 0)
            k.box('house',(x,yy,hz/2),(hx,hy,hz),w,.0)
            for z in np.arange(.3,3.1,.2): k.box('clap',(x-sx*(hx/2+.008),yy,z),(.02,hy,.012),pm('clapsh',(.2,.18,.16),.9),0)
            rf=nmat(f'roof{i}{sx}',(.07,.06,.055),(.13,.11,.10),8,.95,.5,.02); e=.6; ry=hy/2+e; V=[(x-hx/2-e,yy-ry,hz-.1),(x+hx/2+e,yy-ry,hz-.1),(x,yy-ry,hz+2.3),(x-hx/2-e,yy+ry,hz-.1),(x+hx/2+e,yy+ry,hz-.1),(x,yy+ry,hz+2.3)]
            k.add('rf',V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],rf,smooth=False)
            fx=x-sx*(hx/2+.03); wt=pm('trimw',(.62,.60,.55),.6)
            for q in(-3.6,-1.6,3.4): k.box('win',(fx,yy+q,1.6),(.08,1.3,1.35),wt,0); k.box('wing',(fx-sx*.045,yy+q,1.6),(.01,1.12,1.17),pm('winglass',(.05,.06,.07),.05,0,1),0); k.box('wm',(fx-sx*.055,yy+q,1.6),(.01,.05,1.17),wt,0)
            k.box('door',(fx,yy+1,1.1),(.08,1.0,2.1),pm('dr%d'%(i%3),[(.16,.11,.08),(.12,.15,.15),(.22,.20,.17)][i%3],.5),0); k.box('step',(fx-sx*.5,yy+1,.18),(1.2,1.6,.2),conc,0)
            dx=(-5.2,-11.5) if sx<0 else (11.2,17.4); k.box('drive',(sum(dx)/2,yy+6.9,.125),(dx[1]-dx[0],2.8,.012),conc,0)
            for q in(-3,3.6): o=bpy.data.objects.new('hd',hm); coll.objects.link(o); o.parent=root; o.location=(fx-sx*.9,yy+q,0); o.rotation_euler=(0,0,math.pi/2); o.scale=(.55,1,.8)
    wd=nmat('pole',(.12,.09,.07),(.2,.16,.12),9)
    for y in range(-110,120,34): k.tube('pole',[(-2.3,y+9,0),(-2.3,y+9,7.5)],.11,wd); k.box('xarm',(-2.3,y+9,7),(1.7,.09,.1),wd,0)
    for x in(-3.0,-1.6): k.tube('wire',[(x,y,7.05-.5*(1-((((y+101)%34)/17)-1)**2)) for y in np.arange(-101,103,2.)],.012,pm('wire',(.02,.02,.02),.8))
    # light
    s=bpy.context.scene; w=bpy.data.worlds.new('sky'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; sk=nt.nodes.new('ShaderNodeTexSky')
    d=Vector(sun_dir).normalized(); el=math.asin(d.z)
    sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_disc=False; sk.sun_elevation=el; sk.sun_rotation=math.atan2(d.x,d.y); sk.air_density=1.2; sk.aerosol_density=1.6
    nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.13
    l=bpy.data.lights.new('sun','SUN'); l.energy=4.2; l.color=(1,.74,.50); l.angle=math.radians(1.2); o=bpy.data.objects.new('sun',l); coll.objects.link(o); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return root
