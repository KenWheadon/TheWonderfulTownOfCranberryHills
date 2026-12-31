"""town.py : the street of chapter 13, and the people of the avatar films who are on it. Metres, Z up, the road runs along X, we look towards +Y.
street() the road with houses behind it, hole() the manhole, box_() the last parking space, sign() signs, guest() somebody baked by avatars/bake_*.py, crab() a crab of the family, flames() fire that always faces the camera, snake() Manhole Man."""
import bpy,math,random,os,json,numpy as np
from mathutils import Vector as V,Matrix
import park as PK,base
from park import Tr,Rx,Ry,Rz,m,rods,ball,cube,words,root
pi=math.pi; AV=os.path.expanduser('~/w/av13/'); HR=.55
PK.COL.update(TnWall=(.70,.70,.70),TnTrim=(.80,.80,.80),TnWin=(.05,.05,.06),TnGlass=(.5,.5,.5),PkAwn=(.30,.30,.31),TnRoad=(.30,.30,.31),TnWalk=(.75,.75,.74),PkHole=(.004,.004,.004),FlR=(.75,.06,.01),FlW=(.95,.85,.55),PkTear=(.85,.90,.95),PkSmoke=(.8,.8,.8))
ROAD=(-3.1,3.1); FACE=5.7
def sheet(x0,y0,x1,y1,z,mt,name): return base.mesh(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m(mt),False)
def road(at=None,r=HR):
    """the road; at: where the manhole is"""
    S=70
    if at is None: return sheet(-S,ROAD[0],S,ROAD[1],0,'TnRoad','ground')
    x,y=at; n=64; q=1.0; P=[(x+r*math.cos(2*pi*i/n),y+r*math.sin(2*pi*i/n),0) for i in range(n)]
    for i in range(n): a=2*pi*i/n; c,s=math.cos(a),math.sin(a); k=q/max(abs(c),abs(s)); P.append((x+k*c,y+k*s,0))
    F=[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]; b=len(P)
    for a,c,d,e in((-S,ROAD[0],x-q,ROAD[1]),(x+q,ROAD[0],S,ROAD[1]),(x-q,ROAD[0],x+q,y-q),(x-q,y+q,x+q,ROAD[1])): i=len(P); P+=[(a,c,0),(d,c,0),(d,e,0),(a,e,0)]; F.append((i,i+1,i+2,i+3))
    base.mesh('ground',P,F,m('TnRoad'),False)
def rim(at,r=HR):
    o=base.lathe([(r,-.0),(r+.10,.0),(r+.10,.018),(r,.018),(r,-2.6),(.0,-2.6)],m('PkHole'),64,'holewall',None,False); o.location=(*at,0); a=base.lathe([(r,.0),(r,.020),(r+.09,.020),(r+.09,.0)],m('PkS'),64,'holerim',None,False); a.location=(*at,0)
def cover(M,k=1.,name='grate'):
    """the sewer grate: a lid with raised blocks, its face up"""
    g=root(name,M@Matrix.Scale(k,4)); R=.50; o=base.lathe([(0,.0),(R,.0),(R,.045),(R-.045,.045),(R-.045,.030),(0,.030)],m('PkS'),64,name+'_disc',g,False); d=.094
    for i in range(-4,5):
        for j in range(-4,5):
            if math.hypot(i*d,j*d)<R-.095: cube((i*d,j*d,.036),(.058,.058,.022),'PkK',name+'_b',g,bevel=.004)
    for a in(0,pi): cube((.40*math.cos(a),.40*math.sin(a),.036),(.05,.09,.022),'PkK',name+'_b',g,bevel=.004)
    return g
def house(x0,x1,h,kind,name,seed=0,shop=None,door=1,board=0):
    """a flat front: rows of windows over a shop"""
    r=random.Random(seed); w=x1-x0; y=FACE; mt=('TnWall','TnTrim','PkG')[kind]; cube(((x0+x1)/2,y+2,h/2),(w,4,h),mt,name,bevel=.0); cube(((x0+x1)/2,y-.10,h+.10),(w+.10,.5,.32),'TnTrim',name+'cap',bevel=.02); n=max(2,round(w/1.7))
    z=4.0
    while z+1.9<h:
        for i in range(n):
            x=x0+w*(i+.5)/n; cube((x,y-.02,z+.85),(.92,.12,1.5),'TnTrim',name+'wf',bevel=.01); cube((x,y-.07,z+.85),(.76,.08,1.34),'TnWin',name+'w',bevel=0); cube((x,y-.12,z+.85),(.76,.04,.05),'TnTrim',name+'wb',bevel=0); cube((x,y-.14,z+.02),(1.06,.26,.09),'TnTrim',name+'ws',bevel=.01)
        z+=2.35
    cube(((x0+x1)/2,y-.05,1.55),(w-.5,.14,2.3),'TnGlass',name+'glass',bevel=0); cube(((x0+x1)/2,y-.09,.22),(w-.4,.16,.44),'TnTrim',name+'sill',bevel=.01)
    for i in range(1,n): cube((x0+w*i/n,y-.11,1.55),(.09,.10,2.3),'TnTrim',name+'mull',bevel=0)
    if shop or board: cube(((x0+x1)/2,y-.16,3.18),(w-.3,.22,.72),'PkPaper',name+'board',bevel=.02)
    if shop: words(shop,((x0+x1)/2,y-.285,3.18),min(.52,1.45*(w-.6)/max(1,len(shop))),'PkInk')
SHOPS=('RUG EXCHANGE','GUMMIES: SOLD OUT','BUREAU OF FORMS','BANK','BURGERS $0.00','WIGS','LARGE SHOES','TOOTHPASTE & GEESE')
def office(x0,x1,h=10.5,dx=.0,name='BASS, PIKE & ROE',sz=4.02):
    """where Mr. Finley works: a flat house with the firm's name on it, as in the films The Other Side and Dry Eye Eel (sz: how high the sign is, 0 for none), and a double door that stands open"""
    y=FACE; c=(x0+x1)/2+dx; w=x1-x0; d=1.75      # half the width of the door
    for a,b in((x0,c-d),(c+d,x1)): cube(((a+b)/2,y+2,1.6),(b-a,4,3.2),'TnTrim','off',bevel=0)
    cube(((x0+x1)/2,y+2,3.2+(h-3.2)/2),(w,4,h-3.2),'TnTrim','off',bevel=0); cube(((x0+x1)/2,y-.10,h+.1),(w+.1,.5,.32),'TnTrim','offcap',bevel=.02); cube((c,y+.9,1.6),(2*d,.1,3.2),'PkHole','offdark',bevel=0)
    for s in(-1,1): cube((c+s*(d+.07),y-.06,1.62),(.16,.2,3.0),'PkG','offjamb',bevel=0); g=root('leaf',Tr((c+s*(d+.05),y-.15,.14))@Rz(s*74)); cube((-s*.82,0,1.32),(1.64,.07,2.64),'TnTrim','leafframe',g,bevel=0); cube((-s*.82,-.02,1.40),(1.30,.08,2.10),'TnGlass','leafglass',g,bevel=0)
    cube((c,y-.06,3.18),(2*d+.32,.2,.14),'PkG','offjamb',bevel=0);
    if sz: cube((c,y-.12,sz),(6.3,.16,1.25),'PkK','offboard',bevel=.02); cube((c,y-.15,sz),(6.12,.16,1.07),'PkPaper','offboard2',bevel=.02); words(name,(c,y-.25,sz),min(1.,13.6/len(name)),'PkInk');
    sheet(c-d-.3,ROAD[1]+.3,c+d+.3,y-.6,.146,'PkS','mat')
    for z in(5.6,8.0):
        for i in range(3): x=x0+w*(i+.5)/3; cube((x,y-.02,z+.75),(1.2,.12,1.5),'TnTrim','owf',bevel=.01); cube((x,y-.07,z+.75),(1.02,.08,1.32),'TnWin','ow',bevel=0); cube((x,y-.12,z+.75),(.05,.04,1.32),'TnTrim','owb',bevel=0)
def street(at=(0,0),lid=1,shift=0,hole_=1,signs=((-6.5,'NO','PARKING'),(6.8,'NO','PARKING')),dash=1,houses=1,near=0,gaps=(),work=None,blank=()):
    """gaps: side streets between the houses, (x0,x1) each. work: where the office stands. blank: shops whose board stays empty, because the edge of the page would cut the words"""
    road(at if hole_ else None); S=70
    cube((0,(ROAD[1]+FACE)/2+.02,.06),(2*S,FACE-ROAD[1],.16),'TnWalk','walk',bevel=0); cube((0,ROAD[0]-1.6,.06),(2*S,3.2,.16),'TnWalk','walk2',bevel=0); sheet(-S,-S,S,ROAD[0]-3.1,-.02,'TnWalk','walk3')
    for y in(ROAD[1]-.02,ROAD[0]+.02): cube((0,y,.07),(2*S,.14,.17),'TnTrim','kerb',bevel=0)
    if hole_: rim(at)
    if hole_ and lid: cover(Tr((*at,-.03)))
    if dash: [sheet(i*3.2-.8+at[0]+1.6,-.07,i*3.2+.8+at[0]+1.6,.07,.004,'PkPaper','dash') for i in range(-9,10) if not(at[1]-.7<0<at[1]+.7 and abs(i*3.2+1.6)<.9)]
    if houses:
        x=-31+shift; W=(5.2,4.4,6.0,4.8,5.6,4.2,5.0,6.2,4.6,5.4,5.0,5.8); H=(9.,11.4,8.8,13.6,9.2,11.2,8.9,11.6,13.8,9.1,11.3,9.)
        for i,(w,h) in enumerate(zip(W,H)): 
            q=[(x,x+w-.04)]
            for a,b in(*gaps,*((work[:2],) if work else ())): q=[(u,v) for l,r in q for u,v in((l,min(r,a)),(max(l,b),r)) if v-u>1.6]
            [house(l,r,h,i%2,f'h{i}_',i,(lambda s:'' if s in blank else s)(SHOPS[i%len(SHOPS)]),board=1) for l,r in q]; x+=w
        for a,b in gaps: sheet(a+.5,ROAD[1]-.12,b-.5,S,.160,'TnRoad','side'); [cube((x_,(FACE+40)/2,.10),(.14,40-FACE+8,.17),'TnTrim','kerb',bevel=0) for x_ in(a+.5,b-.5)]
        if work: office(*work)
    for q in signs: sign((q[0],ROAD[1]+.45),q[1:])
def sign(at,lines,yaw=0,z=1.9,k=1.,name='sg'):
    n=len(lines); w=max(len(l) for l in lines)*.150+.22; h=.32*n+.16; g=root(name,Tr((*at,0))@Rz(yaw)@Matrix.Scale(k,4)); rods([((0,.04,0),(0,.04,z+h),.04)],'PkS',name+'post',10,g); cube((0,0,z+h/2),(w,.05,h),'PkK',name+'b',g,bevel=.02); cube((0,-.02,z+h/2),(w-.07,.05,h-.07),'PkPaper',name+'f',g,bevel=.02)
    for i,l in enumerate(lines): words(l,(0,-.05,z+h/2+((n-1)/2-i)*.31),.24,'PkInk',parent=g)
    return g
def meter(at):
    g=root('meter',Tr((*at,0))); rods([((0,0,0),(0,0,1.15),.035)],'PkS','mpost',10,g); cube((0,0,1.32),(.20,.13,.34),'PkG','mbox',g,bevel=.04); ball((0,0,1.49),(.20,.13,.18),'PkG','mbox',g); cube((0,-.068,1.42),(.13,.01,.10),'PkPaper','mface',g,bevel=0)
def space(x0,x1,y0=1.0,y1=ROAD[1]-.12,p=1):
    """the lines of a parking space, open towards the road"""
    w=.10
    for a in((x0,y0,x0+w,y1),(x1-w,y0,x1,y1),(x0,y1-w,x1,y1)): sheet(*a[:2],*a[2:],.006,'PkPaper','pline')
    if p: words('P',((x0+x1)/2,(y0+y1)/2-.1,.008),1.5,'PkPaper',(0,0,0),depth=.001)
def mailbox(at):
    g=root('mailbox',Tr((*at,.14))); cube((0,0,.62),(.62,.55,.95),'PkG','mb',g,bevel=.03); o=base.lathe([(0,-.31),(.275,-.31),(.275,.31),(0,.31)],m('PkG'),40,'mb',g,False); o.rotation_euler=(0,pi/2,0); o.location=(0,0,1.09); [cube((x,y,.08),(.07,.07,.16),'PkK','mbl',g) for x in(-.25,.25) for y in(-.2,.2)]; cube((0,-.285,.98),(.42,.02,.05),'PkK','mbs',g,bevel=0); words('MAIL',(0,-.29,.70),.20,'PkInk',parent=g)
# ------------------------------------------------------------------ people of the avatar films
class Doll:
    """something posed that comic.py can treat as a person"""
    def __init__(s,objs,mouth,yaw=0,at=(0,0),M=None):
        s.M=M or Matrix(); s._m=V(mouth); s.d=dict(yaw=yaw,at=at); s.p=type('P',(),{})(); s.p.parts={o.name:o for o in objs}; s.meta={}
    def mouth(s,t=0): return s._m
    def world(s,t=0): return s.M
def load(f,prefix,M):
    with bpy.data.libraries.load(AV+f+'.blend') as (a,b): b.objects=[n for n in a.objects if n.startswith(prefix+'~')]
    for o in b.objects: bpy.context.scene.collection.objects.link(o); o.matrix_world=M@o.matrix_world
    return list(b.objects)
def guest(f,pose,M=None,name=None):
    M=M or Matrix(); J=json.load(open(AV+f+'.json'))[pose]; O=load(f,f'{f}_{pose}',M); b=M@V(J.get('lip') or J['tip']); y=math.degrees(math.atan2((M.to_3x3()@V((0,-1,0))).x,-(M.to_3x3()@V((0,-1,0))).y)); d=Doll(O,b,y,tuple(M.translation)[:2],M); d.meta=J; return d
def w_(d,k): return d.M@V(d.meta[k])
FAM=dict(dad=dict(s=1.62,args=dict(shell=(.62,.40,.30),suit=(.02,.02,.03),stripe=(.9,.9,.9))),
 mum=dict(s=1.42,args=dict(shell=(.62,.40,.30),belly=(.74,.52,.40),suit=(.75,.73,.70),stripe=(.05,.05,.05),stache=.22,eye=(.20,.32,.16))),
 teen=dict(s=1.0,args=dict(shell=(.62,.40,.30),belly=(.70,.52,.30),suit=(.16,.16,.17),stripe=(.9,.9,.9),stache=.42)),
 kid=dict(s=.78,args=dict(shell=(.62,.40,.30),belly=(.84,.62,.46),suit=(.75,.73,.70),stripe=(.05,.05,.05),stache=.15,spines=False,eye=(.16,.26,.36))))
def crab(who,at,yaw,z=.14,**k):
    from crab import Crab
    f=FAM[who]; c=Crab(who,**f['args']); c.pose(at[0],at[1],yaw=yaw,s=f['s'],z=z,**k); bpy.context.view_layer.update(); d=Doll(c.objs,c.mouth_world(),yaw,at,Tr((*at,z))@Rz(yaw)); d.crab=c; d.s=f['s']; return d
# ------------------------------------------------------------------ fire
def tongue(o,d,p,L,w,k,ph=0,n=22):
    """one lick of fire in the plane: from o along d, p is across. Fat near its foot, a long thin tip that curls to the side k"""
    A=[];B=[]
    for i in range(n+1):
        t=i/n; c=o+d*L*t+p*k*L*(.20*t**2.2-.10*math.sin(pi*t)); q=w*math.sin(pi*min(1.,.36+t*.64))**1.25; A.append(c+p*q); B.append(c-p*q)
    return A+B[::-1]
def flames(R,at,size,wind=(0,0,0),seed=1,front=1,n=9):
    """fire round a head: one clear shape. Red with a black line round it, a white core behind the head so that the head stands out, a few sparks. It always faces the camera. n<8: a small lick without a core"""
    cam=R.sc.camera; q=cam.matrix_world.to_quaternion(); X,Y,Z=q@V((1,0,0)),q@V((0,1,0)),q@V((0,0,1)); C=V(at); w=V(wind); r=random.Random(seed); d=V((0,0,1))+w; d=(X*d.dot(X)+Y*d.dot(Y)); g=max(.7,d.length); d=d.normalized() if d.length>.05 else Y; p=Z.cross(d).normalized()
    if n<8: T_=((0,1.9,.30),(-.42,1.2,.24),(.42,1.35,.24))
    else: T_=((.02,2.55,.36),(-.44,2.05,.33),(.47,2.15,.33),(-.86,1.35,.27),(.88,1.45,.27))      # where it stands across, how long, how wide
    def layer(mt,k,dep):
        P=[];F=[]; o0=C-Z*dep; m_=36
        for i in range(m_): a=2*pi*i/m_; P.append(o0+(p*math.cos(a)*.98+d*(math.sin(a)*.80-.06))*size*k)
        F.append(tuple(range(m_)))
        for i,(u,L,wd) in enumerate(T_):
            s=1 if u>0 else -1; e=1+.10*math.sin(seed*2.1+i*1.7); o=o0+p*u*size*k*.80-d*size*k*.30*abs(u); T=tongue(o,(d+p*u*.26).normalized(),p,L*size*k*g**.4*e,wd*size*k*1.28,s*(1 if i else (-1)**seed)); j=len(P); P+=T; n_=len(T)//2; F+=[(j+a,j+a+1,j+2*n_-2-a,j+2*n_-1-a) for a in range(n_-1)]
        base.mesh('fire_'+mt,[tuple(v) for v in P],F,m(mt),False)
    layer('FlR',1.,size*1.05)
    if n<8: return
    layer('FlW',.66,size*.95)
    P=[];F=[]; o0=C-Z*size*1.05      # sparks
    for u,h,z in((-.62,2.15,.16),(.30,2.95,.13),(.86,2.0,.12)): T=tongue(o0+p*u*size+d*h*size*g**.4,d,p,size*z*2.4,size*z,1 if u>0 else -1); j=len(P); P+=T; n_=len(T)//2; F+=[(j+a,j+a+1,j+2*n_-2-a,j+2*n_-1-a) for a in range(n_-1)]
    base.mesh('fire_spark',[tuple(v) for v in P],F,m('FlR'),False)
def cig(base_,d,L=.10,lit=1,k=1.7):
    """a cigarette: white, black filter, red tip"""
    B=V(base_); d=V(d).normalized(); r=.0062*k; L*=k; rods([(B-d*.03,B+d*L*.30,r*1.03)],'PkG','cig_f',14); rods([(B+d*L*.30,B+d*L*.92,r)],'PkPaper','cig_p',14); rods([(B+d*L*.92,B+d*L,r*1.02)],'FlR' if lit else 'PkPaper','cig_t',14); return B+d*L
def bullet(at,d,k=1.,hot=0):
    d=V(d).normalized(); o=base.lathe([(0,-.55),(.24,-.55),(.24,.12),(.21,.32),(.13,.50),(0,.58)],m('FlR' if hot else 'PkSlug'),32,'bullet',None); o.matrix_world=Tr(at)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4); return o
PK.COL['PkBul']=(.75,.72,.62); PK.COL['PkSlug']=(.10,.10,.11)      # the flying bullet is black, the cigarette white: nobody can mix them up
# ------------------------------------------------------------------ Manhole Man
def snake(s,ctrl,facing,look,k=1.5,at=(0,0),lid=1,face={},hands=None,head=(0,0,0),taper=1,rings=230,shoe_=0):
    """ctrl: points from the end of his tail to his waist, in his own metres (times k in the picture), from the manhole"""
    import oldcast as K,rider as RD
    K.RINGS=rings; h=K.Snake(); h.frame.hide_render=True; vv,M=h.sweep([V(c) for c in ctrl],facing); L=h.length; vv=vv.copy(); RI=np.arange(K.RINGS)*K.DS
    if taper: c=vv.mean(1,keepdims=True); u=np.clip((L-RI)/.75,0,1); q=.34+.66*u*u*(3-2*u); vv=c+(vv-c)*q[:,None,None]
    vv[RI>L]=np.array(ctrl[0]); h.tube.data.vertices.foreach_set('co',vv.reshape(-1).astype(np.float32)); h.tube.data.update(); hb=h.rig.data.bones['Hips'].head_local; M=M@Tr((0,0,h.ground)); S=Tr((*at,0))@Matrix.Scale(k,4); Si=S.inverted()
    d=dict(M=M,hips=(hb.x,hb.y,hb.z-h.ground),spine=0,feet={},head=head,look=(Si@V(look),1.))
    if hands: d['hands']={n:dict(at=M@V(a),dir=M.to_3x3()@V(b),palm=M.to_3x3()@V(c),grip=g,pole=M.to_3x3()@V((sx,.3,-.5))) for n,sx,(a,b,c,g) in(('Left',1,hands[0]),('Right',-1,hands[1]))}
    a=RD.Rider(h,lambda t:d); a.turn=0; e=root('snakeroot',None); a.bake([1])
    for o in h.parts.values():
        if o.data.shape_keys:
            for kb in o.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=face.get(kb.name,0)
    e.matrix_world=S; h.rig.parent=e; h.tube.parent=e; [setattr(o,'parent',e) for o in h.parts.values() if o.parent is None]
    h.parts['tube']=h.tube; bpy.context.view_layer.update()
    if not lid: h.parts['lid'].hide_render=True
    bone=lambda b,v:h.rig.matrix_world@h.rig.pose.bones[b].matrix@h.rig.data.bones[b].matrix_local.inverted()@V(v)
    lm=K.landmarks(h); mth=bone('Head',(0,float(lm['nose'][1])+.012,float(lm['corner'][2]))); y=math.degrees(math.atan2(facing[0],-facing[1])); D=Doll(list(h.parts.values()),mth,y,at,S); D.p=h; D.top=bone('Head',(0,h.rig.data.bones['Head'].head_local.y-.02,h.lid_top)); D.lidR=(h.rig.matrix_world@h.rig.pose.bones['Head'].matrix@h.rig.data.bones['Head'].matrix_local.inverted()).to_3x3(); D.tail=S@V(ctrl[0])
    if shoe_: shoe(Tr(D.tail)@Rz(shoe_),k)
    return D
def shoe(M,k=1.5):
    g=root('oneshoe',M@Matrix.Scale(k,4)); ball((0,-.07,.05),(.115,.30,.11),'PkK','oshoe',g); ball((0,.05,.09),(.10,.13,.16),'PkK','oshoe',g); cube((0,-.06,.008),(.115,.31,.02),'PkS','oshoe',g,bevel=.008); return g
# ------------------------------------------------------------------ odds and ends
def dropper(tip,d,k=1.):
    """an eye dropper: rubber top, glass, one drop"""
    B=V(tip); d=V(d).normalized(); rods([(B,B-d*.10*k,.010*k)],'PkPaper','dropper',14); rods([(B-d*.10*k,B-d*.12*k,.016*k)],'PkS','dropper',14); ball(B-d*.155*k,(.042*k,.042*k,.07*k),'PkK','dropper')
def bottle(M,k=1.,flip=0):
    """the eye drops of the film Blind Spot (clinic.Bottle): nozzle at the origin of M, body along +z, 15 cm tall, EYE DROPS on two sides, to be read with the nozzle down (flip: with the nozzle up)"""
    g=root('bottle',M@Matrix.Scale(k,4)); dg=lambda:bpy.context.evaluated_depsgraph_get()
    base.lathe([(.0015,0),(.004,.004),(.007,.022),(.012,.026)],m('PkG'),32,'btl_tip',g); base.lathe([(.012,.026),(.030,.036),(.034,.044),(.034,.145),(.030,.152),(.0004,.153)],m('PkPaper'),48,'btl_body',g)
    for z0,z1 in((.044,.056),(.130,.145)): base.lathe([(.0343,z0),(.0350,z0),(.0350,z1),(.0343,z1)],m('PkK'),48,'btl_band',g,False)
    for side in(0,pi):
        for w,z,sz in((('EYE',.106,.040),('DROPS',.074,.030)) if not flip else (('EYE',.080,.040),('DROPS',.112,.030))):
            o=words(w,(0,0,0),sz,'PkInk',(0,0,0)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg())); W=o.matrix_world.copy(); X=[W@v.co for v in me.vertices]; bpy.data.objects.remove(o); cy=(max(v.y for v in X)+min(v.y for v in X))/2; r=.0346
            for v,c in zip(me.vertices,X): a=c.x/r+side; v.co=(r*math.sin(a),-r*math.cos(a),z+c.y-cy) if not flip else (-r*math.sin(a),-r*math.cos(a),z-c.y+cy)
            n=bpy.data.objects.new('words',me); bpy.context.scene.collection.objects.link(n); n.parent=g; me.materials.clear(); me.materials.append(m('PkInk'))
    return g
def drop(at,r=.012):
    o=base.lathe([(0,-1.),(.62,-.80),(.98,-.25),(.95,.18),(.62,.75),(.25,1.35),(0,1.9)],m('PkTear'),32,'eyedrop',None); o.location=at; o.scale=(r,)*3; return o
def eyes_on(P,r,yaw=0,gaze=(0,-1,.1),lid=0,stalk=0):
    """two eyes on a heap of noodles, looking at us"""
    g=V(gaze).normalized()
    for q in P:
        q=V(q); ball(q,2*r,'PkPaper','pile_eye'); ball(q+g*r*.80,(r*.92,)*3,'PkK','pile_pupil')
        if stalk: rods([(q-V((0,0,stalk)),q-V((0,0,r*.7)),r*.42)],'PkG','pile_stalk',12)
        if lid: o=base.lathe([(0,1.06),(.75,.75),(1.06,.0),(1.10,-.02)],m('PkG'),32,'pile_lid',None); o.matrix_world=Tr(q)@Rx(-8)@Tr((0,0,r*lid))@Matrix.Scale(r,4)
