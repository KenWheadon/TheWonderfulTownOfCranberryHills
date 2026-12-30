"""OFF THE TABLE: what is offered, and what washes it away.  card(): a folded card that stands up; plate(): a name plate; lamp(): his lamp, with its price tag;
house(): the Zebra's house, the real one, small enough for a table; Curtain: slime running off the front edge; lot(): where the house used to be."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, goods as GD, setpieces as SP, office as O, gear as G, slime as SL
from base import box, boxes, mat, lathe, mesh, tube, empty
from people import prim, link
V=Vector; pi=math.pi
from deal import TZ,TX0,TX1,TY,root,into,gold
def card(lines,w=.27,h=.185,cross=None):
    """lines=[(text, z, size, 'k' or 'r')]; the same on both sides. The foot is at z=0, it faces -Y"""
    c=mat('SignCard',(.88,.86,.78),.7); ink=dict(k=mat('SignInk',(.02,.02,.025),.6),r=mat('SignRed',(.70,.02,.02),.5)); a=math.radians(13); L=[]
    for s in(-1,1):
        q=empty('leaf',(0,s*h*math.sin(a),0),0 if s<0 else 180); q.rotation_mode='XYZ'; o=box((-w/2,-.002,0),(w/2,.002,h),c,'cd',.001); L_=[o]
        for t,z,sz,k in lines: L_.append(SP.text(t,(0,-.0032,z),sz,ink[k],(90,0,0),.0004))
        if cross: z,l=cross; b=box((-l/2,-.0045,z-.005),(l/2,-.0036,z+.005),ink['r'],'x'); L_.append(b)
        for p in L_: p.parent=q
        q.rotation_euler=(-a,0,0 if s<0 else pi); L.append(q)
    return into(root('card'),L)
offer=lambda:card([('OFFER',.135,.052,'k'),('$20',.058,.098,'r')])
offer2=lambda:card([('$20',.140,.050,'k'),('$1,000,000',.062,.050,'r')],w=.30,cross=(.140,.12))
def plate(t1,t2=None,w=.46):
    k=mat('PlateK',(.012,.012,.014),.3); br=mat('PlateB',(.95,.68,.28),.25,.9); h=.135 if t2 else .085; L=[box((-w/2,-.035,0),(w/2,.035,.014),k,'pb',.003),box((-w/2+.006,-.012,.012),(w/2-.006,.006,h),k,'pf',.004)]
    L.append(SP.text(t1,(0,-.0135,h-.045 if t2 else h/2+.006),.058 if t2 else .050,br,(90,0,0),.001))
    if t2: L.append(SP.text(t2,(0,-.0135,.040),.038,br,(90,0,0),.001))
    return into(root('plate'),L)
def lamp(tag='FOR SALE',k=.62):
    import loot as LT
    t=LT.lamp(); e=root('lampr'); t.root.parent=e; t.root.scale=(k,)*3; t.on(1,.62); c=mat('SignCard',(.88,.86,.78),.7); r=mat('SignRed',(.70,.02,.02),.5); q=empty('tag',(0,-.182,.325),0); L=[box((-.115,-.002,-.150),(.115,.002,-.035),c,'tg',.002)]
    L+=[SP.text(x,(0,-.0032,z),.044,r,(90,0,0),.0004) for x,z in((tag,-.092),)] if len(tag)<7 else [SP.text(x,(0,-.0032,z),.046,r,(90,0,0),.0004) for x,z in zip(tag.split(),(-.066,-.118))]
    L+=[tube([(0,0,-.036),(0,.006,.03)],.0014,mat('SignInk',(.02,.02,.025),.6),6)]
    for o in L: o.parent=q
    q.parent=e; return e
# ------------------------------------------------------------------ the house
def siding(name,col,pitch=.17):
    """boards, measured on the thing itself, so that they move with it"""
    m=mat(name,col,.55,Coat_Weight=.15); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Object'],s.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=pitch; L.new(s.outputs[2],q.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='FRACT'; L.new(q.outputs[0],f.inputs[0])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.16; r.inputs[3].default_value=.35; r.inputs[4].default_value=1.; L.new(f.outputs[0],r.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*col,1); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],N['Principled BSDF'].inputs['Base Color']); return m
def gable(x0,x1,y0,y1,z,rise,m,over=.35):
    c=(x0+x1)/2; P=[]
    for y in(y0-over,y1+over*.5): P+=[(x0-over,y,z-.12),(c,y,z+rise),(x1+over,y,z-.12)]
    o=mesh('roof',P,[(0,1,4,3),(1,2,5,4)],m,False); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.14; return o
def window(x,y,z,w,h,glow,tr):
    return [box((x-w/2,y-.02,z),(x+w/2,y+.01,z+h),glow),boxes([((x-w/2-.09,y-.07,z-.09),(x+w/2+.09,y,z)),((x-w/2-.09,y-.07,z+h),(x+w/2+.09,y,z+h+.09)),((x-w/2-.09,y-.07,z),(x-w/2,y,z+h)),((x+w/2,y-.07,z),(x+w/2+.09,y,z+h)),((x-.02,y-.05,z),(x+.02,y,z+h)),((x-w/2,y-.05,z+h*.52),(x+w/2,y,z+h*.52+.04))],tr,'win',.006)]
def neon(txt,at,size,col,emit=7): return SP.text(txt,at,size,mat('Neon'+txt,col,.4,emit=emit),(90,0,0),.02)
def house(k=.078):
    """the front of it is as in Nobody in My House; the middle of its floor is the origin, and it faces -Y"""
    e=root('house'); q=empty('hin',(0,0,0),0); D=5.0; pur=siding('SidP',(.30,.07,.46)); gd=mat('YGold',(.95,.62,.18),.25,1.); wh=mat('YWhite',(.78,.74,.68),.5); roof=mat('Roof',(.050,.038,.060),.7); glow=mat('Glow',(1.,.62,.28),.4,emit=3.2); L=[]
    L.append(boxes([((-4.6,0,0),(-.63,D,3.3)),((.63,0,0),(4.6,D,3.3)),((-.63,.2,0),(.63,D,3.3)),((-.63,0,2.15),(.63,.2,3.3))],pur)); L.append(gable(-4.6,4.6,0,D,3.3,2.2,roof)); L+=[mesh('gab',[(-4.6,y,3.3),(4.6,y,3.3),(0,y,5.5)],[(0,1,2)],pur,False) for y in(0,D)]
    L.append(boxes([((-4.62,-.05,3.2),(4.62,.02,3.34)),((-4.66,-.06,0),(-4.5,.05,3.3)),((4.5,-.06,0),(4.66,.05,3.3)),((-.75,-.07,0),(-.63,.2,2.27)),((.63,-.07,0),(.75,.2,2.27)),((-.75,-.07,2.15),(.75,.2,2.27))],gd,'trim',.01)); L.append(box((-.63,.10,0),(.63,.16,2.15),mat('DoorP',(.16,.010,.30),.25,Coat_Weight=.6),'door')); L.append(prim('sph',V((.48,.06,1.02)),(.14,.14,.14),gd))
    for x in(-2.7,2.7): L+=window(x,0,1.0,1.5,1.35,glow,gd)
    L+=window(0,0,3.85,.7,.7,glow,gd)
    for x in(-1.12,1.12): o=lathe([(.11,0),(.11,.12),(.075,.16),(.065,1.4),(.068,2.5),(.10,2.56),(.12,2.62)],wh,24); o.location=(x,-.65,0); L.append(o); L.append(prim('sph',V((x*.80,-.10,1.95)),(.17,.17,.20),mat('PorchL',(1.,.72,.40),.4,emit=9)))
    L.append(box((-1.4,-.9,2.62),(1.4,0,2.78),gd,bevel=.02)); L.append(box((-2.0,-.90,2.80),(2.0,-.84,3.62),mat('SignB',(.012,.010,.014),.3))); L.append(neon('MY HOUSE',(0,-.93,3.0),.66,(1.,.05,.45))); L.append(box((-1.5,-1.0,-.02),(1.5,0,.06),mat('StepC',(.45,.43,.40),.8)))
    L.append(box((1.9,1.6,4.3),(2.6,2.3,6.2),mat('Chim',(.30,.09,.06),.8)))
    for o in L: o.parent=q
    q.scale=(k,)*3; q.location=(0,-D/2*k,0); q.parent=e; return e
HOUSE_W=9.2*.078
def money(n=7,seed=1):
    """a raft of bundles"""
    import deal as DL; r=random.Random(seed); e=root('raft'); L=[]
    for i in range(n): w=DL.wad(); w.location=(r.uniform(-.13,.13),r.uniform(-.09,.09),.021*(i//4)); w.rotation_euler=(r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(0,6.3)); L.append(w)
    return into(e,L)
# ------------------------------------------------------------------ slime over the edge
pond=lambda:SL.snot('SnotPool',(.36,.46,.040),(.23,.32,.020),(.56,.60,.14),6.5)
class Curtain:
    """slime running down from the front edge of the table to the floor. amount(X,t): 0..1 along the edge"""
    def __init__(s,R,amount,x0=TX0+.02,x1=TX1-.02,res=.0075,rows=80,y=-TY-.004,top=TZ+.006,m=None):
        s.x=np.linspace(x0,x1,int((x1-x0)/res)+1); s.a=amount; s.y,s.top=y,top; n,k=len(s.x),rows; s.v=np.linspace(0,1,k); F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)]; s.d=SL.Dyn('curtain',n*k,F,m or pond()); s.t0=np.full(n,9e9); s.last=-1; R.tick.append(s.tick)
    def tick(s,t):
        x=s.x; a=np.clip(s.a(x,t),0,1); A=np.zeros(len(x))       # when did it start here?  looked up again each time, so any picture can be made first
        for q in np.linspace(0,t,40): A=np.maximum(A,(np.clip(s.a(x,q),0,1)>.08)*(t-q))
        A=np.maximum(A,(np.clip(s.a(x,-1),0,1)>.08)*(t+1.6)); f=.5+.5*np.sin(x*37+2.2*np.sin(x*15+1)); g=.5+.5*np.sin(x*83+1.7*np.sin(x*29)); col=.65*f+.35*g       # it runs in tongues, not in a sheet
        e=np.sqrt(np.clip(a,0,1)); L=(.06+.62*A+.9*A*A)*(.25+1.0*col)*e*(A>0); X=np.repeat(x[:,None],len(s.v),1); lip=.10; Vv=s.v[None]; r=np.clip((Vv-lip)/(1-lip),0,1); D=r*np.minimum(L,s.top+.05)[:,None]
        q=X+.012*np.sin(D*7-t*2.2+X*21)+.006*np.sin(D*19-t*4); ridge=.5+.5*np.sin(q*52+1.9*np.sin(q*19+.6)); ridge=.7*ridge**1.4+.3*(.5+.5*np.sin(q*127+2*np.sin(q*41))); blob=np.exp(-((((D*2.3-t*1.25+.37*np.sin(X*61))%1.)-.5)/.16)**2)
        tip=np.sqrt(np.clip((np.minimum(L,3)[:,None]-D)*16,0,1)); th=(.004+.050*ridge*(.55+.45*e[:,None])+.016*blob*ridge)*tip*(1-.35*r)+.018*np.exp(-((L[:,None]-D-.035)/.022)**2)*(L>.03)[:,None]
        hole=np.clip((ridge-(.05+.55*np.clip(D/.7,0,1)*(1.05-.75*e[:,None])))/.10,0,1); w=np.clip((a-.03)/.10,0,1)[:,None]*np.where(Vv<lip,1,hole); on=(L>.004)[:,None]&(w>.02)
        u=np.clip(Vv/lip,0,1); th=th*np.clip(w,0,1); Y=np.where(Vv<lip,s.y+.06*(1-u)-th*np.sin(u*pi/2),s.y-th); Z=np.where(Vv<lip,s.top+.011*np.cos(u*pi/2)*np.clip(w*3,0,1)-.004,s.top-.004-D)
        Y=np.where(on,Y,s.y+.03); s.d.set(np.stack([X,Y,Z],-1).reshape(-1,3))
# ------------------------------------------------------------------ outside
def sky():
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; t=w.node_tree; N,L=t.nodes,t.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Generated'],s.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0.; e[0].color=(1.,.66,.42,1); e[1].position=.62; e[1].color=(.16,.30,.62,1); q=e.new(.16); q.color=(.86,.62,.58,1); L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=.85; w.cycles.sampling_method='NONE'
def lot(plot=True):
    """his front garden, exactly as it was, and a rectangle where the house stood"""
    sky(); r=random.Random(2); gr=O.noisemat('GrassG',(.050,.105,.020),(.105,.19,.040),7,.95); wk=O.noisemat('WalkG',(.40,.38,.35),(.52,.50,.46),14,.9); dirt=O.noisemat('Dirt',(.085,.050,.030),(.17,.105,.062),6,.95,bump=.6); asp=O.noisemat('AsphG',(.050,.050,.055),(.085,.085,.09),40,.95); con=mat('ConG',(.50,.48,.45),.85); wh=mat('YWhite',(.78,.74,.68),.5); gd=mat('YGold',(.95,.62,.18),.25,1.)
    box((-40,-2.0,-.3),(40,40,-.03),gr); box((-40,-3.9,-.3),(40,-2.0,0),wk); box((-40,-30,-.4),(40,-3.9,-.14),asp); box((-.75,-2.0,-.2),(.75,2.2,.0),wk,bevel=.01);
    if plot: box((-4.7,3.0,-.2),(4.7,8.1,-.022),dirt)
    box((-1.25,2.2,-.1),(1.25,3.0,.10),con,bevel=.012)
    if plot: boxes([((-4.75,2.94,-.1),(-1.25,3.06,.03)),((1.25,2.94,-.1),(4.75,3.06,.03)),((-4.75,8.0,-.1),(4.75,8.12,.03)),((-4.75,3,-.1),(-4.63,8.1,.03)),((4.63,3,-.1),(4.75,8.1,.03))],con,'foot',.004)
    box((-.45,2.32,.10),(.45,2.85,.118),mat('MatD',(.10,.05,.03),.95)); SP.text('MINE',(0,2.48,.121),.22,mat('MatT',(.85,.62,.2),.8),(0,0,0),.002)
    for x,y,h in() if not plot else((1.9,4.6,.5),(-2.2,5.4,.35)): tube([(x,y,-.05),(x,y,h),(x+.10,y,h+.07)],.03,mat('PipeC',(.55,.28,.14),.3,.9),10)
    P=[];F=[]
    for i in range(26000):
        x=r.uniform(-9,9); y=r.uniform(-1.98,8.4) if abs(x)>4.8 or not plot else r.uniform(-1.98,2.92)
        if abs(x)<.80: continue
        a=r.uniform(0,6.28); l=r.uniform(.05,.12); k=len(P); dx,dy=.007*math.cos(a),.007*math.sin(a); tx,ty=r.gauss(0,.03),r.gauss(0,.03); P+=[(x-dx,y-dy,-.03),(x+dx,y+dy,-.03),(x+tx,y+ty,l-.03)]; F.append((k,k+1,k+2))
    mesh('blades',P,F,mat('Blade',(.12,.22,.045),.7),False)
    fn=[]
    for sx in(-1,1):
        for i in range(40): x=sx*(1.0+.16*i); fn+=[((x-.045,-1.86,0),(x+.045,-1.83,.62)),((x-.03,-1.86,.62),(x+.03,-1.83,.68))]
        fn+=[((min(sx*.95,sx*7.4),-1.83,z),(max(sx*.95,sx*7.4),-1.80,z+.07)) for z in(.18,.46)]
    boxes(fn,wh,'fence',.004)
    e=empty('mail',(1.35,-2.25,0),0); bk=mat('MailB',(.012,.010,.012),.35); ws=mat('MailW',(.80,.77,.72),.35); box((-.045,-.045,0),(.045,.045,1.0),gd,parent=e); boxes([((-.11,-.25+.0625*i,1.0),(.11,-.25+.0625*(i+1),1.22),i%2) for i in range(8)],[ws,bk],'mailbox',.004,e); SP.text('Z',(1.35,-2.505,1.05),.16,gd,(90,0,0),.004)
    roof=mat('Roof',(.060,.045,.050),.8); glow=mat('Glow2',(1.,.70,.40),.4,emit=.9)
    for i,(x,c) in enumerate(((-13.2,(.38,.46,.50)),(13.2,(.58,.46,.28)))):
        m=siding(f'Sid{i}',c); box((x-4.2,3.4,0),(x+4.2,8,3.),m); gable(x-4.2,x+4.2,3.4,8,3.,1.9,roof); mesh('gab',[(x-4.2,3.4,3.),(x+4.2,3.4,3.),(x,3.4,4.8)],[(0,1,2)],m,False); [window(x+q,3.4,1.,1.2,1.2,glow if q<0 else mat('WinD',(.03,.04,.06),.1),wh) for q in(-2.4,2.4)]; box((x-.5,3.33,0),(x+.5,3.4,2.1),wh)
    for x,c in((-9,(.52,.30,.24)),(3.5,(.34,.44,.30)),(15,(.50,.48,.44))):
        m=siding(f'Far{x}',c); box((x-4,-20,0),(x+4,-15,3.),m); gable(x-4,x+4,-20,-15,3.,1.9,roof); mesh('gab',[(x-4,-15,3.),(x+4,-15,3.),(x,-15,4.8)],[(0,1,2)],m,False); [box((x+q-.6,-15.02,1.),(x+q+.6,-14.97,2.2),glow) for q in(-2.4,2.4)]; box((x-.5,-15.02,0),(x+.5,-14.96,2.1),wh)
    box((-40,-15,-.3),(40,-12.6,-.03),gr)
    rr=random.Random(5); lf=mat('Tree',(.055,.11,.035),.9)
    for x,y,h in((-8.2,9,5.2),(8.4,10,5.8),(-19,12,7),(20,12,7),(-4,16,7),(3.5,17,8),(0,21,7),(-3.2,-17,7),(9.4,-18,8)):
        tube([(x,y,0),(x+.1,y,h*.5)],[.16,.10],mat('Bark',(.08,.05,.035),.9),8); P=[];F=[]
        for i in range(2600): a=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized()*(rr.uniform(.6,1)**.4); c=V((x,y,h*.68))+V((a.x*h*.26,a.y*h*.26,a.z*h*.36)); u=V((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized(); w=u.orthogonal().normalized(); k=len(P); s=h*.028; P+=[tuple(c-u*s),tuple(c+w*s*.6),tuple(c+u*s),tuple(c-w*s*.6)]; F.append((k,k+1,k+2,k+3))
        mesh('leaves',P,F,lf,False)
    l=bpy.data.lights.new('sun','SUN'); l.energy=2.6; l.color=(1,.80,.58); l.angle=.04; o=link(bpy.data.objects.new('sun',l)); o.rotation_euler=(math.radians(58),0,math.radians(-38))
import deal as DL
PROPS=dict(DL.PROPS,offer=offer,offer2=offer2,negotiator=lambda:plate('NEGOTIATOR','for the Zebra'),meh=lambda:plate('BUSINESS MEH',None,.40),lamp=lamp,sold=lambda:lamp('SOLD'),house=house,raft=money,raft2=lambda:money(6,4))
