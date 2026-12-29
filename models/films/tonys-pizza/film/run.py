"""The one long red carpet that joins the courthouse and the bank. Runner(points or fn(t)) follows a centre line; ripples and the woven pattern travel along it when it is pulled."""
import bpy, math, numpy as np
from mathutils import Vector
from people import link, mat
from motion import smooth
V=Vector
def rug_mat():
    m=mat('Runner',(.36,.016,.022),.95,Sheen_Weight=.4); t=m.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeUVMap'); mp=N.new('ShaderNodeMapping'); mp.name='scroll'; L.new(c.outputs[0],mp.inputs[0]); x=N.new('ShaderNodeSeparateXYZ'); L.new(mp.outputs[0],x.inputs[0])
    def M(op,a,b=None,c_=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b,c_)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L.new(v,n.inputs[i])
        return n.outputs[0]
    a=M('ABSOLUTE',x.outputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; L.new(a,r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.33,.014,.020,1); e[1].position=.806; e[1].color=(.62,.38,.09,1)
    for p,q in((.88,(.33,.014,.020,1)),(.92,(.62,.38,.09,1)),(.944,(.20,.008,.012,1))): k=e.new(p); k.color=q
    f=M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',x.outputs[1],1.1)),.5)); d=M('ADD',M('DIVIDE',a,.34),M('DIVIDE',f,.16)); g=M('MULTIPLY',M('LESS_THAN',d,1.),M('GREATER_THAN',d,.62)); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(g,y.inputs[0]); L.new(r.outputs[0],y.inputs[6]); y.inputs[7].default_value=(.62,.38,.09,1); L.new(y.outputs[2],N['Principled BSDF'].inputs['Base Color'])
    return m,mp
class Runner:
    def __init__(s,path,W=.6,step=.05,scroll=None,rip=None,wide=None,side=None,wave=1.05,amp=.10,flip=1):
        """path: points, or fn(t)->points (then no resampling). scroll(t): metres pulled. rip(t): 0..1 how much it ripples. wide(i array 0..1)->width factor. side: fixed sideways direction"""
        s.path=path; s.W=W; s.scroll=scroll; s.rip=rip; s.side=side; s.wave=wave; s.amp=amp; s.fn=callable(path); s.wide=wide; s.flip=flip
        if not s.fn:
            P=np.array(path,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.arange(0,d[-1]+1e-6,step); s.P=np.stack([np.interp(q,d,P[:,k]) for k in range(3)],1)
            k=np.hanning(13); k/=k.sum(); s.P=np.stack([np.convolve(np.pad(s.P[:,i],6,mode='reflect',reflect_type='odd'),k,'valid') for i in range(3)],1)
        G=s.grid(0); n,m=G.shape[:2]; s.n,s.m=n,m; me=bpy.data.meshes.new('runner'); me.from_pydata(G.reshape(-1,3).tolist(),[],[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n-1) for j in range(m-1)]); u=me.uv_layers.new(); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); c=s.cen(0); q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; uv=np.stack([np.tile(np.linspace(-1,1,m),n),np.repeat(q,m)],1); u.data.foreach_set('uv',uv[vi].ravel()); mt,s.map=rug_mat(); me.materials.append(mt); me.shade_smooth(); s.o=link(bpy.data.objects.new('runner',me)); z=s.o.modifiers.new('t','SOLIDIFY'); z.thickness=.012; z.offset=1; z.use_even_offset=False; s.moves=bool(scroll or rip or s.fn)
    def cen(s,t): return np.array(s.path(t),float) if s.fn else s.P
    def grid(s,t):
        C=s.cen(t).copy(); n=len(C); q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; T=np.gradient(C[:,:2],axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; S=np.stack([-T[:,1],T[:,0],0*T[:,0]],1) if s.side is None else np.tile(np.array(s.side,float),(n,1)); w=s.W*(s.wide(q) if s.wide else np.ones(n)); m=9; x=np.linspace(-1,1,m); G=C[:,None]+S[:,None]*(x[None,:,None]*w[:,None,None])
        a=s.rip(t) if s.rip else 0
        if a>1e-3: ph=2*math.pi*(q/s.wave-s.flip*(s.scroll(t) if s.scroll else 0)/s.wave*.9); G[:,:,2]+=(a*s.amp*np.maximum(0,np.sin(ph))**2*(.75+.25*np.sin(q*1.7)))[:,None]*(1-.25*x[None]**2)
        G[:,:,2]+=.003; return G
    def tick(s,t):
        s.map.inputs['Location'].default_value[1]=-s.flip*(s.scroll(t) if s.scroll else 0)
        if s.rip or s.fn: me=s.o.data; me.vertices.foreach_set('co',s.grid(t).astype(np.float32).ravel()); me.update()
# ------- the way through the bank: from the doors to the counter
BANK=[(-8.9,-.45,.0),(-6.8,-.46,.0),(-5.4,-.72,0),(-4.4,-1.0,0),(-3.4,-1.10,0),(1.2,-1.10,0)]
def _arc(P):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.arange(0,d[-1],.05); Q=np.stack([np.interp(q,d,P[:,k]) for k in range(3)],1); k=np.hanning(25); k/=k.sum(); return q,np.stack([np.convolve(np.pad(Q[:,i],12,mode='reflect',reflect_type='odd'),k,'valid') for i in range(3)],1)
_Q=_arc(BANK)
def bank_at(s):
    """a place s metres in from the doors -> (x, y, heading in radians); before the doors it goes straight on"""
    q,P=_Q; f=lambda u:np.array([np.interp(u,q,P[:,0]) if u>0 else P[0,0]+u,np.interp(u,q,P[:,1])]); a=f(s); b=f(s+.1); return float(a[0]),float(a[1]),math.atan2(b[1]-a[1],b[0]-a[0])
def pile(at,turn,k=1.,seed=0):
    """carpet that has already been pulled, dropped in folds"""
    r=np.random.default_rng(seed); L=int(9*k); P=[]
    for i in range(L*24):
        u=i/24; l=int(u); f=u-l; x=(f if l%2==0 else 1-f)*.9-.45; P.append((x+.05*math.sin(l*2.3),.10*math.sin(l*1.9)+.02*math.sin(u*9),.03+.045*l+.05*(2*abs(f-.5))**6+.02*math.sin(u*7)))
    c,q=math.cos(turn),math.sin(turn); return Runner([(at[0]+x*c-y*q,at[1]+x*q+y*c,z) for x,y,z in P],.5,.04,side=(-q,c,0))
