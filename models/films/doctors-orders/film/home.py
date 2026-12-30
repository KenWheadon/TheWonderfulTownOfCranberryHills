"""Shrimp's dining room, his wife (spaghetti), and the evidence.
home(door) builds the room; Wife(...) is a person-shaped figure of noodles that can slump into a pile on her chair; burns() are the two marks on the wall; suspect() is a meatball."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, food as FD, noir as N, people as Q, setpieces as SP, shrimp as S, spag, actor as X
from base import box, boxes, mesh, tube, lathe, texmat
from people import mat, prim, link, cloth
V=Vector; pi=math.pi
X0,X1,Y1,HH=-2.6,2.6,2.2,2.8; TT=.775; SEAT=.47; WX,HX=-.86,.86; DOORY=-.75; LOW=-.45     # wife's and husband's places; LOW: how far a standing actor sinks to look seated
EYE=1.17
def flame(at,k=1.):
    m=bpy.data.materials.get('CandleFire')
    if not m: m=bpy.data.materials.new('CandleFire'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.50,.14,1); e.inputs[1].default_value=14; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    o=lathe([(.0,0),(.0045,.004),(.0062,.012),(.0042,.024),(.0,.040)],m,16); o.location=at; o.visible_shadow=False; N.point(V(at)+V((0,0,.05)),5*k,(1.,.60,.25),.02); return o
def burns(y=0.,z=EYE,d=.034):
    """two round scorch marks, side by side, in the wall behind her"""
    m=bpy.data.materials.new('Scorch'); m.use_nodes=True; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; c=n.new('ShaderNodeTexCoord'); ln=n.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(c.outputs['Object'],ln.inputs[0]); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=38; L.new(c.outputs['Object'],no.inputs[0]); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; L.new(no.outputs[0],a.inputs[0]); a.inputs[1].default_value=.020; L.new(ln.outputs['Value'],a.inputs[2])
    al=n.new('ShaderNodeMapRange'); al.inputs[1].default_value=.028; al.inputs[2].default_value=.066; al.inputs[3].default_value=1; al.inputs[4].default_value=0; L.new(a.outputs[0],al.inputs[0]); L.new(al.outputs[0],p.inputs['Alpha']); p.inputs['Base Color'].default_value=(.006,.004,.003,1); p.inputs['Roughness'].default_value=.95
    r=n.new('ShaderNodeValToRGB'); L.new(a.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.024; e[0].color=(0,0,0,1); e[1].position=.040; e[1].color=(0,0,0,1); q=e.new(.031); q.color=(1.,.20,.02,1); L.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=2.2; O=[]
    for s in(-1,1):
        o=mesh('scorch',[(0,-.07,-.07),(0,.07,-.07),(0,.07,.07),(0,-.07,.07)],[(0,1,2,3)],m,False); o.location=(X0+.004+.001*s,y+s*d*1.25,z); O.append(o)
    return [V(o.location) for o in O]
def plate(at,food=True):
    w=mat('China',(.82,.80,.74),.14,Coat_Weight=.6); o=lathe([(.0,.004),(.075,.004),(.090,.012),(.125,.022),(.127,.019),(.090,.006),(.070,0),(.0,0)],w,48); o.location=at
    if food:       # a chop and some peas, not touched
        c=link(bpy.data.objects.new('chop',FD.blob(4,.05,FD.BEEF(),squash=.35,sub=3,amp=.3))); c.location=V(at)+V((-.015,.02,.022)); c.scale=(1.1,.85,1); r=random.Random(2); g=mat('Pea',(.10,.36,.05),.3)
        for i in range(26): a=r.uniform(0,6.3); q=.034*r.random()**.5; prim('sph',V(at)+V((.030+q*math.cos(a),-.040+q*math.sin(a),.014+.007*(i%3==0))),(.0095,)*3,g,bevel=0,seg=12)
    return o
def ladyhat():
    """a small red hat with a flower. Origin under the crown"""
    r=mat('RedFelt',(.50,.016,.018),.85,Sheen_Weight=.5); b=mat('HatRibbon',(.03,.008,.008),.5); L=[lathe([(.128,.006),(.130,.002),(.098,-.002),(.084,.004),(.080,.030),(.074,.056),(.056,.070),(.030,.075),(.0,.076)],r,56),lathe([(.0835,.006),(.0828,.026),(.0815,.027),(.0815,.005)],b,56,cap=False)]
    y=mat('FlowerHeart',(.85,.55,.08),.6); w=mat('Petal',(.90,.84,.74),.55,Subsurface_Weight=.2); c=V((-.066,-.050,.032)); nrm=V((-.75,-.6,.25)).normalized(); u=nrm.orthogonal().normalized(); v=nrm.cross(u)
    for i in range(8): a=2*pi*i/8; d=u*math.cos(a)+v*math.sin(a); o=prim('sph',c+d*.024+nrm*.008,(.030,.019,.007),w,bevel=0,seg=16); o.rotation_mode='QUATERNION'; M=Matrix((d,nrm.cross(d),nrm)).transposed(); o.rotation_quaternion=M.to_quaternion(); L.append(o)
    L.append(prim('sph',c+nrm*.014,(.020,.020,.020),y,bevel=0,seg=16)); L.append(tube([tuple(c-nrm*.01),tuple(c+V((.01,.03,.03))),tuple(c+V((.0,.06,.10))),tuple(c+V((-.03,.10,.14)))],[.003,.007,.006,.001],b,8)); import props as K; bpy.context.view_layer.update(); return K.join(L,'ladyhat')
def suspect(at,r=.060,seed=3):
    o=link(bpy.data.objects.new('meatball',FD.blob(seed,r,FD.BEEF(),squash=.94,sub=4,amp=.20))); o.location=V(at)+V((0,0,r*.93)); return o
def home(door=0.,lamp=1.,settings=True):
    base.stage((768,432),6); N.night((.012,.014,.022))
    wl=mat('Paper',(.30,.33,.22),.85); t=wl.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); a=n.new('ShaderNodeMath'); a.operation='ADD'; L.new(s.outputs[0],a.inputs[0]); L.new(s.outputs[1],a.inputs[1]); w=n.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=6.5; L.new(a.outputs[0],w.inputs[0]); f=n.new('ShaderNodeMath'); f.operation='FRACT'; L.new(w.outputs[0],f.inputs[0]); r=n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; L.new(f.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.34,.33,.20,1); e[1].position=.5; e[1].color=(.25,.26,.155,1)
    for q in(.46,.96): k=e.new(q); k.color=(.42,.33,.15,1)
    L.new(r.outputs[0],p.inputs['Base Color'])
    low=mat('HomeWains',(.13,.060,.030),.4); fl=texmat('HFloor','wood_floor',2.0,(.62,.44,.32)); cr=mat('Ceil',(.30,.27,.22),.9); wd=mat('DarkWood',(.085,.040,.020),.35)
    box((X0,-4.2,-.05),(X1,Y1,0),fl); box((X0,-1.8,HH),(X1,Y1,HH+.05),cr); box((X0,Y1,0),(X1,Y1+.1,HH),wl)
    wy0,wy1,wz0,wz1=.62,1.72,.95,2.25; boxes([((X0-.1,-4.2,0),(X0,wy0,HH),0),((X0-.1,wy1,0),(X0,Y1,HH),0),((X0-.1,wy0,0),(X0,wy1,wz0),0),((X0-.1,wy0,wz1),(X0,wy1,HH),0)],[wl],'lw'); N.blind_window(wy0,wy1,wz0,wz1,mat('Slat',(.55,.48,.36),.5),X0); box((X0-3.2,-6,-1),(X0-3.1,8,6),mat('Outside',(.02,.03,.06),.9))
    d0,d1=DOORY-.46,DOORY+.46; boxes([((X1,-4.2,0),(X1+.1,d0,HH),0),((X1,d1,0),(X1+.1,Y1,HH),0),((X1,d0,2.12),(X1+.1,d1,HH),0)],[wl],'rw')
    boxes([((X0,Y1-.02,0),(X1,Y1,.85),0),((X0,Y1-.035,.85),(X1,Y1,.90),1),((X0,-4.2,0),(X0+.02,Y1,.85),0),((X0,-4.2,.85),(X0+.035,Y1,.90),1),((X1-.02,-4.2,0),(X1,d0-.08,.85),0),((X1-.02,d1+.08,0),(X1,Y1,.85),0),((X1-.035,d0-.08,0),(X1+.01,d0,2.2),1),((X1-.035,d1,0),(X1+.01,d1+.08,2.2),1),((X1-.035,d0-.08,2.12),(X1+.01,d1+.08,2.2),1)],[low,wd],'hw')
    h=base.empty('door',(X1+.02,d1,0)); boxes([((-.02,-(d1-d0),0),(.02,0,2.12),0),((-.028,-.80,.18),(-.02,-.12,.95),0),((-.028,-.80,1.10),(-.02,-.12,1.98),0)],[wd],'hd',.004,h); kb=lathe([(.0,.07),(.022,.066),(.028,.05),(.012,.035),(.012,0)],mat('Knob',(.75,.52,.2),.25,1.),20); kb.parent=h; kb.rotation_euler=(0,-pi/2,0); kb.location=(-.02,-.86,1.0); h.rotation_euler=(0,0,door)
    box((X1+.1,d0-1.2,-.05),(X1+2.4,d1+1.2,0),fl); box((X1+2.3,d0-1.2,0),(X1+2.4,d1+1.2,HH),mat('Hall',(.55,.42,.24),.8)); G.area((X1+1.1,DOORY,2.6),(X1+.2,DOORY,.6),.7,80,(1,.72,.42))
    # table, long cloth, chairs
    P=[];n_,k_=120,14
    for i in range(k_+1):
        for j in range(n_):
            a=2*pi*j/n_; 
            if i<5: r=.57*i/4; z=TT
            else: u=(i-4)/(k_-4); r=.575+u*(.030+.026*math.sin(a*13)+.010*math.sin(a*7+1)); z=TT-.004-(TT-.02)*u
            P.append((r*math.cos(a),r*math.sin(a),z))
    mesh('cloth',P,[(i*n_+j,(i+1)*n_+j,(i+1)*n_+(j+1)%n_,i*n_+(j+1)%n_) for i in range(k_) for j in range(n_)],mat('Linen',(.72,.66,.56),.9,Sheen_Weight=.3))
    for x,a in((WX-.06,90),(HX+.06,-90)): base.put('dining_chair_02',(x,0,0),a,1.0)
    if settings:
        sv=mat('Silver',(.80,.79,.76),.16,1.)
        for s in(-1,1):
            plate((s*.36,0,TT)); 
            for y,k in((s*.165,0),(-s*.165,1)):
                q=N.fork() if k==0 else tube([(0,0,-.10),(0,0,-.02),(0,0,.09)],[.0045,.004,.0065],sv,8); q.rotation_mode='XYZ'; q.rotation_euler=(pi/2,0,s*pi/2); q.location=(s*.36,y,TT+.006)
            gl=lathe([(.0,.0),(.032,.001),(.030,.004),(.005,.010),(.0045,.075),(.020,.088),(.034,.115),(.033,.155),(.031,.155),(.031,.116),(.0,.092)],Q.mat('WineGlass',(.9,.9,.9),.03,Transmission_Weight=1.,IOR=1.3),32); gl.location=(s*.22,s*.23,TT); wi=lathe([(.0,.095),(.026,.108),(.0305,.118),(.030,.132),(.0,.132)],mat('Wine',(.16,.004,.012),.06),28); wi.location=gl.location
        c=base.put('brass_candleholders',(0,.0,TT),0,.62,part='_01'); wx=mat('Wax',(.88,.82,.66),.4,Subsurface_Weight=.4); lathe([(.0095,0),(.0095,.13),(.006,.136),(.0,.136)],wx,20).location=(0,0,TT+.20); flame((0,0,TT+.345),lamp)
    # what a marriage collects
    base.put('painted_wooden_cabinet',(-1.35,1.90,0),0,.95); base.put('ceramic_vase_01',(-1.65,1.9,1.12),0,.8); base.put('standing_picture_frame_01',(-1.1,1.86,1.12),15,1.); base.put('wall_clock',(.05,Y1-.02,2.0),0,1.3); base.put('fancy_picture_frame_01',(1.15,Y1-.03,1.72),0,1.); base.put('fern_02',(2.1,1.75,0),0,1.0)
    N.spot((X0-2.7,1.17-.75,2.9),(-.1,.3,.9),2600,46,(.62,.74,1.),.035,.3); N.spot((0,0,2.55),(0,0,0),130*lamp,125,(1,.70,.40),.14,.8); G.area((.3,-3.2,2.5),(0,0,1.1),1.8,26,(.50,.60,1.)); G.area((1.5,1.9,2.6),(.2,0,1.1),.8,20,(1.,.78,.55)); return h
SIT=dict(clip='77_02',t0=2.1,time=.3,plant=True)
class Wife:
    """spaghetti in the shape of a lady at table. slump: the second she lets go (None: never). pile=True: she already has."""
    K=dict(R=.255,H=.27,n=560,rad=.0056)
    def __init__(w,slump=None,pile=False,at=(WX-.03,0)):
        w.slump=slump; w.hat=ladyhat(); w.p=N.beads((.116,.112),46,.0085,.0); w.pile=pile; T0=99 if slump is None else slump; w.at=at
        if pile: w.s=spag.Spag(None,at,-9,floor=SEAT,still=True,seed=6,**w.K); w.body=[]
        else:
            from shots_court import H,hands
            h=S.shrimp(hat=False); a=X.Actor(h,SIT['clip'],at=at,yaw=90,t0=2.1,time=0.,plant=True,z=LOW,look=lambda t:(V((HX,0,1.2)),1.),hands=hands(L=H([.17,.33,-.03],(-.5,1,-.05),(0,0,-1),8,pole=(1,0,-.5)),R=H([.17,.33,-.03],(-.5,1,-.05),(0,0,-1),8,pole=(1,0,-.5)))); v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0]); a.turn=-(math.atan2(v[1],v[0])+pi/2); a._memo.clear(); a.bake([1]); bpy.context.scene.frame_set(1); bpy.context.view_layer.update()
            for n_ in('skirt','tail','buckle','belt','collar'):
                for k in [k for k in h.parts if k.startswith(n_)]: h.parts[k].hide_render=True
            w.body=[o for k,o in h.parts.items() if not k.startswith(('skirt','tail','buckle','belt','collar','epaulette','shoes'))]; src=[o for o in w.body if o.name[:7]!='feelers']; pts=spag.surface(src,40000); pts=pts[pts[:,2]>SEAT-.02]; w.s=spag.Spag(pts,at,-1.,hold=1.+T0,floor=SEAT,seed=6,k=46,**{**w.K,'n':1250,'H':.29}); pa=spag.pasta()
            for o in w.body:
                for i in range(len(o.material_slots)): o.material_slots[i].material=pa
            dg=bpy.context.evaluated_depsgraph_get(); new=[]          # keep only what is above the seat, as plain still meshes
            import bmesh
            for o in w.body:
                me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg); me.transform(o.matrix_world); b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<SEAT+.01],context='VERTS'); b.to_mesh(me); b.free(); o.hide_render=True; new.append(link(bpy.data.objects.new('wife',me)))
            w.body=new
            G_=(a.world().to_3x3()@a.solve(0)[0]['Head']).to_4x4(); w.h0=Matrix.Translation(a.point('Head',h.crown+V((0,.0,.004)),0))@G_@Matrix.Rotation(-.12,4,'X')@Matrix.Rotation(.10,4,'Y'); nk=h.rig.data.bones['Neck'].head_local; w.p0=Matrix.Translation(a.point('Neck',nk+V((0,-.004,.022)),0))@(a.world().to_3x3()).to_4x4()@Matrix.Rotation(.32,4,'X'); w.eye=a.point('Head',h.eye,0)
        w.h1=Matrix.Translation((at[0]+.02,at[1]-.01,w.s.top()+.015))@Matrix.Rotation(pi/2-.5,4,'Z')@Matrix.Rotation(.22,4,'X'); w.p1=Matrix.Translation((at[0]+.075,at[1]-.07,w.s.top()-.065))@Matrix.Rotation(.34,4,'Y')@Matrix.Rotation(.45,4,'X'); w.tick(0.)
    def tick(w,t):
        T0=w.slump; on=w.pile or T0 is not None
        if not w.pile and (T0 is not None and t>T0-.1 or not getattr(w,'ok',0)): w.s.tick(t); w.ok=1
        for o in w.body: o.hide_render=T0 is not None and t>=T0+.05
        for o,A,B,d in((w.hat,getattr(w,'h0',None),w.h1,.10),(w.p,getattr(w,'p0',None),w.p1,.05)):
            if w.pile: o.matrix_world=B; continue
            if T0 is None or t<T0+d: o.matrix_world=A; continue
            u=t-T0-d; zA,zB=A.translation.z,B.translation.z; tn=math.sqrt(2*max(.01,zA-zB)/9.8); q=min(1,u/tn); z=max(zB,zA-4.9*u*u); v=u-tn
            if v>0: z=zB+.05*abs(math.sin(v*12))*math.exp(-v*6)
            M=A.to_quaternion().slerp(B.to_quaternion(),q).to_matrix().to_4x4(); p=A.translation.lerp(B.translation,q); p.z=z; o.matrix_world=Matrix.Translation(p)@M
class Wisp:
    """thin curling smoke that rises from src(t)"""
    def __init__(w,src,L=.34,n=3,seed=0,k=1.,fade=None):
        w.src=src; w.L=L; w.n=n; w.seed=seed; w.k=k; w.sg=object.__new__(spag.Spag); w.sg.sides=10; w.sg.rad=1.; m=bpy.data.materials.new('Wisp'); m.use_nodes=True; t=m.node_tree; N_,K=t.nodes,t.links; N_.remove(N_['Principled BSDF']); e=N_.new('ShaderNodeEmission'); e.inputs[0].default_value=(.75,.78,.86,1); e.inputs[1].default_value=.55; tr=N_.new('ShaderNodeBsdfTransparent'); x=N_.new('ShaderNodeMixShader'); a=N_.new('ShaderNodeAttribute'); a.attribute_name='thin'; lw=N_.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; i=N_.new('ShaderNodeMath'); i.operation='SUBTRACT'; i.inputs[0].default_value=1; K.new(lw.outputs['Facing'],i.inputs[1]); p=N_.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=1.6; K.new(i.outputs[0],p.inputs[0]); q=N_.new('ShaderNodeMath'); q.operation='MULTIPLY'; K.new(p.outputs[0],q.inputs[0]); K.new(a.outputs['Fac'],q.inputs[1]); K.new(q.outputs[0],x.inputs[0]); K.new(tr.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],N_['Material Output'].inputs[0])
        v,F=w.geo(0.); me=bpy.data.meshes.new('wisp'); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(m); u=np.linspace(0,1,40); th=np.clip(u*12,0,1)*(1-u)**1.2*.42; me.attributes.new('thin','FLOAT','POINT').data.foreach_set('value',np.tile(np.repeat(th,10),n).astype(np.float32)); w.o=link(bpy.data.objects.new('runner_wisp',me)); w.o.visible_shadow=False
    def geo(w,t):
        u=np.linspace(0,1,40); A=[]
        for i in range(w.n):
            p=w.seed*1.7+i*2.1; g=u**1.2*w.k; A.append(np.stack([np.sin(u*8-t*2.6+p)*.055*g+np.sin(u*17-t*4+p)*.008*g,np.cos(u*7-t*2.2+p*1.3)*.050*g,u*w.L],1)+np.array(w.src(t)))
        A=np.array(A); w.sg.rad=1e-3; v,F=w.sg.skin(A); r=(.0035+.017*u*w.k)/1e-3; c=np.repeat(A.reshape(-1,3),10,0); return c+(v-c)*np.tile(np.repeat(r,10),w.n)[:,None],F
    def tick(w,t): w.o.data.vertices.foreach_set('co',w.geo(t)[0].astype(np.float32).ravel()); w.o.data.update()
def darken(h):
    """the other one: hat, coat, and nothing else to be seen"""
    m=bpy.data.materials.new('Black'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.002,.002,.002,1); p.inputs['Roughness'].default_value=1.; p.inputs['Specular IOR Level'].default_value=0.
    for o in h.parts.values():
        for i in range(len(o.material_slots)): o.material_slots[i].material=m
