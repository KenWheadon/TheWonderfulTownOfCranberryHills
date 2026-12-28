"""burgers, fries, cartons, bags, salt, phone, bucket"""
from cast import *
class MB:
    """mesh builder with material slots"""
    def __init__(s):s.v=[];s.f=[];s.m=[];s.uv=[]
    def lathe(s,pr,mi,n=36,wob=None,c=(0,0)):
        b=len(s.v)
        for k,(r,z) in enumerate(pr):
            for i in range(n):
                a=2*math.pi*i/n;dr,dz=wob(a,k) if wob else (0,0);s.v.append((c[0]+(r+dr)*math.cos(a),c[1]+(r+dr)*math.sin(a),z+dz))
        for k in range(len(pr)-1):
            for i in range(n):s.f.append((b+k*n+i,b+k*n+(i+1)%n,b+(k+1)*n+(i+1)%n,b+(k+1)*n+i));s.m.append(mi)
        return b
    def poly(s,v,f,mi):b=len(s.v);s.v+=[tuple(q) for q in v];s.f+=[tuple(b+i for i in q) for q in f];s.m+=[mi]*len(f)
    def mesh(s,name,mats,flat=()):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);me.shade_smooth()
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.update();return me
def inst(me,name='i',par=None):
    o=bpy.data.objects.new(name,me);sc().objects.link(o)
    if par:o.parent=par
    return o
BXF=[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]
def bxv(x0,x1,y0,y1,z0,z1):return [(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
def burger_mesh():
    r=random.Random(3);bun=noise_mat('bun',(.52,.25,.07),(.66,.36,.12),14,.38,.12,coat=.25,sss=.08);cr=noise_mat('bcr',(.78,.62,.38),(.70,.52,.30),60,.9,.5);pat=noise_mat('patty',(.085,.036,.018),(.17,.075,.035),55,.42,1.0,coat=.35);ch=mat('cheese',color=(.92,.48,.05),rough=.32,sss=.15,coat=.2);le=noise_mat('let2',(.14,.34,.05),(.28,.48,.11),40,.45);to=mat('tom',color=(.62,.05,.02),rough=.25,coat=.4);se=mat('sesame',color=(.82,.68,.42),rough=.5);sl=mat('bsalt',color=(.9,.9,.9),rough=.3)
    b=MB();R=.056
    b.lathe([(0,0),(.048,.0),(R,.006),(R+.001,.013),(R-.002,.019)],0);b.lathe([(R-.002,.019),(0,.0195)],1)
    ph=[r.uniform(0,6.28) for _ in range(6)];w=lambda a,k:(.0022*math.sin(7*a+ph[0])+.0018*math.sin(13*a+k+ph[1]),.0012*math.sin(9*a+ph[2]+k))
    b.lathe([(0,.019),(R-.001,.020),(R+.004,.026),(R+.003,.033),(R-.003,.037),(0,.037)],2,48,w)
    s_=.056;n=9;V=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            x,y=(i/n*2-1)*s_,(j/n*2-1)*s_;d=max(0,math.hypot(x,y)-R-.001);V.append((x*(1-.25*(d>0)*min(1,d*30)),y*(1-.25*(d>0)*min(1,d*30)),.0385-min(.022,d*1.25)))
    F=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)];b.poly(V,F,3)
    b.lathe([(0,.039),(R-.004,.039),(R+.003,.041),(R+.009,.040)],4,96,lambda a,k:(0,0) if k<2 else(.003*math.sin(5*a),(.0045 if k==3 else .002)*math.sin(17*a+ph[3])+.003*math.sin(6*a+ph[4])))
    b.lathe([(0,.043),(R-.009,.043),(R-.005,.045),(R-.009,.048),(0,.048)],5)
    b.lathe([(0,.048),(R-.003,.048),(R,.052)],1);b.lathe([(R,.052),(R+.0015,.058),(R-.003,.070),(R-.014,.081),(R-.030,.088),(.012,.0905),(0,.091)],0)
    zt=lambda q:np.interp(q,[0,.012,R-.030,R-.014,R-.003],[.091,.0905,.088,.081,.070])
    for i in range(95):
        a=r.uniform(0,6.28);q=.046*math.sqrt(r.random());x,y=q*math.cos(a),q*math.sin(a);z=zt(q);t=r.uniform(0,3.14);u=np.array([math.cos(t),math.sin(t),-q*3*math.cos(t-a)]);v=np.array([-math.sin(t),math.cos(t),0]);c=np.array([x,y,z+.0004]);L,W_=(.0021,.0013) if i<60 else(.0007,.0007);mi=6 if i<60 else 7
        b.poly([c-u*L,c-v*W_,c+u*L*.9,c+v*W_,c+np.array([0,0,.0011])],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mi)
    return b.mesh('burger',[bun,cr,pat,ch,le,to,se,sl])
def fry_meshes(n=7):
    m=noise_mat('fry',(.80,.46,.09),(.90,.62,.20),90,.42,.35,coat=.15,sss=.10);nt=m.node_tree;out=[];r=random.Random(5)
    for k in range(n):
        L=r.uniform(.055,.105);w=.0042;bd=r.uniform(-.012,.012);tw=r.uniform(-.5,.5);V=[];N_=9
        for i in range(N_):
            u=i/(N_-1);x=(u-.5)*L;z=bd*(1-(2*u-1)**2);a=tw*u;e=w*(1-.18*(i in(0,N_-1)))
            for dy,dz in((-1,-1),(1,-1),(1,1),(-1,1)):V.append((x,e*(dy*math.cos(a)-dz*math.sin(a)),z+e*(dy*math.sin(a)+dz*math.cos(a))))
        F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(N_-1) for j in range(4)]+[(3,2,1,0),tuple((N_-1)*4+j for j in range(4))]
        me=bpy.data.meshes.new('fry');me.from_pydata(V,[],F);me.materials.append(m);o=inst(me);bv=o.modifiers.new('b','BEVEL');bv.width=.0012;bv.segments=2;dg=bpy.context.evaluated_depsgraph_get();q=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);q.shade_smooth();out.append(q)
    return out
def ptex():
    im=Image.new('RGB',(700,900),(168,122,76));d=ImageDraw.Draw(im);n=np.random.default_rng(2)
    for _ in range(26):x,y,r=n.uniform(0,700),n.uniform(330,900),n.uniform(12,60);d.ellipse((x-r,y-r*1.2,x+r,y+r*1.2),fill=(134,92,52))
    d.ellipse((180,210,520,550),fill=(176,30,18));d.text((350,330),'BURGER',font=font(74),fill=(245,214,120),anchor='mm');d.text((350,425),'CRASH',font=font(88),fill=(250,240,220),anchor='mm');im=im.filter(ImageFilter.GaussianBlur(1));im.save(TX+'bag.png')
    im=Image.new('RGB',(1200,900),(236,226,200));d=ImageDraw.Draw(im);d.rectangle((0,0,1200,200),fill=(176,30,18));d.text((600,100),'BURGER CRASH',font=font(128),fill=(250,226,140),anchor='mm');d.text((600,330),'WE CRASHED OUT.',font=font(112),fill=(30,28,26),anchor='mm');d.text((600,540),'EVERYTHING',font=font(150),fill=(176,30,18),anchor='mm');d.text((600,710),'BASICALLY FREE',font=font(128),fill=(176,30,18),anchor='mm');d.text((600,840),'(please)',font=font(52,False),fill=(90,84,74),anchor='mm');im.save(TX+'sign.png')
    im=Image.new('RGB',(720,1480),(244,245,247));d=ImageDraw.Draw(im);d.rectangle((0,0,720,300),fill=(24,52,84));d.text((360,120),'MORAY BANK',font=font(68),fill=(255,255,255),anchor='mm');d.text((360,215),'Hello, Dry Eye',font=font(44,False),fill=(190,206,224),anchor='mm')
    d.text((360,420),'Available balance',font=font(50,False),fill=(90,96,104),anchor='mm');d.text((360,590),'$0.00',font=font(210),fill=(190,30,22),anchor='mm');d.text((60,800),'Recent',font=font(46),fill=(50,54,60),anchor='lm')
    for i,(a,b) in enumerate((('Gummy bears','-$61.35'),('Gummy boogers','-$0.00'),('Sewer coins','+$61.35'))):y=900+i*130;d.line((50,y-62,670,y-62),fill=(214,217,221),width=3);d.text((60,y),a,font=font(42,False),fill=(50,54,60),anchor='lm');d.text((660,y),b,font=font(42),fill=(40,120,60) if b[0]=='+' else(60,62,68),anchor='rm')
    im.save(TX+'phone.png')
class Bag:
    """paper bag, mouth along local +Z, 0.20 x 0.13 x 0.34"""
    def __init__(s):
        m=mat('bagm',TX+'bag.png',rough=.85);W_,D_,H_=.115,.075,.36;r=np.random.default_rng(4);V=[];uv=[];F=[];nz=14;sd=[]
        P=[(-1,-1),(-.5,-1),(0,-1),(.5,-1),(1,-1),(1,0),(1,1),(.5,1),(0,1),(-.5,1),(-1,1),(-1,0)];k=len(P);U=[0,.25,.5,.75,1,.98,1,.75,.5,.25,0,.02]
        for i in range(nz+1):
            z=i/nz
            for j,(x,y) in enumerate(P):
                q=.004+.007*z;pin=.55 if j in(5,11) else 1;V.append((x*W_*(1-.10*z*(j in(5,11)))+r.normal()*q,y*D_*pin+r.normal()*q,z*H_+(r.normal()*.008 if i==nz else 0)))
        for i in range(nz):
            for j in range(k):q=(j+1)%k;F.append((i*k+j,i*k+q,(i+1)*k+q,(i+1)*k+j));uv+=[(U[j],i/nz),(U[q],i/nz),(U[q],(i+1)/nz),(U[j],(i+1)/nz)]
        F.append(tuple(range(k))[::-1]);uv+=[(0,0)]*k;s.o=newm('bag',V,F,m,uv);s.o.data.shade_flat();s.o.modifiers.new('s','SOLIDIFY').thickness=.0012
        gm=mat('bagin',color=(.09,.05,.025),rough=1);s.i=newm('bagi',[(x*W_*.93,y*D_*.9,H_*.80) for x,y in P],[tuple(range(k))],gm);s.i.parent=s.o;s.ob=[s.o,s.i]
    def at(s,M,show=True):
        s.o.matrix_world=M
        for o in s.ob:o.hide_render=not show
class Shaker:
    """salt shaker, holes along local +Z"""
    def __init__(s):
        b=MB();b.lathe([(0,0),(.020,0),(.0215,.003),(.0185,.055),(.0175,.062)],0);b.lathe([(.0175,.060),(.0195,.061),(.0195,.074),(.016,.083),(.008,.087),(0,.088)],1);b.lathe([(0,.004),(.0175,.005),(.0165,.046),(0,.046)],2)
        g=mat('shg',color=(.75,.82,.84),rough=.05,coat=1);g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.35;s.o=inst(b.mesh('shaker',[g,mat('shc',color=(.6,.6,.62),rough=.25,metal=1),mat('shs',color=(.92,.92,.92),rough=.8)]));s.ob=[s.o]
    def at(s,M):s.o.matrix_world=M;s.o.hide_render=False
class Phone:
    def __init__(s):
        s.e=box('phb',-.037,.037,-.077,.077,-.009,0,mat('phb',color=(.02,.02,.024),rough=.2,coat=.6),.006);m=mat('phs',TX+'phone.png',rough=.15);nt=m.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.75
        q=quad('phq',[(-.034,-.0725,.0006),(.034,-.0725,.0006),(.034,.0725,.0006),(-.034,.0725,.0006)],m);q.parent=s.e;s.ob=[s.e,q]
    def at(s,M):
        s.e.matrix_world=M
        for o in s.ob:o.hide_render=False
def frame(c,n,upv=(0,0,1)):
    """matrix at c, local z along n, local y as close to upv as possible"""
    n=Vector(n).normalized();x=Vector(upv).cross(n).normalized();return Matrix.Translation(Vector(c))@Matrix((x,n.cross(x),n)).transposed().to_4x4()
