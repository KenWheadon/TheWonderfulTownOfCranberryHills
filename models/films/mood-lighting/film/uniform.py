"""Everybody who catches the frogs, and everybody who loses a wallet behind them.  MAKE[letter]()
o border officer, c cop, l mall cop, s security guard, n Nana; victims: m tourist, v shopper, w office man, x gym man, y mall kid's dad"""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import people as Q, folk as FO, crowd as CR, cast2 as C2, nana as NA, troupe as TR
from people import cloth, mat, prim, link, fabric
from setpieces import text
V=Vector; pi=math.pi
def cap(h,col,band=(.02,.02,.025),bill=True,k=1.):
    """a peaked cap"""
    sk=h.sk; z=sk['top']-.052; R=Q.band_radius(sk,z,.014,.010); c=V((0,sk['y'],z)); m=fabric('Cap%.2f'%sum(col),col,.8,400,.2); b=mat('CapBand%.2f'%sum(band),band,.35,Coat_Weight=.5); n=48; P=[];F=[]
    prof=((1.,-.006),(1.005,.022),(1.06,.036),(1.20,.066),(1.17,.080),(.80,.092),(.30,.094),(.02,.094)); tilt=Matrix.Rotation(math.radians(-7),3,'X')
    for r,dz in prof:
        for j in range(n): a=2*pi*j/n; q=R(a)*r; P.append(tuple(c+tilt@V((q*math.cos(a),q*math.sin(a)*(1. if r<1.05 else .97),dz+(.012*max(0,-math.sin(a)) if .03<dz<.095 and r>.9 else 0)))))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new('cap'); me.from_pydata(P,[],F); me.materials.append(m); me.materials.append(b); me.polygons.foreach_set('material_index',[1 if i<n else 0 for i in range(len(F))]); me.shade_smooth(); L=[link(bpy.data.objects.new('cap',me))]
    P=[];F=[]; w=22; A=[-pi/2+(-.95+1.9*j/w) for j in range(w+1)]       # the peak
    for i in range(7):
        u=i/6
        for a in A: e=math.cos((a+pi/2)/.95*pi/2)**.6 if abs(a+pi/2)<.949 else 0; q=R(a)*1.0+.062*u*e; P.append(tuple(c+tilt@V((q*math.cos(a),q*math.sin(a),.004-.026*u*u*e-.004*u))))
    F=[(i*(w+1)+j,i*(w+1)+j+1,(i+1)*(w+1)+j+1,(i+1)*(w+1)+j) for i in range(6) for j in range(w)]; me=bpy.data.meshes.new('peak'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(b); o=link(bpy.data.objects.new('peak',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.0035; L.append(o)
    g=mat('BadgeGold',(.95,.66,.20),.22,1.); y=R(-pi/2)*1.10; q=c+tilt@V((0,-y,.050)); L.append(prim('cyl',q,(.034,.040,.008),g,(pi/2-.25,0,0),.002,8)); h.rigid('Head',L,'cap')
def helmet(h,col=(.85,.86,.88)):
    sk=h.sk; z=sk['top']-.066; R=Q.band_radius(sk,z,.016,.016); c=V((0,sk['y'],z)); m=mat('Helmet',col,.18,Coat_Weight=.8); d=mat('HelmetVent',(.02,.02,.025),.6); n=48; P=[]; k=12
    for i in range(k+1):
        u=i/k*pi/2
        for j in range(n): a=2*pi*j/n; q=R(a)*math.cos(u)**.75; P.append(tuple(c+V((q*math.cos(a),q*math.sin(a)*1.05,.094*math.sin(u)-.004))))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; me=bpy.data.meshes.new('helmet'); me.from_pydata(P,[],F); me.shade_smooth(); me.materials.append(m); me.materials.append(d); me.polygons.foreach_set('material_index',[1 if 3<=i//n<=8 and (i%n)%8 in(1,2) else 0 for i in range(len(F))]); o=link(bpy.data.objects.new('helmet',me)); t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.010; t.offset=1; h.rigid('Head',[o],'helmet')
def dress(h,g,chest,ink=(1.,.75,.12),back=None,belt=True,radio=True,badge=True,size=.036):
    """badge, name strip, belt with pouches and a radio on the shoulder"""
    B=h.rig.data.bones; G=h.garments[g][0]; z=B['Spine2'].head_local.z+.09; gold=mat('BadgeGold',(.95,.66,.20),.22,1.); blk=mat('Kit',(.012,.012,.014),.45)
    def front(x,z,w=.03): q=G[(np.abs(G[:,2]-z)<.03)&(np.abs(G[:,0]-x)<w)]; return float(q[:,1].min()) if len(q) else -.12
    L=[]
    if badge: x=.088; y=front(x,z); L+=[prim('cyl',V((x,y-.010,z)),(.044,.052,.008),gold,(pi/2,0,.18),.002,7),prim('cyl',V((x,y-.015,z)),(.022,.026,.006),gold,(pi/2,0,.18),.001,24)]
    w=.022+size*.70*len(chest); x=-.082; y=front(x,z+.01); L.append(prim('box',V((x,y-.009,z+.012)),(w,.006,size*1.45),blk,(0,0,-.18),.002)); t=text(chest,(0,0,0),size,mat('Ink%.2f'%sum(ink),ink,.5),(90,0,0),.0006); t.matrix_world=Matrix.Translation((x-.0006,y-.0135,z+.012))@Matrix.Rotation(-.18,4,'Z')@Matrix.Rotation(pi/2,4,'X'); bpy.context.view_layer.update(); L.append(t)
    if radio: x=.135; zz=B['LeftArm'].head_local.z-.055; y=front(x,zz); L+=[prim('box',V((x,y-.014,zz)),(.040,.024,.056),blk,(.1,0,.3),.006),prim('cyl',V((x+.012,y-.012,zz+.045)),(.007,.007,.05),blk,bevel=0)]
    h.rigid('Spine2',L,'kit')
    if belt:
        hz=B['Hips'].head_local.z+.045; Gz=G[(np.abs(G[:,2]-hz)<.05)&(np.abs(G[:,0])<.26)]; cy=(Gz[:,1].min()+Gz[:,1].max())/2; a=np.arctan2(Gz[:,1]-cy,Gz[:,0]); r=np.hypot(Gz[:,0],Gz[:,1]-cy); T=np.linspace(-pi,pi,49)[:-1]; W=np.array([r[np.argsort(np.abs((a-t+pi)%(2*pi)-pi))[:5]].max() for t in T]); W=np.convolve(np.r_[W[-3:],W,W[:3]],np.ones(7)/7,'valid'); R=lambda t:float(np.interp((t+pi)%(2*pi)-pi,T,W,period=2*pi))+.010
        c=V((0,cy,hz)); L=[Q.ring(c,R,.042,blk,name='belt')]; q=c+V((0,-R(-pi/2)-.006,0)); L.append(prim('box',q,(.050,.008,.044),gold,bevel=.003))
        for t,s in((-.55,(.05,.035,.07)),(-pi+.5,(.055,.04,.08)),(-pi+.95,(.035,.030,.055)),(.1,(.05,.04,.12))): L.append(prim('box',c+V((math.cos(t)*(R(t)+.016),math.sin(t)*(R(t)+.016),-.012)),s,blk,(0,0,t+pi/2),.008))
        h.rigid('Hips',L,'belt')
def man(eth,old,weight,skin,hair,garment,col,eyes='eyes_brown.png',brow='eyebrows_eyebrow003',extra={},base={},shoes=(.015,.015,.017),muscle='average',fem=False,**k):
    sh=FO.fem(eth,old) if fem else Q.shape(eth,old,muscle,weight,.35); h=FO.Folk(dict(CR.base,shape={**sh,**extra},skin=skin,eye_colour=eyes,eyebrows=brow,base=base,**({'hair':hair} if hair else {}),dress=[(garment,cloth(col,normal=1.2),None),('shoes_shoes01',cloth(shoes,rough=.4),None)],**k)); CR.finish(h); TR.slim(h); h.TALL=1.; return h
CS1,CS3='outfit_male_casualsuit01','outfit_male_casualsuit03'
def border():
    h=man('caucasian',.85,'max','skin_old_caucasian_male.jpg','hair_short02',CS1,(.145,.150,.070),'eyes_grey.png','eyebrows_eyebrow008',{'head/head-square':.4,'cheek/l-cheek-volume-incr':.6,'cheek/r-cheek-volume-incr':.6,'stomach/stomach-pregnant-incr':.5},{'eye-left-slit':.4,'eye-right-slit':.4,'mouth-corner-puller':-.2}); FO.grey_hair(h,(.10,.09,.085),(.50,.48,.45),.6); cap(h,(.120,.125,.055)); dress(h,CS1,'BORDER',(.95,.80,.35)); return h
def cop():
    h=man('african',.35,'average','skin_middleage_african_female.jpg','hair_ponytail01',CS3,(.018,.030,.085),'eyes_darkbrown.png','eyebrows_eyebrow004',{'head/head-oval':.3,'mouth/mouth-scale-horiz-incr':.3},{'mouth-corner-puller':.1},fem=True); cap(h,(.016,.026,.075)); dress(h,CS3,'POLICE',(.9,.9,.92)); return h
def mallcop():
    h=man('caucasian',.35,'max','skin_middleage_caucasian_male.jpg',None,CS3,(.22,.34,.50),'eyes_blue.png','eyebrows_eyebrow011',{'head/head-round':.7,'stomach/stomach-pregnant-incr':1.,'chin/chin-prominent-decr':.4,'cheek/l-cheek-volume-incr':.8,'cheek/r-cheek-volume-incr':.8},{'eyebrows-left-down':.3,'eyebrows-right-down':.3}); helmet(h); dress(h,CS3,'MALL COP',(1.,.80,.15),size=.027); return h
def guard():
    h=man('asian',.1,'average','skin_young_asian_male.jpg','hair_short04',CS1,(.020,.020,.024),'eyes_brown.png','eyebrows_eyebrow006',{'head/head-rectangular':.4},{'eye-left-slit':.7,'eye-right-slit':.7,'eye-left-closure':.12,'eye-right-closure':.12}); dress(h,CS1,'SECURITY',(.95,.95,.95),size=.030); return h
def shopper(): return man('african',0.,'average','skin_young_african_female.jpg','hair_ponytail01','outfit_female_casualsuit01',(.80,.62,.08),brow='eyebrows_eyebrow004',base={'mouth-corner-puller':.4},fem=True,shoes=(.7,.7,.7))
def office(): return man('asian',.3,'average','skin_middleage_asian_male.jpg','hair_short01','outfit_male_elegantsuit01',(.16,.17,.20),base={'mouth-corner-puller':.35})
def gym(): h=FO.gymbro(); CR.finish(h); return h
MAKE=dict(o=border,c=cop,l=mallcop,u=guard,n=NA.nana,m=C2.mark,v=shopper,w=office,x=gym)
