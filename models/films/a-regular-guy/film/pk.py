"""The kitchen the regular guy visits, and the pickles. Metres; floor z=0, the back wall at y=D, open towards the camera (-Y)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, mortgage as PL, lrset as LR
from base import mat, link, box, boxes, lathe, tube, mesh, empty
from setpieces import text
V=Vector; pi=math.pi; T=Matrix.Translation; RO=Matrix.Rotation
W,D,H=2.2,1.9,2.62; SINK=V((-.34,1.50,.92)); BX,BY=.33,.25; DOOR=(1.00,1.84,2.08); FR=(-2.17,-1.40,1.16); TB=V((.18,-.10,.76))
def clear_mix(name,col,k,rough=.05):
    """see-through without noise: mostly transparent, a shine on top. k = how much of the colour stays"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*col,1); g=N.new('ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value=(*col,1); g.inputs['Roughness'].default_value=rough; g.inputs['Coat Weight'].default_value=1.; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=k; mr.inputs[4].default_value=min(1,k+.55); L.new(lw.outputs['Facing'],mr.inputs[0]); mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); return m
def gherkin(seed=0,L=.115,R=.0185,bitten=0.):
    """a whole pickle, warts and all. Middle at the origin, along Z"""
    r=np.random.default_rng(seed); n,m=34,22; b=r.uniform(.006,.016); P=[]; u=np.linspace(0,1-bitten,n)
    for i,x in enumerate(u):
        rr=R*(max(0,1-abs(2*x-1)**3.2))**.5*(1+.05*math.sin(x*9+seed)) if not(bitten and i==n-1) else 0
        for j in range(m): a=2*pi*j/m; w=1+.035*math.cos(a*6)+(.11*max(0,math.sin(x*41+seed+j*1.7)*math.cos(a*5+i*.9))**3); P.append((rr*w*math.cos(a)+b*math.sin(pi*x)-b*.6,rr*w*math.sin(a),L*(x-.5)))
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    return mesh('gherkin',P,F,mat('Gherkin',(.125,.215,.022),.22,Coat_Weight=.8,Subsurface_Weight=.15,Subsurface_Scale=.01))
JR,JH=.088,.235
def jar(n=9,brine=1.,lid=True,bill=False,label=True,seed=1,big=1.):
    """a very large jar of pickles. Origin under its bottom; label to -Y. children: lid"""
    e=empty('jar'); e.rotation_mode='QUATERNION'; g=clear_mix('JarG',(.90,.97,.92),.05); o=lathe([(0,.0),(JR-.008,0),(JR,.010),(JR,JH-.045),(JR-.012,JH-.020),(JR-.018,JH-.012),(JR-.018,JH)],g,48,'glass',e,cap=False)
    if brine: o=lathe([(0,.006),(JR-.008,.006),(JR-.006,.012),(JR-.006,(JH-.055)*brine),(0,(JH-.055)*brine)],clear_mix('Brine',(.62,.74,.20),.10),40,'brine',e,cap=False)
    r=random.Random(seed)
    for i in range(n):
        a=2*pi*i/max(1,n-2); q=gherkin(seed*10+i,.150 if i<n-2 else .13,.0205); q.parent=e; q.scale=(big,)*3; d=.056 if i<n-2 else .016; q.location=(d*math.cos(a),d*math.sin(a),.094*big**.5+r.uniform(-.006,.006)); q.rotation_euler=(r.uniform(-.10,.10),r.uniform(-.10,.10),a+1.57)
    if label:
        w=mat('LblW',(.95,.92,.80),.6); k=mat('LblG',(.055,.22,.045),.6); hw=1.08; z0,z1=.055,.150; m=28; P=[((JR+.0012)*math.sin(-hw+2*hw*i/m),-(JR+.0012)*math.cos(-hw+2*hw*i/m),z) for z in(z0,z0+.010,z1-.010,z1) for i in range(m+1)]; M=m+1
        me=mesh('label',P,[(j*M+i,j*M+i+1,(j+1)*M+i+1,(j+1)*M+i) for j in range(3) for i in range(m)],w,True,e); me.data.materials.append(k)
        for q in me.data.polygons: q.material_index=0 if m<=q.index<2*m else 1
        bend('PICKLES',.0385,(z0+z1)/2-.001,k,e)
    if bill: b=money(); b.parent=e; b.location=(0,0,.085); b.rotation_euler=(0,.5,3.3); b.scale=(1.25,)*3
    l=empty('lid'); l.parent=e; l.rotation_mode='QUATERNION'; l.location=(0,0,JH); lathe([(0,.004),(JR-.012,.004),(JR-.008,.0),(JR-.008,-.018),(JR-.014,-.018)],mat('LidG',(.10,.30,.06),.28,.3,Coat_Weight=.6),40,'lidm',l,cap=False)
    if not lid: l.hide_render=True; [setattr(c,'hide_render',True) for c in l.children]
    e['n']=n; return e
def bend(s,size,z,m,e):
    """words wrapped round the jar"""
    o=text(s,(0,0,0),size,m,(0,0,0)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); R=JR+.0022
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
    for _ in range(3): bmesh.ops.subdivide_edges(bm,edges=[x for x in bm.edges if x.calc_length()>.006],cuts=1); bmesh.ops.triangulate(bm,faces=bm.faces)
    for v in bm.verts: a=v.co.x/R; v.co=(R*math.sin(a),-R*math.cos(a),z+v.co.y)
    bm.to_mesh(me); o=link(bpy.data.objects.new('words',me)); o.parent=e; return o
def money():
    """one dollar, folded once so that it fits"""
    m=mat('Bill',(.30,.44,.26),.8); k=mat('BillK',(.05,.14,.05),.8); e=empty('bill'); n=12; P=[]
    for i in range(n+1):
        x=(i/n-.5)*.115; P+=[(x,.006*math.sin(i*.8),-.032),(x,.006*math.sin(i*.8+.4),.032)]
    o=mesh('bl',P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m,True,e); t=text('$1',(0,-.010,0),.050,k); t.parent=e; t=text('$1',(0,.011,0),.050,k,(90,0,180)); t.parent=e; return e
def bag():
    """a paper bag from the shop with a jar sticking out"""
    e=empty('bag'); e.rotation_mode='QUATERNION'; p=mat('Kraft',(.50,.33,.17),.9); boxes([((-.13,-.085,0),(-.126,.085,.27)),((.126,-.085,0),(.13,.085,.27)),((-.13,-.085,0),(.13,-.081,.27)),((-.13,.081,0),(.13,.085,.27)),((-.13,-.085,0),(.13,.085,.004))],p,'bg',0,e); j=jar(); j.parent=e; j.location=(-.02,0,.135); b=lathe([(0,0),(.03,.01),(.034,.10),(.030,.30),(0,.33)],mat('Bag',(.62,.33,.12),.7),16,'bag2',e); b.location=(.085,.02,.12); b.rotation_euler=(0,.18,0); return e
def manhole(at,r=.40):
    d=mat('Hole',(.004,.004,.005),1.); i=mat('Iron',(.10,.10,.11),.45,.8); o=lathe([(0,.004),(r,.004)],d,48,'hole',cap=False); o.location=at; q=lathe([(r,.0),(r,.016),(r+.05,.016),(r+.06,.0)],i,48,'ring',cap=False); q.location=at; return o
def cover(r=.42):
    e=empty('cover'); e.rotation_mode='QUATERNION'; i=mat('Iron2',(.13,.13,.14),.45,.8); lathe([(0,0),(r,0),(r,.035),(r-.03,.040),(0,.040)],i,48,'cv',e); boxes([((x-.035,y-.035,.038),(x+.035,y+.035,.050)) for x in np.arange(-.36,.37,.12) for y in np.arange(-.36,.37,.12) if x*x+y*y<.13],i,'studs',.004,e); return e
def door_panel(e,y,inner=True):
    x0,x1,z1=DOOR; g=mat('DoorG',(.06,.20,.09),.35,Coat_Weight=.5); g2=mat('DoorG2',(.045,.15,.065),.4,Coat_Weight=.5); w=mat('KTrim2',(.92,.90,.84),.5); boxes([((x0,y-.015,0),(x1,y+.03,z1))],g,'dr',.004,e); boxes([((x0+.15,y-.028,a),(x1-.12,y-.010,b)) for a,b in((.16,.88),(1.10,1.94))],g2,'drp',.012,e); boxes([((x0-.09,y-.05,0),(x0,y+.03,z1+.09)),((x1,y-.05,0),(x1+.09,y+.03,z1+.09)),((x0,y-.05,z1),(x1,y+.03,z1+.09))],w,'drf',.005,e)
BOLTS=(1.98,1.72,1.46,1.20,.94)
def bolts(e,y):
    """five bolts on the left edge of the door. each rod is an empty to slide: x +.11 open, 0 shut"""
    s=mat('BoltS',(.80,.80,.82),.22,1.); b=mat('BoltB',(.80,.58,.20),.25,1.); x=DOOR[0]; L=[]
    for z in BOLTS:
        boxes([((x+.02,y-.034,z-.032),(x+.17,y-.026,z+.032)),((x-.075,y-.072,z-.034),(x-.018,y-.05,z+.034)),((x+.03,y-.066,z-.022),(x+.05,y-.03,z+.022)),((x+.13,y-.066,z-.022),(x+.15,y-.03,z+.022))],b,'plate',.003,e); q=empty('rod'); q.parent=e; tube([(x-.07,y-.060,z),(x+.16,y-.060,z)],.0125,s,12,'rd',q); tube([(x+.09,y-.060,z),(x+.09,y-.105,z)],.010,s,10,'kn',q); L.append(q)
    return L
def kitchen():
    """returns an object with the moving parts: curtains, lamp, fridge leaf, bolts"""
    LR.clear(); sc=bpy.context.scene; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.80,.86,.95,1); b.inputs[1].default_value=.50
    K=type('K',(),{})(); e=K.e=empty('room'); wl=mat('KWall',(.86,.68,.36),.85); da=mat('KDado',(.90,.87,.78),.5); tr=mat('KTrim',(.92,.90,.84),.5); f1=mat('KF1',(.82,.79,.72),.35); f2=mat('KF2',(.55,.10,.07),.35); ce=mat('KCeil',(.90,.88,.82),.9); F0=-3.9
    wx0,wx1,wz0,wz1=SINK.x-.56,SINK.x+.56,1.20,2.06
    boxes([((-W,D,0),(wx0,D+.08,H)),((wx1,D,0),(DOOR[0],D+.08,H)),((DOOR[0],D,DOOR[2]),(DOOR[1],D+.08,H)),((DOOR[1],D,0),(W,D+.08,H)),((wx0,D,0),(wx1,D+.08,wz0)),((wx0,D,wz1),(wx1,D+.08,H)),((-W-.08,F0,0),(-W,D+.08,H)),((W,F0,0),(W+.08,D+.08,H))],wl,'kw',0,e)
    boxes([((-W,D-.015,0),(DOOR[0]-.09,D,1.14)),((DOOR[1]+.09,D-.015,0),(W,D,1.14)),((-W,F0,0),(-W+.015,D,1.14)),((W-.015,F0,0),(W,D,1.14))],da,'kd',0,e); boxes([((-W,D-.03,1.12),(DOOR[0]-.09,D,1.16)),((DOOR[1]+.09,D-.03,1.12),(W,D,1.16)),((-W,F0,1.12),(-W+.03,D,1.16)),((W-.03,F0,1.12),(W,D,1.16))],f2,'kt',.004,e)
    n=11; q=2*W/n; boxes([((-W+i*q,F0+j*q,-.05),(-W+(i+1)*q,F0+(j+1)*q,0),(i+j)%2) for i in range(n) for j in range(15)],[f1,f2],'kfl',0,e); boxes([((-W,F0,H),(W,D+.08,H+.06))],ce,'kcl',0,e)
    # window, and what is outside it
    boxes([((wx0-.06,D-.05,wz0-.06),(wx1+.06,D+.03,wz0)),((wx0-.06,D-.05,wz1),(wx1+.06,D+.03,wz1+.06)),((wx0-.06,D-.05,wz0),(wx0,D+.03,wz1)),((wx1,D-.05,wz0),(wx1+.06,D+.03,wz1)),((SINK.x-.018,D-.01,wz0),(SINK.x+.018,D+.02,wz1)),((wx0,D-.01,1.62),(wx1,D+.02,1.65))],tr,'kwin',.005,e)
    box((-6,6.,-1),(6,6.1,6),mat('Sky',(.45,.68,.95),1.,emit=1.1),'skyp',0,e); box((-6,5.,-1),(6,5.6,1.35),mat('Hedge',(.10,.22,.05),.95,emit=.25),'hedge',0,e); boxes([((x-.05,4.6,-.2),(x+.05,4.65,1.50)) for x in np.arange(-4,4,.16)],mat('Pick',(.9,.9,.86),.8,emit=.35),'pick',0,e)
    boxes([((wx0-.16,D-.075,wz1+.085),(wx1+.16,D-.055,wz1+.105))],mat('Rod',(.80,.58,.20),.25,1.),'rodc',.004,e); K.curt=[]; K.win=(wx0,wx1,wz0,wz1)
    for s in(-1,1): K.curt.append(curtain(s,(SINK.x+s*.50,D-.065,wz1+.09),e))
    # counter with the sink
    cb=mat('KCup',(.24,.42,.45),.4,Coat_Weight=.4); wd=mat('KWood',(.40,.20,.09),.35,Coat_Weight=.5); st=mat('Steel',(.66,.67,.70),.24,1.); x0,x1,y0,z=-1.36,.84,1.20,SINK.z
    boxes([((x0,y0+.04,.08),(x1,D-.02,z-.24)),((x0,y0+.04,.08),(x1,y0+.06,z-.03)),((x0,y0+.04,z-.25),(SINK.x-BX-.02,D-.02,z-.03)),((SINK.x+BX+.02,y0+.04,z-.25),(x1,D-.02,z-.03)),((x0+.03,y0+.10,0),(x1-.03,D-.02,.09))],cb,'kcup',0,e); boxes([((x0-.01,y0,z-.04),(SINK.x-BX,D-.02,z)),((SINK.x+BX,y0,z-.04),(x1+.02,D-.02,z)),((SINK.x-BX,y0,z-.04),(SINK.x+BX,SINK.y-BY,z)),((SINK.x-BX,SINK.y+BY,z-.04),(SINK.x+BX,D-.02,z))],wd,'ktop',.004,e)
    boxes([((SINK.x-BX,SINK.y-BY,z-.22),(SINK.x+BX,SINK.y+BY,z-.21)),((SINK.x-BX,SINK.y-BY,z-.22),(SINK.x-BX+.008,SINK.y+BY,z+.006)),((SINK.x+BX-.008,SINK.y-BY,z-.22),(SINK.x+BX,SINK.y+BY,z+.006)),((SINK.x-BX,SINK.y-BY,z-.22),(SINK.x+BX,SINK.y-BY+.008,z+.006)),((SINK.x-BX,SINK.y+BY-.008,z-.22),(SINK.x+BX,SINK.y+BY,z+.006))],st,'basin',.003,e); q=lathe([(0,.001),(.045,.001),(.050,.004)],mat('Drain',(.01,.01,.01),.6),24,'drain',e,cap=False); q.location=(SINK.x,SINK.y,z-.209)
    tube([(SINK.x+.20,D-.09,z),(SINK.x+.20,D-.09,z+.22),(SINK.x+.19,D-.12,z+.29),(SINK.x+.16,D-.19,z+.31),(SINK.x+.13,D-.25,z+.27)],.013,st,14,'tap',e)
    dx=[x0+.02,SINK.x-BX-.0,SINK.x,SINK.x+BX,x1-.02]; boxes([((a+.012,y0+.020,.12),(b_-.012,y0+.042,z-.075)) for a,b_ in zip(dx,dx[1:])],cb,'kdoors',.006,e); boxes([((b_-.05,y0+.0,.56),(b_-.035,y0+.02,.72)) for a,b_ in zip(dx,dx[1:])],mat('KBr',(.80,.58,.20),.2,1.),'kh',.003,e)
    # shelf: three jars that are not pickles
    boxes([((.42,D-.20,1.62),(.88,D-.02,1.645))],wd,'ksh',.004,e)
    for i,c in enumerate(((.72,.12,.08),(.92,.70,.22),(.30,.48,.58))): o=lathe([(.042,0),(.050,.05),(.050,.13),(.038,.15),(0,.155)],mat('KJar%d'%i,c,.3,Coat_Weight=.5),18,'kj',e); o.location=(.50+.145*i,D-.11,1.645)
    # fridge: hollow, a light inside
    a,b_,fy=FR; fw=mat('Frg',(.88,.89,.86),.3,Coat_Weight=.6); fi=mat('FrgI',(.90,.94,.96),.5); z1=1.78; boxes([((a,fy+.05,.05),(a+.04,D-.02,z1)),((b_-.04,fy+.05,.05),(b_,D-.02,z1)),((a,fy+.05,z1-.05),(b_,D-.02,z1)),((a,fy+.05,.05),(b_,D-.02,.10)),((a,D-.07,.05),(b_,D-.02,z1))],fw,'fr',.008,e); boxes([((a+.04,fy+.09,zz),(b_-.04,D-.07,zz+.012)) for zz in(.52,.90,1.28)]+[((a+.04,D-.075,.10),(b_-.04,D-.07,z1-.05))],fi,'fsh',0,e)
    r=random.Random(3)
    for zz in(.112,.532,1.292):
        for i in range(4): c=r.choice(((.80,.20,.12),(.90,.72,.25),(.92,.90,.84),(.45,.24,.10))); h=r.uniform(.10,.22); o=box((a+.08+.15*i,fy+.22,zz),(a+.18+.15*i,fy+.36,zz+h),mat('Fd%d%d'%(i,int(zz*10)),c,.5),'food',.012,e)
    lf=K.leaf=empty('fleaf'); lf.parent=e; lf.location=(b_,fy+.045,0); boxes([((a-b_,-.045,.05),(0,0,z1))],fw,'fd',.012,lf); boxes([((a-b_+.05,-.085,.85),(a-b_+.075,-.045,1.35))],mat('KBr2',(.8,.8,.82),.2,1.),'fdh',.006,lf); boxes([((a-b_+.05,0,zz),(-.05,.07,zz+.06)) for zz in(.35,.80,1.25)],fi,'fdi',.004,lf)
    K.shelf=V(((a+b_)/2,fy+.25,.912)); door_panel(e,D); K.rods=bolts(e,D); k=lathe([(0,0),(.030,0),(.030,.008),(.012,.012),(.012,.045),(.034,.062),(.040,.085),(.030,.108),(0,.116)],mat('Knob',(.95,.70,.25),.18,1.),24,'knob',e); k.location=(DOOR[0]+.075,D-.02,1.06-.28); k.rotation_euler=(pi/2,0,0)
    # table
    x,y,z=TB; boxes([((x-.62,y-.34,z-.04),(x+.62,y+.34,z))]+[((x+i*.55-.028,y+j*.27-.028,0),(x+i*.55+.028,y+j*.27+.028,z-.04)) for i in(-1,1) for j in(-1,1)],wd,'ktb',.008,e); lp=K.lamp=PL.lamp(); lp.location=(x,y+.25,H); return K
def curtain(s,at,e):
    """red check, hangs from its top; turn it to blow it about"""
    q=empty('curtain',at); q.parent=e; q.rotation_mode='XYZ'; a=mat('CuR%d'%s,(.62,.06,.05),.85); b=mat('CuW%d'%s,(.90,.87,.80),.85); c=mat('CuM%d'%s,(.78,.42,.38),.85); n,m=24,40; w,h=.34,.98; P=[];F=[];M=[]
    for j in range(m+1):
        for i in range(n+1): u=i/n; P.append(((u-.5)*w*(1+.06*j/m),.022*math.sin(u*25)*(.5+.5*j/m),-h*j/m))
    o=mesh('cu',P,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],a,True,q); o.data.materials.append(b); o.data.materials.append(c)
    for p in o.data.polygons: i,j=p.index%n,p.index//n; x,y=(i//2)%2,(j//2)%2; p.material_index=0 if x and y else 2 if x or y else 1
    o.modifiers.new('s','SOLIDIFY').thickness=.003; return q
def light(fill=1.):
    import shop; shop.area((.2,-1.6,2.5),(0,.4,.8),1.8,95*fill,(1,.94,.84)); shop.area((SINK.x,1.75,1.75),(0,-.4,.9),.9,26*fill,(.86,.93,1.)); shop.area((-1.9,-3.3,2.0),(0,.3,1.1),1.3,55*fill,(1,.96,.90))
