"""The bathroom, the bean can, beans, rug, clippers and the news desk."""
import bpy, bmesh, numpy as np, math, os
from mathutils import Vector as V, Matrix, Quaternion
from PIL import Image, ImageDraw, ImageFont
from car import Kit, pm, glass
from env import nmat
H=os.path.expanduser('~/w/tex/'); os.makedirs(H,exist_ok=True)
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def P(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def beanpic(d,x,y,s,a,c):
    pts=[]
    for i in range(40):
        t=2*math.pi*i/40; u=math.cos(t); w=.52*math.sin(t)+.28*u*u; pts.append((x+s*(u*math.cos(a)-w*math.sin(a)),y+s*(u*math.sin(a)+w*math.cos(a))))
    d.polygon(pts,fill=c)
def textures():
    if os.path.exists(H+'desk.png'): return
    W,Hh=2800,1100; im=Image.new('RGB',(W,Hh),(246,178,20)); d=ImageDraw.Draw(im); r=np.random.default_rng(2)
    d.rectangle((0,0,W,70),fill=(120,30,16)); d.rectangle((0,Hh-70,W,Hh),fill=(120,30,16)); d.rectangle((0,84,W,96),fill=(255,240,205)); d.rectangle((0,Hh-96,W,Hh-84),fill=(255,240,205))
    f=ImageFont.truetype(FB,235); g=ImageFont.truetype(FS,62); g2=ImageFont.truetype(FS,46)
    for k in range(3):
        cx=W*(k+.5)/3
        d.text((cx,235),'PLAIN & HONEST',font=g,fill=(110,28,14),anchor='mm'); d.text((cx,430),'BEANS',font=f,fill=(110,28,14),anchor='mm')
        d.ellipse((cx-330,590,cx+330,900),fill=(255,240,205)); d.ellipse((cx-300,612,cx+300,878),fill=(176,52,16))
        for _ in range(90):
            a=r.uniform(0,6.28); q=r.uniform(0,1)**.5; beanpic(d,cx+q*255*math.cos(a),745+q*100*math.sin(a),32,r.uniform(0,6.28),tuple(int(v*r.uniform(.8,1.1)) for v in(214,122,52)))
        d.text((cx,955),'IN TOMATO SAUCE',font=g2,fill=(110,28,14),anchor='mm')
    im.save(H+'label.png')
    im=Image.new('RGB',(2000,760),(20,32,58)); d=ImageDraw.Draw(im); d.rectangle((0,560,2000,600),fill=(176,34,28)); d.text((1000,300),'CHANNEL 8 NEWS',font=ImageFont.truetype(FB,190),fill=(236,236,232),anchor='mm'); d.text((1000,675),'LIVE  FROM  WHEREVER  THIS  IS',font=ImageFont.truetype(FB,62),fill=(170,182,205),anchor='mm'); im.save(H+'desk.png')
def imat(name,path,rough=.4,emit=0,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path,check_existing=True); b=P(m); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def tilemat(name,c1,c2,grout,size,axes,rough=.18,offset=0,ratio=1,bump=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=P(m)
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); c=N('ShaderNodeCombineXYZ'); L(g.outputs['Position'],s.inputs[0]); L(s.outputs[axes[0]],c.inputs[0]); L(s.outputs[axes[1]],c.inputs[1])
    t=N('ShaderNodeTexBrick'); t.offset=offset; t.offset_frequency=2; t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=size*ratio; t.inputs['Row Height'].default_value=size; t.inputs['Mortar Size'].default_value=.0022; t.inputs['Mortar Smooth'].default_value=.3
    t.inputs['Color1'].default_value=(*c1,1); t.inputs['Color2'].default_value=(*c2,1); t.inputs['Mortar'].default_value=(*grout,1); L(c.outputs[0],t.inputs['Vector']); L(t.outputs['Color'],b.inputs['Base Color'])
    r=N('ShaderNodeMapRange'); r.inputs[3].default_value=rough; r.inputs[4].default_value=.85; L(t.outputs['Fac'],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness'])
    u=N('ShaderNodeBump'); u.invert=True; u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.002; L(t.outputs['Fac'],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal']); return m
def empty(coll,name,parent=None):
    e=bpy.data.objects.new(name,None); coll.objects.link(e); e.parent=parent; return e
SHX=1.45; ROD=2.45; BACK=3.5; W=4.4; CEIL=2.55
def curtain(k,mat):
    n,mz=170,14; me=k.grid('curtain',lambda u,w:(u,0,w),np.linspace(0,1,n),np.linspace(0,1,mz),mat); return me
def set_curtain(o,x0,x1,bulge=None,t=0):
    "cloth from x0 to x1; bulge=(x,z,amount) pushes it towards the camera"
    n,mz=170,14; u=np.repeat(np.linspace(0,1,n),mz); w=np.tile(np.linspace(0,1,mz),n); wd=x1-x0; amp=.022+.035*(1-min(1,wd/1.4)); ph=u*2*np.pi*13
    x=x0+u*wd+.012*np.sin(ph*2+1)*(1-w); y=ROD+amp*np.sin(ph+.5*np.sin(u*9))*(1.12-.35*w)+.006*np.sin(u*11+t*.09)*(1-w); z=.045+w*(2.02-.045)
    if bulge: bx,bz,a=bulge; y=y-a*np.exp(-((x-bx)/.2)**2-((z-bz)/.35)**2)
    o.data.vertices.foreach_set('co',np.stack([x,y,z],1).astype('f').ravel()); o.data.update()
def room(coll):
    root=empty(coll,'room'); k=Kit(coll,root); B={'k':k}
    fl=tilemat('floor',(.50,.49,.45),(.40,.40,.37),(.27,.26,.24),.20,(0,1),.16); wl=tilemat('wtile',(.55,.58,.53),(.50,.54,.49),(.40,.40,.37),.075,(0,2),.12,.5,2); wl2=tilemat('wtile2',(.55,.58,.53),(.50,.54,.49),(.40,.40,.37),.075,(1,2),.12,.5,2)
    pl=nmat('plaster',(.52,.48,.42),(.56,.52,.46),3,.92,.12,.002); wt=pm('paintw',(.66,.64,.59),.35); chrome=pm('chrome',(.75,.75,.76),.09,1); wood=nmat('oak',(.24,.14,.07),(.34,.21,.11),9,.45,.15); por=pm('porcelain',(.74,.73,.70),.08,0,.6)
    k.box('floor',(1.5,.3,-.05),(9,6.6,.1),fl,0)
    # back wall, with a window hole at x 2.72..3.62, z 1.22..2.12
    wx0,wx1,wz0,wz1=2.68,3.58,1.25,2.12; TH=1.3
    def wallpiece(x0,x1,z0,z1,m): k.box('bw',((x0+x1)/2,BACK+.08,(z0+z1)/2),(x1-x0,.16,z1-z0),m,0)
    wallpiece(-.1,SHX,0,CEIL,wl); wallpiece(SHX,W+.1,0,TH-.05,wl); wallpiece(SHX,wx0,TH-.05,CEIL,pl); wallpiece(wx1,W+.1,TH-.05,CEIL,pl); wallpiece(wx0,wx1,wz1,CEIL,pl)
    k.box('dado',((SHX+wx0)/2,BACK-.008,TH-.04),(wx0-SHX,.03,.035),wt,.006); k.box('dado',((W+wx1)/2,BACK-.008,TH-.04),(W-wx1,.03,.035),wt,.006)
    k.box('lw',(-.08,1.0,CEIL/2),(.16,5.2,CEIL),wl2,0)
    dy0,dy1=1.35,2.3
    k.box('rw',(W+.06,(dy1+BACK)/2,CEIL/2),(.12,BACK-dy1,CEIL),pl,0); k.box('rw',(W+.06,(dy0-1.6)/2,CEIL/2),(.12,dy0+1.6,CEIL),pl,0); k.box('rw',(W+.06,(dy0+dy1)/2,(2.08+CEIL)/2),(.12,dy1-dy0,CEIL-2.08),pl,0)
    for a,b in((dy1,BACK),(-1.6,dy0)): k.box('rwt',(W-.006,(a+b)/2,TH/2),(.02,b-a,TH),wl2,0); k.box('d2',(W-.02,(a+b)/2,TH-.0),(.03,b-a,.035),wt,.006)
    for y in(dy0-.035,dy1+.035): k.box('jamb',(W-.01,y,1.05),(.06,.09,2.12),wt,.006)
    k.box('jamb',(W-.01,(dy0+dy1)/2,2.12),(.06,dy1-dy0+.16,.09),wt,.006)
    k.box('hall',(W+1.4,1.8,1.3),(.1,4,2.6),nmat('hallw',(.40,.33,.25),(.45,.37,.28),3),0); k.box('halls',(W+.7,2.9,1.3),(1.5,.1,2.6),nmat('hallw2',(.36,.30,.23),(.4,.33,.25),3),0)
    dr=empty(coll,'door',root); dr.location=(W+.07,dy1,0); kd=Kit(coll,dr); kd.box('leaf',(.46,-.02,1.03),(.92,.04,2.05),wt,.004); kd.lathe('knob',[(0,.0),(0,.03),(.03,.012),(.05,.03),(.07,.026),(.075,0)],pm('brass',(.62,.42,.16),.22,1),20,'y').location=(.85,-.115,1.0); dr.rotation_euler=(0,0,math.radians(8)); B['door']=dr
    k.box('ceil',(1.9,1.0,CEIL+.05),(6,5.2,.1),pm('ceil',(.62,.60,.56),.95),0)
    # window: frame, frosted panes with sky behind
    fr=pm('sashw',(.68,.66,.62),.35); xm=(wx0+wx1)/2; zm=(wz0+wz1)/2
    for x in(wx0,xm,wx1): k.box('sash',(x,BACK+.03,zm),(.05,.07,wz1-wz0+.05),fr,.005)
    for z in(wz0,zm,wz1): k.box('sash',(xm,BACK+.03,z),(wx1-wx0+.05,.065,.045),fr,.005)
    k.box('sill',(xm,BACK-.05,wz0-.035),(wx1-wx0+.16,.16,.035),fr,.008)
    fg=pm('frost',(.92,.86,.76),.6,emit=1.9); k.box('pane',(xm,BACK+.09,zm),(wx1-wx0,.01,wz1-wz0),fg,0)
    # shower stall
    part=k.box('part',(SHX+.05,(ROD+BACK)/2+.02,CEIL/2),(.10,BACK-ROD+.04,CEIL),wl2,.004); B['part']=part
    k.box('curb',(SHX/2,ROD,.03),(SHX,.09,.06),por,.02); k.tube('rod',[(0,ROD,2.06),(SHX,ROD,2.06)],.012,chrome)
    k.tube('pipe',[(.62,BACK-.01,1.98),(.62,BACK-.10,2.06),(.62,BACK-.22,2.07),(.62,BACK-.32,2.02)],.011,chrome); hd=k.lathe('head',[(0,.0),(0,.075),(.012,.078),(.03,.05),(.06,.014),(.09,.012)],chrome,40,'z'); hd.location=(.62,BACK-.34,1.955)
    for x in(.54,.70): o=k.lathe('tap',[(0,0),(0,.03),(-.03,.028),(-.045,.02),(-.05,0)],chrome,20,'y'); o.location=(x,BACK-.0,1.1)
    k.box('shelf',(1.30,BACK-.07,1.15),(.24,.12,.02),por,.006)
    for i,(c,h) in enumerate((((.45,.40,.32),.19),((.25,.30,.27),.23),((.62,.58,.50),.16))): k.lathe('bot',[(0,0),(0,.027),(h*.75,.027),(h*.85,.012),(h,.012),(h,0)],pm('bot%d'%i,c,.3),20,'z').location=(1.22+.075*i,BACK-.07,1.16)
    cm=bpy.data.materials.new('linen'); cm.use_nodes=True; nt=cm.node_tree; b=P(cm); b.inputs['Base Color'].default_value=(.60,.57,.50,1); b.inputs['Roughness'].default_value=.85; b.inputs['Sheen Weight'].default_value=.1
    t=nt.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(.6,.54,.44,1); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.25; o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(t.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    B['curtain']=curtain(k,cm); set_curtain(B['curtain'],.03,.42)
    # vanity + mirror
    k.box('van',(2.12,BACK-.24,.42),(.86,.44,.72),wood,.006); k.box('vtop',(2.12,BACK-.245,.80),(.92,.49,.04),por,.01)
    for x in(1.91,2.33): k.box('vd',(x,BACK-.465,.42),(.39,.02,.62),wood,.006); k.lathe('kn',[(0,0),(-.02,.008),(-.03,.013),(-.035,0)],chrome,14,'y').location=(x+(.15 if x<2 else -.15),BACK-.475,.62)
    k.lathe('basin',[(0,.0),(.005,.15),(.09,.19),(.10,.20),(.09,.21),(0,.17)],por,48,'z').location=(2.12,BACK-.25,.82); k.tube('fau',[(2.12,BACK-.05,.82),(2.12,BACK-.05,1.05),(2.12,BACK-.09,1.09),(2.12,BACK-.16,1.08),(2.12,BACK-.18,1.04)],.012,chrome)
    k.box('mirf',(2.12,BACK-.012,1.62),(.62,.025,.80),wood,.006); k.box('mir',(2.12,BACK-.027,1.62),(.55,.006,.73),pm('mirror',(.82,.84,.83),.015,1),0)
    k.lathe('cup',[(0,0),(0,.035),(.10,.04),(.10,.036),(.01,.03)],por,24,'z').location=(2.47,BACK-.16,.82)
    # towel rail, basket, plant, stool
    k.tube('rail',[(3.72,BACK-.06,1.12),(4.22,BACK-.06,1.12)],.009,chrome)
    tw=k.grid('towel',lambda u,w:(3.79+u*.34+.004*math.sin(w*5),BACK-.06-.022*math.cos(min(1,max(-1,(w-.45)*14))*1.57)*(1 if w<.45 else -1)-.006*math.sin(u*20)*abs(w-.45),1.13-abs(w-.45)*1.2),np.linspace(0,1,40),np.linspace(0,1,50),nmat('towelm',(.36,.38,.34),(.42,.44,.39),500,1,1,.003),solid=.012)
    k.lathe('basket',[(0,.0),(0,.16),(.20,.185),(.42,.20),(.44,.205),(.44,.19),(.1,.16)],nmat('wick',(.30,.20,.11),(.45,.32,.18),70,.8,1,.01),48,'z').location=(4.08,3.14,0)
    k.lathe('pot',[(0,0),(0,.085),(.16,.11),(.16,.10),(.13,.095),(.13,0)],pm('pot',(.40,.36,.31),.7,noise=.3),40,'z').location=(2.92,BACK-.06,wz0-.015); B['plantpos']=(2.92,BACK-.06,wz0+.11)
    r=np.random.default_rng(5); lv=nmat('leaf',(.06,.11,.045),(.10,.16,.06),20,.4,.2)
    for i in range(26):
        a=r.uniform(3.0,6.4) ; L=r.uniform(.14,.34); up=r.uniform(.2,1.2); base=V(B['plantpos'])
        def fn(u,w,a=a,L=L,up=up): x=u*L; z=up*x-3.2*x*x; ww=(w-.5)*.055*math.sin(math.pi*min(1,u*.93+.07))**.7; return (base.x+x*math.cos(a)-ww*math.sin(a),base.y+min(.0,x*math.sin(a))+ww*math.cos(a),base.z+z+.25*abs(w-.5)*.05)
        k.grid('lf',fn,np.linspace(0,1,9),np.linspace(0,1,4),lv)
    # light: warm low sun through an unseen window behind the camera, plus sky fill from the open side
    s=bpy.context.scene; w=bpy.data.worlds.new('sky'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.72,.86,1); w.node_tree.nodes['Background'].inputs[1].default_value=.42
    def sun(d,e,col,ang):
        l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new('sun',l); coll.objects.link(o); o.rotation_euler=V(d).normalized().to_track_quat('Z','Y').to_euler(); return o
    B['sun']=sun((.50,-.80,.40),5.2,(1,.73,.47),1.1)
    # gobo: wall with a 3-light window, invisible to camera
    g=[]; gm=pm('gobo',(.1,.1,.1),1); gy=-4.2; gx=lambda x:x+.50/.80*(1.9-gy); gz=lambda z:z+.40/.80*(1.9-gy)
    def gp(x0,x1,z0,z1): o=k.box('gobo',((x0+x1)/2,gy,(z0+z1)/2),(x1-x0,.05,z1-z0),gm,0); o.visible_camera=o.visible_diffuse=o.visible_glossy=o.visible_transmission=False; g.append(o)
    X0,X1,Z0,Z1=gx(.55),gx(3.9),gz(-.55),gz(1.75); gp(-9,X0,-3,12); gp(X1,16,-3,12); gp(X0,X1,-3,Z0); gp(X0,X1,Z1,12)
    for i in(1,2,3): q=X0+(X1-X0)*i/4; gp(q-.035,q+.035,Z0,Z1)
    gp(X0,X1,(Z0+Z1)/2-.03,(Z0+Z1)/2+.03)
    def area(loc,at,e,sx,sy,col):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=col; o=bpy.data.objects.new('a',l); coll.objects.link(o); o.location=loc; o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; return o
    for o in coll.objects:
        if o.name.split('.')[0] in('rw','rwt','d2','jamb','leaf','knob','hall','halls'): o.visible_shadow=False
    c=k.box('card',(2,-3.2,1.5),(12,.05,6),pm('cardm',(.30,.27,.23),1,emit=.25),0); c.visible_camera=c.visible_diffuse=c.visible_shadow=c.visible_transmission=False
    B['win']=area((xm,BACK-.12,zm),(xm-.4,1,.4),16,.9,.85,(1,.90,.76)); B['key']=area((3.2,-2.6,2.3),(2,2,1),70,2.2,1.6,(1,.88,.74)); B['stall']=area((.7,2.98,2.5),(.7,2.98,0),9,.9,.6,(1,.92,.82))
    return B
def beanmats():
    o=[]
    for i,c in enumerate([(.36,.095,.022),(.44,.14,.035),(.29,.066,.016),(.48,.18,.05)]):
        m=pm('bean%d'%i,c,.24,0,.7); b=P(m); b.inputs['Subsurface Weight'].default_value=.0; o.append(m)
    return o
def saucem():
    return pm('beansauce',(.30,.034,.007),.13,0,.8,noise=.25,nscale=70)
def beanmeshes():
    r=[]
    for i,m in enumerate(beanmats()):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in bm.verts:
            x,y,z=v.co; f=1-.16*math.exp(-(x*x)/.12)*(y<0)*abs(y); v.co=(.0185*x,.0108*(y*f)+.0052*(x*x-.4)*(1 if 1 else 0)*-1,.0100*z)
        me=bpy.data.meshes.new('bean%d'%i); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); r.append(me)
    return r
def blobmesh(name,seed,mat,h=.05):
    "flat puddle of radius about 1"
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,6); am=r.uniform(.05,.16,6); n=40; vs=[(0,0,h)]; f=[]
    prof=[(.4,.98),(.75,.8),(.93,.45),(1,0)]
    for q,z in prof:
        for i in range(n):
            a=2*math.pi*i/n; R=1+sum(am[j]*math.sin((j+1)*a+ph[j]) for j in range(6)); vs.append((q*R*math.cos(a),q*R*math.sin(a),h*z))
    for i in range(n): f.append((0,1+i,1+(i+1)%n))
    for j in range(3):
        for i in range(n): a=1+j*n+i; b=1+j*n+(i+1)%n; f.append((a,a+n,b+n,b))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],f); me.shade_smooth(); me.materials.append(mat); return me
RC=.235; HC=.80
def can(coll,bm):
    e=empty(coll,'can'); k=Kit(coll,e); tin=pm('tin',(.66,.66,.67),.2,1,noise=.05,nscale=30); r0=RC
    def ribs(z0,z1,n,a): return [(z0+(z1-z0)*i/(n*8),r0-a*(.5-.5*math.cos(2*math.pi*i/8))) for i in range(n*8+1)]
    prof=[(.012,0),(.012,r0-.02),(0,r0-.012),(0,r0+.006),(.016,r0+.007),(.022,r0-.001)]+ribs(.03,.10,2,.005)+[(.105,r0-.002),(.695,r0-.002)]+ribs(.70,.77,2,.005)+[(.778,r0-.001),(.784,r0+.007),(.80,r0+.006),(.803,r0),(.80,r0-.007),(.78,r0-.009),(.5,r0-.009)]
    k.lathe('body',prof,tin,96,'z')
    n=128; me=bpy.data.meshes.new('label'); vs=[];f=[];zs=np.linspace(.112,.688,12)
    for i in range(n+1):
        a=2*math.pi*i/n
        for z in zs: vs.append((r0*1.004*math.sin(a),-r0*1.004*math.cos(a),z))
    m=len(zs)
    for i in range(n):
        for j in range(m-1): f.append((i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1))
    me.from_pydata(vs,[],f); uv=me.uv_layers.new()
    for l in me.loops: i,j=divmod(l.vertex_index,m); uv.data[l.index].uv=((i/n+.5)%1 if 0 else i/n+1/6,j/(m-1))
    me.shade_smooth(); me.materials.append(imat('label',H+'label.png',.38,coat=.25)); o=bpy.data.objects.new('label',me); coll.objects.link(o); o.parent=e
    sm=saucem(); k.lathe('sauce',[(.755,0),(.757,.15),(.752,r0-.008)],sm,64,'z')
    # beans packed round the waist
    r=np.random.default_rng(1); pack=[]
    for i in range(330):
        a=r.uniform(0,6.283); q=r.uniform(.10,r0-.022); o=bpy.data.objects.new('pb',bm[i%4]); coll.objects.link(o); o.parent=e; o.location=(q*math.cos(a),q*math.sin(a),.762+.026*r.uniform(0,1)+.020*(1-((q-.10)/.12))); o.rotation_euler=tuple(r.uniform(-.7,.7,2))+(r.uniform(0,6.28),); pack.append(o)
    # drips over the rim
    for i,(a,L) in enumerate([(-1.35,.17),(-1.75,.09),(-.5,.12),(.3,.07),(2.2,.13),(3.0,.21),(-2.55,.11),(1.3,.10)]):
        pts=[(r0-.012,.772),(r0,.806),(r0+.010,.80),(r0+.0085,.775),(r0+.004,.74),(r0+.004,.80-L)]
        o=k.tube('drip',[(q*math.cos(a+.02*j),q*math.sin(a+.02*j),z) for j,(q,z) in enumerate(pts)],.007+.002*(i%3),sm); 
        b=k.lathe('dripend',[(-.016,0),(-.011,.009),(0,.012),(.012,.008),(.02,0)],sm,14,'z'); b.location=((r0+.003)*math.cos(a+.1),(r0+.003)*math.sin(a+.1),.80-L)
    # opened lid, hinged at the back
    ld=empty(coll,'lid',e); ld.location=(0,r0-.002,.803); ld.rotation_euler=(math.radians(68),0,0); kl=Kit(coll,ld); L=[]
    rr=np.random.default_rng(3); nn=72; vs=[(0,r0*.98,0)]; f=[]
    for j,q in enumerate((.35,.55,.6,.8,.85,.985)):
        for i in range(nn):
            a=2*math.pi*i/nn; R=q*r0*(1+(rr.uniform(-.018,.012) if j==5 else 0)); vs.append((R*math.cos(a),r0*.98+R*math.sin(a),(.004 if j in(2,3) else 0)))
    for i in range(nn): f.append((0,1+i,1+(i+1)%nn))
    for j in range(5):
        for i in range(nn): a=1+j*nn+i; b=1+j*nn+(i+1)%nn; f.append((a,a+nn,b+nn,b))
    kl.add('lid',vs,f,tin,solid=.002)
    return e,pack
def rugobj(coll):
    c=nmat('rug',(.20,.21,.24),(.30,.30,.31),260,1,1,.006); m=c; k=Kit(coll); L,Wd=1.45,.78
    o=k.grid('rug',lambda u,w:(u,w,0),np.linspace(0,1,120),np.linspace(0,1,56),m,solid=.0); o.modifiers.new('s','SOLIDIFY').thickness=.012; o.modifiers['s'].offset=-1
    # border stripe by material
    b=nmat('rug2',(.50,.46,.38),(.58,.54,.45),260,1,1,.006); o.data.materials.append(b)
    for p in o.data.polygons:
        x=np.mean([o.data.vertices[i].co.x for i in p.vertices]); y=np.mean([o.data.vertices[i].co.y for i in p.vertices])
        d=min(min(x,1-x)*L,min(y,1-y)*Wd); p.material_index=1 if .06<d<.10 or d<.012 else 0
    return o
RUG=(2.72,1.52,1.45,.78)
def set_rug(o,u,beans,x0=RUG[0],y0=RUG[1]):
    """u 0..1 unrolls from the right end; lumps where beans are"""
    L,Wd=RUG[2],RUG[3]; X=np.repeat(np.linspace(0,1,120),56); Y=np.tile(np.linspace(0,1,56),120); s=(1-X)*L; front=u*(L+.05)
    x=x0+X*L; y=y0+Y*Wd; z=np.full(len(X),.013)
    for bx,by in beans: z=np.maximum(z,.013+.024*np.exp(-((x-bx)**2+(y-by)**2)/.0011))
    z=z+.004*np.sin(X*17+Y*3)*np.sin(Y*9)
    R0=.075; rolled=s>front; q=np.clip(s-front,0,None); th=0; Rt=R0*np.sqrt(np.clip((L-front)/L,.02,1)); 
    # spiral: outer radius shrinks as it unrolls
    a=q/np.maximum(.02,Rt*.75); rad=np.maximum(.016,Rt-.0062*a/6.283*2); cx=x0+L-front; zz=.013+Rt-rad*np.cos(a); xx=cx-rad*np.sin(a)
    x=np.where(rolled,xx,x); z=np.where(rolled,zz,z); o.data.vertices.foreach_set('co',np.stack([x,y,z],1).astype('f').ravel()); o.data.update()
def clippers(coll):
    e=empty(coll,'clip'); k=Kit(coll,e); bl=pm('clipblk',(.018,.018,.02),.38); ch=pm('chrome',(.75,.75,.76),.09,1)
    prof=[(-.085,0),(-.084,.014),(-.07,.021),(-.02,.019),(.03,.022),(.055,.023),(.066,.019),(.068,0)]; o=k.lathe('cb',prof,bl,32,'x'); o.scale=(1,1,.72)
    k.box('head',(.078,0,.002),(.024,.044,.014),ch,.002)
    for i in range(15): k.box('t',(.095,-.0203+.0029*i,.001),(.013,.0014,.003),ch,0)
    k.box('sw',(.01,0,.0165),(.022,.011,.006),pm('swr',(.55,.05,.03),.4),.002); k.box('band',(-.045,0,0),(.004,.0425,.031),ch,.002)
    pts=[(-.084,0,0),(-.12,.004,-.006),(-.17,.03,-.012),(-.24,.02,-.013),(-.32,.07,-.013),(-.42,.09,-.013),(-.55,.20,-.013),(-.75,.24,-.013),(-1.0,.40,-.013)]; k.tube('cord',pts,.0032,bl)
    return e
def desk(coll):
    e=empty(coll,'desk'); k=Kit(coll,e); nv=pm('desknavy',(.012,.022,.05),.3,0,.3); top=pm('desktop',(.30,.31,.33),.2,0,.4); R=1.9
    f=lambda x:-(math.sqrt(R*R-x*x)-math.sqrt(R*R-.75**2))*1.0
    me=k.grid('front',lambda u,w:((u-.5)*1.5,f((u-.5)*1.5)-.0,.02+w*.70),np.linspace(0,1,40),np.linspace(0,1,3),imat('deskf',H+'desk.png',.3,emit=.35,coat=.3)); uv=me.data.uv_layers.new()
    for l in me.data.loops: i,j=divmod(l.vertex_index,3); uv.data[l.index].uv=(i/39,j/2)
    v=[((i/39-.5)*1.62,f((i/39-.5)*1.5)-.05,z) for z in(.72,.765) for i in range(40)]+[(s*.81,.42,z) for z in(.72,.765) for s in(-1,1)]
    fc=[tuple(range(40,80))+(83,82),tuple(range(39,-1,-1))+(80,81)]+[(i,i+1,41+i,40+i) for i in range(39)]+[(39,81,83,79),(80,0,40,82),(81,80,82,83)]; k.add('dt',v,fc,top,smooth=False,bevel=.006)
    for s in(-1,1): k.box('side',(s*.745,.19,.36),(.03,.44,.70),nv,.004)
    pap=pm('paper',(.75,.74,.70),.8)
    sh=[k.box('pap',(.0+.004*i,-.02,.768+.0015*i),(.21,.297,.0012),pap,0,rot=(0,0,2*i-3)) for i in range(4)]
    k.lathe('mug',[(0,0),(0,.04),(.095,.042),(.095,.037),(.01,.034)],pm('mug',(.62,.60,.55),.3),28,'z').location=(.48,.0,.765)
    k.tube('mic',[(-.36,.06,.765),(-.36,.05,.86),(-.31,.03,.93),(-.25,.02,.96)],.006,pm('blackplastic',(.018,.018,.02),.4)); o=k.lathe('micb',[(0,0),(0,.05),(.012,.05),(.014,0)],pm('blackplastic',(.018,.018,.02),.4),24,'z'); o.location=(-.36,.06,.765); o=k.lathe('mich',[(-.03,0),(-.025,.012),(.02,.017),(.035,0)],pm('blackplastic',(.018,.018,.02),.4),16,'x'); o.location=(-.24,.02,.965)
    return e,sh
