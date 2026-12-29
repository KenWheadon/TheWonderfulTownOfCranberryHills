"""BENCH WARRANT, chapter 12: pages, panels and cameras. There is no film: every panel brings its own scene from shots.py and court12.py. Staged by ../../PANEL-GUIDE.md.
Shrimp Detective is on the left in every encounter, the benches and the judge on the right. The benches go in the order 1 2 3 (window side), 4 5, then the judge's: six shots."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
class Lazy:      # shots.py needs Blender; the inker and the page maker do not
    def __getattr__(s,n): import shots; return getattr(shots,n)
s=Lazy()
def p(id,who=None,at=None,look=None,lens=None,cam=None,fn=None,t=.5,place='court',W={},light=(),**k):
    """who: a function that gives the people. W: the room, gone=(1,2) for benches that are spaghetti ('j' the judge's), list=1 or 0, ex='ABCD', tables, jury, stand"""
    import sys
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=id,t=t,cam=c,fn=seq(*[f for f in(cam,fn) if f]),set=who or (lambda:{}),**k)
    if 'film' in sys.modules: import shots; shots.SHOTS.append(dict(id=id,s=1.5,set=place,world=W,fill=list(light),cam=dict(at=(0,-3,1.5),look=(0,0,1.4),lens=30,fstop=8,focus=(0,0,1.4))))
    return id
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
def only(*who,things=()):
    def fn(bpy,R):
        k={o.name for w in who for o in R.A[w].p.parts.values()}
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in k and not T.root(o).name.startswith(tuple(things) or ('~',)): o.animation_data_clear(); o.hide_render=True
    return fn
def turning(what,at,hit,right=True,n=520,seed=1,**k):
    """half bench, half spaghetti. at: where along x the noodles have got to"""
    def fn(bpy,R):
        import melt as M,numpy as np; h=np.array(hit,float)
        M.melt(R,R.THING[what],lambda q:at-np.linalg.norm((q-h)*np.array([1,1,.8]),axis=-1)+.05*M.wave(q,.4),hit,(-.8,-.2,.35),n=n,k=30,step=.034,rad=.0125,fly=k.get('fly',90),fl=k.get('fl',(.35,1.0)),fringe=80,cone=.75,seed=seed,lid=9.)
    return fn
def sag(what,cut,n=620,seed=2):
    """all of it is noodles, on the way down"""
    def fn(bpy,R): import melt as M; O=R.THING[what]; M.melt(R,O,lambda q:q[...,2]*0+1.,(0,0,0),(0,0,1),n=n,k=30,step=.034,rad=.0125,fly=0,fringe=0,seed=seed)
    return fn
def fall(balls,rise=.45): return lambda bpy,R:__import__('melt').falling(R,balls,rise)
E=dict(edge='tlrb')
b1=(-2.05,-2.55); b2=(-2.05,-3.45); b3=(-2.05,-4.35)
NT=dict(tables=0,ex='')
# the camera for him and a bench: from the judge's side, by the windows
def duel(i,dx=0.,dz=0.): y=(-2.55,-3.45,-4.35)[i-1]; return dict(at=(-2.75+dx,y+4.0,1.25+dz),look=(-.90,y+.45,.86))
# ------------------------------------------------------------------ 1. the office
full('00',p('0a',lambda:dict(hero=s.S((-2.05,-2.46),180,(-1.4,1.,1.4),z=.46,gun=dict(to=(1.6,-1.2,1.55),up=-1,down=9),face=s.f(frown=.4))),at=(-1.55,-.35,.72),look=(-1.90,-2.46,1.50),lens=41,W=NT,fn=only('s',things=('pew1','revolver')),solid=1,fgr=('pew1',)))
OF=dict(place='office',W=dict(door=(-9,1.),lamp=0,fern=0,phone=0))
def door(**k): return dict(hero=s.S((-1.4,-.5),130,(.95,-2.,1.6)),k=s.cop((.42,-1.55),215,(-1.4,-.5,1.6)),j=s.cop((1.0,-1.85),215,(-1.4,-.5,1.6)),**k)
def officers(**k): return dict(k=s.cop((.72,-2.05),180,(.9,2.,1.6)),j=s.cop((1.20,-2.10),180,(.9,2.,1.6)),**k)
def held(**k): d=officers(warrant=dict(who='k',hand='Right',off=(0,.04,.06),turn=3.14)); d['k'].update(hands=s.hands(R=s.H([.02,.36,.02],(.0,.5,1),(0,-1,0),30)),**k); return d
page('01',(.60,.52,[p('1a',door,at=(-1.6,1.4,1.75),look=(-.35,-1.45,1.28),flip=1,lens=25,roll=4,hide=('tail',),**OF)],[]),(1,1,[p('1b',held,at=(.72,-.75,1.50),look=(.90,-2.05,1.52),lens=30,roll=-4,**OF)],[]),**E)
page('02',(.64,.58,[p('2a',lambda:dict(warrant=dict(at=(0,.10,1.5),turn=0,tilt=0)),at=(.03,-.42,1.51),look=(0,.10,1.50),lens=50,roll=-5,place='office',W=dict(lamp=0,fern=0,phone=0))],[]),(1,1,[p('2b',lambda:dict(hero=s.S((-.35,-.55),150,(.95,-2.6,1.6))),cam=cu('s',-14,-4,.60,40,up=.07,roll=5),**OF)],[]))
page('03',(.32,.38,[p('3a',lambda:dict(k=s.cop((.72,-2.05),165,(1.2,-2.0,1.6)),j=s.cop((1.20,-2.10),195,(.72,-1.95,1.6))),at=(.92,-.80,1.52),look=(.95,-2.05,1.56),lens=30,**OF)],[]),(1,1,[p('3b',lambda:dict(hero=s.S((.0,-.9),0,(.25,-3.,1.5),hands=s.hands(R=s.H([.14,.36,-.20],(.0,.5,1),(0,-1,0),30)),face=s.f(frown=.6)),warrant=dict(who='s',hand='Right',off=(0,-.05,-.02),turn=0)),at=(.32,-2.2,1.05),look=(-.05,-.9,1.42),lens=32,roll=-6,place='office',W=dict(lamp=0,fern=0),hide=('tail',))],[]),**E)
# ------------------------------------------------------------------ 2. Pasta Court
def crowd(**k): return {**dict(hero=s.S((-.42,-1.05),180),D=s.D(),J=s.J(),P=s.PR((1.25,-1.05),180,look=s.at_(*s.JF)),W=s.W()),**k}
full('04',p('4a',lambda:dict({a:b for a,b in crowd().items() if a!='W'},k=s.cop((.50,1.35),14,(0,-3,1.5))),at=(.22,-4.5,1.0),look=(.0,3.4,1.86),lens=33))
page('05',(.30,.36,[p('5a',lambda:dict(J=s.J(face=s.f(frown=.3))),cam=cu('J',14,-8,1.15,38,up=.03))],[]),(.76,.70,[p('5b',lambda:crowd(W=s.W((.25,-4.75))),at=(.42,4.9,2.65),look=(-.02,-2.2,.70),lens=28,roll=4)],[]),(1,1,[p('5c',lambda:dict(hero=s.S((-.42,-1.05),180,face=s.f(frown=.5))),cam=cu('s',-8,3,.52,62,up=.085))],[]))
page('06',(.46,.52,[p('6a',lambda:dict(J=s.J(face=s.f(frown=.6),look=s.at_(-.4,-1.,1.4))),cam=cu('J',26,-10,1.0,34,up=.05,roll=5))],[]),(1,1,[p('6b',lambda:dict(hero=s.S((-.55,-1.0),180),D=s.D()),at=(-1.05,1.35,1.42),look=(-1.10,-1.0,1.12),lens=33,roll=-4)],[]))
def show(c,at=(.62,1.95),**k): x,y={'A':.95,'B':1.55,'C':2.15,'D':2.75}[c],1.85; return dict(P=s.PR((x-.62,1.80),6,look=s.at_(x+.0,-1,1.45),hands=s.hands(L=s.H([.40,.24,.0],(1,.5,.1),(0,.5,1),8,pole=(.3,-.6,-.8))),**k))
page('07',(.42,.36,[p('7a',lambda:show('A',face=s.f(frown=.4)),at=(.72,.05,1.38),look=(.72,1.85,1.16),lens=30,roll=3)],[]),(.70,.74,[p('7b',at=(1.45,.95,1.30),look=(1.55,1.85,.93),lens=38,roll=-4)],[]),(1,1,[p('7c',at=(2.30,.95,1.30),look=(2.15,1.85,1.06),lens=33,roll=4)],[]))
page('08',(.42,.48,[p('8a',at=(2.62,.98,1.22),look=(2.75,1.85,.95),lens=36,roll=-4)],[]),(.70,.64,[p('8b',lambda:dict(hero=s.S(look=(-2.5,2.,2.6),face=s.f(shock=.3))),cam=cu('s',-34,-2,.86,36,up=.05),W=NT),p('8c',lambda:show('D',face=s.f(smile=.4,frown=.4)),at=(2.35,.10,1.40),look=(2.36,1.85,1.22),lens=36)],[(.46,.54)]),(1,1,[p('8d',at=(1.35,1.9,1.45),look=(4.1,.75,.85),lens=26,roll=-3,W=dict(ex=''))],[]))
PEEK=lambda x,z=0.:lambda:dict(J=s.J('up',root=lambda t:(x,0,z),floor=False,plant=False,look=s.at_(-.4,-1.,1.5),face=s.f(shock=.2)))      # he looks round the edge of the list
LU=lambda **k:dict(J=s.J('up',**k))
page('09',(.44,.38,[p('9a',PEEK(0.,.30),at=(.55,1.55,1.40),look=(.0,3.9,1.75),lens=34,roll=-4,W=dict(list=.62,ex=''))],[]),(.70,.76,[p('9b',lambda:dict(hero=s.S((.10,-1.30),-20,(-2.05,-2.6,.9),face=s.f(shock=.8))),cam=cu('s',-34,-2,.80,36,up=.05,roll=5),W=NT)],[]),(1,1,[p('9c',at=(-1.65,-.15,1.05),look=(-2.05,-2.55,.62),lens=31,W=NT)],[]))
# ------------------------------------------------------------------ 3. the first bench
page('10',(.30,.36,[p('10a',lambda:dict(hero=s.shoots(1,face=s.f(frown=.9),gun=None)),cam=cu('s',-14,2,.50,62,up=.085,roll=-4),W=NT)],[]),(.70,.62,[p('10b',at=(-1.55,-1.32,.10),look=(-2.12,-2.75,.92),lens=19,roll=9,W=NT)],[]),(1,1,[p('10c',lambda:dict(hero=s.S((.1,-1.3),-60,(-2.05,-2.55,.8),hands=s.hands(R=s.H([.23,.12,-.42],(.0,.25,-1),(.9,.1,0),30)),gun=dict(to=(-2.,-3.,0),up=9))),cam=cu(('s','Right'),-52,4,.70,38,up=.06,roll=-6),W=NT)],[]))
def duel(i,**k): x,y=(-2.05,(-2.55,-3.45,-4.35)[i-1]); return dict(who=lambda:dict(hero=s.shoots(i,face=s.f(frown=.8))),t=.58,at=(-2.55,y+3.15,1.18),look=(-.95,y+.45,1.0),lens=29,**k)
def halfway(i,**k): x,y=(-2.05,(-2.55,-3.45,-4.35)[i-1]); return dict(at=(x+.15,y+2.75,1.30),look=(x+.10,y,.56),lens=30,ground='red',fgr=(f'pew{i}',),fn=turning(f'pew{i}',1.18,(x+.75,y+.22,.62)),**k)
page('11',(.52,.44,[p('11a',**duel(1,W=NT,bang=1,roll=-5))],[]),(1,1,[p('11b',**halfway(1,W=NT,roll=4))],[]),**E)
page('12',(.40,.46,[p('12a',at=(-1.9,.10,1.15),look=(-2.0,-2.55,.62),lens=34,ground='white',W=NT,fn=sag('pew1',.5))],[]),(.72,.66,[p('12b',at=(-1.9,-.15,1.0),look=(-2.05,-2.55,.42),lens=34,ground='black',W=dict(NT,gone=(1,)),fn=fall([(-2.6,-2.5,.95,.10),(-1.5,-2.5,1.20,.105),(-2.0,-2.5,1.5,.10)]))],[]),(1,1,[p('12c',lambda:dict(hero=s.shoots(1,face=s.f(frown=.3),gun=None)),cam=cu('s',-32,-5,.78,36,up=.04,roll=-5),W=dict(NT,gone=(1,)))],[]))
page('13',(.40,.34,[p('13a',lambda:dict(J=s.J(face=s.f(shock=.4),look=s.at_(-2.,-2.5,.6))),at=(.35,2.0,1.62),look=(0,4.15,1.86),lens=36,W=dict(list=0,ex=''))],[]),(.66,.72,[p('13b',lambda:dict(k=s.cop((-.9,-1.35),160,look=(0,4,2.),face=s.f(shock=.2))),cam=cu('k',-14,-2,.85,34,up=.03),W=dict(NT,gone=(1,)))],[]),(1,1,[p('13c',LU,at=(-.40,2.1,1.60),look=(.0,3.9,1.88),lens=36,W=dict(list=1,ex=''))],[]))
# ------------------------------------------------------------------ 4. the second bench
page('14',(.42,.48,[p('14a',PEEK(0.,.30),at=(.80,1.0,.95),look=(.0,3.8,1.62),lens=30,roll=5,W=dict(list=.62,ex='',gone=(1,)))],[]),(1,1,[p('14b',lambda:dict(hero=s.S((-1.05,-2.72),-28,(-1.9,-3.6,.8),lean=lambda t:(26,0),face=s.f(frown=.6))),at=(-2.75,-.55,1.28),look=(-1.55,-3.1,.92),lens=28,roll=-4,W=dict(NT,gone=(1,)),hide=('tail',))],[]))
lean=lambda **k:dict(hero=s.S((-1.05,-2.72),-28,(-1.9,-3.6,.8),lean=lambda t:(26,0),**k))
page('15',(.40,.34,[p('15a',lambda:lean(face=s.f(frown=.8,gape=.3),hands=s.hands(R=s.H([-1.42,-3.06,1.10],(-.55,-.75,-.30),(.2,0,-1),66,world=1,point=1))),at=(-2.95,-1.05,1.42),look=(-1.45,-3.10,1.13),lens=29,roll=4,W=dict(NT,gone=(1,)),hide=('tail',))],[]),(.70,.70,[p('15b',at=(-2.05,-1.35,.95),look=(-2.05,-3.45,.66),lens=30,W=dict(NT,gone=(1,)),fn=T.gone('runner'))],[]),(1,1,[p('15c',lambda:lean(face=s.f(frown=1.)),cam=cu('s',-10,2,.50,56,up=.085,roll=-5),W=dict(NT,gone=(1,)))],[]))
page('16',(.48,.56,[p('16a',**duel(2,W=dict(NT,gone=(1,)),bang=1,roll=5))],[]),(1,1,[p('16b',**{**halfway(2,W=dict(NT,gone=(1,)),roll=-5),'ground':'black'})],[]),**E)
# ------------------------------------------------------------------ 5. the third, and the rest
page('17',(.36,.30,[p('17a',PEEK(.0,.30),at=(-.55,1.7,1.35),look=(.0,3.9,1.78),lens=34,roll=4,W=dict(list=.62,ex='',gone=(1,2)))],[]),(.66,.60,[p('17b',lambda:dict(hero=s.S((.0,-3.1),-10,(-2.05,-4.35,.9),face=s.f(shock=.9))),cam=cu('s',-46,0,.80,36,up=.05,roll=-4),W=dict(NT,gone=(1,2))),p('17c',at=(-1.45,-2.35,.95),look=(-2.0,-4.35,.66),lens=27,W=dict(NT,gone=(1,2)),fn=T.gone('runner'))],[(.52,.46)]),(1,1,[p('17d',lambda:dict(hero=s.shoots(3,face=s.f(frown=1.))),at=(-1.65,-3.62,1.42),look=(.1,-3.10,1.56),lens=30,roll=-5,W=dict(NT,gone=(1,2)))],[]))
page('18',(.50,.44,[p('18a',**duel(3,W=dict(NT,gone=(1,2)),bang=1,roll=-6))],[]),(1,1,[p('18b',lambda:dict(hero=s.S((-.35,-1.75),70,(2.,-2.6,.7),face=s.f(frown=1.),gun=s.aim((1.6,-2.4,.62)))),t=.58,at=(1.50,-.05,1.05),look=(.55,-2.15,.98),lens=24,roll=6,flip=1,bang=1,W=dict(NT,gone=(1,2,3)))],[]),**E)
ALL=(1,2,3,4,5)
full('19',p('19a',lambda:dict(hero=s.S((-.05,-1.0),180),J=s.J(look=s.at_(0,-3,.3)),P=s.PR((1.25,-1.0),180),D=s.D()),at=(.35,-4.95,3.75),look=(-.02,.2,.55),lens=24,roll=-4,W=dict(list=0,ex='',gone=ALL)))
page('20',(.38,.44,[p('20a',lambda:dict(P=s.PR((.45,1.55),160,look=s.at_(0,4.2,1.95),face=s.f(frown=.5),hands=s.hands(R=s.H([.30,.30,.10],(.3,1,.4),(0,.3,1),8)))),cam=cu('P',-26,-2,.95,34,up=.03,roll=4),W=dict(ex='',gone=ALL))],[]),(.74,.68,[p('20b',lambda:dict(J=s.J(face=s.f(frown=.5,smile=.2),hands=s.hands(L=s.H([.62,3.62,1.47],(.2,1,-.05),(0,0,-1),4,world=1,pole=(1,0,-.4))))),at=(.95,1.75,1.55),look=(.12,4.0,1.72),lens=34,W=dict(ex='',gone=ALL))],[]),(1,1,[p('20c',lambda:dict(hero=s.S(face=s.f(frown=.9))),cam=cu('s',-8,2,.46,66,up=.085,side=.04),W=dict(NT,gone=ALL))],[]))
# ------------------------------------------------------------------ 6. the judge's bench
JW=dict(tables=0,ex='',gone=ALL,jury=0)
def atjudge(**k): return dict(hero=s.S((.25,1.05),180,(0,3.3,1.),face=s.f(frown=.8),gun=s.aim((0,3.3,.80))),J=s.J(face=s.f(shock=.3),look=s.at_(.25,1.,1.6)),**k)
page('21',(.52,.46,[p('21a',lambda:dict(hero=s.S((.35,.55),180,(0,3.3,1.5)),J=s.J(look=s.at_(.3,.6,1.6))),at=(2.55,.75,.12),look=(.0,2.75,1.22),lens=17,roll=-6,W=JW,hide=('tail',))],[]),(1,1,[p('21b',atjudge,t=.58,at=(3.1,.75,1.25),look=(.05,2.35,1.38),lens=26,roll=4,bang=1,W=JW)],[]),**E)
full('22',p('22a',lambda:dict(J=s.J(face=s.f(shock=1.4,gape=.9),hands=s.hands(R=s.H([.42,.20,.30],(.3,.2,1),(-.3,1,0),4),L=s.H([.42,.20,.30],(.3,.2,1),(-.3,1,0),4)))),at=(.55,-.55,1.05),look=(.0,3.6,1.30),lens=47,roll=-4,ground='red',fgr=('jbench',),W=JW,fn=turning('jbench',1.15,(-.1,3.2,.80),n=900,fly=150,fl=(.5,1.5))))
SIT=dict(tables=0,ex='',gone=(*ALL,'j'),jury=0)
page('23',(.62,.56,[p('23a',lambda:dict(J=s.JS(face=s.f(shock=.6))),at=(.70,1.15,1.35),look=(0,4.5,1.12),lens=33,W=SIT)],[]),(1,1,[p('23b',lambda:dict(J=s.JS(gavel=0.,gdir=(.45,-1,-.95),lean=lambda t:(44,0),look=s.at_(.2,1,1.4),face=s.f(frown=1.,gape=.5),hands=s.hands(R=s.H([-.33,3.84,.86],(.1,1,-.3),(-1,0,-.15),70,world=1,pole=(1,.0,.2))))),at=(-1.35,2.45,1.40),look=(-.12,3.95,1.05),lens=37,roll=-5,W=dict(SIT,xpile=(-.16,3.84)))],[]),edge='')
# ------------------------------------------------------------------ 7. clearly, it's you
page('24',(.48,.54,[p('24a',lambda:dict(J=s.JS(face=s.f(frown=.7),hands=s.hands(R=s.H([.24,.50,-.16],(.0,1,-.05),(-.2,0,-1),66,point=1)))),cam=cu('J',20,-6,1.05,32,up=.0,roll=4),W=SIT)],[]),(1,1,[p('24b',lambda:dict(hero=s.S(face=s.f(shock=.3),gun=dict(blow=1,hold=1,to=(0,3,1)),t0=2.)),cam=cu('s',-28,-4,.98,32,up=-.03,roll=-4),W=dict(NT,gone=ALL))],[]))
page('25',(.40,.40,[p('25a',lambda:dict(J=s.JS(face=s.f(frown=.5))),cam=cu('J',-14,-4,.82,36,up=.04),W=SIT),p('25b',lambda:dict(J=s.JS(face=s.f(frown=.9),lean=lambda t:(14,0))),cam=cu('J',16,-2,.62,42,up=.05,roll=-5),W=SIT)],[(.54,.46)]),(1,1,[p('25c',lambda:dict(hero=s.S(face=s.f(frown=.4),hands=s.hands(R=s.H([.16,.42,.22],(.0,.35,1),(0,1,0),66,point=1)))),cam=cu('s',-22,-6,.92,30,up=.02,roll=5),W=dict(NT,gone=ALL))],[]))
def memory(**k): return dict(m=s.S((.95,0),-82,(-1.5,-.1,.55),face=s.f(frown=.7)),beams=[dict(t0=-3,t1=9,to=(-.72,-.02,.62),axis='y',gap=.07,speed=99.)],**k)
def hydrant(bpy,R):
    """what he looks at: the hydrant of chapter 5, half noodles"""
    import noir as N,melt as M,numpy as np; O=N.pick('fire_hydrant',lambda n:'aged' not in n,(.30,0,0),(-.85,0,0),-60,1.35); bpy.context.view_layer.update(); h=np.array((-.70,-.02,.62))
    M.melt(R,O,lambda q:.44-np.linalg.norm(q-h,axis=-1)+.04*M.wave(q,.4),tuple(h),(-.8,-.2,.2),n=300,k=26,step=.03,rad=.0115,fly=70,fl=(.3,.8),fringe=50,cone=.7)
MEM=dict(at=(.10,-3.05,1.02),look=(.05,0,1.02),lens=36,ground='black',W=dict(NT,pews=0,jury=0,stand=0),roll=4)
full('26',p('26a',memory,fn=seq(only('m',things=('runner',)),hydrant),**{**MEM,'lens':46}),bg='black')
page('27',(.46,.40,[p('27a',lambda:dict(J=s.JS(face=s.f(smile=.4,frown=.3),lean=lambda t:(-3,0))),cam=cu('J',24,2,.90,36,up=.04,roll=-4),W=SIT)],[]),(1,1,[p('27b',lambda:dict(hero=s.S(face=s.f(frown=.2,smile=.6))),cam=cu('s',-30,-5,.82,32,up=.04,roll=4),W=dict(NT,gone=ALL))],[]))
# ------------------------------------------------------------------ 8. the eyewitness
page('28',(.52,.46,[p('28a',lambda:dict(k=s.cop((-1.2,1.9),12,(0,-4.8,1.6),face=s.f(gape=.5),hands=s.hands(L=s.H([.16,.18,.30],(-.6,.1,.6),(0,-1,0),20)))),cam=cu('k',16,-6,1.05,32,up=.02,roll=-4),W=dict(ex='',tables=0))],[]),(1,1,[p('28b',lambda:dict(hero=s.S((-.48,.75),14,(0,-4.8,1.6),face=s.f(shock=.3)),J=s.JS(look=s.at_(0,-4.8,1.6),face=s.f(shock=.4))),at=(.35,-.95,1.35),look=(.08,3.0,1.45),lens=30,roll=3,W=dict(SIT,stand=1))],[]))
full('29',p('29a',lambda:dict(W=s.W((.0,-4.72),180,look=s.at_(.05,2.,1.45),face=s.f(shock=1.),pupil=.8)),at=(.12,-1.35,1.02),look=(.0,-4.72,1.30),lens=60,roll=-3,W=dict(NT,gone=ALL)))
page('30',(.40,.46,[p('30a',lambda:dict(J=s.JS(look=s.at_(-2.5,3.3,1.6),face=s.f(frown=.4)),W=s.WS(look=s.at_(0,2.,1.6))),at=(-.95,.75,1.62),look=(-1.25,4.0,1.42),lens=28,W=SIT)],[]),(1,1,[p('30b',lambda:dict(W=s.WS(look=s.at_(-2.4,0,1.7),face=s.f(shock=1.5),pupil=.75)),cam=cu('W',0,0,.46,40,up=.0,roll=-5),W=SIT)],[]))
page('31',(.28,.34,[p('31a',lambda:dict(W=s.WS(look=s.at_(-1.2,0,1.7),gaze=(-8,0))),cam=cu('W',14,-2,1.0,34,up=.0),W=SIT)],[]),(.56,.50,[p('31b',lambda:dict(hero=s.S(face=s.f(shock=.2))),cam=cu('s',-88,0,1.0,34,up=.06),W=dict(NT,gone=ALL))],[]),(1,1,[p('31c',lambda:dict(W=s.WS(look=s.at_(-1.2,0,1.7),gaze=(10,-6))),cam=cu('W',-8,2,.66,36,up=.0,roll=5),W=SIT),p('31d',lambda:dict(hero=s.S(look=(.3,2.5,.8),hands=s.hands(R=s.H([.02,.17,.10],(-.8,.3,.3),(0,-1,0),40),L=s.H([.02,.18,.18],(-.8,.3,.3),(0,-1,0),40)),face=s.f(shock=.4))),cam=cu('s',-16,-4,1.12,33,up=-.14,roll=-3),W=dict(NT,gone=ALL))],[(.46,.40)]))
page('32',(.40,.34,[p('32a',lambda:dict(W=s.WS(look=s.at_(0,0,1.7),face=s.f(shock=1.),hands=s.hands(R=s.H([.18,.50,.16],(.1,1,.0),(-.2,0,-1),66,point=1)))),cam=cu('W',24,-4,1.05,32,up=-.04,roll=4),W=SIT)],[]),(1,1,[p('32b',lambda:dict(hero=s.S((.15,-1.6),176,(.2,3.,1.7),face=s.f(smile=1.),hands=s.hands(R=s.H([.40,.24,-.02],(.8,.5,.2),(0,.3,1),6),L=s.H([.40,.24,-.02],(.8,.5,.2),(0,.3,1),6)))),at=(.45,.95,1.30),look=(.10,-2.1,1.05),lens=29,roll=-3,W=dict(NT,gone=ALL))],[]))
page('33',(.30,.24,[p('33a',lambda:dict(hero=s.S(look=(-2.5,3.3,1.6),face=s.f(frown=.3))),cam=cu('s',-30,-2,.70,38,up=.05,roll=-3),W=dict(NT,gone=ALL))],[]),(.72,.78,[p('33b',memory,fn=seq(only('m',things=('runner',)),hydrant),noblue=1,nored=1,**MEM)],[]),(1,1,[p('33c',lambda:dict(W=s.WS(look=s.at_(-1.2,0,1.7),face=s.f(shock=.2,worry=.8))),cam=cu('W',6,0,.62,38,up=.0,roll=3),W=SIT)],[]))
# ------------------------------------------------------------------ 9. so where is he?
page('34',(.42,.36,[p('34a',lambda:dict(J=s.JS(look=s.at_(.25,1.05,1.6),face=s.f(frown=.6))),cam=cu('J',10,-3,.70,40,up=.05,roll=-3),W=SIT)],[]),(.68,.74,[p('34b',lambda:dict(hero=s.S(face=s.f(shock=.2))),cam=cu('s',-24,-3,.70,34,up=.05,roll=4),W=dict(NT,gone=ALL))],[]),(1,1,[p('34c',at=(2.0,2.15,1.12),look=(4.0,1.05,.85),lens=34,roll=4,W=dict(ex=''))],[]))
page('35',(.38,.44,[p('35a',lambda:dict(J=s.JS(face=s.f(frown=.2),hands=s.hands(R=s.H([.34,.30,.05],(.4,.8,.3),(0,.2,1),6),L=s.H([.34,.30,.05],(.4,.8,.3),(0,.2,1),6)))),cam=cu('J',18,-4,1.05,34,up=.0,roll=3),W=SIT)],[]),(.68,.62,[p('35b',lambda:dict(hero=s.S(face=s.f(frown=.0),look=(1.6,1.8,1.))),cam=cu('s',-14,1,.52,56,up=.08,roll=-4),W=dict(NT,gone=ALL))],[]),(1,1,[p('35c',lambda:dict(J=s.JS(face=s.f(frown=1.),lean=lambda t:(16,0))),cam=cu('J',-10,0,.60,44,up=.05,roll=4),W=SIT)],[]))
full('36',p('36a',lambda:dict(hero=s.S((-.12,.55),176,(.1,4.2,1.9),face=s.f(shock=.1)),P=s.PR((1.95,-1.7),165,look=s.at_(-.1,.6,1.6),face=s.f(shock=1.,gape=.4)),k=s.cop((-1.12,-.85),160,(-.1,.6,1.6),face=s.f(shock=1.)),j=s.cop((-1.62,-1.35),150,(-.1,.6,1.6),face=s.f(shock=1.)),W=s.W((.50,-1.65),175,look=s.at_(-.1,.6,1.6),face=s.f(shock=1.4))),at=(.42,3.35,1.50),look=(.17,.1,1.16),lens=39,roll=-3,W=dict(tables=0,gone=(*ALL,'j'),ex={'D':((.80,1.05),3.0)})))
P['0a'].update(look='cover')
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
