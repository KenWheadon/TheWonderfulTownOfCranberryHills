from kit import *
X0,X1,Y0,Y1,H=-4.2,4.6,-4.5,3.6,2.75
HOLE=(-.36,.36,-.86,-.14)
def tex():
    im=Image.new('RGB',(512,512),(226,222,212));d=ImageDraw.Draw(im);n=np.random.default_rng(1)
    for _ in range(2600):x,y=n.uniform(8,504,2);r=n.uniform(.6,1.8);d.ellipse((x-r,y-r,x+r,y+r),fill=(178,174,164))
    d.rectangle((0,0,511,511),outline=(150,148,142),width=9);im.save(TX+'tile.png')
    def contract(fn):
        im=Image.new('RGB',(1000,1414),(240,237,228));d=ImageDraw.Draw(im);d.text((500,120),'CONTRACT',font=font(84),fill=(35,35,40),anchor='mm');d.line((90,190,910,190),fill=(60,60,60),width=4);q=random.Random(3)
        for i in range(17):
            y=250+i*44;x=100
            while x<880:
                w=q.randint(24,110);w=min(w,900-x);d.rectangle((x,y,x+w,y+12),fill=(120,120,124));x+=w+16
        d.line((420,1200,900,1200),fill=(30,30,30),width=5);d.text((340,1175),'X',font=font(70),fill=(170,40,25),anchor='mm');d.text((660,1235),'SIGN HERE',font=font(34),fill=(90,90,90),anchor='mm');im.save(TX+fn)
    contract('contract.png')
    im=Image.new('RGB',(1000,250),(46,44,42));d=ImageDraw.Draw(im);d.text((500,95),'F. FINLEY',font=font(120),fill=(226,196,130),anchor='mm');d.text((500,195),'SENIOR ASSOCIATE',font=font(52),fill=(200,190,170),anchor='mm');im.save(TX+'plate.png')
    im=Image.new('RGB',(900,1200),(44,74,88));d=ImageDraw.Draw(im)
    for i in range(1200):d.line((0,i,900,i),fill=(int(150-80*i/1200),int(165-70*i/1200),int(165-55*i/1200)))
    for k in range(5):
        y=560+k*90;d.polygon([(x,y+26*math.sin(x/70+k)) for x in range(0,901,10)]+[(900,1200),(0,1200)],fill=(60-8*k,104-14*k,116-13*k))
    d.rectangle((0,930,900,1200),fill=(24,28,32));d.text((450,1010),'GO WITH THE FLOW',font=font(70),fill=(230,225,210),anchor='mm');d.text((450,1105),'Attitude is a current.',font=font(38,False),fill=(180,178,170),anchor='mm');im.save(TX+'poster.png')
    im=Image.new('RGB',(1024,1024),(238,234,224));d=ImageDraw.Draw(im);d.ellipse((16,16,1008,1008),outline=(40,40,42),width=20)
    for i in range(60):
        a=i*math.pi/30;r0=400 if i%5==0 else 440;d.line((512+r0*math.sin(a),512-r0*math.cos(a),512+468*math.sin(a),512-468*math.cos(a)),fill=(30,30,32),width=12 if i%5==0 else 5)
    for i in range(1,13):a=i*math.pi/6;d.text((512+335*math.sin(a),512-335*math.cos(a)),str(i),font=font(96),fill=(30,30,32),anchor='mm')
    im.save(TX+'clock.png')
    im=Image.new('RGB',(512,320),(236,238,240));d=ImageDraw.Draw(im);d.rectangle((0,0,512,34),fill=(70,96,120))
    for i in range(9):d.rectangle((20,56+i*28,20+random.Random(i).randint(150,460),66+i*28),fill=(150,160,170))
    im.save(TX+'screen.png')
def emis(m,c,s):b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=s;return m
def cyl(name,r,z0,z1,x,y,m,n=28,r2=None,smooth=True):
    r2=r if r2 is None else r2;vs=[(x+q*math.cos(2*math.pi*i/n),y+q*math.sin(2*math.pi*i/n),z) for q,z in((r,z0),(r2,z1)) for i in range(n)]
    o=new(name,vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m)
    if smooth:o.data.shade_smooth();o.data.set_sharp_from_angle(angle=.8)
    return o
def glassy(name,tint,gl=.10,rough=.03):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');t=nt.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*tint,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=rough
    f=nt.nodes.new('ShaderNodeLayerWeight');f.inputs[0].default_value=.25;a=nt.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.55;a.inputs[2].default_value=gl*.5;nt.links.new(f.outputs['Fresnel'],a.inputs[0]);x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(a.outputs[0],x.inputs[0]);nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
class Set:pass
def build():
    tex();G=Set();pl=mat('wall',color=(.43,.42,.39),rough=.9,bump=.1,bumpscale=60);trim=mat('trim',color=(.62,.60,.56),rough=.5);dark=mat('dark',color=(.03,.03,.033),rough=.45);G.dark=dark
    wood=noise_mat('wood',(.24,.155,.09),(.17,.10,.055),4,.35,.05,coat=.25);steel=mat('steel',color=(.45,.45,.46),rough=.35,metal=1);grey=mat('grey',color=(.30,.31,.32),rough=.6);G.steel=steel;G.grey=grey;G.wood=wood
    carpet=noise_mat('carpet',(.135,.14,.145),(.175,.18,.18),70,.97,.9);fab=noise_mat('fab',(.21,.235,.25),(.25,.275,.285),90,.95,.5);white=mat('white',color=(.72,.71,.68),rough=.4)
    quad('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],carpet)
    ct=mat('ctile',TX+'tile.png',rough=.95)
    ti=[n for n in ct.node_tree.nodes if n.type=='TEX_IMAGE'][0]
    def ceil(a,b,c,d):
        if b-a>.01 and d-c>.01:
            f=lambda x,y:((x-HOLE[0])/.72,(y-HOLE[2])/.72);new('ceil',[(a,c,H),(a,d,H),(b,d,H),(b,c,H)],[(0,1,2,3)],ct,uv=[f(a,c),f(a,d),f(b,d),f(b,c)])
    h=HOLE;ceil(X0,h[0],Y0,Y1);ceil(h[1],X1,Y0,Y1);ceil(h[0],h[1],Y0,h[2]);ceil(h[0],h[1],h[3],Y1)
    G.tile=new('tile',[(h[0],h[2],H),(h[0],h[3],H),(h[1],h[3],H),(h[1],h[2],H)],[(0,1,2,3)],ct,uv=[(0,0),(0,1),(1,1),(1,0)])
    pv=mat('plenum',color=(.05,.045,.04),rough=1);a=1.2
    for q in([(h[0]-a,h[2]-a,H+.9),(h[0]-a,h[3]+a,H+.9),(h[1]+a,h[3]+a,H+.9),(h[1]+a,h[2]-a,H+.9)],):quad('pl',q,pv)
    for p,q in(((h[0]-a,h[2]-a),(h[1]+a,h[2]-a)),((h[1]+a,h[2]-a),(h[1]+a,h[3]+a)),((h[1]+a,h[3]+a),(h[0]-a,h[3]+a)),((h[0]-a,h[3]+a),(h[0]-a,h[2]-a))):quad('pl',[(*p,H+.01),(*q,H+.01),(*q,H+.9),(*p,H+.9)],pv)
    quad('back',[(X0,Y1,0),(X1,Y1,0),(X1,Y1,H),(X0,Y1,H)],pl);quad('right',[(X1,Y1,0),(X1,Y0,0),(X1,Y0,H),(X1,Y1,H)],pl);quad('front',[(X0,Y0,0),(X0,Y0,H),(X1,Y0,H),(X1,Y0,0)],pl)
    box('sk',X0,X1,Y1-.02,Y1,0,.1,trim)
    # window wall
    W_=[(-3.9,-2.2),(-1.8,-.1),(.4,2.1)];u=Y0
    for a,b in W_+[(Y1,Y1)]:
        box('w',X0-.2,X0,u,a,0,H,pl)
        if b>a:
            box('w',X0-.2,X0,a,b,0,.75,pl);box('w',X0-.2,X0,a,b,2.55,H,pl);box('sill',X0-.02,X0+.10,a-.04,b+.04,.73,.76,trim)
            for q in((a,a+.05),(b-.05,b),((a+b)/2-.02,(a+b)/2+.02)):box('f',X0-.14,X0-.08,*q,.75,2.55,trim)
            vs=[];fs=[]
            for k in range(38):
                z=2.53-k*.027;v=len(vs);vs+=[(X0-.012,a+.02,z+.006),(X0+.012,a+.02,z-.004),(X0+.012,b-.02,z-.004),(X0-.012,b-.02,z+.006)];fs.append((v,v+1,v+2,v+3))
            new('blind',vs,fs,trim)
        u=b
    # outside
    quad('road',[(-60,-40,-6),(X0-.2,-40,-6),(X0-.2,40,-6),(-60,40,-6)],mat('road',color=(.2,.19,.18),rough=1))
    for i,(y,w,hh,c) in enumerate([(-12,7,9,(.36,.30,.25)),(-4,6,6,(.30,.25,.22)),(3,6,11,(.38,.34,.30)),(11,7,7,(.32,.26,.22))]):
        box('bl',-34,-28,y-w/2,y+w/2,-6,hh,emis(mat('bl%d'%i,color=c,rough=1),(c[0]*1.2,c[1],c[2]*.8),.7)).visible_shadow=False
        for a in range(4):
            for z in range(-2,int(hh/2)):box('bw',-28,-27.95,y-w/2+.6+a*1.5,y-w/2+1.5+a*1.5,z*2+.5,z*2+1.6,dark).visible_shadow=False
    # furniture
    def desk(x,y,w=.85,d=.35,side=0):
        box('dt',x-w,x+w,y-d,y+d,.72,.75,wood,.004);box('dp',x-w+.03,x+w-.03,y-d+.03,y-d+.05,.12,.72,grey)
        for s in(-1,1):box('dl',x+s*(w-.03)-.02,x+s*(w-.03)+.02,y-d+.05,y+d-.03,0,.72,grey)
    def monitor(x,y,yaw,on=True,z=.75):
        e=bpy.data.objects.new('mon',None);sc().objects.link(e);sm_=emis(mat('scr',TX+'screen.png',rough=.2),(.5,.55,.6),.35)
        for o in(box('m',-.27,.27,-.015,.015,.12,.46,dark,.006),box('ms',-.02,.02,.0,.03,0,.2,dark),box('mb',-.11,.11,-.07,.09,0,.012,dark,.004),quad('mq',[(.255,.0165,.135),(-.255,.0165,.135),(-.255,.0165,.445),(.255,.0165,.445)],sm_)):o.parent=e
        e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(yaw));return e
    def chair():
        e=bpy.data.objects.new('chair',None);sc().objects.link(e);cf=noise_mat('chf',(.05,.052,.056),(.07,.072,.076),120,.9,.4)
        L=[box('cs',-.24,.24,-.24,.24,.40,.47,cf,.03),box('cb',-.22,.22,.25,.31,.56,1.02,cf,.03),box('cbar',-.03,.03,.24,.30,.40,.66,dark),cyl('cg',.025,.08,.40,0,0,steel)]
        for k in range(5):
            a=k*2*math.pi/5+.3;o=box('cl',0,.29,-.02,.02,.055,.085,dark,.005);o.rotation_euler=(0,0,a);L.append(o);L.append(cyl('cw',.028,0,.055,.28*math.cos(a),.28*math.sin(a),dark,12))
        for o in L:o.parent=e
        return e
    desk(0,-.60);G.chair=chair();G.mon=monitor(-.60,-.50,38)
    desk(2.45,-.45,.75);monitor(3.0,-.35,-30);G.chair2=chair();G.chair2.location=(2.45,.20,0)
    for x,y in((-1.9,2.3),(.6,2.3),(2.9,2.3)):
        desk(x,y,.75);monitor(x-.2,y-.05,8);c=chair();c.location=(x+.1,y+.62,0);c.rotation_euler=(0,0,.5)
        box('pt',x-1.0,x+1.0,y-.46,y-.42,.05,1.18,fab,.01);box('ps',x-1.0,x-.96,y-.42,y+.7,.05,1.18,fab,.01);box('pc',x-1.0,x+1.0,y-.465,y-.415,1.18,1.20,steel)
    for i in range(3):
        x=3.55+i*.0;box('fc',1.15+i*.47,1.60+i*.47,3.05,3.58,0,1.3,grey,.008)
        for z in(.05,.36,.67,.98):box('fd',1.17+i*.47,1.58+i*.47,3.035,3.05,z,z+.29,grey,.004);box('fh',1.30+i*.47,1.45+i*.47,3.01,3.035,z+.2,z+.215,steel)
    quad('poster',[(-1.0,3.585,1.15),(-.25,3.585,1.15),(-.25,3.585,2.15),(-1.0,3.585,2.15)],mat('poster',TX+'poster.png',rough=.4,coat=.3));box('pf',-1.03,-.22,3.587,3.6,1.12,2.18,dark)
    # clock
    G.ck=Vector((.65,3.56,2.05));o=cyl('ck',.19,0,.03,0,0,dark,48);o.rotation_euler=(math.pi/2,0,0);o.location=G.ck+Vector((0,.03,0))
    cx,cz=G.ck.x,G.ck.z;quad('ckf',[(cx-.18,3.529,cz-.18),(cx+.18,3.529,cz-.18),(cx+.18,3.529,cz+.18),(cx-.18,3.529,cz+.18)],None);f=bpy.context.scene.objects['ckf'];n=64;bpy.data.objects.remove(f)
    new('ckf',[(cx+.178*math.cos(2*math.pi*i/n),3.529,cz+.178*math.sin(2*math.pi*i/n)) for i in range(n)],[tuple(range(n))],mat('ckm',TX+'clock.png',rough=.4),uv=[(.5+.49*math.cos(2*math.pi*i/n),.5+.49*math.sin(2*math.pi*i/n)) for i in range(n)])
    G.hh=box('hh',-.005,.005,-.002,.002,-.02,.085,dark);G.mh=box('mh',-.0035,.0035,-.002,.002,-.025,.135,dark);G.hh.location=(cx,3.524,cz);G.mh.location=(cx,3.519,cz)
    # desk things
    pm=mat('contract',TX+'contract.png',rough=.75);PW,PH=.225,.318;G.pc=Vector((0,-.60,.7515));quad('contract',[(-PW/2,-.60-PH/2+.0,.7515),(PW/2,-.60-PH/2,.7515),(PW/2,-.60+PH/2,.7515),(-PW/2,-.60+PH/2,.7515)],pm);G.con=bpy.context.scene.objects['contract']
    # sheet must read right way up for the man sitting behind the desk
    G.con.data.uv_layers[0].data.foreach_set('uv',[1,1,0,1,0,0,1,0])
    blank=mat('paper',color=(.74,.73,.69),rough=.8);
    for i in range(7):box('stk',.42+R.uniform(-.006,.006),.64+R.uniform(-.006,.006),-.78,-.47,.75+i*.004,.7535+i*.004,blank)
    G.sheets=[quad('sh',[(-.105,-.148,0),(.105,-.148,0),(.105,.148,0),(-.105,.148,0)],blank) for _ in range(9)]
    p=quad('plate',[(-.14,0,0),(.14,0,0),(.14,.022,.066),(-.14,.022,.066)],mat('plate',TX+'plate.png',rough=.3,coat=.3));p.location=(.0,-.925,.751);box('plb',-.145,.145,-.922,-.89,.75,.757,dark)
    mg=mat('mug',color=(.10,.13,.15),rough=.3,coat=.5);G.mug=(.33,-.45);n=32;vs=[];q=[(.040,0),(.040,.10),(.036,.10),(.036,.008)]
    for r_,z in q:vs+=[(.33+r_*math.cos(2*math.pi*i/n),-.45+r_*math.sin(2*math.pi*i/n),.75+z) for i in range(n)]
    new('mug',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(range(3*n,4*n)),tuple(range(n))],mg,True)
    # plant
    px,py=G.plant=(-1.45,-.55);pot=mat('pot',color=(.50,.47,.42),rough=.6);cyl('pot',.15,0,.42,px,py,pot,36,.20);soil=noise_mat('soil',(.035,.022,.014),(.07,.045,.028),60,1,1);cyl('soil',.185,.405,.425,px,py,soil,36)
    lm=noise_mat('leaf',(.05,.12,.035),(.09,.18,.05),6,.4,.1,coat=.3);G.soil=soil;r=random.Random(9);vs=[];fs=[]
    for k in range(34):
        a=k*2.4
        if math.cos(a-3.95)>.35:continue
        L=r.uniform(.45,.85);t0=r.uniform(.15,1.0);ba=(px+.07*math.cos(a),py+.07*math.sin(a),.42);b=len(vs);n=12;wd=r.uniform(.022,.034)
        for i in range(n+1):
            q=i/n;el=1.45-q*t0*1.7;w=wd*math.sin(math.pi*min(1,q*.93+.07))**.8
            if i==0:c=np.array(ba)
            else:c=c+L/n*np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)])
            s_=np.array([-math.sin(a),math.cos(a),0]);vs+=[tuple(c-s_*w+[0,0,w*.35]),tuple(c),tuple(c+s_*w+[0,0,w*.35])]
        for i in range(n):
            for j in(0,1):fs.append((b+i*3+j,b+i*3+j+1,b+i*3+j+4,b+i*3+j+3))
    G.leaves=new('leaves',vs,fs,lm,True)
    # water cooler
    wx,wy=G.cool=(-2.35,1.0);box('wc',wx-.17,wx+.17,wy-.17,wy+.17,0,.92,white,.02);box('wn',wx-.11,wx+.11,wy-.178,wy-.165,.60,.82,grey,.004)
    for s in(-1,1):box('tap',wx+s*.045-.012,wx+s*.045+.012,wy-.21,wy-.17,.73,.76,mat('tp',color=(.05,.12,.3) if s<0 else (.4,.05,.03),rough=.4),.004)
    G.gl=glassy('gl',(.86,.94,.97));G.wt=glassy('wt',(.66,.88,.93),.04);n=48
    def lathe(name,pr,m):
        vs=[(wx+r_*math.cos(2*math.pi*i/n),wy+r_*math.sin(2*math.pi*i/n),z) for r_,z in pr for i in range(n)];return new(name,vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],m,True)
    lathe('bottle',[(.07,.92),(.09,.945),(.165,.985),(.178,1.01),(.178,1.12),(.172,1.135),(.178,1.15),(.178,1.27),(.172,1.285),(.178,1.30),(.178,1.44),(.174,1.455)],G.gl);lathe('rimb',[(.172,1.45),(.181,1.45),(.181,1.462),(.172,1.462),(.172,1.45)],white)
    G.water=lathe('water',[(.0,.95),(.09,.955),(.160,.995),(.172,1.02),(.172,1.40),(.0,1.40)],G.wt)
    return G
def lights():
    s=bpy.context.scene;d=bpy.utils.system_resource('DATAFILES')+'/studiolights/world/sunset.exr'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(d);nt.links.new(e.outputs[0],bg.inputs[0])
    def L(n,t,loc,dr,en,col,**k):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
        for a,b in k.items():setattr(l.data,a,b)
        sc().objects.link(l);l.visible_camera=False;return l
    L('sun','SUN',(0,0,5),(1,.22,-.27),11,(1,.72,.46),angle=.02)
    for y in(-3.05,-.95,1.25):L('win','AREA',(X0+.12,y,1.65),(1,0,-.1),42,(1,.88,.74),shape='RECTANGLE',size=1.6,size_y=1.7)
    L('ceil','AREA',(.4,-1.2,H-.03),(0,0,-1),44,(1,.96,.9),shape='RECTANGLE',size=6,size_y=4)
    L('ceil2','AREA',(.4,2.2,H-.03),(0,0,-1),30,(1,.95,.88),shape='RECTANGLE',size=6,size_y=1.8)
    L('frontfill','AREA',(.8,Y0+.2,1.9),(0,1,-.12),34,(.9,.94,1),shape='RECTANGLE',size=5,size_y=1.6)
