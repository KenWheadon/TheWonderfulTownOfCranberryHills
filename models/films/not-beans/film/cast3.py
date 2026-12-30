"""cast3.py : the two people of Not Beans who are not zebras. Barb, who runs checkout 1, and the Bean Can Woman, who has seen no beans."""
import bpy, math, numpy as np
from mathutils import Vector as V, Matrix
import base, market as M
from base import mat, link, lathe, mesh, empty
pi=math.pi
def barb():
    import noise as NO, folk as FO, people as Q
    h=NO.man('african',.55,'average','skin_middleage_african_female.jpg','hair_rehmanpolanski_hair_bun_brown','outfit_female_casualsuit02',(.03,.27,.15),'eyes_brown.png','eyebrows_eyebrow004',{'head/head-round':.4,'mouth/mouth-scale-horiz-incr':.25},{},fem=True); FO.grey_hair(h,(.012,.010,.010),(.20,.19,.18),.6)
    f=h.sk['f'] if isinstance(h.sk,dict) and 'f' in h.sk else -.1; return h
LX,LY,LZ=.092,-.168,1.262      # where her name tag sits, found on the finished dress
def badge(h):
    """BARB, in white on black, on her chest"""
    b=h.rig.data.bones['Spine2'].head_local; ob=h.parts.get(h.gn) or next(o for n,o in h.parts.items() if 'outfit' in n); me=ob.data; P=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); z=b.z+.10; k=(abs(P[:,0]-.085)<.03)&(abs(P[:,2]-z)<.03); y=float(P[k,1].min()) if k.any() else -.15
    def draw(im,d): W,H=im.size; d.rounded_rectangle((0,0,W-1,H-1),20,fill=(245,243,236)); d.rectangle((0,0,W,34),fill=(200,24,28)); M.mid(d,(W/2,H*.60),'BARB',M.F(96),(18,18,20))
    o=M.board('badge',.082,.036,M.imat('Badge',M.picture('badge_barb',360,160,draw),.35)); o.location=(.085,y-.006,z); o.rotation_euler=(math.radians(-12),0,math.radians(14)); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.002; bpy.context.view_layer.update(); return o
def beanlabel(im,d):
    W,H=im.size; d.rectangle((0,0,W,H),fill=(242,178,40)); d.rectangle((0,0,W,70),fill=(176,28,20)); d.rectangle((0,H-70,W,H),fill=(176,28,20))
    for c in(W/6,W/2,W*5/6):
        M.mid(d,(c,150),'PLAIN & HONEST',M.F(50,'Bold'),(110,30,16)); M.mid(d,(c,285),'BEANS',M.F(148),(176,28,20)); d.ellipse((c-150,390,c+150,560),fill=(250,232,190),outline=(176,28,20),width=8); r=np.random.default_rng(3)
        for i in range(26): a=r.uniform(0,6.28); q=r.uniform(0,.8)**.5; x,y=c+118*q*math.cos(a),475+62*q*math.sin(a); d.ellipse((x-19,y-11,x+19,y+11),fill=(188,78,30),outline=(110,40,14),width=3)
RC=.335; HC=.84
def beanmat(i=0): return mat(f'BeanM{i}',((.50,.17,.045),(.60,.23,.07),(.42,.12,.035))[i],.28,Coat_Weight=.5)
def bean_mesh(i):
    me=bpy.data.meshes.get(f'bean{i}')
    if me: return me
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1); o=bpy.context.object; me=o.data; me.name=f'bean{i}'
    for v in me.vertices: x,y,z=v.co; v.co=(.024*x,.0145*y+.007*(x*x-.4),.0135*z)
    me.shade_smooth(); me.materials.append(beanmat(i)); bpy.data.objects.remove(o); return me
def beans(P,parent=None,seed=1):
    r=np.random.default_rng(seed); L=[]
    for p in P: o=link(bpy.data.objects.new('bn',bean_mesh(int(r.integers(3))))); o.location=p; o.rotation_euler=tuple(r.uniform(-.8,.8,2))+(r.uniform(0,6.28),); o.parent=parent; L.append(o)
    return L
def beancan():
    """the lower half of her: a can of beans, 84 cm high, open at the top"""
    e=empty('bcan'); tin=mat('BTin',(.66,.66,.67),.22,1.); r=RC; pr=[(0,.012),(r-.02,.012),(r-.012,0),(r+.006,0),(r+.007,.016),(r-.001,.022)]+[(r-.006*(.5-.5*math.cos(2*pi*i/8)),.03+.07*i/16) for i in range(17)]+[(r-.002,.105),(r-.002,HC-.105)]+[(r-.006*(.5-.5*math.cos(2*pi*i/8)),HC-.10+.07*i/16) for i in range(17)]+[(r+.007,HC-.016),(r+.006,HC),(r-.007,HC),(r-.009,HC-.02),(r-.009,.5)]
    lathe(pr,tin,72,'bc',e,False); n=72; vs=[];fs=[]
    for i in range(n+1): q=2*pi*i/n; vs+=[((r+.002)*math.sin(q),-(r+.002)*math.cos(q),.112),((r+.002)*math.sin(q),-(r+.002)*math.cos(q),HC-.112)]
    for i in range(n): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    me=bpy.data.meshes.new('bl'); me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for l in me.loops: i,j=divmod(l.vertex_index,2); uv.data[l.index].uv=((i/n+.5)%1. if i<n or True else 0,j)
    for p in me.polygons:       # the seam is at her back
        U=[uv.data[k].uv for k in p.loop_indices]
        if max(u.x for u in U)-min(u.x for u in U)>.5:
            for u in U: u.x+=1. if u.x<.5 else 0
    me.shade_smooth(); me.materials.append(M.imat('BLab',M.picture('beanlady_label',1800,640,beanlabel),.38,coat=.25)); me.materials[0].node_tree.nodes['Image Texture'].extension='REPEAT'; link(bpy.data.objects.new('bl',me)).parent=e
    sc=mat('Sauce',(.42,.075,.015),.16,Coat_Weight=.6); lathe([(0,HC-.045),(r-.010,HC-.045)],sc,48,'sauce',e); g=np.random.default_rng(1); P=[]
    for i in range(300): a=g.uniform(0,6.283); q=g.uniform(.13,r-.028); P.append((q*math.cos(a),q*math.sin(a),HC-.040+.030*g.uniform(0,1)+.02*(1-(q-.13)/.18)))
    beans(P,e,2)
    for a,L in((-1.35,.20),(-1.85,.11),(-.6,.15),(.3,.08),(2.2,.13),(3.0,.21),(-2.55,.12)):
        q=[(r-.012,HC-.03),(r,HC+.006),(r+.011,HC-.002),(r+.009,HC-.04),(r+.006,HC-.10),(r+.006,HC-L)]; base.tube([(u*math.cos(a),u*math.sin(a),z) for u,z in q],[.010,.011,.012,.010,.008,.013],sc,10,parent=e)
    return e
def beanlady():
    """her upper half. Everything of her below the hips is inside the can"""
    import noise as NO, folk as FO
    h=NO.man('caucasian',.45,'average','skin_middleage_caucasian_female.jpg','hair_toigo_blunt_bob_with_bangs','outfit_mindfront_kimono',(.86,.84,.80),'eyes_green.png','eyebrows_eyebrow001',{'nose/nose-scale-depth-decr':.2},{'mouth-corner-puller':.1},fem=True); FO.grey_hair(h,(.30,.075,.022),(.42,.12,.04),.5)
    zc=h.rig.data.bones['Hips'].head_local.z; h.hipz=zc
    for n,o in h.parts.items():
        ix=[v.index for v in o.data.vertices if v.co.z<zc-.03]
        if not ix: continue
        if len(ix)==len(o.data.vertices): o.hide_render=True; continue
        g=o.vertex_groups.new(name='low'); g.add(ix,1,'REPLACE'); m=o.modifiers.new('low','MASK'); m.vertex_group='low'; m.invert_vertex_group=True; o.modifiers.move(len(o.modifiers)-1,0)
    return h
def showercap(h):
    """her yellow shower cap, in head rest space"""
    ey=h.eye; z=ey.z+.050; n=96; m=30; P=[]; rx,ry=.090,.108; cy=ey.y+.085; mt=mat('CapY',(.93,.66,.10),.50,Coat_Weight=.15)
    for j in range(m):
        u=j/(m-1)
        for i in range(n):
            a=2*pi*i/n; pu=.5+.5*math.cos(30*a+2*math.sin(3*a))
            if u<.12: q=1.0+.20*(1-u/.12)*(.6+.8*pu); zz=z-.034*(1-u/.12)
            else: w=(u-.12)/.88; q=(math.cos(w*pi/2)**.75+.46*math.sin(min(pi,w*pi*1.15))**.8*(1-.45*w)) if w<1 else 0; q*=1-.075*pu*max(0,1-w*1.25)*min(1,w*8); zz=z+.155*math.sin(w*pi/2)**1.0+.004*math.sin(5*a+9*w)*math.sin(w*3.1)
            P.append((q*(rx+.008)*math.sin(a),cy+q*(ry+.008)*math.cos(a),zz))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)]; return mesh('cap',P,F,mt)
def scangun():
    """the scanner she holds. Origin in the hand, beam along -Y"""
    e=empty('gun'); k=mat('GunK',(.10,.10,.11),.4); y=mat('GunY',(.95,.72,.05),.4); r=mat('GunR',(1,.02,.01),.3,emit=9.); r.cycles.emission_sampling='NONE'
    base.boxes([((-.019,-.020,-.075),(.019,.024,.055),0),((-.031,-.115,.050),(.031,.055,.105),1),((-.036,-.128,.046),(.036,-.112,.110),0)],[k,y],'gunb',.010,e); base.box((-.026,-.131,.064),(.026,-.127,.092),r,'gunr',0,e); return e
def pricegun():
    e=empty('pgun'); k=mat('GunK',(.10,.10,.11),.4); b=mat('PgB',(.05,.25,.70),.35); base.boxes([((-.018,-.02,-.10),(.018,.03,.04),1),((-.034,-.17,.035),(.034,.09,.115),1),((-.030,-.20,.030),(.030,-.165,.075),0)],[k,b],'pg',.012,e); lathe([(0,-.03),(.045,-.03),(.045,.03),(0,.03)],mat('PgR',(.92,.92,.90),.5),28,'roll',e).rotation_euler=(0,pi/2,0); e.children[-1].location=(0,.02,.15); return e
