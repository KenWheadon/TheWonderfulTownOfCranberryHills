"""THE CUT, chapter 2, redrawn: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). Every panel is a moment (t) of a film shot (s), seen by its own camera.
Same rules as chapter 1: every arrest is shown in beats (shot, half person and half spaghetti, meatballs falling, landing); the camera goes to extremes (table top, floor, ceiling, down the tongue); gutters slant.
Looking at the frogs, +x is on the left of the picture; looking at the door, +x is on the right."""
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
# ------------------------------------------------------------------ what happens to the victims. These run inside Blender, from comic.py
def half(who,cut,hit,away,**k):
    """spaghetti below the height `cut`, still himself above it. who: a letter, or the start of an object's name"""
    def fn(bpy,R):
        import melt as M
        L=list(R.A[who].p.parts.values()) if who in R.A else [q for o in bpy.data.objects if o.name.startswith(who) for q in [o,*o.children_recursive]]
        M.melt(R,L,M.below(cut),hit,away,**k)
    return fn
def fall(balls,rise=.6,thing=None): return lambda bpy,R:__import__('melt').falling(R,balls,rise,thing)
def wear(who,parts,then=None):
    """what somebody wore stays in the air for a moment after they are gone"""
    def fn(bpy,R):
        __import__('melt').hang(R,who,parts)
        if then: then(bpy,R)
    return fn
def only(bpy,R):       # the cover: nobody but the frogs, on nothing
    for o in bpy.data.objects:
        n=[m.name for m in getattr(o.data,'materials',[]) or [] if m]
        if o.type in('MESH','CURVE') and not any(x!='SteelTop' and x.startswith(('Frog','Drum','Collar','Shades','Skin','outfit','shoes','Card','Steel','Wrap','Gold')) for x in n): o.animation_data_clear(); o.hide_render=True
def blade(bpy,R):      # a sword worth drawing
    for o in bpy.data.objects:
        if o.name.startswith('katana'): o.animation_data_clear(); o.scale=(1.9,1.9,1.55)
def unravel(q,seed=3,big=1.5,n=13):
    """the tongue turns into spaghetti from the gun back to the mouth: the last q of its length is a loose bundle of strands, peeling off the tube at a ragged edge"""
    def fn(bpy,R):
        import numpy as np,random; o=[o for o in bpy.data.objects if o.name.startswith('runnerTongue')][0]; me=o.data; J=14
        X=np.array([tuple(v.co) for v in me.vertices]).reshape(-1,J,3); P=X.mean(1); L=len(P); us=np.linspace(0,1,L); rng=random.Random(seed); VV=[];FF=[];nn=[]
        at=lambda u:np.array([np.interp(u,us,P[:,k]) for k in range(3)]); d=P[-1]-P[0]; d/=np.linalg.norm(d); a=np.cross(d,(0,0,1)); a/=np.linalg.norm(a); b=np.cross(a,d); c0=1-q
        def tube(C,rads,m,flag,sq=1.):
            k0=len(VV); m_=len(C)
            for i,(c,r) in enumerate(zip(C,rads)):
                e=C[min(m_-1,i+1)]-C[max(0,i-1)]; e/=max(1e-9,np.linalg.norm(e)); s=np.cross(e,(0,0,1)); s/=max(1e-6,np.linalg.norm(s)); h=np.cross(s,e)
                for j in range(m): w=2*np.pi*j/m; VV.append(tuple(c+s*r*sq*np.cos(w)+h*r*np.sin(w))); nn.append(flag)
            FF.extend((k0+i*m+j,k0+i*m+(j+1)%m,k0+(i+1)*m+(j+1)%m,k0+(i+1)*m+j) for i in range(m_-1) for j in range(m)); FF.append(tuple(k0+j for j in range(m))); FF.append(tuple(k0+(m_-1)*m+j for j in range(m)))
        U=np.linspace(0,c0+.015,40); tube([at(u) for u in U],[.018*big*(1 if u<c0-.03 else 1-.5*(u-c0+.03)/.045) for u in U],J,0.,1.45)
        for j in range(n):
            ph=2*np.pi*j/n; u0=c0-rng.uniform(.0,.10); loose=j%4==1; u1=c0+q*rng.uniform(.35,.75) if loose else 1.; dr=rng.uniform(.02,.11); tw=rng.uniform(2,5); sp=rng.uniform(.5,1.25); C=[]
            for v in np.linspace(0,1,48):
                u=u0+(u1-u0)*v; o_=.021*big+.034*big*sp*min(1,v*3.5)*(1 if loose else 1-.65*max(0,(v-.75)/.25)); w=ph+tw*v+.35*np.sin(9*v+j); sag=dr*np.sin(np.pi*v) if not loose else .22*v**2.2
                C.append(at(u)+a*o_*1.3*np.cos(w)+b*o_*np.sin(w)-np.array((0,0,sag)))
            tube(C,[.0095]*48,8,1.)
        me.clear_geometry(); me.from_pydata(VV,[],FF); me.shade_smooth(); me.attributes.new('nood','FLOAT','POINT').data.foreach_set('value',np.array(nn,np.float32)); me.update()
    return fn
page('00',(1,1,[p('0a','S27',.06,(.12,1.10,.92),(.08,-1.0,1.22),30,fn=only,solid=1,set=dict(d=dict(at=(.02,-.55)),b=dict(at=(-.52,-1.05)),g=dict(at=(.50,-1.15)),k=dict(at=(.98,-1.55),yaw=190)))],[]),edge='tlrb')
# ------------------------------------------------------------------ the game
page('01',(.56,.62,[p('1a','S01',5.6,(-1.55,2.75,.22),(.02,-.8,1.22),19,roll=-7)],[]),(.79,.77,[p('1b','S01',4.,(.17,-.02,1.09),(-.01,-.44,.95),25,roll=6),p('1c','S01',5.,(1.30,-1.05,1.52),(-.10,-2.5,1.92),23,roll=9)],[(.56,.48)]),(1,1,[p('1d','S01',7.,(-.34,1.25,1.66),(.02,-1.3,1.56),40)],[]),bg='white',edge='tlr')
page('02',(.50,.57,[p('2a','S02',1.9,(-.20,-.36,1.14),(.05,-1.12,1.48),20,roll=7)],[]),(.72,.70,[p('2b','S03',.6,(.10,-.22,1.60),(.0,.55,1.585),62),p('2c','S04',.35,(.02,-.40,1.60),(.0,-1.18,1.585),78,roll=-5)],[(.46,.54)]),(1,1,[p('2d','S04',2.1,(-.05,-.05,1.02),(.52,-1.35,1.78),19,set=dict(b=dict(sword=[[0,'lift'],[9,'lift']])),fn=blade,roll=-9)],[]))
page('03',(.40,.46,[p('3a','S05',.18,(-.22,-.10,.97),(.10,-1.15,1.72),17,set=dict(b=dict(sword=[[0,'lift'],[9,'lift']])),fn=blade,roll=9)],[]),(.72,.68,[p('3b','S05',.37,(.24,-.06,1.03),(-.01,-.38,.945),24,roll=-8,bang=1,hit=(0,-.35,.94))],[]),(1,1,[p('3c','S05',1.4,(.12,.10,1.24),(.0,-.35,.92),46),p('3d','S06',.5,(-.20,-.28,1.36),(.02,.50,1.52),30,roll=6)],[(.44,.36)]))
page('04',(.50,.42,[p('4a','S06',1.42,(.20,-1.22,1.76),(-.04,.40,1.38),20,roll=8)],[]),(.70,.72,[p('4b','S06',1.42,(-.42,.02,1.42),(-.06,.38,1.34),30,roll=-6),p('4c','S07',.12,(.05,-.50,1.40),(-.01,-1.2,1.50),50)],[(.55,.47)]),(1,1,[p('4d','S07',2.62,(.14,-.55,1.22),(.0,-1.2,1.56),23,roll=-6)],[]))
page('05',(.46,.40,[p('5a','S08',1.0,(-1.15,1.15,2.55),(.08,-.50,1.05),20,roll=9)],[]),(.74,.77,[p('5b','S08',3.1,(.60,-.62,1.32),(.76,-1.3,1.58),31,roll=-7)],[]),(1,1,[p('5c','S08',4.4,(.02,-.30,1.60),(.02,.55,1.585),62)],[]))
page('06',(1,1,[p('6a','S09',3.0,(.30,1.75,.16),(.0,3.25,1.16),19,roll=-8,hide=('tail',))],[]),edge='tlrb')
page('07',(.40,.46,[p('7a','S10',.9,(-.22,.10,1.02),(-.30,-1.35,1.52),16,roll=5)],[]),(.60,.57,[p('7b','S11',.7,(.02,1.60,1.68),(-.02,2.4,1.70),66)],[]),(1,1,[p('7c','S12',1.1,(-1.92,1.12,.20),(-.62,2.15,.92),17,roll=-7,exp=2.2)],[]))
page('08',(.36,.30,[p('8a','S12',2.2,(-1.04,1.78,.90),(-.34,2.22,1.38),22,roll=7)],[]),(1,1,[p('8b','S12',2.78,(-1.12,1.80,.84),(-.44,2.20,1.26),17,roll=-9,bang=1,hit=(-1.4,1.7,.55))],[]),edge='lrb')
SB=[(-1.62,1.52,.58,.058),(-1.46,1.60,.80,.062),(-1.66,1.62,1.02,.060)]
page('09',(.50,.58,[p('9a','S12',2.70,(-1.30,.42,.46),(-1.55,1.55,.34),32,roll=6,ground='black',nofg=('h',),fgx=('wooden_stool',),fn=lambda bpy,R:stool(bpy,R))],[]),(.77,.74,[p('9b','S12',4.3,(-1.45,.32,.50),(-1.55,1.55,.47),34,ground='red',nofg=('h',),fn=fall(SB,.34)),p('9c','S12',4.5,(-1.35,.72,.54),(-1.55,1.55,.13),30,ground='white',nofg=('h',),roll=-4)],[(.44,.36)]),(1,1,[p('9d','S13',1.6,(.05,-.05,1.14),(-.12,-1.35,1.50),19,roll=-4)],[]))
def stool(bpy,R):      # the one he was looking at, not the others along the walls
    import melt as M; L=[o for o in bpy.data.objects if o.name.startswith('wooden_stool') and abs(o.matrix_world.translation.x+1.55)<.4 and abs(o.matrix_world.translation.y-1.55)<.4]
    M.melt(R,L,M.below(.33),(-1.52,1.6,.42),(-.7,-.4,.2),n=240,k=28,step=.022,rad=.0095,floor=0,fly=46,fl=(.25,.7),cone=.7,fringe=26)
page('10',(.36,.30,[p('10a','S14',.9,(.02,-.55,1.36),(.26,-1.25,1.56),27,roll=7)],[]),(.58,.62,[p('10b','S14',2.95,(.22,.20,1.20),(.06,-.62,1.03),20,roll=-5)],[]),(1,1,[p('10c','S15',1.0,(.04,-.46,.955),(.0,.40,1.42),19,roll=6),p('10d','S15',3.8,(.02,-.12,1.74),(.02,.55,1.735),50)],[(.48,.58)]))
def at_him(t): return __import__('mathutils').Vector((-.10,.62,1.62)),.85      # the boss talks to Shrimp, not to the deck
page('11',(.35,.29,[p('11f','S16',.0,(-.30,-.28,1.26),(-.06,-1.30,1.63),21,set=dict(b=dict(sword=[[0,'lift'],[9,'lift']],look=at_him,face={'gape':[[0,.30],[9,.30]]})),fn=blade,roll=7)],[]),(.50,.55,[p('11a','S16',.29,(-.34,.02,1.12),(-.01,-.37,.93),27,roll=9,bang=1,hit=(0,-.35,.94))],[]),(.77,.73,[p('11b','S17',.45,(-.10,-.28,1.58),(.0,.62,1.79),36),p('11c','S17',1.38,(.18,-1.22,1.78),(-.03,.50,1.52),23,roll=-8)],[(.34,.26)]),(1,1,[p('11d','S18',.5,(-.12,-.24,1.20),(-.04,.55,1.47),25,roll=8),p('11e','S18',1.5,(.02,-.10,1.72),(.0,.55,1.75),66)],[(.48,.56)]))
# ------------------------------------------------------------------ the standoff
CARDS=dict(b=dict(sword=None,fan=1.15))      # all four frogs draw cards, the boss too
page('12',(.33,.26,[p('12b','S19',.62,(-.60,1.00,1.00),(-.22,1.50,1.06),36,roll=-8),p('12c','S19',1.9,(-.34,.64,1.38),(-.43,-1.2,1.44),20.5,roll=4,set=CARDS)],[(.38,.30)]),(1,1,[p('12a','S19',2.75,(-.60,2.22,1.86),(.0,-1.05,1.34),24,roll=7,set=CARDS)],[]),edge='tlrb')
page('13',(.19,.14,[p('13a','S20',.7,(-.02,1.02,1.755),(-.02,1.6,1.752),82)],[]),(.33,.38,[p('13b','S21',.66,(.72,-.72,1.62),(.775,-1.30,1.63),60)],[]),(.54,.48,[p('13c','S22',.9,(-.66,-.60,1.58),(-.72,-1.32,1.60),44)],[]),(.67,.72,[p('13d','S23',.52,(-1.26,-.36,1.62),(-1.50,-.98,1.615),54)],[]),(1,1,[p('13e','S24',.6,(.55,.34,1.46),(1.22,.28,1.56),30,roll=-7),p('13f','S25',.45,(-.62,-.70,1.40),(-.72,-1.30,1.55),32,roll=8)],[(.60,.52)]))
page('14',(.58,.50,[p('14a','S19',3.5,(-2.15,2.55,2.62),(.0,-.05,.92),18,roll=-8,set=CARDS)],[]),(1,1,[p('14b','S26',1.0,(-.70,-.66,1.44),(-.72,-1.32,1.56),24,roll=5)],[]))
page('15',(1,1,[p('15a','S27',.55,(.10,.12,1.14),(-.26,-1.30,1.54),18,roll=-7)],[]),edge='tlrb')
page('16',(.54,.62,[p('16a','S28',.78,(.16,.62,1.16),(-.12,1.75,1.60),19,roll=9)],[]),(1,1,[p('16b','S28',1.35,(.28,1.12,1.90),(.0,1.72,1.86),40,roll=-7),p('16c','S28',1.13,(-1.02,.78,1.34),(-.24,1.55,1.60),23,roll=-9,bang=1,hit=(-.6,.9,1.5))],[(.38,.46)]),edge='lrb')
page('17',(1,1,[p('17a','S29',.30,(-.40,.10,1.16),(-.76,-1.32,1.36),25,roll=6,ground='red',fn=half('g',1.36,(-.74,-1.24,1.24),(.7,-.35,.10),lid=.16,n=560,rad=.0105,fly=110,fl=(.35,1.1),fringe=90,cone=.7),drop=('d','k'))],[]),edge='tlrb')
GB=[(-.66,-.60,1.36,.060),(-.46,-.66,1.56,.064)]
page('18',(.52,.46,[p('18a','S29',1.0,(-1.10,.05,1.22),(-1.48,-1.05,1.38),30,roll=-6,ground='black',drop=('d','g'),set=dict(cam=dict(focus='k')),fn=half('k',1.34,(-1.46,-.98,1.22),(.7,-.35,.10),lid=.16,n=460,rad=.0105,fly=80,fl=(.3,.9),fringe=70,cone=.7)),p('18b','S29',2.9,(-.40,.42,1.12),(-.56,-.62,1.32),42,ground='white',drop=('d','k'),fgx=('lander',),fn=fall(GB,.34,('lander',(-.60,-.60,1.80),(.5,.3,.3),1.25)))],[(.56,.48)]),(1,1,[p('18c','S29',2.9,(-.34,.12,1.12),(-.62,-.70,1.06),25,roll=6)],[]))
page('19',(.29,.34,[p('19a','S30',.75,(.17,-1.22,1.74),(-.10,.95,1.47),27,roll=7)],[]),(.53,.48,[p('19b','S30',1.1,(-.52,.56,1.50),(-.10,1.10,1.52),26,roll=8),p('19c','S30',1.42,(-.62,.40,1.36),(-.04,1.45,1.60),24,bang=1,hit=(-.12,.85,1.46),roll=-6)],[(.42,.50)]),(.75,.79,[p('19e','S30',1.62,(-.78,.30,1.30),(.0,.22,1.47),20,roll=-5,fn=unravel(.46))],[]),(1,1,[p('19d','S30',1.95,(-.72,-.22,1.30),(.0,-.72,1.52),22,roll=6,fn=unravel(.80))],[]))
def at_dealer(t): return __import__('mathutils').Vector((0,-1.20,1.62)),.85
AIM_D=dict(h=dict(look=at_dealer,aim=dict(p=(0,-1.10,1.50),t0=-9,t1=99,up=.28)))
page('20',(.25,.20,[p('20a','S31',1.0,(-.02,-.40,1.44),(.10,-1.15,1.53),25,roll=-6)],[]),(.44,.49,[p('20c','S34',.9,(.16,1.02,1.70),(-.10,1.65,1.80),40,roll=5,set=AIM_D),p('20d','S34',.42,(-.72,.62,1.30),(-.02,1.62,1.58),23,roll=-8,bang=1,set=dict(AIM_D,bang=[[.40,None]]))],[(.42,.34)]),(1,1,[p('20b','S31',2.10,(.22,-.02,1.02),(.0,-1.15,1.36),24,roll=6,ground='red',drop=('b','limp'),fn=half('d',1.32,(.0,-1.10,1.20),(-.7,-.35,.10),lid=.16,n=540,rad=.0105,fly=100,fl=(.35,1.05),fringe=80,cone=.7))],[]),edge='lrb')
DB=[(-.10,-.58,1.30,.060),(.10,-.62,1.50,.064),(-.04,-.60,1.74,.060)]
page('21',(.34,.40,[p('21a','S31',3.6,(-.18,.50,1.10),(.0,-.60,1.28),40,ground='black',drop=('b',),fgx=('wallet',),fn=fall(DB,.30)),p('21c','S32',.12,(.62,-.62,1.60),(.75,-1.28,1.62),70)],[(.50,.42)]),(1,1,[p('21b','S32',.58,(.30,-.28,1.06),(.50,-1.25,1.80),18,set=dict(b=dict(sword=[[0,'swing'],[9,'swing']])),fn=blade,roll=-10)],[]),edge='lrb')
page('22',(.56,.48,[p('22a','S32',.90,(.30,-.20,1.36),(.74,-1.35,1.92),20,set=dict(b=dict(sword=[[0,'swing'],[9,'swing']])),fn=blade,roll=7,bang=1,hit=(.44,-.95,1.97))],[]),(1,1,[p('22b','S32',1.12,(.58,-.56,1.60),(.78,-1.33,1.86),32,set=dict(b=dict(sword=[[0,'swing'],[9,'swing']])),roll=-7),p('22c','S32',2.2,(.60,-.42,1.58),(.74,-1.30,1.64),34)],[(.44,.52)]))
page('23',(.32,.38,[p('23a','S33',1.5,(.60,-.50,1.26),(.74,-1.28,1.56),24,roll=8)],[]),(.62,.57,[p('23b','S33',2.6,(.74,-.55,1.62),(.77,-1.30,1.625),66),p('23c','S34',1.0,(.24,1.02,1.52),(.0,1.70,1.72),32,roll=-7)],[(.42,.50)]),(1,1,[p('23d','S34',2.0,(.05,1.00,1.775),(.01,1.6,1.765),62)],[]))
page('24',(1,1,[p('24a','S35',.50,(.50,-.02,1.22),(.70,-1.28,1.44),27,roll=-7,ground='black',hide=('katana','hilt'),fn=half('b',1.36,(.74,-1.20,1.24),(-.7,-.35,.10),lid=.16,n=580,rad=.0108,fly=120,fl=(.4,1.2),fringe=100,cone=.7))],[]),edge='tlrb')
BB=[(.50,-.60,1.32,.062),(.70,-.66,1.52,.066),(.54,-.62,1.76,.062)]
page('25',(.54,.60,[p('25a','S35',1.35,(.30,-.05,1.22),(.64,-1.0,1.28),30,roll=6,ground='white',fgx=('katana','hilt')),p('25b','S35',2.9,(.44,.52,1.12),(.58,-.64,1.34),44,ground='red',fgx=('katana','hilt'),fn=fall(BB,.34))],[(.46,.54)]),(1,1,[p('25c','S35',2.9,(.38,.10,1.10),(.60,-.72,1.08),24,roll=-6)],[]))
# ------------------------------------------------------------------ the tourist
page('26',(.34,.28,[p('26a','S36',1.2,(.34,1.10,1.36),(.80,.66,1.52),25,roll=-8)],[]),(.64,.70,[p('26b','S36',2.9,(.34,1.12,1.30),(.80,.62,1.42),20,roll=7,hide=('note',))],[]),(1,1,[p('26c','S37',.3,(.30,1.12,1.56),(.05,1.70,1.74),38,roll=-6),p('26d','S37',1.1,(.34,1.05,1.76),(.08,1.62,1.75),70)],[(.44,.36)]))
page('27',(.50,.58,[p('27a','S37',2.05,(.60,.90,1.56),(.02,1.72,1.66),20,roll=8,bang=1,hit=(.5,1.0,1.6))],[]),(1,1,[p('27b','S36',2.9,(.15,1.42,1.06),(.86,.60,1.26),27,roll=-6,ground='white',hide=('note',),fn=half('m',1.27,(.80,.66,1.12),(.55,-.6,.10),lid=.12,n=520,rad=.0105,fly=100,fl=(.35,1.05),fringe=80,cone=.7))],[]),edge='tlrb')
def hand(at,dir,palm,grip): return lambda t,a:__import__('shots').hands(L=__import__('shots').H(at,dir,palm,grip))(t,a)
page('28',(.60,.67,[p('28a','S38',1.6,(-1.45,2.05,2.60),(.02,-.40,.80),20,roll=-9)],[]),(1,1,[p('28b','S39',.6,(-.50,-.20,1.56),(.04,-.80,1.33),32,roll=6,ground='red',fgx=('flap',),set=dict(piles='bgd',h=dict(hands=hand([.00,.52,-.05],(-.45,1,.15),(-.1,-.2,1),18)))),p('28c','S39',.6,(-.02,-.30,1.36),(.12,-1.12,1.56),25,roll=-6)],[(.50,.42)]),edge='tlrb')
page('29',(.36,.31,[p('29b','S39',1.24,(-.10,-.38,1.62),(.06,-.88,1.40),48,roll=-7),p('29a','S39',2.4,(-.30,-.24,1.26),(.07,-.95,1.41),34,roll=7)],[(.40,.46)]),(.64,.64,[p('29c','S39',2.75,(.0,-.46,1.62),(.10,-1.08,1.69),34)],[]),(1,1,['29d'],[]),bg='white')
P['29d']=dict(s=None); P['0a']['look']='cover'
for id in('6a','7c','8a','8b'): P[id]['sexp']=1.7
for id in('6a','7c'): P[id]['sexp']=2.6; P[id]['rhi']=6
for id in('3a','4a','10b','11c','15a','19a','21b','27a'): P[id]["bang"]=1      # impact lines go behind the people
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(k for k,v in P.items() if v['s']))
