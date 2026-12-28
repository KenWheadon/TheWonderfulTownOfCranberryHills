"""Downtown: an avenue along Y with towers on both sides. The monster lives at +Y, the heroes near the origin."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base
from base import *
from setpieces import text
V=Vector; RW=7.; FX=11.   # half width of the road, where the shop fronts stand
FOG=((.90,.50,.27),210.,26.)
def flat(x0,y0,x1,y1,z,m,name='flat'): return mesh(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,False)
def facade(name,wall,cw=2.6,fh=3.5,ww=.62,wh=.60,glass=(.045,.06,.075),lit=.10,rough=.8,seed=0.):
    """window grid computed from the position on the wall: recessed panes, some of them lit"""
    m=mat(name,wall,rough); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']
    def M(op,*a):
        n=N.new('ShaderNodeMath'); n.operation=op
        for k,q in enumerate(a): L.new(q,n.inputs[k]) if hasattr(q,'links') else setattr(n.inputs[k],'default_value',q)
        return n.outputs[0]
    g=N.new('ShaderNodeNewGeometry'); P=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],P.inputs[0]); Q=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['True Normal'],Q.inputs[0]); side=M('GREATER_THAN',M('ABSOLUTE',Q.outputs[0]),.5); u=M('ADD',M('MULTIPLY',P.outputs[1],side),M('MULTIPLY',P.outputs[0],M('SUBTRACT',1.,side))); u=M('DIVIDE',M('ADD',u,200.),cw); v=M('DIVIDE',P.outputs[2],fh); fu,fv=M('FRACT',u),M('FRACT',v)
    a=M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',fu,.5)),ww/2); b=M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',fv,.52)),wh/2); w=M('MULTIPLY',M('MULTIPLY',a,b),M('LESS_THAN',M('ABSOLUTE',Q.outputs[2]),.5)); bar=M('GREATER_THAN',M('ABSOLUTE',M('SUBTRACT',fu,.5)),.022); w=M('MULTIPLY',w,bar)
    c=N.new('ShaderNodeCombineXYZ'); L.new(M('FLOOR',u),c.inputs[0]); L.new(M('FLOOR',v),c.inputs[1]); L.new(M('ADD',side,seed),c.inputs[2]); r=N.new('ShaderNodeTexWhiteNoise'); L.new(c.outputs[0],r.inputs[0]); on=M('MULTIPLY',M('LESS_THAN',r.outputs[0],lit),w)
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.35; n.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.68; mr.inputs[4].default_value=1.12; L.new(n.outputs[0],mr.inputs[0])
    line=M('GREATER_THAN',M('ABSOLUTE',M('SUBTRACT',fv,.5)),.475); sh=M('MULTIPLY',mr.outputs[0],M('SUBTRACT',1.,M('MULTIPLY',line,.35))); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*wall,1); L.new(sh,x.inputs[7]); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; L.new(w,y.inputs[0]); L.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(*glass,1); L.new(y.outputs[2],p.inputs['Base Color'])
    L.new(M('SUBTRACT',rough,M('MULTIPLY',w,rough-.07)),p.inputs['Roughness']); p.inputs['Emission Color'].default_value=(1,.62,.28,1); L.new(M('MULTIPLY',on,1.1),p.inputs['Emission Strength']); m.cycles.emission_sampling='NONE'
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.12; L.new(M('SUBTRACT',1.,w),bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal']); return m
class Town:
    """towers=[(side,y0,y1,height,style,broken)]; rubble and extras are left to the shots"""
    def __init__(s,y0=-45,y1=175,seed=5,lamps=True,cars=True,near=(-14,60),gap=None,low=False):
        R=random.Random(seed); s.R=R; asph=texmat('Asphalt','worn_asphalt',4.2,(1.0,.97,.94)); walk=texmat('Walk','concrete_pavement_02',2.6,(1.05,1.02,.98)); kerb=texmat('Kerb','brushed_concrete',2,(1.6,1.5,1.4)); white=mat('Paint',(.70,.69,.64),.7); yel=mat('PaintY',(.80,.48,.05),.7)
        flat(-400,y0-50,400,y1+300,-.02,asph); s.st=[facade('F0',(.36,.20,.14),2.4,3.4,.52,.56,lit=.12),facade('F1',(.52,.48,.42),3.0,3.6,.70,.62,lit=.10,seed=3),facade('F2',(.10,.13,.16),1.9,3.5,.90,.84,(.05,.085,.11),.08,.35,seed=5),facade('F3',(.43,.33,.24),2.2,3.3,.46,.60,lit=.13,seed=7),facade('F4',(.24,.26,.29),2.8,3.4,.84,.50,(.05,.07,.09),.09,.5,seed=9)]; s.trim=[mat(f'Trim{i}',c,.7) for i,c in enumerate(((.42,.34,.27),(.58,.54,.47),(.16,.18,.20),(.50,.42,.32),(.32,.33,.35)))]; s.slab=mat('Slab',(.30,.28,.26),.9)
        for sx in(-1,1): box((sx*RW,y0-40,-.1),(sx*(RW+.22),y1+60,.15),kerb); box((sx*(RW+.2),y0-40,-.1),(sx*(FX+.3),y1+60,.14),walk)
        for i in range(int(y0/4)-4,int(y1/4)+4): 
            for x in(-.12,.12): flat(x-.05,i*4.,x+.05,i*4.+4.,.004,yel)
            for x in(-3.5,3.5): flat(x-.06,i*4.,x+.06,i*4.+1.9,.004,white)
        for sx in(-1,1):
            y=y0
            while y<y1+30:
                w=R.uniform(14,24); hh=R.uniform(26,46) if R.random()<.5 else R.uniform(44,78); 
                if low: hh*=.62
                k=R.randrange(5); 
                if not(gap and gap[0]==sx and y<gap[2] and y+w>gap[1]): s.tower(sx,y,y+w-.0,hh,k,broken=R.random()<.30 and y>28)
                y+=w+ (0 if R.random()<.8 else 6)
        # the far end of the city
        for i in range(34): 
            x=R.uniform(-150,150); w=R.uniform(16,30); yy=y1+R.uniform(50,170); hh=R.uniform(40,130)*(1-.4*min(1,abs(x)/150)); k=R.randrange(5); box((x,yy,0),(x+w,yy+w,hh),s.st[k])
        for i in range(22): x=-190+i*17+R.uniform(-4,4); w=R.uniform(14,20); yy=y0-R.uniform(110,190); box((x,yy-20,0),(x+w,yy,R.uniform(16,60)*(.45 if abs(x)<30 else 1)),s.st[R.randrange(5)])
        if lamps:
            for i in range(int(near[0]/18),int(near[1]/18)+1):
                for sx in(-1,1): put('street_lamp_01',(sx*(RW+.8),i*18.+4,.14),90 if sx>0 else -90,1.25)
            for x,y in((7.9,-3.5),(-8.0,13),(8.,27)): put('fire_hydrant',(x,y,.14),R.uniform(0,360)); 
            for x,y in((-8.2,-1.5),(8.4,9.),(-8.3,24)): put('metal_trash_can',(x,y,.14))
        if cars: s.cars(near,cars)
    def tower(s,sx,a,b,h,k,broken=False,depth=22.):
        m,t=s.st[k],s.trim[k]; x0,x1=sorted((sx*FX,sx*(FX+depth))); R=s.R; f=lambda d:sx*(FX-d); win=bpy.data.materials.get('Shop') or mat('Shop',(.05,.06,.07),.06); aw=[bpy.data.materials.get(f'Aw{i}') or mat(f'Aw{i}',c,.7) for i,c in enumerate(((.55,.05,.04),(.03,.22,.20),(.62,.36,.04),(.06,.10,.28)))]
        top=h-(R.uniform(6,14) if broken else 0); box((x0,a,0),(x1,b,top),m,'tower'); box((f(.35),a,4.1),(f(-.2),b,4.7),t); L=[]
        n=max(2,int((b-a)/4.5)); q=(b-a)/n
        for i in range(n): 
            y=a+i*q; L.append(((f(.06),y+.35,.5),(f(-.1),y+q-.35,3.6),0)); 
            if R.random()<.5: A=aw[R.randrange(4)]; mesh('awning',[(f(0),y+.2,3.7),(f(0),y+q-.2,3.7),(f(1.7),y+q-.2,3.0),(f(1.7),y+.2,3.0),(f(1.7),y+q-.2,2.7),(f(1.7),y+.2,2.7)],[(0,1,2,3),(3,2,4,5)],A,False)
        boxes(L,win,'shops')
        if k in(0,1,3): 
            for y in np.linspace(a+.3,b-.3,max(3,int((b-a)/5.2)+1)): box((f(.30),y-.28,0),(f(-.2),y+.28,top),t,'pier')
        if broken:
            G=5; D=[]
            for i in range(G):
                for j in range(G):
                    hh=top+ (h-top)*R.random()**1.3*1.3*(.3+.7*(abs(i-2)+abs(j-2))/4)
                    if hh>top+.5: box((x0+(x1-x0)*i/G,a+(b-a)*j/G,top-.1),(x0+(x1-x0)*(i+1)/G,a+(b-a)*(j+1)/G,hh),m,'stump')
            for z in range(3): D.append(((x0+1,a+1,top+.0+z*3.4),(x0+(x1-x0)*R.uniform(.35,.8),a+(b-a)*R.uniform(.4,.9),top+.35+z*3.4)))
            boxes(D,s.slab,'floors'); s.rebar(x0,x1,a,b,top)
        else:
            box((x0-.35*(sx>0),a-.05,h),(x1+.35*(sx<0),b+.05,h+.9),t); x=(x0+x1)/2; box((x-3,(a+b)/2-3,h),(x+3,(a+b)/2+3,h+3.6),t)
            if R.random()<.4: lathe([(1.6,h+3.6),(1.6,h+7),(.1,h+8.4)],s.slab,14).location=(x,(a+b)/2,0)
    def rebar(s,x0,x1,a,b,top):
        R=s.R; m=bpy.data.materials.get('Rebar') or mat('Rebar',(.12,.06,.04),.7,.5)
        for i in range(9): x,y=R.uniform(x0,x1),R.uniform(a,b); tube([(x,y,top),(x+R.uniform(-.3,.3),y,top+2),(x+R.uniform(-1.4,1.4),y+R.uniform(-1,1),top+R.uniform(3,5))],.06,m,5)
    def cars(s,near,cars_=True):
        from setpieces import imported,copy_of,PAINT
        R=random.Random(12); e,n=imported(DL+'car.glb',(0,0,-200)); names={m.name for o in n if o.type=='MESH' for m in o.data.materials if m}; cols=[(.02,.03,.05),(.55,.56,.58),(.35,.03,.03),(.05,.13,.30),(.62,.60,.55),(.75,.42,.03)]; pj=[{p:mat(f'car{i}{p}',c,.28,.35,Coat_Weight=1.) for p in names if p in PAINT} for i,c in enumerate(cols)]
        for sx in((-1,1) if cars_==True else (cars_,)):
            y=near[0]+2
            while y<near[1]:
                if R.random()<.62: copy_of(n,(sx*(RW-1.15),y,.16),0 if sx<0 else 180,.93,pj[R.randrange(6)])
                y+=R.uniform(5.6,9)
        s.car=n; s.pj=pj; s.copy=copy_of
def rubble(pts,seed=1,name='rubble'):
    """heaps of broken concrete: pts=[(x,y,radius,count)]"""
    R=random.Random(seed); m=bpy.data.materials.get('Rubble') or texmat('Rubble','brushed_concrete',2.2,(1.1,1.0,.9)); VV=[];F=[]
    for x,y,r,n in pts:
        for i in range(n):
            a=R.uniform(0,6.28); d=r*R.random()**.7; s=R.uniform(.12,.85)*(1.15-d/r*.8); z=max(0,(1-d/r))*r*.28*R.random(); q=Matrix.Rotation(R.uniform(0,6),3,V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()); b=len(VV); dm=V((s*R.uniform(.5,1.3),s*R.uniform(.5,1),s*R.uniform(.25,.7)))
            for c in range(8): p=q@V((dm.x if c&1 else -dm.x,dm.y if c&2 else -dm.y,dm.z if c&4 else -dm.z)); VV.append(tuple(p*.6+V((x+d*math.cos(a),y+d*math.sin(a),z+s*.2))))
            F+=[tuple(b+k for k in f) for f in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
    return mesh(name,VV,F,m,False)
def bus():
    """a yellow city bus, 11 m long, along Y, wheels on z=0, centred"""
    e=empty('bus'); y=mat('BusY',(.90,.36,.015),.3,Coat_Weight=.8); k=mat('BusK',(.03,.03,.035),.5); g=mat('BusG',(.05,.07,.08),.06); w=mat('BusW',(.85,.83,.76),.4); L=5.5
    box((-1.25,-L,.45),(1.25,L,3.05),y,'b',.16,e); box((-1.27,-L+.5,1.62),(1.27,L-.4,2.55),g,'b',.03,e); box((-1.05,-L-.02,1.35),(1.05,-L+.1,2.6),g,'b',.03,e); box((-1.27,-L+.4,.95),(1.27,L-.2,1.05),k,'b',0,e); box((-1.0,-L-.03,2.68),(1.0,-L+.1,2.95),k,'b',0,e); t=text('DOWNTOWN',(0,-L-.05,2.81),.22,mat('BusT',(1,.5,.1),.4,emit=2)); t.parent=e
    for i in range(6): x0=-L+1.6+i*1.55; box((-1.285,x0,1.6),(1.285,x0+.10,2.57),y,'b',0,e)
    for yy in(-3.4,3.2):
        for sx in(-1,1): o=lathe([(.1,-.14),(.48,-.14),(.5,-.1),(.5,.1),(.48,.14),(.1,.14)],k,24,'w',e); o.rotation_euler=(0,math.pi/2,0); o.location=(sx*1.13,yy,.5)
    return e
def fogged(col=FOG[0],D=FOG[1],start=FOG[2],top=.90):
    """cheese-dust haze: every surface fades towards the sky's colour with distance"""
    for m in list(bpy.data.materials):
        if not m.use_nodes or 'nofog' in m: continue
        t=m.node_tree; o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL']; 
        if not o or not o[0].inputs[0].is_linked: continue
        k=o[0].inputs[0].links[0].from_socket; c=t.nodes.new('ShaderNodeCameraData'); a=t.nodes.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=start; t.links.new(c.outputs['View Distance'],a.inputs[0]); b=t.nodes.new('ShaderNodeMath'); b.operation='DIVIDE'; b.inputs[1].default_value=-D; t.links.new(a.outputs[0],b.inputs[0]); e=t.nodes.new('ShaderNodeMath'); e.operation='EXPONENT'; t.links.new(b.outputs[0],e.inputs[0]); f=t.nodes.new('ShaderNodeMath'); f.operation='SUBTRACT'; f.inputs[0].default_value=1; f.use_clamp=True; t.links.new(e.outputs[0],f.inputs[1]); g=t.nodes.new('ShaderNodeMath'); g.operation='MULTIPLY'; g.inputs[1].default_value=top; t.links.new(f.outputs[0],g.inputs[0])
        em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=.62; x=t.nodes.new('ShaderNodeMixShader'); t.links.new(g.outputs[0],x.inputs[0]); t.links.new(k,x.inputs[1]); t.links.new(em.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o[0].inputs[0]); m.cycles.emission_sampling='NONE'
SUN=V((-.30,-.80,.46)).normalized()
def sky(res,spp): return stage(res,spp,'overcast_soil_puresky',1.0,(tuple(SUN),6.5,(1,.76,.52)),rot=30,grade=((1.35,.62,.25),(.40,.40,.50)))
