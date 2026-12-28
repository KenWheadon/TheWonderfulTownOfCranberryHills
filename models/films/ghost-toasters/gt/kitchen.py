"""Granny's kitchen and its haunted appliances. Back wall y=2.6, front wall y=-3.4, side walls x=-3.4 and 3.3, floor z=0."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
from base import mat, texmat, link, tube, lathe, mesh, empty, boxes, box, put as ph, asset
from gear import glow, V
from people import prim
import sushi as SU
from motion import curve, smooth
X0,X1,Y0,Y1,H=-3.4,3.3,-3.4,2.6,2.75
CT=.92   # counter top
EYE=(.45,1.,.75)
class Eyes:
    """two glowing eyes with slit pupils and heavy lids; key(frame, open 0..1, look (x,z) -1..1, anger 0..1)"""
    def __init__(s,parent,at,sep,r,col=EYE,lid=None,one=False):
        s.it=[]; s.r=r; m=glow('Eye%.2f%.2f%.2f'%col,col,5.); bk=mat('Pupil',(.004,.01,.008),.2); lid=lid or bk
        for sx in((0,) if one else (-1,1)):
            e=empty('eye',(at[0]+sx*sep/2,at[1],at[2])); e.parent=parent; b=prim('sph',V((0,0,0)),(2*r,.7*r,2*r),m,bevel=0); b.parent=e; p=prim('sph',V((0,-.25*r,0)),(.62*r,.5*r,1.15*r),bk,bevel=0); p.parent=e; l=prim('box',V((0,0,0)),(2.7*r,.95*r,.62*r),lid,bevel=.12*r); l.parent=e; b.visible_shadow=p.visible_shadow=False; s.it.append((sx,e,p,l))
    def key(s,f,o,look=(0,0),ang=1.):
        r=s.r
        for sx,e,p,l in s.it:
            e.scale=(1,1,max(o,.02)) if o>.02 else (1e-3,)*3; e.keyframe_insert('scale',frame=f); p.location=(look[0]*r*.45,-.25*r,look[1]*r*.4); p.keyframe_insert('location',frame=f); l.location=(-sx*.1*r*ang,-.12*r,r*(1.10-.38*ang)); l.rotation_euler=(0,-sx*.42*ang if sx else 0,0); l.keyframe_insert('location',frame=f); l.keyframe_insert('rotation_euler',frame=f)
def cone(p,h,r,m,n=8): 
    v=[(p[0]+r*math.cos(6.283*k/n),p[1]+r*math.sin(6.283*k/n),p[2]) for k in range(n)]+[(p[0],p[1],p[2]+h)]; return mesh('tooth',v,[(k,(k+1)%n,n) if h>0 else ((k+1)%n,k,n) for k in range(n)]+[tuple(range(n))],m,True)
class Thing:
    """a movable appliance: root empty at its base, home matrix, eyes, and a mouth function"""
    def __init__(s,at,turn=0): s.home=Matrix.Translation(at)@Matrix.Rotation(math.radians(turn),4,'Z'); s.root=empty('thing'); s.root.rotation_mode='QUATERNION'; s.root.matrix_world=s.home; s.root.location=at; s.root.rotation_quaternion=s.home.to_quaternion(); s.eyes=None; s.mouth=lambda f,o:None; s.gl=None
    def key(s,f,M=None,eye=0.,look=(0,0),ang=1.,mouth=0.):
        W=s.home@(M or Matrix()); l,q,_=W.decompose(); s.root.location=l; s.root.rotation_quaternion=q; s.root.keyframe_insert('location',frame=f); s.root.keyframe_insert('rotation_quaternion',frame=f)
        if s.eyes: s.eyes.key(f,eye,look,ang)
        s.mouth(f,mouth)
    def lamp(s,at,col,size=.2): l=bpy.data.lights.new('TL','POINT'); l.color=col; l.shadow_soft_size=size; o=link(bpy.data.objects.new('TL',l)); o.visible_glossy=False; o.parent=s.root; o.location=at; s.gl=l; return l
FX,FY=2.02,2.10; FZ=1.18
def fridge():
    s=Thing((FX,FY,0)); r=s.root; w,d,h=.46,.36,1.98; mint=mat('Mint',(.20,.50,.42),.22,Coat_Weight=1.); ch=mat('ApplChrome',(.75,.75,.77),.18,1.); dk=mat('ApplDark',(.02,.02,.022),.5); ice=mat('Ice',(.70,.92,1.),.08,emit=.6); ice.cycles.emission_sampling='NONE'; cav=glow('Cold',(.25,.75,1.),3.2); tg=mat('Tongue',(.75,.02,.05),.35,Coat_Weight=.7)
    o=boxes([((-w,-d+.05,.06),(w,d,FZ-.015))],mint,'fbody',.05,r); boxes([((-w+.01,-d-.03,.10),(w-.01,-d+.045,FZ-.03))],mint,'fdoor',.035,r); boxes([((-w+.03,-d+.06,0),(w-.03,d-.04,.08))],dk,'fbase',.01,r)
    tube([(-w+.09,-d-.03,FZ-.10),(-w+.09,-d-.085,FZ-.14),(-w+.09,-d-.085,FZ-.44),(-w+.09,-d-.03,FZ-.48)],.016,ch,10,'fh',r)
    top=empty('ftop',(0,d,FZ)); top.parent=r; s.top=top; boxes([((-w,-2*d+.05,.015),(w,0,h-FZ))],mint,'ftopb',.06,top); boxes([((-w+.01,-2*d-.03,.03),(w-.01,-2*d+.045,h-FZ-.03))],mint,'fdoor2',.035,top)
    tube([(-w+.09,-2*d-.03,.10),(-w+.09,-2*d-.085,.13),(-w+.09,-2*d-.085,.30),(-w+.09,-2*d-.03,.33)],.014,ch,10,'fh',top)
    # the mouth
    for par,z,y0 in((r,FZ-.012,-d+.07),(top,.010,-2*d+.07)): p=boxes([((-w+.05,y0,z),(w-.05,y0+.55,z+.002))],cav,'cav',0,par)
    R=random.Random(4)
    for k in range(11):
        x=-w+.06+k*(2*w-.12)/10; hh=R.uniform(.07,.14)*(1.25 if k in(2,8) else 1); a=cone((x,-2*d+.045,.02),-hh,.032,ice); a.parent=top
        a=cone((x+.03 if k<10 else x,-d+.035,FZ-.02),hh*.72,.028,ice); a.parent=r
    t=boxes([((-.17,-d-.10,FZ-.005),(.17,d-.1,FZ+.05))],tg,'tongue',.012,r); s.tongue=t
    # magnets, a note, granny's drawing of a duck
    boxes([((-.02,-d-.034,.62),(.17,-d-.031,.90))],mat('Note',(.88,.85,.70),.8),'note',0,r); boxes([((.05,-d-.040,.87),(.09,-d-.03,.91))],mat('MagR',(.7,.02,.02),.3),'mag',.004,r); boxes([((.22,-d-.034,.70),(.36,-d-.031,.86))],mat('Note2',(.85,.55,.10),.8),'note',0,r); boxes([((.27,-d-.040,.83),(.31,-d-.03,.87))],mat('MagB',(.02,.08,.6),.3),'mag',.004,r)
    s.eyes=Eyes(top,(0,-2*d-.035,.47),.38,.105,(.35,.95,1.),mat('FLid',(.12,.32,.27),.3)); l=s.lamp((0,-d-.25,FZ+.05),(.35,.8,1.),.2)
    def mouth(f,o):
        top.rotation_euler=(-math.radians(34)*o,0,0); top.keyframe_insert('rotation_euler',frame=f); l.energy=6+45*o if o>.01 else 0; l.keyframe_insert('energy',frame=f); t.location=(0,-.10*o,.02*o); t.keyframe_insert('location',frame=f)
        t.hide_render=o<.05; t.keyframe_insert('hide_render',frame=f)
    s.mouth=mouth; return s
TX,TY=-.62,2.02
def toaster():
    s=Thing((TX,TY,CT)); r=s.root; ch=mat('ToastChrome',(.80,.80,.82),.10,1.); dk=mat('ApplDark',(.02,.02,.022),.5) if not bpy.data.materials.get('ApplDark') else bpy.data.materials['ApplDark']; hot=glow('Hot',(1.,.28,.04),6.); w,d,h=.215,.125,.27
    boxes([((-w,-d,.03),(w,d,h))],ch,'tbody',.055,r); q_=r.children[-1]; q_.modifiers['b'].segments=7; q_.data.shade_smooth(); boxes([((-w-.012,-d-.012,0),(w+.012,d+.012,.045))],dk,'tbase',.012,r)
    for y in(-.05,.05): boxes([((-.15,y-.018,h-.001),(.15,y+.018,h+.003))],hot,'slot',0,r)
    boxes([((w-.002,-.03,.10),(w+.05,.03,.125))],dk,'lever',.006,r); s.lever=r.children[-1]
    m=prim('sph',V((0,0,0)),(.21,.03,.09),hot,bevel=0); m.parent=r; m.location=(0,-d-.001,.105); b=prim('sph',V((0,0,0)),(.24,.02,.12),dk,bevel=0); b.parent=r; b.location=(0,-d+.003,.105); T=[]
    for k in range(6): q=cone((-.075+.03*k,-d-.014,.0),-.03,.013,mat('Tooth',(.8,.8,.78),.3) if not bpy.data.materials.get('Tooth') else bpy.data.materials['Tooth'],6); q.parent=r; T.append(q)
    s.eyes=Eyes(r,(0,-d-.004,.205),.17,.040,(1.,.55,.10),dk); l=s.lamp((0,-d-.10,.16),(1.,.42,.10),.06)
    def mouth(f,o):
        for x in(m,b): x.scale=(1,1,.10+o*1.) if o>.01 else (1e-3,)*3; x.keyframe_insert('scale',frame=f)
        for q in T: q.location=(0,0,.105+.040*o); q.scale=(1,1,1) if o>.05 else (1e-3,)*3; q.keyframe_insert('location',frame=f); q.keyframe_insert('scale',frame=f)
        l.energy=1.2+4*o if o>.01 else 0; l.keyframe_insert('energy',frame=f)
    s.mouth=mouth; return s
def washer():
    s=Thing((-2.92,2.18,0)); r=s.root; wh=mat('Enamel',(.78,.79,.78),.2,Coat_Weight=.6); ch=mat('WChrome',(.75,.75,.77),.2,1.); dk=mat('WDark',(.02,.02,.022),.4); boxes([((-.31,-.31,.02),(.31,.31,.90))],wh,'wbody',.03,r); boxes([((-.29,-.325,.74),(.29,-.30,.87))],dk,'wpanel',.006,r)
    o=lathe([(.235,0),(.245,.02),(.225,.045),(.18,.05),(.175,.02)],ch,40,'ring',r,False); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.31,.42); q=lathe([(.0,0),(.19,0),(.19,.004),(.0,.02)],mat('WGlass',(.02,.03,.04),.05),32,'glass',r); q.rotation_euler=(math.pi/2,0,0); q.location=(0,-.312,.42)
    s.eyes=Eyes(r,(0,-.335,.42),0,.155,(.95,.9,.25),dk,True); return s
def stove():
    s=Thing((.66,2.26,0)); e=ph('electric_stove',(0,0,0),0,1.12); e.parent=s.root; hot=glow('Oven',(1.,.25,.04),4.); door=[c for c in e.children if c.name.startswith('door_top')]
    c=boxes([((-.21,-.245,.37),(.21,-.24,.71))],hot,'oven',0,e); piv=empty('hinge',(0,-.27,.36)); piv.parent=e
    for d in door: M=d.matrix_local.copy(); d.parent=piv; d.matrix_local=Matrix.Translation((0,.27,-.36))@M
    dk=mat('SDark',(.02,.02,.022),.4); s.eyes=Eyes(s.root,(0,-.20,1.03),.24,.085,(1.,.45,.08),dk); l=s.lamp((0,-.5,.55),(1.,.4,.1),.15)
    def mouth(f,o): piv.rotation_euler=(math.radians(62)*o,0,0); piv.keyframe_insert('rotation_euler',frame=f); l.energy=30*o; l.keyframe_insert('energy',frame=f)
    s.mouth=mouth; return s
def microwave():
    s=Thing((-1.80,2.24,CT)); e=ph('vintage_microwave',(0,0,0),0,.56); e.parent=s.root; s.eyes=Eyes(s.root,(-.06,-.225,.15),.20,.055,(.8,.35,1.),mat('MDark',(.02,.02,.022),.4)); return s
def kettle():
    s=Thing((1.28,2.10,CT)); e=ph('vintage_electric_kettle',(0,0,0),205,1.); e.parent=s.root; s.eyes=Eyes(s.root,(0,-.125,.13),.10,.030,(1.,.9,.3),mat('KDark',(.02,.02,.022),.4)); return s
PLUG=Vector((X1-.02,1.35,.42))   # the socket on the right wall
def plug():
    o=empty('plug'); o.rotation_mode='QUATERNION'; m=mat('PlugOr',(.80,.24,.01),.4); ch=mat('Prong',(.75,.7,.5),.25,1.); boxes([((-.09,-.045,-.045),(-.02,.045,.045))],m,'pb',.014,o); boxes([((-.022,-.025,-.004),(.03,-.015,.004)),((-.022,.015,-.004),(.03,.025,.004))],ch,'prong',.001,o); tube([(-.09,0,0),(-.15,0,-.005)],.016,m,10,'boot',o); return o
class Kitchen:
    def __init__(s,front=True,doors=None):
        s.fl=texmat('Floor','checkered_pavement_tiles',1.9,(1.75,1.65,1.45),rough=.22,bump=.35,stain=(.85,1.08)); wall=texmat('Wall','painted_plaster_wall',2.5,(1.0,.86,.56),bump=.4); tile=texmat('Tile','square_tiled_wall',1.3,(1.0,1.02,.98),rough=.18); wood=mat('CabPaint',(.42,.13,.075),.38,Coat_Weight=.3); top=texmat('Top','marble_tiles',1.6,(.95,.93,.88),rough=.2,bump=.1); wh=mat('Trim',(.80,.77,.68),.45); ch=mat('Knob',(.75,.62,.35),.25,1.); dk=mat('Kick',(.02,.02,.02),.7); night=glow('Night',(.02,.045,.12),1.); ce=mat('Ceil',(.80,.77,.70),.9)
        box((X0,Y0-1,-.05),(X1,Y1,0),s.fl,'floor'); box((X0,Y0,H),(X1,Y1,H+.05),ce,'ceil')
        box((X0-.1,Y0,0),(X0,Y1,H),wall,'wl'); box((X1,Y0,0),(X1+.1,Y1,H),wall,'wr')
        # back wall with a window over the sink
        wx0,wx1,wz0,wz1=-1.45,-.95,1.25,2.15; wx0,wx1=-1.42,-.38
        for lo,hi in(((X0,0),(wx0,H)),((wx1,0),(X1,H)),((wx0,0),(wx1,wz0)),((wx0,wz1),(wx1,H))): box((lo[0],Y1,lo[1]),(hi[0],Y1+.1,hi[1]),wall,'wb')
        box((wx0,Y1+.3,wz0),(wx1,Y1+.31,wz1),night,'night'); boxes([((wx0-.07,Y1-.03,wz0-.07),(wx1+.07,Y1+.05,wz0),0),((wx0-.07,Y1-.03,wz1),(wx1+.07,Y1+.05,wz1+.07),0),((wx0-.07,Y1-.03,wz0),(wx0,Y1+.05,wz1),0),((wx1,Y1-.03,wz0),(wx1+.07,Y1+.05,wz1),0),(((wx0+wx1)/2-.018,Y1+.02,wz0),((wx0+wx1)/2+.018,Y1+.05,wz1),0),((wx0,Y1+.02,1.68),(wx1,Y1+.05,1.715),0)],wh,'frame',.006)
        moon=mesh('moon',[(-.72+.085*math.cos(6.283*k/28),Y1+.29,1.93+.085*math.sin(6.283*k/28)) for k in range(28)],[tuple(range(28))],glow('Moon',(.95,.93,.78),5.),False)
        cur=mat('Curtain',(.70,.10,.07),.9)
        for sx,a in((1,wx0-.06),(-1,wx1+.06)):
            n=26; mesh('curtain',[(a+sx*(.30*i/n)*(1-.35*(1-j/8)),Y1-.06-.018*math.sin(i*1.5),1.20+1.0*j/8) for j in range(9) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],cur)
        tube([(wx0-.15,Y1-.07,2.22),(wx1+.15,Y1-.07,2.22)],.011,ch,8)
        box((X0,Y1-.008,CT),(1.5,Y1,wz0-.07),tile,'splash')
        def base(a,b,n):
            boxes([((a,1.98,.10),(b,Y1,CT-.035),0),((a,2.04,0),(b,Y1,.10),1)],[wood,dk],'base',.004); box((a-.01,1.94,CT-.035),(b+.01,Y1,CT),top,'top',.008); q=(b-a)/n
            boxes([((a+q*i+.015,1.962,.14),(a+q*(i+1)-.015,1.985,.66)) for i in range(n)]+[((a+q*i+.015,1.962,.69),(a+q*(i+1)-.015,1.985,.86)) for i in range(n)],wood,'doors',.008)
            for i in range(n):
                for x,z in((a+q*(i+.5),.775),(a+q*(i+(.82 if i%2==0 else .18)),.58)): k=prim('sph',V((x,1.945,z)),(.032,.036,.032),ch,bevel=0)
        base(-2.58,.32,6); base(1.00,1.52,1)
        # wall cupboards with doors that can fly open
        s.doors=[]
        for a,b in((-2.62,-1.62),(-.10,1.50)):
            zb=1.60; boxes([((a,2.28,zb),(b,Y1,2.36),0)],[wood],'upper',.004); box((a+.02,2.272,zb+.02),(b-.02,2.279,2.34),dk,'dark'); n=round((b-a)/.5); q=(b-a)/n
            for i in range(n):
                left=i%2==0; e=empty('cd',(a+q*i+.01 if left else a+q*(i+1)-.01,2.268,0)); w=q-.02; lo,hi=(0,w) if left else (-w,0); boxes([((lo,-.022,zb+.01),(hi,0,2.35))],wood,'cdoor',.006,e); boxes([((lo+.07,-.026,zb+.08),(hi-.07,-.02,2.28))],mat('CabPanel',(.34,.10,.06),.4) if not bpy.data.materials.get('CabPanel') else bpy.data.materials['CabPanel'],'panel',.004,e); k=prim('sph',V((0,0,0)),(.03,.034,.03),ch,bevel=0); k.parent=e; k.location=(w-.05 if left else -w+.05,-.04,zb+.10); s.doors.append((e,-1 if left else 1))
        # tap, clock, pans, plant, trim
        tube([(-.90,2.45,CT),(-.90,2.45,CT+.25),(-.90,2.40,CT+.31),(-.90,2.30,CT+.31),(-.90,2.27,CT+.25)],.014,mat('Tap',(.75,.75,.77),.15,1.),10,'tap'); box((-1.15,2.10,CT-.0),(-.65,2.42,CT+.003),mat('Sink',(.35,.35,.37),.3,1.),'sink')
        ph('wall_clock',(2.0,Y1-.005,2.38),0,1.); ph('wooden_cutting_board',(-1.33,2.50,CT+.16),0,.9,tilt=(78,0)) if 0 else None; ph('pot_enamel_01',(.55,2.22,.97),20,1.); ph('wicker_basket_01',(X0+.32,Y0+1.6,0),30,1.); ph('potted_plant_01',(X1-.42,Y0+.6,0),50,.95)
        box((X0,Y1-.018,0),(X0+.1,Y1,.1),wh,'sk')
        for x,sx in((X0,1),(X1,-1)): box((x,Y0,0),(x+sx*.018,Y1,.11),wh,'skirt')
        boxes([((X1-.012,1.27,.35),(X1,1.43,.49))],wh,'socket',.006)
        if front:   # a wide front doorway onto the porch
            for a,b,c,d in((X0,-1.0,0,H),(1.0,X1,0,H),(-1.0,1.0,2.25,H)): box((a,Y0-.12,c),(b,Y0,d),wall,'wf')
            boxes([((-1.08,Y0-.14,0),(-1.0,Y0+.02,2.32)),((1.0,Y0-.14,0),(1.08,Y0+.02,2.32)),((-1.08,Y0-.14,2.24),(1.08,Y0+.02,2.32))],wh,'df',.006); box((-6,Y0-7,-.06),(6,Y0-1,-.01),mat('Yard',(.02,.03,.03),.9),'yard'); box((-9,Y0-7,-1),(9,Y0-6.9,6),glow('Dusk',(.007,.018,.055),1.),'dusk'); boxes([((X0,Y0+0.0,0),(-1.08,Y0+.018,.11)),((1.08,Y0,0),(X1,Y0+.018,.11))],wh,'sk2')
            fr=mat('Frame',(.30,.16,.06),.5); pic=mat('Pic',(.25,.40,.45),.7)
            for x,z,w,h in((-2.3,1.6,.5,.38),(-1.55,1.75,.28,.36),(1.75,1.65,.42,.55)): boxes([((x-w/2,Y0,z-h/2),(x+w/2,Y0+.025,z+h/2),0),((x-w/2+.035,Y0+.02,z-h/2+.035),(x+w/2-.035,Y0+.028,z+h/2-.035),1)],[fr,pic],'pic',0)
        s.fridge=fridge(); s.toaster=toaster(); s.washer=washer(); s.stove=stove(); s.microwave=microwave(); s.kettle=kettle(); s.all=dict(fridge=s.fridge,toaster=s.toaster,washer=s.washer,stove=s.stove,microwave=s.microwave,kettle=s.kettle)
    def lights(s,fr,fps,level=lambda t:1.,haunt=lambda t:0.):
        L=[]
        def area(at,tgt,size,e,col,k): l=bpy.data.lights.new('A','AREA'); l.shape='DISK'; l.size=size; l.color=col; o=link(bpy.data.objects.new('A',l)); o.location=at; o.rotation_euler=(V(tgt)-V(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; L.append((l,e,k))
        area((-.2,.3,H-.06),(-.2,.3,0),.7,75,(1.,.80,.55),'w'); area((-.6,-2.0,H-.06),(-.6,-2.0,0),.7,45,(1.,.80,.55),'w'); area((-.9,Y1+.25,1.75),(-.6,-1.,.6),.5,14,(.45,.62,1.),'c'); area((0,Y0+.2,2.2),(0,1.5,1.),1.2,16,(.55,.7,1.),'c'); area((1.6,-.2,2.5),(FX,FY,1.),.8,26,(.30,1.,.75),'h'); area((-2.6,.6,2.4),(-1.,2.,1.),.8,20,(.55,.35,1.),'h')
        d=lathe([(.20,0),(.22,.03),(.16,.07),(.03,.08)],glow('LampG',(1.,.86,.62),3.),32,'lamp'); d.location=(-.2,.3,H-.085); d.visible_shadow=False
        for f in fr:
            t=(f-1)/fps
            for l,e,k in L: l.energy=e*(level(t) if k=='w' else 1. if k=='c' else haunt(t)); l.keyframe_insert('energy',frame=f)
        n=bpy.data.materials['LampG'].node_tree; q=n.nodes['Principled BSDF'].inputs['Emission Strength']
        for f in fr: q.default_value=.05+3*level((f-1)/fps); q.keyframe_insert('default_value',frame=f)
