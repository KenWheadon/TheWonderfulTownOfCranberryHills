"""ROOT CAUSE: the woods, the bullet tree, the hole, the roots and the pot they grow out of.
PLACES[name](shot, W, fr, T, TICK, key, hide) builds a set and returns the things in it that can be shot.
props(...) adds what depends on the actor: shovel, lantern, watering can, bullets in the hand."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, noise
import base, food as FD, noir as N, spag, gear as G, setpieces as SP, shrimp as S, mel as ME
from base import mesh, tube, lathe, box
from people import mat, prim, link
from motion import smooth, curve
V=Vector; pi=math.pi; Tr=Matrix.Translation; Rot=Matrix.Rotation
def M_(n,*a,**k): return bpy.data.materials.get(n) or mat(n,*a,**k)
# ------------------------------------------------ materials
def earthy(name,c0,c1,scale=3.,bump=.7,dist=.03,rough=.95,stretch=(1,1,1),spec=.2,attr=None,c2=None):
    """two browns and a bump, in metres; attr mixes in a third colour where the attribute is 1"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,c0,rough); t=m.node_tree; Nn,L=t.nodes,t.links; p=Nn['Principled BSDF']; p.inputs['Specular IOR Level'].default_value=spec
    g=Nn.new('ShaderNodeNewGeometry'); mp=Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; L.new(g.outputs['Position'],mp.inputs[0]); n=Nn.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.62; L.new(mp.outputs[0],n.inputs[0])
    r=Nn.new('ShaderNodeMapRange'); r.inputs[1].default_value=.36; r.inputs[2].default_value=.66; L.new(n.outputs[0],r.inputs[0]); x=Nn.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*c0,1); x.inputs[7].default_value=(*c1,1); out=x.outputs[2]
    if attr: a=Nn.new('ShaderNodeAttribute'); a.attribute_name=attr; y=Nn.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(a.outputs['Fac'],y.inputs[0]); L.new(out,y.inputs[6]); y.inputs[7].default_value=(*c2,1); out=y.outputs[2]
    L.new(out,p.inputs['Base Color']); b=Nn.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=dist; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def bark(): return earthy('Bark',(.035,.024,.017),(.16,.115,.080),7.,1.,.05,.9,(1,1,.22))
def dirt(): return earthy('Dirt',(.060,.033,.018),(.20,.115,.062),2.6,.9,.06)
def turf(): return earthy('Turf',(.018,.028,.012),(.050,.060,.022),2.2,.8,.05,attr='soil',c2=(.085,.045,.024))
def dry():
    """uncooked spaghetti"""
    return M_('DryPasta',(.86,.60,.20),.42,Subsurface_Weight=.15,Subsurface_Scale=.01)
def emitter(name,col,k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); return m
def fog(names,col,near,far,most=.93):
    """distance turns into mist. Cheap: no volumes"""
    for n in names:
        m=bpy.data.materials.get(n)
        if not m: continue
        t=m.node_tree; Nn,L=t.nodes,t.links; o=Nn['Material Output'].inputs[0]; src=o.links[0].from_socket; c=Nn.new('ShaderNodeCameraData'); r=Nn.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=near; r.inputs[2].default_value=far; r.inputs[4].default_value=most; L.new(c.outputs['View Distance'],r.inputs[0]); e=Nn.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); x=Nn.new('ShaderNodeMixShader'); L.new(r.outputs[0],x.inputs[0]); L.new(src,x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],o)
def sky(lo,hi,k=1.,top=.45):
    w=bpy.context.scene.world.node_tree; Nn,L=w.nodes,w.links; c=Nn.new('ShaderNodeTexCoord'); s=Nn.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=Nn.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=-.02; r.inputs[2].default_value=top; L.new(s.outputs[2],r.inputs[0]); x=Nn.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*lo,1); x.inputs[7].default_value=(*hi,1); L.new(x.outputs[2],Nn['Background'].inputs[0]); Nn['Background'].inputs[1].default_value=k
def sun(d,e,col,soft=.02): l=bpy.data.lights.new('SunR','SUN'); l.energy=e; l.color=col; l.angle=soft; o=link(bpy.data.objects.new('SunR',l)); o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler(); return o
def disc(at,r,m,to=(0,-1,0),n=64):
    o=mesh('disc',[(0,0,0)]+[(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),0) for i in range(n)],[(0,i+1,(i+1)%n+1) for i in range(n)],m,False); o.matrix_world=Tr(at)@V(to).to_track_quat('Z','Y').to_matrix().to_4x4(); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; return o
def moon(at,r):
    disc(at,r,emitter('Moon',(.80,.88,1.),2.6)); m=emitter('Halo',(.35,.48,.80),.5); t=m.node_tree; Nn,L=t.nodes,t.links; o=Nn['Material Output'].inputs[0]; e=o.links[0].from_socket; c=Nn.new('ShaderNodeTexCoord'); l=Nn.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(c.outputs['Object'],l.inputs[0]); q=Nn.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHERSTEP'; q.inputs[1].default_value=r*.9; q.inputs[2].default_value=r*3.4; q.inputs[3].default_value=.55; q.inputs[4].default_value=0.; L.new(l.outputs['Value'],q.inputs[0]); tr=Nn.new('ShaderNodeBsdfTransparent'); x=Nn.new('ShaderNodeMixShader'); L.new(q.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(e,x.inputs[2]); L.new(x.outputs[0],o); disc(V(at)+V((0,-.5,0)),r*3.4,m)
def stars(n=170,y=70,seed=2):
    r=random.Random(seed); v=[];f=[]
    for i in range(n): x,z,s=r.uniform(-60,60),r.uniform(2,48),r.uniform(.05,.13); k=len(v); v+=[(x-s,y,z),(x,y,z-s),(x+s,y,z),(x,y,z+s)]; f.append((k,k+1,k+2,k+3))
    o=mesh('stars',v,f,emitter('Star',(.8,.88,1.),1.6),False); o.visible_shadow=False
# ------------------------------------------------ bullets, ripe and otherwise
def bullet(ripe=True):
    """hangs from its stem at the origin, nose down, one unit long"""
    n_='BulletRipe' if ripe else 'BulletDry'; me=bpy.data.meshes.get(n_)
    if me: return me
    prof=[(0,0),(.150,0),(.165,.012),(.165,.035),(.140,.045),(.140,.060),(.158,.072),(.158,.30),(.158,.55),(.156,.575),(.135,.585),(.135,.60),(.134,.68),(.122,.77),(.098,.86),(.062,.94),(.026,.985),(0,1.)]
    if not ripe: prof=[p for a,b in zip(prof,prof[1:]) for p in(a,((a[0]+b[0])/2,(a[1]+b[1])/2))]+[prof[-1]]
    n=20 if ripe else 40; P=[];F=[]
    for r,z in prof:
        for j in range(n):
            a=2*pi*j/n; k=1.; x0=0; zz=z
            if not ripe:      # a raisin with a calibre
                k=.74*(1+.17*math.sin(a*6+3.*math.sin(z*5))*min(1,z*6+.3)+.10*math.sin(a*11+z*17)+.12*math.sin(z*21+a)); x0=.10*math.sin(z*2.6); zz=z*.80+.02*math.sin(a*3+z*8)
            P.append((x0+r*k*math.cos(a),r*k*math.sin(a),-zz-.05))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]
    me=bpy.data.meshes.new(n_); me.from_pydata(P,[],F); me.shade_smooth()
    A,B=(M_('RipeBrass',(.90,.58,.12),.24,.55,Emission_Strength=.55),M_('RipeLead',(.80,.25,.09),.26,.5,Emission_Strength=.45)) if ripe else (M_('DryBrass',(.30,.195,.095),.65,.35),M_('DryLead',(.13,.070,.048),.8,.2))
    for n_c,c_ in(('RipeBrass',(1.,.52,.06,1)),('RipeLead',(1.,.22,.05,1))):
        if n_c in bpy.data.materials: bpy.data.materials[n_c].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=c_
    st=M_('Stem',(.07,.11,.03) if ripe else (.06,.045,.03),.8); [me.materials.append(x) for x in(A,B,st)]
    for q in me.polygons: q.material_index=1 if q.center.z<-(.59 if ripe else .50) else 0
    b=__import__('bmesh').new(); b.from_mesh(me); c=len(b.verts); ring=[]
    for z in(.10,-.06): ring.append([b.verts.new((.022*math.cos(q*pi/3),.022*math.sin(q*pi/3),z)) for q in range(6)])
    for q in range(6): b.faces.new((ring[1][q],ring[1][(q+1)%6],ring[0][(q+1)%6],ring[0][q])).material_index=2
    b.to_mesh(me); b.free(); return me
def fruit(at,L,ripe,rng,parent=None):
    o=link(bpy.data.objects.new('fruit',bullet(ripe))); o.location=at; o.rotation_euler=(rng.uniform(-.22,.22),rng.uniform(-.22,.22),rng.uniform(0,6.28)); o.scale=(L*1.15,L*1.15,L); o.parent=parent; return o
# ------------------------------------------------ the tree
def resample(P,k):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],k); return np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1)
def grow(p,d,L,r,depth,rg,out,tips,wob=.20):
    """one branch and everything that grows on it"""
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d); n=9; P=[p.copy()]; D=[d.copy()]
    for i in range(n): d=d+rg.normal(0,wob,3)+np.array([0,0,.035]); d/=np.linalg.norm(d); p=p+d*L/n; P.append(p.copy()); D.append(d.copy())
    R=[r*(1-.62*i/n) for i in range(n+1)]; out.append((resample(P,12),np.interp(np.linspace(0,1,12),np.linspace(0,1,n+1),R)))
    if depth==0: tips+=[P[4],P[6],P[-1]]; return
    for i,q in enumerate(((.42,1),(.62,-1),(.82,1),(1.,-1))[:3 if depth>1 else 4]):
        k=int(q[0]*n); s=np.cross(D[k],rg.normal(size=3)); s/=np.linalg.norm(s)+1e-9; grow(P[k],D[k]*.72+s*.80,L*rg.uniform(.50,.66),R[k]*.66,depth-1,rg,out,tips)
def limbs(out,name,m,parent=None):
    v,f=S.tubes([a for a,_ in out],[b for _,b in out],9); o=mesh(name,v,f.tolist(),m,True,parent); return o
TB=V((0,0,1.10))
JL,JR=V((-.15,-.08,2.62)),V((-.05,-.08,2.30))
def tree(fr=None,T=None,key=None,arms=None,ripe=False,at=TB,size=.235,leaves=False,ripen=None,fat=1.35):
    """arms=(fl,fr): degrees each big limb is raised, functions of time. Returns every part"""
    rg=np.random.default_rng(11); rn=random.Random(5); at=V(at); OB=[]; root=link(bpy.data.objects.new('treeroot',None)); root.location=at
    k=22; P=[];R=[]
    for i in range(k): u=i/(k-1); P.append((.16*math.sin(u*5.)*u,.10*math.sin(u*4+1)*u,-.35+3.75*u)); R.append(.27*fat*(1-.45*u)+.40*math.exp(-u*11))
    n=26; v=[]
    for i,(p,r) in enumerate(zip(P,R)):
        u=i/(k-1)
        for j in range(n): a=2*pi*j/n; q=r*(1+.10*math.sin(a*5+u*7)+.06*math.sin(a*9-u*11)+.30*math.exp(-u*10)*math.sin(a*6)); v.append((p[0]+q*math.cos(a),p[1]+q*math.sin(a),p[2]))
    OB.append(mesh('trunk',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],bark(),True,root)); tp=P[-1]; F=[]
    def hang(tips,par,lo=0.):
        for q in tips:
            if rn.random()<.42: continue
            F.append(fruit(V(q),size*rn.uniform(.8,1.15),ripe,rn,par))
    out=[];tips=[]
    for d in((-.45,.25,1),(.40,-.10,1.),(.05,.5,.9)): grow(tp,d,1.45,.13,2,rg,out,tips)
    for j in range(5): a=2*pi*j/5+.4; grow((0.10*math.cos(a),.10*math.sin(a),-.05),(math.cos(a),math.sin(a),-.18),1.1,.13,0,rg,out,[])
    OB.append(limbs(out,'crown',bark(),root)); hang(tips,root); LV=[(p,root) for p in tips]
    for i,(J,dr,sg) in enumerate(((JL,(-1,-.16,.02),1),(JR,(1,-.16,.02),-1))):
        out=[];tips=[]; ra=np.random.default_rng(21+i); grow((0,0,0),dr,2.25,.165,2,ra,out,tips,.11); o=limbs(out,f'arm{i}',bark(),root); OB.append(o); hang(tips,o); LV+=[(p,o) for p in tips]; g=arms[i] if arms else (lambda t:28.)
        if fr is None: o.matrix_local=Tr(J)@Rot(math.radians(sg*g(0)),4,'Y')
        else:
            for f in fr: key(o,Tr(J)@Rot(math.radians(sg*g(T(f))),4,'Y'),f)
    if leaves:
        for par in {id(p):p for _,p in LV}.values():
            v=[];f=[]
            for q in [q for q,p in LV if p is par]:
                for _ in range(7):
                    c=V(q)+V((rn.gauss(0,.16),rn.gauss(0,.16),rn.gauss(.03,.12))); a=rn.uniform(0,6.28); d=V((math.cos(a),math.sin(a),rn.uniform(-.7,.3))).normalized(); s=d.cross(V((0,0,1))).normalized(); l=rn.uniform(.10,.17); k=len(v); v+=[tuple(c),tuple(c+d*l*.5+s*l*.22),tuple(c+d*l),tuple(c+d*l*.5-s*l*.22)]; f.append((k,k+1,k+2,k+3))
            OB.append(mesh('leaves',v,f,M_('LeafR',(.13,.24,.035),.5,Subsurface_Weight=.1),True,par))
    return OB,F
def twig(fr,T,key,hide,at,ripen=None,drop=None,only=None):
    """a close branch with nine bullets on it. ripen=second they fill out, one after another; drop=second one lets go"""
    rn=random.Random(8); P=[(at[0]-1.1+.20*i,at[1]+.05*math.sin(i*1.3),at[2]+.05*math.sin(i*.9)+.012*i) for i in range(12)]; tube(P,[.036-.0016*i for i in range(12)],bark(),12,'twig')
    for i in range(9):
        x=.14+.092*i+.02*rn.random(); q=V(resample(P,60)[int(x*59)])-V((0,0,.018)); L=.235*rn.uniform(.88,1.1); rot=Matrix.Rotation(rn.uniform(-.12,.12),4,'X')@Matrix.Rotation(rn.uniform(-.12,.12),4,'Y')@Matrix.Rotation(rn.uniform(0,6),4,'Z'); a=link(bpy.data.objects.new('fd',bullet(False))); hot=ripen is not None and only in(None,i); b=link(bpy.data.objects.new('fr',bullet(True))) if hot else None; t0=(ripen or 0)+.21*((i*4)%9)*(only is None)
        for f in fr:
            t=T(f); u=max(0,t-t0) if hot else 0.; sw=.05*math.sin(t*2.1+i); M=Tr(q)@Rot(sw+.25*math.exp(-u*5)*math.sin(u*22)*(u>0),4,'X')@rot
            if drop is not None and i==5 and t>drop: z=t-drop; M=Tr((0,0,-4.9*z*z))@M@Rot(z*3,4,'X')
            on=u>0; key(a,M,f,L*(1+.12*smooth((t-t0+.16)/.16)*hot)); hide(a,not on,f)
            if b: s=L*(1+.42*math.exp(-u*7)*math.cos(u*24)) if on else L; key(b,M,f,s*1.05); hide(b,on,f)
# ------------------------------------------------ the ground
PIT=(2.05,-1.75); HEAP=(4.25,-1.0)
def gz(x,y,pit=False):
    z=1.10*math.exp(-(x*x+y*y)/64)+.05*noise.noise(V((x*.5,y*.5,3)))
    if pit: z+=2.35*math.exp(-(((x-HEAP[0])**2+(y-HEAP[1])**2)/1.25)**1.15)*(1+.16*noise.noise(V((x*2,y*2,1)))+.10*noise.noise(V((x*5,y*5,2)))+.05*noise.noise(V((x*13,y*13,3))))
    return z
def ground(pit=False,c=(0,-1),big=46,n=150,grass=9000,tall=.20,flat=False,area=8.):
    h=(lambda x,y:.09*noise.noise(V((x*.45,y*.45,7)))) if flat else (lambda x,y:gz(x,y,pit)); u=np.linspace(-1,1,n); g=np.sign(u)*np.abs(u)**2.1*big; v=[];soil=[]; hr=.80
    for x in g:
        for y in g:
            X,Y=c[0]+x,c[1]+y; z=h(X,Y); s=0
            if pit: d=math.hypot(X-PIT[0],Y-PIT[1])/(hr*(1+.10*math.sin(3*math.atan2(Y-PIT[1],X-PIT[0])))); z-=2.2*smooth((1.12-d)/.24); s=max(smooth((1.6-d)/.5),smooth((z-h(X,Y)*0-gz(X,Y)-.05)/.15))
            v.append((X,Y,z)); soil.append(s)
    o=mesh('ground',v,[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)],turf()); a=o.data.attributes.new('soil','FLOAT','POINT'); a.data.foreach_set('value',np.array(soil,np.float32))
    r=random.Random(3); P=[];F=[]
    for i in range(grass):
        x,y=c[0]+r.gauss(0,area),c[1]+r.gauss(0,area*.8)
        if pit and (math.hypot(x-PIT[0],y-PIT[1])<1.15 or math.hypot(x-HEAP[0],y-HEAP[1])<1.6): continue
        z=h(x,y); a=r.uniform(0,6.28); w=.011; l=tall*r.uniform(.5,1.4); b=r.uniform(.1,.5)*l; k=len(P); P+=[(x-w*math.cos(a),y-w*math.sin(a),z-.01),(x+w*math.cos(a),y+w*math.sin(a),z-.01),(x+b*math.sin(a)*.4+w*.6*math.cos(a),y+b*math.cos(a)*.4,z+l*.6),(x+b*math.sin(a),y+b*math.cos(a),z+l)]; F+=[(k,k+1,k+2),(k,k+2,k+3)]
    mesh('grass',P,F,M_('Grass',(.045,.075,.020),.7),False)
    if pit:
        for i in range(260): a=r.uniform(0,6.28); q=r.uniform(.1,1.75); x,y=HEAP[0]+q*math.cos(a),HEAP[1]+q*math.sin(a); o=FD.obj(FD.blob(i%8+20,r.uniform(.02,.085),dirt(),squash=.8,sub=2,amp=.35),'clod'); o.location=(x,y,gz(x,y,True)+.005); o.rotation_euler=(r.random()*6,r.random()*6,0)
    return h
def nightlight(): sun((-.35,.85,.62),2.6,(.55,.70,1.)); sky((.050,.085,.155),(.006,.010,.030),1.)
NF=(.050,.085,.155)
def hill(shot,W,fr,T,TICK,key,hide):
    day=W.get('day'); ground(W.get('pit',False),W.get('c',(0,-1))); TH={}
    if day: sky((1.05,.50,.22),(.20,.32,.58),.75,.40); sun((-.75,-.62,.34),4.2,(1.,.66,.38)); fg=(.79,.375,.165)
    else: nightlight(); moon((6.5,60,17.5),5.2); stars(); fg=NF
    if W.get('tree',1): OB,F=tree(fr,T,key,W.get('arms'),ripe=bool(day),leaves=bool(day)); TH['tree']=OB+F
    if 'twig' in W: twig(fr,T,key,hide,**W['twig'])
    rn=random.Random(4)          # the wood it hides behind
    for i in range(34): x=rn.uniform(-34,34); y=rn.uniform(15,34); h=rn.uniform(7,12); tube([(x+.2*math.sin(j+i),y,gz(x,y)-.2+h*j/6) for j in range(7)],[rn.uniform(.16,.3)*(1-.6*j/6) for j in range(7)],bark(),8)
    fog(['Turf','Grass','Bark'],fg,12,40,1.); return TH
def woods(shot,W,fr,T,TICK,key,hide):
    h=ground(False,(0,1.),40,130,9000,.17,True,6.); rn=random.Random(W.get('seed',6)); nightlight(); moon((-9,60,16),4.6)
    def trunk(x,y,r,hh=9.):
        k=16; n=20; ph=rn.uniform(0,6); v=[]
        for i in range(k):
            u=i/(k-1); q=r*(1-.45*u)+r*1.0*math.exp(-u*24); cx=x+.18*math.sin(u*3+ph)*u; cy=y+.15*math.cos(u*4+ph)*u
            for j in range(n): a=2*pi*j/n; e=q*(1+.10*math.sin(a*5+ph+u*9)+.05*math.sin(a*8-u*17)); v.append((cx+e*math.cos(a),cy+e*math.sin(a),h(x,y)-.1+hh*u*u*.6+hh*u*.4))
        mesh('trunk',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],bark())
    for x,y,r in W.get('trunks',[]): trunk(x,y,r)
    for i in range(W.get('n',58)):
        x,y=rn.uniform(-17,17),rn.uniform(2.2,22); trunk(x,y,rn.uniform(.13,.34),rn.uniform(7,11))
    out=[]
    for i in range(26): x,y,z=rn.uniform(-9,9),rn.uniform(2.5,10),rn.uniform(1.6,4.6); a=rn.uniform(0,6.28); grow((x,y,z),(math.cos(a),math.sin(a)*.3,.4),1.6,.05,1,np.random.default_rng(i),out,[])
    limbs(out,'boughs',bark())
    if 'sapling' in W:            # a very small tree
        x,y=W['sapling']; z=h(x,y); tube([(x,y,z-.05),(x+.01,y,z+.18),(x-.01,y,z+.36),(x+.015,y,z+.52)],[.014,.011,.008,.004],bark(),8); rl=random.Random(3); lv=M_('LeafS',(.16,.34,.05),.5,Subsurface_Weight=.1)
        for i in range(11):
            a=i*2.4; u=.20+.32*i/10; c=V((x,y,z+u)); d=V((math.cos(a),math.sin(a),rl.uniform(.1,.5))).normalized(); sd=d.cross(V((0,0,1))).normalized(); l=rl.uniform(.09,.14); mesh('leafs',[tuple(c),tuple(c+d*l*.5+sd*l*.25),tuple(c+d*l),tuple(c+d*l*.5-sd*l*.25)],[(0,1,2,3)],lv,False)
    for x,y,s in W.get('ferns',[(-1.6,1.3,1.),(2.4,1.7,1.2),(3.7,.9,.9),(-3.1,2.,1.1)]): base.put('fern_02',(x,y,h(x,y)),rn.uniform(0,360),s*1.5)
    fog(['Turf','Grass','Bark'],NF,5,22,1.); return {}
# ------------------------------------------------ under the ground
def stick(a,b,n,rg,bend=.05):
    """a root made of dry spaghetti: straight, then a corner, then straight"""
    a,b=np.array(a,float),np.array(b,float); k=[0]+sorted(rg.uniform(.12,.9,n))+[1]; P=[a+(b-a)*u+(rg.normal(0,bend,3) if 0<u<1 else 0) for u in k]; o=[]
    for p,q in zip(P,P[1:]): o+=[p,p+(q-p)*.04,p+(q-p)*.5,p+(q-p)*.96]
    return resample(o+[P[-1]],22)
SHX,SHZ=(1.55,3.05),-6.0
def cutaway(shot,W,fr,T,TICK,key,hide):
    nightlight(); moon((-7,60,15.5),5.); stars(); D=dirt(); rg=np.random.default_rng(5); rn=random.Random(9); a,b=SHX; m=earthy('Section',(.060,.031,.016),(.185,.100,.050),1.5,.9,.07)
    def slab(x0,x1,z0,z1,y=0.,n=46):      # a rough cut face
        nx=max(3,int((x1-x0)*7)); nz=max(3,int((z1-z0)*7)); v=[]
        for i in range(nx+1):
            for j in range(nz+1): x=x0+(x1-x0)*i/nx; z=z0+(z1-z0)*j/nz; e=min(1,8*min(i/nx,1-i/nx)+.0); v.append((x,y+.10*noise.noise(V((x*1.3,z*1.3,y)))+.03*noise.noise(V((x*5,z*5,2))),z+(.05*noise.noise(V((x,0,0))) if j==nz else 0)))
        mesh('section',v,[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)],m)
    slab(-14,a,-15,0); slab(b,14,-15,0); slab(a-.1,b+.1,-15,SHZ); slab(a-.6,b+.6,SHZ-.4,.0,1.5)
    for x in(a,b): v=[(x+.06*noise.noise(V((y*3,z*1.5,x))),y,z) for y in np.linspace(-.02,1.6,7) for z in np.linspace(SHZ-.2,.0,40)]; mesh('side',v,[(i*40+j,(i+1)*40+j,(i+1)*40+j+1,i*40+j+1) for i in range(6) for j in range(39)],m)
    box((a-.1,-.02,SHZ-.3),(b+.1,1.6,SHZ),m); box((-14,0,-.10),(a,1.5,-.0),turf()); box((b,0,-.10),(14,1.5,-.0),turf()); box((-60,1.5,-.1),(60,60,0),turf()); fog(['Turf'],NF,12,40,1.)
    P=[];F=[]
    for i in range(2600):
        x=rn.uniform(-12,12); y=rn.uniform(-.03,.9)
        if a-.05<x<b+.05 : continue
        k=len(P); l=rn.uniform(.08,.26); P+=[(x-.012,y,-.02),(x+.012,y,-.02),(x+rn.uniform(-.06,.06),y-.03,l)]; F.append((k,k+1,k+2))
    mesh('grass',P,F,M_('Grass',(.045,.075,.020),.7),False); st=earthy('Stone',(.09,.080,.070),(.22,.20,.18),6.,.5,.02)
    for i in range(46):
        x,z=rn.uniform(-8,8),rn.uniform(-12,-.5)
        if a-.4<x<b+.4 and z>SHZ-.4: continue
        o=FD.obj(FD.blob(i%9,rn.uniform(.06,.26),st,squash=.8,sub=3,amp=.3),'stone'); o.location=(x,.03,z); o.rotation_euler=(rn.random()*3,rn.random()*3,0)
    tree(at=(0,.75,0.)); R=[];Q=[]
    for i in range(46):
        x=rg.normal(0,.22); xm=rg.uniform(-3.6,1.2); zm=rg.uniform(-3.2,-1.2); xe=-.9+rg.normal(0,.8); p=np.concatenate([stick((x,-.03,-.0),(xm,-.05,zm),1,rg,.07)[:-1],stick((xm,-.05,zm),(xm*.55-.45,-.05,-7.2+rg.uniform(-.6,.6)),3,rg,.13)[:-1],stick((xm*.55-.45,-.05,-7.2),(xe,-.05,-14.8),2,rg,.10)]); p[:,1]=np.minimum(p[:,1],-.02); R.append(resample(p,60)); Q.append(np.linspace(.055,.026,60)*rg.uniform(.7,1.2))
    v,f=S.tubes(R,Q,7); mesh('roots',v,f.tolist(),dry()); w=[(r[:16],q[:16]*1.45) for r,q in zip(R,Q)]; [q.__setitem__(slice(None),q*np.linspace(1,.55,16)) for _,q in w]; limbs(w,'skin',bark())
    for i in range(7): z=SHZ+.7+.75*i; p=stick((a-.1,.25+.12*(i%3),z+.3),(b+.1,.5,z-.2),1,rg,.05); tube(p,.022,dry(),7)
    heap=FD.obj(FD.blob(3,1.,D,squash=.75,sub=5,amp=.25),'heap'); heap.location=(4.6,1.2,.1); heap.scale=(1.35,1.,1.9)
    for x,z,e in((-3.,-3.,60),(1.,-7.5,95),(-1.,-11.,95)): G.area((x,-6.,z+2.2),(x,0,z),2.6,e,(1.,.80,.60))
    return {}
def tunnel(shot,W,fr,T,TICK,key,hide):
    """the end of the hole: raw earth and a great deal of dry spaghetti"""
    sky((.01,.01,.012),(.01,.01,.012),.3); m=dirt(); rg=np.random.default_rng(W.get('seed',3))
    def wall(o,u,v_,nu=70,nv=46,amp=.16):
        o,u,v_=V(o),V(u),V(v_); nr=u.cross(v_).normalized(); P=[tuple(o+u*(i/nu)+v_*(j/nv)+nr*(amp*noise.noise((o+u*(i/nu)+v_*(j/nv))*1.7)+.05*noise.noise((o+u*(i/nu)+v_*(j/nv))*6))) for i in range(nu+1) for j in range(nv+1)]; mesh('wall',P,[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)],m)
    wall((-2.4,1.15,-.1),(4.8,0,0),(0,0,3.2)); wall((-1.75,-3,-.1),(0,4.4,0),(0,0,3.2)); wall((1.75,-3,-.1),(0,4.4,0),(0,0,3.2)); wall((-2.4,-3.2,0),(4.8,0,0),(0,4.6,0),amp=.06); R=[]
    for i in range(W.get('n',64)):
        x=rg.uniform(-1.6,1.6); y=rg.uniform(.45,1.05) if i%4 else rg.uniform(-.2,.3)
        if y<.42 and abs(x)<.62: x=math.copysign(rg.uniform(.75,1.5),x)
        R.append(stick((x,y,3.1),(x+rg.normal(0,.22),y+rg.normal(0,.05),-.1),2,rg,.06))
    if W.get('lying'): R+=[stick((-1.2,-1.42+.05*i*i-.02*i,.035),(1.2,-1.42+.13*i,.035),2,rg,.012) for i in range(5)]
    v,f=S.tubes(R,[np.full(22,.024 if W.get('lying') else rg.uniform(.008,.015)) for _ in R],10 if W.get('lying') else 7); mesh('roots',v,f.tolist(),dry()); return {}
def snapper(A,t0,x,fr,T,TICK):
    """one root in front of him; his fist closes on it and at t0 it breaks"""
    a=A['s']; sk=ME.Skin((2,14),.0125,dry(),8); g0=a.grip('Right',t0-.02).translation.copy(); top=V((g0.x+.02,g0.y+.01,3.1)); end=V((g0.x-.03,g0.y,-.1)); br=g0+V((0,0,.12)); rn=random.Random(2); C=[]
    for i in range(12): o=link(bpy.data.objects.new('runner_crumb',FD.blob(i%5,.009*rn.uniform(.5,1.4),dry(),squash=.8,sub=2,amp=.3))); C.append((o,V((rn.gauss(0,.5),rn.gauss(-.4,.4),rn.uniform(.2,1.4)))))
    class K:
        def tick(s,t):
            g=a.grip('Right',t); c=g.translation; ln=lambda p,q:[tuple(p.lerp(q,i/13)) for i in range(14)]
            if t<t0: b=c+V((0,0,.12)); bow=.0; sk.put([ln(top,b),ln(b,end)])
            else: d=(g.to_3x3().col[2]).normalized(); sk.put([ln(top,br+V((.02*math.exp(-(t-t0)*6)*math.sin((t-t0)*50),0,.015))),ln(c+d*.13,c-d*.24)])
            for o,v in C: u=t-t0; o.hide_render=u<0; o.location=br+v*max(0,u)-V((0,0,4.9*u*u)) if br.z-4.9*u*u+v.z*u>.02 else V((br.x+v.x*.5,br.y+v.y*.5,.015))
    TICK.append(K())
# ------------------------------------------------ the source
PR,PT,PB=4.0,.72,-3.1       # radius, rim, bottom
def pot():
    """a flower pot. A large one"""
    c=earthy('Terracotta',(.20,.050,.018),(.33,.095,.038),2.2,.25,.02,.8); L=[lathe([(0,PB-.10),(PR-.9,PB-.10),(PR-.30,PT-.55),(PR+.02,PT-.55),(PR+.14,PT+.02),(PR+.10,PT+.09),(PR-.10,PT+.09),(PR-.14,PT+.02),(PR-.20,PT-.50),(PR-.45,PT-.62),(PR-.95,PB+.05),(0,PB+.03)],c,96,'pot',cap=False)]
    m=earthy('Crust',(.030,.018,.012),(.30,.22,.13),1.4,1.,.05); n=mesh('crust',[(0,0,PB+.07)]+[((PR-.98)*k/8*math.cos(2*pi*i/60),(PR-.98)*k/8*math.sin(2*pi*i/60),PB+.07+.04*noise.noise(V((k*.7*math.cos(2*pi*i/60),k*.7*math.sin(2*pi*i/60),4)))) for k in range(1,9) for i in range(60)],[(0,1+i,1+(i+1)%60) for i in range(60)]+[(1+(k-1)*60+i,1+k*60+i,1+k*60+(i+1)%60,1+(k-1)*60+(i+1)%60) for k in range(1,8) for i in range(60)],m); return L+[n]
HX=(-3.1,.7)       # nothing hangs between him and the far side of the pot
ROTA=['WATERING ROTA','','MON   SHRIMP','TUE   SHRIMP','WED   SHRIMP','THU   SHRIMP','FRI   SHRIMP','SAT   SHRIMP','SUN   SHRIMP','','LAST WATERED','10 YEARS AGO']
def rota(at,turn):
    w=earthy('SignWood',(.13,.070,.034),(.27,.155,.078),9.,.4,.01,.75,(1,1,9)); L=[prim('box',V((0,0,1.62)),(1.02,.05,1.36),w,bevel=.012)]+[prim('box',V((x,.05,.75)),(.08,.07,1.9),w,bevel=.01) for x in(-.40,.40)]; p=M_('SignPaint',(.86,.80,.64),.7); r=M_('SignRed',(1.,.62,.05),.6); z=2.20
    for i,s in enumerate(ROTA):
        if not s: z-=.045; continue
        big=.098 if i==0 else .080; o=SP.text(s,(0,-.029,z),big,r if i>8 else p,(90,0,0),.001,'Bold'); L.append(o); z-=.108 if i else .13
    M=Tr(at)@Rot(math.radians(turn),4,'Z'); bpy.context.view_layer.update()
    for o in L: o.matrix_world=M@o.matrix_world
def steam(fr,T,S,n=6):
    """soft steam: each entry (start, x, y, z, size) sends up n see-through wisps, one after another"""
    rn=random.Random(8)
    for j,(b_,x,y,z,s) in enumerate(S):
        for i in range(n):
            o=link(bpy.data.objects.new('Steam',FD.blob(j*7+i+3,1.,bpy.data.materials.new(f'Steam{j}_{i}'),squash=1.,sub=4,amp=.45))); o.visible_shadow=False; m=o.data.materials[0]; m.use_nodes=True; t=m.node_tree; N_,L=t.nodes,t.links; p=N_['Principled BSDF']; p.inputs['Base Color'].default_value=(.86,.88,.90,1); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0
            w=N_.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; g=N_.new('ShaderNodeNewGeometry'); a=N_.new('ShaderNodeMapRange'); a.interpolation_type='SMOOTHSTEP'; a.inputs[1].default_value=.95; a.inputs[2].default_value=.05; L.new(w.outputs['Facing'],a.inputs[0]); f1=N_.new('ShaderNodeMath'); f1.operation='SUBTRACT'; f1.inputs[0].default_value=1; L.new(g.outputs['Backfacing'],f1.inputs[1])
            nz=N_.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6/s; nz.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],nz.inputs[0]); r=N_.new('ShaderNodeMapRange'); r.inputs[1].default_value=.32; r.inputs[2].default_value=.66; L.new(nz.outputs[0],r.inputs[0]); q=a.outputs[0]
            for k in(f1.outputs[0],r.outputs[0]): u=N_.new('ShaderNodeMath'); u.operation='MULTIPLY'; L.new(q,u.inputs[0]); L.new(k,u.inputs[1]); q=u.outputs[0]
            v=N_.new('ShaderNodeMath'); v.operation='MULTIPLY'; L.new(q,v.inputs[0]); L.new(v.outputs[0],p.inputs['Alpha']); t0=b_+i*.22+rn.uniform(0,.15); dx,dy=rn.gauss(0,.45)*s,rn.gauss(0,.45)*s; life=rn.uniform(1.8,2.6); R=rn.uniform(.38,.62)*s; sp=rn.uniform(.7,1.1)*s
            for f in fr:
                e=T(f)-t0; c=min(1,max(0,e/life)); o.hide_render=not 0<e<life; o.location=(x+dx*(1+.5*c)+.12*s*math.sin(e*1.7+i),y+dy*(1+.5*c),z+sp*max(0,e)); k=R*(.45+1.0*c); o.scale=(k,k,k*(1.15+.5*c)); v.inputs[1].default_value=.42*min(1,max(0,e)/.35)*(1-c)**1.1
                for h in('location','scale','hide_render'): o.keyframe_insert(h,frame=f)
                v.inputs[1].keyframe_insert('default_value',frame=f)
def cave(shot,W,fr,T,TICK,key,hide):
    sky((.05,.045,.05),(.05,.045,.05),.6); D=dirt(); rg=np.random.default_rng(8); hot=W.get('hot',1.)
    n=120; k=16; v=[]
    for i in range(k):
        r=PR+.32+(14-PR)*(i/(k-1))**1.5
        for j in range(n): a=2*pi*j/n; x,y=r*math.cos(a),r*math.sin(a); v.append((x,y,.10*noise.noise(V((x*.8,y*.8,1)))*min(1,i/3)))
    v+=[((PR+.36)*math.cos(2*pi*j/n),(PR+.36)*math.sin(2*pi*j/n),-4.5) for j in range(n)]; c=(k)*n; mesh('floor',v,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k-1) for j in range(n)]+[(c+j,j,(j+1)%n,c+(j+1)%n) for j in range(n)],D)
    v=[]; nk=26
    for i in range(nk):
        q=i/(nk-1)*pi/2
        for j in range(n): a=2*pi*j/n; d=V((math.cos(a)*math.cos(q),math.sin(a)*math.cos(q),.82*math.sin(q))); r=13.4*(1+.13*noise.noise(d*3.1)+.05*noise.noise(d*9)); v.append(tuple(d*r-V((0,0,.3))))
    mesh('vault',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(nk-1) for j in range(n)],D); PO=pot(); rt=W.get('rattle')
    if rt:
        class Rattle:
            def tick(s,t):
                k=math.exp(-(t%.62)*7)*rt(t)
                for o in PO: o.location=(.035*k*math.sin(t*88),.03*k*math.sin(t*97),.05*k*abs(math.sin(t*61))); o.rotation_euler=(.006*k*math.sin(t*70),.006*k*math.sin(t*83),0)
        TICK.append(Rattle())
    P=[];Qv=[]; m=0
    while len(P)<W.get('n',300):
        a=rg.uniform(0,6.28); r=2.7*rg.random()**.5; e=np.array([r*math.cos(a),r*math.sin(a),PB+.1]); q=e*np.array([1.35,1.35,0])+np.array([rg.normal(0,.5),rg.normal(0,.5),9.7])
        x=(e+q)/2
        if W.get('gap',1) and (HX[0]<x[0]<HX[1] and x[1]<2.4 or HX[0]<e[0]<HX[1] and e[1]<2.4): continue
        P.append(stick(q,e,2,rg,.10)); u=np.linspace(0,1,22); ph=rg.uniform(0,6.28); am=rg.uniform(.14,.34); Qv.append(np.stack([am*np.sin(u*13+ph)*u,am*np.cos(u*11+ph)*u,0*u],1)); m+=1
    for x,y in W.get('front',[]): P.append(stick((x,y,9),(x+rg.normal(0,.15),y+.1,PB+.1),2,rg,.04)); u=np.linspace(0,1,22); ph=rg.uniform(0,6.28); Qv.append(np.stack([.10*np.sin(u*17+ph)*u,.10*np.cos(u*15+ph)*u,0*u],1))
    P,Qv=np.array(P),np.array(Qv); soft=W.get('soft'); sk=ME.Skin(P.shape[:2],.034,dry() if not soft or soft[0]>-1 else spag.pasta(),6)
    class Roots:
        def tick(s,t):
            if not soft: 
                if not getattr(s,'d',0): sk.put(P); s.d=1
                return
            u=smooth((t-soft[0])/soft[1]); w=np.linspace(0,1,22)[None,:,None]; k=np.clip(u*2.2-(1-w)*1.2,0,1); sk.put(P+Qv*k*(1+.25*math.sin(t*5))+k*np.stack([.05*np.sin(t*4+P[:,:,0]*3),.05*np.cos(t*3.4+P[:,:,1]*3),0*P[:,:,0]],-1))
    TICK.append(Roots()); rn=random.Random(1)
    N.spot((-4.5,3.,8.2),(0,-1,0),5200,85,(.78,.86,1.),.5,.8); G.area((0,-1.,3.5),(0,0,PB),2.4,110,(1.,.78,.55)); G.area((5.5,-6.5,5.5),(0,0,1.5),3.,620,(1.,.86,.68)); 0
    if 'water' in W:
        lv=W['water']; wm=M_('PotWater',(.30,.36,.34),.06,Coat_Weight=1.); t=wm.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=2.2; g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],nz.inputs[0]); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.18; t.links.new(nz.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); o=mesh('water',[(0,0,0)]+[((PR-.09)*math.cos(2*pi*i/72),(PR-.09)*math.sin(2*pi*i/72),0) for i in range(72)],[(0,1+i,1+(i+1)%72) for i in range(72)],wm); wi=nz.inputs['W']
        for f in fr: o.location=(0,0,lv(T(f))); o.keyframe_insert('location',frame=f); wi.default_value=T(f)*2.6; wi.keyframe_insert('default_value',frame=f)
        B=[(link(bpy.data.objects.new('runner_bub',FD.blob(3,1.,M_('Bubble',(.62,.70,.68),.05,Coat_Weight=1.),squash=.9,sub=3,amp=.05))),rn.uniform(0,6.28),3.6*rn.random()**.5,rn.uniform(.35,.7),rn.random(),rn.uniform(.10,.30)) for _ in range(70)]
        class Bub:
            def tick(s,t):
                for o,a,r,p,h,k in B: u=((t/p+h)%1); q=k*math.sin(pi*min(1,u*1.05))**.6 if u<.95 else 0; o.hide_render=q<.01 or t<W.get('boil',0)+h; o.scale=(q,q,q); c=a+int(t/p+h)*2.4; o.location=(r*math.cos(c),r*math.sin(c),lv(t)+q*.1)
        TICK.append(Bub())
    W.get('steam') and steam(fr,T,W['steam'])
    return {}
# ------------------------------------------------ the box of bullets
def desk(shot,W,fr,T,TICK,key,hide):
    N.office(False,False); z=N.DT; N.lamp((-.34,.62,z)); rn=random.Random(3); c=M_('AmmoCard',(.52,.055,.030),.62); cr=M_('AmmoCream',(.86,.78,.58),.7); ink=M_('AmmoInk',(.05,.025,.015),.7); L=[prim('box',V((0,0,.095)),(.30,.10,.19),c,bevel=.004),prim('box',V((0,-.0505,.054)),(.284,.0012,.082),cr,bevel=0)]
    for s,h,sz,m,f in(('TREE-RIPENED',.170,.0235,cr,'Bold'),('BULLETS',.127,.050,cr,'Black'),('PICKED FRESH FROM',.083,.0135,ink,'Medium'),('THE BULLET TREE',.062,.0225,ink,'ExtraBold'),('1 ORCHARD ROAD',.036,.0225,ink,'ExtraBold')): L.append(SP.text(s,(0,-.0518,h),sz,m,(90,0,0),.0002,f))
    M=Tr((.02,.42,z))@Rot(.10,4,'Z'); bpy.context.view_layer.update()
    for o in L: o.matrix_world=M@o.matrix_world
    for i,(x,y) in enumerate(((.24,.36),(.29,.45),(-.20,.33),(.21,.28))): o=link(bpy.data.objects.new('fd',bullet(False))); o.matrix_world=Tr((x,y,z+.010))@Rot(rn.uniform(0,6),4,'Z')@Rot(pi/2,4,'X')@Matrix.Scale(.072,4)
    return {}
PLACES=dict(hill=hill,woods=woods,cut=cutaway,tunnel=tunnel,cave=cave,desk=desk)
# ------------------------------------------------ things in his hands
def shovel():
    w=M_('ShovelWood',(.34,.19,.085),.6); s=M_('ShovelSteel',(.33,.33,.34),.38,1.); L=[tube([(0,0,-.55),(0,0,.42)],.0165,w,12),tube([(-.065,0,.44),(.065,0,.44)],.015,w,10),tube([(-.055,0,.44),(0,0,.36),(.055,0,.44)],.009,s,8)]; n,k=9,10; v=[]
    for i in range(k):
        u=i/(k-1); wd=.115*(1-.0*u)*(1 if u<.6 else math.sqrt(max(.02,1-((u-.6)/.41)**2)))
        for j in range(n): q=2*j/(n-1)-1; v.append((q*wd,.030*(1-q*q)*(1-u*.5)-.02-.035*u*u,-.53-.32*u))
    b=mesh('blade',v,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)],s); t=b.modifiers.new('t','SOLIDIFY'); t.thickness=.004; e=link(bpy.data.objects.new('shovel',None))
    for o in L+[b]: o.parent=e
    return e
def digpose(at,z,yaw,rate=1.05):
    """matrix of the shovel in time: stab, lift, throw over the shoulder"""
    W=Tr((*at,z))@Rot(math.radians(yaw),4,'Z')
    def go(t):
        u=(t*rate)%1; K=[[0,(.10,-.42,.62,-.30)],[.22,(.10,-.42,.40,-.35)],[.34,(.10,-.42,.40,-.05)],[.60,(.02,-.34,1.20,1.55)],[.74,(.02,-.30,1.22,1.75)],[1.,(.10,-.42,.62,-.30)]]; x,y,h,a=curve(K,u); return W@Tr((x,y,h+.25))@Rot(a,4,'X')@Rot(.18,4,'Y')
    return go
def digging(at,z,yaw,rate=1.05):
    Mx=digpose(at,z,yaw,rate); Wd=Rot(math.radians(yaw),3,'Z')
    def go(t,a):
        M=Mx(t); B=M.to_3x3()@V((0,0,1)); fw=Wd@V((0,-1,0)); o={}
        for nm,h,s in(('Right',.30,1),('Left',-.12,-1)):
            O=M@V((0,0,h)); d=(fw-B*fw.dot(B)); d=(d if d.length>.15 else M.to_3x3()@V((0,-1,0))).normalized(); n=(B.cross(d) if s>0 else d.cross(B)); o[nm]=dict(at=O-(d*.083+n*.030),dir=d,palm=n,grip=62,pole=Wd@V((-s*.8,.2,-.8)))
        return o
    go.M=Mx; go.rate=rate; return go
class Clods:
    """earth leaving a hole"""
    def __init__(s,src,rate,dirn,n=90,floor=0.,spread=1.,off=.62,k=1.):
        r=random.Random(3); s.p=[]; s.f=floor
        for i in range(n):
            b=(i//11)/rate+off/rate+r.uniform(-.03,.05)-1/rate*1; v=V(dirn)*r.uniform(.75,1.2)+V((r.gauss(0,.4),r.gauss(0,.35),r.gauss(0,.4)))*spread; o=link(bpy.data.objects.new('runner_clod',FD.blob(i%8+20,r.uniform(.020,.062)*k,dirt(),squash=.8,sub=2,amp=.35))); s.p.append((o,b,V(src)+V((r.gauss(0,.08),r.gauss(0,.08),0)),v,r.uniform(3,9)))
    def tick(s,t):
        for o,b,p,v,w in s.p:
            u=t-b; q=p+v*max(0,u)-V((0,0,4.9*u*u)); o.hide_render=u<0 or q.z<s.f; o.location=q; o.rotation_euler=(w*u,w*.7*u,0)
def lantern():
    b=M_('LanternTin',(.07,.075,.08),.45,.8); g=emitter('LanternGlow',(1.,.62,.22),9.); L=[lathe([(0,0),(.075,0),(.080,.015),(.080,.045),(.055,.060)],b,24),lathe([(.030,.062),(.042,.090),(.040,.14),(.026,.165)],g,20),lathe([(.055,.180),(.062,.19),(.040,.225),(.018,.245),(0,.247)],b,24)]+[tube([(.060*math.cos(a),.060*math.sin(a),.05),(.068*math.cos(a),.068*math.sin(a),.12),(.056*math.cos(a),.056*math.sin(a),.185)],.004,b,6) for a in(0,pi/2,pi,3*pi/2)]+[tube([(.07*math.cos(a),0,.19+.13*math.sin(a)) for a in np.linspace(0,pi,14)],.0035,b,6)]; e=link(bpy.data.objects.new('lantern',None))
    for o in L: o.parent=e; o.visible_shadow=False
    return e
def can():
    m=M_('CanTin',(.42,.47,.47),.34,1.); L=[lathe([(0,0),(.095,0),(.098,.01),(.090,.18),(.094,.19),(.086,.188),(.082,.02),(0,.02)],m,28,cap=False),tube([(0,-.085,.045),(0,-.17,.10),(0,-.27,.215)],[.022,.016,.013],m,12),lathe([(.012,-.02),(.034,.012),(0,.016)],m,18,cap=False),tube([(0,.085*math.cos(a)+.02,.17+.12*math.sin(a)) for a in np.linspace(.1,pi-.1,14)],.0085,m,8)]; L[2].matrix_world=Tr((0,-.278,.224))@V((0,-.10,.115)).to_track_quat('Z','Y').to_matrix().to_4x4(); bpy.context.view_layer.update(); e=link(bpy.data.objects.new('can',None))
    for o in L: o.parent=e
    return e
def props(shot,A,fr,T,TICK,key,hide):
    a=A.get('s'); d=shot.get('hero',{})
    if 'dig' in shot:
        k=shot['dig']; o=shovel(); M=d['hands'].M
        for f in fr: key(o,M(T(f)),f)
        TICK.append(Clods(k['src'],d['hands'].rate,k['v'],k.get('n',90),k.get('floor',0),k=k.get('k',1.)))
    for k in shot.get('lantern',[]):
        o=lantern(); o.location=k['at']; o.scale=(k.get('s',1.),)*3; N.point(V(k['at'])+V(k.get('off',(0,-.06,.16))),k['w'],(1.,.60,.26),.05)
    if 'snap' in shot: snapper(A,shot['snap'],0,fr,T,TICK)
    if 'hold' in shot:            # a bullet between finger and thumb
        k=shot['hold']; o=link(bpy.data.objects.new('held',bullet(k.get('ripe',False))))
        for f in fr:
            t=T(f); g=a.grip('Right',t); M=Tr(g.translation+V(k.get('off',(0,0,.0))))@Rot(k.get('rx',.35),4,'X')@Rot(k.get('ry',0.),4,'Y')@Rot(pi,4,'X')@Tr((0,0,.0))
            if 'fall' in k and t<k['fall']: u=k['fall']-t; M=Tr((0,0,3.2*u+1.5*u*u))@M@Rot(u*9,4,'X')
            key(o,M,f,k.get('L',.085))
    if 'tick' in shot:            # one that falls on the ground and is not worth picking up
        t0,p,L,ripe=shot['tick']; o=link(bpy.data.objects.new('held',bullet(ripe)))
        for f in fr:
            t=T(f); u=max(0,t-t0); h=.55; tl=math.sqrt(2*h/9.8); z=h-4.9*u*u if u<tl else .085*abs(math.sin((u-tl)*13))*math.exp(-(u-tl)*6); w=smooth((u-tl*.6)/.55); key(o,Tr(V(p)+V((.05*min(u,.8),0,z+.13*L)))@Rot(.5+1.1*w,4,'Z')@Rot((1-w)*5+pi/2,4,'X')@Rot(w*2.2,4,'Z')@Tr((0,0,.5*L)),f,L); hide(o,t>=t0,f)
    if 'pour' in shot:
        k=shot['pour']; o=can(); sk=ME.Skin((3,20),.0045,M_('PourWater',(.55,.72,.80),.05,Coat_Weight=1.),6)
        def cm(t): g=a.grip('Right',t).translation; yw=math.radians(d['yaw']); u=smooth((t-k[0])/.35)*(1-smooth((t-k[1])/.35)); return Tr(g)@Rot(yw,4,'Z')@Rot(.05+.95*u,4,'X')@Tr((0,-.02,-.29))
        for f in fr: key(o,cm(T(f)),f)
        class Pour:
            def tick(s,t):
                if not k[0]+.25<t<k[1]+.10: sk.put(None); return
                M=cm(t); p=M@V((0,-.285,.232)); q=(M.to_3x3()@V((0,-.10,.115))).normalized()*.75; e=min(1.,(t-k[0]-.25)/.9); P=[]
                for i in range(3):
                    r=[]
                    for j in range(20): u=.92*e*j/19; r.append(tuple(p+V(((i-1)*.010*(1+u),0,0))+q*u-V((0,0,4.9*u*u))+V((.004*math.sin(j*1.7+t*31+i),0,0))))
                    P.append(r)
                sk.put(P)
        TICK.append(Pour())
