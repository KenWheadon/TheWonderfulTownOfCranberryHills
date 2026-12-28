"""The haunted blender. Origin at the middle of its foot, Z up, its face looks along -Y. It speaks with a glowing mouth inside the glass."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
from people import link, mat, prim
import props as K, setpieces as S, gear as G
from motion import curve, smooth
V=Vector; pi=math.pi; BIG=1.22; JZ0,JZ1=.172,.395
def jr(z): u=(z-JZ0)/(JZ1-JZ0); return .056+.022*u    # inside of the jar
def lathe(P,m,name,n=48):
    v=[(r*math.cos(2*pi*j/n),r*math.sin(2*pi*j/n),z) for r,z in P for j in range(n)]; f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.shade_smooth(); me.materials.append(m); return link(bpy.data.objects.new(name,me))
def glass():
    m=mat('JarGlass',(.75,.95,.85),.04)
    if 'Principled BSDF' not in m.node_tree.nodes: return m
    t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.05; tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.86,.96,.91,1); f=N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.30; x=N.new('ShaderNodeMixShader'); L.new(f.outputs['Fresnel'],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); return m
def ghost():
    """swirling green stuff; 'swirl' turns it, 'power' is how bright it is"""
    m=mat('Ecto',(0,0,0),.6)
    if 'swirl' in m.node_tree.nodes: return m
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; c=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'],sp.inputs[0]); tw=N.new('ShaderNodeVectorRotate'); tw.rotation_type='Z_AXIS'; L.new(c.outputs['Object'],tw.inputs['Vector']); sw=N.new('ShaderNodeValue'); sw.name='swirl'; ma=N.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; L.new(sp.outputs[2],ma.inputs[0]); ma.inputs[1].default_value=14; L.new(sw.outputs[0],ma.inputs[2]); L.new(ma.outputs[0],tw.inputs['Angle'])
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.45); L.new(tw.outputs[0],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=26; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=1.4; L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(n.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(.002,.018,.006,1); e[1].position=.72; e[1].color=(.10,.80,.16,1); k=e.new(.52); k.color=(.010,.16,.030,1); L.new(r.outputs[0],p.inputs['Emission Color']); L.new(r.outputs[0],p.inputs['Base Color']); pw=N.new('ShaderNodeValue'); pw.name='power'; L.new(pw.outputs[0],p.inputs['Emission Strength']); return m
def on_jar(x,z,off=.004): r=jr(z)+off; a=x/r; return (r*math.sin(a),-r*math.cos(a),z)
def grid(fn,nu,nv): return [on_jar(*fn(i/nu,j/nv)) for i in range(nu+1) for j in range(nv+1)]
def patch(name,base,shapes,nu,nv,m):
    f=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]; me=bpy.data.meshes.new(name); me.from_pydata(grid(base,nu,nv),[],f); me.materials.append(m); o=link(bpy.data.objects.new(name,me)); o.shape_key_add(name='Basis')
    for k,fn in shapes.items(): q=o.shape_key_add(name=k); q.slider_min=-2; q.slider_max=2; q.data.foreach_set('co',np.array(grid(fn,nu,nv),np.float32).ravel())
    return o
EYE,MOU=.330,.248
def eye(sx,m,big=1.):
    """angry: a slanted wedge; sad: slants the other way; wide: round; shut: a line"""
    def f(slant,h,w=.020,arch=0.):
        def g(u,v):
            x=(u*2-1); prof=math.sqrt(max(0,1-abs(x)**2.4)); top=h*prof*(1)+0; cut=slant*x*sx; hi=min(top,.0125*(1.0+0)+cut*1.0+arch) if slant else top; lo=-h*prof*.85; hi=max(hi,lo+.001); return (sx*.031+x*w*big,EYE+(lo+(hi-lo)*v)*big)
        return g
    return patch('eye',f(.016,.021),dict(sad=f(-.016,.021),wide=f(0,.024,.021),shut=f(0,.0022,.021),),20,8,m)
def mouth(m):
    T=9
    def f(w,hu,hd,tooth,bow):
        def g(u,v):
            x=u*2-1; e=max(0,1-abs(x)**3); z=abs(((u*T)%1)*2-1); up=hu*e-tooth*(1-z)*e; dn=-hd*e+tooth*z*e; 
            if up<dn: up=dn=(up+dn)/2
            up+=.0014*e; dn-=.0014*e; return (x*w,MOU+bow*(x*x-.35)+dn+(up-dn)*v)
        return g
    return patch('mouth',f(.047,.0075,.0085,.0070,.018),dict(open=f(.046,.026,.034,.013,.014),oo=f(.024,.020,.024,.008,.002),sad=f(.043,.0065,.0065,.0060,-.020)),54,6,m)
class Haunt:
    def __init__(s,lid=True):
        red=mat('Enamel2',(.50,.015,.020),.22,Coat_Weight=.8); ch=mat('ChromeB',(.80,.81,.83),.12,1.); k=mat('RubberB',(.012,.012,.013),.55); cream=mat('Cream',(.80,.74,.58),.35); L=[]
        L.append(lathe([(0,.004),(.086,.004),(.092,.010),(.092,.026),(.086,.045),(.074,.105),(.066,.140),(.063,.150),(0,.150)],red,'base')); L.append(lathe([(.090,.0),(.0945,.008),(.0945,.018),(.091,.024)],ch,'trim')); L.append(lathe([(.0635,.148),(.068,.152),(.068,.170),(.061,.176)],ch,'collar'))
        L.append(prim('box',V((0,-.083,.066)),(.105,.020,.064),cream,(-.16,0,0),.006))
        for i,c in enumerate(((.85,.85,.80),(.85,.85,.80),(.85,.85,.80),(.75,.05,.05))): L.append(prim('box',V((-.036+.018*i,-.0955,.055)),(.013,.012,.018),mat('Btn%d'%(i==3),c,.35),(-.16,0,0),.002))
        L.append(prim('cyl',V((.036,-.0955,.058)),(.026,.026,.016),ch,(pi/2-.16,0,0),.002)); t=S.text('SOUL-O-MATIC',(0,-.0921,.084),.0125,mat('InkB',(.45,.01,.02),.5),(90-9,0,0),.0004); bpy.context.view_layer.update(); L.append(t)
        for sx,sy in((1,1),(-1,1),(1,-1),(-1,-1)): L.append(prim('cyl',V((sx*.055,sy*.055,.003)),(.024,.024,.008),k,bevel=.001))
        # handle of the jar
        L.append(link(bpy.data.objects.new('jh',S.curves([(S.rnd([(.070,.0,.370),(.125,.0,.372),(.118,.0,.225),(.062,.0,.215)],.03,8),False)],.0085,k,'jh',4))))
        s.body=K.join(L,'blender'); s.jar=lathe([(jr(JZ0)+.006,JZ0),(jr(JZ1)+.006,JZ1),(jr(JZ1)+.009,JZ1+.004),(jr(JZ1)+.004,JZ1+.004)],glass(),'jar'); s.jar.visible_shadow=False
        s.ecto=lathe([(.0,JZ0+.012),(jr(JZ0+.012)-.004,JZ0+.012)]+[(jr(z)-.002,z) for z in np.linspace(JZ0+.02,JZ1-.02,8)]+[(.05,JZ1-.012),(0,JZ1-.010)],ghost(),'ecto')
        glow=mat('Jack',(.95,1.,.35),.5,emit=9.); glow.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.004,.03,.008,1); s.face=[eye(-1,glow),eye(1,glow)]; s.mo=mouth(glow); s.glow=glow
        b=[prim('box',V((math.cos(a)*.022,math.sin(a)*.022,JZ0+.012+.006*(i%2))),(.046,.010,.0022),ch,(.35,(.3 if i%2 else -.2),a),0) for i,a in enumerate((0,pi/2,pi,3*pi/2))]; s.blades=K.join(b,'blades')
        s.lid=K.join([prim('cyl',V((0,0,.008)),(.176,.176,.020),k,bevel=.005,seg=48),prim('cyl',V((0,0,.026)),(.075,.075,.022),mat('CapB',(.55,.60,.58),.15),bevel=.004,seg=32)],'lid')
        s.root=link(bpy.data.objects.new('Haunt',None)); l=bpy.data.lights.new('HauntL','POINT'); l.color=(.25,1.,.30); l.shadow_soft_size=.09; s.light=l; s.lo=link(bpy.data.objects.new('HauntL',l)); s.lo.location=(0,-.20,.30)
        for o in[s.body,s.jar,s.ecto,s.mo,s.blades,s.lid,s.lo]+s.face: o.parent=s.root
        s.cord=G.Strap(56); s.cord.sp.id_data.bevel_depth=.0052; s.cord.sp.id_data.materials[0]=k
        s.plug=K.join([prim('box',V((0,0,.018)),(.030,.024,.036),k,bevel=.006)]+[prim('box',V((x,0,.045)),(.0022,.008,.022),ch,bevel=0) for x in(-.0075,.0075)],'plug'); s.q=None
    def bake(s,fr,T,d,vo,lips):
        """d: at(t)->Matrix; mad, sad, wide, power, spin: numbers or keys; cord: 'tail'|'floor'; lid(t)->(up, tilt)"""
        ev=lambda k,t,z:(lambda v:v(t) if callable(v) else curve(v,t) if isinstance(v,list) else v)(d.get(k,z)); turn=0; last=None; pl=None
        N=s.ecto.data.materials[0].node_tree.nodes
        for f in fr:
            t=T(f); M=d['at'](t); s.M=M; l,r,_=M.decompose()
            if last and last.dot(r)<0: r.negate()
            last=r; o=s.root; o.rotation_mode='QUATERNION'; o.location,o.rotation_quaternion,o.scale=l,r,(BIG*ev('size',t,1.),)*3
            for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
            v,loud=lips.mouth(vo,t,'b'); op=min(1.25,max(v['aa'],.75*v['ee'],.5*loud)*1.15*(1-max(v['mm'],v['ff'])))+ev('open',t,0.); oo=v['oo']*.9
            for n,x in(('open',op*(1-.6*oo)),('oo',oo),('sad',ev('sad',t,0)*(1-min(1,op)*.7))): q=s.mo.data.shape_keys.key_blocks[n]; q.value=x; q.keyframe_insert('value',frame=f)
            bl=min(1,max([0]+[1-abs(t-b)/.10 for b in d.get('blinks',[])])*1.4)
            for e in s.face:
                for n,x in(('sad',ev('sad',t,0)*(1-bl)),('wide',ev('wide',t,0)*(1-bl)),('shut',max(bl,ev('shut',t,0)))): q=e.data.shape_keys.key_blocks[n]; q.value=x; q.keyframe_insert('value',frame=f)
            pw=ev('power',t,1.); fl=1+.12*math.sin(t*23)+.08*math.sin(t*41+1); g=pw*(.75+.7*loud)*fl
            N['swirl'].outputs[0].default_value=t*(1.6+2.2*pw)+ev('twist',t,0); N['power'].outputs[0].default_value=1.7*g; [N[n].outputs[0].keyframe_insert('default_value',frame=f) for n in('swirl','power')]
            em=s.glow.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; em.default_value=8.*max(0,pw-.1)*1.1*(.8+.4*loud); em.keyframe_insert('default_value',frame=f); s.light.energy=2.6*g; s.light.keyframe_insert('energy',frame=f)
            turn=ev('spin',t,3.)*t if not callable(d.get('spin')) else d['spin'](t); s.blades.rotation_euler=(0,0,turn); s.blades.keyframe_insert('rotation_euler',frame=f)
            up,ti=d['lid'](t) if 'lid' in d else (.004*max(0,math.sin(t*47))*min(1,loud*1.5),0); s.lid.location=(up*.35,0,JZ1+.003+up); s.lid.rotation_euler=(ti*.4,ti,0); [s.lid.keyframe_insert(p,frame=f) for p in('location','rotation_euler')]
            P=s.tail(t,M,d.get('cord','tail'),d); s.cord.key(P,f); a,b=P[-2],P[-1]; q=(b-a).to_track_quat('Z','Y')
            if pl and pl.dot(q)<0: q.negate()
            pl=q; s.plug.rotation_mode='QUATERNION'; s.plug.location=b-(b-a).normalized()*.004; s.plug.rotation_quaternion=q; s.plug.scale=(BIG,)*3; [s.plug.keyframe_insert(p,frame=f) for p in('location','rotation_quaternion')]
    def tail(s,t,M,mode,d):
        o=M@V((0,.088*BIG,.030*BIG)); bk=(M.to_3x3()@V((0,1,0))).normalized(); up=(M.to_3x3()@V((0,0,1))).normalized(); sd=bk.cross(up); P=[o]
        if callable(mode): return [o,o+bk*.05]+[V(p) for p in mode(t)]
        if mode=='tail':   # lashes like a cat's
            for i in range(1,12): u=i/11; w=.20*u*math.sin(t*5.5-u*4.2); P.append(o+bk*(.62*u)+up*(.30*u*u+.10*math.sin(t*4-u*5)*u)+sd*w)
        else:
            z=d.get('floor',.012); 
            for i in range(1,12): u=i/11; P.append(V((o+bk*(.09+.36*u)+sd*(.14*math.sin(u*7))*u).to_tuple()[:2]+(max(z,o.z*(1-u*3)+z*u*3) if u<.33 else z,)))
        return P
def upright(p,yaw=0,pitch=0,roll=0): return Matrix.Translation(V(p))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')
if __name__=='__main__':
    import sys,os,addon_utils; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); import look, lips
    for i,(kw,t) in enumerate((({},0),({'open':1.},1),({'sad':1.},0))):
        h=Haunt(); h.bake([1],lambda f:t,dict(at=lambda t,i=i:upright((-.45+.45*i,0,0),0),**kw),[],lips)
    prim('box',V((0,0,-.02)),(3,3,.04),mat('F',(.4,.4,.42),.4)); look.go(os.path.expanduser('~/w/t/blender'),[((0,-1.5,.45),(0,0,.26),42)],(1200,640),20)
