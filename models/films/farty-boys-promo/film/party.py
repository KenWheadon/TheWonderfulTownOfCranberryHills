"""The Farty Boys' car, and the tower that shows how high it bounces. The car goes where shot['ride'] says, and everybody in it goes along.
ride=dict(at=(x,y), yaw=degrees, path=t->(height, nose up in degrees, lean in degrees, how far the springs are pressed 0..1))"""
import bpy, math, os, random, tempfile, numpy as np
from mathutils import Vector, Matrix
import veh as VH, gear as G, food as FD, noir as N, people as Q
from base import box, boxes, mesh, tube, lathe, empty, link
from setpieces import text
from motion import smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
M_=VH.M_; FLOOR=.68; DECK=.93; FH=3.0; TY=9.2      # cockpit floor, top of the boot, one storey, front of the tower
def rest(k): return Tr((*k['at'],0))@R_(math.radians(k['yaw']),'Z')
def frame(k,t):
    """where the car is at t, without its wheels"""
    z,nose,lean,sq=k['path'](t); return rest(k)@Tr((0,0,z-.17*sq))@Tr((0,0,.5))@R_(math.radians(lean),'Y')@R_(math.radians(-nose),'X')@Tr((0,0,-.5))
def seat(k,d):
    """turns d['seat']=(left, back, height, turn) into an Actor's at, yaw, z and fling"""
    x,y,z,a=d['seat']; p=rest(k)@V((x,y,0)); d['at']=(p.x,p.y); d['yaw']=k['yaw']+a; d['z']=z; I=rest(k).inverted(); c=V((p.x,p.y,.95))
    def fling(t): D=frame(k,t)@I; return D@c-c,D.to_quaternion()
    d['fling']=fling
    if 'eye' in d: e=V(d['eye']); d['look']=lambda t:(frame(k,t)@e if not d.get('eyeworld') else e,.9)
class Car(VH.Veh):
    """pink, no roof, front towards -Y. The exhaust is a tuba"""
    def build(s):
        r=s.root; C=VH.chrome(); P=VH.paint('FBPink',(.93,.045,.30),.16); gd=M_('FBGold',(.95,.62,.16),.2,1.); w=VH.paint('FBCream',(.90,.84,.70),.25); tan=M_('FBSeat',(.92,.88,.80),.5); K=VH.black()
        W=lambda u:.98*(1-.13*max(0,(.14-u)/.14)**2)*(1-.07*max(0,(u-.90)/.10)**2); ZT=lambda u:(.82+.13*min(1,u/.30))-.12*max(0,(.06-u)/.06)**2-.04*max(0,(u-.95)/.05)**2
        VH.hull(-2.75,2.65,W,ZT,lambda u:.24,P,r,(-1.30,1.62,.10,FLOOR),tan,ny=150,crown=.05,e=.35)
        s.wheels=[(VH.wheel((x*.88,y,.36),.36,.24,r),.36) for x in(-1,1) for y in(-1.75,1.85)]; s.w0=[a.location.copy() for a,_ in s.wheels]
        for x in(-1,1):
            for y in(-1.75,1.85): VH.arch((x*.90,y,.36),.40,.13,.0,pi,P,r)
            text_=VH.text('FARTY BOYS',(x*.990,.05,.625),.36,M_('FBYel',(1.,.74,.05),.35,emit=.9),(pi/2,0,x*pi/2),r,.004); tube([(x*.985,-1.25,.80),(x*.992,.05,.835),(x*.985,1.35,.80)],.012,gd,8,'trim',r); tube([(x*.985,-1.25,.42),(x*.992,1.35,.42)],.012,gd,8,'trim',r)
            for z in(.62,.74)[:1]: o=lathe([(.0,.03),(.08,.025),(.115,.0),(.125,-.03),(.0,-.04)],gd,26,'lamp',r); o.rotation_euler=(pi/2,0,0); o.location=(x*.68,-2.76,z); o=lathe([(.0,.040),(.07,.035),(.10,.008)],M_('VLamp',(1,.86,.6),.1,emit=5.),24,'lens',r,False); o.rotation_euler=(pi/2,0,0); o.location=(x*.68,-2.765,z)
            boxes([((x*.62,2.60,.60),(x*.88,2.68,.74))],M_('FBTail',(1,.02,.02),.2,emit=4.),'tail',.02,r)
            tube([(x*.52,-1.27,.88),(x*.52,-1.17,1.08)],.016,gd,8,'ws',r)
        tube([(-.72,-1.30,.90),(-.60,-1.17,1.10),(.60,-1.17,1.10),(.72,-1.30,.90)],.018,gd,8,'ws',r)
        boxes([((-.46,-2.80,.50),(.46,-2.72,.74))],gd,'grille',.02,r); boxes([((-.42,-2.815,.53+.035*i),(.42,-2.79,.545+.035*i)) for i in range(6)],K,'slats',0,r); boxes([((-1.0,-2.90,.30),(1.0,-2.74,.44)),((-.98,2.62,.30),(.98,2.76,.44))],gd,'bumper',.04,r)
        VH.text('FARTY BOYS',(0,-2.0,.945),.27,M_('FBYel',(1.,.74,.05),.35,emit=.9),(math.radians(3),0,0),r,.004)
        # the exhaust
        b=lathe([(.045,-.55),(.050,-.30),(.075,-.10),(.13,.05),(.24,.15),(.30,.18),(.302,.172),(.23,.13),(.11,.02),(.05,-.12)],gd,40,'tuba',r,False); b.rotation_euler=(-pi/2+.25,0,0); b.location=(0,2.98,.52); tube([(0,2.5,.30),(0,2.45,.44),(0,2.60,.40)],.05,gd,14,'pipe',r); s.tail=V((0,3.2,.45))
        # light underneath, on the beat
        s.glow=M_('FBGlow',(1,.10,.75),.3,emit=6.); boxes([((x*.70-.02,-1.3,.225),(x*.70+.02,1.4,.24)) for x in(-1,1)],s.glow,'under',0,r); s.L=[]
        for y in(-1.0,1.1): l=bpy.data.lights.new('under','POINT'); l.color=(1,.12,.75); l.shadow_soft_size=.3; o=link(bpy.data.objects.new('under',l)); o.parent=r; o.location=(0,y,.17); s.L.append(l)
def put_car(shot,fr,T,key):
    k=shot['ride']; c=Car(); lit=k.get('lights',1.)
    rig=empty('rig',(0,0,0))
    for at,to,sz,w,col in k.get('fill',[]): o=G.area(at,to,sz,w,col); o.parent=rig
    for f in fr:
        t=T(f); M=frame(k,t); key(c.root,M,f); z,_,_,sq=k['path'](t); air=smooth(z/.25); D=M@rest(k).inverted(); rig.location=(0,0,z); rig.keyframe_insert('location',frame=f)
        for (w,R),p in zip(c.wheels,c.w0): w.location=p+V((0,0,.17*sq-.13*air)); w.keyframe_insert('location',frame=f); w.rotation_euler=(-t*9*air,0,0); w.keyframe_insert('rotation_euler',frame=f)
        q=math.exp(-((t*2)%1)*2.5); e=c.glow.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; e.default_value=3+12*q; e.keyframe_insert('default_value',frame=f)
        for l in c.L: l.energy=(30+110*q)*lit; l.keyframe_insert('energy',frame=f)
    for i,(t0,sz,n) in enumerate(k.get('toots',[])):
        p=frame(k,t0)@c.tail; FD.puff(fr,T,t0,p,sz,n,40+i,(.62,.78,.22),life=1.3,slow=.8)
    for i,(t0,sz,n) in enumerate(k.get('dust',[])): FD.puff(fr,T,t0,V((*(rest(k)@V((0,(-1.9,2.1)[i%2],0)))[:2],.1)),sz,n,70+i,(.80,.72,.62),life=.75,slow=1.)
    return c
# ------------------------------------------------------------------ the tower: twenty storeys, numbered
def windows(name,n,m,seed,lit=.38):
    """a picture of n by m windows, some of them awake"""
    from PIL import Image; r=np.random.default_rng(seed); W,H=16,20; a=np.zeros((m*H,n*W,3),np.uint8); a[:]=(26,24,34)
    for i in range(m):
        for j in range(n):
            on=r.random()<lit; c=np.array([(255,190,96),(255,214,140),(255,160,70),(150,190,255)][r.choice(4,p=[.45,.3,.17,.08])])*r.uniform(.45,1.) if on else np.array((10,13,24)); a[i*H+4:i*H+16,j*W+3:j*W+13]=c; a[i*H+4:i*H+16,j*W+7:j*W+9]=a[i*H+4:i*H+16,j*W+7:j*W+9]//3
    p=os.path.join(tempfile.gettempdir(),name+'.png'); Image.fromarray(a).save(p); return p
def facade(name,x0,x1,y,z0,z1,seed,power=1.6,lit=.38,facing=-1,wx=2.0):
    n=max(1,round((x1-x0)/wx)); m=max(1,round((z1-z0)/FH)); im=bpy.data.images.load(windows(name,n,m,seed,lit)); im.pack(); mt=bpy.data.materials.new(name); mt.use_nodes=True; t=mt.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=im; i.interpolation='Closest'; p=t.nodes['Principled BSDF']; t.links.new(i.outputs[0],p.inputs['Base Color']); t.links.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=power; p.inputs['Roughness'].default_value=.5
    try: mt.cycles.emission_sampling='NONE'
    except Exception: pass
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]; o=mesh(name,P,[(0,1,2,3) if facing<0 else (3,2,1,0)],mt,False); u=o.data.uv_layers.new(); uv={0:(0,0),1:(1,0),2:(1,1),3:(0,1)}
    for l,lp in zip(u.data,o.data.loops): l.uv=uv[lp.vertex_index]
    return o
def moon(at,r=6.):
    m=bpy.data.materials.new('Moon'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],n.inputs[0]); q=t.nodes.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.35; q.color_ramp.elements[0].color=(.55,.55,.50,1); q.color_ramp.elements[1].position=.62; q.color_ramp.elements[1].color=(1,.96,.84,1); t.links.new(n.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],e.inputs[0]); e.inputs[1].default_value=2.6; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.location=at; o.scale=(r,r,r); return o
def tower(x0=-6.,x1=7.,cx=-2.6,big=2.2):
    st=M_('TowerStone',(.16,.13,.17),.8); tr=M_('TowerTrim',(.40,.33,.30),.7); H=20*FH; box((x0,TY,0),(x1,TY+9,H),st,'tower'); facade('towerwin',x0+.3,x1-.3,TY-.02,0,H,11,1.5,.42); boxes([((x0-.1,TY-.22,i*FH-.10),(x1+.1,TY,i*FH+.10)) for i in range(1,21)],tr,'ledge'); box((x0-.3,TY-.5,H),(x1+.3,TY+9,H+.9),tr,'top')
    bk=M_('TowerBoard',(.02,.018,.025),.6); box((cx-1.7,TY-.16,0),(cx+1.7,TY-.03,H-.2),bk,'board')
    for i in range(1,21):
        hot=i%5==0; m=M_('NumHot',(1.,.10,.45),.4,emit=9.) if i==20 else M_('NumYel',(1.,.66,.08),.4,emit=6.) if hot else M_('NumW',(.95,.92,.85),.5,emit=1.8); text(str(i),(cx,TY-.19,(i-.5)*FH),big*(1.22 if hot else .95),m,(90,0,0),.01)
def skyline(seed=4,y0=-34,facing=1,z=0,n=26,far=70,hh=(22,56)):
    """dark buildings with people still up"""
    r=random.Random(seed); d=M_('SkyDark',(.018,.018,.03),.9)
    for i in range(n):
        x=-95+190*(i+r.random()*.6)/n; w=r.uniform(6,11); h=r.uniform(*hh); y=y0-r.uniform(0,far) if facing>0 else y0+r.uniform(0,far); box((x-w/2,min(y,y-9*facing),0),(x+w/2,max(y,y-9*facing),h),d,'sky'); facade(f'sky{seed}_{i}',x-w/2,x+w/2,y+.05*facing,0,round(h/FH)*FH-.5,seed*50+i,1.1,.33,facing)
def ledge():
    """the twentieth floor, from the outside: a parapet and a bit of gravel"""
    s=M_('LedgeStone',(.20,.15,.15),.8); box((-9,-.45,58.9),(9,0,60.0),s,'parapet',.02); box((-9,-.60,59.92),(9,.12,60.10),M_('LedgeCap',(.30,.24,.23),.7),'cap',.02); box((-9,0,58.6),(9,8,59.0),M_('Gravel',(.12,.11,.12),.95),'roof')
    text('20',(1.9,.02,59.5),.62,M_('NumHot',(1.,.10,.45),.4,emit=6.),(90,0,180),.01)
