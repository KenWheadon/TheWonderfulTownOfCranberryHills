"""The country road (runs along X, the bike rides towards +X, the camera stays on the -Y side) and the city street with the shoe shop."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix
import base
from base import *
from setpieces import text
SUN=Vector((.42,-.70,.58)).normalized()
def flat(x0,y0,x1,y1,z,m,name='flat'): return mesh(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,False)
def nz(x,y,s=0): return math.sin(x*.21+s)*.5+math.sin(y*.17+s*2+x*.05)*.35+math.sin(x*.47-y*.33+s)*.25
RW=2.6
def ground_h(x,y):
    d=max(0,abs(y)-RW-.5); return (-.06*min(1,d/.8) if d<2 else -.06)+min(1,max(0,d-3)/25)*(.9*nz(x,y,1)+.25) if d>0 else -.02
def tint(m,g,s=1.):
    """re-tint leaves and grass towards a fresher green"""
    if 'fresh' in m.keys(): return
    m['fresh']=1; t=m.node_tree
    for q in list(t.nodes):
        if q.type=='BSDF_PRINCIPLED' and q.inputs['Base Color'].is_linked:
            k=q.inputs['Base Color'].links[0].from_socket; h=t.nodes.new('ShaderNodeMix'); h.data_type='RGBA'; h.blend_type='MULTIPLY'; h.inputs[0].default_value=1; h.clamp_result=False; h.inputs[7].default_value=(*(c*s for c in g),1); t.links.new(k,h.inputs[6]); t.links.new(h.outputs[2],q.inputs['Base Color'])
def inst(objs,pts,name='i'):
    for at,turn,s,i in pts:
        o=objs[i%len(objs)]; c=bpy.data.objects.new(name,o.data); link(c); c.location=at; c.rotation_mode='XYZ'; c.rotation_euler=(o.rotation_euler.x,o.rotation_euler.y,math.radians(turn)); c.scale=[s*k for k in o.scale]
def haze(name,col,k,sky=(.52,.64,.80)):
    """far things: their colour washed towards the sky, cheap and flat"""
    m=mat(name,tuple(c*(1-k) for c in col),1.); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(*sky,1); p.inputs['Emission Strength'].default_value=k*.75; p.inputs['Specular IOR Level'].default_value=0; m.cycles.emission_sampling='NONE'; return m
def ridge(r0,h,m,seed,a0=0,a1=360):
    r=random.Random(seed); ph=[r.uniform(0,6) for _ in range(5)]; V=[];F=[]; n=720
    for i in range(n+1):
        b=math.radians(a0+(a1-a0)*i/n); z=h*min(1,(i+1)/70,(n-i+1)/70)**.7*(.6+.22*math.sin(5*b+ph[0])+.13*math.sin(13*b+ph[1])+.05*math.sin(37*b+ph[2])+.02*math.sin(140*b+ph[3])); V+=[(r0*math.cos(b),r0*math.sin(b),-6),(r0*math.cos(b),r0*math.sin(b),z)]
        if i: k=2*i; F.append((k-2,k,k+1,k-1))
    o=mesh('ridge',V,F,m); o.visible_shadow=False
def skyline(x0=520):
    R=random.Random(11); ms=[haze(f'Tower{i}',c,.50) for i,c in enumerate(((.42,.42,.46),(.30,.36,.45),(.52,.46,.40),(.22,.27,.36)))]; win=haze('Win',(.16,.20,.28),.42); it=[]
    for i in range(80):
        y=R.gauss(8,58); w=R.uniform(7,14); d=math.exp(-((y-8)/46)**2); h=R.uniform(10,26)+R.uniform(20,95)*d; x=x0+R.uniform(-30,60); k=R.randrange(4); it.append(((x,y-w/2,-5),(x+w,y+w/2,h),k))
        if R.random()<.5 and h>40: it.append(((x+2,y-w/4,h),(x+w-2,y+w/4,h+R.uniform(4,10)),k)); 
        if R.random()<.25 and h>60: it.append(((x+w/2-.4,y-.4,h),(x+w/2+.4,y+.4,h+22),k))
        for z in np.arange(4,h-2,3.4): it.append(((x-.12,y-w/2+.8,z),(x,y+w/2-.8,z+1.7),4))
    o=boxes(it,ms+[win],'city'); o.visible_shadow=False
def sign(at,turn=0):
    e=empty('sign',at,turn); wood=mat('Post',(.16,.11,.07),.8); g=mat('SignGreen',(.015,.16,.075),.4); w=mat('SignWhite',(.86,.86,.82),.5)
    box((-.05,-.03,-.3),(.05,.05,1.25),wood,'post',.005,e); box((-.62,-.055,1.05),(.62,-.03,1.72),w,'b',.004,e); box((-.595,-.062,1.075),(.595,-.05,1.695),g,'b',0,e)
    for s,p,z in(('CITY',(-.14,-.066,1.47),.30),('5 MILES',(-.14,-.066,1.21),.17)): t=text(s,p,z,w); t.parent=e
    mesh('arrow',[(.30,-.066,1.36),(.44,-.066,1.36),(.44,-.066,1.28),(.56,-.066,1.41),(.44,-.066,1.54),(.44,-.066,1.46),(.30,-.066,1.46)],[(0,1,2,3,4,5,6)],w,False,e); return e
def country(x0=-12,x1=26,near=True,seed=3,signs=True,dense=1.):
    R=random.Random(seed); asph=texmat('Asphalt','worn_asphalt',3.2,(1.12,1.08,1.02)); grd=texmat('Meadow','sparse_grass',2.6,(1.05,2.1,.50),stain=(.75,1.2)); grav=texmat('Verge','gravel_road',2.,(.80,.92,.95)); white=mat('Paint',(.74,.73,.68),.7); yel=mat('PaintY',(.80,.50,.06),.7)
    flat(-400,-RW,700,RW,0,asph,'road'); 
    # meadow both sides, rolling away
    xs=np.concatenate([np.linspace(-300,x0-10,24,endpoint=False),np.linspace(x0-10,x1+30,70,endpoint=False),np.linspace(x1+30,560,40)]); 
    for s in(-1,1):
        ys=np.concatenate([[RW-.02,RW+.5,RW+1.0],np.linspace(RW+1.6,RW+14,16),np.linspace(RW+17,260,26)]); V=[(x,s*y,(-.012 if y<RW else ground_h(x,y))) for x in xs for y in ys]; k=len(ys); F=[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(len(xs)-1) for j in range(k-1)]; F=[f if s>0 else f[::-1] for f in F]; mesh('meadow',V,F,grd)
        flat(-200,s*(RW-.05) if s>0 else -RW-.55,400,s*(RW+.55) if s>0 else -RW+.05,-.004,grav); flat(-200,s*(RW-.22)-.05,400,s*(RW-.22)+.05,.004,white)
    for i in range(-40,90): flat(i*4.,-.05,i*4.+2.2,.05,.004,yel)
    gr=[o for o in asset('grass_medium_01') if 'tiny' not in o.name]
    for m in bpy.data.materials:
        if m.name.startswith('grass_medium_01') and m.use_nodes: tint(m,(.72,1.,.42),1.9)
    P=[]; L=x1-x0
    for i in range(int(L*85*dense)):
        x=R.uniform(x0,x1); y=RW+.55+abs(R.gauss(0,2.6)); P.append(((x,y,ground_h(x,y)-.02),R.uniform(0,360),R.uniform(.7,1.35),R.randrange(11)))
    if near:
        for i in range(int(L*26*dense)): x=R.uniform(x0,x1); y=-(RW+.6+abs(R.gauss(0,1.2))); P.append(((x,y,ground_h(x,y)-.02),R.uniform(0,360),R.uniform(.6,1.0),R.randrange(11)))
    inst(gr,P,'grass')
    # little yellow flowers
    fl=asset('dandelion_01'); P=[]
    for i in range(int(L*2.2)): x=R.uniform(x0,x1); y=RW+.7+abs(R.gauss(0,1.8)); P.append(((x,y,ground_h(x,y)-.01),R.uniform(0,360),R.uniform(.9,1.6),R.randrange(9)))
    inst(fl,P,'dandelion')
    # split-rail fence
    wd=mat('Rail',(.27,.215,.155),.9); it=[]; Y=RW+3.2
    for i in range(int((x0-30)/2.4),int((x1+60)/2.4)):
        x=i*2.4; z=ground_h(x,Y); z2=ground_h(x+2.4,Y); it.append(((x-.06,Y-.05,z-.3),(x+.06,Y+.07,z+1.15)))
        for h in(.42,.85): tube([(x-.12,Y-.07,z+h+R.uniform(-.02,.02)),(x+1.2,Y-.075,(z+z2)/2+h+R.uniform(-.03,.02)),(x+2.52,Y-.07,z2+h+R.uniform(-.02,.02))],.040,wd,7,'rail')
    boxes(it,wd,'posts',.01)
    # trees and bushes
    t1=[o for o in asset('tree_small_02')][:1]; t2=asset('island_tree_02','island')[:1]; sh=asset('shrub_04')
    for m in bpy.data.materials:
        if m.use_nodes and (m.name.startswith('island_tree_02_l') or m.name.startswith('tree_small_02_l') or 'leaves' in m.name): tint(m,(.75,1.,.45),1.6)
        if m.name.startswith('shrub_04') and m.use_nodes: tint(m,(.8,1,.5),1.6)
    P=[];Q=[]
    for i in range(46):
        x=R.uniform(x0-25,x1+130); y=R.choice((R.uniform(13,22),R.uniform(22,60))); (P if R.random()<.55 else Q).append(((x,y,ground_h(x,y)-.15),R.uniform(0,360),R.uniform(1.,1.7),0))
    for i in range(18): x=R.uniform(x1+15,x1+160); y=-R.uniform(9,40); (P if R.random()<.5 else Q).append(((x,y,ground_h(x,y)-.15),R.uniform(0,360),R.uniform(1.,1.7),0))
    for i in range(10): x=R.uniform(x0-60,x0-12); y=-R.uniform(8,30); Q.append(((x,y,ground_h(x,y)-.15),R.uniform(0,360),R.uniform(1.,1.7),0))
    inst(t1,P,'tree'); inst(t2,Q,'tree'); inst(sh,[((x,y,ground_h(x,y)-.05),R.uniform(0,360),R.uniform(1.5,3.2),i) for i in range(int(L*.9)) for x,y in [(R.uniform(x0-10,x1+30),R.uniform(RW+4,RW+9))]],'bush')
    ridge(330,34,haze('H1',(.10,.20,.07),.34),1,25,335); ridge(480,62,haze('H2',(.12,.20,.13),.58),2,14,346); skyline()
    if signs: sign((3.6,RW+1.15,-.05),-8)
def sky(res,spp): return stage(res,spp,'kloofendal_48d_partly_cloudy_puresky',1.0,(tuple(SUN),4.6,(1,.90,.76)),rot=40)
# ---------------------------------------------------------------- the city
YS=4.6   # shop front
def poster(at,w=1.9,h=1.35,parent=None):
    e=empty('poster',at); e.parent=parent; cr=mat('PosterY',(.95,.72,.05),.6); rd=mat('PosterR',(.62,.012,.02),.5); wh=mat('PosterW',(.93,.91,.85),.6); bk=mat('PosterK',(.02,.02,.025),.6)
    box((-w/2,-.0,-h/2),(w/2,.02,h/2),cr,'poster',0,e); box((-w/2+.05,-.006,-.02),(w/2-.05,0,h/2-.05),rd,'p',0,e)
    for s,p,z,m in(('BUY 1 PAIR',(0,-.010,.40),.27,wh),('GET 1 PAIR',(0,-.010,.14),.27,wh),('FREE',(0,-.004,-.30),.50,rd),('TODAY ONLY!',(0,-.004,-.575),.12,bk)): t=text(s,p,z,m); t.parent=e
    return e
def flyer():
    """hand-held sheet, 21 x 29 cm, picture side facing -Y, origin at the middle"""
    e=empty('flyer'); e.rotation_mode='QUATERNION'; cr=mat('FlyY',(.95,.72,.05),.7); rd=mat('FlyR',(.62,.012,.02),.6); wh=mat('FlyW',(.93,.91,.85),.7)
    mesh('sheet',[(-.105+.21*i/8,.0008*math.sin(i*.8),-.148+.296*j/4) for j in range(5) for i in range(9)],[(j*9+i,j*9+i+1,j*9+10+i,j*9+9+i) for j in range(4) for i in range(8)],cr,True,e); box((-.095,-.0022,.015),(.095,-.0009,.135),rd,'b',0,e)
    for s,p,z,m in(('SHOE',(0,-.0026,.104),.060,wh),('SALE',(0,-.0026,.048),.060,wh),('IN THE CITY',(0,-.0014,-.020),.026,rd),('TODAY',(0,-.0014,-.066),.050,rd),('ONLY!',(0,-.0014,-.116),.050,rd)): t=text(s,p,z,m); t.parent=e
    return e
def city(shoes=None):
    R=random.Random(5); asph=texmat('Asphalt','worn_asphalt',3.0,(1.05,1.02,.98)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.1,1.07,1.02)); kerb=texmat('Kerb','brushed_concrete',2,(1.7,1.6,1.45)); white=mat('Paint',(.74,.73,.68),.7); brick=texmat('Brick','red_brick',2.2,(1.0,.92,.86)); stone=texmat('Stone','brushed_concrete',3.,(2.0,1.8,1.5),bump=.4)
    flat(-60,-30,60,1.9,0,asph); box((-60,1.9,-.1),(60,2.08,.13),kerb,'kerb',.012); box((-60,2.08,-.1),(60,YS+.1,.125),walk)
    for i in range(-12,13): flat(i*3.,-1.75,i*3.+1.6,-1.62,.004,white)
    teal=mat('ShopTeal',(.012,.17,.19),.35); gold=mat('Gold',(1,.80,.40),.35,emit=1.6); gold.cycles.emission_sampling='NONE'; glass=mat('Glass',(.85,.93,.92),.02,Alpha=.07,Specular_IOR_Level=.4); cream=mat('Cream',(.80,.74,.62),.6); inner=mat('Inner',(.72,.62,.48),.8,emit=.45); inner.cycles.emission_sampling='NONE'; wood=mat('Wood',(.28,.14,.06),.4); win=mat('Pane',(.05,.07,.09),.06,Specular_IOR_Level=.9)
    Y=YS; W=5.2; z0=.125
    box((-W,Y+.05,3.55),(W,Y+.5,8.2),brick); box((-W-.1,Y-.18,8.2),(W+.1,Y+.5,8.45),cream); 
    for x in(-3.6,-1.2,1.2,3.6): box((x-.62,Y-.04,4.75),(x+.62,Y+.1,7.1),cream); box((x-.52,Y-.05,4.87),(x+.52,Y-.02,7.0),win); box((x-.03,Y-.07,4.87),(x+.03,Y-.03,7.0),cream); box((x-.52,Y-.07,5.9),(x+.52,Y-.03,5.96),cream); box((x-.72,Y-.14,4.66),(x+.72,Y+.05,4.76),cream)
    box((-W,Y-.22,2.95),(W,Y+.2,3.75),teal,bevel=.02); t=text('SOLE MATES',(-.0,Y-.245,3.42),.56,gold,depth=.03); text('S H O E S',(0,Y-.24,3.06),.17,gold,font='SemiBold')
    for x in(-W+.12,-1.0,1.0,W-.12): box((x-.12,Y-.12,z0),(x+.12,Y+.2,2.95),teal,bevel=.012)
    for a,b in((-W+.24,-1.12),(1.12,W-.24)): box((a,Y-.06,z0),(b,Y+.2,.62),teal,bevel=.01); box((a,Y+.05,.62),(b,Y+.06,2.95),glass)
    box((-.88,Y+.32,z0),(.88,Y+.36,2.95),glass); 
    for x in(-.84,.84): box((x-.05,Y+.30,z0),(x+.05,Y+.40,2.95),wood)
    box((-.88,Y+.30,2.2),(.88,Y+.40,2.3),wood); box((-.88,Y+.30,z0),(.88,Y+.40,.42),wood); tube([(.66,Y+.24,.9),(.66,Y+.24,1.35)],.014,gold,8)
    box((-W,Y+3.4,0),(W,Y+3.5,3.6),inner); box((-W,Y+.3,3.3),(W,Y+3.4,3.4),inner); box((-W,Y+.2,.05),(W,Y+3.4,.13),wood); box((-W,Y+.2,0),(-W+.1,Y+3.4,3.4),inner); box((W-.1,Y+.2,0),(W,Y+3.4,3.4),inner)
    cols=[(.60,.03,.03),(.05,.16,.42),(.78,.74,.66),(.05,.05,.06),(.82,.45,.05),(.10,.36,.20)]; bx=[mat(f'Box{i}',c,.6) for i,c in enumerate(cols)]; it=[]
    for a,b in((-W+.3,-1.2),(1.2,W-.3)):
        for z in(.95,1.45): it.append(((a,Y+.45,z-.03),(b,Y+.95,z),6))
        for x in np.arange(a+.1,b-.35,.40):
            for z in np.arange(.13,2.8,.135): 
                if R.random()<.93: it.append(((x,Y+3.0,z),(x+.33,Y+3.35,z+.125),R.randrange(6)))
    boxes(it,bx+[wood],'goods')
    if shoes:
        for a,b in((-W+.35,-1.3),(1.3,W-.35)):
            for z,dy in((.955,.0),(1.455,.0),(.63,-.15)):
                for x in np.arange(a+.1,b,.36): 
                    k=R.randrange(len(shoes)); o=bpy.data.objects.new('shoe',shoes[k]); link(o); o.location=(x,Y+.70+dy,z); o.rotation_euler=(0,0,R.uniform(-.5,.5)); 
    poster((2.95,Y+.03,1.95))
    # neighbours
    for x0,x1,h,m,s in((-17,-W-.12,9.5,stone,1),(W+.12,18,11,stone,2),(-34,-17,13,brick,3),(18,36,10,brick,4)):
        box((x0,Y,0),(x1,Y+6,h),m); box((x0-.05,Y-.2,h),(x1+.05,Y+6,h+.3),cream); n=int((x1-x0)/2.1); q=(x1-x0)/n
        for i in range(n):
            x=x0+(i+.5)*q
            for z in np.arange(4.4,h-1.6,2.9): box((x-.55,Y-.05,z),(x+.55,Y+.05,z+1.8),cream); box((x-.46,Y-.06,z+.09),(x+.46,Y-.03,z+1.71),win)
            box((x-.85,Y-.04,.5),(x+.85,Y+.02,2.7),win); box((x-.92,Y-.07,2.7),(x+.92,Y+.05,2.82),teal if s%2 else wood)
        box((x0,Y-.12,3.1),(x1,Y+.1,3.7),mat(f'Fascia{s}',cols[s],.4))
    put('street_lamp_01',(-5.9,2.6,.125),0); put('street_lamp_01',(9.0,2.6,.125),0); put('fire_hydrant',(4.75,2.55,.125),160); put('metal_trash_can',(-4.3,3.9,.125)); put('planter_box_01',(-1.75,Y-.42,.125),0,1.); put('planter_box_01',(-3.2,Y-.42,.125),0,1.)
    # the other side of the street, seen in reflections and reverse shots
    box((-40,-17,0),(40,-15,11),stone); it=[]
    for i in range(26):
        x=-39+i*3.1; it.append(((x,-15.05,.4),(x+2.4,-14.95,2.7),0))
        for z in(4.2,7.2): it+=[((x+.4,-15.05,z),(x+1.9,-14.95,z+1.9),0),((x+.3,-15.03,z-.12),(x+2.0,-14.9,z),1)]
    boxes(it,[win,cream],'opposite'); box((-40,-15,-.1),(40,-12.4,.125),walk)
