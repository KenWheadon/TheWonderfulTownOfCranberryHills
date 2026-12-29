"""Fight effects: gunfire, bullets sliced into sushi, glowing knife arcs, shock rings, the sushi tornado."""
import bpy, math, random
from mathutils import Vector, Matrix, Quaternion
from people import link, mat, prim
import props as K
V=Vector
def glow(name,col,power,fade=False):
    """light only, no surface; with fade the 'a' vertex colour sets how solid it is"""
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=power; tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); x.inputs[0].default_value=1
    if fade: a=N.new('ShaderNodeAttribute'); a.attribute_name='a'; L.new(a.outputs['Fac'],x.inputs[0])
    return m
def only(o,f): # visible in one frame
    for g,h in((f-1,True),(f,False),(f+1,True)): o.hide_render=h; o.keyframe_insert('hide_render',frame=g)
def sheet(name,P,A,m):
    """a strip from rows of points P[i][j] with strengths A[i][j]"""
    n=len(P[0]); me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for r in P for p in r],[],[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(P)-1) for j in range(n-1)]); at=me.attributes.new('a','FLOAT','POINT'); at.data.foreach_set('value',[x for r in A for x in r]); me.materials.append(m); me.shade_smooth(); o=link(bpy.data.objects.new(name,me)); o.visible_shadow=False; return o
def arcs(d,fr,T,chef):
    """light left behind by the blade"""
    m=glow('Arc',d.get('col',(.55,.85,1.)),d.get('power',5.),True); span=d.get('span',.11); n=16
    for f in fr:
        t=T(f)
        if not d['t'][0]<=t<=d['t'][1]: continue
        P=[];A=[]
        for i in range(n+1):
            u=i/n; M=chef.grip('Right',max(0,t-span*(1-u))); P.append([M@V((0,-.004,.10+.255*w)) for w in(0,.5,.85,1)]); A.append([.0,.12*u*u,.55*u*u,.9*u*u])
        only(sheet('arc',P,A,m),f)
def aim(a,t): q=a.d['aim']; return q(t) if callable(q) else q
def guns(d,fr,T,chef,team,rifle):
    """eight rifles fire; every bullet meets the knife and leaves as sushi"""
    rng=random.Random(4); fm=glow('Flash',(1.,.55,.16),38.); brass=mat('Tracer',(1.,.50,.12),.3,emit=14); tm=glow('Tail',(1.,.55,.2),7.,True)
    V_=[];F_=[]
    for i in range(7): # a star of flame, pointing along -Y
        a=2*math.pi*i/7; L=.30 if i==0 else .13; c=len(V_); dr=V((math.cos(a)*.8,-.75,math.sin(a)*.8)).normalized() if i else V((0,-1,0)); s=dr.orthogonal().normalized()*.024; w=dr.cross(s); V_+=[tuple(s),tuple(w),tuple(-s),tuple(-w),tuple(dr*L)]; F_+=[(c+k,c+(k+1)%4,c+4) for k in range(4)]
    fme=bpy.data.meshes.new('flash'); fme.from_pydata(V_,[],F_); fme.materials.append(fm)
    kinds=['maki_','salmon','tuna','maki_','tamago']; n=0
    for i,a in enumerate(team):
        s=d['start']+i*.045%.3
        fl=link(bpy.data.objects.new('flash',fme)); fl.visible_shadow=False; l=bpy.data.lights.new('Fl','POINT'); l.color=(1,.6,.25); l.shadow_soft_size=.05; lo=link(bpy.data.objects.new('Fl',l)); shots=[s+k*d['every'] for k in range(d['n'])]
        for f in fr:
            t=T(f); on=any(0<=t-x<.08 for x in shots); M=rifle(a,t,aim(a,t),a.d['low'](t)); p=M@V((0,-.68,.066)); fl.matrix_world=Matrix.Translation(p)@M.to_3x3().to_4x4()@Matrix.Rotation(f*1.3,4,'Y'); fl.hide_render=not on; lo.location=p+V((0,-.1,0)); l.energy=60 if on else 0
            for x in('location','rotation_euler','hide_render'): fl.keyframe_insert(x,frame=f)
            lo.keyframe_insert('location',frame=f); l.keyframe_insert('energy',frame=f)
        for x in shots:
            M=rifle(a,x,aim(a,x),a.d['low'](x)); p0=M@V((0,-.75,.066)); c=chef.chest(x)[0]+V((rng.uniform(-.25,.25),0,rng.uniform(-.25,.30))); dr=(c-p0).normalized(); D=(c-p0).length-rng.uniform(.50,.75); t1=x+D/d['speed']; hit=p0+dr*D
            b=prim('cyl',V((0,0,0)),(.022,.022,.085),brass,bevel=0,seg=10); b.rotation_mode='QUATERNION'; b.rotation_quaternion=dr.to_track_quat('Z','X'); b.visible_shadow=False
            tl=sheet('tail',[[V((.010*math.cos(j*math.pi),0,-z*.55)) if j<1 or 1 else 0 for j in range(2)] for z in(0,.3,.6,1)],[[q,q] for q in(.8,.5,.2,0)],tm); tl.rotation_mode='QUATERNION'; tl.rotation_quaternion=b.rotation_quaternion
            o=K.sushi(kinds[n%5]); n+=1; side=1 if rng.random()<.5 else -1; v=V((side*rng.uniform(.5,1.9),rng.uniform(-1.1,.3),rng.uniform(.4,2.2))); ax=V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized(); w=rng.uniform(5,11)
            sp=[]
            for k in range(5):
                q=prim('sph',V((0,0,0)),(.012,.012,.012),mat('Spark2',(1,.7,.3),.4,emit=30),bevel=0,seg=6); sp.append((q,V((rng.gauss(0,1.6),rng.gauss(.6,1),rng.gauss(.4,1.3)))))
            for f in fr:
                t=T(f); on=x<=t<t1; p=p0+dr*d['speed']*max(0,min(t,t1)-x)
                for q in(b,tl): q.location=p; q.hide_render=not on; q.keyframe_insert('location',frame=f); q.keyframe_insert('hide_render',frame=f)
                tt=t-t1; o.hide_render=tt<0; tt=max(0,tt)*.8; o.location=hit+v*tt+V((0,0,-3.2*tt*tt)); o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(w*tt,*ax); e=1.75*min(1,.3+tt*9); o.scale=(e,e,e)
                for y in('location','rotation_axis_angle','scale','hide_render'): o.keyframe_insert(y,frame=f)
                for q,vv in sp:
                    s_=max(0,1-(t-t1)/.22) if t>=t1 else 0; q.location=hit+vv*max(0,t-t1); q.scale=(s_,)*3; q.keyframe_insert('location',frame=f); q.keyframe_insert('scale',frame=f)
def ring(d,fr,T):
    """a flat shock wave: centre, start, size, and the direction it faces"""
    m=glow('Ring',d.get('col',(1.,.80,.50)),d.get('power',4.),True); n=48; q=V(d.get('dir',(0,0,1))).to_track_quat('Z','X')
    for f in fr:
        t=T(f)-d['t']
        if not 0<=t<d.get('life',.38): continue
        u=t/d.get('life',.38); r=d['size']*(1-(1-u)**3)+.05; a=(1-u)**1.5*.22; w=.16*d['size']*(1-u*.5)
        only(sheet('ring',[[V(d['at'])+q@V((math.cos(2*math.pi*i/n)*(r-w*k),math.sin(2*math.pi*i/n)*(r-w*k),0)) for k in(0,.12,1)] for i in range(n+1)],[[0,a,0] for _ in range(n+1)],m),f)
def tornado(d,fr,T):
    """sushi, splinters and streaks of light circling a point"""
    rng=random.Random(9); c=V((*d['at'],0)); grow=lambda t:max(0.,min(1.,(t-d['t'])/.55))
    for i in range(d['n']):
        o=K.sushi(('salmon','tuna','maki_','tamago','maki_')[i%5]) if i%7 else K.slab(); h=rng.random(); a0=rng.uniform(0,6.28); w=rng.uniform(6.5,9.5); r=.55+1.25*h+rng.uniform(-.2,.25); ax=V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized(); s=rng.uniform(1.5,2.3); up=rng.uniform(.15,.5)
        for f in fr:
            t=T(f); g=grow(t-.25*h); a=a0+w*t; z=.12+(2.3*h+up*t)%2.55; o.location=c+V((r*math.cos(a)*(.5+.5*g),r*math.sin(a)*(.5+.5*g),z)); o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(a0+w*.8*t,*ax); o.scale=(s*g,)*3; o.hide_render=g<=0
            for y in('location','rotation_axis_angle','scale','hide_render'): o.keyframe_insert(y,frame=f)
    for i in range(d.get('streaks',9)):
        h=(i+.5)/9; R=.7+1.35*h; z=.15+2.3*h; a0=i*2.4; n=40; L=rng.uniform(1.8,3.4); m=glow('Streak'+str(i%3),((1.,.62,.70),(1.,.85,.6),(.65,.85,1.))[i%3],2.6,True); W=.022+.03*rng.random()
        o=sheet('streak',[[V((R*math.cos(L*k/n),R*math.sin(L*k/n),.22*k/n+j*W)) for j in(-1,0,1)] for k in range(n+1)],[[0,.75*(k/n)**2,0] for k in range(n+1)],m); o.location=c+V((0,0,z)); o.rotation_mode='XYZ'
        for f in fr: t=T(f); g=grow(t); o.rotation_euler=(0,0,a0+10.5*t); o.scale=(max(.01,g),)*2+(1,); o.hide_render=g<=0; [o.keyframe_insert(y,frame=f) for y in('rotation_euler','scale','hide_render')]
def extra(shot,fr,T,chef,team,key,rifle):
    if 'arcs' in shot: arcs(shot['arcs'],fr,T,chef)
    if 'guns' in shot: guns(shot['guns'],fr,T,chef,team,rifle)
    for d in shot.get('rings',[]): ring(d,fr,T)
    if 'tornado' in shot: tornado(shot['tornado'],fr,T)
