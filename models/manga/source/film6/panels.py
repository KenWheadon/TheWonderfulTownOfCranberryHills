"""SECOND OPINION, chapter 6, draft 2: pages, panels and cameras. Page size and margins come from trim.py. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face.
The rules of the redraw are those of chapter 1: turning into noodles and back is shown half-way, falling things get a panel for the edge, the fall and the landing, the camera goes to extremes, gutters slant."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,fn=None,cam=None,**k):
    """cam: a turns.cu(...), run before fn"""
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; F=[f for f in(cam,fn) if f]; P[id]=dict(s=s,t=t,cam=c,**({'fn':seq(*F)} if F else {}),**k); return id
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
        return dict(g=S.GA(at=at,z=z,**k))
    return f
WK=.125; TZ=.86; CH=WK+.98
# ------------------------------------------------------------------ 1. the street
full('00',p('0a','S02',2.6,(11.55,.30,.52),(10.36,1.36,1.30),26,fn=cover,solid=1,drop=('vo',),roll=-5))
page('01',(.62,.72,[p('1a','S01',2.9,(12.2,-2.4,5.4),(9.35,1.5,.5),25,roll=-10)],[]),(1,1,[p('1b','S01',2.2,(9.75,.55,.17),(8.95,1.42,.46),21,roll=9)],[]),bg='black',edge='tlr')
full('02',p('2a','S43',1.0,(11.25,-.75,.78),(10.16,1.16,1.14),30,roll=-6,ground='red',lw=1.05,fn=T.half('g',1.16,(10.2,1.05,1.16),(.75,-.35,.2),n=560,rad=.0105,floor=WK,fly=110,fl=(.4,1.15),fringe=90,cone=.7)))
page('03',(.17,.22,[p('3a','S02',2.2,cam=cu('s',4,2,.62,62,up=.085,roll=-5))],[]),(1,1,[p('3b','S02',2.7,(10.98,.74,2.55),(10.50,1.38,1.0),25,roll=11)],[]),edge='lrb')
page('04',(.70,.62,[p('4a','S03',1.3,(11.02,1.34,.94),(10.42,1.37,1.50),17,roll=-9)],[]),(1,1,[p('4b','S03',2.6,(11.10,1.02,1.34),(10.68,1.38,1.17),44,roll=6)],[]))
# ------------------------------------------------------------------ 2. the doctor
page('05',(.46,.40,[p('5a','S04',2.0,(1.75,-1.75,2.72),(-.18,.86,.98),24,roll=8)],[]),(1,1,[p('5b','S05',.9,(.34,-.05,1.08),(.03,.60,1.04),36,roll=-7),p('5c','S05',.9,(.28,-.20,.98),(.07,1.05,1.36),25,roll=7)],[(.40,.52)]))
page('06',(.36,.30,[p('6a','S05',2.1,(.02,-.10,.99),(.02,.60,1.035),36,roll=-4)],[]),(.60,.56,[p('6b','S05',3.6,cam=cu('a',-8,-8,.55,56,up=.055,roll=6))],[]),(1,1,[p('6c','S06',.9,cam=cu('s',26,-10,.75,33,up=.06,roll=-7))],[]))
page('07',(.30,.36,[p('7a','S07',1.4,cam=cu('a',-34,-4,.75,46,up=.04,roll=-6))],[]),(1,1,[p('7b','S07',4.0,(-.42,-.02,1.02),(.12,1.36,1.52),24,roll=9)],[]),edge='lrb')
page('08',(.27,.21,[p('8a','S08',1.2,cam=cu('s',18,0,.62,54,up=.09,roll=5))],[]),(.56,.62,[p('8b','S09',.7,(-.30,.02,1.92),(.08,1.05,1.30),28,roll=-8)],[]),(1,1,[p('8c','S09',2.8,(-.22,.10,1.02),(.10,1.34,1.50),27,roll=6)],[]))
# ------------------------------------------------------------------ 3. the surgeons
page('09',(.50,.58,[p('9a','S10',2.0,(.55,-1.3,3.6),(0,.72,.85),24,roll=-12,fn=T.gone('zz'))],[]),(1,1,[p('9b','S10',2.2,(0,.40,.93),(0,.86,2.05),13,fn=T.gone('bowl'),roll=5)],[]),edge='tlrb')
tool=lambda k,s,r,d,**o:p('10'+k,s,1.35,cam=cu(('b','Right'),20,8,d,40,up=.05,roll=r),**o)
eyes=lambda k,s,r:p('10'+k,s,.5,cam=cu('b',0,-2,.50,52,up=.075,roll=r))
page('10',(.31,.36,[eyes('a','S11',4),tool('b','S11',-9,.62)],[(.44,.38)]),(.69,.63,[tool('c','S12',9,.62),eyes('d','S12',-4)],[(.60,.66)]),(1,1,[eyes('e','S13',4),tool('f','S13',-6,.66)],[(.34,.28)]))
page('11',(.60,.52,[p('11a','S14',1.8,(-.30,-1.25,.42),(.02,.70,1.38),21,roll=8,hide=('tail',))],[]),(1,1,[p('11b','S15',.9,cam=cu('s',14,2,.62,46,up=.075,roll=-7)),p('11c','S16',.9,cam=cu('b',-12,-4,.72,44,up=.05,roll=6))],[(.47,.55)]))
page('12',(.27,.33,[p('12a','S16',2.4,cam=cu('b',-20,-6,.62,44,up=.05,roll=-5))],[]),(1,1,[p('12b','S17',1.2,(.10,-.50,.15),(-.15,.05,.285),24,roll=9)],[]),edge='lrb')
# ------------------------------------------------------------------ 4. the psychiatrist
page('13',(.50,.58,[p('13a','S18',2.0,(-1.9,-1.95,2.68),(-.10,1.1,.72),21,roll=-9)],[]),(1,1,[p('13b','S19',2.3,(.42,.62,.86),(.94,1.50,1.24),25,roll=8)],[]))
BC=(-.60,.50,.545); RB=.050
page('14',(.24,.19,[p('14a','S20',.6,(-.52,-.12,.70),(-.60,.50,.665),36,roll=3)],[]),(.50,.54,[p('14b','S20',.6,(-.36,.05,.80),(-.53,.42,.69),50,roll=-8,fn=T.ball((-.525,.345,.705),RB))],[]),(1,1,[p('14c','S20',.6,(-.36,-.42,.61),(-.50,.33,.66),42,ground='black',fgr=('bowl',),fn=T.ball((-.44,.20,.585),RB,.20)),p('14d','S20',.6,(-.16,-.16,.70),(-.43,.17,.572),42,ground='white',fn=T.ball((-.42,.17,.545),RB,.2)),],[(.52,.44)]))
page('15',(.22,.28,[p('15a','S21',.7,cam=cu('f',-6,-2,.56,54,up=.07,roll=-5))],[]),(1,1,[p('15b','S21',1.7,(.30,.55,.90),(.95,1.52,1.24),23,roll=9)],[]))
page('16',(.24,.19,[p('16a','S22',.8,cam=cu('s',10,-3,.66,46,up=.07,roll=4))],[]),(.52,.56,[p('16b','S23',1.0,cam=cu('f',-22,-14,.72,38,up=.05,roll=-7))],[]),(.76,.72,[p('16c','S20',.3,(.02,1.45,1.93),(.10,2.5,1.98),36,roll=5,fn=T.gone('zz'))],[]),(1,1,[p('16d','S24',1.15,cam=cu('s',6,3,.60,50,up=.085,roll=-4))],[]))
# ------------------------------------------------------------------ 5. the rocket scientist
page('17',(.55,.47,[p('17a','S25',2.0,(-1.15,-1.35,.38),(.10,1.7,1.62),19,roll=8,hide=('tail',))],[]),(1,1,[p('17b','S26',1.2,cam=cu('r',-12,4,.80,32,up=.04,roll=-8))],[]))
full('18',p('18a','S26',4.2,(-.10,.28,.62),(.44,1.62,1.74),17,roll=-13))
page('19',(.33,.38,[p('19a','S27',1.1,cam=cu('s',-8,-10,.80,31,up=.02,roll=6))],[]),(.55,.52,[p('19b','S28',.7,cam=cu('r',-6,0,.56,56,up=.075,roll=-6))],[]),(1,1,[p('19c','S28',2.7,(-.02,.42,1.98),(.44,1.52,1.42),19,roll=10)],[]),edge='lrb')
page('20',(.63,.56,[p('20a','S29',1.7,(-1.95,-5.15,.28),(-.62,-1.2,2.55),18,roll=9,hide=('tail',))],[]),(1,1,[p('20b','S29',.6,cam=cu('r',14,-6,.72,42,up=.05,roll=-6)),p('20c','S29',1.4,cam=cu('s',-20,-6,.66,42,up=.06,roll=6)),p('20d','S30',.9,(-.30,-1.75,3.02),(0,-.62,3.15),42,roll=-7)],[(.36,.31),(.66,.70)]),bg='black',edge='tlr')
full('21',p('21a','S31',1.55,(-1.75,-5.4,.25),(-.55,-1.0,3.55),17,roll=-8))
full('22',p('22a','S32',1.8,(.52,-.92,.66),(.02,0,.24),25,stars=420,roll=-14))
page('23',(.56,.50,[p('23a','S33',.35,(.55,-5.8,2.35),(-.12,-3.4,3.35),30,ground='black',fgr=('bowl','chute'),nofg=('s','r'),fn=T.seq()),p('23b','S33',.70,(.45,-4.55,5.4),(-.05,-3.1,1.2),21,roll=9)],[(.42,.50)]),(1,1,[p('23c','S33',2.3,(.10,-4.55,.96),(-.12,-3.5,1.20),30,roll=-6),p('23d','S33',3.4,(-.75,-4.45,1.40),(.35,-3.0,1.50),24,roll=7)],[(.54,.46)]))
page('24',(.32,.38,[p('24a','S34',.72,cam=cu('s',14,-2,.62,38,up=-.02,roll=-6)),p('24b','S34',1.05,cam=cu('s',-8,0,.42,44,up=.0,roll=8))],[(.50,.42)]),(.62,.57,[p('24c','S34',1.9,cam=cu('s',0,4,.56,56,up=.05,roll=-4))],[]),(1,1,[p('24d','S34',3.3,cam=cu('s',22,-22,.95,24,up=.02,roll=8))],[]))
# ------------------------------------------------------------------ 6. the hot dog cart
page('25',(.56,.64,[p('25a','S35',3.4,(12.9,-2.7,4.7),(10.35,1.25,.75),25,roll=-10)],[]),(1,1,[p('25b','S36',1.75,(9.72,1.52,1.20),(10.90,1.22,1.50),21,roll=6)],[]))
page('26',(.33,.28,[p('26a','S37',1.2,(11.62,-.35,1.32),(11.22,.75,1.66),24,roll=7)],[]),(.66,.72,[p('26b','S37',3.4,(10.42,.74,1.14),(10.72,2.10,1.62),21,roll=-8)],[]),(1,1,[p('26c','S38',1.0,cam=cu('h',-12,0,.58,54,up=.065,roll=5)),p('26d','S38',2.1,cam=cu(('h','Right'),-10,4,.60,38,up=.09,roll=-9))],[(.60,.52)]))
page('27',(.32,.38,[p('27a','S39',1.3,cam=cu('s',-14,-14,.80,29,up=.03,roll=-7))],[]),(.66,.60,[p('27b','S39',2.9,(10.46,.62,1.30),(10.68,1.50,1.42),25,roll=9)],[]),(1,1,[p('27c','S40',1.1,(10.30,.90,1.17),(10.63,1.50,1.36),25,roll=-9)],[]))
page('28',(.58,.66,[p('28a','S41',1.3,(11.50,-.12,1.30),(11.26,.70,1.70),19,roll=-10)],[]),(1,1,[p('28b','S41',.4,(10.36,.62,1.16),(10.62,1.36,1.24),32,roll=7,bang=1,fn=T.gone('zz'))],[]),edge='tlrb')
RZ=.60; BP=(10.62,1.36,CH)
full('29',p('29a','S41',1.0,(10.28,-.95,1.12),(10.62,1.36,1.80),31,roll=6,ground='red',nofg=('s','h'),fgr=('bowl',),lw=1.05,hide=('tail','umb'),set=wife((10.62,1.36),RZ,yaw=-10),fn=T.rise('g',RZ+1.12,BP)))
page('30',(.42,.36,[p('30a','S42',2.2,(11.72,-.72,1.42),(10.92,.80,1.60),24,roll=6)],[]),(.68,.72,[p('30b','S42',1.5,cam=cu('g',12,-4,.62,40,up=.12,roll=-6)),p('30c','S42',3.3,cam=cu('s',0,2,.56,52,up=.085,roll=5))],[(.44,.52)]),(1,1,[p('30d','S42',4.4,(11.32,-.52,2.42),(10.92,.72,1.38),23,roll=-9)],[]))
full('31',p('31a','S43',2.4,(10.72,.18,.98),(10.16,1.18,1.56),22,roll=8))
page('32',(.52,.44,[p('32a','S43',4.3,cam=cu('g',10,-6,.78,33,up=.0,roll=-6))],[]),(1,1,[p('32b','S44',.6,cam=cu('s',8,0,.60,34,up=.07,roll=9))],[]),edge='lrb')
page('33',(.40,.34,[p('33a','S44',.80,cam=cu(('s','Right'),10,6,.62,34,up=.03,roll=-8)),p('33b','S44',.85,(10.55,-.60,.62),(11.12,.60,.80),30,ground='black',nofg=('s',),fgr=('hotdog',),fn=T.drop('hotdog',(11.10,.58,.62),(.5,.55,.5),.10,.55,sc=1.25))],[(.56,.48)]),(.62,.66,[p('33c','S44',1.9,(10.80,.02,.36),(11.12,.60,.17),34,ground='white',nofg=('s',),fgr=('hotdog',),roll=5,fn=T.drop('hotdog',(11.10,.58,WK+.035),(.9,.0,.4),.10,.4,sc=1.25))],[]),(1,1,[p('33d','S44',2.2,cam=cu('s',-10,2,.70,36,up=.06,roll=-6))],[]))
page('34',(.42,.50,[p('34a','S44',4.6,cam=cu('s',14,-10,.80,30,up=.03,roll=6))],[]),(1,1,[p('34b','S45',.6,(10.62,-.95,.62),(10.63,.75,1.42),22,roll=-7,hide=('tail',))],[]),edge='lrb')
page('35',(.60,.54,[p('35a','S45',2.3,(10.67,1.88,1.72),(10.64,.60,1.66),25,roll=5)],[]),(1,1,[p('35b','S46',.9,cam=cu('h',-8,-4,.66,46,up=.06,roll=-5))],[]))
page('36',(.42,.48,[p('36a','S46',2.2,(10.42,.92,1.10),(10.72,2.12,1.58),24,roll=8)],[]),(1,1,[p('36b','S46',4.3,cam=cu('h',0,-3,.66,36,up=.04,roll=-4))],[]),edge='lrb')
full('37',p('37a','S47',3.,(0,-.10,2.05),(0,-.0201,0),50,outl=22))
P['0a'].update(look='cover')
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values():
    if q['s'] in('S33','S34'): q['sky']=0.
    if q['s'] in('S29','S31'): q['stars']=140
PANELS=P
if __name__=='__main__': print(' '.join(P))
