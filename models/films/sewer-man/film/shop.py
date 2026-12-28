from chars import *
F='/usr/share/fonts/truetype/'
import glob
from PIL import ImageFont
def font(sz,bold=True):
    c=[f for f in glob.glob(F+'**/*.ttf',recursive=True) if ('Bold' in f)==bold and 'Italic' not in f and 'Oblique' not in f and('DejaVuSans' in f or 'Liberation' in f)]
    return ImageFont.truetype(sorted(c)[0],sz) if c else ImageFont.load_default(sz)
def box(name,x0,x1,y0,y1,z0,z1,m,bev=0):
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    f=[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]
    o=new(name,v,f,m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def quad(name,p,m):
    return new(name,p,[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
def tiletex(fn,c,g,nx,ny,sz=1024,var=5,off=False,checker=None):
    im=Image.new('RGB',(sz,sz),g);d=ImageDraw.Draw(im);w,h=sz/nx,sz/ny
    for j in range(ny):
        for i in range(-1,nx):
            b=c if not checker or (i+j)%2 else checker;q=R.randint(-var,var);x=i*w+(w/2 if off and j%2 else 0)
            d.rectangle((x+2,j*h+2,x+w-2,j*h+h-2),fill=tuple(int(k+q) for k in b))
    im.save(TX+fn)
def menu():
    im=Image.new('RGB',(1600,560),(38,36,34));d=ImageDraw.Draw(im);W_=(232,222,200)
    d.text((60,36),"TONY'S PIZZA",font=font(84),fill=W_);d.line((60,146,1540,146),fill=W_,width=4)
    for i,(a,b) in enumerate([("PEPPERONI","14"),("LARGE PEPPERONI","18"),("CHEESE","12"),("MUSHROOM","13"),("SLICE","3"),("NO SUBSTITUTIONS","")]):
        x=60+(i%2)*790;y=182+(i//2)*116;d.text((x,y),a,font=font(52),fill=W_);d.text((x+600,y),b,font=font(52),fill=(214,170,90))
    im.save(TX+'menu.png')
    im=Image.new('RGB',(1024,1024),(176,139,97));d=ImageDraw.Draw(im);n=np.random.default_rng(2)
    d.ellipse((190,190,834,834),outline=(128,42,32),width=26);d.text((512,470),"PIZZA",font=font(190),fill=(128,42,32),anchor='mm');d.text((512,610),"HOT & CORRECT",font=font(50),fill=(128,42,32),anchor='mm')
    a=np.asarray(im).astype(float)+n.normal(0,4,(1024,1024,1));Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(TX+'lid.png')
    im=Image.new('RGB',(512,170),(235,230,215));d=ImageDraw.Draw(im);d.text((256,85),"DEB",font=font(100),fill=(30,30,30),anchor='mm');im.save(TX+'tag.png')
def noise_mat(name,c1,c2,scale,rough,bump=.4,lo=.4,hi=.62,coat=0,sss=0):
    m=mat(name,color=c1,rough=rough,bump=bump,bumpscale=scale*1.6,coat=coat,sss=sss);nt=m.node_tree
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=lo;e[1].position=hi;e[0].color=(*c1,1);e[1].color=(*c2,1)
    nt.links.new(n.outputs['Fac'],r.inputs[0]);nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);return m
class Pizza:
    """eight separate slices; .slices[i] are objects parented to .root"""
    mats=None
    def __init__(s,top='pepperoni',r=.21):
        if not Pizza.mats:
            Pizza.mats=dict(crust=noise_mat('crust',(.52,.27,.10),(.30,.12,.035),30,.75,.6),cheese=noise_mat('cheese',(.80,.46,.12),(.62,.20,.05),26,.32,.5,coat=.25,lo=.45,hi=.72),
              pepperoni=noise_mat('pep',(.36,.045,.025),(.22,.02,.012),90,.3,.4,coat=.3),pineapple=noise_mat('pine',(.85,.60,.08),(.80,.48,.04),60,.35,.5,coat=.2))
        M=Pizza.mats;s.root=bpy.data.objects.new('pizza',None);sc().objects.link(s.root);s.slices=[];s.r=r
        rr=random.Random(3)
        for k in range(8):
            a0=k*math.pi/4+.012;a1=(k+1)*math.pi/4-.012;n=9;vs=[];fs=[];mi_=[]
            prof=[(0.002,.012),(.45*r,.013),(.80*r,.013),(.85*r,.024),(.93*r,.030),(1.0*r,.020),(1.0*r,.004),(.9*r,0),(0.002,0)]
            for i in range(n):
                a=a0+(a1-a0)*i/(n-1);w=1+.02*math.sin(a*5)+.012*math.sin(a*11)
                for q,z in prof:vs.append((q*w*math.cos(a),q*w*math.sin(a),z))
            L=len(prof)
            for i in range(n-1):
                for j in range(L):
                    a,b=i*L+j,i*L+(j+1)%L;fs.append((a,b,b+L,a+L));mi_.append(1 if j<2 else 0)
            fs+= [tuple(range(L))[::-1],tuple(range((n-1)*L,n*L))];mi_+=[1,1]
            # toppings
            mid=(a0+a1)/2
            for q,da in((.62,.17),(.60,-.19),(.32,0)):
                cx,cy=q*r*math.cos(mid+da),q*r*math.sin(mid+da);b=len(vs)
                if top=='pepperoni':
                    pr=.0235;m_=14
                    for rad,z in((pr,.013),(pr,.0165),(pr*.8,.0155)):
                        for i in range(m_):t=2*math.pi*i/m_;vs.append((cx+rad*math.cos(t),cy+rad*math.sin(t),z+.0012*math.sin(t*2+k)))
                    for y in range(2):
                        for i in range(m_):j=(i+1)%m_;fs.append((b+y*m_+i,b+y*m_+j,b+y*m_+m_+j,b+y*m_+m_+i));mi_.append(2)
                    fs.append(tuple(range(b+2*m_,b+3*m_)));mi_.append(2)
                else:
                    for dd in range(3):
                        b=len(vs);t=rr.random()*6.28;ox,oy=cx+rr.uniform(-.018,.018),cy+rr.uniform(-.018,.018);z0=.012+rr.random()*.006
                        for z in(0,.017):
                            for ex,ey in((-.006,-.013),(-.011,.013),(.011,.013),(.006,-.013)):vs.append((ox+ex*math.cos(t)-ey*math.sin(t),oy+ex*math.sin(t)+ey*math.cos(t),z0+z))
                        for f in((0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)):fs.append(tuple(b+i for i in f));mi_.append(2)
            o=new('slice',vs,fs,None,True)
            for q in(M['crust'],M['cheese'],M[top]):o.data.materials.append(q)
            o.data.polygons.foreach_set('material_index',mi_);o.data.set_sharp_from_angle(angle=.7);o.parent=s.root;s.slices.append(o)
class Box:
    def __init__(s,cb,lid):
        w=.23;h=.045;t=.004;s.root=bpy.data.objects.new('boxroot',None);sc().objects.link(s.root);s.parts=[]
        for a in((-w,w,-w,w,0,t),(-w,w,-w,-w+t,0,h),(-w,w,w-t,w,0,h),(-w,-w+t,-w,w,0,h),(w-t,w,-w,w,0,h)):o=box('cb',*a,cb);o.parent=s.root;s.parts.append(o)
        # lid hinged on the cashier's side (+y); its outside carries the print
        s.lid=bpy.data.objects.new('hinge',None);sc().objects.link(s.lid);s.lid.parent=s.root;s.lid.location=(0,w,h+.001)
        o=box('lid',-w-.003,w+.003,-2*w-.003,0,0,t,cb);o.parent=s.lid;s.parts.append(o)
        o=quad('print',[(-w,-2*w,t+.0006),(w,-2*w,t+.0006),(w,0,t+.0006),(-w,0,t+.0006)],lid);o.parent=s.lid;s.parts.append(o)
        o=box('flap',-w,w,-2*w-.003,-2*w,-h*.8,0,cb);o.parent=s.lid;s.parts.append(o)
    def set(s,x,y,z=1.052,lid=0,rot=0,show=True):
        s.root.location=(x,y,z);s.root.rotation_euler=(0,0,rot);s.lid.rotation_euler=(-math.radians(lid),0,0)
        for p in s.parts:p.hide_render=not show
def room():
    menu();tiletex('wall.png',(196,188,172),(150,144,132),8,16,off=True);tiletex('floor.png',(150,142,130),(96,90,82),8,8,checker=(92,84,76))
    def tm(n,t,sx,sy,rough,coat=0):
        m=mat(n,TX+t,rough=rough,coat=coat);nt=m.node_tree;ti=[x for x in nt.nodes if x.type=='TEX_IMAGE'][0]
        c=nt.nodes.new('ShaderNodeTexCoord');p=nt.nodes.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(sx,sy,1);nt.links.new(c.outputs['UV'],p.inputs[0]);nt.links.new(p.outputs[0],ti.inputs[0]);return m
    X0,X1,Y0,Y1,H=-4.5,4.5,-5,2.7,3.25
    plaster=mat('plaster',color=(.50,.45,.38),rough=.9,bump=.15,bumpscale=60);trim=mat('trim',color=(.20,.14,.09),rough=.5);steel=mat('steel',color=(.5,.5,.5),rough=.3,metal=1)
    wood=noise_mat('wood',(.22,.12,.06),(.13,.065,.03),5,.45,.1);top=mat('top',color=(.42,.38,.33),rough=.25,coat=.3);cb=mat('cb',color=(.42,.27,.14),rough=.85,bump=.1);lid=mat('lid',TX+'lid.png',rough=.8)
    quad('floor',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],tm('floor','floor.png',3,2.6,.35,.2))
    quad('ceil',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],plaster)
    quad('back',[(X0,Y1,0),(X1,Y1,0),(X1,Y1,2.1),(X0,Y1,2.1)],tm('sub','wall.png',6,1.4,.25,.3));quad('back2',[(X0,Y1,2.1),(X1,Y1,2.1),(X1,Y1,H),(X0,Y1,H)],plaster)
    quad('right',[(X1,Y1,0),(X1,Y0,0),(X1,Y0,H),(X1,Y1,H)],plaster);box('wains',X1-.03,X1,Y0,Y1,0,1.0,wood)
    # left wall with two windows, front wall with a window and the door
    def wall(axis,at,holes,a0,a1,th=.18):
        def b(u0,u1,z0,z1):
            if u1-u0<.01 or z1-z0<.01:return
            (box('w',at-th,at,u0,u1,z0,z1,plaster) if axis=='x' else box('w',u0,u1,at-th,at,z0,z1,plaster))
        u=a0
        for h0,h1,z0,z1 in holes:
            b(u,h0,0,H);b(h0,h1,0,z0);b(h0,h1,z1,H);u=h1
            fr=.05;q=[(h0,h0+fr,z0,z1),(h1-fr,h1,z0,z1),(h0,h1,z1-fr,z1)]+([(h0,h1,z0,z0+fr),((h0+h1)/2-.02,(h0+h1)/2+.02,z0,z1)] if z0>0 else[])
            for a in q:(box('f',at-.12,at-.05,*a,trim) if axis=='x' else box('f',a[0],a[1],at-.12,at-.05,a[2],a[3],trim))
        b(u,a1,0,H)
    wall('x',X0,[(-4.3,-2.5,.8,2.85),(-1.9,-.1,.8,2.85)],Y0-.18,Y1);wall('y',Y0,[(-3.6,.3,.8,2.6),(1.0,2.2,0,2.35)],X0-.18,X1)
    # counter
    box('ctr',-2.7,2.7,.02,.62,0,1.0,wood);box('ctop',-2.8,2.8,-.06,.70,1.0,1.05,top,.008)
    for i in range(-5,6):box('slat',i*.5-.012,i*.5+.012,.0,.03,.08,.94,trim)
    reg=mat('reg',color=(.05,.05,.055),rough=.4);box('reg',1.30,1.66,.12,.5,1.05,1.17,reg,.01);o=box('scr',-.16,.16,-.012,.012,0,.24,reg,.008);o.location=(1.48,.3,1.17);o.rotation_euler=(.35,0,0)
    # back line: oven, shelf, stacked boxes, menu
    box('oven',-1.95,-.25,2.0,2.68,.0,1.75,steel,.015)
    glow=mat('glow',color=(.02,.01,.005),rough=.3);glow.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.30,.06,1);glow.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6
    dark=mat('dark',color=(.03,.03,.03),rough=.4)
    for z in(.75,1.25):box('od',-1.8,-.4,1.985,2.0,z,z+.34,dark);box('og',-1.62,-.58,1.98,1.986,z+.09,z+.22,glow);box('oh',-1.6,-.6,1.93,1.95,z+.29,z+.31,steel,.005)
    box('bench',.2,3.2,2.1,2.68,0,.95,steel,.01)
    for k in range(9):box('st',.5+R.uniform(-.01,.01),.96,2.16,2.62,.95+k*.05,.995+k*.05,cb,.003)
    for k in range(6):box('st',1.15+R.uniform(-.01,.01),1.61,2.16,2.62,.95+k*.05,.995+k*.05,cb,.003)
    can=mat('can',color=(.33,.07,.05),rough=.35)
    box('shelf',.3,3.1,2.45,2.69,1.62,1.65,wood)
    for k in range(9):
        bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.075,depth=.2,location=(.5+k*.29,2.58,1.75));bpy.context.object.data.materials.append(can if k%3 else steel);bpy.ops.object.shade_smooth_by_angle(angle=.6)
    mm=mat('menu',TX+'menu.png',rough=.6);nt=mm.node_tree;t=[x for x in nt.nodes if x.type=='TEX_IMAGE'][0];nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']);nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.5
    box('mb',-1.53,1.53,2.62,2.69,2.17,3.17,trim);quad('mq',[(-1.45,2.615,2.21),(1.45,2.615,2.21),(1.45,2.615,3.13),(-1.45,2.615,3.13)],mm)
    # tables, stools
    for x,y in((-3.3,-2.0),(3.3,-2.2),(-3.2,-4.0)):
        for a in((x-.4,x+.4,y-.4,y+.4,.72,.75),):box('tb',*a,wood,.006)
        box('tl',x-.035,x+.035,y-.035,y+.035,0,.72,dark);box('tf',x-.25,x+.25,y-.25,y+.25,0,.02,dark)
        for sx in(-.62,.62):box('st',x+sx-.17,x+sx+.17,y-.17,y+.17,.42,.46,wood,.01);box('sl',x+sx-.02,x+sx+.02,y-.02,y+.02,0,.42,dark);box('sf',x+sx-.14,x+sx+.14,y-.14,y+.14,0,.015,dark)
    # pendant lamps
    shade=mat('shade',color=(.10,.09,.08),rough=.4,metal=.4);bulb=mat('bulb',color=(1,1,1));e=bulb.node_tree.nodes['Principled BSDF'];e.inputs['Emission Color'].default_value=(1,.75,.45,1);e.inputs['Emission Strength'].default_value=5
    for x in(-1.6,0.0,1.6):
        x+=.8*(x==0)*0
        bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=.17,radius2=.04,depth=.15,location=(x,.75,2.62),end_fill_type='NOTHING');o=bpy.context.object;o.data.materials.append(shade);bpy.ops.object.shade_smooth();
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.045,location=(x,.75,2.57));bpy.context.object.data.materials.append(bulb);bpy.context.object.visible_diffuse=False;box('cord',x-.004,x+.004,.746,.754,2.69,3.25,dark)
    # street outside
    road=mat('road',color=(.16,.155,.15),rough=.9);quad('road',[(-40,-40,-.02),(40,-40,-.02),(40,20,-.02),(-40,20,-.02)],road)
    for i,(x,w,h,c) in enumerate([(-14,6,7,(.30,.22,.17)),(-7.5,6,9,(.36,.32,.27)),(-1,6,6.5,(.28,.19,.15)),(5.5,6,8,(.34,.30,.26)),(12,6,7,(.25,.20,.17))]):
        box('bld',x-3,x+3,-22,-16,0,h,bm:=mat('b%d'%i,color=c,rough=.9));e=bm.node_tree.nodes['Principled BSDF'];e.inputs['Emission Color'].default_value=(c[0]*1.25,c[1],c[2]*.75,1);e.inputs['Emission Strength'].default_value=.42
        for a in range(4):
            for z in range(1,int(h//2)):box('bw',x-2.5+a*1.35,x-1.7+a*1.35,-15.99,-15.97,z*2+.6,z*2+1.9,dark)
    return dict(cb=cb,lid=lid,steel=steel,wood=wood)
def lights():
    s=bpy.context.scene;d=bpy.utils.system_resource('DATAFILES')+'/studiolights/world/sunset.exr'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(d);nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.0
    def L(n,t,loc,rot,en,col,**k):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=loc;l.rotation_euler=rot;l.data.energy=en;l.data.color=col
        for a,b in k.items():setattr(l.data,a,b)
        sc().objects.link(l);l.visible_camera=False;return l
    sun=L('sun','SUN',(0,0,5),(0,0,0),5.5,(1,.70,.42),angle=.03);sun.rotation_euler=Vector((1,.25,-.18)).to_track_quat('-Z','Y').to_euler()
    L('win1','AREA',(-4.45,-1.0,1.7),(0,math.radians(-90),0),70,(1,.86,.70),shape='RECTANGLE',size=1.8,size_y=1.8)
    L('win2','AREA',(-1.6,-4.95,1.7),(math.radians(90),0,0),55,(.85,.9,1),shape='RECTANGLE',size=3.8,size_y=1.8)
    L('ceil','AREA',(0,-1.4,3.2),(0,0,0),55,(1,.92,.82),shape='RECTANGLE',size=6,size_y=4)
    L('back','AREA',(0,1.5,3.2),(0,0,0),45,(1,.88,.74),shape='RECTANGLE',size=5,size_y=1.4)
def cashier():
    def apron(h):
        inf=J('items/toigo_basic_tucked_t-shirt.json');b=Bin('items/toigo_basic_tucked_t-shirt.bin',inf['layout']);r=b['refs'].reshape(-1,3).astype(int);w=b['weights'].reshape(-1,3);sc_=[abs(h.P[inf['scale'][a][0],k]-h.P[inf['scale'][a][1],k])/inf['scale'][a][2] for k,a in enumerate('xyz')]
        o=b['offsets'].reshape(-1,3)*sc_;p=(h.P[r]*w[...,None]).sum(1)+o;t=b['indices'].reshape(-1,3).astype(int);f=b['source'].astype(int)[t]
        n=np.zeros_like(p);fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        for k in range(3):np.add.at(n,f[:,k],fn)
        n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
        c=cv(p)[f].mean(1);nz=cv(n)[f].mean(1);nk=h.head['neck_01'].z;k=(nz[:,1]<-.2)&(c[:,2]<nk-.11)&(abs(c[:,0])<.115+np.clip((nk-.2-c[:,2])*.5,0,.06))
        return('apron',r,w,o+n*.05,f[k],None,mat('apron',color=(.10,.085,.075),rough=.85,bump=.2,bumpscale=200))
    h=Human('deb',dict(gender=.08,age=.46,muscle=.45,weight=.5,race=dict(caucasian=.35,african=.25,asian=.4)),face=dict(eyeSize=-.2,lips=.2),
      items={'toigo_basic_tucked_t-shirt':dict(tint=(.62,.56,.47),gain=1.1,rough=.85),'ponytail01':dict(tint=(.35,.25,.2),rough=.4),'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'eyebrow006':{},'teeth_front':{},'tongue01':{},'toigo_wool_pants':{}},
      skin='skin_young_asian_female.jpg',skintint=(.88,.74,.64),eyes='brown')
    h.tag=quad('tag',[(-.033,0,-.011),(.033,0,-.011),(.033,0,.011),(-.033,0,.011)],mat('tag',TX+'tag.png',rough=.4))
    v=h.V[np.unique(B['source'])];z=h.head['neck_01'].z-.135;y=v[(abs(v[:,0]-.085)<.02)&(abs(v[:,2]-z)<.02)][:,1].min();h.tag_rest=Matrix.Translation((.085,y-.022,z))@Matrix.Rotation(-.15,4,'X')
    return h
GT=[((.55,.30,.10),(.40,.045,.03)),((.25,.32,.14),(.42,.16,.04)),((.45,.16,.12),(.13,.20,.08)),((.30,.27,.38),(.38,.05,.04)),((.50,.42,.25),(.30,.10,.05)),((.22,.28,.30),(.45,.20,.05)),((.45,.22,.10),(.36,.045,.035))]
_b=[]
def BELT():
    if not _b:_b.append(mat('belt',color=(.035,.02,.012),rough=.45))
    return _b[0]
class Gnome(Human):
    def __init__(s,i):
        r=random.Random(i*7+2);a,b=GT[i%len(GT)];s.k=r.uniform(.33,.39);s.hs=1.55;s.ph=r.random()
        g=lambda c:tuple(x*2.6 for x in c)
        bt=[(1,1,1),(.8,.62,.45),(1,.95,.88),(.55,.5,.48)][i%4]
        super().__init__(f'gn{i}',dict(gender=1,age=r.uniform(.78,.95),muscle=.6,weight=r.uniform(.75,1),race=dict(caucasian=1,african=0,asian=0)),
          face=dict(noseSize=1,noseWidth=.9,earSize=.8,cheekbones=.6),
          items={'elvs_crude_t-shirt_male':dict(tint=a,rough=.9),'rehmanpolanski_viking_pants':dict(tint=(.7,.6,.5),rough=.9),'rehmanpolanski_viking_boots':dict(rough=.7),'low-poly':dict(rough=.1),'eyebrow001':dict(tint=(2.5,2.4,2.2)),
           'rehmanpolanski_beard_viking':dict(tint=tuple(5.0*x for x in bt)),'rehmanpolanski_moustache_viking':dict(tint=tuple(5.0*x for x in bt)),'teeth_front':{}},
          skin='skin_old_caucasian_male.jpg',eyes='blue')
        # tall felt hat, slightly bent
        z0=s.head['head'].z;v=s.V[np.unique(B['source'])];top=v[(abs(v[:,0])<.04)&(v[:,2]>z0)][:,2].max();n=28;m_=12;vs=[];fs=[]
        hw=v[(v[:,2]>top-.10)&(v[:,2]<top-.05)];rx=(hw[:,0].max()-hw[:,0].min())/2+.008;ry=(hw[:,1].max()-hw[:,1].min())/2+.008;cy=(hw[:,1].max()+hw[:,1].min())/2;bend=r.uniform(-.09,.09)
        for j in range(m_+1):
            t=j/m_;q=(1-t)**.85*(1.05 if j else 1.16)+.03;z=top-.085+t*.40
            for c in range(n):an=2*math.pi*c/n;vs.append((rx*q*math.cos(an)*(1+.02*math.sin(5*an+j))+bend*t*t,cy+ry*q*math.sin(an)+.10*t*t,z))
        for j in range(m_):
            for c in range(n):d=(c+1)%n;fs.append((j*n+c,j*n+d,(j+1)*n+d,(j+1)*n+c))
        fs.append(tuple(range(m_*n,m_*n+n)));s.hat=new('hat',vs,fs,mat(f'felt{i}',color=b,rough=.95,sheen=.4,bump=.5,bumpscale=70),True)
        sk=v[(abs(v[:,2]-.12)<.03)&(abs(v[:,0])<.3)];ax=sk[:,0].max()+.02;y0,y1=sk[:,1].min()-.02,sk[:,1].max()+.02;vs=[];fs=[]
        prof=[(.27,.93),(.20,1.0),(.10,1.06),(0,1.14),(-.12,1.27),(-.12,1.23)]
        def ringmesh(prof,f=0):
            vs=[];fs=[]
            for z,q in prof:
                for c in range(n):an=2*math.pi*c/n;w=1+f*math.sin(an*7)*max(0,(.1-z)*4);vs.append((ax*q*w*math.cos(an),(y0+y1)/2+(y1-y0)/2*q*w*math.sin(an),z))
            for j in range(len(prof)-1):
                for c in range(n):d=(c+1)%n;fs.append((j*n+c,(j+1)*n+c,(j+1)*n+d,j*n+d))
            return vs,fs
        s.skirt=new('skirt',*ringmesh(prof,.05),s.objs['elvs_crude_t-shirt_male'].data.materials[0],True);s.belt=new('belt',*ringmesh([(.20,1.0),(.20,1.05),(.12,1.09),(.12,1.0)]),BELT(),True)
        s.all=[s.skirt,s.belt]+list(s.objs.values())+[s.hat]
    def put(s,x,y,z,yaw,show=True,jaw=0):
        """feet at x,y,z; yaw 0 faces -Y"""
        s.apply(dict(jawOpen=jaw,cheekSquintLeft=.4,cheekSquintRight=.4,browInnerUp=.3),{'head':s.hs})
        s.arm.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(s.k,4)@Matrix.Translation((0,0,.835))
        m=Matrix.Translation(s.pos('head'))@s.glob('head').to_4x4()@Matrix.Scale(s.hs,4)@Matrix.Translation(-s.head['head']);s.hat.matrix_world=s.arm.matrix_world@m
        for o in(s.skirt,s.belt):s.rigid_(o)
        for o in s.all:o.hide_render=not show
    def rigid_(s,o):
        o.matrix_world=s.arm.matrix_world@Matrix.Translation(s.pos('spine_01'))@s.glob('spine_01').to_4x4()@Matrix.Translation(-s.head['spine_01'])
    def run(s,ph):
        s.reset();a=math.sin(ph);b=math.cos(ph)
        for sd,q in(('l',1),('r',-1)):
            s.rot('thigh_'+sd,x=-12-42*a*q);s.rot('calf_'+sd,x=22+38*max(0,b*q)*1.4)
            u=-(35*a*q);s.aim('upperarm_'+sd,(.35*q,math.sin(math.radians(u))*-1,-.8));s.aim('lowerarm_'+sd,(.05*q,-.9,-.05+.4*math.sin(math.radians(-u))))
            s.curl(sd,45)
        s.rot('spine_01',x=14,z=6*a);s.rot('head',x=-8)
        return abs(b)*.035
    def eat(s,t,seed=0):
        s.reset();a=.5+.5*math.sin(t*9+seed);h=s.pos('head')
        s.rot('spine_02',x=6+5*a);s.rot('neck_01',x=8*a);h=s.pos('head')+s.glob('head')@Vector((0,-.21,.055*s.hs))
        for sd,q in(('l',1),('r',-1)):s.reach(sd,h+Vector((.07*q,-.06-.05*(1-a),-.05-.05*(1-a))),pole=(q,.3,-.8),hand=(-.6*q,-.3,.6));s.curl(sd,35)
        return h,a
