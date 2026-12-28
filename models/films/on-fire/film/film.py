# Mr. Finley: Final Form. scenes and shots. Fire and smoke are added afterwards by fx.py from the anchors saved here.
import os
if os.environ.get('NOTEX'):      # textures already painted: workers must not rewrite them while others read
    from PIL import Image as _I;_I.Image.save=lambda *a,**k:None
exec(open('~/w/base.py').read())
OFFICE=list(bpy.context.scene.objects)
EXPO=.35
for o in FN.objs.values():o.pass_index=1
for o in FN.fh.all:o.pass_index=1
# ---- burning look: ember light in the grooves between the scales, darker skin, glowing eyes
def burnable():
    m=FN.fh.skin;nt=m.node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
    k=nt.nodes.new('ShaderNodeValue');k.outputs[0].default_value=0
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[7].default_value=(.42,.27,.24,1);nt.links.new(k.outputs[0],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],b.inputs['Base Color'])
    t=[n for n in nt.nodes if n.type=='TEX_IMAGE' and 'fishb' in n.image.name][0];r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.50;r.inputs[2].default_value=.22;r.inputs[3].default_value=0;r.inputs[4].default_value=3.2;nt.links.new(t.outputs[0],r.inputs[0])
    q=nt.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';nt.links.new(r.outputs[0],q.inputs[0]);nt.links.new(k.outputs[0],q.inputs[1]);nt.links.new(q.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.22,.02,1)
    f=bpy.data.materials['fin'].node_tree.nodes['Principled BSDF'];e=bpy.data.materials['fisheye'].node_tree.nodes['Principled BSDF'];rl_=e.inputs['Base Color'].links[0];bpy.data.materials['fisheye'].node_tree.links.new(rl_.from_socket,e.inputs['Emission Color']);f.inputs['Emission Color'].default_value=(1,.18,.02,1)
    def go(v):k.outputs[0].default_value=v;f.inputs['Emission Strength'].default_value=.35*v;e.inputs['Emission Strength'].default_value=.55*v
    return go
BURN=burnable()
# ---- cigarettes
pap=mat('cigp',color=(.80,.78,.73),rough=.8);filt=noise_mat('cigf',(.62,.36,.13),(.50,.27,.09),300,.8,.1);ashm=noise_mat('ash',(.10,.095,.09),(.26,.25,.24),260,.95,.6);emb=emis(mat('ember',color=(.1,.02,.01),rough=.9),(1,.27,.018),.9);CR=.0053
class Cig:
    def __init__(s):
        s.f=cyl('cf',CR*1.02,0,.026,0,0,filt,14);s.p=cyl('cp',CR,0,1,0,0,pap,14);s.e=cyl('ce',CR*1.0,0,.0045,0,0,emb,14,CR*.93);s.a=cyl('ca',CR*.94,0,.011,0,0,ashm,12,CR*.55);s.ob=[s.f,s.p,s.e,s.a];s.off()
    def off(s):
        for o in s.ob:o.hide_render=True
    def at(s,base,axis,L=.086,ash=1,lit=True,el=1.3):
        q=Matrix.Translation(Vector(base))@Vector(axis).normalized().to_track_quat('Z','Y').to_matrix().to_4x4();T=lambda z:q@Matrix.Translation((0,0,z))
        L=max(L,.030);s.f.matrix_world=q;s.p.matrix_world=T(.026)@Matrix.Diagonal((1,1,L-.026,1));s.e.matrix_world=T(L)@Matrix.Diagonal((1.04,1.04,el,1));s.a.matrix_world=T(L+.0045*el)@Matrix.Diagonal((1,1,max(.05,ash),1))
        s.f.hide_render=s.p.hide_render=False;s.e.hide_render=not lit;s.a.hide_render=not lit or ash<=0;s.tip=q@Vector((0,0,L+.012*ash))
CG=[Cig() for _ in range(19)]
# ashtray with a heap of butts
AT=Vector((-.27,-.70,.752));gm=mat('tray',color=(.10,.13,.15),rough=.15,coat=.8);TRAY=[];n=36;vs=[]
for r_,z in((.052,0),(.074,.026),(.069,.027),(.050,.007)):vs+=[(AT.x+r_*math.cos(2*math.pi*i/n),AT.y+r_*math.sin(2*math.pi*i/n),AT.z+z) for i in range(n)]
TRAY.append(new('tray',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(range(3*n,4*n))],gm,True))
rb=random.Random(8)
def butt(M_,L):
    for src,m2 in((CG[0].f,Matrix.Identity(4)),(CG[0].p,Matrix.Translation((0,0,.026))@Matrix.Diagonal((1,1,L,1))),(CG[0].a,Matrix.Translation((0,0,.026+L))@Matrix.Diagonal((1.05,1.05,.45,1)))):
        o=bpy.data.objects.new('butt',src.data);sc().objects.link(o);o.matrix_world=M_@m2;TRAY.append(o)
for i in range(46):
    h=i/46;r_=.050*(1-h)**.6*rb.uniform(.3,1);a=rb.uniform(0,6.28);d=Vector((math.cos(rb.uniform(0,6.28)),math.sin(rb.uniform(0,6.28)),rb.uniform(-.15,.35)))
    butt(Matrix.Translation(AT+Vector((r_*math.cos(a),r_*math.sin(a),.012+.050*h)))@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Translation((0,0,-.02)),rb.uniform(.004,.016))
for i in range(5):a=rb.uniform(-.6,2.2);butt(Matrix.Translation(AT+Vector((.105*math.cos(a+3),.10*math.sin(a+3),.0055)))@Matrix.Rotation(rb.uniform(0,6.28),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((0,0,-.02)),rb.uniform(.004,.016))
# lighter
LI=bpy.data.objects.new('lighter',None);sc().objects.link(LI);lib=[box('lb',-.0125,.0125,-.006,.006,0,.052,mat('lbm',color=(.55,.06,.03),rough=.2,coat=.7),.003),box('lt',-.012,.012,-.0055,.0055,.052,.064,G.steel,.001)]
w_=cyl('lw',.0052,-.004,.004,0,0,G.dark,16);w_.rotation_euler=(math.pi/2,0,0);w_.location=(.004,0,.066);lib.append(w_)
for o in lib:o.parent=LI
# no smoking sign
def nosmoke():
    im=Image.new('RGB',(1200,900),(238,236,228));d=ImageDraw.Draw(im);d.rectangle((14,14,1185,885),outline=(180,34,20),width=16);c=(600,350)
    d.rectangle((370,325,745,385),fill=(30,30,32));d.rectangle((755,325,790,385),fill=(200,80,20));x=770
    for k in range(2):d.line([(x+k*34+16*math.sin(i/9),310-i*2) for i in range(60)],fill=(120,120,124),width=12)
    d.ellipse((c[0]-270,c[1]-270,c[0]+270,c[1]+270),outline=(190,30,18),width=52);d.line((c[0]-180,c[1]-180,c[0]+180,c[1]+180),fill=(190,30,18),width=52);d.text((600,765),'NO SMOKING',font=font(150),fill=(30,30,32),anchor='mm');im.save(TX+'nosmoke.png')
nosmoke();nsm=mat('nosmoke',TX+'nosmoke.png',rough=.6);SG_=quad('nosign',[(-.18,-.135,0),(.18,-.135,0),(.18,.135,0),(-.18,.135,0)],nsm);SGB=quad('nosignb',[(-.18,-.135,-.002),(-.18,.135,-.002),(.18,.135,-.002),(.18,-.135,-.002)],mat('sb',color=(.6,.58,.54),rough=.8))
# burning copy of the contract
def burnpaper():
    m=mat('bcon',TX+'contract.png',rough=.75);nt=m.node_tree;b=nt.nodes['Principled BSDF'];c=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5
    d=nt.nodes.new('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=(-.10,-.02,0);nt.links.new(c.outputs['Object'],d.inputs[0]);nt.links.new(c.outputs['Object'],n.inputs['Vector'])
    a=nt.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.13;nt.links.new(n.outputs['Fac'],a.inputs[0]);nt.links.new(d.outputs['Value'],a.inputs[2])
    k=nt.nodes.new('ShaderNodeValue');s=nt.nodes.new('ShaderNodeMath');s.operation='SUBTRACT';nt.links.new(a.outputs[0],s.inputs[0]);nt.links.new(k.outputs[0],s.inputs[1])
    g=nt.nodes.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=0;nt.links.new(s.outputs[0],g.inputs[0]);nt.links.new(g.outputs[0],b.inputs['Alpha'])
    r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.012;r.inputs[2].default_value=.0;r.inputs[3].default_value=0;r.inputs[4].default_value=14;nt.links.new(s.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.24,.03,1)
    y=nt.nodes.new('ShaderNodeMapRange');y.inputs[1].default_value=.004;y.inputs[2].default_value=.055;nt.links.new(s.outputs[0],y.inputs[0]);x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;src=b.inputs['Base Color'].links[0].from_socket;q=nt.nodes.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.02,.012,.01,1);q.color_ramp.elements[1].color=(1,1,1,1);nt.links.new(y.outputs[0],q.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(q.outputs[0],x.inputs[7]);nt.links.new(x.outputs[2],b.inputs['Base Color'])
    o=quad('bcon',[(-.1125,-.159,0),(.1125,-.159,0),(.1125,.159,0),(-.1125,.159,0)],m)
    def go(v):k.outputs[0].default_value=v
    return o,go
BC,BCK=burnpaper()
# hole burnt into the desk contract by signing with a cigarette
SC=[]
for i in range(14):
    u=i/13;x=sx(.46+.26*u);y=SY+.012+.010*math.sin(u*17);o=blob('sc',mat('scorch',color=(.035,.018,.010),rough=.95),50+i,.0042);o.location=(x,y,.7519);SC.append(o)
# extinguisher (nozzle along +Y of its own frame)
EX=bpy.data.objects.new('ext',None);sc().objects.link(EX);red=mat('exred',color=(.55,.03,.018),rough=.25,coat=.7)
def lathe0(name,pr,m,n=36):
    vs=[(r_*math.cos(2*math.pi*i/n),r_*math.sin(2*math.pi*i/n),z) for r_,z in pr for i in range(n)];o=new(name,vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],m,True);o.parent=EX;return o
exo=[lathe0('exb',[(0,0),(.066,.0),(.07,.01),(.07,.33),(.060,.365),(.030,.39),(.022,.40),(.022,.42),(0,.42)],red),lathe0('exl',[(.0705,.12),(.0708,.121),(.0708,.26),(.0705,.261)],mat('exlab',color=(.75,.73,.68),rough=.5))]
for q in((-.012,.012,-.10,.03,.42,.436,G.dark),(-.010,.010,-.10,.02,.452,.464,G.dark)):o=box('exh',*q,.003);o.parent=EX;exo.append(o)
hc=bpy.data.curves.new('hose','CURVE');hc.dimensions='3D';hc.bevel_depth=.009;hs=hc.splines.new('BEZIER');hs.bezier_points.add(1);HO=bpy.data.objects.new('hose',hc);hc.materials.append(G.dark);sc().objects.link(HO);NZ=cyl('noz',.011,0,.13,0,0,G.dark,18,.024);EXA=exo+[HO,NZ]
MM=box('mallow',-.019,.019,-.019,.019,-.017,.017,noise_mat('mm',(.62,.44,.24),(.26,.11,.03),24,.8,.2,.40,.66),.009);MM.modifiers['b'].segments=4
# fire light
def plight(n,e,r):l=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));sc().objects.link(l);l.data.energy=e;l.data.shadow_soft_size=r;l.data.color=(1,.42,.11);l.visible_camera=False;return l
FL_=[plight('fl%d'%i,0,r) for i,r in enumerate((.14,.10,.10,.05))]
LAMPS={o.name:(o,o.data.energy) for o in OFFICE if o.type=='LIGHT' and o.name!='upl'}
# ---- the roof
def roof():
    n0=set(bpy.context.scene.objects);con=noise_mat('rfc',(.30,.28,.25),(.37,.35,.32),3,.95,.3);grav=noise_mat('grav',(.19,.18,.165),(.29,.275,.25),45,1,1);cap=mat('cap',color=(.46,.44,.41),rough=.7);met=noise_mat('rmet',(.36,.37,.37),(.42,.43,.43),6,.5,.05);dk=mat('rdk',color=(.05,.05,.055),rough=.6)
    quad('rf',[(-3,-9,0),(9,-9,0),(9,9,0),(-3,9,0)],grav);box('pa',-1.25,-1.0,-9,9,0,.86,con);box('pc',-1.30,-.95,-9,9,.86,.92,cap,.01);box('pb',9,9.2,-9,9,0,.9,con);box('pd',-1.25,9,8.8,9,0,.9,con);box('pe',-1.25,9,-9,-8.8,0,.9,con)
    box('hut',4.6,7.6,.6,4.0,0,2.7,con,.01);box('hutr',4.5,7.7,.5,4.1,2.7,2.82,cap,.01);box('door',4.56,4.61,1.4,2.35,0,2.1,mat('rdoor',color=(.16,.22,.24),rough=.5),.005);box('dk',4.52,4.57,2.2,2.25,.95,1.08,met)
    q=quad('rs',[(4.55,.98+.36,1.35),(4.55,.62,1.35),(4.55,.62,1.89),(4.55,.98+.36,1.89)],nsm)
    for x,y,w in((3.4,-3.6,1.1),(5.8,-3.2,1.3)):
        box('ac',x-w/2,x+w/2,y-.5,y+.5,.15,1.15,met,.02)
        for k in range(9):box('al',x-w/2+.06,x+w/2-.06,y+.50,y+.512,.27+k*.09,.31+k*.09,dk)
        cyl('af',.36,1.15,1.20,x,y,dk,32)
    cyl('vp',.09,0,1.5,2.6,3.6,met,20);cyl('vc',.15,1.5,1.62,2.6,3.6,met,20)
    # bin with sand for cigarettes
    cyl('rb',.15,0,.72,-.60,-1.25,dk,28);cyl('rbs',.135,.715,.725,-.60,-1.25,noise_mat('sand',(.45,.36,.24),(.5,.42,.3),90,1,.6),28)
    r=random.Random(5);vs=[];fs=[];mi=[];wl=[emis(noise_mat('tw%d'%i,c,tuple(v*1.12 for v in c),.3,.9,.05),c,.03) for i,c in enumerate([(.34,.27,.22),(.27,.25,.25),(.38,.33,.27),(.24,.20,.19)])];gls=mat('twg',color=(.045,.055,.07),rough=.12,coat=.5);lit=emis(mat('twl',color=(.3,.2,.1)),(1,.58,.22),2.2)
    def bx(x0,x1,y0,y1,z0,z1,m):
        b=len(vs);vs.extend([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
        for q in [(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]:fs.append([b+i for i in q]);mi.append(m)
    def tower(x,y,w,d,h):
        k=r.randrange(4);bx(x-w/2,x+w/2,y-d/2,y+d/2,-30,h,k);bx(x-w/4,x+w/8,y-d/4,y+d/5,h,h+r.uniform(1,3),(k+1)%4);nz=int((h+16)/3.1);sgn=-1 if x>0 else 1;xf=x+sgn*w/2
        for j in range(nz):
            z=h-2.6-j*3.1
            for i in range(int(d/2.4)):
                yy=y-d/2+1.0+i*2.4;bx(min(xf,xf+sgn*.06),max(xf,xf+sgn*.06),yy,yy+1.35,z,z+1.7,5 if r.random()<.10 else 4)
            sy=-1 if y>0 else 1;yf=y+sy*d/2
            for i in range(int(w/2.4)):xx=x-w/2+1+i*2.4;bx(xx,xx+1.35,min(yf,yf+sy*.06),max(yf,yf+sy*.06),z,z+1.7,5 if r.random()<.10 else 4)
    for row,(dx,n_,hm) in enumerate(((26,9,-3),(46,11,5),(75,13,13))):
        for s_ in(-1,1):
            for i in range(n_):
                y=(i-(n_-1)/2)*13+r.uniform(-2,2)
                if s_<0 and abs(y+dx*.0-(-.0)*dx)<5+row*2.5 and row>=0:h=-7+row*1.5
                else:h=hm+r.uniform(-6,9)
                tower(s_*(dx+r.uniform(-3,3)),y,r.uniform(8,12),r.uniform(8,12),h)
    o=new('city',vs,fs,None)
    for m in wl+[gls,lit]:o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index',mi);l=bpy.data.objects.new('rfill',bpy.data.lights.new('rfill','AREA'));sc().objects.link(l);l.data.size=5;l.data.energy=45;l.data.color=(.65,.78,1);l.location=(3.0,-4.5,4.5);l.rotation_euler=Vector((-3,4.2,-3.6)).to_track_quat('-Z','Y').to_euler();l.visible_camera=False
    return [o for o in bpy.context.scene.objects if o not in n0]
PROPS=[o for o in bpy.context.scene.objects if o not in OFFICE]
ROOF=roof()
def sky():
    nt=bpy.context.scene.world.node_tree;L=nt.links.new;N_=nt.nodes.new;bg=nt.nodes['Background'];o=[n for n in nt.nodes if n.type=='OUTPUT_WORLD'][0];c=N_('ShaderNodeTexCoord');s=N_('ShaderNodeSeparateXYZ');L(c.outputs['Generated'],s.inputs[0])
    r=N_('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.62,.24,.11,1);e[1].position=1;e[1].color=(.030,.055,.13,1)
    for p,q in((.08,(.50,.21,.13)),(.22,(.24,.16,.18)),(.45,(.075,.095,.18))):x=e.new(p);x.color=(*q,1)
    L(s.outputs['Z'],r.inputs[0]);d=N_('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';d.inputs[1].default_value=tuple(Vector((-1,-.22,.16)).normalized());L(c.outputs['Generated'],d.inputs[0]);m=N_('ShaderNodeMapRange');m.interpolation_type='SMOOTHERSTEP';m.inputs[1].default_value=.70;m.inputs[2].default_value=1.0;L(d.outputs['Value'],m.inputs[0])
    a=N_('ShaderNodeMix');a.data_type='RGBA';a.blend_type='ADD';a.inputs[7].default_value=(1.1,.42,.10,1);L(m.outputs[0],a.inputs[0]);L(r.outputs[0],a.inputs[6]);b2=N_('ShaderNodeBackground');L(a.outputs[2],b2.inputs[0]);x=N_('ShaderNodeMixShader');L(bg.outputs[0],x.inputs[1]);L(b2.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);return x.inputs[0],b2.inputs[1]
SKY,SKS=sky();SKS.default_value=1.0
KIT=Actor('kit',dict(gender=0,age=.52,muscle=.5,weight=.5,race=dict(caucasian=.35,african=.15,asian=.5)),items={'female_casualsuit01':dict(rough=.85,tex=grayt('female_casualsuit01.jpg',(1.0,.93,.82))),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'ponytail01':dict(tint=(.55,.36,.25),rough=.45),'shoes02':dict(rough=.4)},skin='skin_young_caucasian_female.jpg' if os.path.exists(A+'textures/skin_young_caucasian_female.jpg') else 'skin_middleage_african_female.jpg').init()
KITO=list(KIT.objs.values())
SUN=bpy.data.objects['sun']
# ---- anchors for the effects pass
FXL=[]
def fx(kind,p,s=1,d=None,**k):FXL.append((kind,Vector(p),s,None if d is None else Vector(d),k))
def start(roofm=False,fire=0,dim=1,**k):
    FXL.clear();FN.fk=fire
    for o in OFFICE:o.hide_render=False
    base(**k);G.mug
    for o in CUP:o.hide_render=True
    for c in CG:c.off()
    for o in lib+[SG_,SGB,BC,MM]+EXA+SC:o.hide_render=True
    for o in TRAY:o.hide_render=False
    for o,e in LAMPS.values():o.data.energy=e*(1 if o.name=='sun' else .62+.38*dim if o.name.startswith('win') else dim)
    for o in ROOF:o.hide_render=not roofm
    KIT.show(False);SUN.data.energy=11;SUN.data.color=(1,.72,.46)
    if roofm:
        for o in OFFICE+TRAY:o.hide_render=True
        SUN.hide_render=False;SUN.data.energy=3.6;SUN.data.color=(1,.46,.20);FN.show(True)
    BURN(min(1,fire));SKY.default_value=float(roofm);wt_=bpy.context.scene.world.node_tree;wo_=[n for n in wt_.nodes if n.type=='OUTPUT_WORLD'][0].inputs[0];src_=(SKY.node.outputs[0] if roofm else wt_.nodes['Background'].outputs[0])
    if wo_.links[0].from_node!=src_.node:wt_.links.new(src_,wo_)
def firelight(t,k,g=1):
    H=FN.fh.H;f=lambda s:1+.22*math.sin(t*17+s)+.16*math.sin(t*29.3+2.1*s)+.10*math.sin(t*47+s*3.3)
    for l,p,e,s in zip(FL_,((0,.10,.50),(.30,-.16,.20),(-.30,-.16,.20)),(15,4.5,4.5),(0,2,4)):l.location=H@Vector(p);l.data.energy=e*k*g*f(s);l.hide_render=k<=0
def gill(g):return FN.fh.H@Vector(surf(np.array(.56),np.array(.0 if g>0 else math.pi)).tolist())
def gills(s,puffv=1):
    R3=FN.fh.H.to_3x3()
    for g in(1,-1):fx('gill',gill(g),s,R3@Vector((g*.9,.75,.05)),v=puffv)
def mouthdir():return (FN.fh.H.to_3x3()@Vector((0,-1,-.16))).normalized()
def mcig(i=0,L=.086,ash=1,smoke=1,off=(0,0),sp=0,sz=0,**k):
    """cigarette between the lips"""
    H=FN.fh.H;R3=H.to_3x3();p=H@Vector((off[0],-.247,.148+off[1]));CG[i].at(p,R3@Vector((sp,-1,-.16+sz)),L,ash,**k)
    if smoke and k.get('lit',True):fx('smoke',CG[i].tip,smoke)
    return CG[i]
def hcig(i,k,g,ax,L=.086,smoke=1):
    """cigarette in a hand whose pinch point is g"""
    a=Vector(ax).normalized();CG[i].at(Vector(g)-a*.018,a,L);
    if smoke:fx('smoke',CG[i].tip,smoke)
def ash(t,a,b,r=(1,0)):return r[0]+(r[1]-r[0])*ss(a,b,t)
def lefty():FN.hand('l',(.17,-.47,.80),d=(-.5,-1,-.1),curl=14)
def burning(t,k=1,g=1):
    firelight(t,k,g);fx('fire',FN.fh.H@Vector((0,0,.15)),k)
def after(t,**k):
    start(fire=1,dim=.42,tile=True,mins=20,**k)
# ================= shots
def sheets(t,n=9,x=0,y=-.6,z=.8,seed=4):
    q=random.Random(seed)
    for o in G.sheets[:n]:
        a,b,c,ph=q.uniform(-.9,.9),q.uniform(-.8,.2),q.uniform(1.4,3.0),q.uniform(0,6)
        if t<=0:continue
        dr=1-math.exp(-2.2*t);zz=z+c*dr*.62-.42*t*t*.8;o.hide_render=False;zz=max(zz,.76 if abs(a*dr)<.8 else .01)
        o.location=(x+a*dr+.12*math.sin(t*3+ph),y+b*dr+.08*math.cos(t*2.6+ph),zz);o.rotation_euler=(.7*math.sin(t*4+ph),.6*math.cos(t*3.4+ph),ph+t*1.5)
def s_wide(t):
    start(cup=0);d=fin(t,look=(24*ss(.55,1.0,t),2),hands=False);lefty();g=FN.hold('r',(-.17,-.44,1.02),d=(.3,-.6,.55),tw=40,curl=28,thumb=14,pole=(-1,.4,-.6));d();hcig(1,'r',g,(.15,-.55,.75));mcig()
    dave(t);boss(t,say='b1',off=.85,look=(4,14),arms='clasp',browInnerUp=.1);gills(.7+.6*math.sin(t*2.4))
    cam((-1.40+.12*t,-2.95+.05*t,1.50),(.40,0,1.04),28,focus=FACE,fs=4,t=t)
def s_f1(t):
    start(cup=0);d=fin(t,look=(20,3),say='f1',off=.95,puff=.8*ss(.1,.7,t));d();dave(t);mcig();pf=ss(.85,1.0,t)*(1-ss(2.3,2.6,t));gills(.25+2.6*pf,1+1.2*pf)
    cam((.66-.03*t,-1.42,1.36),(.02,-.10,1.25),50,focus=(0,-.25,1.27),fs=2.8,t=t)
def s_sign(t):
    start(cup=0);d=fin(t,lean=14,look=(-6,32),hands=False);lefty();u=ss(.25,1.35,t);p=Vector((sx(.46+.26*u),SY+.012+.010*math.sin(u*17),.7525))+Vector((-.01,.03,.05))*(1-ss(0,.25,t))+Vector((-.01,.02,.05))*ss(1.4,1.7,t);a=Vector(AX).normalized();a.z*=.85;a.normalize()
    g=FN.hold('r',p+a*.066,d=(.42,-.78,-.30),tw=55,curl=30,thumb=20,pole=(-1,.5,-.2));CG[1].at(p+a*.098,-a,.086,.2);fx('smoke',p+Vector((0,0,.004)),1.7)
    for i,o in enumerate(SC):o.hide_render=u<(i+.5)/14
    d();mcig();dave(t);cam((.27-.02*t,-1.00,1.07),(-.02,-.53,.78),54,focus=(sx(.6),SY,.77),fs=4,t=t)
def s_three(t):
    start(cup=0);d=fin(t,lean=4,look=(0,3),hands=False,puff=.7)
    cyc=math.sin(t*3.2)
    for k,g in(('r',-1),('l',1)):
        p=FN.hold(k,(.27*g,-.36,1.17+.012*cyc*g),d=(-.25*g,-.45,.75),tw=30*-g,curl=26,thumb=14,pole=(g,.4,-.7));hcig(3 if g<0 else 4,k,p,(.35*g,-.55,.6))
    d();dave(t)
    for i in range(3):mcig(i,L=.086-.012*i,off=((i-1)*.0125,0),sp=(i-1)*.22)
    gills(1.4+.9*cyc,1.3);cam((.0,-1.62+.05*t,1.30),(.0,-.1,1.22),50,focus=(0,-.3,1.25),fs=3.2,t=t)
def s_cool(t):
    start(cup=0);wx,wy=G.cool;FN.put(wx+.0,wy+.80,0,z=1.42-FN.pz*.2,pitch=72,lean=22,look=(0,20),legs=(-10,14))
    q=FN.arm.matrix_world.copy();FN.apply();n=q@(FN.pos('neck_01'));dv=Vector((wx,wy+.115,1.475))-n;FN.arm.matrix_world=Matrix.Translation(dv)@q;FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    for k,g in(('l',1),('r',-1)):FN.hand(k,(wx+.200*g,wy+.09,1.36),d=(-.15*g,-.75,-.6),curl=26,pole=(g,.4,.6))
    FN.done(t,gaze=(0,14*math.sin(t*1.5)),flare=-.7);L=FN.lip();a=Vector((.45,-.80,-.30+.06*math.sin(t*2))).normalized();CG[0].at(L-a*.012,a,.125,.3)
    for i,(o,x,y,ph,v) in enumerate(BUB[:9]):
        f=((t*v*.8+ph)%1);o.hide_render=False;kx=min(1,f*3.5);o.location=CG[0].tip+Vector((x*.6*kx+.005*math.sin(t*9+i),y*.5*kx+.004*math.cos(t*8+i),f*(1.385-CG[0].tip.z)));o.hide_render|=o.location.z>1.385
    fx('smoke',(wx+.03,wy-.04,1.47),2.2);fx('smoke',(wx-.06,wy-.02,1.47),1.6)
    DA.put(wx-.16,wy-.64,168,look=(0,16-16*ss(.7,1.1,t)));DA.sides();gg=DA.hold('r',(wx+.09,wy-.30,.90),d=(-.25,.95,.05),curl=34,thumb=16,pole=(1,-.3,-.6));CP.hide_render=False;CP.location=gg+Vector((-.022,.0,-.045))
    DA.apply(talkface(None,t,0,2.0,browInnerUp=.2));cam((wx+1.75-.05*t,wy-.90+.04*t,1.42),(wx,wy-.06,1.24),44,focus=(wx+.05,wy-.02,1.3),fs=4,t=t)
def s_d1(t):
    start(cup=0,fin=False);u=math.sin(t*8)*ss(0,.3,t);DA.put(2.45,.20,sit=True,lean=3,look=(-26,2));DA.fold(j=0);DA.hand('r',(2.20+.05*u,-.20,1.30),d=(.15+.5*u,-.35,.9),curl=8,tw=20,pole=(-1,.3,-.8));DA.apply(talkface('d1',t,.35,1.0,browInnerUp=.5,eyeSquint=.5,mouthFrown=.25))
    fx('haze',(1.75,-.25,1.05),1.6,(1,0,.12));cam((1.92,-1.12+.03*t,1.36),(2.45,.05,1.25),55,focus=(2.45,-.05,1.27),fs=2.6,t=t)
def s_f2(t):
    start(cup=0);c=[2.15,2.42];hk=sum(math.exp(-((t-x-.05)/.07)**2) for x in c);d=fin(t,lean=6+7*hk,look=(24-10*ss(1.9,2.1,t),3+10*hk),say='f2',off=.3,open=.75*hk+.8*ss(2.72,2.80,t)*(1-ss(3.0,3.2,t)),puff=.5*hk,flare=.5*ss(2.7,2.8,t)*(1-ss(3.0,3.3,t)),gaze=(0,0));d();dave(t,look=(-30,2),typing=False,browInnerUp=.7*ss(2.8,3,t));DA.show(True)
    if t<2.05:mcig()
    else:
        q=t-2.05;H=FN.fh.H;CG[0].at(H@Vector((0,-.25,.145))+Vector((.2*q,-.5*q,.3*q-4.9*q*q)),(.3,-1,1-9*q))
    gills(.4+2.5*hk,1+hk)
    if 2.74<t<2.98:fx('burp',FN.lip(),1,mouthdir())
    FL_[3].hide_render=not 2.74<t<3.15;FL_[3].location=FN.lip()+mouthdir()*.18;FL_[3].data.energy=22*math.exp(-max(0,t-2.85)*9)
    cam((.70-.03*t,-1.62,1.34),(.10,-.16,1.23),44,focus=(0,-.25,1.27),fs=3.2,t=t)
def s_b2(t):
    start(cup=0,fin=False);BO.show(True);dn=ss(.0,.35,t);BO.put(1.0,-.45,-62,look=(4,10),lean=3);c=Vector((.74,-.76,1.27-.10*(1-dn)));n=Vector((-.80,-.95,.22)).normalized();rt=Vector((0,0,1)).cross(n).normalized();up=n.cross(rt)
    for k,g in(('r',-1),('l',1)):BO.reach(k,BO.inv@(c+rt*(.170*g)-up*.055-n*.075),pole=((1 if k=='l' else -1),.5,-.8),hand=BO.ri@(up*.9-rt*.30*g-n*.12));BO.curl(k,6)
    BO.apply(talkface('b2',t,.45,.2,browDown=.2));SG_.hide_render=SGB.hide_render=False;SG_.matrix_world=SGB.matrix_world=Matrix.Translation(c)@Matrix((rt,up,n)).transposed().to_4x4()
    DA.put(2.45,.20,sit=True,lean=3,look=(-30,-4));DA.fold();DA.apply(talkface(None,t,0,1));fx('haze',(-.1,-.9,.95),.7,(1,.1,.3));cam((-.12+.03*t,-1.70,1.42),(1.02,-.36,1.36),42,focus=(.85,-.6,1.4),fs=3.6,t=t)
def bunch(L,smoke=0,lit=True,n=19,ashv=.6,el=1.3):
    k=0
    for ring_,m,r in((0,1,0),(1,6,.0115),(2,12,.0225)):
        for j in range(m):
            if k<n:a=2*math.pi*j/m+.2*ring_;x,z=r*math.cos(a),r*.80*math.sin(a);mcig(k,L=L+.004*math.sin(k*2.3),ash=ashv,smoke=smoke,off=(x,z),sp=x*13,sz=z*13,lit=lit,el=el);k+=1
def s_f3(t):
    start(cup=0);d=fin(t,look=(22-16*ss(1.35,1.6,t),3+8*ss(1.35,1.6,t)),say='f3',off=.2);d();dave(t,look=(-30,2));cam((.60-.02*t,-1.52,1.33),(.04,-.12,1.22),48,focus=(0,-.25,1.27),fs=2.8,t=t);gills(.3)
def lighter(p,lit,yaw=0):
    LI.matrix_world=Matrix.Translation(Vector(p)-Vector((0,0,.064)))@Matrix.Rotation(yaw,4,'Z')
    for o in lib:o.hide_render=False
    if lit:fx('lflame',Vector(p)+Vector((-.002,0,.004)),1)
    FL_[3].hide_render=not lit;FL_[3].location=Vector(p)+Vector((0,-.01,.03));FL_[3].data.energy=.9
def s_stuff(t):
    start(cup=0);lt=1.35;d=fin(t,lean=4,look=(0,2),hands=False,open=.55,gaze=(0,-6));lefty();FN.apply();FN.fh.pose(open=.55,t=t);tip=FN.fh.H@Vector((0,-.345,.10));u=ss(.25,.75,t)*(1-ss(2.05,2.4,t));p=tip+Vector((-.005,0,-.012))+Vector((-.14,-.02,-.22))*(1-u)
    g=FN.hold('r',p+Vector((0,.004,-.045)),d=(.75,-.45,.35),tw=30,curl=38,thumb=26,pole=(-1,.2,-.8));lighter(g+Vector((0,-.004,.045)),t>lt);d();bunch(.086,smoke=.35 if t>1.75 else 0,lit=t>1.7,ashv=.2);dave(t,look=(-30,2))
    for x in(.82,1.08):
        if x<t<x+.06:fx('spark',p,1)
    cam((-.44+.03*t,-1.02,1.30),(-.01,-.36,1.27),62,focus=(-.01,-.36,1.27),fs=4.5,t=t)
def s_inhale(t):
    start(cup=0);u=np.clip((t-.25)/1.25,0,1)**1.4;d=fin(t,lean=4-4*u,look=(0,2-6*u),open=.55,flare=.9*u,gaze=(0,4*u));d();bunch(.086-.056*u,smoke=.25*(1-u),ashv=0,el=1.3+2.6*ss(.2,.5,t));emb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.9+.8*ss(.2,.5,t)
    for c in CG:fx('glow',c.tip,.35+1.0*ss(.2,.5,t))
    FL_[3].hide_render=False;FL_[3].location=FN.lip()+mouthdir()*(.10-.05*u);FL_[3].data.energy=2.2*ss(.2,.5,t);dave(t,look=(-30,2));cam((.40-.02*t,-.92+.05*t,1.29),(.0,-.26,1.28),62,focus=(.02,-.34,1.28),fs=4,t=t)
def crowd(t,look=0,**f):
    dave(t,look=(-34,2+look),typing=False,browInnerUp=.4,**f);boss(t,look=(4,12+look),arms='clasp')
WC=lambda t:cam((-1.10+.05*t,-2.75+.06*t,1.45),(.42,-.1,1.17),30,focus=(0,-.2,1.3),fs=4,t=t)
def s_huh(t):
    start(cup=0);d=fin(t,look=(0,4+8*ss(1.1,1.4,t)),say='f4',off=1.15,flare=.5*(1-ss(0,.6,t)),open=.3*(1-ss(.3,.7,t)));d();bunch(.030,lit=False);crowd(t);WC(t);fx('smoke',FN.arm.matrix_world@(FN.head['neck_01']+Vector((.05,-.06,0))),1.6)
IG=.30
def s_ignite(t):
    k=ss(IG,IG+.12,t);start(cup=0,fire=ss(IG,1.2,t),dim=1-.58*ss(IG,IG+.1,t)+(.35*(math.sin(t*61)>.2)*(IG<t<IG+.55)));fl=math.exp(-max(0,t-IG)*4)*(t>IG);d=fin(t,look=(0,10-6*ss(IG,IG+.2,t)),flare=1.0*fl);d();burning(t,k*(1+1.6*fl));fx('boom',FN.fh.H@Vector((0,0,.1)),1 if IG<=t<IG+.15 else 0)
    dave(t,look=(-34,2-26*fl),typing=False,eyeBlink=.9*fl,browInnerUp=.7);boss(t,look=(4,12-24*fl),arms='clasp',eyeBlink=.9*fl);sheets((t-IG)*1.1,7,x=.45,y=-.55,seed=21);WC(t+2.2);CAM.location+=Vector((math.sin(t*47),0,math.cos(t*53)))*.022*fl
def s_f0(t):
    after(t);d=fin(t,look=(20*ss(.5,.8,t)-38*ss(1.3,1.65,t),4),gaze=(0,16*ss(.2,.4,t)*(1-ss(.5,.7,t))));d();burning(t);dave(t,look=(-34,0),typing=False,browInnerUp=.6);cam((.42-.03*t,-1.62+.04*t,1.36),(.0,-.10,1.33),44,focus=(0,-.25,1.27),fs=3,t=t)
def s_ext(t):
    after(t);sp=.45<t<2.15;fk=1-.55*ss(.6,1.4,t)*(1-ss(2.2,2.7,t));d=fin(t,look=(24-22*ss(.4,.7,t),4),flare=.2,gaze=(0,0));d();burning(t,1,fk);FXL[-1][4]['cut']=.7*ss(.7,1.5,t)*(1-ss(2.25,2.7,t))
    DA.put(1.22,-.22,-82,look=(0,10),lean=8+2*sp*math.sin(t*50)*.1);noz=Vector((.80,-.26,1.22));dr=(Vector((0,-.18,1.27))-noz).normalized();EX.matrix_world=Matrix.Translation((1.08,-.50,.60))@Matrix.Rotation(1.45,4,'Z')
    top=EX.matrix_world@Vector((0,-.05,.444));DA.hand('r',top+Vector((.05,.02,.05)),d=(-.75,-.1,-.45),curl=42,pole=(.6,-.6,-.6));g=DA.hold('l',noz-dr*.05,d=(-.85,.05,.15),curl=40,thumb=24,pole=(.3,.8,-.6))
    for o in EXA:o.hide_render=False
    NZ.matrix_world=Matrix.Translation(noz-dr*.11)@dr.to_track_quat('Z','Y').to_matrix().to_4x4();b=hs.bezier_points;p0=EX.matrix_world@Vector((0,.025,.41));p1=noz-dr*.11
    for pt,co,h1,h2 in((b[0],p0,p0-Vector((-.15,0,0)),p0+Vector((-.17,0,.02))),(b[1],p1,p1-dr*.16-Vector((0,0,.05)),p1+dr*.05)):pt.co=co;pt.handle_left=h1;pt.handle_right=h2
    DA.apply(talkface(None,t,0,1,eyeSquint=.5,mouthPress=.4,browDown=.3));boss(t,x=1.75,y=.35,yaw=-60,look=(2,10),arms='clasp')
    if sp:fx('ext',noz+dr*.02,1,dr)
    cam((.10+.04*t,-2.75+.05*t,1.45),(.52,-.15,1.22),33,focus=(.2,-.25,1.3),fs=4,t=t)
def s_d2(t):
    after(t);fin(t)();burning(t);FXL.pop();DA.put(1.22,-.22,-60,look=(-10,6));DA.sides();DA.apply(talkface('d2',t,.35,1,browInnerUp=.7));boss(t,x=1.75,y=.45,yaw=-60,look=(2,8),arms='clasp');G.chair2.location=(2.45,.2,0)
    FN.show(False);cam((.36+.02*t,-1.42,1.60),(1.22,-.15,1.56),52,focus=(1.12,-.32,1.6),fs=2.8,t=t)
def s_f5(t):
    after(t);d=fin(t,look=(24,2-3*ss(1.3,1.5,t)),say='f5' if t<1.4 else 'f5b',off=.45 if t<1.4 else 1.5,flare=.25*ss(1.6,2,t));d();burning(t);cam((.64-.02*t,-1.56+.03*t,1.36),(.0,-.10,1.33),46,focus=(0,-.25,1.27),fs=3,t=t);DA.show(False)
def s_f6(t):
    after(t);u=ss(1.75,2.5,t);d=fin(t,lean=5+5*u,look=(8-12*u,4+16*u),say='f6',off=.25,hands=False);lefty();FN.apply();FN.fh.pose(open=.1,t=t,flare=0);H=FN.fh.H;m_=H@Vector((0,-.275,.143));w=ss(1.15,1.6,t);tr=AT+Vector((.02,.0,.13));p=m_.lerp(tr,u)+Vector((-.08,-.05,.10))*math.sin(math.pi*u)
    if t<1.75:p=m_+Vector((-.13,-.02,-.28))*(1-w)
    held=t>1.62;ax=Vector((.2,-1,-.2)) if t<1.75 else Vector((.2,-1+.7*u,-.2-1.1*u));g=FN.hold('r',p,d=(.45,-.55,.35-.95*u),tw=40,curl=30,thumb=18,pole=(-1,.4,-.6));d()
    if t<1.62:mcig(0,L=.05,ash=.7)
    elif t<2.75:CG[0].at(g-ax.normalized()*.018,ax,.05,.7);fx('smoke',CG[0].tip,1)
    else:q=min(t-2.75,.11);CG[0].at(g*0+AT+Vector((.015,0,.13-4.9*q*q-.01)),(.3,-.5,-1+8*q),.05,.7)
    burning(t,1+.5*ss(2.9,3.1,t)*(1-ss(3.3,3.7,t)));DA.show(False);cam((-.62+.03*t,-1.72,1.40),(-.02,-.22,1.18),40,focus=(-.03,-.3,1.2),fs=4,t=t)
def s_b3(t):
    after(t);d=fin(t,look=(24,4));d();burning(t);dave(t,look=(-34,0),typing=False,browInnerUp=.5);boss(t,say='b3',off=.4,look=(2,8),arms='clasp',browDown=.12,browInnerUp=.15);cam((-.34,-1.42+.03*t,1.50),(.88,-.36,1.45),46,focus=(.93,-.40,1.5),fs=3.2,t=t)
def s_paper(t):
    after(t);k=ss(.95,2.05,t);d=fin(t,lean=5,look=(6-4*ss(2.0,2.3,t),20-14*ss(2.35,2.6,t)),hands=False,gaze=(10,0));lefty();u=ss(0,.7,t);c=Vector((.30,-.50,1.10)).lerp(Vector((.03,-.50,1.07)),u);n=Vector((.05,-1,.25)).normalized();rt=Vector((0,0,1)).cross(n).normalized();up=n.cross(rt);Mc=Matrix((rt,up,n)).transposed().to_4x4()
    FN.hold('r',c-rt*.098-up*.02,d=(.45,-.55,.45),tw=40,curl=30,thumb=18,pole=(-1,.4,-.6));d();BC.matrix_world=Matrix.Translation(c)@Mc;BC.hide_render=t>2.1;BCK(-.02+.36*k);
    if .9<t<2.15:fx('pfire',c+rt*(-.09+.17*k)+up*(-.03+.05*k),ss(.9,1.1,t)*(1-ss(1.9,2.15,t)),None,w=.03+.08*math.sin(math.pi*k))
    burning(t);boss(t,x=.98,y=-.42,yaw=-74,say='b4',off=2.55,look=(4,20-12*ss(2.2,2.5,t)),arms='sides')
    hu=1-ss(.45,1.0,t);BO.reach('r',BO.inv@Vector((.45+.35*(1-hu),-.50,1.10-.2*(1-hu))),pole=(-1,.5,-.6),hand=BO.ri@Vector((-1,-.1,.1)));BO.curl('r',22);BO.apply(talkface('b4',t,2.55,.4,browDown=.1));dave(t,look=(-34,0),typing=False);cam((-.55+.04*t,-2.30+.03*t,1.42),(.34,-.2,1.24),38,focus=(.05,-.4,1.2),fs=4,t=t)
def s_mm(t):
    after(t);d=fin(t,lean=9,look=(0,14),hands=False,say='f7',off=1.75)
    for k,g in(('l',1),('r',-1)):FN.hand(k,(.12*g,-.50+.008*math.sin(t*9+g),.80+.006*math.sin(t*13+g*2)),d=(-.2*g,-1,-.25),curl=20)
    d();burning(t);DA.put(.66,.34,-40,look=(-8,4),lean=4);DA.sides();mp=FN.fh.H@Vector((.06,.02,.60))+Vector((.01*math.sin(t*2),0,.012*math.sin(t*1.7)));gp=Vector((.34,.02,1.62));a=(mp-gp).normalized();g=DA.hold('r',gp,d=(-.75,-.5,.25),tw=30,curl=32,thumb=20,pole=(-.5,.4,-.9));a=(mp-g).normalized();PN[5].at(g-a*.02,a);PN[5].ob[2].hide_render=True;MM.hide_render=False;MM.matrix_world=Matrix.Translation(g+a*.125)@a.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(t*1.8,4,'Z')@Matrix.Scale(1.5,4);DA.apply(talkface(None,t,0,1,mouthSmile=.25))
    cam((-.40+.04*t,-2.25,1.42),(.16,-.05,1.36),38,focus=(.05,-.1,1.35),fs=4,t=t)
RX=-.62;KX=.05
for o in[MM,BC]+[x for x in PN[5].ob]:o.pass_index=2
def rfin(t,yaw=-90,look=(0,0),say=None,off=0,**k):
    FN.put(RX,0,yaw,look=look,lean=1);FN.sides();FN.done(t,say,off,**k);burning(t,1,.8)
def s_roof(t):
    start(True,fire=1);rfin(t,look=(0,0));cam((3.0-.16*t,-1.15+.05*t,1.50),(-2,.14,1.72),33,focus=(RX,0,1.6),fs=5,t=t);DA.show(False);BO.show(False)
def kit(t,say=None,off=0,cg=1,look=(0,0),**f):
    KIT.show(True);KIT.put(RX+KX,1.02,-14,look=look,lean=1);KIT.sides();FB_=KIT.arm.matrix_world@(KIT.pos('head')+KIT.glob('head')@Vector((0,-.115,.045)));return FB_
def s_i1(t):
    start(True,fire=1);rfin(t,look=(24*ss(1.7,2.1,t),0));m_=kit(t,look=(-4,0));u=ss(0,.45,t);g=KIT.hold('r',m_+Vector((-.03,-.10,-.10)),d=(.2,-.35,.85),curl=26,thumb=14,pole=(-1,.2,-.8));a=Vector((-.1,-.75,.55));CG[0].at(g-a.normalized()*.018,a,.086,lit=False);KIT.apply(talkface('i1',t,.55,.3,browInnerUp=.2));DA.show(False);BO.show(False)
    cam((RX-1.15+.03*t,-1.62,1.60),(RX+.02,.55,1.55),40,focus=(RX+KX,.9,1.55),fs=4,t=t)
def s_f8(t):
    start(True,fire=1);rfin(t,look=(38,0),say='f8',off=.55);KIT.show(False);DA.show(False);BO.show(False);cam((RX-.95,-.10+.55-.02*t,1.66),(RX+.02,-.0,1.70),40,focus=(RX-.1,.05,1.62),fs=3,t=t)
def s_i2(t):
    start(True,fire=1);rfin(t);FN.show(False);FXL.clear();firelight(t,1,.8);m_=kit(t);u=ss(.9,1.7,t);KIT.put(RX+KX,1.02,-14,look=(-4+2*u,-2+26*ss(.55,.9,t)*(1-ss(1.7,2.0,t))),lean=1);KIT.sides();g=KIT.hold('r',m_+Vector((-.03,-.10,-.10))+Vector((-.10,-.12,-.18))*u,d=(.2,-.35,.85-.9*u),curl=26-16*ss(1.55,1.7,t),thumb=14,pole=(-1,.2,-.8));a=Vector((-.1,-.75,.55-.5*u));q=max(0,t-1.6);CG[0].at(g-a.normalized()*.018-Vector((0,0,4.9*q*q)),a+Vector((0,0,q*6)),.086,lit=False);KIT.apply(talkface(None,t,0,.3,browInnerUp=.75*ss(.2,.5,t),eyeWide=.35*ss(.2,.5,t),mouthPress=.3))
    DA.show(False);BO.show(False);cam((RX-.67,-.22+.03*t,1.60),(RX+.01,1.0,1.50),50,focus=(RX+.01,.92,1.55),fs=3,t=t)
def s_hero(t):
    start(True,fire=1);rfin(t,look=(0,-2+2*math.sin(t*.8)),say='f9' if t<2.1 else 'f10',off=.5 if t<2.1 else 2.35);KIT.show(False);DA.show(False);BO.show(False);cam((RX-2.05+.10*t,-.62+.03*t,1.36),(RX,.02,1.56),42,focus=(RX-.1,0,1.6),fs=3.2,t=t)
    fx('embers',FN.fh.H@Vector((0,0,.2)),1)
SHOTS=[('wide',3.6,s_wide),('f1',2.9,s_f1),('sign',1.8,s_sign),('three',1.7,s_three),('cool',2.3,s_cool),('d1',2.4,s_d1),('f2',3.5,s_f2),('b2',2.7,s_b2),('f3',1.8,s_f3),('stuff',2.4,s_stuff),('inhale',1.8,s_inhale),('huh',2.3,s_huh),('ignite',1.9,s_ignite),('f0',1.9,s_f0),('ext',3.3,s_ext),('d2',1.6,s_d2),('f5',3.1,s_f5),('f6',3.6,s_f6),('b3',2.1,s_b3),('paper',4.3,s_paper),('mm',3.3,s_mm),('roof',2.9,s_roof),('i1',2.3,s_i1),('f8',2.3,s_f8),('i2',2.2,s_i2),('hero',5.4,s_hero)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;v=s.view_layers[0];v.use_pass_z=True;v.use_pass_object_index=True
    i=r.image_settings;i.media_type='MULTI_LAYER_IMAGE';i.file_format='OPEN_EXR_MULTILAYER';i.color_depth='16';i.exr_codec='DWAA';r.threads_mode='FIXED';r.threads=threads
def anchors(p):
    M_=CAM.matrix_world=Matrix.Translation(CAM.location)@CAM.rotation_euler.to_matrix().to_4x4();I=M_.inverted();fpx=CAM.data.lens/36
    def pr(v):q=I@v;z=max(.05,-q.z);return [.5+q.x/z*fpx,.5*9/16-q.y/z*fpx,z]      # in units of image width, y down
    L=[]
    for k,q,s,d,o in FXL:
        a=pr(q);e=dict(k=k,p=a,s=float(s),m=fpx/a[2],**{x:float(y) for x,y in o.items()})
        if d is not None:b=pr(q+d*.05);e['d']=[(b[0]-a[0])/.05/e['m'],(b[1]-a[1])/.05/e['m']]
        L.append(e)
    json.dump(dict(fx=L,fz=pr(FN.fh.H@Vector((0,0,.1))) if hasattr(FN.fh,'H') else [.5,.3,2.0]),open(p,'w'))
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    t0=time.time();FL_[3].hide_render=True
    for l in FL_[:3]:l.hide_render=True
    emb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.9
    fn((f-a)/FPS);anchors(out[:-4]+'.json');s=bpy.context.scene;s.cycles.seed=f;s.render.filepath=out;s.render.use_file_extension=False;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(time.time()-t0,2),flush=True)
import time
json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='test':
    w=int(sys.argv[2]);setup(w,w*9//16,int(sys.argv[3]),1)
    for q in sys.argv[4].split(','):
        n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.exr')
elif __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='len':print(TOTAL,TOTAL/FPS)
