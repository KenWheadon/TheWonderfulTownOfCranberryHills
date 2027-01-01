"""form23.py : the office and the form of A FORM OF SHRIMP, for ink. Metres, Z up, people face -Y, we look towards +Y.
form() the sheet of paper, as much of it as is left, office() Mr. Finley's room, desk(), lampbent(), ashes(), strip(), phone(), callcard(), brine() the house at 14 Brine Street."""
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,town as T,lot as LO,base,jobs21 as J,grill22 as GR
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; S=lambda k:Matrix.Scale(k,4); DZ=.80
# ------------------------------------------------------------------ the form: 3.0 wide, 4.4 high, its lower edge at z=0, its front to -Y
BOXES=(('where','WHERE DO YOU COME FROM?'),('what','WHAT ARE YOU?'),('born','DATE OF BIRTH'),('call','IN AN EMERGENCY, CALL'),('last','REASON FOR LEAVING YOUR LAST JOB'),('job','OCCUPATION'),('name','NAME')); BH=.545; B0=.14
def boxz(k): return B0+BH*[a for a,_ in BOXES].index(k)
def form(M,top=4.4,seed=1,s=None,flame=.30,low=0.,title=1,nf=6):
    """top: where the fire is, 4.4 is a whole sheet. s: the Set, so that the fire gets drawn. low: where it is torn off below"""
    g=root('form',M); r=random.Random(seed); burnt=top<4.39; n=46; U=[(3.0*i/n-1.5) for i in range(n+1)]
    T_=[top+(.07*math.sin(x*5+seed)+.05*math.sin(x*13+2*seed)+r.uniform(-.035,.035) if burnt else 0) for x in U]; L_=[low+((.05*math.sin(x*6+seed)+r.uniform(-.03,.03)) if low>0 else 0) for x in U]
    def sheet(d,y,mt,nm): P=[(x,y,a) for x,a in zip(U,L_)]+[(x,y,b-d) for x,b in zip(U,T_)]; return base.mesh(nm,P,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m(mt),False,g)
    if burnt: sheet(-.0,.004,'PkK','fchar'); sheet(.13,0,'PkPaper','fpap')
    else: sheet(0,0,'PkPaper','fpap')
    if title and top>4.3: words('FORM 1',(0,-.01,4.12),.17,'PkInk',parent=g)
    for i,(k,t) in enumerate(BOXES):
        z=B0+BH*i
        if z+BH>top+.05 or z<low-.02: continue
        words(t,(-1.34,-.01,z+.395),.175 if k!='last' else .145,'PkInk',parent=g,align='LEFT'); a,b,c,d=-1.36,1.36,z+.02,z+.285; rods([((a,-.006,c),(b,-.006,c),.008),((a,-.006,d),(b,-.006,d),.008),((a,-.006,c),(a,-.006,d),.008),((b,-.006,c),(b,-.006,d),.008)],'PkInk','fbox',5,g)
    if s is not None:
        k_=M.to_scale()[0]; bpy.context.view_layer.update()
        for k,_ in BOXES: s.PT['x_'+k]=tuple(M@V((0,-.02,boxz(k)+.165)))
        if burnt or flame<0:
            q=abs(flame); s.fires=getattr(s,'fires',[])+[(M@V((x,-.05,top-.02+(.25 if 0 else 0))),q*k_*(.8+.5*r.random()),(0,0,.5),5,seed+i) for i,x in enumerate(np.linspace(-1.3,1.3,nf))]
    return g
def strip(M,k=1.,s=None): return form(M@S(k),.80,4,s,flame=.0001 if s is None else .10,low=.05,nf=2)
def pencil(a,b,r=.012):
    a,b=V(a),V(b); d=(b-a).normalized(); rods([(tuple(a+d*r*6),tuple(b),r)],'PkR','pen',6); base.mesh('penk',[tuple(a)]+[tuple(a+d*r*6+x*r*math.cos(q)+y*r*math.sin(q)) for x,y in((d.orthogonal().normalized(),d.cross(d.orthogonal()).normalized()),) for q in np.linspace(0,2*pi,9)[:-1]],[(0,i+1,(i+1)%8+1) for i in range(8)],m('PkK'),False)
# ------------------------------------------------------------------ the room
BY=3.4
def desk(w=2.7,d=1.05,at=(0,0)):
    x,y=at; cube((x,y,DZ-.03),(w,d,.06),'PkK','dtop',bevel=.01); cube((x,y+.02,(DZ-.06)/2),(w-.14,d-.16,DZ-.06),'PkWood','dbox',bevel=.01); [cube((x+w*q,y-d/2+.05,.42),(w*.26,.04,.52),'PkPaper','dpan',bevel=.01) for q in(-.30,0,.30)]; cube((x,y,.04),(w-.10,d-.12,.08),'PkK','dfoot',bevel=0)
def scorch(x,z,k,seed=1):
    """where he leaned"""
    r=random.Random(seed); n=30; P=[(x+k*(.55+.45*r.random())*math.cos(a)*.8,BY-.012,z+k*(.55+.45*r.random())*math.sin(a)*(1.5 if math.sin(a)>0 else .8)) for a in np.linspace(0,2*pi,n+1)[:-1]]; base.mesh('scorch',P,[tuple(range(n))],m('PkK'),False)
def clock23(at,h,mi,r=.34):
    x,y,z=at; rods([((x,y-.06,z),(x,y,z),r)],'PkK','ck',40); rods([((x,y-.07,z),(x,y-.05,z),r*.88)],'PkPaper','ck',40); a=pi/2-2*pi*((h+mi/60)%12)/12; b=pi/2-2*pi*mi/60
    rods([((x,y-.085,z),(x+r*.48*math.cos(a),y-.085,z+r*.48*math.sin(a)),.022),((x,y-.085,z),(x+r*.74*math.cos(b),y-.085,z+r*.74*math.sin(b)),.015)],'PkK','ck',8); rods([((x+r*.70*math.cos(q),y-.08,z+r*.70*math.sin(q)),(x+r*.82*math.cos(q),y-.08,z+r*.82*math.sin(q)),.010) for q in np.linspace(0,2*pi,13)[:-1]],'PkK','ck',5)
def office(t=(4,20),desk_=1):
    LO.flat(-14,-12,14,BY,0,'HsPapA','ofl'); [LO.flat(i*.9-.008,-12,i*.9+.008,BY,.003,'PkG','ol') for i in range(-14,15)]; cube((0,BY+.1,2.4),(28,.2,4.8),'HsPapB','owal',bevel=0); cube((0,BY-.03,.14),(28,.06,.28),'PkK','osk',bevel=0)
    x=0; cube((x,BY-.03,2.15),(3.6,.08,1.9),'PkPaper','ownf',bevel=.01); cube((x,BY-.07,2.15),(3.4,.06,1.7),'PkPaper','own',bevel=0); [cube((x,BY-.12,1.38+.17*i),(3.44,.05,.05),'PkS','oblind',bevel=0) for i in range(10)]; rods([((x+1.3,BY-.14,1.3),(x+1.3,BY-.14,.95),.01)],'PkK','ocord',5)
    clock23((-2.75,BY-.02,2.75),*t); scorch(2.55,1.75,.42,2); scorch(-3.9,1.35,.34,5); scorch(3.9,2.2,.30,8)
    cube((3.6,BY-.30,.66),(1.0,.56,1.32),'PkS','ocab',bevel=.01); [cube((3.6,BY-.60,.24+.42*i),(.88,.03,.36),'PkPaper','odr',bevel=.005) for i in range(3)]; [cube((3.6,BY-.63,.30+.42*i),(.22,.03,.04),'PkK','odh',bevel=0) for i in range(3)]; ashes((3.6,BY-.30,1.32),.32,3)
    desk_ and desk()
def ashes(C,r=.3,seed=1,mt='PkG'):
    q=random.Random(seed); n=40; P=[]; K_=7
    for k in range(K_): 
        for i in range(n): a=2*pi*i/n; u=1-k/(K_-1); w=r*u*(1+.10*math.sin(3*a+seed)+.05*math.sin(8*a)); P.append((C[0]+w*math.cos(a),C[1]+w*.8*math.sin(a),C[2]+r*.55*(1-u)**.8*(1+.05*q.uniform(-1,1))))
    base.mesh('ash',P,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(K_-1) for i in range(n)],m(mt),True)
    for i in range(14): a=q.uniform(0,2*pi); w=r*q.uniform(.2,1.25); x,y=C[0]+w*math.cos(a),C[1]+w*.8*math.sin(a); z=C[2]+max(0,r*.55*(1-min(1,w/r)))+.012; s_=q.uniform(.02,.05); base.mesh('ashk',[(x+s_*q.uniform(.6,1.2)*math.cos(b),y+s_*math.sin(b),z+q.uniform(0,.02)) for b in np.linspace(0,2*pi,7)[:-1]],[tuple(range(6))],m('PkK'),False)
def lampbent(at,to,k=1.):
    """a desk lamp that looks somebody in the face"""
    at=V(at); h=at+V((0,.05,.50))*k; d=(V(to)-h).normalized(); rods([(tuple(at),tuple(at+V((0,0,.025))*k),.10*k)],'PkK','dlb',24); rods([(tuple(at),tuple(at+V((-.10*(1 if d.x>0 else -1),.03,.28))*k),.012*k),(tuple(at+V((-.10*(1 if d.x>0 else -1),.03,.28))*k),tuple(h),.012*k)],'PkK','dla',8)
    q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); base.lathe([(.03*k,-.10*k),(.06*k,-.09*k),(.13*k,.09*k),(.12*k,.09*k),(.05*k,-.07*k)],m('PkK'),32,'dls').matrix_world=Tr(h)@q; ball(tuple(h+d*.05*k),.13*k,'PkPaper','dlu'); return h,d
def beam(h,d,L=1.6,r0=.12,r1=.55):
    """the light itself, as a pale cone behind everybody is not needed: two lines"""
    pass
def seat(M):
    g=root('seat',M); cube((0,0,.44),(.46,.46,.06),'PkK','ses',g,bevel=.015); cube((0,.22,.80),(.44,.05,.50),'PkK','seb',g,bevel=.02); rods([((0,0,0),(0,0,.42),.03),((0,.20,.44),(0,.22,.60),.02)]+[((0,0,.05),(.26*math.cos(a),.26*math.sin(a),.03),.018) for a in np.linspace(0,2*pi,6)[:-1]],'PkK','sel',8,g)
# ------------------------------------------------------------------ small things
def phone(at,yaw=0,off=1,k=1.):
    """a black telephone. off: somebody has the receiver"""
    g=root('phone',Tr(at)@Rz(yaw)@S(k)); cube((0,0,.05),(.22,.20,.08),'PkK','phb',g,bevel=.02); cube((0,.03,.11),(.16,.10,.06),'PkK','phb',g,bevel=.02); rods([((0,-.055,.085),(0,-.065,.105),.062)],'PkPaper','phd',24,g); rods([((0,-.060,.090),(0,-.070,.110),.026)],'PkK','phd',16,g)
    if not off: receiver(Tr(at)@Rz(yaw)@Tr((0,.03,.165))@Ry(90)@S(k))
    return g
def receiver(M):
    g=root('recv',M); rods([((0,0,-.085),(0,0,.085),.016)],'PkK','rec',10,g); [ball((0,-.022,z),(.055,.05,.055),'PkK','rec',g,16) for z in(-.095,.095)]; return g
def cord(a,b,sag=.25,n=40):
    a,b=V(a),V(b); P=[]; 
    for i in range(n+1): t=i/n; p=a.lerp(b,t)+V((0,0,-sag*4*t*(1-t))); p+=V((.012*math.cos(i*2.1),.012*math.sin(i*2.1),0)); p.z=max(p.z,.012); P.append(tuple(p))
    rods([(p,q,.006) for p,q in zip(P,P[1:])],'PkK','cord',5)
def callcard(M,k=1.): 
    import mel; o=mel.card(); o.matrix_world=M@S(k); return o
# ------------------------------------------------------------------ 14 Brine Street
def brine(Y=3.0):
    """a narrow house at night: a door with a number on it, and one light, on the second floor"""
    LO.flat(-60,-40,60,Y-1.6,-.10,'TnRoad','rd'); cube((0,Y-.6,-.03),(120,2.2,.16),'TnWalk','wk',bevel=0)
    for x0,x1,h,mt in((-20,-9,8,'TnTrim'),(-9,-2.8,6.9,'TnWall'),(-2.8,2.8,9.6,'TnTrim'),(2.8,9,7.6,'TnWall'),(9,20,9.,'TnTrim')): cube(((x0+x1)/2,Y+2,h/2),(x1-x0-.05,4,h),mt,'hs',bevel=0); cube(((x0+x1)/2,Y-.05,h+.08),(x1-x0+.05,.5,.26),'PkK','hsc',bevel=0)
    for x in(-7.4,-4.4,4.4,7.4): [(cube((x,Y-.02,z),(1.1,.10,1.6),'TnTrim','dwf',bevel=0),cube((x,Y-.06,z),(.94,.08,1.44),'TnWin','dw',bevel=0)) for z in(1.9,4.9)]
    for x,z in((-1.5,7.4),(1.5,7.4),(1.5,4.7)): cube((x,Y-.02,z),(1.3,.10,1.7),'PkPaper','dwf',bevel=0); cube((x,Y-.06,z),(1.12,.08,1.52),'TnWin','dw',bevel=0)
    cube((1.2,Y-.02,1.25),(1.3,.12,2.5),'PkPaper','dof',bevel=0); cube((1.2,Y-.07,1.20),(1.10,.10,2.34),'PkK','dor',bevel=0); words('14',(1.2,Y-.14,1.72),.34,'LtW'); ball((1.58,Y-.16,1.12),.07,'PkPaper','dknob'); cube((1.2,Y-.35,.10),(1.6,.55,.14),'PkPaper','dstep',bevel=.01); cube((-1.2,Y-.10,1.95),(2.2,.10,.52),'PkPaper','bsg',bevel=.01); words('BRINE STREET',(-1.2,Y-.17,1.90),.25,'PkInk')
def litwindow(Y=3.0,x=-1.3,z=4.7):
    cube((x,Y-.02,z),(1.9,.10,1.9),'PkPaper','lwf',bevel=0); cube((x,Y-.06,z),(1.70,.05,1.70),'PkPaper','litw',bevel=0); cube((x,Y-.62,z-1.12),(2.1,.56,.56),'PkK','sill',bevel=0); cube((x,Y-.62,z-.83),(2.2,.64,.07),'PkPaper','sill2',bevel=0)
