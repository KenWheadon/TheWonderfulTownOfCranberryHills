"""Everything they try on. Each maker returns objects placed in the frame of Jack's top (tj) or Dollar's top (td); z=0 is the surface."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from people import link, mat
from base import mesh, lathe
import setpieces as S
V=Vector; pi=math.pi; RJ,TJ=.095,.047; RD,TD=.052,.037
def par(o,e): o.parent=e; return o
def sweep(P,W,H,m,up=(0,0,1),n=14,name='sweep',mats=None,pick=None,caps=True):
    """a tube along P; half width W, half height H (lists)"""
    P=[V(p) for p in P]; k=len(P); v=[];f=[];mi=[]; W=[W]*k if np.isscalar(W) else W; H=[H]*k if np.isscalar(H) else H
    for i,p in enumerate(P):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized(); u=V(up(i/(k-1))) if callable(up) else V(up); a=d.cross(u).normalized(); b=a.cross(d).normalized()
        v+=[p+a*W[i]*math.cos(2*pi*j/n)+b*H[i]*math.sin(2*pi*j/n) for j in range(n)]
    for i in range(k-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); mi.append(pick(i/(k-1),j/n) if pick else 0)
    if caps: f+=[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))]; mi+=[mi[0],mi[-1]]
    o=mesh(name,v,f,None,True); [o.data.materials.append(x) for x in (mats or [m])]; o.data.polygons.foreach_set('material_index',mi); return o
def prof(s,R,T,th=0.):
    """walk outwards over the top and down the side; s metres from the middle -> point (r,z) and outward normal"""
    ed=R-.021*(T/.05); r1=ed*.97
    if s<r1: return (s,0.),(0.,1.)
    z=-(s-r1); q=1+z/T; q=max(.0,q); rr=R-.021*(T/.05)*abs(2*max(q,.5)-1)**2.6; k=min(1,(s-r1)/.018); n=(math.sin(k*pi/2),math.cos(k*pi/2)); return (max(rr,r1),z*k**.6 if k<1 else z),n
def sauce(m,seed,R=RJ,T=TJ,base=.80,drips=((.72,.05),(-.80,.038),(1.5,.06),(-1.6,.05),(2.4,.07),(-2.5,.055),(3.1,.05)),thick=.0034,r0=0.,name='sauce',wd=.105):
    rnd=random.Random(seed); ph=[rnd.uniform(0,6.28) for _ in range(5)]; n=200; k=34; P=[];F=[]; ed=R-.021*(T/.05)
    for j in range(n):
        th=2*pi*j/n; b=ed*(base+.05*math.sin(3*th+ph[0])+.035*math.sin(5*th+ph[1])+.02*math.sin(9*th+ph[2])); L=b; bulb=0
        for a,l in drips:
            d=(th-a+pi)%(2*pi)-pi; w=wd*(1.25 if abs(d)<9 else 1); g=math.exp(-(abs(d)/w)**3.2); e=ed+l-b
            if e*g>0: L=max(L,b+e*g+.0*b); bulb=max(bulb,g if l>.02 else 0)
        for i in range(k+1):
            s=r0+(L-r0)*(i/k); (r,z),(nr,nz)=prof(s,R,T); u=i/k; h=thick*(1-u**7)**.45*(1+bulb*1.0*math.exp(-((u-.93)/.06)**2)); h=h*(.75+.25*min(1,u*3)) if i<k else -.0004
            P.append(((r+nr*h)*math.sin(th),-(r+nr*h)*math.cos(th),z+nz*h))
    for j in range(n):
        for i in range(k): a=j*(k+1)+i; b=((j+1)%n)*(k+1)+i; F.append((a,a+1,b+1,b))
    return mesh(name,P,F,m,True)
def flat_ring(m,r,w=.006,h=.004,z=.003,wob=.35,turns=1,seed=1,ph=0,name='rope'):
    """a squeezed line that wanders round Dollar"""
    P=[]; n=180
    for i in range(n+1): a=2*pi*turns*i/n+ph; q=r+w*2.2*wob*math.sin(a*11+seed); P.append((q*math.sin(a),-q*math.cos(a),z+.001*math.sin(a*7)))
    return sweep(P,w*.6,h,m,name=name,n=10)
def dollop(m,r=.020,h=.026,turns=3.2,z=0,name='dollop',mats=None,pick=None):
    P=[];W=[]; n=130
    for i in range(n+1): u=i/n; a=2*pi*turns*u; q=r*(1-u)**.8*.62; P.append((q*math.cos(a),q*math.sin(a),z+.004+h*u**1.05)); W.append(r*.46*(1-u)**.55+.0012)
    return sweep(P,W,W,m,name=name,n=16,mats=mats,pick=pick)
# ---------------------------------------------------------------- the toppings
def syrup(tj,td):
    m=mat('Syrup',(.165,.040,.004),.05,Coat_Weight=1.,Specular_IOR_Level=.8); b=mat('Butter',(.93,.68,.16),.32,Coat_Weight=.4); O=[par(sauce(m,3),tj),par(sauce(m,8,RD,TD,.86,((1.05,.022),(-1.2,.014),(2.5,.03),(-2.4,.026)),.0026,wd=.16),td)]
    from people import prim
    q=prim('box',V((.004,.004,.0085)),(.034,.032,.013),b,(.05,-.04,.5),.004,name='butter'); q.modifiers[0].segments=4; par(q,td); O.append(q); w=mat('ButterMelt',(.90,.62,.12),.12,Coat_Weight=1.); o=lathe([(0,.0030),(.022,.0036),(.027,.0032),(.0285,.002)],w,40,'melt',td,False); O.append(o); return O
def hotdog(tj,td):
    k=mat('Ketchup',(.50,.012,.006),.16,Coat_Weight=.9); y=mat('Mustard',(.90,.50,.018),.22,Coat_Weight=.7)
    return [par(sauce(k,5,base=.82,drips=((.78,.045),(-.86,.055),(1.7,.06),(-2.,.04),(2.8,.05))),tj),par(flat_ring(y,.069,.0062,.0042,.0062,.9,ph=.2),tj),par(dollop(k,.022,.028),td),par(sauce(y,9,RD,TD,.72,((1.1,.018),(-1.15,.022),(2.6,.02)),.0026,wd=.16),td)]
def sardine(path,seed=0,L=.115):
    """a small silver fish along a path, head at the start"""
    n=26; P=[];W=[];H=[]
    pts=[V(p) for p in path]; d=[0]
    for a,b in zip(pts,pts[1:]): d.append(d[-1]+(b-a).length)
    at=lambda s:(lambda i:pts[i].lerp(pts[i+1],(s-d[i])/max(1e-6,d[i+1]-d[i])))(max(0,min(len(pts)-2,int(np.searchsorted(d,s))-1)))
    for i in range(n+1):
        u=i/n; P.append(at(d[-1]*u)); g=(math.sin(pi*min(1,(u*1.02+.015))**.62)**.72 if u<.88 else 0)*1.; g=max(g,.17 if u>=.80 else .04); H.append(.0128*g); W.append(.0082*g)
    b=mat('FishBack',(.045,.075,.11),.22,.65,Coat_Weight=1.); s=mat('FishSide',(.62,.66,.68),.18,.8,Coat_Weight=1.); w=mat('FishBelly',(.82,.80,.74),.25,.3,Coat_Weight=1.)
    out=(P[2]-P[-3]).normalized()
    return P,W,H,(b,s,w)
def fish(path,up,parent,seed=0):
    P,W,H,M=sardine(path); k=len(P); upf=(lambda u:up[int(round(u*(k-1)))]) if isinstance(up,list) else up
    # lies on its side: the flank faces out, so width and height swap
    o=sweep(P,H,W,None,upf,18,'fish',list(M),lambda u,v:(0 if .30<=v%1<.70 and False else (0 if abs(v-.5)<.13 else 2 if (v<.10 or v>.90) else 1))); par(o,parent); L=[o]
    d=(P[-1]-P[-4]).normalized(); u=V(up[-1] if isinstance(up,list) else up); a=d.cross(u).normalized(); fm=mat('FishFin',(.30,.34,.36),.3,.5); c=P[-1]; q=mesh('tail',[c-d*.006+a*.002,c-d*.006-a*.002,c+d*.020+a*.017,c+d*.010,c+d*.020-a*.017],[(0,2,3),(0,3,1),(1,3,4)],fm,False); q.modifiers.new('s','SOLIDIFY').thickness=.0012; L.append(par(q,parent))
    d=(P[3]-P[0]).normalized(); u=V(up[2] if isinstance(up,list) else up); a=d.cross(u).normalized(); c=P[3]+a*.0022+u*W[3]*.80; e=mat('FishEye',(.93,.90,.72),.1,Coat_Weight=1.); pk=mat('Pupil',(.004,.004,.005),.08,Coat_Weight=1.)
    from people import prim
    for r,h,mm in((.0088,.0018,e),(.0046,.0028,pk)): z=prim('sph',V((0,0,0)),(r,r,h*2),mm,bevel=0,seg=16,name='fisheye'); z.matrix_basis=Matrix.Translation(c)@u.to_track_quat('Z','Y').to_matrix().to_4x4(); L.append(par(z,parent))
    return L
def hang(th,R,T,s0,s1,h=.0075,n=26):
    """a path over the edge: from s1 (down the side) back up to s0 on top"""
    P=[];U=[]
    for i in range(n): (r,z),(nr,nz)=prof(s1+(s0-s1)*i/(n-1),R,T); P.append(V(((r+nr*h)*math.sin(th),-(r+nr*h)*math.cos(th),z+nz*h))); U.append(V((nr*math.sin(th),-nr*math.cos(th),nz)))
    up=[U[min(len(U)-1,int(round(i/26*(len(U)-1))))] for i in range(27)]; return P,up
def sardines(tj,td):
    o=mat('Oil',(.55,.40,.10),.05,Coat_Weight=1.); L=[par(sauce(o,6,base=.86,drips=((-.75,.03),(1.6,.04),(2.6,.05)),thick=.0014),tj)]
    P,U=hang(.90,RJ,TJ,.052,.170); L+=fish(P,U,tj); P,U=hang(-1.15,RJ,TJ,.056,.150); L+=fish(P,U,tj); L+=fish([(-.066+.0044*i,-.012+.004*math.sin(i/4),.0078+.0030*math.sin(pi*i/29)) for i in range(30)],(0,0,1),td); return L
def chili(m,g,L=.075,r=.0085,bend=.5,seed=0):
    P=[];W=[]; n=22
    for i in range(n+1): u=i/n; a=bend*u*1.6; P.append((L*math.sin(a)/1.6/max(bend,.01)*bend**.0*(1 if bend else 0) if 0 else L*.45*bend*u*u,0,L*u)); W.append(r*(min(1,(u+.03)*9)**.5)*(1-u**2.6)**.8+.0004)
    a=sweep(P,W,W,m,(0,1,0),12,'chili'); b=sweep([(0,0,.003),(-.001,0,-.006),(-.004,0,-.018)],[.0082,.0032,.0020],[.0082,.0032,.0020],g,(0,1,0),10,'stalk'); b.parent=a; return a
def chilies(tj,td):
    s=mat('HotSauce',(.62,.030,.004),.08,Coat_Weight=1.); m=mat('Chili',(.62,.006,.004),.12,Coat_Weight=1.); g=mat('ChiliStalk',(.10,.24,.03),.5); O=[par(sauce(s,11,base=.88,drips=((.74,.062),(-.82,.05),(1.3,.03),(-1.7,.075),(2.3,.05),(3.,.06))),tj),par(sauce(s,12,RD,TD,.8,((1.05,.024),(-1.1,.018),(2.5,.02)),.0024,wd=.16),td)]; r=random.Random(3)
    for th,tl,L in((1.25,.75,.070),(-1.2,.85,.074),(2.1,.55,.085),(-2.1,.6,.080),(3.0,.35,.092),(2.6,.9,.07)): o=chili(m,g,L,.0092,.7); par(o,tj); o.rotation_mode='XYZ'; o.matrix_basis=Matrix.Translation((.070*math.sin(th),-.070*math.cos(th),.010))@Matrix.Rotation(th-pi/2,4,'Z')@Matrix.Rotation(tl,4,'Y'); O.append(o)
    for x,tl,rz in((-.012,-.45,0),(.012,.40,.3),(.0,.05,1.5)): o=chili(m,g,.060,.0085,.7); par(o,td); o.matrix_basis=Matrix.Translation((x,.008,.004))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tl,4,'Y'); O.append(o)
    return O
def toothpaste(tj,td):
    w=mat('PasteW',(.88,.90,.92),.22,Coat_Weight=.6); r=mat('PasteR',(.75,.02,.03),.22,Coat_Weight=.6); b=mat('PasteB',(.02,.18,.62),.22,Coat_Weight=.6); st=lambda u,v:(1 if (v*3)%1<.25 else 2 if .5<(v*3)%1<.75 else 0)
    P=[]; n=300
    for i in range(n+1): a=2*pi*i/n*1.02; q=.071+.0095*math.sin(a*12); P.append((q*math.sin(a),-q*math.cos(a),.0080+.0012*math.sin(a*12+1)))
    O=[par(sweep(P,.0082,.0076,None,name='paste',n=24,mats=[w,r,b],pick=st),tj),par(dollop(None,.033,.036,3.4,mats=[w,r,b],pick=st),td)]
    for th,s1 in((.82,.132),(-.95,.120)): Q,U=hang(th,RJ,TJ,.066,s1,.0060); O.append(par(sweep(Q,[.0068]*5+[.0078]*(len(Q)-5),.0070,None,lambda u,U=U:U[int(round(u*26))] if int(round(u*26))<len(U) else U[-1],24,'pasted',[w,r,b],st),tj))
    # the brush
    h=mat('BrushH',(.05,.55,.50),.25,Coat_Weight=.5); br=mat('Bristle',(.88,.92,.95),.6); from people import prim
    e=link(bpy.data.objects.new('brush',None)); a=sweep([(-.10+.2*i/20,0,.004*math.sin(i/20*pi)) for i in range(21)],[.0062-.0016*math.sin(i/20*pi*1.6) for i in range(21)],.0034,h,name='bh'); c=prim('box',V((.082,0,.0095)),(.030,.0105,.012),br,bevel=.001); a.parent=c.parent=e; e.parent=tj; e.matrix_basis=Matrix.Translation((-.030,.058,.036))@Matrix.Rotation(-.35,4,'Z')@Matrix.Rotation(-.40,4,'Y'); O+=[a,c]; return O
def sock(tj,td):
    """one gym sock, worn, laid over the top: the cuff down one side, the foot down the other"""
    m=mat('SockW',(.66,.63,.55),.95,Sheen_Weight=.4); r=mat('SockR',(.55,.03,.03),.95,Sheen_Weight=.4); g=mat('SockG',(.26,.26,.27),.95,Sheen_Weight=.4); hole=mat('SockHole',(.02,.016,.014),1.)
    for q in(m,r,g):
        t=q.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=95; w.inputs['Distortion'].default_value=2.; w.inputs['Detail'].default_value=2; L.new(c.outputs['Object'],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.0016; L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
    z=TD; K=[(-.112,.012,-.062),(-.112,.012,-.030),(-.106,.012,.000),(-.082,.012,.014),(-.062,.010,.026),(-.046,.008,z+.006),(-.022,.006,z+.013),(.010,.005,z+.013),(.040,.004,z+.007),(.062,.002,z-.012),(.080,.0,.013),(.100,-.004,.006),(.1135,-.012,-.018),(.116,-.022,-.050),(.1165,-.034,-.080),(.115,-.044,-.098)]
    from motion import smooth
    P=[]; k=60
    for i in range(k+1):
        q=i/k*(len(K)-1); a=min(len(K)-2,int(q)); u=q-a; p=[V(K[max(0,min(len(K)-1,a+d))]) for d in(-1,0,1,2)]; P.append(.5*((2*p[1])+(-p[0]+p[2])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(-p[0]+3*p[1]-3*p[2]+p[3])*u**3))
    W=[];H=[]
    for i in range(k+1): u=i/k; W.append((.0315+.006*math.exp(-((u-.62)/.07)**2)+.0016*math.sin(u*50))*(1 if u<.93 else math.sqrt(max(.02,1-((u-.93)/.075)**2)))); H.append((.0135+.0022*math.sin(u*37)+.003*math.exp(-((u-.62)/.05)**2))*(1 if u<.93 else math.sqrt(max(.05,1-((u-.93)/.08)**2))))
    def up(u): i=int(round(u*k)); d=(P[min(i+1,k)]-P[max(0,i-1)]).normalized(); a=V((0,1,0)); return a.cross(d)*-1
    o=sweep(P,W,H,None,up,28,'sock',[m,r,g,hole],lambda u,v:1 if .045<u<.085 or .125<u<.165 else 2 if u>.885 or (.57<u<.67 and .5<v<1.) else 0); par(o,tj); return [o]
_r=[]
def raisin_mesh(i):
    n,k=16,10; P=[];F=[]; q=i*3.7; m=mat('Raisin',(.040,.012,.010),.38,Coat_Weight=.35,Coat_Roughness=.3); a0,b0,c0=.0074,.0056,.0046
    for a in range(k+1):
        ph=pi*a/k
        for j in range(n): th=2*pi*j/n; d=V((math.sin(ph)*math.cos(th),math.sin(ph)*math.sin(th),math.cos(ph))); w=1+.16*math.sin(th*5+q+2*math.sin(ph*3+q))*math.sin(ph)+.10*noise.noise(d*3+V((q,0,0)))+.10*math.sin(ph*9+th*2+q); P.append((d.x*a0*w,d.y*b0*w,d.z*c0*w))
    F=[(a*n+j,a*n+(j+1)%n,(a+1)*n+(j+1)%n,(a+1)*n+j) for a in range(k) for j in range(n)]; me=bpy.data.meshes.new('raisin'); me.from_pydata(P,[],F); me.materials.append(m); me.shade_smooth(); return me
def raisin_spots():
    """where they come to rest: ('d' on Dollar | 'j' on Jack | 'p' on the plate or counter, position)"""
    r=random.Random(12); L=[]
    def ring(fr,n,r0,r1,z,layers):
        for l in range(layers):
            for i in range(n-l*(n//(layers+1))): a=2*pi*(i+r.random()*.6)/(n-l*(n//(layers+1))); q=r.uniform(r0+l*.004,r1-l*.006); L.append((fr,V((q*math.sin(a),-q*math.cos(a),z+.0042+l*.0068))))
    ring('d',14,.002,.043,0,1); ring('d',9,.0,.030,.0068,1); ring('d',4,.0,.014,.0136,1); ring('j',24,.060,.084,0,3)
    for i in range(46):
        a=r.uniform(0,2*pi); q=r.uniform(.108,.150) if i<30 else r.uniform(.170,.29); L.append(('p',V((q*math.sin(a),-q*math.cos(a),.0135+max(0,(q-.105))*.30 if i<30 else .0042))))
    return L
MAKE=dict(syrup=syrup,hotdog=hotdog,sardines=sardines,chilies=chilies,toothpaste=toothpaste,sock=sock)
