from cave import *
EX=Vector((0,300,0));GS=20.;WY=220.
# ================= mountain, valley, road
def hz(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);p=np.stack([x,y,0*x],-1);h=6*sm(228,284,y);far=np.exp(-((x-3)/34)**2)
    cl=sm(296.8,301.5,y+1.6*fbm(p,.16,3)-3.2*np.exp(-(x/2.3)**4)+.035*x*x*0+np.abs(x)*.10);h=h+cl*(9+15*sm(300,330,y))*(.35+.65*far)+22*sm(318,372,y)*far
    h=h+.55*fbm(p,.10,3)*sm(4,9,np.abs(x))*(1-cl)+cl*2.6*fbm(p,.09,4)+cl*.7*np.abs(n3(p,.5));h=h+26*sm(40,110,np.abs(x))*sm(250,330,y)*(.6+.4*fbm(p,.02,2));return h
def groundz(x,y):return float(hz(np.array([x]),np.array([y]))[0])
with Group() as EXT:
    xs=np.sign(np.linspace(-1,1,260))*np.abs(np.linspace(-1,1,260))**1.9*150;ys=np.concatenate([np.linspace(221.5,286,70),np.linspace(286.4,306,130),np.linspace(306.8,400,70)]);XX,YY=np.meshgrid(xs,ys);ZZ=hz(XX,YY)
    gm=rockmat('hill',.16,False,c1=(.13,.10,.065),c2=(.42,.33,.23),wet=0);nt=gm.node_tree;o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];src=o.inputs[0].links[0].from_socket;N=nt.nodes.new;L=nt.links.new
    ge=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(ge.outputs['True Normal'],sp.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=.80;mr.inputs[2].default_value=.90;L(sp.outputs['Z'],mr.inputs[0]);gr=N('ShaderNodeBsdfDiffuse');gn=N('ShaderNodeTexNoise');gn.inputs['Scale'].default_value=.35;gn.inputs['Detail'].default_value=6;L(ge.outputs['Position'],gn.inputs['Vector']);rp=N('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.36;e[1].position=.66;e[0].color=(.085,.092,.035,1);e[1].color=(.21,.185,.075,1);L(gn.outputs[0],rp.inputs[0])
    sx=N('ShaderNodeSeparateXYZ');L(ge.outputs['Position'],sx.inputs[0]);ab=N('ShaderNodeMath');ab.operation='ABSOLUTE';L(sx.outputs[0],ab.inputs[0]);rd=N('ShaderNodeMapRange');rd.inputs[1].default_value=1.7;rd.inputs[2].default_value=2.3;L(ab.outputs[0],rd.inputs[0]);mc=N('ShaderNodeMix');mc.data_type='RGBA';L(rd.outputs[0],mc.inputs[0]);mc.inputs[6].default_value=(.30,.235,.16,1);L(rp.outputs[0],mc.inputs[7]);L(mc.outputs[2],gr.inputs[0])
    mx=N('ShaderNodeMixShader');L(mr.outputs[0],mx.inputs[0]);L(src,mx.inputs[1]);L(gr.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
    newm('hill',np.stack([XX,YY,ZZ],-1).reshape(-1,3),gridf(len(ys),len(xs)),gm)
    bk=mat('bark',color=(.10,.065,.04),rough=.95);q=random.Random(5);TM=[]
    for k in range(4):
        n=11;V=[];F_=[];M_=[]
        for l in range(6):
            z0=.18+.135*l;r=.20*(1-l*.145);b=len(V)
            for z,rr_ in((z0,r),(z0+.05,r*.75),(z0+.25,.012)):V+=[(rr_*(1+.18*q.uniform(-1,1))*math.cos(2*math.pi*i/n+l),rr_*(1+.18*q.uniform(-1,1))*math.sin(2*math.pi*i/n+l),z-(.02*q.random() if z==z0 else 0)) for i in range(n)]
            F_+=[(b+j*n+i,b+j*n+(i+1)%n,b+(j+1)*n+(i+1)%n,b+(j+1)*n+i) for j in range(2) for i in range(n)]
        nf=len(F_);b=len(V);V+=[(.02*math.cos(i),.02*math.sin(i),z) for z in(0,.3) for i in range(6)];F_+=[(b+i,b+(i+1)%6,b+6+(i+1)%6,b+6+i) for i in range(6)];o=new('tree',V,F_,noise_mat('pine%d'%k,(.022,.042,.020),(.06,.085,.035),9,.95,0));o.data.materials.append(bk);o.data.polygons.foreach_set('material_index',[0]*nf+[1]*6);TM.append(o.data);dropme(o.data)
    for i in range(330):
        y=q.uniform(232,325);x=q.choice((-1,1))*(4.2+abs(q.gauss(0,1))*(12+(y-225)*.35))
        if y>258 and abs(x)<17:continue
        z=groundz(x,y);h=q.uniform(3.2,8.);o=inst(TM[q.randrange(4)],'tr');o.matrix_world=Matrix.Translation((x,y,z-.2))@Matrix.Rotation(q.uniform(0,6),4,'Z')@Matrix.Diagonal((h*.95,h*.95,h,1))
    for i in range(26):
        g=q.choice((-1,1));x,y=g*q.uniform(4.6,13),q.uniform(287,297.5);SP(i,(x,y,groundz(x,y)-.1),q.uniform(.5,2.4),1.7,False,(q.uniform(-.12,.12),q.uniform(-.12,.12)),q.uniform(0,6))
    ESUN=light('esun','SUN',(0,250,40),(.86,.45,-.28),4.4,(1,.70,.42),angle=.02);EFIL=light('efil','SUN',(0,250,40),(-.5,.6,-.6),.55,(.55,.70,1.),angle=1.)
    # painted sky dome with a low sun haze
    n=40;V=[(170*math.sin(a)*1.,215+190*math.cos(a),z) for z in(-10,0,14,34,64,110) for a in np.linspace(-1.75,1.75,n)];SKO=newm('sky',V,gridf(6,n),emis(mat('skym',color=(0,0,0)),(1,1,1),1.));m=SKO.data.materials[0];nt=m.node_tree;ge=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Position'],sp.inputs[0]);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=0;mr.inputs[2].default_value=100;nt.links.new(sp.outputs[2],mr.inputs[0]);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(1.,.62,.34,1);e[1].position=1;e[1].color=(.20,.32,.52,1);x=e.new(.32);x.color=(.80,.62,.50,1);x=e.new(.6);x.color=(.40,.47,.58,1);nt.links.new(mr.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']);SKO.visible_shadow=False;SKO.visible_diffuse=False
    # the sign
    def signtex():
        im=Image.new('RGB',(1400,900),(92,60,34));d=ImageDraw.Draw(im);rn=np.random.default_rng(2)
        for k in range(3):
            d.rectangle((0,k*300,1400,k*300+296),fill=(int(100+8*k),int(66+5*k),36))
            for _ in range(60):y=k*300+rn.uniform(6,290);d.line([(x_,y+4*math.sin(x_/90+y)) for x_ in range(0,1401,40)],fill=(int(rn.uniform(70,92)),int(rn.uniform(44,58)),26),width=2)
            d.rectangle((0,k*300+294,1400,k*300+300),fill=(24,14,8))
        d.text((700,170),'DRY EYE EEL',font=font(190),fill=(244,226,180),anchor='mm');d.text((700,440),'CAVE',font=font(270),fill=(244,226,180),anchor='mm');d.text((700,700),'No gummy bears beyond this point.',font=font(66,False),fill=(226,196,140),anchor='mm');d.text((700,800),'(He checked.)',font=font(52,False),fill=(226,196,140),anchor='mm');(None if __import__('os').environ.get('NOTEX') and __import__('os').path.exists(TX+'csign.png') else im.save(TX+'csign.png'))
    signtex();SGP=Vector((4.1,289.2,groundz(4.1,289.2)));sw=noise_mat('swood',(.16,.09,.045),(.25,.15,.075),7,.85,.4);S0=quad('csign',[(-1.05,-.055,1.05),(1.05,-.055,1.05),(1.05,-.055,2.4),(-1.05,-.055,2.4)],mat('csign',TX+'csign.png',rough=.85));SG=[S0,box('sgb',-1.08,1.08,-.05,.0,1.02,2.43,sw,.01),box('p1',-.86,-.74,0,.11,-.4,2.62,sw,.012),box('p2',.74,.86,0,.11,-.4,2.55,sw,.012)]
    for o in SG:o.matrix_world=Matrix.Translation(SGP)@Matrix.Rotation(math.radians(-16),4,'Z')
# floor of the mouth
MZ=6.0
with Group() as MTH:
    xs=np.linspace(-2.6,2.6,60);ys=np.linspace(288.,301.,110);X_,Y_=np.meshgrid(xs,ys);p=np.stack([X_,Y_,0*X_],-1);newm('tongue',np.stack([X_,Y_,MZ-.02+.10*fbm(p,.8,4)*sm(.3,1.4,abs(X_))+.02*fbm(p,2,2)-1.2*sm(290.8,289.2,Y_)],-1).reshape(-1,3),gridf(110,60),ROCK)
    zs=np.linspace(-1.2,1.5,30);xs=np.linspace(-3.4,3.4,60);X_,Z_=np.meshgrid(xs,zs);p=np.stack([X_,0*X_+297.6,Z_],-1);newm('plug',np.stack([X_,297.7+1.3*sm(-.3,1.5,Z_)-.35*fbm(p,.8,4),MZ+Z_],-1).reshape(-1,3),gridf(30,60),ROCK)
# ================= dining room
H_=2.6;RX=2.6;RY=214.2
with Group() as ROOM:
    wal=noise_mat('hwal',(.33,.36,.29),(.37,.40,.32),2,.95,.05);wh=mat('hwh',color=(.62,.60,.55),rough=.5);flo=noise_mat('hflo',(.20,.115,.06),(.30,.18,.10),2.4,.42,.1,coat=.2);wd=noise_mat('hwd',(.17,.09,.045),(.27,.155,.08),5,.4,.08,coat=.35)
    X0,X1,Z0,Z1=-1.15,1.15,.92,2.22
    for a,b,c,d in((-RX,X0,0,H_),(X1,RX,0,H_),(X0,X1,0,Z0),(X0,X1,Z1,H_)):box('hw',a,b,WY,WY+.16,c,d,wal)
    quad('hl',[(-RX,RY,0),(-RX,WY,0),(-RX,WY,H_),(-RX,RY,H_)],wal);quad('hr',[(RX,WY,0),(RX,RY,0),(RX,RY,H_),(RX,WY,H_)],wal);quad('hb',[(RX,RY,0),(-RX,RY,0),(-RX,RY,H_),(RX,RY,H_)],wal);quad('hf',[(-RX,RY,0),(RX,RY,0),(RX,WY,0),(-RX,WY,0)],flo);HC=quad('hc',[(-RX,RY,H_),(-RX,WY,H_),(RX,WY,H_),(RX,RY,H_)],wh)
    for a,b,c,d in((X0-.07,X0+.0,Z0-.05,Z1+.07),(X1,X1+.07,Z0-.05,Z1+.07),(X0-.07,X1+.07,Z1,Z1+.07)):box('hwf',a,b,WY-.03,WY+.17,c,d,wh,.006)
    box('hsl',X0-.12,X1+.12,WY-.14,WY+.17,Z0-.05,Z0,wh,.008);box('hsk',-RX,RX,WY-.02,WY,0,.11,wh,.004)
    cur=noise_mat('hcur',(.42,.10,.05),(.52,.15,.08),5,.95,.3)
    for a,b in((X0-.42,X0+.10),(X1-.10,X1+.42)):
        n=60;u=np.linspace(0,1,n);V=[(a+(b-a)*q_,WY-.10+.030*math.sin(q_*40),z) for z in(.12,1.2,2.40) for q_ in u];newm('hcu',V,gridf(3,n),cur)
    o=cyl('rod',.012,0,2.9,0,0,wd,12);o.matrix_world=Matrix.Translation((-1.45,WY-.10,2.40))@Matrix.Rotation(math.pi/2,4,'Y')
    TC=Vector((0,217.45,0));box('tt',-.98,.98,TC.y-.50,TC.y+.50,.70,.74,wd,.008)
    for x in(-.88,.88):
        for y in(-.42,.42):box('tl',x-.03,x+.03,TC.y+y-.03,TC.y+y+.03,0,.70,wd,.004)
    chm=noise_mat('char',(.006,.005,.005),(.05,.045,.04),26,.95,1.);nt=chm.node_tree;v=nt.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=16;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],v.inputs['Vector']);r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.026;r.inputs[2].default_value=0;r.inputs[3].default_value=0;r.inputs[4].default_value=1.2;nt.links.new(v.outputs[0],r.inputs[0]);b_=nt.nodes['Principled BSDF'];nt.links.new(r.outputs[0],b_.inputs['Emission Strength']);b_.inputs['Emission Color'].default_value=(1,.16,.01,1)
    def chair(p,yaw,m,burnt=False,seat=.45):
        M=Matrix.Translation(Vector(p))@Matrix.Rotation(math.radians(yaw),4,'Z');o=[]
        o.append(box('cs',-.22,.22,-.22,.22,seat-.04,seat,m,.012))
        for x in(-.19,.19):
            o.append(box('cl',x-.02,x+.02,-.21,-.17,0,seat-.04,m,.004));o.append(box('cl',x-.02,x+.02,.17,.21,0,.98 if not(burnt and x>0) else .95,m,.004))
        for z in((.62,.70),(.84,.94)):o.append(box('cr',-.19,.19 if not(burnt and z[0]<.8) else .02,.175,.205,*z,m,.006))
        for q_ in o:q_.matrix_world=M
        return o
    DCH=Vector((.44,218.32,0));chair(DCH,0,chm,True);chair((-.50,218.36,0),0,wd);chair((-1.32,217.40,0),90,wd);chair((1.32,217.40,0),-90,wd)
    # table: plates of flakes, box, cups, a cold plate for Dad
    cer=mat('cer',color=(.72,.70,.64),rough=.2,coat=.6);fk=[mat('fk%d'%i,color=c,rough=.8) for i,c in enumerate(((.65,.16,.03),(.70,.45,.06),(.25,.32,.05)))]
    def bowl(p,full=True,s=1.):
        pr=[(.045,0),(.085,.02),(.10,.045),(.095,.045),(.075,.022),(.0,.014)];n=36;o=newm('bowl',[(p[0]+r_*s*math.cos(2*math.pi*i/n),p[1]+r_*s*math.sin(2*math.pi*i/n),.74+z*s) for r_,z in pr for i in range(n)],gridf(6,n,True),cer)
        if full:
            q_=random.Random(int(p[0]*99));V=[];F_=[];mi=[]
            for i in range(120):
                r_=.082*math.sqrt(q_.random());a=q_.uniform(0,6.28);c=np.array([p[0]+r_*math.cos(a),p[1]+r_*math.sin(a),.74+.040+.022*(1-r_/.082)+q_.uniform(0,.006)]);u_=np.array([q_.gauss(0,1),q_.gauss(0,1),q_.gauss(0,.4)]);u_/=np.linalg.norm(u_);w_=np.cross(u_,[q_.gauss(0,.5),q_.gauss(0,.5),1]);w_/=np.linalg.norm(w_);b=len(V);V+=[tuple(c+u_*.011*math.cos(k*1.57)+w_*.009*math.sin(k*1.57)) for k in range(4)];F_.append((b,b+1,b+2,b+3));mi.append(i%3)
            o=new('flk',V,F_,None);[o.data.materials.append(m) for m in fk];o.data.polygons.foreach_set('material_index',mi)
    bowl((-.70,217.36));bowl((.70,217.36));bowl((-.46,217.72));bowl((.42,217.74),False,1.15)
    im=Image.new('RGB',(600,900),(188,60,30));d=ImageDraw.Draw(im);d.rectangle((0,560,600,900),fill=(232,206,150));d.text((300,170),'FAMILY',font=font(120),fill=(250,232,190),anchor='mm');d.text((300,320),'FLAKES',font=font(135),fill=(250,232,190),anchor='mm');d.text((300,460),'Serves 4',font=font(70),fill=(250,214,120),anchor='mm');d.ellipse((150,620,390,790),fill=(222,96,30));d.polygon([(380,705),(490,630),(490,780)],fill=(222,96,30));d.ellipse((195,665,225,695),fill=(20,20,20));(None if __import__('os').environ.get('NOTEX') and __import__('os').path.exists(TX+'flakes.png') else im.save(TX+'flakes.png'))
    o=box('fbx',-.075,.075,-.03,.03,.74,.97,mat('fbxm',color=(.50,.05,.02),rough=.5),.002);o2=quad('fbf',[(-.074,-.0315,.742),(.074,-.0315,.742),(.074,-.0315,.968),(-.074,-.0315,.968)],mat('flkt',TX+'flakes.png',rough=.5))
    for q_ in(o,o2):q_.matrix_world=Matrix.Translation((-.10,217.60,0))@Matrix.Rotation(.12,4,'Z')
    for x,y in((-.52,217.18),(.52,217.18),(-.28,217.76)):cyl('cup',.032,.74,.84,x,y,mat('cupm',color=(.20,.36,.42),rough=.15,coat=.8),24,.038)
    # pictures
    def pict(n,tx,x,z,w,h,wall):
        P=[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)];o=quad(n,P,mat(n,TX+tx,rough=.5));fr=box(n+'f',-w/2-.035,w/2+.035,.004,.03,-h/2-.035,h/2+.035,wd,.006);M=Matrix.Translation((x,WY-.034,z)) if wall=='b' else Matrix.Translation((RX-.034,x,z))@Matrix.Rotation(-math.pi/2,4,'Z') if wall=='r' else Matrix.Translation((-RX+.034,x,z))@Matrix.Rotation(math.pi/2,4,'Z')
        for q_ in(o,fr):q_.matrix_world=M
    im=Image.new('RGB',(900,1100),(238,232,214));d=ImageDraw.Draw(im);rn=random.Random(4)
    def cray(P,c,w):
        for k in range(3):d.line([(x+rn.uniform(-4,4),y+rn.uniform(-4,4)) for x,y in P],fill=c,width=w,joint='curve')
    cray([(450,520),(450,800)],(40,50,70),70);cray([(450,560),(240,690)],(40,50,70),26);cray([(450,560),(660,690)],(40,50,70),26);cray([(440,800),(360,1010)],(40,50,70),30);cray([(460,800),(540,1010)],(40,50,70),30);cray([(450,530),(450,640)],(200,40,40),20)
    d.ellipse((300,250,600,520),outline=(60,60,60),width=12);d.text((450,388),'?',font=font(230),fill=(200,60,30),anchor='mm');d.text((450,130),'MY DAD',font=font(130),fill=(40,90,160),anchor='mm');(None if __import__('os').environ.get('NOTEX') and __import__('os').path.exists(TX+'mydad.png') else im.save(TX+'mydad.png'))
    if not __import__('os').path.exists(TX+'portrait.jpg'):Image.new('RGB',(400,500),(90,90,90)).save(TX+'portrait.jpg')
    pict('mydad','mydad.png',218.12,1.47,.46,.56,'r');pict('dadp','portrait.jpg',217.86,1.47,.50,.62,'l')
    # lamp over the table
    o=newm('shade',[(r_*math.cos(2*math.pi*i/40),TC.y+r_*math.sin(2*math.pi*i/40),z) for r_,z in((.05,2.16),(.24,1.98),(.235,1.98),(.045,2.15)) for i in range(40)],gridf(4,40,True),mat('shm',color=(.50,.33,.10),rough=.4,coat=.4));cyl('cord',.005,2.16,H_,0,TC.y,mat('crd',color=(.02,.02,.02)),8);bpy.ops.mesh.primitive_uv_sphere_add(radius=.04,location=(0,TC.y,2.04));bpy.context.object.data.materials.append(emis(mat('bulb'),(1,.72,.38),14))
    LAMPOB=[o_ for o_ in bpy.context.scene.objects if o_.name.startswith(('shade','cord','Sphere')) and abs(o_.location.y-TC.y)<.1 or o_.name.startswith(('shade','cord'))]
    RL=[light('rl','POINT',(0,TC.y,1.96),(0,0,-1),42,(1,.78,.52),shadow_soft_size=.12),light('rk','AREA',(-1.4,214.7,2.2),(.45,1,-.35),85,(1,.86,.70),shape='RECTANGLE',size=2.4,size_y=1.2),light('rw','AREA',(0,WY+.4,1.9),(.1,-1,-.35),75,(1,.66,.38),shape='RECTANGLE',size=2.0,size_y=1.2)]
# ================= the family
def nkz(b):
    e=[q for q in rig['bones'] if q['name']=='neck_01'][0]['head'];V_=cv(morph(b,{}));return V_[rig['cubes'][e['cube']] if 'cube' in e else e['mean']].mean(0)[2]
class FishP(Actor):
    def __init__(s,n,body,items,hs,tint,sc_=1.,cut=.030,skint=None):
        z=nkz(body);super().__init__(n,body,items=items,shapes=False,skintint=skint,skin='skin_young_caucasian_female.jpg',bodycut=lambda v:v[:,2]<z-cut);s.init();s.fh=FishHead(s);s.hs=hs;s.sc=sc_;s.xt=s.fh.all
        for m in{m.name:m for o in s.xt for m in o.data.materials}.values():
            b=m.node_tree.nodes['Principled BSDF']
            if m.name.startswith(('fishskin','fin')):
                l=b.inputs['Base Color'].links[0];h=m.node_tree.nodes.new('ShaderNodeHueSaturation');h.inputs['Hue'].default_value,h.inputs['Saturation'].default_value,h.inputs['Value'].default_value=tint;m.node_tree.links.new(l.from_socket,h.inputs['Color']);m.node_tree.links.new(h.outputs[0],b.inputs['Base Color'])
    def put(s,x,y,yaw=0,hip=.575,**k):
        super().put(x,y,yaw,z=hip-s.pz*s.sc,**k);s.arm.matrix_world=s.arm.matrix_world@Matrix.Scale(s.sc,4);s.inv=s.arm.matrix_world.inverted();s.ri=s.inv.to_3x3().normalized()
    def done(s,t=0,say=None,off=0,open=0,gaze=(0,0),flare=0):
        e=0
        if say:
            T=TR[say];i=(t-off)*FPS
            if 0<=i<len(T)-1:e=T[int(i)]['jawOpen']/.22*.95+.40*T[int(i)].get('aa_02',0)+.30*T[int(i)].get('ow_08',0)
        s.apply();s.fh.pose(open=min(1,max(open,e,.05+.05*math.sin(t*2.4))),gaze=gaze,flare=flare+.12*e,t=t,puff=.3+.3*math.sin(t*2.2+1));p=s.fh.H@Vector((0,.01,-.05));K_=Matrix.Translation(p)@Matrix.Scale(s.hs,4)@Matrix.Translation(-p)
        for o in s.xt:o.matrix_world=K_@o.matrix_world
        s.eye=K_@s.fh.H@Vector((0,-.10,.18))
R0_=dict(caucasian=1,african=0,asian=0)
def family():
    mom=FishP('mom',dict(gender=.0,age=.58,muscle=.45,weight=.5,race=R0_),{'toigo_shift_dress':dict(rough=.8,tint=(.55,.95,.95),gain=3.2),'shoes02':{}},.90,(.535,.85,1.15))
    k1=FishP('k1',dict(gender=.2,age=.24,muscle=.45,weight=.5,race=R0_),{'toigo_fisherman_sweater':dict(rough=.9,tint=(.35,.55,.40),gain=1.2),'toigo_harem_pants':dict(tint=(.4,.4,.5)),'shoes05':{}},.84,(.52,.95,1.1),sc_=.95)
    k2=FishP('k2',dict(gender=.6,age=.1875,muscle=.45,weight=.55,race=R0_),{'male_elegantsuit01':dict(rough=.8,sheen=.2,tint=(.56,.58,.64),gain=1.75),'shoes01':dict(rough=.3,tint=(.3,.25,.22))},.86,(.55,1.0,1.25),sc_=.80)
    return mom,k1,k2
