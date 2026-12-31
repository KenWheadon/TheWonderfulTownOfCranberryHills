"""book_panels.py : the two pictures drawn for Volume 3 itself. Run inside chapter 15's code: panels.py of ~/w/film15 executes this file at its end (see TODO.md).
husband : Shrimp Detective in his apron takes aim with a feather duster, and his hat flies off.   welcome : the town in front of his house."""
import film as _F,house as HO
_make=_F.Set.make
def make(s,who):
    if who=='salandra': import opinion; return opinion.salandra()
    if who=='eel': import eel; return eel.eel()
    if who=='husband': import shrimp; return HO.apron(shrimp.shrimp(hat=False))
    return _make(s,who)
_F.Set.make=make
WAVE=H((.34,.26,.42),(.1,.1,1),(0,1,0),4); OPENARMS=dict(R=H((.46,.20,.10),(.8,.3,.4),(0,.3,1),6),L=H((.46,.20,.10),(.8,.3,.4),(0,.3,1),6))
def kart(at,yaw,k=1.,pose='shout',M=None):
    def g(S):
        M_=M or Tr(at)@Rz(yaw)@Matrix.Scale(k,4); a=W.finley(M_,pose); S.A['f']=a; S.fires.append((M_@V(a.meta['head'])+V((0,0,.04)),.36*k,(.1,0,.9) if M is None else (0,.9,.35),11,5))
    return g
def bag(k,x=0,size=1.4): return lambda S:W.sack(Tr(S.A[k].grip('Right',0).translation+V((x,-.06,-.03))),size)
def cane(S): W.cane(Tr(S.A['c'].grip('Right',0).translation)@Rx(-4))
def coats(S):
    """his suit and the Chief's get a name of their own, so that ink.py (town=1) can draw them as in the other chapters"""
    for k in('s','e'):
        if k not in S.A: continue
        for o in S.A[k].p.parts.values():
            for m_ in o.data.materials:
                if m_ and m_.name.startswith('outfit_toigo_male'): m_.name='ShCoat_'+k
LK=(0,-9,1.6); CU=HO.cube
def held(a,side='Right',off=(0,0,0),turn=0,tilt=0): q=Rz(a.d['yaw']); return Tr(a.grip(side,0).translation+q.to_3x3()@V(off))@q@Rz(turn)@Rx(tilt)
def homefront(y=.9):
    """his house from the front path: boards, a door with a mat, two windows, a roof, a fence"""
    HO.flat(-30,-14,30,30,-.01,'HsGrass','grass'); HO.flat(-1.0,-14,1.0,y,.0,'HsPath','path'); [HO.flat(-1.0,-6+.95*i,1.0,-5.96+.95*i,.003,'HsPapB','slab') for i in range(int((y+6)/.95)+1)]
    X=3.3; CU((0,y+.1,1.6),(2*X,.2,3.2),'HsTrim','wallf',bevel=0); [CU((0,y-.012,.2*i),(2*X,.02,.014),'HsPapB','board',bevel=0) for i in range(1,16)]
    HO.quad([(-X-.35,y-.35,3.12),(X+.35,y-.35,3.12),(X-.7,y+1.6,4.75),(-X+.7,y+1.6,4.75)],'HsCab','roof'); CU((0,y-.35,3.12),(2*X+.7,.10,.16),'HsTrim','eaves',bevel=0); CU((2.0,y+1.0,4.7),(.5,.5,1.3),'HsTrim','chimney',bevel=0); CU((2.0,y+1.0,5.36),(.62,.62,.10),'HsWood','chimney',bevel=0)
    CU((0,y-.03,1.14),(1.22,.08,2.30),'HsTrim','doorf',bevel=0); CU((0,y-.06,1.09),(1.0,.08,2.14),'HsRugC','door',bevel=0); HO.ball((.40,y-.13,1.05),.07,'HsTrim','knob')
    for x in(-2.05,2.05):
        CU((x,y-.03,1.62),(1.36,.08,1.30),'HsTrim','winf',bevel=0); CU((x,y-.05,1.62),(1.16,.08,1.10),'HsWood','win',bevel=0); CU((x,y-.10,1.62),(.05,.03,1.10),'HsTrim','winb',bevel=0); CU((x,y-.10,1.62),(1.16,.03,.05),'HsTrim','winb',bevel=0)
    for a,b in((-14,-X),(X,14)): HO.picket(a,b,y+.3)
    for x,z,k in((-5.6,4.5,1.5),(5.9,5.5,1.7),(-8.5,7.,1.6),(9.5,7.5,1.8)): HO.tree((x,z),k)
def welcome(S):
    S.fires=[]; homefront()
    for g in(walk('s','husband',(.0,-3.95),0,LK,'stern',R=H((.30,.20,.16),(.15,.25,1),(-1,0,0),62),L=HIP,tail=False),lambda S:HO.duster(held(S.A['s'],tilt=-6)),
        walk('w','salandra',(.80,-3.25),-8,LK,'smile',R=REST,L=WAVE),
        walk('e','eel',(1.50,-2.45),-14,LK,'calm',R=REST,L=REST),
        walk('c','cyclops',(-.80,-2.05),8,LK,'smile',R=H((.10,.44,-.18),(-.2,.6,-.5),(-1,0,-.2),70),L=REST),cane,
        walk('i','inspector',(.62,-1.45),-4,LK,'stern',R=REST,L=REST),
        walk('g','pig',(-2.62,-2.1),16,LK,'smile',R=WAVE,L=REST),
        walk('b0','burglar0',(-1.78,-2.0),14,LK,'smile',R=H((.18,.16,.20),(-.1,-.2,1),(-1,0,0),62),L=REST),bag('b0',-.1,1.2),
        walk('b','boss',(-1.12,-2.95),12,LK,dict(smile=1.),R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12)),lambda S:armful(S,'b'),
        snail(-1.55,-4.45,'vase',50,0,look=(-.6,-9,1.)),kart((1.52,-4.35,0),-30,.92)): g(S)
    coats(S)
# ------------------------------------------------------------------ the title
def husband(S):
    """he aims a feather duster as if it were his gun. Everything a house husband has to do with flies round him, and his hat flies off"""
    S.fires=[]; S.stand('s','husband',(0,-.95),14,look=(-.5,-6,1.0),face=E('stern'),R=H((.30,.48,-.04),(.55,1,.15),(-1,0,0),62),L=H((.58,.12,.34),(.8,.1,.7),(0,1,0),6),tail=True,lean=(8,0)); HO.duster(held(S.A['s'],turn=-40,tilt=62),1.15)
    HO.fedora((.66,.25,2.46),(-14,24,-20),1.2); HO.vacuum(Tr((.98,.55,.52))@Rz(-24)@Rx(4)@Ry(10),1.25,hose=[(.75,-.3,.45),(.3,-.55,.12),(-.4,-.45,.05),(-.95,-.1,.10),(-1.2,.2,.45)])
    HO.vase(Tr((-.95,.55,2.02))@Ry(-28),1.15); n=set(bpy.data.objects); HO.plate((0,0,0),1,1.9); bpy.context.view_layer.update(); M=Tr((-1.0,.35,.62))@Ry(-12)@Rx(20)
    for o in set(bpy.data.objects)-n:
        if o.parent is None: o.matrix_world=M@o.matrix_world
    HO.ketchup(Tr((1.0,.2,1.72))@Ry(38),2.0); HO.fork(Tr((1.02,-.1,1.35))@Ry(50),2.4)
    S.lamp((-1.6,-3.,2.6),(0,.2,1.2),120,1.6); coats(S)
def shift(v):
    def fn(bpy,R): R.sc.camera.data.shift_y=v
    return fn
p('welcome',welcome,(0,-8.05,1.52),(0,0,1.52),34,town=1)
p('husband',husband,(-.25,-4.1,.70),(.0,0,.92),56,town=1,set=dict(sun=(.3,-.8,.6)))
P['welcome'].update(box=(0,0),res=(2138,2170),sky=0.,fig=14); P['husband'].update(box=(0,0),res=(2138,3075),sky=0.,fig=14)
