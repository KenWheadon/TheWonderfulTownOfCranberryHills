"""The pancakes: Gus (bottom), Mabel, Jack, and little Dollar on top. Walter the waffle uses the same body.
Each one is soft: opening the mouth lifts its front, and everybody above rides along. Fronts face -Y; origin at the bottom centre."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from people import link, mat
V=Vector; pi=math.pi
def nodes(m): t=m.node_tree; return t.nodes,t.links,t.nodes['Principled BSDF']
def cake_mat(name,rim=(.80,.50,.20),brown=(.40,.145,.034),dark=(.20,.060,.014),lid=False):
    m=mat(name,rim,.72,Sheen_Weight=.15); N,L,p=nodes(m); a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; b=N.new('ShaderNodeAttribute'); b.attribute_name='bake'
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=34; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=.95; s.inputs[2].default_value=-.475; L.new(n.outputs[0],s.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='ADD'; L.new(b.outputs['Fac'],q.inputs[0]); L.new(s.outputs[0],q.inputs[1])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.05; e[0].color=(*[x*k for x,k in zip(rim,(.86,.78,.62))],1); e[1].position=1.; e[1].color=(*dark,1); k=e.new(.34); k.color=(*[.42*x+.58*y for x,y in zip(rim,brown)],1); k=e.new(.66); k.color=(*brown,1); L.new(q.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=210; L.new(a.outputs['Vector'],v.inputs['Vector']); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=95; w.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],w.inputs[0]); x=N.new('ShaderNodeMath'); x.operation='MULTIPLY_ADD'; x.inputs[1].default_value=.5; L.new(v.outputs[0],x.inputs[0]); L.new(w.outputs[0],x.inputs[2]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.45; u.inputs['Distance'].default_value=.0016; L.new(x.outputs[0],u.inputs['Height']); L.new(u.outputs[0],p.inputs['Normal'])
    p.inputs['Subsurface Weight'].default_value=0; return m
AM=.44        # half width of the mouth, radians
KEYS=dict(aa=dict(L=.020,hu=.018,hl=.004,w=.95,b=.6),ee=dict(L=.009,hu=.010,hl=.003,w=1.),oo=dict(L=.014,hu=.015,hl=.004,w=.50,pk=.006),mm=dict(pk=-.0025),ff=dict(L=.003,hu=.003,hl=0,w=.8),smile=dict(sm=.0115),frown=dict(sm=-.0075),big=dict(L=.034,hu=.036,hl=.006,w=1.,b=.88))
SPEC=dict(g=dict(R=.100,T=.046,eye=.0122,sx=.026,mat=((.62,.32,.095),(.27,.080,.017),(.11,.030,.008)),iris=(.10,.045,.015),lid=-.02,seed=1),
 m=dict(R=.097,T=.047,eye=.0132,sx=.027,mat=((.82,.50,.18),(.43,.155,.034),(.22,.070,.016)),iris=(.05,.20,.09),lid=.0,seed=2),
 j=dict(R=.095,T=.047,eye=.0127,sx=.0265,mat=((.78,.44,.125),(.38,.118,.022),(.18,.050,.011)),iris=(.04,.12,.32),lid=.0,seed=3),
 d=dict(R=.052,T=.037,eye=.0112,sx=.0185,mat=((.85,.53,.19),(.48,.18,.040),(.25,.078,.018)),iris=(.16,.06,.02),lid=.0,seed=4,k=.72),
 a=dict(R=.088,T=.048,eye=.0136,sx=.0265,mat=((.68,.33,.075),(.55,.23,.045),(.30,.10,.02)),iris=(.05,.16,.25),lid=.0,seed=5,waffle=True))
class Cake:
    def __init__(s,who):
        c=SPEC[who]; s.who=who; s.R,s.T=R,T=c['R'],c['T']; s.k=c.get('k',1.); s.wf=c.get('waffle',False); rnd=random.Random(c['seed']); s.zs=zs=.29*T; am=s.am=AM*(1.12 if who=='d' else 1.)
        fr=[am*x for x in np.linspace(-1,1,29)]; n=len(fr); side=[am+(pi-am)*u for u in np.linspace(0,1,26)[1:-1]]; TH=np.array(fr+side+[pi]+[-x for x in side[::-1]]); nc=len(TH); s.TH=TH
        zz=[1.,.985,.95,.89,.80,.68,.56,.45,.36,.29]; low=[.29,.23,.16,.10,.05,.015,.0]; rtop=[.0,.18,.36,.54,.70,.82,.905]
        q=c['seed']*7.
        def rad(th,z): return 0
            # a waffle is square with round corners
        def rad(th,z):
            e=abs(2*z-1)**2.6; w=1+.012*math.sin(3*th+q)+.008*math.sin(5*th+2*q)
            if s.wf: w=1/((abs(math.sin(th))**7+abs(math.cos(th))**7)**(1/7))
            return R*w-(.010 if s.wf else .021)*(T/.05)*e+.0012*noise.noise(V((math.sin(th)*4+q,math.cos(th)*4,z*3)))
        P=[];B=[];I=[]      # rest position, how baked, info (theta, z fraction, part)
        def add(th,r,z,part,bake): P.append((r*math.sin(th),-r*math.cos(th),z)); B.append(bake); I.append((th,z/T,part)); return len(P)-1
        rows=[]
        def topz(r,th):
            if s.wf:
                x,y=r*math.sin(th),-r*math.cos(th); g=lambda v:min(1,max(0,(abs(((v/.0265+.5)%1)-.5)-.17)/.07)); return T-.010*g(x)*g(y)*(1 if r<.9*R*1.3 else 0)
            return T+.0010*noise.noise(V((r*math.sin(th)*40+q,r*math.cos(th)*40,q)))
        if s.wf:            # a fine square grid for the pockets
            pass
        for u in rtop: rows.append([add(th,rad(th,1.)*u,topz(rad(th,1.)*u,th),0,.74-.10*math.sin(u*3.2)+(.10 if .75<u else 0)) for th in TH])
        for z in zz: rows.append([add(th,rad(th,z),z*T,0,.62 if z<.291 and abs(th)<am else .10+.62*min(1,max(0,(z-.70)/.26))**.8) for th in TH])
        lo=[]
        for i,z in enumerate(low):
            if i==0: lo.append([add(th,rad(th,z),z*T,1,.62) if abs(th)<am-1e-6 else rows[-1][k] for k,th in enumerate(TH)])
            else: lo.append([add(th,rad(th,z),z*T,1,.10+.62*min(1,max(0,(.20-z)/.17))**.8) for th in TH])
        lo.append([add(th,rad(th,0)*.55,0,1,.8) for th in TH]); F=[];M=[]
        def strip(A,Bq,m=0):
            for k in range(nc): a,b,c_,d=A[k],A[(k+1)%nc],Bq[(k+1)%nc],Bq[k]; f=tuple(dict.fromkeys((a,d,c_,b))); (len(f)>2) and (F.append(f),M.append(m))
        for A,Bq in zip(rows,rows[1:]): strip(A,Bq)
        for A,Bq in zip(lo,lo[1:]): strip(A,Bq)
        # inside of the mouth
        up=rows[-1][:n]; dn=lo[0][:n]; K=7; g=[up]
        for i in range(1,K):
            v=i/K; row=[]
            for k in range(n):
                if k in(0,n-1): row.append(up[k]); continue
                th=TH[k]; dep=.026*s.k*math.sin(pi*v)**.6*math.sqrt(max(0,1-(th/am)**2)); r=rad(th,.29)-dep-.001; row.append(add(th,r,zs,2+v,0))
            g.append(row)
        g.append(dn)
        for A,Bq in zip(g,g[1:]):
            for k in range(n-1): f=tuple(dict.fromkeys((A[k],Bq[k],Bq[k+1],A[k+1]))); (len(f)>2) and (F.append(f),M.append(1))
        # upper teeth: a soft white band just behind the lip;  the tongue: a cushion behind the lower lip
        for part,m,nx,ny in((10,2,15,3),(20,3,13,7)):
            i0=len(P)
            for i in range(ny+1):
                for k in range(nx+1):
                    th=am*(.62 if part==10 else .52)*(2*k/nx-1); u=i/ny
                    if part==10: r=rad(th,.29)-.0055*s.k-.001*u; add(th,r,zs,part+u*.9,0)
                    else: r=rad(th,.29)-(.004+.016*u)*s.k; add(th,r,zs,part+u*.9,0)
            for i in range(ny):
                for k in range(nx): a=i0+i*(nx+1)+k; F.append((a,a+1,a+nx+2,a+nx+1)); M.append(m)
        P=np.array(P); s.P=P; s.I=I; me=bpy.data.meshes.new('cake_'+who); me.from_pydata(P.tolist(),[],F); me.polygons.foreach_set('material_index',M); me.shade_smooth(); nm='Cake_'+who
        for x in(cake_mat(nm,*c['mat']),mat('MouthIn',(.10,.012,.010),.6),mat('CakeTeeth',(.92,.90,.84),.25,Coat_Weight=.5),mat('CakeTongue',(.62,.10,.09),.4,Coat_Weight=.4)): me.materials.append(x)
        a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(P+[q,0,0]).astype(np.float32).ravel()); a=me.attributes.new('bake','FLOAT','POINT'); a.data.foreach_set('value',np.array(B,np.float32))
        s.root=link(bpy.data.objects.new('root_'+who,None)); s.root.rotation_mode='QUATERNION'; o=s.o=link(bpy.data.objects.new('cake_'+who,me)); o.parent=s.root; o.shape_key_add(name='Basis'); s.kb={}
        base=s.shape(); o.data.shape_keys.key_blocks[0].data.foreach_set('co',base.astype(np.float32).ravel()); me.vertices.foreach_set('co',base.astype(np.float32).ravel())
        for k,v in KEYS.items(): b=o.shape_key_add(name=k); b.data.foreach_set('co',s.shape(**v).astype(np.float32).ravel()); b.slider_max=2; b.slider_min=-1; b.value=0; s.kb[k]=b
        if s.wf: s.pockets(c)
        s.eyes(c)
    def shape(s,L=0,hu=0,hl=0,w=1.,sm=0,pk=0,b=0):
        k=s.k; L,hu,hl,sm,pk=L*k,hu*k,hl*k,sm*k,pk*k; R,T,zs,am=s.R,s.T,s.zs,s.am; O=s.P.copy()
        for i,(th,z,part) in enumerate(s.I):
            x,y,h=s.P[i]; u=th/(am*w); cu=math.sqrt(max(0,1-u*u)) if abs(u)<1 else 0; plane=L*((1+b)/2-(1-b)*y/(2*R)); u0=min(1.6,abs(th)/am); arc=sm*(min(1,u0)**2-.35) if u0<1.0 else sm*.65*max(0,1-(u0-1)/.5); near=math.exp(-((h-zs)/(.17*T))**2)
            upz=hu*cu; dnz=-hl*cu
            if part==0: g=max(0,(h-zs)/(T-zs)); dz=upz*(1-g)+plane*g+arc*near
            elif part==1: dz=dnz*(h/zs)+arc*near
            elif part<10: v=part-2; dz=upz*(1-v)+dnz*v+arc; 
            elif part<20: v=(part-10)/.9; dz=upz+arc+.0035*k*(1-v)-.0052*k*v*(1 if hu>.001 else .3)
            else: v=(part-20)/.9; dz=dnz+arc-.0055*k+(.0035*k+.42*hu)*math.sin(pi*min(1,v*.62+.12))*(1-(th/(am*.55))**4)
            O[i,2]+=dz
            f=pk*math.exp(-(th/(am*.62))**2)*near+(.0022*k*math.exp(-((h-zs)/(.075*T))**2)*(1 if abs(th)<am*1.05 else 0) if part<2 else 0)
            if part<10 and part>=2: f=pk*.8
            O[i,0]+=f*math.sin(th); O[i,1]-=f*math.cos(th)
        return O
    def slope(s,val): return s.k*sum(v*KEYS[k].get('L',0)*(1-KEYS[k].get('b',0)) for k,v in val.items() if k in KEYS)
    def lift(s,val): return s.k*sum(v*KEYS[k].get('L',0) for k,v in val.items() if k in KEYS)
    def pockets(s,c):
        """the waffle's square pockets, as a slab with a grid of ribs on top"""
        R,T=s.R,s.T; m=s.o.data.materials[0]; d=mat('WafflePit',(.42,.17,.035),.7); from base import boxes
        n=5; w=2*R*.86; st=w/n; I=[((-w/2,-w/2,T-.002),(w/2,w/2,T+.0015),0)]; L=[]
        for i in range(n+1): a=-w/2+i*st; L+=[((a-.0036,-w/2-.0036,T),(a+.0036,w/2+.0036,T+.0095),0),((-w/2-.0036,a-.0036,T),(w/2+.0036,a+.0036,T+.0095),0)]
        a=boxes(I,d,'pit',0,s.o); b=boxes(L,mat('WaffleRib',(.66,.32,.075),.65),'rib',.0016,s.o)
        s.top_=link(bpy.data.objects.new('wtop',None)); s.top_.parent=s.root; a.parent=b.parent=s.top_
    def eyes(s,c):
        r=c['eye']; s.r=r; w=mat('EyeW',(.90,.88,.84),.12,Coat_Weight=1.); ir=mat('Iris_'+s.who,c['iris'],.2,Coat_Weight=1.); pu=mat('Pupil',(.004,.004,.005),.08,Coat_Weight=1.); lm=mat('Lid_'+s.who,tuple(.64*a+.24*b for a,b in zip(c['mat'][0],c['mat'][1])),.7)
        def ball(rad,rings,seg,cutoff=pi,mats=None):
            P=[(0,-rad,0)];F=[];M=[]; A=[cutoff*i/rings for i in range(1,rings+1)]
            for a in A: P+=[(rad*math.sin(a)*math.cos(2*pi*j/seg),-rad*math.cos(a),rad*math.sin(a)*math.sin(2*pi*j/seg)) for j in range(seg)]
            for j in range(seg): F.append((0,1+j,1+(j+1)%seg)); M.append(0)
            for i in range(rings-1):
                for j in range(seg): F.append((1+i*seg+j,1+(i+1)*seg+j,1+(i+1)*seg+(j+1)%seg,1+i*seg+(j+1)%seg)); M.append(i+1)
            return P,F,M,A
        P,F,M,A=ball(r,18,28,pi*.75); me=bpy.data.meshes.new('eye'); me.from_pydata(P,[],F); [me.materials.append(x) for x in(w,ir,pu)]; me.polygons.foreach_set('material_index',[2 if i<=2 else 1 if i<=4 else 0 for i in M]); me.shade_smooth()
        P,F,M,A=ball(r*1.075,9,28,pi/2); lid=bpy.data.meshes.new('lid'); lid.from_pydata(P,[],F); lid.materials.append(lm); lid.shade_smooth(); s.E=[]
        for sx in(-1,1):
            th=sx*c['sx']/s.R; z=.665*s.T; rr=s.R-.0055*s.k; e=link(bpy.data.objects.new('eyebase',None)); e.parent=s.root; e.rotation_mode='XYZ'; at=V((rr*math.sin(th),-rr*math.cos(th),z)); e.location=at; e.rotation_euler=(0,0,th*.75); b=link(bpy.data.objects.new('eye',me)); b.parent=e; b.rotation_mode='XYZ'; U=link(bpy.data.objects.new('lidU',lid)); D=link(bpy.data.objects.new('lidD',lid))
            for o in(U,D): o.parent=e; o.rotation_mode='QUATERNION'; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.0011; q.offset=1
            D.scale=(.985,)*3; s.E.append((sx,e,b,U,D,at,th))
    def pose(s,f,M,val,look=(0,0),lid=0.,low=0.,slant=0.,wide=0.):
        """M: where the bottom centre is. val: mouth weights. look: (right, up) -1..1. lid: 0 open .. 1 shut. slant: + worried, - cross"""
        l,q,sc=M.decompose(); o=s.root
        if getattr(s,'lq',None) and s.lq.dot(q)<0: q.negate()
        s.lq=q; o.location,o.rotation_quaternion,o.scale=l,q,sc; [o.keyframe_insert(p,frame=f) for p in('location','rotation_quaternion','scale')]
        for k,b in s.kb.items(): b.value=val.get(k,0); b.keyframe_insert('value',frame=f)
        L=s.lift(val); Q=s.slope(val)
        for sx,e,b,U,D,at,th in s.E:
            g=(at.z-s.zs)/(s.T-s.zs); cu=math.sqrt(max(0,1-(th/s.am)**2)); up=s.k*sum(v*KEYS[k].get('hu',0) for k,v in val.items() if k in KEYS)*cu; e.location=at+V((0,0,up*(1-g)+(L-Q/2-Q*at.y/(2*s.R))*g)); e.scale=(1+wide*.13,)*3; e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
            b.rotation_euler=(math.radians(-26*look[1]),0,math.radians(33*look[0])-th*.75); b.keyframe_insert('rotation_euler',frame=f)
            # a lid is a half ball whose pole points -Y; tip it up and back to open it
            a=math.radians(90+66*(1-lid)-62*lid); d=math.radians(90+56*(1-low)-(34*lid)); ro=Quaternion((0,1,0),sx*math.radians(20)*slant*(1-lid*.6))
            U.rotation_quaternion=ro@Quaternion((1,0,0),-a); D.rotation_quaternion=Quaternion((1,0,0),d); U.keyframe_insert('rotation_quaternion',frame=f); D.keyframe_insert('rotation_quaternion',frame=f)
        if s.wf: s.top_.location=(0,0,L/2); s.top_.rotation_euler=(-math.atan(L/(2*s.R)),0,0); s.top_.keyframe_insert('location',frame=f); s.top_.keyframe_insert('rotation_euler',frame=f)
    def top(s,M,val,yaw):
        """the frame on top of this one, for whoever sits there (turning not passed on)"""
        L=s.lift(val); Q=s.slope(val); return M@Matrix.Translation((0,0,s.T-.0035+L-Q/2))@Matrix.Rotation(-math.atan(Q/(2*s.R)),4,'X')@Matrix.Rotation(-yaw,4,'Z')
