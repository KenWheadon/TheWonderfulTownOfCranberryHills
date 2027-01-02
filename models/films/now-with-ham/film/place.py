"""place.py : Chez Bernard in colour, its new board, the follow spot, and the people of NOW WITH HAM.
The room is the one of Duck Machine (resto.py); Bernard and the ham are from Floppy Business, the bonus comic of Volume 3. Everybody faces -Y. The singers stand round (0,0); the serving table is on the right, the only guest sits at the back on the left."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import resto as RS, base, setpieces as SP, props as K, noise as NO, shrimp as S, man as MN, actor as X, food as FD
from base import mat, box, lathe, mesh, tube, empty, link
from acting import frame_hands, H
V=Vector; pi=math.pi; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); FILL=15; AO=.50; EXPOSURE=.55
TH=.76; T1=(1.42,.10); T2=(-1.55,1.45); SEAT=(-1.55,2.14)     # serving table, the guest's table, the guest
# ------------------------------------------------------------------ people
def bernard():
    """the owner: a big man in kitchen whites, braces, and a very tall hat"""
    h=NO.man('african',.6,'max','skin_middleage_african_male.jpg',None,'outfit_male_worksuit01',(.88,.87,.83),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-round':.6},shoes=(.02,.02,.022)); sk=h.sk; r=sk['w']+.012; z=sk['top']-.05; w=mat('HatWhite',(.90,.89,.86),.75)
    P=[];n=72        # pleats
    for q,(rr,zz,d) in enumerate([(r,0,0),(r+.004,.075,0),(r+.002,.082,0),(r-.002,.080,0),(r+.028,.14,.5),(r+.046,.27,1.),(r+.060,.34,1.),(r+.040,.40,.8),(r*.45,.425,.3),(.001,.42,0)]):
        for j in range(n): a=2*pi*j/n; k=rr*(1+.045*d*math.sin(a*18)); P.append((k*math.cos(a),k*math.sin(a),zz+.006*d*math.sin(a*5+1)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(9) for j in range(n)]; o=mesh('hat',P,F,w); o.location=(0,sk['y'],z); bpy.context.view_layer.update(); h.rigid('Head',[o],'hat'); return h
LOST=dict(g=(),k=('armL',),j=('armL','legL'))
def gold(l): return lambda:MN.man(lost=LOST[l])
MAKE=dict(b=bernard,s=S.shrimp,g=gold('g'),k=gold('k'),j=gold('j'),l=lambda:MN.man(lost=('armL',),lose='legL')); KIND={}
# ------------------------------------------------------------------ loose parts of Gold Suit Man
DOWN=H(.24,.03,-.52,(0,.05,-1),(-1,.1,0),12); JAZZ=H(.24,.03,-.52,(0,.05,-1),(-1,.1,0),-4)
def part(k,pose=DOWN,name='part'):
    """an arm or a leg (armL, legL...) by itself: the ham end at the origin, hand or foot towards +X, toes up (+Z). Made with a man of its own, far away"""
    h=MN.man(lose=k); a=X.Actor(h,'77_02',at=(60,0),yaw=0,t0=2.,time=0.,plant=True,hands=lambda t,a:frame_hands(a,t,dict(Left=pose,Right=pose))); a.bake([1]); MN.gone(h,True); bpy.context.scene.frame_set(1); bpy.context.view_layer.update(); q=MN.freeze(h,k,name=name)
    P=np.array([tuple(v.co) for v in q.data.vertices]); leg=k[:3]=='leg'; lo=P[:,2].min(); top=P[P[:,2]>P[:,2].max()-.03].mean(0); bot=P[(P[:,2]>lo+.11)&(P[:,2]<lo+.17)].mean(0) if leg else P[P[:,2]<lo+.06].mean(0); d=V(bot-top).normalized()
    if leg: f=V(P[P[:,2]<lo+.05].mean(0)-bot); f=(f-d*f.dot(d)).normalized(); Q=Matrix((d,f.cross(d),f))
    else: y=V((0,1,0)); y=(y-d*y.dot(d)).normalized(); Q=Matrix((d,y,d.cross(y)))
    q.data.transform(Q.to_4x4()@Tr(-V(top))); q.data.update(); q.location=(0,0,0)
    for o in [h.rig]+list({*h.parts.values(),*h.whole}): bpy.data.objects.remove(o)
    return q
UPRIGHT=R_(-pi/2,'Y')        # a part that stands on its ham end
def put(R,o,M,on=lambda t:True,s=1.):
    for f in R.fr: t=R.T(f); R.key(o,M(t),f,s); R.hide(o,on(t),f)
    return o
# ------------------------------------------------------------------ noodles
def noodle_mat():
    import spag; return spag.pasta()
class Noodle:
    """one noodle, held at the end: fn(t) -> points"""
    def __init__(s,R,fn,rad=.0085,on=lambda t:True):
        s.fn,s.rad,s.on=fn,rad,on; P,F=S.tubes([S.spline(fn(0),60)],[[rad]*60],10); s.o=mesh('noodle',P,F.tolist(),noodle_mat()); R.TICK.append(s.tick)
    def tick(s,t): P,_=S.tubes([S.spline(s.fn(t),60)],[[s.rad]*60],10); s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=not s.on(t)
def drape(R,w,t0=-9,n=230,seed=3,L=(.22,.58),sw=.05,spread=1.,rad=.0062):
    """noodles hanging over both forearms of w, and a few from hand to hand"""
    a=R.A[w]; r=np.random.default_rng(seed); u=r.random(n); sd=r.random(n)<.5; la=r.uniform(*L,n); lb=r.uniform(*L,n); ph=r.uniform(0,6.28,n); ox=r.normal(0,.03,n); mid=np.arange(n)>n*.72; off=r.uniform(-.03,.03,(n,2)); k=26
    def pts(t):
        D={}
        for S_ in('Left','Right'): G,P=a.solve(t); W=a.world(t); D[S_]=(np.array(W@P[S_+'ForeArm']),np.array(W@P[S_+'Hand']),np.array(W@(P[S_+'Hand']+G[S_+'Hand']@(a.head[S_+'HandMiddle1']-a.head[S_+'Hand']))))
        out=np.empty((n,k,3)); g=min(1,max(0,(t-t0)/.35)) if t0>-5 else 1.; s_=np.linspace(-1,1,k)
        for i in range(n):
            if mid[i]:       # from hand to hand, sagging
                A,B=D['Left'][1]*(1-u[i]*.6)+D['Left'][2]*u[i]*.6,D['Right'][1]*(1-u[i]*.6)+D['Right'][2]*u[i]*.6; v=(s_+1)/2; p=A[None]*(1-v[:,None])+B[None]*v[:,None]; p[:,2]+=.05-4*(.08+.34*la[i])*g*v*(1-v)+.02*np.sin(v*9+ph[i]); p[:,1]+=off[i,0]*2+.02*np.sin(v*7+ph[i]); p[:,0]+=off[i,1]; out[i]=p; continue
            E,Hn,F=D['Left' if sd[i] else 'Right']; q=E+(Hn-E)*(.25+.75*u[i]/.75) if u[i]<.75 else Hn+(F-Hn)*(u[i]-.75)/.25; ax=(Hn-E)/(np.linalg.norm(Hn-E)+1e-9); side=np.cross(ax,[0,0,1.]); side/=np.linalg.norm(side)+1e-9
            ss=s_*np.where(s_<0,la[i],lb[i]); rr=.046+abs(off[i,0])*.6; over=np.clip(ss/rr,-1.45,1.45); y=rr*np.sin(np.clip(over,-pi/2,pi/2)); z=rr*np.cos(np.clip(over,-pi/2,pi/2)); dn=np.maximum(0,np.abs(ss)-1.45*rr); z=z-dn*(.35+.65*g); p=q[None]+side[None]*(y+.10*(1-g)*dn*np.sign(ss))[:,None]; p[:,2]+=z; p+=ax[None]*(ox[i]+.018*np.sin(dn*14+ph[i])+sw*.3*np.sin(t*5+ph[i])*dn)[:,None]; p+=side[None]*(.012*np.sin(dn*17+ph[i]*2))[:,None]; out[i]=p
        return out
    P,F=S.tubes(pts(max(0,t0)),np.full((n,k),rad),6); o=mesh('drape',P,F.tolist(),noodle_mat()); at_=o.data.attributes.new('sauce','FLOAT','POINT'); at_.data.foreach_set('value',np.repeat(r.uniform(-.4,.10,n),k*6).astype(np.float32))
    def tick(t): o.hide_render=t<t0; P,_=S.tubes(pts(t),np.full((n,k),rad),6); o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); o.data.update()
    R.TICK.append(tick); return o
# ------------------------------------------------------------------ the room
def board(at=(.62,1.98),k=1.18):
    """SPAGHETTI is crossed out. HAM $12"""
    x,z=at; y=RS.Y1; c=mat('Chalk',(.85,.85,.80),.9); o=mat('ChalkO',(1.,.42,.36),.9); r=mat('ChalkR',(.90,.05,.03),.9); wd=mat('BoardF',(.16,.08,.04),.5); w,h=1.52*k,1.06*k
    box((x-w/2-.05,y-.05,z-h/2-.05),(x+w/2+.05,y-.005,z+h/2+.05),wd,'bf',.01); box((x-w/2,y-.06,z-h/2),(x+w/2,y-.04,z+h/2),RS.noisy('Slate',(.018,.022,.020),(.035,.042,.038),3,.85),'slate'); yy=y-.0635
    SP.text('SPAGHETTI',(x,yy,z+.33*k),.205*k,c,(90,0,0),0); q=box((-.66*k,-.002,-.016*k),(.66*k,0,.016*k),r,'strike'); q.location=(x,yy-.002,z+.335*k); q.rotation_euler=(0,-.05,0)
    SP.text('HAM',(x-.02,yy,z-.05*k),.44*k,o,(90,0,0),0); SP.text('$12. EVERY DAY.',(x,yy,z-.40*k),.135*k,c,(90,0,0),0,'Bold')
def rule(at=(2.62,1.92)):
    x,z=at; y=RS.Y1; w=mat('RuleW',(.86,.83,.74),.6); k=mat('RuleK',(.03,.03,.03),.5); box((x-.31,y-.03,z-.37),(x+.31,y-.005,z+.37),mat('Brass',(.72,.48,.18),.25,1.),'rf',.008); box((x-.28,y-.04,z-.34),(x+.28,y-.028,z+.34),w,'rb'); [SP.text(s,(x,y-.0425,z+dz),.145,k,(90,0,0),0) for s,dz in(('NO',.20),('OUTSIDE',0),('FOOD',-.20))]
def follow(R,to,watts=900,size=17,at=(.6,-4.3,2.85),blend=.18):
    """the follow spot. to: a place, or a function of the time; watts too"""
    from acting import ev
    l=bpy.data.lights.new('follow','SPOT'); l.spot_blend=blend; l.shadow_soft_size=.03; l.color=(1.,.95,.84); o=link(bpy.data.objects.new('follow',l)); o.visible_camera=False; o.rotation_mode='QUATERNION'; o.location=at
    for f in R.fr:
        t=R.T(f); o.rotation_quaternion=(V(ev(to,t))-V(at)).to_track_quat('-Z','Y'); o.keyframe_insert('rotation_quaternion',frame=f); l.energy=ev(watts,t); l.keyframe_insert('energy',frame=f); l.spot_size=math.radians(ev(size,t)); l.keyframe_insert('spot_size',frame=f)
    return o
def plate(at,r=.17,name='plate'): o=lathe([(0,.006),(.60*r,.006),(.96*r,.022),(r,.024),(.96*r,.016),(.55*r,0),(0,0)],mat('Plate',(.90,.89,.86),.15,Coat_Weight=.6),44,name,None,False); o.location=at; return o
def fork(name='fork'):
    """along +Z, tines up, 19 cm"""
    m=mat('Fork',(.80,.80,.82),.16,1.); L=[tube([(0,0,-.09),(0,0,0),(0,.004,.05),(0,0,.062)],[.0045,.0028,.0030,.010],m,8,'fh')]+[tube([(x*.35,0,.060),(x,-.003,.075),(x,-.002,.105)],[.0022,.0019,.0009],m,6,'ft') for x in(-.0085,-.0028,.0028,.0085)]
    bpy.context.view_layer.update(); return base.joined(L,name)
def book(at,yaw=.16,back=-.06,s=1.):
    """Volume 3, with the cover that was approved on January 1, 2027"""
    import os; m=mat('Cover',(1,1,1),.45,Coat_Weight=.2,Coat_Roughness=.3); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.dirname(os.path.abspath(__file__))+'/cover-3.png'); gm=t.nodes.new('ShaderNodeGamma'); gm.inputs[1].default_value=1.7; t.links.new(i.outputs[0],gm.inputs[0]); t.links.new(gm.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); w,h,d=.56,.80,.047; L=[box((-w/2,.001,0),(w/2,d,h),mat('Pages',(.90,.88,.82),.8),'book',.002)]
    c=mesh('cover',[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],m,False); u=c.data.uv_layers.new(); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; L+=[c,box((-w/2,d,0),(w/2,d+.002,h),mat('CoverBack',(.86,.86,.84),.45),'bb')]; M=Tr(at)@R_(yaw,'Z')@R_(back,'X')@Matrix.Scale(s,4)
    for o in L: o.matrix_world=M
def bib(R,w='s'):
    """a white napkin tucked into his collar"""
    a=R.A[w]; h=a.p; m=mat('Napkin',(.92,.91,.88),.8); b=h.rig.data.bones; nk=b['Neck'].head_local; n=14; P=[];F=[]
    for i in range(n+1):
        for j in range(n+1): u,v=i/n-.5,j/n; w_=(.07+.17*min(1,v*1.6)); z=nk.z-.005-.34*v; P.append((u*2*w_*(1-.25*max(0,v-.75)*4*abs(u)*2),nk.y-.118-.035*math.sin(min(1,v*1.3)*pi/2)+.05*(2*abs(u))**2+.006*math.sin(u*22)*v,z))
    F=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)]; o=mesh('bib',P,F,m); h.rigid('Spine2',[o],'bib')
def build(R,dim=.62,t1=True,tables=True,light=None):
    for n,c in(('Brass',None),): pass
    TB=RS.TABLES[:]; RS.TABLES[:]=[(-3.5,-2.6),(3.9,-1.9),(3.55,1.9),(-3.75,1.9)] if tables else []
    b0,f0,p0=RS.board,RS.frame,RS.pendant; RS.board=lambda end:board(); RS.pendant=lambda x,y,z=2.15,w=26:p0(x,y,z,w*dim)
    RS.frame=lambda x,z,w,h,col:None if abs(x-2.35)<.1 or abs(x+1.15)<.1 else f0(x,z,w,h,col)
    try: RS.build(False,False)
    finally: RS.TABLES[:]=TB; RS.board,RS.frame,RS.pendant=b0,f0,p0
    rule(); RS.frame(-1.55,1.98,1.0,.72,((.05,.12,.20),(.55,.42,.25)))
    if t1: RS.table(T1,R=.40); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(('wine','candle')) and abs(o.location.x-T1[0])<.5 and abs(o.location.y-T1[1])<.5]; clear(T1)
    RS.table(T2,R=.44); clear(T2); import kitset as KS; KS.place(RS.LIB,dict(asset='chair.dining',at=(SEAT[0],SEAT[1]+.04,0),turn=180)); p0(T2[0],T2[1]+.15,2.35,.6 if light is None else light)
    n0=set(bpy.data.objects); RS.light()
    for o in set(bpy.data.objects)-n0:
        if o.type=='LIGHT': o.data.energy*=dim
def clear(T):
    """no candle on this table"""
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type in('MESH','LIGHT') and not o.name.startswith('cloth'):
            bb=[o.matrix_world@V(c) for c in o.bound_box] if o.type=='MESH' else [o.location]; c=sum(bb,V())/len(bb)
            if math.hypot(c.x-T[0],c.y-T[1])<.40 and c.z>TH+.005: bpy.data.objects.remove(o)
