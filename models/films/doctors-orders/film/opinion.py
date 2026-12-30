"""SECOND OPINION: the wife in her bowl, Salandra, the experts, the hot dog vendor, and the places they work.
Bowl(): a mixing bowl of spaghetti with a red hat and pearls, one empty to move. MAKE[letter]() builds a person. clinic, theatre, hall, couch, lab, pad, space, cart: the sets."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, food as FD, noir as N, people as Q, folk as FO, crowd as CR, troupe as TR, shrimp as S, spag, setpieces as SP, home as HM, mel as ME, character as C
from base import box, boxes, mesh, tube, lathe, texmat
from people import mat, prim, link, cloth, fabric
from setpieces import text
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'
def M_(n,*a,**k): return bpy.data.materials.get(n) or mat(n,*a,**k)
def steel(): return M_('SteelB',(.62,.63,.64),.22,1.)
def catch(fn):
    """run fn and return the objects it made"""
    b=set(bpy.data.objects); r=fn(); return r,[o for o in bpy.data.objects if o not in b]
def group(objs,name='grp'):
    e=link(bpy.data.objects.new(name,None)); e.rotation_mode='QUATERNION'
    for o in objs:
        if o.parent is None: o.parent=e
    return e
# ------------------------------------------------------------------ the wife
def bowl(hat=True,noodles=True,pearls=True,chute=False):
    """origin at the foot of the bowl. Rim at z=.12, r=.17"""
    def make():
        w=M_('Enamel',(.80,.77,.68),.18,Coat_Weight=.7); b=M_('EnamelRim',(.03,.07,.22),.25,Coat_Weight=.5)
        lathe([(.0,.0),(.055,0),(.060,.006),(.095,.022),(.136,.060),(.164,.112),(.168,.118),(.164,.121),(.158,.113),(.130,.064),(.090,.028),(.0,.014)],w,56,cap=False); r=tube([(.167*math.cos(a),.167*math.sin(a),.119) for a in np.linspace(0,2*pi,57)],.0042,b,8)
        if noodles:
            s=spag.Spag(None,(0,0),-9,R=.150,H=.095,n=300,k=36,rad=.0043,floor=.070,seed=4,meat=3,still=True); P=s.P1; q=np.hypot(P[...,0],P[...,1]); k=np.minimum(1,.150/np.maximum(q,1e-6)); P[...,0]*=k; P[...,1]*=k; q=np.minimum(q,.150); P[...,2]=np.maximum(P[...,2],.030+.075*(q/.150)**2.2); s.done=0; s.tick(0); s.core.scale=(1.,1.,1.)
            if hat: o=HM.ladyhat(); o.matrix_world=Matrix.Translation((.004,.012,s.top()-.012))@Matrix.Rotation(-.16,4,'X')@Matrix.Rotation(.10,4,'Y')@Matrix.Scale(.80,4); o.name='wifehat'
            if pearls: o=N.beads((.108,.106),44,.0068); o.location=(0,0,s.hgt(.108)+.004); o.rotation_euler=(-.10,.04,0); o.name='wifepearls'
    _,L=catch(make); bpy.context.view_layer.update(); return group(L,'bowl')
def salandra():
    h=S.shrimp(hat=False,lady=True); b=h.rig.data.bones; O=h.eo; L=[]
    ht=HM.ladyhat(); ht.matrix_world=Matrix.Translation(h.crown+V((0,.0,-.004)))@Matrix.Rotation(-.15,4,'X')@Matrix.Scale(1.12,4); bpy.context.view_layer.update(); ht.data.transform(ht.matrix_world); ht.matrix_world=Matrix.Identity(4); h.weld('ladyhat',ht,'Head')
    for z,R,sag in((-.012,(.090,.088),.012),(-.040,(.104,.102),.040)): q=N.beads(R,40,.0075,sag); q.location=O+V((0,.004,z)); L.append(q)
    h.rigid('Spine2',L,'pearls'); return h
# ------------------------------------------------------------------ people
def man(eth,old,weight,skin,hair,garment,col,eyes='eyes_brown.png',brow='eyebrows_eyebrow003',extra={},b_={},shoes=(.015,.015,.017),muscle='average',fem=False,**k):
    sh=FO.fem(eth,old) if fem else Q.shape(eth,old,muscle,weight,.35); h=FO.Folk(dict(CR.base,shape={**sh,**extra},skin=skin,eye_colour=eyes,eyebrows=brow,base=b_,**({'hair':hair} if hair else {}),dress=[(garment,cloth(col,normal=1.2),None),('shoes_shoes01',cloth(shoes,rough=.4),None)],**k)); CR.finish(h); TR.slim(h); h.TALL=1.; h.gn=garment; return h
def chest(h,x,z,w=.03):
    g=h.garments[h.gn][0]; q=g[(np.abs(g[:,2]-z)<.03)&(np.abs(g[:,0]-x)<w)]; return float(q[:,1].min()) if len(q) else -.12
def steth(h,hang=True):
    """round the neck, both ends on the chest"""
    k=M_('Rubber2',(.012,.012,.014),.35); s=steel(); b=h.rig.data.bones; n=b['Neck'].head_local; z=n.z; P=[]
    for x,dz in((-.070,-.21),(-.078,-.12),(-.080,-.05)): P.append((x,chest(h,x,z+dz)-.012,z+dz))
    P+=[(-.075,n.y-.03,z+.030),(-.055,n.y+.055,z+.050),(0,n.y+.085,z+.055),(.055,n.y+.055,z+.050),(.075,n.y-.03,z+.030)]
    for x,dz in((.080,-.05),(.078,-.12),(.066,-.19)): P.append((x,chest(h,x,z+dz)-.012,z+dz))
    L=[tube([tuple(p) for p in G.rail([V(p) for p in P],60)],.0052,k,8)]; e=V(P[0]); L.append(prim('cyl',e+V((0,-.004,-.018)),(.044,.044,.013),s,(pi/2,0,0),.003)); h.rigid('Spine2',L,'steth')
def face_r(h,z):
    H=h.sk['H']; Q_=H[np.abs(H[:,2]-z)<.012]; a=np.arctan2(Q_[:,1]-h.sk['y'],Q_[:,0]); r=np.hypot(Q_[:,0],Q_[:,1]-h.sk['y']); T=np.linspace(-pi,pi,73); R=np.array([max([.05]+list(r[np.abs((a-t+pi)%(2*pi)-pi)<.11])) for t in T]); return lambda t:float(np.interp(t,T,R))
def mask(h,down=False,col=(.45,.68,.72)):
    """a surgeon's paper mask, over the nose or pulled down under the chin"""
    m=fabric('MaskPaper',col,.9,300,.2); mc=h.sk_mouth.z; y=h.sk['y']; n,k=30,12; A=np.linspace(-pi/2-1.12,-pi/2+1.12,n+1); Z=np.linspace(mc-.046,mc+.040,k+1); R=np.array([[face_r(h,z)(a) for a in A] for z in Z]); ker=np.array([.25,.5,.25])
    for _ in range(3): R[1:-1]=np.maximum(R[1:-1],R[:-2]*.25+R[1:-1]*.5+R[2:]*.25); R[:,1:-1]=np.maximum(R[:,1:-1],R[:,:-2]*.25+R[:,1:-1]*.5+R[:,2:]*.25)
    R+=.007; P=[]; dz=-.066 if down else 0
    for i,z in enumerate(Z):
        for j,a in enumerate(A): e=abs((a+pi/2)/1.12); zz=mc+(z-mc)*(1-.55*e**3)*(.62 if down else 1); r=R[i,j]-(.020 if down else 0); P.append((r*math.cos(a),y+r*math.sin(a)+.0022*math.sin(i*2.6),zz+dz))
    o=mesh('mask',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)],m); o.modifiers.new('s','SOLIDIFY').thickness=.0018; L=[o]; w=M_('MaskLoop',(.85,.85,.85),.7); sk=h.sk
    if not down:
        for s in(-1,1):
            for q in(.016,-.016): L.append(tube([(s*R[k//2,n]*math.sin(1.12),y-R[k//2,n]*math.cos(1.12),mc+q),(s*(sk['w']+.008),y+.0,mc+.030+q),(s*(sk['w']+.012),y+.030,mc+.050+q*1.6)],.0013,w,6))
    h.rigid('Head',L,'mask')
def scrubcap(h,col):
    sk=h.sk; z=sk['top']-.072; R=Q.band_radius(sk,z,.016,.014); c=V((0,sk['y'],z)); m=fabric('ScrubCap%.2f'%sum(col),col,.9,300,.3); n,k=56,12; P=[]
    for i in range(k+1):
        u=i/k*pi/2
        for j in range(n): a=2*pi*j/n; q=R(a)*math.cos(u)**.55*(1+.018*math.sin(a*9)*(i<9)); P.append((q*math.cos(a),c.y+q*math.sin(a),c.z+.094*math.sin(u)-.016*max(0,math.sin(a))*(1-i/k)+.012*max(0,-math.sin(a))*(1-i/k)))
    o=mesh('cap',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)],m); o.modifiers.new('s','SOLIDIFY').thickness=.003; b=Q.ring(c+V((0,0,.004)),lambda a:R(a)+.004,.020,m); h.rigid('Head',[o,b],'cap')
CS3='outfit_male_casualsuit06'; DB='outfit_toigo_male_double-breasted_suit'; FDB='outfit_toigo_female_double-breasted_suit'
def doctor():
    h=man('caucasian',.95,'average','skin_old_caucasian_male.jpg','hair_short02',DB,(.95,.95,.92),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-oval':.4,'nose/nose-scale-depth-incr':.4},{'eyebrows-left-inner-up':.35,'eyebrows-right-inner-up':.35}); FO.grey_hair(h,(.14,.135,.13),(.70,.69,.66),.75); S.coat(h,DB,(.64,.64,.62),.52); steth(h); CR.specs(h,mat('SpecG',(.70,.50,.18),.25,1.)); return h
def surgeon(down=False):
    h=man('african',.35,'average','skin_middleage_african_female.jpg','hair_ponytail01',CS3,(.045,.24,.20),'eyes_darkbrown.png','eyebrows_eyebrow004',{'head/head-oval':.3},{},fem=True,shoes=(.7,.7,.7)); scrubcap(h,(.035,.20,.17)); mask(h,down); return h
def nurse():
    h=man('asian',.25,'average','skin_young_asian_male.jpg','hair_short04',CS3,(.045,.24,.20),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-rectangular':.3},{},shoes=(.7,.7,.7)); scrubcap(h,(.035,.20,.17)); mask(h); return h
def second():
    h=man('caucasian',.45,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS3,(.045,.24,.20),'eyes_green.png','eyebrows_eyebrow008',{'head/head-square':.4},{},shoes=(.7,.7,.7)); scrubcap(h,(.035,.20,.17)); mask(h); CR.specs(h,mat('SpecK',(.012,.010,.010),.25)); return h
def shrink():
    h=man('african',.75,'average','skin_middleage_african_male.jpg','hair_short04','outfit_male_elegantsuit01',(.21,.12,.055),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-oval':.5,'nose/nose-scale-depth-incr':.2},{'eye-left-slit':.25,'eye-right-slit':.25,'mouth-corner-puller':.15}); FO.grey_hair(h,(.08,.08,.08),(.55,.54,.52),.75); Q.beard(h,h.sk); CR.specs(h,mat('SpecG',(.70,.50,.18),.25,1.),.022); return h
def rocket():
    h=man('caucasian',.45,'average','skin_middleage_caucasian_female.jpg','hair_afro01',FDB,(.95,.95,.92),'eyes_ice.png','eyebrows_eyebrow004',{'head/head-oval':.4,'eyes/l-eye-scale-incr':.8,'eyes/r-eye-scale-incr':.8},{'eye-left-opened-up':.5,'eye-right-opened-up':.5,'mouth-corner-puller':.3},fem=True); FO.grey_hair(h,(.22,.05,.012),(.72,.25,.06),.6); S.coat(h,FDB,(.64,.64,.62),.50); CR.specs(h,mat('SpecR',(.55,.02,.02),.25),.028,.0032); return h
def vendor():
    h=man('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS3,(.62,.60,.56),'eyes_brown.png','eyebrows_eyebrow008',{'head/head-square':.5,'cheek/l-cheek-volume-incr':.6,'cheek/r-cheek-volume-incr':.6,'stomach/stomach-pregnant-incr':.8,'chin/chin-prominent-incr':.3},{'eye-left-slit':.45,'eye-right-slit':.45}); h.gn=CS3
    # moustache
    mc=h.sk_mouth; r=random.Random(2); L=[]
    for i in range(460):
        sd=r.choice((-1,1)); x0=r.uniform(.001,.032); a=r.uniform(-.004,.004); L.append(([(sd*(x0+.011*u),mc.y-.006-.007*math.sin(u*2.2+.3)+.012*(x0/.03)**2,mc.z+.0185+a-.016*u-.006*(x0/.03)**2) for u in np.linspace(0,1,6)],False))
    h.weld('tache',SP.curves(L,.0008,mat('Tache',(.05,.022,.010),.6),'tache',1),'Head')
    # folded paper hat
    sk=h.sk; z=sk['top']-.052; R=Q.band_radius(sk,z,.014,.012); w=mat('PaperHat',(.85,.84,.80),.8); rd=mat('HatStripe',(.65,.02,.02),.7); n=56; P=[]; prof=((1.,0,0),(1.03,.020,0),(1.035,.032,0),(1.05,.070,.35),(.98,.092,.80)); F=[]
    for q,dz,pn in prof:
        for j in range(n): a=2*pi*j/n; x,y=R(a)*q*math.cos(a),R(a)*q*math.sin(a); P.append((x*(1-pn*.75),sk['y']+y*(1.04+.06*pn),z+dz+.014*pn*abs(math.sin(a))))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)]+[tuple(range(4*n,5*n))]; o=mesh('phat',P,F,w); o.data.materials.append(rd); o.data.polygons.foreach_set('material_index',[1 if i//n==1 else 0 for i in range(len(F))]); o.matrix_world=Matrix.Translation((0,sk['y'],z))@Matrix.Rotation(-.10,4,'X')@Matrix.Rotation(.10,4,'Y')@Matrix.Translation((0,-sk['y'],-z)); bpy.context.view_layer.update(); h.rigid('Head',[o],'phat')
    # striped apron
    g=h.garments[CS3][0]; b=h.rig.data.bones; z1=b['Spine2'].head_local.z+.10; z0=b['LeftUpLeg'].head_local.z-.22; m=mat('ApronW',(.80,.78,.72),.9); rs=mat('ApronR',(.60,.03,.03),.9); n,k=28,20; P=[]; hw=lambda u:.115+.12*min(1,max(0,(u-.18)/.16)); prev=None; Y=[]
    for i in range(k+1):
        u=i/k; zz=z1+(z0-z1)*u; row=[]
        for j in range(n+1): x=hw(u)*(2*j/n-1); q=g[(np.abs(g[:,2]-zz)<.03)&(np.abs(g[:,0]-x)<.035)]; row.append(float(q[:,1].min()) if len(q) else -.10)
        row=np.convolve(np.r_[row[0],row,row[-1]],[.25,.5,.25],'valid'); row=np.minimum(row,prev+.012) if prev is not None else row; prev=row; Y.append(row)
        P+=[(hw(u)*(2*j/n-1),row[j]-.014,zz) for j in range(n+1)]
    P=np.array(P); F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)]; W=np.zeros((len(P),len(h.bones)),np.float32); I=h.bones.index; hz=b['Hips'].head_local.z; up=np.clip((P[:,2]-hz)/.25,0,1); W[:,I('Spine1')]=up; W[:,I('Hips')]=1-up; o=h.skinned('apron',P,F,W,[m,rs],.003,1); o.data.polygons.foreach_set('material_index',[1 if (i%n)//2%2 else 0 for i in range(len(F))]); return h
MAKE=dict(s=lambda d:S.shrimp(),g=lambda d:salandra(),a=lambda d:doctor(),b=lambda d:surgeon(d.get('down',False)),c=lambda d:nurse(),d=lambda d:second(),f=lambda d:shrink(),r=lambda d:rocket(),h=lambda d:vendor())
# ------------------------------------------------------------------ things held
def scalpel(): s=steel(); return group([tube([(0,0,-.09),(0,0,.035)],.0045,s,8),mesh('blade',[(-.0008,-.006,.035),(-.0008,.005,.035),(0,-.001,.085),(.0008,-.006,.035),(.0008,.005,.035)],[(0,1,2),(3,2,4),(0,2,3),(1,4,2)],s,False)],'scalpel')
def grater():
    s=steel(); k=M_('GraterHole',(.05,.05,.055),.5); w,d,h=.052,.038,.20; P=[(sx*w*(1-.25*u),sy*d*(1-.25*u),h*u) for u in(0,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; L=[mesh('grater',P,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],s,False)]; it=[]
    for i in range(9):
        for j in range(5): z=.03+.017*i; x=(j-2)*.017+(.0085 if i%2 else 0)-.004; f=d*(1-.25*z/h); L.append(prim('sph',V((x,-f,z)),(.009,.004,.007),k,bevel=0,seg=8))
    L.append(tube([(-.025,0,h),(-.022,0,h+.035),(.022,0,h+.035),(.025,0,h)],.006,M_('GrHandle',(.5,.02,.02),.35),10)); return group([base.joined(L,'grater') if 0 else o for o in L] if 0 else L,'grater')
def cheese(): return mesh('parm',[(-.05,-.03,-.025),(.05,-.03,-.025),(0,.05,-.025),(-.05,-.03,.03),(.05,-.03,.03),(0,.05,.03)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],FD.noisy('Parm',[(.3,(.80,.58,.22)),(.7,(.90,.72,.36))],30,.6,.3),False)
def tongs():
    s=steel(); L=[]
    for x in(-1,1): L.append(tube([(0,0,-.10),(x*.018,0,-.04),(x*.030,0,.06),(x*.012,0,.15)],[.005,.006,.005,.007],s,8))
    return group(L,'tongs')
def mustard():
    y=M_('MustB',(.85,.50,.01),.35,Coat_Weight=.4); return group([lathe([(.0,0),(.030,0),(.032,.006),(.032,.115),(.026,.128),(.018,.132),(.016,.140),(.005,.180),(.0,.181)],y,28)],'mustard')
def ketchup():
    y=M_('KetB',(.62,.012,.008),.35,Coat_Weight=.4); return group([lathe([(.0,0),(.030,0),(.032,.006),(.032,.115),(.026,.128),(.018,.132),(.016,.140),(.005,.180),(.0,.181)],y,28)],'ketchup')
def hotdog():
    """along X, open side up"""
    b=FD.noisy('Bun',[(.3,(.62,.30,.09)),(.7,(.80,.48,.18))],9,.55,.15,.002,3,Subsurface_Weight=.15,Subsurface_Scale=.01); s=M_('Sausage',(.42,.085,.028),.28,Coat_Weight=.5); y=M_('Mustard',(.88,.55,.02),.3,Coat_Weight=.5); L=[]
    for sy in(-1,1): o=prim('sph',V((0,sy*.020,.0)),(.165,.034,.046),b,(sy*.22,0,0),0,28); L.append(o)
    L.append(prim('sph',V((0,0,-.012)),(.160,.050,.026),b,bevel=0)); L.append(tube([(-.098,0,.020),(-.088,0,.017),(-.05,0,.014),(.05,0,.014),(.088,0,.017),(.098,0,.020)],[.004,.0125,.0135,.0135,.0125,.004],s,16)); L.append(tube([(x,.008*math.sin(x*130),.028) for x in np.linspace(-.075,.075,60)],.0034,y,8))
    w=M_('WaxPaper',(.85,.84,.80),.6); P=[];n=14
    for i in range(2):
        for j in range(n+1): a=pi+pi*j/n; P.append(((-.062,.062)[i],.040*math.cos(a),.004+.036*math.sin(a)))
    L.append(mesh('wax',P,[(j,j+1,n+2+j,n+1+j) for j in range(n)],w)); return group(L,'hotdog')
def notepad(): return group([prim('box',V((0,0,0)),(.15,.012,.21),M_('Pad',(.80,.70,.25),.8),bevel=.002),prim('box',V((0,.008,0)),(.155,.006,.215),M_('PadB',(.10,.05,.03),.6),bevel=.002)],'notepad')
PROP=dict(scalpel=scalpel,fork=lambda:group([N.fork()],'forkg'),grater=grater,cheese=lambda:group([cheese()],'cheeseg'),tongs=tongs,mustard=mustard,ketchup=ketchup,hotdog=hotdog,notepad=notepad,rag=lambda:group([mesh('rag',[(x*.12-.06+.01*math.sin(z*9),.02*math.sin(x*9+z*4),-.20*z+.02) for z in np.linspace(0,1,12) for x in np.linspace(0,1,10)],[(i*10+j,i*10+j+1,(i+1)*10+j+1,(i+1)*10+j) for i in range(11) for j in range(9)],M_('Rag',(.72,.70,.66),.95))],'rag'))
class Tube:
    """the stethoscope in use: from his ears to a place that moves"""
    def __init__(s,a,to):
        s.a,s.to=a,to; s.k=ME.Skin((3,40),.0046,M_('Rubber2',(.012,.012,.014),.35),8); s.d=prim('cyl',V((0,0,0)),(.046,.046,.014),steel(),bevel=.003); s.d.name='runner_chest'
    def tick(s,t):
        h=s.a.p; sk=h.sk; L=[]; e=[s.a.point('Head',V((q*(sk['w']+.004),sk['y']+.010,h.eye.z-.022)),t) for q in(-1,1)]; j=s.a.point('Head',V((0,sk['f']-.055,h.sk_mouth.z-.150)),t); to=V(s.to(t)); m=j.lerp(to,.5)+V((0,0,-.10))
        for x in e: d=(j-x); out=(x-(e[0]+e[1])/2).normalized(); L.append([tuple(p) for p in G.rail([x,x+out*.012+d*.35+V((0,0,-.01)),j+out*.02+V((0,0,.03)),j],40)])
        L.append([tuple(p) for p in G.rail([j,j+V((0,0,-.05)),m,to+V((0,0,.03)),to],40)]); s.k.put(L); s.d.location=to
# ------------------------------------------------------------------ rooms.  People face the camera, which stands at -Y
TZ=.86; TB=(0,.62)       # height and middle of the examination table, the operating table
def shell(wall,floor,x0=-2.8,x1=2.8,y1=2.4,hh=3.0,low=None,left=True,right=False):
    base.stage((768,432),6); N.night((.10,.11,.12)); box((x0,-4.5,-.05),(x1+3,y1,0),floor); box((x0,y1,0),(x1+3,y1+.1,hh),wall); box((x0,-1.5,hh),(x1+3,y1,hh+.05),M_('CeilW',(.6,.6,.58),.9))
    if left: box((x0-.1,-4.5,0),(x0,y1,hh),wall)
    if right: box((x1,-4.5,0),(x1+.1,y1,hh),wall)
    if low: box((x0,y1-.02,0),(x1+3,y1,.10),low); left and box((x0,-4.5,0),(x0+.02,y1,.10),low)
def tiles(name,a,b,sx=6.,sz=6.,line=.035):
    """square tiles in two tones with grout, for walls (x+y, z)"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; g=n.new('ShaderNodeNewGeometry'); br=n.new('ShaderNodeTexBrick'); br.offset=0; br.squash=1; br.inputs['Color1'].default_value=(*a,1); br.inputs['Color2'].default_value=(*b,1); br.inputs['Mortar'].default_value=(.30,.30,.28,1); br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=.0035; br.inputs['Brick Width'].default_value=1/sx; br.inputs['Row Height'].default_value=1/sz
    s=n.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); ad=n.new('ShaderNodeMath'); L.new(s.outputs[0],ad.inputs[0]); L.new(s.outputs[1],ad.inputs[1]); c=n.new('ShaderNodeCombineXYZ'); L.new(ad.outputs[0],c.inputs[0]); L.new(s.outputs[2],c.inputs[1]); L.new(c.outputs[0],br.inputs['Vector']); L.new(br.outputs['Color'],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.22; return m
def frame(at,w,h,lines,m=None,paper=(.82,.80,.72)):
    """something framed on the back wall: lines=[(text,size,dz)]"""
    x,y,z=at; f=m or M_('FrameW',(.12,.06,.03),.4); box((x-w/2-.03,y-.03,z-h/2-.03),(x+w/2+.03,y,z+h/2+.03),f); box((x-w/2,y-.034,z-h/2),(x+w/2,y-.030,z+h/2),M_('PaperF%.2f'%paper[0],paper,.7)); k=M_('InkF',(.02,.02,.025),.6)
    for s,sz,dz in lines: text(s,(x,y-.036,z+dz),sz,k,(90,0,0),.0005)
def clinic():
    wl=mat('ClinicW',(.52,.62,.60),.8); shell(wl,tiles('ClinicF',(.62,.62,.58),(.55,.56,.53),3,3) if 0 else mat('ClinicF',(.50,.50,.47),.35),low=mat('Skirt',(.20,.28,.27),.5)); y=2.4
    # eye chart that spells what she has
    x,z=.98,1.62; box((x-.30,y-.03,z-.46),(x+.30,y,z+.46),mat('Chart',(.86,.86,.82),.6)); k=M_('InkF',(.02,.02,.025),.6)
    for s,sz,dz in(('S',.20,.32),('P A',.145,.15),('G H E',.105,.02),('T T I S P',.075,.0-.085),('A G H E T T I',.052,-.17),('S P A G H E T T I',.036,-.24),('S P A G H E T T I S P A G',.024,-.295)): text(s,(x,y-.034,z+dz),sz,k,(90,0,0),.0005)
    frame((-1.00,y,1.80),.46,.34,[('DOCTOR',.075,.06),('OF THE YEAR',.040,.0),('32 YEARS IN A ROW',.026,-.07)])
    base.put('vintage_cabinet_01',(-2.05,2.10,0),0,.85); base.put('medical_box',(-2.05,1.95,.98),12,.9)
    # table with a sheet of paper
    s=steel(); v=mat('Vinyl',(.10,.22,.24),.35); boxes([((-.95,.32,TZ-.10),(.95,.92,TZ-.004),0)],[v],'pad',.02); box((-.45,.31,TZ-.003),(.45,.93,TZ),mat('RollPaper',(.84,.84,.80),.9)); [box((x_,y_,0),(x_+.04,y_+.04,TZ-.10),s) for x_ in(-.90,.86) for y_ in(.36,.84)]; box((-.9,.36,.30),(.9,.88,.33),s)
    G.area((0,.2,2.9),(0,.8,.8),1.6,95,(1,.96,.90)); G.area((2.2,-2.,2.4),(0,.8,1.2),1.6,60,(.85,.93,1.)); G.area((-1.8,2.,2.8),(0,1.,1.),1.,30,(1,.92,.8))
def orlamp(at,col=(1,.97,.90),w=260):
    x,y,z=at; s=mat('LampShell',(.62,.64,.64),.3,.3); e=ME.emit('LampFace',(1.,.95,.85),7.); lathe([(.0,.16),(.12,.15),(.34,.06),(.36,.0),(.34,-.01),(.0,-.005)],s,48).location=at
    for i in range(7): a=2*pi*i/6; r=.21 if i<6 else 0; o=lathe([(.0,-.002),(.078,-.002),(.080,.006)],e,28); o.location=(x+r*math.cos(a),y+r*math.sin(a),z-.012)
    tube([(x,y,z+.15),(x,y,z+.9)],.03,s,12); N.spot((x,y,z-.05),(x,y,.8),w,95,col,.18,.6)
def theatre(lampz=2.18):
    g=tiles('ORtile',(.60,.60,.52),(.55,.56,.49),6.6,6.6); shell(g,mat('ORfloor',(.20,.27,.25),.25),x0=-2.8,x1=2.8,y1=2.6); s=steel(); dr=fabric('Drape',(.05,.24,.21),.9,300,.3); N.night((.05,.07,.07))
    P=[];n=80      # the table under its cloth
    for i in range(9):
        u=max(0,i-2)/6; 
        for j in range(n):
            a=2*pi*j/n; c,s_=math.cos(a),math.sin(a); x=.86*math.copysign(abs(c)**.28,c); y=.31*math.copysign(abs(s_)**.28,s_); k=(.0,.92,1.)[min(i,2)] if i<3 else 1+u*(.05+.035*math.sin(a*17)); P.append((x*k,.62+y*k,TZ-.0 if i<2 else TZ-.012-.55*u))
    mesh('drape',P,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(8) for j in range(n)],dr); orlamp((0,.62,lampz))
    # instrument trolley, monitor
    box((.98,-.02,.92),(1.46,.34,.935),s,'tray',.004); tube([(1.22,.16,.92),(1.22,.16,.05)],.015,s); box((1.0,0,.02),(1.44,.32,.05),s)
    for i,f in enumerate((N.fork,N.fork,)): o=f(); o.matrix_world=Matrix.Translation((1.10+.07*i,.14,.945))@Matrix.Rotation(-pi/2,4,'X')
    monitor((-1.55,1.75,1.12),.42)
    G.area((-2.,-2.,2.6),(0,.8,1.2),1.5,45,(.75,.95,1.)); G.area((2.2,-1.2,2.6),(0,1.,1.3),1.3,40,(.8,1.,.95)); G.area((0,2.4,2.8),(0,1.2,1.5),1.2,30,(.7,1.,.95))
class Pulse:
    """the green line on a heart monitor; stops[] are times of beats"""
    def __init__(s,at,w,flat=False): s.at,s.w,s.flat=at,w,flat; s.k=ME.Skin((1,150),.0035*w/.42,ME.emit('Pulse',(.08,1.,.22),5.),6)
    def tick(s,t):
        x=np.linspace(-.44,.44,150)*s.w; ph=((x/s.w*1.6-t*.9)%1); y=np.where(ph<.05,ph/.05*.9,np.where(ph<.10,.9-(ph-.05)/.05*1.4,np.where(ph<.15,-.5+(ph-.10)/.05*.5,0)))*(0 if s.flat else 1); s.k.put([np.stack([s.at[0]+x,np.full(150,s.at[1]-.012),s.at[2]+y*.16*s.w],1)])
MON=[None]
def monitor(at,w,turn=0,flat=False):
    x,y,z=at; k=mat('MonCase',(.42,.44,.40),.45); box((x-w*.62,y,z-w*.42),(x+w*.62,y+w*.6,z+w*.42),k,'mon',.012); box((x-w*.5,y-.006,z-w*.32),(x+w*.5,y+.001,z+w*.32),mat('MonGlass',(.004,.012,.008),.12,0,0,Coat_Weight=1.)); box((x-w*.5,y+.1,0),(x+w*.5,y+w*.5,z-w*.42),steel()) if z>.6 else None; MON[0]=Pulse((x,y,z),w,flat)
def hall():
    """outside the operating theatre"""
    wl=mat('HallW',(.40,.50,.44),.7); shell(wl,mat('HallF',(.26,.28,.25),.2),low=mat('Skirt',(.10,.16,.14),.5)); y=2.4; box((-2.8,y-.012,0),(5.8,y,1.05),mat('HallLow',(.14,.27,.23),.5)); st=steel(); d=mat('ORDoor',(.52,.55,.52),.35)
    for s_ in(-1,1): x0,x1=sorted((.65+s_*.02,.65+s_*.82)); box((x0,y-.05,0),(x1,y-.013,2.15),d,'dr',.004); c=(x0+x1)/2; o=lathe([(.0,.0),(.155,.0),(.16,-.008),(.175,-.010),(.178,.012)],st,40,cap=False); o.rotation_euler=(pi/2,0,0); o.location=(c,y-.056,1.58); q=lathe([(.0,.001),(.155,.001)],ME.emit('ORlight',(.65,1.,.85),1.6),40,cap=False); q.rotation_euler=(pi/2,0,0); q.location=(c,y-.058,1.58); box((c-.30,y-.056,.95),(c+.30,y-.050,1.10),st)
    box((.18,y-.14,2.30),(1.12,y,2.58),mat('SignBox',(.03,.03,.03),.4),'sb',.008); N.neon('SURGERY',(.65,y-.146,2.395),.135,(1.,.06,.04),7)
    G.area((0,.0,2.9),(0,.6,1.),1.6,75,(.92,1.,.92)); G.area((-2.2,-2.2,2.4),(0,.6,1.3),1.4,55,(1,.90,.75)); G.area((.7,2.,2.5),(.5,.4,1.4),.8,24,(1,.35,.25))
def ward():
    """a very small hospital bed. The patient is a meatball"""
    base.stage((768,432),6); N.night((.05,.07,.075)); box((-2,-2,-.05),(2,2,0),mat('WardT',(.36,.42,.40),.4)); box((-2,.62,0),(2,.7,2),tiles('WardW',(.32,.45,.42),(.36,.49,.45),9,9)); w=mat('WardEnam',(.78,.78,.74),.3); sh=mat('Sheet',(.80,.82,.82),.9,Sheen_Weight=.3); bl=mat('Blanket',(.18,.40,.46),.95,Sheen_Weight=.4); Z=.16
    for x in(-.30,.30):
        h=.30 if x<0 else .23
        for y in(-.13,.13): tube([(x,y,0),(x,y,h)],.0075,w,10)
        for z in(h,h-.09): tube([(x,-.13,z),(x,.13,z)],.0065,w,10)
        for y in(-.065,0,.065): tube([(x,y,h-.09),(x,y,h)],.004,w,8)
    boxes([((-.29,-.125,Z-.05),(.29,.125,Z),0)],[sh],'matt',.014); o=prim('box',V((-.215,0,Z+.018)),(.13,.20,.045),sh,bevel=.020); o.modifiers[0].segments=5
    P=[];n,k=30,20
    for i in range(n+1):
        for j in range(k+1): x=-.12+.415*i/n; y=(-.150+.300*j/k); e=max(0,abs(y)-.118)/.032; P.append((x,y,Z+.016+.050*math.exp(-((x+.05)/.11)**2-(y/.075)**2)-.060*e+.003*math.sin(x*60+y*20)))
    mesh('blanket',P,[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(n) for j in range(k)],bl).modifiers.new('s','SOLIDIFY').thickness=.006
    m=link(bpy.data.objects.new('patient',FD.blob(3,.062,FD.BEEF(),squash=.95,sub=4,amp=.20))); m.location=(-.190,0,Z+.088); g=fabric('Gauze',(.82,.80,.74),.95,300,.6); r=Q.ring(V((-.190,0,Z+.110)),lambda a:.0605,.026,g,tilt=.28); r2=Q.ring(V((-.190,0,Z+.092)),lambda a:.0655,.020,g,tilt=-.42); a=mat('Tape',(.80,.55,.38),.7); [prim('box',V((-.150,-.047,Z+.075)),(.034,.004,.011),a,(0,q,.6),.001) for q in(.7,-.7)]
    tube([(.02,.30,0),(.02,.30,.52),(-.03,.30,.54)],.005,steel(),8); tube([(-.03,.30,.54),(-.03,.30,.51)],.003,steel(),8); prim('box',V((-.03,.30,.455)),(.055,.022,.095),mat('Bag',(.55,.030,.012),.15,Coat_Weight=1.),bevel=.010); text('MARINARA',(-.03,.288,.452),.0095,M_('InkW',(.9,.9,.9),.6),(90,0,0),.0003); tube([tuple(p) for p in G.rail([V((-.03,.30,.41)),V((-.05,.27,.30)),V((-.12,.16,.31)),V((-.165,.045,Z+.10))],30)],.0022,mat('Drip',(.50,.025,.010),.2),6)
    monitor((-.42,.36,.33),.17); box((-.55,.32,0),(-.29,.52,.255),w,'st',.006); N.spot((.5,-.9,1.4),(-.1,0,.2),42,40,(1,.92,.8),.08,.7); G.area((-1.,-.7,.9),(-.1,0,.2),.7,7,(.7,.9,1.)); G.area((.2,.5,1.1),(-.1,0,.2),.5,6,(1,.95,.9))
def couch():
    wl=mat('ShrinkW',(.15,.085,.055),.7); shell(wl,texmat('SFloor','wood_floor',2.0,(.55,.40,.30)),y1=2.5,low=M_('DarkWood',(.085,.040,.020),.35)); N.night((.02,.018,.016)); y=2.5
    base.put('wooden_bookshelf_worn',(-1.95,2.25,0),0,1.05); base.put('wooden_bookshelf_worn',(-.95,2.25,0),0,1.05) if 0 else None
    # an ink blot. It is spaghetti
    x,z=.10,1.98; gd=mat('GoldF',(.55,.36,.10),.35,1.); box((x-.42,y-.03,z-.34),(x+.42,y,z+.34),gd,'f',.010); box((x-.37,y-.034,z-.29),(x+.37,y-.03,z+.29),mat('BlotPaper',(.80,.77,.68),.8)); k=mat('Blot',(.012,.010,.012),.5); r=np.random.default_rng(5); L=[]
    for i in range(26):
        p=np.array([r.uniform(.01,.12),r.uniform(-.12,.12)]); h=r.uniform(0,6.3); q=[]
        for j in range(26): h+=r.normal(0,.42); p=p+.013*np.array([math.cos(h),math.sin(h)]); p[0]=abs(p[0]); p[0]=min(p[0],.30); p[1]=np.clip(p[1],-.23,.23); q.append(p.copy())
        for s_ in(-1,1): L.append(([(x+s_*a,y-.037,z+b) for a,b in q],False))
    link(bpy.data.objects.new('blot',SP.curves(L,.0058,k,'blot',2))) if isinstance(SP.curves([L[0]],.001,k,'x',1),bpy.types.Mesh) else SP.curves(L,.0058,k,'blot',2)
    frame((1.25,y,1.95),.40,.32,[('PSYCHIATRIST',.042,.05),('BEST IN THE WORLD',.028,-.01),('(HE ASKED THEM ALL)',.019,-.07)])
    base.put('vintage_day_bed',(0,.55,0),0,1.); base.put('mid_century_lounge_chair',(.98,1.62,0),-20,1.05)
    rg=mat('Rug',(.24,.035,.030),.95); box((-1.7,-1.2,0),(1.9,1.5,.012),rg); base.put('fern_02',(2.25,1.9,0),0,1.) if 0 else None
    lp=N.pick('desk_lamp_arm_01',lambda n:True,(0,0,.09),(1.75,1.95,.72),200,.9); box((1.5,1.75,0),(2.0,2.15,.72),M_('DarkWood',(.085,.040,.020),.35),'tb',.01); N.point((1.62,1.70,1.15),26,(1,.62,.28),.08)
    G.area((-1.3,-2.,2.6),(0,.7,1.),1.4,62,(1,.80,.55)); G.area((2.3,-1.,2.2),(.6,1.2,1.2),1.,26,(.55,.68,1.)); G.area((.3,2.2,2.8),(.3,.8,1.2),1.,26,(1,.72,.45))
def boardimg():
    p=GEN+'opinion_board.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    W,H=2400,1000; im=Image.new('RGB',(W,H),(24,48,40)); d=ImageDraw.Draw(im); r=random.Random(4); f=lambda s,w='Medium':ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,s); c=(222,228,218); y=(236,214,120); q=(236,150,140)
    for i in range(60): x=r.randint(0,W); z=r.randint(0,H); d.ellipse((x-200,z-60,x+200,z+60),fill=(26+r.randint(0,7),51+r.randint(0,7),43+r.randint(0,7)))
    im=im.filter(ImageFilter.GaussianBlur(40)); d=ImageDraw.Draw(im)
    def wob(P,col,w=6):
        for a,b in zip(P,P[1:]): d.line((a[0]+r.uniform(-1.5,1.5),a[1]+r.uniform(-1.5,1.5),b[0]+r.uniform(-1.5,1.5),b[1]+r.uniform(-1.5,1.5)),fill=col,width=w)
    def T(x,y_,s,z,col=c,a=0): t=Image.new('RGBA',(1500,z*2),(0,0,0,0)); ImageDraw.Draw(t).text((5,z//3),s,font=f(z,'MediumItalic'),fill=(*col,235)); t=t.rotate(a,expand=False,center=(0,z)); im.paste(t,(x,y_-z//3),t)
    T(70,50,'WIFE = SPAGHETTI',88,y); T(70,170,'so:  SPAGHETTI = WIFE',70); T(70,290,'F = m a  (m = meatball)',58); T(70,380,'E = m c\u00b2 + parmesan',58); T(70,480,'\u222b noodle d(noodle) = long',58); T(70,590,'v = \u221a(2 g \u00b7 al dente)',58); T(70,700,'\u0394 sauce / \u0394 t < 0',58); T(70,830,'medicine:  0      SPACE:  1',72,q)
    # rocket, trajectory, moon
    cx,cy=1330,540; wob([(cx-70,cy+190),(cx-70,cy-80),(cx-45,cy-190),(cx,cy-270),(cx+45,cy-190),(cx+70,cy-80),(cx+70,cy+190),(cx-70,cy+190)],c,8); wob([(cx-70,cy+70),(cx-150,cy+220),(cx-70,cy+190)],c,8); wob([(cx+70,cy+70),(cx+150,cy+220),(cx+70,cy+190)],c,8); d.ellipse((cx-42,cy-110,cx+42,cy-26),outline=c,width=8)
    for i in range(9): a=i*.7; wob([(cx+24*math.cos(a+k*.5)*(k%3)/2,cy-62+18*math.sin(a*2+k*.6)) for k in range(7)],y,4)
    d.ellipse((cx-30,cy-106,cx+30,cy-90),outline=q,width=6)
    for i in range(5): x=cx-60+30*i; wob([(x,cy+200),(x+r.randint(-14,14),cy+260),(x+r.randint(-20,20),cy+320+r.randint(0,50))],q,8)
    T(cx+100,cy-110,'\u2190 HER',62,y); T(cx-330,cy+330,'10  9  8  7 ...',48); wob([(cx+20+i*9.5,cy-290-190*math.sin(i/60*pi/2)+ (i*.4)) for i in range(60)],y,5); d.ellipse((1950,60,2250,360),outline=c,width=9)
    for a,b,s in((2030,140,30),(2140,230,44),(2060,280,20),(2170,120,22)): d.ellipse((a-s,b-s,a+s,b+s),outline=c,width=5)
    T(1960,390,'SPACE!!!',96,y,3); wob([(1955,520),(2370,500)],y,8); wob([(1955,536),(2370,518)],y,8); T(1800,640,'then: ?',84); T(1800,770,'(not my department)',54,q)
    n=np.random.default_rng(3); A=np.asarray(im,np.float32); A=A*(.90+.10*n.random((H,W,1))) ; Image.fromarray(A.clip(0,255).astype(np.uint8)).save(p); return p
def picture(name,path,x0,x1,z0,z1,y,rough=.8,emit=0.):
    m=mat(name,(1,1,1),rough); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path,check_existing=True); p=t.nodes['Principled BSDF']; t.links.new(i.outputs[0],p.inputs['Base Color'])
    if emit: t.links.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    me=bpy.data.meshes.new(name); me.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for l,q in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    me.materials.append(m); return link(bpy.data.objects.new(name,me))
def lab():
    wl=mat('LabW',(.42,.40,.34),.8); shell(wl,mat('LabF',(.22,.21,.19),.4),y1=2.5,low=M_('DarkWood',(.085,.040,.020),.35)); N.night((.03,.035,.045)); y=2.5; w=M_('DarkWood',(.085,.040,.020),.35); box((-2.36,y-.05,.80),(2.36,y-.0,2.86),w,'bf',.01); picture('Board',boardimg(),-2.28,2.28,.88,2.78,y-.054); box((-2.36,y-.13,.80),(2.36,y-.04,.835),w)
    ch=mat('Chalk',(.88,.88,.84),.9); [prim('cyl',V((-1.2+.17*i,y-.09,.842)),(.013,.013,.07),ch,(0,pi/2,.3*i),0,10) for i in range(6)]
    base.put('metal_office_desk',(1.75,.45,0),90 if 0 else 180,1.0); base.put('chemistry_set',(1.65,.40,.79),0,1.) ; rk=toyrocket(.40); rk.location=(2.05,.95,.0)
    G.area((-.3,-.6,2.95),(0,1.9,1.4),1.8,90,(1,.94,.82)); G.area((-2.2,-2.,2.4),(0,1.,1.3),1.4,40,(1,.82,.6)); G.area((2.4,-1.4,2.2),(.4,1.2,1.4),1.,30,(.6,.75,1.))
# ------------------------------------------------------------------ the rocket. 5.4 m tall at k=1, foot of the fins at z=0
PORT=V((0,-.62,3.15))
def toyrocket(k=1.,porthole=True):
    w=M_('RockW',(.78,.77,.72),.28,Coat_Weight=.6); r=M_('RockR',(.60,.018,.015),.28,Coat_Weight=.6); s=steel(); L=[]
    pr=[(.34,.55),(.50,.75),(.60,1.4),(.64,2.4),(.62,3.4),(.52,4.2)]; L.append(lathe(pr,w,56,cap=False)); L.append(lathe([(.52,4.2),(.40,4.7),(.22,5.15),(.05,5.42),(.0,5.45)],r,56,cap=False)); L.append(lathe([(.30,.35),(.36,.56),(.20,.60)],s,40,cap=False)); L.append(tube([(0,0,5.4),(0,0,5.8)],.012,s,8)); L.append(lathe([(.603,1.42),(.612,1.44),(.628,1.72),(.621,1.74)],r,56,cap=False))
    for i in range(4):
        a=pi/4+i*pi/2; c,q=math.cos(a),math.sin(a); P=[]
        for sg in(-1,1): P+=[(c*x-q*sg*.025,q*x+c*sg*.025,z) for x,z in((.48,.95),(1.02,.38),(1.10,0),(.98,0),(.40,.62) if 0 else (.55,.55),(.59,1.75))]
        o=mesh('fin',P,[tuple(range(6)),tuple(range(11,5,-1))]+[(j,6+j,6+(j+1)%6,(j+1)%6) for j in range(6)],r,False); L.append(o)
    if porthole: o=lathe([(.185,-.03),(.235,-.03),(.245,.02),(.235,.05),(.195,.055),(.185,.03)],s,48,cap=False); o.rotation_euler=(pi/2,0,0); o.location=PORT; L.append(o); L.append(prim('cyl',PORT+V((0,.012,0)),(.37,.37,.02),mat('PortDark',(.012,.012,.016),.3),(pi/2,0,0),0,40)); [L.append(prim('sph',PORT+V((.215*math.cos(a),-.052,.215*math.sin(a))),(.022,)*3,s,bevel=0,seg=10)) for a in np.linspace(0,2*pi,13)[:-1]]
    t=text('WIFE 1',(0,-.655,2.12),.25,r,(90,0,0),.002); L.append(t); bpy.context.view_layer.update(); e=group(L,'rocket'); e.scale=(k,)*3; return e
def pad(day=False):
    """the launch site at dusk, or the morning after"""
    base.stage((768,432),6); sc=bpy.context.scene; w=sc.world.node_tree; n,L=w.nodes,w.links; c=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=n.new('ShaderNodeValToRGB'); L.new(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements
    if day: e[0].position=.0; e[0].color=(.95,.62,.38,1); e[1].position=.55; e[1].color=(.10,.24,.52,1); k=.75
    else: e[0].position=.0; e[0].color=(.52,.17,.10,1); e[1].position=.42; e[1].color=(.012,.020,.065,1); k=.62; q=e.new(.12); q.color=(.17,.07,.16,1)
    L.new(r.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=k
    g=mat('Desert',(.30,.17,.10),.95); box((-90,-40,-.3),(90,120,-.02),g); box((-7,-9,-.02),(7,6,.0),texmat('Pad','concrete_pavement_02',3.,(.80,.76,.70))) ; h=mat('Hills',(.10,.055,.06) if not day else (.34,.20,.16),1.); P=[];sunup() if day else None; nn=90; rr=random.Random(6)
    for i in range(nn+1): x=-95+190*i/nn; z=4+2.6*math.sin(i*.31)+1.8*math.sin(i*.83+1)+rr.uniform(-.4,.4); P+=[(x,95,-1),(x,95,z)]
    mesh('hills',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nn)],h,False)
def sunup(): l=bpy.data.lights.new('SunD','SUN'); l.energy=3.4; l.color=(1,.80,.58); l.angle=.02; q=link(bpy.data.objects.new('SunD',l)); q.rotation_euler=V((-.62,-.70,.42)).to_track_quat('Z','Y').to_euler()
def gantry():
    s=mat('Gantry',(.42,.10,.05),.5,.3); it=[]; x0,x1,y0,y1=1.5,2.3,.0,.8
    for x in(x0,x1):
        for y in(y0,y1): it.append(((x-.04,y-.04,0),(x+.04,y+.04,6.2)))
    for z in np.arange(.8,6.3,.9): it+=[((x0,y-.025,z-.025),(x1,y+.025,z+.025)) for y in(y0,y1)]+[((x-.025,y0,z-.025),(x+.025,y1,z+.025)) for x in(x0,x1)]
    boxes([(*a,0) for a in it],[s],'gantry'); 
    for i in range(6): z=.8+.9*i; tube([(x0,y0,z),(x1,y0,z+.9)],.018,s,6); tube([(x1,y0,z),(x0,y0,z+.9)],.018,s,6)
    box((.62,.35,3.9),(1.5,.45,4.0),s)
class Plume:
    """fire under the rocket. fn(t) -> (nozzle point, strength 0..1)"""
    def __init__(s,fn):
        s.fn=fn; s.o=[]
        for r,L,c,k in((.26,2.6,(1.,.24,.03),9.),(.16,1.7,(1.,.70,.28),26.)): o=lathe([(r*.8,0),(r*1.05,-.15*L),(r*.8,-.5*L),(r*.35,-.85*L),(.0,-L)],ME.emit('Plume%d'%(k),c,k),28,cap=False); o.name='runner_plume'; o.visible_shadow=False; s.o.append(o)
        l=bpy.data.lights.new('Plume','POINT'); l.color=(1.,.50,.18); l.shadow_soft_size=.4; s.l=link(bpy.data.objects.new('Plume',l))
    def tick(s,t):
        p,k=s.fn(t)
        for i,o in enumerate(s.o): o.hide_render=k<=.01; o.location=p; f=1+.12*math.sin(t*71+i)+.08*math.sin(t*113+2*i); o.scale=(max(.01,k)**.5,max(.01,k)**.5,max(.01,k)*f)
        s.l.location=V((p[0],p[1]-1.7,max(p[2]-.5,1.25))); s.l.data.energy=2600*k*(1+.2*math.sin(t*83))
class Cloud:
    """rolling launch smoke: puffs[i]=(birth, start, velocity, size)"""
    def __init__(s,puffs,col=(.80,.74,.70),drag=1.6):
        s.p=puffs; s.dr=drag; m=mat('LaunchSmoke',col,1.); s.o=[]
        for i,q in enumerate(puffs): o=link(bpy.data.objects.new('runner_smoke',FD.blob(i%9+40,1.,m,squash=.92,sub=4,amp=.42))); s.o.append(o)
    def tick(s,t):
        for i,(o,(b,p,v,k)) in enumerate(zip(s.o,s.p)):
            u=t-b; o.hide_render=u<=0
            if u>0: d=(1-math.exp(-s.dr*u))/s.dr; r=k*(.22+.95*(1-math.exp(-u*1.5))+.12*u); o.location=V(p)+V(v)*d+V((0,0,.10*u)); o.scale=(r,)*3; o.rotation_euler=(i+.3*u,i*2.1,.4*u*(-1)**i)
def space():
    base.stage((768,432),6); w=bpy.context.scene.world.node_tree; n,L=w.nodes,w.links; c=n.new('ShaderNodeTexCoord'); v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=95; L.new(c.outputs['Generated'],v.inputs['Vector']); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.0; r.inputs[2].default_value=.085; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L.new(v.outputs['Distance'],r.inputs[0]); p=n.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.; L.new(r.outputs[0],p.inputs[0]); s=n.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],s.inputs[0]); q=n.new('ShaderNodeMath'); q.operation='POWER'; q.inputs[1].default_value=5.; L.new(s.outputs[0],q.inputs[0]); k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; L.new(p.outputs[0],k.inputs[0]); L.new(q.outputs[0],k.inputs[1]); L.new(k.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=5.
    m=bpy.data.materials.new('Earth'); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; c=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=1.7; a.inputs['Detail'].default_value=9; L.new(c.outputs['Object'],a.inputs[0]); r=n.new('ShaderNodeValToRGB'); L.new(a.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.50; e[0].color=(.008,.045,.20,1); e[1].position=.62; e[1].color=(.22,.16,.07,1); g=e.new(.525); g.color=(.035,.12,.030,1)
    b=n.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value=3.2; b.inputs['Detail'].default_value=10; b.inputs['Distortion'].default_value=.8; L.new(c.outputs['Object'],b.inputs[0]); f=n.new('ShaderNodeMapRange'); f.inputs[1].default_value=.52; f.inputs[2].default_value=.70; L.new(b.outputs[0],f.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f.outputs[0],x.inputs[0]); L.new(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.85,.88,.92,1); L.new(x.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.6
    lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.25; L.new(lw.outputs['Facing'],p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value=(.06,.20,.60,1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=1.); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.scale=(9,)*3; o.location=(2.5,16,-9.2); o.rotation_euler=(.4,.2,1.); l=bpy.data.lights.new('Sun','SUN'); l.energy=4.2; l.color=(1,.95,.86); l.angle=.01; q=link(bpy.data.objects.new('Sun',l)); q.rotation_euler=V((-.7,-.65,.45)).to_track_quat('Z','Y').to_euler(); G.area((1.4,-.6,-.6),(0,0,0),1.2,5,(.35,.55,1.))
class Drift:
    """noodles leaving the bowl, weightless"""
    def __init__(s,n=46,k=44,seed=3):
        g=np.random.default_rng(seed); s.n,s.k=n,k; s.a=g.uniform(0,6.28,n); s.r=g.uniform(.02,.12,n); s.v=g.uniform(.05,.20,n); s.o=g.normal(0,1.,(n,3)); s.ph=g.uniform(0,6.28,(n,3)); s.L=g.uniform(.25,.50,n); s.sk=ME.Skin((n,k),.0046,spag.pasta(),6,.0); s.b=[]
        for i in range(5): s.b.append((link(bpy.data.objects.new('runner_ball',FD.blob(i+2,.026,FD.BEEF(),squash=.95,sub=3,amp=.2))),g.normal(0,1,3)))
    def tick(s,t):
        u=np.linspace(0,1,s.k)[None,:,None]; c=np.stack([s.r*np.cos(s.a),s.r*np.sin(s.a),(.06+s.v*(1.0+t)*.8)],1)+s.o*np.array([.07,.05,.05])*(.7+.25*t); w=u*s.L[:,None,None]; q=np.stack([.085*np.sin(u[...,0]*(5+3*np.sin(s.ph[:,:1]))+s.ph[:,:1]+t*.7),.075*np.cos(u[...,0]*6+s.ph[:,1:2]+t*.5),w[...,0]-.15*s.L[:,None]+.03*np.sin(u[...,0]*11+s.ph[:,2:]+t*.8)],-1); s.sk.put(c[:,None]+q)
        for i,(o,d) in enumerate(s.b): o.location=V((.07*d[0]+.02*t*d[0],.05*d[1],.30+.07*d[2]+.05*t+.05*i)); o.rotation_euler=(t*.6+i,t*.4,i)
class Slurp:
    """one noodle, from the bowl into his mouth"""
    def __init__(s,a,bw,t0,t1): s.a,s.bw,s.t0,s.t1=a,bw,t0,t1; s.k=ME.Skin((1,46),.0050,spag.pasta(),8,.1)
    def tick(s,t):
        if not s.t0-.4<=t<s.t1: s.k.put(None); return
        m=s.a.mouth(t); f=s.bw(t).translation+V((0,0,.17)); u=max(0,min(1,(t-s.t0)/(s.t1-s.t0))); g=max(0,min(1,(t-s.t0+.4)/.35)); P=[]
        for i in range(46): w=i/45; q=f.lerp(m,w*g); P.append(tuple(q+V((.018*math.sin(w*11+t*26*u),.012*math.cos(w*9+t*21*u),-.05*math.sin(pi*w)*(1-u)))))
        if u>.72: e=(u-.72)/.28; P=[tuple(V(p).lerp(m,e)) for p in P]
        s.k.put([P])
def chute():
    """a small red and white parachute; hangs its load at the origin"""
    a=mat('ChuteR',(.62,.02,.02),.8,Sheen_Weight=.3); b=mat('ChuteW',(.82,.80,.76),.8,Sheen_Weight=.3); n,k=72,12; P=[]; R=.62; z0=1.12
    for i in range(k+1):
        u=i/k*pi/2*.96
        for j in range(n): t=2*pi*j/n; g=1-.055*(1-abs(math.sin(t*6)))*math.sin(u); P.append((R*math.sin(u)*g*math.cos(t),R*math.sin(u)*g*math.sin(t),z0+.42*math.cos(u)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; o=mesh('chute',P,F,a); o.data.materials.append(b); o.data.polygons.foreach_set('material_index',[(i%n)//6%2 for i in range(len(F))]); o.modifiers.new('s','SOLIDIFY').thickness=.004; w=mat('Cord',(.8,.78,.7),.8); L=[o]
    for j in range(12): t=2*pi*j/12; L.append(tube([(R*.99*math.cos(t),R*.99*math.sin(t),z0+.03),(.165*math.cos(t),.165*math.sin(t),.118)],.0022,w,5))
    return L
# ------------------------------------------------------------------ the hot dog cart, on the pavement
CT=V((11.05,1.42,N.WALK)); CH=.98     # middle of the cart, height of its counter
def cart():
    s=mat('CartSteel',(.55,.56,.57),.24,1.); r=mat('CartRed',(.58,.022,.018),.35,Coat_Weight=.5); k=mat('Tyre',(.015,.015,.016),.8); y_=mat('SignY',(.92,.66,.10),.5); x,y,z=CT; W,D=.72,.36
    boxes([((x-W,y-D,z+.30),(x+W,y+D,z+CH-.02),1),((x-W-.03,y-D-.04,z+CH-.02),(x+W+.03,y+D+.03,z+CH),0),((x-W-.004,y-D-.006,z+.30),(x+W+.004,y-D,z+.36),0),((x-W-.004,y-D-.006,z+CH-.10),(x+W+.004,y-D,z+CH-.02),0)],[s,r],'cart',.006)
    text('HOT DOGS',(x,y-D-.012,z+.56),.235,y_,(90,0,0),.004)
    for sx in(-.48,.48): w=lathe([(.0,-.02),(.10,-.02),(.20,-.024),(.225,-.012),(.225,.012),(.20,.024),(.10,.02),(.0,.02)],k,36); w.rotation_euler=(pi/2,0,0); w.location=(x+sx,y-D-.05,z+.225); h=lathe([(.0,-.03),(.13,-.028),(.15,-.024)],s,24,cap=False); h.rotation_euler=(pi/2,0,0); h.location=(x+sx,y-D-.052,z+.225)
    # hot water with sausages, lid half open, buns, bottles, napkins
    boxes([((x+.10,y-.22,z+CH),(x+.62,y+.20,z+CH+.05),0),((x+.13,y-.19,z+CH+.045),(x+.59,y+.17,z+CH+.052),1)],[s,mat('Water2',(.10,.05,.03),.08)],'well',.004); sa=M_('Sausage',(.42,.085,.028),.28,Coat_Weight=.5)
    for i in range(7): o=tube([(x+.17+.058*i,y-.13,z+CH+.055),(x+.17+.058*i,y-.12,z+CH+.062),(x+.175+.058*i,y+.0,z+CH+.064),(x+.17+.058*i,y+.09,z+CH+.062),(x+.17+.058*i,y+.10,z+CH+.055)],[.004,.013,.0135,.013,.004],sa,12)
    for i,f in enumerate((mustard,ketchup)): f().location=(x-.04+.08*i-.02,y-.20,z+CH)
    boxes([((x-.68,y+.10,z+CH),(x-.50,y+.24,z+CH+.12),0)],[s],'nap',.006); box((x-.65,y+.12,z+CH+.10),(x-.53,y+.22,z+CH+.135),mat('Napkin',(.85,.85,.82),.9))
    # umbrella
    ur=mat('UmbR',(.60,.025,.02),.8); uy=mat('UmbY',(.88,.62,.12),.8); c=V((x+.02,y+.27,z+2.52)); tube([(c.x,c.y,z+CH),(c.x,c.y,z+2.55)],.017,s,12); n,m_=64,8; P=[tuple(c)]; F=[]
    for i in range(1,m_+1):
        u=i/m_
        for j in range(n): a=2*pi*j/n; g=1-.05*(1-abs(math.cos(a*4)))*u; P.append((c.x+1.05*u*g*math.cos(a),c.y+1.05*u*g*math.sin(a),c.z-.34*u**1.7-.012*(i==m_)))
    F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,m_) for j in range(n)]; o=mesh('umb',P,F,ur); o.data.materials.append(uy); o.data.polygons.foreach_set('material_index',[(i if i<n else (i-n)%n)//8%2 for i in range(len(F))]); o.modifiers.new('s','SOLIDIFY').thickness=.004
    b=ME.emit('Bulb',(1.,.66,.28),16.); e=1.0; Q_=[V((c.x+e*math.cos(a),c.y+e*math.sin(a),c.z-.37)) for a in np.linspace(-pi*1.0,0,11)]
    for p,q in zip(Q_,Q_[1:]): tube([tuple(p),tuple(p.lerp(q,.5)-V((0,0,.03))),tuple(q)],.004,k,6)
    for p in Q_: prim('sph',p-V((0,0,.035)),(.042,.042,.052),b,bevel=0,seg=14)
    N.spot((c.x,c.y-.12,c.z-.30),(c.x,c.y-.25,z),190,120,(1,.70,.38),.16,.8); G.area((c.x-.2,c.y-1.0,z+2.15),(c.x,c.y-.1,z+1.45),.7,34,(1,.74,.44))
