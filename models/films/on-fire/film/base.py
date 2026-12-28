import sys;sys.path.insert(0,'~/w')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from cast import *
G=build();lights();FN,BO,DA=people();COLS=[(.015,.05,.22),(.03,.03,.035),(.30,.02,.015),(.02,.16,.10),(.45,.40,.05),(.32,.32,.33)]
PN=[Pen(c) for c in COLS];AU=Pen((.95,.62,.16),metal=1,gold=True)
inkm=mat('inkm',color=(.008,.016,.13),rough=.1,coat=.9);PW,PH=.225,.318;PY=-.60;SY=PY-PH/2+PH*(1200/1414);sx=lambda u:PW/2-PW*u
SP=[(blob(f'b{i}',inkm,i,r),x,y,z) for i,(x,y,r,z) in enumerate([(.035,-.60,.017,.7520),(-.055,-.66,.013,.7520),(.20,-.62,.022,.7502),(-.27,-.55,.018,.7502),(.27,-.80,.02,.7502),(-.02,-.70,.009,.7520),(-.22,-.76,.024,.7502)])]
# broken halves littering the desk
DB=[];rr=random.Random(12)
for i in range(30):
    src=PN[i%6];o=bpy.data.objects.new('deb',(src.lo if i%2 else src.hi).data);sc().objects.link(o);
    while 1:
        x,y=rr.uniform(-.75,.75),rr.uniform(-.9,-.36)
        if not(abs(x)<.17 and y>-.80) and not(x<-.33 and y>-.72) and not(x>.36 and y<-.44) and math.hypot(x-.33,y+.45)>.07 and not(abs(x)<.2 and y<-.86):break
    o.matrix_world=Matrix.Translation((x,y,.7555))@Matrix.Rotation(rr.uniform(0,6.28),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((0,0,-.07));DB.append(o)
CUP=[]
for i in range(5):
    p=PN[i];a=i*1.25
    for m_ in(p.lo,p.hi):o=bpy.data.objects.new('cp',m_.data);sc().objects.link(o);o.matrix_world=Matrix.Translation((.33+.012*math.cos(a),-.45+.012*math.sin(a),.76))@Vector((.17*math.cos(a),.17*math.sin(a),1)).to_track_quat('Z','Y').to_matrix().to_4x4();CUP.append(o)
# signature
def scrib():
    q=np.linspace(0,1,260);x=.44+.44*q+.022*np.sin(q*52);y=.030*np.sin(q*52+1.2)*(1-.55*q)+.018*np.sin(q*19);y[q>.86]=-.012;x[q>.86]=np.linspace(x[q<=.86][-1],.52,(q>.86).sum());return np.stack([sx(x),SY-.0+y*.62+.012*1,np.full(260,.7522)],1)
SG=scrib();SG[:,1]=SY-(SG[:,1]-SY)   # far side of the page is up
cu=bpy.data.curves.new('sig','CURVE');cu.dimensions='3D';cu.bevel_depth=.0009;sp_=cu.splines.new('POLY');sp_.points.add(259)
for p_,q_ in zip(sp_.points,SG):p_.co=(*q_,1)
SIG=bpy.data.objects.new('sig',cu);cu.materials.append(inkm);sc().objects.link(SIG);cu.bevel_factor_mapping_end='SPLINE'
# sandwich
bread=noise_mat('bread',(.62,.42,.22),(.50,.30,.13),40,.9,.6);crumb=noise_mat('crumb',(.80,.68,.48),(.72,.58,.38),70,.95,.6);let=noise_mat('let',(.12,.30,.05),(.22,.42,.10),50,.5);ham=mat('ham',color=(.62,.24,.20),rough=.4,sss=.1)
SW=bpy.data.objects.new('sw',None);sc().objects.link(SW);sw=[]
for a in((-.06,.06,-.055,.055,.012,.030,crumb),(-.06,.06,-.055,.055,-.030,-.012,crumb),(-.056,.056,-.052,.052,-.010,-.002,ham),(-.062,.062,-.0615,.052,.0,.004,let)):
    o=box('sw',*a,.004 if a[6] is crumb else .001);o.parent=SW;sw.append(o)
for z in((.0305,.0325),(-.0325,-.0305)):o=box('cr',-.061,.061,-.056,.056,*z,bread,.001);o.parent=SW;sw.append(o)
v_=[];f_=[]
for i in range(60):
    x=-.062+.124*i/59;w_=.006*math.sin(i*.9)+.003*math.sin(i*2.3);v_+=[(x,-.050,.003),(x,-.066-.004*math.sin(i*.5),.003+w_)]
f_=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(59)];o=new('ruf',v_,f_,let,True);o.parent=SW;sw.append(o)
# roots
rv=[];rf=[]
for k in range(16):
    a=rr.uniform(0,6.28);L_=rr.uniform(.03,.11);c=Vector((.004*math.cos(a),.004*math.sin(a),rr.uniform(.004,.035)));b=len(rv);n=9
    for i in range(n):
        q=i/(n-1);w=.0011*(1-q*.8);p=c+Vector((math.cos(a)*L_*.45*q**.7+.004*math.sin(q*9+k),math.sin(a)*L_*.45*q**.7+.004*math.cos(q*8+k),-L_*q));rv+=[p+Vector((w,0,0)),p+Vector((-w*.5,w,0)),p+Vector((-w*.5,-w,0))]
    for i in range(n-1):
        for j in range(3):rf.append((b+i*3+j,b+i*3+(j+1)%3,b+i*3+3+(j+1)%3,b+i*3+3+j))
ROOT=new('root',rv,rf,mat('rootm',color=(.30,.20,.11),rough=.9),True);CL=[]
for i in range(18):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=rr.uniform(.003,.009));o=bpy.context.object;o.data.materials.append(G.soil);CL.append((o,rr.uniform(-.3,.3),rr.uniform(-.3,.3),rr.uniform(.2,1.2)))
BUB=[];bm=emis(glassy('bub',(.95,.98,1),.35) if 0 else mat('bub',color=(.80,.93,.97),rough=.08,coat=1),(.75,.92,1),.35)
for i in range(22):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=rr.uniform(.003,.010));o=bpy.context.object;o.data.materials.append(bm);bpy.ops.object.shade_smooth();BUB.append((o,rr.uniform(-.05,.05),rr.uniform(-.04,.04),rr.random(),rr.uniform(.9,1.5)))
CP=cyl('pcup',.027,0,.085,0,0,mat('pcup',color=(.80,.80,.78),rough=.7),28,.036)
FL=cyl('fline',.0011,0,4.5,0,0,emis(mat('fl',color=(.8,.85,.85),rough=.15,coat=1),(.8,.9,1),.12),8);HK=[]
bpy.ops.mesh.primitive_torus_add(major_radius=.006,minor_radius=.0013,major_segments=20,minor_segments=8);HR=bpy.context.object;HR.data.materials.append(G.steel)
REAM=box('ream',-.20,.20,-.66,-.34,.752,1.20,mat('card',color=(.40,.27,.15),rough=.85),.004);rl=box('rl',-.201,.201,-.661,-.339,1.12,1.135,mat('tape',color=(.55,.45,.3),rough=.3))
UPL=bpy.data.objects.new('upl',bpy.data.lights.new('upl','AREA'));sc().objects.link(UPL);UPL.data.energy=26;UPL.data.size=1.0;UPL.data.color=(1,.88,.74);UPL.location=(-1.0,-1.1,1.6);UPL.rotation_euler=Vector((.9,.5,1.2)).to_track_quat('-Z','Y').to_euler();UPL.visible_camera=False
CAM=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc().objects.link(CAM);bpy.context.scene.camera=CAM
def cam(loc,tgt,lens,focus=None,fs=2.8,shake=0,t=0):
    loc=Vector(loc);tgt=Vector(tgt);loc+=Vector((math.sin(t*.9),math.sin(t*1.3+1),math.sin(t*1.1+2)))*.003+Vector((math.sin(t*47),0,math.cos(t*53)))*.012*shake
    CAM.location=loc;CAM.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler();d=CAM.data;d.lens=lens;d.sensor_width=36;d.clip_start=.02;d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or tgt)-loc).length;d.dof.aperture_fstop=fs
def base(deb=0,spl=0,cup=5,tile=True,mins=30,fin=True,boss=False,dave=True):
    UPL.hide_render=True
    for p in PN+[AU]:p.off()
    for i,o in enumerate(DB):o.hide_render=i>=deb
    for i,(o,x,y,z) in enumerate(SP):o.hide_render=i>=spl;o.matrix_world=Matrix.Translation((x,y,z))
    SIG.matrix_world=Matrix.Identity(4)
    for i,o in enumerate(CUP):o.hide_render=i>=cup*2
    for o in sw+[ROOT,CP,FL,HR,REAM,rl]+[c[0] for c in CL+BUB]+G.sheets:o.hide_render=True
    SIG.hide_render=True;G.tile.hide_render=not tile;G.con.hide_render=False;G.con.matrix_world=Matrix.Identity(4)
    G.chair.location=(0,.06,0);G.chair.rotation_euler=(0,0,.06)
    a=mins/60*2*math.pi;G.mh.rotation_euler=(0,a,0);G.hh.rotation_euler=(0,(16+mins/60)/12*2*math.pi,0)
    FN.show(fin);BO.show(boss);DA.show(dave)
    for o in G.light.values():pass
G.light={}
def fin(t,lean=6,look=(0,8),say=None,off=0,hands=True,tw=0,j=0,**k):
    """seated at the desk"""
    FN.put(0,.06,sit=True,lean=lean+.6*math.sin(t*1.5),look=look,twist=tw)
    if hands:FN.fold(j=j)
    return lambda:FN.done(t,say,off,**k)
def dave(t,say=None,off=0,look=(0,10),typing=True,**f):
    DA.put(2.45,.20,sit=True,lean=5,look=look)
    if typing:
        for k,g in(('l',1),('r',-1)):DA.hand(k,(2.45+.13*g,-.24+.01*math.sin(t*9+g),.80+.006*math.sin(t*13+g*2)),d=(-.2*g,-1,-.25),curl=22)
    DA.apply(talkface(say,t,off,1.3,**f))
def boss(t,x=1.0,y=-.38,yaw=-74,look=(0,12),say=None,off=0,arms='folder',**f):
    BO.show(True)
    BO.put(x,y,yaw,look=look,lean=2)
    BO.sides() if arms=='sides' else None
    if arms=='clasp':
        for k,g in(('l',1),('r',-1)):BO.reach(k,(.07*g,-.24,BO.pz+.10),pole=(g,.7,-.3),hand=(-g,-.35,-.1));BO.curl(k,25)
    BO.apply(talkface(say,t,off,.4,**f))
FACE=(0,-.18,1.27)
WD=(.10,.55,.72)     # hand direction helpers
def writing(p,ax,snap=None,pen=0,g=.047,**k):
    """right hand holds the pen with its tip at p"""
    a=Vector(ax).normalized();FN.hold('r',Vector(p)+a*g,d=(.42,-.78,-.30),tw=55,curl=30,thumb=20,pole=(-1,.5,-.2));PN[pen].at(p,a,snap,**k)
AX=(-.30,.42,.80)
