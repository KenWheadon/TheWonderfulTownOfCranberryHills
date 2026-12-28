# Final Form, ad break 1: Burger Crash. The empty dining room, a burger on a turntable, fries. Rendered as plates; adcut.py makes the 25 seconds.
exec(open('~/w/s2/kitch.py').read())
vis(KITO,False);BUR=burger_mesh();FRY=fry_meshes(6)
def tx(name,w,h,bg,fn):im=Image.new('RGB',(w,h),bg);fn(ImageDraw.Draw(im));im.save(TX+name+'.png');return TX+name+'.png'
def chk(d):
    for i in range(4):
        for j in range(4):d.rectangle((i*128+2,j*128+2,i*128+126,j*128+126),fill=(196,188,170) if (i+j)%2 else (128,34,26))
def brd(d):
    d.text((800,95),'BURGER CRASH',font=font(120),fill=(250,214,120),anchor='mm')
    for i,(a,b) in enumerate((('BURGER','$4.99'),('FRIES','$2.99'),('SALT','$0.49'))):
        y=230+i*105;d.text((180,y),a,font=font(70),fill=(240,232,214),anchor='lm');d.text((1090,y),b,font=font(66),fill=(170,160,150),anchor='rm');d.line((880,y+4,1105,y-6),fill=(220,50,30),width=10);d.text((1440,y),'FREE',font=font(76),fill=(236,70,40),anchor='rm')
n0=set(bpy.context.scene.objects)
W,Y0_,Y1_,H_=4.2,-4.4,3.4,2.9
cream=mat('dcream',color=(.60,.52,.38),rough=.85);red=mat('dvinyl',color=(.40,.020,.014),rough=.32,coat=.35);wood=noise_mat('dwood',(.30,.17,.08),(.20,.11,.05),5,.4,.05,coat=.3);cer=mat('dceil',color=(.62,.60,.55),rough=.95);chrome=steel_('dchr',(.62,.62,.62),.18,8);wh=mat('dwht',color=(.72,.70,.66),rough=.35,coat=.4)
q=lambda nm,p,m,u,v:new(nm,p,[(0,1,2,3)],m,uv=[(0,0),(u,0),(u,v),(0,v)])
q('df',[(-W,Y0_,0),(W,Y0_,0),(W,Y1_,0),(-W,Y1_,0)],mat('dfl',tx('dchk',512,512,(90,84,76),chk),rough=.22,coat=.4),5.25,4.9)
quad('dback',[(-W,Y1_,0),(W,Y1_,0),(W,Y1_,H_),(-W,Y1_,H_)],cream);quad('dl',[(-W,Y0_,0),(-W,Y1_,0),(-W,Y1_,H_),(-W,Y0_,H_)],cream);quad('dc',[(-W,Y0_,H_),(-W,Y1_,H_),(W,Y1_,H_),(W,Y0_,H_)],cer)
# window wall on the right, sun comes through it
for a,b,c,d in((Y0_,Y1_,0,.85),(Y0_,Y1_,2.35,H_))+tuple((y,y+.22,.85,2.35) for y in(-4.4,-2.55,-.7,1.15,3.18)):box('dw',W,W+.18,a,b,c,d,cream)
for y in(-4.4,-2.55,-.7,1.15):box('dmul',W+.05,W+.10,y+1.0,y+1.05,.85,2.35,chrome)
quad('out',[(W+6,-9,-1),(W+6,9,-1),(W+6,9,6),(W+6,-9,6)],emis(mat('dout',color=(.1,.1,.1)),(1,.62,.34),1.1)).visible_shadow=False
box('dwain',-W,W,Y1_-.03,Y1_,0,.95,red,.01);box('dwl',-W,-W+.03,Y0_,Y1_,0,.95,red,.01);box('drail',-W,W,Y1_-.05,Y1_,.95,1.0,chrome);box('drl',-W,-W+.05,Y0_,Y1_,.95,1.0,chrome)
# counter, menu, till, bell
box('dcnt',-1.9,1.9,2.05,2.60,0,1.02,red,.02);box('dct',-1.98,1.98,1.98,2.66,1.02,1.07,wh,.01)
for z in(.25,.5,.75):box('dcs',-1.91,1.91,2.03,2.05,z,z+.02,chrome)
mb=emis(mat('dmenu',tx('dboard',1600,520,(34,22,18),brd),rough=.4),(1,1,1),0);nt=mb.node_tree;b_=nt.nodes['Principled BSDF'];nt.links.new(b_.inputs['Base Color'].links[0].from_socket,b_.inputs['Emission Color']);b_.inputs['Emission Strength'].default_value=.9
quad('dmb',[(-1.75,3.36,1.72),(1.75,3.36,1.72),(1.75,3.36,2.78),(-1.75,3.36,2.78)],mb);box('dmf',-1.8,1.8,3.362,3.39,1.67,2.83,G.dark,.01)
box('till',.75,1.15,2.15,2.50,1.07,1.34,G.dark,.02);BL_=lathe_=None
o=cyl('bell0',.045,1.07,1.08,-.35,2.12,G.dark,28);bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.040);bl=bpy.context.object;bl.location=(-.35,2.12,1.085);bl.scale=(1,1,.75);bl.data.materials.append(chrome);bpy.ops.object.shade_smooth();cyl('bell1',.005,1.112,1.125,-.35,2.12,chrome,12)
# booths down the left wall, tables with chairs on the right
def table(x,y,w=.62,d=.42):box('tbt',x-w,x+w,y-d,y+d,.72,.76,wood,.012);box('tbe',x-w-.004,x+w+.004,y-d-.004,y+d+.004,.725,.752,chrome,.004);cyl('tbp',.035,.03,.72,x,y,chrome,20);cyl('tbb',.24,0,.03,x,y,chrome,30,.20)
def bench(x,y,s):
    box('bs',x-.62,x+.62,y-.24,y+.24,.12,.46,red,.05).modifiers['b'].segments=4;o=box('bb',x-.62,x+.62,y+s*.18,y+s*.32,.12,1.12,red,.05);o.modifiers['b'].segments=4
def dish(x,y):
    cyl('shk',.018,.76,.83,x,y,wh,16);cyl('shk2',.018,.76,.82,x+.05,y+.01,G.dark,16);box('nap',x-.12,x-.05,y-.03,y+.03,.76,.86,chrome,.004)
for y in(-2.7,-.65,1.4):
    table(-3.45,y);bench(-3.45,y+.78,1) if y<1.4 else None;bench(-3.45,y-.78,-1);dish(-3.95,y)
def chair(x,y,a):
    e=bpy.data.objects.new('ch',None);sc().objects.link(e);L=[box('cs',-.2,.2,-.2,.2,.43,.48,red,.02),box('cb',-.19,.19,.18,.22,.60,.92,red,.02)]+[cyl('cl',.011,0,.45,sx*.17,sy*.17,chrome,10) for sx in(-1,1) for sy in(-1,1)]+[cyl('cu',.011,.45,.75,sx*.17,.20,chrome,10) for sx in(-1,1)]
    for o in L:o.parent=e
    e.location=(x,y,0);e.rotation_euler=(0,0,a)
for x,y in((2.75,-2.3),(2.75,.1),(.55,-.7)):table(x,y,.42,.42);dish(x+.2,y+.2);chair(x,y+.62,.08);chair(x,y-.62,3.2)
for x,y in((-1.6,-1.7),(.6,-1.7),(-2.5,.8),(2.5,.8)):cyl('lc',.006,2.25,H_,x,y,G.dark,8);cyl('ls',.19,2.05,2.25,x,y,red,32,.05);l=bpy.data.objects.new('pend',bpy.data.lights.new('pend','POINT'));sc().objects.link(l);l.location=(x,y,2.02);l.data.energy=16;l.data.shadow_soft_size=.06;l.data.color=(1,.80,.55)
# wet floor sign nobody needs, and one tired balloon
ys=mat('wet',color=(.80,.50,.02),rough=.45);new('wfs',[(1.45,-1.75,0),(1.75,-1.70,0),(1.68,-1.60,.62),(1.52,-1.63,.62),(1.45,-1.42,0),(1.75,-1.37,0)],[(0,1,2,3),(5,4,3,2)],ys)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=.13);bal=bpy.context.object;bal.scale=(1,1,1.18);bal.location=(.86,-.98,.50);bal.data.materials.append(mat('ball',color=(.75,.40,.03),rough=.2,coat=.6));bpy.ops.object.shade_smooth();_tubeob('bstr',[(.86,-.98,.36),(.83,-.96,.2),(.75,-.88,.10),(.62,-.80,.05)],.0025,wh,6)
light('dsun','SUN',(0,0,5),(-1,.42,-.44),7.5,(1,.66,.38),angle=.015);light('dfill','AREA',(0,-4.2,2.2),(0,1,-.2),60,(1,.93,.85),shape='RECTANGLE',size=6,size_y=1.6);DW=light('dtop','AREA',(0,-.5,2.88),(0,0,-1),70,(1,.92,.80),shape='RECTANGLE',size=6,size_y=6)
TUB=box('tube',-.6,.6,.95,1.05,2.80,2.85,emis(mat('tubm',color=(.8,.8,.8)),(.85,1,.95),0),.01);TBL=light('tubl','AREA',(0,1,2.78),(0,0,-1),0,(.80,1,.92),shape='RECTANGLE',size=1.2,size_y=.12)
DIN=[o for o in bpy.context.scene.objects if o not in n0]
# product stage
n0=set(bpy.context.scene.objects);P0=Vector((0,-40,0));pc=new('cyc',[(x,-40+y,z) for y,z in((-2,0),(.7,0),(1.1,.10),(1.35,.4),(1.45,.9),(1.5,3)) for x in(-3,3)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)],mat('cycm',color=(.62,.10,.03),rough=.6),True)
cyl('ttb',.115,0,.022,0,-40,wh,72);HERO=inst(BUR,'hero');HERO.location=P0+Vector((0,0,.022));FR=[]
for i in range(240):
    o=inst(rr.choice(FRY),'fr');a=rr.uniform(0,6.28);r_=abs(rr.gauss(0,.10));o.location=P0+Vector((r_*math.cos(a),.02+r_*math.sin(a)*.7,.008+max(0,.085-r_*.75)*rr.random()));o.rotation_euler=(rr.uniform(-.5,.5),rr.uniform(-.5,.5),rr.uniform(0,6.28));FR.append(o)
for loc,dr,e,c,sz in(((-.9,-40.9,1.1),(.75,.75,-.85),16,(1,.90,.74),.5),((.9,-40.3,.9),(-1,.25,-.8),8,(1,.62,.35),.4),((0,-39.2,1.3),(0,-.6,-1),9,(1,.95,.9),.5)):light('hl','AREA',loc,dr,e,c,size=sz)
STG=[o for o in bpy.context.scene.objects if o not in n0]
def pick(st):FXL.clear();vis(DIN,not st);vis(STG,st)
def s_din(t):pick(0);TBL.hide_render=True;cam((1.30,-4.25,1.50),(-.35,1.2,1.02),24,focus=(0,1.5,1),fs=9)
def dim(on):DW.data.energy=9;bpy.data.objects['dfill'].data.energy=17;[setattr(o.data,'energy',3) for o in DIN if o.name.startswith('pend')];TBL.data.energy=17*on;bpy.data.materials['tubm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5*on;b_.inputs['Emission Strength'].default_value=.35
def s_end(t):pick(0);dim(1);cam((.02,-4.3,1.38),(0,1.2,1.24),25,focus=(0,1.5,1),fs=9)
def s_endoff(t):s_end(t);dim(0)
def s_cnt(t):pick(0);TBL.hide_render=True;cam((-1.05,.75,1.42),(-.12,2.35,1.33),31,focus=(-.35,2.12,1.1),fs=3)
def s_tbl(t):pick(0);TBL.hide_render=True;cam((-1.75,-2.15,1.32),(-3.7,-.55,.82),30,focus=(-3.45,-.65,.8),fs=5)
def s_fries(t):pick(1);HERO.hide_render=True;bpy.data.objects['ttb'].hide_render=True;cam((.10,-40.56,.27),(.0,-40,.045),46,focus=(.0,-40.08,.06),fs=5)
def s_hero(t):
    pick(1);vis(FR,False);HERO.rotation_euler=(0,0,.4+t*.85);cam((0,-40.60,.165),(0,-40,.070),46,focus=(0,-40.05,.07),fs=5)
SHOTS=[(n,.1,f) for n,f in(('din',s_din),('end',s_end),('endoff',s_endoff),('cnt',s_cnt),('tbl',s_tbl),('fries',s_fries))]+[('hero',3.4,s_hero)];AT_={}
exec(open('~/w/gfilm.py').read())
if 'plate' in sys.argv:
    setup(1600,900,28,1);bpy.context.scene.cycles.diffuse_bounces=2;bpy.context.scene.cycles.max_bounces=4
    for n in sys.argv[2].split(','):draw([a for m,a,_,_ in ED if m==n][0],W_+f't/P{n}.exr')
