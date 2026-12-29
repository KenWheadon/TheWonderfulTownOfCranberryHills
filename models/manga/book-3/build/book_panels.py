"""book_panels.py : the two pictures drawn for Volume 3 itself. Run inside chapter 15's code: panels.py of ~/w/film15 executes this file at its end (see TODO.md).
welcome : the town in front of the subway.   dive : Shrimp Detective comes down the shaft at the reader, and the town comes after him.
The dive is staged lying down: the camera looks along +Y and the shaft runs along +Y too, so 'up the shaft' is away from us."""
import film as _F
_make=_F.Set.make
def make(s,who):
    if who=='salandra': import opinion; return opinion.salandra()
    if who=='eel': import eel; return eel.eel()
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
LK=(0,-9,1.6)
def welcome(S):
    street(dict(at=(.0,-3.95),yaw=0,look=LK,f='stern',R=REST,L=HIP,tail=False),(
        walk('w','salandra',(.78,-3.25),-8,LK,'smile',R=REST,L=WAVE),
        walk('e','eel',(1.50,-2.45),-14,LK,'calm',R=REST,L=REST),
        walk('c','cyclops',(-.80,-2.05),8,LK,'smile',R=H((.10,.44,-.18),(-.2,.6,-.5),(-1,0,-.2),70),L=REST),cane,
        walk('i','inspector',(.50,-1.65),-4,LK,'stern',R=REST,L=REST),
        walk('g','pig',(-2.62,-2.1),16,LK,'smile',R=WAVE,L=REST),
        walk('b0','burglar0',(-1.78,-2.0),14,LK,'smile',R=H((.18,.16,.20),(-.1,-.2,1),(-1,0,0),62),L=REST),bag('b0',-.1,1.2),
        walk('b','boss',(-1.12,-2.95),12,LK,dict(smile=1.),R=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12),L=H((.12,.36,-.22),(-.3,1,.1),(0,0,1),12)),lambda S:armful(S,'b'),
        snail(-1.55,-4.45,'vase',50,0,look=(-.6,-9,1.)),kart((1.52,-4.35,0),-30,.92)))(S); coats(S)
# ------------------------------------------------------------------ the dive
def body(k,who,at,pitch,yaw=0,roll=0,f='fear',look=None,R=None,L=None,feet=((.16,.45,.05),(.20,.10,.22)),size=1.,**q):
    """somebody in the air. pitch: 90 = head first at us, 0 = upright. The hips are at `at`"""
    def g(S):
        M=Tr(at)@Ry(roll)@Rx(pitch)@Rz(yaw)@Matrix.Scale(size,4)@Tr((0,0,-.95)); S.sit(k,who,M,0,0,.95,look=look or (at[0]*.3,-6,at[2]*.3),R=R or OPENARMS['R'],L=L or OPENARMS['L'],face=E(f),feet=feet,pelvis=(0,0,0),spine=-8,**q)
    return g
def dive(S):
    S.fires=[]
    body('s','shrimp',(.05,.62,-.10),66,roll=-14,f=dict(gape=.7,aa=.9,frown=1.),tail=True,look=(0,-3,.0),R=lambda a:S.aim((-.10,-2.2,-.10),.62)(a),L=H((.50,.24,.22),(.9,.3,.3),(0,1,0),4))(S); S.shoot('s')
    for x in(body('w','salandra',(.98,1.75,.92),50,roll=34,f='joy',tail=True),
        body('c','cyclops',(-1.02,2.15,.72),40,roll=-32),
        body('b0','burglar0',(1.45,2.5,-.62),30,roll=70),
        body('b','boss',(-1.30,2.1,-.80),45,roll=-75,f=dict(gape=.8,aa=1.,shock=1.)),
        body('g','pig',(.42,2.7,3.0),45,roll=152),
        body('e','eel',(1.55,3.6,2.35),45,roll=-25),
        body('i','inspector',(-.75,4.6,2.9),40,roll=15,f='shout'),
        kart(None,0,1.,'fall',Tr((-1.55,2.9,2.15))@Ry(-25)@Rx(62))): x(S)
    for i,(x,y,z) in enumerate(((-.62,1.2,.72),(.62,1.0,-.62),(-.55,2.0,1.6),(.55,2.4,1.45),(1.9,2.6,.25),(-1.95,2.6,.1),(.5,3.4,2.9),(-1.9,4.2,3.4),(1.0,2.2,-1.1))): stickloaf(Tr((x,y,z))@Ry(47*i+20)@Rx(30*(i%3)),1.)
    S.lamp((-1.6,-3.,2.6),(0,1.2,0),160,1.6); coats(S)
def shift(v):
    def fn(bpy,R): R.sc.camera.data.shift_y=v
    return fn
p('welcome',welcome,(0,-8.05,1.52),(0,0,1.52),34,town=1)
p('dive',dive,(0,-1.0,0),(0,3,0),22,shift(.08),town=1,set=dict(sun=(.3,-.8,.6)))
P['welcome'].update(box=(0,0),res=(2138,2170),sky=0.,fig=14); P['dive'].update(box=(0,0),res=(2138,3075),sky=0.,fig=14)
# ------------------------------------------------------------------ the cover: he comes out of the hole at us, and Mr. Finley comes with him. One picture for each figure, cut out by pull_art.py
COVER=dict(sun=(.3,-.8,.6))
def cv_s(S):
    S.fires=[]; body('s','shrimp',(0,.62,0),60,roll=-8,f=dict(gape=.8,aa=.9,frown=1.),tail=False,look=(0,-3,.0),R=lambda a:S.aim((-.16,-2.2,-.02),.62)(a),L=H((.52,.10,.34),(.9,.1,.5),(0,1,0),4))(S); S.shoot('s'); S.lamp((-1.6,-3.,2.6),(0,.6,0),120,1.6); coats(S)
def cv_f(S): S.fires=[]; kart(None,0,1.,'fall',Tr((0,1.2,0))@Ry(20)@Rx(48))(S); S.lamp((-1.6,-3.,2.6),(0,1.,0),120,1.6)
def cv_w(S): S.fires=[]; body('w','salandra',(0,1.2,0),50,roll=26,f='joy',tail=True)(S); S.lamp((-1.6,-3.,2.6),(0,1.,0),120,1.6)
p('cv_s',cv_s,(.06,-1.0,.06),(.06,3,.06),25,town=1,set=COVER); p('cv_f',cv_f,(-.1,-1.9,.12),(-.1,3,.12),44,town=1,set=COVER); p('cv_w',cv_w,(.12,-1.9,.12),(.12,3,.12),44,town=1,set=COVER)
P['cv_s'].update(box=(0,0),res=(2400,2400),sky=0.,fig=14); P['cv_f'].update(box=(0,0),res=(1500,1700),sky=0.,fig=14); P['cv_w'].update(box=(0,0),res=(1500,1500),sky=0.,fig=14)
