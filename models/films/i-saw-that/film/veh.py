"""Things to ride, in metres, front towards -Y, wheels on z=0. Each is a class with .root (an empty) and .roll(frame, metres)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from base import mat, link, tube, lathe, mesh, empty, boxes
V3=Vector; pi=math.pi
def M_(n,*a,**k): return bpy.data.materials.get(n) or mat(n,*a,**k)
def chrome(): return M_('VChrome',(.75,.76,.78),.16,1.)
def black(): return M_('VBlack',(.012,.012,.013),.45)
def rubber(): return M_('VTyre',(.022,.022,.022),.75)
def paint(n,c,r=.22): return M_(n,c,r,.05,Coat_Weight=1.)
def text(s,at,size,m,rot,parent,ext=.002):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=c.align_y='CENTER'; c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); c.materials.append(m); o=link(bpy.data.objects.new('t',c)); o.location=at; o.rotation_euler=rot; o.parent=parent; return o
def wheel(at,R,w,parent,spokes=0,hub=.3):
    """tyre, rim, and spokes or a dish"""
    e=empty('wheel',at); e.parent=parent; n,k=48,14; V=[]
    for i in range(n):
        for j in range(k): a=2*pi*j/k; rr=R-w*.62+ w*.62*math.sin(a)*(1 if math.sin(a)>0 else .7); V.append((w*.5*math.copysign(abs(math.cos(a))**.6,math.cos(a)),rr*math.cos(2*pi*i/n),rr*math.sin(2*pi*i/n)))
    F=[(i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j) for i in range(n) for j in range(k)]; mesh('tyre',V,F,rubber(),True,e); ri=R-w*1.05
    o=lathe([(ri+.012,-w*.38),(ri+.016,-w*.30),(ri-.012,-w*.22),(ri-.012,w*.22),(ri+.016,w*.30),(ri+.012,w*.38)],chrome(),40,'rim',e,False); o.rotation_euler=(0,pi/2,0)
    if spokes:
        tube([(-w*.7,0,0),(w*.7,0,0)],.035,chrome(),14,'hub',e)
        for i in range(spokes): a=2*pi*i/spokes; b=a+(.35 if i%2 else -.35); x=(w*.45)*(1 if i%4<2 else -1); tube([(x,.03*math.cos(b),.03*math.sin(b)),(0,ri*math.cos(a),ri*math.sin(a))],.0035,chrome(),4,'spoke',e)
    else:
        for sx in(-1,1): o=lathe([(ri-.005,.0),(ri*.8,.006),(ri*.72,-.012),(ri*.40,-.004),(ri*.32,.018),(.001,.026)],chrome(),32,'dish',e,False); o.rotation_euler=(0,sx*pi/2,0); o.location=(sx*w*.30,0,0)
    return e
def arch(at,R,w,a0,a1,m,parent,lip=.03):
    """a mudguard"""
    V=[];n=22; cs=[(-1,-lip),(-.92,0),(-.5,.022),(0,.030),(.5,.022),(.92,0),(1,-lip)]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for x,h in cs: V.append((at[0]+x*w,at[1]+(R+h)*math.cos(a),at[2]+(R+h)*math.sin(a)))
    k=len(cs); o=mesh('arch',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n) for j in range(k-1)],m,True,parent); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006; return o
def hull(y0,y1,W,ZT,ZB,m,parent,cock=None,inner=None,ny=90,nx=44,crown=.05,e=.5,name='hull'):
    """a car or sidecar body: W, ZT, ZB are functions of u (0 front .. 1 back); cock=(ya,yb,inset,floor z) sinks an open cockpit"""
    V=[];F=[];mi=[];nb=22; rows=[]
    for i in range(ny+1):
        u=i/ny; y=y0+(y1-y0)*u; w,zt,zb=W(u),ZT(u),ZB(u); row=[]
        for j in range(nx+1):      # over the top, from the right (-x) to the left
            x=-1+2*j/nx; c=1-abs(x)**6; z=zt-.10*(1-c)*1.0+crown*(1-x*x)-crown
            xx=x*w*.97; ins=0
            if cock:
                ya,yb,ist,fl=cock; g=min(max(0,(y-ya)/.035),max(0,(yb-y)/.035),1); gx=min(1,max(0,(w-ist-abs(xx))/.025)); ins=g*gx; z=z*(1-ins)+fl*ins
            row.append((xx,y,z)); mi.append(ins>.02)
        zs=zt-.10; 
        for j in range(1,nb):      # round underneath
            a=pi*j/nb; x=math.cos(a); sx=math.copysign(abs(x)**e,x); z=zs+(zb-zs)*abs(math.sin(a))**.7; row.append((sx*w,y,z)); mi.append(False)
        rows.append(len(row)); V+=row
    k=rows[0]; inn=[]
    for i in range(ny):
        for j in range(k): f=(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k); F.append(f[::-1]); inn.append(1 if all(mi[q] for q in f) else 0)
    F+=[tuple(range(k)),tuple(ny*k+j for j in range(k))[::-1]]; inn+=[0,0]
    o=mesh(name,V,F,m,True,parent); o.data.materials.append(inner or black()); o.data.polygons.foreach_set('material_index',inn); o.data.set_sharp_from_angle(angle=math.radians(38)); return o
class Veh:
    def __init__(s): s.root=empty('veh'); s.root.rotation_mode='QUATERNION'; s.wheels=[]; s.build()
    def roll(s,f,d):
        for w,R in s.wheels: w.rotation_euler=(d/R,0,0); w.keyframe_insert('rotation_euler',frame=f)
    def objs(s):
        o=[]; q=[s.root]
        while q: x=q.pop(); q+=list(x.children); o.append(x)
        return o
class Moto(Veh):
    """an old wall-of-death twin"""
    SEAT=(.20,.80); GX=.36; GRIP=(-.30,1.06); PEG=(.24,.02,.33)
    def __init__(s,col=(.55,.02,.02),name='red',tag=None): s.col=col; s.nm=name; s.tag=tag; super().__init__()
    def build(s):
        r=s.root; P=paint('MP_'+s.nm,s.col); C=chrome(); B=black(); T=lambda p,rad,m=B,n=10:tube(p,rad,m,n,'t',r); st=M_('VAlu',(.42,.42,.44),.35,.9); tan=M_('VSeat',(.16,.055,.02),.5,Coat_Weight=.3)
        s.wheels=[(wheel((0,-.74,.33),.33,.085,r,20),.33),(wheel((0,.70,.33),.33,.10,r,20),.33)]
        arch((0,.70,.33),.355,.062,.1,2.7,P,r); arch((0,-.74,.33),.355,.055,.5,2.5,P,r)
        T([(0,-.42,.86),(0,-.30,.50),(0,-.16,.22),(0,.34,.20),(0,.40,.55),(0,.20,.72),(0,-.40,.84)],.019)
        for x in(-1,1):
            T([(x*.05,.34,.24),(x*.085,.70,.33)],.014); T([(x*.05,.28,.70),(x*.085,.70,.36)],.013); T([(x*.085,-.42,1.0),(x*.085,-.74,.33)],.020,C); T([(x*.085,-.50,.84),(x*.085,-.60,.62)],.030,P,14)
            T([(x*.02,-.44,1.02),(x*.15,-.47,1.10),(x*.30,-.40,1.10),(x*s.GX,s.GRIP[0]-.07,s.GRIP[1]+.005),(x*(s.GX+.005),s.GRIP[0]+.07,s.GRIP[1]-.01)],.0125,C); tube([(x*s.GX,s.GRIP[0]-.06,s.GRIP[1]+.004),(x*(s.GX+.005),s.GRIP[0]+.075,s.GRIP[1]-.01)],.019,rubber(),12,'grip',r)
            T([(x*.06,s.PEG[1],s.PEG[2]-.03),(x*(s.PEG[0]+.07),s.PEG[1],s.PEG[2]-.03)],.013,C)
        boxes([((-.11,-.47,.90),(.11,-.38,.935)),((-.11,-.47,1.0),(.11,-.38,1.02))],C,'clamp',.005,r)
        # tank, seat, headlamp
        def egg(c,sz,m,nm,p=2.3):
            V=[];n,k=26,20
            for i in range(n+1):
                a=pi*i/n
                for j in range(k): b=2*pi*j/k; f=lambda v:math.copysign(abs(v)**(2/p),v); V.append((c[0]+sz[0]*f(math.sin(a))*f(math.cos(b)),c[1]-sz[1]*f(math.cos(a)),c[2]+sz[2]*f(math.sin(a))*f(math.sin(b))))
            return mesh(nm,V,[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)],m,True,r)
        egg((0,-.17,.80),(.135,.27,.115),P,'tank'); egg((0,-.17,.80),(.138,.20,.05),M_('VCream',(.8,.7,.5),.3,Coat_Weight=1.),'stripe'); lathe([(.0,0),(.032,0),(.034,.012),(.0,.016)],C,18,'cap',r).location=(0,-.20,.912)
        egg((0,.25,.765),(.14,.20,.035),tan,'seat'); egg((0,.52,.72),(.10,.13,.030),tan,'pad')
        egg((0,-.55,.93),(.095,.085,.095),B,'lamp'); o=lathe([(.0,.012),(.05,.010),(.082,.0),(.090,-.012)],M_('VLamp',(1,.86,.6),.1,emit=5.),24,'lens',r,False); o.rotation_euler=(pi/2,0,0); o.location=(0,-.632,.93)
        # V twin
        egg((0,.05,.33),(.10,.20,.125),st,'case',3.)
        for sg,y in((-1,-.10),(1,.17)):
            a=sg*math.radians(24); e=empty('cyl',(0,.04+sg*.07,.40)); e.parent=r; e.rotation_euler=(-a,0,0); lathe([(.062 if k%2 else .088,.03+.0125*k) for k in range(20)],st,24,'fins',e); lathe([(.07,.28),(.075,.30),(.05,.34),(.0,.345)],C,20,'head',e,False)
        for sg,z,yy in((1,.25,.0),(-1,.31,.12)): T([(-.07,-.17+yy,.60),(-.15,-.24+yy*.9,.50),(-.165,-.16+yy,z+.03),(-.165,.15,z),(-.165,.92-.1*(sg<0),z+.02)],.026,C,14)
        lathe([(.0,0),(.085,.0),(.088,.02),(.07,.035),(.0,.04)],C,24,'air',r).matrix_local=Matrix.Translation((.10,.03,.50))@Matrix.Rotation(pi/2,4,'Y')
        if s.tag: 
            for x in(-1,1): text(s.tag,(x*.139,-.17,.80),.085,M_('VWhite',(.9,.9,.88),.5),(pi/2,0,x*pi/2),r)
class Sidecar(Veh):
    """sits at the rider's right (-X); its own origin is the middle of the motorcycle"""
    X=-.86; SEAT=(.30,.36)
    def __init__(s,col,name,tag=None): s.col=col; s.nm=name; s.tag=tag; super().__init__()
    def build(s):
        r=s.root; P=paint('MP_'+s.nm,s.col); C=chrome(); g=empty('tub',(s.X,0,0)); g.parent=r
        W=lambda u:.30*min(1,(u/.42+.02))**.55*(1-.35*max(0,(u-.8)/.2)**2); ZT=lambda u:.40+.33*min(1,u/.5)**.7-.10*max(0,(u-.85)/.15)**2; ZB=lambda u:.30-.10*min(1,u/.3)+.12*max(0,(u-.8)/.2)**2
        hull(-1.0,.80,W,ZT,ZB,P,g,(-.12,.58,.045,.34),M_('VTan',(.22,.08,.03),.6),e=.7)
        boxes([((-.22,.40,.34),(.22,.56,.80))],M_('VTan',(.22,.08,.03),.6),'back',.04,g)
        s.wheels=[(wheel((s.X-.42,.25,.29),.29,.085,r,20),.29)]; arch((s.X-.42,.25,.29),.32,.065,.0,pi,P,r); tube([(s.X-.42,.25,.29),(s.X,.25,.29)],.02,C,8,'ax',r)
        for y,z in((-.25,.28),(.40,.28)): tube([(s.X+.2,y,z),(-.06,y,z+.02)],.018,C,8,'bar',r)
        tube([(s.X+.24,.38,.62),(-.05,.33,.66)],.014,C,8,'bar',r)
        V=[];n=16
        for i in range(n+1): a=pi*i/n; V+=[(.25*math.cos(a),-.14-.06*math.sin(a),.66),(.22*math.cos(a),-.04-.05*math.sin(a),.66+.24*math.sin(a)**.5)]
        o=mesh('screen',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],M_('VGlass',(.8,.9,.95),.05,Alpha=.22),True,g); tube([V[2*i+1] for i in range(n+1)],.007,C,6,'trim',g)
        if s.tag:
            for x in(-1,1): text(s.tag,(x*.303,.12,.53),.17,M_('VYellow',(1.,.62,.02),.5),(pi/2,0,x*pi/2),g)
class Car(Veh):
    """an open car. L, W, H scale it; the small one belongs to the clown"""
    def __init__(s,kind): s.kind=kind; super().__init__()
    def build(s):
        r=s.root; C=chrome(); k=s.kind; tan=M_('VTan',(.22,.08,.03),.6)
        if k=='clown':
            P=M_('Dots',(.9,.55,.02),.2,Coat_Weight=1.); t=P.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=4.6; v.inputs['Randomness'].default_value=.35; L.new(c.outputs['Object'],v.inputs['Vector']); g=N.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=.30; L.new(v.outputs['Distance'],g.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.95,.60,.02,1); mx.inputs[7].default_value=(.02,.36,.55,1); L.new(g.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],N['Principled BSDF'].inputs['Base Color'])
            red=paint('ClownRed',(.65,.02,.02)); W=lambda u:.46*(1-.35*max(0,(.30-u)/.30)**2)*(1-.25*max(0,(u-.8)/.2)**2); ZT=lambda u:.50+.10*math.sin(min(1,u*1.6)*pi/2)-.12*max(0,(.12-u)/.12)**2-.08*max(0,(u-.86)/.14)**2; ZB=lambda u:.17
            hull(-.82,.78,W,ZT,ZB,P,r,(-.18,.58,.07,.24),tan,crown=.06); s.wheels=[(wheel((x*.47,y,.20),.20,.12,r),.20) for x in(-1,1) for y in(-.52,.50)]
            for x in(-1,1):
                for y in(-.52,.50): arch((x*.48,y,.20),.225,.075,.1,pi-.1,red,r)
                o=lathe([(.0,.03),(.05,.025),(.075,0),(.085,-.02),(.05,-.09),(.0,-.10)],C,20,'lamp',r); o.rotation_euler=(pi/2,0,0); o.location=(x*.24,-.86,.50); o=lathe([(.0,.036),(.05,.031),(.070,.006)],M_('VLamp',(1,.86,.6),.1,emit=5.),20,'lens',r,False); o.rotation_euler=(pi/2,0,0); o.location=(x*.24,-.862,.50)
            o=lathe([(.0,.05),(.03,.045),(.055,.02),(.06,0),(.05,-.03),(0,-.05)],red,20,'nose',r); o.rotation_euler=(pi/2,0,0); o.location=(0,-.88,.38); s.wh=(0,-.13,.70,.13)
            # a key in its back
            tube([(0,.78,.45),(0,.98,.45)],.016,C,8,'key',r); s.key=empty('keye',(0,.98,.45)); s.key.parent=r
            for x in(-1,1): tube([(x*(.075+.06*math.cos(a)),.0,.06*math.sin(a)) for a in np.linspace(0,2*pi,18)],.014,C,8,'k',s.key)
        else:
            P=paint('FBIBlack',(.010,.011,.014),.16); W=lambda u:.80*(1-.13*max(0,(.18-u)/.18)**2)*(1-.10*max(0,(u-.85)/.15)**2); ZT=lambda u:(.74+.10*min(1,u/.36))-.14*max(0,(.07-u)/.07)**2-.05*max(0,(u-.93)/.07)**2; ZB=lambda u:.24
            hull(-1.85,1.75,W,ZT,ZB,P,r,(-.42,.95,.09,.32),tan,ny=130,crown=.05,e=.35); s.wheels=[(wheel((x*.74,y,.33),.33,.20,r),.33) for x in(-1,1) for y in(-1.18,1.15)]
            for x in(-1,1):
                for y in(-1.18,1.15): arch((x*.76,y,.33),.365,.12,.0,pi,P,r)
                o=boxes([((x*.45,-1.90,.55),(x*.68,-1.84,.67))],M_('VLamp',(1,.86,.6),.1,emit=5.),'lamp',.02,r); text('FBI',(x*.812,.25,.58),.34,M_('VYellow',(1.,.62,.02),.5),(pi/2,0,x*pi/2),r)
            boxes([((-.40,-1.89,.50),(.40,-1.84,.68))],C,'grille',.01,r); boxes([((-.36,-1.90,.52+.035*i),(.36,-1.885,.535+.035*i)) for i in range(5)],black(),'slats',0,r); boxes([((-.84,-1.96,.34),(.84,-1.86,.46)),((-.80,1.74,.34),(.80,1.84,.46))],C,'bumper',.03,r)
            text('FBI',(0,-1.12,.812),.55,M_('VYellow',(1.,.62,.02),.5),(math.radians(4.),0,0),r)
            boxes([((-.60,.10,.34),(.60,.62,.50)),((-.60,.52,.34),(.60,.70,.98))],tan,'seat',.05,r)
            fr=[(-.66,-.52,.82),(-.58,-.26,1.24),(.58,-.26,1.24),(.66,-.52,.82)]; tube(fr,.018,C,8,'ws',r); mesh('ws',fr,[(0,1,2,3)],M_('VGlass',(.8,.9,.95),.05,Alpha=.16),False,r)
            s.lights=[]
            for x,c,n in((-1,(1,.02,.02),'FR'),(1,(.03,.10,1),'FB')): m=mat('Flash'+n,c,.2,emit=1.); boxes([((x*.05,-.32,1.26),(x*.46,-.20,1.36))],m,'bar',.02,r); s.lights.append(m)
            s.wh=(.33,-.12,.92,.17)
        x,y,z,q=s.wh; tube([(x+q*math.cos(a),y+q*math.sin(a)*.35,z+q*math.sin(a)*.94) for a in np.linspace(0,2*pi,30)],.014,black(),8,'wheel',r); tube([(x-q,y,z),(x+q,y,z)],.009,C,6,'sp',r); tube([(x,y,z),(x,y-.22,z-.12)],.014,black(),8,'col',r)
def flash(car,fr,fps=24):
    """red and blue take turns"""
    ls=[]
    for i,(m,c) in enumerate(zip(car.lights,((1,.05,.04),(.05,.15,1)))):
        l=bpy.data.lights.new('fl','POINT'); l.color=c; l.shadow_soft_size=.12; o=link(bpy.data.objects.new('fl',l)); o.parent=car.root; o.location=((-1,1)[i]*.25,-.26,1.55); e=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for f in fr: on=((f-1)/fps*3.2+.5*i)%1<.5; e.default_value=14 if on else .3; e.keyframe_insert('default_value',frame=f); l.energy=260 if on else 0; l.keyframe_insert('energy',frame=f)
