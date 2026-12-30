"""place.py : the two ends of the telephone line. SHOP: Madame Hem's, which has less in it every time we look. STATION: the Cranberry Hills police, one long desk, five telephones, one cell.
Shop: she stands behind the counter at x=4.76, looking at -x; the runway is at x=0, the street door at -y. Station: the desk is at y=0, the officers face -y, the cell is on the right."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, shop as S, wear as W, noir as N, noise as NO, uniform as U, folk as FO, crowd as CR, setpieces as SP, gear as G, opinion as O, food as FD, people as Q
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim, attr
V=Vector; pi=math.pi; Tr=Matrix.Translation; Rot=Matrix.Rotation; sin,cos=math.sin,math.cos
FILL=30; AO=.62; EXPOSURE=.10; HERE=os.path.dirname(os.path.abspath(__file__)); NAVY=(.018,.030,.085); INK=(.9,.9,.92)
PHONE=V((3.96,-3.02,S.TOP)); X0,X1,YB,HT=-3.6,4.0,1.9,3.3; DX=(-2.55,1.05); DT=.86; DESK=[-2.2,-1.45,-.70,.05,.75]; CELL=(1.55,3.95)
# ------------------------------------------------ the police
def pc(g,*a,**k): h=NO.man(*a,**k); U.cap(h,(.016,.026,.075)); U.dress(h,NO.CS(g),'POLICE',INK); return h
def first(): return NO.hecop()
def third(): return pc(1,'asian',.1,'average','skin_young_asian_male.jpg','hair_short04',NO.CS(1),NAVY,'eyes_brown.png','eyebrows_eyebrow006',{'head/head-rectangular':.4},{'eye-left-slit':.4,'eye-right-slit':.4})
def big(): return pc(1,'african',.55,'max','skin_middleage_african_male.jpg','hair_short04',NO.CS(1),NAVY,'eyes_darkbrown.png','eyebrows_eyebrow008',{'head/head-square':.6,'neck/neck-scale-horiz-incr':.6,'chin/chin-prominent-incr':.4,'stomach/stomach-pregnant-incr':.3},{'eye-left-slit':.35,'eye-right-slit':.35})
def beanie(): f=Q.fabric('Beanie',(.012,.012,.014),.95,300,.6); return lathe([(.106,-.012),(.112,-.010),(.114,.022),(.107,.026),(.104,.060),(.082,.098),(.045,.118),(.0,.122)],f,40,cap=False)
def burglar():
    """striped shirt, mask, beanie (as in Market Price)"""
    h=NO.man('caucasian',.35,'average','skin_middleage_caucasian_male.jpg',None,NO.CS(3),NO.zoned(NO.stripes,(.014,.014,.018)),'eyes_blue.png','eyebrows_eyebrow008',{'head/head-round':.6,'nose/nose-scale-depth-incr':.6},{'eye-left-opened-up':.3,'eye-right-opened-up':.3})
    m=h.parts['body'].data.materials[0]; t=m.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; old=p.inputs['Base Color'].links[0].from_socket
    if 'rest' not in h.parts['body'].data.attributes: FO.attrs(h.parts['body'])
    a=attr(t); q=n.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0])
    def op(o,a_,b):
        x=n.new('ShaderNodeMath'); x.operation=o
        for j,y in enumerate((a_,b)):
            if isinstance(y,bpy.types.NodeSocket): L.new(y,x.inputs[j])
            else: x.inputs[j].default_value=y
        return x.outputs[0]
    f=op('LESS_THAN',op('ABSOLUTE',op('SUBTRACT',q.outputs[2],h.eye.z+.002),0),.021); f=op('MULTIPLY',f,op('LESS_THAN',q.outputs[1],h.eye.y+.13)); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0]); L.new(old,x.inputs[6]); x.inputs[7].default_value=(.008,.008,.010,1); L.new(x.outputs[2],p.inputs['Base Color'])
    b=beanie(); b.scale=(1.,1.06,1.); b.matrix_world=Tr((0,h.sk['y']+.004,h.sk['top']-.070))@Rot(-.22,4,'X')@Matrix.Diagonal((.94,1.05,.92,1.)); bpy.context.view_layer.update(); h.rigid('Head',[b],'beanie'); return h
def sack(words=('NOT','MINE'),fat=1.):
    m=FD.noisy('Sack',[(.3,(.30,.21,.11)),(.7,(.46,.34,.19))],30,.95,.5,.004,4); o=lathe([(0,-.62),(.10,-.615),(.20,-.56),(.245,-.44),(.225,-.30),(.13,-.16),(.045,-.075),(.040,-.045),(.075,.0),(.095,.03),(.088,.032),(.03,-.02)],m,36,cap=False)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); k=1+.07*sin(a*3+v.co.z*7)+.04*sin(a*7-v.co.z*13); v.co.x*=k*fat; v.co.y*=k*.86*fat
    r=mat('SackRope',(.50,.36,.16),.8); L=[o,tube([(.047*cos(a),.045*sin(a),-.062+.004*sin(a*2)) for a in np.linspace(0,2*pi,20)],.009,r,8)]
    for i,w in enumerate(words): L.append(SP.text(w,(0,-.236*fat,-.375-.105*i),.105,mat('SackInk',(.02,.015,.012),.8),(90,0,0),.001,'ExtraBold'))
    return O.group(L,'sack')
MAKE=dict(h=W.hem,o=first,s=U.cop,t=third,b=big,r=burglar); KIND={}
# ------------------------------------------------ the shop
def goods():
    """what the Snail wants from the counter side of the shop, each one a maker"""
    return dict(till=lambda:S.register()[0],dummy=lambda:O.group([dress_form()],'df'),umb=lambda:S.umbrella((.62,.03,.10)))
def dress_form():
    m=S.fabric('Form',(.78,.70,.58),.85,300,.2); k=mat('FormW',(.16,.07,.03),.4); r=mat('FormR',(.60,.02,.07),.55); o=lathe([(0,.86),(.12,.86),(.165,.90),(.175,.98),(.135,1.12),(.125,1.18),(.155,1.32),(.165,1.40),(.13,1.50),(.05,1.55),(.045,1.60),(0,1.61)],m,36); s=lathe([(.0,.98),(.182,.98),(.300,.66),(.345,.46),(.335,.46),(.0,.60)],r,48,cap=False)
    for x in(o,s):
        for v in x.data.vertices: v.co.y*=.72
    for v in s.data.vertices: a=math.atan2(v.co.y,v.co.x); g=max(0,(.98-v.co.z)/.5)*.10; v.co.x*=1+g*sin(a*12); v.co.y*=1+g*sin(a*12)
    L=[o,s,prim('cyl',V((0,0,.45)),(.03,.03,.86),k,bevel=0),prim('sph',V((0,0,1.63)),(.05,.05,.05),k,bevel=0)]+[tube([(0,0,.10),(.20*cos(a),.20*sin(a),.012)],.014,k,8) for a in(.5,2.6,4.7)]
    e=empty('form'); 
    for q in L: q.parent=e
    return e
def shop(R,gone=(),phone=True,sign=True):
    """gone: any of r0 r1 r2 r3 (the rails) chairs shirts till form curtain signs counter, or 'all'"""
    al='all' in gone; g=lambda k:al or k in gone; keep=(S.curtain,S.signs,S.chair)
    if g('curtain'): S.curtain=lambda:None
    if g('signs'): S.signs=lambda *a:None
    if g('chairs'): S.chair=lambda *a:None
    try: S.build(shirts=not g('shirts'),counter=not g('counter'),hang=[i for i in range(4) if not g('r%d'%i)])
    finally: S.curtain,S.signs,S.chair=keep
    if not g('till'): e,d,f=S.register(); e.location=(3.99,-2.52,S.TOP); e.rotation_euler=(0,0,pi/2)
    if not g('form'): e=dress_form(); e.location=(3.05,1.15,0); e.rotation_euler=(0,0,-.6)
def snail(R,at,yaw=0,go=None,v=0.,load=(),look=None,face=None,z=0.,s=1.35,s_front=False):
    """the Snail. go(t): metres so far. load: what he has on his back, from: rail, till, form, chairs, umb, sign, curtain, dummyrail"""
    import snail as SN
    d=dict(at=(0,0),yaw=0,v=v,z=0,blinks=[.9,2.7],face={'smile':[[0,.8]],'lid':[[0,.36]],**(face or {})})
    if go: d['go']=lambda t:go(t)/s
    if look: p=look; iv=Matrix.Rotation(-math.radians(yaw),4,'Z'); d['look']=lambda t:((iv@(V(p(t) if callable(p) else p)-V((*at,z))))/s,.8)
    keep=set(bpy.data.objects); n=SN.Snail(d); n.bake(R.fr,R.T,[]); E=empty('snailroot',(*at,z),yaw); E.scale=(s,)*3
    for o in set(bpy.data.objects)-keep:
        if o.parent is None and o is not E: o.parent=E
    H=empty('haul'); things=[]
    def put(o,p,rz=0,rx=0,ry=0,k=1.): o.parent=H; o.location=p; o.rotation_euler=(rx,ry,rz); o.scale=(k,)*3; things.append(o); return o
    P1=((.70,.16,.14),(.86,.55,.20),(.90,.82,.62),(.24,.38,.48),(.12,.16,.24),(.52,.26,.36)); P2=((.20,.38,.30),(.80,.72,.55),(.62,.30,.14),(.30,.22,.40),(.88,.62,.62)); T=.36*s
    for k in load:
        if k=='rail': put(S.rail((0,0,0),0,P1,1,14,1.7),(0,.10*s,T-.06),pi/2,0,.04)
        if k=='rail2': put(S.rail((0,0,0),0,P2,2,14,1.7),(.42,.25*s,T-.16),pi/2+.15,0,.22)
        if k=='rail3': put(S.rail((0,0,0),0,P1[::-1],3,14,1.7),(-.42,.25*s,T-.16),pi/2-.15,0,-.22)
        if k=='till': put(S.register()[0],(0,.02*s,T-.02),pi,0)
        if k=='form': put(dress_form(),(.02,.50*s,T-.06),.3,-.16)
        if k=='chairs': [put(S.chair((0,0,0),0),(x,y*s,T+zz),a,b) for x,y,zz,a,b in((.10,.16,1.62,.4,.5),(-.12,.42,1.70,2.2,-.6),(.0,.0,2.25,3.4,.2))]
        if k=='umb': put(S.umbrella((.62,.03,.10)),(0,.05*s,T+1.75),0,.25)
        if k=='sign': c=mat('SignCream',(.93,.87,.72),.6); g=mat('SignGold',(.95,.66,.22),.25,1.); ink=mat('SignInk',(.055,.035,.05),.5); r=mat('SignRed',(.62,.02,.05),.5); e=empty('sg'); L=[boxes([((-1.0,-.03,0),(1.0,.03,.55))],[c],'sg',.01),boxes([((-1.05,-.02,-.05),(1.05,.02,.60))],[g],'sgf',.01)]+[SP.text(w,(0,y,zz),.21,m,(90,0,q),.003) for w,zz,m in(('TRY IT ON.',.38,ink),('WALK IT OUT.',.15,r)) for y,q in((-.036,0),(.036,180))]; [setattr(q,'parent',e) for q in L]; put(e,(0,.15*s,T+1.70),0 if s_front else pi/2,0,.06)
    for f in R.fr:
        t=R.T(f); W_=n.world(t); H.location=(Matrix.Rotation(math.radians(yaw),4,'Z')@(W_.translation*s))+V((*at,z)); w=n.d['go'](t)*s*2*pi*2 if go else 0; H.rotation_euler=(.03*sin(w*1.3),.05*sin(w),math.radians(yaw)); H.keyframe_insert('location',frame=f); H.keyframe_insert('rotation_euler',frame=f)
    R.snail=n; return n
# ------------------------------------------------ the telephone
def cord_between(R,a,b,n=46,sag=.16):
    """a curly cord that stretches as far as it has to. a, b: places or functions of the time"""
    k=mat('Bakelite',(.012,.011,.012),.12,Coat_Weight=.6); g=lambda p,t:V(p(t)) if callable(p) else V(p); N_=n*8; P=[V((i/N_,.011*cos(i*2*pi/8),.011*sin(i*2*pi/8))) for i in range(N_+1)]; o=tube(P,.0032,k,6,'cord'); C=np.array([v.co for v in o.data.vertices]); K=[]
    o.shape_key_add(name='Basis'); kb=o.shape_key_add(name='sag'); D=C.copy(); D[:,2]-=np.sin(np.clip(C[:,0],0,1)*pi); kb.data.foreach_set('co',D.astype(np.float32).ravel()); kb.slider_max=9
    for f in R.fr:
        t=R.T(f); p,q=g(a,t),g(b,t); d=q-p; l=max(.05,d.length); r=d.to_track_quat('X','Z').to_matrix().to_4x4(); R.key(o,Tr(p)@r@Matrix.Diagonal((l,1,1,1)),f); kb.value=sag*max(.15,1-l*.35)*(1+.05*sin(t*5)); kb.keyframe_insert('value',frame=f)
    return o
def ear_matrix(R,w,side):
    """the handset, held at a person's ear on that side: +1 left, -1 right"""
    from film import headm
    a=R.A[w]; m=a.p.sk_mouth; c=V((side*.092,m.y+.050,m.z+.030)); x=V((0,-.80,-.60)); z=V((side,0,0)); y=z.cross(x); z2=x.cross(y); L=Matrix((x,y,z2)).transposed().to_4x4(); L.translation=c
    return lambda t:headm(a,t)@L@Tr((0,0,-.165))
def phone(R,at,turn=0,holder=None,side=1,mic=False,ring=None,lift=None,rest=None,cord=True,via=None,tomic=None):
    """at: where it stands. holder: a letter; the handset is at that person's ear, or (mic) in the hand like a microphone. lift: from that second only. ring: hops on these seconds. rest: (place, turn) of a handset off the hook"""
    L=N.phone(V((0,0,0)),0); hs=L[-1]; B=empty('phone'); e=empty('hsroot')
    for o in L[:-1]: o.parent=B
    base_=lambda t:Tr(V(at)+V((0,0,.012*max(0,sin(t*60))*sum(1 for q in(ring or []) if q<=t<q+.42))))@Rot(math.radians(turn),4,'Z')@Rot(.03*sin(t*70)*sum(1 for q in(ring or []) if q<=t<q+.42),4,'Y')
    S_='Left' if side>0 else 'Right'
    if holder and not mic: em=ear_matrix(R,holder,side)
    def blend(a,b,u): q=a.to_quaternion().slerp(b.to_quaternion(),u); X=q.to_matrix().to_4x4(); X.translation=a.translation.lerp(b.translation,u); return X
    def hm(t):
        if tomic is not None:            # from the ear into the hand
            u=max(0,min(1,(t-tomic)/.24)); u=u*u*(3-2*u)
            return em(t) if u<=0 else inhand(t) if u>=1 else blend(em(t),inhand(t),u)
        return inhand(t) if holder and mic else em(t)
    def inhand(t):
        g=R.A[holder].grip(S_,t); return Tr(g.translation+V((0,-.0,.03)))@R.A[holder].world(t).to_3x3().to_4x4()@Rot(-.35,4,'X')@Rot(-pi/2,4,'Y')@Tr((0,0,-.165))
    def M(t):
        off=Tr(V(rest[0]))@Rot(rest[1],4,'Z')@Tr((0,0,-.125)) if rest else base_(t)
        if holder is None: return off
        if lift is None: return hm(t)
        u=max(0,min(1,(t-lift)/.22)); u=u*u*(3-2*u)
        if u<=0: return off
        if u>=1: return hm(t)
        return blend(off,hm(t),u)
    for f in R.fr: t=R.T(f); R.key(B,base_(t),f); R.key(hs,M(t),f)
    p0,p1=lambda t:base_(t)@V((-.09,.02,.03)),lambda t:M(t)@V((-.105,0,.13))
    if via: q=lambda t:R.A[via[0]].grip('Left' if via[1]>0 else 'Right',t).translation+V((0,0,.02)); cord_between(R,p0,q,sag=.07); cord_between(R,q,p1,20)      # she holds it up out of somebody's way
    elif cord: cord_between(R,p0,p1)
    R.hs=M; return M
# ------------------------------------------------ the station
def picture(name,W_,H_,dr):
    p=f'{HERE}/../t/{name}.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw; im=Image.new('RGB',(W_,H_),(232,222,196)); dr(im,ImageDraw.Draw(im)); os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p+'.%d.png'%os.getpid()); os.replace(p+'.%d.png'%os.getpid(),p)
    m=mat('Pic'+name,(1,1,1),.7); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def pane(w,h,m,at):
    o=mesh('pane',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new()
    for l,q in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    o.location=at; return o
def font(s,w='Black'): from PIL import ImageFont; return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def wanted(im,d):
    from PIL import Image; W_,H_=im.size; d.text((W_/2,95),'WANTED',font=font(150),fill=(40,24,14),anchor='mm'); f=f'{HERE}/../t/mug.png'
    if not os.path.exists(f): import subprocess,sys; os.makedirs(os.path.dirname(f),exist_ok=True); subprocess.run([sys.executable,HERE+'/mug.py'],check=True)  # the photograph is taken once
    if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((620,520)),((W_-620)//2,190))
    d.rectangle(((W_-620)//2,190,(W_+620)//2,710),outline=(40,24,14),width=8); d.text((W_/2,775),'THE SNAIL',font=font(92),fill=(40,24,14),anchor='mm'); d.text((W_/2,862),'LAST SEEN SLOWLY',font=font(54,'Bold'),fill=(140,20,16),anchor='mm')
def days(im,d):
    W_,H_=im.size; d.rectangle((0,0,W_,H_),fill=(238,236,228)); d.rectangle((14,14,W_-14,H_-14),outline=(20,34,90),width=14); d.text((W_/2,100),'DAYS SINCE THE',font=font(92),fill=(20,34,90),anchor='mm'); d.text((W_/2,205),'LAST SONG',font=font(92),fill=(20,34,90),anchor='mm'); d.rectangle((W_/2-150,280,W_/2+150,520),fill=(18,18,20)); d.text((W_/2,400),'0',font=font(230),fill=(250,214,60),anchor='mm')
def station(R,ring=(),call=0,door=0.,lampk=1.,phones=True):
    """ring: seconds when all the telephones hop. call: which phone the call is on. door: how far the cell is open, degrees, or a function of the time"""
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1.,.94,.84,1); b.inputs[1].default_value=.42
    up=mat('StWall',(.74,.70,.56),.85); lo=mat('StDado',(.12,.24,.26),.55); tr=mat('StTrim',(.20,.09,.04),.4,Coat_Weight=.4); fl=S.planks('StFloor',(.26,.16,.09),(.18,.10,.055)); wood=mat('StDesk',(.27,.11,.045),.32,Coat_Weight=.5); top=mat('StTop',(.36,.17,.08),.25,Coat_Weight=.6); br=mat('Brass',(.80,.55,.22),.24,1.); st=mat('Bars',(.10,.11,.12),.35,1.)
    box((X0-.1,-5.2,-.05),(X1+.1,YB,0),fl); L=[box((X0,YB,0),(X1,YB+.1,HT),up),box((X0-.1,-5.2,0),(X0,YB,HT),up),box((X1,-5.2,0),(X1+.1,YB,HT),up),box((X0-.1,-5.2,HT),(X1+.1,YB+.1,HT+.05),mat('StCeil',(.70,.66,.56),.9))]
    for o in L: o.visible_shadow=False
    boxes([((X0,YB-.03,0),(X1,YB,1.05)),((X0,-5.,0),(X0+.03,YB,1.05)),((X1-.03,-5.,0),(X1,YB,1.05))],[lo],'dado'); boxes([((X0,YB-.05,1.05),(X1,YB,1.11)),((X0,YB-.05,0),(X1,YB,.12))],[tr],'rail',.006)
    boxes([((DX[0],-.36,0),(DX[1],.36,DT-.04))],[wood],'desk',.012); boxes([((DX[0]+.08+.70*i,-.385,.14),(DX[0]+.66+.70*i,-.355,DT-.16)) for i in range(5)],[mat('StPan',(.20,.075,.03),.35,Coat_Weight=.5)],'pan',.01); boxes([((DX[0]-.06,-.42,DT-.04),(DX[1]+.06,.42,DT))],[top],'dt',.012)
    # the sign, the count, the poster nobody has looked at
    boxes([((-1.75,YB-.06,2.52),(.35,YB-.01,2.98))],[mat('StSign',(.016,.028,.085),.4,Coat_Weight=.5)],'sg',.015); SP.text('POLICE',(-.70,YB-.065,2.75),.36,mat('SignGold',(.95,.66,.22),.25,1.),(90,0,0),.008,'ExtraBold')
    boxes([((-3.34,YB-.03,1.38),(-2.30,YB-.01,2.22))],[tr],'fr',.006); pane(.98,.78,picture('days',900,560,days),(-2.82,YB-.035,1.80))
    pane(.70,.92,picture('wanted',800,920,wanted),(.86,YB-.02,1.86)); prim('cyl',V((.86,YB-.03,2.28)),(.025,.025,.02),mat('Pin',(.70,.03,.02),.3),(pi/2,0,0),0)
    c=empty('clk',(-1.95,YB-.02,2.10)); w=mat('ClkW',(.92,.90,.84),.5); k=mat('ClkK',(.02,.02,.022),.4)
    for o in(prim('cyl',V((0,-.01,0)),(.36,.36,.04),k,(pi/2,0,0),0),prim('cyl',V((0,-.022,0)),(.32,.32,.03),w,(pi/2,0,0),0),box((-.008,-.045,0),(.008,-.040,.13),k),box((0,-.045,-.007),(.09,-.040,.007),k)): o.parent=c
    # the street door
    boxes([((X0,-.52,0),(X0+.07,-.42,2.15)),((X0,.62,0),(X0+.07,.72,2.15)),((X0,-.54,2.151),(X0+.075,.74,2.25))],[tr],'df',.006); box((X0,-.42,0),(X0+.045,.62,2.15),mat('StDoor',(.34,.15,.06),.35,Coat_Weight=.5),'door'); box((X0+.045,-.25,1.15),(X0+.052,.45,1.95),mat('StGlass',(.72,.82,.86),.2,emit=.7),'gl'); q=prim('sph',V((X0+.085,-.32,1.0)),(.06,.06,.06),br,bevel=0)
    box((X0,-.18,2.36),(X0+.05,.38,2.60),mat('ExitB',(.02,.02,.022),.4),'ex',.01); SP.text('EXIT',(X0+.053,.10,2.48),.17,mat('ExitT',(1.,.10,.06),.4,emit=4.),(90,0,90),.002,'ExtraBold')
    # the cell
    a,b=CELL; y0,y1=-.10,YB; z1=2.50; bars=[]; dw=(a+.10,a+1.02)
    for x in np.arange(a,b+.01,.125):
        if not(dw[0]-.02<x<dw[1]+.02): bars.append((x,y0))
    bars+=[(a,y) for y in np.arange(y0,y1,.125)]
    for x,y in bars: prim('cyl',V((x,y,z1/2)),(.030,.030,z1),st,bevel=0,seg=10)
    boxes([((a,y0-.03,z1-.02),(b,y0+.03,z1+.05)),((a-.03,y0,z1-.02),(a+.03,y1,z1+.05)),((dw[1],y0-.03,1.12),(b,y0+.03,1.17)),((dw[1],y0-.025,.0),(b,y0+.025,.04)),((a-.025,y0,1.12),(a+.025,y1,1.17))],[st],'cb',.004)
    d=empty('celldoor',(dw[1],y0,0)); W_=dw[1]-dw[0]
    for x in np.arange(-W_+.02,-.01,.125): q=prim('cyl',V((x,0,z1/2)),(.028,.028,z1-.08),st,bevel=0,seg=10); q.parent=d
    for q in(boxes([((-W_,-.025,.03),(0,.025,.08)),((-W_,-.025,z1-.10),(0,.025,z1-.05)),((-W_,-.025,1.10),(0,.025,1.17))],[st],'db',.004),box((-W_-.005,-.05,.98),(-W_+.16,.05,1.24),br,'lock',.008)): q.parent=d
    for f in R.fr: v=door(R.T(f)) if callable(door) else door; d.rotation_euler=(0,0,math.radians(v)); d.keyframe_insert('rotation_euler',frame=f)
    boxes([((2.75,1.25,.40),(3.92,1.85,.47))],[wood],'bunk',.01); boxes([((2.75,1.25,.47),(3.92,1.85,.55))],[S.fabric('Mattress',(.55,.55,.50),.9,300,.3)],'mt',.03)
    # what is on the desk
    if phones:
        for i,x in enumerate(DESK):
            if i==call: continue
            phone(R,(x,-.06 if i%2 else .02,DT),0,ring=ring,cord=False)
    pp=mat('Paper',(.86,.84,.78),.8); r=random.Random(2)
    for i in range(7): x=r.uniform(DX[0]+.2,DX[1]-.2); o=box((-.105,-.148,0),(.105,.148,.004+.012*r.random()),pp); o.location=(x,r.uniform(-.15,.2),DT); o.rotation_euler=(0,0,r.uniform(-.5,.5))
    do=mat('Dough',(.52,.26,.08),.7); ic=mat('IceP',(.86,.30,.46),.3,Coat_Weight=.5)
    for i,(x,y) in enumerate(((-1.83,.10),(-1.70,.18),(-1.76,-.02))):
        bpy.ops.mesh.primitive_torus_add(major_radius=.040,minor_radius=.020,location=(x,y,DT+.03)); q=bpy.context.object; q.data.materials.append(do); q.scale=(1,1,.9); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_torus_add(major_radius=.040,minor_radius=.0205,location=(x,y,DT+.037)); q=bpy.context.object; q.data.materials.append(ic); q.scale=(.98,.98,.75); bpy.ops.object.shade_smooth()
    A=G.area; A((-.8,-2.2,3.2),(-.6,.2,1.1),2.4,150*lampk,(1.,.93,.80)); A((-2.8,-.6,3.1),(-1.,.8,1.),1.2,55*lampk,(1.,.90,.74)); A((2.7,-1.6,3.1),(2.7,.8,1.0),1.4,75*lampk,(.86,.93,1.)); A((-.7,.9,3.1),(-.7,1.9,1.8),1.6,40*lampk,(1.,.92,.78))
    for x in(-2.0,-.1): prim('cyl',V((x,-.3,2.95)),(.012,.012,.7),k,bevel=0); lathe([(.03,.14),(.06,.13),(.19,.03),(.20,0),(.195,0)],mat('ShadeG',(.02,.16,.09),.3,Coat_Weight=.6),32,'pl',empty('pl',(x,-.3,2.52)),False); prim('sph',V((x,-.3,2.55)),(.11,.11,.09),mat('PenB',(1.,.80,.5),.4,emit=6),bevel=0,seg=16)
def build(R,where='shop',**k): (shop if where=='shop' else station)(R,**k)
