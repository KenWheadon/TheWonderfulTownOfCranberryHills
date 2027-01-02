"""place.py : the Cranberry Hills skate park, all made in code: a half-pipe along X, open towards the camera (-Y), decks at both ends, a bench and a storm drain behind it.
prof(s): the curve, s metres along it from the middle. H(x): how high the surface is there."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix
import base, lrset as LS, food as FD, folk as FO, crowd as CR, troupe as TR, uniform as U, cust as CU, people as Q
from base import mat, box, boxes, mesh, lathe, tube, empty, link
from people import cloth, prim
from setpieces import text
V=Vector; pi=math.pi; FILL=70; AO=.75; EXPOSURE=.12; KIND={}; EYES=()
F,RR,W,DK=2.2,2.3,2.9,2.7; LIP=F+RR; L_=F+RR*pi/2; GZ=-.06      # flat half, radius, half width, deck length
BENCH=V((-.75,4.75,GZ)); SEAT=.44; DRAIN=V((1.55,6.6,GZ+.42)); DR=.46
def prof(s):
    """(x,z), normal (x,z)"""
    g=1 if s>=0 else -1; a=abs(s)
    if a<=F: return V((s,0,0)),V((0,0,1))
    q=(a-F)/RR
    if q<=pi/2: return V((g*(F+RR*math.sin(q)),0,RR*(1-math.cos(q)))),V((-g*math.sin(q),0,math.cos(q)))
    return V((g*LIP,0,RR+(a-L_))),V((-g,0,0))
def H(x,y=0.):
    a=abs(x)
    if abs(y)>W: return GZ
    if a<=F: return 0.
    if a<LIP: return RR-math.sqrt(max(0,RR*RR-(a-F)**2))
    return RR if a<LIP+DK else GZ
def normal(x,y=0.):
    a=abs(x)
    if abs(y)>W or a<=F or a>=LIP: return V((0,0,1))
    n=V((-(a-F)*(1 if x>0 else -1),0,RR-H(x))); return n.normalized()
def ply():
    m=bpy.data.materials.get('Skatelite')
    if m: return m
    m=FD.noisy('Skatelite',[(.30,(.40,.47,.52)),(.55,(.50,.57,.62)),(.75,(.58,.64,.68))],1.1,.42,.10,.001,6); return m
def pipe():
    n=26; X=[]; S=[-L_+2*L_*0]; 
    ss=[-L_+(L_-F)*i/n for i in range(n+1)]+[-F+2*F*i/8 for i in range(1,9)]+[F+(L_-F)*i/n for i in range(1,n+1)]; P=[prof(s)[0] for s in ss]; VV=[]; 
    for p in P: VV+=[(p.x,-W,p.z),(p.x,W,p.z)]
    o=mesh('pipe',VV,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P)-1)],ply()); FD.own(o.data)
    d=mat('Seam',(.10,.12,.13),.6)
    for s in(-F-1.8,-F-.02,0,F+.02,F+1.8):      # where the sheets meet
        p,nn=prof(s); t=V((nn.z,0,-nn.x)); q=[p+nn*.002+t*.006*k for k in(-1,1)]; mesh('seam',[(q[0].x,-W,q[0].z),(q[1].x,-W,q[1].z),(q[1].x,W,q[1].z),(q[0].x,W,q[0].z)],[(0,1,2,3)],d,False)
    blue=mat('ParkTeal',(.015,.26,.30),.5); cols=[mat('StripeA',(.90,.80,.55),.5),mat('StripeB',(.90,.33,.05),.5),mat('StripeC',(.62,.05,.06),.5)]; st=mat('Coping',(.72,.73,.75),.20,1.); dk=mat('DeckWood',(.36,.22,.11),.7)
    for g in(-1,1):
        pts=[prof(g*(F+(L_-F)*i/n))[0] for i in range(n+1)]+[V((g*(LIP+DK),0,RR))]
        for y in(-W,W):
            VV=[]; [VV.extend([(p.x,y,p.z),(p.x,y,GZ)]) for p in pts]; mesh('side',VV,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(pts)-1)],blue,False)
        k0=.10
        for j,c in enumerate(cols):
            VV=[]; r0,r1=RR+k0+.17*j,RR+k0+.17*j+.14
            for i in range(41):
                a=pi/2*i/40
                for r in(r0,r1): VV.append((g*(F+r*math.sin(a)),-W-.006,max(GZ,RR-r*math.cos(a))))
            mesh('stripe',VV,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(40)],c,False)
        boxes([((g*LIP,-W,RR-.05),(g*(LIP+DK),W,RR),0)],dk,'deck'); boxes([((g*(LIP+.02),-W+.001+i*.29,RR),(g*(LIP+DK),-W+.28+i*.29,RR+.006),0) for i in range(20)],dk,'planks')
        c=tube([(g*(LIP+.005),-W,RR+.004),(g*(LIP+.005),W,RR+.004)],.034,st,16,'coping')
        R=[]; 
        for z in(.55,1.05): R.append(tube([(g*(LIP+.35),W,RR+z),(g*(LIP+DK),W,RR+z),(g*(LIP+DK),-W,RR+z)],.022,st,10,'rail'))
        for x,y in[(LIP+.35,W),(LIP+1.5,W),(LIP+DK,W),(LIP+DK,0),(LIP+DK,-W)]: R.append(tube([(g*x,y,RR),(g*x,y,RR+1.05)],.022,st,10,'post'))
def bench():
    w=mat('BenchW',(.42,.15,.05),.5); i=mat('BenchI',(.02,.03,.03),.45,.6); e=empty('bench',tuple(BENCH)); it=[]
    for k in range(4): it.append(((-.95,-.24+.125*k,.40),(.95,-.135+.125*k,SEAT),0))
    for k in range(3): it.append(((-.95,.255+.02*k,.56+.125*k),(.95,.285+.02*k,.66+.125*k),0))
    for x in(-.80,.80): it+=[((x-.025,-.20,0),(x+.025,-.15,.40),1),((x-.025,.20,0),(x+.025,.25,.40),1),((x-.025,-.24,.37),(x+.025,.27,.40),1),((x-.025,.26,.40),(x+.025,.30,.90),1)]
    boxes(it,[w,i],'benchm',.006,e); return e
def drain():
    c=mat('DrainC',(.42,.40,.37),.9); dk=mat('Dark',(.002,.002,.002),1.); y=DRAIN.y; h=1.15; x0,x1=DRAIN.x-1.5,DRAIN.x+1.5; VV=[];n=40
    for j in range(n): a=2*pi*j/n; VV.append((DRAIN.x+DR*math.cos(a),y,DRAIN.z+DR*math.sin(a)))
    sq=[]
    for j in range(n): a=2*pi*j/n; k=1/max(abs(math.cos(a))/1.5,abs(math.sin(a))/.75); sq.append((DRAIN.x+k*math.cos(a),y,DRAIN.z+(.30 if math.sin(a)>0 else .0)*0+max(-(DRAIN.z-GZ),k*math.sin(a))))
    mesh('wall',VV+sq,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],c,False); box((x0,y+.0,DRAIN.z+.749),(x1,y+.35,DRAIN.z+.82),c,'cap',.01)
    tb=[]; [tb.extend([(DRAIN.x+DR*math.cos(2*pi*j/n),y,DRAIN.z+DR*math.sin(2*pi*j/n)),(DRAIN.x+DR*math.cos(2*pi*j/n),y+1.6,DRAIN.z+DR*math.sin(2*pi*j/n))]) for j in range(n)]; mesh('bore',tb,[(2*j,2*((j+1)%n),2*((j+1)%n)+1,2*j+1) for j in range(n)],mat('Bore',(.05,.045,.04),.9)); mesh('end',[(DRAIN.x-.6,y+1.6,DRAIN.z-.6),(DRAIN.x+.6,y+1.6,DRAIN.z-.6),(DRAIN.x+.6,y+1.6,DRAIN.z+.6),(DRAIN.x-.6,y+1.6,DRAIN.z+.6)],[(0,1,2,3)],dk,False)
    r=lathe([(DR,0),(DR+.07,0),(DR+.07,.06),(DR,.06)],mat('DrainR',(.30,.29,.27),.85),40,'ring',None,False); r.rotation_euler=(pi/2,0,0); r.location=(DRAIN.x,y,DRAIN.z)
def rules(at,turn=0,s=1.):
    """the sign. Its top edge is a good place to slide along"""
    e=empty('rules',at,turn); e.scale=(s,)*3; w,h=1.5,1.02; b=mat('RulB',(.93,.92,.87),.45); g=mat('RulG',(.02,.28,.14),.45); r=mat('RulR',(.72,.03,.03),.45); po=mat('RulP',(.55,.56,.58),.3,.9)
    box((-w/2,0,-h/2),(w/2,.03,h/2),g,'rb',.006,e); box((-w/2+.04,-.006,-h/2+.04),(w/2-.04,.002,h/2-.30),b,'rw',0,e)
    for s_,z_,z,c,x in(('SKATE PARK RULES',.125,.335,b,0),('1.  WEAR A HELMET',.115,.07,g,-.62),('2.  TAKE TURNS',.115,-.13,g,-.62),('3.  NO FOOD',.135,-.345,r,-.62)):
        t=text(s_,(0,0,0),z_,c); t.parent=e; bpy.context.view_layer.update(); t.location=(x+(t.dimensions.x/2 if x else 0),-.010,z)
    for x in(-.55,.55): box((x-.03,.03,-2.2),(x+.03,.08,h/2-.02),po,'rp',.004,e)
    return e
def park(R,sun=None,trees=True,sign=True,near=()):
    sc=LS.sky(R.res,R.spp,sun=sun or V((-.34,-.72,.60)).normalized(),energy=4.2,clouds=.50); gr=FD.noisy('ParkPath',[(.30,(.20,.19,.18)),(.55,(.27,.26,.245)),(.75,(.33,.32,.30))],.9,.9,.3,.002,6)
    o=mesh('path',[(-40,-30,GZ),(40,-30,GZ),(40,7.6,GZ),(-40,7.6,GZ)],[(0,1,2,3)],gr,False); FD.own(o.data); ga=FD.noisy('Lawn',[(.30,(.045,.085,.014)),(.55,(.085,.14,.024)),(.75,(.14,.20,.045))],2.2,.95,.8,.02,8); o=mesh('lawn',[(-60,7.6,GZ),(60,7.6,GZ),(60,70,GZ+2.5),(-60,70,GZ+2.5)],[(0,1,2,3)],ga,False); FD.own(o.data)
    for g in(-1,1): o=mesh('lawn2',[(g*11.5,-60,GZ+.01),(g*70,-60,GZ+.01),(g*70,40,GZ+.01),(g*11.5,40,GZ+.01)],[(0,1,2,3)],ga,False); FD.own(o.data)
    pipe(); bench(); drain(); st=mat('FenceM',(.10,.16,.13),.5,.6)
    for x in range(-16,17,2): tube([(x,8.6,GZ),(x,8.6,1.5)],.03,st,8,'fp')
    for z in(.35,1.45): tube([(-16,8.6,z),(16,8.6,z)],.022,st,8,'fr')
    if sign:
        LS.panel([('CRANBERRY HILLS',.34,.24,(1,.86,.45)),('SKATE PARK',.52,-.28,(.96,.94,.88))],(-.1,9.2,3.35),4.5,1.35,(.10,.05,.20))
        for x in(-1.9,1.7): box((x-.06,9.24,GZ),(x+.06,9.36,2.7),st,'bp')
    if trees:
        r=random.Random(5)
        for i,(x,y) in enumerate([(-9,13),(-5.2,15),(-1.5,17),(2.8,15.5),(6.6,13.5),(10.5,14),(-13,15),(14.5,16),(-17,18),(18.5,19)]): base.put('tree_small_02' if i%2 else 'island_tree_02',(x,y,GZ+.1),r.uniform(0,360),r.uniform(1.15,1.6))
        for i,(x,y) in enumerate([(13,-9),(15,-4.5),(13.5,-.5),(15.5,3.5),(13.5,7),(19,-7),(20,1),(-13,-8),(-15,-3),(-13.5,2),(-15.5,7),(-20,-5),(-20,4)]): base.put('island_tree_02' if i%2 else 'tree_small_02',(x,y,GZ),r.uniform(0,360),r.uniform(1.15,1.55))
        for i in range(26): base.put('shrub_03',(-15+1.2*i+r.uniform(-.2,.2),8.9+r.uniform(0,.5),GZ),r.uniform(0,360),r.uniform(1.2,2.0),part=None) if i%1==0 else None
def build(R,**k): park(R,**k)
# ------------------------------------------------------------------ the people
def pads(h,c=(.02,.02,.024),shell=(.80,.80,.80)):
    """knee, elbow and wrist guards"""
    B=h.rig.data.bones; m=Q.fabric('PadC',c,.8,400,.2); s=mat('PadS%.2f'%sum(shell),shell,.3,Coat_Weight=.6)
    for S in('Left','Right'):
        k=B[S+'Leg'].head_local; h.rigid(S+'Leg',[prim('sph',V((k.x,k.y-.030,k.z-.005)),(.145,.110,.20),m,seg=20),prim('sph',V((k.x,k.y-.060,k.z+.005)),(.105,.075,.125),s,seg=20)],'knee'+S)
        e=B[S+'ForeArm'].head_local; g=(B[S+'Hand'].head_local-e).normalized(); h.rigid(S+'ForeArm',[prim('sph',e+V((0,.018,0))+g*.01,(.15,.105,.105),m,seg=20),prim('sph',e+V((0,.040,0))+g*.005,(.085,.060,.075),s,seg=20)],'elbow'+S)
def strap(h):
    from setpieces import curves
    sk=h.sk; c=V(h.sk_mouth); z0=sk['top']-.085; P=[(sx*(sk['w']+.006),c.y+.085,z0) for sx in(-1,1)]; q=[P[0],(-sk['w']*.93,c.y+.075,c.z-.005),(-.030,c.y+.035,c.z-.072),(.030,c.y+.035,c.z-.072),(sk['w']*.93,c.y+.075,c.z-.005),P[1]]; h.weld('strap',curves([(q,False)],.0045,mat('Strap',(.015,.015,.018),.7),'strap',2),'Head')
def skater(kind):
    if kind=='man':     # thin, sixty, reads every sign
        h=U.man('caucasian',.85,'average','skin_old_caucasian_male.jpg',None,'outfit_male_casualsuit03',(.72,.66,.42),'eyes_blue.png','eyebrows_eyebrow001',{'head/head-oval':.6,'nose/nose-scale-vert-incr':.5,'neck/neck-scale-vert-incr':.4},{'mouth-corner-puller':-.15}); CR.specs(h,mat('SpecM',(.35,.22,.05),.3,.8),.022,.0016,.9); col=(.90,.88,.80); pc=(.90,.88,.80)
    elif kind=='bro':
        h=FO.Folk(dict(CR.base,shape={**FO.fem('african',.15),'head/head-oval':.4},expression_set='african',skin='skin_young_african_female.jpg',eye_colour='eyes_brown.png',eyebrows='eyebrows_eyebrow004',hair='hair_ponytail01',dress=[('outfit_female_casualsuit02',cloth((.80,.30,.05)),None),('shoes_shoes05',None,None)])); CR.finish(h); TR.slim(h); col=(.95,.42,.05); pc=(.95,.42,.05)
    else:               # large, and worried about everything
        h=U.man('asian',.45,'max','skin_middleage_asian_male.jpg','hair_short02',U.CS1,(.10,.24,.50),'eyes_brown.png','eyebrows_eyebrow008',{'head/head-round':.6,'stomach/stomach-pregnant-incr':.7},{'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4}); CU.tache(h,(.02,.014,.010)); col=(.08,.30,.62); pc=(.08,.30,.62)
    U.helmet(h,col)
    o=h.parts['helmet']; x=o.data.materials[0].copy(); x.name='Helmet_'+kind; x.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*col,1); o.data.materials[0]=x
    strap(h); pads(h,shell=pc); h.TALL=1.; return h
def taco(): h=TR.guy(True,True); h.TALL=1.; [setattr(h.parts['feet'],'hide_render',True)]; return h
def rat():
    import rat as RT
    return RT.rat()
MAKE=dict(t=taco,m=lambda:skater('man'),b=lambda:skater('bro'),d=lambda:skater('dude'),f=rat)
