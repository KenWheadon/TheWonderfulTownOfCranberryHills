"""Finley's apartment, papers and bread"""
def soot(m,cx,cz,rx,rz,axis='X',k=.93):
    """dark smoke stain on a wall material, in object coordinates"""
    nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];l=b.inputs['Base Color'].links;src=l[0].from_socket if l else None;c=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');L(c.outputs['Object'],sp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=5;L(c.outputs['Object'],n.inputs['Vector'])
    def M(op,a,b_):
        q=nt.nodes.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b_)):
            if hasattr(v,'links'):L(v,q.inputs[i])
            else:q.inputs[i].default_value=v
        return q.outputs[0]
    u=M('DIVIDE',M('SUBTRACT',sp.outputs[axis],cx),rx);v=M('DIVIDE',M('SUBTRACT',sp.outputs['Z' if axis!='Z' else 'Y'],cz),rz);d=M('SQRT',M('ADD',M('MULTIPLY',u,u),M('MULTIPLY',v,v)),0);d=M('ADD',d,M('MULTIPLY',M('SUBTRACT',n.outputs['Fac'],.5),1.1));r=nt.nodes.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs[1].default_value=.25;r.inputs[2].default_value=1.1;r.inputs[3].default_value=k;r.inputs[4].default_value=0;L(d,r.inputs[0])
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';L(r.outputs[0],x.inputs[0])
    if src:L(src,x.inputs[6])
    else:x.inputs[6].default_value=b.inputs['Base Color'].default_value
    x.inputs[7].default_value=(.016,.013,.011,1);L(x.outputs[2],b.inputs['Base Color'])
class Paper:
    """A4 notice; burn 0..1 eats it from the corner u,v = (0,0)"""
    def __init__(s,tex='notice.png',w=.21,h=.297,corner=(0,0)):
        m=mat('pap'+tex,TX+tex,rough=.85);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;s.v=nt.nodes.new('ShaderNodeValue');tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=5;L(tc.outputs['UV'],n.inputs['Vector']);D=nt.nodes.new('ShaderNodeVectorMath');D.operation='DISTANCE';D.inputs[1].default_value=(*corner,0);L(tc.outputs['UV'],D.inputs[0])
        def M(op,a,b_):
            q=nt.nodes.new('ShaderNodeMath');q.operation=op
            for i,v in enumerate((a,b_)):
                if hasattr(v,'links'):L(v,q.inputs[i])
                else:q.inputs[i].default_value=v
            return q.outputs[0]
        f=M('ADD',M('MULTIPLY',D.outputs['Value'],.62),M('MULTIPLY',n.outputs['Fac'],.30));d=M('SUBTRACT',f,s.v.outputs[0]);L(M('GREATER_THAN',d,0),b.inputs['Alpha']);r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.02;r.inputs[2].default_value=.14;L(d,r.inputs[0]);x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.012,.008,.006,1);L(r.outputs[0],x.inputs[0]);L(src,x.inputs[7]);bk=nt.nodes.new('ShaderNodeNewGeometry');y=nt.nodes.new('ShaderNodeMix');y.data_type='RGBA';L(bk.outputs['Backfacing'],y.inputs[0]);L(x.outputs[2],y.inputs[6]);y.inputs[7].default_value=(.66,.64,.57,1);L(y.outputs[2],b.inputs['Base Color'])
        b.inputs['Emission Color'].default_value=(1,.25,.02,1);L(M('MULTIPLY',M('LESS_THAN',d,.016),6),b.inputs['Emission Strength'])
        s.w,s.h=w,h;a_,b_=10,14;s.gr=[(i/a_,j/b_) for j in range(b_+1) for i in range(a_+1)];s.o=newm('paper',[((u-.5)*w,(v-.5)*h,0) for u,v in s.gr],gridf(b_+1,a_+1),m);me=s.o.data;me.uv_layers.new();uv=[]
        for p in me.polygons:
            for k in p.vertices:uv+=s.gr[k]
        me.uv_layers[0].data.foreach_set('uv',uv);s.off()
    def off(s):s.o.hide_render=True
    def at(s,M,burn=0,bend=.012,t=0):
        s.v.outputs[0].default_value=burn*1.12-.02;s.o.hide_render=burn>=1;s.o.matrix_world=M;co=[((u-.5)*s.w,(v-.5)*s.h,bend*math.sin(u*3.1+t*1.5)+bend*.6*math.sin(v*4+t)+burn*.03*(1-v)*math.sin(u*9)) for u,v in s.gr];s.o.data.vertices.foreach_set('co',np.array(co,np.float32).ravel());s.o.data.update()
        s.M=M
    def front(s,burn):q=min(1,burn)*1.0;return s.M@Vector(((min(.9,.15+q*.7)-.5)*s.w,(min(.95,q*1.15)-.5)*s.h,0))
def slice_():
    P=[];n=10
    for a in np.linspace(-.5,.5,n):P.append((.052*math.sin(a*math.pi)*1.0,.044+.014*math.cos(a*math.pi)))
    ring=[(-.047,-.055),(.047,-.055),(.052,-.045),(.052,.018)]+[(.057*math.cos(a),.026+.030*math.sin(a)) for a in np.linspace(.0,math.pi,14)]+[(-.052,.018),(-.052,-.045)]
    m=mat('crumbt',color=(.8,.7,.5),rough=.92,bump=.7,bumpscale=130);nt=m.node_tree;L=nt.links.new;b=nt.nodes['Principled BSDF'];v=nt.nodes.new('ShaderNodeValue');tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5;L(tc.outputs['Object'],n.inputs['Vector']);r=nt.nodes.new('ShaderNodeMath');r.operation='MULTIPLY_ADD';r.inputs[1].default_value=.55;L(n.outputs['Fac'],r.inputs[0]);L(v.outputs[0],r.inputs[2])
    c=nt.nodes.new('ShaderNodeValToRGB');e=c.color_ramp.elements;e[0].position=.30;e[0].color=(.80,.69,.49,1);e[1].position=1;e[1].color=(.075,.028,.010,1);q=e.new(.62);q.color=(.56,.30,.09,1);q=e.new(.84);q.color=(.24,.098,.026,1);L(r.outputs[0],c.inputs[0]);L(c.outputs[0],b.inputs['Base Color'])
    cr=noise_mat('crustb',(.34,.17,.06),(.46,.26,.10),40,.8,.4);k=len(ring);o=newm('slice',[(x,y,z) for z in(-.007,.007) for x,y in ring],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],[m,cr]);o.data.shade_flat();o.data.polygons.foreach_set('material_index',[0,0]+[1]*k);bv=o.modifiers.new('b','BEVEL');bv.width=.0018;bv.segments=2
    def toast(x):v.outputs[0].default_value=x*.62
    return o,toast
def flat():
    F_=Set();X0,X1,Y0,Y1,H=-3.2,2.6,-2.7,2.5,2.6;W0,W1,Z0,Z1=-.55,1.15,.85,2.10;D0,D1,DH=1.05,2.15,2.08
    pl=lambda n:noise_mat(n,(.40,.41,.36),(.45,.45,.39),3,.92,.12)
    wb=pl('wallb');soot(wb,-1.0,2.0,1.25,1.15,'X');wl=pl('walll');soot(wl,.3,2.60,1.3,.42,'Y',.85);wr_=pl('wallr');ce=noise_mat('ceilp',(.52,.50,.45),(.57,.55,.50),3,.95,.1);soot(ce,-1.0,.95,1.5,1.4,'X');nt=ce.node_tree
    for n in nt.nodes:
        if n.type=='SEPXYZ':
            for l in list(n.outputs['Z'].links):s_k=l.to_socket;nt.links.new(n.outputs['Y'],s_k)
    fl=noise_mat('flr',(.17,.095,.045),(.27,.16,.08),5,.45,.15,coat=.15);tr=mat('trimw',color=(.56,.54,.47),rough=.55);ch=noise_mat('charw',(.012,.011,.010),(.045,.035,.028),25,.95,1.);
    for i in range(29):
        y=Y0+i*.18;box('fb',X0,X1,y,y+.177,-.02,0,fl)
    quad('ce',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],ce);quad('wr',[(X1,Y1,0),(X1,Y0,0),(X1,Y0,H),(X1,Y1,H)],wr_);quad('wf',[(X0,Y0,0),(X0,Y0,H),(X1,Y0,H),(X1,Y0,0)],wr_)
    box('wb',X0,D0,Y1,Y1+.12,0,H,wb);box('wb',D1,X1,Y1,Y1+.12,0,H,wb);box('wb',D0,D1,Y1,Y1+.12,DH,H,wb)
    for a,b,c,d in((Y0,W0,0,H),(W1,Y1,0,H),(W0,W1,0,Z0),(W0,W1,Z1,H)):box('wl',X0-.15,X0,a,b,c,d,wl)
    for a,b,c,d in((W0-.06,W0,Z0-.06,Z1+.06),(W1,W1+.06,Z0-.06,Z1+.06),(W0-.06,W1+.06,Z1,Z1+.06),(W0-.10,W1+.10,Z0-.05,Z0)):box('wt',X0-.02,X0+.03+(.05 if d==Z0 else 0),a,b,c,d,tr,.004)
    for q in((W0+W1)/2,):box('wm',X0-.10,X0-.06,q-.022,q+.022,Z0,Z1,tr)
    box('wm',X0-.10,X0-.06,W0,W1,(Z0+Z1)/2-.018,(Z0+Z1)/2+.018,tr);box('sk',X0,D0-.08,Y1-.02,Y1,0,.12,tr);box('sk',X0,X0+.02,Y0,Y1,0,.12,tr);box('sk',X1-.02,X1,Y0,Y1,0,.12,tr)
    for a,b in((D0-.08,D0),(D1,D1+.08)):box('dt',a,b,Y1-.03,Y1+.13,0,DH+.08,tr,.005)
    box('dt',D0-.08,D1+.08,Y1-.03,Y1+.13,DH,DH+.08,tr,.005)
    # rails and what is left of the curtains
    rail=cyl('rail',.014,0,2.3,0,0,ch,16);rail.rotation_euler=(-math.pi/2,0,0);rail.location=(X0+.11,W0-.30,Z1+.17)
    for y in(W0-.30,W1+.30):bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.028,location=(X0+.11,y,Z1+.17));bpy.context.object.data.materials.append(ch)
    for y in(W0-.18,W1+.18):box('rb',X0,X0+.12,y-.01,y+.01,Z1+.16,Z1+.18,ch)
    r=random.Random(5);cl=noise_mat('rag',(.02,.016,.013),(.20,.13,.07),9,.95,.6,.45,.7)
    for y in(-.78,-.70,-.60,-.47,.10,.17,.86,1.02,1.13,1.24,1.32):
        bpy.ops.mesh.primitive_torus_add(major_radius=.024,minor_radius=.0028,major_segments=18,minor_segments=6,location=(X0+.11,y,Z1+.160),rotation=(math.pi/2,r.uniform(-.3,.3),r.uniform(-.3,.3)));bpy.context.object.data.materials.append(ch)
        if r.random()<.72:
            n=9;L_=r.uniform(.05,.26);V=[];Fc=[]
            for i in range(n):
                q=i/(n-1);w=(.045+.03*r.random())*(1-q)**.6+.004
                for g in(-1,-.3,.4,1):V.append((X0+.11+.012*math.sin(g*4+q*5),y+g*w+r.uniform(-.006,.006),Z1+.137-L_*q-(.03*r.random() if i==n-1 else 0)))
            Fc=[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for i in range(n-1) for j in range(3)];new('rag',V,Fc,cl,True)
    # radiator
    for i in range(12):box('rad',X0+.05,X0+.15,-.30+i*.10,-.225+i*.10,.12,.66,tr,.02)
    # table, chair
    wd=noise_mat('twood',(.22,.12,.055),(.15,.075,.03),6,.4,.08,coat=.2);tx,ty=-1.0,.35;box('tt',tx-.55,tx+.55,ty-.36,ty+.36,.71,.745,wd,.006)
    for a in(-1,1):
        for b in(-1,1):box('tl',tx+a*.48-.025,tx+a*.48+.025,ty+b*.29-.025,ty+b*.29+.025,0,.71,wd,.004)
    box('cs',tx-.21,tx+.21,.80,1.22,.42,.455,ch,.01);
    for a in(-.19,.15):
        box('cb',tx+a,tx+a+.04,1.19,1.225,0,.98,ch,.006);box('cl',tx+a,tx+a+.04,.81,.845,0,.42,ch,.006)
    for z in(.62,.78,.92):box('cr',tx-.17,tx+.17,1.20,1.215,z,z+.05,ch,.004)
    cer=mat('ceram',color=(.72,.71,.66),rough=.2,coat=.6);b=MB();b.lathe([(0,0),(.055,0),(.060,.006),(.105,.016),(.108,.018),(.100,.017),(.058,.009),(0,.008)],0);F_.plate=inst(b.mesh('plate',[cer]));F_.plate.location=(tx-.02,.20,.745)
    mg=mat('mugr',color=(.07,.16,.20),rough=.25,coat=.6);cof=mat('coff',color=(.03,.014,.006),rough=.1,coat=.5);b=MB();b.lathe([(0,0),(.034,0),(.039,.006),(.040,.092),(.037,.092),(.036,.070)],0);b.lathe([(.036,.074),(0,.074)],1);o=inst(b.mesh('mug',[mg,cof]));o.location=(tx+.24,.30,.745)
    bpy.ops.mesh.primitive_torus_add(major_radius=.026,minor_radius=.006,location=(tx+.29,.30,.793),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mg);F_.mug=Vector((tx+.24,.30,.84))
    b=MB();b.lathe([(0,0),(.034,0),(.036,.004),(.036,.075),(.031,.088),(.031,.10)],0);b.lathe([(.034,.092),(.034,.110),(0,.110)],1);o=inst(b.mesh('jam',[mat('jam',color=(.35,.02,.02),rough=.08,coat=1),mat('jaml',color=(.70,.66,.50),rough=.4)]));o.location=(tx-.30,.27,.745)
    ash=noise_mat('ashp',(.05,.048,.045),(.24,.23,.22),70,1,1.);
    def heap(x,y,z,rx,ry,h,sd):
        q=random.Random(sd);n=22;m_=6;V=[(x,y,z+h)];ph=q.uniform(0,6)
        for i in range(1,m_+1):
            for j in range(n):a=j/n*2*math.pi;u=i/m_;w=u*(1+.16*math.sin(3*a+ph)+.10*math.sin(7*a+ph));V.append((x+rx*w*math.cos(a),y+ry*w*math.sin(a),z+h*(1-u)**1.4*(1+q.uniform(-.25,.25))+.0005))
        new('heap',V,[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(m_-1) for j in range(n)],ash,True)
    heap(tx+.36,.52,.745,.09,.06,.018,1);b=MB();b.lathe([(0,0),(.05,0),(.058,.028),(.052,.028),(.046,.008),(0,.008)],0);o=inst(b.mesh('tray',[mat('trayg',color=(.10,.16,.12),rough=.1,coat=1)]));o.location=(tx-.38,.46,.745);heap(tx-.38,.46,.752,.040,.040,.018,2)
    for i in range(9):a=i*.7;o=cyl('butt',.005,0,.024,0,0,filt,8);o.location=(tx-.38+.03*math.cos(a),.46+.03*math.sin(a),.768);o.rotation_euler=(1.2,0,a*1.7)
    # shelves that used to hold books
    for z in(.95,1.35,1.75):box('shf',-3.0,-2.0,2.20,2.5,z,z+.03,ch,.004);[heap(-2.85+i*.17,2.34,z+.03,.075,.06,.02+.03*((i*7+int(z*10))%4)/4,i+int(z*10)) for i in range(5)]
    for a in(-3.0,-2.03):box('shf',a,a+.03,2.20,2.5,.0,1.95,ch,.004)
    # picture with a burnt corner, detector hanging from its wires, extinguishers by the door
    im=Image.new('RGB',(600,440),(222,214,190));d=ImageDraw.Draw(im);d.rectangle((26,26,574,414),outline=(120,96,50),width=6);d.text((300,110),'EMPLOYEE',font=font(56),fill=(50,44,36),anchor='mm');d.text((300,180),'OF THE MONTH',font=font(56),fill=(50,44,36),anchor='mm');d.text((300,300),'F. FINLEY',font=font(60),fill=(150,40,24),anchor='mm');im.save(TX+'emp.png')
    pm=mat('emp',TX+'emp.png',rough=.4,coat=.3);soot(pm,.10,1.66,.26,.24,'X');box('pf',-.02,.62,2.475,2.5,1.38,1.86,wd,.006);quad('pq',[(.02,2.472,1.42),(.58,2.472,1.42),(.58,2.472,1.82),(.02,2.472,1.82)],pm)
    o=cyl('det',.062,0,.034,0,0,cer,32,.050);o.location=(.55,.55,2.33);o.rotation_euler=(2.6,.35,0);w_=mat('wire',color=(.4,.03,.02),rough=.5)
    for k,x in enumerate((-.012,.012)):
        c=cyl('dw',.0022,0,.27,.55+x,.55,w_ if k else G.dark,6);c.location.z=2.345
    cyl('dpl',.055,2.585,2.60,.55,.55,cer,28);er=mat('exr',color=(.40,.018,.012),rough=.25,coat=.6)
    for i,(x,y) in enumerate(((.72,2.33),(.50,2.36),(.29,2.34),(.60,2.12))):
        cyl('ex',.075,0,.42,x,y,er,28);b=MB();b.lathe([(.075,.42),(.06,.46),(.025,.485),(.02,.52),(0,.52)],0,28,None,(x,y));inst(b.mesh('ext',[er]));box('exh',x-.015,x+.07,y-.012,y+.012,.52,.55,G.dark,.004);cyl('exl',.0765,.16,.30,x,y,cer,28)
    # front door, opens inwards, hinge at x=D1
    dm=noise_mat('door',(.10,.17,.145),(.12,.20,.17),5,.4,.05,coat=.3);e=bpy.data.objects.new('door',None);sc().objects.link(e);e.location=(D1,Y1+.03,0);W_=D1-D0
    for o in(box('dr',-W_+.004,0,-.02,.02,.008,DH-.004,dm,.004),box('dp',-W_+.16,-.16,-.026,.026,.25,.95,dm,.01),box('dp',-W_+.16,-.16,-.026,.026,1.12,1.88,dm,.01),cyl('dk',.028,-.075,.075,0,0,_hm_brass(),20)):
        if o.name.startswith('dk'):o.rotation_euler=(math.pi/2,0,0);o.location=(-W_+.075,0,1.02)
        o.parent=e
    F_.door=e
    # landing outside
    hw=noise_mat('hallw',(.33,.27,.19),(.37,.31,.22),3,.9,.1);hx0,hx1,hy1=.2,3.3,5.2;quad('hb',[(hx0,hy1,0),(hx1,hy1,0),(hx1,hy1,H),(hx0,hy1,H)],hw);quad('hl',[(hx0,Y1+.12,0),(hx0,hy1,0),(hx0,hy1,H),(hx0,Y1+.12,H)],hw);quad('hr',[(hx1,hy1,0),(hx1,Y1+.12,0),(hx1,Y1+.12,H),(hx1,hy1,H)],hw);quad('hc',[(hx0,Y1+.12,H),(hx0,hy1,H),(hx1,hy1,H),(hx1,Y1+.12,H)],ce);quad('hf',[(hx0,Y1+.0,.0),(hx1,Y1+.0,.0),(hx1,hy1,.0),(hx0,hy1,.0)],noise_mat('hallf',(.13,.11,.10),(.17,.145,.13),12,.6,.1));box('hs',hx0,hx1,hy1-.03,hy1,0,.9,mat('dado',color=(.13,.17,.14),rough=.5));box('hd',2.0,2.85,hy1-.05,hy1,0,2.0,dm,.01)
    # morning outside
    sk=emis(mat('sky',color=(0,0,0),rough=1),(1,.80,.58),1.5);q=quad('sky',[(-14,-30,-6),(-14,40,-6),(-14,40,22),(-14,-30,22)],sk);q.visible_shadow=False
    for i,(y,w,h) in enumerate(((-6,4,3.2),(-1.5,3,1.9),(2.2,3.6,3.6),(7,4,2.4))):o=box('bl',-13,-12,y-w/2,y+w/2,-3,h,emis(mat('bld%d'%i,color=(.1,.09,.08),rough=1),(.55,.36,.26),.42+.05*i));o.visible_shadow=False
    F_.L=[light('sun','SUN',(0,0,5),(1,.20,-.30),7.5,(1,.70,.42),angle=.02),light('win','AREA',(X0+.05,(W0+W1)/2,1.5),(1,0,-.12),60,(1,.88,.74),shape='RECTANGLE',size=1.6,size_y=1.2),light('fill','AREA',(.6,Y0+.15,1.8),(-.1,1,-.12),44,(.84,.91,1),shape='RECTANGLE',size=4,size_y=1.6),light('hall','AREA',(1.7,3.7,2.56),(0,0,-1),42,(1,.90,.76),size=.8),light('hfill','AREA',(1.6,1.9,2.4),(0,.8,-.6),7,(1,.92,.82),size=.7)]
    return F_
def _hm_brass():return mat('knob',color=(.75,.50,.16),rough=.3,metal=1)
