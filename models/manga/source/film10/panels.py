"""CRIME OF FASHION, chapter 10: pages, panels and cameras. A panel is a moment (t) of a storyboard shot (s) with its own camera: at/look/lens, or turns.cu() round a face, a hand or a thing. Page size and margins come from trim.py.
Staged by PANEL-GUIDE.md. Shrimp Detective is on the left and whoever he talks to is on the right; the storyboard has the street the other way round, shots.py turns it."""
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
def S():
    import shots as X; return X
WK=.125; FULLV=dict(edge='tlrb')
def only(*w,things=()): return T.only(*w,things=things)
def notail(bpy,R):
    for o in bpy.data.objects:
        if o.name.startswith('tail'): o.animation_data_clear(); o.hide_render=True
def shoeless(who,cut,hit,away,knee=.66,**k):
    """spaghetti from the knees up to `cut`: she asked for it not to be the shoes"""
    def fn(bpy,R):
        import melt as M,numpy as np; F=lambda p:np.minimum(M.below(cut)(p),M.above(knee)(p)); M.melt(R,[o for n,o in R.A[who].p.parts.items() if not n.startswith(('shaft','boot'))],F,hit,away,**{**dict(n=300,rad=.0155,k=21,fly=46,fl=(.4,1.0),fringe=34,cone=.55,floor=WK),**k})
    return fn
def fall(balls,rise=.45): return lambda bpy,R:__import__('melt').falling(R,balls,rise)
def aim(**k): return lambda:dict(hero=S().turned(dict(hero=S().SS(gun=dict(to=(S().KQ[0],S().KQ[1],1.55),hold=1,**k),face={'frown':[[0,.6]]}),cam={}))['hero'])
def also(**who):
    """people of the confrontation who are not in this shot: name=(maker, changes)"""
    def f(): X=S(); q={n:getattr(X,m)(**(c() if callable(c) else c)) for n,(m,c) in who.items()}; return {n:v for n,v in X.turned(dict(q,cam={})).items() if n in q}
    return f
SQ,KQ,JQ=(9.75,1.40),(11.35,1.35),(11.85,2.30)
# ------------------------------------------------------------------ 1. somebody is hurting people
full('00',p('0a','S24',1.,cam=cu('s',8,-5,1.55,52,up=-.10,roll=-3),fn=only('s',things=('scissors',)),solid=1,drop=('beam',),set=dict(stand=[dict(kind='scissors',at=(9.52,.36,1.50),roll=-1.45,big=1.05)])))
page('01',(.62,.70,[p('1a','S01',2.7,(12.9,-1.0,.55),(9.75,1.55,1.40),27,roll=6)],[]),(1,1,[p('1b','S01',2.7,(10.75,.35,.32),(9.55,1.40,.42),32,roll=-5)],[]),edge='tlr')
full('02',p('2a','S02',1.7,cam=cu('s',-18,-8,1.05,46,up=-.02,roll=4)))
full('03',p('3a','S03',2.2,(1.75,-1.05,1.60),(.50,.95,1.36),29,roll=3))
page('04',(.60,.66,[p('4a','S04',1.1,(1.08,-.42,.40),(1.49,.56,.175),44,roll=-5)],[]),(1,1,[p('4b','S03',2.6,cam=cu('a',8,-4,.62,40,up=.02,roll=4),set=dict(a=dict(face={'oo':[[0,.9]],'aa':[[0,0]],'frown':[[0,.4]]})))],[]))
page('05',(.44,.50,[p('5a','S05',.9,cam=cu('s',-14,-4,.72,38,up=.04,roll=-4))],[]),(1,1,[p('5b','S06',1.8,cam=cu('a',4,0,.56,40,up=.035,roll=4))],[]))
full('06',p('6a','S07',2.3,cam=cu('a',10,-3,.74,50,up=.05,roll=-5),ground='white'))
page('07',(.60,.54,[p('7a','S07',2.3,cam=cu('a',-26,-8,.80,36,up=.0,roll=5))],[]),(1,1,[p('7b','S05',.9,cam=cu('s',0,2,.52,46,up=.06),set=dict(hero=dict(face={'aa':[[0,0]],'shock':[[0,0]]})))],[]))
full('08',p('8a','S08',2.2,(11.55,-1.25,1.20),(12.08,2.05,1.02),56,roll=-3))
page('09',(.56,.50,[p('9a','S08',2.2,cam=cu('t',0,0,.50,52,up=.045,roll=-4))],[]),(1,1,[p('9b','S08',2.2,(12.15,.75,.62),(12.45,1.75,.42),34,roll=4)],[]))
full('10',p('10a','S09',1.7,(.62,-1.95,1.15),(1.44,.58,1.00),48,roll=3))
page('11',(.48,.54,[p('11a','S10',1.3,(1.00,-.62,.98),(1.45,.52,.94),38,roll=-5)],[]),(1,1,[p('11b','S10',1.3,cam=cu('o',4,0,.66,38,up=.02,roll=4))],[]))
page('12',(.40,.34,[p('12a','S05',.9,cam=cu('s',-22,-6,.80,36,up=.04,roll=-4),set=dict(hero=dict(face={'shock':[[0,0]]})))],[]),(1,1,[p('12b','S11',2.4,cam=cu('a',10,0,.60,52,up=.03),set=lambda:dict(a=dict(look=S()._at(-.25,-1.5,1.6)))),p('12c','S11',2.4,cam=cu('t',0,0,.55,52,up=.04)),p('12d','S11',2.4,cam=cu('o',-6,0,.66,52,up=.02),set=lambda:dict(o=dict(look=S()._at(.35,-1.5,1.6))))],[(.34,.32),(.68,.66)]))
full('13',p('13a','S11',2.4,(.05,-2.45,1.10),(.06,-.1,1.20),27,roll=-3,set=lambda:{w:dict(face={'smile':[[0,1.]],'shock':[[0,1.1]],'aa':[[0,.8]]}) for w in 'ato'}))
page('14',(.60,.54,[p('14a','S12',1.5,(.0,.20,.79*1.04+.34),(.0,.492,.79*1.04),46,roll=-4)],[]),(1,1,[p('14b','S05',.9,cam=cu('s',10,-4,.62,38,up=.05,roll=4),set=lambda:dict(hero=dict(look=S().at_(.6,.0,.8),face={'aa':[[0,0]],'shock':[[0,0]]})))],[]))
page('15',(.58,.52,[p('15a','S13',2.3,(.10,-.75,1.62),(.10,2.4,1.58),30,roll=-2)],[]),(1,1,[p('15b','S14',1.5,(.10,-.10,1.68),(-.08,1.5,1.66),32,roll=3)],[]))
# ------------------------------------------------------------------ 2. the trap
page('16',(.31,.27,[p('16a','S15',2.4,(11.16,1.10,.46),(11.34,1.92,.215),47,roll=-4,ground='red')],[]),(.66,.70,[p('16b','S15',2.4,(11.12,.95,1.22),(11.36,1.95,1.18),36,roll=4,ground='black')],[]),(1,1,[p('16c','S15',2.4,cam=cu('w',0,2,.72,40,up=.10,roll=-4),ground='red')],[]))
page('17',(.60,.54,[p('17a','S15',2.4,(11.45,-.75,1.05),(10.80,1.9,1.16),29,roll=-3)],[]),(1,1,[p('17b','S17',1.5,cam=cu('s',-24,-4,.78,40,up=.03,roll=4),set=lambda:dict(hero=dict(face={'aa':[[0,0]]},look=S()._at(11.35,2.,.4)))),p('17c','S17',1.5,cam=cu('s',-10,-2,.50,42,up=.06,roll=-3))],[(.48,.54)]))
full('18',p('18a','S18',1.9,(7.95,-1.75,1.42),(9.80,1.40,1.10),36,roll=3))
# ------------------------------------------------------------------ 3. the Fashion Police
page('19',(.36,.42,[p('19a','S18',1.9,cam=cu('s',16,-2,.80,36,up=.03,roll=-5),set=lambda:dict(hero=dict(look=S()._at(14.5,-1.,1.7),face={'shock':[[0,.6]]})))],[]),(1,1,[p('19b','S19',1.2,(12.0,-4.7,.90),(15.55,-1.45,1.10),29,roll=5)],[]))
page('20',(.62,.56,[p('20a','S20',1.,(12.75,.55,.30),(14.35,1.36,.46),37,roll=-5)],[]),(1,1,[p('20b','S23',.9,cam=cu('w',6,2,.80,36,up=.02,roll=4),set=dict(cam=dict(focus='w'),w=dict(face={'smile':[[0,.2]],'gape':[[0,.6]]})),drop=('k','j'))],[]))
full('21',p('21a','S21',1.1,(10.95,.95,.80),(14.0,1.52,1.14),44,roll=-4))
page('22',(.34,.28,[p('22a','S22',1.2,cam=cu('w',4,0,.95,33,up=-.02,roll=-4))],[]),(.70,.76,[p('22b','S23',.9,(12.85,-2.1,1.35),(12.72,1.6,1.18),32,roll=3)],[]),(1,1,[p('22c','S23',.9,cam=cu('w',2,8,.80,36,up=-.10,roll=-3),set=lambda:dict(cam=dict(focus='w'),w=dict(look=S()._at(12.85,1.8,1.0))),drop=('k','j'))],[]))
full('23',p('23a','S24',1.5,(9.95,-1.80,1.20),(9.32,.80,1.42),42,roll=-3,set=dict(hero=dict(at=(9.50,.85)))))
page('24',(.44,.50,[p('24a','S25',1.3,cam=cu('s',14,-4,.78,36,up=.03,roll=-4))],[]),(1,1,[p('24b','S26',1.8,cam=cu('k',-6,-6,1.10,34,up=-.06,roll=4))],[]))
page('25',(.66,.60,[p('25a','S27',2.3,(12.05,.10,1.46),(12.0,1.7,1.44),39,roll=-2)],[]),(1,1,[p('25b','S25',1.3,cam=cu('s',-4,0,.62,38,up=.05,roll=4))],[]))
page('26',(.52,.46,[p('26a','S29',2.1,(9.75,-.10,1.50),(11.05,1.35,1.42),30,roll=-4)],[]),(1,1,[p('26b','S29',2.1,(10.45,-1.05,1.42),(10.45,1.4,1.38),36,roll=3,set=also(hero=('SS',{})))],[]))
page('27',(.38,.44,[p('27a','S30',1.5,cam=cu('j',2,0,.72,36,up=.03,roll=-4))],[]),(.72,.66,[p('27b','S31',1.,cam=cu('s',4,0,.75,46,up=-.60,roll=3),set=dict(hero=dict(hands=lambda t,a:{})),fn=notail)],[]),(1,1,[p('27c','S31',1.,cam=cu('s',12,-2,.74,36,up=.02,roll=-3))],[]))
page('28',(.58,.52,[p('28a','S32',1.6,(.0,-1.50,1.43),(.012,-1.0,1.395),44,roll=-3)],[]),(1,1,[p('28b','S29',2.1,cam=cu('k',-10,-4,.66,36,up=.02,roll=4),set=dict(k=dict(face={'gape':[[0,.9]],'aa':[[0,.5]]})))],[]))
page('29',(.34,.40,[p('29a','S26',1.8,cam=cu('k',6,-4,.62,36,up=.03,roll=-4),set=dict(k=dict(face={'frown':[[0,.8]]})))],[]),(1,1,[p('29b','S33',1.9,(9.55,-1.35,1.35),(9.35,1.3,1.10),36,roll=3,set=lambda:dict(hero=dict(hands=S().hands(R=S().H([.52,.18,.10],(.7,.5,.1),(0,-.1,-1),56,pole=(1,-.3,-.5))))))],[]))
def shed(at,look,lens,coats,H,n,hold,R=None,L=None,yaw=0,roll=0):
    """another coat comes off: hold is a list of (place, turn) of the coats in his hands, H and n the size of the heap behind him"""
    def f(): X=S(); h={k:X.H(*a[:3],a[3],pole=a[4]) for k,a in(('R',R),('L',L)) if a}; return dict(hero=dict(hands=X.hands(**h),**(dict(yaw=yaw) if yaw else {})),stand=[dict(kind='coat',at=p,yaw=y) for p,y in hold],coats=coats,coatk=dict(H=H,R=H*.75,n=n))
    return dict(at=at,look=look,lens=lens,roll=roll,set=f)
OUT=([.52,.18,.10],(.7,.5,.1),(0,-.1,-1),56,(1,-.3,-.5)); FAR=([.50,.16,.42],(.8,.4,.5),(0,-.1,-1),30,(1,-.3,-.5)); TOP=([.20,.14,.62],(.1,.2,1),(0,1,0),40,(1,-.1,-.4))
page('30',(.24,.28,[p('30a','S26',1.8,cam=cu('k',-12,-6,.74,34,up=.02,roll=4),set=dict(k=dict(face={'frown':[[0,.6]],'aa':[[0,.4]]})))],[]),(.64,.62,[p('30b','S33',1.9,**shed((9.35,-1.05,1.30),(9.38,1.3,1.18),32,(8.35,2.25,WK),.40,14,[((9.18,1.05,1.46),.1)],R=OUT,roll=-3)),p('30c','S33',1.9,**shed((9.55,-1.15,1.05),(9.45,1.3,1.32),32,(8.45,2.25,WK),.75,34,[((8.95,1.15,2.02),.5)],R=FAR,roll=4))],[(.50,.47)]),(1,1,[p('30d','S33',1.9,**shed((9.75,-1.10,1.35),(9.60,1.3,1.32),31,(8.55,2.25,WK),1.10,60,[((9.74,1.08,2.16),0.)],R=TOP,L=TOP,yaw=8,roll=-4)),p('30e','S33',1.9,**shed((9.75,-1.35,1.25),(9.70,1.3,1.14),31,(8.45,2.30,WK),2.0,130,[((9.18,1.05,1.46),.1),((10.32,1.05,1.46),-.1)],R=OUT,L=OUT,yaw=4,roll=3))],[(.52,.50)]))
page('31',(.40,.46,[p('31a','S34',2.5,(10.75,-.35,1.60),(11.95,1.55,1.62),30,roll=-4)],[]),(1,1,[p('31b','S34',2.5,(9.30,-1.65,.95),(8.80,1.6,1.22),30,roll=3,set=dict(coats=(8.05,2.15,WK),coatk=dict(H=2.15,R=1.45,n=150)))],[]))
page('32',(.52,.58,[p('32a','S35',2.,(10.15,-.85,1.05),(11.25,1.35,1.92),30,roll=5)],[]),(1,1,[p('32b','S35',2.,(10.42,-.25,1.50),(9.80,1.35,1.56),30,roll=-4)],[]))
page('33',(.58,.52,[p('33a','S35',2.,(10.52,-1.75,1.10),(10.50,1.4,1.38),31,roll=-3)],[]),(1,1,[p('33b','S36',2.3,cam=cu('j',-6,-2,.80,34,up=-.02,roll=4))],[]))
# ------------------------------------------------------------------ 4. the fashion update
page('34',(.48,.42,[p('34a','S36',2.3,(11.84,1.16,1.64),(11.95,1.72,1.62),44,roll=-5)],[]),(.72,.76,[p('34b','S25',1.3,cam=cu('s',6,2,.56,42,up=.06,roll=3),set=dict(hero=dict(face={'aa':[[0,0]],'frown':[[0,-.2]],'shock':[[0,.7]]})))],[]),(1,1,[p('34c','S37',1.1,cam=cu('k',-4,0,.70,34,up=.03,roll=-3))],[]))
page('35',(.50,.56,[p('35a','S38',2.4,(9.95,.35,1.52),(11.48,1.72,1.40),31,roll=-3)],[]),(1,1,[p('35b','S38',2.4,cam=cu('k',-4,14,.62,38,up=-.20,roll=5)),p('35c','S38',2.4,cam=cu('j',4,4,.66,42,up=.02,roll=-4))],[(.50,.45)]))
page('36',(.40,.34,[p('36a','S39',1.4,at=(11.05,.40,1.58),look=(9.88,1.36,1.57),lens=33,roll=-4)],[]),(.68,.74,[p('36b','S40',2.,cam=cu('k',-14,-8,.86,34,up=.0,roll=4))],[]),(1,1,[p('36c','S40',2.,cam=cu('k',0,0,.46,38,up=.04,roll=-3))],[]))
HANDS=dict(hands=lambda t,a:{})
page('37',(.40,.46,[p('37a','S39',.44,(10.45,-1.45,1.10),(10.45,1.4,1.36),30,roll=-5,bang=1,set=lambda:{**aim(shots=[.40])(),**also(k=('KK',lambda:dict(face={'blink':[[0,1.]]},hands=S().hands())),j=('JJ',dict(face={'shock':[[0,1.]]})))()})],[]),(1,1,[p('37b','S40',2.,(10.75,-1.25,.95),(11.45,1.4,.98),31,roll=4,ground='red',fn=shoeless('k',1.38,(11.20,1.28,1.42),(.85,.40,.15)))],[]),**FULLV)
page('38',(.60,.54,[p('38a','S38',2.4,(11.20,-.70,1.02),(11.95,2.30,1.10),31,roll=-4,ground='white',fn=seq(T.hidden('k'),shoeless('j',1.38,(11.70,2.22,1.42),(.85,.40,.15))))],[]),(1,1,[p('38b','S41',1.6,(11.40,-.75,.55),(11.52,1.75,.80),34,ground='black',nofg=('s',),fgr=('eboot',),fn=fall([(11.38,1.6,.95,.085),(11.70,1.65,1.22,.09)]))],[]),**FULLV)
full('39',p('39a','S41',2.6,(11.75,-.75,.42),(11.35,1.5,1.02),31,roll=-3,set=lambda:dict(hero=dict(at=(10.62,1.95),yaw=40,look=S()._at(11.3,.95,.3),gun=dict(down=1.)))))
full('40',p('40a','S42',1.5,(15.05,-.62,.28),(13.62,1.20,.96),38,roll=4))
P['0a'].update(look='cover')
for i in('37b','38a'): P[i]['lw']=.62      # hundreds of strands: thin lines, or they go black
for i,v in dict(zip(('13a','12b'),(8,14))).items(): P[i]['tear']=v
CAPT=dict(face={'Skin':.32},fcut=(.05,.90))      # her face is drawn by its form: dark skin, two tones and light
for i in('24b','28b','29a','30a','32a','34c','35b','36b','36c'): P[i].update(CAPT)
for i in('9a','12c'): P[i].update(face={'Skin' if i=='9a' else 'Skin.001':.32},fcut=(.05,.90))
for i,v in(('3a',.7),('4a',0.),('13a',.6)): P[i]['socks']=v      # not his mouth
for q in P.values(): q.setdefault('fig',12)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
