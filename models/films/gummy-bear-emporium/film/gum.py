"""THE GUMMY BEAR EMPORIUM, a commercial for Volume 3. The shop, its jars, the hole in the wall to Tracksuit Suits, and the two arms that come through it.
It plugs itself into v3.py: a set called 'gum', a seller called y (the man in the loud shirt from Noise Complaint), and new things and world keys.
  world: gone=[jar numbers] or fraction 0..1   jars that are already stolen when the shot starts
         arms=[dict(kind='claw'|'eel', jobs=[dict(t=.4, what=jar number | 'name of a thing' | (x,y,z), pull=.3, out=.2)])]   an arm shoots out of the hole at t, and comes back with it
         flap=f(t)   the poster that hides the hole, 0 shut .. 1 wide open
         crab=dict(...)   the Tracksuit Crab himself, behind the hole;  eel=dict(...) Dry Eye Eel beside him
         burst=(x,y,z,n,t0)  gummy bears that fly;  counter=0 takes the counter away"""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, opinion as O, noise as NO, noir as N, crowd as CR, v3 as V3, crab as CB
from base import box, boxes, lathe, mesh, tube, empty
from people import mat, prim, link
from gummy import Gummies
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); M_=O.M_; words,under,view=V3.words,V3.under,V3.view; INTER,FAT=V3.INTER,V3.FAT
YB=2.3; HC=V((1.0,YB,1.42)); HR=.43; CT=.98      # the shared wall, the middle and size of the hole, the top of the counter
SHZ=(.50,.98,1.46,1.94); COLS=[-2.72+.34*i for i in range(9)]+[1.84,2.18,2.52]; NJ=len(SHZ)*len(COLS); JCOL=('red','orange','yellow','green','clear')
def jarpos(i): r,c=divmod(i,len(COLS)); return V((COLS[c]+.012*sin(i*3),YB-.20,SHZ[r]+.028))
_g=[None,None,None]
def reset(): _g[:]=[None,None,None]
def gums():
    if _g[0] is None or _g[2]!=bpy.data.scenes[0].as_pointer(): _g[0]=Gummies(vox=.05); _g[1]={}; _g[2]=bpy.data.scenes[0].as_pointer()
    return _g[0]
def heap(col,pts,size,seed=1):
    """one mesh of many bears. col None: every colour"""
    g=gums(); r=random.Random(seed); src=g.me['bear']; n=len(src.vertices); co=np.empty(n*3); src.vertices.foreach_get('co',co); co=co.reshape(-1,3); F=[tuple(p.vertices) for p in src.polygons]; P=[];Q=[];mi=[]; cs=list(JCOL)
    for k,p in enumerate(pts):
        R=np.array((R_(r.uniform(-1.6,1.6),'X')@R_(r.uniform(-1.6,1.6),'Y')@R_(r.uniform(0,6.3),'Z')).to_3x3()); P.append(((co-[0,0,.5])@R.T)*size+np.array(p)); Q+=[tuple(i+k*n for i in f) for f in F]; mi+=[cs.index(col) if col else r.randrange(5)]*len(F)
    me=bpy.data.meshes.new('heap'); me.from_pydata(np.concatenate(P).tolist(),[],Q); [me.materials.append(g.mats[c]) for c in cs]; me.polygons.foreach_set('material_index',mi); me.shade_smooth(); return me
def glass():
    m=bpy.data.materials.get('JarGlass')
    if m: return m
    m=bpy.data.materials.new('JarGlass'); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; n.remove(n['Principled BSDF']); a=n.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value=(.97,.99,.98,1); b=n.new('ShaderNodeBsdfGlossy'); b.inputs['Roughness'].default_value=.05; w=n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.22; x=n.new('ShaderNodeMixShader'); L.new(w.outputs['Facing'],x.inputs[0]); L.new(a.outputs[0],x.inputs[1]); L.new(b.outputs[0],x.inputs[2]); L.new(x.outputs[0],n['Material Output'].inputs[0]); return m
def jar(col='red'):
    """a fat glass jar with a pink lid, 30 cm, full of bears. Stands on z=0"""
    gums(); D=_g[1]; e=empty('jar'); e.rotation_mode='QUATERNION'
    if col not in D:
        r=random.Random(JCOL.index(col)); P=[]
        for z in np.arange(.024,.215,.026):
            for k in range(9): a=k*.698+z*40; q=.082+r.uniform(-.006,.004); P.append((q*cos(a),q*sin(a),z+r.uniform(-.008,.008)))
        P+=[(r.uniform(-.06,.06),r.uniform(-.06,.06),.218) for _ in range(10)]; D[col]=heap(col,P,.046,3)
        o=lathe([(0,.0),(.095,.0),(.112,.012),(.114,.19),(.104,.225),(.078,.245),(.078,.262)],glass(),28,'jg',None,False); D['glass']=o.data; bpy.data.objects.remove(o); o=lathe([(.086,.245),(.088,.25),(.088,.290),(.080,.298),(.0,.300)],mat('LidP',(.90,.20,.38),.35,Coat_Weight=.5),28,'jl',None,False); D['lid']=o.data; bpy.data.objects.remove(o); D['core_'+col]=None
        c=prim('cyl',V((0,0,.11)),(.145,.145,.20),gums().mats[col]); view(); me=c.data.copy(); me.transform(c.matrix_world); D['core_'+col]=me; bpy.data.objects.remove(c)
    for k in(col,'glass','lid','core_'+col): under(link(bpy.data.objects.new('jar_'+k,D[k])),e)
    return e
def onebear(col='green',size=.05): e=empty('bear1'); e.rotation_mode='QUATERNION'; under(gums().bear(col,size),e); return e
def dollar():
    """one dollar. Lies in the XZ plane, faces -Y"""
    e=empty('dollar'); e.rotation_mode='QUATERNION'; p=M_('DollarP',(.62,.74,.55),.85); k=M_('DollarK',(.06,.20,.09),.7); under(box((-.095,-.0008,-.042),(.095,.0008,.042),p,'dol'),e)
    for s in(-1,1):
        q=under(tube([(-.086,s*.0013,-.034),(.086,s*.0013,-.034),(.086,s*.0013,.034),(-.086,s*.0013,.034),(-.086,s*.0013,-.034)],.0016,k,6,'fr'),e); t=under(words('1',(0,s*-.0016,0),.062,k,(90,0,0 if s>0 else 180),FAT),e)
        for x in(-.064,.064): under(words('1',(x,s*-.0016,.016),.024,k,(90,0,0 if s>0 else 180),INTER),e)
    return e
# ------------------------------------------------------------------ the seller
def guy(d):
    """the man in the loud shirt. His name tag says what he is"""
    h=NO.loudshirt(); k=h.gn; g=np.asarray(h.garments[k][0],float); z=h.rig.data.bones['Spine2'].head_local.z+.055; q=g[(np.abs(g[:,2]-z)<.03)&(np.abs(g[:,0]-.082)<.03)]; y=float(q[:,1].min()); e=tag(); e.matrix_world=Tr((.084,y-.008,z))@R_(.18,'Z'); view(); L=[]
    for o in list(e.children): M=o.matrix_world.copy(); o.parent=None; o.matrix_world=M; L.append(o)
    bpy.data.objects.remove(e); view(); h.rigid('Spine2',L,'nametag'); return h
def tag(s=1.):
    e=empty('tag'); e.rotation_mode='QUATERNION'; r=M_('TagR',(.80,.02,.04),.4); w=M_('TagW',(.92,.90,.86),.5); under(box((-.052*s,-.003*s,-.034*s),(.052*s,.003*s,.034*s),r,'tagb',.002*s),e); under(box((-.047*s,-.0042*s,-.029*s),(.047*s,-.002*s,.012*s),w,'tagw'),e); under(words('HELLO I AM',(0,-.0036*s,.022*s),.0125*s,w,font=INTER),e); under(words('A GUY',(0,-.0050*s,-.010*s),.031*s,M_('TagK',(.02,.02,.03),.6),font=FAT),e); return e
def KEEP_tag(): e=tag(2.2); view(); e.rotation_mode='QUATERNION'; L=list(e.children); o=NO.joined(L,'bigtag'); o.data.transform(R_(-1.05,'X')); return o
# ------------------------------------------------------------------ the shop
def wall(m,hole):
    """the shared wall, with a hole that somebody made in a hurry"""
    r=random.Random(7); n=56; c=[(HC.x+(HR+r.uniform(-.028,.030))*cos(2*pi*i/n),HC.z+(HR+r.uniform(-.028,.030))*sin(2*pi*i/n)) for i in range(n)]; B=HR+.10; sq=[]
    for i in range(n): a=2*pi*i/n; k=B/max(abs(cos(a)),abs(sin(a))); sq.append((HC.x+k*cos(a),HC.z+k*sin(a)))
    x0,x1,z0,z1=HC.x-B,HC.x+B,HC.z-B,HC.z+B; rim=mat('Brick5',(.50,.17,.10),.9); P=[(x,YB,z) for x,z in c]+[(x,YB,z) for x,z in sq]; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; mesh('wallr',P,F,m)
    mesh('wallt',[(x,YB,z) for x,z in c]+[(HC.x+(x-HC.x)*.97,YB+.16,HC.z+(z-HC.z)*.97) for x,z in c],[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],rim)
    boxes([((-4,YB,0),(x0,YB+.01,3.4),0),((x1,YB,0),(4,YB+.01,3.4),0),((x0,YB,0),(x1,YB+.01,z0),0),((x0,YB,z1),(x1,YB+.01,3.4),0)],[m],'wall')
    for i in range(26): a=r.uniform(0,6.28); q=HR+r.uniform(.0,.035); prim('box',V((HC.x+q*cos(a),YB-.004,HC.z+q*sin(a))),(r.uniform(.02,.07),.018,r.uniform(.02,.05)),rim,(0,r.uniform(0,3),0),bevel=.004)
    for i in range(11): prim('box',V((HC.x+r.gauss(0,.28),YB-.12-abs(r.gauss(0,.10)),.03)),(r.uniform(.05,.12),.06,r.uniform(.04,.07)),rim,(r.uniform(0,1),0,r.uniform(0,3)),bevel=.005)
    # next door: blue light, a rail of tracksuits
    dk=mat('Next',(.06,.10,.22),.9); box((-.6,YB+2.0,0),(2.9,YB+2.05,3),dk,'nb'); box((-.6,YB+.17,0),(-.55,YB+2,3),dk,'nl'); box((2.85,YB+.17,0),(2.9,YB+2,3),dk,'nr'); box((-.6,YB+.17,-.05),(2.9,YB+2,0),dk,'nf')
    for i in range(12): c_=((.02,.10,.55),(.60,.01,.02),(.02,.35,.16),(.55,.30,.01))[i%4]; x=-.1+.22*i; box((x-.045,YB+1.5,.95),(x+.045,YB+1.95,1.80),mat('Suit%d'%i,c_,.5),'su',.02); box((x-.048,YB+1.49,.96),(x-.030,YB+1.50,1.78),mat('SuW',(.85,.85,.85),.5),'sw')
    G.area((1.0,YB+.9,2.7),(1.0,YB+1.2,1.2),.9,26,(.75,.85,1.))
def poster():
    """hangs from its top edge: origin there"""
    e=empty('poster'); e.rotation_mode='QUATERNION'; w=.96; h=.98; b=M_('PostB',(.02,.09,.42),.6); y=M_('PostW',(.92,.92,.90),.6); under(box((-w/2,-.004,-h),(w/2,0,0),b,'po'),e)
    for z in(.03,.055,.08): under(box((-w/2,-.0055,-h+z),(w/2,-.004,-h+z+.012),y,'ps'),e)
    for s,z,sz in(('TRACKSUIT',-.20,.165),('SUITS',-.37,.20),('NEXT DOOR',-.60,.105),('WE HEARD NOTHING',-.75,.062)): under(words(s,(0,-.006,z),sz,y,font=FAT if z>-.5 else INTER),e)
    return e
def shop(W):
    base.stage((768,432),6); N.night((.03,.03,.03),.5); reset(); wl=mat('MintW',(.34,.66,.56),.85); st=mat('MintS',(.55,.80,.71),.85); wh=mat('WhiteS',(.88,.84,.80),.4); fl=mat('FloorS',(.70,.45,.47),.25,Coat_Weight=.4); pk=mat('PinkC',(.84,.22,.38),.4,Coat_Weight=.4)
    box((-4,-5,-.05),(4,YB,0),fl,'floor'); box((-4,-5,3.3),(4,YB+.02,3.35),wh,'ceil'); wall(wl,1)
    for i in range(20):
        x=-3.9+i*.41
        if abs(x+.1-HC.x)>HR+.16: box((x,YB-.004,0),(x+.20,YB-.001,3.4),st,'str')
    for sx in(-1,1): box((sx*3.05-.05,-5,0),(sx*3.05+.05,YB,3.4),wl,'side')
    for z in SHZ:
        for x0,x1 in((-2.95,.28),(1.66,2.95)): box((x0,YB-.36,z),(x1,YB,z+.028),wh,'shelf',.004); box((x0,YB-.366,z-.008),(x1,YB-.358,z+.034),pk,'edge')
    n=mat('NeonG',(1.,.05,.22),.4,emit=2.4); n2=mat('NeonY',(1.,.72,.06),.4,emit=2.); words('GUMMY BEAR',(-.05,YB-.06,2.96),.36,n,(90,0,0),FAT,.012); words('EMPORIUM',(-.05,YB-.06,2.62),.27,n2,(90,0,0),FAT,.012)
    if W.get('counter',1):
        box((-1.5,-.80,0),(1.5,-.34,CT-.05),mat('MintC',(.42,.74,.64),.5),'cb',.01); box((-1.54,-.84,CT-.05),(1.54,-.30,CT),pk,'ct',.012)
        for i in range(8): box((-1.44+i*.37,-.806,.10),(-1.16+i*.37,-.80,CT-.14),st,'cp',.004)
    G.area((0,-2.6,3.1),(0,1.4,1.2),2.6,100,(1,.94,.88)); G.area((-2.4,-1.,2.9),(.2,1.5,1.1),1.4,46,(1,.88,.80)); G.area((2.5,.0,2.7),(0,1.6,1.2),1.0,30,(.90,.95,1.)); G.area((0,1.2,3.1),(0,2.4,1.4),1.8,34,(1,.95,.90))
# ------------------------------------------------------------------ the arms
class Arm:
    """a sleeve as long as it has to be. kind 'claw' (the crab, blue) or 'eel' (Dry Eye Eel, red, a hand)"""
    N=40
    def __init__(s,kind):
        s.kind=kind; c=CB.Crab; col=c.COBALT if kind=='claw' else (.62,.012,.018); k=20; n=256; a=np.ones((8,n,3),np.float32)*np.array(col,np.float32)
        for u in(-.052,0,.052): a[:,[int(u%1*n)+q for q in range(-2,4)]]=(.90,.90,.88)
        s.ms=CB.mat_cloth(kind+'_sl',CB.img_from(kind+'_im',a)); F=CB.tube_faces(s.N,k,False); s.sl=mesh('arm_'+kind,[(0,0,i) for i in range(s.N*k)],F,s.ms); uv=s.sl.data.uv_layers.new(); D=uv.data
        for p in s.sl.data.polygons:
            js=[v%k for v in p.vertices]; w=max(js)-min(js)>k/2
            for li,v,j in zip(p.loop_indices,p.vertices,js): D[li].uv=((j+k if w and j<k/2 else j)/k+.25,v//k/s.N)
        at=s.sl.data.attributes.new('rest','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.array([(j%k*.02,0,j//k*.05) for j in range(s.N*k)],np.float32).ravel()); s.sl.data.shade_smooth(); s.k=k
        s.cuff=mesh('cuff_'+kind,[(0,0,i) for i in range(5*k)],CB.tube_faces(5,k),mat('Cuff_'+kind,tuple(x*.6 for x in col),.8)); s.cuff.data.shade_smooth(); s.e=empty('hand_'+kind); s.e.rotation_mode='QUATERNION'; s.R=.085 if kind=='claw' else .060
        if kind=='claw':
            n0=set(bpy.data.objects); s.c=c('arm'); s.h=[]
            for o in set(bpy.data.objects)-n0: o.hide_render=True      # only his claw is wanted: the rest of this crab sits at the origin, inside the counter
            s._claw(.1)
        else:
            m=M_('EelSkin',(.20,.17,.085),.55); H=[prim('sph',V((.075,0,0)),(.150,.060,.105),m)]
            for i,(y,l) in enumerate(((.038,.115),(.013,.130),(-.012,.125),(-.036,.10))): H.append(tube([(.12,0,y),(.12+l*.45,-.014,y*1.15),(.12+l*.85,-.004,y*1.1),(.12+l,.020,y)],[.0145,.0135,.012,.007],m,10,'fi'))
            H.append(tube([(.05,0,.045),(.09,.03,.075),(.14,.062,.060),(.17,.070,.045)],[.017,.016,.013,.007],m,10,'th')); [under(o,s.e) for o in H]; s.len=.17
    def _claw(s,op):
        cl,L=s.c.claw(op,True); S=1.25; cl=cl*S; s.len=L*S*.72
        if not s.h:
            F=[];C=[]; s.c.claw_topo(F,C,0); o=mesh('claw',cl.tolist(),F,s.c.ms); a=o.data.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.concatenate(C),np.ones(len(cl))].astype(np.float32).ravel()); a=o.data.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',cl.astype(np.float32).ravel()); o.data.shade_smooth(); o.parent=s.e; s.h=[o]
        else: me=s.h[0].data; me.vertices.foreach_set('co',cl.astype(np.float32).ravel()); me.update()
    def put(s,target,on,op=.1,wig=0.):
        """the grip at target; the sleeve runs back through the hole"""
        for o in [s.sl,s.cuff]+list(s.e.children): o.hide_render=not on
        if not on: return
        H0=HC+V((0,0,-.10 if s.kind=='claw' else .08)); t=V(target); out=V((0,-.40,0)); far=(t-H0).length; a=H0+V((0,.55,0)); b=H0+V((0,-.02,0)); d=(t-b); d.y=min(d.y,-.02) if abs(d.x)+abs(d.z)<.5 else d.y; c=b+V((0,-min(.55,.20+.35*far),0)); w=t-c; dr=w.normalized(); wr=t-dr*s.len; P=[a+(b-a)*(i/7) for i in range(7)]; L=wr-b; m1=b+V((0,-min(.5,.55*L.length),0)); m2=wr-dr*min(.35,.4*L.length)
        for i in range(s.N-7): u=i/(s.N-8); q=b*(1-u)**3+m1*(3*u*(1-u)**2)+m2*(3*u*u*(1-u))+wr*u**3; P.append(q+V((0,0,.018*sin(u*9+wig)*sin(pi*u))))
        P=np.array([tuple(p) for p in P]); u=np.linspace(0,1,s.N); R=np.interp(u,[0,.5,.9,1],[1.25,1.05,.92,.86])*s.R*(1+.05*np.sin(u*60+wig)); up=(0,0,1); s.sl.data.vertices.foreach_set('co',CB.tube(P,R,s.k,up).astype(np.float32).ravel()); s.sl.data.update()
        D=np.array(tuple(dr)); W=np.array(tuple(wr)); s.cuff.data.vertices.foreach_set('co',CB.tube(np.stack([W-D*.02,W-D*.008,W+D*.016,W+D*.035,W+D*.04]),np.array([.86,.94,.94,.84,.5])*s.R*1.02,s.k,up).astype(np.float32).ravel()); s.cuff.data.update()
        z=V((0,0,1)); z=(z-dr*z.dot(dr)).normalized(); y=z.cross(dr); M=Matrix((dr,y,z)).transposed().to_4x4(); M.translation=wr; s.e.location=wr; s.e.rotation_quaternion=M.to_quaternion()
        if s.kind=='claw': s._claw(op)
        view()
HOME=HC+V((0,.10,-.06))
class Thief:
    """plays the jobs of one arm, and drags what it takes along"""
    def __init__(s,a,things): s.arm=Arm(a['kind']); s.jobs=a['jobs']; s.things=things
    def tick(s,t):
        on=False; p=HOME; op=.1
        for j in s.jobs:
            out=j.get('out',.20); pull=j.get('pull',.26); t0=j['t']; w=j['what']; T_=jarpos(w)+V((0,-.06,.16)) if isinstance(w,int) else V(j['at'](t) if callable(j['at']) else j['at']); hold=j.get('hold',.06); sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x))); o=s.things.get(w); m0=j.get('M0')
            if t0-out<=t<=t0+hold+pull:
                on=True; u=sm((t-t0+out)/out) if t<t0 else 1-sm((t-t0-hold)/pull); H_=HC+V((0,-.05,-.04)); p=H_.lerp(T_,u)+V((0,-.28*sin(pi*u)*min(1,(T_-H_).length),0)); op=.9*(1-sm((t-t0+.06)/.07)) if t<t0+.02 else .12
            if o:
                if 'rest' not in j: j['rest']=o.matrix_world.copy(); j['off']=j['rest'].translation-T_
                if t>=t0:
                    v=t>t0+hold+pull*.93; q=j['rest'].copy(); q.translation=p+j['off']*(1.) if t<=t0+hold+pull else V((0,0,-9)); o.location=q.translation; o.rotation_quaternion=j['rest'].to_quaternion()@Quaternion((0,1,0),.5*sin(min(1,(t-t0)/pull)*pi)); [setattr(c,'hide_render',v) for c in o.children_recursive]
        s.arm.put(p,on,op,t*9); view()
# ------------------------------------------------------------------ plugging in
_place,_extras=V3.place,V3.extras
def gone(W): g=W.get('gone',[]); return set(random.Random(3).sample(range(NJ),round(g*NJ))) if isinstance(g,float) else set(g)
def place(shot,fr,T,key,hide,THING,TICK):
    if shot['set']!='gum': return _place(shot,fr,T,key,hide,THING,TICK)
    W=shot.get('world',{}); shop(W); g=gone(W); J={}
    for i in range(NJ):
        if i in g: continue
        e=jar(JCOL[(i*7+i//12*3)%5]); e.location=jarpos(i); e.rotation_quaternion=Quaternion((0,0,1),i*1.3); J[i]=e
    view(); THING['_jars']=J; fl=W.get('flap')
    if W.get('poster',1):
        p=poster()
        for f in fr: key(p,Tr((HC.x,YB-.012,HC.z+.49))@R_(-(1.9*fl(T(f)) if fl else 0),'X'),f)
    if W.get('book'):
        n0=set(bpy.data.objects); V3.book(*W['book']); view(); e=empty('vol'); e.rotation_mode='QUATERNION'; e.location=W['book'][0]; view(); THING['_vol']=e
        for o in set(bpy.data.objects)-n0-{e}: M=o.matrix_world.copy(); o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted(); o.matrix_world=M
        view()
def extras(shot,A,fr,T,key,hide,THING,TICK):
    W=shot.get('world',{})
    if shot['set']!='gum': return _extras(shot,A,fr,T,key,hide,THING,TICK)
    shot['anim']=1; mk=dict(jar=jar,bear=onebear,dollar=dollar,tag=tag,heap=lambda pts,size=.05,seed=1:_h(pts,size,seed)); NM={}
    for k in W.get('things',[]):
        o=mk[k['thing']](**k.get('k',{}))
        for f in fr:
            t=T(f)
            if 't1' in k and t>=k['t1']: t=k['t1']
            M=A[k['who']].grip(k['hand'],t)@k.get('off',Matrix.Identity(4)) if 'who' in k else V3.ev(k['at'],t) if callable(k['at']) else k['at']
            if 't1' in k:      # taken: from then on it is not in his hand any more
                if f==fr[0]: M1=A[k['who']].grip(k['hand'],k['t1'])@k.get('off',Matrix.Identity(4)) if 'who' in k else M; o.matrix_world=M1; o['m1']=[x for r in M1 for x in r]
                key(o,M,f)
            else: key(o,M,f)
            if 't0' in k: [hide(x,T(f)>=k['t0'],f) for x in o.children_recursive]
        if k.get('name'): NM[k['name']]=o
    for n,k in((k.get('name'),k) for k in W.get('things',[]) if 't1' in k):      # a taken thing gets a second copy that the arm drags away
        o=NM[n]; M1=Matrix([o['m1'][i*4:i*4+4] for i in range(4)]); q=mk[k['thing']](**k.get('k',{})); q.matrix_world=M1; q.location=M1.translation; q.rotation_quaternion=M1.to_quaternion(); NM[n]=q
        for f in fr: [hide(x,T(f)<k['t1'],f) for x in o.children_recursive];
        t1=k['t1']
        class Show:
            def __init__(s,q,t1): s.q=q; s.t1=t1
            def tick(s,t): [setattr(x,'hide_render',t<s.t1) for x in s.q.children_recursive]
        TICK.append(Show(q,t1))
    view(); D={**THING.get('_jars',{}),**NM,**({'vol':THING['_vol']} if '_vol' in THING else {})}; NM.update(D)
    for a in W.get('arms',[]): TICK.append(Thief(a,D))
    if 'crab' in W:
        k=W['crab']; c=CB.Crab('dad')
        class Cr:
            def tick(s,t): q={n:V3.ev(v,t) if callable(v) else v for n,v in k.items()}; c.pose(q.pop('x',HC.x),q.pop('y',YB+.72),t=t,**{**dict(s=1.0,z=.72),**q}); view()
        TICK.append(Cr())
    if 'eel' in W: dryeye(W['eel'],TICK)
    if 'burst' in W:
        x,y,z,n,t0=W['burst']; r=random.Random(8); g=gums()
        for i in range(n):
            o=g.bear(r.choice(JCOL),r.uniform(.045,.065)); p=V((x+r.uniform(-.42,.42),y+r.uniform(-.12,.12),z)); v=V((r.gauss(0,.9),r.uniform(-1.5,.5),r.uniform(1.6,3.7))); a=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); sp=r.uniform(4,13)
            for f in fr:
                u=max(0,T(f)-t0-r.uniform(0,.001)); q=p+v*u+V((0,0,-4.9*u*u)); fz=CT+.02 if abs(q.x)<1.5 and -.82<q.y<-.32 else .02; key(o,Tr((q.x,q.y,max(fz,q.z)))@Quaternion(a,sp*min(u,.9)).to_matrix().to_4x4(),f,o.scale.x if 0 else 1.); o.scale=(r.random()*0+.055,)*3; o.keyframe_insert('scale',frame=f)
def _h(pts,size,seed): e=empty('heapE'); e.rotation_mode='QUATERNION'; under(link(bpy.data.objects.new('heap',heap(None,pts,size,seed))),e); return e
def dryeye(k,TICK):
    """Dry Eye Eel himself, from dryeel.py. k: at, yaw, and what E.done() takes (numbers or f(t))"""
    os.environ.setdefault('AVATAR_WS',os.path.abspath(os.path.expanduser('~/w/../blind-spot'))); import dryeel; E=dryeel.make()
    class Ee:
        def tick(s,t): q={n:V3.ev(v,t) if callable(v) else v for n,v in k.items()}; x,y,z=q.pop('at'); E.put(x,y,q.pop('facing',0),z=z-E.floor,lean=q.pop('lean',0)); E.sides(); E.done(t,**q); [o.__setattr__('location',(o.location.x,o.location.y,o.location.z)) for o in ()]; view()
    TICK.append(Ee())
V3.place,V3.extras=place,extras; V3.SETS=(*V3.SETS,'gum'); V3.MAKE['y']=guy; V3.KEEP['tag']=KEEP_tag
