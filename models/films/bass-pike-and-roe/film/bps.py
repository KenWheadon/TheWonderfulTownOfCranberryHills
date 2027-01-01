# BASS, PIKE & ROE, a commercial. Mr. Finley's office, his kart, and Shrimp Detective as baked meshes. Fire is painted on afterwards by fx.py, the words by supers.py.
import os
SRC=open('~/w/onfire.py').read().split('# ================= shots')[0];exec(SRC)
from kart import *
kmats();KT=Kart();EXPO=.35
def mk(name,g,age,race,items,skin,mus=.5,wt=.5,**k):
    it={'low-poly':dict(rough=.08,coat=1),'eyelashes01':{},'teeth_front':{},'tongue01':{}};it.update(items);return Actor(name,dict(gender=g,age=age,muscle=mus,weight=wt,race=dict(caucasian=race[0],african=race[1],asian=race[2])),items=it,skin=skin+'.jpg',**k).init()
HU=mk('big',1,.58,(1,0,0),{'male_casualsuit05':dict(rough=.9,tint=(.72,.74,.70)),'eyebrow001':{},'short01':dict(tint=(.6,.42,.28),rough=.5),'shoes01':dict(rough=.4)},'skin_middleage_caucasian_male',mus=.55,wt=.92)
WI=mk('lady',0,.7,(1,0,0),{'female_casualsuit02':dict(rough=.85,tint=(.75,.82,.88)),'eyebrow006':{},'bob01':dict(tint=(.75,.62,.45),rough=.45),'shoes02':dict(rough=.3)},'skin_middleage_caucasian_female')
# ---- Shrimp Detective, the spaghetti and the book (bake_bps.py)
BK={}
for n in 'read peer aim line pile book'.split():
    with bpy.data.libraries.load(f'~/w/baked/{n}.blend') as(a,b):b.objects=list(a.objects)
    for o in b.objects:sc().objects.link(o);o.pass_index=1 if n=='pile' and 'meat' not in o.name and 'sauce' not in o.name else 0
    BK[n]=[(o,o.matrix_world.copy()) for o in b.objects]
def bk(n,x,y,z=0,yaw=0,s=1):
    M=T3(x,y,z,yaw)@Matrix.Scale(s,4)
    for o,m in BK[n]:o.matrix_world=M@m;o.hide_render=False
    return M
# the same people moving (move_bps.py, spag_bps.py): a mesh per part and where its points are in every picture
import numpy as np
MV={};MVD={}
for n in 'read evid line spag'.split():
    if not os.path.exists(f'~/w/baked/mv/{n}.blend'):MV[n]=[];continue      # only before pts.py and spag_bps.py have run
    with bpy.data.libraries.load(f'~/w/baked/mv/{n}.blend') as(a,b):nn=list(a.objects);b.objects=list(nn)
    for o in b.objects:sc().objects.link(o);o.pass_index=1 if 'runner_spag' in o.name else 0
    MV[n]=list(zip(b.objects,nn))
def mv(n,t,x,y,z=0,yaw=0,s=1,hide=()):
    """clip n at second t, standing at x,y,z"""
    M=T3(x,y,z,yaw)@Matrix.Scale(s,4)
    if n not in MVD:
        MVD.clear();d=np.load(f'~/w/baked/mv/{n}.npz');MVD[n]={k:d[k] for k in d.files}
    for o,nm in MV[n]:
        A_=MVD[n][nm];f=min(len(A_)-1,max(0,round(t*FPS)));o.data.vertices.foreach_set('co',A_[f].ravel());o.data.update();o.matrix_world=M;o.hide_render=any(h in o.name for h in hide)
    return M
def T3(x,y,z,yaw=0,pitch=0,roll=0):return Matrix.Translation((x,y,z))@Matrix.Rotation(D2(yaw),4,'Z')@Matrix.Rotation(D2(pitch),4,'X')@Matrix.Rotation(D2(roll),4,'Y')
# ---- paper that burns from a point: img, width, height, where it starts
def burner(name,img,w,h,c,both=True):
    m=mat(name,TX+img,rough=.8);nt=m.node_tree;L=nt.links.new;N=nt.nodes.new;b=nt.nodes['Principled BSDF'];co=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9/max(w,.3);n.inputs['Detail'].default_value=5
    d=N('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=(*c,0);L(co.outputs['Object'],d.inputs[0]);L(co.outputs['Object'],n.inputs['Vector'])
    a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.55*w;L(n.outputs['Fac'],a.inputs[0]);L(d.outputs['Value'],a.inputs[2]);k=N('ShaderNodeValue');s=N('ShaderNodeMath');s.operation='SUBTRACT';L(a.outputs[0],s.inputs[0]);L(k.outputs[0],s.inputs[1])
    g=N('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=0;L(s.outputs[0],g.inputs[0]);L(g.outputs[0],b.inputs['Alpha']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.035*w;r.inputs[2].default_value=0;r.inputs[3].default_value=0;r.inputs[4].default_value=14;L(s.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.24,.03,1)
    y=N('ShaderNodeMapRange');y.inputs[1].default_value=.01*w;y.inputs[2].default_value=.17*w;L(s.outputs[0],y.inputs[0]);q=N('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.02,.012,.01,1);q.color_ramp.elements[1].color=(1,1,1,1);L(y.outputs[0],q.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;src=b.inputs['Base Color'].links[0].from_socket;L(src,x.inputs[6]);L(q.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color'])
    o=quad(name,[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],m);o.pass_index=2
    def go(v):k.outputs[0].default_value=.55*w*.35+v*w       # v: radius of the hole in sheet widths
    return o,go
def page(fn,w,h,bg,items,rows=None,seed=3):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);q=random.Random(seed)
    for x,y,t,sz,c in items:d.text((x,y),t,font=font(sz),fill=c,anchor='mm')
    for y in rows or []:
        x=w*.1
        while x<w*.88:k=min(q.uniform(.03,.13)*w,w*.9-x);d.rectangle((x,y,x+k,y+h*.009),fill=(120,120,124));x+=k+w*.018
    return im,d
INK=(30,30,34);RED=(176,28,18);CRM=(240,237,228)
im,d=page('',2400,1100,(244,238,222),[(1200,430,'BASS, PIKE & ROE',212,(24,44,84)),(1200,800,'THE PAPERWORK PEOPLE',120,RED)]);d.rectangle((50,50,2350,1050),outline=(24,44,84),width=18);im.save(TX+'banner.png')
im,d=page('',1000,1414,CRM,[(500,170,'DIVORCE',190,INK),(500,300,'PAPERS',110,INK)],[430+i*48 for i in range(14)]);d.line((100,1290,450,1290),fill=INK,width=5);d.line((550,1290,900,1290),fill=INK,width=5);im.save(TX+'divorce.png')
im,d=page('',1240,920,(188,156,108),[]);t=Image.new('RGBA',(1100,300),(0,0,0,0));e=ImageDraw.Draw(t);e.rectangle((10,10,1089,289),outline=(*RED,255),width=18);e.text((550,150),'EVIDENCE',font=font(200),fill=(*RED,255),anchor='mm');t=t.rotate(6,expand=True,resample=Image.BICUBIC);im.paste(t,(60,250),t);d.line((620,0,620,920),fill=(176,136,76),width=7);im.save(TX+'evidence.png')
im,d=page('',1000,1414,CRM,[(500,140,'PAPERWORK',130,INK)],[260+i*48 for i in range(20)]);im.save(TX+'pw.png')
DV,DVK=burner('divorce','divorce.png',.30,.424,(.02,-.10));EV,EVK=burner('evidence','evidence.png',.66,.49,(0,.02))
# the banner, whole and torn
bm=mat('banner',TX+'banner.png',rough=.85);BW,BH=4.4,2.02
BAN=quad('ban',[(-BW/2,0,-BH/2),(BW/2,0,-BH/2),(BW/2,0,BH/2),(-BW/2,0,BH/2)],bm)
def torn():
    q=random.Random(4);n=44;vs=[];fs=[];uv=[];U=lambda p:(p[0]/BW+.5,p[2]/BH+.5)
    R_=[(1.02 if i%2 else .74)*q.uniform(.86,1.12) for i in range(n)]
    for i in range(n):
        a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);k=min(BW/2/max(1e-6,abs(c)),BH/2/max(1e-6,abs(s)));r=min(R_[i]*(1.15 if abs(c)>.5 else .80),k*.93);vs+=[(c*k,0,s*k),(c*(k+r)/2,-.05*q.random(),s*(k+r)/2),(c*r,-.10-.12*q.random(),s*r)]
    for i in range(n):
        j=(i+1)%n
        for a in(0,1):fs.append((3*i+a,3*j+a,3*j+a+1,3*i+a+1))
    T_=[]
    for i in range(0,n,2):            # flaps blown towards us
        j=(i+2)%n;a=2*math.pi*(i+1)/n;b=len(vs);p,r=Vector(vs[3*i+2]),Vector(vs[3*j+2]);f=(p+r)/2+Vector((.16*math.cos(a),-q.uniform(.25,.5),.16*math.sin(a)));vs+=[tuple(p),tuple(r),tuple(f)];fs.append((b,b+1,b+2))
    return new('torn',vs,fs,bm,False,uv=None),vs,fs
TORN,tv,tf=torn();u_=TORN.data.uv_layers.new();i_=0
for p in TORN.data.polygons:
    for l in p.loop_indices:c=TORN.data.vertices[TORN.data.loops[l].vertex_index].co;u_.data[l].uv=(c.x/BW+.5,c.z/BH+.5)
q=random.Random(7);SCR=[]
for i in range(26):
    s=q.uniform(.05,.16);o=new('scrap',[(-s,-s*.5,0),(s*.8,-s*.7,.02),(s,s*.6,0),(-s*.3,s,.03)],[(0,1,2,3)],bm,uv=[(a_,b_) for a_,b_ in((.1,.1),(.2,.1),(.2,.2),(.1,.2))]);SCR.append((o,q.uniform(-1.5,1.5),q.uniform(-1.6,-.3),q.uniform(-.9,1.2),q.uniform(0,6),q.uniform(-9,9)))
# paperwork, in piles
edge=mat('edge',color=(.66,.64,.58),rough=.9);pwm=mat('pw',TX+'pw.png',rough=.85)
def stack(x,y,z,h,seed):
    q=random.Random(seed);O=[];k=0;n=int(h/.012)
    for i in range(n):
        a=q.uniform(-.07,.07);dx,dy=q.uniform(-.012,.012),q.uniform(-.012,.012);o=box('pl',-.112,.112,-.158,.158,0,.0105,edge if i%5 else mat('edgeb',color=(.58,.53,.42),rough=.9) if i==0 else edge);o.matrix_world=Matrix.Translation((x+dx,y+dy,z+i*.012))@Matrix.Rotation(a,4,'Z');O.append(o)
    t=quad('plt',[(-.112,-.158,0),(.112,-.158,0),(.112,.158,0),(-.112,.158,0)],pwm);t.matrix_world=Matrix.Translation((x,y,z+n*.012))@Matrix.Rotation(.05,4,'Z');O.append(t);return O
ST_=[stack(-.42,-.62,.752,.50,1),stack(.42,-.62,.752,.58,2),stack(-.68,-.50,.752,.30,3),stack(.70,-.55,.752,.34,4)]
ashm2=noise_mat('ashp',(.035,.033,.032),(.085,.08,.078),150,1,1);ASH=[]
for i,(x,y,r,h) in enumerate(((-.42,-.62,.19,.07),(.42,-.62,.21,.085),(-.68,-.50,.13,.05),(.70,-.55,.14,.05))):
    q=random.Random(i);n=40;m_=9;vs=[(x+r*(j/m_)*(1+.14*math.sin(3*a+i)+.09*math.sin(7*a))*math.cos(a),y+r*.8*(j/m_)*(1+.14*math.sin(3*a+i)+.09*math.sin(7*a))*math.sin(a),.752+h*(1-(j/m_)**1.5)*q.uniform(.8,1.15)) for j in range(1,m_+1) for a in(2*math.pi*k/n for k in range(n))];c=len(vs);vs.append((x,y,.752+h));ASH.append(new('ash',vs,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(m_-1) for k in range(n)]+[(c,k,(k+1)%n) for k in range(n)],ashm2,True))
# his tie, for the top of the spaghetti
tx_=Image.new('RGB',(256,256),(38,40,78));d=ImageDraw.Draw(tx_)
for i in range(-256,512,44):d.line((i,256,i+256,0),fill=(196,194,206),width=13)
tx_.save(TX+'tie.png');tm=mat('tie',TX+'tie.png',rough=.6,sheen=.2)
def tie():
    P=[(-.20,.05,-.03),(-.13,.02,.045),(-.05,.0,.085),(.02,-.03,.09),(.09,-.08,.05),(.13,-.13,-.02),(.15,-.17,-.10)];W_=[.018,.020,.024,.030,.038,.044,.002];vs=[];uv=[]
    for (x,y,z),w in zip(P,W_):vs+=[(x-w*.4,y-w,z),(x+w*.4,y+w,z+.004)]
    F_=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(6)];o=new("tie",vs,F_,tm,True,uv=[(k%2*.35,(k//2)*.28) for f in F_ for k in f]);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.006;m=o.modifiers.new('u','SUBSURF');m.levels=m.render_levels=2;return o
TIE=tie();TIE.pass_index=0
star=emis(mat('star',color=(1,.9,.5)),(1,.72,.25),9);vs=[(0,0,0)]
for i in range(18):a=math.pi*i/9;r_=.16 if i%2 else .05;vs.append((r_*math.cos(a),0,r_*math.sin(a)))
STAR=new('star',vs,[(0,i+1,(i+1)%18+1) for i in range(18)],star)
PSET=list(G.leaves.users_collection and [o for o in bpy.context.scene.objects if o.name.split('.')[0] in('leaves','pot','soil')])
XTRA=[DV,EV,BAN,TORN,TIE,STAR]+[s[0] for s in SCR]+[o for L in ST_ for o in L]+ASH+[o for v in BK.values() for o,_ in v]+[o for v in MV.values() for o,_ in v]
DESK=[o for o in OFFICE if o.name.split('.')[0] in('dt','dp','dl','mon','m','ms','mb','mq') and o.type=='MESH' and abs((o.matrix_world@Vector(o.bound_box[0])).x)<1.0 and (o.matrix_world@Vector(o.bound_box[0])).y<0]
HERO=(.95,.55);HB=(1.20,1.30);HY=-24         # where the next client waits, all through the film
FZ=[None]
def scene(t,mins=52,stacks=1,ashes=0,hero='read',ev=0,boss_=True,couple=False,fin=True,kart=False,dim=.78,at=HB,yaw=HY):
    start(fire=1,dim=dim,cup=0,mins=mins,fin=fin,boss=boss_,dave=True);FZ[0]=None
    for o in XTRA+TRAY+PSET:o.hide_render=True
    for o in G.mon.children:o.hide_render=True
    G.con.hide_render=True;KT.show(kart);HU.show(couple);WI.show(couple);dave(t,typing=True)
    for o in bpy.context.scene.objects:
        if o.name.startswith('stk'):o.hide_render=True
    if stacks:[setattr(o,'hide_render',False) for L in ST_ for o in L]
    for o in ASH:o.matrix_world=Matrix.Identity(4);o.hide_render=not ashes
    if hero:
        M=mv(*(hero if hero!='read' else ('read',t)),*at,0,yaw,hide=('revolver',) if hero[0]=='evid' and t<2.3 else ())
        if 1:EV.hide_render=False;EV.matrix_world=M@Matrix.Translation((0,-.40,1.46))@Matrix.Rotation(D2(90-8),4,'X');EVK(ev)
        return M
def rcam(loc,tgt,lens,roll=0,focus=None,fs=5,t=0,shake=0):
    cam(loc,tgt,lens,focus=focus,fs=fs,t=t,shake=shake);CAM.rotation_euler=(CAM.rotation_euler.to_matrix()@Matrix.Rotation(D2(roll),3,'Z')).to_euler()
def finup(t,x=0,y=.0,yaw=0,lean=8,look=(0,2),tw=0,**k):FN.put(x,y,yaw,lean=lean+1.2*math.sin(t*7),look=look,twist=tw)
# ================= shots
def s_name(t):
    scene(t,mins=51,stacks=0,hero=None,boss_=False);DA.show(False)
    for o in DESK+[o for o in OFFICE if o.name.split('.')[0] in('plate','plb','mug')]:o.hide_render=True
    HT=.16;u=t-HT;y=max(-2.35,-1.0-8.0*(t-.04)) if u<.15 else -2.35-.10*(t-.31);K=T3(.02,y,.62+.03*math.sin(t*9),0,-6,4*math.sin(t*3));KT.show(True);KT.at(K,t*9,-8)
    FN.put(0,.235,0,z=.265-FN.pz,lean=-4,look=(0,15),legs=(-80,40));M=K@FN.arm.matrix_world;FN.arm.matrix_world=M;FN.inv=M.inverted();FN.ri=FN.inv.to_3x3()
    for q,g in(('l',1),('r',-1)):FN.rot('thigh_'+q,x=-80,y=-11*g);FN.rot('calf_'+q,x=36)
    K3=K.to_3x3();FN.hand('l',KT.rim(.15)+K3@Vector((.012,.085,.035)),d=K3@Vector((-.12,-1,-.18)),curl=48,thumb=25,pole=(1.1,.35,-.7),tw=20);FN.hand('r',K@Vector((-.50,-.12,1.16)),d=(-.45,-.35,.85),curl=6,pole=(-1,.3,-.5));FN.done(t,'f1',.20,open=.85 if .25<t<1.5 else .1)
    if u<0:BAN.hide_render=False;BAN.location=(0,-1.62,1.55);FN.show(False);KT.show(False)
    else:
        TORN.hide_render=False;TORN.location=(0,-1.62,1.55);v=1-math.exp(-3*u)
        for o,x,yy,z,ph,w in SCR:
            x=math.copysign(.75+abs(x)*.6,x);o.hide_render=False;o.location=(x*(.6+.7*v),-1.7+yy*v*1.1,1.5+z*v*.9-.5*u*u);o.rotation_euler=(ph+w*u,ph*2+w*.7*u,ph)
    burning(t,1,1.3);rcam((0,-4.25,1.74),(0,-1.9,1.48),21,roll=-5*min(1,max(0,u)*5),focus=(0,-2.3,1.5),fs=9,t=t)
def s_offer(t):
    scene(t,mins=52);a=ss(.0,.2,t);finup(t,0,.02,0,lean=16-5*math.sin(math.pi*min(1,max(0,(t-1.02)/.30))),look=(0,15))
    for k,g in(('l',1),('r',-1)):FN.hand(k,(.42*g,-.52,(1.36 if g>0 else 1.28)+.32*(1-a)+.16*math.sin(math.pi*min(1,max(0,(t-1.02)/.26)))),d=(0,-1,-.1),curl=6,pole=(g,.5,-.2))
    say='f2';FN.done(t,say,.05);burning(t,1,1.2);boss(t,x=-1.25,y=.75,yaw=32,look=(0,4),arms='clasp');rcam((.10,-1.95,1.36),(.06,0,1.40),20,roll=8,focus=(0,-.2,1.5),fs=9,t=t)
def s_ash(t):
    b=ss(.35,.75,t);scene(t,mins=53,stacks=t<.74,ashes=t>=.45);finup(t,0,.02,0,lean=14,look=(0,24))
    for k,g in(('l',1),('r',-1)):FN.hand(k,(.42*g,-.52,(1.36 if g>0 else 1.28)-.42*b),d=(0,-1,-.1),curl=6,pole=(g,.5,-.2))
    FN.done(t,open=.15);burning(t,1,1.3);boss(t,x=-1.25,y=.75,yaw=32,look=(0,10),arms='clasp')
    FZ[0]=Vector((0,-.80,1.1))
    g_=ss(.28,.72,t);A_=Matrix.Translation((0,0,.752))@Matrix.Diagonal((1,1,max(.05,ss(.45,.8,t)),1))@Matrix.Translation((0,0,-.752))
    for o in ASH:o.matrix_world=A_
    for L in ST_:
        for i,o in enumerate(L):
            o.pass_index=1
            if t<.74 and (i+1)/len(L)>1-g_:o.hide_render=True
    if .05<t<.95:
        for x,y,h_ in((-.42,-.62,.50),(.42,-.62,.58),(-.68,-.50,.30),(.70,-.55,.34)):
            for j in range(4):fx('pfire',(x,y-.17,.78+h_*(1-.8*g_)*j/3),2.2*ss(.05,.3,t)*(1-ss(.7,.95,t)),None,w=.13)
    rcam((0,-2.25,1.16),(0,-.2,1.24),24,roll=0,focus=(0,-.5,1.1),fs=9,t=t)
DVC=Vector((-.52,-.46,1.34))
def s_div(t):
    k=ss(.95,1.7,t);scene(t,mins=55,stacks=0,ashes=1,couple=True,boss_=False);finup(t,.02,-.02,0,lean=8,look=(-34,4),tw=-22);n=Vector((.20,-1,.06)).normalized();rt=Vector((0,0,1)).cross(n).normalized();up=n.cross(rt);DV.hide_render=False;DV.matrix_world=Matrix.Translation(DVC)@Matrix((rt,up,n)).transposed().to_4x4();DVK(-.2+1.9*k)
    FN.hold('r',DVC+rt*.13+up*.02,d=(-.8,-.5,.2),tw=30,curl=30,thumb=18,pole=(-.6,.5,-.8));FN.hand('l',(.46,-.46,1.30+.1*ss(1.1,1.4,t)),d=(.35,-.5,.8),curl=6,pole=(1,.3,-.6));FN.done(t,'f3' if t<1.3 else 'f4',.05 if t<1.3 else 1.32,open=.5 if 1.35<t else 0)
    for a,x,y,yaw,lk in((WI,-1.16,-.50,22+10*ss(1.8,2.1,t),(14+26*ss(1.9,2.2,t),4)),(HU,-.98,.16,24,(8-52*ss(2.0,2.3,t),6))):a.put(x,y,yaw,look=lk,lean=2);a.sides()
    m=ss(1.7,2.0,t);dn=ss(1.45,1.9,t);WI.hand('l',(DVC-rt*.17-up*.12).lerp(Vector((-.80,-.52,1.02)),dn),d=(.75,.1,.45-.9*dn),curl=36-16*dn,thumb=14,pole=(.5,-.5,-1))
    WI.apply(talkface(None,t,0,1,browInnerUp=.7,eyeWide=.3+.4*m,mouthFrown=.3));HU.apply(talkface(None,t,0,2,browInnerUp=.9,eyeWide=.3+.5*m,jawOpen=.10*m))
    if .9<t<1.8:fx('pfire',DVC+up*(-.1+.2*k),1.2*ss(.9,1.1,t),None,w=.05+.08*k)
    burning(t,1,1.3);rcam((-.50,-2.35,1.46),(-.50,-.1,1.42),27,roll=-7,focus=DVC,fs=8,t=t)
def s_print(t):
    scene(t,mins=57,stacks=0,ashes=1);finup(t,0,-.14,0,lean=26,look=(0,22+8*ss(.0,.2,t)-8*ss(.9,1.1,t)));rc=ss(.62,.95,t)*(1-.7*ss(1.25,1.6,t));FN.hand('r',(-.24+.12*rc,-.80-.20*rc,1.27-.13*rc),d=(.35+.1*rc,-.85,-.45-.25*rc),curl=26-18*rc,pole=(-1,.4,-.4));FN.hand('l',(.38,-.62,.82),d=(-.2,-1,-.1),curl=10);FN.done(t,'f5',.05,open=.6 if t>.95 else 0,gaze=(0,10));burning(t,1,1.3);boss(t,x=-1.25,y=.75,yaw=32,look=(0,4),arms='clasp');rcam((.05,-1.50,1.34),(.02,-.3,1.36),22,roll=6,focus=(0,-.5,1.4),fs=9,t=t)
BANG=3.55;SW=BANG+.04
FLASH=bpy.data.objects.new('flash',bpy.data.lights.new('flash','POINT'));sc().objects.link(FLASH);FLASH.data.color=(1,.72,.38);FLASH.data.shadow_soft_size=.06;XTRA.append(FLASH)
def s_evid(t):
    h=ss(.75,1.55,t);d=ss(1.7,2.2,t);gone=t>2.15;up=ss(2.45,2.80,t);sp=t>=SW;scene(t,mins=59,stacks=0,ashes=1,hero=('evid',t-1/FPS if BANG<=t<BANG+.04 else t),ev=-.25+.66*h+.9*d,fin=not sp,boss_=False,at=HERO,yaw=HY+(-78-HY)*ss(2.16,2.62,t))
    c=Vector((.77,.17,1.46))
    if gone:EV.hide_render=True
    if not sp:
        finup(t,-.28,.02,0,lean=6-4*up,look=(34,14),tw=26);L=lambda a,b,u:tuple(Vector(a).lerp(Vector(b),u));dn=ss(2.05,2.35,t)
        FN.hand('l',L(L(c+Vector((-.22,-.10,.02)),(.20,-.36,1.22),dn),(.06,-.40,1.46),up),d=L((.8,.15,.2),(.1,-.1,1),up),curl=12-6*up,pole=L((.4,-.6,-.9),(1,.3,-.7),up))
        FN.hand('r',L((-.62,-.36,1.10),(-.62,-.40,1.46),up),d=L((-.3,-.8,.3),(-.1,-.1,1),up),curl=10-4*up,pole=L((-1,.4,-.6),(-1,.3,-.7),up))
        FN.done(t,'f6',.05,open=.55 if .75<t<1.2 else .35*up);burning(t,1,1.1)
        if .7<t<2.2:fx('pfire',c+Vector((0,-.03,.05)),1.1*(1-ss(2.,2.2,t)),None,w=.12)
    else:pile(t-SW,-.18,-.50,.752,.72)
    mz=Vector((.13,.40,1.50))
    if BANG<=t<BANG+.085:          # at the end of the barrel, wherever the kick has put it
        g=next(o for o,nm in MV['evid'] if 'revolver' in nm);V_=[g.matrix_world@v.co for v in g.data.vertices];x0=min(v.x for v in V_);E_=[v for v in V_ if v.x<x0+.01];mz=sum(E_,Vector())/len(E_)+Vector((-.05,-.02,0))
    if BANG<=t<BANG+.085:STAR.hide_render=False;STAR.matrix_world=Matrix.Translation(mz)@Matrix.Rotation(t*40,4,'Y')@Matrix.Scale(1.15 if t<BANG+.03 else .8,4);FLASH.hide_render=False;FLASH.location=mz+Vector((-.08,-.1,0));FLASH.data.energy=45 if t<BANG+.03 else 20
    if BANG+.04<t<BANG+.9:fx('smoke',mz,.5*(1-ss(.3,.9,t-BANG)),None)
    if BANG+.03<=t<BANG+.12:fx('spark',Vector((-.22,-.12,1.40)),1,None)
    rcam((.18,-2.45,1.44),(.18,0,1.33),31,focus=(.1,-.1,1.4),fs=8,t=t,shake=.5*math.exp(-9*(t-BANG)) if t>=BANG else 0)
def pile(t,x,y,z,s=.72,k=1.):
    mv('spag',t,x,y,z,0,s);top0=Vector((x,y,z+.30*s));k_=ss(.28,.80,t);top=Vector((-.17,-.12,1.56)).lerp(top0,k_);FZ[0]=top;TIE.hide_render=False
    u=min(max(0,t-.06),.90);w=u/.90;rest=Vector((x+.02,y-.19*s/.72,z+.33*s));p0=Vector((-.17,-.24,1.40));v0=(rest.z-p0.z+4.9*.81)/.90;p=p0.lerp(rest,w);p.z=p0.z+v0*u-4.9*u*u
    if t>.96:p.z+=.03*abs(math.sin((t-.96)*13))*math.exp(-9*(t-.96))
    TIE.matrix_world=Matrix.Translation(p)@Matrix.Rotation(-1.1+(1-w)*5,4,'Z')@Matrix.Rotation(.62+(1-w)*7.5,4,'Y')@Matrix.Scale(1.35,4)
    f=lambda q:1+.22*math.sin(t*17+q)+.16*math.sin(t*29.3+2.1*q)
    for l,p,e,q in zip(FL_,((0,.05,.62),(.30,-.25,.2),(-.30,-.25,.2)),(11,3.0,3.0),(0,2,4)):l.location=top+Vector(p);l.data.energy=e*f(q);l.hide_render=False
    fx('fire',top,k)
def s_line(t):
    scene(t,mins=59.5,stacks=0,ashes=0,hero=None,fin=False,boss_=False);mv('line',t,.52,.10,0,-6);pile(t+1.31,-.18,-.50,.752,.72);rcam((.18,-1.72,1.36),(.16,0,1.34),27,focus=(.42,-.1,1.5),fs=7)
def s_book(t):
    scene(t,mins=60,stacks=0,ashes=0,hero=None,fin=False,boss_=False);DA.show(False);u_=ss(.95,1.20,t);boss(t,x=.86,y=.55,yaw=-8,look=(-34*(1-u_),14-12*u_),say='b1',off=.25,arms='clasp');pile(t+4,-.24,-.48,.752,.72);bk('book',.34-1.5*.62*math.cos(D2(7)),-.66-1.5*.62*math.sin(D2(7)),.752,7,.62)
    for o in bpy.context.scene.objects:
        if o.name.split('.')[0] in('mug',):o.hide_render=True
    rcam((.06,-2.25,1.24),(.08,-.2,1.13),29,focus=(.2,-.6,1.0),fs=8,t=t)
SHOTS=[('name',1.9,s_name),('offer',2.1,s_offer),('ash',1.4,s_ash),('div',2.9,s_div),('print',1.9,s_print),('evid',4.9,s_evid),('line',2.75,s_line),('book',2.1,s_book)]
TAIL=open('~/w/onfire.py').read();TAIL=TAIL[TAIL.index('ED=[];f0=0'):]
TAIL=TAIL.replace("fz=pr(FN.fh.H@Vector((0,0,.1))) if hasattr(FN.fh,'H') else [.5,.3,2.0]","fz=pr(FZ[0]) if FZ[0] else pr(FN.fh.H@Vector((0,0,.1)))").replace("draw(a+int(float(u or .5)*(k-1))","draw(a+min(k-1,round(float(u)*FPS))")
exec(TAIL)
