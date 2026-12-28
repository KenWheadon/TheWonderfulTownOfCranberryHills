"""Wanted posters that burn from the middle until only the edges are left; notice board; staple gun."""
from fam import *
def serif(sz,bold=True):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf'%('-Bold' if bold else ''),sz)
SMALL=dict(pA=("Dad. You are not in trouble.","We just want you home.","Dinner is at six.","Please bring milk."),
 pB=("Dad. It's us again.","We are not angry.","Mom is a little angry.","Did you get the milk?"),
 pC=("Dad. We saved your chair.","It is mostly put out now.","Please come home.","2% is fine."),
 pE=("Dad. Someone keeps burning these.","Please be careful out there.","Love, your family.","Any milk is fine."),
 pF=("Dad. Can you see this one?","We miss you a lot.","The cereal is very dry.","MILK."),
 pG=("To whoever left the milk:","You seem like a good man.","You remind us of somebody.","Bring cereal."))
G_=[None]
def milkart(d,cx,cy,k,ink=(44,28,20)):
    P=lambda *a:[(cx+x*k,cy+y*k) for x,y in a]
    d.polygon(P((-85,-70),(85,-70),(85,155),(-85,155)),fill=(244,244,238),outline=ink,width=int(4*k));d.polygon(P((-85,-70),(-60,-128),(60,-128),(85,-70)),fill=(40,92,170),outline=ink,width=int(4*k));d.rectangle(P((-64,-156),(64,-126)),fill=(244,244,238),outline=ink,width=int(4*k))
    d.rectangle(P((-83,70),(83,120)),fill=(40,92,170));d.text((cx,cy),'MILK',font=font(int(62*k)),fill=(40,92,170),anchor='mm');d.text((cx,cy+95*k),'2%',font=font(int(42*k)),fill=(244,244,238),anchor='mm')
def postertex():
    W_,H=1840,2480;dad=Image.open(TX+'dad.png').convert('RGB').crop((405,675,1515,1785))
    def fit(d,t,y,mx,sz,col,bold=True):
        while serif(sz,bold).getlength(t)>mx:sz-=4
        d.text((W_/2,y),t,font=serif(sz,bold),fill=col,anchor='mm')
    def paper(seed):
        r=np.random.default_rng(seed);n=np.asarray(Image.fromarray(r.normal(0,1,(24,18)).astype(np.float32)).resize((W_,H),Image.BICUBIC));a=np.array([232,216,178.])+n[...,None]*5+r.normal(0,2.5,(H,W_,1));return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    def std(name,top,rew,seed):
        im=paper(seed);d=ImageDraw.Draw(im);ink=(44,28,20);d.rectangle((68,68,W_-69,H-69),outline=ink,width=14);d.rectangle((100,100,W_-101,H-101),outline=ink,width=4)
        fit(d,top,320,1580,460,(150,26,16));g=np.asarray(dad.resize((1140,1140),Image.LANCZOS)).astype(float);l=g.mean(2,keepdims=True);g=(g*.72+l*np.array([1.05,.95,.78])*.28);im.paste(Image.fromarray(np.clip(g,0,255).astype(np.uint8)),(350,560));d.rectangle((344,554,1496,1706),outline=ink,width=12)
        fit(d,rew,1880,1560,220,ink)
        for i,t in enumerate(SMALL[name]):d.text((W_/2,2068+70*i),t,font=serif(50,False),fill=ink,anchor='mm')
        im.save(TX+name+'.png');G_[0]=im
    std('pA','WANTED','REWARD $40',1);std('pB','STILL WANTED','REWARD $45',2);std('pC','VERY WANTED','$45 AND A HUG',3);std('pE','SO WANTED','ALL OUR SNACKS',5);std('pF','WANTED','REWARD $46',6);std('pG','WANTED','REWARD: DINNER',7);im=G_[0];d=ImageDraw.Draw(im);d.rectangle((350,560,1490,1700),fill=(222,206,168));milkart(d,920,1130,3.3);im.save(TX+'pG.png');W_,H=920,1240
    im=Image.new('RGB',(W_,H),(238,234,222));d=ImageDraw.Draw(im);rn=random.Random(4)
    def cray(P,c,w):
        for k in range(3):d.line([(x+rn.uniform(-4,4),y+rn.uniform(-4,4)) for x,y in P],fill=c,width=w,joint='curve')
    x=90
    for ch in'WANTED':d.text((x+60,150+rn.uniform(-18,18)),ch,font=font(190),fill=(205,50,34),anchor='mm');x+=128
    cray([(460,680),(460,930)],(40,50,70),74);cray([(460,730),(220,860)],(40,50,70),26);cray([(460,730),(700,860)],(40,50,70),26);cray([(450,930),(370,1080)],(40,50,70),30);cray([(470,930),(550,1080)],(40,50,70),30);cray([(460,690),(460,810)],(200,40,40),20)
    d.ellipse((300,390,620,680),outline=(60,60,60),width=13);d.text((460,536),'?',font=font(250),fill=(200,60,30),anchor='mm');d.text((460,1160),'MY DAD',font=font(120),fill=(40,90,160),anchor='mm')
    im.save(TX+'pD.png')
class Poster:
    NX,NZ=37,49
    def __init__(s,tex,seed,w=.46,h=.62,bend=0):
        s.w,s.h=w,h;s.big=w/.46;u,v=np.meshgrid(np.linspace(0,1,s.NX),np.linspace(0,1,s.NZ));u,v=u.ravel(),v.ravel();s.u,s.v=u,v;s.d=((abs(2*u-1))**5+(abs(2*v-1))**5)**.2
        r=np.random.default_rng(seed);big=np.asarray(Image.fromarray(r.normal(0,1,(9,7)).astype(np.float32)).resize((s.NX,s.NZ),Image.BICUBIC)).ravel();s.n=big;q=np.clip((-(2*v-1)-.70)/.11,0,1);s.d=s.d+.055*big+.45*q*q*(3-2*q)*np.clip((1-abs(2*u-1))/.25,0,1)
        s.co=np.stack([(u-.5)*w,-.004-.003*np.abs(big)+(bend*((2*u-1)**2)),(v-.5)*h],1);fs=gridf(s.NZ,s.NX);uv=[(u[i],v[i]) for f in fs for i in f]
        m=mat('post%d'%seed,TX+tex+'.png',rough=.85);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
        def math_(op,a,b_,clamp=False):
            q=N('ShaderNodeMath');q.operation=op;q.use_clamp=clamp
            for i,x in enumerate((a,b_)):
                if hasattr(x,'node'):L(x,q.inputs[i])
                else:q.inputs[i].default_value=x
            return q.outputs[0]
        at=N('ShaderNodeAttribute');at.attribute_name='bd';tc=N('ShaderNodeTexCoord');no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=(17+seed%3)/s.big;no.inputs['Detail'].default_value=5;L(tc.outputs['Object'],no.inputs['Vector'])
        s.k=N('ShaderNodeValue');s.e=N('ShaderNodeValue');s.k.outputs[0].default_value=-1;s.e.outputs[0].default_value=0
        f=math_('SUBTRACT',math_('ADD',at.outputs['Fac'],math_('MULTIPLY',math_('SUBTRACT',no.outputs[0],.5),.34)),s.k.outputs[0])
        geo=N('ShaderNodeNewGeometry');bk=N('ShaderNodeMix');bk.data_type='RGBA';L(geo.outputs['Backfacing'],bk.inputs[0]);L(src,bk.inputs[6]);bk.inputs[7].default_value=(.60,.52,.38,1)
        rp=N('ShaderNodeValToRGB');L(f,rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=.045;e[0].color=(.012,.009,.008,1);e[1].position=.30;e[1].color=(1,1,1,1);x=e.new(.12);x.color=(.13,.065,.03,1);x=e.new(.19);x.color=(.62,.42,.24,1)
        mu=N('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L(bk.outputs[2],mu.inputs[6]);L(rp.outputs[0],mu.inputs[7]);L(mu.outputs[2],b.inputs['Base Color'])
        gl=math_('MULTIPLY',math_('SUBTRACT',1,math_('DIVIDE',f,.030),True),s.e.outputs[0]);b.inputs['Emission Color'].default_value=(1,.23,.02,1);L(gl,b.inputs['Emission Strength'])
        o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(math_('GREATER_THAN',f,0.),mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(b.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
        s.ob=newm('poster%d'%seed,s.co,fs,m,uv);a=s.ob.data.attributes.new('bd','FLOAT','POINT');a.data.foreach_set('value',s.d.astype(np.float32));s.st=[]
        for x in(-1,1):
            for z in(-1,1):q=box('stp',x*(w/2-.03)-.007,x*(w/2-.03)+.007,-.011,-.004,z*(h/2-.02)-.0012,z*(h/2-.02)+.0012,STEEL);s.st.append(q)
        s.hide()
    def hide(s):
        for o in[s.ob]+s.st:o.hide_render=True
    def at(s,M_,k=-1.,ember=0,flut=0,t=0,staples=True):
        s.M=M_;s.K=k;s.ob.hide_render=False;s.ob.matrix_world=M_;s.k.outputs[0].default_value=k;s.e.outputs[0].default_value=ember;c=s.co.copy()
        if k>0:c[:,1]-=.050*s.big*np.exp(-np.clip(s.d-k,0,9)/.085)*(1+.5*s.n)*min(1,k*2)
        if flut:c[:,1]-=flut*(1-s.v)*(.5+.5*np.sin(t*5+s.u*3))
        s.ob.data.vertices.foreach_set('co',c.astype(np.float32).ravel());s.ob.data.update()
        for o in s.st:o.hide_render=not staples;o.matrix_world=M_
    def p(s,u,v,off=-.02):return s.M@Vector((u*s.w/2,off,v*s.h/2))
STEEL=mat('stap',color=(.55,.55,.56),rough=.3,metal=1)
def wallM(x,y,z,tilt=0):return Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(tilt),4,'Y')
BDX,BDY=-2.62,-6.0
def board():
    wd=noise_mat('bwd',(.13,.065,.030),(.21,.115,.055),7,.6,.2,coat=.2);ck=noise_mat('cork',(.36,.23,.12),(.50,.34,.19),60,.95,.5);x,y=BDX,BDY;o=[]
    o.append(box('cork',x-.03,x,y-1.18,y+1.18,1.02,2.06,ck))
    for a,b,c,d in((-1.24,-1.16,.98,2.10),(1.16,1.24,.98,2.10),(-1.24,1.24,2.04,2.12),(-1.24,1.24,.96,1.04)):o.append(box('bfr',x-.05,x+.035,y+a,y+b,c,d,wd,.006))
    for a in(-1.30,1.24):o.append(box('bps',x-.08,x+.02,y+a,y+a+.08,.14,2.42,wd,.008))
    o.append(box('hdr',x-.05,x+.02,y-.95,y+.95,2.16,2.38,wd,.008));im=sign('tn',1.8,.19,lambda d,w,h:d.text((w/2,h/2),'TOWN NOTICES',font=serif(int(h*.72)),fill=(240,226,190),anchor='mm'),(58,34,20),1500)
    o.append(quad('tnq',[(x+.024,y-.9,2.175),(x+.024,y+.9,2.175),(x+.024,y+.9,2.365),(x+.024,y-.9,2.365)],mat('tnm',im,rough=.6)))
    rf=mat('brf',color=(.05,.055,.055),rough=.6);o.append(quad('br1',[(x+.22,y-1.4,2.42),(x+.22,y+1.4,2.42),(x-.03,y+1.4,2.56),(x-.03,y-1.4,2.56)],rf));o.append(quad('br2',[(x-.03,y-1.4,2.56),(x-.03,y+1.4,2.56),(x-.28,y+1.4,2.42),(x-.28,y-1.4,2.42)],rf));return o
class Stapler:
    """red staple gun, nose at the origin pointing along -Y local"""
    def __init__(s):
        r=mat('sred',color=(.50,.02,.012),rough=.3,coat=.7);d=mat('sdk',color=(.03,.03,.032),rough=.5)
        s.b=[box('sg',-.014,.014,0,.15,-.012,.022,r,.005),box('sn',-.012,.012,-.004,.02,-.045,.022,STEEL,.003),box('sg2',-.012,.012,.05,.15,-.045,-.026,d,.005),box('sg3',-.012,.012,.135,.15,-.045,.0,d,.003)];s.h=box('sl',-.010,.010,0,.13,0,.013,STEEL,.004)
    def hide(s):
        for o in s.b+[s.h]:o.hide_render=True
    a=math.pi/2
    def at(s,p,press=0):
        M_=Matrix.Translation(p)@Matrix.Rotation(s.a+math.pi,4,'Z')
        for o in s.b:o.hide_render=False;o.matrix_world=M_
        s.h.hide_render=False;s.h.matrix_world=M_@Matrix.Translation((0,.02,.026))@Matrix.Rotation(math.radians(18*(1-press)),4,'X')
        return M_@Vector((0,.095,.0))
class Milk:
    """a carton of 2% milk, a little scorched where a burning hand held it"""
    def __init__(s):
        im=Image.new('RGB',(600,900),(238,238,230));d=ImageDraw.Draw(im);d.rectangle((0,0,600,60),fill=(40,92,170));d.rectangle((0,560,600,740),fill=(40,92,170));d.text((300,310),'MILK',font=font(215),fill=(40,92,170),anchor='mm');d.text((300,650),'2%',font=font(150),fill=(238,238,230),anchor='mm')
        a=np.asarray(im).astype(float);yy,xx=np.mgrid[0:900,0:600];z=np.zeros((900,600))
        for x0,y0,x1,y1,r in((330,430,600,400,34),(320,500,600,485,34),(335,570,600,572,33),(370,640,600,655,30)):
            u=np.clip(((xx-x0)*(x1-x0)+(yy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1);z=np.maximum(z,np.clip(1.5-np.hypot(xx-x0-u*(x1-x0),yy-y0-u*(y1-y0))/r,0,1))
        z=z[...,None];a=a*(1-z)+a*np.array([.20,.12,.07])*z;Image.fromarray(a.astype(np.uint8)).save(TX+'milk.png')
        m=mat('milk',TX+'milk.png',rough=.45,coat=.3);b=mat('milkb',color=(.03,.11,.36),rough=.45);wh=mat('milkw',color=(.80,.80,.75),rough=.45);h=.049;q=[(-h,-h),(h,-h),(h,h),(-h,h)];s.ob=[]
        for i in range(4):
            a_,b_=q[i],q[(i+1)%4];s.ob.append(quad('mk%d'%i,[(*a_,0),(*b_,0),(*b_,.17),(*a_,.17)],m))
        z1,z2=.17,.222
        for n,P in(('ra',[(-h,-h,z1),(h,-h,z1),(h,-.003,z2),(-h,-.003,z2)]),('rb',[(h,h,z1),(-h,h,z1),(-h,.003,z2),(h,.003,z2)]),('rc',[(h,-h,z1),(h,h,z1),(h,.003,z2),(h,-.003,z2)]),('rd',[(-h,h,z1),(-h,-h,z1),(-h,-.003,z2),(-h,.003,z2)])):s.ob.append(quad('mk'+n,P,b))
        s.ob.append(box('mkt',-h,h,-.003,.003,z2,z2+.024,wh));s.hide()
    def hide(s):
        for o in s.ob:o.hide_render=True
    def at(s,M_,idx=0):
        s.M=M_
        for o in s.ob:o.hide_render=False;o.matrix_world=M_;o.pass_index=idx
