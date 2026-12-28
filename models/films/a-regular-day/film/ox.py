"""The ox. Mesh and joint weights: animaJS bull (MIT, maxliebscher). The walk, stand and head moves are written here."""
import numpy as np, math
from base import *
D=np.load(HERE+'/bull.npz'); G=.993   # sole is .993 below the file's origin
LEG=[[(.7377,.0731),(.5239,-.2301),(.6084,-.5781),(.5542,-.8558)]]*2+[[(-.7270,.2407),(-.5595,-.1280),(-.8020,-.5174),(-.7334,-.8510)]]*2
SOLE=[.6011,.6011,-.6865,-.6865]; HZ=[-.19,.19,-.24,.24]
OFF=[.272,.772,0,.5]; DUTY=[.68,.68,.63,.63]; STRIDE=1.45; PERIOD=1.40; SPEED=STRIDE/PERIOD
C=np.array([[0,0,-1],[-1,0,0],[0,1,0]],float)   # file axes (forward,up,across) -> ours (x, y, z) facing -Y
def T(p): m=np.eye(4); m[:3,3]=p; return m
def Rz(a,p=(0,0,0)):   # pitch in the file frame, + = nose up
    c,s=math.cos(a),math.sin(a); m=np.eye(4); m[:2,:2]=[[c,-s],[s,c]]; return T(p)@m@T(-np.asarray(p,float))
def Ry(a,p=(0,0,0)): c,s=math.cos(a),math.sin(a); m=np.eye(4); m[0,0]=c;m[0,2]=s;m[2,0]=-s;m[2,2]=c; return T(p)@m@T(-np.asarray(p,float))
def Rx(a,p=(0,0,0)): c,s=math.cos(a),math.sin(a); m=np.eye(4); m[1,1]=c;m[1,2]=-s;m[2,1]=s;m[2,2]=c; return T(p)@m@T(-np.asarray(p,float))
def seg(a,b,A,B):   # rigid move carrying a->A and direction ab->AB, in the leg plane
    t=math.atan2(*(np.subtract(B,A)[::-1]))-math.atan2(*(np.subtract(b,a)[::-1])); return T((*np.subtract(A,a),0))@Rz(t,(*a,0)),t
def pose(ph=0.,walk=1.,neck=0.,head=0.,yaw=0.,tail=0.,jaw=0.,ear=0.,t=0.,bob=0.):
    """38 bone transforms in the file frame. ph = stride phase, walk = 0 stand .. 1 walk; angles in degrees"""
    r=math.radians; M=[np.eye(4) for _ in range(38)]; w=2*math.pi*ph
    body=T((0,walk*.012*math.sin(2*w+.6)+bob-.004*(1-walk)*math.sin(t*1.6),walk*.018*math.sin(w)))@Rx(walk*r(1.4)*math.sin(w+.5))
    M[0]=body@Ry(walk*r(2.2)*math.sin(w),(-.5,0,0)); M[1]=body; M[2]=body@Ry(-walk*r(2.0)*math.sin(w+1),(.5,0,0))@Rx(walk*r(1.5)*math.sin(w-1))
    nod=walk*r(3.2)*math.sin(2*w-.4)+(1-walk)*r(1.2)*math.sin(t*1.1)
    M[3]=M[2]@Rz(r(neck)*.45+nod*.5,(.611,.091,0))@Ry(r(yaw)*.3,(.611,.091,0)); M[11]=M[3]@Rz(r(neck)*.55+nod*.3,(.844,.256,0))@Ry(r(yaw)*.35,(.844,.256,0)); M[4]=M[11]@Rz(r(head)-nod*.4,(1.166,.327,0))@Ry(r(yaw)*.35,(1.166,.327,0))
    for i in(7,8,12,13): M[i]=M[4]
    fl=lambda s:r(ear)+r(9)*max(0,math.sin(t*2.3+s*2))**8*2.2
    M[5]=M[4]@Rx(-fl(0),(1.18,.334,-.10)); M[6]=M[4]@Rx(fl(1),(1.18,.334,.10)); M[9]=M[4]@Rz(-r(jaw),(1.22,.116,0))@T((0,0,.004*math.sin(t*5)*(1 if jaw else 0)))
    tp=[(-.989,.321),(-1.094,.035),(-1.096,-.25),(-1.12,-.62)]; Q=M[0]
    for i,(b,p) in enumerate(zip((10,34,35,36),tp)): Q=Q@Rx(r(tail+7+5*walk)*math.sin(t*1.7-i*.7)*(.5+.4*i),(*p,0)); M[b]=Q
    M[37]=M[36]
    for i in range(4):
        fore=i<2; a,b,h,d=LEG[i]; u=(ph-OFF[i])%1; du=DUTY[i]; S=STRIDE*walk
        if u<du: x=S*du*(.5-u/du); lift=0; tilt=-28*walk*sm((u/du-.80)/.2); 
        else: q=(u-du)/(1-du); e=sm(q); x=S*du*(-.5+e); lift=(.13 if fore else .10)*walk*math.sin(math.pi*q**.85); tilt=(-28*(1-sm(q/.35))-(38 if fore else 30)*math.sin(math.pi*min(1,q*1.1))**2+4*sm((q-.7)/.3))*walk
        P=M[2] if fore else M[0]; z=HZ[i]; A=(P@np.array([*a,z,1]))[:2]; hoof=r(tilt); sole=np.array([SOLE[i],-G]); piv=sole+np.array([.07,0]); dd=np.array(d)-piv; c,s=math.cos(hoof),math.sin(hoof)
        D0=piv+np.array([c*dd[0]-s*dd[1],s*dd[0]+c*dd[1]])+np.array([x+(.02 if fore else 0)*walk,lift])
        ang=math.atan2(D0[0]-A[0],A[1]-D0[1])-math.atan2(d[0]-a[0],a[1]-d[1]); flex=math.sin(math.pi*min(1,max(0,(u-du)/(1-du))))*walk if u>du else 0
        th=ang*(.62 if fore else .85)+(r(10) if fore else r(13))*flex; v=np.subtract(b,a); B0=A+np.array([math.cos(th)*v[0]-math.sin(th)*v[1],math.sin(th)*v[0]+math.cos(th)*v[1]])
        l1=np.hypot(*np.subtract(h,b)); l2=np.hypot(*np.subtract(d,h)); dv=D0-B0; L=np.hypot(*dv)
        if L>(l1+l2)*.998: B0=D0-dv/L*(l1+l2)*.998; dv=D0-B0; L=np.hypot(*dv)   # stretch from the shoulder rather than break the knee
        cA=np.clip((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1); al=math.acos(cA)*(1 if fore else -1); g=math.atan2(dv[1],dv[0])+al; K=B0+l1*np.array([math.cos(g),math.sin(g)])
        side=P@T((0,0,0)); dz=np.eye(4); dz[2,3]=side[2,3]
        k=18+4*i; M[k],_=seg(a,b,A,B0); M[k+1],_=seg(b,h,B0,K); M[k+2],_=seg(h,d,K,D0); m=T((*(D0-np.array(d)),0))@Rz(hoof,(*d,0)); M[k+3]=m
        for q in range(3): M[k+q]=dz@M[k+q]
        M[14+i]=T((*(A-np.array(a)),dz[2,3]))@Rz(th*.55,(*a,0))
    return M
H=np.eye(4); H[:3,:3]=C; H[2,3]=G; Hi=np.linalg.inv(H)
def ours(M): return [H@m@Hi for m in M]
def coat():
    m=mat('OxCoat',(.2,.1,.05),.62,Sheen_Weight=.35,Sheen_Roughness=.45); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a=N.new('ShaderNodeVertexColor'); a.layer_name='Col'
    c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(260,45,90); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=4; L.new(c.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=7; n2.inputs['Detail'].default_value=6; L.new(c.outputs['Object'],n2.inputs[0])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.25; r.inputs[2].default_value=.75; r.inputs[3].default_value=.45; r.inputs[4].default_value=1.35; L.new(n.outputs[0],r.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.3; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=.75; r2.inputs[4].default_value=1.2; L.new(n2.outputs[0],r2.inputs[0])
    q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(r.outputs[0],q.inputs[0]); L.new(r2.outputs[0],q.inputs[1]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(a.outputs[0],mx.inputs[6]); L.new(q.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.004; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
class Ox(Skinned):
    HEAD=4; BACK=1
    def __init__(s):
        V=D['P']@C.T+np.array([0,0,G]); B=D['B'].astype(int); W=D['W']; dom=B[np.arange(len(B)),W.argmax(1)]; F=D['F']; fd=dom[F[:,0]]; mi=np.zeros(len(F),int); mi[np.isin(fd,(7,8))]=1; mi[(fd==12)]=2; mi[np.isin(fd,(13,))]=3
        eye=mat('OxEye',(.012,.007,.004),.04,Coat_Weight=1.); horn=coat(); horn.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.3; horn.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=0; nose=coat(); nose.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.33
        super().__init__('Ox',V,F,B,W,38,D['C']*np.array([1.0,.92,.85]),[coat(),eye,horn,nose],mi); m=s.ob.modifiers.new('s','SUBSURF'); m.levels=0; m.render_levels=1
    def go(s,f,**k): M=ours(pose(**k)); s.key(f,M); return M
