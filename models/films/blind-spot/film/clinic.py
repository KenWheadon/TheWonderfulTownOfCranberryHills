"""The eye clinic of Blind Spot: one room far from the street. The street door is in the wall at y=Y0 (looking -Y shows it).
C=clinic() builds it. C.ob all objects, C.door the glass door (hinged), Rug() a carpet that unrolls, Puddle() beans on the floor, Bottle() eye drops, Ball() a loose eyeball."""
from cast import *
from street import MB,sign
import cast2 as c2
CX=200.;Y0,Y1,XA,XB,HT=-4.2,3.3,-2.7,2.7,2.85
DX=(-1.55,-.55)                      # the door opening
P=lambda x,y,z=0:Vector((CX+x,y,z))
CH=(1.15,Y0+.012,1.52)              # middle of the eye chart
ROWS=['E','F P','T O Z','L P E D','P E C F D','G U M M Y B E A R S O L D O U T']
def chart_tex():
    W_,H_=900,1300;im=Image.new('RGB',(W_,H_),(250,248,240));d=ImageDraw.Draw(im);d.rectangle((10,10,W_-11,H_-11),outline=(30,30,34),width=8);y=60
    for t,sz in zip(['E','F  P','T  O  Z','L  P  E  D','P  E  C  F  D'],(400,230,150,105,74)):
        d.text((W_/2,y+sz*.44),t,font=font(sz),fill=(16,16,20),anchor='mm');y+=sz*.92+34
    d.rectangle((90,y-4,W_-90,y+6),fill=(40,140,70));y+=34
    d.text((W_/2,y+20),'E D F C Z P T O L F D P C E Z',font=font(38),fill=(16,16,20),anchor='mm');im.save(TX+'chart.png')
class Set2:pass
def clinic(backdrop=None):
    before=set(bpy.data.objects);G=Set2();chart_tex()
    wl=mat('cwall',color=(.50,.60,.55),rough=.9,bump=.1,bumpscale=60);wu=mat('cwallu',color=(.66,.64,.57),rough=.9,bump=.1,bumpscale=60);tr=mat('ctrim',color=(.74,.72,.66),rough=.45,coat=.2);al=mat('calu',color=(.10,.11,.12),rough=.4,metal=.4)
    f1=noise_mat('cfl1',(.50,.48,.43),(.56,.54,.48),3,.28,.03,coat=.35);f2=noise_mat('cfl2',(.20,.34,.32),(.24,.39,.36),3,.28,.03,coat=.35);wd=noise_mat('cwood',(.30,.19,.10),(.40,.26,.145),6,.4,.15,coat=.3);wt=mat('cwhite',color=(.75,.74,.70),rough=.4,coat=.3);st=mat('csteel',color=(.55,.55,.56),rough=.25,metal=1)
    b=MB();T=.45;nx=int((XB-XA)/T);ny=int((Y1-Y0)/T)+1
    for i in range(nx):
        for j in range(ny):b.poly([(CX+XA+i*T,Y0+j*T,0),(CX+XA+(i+1)*T,Y0+j*T,0),(CX+XA+(i+1)*T,min(Y1,Y0+(j+1)*T),0),(CX+XA+i*T,min(Y1,Y0+(j+1)*T),0)],f1 if (i+j)%2 else f2)
    b.done('cfloor')
    b=MB()
    def wall(x0,x1,y0,y1):b.box(CX+x0,CX+x1,y0,y1,0,1.05,wl);b.box(CX+x0,CX+x1,y0,y1,1.05,HT,wu)
    wall(XA-.15,XA,Y0,Y1);wall(XB,XB+.15,Y0,Y1);wall(XA,XB,Y1,Y1+.15);wall(.05,XB,Y0-.12,Y0)
    b.box(CX+XA,CX+.05,Y0-.12,Y0,2.55,HT,wu);b.box(CX+XA,CX+DX[0]-.05,Y0-.12,Y0,0,.40,wl);b.box(CX+DX[1]+.05,CX+.05,Y0-.12,Y0,0,.40,wl)
    for x in(XA,XB-.02):b.box(CX+x,CX+x+.02,Y0,Y1,0,.11,tr);b.box(CX+x,CX+x+.02,Y0,Y1,1.03,1.08,tr)
    b.box(CX+XA,CX+XB,Y1-.02,Y1,0,.11,tr);b.box(CX+XA,CX+XB,Y1-.02,Y1,1.03,1.08,tr);b.box(CX+.05,CX+XB,Y0,Y0+.02,1.03,1.06,tr);b.box(CX+.05,CX+XB,Y0,Y0+.02,0,.11,tr)
    b.box(CX+XA-.15,CX+XB+.15,Y0-.12,Y1+.15,HT,HT+.1,wt);b.done('cwalls')
    b=MB()
    for x in(XA,DX[0]-.06,DX[1],.0):b.box(CX+x,CX+x+.06,Y0-.10,Y0-.02,0,2.55,al)
    b.box(CX+XA,CX+.05,Y0-.10,Y0-.02,2.30,2.36,al);b.box(CX+XA,CX+.05,Y0-.10,Y0-.02,2.50,2.56,al)
    for a,c in((XA,DX[0]),(DX[1],.05)):b.box(CX+a,CX+c,Y0-.10,Y0-.02,.40,.45,al)
    b.done('cframe');gl=glassy('cglass',(.93,.97,.96),.10,.02)
    for a,c in((XA+.06,DX[0]-.06),(DX[1]+.06,0)):quad('cg',[(CX+a,Y0-.06,.45),(CX+c,Y0-.06,.45),(CX+c,Y0-.06,2.3),(CX+a,Y0-.06,2.3)],gl)
    # the door swings about x=DX[1], opens outwards
    e=G.door=bpy.data.objects.new('cdoor',None);sc().objects.link(e);w=DX[1]-DX[0];b=MB();b.box(-w,-w+.07,-.02,.02,.02,2.28,al);b.box(-.07,0,-.02,.02,.02,2.28,al);b.box(-w,0,-.02,.02,.02,.16,al);b.box(-w,0,-.02,.02,2.20,2.28,al);b.box(-w+.04,-.04,.03,.05,1.0,1.04,st)
    for o in(b.done('cdf'),quad('cdg',[(-w+.07,0,.16),(-.07,0,.16),(-.07,0,2.2),(-w+.07,0,2.2)],gl)):o.parent=e
    e.location=P(DX[1],Y0-.06)
    # chart
    x,y,z=CH;ct=mat('chart',TX+'chart.png',rough=.6);G.chart=quad('chart',[(CX+x+.36,y+.012,z-.52),(CX+x-.36,y+.012,z-.52),(CX+x-.36,y+.012,z+.52),(CX+x+.36,y+.012,z+.52)],ct);box('chb',CX+x-.385,CX+x+.385,y-.005,y+.01,z-.545,z+.545,al)
    # reception desk against the right wall (screen right when you look at the door)
    b=MB();b.box(CX+XA+.02,CX+XA+.62,-2.9,-1.3,0,.98,wd);b.box(CX+XA,CX+XA+.68,-2.95,-1.25,.98,1.02,wt);b.done('cdesk').modifiers.new('b','BEVEL').width=.006
    mon=box('cmon',CX+XA+.12,CX+XA+.15,-2.75,-2.25,1.12,1.45,al,.006);box('cmons',CX+XA+.10,CX+XA+.17,-2.54,-2.46,1.02,1.2,al)
    for i in range(5):box('cpap',CX+XA+.30,CX+XA+.52,-1.75,-1.45,1.02+i*.004,1.0235+i*.004,wt)
    # signs
    def nofood(d,w,h):
        d.rectangle((10,10,w-11,h-11),outline=(170,30,24),width=12);d.text((w/2,h*.36),'NO FOOD',font=font(150),fill=(170,30,24),anchor='mm');d.text((w/2,h*.72),'NOT EVEN SOUP',font=font(74),fill=(40,40,44),anchor='mm')
    sign('nofood',.62,.34,nofood,(246,242,230));quad('nofood',[(CX+XA+.004,-.30,1.24),(CX+XA+.004,.46,1.24),(CX+XA+.004,.46,1.66),(CX+XA+.004,-.30,1.66)],mat('nofood',TX+'nofood.png',rough=.5))
    def blink_(d,w,h):
        d.ellipse((w*.12,h*.10,w*.88,h*.56),fill=(250,248,240),outline=(20,60,70),width=16);d.ellipse((w*.36,h*.15,w*.64,h*.51),fill=(196,160,50),outline=(60,44,14),width=10);d.ellipse((w*.445,h*.255,w*.555,h*.405),fill=(14,14,16))
        for k in range(7):a=math.pi*(.18+.64*k/6);d.line((w*.5-w*.36*math.cos(a),h*.33-h*.21*math.sin(a),w*.5-w*.45*math.cos(a),h*.33-h*.29*math.sin(a)),fill=(20,60,70),width=14)
        d.text((w/2,h*.70),'BLINK.',font=font(170),fill=(250,240,210),anchor='mm');d.text((w/2,h*.87),"IT'S FREE.",font=font(104),fill=(250,240,210),anchor='mm')
    sign('blink',.66,.82,blink_,(28,112,122));quad('blinkp',[(CX+XB-.004,.72,1.28),(CX+XB-.004,.06,1.28),(CX+XB-.004,.06,2.10),(CX+XB-.004,.72,2.10)],mat('blinkp',TX+'blink.png',rough=.5))
    # spectacle shelves on the back wall and the left wall
    fr=[mat('fr%d'%i,color=c,rough=.25,coat=.6) for i,c in enumerate([(.02,.02,.025),(.30,.10,.03),(.45,.02,.03),(.05,.12,.30),(.50,.34,.10),(.60,.58,.54)])];lens=glassy('clens',(.85,.93,.95),.2,.02);R_=random.Random(3);G.specs=[]
    def specs(o,yaw,k,s=1.25):
        M_=Matrix.Translation(o)@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(s,4);r=R_.choice([.021,.024,.027]);m=fr[k%len(fr)];L=[]
        for g in(1,-1):
            bpy.ops.mesh.primitive_torus_add(major_segments=24,minor_segments=6,major_radius=r,minor_radius=.0032);q=bpy.context.object;q.matrix_world=M_@Matrix.Translation((g*.034,0,r))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((1.12,1,1,1));q.data.materials.append(m);q.data.shade_smooth();L.append(q)
            t=box('tmp',-.002,.002,0,.11,-.003,.003,m);t.matrix_world=M_@Matrix.Translation((g*.062,0,r+.006));L.append(t)
        t=box('brg',-.012,.012,-.002,.002,-.0025,.0025,m);t.matrix_world=M_@Matrix.Translation((0,0,r+.006));L.append(t);G.specs.append(L)
    b=MB()
    for z in(1.22,1.50,1.78,2.06):
        b.box(CX-2.3,CX+2.3,Y1-.20,Y1-.02,z-.02,z,wt)
        for i in range(17):specs((CX-2.16+i*.27,Y1-.13,z),0,R_.randrange(6))
    b.done('cshelf')
    # a row of waiting chairs along the left wall
    b=MB();cf=mat('cseat',color=(.62,.30,.10),rough=.5,coat=.2)
    for i in range(3):
        y=-1.9+i*.62;b.box(CX+XB-.62,CX+XB-.14,y-.25,y+.25,.42,.47,cf);b.box(CX+XB-.16,CX+XB-.10,y-.25,y+.25,.55,.95,cf)
        for a in(XB-.58,XB-.18):
            for q in(y-.2,y+.2):b.box(CX+a-.012,CX+a+.012,q-.012,q+.012,0,.42,st)
    b.done('cchairs').modifiers.new('b','BEVEL').width=.012
    # pavement and street behind the glass
    quad('cpave',[(CX-9,Y0-6,-.06),(CX+9,Y0-6,-.06),(CX+9,Y0-.12,-.06),(CX-9,Y0-.12,-.06)],noise_mat('cpave',(.42,.40,.36),(.52,.50,.46),3,.9,.2))
    b=MB();sw=noise_mat('cside',(.40,.36,.30),(.47,.43,.36),2,.9,.2);b.box(CX-7.2,CX-7,Y0-7,Y0-.1,-.1,8,sw)
    for i in range(3):b.box(CX-7,CX-6.97,Y0-6.2+i*2,Y0-4.8+i*2,.5,2.6,al)
    b.done('cside')
    if backdrop:
        m=bpy.data.materials.new('cback');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');em=nt.nodes.new('ShaderNodeEmission');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(backdrop);nt.links.new(t.outputs[0],em.inputs[0]);em.inputs[1].default_value=2.4;nt.links.new(em.outputs[0],o.inputs[0]);w=13.;h=w*9/16;q=quad('cback',[(CX+w/2-1,Y0-6,-1.3),(CX-w/2-1,Y0-6,-1.3),(CX-w/2-1,Y0-6,-1.3+h),(CX+w/2-1,Y0-6,-1.3+h)],m);q.visible_shadow=False;q.visible_diffuse=False
    def area(n,en,loc,tgt,sx,col):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,'AREA'));sc().objects.link(l);l.data.energy=en;l.data.size=sx;l.data.color=col;l.location=P(*loc);l.rotation_euler=(P(*tgt)-P(*loc)).to_track_quat('-Z','Y').to_euler();l.visible_camera=False;l.visible_glossy=False;return l
    area('ctop',85,(0,-.6,2.8),(0,-.6,0),3.6,(1,.95,.87));area('cwin',60,(-1.4,Y0+.05,1.7),(-.6,2,.9),2.0,(1,.90,.76));area('cbk',75,(0,2.9,2.5),(0,0,1.),2.4,(.86,.95,1))
    G.ob=[o for o in bpy.data.objects if o not in before];return G
class Rug:
    """red carpet: at(a,b,u,w) lies from floor point a, u metres unrolled towards b, the rest still a roll"""
    N=64
    def __init__(s,L=4.2,W=.95):
        s.L=L;s.W=W;H=1024;w=256;yy,xx=np.mgrid[0:H,0:w];im=np.zeros((H,w,3));im[:]=(118,14,18);e=np.minimum(xx,w-1-xx);im[(e>12)&(e<22)]=(206,164,74);im[(e>30)&(e<34)]=(206,164,74);dm=(abs((yy%128)-64)/64+abs(xx-w/2)/(w*.30));im[(dm<1)]=(76,10,16);im[(abs(dm-1)<.07)]=(206,164,74);im[dm<.35]=(206,164,74);n=np.random.default_rng(2).normal(1,.10,(H,w,1));Image.fromarray(np.clip(im*n,0,255).astype(np.uint8)).save(TX+'rug.png');m=mat('rug',TX+'rug.png',rough=.98,sheen=.4,bump=.5,bumpscale=300)
        n=s.N;s.o=new('rug',np.zeros((n*2,3)),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m,True,uv=[c for i in range(n-1) for c in((0,i/(n-1)),(1,i/(n-1)),(1,(i+1)/(n-1)),(0,(i+1)/(n-1)))]);k=s.o.modifiers.new('s','SOLIDIFY');k.thickness=.012;k.offset=1;s.show(False)
    def show(s,on=True):s.o.hide_render=not on
    def at(s,a,b,u,L=None,th=.012,dz=0):
        L=L or s.L;u=min(u,L);a=Vector((*a[:2],0));d=(Vector((*b[:2],0))-a).normalized();sd=Vector((-d.y,d.x,0));q=np.linspace(0,L,s.N);r0=math.sqrt(max(0,(L-u)*th/math.pi)+.0009) if u<L else 0;V=[]
        for x in q:
            if x<=u:p=a+d*x;z=.004
            else:
                rem=x-u;ang=0;r=r0;c=u;t=rem;tot=0
                # spiral inwards
                k=min(1,rem/max(1e-6,L-u));r=r0*math.sqrt(max(.02,1-k));ang=2*rem/(r0*(1+math.sqrt(max(.02,1-k))))
                p=a+d*(u+r*math.sin(ang));z=.004+r0-r*math.cos(ang)
            for g in(-1,1):V.append(tuple(p+sd*(g*s.W/2)+Vector((0,0,z+dz))))
        s.o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel());s.o.data.update();s.show();s.r=r0
class Puddle:
    """sauce and beans on the floor; grow(k) 0..1, or splash(t) from a point"""
    def __init__(s,n=34,seed=3,r=.20,spill=(0,0)):
        bm,sm_=c2._beans();rr=random.Random(seed);s.n=n;s.sauce=blob('psauce',sm_,seed+3,r);s.r=r;s.b=[]
        for i in range(n):
            o=bpy.data.objects.new('pbean',bm[i%4]);sc().objects.link(o);a=rr.uniform(0,6.28);q=r*.95*rr.uniform(0,1)**.6;s.b.append((o,q*math.cos(a),q*math.sin(a),rr.uniform(0,6.28),rr.uniform(0,1),rr.uniform(-.6,.6)))
        s.show(False)
    def show(s,on=True):
        s.sauce.hide_render=not on
        for q in s.b:q[0].hide_render=not on
    def drip(s,p,t,src,every=.12):
        """beans fall one after the other from world point src to the floor round p"""
        p=Vector(p);src=Vector(src);n=0
        for i,(o,x,y,a,u,w) in enumerate(s.b):
            q=t-i*every;T=math.sqrt(2*max(.01,src.z)/9.8);o.hide_render=q<0
            if q<0:continue
            f=min(1,q/T);e=Vector((p.x+x,p.y+y,.014));z=src.z-4.9*q*q if q<T else .014+.03*max(0,math.sin((q-T)/.12*math.pi))*(q<T+.12);o.matrix_world=Matrix.Translation((src.x+(e.x-src.x)*f,src.y+(e.y-src.y)*f,max(.014,z)))@Matrix.Rotation(a+(1-f)*9,4,'Z')@Matrix.Rotation(w+(1-f)*8,4,'X')@Matrix.Scale(1.15,4);n+=q>T
        k=min(1,n/s.n*1.1);s.sauce.hide_render=n==0;s.sauce.matrix_world=Matrix.Translation((p.x,p.y,.0015))@Matrix.Scale(max(.05,k**.5),4)
    def cover(s,a,b,u):
        """hide what the carpet from a towards b has already rolled over"""
        d=(Vector((*b[:2],0))-Vector((*a[:2],0))).normalized()
        for q in s.b:
            if (q[0].matrix_world.translation-Vector((*a[:2],0))).dot(d)<u:q[0].hide_render=True
    def splash(s,p,t,src,v,every=.012):
        """thrown out of the can: each bean flies from src with velocity about v and stays where it lands"""
        rr=random.Random(9);src=Vector(src);n=0
        for i,(o,x,y,a,u,w) in enumerate(s.b):
            vv=Vector(v)+Vector((rr.uniform(-1,1)*.7,rr.uniform(-1,1)*1.1,rr.uniform(-.3,.9)));q=t-i*every;o.hide_render=q<0
            if q<0:continue
            T=(vv.z+math.sqrt(vv.z**2+19.6*(src.z-.014)))/9.8;f=min(q,T);pp=src+vv*f;pp.z=src.z+vv.z*f-4.9*f*f;sl=(1-math.exp(-max(0,q-T)*9))*.10;pp+=Vector((vv.x,vv.y,0))*sl;o.matrix_world=Matrix.Translation((pp.x,pp.y,max(.014,pp.z)))@Matrix.Rotation(a+f*9,4,'Z')@Matrix.Rotation(w+(T-f)*9,4,'X')@Matrix.Scale(1.25,4);n+=q>T
        p=Vector(p);s.sauce.hide_render=n==0;s.sauce.matrix_world=Matrix.Translation((p.x,p.y,.0015))@Matrix.Diagonal((max(.05,(n/s.n)**.5*1.5),max(.05,(n/s.n)**.5*2.2),1,1))
class Bottle:
    """eye drops, nozzle at the origin pointing down -z, 15 cm tall"""
    def __init__(s,k=1.):
        s.e=bpy.data.objects.new('btl',None);sc().objects.link(s.e);W_,H_=1500,520;im=Image.new('RGB',(W_,H_),(246,246,242));d=ImageDraw.Draw(im);d.rectangle((0,0,W_,70),fill=(24,92,150));d.rectangle((0,H_-60,W_,H_),fill=(24,92,150))
        for cx in(W_*.25,W_*.75):d.text((cx,H_*.36),'EYE',font=font(170),fill=(24,60,110),anchor='mm');d.text((cx,H_*.68),'DROPS',font=font(150),fill=(200,40,30),anchor='mm')
        im.save(TX+'btl.png');wh=mat('btlw',color=(.80,.80,.77),rough=.3,coat=.4,sss=.1);cy=mat('btlc',color=(.03,.16,.32),rough=.35,coat=.3);n=48
        pr=[(.0015,0),(.004,.004),(.007,.022),(.012,.026),(.030,.036),(.034,.044),(.034,.145),(.030,.152),(.0004,.153)];o=new('btlb',[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)],gridf(len(pr),n,True),wh,True);o.data.set_sharp_from_angle(angle=.8);r=.0345;vs=[(r*math.sin(2*math.pi*i/n),-r*math.cos(2*math.pi*i/n),z) for i in range(n+1) for z in(.052,.138)];l=new('btll',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],mat('btll',TX+'btl.png',rough=.35,coat=.3),True,uv=[c for i in range(n) for c in((i/n+.25,0),((i+1)/n+.25,0),((i+1)/n+.25,1),(i/n+.25,1))]);c=cyl('btlt',.013,.020,.034,0,0,cy,28);s.ob=[o,l,c]
        for q in s.ob:q.parent=s.e
        s.k=k
    def put(s,p,axis=(0,0,1),roll=0):
        """nozzle at p, body along axis"""
        s.e.matrix_world=Matrix.Translation(Vector(p))@Vector((0,0,1)).rotation_difference(Vector(axis).normalized()).to_matrix().to_4x4()@Matrix.Rotation(D2(roll),4,'Z')@Matrix.Scale(s.k,4)
    def show(s,on=True):
        for o in s.ob:o.hide_render=not on
