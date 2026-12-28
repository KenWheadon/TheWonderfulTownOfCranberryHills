# ================= scene 3, the queue
# front of the queue -> tail, world floor points (z on the stairs and the gallery)
def ring(cx,cy,r0,r1,a0,n,k=10):
    m=int(abs(n)*k);return [(cx+(r0+(r1-r0)*i/m)*math.cos(a0+2*math.pi*n*i/m),cy+(r0+(r1-r0)*i/m)*math.sin(a0+2*math.pi*n*i/m)) for i in range(m+1)]
FERN=(4.5,-2.)
def ell(rx0,rx1,ry0,ry1,a0,n,k=10):
    m=int(abs(n)*k);return [(4.5+(rx0+(rx1-rx0)*i/m)*math.cos(a0+2*math.pi*n*i/m),-2+(ry0+(ry1-ry0)*i/m)*math.sin(a0+2*math.pi*n*i/m)) for i in range(m+1)]
_sl=lambda y:.17+(y+4.5)*.5614
def lane(x):return [(x,-4.9,0),(x,-4.45,.19),(x,-3.2,_sl(-3.2)),(x,-1.8,_sl(-1.8)),(x,-.4,_sl(-.4)),(x,.75,_sl(.75)),(x,1.45,3.2)]
LONG=[(.02,6.7),(-.05,5.9),(-.1,4.6),(-.3,3.4),(-1.6,2.5),(-3.9,2.0),(-5.4,.6),(-4.9,-1.4),(-2.8,-2.3),(-.2,-1.9),(1.9,-.9),(3.6,1.0),(4.9,1.95),(6.2,2.06),(7.2,2.06),(7.55,2.31),(7.2,2.56),(6.2,2.56),(4.9,2.75),(3.7,2.55),(3.1,1.2),(3.3,-.6)]+ell(.95,.52,1.25,.60,math.pi*.93,2.32)+[(5.2,-3.1),(5.15,-4.2),(5.6,-5.25),(6.4,-5.45)]+lane(6.74)+[(6.72,2.6,3.2),(6.35,3.15,3.2),(5.98,2.6,3.2)]+lane(5.97)[::-1]+[(5.7,-5.9),(4.3,-6.2),(2.6,-5.4),(1.0,-4.7),(.3,-4.55)]
LONG3=[(*q,0) if len(q)==2 else q for q in LONG]
WALK=None
def walkway(side=.42):
    """Finley's way: along the body from the tail to the front, a step to one side of it"""
    P=np.array(LONG3[::-1],float);C,L=C2._spl(P,.05);d=np.gradient(C[:,:2],axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;C[:,0]+=d[:,1]*side;C[:,1]-=d[:,0]*side;return C,L
WC,WL=walkway()
def wat(s):
    i=max(0,min(len(WC)-2,s/WL*(len(WC)-1)));j=int(i);return Vector(WC[j]+(WC[j+1]-WC[j])*(i-j))
def wyaw(s):a=wat(s-.15);b=wat(s+.15);return math.degrees(math.atan2(b.y-a.y,b.x-a.x))+90

_last=[None]
def queue(t,static=True,**k):
    """the whole long man; body only recomputed when he moves"""
    if static and _last[0]=='q':SM.show(True);return
    SM.show(True);sman(0 if static else t,tail=LONG,length=QL,**k);_last[0]='q' if static else None
QL=C2._spl(LONG3,.02)[1]+1.9
def st3(fin=True,sm=True,**k):
    start(clk=False,sm=False,fin=fin,**k)
    if sm:queue(0)
KP=(-1.05,-5.45,180-14)      # where the kart is parked for the rest of the scene
KDR=C2._spl([(.15,-13.5,0),(.12,-10.5,0),(0,-8.6,0),(-.45,-7,0),(-1.05,-5.45,0)],.02)
def parked():KT.at(Matrix.Translation((KP[0],KP[1],0))@Matrix.Rotation(math.radians(KP[2]),4,'Z'),0,0)
def s_kart(t):
    st3(sm=False);u=min(1,t/4.6);e=1-(1-u)**1.8;C,L=KDR;q=e*(len(C)-3)+1;k=int(q);p=C[k]+(C[min(k+1,len(C)-1)]-C[k])*(q-k);d=C[min(k+12,len(C)-1)]-C[max(0,k-12)];yaw=math.degrees(math.atan2(d[1],d[0]))+90;BR.doors(1-ss(5.0,6.8,t))
    drive(t,p[0],p[1],yaw,L*e,steer=8*ss(.3,.6,u)*(1-ss(.8,1,u)),look=(26*ss(5.0,5.7,t),2),jig=1-ss(3.9,4.6,t));cam((-1.35+.10*t*.5,-2.0-.05*t,1.30),(-1.0,-6.6,1.22),27,focus=(-1.4,-5.8,1.1),fs=5.6,t=t)
def s_nosm(t):
    st3(sm=False);drive(t,*KP,5.3,look=(34-40*ss(1.4,1.9,t),-6));cam((-1.80+.02*t,-3.75,1.36),(-1.55,-5.9,1.10),31,focus=(-1.6,-5.9,1.3),fs=7,t=t)
# --- the notary's door
HNG=Vector((-6.565,-8.2,0))
def knob(k):   # knob on his side of the door, and the way it points
    R_=Matrix.Rotation(math.radians(100*k),3,'Z');return HNG+R_@Vector((.865,-.078,1.045)),R_@Vector((0,-1,0))
def notary(t,k,say=None,off=0,lk=None,face={}):
    """he stands in the doorway facing the hall, left hand on the inside knob, and moves with the door"""
    N=NTR;p,n=knob(k);u=min(1,k/.62);N.put(-6.08+.06*u,-8.68+.80*u,180-4*u,lean=3+3*u);w=N.arm.matrix_world
    N.hand('r',w@Vector((-.30,-.05,N.pz-.03)),d=(0,0,-1),curl=20);N.hold('l',p+n*.018,d=(-n*.8+Vector((-.25,.55,-.12))),curl=36,thumb=20,pole=(1,.5,-.8));N.noodle(0)
    N.look_at(lk if lk is not None else p)
    N.apply(mix(talkface(say,t,off,2.2),face))
def dooring(t,seq):
    """seq: (start, end, from, to)"""
    k=seq[0][2]
    for a,b,u,v in seq:
        if t>=a:k=u+(v-u)*ss(a,b,t)
    return k
def s_door(t):
    st3(False,False,key=3);k=dooring(t,[(.6,1.7,0,.62),(2.5,3.5,.62,0)]);BR.ndoor(k);NTR.show(True);notary(t,k,face=dict(browInnerUp=.35,mouthSmile=.10*ss(1.7,2.2,t)));cam((-3.75-.03*t,-4.75,1.55),(-5.80,-8.0,1.18),33,focus=(-5.9,-8.0,1.4),fs=5,t=t)
def s_hand(t):
    st3(False,False,key=3);k=dooring(t,[(.5,1.7,.22,.62)]);BR.ndoor(k);NTR.show(True);notary(t,k);p,_=knob(k);cam((-5.05,-7.0,1.30),p+Vector((.02,0,.02)),58,focus=p,fs=4,t=t)
def s_yes(t):
    st3(False,False,key=3);k=.62;BR.ndoor(k);NTR.show(True);notary(t,k,'s3_01',.95,lk=knob(k)[0].lerp(Vector((-5.55,-6.6,1.50)),ss(.35,.85,t)),face=dict(browInnerUp=.4,eyeWide=.12,mouthSmile=.3*ss(.8,1.7,t)));cam((-5.25,-6.55-.02*t,1.56),(-6.02,-7.95,1.50),42,focus=(-5.9,-8.2,1.6),fs=3.2,t=t)
def s_plate(t):
    st3(False,False,key=3);BR.ndoor(0);cam((-4.30-.03*t,-5.95,1.02),(-4.72,-6.72,.82),44,focus=(-4.72,-6.70,.81),fs=4,t=t)
# --- the ticket machine. TKS: slot, TKN: unit vector out of its face
TKS=Vector((2.2,-7.135,1.05));TKN=Vector((0,-1,0));DD=lambda x,y,z:Vector((TKS.x-x,TKS.y-y,z))      # machine frame: x to its left, y out of its face
TX_,TY_=TKS.x+.12,TKS.y-.62      # he stands in front of it
def facing(p,n=(0,-1,0)):   # ticket hanging at p, face along n
    n=Vector(n).normalized();y=-n;x=y.cross(Vector((0,0,1)));return Matrix.Translation(p)@Matrix((x,y,Vector((0,0,1)))).transposed().to_4x4()
def paperfire(p,s=1,w=.030):
    if p is not None and s>0:fx('pfire',p,s,w=w)
def tkcam(t):cam(DD(1.05-.03*t,1.05,1.50),DD(-.05,.50,1.40),37,focus=DD(0,.5,1.45),fs=3.5,t=t)
def takeone(t,i=0,t0=.25,quick=0):
    """reach for the slot, pull a number, bring it to his face; it burns up; he looks at his fingers"""
    st3(sm=False);a=ss(t0,t0+.45,t);b=ss(t0+.65,t0+1.25,t);slot=TKS+TKN*.05;up=(DD(.10,.36,1.40));br=max(0,min(1,(t-t0-1.35)/(.75-.3*quick)));P=[None]
    rest=(DD(.20,.45,1.0));p=rest.lerp(slot,a).lerp(up,b);p.z+=.05*math.sin(math.pi*b)
    def pre():
        FN.hand('l',FN.arm.matrix_world@Vector((.31,-.03,FN.pz-.04)),d=(0,0,-1));P[0]=FN.hold('r',p,d=(.35*b,1-.4*b,.15+.4*b),curl=32,thumb=20,pole=(1,-.5,-.7))
    finley(t,TX_,TY_,180,look=(-10*b,12+8*b),arms=False,pre=pre)
    if t>t0+.45:
        q=TK.single(facing(P[0]+Vector((0,0,.012)),(-.75*b,-.9,0)),br,i)
        if 0<br<.97:paperfire(q,min(1,br*4)*1.1)
def s_tk1(t):takeone(t,0,.45);tkcam(t)
def s_tk2(t):takeone(t,1,.10,1);tkcam(t)
def s_tk40(t):
    """hand over hand: forty of them. He lets it hang, counts, and the lot goes up"""
    st3(sm=False);w=min(1,t/2.3);k=ss(2.3,2.9,t);n=int(6+34*w);P={};ph=t*2*math.pi*1.7*(t<2.3);bl=max(0,min(1,(t-3.35)/.45));sl=TKS+TKN*.04
    def pre():
        for s,g in(('r',-1),('l',1)):
            c=.5+.5*math.sin(ph*(1)+(0 if g<0 else math.pi));a=TKS+TKN*(.10+.26*c)+Vector((-.05*g,0,.10*c+.02));h=(DD(-.12-.21*g*-1*-1,.30,1.44+.02*g));P[s]=FN.hold(s,a.lerp(h,k),d=(.1*g,1,.15+.3*k),curl=34,thumb=20,pole=(-g,-.5,-.7))
    finley(t,TX_,TY_,180,look=(0,16+4*k),arms=False,pre=pre)
    L_,R2=P['l'],P['r']
    if k<.02:pts=[sl,L_ if L_.y>R2.y else R2,R2 if L_.y>R2.y else L_,DD(-.05,.42,1.0),DD(.1,.36,.5),DD(-.1,.40,.12)]
    else:pts=[L_+Vector((0,-.01,.03)),L_+Vector((0,-.02,-.35)),(L_+R2)/2+Vector((0,-.03,-.62)),R2+Vector((0,-.02,-.35)),R2+Vector((0,-.01,.02)),R2+Vector((.05,.05,-.40)),R2+Vector((.02,.03,-.95)),R2+Vector((-.1,-.03,-1.30))]
    if bl<1:
        TK.strip([tuple(q) for q in pts],40,bl)
        if bl>0:
            C,_=C2._spl([tuple(q) for q in pts],.02)
            for u in(bl,min(1,bl+.15),min(1,bl+.3)):fx('pfire',Vector(C[int(u*(len(C)-1))]),1.6,w=.10)
    cam(DD(1.15-.02*t,1.50,1.42),DD(-.08,.45,1.27),30,focus=DD(0,.45,1.4),fs=4.5,t=t)
def s_serv(t):st3(False,False);SV=Vector((2.14,8.93,2.36));cam(SV+Vector((-.75+.03*t,-2.6,-.75)),SV+Vector((-.1,0,.02)),50,focus=SV,fs=4,t=t)
# --- along the queue
def side(p,q,d):v=Vector((q.x-p.x,q.y-p.y,0)).normalized();return Vector((v.y,-v.x,0))*d
def s_tail(t):
    st3();w=2.0*min(1,t/2.1);finley(t,-2.35+w,-4.55,90,walk=w/.72*math.pi if t<2.1 else None,look=(16*ss(2.2,2.7,t),6+20*ss(2.0,2.5,t)*(1-ss(3.0,3.4,t))));cam((1.35-.04*t,-8.1,1.40),(.45,-4.55,.93),27,focus=(.0,-4.6,1.1),fs=5.6,t=t)
def s_stair(t):
    st3();y=-3.5+2.6*t/3.6;z=max(0,_sl(y)-.08);finley(t,6.34,y,180,walk=t*2*math.pi*.95,z=z,look=(4,12),lean=7);cam((5.72,3.3+.05*t,4.95),(6.30,-1.2,2.55),33,focus=(6.34,-3.0,2.0),fs=5.6,t=t)
def s_fern(t):
    a=math.pi*1.30-2*math.pi*t/4.4*1.25;f=lambda a:(4.42+(.92+.55*(1-ss(-.5,.3,math.cos(a))))*math.cos(a),-2+1.58*math.sin(a));x,y=f(a);x2,y2=f(a-.1);yaw=math.degrees(math.atan2(y2-y,x2-x))+90;st3();finley(t,x,y,yaw,walk=t*2*math.pi*1.05,look=(-12,16));cam((1.05+.03*t,-3.5,1.72),(4.5,-1.95,1.0),30,focus=(3.6,-2.1,1.2),fs=6.3,t=t)
def s_ladies(t):
    st3();BR.ladies(1);w=2.0*min(1,t/2.1);x=7.55-w;finley(t,x,2.31,-90,walk=w/.72*math.pi if t<2.1 else None,look=(26*ss(2.3,2.7,t)-0,4+10*ss(.8,1.4,t)*(1-ss(2.0,2.5,t))));cam((2.7+.04*t,3.25,1.50),(6.8,2.25,1.45),31,focus=(5.7,2.3,1.5),fs=5.6,t=t)
def s_aware(t):
    st3();p=wat(FL);finley(t,p.x,p.y,wyaw(FL),look=(38*ss(.5,1.0,t)-72*ss(1.5,2.1,t),6));f=Vector((math.sin(math.radians(wyaw(FL))),-math.cos(math.radians(wyaw(FL))),0));r=Vector((-f.y,f.x,0));cam(p+f*1.35+r*.35+Vector((0,0,1.55)),p+Vector((0,0,1.55)),45,focus=p+f*.12+Vector((0,0,1.58)),fs=2.8,t=t)
FL=WL-8.5
def front(t,yaw,say=None,off=0,fy=6.15,**k):
    """Sewer Man at the head of his own queue, yaw 180 has turned right round to Finley"""
    SM.show(True);sman(t,yaw=yaw,arms=k.pop('arms','side'),say=say,off=off,tail=LONG,length=9,**k);_last[0]=None
FXX,FYY=.72,6.05
def s_turn(t):
    st3(sm=False);w=1.3*min(1,t/1.0);finley(t,FXX,FYY-1.3+w,180,walk=w/.72*math.pi if t<1.0 else None,look=(6,4+6*ss(1,1.4,t)));front(t,178*ss(1.5,2.7,t),look=(0,2));cam((-.12-.03*t,3.95,1.80),(.26,7.4,1.55),33,focus=(0,7.5,1.85),fs=4,t=t)
def s_l2(t):st3(sm=False);finley(t,FXX,FYY,180);front(t,172,'s3_02',.6,face=mix(STERN,dict(browInnerUp=.25)),look=(6,2));cam((.36-.02*t,6.42,1.74),(0,7.55,1.80),38,focus=(0,7.5,1.84),fs=2.6,t=t)
def s_l3(t):st3(sm=False);front(t,172);finley(t,FXX,FYY,170,look=(0,4),say='s3_03',off=.55);cam((.18+.02*t,7.18,1.66),(.68,6.1,1.60),46,focus=(.7,6.2,1.62),fs=2.6,t=t)
COUP=quad('coup',[(-.055,0,-.032),(.055,0,-.032),(.055,0,.032),(-.055,0,.032)],mat('coupm',signtex('coup3.png',1100,640,[(550,150,'COUPON',170,(150,28,18)),(550,340,'10% OFF',190,(28,28,30)),(550,520,'any one (1) form',74,(80,78,70))],bg=(238,214,150),edge=(150,28,18)),rough=.8))
COUP.pass_index=2
def s_l4(t):
    st3(sm=False);COUP.hide_render=False;finley(t,FXX,FYY,180);u=ss(.2,.8,t);P=[0]
    def hold(S):P[0]=S.hold('r',Vector((.17,7.17,1.18+.36*u)),d=(-.2,-.45,.85),curl=36,thumb=18,pole=(-1,.4,-.8))
    front(t,176,'s3_04',.75,hold=hold,face=STERN,look=(3,2));COUP.matrix_world=Matrix.Translation(P[0]+Vector((.0,-.012,.035)))@Matrix.Rotation(.12,4,'Y')@Matrix.Rotation(math.radians(8),4,'Z');cam((.32-.02*t,6.32,1.70),(.05,7.5,1.70),39,focus=(.05,7.4,1.75),fs=3.2,t=t)
def s_crane(t):
    st3();queue(t);parked();BR.roof(False);BR.ladies(1);u=ss(.5,5.8,t);finley(t,FXX,FYY,180,look=(0,2-14*ss(1.2,2.4,t)));a=Vector((1.3,3.9,1.9));b=Vector((-1.2,-8.7,8.6));c=a.lerp(b,u);c.z=a.z+(b.z-a.z)*ss(.2,5.2,t);g=Vector((.2,7.2,1.6)).lerp(Vector((.7,-.4,0)),u);cam(c,g,30-10.5*u,fs=8,t=t)
S3=[('kart',6.4,s_kart),('nosm',2.4,s_nosm),('door',4.0,s_door),('plate',1.6,s_plate),('hand',2.0,s_hand),('yes',2.2,s_yes),('tk1',3.3,s_tk1),('tk2',2.5,s_tk2),('tk40',4.6,s_tk40),('serv',2.2,s_serv),('tail',3.8,s_tail),('stair',3.6,s_stair),('fern',4.2,s_fern),('ladies',3.4,s_ladies),('aware',3.3,s_aware),('turn',3.9,s_turn),('l2',3.7,s_l2),('l3',2.5,s_l3),('l4',2.9,s_l4),('crane',7.5,s_crane)]
# in the turn shot the sun shaft bleached Finley's dark suit as he walked in, so the sun skips him there
def _nosun(fn):
    def g(t):
        fn(t);L=[o for o in bpy.data.objects if o.name.startswith('lsun')][0]
        if 'nofinsun' not in bpy.data.collections:
            c=bpy.data.collections.new('nofinsun')
            for o in bpy.data.objects:
                if o.type=='MESH' and o.pass_index==1:c.objects.link(o)
            for x in c.collection_objects:x.light_linking.link_state='EXCLUDE'
            print('NOSUN',len(c.objects),flush=True)
        L.light_linking.receiver_collection=bpy.data.collections['nofinsun']
    return g
S3=[(n,s,_nosun(f) if n=='turn' else f) for n,s,f in S3]
