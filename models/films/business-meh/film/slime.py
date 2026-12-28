"""Everything that comes out of Business Meh: crusty tears, snot strings, bubbles, geysers, puddles, floods.
The meshes are named runner_* and get new points before every picture (R.tick), so nothing is key-framed."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from people import link, mat
from motion import curve, smooth
V=Vector; pi=math.pi
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v,(list,tuple)) else v
def snot(name='Snot',col=(.40,.50,.045),dark=(.17,.24,.012),light=(.74,.74,.26),sc=26):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,col,.10,Coat_Weight=1.,Specular_IOR_Level=.7); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[0].color=(*dark,1); e[1].position=.72; e[1].color=(*light,1); k=e.new(.50); k.color=(*col,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.006; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
def tears(): return snot('Tears',(.62,.58,.20),(.38,.27,.05),(.82,.80,.50),40)
def film_():
    m=bpy.data.materials.get('Bubble')
    if m: return m
    m=mat('Bubble',(.46,.60,.06),.04,Coat_Weight=1.); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.42; r.inputs[4].default_value=.95; L.new(w.outputs['Facing'],r.inputs[0]); L.new(r.outputs[0],p.inputs['Alpha']); return m
class Dyn:
    def __init__(s,name,n,F,m): 
        me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((n,3)).tolist(),[],F); me.materials.append(m); me.shade_smooth(); s.o=link(bpy.data.objects.new('runner_'+name,me)); s.me=me
    def set(s,P): s.me.vertices.foreach_set('co',np.asarray(P,np.float32).ravel()); s.me.update(); s.o.update_tag()
class Tubes(Dyn):
    """n round tubes of k rings"""
    def __init__(s,name,n,k,m,sides=8):
        s.n,s.k,s.q=n,k,sides; F=[]
        for i in range(n):
            o=i*k*sides; F+=[(o+a*sides+j,o+a*sides+(j+1)%sides,o+(a+1)*sides+(j+1)%sides,o+(a+1)*sides+j) for a in range(k-1) for j in range(sides)]
        super().__init__(name,n*k*sides,F,m)
    def set(s,P,R):
        P=np.asarray(P,float).reshape(s.n,s.k,3); R=np.asarray(R,float).reshape(s.n,s.k); T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; ref=np.where(np.abs(T[:,:1,2:])<.8,np.array([0,0,1.]),np.array([1.,0,0])); A=np.cross(T,np.broadcast_to(ref,T.shape)); A/=np.linalg.norm(A,axis=2,keepdims=True)+1e-9; B=np.cross(T,A); a=np.arange(s.q)*2*pi/s.q
        super().set(P[:,:,None]+R[:,:,None,None]*(A[:,:,None]*np.cos(a)[:,None]+B[:,:,None]*np.sin(a)[:,None]))
def headm(a,t):
    """head space of a figure (rest) to the world"""
    G,P=a.solve(t); return a.world(t)@Matrix.Translation(P['Head'])@G['Head'].to_4x4()@Matrix.Translation(-a.head['Head'])
def app(M,P): M=np.array(M); return np.asarray(P)@M[:3,:3].T+M[:3,3]
NOS=[(s*.0085,-.1660,.1365) for s in(-1,1)]
class Weep:
    """amounts over time: cry (0..1.5 length of the tear tracks), hang (how long the strings get, metres), snot (0..1)"""
    def __init__(s,R,a,cry=0.,snot_=0.,hang=.10,floor=-9.,bubble=(),jet=0.,jetn=None,seed=1,slow=lambda t:t,jetv=(3.2,1.0)):
        h=a.p; s.a=a; s.cry,s.sn,s.hang,s.floor,s.jet,s.slow,s.jv=cry,snot_,hang,floor,jet,slow,jetv; r=random.Random(seed); K=h.K; s.K=K; s.tr=[]
        def track(pts,off,rad,which): 
            P=[]; q=np.array(pts,float); u=np.linspace(0,1,22); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; d/=d[-1]
            for x in u: p=np.array([np.interp(x,d,q[:,i]) for i in range(3)]); P.append(h.snap(p,off))
            P=np.array(P); 
            for _ in range(3): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
            s.tr.append(dict(P=np.array([tuple(h.P_(p)) for p in P]),r=rad*K,w=which,o=r.random(),T=r.uniform(1.5,2.4),L=r.uniform(.65,1.2)))
        for sx in(-1,1):
            track([(sx*.027,-.121,.150),(sx*.032,-.125,.135),(sx*.040,-.118,.118),(sx*.043,-.105,.098),(sx*.040,-.095,.080),(sx*.034,-.095,.066)],.0010,.0046,'t'); track([(sx*.048,-.112,.144),(sx*.058,-.095,.125),(sx*.062,-.080,.105),(sx*.056,-.068,.085),(sx*.050,-.062,.070)],.0008,.0036,'t'); track([(sx*.068,-.095,.150),(sx*.075,-.068,.130),(sx*.073,-.050,.108),(sx*.062,-.040,.085)],.0006,.0026,'t')
            track([(sx*.0085,-.166,.1355),(sx*.0105,-.164,.126),(sx*.0135,-.160,.114),(sx*.0150,-.157,.1035)],.0012,.0040,'s')
        s.tt=[x for x in s.tr if x['w']=='t']; s.ss=[x for x in s.tr if x['w']=='s']; s.D={}
        for nm,L,m in(('tears',s.tt,tears()),('snot',s.ss,snot())): s.D[nm]=(Tubes(nm+'T',len(L),22,m),Tubes(nm+'S',len(L)*2,20,m),Tubes(nm+'D',len(L)*2,8,m),L)
        s.bub=[]
        for b in bubble: o=bpy.data.meshes.new('b'); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=28,ring_count=16); q=bpy.context.object; q.name='runner_bub'; q.data.materials.append(film_()); q.data.shade_smooth(); P=np.array([tuple(v.co) for v in q.data.vertices]); dr=[(V((r.gauss(0,1),r.gauss(0,1),r.gauss(.4,1))).normalized()*r.uniform(.5,1.9),r.uniform(.003,.009)) for _ in range(34)]; s.bub.append((b,q,P,Tubes('pop',34,6,snot(),6),dr))
        if jet: s.jt=Tubes('jet',4,46,snot(),10); s.bl=Tubes('jetdrop',90,6,snot(),6); s.rn=np.random.default_rng(seed); s.off=s.rn.normal(size=(90,3)); s.of=s.rn.random((90,3))
        R.tick.append(s.tick)
    def ends(s,t): return s.a
    def tick(s,t):
        a=s.a; M=headm(a,t); 
        for nm,(T,S,Dp,L) in s.D.items():
            am=max(0.,ev(s.cry if nm=='tears' else s.sn,t)); H=ev(s.hang,t); PP=[];RR=[];SP=[];SR=[];DP=[];DR=[]
            for i,x in enumerate(L):
                W=app(M,x['P']); u=np.linspace(0,1,22); e=min(1,max(1e-3,am*1.25-(.12*i if nm=='tears' else 0))); w=np.array([np.interp(u*e,u,W[:,j]) for j in range(3)]).T; r=x['r']*min(1,am*2)*(.72+.34*np.sin(u*9*e-t*5+i*2)+.25*np.sin(u*23*e-t*8+i))*np.minimum(1,(1-u)*9+.45)*(e>.02); PP.append(w); RR.append(np.maximum(r,0))
                for c in(0,1):       # what hangs off the end, twice, out of step
                    j=21 if c==0 else (15 if nm=='tears' else 9); p0=w[j]; ph=t/x['T']+x['o']+.5*c; k=ph%1; n=int(ph); Lm=H*x['L']*(1 if c==0 else .6)*(1.35 if nm=='snot' else 1)*(.8+.4*abs(math.sin(n*7.3+i))); on=(e>.95 if nm=='tears' else e>.6)*min(1,am); l=Lm*(.10+.90*(k/.78)**1.7 if k<.78 else 1-.9*smooth((k-.78)/.08)); l=min(l,max(.002,p0[2]-s.floor)); v=np.linspace(0,1,20); sw=np.array([math.sin(t*3.1+i*1.7+c),math.cos(t*2.7+i+c*2),0])*.16*l; bulb=x['r']*(1.25+.5*k)
                    P=p0+np.outer(v,[0,0,-l])+np.outer(v**2,sw); r=x['r']*(.20+.75*np.exp(-v*7))/(1+l*3)+bulb*np.exp(-((v-.93)/.055)**2/ (1.) )*min(1,l/.03); r[-1]*=.05; SP.append(P); SR.append(r*on)
                    tf=(k-.78)*x['T']; y=np.linspace(-1,1,8); q=p0+np.array([0,0,-Lm-4.9*max(0,tf)**2]); ok=k>=.78 and q[2]>s.floor and on; DP.append(q+np.outer(y,[0,0,.022])); DR.append(np.sqrt(np.maximum(0,1-y**2))*x['r']*1.7*ok)
            T.set(PP,RR); S.set(SP,SR); Dp.set(DP,DR)
        for b,o,P,Tb,dr in s.bub:
            k,sd=b['r'],b.get('side',1); tp=b['pop']; n0=np.array(M@s.a.p.P_((sd*.0085,-.168,.134))); R3=np.array(M.to_3x3())
            r=max(1e-4,ev(k,t)*(1+.05*math.sin(t*19))) if t<tp else 1e-5; c=n0+R3@np.array([sd*.15*r,-.93*r,-.10*r]); q=np.array([1+.05*math.sin(t*13),1.,1-.05*math.sin(t*13)]); o.data.vertices.foreach_set('co',(c+P*r*q).astype(np.float32).ravel()); o.data.update(); o.update_tag()
            Mp=headm(s.a,tp); rr=ev(k,tp); c=np.array(Mp@s.a.p.P_((sd*.0085,-.168,.134)))+np.array(Mp.to_3x3())@np.array([0,-.93*rr,0]); DP=[];DR=[]; z=np.linspace(-1,1,6)
            for d,sz in dr: w=max(0,t-tp); p=c+np.array(d)*rr+np.array(d)*w*1.2+np.array([0,0,-4.9*w*w]); DP.append(p+np.outer(z,np.array(d)*.012)); DR.append(np.sqrt(np.maximum(0,1-z**2))*sz*(0<w<.9 and p[2]>s.floor))
            Tb.set(DP,DR)
        if s.jet: s.jets(t)
    def jets(s,t):
        """from both eyes and both nostrils, as from a fire hose"""
        tau=s.slow(t); SRC=[((-.05,-.120,.178),(-.55,-1,.62)),((.05,-.120,.178),(.55,-1,.62)),((-.0085,-.168,.134),(-.22,-1,-.05)),((.0085,-.168,.134),(.22,-1,-.05))]; PP=[];RR=[]; n=46; Tm=.75; ages=np.linspace(0,Tm,n)
        for i,(p,d) in enumerate(SRC):
            d=np.array(d)/np.linalg.norm(d); P=np.zeros((n,3)); r=np.zeros(n); sp=s.jv[0]*(1. if i<2 else .8)
            for j,ag in enumerate(ages):
                t0=max(0,t-ag); M=headm(s.a,round(t0*24)/24); am=ev(s.jet,t-ag) if t-ag>=0 else 0; q=np.array(M@s.a.p.P_(p)); v=np.array(M.to_3x3())@d*sp*(.55+.45*am)*(1+.10*math.sin(t0*21+i)); P[j]=q+v*ag+np.array([.05*math.sin(t0*17+i*2)*ag*3,0,-4.9*ag*ag]); r[j]=(.010 if i<2 else .0085)*s.K*am*(1+.45*math.sin(j*.9-t*30+i)+.3*math.sin(j*2.3-t*41))*(1+ag*1.1)*(P[j,2]>s.floor)
            r[-1]=0; PP.append(P); RR.append(np.maximum(r,0))
        s.jt.set(PP,RR); DP=[];DR=[]; z=np.linspace(-1,1,6)
        for k in range(90):
            ag=(t*1.3+s.of[k,0])%1*.8; i=k%4; p,d=SRC[i]; t0=t-ag; am=ev(s.jet,t0) if t0>0 else 0; M=headm(s.a,round(max(0,t0)*24)/24); d=np.array(d)/np.linalg.norm(d)+s.off[k]*.16; v=np.array(M.to_3x3())@d*s.jv[0]*(.6+.5*s.of[k,1]); q=np.array(M@s.a.p.P_(p))+v*ag+np.array([0,0,-4.9*ag*ag]); DP.append(q+np.outer(z,v/np.linalg.norm(v))*.018); DR.append(np.sqrt(np.maximum(0,1-z**2))*(.004+.009*s.of[k,2])*(am>.2)*(q[2]>s.floor))
        s.bl.set(DP,DR)
class Sheet:
    """slime lying on something: h(X,Y,t) thickness in metres; where it is zero it hides just below the top"""
    def __init__(s,R,x0,x1,y0,y1,z,res,h,m=None,name='sheet',edge=False):
        nx,ny=int((x1-x0)/res)+1,int((y1-y0)/res)+1; s.X,s.Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'); s.z,s.h=z,h; F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]; s.d=Dyn(name,nx*ny,F,m or snot()); R.tick.append(s.tick)
    def tick(s,t): h=s.h(s.X,s.Y,t); s.d.set(np.stack([s.X,s.Y,s.z+np.where(h>1e-4,h,-.004)],-1).reshape(-1,3))
def lumps(X,Y,t=0,s=1.): return .5*np.sin(X*17*s+1.3*np.sin(Y*11*s)+t*.7)+.5*np.sin(Y*19*s+1.7*np.sin(X*13*s+1)-t*.5)
def pool(cs,th=.012,wob=.22):
    """a puddle that grows out of several places: cs=[(x,y,radius over time)]"""
    def h(X,Y,t):
        f=np.full(X.shape,-9.)
        for i,(x,y,r) in enumerate(cs):
            R=max(1e-3,ev(r,t)); a=np.arctan2(Y-y,X-x); d=np.hypot(X-x,Y-y); q=R*(1+wob*(.5*np.sin(3*a+i)+.35*np.sin(5*a+2*i+t*.4)+.25*np.sin(8*a+i*3))); f=np.logaddexp(f*30,(q-d)*30)/30
        return th*np.sqrt(np.clip(f/.03,0,1))*(1+.30*lumps(X,Y,t))*(f>0)
    return h
def splat(at,nrm=(0,-1,0),r=.05,seed=0,m=None):
    """a gob of it stuck on something (place in rest space, then h.rigid)"""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=14); o=bpy.context.object; o.name='gob'; q=V(nrm).to_track_quat('Z','Y').to_matrix(); g=random.Random(seed); ph=[g.uniform(0,6) for _ in range(3)]
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); k=1+.16*math.sin(2*a+ph[0])+.13*math.sin(3*a+ph[1])+.10*math.sin(7*a+ph[2]); c=V((v.co.x*k*r,v.co.y*k*r,v.co.z*r*.30)); w=q@c; w.z-=max(0,-(w.z))*.5; v.co=w+V(at)
    o.data.materials.append(m or snot()); o.data.shade_smooth(); return o
