"""DRY CLEAN ONLY: customers at Tracksuit Suits. The shop, the crab and the eel are trk.py's. This adds the customers (Pig Man muddy, washed, pressed and in a tracksuit; Cheeto Clown; Granny), the sign, the dry cleaner's rail under the ceiling, and the props.
MAKE[letter](d) builds a person for film.py: p Pig Man, k Cheeto Clown, g Granny. place() is the shop with our things in it, extras() plays everything that moves."""
import bpy, math, random, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, gear as G, people as Q, folk as FO, v3, trk, tracksuit as TS, people as PE
from base import box, lathe, mesh, tube, empty
from people import mat, prim, link, fabric, attr
from motion import smooth, curve
from trk import COLS, FAT, INTER, M_, words, under, view, suit, glass, new, hanger, XW, YB, HANG, frozen, XW
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; R_=lambda a,x:Matrix.Rotation(a,4,x); D2=math.radians
SETS=('track',); KEEP={}; EXPO=dict(track=.25)
COLS.setdefault('white',(.80,.79,.76)); CHEETO=(.86,.20,.006); MUD=(.085,.045,.020)
RZ,RY=2.56,.95          # the dry cleaner's rail: height and how far back
# ------------------------------------------------------------------ paint over whatever a material has
def over(m,col,fac,rough=None,coat=None):
    """fac(N,L,tree)->socket 0..1"""
    t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; i=p.inputs['Base Color']; s=fac(N,L,t); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(s,x.inputs[0])
    if i.links: L.new(i.links[0].from_socket,x.inputs[6])
    else: x.inputs[6].default_value=i.default_value
    x.inputs[7].default_value=(*col,1); L.new(x.outputs[2],i)
    if rough is not None:
        r=N.new('ShaderNodeMapRange'); L.new(s,r.inputs[0]); r.inputs[3].default_value=p.inputs['Roughness'].default_value; r.inputs[4].default_value=rough; L.new(r.outputs[0],p.inputs['Roughness'])
    if p.inputs['Metallic'].links: pass
    return m
def splat(level,soft=.05,scale=9,drops=True):
    """mud: solid below a height of the resting body, splashes above it"""
    def f(N,L,t):
        a=attr(t); q=N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=4; L.new(a.outputs['Vector'],n.inputs[0])
        h=N.new('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; L.new(n.outputs[0],h.inputs[0]); h.inputs[1].default_value=-.62; L.new(q.outputs[2],h.inputs[2]); r=N.new('ShaderNodeMapRange'); L.new(h.outputs[0],r.inputs[0]); r.inputs[1].default_value=level-.31+soft; r.inputs[2].default_value=level-.31; return r.outputs[0]
    return f
def dust(h,keys):
    """orange finger marks that grow together. Returns the node whose value is the amount, 0..1"""
    vals=[]
    def f(N,L,t):
        a=attr(t); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n.inputs[0]); v=N.new('ShaderNodeValue'); vals.append(v); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; L.new(v.outputs[0],q.inputs[0]); q.inputs[1].default_value=1.25; L.new(n.outputs[0],q.inputs[2]); r=N.new('ShaderNodeMapRange'); L.new(q.outputs[0],r.inputs[0]); r.inputs[1].default_value=.72; r.inputs[2].default_value=.92; return r.outputs[0]
    return f,vals
# ------------------------------------------------------------------ people
def trackify(h,c,ease=.006):
    """a tracksuit on a person who has the two pieces"""
    return TS.finish(h,suit(c) if isinstance(c,str) else c,ease)
def pig(d):
    w=d.get('wear','overalls')
    if w=='track':
        TS.packs(); h=FO.pig(TS.DRESS+[('shoes_shoes02',FO.sneaker((.62,.03,.025)),None)],light=True); trackify(h,d.get('suit','blue'),.008)
    elif w=='trunks': import wpig; h=wpig.pig(light=True,wet=1,hat=d.get('cap',True))
    else:
        h=FO.pig(light=True); g=h.ground
        if d.get('mud'):
            for k,o in h.parts.items():
                if k.startswith(('outfit','shoes')): [over(m,MUD,splat(g+.40 if k.startswith('outfit') else g+.60),.55) for m in o.data.materials]
        else:
            for k,o in h.parts.items():
                if k.startswith('shoes'): [setattr(m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'],'default_value',.7) for m in o.data.materials]
    h.sk_mouth=h.mouth; return h
def clown(d):
    """Cheeto Clown, his own head, hands and shoes, in a white tracksuit that does not stay white"""
    import oldcast as K
    TS.packs(); h=K.clown(light=True); h.parts['outfit'].hide_render=True
    for k in list(h.parts):
        if k.startswith('pom'): h.parts[k].hide_render=True
    h.garments={}; h.puff={}
    from people import read_pack
    for n,mk,_ in TS.DRESS: m,a=read_pack(f'{h.data}/proxies/{n}.pack'); PE.Person.garment(h,n,mk,None,m,a)
    c=suit('white').copy(); f,v=dust(h,None); over(c,CHEETO,f); h.dust=v; trackify(h,c,.012)
    for o in (h.parts['outfit_track_top'],h.parts['outfit_track_pants']): o.parent=h.rig
    return h
def sk(h):
    if not hasattr(h,'sk_mouth'): h.sk_mouth=h.mouth if hasattr(h,'mouth') else K_mouth(h)
    return h
def K_mouth(h):
    c=h.K['corner']; return V((0,c[1]-.02,c[2]))
MAKE=dict(p=pig,k=lambda d:sk(clown(d)),g=v3.granny)
# ------------------------------------------------------------------ things
def sign():
    """on the back wall, over the jars"""
    w=M_('SignW',(.90,.88,.82),.6); r=M_('SignR',(.55,.008,.012),.4); x,z=2.42,1.86
    box((x-.50,YB-.035,z-.36),(x+.50,YB-.004,z+.36),r,'frame',.006); box((x-.47,YB-.042,z-.33),(x+.47,YB-.03,z+.33),w,'plate',.004)
    for s,dz,h in(('DRY CLEAN',.13,.17),('ONLY',-.05,.17)): words(s,(x,YB-.046,z+dz-.01),h,r,depth=.004)
    words('THIS MEANS YOU',(x,YB-.046,z-.235),.078,M_('InkS',(.02,.02,.022),.6),font=INTER,depth=.002)
FLAPS=[]
def track(W):
    """the rail the dry cleaner's sends things over on"""
    FLAPS.clear(); st=M_('Chrome',(.75,.75,.78),.18,1.); y=W.get('railx',RY); box((-XW,y-.03,RZ+.02),(XW,y+.03,RZ+.06),M_('RailG',(.20,.21,.23),.4,.6),'track'); tube([(-XW,y,RZ),(XW,y,RZ)],.012,st,10,'rail')
    for i in range(7): x=-2.7+i*.9; box((x-.012,y-.012,RZ+.05),(x+.012,y+.012,3.2),st,'hang')
    for sx in(-1,1):       # the two flaps it goes through
        x=sx*(XW-.004); box((x-.01,y-.42,.55),(x+.01,y+.42,RZ+.16),M_('Flap0',(.008,.009,.011),.9),'dark')
        for k in(-1,1):
            e=empty('flapE'); q=under(box((-.006,-.205,-(RZ+.16-.56)),(.006,.205,0),M_('Flap',(.030,.034,.045),.5),'flap',.004),e); e.matrix_world=Tr((x-sx*.012,y+k*.21,RZ+.16)); FLAPS.append((sx,k,e))
def tag(txt='$19',w=.15,h=.095,c=(.92,.90,.84)):
    """a card on a string. Its eyelet is the origin, it faces -Y and hangs down"""
    e=empty('tag'); e.rotation_mode='QUATERNION'; p=M_('Card'+txt,c,.7); k=M_('InkT',(.02,.02,.022),.6); under(box((-w/2,-.002,-h-.075),(w/2,.002,-.075),p,'card',.004),e); under(tube([(0,0,0),(.004,-.004,-.04),(0,-.001,-.082)],.0013,M_('String',(.75,.70,.60),.9),5,'string'),e)
    o=words(txt,(0,-.0035,-.075-h*.52),h*.72 if len(txt)<4 else h*.42,k,depth=.0008); o.parent=e; return e
def twenty():
    """a folded note. Flat in XZ, faces -Y"""
    e=empty('twenty'); e.rotation_mode='QUATERNION'; g=M_('Note',(.25,.40,.22),.75); d=M_('NoteD',(.035,.10,.045),.8); under(box((-.078,-.0012,-.034),(.078,.0012,.034),g,'note'),e)
    for x,z,a,b in((0,.029,.070,.0016),(0,-.029,.070,.0016),(-.070,0,.0016,.029),(.070,0,.0016,.029)): under(box((x-a,-.0018,z-b),(x+a,-.001,z+b),d,'line'),e)
    o=words('20',(0,-.002,0),.045,d,depth=.0004); o.parent=e; return e
def cheeto(seed=0,L=.060):
    r=random.Random(seed); n=12; P=[(.006*sin(i*.9+seed),L*(i/(n-1)-.5),.010*sin(i/(n-1)*pi)) for i in range(n)]; rr=[(.0105+.003*r.random())*math.sqrt(max(.06,1-(2*i/(n-1)-1)**4)) for i in range(n)]; m=M_('Cheeto',(.92,.24,.008),.75); return tube(P,rr,m,9,'cheeto')
def snackbag():
    """a bag of Cheetos, upright, open at the top. No lettering but CRONCH"""
    import wpig; b=wpig.bag_mesh(True); e=empty('snack'); e.rotation_mode='QUATERNION'
    for o in(b if isinstance(b,(list,tuple)) else [b]): (o if isinstance(o,bpy.types.Object) else link(bpy.data.objects.new('bag',o))).parent=e
    return e
def plastic():
    m=bpy.data.materials.get('DryBag')
    if m: return m
    m=glass().copy(); m.name='DryBag'; t=m.node_tree; N,L=t.nodes,t.links; g=[n for n in N if n.type=='BSDF_GLOSSY'][0]; g.inputs['Roughness'].default_value=.10; c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=1.5; L.new(c.outputs['Object'],n.inputs[0]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.9; u.inputs['Distance'].default_value=.05; L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],g.inputs['Normal'])
    w=[n for n in N if n.type=='LAYER_WEIGHT'][0]; L.new(u.outputs[0],w.inputs['Normal']); w.inputs[0].default_value=.33; a=[n for n in N if n.type=='BSDF_TRANSPARENT'][0]; a.inputs[0].default_value=(.965,.975,.98,1); return m
def garment_bag(H,w=.44,d=.27,top=.30,seed=1):
    """thin plastic over a hanging person. Origin at the neck; goes up by top, where it is gathered round the hook, and down by H"""
    r=random.Random(seed); n=72; K=34; P=[]; ph=[r.uniform(0,6.3) for _ in range(8)]
    for i in range(K+1):
        u=i/K; z=top-(top+H)*u; s=smooth(min(1,u/.085))*.93+.07; sh=1-.30*math.exp(-((z-.13)/.20)**2)
        for j in range(n):
            a=2*pi*j/n; f=1+.030*sin(a*7+ph[0]+z*3)+.022*sin(a*13+ph[1]-z*5)+.05*u*sin(a*5+ph[2]); c_,s_=cos(a),sin(a); P.append((w*s*sh*f*math.copysign(abs(c_)**.75,c_),d*s*f*math.copysign(abs(s_)**.85,s_),z))
    return mesh('plastic',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K) for j in range(n)],plastic())
def longhanger(H,at=(0,),r=.028,w=.0055,turn=0.):
    """the hanger in somebody's shoulders. Origin at the back of the neck, the hook H above it; at: one hook for each x, for a head that would hide the middle one"""
    e=empty('longhanger'); e.rotation_mode='QUATERNION'; st=M_('Chrome',(.75,.75,.78),.18,1.); under(tube([(.25,-.03,-.10),(.10,0,-.03),(0,0,.01),(-.10,0,-.03),(-.25,-.03,-.10)],.008,st,8,'hbar'),e); h=H-r
    for x in at: under(tube([(x,0,-.03 if x else 0),(x,0,h-.06),(x,0,h-.03)]+[(x+r*sin(a)*cos(turn),-r*sin(a)*sin(turn),h-r*cos(a)) for a in np.linspace(.0,pi*1.45,14)],w,st,8,'hook'),e)
    return e
# ------------------------------------------------------------------ the set and what moves in it
import crab as CB
_ci=CB.Crab.__init__
def _keep(s,*a,**k): _ci(s,*a,**k); CB.LAST=s
CB.Crab.__init__=_keep; CB.LAST=None
_zi=trk.Zip.__init__
def _blue(s,a,b,c,d,col='blue'): _zi(s,a,b,c,d,col)
trk.Zip.__init__=_blue
def place(shot,fr,T,key,hide,THING,TICK):
    W=shot.setdefault('world',{}); W.setdefault('siderack',0); trk.place(shot,fr,T,key,hide,THING,TICK); sign(); track(W)
    for xa,xb in W.get('slot',[]):       # room on the back rail
        for o in list(bpy.data.objects):
            if o.name.startswith(('hungo','hanger','hook')) and o.parent is None and abs(o.matrix_world.translation.y-2.2)<.12 and xa<o.matrix_world.translation.x<xb: bpy.data.objects.remove(o)
def neck(a,t):
    """the back of the neck of an Actor: 4x4"""
    G_,P=a.solve(t); W=a.world(t); dg=a.rig.delta_scale; p=P['Neck']; return W@Tr((p.x*dg[0],p.y*dg[1],p.z*dg[2]))
class Hold:
    """something that is where a function of the second says, also when that depends on the crab or the eel"""
    def __init__(s,o,f,t0=None,t1=None): s.o=o; s.f=f; s.t=(t0,t1); s.k=[o]+list(o.children_recursive)
    def tick(s,t):
        on=(s.t[0] is None or t>=s.t[0]) and (s.t[1] is None or t<s.t[1])
        for q in s.k: q.hide_render=not on
        if on: s.o.matrix_world=s.f(t)
def heldsuit(c):
    e=empty('heldsuit'); q=under(new('hungo2',HANG['m'],None,suit(c)),e); st=M_('Chrome',(.75,.75,.78),.18,1.); under(tube([(.17,0,-.075),(0,0,0),(-.17,0,-.075)],.006,st,8,'hang2'),e); under(tube([(0,0,0),(0,0,.045),(.018,0,.062),(0,0,.080),(-.016,0,.066)],.0035,st,6,'hoo2'),e); return e
def drop(r=.011):
    m=M_('Water',(.75,.85,.90),.03,Transmission_Weight=.9,IOR=1.33,Coat_Weight=1.); return lathe([(0,r*2.2),(r*.35,r*1.3),(r*.85,r*.35),(r,-.2*r),(r*.7,-.8*r),(0,-r)],m,name='drop')
def puddle(r=.3,seed=1):
    q=random.Random(seed); n=40; P=[(0,0,.004)]+[(r*(1+.16*sin(3*a+seed)+.10*sin(5*a+2*seed))*cos(a),.62*r*(1+.16*sin(3*a+seed)+.10*sin(5*a+2*seed))*sin(a),.0015) for a in(2*pi*i/n for i in range(n))]; return mesh('puddle',P,[(0,1+i,1+(i+1)%n) for i in range(n)],M_('WetFloor',(.10,.055,.025),.03,Coat_Weight=1.))
def prints(L):
    """muddy footprints: (x,y,yaw degrees)"""
    O=[]
    for x,y,w in L:
        m=M_('MudP',MUD,.5); e=empty('print')
        for cy,ry,rx in((-.065,.075,.048),(.085,.040,.036)): under(mesh('mudp',[(rx*cos(a),cy+ry*sin(a),.0016) for a in np.linspace(0,2*pi,22)[:-1]],[tuple(range(21))],m,False),e)
        e.matrix_world=Tr((x,y,0))@R_(D2(w),'Z'); O.append(e)
    return O
def extras(shot,A,fr,T,key,hide,THING,TICK):
    CB.LAST=None; trk.extras(shot,A,fr,T,key,hide,THING,TICK); J=[]; E=getattr(trk,'E_',None) if 'eel' in shot else None; C=CB.LAST
    for w,a in A.items():
        d=a.d
        if 'flat' in d: a.rig.delta_scale=(d.get('wide',1.),d['flat'],1.)
        if w=='k':
            f=d.get('dust',0.)
            for f_ in fr:
                for v in a.p.dust: v.outputs[0].default_value=curve(f,T(f_)) if not isinstance(f,(int,float)) else f; v.outputs[0].keyframe_insert('default_value',frame=f_)
        if 'hook' in d:                    # on a hanger
            h=longhanger(d['hook'],**d.get('hookk',{})); dy=d.get('hooky',.085); J.append((h,lambda t,a=a,dy=dy:neck(a,t)@Tr((0,dy,.02))))
        if 'bag' in d: b=garment_bag(**d['bag']); J.append((b,lambda t,a=a:neck(a,t)))
        if 'tag' in d:
            k=d['tag']; o=tag(*k.get('card',())); J.append((o,lambda t,a=a,k=k:neck(a,t)@Tr(k['off'])@R_(k.get('rz',0)+.10*sin(t*2.3),'Z')@R_(.06*sin(t*3.1)+k.get('sw',lambda t:0)(t),'Y'),k.get('t0')))
        for t1 in d.get('drips',()):       # off the end of his nose
            n=a.mouth(t1); J.append((drop(.013),lambda t,n=n,t1=t1:Tr((n.x-.035,n.y-.05,n.z+.018-3.2*max(0,t-t1)**2)),t1-.12,t1+.55))
    for k in shot.get('props',[]):         # dict(make=fn, M=f(t,A,C,E), t0=, t1=)
        J.append((k['make'](),lambda t,k=k:k['M'](t,A,C,E),k.get('t0'),k.get('t1')))
    ff=shot['world'].get('flap')
    if ff:
        for sx,k_,e in FLAPS:
            if sx<0: M0=e.matrix_world.copy(); J.append((e,lambda t,M0=M0,k_=k_:M0@R_(-ff(t-.03*(k_>0)),'Y')))
    for k in shot.get('prints',[]): prints([k])
    for k in shot.get('puffs',[]): import food as FD; FD.puff(fr,T,*k['a'],**k.get('k',{}))
    for o,f,*on in J: TICK.append(Hold(o,f,*on))
