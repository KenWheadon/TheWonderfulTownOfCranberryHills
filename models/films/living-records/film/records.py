"""records.py : the living records. A record with a face on its label, white gloves and shoes, songs that can be seen (notes), and the jars they end up in.
r=Rec(R,'s',at=(x,y,z),...) : every argument a number, a list of [second, value] or a function of the time, like void.Void. The whole thing is computed for each picture (R.TICK)."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from acting import ev
import setpieces as SP
from void import tubev, tubef
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos
LABEL=dict(s=(.85,.06,.16),a=(.98,.48,.03),t=(.05,.48,.50),b=(.30,.10,.55),g=(1.,.66,.10),n=(.80,.10,.30)); R0=.17; RL=.108
def once(name,*a,**k): return bpy.data.materials.get(name) or mat(name,*a,**k)
REST=lambda t:((.07,.03,-.10),(.07,.03,-.10))
def up(t): return ((.12,.05,.17),(.12,.05,.17))
class Rec:
    """letter: whose voice moves the mouth. arms(t): both gloves, out/forward/up from the edge of the record. spent 0..1: it has been heard. lay: degrees it is tipped back, 90 is flat. spin: turns of the face. limbs=0: no arms and legs. bite: seconds from which a piece is missing"""
    def __init__(s,R,letter='s',at=(0,0,0),yaw=0.,size=1.,lay=0.,spin=0.,bob=0.,lid=.30,brow=0.,gaze=(0,0),arms=REST,legs=.13,limbs=1,spent=0.,smile=.3,show=1.,tilt=0.,wide=0.,name=None,beat0=0.,bite=None,open_=0.):
        s.R=R; s.L=letter; s.a=dict(at=at,yaw=yaw,size=size,lay=lay,spin=spin,bob=bob,lid=lid,brow=brow,gaze=gaze,spent=spent,smile=smile,show=show,tilt=tilt,wide=wide,legs=legs,open_=open_); s.arms=arms; s.limbs=limbs; s.bite=bite; s.b0=beat0
        col=LABEL[name or letter]; blk=once('Vinyl' if name!='g' else 'VinylG',(.006,.006,.008) if name!='g' else (.95,.58,.10),.20,0. if name!='g' else .9,Coat_Weight=.6); gr=once('Groove' if name!='g' else 'GrooveG',(.035,.035,.042) if name!='g' else (.60,.33,.04),.35,0. if name!='g' else .9)
        s.e=empty('rec'); s.d=empty('disc'); s.d.parent=s.e; T=Matrix.Rotation(pi/2,4,'X'); s.disc=[]
        def flat(prof,m,n=72): o=lathe(prof,m,n,'rec',None,False); o.data.transform(T); o.parent=s.d; s.disc.append(o); return o
        flat([(0,-.004),(R0-.003,-.004),(R0,0),(R0-.003,.004),(0,.004)],blk); 
        for q in(.118,.128,.138,.148,.158): flat([(q,.0042),(q+.0035,.0048),(q+.007,.0042)],gr)
        s.lab=mat('Lab',col,.55); flat([(0,.0055),(RL,.0055),(RL,.004)],s.lab,48); flat([(RL,-.004),(RL,-.0055),(.012,-.0055)],s.lab,48); s.col=col
        W=once('RecW',(.93,.92,.88),.4,emit=.25); K=once('RecK',(.004,.004,.006),.4); M=once('RecM',(.10,.006,.012),.5); G=once('Glove',(.92,.91,.87),.6); N=once('RecArm',(.010,.010,.012),.35); sh=once('RecShoe',(.55,.03,.05),.25,Coat_Weight=1.); lidm=mat('Lid',tuple(c*.55 for c in col),.5); s.lidm=lidm
        fan=lambda n:[(0,1+i,1+(i+1)%n) for i in range(n)]; mk=lambda m,n=26:mesh('rf',[(0,0,0)]*(1+n),fan(n),m,False,s.d)
        s.eye=[mk(W) for _ in(0,1)]; s.lidl=[mk(lidm) for _ in(0,1)]; s.pup=[mk(K,18) for _ in(0,1)]; s.lip=mk(K); s.mo=mk(M); s.tg=mk(once('RecT',(.70,.12,.14),.5)); s.bt=mk(once('Gap',(.5,.3,.2),.5),12); s.bt.hide_render=True
        s.arm=[mesh('ra',[(0,0,0)]*(12*8),tubef(12,8,0),N,True,s.e) for _ in range(4)]; s.glove=[prim('sph',V((0,0,0)),(.055,.045,.060),G,seg=16) for _ in(0,1)]; s.thumb=[prim('sph',V((0,0,0)),(.022,.020,.036),G,seg=10) for _ in(0,1)]; s.shoe=[prim('sph',V((0,0,0)),(.060,.100,.046),sh,seg=16) for _ in(0,1)]
        for o in s.glove+s.thumb+s.shoe: o.parent=s.e
        if bite is not None:
            s.cut=[prim('sph',V((x,0,z)),(r,.2,r),K,seg=20) for x,z,r in((.150,.085,.10),(.105,.145,.09),(.175,.02,.07))]
            for o in s.cut:
                o.parent=s.d; o.hide_render=True; o.hide_viewport=False; o.display_type='WIRE'
            for d in s.disc:
                for o in s.cut: b=d.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=o; b.solver='EXACT'; b.show_render=False
        R.TICK.append(s.upd); s.upd(0)
    def g(s,k,t): return ev(s.a[k],t)
    def centre(s,t): return s.e.matrix_world@V((0,0,0))
    def upd(s,t):
        import lips
        def put(o,P): o.data.vertices.foreach_set('co',np.asarray([tuple(p) for p in P],np.float32).ravel()); o.data.update()
        q=s.g('bob',t); b=s.R.beat(t)+s.b0; k=abs(sin(b*pi)); sz=s.g('size',t); lg=s.g('legs',t)*(1 if s.limbs else 0); dz=q*(.045*k-.02); sway=q*7*sin(b*pi/1.)
        on=s.g('show',t)>.5
        for o in s.disc+s.eye+s.lidl+s.pup+[s.lip,s.mo,s.tg]: o.hide_render=not on
        for o in s.arm+s.glove+s.thumb+s.shoe: o.hide_render=not(on and s.limbs)
        if not on: return
        c=lg+R0+.02 if s.limbs else 0.; x,y,z=s.g('at',t); s.e.location=(x,y,z); s.e.scale=(sz,)*3; s.e.rotation_mode='ZXY'; s.e.rotation_euler=(math.radians(-s.g('lay',t)),0,math.radians(s.g('yaw',t))); sq=1+q*(.05*k-.03)
        s.d.location=(.02*q*sin(b*pi),0,c+dz); s.d.rotation_euler=(0,math.radians(s.g('tilt',t)+sway)+2*pi*s.g('spin',t),0); s.d.scale=(2-sq,1,sq)
        if s.bite is not None:
            for d in s.disc:
                for m in d.modifiers:
                    if m.type=='BOOLEAN': m.show_render=m.show_viewport=t>=s.bite
        sp=s.g('spent',t); gy=.16; 
        for m,c0 in((s.lab,s.col),(s.lidm,tuple(u*.55 for u in s.col))): m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*[u*(1-sp)+gy*sp*(1 if m==s.lab else .6) for u in c0],1)
        v,loud=lips.mouth(s.R.vo,t,s.L); y0=-.0062; lid=max(s.g('lid',t),sp*.97,.95 if (t*.41+ord(s.L)*.17)%1<.05 else 0); br=s.g('brow',t); gx,gz=s.g('gaze',t); wd=s.g('wide',t); A=np.linspace(0,2*pi,26,endpoint=False)
        for i,sd in enumerate((-1,1)):
            cx,cz=sd*.040,.032; rx,rz=.030*(1+.15*wd),.036*(1+.22*wd); hi=lambda x:rz*(1-2*lid)+x*sd*br*.5
            put(s.eye[i],[(cx,y0,cz)]+[(cx+rx*cos(a),y0,cz+rz*sin(a)) for a in A]); put(s.lidl[i],[(cx,y0-.0012,cz+rz)]+[(cx+rx*1.03*cos(a),y0-.0012,cz+max(rz*1.03*sin(a),min(rz*1.03*abs(sin(a)),hi(rx*cos(a))))) for a in A])
            pr=.0125*(1-.3*wd); px,pz=cx+gx*.014,cz-.004+gz*.018; put(s.pup[i],[(px,y0-.0006,pz)]+[(px+pr*cos(a),y0-.0006,pz+pr*1.25*sin(a)) for a in np.linspace(0,2*pi,18,endpoint=False)])
        op=.002+.036*max(v['aa'],.5*loud*(1-v['mm']))+.016*v['ee']+.026*v['oo']; op*=1-.9*max(v['mm'],.6*v['ff']); op=max(op,.034*s.g('open_',t)); op=max(.0022,op*(1-sp)); w=.034+.010*v['ee']-.014*v['oo']; sm=s.g('smile',t)*(1-sp)-.45*sp
        def mo(g,yy,lo=-9): return [(0,yy,-.038)]+[((w+g)*cos(a),yy,max(lo,-.038+(op+g)*sin(a)*(1. if sin(a)<0 else .6)+sm*.016*(cos(a)**2))) for a in A]
        put(s.lip,mo(.0032,y0)); put(s.mo,mo(0,y0-.0006)); put(s.tg,[(0,y0-.0010,-.038-op*.66)]+[(w*.55*cos(a),y0-.0010,-.038-op*.66+op*.30*sin(a)) for a in A]); s.tg.hide_render=op<.012
        if not s.limbs: return
        C=V((s.d.location.x,0,c+dz)); H=s.arms(t)
        for i,sx in((0,1),(1,-1)):
            sh=C+V((sx*R0*.97,0,-.01)); a_=H[i]; h=sh+V((sx*a_[0],-a_[1],a_[2])); md=(sh+h)/2+V((sx*.045,.02,-.045)); P=[(1-u)**2*sh+2*u*(1-u)*md+u*u*h for u in np.linspace(0,1,12)]; put(s.arm[i],tubev(P,np.full(12,.0085),8)); s.glove[i].location=h; s.thumb[i].location=h+V((-sx*.026,-.008,.018)); s.thumb[i].rotation_euler=(0,-sx*.6,0)
            hp=C+V((sx*.055,0,-R0*.95)); ft=V((sx*.075,0,.02+.03*q*max(0,sin(b*pi+ (0 if i else pi))))); md=(hp+ft)/2+V((sx*.03,-.02,0)); P=[(1-u)**2*hp+2*u*(1-u)*md+u*u*ft for u in np.linspace(0,1,12)]; put(s.arm[2+i],tubev(P,np.full(12,.0095),8)); s.shoe[i].location=ft+V((0,-.022,.004))
def note_mesh(k=0,m=None):
    """a song, or a bit of one"""
    m=m or once('Song',(1.,.42,.03),.4,emit=1.7); e=empty('note'); o=prim('sph',V((0,0,0)),(.050,.022,.036),m,(0,.4,0),seg=16); o.parent=e; o=prim('cyl',V((.022,0,.055)),(.007,.007,.115),m,bevel=0,seg=8); o.parent=e
    if k%2: o=prim('sph',V((.085,0,.012)),(.050,.022,.036),m,(0,.4,0),seg=16); o.parent=e; o=prim('cyl',V((.107,0,.067)),(.007,.007,.115),m,bevel=0,seg=8); o.parent=e; o=prim('box',V((.0645,0,.118)),(.092,.010,.018),m,(0,-.13,0),bevel=0); o.parent=e
    else: o=tube([(.024,0,.112),(.045,0,.092),(.056,0,.060)],[.008,.007,.002],m,8,'fl',e)
    return e
def note(R,at,show=lambda t:1.,k=0,size=1.,m=None,turn=0.):
    """at: function of the time; show: its size 0..1"""
    e=note_mesh(k,m)
    def go(t):
        u=ev(show,t); p=V(ev(at,t)); e.location=p+V((0,0,.008*sin(t*5+k))); e.rotation_euler=(0,.25*sin(t*4+k),math.radians(ev(turn,t))+.3*sin(t*2.3+k)); e.scale=(max(.001,size*u),)*3
        for o in e.children: o.hide_render=u<.02
    R.TICK.append(go); go(0); return e
def stream(R,p0,drift=(0,0,.5),t0=0.,t1=9.,every=.35,life=1.2,size=.9,spread=.12,seed=0):
    """notes that come out of somebody (p0: place or function of the time)"""
    import random; r=random.Random(seed); n=int((t1-t0)/every)
    for i in range(n):
        ts=t0+i*every; d=V(drift)+V((r.uniform(-1,1)*spread*2,r.uniform(-.3,.3)*spread,r.uniform(-1,1)*spread)); w=r.uniform(3,5)
        note(R,(lambda ts,d,w:lambda t:V(ev(p0,ts))+d*max(0,t-ts)+V((.03*sin(w*(t-ts)),0,0)))(ts,d,w),(lambda ts:lambda t:0. if t<ts or t>ts+life else min(1,(t-ts)/.15,(ts+life-t)/.25))(ts),k=i,size=size)
def jar(at,k=0,lid=True,song=True,label='HEARD',parent=None,s=1.,turn=0):
    """where a song goes when it has been heard"""
    e=empty('jar',at,turn); e.scale=(s,)*3; e.parent=parent; g=once('JarG',(.75,.92,.95),.05,Alpha=.16,Coat_Weight=1.); tn=once('JarL',(.70,.52,.18),.25,1.); pp=once('JarP',(.90,.85,.70),.7); ink=once('JarI',(.04,.03,.05),.6)
    o=lathe([(0,.002),(.052,.002),(.060,.012),(.060,.130),(.046,.150),(.046,.165)],g,28,'jar',e,False); o.visible_shadow=False
    if lid: lathe([(.050,.152),(.052,.178),(.046,.182),(0,.182)],tn,28,'jl',e,False)
    if label: box((-.040,-.0625,.045),(.040,-.0605,.085),pp,'jp',0,e); q=SP.text(label,(0,-.0632,.065),.020,ink); q.parent=e
    if song: n=note_mesh(k,once('SongJ%d'%(k%4),((1.,.42,.03),(.95,.10,.28),(.05,.70,.62),(.42,.15,1.))[k%4],.4,emit=1.4)); n.parent=e; n.location=(-.02 if k%2==0 else -.04,0,.050+.01*(k%3)); n.scale=(.62,)*3; n.rotation_euler=(0,.2*((k*7)%5-2),.4*((k*3)%5-2)); e['n']=1
    return e
def sleeve(at,col,title=None,rot=(0,0,0),parent=None,s=1.,art=0,ink=(.95,.92,.82)):
    """a cardboard sleeve, 36 cm, facing -y"""
    e=empty('slv',at); e.rotation_euler=[math.radians(x) for x in rot]; e.parent=parent; e.scale=(s,)*3; m=mat('Slv',col,.6); i=once('SlvI%d'%int(sum(ink)*9),ink,.6); box((-.18,-.004,0),(.18,.004,.36),m,'slv',.001,e)
    def disc(x,z,r,mm): o=lathe([(0,.0),(r,.0)],mm,36,'sd',e,False); o.data.transform(Matrix.Rotation(pi/2,4,'X')); o.location=(x,-.0052,z); return o
    c2=mat('Slv2',tuple(min(1,.15+1.-c) for c in col),.6)
    if art==1: disc(0,.215,.10,c2); disc(0,.215,.03,i)
    elif art==2: [box((-.15+.06*j,-.0058,.13),(-.115+.06*j,-.004,.16+.05*((j*3)%4)),c2 if j%2 else i,'sb',0,e) for j in range(5)]
    elif art==3: disc(-.05,.24,.055,i); disc(.06,.19,.075,c2)
    elif art==4: [box((-.16,-.0058,.14+.045*j),(.16,-.004,.155+.045*j),c2 if j%2 else i,'sb',0,e) for j in range(4)]
    if title:
        L=title.split('|'); 
        for j,x in enumerate(L): q=SP.text(x,(0,-.0066,.085-.040*j if len(L)>1 else .065),min(.050,.50/max(6,len(x))),i); q.parent=e
    return e
def gramophone(at,turn=0,R=None,spin=None,rec=None,arm=0.,s=1.):
    """a turntable with a horn. arm: 0 the needle is on the record, 1 it is up and away"""
    e=empty('gram',at,turn); e.scale=(s,)*3; wd=once('GrW',(.30,.10,.035),.35,Coat_Weight=.6); br=once('GrB',(.85,.55,.16),.20,1.); k=once('GrK',(.02,.02,.022),.4); box((-.25,-.22,0),(.25,.22,.11),wd,'gb',.012,e); box((-.27,-.24,0),(.27,.24,.022),wd,'gb',.008,e); lathe([(0,.112),(.175,.112),(.178,.122),(0,.122)],k,48,'pl',e,False)
    P=[(.17,.17,.11),(.20,.24,.20),(.12,.30,.38),(-.04,.28,.50),(-.18,.15,.57),(-.27,-.02,.61)]; import gear; pts=gear.rail([V(p) for p in P],30); n=len(pts); rad=[.020+.0*i if i<n*.45 else .020+.20*((i/n-.45)/.55)**2.1 for i in range(n)]; m=28; VV=tubev([tuple(p) for p in pts],rad,m); F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]; h=mesh('horn',VV,F,br,True,e); h.modifiers.new('s','SOLIDIFY').thickness=.004
    a=empty('tarm'); a.parent=e; a.location=(.205,-.06,.15); tube([(0,0,-.04),(0,0,.0)],.014,br,10,'ta',a); tube([(0,0,0),(-.06,-.05,.016),(-.115,-.045,.004)],.0065,br,8,'ta',a); q=prim('box',V((-.122,-.044,-.004)),(.034,.024,.016),k); q.parent=a; q=prim('cyl',V((-.126,-.044,-.016)),(.003,.003,.016),br,bevel=0,seg=6); q.parent=a
    def go(t): u=ev(arm,t); a.rotation_euler=(0,math.radians(13*u),math.radians(-38*u))
    if R: R.TICK.append(go); go(0)
    e['top']=.124; return e
