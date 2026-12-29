"""FARTY BOYS, a bonus comic: pages, panels and cameras. Page size and margins come from trim.py. A panel is a moment (t) of a film shot (s) with its own camera: at/look/lens, or turns.cu() round a face.
Staged by ../../PANEL-GUIDE.md. While the police stand and listen, she is on the left and he is on the right in every picture. Once they dance, he is on the left and she is on the right."""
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
E=dict(edge='tlrb')
# ------------------------------------------------------------------ what a panel changes
def S(): import shots; return shots
def nospark(bpy,R):       # on a flat ground the sparks look like dirt
    for o in bpy.data.objects:
        if o.type=='MESH' and any(m and m.name.startswith('Spark') for m in o.data.materials): o.animation_data_clear(); o.hide_render=True
def gaze(w,at,wt=.9,**k): return lambda:{w:dict(look=S().at_(*at,w=wt),**k)}
def you():
    """his finger, straight at the reader"""
    s=S(); f=s.drums(); return dict(prop=[s.STK[1]],n=dict(look=s.at_(.34,.66,1.55),hands=lambda t,a:{**f(t,a),'Right':dict(at=s.V((-.12,1.33,1.50)),dir=s.V((.10,-1,.10)),palm=s.V((1,.1,0)),grip=62,point=1,pole=s.V((-.7,.2,-.6)))}))
def crowd():
    """everybody close together, in three rows, for a tall page"""
    return dict(l=dict(at=(-.80,-3.35)),c=dict(at=(.85,-3.45)),k=dict(at=(-.62,-2.2)),j=dict(at=(.62,-2.2)),b=dict(at=(-1.70,-1.75)),q=dict(at=(1.72,-1.75)))
def finale(): return dict(hero=dict(at=(.02,-3.0)),k=dict(at=(-.95,-2.2)),j=dict(at=(.95,-2.2)),l=dict(at=(-.72,-1.1),z=0),c=dict(at=(.72,-1.1),z=0),b=dict(at=(-1.75,-1.6)),q=dict(at=(1.75,-1.6)))
def police(loud=1.,**k):
    """the band shot, with the two officers standing in front of it, arms folded"""
    def f():
        s=S(); c=dict(hands=s.MV.crossed,face=s.stern,blinks=[]); return dict(k=s.KC(**c),j=s.JC(**c),**k)
    return f
DAY=dict(sky=0.,bexp=6.)      # the dark street behind the black uniforms becomes paper
BANDY=('cab','cone','drum','cymbal','gong','mega','stick')
# ------------------------------------------------------------------ 1. the complaint
full('00',p('0a','S12',2.6,(0,-5.4,.95),(-.06,-1.5,1.17),62,roll=-3,fn=T.only('k','j'),solid=1,set=lambda:dict(k=dict(at=(-.40,-1.5)),j=dict(at=(.52,-1.62)))))
page('01',(.52,.60,[p('1a','S01',1.4,(6.2,-8.6,4.6),(.3,1.2,1.7),27,roll=7)],[]),(1,1,[p('1b','S01',1.4,(1.15,-4.5,1.15),(.75,1.0,1.75),27,roll=-5,rim=('k','j'))],[]),**E)
full('02',p('2a','S01',1.4,(.45,-.95,.62),(.0,2.0,1.62),23,roll=-7,drop=('police','k','j')))
page('03',(.44,.38,[p('3a','S02',1.1,(.78,.05,1.32),(1.0,-2.05,1.55),30,roll=5,rim=('k','j'),**DAY)],[]),(.66,.70,[p('3b','S03',.72,cam=cu('n',-8,0,.42,42,up=.085,roll=-4))],[]),(1,1,[p('3c','S03',2.0,(-.42,.35,1.38),(.0,1.95,1.52),30,roll=6)],[]))
full('04',p('4a','S03',3.0,(.22,-.55,.95),(0,2.0,1.42),25,roll=-5))
page('05',(.36,.42,[p('5a','S04',.1,(.85,.10,1.45),(1.02,-2.05,1.52),50,roll=-4,ground='white')],[]),(.68,.62,[p('5b','S04',.85,cam=cu('j',-4,-3,.80,38,up=.05,roll=5),ground='red'),p('5c','S04',.85,cam=cu('k',4,-3,.80,38,up=.05,roll=-5),ground='white')],[(.52,.46)]),(1,1,[p('5d','S04',1.5,cam=cu('k',-10,-8,1.0,38,up=.0,roll=4),ground='red')],[]))
page('06',(.50,.44,[p('6a','S05',.5,(.22,.35,1.70),(0,1.66,1.98),40,roll=-7)],[]),(1,1,[p('6b','S05',1.8,cam=cu('n',-18,-14,.95,30,up=.10,roll=8))],[]))
# ------------------------------------------------------------------ 2. first verse
full('07',p('7a','S06',.6,(-.50,-.30,.78),(.0,1.95,1.66),25,roll=8))
page('08',(.56,.64,[p('8a','S06',2.6,cam=cu(('n','Right'),-40,2,.95,30,up=.10,side=-.10,roll=-6),set=you,fn=nospark)],[]),(1,1,[p('8b','S07',1.0,(.90,.25,1.05),(1.02,-2.05,1.40),40,roll=4,ground='white')],[]),**E)
page('09',(.46,.40,[p('9a','S06',.6,(-5.0,-.75,1.55),(.4,.0,1.30),27,roll=-5,set=police(),rim=('k','j'))],[]),(1,1,[p('9b','S08',.6,cam=cu('n',22,-12,.90,28,up=.05,roll=7)),p('9c','S07',1.0,cam=cu('j',12,-6,.72,34,up=.05,roll=-6),ground='white')],[(.58,.50)]))
page('10',(.40,.34,[p('10a','S09',.35,(1.0,-1.02,.20),(1.0,-2.1,.16),30,roll=-5,**DAY)],[]),(.68,.74,[p('10b','S07',1.0,cam=cu('k',-14,-30,.70,34,up=.03,roll=6),ground='white',set=gaze('k',(.60,-1.75,.0),.5))],[]),(1,1,[p('10c','S08',.6,cam=cu('n',-28,6,1.15,28,up=.0,roll=-7))],[]))
full('11',p('11a','S10',1.2,(.80,.35,1.05),(1.02,-2.05,1.40),44,roll=-7,ground='red'))
page('12',(.44,.50,[p('12a','S10',1.8,cam=cu('k',-4,-2,.85,34,up=.04,roll=-5),ground='white')],[]),(1,1,[p('12b','S10',1.9,cam=cu('j',2,-4,.75,36,up=.05,roll=6),ground='red',nofg=('k',)),p('12c','S08',.6,cam=cu('n',4,-4,.52,36,up=.04,roll=-6))],[(.54,.46)]))
HP=dict(look=(1.02,-2.05,.98),ground='white')
page('13',(.26,.22,[p('13a','S11',.5,(1.02,.6,1.45),(1.02,-2.05,1.42),46,roll=3,ground='white')],[]),(.66,.62,[p('13b','S11',1.55,(.70,1.35,.85),(1.02,-2.05,.98),66,roll=-6,ground='red'),p('13c','S11',2.05,(1.02,1.35,.85),(1.02,-2.05,.98),66,roll=6,ground='white'),p('13d','S11',2.55,(1.35,1.35,.85),(1.02,-2.05,.98),66,roll=-6,ground='red')],[(.35,.31),(.69,.65)]),(1,1,[p('13e','S11',3.05,(1.02,.30,.55),(1.02,-2.05,1.02),30,roll=5,**DAY,rim=('k','j'))],[]))
page('14',(.42,.48,[p('14a','S03',.9,(-5.0,-.75,1.55),(.4,.0,1.30),27,roll=4,set=police(),rim=('k','j'))],[]),(1,1,[p('14b','S04',.85,cam=cu('j',-10,-6,.80,34,up=.05,roll=-6),ground='white',nofg=('k',)),p('14c','S04',1.55,cam=cu('k',8,-6,.72,34,up=.04,roll=6),ground='red')],[(.44,.50)]))
# ------------------------------------------------------------------ 3. second verse
full('15',p('15a','S12',2.6,(.20,-4.9,.55),(.0,-1.5,1.32),40,roll=5,rim=('k','j')))
# the car bounces: down, up, down, side by side from one and the same place (Ken, December 29)
def bounce(up=0.,squash=1.,pitch=0.,lean=0.):
    """up: metres in the air. squash: how flat it is pressed. pitch: nose up, lean: to one side, in degrees. The black shape under it is its shadow, small when the car is high"""
    def fn(bpy,R):
        import math; from mathutils import Matrix as M,Vector as V
        c=bpy.data.objects['veh']; M0=c.matrix_world.copy(); c.animation_data_clear(); r=lambda a,x:M.Rotation(math.radians(a),4,x)
        c.matrix_world=M.Translation((0,0,up))@M0@r(pitch,'X')@r(lean,'Y')@M.Diagonal((1+(1-squash)*.35,1,squash,1))
        k=1-.35*min(1,up); bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=1,depth=.004,location=M0.translation+V((0,0,.004))); d=bpy.context.object; d.name='carshadow'; d.rotation_euler=(0,0,M0.to_euler().z); d.scale=(1.12*k,2.55*k,1)
        m=bpy.data.materials.new('GunDark_shadow'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1); d.data.materials.append(m)
    return fn
HOP=dict(at=(-1.15,-6.3,.80),look=(.40,-1.9,1.35),lens=32)
page('16',(.54,.60,[p('16a','S13',1.2,(.0,-3.7,1.15),(0,-1.6,1.55),30,roll=-5,rim=('k','j'))],[]),(1,1,[p(i,'S14',.5,cam=None,fn=bounce(**k),ground=g,nofg=('n',),fgr=('veh','carshadow'),set=dict(police=dict(at=(0,-1.5),yaw=16,hop=None))) for i,g,k in(('16b','white',dict(squash=.70,pitch=-1)),('16c','red',dict(up=1.75,pitch=9,lean=-7)),('16d','white',dict(squash=.70,pitch=-1)))],[(.335,.315),(.665,.685)]))
for i in('16b','16c','16d'): P[i]['cam']=dict(HOP)
page('17',(.42,.36,[p('17a','S15',.56,cam=cu(('k','Right'),-64,4,.70,38,up=.02,roll=6),ground='white',nofg=('j',))],[]),(1,1,[p('17b','S15',.56,(.75,-3.25,1.05),(.25,-1.75,1.10),32,roll=-5,ground='red',nofg=('n',))],[]))
full('18',p('18a','S15',.69,(-.35,-5.0,.45),(.04,-1.65,.98),56,roll=-6,ground='white',nofg=('n',)))
page('19',(.58,.50,[p('19a','S16',2.1,(-.3,-4.6,.40),(0,.4,1.60),24,roll=5,rim=('k','j'))],[]),(1,1,[p('19b','S16',3.5,(1.9,-4.6,3.3),(0,-.6,.72),28,roll=-8,rim=('k','j'))],[]))
# ------------------------------------------------------------------ 4. Shrimp Detective arrives
page('20',(.32,.38,[p('20a','S17',.5,(-1.55,-1.55,.16),(-1.08,-3.0,.42),30,roll=5,drop=('k','j'),hide=('tail',),**DAY)],[]),(1,1,[p('20b','S17',1.8,(.15,.75,1.15),(.18,-2.2,1.12),27,roll=-4,rim=('k','j','s'),hide=('tail',),**DAY)],[]))
page('21',(.62,.56,[p('21a','S18',.8,(.35,-4.9,1.0),(.80,-2.3,.92),32,roll=6,rim=('k','j'))],[]),(1,1,[p('21b','S19',.4,cam=cu('s',-6,-2,.62,38,up=.085,roll=-5))],[]))
page('22',(.52,.46,[p('22a','S19',.2,(-.55,-4.75,1.05),(-.80,-1.95,1.0),31,roll=-4,rim=('s',))],[]),(1,1,[p('22b','S19',.65,(-.75,-4.0,.80),(-1.0,-1.95,.72),38,roll=6,ground='white',nofg=('n',)),p('22c','S19',1.4,(-.55,-4.4,1.15),(-.80,-1.95,1.12),42,roll=-5,ground='red',nofg=('n',))],[(.52,.46)]))
# ------------------------------------------------------------------ 5. third verse
full('23',p('23a','S20',2.6,(.25,-6.9,3.0),(0,-1.6,1.12),33,roll=-4,set=crowd,rim=('k','j','b','q','l','c')))
page('24',(.44,.38,[p('24a','S21',.6,cam=cu('l',6,-4,1.35,40,up=.02,roll=-5),ground='white',nofg=('n','q'))],[]),(1,1,[p('24b','S21',.8,cam=cu('q',-6,-4,1.10,34,up=.02,roll=5),ground='white',nofg=('n','l')),p('24c','S22',.6,cam=cu('j',10,-10,1.0,30,up=.08,roll=-6),ground='red',nofg=('n',))],[(.50,.44)]))
full('25',p('25a','S23',1.1,(.05,-4.9,.75),(.05,-1.6,1.25),37,roll=3,rim=('k','j','s')))
page('26',(.40,.46,[p('26a','S24',.6,(.55,-.15,1.95),(.0,1.9,1.52),27,roll=8)],[]),(1,1,[p('26b','S25',.30,cam=cu('b',0,0,1.6,62,up=-.30,roll=-6),ground='white',nofg=('k','j','q','l','c','s','n')),p('26c','S25',.55,cam=cu('k',0,0,1.6,62,up=-.30,roll=6),ground='red',nofg=('j','b','q','l','c','s','n')),p('26d','S25',.80,cam=cu('q',0,0,1.6,62,up=-.30,roll=-6),ground='white',nofg=('k','j','b','l','c','s','n'))],[(.36,.32),(.70,.66)]))
full('27',p('27a','S25',1.4,(.0,-7.0,.70),(0,-1.6,1.45),40,roll=4,set=finale,rim=('k','j','b','q','l','c','s')))
# ------------------------------------------------------------------ 6. quiet
page('28',(.42,.42,[p('28a','S26',1.0,(.0,-6.0,1.35),(0,.4,1.38),27,rim=('k','j','b','q','l','c','s'))],[]),(.66,.66,[p('28b','S26',1.0,cam=cu('k',0,0,.55,40,up=.06),ground='white',nofg=('j','b','q','l','c','s','n')),p('28c','S26',1.0,cam=cu('j',0,0,.55,40,up=.06),ground='white',nofg=('k','b','q','l','c','s','n'))],[(.50,.50)]),(1,1,[p('28d','S26',1.75,(-1.2,-3.5,.80),(-.30,-1.65,.72),36,ground='white',nofg=('k','j','b','q','l','c','n'),fn=T.mark(toot=(-.46,-1.42,.98)))],[]))
def stare(*w): return lambda:{q:dict(look=S().at_(0,-1.75,1.55,w=1.),blinks=[]) for q in w}
page('29',(.34,.34,[p('29a','S27',1.6,cam=cu('k',30,0,.75,38,up=.05),ground='white',nofg=('j','n')),p('29b','S27',1.6,cam=cu('j',30,0,.75,38,up=.05),ground='white',nofg=('k','n'))],[(.50,.50)]),(.64,.64,[p('29c','S26',1.0,cam=cu('q',-40,0,.75,38,up=.05),ground='white',nofg=('k','j','b','l','c','s','n'),set=stare('q')),p('29d','S26',1.0,cam=cu('l',40,0,.75,38,up=.05),ground='white',nofg=('k','j','b','q','c','s','n'),set=stare('l'))],[(.50,.50)]),(1,1,[p('29e','S28',.15,cam=cu('s',4,2,.55,36,up=.085))],[]))
def lastset():
    s=S(); o=stare('k','j','b','q','l','c','n')(); [o[w].update(at=a,z=0) for w,a in dict(k=(-.66,-.80),j=(.68,-.80),b=(-1.42,-.45),q=(1.42,-.45),l=(-2.3,-.3),c=(2.3,-.3)).items()]; o['hero']=dict(at=(0,-1.75),yaw=8,look=s.at_(.5,-4.2,1.25),face={'frown':[[0,.4]]},blinks=[]); return o
full('30',p('30a','S26',2.7,(.10,-3.55,1.52),(.0,-1.2,1.50),32,rim=('k','j','b','q','l','c','s'),set=lastset))
full('31',p('31a','S29',3.,(0,-.10,1.35),(0,-.0901,0),39,outl=16))
P['0a'].update(look='cover')
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
for q in P.values():
    if q.get('ground'): q['fn']=seq(q['fn'],nospark)
PANELS=P
if __name__=='__main__': print(' '.join(P))
