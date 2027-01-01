"""scenes.py : what stands where in SHELL GAME. Each function returns a scene, which film.py fills in.
b the Boss, d Lime (the dealer), g Rock Salt (the big one), k Dart (the small one), h Shrimp Detective, o whoever a frog dreams of shooting (officer, tourist, Nana).
The back room is chapter 2's: the frogs stand behind the table and look towards +Y, he comes in at +Y. In every stand-off he is on the left of the picture and they are on the right, so the camera is on the -X side.
In their dreams the frog is on the left and his victim on the right."""
import bpy,math,random
import numpy as np
from mathutils import Vector as V,Matrix
import loot as LT
pi=math.pi; Tr=Matrix.Translation
def Rz(a): return Matrix.Rotation(math.radians(a),4,'Z')
def Rx(a): return Matrix.Rotation(math.radians(a),4,'X')
def Ry(a): return Matrix.Rotation(math.radians(a),4,'Y')
SIDE=dict(b=dict(at=(.55,-1.25)),d=dict(at=(.05,-1.12)),g=dict(at=(-.40,-1.35)),k=dict(at=(-.85,-1.20),yaw=186))      # closer together, for a stand-off seen from the side
H=lambda at,dir=(0,1,.2),palm=(-1,0,0),grip=20,pole=(.7,-.3,-.8),**k:dict(at=at,dir=dir,palm=palm,grip=grip,pole=pole,**k)
FOLD=dict(R=H((-.02,.26,-.27),(-.95,.25,-.05),(0,-1,.1),16),L=H((-.05,.30,-.22),(-.95,.2,-.08),(0,-1,.1),16))
REST=dict(R=H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26),L=H((.25,.09,-.44),(.05,.3,-1),(-1,.1,0),26))
TABLE=dict(R=H((.20,.34,-.36),(-.2,1,-.1),(0,0,-1),6),L=H((.20,.34,-.36),(-.2,1,-.1),(0,0,-1),6))
UP=dict(R=H((.34,.16,.34),(.1,.2,1),(0,1,.1),2,(1,-.2,-.6)),L=H((.34,.16,.34),(.1,.2,1),(0,1,.1),2,(1,-.2,-.6)))
DREAMY=dict(R=H((.02,.27,.08),(-.35,.1,1),(-1,0,0),14,(1,-.2,-.8)),L=H((.02,.27,.08),(-.35,.1,1),(-1,0,0),14,(1,-.2,-.8)))
SHOW=H((.10,.40,.02),(-.2,.6,.8),(-.6,.2,.6),36)
HOLD=H((.12,.36,-.10),(-.4,.7,.6),(-.3,.4,.8),30)
CARRY=dict(R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12))
HIPGUN=H((.24,.10,-.44),(.05,.30,-1),(-1,.15,0),62)
E=dict(aa=dict(aa=1.,shock=.4),calm=dict(shock=.4),talk=dict(aa=.7,shock=.4),loud=dict(gape=.55),shock=dict(shock=1.,gape=.45),wide=dict(shock=1.),frown=dict(frown=1.),stern=dict(frown=1.,slit=.35),smile=dict(smile=1.),dream=dict(smile=1.3,shock=.7,gape=.12),ohh=dict(oo=1.,shock=.8),shut=dict(blink=1.,smile=.6),shutf=dict(blink=1.,frown=.6),croak=dict(croak=1.),half=dict(blink=.45),sad=dict(frown=1.2,blink=.2),slit=dict(slit=.8,frown=.5),yell=dict(gape=1.,shock=.8),wink=dict(blinkL=1.,smile=.5))
def ex(q): return E[q] if isinstance(q,str) else q
MO=lambda at,z=1.52:(at[0],at[1],z)
POS=dict(d=((0,-1.28),180),b=((.74,-1.46),173),g=((-.78,-1.53),188),k=((-1.45,-1.12),208)); KIND=dict(d='deal',b='boss',g='big',k='small'); DOOR=(0,3.15); FRONT=(0,1.75)
def env(pk={},**k):
    def d(f): f.env=k; f.pk=pk; return f
    return d
DEN=dict(pk=dict(exp=1.9),sunon=0,amb=.10); NIGHT=dict(pk=dict(exp=1.7),sunon=0,amb=.05); DAY=dict(pk=dict(exp=3.),sunon=0); FLAT=dict(sunon=1,amb=.7,sune=2.6)
def held(s,k,side='Right',off=(0,0,0),turn=0):
    """a place in somebody's fist, upright, its front the way he faces. off: out to his left, back, up"""
    a=s.A[k]; q=Rz(a.d['yaw']); return Tr(a.grip(side,0).translation+q.to_3x3()@V(off))@q@Rz(turn)
def frogs(s,who,look,face,per):
    for k in who:
        at,yaw=POS[k]; d={**FOLD,'look':look,'face':face,**per.get(k,{})}; d['face']=ex(d['face']); at=d.pop('at',at); yaw=d.pop('yaw',yaw); kind=d.pop('kind',KIND[k]); nap=d.pop('nap',0); aim=d.pop('aim',None); black=d.pop('black',1)
        if aim: d['R']=s.aim(aim,d.pop('ext',.54)); d.setdefault('L',REST['L'])
        gun=d.pop('gun',0) or aim; s.stand(k,kind,at,yaw,**d)
        if nap: LT.napkin(s.A[k].p); s.A[k].bake([1])
        if gun: s.shoot(k,black=bool(black))
def tabletop(kind,s):
    """what lies on the table"""
    import den as D,goods as GD
    z=D.T.z+.003
    if kind=='bread':
        c=GD.Case(); c.root.location=(.0,-.32,z); c.root.rotation_euler=(0,0,pi); c.open(1,100); s.bread=c
        for i,(x,y,a) in enumerate(((-.52,-.18,20),(-.62,-.30,-14))): LT.slice_(Tr((x,y,z+.010))@Rz(a)@Rx(90),1.15)
    if kind=='bullets':
        for i,(x,y) in enumerate(((-.24,.02),(-.16,.03),(-.08,.0),(.0,.02),(.08,.01),(.16,.03),(.24,.01))): LT.bullet(1.3,(x,-.35+y,z))
    if kind=='chips':
        pass
    if kind=='deck': D.half(0).location=(0,-.35,z)
def piles(s,which,tops=1):
    """what is left of them: the same four heaps as in chapter 2"""
    import den as D
    W=dict(d=(.0,-.60),b=(.60,-.64),g=(-.58,-.62),k=(-1.50,-.98)); row=which=='row'      # row: all four on the table, for the last page
    if row: W=dict(b=(.68,-.46),d=(.23,-.38),g=(-.23,-.46),k=(-.68,-.38)); which='bdgk'
    for w in which:
        x,y=W[w]; big=w=='k' and not row; q=LT.pile((x,y),**(dict(R=.44,H=.36) if big else dict(R=.25 if row else .31,H=.27 if row else .30,n=560,floor=.902)),seed=ord(w)); t=q.top()
        if tops:
            if w=='g': LT.shades((x,y+.10,t+.02),(-14,6,180),1.05)
            if w in'dk': LT.bullet(2.2,(x+.01,y+.03,t-.05),shop=1)
            if w=='b': g_=LT.blackgun(); g_.matrix_world=Tr((x-.05,y+.06,t+.03))@Rz(80)@Ry(-80)@Matrix.Scale(1.25,4)
def den(who='bdgk',look=(0,1.6,1.55),face='calm',h=None,top=None,pile='',extra=None,tops=1,bare=0,**per):
    @env(**DEN)
    def f(s):
        import den as D
        D.build(); D.light(); s.lamp((-.6,1.4,1.5),(-.2,-1.4,1.45),45,1.2); tabletop(top,s) if top else None; frogs(s,who,look,face,per)
        if h is not None: him(s,**h)
        if pile: piles(s,pile,tops)
        if extra: extra(s)
    return f
def him(s,at=FRONT,yaw=0,look=(0,-1.3,1.55),face='calm',aim=None,gun=1,L=None,R=None,lean=(0,0),ext=.54,open_=False,who='shrimp',k='h',extra=None,**kw):
    r=s.aim(aim,ext) if aim else R or (HIPGUN if gun else REST['R']); s.stand(k,who,at,yaw,look=look,face=ex(face),R=r,L=L or REST['L'],lean=lean,**kw)
    if gun: s.shoot(k,open_=open_)
    if extra: extra(s)
def turn(k,cut=1.34,hit=None,away=(0,-.8,.1),**kw):
    """goes into extra=: marks who turns; panels.py calls it once the picture is posed"""
    def f(s): s.half=lambda R:s.noodle(k,cut,hit,away,**kw)
    return f
def many(*F):
    def f(s): [g(s) for g in F]
    return f
def sling(s,black,k,to,t=.5,kind='bullet',size=2.2):
    """the thing that flies, between the gun and where it goes"""
    m=V(s.PT['gun']); g=V(to); p=m.lerp(g,t); q=(g-m).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()
    if kind=='bullet': LT.bullet(size,M=Tr(p)@q)
    if kind=='button': LT.button(Tr(p)@q@Rx(50),size)
    if kind=='chip': LT.chip(Tr(p)@q@Rx(50),size)
    if kind=='crust': LT.slice_(Tr(p)@q@Rx(20),size,crust=1)
    s.PT['fly']=tuple(p); s.PT['from']=tuple(m)
def flies(to,t=.5,kind='bullet',size=2.2): return lambda s:sling(s,0,None,to,t,kind,size)
# ------------------------------------------------------------------ the cover, and things on their own
@env(**FLAT)
def cover(s):
    LT.bullet(40,(0,0,0))
    for k,at,yaw,q in(('b',(-.62,-.62),18,TABLE),('d',(.60,-.72),-16,DREAMY),('k',(1.30,-.05),-34,DREAMY),('g',(-1.38,.02),30,FOLD)):
        s.stand(k,KIND[k],at,yaw,look=(0,-.05,1.95) if k!='b' else (0,-6,1.7),face=E['dream'] if k!='b' else dict(smile=1.,slit=.4),**(q if k!='b' else FOLD))
@env(**FLAT)
def onebullet(s): LT.bullet(20,(0,0,0))
@env(**FLAT)
def paper(s): LT.permit(Tr((0,0,1.2)),1.2)
@env(**FLAT)
def hisgun(s):
    import revolver as RV; g=RV.revolver(); g.matrix_world=Tr((0,0,1.2))@Rz(-90)@Matrix.Scale(4,4)
# ------------------------------------------------------------------ dreams
BT=(.55,.60); BY=-1.05
def border(face='calm',o='calm',boss={},small={},who='bk',extra=None,officer=1,oh=None,pile=0):
    @env(**DAY)
    def f(s):
        import places as PL
        PL.border(); per=dict(b=dict(at=(-.05,-1.45),yaw=180,look=(.3,.6,1.5),face='calm',**CARRY),k=dict(at=(.42,-1.0),yaw=184,look=(.5,.6,1.5),face=face)); per['b'].update({a:c for a,c in boss.items() if a not in('open','nocase')}); per['k'].update(small); frogs(s,who,None,'calm',per)
        if 'b' in who and not boss.get('nocase'):
            import goods as GD; c=GD.Case(); c.root.matrix_world=held(s,'b','Right',(.12,-.10,.0)); c.open(1,95 if boss.get('open') else 0)
        if officer: s.stand('o','o',BT,0,look=(.42,-1.,1.5),face=ex(o),**(oh or dict(R=REST['R'],L=H((.10,.34,-.06),(-.3,1,.3),(0,0,1),10))))
        if pile: q=LT.pile(BT,.46,.40,seed=5); LT.cap((BT[0]-.02,BT[1]-.02,q.top()-.02),(8,-14,10),(.12,.125,.055),1.3)
        if extra: extra(s)
    return f
def bcase(d): d=dict(d); return d
def game(o='smile',d={},extra=None,victim=1,pile=0,top=None,**k):
    """the dealer and the tourist again, only better"""
    @env(**DEN)
    def f(s):
        import den as D
        D.build(); D.light(); s.lamp((-.6,1.4,1.5),(-.2,-1.4,1.45),45,1.2); tabletop(top,s) if top else None; frogs(s,'d',(0,.55,1.55),'calm',dict(d={**FOLD,**d}))
        if victim: s.stand('o','m',(0,.60),0,look=(0,-1.28,1.55),face=ex(o),**k.get('oh',REST))
        if pile: q=LT.pile((0,.62),.46,.40,seed=9)
        if extra: extra(s)
    return f
def beat(n):
    """Rock Salt's dream, before the mountain. 0 one policeman, 1 a heap, 2 two more on both sides of it, 3 three heaps, and then their car"""
    @env(**FLAT)
    def f(s):
        import noise as NO
        heap=lambda x,y,sd,k=1.:(lambda q:LT.cap((x-.02,y-.02,q.top()-.02),(8,-14,60*(sd%3)-40),k=1.4))(LT.pile((x,y),.50*k,.44*k,seed=sd))
        cop=lambda k,x,y:s.stand(k,'o',(x,y),-90,look=(-1,0,1.5),face=E['shock'],**UP)
        T={0:(.75,0,1.22),2:(.45,.12,1.22),3:(2.05,.10,.90)}.get(n); gx={0:-1.05,2:-1.55,3:-1.85}.get(n)
        if T: frogs(s,'g',None,'calm',dict(g=dict(at=(gx,0),yaw=90,look=(1.,0,1.3),face=dict(smile=1.4,croak=.7),aim=T,L=REST['L']))); sling(s,0,None,T,.42,'bullet',2.8)
        if n==0: cop('o',.75,0)
        if n==1: heap(0,0,5)
        if n==2: cop('o',.55,.10); cop('o2',1.95,.10); heap(1.25,-.10,5,1.1)
        if n==3: heap(.35,.05,5); heap(1.35,.05,7); heap(.85,-.55,8); s.half=halfcar(NO.cruiser(),Tr((3.75,.75,0))@Rz(-78),T)
    return f
def halfcar(c,M,hit):
    """the police car in the moment after the shot: the half with the motor is spaghetti already, the half with the trunk is still a car"""
    c.root.matrix_world=M; cut=M@V((0,-.15,0)); d=(M.to_3x3()@V((0,-1,0))).normalized()
    def go(R):
        import melt
        bpy.context.view_layer.update(); L=[]
        def walk(o):
            L.append(o); [walk(q) for q in o.children]
        walk(c.root); f=lambda p:(p-np.array(cut))@np.array(d)+.06*melt.wave(p*.7,.4)
        melt.melt(R,L,f,tuple(M@V((0,-2.4,.75))),tuple(d*.8+V((0,-.5,.45))),n=1500,k=40,step=.045,rad=.021,fly=70,fl=(.5,1.3),cone=.6,fringe=260,seed=3,lid=.9)
        R.PT['hit']=tuple(M@V((0,-2.4,.75)))
    return go
@env(**FLAT)
def feast(s):
    """a mountain of spaghetti that was a police department, and one diner"""
    q=LT.pile((0,0),1.75,2.05,n=1500,meat=12,seed=6,rad=.011); r=random.Random(3)
    for i,(a,u) in enumerate(((-112,.34),(-80,.10),(-128,.60),(-98,.72),(-40,.42))):
        R=1.75*u; z=2.05*max(0,1-u**2.1)**.85; LT.cap((R*math.cos(math.radians(a)),R*math.sin(math.radians(a)),z+.03),(18*u+10,r.uniform(-24,24),r.uniform(-50,50)),k=2.0)
    s.stand('g','big',(.95,-2.35),-6,look=(.2,-6,1.7),face=dict(smile=1.4,croak=.7),R=REST['R'],L=H((.42,.16,-.02),(.1,.3,1),(-1,.3,0),40)); LT.napkin(s.A['g'].p); s.A['g'].bake([1]); LT.bigfork(held(s,'g','Left',(0,.02,.30))@Ry(6))
NB=(-1.15,.55); NN=(.40,.62)
def nana(b='smile',n='calm',boss={},nh=None,extra=None):
    @env(**DAY)
    def f(s):
        import places as PL
        PL.street('milk'); per=dict(b=dict(at=NB,yaw=90,look=(NN[0],NN[1],1.05),face=b,**CARRY)); per['b'].update(boss); frogs(s,'b',None,'calm',per)
        s.stand('o','n',NN,-90,look=(NB[0],NB[1],1.55),face=ex(n),**(nh or dict(R=REST['R'],L=REST['L'])))
        if not boss.get('aim') and not boss.get('R'):
            import goods as GD; c=GD.Case(0); c.root.matrix_world=held(s,'b','Right',(.12,-.10,.0)); c.open(1,0)
        if extra: extra(s)
    return f
# ------------------------------------------------------------------ his office at night
OD=.8216; BUL=[(.27+.03*(i%2),.49-.052*i) for i in range(7)]      # his seven bullets, out of the gun, standing on the desk in a row: a reader can count them
def office(sleep=1,who='',per={},gun='shut',tongue=None,extra=None,look=(0,1.0,1.1),door=.95,face='shut',loose=7,clean=1):
    """the desk is at y .55 and he sits behind it (+Y). The door is at x .95, y -2.7. The camera is on the +X side: door and frogs left, he right"""
    @env(**NIGHT)
    def f(s):
        import noir as NO,revolver as RV,base
        NO.office(door=door,bright=1.); NO.lamp((-.62,.62,OD)); base.put('GreenChair_01',(0,1.42,0),0)
        if gun:
            g=RV.revolver(0. if gun=='shut' else 1.,0); M=Tr((.50,.52,OD+.030))@Rz(118)@Ry(-90)@Matrix.Scale(1.5,4); g.matrix_world=M; C=RV.axis(M,0. if gun=='shut' else 1.); s.cyl=C
            for x,y in BUL[:loose]: LT.bullet(1.28,(x,y,OD+.004))
            if clean:
                for o in list(bpy.data.objects):
                    if 'notepad' in o.name or 'yellow_pad' in o.name: o.hide_render=True
            s.PT['gunat']=tuple(C.translation); s.PT['gun']=tuple(C.translation)
        if sleep: s.sit('h','shrimp',Matrix.Identity(4),0,y=1.28,z=.52,spine=46,pelvis=(12,0,0),head=(-8,42,12),face=ex(face),R=dict(at=(-.20,.62,OD+.03),world=1,dir=(1,-.35,0),palm=(0,0,-1),grip=14,pole=(-1,.2,.1)),L=dict(at=(.16,.60,OD+.04),world=1,dir=(-1,-.35,0),palm=(0,0,-1),grip=14,pole=(1,.2,.1)))
        frogs(s,who,look,'wide',per)
        if tongue:
            import den as D
            a=s.A[tongue['who']]; mo=a.mouth(0)+a.world(0).to_3x3()@V((0,.06,0))+V((0,0,-.012)); to=V(tongue.get('to') or s.cyl.translation+V((0,0,.05))); P=D.lash(mo,to,1,tongue.get('sag',.12),0,0); D.Tongue(lambda t:P).tick(0)
            
            r=random.Random(2); s.PT['tip']=tuple(to)
            for i in range(tongue.get('b',0)): q=P[-2-tongue.get('gap',11)*i]; LT.bullet(1.55,M=Tr(q+V((0,0,.010)))@Rz(r.uniform(-60,60))@Rx(r.uniform(-25,25)))
        if extra: extra(s)
    return f
def gunshow(kind):
    """his gun on its own, by the reference sheet: open, with the last of a shop's seven bullets going in ('load'), or on its side with the price from the yard sale ('sale')"""
    @env(**FLAT)
    def f(s):
        import revolver as RV
        if kind=='sale': RV.revolver().matrix_world=Tr((0,0,1.2))@Rz(-90)@Matrix.Scale(4,4); LT.sticker(Tr((-.02,-.30,1.02))@Ry(8),.62); return
        g=RV.revolver(1.,7,{1:.034}); g.matrix_world=Matrix.Scale(10,4)      # as on the sheet
    return f
def fist(at,d,u=(0,0,1),pole=(.8,-.2,-.7)):
    """a right hand that holds the revolver where you want it: at (out, forward, up) from the chest, the barrel along d, the sights towards u"""
    def f(a):
        from actor import blade_hand
        G,P=a.solve(0); W=a.world(0); M=W.to_3x3(); q=lambda v:M@V((-v[0],-v[1],v[2])); return blade_hand(W@(P['Spine2']+V((-at[0],-at[1],at[2]))),q(u),q(d),grip=62,pole=q(pole))
    return f
@env(**FLAT)
def shopbox(s): LT.ammobox(Tr((0,0,1.2)),6)
@env(**FLAT)
def wall(s):
    """what hangs by the door: the permit, and right beside it this week"""
    pin=LT.mat('RedLead',(.80,.10,.06),.35); LT.permit(Tr((-.52,0,1.27))@Ry(-3),.92); LT.calendar(Tr((.50,0,1.18))@Ry(2),.86)
    for x,z in((-.52,1.565),(.50,1.68)): LT.prim('cyl',V((x,-.02,z)),(.05,.05,.03),pin,(pi/2,0,0),.004,20).name='badgepin'
@env(**FLAT)
def grand(s):
    """the Boss, for the last time: nothing round him but what he turns into"""
    A_=lambda z:H((.42,.14,z),(.5,.2,1),(0,1,.1),2,(1,-.2,-.6)); s.stand('b','boss',(0,0),0,look=(.05,-6,2.2),face=dict(gape=1.,shock=1.),R=A_(.46),L=A_(.38)); turn('b',1.33,(0,-.20,1.20),(0,-.6,.1),n=560,fly=0)(s); LT.glory((0,-.10,1.10),front=-1)
OVER=dict(R=H((.10,.14,.52),(-.25,.1,1),(-1,0,.1),18,(1,.1,.0)),L=H((.10,.14,.52),(-.25,.1,1),(-1,0,.1),18,(1,.1,.0)))
def loaf(s):
    """the bread, over the small one's head"""
    import goods as GD; bpy.context.view_layer.update(); m=(held(s,'k','Right').translation+held(s,'k','Left').translation)/2; b=GD.bread(); b.name='bagbread'; b.matrix_world=Tr(m+V((0,0,.02)))@Rz(s.A['k'].d['yaw']+75)@Matrix.Scale(1.8,4)
def deckinhand(s):
    import den as D; D.half(0).matrix_world=held(s,'d','Right',(0,-.02,.08))@Rx(90)@Matrix.Scale(1.35,4)
