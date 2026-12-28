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
# the taste, in beats: he says so, he reaches, he swipes, he looks at it, he licks it
def nodab(bpy,R):
    for o in bpy.data.objects:
        if o.name=='dab': o.animation_data_clear(); o.hide_render=True
def reach(at,dir,palm,grip=14): return lambda t,a:{'Right':dict(at=__import__('mathutils').Vector(at),dir=__import__('mathutils').Vector(dir),palm=__import__('mathutils').Vector(palm),pole=__import__('mathutils').Vector((.7,-.2,-.8)),grip=grip,w=1.)}
def sauced(streak=None,tongue=False):
    """sauce on his two first fingertips. streak: the way they came over the wall. tongue: from his mouth to the sauce"""
    def fn(bpy,R):
        import spag,food as FD,math; from mathutils import Vector as V; from concert import tube; from people import link,mat
        a=R.A['s']; t=(R.sc.frame_current-1)/24; m=spag.SAUCE(); tips=[a.point(f'RightHand{n}3',a.tail[f'RightHand{n}3'],t) for n in('Index','Middle')]
        nodab(bpy,R)
        for i,q in enumerate(tips):
            o=link(bpy.data.objects.new('runner_dab',FD.blob(i+2,.019,m,squash=1.15,sub=3,amp=.25))); o.location=q
            if streak:
                w=4.572; P=[(q.x-streak[0]*(1-u)+.012*math.sin(u*7+i),w,q.z-streak[1]*(1-u)+.05*math.sin(u*3.1)) for u in[k/20 for k in range(21)]]; tube(P,[.017-.006*k/20 for k in range(21)],m,10)
            else: tube([tuple(q),tuple(q-V((.002,0,.035))),tuple(q-V((.003,0,.075)))],[.009,.005,.010],m,10)
        if tongue:
            mo=a.mouth(t); q=(tips[0]+tips[1])/2; d=q-mo; k=14; P=[tuple(mo-d.normalized()*.03+(d+d.normalized()*.03)*(u/k)+V((0,0,-.030*math.sin(math.pi*u/k)))) for u in range(k+1)]; tube(P,[.020*(1-.35*(u/k)**3) for u in range(k+1)],mat('Tongue',(.62,.10,.10),.35),14)
        R.PT['tip']=tuple(tips[0])
    return fn
page('02',(.56,.48,[p('2a','S02',1.5,(10.12,4.12,.92),(10.98,4.12,1.66),19,roll=-8)],[]),(1,1,[p('2b','S02',3.4,(10.34,4.10,1.42),(10.62,4.56,1.80),27,roll=12,drop=('hero','vo')),p('2c','S03',.2,(10.46,4.42,1.46),(10.90,3.95,1.70),24,roll=-6,fn=nodab,set=dict(hero=dict(at=(10.98,3.86),yaw=205,hands=reach((10.74,4.20,1.44),(-.55,.55,.25),(-.3,.2,-.9)))))],[(.46,.38)]))
page('03',(.34,.28,[p('3a','S03',.4,(10.44,4.06,1.60),(10.77,4.56,1.49),34,roll=-7,fn=sauced(streak=(.20,-.10)),set=dict(hero=dict(at=(11.05,3.95),yaw=200,hands=reach((10.92,4.42,1.42),(-.55,.80,.12),(-.5,-.2,-.8))))),p('3b','S03',.6,(10.52,4.22,1.68),(11.12,4.13,1.75),34,roll=6,fn=sauced(),set=dict(hero=dict(look=lambda t:(__import__('mathutils').Vector((11.0,4.2,1.70)),.9),hands=reach((10.98,4.30,1.55),(-.12,.05,1),(.2,-1,0)))))],[(.50,.56)]),(.62,.66,[p('3c','S03',.9,(10.66,3.92,1.66),(11.17,4.10,1.73),42,roll=-6,fn=sauced(tongue=True),set=dict(hero=dict(look=lambda t:(__import__('mathutils').Vector((10.9,4.6,1.72)),.9),hands=reach((11.13,4.23,1.58),(-.05,-.12,1),(.2,-1,0)))))],[]),(.78,.78,[p('3d','S03',2.0,(10.44,4.22,1.80),(11.32,3.88,1.88),84)],[]),(1,1,[p('3e','S03',3.6,(10.72,4.06,1.38),(11.30,3.86,1.74),27,roll=8)],[]))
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
# he is made of spaghetti up to the wrists, but he moves as if it went all the way: his body bends out of the way of every shot, and what stands behind him is hit
def dodge(theta,axis,*also):
    """bends Spaghetti Hands like a noodle. theta(u): how far his middle line leans (radians) at the share u of his height. axis: the direction he bends in"""
    def fn(bpy,R):
        import melt as M,numpy as np
        a=np.array([*axis,0.]); a/=np.linalg.norm(a); c=np.array([HX,HY,WK]); H=1.78; n=240; du=1/n; U=np.arange(-20,int(n*1.25))*du; th=np.array([theta(min(1.,max(0.,u))) for u in U]); X=np.cumsum(np.sin(th))*du*H; Z=np.cumsum(np.cos(th))*du*H; o_=20; X-=X[o_]; Z-=Z[o_]
        for o in body(R,'h')+[o for o in bpy.data.objects if o.name.startswith(('runner_paw','runner_palm','runner_stub','runner_knuckle'))]:
            if o.hide_render or o.type!='MESH': continue
            per=o.get('per'); q=M.freeze(o,lambda p:-np.ones(len(p))); m=np.array(q.matrix_world); me=q.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@m[:3,:3].T+m[:3,3]-c
            u=np.clip(v[:,2]/H,U[0],U[-1]); l=v@a; t=np.interp(u,U,th); x=np.interp(u,U,X)+l*np.cos(t); z=np.interp(u,U,Z)-l*np.sin(t); v=v+a*(x-l)[:,None]; v[:,2]=z; me.vertices.foreach_set('co',(v+c).ravel()); me.update(); q.matrix_world.identity()
            if per: q['per']=per
        [f(bpy,R) for f in also]
    return fn
def swing(a,n,ph=0.): return lambda u:__import__('math').sin(6.2832*n*u+ph)*a*min(1,u*5)
DODGE=dict(drop=('hit','hero','shake'))
page('12',(.30,.24,[p('12a','S09',.6,(11.42,.98,1.45),(10.55,1.26,1.70),22,roll=-8)],[]),(.72,.78,[p('12b','S16',.30,(10.25,1.02,1.10),(12.45,1.62,.92),33,roll=6,fn=dodge(swing(1.05,.95),(0,1),bullet((13.0,1.22,.96),(16.,1.3,.9),L=.16,r=.040,back=2.1)),**DODGE)],[]),(1,1,[p('12c','S14',.12,(13.55,1.35,.62),(14.9,3.3,.66),25,ground='red',roll=-5,fn=half('trash',.58,(14.82,3.2,.62),(.6,.5,.2),n=230,k=30,step=.03,rad=.013,floor=WK,fly=50,fl=(.3,.8),fringe=26))],[]),edge='tlr')
page('13',(.46,.40,[p('13a','S16',.30,(12.40,-1.35,.80),(12.86,1.45,.86),50,roll=-6,ground='white',fn=dodge(lambda u:1.75*min(1,max(0,u-.12)/.75),(1,0),bullet((13.3,1.40,1.55),(16.,1.4,1.5),L=.12,r=.030,back=1.9)),**DODGE),p('13b','S15',.08,(15.45,2.3,.65),(16.3,3.6,.92),25,ground='black',roll=7,fn=half('box',.80,(16.2,3.45,.85),(.6,.5,.2),n=260,k=32,step=.034,rad=.013,floor=WK,fly=60,fl=(.35,.9),fringe=30))],[(.60,.54)]),(1,1,[p('13c','S16',.30,(10.75,.92,.42),(12.45,1.36,.86),27,roll=-9,ground='red',fn=dodge(swing(1.2,1.5,3.14),(0,1),bullet((12.70,.95,.72),(15.2,1.25,1.4),L=.16,r=.036,back=1.35)),**DODGE)],[]))
page('14',(1,1,[p('14a','S16',.44,(13.3,-4.55,.75),(15.6,-1.75,1.05),24,ground='white',roll=-5,fn=half('car',.60,(14.5,-2.3,.60),(.5,-.7,.35),n=800,k=40,step=.05,rad=.024,floor=.0,fly=170,fl=(.8,2.2),cone=.8,fringe=110,lid=9))],[]),edge=ONE)
page('15',(.62,.54,[p('15a','S16',1.7,(10.95,-1.75,.24),(13.3,-.05,1.0),19,roll=-8)],[]),(1,1,[p('15b','S16',2.6,(11.50,.72,1.40),(12.42,1.44,1.62),22,roll=8),p('15c','S16',1.6,(11.15,.80,1.78),(10.37,1.31,1.86),54,drop=('h','paws','hit'),set=dict(hero=dict(blinks=[])))],[(.56,.50)]))
page('16',(1,1,[p('16a','S17',3.2,(9.35,-.70,.20),(12.35,1.45,2.75),17,bs=2.2,roll=-6)],[]),edge=ONE)
page('17',(1,1,[p('17a','S18',.37,(10.25,1.0,1.75),(12.4,1.45,2.05),15,roll=8,drop=('hero',))],[]),edge=ONE)
page('18',(.68,.60,[p('18a','S18',1.6,(11.30,.30,2.85),(10.50,1.32,1.85),19,roll=-9)],[]),(1,1,[p('18b','S18',1.6,(11.30,.40,.30),(10.38,1.35,.74),32,ground='black',roll=5)],[]))
# ------------------------------------------------------------------ the grievance
page('19',(.38,.44,[p('19a','S19',1.0,(11.35,1.00,2.02),(12.42,1.50,1.76),34,roll=-6)],[]),(1,1,[p('19b','S19',1.75,(11.86,1.20,1.68),(12.40,1.46,1.84),23,roll=9)],[]),edge='tlr')
page('20',(.36,.30,[p('20a','S19',3.7,(11.62,.98,1.70),(12.42,1.48,1.80),36,roll=6)],[]),(.68,.68,[p('20b','S20',.8,(11.15,.92,2.06),(10.40,1.34,2.40),25,roll=-9)],[]),(1,1,[p('20c','S21',.55,(11.22,.92,1.84),(12.40,1.46,1.80),95),p('20d','S21',1.3,(11.50,1.02,1.72),(12.42,1.47,1.75),44,roll=-4)],[(.52,.46)]))
page('21',(.56,.64,[p('21a','S22',.62,(11.72,.88,1.52),(12.42,1.42,1.94),18,roll=-8,sky=0.)],[]),(1,1,[p('21b','S23',.5417,(11.16,.68,1.50),(10.60,1.20,1.74),17,roll=9,bang=1)],[]),edge=ONE)
page('22',(.68,.76,[p('22a','S23',.50,(11.70,.82,1.82),(12.35,1.24,1.92),36,ground='red',roll=6,fn=None)],[]),(1,1,[p('22b','S23',2.45,(11.30,.25,1.55),(12.42,1.42,1.42),20,roll=-6)],[]),edge='tlr')
page('23',(.40,.46,[p('23a','S24',1.0,(-1.02,-.18,1.95),(.06,.08,.95),25,roll=11)],[]),(.72,.68,[p('23b','S24',4.05,(-.66,.03,.90),(.2,-.06,.78),26,roll=-5)],[]),(1,1,[p('23c','S24',4.4,(-.78,-.28,1.18),(.0,.55,1.26),32,roll=5)],[]))
# ------------------------------------------------------------------ his turn
page('24',(.26,.32,[p('24a','S25',.8,(11.30,.98,2.40),(10.40,1.34,2.42),64,roll=4)],[]),(1,1,[p('24b','S26',2.4,(11.17,1.02,2.18),(12.12,1.16,1.90),21,roll=-9,drop=('hero',))],[]))
# the trigger: a noodle finger that really pulls, then hangs over it like wet pasta
def limp(f):
    """the noodle on the trigger. f 0: hooked round it. 1: hangs limp"""
    def go(t,p):
        import shots as K,numpy as np; X=K.coil(K.still)(t,p); M=K.still(t); from mathutils import Vector as V
        a=np.array([(.030,.075,.056),(.034,.035,.060),(.034,-.005,.056),(.030,-.038,.044),(.020,-.056,.030),(.008,-.064,.022),(-.006,-.066,.018),(-.016,-.062,.014)]); b=np.array([(.030,.075,.056),(.036,.035,.066),(.040,-.012,.066),(.042,-.046,.050),(.044,-.064,.014),(.046,-.066,-.034),(.045,-.060,-.084),(.043,-.050,-.130)])
        q=np.array([list(M@V(v)) for v in a*(1-f)+b*f]); m=26-K.RP_; s=np.linspace(0,len(q)-1,m); j=np.minimum(s.astype(int),len(q)-2); X[1,K.RP_:]=q[j]+(q[j+1]-q[j])*(s-j)[:,None]; return X
    return go
def limp_r(t): import shots as K; r=K.coil_r(t); r[1,K.RP_:]=.0125; return r
LIMP=lambda f:dict(paws=dict(Right=dict(pose=limp(f),rr=limp_r)))
# he hands it over, and gets it back: Shrimp hangs in one noodle hand, the other one is open in front of him
TIPS=(11.46,1.17,2.28)
def noodle_hand(q=None,W=(11.86,1.22,2.12),dir=(-.92,-.05,.42),palm=(-.35,-.75,.55),S=.30,curl=.15,rope=12,gun=None):
    """q: where the ripple is, from 0 (his cuff) to 25 (the tips)"""
    def pose(t,p):
        import paws as PW,numpy as np
        O,d,n,x=p.base(t); X=PW.big_hand(O,d,W,dir,palm,S,curl,rope); i=np.arange(26.)
        if q is not None: X[...,2]+=.075*np.sin((i-q)*1.0)*np.exp(-((i-q)/6)**2)*np.minimum(1,i/3)
        return X
    def rr(t):
        import paws as PW,numpy as np
        r=PW.big_r(S,rope); i=np.arange(26.)
        if q is not None: r=r*(1+2.1*np.exp(-((i-q)/1.3)**2)+.8*np.exp(-((i-q-4)/1.2)**2)+.45*np.exp(-((i-q-8)/1.2)**2))
        return r
    return dict(L=.5,m=24,w=lambda t:1.,nr=lambda t:.0062,pose=pose,rr=rr)
def duel(shots=(),hand=None,face=None,extra=None):
    def go(s):
        import shots as K; from mathutils import Vector as V
        h=s['hero']; h.pop('fling',None); h.update(z=WK+K.LIFT,at=(10.35,1.35),look=K.at_(*TIPS)); h['gun']=dict(to=V(TIPS),hold=1,shots=list(shots)); s['h'].update(hands=K.point2,look=K.at_(*TIPS)); s['paws']['Right']=hand or noodle_hand()
        if face: s['h']['face']=face
        if extra: extra(s)
    return go
def give(s):
    """the gun, butt first, between a noodle hand that holds the barrel and his open hand"""
    import shots as K,numpy as np; from mathutils import Vector as V
    M=K.gm(V((11.06,1.02,2.16)),V((12.4,1.16,2.14))); h=s['hero']; h.pop('gun'); h['look']=K.at_(11.1,1.,2.1); h['hands']=lambda t,a:{'Right':dict(at=V((10.86,1.02,2.08)),dir=V((1,.02,.12)),palm=V((0,1,.1)),pole=V((-.3,-.5,-.8)),grip=34,w=1.)}; s['gunat']=lambda t:M
    def pose(t,p):
        import paws as PW
        O,d,n,x=p.base(t); X=np.empty((5,26,3)); m=26-K.RP_
        for i in range(5):
            th=np.linspace(0,6.283*1.3,m)+i*.5; r=.030+.004*(i%2); y=-.150-.026*i; q=np.array([list(M@V((r*np.cos(b),y-.010*b/6,.074+r*np.sin(b)))) for b in th]); D=np.linalg.norm(q[0]-O); back=np.array(M.to_3x3()@V((0,-1,.1))); X[i]=np.concatenate([PW.bez(O,O+d*D*.4,q[0]+back*D*.35,q[0],K.RP_+1)[:-1],q])
        return X
    s['paws']['Right']=dict(m=20,w=lambda t:1.,nr=lambda t:.0046,pose=pose,rr=lambda t:K.coil_r(t)*1.25); s['h']['look']=K.at_(10.45,1.35,2.4)
def splash(at,away,n=60,L=(.10,.40),rad=.0075,cone=.8):
    """noodles that fly off where the bullet went in"""
    def fn(bpy,R):
        import melt as M,numpy as np
        rg=np.random.default_rng(3); a=np.array(away,float); d=a/np.linalg.norm(a)+rg.normal(0,cone,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); M.tubes(list(M.burst(np.array(at)+rg.normal(0,.025,(n,3)),d,34,rg.uniform(*L,n),rg,.05,.5,0.)),rad); R.PT['at']=tuple(at)
    return fn
def ripple_at(q,S='Right'):
    def fn(bpy,R):
        p=R.PAWS[S]; X=p.guide(R.T(R.sc.frame_current)).mean(0); R.PT['rip']=tuple(X[int(q)])
    return fn
def armgone(bpy,R):      # the ripple has run up his sleeve: arm and shoulder are spaghetti, the rest of him does not know yet
    a=R.A['h']; t=R.T(R.sc.frame_current); G,Q=a.solve(t); W=a.world(t); pt=lambda b:tuple(W@Q[b]); A,F,H=pt('RightArm'),pt('RightForeArm'),pt('RightHand'); mid=lambda u,v:tuple((x+y)/2 for x,y in zip(u,v)); R.PT['arm']=A
    half('h',0,A,(-.3,.7,.1),below=[(A,.17),(mid(A,F),.14),(F,.14),(mid(F,H),.13),(H,.14)],n=260,k=30,step=.026,rad=.0085,floor=WK,fly=70,fl=(.15,.55),cone=.7,fringe=50,lid=.02)(bpy,R)
SHOCK={'shock':[[0,1.]],'worry':[[0,.6]]}; DUEL=dict(drop=('hit','shake'))
page('25',(.27,.24,[p('25a','S27',.2,(11.71,.27,2.17),(11.565,.80,2.12),42,roll=5,set=LIMP(0.))],[]),(.60,.63,[p('25b','S27',.2,(11.68,.36,2.10),(11.585,.80,2.065),40,roll=-6,set=LIMP(1.))],[]),(1,1,[p('25c','S28',.45,(11.90,1.62,1.74),(12.40,1.42,1.80),30,roll=6,set=LIMP(1.)),p('25d','S28',1.35,(11.44,.12,2.12),(11.86,1.02,1.97),30,roll=-6,set=LIMP(1.))],[(.46,.40)]))
page('26',(.30,.36,[p('26a','S29',.8,(11.10,1.02,2.30),(10.38,1.34,2.42),40,roll=-7)],[]),(.56,.52,[p('26b','S30',.92,(11.42,1.78,1.86),(12.38,1.45,1.79),42,set=dict(h=dict(face={'shock':[[0,.5]],'glee':[[0,.5]]},blinks=[])))],[]),(1,1,[p('26c','S31',.9,(11.32,-.45,2.32),(11.34,1.2,2.06),27,roll=4,mk=duel(extra=give),**DUEL)],[]))
page('27',(.42,.36,[p('27a','S31',.9,(11.42,.38,1.98),(10.74,1.22,2.26),24,roll=7,mk=duel(),**DUEL)],[]),(1,1,[p('27b','S31',.9,(11.66,.60,2.06),(10.78,1.27,2.27),22,roll=-9,bang=1,mk=duel(),**DUEL)],[]),edge=ONE)
# the shot, step by step: it hits the noodle fingers, runs up the noodles, up the sleeve, and gets to him
page('28',(.52,.46,[p('28a','S31',1.2,(11.40,.42,2.12),(11.52,1.18,2.24),30,roll=-6,ground='red',nofg=('s',),mk=duel(hand=noodle_hand(curl=-.25)),fn=both(splash(TIPS,(.2,-.5,.6),n=40),bullet((11.24,1.12,2.25),(11.9,1.2,2.3),L=.07,r=.016,back=.7)),**DUEL)],[]),(1,1,[p('28b','S31',1.2,(11.35,-.75,2.28),(11.86,1.35,1.96),41,roll=5,ground='white',nofg=('s',),mk=duel(hand=noodle_hand(8,curl=-.2,rope=17),face=SHOCK),fn=both(splash(TIPS,(-.5,-.2,.5),n=36),ripple_at(8)),**DUEL)],[]),edge='tlr')
page('29',(.42,.48,[p('29a','S31',1.2,(11.38,.92,2.02),(12.28,1.50,1.76),29,roll=8,mk=duel(hand=noodle_hand(3,curl=-.2,rope=17),face=SHOCK),hide=('runner_pawcore',),fn=ripple_at(3),**DUEL)],[]),(1,1,[p('29b','S31',1.2,(11.55,2.45,1.42),(12.36,1.52,1.62),30,roll=-8,ground='black',nofg=('s',),mk=duel(hand=noodle_hand(curl=-.2),face=SHOCK),fn=armgone,**DUEL)],[]),edge='lrb')
page('30',(1,1,[p('30a','S31',1.15,(11.35,.05,.80),(12.42,1.42,1.08),28,roll=5,ground='red',nofg=('s',),fn=half('h',1.28,(12.30,1.42,1.28),(.75,-.30,.22),n=620,rad=.0105,floor=WK,fly=130,fl=(.4,1.2),fringe=100))],[]),edge=ONE)
CB=[(12.36,1.30,.82,.082),(12.56,1.40,1.14,.086),(12.36,1.44,1.62,.082)]
page('31',(.56,.60,[p('31a','S31',1.95,(12.75,-.95,1.0),(12.42,1.45,.92),48,roll=-5,ground='red',nofg=('s',),fn=hang('h',('cuff',))),p('31b','S31',3.3,(11.95,-.55,.70),(12.45,1.45,1.0),50,ground='black',nofg=('s',),fn=fall(CB,.50))],[(.50,.42)]),(.78,.74,[p('31c','S31',3.3,(11.95,.26,.72),(12.45,1.45,.54),36,ground='white',nofg=('s',),roll=-4)],[]),(1,1,[p('31d','S31',3.2,(12.85,.35,.34),(10.7,1.35,1.45),20,roll=6)],[]))
# ------------------------------------------------------------------ hands
def arms(cut,**k): return half('arms',cut,(12.36,1.45,.75),(-.3,0,.4),n=150,k=30,step=.022,rad=.0092,floor=WK+.10,fly=0,**k)
page('32',(.44,.38,[p('32a','S32',1.55,(11.45,1.05,.50),(12.38,1.45,.60),30,roll=-5,ground='black',fn=arms(3.,fringe=0)),p('32b','S32',1.75,(11.60,1.15,.62),(12.38,1.45,.70),34,roll=6,ground='white',fn=arms(.60,fringe=44))],[(.48,.54)]),(1,1,[p('32c','S32',1.55,(11.42,1.02,.52),(12.40,1.45,.78),27,roll=7,bang=1)],[]))
def wrists(bpy,R):
    a=R.A['arms']; t=R.T(R.sc.frame_current); R.PT.update({f'w{S[0]}':tuple(a.point(S+'Hand',a.head[S+'Hand'],t)) for S in('Left','Right')}); R.PT.update({f't{S[0]}':tuple(a.point(S+'HandMiddle3',a.tail[S+'HandMiddle3'],t)) for S in('Left','Right')})
page('33',(.56,.50,[p('33a','S33',.60,(11.66,1.16,.60),(12.38,1.45,.74),29,roll=-5,ground='red',fn=wrists)],[]),(.72,.74,[p('33b','S34',1.15,(11.45,.80,1.78),(10.36,1.34,1.885),105)],[]),(1,1,[p('33c','S34',1.3,(11.10,1.04,1.40),(10.38,1.32,1.76),25,roll=8)],[]))
page('34',(1,1,[p('34a','S34',2.73,(11.55,.78,1.60),(10.36,1.34,1.70),42,bang=1,cut=2.6,sexp=.32)],[]),edge=ONE)
page('35',(1,1,[p('35a','S35',3.,(0,-.10,2.05),(0,-.0601,0),50,outl=22)],[]),edge=ONE)
for q in P.values():
    if q['s'] in('S22','S23'): q.setdefault('sky',0.); q.setdefault('bexp',2.4)      # daylight
    if q['s'] in('S14','S15'): q.setdefault('drop',('gunfx',))
def onehand(bpy,R):      # ten years ago: the hand that waved, half fingers and half spaghetti
    import numpy as np; w=R.A['hx']; O=w.grip('Left',P['22a']['t']).translation; O=np.array(O); half('hx',0,tuple(O),(.6,.15,-.35),below=[(tuple(O+[0,0,-.070]),.085)],n=120,k=30,step=.016,rad=.0050,floor=WK,fly=60,fl=(.12,.42),cone=.6,fringe=0,lid=-.02)(bpy,R)
P['22a']['fn']=onehand; P['0a']['look']='cover'; P['34a']['look']='bang'
for g in PAGES:
    for id,q in layout(g): P[id]['box']=(int(min(a for a,_ in q)),int(min(b for _,b in q))); P[id]['res']=(int(max(a for a,_ in q))-P[id]['box'][0]+1,int(max(b for _,b in q))-P[id]['box'][1]+1)
PANELS=P
if __name__=='__main__': print(' '.join(k for k,v in P.items() if v['s']))
