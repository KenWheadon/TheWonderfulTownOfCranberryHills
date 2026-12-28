from eel import *
from street import *
from gummy import Gummies
KT=carmod.Kit(sc())
def tag(before):return [o for o in bpy.data.objects if o not in before]
def openbin(x,y):
    gr=mat('bin2',color=(.055,.075,.07),rough=.5,coat=.2);n=40;pr=[(.23,.145),(.27,.95),(.285,.97),(.285,1.0),(.262,1.0),(.255,.95),(.22,.25),(.0005,.25)]
    o=new('openbin',[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)],gridf(len(pr),n,True),gr,True);o.data.set_sharp_from_angle(angle=.7)
    for a in range(20):t=a/20*2*math.pi;box('rib',-.006,.006,-.004,.004,.20,.90,gr).matrix_world=Matrix.Translation((x+.252*math.cos(t),y+.252*math.sin(t),0))@Matrix.Rotation(t+math.pi/2,4,'Z')
class Cone:
    """traffic cone with a separate top that can be bitten off"""
    H=.70;CUT=.47
    def __init__(s):
        o_=mat('cone',color=(.74,.17,.035),rough=.55,coat=.1);w=mat('conew',color=(.72,.70,.66),rough=.5);k=mat('coneb',color=(.05,.045,.04),rough=.8);n=56;R=lambda z:.135-.113*z/s.H;rr=random.Random(3);J=[.018*math.sin(i*2*math.pi/n*5)+rr.uniform(-.008,.008) for i in range(n)]
        def part(nm,zs,jag):
            V=[];mi=[]
            for q,z in enumerate(zs):
                for i in range(n):zz=z+(J[i] if q==jag else 0);r=R(zz);V.append((r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),zz))
            o=new(nm,V,gridf(len(zs),n,True),None,True);[o.data.materials.append(m) for m in(o_,w)]
            for i in range(len(zs)-1):mi+=[1 if .285<(zs[i]+zs[i+1])/2<.42 else 0]*n
            o.data.polygons.foreach_set('material_index',mi);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.007;return o
        s.lo=part('conelo',[.035,.06,.16,.285,.286,.35,.42,.421,.45,s.CUT],9);s.hi=part('conehi',[s.CUT,.52,.60,.68,.697,.70],0);s.b=box('coneb',-.19,.19,-.19,.19,0,.036,k,.012);s.ob=[s.lo,s.hi,s.b]
    def at(s,x,y,z=.145,whole=True,on=True):
        for o in s.ob:o.matrix_world=Matrix.Translation((x,y,z));o.hide_render=not on
        s.hi.hide_render=not(whole and on)
def bench(x,y,z=.145):
    """faces -Y; seat top at z+.45"""
    w=noise_mat('slat',(.13,.085,.05),(.21,.14,.085),18,.6,.4);k=mat('cast',color=(.03,.033,.035),rough=.4,coat=.3);b=MB()
    for i in range(5):b.box(x-.85,x+.85,y-.24+i*.095,y-.24+i*.095+.08,z+.42,z+.45,w)
    for i in range(3):b.box(x-.85,x+.85,y+.27+i*.02,y+.295+i*.02,z+.56+i*.12,z+.65+i*.12,w)
    for g in(-.7,.7):
        b.box(x+g-.025,x+g+.025,y-.22,y-.17,z,z+.42,k);b.box(x+g-.025,x+g+.025,y+.20,y+.27,z,z+.92,k);b.box(x+g-.025,x+g+.025,y-.24,y+.26,z+.385,z+.42,k)
    o=b.done('bench');m=o.modifiers.new('b','BEVEL');m.width=.006;m.segments=2
X0=100.       # the corner shop stands far away from the street; customer side is -x, till on the counter
class Shop:pass
def shop():
    before=set(bpy.data.objects);G=Shop();rng=random.Random(21);wall=noise_mat('swall',(.40,.375,.32),(.45,.42,.36),2,.9,.15);flo=noise_mat('sfloor',(.27,.25,.22),(.34,.32,.28),5,.45,.1,coat=.2);wd=noise_mat('swood',(.20,.13,.08),(.29,.20,.125),7,.45,.2,coat=.3);top=mat('stop',color=(.33,.30,.26),rough=.3,coat=.4);mt=mat('smet',color=(.45,.45,.44),rough=.4,metal=.6);dk=mat('sdk',color=(.03,.032,.035),rough=.45,coat=.3);b=MB();x=X0
    b.box(x-3.6,x+3.2,-3,2.3,-.1,0,flo);b.box(x-3.6,x+3.2,2.2,2.4,0,3,wall);b.box(x+3.0,x+3.2,-3,2.3,0,3,wall);b.box(x-3.8,x-3.6,-3,2.3,0,3,wall);b.box(x-3.6,x+3.2,-3,2.4,3,3.1,wall)
    b.box(x-3.6,x+3.2,-3.1,-3,0,.55,wall);b.box(x-3.6,x+3.2,-3.1,-3,2.7,3.1,wall)
    for q in(-3.6,-1.4,.9,3.1):b.box(x+q,x+q+.09,-3.1,-3,.55,2.7,dk)
    b.done('shoproom');jt=mat('sjt',color=(.12,.11,.10),rough=.9);b=MB()
    for i in range(12):b.box(x-3.6+i*.6,x-3.594+i*.6,-3,2.2,0,.0012,jt)
    for i in range(9):b.box(x-3.6,x+3,-3+i*.6,-2.994+i*.6,0,.0012,jt)
    b.done('joints')
    # counter runs along y between customer and cashier
    b=MB();b.box(x-.02,x+.56,-1.5,1.5,0,.96,wd);b.box(x-.07,x+.60,-1.55,1.55,.96,1.0,top);b.box(x-.03,x-.015,-1.5,1.5,0,.12,dk)
    for q in range(6):b.box(x-.032,x-.018,-1.42+q*.48,-1.42+q*.48+.40,.18,.88,noise_mat('spanel',(.17,.11,.065),(.24,.165,.10),7,.45,.2) if q==0 else bpy.data.materials['spanel'])
    G.ct=b.done('counter');m=G.ct.modifiers.new('b','BEVEL');m.width=.006;m.segments=2
    # till
    b=MB();b.box(x+.18,x+.52,.45,.88,1.0,1.10,dk);b.box(x+.30,x+.34,.62,.70,1.10,1.24,dk);t=b.done('till');t.modifiers.new('b','BEVEL').width=.008;q=box('screen',-.012,.012,-.16,.16,-.10,.10,dk,.006);q.matrix_world=Matrix.Translation((x+.33,.66,1.32))@Matrix.Rotation(-.25,4,'Y')
    # shelves on the back wall with muted stock
    b=MB();cols=[(.36,.33,.27),(.23,.26,.25),(.30,.22,.16),(.16,.18,.20),(.42,.39,.33),(.26,.24,.19),(.20,.23,.17),(.34,.27,.20)];ms=[mat('pk%d'%i,color=c,rough=.55) for i,c in enumerate(cols)];lb=mat('lbl',color=(.60,.58,.52),rough=.6)
    for sx in(-3.4,-1.7,0.,1.7):
        for q in(0,1.55):b.box(x+sx+q,x+sx+q+.03,1.78,2.2,0,2.15,mt)
        for z in(.25,.72,1.17,1.60,2.0):
            b.box(x+sx,x+sx+1.58,1.78,2.2,z-.03,z,mt);p=x+sx+.05
            while p<x+sx+1.45:
                w,h,dp=rng.uniform(.07,.16),rng.uniform(.14,.33),rng.uniform(.06,.14);mm=rng.choice(ms);k=rng.randint(1,3)
                for _ in range(k):
                    if p+w<x+sx+1.54:b.box(p,p+w-.006,1.82,1.82+dp,z,z+h,mm);b.box(p+w*.14,p+w*.84,1.818,1.8201,z+h*.35,z+h*.72,lb if rng.random()<.6 else rng.choice(ms))
                    p+=w
                p+=rng.uniform(0,.05)
    b.done('stock')
    # peg board of sweets with one empty peg, on the counter side wall end
    def lab(d,w,h):d.rounded_rectangle((6,6,w-7,h-7),20,outline=(120,30,24),width=10);d.text((w/2,h*.36),'GUMMY BEARS',font=font(104),fill=(40,34,30),anchor='mm');d.text((w/2,h*.74),'SOLD OUT',font=font(118),fill=(178,34,24),anchor='mm')
    sign('gumlabel',.24,.085,lab,(238,232,216));px,py,pz=x-2.2,-1.30,1.42;G.peg=Vector((px,py,pz));b=MB();pb=noise_mat('peg',(.27,.20,.13),(.33,.25,.165),9,.8,.2);b.box(px-.95,px+.95,py,py+.03,.75,2.05,pb);b.done('pegb');hd=mat('hole',color=(.03,.025,.02),rough=1);b=MB()
    for i in range(24):
        for j in range(16):b.box(px-.92+i*.08,px-.913+i*.08,py-.0008,py,.80+j*.08,.807+j*.08,hd)
    b.done('holes');b=MB();cl=[(.33,.30,.22),(.22,.27,.27),(.30,.21,.17),(.38,.35,.29)];cm=[mat('bag%d'%i,color=c,rough=.28,coat=.5) for i,c in enumerate(cl)];G.bags=[]
    for i in range(-3,4):
        for j in range(-1,2):
            cx,cz=px+i*.27,pz+j*.36;KT.tube('peg',[(cx,py,cz),(cx,py-.16,cz),(cx,py-.175,cz+.015)],.0035,mt)
            if i==0 and j==0:continue
            for d in range(3):
                y=py-.035-.035*d;w,h=.10,.23;V=[];N_=7
                for a in range(N_):
                    for c in range(N_):u,v=c/(N_-1)*2-1,a/(N_-1)*2-1;V.append((cx+u*w,y-.018*(1-u*u)**.6*(1-v*v)**.6*1.,cz-.02-h/2+v*h/2))
                o=new('bagm',V,gridf(N_,N_),cm[(i*3+j*2)%4],True);o.modifiers.new('s','SOLIDIFY').thickness=.002
            b.box(cx-.06,cx+.06,py-.1285,py-.1265,cz-.16,cz-.07,lb)
    b.done('baglab');quad('gumlabel',[(px-.12,py-.182,pz-.105),(px+.12,py-.182,pz-.105),(px+.12,py-.182,pz-.02),(px-.12,py-.182,pz-.02)],mat('gumlabel',TX+'gumlabel.png',rough=.5))
    # service bell
    ch=mat('bellm',color=(.74,.72,.68),rough=.14,metal=1);n=40;pr=[(.044,.016),(.046,.018),(.044,.028),(.036,.043),(.022,.052),(.007,.055),(.006,.062),(.009,.064),(.009,.070),(.0004,.071)];be=new('belld',[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)],gridf(len(pr),n,True),ch,True);bb=cyl('bellb',.050,0,.013,0,0,dk,36);G.bell=[be,bb];G.bellp=Vector((x+.10,-.22,1.0))
    # light: soft ceiling panel plus the low sun through the shop window
    l=bpy.data.objects.new('shopl',bpy.data.lights.new('shopl','AREA'));sc().objects.link(l);l.data.energy=95;l.data.size=3.2;l.data.color=(1,.93,.83);l.location=(x-.3,-.9,2.92);l.visible_camera=False;l.visible_glossy=False
    l2=bpy.data.objects.new('shopw',bpy.data.lights.new('shopw','AREA'));sc().objects.link(l2);l2.data.energy=70;l2.data.size=3;l2.data.color=(1,.88,.74);l2.location=(x-.4,-2.85,1.8);l2.rotation_euler=(math.radians(82),0,0);l2.visible_camera=False;l2.visible_glossy=False
    G.ob=tag(before);return G
class Fall:
    """flakes and crumbs drifting down"""
    def __init__(s,skin,crust,n=90):
        r=random.Random(12);s.p=[]
        for i in range(n):
            c=i%3==2;v,f=crumb(r,1) if c else (np.array([(math.cos(a)*r.uniform(.6,1.2),math.sin(a)*r.uniform(.6,1.2),.35*math.cos(a)) for a in np.arange(5)*1.2566]),[list(range(5))])
            o=new('fl',v,f,crust if c else skin);s.p.append((o,c,[r.uniform(-1,1) for _ in range(6)],r.random()))
    def at(s,t,ev,floor=.147):
        """ev: (start, seconds, origin, spread, count, size, 'f' flakes 'c' crumbs 'm' both)"""
        for o,*_ in s.p:o.hide_render=True
        pool={k:[p for p in s.p if (k=='m') or p[1]==(k=='c')] for k in'fcm'};used=set()
        for T0,dur,org,spr,cnt,size,kind in ev:
            c=0
            for q in pool[kind]:
                if c>=cnt:break
                if id(q[0]) in used:continue
                used.add(id(q[0]));o,cr_,r,u=q;a=t-T0-c/cnt*dur;c+=1
                if a<0:continue
                vt=1.7 if cr_ else .55;d=vt*(a-(vt/9.8)*(1-math.exp(-a*9.8/vt)));sw=0 if cr_ else .035*math.sin(a*5+r[0]*6)*min(1,a*2);p=Vector(org)+Vector((r[0]*spr+sw+.03*a*r[3],r[1]*spr+.03*a*r[4],r[2]*spr*.5-d));k=size*(.6+.8*u)*(.75 if cr_ else 1.25);sp=0 if p.z<floor else 1;p.z=max(p.z,floor)
                o.hide_render=False;o.matrix_world=Matrix.Translation(p)@Matrix.Rotation((a*5*r[3]+r[5]*3)*sp,4,'X')@Matrix.Rotation((a*4*r[4]+r[0]*3)*sp,4,'Y')@Matrix.Rotation(r[5]*3,4,'Z')@Matrix.Scale(k,4)
