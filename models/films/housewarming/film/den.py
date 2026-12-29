"""The back room: the sushi bar's shell turned gambling den, a green table under a low lamp, cards, the sword, the wallet, the tongue."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import setroom as SR, people as Q, props as K, gear as G
from people import link, mat, prim
V=Vector; pi=math.pi; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
T=V((0,-.35,.90)); CW,CL,TH=.088,.124,.044       # table top centre; a card, a deck (large, so it reads)
def art():
    """card faces and backs, drawn once"""
    from PIL import Image,ImageDraw,ImageFont
    if os.path.exists(HERE+'gen/back.png'): return
    F=lambda s,p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf':ImageFont.truetype(p,s); W,H=352,496
    im=Image.new('RGB',(W,H),(246,242,232)); d=ImageDraw.Draw(im); d.rounded_rectangle((16,16,W-16,H-16),14,fill=(150,16,22)); 
    for y in range(30,H-30,22):
        for x in range(30,W-30,22): d.ellipse((x,y,x+9,y+9),outline=(214,120,90),width=2)
    d.ellipse((86,158,266,338),fill=(150,16,22),outline=(240,200,130),width=6); d.ellipse((116,206,236,300),fill=(240,200,130)); [d.ellipse((x,186,x+44,230),fill=(240,200,130)) for x in(118,190)]; [d.ellipse((x,198,x+20,218),fill=(150,16,22)) for x in(130,202)]; d.arc((126,206,226,284),20,160,fill=(150,16,22),width=6); im.save(HERE+'gen/back.png')
    for n,(r,s,c) in enumerate((('A','♠',(15,15,18)),('K','♥',(190,16,24)),('7','♣',(15,15,18)),('Q','♦',(190,16,24)),('2','♠',(15,15,18)),('9','♥',(190,16,24)))):
        im=Image.new('RGB',(W,H),(248,245,238)); d=ImageDraw.Draw(im); d.rounded_rectangle((4,4,W-5,H-5),18,outline=(170,165,155),width=3); t=Image.new('RGBA',(90,140),(0,0,0,0)); e=ImageDraw.Draw(t); e.text((45,4),r,font=F(66),fill=c,anchor='ma'); e.text((45,72),s,font=F(58),fill=c,anchor='ma'); im.paste(t,(8,14),t); u=t.rotate(180); im.paste(u,(W-98,H-154),u); d.text((W/2,H/2),s,font=F(210),fill=c,anchor='mm'); im.save(HERE+f'gen/c{n}.png')
    im=Image.new('RGB',(900,300),(18,10,8)); d=ImageDraw.Draw(im); d.text((450,150),'蛙　組',font=ImageFont.truetype(SR.JP,220),fill=(226,170,70),anchor='mm'); im.save(HERE+'gen/sign.png')
def imat(n,f,rough=.35):
    m=bpy.data.materials.get(n)
    if m: return m
    m=mat(n,(1,1,1),rough,Coat_Weight=.2); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(HERE+f'gen/{f}.png',check_existing=True); t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def mesh(n,P,F,mats,idx=None,uv=None,smooth=False):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in P],[],F); [me.materials.append(m) for m in mats]
    if idx: me.polygons.foreach_set('material_index',idx)
    if uv: u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',[c for f in uv for q in f for c in q])
    if smooth: me.shade_smooth()
    return me
def new(n,me=None): return link(bpy.data.objects.new(n,me))
def half(s=0):
    """half a deck (s=-1 or 1 along its length) or a whole one (0): origin at the middle of the whole deck's bottom"""
    n=f'deck{s}'; me=bpy.data.meshes.get(n)
    if not me:
        a,b=(-CL/2,CL/2) if s==0 else (-CL/2,0) if s<0 else (0,CL/2); w=CW/2; edge=bpy.data.materials.get('CardEdge')
        if not edge:
            edge=mat('CardEdge',(.80,.77,.70),.6); t=edge.node_tree; c=t.nodes.new('ShaderNodeTexCoord'); z=t.nodes.new('ShaderNodeTexWave'); z.bands_direction='Z'; z.inputs['Scale'].default_value=190; z.inputs['Distortion'].default_value=.6; t.links.new(c.outputs['Object'],z.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(z.outputs[0],r.inputs[0]); r.color_ramp.elements[0].color=(.35,.32,.28,1); r.color_ramp.elements[1].color=(.86,.83,.76,1); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
        P=[(x,y,z) for z in(0,TH) for x,y in((-w,a),(w,a),(w,b),(-w,b))]; F=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; uv=lambda p:(p[0]/CW+.5,p[1]/CL+.5); me=mesh(n,P,F,[imat('CardBack','back'),imat('Card0','c0'),edge],[1,0,2,2,2,2],[[uv(P[i]) if k<2 else (0,0) for i in f] for k,f in enumerate(F)]); me.name=n
    return new('deck',me)
def card(i=0):
    """a single card: face up is +Z, a little bent"""
    n=f'card{i%6}'; me=bpy.data.meshes.get(n)
    if not me:
        P=[];F=[];uv=[];ix=[]; k=5
        for s in(0,1):
            for a in range(k):
                for x in(-1,1): y=(a/(k-1)-.5); P.append((x*CW/2,y*CL,.010*(y*y*4)*.6+(.0006 if s else 0)))
            for a in range(k-1): q=s*2*k+2*a; f=(q,q+1,q+3,q+2); f=f if s else f[::-1]; F.append(f); ix.append(s); uv.append([((P[j][0]/CW+.5) if s else (.5-P[j][0]/CW),P[j][1]/CL+.5) for j in f])
        me=mesh(n,P,F,[imat('CardBack','back'),imat(f'Card{i%6}',f'c{i%6}')],ix,uv); me.name=n
    return new('card',me)
def fan(n=7,k=0):
    """an open hand of cards: held at the origin, spreading up +Y, faces towards +Z"""
    P=[];F=[];uv=[];ix=[]; mats=[imat('CardBack','back')]+[imat(f'Card{i}',f'c{i}') for i in range(6)]
    for i in range(n):
        o=card(i+k); me=o.data; M=Matrix.Rotation(-(i-(n-1)/2)*.22,4,'Z')@Matrix.Translation((0,CL*.48,.0016*i)); q=len(P); P+=[tuple(M@v.co) for v in me.vertices]; u=me.uv_layers[0].data
        for p in me.polygons: F.append([q+v for v in p.vertices]); uv.append([tuple(u[l].uv) for l in p.loop_indices]); ix.append(0 if p.material_index==0 else 1+(i+k)%6)
        bpy.data.objects.remove(o)
    return new('fan',mesh('fan',P,F,mats,ix,uv))
def katana():
    """grip at the origin, blade up +Z, edge to -Y, like the kitchen knife but not for the kitchen"""
    steel=mat('Steel',(.72,.74,.80),.30,1.); wrap=mat('Wrap',(.02,.02,.03),.6); gold=mat('Gold',(.9,.58,.16),.2,1.); P=[];F=[]; n=44; L=.74
    for i in range(n+1):
        u=i/n; z=.13+L*u; w=.030*(1-.18*u)*(1-max(0,(u-.93)/.07)**1.6*.97); y0=.055*u*u
        for y,x in((.011+y0,.0030),(.011+y0-w*.6,.0036),(.011+y0-w,.0001),(.011+y0-w*.6,-.0036),(.011+y0,-.0030)): P.append((x,y,z))
    for i in range(n):
        for k in range(5): a=i*5+k; b=i*5+(k+1)%5; F.append((a,b,b+5,a+5))
    F+=[(4,3,2,1,0),tuple(n*5+k for k in range(5))]; b=new('blade',mesh('blade',P,F,[steel])); L_=[b,prim('cyl',V((0,0,-.02)),(.026,.032,.27),wrap,bevel=.003,seg=12),prim('cyl',V((0,0,.118)),(.082,.086,.007),gold,bevel=.002,seg=28),prim('cyl',V((0,0,-.158)),(.029,.035,.012),gold,bevel=.002,seg=14)]
    for i in range(9): L_.append(prim('box',V((0,0,-.13+.026*i)),(.029,.012,.010),mat('Ray',(.75,.72,.62),.6),(0,0,0),.001))
    return K.join(L_,'katana')
def wallet(money=True):
    l=mat('WalletL',(.13,.050,.020),.45,Coat_Weight=.25); L=[prim('box',V((0,0,.006)),(.115,.088,.010),l,bevel=.004),prim('box',V((0,.001,-.006)),(.115,.088,.010),l,bevel=.004)]
    if money: L.append(prim('box',V((.004,.012,0)),(.104,.086,.003),mat('Note',(.30,.45,.28),.8),(0,0,.03),0))
    return K.join(L,'wallet')
def table():
    felt=mat('TableFelt',(.012,.115,.050),.95,Sheen_Weight=.1); lac=mat('Lacquer',(.012,.010,.010),.22); red=mat('RedLac',(.22,.012,.010),.25,Coat_Weight=.5); x,y,z=T; prim('box',V((x,y,z-.030)),(2.06,1.06,.056),red,bevel=.018); prim('box',V((x,y,z-.004)),(1.86,.88,.012),felt,bevel=.003)
    prim('box',V((x,y,z-.10)),(1.80,.80,.09),lac,bevel=.006)
    for a in(-1,1):
        for b in(-1,1): prim('box',V((x+a*.86,y+b*.38,(z-.06)/2)),(.085,.085,z-.06),lac,bevel=.01)
    gold=mat('Gold',(.9,.58,.16),.2,1.); rng=random.Random(3)
    for k,(cx,cy,n,m) in enumerate(((-.62,-.55,9,red),(-.52,-.49,6,gold),(.66,-.56,7,lac),(.60,-.12,4,red),(-.74,-.44,4,lac))):
        for i in range(n): prim('cyl',V((x+cx+rng.uniform(-.002,.002),y+cy+.35+rng.uniform(-.002,.002),z+.006+.008*i)),(.045,.045,.0075),m,bevel=.0015,seg=20)
def lamp():
    x,y=T.x,T.y; blk=mat('Lacquer',(.012,.010,.010),.3); inn=mat('LampIn',(1,.80,.45),.5,emit=3.5); n=40; P=[];F=[]
    for r,z in((.05,2.42),(.10,2.40),(.33,2.22),(.34,2.20)): P+=[(x+r*math.cos(2*pi*i/n),y+r*math.sin(2*pi*i/n),z) for i in range(n)]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)]; o=new('shade',mesh('shade',P,F,[mat('Shade',(.03,.16,.07),.25,Coat_Weight=.6)],smooth=True)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006; prim('cyl',V((x,y,2.70)),(.012,.012,.6),blk,bevel=0); b=prim('sph',V((x,y,2.27)),(.11,.11,.11),inn,bevel=0); b.visible_shadow=False
    l=bpy.data.lights.new('Lamp','SPOT'); l.energy=235; l.color=(1,.80,.52); l.spot_size=2.35; l.spot_blend=.75; l.shadow_soft_size=.09; q=new('Lamp',l); q.location=(x,y,2.24)
STOOL=V((-1.55,1.55,0))
def build(stool=True):
    art(); SR.room(tables=False,broken=False,ceil=True,mid=False)
    for o in list(bpy.data.objects):      # the old restaurant sign gives way to the gang's
        if o.type=='FONT': bpy.data.objects.remove(o)
    s=new('sign',mesh('sign',[(-.88,0,-.22),(.88,0,-.22),(.88,0,.22),(-.88,0,.22)],[(1,0,3,2)],[imat('SignM','sign',.95)],None,[[(0,0),(1,0),(1,1),(0,1)]])); s.location=(0,-SR.D2+.076,2.47); table(); lamp(); beam=mat('Beam',(.030,.019,.012),.45)
    for x,y in((-2.6,-1.2),(2.7,-1.0),(2.5,1.9)): e=SR.load('wooden_stool_01'); e.location=(x,y,0); e.rotation_euler=(0,0,x*2)
    # folding screens by the walls, so the room feels closed in
    gold=mat('Screen',(.42,.27,.08),.45,.6)
    for x,y,a in((-3.3,-2.2,.5),(-2.55,-2.35,-.4),(3.3,-2.2,-.5),(2.55,-2.35,.4)): prim('box',V((x,y,.95)),(.80,.03,1.8),gold,(0,0,a),.004); prim('box',V((x,y,.05)),(.84,.05,.08),beam,(0,0,a),.004)
def light():
    SR.light(.05); G.area((2.6,2.0,2.7),(0,-1,1.3),1.2,60,(1,.55,.35)); G.area((-2.8,.6,2.6),(0,-1.2,1.4),1.,45,(.45,.65,1))
# ---------------------------------------------------------------- the tongue
def tongue_mat():
    m=bpy.data.materials.get('Tongue')
    if m: return m
    m=mat('Tongue',(.80,.16,.20),.18,Coat_Weight=.8,Subsurface_Weight=.2,Subsurface_Scale=.01); t=m.node_tree; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='nood'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(a.outputs['Fac'],x.inputs[0]); x.inputs[6].default_value=(.80,.15,.19,1); x.inputs[7].default_value=(.90,.70,.34,1); t.links.new(x.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color']); return m
class Tongue:
    """path(t) -> list of points from the mouth to the tip, or None; nood(t) -> 0..1, how much of it, from the tip back, is already pasta"""
    def __init__(s,path,nood=None,r=.017,tip=.030): s.path,s.nood,s.r,s.tip=path,nood,r,tip; s.o=new('runnerTongue',bpy.data.meshes.new('tongue')); s.o.data.materials.append(tongue_mat()); s.moves=True
    def tick(s,t):
        P=s.path(t); me=s.o.data; me.clear_geometry()
        if not P or len(P)<2 or sum((b-a).length for a,b in zip(P,P[1:]))<.02: return
        n=14; L=len(P); VV=[];nn=[]; q=s.nood(t) if s.nood else 0; up=V((0,0,1))
        for i,p in enumerate(P):
            d=(P[min(L-1,i+1)]-P[max(0,i-1)]).normalized(); a=d.cross(up).normalized() if abs(d.z)<.97 else V((1,0,0)); b=a.cross(d); u=i/(L-1); k=1 if u>1-q else 0; r=(s.r+(s.tip-s.r)*max(0,(u-.86)/.14)**.7*(1-k))*(1-.45*k)*(1 if u<.995 else .55); fl=1.5-.5*k
            VV+=[tuple(p+a*r*fl*math.cos(2*pi*j/n)+b*r*math.sin(2*pi*j/n)) for j in range(n)]; nn+=[k]*n
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(L-1) for j in range(n)]+[tuple((L-1)*n+j for j in range(n))]; me.from_pydata(VV,[],F); me.shade_smooth(); me.attributes.new('nood','FLOAT','POINT').data.foreach_set('value',np.array(nn,np.float32)); me.update()
def lash(a,b,u,sag=.10,wob=0.,t=0.,n=40):
    """points from a towards b, stretched u of the way"""
    if u<=.01: return None
    d=b-a; s=d.cross(V((0,0,1))).normalized(); return [a+d*(u*i/(n-1))+V((0,0,sag*math.sin(pi*i/(n-1))*u))+s*(wob*math.sin(i*.45+t*40)*math.sin(pi*i/(n-1))) for i in range(n)]
