"""ANGEL HAIR, chapter 4, draft 2: pages, panels and cameras, in the style of chapter 1 draft 2 (see film/panels.py). Page size and margins come from trim.py. A panel without a camera of its own uses the film's.
Every victim goes in beats (shot, half person and half spaghetti, collapse, things in the air, landing), but each in a different way: the clown bursts at the belt, the client is cut slantwise, Dennis leaves his wings behind, the wife lets go from the hem up."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,**({'cam':c} if c else {}),**k); return id
PAGES=[]
FULL=(-.095,-.07,1.095,1.09); W_,H_=PW-2*MG,PH-2*MG-FOOT
def page(name,*rows,bg='white',edge=''):
    """rows of (y of the lower edge at the left, the same at the right, [panel ids], [(x at the top, x at the bottom) of each upright gutter]). Shares of the safe area. edge: sides (l t r b) that run off the paper"""
    x0,x1=FULL[0] if 'l' in edge else 0,FULL[2] if 'r' in edge else 1; o=[]; tl=tr=FULL[1] if 't' in edge else 0
    for n,(bl,br,ids,cuts) in enumerate(rows):
        if n==len(rows)-1 and 'b' in edge: bl=br=FULL[3]
        T=lambda x:(x,tl+(tr-tl)*x); B=lambda x:(x,bl+(br-bl)*x); C=[(x0,x0),*cuts,(x1,x1)]
        for i,id in enumerate(ids): (a,b),(c,d)=C[i],C[i+1]; o.append((id,inset([(MG+x*W_,MG+y*H_) for x,y in(T(a),T(c),B(d),B(b))])))
        tl,tr=bl,br
    PAGES.append(dict(name=name,rows=o,bg=bg,bleed='b' in edge))
def inset(q,g=GT/2):
    """moves every side in by half a gutter"""
    n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
# ------------------------------------------------------------------ what happens to people. These run inside Blender, from comic.py
def seq(*F): return lambda bpy,R:[f(bpy,R) for f in F]
def wind(**k): return lambda bpy,R:__import__('wife').wind(R,**k)
def sag(**k): return lambda bpy,R:__import__('wife').sag(R,**k)
def drop(**k): return lambda bpy,R:__import__('wife').drop(R,**k)
def only(bpy,R):       # the cover: nobody but her, on nothing
    for o in bpy.data.objects:
        n=[m.name for m in getattr(o.data,'materials',[]) or [] if m]
        if o.type in('MESH','CURVE','FONT') and not any(x.startswith(('Pasta','RedFelt','HatRibbon','FlowerHeart','Petal','Pearl','Bead','Sauce')) for x in n): o.animation_data_clear(); o.hide_render=True
def body(R,w): a=R.A[w]; return list(a.p.parts.values())+([R.bag] if w=='c' else [])+(list(a.p.wings.o.values()) if w=='d' else [])
def half(who,cut,hit,away,**k):
    """cut: a height, or (a point, the direction that is spaghetti) for a slanting edge"""
    def fn(bpy,R):
        import melt as M,numpy as np
        if isinstance(cut,tuple): o,n=np.array(cut[0],float),np.array(cut[1],float); n/=np.linalg.norm(n); f=lambda q:(q-o)@n+.025*M.wave(q,.4)
        else: f=M.below(cut)
        M.melt(R,body(R,who),f,hit,away,**k)
    return fn
def hang(who,parts,keep=()): return lambda bpy,R:__import__('melt').hang(R,who,parts,keep)
def fall(balls,rise=.6,thing=None): return lambda bpy,R:__import__('melt').falling(R,balls,rise,thing)
def lift(n,dz):
    def fn(bpy,R):
        for o in bpy.data.objects:
            if o.name.startswith(n) and not o.hide_render: z=o.location.z; o.animation_data_clear(); o.location.z=z+dz
    return fn
def wings(pose):
    """Dennis's wings, left in the air. pose: {side: (place, turn)}"""
    def fn(bpy,R):
        for sx,(at,rot) in pose.items():
            o=R.A['d'].p.wings.o[sx]; o.animation_data_clear(); o.hide_render=False; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(1,1,1)
    return fn
def ball(at,r,rise=.4,i=0):       # one meatball in the air, instead of the film's
    def fn(bpy,R):
        import melt as M
        for o in bpy.data.objects:
            if o.name.startswith('meatball'): o.animation_data_clear(); o.hide_render=True
        M.meatball(at,r,3); M.mark(R,i,at,r,rise)
    return fn
def rollout(at,r,src):       # the same on the floor, with the way it came for the speed lines
    def fn(bpy,R): ball(at,r)(bpy,R); R.PT['u0']=src
    return fn
WK=.125; DT=.79*1.04; EYE=1.17
G=lambda c,**k:dict(ground=c,**k)
WF=('ladyhat','pearls')       # what she wears, for panels on flat colour
# ------------------------------------------------------------------ home
page('00',(1,1,[p('0a','S03',3.4,(.02,-.60,1.02),(-.84,.0,1.10),34,fn=seq(wind(),only),solid=1,lw=1.5,drop=('hero','vo'))],[]),edge='tlrb')
page('01',(.60,.50,[p('1a','S01',4.2,(11.95,.60,.22),(10.60,1.42,1.36),20,roll=9)],[]),(1,1,[p('1b','S01',4.9,(12.05,.80,1.80),(11.17,1.36,1.86),58),p('1c','S02',.75,(.75,-1.25,.14),(2.6,-.70,1.28),20,roll=-8,drop=('wife',))],[(.40,.48)]),bg='black',edge='tlr')
page('02',(.66,.74,[p('2a','S02',2.0,(-1.42,.40,1.02),(1.5,-.32,1.36),22,roll=7,fn=wind())],[]),(1,1,[p('2b','S02',3.2,(2.05,-.62,1.60),(2.66,-.74,1.70),44,roll=-5,drop=('wife',)),p('2c','S03',.5,(-.20,-.34,1.05),(-.80,.0,1.00),46,roll=6,fn=wind(),drop=('hero',))],[(.46,.54)]),edge='tlr')
page('03',(1,1,[p('3a','S03',3.0,(-.16,-.36,.90),(-.86,.03,1.21),21,roll=-9,fn=wind())],[]),edge='tlrb')
page('04',(.42,.50,[p('4a','S04',.4,(.06,-.30,2.72),(0,.0,.80),24,roll=12,fn=wind())],[]),(.70,.72,[p('4b','S04',1.2,(.0,-1.45,.90),(0,0,1.10),22,lw=.8,roll=-4,fn=wind())],[]),(1,1,[p('4c','S04',2.1,(.25,-2.95,.40),(0,.1,1.12),25,lw=.6,roll=4,fn=wind())],[]))
page('05',(.44,.36,[p('5a','S05',1.1,(.02,-.16,.90),(.82,.0,1.14),22,roll=-8)],[]),(.70,.72,[p('5b','S06',.30,(-.18,-.30,1.00),(-.68,-.05,.94),38,roll=6,fn=wind()),p('5c','S06',.3,(.10,-.42,.98),(-.36,.0,.93),40,ground='black',fgx=('lathe','chop','sph'),fn=seq(wind(),ball((-.36,-.01,.985),.032,.13)),nowife=1)],[(.52,.44)]),(1,1,[p('5d','S06',1.3,(-.55,-.40,.95),(-.375,-.0,.82),40,ground='white',roll=-5,fgx=('lathe','chop','sph'),fn=seq(wind(),ball((-.375,-.02,.838),.036,.2)),nowife=1)],[]))
page('06',(.17,.22,[p('6a','S07',.9,(.02,-.10,1.24),(.80,.0,1.262),70)],[]),(.47,.42,[p('6b','S07',1.75,(.12,-.32,1.12),(.80,.0,1.17),38,roll=7),p('6c','S03',1.,(-.30,-.40,1.18),(-.84,.02,1.17),48,roll=-7,fn=wind(),drop=('hero',))],[(.46,.54)]),(1,1,[p('6d','S07',2.6,(.20,-.28,.98),(.80,.02,1.18),20,roll=-9)],[]),edge='tlrb')
SL=dict(wife=dict(slump=.55))
page('07',(.56,.48,[p('7a','S08',.40,(.02,-.72,1.06),(-.84,.0,.98),30,roll=-6,ground='red',fgx=WF,nofg=('s',),fn=sag()),p('7b','S08',2.7,(.0,-.95,1.00),(-.84,.0,1.00),44,ground='black',fgx=WF,nofg=('s',),fn=drop(hat=(-.86,0,1.37),pearls=(-.84,-.02,1.19),balls=[(-.92,-.05,.96,.040),(-.75,.02,1.05,.042)]))],[(.55,.47)]),(1,1,[p('7c','S08',2.7,(-.05,-.78,1.00),(-.84,.0,.80),33,ground='white',roll=5,fgx=WF,nofg=('s',))],[]))
page('08',(.27,.33,[p('8a','S08',1.0,(.08,-.12,1.18),(.80,.0,1.235),46,roll=-6)],[]),(1,1,[p('8b','S08',2.7,(-1.50,-.86,1.12),(.10,.06,.97),21,roll=11)],[]),edge='tlrb')
page('09',(.48,.40,[p('9a','S09',3.2,(-2.12,-.16,1.02),(-2.6,.0,1.20),30,roll=5,drop=('hero','vo'))],[]),(1,1,[p('9b','S09',3.0,(-2.46,-.20,1.12),(-1.98,.46,1.50),24,roll=-9),p('9c','S09',5.7,(-1.25,-.75,.40),(-2.10,.50,1.35),21,roll=7,hide=('tail',))],[(.56,.46)]))
page('10',(.20,.26,[p('10a','S10',2.0,(.02,-1.30,1.60),(.68,-.76,1.72),62)],[]),(1,1,[p('10b','S10',2.8,(.18,-1.30,.98),(.68,-.76,1.42),18,roll=9)],[]),bg='black',edge='tlrb')
# ------------------------------------------------------------------ the chief
page('11',(.44,.52,[p('11a','S11',2.4,(.80,-1.70,1.12),(.02,1.0,1.46),22,roll=-8,hide=('tail',))],[]),(1,1,[p('11b','S11',4.6,(.24,.48,1.62),(-.02,1.36,1.62),23,roll=8,drop=('hero',))],[]))
page('12',(.25,.30,[p('12a','S12',.6,(-.10,.05,1.45),(.24,-.74,1.70),42,roll=-6),p('12b','S12',1.5,(.08,-.02,1.70),(.24,-.74,1.68),60,roll=5)],[(.54,.46)]),(.70,.65,[p('12c','S13',1.3,(.24,.55,1.76),(-.0,1.36,1.70),36,roll=-7),p('12d','S13',.3,(-.72,.36,1.26),(.02,1.48,1.36),24,roll=6,ground='red',fgx=('metal_office','phone','handset'),fn=half('e',1.30,(.02,1.36,1.32),(.4,.8,.1),n=520,rad=.0105,fly=100,fl=(.35,1.1),fringe=80,cone=.65))],[(.42,.50)]),(1,1,[p('12e','S14',1.0,(.06,-.08,1.36),(.24,-.74,1.62),27,roll=8)],[]))
# ------------------------------------------------------------------ the suspect
page('13',(1,1,[p('13a','S15',1.8,(.09,.02,.862),(-.03,1.2,1.135),23,roll=-6)],[]),bg='black',edge='tlrb')
DOOR=dict(world=dict(door=(-2.,.5)))       # his office door, open
page('14',(.32,.39,[p('14a','S16',.7,(.36,.30,1.02),(.02,1.10,1.45),24,roll=7)],[]),(.68,.62,[p('14b','S16',2.6,(.18,.52,1.44),(.02,1.12,1.575),30,roll=-9)],[]),(1,1,[p('14c','S18',.2,(1.45,.10,1.12),(-.05,.72,1.31),27,roll=5)],[]),bg='black')
# the stare: him, it, him, it, both of them nervous
page('15',(.17,.14,[p('15a','S18',.7,(.05,.52,1.58),(.02,1.12,1.612),44)],[]),(.33,.37,[p('15b','S17',.2,(.03,-.02,DT+.10),(.02,.30,DT+.058),62,roll=-5,set=dict(ball=dict(sweat=9.)))],[]),(.51,.47,[p('15c','S18',.7,(-.10,.55,1.60),(.02,1.12,1.612),62,roll=6)],[]),(1,1,[p('15d','S17',1.2,(.12,.03,DT+.03),(.02,.30,DT+.070),44,roll=9),p('15e','S18',.7,(-.20,.62,1.38),(.02,1.12,1.55),34,roll=-9)],[(.46,.54)]),bg='black')
page('16',(.55,.63,[p('16a','S18',.7,(.30,.55,1.46),(.02,1.12,1.555),36,roll=-6)],[]),(1,1,[p('16b','S19',1.0,(.52,-.50,1.02),(-.02,.90,1.22),25,roll=8)],[]))
# out: the edge, the drop, the floor, the door
page('17',(.30,.36,[p('17a','S19',2.25,(.76,-.34,1.02),(.02,.19,.875),40,roll=-7,fn=ball((.02,.022,DT+.060),.064))],[]),(.62,.56,[p('17b','S19',2.5,(.30,-1.15,.40),(.02,.05,.42),50,ground='black',nofg=('s',),fgx=('meatball','melt'),fn=ball((.02,.06,.40),.085,.42)),p('17c','S19',2.67,(.34,-.72,.10),(.02,-.10,.12),30,roll=6,ground='white',nofg=('s',),fn=ball((.02,-.06,.085),.090,.3))],[(.44,.52)]),(1,1,[p('17d','S19',3.1,(1.40,-.25,.80),(.95,-2.6,.44),29,roll=5,set=DOOR,fn=rollout((.95,-2.40,.13),.13,(1.12,-1.30,.13)))],[]))
# ------------------------------------------------------------------ witness one, the clown
page('18',(.33,.27,[p('18a','S20',1.0,(8.95,.70,1.52),(11.6,1.44,1.62),22,roll=-7)],[]),(1,1,[p('18b','S21',.75,(11.72,1.12,1.32),(12.36,1.46,1.66),21,roll=9),p('18c','S21',2.75,(11.80,1.18,1.50),(12.34,1.45,1.66),40,roll=-8)],[(.62,.52)]))
page('19',(.20,.27,[p('19a','S22',.7,(11.12,1.02,1.84),(10.32,1.34,1.845),52)],[]),(1,1,[p('19b','S23',.57,(11.28,.86,.92),(10.72,1.32,1.45),18,roll=-11,bang=1)],[]),edge='tlrb')
page('20',(1,1,[p('20a','S23',.51,(11.35,.35,.40),(12.45,1.44,1.12),24,roll=-10,ground='red',fn=half('c',1.16,(12.33,1.40,1.16),(.8,-.2,.25),n=620,rad=.0105,floor=WK,fly=130,fl=(.5,1.4),fringe=100,cone=.7))],[]),edge='tlrb')
page('21',(.60,.52,[p('21a','S23',1.12,(11.75,-.55,1.15),(12.45,1.45,1.02),44,roll=6,ground='white',nofg=('s',),fn=hang('c',('wig','nose'),('bag',))),p('21b','S23',2.0,(11.95,-.55,.70),(12.47,1.45,1.02),50,ground='black',nofg=('s',),fn=fall([(12.34,1.30,.80,.082),(12.60,1.36,1.10,.086),(12.30,1.40,1.80,.082)],.50,('bag',(12.55,1.38,1.46),(.5,.35,.5),1.15)))],[(.46,.54)]),(1,1,[p('21c','S23',2.05,(11.75,.38,.55),(12.45,1.45,.50),33,ground='white',roll=-6,nofg=('s',))],[]))
# ------------------------------------------------------------------ witness two, the client
page('22',(.42,.36,[p('22a','S24',.9,(12.30,.30,2.95),(13.25,1.10,1.10),21,roll=-9)],[]),(.68,.73,[p('22b','S24',1.6,(12.52,.52,1.62),(13.28,.96,1.62),46,roll=6),p('22c','S24',2.6,(12.74,.70,1.50),(13.24,.97,1.555),100)],[(.44,.50)]),(1,1,[p('22d','S25',.6,(11.85,.72,1.66),(11.20,.97,1.84),38,roll=-7)],[]))
page('23',(.33,.40,[p('23a','S26',.52,(12.16,.62,1.55),(11.45,.95,1.58),21,roll=8,bang=1)],[]),(1,1,[p('23b','S26',.46,(12.15,-.30,.75),(13.36,.98,1.02),29,roll=7,ground='black',nofg=('s',),set=dict(piles=[]),fn=half('l',((13.33,.98,1.22),(.75,0,-.85)),(13.30,.94,1.20),(.9,-.3,.1),n=560,rad=.0100,floor=WK,fly=100,fl=(.4,1.2),fringe=110,cone=.6))],[]),edge='tlrb')
page('24',(.60,.54,[p('24a','S26',1.05,(12.75,-.85,1.0),(13.35,.98,.95),44,roll=-5,ground='red',nofg=('s',),set=dict(piles=[]),fn=hang('l',('hair','pearls'),('pearls.','pearlsO'))),p('24b','S26',1.95,(12.95,-.75,.72),(13.35,.98,.98),46,ground='black',nofg=('s',),set=dict(piles=[]),fn=fall([(13.24,.94,.78,.074),(13.48,.98,1.10,.078),(13.22,.95,1.72,.074)],.46,('pearls',(13.40,.92,1.38),(.55,.25,.3),1.5)))],[(.54,.46)]),(1,1,[p('24c','S26',1.95,(12.85,-.55,.42),(12.92,1.2,.45),25,roll=5,nofg=('s',),fn=lift('pearls',.085))],[]))
# ------------------------------------------------------------------ witness three, Dennis
SPREAD=dict(d=dict(wing=lambda t:(.12,10)))
page('25',(.68,.60,[p('25a','S27',1.6,(12.95,.72,1.10),(14.16,1.62,1.42),21,roll=8,set=SPREAD)],[]),(1,1,[p('25b','S27',3.9,(13.55,1.18,1.55),(14.15,1.62,1.68),44,roll=-7)],[]))
page('26',(.30,.36,[p('26a','S28',.6,(12.95,1.72,1.45),(12.18,2.30,1.74),36,roll=7)],[]),(.52,.50,[p('26b','S27',2.6,(13.55,1.80,1.80),(14.13,1.555,1.80),46)],[]),(1,1,[p('26c','S28',2.0,(12.62,1.72,1.36),(12.17,2.29,1.72),24,roll=-9)],[]))
page('27',(.24,.30,[p('27a','S29',.54,(13.02,1.30,1.34),(12.55,2.16,1.79),17,roll=-9,bang=1)],[]),(1,1,[p('27b','S29',.46,(12.95,-.15,.60),(14.24,1.62,1.16),25,roll=-8,ground='red',nofg=('s',),fgx=('wing',),set=dict(piles=[],**SPREAD),fn=half('d',1.12,(14.13,1.58,1.12),(.8,-.3,.2),n=580,rad=.0104,floor=WK,fly=120,fl=(.45,1.3),fringe=90,cone=.65))],[]),edge='tlrb')
WG={1:((14.72,1.50,1.92),(.25,.5,-.3)),-1:((13.76,1.52,1.52),(-.2,-.7,.35))}
page('28',(.62,.70,[p('28a','S29',1.3,(13.45,-1.35,.95),(14.22,1.62,1.20),32,roll=5,ground='black',nofg=('s',),fgx=('wing',),set=dict(piles=[]),fn=wings(WG))],[]),(1,1,[p('28b','S29',1.95,(13.75,.42,.62),(14.25,1.62,.38),30,roll=-6,ground='white',nofg=('s',),set=dict(piles=[]))],[]))
page('29',(1,1,[p('29a','S30',3.0,(13.35,.0,.26),(13.33,1.9,1.02),15,set=dict(hero=dict(at=(13.93,2.35))),roll=-9)],[]),edge='tlrb')
page('30',(.24,.30,[p('30a','S30',5.2,(12.25,1.05,1.72),(11.48,1.90,1.77),66)],[]),(1,1,[p('30b','S31',2.6,(12.02,1.18,1.42),(11.56,1.88,1.70),23,roll=-7)],[]),bg='black')
# ------------------------------------------------------------------ Eye Witness
page('31',(1,1,[p('31a','S32',1.6,(12.72,.32,.32),(14.62,1.06,1.22),19,roll=9)],[]),edge='tlrb')
page('32',(.24,.20,[p('32a','S33',.15,(11.10,.80,1.72),(11.88,1.0,1.75),60)],[]),(.46,.52,[p('32b','S33',.50,(11.10,.80,1.72),(11.88,1.0,1.75),60)],[]),(1,1,[p('32c','S33',1.2,(11.22,.62,1.36),(11.90,1.0,1.66),25,roll=-9)],[]),edge='tlrb')
page('33',(1,1,[p('33a','S33',2.0,(11.42,.72,1.60),(11.89,1.0,1.70),25,roll=8)],[]),edge='tlrb')
page('34',(.26,.32,[p('34a','S34',.9,(11.05,.72,1.52),(10.48,1.13,1.75),34,roll=-7),p('34b','S34',1.8,(11.22,.72,1.55),(11.88,1.0,1.70),34,roll=6)],[(.42,.50)]),(.60,.55,[p('34c','S34',3.2,(10.95,.88,1.70),(10.48,1.13,1.76),46,roll=8),p('34d','S34',4.8,(11.42,.80,1.78),(11.88,1.0,1.76),36,roll=-8)],[(.58,.50)]),(1,1,[p('34e','S35',1.4,(11.42,.86,1.42),(10.58,1.14,1.64),19,roll=-9)],[]))
page('35',(.31,.36,[p('35a','S35',2.02,(11.25,.62,1.62),(10.98,1.08,1.60),36,roll=-6)],[]),(.66,.62,[p('35b','S35',2.80,(11.55,1.02,1.60),(10.95,1.10,1.62),40,roll=7)],[]),(1,1,[p('35c','S35',3.3,(11.02,.80,1.68),(10.46,1.13,1.86),40,roll=-7)],[]))
page('36',(.56,.56,[p('36a','S36',.8,(10.86,1.06,1.66),(10.44,1.16,1.865),21,hide=('revolver',),nogun=1)],[]),(1,1,[p('36b','S36',2.4,(11.10,.66,1.45),(10.47,1.13,1.70),32,roll=7)],[]),bg='black')
page('37',(.28,.34,[p('37a','S37',.8,(11.10,.72,1.60),(11.88,1.0,1.74),36,roll=6)],[]),(.64,.58,[p('37b','S37',2.2,(11.38,.80,1.74),(11.88,1.0,1.755),34,roll=-6)],[]),(1,1,[p('37c','S38',1.4,(11.56,.86,1.755),(11.88,1.0,1.755),38)],[]),bg='black',edge='tlrb')
page('38',(1,1,[p('38a','S39',2.0,(11.10,.62,.30),(10.42,1.17,1.24),19,roll=10,hide=('tail',))],[]),edge='tlrb')
page('39',(1,1,[p('39a','S39',2.0,(12.95,-.35,1.0),(10.42,1.17,1.10),80,hide=('tail',)),p('39b','S40',2.45,(11.30,.70,1.66),(11.88,1.0,1.66),40,roll=-9)],[(.60,.50)]))
page('40',(.20,.26,[p('40a','S41',1.6,(10.48,.52,1.76),(10.12,1.34,1.82),56)],[]),(1,1,[p('40b','S41',3.3,(10.62,.55,1.22),(10.08,1.60,1.62),19,roll=-8)],[]),bg='black',edge='tlrb')
page('41',(1,1,[p('41a','S42',3.,(0,-.10,2.05),(0,-.0201,0),49,outl=22)],[]),edge='tlrb')
P['0a']['look']='cover'
STREET=[f'S{n:02d}' for n in(1,*range(20,42))]
def nowife(q):       # the plate alone: she would be in the way
    f=q.pop('fn'); q['fn']=lambda bpy,R:(f(bpy,R),[(o.animation_data_clear(),setattr(o,'hide_render',True)) for o in bpy.data.objects if o.name.startswith(('runner_wife','runner_ends','wife','ladyhat','pearls'))])
for q in P.values():
    if q.pop('nowife',0): nowife(q)
    q.pop('nogun',0)
    if q['s'] in STREET: q['hide']=(*q.get('hide',()),'tree_small')      # its leaves are only noise in ink
    if q['s']=='S08' and q.get('ground'): q['hide']=('cloth','lathe','chop','sph','tube','fork','brass')      # the table would cut the pile in half
    if q.get('bang'): q.setdefault('sexp',.62)
for g in PAGES:
    for id,q in layout(g):
        l,t,r,b=P[id].get('pop',(0,0,0,0)); x0,y0,x1,y1=max(0,int(min(a for a,_ in q))-l),max(0,int(min(c for _,c in q))-t),min(PW,int(max(a for a,_ in q))+r+1),min(PH,int(max(c for _,c in q))+b+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values():
    if q['s'] in('S11','S12','S13','S14'): q.setdefault('tone',{'outfit_toigo_male_double':.004})      # the chief's dark suit
    if q['s'] in('S02','S03','S04','S05','S06','S07','S08','S09','S10'): q.setdefault('bexp',1.5)
PANELS=P
if __name__=='__main__': print(' '.join(P))
