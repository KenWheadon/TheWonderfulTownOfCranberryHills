"""scenes.py : what stands where in TUNNEL VISION. s Shrimp Detective, f Mr. Finley, c the Blind Cyclops, l librarian, w the man with the baguette, g the pig, n granny, i the ticket inspector, o the police officer, b0 b1 burglars, b d q k the frogs (boss, dealer, big, small), z the Snail, f Mr. Finley.
Inside the train we look towards +Y. Shrimp Detective is on the left of whoever he talks to. In the tunnel we stand on the gravel and look at the train: the crime is near us and he is behind the glass."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import park as PK,subway as W
from subway import Tr,Rx,Ry,Rz,HW,TZ,PF,MOUTH
pi=math.pi
EXPR=dict(calm={},frown=dict(frown=.7),talk=dict(aa=.45),shut=dict(blink=1.),tight=dict(blink=1.,frown=1.,gape=.25),shock=dict(shock=1.,gape=.5),fear=dict(shock=1.2,aa=.25,frown=-.2),stern=dict(frown=1.),squint=dict(frown=.9,blink=.30),tired=dict(blink=.45),pant=dict(aa=.7,blink=.35,frown=.4),shout=dict(gape=.7,aa=.8,frown=.8),smile=dict(smile=.7),joy=dict(smile=1.,shock=1.,aa=.3))
E=lambda n:EXPR[n] if isinstance(n,str) else n
H=lambda at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
LAP=H((.10,.34,-.36),(-.35,1,-.25),(0,0,-1),14); REST=H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26); POINT=dict(H((.10,.50,.20),(0,1,.05),(0,0,-1),62),point=1)
OPENH=H((.30,.30,-.10),(.4,.8,.2),(0,0,1),6); HIP=H((.24,.02,-.38),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0)); SHRUG=dict(R=H((.40,.20,.02),(.8,.4,.2),(0,0,1),6),L=H((.40,.20,.02),(.8,.4,.2),(0,0,1),6))
wh=lambda at,dir,palm,grip=20,pole=(.5,-.3,-.8):dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,world=1)
def hold(at,rod,fingers,yaw=0,grip=70,side='R',pole=(.5,-.3,-.8)):
    """a fist round a rod (a sword, a rung), all in the world: the thumb points along rod, the fingers go fingers' way first"""
    B=V(rod).normalized(); F=V(fingers); F=(F-B*F.dot(B)).normalized(); P_=B.cross(F) if side=='R' else F.cross(B); M=Rz(-yaw).to_3x3(); sx=-1 if side=='R' else 1; f=lambda v:(lambda q:(sx*q.x,-q.y,q.z))(M@v); return wh(at,f(F),f(P_),grip,pole)
def pt(**k): return lambda S:S.PT.update(k)
def shr(s,at=(-1.0,.0),yaw=60,look=None,f='calm',R=None,L=None,aim=None,clip='77_02',t0=None,lean=(0,0),tail=False,gun=0,z=0,ext=.50,k='s',w=1.,who='shrimp'):
    a=s.stand(k,who,at,yaw,look=look or (3,1.,1.3),R=s.aim(aim,ext) if aim else R,L=L,face=E(f),clip=clip,t0=t0,lean=lean,tail=tail,z=z,w=w)
    if aim or gun: s.shoot(k)
    return a
def walk(k,who,at,yaw,look=None,f='calm',**q): return lambda S:S.stand(k,who,at,yaw,look=look,face=E(f),**q)
SY=.80
def rider(k,who,x,look=None,f='calm',R=None,L=None,z=.55,**q):
    """somebody on the long seat under the far windows"""
    return lambda S:S.sit(k,who,Tr((x,SY,0)),0,z=z,look=look or (x,-4,1.15),R=R or LAP,L=L or LAP,face=E(f),**q)
CX=.62
def cyc(x=CX,look=None,f='calm',R=None,L=None,cane=1,**q):
    def g(S):
        S.sit('c','cyclops',Tr((x,SY,0)),0,z=.64,look=look or (x-.1,-4,1.35),R=R or H((.02,.44,-.18),(-.2,.6,-.5),(-1,0,-.2),70),L=L or LAP,face=E(f),knee=.16,feet=((.13,-.30,0),(.13,-.30,0)),**q)
        if cane: M=S.A['c'].grip('Right',0); W.cane(Tr(M.translation+V((0,0,-.0)))@Rx(-4))
    return g
def lib(x=-.55,**q): return rider('l','librarian',x,**q)
def breadman(x=1.72,loaf=1,**q):
    def g(S):
        rider('w','bread',x,**{**dict(R=H((.10,.34,.05),(-.2,.9,.3),(-1,0,0),58),look=(x,-4,1.2)),**q})(S)
        if loaf: M=S.A['w'].grip('Right',0); stickloaf(Tr(M.translation+V((0,0,.10)))@Ry(8))
    return g
def stickloaf(M,k=1.):
    import noise as NO; o=NO.baguette(); o.matrix_world=M@Matrix.Scale(k,4); return o
def pig(x=3.45,**q): return rider('g','pig',x,**q)
def bagof(k,side='Left',d=(0,-.05,.06)):
    """the Cheeto Clown's bag of Cheetos. Its front is turned away from nobody, and its label is a squiggle: nobody has to read it"""
    def g(S):
        import street as SR; h=S.A[k].grip(side,0).translation+V(d); M=Tr(h)@Rz(S.A[k].d['yaw']); b=bpy.data.objects.new('bagchips',SR.bag_mesh(1.,True)); b.data.materials.clear(); b.data.materials.append(W.m('PkG')); bpy.context.scene.collection.objects.link(b); b.matrix_world=M@Matrix.Scale(1.15,4)
        for i in range(5): o=bpy.data.objects.new('bagpuff',SR.puff_mesh(i)); o.data.materials.clear(); o.data.materials.append(W.m('PkPaper')); bpy.context.scene.collection.objects.link(o); o.matrix_world=M@Tr((-.06+.03*i,-.005,.165+.012*(i%2)))@Ry(60+17*i)@Matrix.Scale(1.5,4)
    return g
def jester(x=-.08,f=None,eat=1,**q):
    """the Cheeto Clown on the seat, with his bag"""
    def g(S): rider('j','clown',x,f=f or dict(aa=.35),**{**dict(z=.58,L=H((.08,.30,-.14),(-.5,1,.25),(0,-.3,1),40),R=H((.10,.24,.20),(-.5,.35,.75),(0,-1,0),30) if eat else LAP,knee=.16),**q})(S); bagof('j')(S)
    return g
SEATS=dict(n=-1.34,w=-.74,j=-.06,c=.66,g=1.36)      # the same five passengers, in the same places, in every picture: the nanny, the bread man, the Cheeto Clown, the Cyclops, the pig. They sit opposite the window that he looks out of
def five(off='',look=None,cane=1,**q):
    k=lambda n:dict(look=look,**q.get(n,{})) if look else q.get(n,{})
    return tuple(f for n,f in(('n',gran(SEATS['n'],**k('n'))),('w',breadman(SEATS['w'],**k('w'))),('j',jester(SEATS['j'],**k('j'))),('c',cyc(SEATS['c'],cane=cane,**k('c'))),('g',pig(SEATS['g'],**k('g')))) if n not in off)
def gran(x=-3.3,**q): return rider('n','granny',x,**{**dict(z=.52),**q})
ALL=lambda **k:[gran(),lib(),cyc(),breadman(**k),pig()]
def mirror(S,y=HW+.05,who=('s',),name='refl_'):
    """his reflection in a black window: a true mirror image of him, gun and all, made of plain copies"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); O=[o for w in who for o in S.A[w].p.parts.values()]+[o for o in bpy.data.objects if o.name.startswith('revolver')]; C=[]; W.quad([(-9,HW+2.8,-1),(9,HW+2.8,-1),(9,HW+2.8,5),(-9,HW+2.8,5)],'SbDark','reflk'); Q=Tr((0,y,0))@Matrix.Diagonal((1,-1,1,1))@Tr((0,-y,0))
    for o in O:
        if o.hide_render or o.type not in('MESH','CURVE'): continue
        for m_ in o.modifiers:
            if m_.type=='SUBSURF': m_.levels=min(2,m_.render_levels)
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg)
        if not len(me.polygons): continue
        me.transform(Q@e.matrix_world); me.flip_normals(); c=bpy.data.objects.new(o.name+'_refl',me); bpy.context.scene.collection.objects.link(c); C.append(c)
    a=S.A[who[0]]; S.A['r']=D=W.Doll(C,Q@V(a.mouth(0)),180-a.d['yaw'],(0,0)); D.M=Matrix(); D.p.parts={o.name:o for o in C}
    S.PT['rm']=tuple(Q@V(S.A[who[0]].mouth(0)))
# ------------------------------------------------------------------ places
def light(S,x=0,at=None,e=60): S.lamp(at or (x,-3.4,2.6),(x,.6,1.1),e,1.6)
def inside(car={},s=None,x=(),refl=0):
    def fn(S):
        S.fires=[]; W.car(**{**dict(x0=-9,x1=9),**car})
        if s is not None: shr(S,**s)
        for g in x: g(S)
        if refl: mirror(S)
    return fn
def tun(car={},s=None,x=(),riders=1):
    """from the tunnel: the lit train behind, the crime in front"""
    def fn(S):
        S.fires=[]; W.tunnel(); W.car(**{**dict(x0=-9,x1=9,near=1,poles=(-3.4,3.4),ends=0),**car})
        if s is not None: shr(S,**s)
        for g in x: g(S)
    return fn
def street(s=None,x=()):
    def fn(S):
        S.fires=[]; W.entrance()
        if s is not None: shr(S,**s)
        for g in x: g(S)
    return fn
def station(pl={},s=None,x=(),train=None):
    def fn(S):
        S.fires=[]; W.platform(**pl)
        if train is not None: W.car(**{**dict(near=1),**train})
        if s is not None: shr(S,**s)
        for g in x: g(S)
    return fn
def hall(s=None,x=(),signs=(None,None)):
    def fn(S):
        S.fires=[]; W.gates(signs)
        if s is not None: shr(S,**s)
        for g in x: g(S)
    return fn
# ------------------------------------------------------------------ the street in front of the office (chapter 13's), with a hole where the cover should be
HOLE=(2.4,1.35); OFF=(-1.0,5.8); KS=.92
def outside(s=None,x=(),shut=0,roof=0):
    def fn(S):
        import town as TN
        S.fires=[]; w0=PK.words; TN.words=lambda t,at,size,*a,**k:w0(t,at,size,*a,**k) if 'ROE' in t else W.squig((at[0],at[1],at[2]),min(3.4,.42*len(t)*size),size*.6,'PkInk',k.get('parent')); TN.road.__defaults__=(None,.80); TN.rim.__defaults__=(.80,); TN.street(at=HOLE,lid=0,signs=(),shift=1.5,work=(*OFF,10.5,0,'BASS, PIKE & ROE',0 if roof else 4.02),dash=0)
        if roof: g=PK.root('roof',Tr((2.4,TN.FACE-.75,11.7))@Rx(58)); PK.cube((0,0,0),(8.6,.16,2.5),'PkK','offboard',g,bevel=.02); PK.cube((0,-.04,0),(8.4,.16,2.3),'PkPaper','offboard2',g,bevel=.02); TN.words('BASS, PIKE & ROE',(0,-.14,0),1.18,'PkInk',parent=g)      # leans over the street, so that it can be read from the bottom of the hole
        if shut: y=TN.FACE; c=sum(OFF[:2])/2; [(PK.cube((c+q*.86,y-.06,1.45),(1.66,.08,2.62),'TnTrim','shutleaf',bevel=0),PK.cube((c+q*.86,y-.08,1.52),(1.30,.09,2.08),'TnGlass','shutglass',bevel=0),PK.cube((c+q*.16,y-.16,1.35),(.06,.08,.5),'PkK','shuthandle',bevel=.01)) for q in(-1,1)]
        if s is not None: shr(S,**s)
        for g in x: g(S)
    return fn
def fin(pose='drive',at=(0,0),yaw=0,z=0,wind=(0,0,0),size=.30,tilt=(0,0),k=1.,seed=1):
    """Mr. Finley: the poses of chapter 13"""
    def g(S):
        M=Tr((*at,z))@Rz(yaw)@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); a=W.finley(M,pose); S.A['f']=a; a.d['yaw']=yaw+dict(glance=55,glancer=-55,left=24,right=-24).get(pose,0)*.8; h=M@V(a.meta['head']); S.PT['head']=tuple(h); S.fires.append((h+V((0,0,.02)),size*k,wind,9,seed))
    return g
def trail(P,L=(),size=.12):
    """what he leaves behind: tyre marks, and small flames"""
    def g(S): W.tracks(P); [S.fires.append((V((*q,.10)),size*(1+.35*math.sin(i*2.3)),(0,0,0),5,10+i)) for i,q in enumerate(L)]
    return g
def beside(lines=None,x=(),**k):
    """what he sees from the train: the go-kart lane"""
    def fn(S):
        S.fires=[]; W.lane(lines,**k)
        for g in x: g(S)
    return fn
# ------------------------------------------------------------------ hands on things
def pole(x,y=-.15,z=1.25,gap=.24): return dict(R=wh((x-.05,y-.04,z),(.6,.5,.0),(.5,-.6,0),78),L=wh((x-.05,y+.03,z+gap),(.6,-.5,0),(.5,.6,0),78))
def glass(x,y=-HW+.02,z=1.30,g=.24): return dict(R=wh((x-g,y+.10,z),(0,.35,1),(0,1,0),4),L=wh((x+g,y+.10,z),(0,.35,1),(0,1,0),4))
def atglass(x,f='squint',look=None,z=1.30,**k): return dict(at=(x,-HW+.36),z=-.14,yaw=0,look=look or (x,-9,1.0),f=f,lean=(9,0),tail=False,**{**glass(x,z=z),**k})
# ------------------------------------------------------------------ crimes
def burglars(x=0,y=-3.0,yaw=80,wave=1,z=TZ,sz=1.55,up=0.):
    def g(S):
        S.stand('b0','burglar0',(x+.85,y),yaw,look=(x+1.2,y-3.,1.0),R=H((.18,.10,.26),(-.1,-.4,1),(-1,0,0),62) if 1 else None,L=H((.30,.34,.34),(.1,.1,1),(0,1,0),4) if wave else REST,face=E('smile'),clip='09_01',t0=.62,z=z)
        S.stand('b1','burglar2',(x-.75,y+.05),yaw,look=(x+3,y,1.),R=H((.20,.36,.0),(0,1,.2),(-1,0,0),30),L=H((.20,.36,.0),(0,1,.2),(-1,0,0),30),face=E('calm'),clip='09_01',t0=.95,z=z)
        M=S.A['b0'].grip('Right',0).translation; W.sack(Tr((x+.18,y-.12,M.z+.02+up))@Rz(0),sz)
    return g
def loafers(x=0,y=-3.0,grab=None,z=TZ,who='dbq',bow=.16):
    """the frogs, in the bread business. grab: where the dealer's tongue ends"""
    def g(S):
        if 'd' in who:
            S.stand('d','deal',(x-.75,y+.05),112 if grab else 60,look=grab or (x+3,y,1.),R=REST,L=REST,face=dict(aa=1.,gape=.6,shock=.5) if grab else {},z=z)
            if grab:
                a=V(S.A['d'].mouth(0)); b=V(grab); W.tongue([a.lerp(b,i/16)+V((.05*math.sin(i*.7),0,bow*math.sin(pi*i/16))) for i in range(17)],.022)
        if 'b' in who: S.stand('b','boss',(x+.45,y-.1),20,look=(x+.2,y-4,1.1),R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),face=dict(smile=1.),z=z); armful(S,'b')
        if 'q' in who: S.stand('q','big',(x+1.45,y+.1),-10,look=(x+1.2,y-4,1.1),R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),face=dict(croak=1.),z=z); armful(S,'q')
        if 'k' in who: S.stand('k','small',(x+2.2,y),30,look=(x,y-3,1.),face=dict(smile=1.,shock=.6),z=z)
    return g
def armful(S,k,n=5):
    a=S.A[k]; q=Rz(a.d['yaw']); M=Tr((a.grip('Right',0).translation+a.grip('Left',0).translation)/2)@q
    for i in range(n): stickloaf(M@Tr(((i%3-1)*.075,-.02+.05*(i//3),.10+.075*(i//3)))@Rz((i*37)%26-13)@Ry(80+(i*23)%20),1.)
def holdloaf(k): return lambda S:stickloaf(Tr(S.A[k].grip('Right',0).translation+V((0,0,.10)))@Ry(8))
def snail(x=0,y=-3.0,load='atm',yaw=90,z=TZ,k='z',face=.35,look=None):
    def g(S):
        import snail as SN; from motion import smooth
        d=dict(at=(x,y),z=z,yaw=yaw,v=0.,blinks=[],face=dict(lid=[(0,face)],smile=[(0,.6)]))
        if look: d['look']=lambda t:(V(look),1.)
        s=SN.Snail(d); s.bake([1],lambda f:0.,{}); bpy.context.view_layer.update(); O=[s.ob]+[o for o in bpy.data.objects if o.name.startswith(('mask','tie','beanie','tooth'))]
        for o in O: o.name='bagsn_'+o.name
        D=W.Doll(O,s.mouth(0),yaw,(x,y),s.world(0)); D.p.parts={o.name:o for o in O}; S.A[k]=D
        if load: t=W.loot_(load,s.world(0)@Tr(SN.BACK)@Rx(3),.92); [setattr(o,'name','bag'+o.name) for o in t.root.children_recursive]
    return g
def bul(at,d,k=.1): return lambda S:(W.bullet(at,d,k),S.PT.update(b0=tuple(at),b1=tuple(V(at)-V(d).normalized()*1.4),br=(at[0],at[1],at[2]+.22*k)))
def meat(P,k=1.6): return lambda S:[W.pastrami(Tr(p)@Rz(37*i)@Rx(62+20*(i%3))@Ry(15*i),k,i+1) for i,p in enumerate(P)]
def curt(x0,x1,**k): return lambda S:W.curtain(x0,x1,**k)
def hatdown(S,k='s',dz=-.075,fw=.085,tilt=22,parts=('hat','fedora','felt')):
    """the wind has pulled his hat down over his eyes"""
    bpy.context.view_layer.update(); a=S.A[k]; 
    for n,o in a.p.parts.items():
        if any(q in n.lower() for q in parts): dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); me.transform(e.matrix_world); c=bpy.data.objects.new('baghat',me); bpy.context.scene.collection.objects.link(c); o.hide_render=True; b=[V(v) for v in c.bound_box]; p=sum(b,V())/8; f=Rz(a.d['yaw']); c.matrix_world=Tr(p+V((0,0,dz))+f.to_3x3()@V((0,-fw,0)))@f@Rx(tilt)@f.inverted()@Tr(-p)
def cuffed(S,k='s'):
    a=S.A[k]; G,P=a.solve(0); W_=a.world(0); q=[]
    for n in('Left','Right'): h,e=W_@V(P[n+'Hand']),W_@V(P[n+'ForeArm']); d=(e-h).normalized(); q.append((h+d*.015,d))
    W.cuffs(q[0][0],q[1][0],q[0][1],q[1][1])
def finley(at,tilt=(70,0),yaw=-90,k=1.):
    def g(S):
        M=Tr(at)@Rz(yaw)@Rx(tilt[0])@Ry(tilt[1])@Matrix.Scale(k,4); a=W.finley(M); S.A['f']=a; S.fires.append((M@V(a.meta['head'])+V((0,0,.04)),.36*k,(.1,0,.9),11,3))
    return g
def loose(S,at,name,k=1.,yaw=0): return W.loot_(name,Tr(at)@Rz(yaw),k)
# ------------------------------------------------------------------ the frogs' card trick (Ken: they cut a deck with a sword, and a tongue takes the wallet), and the ticket inspector's end
def game(x=.80,y=.10,lick=1,bow=.10,up=0,k4=1):
    """Lime behind the table with the deck, the Boss beside him cuts it with the sword as in The Cut, the pig in front, and Dart behind the pig. up: the sword is over his head and the deck is whole. lick: the deck is cut and the tongue has the wallet"""
    def g(S):
        T=1.0; W.table((x,y),1.0,T); W.halfdeck((x+.02,y-.04,T+.003),.0 if up else .22); G=V((x-.74,y+.40,1.76)) if up else V((x-.50,y+.20,T+.30)); to=V((x+.14,y+.36,2.12)) if up else V((x+.02,y-.04,T+.02)); W.katana(G,to,1.35 if up else 1.5)
        S.stand('b','boss',(x-.62,y+.62),14,look=(x,y,T),R=hold(G,to-G,(0,-1,-.4),14),L=REST,face=dict(smile=1.))
        S.stand('g','pig',(x+.92,y+.10),-80,look=(x-.05,y,1.05),R=REST,L=REST,face=dict(aa=.2))
        S.stand('d','deal',(x+.10,y+.66),30 if lick else 0,look=(x+.8,y+.2,1.35) if lick else (x+.6,y-.3,1.35),R=H((.22,.40,-.10),(-.1,1,-.2),(0,0,-1),20),L=H((.22,.40,-.10),(-.1,1,-.2),(0,0,-1),20),face=dict(aa=1.,gape=.6) if lick else dict(smile=1.))
        if k4: S.stand('k','small',(x+1.60,y+.12),-50,look=(x+.5,y-3,1.5),R=REST,L=REST,face=dict(smile=1.,shock=.4))
        if lick: a=V(S.A['d'].mouth(0)); b=V((x+.92-.27,y+.02,1.30)); W.tongue([a.lerp(b,i/16)+V((0,-.10*math.sin(pi*i/16),bow*math.sin(pi*i/16))) for i in range(17)],.022); W.wallet(Tr(b+V((-.05,-.03,-.03)))@Rz(-40)@Ry(-12),1.0); S.PT['wal']=tuple(b)
    return g
def emptycoat(M,meat_=0,flat=.45):
    """his trench coat with nobody in it. M: the place of its collar, the coat hangs down from there"""
    def g(S):
        import house as HO
        O=[o for o in HO.stand((40,0),0,None,1,0) if o.name.startswith('coat_')]
        import bmesh
        for o in O:
            if 'outfit' in o.name: b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if (o.matrix_world@f.calc_center_median()).z<.80 and abs((o.matrix_world@f.calc_center_median()).x-40)<.24],context='FACES'); b.to_mesh(o.data); b.free()
        for o in O: o.matrix_world=M@Matrix.Diagonal((1,flat,1,1))@Tr((-40,0,-1.62))@o.matrix_world
        r=random.Random(4)
        for i in range(meat_): W.pastrami(M@Tr((r.uniform(-.17,.17),-.17*flat-.035,-.25-.13*i))@Rx(84)@Rz(50*i),.9,i+1)
    return g
def specks(who,n=60,to=(-1,-.3,-.25),spread=.5,far=.9,seed=2):
    """nutmeg: brown dots in a cone out of somebody's mouth"""
    def g(S):
        r=random.Random(seed); a=V(S.A[who].mouth(0))
        for i in range(n): d=(V(to).normalized()+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))*spread*.6).normalized()*r.uniform(.12,far); PK.ball(tuple(a+d),r.uniform(.004,.009),'PkK','nut')
    return g
def halfman(k,cut,R_=None,away=(1,.1,.1),n=460,rad=.0125,hit=None,fly=80):
    """k has been shot: below cut they are spaghetti"""
    def g(S):
        import melt; bpy.context.view_layer.update(); a=S.A[k]; at=a.d['at']; h=hit or (at[0]-.18,at[1]-.10,cut+.05); S.PT['hit']=h; O=list(a.p.parts.values()); f=melt.below(cut) if R_ is None else melt.around(h,R_); S.half=getattr(S,'half',[])+[lambda R:melt.melt(R,O,f,h,away,n=n,fly=fly,fl=(.35,1.0),rad=rad)]
    return g
def heap(at,R=.50,H=.42,n=560,cap=1):
    def g(S):
        PK.pile(at,R,H,n,.0115,0,seed=5)
        if cap: W.cap((at[0]+.05,at[1]-.02,H+.02),(-8,10,20),1.25)
    return g
