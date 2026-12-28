"""SECOND OPINION, chapter 6, draft 3: pages, panels and cameras. Page size and margins come from trim.py. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face.
The rules of the redraw are those of chapter 1: turning into noodles and back is shown half-way, falling things get a panel for the edge, the fall and the landing, the camera goes to extremes, gutters slant."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,fn=None,cam=None,**k):
    """cam: a turns.cu(...), run before fn"""
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,cam=c,fn=seq(*[f for f in(T.tidy,cam,fn) if f]),**k); return id
PAGES=[]
FULL=(-.095,-.07,1.095,1.09); W_,H_=PW-2*MG,PH-2*MG-FOOT
def page(name,*rows,bg='white',edge=''):
    """rows of (y of the lower edge at the left, the same at the right, [panel ids], [(x at the top, x at the bottom) of each upright gutter]). Shares of the safe area. edge: sides (l t r b) that run off the paper"""
    x0,x1=FULL[0] if 'l' in edge else 0,FULL[2] if 'r' in edge else 1; o=[]; tl=tr=FULL[1] if 't' in edge else 0
    for n,(bl,br,ids,cuts) in enumerate(rows):
        if n==len(rows)-1 and 'b' in edge: bl=br=FULL[3]
        U=lambda x:(x,tl+(tr-tl)*x); B=lambda x:(x,bl+(br-bl)*x); C=[(x0,x0),*cuts,(x1,x1)]
        for i,id in enumerate(ids): (a,b),(c,d)=C[i],C[i+1]; o.append((id,inset([(MG+x*W_,MG+y*H_) for x,y in(U(a),U(c),B(d),B(b))])))
        tl,tr=bl,br
    PAGES.append(dict(name=name,rows=o,bg=bg,bleed='b' in edge))
def inset(q,g=GT/2):
    """moves every side in by half a gutter"""
    import math; n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
def full(name,id,**k): page(name,(1,1,[id],[]),edge='tlrb',**k)
def cover(bpy,R):       # him and his bowl, on nothing
    k={o.name for a in R.A.values() for o in a.p.parts.values()}
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k and not T.root(o).name.startswith('bowl'): o.animation_data_clear(); o.hide_render=True
def wife(at,z,**k):      # Salandra where the film shot has none
    def f():
        import shots as S
        return dict(g=S.GA(at=at,z=z,**k),cart=0)      # no cart: it would hide noodles, and it is not drawn on a flat ground
    return f
WK=.125; TZ=.86; CH=WK+.98
# ------------------------------------------------------------------ 1. the street
full('00',p('0a','S02',2.6,(11.62,.32,1.62),(10.38,1.36,1.36),35,fn=cover,solid=1,drop=('vo',),roll=-5))
page('01',(.62,.72,[p('1a','S01',2.9,(11.4,-2.6,5.2),(9.30,1.45,.75),29,roll=-10)],[]),(1,1,[p('1b','S01',2.2,(9.75,.55,.17),(8.95,1.42,.46),21,roll=9)],[]),bg='black',edge='tlr')
full('02',p('2a','S43',1.0,(11.05,-.62,1.12),(10.22,1.14,1.20),33,roll=-6,ground='red',lw=1.05,set=dict(cart=0),fn=T.half('g',1.06,(10.25,1.2,1.10),(.85,.75,.15),n=560,rad=.0105,floor=WK,fly=90,fl=(.4,1.15),fringe=70,cone=.55)))
page('03',(.17,.22,[p('3a','S02',2.2,cam=cu('s',4,2,.62,62,up=.085,roll=-5))],[]),(1,1,[p('3b','S02',2.7,(11.05,.80,2.35),(10.55,1.38,1.12),31,roll=11)],[]),edge='tlrb')
full('04',p('moon','S02',2.5,(12.25,1.75,.40),(10.36,1.22,1.62),29,roll=-6,drop=('vo',),hide=('tail','tree_small','street_lamp'),fn=T.moon((10.33,1.36,1.80),2.35,3.1)))
full('05',p('eye','S03',1.2,cam=T.ateye('s',1,60,-3,.20,58,up=-.034,side=.006,roll=-6),set=dict(hero=dict(blinks=[],face={'shock':[[0,1.5]]})),fn=T.welling('s',1,run=.024,reflect=(-.30,.34),size=.30)))
page('06',(.40,.33,[p('drip','S03',1.2,cam=cu('s',62,-6,.30,40,up=.045,side=.03,roll=6),set=dict(hero=dict(blinks=[],face={'shock':[[0,1.2]]})),fn=T.welling('s',1,run=.02,drip=.085)),p('fall','S03',1.2,cam=cu('@bowl',62,-4,.62,42,up=.38,roll=-4),ground='black',nofg=('s',),fgr=('bowl',),fn=T.tear((.02,-.02,.40),.032,.30))],[(.56,.48)]),(1,1,[p('splash','S03',1.2,cam=cu('@bowl',62,9,.52,40,up=.17,roll=8),ground='black',nofg=('s',),fgr=('bowl',),lw=1.05,fn=T.splash((.095,-.055,.150),.050))],[]),bg='black',edge='tlrb')
# ------------------------------------------------------------------ 2. the doctor
page('07',(.46,.40,[p('5a','S04',2.0,(1.75,-1.75,2.72),(-.18,.86,.98),24,roll=8)],[]),(1,1,[p('5b','S05',.9,(.34,.12,1.12),(.05,.56,1.05),46,roll=-7),p('5c','S05',.9,cam=cu('a',8,-20,.80,33,up=.02,roll=7))],[(.40,.52)]))
page('08',(.36,.30,[p('6a','S05',2.1,(.02,-.10,.99),(.02,.60,1.035),36,roll=-4)],[]),(.60,.56,[p('6b','S05',3.6,cam=cu('a',-8,-8,.55,56,up=.055,roll=6))],[]),(1,1,[p('6c','S06',.9,cam=cu('s',26,-10,.75,33,up=.06,roll=-7))],[]))
page('09',(.30,.36,[p('7a','S07',1.4,cam=cu('a',-34,-4,.75,46,up=.04,roll=-6))],[]),(1,1,[p('7b','S07',4.0,(-.34,.20,1.10),(.12,1.36,1.55),27,roll=9)],[]),edge='tlrb')
page('10',(.27,.21,[p('8a','S08',1.2,cam=cu('s',18,0,.62,54,up=.09,roll=5))],[]),(.56,.62,[p('8b','S09',.7,cam=cu('a',-34,2,.85,32,up=.03,roll=-8))],[]),(1,1,[p('8c','S09',2.8,(-.10,.18,1.16),(.10,1.34,1.52),30,roll=6)],[]))
# ------------------------------------------------------------------ 3. the surgeons
page('11',(.50,.58,[p('9a','S10',2.0,(.75,-1.15,2.72),(.02,.62,1.02),19,roll=-10)],[]),(1,1,[p('9b','S10',2.2,(0,.22,.90),(0,.74,2.05),11,fn=T.gone('bowl'),roll=5)],[]),edge='tlrb')
# every tool the same way: her eyes ask for it, a hand brings it, and then she uses it
eyes=lambda id,s,r:p(id,s,.5,cam=cu('b',0,-30,.50,50,up=.06,roll=r))
hand=lambda id,s,r,**k:p(id,s,.89,(-.24,.26,TZ+.57),(-.30,.70,TZ+.405),34,roll=r,**k)
def atwork(kind,**h):       # the film never shows her at it
    def f():
        import shots as S
        return dict(b=S.SG(hands=S.hands(**{q:S.H(v[0],v[1],v[2],v[3],pole=(1,-.1,-.4),world=1) for q,v in h.items()}),look=S.at_(0,.60,TZ+.15),blinks=[]),c=S.NU(),prop=[dict(kind=k,by='b',hand=q) for k,q in kind])
    return f
NOHAT=('wifehat','wifepearls')      # they take her hat off to work
CUT=(-.035,.505,TZ+.180); TW=(-.01,.545,TZ+.215)
page('12',(.25,.22,[eyes('sc1','S11',4),hand('sc2','S11',-7)],[(.42,.37)]),(.50,.54,[p('sc3','S11',1.3,(.12,-.12,TZ+.40),(-.05,.58,TZ+.225),33,roll=8,hide=NOHAT,set=atwork([('scalpel','Right')],R=((-.115,.60,TZ+.335),(.35,1,-.55),(.3,-.3,-.9),52),L=((.15,.68,TZ+.22),(.1,1,-.6),(.3,-.3,-.9),35)),fn=seq(T.aim('scalpel','b','Right',CUT,.085,1.45),T.cutends(CUT)))],[]),(.75,.71,[hand('fk2','S12',6),eyes('fk1','S12',-4)][::-1],[(.42,.48)]),(1,1,[p('fk3','S12',1.3,(.08,-.24,TZ+.40),(-.03,.60,TZ+.285),33,roll=-7,hide=NOHAT,set=atwork([('fork','Right')],R=((-.10,.63,TZ+.42),(.35,1,-.55),(.3,-.3,-.9),52),L=((.15,.68,TZ+.22),(.1,1,-.6),(.3,-.3,-.9),35)),fn=seq(T.aim('forkg','b','Right',TW,.055,1.6),T.twirl(TW,(-.35,.25,.9))))],[]))
def cheeses():
    import shots as S
    return dict(b=S.SG(hands=S.hands(R=S.H((-.22,.70,TZ+.36),(-1.,.35,.05),(.05,.1,1),50,pole=(.8,-.1,-.8),world=1),L=S.H((.24,.70,TZ+.36),(-1.,.35,.05),(-.05,.1,1),12,pole=(.8,-.1,-.8),world=1)),look=S.at_(0,.6,TZ+.3),blinks=[]),d=S.SE(hands=S.hands(L=S.H((.36,.70,TZ+.45),(-.15,1,-.15),(0,-.1,-1),40,pole=(1,-.1,-.6),world=1)),look=S.at_(.2,.7,1.2)),prop=[dict(kind='grater',pas=('c','b',.90)),dict(kind='cheese',by='d',hand='Left',big=1.3)])
GR=(.02,.545,TZ+.36)
def grate(bpy,R):
    from mathutils import Matrix as M,Vector as V
    g=V(R.A['b'].grip('Right',R.pt).translation); T.pose('cheeseg',M.Translation(g+V((.062,.004,.012)))@M.Rotation(.3,4,'X')@M.Rotation(1.2,4,'Z'),.95); T.pose('grater',M.Translation(V((g.x+.150,g.y+.030,GR[2]-.02)))@M.Rotation(.30,4,'X')@M.Rotation(-.12,4,'Y'),1.25)
page('13',(.40,.34,[eyes('pm1','S13',4),p('pm2','S13',.89,(.0,-.02,TZ+.60),(.0,.72,TZ+.39),21,roll=-6,hide=NOHAT,set=cheeses)],[(.36,.30)]),(1,1,[p('pm3','S13',1.3,(-.10,-.30,TZ+.50),(.035,.60,TZ+.345),35,roll=7,hide=NOHAT,set=atwork([('grater','Left'),('cheese','Right')],R=((-.050,.445,TZ+.50),(.35,.5,-.3),(.1,1,-.1),40),L=((.055,.60,TZ+.675),(-.2,1,-.1),(-.1,0,-1),52)),fn=seq(grate,T.shreds((-.005,.47,TZ+.38),.045,.235)))],[]),edge='tlrb')
page('14',(.60,.52,[p('11a','S14',1.8,(-.30,-1.25,.42),(.02,.70,1.38),21,roll=8,hide=('tail',))],[]),(1,1,[p('11b','S15',.9,cam=cu('s',14,2,.62,46,up=.075,roll=-7)),p('11c','S16',.9,cam=cu('b',-12,-4,.72,44,up=.05,roll=6))],[(.47,.55)]))
page('15',(.27,.33,[p('12a','S16',2.4,cam=cu('b',-20,-6,.62,44,up=.05,roll=-5))],[]),(1,1,[p('12b','S17',1.2,(.16,-.46,.40),(-.13,.05,.275),30,roll=8)],[]),edge='tlrb')
page('16',(.50,.43,[p('mon','S17',1.2,(-.36,-.06,.385),(-.400,.36,.315),43,roll=-6)],[]),(.72,.76,[p('thank','S15',.9,cam=cu('s',-14,-4,.62,40,up=.065,roll=6),set=dict(hero=dict(face={'smile':[[0,.8]],'blink':[[0,1.]]},blinks=[.9])))],[]),(1,1,[p('best','S15',1.3,cam=cu('s',24,-8,.72,38,up=.045,roll=-6),set=dict(hero=dict(face={'smile':[[0,1.]]},blinks=[])))],[]))
# ------------------------------------------------------------------ 4. the psychiatrist
page('17',(.50,.58,[p('13a','S18',2.0,(-1.9,-1.95,2.68),(-.10,1.1,.72),21,roll=-9)],[]),(1,1,[p('13b','S19',2.3,fexp=2.3,cam=cu('f',-26,-6,1.0,28,up=-.03,roll=8))],[]))
BC=(-.60,.50,.545); RB=.036
page('18',(.24,.19,[p('14a','S20',.6,(-.52,-.12,.70),(-.60,.50,.665),36,roll=3)],[]),(.50,.54,[p('14b','S20',.6,(-.34,-.10,.84),(-.55,.42,.68),46,roll=-8,fn=T.ball((-.525,.345,.705),RB))],[]),(1,1,[p('14c','S20',.6,(-.30,-.55,.56),(-.50,.33,.55),52,ground='black',fgr=('bowl',),fn=T.ball((-.46,.24,.38),.058,.28)),p('14d','S20',.6,(-.20,-.20,.66),(-.42,.17,.585),46,roll=6,fn=T.ball((-.42,.17,.575),RB,.2)),],[(.52,.44)]))
page('19',(.22,.28,[p('15a','S21',.7,fexp=2.4,cam=cu('f',-6,-6,.62,54,up=.055,roll=-5))],[]),(1,1,[p('15b','S21',1.7,fexp=2.3,cam=cu('f',18,-4,.85,27,up=.0,roll=9))],[]))
def blot(**k):       # he holds the blot up himself
    def f():
        import shots as S
        o=dict(f=S.FS(hands=S.hands(R=S.H([.40,.28,.0],(.1,.5,1),(0,.9,-.2),46,pole=(1,-.2,-.7)),L=S.H([.03,.30,-.20],(-.5,.7,.2),(-.4,-.5,.8),40)),**k),bowl=S.BB); return o
    return f
page('20',(.40,.46,[p('ror1','S19',2.3,fexp=2.3,cam=cu('f',-22,-4,1.05,28,up=-.03,side=-.08,roll=7),set=blot(),drop=('prop',),fn=T.card('f','Right',(.1,.3,1.45),.30,.24,.11))],[]),(.70,.65,[p('ror2','S19',1.0,cam=cu('@bowl',-50,27,.80,27,up=.20,side=.03,roll=-6),set=blot(),drop=('prop',),fn=T.card('f','Right',(-.6,.4,1.1),.30,.24,.11))],[]),(1,1,[p('ror3','S21',1.7,fexp=3.2,cam=cu('f',-26,-8,.66,42,up=.05,roll=-7),set=dict(f=dict(blinks=[],face={'smile':[[0,0]],'shock':[[0,.5]]})))],[]))
page('21',(.24,.19,[p('16a','S22',.8,cam=cu('s',10,-3,.66,46,up=.07,roll=4))],[]),(.52,.56,[p('16b','S23',1.0,fexp=2.4,cam=cu('f',-22,-14,.72,38,up=.05,roll=-7))],[]),(1,1,[p('huh','S24',.4,cam=cu('s',-6,-2,.86,33,up=.05,roll=-10,side=.07),set=dict(hero=dict(blinks=[],face={'shock':[[0,.6]]})))],[]))
# ------------------------------------------------------------------ 5. the rocket scientist
page('22',(.55,.47,[p('17a','S25',2.0,(-1.15,-1.35,.38),(.10,1.7,1.62),19,roll=8,hide=('tail',))],[]),(1,1,[p('17b','S26',1.2,cam=cu('r',-12,4,.80,32,up=.04,roll=-8))],[]))
full('23',p('18a','S26',4.2,(-.06,.50,.95),(.42,1.60,1.66),18,roll=-12))
page('24',(.33,.38,[p('19a','S27',1.1,cam=cu('s',-8,-10,.80,31,up=.02,roll=6))],[]),(.55,.52,[p('19b','S28',.7,cam=cu('r',-6,0,.66,48,up=.06,roll=-6))],[]),(1,1,[p('19c','S28',2.7,cam=cu('r',-4,-14,1.0,22,up=-.02,roll=10))],[]),edge='tlrb')
page('25',(.63,.56,[p('20a','S29',1.7,(-4.1,-5.0,.28),(-1.15,-1.45,2.05),24,roll=8,hide=('tail',))],[]),(1,1,[p('20b','S29',.6,cam=cu('r',14,-6,.72,42,up=.05,roll=-6)),p('20c','S29',1.4,cam=cu('s',-20,-6,.66,42,up=.06,roll=6)),p('20d','S30',.9,(-.30,-1.75,3.02),(0,-.62,3.15),42,roll=-7)],[(.36,.31),(.66,.70)]),bg='black',edge='tlr')
full('26',p('21a','S31',1.55,(-3.9,-5.7,.25),(-1.25,-1.65,2.75),22,roll=-7,hide=('tail',)))
full('27',p('22a','S32',1.8,(.46,-.98,.60),(.03,0,.26),29,stars=420,roll=-12))
page('28',(.56,.50,[p('23a','S33',.35,(.55,-5.8,2.35),(-.12,-3.4,3.45),58,ground='black',fgr=('bowl','chute'),nofg=('s','r')),p('23b','S33',.70,(.95,-4.9,4.9),(-.02,-3.2,1.75),24,roll=9)],[(.42,.50)]),(1,1,[p('23c','S33',2.3,(.22,-4.75,1.62),(-.16,-3.3,1.34),31,roll=-6),p('23d','S33',3.4,(.10,-4.75,1.05),(.24,-3.1,1.42),25,roll=7)],[(.54,.46)]))
page('29',(.32,.38,[p('24a','S34',.72,cam=cu('s',14,-2,.50,38,up=-.03,roll=-6)),p('24b','S34',1.05,cam=cu('s',-8,0,.42,44,up=.0,roll=8))],[(.50,.42)]),(.62,.57,[p('24c','S34',1.9,cam=cu('s',0,4,.56,56,up=.05,roll=-4))],[]),(1,1,[p('24d','S34',3.3,cam=cu('s',20,-14,.70,26,up=.02,roll=8,side=-.08))],[]))
# ------------------------------------------------------------------ 6. the hot dog cart
page('30',(.56,.64,[p('25a','S35',3.4,(12.0,-3.2,4.5),(10.45,1.15,.95),28,roll=-10)],[]),(1,1,[p('25b','S36',1.75,(9.72,1.52,1.20),(10.90,1.22,1.50),21,roll=6)],[]))
def offer():
    import shots as S
    return dict(h=S.HV(yaw=2,look=S.at_(11.0,.5,1.66),hands=S.hands(R=S.H((10.60,1.66,CH+.33),(.0,1,-.35),(.2,.3,-.9),16,pole=(1,-.2,-.6),world=1)),lean=lambda t:(7,0),blinks=[]))
page('31',(.50,.57,[p('ven1','S37',.4,(10.72,.50,1.44),(10.67,1.98,1.52),25,roll=-7,set=offer,drop=('hero','prop'))],[]),(1,1,[p('ven2','S38',.4,cam=cu('@bowl',10,13,.50,38,up=.14,roll=6),drop=('prop',)),p('ven3','S37',1.0,cam=cu('s',10,-6,.58,46,up=.065,roll=-8),set=dict(hero=dict(blinks=[],face={'frown':[[0,0]],'shock':[[0,1.3]]})))],[(.44,.52)]))
page('32',(.33,.28,[p('26a','S37',1.2,cam=cu('s',-14,-14,.88,27,up=.02,roll=7,side=-.12))],[]),(.66,.72,[p('26b','S37',3.4,(10.42,.74,1.14),(10.72,2.10,1.62),21,roll=-8)],[]),(1,1,[p('26c','S38',1.0,cam=cu('h',-12,0,.58,54,up=.065,roll=5)),p('26d','S38',2.1,cam=cu(('h','Right'),-10,4,.60,38,up=.09,roll=-9))],[(.60,.52)]))
# what the vendor does, one thing to a picture: in with the tongs, up, over, ketchup
def vend(R,L=((10.80,1.60,CH+.17),(.6,.8,-.1),(.7,.2,-.5),30),kind='tongs',lean=8,look=(10.62,1.36,CH+.2),at=(10.66,2.10),**b):
    def f():
        import shots as S
        mk=lambda v:S.H(v[0],v[1],v[2],v[3],pole=(1,-.1,-.4),world=1)
        return dict(h=S.HV(at=at,look=S.at_(*look),lean=lambda t:(lean,0),hands=S.hands(R=mk(R),L=mk(L)),blinks=[]),bowl=dict(at=(10.62,1.36,CH),yaw=-10,toss=1,**b),prop=[dict(kind=kind,by='h',hand='Right',down=1)])
    return f
B0=(10.62,1.36,CH)
page('33',(.32,.38,[p('27a','S39',1.3,cam=cu('s',-14,-14,.80,29,up=.03,roll=-7))],[]),(.64,.58,[p('dig','S39',1.4,(10.40,.72,CH+.46),(10.62,1.38,CH+.21),35,roll=8,drop=('hero',),set=vend(((10.58,1.50,CH+.52),(.15,1,-.7),(.4,-.2,-.9),52)),fn=seq(T.aim('tongs','h','Right',(10.63,1.27,CH+.13),.15,1.7),T.gone('zz')))],[]),(1,1,[p('lift','S39',1.4,(10.34,.52,CH+.26),(10.62,1.52,CH+.37),26,roll=-8,drop=('hero',),set=vend(((10.42,1.60,CH+.74),(.15,1,-.4),(.4,-.2,-.9),52),look=(10.62,1.4,CH+.45)),fn=seq(T.aim('tongs','h','Right',(10.62,1.36,CH+.50),.15,1.7),T.lift()))],[]))
full('34',p('toss','S39',1.4,(10.44,.50,CH+.03),(10.63,1.55,CH+.60),20,roll=-9,drop=('hero',),set=vend(((10.58,1.58,CH+.64),(-.2,1,.5),(.4,-.2,-.9),52),look=(10.45,.8,CH+.62),lean=2,at=(10.94,2.02)),fn=seq(T.aim('tongs','h','Right',(10.42,1.40,CH+.66),.15,1.7),T.toss([(.0,.0,.14),(-.10,.0,.34),(-.24,.03,.58),(-.24,.04,.86),(-.02,.02,1.04),(.24,-.02,1.02),(.38,-.06,.80)])),hide=('umb',)))
SQ=vend(((10.62,1.56,CH+.56),(.1,1,.0),(1.,.05,.0),58),kind='ketchup',lean=8)
def tip_down(bpy,R):       # the bottle upside down in his fist, over the bowl
    from mathutils import Vector as V,Matrix as M
    g=V(R.A['h'].grip('Right',R.pt).translation); d=(V((10.60,1.36,CH+.20))-g).normalized(); q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); q.translation=g-d*.09; T.pose('ketchup',q,1.25,True)
page('35',(.36,.42,[p('sq1','S40',1.1,(10.36,.92,CH+.50),(10.62,1.52,CH+.49),40,roll=8,set=SQ,drop=('squirt',),fn=seq(tip_down,T.squirt(rad=.0095)))],[]),(1,1,[p('sq2','S40',1.1,(10.48,.66,CH+.52),(10.62,1.42,CH+.17),29,roll=-9,set=SQ,drop=('squirt',),fn=seq(tip_down,T.squirt(rad=.0125)))],[]),edge='tlrb')
page('36',(.58,.66,[p('28a','S41',1.3,cam=cu('s',12,-3,.70,25,up=-.02,roll=-9))],[]),(1,1,[p('28b','S41',.4,(10.36,.62,1.16),(10.62,1.36,1.24),32,roll=7,bang=1,fn=T.gone('zz'))],[]),edge='tlrb')
RZ=.60; BP=(10.62,1.36,CH)
full('37',p('29a','S41',1.0,(10.40,-.95,1.16),(10.62,1.36,1.62),45,roll=5,ground='red',nofg=('s','h'),fgr=('bowl',),lw=1.05,hide=('tail','umb'),set=wife((10.62,1.36),RZ,yaw=-10),fn=T.rise('g',RZ+1.12,BP)))
page('38',(.42,.36,[p('30a','S42',2.2,(11.62,-.50,1.50),(10.93,.85,1.62),25,roll=6)],[]),(.68,.72,[p('30b','S42',1.5,cam=cu('g',12,-4,.62,40,up=.12,roll=-6)),p('30c','S42',3.3,cam=cu('s',0,2,.56,52,up=.085,roll=5))],[(.44,.52)]),(1,1,[p('30d','S42',4.4,(11.32,-.52,2.42),(10.92,.72,1.38),23,roll=-9)],[]))
full('39',p('31a','S43',2.4,(10.76,.30,1.42),(10.17,1.18,1.56),24,roll=8))
page('40',(.66,.58,[p('what','S44',.5,cam=cu('s',8,0,.62,36,up=.065,roll=9),set=dict(hero=dict(blinks=[],face={'shock':[[0,1.3]]})))],[]),(1,1,[p('letgo','S44',.80,cam=cu(('s','Right'),10,10,.46,36,up=.0,roll=-8))],[]),edge='tlrb')
page('41',(.40,.34,[p('dog1','S44',.85,(10.55,-.60,.62),(11.12,.60,.70),58,ground='black',nofg=('s',),fgr=('hotdog',),fn=T.drop('hotdog',(11.10,.58,.62),(.5,.55,.5),.10,.34,sc=1.25))],[]),(.66,.70,[p('dog2','S44',1.9,(10.80,.02,.36),(11.12,.60,.17),34,ground='white',nofg=('s',),fgr=('hotdog',),roll=5,fn=T.drop('hotdog',(11.10,.58,WK+.035),(.9,.0,.4),.10,.4,sc=1.25))],[]),(1,1,[p('sal','S44',2.2,cam=cu('s',-10,2,.70,36,up=.06,roll=-6))],[]))
page('42',(.31,.37,[p('miss','S43',4.3,cam=cu('g',10,-4,.62,42,up=.05,roll=-6))],[]),(.60,.55,[p('here','S44',4.6,cam=cu('s',14,-6,.66,42,up=.06,roll=6))],[]),(1,1,[p('hands','S45',.6,(10.62,-.95,.62),(10.63,.75,1.42),26,roll=-7,hide=('tail',))],[]),edge='tlrb')
page('43',(.60,.54,[p('35a','S45',2.3,(10.67,1.80,1.74),(10.64,.60,1.70),33,roll=5)],[]),(1,1,[p('35b','S46',.9,cam=cu('h',-8,-4,.66,46,up=.06,roll=-5))],[]))
page('44',(.42,.48,[p('36a','S46',2.2,(10.42,.92,1.10),(10.72,2.12,1.58),24,roll=8)],[]),(1,1,[p('36b','S46',4.3,cam=cu('h',0,-3,.66,36,up=.04,roll=-4))],[]),edge='tlrb')
full('45',p('37a','S47',3.,(0,-.10,2.05),(0,-.0201,0),50,outl=22))
P['0a'].update(look='cover')
for id in('1a','25a','25b','28a','moon'): P[id]['hide']=P[id].get('hide',())+('tree_small',)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values():
    if q['s'] in('S33','S34'): q['sky']=0.
    if q['s'] in('S29','S31'): q['stars']=140
PANELS=P
if __name__=='__main__': print(' '.join(P))
