"""The Rug Exchange, its ticker, the road with a real hole in it, rugs, snack bags and Cheetos."""
import bpy,bmesh,math,random,os
import numpy as np
from mathutils import Vector,Matrix,noise
from setpieces import *
GEN=os.path.dirname(os.path.abspath(__file__))+'/gen/'
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fnt=lambda n,w='ExtraBold':ImageFont.truetype(FONT%w,n)
HOLE=(-1.0,0.0); HR=.30; YC=2.9; YF=6.0
def rug_png(seed,cols,name,w=1200,h=760):
    p=GEN+name+'.png'
    if os.path.exists(p): return p
    r=random.Random(seed); a,b,c,d=cols; im=Image.new('RGB',(w//2,h//2),a); D=ImageDraw.Draw(im); W,H=w//2,h//2
    for k,(m,co) in enumerate([(0,b),(10,c),(15,a),(20,b),(52,c),(57,d),(61,a)]): D.rectangle((m,m,W-m,H-m),fill=co)
    dia=lambda x,y,s,co,q=1:D.polygon([(x,y-s*q),(x+s,y),(x,y+s*q),(x-s,y)],fill=co)
    for i in range(0,60):   # border motifs
        x=36+i*(W-72)/ (59); 
        for y in(36,H-36): dia(x,y,7 if i%2 else 11,c if i%2 else d); dia(x,y,3,a)
    for i in range(1,28):
        y=36+i*(H-72)/28
        for x in(36,W-36): dia(x,y,7 if i%2 else 11,c if i%2 else d); dia(x,y,3,a)
    L=[(r.uniform(.12,.48),r.uniform(.05,.46),r.uniform(3,9),r.choice([b,c,d])) for _ in range(85)]
    for fx,fy,s,co in L:
        for sx in(-1,1):
            for sy in(-1,1): x=W/2+sx*fx*(W-140); y=H/2+sy*fy*(H-140); dia(x,y,s,co,1.3); dia(x,y,s*.4,a); D.line((x-s*1.8,y,x+s*1.8,y),fill=co)
    for s,co in((140,b),(128,c),(120,d),(98,a),(84,b),(60,c),(48,d),(30,a),(16,c)): dia(W/2,H/2,s,co,.86)
    for q in(-1,1): dia(W/2+q*165,H/2,26,c); dia(W/2+q*165,H/2,16,b); dia(W/2+q*165,H/2,7,d)
    im=im.resize((w,h),Image.NEAREST); n=np.random.default_rng(seed); A=np.asarray(im,np.float32); g=n.normal(0,1,(h,w)); g=np.asarray(Image.fromarray(((g-g.min())/(g.max()-g.min())*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255; ab=1+.10*np.sin(np.arange(h)*.21+2*np.sin(np.arange(h)*.013))[:,None]
    Image.fromarray(np.clip(A*(ab*(.72+.56*g))[...,None],0,255).astype(np.uint8)).save(p); return p
PERSIAN=((122,18,22),(20,30,66),(206,172,112),(196,92,34)); TEAL=((18,74,78),(120,26,30),(214,190,140),(222,140,40)); CREAM=((196,170,122),(110,36,28),(30,44,72),(168,90,40)); PLUM=((70,22,58),(196,150,60),(222,200,160),(30,70,80))
def rug_mat(name,cols,seed):
    m=mat('Rug_'+name,(1,1,1),.95,Sheen_Weight=.05,Specular_IOR_Level=.15); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(rug_png(seed,cols,'rug_'+name),check_existing=True); L.new(i.outputs[0],p.inputs['Base Color'])
    c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=260; L.new(c.outputs['UV'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6; b.inputs['Distance'].default_value=.004; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return m
RW,RD,NX,NY=1.55,1.0,62,40
class Rug:
    """a rug that can be dragged into a hole; shape keys, one per frame"""
    def __init__(s,cx,cy):
        s.c=(cx,cy); th=.012; s.uv=[(i/NX,j/NY) for i in range(NX+1) for j in range(NY+1)]; q=lambda i,j:i*(NY+1)+j; F=[(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(NX) for j in range(NY)]
        me=bpy.data.meshes.new('rug'); me.from_pydata(s.at(0).tolist(),[],F); u=me.uv_layers.new()
        for l,lp in zip(u.data,me.loops): l.uv=s.uv[lp.vertex_index]
        me.shade_smooth(); me.materials.append(rug_mat('persian',PERSIAN,7)); s.ob=link(bpy.data.objects.new('Rug',me)); so=s.ob.modifiers.new('s','SOLIDIFY'); so.thickness=th; so.offset=1
        # fringe
        r=random.Random(1); V=[];f=[]; s.fr=[]
        for k in range(150):
            for e in(0,1):
                y=(k+.5)/150; b=len(V); L=r.uniform(.045,.06); dy=r.gauss(0,.008); sx=-1 if e==0 else 1; s.fr.append((e,y,L*sx,dy))
        me=bpy.data.meshes.new('fringe'); me.from_pydata(s.fringe(0).tolist(),[],[(4*k,4*k+1,4*k+2,4*k+3) for k in range(len(s.fr))]); me.materials.append(mat('Fringe',(.72,.62,.44),.9)); s.fo=link(bpy.data.objects.new('Fringe',me))
    def warp(s,x,y,pull):
        """x,y in world metres on the ground; pull is how far the rug has been dragged towards the hole"""
        x=np.asarray(x,float).copy(); y=np.asarray(y,float).copy(); z=np.full_like(x,.004); z+=.003*np.sin(x*9+y*4)*np.sin(y*11)+.003
        if pull>0:
            x0=x.copy(); x=x-pull; rim=HOLE[0]+HR*.55; d=x-rim; near=np.clip(1-d/.55,0,1); sq=near**2*(3-2*near); w=1-sq*.70*min(1,pull/.35); y0=y; y=HOLE[1]+(y-HOLE[1])*w; amp=min(1,pull/.5)
            z+=amp*(.028*(1-w)*np.abs(np.sin(y0*21+1)))*1.6+amp*.035*np.maximum(0,np.sin(x0*8.5+pull*6))*np.exp(-np.maximum(d,0)*1.2); dn=np.maximum(0,-d); z=np.where(d<0,.05-dn-.04*np.exp(-dn*20),z+.045*near); x=np.where(d<0,rim-.10*(1-np.exp(-dn*6)),x); y=np.where(d<0,HOLE[1]+(y-HOLE[1])*(.85),y)
        return np.stack([x,y,z],-1)
    def at(s,pull):
        U=np.array(s.uv); return s.warp(s.c[0]+(U[:,0]-.5)*RW,s.c[1]+(U[:,1]-.5)*RD,pull)
    def fringe(s,pull):
        o=[]; w=.0022
        for e,y,L,dy in s.fr:
            x=s.c[0]+(e-.5)*RW; Y=s.c[1]+(y-.5)*RD; o+=[(x,Y-w),(x,Y+w),(x+L,Y+dy+w),(x+L,Y+dy-w)]
        o=np.array(o); v=s.warp(o[:,0],o[:,1],pull); v[:,2]+=.004; return v
def baked(ob,fr,fn):
    """one shape key per frame, so motion blur works on hand-computed meshes"""
    ob.shape_key_add(name='Basis'); 
    for f in fr:
        k=ob.shape_key_add(name=f'f{f}'); k.data.foreach_set('co',np.asarray(fn(f),np.float32).ravel())
        for g,v in((f-1,0),(f,1),(f+1,0)): k.value=v; k.keyframe_insert('value',frame=g)
    linear(ob.data.shape_keys)
def linear(idb):
    a=idb.animation_data and idb.animation_data.action
    if not a: return
    for l in a.layers:
        for st in l.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
UP,DN='▲','▼'
TICK={'a':[('PERSIAN','0.00',DN,'PULLED'),('SHAG','0.00',DN,'PULLED'),('BATH MAT','0.00',DN,'PULLED'),('DOORMAT','0.00',DN,'PULLED'),('BERBER','0.00',DN,'PULLED')],
 'b':[('TATAMI','88.00',UP,'+400%'),('PERSIAN','0.00',DN,'PULLED'),('TATAMI','96.50',UP,'+438%'),('SHAG','0.00',DN,'PULLED')],
 'd':[('ALL RUGS','0.00',DN,'PULLED'),('EVERY RUG','0.00',DN,'PULLED')],
 'c':[('CHEETO','99.99',UP,'+999%'),('RUGS','0.00',DN,'PULLED')]}
def ticker_png(k):
    p=GEN+f'ticker_{k}.png'
    if os.path.exists(p): return p
    f=fnt(15,'Bold'); C=8; H=18; im=Image.new('RGB',(2400,H),(0,0,0)); d=ImageDraw.Draw(im); d.fontmode='1'; x=6
    for n,v,a,c in TICK[k]:
        hot=(60,255,70) if a==UP else (255,30,15)
        for s,co in((n,(255,150,20)),(v,(255,220,120)),(a,hot),(c,hot)):
            if s==DN: d.polygon([(x,6),(x+8,6),(x+4,12)],fill=co); x+=11
            elif s==UP: d.polygon([(x,12),(x+8,12),(x+4,6)],fill=co); x+=11
            else: d.text((x,0),s,font=f,fill=co); x+=int(d.textlength(s,font=f))+6
        x+=16
    im=im.crop((0,0,x,H)); A=np.asarray(im,np.float32); B=np.repeat(np.repeat(A,C,0),C,1); g=np.arange(C)-C/2+.5; m=(g[:,None]**2+g[None]**2)<9.5; B=B*np.tile(m,(H,x))[...,None]+np.array([9,7,6])*np.tile(m,(H,x))[...,None]*(B.max(-1,keepdims=True)<20); Image.fromarray(np.clip(B,0,255).astype(np.uint8)).save(p); return p
TK='a'
def ticker(x0,x1,z0,z1,y,fps,fr,t0,speed=1.1):
    im=bpy.data.images.load(ticker_png(TK),check_existing=True); asp=im.size[0]/im.size[1]; w=(x1-x0)/((z1-z0)*asp); me=bpy.data.meshes.new('tick'); me.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for l,c in zip(u.data,((0,0),(w,0),(w,1),(0,1))): l.uv=c
    m=mat('Ticker',(0,0,0),.3); t=m.node_tree; N,L=t.nodes,t.links; i=N.new('ShaderNodeTexImage'); i.image=im; mp=N.new('ShaderNodeMapping'); c=N.new('ShaderNodeTexCoord'); L.new(c.outputs['UV'],mp.inputs[0]); L.new(mp.outputs[0],i.inputs[0]); p=N['Principled BSDF']; L.new(i.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=5.5; m.cycles.emission_sampling='NONE'; me.materials.append(m); link(bpy.data.objects.new('tick',me))
    for f in(fr[0],fr[-1]+1): mp.inputs['Location'].default_value[0]=(t0+(f-1)/fps)*speed/((z1-z0)*asp); mp.inputs['Location'].keyframe_insert('default_value',index=0,frame=f)
    linear(t)
def street(fps,fr,t0=0):
    asph=texmat('Asphalt','worn_asphalt',3.0,(1.0,.97,.94)); walk=texmat('Walk','concrete_pavement_02',2.4,(1.05,1.02,.98)); dark=mat('Shaft',(.018,.016,.014),.9); white=mat('Paint',(.70,.69,.64),.7)
    n=64; V=[];F=[]; rs=(HR+.02,.6,1.5,2.85,30)
    for r in rs: V+=[(HOLE[0]+r*math.cos(6.28318*k/n),HOLE[1]+r*math.sin(6.28318*k/n),0) for k in range(n)]
    V=[(x,min(y,YC) if i<n*4 else y,z) for i,(x,y,z) in enumerate(V)]
    F=[(a*n+k,(a+1)*n+k,(a+1)*n+(k+1)%n,a*n+(k+1)%n) for a in range(len(rs)-1) for k in range(n)]; me=bpy.data.meshes.new('road'); me.from_pydata(V,[],F); me.materials.append(asph); link(bpy.data.objects.new('road',me))
    V=[(HOLE[0]+(HR+.02)*math.cos(6.28318*k/n),HOLE[1]+(HR+.02)*math.sin(6.28318*k/n),z) for z in(.0,-4) for k in range(n)]; me=bpy.data.meshes.new('shaft'); me.from_pydata(V,[],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]); me.materials.append(dark); link(bpy.data.objects.new('shaft',me))
    box((-40,YC,-.05),(40,YC+.18,.14),texmat('Kerb','brushed_concrete',2,(1.7,1.6,1.45)),bevel=.015); box((-40,YC+.18,-.05),(40,40,.135),walk)
    for x in range(-12,13,1): 
        if x%3!=2: me=bpy.data.meshes.new('line'); me.from_pydata([(x*1.2-.55,-3.25,.003),(x*1.2+.55,-3.25,.003),(x*1.2+.55,-3.12,.003),(x*1.2-.55,-3.12,.003)],[],[(0,1,2,3)]); me.materials.append(white); link(bpy.data.objects.new('line',me))
    # ---- the shop
    brick=texmat('Brick','red_brick',2.2,(.95,.88,.84)); trim=mat('Trim',(.045,.05,.055),.35,.5); wine=mat('Wine',(.20,.018,.03),.4); gold=mat('Gold',(1,.78,.36),.35,emit=1.4); gold.cycles.emission_sampling='NONE'; glass=mat('Glass',(.85,.93,.92),.02,Alpha=.05,Specular_IOR_Level=.3); wood=mat('Wood',(.16,.07,.035),.4); inner=mat('Inner',(.50,.42,.32),.8,emit=.35); inner.cycles.emission_sampling='NONE'
    Y=YF; W=8.2; H=6.6; z0=.135
    box((-W,Y,3.5),(W,Y+.4,H),brick); box((-W,Y,z0),(-6.3,Y+.4,3.5),brick); box((6.3,Y,z0),(W,Y+.4,3.5),brick); box((-W-.1,Y-.15,H),(W+.1,Y+.5,H+.22),trim)
    box((-6.3,Y-.05,z0),(-1.0,Y+.3,.65),wood); box((1.0,Y-.05,z0),(6.3,Y+.3,.65),wood); box((-6.4,Y-.10,3.32),(6.4,Y+.3,3.52),wood)
    box((-4.7,Y-.28,4.62),(4.7,Y+.05,6.05),wine,bevel=.03); text('RUG EXCHANGE',(0,Y-.32,5.45),.92,gold,depth=.03); text('PERSIAN  ·  SHAG  ·  BERBER  ·  ALL SALES FINAL',(0,Y-.31,4.84),.20,gold,font='SemiBold')
    box((-6.3,Y-.30,3.62),(6.3,Y+.05,4.46),trim,bevel=.02); ticker(-6.18,6.18,3.72,4.36,Y-.305,fps,fr,t0)
    for a,b in((-6.3,-1.0),(1.0,6.3)):
        box((a,Y+.12,.65),(b,Y+.13,3.32),glass)
        for x in(a+.03,(a+b)/2,b-.03): box((x-.04,Y+.02,.65),(x+.04,Y+.2,3.32),wood)
    box((-.98,Y+.25,z0),(.98,Y+.3,3.32),glass)
    for x in(-.95,0,.95): box((x-.045,Y+.2,z0),(x+.045,Y+.32,3.32),wood)
    box((-1,Y+.2,2.55),(1,Y+.32,2.65),wood)
    box((-6.4,Y+3.2,0),(6.4,Y+3.3,3.6),inner); box((-6.4,Y+.4,3.45),(6.4,Y+3.3,3.5),inner); box((-6.4,Y+.3,.05),(6.4,Y+3.3,.13),wood)
    ms=[rug_mat('teal',TEAL,3),rug_mat('cream',CREAM,5),rug_mat('plum',PLUM,9),rug_mat('persian',PERSIAN,7)]; r=random.Random(3)
    def hang(x,w,z1,z0_,y,m):
        nx=14; me=bpy.data.meshes.new('hang'); V=[(x-w/2+w*i/nx,y+.02*math.sin(i*1.4+x),z) for i in range(nx+1) for z in(z0_,z1)]; me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)]); u=me.uv_layers.new()
        for l,lp in zip(u.data,me.loops): i,j=divmod(lp.vertex_index,2); l.uv=(j,i/nx)
        me.shade_smooth(); me.materials.append(m); link(bpy.data.objects.new('hang',me))
    for k,x in enumerate((-5.65,-4.35,-3.0,-1.7,1.7,3.0,4.35,5.65)): hang(x,1.02,3.1,1.0+.2*(k%2),Y+.55,ms[k%4])
    for sx in(-1,1):  # rolled rugs on the pavement
        for k in range(4):
            bpy.ops.mesh.primitive_cylinder_add(radius=.115,depth=1.75,vertices=28,location=(sx*(1.45+k*.27),Y-.34+.03*k,z0+.84),rotation=(math.radians(-8),math.radians(r.uniform(-4,4)),r.uniform(0,3))); o=bpy.context.object; o.data.materials.append(ms[(k+(sx>0))%4]); o.data.shade_smooth()
    sale=mat('Sale',(.93,.90,.80),.7); ink=mat('Ink',(.55,.02,.02),.6)
    for x,s1,s2 in((-3.68,'EVERYTHING','MUST GO'),(3.68,'RUGS','GOING DOWN')): box((x-.52,Y+.08,1.9),(x+.52,Y+.105,2.62),sale); text(s1,(x,Y+.075,2.42),.145 if len(s1)>6 else .22,ink); text(s2,(x,Y+.075,2.10),.17 if len(s2)<9 else .145,ink)
    # ---- street furniture
    imported(DL+'fire_hydrant/fire_hydrant.gltf',(3.6,3.45,.135),160); imported(DL+'street_lamp_01/street_lamp_01.gltf',(-6.9,3.6,.135),0); imported(DL+'metal_trash_can/metal_trash_can.gltf',(4.6,5.3,.135)); 
    e,n_=imported(DL+'trashbag/trashbag.gltf',(5.5,5.2,.135),30); imported(DL+'utility_box_01/utility_box_01.gltf',(-7.4,5.4,.135),0)

# ---------- snacks
def bag_png():
    p=GEN+'bag.png'
    if os.path.exists(p): return p
    w,h=700,960; y,x=np.mgrid[0:h,0:w].astype(np.float32); g=y/h; A=np.stack([235-20*g,95-62*g,18+4*g],-1); s=np.sin((x*.9+y*1.6)*.011); A+=np.stack([18*s,14*s,2*s],-1); im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,46),fill=(196,40,14)); d.rectangle((0,h-46,w,h),fill=(150,24,12))
    lay=Image.new('RGBA',(w,300),(0,0,0,0)); l=ImageDraw.Draw(lay); l.rounded_rectangle((26,48,w-26,250),44,fill=(60,16,70,255)); l.rounded_rectangle((38,60,w-38,238),36,fill=(255,206,44,255)); l.text((w/2,150),'CHEETOS',font=fnt(122,'Black'),fill=(190,24,18,255),anchor='mm'); lay=lay.rotate(7,Image.BICUBIC); im.paste(lay,(0,140),lay)
    d.text((w/2,470),'CRUNCHY  ·  CHEESY',font=fnt(38,'Bold'),fill=(255,240,200),anchor='mm'); r=random.Random(4)
    for k in range(26):
        cx,cy,a=r.uniform(90,w-90),r.uniform(570,870),r.uniform(0,3.14); L=r.uniform(40,80)
        for q in range(14): u=q/13-.5; px=cx+math.cos(a)*L*2*u-math.sin(a)*30*u*u; py=cy+math.sin(a)*L*2*u+math.cos(a)*30*u*u; R=17+r.uniform(-4,4); d.ellipse((px-R,py-R,px+R,py+R),fill=(int(238-30*r.random()),int(120+25*r.random()),10))
    im.save(p); return p
_c={}
def bag_mesh(full=1.,opened=True):
    BW,BH=.105,.145; nx,ny=26,34; V=[];F=[];UV=[]; r=random.Random(9)
    for sd in(1,-1):
        for j in range(ny+1):
            for i in range(nx+1):
                u=i/nx*2-1; v=j/ny*2-1; prof=(max(0,1-abs(u)**2.6)**.75)*(max(0,1-abs(v)**(3.2 if v<0 or not opened else 7))**.7); w=1-.07*prof; dent=.010*noise.noise(Vector((u*2.6,v*3.2,sd*3)))+.004*noise.noise(Vector((u*9,v*3,sd*5))); t=(.040*full*prof+dent*(.35+prof)*(1 if prof>.02 else 0)); 
                if opened and v>.6: t+=.012*(v-.6)/.4*max(0,1-u*u)
                V.append((u*BW*w,-sd*max(t,.0012)*1.0,v*BH-(.012*prof if v>0 else 0))); UV.append(((u+1)/2 if sd>0 else 1-(u+1)/2,(v+1)/2))
        b=0 if sd>0 else (nx+1)*(ny+1)
        for j in range(ny):
            for i in range(nx): q=(b+j*(nx+1)+i,b+j*(nx+1)+i+1,b+(j+1)*(nx+1)+i+1,b+(j+1)*(nx+1)+i); F.append(q if sd>0 else q[::-1])
    me=bpy.data.meshes.new('bag'); me.from_pydata(V,[],F); u=me.uv_layers.new()
    for l,lp in zip(u.data,me.loops): l.uv=UV[lp.vertex_index]
    me.shade_smooth(); m=bpy.data.materials.get('Bag')
    if not m: m=mat('Bag',(1,1,1),.24,.25,Coat_Weight=.5); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(bag_png(),check_existing=True); t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    me.materials.append(m); return me
def puff_mesh(seed=0):
    r=random.Random(seed); L=r.uniform(.045,.07); R=.0068; T=22; S=10; V=[]; bend=r.uniform(.004,.014)
    for k in range(T):
        u=k/(T-1); e=math.sin(math.pi*min(max(u,.03),.97))**.35
        for j in range(S): a=6.2832*j/S; n=1+.42*noise.noise(Vector((math.cos(a)*1.6+seed*7,math.sin(a)*1.6,u*9))); V.append(((u-.5)*L,R*e*n*math.cos(a)+bend*math.sin(math.pi*u),R*e*n*math.sin(a)))
    F=[(k*S+j,k*S+(j+1)%S,(k+1)*S+(j+1)%S,(k+1)*S+j) for k in range(T-1) for j in range(S)]+[tuple(range(S))[::-1],tuple((T-1)*S+j for j in range(S))]; me=bpy.data.meshes.new('puff'); me.from_pydata(V,[],F); me.shade_smooth(); m=bpy.data.materials.get('Puff')
    if not m:
        m=mat('Puff',(.90,.30,.012),.85,Subsurface_Weight=.15); t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=700; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],n.inputs[0]); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.0015; t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    me.materials.append(m); return me
def litter(nbags,seed=2,mat=True,runner=False):
    """empty bags and dropped Cheetos, clear of the tatami, the hole and the long rug"""
    r=random.Random(seed); fl=bag_mesh(.16,False); spots=[(1.95,-.35),(.95,.75),(2.15,.45),(2.3,-.85),(1.35,1.0),(-.35,.95),(.85,-.55),(2.65,.1),(-1.75,-.5),(1.05,-2.0),(2.0,-2.2),(-.5,-2.1)]
    ok=lambda x,y,m:not(-.45-m<x<.62+m and -1.05-m<y<.4+m) and not(runner and -1.68-m<y<-1.02+m) and (x+1)**2+y*y>(.36+m)**2
    for x,y in spots[:nbags]:
        a=(r.uniform(-7,7),r.uniform(-.08,.08),r.uniform(0,6.28))
        if ok(x,y,.13): o=link(bpy.data.objects.new('empty',fl)); o.location=(x,y,.022); o.rotation_euler=(math.radians(-90+a[0]),a[1],a[2])
    ps=[puff_mesh(k) for k in range(5)]
    for k in range(20+nbags*5):
        a=r.uniform(0,6.28); d=r.uniform(.35,1.5); q=(r.uniform(0,6),0,r.uniform(0,6)); x,y=1.35+d*math.cos(a),d*.9*math.sin(a)-.2
        if ok(x,y,.03): o=link(bpy.data.objects.new('crumb',ps[k%5])); o.location=(x,y,.009); o.rotation_euler=q
