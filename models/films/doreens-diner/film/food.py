"""Taco shoes, cheeseburgers with a money band, the skateboard, and everything that flies when things explode."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from people import link, mat, prim
import props as K
V=Vector; pi=math.pi; sst=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
def noisy(name,cols,scale,rough=.6,bump=.4,dist=.002,detail=5,**k):
    """procedural food surface: a colour ramp over noise in the object's own space, plus a bump"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,cols[0][1],rough,**k); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeAttribute'); a.attribute_name='own'; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; L.new(a.outputs['Vector'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=cols[0][0]; e[0].color=(*cols[0][1],1); e[1].position=cols[-1][0]; e[1].color=(*cols[-1][1],1)
    for q,c in cols[1:-1]: w=e.new(q); w.color=(*c,1)
    L.new(r.outputs[0],p.inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=dist; n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=scale*3.1; n2.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],n2.inputs[0]); L.new(n2.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def own(me):
    if 'own' in me.attributes: return me
    v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); me.attributes.new('own','FLOAT_VECTOR','POINT').data.foreach_set('vector',v); return me
SHELL=lambda:noisy('TacoShell',[(.30,(.50,.20,.035)),(.45,(.74,.37,.075)),(.62,(.86,.52,.14)),(.75,(.92,.66,.28))],26,.62,.75,.0035,Subsurface_Weight=.12,Subsurface_Scale=.006)
BEEF=lambda:noisy('Beef',[(.3,(.055,.020,.010)),(.55,(.15,.060,.028)),(.75,(.26,.12,.06))],60,.42,.9,.004,Coat_Weight=.25)
LETT=lambda:noisy('Lettuce',[(.30,(.06,.22,.015)),(.52,(.19,.44,.045)),(.75,(.52,.70,.20))],22,.40,.6,.002,Subsurface_Weight=.35,Subsurface_Scale=.004)
CHED=lambda:mat('Cheddar',(.93,.42,.03),.38,Subsurface_Weight=.3,Subsurface_Scale=.004)
TOMA=lambda:mat('Tomato',(.70,.030,.015),.18,Subsurface_Weight=.25,Subsurface_Scale=.005,Coat_Weight=.5)
BUN=lambda:noisy('Bun',[(.30,(.46,.17,.035)),(.55,(.62,.27,.060)),(.75,(.74,.38,.11))],9,.36,.25,.001,Coat_Weight=.35,Coat_Roughness=.25)
CRUMB=lambda:noisy('BunIn',[(.3,(.80,.60,.34)),(.7,(.90,.74,.48))],50,.8,.5,.001)
CHEESE=lambda:mat('Slice',(.96,.50,.035),.32,Subsurface_Weight=.25,Subsurface_Scale=.004,Coat_Weight=.2)
SEED=lambda:mat('Sesame',(.88,.76,.52),.45)
def mesh(name,P,F,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in P],[],[tuple(map(int,f)) for f in F]); me.materials.append(m)
    if smooth: me.shade_smooth()
    own(me); return me
def obj(me,name=None): return link(bpy.data.objects.new(name or me.name,me))
# ------------------------------------------------------------------ pieces, one mesh each
def blob(seed,r,m,name='blob',squash=.8,sub=2,amp=.35):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1); o=bpy.context.object; me=o.data; bpy.data.objects.remove(o)
    for v in me.vertices: q=v.co.copy(); v.co=V((q.x,q.y,q.z*squash))*r*(1+amp*noise.noise(q*1.7+V((seed*3.1,seed,0))))
    me.materials.append(m); me.shade_smooth(); own(me); me.name=name; return me
def leaf(seed,L=.07,W=.035,ruf=.010):
    """a ruffled strip of lettuce, along X, curling up in Z"""
    r=random.Random(seed); n,k=22,6; P=[]; ph=r.uniform(0,6); c=r.uniform(.4,1.6)
    for i in range(n):
        u=i/(n-1)-.5
        for j in range(k): v=j/(k-1)-.5; e=(abs(v)*2)**1.5; w=W*(1-(2*abs(u))**3*.6); P.append((u*L,v*w+.004*math.sin(u*9+ph),ruf*e*math.sin(u*34*(1+.25*v)+ph+v*2)+c*u*u*L+.004*math.sin(u*70+ph)*e))
    return mesh('leaf',P,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)],LETT())
def shred(seed,L=.04,w=.0032):
    r=random.Random(seed); n=7; P=[]; b=r.uniform(-.012,.012); c=r.uniform(-.010,.010)
    for i in range(n): u=i/(n-1)-.5; x,y,z=u*L,b*math.cos(u*3)*2,c*4*u*u; P+=[(x,y-w/2,z-w/2),(x,y+w/2,z-w/2),(x,y+w/2,z+w/2),(x,y-w/2,z+w/2)]
    return mesh('shred',P,[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n-1) for j in range(4)]+[(3,2,1,0),(n*4-4,n*4-3,n*4-2,n*4-1)],CHED())
def shard(seed):
    """a broken piece of taco shell"""
    r=random.Random(seed); n=r.randint(5,7); a0=r.uniform(0,6); R=[r.uniform(.016,.034) for _ in range(n)]; k=r.uniform(4,9); f=lambda x,y,z:(x,y,z+k*y*y); P=[f(R[i]*math.cos(a0+2*pi*i/n),R[i]*math.sin(a0+2*pi*i/n),-.002) for i in range(n)]+[f(R[i]*math.cos(a0+2*pi*i/n),R[i]*math.sin(a0+2*pi*i/n),.002) for i in range(n)]
    return mesh('shard',P,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],SHELL(),False)
def cube(s=.013): return mesh('dice',[(x*s/2,y*s/2,z*s/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],TOMA(),False)
_c={}
def piece(kind,seed):
    k=(kind,seed%6)
    if k not in _c:
        s=seed%6+1; _c[k]=dict(shard=lambda:shard(s),leaf=lambda:leaf(s,.06+.004*s,.03),shred=lambda:shred(s),beef=lambda:blob(s,.010,BEEF()),tomato=lambda:cube(.012+.001*s),burger=lambda:burger(False).data,cheese=lambda:cheese_mesh(),seed=lambda:blob(s,.003,SEED(),'seed',.5,1,0),
          cloth=lambda:rag(s),drop=lambda:blob(s,.007+.002*s,WATER(),'drop',1,2,.2),bill=lambda:bill_mesh(),shell=lambda:seashell(s),button=lambda:button())[kind]()
    return _c[k]
def reset(): _c.clear()
def rag(s):
    r=random.Random(s); n=7; a=r.uniform(.045,.09); P=[((i/(n-1)-.5)*a*2,(j/(n-1)-.5)*a*1.5,.02*math.sin(i*1.1+s)*math.cos(j*.9)) for i in range(n) for j in range(n)]; m=mat('RagNavy',(.020,.028,.075),.85); return mesh('rag',P,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1) if r.random()>.12],m)
def button():
    o=prim('cyl',V((0,0,0)),(.022,.022,.005),mat('Button',(.9,.65,.2),.25,1.)); me=K.join([o],'button').data; return own(me)
def WATER(): return mat('Water',(.55,.80,.92),.04,Transmission_Weight=.0,Alpha=.55,Coat_Weight=1.)
def seashell(s):
    P=[(0,0,0)]; n=14
    for i in range(n+1): a=(i/n-.5)*2.4; P+=[(math.sin(a)*.030,math.cos(a)*.034,.007*(i%2)+.004),(math.sin(a)*.016,math.cos(a)*.018,.010+.003*(i%2))]
    return mesh('shell',P,[(0,2*i+2,2*i+4) for i in range(n)]+[(2*i+1,2*i+3,2*i+4,2*i+2) for i in range(n)],mat('SeaShell',(.90,.55,.42),.35))
def bill_mesh(): return mesh('note',[(-.075,-.032,0),(.075,-.032,0),(.075,.032,0),(-.075,.032,0)],[(0,1,2,3)],mat('Note',(.30,.45,.28),.8))
# ------------------------------------------------------------------ the shoe
TL,TH=.200,.150      # half length, height of the shell
def rim(u): return TH*max(0,1-abs(u)**2.5)**.62+.012
def taco(cx,cy,g,ankle,seed=1,k=1.):
    """one taco, fold on the ground, standing round a foot. cx,cy: middle of it, g: ground height. returns one object"""
    r=random.Random(seed); nu,nv=60,34; P=[]
    for i in range(nu+1):
        u=2*i/nu-1; h=rim(u)*(1+.05*noise.noise(V((u*7,seed,0)))); pin=.62+.38*(1-abs(u)**4)
        for j in range(nv+1):
            s=2*j/nv-1; a=abs(s); w=(.060*math.tanh(3.0*a)/math.tanh(3.0)+.020*a**1.5)*pin; z=.004+h*a**2.7; bub=.0025*noise.noise(V((u*9,s*5,seed*2))); P.append((math.copysign(w,s)+math.copysign(bub,s),u*TL*(1+.02*noise.noise(V((s*4,seed,1)))),z+.8*bub))
    q=lambda i,j:i*(nv+1)+j; me=mesh('taco',P,[(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(nu) for j in range(nv)],SHELL()); o=obj(me); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.0052; t.offset=0; L=[o]
    def put(me,p,rot,sc=1.): o=obj(me); o.matrix_world=Matrix.Translation(p)@rot.to_4x4()@Matrix.Scale(sc,4); L.append(o)
    E=lambda *a:Matrix.Rotation(a[2],3,'Z')@Matrix.Rotation(a[1],3,'Y')@Matrix.Rotation(a[0],3,'X'); ax,ay=ankle
    # a bed of beef, then cheese, tomato and lettuce crowding out of the top
    for i in range(70):
        u=r.uniform(-.86,.86); h=rim(u); x=r.uniform(-.045,.045); p=V((x,u*TL,max(.02,h*.80-.02*r.random()))); put(piece('beef',i),p,E(r.uniform(0,6),r.uniform(0,6),0),r.uniform(1.1,1.7))
    for i in range(34):
        u=r.uniform(-.88,.88); sd=r.choice((-1,1)); h=rim(u); x=sd*r.uniform(.030,.058); p=V((x,u*TL,h*.93+r.uniform(-.004,.012))); put(piece('leaf',i),p,E(r.uniform(.5,1.4)*sd,r.uniform(-.3,.3),pi/2+r.uniform(-.4,.4)),r.uniform(.8,1.25))
    for i in range(80):
        u=r.uniform(-.9,.9); h=rim(u); x=r.uniform(-.055,.055); p=V((x,u*TL,h*.95+r.uniform(-.004,.014))); put(piece('shred',i),p,E(r.uniform(-.4,.4),r.uniform(-.5,.5),r.uniform(0,6)),r.uniform(.8,1.2))
    for i in range(20):
        u=r.uniform(-.86,.86); h=rim(u); x=r.uniform(-.05,.05); p=V((x,u*TL,h*.97+r.uniform(0,.010))); put(piece('tomato',i),p,E(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),r.uniform(.9,1.3))
    o=join(L,f'taco{seed}'); o.data.transform(Matrix.Translation((cx,cy,g))@Matrix.Rotation(0,4,'Z')); return o
def join(objs,name):
    """like props.join but the food keeps its own surface coordinates"""
    A=[]
    dg=bpy.context.evaluated_depsgraph_get(); dg.update()
    for o in objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); a=me.attributes.get('own'); v=np.zeros(len(me.vertices)*3,np.float32)
        if a: a.data.foreach_get('vector',v)
        A.append(v)
    o=K.join(objs,name); o.data.attributes.new('own','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.concatenate(A)); return o
def wear(h):
    """puts a taco on each foot of a person"""
    for S,sd in(('Left',3),('Right',8)):
        a=h.rig.data.bones[S+'Foot'].head_local; b=h.rig.data.bones[S+'ToeBase'].head_local; o=taco(a.x,(a.y+b.y)/2-.012,h.ground-.012,(a.x,a.y),sd); h.weld('taco'+S,o,S+'Foot')
    h.ground-=.012
# ------------------------------------------------------------------ the cheeseburger
def lathe(prof,m,n=40,name='l',wob=0,seed=0):
    P=[(r*(1+wob*noise.noise(V((math.cos(6.2832*j/n)*1.5,math.sin(6.2832*j/n)*1.5,i*.2+seed*5))))*math.cos(6.2832*j/n),r*(1+wob*noise.noise(V((math.cos(6.2832*j/n)*1.5,math.sin(6.2832*j/n)*1.5,i*.2+seed*5))))*math.sin(6.2832*j/n),z) for i,(r,z) in enumerate(prof) for j in range(n)]
    k=len(prof); return obj(mesh(name,P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))],m))
def cheese_mesh(R=.056,z0=0,droop=.020):
    n=22; P=[]
    for i in range(n+1):
        for j in range(n+1): x,y=(2*i/n-1)*R,(2*j/n-1)*R; d=math.hypot(x,y); e=max(0,d-.047); P.append((x-(x/d*e*.35 if d else 0),y-(y/d*e*.35 if d else 0),z0-droop*(e/.03)**1.2))
    me=mesh('cheese',P,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],CHEESE()); return me
def burger(band=True):
    """11 cm wide, sitting on z=0"""
    me=bpy.data.meshes.get('burgerB' if band else 'burger')
    if me: return obj(me)
    L=[lathe([(.030,0),(.046,.001),(.052,.007),(.053,.015),(.050,.020)],BUN(),wob=.03),lathe([(.0500,.0185),(.0515,.0205),(.049,.022)],CRUMB(),wob=.03),lathe([(.047,.021),(.056,.023),(.058,.031),(.056,.038),(.047,.040)],BEEF(),48,wob=.10,seed=2)]
    c=obj(cheese_mesh(z0=.0415)); s=c.modifiers.new('t','SOLIDIFY'); s.thickness=.0032; L.append(c)
    for k in range(3): a=2.1*k; o=lathe([(.020,.0435),(.0225,.0445),(.0225,.0485),(.020,.0495)],TOMA(),28); o.location=(.028*math.cos(a),.028*math.sin(a),0); L.append(o)
    n,m=90,5; P=[]
    for i in range(n):
        a=6.2832*i/n
        for j in range(m): v=j/(m-1); rr=.030+.034*v; P.append((rr*math.cos(a),rr*math.sin(a),.050+.0065*v**2*math.sin(a*13+1)+.004*v*math.sin(a*5)-.006*v*v))
    l=obj(mesh('ruffle',P,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)],LETT())); L.append(l)
    prof=[(.050,.0535),(.0555,.057),(.0565,.064)]+[(.0565*math.cos(t)**.85,.064+.030*math.sin(t)) for t in np.linspace(.15,1.45,11)]; L.append(lathe(prof,BUN(),48,wob=.03,seed=4)); r=random.Random(3)
    for i in range(52):
        a=r.uniform(0,6.28); t=r.uniform(.35,1.45); q=.0565*math.cos(t)**.85; p=V((q*math.cos(a),q*math.sin(a),.0645+.030*math.sin(t))); nrm=V((math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)*1.3)).normalized(); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=8,ring_count=6); o=bpy.context.object; o.data.materials.append(SEED()); o.data.shade_smooth(); o.matrix_world=Matrix.Translation(p)@nrm.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(r.uniform(0,3),4,'Z')@Matrix.Diagonal((.0034,.0020,.0011,1)); L.append(o)
    if band:   # the paper strap the bank puts round a bundle of notes
        B=[(.0640*math.copysign(abs(math.cos(t))**.75,math.cos(t)),.047+.0495*math.copysign(abs(math.sin(t))**.80,math.sin(t))) for t in np.linspace(0,2*pi,61)[:-1]]; w=.0135; P=[(x,y,z) for x,z in B for y in(-w,w)]; k=len(B); b=obj(mesh('strap',P,[(2*i,2*((i+1)%k),2*((i+1)%k)+1,2*i+1) for i in range(k)],mat('Strap',(.92,.80,.42),.7))); s=b.modifiers.new('t','SOLIDIFY'); s.thickness=.0007; L.append(b)
        import setpieces as S
        ink=mat('StrapInk',(.05,.22,.08),.6)
        for rot,loc in(((0,0,0),(0,0,.0982)),((90,0,90),(.0650,0,.050)),((90,0,-90),(-.0650,0,.050))): t=S.text('$10',(0,0,0),.021,ink,rot,.0002); t.location=loc; L.append(t)
    o=join(L,'burgerB' if band else 'burger'); o.data.name='burgerB' if band else 'burger'; return o
# ------------------------------------------------------------------ the skateboard: X width, Y length (nose at -Y), z 0 = ground
DECK=.102
def board():
    me=bpy.data.meshes.get('board')
    if me: return obj(me)
    n,k=48,10; HL,HW=.41,.103; grip=noisy('Grip',[(.3,(.010,.010,.011)),(.7,(.035,.035,.037))],300,.95,.6,.0006); wood=mat('Ply',(.55,.30,.12),.45); art=mat('DeckArt',(.02,.42,.40),.3,Coat_Weight=.6); L=[]
    def zz(y): e=max(0,abs(y)-.265); return DECK+.062*(e/.145)**1.35
    for off,m in((0,grip),(-.0035,wood),(-.0105,art)):
        P=[]
        for i in range(n+1):
            y=(2*i/n-1)*HL; a=abs(y); w=HW*(1-max(0,(a-.29)/.12)**2.6)**.5 if a<.41 else .012; w=max(w,.012)
            for j in range(k+1): s=2*j/k-1; P.append((s*w,y,zz(y)+off+.006*s**4))
        F=[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(n) for j in range(k)]; o=obj(mesh('deck',P,F,m)); L.append(o)
        if m is wood: s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.0072; s.offset=-1
    st=mat('TruckM',(.60,.61,.63),.28,.95); wh=mat('WheelW',(.90,.84,.66),.42); hub=mat('Hub',(.75,.10,.06),.4); hot=mat('DeckFlame',(.95,.35,.03),.35)
    for y in(-.215,.215):
        L+=[prim('box',V((0,y,.086)),(.055,.085,.010),st),prim('box',V((0,y,.068)),(.045,.045,.035),st,bevel=.010),prim('cyl',V((0,y,.052)),(.018,.018,.165),st,(0,pi/2,0))]
        for x in(-.088,.088): L+=[prim('cyl',V((x,y,.027)),(.054,.054,.034),wh,(0,pi/2,0),.006,32),prim('cyl',V((x,y,.027)),(.024,.024,.0355),hub,(0,pi/2,0),.001,20)]
        L.append(prim('box',V((0,y,.040)),(.03,.03,.03),st,bevel=.006))
        for sx in(-.02,.02):
            for sy in(-.028,.028): L.append(prim('cyl',V((sx,y+sy,DECK+.0012)),(.007,.007,.002),st,bevel=0,seg=10))
    for i in range(6): a=.30-.12*i; L.append(prim('box',V((0,a*.8,DECK-.0112)),(.15,.022,.0012),hot,(0,0,.6),0))
    o=K.join(L,'board'); own(o.data); o.data.name='board'; return o
# ------------------------------------------------------------------ things that fly
G=9.8
def debris(fr,T,t0,src,kinds,seed=1,speed=(1.5,5.),up=1.2,floor=.0,slow=1.,drag=.9,cone=None,spread=.10,big=1.,ty=None):
    """kinds: {piece: how many}. src: point. cone: (direction, narrowness) or None for all round. They bounce once or twice and lie still."""
    r=random.Random(seed); src=V(src); i=0
    for kind,n in kinds.items():
        for _ in range(n):
            i+=1; o=link(bpy.data.objects.new('bit',piece(kind,r.randrange(6)))); d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(up,.8))).normalized()
            if cone: d=(V(cone[0]).normalized()*cone[1]+d).normalized()
            v=d*r.uniform(*speed); light=dict(leaf=2.6,cloth=2.4,bill=3.2,shred=1.4,cheese=1.6).get(kind,drag); p=src+V((r.gauss(0,spread),r.gauss(0,spread),r.gauss(0,spread))); ax=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); w=r.uniform(4,16); q0=Quaternion(ax,r.uniform(0,6)); sc=r.uniform(.8,1.3)*big; rest=dict(burger=.0,leaf=.006,cloth=.012).get(kind,.006)*sc; ph=r.uniform(0,6)
            # step the flight finely, then read it off
            dt=1/96; X=[p.copy()]; A=[0.]; vel=v.copy(); a=0.; ww=w; pos=p.copy(); t_end=max(0,(T(fr[-1])-t0)*slow)+.05
            for _k in range(int(t_end/dt)+1):
                vel+=V((0,0,-G))*dt; vel-=vel*min(1,light*dt*(1+.15*vel.length)); pos=pos+vel*dt
                if light>2: pos.x+=.25*math.sin(a*.5+ph)*dt; pos.y+=.25*math.cos(a*.4+ph)*dt
                if pos.z<floor+rest and vel.z<0: pos.z=floor+rest; vel.z*=-.28 if light<2 else 0; vel.x*=.55; vel.y*=.55; ww*=.4; 
                if pos.z<=floor+rest+.001 and vel.length<.3: vel*=.5; ww*=.7
                a+=ww*dt; X.append(pos.copy()); A.append(a)
            flat=Quaternion((0,0,1),ph); o.rotation_mode='QUATERNION'; last=None
            for f in fr:
                t=(T(f)-t0)*slow; k=max(0,min(len(X)-1,int(t/dt))); o.location=X[k]; q=Quaternion(ax,A[k])@q0
                if kind in('burger','leaf','cloth','cheese','bill','shard','shell') and X[k].z<=floor+rest+.02: q=q.slerp(flat,.85)
                if last and last.dot(q)<0: q.negate()
                last=q.copy(); o.rotation_quaternion=q; o.scale=(sc,)*3; o.hide_render=t<0
                for x in('location','rotation_quaternion','hide_render','scale'): o.keyframe_insert(x,frame=f)
def flash(fr,T,t0,at,watts=900,col=(1,.80,.45)):
    l=bpy.data.lights.new('Flash','POINT'); l.color=col; l.shadow_soft_size=.25; q=link(bpy.data.objects.new('Flash',l)); q.location=at
    for f in fr: t=T(f)-t0; l.energy=watts*math.exp(-t*13) if t>=0 else 0; l.keyframe_insert('energy',frame=f)
def puff(fr,T,t0,at,size=1.,n=9,seed=0,col=(.93,.90,.84),slow=1.,life=1.5):
    """a cartoon burst of rolling smoke balls"""
    r=random.Random(seed)
    for i in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; me=o.data; me.shade_smooth(); o.visible_shadow=False
        for v in me.vertices: q=v.co.copy(); v.co=q*(1+.30*noise.noise(q*1.6+V((i*3,seed,0)))+.13*noise.noise(q*4.2+V((i,0,seed))))
        m=bpy.data.materials.new(f'PuffS{seed}_{i}'); m.use_nodes=True; t_=m.node_tree; N,L=t_.nodes,t_.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=1; p.inputs['Subsurface Weight'].default_value=.0; p.inputs['Emission Color'].default_value=(1,.62,.25,1); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; a=N.new('ShaderNodeMapRange'); a.inputs[1].default_value=1.; a.inputs[2].default_value=.30; L.new(w.outputs['Facing'],a.inputs[0]); x=N.new('ShaderNodeMath'); x.operation='MULTIPLY'; L.new(a.outputs[0],x.inputs[0]); L.new(x.outputs[0],p.inputs['Alpha']); me.materials.append(m)
        d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(.4,.8))).normalized() if i else V((0,0,.1)); D=r.uniform(.55,1.)*size*.62; R=r.uniform(.30,.48)*size*(1.25 if not i else 1); spin=r.uniform(-1,1)
        for f in fr:
            t=(T(f)-t0)*slow; on=0<=t<life; tt=max(0,t); g=1-math.exp(-tt*10); o.location=V(at)+d*D*g*(1+.25*tt)+V((0,0,.28*size*tt)); s=R*(.25+.75*g+.30*tt); o.scale=(s,s,s); o.rotation_euler=(spin*tt,spin*.7*tt,i); o.hide_render=not on
            x.inputs[1].default_value=max(0,1-(tt/life))**1.3; x.inputs[1].keyframe_insert('default_value',frame=f); e=p.inputs['Emission Strength']; e.default_value=3.2*math.exp(-tt*12); e.keyframe_insert('default_value',frame=f)
            for q in('location','scale','rotation_euler','hide_render'): o.keyframe_insert(q,frame=f)
