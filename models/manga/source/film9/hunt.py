"""What Root Cause adds to Noise Complaint: burglars, the bullet tree's face, the flower pot that shakes, the tear, the city on fire.
extras(...) is called for every shot, after the people are placed."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix
import base, food as FD, noir as N, noise as NO, opinion as O, people as Q, crowd as CR, folk as FO, shrimp as S, spag, gear as G, mel as ME, roots as RT, setpieces as SP
from base import mesh, tube, lathe, box, boxes
from people import mat, prim, link, attr
from motion import smooth, curve
V=Vector; pi=math.pi; sin,cos=math.sin,math.cos; Tr=Matrix.Translation; Rot=Matrix.Rotation; M_=RT.M_
def water():
    """clear, with a bright edge"""
    m=bpy.data.materials.get('ClearWater')
    if m: return m
    m=mat('ClearWater',(.30,.52,.66),.03,Coat_Weight=1.); t=m.node_tree; w=t.nodes.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; q=t.nodes.new('ShaderNodeMapRange'); q.inputs[3].default_value=.16; q.inputs[4].default_value=.85; t.links.new(w.outputs['Facing'],q.inputs[0]); t.links.new(q.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha']); return m
BEAT=.62                      # seconds between two thumps of the noisy man, heard through the ground
thump=lambda t,p=0.:math.exp(-((t-p)%BEAT)*9)
# ------------------------------------------------ burglars
def beanie(): f=Q.fabric('Beanie',(.012,.012,.014),.95,300,.6); return lathe([(.106,-.012),(.112,-.010),(.114,.022),(.107,.026),(.104,.060),(.082,.098),(.045,.118),(.0,.122)],f,40,cap=False)
def burglar(i=0):
    """striped shirt, mask, and a sack that says it is not his"""
    K=[('caucasian',.35,'average','skin_middleage_caucasian_male.jpg','eyebrows_eyebrow008',{'head/head-round':.6,'nose/nose-scale-depth-incr':.6}),('african',.25,'average','skin_young_african_male.jpg','eyebrows_eyebrow006',{'head/head-oval':.6}),('caucasian',.6,'max','skin_middleage_caucasian_male.jpg','eyebrows_eyebrow003',{'head/head-square':.7,'stomach/stomach-pregnant-incr':.6})][i%3]
    h=NO.man(K[0],K[1],K[2],K[3],None,NO.CS(3),NO.zoned(NO.stripes,(.014,.014,.018)),'eyes_blue.png' if i==0 else 'eyes_brown.png',K[4],K[5],{'eye-left-opened-up':.3,'eye-right-opened-up':.3})
    mt=h.parts['body'].data.materials[0]; t=mt.node_tree; n,L=t.nodes,t.links; p=n['Principled BSDF']; old=p.inputs['Base Color'].links[0].from_socket
    if 'rest' not in h.parts['body'].data.attributes: FO.attrs(h.parts['body'])
    a=attr(t); q=n.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'],q.inputs[0])
    def op(o,a_,b):
        x=n.new('ShaderNodeMath'); x.operation=o
        for j,y in enumerate((a_,b)):
            if isinstance(y,bpy.types.NodeSocket): L.new(y,x.inputs[j])
            else: x.inputs[j].default_value=y
        return x.outputs[0]
    dz=op('ABSOLUTE',op('SUBTRACT',q.outputs[2],h.eye.z+.002),0); f=op('LESS_THAN',dz,.021); f=op('MULTIPLY',f,op('LESS_THAN',q.outputs[1],h.eye.y+.13)); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0]); L.new(old,x.inputs[6]); x.inputs[7].default_value=(.008,.008,.010,1); L.new(x.outputs[2],p.inputs['Base Color'])
    b=beanie(); b.scale=(1.,1.06,1.); b.matrix_world=Tr((0,h.sk['y']+.004,h.sk['top']-.070))@Rot(-.22,4,'X')@Matrix.Diagonal((.94,1.05,.92,1.)); bpy.context.view_layer.update(); h.rigid('Head',[b],'beanie'); return h
def sack(words=('NOT','MINE'),fat=1.):
    m=FD.noisy('Sack',[(.3,(.30,.21,.11)),(.7,(.46,.34,.19))],30,.95,.5,.004,4); o=lathe([(0,-.62),(.10,-.615),(.20,-.56),(.245,-.44),(.225,-.30),(.13,-.16),(.045,-.075),(.040,-.045),(.075,.0),(.095,.03),(.088,.032),(.03,-.02)],m,36,cap=False)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); k=1+.07*sin(a*3+v.co.z*7)+.04*sin(a*7-v.co.z*13); v.co.x*=k*fat; v.co.y*=k*.86*fat
    r=M_('SackRope',(.50,.36,.16),.8); L=[o,tube([(.047*cos(a),.045*sin(a),-.062+.004*sin(a*2)) for a in np.linspace(0,2*pi,20)],.009,r,8)]
    for i,w in enumerate(words): L.append(SP.text(w,(0,-.236*fat,-.375-.105*i),.105,M_('SackInk',(.02,.015,.012),.8),(90,0,0),.001,'ExtraBold'))
    return O.group(L,'sack')
# ------------------------------------------------ the bullet tree has a face
def visage(at,R,yaw,fr,T,key,vo,d):
    """d: look (degrees left/right, a function of time), brow, blinks, gape. Speaks the lines that begin with t"""
    import lips
    e=link(bpy.data.objects.new('visage',None)); e.location=at; e.rotation_euler=(0,0,math.radians(yaw)); bk=RT.earthy('BarkFace',(.075,.050,.034),(.26,.185,.125),16.,.8,.02,.85,(1,1,.4)); dk=M_('Hollow',(.006,.004,.003),.95); wh=M_('TreeEye',(.78,.70,.50),.25,Coat_Weight=.8); ir=M_('TreeIris',(.62,.30,.04),.2,Coat_Weight=1.); pu=M_('TreePupil',(.004,.003,.003),.1,Coat_Weight=1.); P=[]
    def add(o,p=e): o.parent=p; return o
    def emp(p,par=e): o=link(bpy.data.objects.new('hinge',None)); o.location=p; o.parent=par; return o
    for s in(-1,1):
        c=V((s*.125*R/.33,-R*.86,.13)); r=.076
        add(prim('sph',(0,0,0),(r*1.18,r*.6,r*1.12),dk,bevel=0)).location=c+V((0,.035,0)); ball=emp(c); b=add(prim('sph',(0,0,0),(r*.86,)*3,wh,bevel=0),ball); b.location=(0,0,0)
        a=add(prim('sph',(0,0,0),(.036,.014,.036),ir,bevel=0),ball); a.location=(0,-r*.80,0); a=add(prim('sph',(0,0,0),(.019,.010,.019),pu,bevel=0),ball); a.location=(0,-r*.92,0)
        lid=emp(c); n=24; v=[(r*.97*cos(q)*cos(w),r*.97*sin(q)*cos(w) if 0 else -r*.97*cos(w)*sin(q),r*.97*sin(w)) for w in np.linspace(0,pi/2,9) for q in np.linspace(-.25,pi+.25,n)]; o=mesh('lid',v,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(8) for j in range(n-1)],bk); o.modifiers.new('t','SOLIDIFY').thickness=.008; add(o,lid)
        ring=tube([(r*1.13*cos(q),-.012*sin(q*3)-.01,r*1.08*sin(q)) for q in np.linspace(0,2*pi,30)],[.020+.006*sin(q*4+s) for q in np.linspace(0,2*pi,30)],bk,10); ring.location=c+V((0,-.008,0)); add(ring)
        bag=tube([(x*r*1.1,-.02-.012*(1-x*x),-r*1.35-.018*(1-x*x)) for x in np.linspace(-1,1,12)],[.010*(1-x*x)+.004 for x in np.linspace(-1,1,12)],bk,8); bag.location=c; add(bag)
        br=emp(c+V((0,-.035,r*1.55))); o=tube([(s*x*.115,-.012*(1-x*x),.018*(1-x*x)) for x in np.linspace(-1,1,14)],[.030*(1-.55*abs(x)) for x in np.linspace(-1,1,14)],bk,10); add(o,br); [add(tube([(s*x*.115,0,.01),(s*(x*.115+.03),-.03,.045+.02*sin(x*9))],[.010,.003],bk,6),br) for x in(-.7,-.25,.2,.65)]
        P.append((s,ball,lid,br))
    add(tube([(0,-R*.90,.075),(.012,-R-.075,.015),(.02,-R-.125,-.030)],[.052,.050,.026],bk,14)); add(prim('sph',(0,0,0),(.040,.036,.036),bk,bevel=0)).location=(.02,-R-.118,-.030)
    mz=-.165; mo=emp((0,-R*.93,mz)); cav=add(prim('sph',(0,0,0),(.125,.05,1.),dk,bevel=0),mo)
    # lips: a ring that can open
    n=36; A=np.linspace(0,2*pi,n+1); up=tube([(.125*cos(q),-.030-.018*sin(q)**2,0) for q in np.linspace(0,pi,18)],[.016+.010*sin(q) for q in np.linspace(0,pi,18)],bk,10); lo=tube([(.125*cos(q),-.030-.030*sin(q)**2,0) for q in np.linspace(0,pi,18)],[.016+.014*sin(q) for q in np.linspace(0,pi,18)],bk,10); add(up,mo); add(lo,mo); c0=[v.co.copy() for v in up.data.vertices]; c1=[v.co.copy() for v in lo.data.vertices]
    for s in(-1,1): add(tube([(s*.10,-R*.93-.01,-.02),(s*.175,-R*.90,-.10),(s*.178,-R*.88,-.21)],[.006,.012,.005],bk,8))
    add(tube([(-.09,-R*.92,-.30),(0,-R*.99,-.325),(.09,-R*.92,-.30)],[.010,.026,.010],bk,10))
    bl=d.get('blinks',[1.1,3.6]); look=d.get('look',lambda t:(0,0)); brow=d.get('brow',lambda t:0.); gp=d.get('gape',lambda t:0.); lz=d.get('lid',lambda t:.28)
    class Face:
        def tick(s,t):
            v,loud=lips.mouth(vo,t,'t'); op=max(.10,min(1.,.95*v['aa']+.45*v['ee']+.60*v['oo']+.35*loud*(1-v['mm'])+gp(t)))*(1-.9*max(v['mm'],v['ff'])); wd=1+.16*v['ee']-.38*v['oo']; h=.012+.085*op; cav.scale=(.115*wd/.5 if 0 else wd,1.,h*1.0) ; 
            for me,c,sg in((up.data,c0,1),(lo.data,c1,-1)):
                for q,a in zip(me.vertices,c): x=a.x*wd; u=max(0,1-(a.x/.13)**2)**.5; q.co=(x,a.y,a.z+sg*(h*1.02*u)*(.55 if sg>0 else 1.35)-.012*(a.x/.125)**2)
                me.update()
            yw,pt=look(t); bk_=max([0]+[1-abs(t-b)/.10 for b in bl]); u=min(1.,max(lz(t),bk_*1.35))
            for sg,ball,lid,br in P: ball.rotation_euler=(math.radians(pt),0,math.radians(yw)); lid.rotation_euler=(math.radians(-62+84*u),0,0); b=brow(t); br.rotation_euler=(0,sg*(.30*b),0); br.location.z=.13+.076*1.55+.030*max(0,-b)+.012*loud-.012*max(0,b)-.02*bk_
            e.scale=(1.,1.,1+.012*loud); s.hr=0
    return Face()
# ------------------------------------------------ small things
def limp(A,k,fr,T,TICK):
    """one noodle, held like a weapon. droop(t): 0 straight .. 1 hanging"""
    a=A[k['by']]; sk=ME.Skin((1,26),.0065,spag.pasta(),8); tg=V(k['to'])
    class L:
        def tick(s,t):
            g=a.grip(k.get('hand','Right'),t); p=g.translation; d=(tg-p).normalized(); P=[]; q=p-d*.05; u=k['droop'](t); l=.44/25
            for i in range(26): w=i/25; e=(d*(1-u*min(1,1.6*w))+V((0,0,-1))*u*min(1,1.6*w)*1.6+V((.10*sin(t*11+w*5)*w*u,0,.05*sin(t*9+w*4)*w))).normalized(); P.append(tuple(q)); q=q+e*l
            sk.put([P])
    TICK.append(L())
def snatch(A,k,TICK):
    """the noodle in one man's hand goes into another man's mouth: lips meet the end at t0, the hand loses it at rel, gone at t1"""
    a,b=A[k['by']],A[k['eater']]; sk=ME.Skin((1,28),.0070,spag.pasta(),8); L0=k.get('L',.42)
    class N_:
        def tick(s,t):
            if t>=k['t1']: sk.put(None); return
            h=a.grip('Right',t).translation; m=b.mouth(t); d=m-h; free=h+d.normalized()*L0*.62+V((0,0,-.24+.02*sin(t*9))); e=free.lerp(m,smooth((t-k['t0']+.28)/.28)); u=max(0,(t-k['t0'])/(k['t1']-k['t0'])); L=L0*(1-u); q=h
            if t>k['rel']: w=(t-k['rel'])/(k['t1']-k['rel']); L=L0*(1-(k['rel']-k['t0'])/(k['t1']-k['t0']))*(1-w); q=m+(h-m).normalized()*L*.8+V((0,.06*sin(t*40),-.6*L*w))
            c=(e-q).length; sag=math.sqrt(max(0.,(L*L-c*c)*.375)); mid=(q+e)/2-V((0,0,2*sag)); P=[]
            for i in range(28): w=i/27; P.append(tuple(q*(1-w)**2+mid*2*w*(1-w)+e*w*w+V((0,.010*sin(w*12+t*30)*(u>0)*4*w*(1-w),0))))
            sk.put([P])
    TICK.append(N_())
def sweat(A,k,TICK):
    """beads that come out on his forehead at t0 and run down his face"""
    a=A[k['by']]; from character import to_blender
    P=np.array(to_blender(a.p.P)[:13380]); m=np.array(a.p.sk_mouth); r=random.Random(11); L=[]
    front=lambda x,z:(lambda c:V(c[c[:,1].argmin()]))(P[(abs(P[:,0]-x)<.007)&(abs(P[:,2]-z)<.007)])
    for i,(x,z,run) in enumerate(((-.046,.135,.050),(-.022,.150,.022),(.012,.142,.012),(.040,.128,.060),(-.058,.105,.055),(.057,.100,.04),(-.008,.125,.0),(.026,.156,.016))):
        W=[front(m[0]+x,m[2]+z-run*j/6) for j in range(7)]; o=link(bpy.data.objects.new('runner_sweat',FD.blob(i,1.,water(),squash=1.,sub=3,amp=.04))); L.append((o,W,k['t0']+r.uniform(0,1.),r.uniform(.0020,.0034)))
    class S_:
        def tick(s,t):
            for o,W,b,q in L: g=smooth((t-b)/.6); u=6*smooth((t-b-.7)/2.2); i=min(5,int(u)); o.hide_render=g<=0; o.location=a.point('Head',W[i].lerp(W[i+1],u-i),t); o.scale=(q*g,q*g,q*g*1.35)
    TICK.append(S_())
def noodlehand(A,fr,T,key):
    q=ME.Skin((1,40),.0060,spag.pasta(),8); u=np.linspace(0,1,40); q.put([np.stack([-.055+.11*u,.012*np.sin(u*9),.004+.004*np.abs(np.sin(u*6))],1)])
    for f in fr: g=A['s'].grip('Left',T(f)); d=-(g.to_3x3().col[1]); d.z=0; d.normalize(); sd=V((0,0,1)).cross(d); key(q.o,Tr(g.translation+d*.008-V((0,0,.010)))@Rot(.35+math.atan2(sd.y,sd.x),4,'Z'),f)
def dust(k,fr,T,TICK):
    """earth that comes off the ceiling at every thump: box (x0,x1,y0,y1,z)"""
    r=random.Random(k.get('seed',2)); x0,x1,y0,y1,z=k['box']; P=[]; fl=k.get('floor',0.); nb=int(8/BEAT)
    for i in range(k.get('n',70)): o=link(bpy.data.objects.new('runner_dust',FD.blob(i%8+20,r.uniform(.006,.026)*k.get('k',1.),RT.dirt(),squash=.8,sub=1,amp=.35))); P.append((o,(i%nb)*BEAT+r.uniform(0,.16),V((r.uniform(x0,x1),r.uniform(y0,y1),z)),V((r.gauss(0,.15),r.gauss(0,.15),0)),r.uniform(3,9)))
    class D:
        def tick(s,t):
            for o,b,p,v,w in P: u=t-b; q=p+v*max(0,u)-V((0,0,4.9*u*u)); o.hide_render=u<0 or q.z<fl; o.location=q; o.rotation_euler=(w*u,w*.7*u,0)
    TICK.append(D())
def label(at,turn,s=1.):
    """the care label that came with the tree"""
    w=M_('LabelWhite',(.86,.85,.80),.45); g=M_('LabelGreen',(.05,.26,.07),.5); k=M_('LabelInk',(.02,.025,.02),.6); r=M_('LabelRed',(.70,.02,.015),.5); L=[box((-.56,-.012,.70),(.56,.012,2.30),w,'label',.02),box((-.07,-.012,-.6),(.07,.012,.75),w,'stake',.01),box((-.56,-.016,2.02),(.56,-.011,2.28),g,'band',.0)]
    for t_,z,sz,m in(('BULLET TREE',2.150,.150,w),('LIGHT:  A LITTLE',1.83,.108,k),('WATER:  A LOT',1.62,.108,k),('NOISE:',1.37,.125,k),('NEVER',1.09,.300,r)): L.append(SP.text(t_,(0,-.020,z),sz,m,(90,0,0),.001,'ExtraBold' if m!=k else 'Bold'))
    M=Tr(at)@Rot(math.radians(turn),4,'Z')@Matrix.Scale(s,4); bpy.context.view_layer.update()
    for o in L: o.matrix_world=M@o.matrix_world
    return L
def drops(k,fr,T,TICK):
    """the last of the water, jumping out of the pot at each thump: c centre, r radius"""
    r=random.Random(5); w=water(); c=V(k['c']); P=[]
    for i in range(k.get('n',60)): a=r.uniform(0,6.28); q=k['r']*r.random()**.5; o=link(bpy.data.objects.new('runner_drop',FD.blob(i%6,1.,w,squash=1.,sub=2,amp=.12))); P.append((o,(i%12)*BEAT+r.uniform(0,.05),c+V((q*cos(a),q*sin(a),.02)),V((r.gauss(0,.5),r.gauss(0,.5),r.uniform(2.2,k.get('v',4.6)))),r.uniform(.018,.055)*k.get('k',1.)))
    class D:
        def tick(s,t):
            for o,b,p,v,z in P: u=t-b; q=p+v*max(0,u)-V((0,0,4.9*u*u)); o.hide_render=u<0 or q.z<c.z-.05; o.location=q; vz=v.z-9.8*u; o.scale=(z,z,z*(1+min(.8,abs(vz)*.12)))
    TICK.append(D())
def tear(A,k,fr,T,TICK):
    """slides out of his eye at t0, down, and lets go at t1"""
    a=A['s']; o=link(bpy.data.objects.new('runner_tear',FD.blob(1,1.,water(),squash=1.,sub=3,amp=.02))); hd=a.p.parts['head']; vs=np.array([q.co for q in hd.data.vertices])-np.array(a.p.eo); W=[]
    for x,z in k['path']:            # lies on his face, whatever his face is doing
        c=vs[(vs[:,0]<-.02)&(vs[:,0]>-.10)&(abs(vs[:,2]-z)<.008)&(vs[:,1]>-.17)]; d=c[:,0]*-.62-c[:,1]*.78; q=c[d.argmax()]; W.append(V((q[0]-.003,q[1]-.004,z)))
    print('tear',[tuple(round(q,3) for q in w) for w in W])
    class X:
        def tick(s,t):
            u=smooth((t-k['t0'])/(k['t1']-k['t0'])); g=smooth((t-k['t0']+.7)/.7); o.hide_render=g<=0
            M=ME.headm(a,min(t,k['t1'])); q=u*(len(W)-1); i=min(len(W)-2,int(q)); p=M@W[i].lerp(W[i+1],q-i); e=max(0,t-k['t1']); o.location=p-V((0,0,4.9*e*e)); r=.0085*g*k.get('k',1.); o.scale=(r,r,r*(1.35+.5*min(1,e*6)))
    TICK.append(X())
def splash(k,TICK):
    """a drop lands at t0 on a root; light runs away along it"""
    p=V(k['at']); t0=k['t0']; w=water(); r=random.Random(3); D=link(bpy.data.objects.new('runner_big',FD.blob(1,.020,w,squash=1.,sub=3,amp=.02))); B=[(link(bpy.data.objects.new('runner_bit',FD.blob(i%5,r.uniform(.0025,.0065),w,squash=1.,sub=2,amp=.05))),V((r.gauss(0,.35),r.gauss(0,.35),r.uniform(.6,1.5)))) for i in range(26)]; L=N.point(p+V((0,-.05,.10)),0,(1.,.72,.25),.05); m=k.get('mat')
    class X:
        def tick(s,t):
            u=t-t0; D.hide_render=u>=0; D.location=p+V((0,0,.02-4.9*u*u*(1 if u<0 else 0)+0)) if 0 else p+V((0,0,.02+2.6*max(0,-u))); D.scale=(1,1,1.4)
            for o,v in B: q=p+v*max(0,u)-V((0,0,4.9*u*u)); o.hide_render=u<0 or q.z<p.z-.05; o.location=q
            g=smooth((u-.18)/.35)*(.75+.25*sin(t*9)) if u>0 else 0; L.data.energy=5*g
            if m: ME.glow(bpy.data.materials[m],1.6*g) if 0 else [setattr(bpy.data.materials[m].node_tree.nodes['Principled BSDF'].inputs[n],'default_value',x) for n,x in(('Emission Strength',1.5*g),('Emission Color',(1.,.55,.10,1)))]
    TICK.append(X())
def plop(A,k,fr,T,key,hide):
    """what comes out of the barrel when the bullet is a raisin"""
    a=A['s']; o=link(bpy.data.objects.new('held',RT.bullet(False))); t0=k['t0']; M0=S.gun_matrix(a,t0); d=(M0.to_3x3()@V((0,-1,0))); z=k.get('floor',0)
    for f in fr:
        t=T(f); hide(o,t>=t0,f); u=t-t0; M=S.gun_matrix(a,t); mz=M@S.MUZZLE
        if u<k.get('stick',.5): q=mz+d*(.035*smooth(u/.25)-.02); R=(M.to_3x3().to_4x4())@Rot(-pi/2,4,'X')
        else: e=u-k.get('stick',.5); q=M0@S.MUZZLE+d*(.015+.35*e)-V((0,0,4.9*e*e)); q.z=max(q.z,z); R=(M0.to_3x3().to_4x4())@Rot(-pi/2+7*min(e,.8),4,'X')
        key(o,Tr(q)@R,f,k.get('L',.085))
# ------------------------------------------------ the city, the morning after
def city(shot,W,fr,T,TICK,key,hide):
    """seen from the hill. Everything that can burn does"""
    RT.sky((.55,.16,.05),(.020,.014,.030),1.,.30); RT.sun((-.3,.9,.35),.7,(1.,.55,.30)); RT.ground(False,(0,-6),60,130,5200,.20,False,6.); r=random.Random(12); B=[M_('CityA',(.012,.012,.020),.8),M_('CityB',(.020,.016,.022),.8),M_('CityC',(.030,.020,.020),.8)]; wl=RT.emitter('CityWin',(1.,.55,.16),2.2); it=[];wi=[];X=[]; y0=W.get('y',62); gz0=-6.
    for i in range(74):
        x=r.uniform(-52,52); y=y0+r.uniform(-9,26); w=r.uniform(2.2,5.4); h=r.uniform(5,14)+9*math.exp(-(x/17)**2)*r.random(); it.append(((x-w/2,y,gz0),(x+w/2,y+w,gz0+h),i%3)); X.append((x,y,gz0+h,w))
        for a in range(int(w/.62)):
            for b in range(int(h/.95)):
                if r.random()<.17: u=x-w/2+.24+a*.62; z=gz0+.5+b*.95; wi.append(((u,y-.03,z),(u+.30,y-.01,z+.46),0))
        if r.random()<.35: it.append(((x-.05,y+1,gz0+h),(x+.05,y+1.1,gz0+h+r.uniform(1,3)),0))
    boxes(it,B,'city'); boxes(wi,[wl],'citywin'); FL=[]; core=RT.emitter('FireCore',(1.,.36,.030),1.9); skin=RT.emitter('FireSkin',(1.,.075,.004),1.05)
    def tongue(m,s): 
        n=10; pr=[(s*sin(pi*min(1,u*1.12+.08))**.8*(1-u)**.35*.42,u*s*1.9) for u in np.linspace(0,1,12)]; return lathe(pr,m,n,cap=False)
    S_=sorted(X,key=lambda q:q[1])
    for j,i in enumerate(r.sample(range(len(X)),24)):
        x,y,z,w=X[i]; s=r.uniform(1.8,4.2)
        for m,k,dy in((skin,1.,0.),(core,.56,-.35)):
            for q in(-1,0,1): o=tongue(m,s*k*(1 if q==0 else .66)); o.location=(x+q*w*.27,y+dy,z-.3); FL.append((o,j*1.7+q*2.1,V(o.location)))
        G.area((x,y-6,z+3),(x,y+4,z-3),4,900,(1.,.36,.08))
    sm=M_('CitySmoke',(.055,.040,.042),1.); PF=[]
    for j in range(11):
        x,y,z,w=X[(j*7)%len(X)]
        for i in range(9): o=link(bpy.data.objects.new('runner_smk',FD.blob(j*9+i,1.,sm,squash=.9,sub=3,amp=.42))); PF.append((o,x,y+3,z,i/9,1.+.15*(j%3)))
    BM=[]        # searchlights and one part of town that is having a party
    for i,(x,c) in enumerate(((-13,(1.,.25,.9)),(-10,(.25,.5,1.)),(-7,(1.,.8,.2)),(-16,(.2,1.,.5)))):
        m=RT.emitter('Beam%d'%i,c,.30); t=m.node_tree; o_=t.nodes['Material Output'].inputs[0]; e=o_.links[0].from_socket; tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeAddShader'); t.links.new(tr.outputs[0],mx.inputs[0]); t.links.new(e,mx.inputs[1]); t.links.new(mx.outputs[0],o_); o=mesh('beam',[(-.15,0,0),(.15,0,0),(2.2,0,40),(-2.2,0,40)],[(0,1,2,3)],m,False); o.location=(x,y0-10,gz0+3); BM.append((o,i,[q for q in t.nodes if q.type=='EMISSION'][0]))
    bo=W.get('boom'); FB=None
    if bo is not None:
        fb=RT.emitter('FireBall',(1,1,1),1.5); t=fb.node_tree; n,L=t.nodes,t.links; g=n.new('ShaderNodeNewGeometry'); z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=.55; z.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],z.inputs[0]); rr=n.new('ShaderNodeValToRGB'); L.new(z.outputs[0],rr.inputs[0]); el=rr.color_ramp.elements; el[0].position=.36; el[0].color=(.05,.004,.0,1); el[1].position=.66; el[1].color=(1.6,.75,.10,1); q=el.new(.47); q.color=(.9,.07,.004,1); q=el.new(.55); q.color=(1.3,.28,.02,1); L.new(rr.outputs[0],[x for x in n if x.type=='EMISSION'][0].inputs[0])
        FB=[link(bpy.data.objects.new('runner_fb',FD.blob(i+3,1.,[fb,fb,sm][i%3],squash=1.,sub=4,amp=.35))) for i in range(24)]; BL=N.point((8,y0-16,4),0,(1.,.5,.15),2.)
    class City:
        def tick(s,t):
            for o,p,l in FL: k=.80+.22*sin(t*7+p)+.12*sin(t*17+p*2); o.scale=(1+.10*sin(t*11+p),1,k); o.rotation_euler=(0,.16*sin(t*5+p),0)
            for o,x,y,z,u,k in PF: v=(u+t*.045)%1; o.location=(x+9*v*v+.6*sin(v*9),y,z+1.5+24*v); q=(1.2+4.2*v)*k; o.scale=(q,q,q)
            for o,i,e in BM: o.rotation_euler=(0,.55*sin(t*(1.1+.2*i)+i*1.7),0); e.inputs[1].default_value=.35*(((t*3.05+i*.25)%1)<.55)+.05
            if FB:
                u=t-bo; BL.data.energy=60000*math.exp(-max(0,u)*4)*(u>0)
                for i,o in enumerate(FB): a=i*2.4; g=smooth(u/.35); R=(1.6+5.5*g)*(1 if i%3<2 else 1.3); o.hide_render=u<0 or (i%3<2 and u>.75+.01*i) or (i%3==2 and u<.12); o.location=(8+4.6*g*cos(a)*(.4+.6*((i*7)%5)/5),y0-12,4+4.6*g*sin(a)+(3.*max(0,u) if i%3==2 else 1.2*g)); o.scale=(R*(.62 if i%3<2 else .34),)*3
    TICK.append(City()); RT.fog(['CityA','CityB','CityC'],(.23,.070,.030),56,100,.72); RT.fog(['Turf','Grass'],(.10,.035,.02),16,50,.8); return {}
RT.PLACES['city']=city
# ------------------------------------------------ everything a shot can ask for
def extras(shot,A,fr,T,TICK,key,hide,THING):
    vo=shot.get('vo',[])
    if 'visage' in shot: d=shot['visage']; TICK.append(visage(d.get('at',(.03,-.0,1.10+1.80)),d.get('R',.33),d.get('yaw',-28),fr,T,key,vo,d))
    for k in shot.get('sack',[]):
        o=sack(k.get('words',('NOT','MINE')),k.get('fat',1.)); a=A[k['by']]
        for f in fr: t=T(f); g=a.grip(k.get('hand','Right'),t).translation; to=k.get('to'); g=g.lerp(A[to[0]].grip(to[1],t).translation,min(1,max(0,(t-to[2])/.10+.5))) if to else g; key(o,Tr(g+V(k.get('off',(0,0,-.02))))@Rot(math.radians(k.get('yaw',0)),4,'Z')@Rot(.10*sin(t*k.get('hz',2.2)),4,'Y')@Rot(k.get('rx',0.),4,'X'),f,k.get('s',1.))
    if 'sweat' in shot: sweat(A,shot['sweat'],TICK)
    if 'snatch' in shot: snatch(A,shot['snatch'],TICK)
    if 'limp' in shot: limp(A,shot['limp'],fr,T,TICK)
    if 'noodlehand' in shot: noodlehand(A,fr,T,key)
    if 'dust' in shot: dust(shot['dust'],fr,T,TICK)
    if 'label' in shot: label(*shot['label'])
    if 'drops' in shot: drops(shot['drops'],fr,T,TICK)
    if 'tear' in shot: tear(A,shot['tear'],fr,T,TICK)
    if 'splash' in shot: splash(shot['splash'],TICK)
    if 'puddle' in shot:          # what is left at the bottom of the pot
        x,y,z,rr=shot['puddle']; m=M_('Puddle',(.030,.075,.10),.05,Coat_Weight=.6); o=mesh('puddle',[(0,0,0)]+[(rr*(1+.10*sin(3*a)+.05*sin(7*a))*cos(a),rr*(1+.10*sin(3*a)+.05*sin(7*a))*sin(a),0) for a in np.linspace(0,2*pi,49)[:-1]],[(0,1+i,1+(i+1)%48) for i in range(48)],m,False); o.location=(x,y,z)
    if 'plop' in shot: plop(A,shot['plop'],fr,T,key,hide)
ANIM=('visage','snatch','sweat','limp','dust','drops','tear','splash','plop')
