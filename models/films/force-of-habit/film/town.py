"""Old town street along X. Jester walks along y=0 toward +X, facades on his left at y=1.05, more across the way at y=-5.2."""
from props import *
PRE=set(bpy.data.objects)
class Bk:
    """collects boxes and quads per material, emits one mesh each"""
    def __init__(s):s.d={}
    def add(s,m,V,F):v,f=s.d.setdefault(m,([],[]));b=sum(len(x) for x in v);v.append(np.asarray(V,float));f+=[tuple(b+i for i in q) for q in F]
    def box(s,m,x0,x1,y0,y1,z0,z1,M=None):
        V=A([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],float);s.add(m,V if M is None else M(V),[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)])
    def emit(s):return [mesh('tw',np.concatenate(v),f,bpy.data.materials[m]) for m,(v,f) in s.d.items()]
wood=noisy('wood',(.060,.034,.018),(.115,.068,.036),5,.8,(1,1,1),.4);wood2=noisy('wood2',(.17,.10,.05),(.26,.16,.08),6,.7,(6,6,1),.3);PLS=[noisy('pl%d'%i,c,tuple(q*1.18 for q in c),2.5,.95,bump=.35) for i,c in enumerate(((.52,.45,.34),(.44,.40,.34),(.50,.38,.27),(.36,.37,.34),(.54,.49,.41)))]
stone=noisy('stone',(.20,.185,.165),(.31,.29,.26),4,.9,bump=.6);dark=P('dark',(.012,.010,.009),rough=.6);tile=noisy('tile',(.17,.065,.035),(.27,.11,.06),7,.85,bump=.5);glass=P('gls',(.05,.06,.07),rough=.12,coat=1);warmg=emis('wgl',(1,.55,.2),.9);leaf=noisy('leaf',(.03,.06,.015),(.06,.10,.025),9,.85,bump=.6);flw=[P('fl%d'%i,c,rough=.7) for i,c in enumerate(((.55,.10,.10),(.70,.55,.30),(.45,.30,.45)))]
SHM=[P('sh%d'%i,c,rough=.75) for i,c in enumerate(((.07,.13,.12),(.14,.12,.07),(.09,.10,.15),(.16,.07,.05)))]
def cobbles():
    m=P('cob',(.2,.19,.17),rough=.75);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=7.;v.inputs['Randomness'].default_value=.75;L(co.outputs['Object'],v.inputs['Vector']);v2=nt.nodes.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=7.;v2.inputs['Randomness'].default_value=.75;L(co.outputs['Object'],v2.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[1].position=.16;e[0].color=(.045,.040,.032,1);e[1].color=(1,1,1,1);L(v.outputs[0],r.inputs[0]);sp=nt.nodes.new('ShaderNodeSeparateColor');L(v2.outputs['Color'],sp.inputs[0]);r2=nt.nodes.new('ShaderNodeValToRGB');e=r2.color_ramp.elements;e[0].color=(.15,.135,.12,1);e[1].color=(.34,.31,.27,1);L(sp.outputs[0],r2.inputs[0]);x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L(r2.outputs[0],x.inputs[6]);L(r.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color'])
    mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[2].default_value=.22;mr.interpolation_type='SMOOTHERSTEP';L(v.outputs[0],mr.inputs[0]);q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.9;q.inputs['Distance'].default_value=.03;L(mr.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal']);return m
FY=1.05;K_=Bk();KF=Bk();rt=np.random.default_rng(21)
def flowers(B,x0,x1,y,z):
    B.box('wood2',x0,x1,y-.16,y,z-.14,z)
    for k in range(int((x1-x0)*42)):
        c=A([rt.uniform(x0,x1),y-.08+rt.normal(0,.05),z+rt.uniform(0,.10)]);s=rt.uniform(.022,.045);V=c+A([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])*s;B.add('leaf' if k%3 else 'fl%d'%((int(x0*7)+k//9)%3),V,[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)])
def window(B,M,x,z,w,h,lit=False,sh=0,shut=True):
    b=lambda m,*a:B.box(m,*a,M);b('wgl' if lit else 'gls',x-w/2,x+w/2,.02,.05,z-h/2,z+h/2)
    for a in(-1,1):b('wood',x+a*w/2-.04,x+a*w/2+.04,-.05,.06,z-h/2-.04,z+h/2+.04);b('wood',x-w/2,x+w/2,-.05,.06,z+a*h/2-.04,z+a*h/2+.04)
    for k in range(1,3):b('wood',x-w/2+w*k/3-.010,x-w/2+w*k/3+.010,-.0,.05,z-h/2,z+h/2)
    for k in range(1,4):b('wood',x-w/2,x+w/2,-.0,.05,z-h/2+h*k/4-.010,z-h/2+h*k/4+.010)
    if shut:
        for a in(-1,1):
            c=x+a*(w/2+.04+w*.24);b('sh%d'%sh,c-w*.24,c+w*.24,-.06,-.01,z-h/2,z+h/2)
            for k in(.2,.8):b('sh%d'%sh,c-w*.22,c+w*.22,-.075,-.05,z-h/2+h*k-.03,z-h/2+h*k+.03)
def house(x0,w,side=1,seed=0,ground='door',front=True):
    """side 1: facade at y=FY facing -Y. side -1: across the street"""
    r=np.random.default_rng(seed);B=K_ if side>0 else KF;Y=FY if side>0 else -5.2;M=(lambda V:V*A([1,side,1])+A([0,Y,0])) if side>0 else (lambda V:V*A([1,-1,1])+A([0,Y,0]));b=lambda m,*a:B.box(m,*a,M);pl='pl%d'%(seed%5);H1=2.55;H2=H1+r.uniform(2.1,2.5);sh=seed%4;c=x0+w/2;pr=.32
    if ground=='bake':
        b('stone',x0,c-.75,0,.3,0,H1);b('stone',c+.75,x0+w,0,.3,0,H1);b('stone',c-.75,c+.75,0,.3,0,.86);b('stone',c-.75,c+.75,0,.3,2.0,H1)
        b('wood',c-.83,c-.72,-.05,.32,.86,2.05);b('wood',c+.72,c+.83,-.05,.32,.86,2.05);b('wood',c-.83,c+.83,-.05,.32,1.97,2.09);b('wood2',c-.86,c+.86,-.40,.30,.86,.915)
        for a in(-1,1):b('sh3',c+a*1.13-.27,c+a*1.13+.27,-.07,-.01,.92,1.98);b('sh3',c+a*1.13-.25,c+a*1.13+.25,-.09,-.06,1.1,1.17);b('sh3',c+a*1.13-.25,c+a*1.13+.25,-.09,-.06,1.72,1.79);b('wood',c+a*.62-.03,c+a*.62+.03,-.36,.0,.60,.88)
        b('pl0',c-1.6,c+1.6,2.2,2.25,0,H1);b('pl0',c-1.6,c-1.55,.3,2.2,0,H1);b('pl0',c+1.55,c+1.6,.3,2.2,0,H1);b('wood',c-1.6,c+1.6,.3,2.2,H1-.02,H1)
        for z in(1.05,1.45,1.85):
            b('wood2',c-1.4,c+1.4,1.9,2.2,z-.04,z)
            for k in range(7):
                q=c-1.25+k*.41+r.uniform(-.03,.03);V=SPH*A([.15,.09,.075])*r.uniform(.8,1.1)+A([q,2.05,z+.06]);B.add('crust',M(V),tube_faces(14,20))
    else:
        b('stone' if seed%2 else pl,x0,x0+w,0,.3,.0,H1);b('stone',x0,x0+w,-.05,.3,0,.42)
        dx=x0+(.7 if seed%2 else w-.7)
        if ground=='door':
            b('sh%d'%sh,dx-.42,dx+.42,-.03,.05,.05,1.98)
            for k in range(1,5):b('wood',dx-.42+.168*k-.006,dx-.42+.168*k+.006,-.036,.0,.08,1.95)
            for a in(-1,1):b('wood',dx+a*.47-.06,dx+a*.47+.06,-.08,.06,0,2.06)
            b('wood',dx-.55,dx+.55,-.10,.06,1.98,2.12);b('stone',dx-.6,dx+.6,-.35,.0,0,.10)
        wx=x0+(w-1.15 if seed%2 else 1.15);window(B,M,wx,1.42,.80,.95,lit=seed%3==0,sh=sh)
    # upper floor, jettied out over the street
    for k in range(int(w/.42)+1):q=x0+.06+k*(w-.12)/int(w/.42);b('wood',q-.05,q+.05,-pr-.06,.2,H1-.13,H1)
    up=(lambda V:M(V+A([0,-pr,0])));u=lambda m,*a:B.box(m,*a,up);u(pl,x0,x0+w,0,pr+.3,H1,H2);n=int(round(w/1.05));zz=[H1+.07,(H1+H2)/2+.30,H2-.07]
    for z in(zz[0],zz[2]):u('wood',x0,x0+w,-.035,.02,z-.08,z+.08)
    for k in range(n+1):q=x0+.07+k*(w-.14)/n;u('wood',q-.065,q+.065,-.035,.02,H1,H2)
    ws=[i for i in range(n) if (i+seed)%2==0]
    for i in range(n):
        a,e=x0+.07+i*(w-.14)/n,x0+.07+(i+1)*(w-.14)/n
        if i in ws:
            window(B,up,(a+e)/2,(H1+H2)/2+.02,(e-a)*.56,1.02,lit=(seed+i)%4==1,sh=sh,shut=False)
            if side>0 or seed%2:
                y0=Y-side*(pr+.04)
                if side>0:flowers(B,a+.12,e-.12,y0,(H1+H2)/2-.56)
        else:
            u('wood',a,e,-.030,.02,(H1+H2)/2-.05,(H1+H2)/2+.05)
            for d in(-1,1):
                p0,p1=A([a if d>0 else e,0,H1+.1]),A([e if d>0 else a,0,H2-.1]);d_=nrm(p1-p0);nn=A([-d_[2],0,d_[0]])*.05;V=A([p0-nn,p0+nn,p1+nn,p1-nn]);V=np.r_[V+[0,-.028,0],V+[0,.02,0]];B.add('wood',up(V),[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
    # roof
    rz=H2+r.uniform(1.5,2.1);D=2.6;o=-pr-.35
    if seed%3:
        rows=9
        for k in range(rows):f0,f1=k/rows,(k+1)/rows;V=A([(x0-.1,o+(D-o)*f0,H2-.12+(rz-H2)*f0+.05),(x0+w+.1,o+(D-o)*f0,H2-.12+(rz-H2)*f0+.05),(x0+w+.1,o+(D-o)*f1+.1,H2-.12+(rz-H2)*f1+.04),(x0-.1,o+(D-o)*f1+.1,H2-.12+(rz-H2)*f1+.04)]);V=np.r_[V,V-[0,0,.07]];B.add('tile',M(V),[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
    else:   # gable to the street
        g=H2+w*.62;V=A([(x0,-pr,H2),(x0+w,-pr,H2),(c,-pr,g)]);B.add(pl,M(V),[(0,1,2)]);window(B,up,c,H2+.65,.5,.7,sh=sh,shut=False)
        for a in(-1,1):
            e=x0 if a<0 else x0+w;V=A([(e+a*.18,o,H2-.18),(c,o,g+.06),(c,D,g+.06),(e+a*.18,D,H2-.18)]);V=np.r_[V,V-[0,0,.10]];B.add('tile',M(V),[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
            p0,p1=A([e,0,H2]),A([c,0,g]);d_=nrm(p1-p0);nn=A([-d_[2],0,d_[0]])*.08;V=A([p0-nn,p0+nn,p1+nn,p1-nn]);V=np.r_[V+[0,-.05,0],V+[0,.02,0]];B.add('wood',up(V),[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
    if r.random()<.7:q=x0+w*r.uniform(.2,.8);b('stone',q-.25,q+.25,.9,1.4,H2+.4,rz+.9)
crustm=noisy('crust',(.42,.19,.055),(.66,.36,.12),14,.55,bump=.5) if 'crust' not in bpy.data.materials else bpy.data.materials['crust']
x=-27.;k=0;SEQ=[]
while x<34:
    w=[3.6,4.2,3.2,4.6,3.9][k%5]
    if abs(x-(-1.9))<.01 or (x<-1.9<x+w):w=-1.9-x;house(x,w,1,k+3);x=-1.9;house(x,3.8,1,10,'bake');x+=3.8;k+=1;continue
    house(x,w,1,k+3);x+=w;k+=1
x=-27.;k=0
while x<34:w=[4.1,3.4,4.5,3.7][k%4];house(x,w,-1,k+31);x+=w;k+=1
# the end of the street: a church tower and hazy houses
B=KF;B.box('stone',-31,-28,-3.8,-.6,0,11);B.box('gls',-28.02,-27.98,-2.5,-1.9,7.4,9);V=A([(-31.3,-4.1,11),(-27.7,-4.1,11),(-27.7,-.3,11),(-31.3,-.3,11),(-29.5,-2.2,17.5)]);B.add('tile',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
B.box('stone',34,37,-4,0,0,9);V=A([(33.7,-4.3,9),(37.3,-4.3,9),(37.3,.3,9),(33.7,.3,9),(35.5,-2,14.5)]);B.add('tile',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
# street dressing
for x_,y_ in((-5.2,.62),(5.1,.62),(5.75,.55),(13.2,-3.9),(-9.4,-4.2),(17.6,.6),(-14,.5),(21,-4.)):
    o=lathe('brl',[(.001,0),(.20,0),(.245,.18),(.262,.36),(.245,.54),(.20,.72),(.185,.72),(.18,.68),(.001,.68)],wood2,(x_,y_,0),20);
    for z,rr in((.12,.236),(.60,.236),(.27,.262),(.45,.262)):lathe('hoop',[(rr-.01,z-.02),(rr+.004,z-.02),(rr+.004,z+.02),(rr-.01,z+.02)],P('iron',(.05,.05,.05),rough=.5,metal=.8) if 'iron' not in bpy.data.materials else bpy.data.materials['iron'],(x_,y_,0),20)
# bunting high across the street
for x_ in(-12.,-6.5,7.,13.5,20):
    for k in range(17):
        u=(k+.5)/17;y=-5+u*5.8;z=4.75-1.5*(1-(2*u-1)**2)*.45
        K_.add('fl%d'%(k%2) if k%3 else 'sh%d'%(k%4),A([(x_,y-.13,z+.02),(x_,y+.13,z+.02),(x_+.02,y,z-.28)]),[(0,1,2)])
TOWN=K_.emit();FAR=KF.emit()
for o in FAR:o.visible_shadow=False
gr=mesh('street',[(-60,-40,0),(60,-40,0),(60,40,0),(-60,40,0)],[(0,1,2,3)],cobbles())
sg=sign('bk',pic('bks','FRESH\nPIES',420,300,(236,214,160),(70,24,18),size=.62),0,2.27,.95,.34,FY-.345,wood) if False else None
SB=sign('bks',pic('bkp','PIES',520,150,(238,216,160),(74,22,16),size=.78),0,2.30,1.25,.34,FY-.03,wood)
def sky(n=512):
    y,x=np.mgrid[0:n,0:2*n].astype(np.float32);e=(y/n)[...,None];x=x/(2*n)*2*math.pi;c=A([.95,.72,.48])*(1-ss(0,.25,e))+A([.74,.74,.72])*ss(0,.25,e)*(1-ss(.2,.75,e))+A([.28,.46,.72])*ss(.2,.75,e);f=0
    for k in range(1,7):q=1.75**k;p=rt.uniform(0,6.28,4);f=f+np.sin(np.round(q)*x+p[0]+1.4*np.sin(y/n*q*3+p[1]))*np.sin(y/n*q*7+p[2]+.8*np.sin(np.round(q)*x+p[3]))/q**.75
    m=ss(.12,.8,f)[...,None]*ss(.03,.15,e)*(1-ss(.7,1,e))*.7;return np.clip(c*(1-m)+A([1.0,.90,.78])*m,0,1)
sk=emis('dome',(1,1,1),1.0);nt=sk.node_tree;t_=nt.nodes.new('ShaderNodeTexImage');t_.image=img_from('skyt',sky().astype(np.float32));nt.links.new(t_.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']);nt.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1)
nu,nv=48,14;v=[(95*math.cos(j/nv*1.5)*math.cos(i/nu*2*math.pi),95*math.cos(j/nv*1.5)*math.sin(i/nu*2*math.pi),95*math.sin(j/nv*1.5)-1) for j in range(nv+1) for i in range(nu+1)];fc=[(j*(nu+1)+i,(j+1)*(nu+1)+i,(j+1)*(nu+1)+i+1,j*(nu+1)+i+1) for j in range(nv) for i in range(nu)];DOM=mesh('dome',v,fc,sk,True,uv=sum([[((i%(nu+1))/nu,(i//(nu+1))/nv) for i in f] for f in fc],[]));DOM.visible_shadow=False;DOM.visible_diffuse=False
SUN=lamp((0,0,9),(0,0,0),4.6,0,(1,.74,.46),'SUN');SUN.data.angle=.04;SUN.rotation_euler=Vector((-.62,.62,-.50)).to_track_quat('-Z','Y').to_euler()
BLT=lamp((0,2.4,2.3),(0,1.6,1.2),45,.6,(1,.62,.32))
TS=[o for o in bpy.data.objects if o not in PRE];
# ------------------------------------------------------------ throne room, far away at x=200
TX,TB=200.,Bk();PR2=set(bpy.data.objects);fl1=noisy('flr1',(.30,.27,.23),(.40,.36,.31),2,.28,bump=.05);fl2=noisy('flr2',(.06,.055,.055),(.10,.09,.09),2,.25,bump=.05);carp=noisy('carp',(.24,.012,.018),(.32,.020,.026),30,.95,bump=.3);ban=noisy('ban',(.26,.012,.02),(.34,.02,.03),6,.9,bump=.2);gd=P('gdt',(.80,.52,.16),rough=.3,metal=1);wst=noisy('wst',(.30,.27,.235),(.40,.365,.32),2.2,.9,bump=.5);grt=P('grt',(.13,.115,.10),rough=.95);lite=emis('lite',(1,.86,.62),3.2)
b=lambda m,x0,x1,*a:TB.box(m,TX+x0,TX+x1,*a)
for i in range(-9,9):
    for j in range(-9,5):b('flr1' if (i+j)%2 else 'flr2',i*.8,i*.8+.8,j*.8,j*.8+.8,-.05,0)
b('carp',-.95,.95,-8,2.2,0,.012);b('gdt',-1.02,-.95,-8,2.2,0,.013);b('gdt',.95,1.02,-8,2.2,0,.013)
b('grt',-8,8,4.02,4.3,0,8)
for j in range(16):
    for i in range(-9,9):o=.45*(j%2);q=rt.uniform(-.012,.012);b('wst',i*.9+o+.012,i*.9+o+.888,3.96+q,4.1,j*.46+.012,j*.46+.448)
for k,z in((0,.18),(1,.36)):b('wst',-2.3+.35*k,2.3-.35*k,2.0+.35*k,4,z-.18,z)
b('carp',-.95,.95,1.985,2.36,0,.192);b('carp',-.95,.95,2.0,4,.18,.372)
for a in(-1,1):
    b('gdt',a*.52-.06,a*.52+.06,3.0,3.75,.36,1.08);b('gdt',a*.56-.07,a*.56+.07,3.62,3.82,.36,2.55);b('gdt',a*.52-.07,a*.52+.07,2.9,3.65,1.05,1.14)
    b('ban',a*3.3-.62,a*3.3+.62,3.86,3.9,1.5,6);b('gdt',a*3.3-.70,a*3.3+.70,3.80,3.92,5.95,6.05);b('gdt',a*3.3-.62,a*3.3+.62,3.85,3.89,1.42,1.5);V=A([(a*3.3,3.845,4.6),(a*3.3+.34,3.845,4.1),(a*3.3,3.845,3.6),(a*3.3-.34,3.845,4.1)])+[TX,0,0];TB.add('gdt',V,[(0,1,2,3)])
    b('lite',a*5.4-.45,a*5.4+.45,3.90,3.94,2.2,5.4)
    for q in(-.15,.15):b('grt',a*5.4+q-.02,a*5.4+q+.02,3.86,3.92,2.2,5.4)
    for q in range(1,8):b('grt',a*5.4-.45,a*5.4+.45,3.86,3.92,2.2+q*.4-.015,2.2+q*.4+.015)
    b('wst',a*7.2-.45,a*7.2+.45,-1,3.9,0,8)
b('ban',-.50,.50,3.0,3.66,.36,.95);b('ban',-.50,.50,3.66,3.78,.95,2.45);b('gdt',-.63,.63,3.62,3.82,2.45,2.62)
o_=TB.emit()
for a in(-1,1):ball('fin',gd,.10,(TX+a*.56,3.72,2.70),20)
for a in(-1,1):
    lathe('cand',[(.001,0),(.20,0),(.20,.03),(.03,.06),(.022,1.45),(.10,1.50),(.10,1.53),(.001,1.53)],gd,(TX+a*1.75,2.9,.36),20);lathe('cnd',[(.035,1.53),(.035,1.80),(.001,1.80)],P('wax%d'%a,(.8,.74,.6),rough=.5),(TX+a*1.75,2.9,.36),12);f_=ball('flm',emis('flm%d'%a,(1,.5,.12),14),.022,(TX+a*1.75,2.9,2.22),10);f_.scale=(1,1,2)
TL=[lamp((TX-4.5,-4.5,4.6),(TX,0,1.4),520,2.4,(1,.86,.68)),lamp((TX+5.2,-2.5,3.8),(TX,.5,1.5),210,2,(.78,.86,1)),lamp((TX+2.5,3.2,5.2),(TX,0,1.4),260,1.2,(1,.78,.5)),lamp((TX-2.8,3.0,5.2),(TX,0,1.4),180,1.2,(1,.78,.5))]
KS=[o for o in bpy.data.objects if o not in PR2]
wd=bpy.data.worlds.new('w');SC.world=wd;wd.use_nodes=True;WB=wd.node_tree.nodes['Background']
def place(k):
    for o in TS:o.hide_render=k!='t'
    for o in KS:o.hide_render=k!='k'
    WB.inputs[0].default_value=(.55,.63,.80,1) if k=='t' else (.60,.55,.52,1);WB.inputs[1].default_value=.75 if k=='t' else .24
