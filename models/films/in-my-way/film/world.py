"""Subway station, escalators, train and go-kart. Everything faces/travels along -Y; concourse floor z=0, platform floor z=-6."""
from cast import *
TAN=math.tan(math.radians(30));L=6/TAN;PZ=-6.
line=lambda y:0. if y>=0 else PZ if y<=-L else y*TAN
class MB:
    """many boxes / quads in one mesh, uv in metres"""
    def __init__(s):s.v=[];s.f=[];s.m=[];s.uv=[];s.mats=[]
    def mi(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def quad(s,p,m,uv=None):
        b=len(s.v);p=[Vector(q) for q in p];s.v+=[tuple(q) for q in p];s.f.append((b,b+1,b+2,b+3));s.m.append(s.mi(m));a=(p[1]-p[0]).length;h=(p[3]-p[0]).length;s.uv+=uv or[(0,0),(a,0),(a,h),(0,h)]
    def box(s,x0,x1,y0,y1,z0,z1,m):
        c=lambda i,j,k:((x0,x1)[i],(y0,y1)[j],(z0,z1)[k])
        for q in(((0,0),(1,0),(1,1),(0,1)),):
            s.quad([c(0,0,1),c(1,0,1),c(1,1,1),c(0,1,1)],m);s.quad([c(0,1,0),c(1,1,0),c(1,0,0),c(0,0,0)],m)
        s.quad([c(0,0,0),c(1,0,0),c(1,0,1),c(0,0,1)],m);s.quad([c(1,1,0),c(0,1,0),c(0,1,1),c(1,1,1)],m);s.quad([c(0,1,0),c(0,0,0),c(0,0,1),c(0,1,1)],m);s.quad([c(1,0,0),c(1,1,0),c(1,1,1),c(1,0,1)],m)
    def prism(s,x0,x1,ys,lo,hi,m,top=None):
        for a,b in zip(ys[:-1],ys[1:]):
            for x in(x0,x1):s.quad([(x,a,lo(a)),(x,b,lo(b)),(x,b,hi(b)),(x,a,hi(a))],m)
            s.quad([(x0,a,hi(a)),(x1,a,hi(a)),(x1,b,hi(b)),(x0,b,hi(b))],top or m)
        for y in(ys[0],ys[-1]):s.quad([(x0,y,lo(y)),(x1,y,lo(y)),(x1,y,hi(y)),(x0,y,hi(y))],m)
    def make(s,name,smooth=False):
        o=new(name,s.v,s.f,None,smooth,uv=s.uv)
        for m in s.mats:o.data.materials.append(m)
        o.data.polygons.foreach_set('material_index',s.m);return o
def tube(name,pts,r,m,cyc=False,n=3):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=n;c.use_fill_caps=True;sp=c.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=cyc
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    c.materials.append(m);o=bpy.data.objects.new(name,c);sc().objects.link(o);return o
def tx(name,im,emit=0,rough=.6,coat=0):
    p=TX+name+'.png';im.save(p);m=mat(name,p,rough=rough,coat=coat)
    if emit:
        nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0];nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def tiletex(name,c1,g,n=8,m=4,seed=0,rough=.22,scale=1.):
    """repeats every metre"""
    q=np.random.default_rng(seed);S=768;a=np.zeros((S,S,3));w,h=S//m,S//n
    for j in range(n):
        for i in range(-1,m+1):
            x=int((i+.5*(j%2))*w);c=np.array(c1)*q.uniform(.93,1.05);a[j*h:(j+1)*h,max(0,x):max(0,min(S,x+w))]=c
            a[j*h:(j+1)*h,max(0,x):max(0,x+5)]=g
        a[j*h:j*h+5]=g
    return tx(name,Image.fromarray(np.clip(a,0,255).astype(np.uint8)),rough=rough,coat=.35)
W=type('W',(),{})()
def signs():
    def s(name,w,h,bg,items,emit=.7):
        im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
        for x,y,t,sz,c in items:d.text((x,y),t,font=font(sz),fill=c,anchor='mm')
        return im,d
    wh=(238,234,222);bk=(26,28,30)
    im,d=s('d',1600,300,bk,[(680,155,'DOWNTOWN TRAINS',112,wh)]);d.polygon([(1400,60),(1440,60),(1440,170),(1490,170),(1420,250),(1350,170),(1400,170)],fill=wh);W.sdown=tx('s_down',im,.8)
    im,d=s('e',1600,300,bk,[(640,155,'STREET + OFFICES',108,wh)]);d.polygon([(1400,250),(1440,250),(1440,140),(1490,140),(1420,60),(1350,140),(1400,140)],fill=wh);W.sup=tx('s_up',im,.8)
    im,d=s('n',700,900,wh,[(350,690,'NO SMOKING',96,(170,30,20)),(350,790,'ANYWHERE. EVER.',58,bk)])
    d.rectangle((150,300,480,345),fill=(120,118,112));d.rectangle((485,300,540,345),fill=(200,90,30))
    for k in range(3):d.arc((500+k*14,170+k*8,560+k*14,290),90,300,fill=(120,118,112),width=10)
    d.ellipse((90,60,610,580),outline=(178,30,20),width=46);d.line((170,140,530,500),fill=(178,30,20),width=46);W.nosmoke=tx('s_nosmoke',im,.12)
    im,d=s('h',900,500,(206,160,40),[(450,150,'HOLD THE HANDRAIL',76,bk),(450,270,'STAND TO THE RIGHT',76,bk),(450,390,'NO GO-KARTS',100,(150,24,14))]);W.rules=tx('s_rules',im,.10)
    im,d=s('p',1600,300,bk,[(800,155,'PLATFORM 2     DOWNTOWN',112,wh)]);W.splat=tx('s_plat',im,.8)
    im,d=s('a1',800,1200,(70,104,112),[(400,960,'FRESH FISH',118,wh),(400,1080,'grilled daily',70,wh)]);d.ellipse((150,330,620,640),fill=(196,186,166));d.polygon([(590,485),(740,350),(740,620)],fill=(196,186,166));d.ellipse((240,430,285,475),fill=bk);W.ad1=tx('s_ad1',im,.15)
    im,d=s('a2',800,1200,(196,184,160),[(400,240,'STILL',150,bk),(400,400,'SMOKING?',150,(168,50,24)),(400,1060,'Call someone.',76,bk)]);d.rectangle((180,680,520,760),fill=wh,outline=bk,width=5);d.rectangle((520,680,640,760),fill=(200,120,60),outline=bk,width=5);W.ad2=tx('s_ad2',im,.15)
    im,d=s('a3',800,1200,(52,60,72),[(400,300,'WALK.',190,wh),(400,480,"It's a subway.",84,wh)]);d.ellipse((350,640,450,740),fill=(200,150,60));d.rectangle((360,750,440,950),fill=(200,150,60));d.line((380,950,330,1120),fill=(200,150,60),width=36);d.line((420,950,480,1120),fill=(200,150,60),width=36);W.ad3=tx('s_ad3',im,.15)
    im,d=s('cc',900,240,(226,222,210),[(450,120,'COMPANY CAR',118,bk)]);W.plate=tx('s_plate',im,.05)
    im,d=s('no',400,400,(232,228,216),[(200,205,'40',250,bk)]);W.num=tx('s_num',im,.0)
    im=Image.new('RGB',(256,64),(140,140,140));W.dummy=None
def station():
    signs();S=W
    tile=tiletex('t_wall',(208,203,188),(140,136,126),8,4,1);band=tiletex('t_band',(62,92,90),(40,56,56),8,4,2)
    S.floor=noise_mat('terr',(.13,.125,.115),(.27,.255,.23),38,.34,.05,.42,.58,coat=.12);S.conc=noise_mat('sconc',(.26,.25,.235),(.33,.32,.30),3,.85,.2);S.ceil=mat('sceil',color=(.42,.41,.38),rough=.9)
    S.steel=mat('ssteel',color=(.50,.50,.49),rough=.32,metal=1);S.dsteel=mat('sdst',color=(.16,.165,.17),rough=.42,metal=.6);S.rub=mat('srub',color=(.018,.018,.02),rough=.45,coat=.2);S.dark=mat('sdark',color=(.03,.03,.032),rough=.6);S.yel=noise_mat('syel',(.50,.36,.07),(.42,.29,.05),40,.6)
    S.lamp=emis(mat('slamp',color=(.8,.8,.75)),(1,.90,.74),5.5)
    m=MB();wall=lambda p,mt=tile:m.quad(p,mt)
    def wl(x,y0,y1,z0,h):   # tiled wall with a coloured band
        for a,b,mt in((0,1.0,tile),(1.0,1.25,band),(1.25,h,tile)):m.quad([(x,y0,z0+a),(x,y1,z0+a),(x,y1,z0+b),(x,y0,z0+b)],mt)
    # concourse
    CH=3.4;m.quad([(-5,0,0),(5,0,0),(5,18,0),(-5,18,0)],S.floor);m.quad([(-5,-2,CH),(-5,18,CH),(5,18,CH),(5,-2,CH)],S.ceil);wl(-5,0,18,0,CH);wl(5,0,18,0,CH)
    for g in(-1,1):m.quad([(g*3.1,0,0),(g*5,0,0),(g*5,0,CH),(g*3.1,0,CH)],tile)
    for x in(-3.6,3.6):
        for y in(3.,8.,13.):m.box(x-.22,x+.22,y-.22,y+.22,0,CH,tile);m.box(x-.225,x+.225,y-.225,y+.225,1.0,1.25,band)
    for y in(4,9,14):
        for x in(-2,2):m.box(x-.09,x+.09,y-1.6,y+1.6,CH-.09,CH-.02,S.lamp)
    # street end: open portal with mullions
    m.quad([(-5,18,2.9),(5,18,2.9),(5,18,CH),(-5,18,CH)],S.conc)
    for x in(-5,-3,3,5):m.box(x-.08,x+.08,17.9,18.1,0,2.9,S.dsteel)
    # escalator well
    ys=[0,-2,-L-1.66]
    cz=lambda y:CH if y>=-2 else CH-(-2-y)*TAN
    for g in(-1,1):
        x=g*3.1;yy=[0.]+[-i*L/14 for i in range(1,15)]+[-L-1.66]
        for a,b in zip(yy[:-1],yy[1:]):m.quad([(x,a,line(a)-.4),(x,b,line(b)-.4),(x,b,cz(b)),(x,a,cz(a))],tile,[(a,line(a)),(b,line(b)),(b,cz(b)),(a,cz(a))])
    m.quad([(-3.1,-2,CH),(3.1,-2,CH),(3.1,-L-1.66,cz(-L-1.66)),(-3.1,-L-1.66,cz(-L-1.66))],S.ceil)
    for i in range(5):
        y=-1.2-i*2.3;z=cz(y)-.06
        for x in(-1.6,1.6):m.quad([(x-.45,y+.12,z),(x+.45,y+.12,z),(x+.45,y-.12,cz(y-.24)-.06),(x-.45,y-.12,cz(y-.24)-.06)],S.lamp)
    # balustrades, handrails
    fine=[1.3,1.0,0]+[-i*L/6 for i in range(1,7)]+[-L-1.0,-L-1.3];rail=lambda y:line(y)+.92
    S.rails=[]
    for x in(-2.85,-.95,.95,2.85):
        m.prism(x-.20,x+.20,fine,lambda y:line(y)-.5,lambda y:line(y)+.80,S.dsteel,S.steel)
        for q in(-.16,.16):
            pts=[(x+q,1.15,.30),(x+q,1.34,.45),(x+q,1.42,.62),(x+q,1.36,.80),(x+q,1.15,.92)]+[(x+q,y,rail(y)) for y in fine[2:-1]]+[(x+q,-L-1.15,PZ+.92),(x+q,-L-1.36,PZ+.80),(x+q,-L-1.42,PZ+.62),(x+q,-L-1.34,PZ+.45),(x+q,-L-1.15,PZ+.30)];tube('hr',pts,.036,S.rub)
    for x in(-1.9,0,1.9):
        for y0,z in((0,.004),(-L-1.2,PZ+.004)):m.box(x-.75,x+.75,y0,y0+1.2,z-.02,z,S.steel);m.box(x-.75,x+.75,y0 if z>-1 else y0+1.12,y0+.08 if z>-1 else y0+1.2,z,z+.003,S.yel)
    # platform
    PH=3.6;a,b=-L-1.2,-64;m.quad([(-5,b,PZ),(3.42,b,PZ),(3.42,a,PZ),(-5,a,PZ)],S.floor);m.box(3.0,3.42,b,a,PZ,PZ+.006,S.yel);m.quad([(-5,-L-1.66,PZ+PH),(7,-L-1.66,PZ+PH),(7,b,PZ+PH),(-5,b,PZ+PH)],S.ceil)
    wl(-5,b,a+.0,PZ,PH);wl(6.9,b,a,PZ,PH);m.quad([(-5,b,PZ),(7,b,PZ),(7,b,PZ+PH),(-5,b,PZ+PH)],S.dark);m.quad([(3.42,b,PZ-1),(7,b,PZ-1),(7,a,PZ-1),(3.42,a,PZ-1)],S.dark)
    for x0,x1 in((-5,-3.1),(3.1,7)):m.quad([(x0,a,PZ-1),(x1,a,PZ-1),(x1,a,PZ+PH),(x0,a,PZ+PH)],tile)
    for y in np.arange(-16,-62,-6):m.box(-3.5,-3.1,y-.2,y+.2,PZ,PZ+PH,tile);m.box(-3.505,-3.095,y-.205,y+.205,PZ+1,PZ+1.25,band);m.box(-.09,.09,y-1.5-3,y+1.5-3,PZ+PH-.1,PZ+PH-.02,S.lamp);m.box(2.3,2.46,y-1.5,y+1.5,PZ+PH-.1,PZ+PH-.02,S.lamp)
    # benches
    wd=noise_mat('bwood',(.22,.13,.07),(.15,.085,.045),6,.4,.05,coat=.2)
    for y in(-20,-32,-44):m.box(-4.95,-4.45,y-1,y+1,PZ+.40,PZ+.46,wd);m.box(-4.8,-4.6,y-.8,y-.7,PZ,PZ+.4,S.dsteel);m.box(-4.8,-4.6,y+.7,y+.8,PZ,PZ+.4,S.dsteel)
    def pic(mt,p0,u,w,h,fr=True):   # sign: bottom-left corner, direction of text, size
        p0=Vector(p0);u=Vector(u);n=u.cross(Vector((0,0,1)));up=Vector((0,0,h))
        if fr:
            q=p0-u*.04-Vector((0,0,.04))-n*.0;m.quad([q+n*.012,q+u*(w+.08)+n*.012,q+u*(w+.08)+up+Vector((0,0,.08))+n*.012,q+up+Vector((0,0,.08))+n*.012],S.dsteel)
        m.quad([p0+n*.02,p0+u*w+n*.02,p0+u*w+up+n*.02,p0+up+n*.02],mt,[(0,0),(1,0),(1,1),(0,1)])
    # +y facing (seen when going down): text runs towards -x
    pic(S.sdown,(1.6,.12,2.72),(-1,0,0),3.2,.6);m.box(-1.64,1.64,.0,.10,2.68,3.36,S.dsteel);pic(S.sup,(-1.6,-.02,2.72),(1,0,0),3.2,.6)
    pic(S.rules,(4.75,.0,1.45),(-1,0,0),1.4,.78);pic(S.nosmoke,(-3.45,.0,1.45),(-1,0,0),.8,1.03)
    ads=[S.ad1,S.ad2,S.ad3,S.nosmoke]
    for i,y in enumerate((5.5,10.5,15)):pic(ads[i%4],(-5,y+.5,1.35),(0,-1,0),.95,1.43);pic(ads[(i+1)%4],(5,y-.5,1.35),(0,1,0),.95,1.43)
    for i,y in enumerate(np.arange(-14.5,-60,-4.5)):pic(ads[(i+1)%4],(-5,y+.5,PZ+1.35),(0,-1,0),.95,1.43 if (i+1)%4!=3 else 1.22)
    for y in(-19.5,-34):m.box(-1.7,1.7,y-.06,y+.06,PZ+2.75,PZ+3.45,S.dsteel);pic(S.splat,(1.6,y+.06,PZ+2.8),(-1,0,0),3.2,.6);pic(S.splat,(-1.6,y-.06,PZ+2.8),(1,0,0),3.2,.6)
    S.stat=m.make('station')
    # street backdrop
    im=Image.new('RGB',(1024,384));d=ImageDraw.Draw(im)
    for i in range(384):u=i/384;d.line((0,i,1024,i),fill=tuple(int(a*(1-u)+b*u) for a,b in zip((250,206,150),(255,176,96))))
    q=random.Random(2)
    x=0
    while x<1024:w_=q.randint(50,120);h_=q.randint(120,300);d.rectangle((x,384-h_,x+w_,384),fill=(206+q.randint(-12,12),146,100));x+=w_
    quad('pave',[(-20,18,-.01),(20,18,-.01),(20,26,-.01),(-20,26,-.01)],S.conc);S.back=quad('back',[(18,25,-.5),(-18,25,-.5),(-18,25,9),(18,25,9)],tx('s_back',im.filter(ImageFilter.GaussianBlur(9)),.72));S.back.visible_shadow=False
    # moving steps
    S.lanes=[];st=mat('estep',color=(.30,.30,.30),rough=.38,metal=.7);nt=st.node_tree;b_=nt.nodes['Principled BSDF'];c=nt.nodes.new('ShaderNodeTexCoord');w_=nt.nodes.new('ShaderNodeTexWave');w_.bands_direction='X';w_.inputs['Scale'].default_value=16;nt.links.new(c.outputs['Object'],w_.inputs[0]);u_=nt.nodes.new('ShaderNodeBump');u_.inputs['Strength'].default_value=.7;u_.inputs['Distance'].default_value=.006;nt.links.new(w_.outputs[1],u_.inputs['Height']);nt.links.new(u_.outputs[0],b_.inputs['Normal'])
    r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.05,.05,.052,1);r.color_ramp.elements[1].color=(.36,.36,.355,1);nt.links.new(w_.outputs[1],r.inputs[0]);nt.links.new(r.outputs[0],b_.inputs['Base Color'])
    for x in(-1.9,0,1.9):
        n=30;vs=[];fs=[];mi=[]
        for i in range(n):
            b=len(vs);vs+=[(0,0,0)]*12;fs+=[(b,b+1,b+2,b+3),(b+4,b+5,b+1,b),(b+6,b+7,b+8,b+9)];mi+=[0,0,1]
        o=new('steps',vs,fs,None);o.data.materials.append(st);o.data.materials.append(S.yel);o.data.polygons.foreach_set('material_index',mi);S.lanes.append((o,x))
SD=.4;SR=SD*TAN
def steps(off):
    """off: 3 numbers, metres travelled downwards (horizontal) by each lane"""
    cl=lambda z:max(PZ-.003,min(-.003,z))
    for (o,x),q in zip(W.lanes,off):
        q=q%SD;V_=[]
        for k in range(-2,28):
            y0=-(k*SD+q);y1=y0-SD;z=cl(y0*TAN);zn=cl(y1*TAN)-.02;l,r=x-.70,x+.70
            V_+=[(l,y1,z),(r,y1,z),(r,y0,z),(l,y0,z),(l,y1,zn),(r,y1,zn),(l,y1,z+.001),(r,y1,z+.001),(r,y1+.028,z+.001),(l,y1+.028,z+.001),(x,y0,z),(x,y0,z)]
        o.data.vertices.foreach_set('co',np.array(V_,np.float32).ravel());o.data.update()
def onstep(k,q):
    """a standing spot in the middle of step k: (y,z)"""
    q0=q%SD;j=k+int(q//SD);y=-(j*SD+q0+SD/2);return y,max(PZ,min(0,(y+SD/2)*TAN))
def train():
    S=W;n0=set(bpy.context.scene.objects);sil=mat('tsil',color=(.42,.43,.44),rough=.35,metal=.75);strp=mat('tstr',color=(.10,.22,.22),rough=.4,coat=.4);inn=mat('tinn',color=(.56,.55,.51),rough=.5);seat=mat('tseat',color=(.12,.21,.22),rough=.45,coat=.2);fl=noise_mat('tfl',(.09,.09,.092),(.15,.15,.15),60,.5,.1);gl=glassy('tgl',(.80,.84,.84),.12)
    X0,X1=3.52,6.32;Y0,Y1=-61.,-13.;H_=2.35;m=MB();g=MB();S.TX=(X0,X1);z=PZ
    m.box(X0,X1,Y0,Y1,z-.35,z,fl);m.quad([(X0,Y0,z+H_),(X0,Y1,z+H_),(X1,Y1,z+H_),(X1,Y0,z+H_)],inn);m.box(X0+.0,X1,Y0,Y1,z+H_+.1,z+H_+.5,sil)
    m.box(X0,X1,Y1-.08,Y1,z,z+H_+.1,sil)
    S.doors=[-15.5-3.75*i for i in range(12)];S.D0=S.doors[2]
    for side,(x0,x1) in enumerate(((X0,X0+.07),(X1-.07,X1))):
        e=Y1
        for y in S.doors+[None]:
            a=e;b=(y+.75) if y is not None else Y0;out=x0 if side==0 else x1
            # panel between doors with a window
            m.box(x0,x1,b,a,z-.3,z+.85,inn);m.box(x0,x1,b,a,z+1.75,z+H_+.1,inn);q=.18
            m.box(x0,x1,a-q,a,z+.85,z+1.75,inn);m.box(x0,x1,b,b+q,z+.85,z+1.75,inn);g.quad([((x0+x1)/2,a-q,z+.85),((x0+x1)/2,b+q,z+.85),((x0+x1)/2,b+q,z+1.75),((x0+x1)/2,a-q,z+1.75)],gl)
            sx_=out-.006 if side==0 else out+.006
            m.quad([(sx_,a,z-.35),(sx_,b,z-.35),(sx_,b,z+.85),(sx_,a,z+.85)],sil);m.quad([(sx_,a,z+1.75),(sx_,b,z+1.75),(sx_,b,z+H_+.5),(sx_,a,z+H_+.5)],sil);m.quad([(sx_-(.004 if side==0 else -.004),a,z+.45),(sx_-(.004 if side==0 else -.004),b,z+.45),(sx_-(.004 if side==0 else -.004),b,z+.70),(sx_-(.004 if side==0 else -.004),a,z+.70)],strp)
            for u,v in((a-q,a),(b,b+q)):m.quad([(sx_,u,z+.85),(sx_,v,z+.85),(sx_,v,z+1.75),(sx_,u,z+1.75)],sil)
            # bench
            if a-b>1.2:
                bx0,bx1=(x1,x1+.42) if side==0 else (x0-.42,x0);m.box(bx0,bx1,b+.25,a-.25,z+.40,z+.47,seat);m.box(bx0+(.0 if side==0 else .34),bx1-(.34 if side==0 else 0),b+.25,a-.25,z+.47,z+.86,seat);m.box(bx0+.05,bx1-.05,b+.3,a-.3,z,z+.4,inn)
            if y is None:break
            e=y-.75;m.box(x0,x1,y-.75,y+.75,z+2.05,z+H_+.1,inn);m.quad([(sx_,y-.75,z+2.05),(sx_,y+.75,z+2.05),(sx_,y+.75,z+H_+.5),(sx_,y-.75,z+H_+.5)],sil)
            if side==0 and y==S.D0:continue
            for k in(0,1):
                a_,b_=(y,y+.75) if k else (y-.75,y);dm=(x0+x1)/2;m.box(dm-.02,dm+.02,a_,b_,z,z+.75,sil);m.box(dm-.02,dm+.02,a_,b_,z+1.75,z+2.05,sil);m.box(dm-.02,dm+.02,a_,a_+.12,z+.75,z+1.75,sil);m.box(dm-.02,dm+.02,b_-.12,b_,z+.75,z+1.75,sil);g.quad([(dm,a_,z+.75),(dm,b_,z+.75),(dm,b_,z+1.75),(dm,a_,z+1.75)],gl)
    for y in np.arange(Y1-1.2,Y0,-1.9):m.box(4.86,4.98,y-.75,y+.75,z+H_-.04,z+H_-.005,S.lamp)
    po=mat('tpole',color=(.62,.62,.60),rough=.2,metal=1)
    for x in(4.12,5.72):tube('hb',[(x,Y1-.2,z+1.98),(x,Y0,z+1.98)],.016,po)
    S.poles=[]
    for y in S.doors:
        for x in(4.02,5.82):
            for q in(-.95,.95):S.poles.append(tube('po',[(x,y+q,z),(x,y+q,z+H_)],.017,po))
    m.box(X0,X1,Y0,Y0+.05,z,z+H_,inn)
    ads=[S.ad2,S.nosmoke,S.ad1,S.ad3]     # over the windows
    for i,y in enumerate(S.doors[:-1]):
        c=y-1.875;mt=S.nosmoke if i%2 else S.ad2
        for x,s_ in((X1-.075,1),(X0+.075,-1)):
            w=.34;p=[(x,c+s_*-w/2,z+1.80),(x,c+s_*w/2,z+1.80),(x,c+s_*w/2,z+2.24),(x,c+s_*-w/2,z+2.24)];m.quad(p,mt,[(0,0),(1,0),(1,1),(0,1)])
    m.make('train');o=g.make('tglass');o.visible_shadow=False
    S.dl=[]
    for k in(0,1):
        q=MB();a_,b_=(0,.75) if k else (-.75,0);q.box(-.02,.02,a_,b_,0,.75,sil);q.box(-.02,.02,a_,b_,1.75,2.05,sil);q.box(-.02,.02,a_,a_+.12,.75,1.75,sil);q.box(-.02,.02,b_-.12,b_,.75,1.75,sil);q.quad([(0,a_,.75),(0,b_,.75),(0,b_,1.75),(0,a_,1.75)],gl);S.dl.append(q.make('dleaf'))
    # lights rushing past in the tunnel
    S.tun=[]
    q=MB()
    for i in range(24):q.box(6.75,6.8,-i*6-.35,-i*6+.35,PZ+1.9,PZ+2.0,S.lamp)
    S.tun.append(q.make('tunl'));q=MB();q.quad([(6.62,Y0,PZ-1),(6.62,Y1,PZ-1),(6.62,Y1,PZ+3),(6.62,Y0,PZ+3)],S.dark);S.tw=q.make('tunw');q=MB();q.quad([(3.3,Y0,PZ-1),(3.3,Y1,PZ-1),(3.3,Y1,PZ+3),(3.3,Y0,PZ+3)],S.dark);S.tw2=q.make('tunw2')
    S.train=[o for o in bpy.context.scene.objects if o not in n0]
def doors(o):   # 0 closed .. 1 open
    for k,d in enumerate(W.dl):d.location=(3.555,W.D0+(1 if k else -1)*.72*o,PZ)
class Kart:
    def __init__(s):
        s.e=bpy.data.objects.new('kart',None);sc().objects.link(s.e);red=mat('kred',color=(.50,.035,.018),rough=.22,coat=.9);fr=mat('kfr',color=(.045,.045,.05),rough=.35,metal=.7);s.ob=[];st=W.steel;blk=W.rub
        def P(o,ix=3):o.parent=s.e;o.pass_index=ix;s.ob.append(o);return o
        def loft(name,secs,m,ix=3):    # sections (y,halfwidth,z0,z1), rounded box
            vs=[];n=20
            for y,w,z0,z1 in secs:
                for i in range(n):
                    a=2*math.pi*i/n;c,q=math.cos(a),math.sin(a);e=.55;vs.append((w*math.copysign(abs(c)**e,c),y,(z0+z1)/2+(z1-z0)/2*math.copysign(abs(q)**e,q)))
            fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(secs)-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(len(vs)-n,len(vs)))];return P(new(name,vs,fs,m,True),ix)
        loft('nose',[(-1.02,.20,.09,.16),(-1.00,.34,.07,.22),(-.90,.42,.06,.29),(-.74,.38,.07,.36),(-.56,.27,.10,.42),(-.46,.24,.12,.44)],red)
        for g in(-1,1):
            o=loft('pod',[(-.36,.05,.09,.15),(-.33,.085,.07,.24),(-.10,.10,.07,.28),(.25,.10,.07,.28),(.33,.07,.09,.22)],red);o.location=(g*.42,0,0)
        P(box('pan',-.30,.30,-.86,.66,.055,.075,fr))
        for g in(-1,1):P(tube('rl',[(g*.30,-.86,.10),(g*.32,.0,.10),(g*.30,.74,.10)],.018,fr))
        P(tube('fb',[(-.40,-.92,.16),(-.36,-1.09,.16),(.36,-1.09,.16),(.40,-.92,.16)],.022,st));P(tube('rb',[(-.50,.62,.16),(-.50,.86,.17),(.50,.86,.17),(.50,.62,.16)],.022,st));P(tube('ax',[(-.5,.60,.15),(.5,.60,.15)],.018,st));P(tube('ax2',[(-.48,-.62,.13),(.48,-.62,.13)],.016,st))
        P(box('seat',-.21,.21,.10,.46,.10,.17,blk,.03));o=P(box('seatb',-.22,.22,.43,.50,.12,.62,blk,.03));o.rotation_euler=(0,0,0)
        for g in(-1,1):P(box('ss',g*.215-.02,g*.215+.02,.14,.48,.12,.34,blk,.015))
        P(box('eng',-.05,.27,.56,.80,.12,.40,W.dsteel,.02))
        for i in range(5):P(box('fin',-.07,.29,.55,.81,.30+i*.028,.312+i*.028,st))
        P(tube('exh',[(-.05,.66,.20),(-.16,.68,.20),(-.24,.76,.24),(-.26,1.0,.30)],.034,st));s.exh=Vector((-.26,1.02,.31))
        o=P(quad('num',[(-.15,-.735,.372),(.15,-.735,.372),(.12,-.57,.425),(-.12,-.57,.425)],W.num));o2=P(quad('plate',[(.27,.885,.20),(-.27,.885,.20),(-.27,.885,.35),(.27,.885,.35)],W.plate));P(box('plb',-.28,.28,.862,.882,.19,.36,fr))
        # steering
        s.sw=bpy.data.objects.new('sw',None);sc().objects.link(s.sw);s.sw.parent=s.e;s.swc=Vector((0,-.20,.585));a=math.radians(28)
        s.swr=Matrix.Translation(s.swc)@Matrix.Rotation(-(math.pi/2-a)*1,4,'X')
        n=36;o=tube('rim',[(.145*math.cos(2*math.pi*i/n),.145*math.sin(2*math.pi*i/n),0) for i in range(n)],.0135,blk,True);o.parent=s.sw;o.pass_index=2;s.ob.append(o)
        for k in range(3):q=-math.pi/2+k*2*math.pi/3;o=tube('spk',[(0,0,0),(.14*math.cos(q),.14*math.sin(q),0)],.009,st);o.parent=s.sw;o.pass_index=2;s.ob.append(o)
        P(tube('col',[tuple(s.swc),(0,-.55,.25)],.012,st))
        s.wh=[]
        def wheel(x,y,r,w):
            pr=[(r*.52,-w/2),(r*.90,-w/2),(r,-w/2+.025),(r,w/2-.025),(r*.90,w/2),(r*.52,w/2)];n=32;vs=[(z,q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n)) for q,z in pr for i in range(n)];o=new('tyre',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)],blk,True);P(o)
            h=cyl('hub',r*.53,-w*.36,w*.36,0,0,st,20);h.rotation_euler=(0,math.pi/2,0);h.parent=o;h.pass_index=3;s.ob.append(h)
            for k in range(5):
                q=2*math.pi*k/5
                for sd in(-1,1):b=box('b',sd*w*.36-.008,sd*w*.36+.008,r*.30*math.cos(q)-.014,r*.30*math.cos(q)+.014,r*.30*math.sin(q)-.014,r*.30*math.sin(q)+.014,W.dark);b.parent=o;b.pass_index=3;s.ob.append(b)
            s.wh.append((o,Vector((x,y,r)),r))
        for g in(-1,1):wheel(g*.47,-.62,.135,.13);wheel(g*.47,.60,.15,.17)
    def at(s,K,roll=0,steer=0):
        s.K=K;s.e.matrix_world=K;s.sw.matrix_local=s.swr@Matrix.Rotation(math.radians(steer*2.2),4,'Z')
        for i,(o,p,r) in enumerate(s.wh):o.matrix_local=Matrix.Translation(p)@Matrix.Rotation(math.radians(-steer) if p.y<0 else 0,4,'Z')@Matrix.Rotation(roll/r,4,'X')
        for o in s.ob:o.hide_render=False
    def show(s,v):
        for o in s.ob:o.hide_render=not v
    def rim(s,ang):   # world point on the steering wheel
        return s.K@s.swr@Vector((.145*math.cos(ang),.145*math.sin(ang),0))
