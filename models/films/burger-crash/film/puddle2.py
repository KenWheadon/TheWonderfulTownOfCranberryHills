"""the crab puddle, taken from the tracksuit crab film, built round the origin so it can be moved, scaled and salted"""
from cfroom import *
from salty import salty
DAD=Crab('dad');C=0.;TL=lambda x,y,z:Matrix.Translation((x,y,z));VB=4*208;cc=['red','orange','yellow','green','clear']
DS=1.25
PC=A([C,-.12]);NR,NA=70,200;pa=np.arange(NA)*2*math.pi/NA;prr=np.linspace(0.004,1,NR)**.9
RO=.98*(1+.10*np.sin(pa*3+1)+.07*np.sin(pa*5+2.2)+.045*np.sin(pa*8+.4)+.03*np.sin(pa*13))*np.where(np.sin(pa)>0,.80,1.0)*(1+.22*np.cos(pa)**2)
def ptex():
    n=1100;y,x=np.mgrid[0:n,0:n].astype(np.float32)/n*2.8-1.4;r=np.random.default_rng(2);wx,wy=x.copy(),y.copy()
    for f,a in((1.6,.34),(3.1,.16),(6.3,.06)):
        p=r.uniform(0,6.28,4);wx,wy=wx+a*np.sin(f*wy+p[0]+.6*np.sin(f*wx+p[1])),wy+a*np.sin(f*wx+p[2]+.6*np.sin(f*wy+p[3]))
    s=lambda a,b,q:ss(a,b,q)[...,None];B,O,CR_=A([.04,.17,.66]),A([.62,.20,.06]),A([.82,.58,.36]);c=np.tile(B,(n,n,1));o=np.sin(wx*3.1+1)+np.sin(wy*2.5-wx*1.2+.6);c=c*(1-s(.5,.62,o))+O*s(.5,.62,o);c=c*(1-s(1.25,1.36,o))+CR_*s(1.25,1.36,o)
    q=o+.62
    for k in(-.13,0,.13):m=(1-s(.030,.044,np.abs(q-k)));c=c*(1-m)+.88*m
    g=np.sin(wy*4.1+2)+np.sin(wx*3.7-wy+4);m=s(1.55,1.65,g);c=c*(1-m)+A([.72,.03,.03])*m;m=s(1.5,1.6,-g);c=c*(1-m)+A([.86,.50,.04])*m;m=1-s(.12,.45,np.hypot(x/1.5,(y+.42)/.8));c=c*(1-m)+(CR_*.92)*m;return c
pmt=P('pudm',(1,1,1),rough=.16,coat=1,sss=.15);_t=pmt.node_tree.nodes.new('ShaderNodeTexImage');_t.image=img_from('pudt',ptex());pmt.node_tree.links.new(_t.outputs[0],pmt.node_tree.nodes['Principled BSDF'].inputs['Base Color']);pmt.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.03
px=(prr[:,None]*RO*np.cos(pa)).ravel();py=(prr[:,None]*RO*np.sin(pa)).ravel();f_=tube_faces(NR,NA,cap=False)+[tuple(range(NA))[::-1]];PM=mesh('pud',np.c_[px,py,0*px],[f[::-1] for f in f_],pmt,True,uv=sum([[((px[i])/2.8+.5,(py[i])/2.8+.5) for i in f[::-1]] for f in f_],[]))
MC=A([0,-.46]);lipm=P('plip',(.70,.40,.24),rough=.18,coat=1,sss=.1);LP=mesh('plip',np.zeros((48*12,3)),[(i*12+j,((i+1)%48)*12+j,((i+1)%48)*12+(j+1)%12,i*12+(j+1)%12) for i in range(48) for j in range(12)],lipm,True);HO=mesh('phole',np.zeros((49,3)),[(48,i,(i+1)%48) for i in range(48)],DAD.mm);PT=[box('pt',-.024,.024,-.010,.010,0,.05,DAD.mt,.004) for _ in range(6)]
FLT=[GUM.bear(cc[i%5],.10) for i in range(34)];rf=np.random.default_rng(4);FP=[]
while len(FP)<34:
    a,r=rf.uniform(0,6.28),rf.uniform(.25,.93);x,y=r*np.interp(a,np.r_[pa,6.29],np.r_[RO,RO[0]])*A([math.cos(a),math.sin(a)])
    if math.hypot(x/.34,(y+.46)/.22)>1 and min(math.hypot(x-.27,y-.02),math.hypot(x+.27,y-.02))>.17:FP.append((x,y,rf.uniform(-1.1,1.1),rf.uniform(-1.2,1.2),rf.uniform(0,6.28)))
PUD=[PM,LP,HO]+PT+FLT
def puddle(t,g,o,teeth=True,wob=0.,ex=lambda X,Y:0*X):
    """g: grown 0..1, o: mouth"""
    r=np.repeat(prr,NA);dm=np.hypot(px-MC[0],(py-MC[1])*1.4);z=.062*np.sqrt(np.clip(1-r**3.2,0,1))+.004*np.sin(px*7+t*1.7)*np.sin(py*6-t*1.3)*(1-r)+(.010*wob+.012*o)*np.sin(dm*26-t*17)*np.exp(-dm*3.2)
    q=.12+.88*g;PM.hide_render=g<=0;v=np.c_[px*q+PC[0],py*q+PC[1],z*min(1,g*1.6)+.002+ex(px*q+PC[0],py*q+PC[1])];PM.data.vertices.foreach_set('co',v.astype(np.float32).ravel());PM.data.update()
    if g<.98:return
    zt=.066;w,h=.235-.03*o,.012+.26*o;a=np.arange(48)*2*math.pi/48;L=np.c_[PC[0]+MC[0]+w*np.cos(a),PC[1]+MC[1]+h*np.sin(a)-.035*np.cos(a)**2*(1-o),np.full(48,zt+.006)];T=np.roll(L,-1,0)-np.roll(L,1,0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S=np.cross(T,[0,0,1.]);b=np.arange(12)*2*math.pi/12;rr=(.026+.004*np.sin(a*3+t))[:,None,None]
    LP.data.vertices.foreach_set('co',(L[:,None]+S[:,None]*np.cos(b)[None,:,None]*rr+A([0,0,1.])*np.sin(b)[None,:,None]*rr*.8).astype(np.float32).ravel());LP.data.update();HO.data.vertices.foreach_set('co',np.r_[L,L.mean(0)[None]].astype(np.float32).ravel());HO.data.update()
    for x in(LP,HO):x.hide_render=False
    for i,x in enumerate(PT):X=(i-2.5)/2.5*w*.62;x.hide_render=not(teeth and o>.05);x.matrix_basis=TL(PC[0]+X,PC[1]+MC[1]+h*math.sqrt(max(0,1-(X/w)**2))-.018,zt+.012)@Matrix.Rotation(1.35,4,'X')
    for i,(x,(a_,b_2,rx,ry,rz)) in enumerate(zip(FLT,FP)):x.hide_render=False;x.matrix_basis=TL(PC[0]+a_,PC[1]+b_2,.050+.004*math.sin(t*1.5+i))@Matrix.Rotation(rz+.05*math.sin(t+i),4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(.095,4)
EP=[A([.27,-.02]),A([-.27,-.02])]
class Puddle:
    def __init__(s):
        s.e=bpy.data.objects.new('pudroot',None);link(s.e);s.eyes=[DAD.P[k]['o'] for k in('eyes','iris','pupil','chitin')];s.ob=PUD+DAD.objs
        for o in s.ob:o.parent=s.e
        s.salt=salty(pmt);s.on=True
        # only the lids are kept from the shell parts
        me=DAD.P['chitin']['o'].data;n=len(me.vertices);keep=n-VB;import bmesh;s.n=n
    def show(s,on=True):
        s.on=on
        for o in s.ob:o.hide_render=not on
        for k,p in DAD.P.items():p['o'].hide_render=not(on and k in('eyes','iris','pupil','chitin'))
    def pose(s,x=0,y=0,yaw=0,z=0,r=1.,t=0,mouth=0,look=None,lid=.5,brow=0,salt=0,bump=0,bulge=0,droop=0,wob=0,**k):
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(K*r,4);s.e.matrix_world=M;c=Vector((0,PC[1]-.02,.12));gz=(0,-30)
        if look is not None:d=(M.inverted()@Vector(look))-c;d.normalize();gz=(math.degrees(math.atan2(d.x,-d.y)),-math.degrees(math.asin(d.z)))
        gz=(max(-70,min(70,gz[0])),max(-58,min(25,gz[1])))
        ex=lambda X,Y:bump*(.030*np.sin(X*17+t*13)*np.sin(Y*15-t*11)+.024*np.sin(X*10-t*9+2)*np.sin(Y*12+t*8))*np.clip(1.15-np.hypot(X/1.15,Y/.95),0,1)+bulge*np.exp(-(X**2+(Y-.42/K)**2)/.045)-droop*np.maximum(0,np.hypot(X,Y-PC[1])-.86)**1.5
        def f(V,q):
            V=V.copy();ey=[A(e) for e in DAD.eye_w]
            def go(i):p=A([PC[0]+EP[i][0],PC[1]+EP[i][1],.094+.005*math.sin(t*1.6+i)+bump*.03*math.sin(t*17+i*2)]);return p-ey[i]
            if q in('eyes','iris','pupil'):n=len(V)//2;V[:n]+=go(0);V[n:]+=go(1);return V
            if q=='chitin':L=V[-VB:].copy();L[:416]+=go(0);L[416:]+=go(1);V[:]=(0,PC[1],-.4);V[-VB:]=L
            return V
        DAD.pose(0,.35,s=DS,yaw=0,t=t*.3,gaze=gz,lid=lid,brow=brow,warp=f);puddle(t,1.,min(1,mouth*2.0),wob=wob,ex=ex);s.salt(salt);s.show(s.on)
        if mouth*2<=.05:
            for p in PT:p.hide_render=True
