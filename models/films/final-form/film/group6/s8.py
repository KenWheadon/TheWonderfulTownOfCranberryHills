from common import *
from bear import Tongs
import bear
S=c2.SewerMan(9.5);TG=Tongs();ST=strip();F9=Form9();CR=c2.Gnomes(40);G=c2.Gnome(2);SHOE=c2.sewer_shoe()
for o in TG.objs:o.pass_index=2
PI=math.pi;FX,FY=1.0,7.42
# a poster that gets shorter from the bottom, with a chewed edge
_n=25;_m=9;PQ=bpy.data.meshes.new('post');PQ.from_pydata([(0,0,0)]*(_n*_m),[],[(j*_n+i,j*_n+i+1,(j+1)*_n+i+1,(j+1)*_n+i) for j in range(_m-1) for i in range(_n-1)]);PQ.uv_layers.new();PQ.materials.append(BU.M('p3'));PO=bpy.data.objects.new('post',PQ);sc().objects.link(PO);_li=[l.vertex_index for l in PQ.loops]
def poster(e):
    PO.hide_render=False;w,h=.40,.5714;V=[];U=[]
    for j in range(_m):
        for i in range(_n):
            u=i/(_n-1);b=0 if e<=0 else min(.95,e*(1-.35*abs(u-.5)*2)+.035*abs(math.sin(u*21))+.02*math.sin(u*47+e*9));v=b+(1-b)*j/(_m-1);V.append((-6.850+.012*max(0,.25-(v-b))*(e>0),-2.75+(u-.5)*w,2.25+(v-.5)*h));U.append((u,v))
    PQ.vertices.foreach_set('co',np.array(V,np.float32).ravel());PQ.uv_layers[0].data.foreach_set('uv',np.array(U,np.float32)[_li].ravel());PQ.update()
def clear(pap=False,door=0,sh=False,rf=True,mn=24):
    use_lobby();clock(4,mn);serving(4);paper(pap);shutter(0);doors(door);ladies(0);ropes(False);shafts(sh);roof(rf);FN.show(False);S.show(False);TG.show(False);ST.show(False);F9.show(False);G.show(False);G.arm.hide_render=True;CR.clear();PO.hide_render=True;KF.hide_render=True;SHOE.hide_render=False
    SHOE.matrix_world=Matrix.Translation((-.34,8.50,1.10))@Matrix.Rotation(math.radians(28),4,'Z')
    for c in CG:c.off()
KF=light('kfill','AREA',(0,0,3),(0,0,-1),0,(1,.90,.76),size=.7)
def fill(p,q,e):KF.hide_render=False;KF.data.energy=e;KF.location=p;KF.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def sew(t,look=(0,4),say=None,off=0,face={}):
    S.show(True);S.stand(0,7.45,yaw=180,tail=[(-.15,6.5),(-1.5,5.6),(-2.7,6.2),(-4.6,5.6),(-4.9,4.3)],length=8.4,arms='side',t=t,look=look)
    if say:S.say(say,t,off,seed=2,**face)
    else:S.apply(dict(eyeBlink=blink(t,2,3.4),**face))
def fin(t,look=(0,6),say=None,off=0,grip=None,toward=None,side=None,g=.8,yaw=180,smk=.4,cig=True):
    FN.show(True);FN.put(FX,FY,yaw,look=(look[0]+1.2*math.sin(t*.9),look[1]+1.*math.sin(t*1.3)));FN.sides()
    if grip is not None:FN.hold('r',grip,d=(-.30,.80,.35),curl=48,thumb=24,pole=(1,-.4,-.8))
    FN.done(t,say,off)
    if grip is not None:TG.show(True);TG.at(FN.grip('r'),toward,side)
    burning(t,1,g)
    if cig:mcig(0,L=.07,ash=.7,off=(.012,0),sp=.25,smoke=1.1)
R=[(random.Random(i*13+1).random(),random.Random(i*13+2).random(),random.Random(i*13+3).random()) for i in range(60)]
UP=Vector((0,0,1));NP=Vector((.94,-.34,0)).normalized();TW=Vector((.25,.70,.66)).normalized()
def sheetpose(t,bottom,e):
    """Form 9 with its (eaten) bottom edge at a point, tongs holding its top: returns the grip point"""
    c=bottom+UP*(.1485-e*.297);M_=frame(c,NP);F9.show(True);F9.place(M_,burnt=.0,eaten=e,bend=.5);tip=c+UP*(.1485-.012);return tip-TW*.446
def est(t):
    clear(True,ss(.8,1.45,t),sh=True);v=3.3
    for i in range(40):
        r=R[i];d=v*(t-1.12-i*.078)
        if d<0:continue
        y=-10.4+d;q=ss(-9.4,-1,y);x=(r[0]-.5)*1.7*(1-q)+((r[0]-.5)*8.0+(.55 if r[0]>.5 else -.55))*q
        if y<3.6:CR.set(i,x,y,180-math.degrees(math.atan2((r[0]-.5)*6.3*.13,1))*-1*(0<q<1),0,'run',d*7.5+i)
    cam((.05,3.3-.08*t,.72),(0,-9,1.55),34,focus=(0,-6,1),fs=5.6,t=t,shake=.12*ss(1.4,2.6,t),off='lobby')
def herd(t):
    clear(True,1);y=-5.6+2.7*t
    for i in range(34):
        r=R[i+9];yy=y+(r[0]-.5)*7.6+.25*math.sin(t*.8+i);x=-.95+4.3*r[1];CR.set(i,x,yy,180+4*math.sin(t+i),0,'run',yy*7.5+i*2.1)
    cam((-2.35,y-.5,.30),(.4,y+.55,.50),27,focus=(-.5,y+.3,.5),fs=3.5,t=t,shake=.25,off='lobby')
def files(t):
    clear(True)
    for i,(x,y,w,z) in enumerate(((-2.95,8.40,150,1.17),(-2.42,8.46,205,1.10),(-1.98,8.34,140,1.10),(-1.50,8.48,235,1.10),(-2.72,8.75,190,1.10))):CR.set(i,x,y-.02,w-180+(20*math.sin(t*.7+i) if i==3 else 0),z,'chew',t*9+i*1.7,1-.25*((t*.45+i*.31)%1)*2)
    for i in range(7):
        d=1.5*(t-.2-i*.62);x=-3.3+d
        if 0<d<3.6 and i!=2:CR.set(8+i,x,8.29,90,1.10,'carry',d*7.5,1)
    for i in range(12):r=R[i+20];d=2.6*t+r[0]*7;CR.set(20+i,-6+d%8.,6.2+1.4*r[1],90,0,'carry' if i%2 else 'run',d*7.5+i,1)
    cam((-.02-.05*t,7.50,1.66),(-2.05,8.50,1.42),36,focus=(-1.75,8.42,1.55),fs=3.2,t=t,off='lobby')
def post(t):
    clear(False);e=.10+.13*t;poster(e);k=ss(0,4,t);z=0;xs=-6.52
    for i in range(4):CR.set(i,xs+.018*math.sin(t*1.9+i*1.1)*i,-2.75+.028*math.sin(t*1.3+i*.9)*i,-90,z,'chew' if i==3 else 'stand',t*9 if i==3 else t+i);z+=.455+.045*k
    for i in range(3):CR.set(6+i,-5.95+.3*i,-3.35+.62*i,-75-20*i,0,'chew' if i==1 else 'stand',t*9+i if i==1 else t+i,.7*(i==1))
    cam((-4.05+.05*t,-4.65,1.10),(-6.45,-2.75,1.42),25,focus=(-6.5,-2.8,1.9),fs=4,t=t,off='lobby')
def fern(t):
    k=t>1.25;clear(not k);CR.set(0,4.42,-2.42,180,0,'chew' if k else 'carry',t*9 if k else PI/2,.55*k);CR.set(1,5.05,-2.30,140,0,'stand',t);CR.set(2,3.80,-1.55,-120,0,'chew',t*9+2,.8)
    cam((3.30+.04*t,-3.75,.52),(4.42,-2.2,.62),34,focus=(4.40,-2.4,.45),fs=3.2,t=t,off='lobby')
def wait(t):
    clear(False);sew(t,look=(-10-14*ss(.8,1.4,t),6+16*ss(.8,1.4,t)),face=dict(browInnerUp=.5));b=Vector((FX+.27,8.30,1.36));gp=sheetpose(t,b,0);fin(t,look=(-4,4+10*ss(1.5,2.1,t)),grip=gp,toward=TW,side=NP)
    for i in range(26):
        r=R[i+5];d=2.9*t+r[0]*9;x=6-d%11.
        CR.set(i,x,5.9-2.8*r[1],-90,0,'carry' if i%3 else 'run',d*7.5+i,1-.6*r[2])
    for i in range(3):d=1.4*(t+1.2-i*.9);CR.set(30+i,.45-d,8.36,-90,1.10,'carry',d*7.5,1) if 0<d<3.4 else None
    cam((2.62-.04*t,8.40,1.72),(.45,7.40,1.56),30,focus=(FX,FY+.1,1.7),fs=3.5,t=t,off='lobby')
GX,GY=1.42,8.42
def gn(t,look=(0,0),chew=1,face={},say=None,off=0,yaw=-32,z=1.10):
    G.show(True);G.put(GX,GY,yaw,z=z,look=look);a=G.chew(t) if chew else 0
    if not chew:G.sides()
    if say:G.say(say,t,off,seed=1,**face)
    else:G.apply({**dict(jawOpen=.10+.35*a if chew else .02,eyeBlink=blink(t,3)),**face})
    G.fix();return a
def eat(t):
    clear(False);sew(t,look=(-24,14),face=dict(browInnerUp=.5));e=.63*ss(.3,4.55,t)
    gn(t,look=(0,-6));m=G.mouth();b=Vector((m.x-.03,m.y-.035,m.z+.004));gp=sheetpose(t,b,e);fin(t,look=(-16,8),grip=gp,toward=TW,side=NP)
    cam((2.42-.03*t,7.42,1.80),(1.18,8.02,1.66),34,focus=(1.38,8.42,1.68),fs=3.5,t=t,off='lobby')
def strp(t,p,n,g=None):
    """the two-inch strip, tongs at its left end"""
    M_=frame(p,n);ST.show(True);ST.place(M_@Matrix.Rotation(.008*math.sin(t*2),4,'Z'))
def dry(t):
    clear(False);k=1-ss(.75,1.0,t);l=ss(.95,1.35,t);gn(t*k if k<1 else t,look=(16*l,-14*l),chew=0,say='s8_01',off=1.45,face=dict(browDown=.35,noseSneer=.2)) if t>=.95 else gn(t,look=(0,0))
    m=G.mouth() if t<0 else Vector((GX-.12,GY-.24,1.60));c=m+Vector((-.02,-.03,.03+.10*ss(.8,1.5,t)));NN=Vector((.93,-.36,0)).normalized();M_=frame(c,NN);ST.show(True);ST.place(M_);r=M_.to_3x3()@Vector((1,0,0));tip=c-r*.103;tw=(r+Vector((0,0,.35))).normalized();gp=tip-tw*.44;fin(t,look=(-16,10),grip=gp,toward=tw,side=NN)
    cam((2.10,7.72,1.68),(1.29,8.27,1.66),41,focus=(1.40,8.38,1.65),fs=3.2,t=t,off='lobby')
def gone(t):
    clear(False,1-ss(2.05,2.7,t),sh=False)
    for i in range(38):
        r=R[i+2];d=3.4*t;y=-2.4-7.5*r[1]**.8-d+(1.3 if i<8 else 0);q=ss(-8.8,-2,y);x=(r[0]-.5)*(1.6+5.5*q)
        if y>-13:CR.set(i,x,y,0,0,'run',d*7.5+i)
    d=3.6*max(0,t-.55);y=-3.3-d
    if y>-13:CR.set(39,-.25*(1-ss(0,4,d)),y,0,0,'carry',d*7.5 if d else 0,1)
    cam((3.2-.05*t,4.6,3.6),(-.55,-6.2,.75),26,focus=(0,-6,1),fs=6,t=t,off='lobby')
def sewc(t):
    clear(False);fill((1.0,8.5,2.3),(0,7.5,1.7),15);sew(t,look=(-6-16*ss(2.9,3.4,t),3),say='s8_02',off=.55,face=dict(browInnerUp=.55));cam((.62-.02*t,8.62,1.74),(-.02,7.45,1.66),40,focus=(0,7.55,1.72),fs=3.2,t=t,off='lobby')
def finh(t,look,say=None,off=0,dz=0):
    c=Vector((FX+.02,8.02,1.36+dz+.004*math.sin(t*1.6)));n=Vector((.04,1,.10)).normalized();M_=frame(c,n);ST.show(True);ST.place(M_);r=M_.to_3x3()@Vector((1,0,0));s=-1 if r.x>0 else 1;tip=c+Vector((.092,0,0));tw=Vector((-.80,.50,.30)).normalized();fin(t,look=look,say=say,off=off,grip=tip-tw*.446,toward=tw,side=n);return M_
def finc(t):
    clear(False);fill((FX+.9,8.55,2.1),(FX,7.5,1.6),10);finh(t,(14*(1-ss(1.75,2.2,t)),4+6*ss(1.75,2.2,t)),'s8_03',.35,dz=-.17);cam((FX+.33-.02*t,8.56,1.68),(FX+.02,7.45,1.62),31,focus=(FX,7.6,1.72),fs=3.2,t=t,off='lobby')
def push(t):
    clear(False);fill((FX+.5,8.62,1.95),(FX,8.0,1.36),7+3*ss(1,3.5,t));M_=finh(t,(0,12));p=M_@Vector((.034,.004,0));n=M_.to_3x3()@UP;u=ss(.3,4.3,t);d=.62*(.052/.62)**u;q=M_@Vector((.0*(1-u),.02*(1-u),0));a=q.lerp(p,ss(0,.8,u));cam(a+n*d+Vector((0,0,.02*(1-u))),a,50,focus=a,fs=5.6 if u<.5 else 8,t=t*(1-u),off='lobby')
SHOTS=[('est',4.8,est),('herd',3.5,herd),('files',4.2,files),('post',4.0,post),('fern',3.2,fern),('wait',3.0,wait),('eat',5.0,eat),('dry',3.0,dry),('gone',3.3,gone),('sewc',4.4,sewc),('finc',2.3,finc),('push',4.3,push)]
EXPO=dict(push=lambda t:.24-7*ss(3.75,4.25,t))
if __name__=='__main__':finish(SHOTS)
