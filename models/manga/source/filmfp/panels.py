"""FRESH PASTA, the bonus comic: pages, panels and cameras. Page size and margins come from trim.py (7 x 10 in print, with bleed). Every panel is a moment (t) of a film shot (s), seen by its own camera.
Sides: in the kitchen Mom is on the left and the boy on the right. In the gym the camera stays on one side of the room, so the boy is always on the left, looking right, and the photographer on the right, looking left. At the fridge Mom is on the left.
Blue is for raw blue shrimp: the boy and his mom."""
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
def half(who,cut,hit,away,below=1,lift=None,**k):
    """cut: a height, or (place, radius) for a round bite. lift: the beret, where it hangs"""
    def fn(bpy,R):
        import melt as M; O=body(R,who)
        if lift:
            b=R.A[who].p.parts['beret']; O=[o for o in O if o is not b]; b.animation_data_clear(); b.hide_render=True; put(beret(bpy),*lift)
        M.melt(R,O,M.around(*cut) if isinstance(cut,tuple) else M.below(cut) if below else M.above(cut),hit,away,**k)
    return fn
def beret(bpy):
    import noise as NO
    L=[o for o in bpy.data.objects if o.name.startswith('beret') and o.get('spare')]
    if L: return L[0]
    for o in bpy.data.objects:
        if o.name.startswith('beret'): o.animation_data_clear(); o.hide_render=True; [(c.animation_data_clear(),setattr(c,'hide_render',True)) for c in o.children]
    o=NO.beret(); o['spare']=1; return o
def put(o,at,rot=(0,0,0)): o.animation_data_clear(); o.hide_render=False; o.rotation_mode='XYZ'; o.location=at; o.rotation_euler=rot; o.scale=(1,1,1)
def hang(at,rot=(0,0,0)): return lambda bpy,R:put(beret(bpy),at,rot)
def fall(balls,rise=.6,at=None,rot=(0,0,0)):
    def fn(bpy,R):
        import melt as M; M.falling(R,balls,rise)
        if at: put(beret(bpy),at,rot); M.mark(R,'t',at,.13,rise)
    return fn
def only(bpy,R):       # the cover: him, on nothing
    k={o.name for a in R.A.values() for o in a.p.parts.values()}
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o.name not in k: o.animation_data_clear(); o.hide_render=True
def nophoto(bpy,R):       # it is spaghetti by now
    for o in bpy.data.objects:
        if o.name.startswith('pic') or (o.parent and o.parent.name.startswith('picture')): o.animation_data_clear(); o.hide_render=True
def gaze(w,at,wt=.8,**k):       # somebody looks somewhere else than in the film
    def f():
        from shots import at_
        return {w:dict(look=at_(*at,w=wt),**k)}
    return f
def pat(s):       # Mom's hand is on top of his head, so that his eyes show
    from shots import H,hands
    s['o']['hands']=hands(R=H(lambda t:[.18,.44,.34],(.2,1,0),(0,0,-1),30,pole=(1,-.2,-.6)))
CAM=('cam_',); BIT=('bowl','cereal','milk','spoon')
NT=dict(world=dict(tripod=0)); D22=dict(world=dict(tripod=0),cam=dict(focus=(0,0,1)))
def refill(bpy,R): import pasta as PA; PA.nest(PA.BOWL,PA.TH)
# ------------------------------------------------------------------ the kitchen
splash('00',p('0a','S14',1.7,(-.34,.42,1.50),(0,1.28,1.40),40,fn=only,solid=1,roll=-5,sexp=1.3,set=gaze('m',(-.30,.45,1.40),1.,face={'smile':[[0,.9]],'shock':[[0,.35]]})))
page('01',(.62,.56,[p('1a','S01',3.0,(1.75,-1.75,2.25),(-.15,1.25,.92),23,roll=-6)],[]),(1,1,[p('1b','S01',3.0,(-.12,.02,1.24),(.10,1.13,1.22),38,roll=5,set=gaze('m',(-.10,.1,1.22),.9))],[]),edge='tlrb',bg='black')
splash('02',p('2a','S02',1.4,(.02,-.50,1.12),(-.14,1.1,1.16),27,roll=4,set=gaze('m',(-.05,-.3,1.25),.9),mk=pat))
page('03',(.30,.36,[p('3a','S03',1.0,(-.16,.36,.98),(.12,.80,.67),36,roll=-5,drop=('m','o'),set=dict(cam=dict(focus=(0,0,1))))],[]),(.66,.62,[p('3b','S03',1.0,(.10,.28,1.20),(.10,1.10,1.20),52,drop=('o',)),p('3c','S06',2.2,(-.10,.05,1.66),(-.40,1.0,1.66),36,roll=-5,drop=('m',),set=gaze('o',(.10,1.0,1.25)))],[(.52,.46)]),(1,1,[p('3d','S03',.75,(.42,.10,1.06),(.02,1.13,1.16),30,roll=6)],[]),bg='black')
page('04',(.40,.46,[p('4a','S03',2.75,(-.16,.12,1.14),(.09,1.13,1.18),36,roll=-5,drop=('o',))],[]),(1,1,[p('4b','S04',1.6,(.10,.36,1.10),(.10,1.10,1.21),34,roll=5)],[]),bg='black',edge='tlrb')
page('05',(.56,.50,[p('5a','S05',.40,(1.12,.05,1.12),(.06,.92,.94),29,roll=5)],[]),(1,1,[p('5b','S05',.42,(.42,.20,.86),(.10,.80,.71),40,ground='black',drop=('m',),fgx=BIT,set=dict(cam=dict(focus=(0,0,1))),fn=half('cereal',.690,(.10,.80,.72),(.3,-.2,.9),below=0,n=26,k=15,step=.011,rad=.0044,floor=.690,fly=16,fl=(.08,.20),cone=.6,fringe=8))],[]),edge='tlrb',bg='black')
page('06',(.42,.36,[p('6a','S06',.4,(.36,.22,.90),(.10,.80,.71),40,ground='white',drop=('m','o'),fgx=('bowl',),set=dict(piles=[],cam=dict(focus=(0,0,1))),fn=refill)],[]),(1,1,[p('6b','S06',2.2,(-.02,-.75,1.12),(-.16,1.0,1.08),24,roll=-4,set=dict(piles=[]),fn=refill)],[]),bg='black')
# ------------------------------------------------------------------ picture day
splash('07',p('7a','S07',3.2,(-2.55,-.80,1.05),(.25,.60,1.30),26,roll=-5,set=dict(j=dict(at=(2.2,-1.05),yaw=100))))
page('08',(.58,.52,[p('8a','S07',1.0,(-1.05,.05,.72),(.0,1.32,1.02),26,roll=-5,drop=('p','j','mop')),p('8b','S07',1.0,(-.55,1.10,1.42),(.02,.20,1.30),58,ground='white',drop=('m','p','j','mop'),fgx=CAM,set=dict(cam=dict(focus=(0,0,1))))],[(.56,.50)]),(1,1,[p('8c','S08',.9,(-.92,.62,1.50),(.0,-.02,1.56),30,roll=5)],[]),bg='black')
page('09',(.52,.46,[p('9a','S09',.2,(-.62,.45,1.36),(0,1.27,1.44),36,roll=-5,set=gaze('m',(-.35,.75,.1)))],[]),(1,1,[p('9b','S09',1.9,(-.55,.55,1.15),(0,1.27,1.50),34,roll=5,set=gaze('m',(-.2,.9,3.4)))],[]),bg='black')
page('10',(.34,.40,[p('10a','S10',1.4,(-.62,.48,1.66),(-.06,-.16,1.63),34,roll=4)],[]),(1,1,[p('10b','S11',2.4,(.22,1.25,1.66),(-.12,-.05,1.60),36,roll=-5),p('10c','S11',2.4,(-.62,.72,1.66),(-.30,.13,1.70),72,ground='red',fgx=('birdie',),nofg=('p',),set=NT)],[(.60,.52)]),bg='black')
page('11',(1,1,[p('11a','S12',1.2,(-.95,.30,1.18),(0,1.32,1.30),30,roll=6,set=gaze('m',(-2.2,1.6,1.6)))],[]),edge='',bg='black')
page('12',(.27,.32,[p('12a','S13',.45,(-.80,.62,1.60),(-.06,-.14,1.58),34,roll=-4)],[]),(.60,.55,[p('12b','S13',1.6,(-.52,.46,1.62),(-.06,-.10,1.585),36,roll=5)],[]),(1,1,[p('12c','S13',2.6,(-.32,.44,1.60),(-.02,-.05,1.60),40,roll=-7)],[]),bg='black')
splash('13',p('13a','S14',1.7,(-.30,.50,1.50),(0,1.28,1.44),34,roll=-6,ground='black',sexp=1.3))
LV=[(-.2,.2,.78,.085),(.18,.30,1.02,.085),(-.05,.22,1.32,.08)]
page('14',(.42,.50,[p('14a','S15',.42,(-2.05,.55,1.32),(0,.52,1.20),27,roll=-5,drop=('j','mop'))],[]),(1,1,[p('14b','S15',.43,(-1.15,1.10,1.10),(0,.20,1.02),29,ground='white',drop=('p','j','mop','m','beams'),fgx=CAM,set=dict(cam=dict(focus=(0,0,1))),fn=half('camera',1.30,(0,.30,1.44),(.1,-1,.25),below=0,n=110,k=17,step=.026,rad=.0105,fly=34,fl=(.2,.5),cone=.7,fringe=14))],[]),edge='tlrb',bg='black')
page('15',(.56,.50,[p('15a','S15',.95,(-1.35,1.05,1.0),(.10,.24,.66),36,ground='white',drop=('p','j','mop','m','beams'),set=dict(cam=dict(focus=(0,0,1)))),p('15b','S15',2.5,(-1.25,1.05,.62),(.25,.28,.62),40,ground='black',drop=('p','j','mop','m','beams'),set=dict(cam=dict(focus=(0,0,1))),fn=fall(LV,.42))],[(.52,.46)]),(1,1,[p('15c','S15',2.5,(-1.35,1.15,.72),(.20,.12,.46),30,roll=5,drop=('j','mop','m','beams'),set=dict(cam=dict(focus='p')))],[]),bg='black')
page('16',(.46,.40,[p('16a','S16',.6,(-.95,.75,.75),(.06,-.10,1.42),28,roll=6)],[]),(1,1,[p('16b','S16',1.2,(-.55,.52,1.52),(.02,-.16,1.58),34,roll=-4,set=gaze('p',(-.1,1.2,1.4)))],[]),bg='black')
page('17',(.60,.54,[p('17a','S17',1.5,(-1.25,1.55,1.32),(.62,.22,.78),24,roll=5,drop=('tripod',),set=dict(world=dict(tripod=0)))],[]),(1,1,[p('17b','S18',2.4,(-1.0,.86,1.50),(.0,-.02,1.46),30,roll=-5)],[]),bg='black')
page('18',(.38,.44,[p('18a','S18',2.4,(-.55,.50,1.60),(-.05,-.15,1.60),33,roll=5)],[]),(1,1,[p('18b','S19',.2,(-.40,.62,1.48),(0,1.27,1.50),42,roll=-4),p('18c','S19',.9,(-.24,.80,1.50),(.0,1.24,1.51),40,roll=4)],[(.54,.46)]),bg='black')
splash('19',p('19a','S19',2.6,(-.02,.36,1.54),(0,1.30,1.44),38,sexp=1.25))
page('20',(.50,.58,[p('20a','S19',3.40,(-.62,1.0,1.40),(0,.18,1.42),40,ground='black',drop=('m','beams'),fgx=CAM,hit=(0,.21,1.53),halo=14,set=dict(cam=dict(focus=(0,0,1))))],[]),(1,1,[p('20b','S19',3.58,(-.26,.58,1.42),(0,1.26,1.49),30,roll=-5,ground='white')],[]),edge='tlrb',bg='black')
splash('21',p('21a','S20',.36,(-2.0,.42,1.10),(.0,.50,1.42),24,roll=-7,bang=1))
splash('22',p('22a','S20',.40,(-1.55,.52,1.12),(0,-.22,1.24),27,roll=5,ground='white',drop=('m','beams'),fgx=('beret',),set=D22,fn=half('p',1.50,(0,-.10,1.66),(.1,-1,.1),below=0,lift=((0,-.20,2.12),(-.35,-.55,0)),n=380,k=24,rad=.0115,step=.024,fly=60,fl=(.35,.8),cone=.6,fringe=30,lid=.6)))
MB=[(-.16,-.30,1.00,.085),(.20,-.18,1.30,.088),(-.10,-.22,1.62,.084)]
page('23',(.56,.50,[p('23a','S20',.90,(-1.7,.75,1.05),(0,-.22,.98),36,ground='white',drop=('m','beams'),fgx=('beret',),set=D22,fn=hang((0,-.22,1.86),(-.35,-.55,0))),p('23b','S20',2.8,(-1.7,.75,.80),(0,-.22,.95),36,ground='white',drop=('m','beams'),fgx=('beret',),set=D22,fn=fall(MB,.42,(.02,-.22,1.98),(-.6,-.5,.2)))],[(.50,.44)]),(1,1,[p('23c','S20',2.8,(-1.95,-1.05,1.15),(.0,.06,.74),25,roll=-4,drop=('m','beams'),set=dict(cam=dict(focus=(0,0,1))))],[]),bg='black')
page('24',(.34,.40,[p('24a','S21',.12,(1.05,-.66,1.44),(1.80,.40,1.46),32,roll=-5)],[]),(.68,.64,[p('24b','S21',1.05,(1.38,-.18,1.58),(1.78,.42,1.60),40,roll=5),p('24c','S21',3.4,(1.30,-.16,1.60),(1.80,.46,1.62),40)],[(.50,.44)]),(1,1,[p('24d','S21',6.2,(1.05,-.46,1.50),(1.95,.44,1.52),30,roll=-5)],[]),bg='black')
# ------------------------------------------------------------------ that night
page('25',(.48,.42,[p('25a','S23',1.0,(-.55,-.55,1.70),(-2.12,1.40,1.12),25,sexp=1.9,roll=-5)],[]),(1,1,[p('25b','S22',1.3,(-2.16,1.02,1.30),(-2.16,1.72,1.30),62,roll=4)],[]),edge='tlrb',bg='black')
page('26',(.36,.42,[p('26a','S23',.7,(-1.35,.80,1.60),(-2.38,1.05,1.56),36,sexp=2.0,roll=-5)],[]),(.66,.60,[p('26b','S23',2.0,(-1.62,1.42,1.52),(-2.40,.98,1.56),36,roll=5,sexp=2.0)],[]),(1,1,[p('26c','S23',3.35,(-1.80,1.48,1.62),(-2.36,1.12,1.60),42,sexp=2.0,roll=-6)],[]),bg='black')
page('27',(.44,.50,[p('27a','S24',.34,(-.95,.95,1.52),(-2.24,1.34,1.40),30,sexp=2.0,roll=-4)],[]),(1,1,[p('27b','S24',.34,(-1.90,1.05,1.36),(-2.16,1.72,1.27),40,ground='black',drop=('m','beams'),fgx=('pic','frame'),set=dict(cam=dict(focus=(0,0,1))),fn=half('photo',1.285,(-2.16,1.68,1.30),(0,-1,-.1),n=70,k=18,step=.012,rad=.0052,floor=.9,fly=12,fl=(.08,.2),cone=.7,fringe=12)),p('27c','S25',1.0,(-1.60,.75,.60),(-2.12,1.56,.16),46,roll=5,drop=('m',),set=dict(cam=dict(focus=(0,0,1))),fn=nophoto)],[(.54,.46)]),edge='',bg='black')
def last():
    from shots import at_
    d=dict(SHOTS_('S06')['o']); d.update(who='kid',voice='z',at=(-2.02,.02),yaw=180,look=at_(-2.42,1.0,1.55,w=.8),hands=None,face={'frown':[[0,.2]]},blinks=[]); d.pop('hands')
    return dict(o=d,m=dict(look=at_(*__import__('pasta').PHOTO,w=.8),face={'smile':[[0,.5]]}))
def SHOTS_(i):
    from shots import SHOTS
    return [s for s in SHOTS if s["id"]==i][0]
splash('28',p('28a','S25',1.6,(-1.12,1.52,1.42),(-2.36,.72,1.30),28,roll=-4,sexp=1.9,set=last,fn=nophoto))
splash('29',p('29a','S26',3.,(0,-.10,1.35),(0,-.0901,0),50,outl=16,hide=('lunchbox',)))
SKY={f'S{n:02d}' for n in range(7,22)}      # the gym is open behind the photographer: grey there, not night
for q in P.values(): q['s'] in SKY and q.setdefault('sky',.34)
P['ph']=dict(s='S19',t=4.0,cam=dict(at=(-.02,.42,1.46),look=(0,1.30,1.46),lens=46),drop=('beams',),set=dict(charge=(3.4,.3)),box=(0,0),res=(900,1170),sexp=1.2)      # not on a page: the school photo, see kidphoto.png
P['0a'].update(look='cover',bgc=(226,52,38))
for g in PAGES:
    for id,q in layout(g):
        l,t,r,b=P[id].get('pop',(0,0,0,0)); x0,y0,x1,y1=max(0,int(min(a for a,_ in q))-l),max(0,int(min(c for _,c in q))-t),min(PW,int(max(a for a,_ in q))+r+1),min(PH,int(max(c for _,c in q))+b+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
