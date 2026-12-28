from cast import *
import car as carmod
XF=10.6;XN=-3.6;W=7.2      # building faces and road width
class MB:
    """collects boxes and quads into one mesh"""
    def __init__(s):s.v=[];s.f=[];s.m=[];s.mats=[];s.uv=[]
    def mi(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def box(s,x0,x1,y0,y1,z0,z1,m):
        x0,x1=min(x0,x1),max(x0,x1);b=len(s.v);s.v+=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
        for q in [(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]:s.f.append([b+i for i in q]);s.m.append(s.mi(m))
    def poly(s,p,m):b=len(s.v);s.v+=p;s.f.append(list(range(b,b+len(p))));s.m.append(s.mi(m))
    def done(s,name):
        o=new(name,s.v,s.f,None)
        for m in s.mats:o.data.materials.append(m)
        o.data.polygons.foreach_set('material_index',s.m);return o
def emtex(name,path,st):
    m=mat(name,path,rough=.4);nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0];nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=st;return m
def sign(name,w,h,draw,bg,px=900):
    im=Image.new('RGB',(px,int(px*h/w)),bg);draw(ImageDraw.Draw(im),px,int(px*h/w));im.save(TX+name+'.png');return TX+name+'.png'
def wallsign(name,x,y0,y1,z0,z1,face,m):
    """upright picture facing face*x"""
    p=[(x,y1,z0),(x,y0,z0),(x,y0,z1),(x,y1,z1)] if face<0 else [(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)]
    return quad(name,p,m)
def textures():
    def firm(d,w,h):d.text((w/2,h*.5),'BASS, PIKE & ROE',font=font(int(h*.56)),fill=(226,206,150),anchor='mm')
    sign('firm',4.6,.55,firm,(30,36,42),1600)
    def moved(d,w,h):
        d.rectangle((14,14,w-15,h-15),outline=(40,40,44),width=8);d.text((w/2,h*.17),'WE HAVE',font=font(110),fill=(35,35,40),anchor='mm');d.text((w/2,h*.33),'MOVED!',font=font(170),fill=(180,40,22),anchor='mm')
        d.text((w/2,h*.55),'We are now located',font=font(66,False),fill=(45,45,50),anchor='mm');d.text((w/2,h*.65),'directly across',font=font(84),fill=(35,35,40),anchor='mm');d.text((w/2,h*.75),'the street.',font=font(84),fill=(35,35,40),anchor='mm');d.text((w/2,h*.90),'Bass, Pike & Roe',font=font(50,False),fill=(90,90,95),anchor='mm')
    sign('moved',.42,.54,moved,(244,240,230))
    def spd(top,big):
        def f(d,w,h):
            d.rectangle((0,0,w,h*.52),fill=(236,234,226));d.rectangle((16,16,w-17,h*.52-12),outline=(20,20,22),width=9);d.text((w/2,h*.10),'SPEED LIMIT',font=font(88),fill=(20,20,22),anchor='mm');d.text((w/2,h*.32),'25',font=font(330),fill=(20,20,22),anchor='mm')
            d.rectangle((0,h*.52,w,h),fill=(8,8,9));d.text((w/2,h*.59),'YOUR SPEED',font=font(82),fill=(236,234,226),anchor='mm')
        return f
    sign('spd',.75,1.25,spd(0,0),(8,8,9))
    def led(txt,col):
        def f(d,w,h):d.text((w/2,h/2),txt,font=font(int(h*(.58 if txt=='WOW' else .86))),fill=(255,)*3,anchor='mm')
        p=sign('q',.62,.36,f,(0,0,0),62*2);a=np.asarray(Image.open(p).convert('L'));H,W_=a.shape;o=np.zeros((H*5,W_*5,3),np.uint8);yy,xx=np.mgrid[0:H*5,0:W_*5];dot=((yy%10-4.5)**2+(xx%10-4.5)**2)<15
        big=np.asarray(Image.open(p).convert('L').resize((W_//2,H//2),Image.BOX).resize((W_*5,H*5),Image.NEAREST));on=(big>105)&dot;o[dot]=(16,14,10);o[on]=col;return o
    for n,tx in(('s1','25'),('s2','214'),('s3','388'),('s4','WOW')):Image.fromarray(led(tx,(255,150,20))).save(TX+n+'.png')
    # pedestrian signal
    def person(d,S,c):
        d.ellipse((S*.50,S*.08,S*.64,S*.22),fill=c);L=lambda p,w:(d.line([(S*a,S*b) for a,b in p],fill=c,width=int(S*w),joint='curve'),[d.ellipse((S*a-S*w/2,S*b-S*w/2,S*a+S*w/2,S*b+S*w/2),fill=c) for a,b in p])
        L([(.53,.30),(.48,.56)],.14);L([(.48,.56),(.60,.72),(.62,.90)],.075);L([(.47,.56),(.42,.75),(.30,.90)],.075);L([(.54,.29),(.66,.42),(.76,.46)],.055);L([(.50,.29),(.36,.38),(.32,.52)],.055)
    def hand(d,S,c):
        d.rounded_rectangle((S*.32,S*.44,S*.68,S*.88),S*.09,fill=c)
        for x,t in((.32,.20),(.42,.12),(.52,.13),(.615,.22)):d.rounded_rectangle((S*x,S*t,S*(x+.075),S*.60),S*.035,fill=c)
        d.line((S*.36,S*.72,S*.20,S*.52),fill=c,width=int(S*.085));d.ellipse((S*.16,S*.48,S*.245,S*.565),fill=c)
    for n,fn,c in(('walk',person,(235,240,255)),('dont',hand,(255,70,14))):
        im=Image.new('RGB',(640,640),(5,5,6));fn(ImageDraw.Draw(im),640,c);a=np.asarray(im).copy();yy,xx=np.mgrid[0:640,0:640];a[((yy%16-7.5)**2+(xx%16-7.5)**2)>42]=(5,5,6);Image.fromarray(a).save(TX+n+'.png')
    def push(d,w,h):
        d.text((w/2,h*.14),'PUSH BUTTON',font=font(92),fill=(20,20,22),anchor='mm');d.text((w/2,h*.28),'TO CROSS',font=font(92),fill=(20,20,22),anchor='mm');d.text((w/2,h*.88),'WAIT FOR SIGNAL',font=font(66),fill=(20,20,22),anchor='mm');im=Image.new('L',(330,330),0);person(ImageDraw.Draw(im),330,255);d.bitmap((w/2-165,h*.40),im,fill=(20,20,22))
    sign('push',.20,.27,push,(238,236,228),800)
    def ff(d,w,h):
        d.text((w/2,h*.33),'FRESH FISH',font=font(250),fill=(28,62,84),anchor='mm');d.text((w/2,h*.60),'DELIVERED DAILY',font=font(110),fill=(28,62,84),anchor='mm');d.rectangle((0,h*.80,w,h*.86),fill=(28,62,84))
    sign('ff',3.9,1.9,ff,(222,219,210),1800)
def building(name,face,x,y0,y1,h,wall,rng,floors,shop=True,awn=None,sil=None):
    """front plane at x, looking towards face*x (face=-1 for the far side)"""
    b=MB();o=-face;gz=3.4;wd=y1-y0
    b.box(x,x+o*9,y0,y1,gz,h,wall);b.box(x,x+o*9,y0,y1,0,.45,M.stone);b.box(x+o*.5,x+o*9,y0,y1,.45,gz,wall);b.box(x-o*.10,x+o*.5,y0,y1,gz-.45,gz+.05,M.stone);b.box(x-o*.22,x+o*.3,y0,y1,h-.1,h+.35,M.stone)
    n=max(2,round(wd/3.1));s=wd/n
    for i in range(n+1):
        y=y0+i*s;b.box(x-o*.04,x+o*.5,max(y0,y-.22),min(y1,y+.22),.0,gz,M.stone)
    for i in range(n):
        a,c=y0+i*s+.22,y0+(i+1)*s-.22;b.box(x+o*.22,x+o*.26,a,c,.45,gz-.45,M.shopg);
        for q in(a,c-.06,(a+c)/2-.03):b.box(x+o*.16,x+o*.24,q,q+.06,.45,gz-.45,M.frame)
        b.box(x+o*.16,x+o*.24,a,c,2.35,2.42,M.frame)
        if awn and i%2==0:
            e=x-o*1.0;b.poly([(x-o*.05,a-.1,2.95),(x-o*.05,c+.1,2.95),(e,c+.1,2.45),(e,a-.1,2.45)],awn);b.poly([(e,a-.1,2.45),(e,c+.1,2.45),(e,c+.1,2.25),(e,a-.1,2.25)],awn)
    fh=(h-gz-.5)/floors;k=max(2,round(wd/2.1));w=wd/k
    for f in range(floors):
        for i in range(k):
            y=y0+(i+.5)*w;z=gz+.55+f*fh;b.box(x-o*.05,x+o*.02,y-.60,y+.60,z-.08,z+1.72,M.trim);b.box(x-o*.055,x-o*.04,y-.50,y+.50,z,z+1.62,M.win if rng.random()>.35 else M.win2);b.box(x-o*.075,x-o*.04,y-.50,y+.50,z+.79,z+.84,M.trim);b.box(x-o*.14,x,y-.66,y+.66,z-.14,z-.05,M.stone)
    return b.done(name)
def merged(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:o.hide_set(False);o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.convert(target='MESH');objs=[o for o in bpy.context.selected_objects]
    for o in objs:
        mw=o.matrix_world.copy();o.parent=None;o.matrix_world=mw
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.join();o=bpy.context.object;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);o.name=name;return o
def mkcars():
    before=set(bpy.data.objects);C=carmod.build(sc(),'proto',paint=carmod.pm('paint',(.5,.5,.5),.3,0,1,.5));bpy.context.view_layer.update();ob=[o for o in bpy.data.objects if o not in before]
    drop=[o for o in ob if o.name.startswith(('pt','tape','radio','knob','dial','key','ring','fob','blade','bow'))];keep=[o for o in ob if o not in drop and o.type in('MESH','CURVE')]
    m=merged(keep,'carmesh')
    for o in [o for o in bpy.data.objects if o not in before and o is not m]:bpy.data.objects.remove(o)
    g=glassy('carglass',(.10,.115,.12),.22,.02)
    for i,q in enumerate(m.data.materials):
        if q.name.startswith('glass'):m.data.materials[i]=g
    pi=[i for i,q in enumerate(m.data.materials) if q.name=='paint'][0];out=[]
    for i,(c,me) in enumerate([((.42,.43,.44),.5),((.035,.05,.085),0),((.36,.31,.23),0),((.05,.075,.065),0),((.60,.59,.56),0),((.045,.045,.05),.2),((.20,.24,.27),.3)]):
        o=bpy.data.objects.new(f'car{i}',m.data);sc().objects.link(o);p=mat(f'cp{i}',color=c,rough=.32,metal=me,coat=1);o.material_slots[pi].link='OBJECT';o.material_slots[pi].material=p;out.append(o)
    bpy.data.objects.remove(m);return out
def mktruck():
    before=set(bpy.data.objects);k=carmod.Kit(sc());wh=mat('tw',color=(.55,.54,.51),rough=.35,coat=.8);bk=mat('tb',color=(.02,.02,.022),rough=.6);cr=mat('tc',color=(.6,.6,.6),rough=.2,metal=1);gl=mat('tg',color=(.02,.025,.03),rough=.04,coat=1);rub=mat('trub',color=(.015,.015,.016),rough=.85);hl=mat('thl',color=(1,.95,.85),rough=.1,coat=1);tb=mat('tbx',color=(.70,.69,.65),rough=.5)
    k.box('bx',(0,1.15,1.75),(2.1,4.1,2.2),tb,.04);k.box('ch',(0,.3,.55),(1.0,6.0,.2),bk,.02);k.box('bs',(0,1.15,.62),(2.06,4.05,.08),cr,.01)
    # cab: side profile extruded
    pr=[(-3.05,.45),(-3.05,1.15),(-2.72,2.05),(-2.45,2.22),(-1.05,2.22),(-1.05,.45)];v=[(x,y,z) for x in(-.96,.96) for y,z in pr];n=len(pr);k.add('cab',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],wh,bevel=.05,seg=3)
    e=(-3.05,1.15),(-2.72,2.05);P=lambda u,x,o:(x,e[0][0]+(e[1][0]-e[0][0])*u-.94*o,e[0][1]+(e[1][1]-e[0][1])*u+.34*o);k.add('ws',[P(.12,-.84,.012),P(.12,.84,.012),P(.93,.80,.012),P(.93,-.80,.012)],[(0,1,2,3)],gl)
    for s in(-1,1):
        k.add('sw',[(s*.972,y,z) for y,z in((-2.80,1.25),(-1.45,1.25),(-1.45,2.02),(-2.52,2.02))],[(0,1,2,3)],gl);k.box('hl',(s*.70,-3.07,.86),(.34,.05,.2),hl,.02);k.box('mi',(s*1.12,-2.75,1.55),(.08,.10,.36),bk,.02);k.box('ma',(s*1.03,-2.72,1.62),(.18,.03,.03),bk,.01);k.box('dh',(s*.975,-1.4,1.08),(.03,.16,.03),bk,.01)
        for y in(-2.25,2.0):
            w=k.lathe('ty',[(-.13,.22),(-.14,.36),(-.11,.42),(.11,.42),(.14,.36),(.13,.22)],rub,40);w.location=(s*.86,y,.42);r=k.lathe('ri',[(s*.12,.23),(s*.09,.18),(s*.11,.07),(s*.13,0)],cr,32);r.location=(s*.86,y,.42)
            k.box('ar',(s*.80,y,.62),(.34,1.02,.5),bk,.05)
    k.box('gr',(0,-3.07,.86),(.95,.04,.24),bk,.02);k.box('bp',(0,-3.12,.52),(2.0,.16,.2),cr,.03)
    for i in range(4):k.box('gs',(0,-3.095,.78+i*.055),(.9,.012,.015),cr,.003)
    bpy.context.view_layer.update();o=merged([q for q in bpy.data.objects if q not in before],'truck');im=mat('ff',TX+'ff.png',rough=.5)
    for s in(-1,1):
        q=quad('ffs',[(s*1.056,1.15-s*1.95,.80),(s*1.056,1.15+s*1.95,.80),(s*1.056,1.15+s*1.95,2.70),(s*1.056,1.15-s*1.95,2.70)],im);q.parent=o
    return o
class M:pass
def shopglass():
    """dark glass with a dim, uneven, warm room behind it"""
    m=mat('shopg',color=(.03,.034,.037),rough=.03,coat=1);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=1;c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.38;e[1].position=.66;e[0].color=(.022,.024,.026,1);e[1].color=(.085,.068,.050,1);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1;return m
def build(full=True):
    textures();rng=random.Random(8);G=Set()
    asph=noise_mat('asph',(.050,.050,.053),(.085,.083,.081),14,.85,.5);nt=asph.node_tree
    M.conc=noise_mat('conc',(.30,.285,.26),(.38,.36,.325),3,.9,.25);M.stone=noise_mat('stone',(.33,.31,.28),(.40,.38,.34),2,.85,.2);M.trim=mat('trim',color=(.34,.33,.31),rough=.6);M.frame=mat('frame',color=(.05,.055,.06),rough=.35);M.win=mat('win',color=(.03,.038,.045),rough=.04,coat=1);M.win2=mat('win2',color=(.16,.15,.13),rough=.08,coat=1)
    M.shopg=shopglass();wh=noise_mat('paintw',(.42,.41,.39),(.55,.54,.51),22,.75,.2,.3,.5);yl=noise_mat('painty',(.36,.26,.07),(.48,.35,.10),22,.75,.2,.3,.5);G.steel=mat('stl',color=(.42,.43,.44),rough=.35,metal=1);G.dark=mat('dk',color=(.03,.035,.035),rough=.45,coat=.3)
    b=MB();b.box(0,W,-150,150,-.3,0,asph);b.box(-.18,0,-150,150,-.3,.15,M.stone);b.box(W,W+.18,-150,150,-.3,.15,M.stone);b.box(-14,-.18,-150,150,-.3,.145,M.conc);b.box(W+.18,30,-150,150,-.3,.145,M.conc)
    jt=mat('jt',color=(.10,.095,.09),rough=1)
    for y in np.arange(-60,60,1.6):b.box(XN,-.18,y,y+.014,.14,.1465,jt);b.box(W+.18,XF,y,y+.014,.14,.1465,jt)
    for x in(-1.9,W+1.8):b.box(x,x+.014,-60,60,.14,.1465,jt)
    for x in(W/2-.13,W/2+.05):
        for a,c in((-150,-2.6),(2.6,150)):b.box(x,x+.09,a,c,0,.004,yl)
    n=8
    for i in range(n):x=.28+i*(W-.56)/(n-.45);b.box(x,x+.48,-1.5,1.5,0,.004,wh)
    for y in(2.4,-2.65):b.box(.2 if y>0 else W/2+.2,W/2-.2 if y>0 else W-.2,y,y+.28,0,.004,wh)
    b.done('ground')
    w=lambda n,c,d=1.12,s=2.2:noise_mat(n,c,tuple(min(1,q*d) for q in c),s,.9,.3)
    A=[w('w0',(.36,.27,.21)),w('w1',(.40,.37,.32)),w('w2',(.27,.28,.28)),w('w3',(.44,.40,.33)),w('w4',(.30,.22,.18))];aw=[mat('aw0',color=(.10,.14,.13),rough=.8),mat('aw1',color=(.23,.21,.18),rough=.8)]
    # far side: office straight ahead, a gap on the sunny side
    building('office',-1,XF,-4.2,9.8,13.5,A[1],rng,3);building('fb1',-1,XF,9.8,20,10.5,A[0],rng,2,awn=aw[0]);building('fb2',-1,XF,20,34,16,A[2],rng,4);building('fb3',-1,XF,34,50,12,A[3],rng,3,awn=aw[1]);building('fb4',-1,XF+1,50,120,19,A[4],rng,5)
    building('fg0',-1,26,-34,-4,9,A[3],rng,2);building('fb5',-1,XF,-42,-27,11,A[4],rng,3,awn=aw[1]);building('fb6',-1,XF,-60,-42,14,A[1],rng,3);building('fb7',-1,XF,-125,-60,18,A[2],rng,5)
    # near side
    building('newoff',1,XN,-4.2,9.8,11.5,A[2],rng,3);building('nb1',1,XN,9.8,20,14,A[3],rng,3,awn=aw[1]);building('nb2',1,XN,20,36,10,A[0],rng,2,awn=aw[0]);building('nb3',1,XN,36,120,17,A[1],rng,4);building('nb4',1,XN,-18,-4.2,9.5,A[4],rng,2,awn=aw[0]);building('nb5',1,XN,-34,-18,14,A[1],rng,3);building('nb6',1,XN,-120,-34,16,A[3],rng,4)
    b=MB();b.box(XF,XF+.3,-27,-4.2,0,.9,M.stone);b.box(XF-.05,XF+.35,-27,-4.2,.9,1.0,M.conc);b.done('lowwall')
    # office door and signs
    b=MB();dx=XF+.02
    b.box(dx,dx+.4,-.75,.75,.145,2.6,M.frame)
    b.done('doorframe');dg=M.shopg;b=MB();b.box(dx-.03,dx+.01,-.62,.62,.28,2.42,dg);b.done('doorglass');cyl('dh',.016,0,.9,0,0,G.steel,14).matrix_world=Matrix.Translation((dx-.09,-.48,.85))
    for z in(.95,1.65):box('dhb',dx-.09,dx,-.49,-.47,z,z+.02,G.steel)
    fm=mat('firm',TX+'firm.png',rough=.45);
    box('sb1',XF-.16,XF,-2.4,2.4,2.86,3.46,M.frame);wallsign('fs1',XF-.165,-2.3,2.3,2.885,3.435,-1,fm);G.nsign=[box('sb2',XN,XN+.16,-2.4,2.4,2.86,3.46,M.frame),wallsign('fs2',XN+.165,-2.3,2.3,2.885,3.435,1,fm)]
    G.moved=wallsign('moved',dx-.034,-.21,.21,1.36,1.90,-1,mat('moved',TX+'moved.png',rough=.8))
    b=MB()
    b.box(XN-.25,XN+.02,-.75,.75,.145,2.6,M.frame);b.box(XN+.02,XN+.04,-.62,.62,.28,2.42,dg);b.done('door2')
    # signal poles with buttons
    def pole(x,y,face):
        cyl('pole',.055,.145,3.3,x,y,G.dark,20);cyl('pb',.11,.145,.30,x,y,G.dark,20)
        o=box('sig',-.21,.21,-.10,.10,-.21,.21,G.dark,.02);q=quad('sigq',[(.17,-.102,-.17),(-.17,-.102,-.17),(-.17,-.102,.17),(.17,-.102,.17)][::-1],None);me=q.data;me.uv_layers[0].data.foreach_set('uv',np.array([(1,1),(0,1),(0,0),(1,0)],np.float32).ravel());q.parent=o
        vis=[box('vz',-.20,.20,-.24,-.10,.19,.205,G.dark),box('vz',-.205,-.19,-.24,-.10,-.10,.205,G.dark),box('vz',.19,.205,-.24,-.10,-.10,.205,G.dark)]
        for z in vis:z.parent=o
        o.location=(x+face*.0,y-.30,2.55);o.rotation_euler=(0,0,math.pi/2 if face>0 else -math.pi/2);box('arm',x-.02,x+.02,y-.12,y,2.53,2.57,G.dark);return q
    G.sigF=pole(W+.65,1.95,-1);G.sigN=pole(-.62,1.95,1);G.don=emtex('dont',TX+'dont.png',2.5);G.wal=emtex('walk',TX+'walk.png',2.5)
    # button on the near pole, facing -x side (towards the walker)
    bx,by=-.62,1.95;yb=mat('yb',color=(.10,.11,.11),rough=.4,coat=.4);G.btnbox=box('btn',bx-.065,bx+.065,by-.135,by-.05,1.02,1.20,yb,.012);G.btn=cyl('btnc',.030,0,.022,0,0,mat('btm',color=(.62,.62,.60),rough=.35,metal=.25),28);G.btnp=(bx,by-.135,1.11)
    ring=cyl('btnr',.041,0,.010,0,0,mat('br',color=(.62,.44,.06),rough=.4),28);ring.matrix_world=Matrix.Translation(G.btnp)@Matrix.Rotation(math.pi/2,4,'X')
    quad('push',[(bx-.10,by-.062,1.23),(bx+.10,by-.062,1.23),(bx+.10,by-.062,1.50),(bx-.10,by-.062,1.50)],mat('push',TX+'push.png',rough=.4));box('pushb',bx-.105,bx+.105,by-.06,by-.05,1.225,1.505,G.steel)
    # speed sign, faces oncoming near-lane traffic (+y)
    sy=6.4;G.spd=Vector((-.75,sy,2.25));cyl('sp',.04,.145,2.9,-.75,sy-.05,G.steel,16);box('spb',-1.15,-.35,sy-.02,sy+.05,1.60,2.92,G.dark,.01)
    def fy(nm,x0,x1,z0,z1,y,m):return quad(nm,[(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1)],m)
    fy('spq',-1.125,-.375,1.635,2.885,sy+.052,mat('spd',TX+'spd.png',rough=.45));G.led=fy('ledq',-1.06,-.44,1.67,2.03,sy+.055,None);G.leds=[emtex(n,TX+n+'.png',3.0) for n in('s1','s2','s3','s4')];G.led.data.materials.append(G.leds[0])
    # street furniture
    def lamp(x,y,s):
        cyl('lp',.06,.145,6.2,x,y,G.dark,16,.045);cyl('lb',.13,.145,.6,x,y,G.dark,16,.08);box('la',min(x,x+s*1.5),max(x,x+s*1.5),y-.025,y+.025,6.12,6.18,G.dark);box('lh',x+s*1.1,x+s*1.7,y-.10,y+.10,6.05,6.13,G.dark) if s>0 else box('lh',x-1.7,x-1.1,y-.10,y+.10,6.05,6.13,G.dark)
    for y in(-38,-22,-7.5,12,28,46):lamp(-.55,y,1)
    for y in(-30,-14,5.5,20,36):lamp(W+.55,y,-1)
    b=MB();gr=mat('bin',color=(.06,.09,.08),rough=.5)
    cyl('bin',.27,.145,1.0,-2.9,-3.0,gr,28,.30);cyl('binl',.31,1.0,1.06,-2.9,-3.0,G.dark,28,.24)
    # hydrant in muted paint
    hy=mat('hyd',color=(.34,.33,.29),rough=.45,coat=.4);cyl('h1',.12,.145,.70,W+.6,-4.2,hy,20);cyl('h2',.14,.70,.74,W+.6,-4.2,hy,20);cyl('h3',.12,.74,.86,W+.6,-4.2,hy,20,.03)
    # trees
    import env;r2=np.random.default_rng(4);bark=noise_mat('bark',(.09,.07,.05),(.17,.13,.10),14,1,.8);lm=[env.leafmat('lf%d'%i,c) for i,c in enumerate([(.10,.12,.04),(.14,.14,.05),(.18,.14,.05),(.08,.10,.045)])]
    def tree(xy):
        x,y=xy;H=2.6;cs=[(r2.normal(0,.75),r2.normal(0,.75),H+r2.uniform(.2,2.6),r2.uniform(.5,.95)) for _ in range(20)];me=env.leafmesh('lv',cs,11000,.085,lm,r2);o=bpy.data.objects.new('lv',me);sc().objects.link(o);o.location=(x,y,.14);cyl('tk',.11,.1,H+.8,x,y,bark,12,.06);return me
    T_=[tree(p) for p in((-.9,-12.5),(W+.9,14.5),(14.5,-9))]
    for i,(x,y) in enumerate([(-.9,-26),(-.9,17),(-.9,34),(W+.9,-20),(W+.9,26),(W+.9,44),(14,-15),(15,-21),(-.9,-44),(W+.9,-40)]):
        o=bpy.data.objects.new('lv',T_[i%3]);sc().objects.link(o);o.location=(x,y,.14);o.rotation_euler=(0,0,i*1.3);cyl('tk',.11,.1,3.4,x,y,bark,12,.06)
    G.cars=mkcars();G.truck=mktruck();return G
SUN=Vector((.42,-.80,.46)).normalized()
def lights():
    s=bpy.context.scene;w=bpy.data.worlds.new('sky');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];sk=nt.nodes.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=math.asin(SUN.z);sk.sun_rotation=math.atan2(SUN.x,SUN.y);sk.air_density=1.2;sk.aerosol_density=1.6;nt.links.new(sk.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.15
    l=bpy.data.lights.new('sun','SUN');l.energy=4.4;l.color=(1,.76,.53);l.angle=math.radians(1.2);o=bpy.data.objects.new('sun',l);sc().objects.link(o);o.rotation_euler=SUN.to_track_quat('Z','Y').to_euler()

    f=bpy.data.objects.new('fill',bpy.data.lights.new('fill','AREA'));sc().objects.link(f);f.data.energy=170;f.data.size=2.6;f.data.color=(1,.90,.78);f.location=(6.4,-3.4,3.6);f.rotation_euler=Vector((3.9,3.4,-2.0)).to_track_quat('-Z','Y').to_euler();f.visible_camera=False;f.visible_glossy=False;return f
