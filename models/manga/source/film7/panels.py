"""NOISE COMPLAINT, chapter 7: pages, panels and cameras. Page size and margins come from trim.py. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face.
Staged by ../PANEL-GUIDE.md. Shrimp Detective is on the left and whoever he complains to is on the right in every encounter, so every bullet flies from left to right. The film leaves him out of two shots (S22, S26); here he is put in."""
from trim import PW,PH,SAFE as MG,FOOT,GT
import turns as T
from turns import cu,seq
PRINT=DRAFT2=True
P={}
def p(id,s,t,at=None,look=None,lens=None,fn=None,cam=None,**k):
    """cam: a turns.cu(...), run before fn"""
    c={a:b for a,b in(('at',at),('look',look),('lens',lens)) if b is not None}; P[id]=dict(s=s,t=t,cam=c,fn=seq(*[f for f in(cam,fn) if f]),**k); return id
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
# ------------------------------------------------------------------ what a panel changes. These run inside Blender, from comic.py
def S(): import shots; return shots
def only(*who,things=()):
    """the cover and the like: these people and things, on nothing"""
    def fn(bpy,R):
        k={o.name for w in who for o in R.A[w].p.parts.values()}
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in k and not T.root(o).name.startswith(tuple(things) or ('~',)): o.animation_data_clear(); o.hide_render=True
    return fn
half=T.half
def bigcricket(k=12):
    """half cricket, half spaghetti: enlarged k times about its feet, because the noodles of melt.py are made for people"""
    def fn(bpy,R):
        import melt as M,numpy as np; from mathutils import Matrix as X,Vector as V
        c=V(CK); o=R.THING['cricket'][0]; m=o.matrix_world.copy(); o.animation_data_clear(); o.rotation_mode='QUATERNION'; o.matrix_world=X.Translation(c)@X.Scale(k,4)@X.Translation(-c)@m; bpy.context.view_layer.update()
        n=np.array((-.64,.76,-.25)); n/=np.linalg.norm(n); q0=np.array(CK)+(.0,.0,.36); M.melt(R,[o],lambda q:(q-q0)@n+.02*M.wave(q,.4),tuple(q0),(-.64,.76,.35),n=230,k=30,step=.028,rad=.0125,floor=CK[2],fly=46,fl=(.3,.8),fringe=24,cone=.6)
    return fn
def hang(who,parts,keep=()): return lambda bpy,R:__import__('melt').hang(R,who,parts,keep)
def fall(balls,rise=.45): return lambda bpy,R:__import__('melt').falling(R,balls,rise)
def balls(x,y,z=.62,r=.082): return [(x-.14,y-.05,z,r),(x+.14,y-.02,z+.36,r*1.05),(x-.03,y,z+.86,r)]
def put(name,at,rot,sc=1.,r=.10,rise=.5,i='t'):
    """a thing they had with them: the one of its kind, shown here and nowhere else"""
    def fn(bpy,R):
        from mathutils import Matrix as X,Euler,Vector as V; import melt as M
        L=[o for o in bpy.data.objects if o.parent is None and o.name.startswith(name)]
        for o in L:
            for q in [o]+list(o.children_recursive): q.animation_data_clear(); q.hide_render=o is not L[-1]
        o=L[-1]; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(sc,)*3; M.mark(R,i,at,r,rise)
    return fn
def make(kind,**k):
    """a thing the shot does not have, from the film's own props"""
    def fn(bpy,R): import noise as NO; NO.keepers(kind) if kind in('beret','specs') else NO.PROP[kind]()
    return seq(fn,put(**k))
def palm(bpy,R):       # which way up the empty hand is
    a=R.A['s']; R.PT['palm']=tuple(a.grip('Left',R.pt).translation)
def drop(name): return T.gone(name)
E=dict(edge='tlrb')
WK=.125; DT=.79*1.04
SW=dict(look=0)
# ------------------------------------------------------------------ 1. the street, the office
full('00',p('0a','S37',1.6,cam=cu('s',14,-6,1.55,60,up=-.07,roll=-4),fn=only('s'),solid=1,drop=('vo','police'),set=lambda:dict(hero=dict(hands=S().ears,lean=lambda t:(3,0),face={'gape':[[0,.3]],'shock':[[0,.5]]}))))
page('01',(.58,.68,[p('1a','S01',2.9,(12.4,-2.2,4.4),(9.5,1.5,.6),27,roll=9,hide=('tree_small',))],[]),(1,1,[p('1b','S01',2.4,(10.1,.55,.18),(9.10,1.42,.52),22,roll=-8),p('1c','S02',1.5,cam=cu('s',-6,4,.60,52,up=.085,roll=6))],[(.46,.38)]),bg='black',edge='tblr')
full('02',p('2a','S03',2.4,(1.02,-.62,1.12),(.05,1.0,1.52),24,roll=6,hide=('tail',),felt=1))
page('03',(.30,.24,[p('3a','S03',1.6,cam=cu('s',12,-8,.72,36,up=.06,roll=-6),set=lambda:dict(hero=dict(look=S().at_(.30,.55,1.10))))],[]),(1,1,[p('3b','S04',1.3,(.045,.11,DT+.42),(.045,.395,DT),46,roll=-4,set=dict(gunlie=((.172,.262,DT+.018),2.98)))],[]))
# ------------------------------------------------------------------ 2. the bongos
page('04',(.56,.48,[p('4a','S05',2.9,(12.45,-.35,.50),(11.15,1.85,1.25),21,roll=-7,hide=('tail','tree_small'))],[]),(1,1,[p('4b','S05',2.42,(11.55,1.32,1.62),(11.76,1.98,1.10),34,roll=6),p('4c','S05',2.42,cam=cu('b',-8,-14,.70,40,up=.05,roll=-6))],[(.56,.48)]))
page('05',(.32,.38,[p('5a','S06',1.1,cam=cu('s',-26,-6,.80,36,up=.05,roll=-6))],[]),(.80,.74,[p('5b','S07',2.8,(11.05,1.02,1.38),(11.74,2.30,1.45),28,roll=7)],[]),(1,1,[p('5c','S06',1.5,cam=cu('s',-10,2,.55,62,up=.085,roll=0))],[]))
page('06',(.62,.70,[p('6a','S08',.58,(10.45,-1.35,1.05),(10.85,1.8,1.36),25,roll=-8,bang=1,hide=('tree_small',))],[]),(1,1,[p('6b','S08',.60,cam=cu('b',-14,-2,.78,42,up=.06,roll=7),ground='white',set=dict(b=dict(face={'shock':[[0,1.4]],'smile':[[0,-.2]],'gape':[[0,.4]]})))],[]),**E)
full('07',p('7a','S08',.58,(11.45,.35,.80),(11.80,2.28,1.10),30,roll=-6,ground='red',fgr=('bongos',),nofg=('s',),fn=half('b',1.30,(11.70,2.20,1.36),(.85,.40,.15),n=560,rad=.0105,floor=WK,fly=100,fl=(.4,1.15),fringe=70,cone=.55)))
BP=(11.75,2.35)
page('08',(.48,.42,[p('8a','S08',1.12,(11.0,-.05,1.25),(11.76,2.25,1.0),42,roll=5,ground='white',fgr=('bongos',),nofg=('s',),pl=.40),p('8b','S08',3.2,(11.45,-.20,.62),(11.75,2.30,.92),42,ground='black',nofg=('s',),fgr=('bongos',),fn=fall([(11.43,2.05,.85,.09),(12.05,2.1,1.15,.095),(11.75,2.1,1.62,.09)]))],[(.46,.54)]),(1,1,[p('8c','S08',3.0,(12.55,.55,.42),(10.95,1.88,1.08),20,roll=-6,hide=('tail','tree_small'))],[]))
# ------------------------------------------------------------------ 3. the chips
CPX=(15.6,2.55)
page('09',(.60,.52,[p('9a','S09',.6,(14.95,1.02,1.18),(15.60,2.50,1.42),26,roll=8)],[]),(1,1,[p('9b','S10',1.0,cam=cu('c',8,-4,.46,48,up=.0,roll=-5)),p('9c','S09',.6,(15.22,1.50,1.46),(15.60,2.36,1.26),46,roll=6)],[(.52,.60)]))
page('10',(.26,.32,[p('10a','S06',1.0,cam=cu('s',-22,-4,.66,46,up=.08,roll=5))],[]),(.70,.64,[p('10b','S10',1.9,(14.95,1.45,1.50),(15.58,2.52,1.52),32,roll=-7)],[]),(1,1,[p('10c','S10',2.3,cam=cu('c',-6,-2,.42,44,up=.01,roll=4))],[]))
page('11',(.50,.42,[p('11a','S11',.42,(14.25,-1.0,.95),(14.72,2.1,1.34),26,roll=8,bang=1,hide=('tree_small',))],[]),(1,1,[p('11b','S11',.42,(14.85,.35,.95),(15.68,2.50,1.02),32,roll=-6,ground='red',nofg=('s',),fgr=('chipbag',),fn=half('c',1.24,(15.52,2.44,1.24),(.85,.40,.15),n=560,rad=.0102,floor=WK,fly=110,fl=(.4,1.1),fringe=70,cone=.55))],[]),**E)
page('12',(.52,.58,[p('12a','S11',2.4,(15.10,.15,1.05),(15.62,2.50,.98),40,ground='black',nofg=('s',),fgr=('chipbag',),fn=seq(fall([(15.42,2.45,.72,.082),(15.80,2.5,1.0,.086)]),put('chipbag',(15.60,2.42,1.50),(.5,.5,.3),1.7,.16,.42)))],[]),(1,1,[p('12b','S11',2.4,(15.05,1.05,.95),(15.60,2.52,.46),34,roll=-5,fn=put('chipbag',(15.60,2.40,.60),(-.45,.25,.3),1.6)),p('12c','S11',2.1,cam=cu('s',-22,-6,.72,38,up=.05,roll=6),set=dict(hero=dict(gun=dict(up=9))))],[(.56,.48)]))
# ------------------------------------------------------------------ 4. the library
page('13',(.62,.54,[p('13a','S12',1.9,(-1.45,-1.55,2.35),(.02,1.15,1.15),24,roll=8)],[]),(1,1,[p('13b','S12',1.9,cam=cu('s',-28,-5,.85,33,up=.02,roll=-6))],[]))
page('14',(.72,.80,[p('14a','S13',1.05,cam=cu('l',10,-5,.95,31,up=.03,roll=-7),hide=('shade',))],[]),(1,1,[p('14b','S12',2.2,cam=cu('s',-6,4,.56,58,up=.085,roll=4))],[]),**E)
page('15',(.46,.54,[p('15a','S14',.42,(-1.35,-1.15,1.45),(-.05,1.05,1.40),23,roll=-9,bang=1)],[]),(1,1,[p('15b','S14',.42,(.42,-.42,1.62),(.76,1.40,1.40),40,roll=5,ground='red',nofg=('s',),fn=half('l',1.22,(.66,1.36,1.24),(.85,.40,.15),n=460,rad=.0095,floor=.86,fly=90,fl=(.35,1.),fringe=60,cone=.55))],[]),**E)
page('16',(.40,.34,[p('16a','S14',2.8,(.42,-.45,1.55),(.72,1.40,1.42),44,ground='black',nofg=('s',),fgr=('specsk',),fn=seq(fall([(.52,1.36,1.32,.062)],.3),put('specsk',(.80,1.32,1.56),(.3,.0,.3),2.6,.08,.32)))],[]),(.74,.68,[p('16b','S14',2.8,(.45,.35,1.42),(.72,1.40,1.16),36,roll=6,fn=put('specsk',(.72,1.24,1.31),(.35,.0,.25),1.7))],[]),(1,1,[p('16c','S14',2.6,cam=cu('s',-24,-6,.80,33,up=.04,roll=-6),set=dict(hero=dict(gun=dict(up=9))))],[]))
# ------------------------------------------------------------------ 5. the mime
page('17',(.60,.68,[p('17a','S15',1.0,(8.45,-.75,1.30),(7.62,1.75,1.12),23,roll=8,hide=('tail',))],[]),(1,1,[p('17b','S15',2.2,cam=cu('s',-20,-6,.78,33,up=.04,roll=-6))],[]))
page('18',(.52,.46,[p('18a','S16',1.2,(7.92,.95,1.52),(8.36,1.95,1.50),30,roll=-6)],[]),(1,1,[p('18b','S17',1.3,cam=cu('s',-16,-8,.62,34,up=.05,roll=8))],[]))
page('19',(.46,.52,[p('19a','S18',.46,(7.15,-1.10,.85),(7.62,1.72,1.34),25,roll=-8,bang=1)],[]),(1,1,[p('19b','S18',.46,(7.95,.10,1.05),(8.42,1.95,1.18),33,roll=6,ground='black',nofg=('s',),fn=half('q',1.32,(8.30,1.92,1.34),(.85,.40,.15),n=560,rad=.0105,floor=WK,fly=100,fl=(.4,1.1),fringe=70,cone=.55))],[]),**E)
page('20',(.40,.46,[p('20a','S18',2.4,(7.95,-.15,.95),(8.36,1.95,.86),38,ground='white',nofg=('s',),fgr=('beret',),fn=seq(fall([(8.16,1.92,.74,.080),(8.58,1.95,1.02,.084)]),put('beret',(8.36,1.90,1.30),(.35,.4,0),1.5,.15,.40)))],[]),(1,1,[p('20b','S18',2.4,(8.85,.05,.30),(7.80,1.72,1.02),21,roll=6,hide=('tail',),fn=put('beret',(8.35,1.94,.575),(.12,.10,0),1.5))],[]))
# ------------------------------------------------------------------ 6. six shots, then he reloads
def rounds(*out):
    """how far each of the six bullets still sticks out of its chamber, metres"""
    def fn(bpy,R):
        from mathutils import Matrix as X
        B=sorted((o for o in bpy.data.objects if o.name.startswith('bullet')),key=lambda o:o.name)
        for o,d in zip(B,out): m=o.matrix_world.copy(); o.animation_data_clear(); o.rotation_mode='QUATERNION'; o.matrix_world=m@X.Translation((0,0,-d))
    return fn
CL=('tree_small','street_lamp')
page('21',(.44,.50,[p('21a','S19',3.3,(9.72,1.98,1.70),(10.235,1.665,1.40),60,roll=-5,hide=CL,fn=rounds(.045,.060,.050,.085,.055,.048))],[]),(1,1,[p('21b','S19',3.3,(9.86,1.86,1.68),(10.245,1.665,1.43),92,roll=8,hide=CL,fn=rounds(.004,.016,.010,.022,.012,.006)),p('21c','S19',4.3,(9.72,1.98,1.66),(10.215,1.665,1.385),74,roll=-8,hide=CL)],[(.54,.46)]))
page('22',(.52,.44,[p('22a','S20',1.2,(-1.15,-1.75,2.35),(.10,.95,1.05),21,roll=-8)],[]),(.72,.76,[p('22b','S20',2.4,cam=cu('s',14,4,.70,40,up=.06,roll=5))],[]),(1,1,[p('22c','S20',4.6,cam=cu('s',0,0,.50,62,up=.085,roll=-4))],[]))
# ------------------------------------------------------------------ 7. going by looks
def shooter(who,at,yaw,tx,ty,shot):
    def f(): s=S(); return dict(hero=s.ST(at,yaw,look=s.at_(tx,ty,1.6),gun=dict(to=(tx,ty,1.42),up=.05,shots=[shot],down=shot+1.)))
    return f
SU=shooter('u',(10.25,1.3),112,11.9,2.0,3.05); SE=shooter('e',(11.95,1.3),110,13.6,1.9,2.65)
def wave(id): pass
page('23',(.26,.32,[p('23a','S21',1.0,cam=cu('s',-18,-6,.70,38,up=.05,roll=-6))],[]),(.60,.54,[p('23b','S22',1.5,(11.25,.72,1.50),(11.88,1.98,1.56),32,roll=6,set=dict(vo=[('u1',.25)]))],[]),(1,1,[p('23c','S22',3.02,(11.25,-.25,1.20),(11.98,1.98,1.24),34,roll=-6,ground='red',nofg=('s',),drop=('anim',),set=SU,fn=half('u',1.26,(11.80,1.94,1.30),(.85,.40,.15),n=560,rad=.0105,floor=WK,fly=100,fl=(.4,1.1),fringe=70,cone=.55))],[]),edge='')
page('24',(.44,.38,[p('24a','S23',.7,(13.55,.55,1.10),(14.05,1.95,1.38),23,roll=7)],[]),(1,1,[p('24b','S23',1.38,(12.95,-.75,1.12),(13.75,1.85,1.12),29,roll=-7,ground='black',fn=half('h',1.28,(14.18,2.04,1.34),(.85,.40,.15),n=600,rad=.0105,floor=WK,fly=110,fl=(.4,1.1),fringe=80,cone=.55))],[]),**E)
page('25',(.30,.25,[p('25a','S24',1.5,(8.72,1.10,1.40),(9.27,2.12,1.45),32,roll=-7),p('25b','S25',.75,cam=cu('s',-14,-4,.64,42,up=.06,roll=6))],[(.58,.50)]),(.74,.68,[p('25c','S25',1.52,(8.85,-.35,.95),(9.26,2.15,1.16),30,roll=6,ground='red',nofg=('s',),fgr=('baguette',),fn=half('p',1.24,(9.18,2.12,1.30),(.85,.40,.15),n=560,rad=.0105,floor=WK,fly=110,fl=(.4,1.1),fringe=70,cone=.55))],[]),(1,1,[p('25d','S25',2.8,(8.80,.70,.85),(9.30,2.2,.42),30,roll=-5)],[]))
page('26',(.36,.42,[p('26a','S26',1.4,(13.95,.55,.95),(13.62,1.86,1.32),29,roll=-8),p('26b','S26',2.2,(14.20,1.32,1.32),(13.86,1.86,1.20),46,roll=8)],[(.52,.44)]),(1,1,[p('26c','S26',2.62,(12.25,-.95,1.08),(12.95,1.65,1.12),29,pl=.42,roll=-6,ground='white',set=SE,hide=('street_lamp','tree_small'),fn=half('e',1.26,(13.48,1.86,1.30),(.85,.40,.15),n=560,rad=.0105,floor=WK,fly=110,fl=(.4,1.1),fringe=70,cone=.55))],[]))
full('27',p('27a','S27',2.6,(12.75,-.35,2.75),(10.35,2.15,.55),21,roll=-7,hide=('tree_small',)))
page('28',(.62,.56,[p('28a','S28',1.4,(10.3,1.38,1.72),(10.3,1.735,1.437),40,roll=-5)],[]),(1,1,[p('28b','S29',.5,(8.35,-1.9,.35),(10.0,1.6,1.35),20,roll=7)],[]))
# ------------------------------------------------------------------ 8. the cricket
CK=(11.15,-.30,.131); QS=(10.3,1.3)
def grown(k):
    def fn(bpy,R):
        from mathutils import Matrix as X,Vector as V; c=V(CK); o=R.THING['cricket'][0]; m=o.matrix_world.copy(); o.animation_data_clear(); o.rotation_mode='QUATERNION'; o.matrix_world=X.Translation(c)@X.Scale(k,4)@X.Translation(-c)@m
    return fn
def flat(bpy,R):       # a ladle of sauce for a cricket
    for o in bpy.data.objects:
        if o.name.startswith('runner_sauce'): o.scale.z*=.5
def aim(up=.02,shot=1.25,t0=None): return lambda:dict(hero=S().ST(QS,28,look=S().at_(11.15,-.30,.15),face={'frown':[[0,.45]]},gun=dict(to=(11.15,-.30,.16),up=up,shots=[shot],down=9)))
page('29',(.36,.42,[p('29a','S29',.9,(10.75,.30,1.38),(10.33,1.25,1.66),33,roll=-5),p('29b','S29',2.3,cam=cu('s',14,2,.72,40,up=.07,roll=6))],[(.50,.44)]),(1,1,[p('29c','S30',.6,(11.03,-.60,.205),(CK[0],CK[1],.165),46,roll=-5)],[]))
page('30',(.66,.58,[p('30a','S30',1.0,(11.10,-.56,.165),(10.84,.6,.62),18,roll=7,set=aim(-1,9),hide=('tail','tree_small'))],[]),(1,1,[p('30b','S30',1.20,(8.15,.30,1.05),(10.6,.62,.92),23,roll=-6,set=aim(-1),bang=1,fn=grown(2.2),hide=('tail','tree_small','street_lamp','planter','metal_trash'))],[]),**E)
page('31',(.40,.46,[p('31a','S30',1.0,(9.95,-3.9,.95),(11.15,-.3,.62),46,roll=4,ground='red',fgr=('cricket',),fn=bigcricket())],[]),(1,1,[p('31b','S30',2.4,(11.02,-.60,.215),(CK[0],CK[1],.150),46,roll=-5,fn=flat)],[]))
page('32',(.46,.40,[p('32a','S31',.9,cam=cu('s',-16,-6,.80,34,up=.04,roll=-5))],[]),(1,1,[p('32b','S31',2.9,cam=cu('s',4,-2,.66,30,up=.07,roll=6))],[]))
page('33',(.52,.60,[p('33a','S31',4.0,(8.9,-.55,.42),(10.45,2.2,1.85),21,roll=-14,hide=('street_lamp','tree_small'))],[]),(1,1,[p('33b','S31',4.1,cam=cu('s',-4,0,.55,52,up=.085,roll=8))],[]),**E)
# ------------------------------------------------------------------ 9. the noisy man
full('34',p('34a','S32',3.2,(.55,-1.9,.45),(.0,1.9,1.66),22,roll=-6,drop=('police','k','j')))
page('35',(.34,.40,[p('35a','S34',1.8,cam=cu('k',8,-4,.90,32,up=.04,roll=-6),ground='white'),p('35b','S34',3.7,cam=cu('j',-6,-4,.90,32,up=.04,roll=6),ground='red')],[(.56,.48)]),(.72,.66,[p('35c','S35',1.2,(.84,-.55,1.45),(1.0,-2.05,1.60),25,roll=7,ground='white')],[]),(1,1,[p('35d','S35',2.7,cam=cu('j',2,-6,1.0,36,up=.03,roll=-6),ground='red')],[]))
page('36',(.60,.52,[p('36a','S36',1.8,(.95,.55,.85),(.10,-2.2,1.48),25,roll=-8,hide=('tail',),sky=0.,bexp=6.)],[]),(1,1,[p('36b','S37',1.5,cam=cu('s',20,-10,.72,28,up=.04,roll=7))],[]))
page('37',(.58,.64,[p('37a','S38',1.7,(-.62,-.35,1.38),(.02,1.95,1.55),25,roll=6)],[]),(1,1,[p('37b','S39',.9,cam=cu('s',14,-2,.66,40,up=.06,roll=-6)),p('37c','S40',.8,cam=cu('n',-6,0,.80,40,up=.05,roll=5))],[(.48,.54)]))
full('38',p('38a','S40',2.0,(-.35,-1.25,.78),(.03,1.85,1.60),21,roll=9))
# ------------------------------------------------------------------ 10. no more bullets
page('39',(.42,.36,[p('39a','S41',.6,(.22,-.62,1.42),(-.50,-1.75,1.56),25,roll=-7)],[]),(.68,.72,[p('39b','S41',.96,(-.42,-1.02,1.62),(-.50,-1.42,1.50),40,roll=6),p('39c','S41',1.7,cam=cu('s',-14,2,.70,40,up=.06,roll=-5))],[(.46,.54)]),(1,1,[p('39d','S41',2.62,(.02,-.95,1.52),(-.50,-1.60,1.53),30,roll=7)],[]))
page('40',(.42,.48,[p('40a','S42',1.4,cam=cu('s',30,-4,.86,30,up=.02,roll=6))],[]),(1,1,[p('40b','S42',3.6,cam=cu(('s','Left'),48,6,.80,36,up=.06,roll=-7),hide=('tail',)),p('40c','S42',4.2,cam=cu('s',22,2,.58,48,up=.08,roll=6))],[(.56,.48)]))
page('41',(.62,.56,[p('41a','S43',1.4,(-.75,-1.80,1.62),(-.735,-1.43,1.32),56,roll=-5)],[]),(1,1,[p('41b','S44',1.3,cam=cu('s',12,-6,.66,33,up=.05,roll=6))],[]))
page('42',(.36,.30,[p('42a','S45',1.4,(.80,-.55,1.45),(1.0,-2.05,1.64),26,roll=-6,ground='white')],[]),(.68,.74,[p('42b','S47',.12,(.10,-.55,1.25),(0,1.9,1.62),26,roll=7)],[]),(1,1,[p('42c','S48',.5,(1.02,-.80,1.60),(1.02,-2.05,1.62),26,roll=-6,ground='red')],[]),**E)
def lastset():
    s=S(); return dict(band=s.LOUD,n=s.NN(face={'smile':[[0,.8]],'shock':[[0,.9]],'gape':[[0,.8]]}),prop=s.STK,fill=[((-1.4,-2.2,2.4),(-.5,-.3,1.6),.7,60,(1,.9,.8))],blow=(.42,-.25,.95),hatoff=.2,hero=s.P((-.72,-.35),4,look=s.at_(-.3,-4,1.7),lean=lambda t:(-5,0),face={'shock':[[0,1.7]],'gape':[[0,.8]],'sway':[[0,.8]]},blinks=[]))
full('43',p('43a','S49',.75,(-.38,-1.50,1.04),(-.26,.4,1.90),19,roll=-6,drop=('glow','police'),set=lastset))
P['0a'].update(look='cover')
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
