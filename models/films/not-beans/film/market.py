"""market.py : inside Mane Street Market, for Not Beans. The checkout (front) and the bean aisle (aisle). Metres.
The counter runs along X. The cashier stands at y=+1.3 and faces -Y, customers stand at y=-.55, the street doors are at y=YD.
Every can of beans has black and white stripes, like somebody we know."""
import bpy, math, os, random, numpy as np
from mathutils import Vector as V, Matrix
from PIL import Image, ImageDraw, ImageFont
import base
from base import box, boxes, lathe, link, mat, empty, mesh
from setpieces import text
HERE=os.path.dirname(os.path.abspath(__file__)); GEN=HERE+'/gen/'; os.makedirs(GEN,exist_ok=True); pi=math.pi
F=lambda n,w='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',n)
CT=.90; YD=-5.6; H=4.1; SCAN=V((.35,.32,CT))
# ---------------------------------------------------------------- pictures
def picture(name,w,h,draw):
    p=GEN+name+'.png'
    if not os.path.exists(p):
        im=Image.new('RGB',(w,h)); draw(im,ImageDraw.Draw(im)); im.save(p+f'.{os.getpid()}.png'); os.replace(p+f'.{os.getpid()}.png',p)
    return p
def imat(name,png,rough=.45,emit=0.,coat=0.):
    m=mat(name,(1,1,1),rough,0.,Coat_Weight=coat); t=m.node_tree; p=t.nodes['Principled BSDF']; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(png,check_existing=True); n.extension='EXTEND'; t.links.new(n.outputs[0],p.inputs['Base Color'])
    if emit: t.links.new(n.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit; m.cycles.emission_sampling='NONE'
    return m
def board(name,w,h,m,parent=None,two=False):
    """flat picture that faces -Y, its middle at the origin"""
    o=mesh(name,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,False,parent); uv=o.data.uv_layers.new()
    for l,q in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    return o
def mid(d,xy,s,f,fill): b=d.textbbox((0,0),s,font=f); d.text((xy[0]-(b[0]+b[2])/2,xy[1]-(b[1]+b[3])/2),s,font=f,fill=fill)
def _label(im,d):
    W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(240,238,230)); r=random.Random(4); n=22
    for i in range(n):          # wavy upright stripes that fork, as on a zebra
        x0=(i+.5)*W/n; w=W/n*.27; ph=r.uniform(0,6); L=[];Rr=[]
        for y in range(-10,Hh+11,10): q=x0+7*math.sin(y/70+ph)+4*math.sin(y/31+i); k=w*(1+.28*math.sin(y/55+ph*2)); L.append((q-k,y)); Rr.append((q+k,y))
        d.polygon(L+Rr[::-1],fill=(16,15,16))
    for c in(W*.25,W*.75):
        d.rounded_rectangle((c-215,Hh/2-108,c+215,Hh/2+108),40,fill=(200,24,28),outline=(250,248,240),width=12); mid(d,(c,Hh/2-4),'BEANS',F(118),(255,250,240))
def _screen(L,tot,flash=None):
    def go(im,d):
        W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(6,26,34)); d.rectangle((0,0,W,92),fill=(12,92,70)); mid(d,(W/2,46),'MANE STREET MARKET',F(46),(235,255,245)); y=126
        for i,(a,b) in enumerate(L):
            on=i==len(L)-1
            if on: d.rounded_rectangle((26,y-8,W-26,y+100),18,fill=(255,214,40))
            c=(10,20,24) if on else (190,220,220); d.text((52,y+2),a,font=F(74),fill=c); w=d.textlength(b,font=F(74)); d.text((W-52-w,y+2),b,font=F(74),fill=c); y+=116
        if tot: d.line((40,Hh-126,W-40,Hh-126),fill=(90,150,150),width=5); d.text((52,Hh-108),'TOTAL',font=F(70),fill=(255,255,255)); w=d.textlength(tot,font=F(70)); d.text((W-52-w,Hh-108),tot,font=F(70),fill=(255,255,255))
    return go
SCREENS=dict(mine=([('BEANS','.49')],'.49'),idle=([],''),lock=([('PADLOCK','6.50')],'6.50'),beans=([('PADLOCK','6.50'),('BEANS','1.99')],'8.49'),paper=([('PADLOCK','6.50'),('BEANS','1.99'),('TOILET PAPER','8.99')],'17.48'),cheap=([('CAN OPENER','4.00'),('BEANS','.49')],'4.49'))
def screen(k): return picture('scr_'+k,1100,620,_screen(*SCREENS[k]))
def tagpic(k):
    def go(im,d):
        W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(255,214,40)); d.rectangle((10,10,W-10,Hh-10),outline=(20,16,10),width=8); mid(d,(W*.27,Hh*.5),'BEANS',F(98),(20,16,10)); mid(d,(W*.745,Hh*.5),'1.99',F(176),(200,16,20))
    def cut(im,d):
        W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(214,20,28)); d.rectangle((14,14,W-14,Hh-14),outline=(255,255,255),width=9); mid(d,(W*.5,Hh*.27),'REDUCED',F(84),(255,255,255)); mid(d,(W*.5,Hh*.66),'.49',F(200),(255,232,60))
    def tit(im,d):
        W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(255,214,40)); d.rectangle((10,10,W-10,Hh-10),outline=(20,16,10),width=8); mid(d,(W*.5,Hh*.5),'NOT BEANS',F(142),(20,16,10))
    return picture('tag199',900,330,go) if k=='full' else picture('tagtitle',900,330,tit) if k=='title' else picture('tag49',520,360,cut)
def _always(im,d):
    """the sign behind checkout 1, with a scanner that is very sure of itself"""
    W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(255,214,40)); d.rectangle((14,14,W-14,Hh-14),outline=(20,16,10),width=12); K_=(20,16,10); mid(d,(W*.625,Hh*.21),'THE SCANNER',F(118),K_); mid(d,(W*.625,Hh*.47),'IS ALWAYS',F(118),K_); mid(d,(W*.625,Hh*.77),'RIGHT',F(196),(200,16,20))
    x,y=W*.145,Hh*.36; d.polygon([(x-20,y+60),(x+62,y+60),(x+40,y+270),(x-52,y+270)],fill=(12,92,70)); d.rounded_rectangle((x-120,y-105,x+120,y+95),44,fill=(12,92,70),outline=K_,width=9); d.rectangle((x-90,y-128,x+90,y-98),fill=(230,20,20),outline=K_,width=7)
    for s in(-1,1): d.ellipse((x+s*48-30,y-60,x+s*48+30,y),fill=(255,255,255)); d.ellipse((x+s*48-12,y-46,x+s*48+12,y-18),fill=K_)
    d.arc((x-66,y-30,x+66,y+66),20,160,fill=(255,255,255),width=13)
def always(at=(.62,2.05,2.50),w=1.75):
    h=w*.46; k=mat('AlwK',(.03,.03,.03),.5); box((at[0]-w/2-.02,at[1],at[2]-h/2-.02),(at[0]+w/2+.02,at[1]+.03,at[2]+h/2+.02),k,'always',.01); o=board('alwaysp',w,h,imat('Always',picture('always',1500,690,_always),.5,emit=.35)); o.location=(at[0],at[1]-.004,at[2])
    for sx in(-1,1): base.tube([(at[0]+sx*w*.42,at[1]+.015,at[2]+h/2),(at[0]+sx*w*.42,at[1]+.015,H)],[.007,.007],mat('Wire',(.2,.2,.2),.5),6)
# ---------------------------------------------------------------- goods
_can={}
def can(at,turn=0,k=1.,parent=None):
    """one can of beans. All cans share their meshes"""
    if 'lab' not in _can or _can['lab'].name not in bpy.data.objects:
        tin=mat('Tin',(.72,.72,.74),.22,1.); r=.105; h=.265
        a=lathe([(0,.004),(r-.008,.004),(r+.002,0),(r+.003,.012),(r-.002,.018),(r-.002,h-.018),(r+.003,h-.012),(r+.002,h),(r-.008,h-.006),(0,h-.007)],tin,40,'tin'); me=bpy.data.meshes.new('lab'); n=48; vs=[];fs=[]
        for i in range(n+1): q=2*pi*i/n; vs+=[(-r*math.sin(q)*1.004,r*math.cos(q)*1.004,.024),(-r*math.sin(q)*1.004,r*math.cos(q)*1.004,h-.024)]
        for i in range(n): fs.append((2*i+2,2*i,2*i+1,2*i+3))
        me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
        for l in me.loops: i,j=divmod(l.vertex_index,2); uv.data[l.index].uv=((1-i/n+.25+.0)%1.0001 if False else i/n*1.0,j)
        me.shade_smooth(); me.materials.append(imat('CanLab',picture('beans_label',1500,480,_label),.38,coat=.2)); b=link(bpy.data.objects.new('lab',me)); a.location=b.location=(0,0,-50); _can.update(tin=a,lab=b)
    e=empty('can',at,turn+90); e.scale=(k,)*3; e.parent=parent
    for q in('tin','lab'): o=link(bpy.data.objects.new('can_'+q,_can[q].data)); o.parent=e
    return e
def cans(P,k=1.):
    """many at once: P = (x,y,z,turn)"""
    return [can(p[:3],p[3],k) for p in P]
GOODS=[(.70,.07,.05),(.85,.47,.05),(.10,.36,.14),(.06,.17,.48),(.86,.80,.62),(.58,.10,.32),(.92,.78,.12),(.18,.48,.55),(.93,.92,.88)]
def gondola(x0,x1,y,face,seed,z0=.16,top=2.3,gap=()):
    """shelves of goods along X; face -1 looks at -Y"""
    r=random.Random(seed); it=[]; Y=lambda d:y-face*d
    def B(xa,xb,da,db,za,zb,c): a,b=sorted((Y(da),Y(db))); it.append(((xa,a,za),(xb,b,zb),c))
    n=len(GOODS); lv=[z0+i*.5 for i in range(5) if z0+i*.5<top]
    B(x0,x1,.50,.56,0,top+.2,n)
    for z in lv: B(x0,x1,0,.5,z-.04,z,n); B(x0,x1,-.012,0,z-.055,z+.012,n+1)
    x=x0
    while x<=x1+.01: B(x-.02,x+.02,0,.5,0,top+.2,n); x+=1.6
    for z in lv:
        x=x0+.04
        while x<x1-.25:
            if any(g[0]<x+.3 and x<g[1] for g in gap): x+=.1; continue
            w=r.uniform(.10,.24); h=r.uniform(.22,.41); c=r.randrange(n); c2=r.choice([q for q in range(n) if q!=c])
            for _ in range(r.randint(2,4)):
                if x+w>x1-.04 or any(g[0]<x+w and x<g[1] for g in gap): break
                B(x,x+w-.012,.03,.44,z,z+h,c); B(x+w*.12,x+w*.8,.026,.03,z+h*.38,z+h*.72,c2); x+=w
            x+=.015
    M=[mat(f'Gd{i}',c,.42) for i,c in enumerate(GOODS)]+[mat('Shelf',(.62,.62,.60),.5),mat('Rail',(.80,.10,.08),.4)]
    return boxes(it,M,'gondola')
# ---------------------------------------------------------------- the room
def shell(y0,y1,x0=-9,x1=9):
    t=mat('Tile',(.62,.60,.56),.22); n=t.node_tree; g=n.nodes.new('ShaderNodeNewGeometry'); c=n.nodes.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1/.6; c.inputs['Color1'].default_value=(.66,.64,.59,1); c.inputs['Color2'].default_value=(.50,.49,.46,1); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.01,.01,.3); n.links.new(g.outputs['Position'],mp.inputs[0]); n.links.new(mp.outputs[0],c.inputs[0]); n.links.new(c.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color'])
    box((x0,y0,-.05),(x1,y1,0),t,'floor'); wl=mat('WallS',(.80,.77,.68),.7); gr=mat('Band',(.035,.22,.13),.5)
    ce=box((x0,y0,H),(x1,y1,H+.05),mat('Ceil',(.70,.70,.68),.8),'ceil'); ce.visible_shadow=False; ce.visible_diffuse=False
    return wl,gr
def lamps(x0,x1,y0,y1,nx,ny,watts=150,on=None,col=(1,.965,.90)):
    """rows of flat ceiling lamps. Returns (object, light) pairs, row by row"""
    L=[]
    for i in range(nx):
        for j in range(ny):
            x=x0+(x1-x0)*(i+.5)/nx; y=y0+(y1-y0)*(j+.5)/ny; k=1. if on is None else on[i]; m=mat(f'LampP{i}_{j}',(1,.98,.93),.5,emit=5.*k+.02); m.cycles.emission_sampling='NONE'; o=box((x-.75,y-.17,H-.03),(x+.75,y+.17,H-.01),m,'panel'); o.visible_shadow=False
            l=bpy.data.lights.new('lamp','AREA'); l.shape='RECTANGLE'; l.size=1.9; l.size_y=.7; l.energy=watts*k; l.color=col; q=link(bpy.data.objects.new('lamp',l)); q.location=(x,y,H-.06); q.visible_camera=False; L.append((m,l,i,j))
    return L
def world(col=(1,.97,.93),s=.17):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; return b
def hang(txt,at,w,h=.44,col=(.035,.22,.13),size=.24,ink=(1,.96,.86)):
    k=mat('Hng'+txt,col,.5); box((at[0]-w/2,at[1]-.02,at[2]-h/2),(at[0]+w/2,at[1]+.02,at[2]+h/2),k,'hang',.01); i=mat('HngI',ink,.5,emit=.5); text(txt,(at[0],at[1]-.024,at[2]-size*.36),size,i,(90,0,0),.002); o=text(txt,(at[0],at[1]+.024,at[2]-size*.36),size,i,(90,0,180),.002)
    for sx in(-1,1): base.tube([(at[0]+sx*w*.4,at[1],at[2]+h/2),(at[0]+sx*w*.4,at[1],H)],[.006,.006],mat('Wire',(.2,.2,.2),.5),6)
class Till:
    """the counter: a belt that can run, the red eye of the scanner, the screen, and the lane light"""
    def __init__(s,at=(0,0),scr='idle',self_=False):
        x,y=at; g=empty('till',(x,y,0)); s.root=g; st=mat('Steel',(.62,.63,.64),.28,1.); bd=mat('CtrB',(.035,.22,.13),.45); cr=mat('CtrC',(.86,.83,.74),.45); bk=mat('CtrK',(.016,.016,.018),.4)
        boxes([((-2.05,0,.10),(1.7,.72,.80),0),((-2.05,-.012,.52),(1.7,0,.62),1),((-2.07,-.03,.80),(1.72,.06,CT+.012),2),((-2.07,.62,.80),(1.72,.75,CT+.012),2),((.10,.06,.80),(1.72,.62,CT),2),((-2.05,.05,0),(1.7,.67,.10),3),((-2.07,.06,.80),(-1.98,.62,CT),2)],[bd,cr,st,bk],'counter',.004,g)
        box((-1.98,.06,.80),(.10,.62,CT-.006),bk,'belt',0,g); s.ribs=empty('ribs',(0,0,0)); s.ribs.parent=g; rb=mat('Rib',(.085,.085,.09),.6); boxes([((-1.98+.13*i,.07,CT-.006),(-1.98+.13*i+.065,.61,CT-.0035)) for i in range(16)],rb,'ribs_',0,s.ribs)
        gl=mat('ScanG',(.02,.02,.025),.06); box((.18,.12,CT),(.52,.56,CT+.004),gl,'glass',0,g); s.red=mat('ScanR',(.9,.02,.01),.4,emit=3.); s.red.cycles.emission_sampling='NONE'; boxes([((.24,.335,CT+.004),(.46,.345,CT+.006)),((.345,.20,CT+.004),(.355,.48,CT+.006))],s.red,'eye',0,g)
        base.tube([(1.02,.70,.86),(1.02,.70,1.42)],[.022,.022],st,12,parent=g); s.sc=empty('scr',(1.02,.68,1.55)); s.sc.parent=g; s.sc.rotation_euler=(math.radians(-6),0,math.radians(0)); box((-.31,-.005,-.185),(.31,.045,.185),bk,'scrb',.012,s.sc); s.m={}; s.pic={}
        for k in ([scr] if isinstance(scr,str) else scr): o=board('scr_'+k,.585,.33,imat('Scr'+k,screen(k),.3,emit=1.1),s.sc); o.location=(0,-.008,0); s.pic[k]=o
        s.lk=mat('LaneL'+str(self_),(1,.95,.8),.4,emit=4.); s.lk.cycles.emission_sampling='NONE'
        base.tube([(1.55,.66,.86),(1.55,.66,2.35)],[.020,.020],st,12,parent=g); box((1.37,.58,2.35),(1.73,.74,2.71),s.lk,'lane',.02,g); text('2' if self_ else '1',(x+1.55,y+.576,2.44),.26,mat('LaneK',(.03,.16,.10),.5),(90,0,0),.002)
    def show(s,k,f,hide):
        for n,o in s.pic.items(): hide(o,n==k,f)
def front(res,spp,scr='idle',pyr=True,sun=1.,night=False,doors=0.):
    """the checkout. Returns a dict with the till, the self checkout, the doors and the gate posts"""
    base.stage(res,spp,'wide_street_01' if not night else 'qwantani_dusk_2_puresky',.0,None,60,clamp=6); R={}; wl,gr=shell(YD-.2,11.5); world()
    box((-9,11.4,0),(9,11.5,H),wl); box((-9,11.36,2.95),(9,11.4,3.75),gr); text('FRESH.  FAIR.  FINAL.',(0,11.34,3.12),.52,mat('WallT',(1,.95,.82),.5,emit=.4),(90,0,0),.003); box((-9.1,YD-.2,0),(-9,11.5,H),wl); box((9,YD-.2,0),(9.1,11.5,H),wl)
    # the front: two windows, a sliding door between them
    fr=mat('FrmD',(.045,.05,.055),.35,.6); gl=mat('GlassS',(.85,.93,.92),.02,Alpha=.02,Specular_IOR_Level=.1); bk=mat('Brk',(.36,.13,.08),.8); x0,x1=-3.3,-.9; R['door']=[]
    boxes([((-9,YD-.15,0),(x0-.06,YD+.05,.55)),((x1+.06,YD-.15,0),(9,YD+.05,.55)),((-9,YD-.15,3.05),(9,YD+.05,H))],bk,'brk'); boxes([((x-.04,YD-.10,.55),(x+.04,YD,3.05)) for x in(-8.9,-6.2,x0-.06,x1+.06,1.6,4.2,6.6,8.9)]+[((-9,YD-.12,2.98),(9,YD+.02,3.10)),((x0-.10,YD-.12,0),(x0,YD+.02,3.05)),((x1,YD-.12,0),(x1+.10,YD+.02,3.05)),((x0,YD-.12,2.62),(x1,YD+.02,2.74))],fr,'frm')
    box((-9,YD-.06,.55),(x0,YD-.05,3.05),gl); box((x1,YD-.06,.55),(9,YD-.05,3.05),gl)
    for sx in(-1,1):
        e=empty('door',((x0+x1)/2+sx*1.18*doors,YD-.03,0)); a,b=sorted((0,sx*1.2)); box((a,-.006,.05),(b,.006,2.6),gl,parent=e); boxes([((a,-.025,0),(a+.05,.025,2.62)),((b-.05,-.025,0),(b,.025,2.62)),((a,-.025,0),(b,.025,.12)),((a,-.025,2.54),(b,.025,2.62))],fr,'dfr',0,e); R['door'].append((e,(x0+x1)/2,sx))
    text('EXIT',((x0+x1)/2,YD+.03,2.79),.20,mat('ExitT',(1,.12,.08),.4,emit=5),(90,0,180),.003)
    # outside: a pavement, a road and shop fronts as flat colours, bright enough to read as day
    sk=(.80,.88,1.) if not night else (.30,.30,.52); e_=1.5*sun if not night else .55
    box((-30,YD-22,-.2),(30,YD-.2,-.02),mat('OutP',(.55,.53,.50),.8,emit=.35*e_)); box((-30,YD-12,-.02),(30,YD-6,-.015),mat('OutR',(.10,.10,.11),.8)); rr=random.Random(3); x=-30
    while x<30: w=rr.uniform(3.5,6); box((x,YD-17,0),(x+w-.1,YD-16.5,rr.uniform(4.5,8)),mat(f'OutB{int(x)}',rr.choice([(.60,.30,.22),(.72,.62,.45),(.42,.50,.56),(.66,.56,.50),(.35,.42,.35)]),.8,emit=.62*e_)); box((x+.5,YD-16.49,.6),(x+w-.6,YD-16.4,2.7),mat('OutW',(.12,.15,.18) if not night else (1,.75,.4),.3,emit=.2 if not night else 1.4)); x+=w
    box((-60,YD-40,-1),(60,YD-39.8,40),mat('OutS',sk,.9,emit=e_)); 
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name[:3]=='Out': o.visible_shadow=False
    # the gate posts by the door
    st=mat('PostW',(.86,.86,.84),.35); R['alarm']=mat('AlarmL',(.25,.02,.02),.3); R['posts']=[]
    for x in(x0+.18,x1-.18): boxes([((x-.05,YD+.72,0),(x+.05,YD+1.28,.12)),((x-.035,YD+.75,.12),(x+.035,YD+1.25,1.62))],st,'post',.02); box((x-.045,YD+.80,1.62),(x+.045,YD+1.20,1.80),R['alarm'],'alarm',.02)
    # the two tills and the shelves behind them
    R['till']=Till((0,0),scr); R['self']=Till((-2.7,3.3),'idle',True); hang('CHECKOUT',(2.3,2.3,3.40),2.0); hang('SELF CHECKOUT',(-2.7,5.0,3.40),2.9,size=.26)
    gondola(-8.8,-3.6,7.2,-1,1); gondola(-2.6,3.4,7.2,-1,2); gondola(4.4,8.8,7.2,-1,3); gondola(-8.8,8.8,11.3,-1,4)
    gondola(4.6,8.8,-3.2,1,5,top=1.7); gondola(-8.8,-5.2,-1.4,1,6,top=1.7)
    if pyr: R['pyr']=pyramid((1.55,-2.75))
    # a rack of small things by the till, can openers at the front of it
    rk=mat('Rack',(.10,.10,.11),.4,.5); box((-1.62,.80,0),(-1.18,1.14,1.35),rk,'rack',.01); r=random.Random(8); boxes([((-1.60+.105*i,.765,.35+.23*j),(-1.60+.105*i+.09,.80,.35+.23*j+.17),r.randrange(9)) for i in range(4) for j in range(4)],[mat(f'Gd{i}',c,.42) for i,c in enumerate(GOODS)],'packs')
    for a in((-.2,-2.2),(3.6,.6),(-4.2,.8)): pass
    always(); R['lamps']=lamps(-7,7,YD+.4,10.5,4,5,72 if not night else 40); return R
def pyramid(at,n=6,k=1.12):
    r=.215*k; h=.268*k; P=[]; rr=random.Random(2)
    for l in range(n):
        c=n-l
        for i in range(c):
            for j in range(min(3,c)): P.append((at[0]+(i-(c-1)/2)*r,at[1]+(j-(min(3,c)-1)/2)*r,.09+l*h,180+rr.uniform(-14,14)))
    box((at[0]-.85,at[1]-.45,0),(at[0]+.85,at[1]+.45,.09),mat('Pal',(.42,.27,.13),.8),'pallet',.01); cans(P,k); return P
BX=.52; BZ=.16      # the slot on the shelf where he stands: half its width, and its floor
def aisle(res,spp,tag='full',on=None,gone=False,day=1.,filled=False):
    """the bean aisle. The shelves face -Y, their front edge is at y=0. on = brightness of each of the 4 rows of lamps"""
    base.stage(res,spp,None,.0,None,0,clamp=6); R={}; wl,gr=shell(-7,3.2,-14,14); R['world']=world((1,.97,.93) if day>.5 else (.35,.45,.85),.22*day+.05)
    box((-14,3.1,0),(14,3.2,H),wl); n=0; w=1.9; sh=mat('Shelf',(.62,.62,.60),.5); rl=mat('Rail',(.80,.10,.08),.4); top=2.72
    boxes([((-w-.03,.0,0),(-w+.03,.56,top+.05),0),((w-.03,.0,0),(w+.03,.56,top+.05),0),((-w,.52,0),(w,.56,top+.05),0),((-w,0,BZ-.05),(w,.52,BZ),0),((-w,-.014,BZ-.10),(w,0,BZ+.012),1),((-w,0,0),(w,.02,BZ-.05),0),((-w,0,top),(w,.56,top+.05),0),((-BX-.03,.02,BZ),(-BX,.52,top),0),((BX,.02,BZ),(BX+.03,.52,top),0)]+[((sx*(BX+.031) if sx>0 else -w,0,z-.035),(w if sx>0 else -BX-.031,.52,z),0) for sx in(-1,1) for z in(.72,1.24,1.76,2.28)]+[((BX if sx>0 else -w,-.014,z-.05),(w if sx>0 else -BX,0,z+.010),1) for sx in(-1,1) for z in(.72,1.24,1.76,2.28)],[sh,rl],'bay')
    rr=random.Random(5); P=[]
    for z in(BZ,.72,1.24,1.76,2.28):
        for sx in(-1,1):
            for i in range(6):
                x=sx*(BX+.15+.218*i)
                if abs(x)>w-.11: continue
                for lv in range(1 if z>2.2 else 1): P.append((x,.135,z,rr.uniform(-10,10))); P.append((x,.135,z+.268,rr.uniform(-10,10))) if z<2.3 and z+.268*2-.05<([.72,1.24,1.76,2.28,2.9][[BZ,.72,1.24,1.76,2.28].index(z)]-.03) and False else None
                P.append((x,.37,z,0))
    if filled: P+=[(x,.135,BZ+.268*j,rr.uniform(-9,9)) for x in(-.33,-.11,.11,.33) for j in range(9)]
    R['cans']=cans(P); hang('BEANS',(0,.05,3.18),2.2,.56,(.62,.03,.03),.40)
    gondola(-13.9,-w-.1,0,-1,21,top=2.5); gondola(w+.1,13.9,0,-1,22,top=2.5); gondola(-13.9,13.9,-4.4,1,23,top=2.5)
    R['tag']=t=empty('tag',(0,-.03,BZ-.052)); o=board('tagf',.54,.20,imat('TagF',tagpic('title' if tag=='title' else 'full'),.5),t); R['cut']=c=board('tagc',.29,.20,imat('TagC',tagpic('cut'),.45),t); c.location=(.125,-.006,.004); c.rotation_euler=(0,math.radians(-5),0); c.hide_render=tag!='cut'
    R['lamps']=lamps(-11,11,-4.4,0,4,1,190*day,on); return R
def opener(k=None):
    """an electric can opener that somebody can hold in their teeth. Origin at the handle, working end along +X"""
    e=empty('opener'); rd=mat('OpR',(.78,.03,.03),.25,Coat_Weight=.4); st=mat('OpS',(.80,.80,.82),.16,1.); bk=mat('OpK',(.02,.02,.02),.4)
    base.boxes([((-.13,-.032,-.030),(.10,.032,.030),0),((.10,-.040,-.045),(.235,.040,.055),0),((-.04,-.018,.030),(.02,.018,.036),1)],[rd,bk],'opb',.012,e); wh=empty('wheel',(.185,-.052,-.012)); wh.parent=e; wh.rotation_euler=(0,0,0); n=18; P=[];Fc=[]
    for s_ in(-.006,.006):
        for i in range(n*2): a=pi*i/n; r=.046 if i%2 else .036; P.append((r*math.cos(a),s_,r*math.sin(a)))
    m=n*2; Fc=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]; mesh('gear',P,Fc,st,False,wh); lathe([(0,-.012),(.012,-.012),(.012,.012),(0,.012)],st,16,'hub',wh).rotation_euler=(pi/2,0,0)
    boxes([((.215,-.075,.018),(.252,-.045,.034))],[st],'blade',.004,e)
    for t in('CAN OPENER',): o=text(t,(-.016,-.0345,0),.037,mat('OpT',(1,1,1),.5),(90,0,0)); o.parent=e   # so nobody has to guess
    if k: e.scale=(k,)*3; return e
    return e,wh
def padlock(k=1.):
    """a big brass padlock. Origin at the bottom, faces -Y. Returns (root, shackle)"""
    e=empty('lock'); e.scale=(k,)*3; br=mat('Brass',(.86,.56,.16),.24,1.); st=mat('LkS',(.82,.82,.84),.14,1.); kk=mat('LkK',(.02,.02,.02),.4); box((-.045,-.016,0),(.045,.016,.075),br,'lb',.008,e); s_=empty('shk',(0,0,.075)); s_.parent=e; base.tube([(-.030,0,-.01),(-.030,0,.035)]+[(-.030*math.cos(a),0,.035+.030*math.sin(a)) for a in np.linspace(0,pi,14)[1:-1]]+[(.030,0,.035),(.030,0,.002)],[.0072]*16,st,12,parent=s_)
    kh=lathe([(0,-.001),(.010,-.001),(.010,.001),(0,.001)],kk,20,'kh',e); kh.rotation_euler=(pi/2,0,0); kh.location=(0,-.0165,.034); box((-.0035,-.0178,.012),(.0035,-.0160,.034),kk,'kh2',0,e); return e,s_
def padtag(e,k=1.):
    """the shop's yellow label on a padlock: it hangs off the front"""
    def go(im,d): W,Hh=im.size; d.rectangle((0,0,W,Hh),fill=(255,214,40)); d.rectangle((9,9,W-9,Hh-9),outline=(20,16,10),width=9); mid(d,(W/2,Hh*.30),'PADLOCK',F(104),(20,16,10)); mid(d,(W/2,Hh*.70),'6.50',F(150),(200,16,20))
    o=board('padtag',.084*k,.042*k,imat('PadT',picture('padtag',600,300,go),.5,emit=.15),e); o.location=(0,-.0200,.036); return o
def locks(res,spp):
    """the padlock department: a wall of them on hooks, y=0 is the wall and it faces -Y"""
    base.stage(res,spp,None,.0,None,0,clamp=6); R={}; shell(-7,3.2,-14,14); R['world']=world((1,.97,.93),.27); w=2.6; gr=mat('PegG',(.035,.22,.13),.55); st=mat('LkS',(.82,.82,.84),.14,1.); rl=mat('Rail',(.80,.10,.08),.4)
    box((-14,.6,0),(14,.7,H),mat('WallS',(.80,.77,.68),.7)); boxes([((-w,0,.25),(w,.06,2.62),0),((-w-.05,-.03,0),(-w,.09,2.70),1),((w,-.03,0),(w+.05,.09,2.70),1),((-w,-.03,2.62),(w,.09,2.70),1)],[gr,rl],'peg'); r=random.Random(9)
    a,s_=padlock(1.); src=[q for q in a.children_recursive if q.type=='MESH']; me=[(q.data,q.matrix_world.copy()) for q in src]; bpy.context.view_layer.update(); me=[(q.data,q.matrix_world.copy()) for q in src]
    for q in(*src,s_,a): q.location.z-=50 if q is a else 0
    rows=[(.50,3.0,8),(.98,2.5,10),(1.40,2.1,12),(1.78,1.8,14),(2.12,1.6,16)]; tg=mat('PadY',(1.,.67,.03),.5); hooks=[];tags=[]
    for z,k,n in rows:
        for i in range(n):
            x=(i+.5-n/2)*(2*w-.3)/n; hooks.append(((x-.006,-.12,z+.135*k-.012),(x+.006,0,z+.135*k),0)); M=Matrix.Translation((x,-.06-.016*k,z))@Matrix.Rotation(r.uniform(-.10,.10),4,'Y')@Matrix.Rotation(r.uniform(-.2,.2),4,'Z')@Matrix.Scale(k,4)
            for d_,m in me: o=link(bpy.data.objects.new('pl',d_)); o.matrix_world=M@m
        tags+=[((x_-.16,-.035,z-.115),(x_+.16,-.022,z-.035),0) for x_ in np.linspace(-w+.5,w-.5,4)]; hooks.append(((-w,-.030,z-.12),(w,0,z-.03),1))
    boxes(hooks,[st,rl],'hooks'); boxes(tags,[tg],'tags'); ik=mat('PadI',(.02,.016,.01),.5)
    for z,k,n in rows:
        for x_,p_ in zip(np.linspace(-w+.5,w-.5,4),('6.50',)*4): text(p_,(x_,-.037,z-.105),.075,ik,(90,0,0),.001)
    hang('PADLOCKS',(0,-.10,3.22),3.3,.66,(.62,.03,.03),.50); gondola(-13.9,-w-.15,0,-1,31,top=2.5); gondola(w+.15,13.9,0,-1,32,top=2.5); gondola(-13.9,13.9,-4.4,1,33,top=2.5); R['lamps']=lamps(-11,11,-4.4,0,4,1,190); return R
def rug(png='rug_persian'):
    p=GEN+png+'.png'; return imat('RugM',p,.95)
def ghost(h=2.05,r0=.20,r1=.47,seed=3,n=120,m=54,top=.42):
    """a rug thrown over somebody: the rug's middle is on his head, it falls in folds to the floor. Base at z=0"""
    q=np.random.default_rng(seed); a=np.linspace(0,2*pi,n,endpoint=False); ph=q.uniform(0,6.28,4); P=[];U=[]; arc=0; pz=h; pr=0
    for j in range(m):
        u=j/(m-1)
        if u<top*.4: w=u/(top*.4); r=r0*math.sin(w*pi/2); z=h-r0*.55*(1-math.cos(w*pi/2))
        else: w=(u-top*.4)/(1-top*.4); r=r0+(r1-r0)*w**.8+.05*math.exp(-((w-.16)/.10)**2); z=h-r0*.55-(h-r0*.55)*w
        arc+=math.hypot(r-pr,z-pz); pr,pz=r,z; w2=max(0,(u-.12)/.88); f=.050*w2*(np.sin(7*a+ph[0])+.6*np.sin(11*a+ph[1]+1.5*u))+.02*w2*np.sin(17*a+ph[2])
        R=r+f; P+=list(zip(R*np.cos(a),R*np.sin(a)*.80,np.full(n,z+(.02*np.sin(4*a+ph[3])*w2 if j==m-1 else 0)))); U+=list(zip(arc*np.cos(a),arc*np.sin(a)))
    F_=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(m-1) for i in range(n)]; o=mesh('ghost',P,F_,rug()); uv=o.data.uv_layers.new(); s=.5/ (arc*.80)
    for l in o.data.loops: x,y=U[l.vertex_index]; uv.data[l.index].uv=(min(1,max(0,.5+x*s)),min(1,max(0,.5+y*s*1.3)))
    return o
def paperbag(w=.86,d=.70,h=1.0):
    """a giant paper bag, open at the top. Origin at the middle of its floor"""
    m=mat('Kraft',(.50,.32,.16),.85); t=m.node_tree; x=t.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=14; x.inputs['Detail'].default_value=4; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.02; t.links.new(x.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    r=random.Random(2); n=10; ring=[(-w/2+w*i/n,-d/2) for i in range(n)]+[(w/2,-d/2+d*i/n) for i in range(n)]+[(w/2-w*i/n,d/2) for i in range(n)]+[(-w/2,d/2-d*i/n) for i in range(n)]; P=[];K=12
    for j in range(K+1):
        z=h*j/K
        for i,(x,y) in enumerate(ring): q=1-.05*math.sin(pi*j/K)*(1 if i%n==5 else .3); P.append((x*q+r.uniform(-.006,.006),y*q+r.uniform(-.006,.006),z+(.03*(i%2) if j==K else 0)))
    m_=len(ring); F_=[tuple(range(m_-1,-1,-1))]+[(j*m_+i,j*m_+(i+1)%m_,(j+1)*m_+(i+1)%m_,(j+1)*m_+i) for j in range(K) for i in range(m_)]; o=mesh('bag',P,F_,m,False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006
    e=empty('bagroot'); o.parent=e; text('MANE STREET',(0,-d/2-.012,h*.60),.115,mat('BagI',(.035,.22,.13),.7),(90,0,0),.001).parent=e; text('M A R K E T',(0,-d/2-.012,h*.44),.085,mat('BagI',(.035,.22,.13),.7),(90,0,0),.001).parent=e; return e
