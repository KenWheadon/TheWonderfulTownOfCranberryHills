"""AL DENTE, the graphic novel, draft 2: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). Every panel is a moment (t) of a film shot (s), seen by its own camera.
The rules of this draft: every arrest is shown in beats (shot, half person and half spaghetti, collapse with what they wore left hanging, meatballs falling, landing); the camera goes to extremes (floor, ceiling, lens touching the gun); gutters slant and figures step over them."""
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
def body(R,w): return list(R.A[w].p.parts.values())+([R.bag] if w=='c' else [])
def half(who,cut,hit,away,below=1,**k):
    def fn(bpy,R):
        import melt as M; f=M.below(cut) if below==1 else M.either(*[M.around(*b) for b in below]) if below else M.above(cut); M.melt(R,body(R,who) if who in R.A else list(R.THING[who]),f,hit,away,**k)
    return fn
def hang(who,parts,keep=()): return lambda bpy,R:__import__('melt').hang(R,who,parts,keep)
def fall(balls,rise=.6,thing=None): return lambda bpy,R:__import__('melt').falling(R,balls,rise,thing)
def lift(n,dz):
    def fn(bpy,R):
        for o in bpy.data.objects:
            if o.name.startswith(n) and not o.hide_render: z=o.location.z; o.animation_data_clear(); o.location.z=z+dz
    return fn
WK=.125; DT=.79*1.04
# ------------------------------------------------------------------ the street
page('01',(.56,.66,[p('1a','S01',4.,(12.9,-2.3,5.6),(10.3,1.5,.4),23,roll=-9)],[]),(1,1,[p('1b','S01',4.,(10.6,.75,.20),(9.55,1.5,.42),21,roll=9),p('1c','S02',.9,(11.5,.72,1.86),(10.30,1.30,1.86),185)],[(.44,.36)]),bg='black',edge='tlr')
page('02',(1,1,[p('2a','S02',1.0,(11.02,.78,.42),(10.36,1.36,1.52),21,roll=-13)],[]),edge='tlrb')
page('03',(.40,.33,[p('3a','S03',.3,(12.85,1.02,.30),(11.2,1.38,.92),16,roll=6)],[]),(.53,.50,[p('3b','S03',.5,(11.6,1.12,1.80),(10.55,1.31,1.775),105)],[]),(.72,.66,[p('3c','S03',.5,(11.45,.95,.68),(12.2,1.35,.70),27,roll=-7)],[]),(1,1,[p('3d','S03',3.0,(11.4,1.25,1.80),(10.53,1.40,1.768),125),p('3e','S04',.25,(11.22,.78,1.00),(10.74,1.22,1.12),30,roll=10)],[(.56,.48)]))
page('04',(.44,.52,[p('4a','S04',.84,(11.31,1.13,1.07),(10.78,1.28,1.44),19,roll=9,bang=1)],[]),(1,1,[p('4b','S04',.79,(12.0,.0,.55),(12.24,1.35,.58),33,ground='black',lw=1.1,fn=half('hydrant',.52,(12.15,1.25,.52),(.75,.25,.12),n=230,k=30,step=.026,rad=.0115,floor=WK,fly=48,fl=(.3,.8),cone=.6,fringe=26))],[]),edge='tlrb')
HYB=[(12.17,1.28,.62,.060),(12.28,1.36,.86,.066),(12.10,1.34,1.13,.064),(12.30,1.30,1.42,.060)]
page('05',(.52,.46,[p('5a','S04',1.32,(12.0,-.25,.62),(12.2,1.35,.36),34,roll=-6),p('5b','S04',2.6,(12.0,-.25,.42),(12.2,1.35,.78),46,ground='black',fn=fall(HYB,.42))],[(.44,.52)]),(.74,.72,[p('5c','S04',2.6,(12.0,.62,.62),(12.2,1.35,.36),36,ground='white',roll=5)],[]),(1,1,[p('5d','S05',.75,(11.12,.42,1.38),(10.52,1.27,1.76),27,roll=-7)],[]))
page('06',(.50,.58,[p('6a','S06',1.0,(11.62,.98,1.02),(12.38,1.46,1.52),17,roll=9)],[]),(.74,.76,[p('6b','S07',.6,(11.22,.86,1.42),(10.32,1.34,1.80),36,roll=-8),p('6c','S06',1.5,(11.75,1.12,1.60),(12.42,1.62,1.68),46,roll=6)],[(.52,.46)]),(1,1,[p('6d','S07',2.0,(11.40,.92,1.72),(10.32,1.33,1.84),105)],[]))
page('07',(.60,.70,[p('7a','S08',.79,(11.43,1.14,1.45),(10.78,1.27,1.66),19,roll=-10,bang=1)],[]),(1,1,[p('7b','S08',.74,(11.55,1.18,1.70),(12.42,1.45,1.70),54,roll=7,ground='white')],[]),edge='tlrb',bg='white')
page('08',(1,1,[p('8a','S08',.76,(11.15,.02,.72),(12.42,1.42,1.02),31,roll=5,ground='red',fn=half('c',1.12,(12.33,1.40,1.12),(.75,-.35,.22),n=620,rad=.0105,floor=WK,fly=120,fl=(.4,1.2),fringe=100))],[]),edge='tlrb')
CB=[(12.36,1.30,.80,.082),(12.56,1.36,1.12,.086),(12.33,1.40,1.80,.082)]
page('09',(.55,.55,[p('9a','S08',1.60,(11.75,-.75,1.05),(12.45,1.45,.98),50,roll=-5,ground='white',fn=hang('c',('wig','nose'),('bag',))),p('9b','S08',2.8,(12.0,-.55,.70),(12.47,1.45,1.02),50,ground='black',fn=fall(CB,.50,('bag',(12.60,1.38,1.46),(.5,.35,.5),1.15)))],[(.50,.42)]),(.76,.72,[p('9c','S08',2.8,(12.0,.26,.72),(12.45,1.45,.56),36,ground='white',roll=-4)],[]),(1,1,[p('9d','S09',.9,(13.35,1.02,.34),(11.3,1.40,.98),18,roll=7)],[]))
# ------------------------------------------------------------------ the office
page('10',(.27,.33,[p('10a','S10',0.,(1.25,-4.70,1.50),(.95,-2.73,1.52),27,drop=('l','hero','vo'),roll=-5)],[]),(1,1,[p('10b','S10',3.4,(-1.05,2.5,2.42),(.48,-1.7,.98),23,roll=9,hide=('tail',))],[]),bg='black',edge='tlrb')
page('11',(.38,.45,[p('11a','S11',1.8,(.02,-.05,1.28),(.33,-.93,1.50),37,roll=7),p('11b','S12',.8,(.46,.52,1.38),(.03,1.44,1.71),44,roll=-8)],[(.56,.46)]),(.61,.57,[p('11c','S11',.4,(.24,-.32,1.42),(.35,-.93,1.395),58,roll=-6)],[]),(1,1,[p('11d','S13',1.45,(.16,-.02,1.52),(.245,-.86,1.44),50,roll=-6),p('11e','S14',.25,(.30,.78,1.74),(-.05,1.42,1.78),56,roll=6)],[(.46,.56)]))
page('12',(.17,.21,[p('12a','S14',1.0,(.42,.62,1.74),(.0,1.42,1.77),100)],[]),(.80,.74,[p('12b','S14',2.4,(.17,.31,1.35),(.07,1.05,1.58),19,roll=-8,set=dict(world=dict(lamp=0,fern=0)))],[]),(1,1,[p('12c','S15',.40,(.15,-.10,1.50),(.335,-.82,1.485),85)],[]))
page('13',(1,1,[p('13a','S15',.52,(.66,.75,.98),(.32,-.95,1.0),29,roll=-6,ground='black',set=dict(world=dict(lamp=0,phone=0,fern=0)),hide=('metal','drawer'),fn=half('l',1.06,(.34,-.88,1.06),(-.6,-.6,.15),n=520,rad=.0102,fly=100,fl=(.4,1.2),fringe=80,cone=.65))],[]),edge='tlrb')
LB=[(.28,-.86,.62,.074),(.46,-.92,.92,.078),(.24,-.95,1.60,.074)]
page('14',(.60,.66,[p('14a','S15',1.32,(1.25,.75,1.35),(.35,-.95,.95),58,ground='red',nofg=('s',),hide=('metal','drawer'),fn=hang('l',('hair','pearls'),('pearls.','pearlsO'))),p('14b','S15',2.8,(.95,.75,.70),(.35,-.95,.92),52,ground='black',hide=('metal','drawer'),fn=fall(LB,.44,('pearls',(.40,-.90,1.27),(.55,.25,.3),1.5)))],[(.42,.50)]),(1,1,[p('14c','S15',2.8,(.72,-.05,.72),(.35,-.95,.38),29,ground='white',roll=-4,nofg=('s',),fn=lift('pearls',.085))],[]))
TB=dict(ground='white',floor=DT)
page('15',(.245,.215,[p('15a','S16',.3,(-.70,-.12,1.02),(-.55,.42,.92),32,roll=-8),p('15b','S16',1.55,(-.62,-.28,1.02),(-.55,.42,.96),30,nofg=('s',),ground='red',fn=half('phone',DT+.105,(-.55,.36,DT+.09),(.2,.5,.5),n=130,k=26,step=.013,rad=.0052,floor=DT,fly=22,fl=(.10,.26),cone=.8,fringe=10))],[(.42,.48)]),(.49,.52,[p('15c','S17',.5,(.52,.0,.98),(.0,.80,1.24),25,roll=8),p('15d','S17',.90,(.05,-.32,1.04),(0,.50,1.09),30,nofg=('s',),ground='black',fn=half('lamp',DT+.24,(0,.45,DT+.22),(.1,.5,.5),n=130,k=30,step=.016,rad=.0052,floor=DT,fly=22,fl=(.12,.28),cone=.8,fringe=10))],[(.52,.44)]),(.76,.73,[p('15e','S18',.6,(.72,-.05,1.02),(.50,.55,1.06),30,roll=-8),p('15f','S18',1.05,(.60,-.32,1.06),(.55,.45,1.01),29,nofg=('s',),ground='red',fn=half('fern',DT+.13,(.55,.40,DT+.18),(.1,.5,.5),below=0,n=170,k=30,step=.014,rad=.0052,floor=DT,fly=18,fl=(.12,.28),cone=.8,fringe=8))],[(.42,.50)]),(1,1,[p('15g','S18',1.95,(0,-.42,.93),(0,.9,1.15),19)],[]))
page('16',(.27,.21,[p('16a','S19',.2,(-.46,-.10,.98),(-.52,.42,.93),30,roll=6)],[]),(.72,.77,[p('16b','S19',2.0,(-.32,-.25,.96),(-.10,1.3,1.33),18,roll=-7)],[]),(1,1,[p('16c','S19',3.4,(-.26,.62,1.72),(.0,1.38,1.77),48,roll=5)],[]))
# ------------------------------------------------------------------ the chief
page('17',(.42,.50,[p('17a','S20',2.0,(.92,-2.0,1.42),(.0,1.3,1.52),25,roll=8,hide=('tail',))],[]),(.72,.68,[p('17b','S21',.8,(-.06,.02,1.44),(.24,-.74,1.70),42,roll=-6),p('17c','S22',.9,(.06,.30,1.64),(-.02,1.3,1.70),44)],[(.46,.54)]),(1,1,[p('17d','S22',1.8,(.16,.50,1.40),(-.03,1.35,1.62),25,roll=-6)],[]))
page('18',(.25,.31,[p('18a','S23',1.2,(-.42,.55,1.22),(0,1.38,1.68),29,roll=8)],[]),(.47,.43,[p('18b','S24',.55,(-.10,.05,1.72),(.24,-.74,1.75),78),p('18c','S24',1.85,(.05,.10,1.78),(.12,-.64,1.765),98)],[(.42,.50)]),(1,1,[p('18d','S25',.68,(.10,.35,1.38),(.24,-.40,1.52),19,roll=9,bang=1)],[]),edge='lrb')
page('19',(1,1,[p('19a','S25',.64,(-.78,.42,1.28),(.02,1.48,1.42),23,roll=-7,ground='red',nofg=('s',),fgx=('metal_office','phone','handset'),fn=half('e',1.34,(.02,1.36,1.32),(.4,.8,.1),n=520,rad=.0105,fly=100,fl=(.35,1.1),fringe=80,cone=.65))],[]),edge='tlrb')
EB=[(-.16,1.36,1.30,.088),(.20,1.40,1.72,.092),(-.10,1.42,2.10,.088)]
page('20',(.36,.30,[p('20a','S25',1.24,(-.80,-.30,1.50),(.02,1.45,1.40),25,roll=6,fn=hang('e',('eye','fangs'),('badge',)))],[]),(1,1,[p('20b','S25',2.8,(.72,-.75,1.10),(.02,1.45,1.45),41,ground='black',nofg=('s',),hide=('metal','drawer'),fn=fall(EB,.40,('badge',(.14,1.30,1.52),(1.1,.2,.5),2.6))),p('20c','S25',2.8,fn=lift('badge',.10),nofg=('s',),at=(.62,.72,1.50),look=(.02,1.48,.92),lens=34,ground='white',hide=('metal','drawer'))],[(.50,.42)]))
MX=2.66
def mir(at): return(2*MX-at[0],at[1],at[2])
OP=dict(world=dict(open=True,mirror=0)); vx=2*MX-1.25
def refl(id,s,t,at,look,lens,**k): return p(id,s,t,mir(at),(2*MX-look[0],look[1],look[2]),lens,set=dict(OP),flip=1,nowall=1,**k)
def withmirror(id,s,t,at,look,lens,**k): p(id,s,t,at,look,lens,mirror=id+'m',**k); refl(id+'m',s,t,at,look,lens,of=id); return id
page('21',(.42,.36,[withmirror('21a','S26',1.4,(.25,.0,1.72),(2.68,-.44,1.50),30)],[]),(.60,.63,[refl('21b','S26',4.9,(1.6,-.2,1.78),(vx,-.47,1.92),135),refl('21c','S26',4.9,(1.6,-.2,1.45),(vx,-.47,1.18),80),refl('21d','S26',4.9,(1.85,-.05,1.55),(3.52,-.60,1.50),150)],[(.36,.30),(.70,.64)]),(1,1,[refl('21e','S26',5.3,(2.55,-.66,1.42),(vx,-.46,1.70),34)],[]))
page('22',(.40,.40,[p('22a','S27',.7,(2.42,-.36,1.55),(1.60,-.50,1.68),19,roll=9,set=dict(world=dict(mirror=0))),refl('22b','S27',1.9,(2.42,-.36,1.55),(vx+.35-.7,-.50,1.68),19,roll=-9)],[(.62,.38)]),(1,1,[p('22c','S28',.40,(1.42,.62,1.42),(2.62,-.42,1.46),19,roll=-7,ground='white',nofg=('s',),fgx=('ornate','m_'),lw=1.1,fn=half('mirror',0,(2.60,-.45,1.62),(-1,-.1,.12),below=[((2.62,-.45,1.62),.34)],n=150,k=34,step=.03,rad=.011,fly=110,fl=(.35,1.15),cone=.6,fringe=60))],[]),edge='tlrb')
page('23',(.24,.28,[p('23a','S28',2.3,(1.45,-1.15,.32),(2.40,-.45,.30),30,roll=8),p('23b','S29',.9,(2.05,-.05,1.32),(1.32,-.43,1.68),35,roll=-7)],[(.46,.54)]),(.70,.65,[p('23e','S30',.50,(2.15,-.18,1.40),(1.46,-.45,1.60),33,roll=-6),p('23c','S30',1.05,(1.95,-.16,1.58),(1.42,-.45,1.63),40,roll=7)],[(.58,.50)]),(1,1,[p('23d','S30',2.9,(2.15,.04,1.34),(1.32,-.44,1.62),25,roll=-6)],[]))
page('24',(.22,.27,[p('24a','S31',.05,(2.1,-1.6,2.62),(.8,-.2,1.0),19,roll=-9),p('24b','S31',.95,(1.85,-.80,1.80),(1.0,-.45,1.80),70)],[(.44,.52)]),(.46,.42,[p('24c','S31',1.6,(1.95,-.74,1.77),(1.10,-.495,1.762),88)],[]),(1,1,[p('24d','S31',4.2,(2.22,-1.0,1.34),(1.12,-.50,1.60),18,roll=7)],[]))
page('25',(1,1,[p('25a','S31',4.64,(2.42,-1.0,1.46),(1.02,-.45,1.64),40,bang=1)],[]),edge='tlrb')
page('26',(1,1,[p('26a','S32',3.,(0,-.10,2.05),(0,-.0601,0),56,outl=22)],[]),edge='tlrb')
page('00',(1,1,[p('0a','S31',4.3,(2.20,-.88,1.28),(1.02,-.45,1.72),36)],[]),edge='tlrb')
P['0a'].update(cut=2.6,look='cover',sexp=.7,zoom=(1.32,.05,.16)); P['25a'].update(cut=2.6,look='bang',sexp=.32,zoom=(1.36,0,.14))
for g in PAGES:
    for id,q in layout(g):
        l,t,r,b=P[id].get('pop',(0,0,0,0)); x0,y0,x1,y1=max(0,int(min(a for a,_ in q))-l),max(0,int(min(c for _,c in q))-t),min(PW,int(max(a for a,_ in q))+r+1),min(PH,int(max(c for _,c in q))+b+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for id,q in P.items():
    if 'of' in q: q['res']=P[q['of']]['res']
for id,q in P.items():
    if q['s'] in('S16','S17','S18','S19'): q.setdefault('fexp',2.3); q.setdefault('bexp',.72); q.setdefault('sexp',1. if q['s']!='S19' else .62)
for id in('17c','17d','18a'): P[id]['tone']={'outfit_toigo_male_double':.004}
# little Shrimp, cut out for the "bonus page waiting" placeholder (bonus.py)
p('bonus','S03',.3,(12.7,-1.55,1.35),(10.36,1.34,1.0),58,res=(1000,1150),bang=1,sexp=1.15,rhi=2.6,lw=.72,pitch=6,set=dict(world=dict(hydrant=False)))
for id in('1a','3a','9d'): P[id]['sexp']=1.6
PANELS=P
if __name__=='__main__': print(' '.join(k for k in P if k!='bonus'))
