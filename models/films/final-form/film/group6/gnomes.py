"""the gnomes of the pizza short, plus a baked crowd"""
from cast import *
GT=[((.55,.30,.10),(.40,.045,.03)),((.25,.32,.14),(.42,.16,.04)),((.45,.16,.12),(.13,.20,.08)),((.30,.27,.38),(.38,.05,.04)),((.50,.42,.25),(.30,.10,.05)),((.22,.28,.30),(.45,.20,.05)),((.45,.22,.10),(.36,.045,.035))]
_b=[]
def BELT():
    if not _b:_b.append(mat('belt',color=(.035,.02,.012),rough=.45))
    return _b[0]
class Gnome(Human):
    def __init__(s,i):
        r=random.Random(i*7+2);a,b=GT[i%len(GT)];s.k=r.uniform(.33,.39);s.hs=1.55;s.ph=r.random()
        g=lambda c:tuple(x*2.6 for x in c)
        bt=[(1,1,1),(.8,.62,.45),(1,.95,.88),(.55,.5,.48)][i%4]
        super().__init__(f'gn{i}',dict(gender=1,age=r.uniform(.78,.95),muscle=.6,weight=r.uniform(.75,1),race=dict(caucasian=1,african=0,asian=0)),
          face=dict(noseSize=1,noseWidth=.9,earSize=.8,cheekbones=.6),
          items={'elvs_crude_t-shirt_male':dict(tint=a,rough=.9),'rehmanpolanski_viking_pants':dict(tint=(.7,.6,.5),rough=.9),'rehmanpolanski_viking_boots':dict(rough=.7),'low-poly':dict(rough=.1),'eyebrow001':dict(tint=(2.5,2.4,2.2)),
           'rehmanpolanski_beard_viking':dict(tint=tuple(5.0*x for x in bt)),'rehmanpolanski_moustache_viking':dict(tint=tuple(5.0*x for x in bt)),'teeth_front':{}},
          skin='skin_old_caucasian_male.jpg',eyes='blue')
        # tall felt hat, slightly bent
        z0=s.head['head'].z;v=s.V[np.unique(B['source'])];top=v[(abs(v[:,0])<.04)&(v[:,2]>z0)][:,2].max();n=28;m_=12;vs=[];fs=[]
        hw=v[(v[:,2]>top-.10)&(v[:,2]<top-.05)];rx=(hw[:,0].max()-hw[:,0].min())/2+.008;ry=(hw[:,1].max()-hw[:,1].min())/2+.008;cy=(hw[:,1].max()+hw[:,1].min())/2;bend=r.uniform(-.09,.09)
        for j in range(m_+1):
            t=j/m_;q=(1-t)**.85*(1.05 if j else 1.16)+.03;z=top-.085+t*.40
            for c in range(n):an=2*math.pi*c/n;vs.append((rx*q*math.cos(an)*(1+.02*math.sin(5*an+j))+bend*t*t,cy+ry*q*math.sin(an)+.10*t*t,z))
        for j in range(m_):
            for c in range(n):d=(c+1)%n;fs.append((j*n+c,j*n+d,(j+1)*n+d,(j+1)*n+c))
        fs.append(tuple(range(m_*n,m_*n+n)));s.hat=new('hat',vs,fs,mat(f'felt{i}',color=b,rough=.95,sheen=.4,bump=.5,bumpscale=70),True)
        sk=v[(abs(v[:,2]-.12)<.03)&(abs(v[:,0])<.3)];ax=sk[:,0].max()+.02;y0,y1=sk[:,1].min()-.02,sk[:,1].max()+.02;vs=[];fs=[]
        prof=[(.27,.93),(.20,1.0),(.10,1.06),(0,1.14),(-.12,1.27),(-.12,1.23)]
        def ringmesh(prof,f=0):
            vs=[];fs=[]
            for z,q in prof:
                for c in range(n):an=2*math.pi*c/n;w=1+f*math.sin(an*7)*max(0,(.1-z)*4);vs.append((ax*q*w*math.cos(an),(y0+y1)/2+(y1-y0)/2*q*w*math.sin(an),z))
            for j in range(len(prof)-1):
                for c in range(n):d=(c+1)%n;fs.append((j*n+c,(j+1)*n+c,(j+1)*n+d,j*n+d))
            return vs,fs
        s.skirt=new('skirt',*ringmesh(prof,.05),s.objs['elvs_crude_t-shirt_male'].data.materials[0],True);s.belt=new('belt',*ringmesh([(.20,1.0),(.20,1.05),(.12,1.09),(.12,1.0)]),BELT(),True)
        s.all=[s.skirt,s.belt]+list(s.objs.values())+[s.hat]
    def put(s,x,y,z,yaw,show=True,jaw=0):
        """feet at x,y,z; yaw 0 faces -Y"""
        s.apply(dict(jawOpen=jaw,cheekSquintLeft=.4,cheekSquintRight=.4,browInnerUp=.3),{'head':s.hs})
        s.arm.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(s.k,4)@Matrix.Translation((0,0,.835))
        m=Matrix.Translation(s.pos('head'))@s.glob('head').to_4x4()@Matrix.Scale(s.hs,4)@Matrix.Translation(-s.head['head']);s.hat.matrix_world=s.arm.matrix_world@m
        for o in(s.skirt,s.belt):s.rigid_(o)
        for o in s.all:o.hide_render=not show
    def rigid_(s,o):
        o.matrix_world=s.arm.matrix_world@Matrix.Translation(s.pos('spine_01'))@s.glob('spine_01').to_4x4()@Matrix.Translation(-s.head['spine_01'])
    def run(s,ph):
        s.reset();a=math.sin(ph);b=math.cos(ph)
        for sd,q in(('l',1),('r',-1)):
            s.rot('thigh_'+sd,x=-12-42*a*q);s.rot('calf_'+sd,x=22+38*max(0,b*q)*1.4)
            u=-(35*a*q);s.aim('upperarm_'+sd,(.35*q,math.sin(math.radians(u))*-1,-.8));s.aim('lowerarm_'+sd,(.05*q,-.9,-.05+.4*math.sin(math.radians(-u))))
            s.curl(sd,45)
        s.rot('spine_01',x=14,z=6*a);s.rot('head',x=-8)
        return abs(b)*.035
    def eat(s,t,seed=0):
        s.reset();a=.5+.5*math.sin(t*9+seed);h=s.pos('head')
        s.rot('spine_02',x=6+5*a);s.rot('neck_01',x=8*a);h=s.pos('head')+s.glob('head')@Vector((0,-.21,.055*s.hs))
        for sd,q in(('l',1),('r',-1)):s.reach(sd,h+Vector((.07*q,-.06-.05*(1-a),-.05-.05*(1-a))),pole=(q,.3,-.8),hand=(-.6*q,-.3,.6));s.curl(sd,35)
        return h,a

class Crowd:
    """gnomes baked into plain meshes (run and eat cycles), drawn as shared-mesh instances: cheap herds"""
    def __init__(s,n=4,runs=10,eats=8,pool=44):
        s.G=[Gnome(i) for i in range(n)];s.runs,s.eats=runs,eats;s.R=[[None]*runs for _ in range(n)];s.E=[[None]*eats for _ in range(n)];s.S=[None]*n
        for i,g in enumerate(s.G):
            for q in range(runs):b=g.run(2*math.pi*q/runs);g.put(0,0,b,0,jaw=.5);s.R[i][q]=s.bake(g,f'gr{i}_{q}')
            for q in range(eats):
                g.reset();h,a=g.eat(2*math.pi*q/eats/9,0);g.put(0,0,0,0,jaw=.2+.55*a);s.E[i][q]=s.bake(g,f'ge{i}_{q}')
                if i==0:s.hm=getattr(s,'hm',[])+[(g.arm.matrix_world@(h+Vector((0,-.10-.10*(1-a),-.07-.05*(1-a)))))]
            g.reset()
            for k,z in(('l',1),('r',-1)):g.reach(k,(.40*z,-.10,-.02),pole=(z,.8,0),hand=(.05*z,-.3,-1));g.curl(k,30)
            g.put(0,0,0,0,jaw=.05);s.S[i]=s.bake(g,f'gs{i}');g.put(0,0,-20,0,show=False)
        s.pool=[bpy.data.objects.new('gnome',s.S[0]) for _ in range(pool)];[sc().objects.link(o) for o in s.pool];s.reset()
    def bake(s,g,nm):
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V=[];F=[];M=[];mats=[];UV=[];b=0
        for o in g.all:
            e=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(e,depsgraph=dg);n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);W=np.array(o.matrix_world);co=co.reshape(-1,3)@W[:3,:3].T+W[:3,3]
            me.calc_loop_triangles();nt=len(me.loop_triangles);t=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('vertices',t);l=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('loops',l);u=np.zeros(len(me.loops)*2,np.float32)
            if me.uv_layers:me.uv_layers[0].data.foreach_get('uv',u)
            m=o.data.materials[0]
            if m not in mats:mats.append(m)
            V.append(co);F.append(t.reshape(-1,3)+b);UV.append(u.reshape(-1,2)[l]);M.append(np.full(nt,mats.index(m)));b+=n;bpy.data.meshes.remove(me)
        F=np.concatenate(F);me=bpy.data.meshes.new(nm);me.from_pydata(np.concatenate(V).tolist(),[],F.tolist());me.shade_smooth();me.uv_layers.new().data.foreach_set('uv',np.concatenate(UV).astype(np.float32).ravel())
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',np.concatenate(M).astype(np.int32));me.update();return me
    def reset(s):
        s.i=0
        for o in s.pool:o.hide_render=True
    def _n(s,me,x,y,z,yaw,sc_=1,M=None):
        o=s.pool[s.i];s.i+=1;o.data=me;o.hide_render=False;o.matrix_world=M if M is not None else Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(sc_,4);return o
    def runner(s,k,x,y,z,yaw,ph,sc_=1):"""yaw radians, 0 faces -Y; ph radians of the stride""";q=int(ph/(2*math.pi)*s.runs)%s.runs;return s._n(s.R[k%len(s.R)][q],x,y,z,yaw,sc_)
    def eater(s,k,x,y,z,yaw,t,sc_=1):q=int((t*9+k*1.7)/(2*math.pi)*s.eats)%s.eats;o=s._n(s.E[k%len(s.E)][q],x,y,z,yaw,sc_);return o,o.matrix_world@s.hm[q]
    def stander(s,k,x,y,z,yaw,sc_=1):return s._n(s.S[k%len(s.S)],x,y,z,yaw,sc_)
