"""NOISE COMPLAINT: the people who were (or looked) too loud, the one-man band, two cops and their car, the library, papers, notebook, cricket, loading the revolver.
MAKE[letter](d) builds a person; b bongos, c chips, l librarian, q mime, u loud look, h loud shirt, p bread, e elbows, k j cops, n the noisy man."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base, gear as G, food as FD, noir as N, people as Q, folk as FO, crowd as CR, troupe as TR, shrimp as S, spag, setpieces as SP, mel as ME, opinion as O, uniform as U, veh as VH
from base import box, boxes, mesh, tube, lathe
from people import mat, prim, link, cloth, fabric, attr
from setpieces import text
from motion import smooth
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'; WK=.125
M_=O.M_; group=O.group; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x)
def joined(L,name): import props as K; bpy.context.view_layer.update(); return K.join(L,name)
# ------------------------------------------------------------------ people
CS=lambda i:f'outfit_male_casualsuit0{i}'
def man(eth,old,weight,skin,hair,garment,col,eyes='eyes_brown.png',brow='eyebrows_eyebrow003',extra={},b_={},shoes=(.015,.015,.017),muscle='average',fem=False,shoe='shoes_shoes01'):
    """col: a colour, or a material function of the garment"""
    sh=FO.fem(eth,old) if fem else Q.shape(eth,old,muscle,weight,.35); m=col if callable(col) else cloth(col,normal=1.2)
    h=FO.Folk(dict(CR.base,shape={**sh,**extra},skin=skin,eye_colour=eyes,eyebrows=brow,base=b_,**({'hair':hair} if hair else {}),dress=[(garment,m,None),(shoe,cloth(shoes,rough=.4),None)])); CR.finish(h); TR.slim(h); h.TALL=1.; h.gn=garment; return h
def zoned(top,low,waist=1.0):
    """garment material: a pattern above the waist, plain below. top(tree, rest vector socket) returns a colour socket"""
    def make(s,name,meta):
        m=cloth((1,1,1),normal=1.2)(s,name,meta); t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; shade=p.inputs['Base Color'].links[0].from_socket; a=attr(t); q=n.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=s.ground+waist; L.new(q.outputs[2],g.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*low,1); L.new(top(t,a.outputs['Vector'],q),x.inputs[7]); y=n.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; L.new(x.outputs[2],y.inputs[6]); L.new(shade,y.inputs[7]); L.new(y.outputs[2],p.inputs['Base Color']); return m
    return make
def stripes(t,v,q):
    n,L=t.nodes,t.links; w=n.new('ShaderNodeMath'); w.operation='PINGPONG'; w.inputs[1].default_value=.022; L.new(q.outputs[2],w.inputs[0]); g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.011; L.new(w.outputs[0],g.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); x.inputs[6].default_value=(.86,.85,.82,1); x.inputs[7].default_value=(.012,.012,.014,1); return x.outputs[2]
def hawaii(t,v,q):
    """hibiscus, pineapple yellow and a blue that can be heard"""
    n,L=t.nodes,t.links; last=None; col=n.new('ShaderNodeRGB'); col.outputs[0].default_value=(.0,.34,.62,1); last=col.outputs[0]
    for i,(sc,th,c) in enumerate(((11,.34,(.95,.62,.02)),(15,.33,(.02,.50,.10)),(9,.36,(.92,.03,.16)),(9,.13,(1.,.75,.10)))):
        o=n.new('ShaderNodeMapping'); o.inputs['Location'].default_value=(0,0,0) if i>1 else (i+3.3,i*2.7,1.9*i); L.new(v,o.inputs[0]); k=n.new('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=26; L.new(v,k.inputs[0]); w=n.new('ShaderNodeTexVoronoi'); w.inputs['Scale'].default_value=sc; L.new(o.outputs[0],w.inputs['Vector']); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.35; L.new(k.outputs[0],a.inputs[0]); L.new(w.outputs['Distance'],a.inputs[2]); g=n.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=th+.17; L.new(a.outputs[0],g.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs[0],x.inputs[0]); L.new(last,x.inputs[6]); x.inputs[7].default_value=(*c,1); last=x.outputs[2]
    return last
def tiedye(t,v,q):
    n,L=t.nodes,t.links; w=n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=5; w.inputs['Distortion'].default_value=2.5; L.new(v,w.inputs[0]); r=n.new('ShaderNodeValToRGB'); L.new(w.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.55,.05,.02,1); e[1].position=.70; e[1].color=(.03,.22,.35,1)
    for p,c in((.43,(.85,.38,.02)),(.56,(.75,.62,.12))): e.new(p).color=(*c,1)
    return r.outputs[0]
def bongoman():
    h=man('african',.25,'average','skin_young_african_male.jpg' if os.path.exists(HERE+'/human/textures/skin_young_african_male.jpg') else 'skin_middleage_african_male.jpg','hair_afro01',CS(3),zoned(tiedye,(.16,.10,.06)),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-oval':.4},{'mouth-corner-puller':.3},shoes=(.30,.18,.09)); return h
def chips():
    return man('caucasian',.25,'average','skin_young_caucasian_female.jpg','hair_ponytail01','outfit_female_casualsuit01',(.60,.12,.22),'eyes_green.png','eyebrows_eyebrow003',{'head/head-round':.3},{},fem=True,shoes=(.7,.7,.7))
def librarian():
    h=man('caucasian',.95,'average','skin_old_caucasian_female.jpg','hair_rehmanpolanski_hair_bun_brown','outfit_female_casualsuit02',(.24,.29,.17),'eyes_ice.png','eyebrows_eyebrow002',{'head/head-oval':.4,'nose/nose-scale-depth-incr':.4},{'eye-left-slit':.35,'eye-right-slit':.35},fem=True); FO.grey_hair(h); CR.specs(h,mat('SpecG',(.70,.50,.18),.25,1.),.024); return h
def mime():
    h=man('caucasian',.25,'average','skin_young_caucasian_male.jpg','hair_short04',CS(3),zoned(stripes,(.012,.012,.014)),'eyes_brown.png','eyebrows_eyebrow001',{'head/head-oval':.6},{'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5}); mt=h.parts['body'].data.materials[0]; t=mt.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; old=p.inputs['Base Color'].links[0].from_socket
    if 'rest' not in h.parts['body'].data.attributes: FO.attrs(h.parts['body'])
    a=attr(t); q=n.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0])
    def op(o,a_,b=None):
        x=n.new('ShaderNodeMath'); x.operation=o
        for i,y in enumerate((a_,b)):
            if y is None: continue
            if not isinstance(y,bpy.types.NodeSocket): x.inputs[i].default_value=y
            else: L.new(y,x.inputs[i])
        return x.outputs[0]
    ax=op('ABSOLUTE',q.outputs[0]); z=q.outputs[2]; fr=op('LESS_THAN',q.outputs[1],h.eye.y+.02); e=h.eye; mc=h.sk_mouth; col=old
    def lay(c,f):
        nonlocal col
        x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0]); L.new(col,x.inputs[6]); x.inputs[7].default_value=(*c,1); col=x.outputs[2]
    lay((.86,.85,.82),op('MULTIPLY',op('GREATER_THAN',z,h.sk['top']-.265),.90)); dz=op('ABSOLUTE',op('SUBTRACT',z,e.z)); wd=op('SUBTRACT',.0068,op('MULTIPLY',dz,.16)); lay((.01,.01,.012),op('MULTIPLY',op('MULTIPLY',op('LESS_THAN',op('ABSOLUTE',op('SUBTRACT',ax,e.x)),wd),op('LESS_THAN',dz,.040)),op('MULTIPLY',fr,op('GREATER_THAN',dz,.006))))
    d=op('ADD',op('POWER',op('DIVIDE',ax,.022),2.),op('POWER',op('DIVIDE',op('SUBTRACT',z,mc.z),.0095),2.)); lay((.45,.008,.012),op('MULTIPLY',op('LESS_THAN',d,1.),fr)); L.new(col,p.inputs['Base Color'])
    b=beret(); b.matrix_world=Tr((.018,h.sk['y']+.012,h.sk['top']-.012))@R_(-.12,'X')@R_(.22,'Y'); bpy.context.view_layer.update(); h.rigid('Head',[b],'beret'); return h
def beret(): f=fabric('Beret',(.010,.010,.012),.95,400,.4); o=lathe([(.0,.040),(.05,.038),(.105,.022),(.122,.002),(.110,-.014),(.088,-.018),(.086,-.030),(.082,-.030),(.080,-.012)],f,48,cap=False); s=lathe([(.004,.036),(.0035,.058),(0,.059)],f,8); return joined([o,s],'beret')
def loudlook(): return man('caucasian',.15,'average','skin_young_caucasian_male2.jpg','hair_short01',CS(1),(.30,.33,.36),'eyes_blue.png','eyebrows_eyebrow001',{'ears/l-ear-wing-incr':1.,'ears/r-ear-wing-incr':1.,'mouth/mouth-scale-horiz-incr':1.,'head/head-round':.4},{'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6})
def loudshirt():
    h=man('caucasian',.55,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS(3),zoned(hawaii,(.45,.36,.22)),'eyes_brown.png','eyebrows_eyebrow008',{'head/head-round':.6,'stomach/stomach-pregnant-incr':.9},{'mouth-corner-puller':.35},shoes=(.35,.20,.08)); CR.specs(h,mat('SpecK',(.012,.010,.010),.25)); return h
def bread(): h=man('african',.55,'average','skin_middleage_african_male.jpg','hair_short04','outfit_male_elegantsuit01',(.13,.15,.24),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-oval':.5},{'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5}); CR.specs(h,mat('SpecG',(.70,.50,.18),.25,1.),.022); return h
def elbows(): return man('asian',.45,'average','skin_middleage_asian_male.jpg','hair_short01',CS(3),(.55,.53,.47),'eyes_brown.png','eyebrows_eyebrow003',{'head/head-square':.3},{})
def hecop():
    h=man('caucasian',.45,'max','skin_middleage_caucasian_male.jpg','hair_short02',CS(3),(.018,.030,.085),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-round':.5,'stomach/stomach-pregnant-incr':.5,'cheek/l-cheek-volume-incr':.5,'cheek/r-cheek-volume-incr':.5},{'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5}); U.cap(h,(.016,.026,.075)); U.dress(h,CS(3),'POLICE',(.9,.9,.92)); return h
def shhh(col):
    """the kit's T-shirt with this film's own print, gen/shirt_shhh_dye.jpg"""
    def make(s,name,meta):
        m=cloth(col,normal=1.2)(s,name,meta)
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and 'casualsuit04' in n.image.filepath and 'normal' not in n.image.filepath: n.image=Q.img(GEN+'shirt_shhh_dye.jpg')
        return m
    return make
def noisy():
    h=man('caucasian',.35,'average','skin_middleage_caucasian_male.jpg','hair_afro01',CS(4),shhh((.95,.10,.42)),'eyes_ice.png','eyebrows_eyebrow008',{'head/head-rectangular':.3,'mouth/mouth-scale-horiz-incr':.6},{'eye-left-opened-up':.9,'eye-right-opened-up':.9,'mouth-corner-puller':.6},muscle='average',shoes=(.9,.75,.05)); FO.grey_hair(h,(.55,.12,.0),(1.,.62,.05),.6); return h
MAKE=dict(s=lambda d:S.shrimp(),b=lambda d:bongoman(),c=lambda d:chips(),l=lambda d:librarian(),q=lambda d:mime(),u=lambda d:loudlook(),h=lambda d:loudshirt(),p=lambda d:bread(),e=lambda d:elbows(),k=lambda d:hecop(),j=lambda d:U.cop(),n=lambda d:noisy())
# ------------------------------------------------------------------ things
def bongos(at):
    """a pair on a stand, skins at 1.0 m"""
    w=M_('BongoWood',(.42,.13,.035),.3,Coat_Weight=.6); s=O.steel(); k=M_('BongoSkin',(.82,.74,.58),.6); L=[]; x0=-.115
    for r,x in((.095,-.115),(.115,.11)): L+=[lathe([(r*.86,0),(r*.98,.08),(r,.165),(r*.96,.168)],w,40,cap=False),lathe([(.0,.176),(r*.95,.176),(r*1.01,.170)],k,40,cap=False),lathe([(r*1.02,.150),(r*1.045,.150),(r*1.045,.166),(r*1.02,.166)],s,40,cap=False)]; [o.data.transform(Tr((x,0,.80))) for o in L[-3:]]
    L.append(prim('box',V((0,0,.88)),(.05,.05,.05),w)); L.append(tube([(0,0,.88),(0,0,.42)],.012,s,10)); [L.append(tube([(0,0,.45),(.30*cos(a),.30*sin(a),0)],.010,s,8)) for a in(.5,2.6,4.7)]; o=joined(L,'bongos'); o.location=at; return o
def chipbag():
    m=M_('ChipBag',(.85,.42,.01),.22,.3,Coat_Weight=.5); n=14; P=[]; 
    for s in(-1,1):
        for i in range(n+1):
            for j in range(n+1): u,v=2*i/n-1,2*j/n-1; P.append((u*.085*(1-.05*v*v),s*.034*max(0,(1-u**4)*(1-v**4))**.6+.002*sin(u*20+v*13),v*.115))
    F=[(k*(n+1)**2+i*(n+1)+j,k*(n+1)**2+(i+1)*(n+1)+j,k*(n+1)**2+(i+1)*(n+1)+j+1,k*(n+1)**2+i*(n+1)+j+1) for k in(0,1) for i in range(n) for j in range(n)]; r=M_('BagInk',(.55,.01,.01),.4); L=[mesh('bag',P,F,m)]
    for sx in(1,-1): L+=[text(s,(0,-.040*sx,z),sz,r,(90,0,0 if sx>0 else 180),.0004) for s,z,sz in(('EXTRA',.030,.030),('CRUNCH',-.004,.034),('CHIPS',-.038,.030))]
    return group(L,'chipbag')
def chip(): return group([mesh('chip',[(.026*cos(a)*r,.020*sin(a)*r,.010*(cos(a)*r)**2) for r in(.02,.6,1) for a in np.linspace(0,2*pi,17)[:-1]],[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(2) for j in range(16)],M_('Chip',(.88,.60,.16),.5))],'chip')
def baguette():
    b=FD.noisy('Crust',[(.3,(.50,.20,.05)),(.7,(.78,.44,.14))],14,.55,.35,.002,4); c=M_('Crumb',(.88,.72,.46),.8); z=np.linspace(-.34,.34,26); L=[tube([(0,.012*sin(q*4),q) for q in z],[.036*max(.05,1-abs(q/.345)**4)**.5 for q in z],b,18)]
    for i in range(6): q=-.23+.092*i; L.append(prim('sph',V((0,-.030,q)),(.022,.016,.080),c,(.0,.55,0),0,16))
    return group(L,'baguette')
def stick(): return group([tube([(0,0,-.10),(0,0,.24),(0,0,.27),(0,0,.285),(0,0,.292)],[.0085,.0065,.0055,.0085,.003],M_('Stick',(.80,.58,.32),.4),10)],'stick')
PROP=dict(chips=chipbag,chip=chip,baguette=baguette,stick=stick)
def keepers(n):
    """what is left on top of the spaghetti"""
    if n=='baguette': o=baguette(); return o
    if n=='beret': return beret()
    if n=='specs': m=mat('SpecG2',(.70,.50,.18),.25,1.); return joined([tube([(sx*.030+.024*cos(a),0,.024*sin(a)) for a in np.linspace(0,2*pi,30)],.0018,m,6) for sx in(-1,1)]+[tube([(-.006,0,0),(.006,0,0)],.0018,m,6)]+[tube([(sx*.054,0,0),(sx*.058,.11,0)],.0018,m,6) for sx in(-1,1)],'specsk')
def stack(at,H=1.02,n=170):
    """complaints"""
    r=random.Random(3); L=[]; h=H/n; x=y=0; M=[M_('Paper%d'%i,c,.9) for i,c in enumerate(((.84,.82,.76),(.76,.73,.66),(.88,.87,.84),(.80,.70,.42)))]; it=[]
    for i in range(n): x+=r.uniform(-.006,.006); y+=r.uniform(-.005,.005); x*=.97; y*=.97; e=r.choice((0,0,.004,.010,.018)); it.append(((at[0]+x-.105-e,at[1]+y-.148,at[2]+i*h),(at[0]+x+.105+e*.5,at[1]+y+.148+e,at[2]+(i+.86)*h),r.choice((0,0,0,1,2,2,3)) if r.random()<.9 else 3))
    return boxes(it,M,'stack')
def page(name,W,H,draw,paper=(240,234,216)):
    p=GEN+name+'.png'
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(W,H),paper); d=ImageDraw.Draw(im); f=lambda s,w='Medium':ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,s); draw(im,d,f); im.save(p,compress_level=1); m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(p,check_existing=False); q=t.nodes['Principled BSDF']; t.links.new(i.outputs[0],q.inputs['Base Color']); q.inputs['Roughness'].default_value=.8; return m
def sheetobj(m,w,h):
    o=mesh('page',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; return o
def form():
    def dr(im,d,f):
        k=(28,28,34); b=(24,44,130); r=(176,22,22); d.rectangle((40,40,1160,1510),outline=k,width=5); d.text((600,130),'NOISE COMPLAINT',font=f(108,'ExtraBold'),fill=k,anchor='mm'); d.line((40,215,1160,215),fill=k,width=5)
        for i,(a,c) in enumerate((('WHO:','guy with bongos'),('HOW LOUD:','medium'),('WHEN:','Tuesdays'),('WHAT SHOULD WE DO?','send a polite letter'))): y=265+i*205; d.text((85,y),a,font=f(46,'Bold'),fill=k); d.text((120,y+66),c,font=f(82,'MediumItalic'),fill=b); d.line((85,y+176,1115,y+176),fill=(120,120,120),width=3)
        t=__import__('PIL.Image',fromlist=['Image']).new('RGBA',(900,260),(0,0,0,0)); e=__import__('PIL.ImageDraw',fromlist=['ImageDraw']).Draw(t); e.rectangle((8,8,891,251),outline=(*r,230),width=14); e.text((450,130),'NO. 1 OF 400',font=f(110,'ExtraBold'),fill=(*r,230),anchor='mm'); t=t.rotate(9,expand=True); im.paste(t,(160,1130),t)
    return sheetobj(page('form',1200,1550,dr),.21,.271)
def book(L=None):
    """his book. It is a book"""
    def dr(im,d,f):
        k=(30,30,36); b=(24,44,130); r=(176,22,22); [d.line((60,190+i*118,1140,190+i*118),fill=(150,170,200),width=3) for i in range(9)]; d.line((150,0,150,1300),fill=(210,120,120),width=3); d.text((640,115),'MY BOOK',font=f(100,'ExtraBold'),fill=k,anchor='mm')
        if L:
            for i,(s,c) in enumerate(L): d.text((190,205+i*118),s,font=f(84,'MediumItalic') if c==0 else f(92,'ExtraBold'),fill=b if c==0 else r)
            return
        for i,s in enumerate(('looks loud','loud shirt','bread','elbows')): y=205+i*118; d.text((190,y),s,font=f(84,'MediumItalic'),fill=b); d.line([(990,y+50),(1015,y+85),(1075,y+5)],fill=r,width=14,joint='curve')
        d.text((190,205+5*118),'did they do it?',font=f(84,'MediumItalic'),fill=b); d.text((190,205+6*118),'THEY COULD HAVE',font=f(88,'ExtraBold'),fill=r); d.text((190,205+7*118),'= ENOUGH',font=f(100,'ExtraBold'),fill=r); d.line((190,205+7*118+118,720,205+7*118+110),fill=r,width=12)
    a=sheetobj(page('book',1200,1300,dr),.150,.1625); c=M_('BookCover',(.05,.018,.012),.45); L=[a,box((-.080,.001,-.086),(.080,.006,.086),M_('Paper2',(.88,.87,.84),.9)),box((-.084,.006,-.090),(.084,.010,.090),c)]; w=O.steel()
    for i in range(12): x=-.066+.012*i; L.append(tube([(x,.004+.010*cos(a_),.086+.010*sin(a_)) for a_ in np.linspace(0,2*pi,12)],.0011,w,5))
    return group(L,'book')
def cricket(at):
    b=FD.noisy('Cricket',[(.3,(.045,.055,.012)),(.7,(.15,.17,.035))],60,.35,.4,.001,3,Coat_Weight=.6); k=M_('CrickEye',(.006,.005,.006),.05,Coat_Weight=1.); w=M_('CrickWing',(.20,.17,.05),.3,Coat_Weight=.8); A=[prim('sph',V((0,.012,.016)),(.016,.046,.015),b,(.12,0,0),0,20),prim('sph',V((0,-.012,.019)),(.017,.018,.017),b,bevel=0),prim('sph',V((0,-.024,.018)),(.014,.013,.015),b,bevel=0)]
    for s in(-1,1):
        A+=[prim('sph',V((s*.0062,-.027,.022)),(.005,.005,.006),k,bevel=0),prim('sph',V((s*.004,.014,.0235)),(.009,.040,.004),w,(.12,s*.3,0),0,16),tube([(s*.003,-.029,.024),(s*.012,-.046,.040),(s*.022,-.050,.056),(s*.034,-.044,.066)],[.0007,.0006,.0005,.0003],b,5),tube([(s*.008,.006,.014),(s*.020,.022,.040),(s*.022,.034,.010),(s*.024,.044,.0008)],[.0032,.0020,.0012,.0008],b,7)]
        A+=[tube([(s*.006,y,.013),(s*.018,y-.004,.018),(s*.024,y-.008,.0008)],[.0015,.0011,.0006],b,5) for y in(-.004,-.016)]
    o=joined(A,'cricket'); o.matrix_world=Tr(at)@R_(.7,'Z')@Matrix.Scale(1.5,4); return [o]
# ------------------------------------------------------------------ loading the revolver
def loading(g,fr,T,key,M,k):
    """k=dict(t0 first bullet, step, shut). M(t) is the gun; g the cylinder"""
    br=mat('Brass',(.80,.52,.18),.22,1.); ld=mat('Lead',(.32,.29,.27),.4,1.); B=[]
    for i in range(k.get('n',6)): B.append(joined([prim('cyl',V((0,.004,0)),(.0155,.036,.0155),br,(0,0,0),0,16) if 0 else lathe([(.0,.0),(.0088,.0),(.0088,.002),(.0076,.003),(.0076,.028),(.0,.028)],br,18),lathe([(.0074,.028),(.0072,.034),(.004,.041),(0,.043)],ld,18,cap=False)],'bullet'))
    turn=R_(pi/2,'X')         # nose towards -Y
    for f in fr:
        t=T(f); m=M(t); u=1-smooth((t-k['shut'])/.10); C=m@Tr(V((0,-.073,.068)).lerp(V((.047,-.066,.046)),u))@R_(9*max(0,t-k['shut']-.02)*(t<k['shut']+.6)+(5.4 if t>=k['shut']+.6 else 0),'Y'); key(g,C,f)
        for i,b in enumerate(B): a=pi/3*i+pi/6; w=max(0,1-max(0,(t-k['t0']-k['step']*i))/.20)**1.3; key(b,C@Tr((.0205*cos(a),.0265+.17*w,.0205*sin(a)))@turn,f,1. if w<.999 else .001)
def palmful(A,fr,T,key):
    """lint, a button, one noodle"""
    l=FD.noisy('Lint',[(.3,(.30,.30,.34)),(.7,(.55,.54,.58))],40,1.,.6,.002,4); r=np.random.default_rng(4); P=[]
    for i in range(70): p=r.normal(size=3); p/=np.linalg.norm(p); d=r.normal(size=3); P.append([tuple((p*.011+d*.0035*sin(j*.9+i)+np.array([0,0,.010]))) for j in range(7)])
    L=[FD.obj(FD.blob(5,.0115,l,squash=.75,sub=3,amp=.3))]; L[0].location=(0,0,.010); s=ME.Skin((70,7),.0005,l,4); s.put(P); s.o.name='fluff'; L.append(s.o); a=group(L,'lint')
    bl=M_('CoatButton',(.09,.045,.02),.3,Coat_Weight=.6); bk=M_('BtnHole',(.01,.008,.006),.8); b=group([lathe([(.0,.0025),(.009,.0025),(.0105,.0045),(.0135,.0045),(.0145,.002),(.0135,0),(0,0)],bl,32)]+[prim('cyl',V((x*.0032,y*.0032,.0027)),(.0026,.0026,.0008),bk,bevel=0,seg=12) for x in(-1,1) for y in(-1,1)],'button')
    q=ME.Skin((1,40),.0032,spag.pasta(),8); u=np.linspace(0,1,40); q.put([np.stack([-.045+.09*u,.012*np.sin(u*9),.004+.004*np.abs(np.sin(u*6))],1)]); q.o.name='onenoodle'
    for f in fr:
        t=T(f); g=A['s'].grip('Left',t); c=g.translation; d=-(g.to_3x3().col[1]); d.z=0; d.normalize(); sd=V((0,0,1)).cross(d); up=V((0,0,1))
        def put(o,x,y,z,rz): key(o,Tr(c+sd*x+d*y+up*z)@R_(rz,'Z'),f)
        put(a,.018,-.012,-.012,0); put(b,-.022,-.004,-.012,.4); put(q.o,.002,.024,-.010,.5+math.atan2(sd.y,sd.x))
# ------------------------------------------------------------------ the library
SILENT=(.62,1.42); LT=1.02
def library():
    O.shell(mat('LibW',(.16,.20,.15),.8),base.texmat('LibF','wood_floor',2.0,(.62,.40,.27)),y1=2.6,low=M_('DarkWood',(.085,.040,.020),.35)); N.night((.03,.026,.02)); wd=M_('LibWood',(.13,.055,.022),.38,Coat_Weight=.3); r=random.Random(7); C=[(.30,.03,.025),(.05,.11,.22),(.06,.17,.08),(.40,.27,.09),(.16,.08,.05),(.50,.45,.35),(.20,.04,.13),(.03,.03,.035)]; mt=[M_('Spine%d'%i,c,.6) for i,c in enumerate(C)]+[M_('SpineGold',(.75,.52,.18),.35,.8)]; it=[]; y=2.6; sh=[]
    for x0 in(-2.75,-1.55,-.35,.85,2.05,3.25):
        sh+=[((x0-.03,y-.34,0),(x0+.03,y,2.72)),((x0,y-.34,2.68),(x0+1.2,y,2.75))]
        for k in range(7):
            z=.10+.37*k; sh.append(((x0,y-.33,z-.03),(x0+1.2,y,z))); x=x0+.04
            while x<x0+1.12:
                w=r.uniform(.018,.052); h=r.uniform(.20,.31); d=r.uniform(.20,.27); c=r.randrange(8)
                if r.random()<.05: x+=r.uniform(.04,.10); continue
                it.append(((x,y-d,z),(x+w-.002,y-.03,z+h),c)); it.append(((x-.0,y-d-.0012,z+h*.78),(x+w-.002,y-d,z+h*.82),8)); x+=w
    boxes(it,mt,'books'); boxes(sh,[wd],'shelves',.004); box((-.10,.72,0),(2.9,1.10,LT),wd,'counter',.012); box((-.14,.68,LT),(2.95,1.14,LT+.04),M_('DarkWood',(.085,.040,.020),.35),'top',.008); g=M_('GoldF',(.55,.36,.10),.35,1.)
    box((-.0+.10,.710,.52),(1.30,.722,.80),M_('Plaque',(.75,.72,.62),.6)); text('SILENCE',(.70,.704,.66),.20,M_('InkF',(.02,.02,.025),.6),(90,0,0),.001)
    for i,(w,c) in enumerate(((.24,0),(.22,3),(.25,1),(.20,5))): box((1.30-w/2,.80,LT+.04+.045*i),(1.30+w/2,1.02,LT+.083+.045*i),mt[c],'pilebook',.004)
    # a banker's lamp
    q=V((.10,.96,LT+.04)); a=lathe([(.075,0),(.078,.012),(.02,.022),(.010,.04),(.010,.28),(0,.29)],g,28); a.location=q; gm=M_('GreenGlass',(.01,.24,.07),.12,Coat_Weight=1.,Emission_Strength=.5); gm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.02,.55,.14,1); P=[(x*.13,q.y-.06+.075*cos(b)*1.,q.z+.27+.055*sin(b)) for x in np.linspace(-1,1,9) for b in np.linspace(0,pi,13)]; o=mesh('shade',[(p[0]+q.x,p[1]+.05,p[2]) for p in P],[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(8) for j in range(12)],gm); o.modifiers.new('s','SOLIDIFY').thickness=.004; N.point((q.x,q.y-.02,q.z+.24),7,(1,.75,.4),.05)
    G.area((-.2,-1.2,2.9),(.2,1.1,1.1),1.6,85,(1,.82,.58)); G.area((2.4,-1.6,2.5),(.4,1.,1.3),1.3,40,(.75,.86,1.)); G.area((.4,2.0,2.85),(.4,1.6,1.2),1.2,38,(1,.76,.48))
# ------------------------------------------------------------------ the police
def cruiser():
    """front towards -Y"""
    class Car(VH.Veh):
        def build(s):
            r=s.root; C=VH.chrome(); P=VH.paint('CopBlack',(.008,.009,.012),.16); w=VH.paint('CopWhite',(.78,.79,.80),.22); gl=M_('CopGlass',(.010,.014,.020),.05,Coat_Weight=1.)
            W=lambda u:.86*(1-.13*max(0,(.14-u)/.14)**2)*(1-.08*max(0,(u-.88)/.12)**2); ZT=lambda u:(.78+.12*min(1,u/.34))-.14*max(0,(.06-u)/.06)**2-.05*max(0,(u-.94)/.06)**2; VH.hull(-2.35,2.30,W,ZT,lambda u:.24,P,r,ny=110,crown=.05,e=.35)
            cz=lambda u:.82+.62*min(1,(u/.26))**.8*min(1,((1-u)/.24))**.8; VH.hull(-.98,1.55,lambda u:.70-.10*abs(2*u-1)**2,cz,lambda u:.70,gl,r,ny=90,crown=.03,e=.45); VH.hull(-.30,.90,lambda u:.60,lambda u:1.475-.03*abs(2*u-1)**4,lambda u:1.40,w,r,ny=20,crown=.02,e=.5)
            s.wheels=[(VH.wheel((x*.79,y,.34),.34,.22,r),.34) for x in(-1,1) for y in(-1.45,1.45)]
            for x in(-1,1):
                for y in(-1.45,1.45): VH.arch((x*.80,y,.34),.375,.12,.0,pi,P,r)
                boxes([((x*.855,-.78,.36),(x*.872,1.02,.80))],w,'door',.006,r); VH.text('POLICE',(x*.876,.12,.60),.34,VH.black(),(pi/2,0,x*pi/2),r); boxes([((x*.50,-2.40,.56),(x*.76,-2.30,.69))],M_('VLamp',(1,.86,.6),.1,emit=5.),'lamp',.02,r)
            boxes([((-.44,-2.40,.50),(.44,-2.32,.68))],C,'grille',.01,r); boxes([((-.88,-2.46,.32),(.88,-2.34,.46)),((-.86,2.26,.32),(.86,2.38,.46))],VH.black(),'bumper',.03,r); s.lights=[]
            for x,c,n in((-1,(1,.02,.02),'FR'),(1,(.03,.10,1),'FB')): m=mat('Flash'+n,c,.2,emit=1.); boxes([((x*.04,.18,1.49),(x*.56,.34,1.60))],m,'bar',.02,r); s.lights.append(m)
    return Car()
def police(fr,at=(-3.0,-5.2),yaw=78,watts=1.):
    c=cruiser(); c.root.matrix_world=Tr((*at,0))@R_(math.radians(yaw),'Z'); VH.flash(c,fr); return c
# ------------------------------------------------------------------ the one-man band.  He stands at BP
BP=V((0,2.0,WK))
def beat(t,f=6.1,p=0.): return max(0,1-((t*f+p)%1)*2.6)
class Band:
    """amp(t): 0 silent and still .. 1 as loud as it goes"""
    def __init__(s,amp,fr,T,sign='LOUD',head='ME'):
        s.amp=amp; s.mv=[]; B=BP; st=O.steel(); k=M_('CabBlack',(.014,.014,.016),.7); gr=M_('CabTrim',(.40,.40,.42),.3,1.); cn=M_('Cone',(.85,.55,.03),.5); su=M_('ConeRim',(.60,.60,.62),.25,1.); cap=M_('ConeCap',(.55,.08,.02),.3,Coat_Weight=.6); ch=M_('DrumRed',(.72,.015,.03),.18,Coat_Weight=1.); hd=M_('DrumHead',(.86,.85,.80),.5); br=M_('Cymbal',(.86,.60,.20),.22,1.); s.r=random.Random(2)
        def mover(o,at,fn): s.mv.append((o,V(at),fn)); o.rotation_mode='XYZ'
        for sx in(-1,1):
            for i in range(3):
                w,h,d=1.02,.86,.72; c=B+V((sx*1.72,.55,.02+.43+i*.875)); o=group([box((-w/2,-d/2,-h/2),(w/2,d/2,h/2),k,'cab',.02)]+[tube([(sx_*(w/2-.02),-d/2-.006,-h/2+.03),(sx_*(w/2-.02),-d/2-.006,h/2-.03)],.012,gr,6) for sx_ in(-1,1)],'cab'); mover(o,c,lambda t,a,i=i,sx=sx:((.010*a*sin(t*83+i*2),.006*a*sin(t*97+i),.012*a*abs(sin(t*61+i))),(.0,.018*a*sin(t*47+i*3+sx),0)))
                q=lathe([(.0,-.055),(.10,-.075),(.11,-.12),(.30,-.012),(.345,.0),(.365,-.006)],cn,44,cap=False); e=lathe([(.0,-.025),(.06,-.040),(.105,-.085)],cap,30,cap=False)
                rm=lathe([(.355,-.004),(.375,-.018),(.400,-.010),(.402,.0)],su,44,cap=False)
                for o in(q,e,rm): o.data.transform(R_(pi/2,'X')); 
                rm.location=c+V((0,-d/2-.002,0)); g=group([q,e],'cone'); mover(g,c+V((0,-d/2-.004,0)),lambda t,a,i=i:((0,-.10*a*beat(t,4.,i*.33),0),(0,0,0),1+.10*a*beat(t,4.,i*.33)))
        def drum(at,r,h,tilt=0,face=None):
            L=[lathe([(r,0),(r,h)],ch,44,cap=False),lathe([(0,h),(r*.98,h)],hd,44,cap=False),lathe([(0,0),(r*.98,0)],hd,44,cap=False)]+[lathe([(r*1.0,z-.014),(r*1.05,z-.014),(r*1.05,z+.014),(r*1.0,z+.014)],st,44,cap=False) for z in(.01,h-.01)]; o=group(L,'drum'); 
            for q in L: q.data.transform(R_(tilt,'X'))
            return o
        bd=drum((0,0,0),.40,.42,pi/2); 
        for i,(a,sz,z) in enumerate(((head,.17,.17),(head,.17,.0),(head,.17,-.17))): x=text(a,(0,-.425,z),sz,M_('InkF',(.02,.02,.025),.6),(90,0,0),.001,'ExtraBold'); x.parent=bd
        mover(bd,B+V((0,-.62,.43)),lambda t,a:((0,.012*a*sin(t*71),.02*a*beat(t,2.)),(0,0,.02*a*sin(t*33)),1+.05*a*beat(t,2.)))
        for i,(x,y,z,r,h) in enumerate(((-.30,-.46,.86,.17,.14),(.10,-.56,.92,.15,.16),(.50,-.40,.84,.19,.24))): d=drum(0,r,h); mover(d,B+V((x,y,z-h)),lambda t,a,i=i:((0,0,.018*a*beat(t,4.,i*.4)),(-.18+.03*a*sin(t*50+i),0,0))); tube([(B.x+x,B.y+y+.02,WK+z-h),(B.x+x,B.y+y+.06,WK)],.013,st,8)
        for i,(x,y,z,r) in enumerate(((-.72,-.36,1.22,.24),(.86,-.30,1.20,.26),(-.98,-.10,1.62,.28),(1.02,.05,1.66,.24))):
            c=lathe([(.0,.022),(.03,.020),(.036,.004),(r*.6,-.006),(r,-.018),(r,-.0195),(.036,.0025)],br,48,cap=False); mover(c,B+V((x,y,z)),lambda t,a,i=i:((0,0,0),(.16+.34*a*sin(t*(23+3*i)+i),.30*a*sin(t*(19+2*i)+2*i),t*2))); tube([(B.x+x,B.y+y,WK),(B.x+x,B.y+y,WK+z)],.011,st,8)
        # a gong like a halo
        go=lathe([(.0,.02),(.13,.022),(.15,.004),(.52,.0),(.60,-.03),(.61,-.075)],br,56,cap=False); go.data.transform(R_(pi/2,'X')); mover(go,B+V((0,.95,1.78)),lambda t,a:((.03*a*sin(t*9),.05*a*sin(t*21),0),(.16*a*sin(t*21),0,.05*a*sin(t*13)))); tube([(B.x-.78,B.y+1.0,WK),(B.x-.78,B.y+1.0,2.75),(B.x+.78,B.y+1.0,2.75),(B.x+.78,B.y+1.0,WK)],.028,ch,12)
        # megaphones, pointing everywhere
        for i,(x,y,z,yaw,up) in enumerate(((-2.0,.25,2.86,14,6),(-1.42,.25,2.90,-16,14),(1.42,.25,2.90,16,14),(2.0,.25,2.86,-14,6),(-1.06,-.55,.92,-20,10),(1.18,-.55,.92,20,10),(-1.02,.98,2.80,-12,18),(1.02,.98,2.80,12,18))):
            w=M_('MegaW',(.85,.85,.82),.35); rr=M_('MegaR',(.72,.02,.02),.35); a=lathe([(.022,0),(.030,.03),(.034,.10),(.050,.17),(.082,.235),(.112,.27),(.116,.272),(.108,.262),(.045,.16),(.02,.10)],w,28,cap=False); q=lathe([(.040,-.03),(.044,-.02),(.040,.03),(.02,.031)],rr,24); 
            for o in(a,q): o.data.transform(R_(pi/2,'X')@Matrix.Scale(1.7,4))
            g=group([a,q],'mega'); mover(g,B+V((x,y,z)),lambda t,a_,i=i,yaw=yaw,up=up:((.01*a_*sin(t*77+i),0,.012*a_*sin(t*91+i)),(-math.radians(up)+.05*a_*sin(t*29+i),0,math.radians(yaw)+.05*a_*sin(t*37+i)),1+.09*a_*beat(t,8.,i*.3)))
            if z<1.5: tube([(B.x+x,B.y+y,WK),(B.x+x,B.y+y,WK+z-.05)],.013,st,8)
        # a chainsaw. It is not for anything
        og=M_('SawOrange',(.95,.22,.01),.3,Coat_Weight=.5); L=[box((-.09,-.05,-.08),(.17,.07,.09),og,'saw',.02),box((-.60,-.004,-.035),(-.08,.004,.040),st,'bar',.003),tube([(-.02,.01,.08),(.02,.01,.17),(.13,.01,.17),(.15,.01,.08)],.012,k,10)]+[box((-.60+.033*i,-.006,.040),(-.585+.033*i,.006,.052),k) for i in range(15)]; sw=group(L,'saw'); mover(sw,B+V((1.30,-.75,1.30)),lambda t,a:((.015*a*sin(t*150),.01*a*sin(t*131),.015*a*sin(t*143)),(0,.35+.05*a*sin(t*17),.1))); tube([(B.x+1.35,B.y-.74,WK),(B.x+1.35,B.y-.74,WK+1.22)],.014,st,8)
        for i in range(6):      # alarm clocks
            c=(.75,.05,.05) if i%2 else (.05,.30,.55); m=M_('Clock%d'%(i%2),c,.25,Coat_Weight=.7); x=(-1.95+.22*i) if i<3 else (1.50+.22*(i-3)); L=[prim('cyl',V((0,0,0)),(.15,.15,.07),m,(pi/2,0,0),.006,28),prim('cyl',V((0,-.036,0)),(.125,.125,.004),hd,(pi/2,0,0),0,28),box((-.003,-.042,0),(.003,-.039,.045),k),box((0,-.042,-.003),(.034,-.039,.003),k)]+[prim('sph',V((sx*.045,0,.085)),(.06,.05,.05),br,bevel=0) for sx in(-1,1)]; g=group(L,'clock'); mover(g,B+V((x,.12,2.74)),lambda t,a,i=i:((.02*a*sin(t*110+i),0,.03*a*abs(sin(t*57+i))),(0,.25*a*sin(t*120+i),0)))
        s.sign=N.neon(sign,(B.x,B.y+1.0,3.36 if len(sign)<6 else 3.62),.70 if len(sign)<6 else .62,(1.,.62,.05),10); e=s.sign.data.materials[0].node_tree; s.se=[n for n in e.nodes if n.type=='EMISSION'][0]
        # lights that have opinions
        s.L=[]
        for i,(at,to,c,w) in enumerate((((-2.6,-1.6,3.3),(0,2.,1.2),(1,.05,.10),230),((2.6,-1.6,3.3),(0,2.,1.2),(.08,.25,1),300),((-.8,3.9,3.6),(0,1.8,1.3),(.9,.10,1),420),((.9,3.9,3.4),(0,1.8,1.3),(1,.60,.05),420))): b=set(bpy.data.objects); G.area(at,to,.6,w,c); s.L.append((([o for o in bpy.data.objects if o not in b][0]).data,w))
        s.key=([G.area((.4,-1.4,2.5),(0,2.,1.4),1.1,60,(1,.80,.60))],)
        g=np.random.default_rng(8); n=240; s.sp=ME.Skin((n,3),.0042,ME.emit('Spark',(1.,.55,.12),30.),5); s.ph=g.random(n); s.sv=np.stack([g.normal(0,.55,n),g.normal(-.15,.4,n),g.uniform(3.6,5.6,n)],1); s.sx=np.where(np.arange(n)%2,1.12,-1.12)
        s.sl=[N.point((x,1.5,1.6),0,(1,.6,.2),.1) for x in(-1.12,1.12)]
    def tick(s,t):
        a=s.amp(t)
        for o,p,fn in s.mv: q=fn(t,a); o.location=p+V(q[0]); o.rotation_euler=q[1] if o.type!='EMPTY' else o.rotation_euler; (setattr(o,'rotation_mode','XYZ'),setattr(o,'rotation_euler',q[1])); o.scale=(q[2],)*3 if len(q)>2 else (1,)*3
        for i,(l,w) in enumerate(s.L): l.energy=w*(.18+.95*a*(((t*2.+i*.25)%1)<.5)) if a>.02 else w*.10
        s.se.inputs[1].default_value=(3+11*((t*2.)%1<.6))*a+.6
        if a<.3: s.sp.put(None)
        else:
            u=((t*1.15+s.ph)%1)*.95; p=lambda u:np.stack([BP.x+s.sx+s.sv[:,0]*u,1.35+s.sv[:,1]*u,.30+s.sv[:,2]*u-4.9*u*u],1); s.sp.put(np.stack([p(u),p(np.maximum(0,u-.012)),p(np.maximum(0,u-.026))],1))
        for l in s.sl: l.data.energy=90*a*(.8+.2*sin(t*60))
def glow(fr,T,amp):
    """what the show throws on the faces of people who look at it"""
    G.area((.3,.6,2.5),(.3,-2.1,1.5),.9,42,(1,.84,.70)); G.area((1.9,-4.0,3.0),(.4,-2.1,1.6),.8,60,(.45,.62,1.)); G.area((-2.2,-3.6,3.0),(-.4,-2.1,1.6),.8,46,(.6,.72,1.)); G.area((-1.6,-3.4,3.2),(.3,-5.6,.8),1.2,70,(.7,.8,1.))
    for i,(x,c,w) in enumerate(((-1.6,(1,.08,.10),24),(1.7,(.10,.30,1),30),(-.3,(1,.12,.9),20),(.6,(1,.62,.08),28))):
        b=set(bpy.data.objects); G.area((x,.9,2.2+.2*i),(.2,-2.1,1.5),.7,w,c); l=[o for o in bpy.data.objects if o not in b][0].data
        for f in fr: t=T(f); l.energy=w*(.25+1.1*amp(t)*(((t*2.+i*.25)%1)<.5)); l.keyframe_insert('energy',frame=f)
# ------------------------------------------------------------------ everything a shot can ask for
def extras(shot,A,fr,T,TICK,key,hide,THING):
    if 'stack' in shot: stack(*shot['stack'])
    if 'form' in shot: o=form(); o.matrix_world=Tr(shot['form'][0])@R_(shot['form'][1],'Z')@R_(-pi/2,'X')
    if 'gunlie' in shot: o=S.revolver(); o.matrix_world=Tr(shot['gunlie'][0])@R_(shot['gunlie'][1],'Z')@R_(pi/2,'Y')
    if 'bongos' in shot: bongos(shot['bongos'])
    if 'cricket' in shot:
        THING['cricket']=cricket(shot['cricket']); o=THING['cricket'][0]; M0=o.matrix_world.copy(); o['t']=1
        for f in fr: t=T(f); key(o,Tr((0,0,.0015*abs(sin(t*70))*((t%.8)<.45)))@M0,f)
    if 'police' in shot:
        k=dict(shot['police']); hop=k.pop('hop',None); c=police(fr,**k)
        if hop:          # the back of the car goes up, hop(t) degrees
            M0=c.root.matrix_world.copy(); ax=Tr((0,-1.45,.34))
            for f in fr: key(c.root,M0@ax@R_(math.radians(hop(T(f))),'X')@ax.inverted(),f)
    if 'band' in shot: TICK.append(Band(shot['band'],fr,T,shot.get('sign','LOUD'),shot.get('head','ME')))
    if 'glow' in shot: glow(fr,T,shot['glow'])
    if 'palmful' in shot: palmful(A,fr,T,key)
    if 'book' in shot:
        k=shot['book']; o=book(k.get('lines'))
        for f in fr: key(o,Tr(k['at'])@R_(k.get('yaw',0),'Z')@R_(k.get('tilt',0),'X')@R_(.01*sin(T(f)*2),'Y'),f)
    for k in shot.get('prop',[]):
        o=PROP[k['kind']](); hd=k.get('hand','Right'); off=Matrix(k['off']) if 'off' in k else Matrix.Identity(4)
        for f in fr:
            t=T(f); M=A[k['by']].grip(hd,t); M=M@Matrix.Rotation(-math.radians(35),4,'X') if hd=='Right' else M; key(o,M@off,f,k.get('big',1.)); on=(t<k['until'] if 'until' in k else True) and all(not(a<=t<b) for a,b in k.get('gone',[]))
            for q in [o]+list(o.children): hide(q,on,f)
    if 'toot' in shot:
        t0,at,sz=shot['toot']; FD.puff(fr,T,t0,V(at),sz,7,5,(.72,.80,.42),life=1.5,slow=.7)
    if 'wag' in shot:        # his tail has its own opinion: wag(t)=(to the side, up)
        o=A['s'].p.parts['tail']; me=o.data; n=len(me.vertices); v=np.empty(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); u=np.clip((v[:,1]-.12)/.42,0,1)**1.2
        me.shape_keys or o.shape_key_add(name='Basis')
        for nm,ax,g in(('wagside',0,.30),('wagup',2,.26)): q=v.copy(); q[:,ax]+=u*g; kb=o.shape_key_add(name=nm); kb.data.foreach_set('co',q.ravel()); kb.slider_min=-2; kb.slider_max=2
        for f in fr:
            w=shot['wag'](T(f))
            for nm,x in zip(('wagside','wagup'),w): kb=me.shape_keys.key_blocks[nm]; kb.value=x; kb.keyframe_insert('value',frame=f)
    if 'hatoff' in shot:
        a=A['s']; t0=shot['hatoff']; h=S.fedora((0,0,0)); M0=ME.headm(a,t0)@Tr(a.p.crown-a.p.eo)
        for f in fr:
            t=T(f); u=max(0,t-t0); hide(a.p.parts['fedora'],t<t0,f); hide(h,t>=t0,f); key(h,Tr(V(shot.get('blow',(-.3,-1.2,1.3)))*u*2.2+V((0,0,-1.2*u*u)))@M0@R_(-9*u,'X')@R_(5*u,'Z'),f)
