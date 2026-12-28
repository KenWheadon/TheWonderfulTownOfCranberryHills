exec(open('~/w/base1.py').read())
for o in list(FN.objs.values())+FN.fh.all:o.pass_index=1
for c in CG:
    for o in c.ob:o.pass_index=2
# ---- a sincere corner of a studio
wl=noise_mat('pwall',(.20,.17,.12),(.23,.20,.145),3,.9,.1);quad('pw',[(-3.5,1.6,0),(3.5,1.6,0),(3.5,1.6,3.2),(-3.5,1.6,3.2)],wl);quad('pf',[(-3.5,-4,0),(3.5,-4,0),(3.5,1.6,0),(-3.5,1.6,0)],noise_mat('prug',(.10,.055,.035),(.14,.08,.05),40,.95,.8))
im=Image.new('RGB',(600,800),(120,140,140));d=ImageDraw.Draw(im)
for i in range(800):d.line((0,i,600,i),fill=(int(190-90*i/800),int(170-60*i/800),int(130-20*i/800)))
d.polygon([(0,520),(160,420),(300,500),(440,390),(600,480),(600,800),(0,800)],fill=(70,88,84));d.polygon([(0,640),(250,560),(600,650),(600,800),(0,800)],fill=(44,60,52));im.save(TX+'land.png')
VAL=bpy.data.node_groups.new('burnv','ShaderNodeTree') if 0 else None
def cmat(name,c):
    m=mat(name,color=c,rough=.8,sheen=.5);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];v=nt.nodes.new('ShaderNodeValue');at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='rest';sp=nt.nodes.new('ShaderNodeSeparateXYZ');L(at.outputs['Vector'],sp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=5;L(at.outputs['Vector'],n.inputs['Vector'])
    def M(op,a,b_):
        q=nt.nodes.new('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,b_)):
            if hasattr(x,'links'):L(x,q.inputs[i])
            else:q.inputs[i].default_value=x
        return q.outputs[0]
    # distance from the lower outer corner, front grows with v (metres)
    X=M('MULTIPLY',M('SUBTRACT',M('ABSOLUTE',sp.outputs['X'],0),1.55),1.5);Z=M('MULTIPLY',sp.outputs['Z'],.72);r=M('SQRT',M('ADD',M('MULTIPLY',X,X),M('MULTIPLY',Z,Z)),0);d=M('SUBTRACT',M('ADD',r,M('MULTIPLY',M('SUBTRACT',n.outputs['Fac'],.5),1.0)),v.outputs[0])
    k=nt.nodes.new('ShaderNodeMapRange');k.inputs[1].default_value=-.10;k.inputs[2].default_value=.22;L(d,k.inputs[0]);x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.010,.007,.005,1);x.inputs[7].default_value=(*c,1);L(k.outputs[0],x.inputs[0]);L(x.outputs[2],b.inputs['Base Color'])
    b.inputs['Emission Color'].default_value=(1,.23,.02,1);L(M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',M('ADD',d,.03),0),.022),5),b.inputs['Emission Strength']);L(M('MAXIMUM',M('GREATER_THAN',M('ADD',d,M('MULTIPLY',n.outputs['Fac'],.9)),0),M('GREATER_THAN',M('ADD',sp.outputs['Z'],M('MULTIPLY',n.outputs['Fac'],.55)),2.93)),b.inputs['Alpha']);return m,v.outputs[0]
RED_=(.30,.028,.022);CMT=[cmat('cur%d'%i,RED_) for i in(0,1)];CUR=[]
def curtain(i,x0,x1,z0,z1,y=1.42):
    n,k=170,16;V=[]
    for j in range(k):
        z=z0+(z1-z0)*j/(k-1);a=.055*(1-.35*j/(k-1))
        for q in range(n):u=q/(n-1);V.append((x0+(x1-x0)*u,y+a*math.sin(u*(x1-x0)*42+.5*math.sin(z*1.3))+.02*math.sin(u*17+z),z))
    o=newm('curt',V,gridf(k,n),CMT[i][0]);a_=o.data.attributes.new('rest','FLOAT_VECTOR','POINT');a_.data.foreach_set('vector',np.array(V,np.float32).ravel());CUR.append(o)
curtain(0,-1.75,-.62,.02,2.75);curtain(1,.62,1.75,.02,2.75)
br=mat('prail',color=(.70,.47,.15),rough=.3,metal=1);o=cyl('pr',.022,-1.95,1.95,0,0,br,18);o.rotation_euler=(0,math.pi/2,0);o.location=(0,1.40,2.78)
wd=noise_mat('pwood',(.15,.07,.03),(.09,.04,.018),5,.35,.05,coat=.4);box('pfm',-.36,.36,1.55,1.6,1.42,2.32,wd,.01);quad('pic',[(-.30,1.545,1.48),(.30,1.545,1.48),(.30,1.545,2.26),(-.30,1.545,2.26)],mat('land',TX+'land.png',rough=.4))
box('psk',-3.5,3.5,1.57,1.6,0,.14,wd)
ch=noise_mat('chairg',(.045,.10,.075),(.06,.125,.095),60,.8,.4)
for a in((-.36,.36,-.30,.36,.24,.45),(-.36,.36,.30,.48,.30,1.22),(-.50,-.33,-.32,.46,.20,.68),(.33,.50,-.32,.46,.20,.68)):box('arm',*a,ch,.055)
for g in(-1,1):box('wing',min(g*.33,g*.44),max(g*.33,g*.44),.02,.46,.72,1.20,ch,.05)
cyl('ptab',.26,.52,.55,.98,.05,wd,40);cyl('ptl',.025,0,.52,.98,.05,wd,16);cyl('ptb',.17,0,.02,.98,.05,wd,30)
cer=mat('pcer',color=(.62,.55,.40),rough=.2,coat=.6);b_=MB();b_.lathe([(0,0),(.07,0),(.075,.01),(.05,.05),(.085,.14),(.07,.22),(.02,.26),(.018,.30)],0);o=inst(b_.mesh('lamp',[cer]));o.location=(1.03,.10,.55)
o=cyl('shade',.17,.81,1.05,1.03,.10,emis(mat('shade',color=(.75,.62,.40),rough=.9),(1,.66,.32),1.1),36,.11);LP=bpy.data.objects.new('pl',bpy.data.lights.new('pl','POINT'));sc().objects.link(LP);LP.location=(1.03,.10,1.14);LP.data.energy=9;LP.data.color=(1,.68,.38);LP.data.shadow_soft_size=.08
tr=mat('ptray',color=(.10,.16,.12),rough=.1,coat=1);b_=MB();b_.lathe([(0,0),(.05,0),(.058,.028),(.052,.028),(.046,.008),(0,.008)],0);o=inst(b_.mesh('tray',[tr]));o.location=(.85,-.06,.55)
for i in range(13):a=i*.9;o=cyl('butt',.005,0,.026,0,0,filt,8);o.location=(.85+.028*math.cos(a),-.06+.028*math.sin(a),.572+.004*(i%3));o.rotation_euler=(1.2,0,a*1.7)
light('key','AREA',(-1.9,-2.6,2.5),(.62,.85,-.52),95,(1,.86,.70),size=1.0);light('fil','AREA',(2.6,-2.8,1.7),(-.7,.8,-.2),26,(.80,.88,1),size=1.8);light('bk','AREA',(0,.4,3.1),(0,.7,-.8),22,(1,.85,.68),shape='RECTANGLE',size=3.2,size_y=.5)
CL=[light('cfl%d'%i,'AREA',(x,1.0,1.0),(-x*.25,-1,-.05),0,(1,.40,.10),size=1.0) for i,x in enumerate((-1.25,1.25))]
def blaze(t,T0,T1):
    """curtains: right one catches at T0, left at T1 (film seconds)"""
    for i,(g,a) in enumerate(((-1,T1),(1,T0))):
        u=max(0,t-a);r=.05+.135*u if u>0 else -.8;out=1-float(ss(2.3,3.0,r));CMT[i][1].default_value=r;f=1+.25*math.sin(t*15+i*2)+.15*math.sin(t*27+i);k=min(1,u/9);CL[i].data.energy=95*k*f*out;CL[i].location.z=.5+.9*k
        if u<=0 or out<.05:continue
        q=random.Random(5+i)
        for j in range(9):
            an=(j+.5)/9*1.45;rr=r*(1+.10*math.sin(j*2.7+t*1.3)+.12*(q.random()-.5));x=1.55-rr*math.cos(an)/1.5;z=rr*math.sin(an)/.72
            for x_ in((x,) if j%3 else (x,1.55+min(.18,rr*.12))):
                if .66<x_<1.76 and z<2.72:fx('pfire',(g*x_,1.33,max(.05,z)),min(1.,.35+u*.2)*out,w=.05+.055*min(1,u/4))
def seat(T,say=None,off=0,t=0,look=(0,0),lh=0,rh=0,lit=False,cig='none',drag=0,open=0,nod=0,puff=0):
    """T film time; lh: left hand raised, rh: 0 lap, 1 at the left hand's flame, 2 at the mouth"""
    FXL.clear();BURN(1);[c.off() for c in CG];FN.show(True);FN.put(0,.13,0,sit=True,look=(look[0]+HY+1.0*math.sin(T*.8),look[1]+16+nod+.9*math.sin(T*1.3)),lean=3)
    A_=FN.arm.matrix_world;L0=Vector((.26,-.30,.66));L1=Vector((.25,-.36,1.02));FN.hand('l',L0.lerp(L1,lh),d=Vector((-.45,-.85,-.25)).lerp(Vector((-.25,-.35,.9)),lh),curl=18-6*lh,pole=(1,.2,-.8))
    R0=Vector((-.24,-.30,.66));R1=Vector((.115,-.42,1.095));R2=Vector((-.12,-.33,1.235));a=min(1,rh);b=max(0,rh-1);p=R0.lerp(R1,a).lerp(R2,b);d=Vector((.45,-.85,-.25)).lerp(Vector((.80,-.30,.42)),a).lerp(Vector((.45,.35,.75)),b);g=FN.hold('r',p,d=d,curl=30,thumb=20,pole=(-1,.1,-.7))
    FN.done(T,say,off,open=open,puff=puff)
    if cig=='hand':
        ax=Vector((.95,-.05,.22)).lerp(Vector((-.05,-1,.0)),b);CG[0].at(g-ax.normalized()*.018,ax,.086,.3 if lit else 0,lit=lit,el=1.4)
        if lit:fx('smoke',CG[0].tip,.9)
    elif cig=='mouth':mcig(0,L=.086-.030*drag,ash=.35+.5*drag,off=(.012,0),sp=.12,el=1.3+1.9*nodg)
    burning(T,1,.8)
nodg=0;HY=-27
def cam3(t,y=-2.55,z=1.36,L=35,tz=1.36,x=0):cam((x,y,z),(x*.6,0,tz),L,focus=(0,-.12,1.35),fs=4,t=t*.5)
def p_a(t):
    global nodg;nodg=0;lh=ss(4.9,5.7,t)*(1-ss(7.7,8.3,t));rh=ss(4.9,5.8,t)+ss(6.65,7.35,t)*(1) if t<7.6 else 2*(1-ss(7.6,8.3,t));c='none' if t<4.75 else 'hand' if t<7.35 else 'mouth'
    ln=dict(say='b3_01',off=.9) if t<6 else dict(say='b3_02',off=8.75);seat(t,t=t,lh=lh,rh=rh,cig=c,lit=t>6.25,look=(16*ss(5.2,5.8,t)*(1-ss(6.6,7.2,t)),9*ss(5.2,5.8,t)*(1-ss(6.6,7.2,t))),**ln)
    if 5.9<t<6.5:fx('glow',CG[0].tip,1.1)
    blaze(t,7.2,9.4);cam3(t,-2.75+.030*t)
def p_b(t):
    global nodg;nodg=ss(.7,1.5,t)*(1-ss(4.7,5.1,t));u=ss(.7,5.0,t)*.9;ex=ss(5.5,5.8,t)*(1-ss(6.7,7.2,t));seat(9.9+t,t=t,rh=0,cig='mouth',drag=u,puff=.7*ex-.3*nodg,nod=-2*nodg+3*ex);blaze(9.9+t,7.2,9.4)
    if ex>.02:gills(1.5*ex,1.1)
    cam((.16-.004*t,-1.38+.018*t,1.34),(.0,0,1.335),44,focus=(0,-.18,1.40),fs=3.2,t=t*.5)
def p_c(t):
    global nodg;nodg=.2;seat(17.3+t,say='b3_03',off=1.0,t=t,cig='mouth',drag=1.0,look=(0,-1+3*ss(4,4.6,t)));blaze(17.3+t+5*ss(0,8,t),7.2,9.0);cam3(t,-2.55+.02*t)
SHOTS=[('p_a',9.9,p_a),('p_b',7.4,p_b),('p_c',7.7,p_c)]
edit(SHOTS,5000);main()
