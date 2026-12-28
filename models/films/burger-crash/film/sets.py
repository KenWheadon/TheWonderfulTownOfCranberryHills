"""gummy back room and the abandoned burger kitchen. Both are centred on the origin, camera side is -y."""
from props import *
def light(n,t,loc,dr,en,col,**k):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
    for a,b in k.items():setattr(l.data,a,b)
    sc().objects.link(l);l.visible_camera=False;return l
def track_new(fn):
    n0=set(bpy.context.scene.objects);r=fn();return r,[o for o in bpy.context.scene.objects if o not in n0]
def kitchen():
    im=Image.new('RGB',(512,512),(104,104,98));d=ImageDraw.Draw(im);n=np.random.default_rng(1)
    for j in range(4):
        for i in range(-1,3):x=i*256+(j%2)*128;c=int(n.uniform(150,172));d.rectangle((x+5,j*128+5,x+250,j*128+122),fill=(c-6,c+4,c-6))
    im.save(TX+'ktile.png')
    im=Image.new('RGB',(512,512),(120,38,28));d=ImageDraw.Draw(im)
    for j in range(2):
        for i in range(2):c=n.uniform(.9,1.1);d.rectangle((i*256+5,j*256+5,i*256+250,j*256+250),fill=tuple(int(v*c) for v in (122,44,32)))
    im.save(TX+'kfloor.png')
    im=Image.new('RGB',(1600,500),(36,22,18));d=ImageDraw.Draw(im);d.text((800,90),'BURGER CRASH',font=font(110),fill=(250,214,120),anchor='mm')
    for i,(a,b) in enumerate((('BURGER','FREE'),('FRIES','FREE'),('SALT','EXTRA SALT'))):y=220+i*100;d.text((160,y),a,font=font(64),fill=(240,232,214),anchor='lm');d.text((1440,y),b,font=font(64),fill=(230,80,50),anchor='rm')
    im.save(TX+'menu.png')
    st=noise_mat('kst',(.42,.42,.43),(.50,.50,.51),3,.32,.04);st.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9;dk=mat('kdk',color=(.04,.04,.045),rough=.5);red=mat('kred',color=(.45,.03,.02),rough=.35,coat=.4)
    q=lambda nm,p,m,u,v:new(nm,p,[(0,1,2,3)],m,uv=[(0,0),(u,0),(u,v),(0,v)])
    q('kw',[(-3.4,1.7,0),(3.4,1.7,0),(3.4,1.7,2.9),(-3.4,1.7,2.9)],mat('ktile',TX+'ktile.png',rough=.18,coat=.5),13,5.6);q('kf',[(-3.4,-4,0),(3.4,-4,0),(3.4,1.7,0),(-3.4,1.7,0)],mat('kfloor',TX+'kfloor.png',rough=.35,coat=.2),12,10)
    pl=mat('kpl',color=(.50,.46,.38),rough=.9);quad('kr',[(3.4,1.7,0),(3.4,-4,0),(3.4,-4,2.9),(3.4,1.7,2.9)],pl);quad('kl',[(-3.4,-4,0),(-3.4,1.7,0),(-3.4,1.7,2.9),(-3.4,-4,2.9)],pl);quad('kc',[(-3.4,-4,2.9),(-3.4,1.7,2.9),(3.4,1.7,2.9),(3.4,-4,2.9)],pl)
    X,Y,Z=.62,.42,.94;box('vf',-X-.05,X+.05,-Y-.05,-Y,.10,Z,st,.008);box('vb',-X-.05,X+.05,Y,Y+.05,.10,Z+.22,st,.008);box('vl',-X-.05,-X,-Y,Y,.10,Z,st,.008);box('vr',X,X+.05,-Y,Y,.10,Z,st,.008);box('vk',-X,X,-Y,Y,.10,.14,dk);box('vp',-X-.03,X+.03,-Y-.02,Y+.02,0,.10,dk)
    box('vpan',-X+.05,X-.05,-Y-.062,-Y-.048,.55,.80,dk,.004)
    for i in range(4):o=cyl('kn',.028,0,.03,0,0,red,20);o.rotation_euler=(math.pi/2,0,0);o.location=(-.40+.17*i,-Y-.06,.68)
    lamp=box('kl2',.32,.38,-Y-.066,-Y-.06,.65,.71,emis(mat('kled',color=(.4,.1,.02)),(1,.12,.02),1.3))
    oil=mat('oil',color=(.50,.21,.02),rough=.06,coat=1,spec=.8);nt=oil.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.8,.32,.03,1);b.inputs['Emission Strength'].default_value=.16;t=nt.nodes.new('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['Scale'].default_value=14;g=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],t.inputs['Vector']);u=nt.nodes.new('ShaderNodeBump');u.inputs['Distance'].default_value=.03;u.inputs['Strength'].default_value=.35;nt.links.new(t.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
    quad('oil',[(-X,-Y,.86),(X,-Y,.86),(X,Y,.86),(-X,Y,.86)],oil)
    def boil(t_,k):t.inputs['W'].default_value=t_*2.4;u.inputs['Strength'].default_value=.25+.7*k
    # hood, counter, menu, heat lamps
    new('hood',[(-1.0,.55,2.35),(1.0,.55,2.35),(1.0,1.68,2.35),(-1.0,1.68,2.35),(-.6,1.1,2.9),(.6,1.1,2.9),(.6,1.68,2.9),(-.6,1.68,2.9)],[(0,1,2,3),(0,4,5,1),(1,5,6,2),(3,7,4,0)],st);box('hr',-1.02,1.02,.53,.56,2.28,2.37,st,.004)
    for x0,x1 in((-3.3,-.95),(.95,3.3)):box('ct',x0,x1,1.0,1.68,.86,.92,st,.006);box('cb',x0+.03,x1-.03,1.08,1.66,.08,.86,mat('kcb',color=(.30,.29,.27),rough=.5),.004)
    quad('menu',[(1.15,1.69,1.55),(3.0,1.69,1.55),(3.0,1.69,2.13),(1.15,1.69,2.13)],emis(mat('menu',TX+'menu.png',rough=.4),(1,.8,.6),.0))
    b=burger_mesh();r=random.Random(12);f=fry_meshes(5)
    for i in range(16):o=inst(b);o.location=(1.25+.145*(i%6)+r.uniform(-.01,.01),1.2+.14*(i//6),.92);o.rotation_euler=(0,0,r.uniform(0,6))
    for i in range(170):o=inst(r.choice(f));o.location=(-1.75+r.gauss(0,.22),1.28+r.gauss(0,.09),.926+abs(r.gauss(0,.03)));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6))
    L=[light('ksun','AREA',(-3.2,-1.6,2.0),(1,.42,-.38),120,(1,.74,.48),size=1.1),light('kc1','AREA',(0,-.8,2.85),(0,0,-1),24,(1,.95,.88),shape='RECTANGLE',size=4,size_y=2.5),light('kfr','AREA',(1.6,-3.6,2.0),(-.35,1,-.18),26,(.85,.92,1),shape='RECTANGLE',size=3,size_y=1.6)]
    return boil
