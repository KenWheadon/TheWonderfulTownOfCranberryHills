"""Drain pits and grates, money, bucket, sack, candy shop and its cashier."""
from street import *
from gummy import Gummies
GM=Gummies()
def px(n):return TX+n+'.png'
def ptex():
    f=font
    def note(d,w,h):
        d.rectangle((14,14,w-15,h-15),outline=(70,92,64),width=10);d.rectangle((34,34,w-35,h-35),outline=(110,130,98),width=4)
        for i in range(40):d.arc((w/2-150-i*4,h/2-150-i*4,w/2+150+i*4,h/2+150+i*4),0,360,fill=(176,188,158),width=1)
        d.ellipse((w/2-120,40,w/2+120,h-40),fill=(150,166,134),outline=(70,92,64),width=6);d.ellipse((w/2-52,100,w/2+52,240),fill=(92,112,82));d.rounded_rectangle((w/2-85,250,w/2+85,h-52),40,fill=(92,112,82))
        for x,y in((95,85),(w-95,85),(95,h-85),(w-95,h-85)):d.text((x,y),'1',font=f(110),fill=(60,84,56),anchor='mm')
        d.text((w*.27,h/2),'ONE',font=f(70),fill=(60,84,56),anchor='mm');d.text((w*.73,h/2),'BUCK',font=f(70),fill=(60,84,56),anchor='mm')
    sign('note',.156,.066,note,(196,202,176),1000)
    def lab(d,w,h):
        d.rectangle((22,22,w-23,h-23),outline=(150,30,22),width=14);d.text((w/2,h*.25),'GUMMY',font=f(205),fill=(150,30,22),anchor='mm');d.text((w*.075,h*.56),'BOOGERS',font=f(160),fill=(70,96,20),anchor='lm');d.text((w/2,h*.82),'NET WT. 50 LB',font=f(72,False),fill=(60,55,50),anchor='mm')
    sign('label',.44,.30,lab,(236,228,208),1000)
    im=Image.new('RGBA',(900,560),(0,0,0,0));d=ImageDraw.Draw(im);n=26;d.polygon([(450+(440 if i%2 else 385)*math.cos(i*math.pi/n),280+(272 if i%2 else 232)*math.sin(i*math.pi/n)) for i in range(2*n)],fill=(244,190,30,255));d.text((450,285),'SALE!',font=f(230),fill=(170,28,18),anchor='mm');im.save(px('sale'))
    def menu(d,w,h):
        d.text((w/2,h*.16),'BULK CANDY',font=f(120),fill=(232,224,205),anchor='mm');d.line((120,h*.29,w-120,h*.29),fill=(200,60,40),width=6)
        for i,(a,b) in enumerate([('Gummy bears','SOLD OUT'),('Gummy worms','$3 / lb'),('Humbugs','$2 / lb'),('Something in a sack','$14')]):y=h*(.41+i*.15);d.text((90,y),a,font=f(68,False),fill=(225,218,200),anchor='lm');d.text((w-90,y),b,font=f(68),fill=(235,170,70),anchor='rm')
    sign('menu',2.6,1.0,menu,(34,33,31),1700)
    sign('tag',.066,.022,lambda d,w,h:d.text((w/2,h/2),'DEB',font=f(int(h*.7)),fill=(40,40,44),anchor='mm'),(236,232,222),300)
def tube(pts,r,m,name='tb'):return carmod.Kit(sc()).tube(name,pts,r,m)
def rnd_disc(name,r,h,m,n=26):
    o=cyl(name,r,-h/2,h/2,0,0,m,n);return o
def drains(G):
    iron=noise_mat('iron',(.045,.042,.040),(.11,.075,.05),34,.55,.5);wall=noise_mat('pitw',(.14,.13,.11),(.07,.075,.05),6,.85,.6);muck=noise_mat('muck',(.035,.032,.02),(.07,.06,.035),9,.18,.5,coat=.6);b=MB();D=.95
    for y in DRAINS:
        x0,x1,y0,y1=DX0,DX1,y-DH,y+DH
        for a in((x0-.08,x0,y0,y1),(x1,x1+.08,y0,y1),(x0,x1,y0-.08,y0),(x0,x1,y1,y1+.08)):b.box(*a,-D,-.29,wall);
        b.box(x0-.08,x1+.08,y0-.08,y1+.08,-D-.05,-D,muck)
        for a in((x0,x0+.035,y0,y1),(x1-.035,x1,y0,y1),(x0,x1,y0,y0+.035),(x0,x1,y1-.035,y1)):b.box(*a,-.055,.006,iron)
        n=4;g=(2*DH-.07)/n
        for i in range(1,n):yy=y0+.035+i*g;b.box(x0,x1,yy-.012,yy+.012,-.05,.004,iron)
    o=b.done('drains')
    G.cm=mat('silver',color=(.72,.71,.68),rough=.28,metal=1);G.cg=mat('copper',color=(.62,.30,.14),rough=.35,metal=1);G.nm=mat('note',px('note'),rough=.85)
    G.coinme=[rnd_disc('coin',.0135,.0022,G.cm).data,rnd_disc('penny',.0105,.0018,G.cg).data]
    for q in list(sc().objects):
        if q.name in('coin','penny'):bpy.data.objects.remove(q)
    r=random.Random(3);G.pit=[]
    for k,y in enumerate(DRAINS):
        for i in range(55):o=coin(G,i%3==0);o.location=(r.uniform(DX0+.03,DX1-.03),y+r.uniform(-DH+.03,DH-.03),-D+r.uniform(.002,.012));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),0);o.scale=(1.35,)*3;G.pit.append(o)
        for i in range(5):o=note(G,i);o.location=(r.uniform(DX0+.12,DX1-.12),y+r.uniform(-.25,.25),-D+.018);o.rotation_euler=(0,0,r.uniform(0,6));G.pit.append(o)
def coin(G,penny=False):o=bpy.data.objects.new('cn',G.coinme[1 if penny else 0]);sc().objects.link(o);return o
_n={}
def note(G,seed=0,w=.156,h=.066):
    """a limp banknote centred on the origin, long side along x"""
    seed%=4
    if seed not in _n:
        r=random.Random(seed);a,b,c=r.uniform(20,34),r.uniform(0,6),r.uniform(.004,.011);nx,ny=24,8;v=[];f=[];uv=[]
        for j in range(ny+1):
            for i in range(nx+1):x,y=(i/nx-.5)*w,(j/ny-.5)*h;v.append((x,y,c*math.sin(a*x+b+14*y)+.5*c*math.sin(60*y+b)))
        for j in range(ny):
            for i in range(nx):q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)];f.append([k*(nx+1)+l for l,k in q]);uv+=[(l/nx,k/ny) for l,k in q]
        o=new('nt',v,f,G.nm,True,uv);_n[seed]=o.data;bpy.data.objects.remove(o)
    o=bpy.data.objects.new('nt',_n[seed]);sc().objects.link(o);return o
def grp(name,obs):
    r=bpy.data.objects.new(name,None);sc().objects.link(r)
    for o in obs:o.parent=r
    r['n']=1;return r
def showg(r,on=True):
    for o in r.children_recursive:o.hide_render=not on
def bucket(G):
    """galvanised pail, base centre at the origin; children 'heap' fill it"""
    zn=noise_mat('zinc',(.36,.37,.38),(.50,.51,.52),16,.42,.1);zn.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.85
    n=40;pr=[(.0,.004),(.098,.004),(.104,0),(.108,.01),(.142,.25),(.150,.256),(.148,.264),(.139,.258),(.100,.014),(0,.014)];v=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for q,z in pr for i in range(n)];pb=new('pail',v,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],zn,True);pb.data.set_sharp_from_angle(angle=.7)
    h=G.bail=tube([(.150*math.cos(a),0,.155*math.sin(a)) for a in np.linspace(0,math.pi,17)],.0035,G.steel,'bail');ears=[box('ear',s*.146-.008,s*.146+.008,-.014,.014,.225,.262,zn) for s in(-1,1)];r=random.Random(9);co=[]
    for lv,(k,z,q) in enumerate(((60,.05,.09),(90,.12,.105),(150,.20,.125))):
        d=cyl('bed%d'%lv,q,.0,z,0,0,G.cm,24);c=[d]
        for i in range(k):
            o=coin(G,r.random()<.3);a=r.uniform(0,6.3);R=q*r.random()**.5*.95;o.location=(R*math.cos(a),R*math.sin(a),z+.004+(.030*(1-(R/q)**2) if lv==2 else .008)*r.random());o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.5,.5),0);c.append(o)
        if lv:
            for i in range(3*lv):o=note(G,i);a=r.uniform(0,6.3);o.location=(q*.6*math.cos(a),q*.6*math.sin(a),z+.035);o.rotation_euler=(r.uniform(-.9,.9),r.uniform(-.9,.9),a);c.append(o)
        co.append(c)
    h.location=(0,0,.245);G.pail=grp('bk',[pb,h]+ears+sum(co,[]));G.pail_l=co
    def lev(k):
        for i,c in enumerate(co):
            for o in c:o.hide_render=i!=k-1
    G.level=lev
def sack(G):
    """kraft-cloth sack, base centre at the origin, front faces -Y, .78 tall; top is rolled open in the 'open' version"""
    cl=noise_mat('cloth',(.50,.38,.24),(.56,.43,.28),14,.95,.6)
    def body(name,op):
        n,m_=64,30;v=[];f=[]
        for j in range(m_+1):
            t=j/m_;z=t*(.62 if op else .66);sq=1-.10*math.exp(-t*9);bul=1+.12*math.sin(math.pi*min(1,t*1.15));
            if not op and t>.80:u=(t-.80)/.2;bul*=1-.80*(u*u*(3-2*u))
            for i in range(n):
                a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);e=.62;x=.215*abs(c)**e*(1 if c>0 else -1);y=.145*abs(s)**e*(1 if s>0 else -1);w=1+.014*math.sin(5*a+7*t)+.010*math.sin(9*a-13*t)+(.05*math.sin(11*a)*max(0,(t-.72)/.28) if not op else .02*math.sin(7*a)*t)
                v.append((x*sq*bul*w,y*sq*bul*w,z))
        if op:      # rolled rim and inside
            for dz,k in((.022,1.06),(.030,1.0),(.012,.93),(-.12,.90)):v+=[(v[m_*n+i][0]*k,v[m_*n+i][1]*k,.62+dz) for i in range(n)]
        else:
            for dz,k in((.03,1.0),(.07,1.7),(.115,2.1)):v+=[(v[m_*n+i][0]*k,v[m_*n+i][1]*k,.66+dz+.012*math.sin(i*1.1)) for i in range(n)]
        rows=len(v)//n;f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(rows-1) for i in range(n)]
        return new(name,v,f,cl,True)
    a=body('sackc',False);b=body('sacko',True)
    tie=tube([(.062*math.cos(t),.045*math.sin(t),.672) for t in np.linspace(0,6.29,20)],.006,mat('twine',color=(.30,.20,.11),rough=.9),'tie')
    def dec(nm,w,h,z,y0,m,bow=.030):
        k=14;v=[];f=[];uv=[]
        for j in range(5):
            for i in range(k+1):x=(i/k-.5)*w;v.append((x,-y0-bow*(1-(2*x/.44)**2),z+(j/4-.5)*h))
        for j in range(4):
            for i in range(k):q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)];f.append([l*(k+1)+i_ for i_,l in q]);uv+=[(i_/k,l/4) for i_,l in q]
        return new(nm,v,f,m,True,uv)
    lb=dec('label',.36,.25,.30,.146,mat('label',px('label'),rough=.8));sm_=mat('sale',px('sale'),rough=.4,alpha=True);sl=dec('sale',.30,.165,.288,.001,sm_,.004)
    slr=bpy.data.objects.new('slr',None);sc().objects.link(slr);sl.parent=slr;G.salepos=Vector((.050,-.176,0))
    heap=[];r=random.Random(5)
    for i in range(130):
        q=r.random()**.5;t=r.uniform(0,6.3);o=GM.booger(r.randrange(3),.034);o.location=(.185*q*math.cos(t),.118*q*math.sin(t),.600+.06*(1-q*q)+r.uniform(0,.02));o.rotation_euler=(r.uniform(-1.5,1.5),r.uniform(-1.5,1.5),r.uniform(0,6));heap.append(o)
    bed=new('hb',[(.20*math.cos(t),.13*math.sin(t),.60) for t in np.linspace(0,6.2,24)],[tuple(range(24))],GM.bm)
    G.sack=grp('sack',[a,b,tie,lb,slr,bed]+heap);G.sk=dict(c=[a,tie],o=[b,bed]+heap,sale=sl,slr=slr)
    def st(op,sale=1,fall=0):
        for o in G.sk['c']:o.hide_render=op
        for o in G.sk['o']:o.hide_render=not op
        lb.hide_render=False;sl.hide_render=sale<=0;f=fall
        slr.matrix_basis=Matrix.Translation(G.salepos+Vector((.05*f,-.10*f,-.30*f*f)))@Matrix.Translation((-.13,0,.35))@Matrix.Rotation(.5*min(1,f*3)+1.1*f,4,'Y')@Matrix.Rotation(-1.2*f,4,'X')@Matrix.Translation((.13,0,-.35))
    G.sackst=st
SX,SY=300.,0.           # candy shop origin: the counter runs along x at y=0, customers stand at y<0
def shop(G):
    before=set(sc().objects);T=lambda o:o
    pl=mat('plaster2',color=(.47,.43,.36),rough=.9,bump=.12,bumpscale=60);wood=noise_mat('woodc',(.22,.12,.06),(.13,.065,.03),5,.45,.1,coat=.2);top=mat('ctop',color=(.44,.40,.34),rough=.25,coat=.4);tr=mat('trim2',color=(.19,.12,.075),rough=.5);dark=mat('dark2',color=(.03,.03,.032),rough=.4)
    fl=noise_mat('flr',(.20,.14,.09),(.27,.19,.125),3,.4,.1,coat=.15);b=MB();X0,X1,Y0,Y1,H=-3.6,3.6,-4.2,2.3,3.0
    b.box(X0,X1,Y0,Y1,-.05,0,fl);b.box(X0,X1,Y0,Y1,H,H+.05,pl);b.box(X0,X1,Y1,Y1+.1,0,H,pl);b.box(X1,X1+.1,Y0,Y1,0,H,pl);b.box(X0-.1,X0,Y0,Y1,0,H,pl)
    for a in((X0,X1,Y0-.1,Y0,0,.7),(X0,X1,Y0-.1,Y0,2.6,H),(X0,-2.9,Y0-.1,Y0,.7,2.6),(2.9,X1,Y0-.1,Y0,.7,2.6)):b.box(*a,pl)
    for x in(-2.9,-1.0,1.0,2.86):b.box(x,x+.05,Y0-.08,Y0+.02,.7,2.6,tr)
    for i in range(24):b.box(X0+i*.3,X0+i*.3+.006,Y0,Y1,0,.0012,dark)
    b.box(-1.9,1.9,-.02,.62,0,.94,wood);b.box(-1.98,1.98,-.10,.70,.94,.985,top)
    for i in range(-6,7):b.box(i*.31-.008,i*.31+.008,-.03,-.018,.08,.9,tr)
    for z in(.95,1.42,1.89,2.36):b.box(X0+.1,X1-.1,1.95,Y1,z-.035,z,wood)
    b.box(X0+.1,X1-.1,1.9,Y1,0,.915,wood)
    for x in(X0+.1,-1.2,1.2,X1-.14):b.box(x,x+.04,1.93,Y1,.95,2.4,wood)
    b.done('shop')
    gl=glassy('jar',(.93,.95,.94),.10,.04);lid=mat('lid2',color=(.12,.11,.10),rough=.4);r=random.Random(2)
    fill=[noise_mat('cf%d'%i,c,tuple(q*.45 for q in c),38,.25,1.0,.35,.65,coat=.6) for i,c in enumerate([(.62,.05,.03),(.70,.28,.04),(.68,.48,.08),(.16,.34,.09),(.50,.44,.34),(.24,.12,.08),(.50,.16,.18)])]
    n=36;pr=[(.098,.004),(.102,.02),(.102,.24),(.074,.285),(.074,.30)];jm=new('jar',[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for q,z in pr for i in range(n)],[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(4) for i in range(n)],gl,True);jl=cyl('jl',.080,.295,.33,0,0,lid);jf=cyl('jf',.097,.005,.2,0,0,fill[0],24)
    for z in(.95,1.42,1.89):
        x=X0+.32
        while x<X1-.25:
            if min(abs(x+1.18),abs(x-1.22))>.13 and not(z==.95 and abs(x)<.0):
                k=r.uniform(.45,1.2);m=r.choice(fill)
                for src in(jm,jl,jf):
                    o=src.copy();sc().objects.link(o);o.location=(x,2.10,z)
                    if src is jf:o.scale=(1,1,k);o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
            x+=.262
    for o in(jm,jl,jf):bpy.data.objects.remove(o)
    box('mb2',-1.36,1.36,2.0,2.06,2.0,3.0,tr).location=(.5,-.20,-.05);quad('mq2',[(-.8,1.795,1.98),(1.8,1.795,1.98),(1.8,1.795,2.92),(-.8,1.795,2.92)],mat('menu2',px('menu'),rough=.6))
    # brass scale and register
    br=mat('brass',color=(.62,.42,.17),rough=.3,metal=1);box('sc1',-1.52,-1.18,.18,.44,.985,1.05,dark,.012);cyl('sc2',.025,1.05,1.20,-1.35,.31,br,20);cyl('sc3',.10,1.20,1.225,-1.35,.31,br,36,.165)
    box('rg',1.28,1.66,.16,.52,.985,1.13,dark,.015);o=box('rs',-.16,.16,-.012,.012,0,.22,dark,.008);o.location=(1.47,.36,1.13);o.rotation_euler=(.35,0,0)
    # outside the window: a bright, soft street
    wn=mat('outs',color=(.3,.3,.3));wb=wn.node_tree.nodes['Principled BSDF'];G.outs=wn
    quad('outq',[(-6,Y0-3,-1),(6,Y0-3,-1),(6,Y0-3,4.2),(-6,Y0-3,4.2)][::1],wn)
    if __import__('os').path.exists(px('outside')):
        t=wn.node_tree.nodes.new('ShaderNodeTexImage');t.image=img(px('outside'));wn.node_tree.links.new(t.outputs[0],wb.inputs['Emission Color']);wb.inputs['Emission Strength'].default_value=1.15;wb.inputs['Base Color'].default_value=(0,0,0,1)
    else:wb.inputs['Emission Color'].default_value=(.9,.8,.65,1);wb.inputs['Emission Strength'].default_value=1.3
    ob=[o for o in sc().objects if o not in before]
    def L(n,loc,d,en,col,sx,sy):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,'AREA'));l.location=loc;l.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col;l.data.shape='RECTANGLE';l.data.size=sx;l.data.size_y=sy;l.visible_camera=False;l.visible_glossy=False;sc().objects.link(l);return l
    G.shopl=[L('sw',(-.2,Y0+.12,1.8),(.10,1,-.22),190,(1,.80,.58),5.6,1.7),L('sc',(0,-1.0,2.95),(0,0,-1),60,(1,.92,.82),5,3),L('sb',(0,1.2,2.9),(0,.6,-1),42,(1,.88,.74),5,.8)]
    root=bpy.data.objects.new('shoproot',None);sc().objects.link(root)
    for o in ob+G.shopl:
        if not o.parent:o.parent=root
    root.location=(SX,SY,0);G.shop=ob
def deb():
    def apron(h):
        inf=J('items/toigo_basic_tucked_t-shirt.json');b=Bin('items/toigo_basic_tucked_t-shirt.bin',inf['layout']);r=b['refs'].reshape(-1,3).astype(int);w=b['weights'].reshape(-1,3);sc_=[abs(h.P[inf['scale'][a][0],k]-h.P[inf['scale'][a][1],k])/inf['scale'][a][2] for k,a in enumerate('xyz')]
        o=b['offsets'].reshape(-1,3)*sc_;p=(h.P[r]*w[...,None]).sum(1)+o;t=b['indices'].reshape(-1,3).astype(int);f=b['source'].astype(int)[t];n=np.zeros_like(p);fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        for k in range(3):np.add.at(n,f[:,k],fn)
        n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;c=cv(p)[f].mean(1);nz=cv(n)[f].mean(1);nk_=h.head['neck_01'].z;k=(nz[:,1]<-.2)&(c[:,2]<nk_-.11)&(abs(c[:,0])<.115+np.clip((nk_-.2-c[:,2])*.5,0,.06))
        return('apron',r,w,o+n*.05,f[k],None,mat('apron',color=(.30,.045,.035),rough=.85,bump=.2,bumpscale=200))
    h=Actor('deb',dict(gender=.08,age=.46,muscle=.45,weight=.5,race=dict(caucasian=.35,african=.25,asian=.4)),face=dict(eyeSize=-.2,lips=.2),items={'toigo_basic_tucked_t-shirt':dict(tint=(.62,.56,.47),gain=1.1,rough=.85),'ponytail01':dict(tint=(.35,.25,.2),rough=.4),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'toigo_wool_pants':{}},skin='skin_young_asian_female.jpg',skintint=(.88,.74,.64),eyes='brown',extra=lambda s:[apron(s)]).init()
    tag=quad('tag',[(-.033,0,-.011),(.033,0,-.011),(.033,0,.011),(-.033,0,.011)],mat('tag',px('tag'),rough=.4));v=h.V[np.unique(B['source'])];z=h.head['neck_01'].z-.135;y=v[(abs(v[:,0]-.085)<.02)&(abs(v[:,2]-z)<.02)][:,1].min();h.tag=tag;h.tag_rest=Matrix.Translation((.085,y-.022,z))@Matrix.Rotation(-.15,4,'X');h.xt=[tag];return h
def bench(G,x,y):
    """street bench facing +x; seat top .45 above the pavement"""
    wd=noise_mat('bwd',(.20,.115,.06),(.28,.17,.09),7,.6,.4);ir=mat('bir',color=(.035,.04,.04),rough=.45,metal=.3);b=MB();z=.145
    for i in range(4):b.box(x-.02-i*.125,x+.085-i*.125,y-1.0,y+1.0,z+.42,z+.45,wd)
    for i in range(3):b.box(x-.47-i*.03,x-.44-i*.03,y-1.0,y+1.0,z+.55+i*.13,z+.65+i*.13,wd)
    for s in(-.85,.85):
        b.box(x-.42,x+.08,y+s-.025,y+s+.025,z+.38,z+.42,ir);b.box(x+.02,x+.07,y+s-.025,y+s+.025,z,z+.40,ir);b.box(x-.44,x-.39,y+s-.025,y+s+.025,z,z+.42,ir);b.box(x-.56,x-.49,y+s-.025,y+s+.025,z+.40,z+.95,ir)
    o=b.done('bench');m=o.modifiers.new('b','BEVEL');m.width=.006;m.segments=2;G.bench=o;return o
