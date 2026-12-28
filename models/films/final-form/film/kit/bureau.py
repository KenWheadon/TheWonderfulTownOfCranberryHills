"""kit/bureau.py: the Bureau of Forms. Lobby, basement, entrance steps, Form 9.  (Metres, z up.)

    from cast import *          # or props, sets ... anything that brings in kit.py
    from bureau import *        # builds nothing yet; every set is built the first time it is used (1-3 s, lobby longest)

    use_lobby(); use_basement(); use_steps()   show one set with its lights and world, hide the two others
    use_none()                                 hide all three (when your shot is somewhere else; restores your old world)
    at('lobby'|'basement'|'steps', x,y,z)      set-local point -> world Vector    (OFF[name] is the offset)
Call use_*() once at the start of every shot function, then set the state you need. State is kept between shots, so
set it every time. RULE: k is always HOW OPEN, 0 = shut, 1 = fully open. Defaults: hatches and shutter open, doors shut.
    shutter(k)        Window One's roller shutter           hatch(i, k)     basement hatch i: 0 left/Finley, 1 right/Eel
    doors(k)          entrance doors, lobby and steps       ndoor(k)        the notary's door (swings towards the desk)
    ladies(k)         the cloakroom door
    clock(h, m)       lobby and basement clocks             sclock(h, m)    clock on the facade (m may be fractional)
    serving(n)        NOW SERVING, 0..99                    soon(on, swing=0)  BACK SOON. SHOWER. (swing in degrees)
    paper(on)         all paper in lobby and basement       ropes(on)       the brass queue posts at x=+-1.5
    shafts(on)        fake light shafts in the lobby. They are transparent sheets (max 4 deep): turn off for close-ups
                      or use cycles.transparent_max_bounces >= 10 if hair cards go black in front of them
    roof(on)          False: the camera sees through ceiling and gallery-side roof beams (crane and overhead shots)
    stepz(y)          floor height of the steps set at local y;  galz(y) height of the lobby stairs/gallery at x 5.6..7
    F=Form9(); F.place(M, burnt=0, eaten=0, bend=1)    M: 4x4, sheet centred, local y up the page, local z out of the
                      front (props.frame(point, normal) gives one). Amounts 0..1 from the bottom up. F.show(False) hides
    S=strip(); S.place(M, burnt=0, wet=0, answer=False, filed=False)   the torn two-inch piece, 210 x 51 mm
Form9 and strip objects are not part of a set: show/hide them yourself. Points: DESK, NDOOR, FERN, TICKET (lobby-local)."""
import os,glob
from kit import *
from office import emis
__all__='OFF DESK NDOOR FERN TICKET at use_lobby use_basement use_steps use_none shutter hatch doors ndoor ladies clock sclock serving soon paper ropes shafts roof stepz galz Form9 Strip strip FW9 FH9'.split()
OFF=dict(lobby=Vector((0,0,0)),basement=Vector((60,0,0)),steps=Vector((120,0,0)))
DESK=Vector((-4.7,-7,.76));NDOOR=Vector((-6.1,-8.2,0));FERN=Vector((4.5,-2,0));TICKET=Vector((2.2,-7,1.18))
def at(s,x=0,y=0,z=0):return OFF[s]+Vector((x,y,z))
PI=math.pi
def T(x,y,z,yaw=0,roll=0):
    """plane frame: local x right, y up, z out of the wall. yaw 0 faces -y, 90 faces +x, 180 faces +y, -90 faces -x"""
    return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(PI/2,4,'X')@Matrix.Rotation(roll,4,'Z')
# ================= textures: made once, tileable, kept in TX; with NOTEX and no file they live in memory only
def fb(n,seed,beta=1.6,sx=1,sy=1,lo=0):
    k=np.fft.fftfreq(n)*n;f=np.hypot(k[None]*sx,k[:,None]*sy);f[0,0]=1;a=np.random.default_rng(seed).standard_normal((n,n));p=f**-beta
    if lo:p*=f>lo
    p[0,0]=0;a=np.fft.ifft2(np.fft.fft2(a)*p).real;return a/a.std()
def warp(a,dx,dy):
    n=len(a);y,x=np.mgrid[0:n,0:n];return a[(y+dy).astype(int)%n,(x+dx).astype(int)%n]
def lay(c1,c2,f):f=np.clip(f,0,1)[...,None];return np.array(c1,float)*(1-f)+np.array(c2,float)*f
def pil(a):return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def marble_a(n,seed,base,vein,st=1.):
    a=warp(fb(n,seed,1.7),fb(n,seed+1,2)*n*.05,fb(n,seed+2,2)*n*.05);b=warp(fb(n,seed+3,1.5),fb(n,seed+4,2)*n*.04,fb(n,seed+5,2)*n*.04)
    v=np.clip(1-abs(a)*6,0,1)**2*.75*np.clip(fb(n,seed+6,2)*.5+.5,0,1)+np.clip(1-abs(b)*9,0,1)**2*.35;return lay(base,vein,v*st+.06*fb(n,seed+7,1.4)+.10)
def t_floor():
    n=1536;A=[marble_a(n,3,(216,211,199),(158,149,136)),marble_a(n,23,(150,141,128),(104,96,86),.8)];o=np.zeros((n,n,3));q=n//4;r=np.random.default_rng(5)
    for j in range(4):
        for i in range(4):
            y,x=r.integers(0,n-q,2);t=A[(i+j)%2][y:y+q,x:x+q];t=t[::-1] if r.random()<.5 else t;t=t[:,::-1] if r.random()<.5 else t;o[j*q:j*q+q,i*q:i*q+q]=t*r.uniform(.93,1.05)
    for k in range(4):o[k*q:k*q+3]*=.55;o[:,k*q:k*q+3]*=.55
    return pil(o*(1-.10*np.clip(fb(n,40,1.9),0,1.6))[...,None])
def t_wall():
    n=1024;o=marble_a(n,51,(222,216,203),(190,180,163),.8);h=n//4
    for j in range(4):
        o[j*h:j*h+3]*=.72;o[j*h+3:j*h+6]*=1.05
        for x in((0,n//2) if j%2 else (n//4,3*n//4)):o[j*h:j*h+h,x:x+3]*=.75
    return pil(o*(1-.035*np.clip(fb(n,58,1.8),0,2))[...,None])
def t_marble():return pil(marble_a(1024,71,(216,206,188),(150,134,114)))
def t_dmarble():return pil(marble_a(1024,81,(70,54,44),(150,128,104),.9))
def t_stone():
    n=1024;r=np.random.default_rng(9);o=lay((176,162,138),(146,130,106),.45+.16*fb(n,91,1.2)+.10*fb(n,92,.6));h=n//4
    for j in range(4):
        for i in range(2):
            x0=(i*n//2+(j%2)*n//4)%n;c=r.uniform(.90,1.07);xs=(np.arange(n//2)+x0)%n;o[j*h:j*h+h,xs]*=c;o[j*h:j*h+h,(np.arange(9)+x0)%n]*=.50
        o[j*h:j*h+9]*=.50;o[j*h+9:j*h+13]*=1.1
    return pil(o*(1-.10*np.clip(fb(n,95,1.7,1,.25),0,2))[...,None])
def t_wood():
    n=1024;g=fb(n,101,1.35,1,9);w=fb(n,102,2.,1,3);p=np.sin((np.arange(n)[None]/n*2*PI*7)+w*2.6)*.5+.5;f=.42*p+.24*g+.22;o=lay((92,54,29),(44,23,12),f);return pil(o*(1-.16*(fb(n,103,.7,1,24)>1.5))[...,None])
def t_paint(up):
    n=1024;r=np.random.default_rng(12);c=(204,190,156) if up else (98,88,68);o=lay(c,tuple(v*.8 for v in c),.25+.13*fb(n,111,1.6));h=n//16;w=n//4;hl=np.zeros((n,n))
    for j in range(16):
        for i in range(4):x0=(i*w+(j%2)*w//2)%n;o[j*h:j*h+h,(np.arange(w)+x0)%n]*=r.uniform(.95,1.03);o[j*h:j*h+h,(np.arange(5)+x0)%n]*=.80
        o[j*h:j*h+4]*=.76;o[j*h+4:j*h+7]*=1.06
    ch=(fb(n,115,1.2)+.5*fb(n,116,1.8)>2.55);o[ch]=o[ch]*.35+np.array((92,84,74))*.65;return pil(o)
def t_lino():
    n=1024;r=np.random.default_rng(6);o=np.zeros((n,n,3));q=n//4
    for j in range(4):
        for i in range(4):o[j*q:j*q+q,i*q:i*q+q]=np.array((150,130,98) if (i+j)%2 else (78,58,44))*r.uniform(.92,1.06)
    for k in range(4):o[k*q:k*q+2]*=.6;o[:,k*q:k*q+2]*=.6
    f=np.clip(.5*fb(n,121,1.7)+.25*fb(n,122,.6),0,1.2)[...,None]*.35;return pil(o*(1-f)+np.array((118,106,88))*f)
def t_road():n=1024;return pil(lay((84,80,76),(118,112,104),.45+.10*fb(n,181,.15)+.10*fb(n,182,1.6))*(1-.35*np.clip(1-abs(warp(fb(n,183,1.6),fb(n,184,1.2)*14,fb(n,185,1.2)*14))*40,0,1))[...,None])
def t_smudge():a=np.clip(128+34*fb(512,131,1.4)+20*fb(512,132,.8,1,6),0,255);return pil(np.repeat(a[...,None],3,2))
def t_page():
    im=Image.new('RGB',(400,566),(236,231,217));d=ImageDraw.Draw(im);q=random.Random(3);d.rectangle((40,36,360,70),fill=(40,38,36))
    for i in range(18):
        y=100+i*24;x=40
        while x<350:w=min(q.randint(14,60),360-x);d.rectangle((x,y,x+w,y+6),fill=(140,136,128));x+=w+9
    return im
def poster(bg,fg,lines,art):
    def f():
        im=Image.new('RGB',(700,1000),bg);d=ImageDraw.Draw(im);d.rectangle((28,28,671,971),outline=fg,width=8);art(d,fg,bg)
        for i,(s,z) in enumerate(lines):d.text((350,690+i*92),s,font=sfont(z),fill=fg,anchor='mm')
        a=np.asarray(im).astype(float)*(1-.06*np.clip(np.resize(fb(1024,140),(1000,700)),-1,2))[...,None];return pil(a)
    return f
def sfont(z,b=True):
    c=glob.glob('/usr/share/fonts/**/LiberationSerif-%s.ttf'%('Bold' if b else 'Regular'),recursive=True);return ImageFont.truetype(c[0],z) if c else font(z,b)
def a1(d,f,b):
    for k in range(5):d.rectangle((170+k*26,150+k*62,430+k*26,260+k*62),fill=b,outline=f,width=7);[d.line((200+k*26,185+k*62+j*26,390+k*26,185+k*62+j*26),fill=f,width=5) for j in range(2)]
def a2(d,f,b):d.ellipse((170,160,530,520),outline=f,width=26);d.line((350,340,350,210),fill=f,width=22);d.line((350,340,440,390),fill=f,width=22)
def a3(d,f,b):d.rectangle((250,170,450,300),fill=f);d.polygon([(290,300),(410,300),(450,430),(250,430)],fill=f);d.rectangle((190,430,510,500),fill=f);d.rectangle((190,525,510,540),fill=f)
POST=dict(p1=poster((196,178,136),(92,34,26),(('HAVE YOU FILED?',70),('FILE AGAIN.',62)),a1),p2=poster((60,58,62),(212,196,160),(('YOUR TIME',78),('IS OUR TIME',68)),a2),p3=poster((150,72,40),(236,222,190),(('A STAMP',84),('IS FOR LIFE',72)),a3),p4=poster((210,200,176),(52,56,66),(('FORM 27B',84),('HAS MOVED',70)),a1))
def t_street():
    W,H=4096,1536;y=np.linspace(0,1,H)[:,None]*np.ones((1,W));im=pil(lay((188,186,180),(238,206,160),y));d=ImageDraw.Draw(im);r=random.Random(8);x=-60;sh=lambda c,k:tuple(int(min(255,v*k)) for v in c)
    while x<W:
        w=r.randint(430,700);h=r.randint(820,1330);c=r.choice([(150,122,98),(128,96,78),(172,152,126),(138,122,106),(158,134,108),(120,104,92)]);d.rectangle((x,H-h,x+w,H),fill=c)
        for _ in range(500):a=x+r.randint(0,w-26);b=H-r.randint(230,h);k=r.uniform(.94,1.06);d.rectangle((a,b,a+24,b+7),fill=sh(c,k))
        for q,(a,e) in enumerate(((0,18),(18,30),(30,52))):d.rectangle((x-(14,8,4)[q],H-h-24+a,x+w+(14,8,4)[q],H-h-24+e),fill=sh(c,(1.16,.72,1.05)[q]))
        n=max(3,w//120);ww=r.randint(44,56);wh=r.randint(96,118);style=r.random()<.5
        for j in range(int((h-300)//176)+1):
            Y=H-h+66+j*176
            if Y+wh>H-250:break
            d.rectangle((x,Y+wh+44,x+w,Y+wh+48),fill=sh(c,.84))
            for i in range(n):
                X=x+w*(i+.5)/n;g=r.random();lit=g<.05;gl=(214,170,108) if lit else sh((86,88,90),r.uniform(.55,.95));d.rectangle((X-ww/2-9,Y-10,X+ww/2+9,Y+wh+4),fill=sh(c,1.13));d.rectangle((X-ww/2,Y,X+ww/2,Y+wh),fill=gl);d.rectangle((X-ww/2,Y,X+ww/2,Y+12),fill=sh(gl,.6));d.rectangle((X-ww/2,Y,X-ww/2+5,Y+wh),fill=sh(gl,.7))
                if not lit and g>.45:d.rectangle((X-ww/2,Y+6,X+ww/2,Y+6+r.randint(20,70)),fill=sh((176,166,146),r.uniform(.8,1)))
                d.rectangle((X-2,Y,X+2,Y+wh),fill=(196,186,168));d.rectangle((X-ww/2,Y+wh/2-2,X+ww/2,Y+wh/2+3),fill=(196,186,168));d.rectangle((X-ww/2-13,Y+wh+4,X+ww/2+13,Y+wh+13),fill=sh(c,1.2));d.rectangle((X-ww/2-9,Y+wh+13,X+ww/2+9,Y+wh+20),fill=sh(c,.66))
                if style:d.polygon([(X-ww/2-14,Y-10),(X+ww/2+14,Y-10),(X,Y-30)],fill=sh(c,1.10))
        q=r.choice([(96,48,38),(82,78,62),(66,62,66),(112,88,54),(74,58,46)]);d.rectangle((x+6,H-222,x+w-6,H),fill=sh(q,.8));d.rectangle((x+6,H-222,x+w-6,H-178),fill=q);d.rectangle((x+w*.3,H-206,x+w*.7,H-194),fill=sh(q,1.7))
        m=r.choice((2,3))
        for i in range(m):a=x+20+(w-40)*i/m;e=x+20+(w-40)*(i+1)/m-12;d.rectangle((a,H-164,e,H-(6 if i==m//2 else 40)),fill=(54,50,46));d.rectangle((a+6,H-158,e-6,H-150),fill=(116,104,84));d.polygon([(a+8,H-60),(a+(e-a)*.45,H-150),(a+(e-a)*.6,H-150),(a+(e-a)*.2,H-60)],fill=(72,67,60))
        if r.random()<.55:d.polygon([(x+6,H-178),(x+w-6,H-178),(x+w+4,H-132),(x-4,H-132)],fill=sh(q,1.25));[d.polygon([(x+6+(w-12)*k/12,H-178),(x+6+(w-12)*(k+1)/12,H-178),(x-4+(w+8)*(k+1)/12,H-132),(x-4+(w+8)*k/12,H-132)],fill=(188,176,150)) for k in range(0,12,2)]
        x+=w
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.6))).astype(float);g=fb(1024,170,1.7);a*=(1-.05*np.clip(np.resize(np.tile(g,(2,4)),(H,W)),-1,2))[...,None];hz=.10+.12*y[...,None];return pil(a*(1-hz)+np.array((226,200,164))*hz)
def t_hazy():
    n=512;y=np.linspace(0,1,n)[:,None]*np.ones((1,n));a=lay((236,214,184),(255,226,176),y);im=pil(a);d=ImageDraw.Draw(im);r=random.Random(3);x=0
    while x<n:w=r.randint(40,90);h=r.randint(130,300);k=r.uniform(.72,.9);d.rectangle((x,n-h,x+w,n),fill=(int(226*k),int(192*k),int(152*k)));x+=w
    return im.filter(ImageFilter.GaussianBlur(3))
def form_page(s=1.):
    """the whole Form 9 at 1240*s px width; Box 1 is the strip region V0..V1"""
    W,H=int(1240*s),int(1754*s);im=Image.new('RGB',(W,H),(238,235,226));d=ImageDraw.Draw(im);K=(18,18,20);p=lambda *a:tuple(v*s for v in a)
    d.rectangle(p(70,60,1170,262),fill=K);d.text(p(110,161),'FORM 9',font=sfont(int(128*s)),fill=(240,237,228),anchor='lm');d.text(p(1130,161),'FINAL FORM',font=sfont(int(74*s)),fill=(240,237,228),anchor='rm')
    d.rectangle(p(70,352,1170,622),outline=K,width=max(1,int(6*s)));d.rectangle(p(70,352,214,408),fill=K);d.text(p(142,381),'BOX 1',font=sfont(int(38*s)),fill=(240,237,228),anchor='mm');d.text(p(110,466),'What are you?',font=sfont(int(74*s)),fill=K,anchor='lm');d.line(p(110,590,1130,590),fill=(90,90,90),width=max(1,int(3*s)))
    q=random.Random(2);y=680
    for i,t in enumerate(('BOX 2','BOX 3','BOX 4','BOX 5','BOX 6')):
        d.rectangle(p(70,y,1170,y+150),outline=(60,60,62),width=max(1,int(3*s)));d.text(p(92,y+28),t,font=sfont(int(26*s)),fill=(60,60,62),anchor='lm');x=92
        while x<1090:w=q.randint(30,120);w=min(w,1140-x);d.rectangle(p(x,y+62,x+w,y+74),fill=(150,148,144));x+=w+16
        y+=170
    d.text(p(620,1590),'FOR OFFICE USE. DO NOT BECOME ANYTHING BELOW THIS LINE.',font=sfont(int(28*s),False),fill=(70,70,72),anchor='mm');d.rectangle(p(840,1620,1170,1710),outline=(90,90,90),width=max(1,int(3*s)));return im
FW9,FH9=.210,.297;V0,V1=1-638/1754,1-338/1754       # strip region of the page, v up: 300 px = 50.8 mm
def strip_img(k):
    def f():
        s=2.;im=form_page(s).crop((0,int(338*s),int(1240*s),int(638*s)));d=ImageDraw.Draw(im)
        if k:
            tmp=Image.new('L',im.size,0);e=ImageDraw.Draw(tmp);c=glob.glob('/usr/share/fonts/**/LiberationSerif-Italic.ttf',recursive=True);fn=ImageFont.truetype(c[0],176) if c else sfont(176);x=545*s+40;q=random.Random(4);base=236*s
            for ch in 'Still Mr. Finley.':
                e.text((x,base+q.uniform(-7,7)),ch,font=fn,fill=255,anchor='ls',stroke_width=q.choice((2,3,4)));x+=e.textlength(ch,font=fn)+3
            a=np.asarray(tmp.filter(ImageFilter.GaussianBlur(2.2))).astype(float)/255;h=np.random.default_rng(1).random((a.shape[0]//4+1,a.shape[1]//4+1)).repeat(4,0).repeat(4,1)[:a.shape[0],:a.shape[1]];a=np.clip(a*1.5-.55*h,0,1)*.93;im=pil(np.asarray(im)*(1-a[...,None])+np.array((34,27,24))*a[...,None])
        if k>1:
            st=Image.new('L',(900,360),0);e=ImageDraw.Draw(st);e.rounded_rectangle((14,14,886,346),30,outline=255,width=20);e.text((450,180),'FILED',font=sfont(250),fill=255,anchor='mm');st=st.resize((560,224),Image.LANCZOS).rotate(7,expand=True,resample=Image.BICUBIC);a=np.zeros(im.size[::-1]);y,x=14,int(im.size[0]-st.size[0]-170);b=np.asarray(st).astype(float)/255;b=b[:a.shape[0]-y];a[y:y+b.shape[0],x:x+b.shape[1]]=b;n=np.resize(fb(1024,160,1.2),a.shape);a*=np.clip(.80+.25*n,.15,.92);im=pil(np.asarray(im)*(1-a[...,None])+np.array((150,24,20))*a[...,None])
        return im
    return f
TEX=dict(floor=t_floor,wall=t_wall,marble=t_marble,dmarble=t_dmarble,stone=t_stone,wood=t_wood,paintu=lambda:t_paint(1),paintl=lambda:t_paint(0),lino=t_lino,smudge=t_smudge,road=t_road,page=t_page,street=t_street,hazy=t_hazy,form9=form_page,strip0=strip_img(0),strip1=strip_img(1),strip2=strip_img(2),**POST)
_im={}
def tex(k):
    if k in _im:return _im[k]
    p=TX+'bu2_%s.png'%k
    if not os.path.exists(p):
        im=TEX[k]()
        if os.environ.get('NOTEX'):
            a=np.asarray(im.convert('RGBA')).astype(np.float32)[::-1]/255;b=bpy.data.images.new('bu_'+k,im.width,im.height);b.pixels.foreach_set(np.ascontiguousarray(a).ravel());b.update();_im[k]=b;return b
        q=TX+'bu2_%s.%d.tmp.png'%(k,os.getpid());im.save(q);os.replace(q,p)
    _im[k]=bpy.data.images.load(p,check_existing=True);return _im[k]
# ================= materials
_m={}
def M(k):
    if k not in _m:_m[k]=MATS[k]()
    return _m[k]
def tm(name,t,rough=.5,coat=0,tint=None,r2=None,metal=0,color=None,bump=0,em=0,spec=.5):
    """image material; r2: roughness follows the picture's darkness from rough (light) to r2 (dark)"""
    m=mat(name,rough=rough,coat=coat,metal=metal,color=color,spec=spec);nt=m.node_tree;b=nt.nodes['Principled BSDF'];i=nt.nodes.new('ShaderNodeTexImage');i.image=tex(t);out=i.outputs[0]
    if r2 is not None:
        g=nt.nodes.new('ShaderNodeMapRange');g.inputs['To Min'].default_value=r2;g.inputs['To Max'].default_value=rough;nt.links.new(out,g.inputs[0]);nt.links.new(g.outputs[0],b.inputs['Roughness'])
    if bump:u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.004;nt.links.new(out,u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
    if not color:
        if tint:x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;nt.links.new(out,x.inputs[6]);x.inputs[7].default_value=(*tint,1);out=x.outputs[2]
        nt.links.new(out,b.inputs['Base Color'])
        if em:nt.links.new(out,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;m.cycles.emission_sampling='NONE'
    return m
def glow(name,c,s,base=(.8,.8,.8)):m=emis(mat(name,color=base,rough=.4),c,s);m.cycles.emission_sampling='NONE';return m
def card(name,t,s):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');e=nt.nodes.new('ShaderNodeEmission');i=nt.nodes.new('ShaderNodeTexImage');i.image=tex(t);e.inputs[1].default_value=s;nt.links.new(i.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return m
def shaftmat():
    m=bpy.data.materials.new('shaft');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes.new;o=N('ShaderNodeOutputMaterial');a=N('ShaderNodeAttribute');a.attribute_name='g';e=N('ShaderNodeEmission');e.inputs[0].default_value=(1,.80,.55,1);t=N('ShaderNodeBsdfTransparent');s=N('ShaderNodeAddShader');nt.links.new(a.outputs['Fac'],e.inputs[1]);nt.links.new(e.outputs[0],s.inputs[0]);nt.links.new(t.outputs[0],s.inputs[1]);nt.links.new(s.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return m
MATS=dict(
 floor=lambda:tm('bfloor','floor',.20,.0,(.92,.90,.87),.38),wall=lambda:tm('bwall','wall',.55,0,(.95,.93,.89)),marble=lambda:tm('bmarble','marble',.28,0,(.95,.93,.89)),dmarble=lambda:tm('bdmarble','dmarble',.22),
 stone=lambda:tm('bstone','stone',.85,0,(.92,.88,.80),bump=.5),smarble=lambda:tm('bsmarble','marble',.42,0,(.74,.70,.64)),wood=lambda:tm('bwood','wood',.36,.18,(1.05,.96,.88),.5),wtop=lambda:tm('bwtop','wood',.22,.35,(1.25,1.1,.98),.36),
 gold=lambda:mat('bgold',color=(.66,.45,.17),rough=.42,metal=.45),brz=lambda:mat('bbrz',color=(.13,.085,.04),rough=.4,metal=.6),
 brass=lambda:tm('bbrass','smudge',.20,0,None,.44,1,(.60,.40,.16)),dbrass=lambda:tm('bdbrass','smudge',.34,0,None,.55,1,(.22,.15,.075)),steel=lambda:tm('bsteel','smudge',.28,0,None,.5,1,(.25,.24,.225)),
 paintu=lambda:tm('bpu','paintu',.42,.1,(.86,.84,.78),bump=.4),paintl=lambda:tm('bpl','paintl',.34,.2,(.86,.82,.78),bump=.4),lino=lambda:tm('blino','lino',.30,0,None,.5),
 plaster=lambda:mat('bplaster',color=(.52,.48,.40),rough=.9),cream=lambda:mat('bcream',color=(.60,.55,.45),rough=.7),dark=lambda:mat('bdark',color=(.028,.024,.020),rough=.5),iron=lambda:mat('biron',color=(.05,.045,.04),rough=.45,metal=.6),black=lambda:mat('bblack',color=(.004,.004,.004),rough=1),
 ox=lambda:mat('box',color=(.20,.030,.020),rough=.35,coat=.3),enamel=lambda:mat('benamel',color=(.70,.67,.58),rough=.22,coat=.5),rope=lambda:mat('brope',color=(.17,.018,.016),rough=.9),felt=lambda:mat('bfelt',color=(.055,.075,.045),rough=.95),
 paper=lambda:mat('bpaper',color=(.70,.67,.59),rough=.85),page=lambda:tm('bpage','page',.8),folder=lambda:mat('bfolder',color=(.36,.27,.165),rough=.8),folder2=lambda:mat('bfolder2',color=(.22,.12,.085),rough=.8),
 globe=lambda:glow('bglobe',(1,.82,.58),1.7),tube=lambda:glow('btube',(1,.93,.78),5),digit=lambda:glow('bdigit',(1,.32,.06),3.2,(.05,.01,.0)),bulb=lambda:glow('bbulb',(1,.72,.38),4),
 hazy=lambda:card('bhazy','hazy',2.6),street=lambda:card('bstreet','street',.95),streetb=lambda:card('bstreetb','street',1.35),shaft=shaftmat,face=lambda:mat('bface',color=(.72,.68,.57),rough=.35,coat=.3),
 glassd=lambda:mat('bglassd',color=(.05,.045,.04),rough=.08,coat=1),frost=lambda:glow('bfrost',(1,.86,.66),.07,(.36,.32,.25)),
 leaf=lambda:noise_mat('bleaf',(.045,.10,.022),(.11,.17,.04),5,.5,.0),soil=lambda:mat('bsoil',color=(.03,.02,.014),rough=1),
 road=lambda:tm('broad','road',.80,0,None,.62,bump=.3),pave=lambda:tm('bpave','stone',.85,0,(.62,.60,.57)),**{k:(lambda k=k:tm('b'+k,k,.7)) for k in POST})
SC=dict(floor=3,wall=2.6,marble=1.9,dmarble=1.4,stone=2.4,smarble=2.3,wood=.62,wtop=.62,brass=.5,dbrass=.5,steel=.6,paintu=1.0,paintl=1.0,lino=1.6,pave=2.8,road=4.)       # metres one picture covers
# ================= mesh builder: everything of one group goes into one object
_cb=None
def _cbox():
    """topology of a box with chamfered edges: 8 corners x 3"""
    global _cb
    if _cb is None:
        S=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]);ix=lambda s,a:3*[tuple(q) for q in S].index(tuple(s))+a;F=[]
        def s3(d):v=[0,0,0];[v.__setitem__(k,x) for k,x in d.items()];return v
        for a in range(3):
            b,c=(a+1)%3,(a+2)%3
            for s in(-1,1):F.append([ix(s3({a:s,b:p,c:q}),a) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))][::s])
            for s in(-1,1):
                for u in(-1,1):F.append([ix(s3({a:s,b:u,c:-1}),a),ix(s3({a:s,b:u,c:1}),a),ix(s3({a:s,b:u,c:1}),b),ix(s3({a:s,b:u,c:-1}),b)])
        for q in S:F.append([ix(q,0),ix(q,1),ix(q,2)])
        co=np.repeat(S,3,0)*1.;ax=np.tile(np.arange(3),8);ins=np.ones((24,3));ins[np.arange(24),ax]=0;P=co*(1-ins*.1);G=[]
        for f in F:
            p=P[f];n=np.cross(p[1]-p[0],p[2]-p[0]);G.append(f if n@p.mean(0)>0 else f[::-1])
        nrm=[int(np.argmax(abs(P[f].mean(0)))) for f in G];_cb=(co,ins,G,nrm)
    return _cb
class Bld:
    def __init__(s,off=(0,0,0),seed=1):s.v=[];s.n=0;s.f=[];s.uv=[];s.mi=[];s.sm=[];s.mats=[];s.off=Vector(off);s.r=random.Random(seed)
    def mi_(s,k):
        if k not in s.mats:s.mats.append(k)
        return s.mats.index(k)
    def add(s,V,F,k,uv=None,smooth=False,X=None):
        """V n x 3, F faces; uv per face corner or None: planar by the face's main axis, k: material name"""
        V=np.asarray(V,float).reshape(-1,3);sc_=SC.get(k,1.);i=s.mi_(k)
        if uv is None:
            uv=[];lo,hi=V.min(0),V.max(0);wd=k in('wood','wtop');L=int(np.argmax(hi-lo));o=np.array([s.r.random(),s.r.random()]) if wd or k in('brass','dbrass','steel','marble','dmarble') else np.zeros(2)
            for f in F:
                p=V[list(f)];n=np.zeros(3)
                for q in range(len(f)):n+=np.cross(p[q]-p[0],p[(q+1)%len(f)]-p[0])
                a=int(np.argmax(abs(n)));b=[q for q in range(3) if q!=a]
                if wd and L==b[0]:b=b[::-1]
                uv+=list(p[:,b]/sc_*((1,.45) if wd else (1,1))+o)
        if X is not None:V=V@np.array(X.to_3x3()).T+np.array(X.translation)
        s.v.append(V);s.f+=[tuple(int(q)+s.n for q in f) for f in F];s.uv+=[tuple(q) for q in uv];s.mi+=[i]*len(F);s.sm+=[smooth]*len(F);s.n+=len(V)
    def box(s,x0,x1,y0,y1,z0,z1,k,bev=.006,X=None):
        c,ins,F,_=_cbox();lo=np.array((x0,y0,z0),float);hi=np.array((x1,y1,z1),float);h=(hi-lo)/2;b=min(bev,h.min()*.45)
        if bev<=0:
            q=quadbox(x0,x1,y0,y1,z0,z1);s.add(*q,k,X=X);return
        s.add((lo+hi)/2+c*(h-ins*b),F,k,X=X)
    def quad(s,p,k,uv=((0,0),(1,0),(1,1),(0,1)),X=None):s.add(p,[(0,1,2,3)],k,uv=None if uv is None else list(uv),X=X)
    def lathe(s,pr,k,c=(0,0,0),n=24,X=None,sm=True,cap=True,a0=0,a1=2*PI):
        full=abs(a1-a0-2*PI)<1e-6;m=n if full else n+1;V=[(c[0]+r*math.cos(a0+(a1-a0)*i/n),c[1]+r*math.sin(a0+(a1-a0)*i/n),c[2]+z) for r,z in pr for i in range(m)];F=[];uv=[];sc_=SC.get(k,1.);rr=max(r for r,_ in pr)
        for j in range(len(pr)-1):
            for i in range(n):
                F.append((j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i));u=(a1-a0)*rr/n/sc_;uv+=[(i*u,pr[j][1]/sc_),(i*u+u,pr[j][1]/sc_),(i*u+u,pr[j+1][1]/sc_),(i*u,pr[j+1][1]/sc_)]
        s.add(V,F,k,uv=uv,smooth=sm,X=X)
        if cap and full:
            for j,rv in((0,1),(len(pr)-1,0)):
                r,z=pr[j]
                if r>1e-4:s.add([(c[0]+r*math.cos(2*PI*i/n),c[1]+r*math.sin(2*PI*i/n),c[2]+z) for i in range(n)],[tuple(range(n))[::-1] if rv else tuple(range(n))],k,X=X)
    def tube(s,pts,r,k,n=10):
        """round bar through the points"""
        P=[Vector(p) for p in pts];V=[];up=Vector((0,0,1))
        for i,p in enumerate(P):
            d=((P[min(i+1,len(P)-1)]-P[max(i-1,0)])).normalized();x=d.cross(up if abs(d.z)<.95 else Vector((1,0,0))).normalized();y=d.cross(x);V+=[p+x*r*math.cos(2*PI*q/n)+y*r*math.sin(2*PI*q/n) for q in range(n)]
        s.add([tuple(v) for v in V],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)],k,smooth=True)
    def text(s,t,size,X,k,depth=.008,wide=1,maxw=None,bold=True,space=1.):
        V,F=glyphs(t,bold,space);V=V.copy();w=V[:,0].max()-V[:,0].min();f=size*wide if not maxw else min(size*wide,maxw/w);V[:,0]*=f;V[:,1]*=size;V[:,2]*=depth;s.add(V,F,k,uv=[(0,0)]*sum(map(len,F)) if k not in SC else None,X=X)
    def obj(s,name,where=None,orig=None):
        """orig: pivot point in set coordinates"""
        V=np.vstack(s.v);p=Vector(orig or(0,0,0));me=bpy.data.meshes.new(name);me.from_pydata((V-np.array(p)).tolist(),[],s.f);me.uv_layers.new().data.foreach_set('uv',np.asarray(s.uv,np.float32).ravel())
        for k in s.mats:me.materials.append(M(k))
        me.polygons.foreach_set('material_index',s.mi);me.polygons.foreach_set('use_smooth',s.sm);me.update()
        if any(s.sm):me.set_sharp_from_angle(angle=.7)
        o=bpy.data.objects.new(name,me);sc().objects.link(o);o.location=s.off+p
        if where is not None:where.append(o)
        return o
def quadbox(x0,x1,y0,y1,z0,z1):return [(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]
_g={}
def glyphs(t,bold=True,space=1.):
    """extruded letters, cap height 1, centred, z 0..1"""
    if (t,bold,space) not in _g:
        c=bpy.data.curves.new('t','FONT');c.body=t;c.align_x='CENTER';c.extrude=.5;c.resolution_u=2;c.size=1;c.space_character=space;g=glob.glob('/usr/share/fonts/**/LiberationSerif-%s.ttf'%('Bold' if bold else 'Regular'),recursive=True)
        if g:c.font=bpy.data.fonts.load(g[0],check_existing=True)
        o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();V=np.array([v.co for v in me.vertices]);F=[tuple(p.vertices) for p in me.polygons];e.to_mesh_clear();bpy.data.objects.remove(o);bpy.data.curves.remove(c)
        V[:,1]/=.66;V[:,1]-=.5;V[:,0]/=.66;V[:,0]-=(V[:,0].max()+V[:,0].min())/2;V[:,2]+=.5;_g[t,bold,space]=(V,F)
    return _g[t,bold,space]
# ================= bookkeeping
SETS={};WORLD={};ST=dict(shutter=1.,hatch=[1.,1.],doors=0.,ndoor=0.,ladies=0.,clock=(15,30),sclock=(16,40),serving=4,soon=(False,0),paper=True,ropes=True,shafts=True,roof=True)
P={};CUR=[None];_w0=[None]
def _light(L,n,t,loc,dr,en,col,off,gl=True,**k):
    l=bpy.data.objects.new(n,bpy.data.lights.new(n,t));l.location=off+Vector(loc);l.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.color=col
    for a,b in k.items():setattr(l.data,a,b)
    sc().objects.link(l);l.visible_camera=False;l.visible_glossy=gl;L.append(l);return l
def _world(name,hz,zn,s):
    w=bpy.data.worlds.new(name);w.use_nodes=True;nt=w.node_tree;b=nt.nodes['Background'];b.inputs[1].default_value=s;c=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[1].position=.45;e[0].color=(*hz,1);e[1].color=(*zn,1);nt.links.new(c.outputs['Generated'],x.inputs[0]);nt.links.new(x.outputs['Z'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs[0]);w.cycles.sampling_method='NONE';return w
def _use(n):
    s=bpy.context.scene
    if s.world and s.world not in WORLD.values():_w0[0]=s.world
    if n and n not in SETS:
        SETS[n]=[];BUILD[n](SETS[n],OFF[n]);[o.update_tag() for o in SETS[n]]
    CUR[0]=n
    for k,L in SETS.items():
        for o in L:o.hide_render=k!=n
    if n:
        if s.world is not WORLD[n]:s.world=WORLD[n]
        _state()
    elif _w0[0]:s.world=_w0[0]
def use_lobby():_use('lobby')
def use_basement():_use('basement')
def use_steps():_use('steps')
def use_none():_use(None)
def _vis(k,on,s):
    for o in P.get(k,()):o.hide_render=not(on and CUR[0]==s)
def _hands(k,h,m):
    if k in P:hh,mh=P[k];mh.rotation_euler=(0,2*PI*m/60,0);hh.rotation_euler=(0,2*PI*((h%12)+m/60)/12,0)
def _state():
    for k in(0,1):hatch(k,ST['hatch'][k])
    shutter(ST['shutter']);doors(ST['doors']);ndoor(ST['ndoor']);ladies(ST['ladies']);clock(*ST['clock']);sclock(*ST['sclock']);serving(ST['serving']);soon(*ST['soon']);paper(ST['paper']);ropes(ST['ropes']);shafts(ST['shafts']);roof(ST['roof'])
def shutter(k):
    ST['shutter']=k
    if 'shutter' in P:P['shutter'].location.z=1.10+1.22*k
def hatch(i,k):
    ST['hatch'][i]=k
    if 'hatch' in P:P['hatch'][i].location.z=1.05+.76*k
def doors(k):
    ST['doors']=k
    for q in('ldoors','sdoors'):
        if q in P:P[q][0].rotation_euler=(0,0,math.radians(96*k));P[q][1].rotation_euler=(0,0,-math.radians(96*k))
def ndoor(k):
    ST['ndoor']=k
    if 'ndoor' in P:P['ndoor'].rotation_euler=(0,0,math.radians(100*k))
def ladies(k):
    ST['ladies']=k
    if 'ladies' in P:P['ladies'].rotation_euler=(0,0,math.radians(95*k))
def clock(h,m=0):ST['clock']=(h,m);_hands('lclock',h,m);_hands('bclock',h,m)
def sclock(h,m=0):ST['sclock']=(h,m);_hands('sclock',h,m)
def serving(n):
    ST['serving']=n
    if 'digits' in P:
        s=str(int(n)%100)
        for d,o in P['digits'].items():
            j,c=d;o.hide_render=CUR[0]!='lobby' or not((len(s)==1 and j==2 and c==s) or(len(s)==2 and j<2 and s[j]==c))
def soon(on=True,swing=0):
    ST['soon']=(on,swing);_vis('soon',on,'basement')
    for o in P.get('soon',()):o.rotation_euler=(0,math.radians(swing),0)
def paper(on=True):ST['paper']=on;_vis('lpaper',on,'lobby');_vis('bpaper',on,'basement')
def ropes(on=True):ST['ropes']=on;_vis('ropes',on,'lobby')
def shafts(on=True):ST['shafts']=on;_vis('shafts',on,'lobby')
def roof(on=True):
    ST['roof']=on
    for o in P.get('roof',()):o.visible_camera=on
def stepz(y):return 0. if y<-1.6 else min(1.2,.15*(1+int((y+1.6)/(2.6/7)+1e-6)))
def galz(y):return 0. if y<-4.5 else 3.2 if y>=1.2 else 3.2/19*(1+int((y+4.5)/.3+1e-6))
# ================= shared furniture
def panel(b,x0,x1,z0,z1,y,k='wood',X=None,fr=.09,d=.022):
    """raised panel on a front that faces -y at y"""
    b.box(x0,x1,y-.004,y+.03,z0,z1,k,.004,X);b.box(x0,x1,y-d,y,z0,z0+fr,k,.006,X);b.box(x0,x1,y-d,y,z1-fr,z1,k,.006,X);b.box(x0,x0+fr,y-d,y,z0+fr,z1-fr,k,.006,X);b.box(x1-fr,x1,y-d,y,z0+fr,z1-fr,k,.006,X)
    if x1-x0>3.2*fr:b.box(x0+1.5*fr,x1-1.5*fr,y-d*.7,y,z0+1.5*fr,z1-1.5*fr,k,.012,X)
def doorleaf(off,w,h,L,name,piv,k='wood',glass=False,left=True,th=.045,kick=True,knob='brass',word=None):
    """leaf in the xz plane, front at -y; hinge on its left or right edge at piv"""
    b=Bld(off,hash(name)%99);px,py,pz=piv;x0=px if left else px-w;x1=x0+w;z0=pz
    if glass:
        s=.11
        b.box(x0,x0+s,py-th/2,py+th/2,z0,z0+h,k);b.box(x1-s,x1,py-th/2,py+th/2,z0,z0+h,k);b.box(x0+s,x1-s,py-th/2,py+th/2,z0,z0+.95,k);b.box(x0+s,x1-s,py-th/2,py+th/2,z0+h-.13,z0+h,k);b.box(x0+s,x1-s,py-.006,py+.006,z0+.95,z0+h-.13,'frost',0)
        for q in(1,-1):panel(b,x0+s+.03,x1-s-.03,z0+.24,z0+.85,py-th/2 if q>0 else -(py+th/2),X=None if q>0 else Matrix.Rotation(PI,4,'Z')@Matrix.Translation((-(x0+x1),0,0)),fr=.05,d=.012)
        if word:b.text(word,.095,T((x0+x1)/2,py-.0065,z0+1.55),'dark',.001,maxw=w-2*s-.08)
    else:
        b.box(x0+.002,x1-.002,py-th/2,py+th/2,z0,z0+h,k);n=max(2,round(h/1.15))
        for i in range(n):
            a,c=z0+.12+(h-.2)*i/n,z0+.04+(h-.2)*(i+1)/n
            for q in(1,-1):panel(b,x0+.09,x1-.09,a,c,py-th/2 if q>0 else -(py+th/2),X=None if q>0 else Matrix.Rotation(PI,4,'Z')@Matrix.Translation((-(x0+x1),0,0)),fr=.07,d=.018)
    if kick:b.box(x0+.03,x1-.03,py-th/2-.02,py+th/2+.02,z0+.02,z0+.20,knob,.003)
    kx=(x1-.065) if left else (x0+.065);kz=z0+1.04
    for q in(1,-1):
        X=Matrix.Translation((kx,py+q*(th/2),kz))@Matrix.Rotation(-q*PI/2,4,'X');b.lathe([(.035,0),(.035,.006),(.011,.012),(.010,.040),(.026,.048),(.031,.062),(.026,.076),(.0,.080)],knob,X=X,n=20)
    return b.obj(name,L,(px,py,pz))
def clockface(b,x,y,z,r,L,name,off,rim='wood',yaw=0):
    """face towards -y; returns the hands"""
    X=T(x,y,z);n=48;b.lathe([(r*1.16,0),(r*1.16,.03),(r*1.10,.055),(r*1.02,.06),(r*1.0,.03)],rim,X=X,n=n,cap=False);b.lathe([(r*1.03,.05),(r*1.03,.064),(r*.985,.066),(r*.98,.03)],'brass',X=X,n=n,cap=False);b.add([(r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n),.022) for i in range(n)],[tuple(range(n))],'face',uv=[(0,0)]*n,X=X)
    for i in range(60):
        R_=X@Matrix.Rotation(-i*PI/30,4,'Z');w=r*(.016 if i%5==0 else .005);b.box(-w,w,r*(.86 if i%5==0 else .90),r*.95,.022,.0235,'dark',0,R_)
    for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):a=i*PI/6;b.text(t,r*.17,X@Matrix.Translation((r*.70*math.sin(a),r*.70*math.cos(a),.022)),'dark',.0015,wide=.85)
    H=[]
    for ln,w,d in((r*.50,r*.045,.034),(r*.80,r*.030,.044)):
        h=Bld(off);h.add([(x-w,y-d,z-r*.16),(x+w,y-d,z-r*.16),(x+w*.55,y-d,z+ln*.9),(x,y-d,z+ln),(x-w*.55,y-d,z+ln*.9)],[(0,1,2,3,4)],'dark',uv=[(0,0)]*5);h.lathe([(w*1.8,0),(w*1.8,.004),(0,.005)],'dark',X=T(x,y-d,z),n=16,cap=False);H.append(h.obj(name+'h',L,(x,y-d,z)))
    P[name]=H
def stack(b,x,y,z,n=12,k='paper',yaw=0,w=.105,h=.148,th=.0035,top=True):
    r=b.r;q=0
    for i in range(n):
        t=th*r.uniform(.6,2.6);X=Matrix.Translation((x+r.uniform(-.006,.006),y+r.uniform(-.006,.006),z+q))@Matrix.Rotation(math.radians(yaw+r.uniform(-4,4)*(1 if r.random()<.8 else 3)),4,'Z');b.box(-w,w,-h,h,0,t,k if r.random()<.86 or k!='paper' else 'folder',0,X);q+=t+.0004
    if top:b.quad([(-w,-h,q+.0005),(w,-h,q+.0005),(w,h,q+.0005),(-w,h,q+.0005)],'page',X=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z'))
    return z+q
def cabinet(b,x0,x1,z1,y,nx,nz,X=None,dep=.45,z0=.12):
    """card-index drawers, front faces -y at y"""
    b.box(x0,x1,y,y+dep,0,z1,'wood',.01,X);b.box(x0-.02,x1+.02,y-.02,y+dep,0,z0,'wood',.008,X);b.box(x0-.03,x1+.03,y-.04,y+dep,z1,z1+.05,'wtop',.012,X);dx=(x1-x0-.04)/nx;dz=(z1-z0-.04)/nz
    for i in range(nx):
        for j in range(nz):
            a=x0+.02+i*dx;c=z0+.02+j*dz;o=.018+(.10*b.r.random() if b.r.random()<.05 else 0);b.box(a+.008,a+dx-.008,y-o,y+.01,c+.008,c+dz-.008,'wood',.005,X);m=a+dx/2;b.box(m-.04,m+.04,y-o-.004,y-o,c+dz*.56,c+dz*.82,'brass',.002,X);b.box(m-.033,m+.033,y-o-.0055,y-o-.003,c+dz*.60,c+dz*.78,'paper',0,X);b.box(m-.03,m+.03,y-o-.022,y-o,c+dz*.26,c+dz*.36,'brass',.005,X)
def column(b,x,y,z0,z1,r,k='marble',n=32,base=True,a0=0,a1=2*PI,flute=0):
    h=z1-z0;pr=[(r*1.32,.10),(r*1.34,.13),(r*1.30,.17),(r*1.14,.19),(r*1.12,.22),(r*1.22,.25),(r*1.20,.28),(r*1.0,.31),(r*1.0,h*.35),(r*.88,h-.38),(r*.96,h-.36),(r*.96,h-.33),(r*.88,h-.31),(r*.88,h-.24),(r*1.18,h-.12)]
    if flute:
        V=[];F=[];m=96
        for q,(rr,z) in enumerate(pr):
            for i in range(m):
                a=2*PI*i/m;g=rr*(1-.05*(.5-.5*math.cos(a*20))**.6 if 7<=q<=9 else 1);V.append((x+g*math.cos(a),y+g*math.sin(a),z0+z))
        F=[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(pr)-1) for i in range(m)];b.add(V,F,k,smooth=True)
    else:b.lathe(pr,k,(x,y,z0),n,cap=False,a0=a0,a1=a1)
    b.box(x-r*1.38,x+r*1.38,y-r*1.38,y+r*1.38,z0,z0+.10,k,.012);b.box(x-r*1.3,x+r*1.3,y-r*1.3,y+r*1.3,z1-.12,z1,k,.012)
def pendant(b,x,y,z,H,r=.19):
    b.lathe([(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(.02,PI-.35,12)],'globe',(x,y,z),20,cap=False);b.lathe([(r*.36,r*.93),(r*.44,r*1.0),(r*.40,r*1.12),(r*.16,r*1.3),(.012,r*1.5)],'brass',(x,y,z),20,cap=False);b.box(x-.007,x+.007,y-.007,y+.007,z+r*1.4,H,'brass',0)
def bench(b,x,y,w,X=None):
    b.box(x-w/2,x+w/2,y-.22,y+.22,.40,.45,'wtop',.01,X);b.box(x-w/2,x+w/2,y+.18,y+.215,.52,.95,'wood',.01,X)
    for s in(-1,1):b.box(x+s*(w/2-.06)-.04,x+s*(w/2-.06)+.04,y-.20,y+.22,0,.95 if 0 else .62,'wood',.01,X);b.box(x+s*(w/2-.06)-.05,x+s*(w/2-.06)+.05,y-.25,y+.20,.62,.66,'wood',.012,X)
    b.box(x-w/2+.1,x+w/2-.1,y-.03,y+.0,.14,.22,'wood',.006,X)
def board(b,X,w,h,face,rim='brass',d=.02,e=.018):
    b.box(-w/2,w/2,-h/2,h/2,0,d,face,.004,X);b.box(-w/2-e,w/2+e,-h/2-e,-h/2,0,d+.01,rim,.004,X);b.box(-w/2-e,w/2+e,h/2,h/2+e,0,d+.01,rim,.004,X);b.box(-w/2-e,-w/2,-h/2,h/2,0,d+.01,rim,.004,X);b.box(w/2,w/2+e,-h/2,h/2,0,d+.01,rim,.004,X)
def nosmoking(b,X,w=1.0,h=.72):
    board(b,X,w,h,'enamel');u=X@Matrix.Translation((0,0,.02));b.box(-w/2+.03,w/2-.03,h/2-.045,h/2-.030,0,.002,'ox',0,u);b.box(-w/2+.03,w/2-.03,-h/2+.030,-h/2+.045,0,.002,'ox',0,u);b.text('NO SMOKING.',h*.24,u@Matrix.Translation((0,h*.17,0)),'ox',.003,maxw=w*.86);b.text('NO SMOULDERING.',h*.24,u@Matrix.Translation((0,-h*.17,0)),'ox',.003,maxw=w*.86)
def fern(b,x,y,z,seed=4,n=34,s=1.):
    r=random.Random(seed)
    for k in range(n):
        a=k*2.4+r.uniform(-.2,.2);L=s*r.uniform(.55,.95);el=r.uniform(.9,1.45);dr=r.uniform(1.3,2.3);p=np.array((x+.05*math.cos(a),y+.05*math.sin(a),z));V=[];F=[];m=17;d0=np.array((math.cos(a),math.sin(a),0));sd=np.array((-math.sin(a),math.cos(a),0))
        for i in range(m):
            q=i/(m-1);e=el-dr*q**1.4;d=d0*math.cos(e)+np.array((0,0,math.sin(e)));up=np.cross(sd,d);l=.155*s*math.sin(PI*min(1,q*.90+.10))**.8+.008;w=L/m*.46
            if q>.10:
                for g in(-1,1):o=len(V);t=p+sd*g*l+d*l*.35+up*l*r.uniform(-.25,.1);h=p+sd*g*l*.45+d*l*.1;V+=[p-d*w*.6,h-d*w,t,h+d*w+up*.004,p+d*w*.6];F.append(tuple(range(o,o+5))[::g])
            o=len(V);V+=[p-sd*.0035,p+sd*.0035,p+d*L/m+sd*.003,p+d*L/m-sd*.003];F.append((o,o+1,o+2,o+3));p=p+d*L/m
        b.add(V,F,'leaf')
# ================= lobby
WY=(-4.5,-1.,2.5,6.);WW=.86;WZ0,WZS=1.35,4.05         # window centres, half width, sill, spring of the arch
SUN=Vector((1,.34,-.40))
def lobby(L,off):
    H=6.;b=Bld(off,1)
    b.quad([(-7,-9,0),(7,-9,0),(7,9,0),(-7,9,0)],'floor',None)
    for x0,x1,y0,y1 in((-6.62,6.62,-8.82,-8.62),(-6.62,-6.42,-8.62,8.2),(5.2,5.35,1.4,8.2)):b.box(x0,x1,y0,y1,-.01,.0015,'dmarble',0)
    # window wall x=-7
    u=-9.
    for c in WY+(None,):
        a=c-WW if c is not None else 9.;b.box(-7.4,-7,u,a,0,H,'wall',0)
        if c is None:break
        d=c+WW;b.box(-7.4,-7,a,d,0,WZ0,'wall',0);n=16;zt=WZS+WW+.12;b.box(-7.4,-7,a,d,zt,H,'wall',0);ar=[(c-WW*math.cos(PI*i/n),WZS+WW*math.sin(PI*i/n)) for i in range(n+1)]
        for (y0,z0),(y1,z1) in zip(ar,ar[1:]):b.add([(-7,y0,z0),(-7,y1,z1),(-7,y1,zt),(-7,y0,zt)],[(0,1,2,3)],'wall');b.add([(-7.4,y0,z0),(-7.4,y1,z1),(-7,y1,z1),(-7,y0,z0)],[(0,1,2,3)],'wall')
        V=[];m=n+1
        for rr,x in((WW+.16,-7.0),(WW+.16,-6.93),(WW+.03,-6.93),(WW,-6.97),(WW,-7.05)):V+=[(x,c-rr*math.cos(PI*i/n),WZS+rr*math.sin(PI*i/n)) for i in range(m)]
        b.add(V,[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(4) for i in range(n)],'marble')
        for g in(-1,1):e=sorted((c+g*WW,c+g*(WW+.16)));b.box(-7.02,-6.93,*e,WZ0,WZS,'marble',.012)
        b.box(-7.1,-6.80,a-.22,d+.22,WZ0-.09,WZ0,'marble',.015);b.box(-7.0,-6.90,a-.12,d+.12,WZ0-.28,WZ0-.09,'marble',.02);b.box(-7.02,-6.90,c-.12,c+.12,WZS+WW-.06,WZS+WW+.30,'marble',.02)
        for y in(a+.03,c-.42,c,c+.42,d-.03):
            zz=WZS+math.sqrt(max(0,WW**2-(y-c)**2));b.box(-7.27,-7.21,y-.022,y+.022,WZ0,zz,'dbrass',0)
        for z in(WZ0+.03,2.05,2.75,3.45,WZS):b.box(-7.265,-7.215,a,d,z-(.03 if z==WZS else .018),z+(.03 if z==WZS else .018),'dbrass',0)
        u=d
    # other walls
    b.box(-7,-1.35,-9.4,-9,0,H,'wall',0);b.box(1.35,7,-9.4,-9,0,H,'wall',0);b.box(-1.35,1.35,-9.4,-9,4.35,H,'wall',0);b.box(-1.35,1.35,-9.25,-9.15,3.42,3.52,'wood')
    for x in(-.9,-.45,0,.45,.9):b.box(x-.02,x+.02,-9.22,-9.18,3.5,4.35,'dbrass',0)
    for a in((-1.62,-1.35),(1.35,1.62)):b.box(*a,-9.02,-8.88,0,4.35,'marble',.02)
    b.box(-1.75,1.75,-9.02,-8.84,4.35,4.75,'marble',.03);b.box(-1.85,1.85,-9.02,-8.78,4.75,4.87,'marble',.03);b.text('WAY OUT',.17,T(0,-8.84,4.55,180),'brz',.015)
    # +x wall with the cloakroom door and the way down to the basement
    b.box(7,7.4,-9,1.75,0,H,'wall',0);b.box(7,7.4,1.75,2.85,2.3,H,'wall',0);b.box(7,7.4,2.85,5.0,0,H,'wall',0);b.box(7,7.4,5.0,6.3,2.4,H,'wall',0);b.box(7,7.4,6.3,9,0,H,'wall',0)
    b.box(7.9,8,1.4,3.2,0,2.6,'plaster',0);b.box(7.05,8,1.2,1.4,0,2.6,'plaster',0);b.box(7.05,8,3.2,3.4,0,2.6,'plaster',0)
    for y0,y1,z in((1.75,2.85,2.3),(5.0,6.3,2.4)):
        for q in((y0-.13,y0),(y1,y1+.13)):b.box(6.93,7.03,*q,0,z,'wood',.01)
        b.box(6.90,7.03,y0-.18,y1+.18,z,z+.16,'wood',.015)
    for i in range(7):b.box(7.0+i*.28,7.3+i*.28,5.0,6.3,-.17*(i+1)-.6,-.17*i-.0,'marble',.01)
    b.box(7.4,9.4,4.9,5.0,-2,2.6,'paintu',0);b.box(7.4,9.4,6.3,6.4,-2,2.6,'paintu',0);b.box(9.0,9.1,4.9,6.4,-2,2.6,'paintu',0);b.box(7.0,9.4,4.9,6.4,2.4,2.5,'plaster',0)
    for t,y,z,w in(('LADIES’ CLOAKROOM',2.3,2.62,1.5),('WINDOW TWO',5.65,2.72,1.15)):board(b,T(6.96,y,z,-90),w,.22,'dmarble');b.text(t,.105,T(6.94,y,z,-90),'gold',.004,maxw=w*.88)
    # wall y=9 with Window One
    b.box(-7,-.95,9.0,9.35,0,H,'wall',0);b.box(.95,7,9.0,9.35,0,H,'wall',0);b.box(-.95,.95,9.0,9.10,2.32,H,'wall',0)
    b.box(-.95,.95,8.94,9.02,0,1.06,'wood',0)
    for x in(-1.10,1.10):b.box(x-.15,x+.15,8.80,9.02,1.10,2.32,'wood',.012);b.box(x-.10,x+.10,8.775,8.80,1.26,2.14,'wood',.012);b.box(x-.18,x+.18,8.76,9.02,2.18,2.32,'wtop',.015);b.box(x-.17,x+.17,8.77,9.02,1.10,1.20,'wtop',.012)
    b.box(-1.36,1.36,8.76,9.02,2.32,2.78,'wood',.012);b.box(-1.22,1.22,8.745,8.77,2.40,2.70,'dmarble',.006);b.text('WINDOW ONE',.17,T(0,8.745,2.55),'gold',.012,space=1.1)
    b.box(-1.50,1.50,8.68,9.02,2.78,2.90,'wtop',.02);b.box(-.72,.72,8.80,9.02,2.90,4.02,'wood',.015);b.add([(-.92,8.74,4.02),(.92,8.74,4.02),(0,8.74,4.40),(-.92,9.0,4.02),(.92,9.0,4.02),(0,9.0,4.40)],[(0,1,2),(1,4,5,2),(0,2,5,3),(0,3,4,1)],'wtop')
    for g in(-1,1):
        b.lathe([(.10,0),(.10,.03),(.05,.06),(.045,.10),(.09,.18),(.10,.24),(.05,.32),(.02,.36),(.0,.40)],'wtop',(g*1.30,8.86,2.90),20)
        for i in range(7):b.box(*sorted((g*(.72+i*.07),g*(.80+i*.07))),8.86,8.98,2.90,3.62-i*i*.014-i*.04,'wood',.01)
    clockface(b,0,8.80,3.44,.40,L,'lclock',off)
    b.text('BUREAU OF FORMS',.40,T(0,9.0,4.98),'brz',.035,space=1.12)
    b.box(-3.4,3.4,8.97,9.0,4.62,4.66,'brass',.004);b.box(-3.4,3.4,8.97,9.0,5.30,5.34,'brass',.004)
    # counter
    b.box(-3.2,3.2,8.27,8.33,.14,1.05,'wood',0);b.box(-3.2,-3.14,8.27,9.0,.0,1.05,'wood',0);b.box(3.14,3.2,8.27,9.0,0,1.05,'wood',0);b.box(-3.22,3.22,8.25,8.35,0,.14,'dmarble',.01);b.box(-3.28,3.28,8.20,9.04,1.055,1.10,'dmarble',.012);b.box(-3.24,3.24,8.225,8.30,1.0,1.055,'wtop',.015)
    for i in range(8):panel(b,-3.16+i*.79,-3.16+i*.79+.77,.17,.98,8.27)
    b.tube([(-3.1,8.13,.16),(3.1,8.13,.16)],.022,'brass')
    for x in(-3,-1,1,3):b.box(x-.015,x+.015,8.12,8.27,.10,.13,'brass',.003);b.box(x-.015,x+.015,8.12,8.15,0,.15,'brass',.003)
    for x in np.linspace(-3.05,3.05,14):
        if abs(x)>1.3:b.box(x-.009,x+.009,8.66,8.68,1.10,1.62,'brass',0)
    for g in(-1,1):
        for z in(1.36,1.62):b.box(*sorted((g*1.25,g*3.1)),8.655,8.685,z-.012,z+.012,'brass',.003)
    b.lathe([(.045,0),(.045,.006),(.040,.012),(.034,.030),(.018,.042),(.006,.046),(.006,.054),(0,.056)],'brass',(.62,8.36,1.10),24)
    # cabinets
    cabinet(b,3.45,6.85,2.35,8.5,10,9,dep=.5);cabinet(b,-6.85,-3.45,2.35,8.5,10,9,dep=.5)
    # clerk's office
    b.quad([(-2.6,9.0,0),(2.6,9.0,0),(2.6,11.8,0),(-2.6,11.8,0)],'lino',None);b.box(-2.7,-2.6,9.35,11.8,0,3,'plaster',0);b.box(2.6,2.7,9.35,11.8,0,3,'plaster',0);b.box(-2.7,2.7,11.8,11.9,0,3,'plaster',0);b.box(-2.7,2.7,9.1,11.9,3,3.1,'plaster',0)
    for j in range(6):b.box(-2.4,2.4,11.42,11.8,.10+j*.46,.13+j*.46,'wood',0)
    for x in(-2.4,-.8,.8,2.4):b.box(x-.02,x+.02,11.40,11.8,0,2.8,'wood',0)
    # pilasters, wainscot, cornice, ceiling
    for y in(-8.0 if 0 else -6.25,-2.75,.75,4.25,7.75):
        b.box(-7,-6.86,y-.24,y+.24,.30,5.3,'marble',.015);b.box(-7,-6.80,y-.30,y+.30,0,.30,'marble',.02);b.box(-7,-6.78,y-.32,y+.32,5.12,5.34,'marble',.03)
        if y<1:b.box(6.86,7,y-.24,y+.24,.30,5.3,'marble',.015);b.box(6.80,7,y-.30,y+.30,0,.30,'marble',.02);b.box(6.78,7,y-.32,y+.32,5.12,5.34,'marble',.03)
    for (x0,x1,y0,y1) in((-7,-6.95,-8.2,8.5),(6.95,7,-9,-4.6)):b.box(x0,x1,y0,y1,0,.22,'dmarble',.01);b.box(x0,x1,y0,y1,.98,1.06,'marble',.015)
    for q in((-6.95,-3.3),(3.3,6.95),(-3.3,3.3)):b.box(*q,8.95,9.0,2.92 if abs(q[0])!=3.3 or q[1]!=3.3 else 4.46,3.0 if abs(q[0])!=3.3 or q[1]!=3.3 else 4.52,'marble',.01)
    for d,z0,z1 in((.10,5.34,5.46),(.24,5.46,5.60),(.36,5.60,5.74)):
        b.box(-7,-7+d,-9,9,z0,z1,'cream',.02);b.box(7-d,7,-9,9,z0,z1,'cream',.02);b.box(-7,7,9-d,9,z0,z1,'cream',.02);b.box(-7,7,-9,-9+d,z0,z1,'cream',.02)
    for i in range(40):x=-6.7+i*.3436;b.box(x-.06,x+.06,8.70,8.78,5.48,5.59,'cream',0)
    c=Bld(off,2);c.quad([(-7,-9,H),(-7,9,H),(7,9,H),(7,-9,H)],'plaster')
    for y in(-9,-6.25,-2.75,.75,4.25,7.75):c.box(-7,7,y-.20,y+.20,5.70,H,'cream',.03)
    for x in(-3.5,0,3.5):c.box(x-.16,x+.16,-9,9,5.76,H,'cream',.03)
    for x in(-3,3):
        for y in(-4.5,-1.,2.5):pendant(c,x if x<0 else 2.6,y,4.35,H)
    P.setdefault('roof',[]).append(c.obj('lroof',L))
    # stairs and gallery
    s=Bld(off,3);n=19
    for i in range(n):z=3.2*(i+1)/n;y=-4.5+.3*i;s.box(5.62,7,y-.03,y+.32,z-.05,z,'marble',.008);s.box(5.66,7,y,y+.3,max(0,z-.40),z-.05,'marble',0)
    a=[(5.60,-4.5,0),(5.60,-4.2,0),(5.60,1.2,2.62),(5.60,1.2,3.2),(5.60,1.0,3.2),(5.60,-4.5,.17)];s.add([(5.58,y,z) for _,y,z in a]+[(5.68,y,z) for _,y,z in a],[(0,1,2,3,4,5)[::-1],(6,7,8,9,10,11)]+[(k,(k+1)%6,6+(k+1)%6,6+k) for k in range(6)],'marble')
    s.add([(5.655,-4.48,0),(5.655,1.2,0),(5.655,1.2,2.9),(5.655,-4.48,.14)],[(0,1,2,3)[::-1]],'wall');s.add([(5.64,-4.2,0),(5.64,1.2,0),(5.64,1.2,.22),(5.64,-3.9,.22)],[(0,1,2,3)[::-1]],'marble');s.quad([(5.70,1.2,0),(7,1.2,0),(7,1.2,2.95),(5.70,1.2,2.95)],'wall',None)
    s.box(5.05,7,1.2,9,2.95,3.2,'marble',.02);s.box(5.0,5.1,1.14,9,2.90,3.0,'marble',.02);s.box(5.08,7,1.22,9,2.94,2.955,'cream',0)
    for y in(1.5,4.4,7.2):column(s,5.3,y,0,2.95,.155,n=28)
    rail=[(5.63,-4.45,.17+.92),(5.63,1.25,3.2+.94)];s.tube(rail,.032,'brass');s.tube([(5.12,1.25,4.14),(5.12,8.95,4.14)],.032,'brass');s.tube([(5.12,1.25,4.14),(5.63,1.25,4.14)],.032,'brass')
    for i in range(38):y=-4.42+.15*i;z=3.2/n*(int((y+4.5)/.3)+1);s.box(5.62,5.64,y-.009,y+.009,z,1.09+(y+4.45)*3.05/5.7,'dbrass',0)
    for i in range(52):y=1.3+.15*i;s.box(5.11,5.13,y-.009,y+.009,3.2,4.13,'dbrass',0)
    s.box(5.09,5.15,1.24,8.95,3.28,3.31,'dbrass',0);s.box(5.54,5.72,-4.62,-4.44,0,1.12,'marble',.015);s.lathe([(.05,0),(.05,.03),(.03,.06),(.10,.13),(.11,.20),(.07,.28),(.0,.30)],'brass',(5.63,-4.53,1.12),20)
    s.obj('lstairs',L)
    # notary: partition, door, desk
    X0,X1=NDOOR.x-.47,NDOOR.x+.47;y=-8.2
    for x0,x1 in((-7,X0-.08),(X1+.08,-3.6)):
        b.box(x0,x1,y-.03,y+.03,0,2.55,'wood',.006);w=(x1-x0);m=max(1,round(w/.55))
        for i in range(m):
            p0,p1=x0+w*i/m+.02,x0+w*(i+1)/m-.02
            if p1-p0<.25:continue
            panel(b,-p1,-p0,.15,1.0,-(y+.03),X=Matrix.Rotation(PI,4,'Z'),fr=.05,d=.014);b.box(p0+.05,p1-.05,y+.028,y+.034,1.15,2.1,'frost',0)
            for q in((p0+.02,p0+.05),(p1-.05,p1-.02)):b.box(*q,y+.03,y+.05,1.10,2.15,'wood',.004)
    b.box(-3.66,-3.6,-9,y,0,2.55,'wood',0);b.box(-7,-3.55,y-.06,y+.07,2.55,2.66,'wtop',.015)
    for x in(X0-.04,X1+.04):b.box(x-.05,x+.05,y-.06,y+.065,0,2.35,'wtop',.01)
    b.box(X0-.09,X1+.09,y-.06,y+.07,2.12,2.24,'wtop',.01);b.box(X0-.05,X1+.05,y-.03,y+.03,2.24,2.55,'wood',0);board(b,T(NDOOR.x,y+.03,2.39,180),.78,.17,'dmarble');b.text('NOTARY',.10,T(NDOOR.x,y+.05,2.39,180),'gold',.004)
    b.box(-7,-3.6,-9,-8.98,0,2.6,'plaster',0)
    P['ndoor']=doorleaf(off,.93,2.11,L,'ndoor',(NDOOR.x-.465,y,.005),glass=True,left=True,kick=True)
    dx,dy=DESK.x,DESK.y;b.box(dx-.72,dx+.72,dy-.38,dy+.38,.715,.76,'wtop',.01);b.box(dx-.60,dx+.60,dy-.28,dy+.28,.7605,.764,'felt',0)
    for g in(-1,1):
        x=dx+g*.48;b.box(x-.20,x+.20,dy-.33,dy+.33,.06,.715,'wood',.008)
        for j in range(3):panel(b,-(x+.19),-(x-.19),.10+j*.20,.29+j*.20,-(dy+.33),X=Matrix.Rotation(PI,4,'Z'),fr=.03,d=.010)
    panel(b,-(dx+.28),-(dx-.28),.25,.70,-(dy+.31),X=Matrix.Rotation(PI,4,'Z'),fr=.05)
    X=T(dx-.02,dy+.30,.81,180)@Matrix.Rotation(-.30,4,'X');b.box(-.17,.17,-.035,.035,-.01,.0,'dbrass',.003,X);b.box(-.18,.18,-.045,-.035,-.03,.02,'wtop',.003,X);b.text('SPAGHETTI HANDS',.030,X,'gold',.0015,maxw=.30)
    x,y_=dx+.45,dy-.05;b.lathe([(.07,0),(.07,.012),(.015,.03),(.010,.30)],'brass',(x,y_,.76),20);b.lathe([(.0,.02),(.06,.0),(.085,-.05),(.095,-.10)],'felt',(x,y_-.0,1.13),20,cap=False,X=None)
    b.box(dx-.52,dx-.40,dy-.02,dy+.06,.76,.79,'dbrass',.004);b.box(dx-.51,dx-.41,dy-.01,dy+.05,.79,.793,'ox',0)     # stamp pad
    # ticket machine
    x,y_=TICKET.x,TICKET.y;b.lathe([(.20,0),(.20,.03),(.06,.06),(.045,.10),(.045,.84),(.08,.88)],'dbrass',(x,y_,0),24);b.box(x-.15,x+.15,y_-.11,y_+.11,.86,1.34,'ox',.014)
    X=T(x,y_-.11,0);b.lathe([(.075,0),(.075,.012),(.060,.014)],'brass',X=X@Matrix.Translation((0,1.22,0)),n=24);b.text('TAKE A',.026,X@Matrix.Translation((0,1.238,.014)),'dark',.001);b.text('NUMBER',.026,X@Matrix.Translation((0,1.204,.014)),'dark',.001);b.box(-.065,.065,1.03,1.06,0,.02,'brass',.004,X);b.box(-.05,.05,1.037,1.050,.0195,.021,'black',0,X);b.box(-.08,.08,.93,.95,0,.05,'brass',.004,X)
    # fern
    x,y_=FERN.x,FERN.y;b.box(x-.24,x+.24,y_-.24,y_+.24,0,.10,'dmarble',.015);b.box(x-.20,x+.20,y_-.20,y_+.20,.10,.52,'dmarble',.012);b.box(x-.24,x+.24,y_-.24,y_+.24,.52,.58,'dmarble',.015);b.lathe([(.10,.58),(.11,.61),(.17,.68),(.215,.80),(.215,.86),(.235,.875),(.235,.90),(.20,.90),(.19,.85)],'brass',(x,y_,0),32);b.lathe([(.20,.86),(.0,.875)],'soil',(x,y_,0),24,cap=False);fern(b,x,y_,.87)
    # benches, bin, floor sign
    for c in(-1.0,2.5):bench(b,0,0,1.9,Matrix.Translation((-6.62,c,0))@Matrix.Rotation(PI/2,4,'Z'))
    x,y_=-2.1,-6.2;b.lathe([(.17,0),(.17,.02),(.03,.05),(.014,.08),(.014,1.12)],'brass',(x,y_,0),24);nosmoking(b,T(x,y_-.0,1.42),.62,.44);nosmoking(b,T(x,y_-.0,1.42,180),.62,.44)
    b.lathe([(.14,0),(.15,.50),(.165,.51),(.165,.54),(.12,.54),(.11,.4)],'brass',(-1.95,-8.55,0),24)
    nosmoking(b,T(-2.22,8.985,2.32),1.22,.86)
    # now serving
    X=T(2.14,8.93,2.36);b.box(-.52,.52,-.40,.40,-.07,.05,'wood',.012,X);b.box(-.45,.45,-.32,.34,.05,.056,'black',0,X);b.box(-.47,.47,.13,.36,.05,.062,'dmarble',.004,X);b.text('NOW SERVING',.105,X@Matrix.Translation((0,.245,.062)),'gold',.004,maxw=.80);P['digits']={}
    for j,dx_ in((0,-.13),(1,.13),(2,0)):
        for ch in '0123456789':
            if j==0 and ch=='0':continue
            g=Bld(off);g.text(ch,.36,X@Matrix.Translation((dx_,-.10,.056)),'digit',.004,bold=True);P['digits'][j,ch]=g.obj('digit',L)
    b.obj('lobby',L)
    # moving parts
    g=Bld(off,5)
    for i in range(17):g.box(-.95,.95,9.045,9.065,1.10+i*.0725,1.10+i*.0725+.071,'steel',.009)
    g.box(-.95,.95,9.035,9.075,1.10,1.15,'brass',.006);g.box(-.14,.14,9.02,9.04,1.115,1.135,'brass',.004);P['shutter']=g.obj('shutter',L,(0,0,1.10))
    P['ldoors']=[doorleaf(off,1.34,3.41,L,'ldoorl',(-1.345,-9.12,.005),left=True),doorleaf(off,1.34,3.41,L,'ldoorr',(1.345,-9.12,.005),left=False)]
    P['ladies']=doorleaf(off,1.09,2.29,L,'ladies',(6.98,2.845,.005),glass=True,left=True);
    P['ladies'].data.transform(Matrix.Rotation(-PI/2,4,'Z'))
    r=Bld(off,6)
    for g_ in(-1,1):
        ys=(3.4,4.9,6.4)
        for y in ys:r.lathe([(.16,0),(.16,.018),(.05,.04),(.02,.06),(.02,.90),(.032,.91),(.032,.96),(.02,.97),(.036,1.0),(.030,1.03),(0,1.045)],'brass',(g_*1.5,y,0),20)
        for y0,y1 in zip(ys,ys[1:]):r.tube([(g_*1.5,y0+(y1-y0)*q,.92-.26*math.sin(PI*q)**.9) for q in np.linspace(.015,.985,13)],.018,'rope',8)
    P['ropes']=[r.obj('ropes',L)]
    # paper
    p=Bld(off,7);rr=p.r
    for x,y,n,w in((-2.95,8.45,22,3),(-2.6,8.60,40,-4),(-2.25,8.42,9,20),(-1.75,8.52,30,2),(2.75,8.48,34,4),(2.35,8.60,18,-8),(1.80,8.45,12,12),(-.78,8.62,7,8)):stack(p,x,y,1.10,n,yaw=w)
    for j in range(6):
        x=-2.34
        while x<2.2:
            if rr.random()<.22:q=x+.15;stack(p,min(q,2.2),11.58,.13+j*.46,rr.randint(8,40),top=False)
            else:
                for _ in range(rr.randint(2,7)):h=rr.uniform(.27,.36);w=rr.uniform(.02,.05);p.box(x,x+w-.002,11.48,11.75,.13+j*.46,.13+j*.46+h,rr.choice(('folder','folder','paper','folder2')),0);x+=w
            x+=rr.uniform(.02,.34)
    for x0 in(3.6,5.9,-6.6,-4.2,-5.4):stack(p,x0+.1,8.74,2.40,rr.randint(20,60),yaw=rr.uniform(-8,8))
    stack(p,DESK.x-.12,DESK.y-.10,.764,5,yaw=182);stack(p,DESK.x+.22,DESK.y-.16,.764,24,yaw=174)
    for k,y,z in(('p1',-6.25,2.25),('p3',-2.75,2.25),('p2',.75,2.25),('p4',4.25,2.25)):
        X=T(-6.855,y,z,90);w,h=(.20,.2857);p.quad([(-w,-h,.002),(w,-h,.002),(w,h,.002),(-w,h,.002)],k,X=X)
    for k,y in(('p2',-6.9),('p1',-7.8)):X=T(6.995,y,1.95,-90);p.quad([(-.35,-.5,.002),(.35,-.5,.002),(.35,.5,.002),(-.35,.5,.002)],k,X=X)
    for i in range(9):x,z=2.45+.0,0;X=T(6.99,-8.45+.0+(i%3)*.0-.0+.24*(i%3)-.24,1.5+.33*(i//3),-90,rr.uniform(-.05,.05));p.quad([(-.09,-.127,.002),(.09,-.127,.002),(.09,.127,.002),(-.09,.127,.002)],'page',X=X)
    X=T(FERN.x,FERN.y-.205,.32);p.box(-.09,.09,-.05,.05,0,.002,'paper',0,X);p.text('FERN',.045,X@Matrix.Translation((0,.008,.002)),'dark',.0006);p.text('DO NOT FILE',.014,X@Matrix.Translation((0,-.032,.002)),'dark',.0006)
    p.box(TICKET.x-.028,TICKET.x+.028,TICKET.y-.165,TICKET.y-.125,1.040,1.0412,'paper',0)
    for x,y,a in((-4.1,5.2,30),(3.1,-4.8,-50),(-3.2,-1.1,80),(3.4,3.4,12)):p.quad([(-.105,-.148,.003),(.105,-.148,.003),(.105,.148,.004),(-.105,.148,.003)],'page',X=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(a),4,'Z'))
    P['lpaper']=[p.obj('lpaper',L)]
    # outside
    e=Bld(off);e.quad([(-10.5,16,-1),(-10.5,-14,-1),(-10.5,-14,8),(-10.5,16,8)],'hazy',((0,0),(3,0),(3,1),(0,1)));e.quad([(8,-15,-2),(-8,-15,-2),(-8,-15,8),(8,-15,8)],'streetb',((0,0),(.8,0),(.8,1),(0,1)));o=e.obj('lout',L);o.visible_shadow=False;o.visible_diffuse=False
    e=Bld(off);e.quad([(-4,-15,-.01),(4,-15,-.01),(4,-9,-.01),(-4,-9,-.01)],'pave',None);e.obj('lpave',L)
    # light shafts: one soft sheet per window, in the plane of the sun and the vertical
    V=[];F=[];G=[];d=SUN/SUN.x;nu,nv=26,18
    for c in WY:
        o=len(V);zl,zh=WZ0,WZS+WW*.8
        for i in range(nu+1):
            q=i/nu;ln=8.4*q
            for j in range(nv+1):
                v=j/nv;z=zl+(zh-zl)*v+d.z*ln;V.append((-7+.05+ln,c+d.y*ln,z));edge=math.sin(PI*v)**.55*(.72+.28*math.sin(v*17+c)*math.sin(v*31+1.7*c));G.append(max(0,.11*edge*(1-ss(.15,1,q))*ss(0,.05,q)*ss(-.05,.25,z)))
        F+=[(o+i*(nv+1)+j,o+(i+1)*(nv+1)+j,o+(i+1)*(nv+1)+j+1,o+i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    me=bpy.data.meshes.new('shafts');me.from_pydata(V,[],F);me.attributes.new('g','FLOAT','POINT').data.foreach_set('value',G);me.materials.append(M('shaft'));o=bpy.data.objects.new('shafts',me);sc().objects.link(o);L.append(o);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;P['shafts']=[o]
    _light(L,'lsun','SUN',(0,0,8),SUN,34,(1,.70,.43),off,angle=.02);_light(L,'lwin','AREA',(-6.7,.8,2.9),(1,0,-.12),620,(1,.86,.68),off,False,shape='RECTANGLE',size=3.4,size_y=12.5)
    l=_light(L,'lceil','AREA',(0,-.5,5.6),(0,0,-1),400,(1,.92,.80),off,False,shape='RECTANGLE',size=12,size_y=16);_light(L,'lclerk','AREA',(0,10.1,2.9),(0,-.45,-1),80,(1,.80,.54),off,False,shape='RECTANGLE',size=2.2,size_y=1.0)
    _light(L,'lkey','AREA',(-1.7,6.5,3.5),(1.7,2.8,-1.9),85,(1,.86,.68),off,False,size=.9)
    _light(L,'lnotary','AREA',(-4.2,-5.4,3.6),(-.25,-.7,-1),42,(1,.86,.68),off,False,size=1.2)
    _light(L,'lfront','AREA',(1.5,-8.6,3.6),(-.05,1,-.10),190,(1,.92,.82),off,False,shape='RECTANGLE',size=8,size_y=3)
    WORLD['lobby']=_world('wlobby',(.75,.55,.38),(.55,.52,.50),.10)
# ================= basement
def basement(L,off):
    H=2.8;b=Bld(off,11);S_=1.35
    b.quad([(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],'lino',None)
    def wall(bx):
        x0,x1,y0,y1,z0,z1=bx
        for a,c,k in((z0,min(z1,S_),'paintl'),(max(z0,S_),z1,'paintu')):
            if c-a>.001:b.box(x0,x1,y0,y1,a,c,k,0)
    # hatch wall y=4: openings x=+-1.2 +-.45, z 1.05..1.80
    for q in((-4,-1.65,4,4.12,0,H),(-.75,.75,4,4.12,0,H),(1.65,4,4,4.12,0,H),(-1.65,-.75,4,4.12,0,1.02),(.75,1.65,4,4.12,0,1.02),(-1.65,-.75,4,4.06,1.80,H),(.75,1.65,4,4.06,1.80,H)):wall(q)
    P['hatch']=[]
    for i,x in enumerate((-1.2,1.2)):
        for g in(-1,1):b.box(x+g*.51-.06,x+g*.51+.06,3.93,4.02,1.05,1.80,'wood',.01)
        b.box(x-.62,x+.62,3.92,4.02,1.80,1.95,'wood',.012);b.box(x-.66,x+.66,3.89,4.02,1.95,1.99,'wtop',.01);b.box(x-.62,x+.62,3.66,4.55,1.01,1.05,'wtop',.010);b.box(x-.57,x+.57,3.94,4.0,.20,1.01,'wood',.008);panel(b,x-.55,x+.55,.24,.96,3.94)
        for g in(-1,1):b.box(x+g*.50-.025,x+g*.50+.025,3.74,3.96,.80,1.01,'wood',.01)
        h=Bld(off,20+i);h.box(x-.45,x+.45,4.075,4.10,1.05,1.80,'wood',.004);panel(h,x-.44,x+.44,1.07,1.78,4.075,fr=.08,d=.012);h.box(x-.10,x+.10,4.045,4.065,1.10,1.12,'brass',.004);P['hatch'].append(h.obj('hatch',L,(0,0,1.05)))
    b.box(-3.5,3.5,4.15,4.55,.98,1.01,'wood',0)
    # room behind
    b.quad([(-4,4,0),(4,4,0),(4,6.4,0),(-4,6.4,0)],'lino',None);b.box(-4,4,6.4,6.5,0,H,'plaster',0);b.box(-4.1,-4,4,6.5,0,H,'plaster',0);b.box(4,4.1,4,6.5,0,H,'plaster',0);b.quad([(-4,4.0,H),(-4,6.4,H),(4,6.4,H),(4,4.0,H)],'plaster')
    for j in range(5):b.box(-3.6,3.6,6.05,6.4,.10+j*.5,.13+j*.5,'wood',0)
    for x in(-3.6,-1.8,0,1.8,3.6):b.box(x-.02,x+.02,6.05,6.4,0,2.5,'wood',0)
    # other walls; pavement windows on the -x side, the way up on the +x side
    wall((-4.12,-4,-4,4,0,1.95));wall((-4.12,-4,-4,4,2.52,H))
    for q in((-4,-2.1),(-.7,.9),(2.3,4)):wall((-4.12,-4,*q,1.95,2.52))
    for c in(-1.4,1.6):
        b.box(-4.02,-3.90,c-.76,c+.76,1.90,1.95,'marble',.01)
        for q in np.linspace(c-.66,c+.66,5):b.box(-4.08,-4.05,q-.012,q+.012,1.95,2.52,'iron',0)
        b.box(-4.09,-4.05,c-.7,c+.7,2.22,2.25,'iron',0)
    wall((-4,4,-4.12,-4,0,H));wall((4,4.12,-4,-2.8,0,H));wall((4,4.12,-1.6,4,0,H));wall((4,4.12,-2.8,-1.6,2.15,H))
    for q in((-2.92,-2.8),(-1.6,-1.48)):b.box(3.94,4.13,*q,0,2.15,'wood',.01)
    b.box(3.92,4.13,-2.98,-1.42,2.15,2.29,'wood',.012)
    for i in range(9):b.box(4.05+i*.28,4.4+i*.28,-2.8,-1.6,0,.17*(i+1),'marble',.01)
    b.box(4.1,7,-2.9,-2.8,0,4.4,'paintu',0);b.box(4.1,7,-1.6,-1.5,0,4.4,'paintu',0);b.box(6.6,6.7,-2.9,-1.5,0,4.4,'paintu',0)
    c=Bld(off,12);c.quad([(-4,-4,H),(-4,4,H),(4,4,H),(4,-4,H)],'plaster')
    for x in(-2,2):c.box(x-.12,x+.12,-4,4,2.62,H,'cream',.01)
    for x,z,r,k in((-3.55,2.52,.07,'cream'),(-3.30,2.60,.035,'dbrass'),(3.45,2.50,.09,'cream'),(3.70,2.62,.03,'dbrass')):
        c.tube([(x,-4,z),(x,4,z)],r,k,14)
        for y in(-2.6,.1,2.8):c.lathe([(r*1.25,-.03),(r*1.25,.03)],'iron',X=Matrix.Translation((x,y,z))@Matrix.Rotation(PI/2,4,'X'),n=16)
    for y in(-1.9,1.3):c.box(-.80,.80,y-.09,y+.09,2.70,2.76,'cream',.01);[c.tube([(-.76,y+g*.045,2.675),(.76,y+g*.045,2.675)],.016,'tube',10) for g in(-1,1)];[c.box(x-.01,x+.01,y-.01,y+.01,2.76,H,'iron',0) for x in(-.6,.6)]
    P.setdefault('roof',[]).append(c.obj('broof',L))
    for q in((-4,-3.96,-4,4),(3.96,4,-1.48,4),(3.96,4,-4,-2.92),(-4,4,3.96,4.0),(-4,4,-4,-3.96)):b.box(*q,0,.14,'dark',.005)
    for q in((-4,-3.985,-4,4),(3.985,4,-1.48,4),(3.985,4,-4,-2.92),(-4,-1.86,3.985,4.0),(-.54,.54,3.985,4.0),(1.86,4,3.985,4.0)):b.box(*q,1.33,1.37,'ox',0)
    # signs and clock between the hatches
    board(b,T(0,3.985,2.09),1.06,.24,'dmarble');b.text('WINDOW TWO',.125,T(0,3.965,2.09),'gold',.005,maxw=.92);clockface(b,0,3.985,2.485,.185,L,'bclock',off)
    for g in(-.2,.2):b.box(g-.006,g+.006,3.90,3.985,1.925,1.94,'brass',0)
    s=Bld(off,13);X=T(0,3.925,1.56);s.box(-.31,.31,-.18,.18,-.008,.008,'enamel',.004,X);s.box(-.295,.295,.150,.158,.008,.009,'ox',0,X);s.box(-.295,.295,-.158,-.150,.008,.009,'ox',0,X);s.text('BACK SOON.',.095,X@Matrix.Translation((0,.068,.008)),'ox',.002,maxw=.54);s.text('SHOWER.',.095,X@Matrix.Translation((0,-.068,.008)),'ox',.002,maxw=.54)
    for g in(-.2,.2):s.tube([(g,3.925,1.735),(g,3.925,1.93)],.004,'brass',6)
    P['soon']=[s.obj('soon',L,(0,3.925,1.93))]
    # radiator, bench, boxes, lamp behind the hatches
    for i in range(15):b.box(-3.92,-3.80,-.55+i*.075,-.55+i*.075+.058,.12,.78,'cream',.018)
    b.tube([(-3.86,-.62,.18),(-3.86,.62,.18)],.02,'cream');bench(b,0,0,1.8,Matrix.Translation((3.66,.6,0))@Matrix.Rotation(-PI/2,4,'Z'));cabinet(b,-3.6,-1.9,1.28,-3.55-.0,5,6,X=Matrix.Rotation(PI,4,'Z')@Matrix.Translation((0,0,0)),dep=.44) if 0 else cabinet(b,-3.6,-1.9,1.28,3.52,5,6,X=Matrix.Rotation(PI,4,'Z'),dep=.46)
    nosmoking(b,T(3.985,2.55,1.85,-90),.72,.50);b.obj('basement',L)
    p=Bld(off,14);rr=p.r
    for j in range(5):
        x=-3.5
        while x<3.4:
            for _ in range(rr.randint(2,8)):h=rr.uniform(.27,.38);w=rr.uniform(.02,.06);p.box(x,x+w-.002,6.1,6.36,.13+j*.5,.13+j*.5+h,rr.choice(('folder','folder','paper','folder2')),0);x+=w
            x+=rr.uniform(.02,.4)
    stack(p,-2.6,4.36,1.01,26);stack(p,0.1,4.36,1.01,34,yaw=6);stack(p,2.7,4.36,1.01,14,yaw=-8);stack(p,2.3,-3.76,1.33,40,yaw=5);stack(p,3.1,-3.74,1.33,18,yaw=-7)
    for k,y in(('p4',-3.3),):p.quad([(-.30,-.43,.002),(.30,-.43,.002),(.30,.43,.002),(-.30,.43,.002)],k,X=T(-3.995,y,1.75,90))
    for k,x in(('p1',-2.75),('p3',2.75)):p.quad([(-.30,-.43,.002),(.30,-.43,.002),(.30,.43,.002),(-.30,.43,.002)],k,X=T(x,3.995,1.78))
    P['bpaper']=[p.obj('bpaper',L)]
    e=Bld(off);e.quad([(-5.6,6,.5),(-5.6,-6,.5),(-5.6,-6,4),(-5.6,6,4)],'hazy');o=e.obj('bout',L);o.visible_shadow=o.visible_diffuse=False
    _light(L,'bsun','SUN',(0,0,6),(1,.40,-.50),20,(1,.70,.42),off,angle=.03);_light(L,'btubes','AREA',(0,-.3,2.60),(0,0,-1),270,(1,.95,.86),off,False,shape='RECTANGLE',size=2.4,size_y=5.4)
    _light(L,'bback','AREA',(0,5.3,2.6),(0,-.15,-1),110,(1,.78,.50),off,False,shape='RECTANGLE',size=6,size_y=.8);_light(L,'bwinl','AREA',(-3.9,.1,2.2),(1,.15,-.35),60,(1,.86,.68),off,False,shape='RECTANGLE',size=.6,size_y=4.5);_light(L,'bfr','AREA',(1.2,-3.8,2.1),(-.15,1,-.15),80,(1,.95,.88),off,False,shape='RECTANGLE',size=4,size_y=1.2)
    WORLD['basement']=_world('wbase',(.75,.55,.38),(.55,.52,.50),.06)
# ================= steps
def steps(L,off):
    b=Bld(off,31);tr=2.6/7
    for i in range(8):
        y=-1.6+i*tr;z=.15*(i+1);b.box(-5,5,y-.025,(y+tr+.02) if i<7 else 4.0,z-.05,z,'smarble',.010);b.box(-5,5,y,(y+tr) if i<7 else 4.0,z-.15 if i else 0,z-.05,'smarble',0)
    b.quad([(-14,-3,.004),(14,-3,.004),(14,4,.004),(-14,4,.004)],'pave',None);b.box(-30,30,-3.18,-3.0,-.1,.012,'smarble',.006);b.quad([(-60,-14,0),(60,-14,0),(60,-3,0),(-60,-3,0)],'road');b.quad([(-60,-40,.003),(60,-40,.003),(60,-14,.003),(-60,-14,.003)],'pave',None);b.quad([(-60,-3,.002),(-14,-3,.002),(-14,30,.002),(-60,30,.002)],'pave',None);b.quad([(14,-3,.002),(60,-3,.002),(60,30,.002),(14,30,.002)],'pave',None)
    # cheek walls with lamps
    for g in(-1,1):
        x0,x1=sorted((g*5.0,g*5.75));b.box(x0,x1,-1.75,4,0,1.28,'stone',.01);b.box(x0-.04,x1+.04,-1.80,4,1.28,1.40,'smarble',.02);b.box(x0+.10,x1-.10,-1.55,-1.0,1.40,1.95,'stone',.02);b.box(x0+.05,x1-.05,-1.60,-.95,1.95,2.03,'smarble',.015);x=g*5.375
        b.lathe([(.13,0),(.13,.05),(.05,.12),(.045,.5),(.075,.56),(.035,.62),(.03,1.25),(.09,1.33),(.10,1.37)],'iron',(x,-1.275,2.03),20);b.lathe([(.20*math.sin(a),-.20*math.cos(a)) for a in np.linspace(.35,PI-.02,12)],'globe',(x,-1.275,3.58),20,cap=False)
        b.tube([(g*2.2,-1.75+.02,.94),(g*2.2,1.05,1.20+.92),(g*2.2,1.5,1.20+.92)],.024,'brass')
        for y in(-1.5,-.02,1.35):z=stepz(y);b.box(g*2.2-.013,g*2.2+.013,y-.013,y+.013,z,min(2.12,.94+(y+1.73)*1.18/2.78),'brass',0)
    # facade
    X=11.
    b.box(-X,-1.45,4,4.5,0,8.4,'stone',0);b.box(1.45,X,4,4.5,0,8.4,'stone',0);b.box(-1.45,1.45,4,4.5,4.95,8.4,'stone',0);b.box(-X,X,3.86,4.0,0,1.2,'stone',.02);[b.box(*sorted((g*1.8,g*X)),3.82,4.0,1.2,1.32,'smarble',.02) for g in(-1,1)]
    b.box(-1.45,1.45,3.95,4.52,1.0,1.204,'smarble',0)
    for g in(-1,1):b.box(*sorted((g*1.45,g*1.80)),3.80,4.05,1.2,4.95,'smarble',.02);b.box(*sorted((g*1.52,g*1.73)),3.77,3.80,1.5,4.7,'smarble',.012);b.lathe([(.0,0),(.12,.03),(.16,.16),(.10,.30),(.0,.34)],'smarble',(g*1.63,3.80,4.86),16,cap=False)
    b.box(-1.95,1.95,3.70,4.05,4.95,5.12,'smarble',.025);b.box(-1.40,1.40,4.15,4.20,4.32,4.42,'wood',.01)
    for x in(-.93,-.47,0,.47,.93):b.box(x-.02,x+.02,4.16,4.19,4.4,4.95,'dbrass',0)
    b.box(-1.45,1.45,4.185,4.195,4.4,4.95,'glassd',0)
    for x in(2.55,4.75,7.6,10.4):
        for g in(-1,1):column(b,g*x,3.72,1.2 if x<5 else 1.2,6.3,.30,'smarble',flute=1)
    for g in(-1,1):b.box(*sorted((g*5.75,g*X)),3.30,4,0,1.2,'stone',.02)
    b.box(-X,X,3.28,4.2,6.30,6.52,'smarble',.02);b.box(-X,X,3.34,4.2,6.52,7.34,'smarble',.01);b.box(-X,X,3.14,4.2,7.34,7.46,'smarble',.02);b.box(-X,X,2.92,4.2,7.56,7.76,'smarble',.03);b.box(-X,X,3.02,4.2,7.46,7.56,'smarble',.02)
    for i in range(74):x=-X+.15+i*.297;b.box(x-.07,x+.07,3.04,3.16,7.36,7.50,'smarble',0)
    b.box(-X,X,3.5,4.4,7.76,8.6,'stone',.02);b.box(-X,X,3.44,4.5,8.6,8.74,'smarble',.03);b.text('BUREAU OF FORMS',.50,T(0,3.34,6.93),'dbrass',.05,space=1.22)
    for x in(3.65,6.2,9.0):
        for g in(-1,1):
            c=g*x;b.box(c-.52,c+.52,3.97,4.0,2.35,4.95,'glassd',0);b.box(c-.66,c+.66,3.84,4.0,2.18,2.35,'smarble',.02);b.box(c-.72,c+.72,3.80,4.0,5.05,5.20,'smarble',.02);b.box(c-.64,c+.64,3.90,4.0,4.95,5.05,'smarble',.01)
            for q in(-.58,.58):b.box(c+q-.07,c+q+.07,3.90,4.0,2.35,4.95,'smarble',.01)
            for q in(-.17,.17):b.box(c+q-.018,c+q+.018,3.945,3.975,2.35,4.95,'dbrass',0)
            for z in(3.0,3.65,4.3):b.box(c-.52,c+.52,3.945,3.975,z-.018,z+.018,'dbrass',0)
    clockface(b,0,3.98,5.70,.44,L,'sclock',off,'smarble')
    board(b,T(2.07 if 0 else 0,0,-9),.1,.1,'dbrass');X_=T(-2.07,3.985,2.95) if 0 else T(1.625,3.768,2.75);board(b,X_,.20,.30,'dbrass','brass',.012,.008)
    for i,t in enumerate(('OPEN','9 TO 5','EXCEPT','4 TO 5')):b.text(t,.034,X_@Matrix.Translation((0,.095-.062*i,.012)),'gold',.002,maxw=.17)
    # a strip of lobby behind the doors
    b.quad([(-3,4.5,1.2),(3,4.5,1.2),(3,8,1.2),(-3,8,1.2)],'floor',None)
    for g in(-1,1):b.box(*sorted((g*3,g*3.2)),4.5,8.2,1.2,5.6,'wall',0);b.box(*sorted((g*2.8,g*3)),5.8,6.3,1.2,5.4,'marble',.02)
    b.box(-3,3,8,8.2,1.2,5.6,'wall',0);b.box(-3,3,4.5,8.2,5.6,5.7,'plaster',0);cabinet(b,-2.6,2.6,2.2,7.6,16,8,X=Matrix.Translation((0,0,1.2)),dep=.4);nosmoking(b,T(0,7.98,4.15),1.5,.95);pendant(b,-1.3,6.0,4.3,5.6);pendant(b,1.3,6.0,4.3,5.6)
    b.obj('steps',L)
    P['sdoors']=[doorleaf(off,1.40,3.11,L,'sdoorl',(-1.405,4.18,1.205),left=True),doorleaf(off,1.40,3.11,L,'sdoorr',(1.405,4.18,1.205),left=False)]
    # opposite side of the street, lane marks, manhole, lamp posts
    for i in range(-9,10):b.quad([(i*4-.9,-8.56,.004),(i*4+.9,-8.56,.004),(i*4+.9,-8.44,.004),(i*4-.9,-8.44,.004)],'cream',None)
    b.lathe([(.36,.003),(.36,.012),(0,.012)],'iron',(-3.2,-7.0,0),28,cap=False);b.box(-30,30,-14.0,-13.82,-.1,.10,'smarble',.006);b.box(-46,46,-17,-14,-.1,.09,'pave',0)
    for x in(-19,-8,4.5,16):b.lathe([(.16,0),(.16,.25),(.10,.34),(.065,.5),(.05,3.7),(.09,3.8),(.03,3.9),(.14,4.0),(.20,4.35),(.10,4.55),(0,4.65)],'iron',(x,-14.6,.09),14,cap=False)
    e=Bld(off);e.quad([(46,-17,0),(-46,-17,0),(-46,-17,15),(46,-17,15)],'street',((0,0),(2.1,0),(2.1,1),(0,1)))
    for g in(-1,1):
        q=[(g*34,-17,0),(g*34,40,0),(g*34,40,13),(g*34,-17,13)];e.quad(q if g>0 else [q[1],q[0],q[3],q[2]],'street',((0,0),(1.4,0),(1.4,1),(0,1)))
    o=e.obj('sout',L);o.visible_shadow=o.visible_diffuse=False
    _light(L,'ssun','SUN',(0,0,9),(.62,.70,-.36),8.0,(1,.70,.43),off,angle=.015);_light(L,'sin','AREA',(0,6.2,5.3),(0,-.1,-1),95,(1,.82,.58),off,False,shape='RECTANGLE',size=4,size_y=2.4);_light(L,'sfill','AREA',(-3,-9,6),(.3,1,-.45),150,(.86,.90,1),off,False,shape='RECTANGLE',size=12,size_y=5)
    WORLD['steps']=_world('wsteps',(.95,.66,.42),(.42,.47,.56),.75)
BUILD=dict(lobby=lobby,basement=basement,steps=steps)
# ================= paper that burns and gets eaten
def _paper(name,t):
    m=mat(name,rough=.8);nt=m.node_tree;b=nt.nodes['Principled BSDF'];N=nt.nodes.new;i=N('ShaderNodeTexImage');i.image=tex(t);i.extension='EXTEND'
    def at_(n):a=N('ShaderNodeAttribute');a.attribute_name=n;return a.outputs['Fac']
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(1,1,1,1);e[1].color=(.008,.006,.005,1);e[1].position=.72;x=e.new(.22);x.color=(.62,.40,.20,1);x=e.new(.45);x.color=(.12,.05,.022,1);nt.links.new(at_('c'),r.inputs[0])
    x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;nt.links.new(i.outputs[0],x.inputs[6]);nt.links.new(r.outputs[0],x.inputs[7]);nt.links.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Emission Color'].default_value=(1,.22,.03,1);nt.links.new(at_('g'),b.inputs['Emission Strength']);m.cycles.emission_sampling='NONE';return m
class Sheet:
    NX,NY=72,34
    def __init__(s,w,h,mats,seed=0,torn=False):
        s.w,s.h,s.torn=w,h,torn;s.mats=[_pm(k) for k in mats];nx,ny=s.NX,s.NY;me=bpy.data.meshes.new('sheet');me.from_pydata([(0,0,0)]*((nx+1)*(ny+1)),[],[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(ny) for i in range(nx)]);me.shade_smooth();me.uv_layers.new();[me.attributes.new(k,'FLOAT','POINT') for k in 'cg'];me.materials.append(s.mats[0])
        s.ob=bpy.data.objects.new('sheet',me);sc().objects.link(s.ob);s.ob.hide_render=True;s.vi=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',s.vi);r=np.random.default_rng(seed);u=np.linspace(0,1,nx+1)
        f=lambda ks,p:sum(r.uniform(-1,1)*np.sin(2*PI*(k*u+r.random()))/k**p for k in ks);s.nb=f(range(1,30),.55);s.nb/=abs(s.nb).max();s.nt=f(range(3,34),.35);s.nt/=abs(s.nt).max();s.nt2=f(range(3,34),.35);s.nt2/=abs(s.nt2).max();s.last=None
        bt=np.zeros(nx+1);q=0
        while q<1:w_=r.uniform(.045,.085);k=(u>=q)&(u<q+w_);bt[k]=np.sqrt(np.clip(1-((u[k]-q-w_/2)/(w_/2))**2,0,1));q+=w_
        s.bt=bt
    def show(s,on=True):s.ob.hide_render=not on
    def place(s,M_,burnt=0,eaten=0,bend=1,wet=0,k=0):
        s.ob.matrix_world=M_;s.ob.hide_render=max(burnt,eaten)>=.995;key=(round(burnt,4),round(eaten,4),bend,wet,k)
        if key==s.last:return s.ob
        s.last=key;a=max(burnt,eaten);nx,ny=s.NX,s.NY;u=np.linspace(0,1,nx+1);am=min(1,a*14)*min(1,(1-a)*9);lo=np.full(nx+1,float(a));mm=.001/s.h
        if burnt>=eaten:lo=lo+am*s.nb*(.055 if not s.torn else .13)*(.6+.4*math.sin(a*9))
        else:lo=lo+am*(s.bt*.030+s.nb*.035)
        hi=np.ones(nx+1)
        if s.torn:hi=hi-(s.nt*.9+1.1)*mm;lo=lo+(s.nt2*.9+1.1)*mm*(1-am)
        lo=np.clip(lo,0,hi-1e-4);q=1-(np.linspace(1,0,ny+1))**2.2;q=q[:,None];v=hi[None]*(1-q)+lo[None]*q;x=(u[None]-.5)*s.w*np.ones_like(v);y=(v-.5)*s.h;d=(v-lo[None])*s.h
        ch=np.zeros_like(v);gl=ch.copy()
        if burnt>0 and burnt>=eaten:wd=.010+.004*s.nb[None];ch=np.clip(1-d/(wd*1.9),0,1)*min(1,a*20);gl=np.exp(-(d/.0011)**2)*2.2*min(1,a*20)*(.35+.65*(np.sin(u*41+a*60)*np.sin(u*17+a*33)>-.2))[None]
        if wet:ch=np.maximum(ch,.10*wet*np.clip(1.3-((x+.03)**2+(y+.004)**2)/(.013+.012*wet)**2,0,1))
        z=bend*(.0045*np.cos(u*PI*1.0)[None]*np.ones_like(v)+.006*(v-.5)**2*s.h/.297-.0035)+ch*.0035*(1+.8*np.sin(u*50)[None])*min(1,bend+.3)
        me=s.ob.data;me.vertices.foreach_set('co',np.stack([x,y,z],-1).astype(np.float32).ravel());me.uv_layers[0].data.foreach_set('uv',np.stack([u[None]*np.ones_like(v),v],-1).reshape(-1,2)[s.vi].astype(np.float32).ravel());me.attributes['c'].data.foreach_set('value',ch.astype(np.float32).ravel());me.attributes['g'].data.foreach_set('value',gl.astype(np.float32).ravel());me.materials[0]=s.mats[k];me.update();return s.ob
_pms={}
def _pm(k):
    if k not in _pms:_pms[k]=_paper('p_'+k,k)
    return _pms[k]
class Form9(Sheet):
    """white A4, 210 x 297 mm. eaten up to .63 leaves the header and Box 1"""
    def __init__(s,seed=0):super().__init__(FW9,FH9,['form9'],seed)
class Strip(Sheet):
    def __init__(s,seed=3):super().__init__(FW9,FH9*(V1-V0),['strip0','strip1','strip2'],seed,True)
    def place(s,M_,burnt=0,wet=0,answer=False,filed=False,bend=1):return super().place(M_,burnt,0,bend,wet,2 if filed else 1 if answer else 0)
def strip(seed=3):return Strip(seed)
