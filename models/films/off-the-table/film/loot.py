"""What he steals, each standing on z=0 with its front to -Y: vase, lamp, toilet, atm, and his own shell.  MAKE[name]() -> object with .root"""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from setpieces import text
V=Vector; pi=math.pi; HP=pi/2; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
class Thing: pass
def thing(L,name):
    t=Thing(); t.root=empty(name); t.L=L; bpy.context.view_layer.update()
    for o in L:
        if o.parent is None: o.parent=t.root
    return t
def porcelain():
    from PIL import Image,ImageDraw
    p=os.path.expanduser('~/w/t/ming.png')
    if not os.path.exists(p):
        W,H=2048,1024; im=Image.new('RGB',(W,H),(238,240,238)); d=ImageDraw.Draw(im); B=(24,48,140); B2=(70,104,186); r=random.Random(4)
        def flower(x,y,s):
            for ring,n,c in((1.,9,B),(.72,8,B2),(.45,6,B)):
                for i in range(n): a=2*pi*i/n+ring; cx,cy=x+math.cos(a)*s*ring*.6,y+math.sin(a)*s*ring*.6; q=s*.36*ring+3; d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=c,outline=(225,230,240),width=3)
            d.ellipse((x-s*.16,y-s*.16,x+s*.16,y+s*.16),fill=(235,238,245))
        def leaf(x,y,a,s): 
            P=[(x+math.cos(a)*s*u-math.sin(a)*s*.24*math.sin(pi*u)*q,y+math.sin(a)*s*u+math.cos(a)*s*.24*math.sin(pi*u)*q) for q,us in((1,np.linspace(0,1,9)),(-1,np.linspace(1,0,9))) for u in us]; d.polygon(P,fill=B2); d.line((x,y,x+math.cos(a)*s,y+math.sin(a)*s),fill=B,width=3)
        for k in range(4):
            x0=W*(k+.5)/4; yb=540
            for i in range(60): u=i/59; x=x0-250+500*u; y=yb+95*math.sin(u*2*pi); d.ellipse((x%W-5,y-5,x%W+5,y+5),fill=B)
            for i in range(11): u=i/10; leaf((x0-250+500*u)%W,yb+95*math.sin(u*2*pi),(-1)**i*1.1+.3,78)
            flower(x0-125,yb+40,112); flower(x0+125,yb-45,92)
        for y,h in((20,16),(48,6),(300,8),(318,16),(740,16),(766,6),(985,20)): d.rectangle((0,y,W,y+h),fill=B)
        for i in range(32): x=W*i/32; d.polygon([(x,970),(x+W/64,790),(x+W/32,970)],outline=B,fill=(200,212,236)); d.polygon([(x+16,965),(x+W/64,850),(x+W/32-16,965)],fill=B)
        for i in range(40): x=W*i/40; d.arc((x,80,x+W/40,180),180,360,fill=B,width=6); d.ellipse((x+17,190,x+33,206),fill=B); d.arc((x,220,x+W/40,290),0,180,fill=B,width=5)
        im.save(p)
    m=mat('Ming',(1,1,1),.08,Coat_Weight=1.); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def turned(prof,m,n=64,name='turned'):
    """a lathe with a picture wrapped round it"""
    z=np.array([q[1] for q in prof]); L=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(prof,prof[1:])])]; L/=L[-1]; P=[(r*math.cos(2*pi*j/n),r*math.sin(2*pi*j/n),zz) for r,zz in prof for j in range(n+1)]; F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(prof)-1) for j in range(n)]; o=mesh(name,P,F,m); uv=o.data.uv_layers.new(name='uv'); q=np.array([((v%(n+1))/n,L[v//(n+1)]) for f in F for v in f],np.float32); uv.data.foreach_set('uv',q.ravel()); return o
def spline(K,n=60):
    from scipy.interpolate import PchipInterpolator
    K=np.array(K); u=np.linspace(0,1,len(K)); t=np.linspace(0,1,n); return list(zip(PchipInterpolator(u,K[:,0])(t).tolist(),PchipInterpolator(u,K[:,1])(t).tolist()))
def vase():
    p=spline([(.090,.0),(.098,.02),(.125,.12),(.185,.30),(.215,.46),(.190,.60),(.110,.69),(.080,.75),(.085,.80),(.120,.845)]); L=[turned(p,porcelain()),lathe([(.112,.843),(.074,.80),(.070,.74),(.05,.66)],mat('In',(.03,.03,.04),.6),48,cap=True)]; t=thing(L,'vase'); t.top=.85; return t
def lamp():
    br=mat('LampBrass',(.72,.44,.13),.25,1.); L=[lathe(spline([(.135,0),(.140,.02),(.100,.05),(.045,.08),(.060,.13),(.115,.24),(.105,.36),(.040,.45),(.022,.50),(.022,.66)]),mat('LampPot',(.03,.22,.20),.12,Coat_Weight=1.),48),lathe([(.142,0),(.142,.022),(.12,.03)],br,48),lathe([(.026,.50),(.030,.52),(.026,.54)],br,32)]
    sh=mat('LampShade',(.50,.35,.19),.85); t_=sh.node_tree; q=t_.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.58,.22,1); q.inputs['Emission Strength'].default_value=0; L.append(lathe([(.285,.56),(.275,.60),(.150,.90)],sh,56,cap=False)); L[-1].modifiers.new('t','SOLIDIFY').thickness=.004; tr=mat('Trim',(.45,.05,.06),.8); L+=[lathe([(.286,.555),(.292,.565),(.286,.578)],tr,56,cap=False),lathe([(.150,.893),(.156,.902),(.150,.912)],tr,56,cap=False)]
    F=[]; [F.append(((.286*math.cos(a)-.004,.286*math.sin(a)-.004,.505),(.286*math.cos(a)+.004,.286*math.sin(a)+.004,.560))) for a in np.linspace(0,2*pi,74)[:-1]]; L.append(boxes(F,tr,'fringe')); bulb=mat('LBulb',(1,.72,.38),.3); b=bulb.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.62,.28,1); L.append(prim('sph',V((0,0,.70)),(.075,.075,.095),bulb))
    ch=empty('chain',(0,-.13,.60)); g=lathe([(.003,-.20),(.003,0)],br,8); g.parent=ch; k=prim('sph',V((0,0,-.212)),(.024,.024,.030),br); k.parent=ch; t=thing(L,'lamp'); ch.parent=t.root; t.chain=ch; t.L+=[g,k]
    d=bpy.data.lights.new('lamplight','POINT'); d.color=(1,.66,.34); d.shadow_soft_size=.06; d.energy=0; o=link(bpy.data.objects.new('lamplight',d)); o.location=(0,0,.70); o.parent=t.root; o.visible_glossy=False; t.light=d; L[-1].visible_shadow=False
    def on(f,u):
        for e,x in((q,3.2),(b,14)): i=e.inputs['Emission Strength']; i.default_value=x*u; i.keyframe_insert('default_value',frame=f)
        d.energy=95*u; d.keyframe_insert('energy',frame=f)
    def pull(f,u): ch.location=(0,-.13,.60-.055*u); ch.keyframe_insert('location',frame=f)
    t.on=on; t.pull=pull; return t
def toilet():
    c=mat('Ceramic',(.88,.88,.86),.10,Coat_Weight=1.); ch=mat('Chrome',(.62,.63,.65),.14,1.); L=[]
    def oval(prof,m,name): # (half width, half length, centre y, z)
        n=56; P=[(a*math.cos(2*pi*j/n),cy+b*math.sin(2*pi*j/n)*(1.12 if math.sin(2*pi*j/n)<0 else .9),z) for a,b,cy,z in prof for j in range(n)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]+[tuple(range(n))[::-1]]; o=mesh(name,P,F,m); return o
    L.append(oval([(.125,.22,.02,0),(.128,.225,.02,.03),(.105,.19,.03,.08),(.105,.19,.02,.18),(.150,.22,-.02,.27),(.182,.245,-.05,.35),(.188,.250,-.05,.385),(.170,.232,-.05,.392),(.140,.200,-.05,.385),(.120,.17,-.05,.30),(.04,.06,-.04,.22),(.001,.001,-.04,.215)],c,'bowl')); w=mat('Water',(.35,.55,.62),.02,Coat_Weight=1.); L.append(lathe([(.10,0),(.0005,.0005)],w,32)); L[-1].location=(0,-.05,.27)
    L.append(oval([(.192,.255,-.05,.392),(.198,.262,-.05,.402),(.192,.255,-.05,.415),(.135,.195,-.05,.415),(.130,.190,-.05,.402),(.135,.195,-.05,.392)],c,'seat')); o=oval([(.190,.250,0,0),(.196,.258,0,.010),(.188,.248,0,.022),(.001,.001,0,.026)],c,'lid'); o.rotation_euler=(math.radians(-83),0,0); o.location=(0,.200,.655); L.append(o)
    L+=[box((-.215,.215,.36),(.215,.400,.74),c,'tank',.030),box((-.230,.200,.735),(.230,.412,.775),c,'tanklid',.014),box((-.12,.10,.28),(.12,.30,.38),c,'neck',.03)]; h=empty('lever',(.218,.31,.685)); a=prim('cyl',V((0,0,0)),(.034,.034,.025),ch,(0,HP,0),.003); b=prim('box',V((.016,-.045,-.004)),(.014,.115,.022),ch,bevel=.005); a.parent=h; b.parent=h; t=thing(L,'toilet'); h.parent=t.root; t.L+=[a,b]
    def lever(f,u): h.rotation_euler=(math.radians(42*u),0,0); h.keyframe_insert('rotation_euler',frame=f)
    t.lever=lever; return t
def atm():
    b=mat('AtmB',(.04,.12,.34),.32,.2,Coat_Weight=.4); g=mat('AtmG',(.42,.44,.47),.38,.6); d=mat('AtmD',(.02,.02,.024),.4); k=mat('AtmK',(.70,.71,.72),.35,.5); L=[box((-.30,-.22,0),(.30,.26,1.16),b,'body',.022),box((-.255,-.232,.50),(.255,-.20,1.10),g,'face',.012),box((-.215,-.238,.74),(.215,-.225,1.055),d,'bezel',.006)]; sc=mat('AtmS',(.03,.16,.42),.2,emit=1.6); L.append(box((-.195,-.2405,.76),(.195,-.236,1.035),sc,'screen')); w=mat('AtmT',(1,1,1),.5,emit=3.); y=mat('AtmY',(1,.80,.10),.5,emit=3.); t=Thing()
    T1=[text('WELCOME',(0,-.243,.965),.062,w),text('INSERT CARD',(0,-.243,.885),.036,w),text('24 HOURS. NO BREAKS.',(0,-.243,.815),.024,y)]; T2=[text('PLEASE WAIT',(0,-.243,.940),.046,w),text('YOUR ATM IS THINKING',(0,-.243,.850),.026,y)]; T3=[text('$40.00',(0,-.243,.945),.080,w),text('FEE  $3.00',(0,-.243,.850),.040,y)]
    L+=T1+T2+T3; L.append(box((-.16,-.246,.555),(.16,-.228,.605),d,'slot',.004)); gl=mat('AtmL',(.10,1.,.25),.4,emit=2.5); L.append(box((-.165,-.243,.608),(.165,-.236,.614),gl,'slotlight')); L.append(box((-.27,-.31,.44),(.27,-.20,.50),g,'shelf',.012)); K=[((-.10+.052*i,-.302+.026*j,.500),(-.10+.052*i+.042,-.302+.026*j+.018,.508)) for i in range(4) for j in range(3)]; L.append(boxes(K,k,'keys')); L.append(box((-.30,-.245,1.10),(.30,.20,1.30),mat('AtmH',(.03,.10,.32),.3,emit=.5),'head',.02)); L.append(text('ATM',(0,-.247,1.20),.155,w)); L.append(text('CASH',(-.302,.02,.72),.16,w,(90,0,-90))); L.append(text('CASH',(.302,.02,.72),.16,w,(90,0,90)))
    from setpieces import bill
    t=thing(L,'atm'); t.bills=[]
    for i in range(2): o=bill(.20,.085); q=empty('bill'); o.parent=q; q.parent=t.root; o.rotation_euler=(-HP*.0,0,0); t.bills.append(q)
    def cash(f,u):
        for i,q in enumerate(t.bills): v=min(1,max(0,u*1.0-i*.0)); q.location=(.008*i,-.160-.105*v,.578+.006*i-.018*v*v); q.rotation_euler=(.18*v,0,.03*i); q.keyframe_insert('location',frame=f); q.keyframe_insert('rotation_euler',frame=f)
    def page(f,n):
        for i,G in enumerate((T1,T2,T3)):
            for o in G: o.hide_render=i!=n; o.keyframe_insert('hide_render',frame=f)
    t.cash=cash; t.page=page; page(1,0); cash(1,0); return t
def shell():
    k=.142; T=4.6*2*pi; n=230; m=26; P=[]; col=[]; R=.300
    for i in range(n+1):
        th=T*i/n; s=math.exp(k*(th-T)); r=R*.62*s; rt=R*.47*s*(1.0 if i<n-6 else 1+.05*(i-n+6)/6); a=-(th-T)-.35; c=V((0,r*math.cos(a),r*math.sin(a))); c.x=-.16*(1-s)*0
        for j in range(m): b=2*pi*j/m; P.append((rt*1.12*math.cos(b)+0.0+.085*(1-s),c.y+rt*math.sin(b)*math.cos(a),c.z+rt*math.sin(b)*math.sin(a))); g=(.5+.5*math.cos(b*2+.6)); f=.80+.20*math.sin(th*26)*.8; base_=np.array((.58,.33,.12))*(1-g)+np.array((.17,.065,.022))*g; col.append(base_*f*(1.1-.45*(i%23==0)))
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)]; mt=mat('Shell',(1,1,1),.22,Coat_Weight=.8); t_=mt.node_tree; a=t_.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; t_.links.new(a.outputs[0],t_.nodes['Principled BSDF'].inputs['Base Color']); nz=t_.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=40; bp=t_.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.01; t_.links.new(nz.outputs[0],bp.inputs['Height']); t_.links.new(bp.outputs[0],t_.nodes['Principled BSDF'].inputs['Normal'])
    P=np.array(P); P[:,2]-=P[:,2].min()+.03; o=mesh('shell',P,F,mt); a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.array(col),np.ones(len(col))].astype(np.float32).ravel()); return thing([o],'shell')
def smoke(src,fr,T,seed=0,h=1.1,w=.16,strength=.55):
    """a lazy curl of smoke from a moving point src(t): soft upright ribbons that drift"""
    out=[]
    for k in range(3):
        m=bpy.data.materials.new('Smoke'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.remove(N['Principled BSDF']); D=N.new('ShaderNodeEmission'); D.inputs[0].default_value=(.62,.66,.72,1); D.inputs[1].default_value=.55; tr=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); uv=N.new('ShaderNodeUVMap'); uv.uv_map='uv'; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,2.6,1); L.new(uv.outputs[0],mp.inputs[0]); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=4; nz.inputs['Distortion'].default_value=1.4; L.new(mp.outputs[0],nz.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.72; L.new(nz.outputs[0],r.inputs[0]); a=N.new('ShaderNodeAttribute'); a.attribute_name='dens'; q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(r.outputs[0],q.inputs[0]); L.new(a.outputs['Fac'],q.inputs[1]); q2=N.new('ShaderNodeMath'); q2.operation='MULTIPLY'; q2.inputs[1].default_value=strength; L.new(q.outputs[0],q2.inputs[0]); L.new(q2.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(D.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
        n,c=36,7; P=[];U=[];de=[]; ph=seed+k*2.1
        for i in range(n):
            u=i/(n-1); W=w*(.10+.9*u); cx=.07*u*math.sin(u*5+ph); cy=.05*u*math.cos(u*4+ph)
            for j in range(c): v=j/(c-1)*2-1; a_=ph*.5+u*1.8; P.append((cx+v*W*math.cos(a_),cy+v*W*math.sin(a_),h*u)); U.append((j/(c-1),u)); de.append((1-v*v)**1.5*(1-u)**1.1*min(1,u*14+.3))
        F=[(i*c+j,i*c+j+1,(i+1)*c+j+1,(i+1)*c+j) for i in range(n-1) for j in range(c-1)]; o=mesh('smoke',P,F,m); l=o.data.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.array([U[v] for f in F for v in f],np.float32).ravel()); o.data.attributes.new('dens','FLOAT','POINT').data.foreach_set('value',np.array(de,np.float32)); o.visible_shadow=False; o.visible_diffuse=False
        for f in fr: tt=T(f); o.location=src(tt); o.keyframe_insert('location',frame=f); mp.inputs['Location'].default_value=(k*3.1+.05*tt,-1.15*tt+k,.10*tt); mp.inputs['Location'].keyframe_insert('default_value',frame=f)
        out.append(o)
    return out
MAKE=dict(vase=vase,lamp=lamp,toilet=toilet,atm=atm,shell=shell)
