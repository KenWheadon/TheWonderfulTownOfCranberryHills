"""MARKET PRICE, chapter 9: pages, panels and cameras. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face, a hand or a thing. Page size and margins come from trim.py.
Staged by PANEL-GUIDE.md. Shrimp is on the left and whoever he talks to is on the right, in the street, in the chief's office and on the stage; the BANG goes from left to right."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,fn=None,cam=None,**k):
    """cam: a turns.cu(...), run before fn"""
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,cam=c,fn=seq(*[f for f in(T.tidy,cam,fn) if f]),**k); return id
PAGES=[]
def APART(): X=S(); return dict(g=X.BB('g',16.0,1.65,1.5),w=X.BB('w',8.05,2.35,1.5,90))      # the film lets the two burglars cross behind Shrimp; on a page that is one man with four legs
SCARE=lambda f=1.,g=.6,s=1.6:dict(n=dict(face={'smile':[[0,-1.]],'shock':[[0,s]],'frown':[[0,-1.]],'fear':[[0,f]],'gape':[[0,g]]},blinks=[]))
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
def notail(bpy,R):
    for o in bpy.data.objects:
        if o.name.startswith('tail'): o.animation_data_clear(); o.hide_render=True
def mime():      # the one he shot in chapter 7, at work on his wall
    import shots as S
    H=S.H; h=S.hands(R=H([.24,.36,.12],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)),L=H([.24,.36,-.06],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)))
WK=.125; G2,W2=(11.35,1.75),(12.55,1.75); G3,W3,Y3=(-1.7,-1.5),(1.75,-1.35),(.4,-2.9)
def S():
    import shots as X; return X
def half(*a,**k): return T.half(*a,**{**dict(n=560,rad=.0105,fly=100,fl=(.4,1.1),fringe=70,cone=.55),**k})
NOODLE=lambda:S().hands(R=S().nood([0,[.10,.34,.155]],[9,[.10,.34,.155]]))
BUL=lambda:S().hands(R=S().nood([0,[.17,.35,.075]],[9,[.17,.35,.075]]))
def held(yaw=95,**k): return lambda:dict(hero=dict(hands=NOODLE()),slurp=dict(by='s',t0=99,t1=100),**k)
# ---- three people he shot, as the chief tells it. They are from chapter 7
def mime():
    X=S(); H=X.H; h=X.hands(R=H([.24,.36,.12],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)),L=H([.24,.36,-.06],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)))
    return dict(q=X.ST((10.7,1.55),-8,look=X.at_(10.9,-1.5,1.6),hands=h,face={'smile':[[0,.7]]},blinks=[]),fire=[(9.55,2.9,WK,1.3),(10.9,3.2,WK,1.7),(12.3,2.9,WK,1.4),(9.0,.6,WK,.7),(12.4,.4,WK,.8)])
def librarian():
    X=S(); H=X.H; h=X.hands(R=H([.045,.375,.050],(-.12,.06,1),(-.8,-.6,0),62,pole=(1,.1,-.6),point=1),L=H([.20,.40,-.02],(0,1,.05),(-1,0,0),50,pole=(1,-.3,-.6)))
    return dict(l=X.P((.72,1.42),-10,hands=h,look=X.at_(.3,-1.6,1.6),face={'oo':[[0,1.]],'frown':[[0,.9]]},blinks=[]))
def breadman():
    X=S(); H=X.H; hug=X.hands(R=H([.02,.24,-.12],(-.55,.6,.1),(-.3,-.8,0),50),L=H([.0,.26,-.02],(-.8,.4,.1),(-.1,-1,0),30))
    return dict(p=X.ST((9.3,2.2),-14,look=X.at_(8.9,-1.,1.7),hands=hug,face={'shock':[[0,.6]]},blinks=[]),prop=[dict(kind='baguette',by='p',hand='Right',off=[[1,0,0,0],[0,1,0,0],[0,0,1,.05],[0,0,0,1]])],fill=[((8.4,.1,2.6),(9.3,2.2,1.4),.8,50,X.warm)])
BARE=('hero','police','k','j','band','fire','n','g','w','y','d','coat','sack','vo','fill','mic','prop','price','chart','e','hit','shock')
BANGED=lambda t0=0.,**k:dict(shock=((0,1.6,1.5),-9.,1.,1),**k)
# ------------------------------------------------------------------ 1. a different city
full('00',p('0a','S33',2.2,(1.30,-.62,1.40),(.17,1.10,1.50),50,fn=T.only('s',things=('mic','revolver')),solid=1,roll=-5,hide=('tail',)))
page('01',(.56,.64,[p('1a','S01',2.2,(12.75,-1.55,.42),(10.75,2.1,1.45),21,roll=7,burn=1.,set=APART)],[]),(1,1,[p('1b','S01',3.0,cam=cu('s',-16,-4,.80,32,up=.03,roll=-6)),p('1c','S01',1.4,cam=cu('g',10,-6,1.35,24,up=-.25,roll=6))],[(.46,.54)]),edge='tlr')
full('02',p('2a','S01',2.7,(15.3,-1.2,2.9),(10.9,1.9,.95),25,roll=5,burn=1.1,set=dict(fire=[(9.2,3.2,WK,1.2),(12.6,3.3,WK,1.6),(15.2,3.0,WK,1.8),(12.2,-.9,0,.8),(17.5,2.6,WK,1.8),(19.,.2,0,1.6)])))
page('03',(.58,.50,[p('3a','S02',.75,(11.95,-1.25,.62),(11.95,1.75,1.42),25,roll=-6,burn=1.)],[]),(1,1,[p('3b','S02',1.75,cam=cu('w',16,-6,.74,30,up=.04,roll=6)),p('3c','S02',2.45,(11.95,.35,1.62),(11.95,1.75,1.62),32)],[(.56,.48)]))
page('04',(.36,.42,[p('4a','S02',3.36,(11.95,.05,1.62),(11.95,1.75,1.27),30,roll=5)],[]),(.68,.62,[p('4b','S02',4.12,(11.95,-.95,.55),(11.95,1.75,1.22),29,roll=-5,burn=1.)],[]),(1,1,[p('4c','S02',4.62,cam=cu('g',-14,-4,.80,34,up=.04,roll=-5)),p('4d','S02',5.45,cam=cu('w',14,-4,.80,34,up=.04,roll=5))],[(.52,.46)]))
BOARDW=lambda **k:dict(hero=S().ST((11.12,1.12),62,look=S().at_(12.,1.9,.95),face={'shock':[[0,.3]]},blinks=[]),**k)
page('05',(.40,.34,[p('5a','S03',1.0,(12.75,-1.65,.60),(11.62,1.75,1.27),23,roll=6,set=BOARDW,burn=1.)],[]),(.74,.80,[p('5b','S03',3.4,(11.86,.46,.80),(11.84,1.9,.835),36,roll=-3)],[]),(1,1,[p('5c','S04',1.3,cam=cu('s',-6,-4,.60,46,up=.07,roll=5))],[]))
page('06',(.34,.28,[p('6a','S05',.75,cam=cu('d',26,-3,.78,34,up=.03,roll=-7))],[]),(1,1,[p('6b','S05',2.9,(11.72,.62,1.02),(12.32,2.2,1.33),25,roll=6)],[]),edge='tlrb')
page('07',(.42,.50,[p('7a','S06',.9,(11.75,-.80,1.35),(11.62,1.90,1.44),26,roll=-6,burn=1.)],[]),(.72,.66,[p('7b','S06',2.7,cam=cu('d',12,-8,.66,38,up=.05,roll=6)),p('7c','S07',.9,(10.325,1.385,1.68),(10.325,1.735,1.405),84,roll=-4,flat={'Skin':0.},lw=.8)],[(.44,.52)]),(1,1,[p('7d','S06',2.2,cam=cu('d',-4,2,.95,34,up=-.02,roll=-5),set=lambda:dict(d=dict(face={'smile':[[0,1.]]},look=S().at_(11.45,1.45,1.3))))],[]))
# ------------------------------------------------------------------ 2. the chief
page('08',(.44,.36,[p('8a','S04',1.5,cam=cu('s',14,-6,1.15,30,up=.10,roll=-6),set=held(),burn=1.)],[]),(1,1,[p('8b','S08',.9,(2.35,-.55,1.05),(-.75,.62,1.42),23,roll=5,set=held())],[]))
page('09',(.50,.58,[p('9a','S08',1.75,(.72,-.35,1.30),(-.12,1.5,1.60),29,roll=-8,fn=T.hidden('s'))],[]),(1,1,[p('9b','S08',1.0,(-1.00,.70,1.62),(-1.13,2.02,1.60),36,roll=3,fn=T.hidden('s','e')),p('9c','S09',1.0,cam=cu('s',-8,-4,.62,38,up=.03,roll=-5))],[(.60,.54)]))
page('10',(.36,.44,[p('10a','S10',1.2,(.62,.30,1.36),(-.24,1.40,1.68),30,roll=6)],[]),(1,1,[p('10b','S11',.56,cam=cu('s',14,-6,.56,44,up=.0,roll=-6)),p('10c','S11',1.7,cam=cu('s',-6,-10,.52,40,up=.0,roll=6))],[(.55,.47)]))
page('11',(.28,.22,[p('11a','S11',2.2,cam=cu('s',4,-2,.40,56,up=-.045,roll=4))],[]),(.72,.78,[p('11b','S10',1.6,cam=cu('e',-10,-10,.80,30,up=.03,roll=-7),set=dict(e=dict(face={'frown':[[0,1.]],'gape':[[0,.3]]},blinks=[])))],[]),(1,1,[p('11c','S11',3.5,cam=cu('s',-14,0,.72,42,up=.05,roll=5))],[]))
page('12',(.36,.30,[p('12a','S12',.6,cam=cu('s',-16,-4,.66,38,up=.05,roll=-5)),p('12b','S13',.6,cam=cu('e',14,-4,.70,50,up=.05,roll=4))],[(.52,.44)]),(1,1,[p('12c','S01',1.0,(11.0,-.45,.80),(10.72,1.65,1.24),26,roll=6,drop=BARE,set=mime,burn=1.1)],[]))
page('13',(.30,.36,[p('13a','S14',.8,cam=cu('s',-52,-6,.60,40,up=.04,roll=6))],[]),(1,1,[p('13b','S08',.5,(.42,-.02,1.22),(.70,1.42,1.40),40,roll=-6,drop=BARE,set=lambda:dict(set='library',world={},fill=[((-.6,-.9,2.3),(.7,1.4,1.4),.7,26,S().sun)],**librarian()),fn=T.give('gun','l','Left'))],[]),edge='lrb')
page('14',(.34,.40,[p('14a','S16',.9,cam=cu('s',34,-10,.60,40,up=.05,roll=-6))],[]),(.66,.60,[p('14b','S17',.9,cam=cu('e',10,0,.80,38,up=.05,roll=4)),p('14c','S17',2.2,cam=cu('e',-4,-4,.52,48,up=.05))],[(.52,.46)]),(1,1,[p('14d','S01',1.0,(8.85,.35,1.42),(9.27,2.2,1.46),31,roll=-4,drop=BARE+('sky','fire'),set=breadman)],[]))
page('15',(.46,.40,[p('15a','S18',1.6,(2.3,-1.05,1.75),(-.50,.80,1.48),24,roll=-6)],[]),(.72,.78,[p('15b','S19',.9,cam=cu('s',2,4,.40,40,up=.06,roll=7))],[]),(1,1,[p('15c','S20',1.2,cam=cu('e',-22,2,.95,38,up=.02,roll=-4))],[]))
# ------------------------------------------------------------------ 3. the square
full('16',p('16a','S21',.95,(-.42,-.85,.95),(.02,1.85,1.55),21,roll=7,burn=1.))
page('17',(.52,.60,[p('17a','S22',.6,(.80,-4.35,.42),(.86,-2.2,1.42),23,roll=-6,face={'Skin.001':.32},fcut=(.05,.90),fhair=1.35)],[]),(1,1,[p('17b','S22',1.6,cam=cu('k',-24,2,.85,32,up=-.14,roll=5)),p('17c','S23',.35,cam=cu('g',-10,-6,.60,36,up=.04,roll=-6))],[(.56,.48)]))
page('18',(.34,.28,[p('18a','S23',.78,(.08,-3.75,1.42),(.05,-2.35,1.50),38,roll=5)],[]),(.60,.66,[p('18b','S23',1.18,(-.10,-3.25,1.18),(-.06,-2.4,1.44),36,roll=-7)],[]),(1,1,[p('18c','S23',2.05,cam=cu('g',14,-8,.72,32,up=.04,roll=6),flat={'Asphalt':.09})],[]))
page('19',(.38,.44,[p('19a','S23',2.5,cam=cu('k',12,-4,.98,32,up=-.05,roll=-5),face={'Skin.001':.32},fcut=(.05,.90),fhair=1.35)],[]),(1,1,[p('19b','S24',1.5,(.35,-.62,1.02),(1.02,-2.08,1.50),25,roll=7,face={'Skin.001':.32},fcut=(.05,.90),fhair=1.35,flat={'Asphalt':.09})],[]))
page('20',(.40,.34,[p('20a','S25',.7,cam=cu('s',-10,-4,.74,34,up=-.0,roll=-5),set=lambda:dict(hold=dict(ripe=True,L=.12),hero=dict(hands=BUL())))],[]),(1,1,[p('20b','S26',.6,cam=cu('k',-8,-4,.62,34,up=.05,roll=6),flat={'Asphalt':.09}),p('20c','S26',1.75,cam=cu('j',6,-6,.62,34,up=.04,roll=-6),face={'Skin.001':.32},fcut=(.05,.90),fhair=1.35,flat={'Asphalt':.09})],[(.46,.54)]))
full('21',p('21a','S27',2.6,(1.35,-4.1,.62),(.12,1.2,1.42),31,roll=5,burn=1.,flat={'Asphalt':1.}))
page('22',(.30,.36,[p('22a','S28',.8,cam=cu(('s','Right'),6,2,.40,44,up=.03,roll=-5),set=lambda:dict(hold=dict(ripe=True,L=.12),hero=dict(hands=BUL())))],[]),(.62,.56,[p('22b','S29',.4,(-.45,-1.05,1.42),(.30,1.6,1.70),33,roll=6,fn=T.hidden('s'),set=dict(band=lambda t:1.))],[]),(1,1,[p('22c','S28',2.75,cam=cu('s',-6,-6,.62,34,up=.05,roll=-6))],[]))
# ------------------------------------------------------------------ 4. the stage
page('23',(.56,.48,[p('23a','S29',1.0,(.05,-1.75,.62),(.04,1.7,1.48),24,roll=6,burn=1.)],[]),(1,1,[p('23b','S29',1.6,cam=cu('n',6,3,.66,40,up=.045,roll=-5),fn=T.hidden('s'))],[]))
page('24',(.42,.50,[p('24a','S30',.9,cam=cu('s',-14,-6,.70,34,up=.04,roll=6))],[]),(1,1,[p('24b','S31',.15,cam=cu('n',4,0,.74,60,up=.02)),p('24c','S31',.75,cam=cu('n',4,0,.66,64,up=.025)),p('24d','S31',1.9,cam=cu('n',4,0,.50,72,up=.03),drop=('vo',),set=SCARE(.9,.25,.2),fear=1,flat={'Skin':0.,'eyebrows':0.})],[(.34,.30),(.67,.63)]))
full('25',p('25a','S31',3.95,cam=cu('n',-12,1,.40,60,up=.042,roll=9),drop=('vo',),set=SCARE(1.,1.5,.3),ground='white',fear=1,flat={'Skin':0.,'eyebrows':0.}))
page('26',(.42,.36,[p('26a','S32',.35,(.06,-2.2,.07),(.06,0,.07),40)],[]),(.66,.72,[p('26b','S32',1.1,(.12,-1.35,.16),(.12,0,.17),40,roll=4)],[]),(1,1,[p('26c','S32',2.7,(.40,-1.15,-.10),(.33,0,-.02),31,roll=-5)],[]))
page('27',(.48,.56,[p('27a','S33',1.2,(.97,.62,1.40),(.44,1.12,1.60),47,roll=-16,fgx=('mic',),ground='black',halo=6,fn=lambda bpy,R:R.PT.update(mic=(.62,1.12,1.60)))],[]),(1,1,[p('27b','S33',2.4,cam=cu('s',-14,-6,.62,34,up=.04,roll=6)),p('27c','S33',3.8,cam=cu('n',24,-4,.80,38,up=.03,roll=-4),fn=T.plain('Cymbal'),set=lambda:dict(n=dict(face={'shock':[[0,.9]],'smile':[[0,0]]})))],[(.60,.52)]))
full('28',p('28a','S34',.352,(1.05,-.20,1.36),(.24,1.14,1.60),52,roll=-8,ground='white',fgx=('mic',),drop=('shock',),lw=1.15))
# ------------------------------------------------------------------ 5. the loudest bang there is
full('29',p('29a','S35',.36,(.42,-4.9,2.35),(.02,.1,1.25),23,roll=6,burn=.9,flat={'Asphalt':.34}))
page('30',(.50,.42,[p('30a','S35',.50,(-2.35,-3.75,.62),(-1.15,-1.4,1.18),24,roll=-7,fn=seq(half('g',1.10,(-1.6,-1.3,1.25),(-.45,-.75,.10),floor=0),T.hidden('w','y')),ground='red',fgx=('sack',))],[]),(1,1,[p('30b','S35',.60,(1.70,-3.35,.75),(1.72,-1.35,1.15),28,roll=6,fn=seq(T.hidden('g','y'),half('w',.80,(1.7,-1.2,1.25),(.10,-.85,.10),floor=0,n=340,rad=.016)),ground='white',fgx=('sack',)),p('30c','S35',1.9,(.45,-4.9,1.05),(.40,-2.8,.42),30,roll=-4)],[(.46,.54)]))
page('31',(.32,.38,[p('31a','S36',.2,(11.95,-.95,1.05),(11.95,1.75,1.42),29,roll=5,drop=('shock',),burn=1.)],[]),(.70,.64,[p('31b','S36',.36,(11.95,-.95,.85),(11.98,1.75,1.20),26,roll=-6,drop=('shock',),ground='red',fgx=('sack',),fn=seq(half('g',1.25,(11.15,1.7,1.45),(.80,-.35,.15),floor=WK,n=340,rad=.016),half('w',1.55,(12.4,1.7,1.45),(.85,-.30,.10),floor=WK,n=340,rad=.016)))],[]),(1,1,[p('31c','S36',1.85,(11.95,-.62,.72),(11.95,1.75,.38),30,roll=3,drop=('shock',))],[]))
full('32',p('32a','S37',1.25,(-3.,-4,4.6),(-2.,60,13.),40,roll=-4,burn=1.2))
# ------------------------------------------------------------------ 6. quiet
page('33',(.52,.44,[p('33a','S38',2.0,(.15,-4.6,.75),(.02,1.1,1.35),23,roll=5,set=dict(rain=(((-5,5,-3.2,2.5),6.5,-6.),dict(n=260,k=2.,v=2.6,floor=0.,big=2.2))))],[]),(1,1,[p('33b','S03',.8,(11.7,.15,.62),(12.02,1.9,.74),36,roll=-5,drop=('fire','sky','vo'),set=dict(price=((12.,1.9,WK),0,'dawn'),rain=(((10.6,13.4,2.12,3.3),6.,-6.),dict(n=130,k=2.,v=2.6,floor=WK,big=2.2)))),p('33c','S24',1.2,face={'Skin':0.},feye=.11,cam=cu('k',6,-16,.72,32,up=.04,roll=6),drop=('fire','sky','glow','vo'),set=lambda:dict(k=dict(look=S().at_(.55,-2.6,4.2),face={'gape':[[0,.7]],'smile':[[0,.9]]}),rain=(((-.6,2.2,-3.,-.8),4.,-6.),dict(n=190,k=1.6,v=2.6,big=1.9))))],[(.52,.46)]))
page('34',(.34,.28,[p('34a','S39',.9,cam=cu('n',8,0,.72,36,up=.05,roll=-4))],[]),(.66,.72,[p('34b','S38',3.4,(.55,-1.15,1.25),(-.10,1.6,1.55),28,roll=-5,set=dict(rain=(((-1.8,1.8,-.4,1.2),4.5,-6.),dict(n=70,k=1.6,v=2.6,floor=0.,big=1.5))))],[]),(1,1,[p('34c','S39',2.7,cam=cu('n',-8,-4,.60,36,up=.04,roll=5))],[]))
full('35',p('35a','S40',1.4,cam=cu('s',10,-6,.98,50,up=-.075,roll=-4),set=dict(rain=(((-2.,2.,.75,3.),5.,-6.),dict(n=420,k=1.8,v=2.6,floor=0.,big=1.9)))))
for i in('30a','30b','31b'): P[i]['lw']=.62      # hundreds of strands: thin lines, or they go black
P['0a'].update(look='cover')
for q in P.values():      # the sky over the town is red until the BANG, and never again after it
    if q['s']<='S07' and 'fire' not in q.get('drop',()) or 'S21'<=q['s']<='S36': q.setdefault('burn',1.)
for q in P.values(): q.setdefault('fig',12)      # people and things keep their clean tones further off than indoors
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
