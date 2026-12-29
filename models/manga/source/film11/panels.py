"""JOY RIDE, chapter 11: pages, panels and cameras. A panel is a scene from scenes.py with its own camera: at, look, lens, in the space of the car when the two of them sit in one, or cu() round somebody's face.
Staged by PANEL-GUIDE.md. Salandra is on the left, Shrimp Detective in the middle, whoever gets shot on the right. From page 38 on he is left, she is in the middle, the plush is right."""
import math
from trim import PW,PH,SAFE as MG,FOOT,GT
import scenes as Z
from scenes import *
PRINT=DRAFT2=True
P={}
def cu(who,az=0,el=0,dist=.7,lens=50,up=.05,side=0.,roll=0,M=None):
    """round the face of s, w or o. az, el in degrees, from the way that person faces; up: above the mouth; side: moves the aim across the picture"""
    def fn(bpy,R):
        a=R.A[who]; c=V(a.mouth(0)); T_=a.world(0).to_3x3(); Zv=V((0,0,1)); c=c+Zv*up; yaw=math.radians(a.d['yaw']+az); e=math.radians(el); d=V((math.sin(yaw)*math.cos(e),-math.cos(yaw)*math.cos(e),math.sin(e))); put(R,c+d*dist,c,lens,roll,side)
    return fn
def put(R,at,look,lens,roll=0,side=0.):
    from mathutils import Quaternion
    o=R.sc.camera; q=(V(look)-V(at)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.location=V(at)+q@V((side,0,0)); o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); o.data.lens=lens
def half(bpy,R): R.S.half(R); R.PT.update(R.S.PT)
def seq(*F):
    def fn(bpy,R): [f(bpy,R) for f in F]
    return fn
def marks(bpy,R): R.PT.update({k:v for k,v in R.S.PT.items() if k!='gun'})
def p(id,scene,at=(0,-4,1.5),look=(0,0,1.5),lens=35,fn=None,cam=None,tilt=0,loc=1,**k):
    P[id]=dict(s='X',t=0.,set={**dict(scene=scene,cam=dict(at=at,look=look,lens=lens,tilt=tilt,loc=loc)),**k.pop('set',{})},fn=seq(*[f for f in(cam,marks,fn) if f]),**k); return id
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
    n=len(q); E=[]
    for i in range(n): (x,y),(X,Y)=q[i],q[(i+1)%n]; l=math.hypot(X-x,Y-y); nx,ny=-(Y-y)/l,(X-x)/l; E.append((x+nx*g,y+ny*g,X-x,Y-y))
    o=[]
    for i in range(n): (x,y,a,b),(X,Y,c,d)=E[i-1],E[i]; k=((X-x)*d-(Y-y)*c)/(a*d-b*c); o.append((x+a*k,y+b*k))
    return o
def layout(g): return g['rows']
def full(name,id,**k): page(name,(1,1,[id],[]),edge='tlrb',**k)
def two(name,a,b,y=.5,d=.03,**k): page(name,(y+d,y-d,[a],[]),(1,1,[b],[]),**k)
def three(name,a,b,c,y=(.33,.66),d=.03,**k): page(name,(y[0]+d,y[0]-d,[a],[]),(y[1]-d,y[1]+d,[b],[]),(1,1,[c],[]),**k)
# ------------------------------------------------------------------ cover, and one memory
full('00',p('0a',cover,(-1.35,-3.0,.75),(.02,-.25,.62),34,solid=1,roll=5))
full('01',p('1a',bowl,(.0,-.62,.42),(0,0,.105),46,sky=1.,stars=0),bg='black')
full('02',p('2a',gate(),(.6,-13.2,.75),(.2,0,5.6),33))
three('03',p('3a',walk(wL=dict(at=(.18,.40,.12),dir=(.2,.8,.6),palm=(0,0,1),grip=6)),(.0,-2.9,1.55),(0,0,1.42),36,roll=-3),p('3b',walk(wf='stern',wR=dict(at=(.10,.36,.24),dir=(-.1,.5,1),palm=(-1,0,0),grip=62,point=1)),cam=cu('w',8,-2,.95,38,up=.02,roll=4)),p('3c',walk(),cam=cu('s',2,0,.85,42,up=.06,roll=-4)))
three('04',p('4a',walk(wf='squint'),cam=cu('w',18,2,.70,44,up=.06,roll=-4)),p('4b',walk(sR=dict(at=(.12,.22,.02),dir=(-1,.1,.3),palm=(0,-1,0),grip=4)),cam=cu('s',-6,-4,1.10,36,up=-.04,roll=3)),p('4c',walk(slook=(6,-2.5,2.2),sf='squint'),cam=cu('s',-20,0,.50,50,up=.09,roll=-5)),y=(.36,.70))
# ------------------------------------------------------------------ the wheel
full('05',p('5a',wheelshot(),(-1.5,-20.5,1.3),(.3,0,8.0),32,roll=-3))
three('06',p('6a',levershot('SLOW',man=1),(2.6,-5.2,1.55),(3.45,-2,1.35),34,roll=-3,loc=0),p('6b',levershot('SLOW'),(2.95,-3.5,1.22),(2.95,-2.2,1.14),46,roll=0),p('6c',ride(0,back=0),(-.5,-2.5,1.25),(0,-.2,.95),36,roll=3),y=(.42,.70))
three('07',p('7a',ride(2,wL=dict(at=(.22,.34,.28),dir=(.5,.8,.3),palm=(0,-.2,-1),grip=5),wlook=(-2,-3,1.2)),(-.7,-3.2,.55),(0,0,1.02),32,roll=5),p('7b',ride(3,wlook=(.42,-.2,1.30),slook=(1.6,-3,.6)),(.1,-2.1,1.25),(0,0,1.22),36,roll=-3),p('7c',ride(4,wlook=(-1.5,-3,1.2),slook=(1.6,-3,.3),sf='squint'),cam=cu('s',-18,2,.62,42,up=.06,roll=4)))
three('08',p('8a',wheelshot(6,man=0),(10.5,-9,6),(5.2,0,9.2),30,roll=4),p('8b',wheelshot(42,man=0),(-3.4,-9.,14.5),(3.4,0,14.4),32,roll=-4),p('8c',wheelshot(78,man=0),(-10.5,-9,6),(-5.2,0,9.2),30,roll=4))
three('09',p('9a',ride(0,phase=-24,op=1,skip=(1,),slook=(5.,-1.8,.8),sf='talk',wlook=(-2,-3,1.2)),(1.4,-8.0,1.5),(1.18,0,2.0),28,roll=-3,loc=0),p('9b',ride(4,phase=-108,op=(2.4,-1.,6.),opface=EXPR['talk']),cam=cu('o',-10,6,.95,36,up=.02,roll=3)),p('9c',ride(2,phase=0,slook=(1.6,-3,.2),sf='stern'),cam=cu('s',-12,-4,.62,44,up=.06,roll=-4)),y=(.40,.68))
page('10',(.40,.34,[p('10a',ride(2,sf='stern',wf='stern',wlook=(.42,-.3,1.3),slook=(-.42,-.3,1.25)),(0,-2.05,1.25),(0,0,1.2),36,roll=3)],[]),(1,1,[p('10b',ride(3,wf='shock',wlook=(.6,-1.,1.1),slook=(2.,-1.8,.1),sf='stern',aim=(2.4,-2.2,.95),twist=30),(.45,-2.2,1.05),(.25,0,1.12),32,roll=-6)],[]))
page('11',(.62,.56,[p('11a',ride(0,phase=-24,op=1,skip=(1,),sf='stern',wf='shock',wlook=(4,-2.,.8),slook=(5.,-1.8,.6),aim='op',twist=30,opface=EXPR['tired']),(1.2,-7.9,1.35),(1.18,0,2.0),28,roll=-6,loc=0)],[]),(1,1,[p('11b',ride(0,phase=-24,op=1,skip=(1,),opface=dict(shock=1.,gape=.5)),cam=cu('o',-6,8,.95,36,up=.0,roll=6))],[]))
full('12',p('12a',fnwheelman(),(3.2,-4.5,.95),(3.88,-1.95,1.06),56,fn=half,roll=-5,ground='black',halo=9))
two('13',p('13a',levershot('FAST',2),(2.4,-4.9,1.35),(3.2,-2.1,.95),34,roll=-4),p('13b',levershot('DONT',2),(2.98,-3.4,1.20),(2.98,-2.2,1.12),44,roll=0),y=.52)
two('14',p('14a',spin(20),(-3,-17,1.2),(0,0,8.6),25,roll=9),p('14b',ride(2,swing=.5,wf='stern',wlook=(.42,-.4,1.3),slook=(-.42,-.5,1.25),wR=BAR(),wL=BAR(),sR=BAR(),sL=BAR()),(-.2,-2.2,.95),(0,0,1.12),32,roll=-14,tilt=1),y=.52)
two('15',p('15a',hub(out=1),(-1.0,-6.4,8.6),(.45,-1.5,9.75),34,roll=-6),p('15b',hub(crack=1),(-2.2,-7.4,8.4),(.5,0,9.7),30,roll=7),y=.50)
full('16',p('16a',roll(6,100),(9.0,-17.,.8),(5.8,0,7.6),27,roll=-6))
two('17',p('17a',crunch,(36.0,-11.5,3.2),(37.6,1.6,8.4),27,roll=-7),p('17b',upsidedown,(-.15,-2.35,1.12),(0,0,1.16),38,roll=0),y=.55)
full('18',p('18a',wreck(couple=1),(-1.5,-13.5,1.3),(.1,1.,3.6),37,ground=None,roll=-5))
two('19',p('19a',wreck(couple=1),(-1.1,-10.5,1.7),(.45,0,2.0),40,roll=0),p('19b',wreck(couple=dict(wlook=(.42,-.3,1.3),slook=(-.42,-.3,1.25)),openbar=1),(.5,-5.9,1.85),(.92,-1.9,1.72),38,roll=0),y=.50)
# ------------------------------------------------------------------ the coaster
full('20',p('20a',coastershot(x=8),(-7.5,-12,.9),(8.2,0,8.6),46,roll=3))
three('21',p('21a',station(man=1,wf='happy'),(5.2,-1.6,1.9),(.75,1.05,2.42),26,roll=-2),p('21b',boxshot,(0,-3.0,2.1),(0,0,.52),36),p('21c',station(sf='squint',slook=(1.6,-.8,1.2),crowd=0),cam=cu('s',-16,0,.44,52,up=.09,roll=-5)),y=(.42,.70))
two('22',p('22a',station(up=1,crowd=0,couple=0,opface=dict(smile=1.,gape=.8,shock=.6)),(1.3,-1.1,2.15),(1.6,1.95,2.72),30,roll=4),p('22b',station(wR=UP_(),wL=UP_(),slook=(1.8,-1.8,1.4),sf='stern',man=0),(4.4,-1.35,2.75),(-1.4,.0,1.85),29,roll=-3),y=.42)
two('23',p('23a',climb(9.6,crowd=4,wf='happy',wR=UP_(),wL=UP_(),slook=(-.36,-.5,1.2)),(3.,-10.5,4.4),(8.6,0,8.2),36,roll=0,loc=0),p('23b',climb(9.6,crowd=0,wR=UP_(),wL=UP_(),slook=(-.36,-.6,1.2),wlook=(.36,-.6,1.2),sf='talk',wf='calm'),(-.25,-2.6,1.2),(0,0,.95),33,tilt=1,roll=-4),y=.55)
two('24',p('24a',climb(14.8,crowd=4,wR=UP_(),wL=UP_(),moon=((22,60,24),7.)),(9.5,-12,9.6),(13.6,0,13.2),42,roll=0,loc=0),p('24b',climb(14.8,crowd=0,sf='stern',wf='stern',slook=(-.36,-.7,1.2),wlook=(.36,-.7,1.2),wR=BAR(),wL=BAR()),(-.1,-2.2,1.2),(0,0,1.08),36,tilt=1,roll=3),y=.55)
three('25',p('25a',climb(14.8,crowd=0,sf='stern',slook=(1.6,-2.6,.4)),cam=cu('s',-10,-4,.62,44,up=.06,roll=-5)),p('25b',climb(14.8,crowd=0,wf=dict(blink=1.,frown=.5)),cam=cu('w',8,-2,.62,44,up=.06,roll=4)),p('25c',climb(16.4,crowd=0,wf='shock',sf='stern',aim=(2.6,-2.0,-.4),twist=30,slook=(2.6,-2,-.2)),(.55,-2.3,.9),(.22,0,1.05),32,roll=-7,tilt=1),y=(.30,.58))
full('26',p('26a',climb(18.6,crowd=4,wR=UP_(),wL=UP_(),wf='shut',sf='stern',aim=(2.6,-2.4,.1),twist=30,slook=(2.6,-2.4,.4)),(-.70,-3.7,1.1),(.10,0,.62),40,tilt=1,roll=-12))
two('27',p('27a',coasterhalf(),(.9,-1.5,1.9),(1.7,1.95,2.25),30,fn=half,roll=5,ground='black'),p('27b',coasterlever(),(2.75,.35,2.2),(2.72,1.75,2.14),42,roll=0),y=.60)
two('28',p('28a',climb(23.4,crowd=4,wR=UP_(),wL=UP_(),sf='frown'),(29.5,-7.5,1.1),(22.4,0,2.9),27,roll=-9,loc=0),p('28b',climb(29.4,crowd=4,wR=UP_(),wL=UP_(),sf='stern',wf=CHEER,slook=(-.36,-.8,1.2)),(-.3,-2.9,1.35),(0,0,.95),29,tilt=1,roll=8),y=.46)
three('29',p('29a',climb(33.6,crowd=0,gap=GAP(),wR=UP_(),wL=UP_(),stalls=0),(31.4,-6.5,5.4),(37.4,1.6,4.9),26,roll=-4,loc=0),p('29b',climb(34.4,crowd=0,wf='shock',wR=UP_(),wL=UP_()),cam=cu('w',4,-2,.62,42,up=.06,roll=4)),p('29c',climb(34.4,crowd=0,sf='shock'),cam=cu('s',-4,-2,.62,42,up=.06,roll=-5)),y=(.48,.74))
full('30',p('30a',fly,(3.5,-15,12.),(-1.0,0,16.6),46,roll=-4))
two('31',p('31a',fall,(-1.5,-8.5,1.7),(1.5,0,2.5),30,roll=-4),p('31b',landed(slook=(-.36,-.8,1.2),wlook=(.36,-.8,1.2),wf='calm',splat=0,wR=BAR(),wL=BAR()),(.7,-4.9,1.7),(.2,0,1.3),32,roll=0),y=.50)
# ------------------------------------------------------------------ the booth
full('32',p('32a',booth(),(-1.5,-7.6,.95),(-.72,0,3.15),31,roll=0))
three('33',p('33a',booth(couple=0,man=0),(1.3,-2.35,1.75),(1.62,1.1,1.75),34,roll=-3),p('33b',booth(wlook=(1.6,1.,2.2),wR=dict(at=(.10,.46,.30),dir=(0,1,.15),palm=(-1,0,0),grip=62,point=1),man=0),cam=cu('w',-28,0,1.05,34,up=.0,roll=3)),p('33c',booth(sf='talk',slook=(WX,CY,1.6),wlook=(SX,CY,1.65)),(-2.55,-4.3,1.55),(-2.95,-1.3,1.45),38,roll=-3),y=(.42,.70))
page('34',(.34,.40,[p('34a',booth(couple=0,mface=dict(smile=1.,gape=.6,shock=.4)),(-.35,-1.9,1.55),(.22,.9,1.72),30,roll=-3)],[]),(.62,.56,[p('34b',booth(couple=0,man=0,big=0),(-.75,-2.1,2.05),(-.75,-.2,2.20),34,roll=2)],[]),(1,1,[p('34c',booth(sf='squint'),cam=cu('s',-14,0,.66,40,up=.06,roll=-4)),p('34d',booth(couple=0,mface=dict(smile=1.,frown=.6),mlook=(SX,CY,1.6)),cam=cu('o',-6,-4,.62,42,up=.04,roll=4))],[(.52,.46)]))
three('35',p('35a',booth(sf='stern',slook=(.35,.9,1.65)),cam=cu('s',-16,-6,.80,38,up=.04,roll=-4)),p('35b',booth(wlook=(-3.0,-6,1.6),wf='tired'),cam=cu('w',-62,0,.72,40,up=.06,roll=0)),p('35c',booth(aim=(.3,.8,1.35),sf='stern',wf='tired'),(-1.9,-4.2,1.35),(-1.7,-.6,1.5),32,roll=-5),y=(.32,.60))
three('36',p('36a',shelves(1),(-.55,-1.6,1.75),(-.75,1.9,1.80),34,roll=-4),p('36b',shelves(2),(-.2,-1.2,2.3),(-.45,1.9,1.75),30,roll=6),p('36c',boothhalf(),(-.5,-1.65,1.45),(.25,.9,1.52),32,fn=half,roll=-5),y=(.30,.58))
full('37',p('37a',allspag,(-.6,-8.2,1.3),(0,.6,2.75),42,roll=0))
three('38',p('38a',drop,(-.3,-5.6,1.2),(.1,0,1.85),29,roll=-4),p('38b',caught,(.0,-4.6,1.5),(-.10,-.2,1.42),34,roll=2),p('38c',caught,cam=cu('s',-6,-2,.72,40,up=.06,roll=-4)),y=(.40,.72))
# ------------------------------------------------------------------ the plush
three('39',p('39a',prize(wlook=(BX-.2,-.3,1.95),wR=dict(at=(.05,.50,.30),dir=(.1,1,.2),palm=(-1,0,0),grip=30)),(-.1,-3.9,1.55),(.05,0,1.35),34,roll=-3),p('39b',tagshot,(0,-1.7,.45),(0,0,.44),46),p('39c',prize(wf='shock',wlook=(BX-.2,-.3,1.9)),cam=cu('w',-10,-2,.70,40,up=.05,roll=4)),y=(.36,.68))
three('40',p('40a',prize(wf='talk',wlook=(-1.35,0,1.65),slook=(-.35,0,1.6)),(-.8,-3.0,1.6),(-.8,0,1.5),36,roll=-3),p('40b',prize(sf='squint'),cam=cu('s',-20,0,.50,48,up=.09,roll=4)),p('40c',prize(sf='talk',big=1),(-.7,-4.2,1.3),(-.2,0,1.35),34,roll=0),y=(.40,.62))
full('41',p('41a',prize(gun=(BX,-.1,1.25),wf='stern',sf='shock',slook=(-.35,0,1.6)),(-.05,-3.3,.95),(-.16,0,1.62),30,roll=-6))
two('42',p('42a',prize(gun=(BX,-.1,1.25),wf='stern',sf='shock'),(-.3,-4.1,1.35),(.0,0,1.30),30,roll=5),p('42b',prize(gun=(BX,-.1,1.25)),(.70,-2.6,1.45),(1.0,-.1,1.50),34,roll=-6),y=.56)
full('43',p('43a',bearhalf(),(.5,-5.2,1.1),(.32,0,1.42),35,fn=half,roll=-5))
full('44',p('44a',last,(.0,-4.3,1.35),(.20,0,1.95),47,roll=0))
P['0a'].update(look='cover')
for q in P.values(): q.setdefault('fig',14)
for g in PAGES:
    for id,q in layout(g):
        x0,y0,x1,y1=max(0,int(min(a for a,_ in q))),max(0,int(min(c for _,c in q))),min(PW,int(max(a for a,_ in q))+1),min(PH,int(max(c for _,c in q))+1); P[id]['box']=(x0,y0); P[id]['res']=(x1-x0,y1-y0)
PANELS=P
if __name__=='__main__': print(' '.join(P))
