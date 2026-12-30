"""place.py : the two places of I DON'T KNOW. street(): a sunny pavement. station(): the Cranberry Hills police, with a longer cell than last time, a sign that counts the days since the last escape, donuts, a plant.
Station: the desk is at y=0, people face -y, the cell is on the right. The bars at the front of the cell come in states: new, hole, curtain, bow, gone. cage(): what became of them round a chair."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, precinct as PC, jugg as J, shrimp as SR, busstop as BS, shop as S, noise as NO, uniform as U, food as FD, spag, setpieces as SP, gear as G, noir as N, people as Q
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from motion import smooth
V=Vector; pi=math.pi; Tr=Matrix.Translation; Rot=Matrix.Rotation; sin,cos=math.sin,math.cos; HERE=os.path.dirname(os.path.abspath(__file__))
FILL=30; AO=.62; EXPOSURE=.10; WK=BS.WK
X0,X1,YB,HT=-3.6,5.7,1.9,3.3; DX=(-2.9,-.35); DT=.86; A_,B_=1.95,5.32; Y0=-.10; ZT=2.50; DOOR=(2.05,2.97); XC=4.17; BARX=[round(3.10+.125*i,3) for i in range(18)]; SIGN=V((.98,YB-.05,1.93)); PLANT=V((.02,1.42,0)); BOXD=V((-.72,-.10,DT)); CHAIR=V((4.02,-1.75,0)); MON=V((-1.75,-.05,DT))
ev=lambda v,t:v(t) if callable(v) else v
# ------------------------------------------------ who is in it
def capless(): 
    h=NO.hecop(); h.parts['cap'].hide_render=True; h.nocap=True; return h
def make(w,d):
    if w=='j': return J.juggernaut(spots=d.get('spots',()),light=d.get('fur',1.))
    if w=='o': return capless() if d.get('nocap') else NO.hecop()
    return dict(s=SR.shrimp,c=U.cop,t=PC.third,b=PC.big,r=PC.burglar)[w]()
KIND={}
# ------------------------------------------------ pictures on things
def F(s,w='Black'): from PIL import ImageFont; return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def pic(name,W_,H_,dr,bg=(238,236,228)):
    p=f'{HERE}/../t/{name}.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw; im=Image.new('RGB',(W_,H_),bg); dr(im,ImageDraw.Draw(im)); os.makedirs(os.path.dirname(p),exist_ok=True); q=p+'.%d.png'%os.getpid(); im.save(q); os.replace(q,p)
    m=mat('Pic'+name,(1,1,1),.6); t=m.node_tree; n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); t.links.new(n.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
BLUE=(20,34,90)
def a_sign(im,d):
    W_,H_=im.size; d.rectangle((14,14,W_-14,H_-14),outline=BLUE,width=14); d.text((W_/2,104),'DAYS',font=F(120),fill=BLUE,anchor='mm'); d.text((W_/2,222),'SINCE THE LAST',font=F(88),fill=BLUE,anchor='mm'); d.text((W_/2,330),'ESCAPE',font=F(128),fill=(178,20,18),anchor='mm'); d.rectangle((W_/2-190,430,W_/2+190,780),fill=(18,18,20))
def a_num(n): return lambda im,d:d.text((im.size[0]/2,im.size[1]/2-8),str(n),font=F(300),fill=(250,214,60),anchor='mm')
def a_unit(w):
    def go(im,d): W_,H_=im.size; d.text((W_/2,H_/2),w,font=F(118 if len(w)<6 else 100),fill=(30,30,36),anchor='mm')
    return go
def a_donuts(im,d): W_,H_=im.size; d.text((W_/2,H_/2),'DONUTS',font=F(150),fill=(255,250,240),anchor='mm')
def counter(R,n=((-9,0),),unit=None,tape=-9.):
    """the sign. n: [(second, number), ...]; unit: a piece of paper over DAYS, stuck on at second `tape`"""
    w,h=1.04,.95; wd=mat('StTrim',(.20,.09,.04),.4); boxes([((SIGN.x-w/2-.05,YB-.03,SIGN.z-h/2-.05),(SIGN.x+w/2+.05,YB-.005,SIGN.z+h/2+.05))],[wd],'cf',.008); PC.pane(w,h,pic('count',900,822,a_sign),tuple(SIGN)); K=1.04/900
    ks=sorted({b for _,b in n}); y=SIGN.y-.012
    for k in ks:
        o=PC.pane(.40,.37,pic(f'num{k}',400,370,a_num(k),(18,18,20)),(SIGN.x,y,SIGN.z-.225))
        for f in R.fr:
            t=R.T(f); cur=[b for a,b in n if t>=a][-1]; R.hide(o,cur==k,f)
    if unit:
        o=PC.pane(.74,.20,pic('u_'+unit,640,170,a_unit(unit),(250,240,150)),(SIGN.x+.01,y-.004,SIGN.z+.355)); o.rotation_euler=(0,.045,0)
        for f in R.fr: R.hide(o,R.T(f)>=tape,f)
# ------------------------------------------------ bars
NP=64
def hw(z):
    """how far from her middle a bar has to go at that height: feet, belly, neck, ears"""
    return float(np.interp(z,(0,.25,.95,1.45,1.60,1.85,2.00,2.20,2.36,2.47),(.38,.46,.70,.46,.32,.32,.36,.40,.38,0)))
def bar(state,i,z):
    x0=BARX[i]; d=x0-XC; s=1 if d>=0 else -1; k=len(BARX)/2; rank=abs(i-(k-.5))-.5       # 0 for the two in the middle
    if state=='new': return (x0,Y0,z)
    if state=='hole':
        m=hw(z)+.030*rank*min(1,hw(z)*3); return (XC+s*max(abs(d),m),Y0+.035*sin(z*3+i)*(m>abs(d)),z)
    if state=='curtain':
        u=np.exp(-((z-1.05)/.55)**2) if z>1.05 else 1-.35*(1-z/1.05)**2; tg=.62+.045*rank; q=max(abs(d),tg); return (XC+s*(abs(d)+(q-abs(d))*u),Y0-.05*u*(rank%2),z)
HOLE=((.0625,2.48),(.052,2.25),(.060,2.07),(.12,2.04),(.175,2.10),(.20,2.26),(.27,2.37),(.345,2.33),(.365,2.20),(.31,2.02),(.29,1.86),(.32,1.70),(.30,1.60),(.42,1.48),(.60,1.28),(.69,.98),(.66,.62),(.52,.34),(.44,.20),(.40,.03))      # her outline, ears too
def barpath(state,i):
    if state=='hole' and i in(8,9): s=1 if i==9 else -1; return rope([(XC+s*x,Y0-.012,z) for x,z in HOLE])[::-1]
    return np.array([bar(state,i,z) for z in np.linspace(.03,ZT-.02,NP)])
def rope(P,n=NP):
    """evenly spaced points along a smooth line through P"""
    from scipy.interpolate import CubicSpline
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5)]; C=CubicSpline(t,P)(np.linspace(0,t[-1],n*6)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,C[:,k]) for k in range(3)],1)
def steel(): return mat('Bars',(.10,.11,.12),.35,1.)
def tubes(paths,r,name='bars'):
    p,f=SR.tubes(paths,np.full((len(paths),len(paths[0])),r),10); return mesh(name,p,f,steel()),p
def front(R,state='new',r=.016,to=None,u=None):
    """to, u: bends towards that state, u(t) 0..1"""
    if state=='gone': return
    if state=='bow': return bow(r)
    P=np.array([barpath(state,i) for i in range(len(BARX))]); o,_=tubes(P,r)
    if to:
        q,_f=SR.tubes(np.array([barpath(to,i) for i in range(len(BARX))]),np.full((len(BARX),NP),r),10); o.shape_key_add(name='Basis'); k=o.shape_key_add(name='bend'); k.data.foreach_set('co',q.astype(np.float32).ravel())
        for f in R.fr: k.value=u(R.T(f)); k.keyframe_insert('value',frame=f)
    return o
def bow(r):
    """the bars in the middle, tied. The rest are held aside, like curtains"""
    y=Y0-.05; z=1.98; L=[]; mid=range(5,13)
    for i in range(len(BARX)):
        if i not in mid: L.append(barpath('curtain',i)); continue
        if i in(6,7,10,11):       # four of them go into the bow
            s=1 if i>8 else -1; b=(i in(6,11)); w,h=(.62,.30) if b else (.42,.20); kx=XC+s*.03; dy=.0 if b else -.045
            L.append(rope([(BARX[i],Y0,ZT-.02),(BARX[i]-s*.10,Y0-.01,2.32),(kx,y,z+.05),(XC+s*w*.55,y-.07+dy,z+h*.95),(XC+s*w,y-.05+dy,z+h*.45),(XC+s*w*.96,y-.03+dy,z-h*.40),(XC+s*w*.5,y-.02+dy,z-h*.30),(kx,y-.03+dy,z),(XC+s*w*.42,y-.05+dy,z-.32),(XC+s*w*.75,y-.03+dy,z-.62-.12*b),(XC+s*(w*.75+.10),y-.02+dy,z-.66-.12*b)]))
        else: L.append(barpath('curtain',i))
    for i in(6,7,10,11):           # what is left of those four below: curled, like ribbon
        s=1 if i>8 else -1; x=XC+s*(.66+.10*(i in(6,11))); a=np.linspace(0,1,NP); th=a*4.2*pi; q=np.clip((a-.35)/.65,0,1); rr=.11*(1-.6*q); L.append(np.stack([np.full(NP,x)+s*0+rr*np.sin(th)*q*s,np.full(NP,Y0-.04)+0*a-.05*q,.03+.62*np.minimum(a/.35,1)*1.+rr*(1-np.cos(th))*q*1.],1))
    tubes(np.array(L),r); k,_=tubes(np.array([rope([(XC-.07,y-.05,z-.06),(XC-.08,y-.10,z+.02),(XC,y-.13,z+.07),(XC+.08,y-.10,z+.02),(XC+.07,y-.05,z-.06)]),rope([(XC-.07,y-.05,z-.10),(XC-.08,y-.11,z-.03),(XC,y-.14,z+.01),(XC+.08,y-.11,z-.03),(XC+.07,y-.05,z-.10)])]),r*1.25,'knot')
def cage(at,r=.024,R_=.80,H=2.55):
    """a birdcage, in police steel"""
    L=[]; n=26
    for i in range(n):
        a=2*pi*(i+.5)/n; c,s=cos(a),sin(a); L.append(rope([(at[0]+R_*c*k,at[1]+R_*s*k,z) for k,z in((1,.02),(1,.5),(1,1.1),(1,1.65),(.93,2.0),(.70,2.28),(.36,2.45),(.04,H))]))
    tubes(np.array(L),r); q=[]
    for z,k in((.05,1.),(1.10,1.),(1.72,1.)): q.append(np.array([(at[0]+R_*k*cos(a),at[1]+R_*k*sin(a),z) for a in np.linspace(0,2*pi,NP)]))
    q.append(np.array([(at[0]+.10*cos(a),at[1],H+.10+.10*sin(a)) for a in np.linspace(0,2*pi,NP)])); tubes(np.array(q),r*.9,'rings')
# ------------------------------------------------ furniture
def chair(at,yaw=0):
    w=mat('ChW',(.30,.13,.05),.35,Coat_Weight=.5); e=empty('chair',tuple(at),yaw); b=[((-.22,-.22,.42),(.22,.22,.465))]+[((x-.02,y-.02,0),(x+.02,y+.02,.42)) for x in(-.19,.19) for y in(-.19,.19)]+[((x-.02,.18,.46),(x+.02,.22,.98)) for x in(-.19,.19)]+[((-.21,.185,z),(.21,.215,z+.08)) for z in(.66,.88)]; boxes(b,[w],'ch',.006,e); return e
def plant(at,dead=False):
    p=lathe([(0,0),(.15,0),(.20,.30),(.22,.31),(.22,.36),(.19,.36),(.185,.32),(0,.32)],mat('PotC',(.55,.19,.09),.6),32,'pot',None,False); p.location=tuple(at); g=mat('LeafG',(.035,.17,.035),.35,Coat_Weight=.4); r=random.Random(4); O=[]
    for i in range(13):
        a=i*2.4; L=r.uniform(.55,.85); d=V((cos(a),sin(a),0)); n=12; P=[];s=V((-d.y,d.x,0))
        for j in range(n): u=j/(n-1); c=V((0,0,.32))+d*(.05+.42*u*u*L/.7)+V((0,0,L*(1.05*u-.42*u*u))); w=.065*math.sin(pi*min(1,u*.92+.08))**.8; P+=[c-s*w+V((0,0,.018)),c,c+s*w+V((0,0,.018))]
        O.append(mesh('leaf',P,[(j*3+k,j*3+k+1,(j+1)*3+k+1,(j+1)*3+k) for j in range(n-1) for k in(0,1)],g)); O[-1].location=tuple(at)
    return O,p
def donutbox(n=6):
    """open, on the desk. n: how many are left"""
    e=empty('dbox',tuple(BOXD),-12); pk=mat('BoxPink',(.86,.36,.48),.6); boxes([((-.24,-.17,0),(.24,.17,.008)),((-.24,-.17,0),(-.232,.17,.085)),((.232,-.17,0),(.24,.17,.085)),((-.24,-.17,0),(.24,-.162,.085)),((-.24,.162,0),(.24,.17,.085))],[pk],'db',0,e); l=empty('lid',(0,.17,.085)); l.parent=e; l.rotation_euler=(-.30,0,0); boxes([((-.24,0,0),(.24,.008,.33))],[pk],'dl',0,l); q=PC.pane(.44,.20,pic('donuts',880,400,a_donuts,(222,120,146)),(0,-.004,.17)); q.parent=l
    for i in range(n): d=J.donut(0,1.25); d.parent=e; d.location=(-.145+.145*(i%3),-.080+.155*(i//3),.035); d.rotation_euler=(.10,0,i*1.7)
def monitor(on=True):
    """an old television on the desk, its back to us"""
    e=empty('tv',tuple(MON),0); k=mat('TvK',(.05,.05,.055),.5); boxes([((-.27,-.20,.02),(.27,.12,.46)),((-.20,.10,.06),(.20,.26,.38)),((-.16,-.14,0),(.16,.16,.03))],[k],'tvb',.02,e); g=mat('TvS',(.55,.72,.80),.3,emit=2.2); q=box((-.23,-.212,.08),(.23,-.202,.41),g,'tvs',0,e)
    if on: l=bpy.data.lights.new('tvl','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=.46,.33; l.energy=30; l.color=(.70,.86,1.); o=link(bpy.data.objects.new('tvl',l)); o.parent=e; o.location=(0,-.23,.25); o.rotation_euler=(pi/2,0,0)
    return e
# ------------------------------------------------ the station
def station(R,bars='new',thick=.016,to=None,u=None,door=0.,count=None,unit=None,tape=-9.,donuts=6,greens=True,lampk=1.,tv=False,clock=(10,10),dark=1.,front_=None):
    wd=bpy.data.worlds.new('w'); bpy.context.scene.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1.,.94,.84,1); b.inputs[1].default_value=.42*dark
    up=mat('StWall',(.74,.70,.56),.85); lo=mat('StDado',(.12,.24,.26),.55); tr=mat('StTrim',(.20,.09,.04),.4,Coat_Weight=.4); fl=S.planks('StFloor',(.26,.16,.09),(.18,.10,.055)); wood=mat('StDesk',(.27,.11,.045),.32,Coat_Weight=.5); top=mat('StTop',(.36,.17,.08),.25,Coat_Weight=.6); br=mat('Brass',(.80,.55,.22),.24,1.); st=steel(); k=mat('ClkK',(.02,.02,.022),.4)
    box((X0-.1,-6.2,-.05),(X1+.1,YB,0),fl); L=[box((X0,YB,0),(X1,YB+.1,HT),up),box((X0-.1,-6.2,0),(X0,YB,HT),up),box((X1,-6.2,0),(X1+.1,YB,HT),up),box((X0-.1,-6.2,HT),(X1+.1,YB+.1,HT+.05),mat('StCeil',(.70,.66,.56),.9)),box((X0-.1,-6.3,0),(X1+.1,-6.2,HT),up),box((X0-.1,-6.2,0),(X1+.1,-6.17,1.05),lo)]
    if front_: A2=G.area; A2((front_[0],.95 if len(front_)<3 else front_[2],2.5),(front_[0],-1.8,1.4),1.5,front_[1],(1.,.94,.84))
    for o in L: o.visible_shadow=False
    boxes([((X0,YB-.03,0),(X1,YB,1.05)),((X0,-6.,0),(X0+.03,YB,1.05)),((X1-.03,-6.,0),(X1,YB,1.05))],[lo],'dado'); boxes([((X0,YB-.05,1.05),(X1,YB,1.11)),((X0,YB-.05,0),(X1,YB,.12))],[tr],'rail',.006)
    n=4; w=(DX[1]-DX[0]-.16)/n; boxes([((DX[0],-.36,0),(DX[1],.36,DT-.04))],[wood],'desk',.012); boxes([((DX[0]+.08+w*i+.03,-.385,.14),(DX[0]+.08+w*(i+1)-.03,-.355,DT-.16)) for i in range(n)],[mat('StPan',(.20,.075,.03),.35,Coat_Weight=.5)],'pan',.01); boxes([((DX[0]-.06,-.42,DT-.04),(DX[1]+.06,.42,DT))],[top],'dt',.012)
    boxes([((-2.75,YB-.06,2.52),(-.65,YB-.01,2.98))],[mat('StSign',(.016,.028,.085),.4,Coat_Weight=.5)],'sg',.015); SP.text('POLICE',(-1.70,YB-.065,2.75),.36,mat('SignGold',(.95,.66,.22),.25,1.),(90,0,0),.008,'ExtraBold')
    PC.pane(.70,.92,PC.picture('wanted',800,920,PC.wanted),(-3.02,YB-.02,1.80)); prim('cyl',V((-3.02,YB-.03,2.22)),(.025,.025,.02),mat('Pin',(.70,.03,.02),.3),(pi/2,0,0),0); counter(R,count or ((-9,0),),unit,tape)
    c=empty('clk',(-1.70,YB-.02,1.95)); cw=mat('ClkW',(.92,.90,.84),.5)
    for o in(prim('cyl',V((0,-.01,0)),(.40,.40,.04),k,(pi/2,0,0),0),prim('cyl',V((0,-.022,0)),(.36,.36,.03),cw,(pi/2,0,0),0)): o.parent=c
    hs=[box((-.008,-.045,-.01),(.008,-.040,.15),k),box((-.010,-.050,-.01),(.010,-.045,.10),k)]
    for o in hs: o.parent=c
    for f in R.fr:
        m=clock(R.T(f)) if callable(clock) else clock[0]*60+clock[1]; hs[0].rotation_euler=(0,m/60*2*pi,0); hs[1].rotation_euler=(0,m/720*2*pi,0); [o.keyframe_insert('rotation_euler',frame=f) for o in hs]
    boxes([((X0,-.52,0),(X0+.07,-.42,2.15)),((X0,.62,0),(X0+.07,.72,2.15)),((X0,-.54,2.151),(X0+.075,.74,2.25))],[tr],'df',.006); box((X0,-.42,0),(X0+.045,.62,2.15),mat('StDoor',(.34,.15,.06),.35,Coat_Weight=.5),'door'); box((X0+.045,-.25,1.15),(X0+.052,.45,1.95),mat('StGlass',(.72,.82,.86),.2,emit=.7),'gl')
    # the cell: sides, frame, door, bunk
    y1=YB; bars_=[(A_,y) for y in np.arange(Y0,y1,.125)]+[(3.035,Y0),(A_,Y0),(B_,Y0)]
    for x,y in bars_: prim('cyl',V((x,y,ZT/2)),(.036,.036,ZT),st,bevel=0,seg=10)
    boxes([((A_,Y0-.03,ZT-.02),(B_,Y0+.03,ZT+.05)),((A_-.03,Y0,ZT-.02),(A_+.03,y1,ZT+.05)),((3.0,Y0-.03,.0),(B_,Y0+.03,.04)),((A_-.025,Y0,1.12),(A_+.025,y1,1.17))],[st],'cb',.004)
    if bars=='new' and not to: boxes([((3.02,Y0-.03,1.12),(B_,Y0+.03,1.17))],[st],'mid',.004)
    if bars=='new' and thick>.02 and not to: boxes([((3.02,Y0-.034,zz),(B_,Y0+.034,zz+.06)) for zz in(.55,2.08)],[st],'mid2',.004)
    front(R,bars,thick,to,u)
    d=empty('celldoor',(DOOR[1],Y0,0)); W_=DOOR[1]-DOOR[0]
    for x in np.arange(-W_+.02,-.01,.125): q=prim('cyl',V((x,0,ZT/2)),(.032,.032,ZT-.08),st,bevel=0,seg=10); q.parent=d
    for q in(boxes([((-W_,-.025,.03),(0,.025,.08)),((-W_,-.025,ZT-.10),(0,.025,ZT-.05)),((-W_,-.025,1.24),(0,.025,1.30))],[st],'db',.004),box((-W_-.005,-.05,.98),(-W_+.18,.05,1.24),br,'lock',.008),prim('cyl',V((-W_+.09,-.052,1.10)),(.030,.030,.01),mat('Bore',(.002,.002,.002),.9),(pi/2,0,0),0,12),prim('cyl',V((-W_+.09,.052,1.10)),(.030,.030,.01),mat('Bore',(.002,.002,.002),.9),(pi/2,0,0),0,12)): q.parent=d
    for f in R.fr: d.rotation_euler=(0,0,math.radians(ev(door,R.T(f)))); d.keyframe_insert('rotation_euler',frame=f)
    boxes([((3.55,1.22,.42),(5.15,1.86,.50))],[wood],'bunk',.01); boxes([((3.55,1.22,.50),(5.15,1.86,.58))],[S.fabric('Mattress',(.55,.55,.50),.9,300,.3)],'mt',.03)
    if donuts is not None: donutbox(donuts)
    if greens: R.plant=plant(PLANT)
    if tv: monitor()
    else: PC.phone(R,(-2.35,.0,DT),0,cord=False)
    pp=mat('Paper',(.86,.84,.78),.8); r=random.Random(2)
    for i in range(5): x=r.uniform(-2.2,-1.1); o=box((-.105,-.148,0),(.105,.148,.004+.012*r.random()),pp); o.location=(x,r.uniform(-.15,.2),DT); o.rotation_euler=(0,0,r.uniform(-.5,.5))
    A=G.area; A((-1.4,-2.2,3.2),(-1.2,.2,1.1),2.4,150*lampk,(1.,.93,.80)); A((1.0,-1.6,3.1),(1.0,.8,1.1),1.8,95*lampk,(1.,.92,.78)); A((3.9,-2.2,3.1),(4.0,.8,1.0),1.8,130*lampk,(.90,.95,1.)); A((4.1,.9,3.2),(4.1,.8,0),1.2,34*lampk,(.86,.93,1.))
    for x in(-2.4,-.7): prim('cyl',V((x,-.3,2.95)),(.012,.012,.7),k,bevel=0); lathe([(.03,.14),(.06,.13),(.19,.03),(.20,0),(.195,0)],mat('ShadeG',(.02,.16,.09),.3,Coat_Weight=.6),32,'pl',empty('pl',(x,-.3,2.52)),False); prim('sph',V((x,-.3,2.55)),(.11,.11,.09),mat('PenB',(1.,.80,.5),.4,emit=6),bevel=0,seg=16)
def street(R,names=('SOUP','CLOCKS','SANDWICHES','BUTTONS'),near=False): BS.street(R.res,R.spp,list(names),4.9,(-14,14),near)
def build(R,where='station',**k): (street if where=='street' else station)(R,**k)
# ------------------------------------------------ things people do with things
def handbag(R,w='j',side='Left',drop=None):
    """over her wrist"""
    e=J.bag(); a=R.A[w]
    for f in R.fr: t=R.T(f); G_,P=a.solve(t); W=a.world(t); p=W@(P[side+'ForeArm'].lerp(P[side+'Hand'],.86)); q=W.to_3x3().to_4x4(); R.key(e,Tr(p+V((0,0,-.035)))@q@Rot(.10*sin(t*2.3),4,'Y')@Rot(pi/2,4,'Z'),f,1.25)
def bagon(R,at,yaw=0): e=J.bag(); e.location=V(at)+V((0,0,.345)); e.rotation_euler=(0,0,yaw); e.scale=(1.25,)*3
def snack(R,w='j',side='Right',bites=((-9,0),),until=99,frm=-9):
    """a donut in her hand. bites: [(second, how many bites are gone)]"""
    a=R.A[w]
    for n in sorted({b for _,b in bites}):
        o=J.donut(n,1.75)
        for f in R.fr:
            t=R.T(f); cur=[b for x,b in bites if t>=x][-1]; g=a.grip(side,t); m=a.mouth(t); d=(m-g.translation).normalized(); y=-d; x=y.cross(V((0,0,1))).normalized(); z=x.cross(y); M=Matrix((x,y,z)).transposed().to_4x4(); R.key(o,Tr(g.translation+d*.035+V((0,0,.012)))@M@Rot(-.95,4,'X'),f); R.hide(o,cur==n and frm<=t<until,f)
def hatfly(R,w='o',t0=1.,t1=1.9,side='Right'):
    """his cap: from his hand on to his head"""
    from film import headm
    a=R.A[w]; o=a.p.parts['cap']; m0=[q for q in o.modifiers if q.type=='ARMATURE'][0]; me=o.data; c=sum((v.co for v in me.vertices),V())/len(me.vertices); o.parent=None; o.modifiers.remove(m0); o.hide_render=False
    for f in R.fr:
        t=R.T(f); H=headm(a,t); g=a.grip(side,t); A=Tr(g.translation+V((0,-.02,-.05)))@a.world(t).to_3x3().to_4x4()@Rot(-.5,4,'X')@Tr(-c); u=smooth((t-t1+.14)/.14); q=A.to_quaternion().slerp(H.to_quaternion(),u); X=q.to_matrix().to_4x4(); p=(A@c).lerp(H@c,u); X.translation=p-q.to_matrix()@c; R.key(o,X,f); R.hide(o,t>=t0,f)
def noodles(R,n,t0,frm,seed=1,speed=(1.5,4.),up=(1.,3.4),floor=WK,land=None):
    """spaghetti in the air. frm(k): where noodle k leaves. land: a place some of them end on"""
    rg=np.random.default_rng(seed)
    for i in range(n):
        k=26; L=rg.uniform(.16,.34); u=np.linspace(0,1,k); r=rg.uniform(.02,.05); th=rg.uniform(0,6.3); P=np.stack([r*np.cos(th+u*L/r),r*np.sin(th+u*L/r)+.0,(u-.5)*L*.7],1); p,F=SR.tubes([P],np.full((1,k),.0056),6); o=mesh('fly',p,F,spag.pasta()); a=o.data.attributes.new('sauce','FLOAT','POINT'); a.data.foreach_set('value',np.full(len(p),rg.uniform(-.3,.45),np.float32)); p0=V(frm(i)); an=rg.uniform(0,2*pi); sp=rg.uniform(*speed); v=V((cos(an)*sp,sin(an)*sp*.8,rg.uniform(*up))); ax=V(rg.normal(size=3)).normalized(); w=rg.uniform(3,9); td=t0+rg.uniform(0,.75)
        for f in R.fr:
            t=R.T(f)-td; q=p0+v*max(0,t)+V((0,0,-4.9*max(0,t)**2)); q.z=max(q.z,floor+.012); R.key(o,Tr(q)@Matrix.Rotation(w*max(0,min(t,1.2)),4,ax),f); R.hide(o,t>0,f)
def draped(R,w,items,frm=-9):
    """noodles that stay on somebody: [(part of him, place in his rest pose, how wide)], for hats and shoulders"""
    from film import headm
    a=R.A[w]; rg=np.random.default_rng(5)
    for bone,p,s in items:
        for j in range(5):
            k=30; u=np.linspace(-1,1,k); b=rg.uniform(-.03,.03); X=np.stack([u*s*rg.uniform(.7,1.1),b+.02*np.sin(u*7+j),-(np.abs(u)**2.2)*s*rg.uniform(.7,1.3)+.010*j*.6+.006*np.sin(u*13+j)],1)@np.array(Matrix.Rotation(rg.uniform(-.9,.9),3,'Z')).T; q,F=SR.tubes([X],np.full((1,k),.0056),6); o=mesh('drape',q,F,spag.pasta()); at=o.data.attributes.new('sauce','FLOAT','POINT'); at.data.foreach_set('value',np.full(len(q),rg.uniform(-.2,.5),np.float32))
            for f in R.fr:
                t=R.T(f); G_,P=a.solve(t); M=a.world(t)@Tr(P[bone])@G_[bone].to_4x4()@Tr(-a.head[bone]); R.key(o,M@Tr(p),f); R.hide(o,t>=frm,f)
def slurp(R,t0,t1,w='j',side='Right',n=5):
    """a few noodles between her hand and her mouth that get shorter from t0 to t1"""
    a=R.A[w]
    for i in range(n):
        k=24; u=np.linspace(0,1,k); q,F=SR.tubes([np.stack([u*0,u*0,u],1)],np.full((1,k),.0062),6); o=mesh('slurp',q,F,spag.pasta()); at=o.data.attributes.new('sauce','FLOAT','POINT'); at.data.foreach_set('value',np.full(len(q),.1*i,np.float32)); o.shape_key_add(name='Basis')
        for f in R.fr:
            t=R.T(f); m=a.mouth(t)+V((.010*(i-2),0,0)); h=a.grip(side,t).translation; c=smooth((t-t0)/(t1-t0)); L=1-c; e=h.lerp(m,c); sag=.10+.03*i
            P=np.array([(m.lerp(e,x)+V((.012*sin(x*9+i+t*14)*L,0,-sag*L*4*x*(1-x)))) for x in u]); q2,_=SR.tubes([P],np.full((1,k),.0062),6); kb=o.shape_key_add(name=f'f{f}'); kb.data.foreach_set('co',q2.astype(np.float32).ravel()); kb.slider_max=1
            for g,v in((f-1,0),(f,1),(f+1,0)): kb.value=v; kb.keyframe_insert('value',frame=g)
            R.hide(o,t0-.35<t<t1,f)
def after(R):
    """the spaghetti on her. d['spag']: one (from, until) per spot"""
    for w,a in R.A.items():
        if w[0]!='j' or not a.d.get('spots'): continue
        T_=a.d.get('spag',[(-9,99)]*len(a.d['spots']))
        for (t0,t1),n,p in zip(T_,a.p.noodles,a.p.patches):
            for f in R.fr: on=t0<=R.T(f)<t1; R.hide(n,on,f); R.hide(p,not on,f)
def spotw(R,i,t,w='j'):
    """where spot i is in the room"""
    a=R.A[w]; p,n=a.p.spot[i]; G_,P=a.solve(t); b='Spine1'; return a.world(t)@(P[b]+G_[b]@(p+n*.08-a.head[b]))
