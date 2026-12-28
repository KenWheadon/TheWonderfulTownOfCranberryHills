"""Fire, smoke and water out of camera-facing cards.  B=Blaze(sc,cam); add emitters (functions of the time that return cards); B.tick(t) refills the meshes.
A card: (centre bottom or middle, width, height, cell 0..63, strength, alpha, roll, up-vector or None). All paths are in metres, all times in seconds of the shot."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, noise
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'
KIND=dict(flame0=(160,224,3.4),flame1=(160,224,3.4),ball=(160,160,3.6),smoke=(160,160,.16),spray=(160,160,1.25),steam=(160,160,.8))
def link(o): bpy.context.scene.collection.objects.link(o); return o
def material(k):
    im=bpy.data.images.load(GEN+('smoke' if k=='steam' else k)+'.png',check_existing=True); m=bpy.data.materials.new('Blaze_'+k); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear()
    x=N.new('ShaderNodeTexImage'); x.image=im; x.extension='CLIP'; u=N.new('ShaderNodeUVMap'); u.uv_map='UV'; L.new(u.outputs[0],x.inputs[0]); a=N.new('ShaderNodeAttribute'); a.attribute_name='pw'; s=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],s.inputs[0])
    e=N.new('ShaderNodeEmission'); st=N.new('ShaderNodeMath'); st.operation='MULTIPLY'; st.inputs[1].default_value=KIND[k][2]; L.new(s.outputs[0],st.inputs[0]); L.new(st.outputs[0],e.inputs[1])
    if k in('smoke','steam','spray'): e.inputs[0].default_value=dict(smoke=(1,.93,.86,1),steam=(1,1,1,1),spray=(.80,.92,1,1))[k]
    else: g=N.new('ShaderNodeGamma'); g.inputs[1].default_value=1.2; L.new(x.outputs[0],g.inputs[0]); w=N.new('ShaderNodeVectorMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=(.95,1.28,.9) if k!='ball' else (.95,1.5,.9); L.new(g.outputs[0],w.inputs[0]); L.new(w.outputs[0],e.inputs[0])
    if k in('smoke','spray','steam'): mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.inputs[6].default_value=e.inputs[0].default_value; L.new(x.outputs[0],mu.inputs[7]); L.new(mu.outputs[2],e.inputs[0])
    tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); al=N.new('ShaderNodeMath'); al.operation='MULTIPLY'; L.new(x.outputs[1],al.inputs[0]); L.new(s.outputs[1],al.inputs[1]); L.new(al.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); o=N.new('ShaderNodeOutputMaterial'); L.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; return m
def nz(*a): return noise.noise(V((a+(0,0,0))[:3]))
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
class Blaze:
    def __init__(s):
        s.E=[]; s.ob={}; s.lights=[]; s.tubes=[]
        for k in KIND: me=bpy.data.meshes.new('runner_'+k); me.materials.append(material(k)); o=link(bpy.data.objects.new('runner_'+k,me)); o.visible_shadow=False; o.visible_diffuse=False; s.ob[k]=o
    def add(s,fn): s.E.append(fn)
    def light(s,pos,energy,col=(1,.42,.12),size=.25):
        """pos(t), energy(t) in watts"""
        d=bpy.data.lights.new('fire','POINT'); d.color=col; d.shadow_soft_size=size; o=link(bpy.data.objects.new('fire',d)); o.visible_glossy=False; s.lights.append((o,pos,energy,len(s.lights)*7.3))
    def tick(s,t,cam):
        s.C=C=cam.matrix_world.translation.copy(); Rm=cam.matrix_world.to_3x3(); right=Rm@V((1,0,0)); cup=Rm@V((0,1,0)); fw=Rm@V((0,0,-1)); D={k:[] for k in KIND}
        for fn in s.E:
            for c in fn(t) or (): D[c[0]].append(c[1:])
        for k,L in D.items():
            if not L and k not in s.ob: continue
            if k not in s.ob: me=bpy.data.meshes.new('runner_'+k); me.materials.append(material(k)); o=link(bpy.data.objects.new('runner_'+k,me)); o.visible_shadow=False; o.visible_diffuse=False; s.ob[k]=o
            me=s.ob[k].data; me.clear_geometry(); n=len(L)
            if not n: me.from_pydata([(0,0,-50),(.01,0,-50),(0,.01,-50)],[],[(0,1,2)]); me.update(); continue
            L.sort(key=lambda c:-(c[0]-C).length); P=[];U=[];A=[]
            for c in L:
                p,w,h,cell,st,al=c[:6]; roll=c[6] if len(c)>6 else 0; up=c[7] if len(c)>7 else None; view=(p-C).normalized() if not k.startswith('flame') else ((p-C).normalized()+2*fw).normalized()
                if up is None: up=V((0,0,1)) if k.startswith('flame') else cup
                r=view.cross(up); r=r.normalized() if r.length>.05 else right; u=r.cross(view).normalized()
                if k.startswith('flame') and abs(view.z)>.5 and len(c)<=7: u=(u+V((0,0,.6))).normalized()
                if roll: r,u=r*math.cos(roll)+u*math.sin(roll),u*math.cos(roll)-r*math.sin(roll)
                base=0. if k.startswith('flame') else -.5; b=p+u*h*base; P+=[b-r*w/2,b+r*w/2,b+r*w/2+u*h,b-r*w/2+u*h]
                i=int(cell)%64; x,y=i%8,i//8; e=.004; U+=[(x/8+e,1-(y+1)/8+e),((x+1)/8-e,1-(y+1)/8+e),((x+1)/8-e,1-y/8-e),(x/8+e,1-y/8-e)]; A+=[(st,al,0)]*4
            me.from_pydata(P,[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]); uv=me.uv_layers.get('UV') or me.uv_layers.new(name='UV'); uv.data.foreach_set('uv',np.array(U,np.float32).ravel()); a=me.attributes.get('pw') or me.attributes.new('pw','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(A,np.float32).ravel()); me.update()
        for o,pos,en,sd in s.lights:
            e=en(t)*(.78+.45*nz(t*7+sd,sd)+.2*nz(t*17,sd)); o.location=pos(t)+V((nz(t*9,sd),nz(t*9,sd+3),nz(t*9,sd+5)))*.08; o.data.energy=max(0,e)
        for fn in s.tubes: fn(t)
# ------------------------------------------------------------------ emitters
def body(a,k,size=1.,seed=0,bones=None,B=None):
    """somebody on fire. k(t) 0..1"""
    PT=[('Head',V((0,.07,.15)),1.2),('Head',V((.09,.06,.05)),.9),('Head',V((-.09,.06,.05)),.9),('Spine2',V((.0,.12,.08)),1.4),('Spine2',V((.14,.02,.08)),1.15),('Spine2',V((-.14,.02,.08)),1.15),('Spine',V((.10,-.08,0)),1.1),('Spine',V((-.10,-.08,0)),1.1),('Hips',V((0,.12,0)),1.2),('LeftArm','LeftForeArm',.8),('RightArm','RightForeArm',.8),('LeftForeArm',V((0,0,0)),.9),('RightForeArm',V((0,0,0)),.9),('LeftForeArm','LeftHand',.8),('RightForeArm','RightHand',.8),('LeftHand',V((0,0,0)),.8),('RightHand',V((0,0,0)),.8),('LeftUpLeg','LeftLeg',.9),('RightUpLeg','RightLeg',.9),('LeftLeg',V((0,0,0)),.8),('RightLeg',V((0,0,0)),.8),('LeftFoot',V((0,0,0)),.7),('RightFoot',V((0,0,0)),.7)]
    r=random.Random(seed); Q=[(r.uniform(0,64),r.uniform(.85,1.2),r.uniform(16,24),r.choice((0,1)),i*.031%1) for i in range(len(PT))]
    if bones: PT=[p for p in PT if p[0] in bones]
    def pts(t):
        G,P=a.solve(t); W=a.world(t); return [W@(P[b]+G[b]@o if isinstance(o,V) else (P[b]+P[o])/2) for b,o,_ in PT]
    def go(t):
        q=k(t)
        if q<=.01: return
        A=pts(t); A0=pts(max(0,t-.09)); 
        for p,o,(b,_,z),(c0,sz,fr,kd,th) in zip(A,A0,PT,Q):
            g=ease((q-th*.5)/.5)
            if g<=.02: continue
            v=(p-o)/.09; tl=(V((0,0,1))-v*.32); tl=tl.normalized(); h=.52*z*sz*size*g*(1+.12*v.length); w=.36*z*sz*size*(.4+.6*g)
            if B and b!='Head' and int(c0)%3: n=(B.C-p); n.z=0; p=p+n.normalized()*.17
            yield('flame%d'%kd,p-tl*h*.10,w,h,c0+t*fr,1.,.92,0,tl)
    return go
def flames(L,k,seed=0,kd=None):
    """L=[(place,width,height)] ; steady big flames, k(t) 0..1 how far it has caught"""
    r=random.Random(seed); Q=[(r.uniform(0,64),r.uniform(17,23),r.choice((0,1)),r.uniform(0,1)) for _ in L]
    def go(t):
        q=k(t)
        if q<=.01: return
        for (p,w,h),(c0,fr,kd,th) in zip(L,Q):
            g=ease((q-th*.55)/.45)
            if g>.02: yield('flame%d'%kd,V(p)-V((0,0,h*.05)),w*(.5+.5*g),h*g*(1+.10*nz(t*3,c0)),c0+t*fr,.8,.95,.10*nz(t*1.3,c0+5))
    return go
def column(p,k,rate=5,life=4.,size=(.8,3.4),rise=1.7,wind=(.5,.1),seed=0,kind='smoke',alpha=.7,st=1.,spread=.5):
    """smoke or steam going up; already there when the shot opens if k(t<0)>0"""
    p=V(p)
    def go(t):
        for i in range(math.floor((t-life)*rate),math.floor(t*rate)+1):
            b=i/rate; u=(t-b)/life
            if not 0<=u<1: continue
            q=k(b)
            if q<=.02: continue
            r=random.Random(i*131+seed); a=u*life; c=p+V((r.uniform(-spread,spread)+wind[0]*a,r.uniform(-.2,.2)+wind[1]*a,rise*a*(1-.25*u))); z=size[0]+(size[1]-size[0])*u**.7
            yield(kind,c,z,z,4+u*58,st*r.uniform(.6,1.3),alpha*q*min(1,u*8)*(1-ease((u-.6)/.4)),r.uniform(0,6.28)+a*.25)
    return go
def jet(src,on,kind='fire',L=2.6,seed=0,rate=46,life=.55,w=.8):
    """src(t)->(nozzle point, direction); on=[(t0,t1)]; L how far it gets"""
    fire=kind=='fire'
    def go(t):
        for t0,t1 in on:
            for i in range(max(0,math.floor((t-life-t0)*rate)),math.floor((min(t,t1)-t0)*rate)+1):
                b=t0+i/rate; u=(t-b)/life
                if not 0<=u<1: continue
                r=random.Random(i*77+seed+int(t0*100)); p,d=src(b); a=u*life; x=L*(1-math.exp(-u*3.2))/(1-math.exp(-3.2)); j=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))
                if fire: c=p+d*x+j*.055*x/2.4+V((0,0,.55*(x/2.6)**2+.5*a*a)); z=(.13+.98*(x/2.6)**.85)*w; yield('ball',c,z*1.25,z*1.25,3+u*52,1.15 if u<.5 else .9,.95*min(1,(1-u)*4),r.uniform(0,6.28)+u*2)
                else: c=p+d*x+j*.030*x/2+V((0,0,-.9*a*a*(L/2.6))); z=(.10+.42*(x/2.6))*w; yield('spray',c,z*1.3,z*1.9 if u<.5 else z*1.6,6+u*40,1.,.85*min(1,(1-u)*4),0 if u<.5 else r.uniform(-.8,.8),d)
            # the solid part right out of the nozzle
            if t0<=t<=t1+.04:
                p,d=src(t); r=random.Random(int(t*24)+seed)
                for q in range(7 if fire else 9): 
                    x=(.05+.12*q) if fire else (.05+.16*q)
                    if x>L: break
                    yield(('ball',p+d*x,.16+.055*q,.24+.05*q,10+q*2,1.5,.9,r.uniform(-.3,.3),d) if fire else ('spray',p+d*x,.10+.022*q,.40,12+r.randint(0,6),1.3,.95,0,d))
    return go
def splash(p,on,n=26,size=1.,seed=0,kind='spray',back=None):
    """water hitting something: p(t) where; back = direction it bounces to"""
    def go(t):
        for t0,t1 in on:
            for i in range(max(0,math.floor((t-.45-t0)*n)),math.floor((min(t,t1)-t0)*n)+1):
                b=t0+i/n; u=(t-b)/.45
                if not 0<=u<1: continue
                r=random.Random(i*53+seed); d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(.35,.8))).normalized(); d=(d+(back or V((0,0,0)))).normalized(); a=u*.45; c=p(b)+d*(.05+1.25*size*(1-(1-u)**2)*.8)+V((0,0,-3.2*a*a)); z=(.22+.55*u)*size; yield(kind,c,z,z*1.4,8+u*48,1.,.8*(1-u)**.6,r.uniform(-.4,.4),d)
    return go
def fwoomp(p,t0,size=1.5,n=16,seed=0,up=1.2):
    """the soft explosion with which something catches fire"""
    p=V(p)
    def go(t):
        u=(t-t0)/.75
        if not 0<=u<1: return
        for i in range(n):
            r=random.Random(i*31+seed); d=V((r.gauss(0,1),r.gauss(0,.6),r.gauss(.2,.8))).normalized(); x=(1-(1-u)**3); c=p+d*size*.55*x*r.uniform(.4,1)+V((0,0,up*u*u*.8)); z=size*(.35+.75*x)*r.uniform(.6,1); yield('ball',c,z,z,4+u*56,1.2,.95*min(1,(1-u)*3),r.uniform(0,6.28)+u)
    return go
def embers(lo,hi,k,n=40,seed=0):
    r=random.Random(seed); Q=[(r.uniform(lo[0],hi[0]),r.uniform(lo[1],hi[1]),r.uniform(0,1),r.uniform(.5,1.2),r.uniform(0,9)) for _ in range(n)]
    def go(t):
        q=k(t)
        for x,y,o,sp,s in Q:
            if s/9>q: continue
            u=(o+t*sp*.35)%1; yield('ball',V((x+.35*nz(t*.9,s)+.3*u,y,lo[2]+(hi[2]-lo[2])*u)),.045,.045,20,2.,min(1,(1-u)*4),0)
    return go
# ------------------------------------------------------------------ what it does to things
def _mix(t,p,nm,vl,fac):
    N,L=t.nodes,t.links; i=p.inputs[nm]; col=nm=='Base Color'; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if col else 'FLOAT'; A,B,O=(6,7,2) if col else (2,3,0); L.new(fac,x.inputs[0])
    if i.links: L.new(i.links[0].from_socket,x.inputs[A])
    else: x.inputs[A].default_value=i.default_value
    x.inputs[B].default_value=vl; L.new(x.outputs[O],i)
def keyed(sock,fn,fr,T):
    v=[fn(T(f)) for f in fr]; sock.default_value=v[0]
    if max(v)-min(v)>1e-4: [(setattr(sock,'default_value',q),sock.keyframe_insert('default_value',frame=f)) for f,q in zip(fr,v)]
def soot(h,fn,fr,T,seed=0.,skip=('eyes','teeth','tongue')):
    """black patches all over somebody; fn(t) 0..1"""
    import people as Q
    done=set()
    for n,ob in h.parts.items():
        if n in skip or ob.type!='MESH': continue
        me=ob.data
        if 'rest' not in me.attributes: v=np.empty(len(me.vertices)*3,np.float32); (me.shape_keys.key_blocks[0].data if me.shape_keys else me.vertices).foreach_get('co',v); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v)
        sk=n=='body'
        for m in me.materials:
            if not m or not m.use_nodes or m.name in done: continue
            p=m.node_tree.nodes.get('Principled BSDF')
            if not p: continue
            done.add(m.name); t=m.node_tree; N,L=t.nodes,t.links; a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=11; q.inputs['Detail'].default_value=5; mp=N.new('ShaderNodeMapping'); mp.inputs[1].default_value=(seed,seed*2,0); L.new(a.outputs['Vector'],mp.inputs[0]); L.new(mp.outputs[0],q.inputs[0]); ad=N.new('ShaderNodeMath'); L.new(q.outputs[0],ad.inputs[0]); keyed(ad.inputs[1],lambda x,sk=sk:-.62+(.13 if sk else .52)*fn(x),fr,T); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.06; r.inputs[2].default_value=.10 if sk else .16; r.inputs[4].default_value=.80 if sk else .93; L.new(ad.outputs[0],r.inputs[0]); _mix(t,p,'Base Color',(.010,.009,.008,1),r.outputs[0]); _mix(t,p,'Roughness',.85,r.outputs[0])
def char(zones,fr,T,names=('Brick','Brick2','Trim','WinF','ShopG','Con','Walk','AwR','AwW','AwG','Bd','CrateW','IceB')):
    """burnt fronts. zones=[(x0,x1,fn(t) 0..1)]"""
    if not zones: return
    for m in list(bpy.data.materials):
        if not m.use_nodes or not m.name.startswith(names): continue
        t=m.node_tree; N,L=t.nodes,t.links; p=N.get('Principled BSDF')
        if not p: continue
        g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=1.1; q.inputs['Detail'].default_value=7; L.new(g.outputs['Position'],q.inputs[0]); tot=None
        for x0,x1,fn in zones:
            def M(op,a,b,c=None):
                n=N.new('ShaderNodeMath'); n.operation=op
                for k,v in enumerate((a,b)+((c,) if c is not None else ())):
                    if hasattr(v,'links') or hasattr(v,'is_output'): L.new(v,n.inputs[k])
                    else: n.inputs[k].default_value=v
                return n
            d=M('ABSOLUTE',M('SUBTRACT',s.outputs[0],(x0+x1)/2).outputs[0],0).outputs[0]; e=N.new('ShaderNodeMapRange'); e.inputs[1].default_value=(x1-x0)/2+.35; e.inputs[2].default_value=(x1-x0)/2-.25; L.new(d,e.inputs[0]); k=M('ADD',q.outputs[0],0); keyed(k.inputs[1],lambda x:-.75+.80*fn(x),fr,T); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.05; r.inputs[2].default_value=.20; r.inputs[4].default_value=.96; L.new(k.outputs[0],r.inputs[0]); z=M('MULTIPLY',e.outputs[0],r.outputs[0]).outputs[0]; tot=z if tot is None else M('MAXIMUM',tot,z).outputs[0]
        w=.45 if m.name.startswith('Walk') else .80 if m.name.startswith(('Bd','IceB')) else 1.
        if w<1: n=N.new('ShaderNodeMath'); n.operation='MULTIPLY'; L.new(tot,n.inputs[0]); n.inputs[1].default_value=w; tot=n.outputs[0]
        _mix(t,p,'Base Color',(.012,.011,.010,1),tot); _mix(t,p,'Roughness',.92,tot)
        if p.inputs['Coat Weight'].default_value>0: _mix(t,p,'Coat Weight',0.,tot)
def wet(h,fn,fr,T,skip=('eyes','teeth','tongue')):
    """darker and shiny; fn(t) 0..1"""
    done=set()
    for n,ob in h.parts.items():
        if n in skip or ob.type!='MESH': continue
        for m in ob.data.materials:
            if not m or not m.use_nodes or m.name in done: continue
            p=m.node_tree.nodes.get('Principled BSDF')
            if not p: continue
            done.add(m.name); t=m.node_tree; N,L=t.nodes,t.links; v=N.new('ShaderNodeValue'); keyed(v.outputs[0],fn,fr,T); i=p.inputs['Base Color']; x=N.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; k=N.new('ShaderNodeMapRange'); k.inputs[3].default_value=1.; k.inputs[4].default_value=.93 if n=='body' else .5; L.new(v.outputs[0],k.inputs[0])
            if i.links: L.new(i.links[0].from_socket,x.inputs[0])
            else: x.inputs[0].default_value=i.default_value[:3]
            L.new(k.outputs[0],x.inputs[1]); L.new(x.outputs[0],i); _mix(t,p,'Roughness',.16,v.outputs[0])
