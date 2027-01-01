"""cover_panels.py : the figures of the Volume 3 cover, each cut out on nothing. panels.py of chapter 15's workspace executes this file at its end, before PANELS= (README.md here has the steps).
c3_s: Shrimp Detective in his apron, a spray bottle up beside his face as he holds his gun on Volume 1.  c3_f Mr. Finley, c3_e Dry Eye Eel, c3_l Lime, c3_d Dart, c3_c the little crab, c3_h his hat: what hangs on the line.
c3_w: Salandra, who looks over the top of her list on the back.  c3_v: what is left of the vase."""
import film as _F,house as HO,bpy,base
from mathutils import Vector as V,Matrix
_make=_F.Set.make
def make(s,who):
    if who=='salandra': import opinion; return opinion.salandra()
    if who=='husband': import shrimp; return HO.apron(shrimp.shrimp(hat=False))
    return _make(s,who)
_F.Set.make=make
CU=HO.cube
def spray(M,k=1.,label=('EVIDENCE','REMOVER')):
    """a spray bottle with a pistol grip. M: the fist round its neck, thumb up (Z), fingers forward (-Y)"""
    n=set(bpy.data.objects); g=PK_.root('spray',M@Matrix.Scale(k,4))
    PK_.shell([(.050,.036,-.262,.012),(.056,.042,-.250,.012),(.056,.042,-.120,.012),(.050,.038,-.085,.012),(.026,.023,-.066,.006),(.0115,.0115,-.040,0),(.0115,.0115,.022,0)],'HsTrim','spbody',g,e=2.6,thick=.0)
    PK_.shell([(.0575,.0435,-.232,.012),(.0575,.0435,-.132,.012)],'PkPaper','splabel',g,e=2.6,thick=.0,cap=False)
    for z in(-.236,-.128): PK_.shell([(.0580,.0440,z-.005,.012),(.0580,.0440,z+.005,.012)],'PkR','spband',g,e=2.6,thick=.0,cap=False)
    base.lathe([(.0,.020),(.022,.020),(.0235,.024),(.0235,.046),(.020,.050),(0,.050)],PK_.m('PkR'),30,'spcollar',g,False)
    def prof(Q,w,mt,name):
        P=[(s*w,y,z) for s in(-1,1) for y,z in Q]; q=len(Q); F=[tuple(range(q)),tuple(range(2*q-1,q-1,-1))]+[(i,i+q,(i+1)%q+q,(i+1)%q) for i in range(q)]; o=base.mesh(name,P,F,PK_.m(mt),False,g); b=o.modifiers.new('b','BEVEL'); b.width=.003; b.segments=2; return o
    prof([(.046,.062),(.052,.088),(.030,.104),(-.050,.108),(-.078,.104),(-.078,.076),(-.030,.070),(-.016,.046),(.022,.046)],.0165,'PkK','sphead')
    CU((0,-.088,.090),(.026,.022,.026),'PkR','spnozzle',g,bevel=.004)
    prof([(-.034,.072),(-.050,.072),(-.062,.040),(-.060,.006),(-.050,.004),(-.050,.036),(-.040,.056)],.0085,'PkR','sptrigger')
    return [o for o in bpy.data.objects if o not in n]
def husband(R=None,L=None,turn=Rz(-62)@Rx(-10),yaw=8,face='stern',k=1.6,look=(-.25,-7,1.45),lean=(6,0),dust=0):
    def g(S):
        S.fires=[]; S.stand('s','husband',(0,0),yaw,look=look,face=E(face),R=R,L=L,tail=False,lean=lean); spray(Tr(S.A['s'].grip('Right',0).translation)@turn@Tr((0,0,.012)),k)
        if dust: HO.duster(Tr(S.A['s'].grip('Left',0).translation)@Ry(12),.9)
    return g
UPR=H((.36,.30,.16),(.1,.35,1),(-1,-.5,0),66,(.9,-.1,-.6)); ONHIP=H((.25,.03,-.40),(-.8,.4,-.6),(-.5,-.2,1),30,(1,-.3,0))
def feet(bpy,R):
    """the outer licks of a fire end in a straight cut: a round foot for each"""
    import subway as T; cam=R.sc.camera; q=cam.matrix_world.to_quaternion(); X,Y,Z=q@V((1,0,0)),q@V((0,1,0)),q@V((0,0,1))
    for at,size,wind,n,seed in R.S.fires:
        for mt,k,dep in(('FlR',1.,size*1.05),('FlW',.66,size*.95)):
            for u,w in((-.44,.33),(.47,.33),(-.86,.27),(.88,.27)):
                o=V(at)-Z*dep+X*u*size*k*.80-Y*size*k*.30*abs(u); r=w*size*k*1.28*.88; d=(Y+X*u*.26).normalized(); x=Y.cross(Z); base.mesh('fire_foot',[tuple(o+(d.cross(Z)*math.cos(a)+d*math.sin(a)*1.25)*r) for a in[2*math.pi*i/40 for i in range(40)]],[tuple(range(40))],T.m(mt),False)
def hang(k,who,yaw=0,look=(0,-8,1.5),R=None,L=None,face={},head=(0,0,0),lean=(4,0,0),spine=4):
    """pegged by the shoulders: the legs dangle with the toes down"""
    def g(S):
        import rider as RD
        S.fires=[]; h=S.whole(who); M=Rz(yaw); f=dict(Right=((-.085,-.02,.16),44,6),Left=((.10,.06,.23),54,8)); d=dict(M=M,hips=(0,0,1.02),pelvis=lean,spine=spine,feet=f,knee=.10,head=head,curl=(22,22),look=(V(look),1.))
        a=RD.Rider(h,lambda t:d); d['hands']=_F.Lazy(lambda:S.arms(a,R,L)); a.turn=0; a.d=dict(yaw=yaw,at=(0,0)); S.put(k,h,a,face); G,P=a.solve(0); W_=a.world(0)
        for q,n in(('Left','pegl'),('Right','pegr')): S.PT[n]=tuple(W_@P[q+'Arm'])
    return g
CROSS=dict(R=H((-.03,.25,-.13),(-1,.12,.10),(0,-1,.1),16,(.8,-.1,-.9)),L=H((-.04,.21,-.07),(-1,.25,.06),(0,-1,.1),16,(.8,-.1,-.9))); DOWN=dict(R=H((.27,.05,-.46),(.10,.16,-1),(-1,.1,0),24),L=H((.27,.05,-.46),(.10,.16,-1),(-1,.1,0),24))
def guest_(k,f,pose,yaw,up=.18,fire=0.):
    def g(S):
        import town as T; S.fires=[]; a=T.guest(f,pose,Tr((0,0,up))@Rz(yaw)); S.A[k]=a; a.d['yaw']=yaw
        for m_ in {m_ for o in a.p.parts.values() for m_ in o.data.materials if m_}:
            if m_.name.split('.')[0]=='suit': m_.name='PkR_eelsuit'
        for i,n in enumerate(('pegl','pegr')): S.PT[n]=tuple(a.M@V(a.meta['peg'][i]))
        if fire: h=a.M@V(a.meta['head']); S.fires.append((h+V((0,0,.02)),fire,(.0,0,0),9,1)); T.cig(a.M@V(a.meta['lip']),a.M.to_3x3()@V(a.meta['lipd']),k=2.2)
        if pose=='show': T.bottle(Tr(T.w_(a,'grip')+V((0,-.012,.12)))@Rz(0)@Rx(180)@Rz(180),1.5,0)
    return g
def crabby(S):
    import town as T; S.fires=[]; S.A.update(d=T.crab('kid',(0,0),0,z=0,mouth=0,lid=.3,look=(0,-9,1.1)))
def hat_(q):
    def g(S): S.fires=[]; HO.fedora((0,0,1.5),q,1.)
    return g
def wife(S): S.fires=[]; S.stand('w','salandra',(0,0),0,look=(0,-8,1.38),face=E('calm'),R=REST,L=REST,tail=False)
def vase_(S): S.fires=[]; heap((0,0,0),.5,.40,560,0)(S); HO.flowers_on((0,-.04,.43),1.6)
def one(id,scene,w,h,cz,span,dist=9.,z=None,**k):
    """span: how many metres the picture is wide. Level camera at cz"""
    st=dict(sun=(-.35,-.9,.55),amb=.75); st.update(k.pop('set',{})); p(id,scene,(k.pop('x',0),-dist,z or cz),(0,0,cz),36*dist/span,set=st,**k); P[id].update(box=(0,0),res=(w,h),sky=0.,fig=14,solid=1,rhi=k.get('rhi',9.),town=1)
EEL=dict(eelwhite=0.,eeliris=.34,eelpupil=1.,dryfin=.50,flake=0.,gum=.34,tooth=0.,lid=.34)
SL=dict(sun=(-.55,-.75,.65),amb=.55)
one('c3_s',husband(UPR,H((.31,.10,-.26),(-.9,.5,-.2),(-.4,-.3,1),40,(1,.2,.1))),2400,3000,1.28,1.25,2.0,z=1.42,set=SL,rhi=2.6)
one('c3_f',guest_('f','finhang','cross',16,fire=.34),1700,2900,1.35,1.60,fn=feet)
one('c3_e',guest_('e','eelhang','cross',-14),1400,2600,1.15,1.25,flat=EEL)
one('c3_l',hang('k','deal',-14,(-1.5,-8,1.5),face={},**CROSS),1400,2400,1.02,1.25)
def strut(S):
    S.fires=[]; S.stand('s','husband',(0,0),62,look=(4,-3,1.5),face=E('stern'),R=H((.30,.46,-.10),(0,.9,.5),(-1,0,0),58,(.9,-.1,-.6)),L=REST,tail=True,clip='09_01',t0=.62); HO.duster(Tr(S.A['s'].grip('Right',0).translation)@Ry(38),.8)
one('c3_p',strut,1300,1900,1.0,1.43)
one('c3_c',crabby,1600,1200,.45,1.9)
one('c3_h',hat_((62,0,-30)),900,800,1.5,.60)
one('c3_w',wife,1500,1700,1.52,.95,4.,rhi=2.6)
one('c3_v',vase_,1400,1000,.30,1.35,5.,z=.75,tone={})
