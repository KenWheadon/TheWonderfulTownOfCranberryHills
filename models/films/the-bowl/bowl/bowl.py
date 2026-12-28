"""The stunt bowl: a wooden wall-of-death bowl with a flat floor, a curved transition and an 80 degree wall.
surf(th, s, h): matrix of something that rides the wall. s = metres up the surface from the middle; its front (-Y) points along +th, its up (+Z) is the wall's inward normal."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
from base import mat, texmat, mesh, tube, boxes, lathe, link, empty, DL
R0,RA,AM,ST_=3.5,4.5,math.radians(80),3.0; LA=RA*AM; SMAX=R0+LA+ST_; R1=R0+RA*math.sin(AM); Z1=RA*(1-math.cos(AM)); RIM=R1+ST_*math.cos(AM); ZR=Z1+ST_*math.sin(AM)
GEN=os.path.dirname(os.path.abspath(__file__))+'/gen/'
def prof(s):
    """radius, height, slope"""
    if s<=R0: return s,0.,0.
    if s<=R0+LA: a=(s-R0)/RA; return R0+RA*math.sin(a),RA*(1-math.cos(a)),a
    q=s-R0-LA; return R1+q*math.cos(AM),Z1+q*math.sin(AM),AM
def surf(th,s,h=0.,d=1,yaw=0.):
    r,z,a=prof(s); e=Vector((math.cos(th),math.sin(th),0)); N=-e*math.sin(a)+Vector((0,0,math.cos(a))); T=Vector((-math.sin(th),math.cos(th),0))*d; X=N.cross(T); M=Matrix((X,-T,N)).transposed().to_4x4(); M.translation=e*r+Vector((0,0,z))+N*h
    return M@Matrix.Rotation(yaw,4,'Z') if yaw else M
HOLE=dict(th=0.,w=1.75,s0=3.75,s1=7.6)     # where the FBI come through: angle, half width in metres, from, to
def jag(i): return random.Random(i*7+3).uniform(-.45,.35)
def in_hole(th,s,i,H):
    x=((th-H['th']+math.pi)%(2*math.pi)-math.pi)*7.; return abs(x)<H['w'] and H['s0']+.3*jag(i+50)<s<H['s1']+jag(i)-.25*abs(x)**1.5
NP=240     # planks round the bowl
def wall(hole=None):
    m=mat('Planks',(1,1,1),.62,Specular_IOR_Level=.3); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; uv=N.new('ShaderNodeUVMap'); uv.uv_map='UV'
    def im(f,data=0):
        n=N.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(DL+'raw_plank_wall/'+f,check_existing=True); L.new(uv.outputs[0],n.inputs[0])
        if data: n.image.colorspace_settings.name='Non-Color'
        return n
    d=im('Diffuse.jpg'); a=N.new('ShaderNodeVertexColor'); a.layer_name='paint'; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(d.outputs[0],mx.inputs[6]); L.new(a.outputs[0],mx.inputs[7])
    # tyre marks: thin dark streaks that run round the wall
    g=N.new('ShaderNodeTexCoord'); u2=N.new('ShaderNodeMapping'); u2.inputs['Scale'].default_value=(.35,9.,1); L.new(uv.outputs[0],u2.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=5; L.new(u2.outputs[0],n.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.50; r.inputs[2].default_value=.72; r.inputs[3].default_value=1.; r.inputs[4].default_value=.38; L.new(n.outputs[0],r.inputs[0]); m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(mx.outputs[2],m2.inputs[6]); L.new(r.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],p.inputs['Base Color'])
    nm=N.new('ShaderNodeNormalMap'); nm.uv_map='UV'; L.new(im('Normal.jpg',1).outputs[0],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal'])
    S=[0,.8,1.6,2.4,3.0,R0]+[R0+(SMAX-R0)*k/44 for k in range(1,45)]; V=[];C=[];UV=[]
    rg=random.Random(1); tone=[rg.uniform(.72,1.08) for _ in range(NP)]
    F=[];Fu=[];col=[]
    for i in range(NP):
        for j in range(len(S)-1):
            t0,t1=2*math.pi*i/NP,2*math.pi*(i+1)/NP; s=(S[j]+S[j+1])/2; 
            if hole and in_hole((t0+t1)/2,s,i,hole): continue
            b=len(V)
            for th,q in((t0,S[j]),(t0,S[j+1]),(t1,S[j+1]),(t1,S[j])): r_,z,_=prof(q); V.append((r_*math.cos(th),r_*math.sin(th),z)); UV.append((q/2.4+i*.37,(th*8.0+ .0)/2.4)); 
            F.append((b,b+1,b+2,b+3)); q=tone[i]; c=(q*1.02,q*.80,q*.58)
            if 10.35<s<10.62: c=(.75*q,.03,.03)
            elif 10.62<=s<10.85 or 3.55<s<3.75: c=(1.1*q,1.05*q,.95*q)
            elif s>=12.35: c=(.62*q,.03,.03) if (i//10)%2 else (1.1*q,1.0*q,.85*q)
            col.append(c)
    me=bpy.data.meshes.new('wall'); me.from_pydata(V,[],F); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.array(UV,np.float32).ravel()); a=me.color_attributes.new('paint','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.array([(*c,1) for c in col for _ in range(4)],np.float32).ravel())
    # smooth normals from the ideal surface
    nn=[]
    for v in V: r=math.hypot(v[0],v[1]); a_=0 if r<=R0+1e-6 else min(AM,math.asin(min(1,(r-R0)/RA))); e=(v[0]/max(r,1e-6),v[1]/max(r,1e-6)); nn.append((-e[0]*math.sin(a_),-e[1]*math.sin(a_),math.cos(a_)))
    me.shade_smooth(); me.normals_split_custom_set_from_vertices(nn); me.materials.append(m); o=link(bpy.data.objects.new('wall',me)); return o
def banner_png():
    p=GEN+'banner.png'
    if os.path.exists(p): return p
    from PIL import Image,ImageDraw,ImageFont
    os.makedirs(GEN,exist_ok=True); W,H=8192,136; im=Image.new('RGB',(W,H),(150,16,16)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',92) if os.path.exists('/usr/share/fonts/opentype/inter/Inter-Black.otf') else ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',92)
    d.rectangle((0,0,W,9),fill=(226,170,60)); d.rectangle((0,H-9,W,H),fill=(226,170,60)); n=8
    for i in range(n):
        x=W*(i+.5)/n; d.text((x,H/2),['THE BOWL','NO BRAKES!'][i%2],font=f,anchor='mm',fill=(250,232,190))
        x=W*i/n
        for k in range(5): a=[(x+ (46 if q%2==0 else 19)*math.sin(q*math.pi/5),H/2-(46 if q%2==0 else 19)*math.cos(q*math.pi/5)) for q in range(10)]
        d.polygon(a,fill=(250,205,70))
    im.save(p); return p
def ring(r0,z0,r1,z1,m,n=192,name='ring',uv=False):
    V=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n+1) for r,z in((r0,z0),(r1,z1))]; me=bpy.data.meshes.new(name); me.from_pydata(V,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]); u=me.uv_layers.new(name='UV')
    for l,lp in zip(u.data,me.loops): i,k=divmod(lp.vertex_index,2); l.uv=(1-i/n,k)
    me.shade_smooth(); me.materials.append(m); return link(bpy.data.objects.new(name,me))
def sky(sc,stars=True,moon=None):
    """dusk: deep blue overhead, a warm band low down, stars; light comes mostly from the lamps"""
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=N.new('ShaderNodeValToRGB'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.2; mr.inputs[2].default_value=1.; L.new(s.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.10; e[0].color=(.55,.19,.13,1); e[1].position=1.; e[1].color=(.004,.008,.034,1)
    for p,q in((.24,(.42,.13,.18,1)),(.42,(.055,.038,.13,1)),(.65,(.011,.018,.068,1))): k=r.color_ramp.elements.new(p); k.color=q
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=95; L.new(c.outputs['Generated'],v.inputs['Vector']); g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=.0; g.inputs[2].default_value=.055; g.inputs[3].default_value=2.2 if stars else 0; g.inputs[4].default_value=0; L.new(v.outputs['Distance'],g.inputs[0]); h=N.new('ShaderNodeMapRange'); h.inputs[1].default_value=.25; h.inputs[2].default_value=.7; L.new(s.outputs[2],h.inputs[0]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; L.new(g.outputs[0],mm.inputs[0]); L.new(h.outputs[0],mm.inputs[1]); ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs[0].default_value=1; ad.clamp_result=False; L.new(r.outputs[0],ad.inputs[6]); L.new(mm.outputs[0],ad.inputs[7]); L.new(ad.outputs[2],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=1.
def light(kind,name,at,to,en,col,size=1.,cam=False):
    l=bpy.data.lights.new(name,kind); l.energy=en; l.color=col; o=link(bpy.data.objects.new(name,l)); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam
    if kind=='AREA': l.shape='DISK'; l.size=size
    elif kind in('POINT','SPOT'): l.shadow_soft_size=size
    return o
def arena(hole=None,crowd=True,strings=True,power=1.):
    o=wall(hole); wood=texmat('Rail','wood_floor_deck',1.6,(.75,.45,.35)); dark=mat('Under',(.05,.035,.025),.8); steel=mat('Cable',(.45,.45,.47),.35,1.); red=mat('RedPaint',(.45,.02,.02),.45); cream=mat('Cream',(.8,.68,.48),.5); gold=mat('GoldP',(.8,.48,.10),.35,.6)
    b=mat('Banner',(1,1,1),.6); t=b.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(banner_png(),check_existing=True); t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    ring(RIM+.02,ZR,RIM+.10,ZR+.86,b,name='banner'); ring(RIM+.09,ZR+.86,RIM+.24,ZR+.88,gold); ring(RIM+.24,ZR+.88,RIM+.24,ZR,dark); ring(RIM+.24,ZR+.38,12.2,ZR+.38,wood)
    # second step for the crowd, and a wall of striped canvas behind it
    ring(10.05,ZR+.38,10.05,ZR+1.0,red); ring(10.05,ZR+1.0,12.2,ZR+1.0,wood)
    V=[];F=[];mi=[];n=64
    for k in range(n+1):
        a=2*math.pi*k/n
        for r,z in((12.2,ZR-.1),(12.2,ZR+2.3),(12.45,ZR+2.55)): V.append((r*math.cos(a),r*math.sin(a),z-(.16*abs(math.sin(a*n/4)) if z>ZR+2.4 else 0)))
    for k in range(n): F+=[(3*k,3*k+3,3*k+4,3*k+1),(3*k+1,3*k+4,3*k+5,3*k+2)]; mi+=[k%2]*2
    c=mesh('canvas',V,F,None,False); c.data.materials.append(red); c.data.materials.append(cream); c.data.polygons.foreach_set('material_index',mi)
    P=[prof(12.62)]; r_,z_,_=P[0]; tube([(r_*.985*math.cos(2*math.pi*k/120),r_*.985*math.sin(2*math.pi*k/120),z_) for k in range(121)],.016,steel,6,'cable')
    if strings:   # bulbs on wires from the poles to a mast ring above the middle
        glowb=mat('Bulb',(1.,.62,.25),.3,emit=9.); V0=[];pts=[]; NB=12
        for k in range(NB):
            a=2*math.pi*(k+.5)/NB; p0=Vector((12.1*math.cos(a),12.1*math.sin(a),ZR+4.6)); tube([(p0.x,p0.y,ZR),tuple(p0)],.05,red,8,'pole'); p1=Vector((.9*math.cos(a),.9*math.sin(a),ZR+6.2)); W=[]
            for q in range(25): u=q/24; p=p0.lerp(p1,u); p.z-=1.5*4*u*(1-u)*.8; W.append(tuple(p)); pts.append(p-Vector((0,0,.07)))
            tube(W,.008,dark,5,'wire')
            a2=2*math.pi*(k+1.5)/NB; p2=Vector((12.1*math.cos(a2),12.1*math.sin(a2),ZR+4.6)); W=[]
            for q in range(15): u=q/14; p=p0.lerp(p2,u); p.z-=.9*4*u*(1-u); W.append(tuple(p)); pts.append(p-Vector((0,0,.07)))
            tube(W,.008,dark,5,'wire')
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.055); g=bpy.context.object; gv=np.array([v.co for v in g.data.vertices]); gf=np.array([p.vertices[:] for p in g.data.polygons]); bpy.data.objects.remove(g); V=np.concatenate([gv+np.array(p) for p in pts]); F=np.concatenate([gf+k*len(gv) for k in range(len(pts))]); q=mesh('bulbs',V,F,glowb); q.visible_shadow=False
    # light
    light('AREA','Key',(1.5,-1.5,ZR+7.5),(0,0,2),3900*power,(1.,.80,.56),7.); light('AREA','Rimfill',(-7,6,ZR+6),(2,-2,2),1300*power,(.45,.60,1.),5.)
    return o
def stage(sc,res,spp):
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=res; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.04; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.sample_clamp_indirect=4; cy.caustics_reflective=cy.caustics_refractive=False; cy.use_light_tree=False
    v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Punchy'; r.image_settings.file_format='PNG'; r.use_persistent_data=True
def outside(hole=None,lights=True):
    """the fairground at night: dark grass, the bowl's striped outer wall, small tents and strings of lamps"""
    g=mat('Grass',(.012,.022,.012),.95); ring(0,-.06,150,-.06,g,48,'ground'); red=mat('RedOut',(.40,.02,.02),.6); cream=mat('CreamOut',(.75,.62,.42),.6); n=96; V=[];F=[];mi=[]
    for k in range(n+1):
        a=2*math.pi*k/n
        for r,z in((12.5,-.06),(12.5,ZR+2.5)): V.append((r*math.cos(a),r*math.sin(a),z))
    for k in range(n):
        a=2*math.pi*(k+.5)/n; q=(a-(hole['th'] if hole else 9)+math.pi)%(2*math.pi)-math.pi
        if hole and abs(q)<.22: continue
        F.append((2*k,2*k+2,2*k+3,2*k+1)); mi.append(k//2%2)
    o=mesh('outer',V,F,None,False); o.data.materials.append(red); o.data.materials.append(cream); o.data.polygons.foreach_set('material_index',mi); rg=random.Random(4); pts=[]
    for i in range(16):
        a=2*math.pi*i/16+rg.uniform(-.1,.1); d=rg.uniform(26,60); R=rg.uniform(2.5,5); h=R*.9; x,y=d*math.cos(a),d*math.sin(a); t=lathe([(R,0),(R*.97,h),(R*.5,h*1.35),(.05,h*2.)],red if i%2 else cream,14,'tent',None,False); t.location=(x,y,0); t.data.materials.append(cream if i%2 else red); t.data.polygons.foreach_set('material_index',[p.index%14%2 for p in t.data.polygons]); pts+=[Vector((x+R*math.cos(q),y+R*math.sin(q),h+.1)) for q in np.linspace(0,6.28,16)]
    for i in range(170): a=rg.uniform(0,6.3); d=rg.uniform(16,95); pts.append(Vector((d*math.cos(a),d*math.sin(a),rg.uniform(1.5,3.5))))
    pts+=[Vector((12.6*math.cos(q),12.6*math.sin(q),ZR+2.6)) for q in np.linspace(0,6.2,70)]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.10); s=bpy.context.object; gv=np.array([v.co for v in s.data.vertices]); gf=np.array([p.vertices[:] for p in s.data.polygons]); bpy.data.objects.remove(s); mesh('lamps',np.concatenate([gv+np.array(p) for p in pts]),np.concatenate([gf+k*len(gv) for k in range(len(pts))]),mat('LampOut',(1.,.6,.25),.3,emit=14)).visible_shadow=False
def patch(fr,t0,fps=24,H=HOLE,seed=5):
    """the boards that fill the hole, until t0"""
    m=mat('Board',(.55,.30,.14),.55); rg=random.Random(seed); L=[]; old=[o for o in bpy.data.objects if o.type=='MESH' and o.data.name.startswith('wall')]; whole=wall(None)
    def on(o,f,v): o.hide_render=not v; o.keyframe_insert('hide_render',frame=f)
    for f in fr:                     # until t0 the wall is simply whole
        gone=(f-1)/fps>=t0-1e-6; on(whole,f,not gone); [on(o,f,gone) for o in old]
    for i in range(-14,14):
        th=H['th']+(i+.5)*2*math.pi/NP; s=H['s0']-.1
        while s<H['s1']+.4:
            q=rg.uniform(.6,1.5); o=boxes([((-q/2,-.105,-.03),(q/2,.105,0))],m,'board'); M=surf(th,s+q/2); M0=M.copy(); s+=q; v=Vector((-rg.uniform(3,13),rg.gauss(0,2.4)+i*.12,rg.uniform(.5,7))); ax=Vector((rg.gauss(0,1),rg.gauss(0,1),rg.gauss(0,1))).normalized(); w=rg.uniform(3,13); o.rotation_mode='QUATERNION'
            for f in fr:
                t=max(0,(f-1)/fps-t0-rg.uniform(0,.0)); p=M0.translation+v*t+Vector((0,0,-4.9*t*t)); p.z=max(p.z,.05); R=(Matrix.Rotation(w*t if p.z>.06 else w*.8,4,ax)@M0); R.translation=p; l,qq,_=R.decompose(); o.location=l; o.rotation_quaternion=qq; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); on(o,f,(f-1)/fps>=t0-1e-6)
