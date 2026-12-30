"""SERVED COLD, chapter 5, draft 3: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). Every panel is a moment (t) of a film shot (s), seen by its own camera.
Follows chapter 1's draft 2: whoever turns into spaghetti does it in beats (shot, half and half, collapse with the hat left hanging, falling, landing), the camera goes to extremes, gutters slant.
Blue is Melikoi's: on the page he is the only blue thing."""
from trim import PW,PH,SAFE as MG,FOOT,GT
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,**k):
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,cam=c,**k); return id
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
    import math; n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
def splash(name,id): page(name,(1,1,[id],[]),edge='tlrb')
# ------------------------------------------------------------------ what happens to the victims. These run inside Blender, from comic.py
def body(R,w): return list(R.A[w].p.parts.values()) if w in R.A else list(R.THING[w])
def half(who,cut,hit,away,below=1,**k):
    def fn(bpy,R):
        import melt as M; M.melt(R,body(R,who),M.below(cut) if below else M.above(cut),hit,away,**k)
    return fn
def hat(w): return lambda R:R.THING['hydhat'] if w=='hydrant' else [o for o in __import__('bpy').data.objects if o.name.startswith('melhat')][-1]
def put(o,at,rot=(0,0,0)): o.animation_data_clear(); o.hide_render=False; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(1,1,1)
def hang(who,at,rot=(0,0,0)):
    """the hat stays in the air for a moment after its owner is gone"""
    return lambda bpy,R:put(hat(who)(R),at,rot)
def fall(balls,rise=.6,who=None,at=None,rot=(0,0,0)):
    def fn(bpy,R):
        import melt as M; M.falling(R,balls,rise)
        if who: put(hat(who)(R),at,rot); M.mark(R,'t',(at[0],at[1],at[2]),.13,rise)
    return fn
def only(bpy,R):       # the cover: the two of them, on nothing
    k={o.name for a in R.A.values() for o in a.p.parts.values()}
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k: o.animation_data_clear(); o.hide_render=True
WK=.125; DT=.79*1.04; NOV=('vo',); ME=('hero',); SH=('m',)
NOLAMP=dict(world=dict(lamp=0))
# ------------------------------------------------------------------ the street
splash('00',p('0a','S02',1.9,(11.75,.22,1.22),(9.72,1.45,1.52),34,fn=only,solid=1,drop=NOV,roll=-5,hide=('tail',)))
page('01',(.50,.60,[p('1a','S01',4.2,(12.2,-1.9,5.4),(9.35,1.75,.5),22,roll=-10,hide=('tree',))],[]),(1,1,[p('1b','S01',4.6,(10.9,.95,.20),(9.0,1.55,.42),24,roll=8,hide=('tail',)),p('1c','S01',4.2,(10.5,.95,1.86),(9.35,1.40,1.80),120)],[(.56,.46)]),bg='white',edge='tlr')
splash('02',p('2a','S02',1.8,(11.15,.42,.50),(9.90,1.42,1.46),20,roll=-12,hide=('tree','tail')))
HATON=lambda bpy,R:put(R.THING['hydhat'],(12.2,1.35,max((o.matrix_world@__import__('mathutils').Vector(c)).z for o in R.THING['hydrant'] for c in o.bound_box)-.10),(.0,.10,.5))      # his hat sits on the hydrant, and does not float over it
page('03',(.47,.42,[p('3a','S03',.3,(13.62,.16,.40),(12.02,1.25,.79),29,roll=5,hide=('tail','tree'),fn=HATON,fgx=('fedora',))],[]),(.62,.58,[p('3b','S03',1.6,(11.6,1.12,1.80),(10.55,1.31,1.815),100)],[]),(1,1,[p('3c','S03',.5,(12.75,-.55,.50),(12.2,1.35,.70),58,roll=-5,ground='black',drop=ME+SH,set=dict(cam=dict(focus=(12.2,1.35,.8))),fgx=('fedora','fire_hydrant'),fn=HATON),p('3d','S04',.25,(11.22,.78,1.00),(10.74,1.22,1.12),30,roll=10,drop=SH)],[(.54,.48)]))
page('04',(.44,.52,[p('4a','S04',0.8,(11.28,.80,1.16),(10.62,1.30,1.52),19,roll=9,bang=1)],[]),(1,1,[p('4b','S04',.79,(12.0,-.15,.62),(12.26,1.35,.72),33,ground='black',lw=1.1,fgx=('fedora',),drop=ME+SH,fn=half('hydrant',.52,(12.15,1.25,.52),(.75,.25,.12),n=230,k=30,step=.026,rad=.0115,floor=WK,fly=48,fl=(.3,.8),cone=.6,fringe=26))],[]),edge='tlrb')
HYB=[(12.05,1.30,.60,.060),(12.34,1.36,.80,.066),(12.04,1.34,1.10,.064)]
page('05',(.60,.52,[p('5a','S04',1.10,(12.0,-.25,.72),(12.2,1.35,.66),36,ground='white',drop=ME+SH,fgx=('fedora',),fn=hang('hydrant',(12.2,1.35,1.10),(0,.1,.5))),p('5b','S04',2.6,(12.0,-.25,.50),(12.2,1.35,.84),40,ground='black',drop=ME+SH,fgx=('fedora',),fn=fall(HYB,.42,'hydrant',(12.22,1.33,1.36),(.35,.25,.5)))],[(.44,.52)]),(1,1,[p('5c','S04',2.75,(11.9,.45,.66),(12.2,1.35,.50),31,ground='white',roll=5,drop=ME+SH,fgx=('fedora',))],[]))
page('06',(.36,.42,[p('6a','S05',.6,(11.10,.72,1.44),(10.40,1.30,1.72),30,roll=-7)],[]),(.68,.62,[p('6b','S05',2.4,(11.05,1.02,1.80),(9.55,1.38,1.785),54)],[]),(1,1,[p('6c','S07',.25,(11.6,1.14,1.80),(10.55,1.32,1.79),120),p('6d','S06',.2,(9.75,1.16,1.84),(8.95,1.40,1.80),92)],[(.56,.48)]))
splash('07',p('7a','S06',1.4,(9.66,1.00,1.12),(8.90,1.38,1.60),25,roll=9,hide=('tail',)))
page('08',(.24,.30,[p('8a','S07',.7,(11.2,.55,1.60),(10.25,1.33,1.74),40,roll=5)],[]),(.64,.58,[p('8b','S08',.75,(9.75,.95,1.42),(8.85,1.40,1.74),34,roll=-9),p('8c','S08',1.75,(9.45,1.95,1.95),(8.85,1.42,1.66),30,roll=10)],[(.54,.44)]),(1,1,[p('8d','S08',3.1,(9.85,.75,1.15),(8.85,1.42,1.66),21,roll=-6)],[]))
page('09',(.42,.36,[p('9a','S08',5.0,(9.75,1.14,1.84),(8.95,1.41,1.815),84,roll=4)],[]),(1,1,[p('9b','S09',.9,(11.05,.98,1.30),(10.0,1.38,1.68),24,roll=-6)],[]))
page('10',(.28,.34,[p('10a','S09',1.7,(9.95,1.05,1.62),(8.85,1.42,1.70),36,drop=ME,ground='white',set=dict(cam=dict(focus='m')))],[]),(.62,.56,[p('10b','S10',.72,(9.42,1.86,1.42),(8.99,1.47,1.70),36,roll=-6)],[]),(1,1,[p('10c','S10',1.09,(9.62,-1.35,.72),(9.50,1.7,1.10),24,roll=-8,hide=('tail','street_lamp'))],[]),edge='')
splash('11',p('11a','S10',1.05,(10.45,.62,.42),(9.42,2.02,.98),24,roll=5,ground='black',drop=ME,fgx=('Beam',),fn=half('can',.62,(9.52,2.20,.66),(.75,-.15,.10),n=330,k=32,step=.03,rad=.0112,floor=WK,fly=80,fl=(.35,1.0),cone=.6,fringe=36),hide=('tail',)))
CNB=[(9.44,2.28,.66,.062),(9.72,2.32,.92,.066),(9.48,2.30,1.20,.064)]
page('12',(.46,.40,[p('12a','S10',1.36,(10.3,.75,.62),(9.6,2.3,.42),36,ground='white',drop=ME+SH),p('12b','S10',3.0,(10.2,.75,.60),(9.6,2.3,.62),40,ground='black',drop=ME+SH,fn=fall(CNB,.40))],[(.52,.42)]),(1,1,[p('12c','S10',3.1,(9.35,3.05,.36),(9.95,1.60,1.10),17,roll=-6,hide=('tail',))],[]))
page('13',(.36,.42,[p('13a','S11',.42,(10.95,2.22,1.66),(10.42,1.62,1.72),38,roll=-6),p('13b','S11',1.05,(10.86,2.16,1.72),(10.44,1.68,1.72),50,roll=6)],[(.54,.46)]),(.58,.54,[p('13c','S11',3.0,(10.95,2.38,1.80),(10.42,1.64,1.885),80)],[]),(1,1,[p('13d','S11',4.7,(11.05,2.35,1.02),(10.05,1.52,1.58),20,roll=6)],[]))
page('14',(.30,.36,[p('14a','S12',.7,(9.75,1.02,1.86),(8.90,1.40,1.80),62,roll=-5)],[]),(1,1,[p('14b','S12',2.4,(9.66,1.08,1.46),(9.0,1.36,1.62),23,roll=8),p('14c','S12',4.3,(9.72,1.0,2.12),(8.86,1.42,1.62),33,roll=-8)],[(.60,.52)]))
page('15',(.56,.62,[p('15a','S13',1.4)],[]),(1,1,[p('15b','S07',.9,(11.5,1.10,1.82),(10.45,1.33,1.79),98,drop=SH)],[]))
# ------------------------------------------------------------------ his office
page('16',(.44,.52,[p('16a','S14',.9,(1.75,-4.55,.45),(.72,-3.0,1.50),21,roll=-9,hide=('tail',))],[]),(1,1,[p('16b','S14',4.4,(1.26,-3.72,1.10),(.93,-2.76,1.50),23,roll=7,drop=ME)],[]),bg='white',edge='tlrb')
page('17',(.44,.52,[p('17a','S15',2.4,(1.75,-2.30,2.60),(-.15,1.3,1.12),20,roll=-8,hide=('tail',))],[]),(1,1,[p('17b','S15',.8,(.42,.75,1.20),(.02,2.7,2.02),19,roll=8,drop=ME)],[]),edge='tlrb')
page('18',(.36,.30,[p('18a','S16',.7,(.10,1.05,1.30),(-.25,2.25,1.88),22,roll=-7)],[]),(.62,.66,[p('18b','S16',1.6,(.35,1.72,1.78),(-.40,2.02,1.76),52,roll=4)],[]),(1,1,[p('18c','S17',.45,(-.55,-.10,1.0),(.0,1.30,1.30),23,roll=6)],[]))
page('19',(.26,.32,[p('19a','S17',1.25,(.30,.62,1.70),(.02,1.30,1.72),46,roll=-6)],[]),(1,1,[p('19b','S17',3.6,(.42,.42,.98),(.0,1.40,1.56),18,roll=9)],[]),edge='lrb')
page('20',(.42,.36,[p('20a','S18',.9,(.12,-.32,1.42),(.32,-1.04,1.66),34,roll=-5),p('20b','S19',1.0,(.22,.62,1.46),(.02,1.38,1.66),30,roll=6)],[(.46,.54)]),(.74,.80,[p('20c','S20',1.0,(.62,-.42,1.42),(.20,-1.00,1.58),23,roll=-7)],[]),(1,1,[p('20d','S20',2.3,(.28,.52,1.72),(.01,1.40,1.70),58,drop=('hero','card','vo'))],[]))
page('21',(.40,.48,[p('21a','S21',1.8,(-.12,-.10,1.36),(.30,-1.04,1.66),27,roll=7)],[]),(1,1,[p('21b','S21',3.6,(.14,-.42,1.70),(.335,-1.00,1.745),46,roll=-5)],[]))
page('22',(.25,.31,[p('22a','S22',.5,(.36,.42,1.42),(.02,1.40,1.66),26,roll=-7)],[]),(.62,.56,[p('22b','S18',.9,(.02,-.42,1.93),(.40,-1.08,1.83),44,roll=8),p('22c','S18',.9,(-.02,-.02,1.10),(.35,-1.10,1.12),40,roll=-7)],[(.54,.46)]),(1,1,[p('22d','S21',.9,(.10,-.45,1.60),(.37,-.98,1.64),60,roll=5),p('22e','S22',3.3,(.24,.55,1.52),(.02,1.40,1.69),42,roll=-6)],[(.46,.54)]))
splash('23',p('23a','S22',6.1,(.32,.36,1.18),(.02,1.40,1.50),23,roll=-8,ground='black'))
page('24',(.22,.27,[p('24a','S23',1.4,(-.02,-.42,1.76),(.32,-1.04,1.75),66)],[]),(.70,.64,[p('24b','S24',1.2,(-.28,.62,1.46),(-.02,1.40,1.74),24,roll=8)],[]),(1,1,[p('24c','S24',1.2,(-.40,.86,1.80),(-.14,1.33,1.765),72,roll=-6),p('24d','S25',.9,(-.10,-.32,1.74),(.30,-1.04,1.75),84)],[(.44,.52)]))
page('25',(.30,.24,[p('25a','S26',1.6,(-1.55,-.30,1.30),(-1.75,.85,1.68),26,roll=-8)],[]),(.48,.52,[p('25b','S26',3.5,(-1.42,.10,1.72),(-1.62,.88,1.74),62)],[]),(.66,.62,[p('25c','S27',.9,(-.22,-.42,1.76),(.43,-1.0,1.765),66)],[]),(1,1,[p('25d','S28',1.4,(-.88,.10,1.22),(-1.34,.92,1.66),20,roll=9)],[]))
page('26',(.34,.40,[p('26a','S29',1.4,(.34,.66,1.30),(.02,1.32,1.64),32,roll=-6)],[]),(1,1,[p('26b','S29',5.1,(.13,.70,1.66),(.0,1.22,1.715),36,roll=4)],[]),bg='white',edge='tlrb')
page('27',(.17,.22,[p('27a','S30',.6,(-.08,-.32,1.74),(.33,-1.04,1.755),92)],[]),(.44,.40,[p('27b','S30',1.45,(-.35,-.35,.95),(.30,-.92,1.24),27,roll=9)],[]),(1,1,[p('27c','S30',2.6,(.02,-.02,1.36),(.26,-.90,1.62),21,roll=-8)],[]))
splash('28',p('28a','S31',1.47,(1.72,.02,.62),(.02,.18,1.46),17,roll=-11,set=dict(ball=dict(R=[[0,.26]])),bang=1,hit=(.17,.36,1.52)))
page('29',(.36,.30,[p('29a','S32',1.0,(-.30,.62,1.30),(.04,1.34,1.68),24,roll=8)],[]),(1,1,[p('29b','S33',.05,(2.05,-.66,1.22),(.05,.02,1.46),18,roll=-7,hide=('tail',))],[]))
page('30',(.70,.76,[p('30a','S33',2.3,(1.95,-.10,.42),(.02,.22,1.42),16,roll=8)],[]),(1,1,[p('30b','S33',2.0,(.02,-.50,1.72),(.33,-1.04,1.75),62,drop=SH+('ball','beams'))],[]),edge='tlr')
page('31',(.26,.31,[p('31a','S34',.85,(.0,-.22,1.40),(.30,-1.0,1.47),29,roll=-6),p('31b','S34',1.5,(.06,-.35,1.72),(.33,-1.0,1.745),48,roll=6)],[(.52,.44)]),(.68,.62,[p('31c','S34',2.9,(.14,-.38,1.79),(.335,-1.02,1.745),36,roll=-6)],[]),(1,1,[p('31d','S35',.7,(-.28,.60,1.46),(.03,1.36,1.70),30,roll=7)],[]))
page('32',(.40,.46,[p('32a','S36',.58,(2.25,-.62,.85),(.12,.10,1.27),20,roll=-5)],[]),(1,1,[p('32b','S36',1.2,(.98,-.42,1.66),(.31,-1.02,1.74),32,roll=7)],[]),edge='')
page('33',(.30,.36,[p('33a','S37',1.5,(-.22,.60,1.72),(.03,1.38,1.72),50,roll=-5)],[]),(1,1,[p('33b','S37',4.4,(-.55,.36,1.28),(.03,1.36,1.60),22,roll=8)],[]))
NP=dict(piles=[]); D_=('metal','office_n','drawer','desk')
splash('34',p('34a','S38',.40,(-.50,.10,1.40),(.03,1.46,1.44),23,roll=-6,ground='red',nofg=('s',),hide=D_,set=NP,fgx=('melhat',),fn=half('m',1.30,(-.05,1.36,1.22),(-.8,.10,.02),n=560,rad=.0105,fly=80,fl=(.4,1.1),fringe=60,cone=.5,lid=.14),sexp=1.7))
MB=[(-.18,1.44,1.24,.084),(.20,1.48,1.50,.088),(-.16,1.46,1.86,.084)]
page('35',(.62,.56,[p('35a','S38',.95,(-.55,-.70,1.20),(.0,1.50,1.26),42,roll=5,ground='white',nofg=('s',),hide=D_,set=NP,fgx=('melhat',),fn=hang('m',(.0,1.50,2.10),(-.1,.12,.0))),p('35b','S38',2.9,(-.45,-.80,1.05),(.0,1.50,1.38),46,ground='black',nofg=('s',),hide=D_,set=NP,fgx=('melhat',),fn=fall(MB,.42,'m',(.03,1.48,2.12),(.4,-.3,.2)))],[(.50,.42)]),(1,1,[p('35c','S38',2.95,(-.42,.40,1.42),(.0,1.50,1.06),30,ground='white',roll=-5,nofg=('s',),hide=D_,set=NP,fgx=('melhat',))],[]))
P36=dict(piles=[dict(at=(.17,.36),z=DT,k=dict(R=.62,H=.30,n=560),seed=8),dict(at=(0,1.5),k=dict(R=.56,H=.98,n=640),seed=3,keep='melhat',rot=(-.12,0,.35))])
page('36',(.27,.23,[p('36a','S39',.5,(1.45,-2.0,2.70),(-.02,.75,.90),23,roll=-8,set=P36,hide=('tail',),lw=0.6,pl=0.45)],[]),(.50,.54,[p('36c','S39',.5,(-.42,.45,1.10),(-.06,1.42,1.035),48,roll=-6,set=dict(P36,cam=dict(focus=(0,1.4,1.))),drop=ME,fgx=('melhat',))],[]),(1,1,[p('36b','S39',1.8,(.14,-.42,1.52),(.40,-1.02,1.69),29,roll=6)],[]),bg='white')
splash('37',p('37a','S40',3.,(0,-.10,2.05),(0,-.0201,0),55,outl=22))
for q in P.values(): q.setdefault('tone',{'outfit_toigo_male_double-breasted_suit.001':.20})
P['0a'].update(look='cover',bgc=(24,98,222))
for g in PAGES:
    for id,q in layout(g):
        l,t,r,b=P[id].get('pop',(0,0,0,0)); x0,y0,x1,y1=max(0,int(min(a for a,_ in q))-l),max(0,int(min(c for _,c in q))-t),min(PW,int(max(a for a,_ in q))+r+1),min(PH,int(max(c for _,c in q))+b+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
