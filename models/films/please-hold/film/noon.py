"""Mr. Noon, who has a clock for a head, and Doreen, whose hair is a beehive. Also the bowl, the spoon, the pie, the flip clock and the ketchup.
N=Noon(person); every picture: N.pose(f, M, minutes, ...) where M carries rest space to the world with the head bone."""
import bpy, math, numpy as np, random
from mathutils import Vector, Matrix
import people as Q, folk as FO, crowd as CR, uniform as U, character as C
from people import link, mat, prim, cloth, fabric
from base import lathe, mesh, tube, box, empty
import setpieces as S
V=Vector; pi=math.pi; R0=.205          # radius of the dial
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def txt(s,at,size,m,rot=(90,0,0),depth=.0,font=SERIF,align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=depth; c.align_x=align; c.align_y='CENTER'; c.font=bpy.data.fonts.load(font,check_existing=True); c.materials.append(m)
    o=link(bpy.data.objects.new('t',c)); o.location=at; o.rotation_euler=[math.radians(a) for a in rot]; return o
def par(o,e): o.parent=e; return o
def flat(name,pts,d,m,e=None):
    """a flat shape in X/Z, thickness d along Y, with a small bevel"""
    n=len(pts); P=[(x,-d/2,z) for x,z in pts]+[(x,d/2,z) for x,z in pts]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=mesh(name,P,F,m,False,e); b=o.modifiers.new('b','BEVEL'); b.width=min(.0015,d*.3); b.segments=2; return o
def face_mat():
    """old enamel, yellowed towards the rim, with fine cracks"""
    m=mat('Enamel',(.84,.78,.62),.22,Coat_Weight=.8); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeTexCoord'); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(g.outputs['Object'],ln.inputs[0]); r=N.new('ShaderNodeValToRGB'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=R0; L.new(ln.outputs['Value'],mr.inputs[0]); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=16; nz.inputs['Detail'].default_value=6; L.new(g.outputs['Object'],nz.inputs[0]); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nz.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.34; L.new(mr.outputs[0],ad.inputs[2]); L.new(ad.outputs[0],r.inputs[0])
    e=r.color_ramp.elements; e[0].position=.25; e[0].color=(.86,.80,.65,1); e[1].position=1.25 if False else 1.; e[1].color=(.50,.33,.14,1); q=e.new(.86); q.color=(.80,.70,.48,1)
    v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=13; L.new(g.outputs['Object'],v.inputs['Vector']); c=N.new('ShaderNodeMapRange'); c.inputs[1].default_value=0; c.inputs[2].default_value=.012; c.inputs[3].default_value=.62; L.new(v.outputs['Distance'],c.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(r.outputs[0],x.inputs[6]); L.new(c.outputs[0],x.inputs[7]); L.new(x.outputs[2],N['Principled BSDF'].inputs['Base Color']); return m
KEYS=('aa','ee','oo','mm','ff','smile','frown','grit','small')
# width, opening, how much of the top teeth show, corner lift
MS=dict(rest=(.052,.0022,.0,.0),aa=(.050,.030,.45,-.002),ee=(.061,.013,.9,.002),oo=(.026,.022,.0,.0),mm=(.050,.0004,0,-.001),ff=(.050,.006,1.,.0),smile=(.066,.002,0,.014),frown=(.052,.002,0,-.014),grit=(.066,.017,1.,-.004),small=(.030,.002,0,-.002))
def lipshape(w,o,lift,n=40):
    P=[]
    for i in range(n): a=2*pi*i/n; x=w*math.cos(a); z=o*math.sin(a)*(1 if math.sin(a)<0 else .8); P.append((x,z+lift*(abs(x)/w)**2.2))
    return P
class Noon:
    def __init__(s,h,O):
        """O: where the neck leaves the collar, rest space"""
        s.h=h; s.O=V(O); s.c=s.O+V((0,-.020,R0+.050)); e=s.root=link(bpy.data.objects.new('noon',None)); e.rotation_mode='QUATERNION'; s.lq=None
        brass=mat('NBrass',(.60,.36,.10),.26,1.); dark=mat('NIron',(.016,.015,.015),.42,.4); ink=mat('NInk',(.012,.010,.010),.4); black=mat('NHand',(.006,.006,.008),.30,.0,Coat_Weight=.6); en=face_mat(); L=[]
        g=s.g=link(bpy.data.objects.new('dial',None)); g.parent=e; g.location=s.c      # everything on the face hangs here; -Y is forward
        tilt=Matrix.Rotation(pi/2,4,'X')           # lathe axis Z -> -Y
        def lt(pr,m,n=72,cap=False): o=lathe(pr,m,n,'case',None,cap); o.matrix_basis=tilt; o.parent=g; return o
        d=lt([(0,.030),(R0*.55,.0295),(R0*.97,.026),(R0*.985,.020)],en,96); d.name='enamel'
        lt([(R0*.955,.0272),(R0*.965,.040),(R0*1.005,.050),(R0*1.045,.046),(R0*1.065,.030),(R0*1.05,.010),(R0*1.055,.0),(R0*1.055,-.045),(R0*1.02,-.066),(R0*.86,-.092),(R0*.5,-.105),(0,-.108)],brass)
        lt([(R0*1.062,-.004),(R0*1.078,-.008),(R0*1.078,-.030),(R0*1.062,-.034)],dark)
        for i in range(12):                        # rivets on the rim
            a=2*pi*(i+.5)/12; q=prim('sph',V((R0*1.025*math.sin(a),-.049,R0*1.025*math.cos(a))),(.011,.007,.011),dark,seg=14); q.parent=g
        for i in range(60):
            a=2*pi*i/60; r=R0*.915; b=i%5==0; o=prim('box',V((r*math.sin(a),-.0278,r*math.cos(a))),(.0042 if b else .0016,.001,.014 if b else .008),ink,(0,a,0),0); o.parent=g
        for i in range(1,13): a=2*pi*i/12; r=R0*.79; par(txt(str(i),(r*math.sin(a),-.0302,r*math.cos(a)-.001),.040 if i<10 else .036,ink),g)
        # neck post and the pendulum that he wears as a tie
        n_=tube([s.O+V((0,.012,-.09)),s.O+V((0,.006,-.01)),s.O+V((0,.0,.055)),s.O+V((0,.0,.09))],[.040,.036,.034,.050],brass,20,'neck',e)
        for z in(-.015,.012,.039): q=lathe([(.034,0),(.042,.004),(.042,.010),(.034,.014)],dark,28,'collar',e,False); q.location=s.O+V((0,.004,z))
        # eyes
        wh=mat('NEye',(.86,.84,.78),.08,Coat_Weight=1.); ir=mat('NIris',(.16,.36,.46),.12,Coat_Weight=1.); iro=mat('NIrisO',(.02,.05,.08),.2); s.eye=[]; R=.0365; s.R=R; lidm=mat('NLid',(.62,.47,.27),.42,Coat_Weight=.3)
        for sd in(-1,1):
            c=V((sd*.0655,-.020,-.010)); q=prim('sph',c,(2*R,2*R,2*R),wh,seg=40); q.parent=g; p=link(bpy.data.objects.new('gaze',None)); p.parent=g; p.location=c
            for a1,m,rr in((.44,iro,R+.0008),(.39,ir,R+.0014),(.17,ink,R+.0024)):
                P=[(0,-rr,0)];n=28
                for i in range(1,7): a=a1*i/6; P+=[(rr*math.sin(a)*math.cos(2*pi*j/n),-rr*math.cos(a),rr*math.sin(a)*math.sin(2*pi*j/n)) for j in range(n)]
                mesh('pup',P,[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(5) for j in range(n)],m,True,p)
            q=prim('sph',V((-.009,-R*.95,.012)),(.008,.004,.008),mat('Glint',(1,1,1),.2,emit=2.5),seg=12); q.parent=p; lids=[]
            for up in(1,-1):
                rr=R+.0035; P=[];n=28;k=10
                for i in range(k+1):
                    a=pi/2*i/k
                    for j in range(n+1): u=pi*j/n; P.append((rr*math.cos(u),-rr*math.sin(u)*math.cos(a),up*rr*math.sin(u)*math.sin(a)))
                o=mesh('lid',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)],lidm); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0035; m_.offset=1; hh=link(bpy.data.objects.new('lidh',None)); hh.parent=g; hh.location=c; hh.rotation_mode='XYZ'; o.parent=hh; lids.append(hh)
            bh=link(bpy.data.objects.new('brow',None)); bh.parent=g; bh.location=(sd*.066,-.054,.030); r_=random.Random(3+sd); H=[]
            for i in range(150):
                u=r_.uniform(-1,1); x=u*.036; z=.004*(1-u*u)+r_.uniform(-.0045,.0045); a=sd*u; H.append(([(x+sd*.013*w,-.002-.006*math.sin(w*2)+.001*r_.random(),z+.006*w*(.3+r_.random()*.5)-.004*w*w) for w in(0,.35,.7,1.)],False))
            o=link(bpy.data.objects.new('browh',S.curves(H,.00085,mat('NHair',(.050,.036,.028),.6),'brow',1))); o.parent=bh; s.eye.append((sd,p,*lids,bh))
        # the nose is the pin that the hands turn on
        nose=mat('NNose',(.56,.30,.075),.20,1.); q=lt([(.030,.024),(.031,.032),(.026,.040),(.0235,.055),(.024,.074),(.020,.088),(.010,.095),(0,.0965)],nose,36)
        # hands: spades, black
        def spade(L_,w,sp,pos):
            a=[(-w*.75,-.030),(-w,-.010),(-w*.8,.0)]; b=[(-w*.55,L_*pos-.016),(-sp*.55,L_*pos-.010),(-sp,L_*pos+.004),(-sp*.62,L_*pos+.020),(-w*.40,L_*pos+.034),(-w*.18,L_)]; l=a+b; return l+[(-x,z) for x,z in reversed(l)]
        s.mh=link(bpy.data.objects.new('minute',None)); s.hh=link(bpy.data.objects.new('hour',None))
        for o,(L_,w,sp,ps),y in((s.mh,(.163,.0085,.0170,.62),-.0690),(s.hh,(.122,.0125,.0270,.50),-.0610)): o.parent=g; o.location=(0,y,0); flat('spade',spade(L_,w,sp,ps),.005,black,o); q=lathe([(0,-.004),(.019,-.004),(.019,.004),(0,.004)],black,28,'hub',o,False); q.rotation_euler=(pi/2,0,0)
        # mouth
        s.mc=V((0,-.031,-.080)); lip=mat('NLip',(.42,.16,.11),.38,Coat_Weight=.4); ins=mat('NIn',(.035,.006,.006),.6); th=mat('NTeeth',(.80,.70,.46),.25,Coat_Weight=.5); s.keyed=[]
        def add(name,fn,F,m):
            o=mesh(name,fn(*MS['rest']),F,m); o.parent=g; o.location=s.mc; o.shape_key_add(name='Basis')
            for k in KEYS: kb=o.shape_key_add(name=k); kb.data.foreach_set('co',np.array(fn(*MS[k]),np.float32).ravel()); kb.slider_min=-1; kb.slider_max=2; kb.value=0
            s.keyed.append(o); return o
        n=40;k=8
        def lips(w,o_,t,l):
            A=lipshape(w+.004,o_+.0035,l,n); P=[]
            for i,(x,z) in enumerate(A):
                a=2*pi*i/n; th_=.0052*(.62+.38*abs(math.sin(a)))*(1.15 if math.sin(a)<0 else 1); dx,dz=A[(i+1)%n][0]-A[i-1][0],A[(i+1)%n][1]-A[i-1][1]; q=math.hypot(dx,dz)+1e-9; nx,nz=dz/q,-dx/q
                P+=[(x+nx*th_*math.cos(b)*1.0,-.003-th_*1.15*math.sin(b),z+nz*th_*math.cos(b)) for b in(2*pi*j/k for j in range(k))]
            return P
        add('lips',lips,[(i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j) for i in range(n) for j in range(k)],lip)
        add('inside',lambda w,o_,t,l:[(0,-.0010,0)]+[(x,-.0010,z) for x,z in lipshape(w+.003,o_+.003,l,n)],[(0,1+i,1+(i+1)%n) for i in range(n)],ins)
        def teeth(w,o_,t,l):
            P=[]; m_=10
            for j in range(m_+1):
                u=-1+2*j/m_; x=u*w*.80; top=o_*.8*math.sqrt(max(0,1-(.80*u)**2))+l*(.80*abs(u))**2.2+.001; hgt=min(.0095,o_*1.15)*t; P+=[(x,-.0022,top),(x,-.0022,top-hgt)]
            return P
        o=add('teeth',teeth,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(10)],th); o.data.shade_flat()
        # moustache: it has seen things
        r_=random.Random(7); H=[]
        for i in range(720):
            sd=r_.choice((-1,1)); u0=r_.random(); x0=.004+.046*u0; q=[]; ln=.026+.030*u0
            for w in np.linspace(0,1,7):
                a=u0*.9+w*1.15; x=x0+ln*.75*w*math.cos(min(1.5,a*.95)); z=.0265-.010*u0*u0-ln*w*math.sin(min(1.55,a*.95))*1.15+r_.uniform(-.0006,.0006); q.append((sd*x,-.008-.010*math.sin(pi*min(1,w+.25))-.003*r_.random(),z+r_.uniform(-.0040,.0040)*(1-w*.6)))
            H.append((q,False))
        o=link(bpy.data.objects.new('tache',S.curves(H,.0009,mat('NHair',(.050,.036,.028),.6),'tache',1))); o.parent=s.ta=link(bpy.data.objects.new('ta',None)); s.ta.parent=g; s.ta.location=s.mc
        s._hat(e,dark,brass); s._cuckoo(brass)
        # the spring
        s.spring=link(bpy.data.objects.new('spring',S.curves([([(.024*math.cos(t*.50)*(1-.3*t/90),.024*math.sin(t*.50)*(1-.3*t/90),.0023*t) for t in range(91)],False)],.0034,mat('NSteel',(.55,.55,.58),.2,1.),'spring',3))); s.sp=link(bpy.data.objects.new('sph',None)); s.sp.parent=g; s.sp.location=(R0*.80,-.02,R0*.72); s.sp.rotation_euler=(.25,1.05,0); s.spring.parent=s.sp
    def _hat(s,e,dark,brass):
        """black, flat brim, flat crown"""
        f=fabric('HatN',(.0085,.0080,.0085),.85,700,.35); H=s.hat=link(bpy.data.objects.new('hat',None)); H.parent=e; H.location=s.c+V((0,.016,R0*.93)); H.rotation_mode='XYZ'; n=72; P=[]; W=[]
        prof=[(1.92,.012),(1.95,.016),(1.90,.020),(1.5,.018),(1.12,.018),(1.02,.024),(.995,.040),(.97,.09),(.945,.128),(.90,.146),(.80,.150),(.60,.143),(.3,.139),(.0,.138)]
        under=[(1.92,.012),(1.5,.009),(1.05,.008),(.98,-.004),(.96,.03)]
        def ring(r,z):
            for j in range(n): a=2*pi*j/n; b=max(0,r-1.05); P.append((.150*r*math.cos(a)*(1+.10*b),.128*r*math.sin(a),z+.030*b*math.cos(a)**2*1.4-.022*b*math.sin(a)**2))
        for r,z in under[::-1]+prof: ring(r,z)
        m=len(under)+len(prof); o=mesh('hat',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)],f); o.parent=H
        q=mesh('band',[(.150*r*math.cos(2*pi*j/n),.128*r*math.sin(2*pi*j/n),z) for r,z in((1.025,.022),(1.03,.050)) for j in range(n)],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],mat('HatBand',(.075,.030,.012),.45)); q.parent=H; s.HZ=.095
    def _cuckoo(s,brass):
        """a little door in the front of the crown, and who lives there"""
        H=s.hat; w=mat('DoorW',(.11,.045,.016),.5); k=mat('Hole',(.004,.003,.003),.9); y=-.128*.962; c=V((0,y,s.HZ)); fr=[prim('box',c+V((0,-.002,0)),(.064,.010,.066),w,bevel=.002),prim('box',c+V((0,-.0055,0)),(.050,.006,.052),k,bevel=0)]
        for o in fr: o.parent=H
        s.door=link(bpy.data.objects.new('door',None)); s.door.parent=H; s.door.location=c+V((-.025,-.0085,0)); q=prim('box',V((.025,-.002,0)),(.050,.005,.052),w,bevel=.0015); q.parent=s.door; q=prim('sph',V((.042,-.006,0)),(.007,.007,.007),brass,seg=12); q.parent=s.door
        b=s.bird=link(bpy.data.objects.new('bird',None)); b.parent=H; b.location=c; fe=mat('Feather',(.20,.125,.075),.8); be=mat('Belly',(.42,.33,.23),.85); bk=mat('Beak',(.62,.34,.05),.4); ey=mat('BEye',(.9,.88,.8),.1); pu=mat('BPu',(.01,.01,.01),.1); L=[prim('sph',V((0,.004,-.004)),(.034,.052,.034),fe,seg=20),prim('sph',V((0,-.004,-.009)),(.026,.040,.026),be,seg=16),prim('sph',V((0,-.024,.010)),(.030,.030,.028),fe,seg=20),prim('cyl',V((0,.035,-.004)),(.008,.008,.05),brass,(pi/2,0,0),0)]
        for sd in(-1,1): L+=[prim('sph',V((sd*.0105,-.0345,.0155)),(.0105,.0085,.0105),ey,seg=14),prim('sph',V((sd*.0112,-.0385,.0140)),(.0045,.003,.0045),pu,seg=10),prim('sph',V((sd*.0105,-.0352,.0185)),(.0122,.0095,.0085),fe,seg=14),prim('sph',V((sd*.0105,-.0355,.0095)),(.0100,.0070,.0035),mat('Bag',(.10,.05,.05),.7),seg=12),prim('box',V((sd*.018,.010,-.002)),(.006,.040,.022),fe,(0,sd*.2,0),.003)]
        for i in range(5): L.append(prim('box',V(((i-2)*.0028,-.018+.001*i,.026)),(.0012,.004,.010),fe,(-.5+.2*i,(i-2)*.3,0),0))
        for o in L: o.parent=b
        s.beak=[]
        for up in(1,-1): j=link(bpy.data.objects.new('bk',None)); j.parent=b; j.location=(0,-.036,.0085); q=prim('cone',V((0,-.0085,up*.0012)),(.010,.0055,.019),bk,(pi/2,0,0),0) if False else mesh('bk',[(-.0055,0,0),(.0055,0,0),(0,0,up*.0055),(0,-.019,-.0006*up)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],bk,False); q.parent=j; s.beak.append((up,j))
    def key(s,o,f,*p):
        for x in p: o.keyframe_insert(x,frame=f)
    def pose(s,f,M,minutes=121.,look=(0,0),lid=.32,low=.25,brow=0.,by=0.,val={},hat=(0,0),door=0.,bird=0.,beak=0.,bturn=0.,spring=0.,t=0.,shake=0.,hand=(0,0)):
        """minutes since noon; look (-1..1 towards +X, up); lid 0 open..1 shut; brow - angry; hand: extra degrees on the minute, hour hand"""
        l,r,_=M.decompose()
        if s.lq and s.lq.dot(r)<0: r.negate()
        s.lq=r.copy(); s.root.location=l; s.root.rotation_quaternion=r; s.key(s.root,f,'location','rotation_quaternion')
        s.mh.rotation_euler=(0,math.radians(minutes%60*6+hand[0]),0); s.hh.rotation_euler=(0,math.radians(minutes/60*30+hand[1]),0); s.key(s.mh,f,'rotation_euler'); s.key(s.hh,f,'rotation_euler')
        for sd,p,u,d,h in s.eye:
            p.rotation_euler=(math.radians(-24)*look[1],0,math.radians(30)*look[0]); u.rotation_euler=(math.radians(-50+100*lid*.95),0,0); d.rotation_euler=(math.radians(58-80*low),0,0); h.location=(sd*.066,-.054,.030+.012*by-.006*max(0,-brow)); h.rotation_euler=(0,sd*brow*.40,0)
            for o in(p,u,d,h): s.key(o,f,'rotation_euler')
            s.key(h,f,'location')
        for o in s.keyed:
            for k in KEYS: kb=o.data.shape_keys.key_blocks[k]; kb.value=val.get(k,0); kb.keyframe_insert('value',frame=f)
        s.ta.location=s.mc+V((0,0,.006*val.get('aa',0)+.003*val.get('ee',0)+.002*val.get('smile',0))); s.key(s.ta,f,'location')
        s.hat.rotation_euler=(math.radians(hat[0]),math.radians(hat[1]),0); s.key(s.hat,f,'rotation_euler'); s.door.rotation_euler=(0,0,-math.radians(125)*door); s.key(s.door,f,'rotation_euler')
        s.bird.location=V((0,-.128*.962+.045-.100*bird,s.HZ)); s.bird.rotation_euler=(0,0,bturn); s.bird.scale=(1.35,)*3; s.key(s.bird,f,'location','rotation_euler')
        for up,j in s.beak: j.rotation_euler=(up*-.45*beak,0,0); s.key(j,f,'rotation_euler')
        s.sp.scale=(1,1,max(.02,spring)); w=.12*math.sin(t*19)*min(1,spring); s.sp.rotation_euler=(.25+w,1.05+w*.7,0); s.key(s.sp,f,'scale','rotation_euler')
def man():
    G='outfit_male_casualsuit05'
    def hide(s): B=C.to_blender(s.P)-[0,0,s.ground]; return (B[:,2]>1.33)&(np.abs(B[:,0])<.12)&((B[:,1]<-.02)|(B[:,2]>1.47))
    h=FO.Folk(dict(shape=Q.shape('caucasian',.55,'average','average',.7),skin='skin_old_caucasian_male.jpg',expression_set='caucasian',expressions=CR.EX,base={},hide=hide,dress=[(G,cloth((.012,.011,.012),normal=1.3,rough=.8),None),('shoes_shoes03',cloth((.035,.015,.008),rough=.4),None)])); nk=h.rig.data.bones['Neck'].head_local; h.eo=V((0,nk.y+.004,nk.z+.010)); h.sk_mouth=h.eo+V((0,-.055,.18)); h.TALL=1.; sh=fabric('ShirtN',(.055,.016,.014),.9,500,.2); pl=[prim('sph',V((0,nk.y+.012,nk.z-.050)),(.150,.110,.150),sh,seg=28),prim('sph',V((0,nk.y-.010,nk.z-.115)),(.120,.130,.170),sh,seg=28)]; h.rigid('Spine2',pl,'shirt')
    # gun belt; there is a soup spoon in the holster
    lea=mat('GunL',(.085,.032,.012),.42,Coat_Weight=.3); br=mat('NBrass',(.60,.36,.10),.26,1.); B=h.rig.data.bones; hz=B['Hips'].head_local.z+.035; A=h.garments[G][0]; Z=A[(np.abs(A[:,2]-hz)<.05)&(np.abs(A[:,0])<.27)]; cy=(Z[:,1].min()+Z[:,1].max())/2; a=np.arctan2(Z[:,1]-cy,Z[:,0]); r=np.hypot(Z[:,0],Z[:,1]-cy); T=np.linspace(-pi,pi,49)[:-1]; W=np.array([r[np.argsort(np.abs((a-t+pi)%(2*pi)-pi))[:5]].max() for t in T]); W=np.convolve(np.r_[W[-3:],W,W[:3]],np.ones(7)/7,'valid'); Rr=lambda t:float(np.interp((t+pi)%(2*pi)-pi,T,W,period=2*pi))+.012; c=V((0,cy,hz)); L=[Q.ring(c,Rr,.052,lea,name='belt')]; q=c+V((0,-Rr(-pi/2)-.006,0)); L.append(prim('box',q,(.070,.010,.056),br,bevel=.005))
    for i in range(16): t=-pi*.95+pi*2*i/16; x=c+V((math.cos(t)*(Rr(t)+.006),math.sin(t)*(Rr(t)+.006),0)); L.append(prim('cyl',x,(.009,.009,.034),br,bevel=.002,seg=12))
    t=pi+.12; x=c+V((math.cos(t)*(Rr(t)+.020),math.sin(t)*(Rr(t)+.02),-.105)); h.holster=x+V((0,0,.10)); L.append(prim('box',x,(.030,.072,.175),lea,(0,0,0),.014)); L.append(prim('box',x+V((-.016,0,.02)),(.004,.076,.016),br,bevel=.002)); h.rigid('Hips',L,'belt'); return h
def spoon():
    """soup spoon: origin where he holds it, bowl of the spoon along +Z"""
    m=mat('Silver',(.80,.79,.76),.12,1.); n=22; k=12; P=[]
    for i in range(k+1):
        u=i/k; r=.0235*math.sin(pi*min(1,(u*.94+.06)))**.62
        for j in range(n): a=2*pi*j/n; e=1.; P.append((r*math.cos(a)*1.0,.0,0))
    # bowl as a shallow dish
    P=[];rings=9
    for i in range(rings+1):
        q=i/rings
        for j in range(n): a=2*pi*j/n; P.append((.0235*q*math.cos(a),.0105*(1-q*q),.095+.034*q*math.sin(a)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(rings) for j in range(n)]; o=mesh('spb',P,F,m); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.0016
    import toppings as TP
    a=TP.sweep([V(p) for p in((0,0,-.092),(0,.002,-.075),(0,.002,-.03),(0,-.002,.03),(0,.0005,.063))],[.0105,.0100,.0062,.0042,.0055],.0016,m,(0,1,0),14,'sph')
    e=link(bpy.data.objects.new('spoon',None)); e.rotation_mode='QUATERNION'; o.parent=e; a.parent=e; return e
def bowl():
    e=link(bpy.data.objects.new('bowl',None)); e.rotation_mode='QUATERNION'; w=mat('BowlW',(.84,.82,.76),.12,Coat_Weight=1.); lathe([(0,.004),(.045,.004),(.048,0),(.052,0),(.054,.008),(.082,.030),(.100,.058),(.106,.070),(.109,.071),(.108,.066),(.098,.050),(.060,.018),(0,.014)],w,64,'bw',e,False); lathe([(.1055,.0655),(.1090,.0715),(.1095,.0690)],mat('BowlR',(.50,.02,.02),.12,Coat_Weight=1.),64,'br',e,False)
    m=mat('Soup',(.62,.115,.018),.16,Coat_Weight=.6,Subsurface_Weight=.15,Subsurface_Scale=.01); lathe([(0,.0570),(.05,.0570),(.0985,.0568),(.1015,.0585)],m,64,'sp',e,False); r=random.Random(5); g=mat('Herb',(.05,.16,.025),.6); c=mat('Carrot',(.80,.26,.03),.4); nd=mat('NoodleS',(.80,.62,.30),.4)
    for i in range(26): a=r.uniform(0,6.28); q=.085*math.sqrt(r.random()); prim('box',V((q*math.cos(a),q*math.sin(a),.0580)),(.007,.004,.001),g,(0,0,r.uniform(0,3)),0).parent=e
    for i in range(8): a=r.uniform(0,6.28); q=.080*math.sqrt(r.random()); prim('cyl',V((q*math.cos(a),q*math.sin(a),.0575)),(.017,.017,.005),c,(r.uniform(-.2,.2),.1,0),.001,20).parent=e
    return e
def steam(n=5,seed=1):
    """soft ribbons over the bowl; pose with .key(f, t)"""
    class St: pass
    s=St(); s.e=link(bpy.data.objects.new('steam',None)); m=mat('Steam',(1,1,1),1.); m.surface_render_method='BLENDED' if hasattr(m,'surface_render_method') else None; t=m.node_tree; N,L=t.nodes,t.links; em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.95,.86,1); em.inputs[1].default_value=.75; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); uv=N.new('ShaderNodeAttribute'); uv.attribute_name='fade'; ob=N.new('ShaderNodeMath'); ob.operation='MULTIPLY'; ob.inputs[1].default_value=.13; L.new(uv.outputs['Fac'],ob.inputs[0]); L.new(ob.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0]); r=random.Random(seed); s.r=[]; k=26; w=9
    for i in range(n):
        P=[(0,0,0)]*(k*w); o=mesh('steam',P,[(a*w+b,a*w+b+1,(a+1)*w+b+1,(a+1)*w+b) for a in range(k-1) for b in range(w-1)],m); o.parent=s.e; at=o.data.attributes.new('fade','FLOAT','POINT'); at.data.foreach_set('value',np.array([(math.sin(pi*b/(w-1))**2)*(math.sin(pi*min(1,a/(k-1)))**1.2) for a in range(k) for b in range(w)],np.float32)); o.visible_shadow=False; o.visible_diffuse=False; s.r.append((o,r.uniform(-.045,.045),r.uniform(-.03,.03),r.uniform(0,6),r.uniform(.7,1.3)))
    def upd(t):
        for o,x,y,ph,sp in s.r:
            P=[]
            for a in range(k):
                u=a/(k-1); z=.24*u*(.8+.2*sp); cx=x+.030*u*math.sin(5*u-t*1.7*sp+ph)+.012*math.sin(11*u-t*2.3+ph*2)*u; hw=.012+.034*u; tw=.8*math.sin(2.5*u-t*.9+ph)
                for b in range(w): q=(b/(w-1)-.5)*2*hw; P+=[cx+q*math.cos(tw),y+q*math.sin(tw)*.6,z]
            o.data.vertices.foreach_set('co',np.array(P,np.float32)); o.data.update()
    s.upd=upd; return s
# ---------------------------------------------------------------- Doreen
def hive(h):
    """a beehive. Straw rope, a door, tenants"""
    sk=h.sk; z0=sk['top']-.060; R=Q.band_radius(sk,z0,.016,.012); cy=sk['y']; m=mat('Straw',(.56,.30,.060),.62,Sheen_Weight=.4); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='DIAGONAL'; w.inputs['Scale'].default_value=62; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=3; L.new(g.outputs['Object'],w.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.17,.075,.012,1); r.color_ramp.elements[1].color=(.74,.45,.13,1); L.new(w.outputs[0],r.inputs[0]); L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.004; L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
    K=13; n=56; k=10; O=[]; z=z0-.010; rad=[1.10,1.24,1.33,1.38,1.40,1.39,1.35,1.28,1.18,1.04,.86,.62,.32]; back=.010
    for i,q in enumerate(rad):
        th=.0170; P=[]; zz=z0-.004+.0285*i-(.0006*i*i)
        for j in range(n):
            a=2*pi*j/n; rr=R(a)*q; c=(rr*math.cos(a),cy+back*i*.6+rr*math.sin(a)*.94,zz+(.016*max(0,math.sin(a)) if i<2 else 0)*-1)
            for l in range(k): e=2*pi*l/k; P.append((c[0]+th*math.cos(e)*math.cos(a),c[1]+th*math.cos(e)*math.sin(a),c[2]+th*math.sin(e)))
        O.append(mesh('coil',P,[(j*k+l,j*k+(l+1)%k,((j+1)%n)*k+(l+1)%k,((j+1)%n)*k+l) for j in range(n) for l in range(k)],m))
    top=z0-.004+.0285*(K-1)-.0006*(K-1)**2; ty=cy+back*(K-1)*.6; O.append(prim('sph',V((0,ty,top+.012)),(.055,.055,.035),m,seg=20)); i=3; y=cy+back*i*.6-R(-pi/2)*rad[3]*.94; zz=z0-.004+.0285*3.2-.006
    hole=mat('HiveIn',(.006,.004,.002),.9); O.append(prim('sph',V((0,y-.006,zz+.004)),(.056,.034,.050),hole,seg=24)); O.append(prim('box',V((0,y-.026,zz-.026)),(.070,.030,.006),mat('HiveSill',(.20,.10,.035),.6),(.12,0,0),.002))
    # a pencil stuck through it
    a=V((.62,-.55,.16)).normalized(); c=V((.085,cy-.045,z0+.215)); pc=prim('cyl',c,(.0085,.0085,.19),mat('Pencil',(.85,.50,.03),.4),a.to_track_quat('Z','Y').to_euler(),0,8); O.append(pc); O.append(prim('cyl',c+a*.099,(.0088,.0088,.012),mat('Eraser',(.75,.20,.22),.7),a.to_track_quat('Z','Y').to_euler(),0,12))
    h.rigid('Head',O,'hive'); h.hivec=V((0,cy+.03,z0+.17)); h.hivey=y; h.hivez=zz
class Bee:
    def __init__(s,i):
        s.i=i; r=random.Random(i*7+1); s.a=r.uniform(0,6.28); s.w=r.uniform(1.5,2.6)*r.choice((-1,1)); s.rr=r.uniform(.21,.30); s.z=r.uniform(-.10,.17); s.p=r.uniform(0,6); y=mat('BeeY',(.80,.46,.02),.7); k=mat('BeeK',(.012,.009,.006),.5); w=mat('BeeW',(.9,.92,.95),.1,Alpha=.35); e=s.e=link(bpy.data.objects.new('bee',None)); e.rotation_mode='QUATERNION'; L=[prim('sph',V((0,-.009,0)),(.011,.011,.011),k,seg=12),prim('sph',V((0,0,.001)),(.013,.013,.013),y,seg=12)]
        for j in range(4): L.append(prim('sph',V((0,.007+.0042*j,0)),(.0135-.0022*max(0,j-1),.0065,.0130-.0022*max(0,j-1)),(k,y,k,y)[j],seg=12))
        for o in L: o.parent=e
        s.wg=[]
        for sd in(-1,1): j=link(bpy.data.objects.new('w',None)); j.parent=e; j.location=(sd*.003,.0,.007); q=prim('sph',V((sd*.010,.003,0)),(.020,.009,.0006),w,(0,0,sd*.35),seg=12); q.parent=j; q.visible_shadow=False; s.wg.append((sd,j))
        e.scale=(1.35,)*3
    def key(s,f,c,t):
        def P(t): a=s.a+s.w*t; return V(c)+V((s.rr*math.cos(a)+.02*math.sin(t*5.1+s.p),s.rr*.9*math.sin(a),s.z+.035*math.sin(t*2.3+s.p)+.010*math.sin(t*7+s.p)))
        p=P(t); d=(P(t+.04)-p); q=d.to_track_quat('-Y','Z'); s.e.location=p; s.e.rotation_quaternion=q; s.e.keyframe_insert('location',frame=f); s.e.keyframe_insert('rotation_quaternion',frame=f)
        for sd,j in s.wg: j.rotation_euler=(0,sd*(-.5+.7*math.sin(f*2.4+s.i)),0); j.keyframe_insert('rotation_euler',frame=f)
def doreen():
    G='outfit_female_casualsuit01'; EX=dict(CR.EX); EX['bored']={'eye-left-slit':.75,'eye-right-slit':.75,'eye-left-closure':.16,'eye-right-closure':.16,'mouth-depression':.25}; f=FO.fem('caucasian',.7,'maxweight') if True else None
    h=FO.Folk(dict(CR.base,expressions=EX,shape={**f,'head/head-square':.35,'chin/chin-prominent-incr':.4,'mouth/mouth-scale-horiz-incr':.4,'nose/nose-scale-depth-incr':.3,'neck/neck-scale-vert-incr':.3},skin='skin_middleage_caucasian_female.jpg',eye_colour='eyes_green.png',eyebrows='eyebrows_eyebrow004',base={'eye-left-slit':.35,'eye-right-slit':.35,'mouth-depression':.25,'eyebrows-left-up':.25,'eyebrows-right-up':.25},dress=[(G,cloth((.50,.150,.170),normal=.3),None),('shoes_shoes01',cloth((.75,.74,.72),rough=.4),None)])); CR.finish(h); CR.specs(h,mat('SpecsD',(.35,.015,.02),.22,0,Coat_Weight=.8),.0205,.0021); hive(h)
    apron(h,G); h.TALL=1.; import cust as CU; CU.tan((.80,.68,.60)); return h
def apron(h,G):
    """white bib apron with a scalloped edge and a name"""
    A=h.garments[G][0]; B=h.rig.data.bones; w=fabric('Apron',(.82,.80,.75),.85,420,.25); tr=mat('ApTrim',(.60,.05,.07),.6); s2=B['Spine2'].head_local; z1=s2.z+.115; z0=B['Hips'].head_local.z-.02
    def front(x,z): q=A[(np.abs(A[:,2]-z)<.025)&(np.abs(A[:,0]-x)<.025)]; return float(q[:,1].min()) if len(q) else None
    n,k=24,30; P=[]; last={}
    prof=[[None]*(n+1) for _ in range(k+1)]
    for i in range(k+1):
        u=i/k; z=z1+(z0-z1)*u; hw=(.085+.02*u if u<.45 else .10+.085*min(1,(u-.45)/.12))
        for j in range(n+1):
            x=hw*(2*j/n-1); y=front(x,z)
            if y is None: y=last.get(j,-.10)
            last[j]=y; prof[i][j]=[x,y,z]
    Y=np.array([[p[1] for p in r] for r in prof]); 
    for _ in range(5): Yp=np.pad(Y,1,mode='edge'); Y=np.minimum(Y,(Yp[:-2,1:-1]+Yp[2:,1:-1]+Yp[1:-1,:-2]+Yp[1:-1,2:]+Yp[1:-1,1:-1])/5)
    P=[(prof[i][j][0],Y[i,j]-.010,prof[i][j][2]) for i in range(k+1) for j in range(n+1)]; o=mesh('apron',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)],w); o.modifiers.new('s','SOLIDIFY').thickness=.0025; L=[o]
    for sd in(0,n):
        L.append(tube([V(P[i*(n+1)+sd])+V((0,-.002,0)) for i in range(0,k+1)],.0045,tr,8,'trim'))
    L.append(tube([V(P[j])+V((0,-.002,0)) for j in range(n+1)],.0045,tr,8,'trim'))
    for sd,j in((-1,0),(1,n)): p=V(P[j]); q=[p]; 
    # name tag
    x,z=.072,z1-.045; y=min(p[1] for p in P if abs(p[0]-x)<.03 and abs(p[2]-z)<.03)-.006; c=V((x,y,z)); L+=[prim('box',c,(.092,.005,.032),mat('TagP',(.60,.05,.07),.35),(0,0,.12),.003)]; t=S.text('DOREEN',(0,0,0),.0185,mat('TagI',(.95,.92,.85),.5),(90,0,0),.0004); t.matrix_world=Matrix.Translation(c+V((-.0004,-.0034,0)))@Matrix.Rotation(.12,4,'Z')@Matrix.Rotation(pi/2,4,'X'); bpy.context.view_layer.update(); L.append(t); h.rigid('Spine2',L,'apron')
# ---------------------------------------------------------------- on the wall
class Flip:
    """a big flip clock. Origin at its middle, faces +Y (the customers)"""
    def __init__(s,at):
        e=s.e=empty('flip',at); k=mat('FlipK',(.012,.012,.014),.35,Coat_Weight=.5); c=mat('Chrome',(.78,.79,.81),.10,1.); s.w=mat('FlipW',(.96,.90,.74),.5,emit=.55); W=1.02;Hh=.44; s.H=.33; box((-W/2-.03,-.05,-Hh/2-.03),(W/2+.03,.045,Hh/2+.03),c,'fc',.02,e); box((-W/2,.03,-Hh/2),(W/2,.052,Hh/2),k,'fb',.008,e); s.cards={}; s.x=(.300,-.045,-.300); s.cw=.225
        for z in(-.07,.07): prim('cyl',V((.145,.056,z)),(.042,.042,.012),s.w,(pi/2,0,0),0).parent=e
        s.leaf=[]
        for i,x in enumerate(s.x):
            for up in(1,-1): box((x-s.cw/2,.052,.002 if up>0 else -s.H/2),(x+s.cw/2,.058,s.H/2 if up>0 else -.002),mat('FlipC',(.035,.035,.038),.45,Coat_Weight=.3),'fl',.004,e)
            box((x-s.cw/2-.006,.058,-.0022),(x+s.cw/2+.006,.0605,.0022),k,'ax',0,e)
        s.d={}
    def half(s,ch,up,parent,y):
        """half of a figure, cut by the middle line"""
        o=txt(ch,(0,0,0),.33,s.w,(90,0,180),0,'/usr/share/fonts/opentype/inter/Inter-Bold.otf'); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); bpy.data.objects.remove(o); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,.0025 if up else -.0025),plane_no=(0,0,1),clear_outer=not up,clear_inner=up); b.to_mesh(me); b.free(); q=link(bpy.data.objects.new('fig',me)); q.parent=parent; q.location=(0,y,0); return q
    def show(s,seq,frames,T,dur=.16):
        """seq: [(second, 'hmm')...]; the last figure flips over at that second"""
        for i in range(3):
            chs=[(t,x[i]) for t,x in seq]; x=s.x[i]; pv=empty('col',(x,0,0)); pv.parent=s.e
            steps=[chs[0]]+[b for a,b in zip(chs,chs[1:]) if b[1]!=a[1]]
            for ch in sorted({c for _,c in steps}):
                for up in(True,False):
                    o=s.half(ch,up,pv,.0592)
                    for f in frames:
                        t=T(f); cur=[k for k,(a,c) in enumerate(steps) if t>=a][-1] if t>=steps[0][0] else 0; a,c=steps[cur]; u=(t-a)/dur if cur else 2; prev=steps[cur-1][1] if cur else c
                        on=(c==ch) if up else ((c==ch) if u>=1 else (prev==ch)); o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
            if len(steps)>1:
                lf=empty('leaf',(0,.060,0)); lf.parent=pv; card=box((-s.cw/2,.0,.002),(s.cw/2,.004,s.H/2),mat('FlipC',(.035,.035,.038),.45),'lf',0,lf)
                for f in frames:
                    t=T(f); u=2
                    for a,c in steps[1:]:
                        if a<=t<a+dur: u=(t-a)/dur
                    lf.rotation_euler=(-pi*min(u,1),0,0); lf.keyframe_insert('rotation_euler',frame=f); card.hide_render=u>=1; card.keyframe_insert('hide_render',frame=f)
def signs(M):
    """what the wall says, in plain sight"""
    import diner as D
    y=D.YK+.06; w=mat('SignW',(.86,.80,.66),.5); r=mat('SignR',(.52,.018,.020),.5); k=mat('SignK',(.02,.018,.018),.5)
    def board(x0,x1,z0,z1,L):
        box((x0-.02,y-.02,z0-.02),(x1+.02,y+.01,z1+.02),M['chrome'],'sf',.006); box((x0,y,z0),(x1,y+.018,z1),w,'sb')
        for s,z,sz,m in L: txt(s,((x0+x1)/2,y+.020,z),sz,m,(90,0,180),0,'/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
    board(.72,1.62,2.06,2.74,[('LUNCH',2.62,.15,r),('ENDS AT',2.46,.105,k),('2:00',2.23,.27,r)]); board(-1.62,-.72,2.06,2.74,[('SOUP',2.62,.15,r),('READY AT',2.46,.105,k),('2:00',2.23,.27,r)])
# ---------------------------------------------------------------- pie and ketchup
def pie(e,gone):
    """a slice of cherry pie on a plate; gone 0..1: how much of it has been eaten, from the tip"""
    crust=mat('Crust',(.62,.36,.12),.7); ch=mat('Cherry',(.42,.010,.014),.18,Coat_Weight=1.); L=.135; a=.42; x0=gone*L; P=[];n=8
    if gone<.97:
        for z in(0,.006): P+=[(x0,-(x0+.004)*math.tan(a/2)*1.,z),(x0,(x0+.004)*math.tan(a/2),z),(L,L*math.tan(a/2),z),(L,-L*math.tan(a/2),z)]
        F=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]; o=mesh('crb',P,F,crust,False,e); o.location=(-L*.55,0,.010); r=random.Random(4)
        for z in(.012,.020,.028):
            for i in range(26):
                x=r.uniform(.01,L-.012); y=r.uniform(-1,1)*x*math.tan(a/2)*.9
                if x>x0+.006: q=prim('sph',V((x-L*.55,y,.010+z)),(.017,.017,.015),ch,seg=12); q.parent=e
        P=[(x,y,z) for z in(.045,.052) for x,y in((x0,-(x0+.003)*math.tan(a/2)),(x0,(x0+.003)*math.tan(a/2)),(L,L*math.tan(a/2)),(L,-L*math.tan(a/2)))]; o=mesh('crt',P,F,crust,False,e); o.location=(-L*.55,0,0)
        o=tube([(L-.004-L*.55,y*L*math.tan(a/2)*1.05,.036) for y in np.linspace(-1,1,9)],[.017+.002*(i%2) for i in range(9)],crust,12,'edge',e)
def glob(m,seed=3):
    """ketchup in mid air: a long drop with a tail"""
    r=random.Random(seed); n=22;k=26;P=[]
    for i in range(k+1):
        u=i/k; z=-.075+.15*u; rr=.024*math.sin(pi*min(1,u*1.0))**.8*(1.25-.95*u)+.0015
        for j in range(n): a=2*pi*j/n; q=rr*(1+.10*math.sin(3*a+u*7)+.08*math.sin(2*a-u*11)); P.append((q*math.cos(a)+.010*math.sin(u*6),q*math.sin(a)+.006*math.cos(u*7),z))
    return mesh('glob',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]+[tuple(range(n))[::-1],tuple(k*n+j for j in range(n))],m)
