"""props_.py : what they hold, and the rats of Can't Stop the Magic."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, place as PL, food as FD, rats as RT, props as K
from base import mat, link, mesh, lathe, empty
from people import prim
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation
def boards(R):
    """each has a board standing on its tail beside the right hand"""
    for i,w in enumerate('mbd'):
        if w in R.A: a=R.A[w]; o=FD.board(); x,y=a.at.x,a.at.y; o.matrix_world=Tr((x-.05,y+.36,PL.RR+.42))@Matrix.Rotation(pi/2+.10,4,'X')@Matrix.Rotation(pi*.0,4,'Y')
def _book():
    import lovely; return lovely.book(True)
def _two(R,w,o,off=(0,0,0),flat=0.,turn=0.):
    a=R.A[w]
    for f in R.fr:
        t=R.T(f); L,Q=(a.grip(S,t).translation for S in('Left','Right')); c=(L+Q)/2; c0,Mc=a.chest(t); hd=a.mouth(t)+V((0,0,.05)); x=(L-Q).normalized(); nn=(hd-c).normalized(); y=(nn-x*nn.dot(x)).normalized(); z=x.cross(y); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=c; R.key(o,M@Tr(off)@Matrix.Rotation(math.radians(flat),4,'X'),f)
def hold_book(R,w): o=_book(); _two(R,w,o,(0,0,.06)); R.book=o; return o
def prone_book(R):
    """he has not stopped reading"""
    o=_book(); _two(R,'f',o,(0,0,.07)); R.book=o
def pts(a,bone,rest,t): return a.point(bone,rest,t)
def sprinkle(R,w,n=50,seed=3):
    """cheese and lettuce on somebody's helmet and shoulders"""
    a=R.A[w]; h=a.p; sk=h.sk; r=random.Random(seed); L=[]; B=a.head
    for i in range(n):
        q=r.choice(('shred','shred','shred','shred','leaf','tomato')); o=FD.obj(FD.piece(q,r.randrange(6))); sc=r.uniform(1.0,1.5)
        if i<n*.55: an=r.uniform(0,2*pi); e=r.uniform(.15,1.)*pi/2; rx,ry=sk['w']+.022,(sk['b']-sk['f'])/2+.030; p=V((rx*cos(an)*cos(e)**.75,sk['y']+ry*sin(an)*cos(e)**.75,sk['top']-.066+.106*sin(e))); b='Head'
        else: sx=r.choice((-1,1)); x=sx*r.uniform(.07,.17); p=V((x,B['LeftArm'].y+r.uniform(-.03,.04),B['LeftArm'].z+.085-.25*max(0,abs(x)-.09))); b='Spine2'
        L.append((o,b,p,Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Rotation(r.uniform(-.4,.4),4,'X')@Matrix.Scale(sc,4)))
    def tick(t):
        for o,b,p,M in L: o.matrix_world=Tr(a.point(b,p,t))@M
    R.TICK.append(tick)
def snow(R,at,n=120,box=1.2):
    from skate import Rain
    r=random.Random(4); Rain(R,[(r.uniform(-.8,2.4),(at[0]+r.uniform(-.9,.5),at[1]+r.uniform(-box,box),at[2]+r.uniform(-.2,.2)),(r.uniform(-.2,.2),r.uniform(-.2,.2),0),r.choice(('shred',)*6+('leaf',)),r.randrange(6)) for _ in range(n)],slow=.55,g=3.)
def lunch(R):
    """a leaf on his head and one on the page"""
    a=R.A['f']; h=a.p; r=random.Random(2); L=[]
    for i,(x,y,z) in enumerate(((.035,-.01,-.012),(-.03,.02,-.014),(.0,-.04,-.016))): o=FD.obj(FD.piece(('leaf','shred','shred')[i],i)); L.append((o,V((x,h.sk['y']+y,h.sk['top']+z)),1.9 if not i else 1.5))
    P=[(FD.obj(FD.piece(q,i)),V(((x:=r.uniform(-.15,.15)),.016+.31*abs(x),r.uniform(-.06,.10)))) for i,q in enumerate(('leaf','tomato','shred','shred','shred','beef'))]
    def tick(t):
        for o,p,s in L: o.matrix_world=Tr(a.point('Head',p,t))@Matrix.Scale(s,4)
        for i,(o,p) in enumerate(P): o.matrix_world=R.book.matrix_world@Tr(p)@Matrix.Rotation(-pi/2,4,'X')@Matrix.Rotation(i*1.3,4,'Z')@Matrix.Scale(1.4,4)
    R.TICK.append(tick)
def eyes(R):
    m=mat('EyeShine',(1.,.62,.20),.3,emit=5.); r=random.Random(11); L=[]
    for i in range(34):
        y=PL.DRAIN.y+r.uniform(.30,1.3); a=r.uniform(0,2*pi); q=r.uniform(0,.74)*PL.DR; c=V((PL.DRAIN.x+q*cos(a),y,PL.DRAIN.z-.06+q*sin(a)*.8)); k=r.uniform(.8,1.2); pr=[prim('sph',c+V((sx*.028*k,0,0)),(.021*k,)*3,m,seg=10) for sx in(-1,1)]; L.append((pr,.0 if i==0 else .7+r.uniform(0,.55)))
    R.TICK.append(lambda t:[setattr(o,'hide_render',t<t0) for p,t0 in L for o in p])
def pour(R,n=34):
    """one comes out and has a look. Then the others"""
    r=random.Random(7); D=PL.DRAIN; Q=[(1.45+r.uniform(0,1.1),r.uniform(-.26,.26),r.uniform(-.9,.9),r.random(),r.uniform(1.9,2.6)) for _ in range(n)]
    def w(i,t):
        if i==0:
            y=D.y+.75-1.5*min(1,max(0,(t-.35)/.85)) if t<1.75 else D.y-.75-2.4*(t-1.75); run=.35<t<1.2 or t>1.75; x=D.x-.11; z=PL.GZ; a=.15*math.sin(t*9)*(not run); return Tr((x,y,z))@Matrix.Rotation(.12+a,4,'Z'),RT.gait(t*3.6) if run else 'stand'
        t0,x,dx,ph,v=Q[i]; u=v*(t-t0)
        if u<-.6: return None
        y=D.y+.9-u; k=max(0,min(1,(D.y-y)/1.5)); z=PL.GZ+(0 if y<D.y-.05 else .0); return Tr((D.x+x+dx*k,y,z+.03*abs(math.sin((t*3.8+ph)*pi))))@Matrix.Rotation(-math.atan2(dx,1.5)*(-1)*(y<D.y),4,'Z'),RT.gait(t*3.8+ph)
    R.sw=RT.Swarm(R,n,w,1.5,5)
def surf(x,y,ahead=1,pose='run',hop=0.,dy=0.):
    """a rat on the curve at arc length x, running towards ahead (+1: +X)"""
    p,n=PL.prof(x); tx=V((n.z,0,-n.x))*ahead; f=(tx+V((0,dy,0))).normalized(); X=f.cross(n).normalized()*-1; M=Matrix((X,-f,n)).transposed(); 
    if M.determinant()<0: M=Matrix((-X,-f,n)).transposed()
    M=M.to_4x4(); M.translation=V((p.x,y,p.z))+n*(hop+.004); return M
def wave(R,n,S):
    """a wave of rats behind him: S(t) is where he is on the curve, and they are where he was a moment ago"""
    r=random.Random(3); Q=[(.16+.95*r.random()**.9,r.uniform(-1.45,1.45),r.random(),r.uniform(-.25,.25)) for _ in range(n)]
    def w(i,t):
        d,y,ph,o=Q[i]; u=t-d; s=S(u)*.97+o; v=S(u+.03)-S(u-.03); g=max(-1,min(1,v/.06)); y=y*(.42+.75*d); s=max(-PL.L_+.15,min(PL.L_-.15,s)); M=surf(s,y,1,'run',.05*abs(sin((t*3.6+ph)*pi)),.10*sin(ph*9)); return M@Matrix.Rotation(pi*(1-g)/2,4,'Z'),RT.gait(t*3.6+ph)
    R.sw=RT.Swarm(R,n,w,1.4)
def comet(R,n=40):
    """they fly after him in one long tail"""
    r=random.Random(6); Q=[(u:=(i/n)**.8,r.gauss(0,.16+.34*u),r.gauss(0,.20+.20*u),r.uniform(-25,25)) for i in range(n)]
    def w(i,t):
        u,a,b,c=Q[i]; c0=V((2.3-.55*t,0,3.95+.1*t)); x=.30+3.1*u; p=c0+V((x,b*.9,.05-.10*x-.28*x*x+a+.05*sin(t*1.7+i)))+V((-.10,0,.05))*t; sl=-(.10+.56*x); d=V((-1,0,-sl)).normalized(); X=V((0,1,0)); up=V((-d.z,0,d.x)); up=up if up.z>0 else -up; M=Matrix((up.cross(d)*1.,-d,up)).transposed()
        if M.determinant()<0: M=Matrix((-(up.cross(d)),-d,up)).transposed()
        return Tr(p)@M.to_4x4()@Matrix.Rotation(math.radians(c),4,'Y')@Matrix.Rotation(math.radians(c*.4),4,'X'),'leap' if (i+int(t*6))%3 else 'run'
    R.sw=RT.Swarm(R,n,w,1.45,4)
def eaten(R,tl=.70,tr=1.55):
    """they catch up; the left taco goes at tl, the right one at tr"""
    a=R.A['t']; h=a.p; r=random.Random(5)
    for f in R.fr:
        t=R.T(f); R.hide(h.parts['tacoLeft'],t<tl,f); R.hide(h.parts['tacoRight'],t<tr,f); R.hide(h.parts['feet'],True,f)
    f=lambda S,t:a.point(S+'Foot',a.head[S+'Foot'].lerp(a.head[S+'ToeBase'],.6)+V((0,0,.03)),t)
    Q=[('Right',(-.30,-.02,.03),96,10,'leap'),('Right',(.10,-.30,-.02),150,18,'leap'),('Right',(-.12,-.28,-.10),200,34,'stand'),('Right',(.26,.06,-.12),-70,30,'leap'),('Left',(.40,-.10,-.08),-78,24,'leap'),('Left',(.04,-.28,-.20),170,50,'leap'),('Left',(-.24,-.16,-.16),112,34,'leap')]
    K_=[(link(bpy.data.objects.new('rat',RT.mesh(p))),S,V(o),y,q,.05+.07*i) for i,(S,o,y,q,p) in enumerate(Q)]
    def tick(t):
        for i,(o,S,p,y,q,t0) in enumerate(K_):
            u=min(1,max(0,(t-t0+.25)/.50)); u=u*u*(3-2*u); te=tl if S=='Left' else tr; away=max(0,t-te-.05); c=f(S,t)+p*(1+1.5*(1-u))+V((0,0,-.55*(1-u)))+V((p.x*.9,0,-.25))*away-V((0,0,.55))*away**2
            j=.016*sin(t*31+i*2)*(u>.95 and away==0); o.matrix_world=Tr(c+V((j,0,j*.6)))@Matrix.Rotation(math.radians(y),4,'Z')@Matrix.Rotation(math.radians(-q+30*away),4,'X')@Matrix.Scale(1.15,4)
    R.TICK.append(tick)
    from skate import Rain
    for te,S in((tl,'Left'),(tr,'Right')):
        L=[]
        for i in range(75): c=f(S,te); big_=i<45; L.append((te+r.uniform(-.02,.05) if big_ else te-r.uniform(.05,.45),c+V((r.uniform(-.16,.16),r.uniform(-.14,.10),r.uniform(-.06,.08))),(r.gauss(0,1.3),r.gauss(-.3,.9),r.gauss(.7,.9)),r.choice(('shard','shard','shard','shred','leaf','tomato','beef')),r.randrange(6)))
        Rain(R,L,slow=.40,floor=False)
def barefoot(R): h=R.A['t'].p; h.parts['feet'].hide_render=False; h.parts['tacoLeft'].hide_render=True; h.parts['tacoRight'].hide_render=True
def bib(R):
    import cust as CU; h=R.A['f'].p
    if 'bib' not in h.parts: CU.napkin(h,'outfit_male_elegantsuit01')
def plate(R):
    w=mat('PlateW',(.93,.92,.88),.15,Coat_Weight=1.); o=lathe([(0,0),(.075,0),(.085,.006),(.145,.020),(.150,.024),(.143,.025),(.083,.012),(0,.009)],w,56,'plate'); o2=lathe([(.126,.0205),(.132,.0222)],mat('PlateR',(.10,.18,.50),.2),56,'pr',o,False); a=R.A['f']
    for f in R.fr: t=R.T(f); L,Q=(a.grip(S,t).translation for S in('Left','Right')); R.key(o,Tr((L+Q)/2+V((0,-.03,.045)))@Matrix.Rotation(.12,4,'X'),f)
def shade(R,at,r):
    """his shadow, getting bigger: a card the camera cannot see"""
    n=24; o=mesh('shade',[(at[0]+r*.55*cos(2*pi*i/n)*(1+.5*abs(cos(2*pi*i/n))),at[1]+r*.45*sin(2*pi*i/n),3.0) for i in range(n)],[tuple(range(n))],mat('Sh',(0,0,0),1.),False); o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False; s=V((-.34,-.72,.60)).normalized(); o.location=s*(0)+V((s.x/s.z*3.0*.95,s.y/s.z*3.0*.95,0))
def dustmat(i,c):
    """dust: thick in the middle of every puff and nothing at its edge"""
    m=bpy.data.materials.new('Dust%d'%i); m.use_nodes=True; n,l=m.node_tree.nodes,m.node_tree.links; p=n['Principled BSDF']; p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=1.; p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=.18
    w=n.new('ShaderNodeLayerWeight'); w.inputs['Blend'].default_value=.5; inv=n.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1.; l.new(w.outputs['Facing'],inv.inputs[1]); po=n.new('ShaderNodeMath'); po.operation='POWER'; po.inputs[1].default_value=1.7; l.new(inv.outputs[0],po.inputs[0])
    tx=n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=5.; tx.inputs['Detail'].default_value=3.; g=n.new('ShaderNodeNewGeometry'); l.new(g.outputs['Position'],tx.inputs['Vector']); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.36; mr.inputs[2].default_value=.62; mr.inputs[3].default_value=.12; mr.inputs[4].default_value=1.; l.new(tx.outputs[0],mr.inputs[0])
    k1=n.new('ShaderNodeMath'); k1.operation='MULTIPLY'; l.new(po.outputs[0],k1.inputs[0]); l.new(mr.outputs[0],k1.inputs[1]); k2=n.new('ShaderNodeMath'); k2.operation='MULTIPLY'; l.new(k1.outputs[0],k2.inputs[0]); k2.inputs[1].default_value=.5
    bf=n.new('ShaderNodeMath'); bf.operation='SUBTRACT'; bf.inputs[0].default_value=1.; l.new(g.outputs['Backfacing'],bf.inputs[1]); k3=n.new('ShaderNodeMath'); k3.operation='MULTIPLY'; l.new(k2.outputs[0],k3.inputs[0]); l.new(bf.outputs[0],k3.inputs[1]); l.new(k3.outputs[0],p.inputs['Alpha']); return m,k2.inputs[1]
def cloud(R,at,k=1.,t0=0.,n=170,fade=.75):
    """a cloud of dust and salad that bursts at second t0, hangs and thins out"""
    from skate import Rain
    r=random.Random(9); P=[]; bpy.context.scene.cycles.transparent_max_bounces=40; R.sc.cycles.transparent_max_bounces=40
    for i in range(34): a=r.uniform(0,2*pi); q=k*r.uniform(0,1)**.6; s=r.uniform(.24,.50)*k*(1.15-.5*q/k); m,al=dustmat(i,r.choice(((.86,.83,.76),(.80,.76,.68),(.90,.88,.82)))); o=prim('sph',(0,0,0),(1,1,1),m,seg=24); o.data.transform(o.matrix_basis); o.matrix_world=Matrix(); o.visible_shadow=False; P.append((o,al,V((q*cos(a)*1.25,q*sin(a)*.8,r.uniform(-.15,.75)*k*(1.1-.7*q/k))),s,r.uniform(.45,.80),r.uniform(0,6)))
    def tick(t):
        u=t-t0
        for o,m,p,s,al,ph in P:
            o.hide_render=u<0; e=1-math.exp(-7*max(0,u)); g=e*(1+.16*max(0,u)); c=V(at)+p*g+V((.03*sin(u*2+ph),0,.10*max(0,u))); o.matrix_world=Tr(c)@Matrix.Diagonal((2*s*g+.01,2*s*g+.01,1.7*s*g+.01,1)); m.default_value=al*math.exp(-max(0,u-.35)*fade)
    R.TICK.append(tick)
    L=[]
    for i in range(n): a=r.uniform(0,2*pi); v=r.uniform(.6,2.9)*k**.5; L.append((t0+r.uniform(0,.06),V(at)+V((r.uniform(-.3,.3),r.uniform(-.3,.3),0)),(v*cos(a),v*sin(a)*.8,r.uniform(1.5,5.2)),r.choice(('leaf','leaf','shred','tomato','shred','beef','shard')),r.randrange(6)))
    Rain(R,L,1.25,slow=.75)
def audience(R):
    """rats along the left edge, chewing"""
    r=random.Random(8)
    for i in range(13): RT.put((-PL.LIP-.13-r.uniform(0,.08),-2.5+.40*i+r.uniform(-.08,.08),PL.RR+.006),yaw=90+r.uniform(-22,22),pose='stand',s=r.uniform(1.3,1.7)) if 0 else chew(R,i,r); o=FD.obj(FD.piece(('shard','leaf','shred')[i%3],i)); o.matrix_world=Tr((-PL.LIP+.14,-2.5+.40*i,PL.RR+.075))@Matrix.Scale(1.5,4)
def chew(R,i,r):
    o=link(bpy.data.objects.new('rat',RT.mesh('stand'))); M=Tr((-PL.LIP-.13-r.uniform(0,.08),-2.5+.40*i+r.uniform(-.08,.08),PL.RR+.006))@Matrix.Rotation(math.radians(90+r.uniform(-22,22)),4,'Z'); s=r.uniform(1.3,1.7); R.TICK.append(lambda t:setattr(o,'matrix_world',M@Matrix.Rotation(.05*sin(t*17+i*2),4,'X')@Matrix.Scale(s,4)))
def sign(R,at,t0,t1):
    """the rules, which shake when he lands on them"""
    e=PL.rules(at); R.TICK.append(lambda t:setattr(e,'rotation_euler',(.0,.030*math.sin((t-t0)*34)*math.exp(-(t-t0)*3)*(t>t0)+.012*math.sin(t*70)*(t0<t<t1),0)))
