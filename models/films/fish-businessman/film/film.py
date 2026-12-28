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
# ---------------- shots
def s_wide(t):
    base(cup=5);d=fin(t,look=(24*ss(.5,1.0,t),2),gaze=(0,0));d();dave(t);boss(t,say='b1',off=.9,look=(4,14),arms='clasp',browInnerUp=.1)
    cam((-1.45+.13*t,-3.0+.05*t,1.50),(.42,0,1.02),27,focus=FACE,fs=4,t=t)
def s_f1(t):
    base();d=fin(t,look=(28,4),say='f1',off=.3);d();dave(t)
    cam((.78-.03*t,-1.42,1.36),(.0,-.10,1.22),50,focus=(0,-.25,1.27),fs=2.6,t=t)
def snapshot(pen,ts,spl,deb,cup,wr=True,camv=0):
    def f(t):
        base(deb=deb,spl=spl+(t>ts),cup=cup);d=fin(t,lean=14,look=(-6,34),hands=False);FN.hand('l',(.17,-.47,.80),d=(-.5,-1,-.1),curl=14)
        u=ss(-.1,max(.05,ts-.45),t);p=Vector((sx(.45),SY,.7525))+Vector((0,.05,.10))*(1-u);p.x+=.0015*math.sin(t*40)*(ts-.3<t<ts)
        writing(p,Vector(AX)+Vector((0,.14*ss(ts-.35,ts,t),-.1*ss(ts-.35,ts,t))),t-ts,pen);d()
        if t>ts:o=SP[spl][0];q=ss(ts,ts+.18,t)**.5;o.scale=(q,q,1)
        dave(t)
        c=[((.34,-1.06,1.08),(-.03,-.53,.80),50),((.44,-.92,1.10),(-.02,-.53,.79),50),((.05,-1.20,1.0),(-.02,-.50,.81),55)][camv];l=Vector(c[0])+Vector((.03*t,0,0));cam(l,c[1],c[2],focus=(sx(.5),SY,.79),fs=4,t=t)
    return f
def s_f2(t):
    base(deb=1,spl=1);d=fin(t,lean=12,look=(-2-6*ss(.7,.9,t),30-24*ss(.35,.85,t)),say='f2',off=1.0,hands=False);FN.hand('l',(.17,-.47,.80),d=(-.5,-1,-.1),curl=14)
    p=FN.hold('r',(-.14,-.42,.98),d=(.25,-.6,.55),tw=40,curl=32,thumb=20,pole=(-1,.4,-.6));a=Vector((.25,-.1,.95)).normalized();PN[0].at(p-a*.036,a);PN[0].hi.hide_render=True;PN[0].ob[2].hide_render=True;d();dave(t)
    cam((-.62+.03*t,-1.30+.04*t,1.30),(.0,-.14,1.17),50,focus=(-.02,-.25,1.25),fs=2.6,t=t)
def s_f3(t):
    base(deb=12,spl=5,cup=0);d=fin(t,lean=4,look=(-22+30*ss(1.5,2.0,t),10-4*ss(.4,.8,t)),say='f3',off=.45,flare=.25);d();dave(t,look=(40*0-30,2))
    cam((.10,-2.05+.05*t,1.42),(.0,-.1,1.03),42,focus=(0,-.25,1.2),fs=3.2,t=t)
def s_plant(t):
    base(deb=12,spl=5,cup=0);px,py=G.plant;u=ss(1.25,1.85,t);d_=lambda:None
    FN.put(px+.02,py+.60,sit=True,z=.40-FN.pz+.10*u,lean=36-12*u,look=(-14,12-10*u),legs=None)
    FN.hand('l',(px+.24,py+.10,.50),d=(-.5,-.8,-.3),curl=30)
    tip=Vector((px-.10,py-.13,.335))+Vector((-.17,-.13,.44))*u;tip.x+=.003*math.sin(t*38)*(.8<t<1.3);ax=Vector((-.10-.25*u,-.05,1)).normalized()
    FN.hold('r',tip+ax*.112,d=(.25,-.55,-.65+.5*u),tw=40,curl=34,thumb=20,pole=(-1,.4,-.4));ts=2.95;PN[4].at(tip,ax,t-ts,keep='hi',floor=.42);FN.done(t,'f4',.3,flare=.3*u)
    if t>1.2:
        ROOT.hide_render=False;ROOT.matrix_world=PN[4].lo.matrix_world
        for o,x,y,z in CL:
            q=t-1.45
            if q>0:o.hide_render=False;o.location=(px-.06+x*q,py-.12+y*q,.44+z*q*1.2-4.9*q*q);o.hide_render=o.location.z<.40
    G.leaves.location=(0,0,.004*math.sin(t*20)*(1.1<t<1.9))
    dave(t);cam((px-.42+.05*t,py-1.75,.98),(px-.02,py+.12,.82+.04*u),34,focus=(px-.08,py-.10,.90),fs=3.5,t=t)
def sandwich(p,yaw=0,tilt=0):
    for o in sw:o.hide_render=False
    SW.matrix_world=Matrix.Translation(p)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(tilt,4,'X')@Matrix.Scale(.88,4)
def dsand(t,up=1,look=(0,4),say=None,off=0,**f):
    """Dave about to eat"""
    DA.put(2.45,.20,sit=True,lean=6,look=look);h=DA.arm.matrix_world@(DA.pos('head')+DA.glob('head')@Vector((0,-.20,.035)));c=Vector((2.45,h.y-.045,h.z-.10+.10*up-.02));
    for k,g in(('l',1),('r',-1)):DA.hold(k,c+Vector((.068*g,.02,0)),d=(-.75*g,-.55,.35),tw=0,curl=26,thumb=0,pole=(g,.3,-.9))
    sandwich(c);DA.apply(talkface(say,t,off,1.0,**f));return c
SANDF=(1.90,.02)
def s_sand(t):
    base(deb=12,spl=5,cup=0);op=ss(.1,.7,t);c=dsand(t,up=.35+.65*op-.15*ss(1.6,2.2,t),look=(-0-22*ss(2.0,2.4,t),6),jawOpen=.75*op*(1-ss(2.1,2.5,t)),browInnerUp=.6*ss(1.9,2.3,t))
    FN.put(*SANDF,38,look=(8,22),lean=16);FN.sides();u=ss(.45,1.05,t);v=ss(1.45,2.15,t)
    end=c+Vector((-.055,-.045,.004));ax=Vector((-1,-.28,.05)).normalized();tip=end+ax*(-.075)+ax*.20*v+Vector((-.05,0,.05))*v;g=tip+ax*.118
    FN.hold('l',g+Vector((-.25,-.05,-.12))*(1-u),d=(.85,-.45,-.1),tw=-30,curl=30,thumb=20,pole=(.2,.6,-1));PN[2].at(tip,ax);FN.done(t,gaze=(10,0))
    cam((2.05+.02*t,-1.75,1.42),(2.16,.0,1.36),36,focus=(2.4,-.05,1.2),fs=3.5,t=t)
def s_d1(t):
    base(deb=12,spl=5,cup=0);dsand(t,up=.25,look=(-26,-6),say='d1',off=.45,browInnerUp=.5)
    cam((1.98,-.98+.03*t,1.36),(2.47,.05,1.24),62,focus=(2.45,-.05,1.27),fs=2.4,t=t);FN.show(False)
def s_f5(t):
    base(deb=12,spl=5,cup=0);dsand(t,up=.1,look=(-30,-10),browInnerUp=.35);FN.put(*SANDF,18,look=(26*(1-ss(1.75,1.95,t)*.9),6+16*ss(1.75,1.95,t)-10*ss(2.3,2.5,t)),lean=3);FN.sides()
    ts=1.75;p=(1.83,-.42,1.29);a=Vector((.35,-.1,.93)).normalized();FN.hold('r',p,d=(.25,-.55,.6),tw=40,curl=32,thumb=20,pole=(-1,.4,-.6));PN[2].at(Vector(p)-a*.036,a,t-ts,floor=0)
    line='f5' if t<1.75 else 'f6';FN.done(t,line,.25 if t<1.75 else 2.35)
    cam((1.42+.02*t,-1.62,1.52),(2.02,-.05,1.42),46,focus=(1.9,-.15,1.55),fs=3,t=t)
def s_cool(t):
    base(deb=12,spl=5,cup=0);wx,wy=G.cool;FN.put(wx+.0,wy+.80,0,z=1.42-FN.pz*.2,pitch=72,lean=22,look=(0,20),legs=(-60,30))
    for k,g in(('l',1),('r',-1)):FN.hand(k,(wx+.205*g,wy+.07,1.38),d=(-.12*g,-.7,-.6),curl=26,pole=(g,.4,.6))
    # slide the body so the head sits inside the bottle
    q=FN.arm.matrix_world.copy();FN.apply();n=q@(FN.pos('neck_01'));dv=Vector((wx,wy+.115,1.475))-n;FN.arm.matrix_world=Matrix.Translation(dv)@q;FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    for k,g in(('l',1),('r',-1)):FN.hand(k,(wx+.200*g,wy+.09,1.36),d=(-.15*g,-.75,-.6),curl=26,pole=(g,.4,.6))
    ts=2.75;FN.done(t,'f7',1.0,gaze=(0,14*math.sin(t*1.5)),flare=-.7);L=FN.lip();a=Vector((-.35,.80,.42+.06*math.sin(t*2))).normalized()
    if t<ts:PN[4].at(L-a*.128,a)
    else:
        q=t-ts
        for o,g in((PN[4].lo,-1),(PN[4].hi,1)):o.hide_render=False;o.matrix_world=Matrix.Translation(L-a*(.09 if g<0 else .022)+Vector((0,-.02*q if g<0 else 0,(-.10 if g<0 else -.012)*(1-math.exp(-q*2)))))@Matrix.Rotation((1.1 if g<0 else .25)*min(1,q*1.6),4,'X')@a.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Translation((0,0,-.036 if g<0 else -.105))
        PN[4].ob[2].hide_render=False
    for i,(o,x,y,ph,v) in enumerate(BUB):
        f=((t*v*.8+ph)%1);talkb=(1.0<t<2.1 or t>ts);o.hide_render=not(talkb or i<5);kx=min(1,f*3.5);o.location=L+Vector(((.095+x*.5)*kx+.005*math.sin(t*9+i),-.025-(.035+abs(y)*1.6)*kx*(i%3)+.004*math.cos(t*8+i),-.005+f*(1.385-L.z)));o.hide_render|=o.location.z>1.385
    DA.put(wx-.16,wy-.64,168,look=(0,16-16*ss(1.0,1.4,t)));DA.sides();cp=Vector((wx+.045,wy-.215,.655));gg=DA.hold('r',(wx+.09,wy-.30,.90),d=(-.25,.95,.05),curl=34,thumb=16,pole=(1,-.3,-.6));CP.hide_render=False;CP.location=gg+Vector((-.022,.0,-.045))
    DA.apply(talkface(None,t,0,2.0,browInnerUp=.2))
    cam((wx+1.95-.05*t,wy-.95+.04*t,1.42),(wx,wy-.06,1.22),37,focus=(wx+.05,wy-.02,1.3),fs=4,t=t)
def s_ceil(t):
    base(deb=14,spl=5,cup=0,tile=False);REAM.hide_render=rl.hide_render=False;G.con.hide_render=True
    for o in SP[:2]:o[0].hide_render=True
    w=.5+.5*math.sin(t*3);FN.put(.02*math.sin(t*2.3),-.50,8*math.sin(t*1.7),z=1.20-FN.floor,look=(0,0),lean=0);
    for k,g in(('l',1),('r',-1)):FN.reach(k,(.16*g,-.12,FN.pz+.85),pole=(g,.2,.3),hand=(0,-.2,1))
    FN.rot('thigh_l',x=-6*w,y=-3);FN.rot('calf_l',x=12*w);FN.done(t)
    ts=2.45;q=t-ts
    if q>0:
        for k,(o,x) in enumerate(((PN[5].lo,-.10),(PN[5].hi,.16))):
            z=2.75-4.9*max(0,q-.08*k)**2;y=-.72-.10*min(q,.65);b=0
            if z<.757:tb=q-.08*k-.637;z=.757+max(0,1.0*tb-4.9*tb*tb);b=1
            o.hide_render=False;o.matrix_world=Matrix.Translation((x*(1+q*.4),y-.03*k,z))@Matrix.Rotation(1.57 if z<.7575 else q*13,4,Vector((1,.3*k,0)).normalized())@Matrix.Translation((0,0,-.07))
        PN[5].ob[2].hide_render=False
    dave(t,look=(-34*ss(.4,.8,t),-14*ss(.4,.8,t)+4),typing=True)
    cam((-1.25+.06*t,-3.15,1.35),(.42,-.2,1.47),25,focus=(0,-.5,1.7),fs=5,t=t)
def s_clock(t):
    base(mins=59+(ss(.72,.80,t)),dave=False,fin=False);c=G.ck;cam((c.x+.12-.02*t,c.y-1.15,c.z-.02),(c.x,c.y,c.z),70,fs=3,t=t)
def s_b2(t):
    base(deb=30,spl=7,cup=0,tile=False,mins=60);d=fin(t,look=(26*ss(1.0,1.4,t),18-14*ss(1.0,1.4,t)),flare=0);d();dave(t);boss(t,say='b2',off=.35,look=(2,12),arms='clasp',browDown=.15)
    cam((-1.15+.05*t,-2.35,1.50),(.42,-.15,1.08),32,focus=(.9,-.3,1.5),fs=4,t=t)
def s_f10(t):
    base(deb=30,spl=7,cup=0,tile=False,mins=60);d=fin(t,look=(26-12*ss(.2,.6,t),4),say='f10',off=.35,flare=.2);d();dave(t)
    cam((.64-.03*t,-1.50,1.32),(.0,-.10,1.16),48,focus=(0,-.25,1.25),fs=2.6,t=t)
def lure(p,ax=(0,0,1),taut=1,top=(0,-.50,4.4)):
    a=Vector(ax).normalized();AU.at(Vector(p)-a*.07,a);e=Vector(p)+a*.073;HR.hide_render=FL.hide_render=False;HR.matrix_world=Matrix.Translation(e)@Matrix.Rotation(1.57,4,'X');v=(Vector(top)-e);FL.matrix_world=Matrix.Translation(e)@v.to_track_quat('Z','Y').to_matrix().to_4x4()
def swing(t,a=1):return Vector((.018*math.sin(t*2.6)*a,.008*math.sin(t*2.0+1)*a,.004*math.sin(t*3.3)*a))
def s_desc(t):
    base(deb=30,spl=7,cup=0,tile=False,mins=60);u=ss(.1,2.1,t);p=Vector((0,-.52,2.35-1.10*u))+swing(t,1.4)
    d=fin(t,look=(10-10*ss(1.0,1.5,t),4-10*ss(.9,1.4,t)+10*ss(1.5,2.3,t)),flare=.7*ss(1.2,1.7,t),gaze=(0,10*ss(.8,1.2,t)*(1-ss(1.5,2.3,t))),open=.35*ss(1.5,1.9,t));d();dave(t);boss(t,look=(6,-10+20*u),arms='clasp',browInnerUp=.4)
    lure(p,(.12*math.sin(t*2.6),0,1));cam((-.98+.04*t,-2.05,1.40),(.22,-.2,1.24),36,focus=(0,-.45,1.27),fs=4,t=t)
def s_b3(t):
    base(deb=30,spl=7,cup=0,tile=False,mins=60);d=fin(t,look=(0,4),flare=.4);d();dave(t);boss(t,say='b3',off=.4,look=(2+4*math.sin(t*4)*(.4<t<1.6),6),arms='clasp',browDown=.35)
    lure(Vector((0,-.52,1.25))+swing(t+3));cam((-.28,-1.30+.03*t,1.50),(.93,-.38,1.47),52,focus=(.93,-.40,1.5),fs=2.6,t=t)
def s_f11(t):
    base(deb=30,spl=7,cup=0,tile=False,mins=60);u=ss(2.25,2.7,t);d=fin(t,lean=8,look=(-8,4),say='f11',off=.3,flare=.35,hands=False,gaze=(-12,0));p=Vector((-.02,-.56,1.23))+swing(t+5,1-u)
    FN.hand('l',(.17,-.40,.80),d=(-.5,-1,-.1),curl=14);FN.hold('r',p+Vector((-.012,.01,-.05))+Vector((-.10,.12,-.32))*(1-u),d=(.35,-.7,.45),tw=40,curl=30,thumb=18,pole=(-1,.4,-.7));d();dave(t);lure(p)
    cam((.66-.02*t,-1.50+.02*t,1.32),(-.0,-.24,1.23),52,focus=(.0,-.34,1.26),fs=3.2,t=t)
def s_sign(t):
    base(deb=30,spl=6,cup=0,tile=False,mins=60);d=fin(t,lean=14,look=(-6,30),hands=False);FN.hand('l',(.17,-.47,.80),d=(-.5,-1,-.1),curl=14);u=np.clip((t-.45)/1.75,0,1);i=int(u*259)
    pre=1-ss(0,.4,t);p=Vector(SG[i])+Vector((0,.03,.07))*pre+Vector((-.01,.02,.05))*ss(2.25,2.55,t);a=Vector(AX).normalized();FN.hold('r',p+a*.047,d=(.42,-.78,-.30),tw=55,curl=30,thumb=20,pole=(-1,.5,-.2));lure(p+a*.07,a);d();dave(t)
    SIG.hide_render=bool(u<=0);cu.bevel_factor_end=float(max(.002,u));cam((.30-.02*t,-1.02,1.10),(-.03,-.51,.79),52,focus=(sx(.6),SY,.79),fs=4,t=t)
def s_f12(t):
    base(deb=30,spl=6,cup=0,tile=False,mins=60);SIG.hide_render=False;cu.bevel_factor_end=1;tt=1.75;k=ss(tt,tt+.08,t)
    d=fin(t,lean=8-5*k,look=(-4,22-16*ss(.2,.6,t)-10*ss(tt+.15,tt+.35,t)),say='f12',off=.5,flare=.3+.7*k,hands=False,gaze=(0,20*ss(tt+.1,tt+.3,t)));FN.hand('l',(.17,-.47,.80),d=(-.5,-1,-.1),curl=14)
    g=Vector((-.13,-.42,1.0))+Vector((.02,-.02,.10))*k;a=Vector((.10,-.05,1)).normalized();FN.hold('r',g,d=(.25,-.6,.55),tw=40,curl=32,thumb=20,pole=(-1,.4,-.6));lure(g+a*.034,a);HR.location.x+=.0;
    if k<.5:FL.hide_render=False
    d();dave(t);cam((-.66,-1.42+.02*t,1.30),(.0,-.16,1.19),46,focus=(-.02,-.25,1.25),fs=3,t=t,shake=.25*k*(1-ss(tt+.1,tt+.5,t)))
def sheets(t,n=9,x=0,y=-.6,z=.8,seed=4):
    q=random.Random(seed)
    for o in G.sheets[:n]:
        a,b,c,ph=q.uniform(-.9,.9),q.uniform(-.8,.2),q.uniform(1.4,3.0),q.uniform(0,6)
        if t<=0:continue
        dr=1-math.exp(-2.2*t);zz=z+c*dr*.62-.42*t*t*.8;o.hide_render=False;zz=max(zz,.76 if abs(a*dr)<.8 else .01)
        o.location=(x+a*dr+.12*math.sin(t*3+ph),y+b*dr+.08*math.cos(t*2.6+ph),zz);o.rotation_euler=(.7*math.sin(t*4+ph),.6*math.cos(t*3.4+ph),ph+t*1.5)
def s_yank(t):
    base(deb=30,spl=6,cup=0,tile=False,mins=60);SIG.hide_render=False;cu.bevel_factor_end=1;q=max(0,t-.30);h=.5*15*q*q;z0=.575-FN.pz;u=min(1,h/1.2)
    FN.put(0,.06-.56*ss(0,1,u),0,z=z0+h,lean=5-5*u,look=(0,8-30*u),legs=(-84+80*u,82-60*u+14*math.sin(t*30)*u))
    n=FN.arm.matrix_world@FN.head['neck_01'];g=n+Vector((-.10*(1-u*.4),-.40+.18*u,-.18+.58*u));FN.hand('l',n+Vector((.30-.1*u,-.25+.05*u,-.35+.55*u)),d=(.3,-.4,.2+.8*u),curl=10);FN.hold('r',g,d=(.2,-.35,.75),tw=40,curl=34,thumb=20,pole=(-1,.3,-.3));lure(g+Vector((0,0,.034)));FN.done(t,open=.9*ss(.3,.45,t),flare=1)
    if h>3.2:FN.show(False);AU.off();FL.hide_render=HR.hide_render=True
    sheets(q-.03);G.chair.rotation_euler=(0,0,.06+5*(1-math.exp(-q*1.6)));G.chair.location=(0,.06+.35*(1-math.exp(-q*2)),0)
    dave(t,look=(-34*ss(.4,.6,t),2-24*ss(.5,.9,t)));boss(t,look=(4,6-34*ss(.45,.8,t)),arms='clasp',browInnerUp=.7*ss(.4,.6,t),eyeWide=.4*ss(.4,.6,t))
    cam((-1.20,-3.0,1.40),(.36,-.2,1.42),25,focus=(0,-.3,1.4),fs=5,t=t,shake=.6*ss(.28,.36,t)*(1-ss(.8,1.2,t)))
def s_b4(t):
    BO.show(True)
    base(deb=30,spl=6,cup=0,tile=False,mins=60,fin=False,boss=True);SIG.hide_render=True;dn=ss(.5,.9,t);BO.put(1.0,-.45,-62,look=(4,-24+38*dn),lean=2+3*dn);c=Vector((.74,-.76,1.24))
    n=Vector((-.80,-.95,.42)).normalized();rt=Vector((0,0,1)).cross(n).normalized();up=n.cross(rt)
    for k,g in(('r',-1),('l',1)):BO.reach(k,BO.inv@(c+rt*(.172*g)-up*.075-n*.055),pole=((1 if k=='l' else -1),.5,-.8),hand=BO.ri@(up*.85-rt*.55*g+n*.05));BO.curl(k,14)
    BO.apply(talkface('b4',t,1.0,.2,browInnerUp=.4*(1-dn)+.15));Mc=Matrix.Translation(c)@Matrix((-rt,-up,n)).transposed().to_4x4()@Matrix.Translation((0,-PY,-.7515));G.con.matrix_world=SIG.matrix_world=Mc;SIG.hide_render=False;cu.bevel_factor_end=1
    for i in(0,1,5):o,x,y,z=SP[i];o.hide_render=False;o.matrix_world=Mc@Matrix.Translation((x,y,z))
    G.chair.rotation_euler=(0,0,2.6);G.chair.location=(0,.42,0);DA.put(2.45,.20,sit=True,lean=3,look=(-30,-24));DA.fold();DA.apply(talkface(None,t,0,1,browInnerUp=.5))
    cam((-.12+.03*t,-1.62,1.44),(1.12,-.30,1.36),40,focus=(.95,-.5,1.5),fs=3.4,t=t)
def s_up(t):
    base(deb=0,cup=0,tile=False,dave=False,fin=False);ts=1.75;q=t-ts-.12;UPL.hide_render=False;FN.show(True)
    FN.put(0,.5,0,z=3.0,pitch=114,lean=-8,look=(5*math.sin(t*2.2),4),legs=(8,6));M_=FN.arm.matrix_world.copy();nn=M_@FN.pos('neck_01');FN.arm.matrix_world=Matrix.Translation(Vector((.05,-.27,2.91))-nn)@M_;FN.inv=FN.arm.matrix_world.inverted();FN.ri=FN.inv.to_3x3()
    FN.hand('l',(.24,-.30,2.80),d=(-.1,-.9,-.3),curl=30);pw=Vector((-.21+.012*math.sin(t*9)*(t<ts),-.56,2.66));ax=Vector((.12,-.25,1)).normalized();FN.hold('r',pw,d=(.35,-.7,-.45),tw=40,curl=32,thumb=20,pole=(-1,.4,.6));AU.at(pw-ax*.036,ax);AU.hi.hide_render=AU.ob[2].hide_render=t>ts
    FN.done(t,'f13',.35,flare=.6*(t<ts))
    if q>0:
        z=2.73-4.9*q*q;AU.hi.hide_render=AU.ob[2].hide_render=False;AU.hi.matrix_world=Matrix.Translation((-.20+.10*q,-.58-.35*q,z))@Matrix.Rotation(q*11,4,Vector((1,.5,.2)).normalized())@Matrix.Translation((0,0,-.105));AU.hi.hide_render=z<1.25
    cam((-.03+.01*t,-1.28,1.12),(-.0,-.47,2.42),36,focus=(0,-.5,2.75),fs=5,t=t,shake=.25*ss(ts,ts+.05,t)*(1-ss(ts+.1,ts+.4,t)))
def s_fall(t):
    base(deb=30,spl=6,cup=0,tile=False,mins=60);G.con.hide_render=True;z0=.575-FN.pz;tf=.62;h=max(0,.5*9.8*(tf**2-max(0,t)**2)*1.35) if t<tf else .05*math.exp(-(t-tf)*7)*abs(math.sin((t-tf)*13));u=min(1,h/1.0)
    for o in(SP[0][0],SP[1][0],SP[5][0]):o.hide_render=True
    FN.put(0,.06-.5*ss(.8,1.5,h),0,z=z0+h,lean=4+9*math.exp(-max(0,t-tf)*5)*(t>tf),look=(0,6),legs=(-84+50*u,82-40*u));n=FN.arm.matrix_world@FN.head['neck_01']
    if h>.03:
        FN.hand('l',n+Vector((.42,-.2,.1)),d=(.6,-.4,.5),curl=8);FN.hand('r',n+Vector((-.42,-.2,.1)),d=(-.6,-.4,.5),curl=8)
    else:FN.fold()
    FN.done(t,flare=u);sheets(max(0,t-tf)*1.3,4,x=.35,seed=21)
    q=1-ss(tf,tf+.3,t);boss(t,x=1.0,look=(4,-26+34*(1-q)),arms='clasp',eyeBlink=.9*math.exp(-abs(t-tf-.05)*9),browInnerUp=.4);dave(t,look=(-34,-22+24*(1-q)),eyeBlink=.9*math.exp(-abs(t-tf-.05)*9))
    cam((-1.15,-2.75,1.40),(.40,-.2,1.25),27,focus=(0,-.2,1.3),fs=5,t=t,shake=.9*(t>tf)*math.exp(-max(0,t-tf)*5))
def s_f14(t):
    base(deb=30,spl=6,cup=0,tile=False,mins=60);G.con.hide_render=True
    for o in(SP[0][0],SP[1][0],SP[5][0]):o.hide_render=True
    d=fin(t,lean=6,look=(20*ss(.7,1.0,t)-26*ss(2.75,3.0,t)*0,14-10*ss(.4,.8,t)),say='f14',off=1.05,hands=False);FN.hand('l',(.17,-.42,.80),d=(-.5,-1,-.1),curl=14)
    p=(-.15,-.44,1.00);a=Vector((.25,-.1,.95)).normalized();FN.hold('r',p,d=(.25,-.6,.55),tw=40,curl=32,thumb=20,pole=(-1,.4,-.6));AU.at(Vector(p)-a*.036,a);AU.hi.hide_render=AU.ob[2].hide_render=True;d();dave(t,look=(-30,0));boss(t,look=(0,14),arms='clasp',eyeBlink=0,browDown=.3)
    cam((-.62+.02*t,-1.78+.06*t,1.36),(.17,-.16,1.21),40,focus=(0,-.25,1.25),fs=3.2,t=t)
d=lambda k:LN[k]['dur']
SHOTS=[('wide',.9+d('b1')+.5,s_wide),('f1',2.1,s_f1),('snap1',1.9,snapshot(0,1.15,0,0,5)),('f2',3.3,s_f2),('snap2',1.0,snapshot(1,.5,1,3,4,camv=1)),('snap3',.8,snapshot(2,.33,2,6,3,camv=2)),('f3',2.6,s_f3),
('plant',3.7,s_plant),('sand',2.5,s_sand),('d1',2.0,s_d1),('f5',4.3,s_f5),('cool',4.0,s_cool),('ceil',4.6,s_ceil),('clock',1.5,s_clock),('b2',2.5,s_b2),('f10',2.7,s_f10),('desc',3.0,s_desc),('b3',2.3,s_b3),('f11',2.9,s_f11),('sign',2.6,s_sign),('f12',2.5,s_f12),('yank',1.9,s_yank),('b4',2.9,s_b4),('up',2.5,s_up),('fall',1.7,s_fall),('f14',3.8,s_f14)]
ED=[];f0=0
for n,s,fn in SHOTS:k=round(s*FPS);ED.append((n,f0,k,fn));f0+=k
TOTAL=f0
def setup(w,h,spp,threads):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_light_tree=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=int(__import__('os').environ.get('MB','3'));c.diffuse_bounces=2;c.glossy_bounces=int(__import__('os').environ.get('GB','2'));c.transmission_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=1
    r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=EXPO;r.image_settings.file_format='JPEG';r.image_settings.quality=96;r.threads_mode='FIXED';r.threads=threads
EXPO=.35
def draw(f,out):
    for n,a,k,fn in ED:
        if a<=f<a+k:break
    import time;t0=time.time();fn((f-a)/FPS);t1=time.time();bpy.context.scene.cycles.seed=f;bpy.context.scene.render.filepath=out;bpy.ops.render.render(write_still=True);print('OK',n,f-a,round(t1-t0,2),round(time.time()-t1,2),flush=True)
if __name__=='__main__':
    import time,os
    json.dump([(n,a,k) for n,a,k,_ in ED],open('~/w/edit.json','w'))
    if sys.argv[1]=='test':       # test threads width spp shot@u,...
        w=int(sys.argv[3]);setup(w,w*9//16,int(sys.argv[4]),int(sys.argv[2]))
        for q in sys.argv[5].split(','):
            n,_,u=q.partition('@');a,k=[(a,k) for m,a,k,_ in ED if m==n][0];t0=time.time();draw(a+int(float(u or .5)*(k-1)),f'~/w/t/{n}_{u or .5}.jpg');print('OK',q,round(time.time()-t0,1),flush=True)
    elif sys.argv[1]=='render':   # render threads width spp shot...
        w=int(sys.argv[3]);setup(w,w*9//16,int(sys.argv[4]),int(sys.argv[2]))
        for m in sys.argv[5:]:
            for n,a,k,_ in ED:
                if n==m:
                    for f in range(a+int(os.environ.get('OFF','0')),a+k,int(os.environ.get('STEP','1'))):
                        o=f"~/w/{os.environ.get('OUT','fr')}/{f:05d}.jpg"
                        if not os.path.exists(o):draw(f,o)
                    print('DONE',n,flush=True)
    else:print(TOTAL,TOTAL/FPS)
