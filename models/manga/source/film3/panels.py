"""FINGER FOOD, chapter 3, draft 2: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). Every panel is a moment (t) of a film shot (s), seen by its own camera.
Same rules as chapter 1, draft 2: every arrest is shown in beats (shot, half thing and half spaghetti, collapse with what was worn left hanging, meatballs falling, landing); extreme cameras; slanted gutters."""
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
    import math; n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
ONE='tlrb'
# ------------------------------------------------------------------ what happens to the victims. These run inside Blender, from comic.py
def only(bpy,R):       # the cover: nobody but the two men and the spaghetti, on nothing
    for o in bpy.data.objects:
        n=[m.name for m in getattr(o.data,'materials',[]) or [] if m]
        if o.type in('MESH','CURVE','FONT') and not any(x.startswith(('Pasta','Shrimp','Trench','Felt','Hat','Bead','Cuff','Link','Tailcoat','Skin','outfit','shoes','Sauce','Hair','hair','eye','Eye','Nickel','Grip','Gun','Bore','Belt','Beef')) for x in n): o.animation_data_clear(); o.hide_render=True
def body(R,w): return list(R.A[w].p.parts.values())
def half(who,cut,hit,away,below=1,**k):
    """below=1: everything under cut is spaghetti. A list of (place, radius): only what is inside those balls, and what is under cut if cut is not 0"""
    def fn(bpy,R):
        import melt as M; f=M.below(cut) if below==1 else M.either(*[M.around(*b) for b in below],*([M.below(cut)] if cut else [])); M.melt(R,body(R,who) if who in R.A else list(R.THING[who]),f,hit,away,**k)
    return fn
def hang(who,parts,keep=()): return lambda bpy,R:__import__('melt').hang(R,who,parts,keep)
def fall(balls,rise=.6,thing=None): return lambda bpy,R:__import__('melt').falling(R,balls,rise,thing)
def ball(at,r,rise,names=('meatball',),**k):
    """one meatball in the air, instead of the film's own"""
    def fn(bpy,R):
        import melt as M
        for o in bpy.data.objects:
            if o.name.startswith(names): o.animation_data_clear(); o.hide_render=True
        M.meatball(at,r,4); M.mark(R,0,at,r,rise)
    return fn
def bullet(at,to,L=.05,r=.011,back=.8):
    """the bullet itself, on its way from at to to"""
    def fn(bpy,R):
        from mathutils import Vector as V; import people as Q, math
        a=V(at); d=(V(to)-a).normalized(); n,k=20,12; pr=[(-L,r*.9),(-L*.9,r),(0,r),(L*.35,r*.82),(L*.65,r*.5),(L*.8,.0005)]; v=[(x*math.cos(6.2832*j/n),x*math.sin(6.2832*j/n),z) for z,x in pr for j in range(n)]; me=bpy.data.meshes.new('gun_bullet'); me.from_pydata(v,[],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]+[tuple(range(n))[::-1]]); me.shade_smooth(); me.materials.append(Q.mat('Nickel',(.7,.7,.72),.25,1.)); o=Q.link(bpy.data.objects.new('gun_bullet',me)); o.matrix_world=d.to_track_quat('Z','Y').to_matrix().to_4x4(); o.location=a
        R.PT.update(b0=tuple(a-d*L),bu=tuple(a-d*back),br=tuple(a-d*L+V((0,0,r))),bf=tuple(a+d*back))
    return fn
def both(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
WK=.125; SX,SY=10.25,1.35; HX,HY=12.45,1.45
SE=(10.36,1.34); HE=(12.36,1.44)
# ------------------------------------------------------------------ the clue
page('00',(1,1,[p('0a','S17',3.2,(9.3,1.45,.30),(12.5,1.45,2.15),20,bs=1.75,fn=only,solid=1,drop=('hero','vo'))],[]),edge=ONE)
page('01',(.60,.68,[p('1a','S01',4.,(10.75,.72,.17),(9.62,1.55,1.30),17,roll=10)],[]),(1,1,[p('1b','S01',4.6,(12.1,.92,1.80),(11.02,1.35,1.86),105),p('1c','S02',.5,(10.50,4.05,1.04),(10.62,4.56,1.44),24,drop=('hero','vo'),roll=-8)],[(.60,.52)]),bg='black',edge='tlr')
page('02',(.56,.48,[p('2a','S02',1.5,(10.12,4.12,.92),(10.98,4.12,1.66),19,roll=-8)],[]),(1,1,[p('2b','S02',3.4,(10.34,4.10,1.42),(10.62,4.56,1.80),27,roll=12,drop=('hero','vo')),p('2c','S03',.45,(10.22,3.95,1.52),(11.02,4.12,1.63),29,roll=-6)],[(.48,.40)]))
page('03',(.30,.36,[p('3a','S03',.85,(10.52,4.12,1.60),(11.27,3.92,1.755),36,roll=-9)],[]),(.52,.50,[p('3b','S03',2.0,(10.44,4.22,1.80),(11.32,3.88,1.88),84)],[]),(.80,.76,[p('3c','S03',3.6,(10.72,4.06,1.38),(11.30,3.86,1.74),27,roll=8)],[]),(1,1,[p('3d','S04',1.2,(11.5,2.10,1.80),(10.60,2.21,1.90),72,drop=('h','paws'),set=dict(cam=dict(focus='s')))],[]))
page('04',(1,1,[p('4a','S04',1.8,(14.98,1.30,.24),(13.1,1.52,1.02),18,roll=-5)],[]),edge=ONE)
# ------------------------------------------------------------------ hands up
FB=(12.19,1.02,.62)
page('05',(.44,.36,[p('5a','S05',.6,(12.02,.80,.36),(12.42,1.20,.70),25,roll=-10,hide=('runner_knuckle',))],[]),(.70,.70,[p('5b','S05',.7,(11.45,.35,.52),(12.30,1.10,.55),44,ground='black',fn=ball(FB,.034,.34),roll=5),p('5c','S05',1.3,(12.02,.62,.24),(12.32,1.08,.17),40,ground='white',roll=-4,fn=ball((12.24,.98,WK+.03),.034,.3))],[(.50,.42)]),(1,1,[p('5d','S06',1.2,(11.62,1.08,1.42),(12.42,1.47,1.79),30,roll=7)],[]))
page('06',(.56,.64,[p('6a','S07',1.1,(11.42,1.16,1.42),(10.45,1.32,1.66),23,roll=-9)],[]),(1,1,[p('6b','S08',.50,(11.40,.90,1.12),(12.42,1.45,1.86),38,roll=8,ground='red'),p('6c','S08',1.05,(11.42,.95,1.95),(12.42,1.45,1.80),34,roll=-7)],[(.54,.46)]),edge='tlr')
page('07',(.34,.40,[p('7a','S08',2.4,(11.50,1.00,1.80),(12.40,1.45,1.82),44,roll=5)],[]),(.56,.54,[p('7b','S09',.6,(11.40,1.18,1.84),(10.40,1.34,1.90),100)],[]),(1,1,[p('7c','S10',1.6,(11.80,1.06,1.02),(12.42,1.46,1.80),25,roll=-9,ground='white')],[]))
page('08',(.24,.30,[p('8z','S11',.8,(11.36,1.02,1.80),(10.36,1.34,1.895),95)],[]),(1,1,[p('8a','S12',.46,(11.30,.85,1.60),(10.58,1.22,1.68),21,roll=10,bang=1)],[]),edge=ONE)
HS=(12.62,1.17,1.50)
page('09',(.50,.42,[p('9a','S12',.50,(12.35,.30,1.52),(12.72,1.35,1.62),33,roll=-6,ground='white',fn=bullet((13.02,1.02,1.60),(14.2,1.0,1.5),L=.10,r=.024,back=1.25))],[]),(1,1,[p('9b','S12',.46,(13.55,.35,.50),(13.76,1.5,.55),30,roll=5,ground='red',lw=1.1,fn=half('hydrant',.55,(13.70,1.42,.55),(.75,.10,.15),n=230,k=30,step=.026,rad=.0115,floor=WK,fly=60,fl=(.3,.8),cone=.6,fringe=26))],[]),edge=ONE)
HYB=[(13.72,1.44,.62,.060),(13.83,1.52,.86,.066),(13.65,1.50,1.13,.064)]
page('10',(.40,.46,[p('10a','S12',2.5,(13.55,-.10,.42),(13.75,1.5,.74),46,ground='black',fn=fall(HYB,.42)),p('10b','S12',.92,(11.45,1.0,1.70),(12.42,1.45,1.81),42,roll=-7)],[(.46,.54)]),(1,1,[p('10c','S13',.95,(14.35,.05,.34),(12.80,1.40,1.05),24,roll=7)],[]))
page('11',(.36,.30,[p('11a','S13',1.35,(11.95,.52,1.02),(12.35,1.10,1.20),32,roll=-8)],[]),(.66,.70,[p('11b','S13',2.3,(11.55,.42,1.10),(12.42,1.34,1.50),27,roll=6)],[]),(1,1,[p('11c','S13',2.95,(11.55,1.00,1.66),(12.42,1.46,1.80),44,roll=-5)],[]))
# ------------------------------------------------------------------ feeding time
page('12',(.27,.32,[p('12a','S14',.12,(14.2,2.35,.55),(14.9,3.3,.70),25,ground='red',roll=-7,fn=half('trash',.58,(14.82,3.2,.62),(.6,.5,.2),n=230,k=30,step=.03,rad=.0115,floor=WK,fly=50,fl=(.3,.7),fringe=26)),p('12b','S15',.08,(15.45,2.3,.65),(16.3,3.6,.92),25,ground='black',roll=7,fn=half('box',.80,(16.2,3.45,.85),(.6,.5,.2),n=260,k=32,step=.034,rad=.013,floor=WK,fly=60,fl=(.35,.9),fringe=30))],[(.54,.46)]),(1,1,[p('12c','S16',.44,(13.3,-4.55,.75),(15.6,-1.75,.80),21,ground='white',roll=-5,fn=half('car',.60,(14.5,-2.3,.60),(.5,-.7,.35),n=800,k=40,step=.05,rad=.024,floor=.0,fly=170,fl=(.8,2.2),cone=.8,fringe=110,lid=9))],[]),edge=ONE)
page('13',(.62,.54,[p('13a','S16',1.7,(10.95,-1.75,.24),(13.3,-.05,1.0),19,roll=-8)],[]),(1,1,[p('13b','S16',2.6,(11.50,.72,1.40),(12.42,1.44,1.62),22,roll=8),p('13c','S16',1.6,(11.15,.80,1.78),(10.37,1.31,1.86),54,drop=('h','paws','hit'),set=dict(hero=dict(blinks=[])))],[(.56,.50)]))
page('14',(1,1,[p('14a','S17',3.2,(9.35,-.70,.20),(12.35,1.45,2.75),17,bs=2.2,roll=-6)],[]),edge=ONE)
page('15',(1,1,[p('15a','S18',.37,(10.25,1.0,1.75),(12.4,1.45,2.05),15,roll=8,drop=('hero',))],[]),edge=ONE)
page('16',(.68,.60,[p('16a','S18',1.6,(11.30,.30,2.85),(10.50,1.32,1.85),19,roll=-9)],[]),(1,1,[p('16b','S18',1.6,(11.30,.40,.30),(10.38,1.35,.74),32,ground='black',roll=5)],[]))
# ------------------------------------------------------------------ the grievance
page('17',(.38,.44,[p('17a','S19',1.0,(11.35,1.00,2.02),(12.42,1.50,1.76),34,roll=-6)],[]),(1,1,[p('17b','S19',1.75,(11.86,1.20,1.68),(12.40,1.46,1.84),23,roll=9)],[]),edge='tlr')
page('18',(.36,.30,[p('18a','S19',3.7,(11.62,.98,1.70),(12.42,1.48,1.80),36,roll=6)],[]),(.68,.68,[p('18b','S20',.8,(11.15,.92,2.06),(10.40,1.34,2.40),25,roll=-9)],[]),(1,1,[p('18c','S21',.55,(11.22,.92,1.84),(12.40,1.46,1.80),95),p('18d','S21',1.3,(11.50,1.02,1.72),(12.42,1.47,1.75),44,roll=-4)],[(.52,.46)]))
page('19',(.56,.64,[p('19a','S22',.62,(11.72,.88,1.52),(12.42,1.42,1.94),18,roll=-8,sky=0.)],[]),(1,1,[p('19b','S23',.5417,(11.16,.68,1.50),(10.60,1.20,1.74),17,roll=9,bang=1)],[]),edge=ONE)
page('20',(.68,.76,[p('20a','S23',.50,(11.70,.82,1.82),(12.35,1.24,1.92),36,ground='red',roll=6,fn=None)],[]),(1,1,[p('20b','S23',2.45,(11.30,.25,1.55),(12.42,1.42,1.42),20,roll=-6)],[]),edge='tlr')
page('21',(.40,.46,[p('21a','S24',1.0,(-1.02,-.18,1.95),(.06,.08,.95),25,roll=11)],[]),(.72,.68,[p('21b','S24',4.05,(-.66,.03,.90),(.2,-.06,.78),26,roll=-5)],[]),(1,1,[p('21c','S24',4.4,(-.78,-.28,1.18),(.0,.55,1.26),32,roll=5)],[]))
# ------------------------------------------------------------------ his turn
page('22',(.26,.32,[p('22a','S25',.8,(11.30,.98,2.40),(10.40,1.34,2.42),64,roll=4)],[]),(1,1,[p('22b','S26',2.4,(11.17,1.02,2.18),(12.12,1.16,1.90),21,roll=-9,drop=('hero',))],[]))
page('23',(.30,.26,[p('23a','S27',.2,(11.71,.27,2.17),(11.565,.80,2.13),38,roll=5)],[]),(.56,.60,[p('23b','S27',.5,(11.71,.30,2.13),(11.585,.79,2.10),42,roll=-6)],[]),(1,1,[p('23c','S28',.45,(11.70,.90,1.72),(12.40,1.44,1.80),30,roll=6),p('23d','S28',1.35,(11.90,1.10,1.82),(12.38,1.45,1.82),30,roll=-9)],[(.46,.54)]))
page('24',(.30,.36,[p('24a','S29',.8,(11.10,1.02,2.30),(10.38,1.34,2.42),40,roll=-7)],[]),(.56,.52,[p('24b','S28',2.6,(11.42,1.78,1.86),(12.38,1.45,1.86),58)],[]),(1,1,[p('24c','S30',2.0,(11.15,1.10,1.94),(12.15,1.30,1.80),27,roll=7)],[]))
page('25',(.34,.28,[p('25a','S31',.75,(11.35,.72,1.78),(10.42,1.32,2.32),26,roll=8)],[]),(1,1,[p('25b','S31',1.17,(11.10,1.02,2.10),(10.47,1.28,2.20),16,roll=-9,bang=1)],[]),edge=ONE)
page('26',(1,1,[p('26a','S31',1.15,(11.35,.05,.80),(12.42,1.42,1.08),28,roll=5,ground='red',nofg=('s',),fn=half('h',1.28,(12.30,1.42,1.28),(.75,-.30,.22),n=620,rad=.0105,floor=WK,fly=130,fl=(.4,1.2),fringe=100))],[]),edge=ONE)
CB=[(12.36,1.30,.82,.082),(12.56,1.40,1.14,.086),(12.36,1.44,1.62,.082)]
page('27',(.56,.60,[p('27a','S31',1.95,(12.75,-.95,1.0),(12.42,1.45,.92),48,roll=-5,ground='red',nofg=('s',),fn=hang('h',('cuff',))),p('27b','S31',3.3,(11.95,-.55,.70),(12.45,1.45,1.0),50,ground='black',nofg=('s',),fn=fall(CB,.50))],[(.50,.42)]),(.78,.74,[p('27c','S31',3.3,(11.95,.26,.72),(12.45,1.45,.54),36,ground='white',nofg=('s',),roll=-4)],[]),(1,1,[p('27d','S31',3.2,(12.85,.35,.34),(10.7,1.35,1.45),20,roll=6)],[]))
# ------------------------------------------------------------------ hands
page('28',(.26,.30,[p('28a','S32',.4,(11.2,.70,.62),(12.42,1.45,.42),30,roll=-4)],[]),(1,1,[p('28b','S32',1.55,(11.42,1.02,.52),(12.40,1.45,.78),27,roll=7,bang=1)],[]))
page('29',(.56,.50,[p('29a','S33',.8,(11.52,1.08,.62),(12.38,1.45,.76),29,roll=-6)],[]),(.72,.74,[p('29b','S34',1.15,(11.45,.80,1.78),(10.36,1.34,1.885),105)],[]),(1,1,[p('29c','S34',1.3,(11.10,1.04,1.40),(10.38,1.32,1.76),25,roll=8)],[]))
page('30',(1,1,[p('30a','S34',2.73,(11.55,.78,1.60),(10.36,1.34,1.70),42,bang=1,cut=2.6,sexp=.32)],[]),edge=ONE)
page('31',(1,1,[p('31a','S35',3.,(0,-.10,2.05),(0,-.0601,0),50,outl=22)],[]),edge=ONE)
for q in P.values():
    if q['s'] in('S22','S23'): q.setdefault('sky',0.); q.setdefault('bexp',2.4)      # daylight
    if q['s'] in('S14','S15'): q.setdefault('drop',('gunfx',))
def onehand(bpy,R):      # ten years ago: the hand that waved, half fingers and half spaghetti
    import numpy as np; w=R.A['hx']; O=w.grip('Left',P['20a']['t']).translation; O=np.array(O); half('hx',0,tuple(O),(.6,.15,-.35),below=[(tuple(O+[0,0,-.070]),.085)],n=120,k=30,step=.016,rad=.0050,floor=WK,fly=60,fl=(.12,.42),cone=.6,fringe=0,lid=-.02)(bpy,R)
P['20a']['fn']=onehand; P['0a']['look']='cover'; P['30a']['look']='bang'
for g in PAGES:
    for id,q in layout(g): P[id]['box']=(int(min(a for a,_ in q)),int(min(b for _,b in q))); P[id]['res']=(int(max(a for a,_ in q))-P[id]['box'][0]+1,int(max(b for _,b in q))-P[id]['box'][1]+1)
PANELS=P
if __name__=='__main__': print(' '.join(k for k,v in P.items() if v['s']))
