"""ROOT CAUSE, chapter 8: pages, panels and cameras. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face, a hand or a thing. Page size and margins come from trim.py.
Staged by PANEL-GUIDE.md. In the street Shrimp is on the left and the burglar on the right; on the hill he is on the left and the tree on the right."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,fn=None,cam=None,**k):
    """cam: a turns.cu(...), run before fn"""
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,cam=c,fn=seq(*[f for f in(T.tidy,cam,fn,T.mow) if f]),**k); return id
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
def cover(bpy,R): T.only('treeroot','visage')(bpy,R)      # him, her, and nothing else
def notail(bpy,R):
    for o in bpy.data.objects:
        if o.name.startswith('tail'): o.animation_data_clear(); o.hide_render=True
def mime():      # the one he shot in chapter 7, at work on his wall
    import shots as S
    H=S.H; h=S.hands(R=H([.24,.36,.12],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)),L=H([.24,.36,-.06],(0,.12,1),(0,1,0),6,pole=(1,-.2,-.6)))
    return dict(cam=dict(focus=(12.,2.1,1.5)),q=S.ST(S.UP,-20,look=S.at_(11.2,-1.,1.62),hands=h,face={},blinks=[]))
def held(k): return dict(hold=dict(ripe=k))
def tface(**k): return dict(visage={a:(lambda t,v=v:v) for a,v in k.items()})
# ------------------------------------------------------------------ 1. exactly where chapter 7 left him
full('00',p('0a','S47',1.0,(-.95,-9.0,.75),(-.66,-4.6,1.95),44,fn=lambda b,R:(cover(b,R),notail(b,R)),solid=1,roll=-3))
page('01',(.60,.70,[p('1a','S01',1.6,(-.75,-3.3,.45),(.12,1.9,1.95),22,roll=-8)],[]),(1,1,[p('1b','S03',.6,cam=cu('s',-16,-4,1.25,25,up=-.06,roll=7),set=dict(hero=dict(gun=dict(to=(-.35,2.,1.45),hold=1))))],[]),bg='black',edge='tlr')
page('02',(.56,.48,[p('2a','S02',1.0,(.45,-.65,1.15),(1.02,-2.1,1.62),23,roll=7)],[]),(1,1,[p('2b','S02',2.55,cam=cu('j',-12,-6,.70,34,up=.05,roll=-7))],[]))
page('03',(.18,.24,[p('3a','S03',1.6,cam=cu('s',8,0,.60,58,up=.09,roll=5))],[]),(1,1,[p('3b','S03',3.6,cam=cu('s',4,-14,1.05,24,up=.02,roll=-8))],[]),edge='tlrb')
page('04',(.38,.46,[p('4a','S04',1.3,cam=cu('k',14,-4,.72,30,up=.05,roll=-6))],[]),(1,1,[p('4b','S04',3.9,(.10,-.55,.62),(1.02,-2.05,1.42),25,roll=7)],[]))
page('05',(.62,.54,[p('5a','S05',.75,(.55,-4.0,.62),(-.92,-1.95,.92),27,roll=-6)],[]),(1,1,[p('5b','S05',1.95,cam=cu('s',-14,0,.72,36,up=.05,roll=6))],[]))
page('06',(.52,.60,[p('6a','S06',1.5,(-.76,-1.72,1.78),(-.735,-1.455,1.33),58,roll=-5,flat={'Skin':.34})],[]),(1,1,[p('6b','S07',.55,cam=cu('k',-10,-4,.92,28,up=-.02,roll=6),set=dict(limp=dict(droop=lambda t:.85)))],[]))
page('07',(.42,.36,[p('7a','S07',1.75,(-.75,-1.45,1.40),(.42,-1.66,1.50),33,roll=-8)],[]),(.70,.74,[p('7b','S07',3.3,cam=cu(('k','Right'),14,4,.62,34,up=-.03,roll=5))],[]),(1,1,[p('7c','S35',.5,cam=cu('n',0,-8,.80,28,up=.02,roll=-7))],[]))
# ------------------------------------------------------------------ 2. the street, without bullets
page('08',(.66,.58,[p('8a','S08',2.2,(12.6,-1.15,.45),(10.15,2.1,1.42),22,roll=8)],[]),(1,1,[p('8b','S08',1.25,cam=cu('c',0,-2,.82,34,up=-.02,roll=-6))],[]),edge='tlrb')
page('09',(.46,.52,[p('9a','S09',.55,(11.75,-.55,.95),(12.05,2.1,1.18),27,roll=-7,nofg=(),fn=T.hidden('s'),hide=('revolver',))],[]),(1,1,[p('9b','S09',2.3,(11.15,-1.55,1.05),(11.15,1.75,1.28),25,roll=5)],[]))
page('10',(.52,.44,[p('10a','S10',.8,(11.42,1.86,1.42),(10.45,1.36,1.55),22,roll=-8)],[]),(1,1,[p('10b','S11',.4,cam=cu('g',4,-2,.62,40,up=.04,roll=6)),p('10c','S11',1.3,cam=cu('g',-10,-2,1.35,26,up=-.22,roll=-5))],[(.46,.54)]))
page('11',(.30,.36,[p('11a','S11',2.7,cam=cu('g',-14,-2,.70,34,up=.04,roll=6))],[]),(.52,.46,[p('11b','S12',.9,cam=cu('s',10,0,.62,46,up=.07,roll=-5))],[]),(.80,.76,[p('11c','S13',1.1,(11.2,-4.2,2.3),(11.15,1.7,1.15),33,roll=0)],[]),(1,1,[p('11d','S13',2.6,cam=cu('g',-6,-2,.66,36,up=.04,roll=5))],[]))
page('12',(.32,.38,[p('12a','S13',4.5,(11.6,-2.2,1.3),(12.1,2.1,1.25),22,roll=-6)],[]),(1,1,[p('12b','S14',1.55,cam=cu('g',-6,-12,.80,26,up=.02,roll=9))],[]),edge='tlrb')
full('13',p('13a','S15',3.6,(15.25,-1.1,.62),(13.55,1.3,1.50),29,roll=-7))
# ------------------------------------------------------------------ 3. the woods
full('14',p('14a','S16',3.2,(.95,-4.7,.55),(-.25,.5,2.05),36,roll=6))
page('15',(.44,.38,[p('15a','S17',1.6,(.35,-2.6,1.25),(1.02,.1,1.62),27,fn=notail,roll=-7)],[]),(.64,.70,[p('15b','S17',1.6,(1.35,-1.5,1.30),(1.55,.55,2.05),30,roll=4,fn=T.hidden('s'),hide=('revolver',))],[]),(1,1,[p('15c','S18',1.0,(-1.5,-2.5,1.35),(-.86,.0,1.60),29,roll=7)],[]))
page('16',(.62,.70,[p('16a','S19',1.6,(.95,-2.75,.55),(.25,-.35,1.02),25,roll=-6)],[]),(1,1,[p('16b','S19',1.6,(.62,-1.95,.62),(.62,-.62,.33),40,roll=0,fn=T.hidden('s'))],[]))
page('17',(.60,.52,[p('17a','S20',2.0,(10.3,1.385,1.68),(10.3,1.735,1.44),36,roll=-4)],[]),(1,1,[p('17b','S21',.1,(3.2,-4.2,3.3),(.7,.2,1.35),26,roll=7)],[]))
page('18',(.40,.48,[p('18a','S21',1.0,cam=cu('s',-6,-4,.66,36,up=.06,roll=6))],[]),(1,1,[p('18b','S21',3.4,cam=cu('s',10,0,.72,27,up=.05,roll=-8))],[]),edge='tlrb')
full('19',p('19a','S22',4.4,(-.45,-8.3,1.0),(-.34,-1,2.95),36,roll=3))
# ------------------------------------------------------------------ 4. the bullet tree
page('20',(.60,.52,[p('20a','S23',2.0,cam=cu('@visage',4,-8,1.35,28,up=.02,roll=-6))],[]),(1,1,[p('20b','S24',1.1,cam=cu('s',-22,-2,.72,34,up=.05,roll=6))],[]))
page('21',(.32,.38,[p('21a','S25',1.5,(5.50,-10.3,3.95),(5.52,-9,4.17),34,roll=-4)],[]),(1,1,[p('21b','S25',3.58,(5.80,-9.95,3.85),(5.80,-9.,3.90),62,ground='black',fgx=('fd','twig'),roll=0),p('21c','S28',2.9,(-1.3,-4.1,1.55),(.05,-.1,2.95),29,roll=5)],[(.40,.34)]))
page('22',(.36,.30,[p('22a','S44',1.6,(-1.30,-3.05,2.66),(-2.02,-2.36,2.52),34,roll=-5,set=dict(hold=dict(ripe=False,L=.13)))],[]),(.60,.66,[p('22b','S26',.6,(-.6,-5.0,1.7),(-1.72,-2.4,2.66),44,roll=7)],[]),(1,1,[p('22c','S26',1.25,cam=cu('gun',62,4,.34,34,up=-.01,roll=-6),set=dict(plop=dict(L=.13,stick=.9))),p('22d','S26',2.5,cam=cu('@held',20,22,.42,40,up=.02),set=dict(plop=dict(L=.13)),ground='white',fgx=('held',),nofg=('s',))],[(.56,.48)]))
page('23',(.32,.38,[p('23a','S27',1.4,cam=cu('s',-16,-8,.62,36,up=.06,roll=-6))],[]),(.66,.60,[p('23b','S28',.8,cam=cu('@visage',-10,-4,1.25,26,up=.02,roll=6))],[]),(1,1,[p('23c','S28',2.5,cam=cu('@visage',14,-20,1.15,32,up=.02,roll=-5))],[]))
page('24',(.58,.52,[p('24a','S29',1.0,(1.2,-6.3,2.9),(1.75,-1.1,1.95),27,roll=-6)],[]),(1,1,[p('24b','S29',3.4,cam=cu('@visage',6,-6,1.5,29,up=.06,roll=7,side=-.24))],[]))
# ------------------------------------------------------------------ 5. down
full('25',p('25a','S30',4.7,(.75,-14.,-2.45),(.75,0,-2.45),70))
page('26',(.30,.36,[p('26a','S31',.75,cam=cu('s',10,16,.95,30,up=.16,roll=-6))],[]),(.64,.58,[p('26b','S31',1.75,cam=cu('s',-16,-4,.80,30,up=.03,roll=6))],[]),(1,1,[p('26c','S23',1.2,cam=cu('@visage',0,-14,1.35,27,up=.05,roll=-8),set=tface(gape=.95,brow=.9,lid=.12))],[]))
full('27',p('27a','S32',2.0,(-4.3,-10.4,3.6),(-.35,-.8,2.3),25,roll=-4))
page('28',(.28,.23,[p('28a','S45',.6,cam=cu('@visage',-8,-2,1.3,38,up=.05,roll=5),set=dict(visage=dict(look=lambda t:(24,-6),lid=lambda t:.35,brow=lambda t:-.3)))],[]),(1,1,[p('28b','S33',2.42,(-.80,-1.55,.45),(-1.17,-4.62,1.25),25,roll=-6,set=dict(drops=dict(v=13.,n=260,k=2.)))],[]))
page('29',(.62,.56,[p('29a','S34',.5,(-3.15,-7.9,1.25),(-3.5,-5.05,1.48),29,roll=-5)],[]),(1,1,[p('29b','S34',2.1,(-3.62,-6.55,1.12),(-3.55,-5.05,1.14),38,roll=6,drop=('dust',)),p('29c','S35',.5,cam=cu('n',8,-10,.78,34,up=.03,roll=-9))],[(.56,.48)]))
page('30',(.34,.28,[p('30a','S32',1.27,(-4.6,-6.6,1.35),(-1.9,-2.2,.60),27,roll=-7,fn=T.hidden('s'),hide=('lantern',))],[]),(.62,.68,[p('30b','S39',.6,(-1.2,-4.9,3.4),(-.7,-1.2,-2.6),27,roll=5,fn=T.hidden('s'))],[]),(1,1,[p('30c','S25',.6,(5.65,-10.1,3.80),(5.65,-9,4.10),30,roll=-6)],[]))
full('31',p('31a','S36',6.7,cam=cu('s',4,-12,.95,33,up=-.08,roll=-6),ground='red',lw=1.05))
page('32',(.52,.60,[p('32a','S37',1.2,(1.5,-7.6,1.0),(-1.0,-3.4,1.55),23,roll=-5)],[]),(1,1,[p('32b','S28',.8,cam=cu('@visage',-12,0,1.1,30,up=.02,roll=6)),p('32c','S37',5.6,cam=cu('s',-20,-4,.66,32,up=.06,roll=-6))],[(.52,.46)]))
page('33',(.28,.34,[p('33a','S38',.9,cam=cu('s',-10,2,.80,32,up=.06,roll=5))],[]),(.56,.50,[p('33b','S38',1.98,cam=cu('s',0,0,.56,52,up=.085,roll=-6))],[]),(1,1,[p('33c','S38',3.4,cam=cu('s',12,-12,.74,27,up=.03,roll=7))],[]))
page('34',(.42,.36,[p('34a','S39',2.9,(-.75,-1.9,4.0),(-1.15,-4.3,.95),29,roll=-7)],[]),(.66,.72,[p('34b','S40',1.5,cam=cu('s',-6,-2,.62,40,up=.07,roll=5))],[]),(1,1,[p('34c','S11',1.0,cam=cu('q',2,-2,1.55,27,up=-.16,roll=0),drop=('g','sack','vo'),set=mime)],[]))
full('35',p('35a','S40',6.2,cam=cu('s',-22,0,.54,33,up=.045,roll=6),set=dict(tear=dict(k=1.8))))
page('36',(.36,.30,[p('36a','S40',7.33,cam=cu('@runner_tear',-30,0,.42,34,up=.03),set=dict(tear=dict(k=2.)),ground='black',fgx=('runner_tear',),nofg=('s',),fn=T.only('runner_tear'))],[]),(.64,.70,[p('36b','S41',.86,(.02,-1.80,.22),(.02,-1.42,.085),34,roll=-6)],[]),(1,1,[p('36c','S42',1.6,(5.46,-10.0,3.92),(5.50,-9,4.13),34,roll=5)],[]))
# ------------------------------------------------------------------ 6. one
page('37',(.46,.38,[p('37a','S43',.80,(-1.25,-3.35,2.35),(-2.02,-2.25,2.80),33,roll=-7,set=dict(hold=dict(L=.13)))],[]),(1,1,[p('37b','S43',2.2,(-1.35,-2.95,2.95),(-2.02,-2.30,2.50),28,roll=6)],[]))
page('38',(.40,.46,[p('38a','S44',1.6,(-1.38,-2.98,2.62),(-2.08,-2.26,2.60),32,roll=-6)],[]),(.66,.60,[p('38b','S45',.62,cam=cu('@visage',0,0,1.0,40,up=.06,roll=4))],[]),(1,1,[p('38c','S45',1.75,cam=cu('@visage',12,-10,1.1,30,up=.0,roll=-6))],[]))
page('39',(.27,.33,[p('39a','S46',.44,(9.72,1.98,1.70),(10.215,1.665,1.385),52,roll=-5)],[]),(.62,.56,[p('39b','S47',1.0,(-.70,-8.3,1.0),(-.55,-3.5,2.55),26,fn=notail,roll=6)],[]),(1,1,[p('39c','S47',3.9,cam=cu('s',-14,-10,.72,28,up=.04,roll=-7))],[]))
# ------------------------------------------------------------------ 7. one night
page('40',(.30,.36,[p('40a','S49',.42,(1.5,-4,4.2),(6.5,50,2.0),40,roll=-6)],[]),(.56,.50,[p('40b','S50',.5,cam=cu('s',0,0,.56,52,up=.085,roll=5))],[]),(1,1,[p('40c','S51',.95,cam=cu('s',-8,-8,1.15,34,up=.0,roll=-8))],[]))
full('41',p('41a','S48',3.0,(-.75,-12.6,.85),(-.45,20,4.2),31,roll=5,set=dict(hero=dict(yaw=146),hatoff=2.5,blow=(.15,-.4,1.1))))
P['0a'].update(look='cover')
for id in('9b','11c','12a'): P[id].setdefault('set',{}).update(world=dict(clear=[14.9,13,12.8,13.2]))
for q in P.values(): q.setdefault('fig',12)      # people and things keep their clean tones further off than indoors
P['16b'].update(near=1.6)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
